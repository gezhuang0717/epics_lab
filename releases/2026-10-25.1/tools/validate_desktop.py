import json
import os
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from PySide6.QtWidgets import QApplication
from epics_lab.config import load
from epics_lab.ui import Window


def main():
    app = QApplication.instance() or QApplication(sys.argv)
    window = Window(load())
    window.show()
    evidence = ROOT / "evidence" / time.strftime("desktop-%Y%m%d-%H%M%S", time.gmtime())
    evidence.mkdir()
    receipt = {"evidence_class": "NATIVE_QT_PROGRAMMATIC_WORKFLOW", "fresh_user_timing": "not_measured", "cases": {}}

    def wait_for(predicate, timeout=15):
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            app.processEvents()
            if predicate():
                return
            time.sleep(0.03)
        raise AssertionError("Desktop task timed out: " + window.status.text())

    try:
        window.start_button.click()
        wait_for(lambda: bool(window.snapshots))
        assert set(window.snapshots[-1]["values"]) == {"1", "6"}
        window.enable()
        window.target.setCurrentText("1")
        window.suffix.setCurrentText("RED:SET")
        window.value.setText("60")
        window.apply_button.click()
        wait_for(lambda: window.snapshots[-1]["values"]["1"]["RED:ACK"] == 60)
        window.press(0)
        time.sleep(0.3)
        window.press(1)
        wait_for(lambda: window.snapshots[-1]["values"]["6"]["EVENT:COUNT"] >= 1)
        window.grab().save(str(evidence / "first-lesson.png"))
        bundle = window.save_to(evidence / "run-bundle")
        receipt["first_lesson"] = "pass"
        receipt["bundle"] = str(bundle.relative_to(ROOT))
        window.fault.setCurrentText("disconnect")
        wait_for(lambda: window.snapshots[-1]["values"]["1"]["QUALITY"] == "DISCONNECTED")
        window.fault.setCurrentText("normal")
        wait_for(lambda: window.snapshots[-1]["values"]["1"]["QUALITY"] == "GOOD")
        assert window.snapshots[-1]["values"]["1"]["ENABLED"] == 0
        receipt["disconnect_recovery_no_rearm"] = "pass"
        for index in range(1, window.lesson.count()):
            window.lesson.setCurrentIndex(index)
            selected = set(window.selected())
            wait_for(lambda: bool(window.snapshots) and set(window.snapshots[-1]["values"]) == selected)
            receipt["cases"][next(iter(selected))] = "native_panel_sample_displayed"
        window.stop_simulation()
        assert window.worker is None and window.process is None
        journal = ROOT / ".runtime/commands.jsonl"
        before = journal.read_bytes()
        window.reopen_from(bundle)
        app.processEvents()
        assert journal.read_bytes() == before
        receipt["save_stop_reopen_no_commands"] = "pass"
        window.language_button.click()
        assert window.language == "zh"
        window.grab().save(str(evidence / "reopened-chinese.png"))
        receipt["status"] = "pass"
    except Exception as error:
        receipt["status"] = "failed"
        receipt["error"] = str(error)
        window.grab().save(str(evidence / "failure.png"))
        raise
    finally:
        window.stop_simulation()
        window.close()
        (evidence / "receipt.json").write_text(json.dumps(receipt, indent=2) + "\n")
        print(evidence)


if __name__ == "__main__":
    main()
