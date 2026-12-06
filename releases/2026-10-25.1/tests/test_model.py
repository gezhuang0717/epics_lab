import json
import math
import tempfile
import unittest
from pathlib import Path

from epics_lab.catalogue import CASES, DATA
from epics_lab.config import DEFAULT, load
from epics_lab.model import Device, Laboratory, parse_ds18b20, parse_rfid
from epics_lab.recording import reopen, save_bundle


class ModelTests(unittest.TestCase):
    def test_all_cases_and_batches(self):
        flattened = [case_id for batch in DATA["batches"].values() for case_id in batch]
        self.assertEqual(len(flattened), 41)
        self.assertEqual(set(flattened), set(CASES))
        lab = Laboratory(DEFAULT)
        for moment in (0.25, 0.5, 1.0, 2.0):
            lab.tick(moment)
        for case_id, device in lab.devices.items():
            with self.subTest(case=case_id):
                self.assertEqual(device.values["MODE"], "SIM")
                self.assertGreater(device.values["HEARTBEAT"], 0)
                self.assertEqual(device.values["QUALITY"], "GOOD")
                self.assertTrue(all(not isinstance(value, float) or math.isfinite(value) for value in device.values.values()))
                if "ENABLED" in device.values:
                    self.assertEqual(device.values["ENABLED"], 0)

    def test_button_debounce(self):
        device = Device("6")
        device.write("SIM:PRESS", 1, 0)
        device.tick(0.25)
        self.assertEqual(device.values["EVENT:COUNT"], 1)
        device.tick(0.5)
        self.assertEqual(device.values["EVENT:COUNT"], 1)
        device.write("SIM:PRESS", 0, 0.6)
        device.tick(0.75)
        device.write("SIM:PRESS", 1, 0.8)
        device.tick(1)
        self.assertEqual(device.values["EVENT:COUNT"], 2)

    def test_output_limits_stop_late_reply_and_reconnect(self):
        device = Device("1")
        with self.assertRaises(ValueError):
            device.write("RED:SET", 50, 0)
        device.write("ENABLE", 1, 0)
        device.write("SIM:DELAY", 1, 0)
        device.write("RED:SET", 50, 0)
        device.write("STOP", 1, 0.1)
        device.tick(1.5)
        self.assertEqual(device.values["RED:ACK"], 0)
        device.write("SIM:FAULT", "disconnect", 2)
        device.write("SIM:FAULT", "normal", 3)
        device.tick(3.25)
        self.assertEqual(device.values["ENABLED"], 0)
        for invalid in (-1, 101, float("nan"), "50"):
            with self.assertRaises(ValueError):
                device.write("RED:SET", invalid, 4)

    def test_stale_disconnect_malformed_timestamp(self):
        device = Device("25")
        device.tick(0.25)
        stamp = device.values["TIMESTAMP"]
        device.write("SIM:FAULT", "freeze", 0.3)
        device.tick(2)
        self.assertEqual(device.values["QUALITY"], "STALE")
        self.assertEqual(device.values["TIMESTAMP"], stamp)
        device.write("SIM:FAULT", "malformed", 2)
        device.tick(3)
        self.assertEqual(device.values["QUALITY"], "INVALID")
        self.assertEqual(device.values["CRC:OK"], 0)
        device.write("SIM:FAULT", "disconnect", 3)
        device.tick(4)
        self.assertEqual(device.values["QUALITY"], "DISCONNECTED")

    def test_older_delayed_write_cannot_overwrite_new_request(self):
        device = Device("1")
        device.write("ENABLE", 1, 0)
        device.write("SIM:DELAY", 1, 0)
        device.write("RED:SET", 10, 0)
        device.write("SIM:DELAY", 0, 0.1)
        device.write("RED:SET", 90, 0.1)
        device.tick(0.25)
        self.assertEqual(device.values["RED:ACK"], 90)
        device.tick(1.25)
        self.assertEqual(device.values["RED:ACK"], 90)

    def test_output_deadline_remains_bounded_when_sampling_fails(self):
        for fault in ("freeze", "malformed"):
            device = Device("5")
            device.write("ENABLE", 1, 0)
            device.write("STATE:SET", 1, 0)
            device.tick(0.25)
            device.write("SIM:FAULT", fault, 0.5)
            device.tick(10)
            self.assertEqual(device.values["STATE:ACK"], 0)
            self.assertEqual(device.values["ENABLED"], 0)

    def test_adc_and_thermistor_boundaries(self):
        device = Device("12")
        for moment, raw in ((0.25, 0), (0.5, 128), (1, 255)):
            device.write("SIM:INPUT", raw, moment)
            device.tick(moment)
            self.assertEqual(device.values["ADC:RAW"], raw)
            self.assertAlmostEqual(device.values["ADC:NORM"], raw / 255)
        device = Device("17")
        device.write("SIM:INPUT", 0, 0)
        device.tick(0.25)
        self.assertEqual(device.values["QUALITY"], "INVALID")

    def test_distance_conversion(self):
        device = Device("24")
        device.write("SIM:INPUT", 100, 0)
        device.tick(0.25)
        self.assertEqual(device.values["DISTANCE"], 1)
        self.assertAlmostEqual(device.values["ECHO:TIME"], 2 / 343)

    def test_indicators_reader_disable_and_mute_recovery(self):
        button = Device("6")
        button.write("SIM:PRESS", 1, 0)
        button.tick(0.25)
        button.write("ENABLE", 1, 0.3)
        button.tick(0.5)
        self.assertEqual(button.values["IND:RED:ACK"], 100)
        reader = Device("34")
        reader.write("ENABLE", 1, 0)
        reader.write("READER:ENABLE", 1, 0)
        reader.tick(0.25)
        self.assertEqual(reader.values["READER:ENABLE:ACK"], 1)
        reader.write("READER:ENABLE", 0, 0.3)
        reader.tick(0.5)
        self.assertEqual(reader.values["READER:ENABLE:ACK"], 0)
        gas = Device("21")
        gas.write("ENABLE", 1, 0)
        gas.write("SIM:INPUT", 1, 0)
        gas.tick(0.25)
        self.assertEqual(gas.values["BUZZER:ACK"], 1)
        gas.write("BUZZER:MUTE", 1, 0.3)
        gas.tick(0.5)
        self.assertEqual(gas.values["BUZZER:ACK"], 0)
        gas.write("BUZZER:MUTE", 0, 0.6)
        gas.tick(0.75)
        self.assertEqual(gas.values["BUZZER:ACK"], 1)

    def test_recording_io_failure_has_explicit_receipt(self):
        from unittest.mock import patch
        with tempfile.TemporaryDirectory(dir=Path(__file__).parents[1] / "evidence") as directory:
            path = Path(directory) / "failed-run"
            with patch("epics_lab.recording.digest", side_effect=OSError("Injected recording disk failure")):
                with self.assertRaises(OSError):
                    save_bundle(path, DEFAULT, [])
            self.assertTrue((path / "FAILED.txt").exists())
            self.assertFalse((path / "manifest.json").exists())

    def test_optical_acquisition_can_be_explicitly_restarted(self):
        device = Device("38")
        device.write("RUN:DURATION", 0.5, 0)
        device.tick(0.75)
        self.assertEqual(device.values["ACQ:ENABLE"], 0)
        device.write("ACQ:ENABLE", 1, 2)
        device.tick(2.25)
        self.assertEqual(device.values["ACQ:ENABLE"], 1)
        self.assertEqual(device.values["QUALITY"], "GOOD")
        device.tick(2.75)
        self.assertEqual(device.values["ACQ:ENABLE"], 0)

    def test_reader_disable_invalidates_delayed_enable(self):
        device = Device("34")
        device.write("ENABLE", 1, 0)
        device.write("SIM:DELAY", 1, 0)
        device.write("READER:ENABLE", 1, 0)
        device.write("READER:ENABLE", 0, 0.1)
        device.tick(1.25)
        self.assertEqual(device.values["READER:ENABLE:ACK"], 0)

    def test_parsers_reject_invalid_data(self):
        self.assertEqual(parse_ds18b20("aa YES\naa t=22500"), 22.5)
        for text in ("aa NO\naa t=22500", "aa YES\naa", "", "aa YES\naa t=999999"):
            with self.assertRaises(ValueError):
                parse_ds18b20(text)
        self.assertEqual(parse_rfid(b"\x020123456789\x03"), "0123456789")
        with self.assertRaises(ValueError):
            parse_rfid(b"bad")

    def test_rtc_never_sets_implicitly(self):
        device = Device("32")
        device.tick(1)
        self.assertEqual(device.values["RTC:SET:ACK"], "")
        self.assertEqual(device.values["RTC:OFFSET"], 0)
        device.write("RTC:SET:UTC", "2026-10-23T10:00:00Z", 1)
        self.assertEqual(device.values["RTC:SET:ACK"], "")

    def test_matrix_and_motion_stop(self):
        matrix = Device("40")
        matrix.write("ENABLE", 1, 0)
        matrix.write("FRAME:SET", [1] * 32, 0)
        matrix.tick(0.25)
        self.assertEqual(len(matrix.values["FRAME:ACK"]), 32)
        with self.assertRaises(ValueError):
            matrix.write("FRAME:SET", [0] * 31, 0.3)
        motion = Device("36")
        for suffix, value in (("ENABLE", 1), ("SPEED:SET", 30), ("MOVE:STEPS", 100), ("MOVE:START", 1)):
            motion.write(suffix, value, 0)
        motion.tick(0.25)
        self.assertEqual(motion.values["STEPS:COMMANDED"], 100)
        motion.write("STOP", 1, 0.3)
        self.assertEqual(motion.values["BUSY"], 0)

    def test_configuration_isolation_and_reopen(self):
        with tempfile.TemporaryDirectory(dir=Path(__file__).parents[1] / "evidence") as directory:
            path = Path(directory) / "config.json"
            path.write_text(json.dumps(DEFAULT | {"mode": "HW"}))
            with self.assertRaises(ValueError):
                load(path)
            path.write_text(json.dumps(DEFAULT | {"interfaces": ["0.0.0.0"]}))
            with self.assertRaises(ValueError):
                load(path)

    def test_record_reopen_tamper_and_existing_path(self):
        with tempfile.TemporaryDirectory(dir=Path(__file__).parents[1] / "evidence") as directory:
            path = Path(directory) / "run"
            save_bundle(path, DEFAULT, [{"timestamp": 1, "values": {"1": {"HEARTBEAT": 2**53 + 1}}}])
            manifest, snapshots = reopen(path)
            self.assertEqual(snapshots[0]["values"]["1"]["HEARTBEAT"], 2**53 + 1)
            with self.assertRaises(FileExistsError):
                save_bundle(path, DEFAULT, [])
            (path / "config.json").write_text("{}")
            with self.assertRaises(ValueError):
                reopen(path)


if __name__ == "__main__":
    unittest.main()
