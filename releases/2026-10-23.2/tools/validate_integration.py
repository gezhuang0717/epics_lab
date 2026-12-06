import json
import os
import signal
import subprocess
import sys
import threading
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from epics_lab.catalogue import CASES, prefix, specs
from epics_lab.client import Client
from epics_lab.config import load
from epics_lab.recording import reopen, save_bundle


def eventually(function, expected, seconds=5):
    deadline = time.monotonic() + seconds
    latest = None
    while time.monotonic() < deadline:
        try:
            latest = function()
            if latest == expected:
                return latest
        except Exception as error:
            latest = str(error)
        time.sleep(0.1)
    raise AssertionError(f"Expected {expected!r}, got {latest!r}")


def main():
    evidence = ROOT / "evidence"
    evidence.mkdir(exist_ok=True)
    run_id = time.strftime("integration-%Y%m%d-%H%M%S", time.gmtime())
    output = evidence / run_id
    output.mkdir()
    config = load()
    receipts = {"evidence_class": "LOCAL_IOC_CLIENT_SIM", "cases": {}, "checks": {}, "physical": "unverified"}
    log = (output / "ioc.log").open("w")
    process = subprocess.Popen([sys.executable, "-B", "-m", "epics_lab", "run"], cwd=ROOT, stdout=log, stderr=log)
    client = Client(config)
    try:
        eventually(lambda: client.read("1", "MODE"), "SIM", 15)
        duplicate = subprocess.run([sys.executable, "-B", "-m", "epics_lab", "run"], cwd=ROOT, capture_output=True, text=True, timeout=10)
        assert duplicate.returncode == 2 and "already owns" in duplicate.stderr
        receipts["checks"]["duplicate_owner_rejected"] = True
        control = client.pv(prefix("1") + "RED:SET").read(data_type="control", timeout=2).metadata
        assert control.units.rstrip(b"\x00") == b"%" and control.upper_ctrl_limit == 100
        receipts["checks"]["wire_units_and_limits"] = "percent_0_to_100"
        client.write("17", "SIM:INPUT", 128)
        client.write("38", "RUN:DURATION", 60)
        time.sleep(0.3)
        snapshot = client.snapshot(config["cases"])
        assert len(snapshot) == 41
        for case_id, values in snapshot.items():
            assert set(values) == set(specs(case_id))
            assert values["MODE"] == "SIM" and values["QUALITY"] == "GOOD", (case_id, values["QUALITY"])
            receipts["cases"][case_id] = {"all_pvs_read": len(values), "normal": "pass"}
        monitor_event = threading.Event()
        monitor_values = []
        subscription = client.pv(prefix("1") + "HEARTBEAT").subscribe()
        def monitor(sub, response):
            monitor_values.append(int(response.data[0]))
            if len(set(monitor_values)) >= 2:
                monitor_event.set()
        token = subscription.add_callback(monitor)
        assert monitor_event.wait(5)
        subscription.remove_callback(token)
        receipts["checks"]["monitor_changes"] = monitor_values
        client.write("1", "ENABLE", 1)
        client.write("1", "RED:SET", 40)
        eventually(lambda: client.read("1", "RED:ACK"), 40.0)
        invalid_rejected = False
        try:
            client.write("1", "RED:SET", 101)
        except Exception:
            invalid_rejected = True
        assert invalid_rejected
        assert client.read("1", "RED:ACK") == 40
        receipts["checks"]["invalid_output_rejected"] = True
        for value in (0, 1, 0, 1):
            client.write("6", "SIM:PRESS", value)
            time.sleep(0.3)
        assert client.read("6", "EVENT:COUNT") >= 2
        receipts["checks"]["button_events"] = client.read("6", "EVENT:COUNT")
        client.write("1", "SIM:DELAY", 1)
        client.write("1", "RED:SET", 10)
        client.write("1", "SIM:DELAY", 0)
        client.write("1", "RED:SET", 90)
        eventually(lambda: client.read("1", "RED:ACK"), 90.0)
        time.sleep(1.1)
        assert client.read("1", "RED:ACK") == 90
        receipts["checks"]["late_reply_fenced"] = True
        for case_id in CASES:
            client.write(case_id, "SIM:FAULT", "freeze")
        stamp = client.read("1", "TIMESTAMP")
        time.sleep(1.3)
        for case_id in CASES:
            eventually(lambda case_id=case_id: client.read(case_id, "QUALITY"), "STALE")
            receipts["cases"][case_id]["stale"] = "pass"
        assert client.read("1", "TIMESTAMP") == stamp
        for fault, quality in (("malformed", "INVALID"), ("disconnect", "DISCONNECTED"), ("normal", "GOOD")):
            for case_id in CASES:
                client.write(case_id, "SIM:FAULT", fault)
            time.sleep(0.3)
            for case_id in CASES:
                eventually(lambda case_id=case_id: client.read(case_id, "QUALITY"), quality)
                receipts["cases"][case_id][fault] = "pass"
                if fault == "normal" and "ENABLED" in specs(case_id):
                    assert client.read(case_id, "ENABLED") == 0
        receipts["checks"]["reconnect_no_rearm"] = True
        client.write("1", "ENABLE", 1)
        client.write("1", "RED:SET", 25)
        eventually(lambda: client.read("1", "RED:ACK"), 25.0)
        client.write("1", "STOP", 1)
        eventually(lambda: client.read("1", "RED:ACK"), 0.0)
        receipts["checks"]["stop"] = True
        client.write("38", "RUN:DURATION", 0.5)
        client.write("38", "ACQ:ENABLE", 0)
        client.write("38", "ACQ:ENABLE", 1)
        eventually(lambda: client.read("38", "ACQ:ENABLE"), 0)
        client.write("38", "ACQ:ENABLE", 1)
        eventually(lambda: client.read("38", "QUALITY"), "GOOD")
        receipts["checks"]["optical_acquisition_explicit_restart"] = True
        client.write("34", "ENABLE", 1)
        client.write("34", "SIM:DELAY", 0.5)
        client.write("34", "READER:ENABLE", 1)
        client.write("34", "READER:ENABLE", 0)
        time.sleep(0.8)
        assert client.read("34", "READER:ENABLE:ACK") == 0
        receipts["checks"]["reader_disable_fences_late_enable"] = True
        samples = [{"timestamp": time.time(), "values": client.snapshot(config["cases"])}]
        bundle = save_bundle(output / "run-bundle", config, samples)
        manifest, reopened = reopen(bundle)
        assert reopened == samples and manifest["samples"] == 1
        receipts["checks"]["save_reopen"] = str(bundle.relative_to(ROOT))
        metadata = client.pv(prefix("1") + "HEARTBEAT").read(data_type="time", timeout=2).metadata
        assert metadata.timestamp > 1e9
        receipts["checks"]["ca_timestamp"] = metadata.timestamp
        client.close()
        process.send_signal(signal.SIGINT)
        process.wait(timeout=8)
        process = subprocess.Popen([sys.executable, "-B", "-m", "epics_lab", "run"], cwd=ROOT, stdout=log, stderr=log)
        client = Client(config)
        eventually(lambda: client.read("1", "MODE"), "SIM", 15)
        eventually(lambda: client.read("1", "ENABLED"), 0, 10)
        eventually(lambda: client.read("1", "RED:ACK"), 0.0, 10)
        receipts["checks"]["restart_no_replay"] = True
        receipts["status"] = "pass"
    except Exception as error:
        receipts["status"] = "failed"
        receipts["error"] = f"{type(error).__name__}: {error}"
        raise
    finally:
        client.close()
        if process.poll() is None:
            process.send_signal(signal.SIGINT)
            try:
                process.wait(timeout=8)
            except subprocess.TimeoutExpired:
                process.kill()
                process.wait()
        log.close()
        (output / "receipt.json").write_text(json.dumps(receipts, indent=2) + "\n")
        print(output)


if __name__ == "__main__":
    main()
