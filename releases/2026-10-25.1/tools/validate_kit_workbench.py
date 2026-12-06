"""Exercise actual named kit controls and model expectations over local CA."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import socket
import sys
import time
import traceback
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from PySide6.QtWidgets import QApplication
from PySide6.QtCore import Qt
from epics_lab.client import Client
from epics_lab.config import load
from epics_lab.recipes import RECIPES
from epics_lab.recording import reopen
from epics_lab.workbench import Workbench


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--offline", action="store_true")
    parser.add_argument("--cases", default=",".join(RECIPES))
    parser.add_argument("--skip-switch-edge", action="store_true", help="Do not repeat the cross-case safety preflight in later bounded batches")
    args = parser.parse_args()
    assert shutil.disk_usage(ROOT).free >= 4 * 2**30
    destination = ROOT / "evidence" / time.strftime("kit-workbench-%Y%m%d-%H%M%S", time.gmtime())
    destination.mkdir()
    selected_cases = args.cases.split(",")
    receipt = {"evidence_class": "NATIVE_KIT_CONTROLS_LOCAL_CA" if not args.offline else "QT_METADATA_NO_DEVICE_COMMANDS", "cases": {}, "fresh_user_timing": "unmeasured", "physical": "unverified", "source_hashes": {name: hashlib.sha256((ROOT / name).read_bytes()).hexdigest() for name in ("epics_lab/workbench.py", "epics_lab/recipes.py", "epics_lab/model.py", "epics_lab/recording.py", "epics_lab/ioc.py", "epics_lab/journal.py", "epics_lab/ui.py", "epics_lab/client.py", "epics_lab/config.py", "tools/validate_kit_workbench.py")}}
    receipt["test_hashes"] = {str(path.relative_to(ROOT)): hashlib.sha256(path.read_bytes()).hexdigest() for path in sorted((ROOT / "tests").glob("test_*.py"))}
    receipt["contract_hashes"] = {name: hashlib.sha256((ROOT / name).read_bytes()).hexdigest() for name in ("epics_lab/catalogue.py", "epics_lab/data/cases.json")}
    receipt["unit_log"] = {"path": "evidence/kit-workbench-final-unit.log", "sha256": hashlib.sha256((ROOT / "evidence/kit-workbench-final-unit.log").read_bytes()).hexdigest()}
    receipt["validator_arguments"] = {"cases": selected_cases, "skip_switch_edge": args.skip_switch_edge}
    slot_errors = []
    previous_exception_hook = sys.excepthook

    def capture_slot_error(error_type, error, error_traceback):
        slot_errors.append("".join(traceback.format_exception(error_type, error, error_traceback)))
        previous_exception_hook(error_type, error, error_traceback)

    sys.excepthook = capture_slot_error
    app = QApplication.instance() or QApplication([])
    config = load()
    config.update(port=6164, repeater_port=6165)
    window = Workbench(config)
    window.setAttribute(Qt.WidgetAttribute.WA_ShowWithoutActivating, True)
    window.show()

    def wait_for(predicate, label, seconds=22):
        end = time.monotonic() + seconds
        while time.monotonic() < end:
            app.processEvents()
            assert not slot_errors, "Qt slot exception: " + "\n".join(slot_errors)
            if predicate():
                return
            time.sleep(.03)
        raise AssertionError(label + ": " + window.status.text() + " / " + window.example_status.text())

    def choose(case_id):
        for index in range(1, window.lesson.count()):
            if window.lesson.itemData(index) == [case_id]:
                window.lesson.setCurrentIndex(index)
                app.processEvents()
                assert not slot_errors, "Qt slot exception while selecting case " + case_id + ": " + "\n".join(slot_errors)
                assert set(window.readback_widgets) == {item["suffix"] for item in RECIPES[case_id]["readbacks"]}, "Readback cards did not switch to case " + case_id
                return
        raise AssertionError("Missing case " + case_id)

    def latest(case_id):
        return window.snapshots[-1]["values"].get(case_id, {}) if window.snapshots else {}

    def fresh(case_id, allow_stopped_optical=False):
        if not window.snapshots or window.client_error is not None:
            return False
        if time.time() - window.snapshots[-1]["timestamp"] >= .5:
            return False
        values = latest(case_id)
        if allow_stopped_optical and case_id == "38" and values.get("QUALITY") == "STALE" and values.get("ACQ:ENABLE") == 0 and values.get("CONNECTED") == 1 and values.get("SIM:FAULT") == "normal":
            return True
        if values.get("QUALITY") != "GOOD":
            return False
        try:
            Client.validate_freshness({case_id: values})
        except TimeoutError:
            return False
        return True

    def apply_observation(case_id):
        values = latest(case_id)
        return {"wall_time": time.time(), "snapshot_time": window.snapshots[-1]["timestamp"], "source_timestamp": values.get("TIMESTAMP"), "wire_age": values.get("AGE"), "quality": values.get("QUALITY"), "client_error": window.client_error, "enabled": values.get("ENABLED"), "acquisition": values.get("ACQ:ENABLE")}

    try:
        for case_id in selected_cases:
            choose(case_id)
            assert set(window.control_widgets) == {item["suffix"] for item in RECIPES[case_id]["controls"]}
            before = list(window.commands)
            window.load_example_button.click()
            assert window.commands == before
            receipt["cases"][case_id] = {"named_controls": len(window.control_widgets), "readback_cards_match_selected_case": True, "load_no_commands": True}
        if args.offline:
            receipt["status"] = "pass"
            return
        for kind, port in ((socket.SOCK_STREAM, 6164), (socket.SOCK_DGRAM, 6164), (socket.SOCK_DGRAM, 6165)):
            with socket.socket(socket.AF_INET, kind) as probe:
                probe.bind(("127.0.0.1", port))
        window.lesson.setCurrentIndex(0)
        window.start_button.click()
        wait_for(lambda: bool(window.snapshots), "startup", 35)
        if not args.skip_switch_edge:
            choose("15")
            wait_for(lambda: fresh("15"), "switch-edge potentiometer fresh")
            window.fill_control("SIM:INPUT", 192)
            window.apply_control("SIM:INPUT")
            window.enable()
            wait_for(lambda: latest("15").get("ENABLED") == 1 and latest("15").get("LED:DUTY:ACK", 0) > 0, "switch-edge old output active")
            previous_output = {suffix: latest("15")[suffix] for suffix in ("ENABLED", "LED:DUTY:ACK")}
            independent = Client(config)
            try:
                choose("25")
                wait_for(lambda: fresh("25"), "switch-edge new temperature case fresh")
                wait_for(lambda: independent.read("15", "ENABLED") == 0 and independent.read("15", "LED:DUTY:ACK") == 0, "switch must stop previous output")
                receipt["lesson_switch_safety"] = {"status": "pass", "old_case": "15", "new_case": "25", "before_switch": previous_output, "after_switch": {suffix: independent.read("15", suffix) for suffix in ("ENABLED", "LED:DUTY:ACK", "STOP:ACK")}, "scope": "independent actual CA client confirms previous case disabled after chooser switch"}
            finally:
                independent.close()
        else:
            receipt["lesson_switch_safety"] = {"status": "not_repeated", "scope": "Separate first bounded batch owns this edge check"}
        for case_id in selected_cases:
            choose(case_id)
            # The finite acquisition in case 38 may already have auto-stopped
            # while earlier cases ran; its example explicitly starts a new run.
            wait_for(lambda: fresh(case_id, allow_stopped_optical=True), "connected/fresh case " + case_id)
            case_result = receipt["cases"][case_id]
            window.load_example_button.click()
            example = window.scenario.currentData()
            wait_for(lambda: fresh(case_id, allow_stopped_optical=True), "fresh before enabling/applying " + case_id)
            if example.get("requires_enable"):
                window.enable()
                wait_for(lambda: latest(case_id).get("ENABLED") == 1 and fresh(case_id), "enable and fresh " + case_id)
            wait_for(lambda: fresh(case_id, allow_stopped_optical=True), "fresh immediately before Apply " + case_id)
            case_result["apply_preconditions"] = apply_observation(case_id)
            window.run_example_button.click()
            assert window.active_example is not None, "Apply rejected before startup for case " + case_id + ": " + window.example_status.text()
            wait_for(lambda: window.example_result is not None, "example " + case_id, 65)
            assert window.example_result["status"] == "pass", window.example_result
            case_result["example"] = window.example_result
            window.selected_save_button.click()
            assert window.last_bundle and (window.last_bundle / "report.html").is_file()
            manifest, samples = reopen(window.last_bundle)
            assert samples and manifest["samples"] == len(samples)
            assert "Your saved controls and observations" in (window.last_bundle / "report.html").read_text()
            with patch("epics_lab.ui.QDesktopServices.openUrl", return_value=True) as open_url:
                window.selected_open_button.click()
                assert open_url.call_count == 1
                report_path = Path(open_url.call_args.args[0].toLocalFile())
                assert report_path == window.last_bundle / "report.html"
                case_result["report_open_dispatch"] = {"status": "pass", "path": str(report_path.relative_to(ROOT)), "scope": "captured Qt URL dispatch; external browser rendering not observed"}
            case_result["bundle"] = str(window.last_bundle.relative_to(ROOT))
            case_result["last_values"] = samples[-1]["values"][case_id]
            if case_id == "38":
                assert latest(case_id)["QUALITY"] == "STALE" and latest(case_id)["ACQ:ENABLE"] == 0
                first_bundle = window.last_bundle
                wait_for(lambda: fresh(case_id, allow_stopped_optical=True), "recent stopped optical sample before retry")
                case_result["retry_apply_preconditions"] = apply_observation(case_id)
                window.run_example_button.click()
                assert window.active_example is not None, "Explicit retry must restart stopped optical acquisition"
                wait_for(lambda: window.example_result is not None, "case 38 stale retry", 65)
                assert window.example_result["status"] == "pass", window.example_result
                window.selected_save_button.click()
                assert window.last_bundle != first_bundle
                retry_manifest, retry_samples = reopen(window.last_bundle)
                assert retry_samples and retry_manifest["samples"] == len(retry_samples)
                with patch("epics_lab.ui.QDesktopServices.openUrl", return_value=True) as open_url:
                    window.selected_open_button.click()
                    assert open_url.call_count == 1
                    assert Path(open_url.call_args.args[0].toLocalFile()) == window.last_bundle / "report.html"
                case_result["stale_retry"] = {"status": "pass", "initial_quality": "STALE", "bundle": str(window.last_bundle.relative_to(ROOT)), "report_open_dispatch": "captured exact Qt report URL"}
            if case_id in {"15", "25", "2", "29", "34", "36", "40"}:
                window.grab().save(str(destination / f"case-{case_id}.png"))
            print("PASS case", case_id, flush=True)
        window.lesson.setCurrentIndex(0)
        wait_for(lambda: set(window.snapshots[-1]["values"]) == {"1", "6"} if window.snapshots else False, "L001 preserved")
        before = latest("6")["EVENT:COUNT"]
        wait_for(lambda: fresh("1") and fresh("6"), "L001 fresh before enabling")
        window.enable()
        wait_for(lambda: window.red_button.isEnabled() and fresh("1") and fresh("6"), "L001 output controls")
        window.red_button.click()
        window.green_button.click()
        wait_for(lambda: latest("1")["RED:ACK"] == 25 and latest("1")["GREEN:ACK"] == 75, "L001 named LEDs")
        wait_for(lambda: window.press_once_button.isEnabled(), "button released")
        window.press_once_button.click()
        wait_for(lambda: latest("6")["EVENT:COUNT"] == before + 1 and not window.press_busy, "L001 counted press")
        receipt["first_lesson_preserved"] = "pass"
        last_id = selected_cases[-1]
        choose(last_id)
        wait_for(lambda: bool(latest(last_id)), "restore named case")
        bundle = ROOT / receipt["cases"][last_id]["bundle"]
        window.reopen_from(bundle)
        assert window.worker is None and window.process is None
        assert window.read_only is True
        forbidden_resave = destination / "forbidden-resave"
        try:
            window.save_to(forbidden_resave)
        except ValueError as error:
            assert "Read-only" in str(error)
        else:
            raise AssertionError("Read-only reopened records must reject saving as a new live run")
        assert not forbidden_resave.exists()
        receipt["reopened_read_only_save_rejected"] = "pass"
        journal = ROOT / ".runtime/commands.jsonl"
        before = journal.read_bytes()
        status_before = window.status.text()
        end = time.monotonic() + 1.2
        while time.monotonic() < end:
            app.processEvents()
            time.sleep(.03)
        assert window.status.text() == status_before
        assert journal.read_bytes() == before
        receipt["save_reopen_no_replay"] = "pass"
        receipt["status"] = "pass"
    except Exception as error:
        receipt["status"] = "failed"
        receipt["error"] = str(error)
        receipt["traceback"] = traceback.format_exc()
        if window.snapshots:
            receipt["last_snapshot"] = window.snapshots[-1]
        window.grab().save(str(destination / "failure.png"))
        raise
    finally:
        window.stop_simulation()
        window.close()
        receipt["qt_slot_exceptions"] = slot_errors
        sys.excepthook = previous_exception_hook
        (destination / "receipt.json").write_text(json.dumps(receipt, indent=2, ensure_ascii=False) + "\n")
        print(destination, flush=True)


if __name__ == "__main__":
    main()
