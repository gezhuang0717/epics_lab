"""Native Qt + actual localhost CA workflow; no hardware or fresh-user evidence."""
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
import shutil
import socket
import subprocess
import sys
import threading
import time
import traceback
from types import SimpleNamespace
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from PySide6.QtWidgets import QApplication
from epics_lab import lab_ui
from epics_lab.lab_models import FAMILIES, PREFIX, SPECS, EXAMPLES, load_config
from epics_lab.lab_client import LabClient
from epics_lab.recording import reopen

def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def ports_free(config):
    for kind, port in ((socket.SOCK_STREAM, config["port"]), (socket.SOCK_DGRAM, config["port"]), (socket.SOCK_DGRAM, config["repeater_port"])):
        with socket.socket(socket.AF_INET, kind) as probe:
            probe.bind(("127.0.0.1", port))
    return True

def main():
    if shutil.disk_usage(ROOT).free < 4 * 2**30:
        raise RuntimeError("Preserve 4 GiB free before tests")
    evidence = ROOT / "evidence" / datetime.now(timezone.utc).strftime("lab-controls-%Y%m%d-%H%M%S-%f")
    evidence.mkdir(parents=True)
    config = load_config(ROOT / "examples/lab_sim.json")
    receipt = {"status": "running", "evidence_class": "NATIVE_QT_AND_ACTUAL_LOCALHOST_CA_SIM",
        "physical_hardware": "unverified_not_used", "fresh_user_timing": "not_measured", "browser_render": "not_tested_by_this_script",
        "url_dispatch": "captured at QDesktopServices boundary; browser not launched",
        "ports": [6074, 6075], "checks": {}, "screenshots": {}, "pvs": sum(map(len, SPECS.values())),
        "source_sha256": {str(path.relative_to(ROOT)): digest(path) for path in [*(ROOT / "epics_lab").glob("lab_*.py"),
            ROOT / "epics_lab/recording.py", ROOT / "epics_lab/adapters.py", ROOT / "epics_lab/ioc.py",
            ROOT / "epics_lab/journal.py",
            ROOT / "tests/test_lab_controls.py", ROOT / "tests/test_lab_units.py", ROOT / "examples/lab_sim.json", ROOT / "Start_Lab_Controls.command", Path(__file__)]}}
    model = subprocess.run([sys.executable, "-B", "-m", "unittest", "discover", "-s", "tests", "-p", "test_lab_controls.py", "-v"], cwd=ROOT, capture_output=True, text=True)
    (evidence / "model-tests.txt").write_text(model.stdout + model.stderr)
    assert model.returncode == 0, model.stderr
    receipt["checks"]["model_tests"] = {"passed": True, "count": 15, "log": "model-tests.txt"}
    units = subprocess.run([sys.executable, "-B", "-m", "unittest", "discover", "-s", "tests", "-p", "test_lab_units.py", "-v"], cwd=ROOT, capture_output=True, text=True)
    (evidence / "unit-tests.txt").write_text(units.stdout + units.stderr)
    assert units.returncode == 0, units.stderr
    receipt["checks"]["ca_unit_contract_tests"] = {"passed": True, "count": 1, "log": "unit-tests.txt"}
    app = QApplication.instance() or QApplication(sys.argv)
    window = lab_ui.LabWindow(config, ROOT / "examples/lab_sim.json"); window.show()
    client = None
    urls = []
    qt_slot_errors = []
    original_hook = sys.excepthook
    def qt_exception_hook(kind, value, trace):
        qt_slot_errors.append("".join(traceback.format_exception(kind, value, trace)))
        original_hook(kind, value, trace)
    sys.excepthook = qt_exception_hook
    receipt["qt_slot_errors"] = qt_slot_errors

    def spin(seconds):
        deadline = time.monotonic() + seconds
        while time.monotonic() < deadline:
            app.processEvents(); time.sleep(.02)
        app.processEvents()

    def wait(label, predicate, timeout=20):
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            app.processEvents()
            if predicate():
                return
            time.sleep(.025)
        raise AssertionError(f"{label} timed out; {window.status.text()}")

    def latest(family, suffix):
        return window.snapshots[-1]["values"][family][suffix] if window.snapshots else None

    def enabled(family):
        wait("Enable button ready", lambda: window.enable_button.isEnabled())
        window.enable_button.click()
        wait("Outputs enabled", lambda: latest(family, "OUTPUT:ENABLED") == 1 and window.apply_preset_button.isEnabled())

    def preset(identifier):
        index = window.preset_box.findData(identifier); assert index >= 0
        window.preset_box.setCurrentIndex(index)
        assert window.apply_preset_button.isEnabled()
        window.apply_preset_button.click()
        example = next(item for item in EXAMPLES if item["id"] == identifier)
        wait(identifier + " commands ack", lambda: all(latest(example["family"], suffix) == value for suffix, value in example["settings"].items()))

    def family(name):
        window.family_box.setCurrentIndex(window.family_box.findData(name))
        wait("All previous outputs stopped", lambda: all(latest(item, "OUTPUT:ENABLED") == 0 for item in FAMILIES))

    def shot(name):
        spin(.1)
        path = evidence / f"{name}.png"
        assert window.grab().save(str(path))
        receipt["screenshots"][name] = {"path": str(path.relative_to(ROOT)), "sha256": digest(path), "logical_size": [window.width(), window.height()]}

    def capture_url(url):
        urls.append(url.toLocalFile()); return True

    try:
        receipt["checks"]["ports_before"] = ports_free(config)
        with patch.object(lab_ui, "QDesktopServices", SimpleNamespace(openUrl=capture_url)):
            spin(.2)
            assert window.process is None and window.worker is None
            assert not window.enable_button.isEnabled() and not window.apply_preset_button.isEnabled()
            window.start_button.click()
            wait("First CA snapshot", lambda: bool(window.snapshots), 30)
            assert all(latest(item, "OUTPUT:ENABLED") == 0 for item in FAMILIES)
            assert latest("VACUUM", "PUMP:CMD") == 0 and latest("SUPPLY", "VOLTAGE:RB") == 0
            receipt["checks"]["safe_start"] = True
            client = LabClient(config)
            # A second IOC must fail ownership without changing the existing one.
            duplicate = subprocess.run([sys.executable, "-B", "-m", "epics_lab.lab_ioc", "--config", "examples/lab_sim.json"], cwd=ROOT, capture_output=True, text=True, timeout=10)
            (evidence / "duplicate-owner.log").write_text(duplicate.stdout + duplicate.stderr)
            assert duplicate.returncode != 0 and "already owns this release" in duplicate.stderr
            assert client.read("VACUUM", "MODE") == "SIM"
            receipt["checks"]["duplicate_owner_rejected"] = True
            # Inspect actual CA units and limit metadata.
            control = client.pv("SUPPLY", "VOLTAGE:CMD").read(data_type="control", timeout=2)
            assert control.metadata.units == b"V"
            assert control.metadata.lower_ctrl_limit == 0 and control.metadata.upper_ctrl_limit == 30
            receipt["checks"]["wire_units_limits"] = {"pv": PREFIX + "SUPPLY:VOLTAGE:CMD", "units": "V", "limits": [0, 30]}
            integral_control = client.pv("THERMAL", "KI:CMD").read(data_type="control", timeout=2)
            assert integral_control.metadata.units == b"%/C/s"
            receipt["checks"]["wire_unit_aliases"] = [{"pv": PREFIX + "THERMAL:KI:CMD",
                "wire_unit": "%/C/s", "display_unit": SPECS["THERMAL"]["KI:CMD"]["unit"],
                "scale_to_display": SPECS["THERMAL"]["KI:CMD"]["ca_unit_scale_to_display"],
                "definition": SPECS["THERMAL"]["KI:CMD"]["ca_unit_definition"]}]
            enabled("VACUUM"); preset("V1")
            wait("Pump-down actual CA", lambda: latest("VACUUM", "PRESSURE:RB") < .0001)
            preset("V2"); wait("Leak raises pressure", lambda: latest("VACUUM", "PRESSURE:RB") > .002)
            preset("V3"); wait("Gas commands actual CA", lambda: latest("VACUUM", "FLOW:ACK") == 2 and latest("VACUUM", "VALVE:ACK") == 1)
            receipt["checks"]["vacuum_three_presets"] = {"passed": True, "last": window.snapshots[-1]["values"]["VACUUM"]}
            # Test server-side rejection of an out-of-range and a nonfinite float.
            # Keep the real Qt event loop processing while caproto's rejected
            # WriteNotify requests reach their finite timeout (v1.2.0 sends an
            # ErrorResponse, rather than a normal write acknowledgement).
            failures, invalid_errors = [], []
            def invalid_writes():
                try:
                    for value in (31., float("nan")):
                        client.write("SUPPLY", "OUTPUT:ENABLE", 1)
                        try:
                            client.write("SUPPLY", "VOLTAGE:CMD", value)
                        except Exception as error:
                            failures.append(type(error).__name__)
                        else:
                            raise AssertionError("IOC accepted invalid voltage")
                        assert client.read("SUPPLY", "VOLTAGE:CMD") == 0
                    client.write("SUPPLY", "STOP", 1)
                except Exception:
                    invalid_errors.append(traceback.format_exc())
            invalid_thread = threading.Thread(target=invalid_writes, daemon=True)
            invalid_thread.start()
            wait("Invalid CA writes complete while GUI responsive", lambda: not invalid_thread.is_alive(), 35)
            assert not invalid_errors, invalid_errors
            receipt["checks"]["invalid_CA_writes_rejected"] = failures
            family("SUPPLY"); enabled("SUPPLY"); preset("S1")
            wait("Supply reaches CV", lambda: latest("SUPPLY", "VOLTAGE:RB") >= 4.99)
            assert abs(latest("SUPPLY", "CURRENT:RB") - .5) < .01
            preset("S2"); wait("Supply current limit", lambda: latest("SUPPLY", "REGULATION") == "CC" and latest("SUPPLY", "VOLTAGE:RB") <= 2.001)
            assert latest("SUPPLY", "CURRENT:RB") <= .20001
            window.stop_button.click(); wait("Supply STOP", lambda: latest("SUPPLY", "OUTPUT:ENABLED") == 0)
            enabled("SUPPLY"); preset("S3"); spin(1.5)
            assert .5 <= latest("SUPPLY", "VOLTAGE:RB") < 4
            receipt["checks"]["supply_three_presets"] = {"passed": True, "slow_ramp_voltage": latest("SUPPLY", "VOLTAGE:RB")}
            assert len(window.control_host.findChildren(lab_ui.QLabel)) == 4
            shot("supply-current-ramp")
            family("THERMAL"); enabled("THERMAL"); preset("T1")
            wait("Thermal heats", lambda: latest("THERMAL", "TEMP:RB") > 22.5)
            assert 0 < latest("THERMAL", "HEATER:RB") <= 100
            preset("T2"); preset("T3")
            wait("Thermal accepted setpoint readback", lambda: latest("THERMAL", "SETPOINT:ACK") == 40)
            spin(.25)
            assert latest("THERMAL", "DISTURBANCE:CMD") == -.3
            assert len(window.control_host.findChildren(lab_ui.QLabel)) == 4
            receipt["checks"]["thermal_three_presets"] = {"passed": True, "note": "Native CA confirms setpoints, heating and disturbance; long equilibrium and PI bounds are model-test evidence", "last": window.snapshots[-1]["values"]["THERMAL"]}
            shot("thermal-live")
            # Freeze then disconnect are server-published faults; reconnect does not re-enable.
            window.fault_box.setCurrentIndex(1); window.apply_fault_button.click()
            wait("Frozen sample stale", lambda: latest("THERMAL", "QUALITY") == "STALE")
            assert latest("THERMAL", "DATA:AGE") >= .5 and latest("THERMAL", "OUTPUT:ENABLED") == 0
            old_beat = latest("THERMAL", "HEARTBEAT"); spin(.35)
            assert latest("THERMAL", "HEARTBEAT") == old_beat
            window.fault_box.setCurrentIndex(2); window.apply_fault_button.click()
            wait("Model disconnect", lambda: latest("THERMAL", "CONNECTED") == 0)
            assert latest("THERMAL", "QUALITY") == "DISCONNECTED"
            window.fault_box.setCurrentIndex(0); window.apply_fault_button.click()
            wait("Model reconnect safe", lambda: latest("THERMAL", "QUALITY") == "GOOD" and latest("THERMAL", "DATA:AGE") == 0)
            assert latest("THERMAL", "OUTPUT:ENABLED") == 0 and latest("THERMAL", "SETPOINT:CMD") == 22
            receipt["checks"]["freeze_disconnect_reconnect_no_replay"] = True
            enabled("THERMAL"); preset("T1"); spin(.35)
            window.save_button.click(); assert window.last_bundle
            first = window.last_bundle
            window.save_button.click(); assert window.last_bundle != first
            bundle = window.last_bundle
            manifest, snapshots = reopen(bundle)
            assert manifest["samples"] == len(snapshots) and set(snapshots[-1]["values"]) == set(FAMILIES)
            assert (bundle / "report.html").exists() and (bundle / "scalars.csv").exists() and (bundle / "trend.svg").exists()
            window.open_button.click(); window.guide_button.click()
            assert str(bundle / "report.html") in urls and any(url.endswith("lab-practice_thermal_en.html") for url in urls)
            receipt["checks"]["save_open"] = {"first_bundle": str(first.relative_to(ROOT)), "bundle": str(bundle.relative_to(ROOT)), "manifest_sha256": digest(bundle / "manifest.json"), "url_dispatch": urls}
            old_generation = window.generation
            client.close(); client = None
            window.reopen_button.click(); assert window.read_only and window.process is None and window.worker is None
            assert not window.enable_button.isEnabled() and not window.apply_preset_button.isEnabled()
            saved_count = len(window.snapshots); saved_last = json.dumps(window.snapshots[-1], sort_keys=True)
            window.received({"timestamp": time.time(), "values": {}}, old_generation)
            spin(.4)
            assert len(window.snapshots) == saved_count and json.dumps(window.snapshots[-1], sort_keys=True) == saved_last
            shot("reopened-read-only")
            receipt["checks"]["reopen_readonly_generation_fence"] = True
            assert ports_free(config)
            # Restart must create a fresh disabled IOC, independent of the saved run.
            window.start_button.click(); wait("Restarted CA snapshot", lambda: not window.read_only and bool(window.snapshots), 30)
            assert all(latest(item, "OUTPUT:ENABLED") == 0 for item in FAMILIES)
            assert latest("SUPPLY", "VOLTAGE:CMD") == 0 and latest("VACUUM", "PUMP:CMD") == 0
            assert latest("THERMAL", "SETPOINT:CMD") == 22 and latest("THERMAL", "HEATER:RB") == 0
            assert latest("THERMAL", "TEMP:RB") == 22
            receipt["checks"]["IOC_restart_no_replay"] = True
            window.stop_sim_button.click()
            receipt["checks"]["ports_after"] = ports_free(config)
            assert not qt_slot_errors, qt_slot_errors
            receipt["checks"]["qt_slot_errors_absent"] = True
            receipt["status"] = "passed"
    except Exception:
        receipt["status"] = "failed"; receipt["error"] = traceback.format_exc()
        try:
            shot("failure")
        except Exception:
            pass
        raise
    finally:
        if client:
            client.close()
        window.close(); spin(.2)
        sys.excepthook = original_hook
        (evidence / "receipt.json").write_text(json.dumps(receipt, indent=2, allow_nan=False) + "\n")
        print(json.dumps({"status": receipt["status"], "receipt": str(evidence / "receipt.json")}))

if __name__ == "__main__":
    main()
