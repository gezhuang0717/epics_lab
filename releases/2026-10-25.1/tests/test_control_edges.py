"""Offline Qt regressions for control boundaries; no IOC or network is started.

Use real widgets and the real worker dispatcher with a fake CA client. Saved-run
loading is mocked so these checks do not create or mutate recording bundles.
"""
from __future__ import annotations

from copy import deepcopy
from datetime import datetime, timezone
import os
from pathlib import Path
import queue
import time
import unittest
from unittest import mock

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PySide6.QtWidgets import QApplication

from epics_lab.catalogue import specs
from epics_lab.config import load
from epics_lab.ioc import ROOT
from epics_lab.model import Device
from epics_lab.ui import Worker
from epics_lab.workbench import Workbench


def source_snapshot(case_id, generation=0, fixture=64, age=0):
    now = time.time()
    device = Device(case_id, now=now - 0.4)
    if "ENABLE" in specs(case_id):
        device.write("ENABLE", 1, now - 0.3)
    device.write("SIM:INPUT", fixture, now - 0.2)
    device.tick(now)
    values = deepcopy(device.values)
    if age:
        # Reproduce a frozen publication that still incorrectly says GOOD.
        values["QUALITY"] = "GOOD"
        values["TIMESTAMP"] = datetime.fromtimestamp(now - age, timezone.utc).isoformat()
        values["AGE"] = age
    return {"timestamp": now, "values": {case_id: values}, "selection_generation": generation}


class FakeWorker:
    def __init__(self):
        self.commands = queue.Queue()
        self.safety_commands = queue.Queue()
        self.stop_requests = []
        self.selected = []
        self.selection_generation = 0
        self.running = True

    def prioritize_stops(self, cases):
        self.stop_requests.append(tuple(cases))

    def wait(self, milliseconds):
        return True

    def isRunning(self):
        return False


class ControlEdgeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        self.config = load(ROOT / "examples/sim.json")

    def window(self, case_id="1"):
        window = Workbench(self.config)
        index = next(index for index in range(window.lesson.count()) if window.lesson.itemData(index) == [case_id])
        window.lesson.setCurrentIndex(index)
        self.addCleanup(window.close)
        return window

    def test_priority_stop_drops_pending_writes_and_dispatches_before_new_requests(self):
        worker = Worker(self.config)
        worker.selection_generation = 7
        worker.commands.put(("1", "RED:SET", 99))
        worker.commands.put(("35", "SPEED:SET", 100))
        worker.prioritize_stops(["1", "35"])
        self.assertTrue(worker.commands.empty(), "Old output requests must not survive STOP")
        worker.commands.put(("1", "SIM:INPUT", 12))
        writes, updates = [], []
        worker.updated.connect(updates.append)

        class FakeClient:
            def __init__(self, config):
                self.closed = False

            def write(self, case_id, suffix, value):
                writes.append((case_id, suffix, value))

            def snapshot(self, cases, cancelled=None):
                worker.running = False
                return {case_id: source_snapshot(case_id)["values"][case_id] for case_id in cases}

            def close(self):
                self.closed = True

        with mock.patch("epics_lab.ui.Client", FakeClient):
            # Calling run synchronously tests dispatch order without a CA thread.
            worker.run()
        self.assertEqual(writes, [("1", "STOP", 1), ("35", "STOP", 1), ("1", "SIM:INPUT", 12)])
        self.assertEqual(updates[0]["selection_generation"], 7)

    def test_selection_change_stops_outputs_and_rejects_old_or_wrong_case_frames(self):
        window = self.window("15")
        worker = FakeWorker()
        window.worker = worker
        old_generation = window.selection_generation
        old_frame = source_snapshot("15", old_generation)
        window.snapshots = [old_frame]
        window.commands = [{"case_id": "15", "suffix": "SIM:INPUT", "value": 64}]
        index = next(index for index in range(window.lesson.count()) if window.lesson.itemData(index) == ["25"])
        window.lesson.setCurrentIndex(index)
        self.assertTrue(worker.stop_requests, "Switching the visible lesson must stop hidden outputs")
        self.assertGreater(window.selection_generation, old_generation)
        self.assertEqual(worker.selection_generation, window.selection_generation)
        self.assertEqual(worker.selected, ["25"])
        self.assertEqual(window.snapshots, [])
        self.assertEqual(window.commands, [])

        window.update_values(old_frame)
        window.update_values(source_snapshot("15", window.selection_generation))
        self.assertEqual(window.snapshots, [], "Neither a stale generation nor another case may enter the new run")
        window.update_values(source_snapshot("25", window.selection_generation))
        self.assertEqual(len(window.snapshots), 1)
        self.assertEqual(set(window.snapshots[-1]["values"]), {"25"})

    def test_reopen_replaces_live_buffers_clears_pass_and_refuses_resaving_readonly(self):
        window = self.window("15")
        run_a = source_snapshot("15", window.selection_generation, fixture=64)
        run_b = source_snapshot("15", window.selection_generation, fixture=192)
        window.snapshots = [run_a]
        window.commands = [{"case_id": "15", "value": 64}]
        window.example_result = {"status": "pass", "case_id": "15", "example": "run-a"}
        with mock.patch("epics_lab.ui.reopen", return_value=({"samples": 1}, [run_b])):
            window.reopen_from(ROOT / "outputs" / "offline-fixture-b")
        self.assertTrue(window.read_only)
        self.assertEqual(window.snapshots, [run_b])
        self.assertEqual(window.commands, [])
        self.assertIsNone(window.example_result, "A PASS from live run A must not be attached to reopened run B")
        self.assertEqual(window.snapshots[-1]["values"]["15"]["ADC:RAW"], 192)
        with mock.patch("epics_lab.ui.save_bundle") as save:
            with self.assertRaises(ValueError):
                window.save_to(ROOT / "outputs" / "must-not-be-created-readonly")
            save.assert_not_called()

    def test_apply_example_refuses_client_error_and_old_good_source_before_any_request(self):
        window = self.window("1")
        worker = FakeWorker()
        window.worker = worker
        window.snapshots = [source_snapshot("1", window.selection_generation)]
        window.worker_failed("Publication stopped")
        window.apply_example()
        self.assertTrue(worker.commands.empty())
        self.assertIsNone(window.active_example)

        window.client_error = None
        window.snapshots = [source_snapshot("1", window.selection_generation, age=8)]
        window.apply_example()
        self.assertTrue(worker.commands.empty())
        self.assertIsNone(window.active_example)
        self.assertTrue(window.client_error)

    def test_each_example_send_rechecks_source_and_stops_before_late_output_requests(self):
        window = self.window("1")
        worker = FakeWorker()
        window.worker = worker
        window.snapshots = [source_snapshot("1", window.selection_generation, age=8)]
        window.active_example = {"example": window.scenario.currentData(), "case_id": "1", "step": 0,
                                 "stage": "send", "generation": window.start_generation}
        window._advance_example(window.run_token)
        self.assertTrue(worker.commands.empty(), "No output request may be queued from an expired GOOD sample")
        self.assertTrue(worker.stop_requests)
        self.assertIsNone(window.active_example)
        self.assertEqual(window.example_result["status"], "failed")

    def test_manual_requests_are_blocked_after_error_but_priority_stop_remains_available(self):
        window = self.window("1")
        worker = FakeWorker()
        window.worker = worker
        window.snapshots = [source_snapshot("1", window.selection_generation)]
        window.worker_failed("Lost current source")
        window.command("1", "RED:SET", 75)
        self.assertTrue(worker.commands.empty())
        window.command("1", "STOP", 1)
        self.assertIn(("1",), worker.stop_requests)


if __name__ == "__main__":
    unittest.main()
