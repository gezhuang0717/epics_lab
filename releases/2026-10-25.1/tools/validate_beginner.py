"""Bounded native Qt first-lesson check; not a fresh-user or hardware trial."""

import hashlib
import json
import re
import shutil
import socket
import sys
import time
import traceback
from datetime import datetime, timezone
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from PySide6.QtWidgets import QApplication, QPushButton
from epics_lab import ui
from epics_lab.config import load
from epics_lab.recording import reopen


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def ports_available(config):
    result = {}
    for name, kind, port in (
        ("ioc_tcp", socket.SOCK_STREAM, config["port"]),
        ("ioc_udp", socket.SOCK_DGRAM, config["port"]),
        ("repeater_udp", socket.SOCK_DGRAM, config["repeater_port"]),
    ):
        with socket.socket(socket.AF_INET, kind) as probe:
            probe.bind(("127.0.0.1", port))
        result[name] = {"port": port, "available": True}
    return result


def main():
    if shutil.disk_usage(ROOT).free < 4 * 2**30:
        raise RuntimeError("Preserve at least 4 GiB free before native workflow validation")
    config_path = ROOT / "examples/first_lesson.json"
    config = load(config_path)
    evidence = ROOT / "evidence" / datetime.now(timezone.utc).strftime("beginner-%Y%m%d-%H%M%S-%f")
    evidence.mkdir(parents=True)
    receipt = {
        "evidence_class": "NATIVE_QT_PROGRAMMATIC_FIRST_LESSON",
        "fresh_user_timing": "not_measured",
        "physical_hardware": "unverified_not_used",
        "browser_rendering": "not_tested_by_this_script",
        "url_dispatch": "QDesktopServices captured at UI module boundary; no browser launched",
        "config": str(config_path.relative_to(ROOT)),
        "config_sha256": digest(config_path),
        "source_sha256": {name: digest(ROOT / name) for name in (
            "epics_lab/ui.py", "epics_lab/model.py", "epics_lab/recording.py", "tools/validate_beginner.py")},
        "checks": {},
        "screenshots": {},
        "status": "running",
    }
    captured_urls = []
    warnings = []
    forbidden_dialogs = []
    app = QApplication.instance() or QApplication(sys.argv)
    window = ui.Window(config, config_path)
    window.show()

    def spin(seconds):
        deadline = time.monotonic() + seconds
        while time.monotonic() < deadline:
            app.processEvents()
            time.sleep(0.02)
        app.processEvents()

    def wait_for(label, predicate, seconds=20):
        deadline = time.monotonic() + seconds
        while time.monotonic() < deadline:
            app.processEvents()
            if predicate():
                return
            time.sleep(0.03)
        raise AssertionError(f"{label}: timed out; {window.status.text()}")

    def latest(case, suffix):
        return window.snapshots[-1]["values"][case][suffix] if window.snapshots else None

    def button(prefix):
        matches = [item for item in window.findChildren(QPushButton) if item.text().startswith(prefix)]
        assert len(matches) == 1, (prefix, [item.text() for item in matches])
        return matches[0]

    def screenshot(name):
        app.processEvents()
        path = evidence / f"{name}.png"
        assert window.grab().save(str(path)), f"Screenshot failed: {path}"
        receipt["screenshots"][name] = {"path": str(path.relative_to(ROOT)), "sha256": digest(path),
                                          "window_logical_size": [window.width(), window.height()]}
        return path

    def capture_url(url):
        captured_urls.append(url.toLocalFile())
        return True

    def unexpected_dialog(*args, **kwargs):
        forbidden_dialogs.append("file_dialog_requested")
        raise AssertionError("First-run save must not request a file dialog")

    def capture_warning(*args, **kwargs):
        warnings.append(str(args[2]) if len(args) > 2 else str(args))
        return 0

    def displayed_values():
        return {(window.table.item(row, 0).text(), window.table.item(row, 1).text()):
                window.table.item(row, 2).text() for row in range(window.table.rowCount())}

    facade = SimpleNamespace(openUrl=capture_url)
    dialogs = SimpleNamespace(getSaveFileName=unexpected_dialog, getExistingDirectory=unexpected_dialog)
    message_box = SimpleNamespace(warning=capture_warning)
    try:
        receipt["ports_before"] = ports_available(config)
        with patch.object(ui, "QDesktopServices", facade), patch.object(ui, "QFileDialog", dialogs), patch.object(ui, "QMessageBox", message_box):
            spin(0.25)
            assert set(window.selected()) == {"1", "6"}
            assert not window.technical.isVisible() and not window.advanced_button.isChecked()
            for control in (window.red_button, window.green_button, window.press_once_button, window.first_save_button, window.first_open_button):
                assert not control.isEnabled(), control.text()
            screenshot("startup")
            receipt["checks"]["initial_simple_panel_controls_disabled"] = "pass"

            window.start_button.click()
            wait_for("both cases GOOD", lambda: latest("1", "QUALITY") == "GOOD" and latest("6", "QUALITY") == "GOOD")
            assert latest("1", "MODE") == "SIM" and latest("6", "MODE") == "SIM"
            assert latest("6", "EVENT:COUNT") == 0
            baseline_snapshots = len(window.snapshots)
            spin(1.5)
            assert len(window.snapshots) > baseline_snapshots
            assert all(sample["values"]["6"]["EVENT:COUNT"] == 0 for sample in window.snapshots)
            receipt["checks"]["idle_button_zero_stable_1_5_seconds"] = "pass"

            button("Enable outputs").click()
            wait_for("outputs enabled", lambda: latest("1", "ENABLED") == 1)
            wait_for("LED controls enabled", lambda: window.red_button.isEnabled() and window.green_button.isEnabled())
            window.red_button.click()
            wait_for("red acknowledged 25", lambda: latest("1", "RED:ACK") == 25)
            window.green_button.click()
            wait_for("green acknowledged 75", lambda: latest("1", "GREEN:ACK") == 75)
            assert "25%" in window.red_light.text() and "75%" in window.green_light.text()
            receipt["checks"]["named_buttons_led_ack_25_75"] = "pass"

            window.press_once_button.click()
            wait_for("first press and release finished", lambda: latest("6", "EVENT:COUNT") == 1 and not window.press_busy)
            assert latest("6", "BUTTON:STATE") == 0, "Ready must follow sampled button release"
            window.press_once_button.click()
            wait_for("second press and release finished", lambda: latest("6", "EVENT:COUNT") == 2 and not window.press_busy)
            assert latest("6", "BUTTON:STATE") == 0, "Ready must follow sampled button release"
            assert window.button_count.text().endswith("\n2")
            receipt["checks"]["press_release_once_two_separate_clicks_count_1_then_2"] = "pass"

            existing = set((ROOT / "outputs").glob("first-lesson-*"))
            window.first_save_button.click()
            assert not warnings and not forbidden_dialogs, (warnings, forbidden_dialogs)
            first_bundle = window.last_bundle
            assert first_bundle and first_bundle not in existing and first_bundle.parent == ROOT / "outputs"
            assert first_bundle.name.startswith("first-lesson-")
            assert str(first_bundle) in window.path_label.text()
            manifest, saved = reopen(first_bundle)
            assert manifest["state"] == "complete" and saved[-1]["values"]["6"]["EVENT:COUNT"] == 2
            assert saved[-1]["values"]["1"]["RED:ACK"] == 25 and saved[-1]["values"]["1"]["GREEN:ACK"] == 75
            assert (first_bundle / "report.html").is_file()
            window.first_save_button.click()
            assert not warnings and not forbidden_dialogs, (warnings, forbidden_dialogs)
            bundle = window.last_bundle
            assert bundle != first_bundle and bundle not in existing
            manifest, saved = reopen(bundle)
            assert (bundle / "report.html").is_file()
            report_html = (bundle / "report.html").read_text()
            report_text = " ".join(re.sub(r"<[^>]+>", " ", report_html).split())
            for visible_text in ("Your saved first lesson", "25% ACK", "75% ACK", "Button count / 按键计数 2"):
                assert visible_text in report_text, f"Saved result summary missing: {visible_text}"
            receipt["checks"]["saved_report_first_lesson_cards_red25_green75_count2"] = "pass"
            receipt["saved_report_sha256"] = digest(bundle / "report.html")
            assert all(step in window.first_progress for step in ("Start", "Enable", "Red", "Green", "Press", "Save"))
            receipt["checks"]["quick_save_two_unique_output_folders_no_dialog"] = "pass"
            receipt["bundles"] = [str(item.relative_to(ROOT)) for item in (first_bundle, bundle)]
            window.first_open_button.click()
            assert Path(captured_urls[-1]) == bundle / "report.html"
            receipt["checks"]["open_my_result_actual_handler"] = captured_urls[-1]
            completed = screenshot("completed-lesson")

            button("Guide").click()
            assert Path(captured_urls[-1]) == ROOT / "site/first-steps_en.html"
            assert Path(captured_urls[-1]).is_file(), captured_urls[-1]
            window.language_button.click()
            button("Guide").click()
            assert window.language == "zh" and Path(captured_urls[-1]) == ROOT / "site/first-steps_zh.html"
            assert Path(captured_urls[-1]).is_file(), captured_urls[-1]
            receipt["checks"]["combined_guide_en_zh_actual_handlers"] = "pass"
            window.advanced_button.click()
            assert window.technical.isVisible()
            window.advanced_button.click()
            assert not window.technical.isVisible()
            receipt["checks"]["advanced_table_toggle"] = "pass"

            button("STOP / ").click()
            wait_for("STOP acknowledged", lambda: latest("1", "RED:ACK") == 0 and latest("1", "GREEN:ACK") == 0 and latest("1", "ENABLED") == 0)
            receipt["checks"]["stop_button_zero_ack_and_disabled"] = "pass"
            spin(1.3)
            journal = ROOT / ".runtime/commands.jsonl"
            before_journal = journal.read_bytes()
            before_commands = list(window.commands)
            live_pid = window.process.pid
            assert window.worker is not None and window.process.poll() is None
            window.reopen_from(bundle)
            assert window.worker is None and window.process is None
            assert journal.read_bytes() == before_journal and window.commands == before_commands
            assert "no commands replayed" in window.status.text()
            saved_display = displayed_values()
            assert saved_display[("1", "RED:ACK")] == "25.0" and saved_display[("1", "GREEN:ACK")] == "75.0"
            assert saved_display[("6", "EVENT:COUNT")] == "2"
            spin(1.1)
            after_display = displayed_values()
            changed = {f"{case}:{suffix}": {"saved": expected, "later": after_display.get((case, suffix))}
                       for (case, suffix), expected in saved_display.items()
                       if after_display.get((case, suffix)) != expected}
            assert not changed, f"Saved display overwritten after reopen: {changed}"
            assert "no commands replayed" in window.status.text(), window.status.text()
            assert "25%" in window.red_light.text() and "75%" in window.green_light.text()
            assert window.button_count.text().endswith("\n2")
            assert journal.read_bytes() == before_journal and window.commands == before_commands
            assert not window.first_save_button.isEnabled() and window.first_open_button.isEnabled()
            receipt["checks"]["reopen_while_live_stops_worker_ioc_persists_saved_display_no_replay"] = "pass"
            receipt["stopped_owned_ioc_pid"] = live_pid
            receipt["journal_sha256_after_reopen"] = digest(journal)
            screenshot("reopened")
            window.first_open_button.click()
            assert Path(captured_urls[-1]) == bundle / "report.html"
            receipt["checks"]["open_saved_result_after_stop"] = "pass"
            button("Stop simulation").click()
            assert window.worker is None and window.process is None
            window.close()
            spin(0.2)
            receipt["ports_after"] = ports_available(config)
            receipt["captured_urls"] = captured_urls
            receipt["warnings"] = warnings
            receipt["file_dialogs_requested"] = forbidden_dialogs
            asset = ROOT / "site/assets/first-lesson.png"
            shutil.copy2(completed, asset)
            receipt["site_screenshot"] = {"path": str(asset.relative_to(ROOT)), "sha256": digest(asset)}
            receipt["status"] = "pass"
    except Exception as error:
        receipt["status"] = "failed"
        receipt["error"] = f"{type(error).__name__}: {error}"
        receipt["traceback"] = traceback.format_exc()
        receipt["last_snapshot"] = window.snapshots[-1] if window.snapshots else None
        receipt["requested_commands"] = list(window.commands)
        receipt["press_busy"] = window.press_busy
        receipt["status_text"] = window.status.text()
        screenshot("failure")
        raise
    finally:
        window.stop_simulation()
        window.close()
        app.processEvents()
        if "ports_after" not in receipt:
            try:
                receipt["ports_after_cleanup"] = ports_available(config)
            except OSError as error:
                receipt["cleanup_port_error"] = str(error)
        receipt["finished_utc"] = datetime.now(timezone.utc).isoformat()
        (evidence / "receipt.json").write_text(json.dumps(receipt, indent=2) + "\n")
        print(evidence, flush=True)


if __name__ == "__main__":
    main()
