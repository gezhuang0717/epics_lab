"""Model evidence only; actual CA/native Qt workflow is tools/validate_lab_controls.py."""
import json
import math
from pathlib import Path
import tempfile
import threading
import unittest
from epics_lab.lab_models import DEFAULT_CONFIG, EXAMPLES, FAMILIES, LabDevice, SPECS, load_config
from epics_lab.adapters import OwnershipError
from epics_lab.lab_ioc import CommandJournal

class LabModelsTest(unittest.TestCase):
    def device(self, family):
        device = LabDevice(family)
        self.addCleanup(device.close)
        return device

    def preset(self, device, identifier):
        device.write("OUTPUT:ENABLE", 1)
        for suffix, value in next(item for item in EXAMPLES if item["id"] == identifier)["settings"].items():
            device.write(suffix, value)

    def steps(self, device, seconds):
        for _ in range(round(seconds * 10)):
            device.tick(.1)

    def test_all_start_disabled_and_reject_energizing_requests(self):
        for family, suffix in (("VACUUM", "PUMP:CMD"), ("SUPPLY", "VOLTAGE:CMD"), ("THERMAL", "SETPOINT:CMD")):
            device = self.device(family)
            self.assertEqual(device.values["OUTPUT:ENABLED"], 0)
            with self.assertRaises(ValueError):
                device.write(suffix, 30 if family == "THERMAL" else 1)

    def test_vacuum_matches_independent_analytic_exponential(self):
        device = self.device("VACUUM"); self.preset(device, "V1"); self.steps(device, 5)
        expected = 1e-6 + (.001 - 1e-6) * math.exp(-5)
        self.assertAlmostEqual(device.values["PRESSURE:RB"], expected, places=14)
        self.assertEqual(device.values["PUMP:ACK"], 1)

    def test_gas_and_leak_equilibria(self):
        for identifier, expected in (("V2", .003001), ("V3", .002001)):
            device = self.device("VACUUM"); self.preset(device, identifier); self.steps(device, 20)
            self.assertAlmostEqual(device.values["PRESSURE:RB"], expected, places=9)

    def test_supply_ohms_law_cv_and_power(self):
        device = self.device("SUPPLY"); self.preset(device, "S1"); self.steps(device, 2)
        self.assertAlmostEqual(device.values["VOLTAGE:RB"], 5)
        self.assertAlmostEqual(device.values["CURRENT:RB"], .5)
        self.assertAlmostEqual(device.values["POWER:RB"], 2.5)
        self.assertEqual(device.values["REGULATION"], "CV")

    def test_supply_cc_and_lowered_limit_clamp(self):
        device = self.device("SUPPLY"); self.preset(device, "S1"); self.steps(device, 2)
        device.write("CURRENT:LIMIT", .2); device.tick(.1)
        self.assertLessEqual(device.values["CURRENT:RB"], .2)
        self.assertAlmostEqual(device.values["VOLTAGE:RB"], 2)
        self.assertEqual(device.values["REGULATION"], "CC")

    def test_supply_ramp_each_increment_and_final(self):
        device = self.device("SUPPLY"); self.preset(device, "S3")
        for index in range(100):
            old = device.values["VOLTAGE:RB"]; device.tick(.1)
            self.assertLessEqual(abs(device.values["VOLTAGE:RB"] - old), .10000001)
        self.assertAlmostEqual(device.values["VOLTAGE:RB"], 10)

    def test_thermal_first_step_exact_plant_and_pi_convergence(self):
        device = self.device("THERMAL"); self.preset(device, "T1"); device.tick(.1)
        self.assertEqual(device.values["HEATER:RB"], 100)
        self.assertAlmostEqual(device.values["TEMP:RB"], 22 + 50 * (1 - math.exp(-.1 / 25)), places=12)
        self.steps(device, 90)
        self.assertAlmostEqual(device.values["TEMP:RB"], 40, delta=.1)
        self.assertAlmostEqual(device.values["HEATER:RB"], 36, delta=1)

    def test_thermal_disturbance_changes_equilibrium_heater(self):
        baseline = self.device("THERMAL"); cooled = self.device("THERMAL")
        self.preset(baseline, "T1"); self.preset(cooled, "T3")
        self.steps(baseline, 180); self.steps(cooled, 180)
        self.assertAlmostEqual(cooled.values["TEMP:RB"], 40, delta=.01)
        self.assertAlmostEqual(cooled.values["HEATER:RB"] - baseline.values["HEATER:RB"], 15, delta=.1)

    def test_thermal_pi_and_state_bounds_extreme_allowed_settings(self):
        device = self.device("THERMAL"); self.preset(device, "T1")
        for suffix, value in (("KP:CMD", 30), ("KI:CMD", 5), ("SETPOINT:CMD", 65), ("DISTURBANCE:CMD", .5)):
            device.write(suffix, value)
        for _ in range(2000):
            device.tick(.1)
            self.assertTrue(0 <= device.values["HEATER:RB"] <= 100)
            self.assertTrue(0 <= device.values["INTEGRAL:RB"] <= 100)
            self.assertTrue(-20 <= device.values["TEMP:RB"] <= 90)
        device.write("SETPOINT:CMD", 22); self.steps(device, 100)
        self.assertLess(device.values["TEMP:RB"], 40)

    def test_invalid_finite_range_fractional_boolean_and_readonly(self):
        for family in FAMILIES:
            device = self.device(family); device.write("OUTPUT:ENABLE", 1)
            for suffix, item in SPECS[family].items():
                if item["access"] == "rw":
                    for invalid in (float("nan"), float("inf"), "1", True, item["limits"][0] - 1, item["limits"][1] + 1):
                        with self.assertRaises(ValueError, msg=f"{family}:{suffix}={invalid}"):
                            device.write(suffix, invalid)
            with self.assertRaises(ValueError):
                device.write("OUTPUT:ENABLE", .5)
            with self.assertRaises(ValueError):
                device.write("TIMESTAMP", 1)

    def test_freeze_age_disconnect_and_reconnect_no_replay(self):
        for family, identifier in (("VACUUM", "V1"), ("SUPPLY", "S1"), ("THERMAL", "T1")):
            device = self.device(family); self.preset(device, identifier); self.steps(device, 2)
            stamp = device.values["TIMESTAMP"]; beat = device.values["HEARTBEAT"]
            device.write("FAULT:MODE", 1); self.steps(device, 1)
            self.assertEqual(device.values["TIMESTAMP"], stamp)
            self.assertEqual(device.values["HEARTBEAT"], beat)
            self.assertEqual(device.values["QUALITY"], "STALE")
            self.assertGreaterEqual(device.values["DATA:AGE"], .9)
            self.assertEqual(device.values["OUTPUT:ENABLED"], 0)
            device.write("FAULT:MODE", 2)
            self.assertEqual(device.values["CONNECTED"], 0)
            self.assertEqual(device.values["QUALITY"], "DISCONNECTED")
            with self.assertRaises(ValueError):
                device.write("OUTPUT:ENABLE", 1)
            device.write("FAULT:MODE", 0); device.tick(.1)
            self.assertEqual(device.values["OUTPUT:ENABLED"], 0)
            self.assertEqual(device.values["DATA:AGE"], 0)
            self.assertEqual(device.values["QUALITY"], "GOOD")

    def test_stop_then_enable_stays_unenergized_and_fresh_restart(self):
        for family, identifier, energizing, safe in (("VACUUM", "V1", "PUMP:CMD", 0), ("SUPPLY", "S1", "VOLTAGE:CMD", 0), ("THERMAL", "T1", "SETPOINT:CMD", 22)):
            device = self.device(family); self.preset(device, identifier); self.steps(device, 2)
            device.write("STOP", 1)
            self.assertEqual(device.values["OUTPUT:ENABLED"], 0)
            self.assertEqual(device.values["STOP:ACK"], 1)
            self.assertEqual(device.values[energizing], safe)
            device.write("OUTPUT:ENABLE", 1); device.tick(.1)
            self.assertEqual(device.values[energizing], safe)
            restarted = self.device(family)
            self.assertEqual(restarted.values["OUTPUT:ENABLED"], 0)
            self.assertEqual(restarted.values[energizing], safe)

    def test_deterministic_tick_sequences_and_virtual_session_ownership(self):
        left, right = self.device("VACUUM"), self.device("VACUUM")
        self.preset(left, "V3"); self.preset(right, "V3")
        for _ in range(50):
            self.assertEqual(left.tick(.1), right.tick(.1))
        with self.assertRaises(OwnershipError):
            LabDevice("VACUUM", resource=left.process.session.resource)

    def test_configuration_rejects_real_mode_and_other_networks(self):
        # Scratch lives inside this project, never /tmp or another workspace.
        base = Path(__file__).resolve().parents[1] / "evidence"
        with tempfile.TemporaryDirectory(prefix="lab-config-", dir=base) as directory:
            target = Path(directory) / "config.json"
            for key, value in (("mode", "HW"), ("port", 6064), ("interfaces", ["0.0.0.0"]), ("sample_period", float("nan"))):
                data = dict(DEFAULT_CONFIG); data[key] = value; target.write_text(json.dumps(data))
                with self.assertRaises(ValueError):
                    load_config(target)
            target.write_text(json.dumps(DEFAULT_CONFIG)); self.assertEqual(load_config(target), DEFAULT_CONFIG)

    def test_slow_journal_does_not_block_enqueue_or_model_stop(self):
        entered, release = threading.Event(), threading.Event()
        written = []
        class SlowStream:
            def __enter__(self):
                return self
            def __exit__(self, *args):
                return False
            def writelines(self, lines):
                entered.set(); release.wait(timeout=3); written.extend(lines)
            def flush(self):
                pass
        class FakePath:
            def open(self, *args):
                return SlowStream()
        journal = CommandJournal(FakePath())
        self.addCleanup(journal.close); self.addCleanup(release.set)
        journal.append({"command": "first"})
        self.assertTrue(entered.wait(timeout=1))
        journal.append({"command": "second"})
        self.assertEqual(journal.pending.qsize(), 1)
        device = self.device("SUPPLY"); self.preset(device, "S1")
        device.write("STOP", 1)
        self.assertEqual(device.values["OUTPUT:ENABLED"], 0)
        self.assertFalse(release.is_set())
        release.set(); journal.close()
        self.assertIsNone(journal.error)
        self.assertEqual(len(written), 2)

if __name__ == "__main__":
    unittest.main()
