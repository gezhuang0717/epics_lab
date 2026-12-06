"""Bounded native Studio/localhost-CA validation, one QUICK project per process.

--layout-only uses Qt offscreen and issues no device commands. Native runs use
the Cocoa platform and show without taking foreground focus. Every failure keeps
its own receipt; a passing screenshot is the only source of studio-current.png.
"""
from __future__ import annotations

import argparse
import csv
from datetime import datetime, timezone
import fcntl
import hashlib
import json
import math
import os
from pathlib import Path
import shutil
import socket
import statistics
import subprocess
import sys
import time
import traceback
from unittest.mock import patch
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
PROJECT_IDS = ("supply_sweep", "vacuum_cycle", "thermal_response")
SOURCE_NAMES = (
    "epics_lab/studio.py", "epics_lab/projects.py", "epics_lab/lab_ui.py",
    "epics_lab/lab_client.py", "epics_lab/lab_models.py", "epics_lab/lab_ioc.py",
    "epics_lab/recording.py", "epics_lab/adapters.py", "epics_lab/ioc.py",
    "epics_lab/journal.py", "examples/lab_sim.json", "tools/validate_studio.py",
)


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def source_hashes():
    return {name: digest(ROOT / name) for name in SOURCE_NAMES}


def free_ports(port=6074, repeater=6075):
    for kind, number in ((socket.SOCK_STREAM, port), (socket.SOCK_DGRAM, port), (socket.SOCK_DGRAM, repeater)):
        with socket.socket(socket.AF_INET, kind) as probe:
            probe.bind(("127.0.0.1", number))
    return True


def parse_csv(path):
    with Path(path).open(newline="") as stream:
        return list(csv.DictReader(stream))


def verify_export(bundle, definition):
    """Independent checks of serialized measurements, phase means and units."""
    from epics_lab.recording import reopen
    from epics_lab.projects import verify_project

    raw, snapshots = reopen(bundle)
    required = ("project-results.json", "project-events.jsonl", "project-points.csv",
                "project-trace.csv", "project-trend.svg", "project-report.html", "project-manifest.json")
    assert snapshots and raw["samples"] == len(snapshots)
    assert all((bundle / name).is_file() and (bundle / name).stat().st_size for name in required)
    result = json.loads((bundle / "project-results.json").read_text())
    assert verify_project(bundle) == result
    manifest = json.loads((bundle / "project-manifest.json").read_text())
    assert result["project_id"] == definition["id"] and result["profile"] == "QUICK"
    assert result["state"] == "COMPLETED" and result["stop_confirmed"] is True
    assert manifest["state"] == "complete" and manifest["project_state"] == "COMPLETED"
    assert manifest["base_manifest_sha256"] == digest(bundle / "manifest.json")
    assert manifest["base_files"] == raw["files"]
    for name, expected in manifest["files"].items():
        path = bundle / name
        assert path.resolve().is_relative_to(bundle.resolve()) and digest(path) == expected, name
    assert manifest["definition"]["id"] == definition["id"]
    encoded_definition = json.dumps(manifest["definition"], sort_keys=True, allow_nan=False).encode()
    assert hashlib.sha256(encoded_definition).hexdigest() == manifest["definition_sha256"]
    points, trace = result["points"], result["trace"]
    assert [point["phase_id"] for point in points] == [phase["id"] for phase in definition["phases"]]
    assert trace and len({(row["source_heartbeat"], row["source_timestamp"]) for row in trace}) == len(trace)
    assert all(row["quality"] == "GOOD" and math.isfinite(row["elapsed_s"]) for row in trace)
    assert all(second["elapsed_s"] >= first["elapsed_s"] for first, second in zip(trace, trace[1:]))
    csv_points, csv_trace = parse_csv(bundle / "project-points.csv"), parse_csv(bundle / "project-trace.csv")
    assert len(csv_points) == len(points) and len(csv_trace) == len(trace)
    numeric_suffixes = [item["suffix"] for item in definition["observables"]
                        if isinstance(next((row["values"].get(item["suffix"]) for row in trace), None), (int, float))]
    for point, row, phase in zip(points, csv_points, definition["phases"]):
        held = [sample for sample in trace if sample["phase_id"] == phase["id"] and sample["stage"] == "holding"]
        assert len(held) == point["samples"] >= phase["minimum_samples"]
        assert point["hold_duration_s"] >= phase["hold_s"]["QUICK"]
        assert point["source_hold_duration_s"] >= phase["hold_s"]["QUICK"]
        assert math.isclose(point["source_hold_duration_s"], held[-1]["source_timestamp"]-point["source_hold_started"], abs_tol=1e-7)
        assert math.isclose(float(row["source_hold_s"]), point["source_hold_duration_s"], abs_tol=1e-7)
        assert row["phase_id"] == phase["id"] and int(row["samples"]) == len(held)
        assert json.loads(row["requested_json"]) == point["requested"] == phase["commands"]
        for suffix in numeric_suffixes:
            mean = statistics.fmean(sample["values"][suffix] for sample in held)
            assert math.isclose(point["means"][suffix], mean, rel_tol=1e-11, abs_tol=1e-11), (phase["id"], suffix)
            unit = next(item["unit"] for item in definition["observables"] if item["suffix"] == suffix)
            assert math.isclose(float(row[f"mean:{suffix} [{unit}]"]), mean, rel_tol=1e-11, abs_tol=1e-11)
    for sample, row in zip(trace, csv_trace):
        assert row["phase_id"] == sample["phase_id"]
        assert float(row["source_timestamp"]) == sample["source_timestamp"]
        for observable in definition["observables"]:
            suffix, unit = observable["suffix"], observable["unit"]
            if suffix in numeric_suffixes:
                assert math.isclose(float(row[f"{suffix} [{unit}]"]), sample["values"][suffix], rel_tol=1e-11, abs_tol=1e-11)
            else:
                assert row[f"{suffix} [{unit}]"] == str(sample["values"][suffix])
    physics = {}
    by_phase = {point["phase_id"]: point for point in points}
    if definition["family"] == "SUPPLY":
        plateau_checks = []
        for point in points:
            request, measured = point["requested"], point["means"]
            target = min(request["VOLTAGE:CMD"], request["CURRENT:LIMIT"] * request["LOAD:OHM"])
            assert abs(measured["VOLTAGE:RB"] - target) <= .035
            assert abs(measured["CURRENT:RB"] - measured["VOLTAGE:RB"] / request["LOAD:OHM"]) <= .0035
            assert abs(measured["POWER:RB"] - measured["VOLTAGE:RB"] * measured["CURRENT:RB"]) <= .04
            mode = "CC" if request["VOLTAGE:CMD"] > request["CURRENT:LIMIT"] * request["LOAD:OHM"] else "CV"
            assert point["last_values"]["REGULATION"] == mode
            plateau_checks.append({"phase": point["phase_id"], "target_v": target, "voltage_v": measured["VOLTAGE:RB"], "current_a": measured["CURRENT:RB"], "power_w": measured["POWER:RB"], "regulation": mode})
        assert math.isclose(by_phase["v2"]["means"]["CURRENT:RB"], .2, abs_tol=.0035)
        assert math.isclose(by_phase["v10"]["means"]["VOLTAGE:RB"], 4, abs_tol=.035)
        assert math.isclose(by_phase["higher_limit"]["means"]["VOLTAGE:RB"], 8, abs_tol=.035)
        physics = {"kind": "measured_plateaus_ohms_law_current_limit_power", "points": plateau_checks}
    elif definition["family"] == "VACUUM":
        last = {key: point["last_values"]["PRESSURE:RB"] for key, point in by_phase.items()}
        initial = result["initial_values"]["PRESSURE:RB"]
        assert 0 < last["pump_down"] < initial * .1
        assert last["leak"] > 10 * last["pump_down"]
        assert last["recover_leak"] < .2 * last["leak"]
        assert last["admit_gas"] > 4 * last["recover_leak"]
        assert last["recover_gas"] < .15 * last["admit_gas"]
        assert by_phase["admit_gas"]["last_values"]["FLOW:ACK"] == 2
        assert by_phase["admit_gas"]["last_values"]["VALVE:ACK"] == 1
        assert all(sample["values"]["PRESSURE:RB"] > 0 for sample in trace)
        physics = {"kind": "observed_pump_leak_admission_recovery_directions", "last_pressure_mbar": last}
    else:
        last = {key: point["last_values"]["TEMP:RB"] for key, point in by_phase.items()}
        assert 21.5 <= result["initial_values"]["TEMP:RB"] <= 22.5
        assert last["heat40"] > last["baseline"] + 5
        assert last["cool30"] < last["recover"]
        residuals = [abs(sample["values"]["ERROR:RB"] - (sample["values"]["SETPOINT:ACK"] - sample["values"]["TEMP:RB"]))
                     for sample in trace if sample["stage"] == "holding"]
        assert max(residuals) <= .5, max(residuals)
        assert all(0 <= sample["values"]["HEATER:RB"] <= 100 and -20 <= sample["values"]["TEMP:RB"] <= 90 for sample in trace)
        assert by_phase["cooling"]["requested"]["DISTURBANCE:CMD"] == -.3
        physics = {"kind": "bounded_transient_thermal_response", "last_temperature_degC": last, "maximum_error_identity_residual_degC": max(residuals), "equilibrium": "not_claimed_for_QUICK"}
    svg = ET.parse(bundle / "project-trend.svg").getroot()
    assert svg.tag.endswith("svg") and len(list(svg.iter())) > 10
    html = (bundle / "project-report.html").read_text()
    assert definition["title_en"] in html and definition["title_zh"] in html and "QUICK" in html
    assert "project-trend.svg" in html and "project-points.csv" in html
    # Reopening again after derived-file verification must retain raw integrity.
    reopened, after_samples = reopen(bundle)
    assert reopened["files"] == raw["files"] and len(after_samples) == len(snapshots)
    return {"raw_reopen_integrity": True, "project_manifest_hashes": True, "project_verifier": True, "derived_csv_json_consistency": True,
            "phase_count": len(points), "trace_rows": len(trace), "raw_snapshots": len(snapshots),
            "svg_html_present_and_parsed": True, "physics": physics}


def validate(args):
    if args.layout_only:
        os.environ["QT_QPA_PLATFORM"] = "offscreen"
    from PySide6.QtCore import Qt
    from PySide6.QtWidgets import QApplication
    from epics_lab.lab_models import FAMILIES, MODEL_INFO, load_config
    from epics_lab.projects import PROJECTS
    from epics_lab.studio import Studio

    assert shutil.disk_usage(ROOT).free >= 4 * 2**30, "Preserve4GiB free-space reserve"
    started = time.monotonic()
    folder = ROOT / "evidence" / f"studio-{datetime.now(timezone.utc).strftime('%Y%m%d-%H%M%S-%f')}-{args.project}"
    folder.mkdir()
    receipt = {"project_id": args.project, "profile": "QUICK", "status": "running", "checks": {},
               "evidence_class": "QT_OFFSCREEN_LAYOUT_ONLY" if args.layout_only else "NATIVE_STUDIO_ACTUAL_LOCALHOST_CA_SIM",
               "physical_hardware": "unverified_not_used", "fresh_user_timing": "not_measured",
               "url_dispatch_scope": "captured Qt dispatch; external browser rendering not observed",
               "source_sha256_at_start": source_hashes(), "ports": [6074, 6075]}
    slot_errors = []
    original_hook = sys.excepthook

    def exception_hook(error_type, error, error_traceback):
        slot_errors.append("".join(traceback.format_exception(error_type, error, error_traceback)))
        original_hook(error_type, error, error_traceback)

    sys.excepthook = exception_hook
    app = QApplication.instance() or QApplication([])
    window = None
    screenshot = None
    definition = PROJECTS[args.project]

    def spin(seconds):
        until = time.monotonic() + seconds
        while time.monotonic() < until:
            app.processEvents()
            assert not slot_errors, "Qt slot exception: " + "\n".join(slot_errors)
            time.sleep(.02)

    def wait(label, predicate, seconds=22):
        end = min(time.monotonic() + seconds, started + 135)
        while time.monotonic() < end:
            app.processEvents()
            assert not slot_errors, "Qt slot exception: " + "\n".join(slot_errors)
            if predicate():
                return
            if window.controller and str(window.controller.state) in {"FAILED", "CANCELLED"}:
                raise AssertionError(f"{label}: {window.controller.state}: {window.controller.reason}")
            time.sleep(.025)
        raise AssertionError(f"{label}: timeout; {window.studio_message.text()} / {window.status.text()}")

    def latest():
        return window.snapshots[-1]["values"].get(definition["family"], {}) if window.snapshots else {}

    def fresh():
        value = latest()
        return bool(window.source_fresh(definition["family"], value)
                    and time.time() - window.snapshots[-1]["timestamp"] < .5)

    try:
        config = load_config(ROOT / "examples/lab_sim.json")
        window = Studio(config, ROOT / "examples/lab_sim.json")
        window.setAttribute(Qt.WidgetAttribute.WA_ShowWithoutActivating, True)
        window.show()
        spin(.2)
        window.project_buttons[args.project].click()
        assert window.project_id == args.project and window.family() == definition["family"]
        assert not window.process and not window.worker
        assert not window.run_button.isEnabled() and not window.studio_enable.isEnabled()
        before = len(window.commands)
        window.profile.setCurrentIndex(window.profile.findData("QUICK"))
        assert window.profile.currentData() == "QUICK" and len(window.commands) == before
        assert window.project_heading.text() == definition["title_en"]
        window.lang_button.click()
        assert window.language == "zh" and window.project_heading.text() == definition["title_zh"]
        window.lang_button.click()
        assert window.language == "en" and window.project_heading.text() == definition["title_en"]
        receipt["checks"]["english_chinese_titles"] = True
        window.manual_nav.click()
        assert window.stack.currentIndex() == 1
        assert set(window.fields) == set(MODEL_INFO[definition["family"]]["controls"])
        window.project_buttons[args.project].click()
        assert window.stack.currentIndex() == 0 and len(window.commands) == before
        receipt["checks"]["manual_controls_access"] = True
        if args.layout_only:
            screenshot = folder / "layout.png"
            assert window.grab().save(str(screenshot))
            receipt["checks"]["no_ioc_no_device_commands"] = True
            receipt["status"] = "pass"
            return folder
        receipt["checks"]["ports_free_before"] = free_ports()
        window.studio_start.click()
        wait("First fresh actual CA snapshot", fresh, 35)
        assert all(window.snapshots[-1]["values"][family]["OUTPUT:ENABLED"] == 0 for family in FAMILIES)
        wait("Enable control ready", lambda: fresh() and window.studio_enable.isEnabled())
        window.studio_enable.click()
        wait("Explicit outputs enabled", lambda: fresh() and latest().get("OUTPUT:ENABLED") == 1 and window.run_button.isEnabled())
        receipt["checks"]["explicit_enable_before_project"] = True
        receipt["run_preconditions"] = {"wall_time": time.time(), "source_timestamp": latest()["TIMESTAMP"], "values": latest()}
        window.run_button.click()
        assert window.controller is not None and str(window.controller.state) in {"STARTING", "WAITING", "RUNNING"}, window.studio_message.text()
        wait("Project COMPLETED and auto-saved", lambda: str(window.controller.state) == "COMPLETED" and window.saved_terminal is not None, 110)
        assert window.saved_terminal != "save_failed", window.studio_message.text()
        assert window.last_bundle and window.last_bundle.is_dir()
        assert window.controller.results["stop_confirmed"] is True
        assert latest()["OUTPUT:ENABLED"] == 0
        receipt["checks"]["completed_stop_ack_autosave"] = True
        receipt["bundle"] = str(window.last_bundle.relative_to(ROOT))
        receipt["checks"]["results"] = verify_export(window.last_bundle, definition)
        assert window.point_table.rowCount() == len(definition["phases"])
        screenshot = folder / {"supply_sweep": "supply.png", "vacuum_cycle": "vacuum.png", "thermal_response": "thermal.png"}[args.project]
        spin(.12)
        assert window.grab().save(str(screenshot))
        receipt["screenshot"] = {"path": str(screenshot.relative_to(ROOT)), "sha256": digest(screenshot), "logical_size": [window.width(), window.height()]}
        with patch("epics_lab.studio.QDesktopServices.openUrl", return_value=True) as opened:
            window.studio_open.click()
            assert opened.call_count == 1
            assert Path(opened.call_args.args[0].toLocalFile()) == window.last_bundle / "project-report.html"
        receipt["checks"]["actual_report_url_dispatch"] = True
        window.studio_stop.click()
        wait("STOP all disables all families", lambda: fresh() and all(window.snapshots[-1]["values"][family]["OUTPUT:ENABLED"] == 0 for family in FAMILIES))
        bundle = window.last_bundle
        derivative = bundle / "project-points.csv"
        original_bytes = derivative.read_bytes()
        try:
            derivative.write_bytes(original_bytes + b"\ncorruption-probe\n")
            window.open_bundle(bundle)
            assert not window.read_only and window.worker is not None
            assert "Reopen failed" in window.studio_message.text() and "integrity failure" in window.studio_message.text()
        finally:
            derivative.write_bytes(original_bytes)
        assert digest(derivative) == json.loads((bundle / "project-manifest.json").read_text())["files"][derivative.name]
        receipt["checks"]["corrupted_derivative_reopen_refused_restored"] = True
        window.open_bundle(bundle)
        assert window.read_only and window.worker is None and window.process is None
        assert len(window.recorded_points) == len(definition["phases"])
        assert not window.run_button.isEnabled() and not window.studio_enable.isEnabled()
        journal = ROOT / ".runtime/lab-commands.jsonl"
        journal_before = journal.read_bytes()
        commands_before = len(window.commands)
        window.manual_nav.click()
        assert window.stack.currentIndex() == 1 and set(window.fields) == set(MODEL_INFO[definition["family"]]["controls"])
        window.apply_controls_button.click()
        window.studio_enable.click()
        window.run_button.click()
        spin(1.2)
        assert len(window.commands) == commands_before and journal.read_bytes() == journal_before
        assert window.read_only and window.worker is None and window.process is None
        receipt["checks"]["stop_reopen_read_only_no_replay"] = True
        receipt["checks"]["manual_controls_access_after_reopen"] = True
        receipt["status"] = "pass"
        return folder
    except BaseException as error:
        receipt["status"] = "failed"
        receipt["error"] = str(error)
        receipt["traceback"] = traceback.format_exc()
        if window:
            receipt["studio_message"] = window.studio_message.text()
            receipt["last_controller_state"] = str(window.controller.state) if window.controller else None
            receipt["last_controller_results"] = window.controller.results if window.controller else None
            receipt["last_snapshot"] = window.snapshots[-1] if window.snapshots else None
            window.grab().save(str(folder / "failure.png"))
        raise
    finally:
        if window:
            window.stop_simulation()
            window.close()
        receipt["qt_slot_errors"] = slot_errors
        receipt["source_sha256"] = source_hashes()
        receipt["source_changes_during_run"] = {name: {"start": before, "end": receipt["source_sha256"][name]}
            for name, before in receipt["source_sha256_at_start"].items() if before != receipt["source_sha256"][name]}
        if receipt["source_changes_during_run"]:
            receipt["status"] = "failed"
            receipt["error"] = "Source changed during validation; rerun after freeze"
        if not args.layout_only:
            try:
                receipt["checks"]["ports_released"] = free_ports()
                with (ROOT / ".runtime/instance.lock").open("r") as lock:
                    fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
                    fcntl.flock(lock, fcntl.LOCK_UN)
                receipt["checks"]["shared_owner_lock_released"] = True
            except Exception as error:
                receipt["status"] = "failed"
                receipt["cleanup_error"] = str(error)
        receipt["elapsed_s"] = time.monotonic() - started
        sys.excepthook = original_hook
        if receipt["status"] == "pass" and not args.layout_only and screenshot:
            current = ROOT / "evidence/studio-current.png"
            shutil.copyfile(screenshot, current)
            receipt["manual_image"] = {"path": str(current.relative_to(ROOT)), "sha256": digest(current)}
        (folder / "receipt.json").write_text(json.dumps(receipt, ensure_ascii=False, indent=2, allow_nan=False) + "\n")
        print(folder, flush=True)
        if receipt["status"] != "pass" and sys.exc_info()[0] is None:
            raise AssertionError(receipt.get("error", receipt.get("cleanup_error", "Studio validation failed")))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", choices=PROJECT_IDS, default="supply_sweep")
    parser.add_argument("--layout-only", action="store_true")
    parser.add_argument("--all", action="store_true", help="Run three projects sequentially in separate processes")
    args = parser.parse_args()
    if args.all:
        for project in PROJECT_IDS:
            command = [sys.executable, "-B", str(Path(__file__).resolve()), "--project", project]
            if args.layout_only:
                command.append("--layout-only")
            completed = subprocess.run(command, cwd=ROOT)
            if completed.returncode:
                return completed.returncode
        return 0
    validate(args)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
