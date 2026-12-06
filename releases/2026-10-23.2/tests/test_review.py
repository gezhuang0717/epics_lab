import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from epics_lab.client import Client
from epics_lab.config import DEFAULT, load
from epics_lab.recording import reopen, save_bundle


class ReviewRegressionTests(unittest.TestCase):
    def temporary_directory(self):
        context = tempfile.TemporaryDirectory(dir=Path(__file__).resolve().parent)
        self.addCleanup(context.cleanup)
        return Path(context.name)

    def test_unknown_configuration_schema_is_rejected(self):
        config_file = self.temporary_directory() / "config.json"
        config_file.write_text(json.dumps(DEFAULT | {"schema_version": 999}))
        with self.assertRaises(ValueError):
            load(config_file)

    def test_empty_integrity_file_map_is_rejected(self):
        directory = self.temporary_directory()
        (directory / "manifest.json").write_text(json.dumps({"schema_version": 1, "state": "complete", "files": {}, "samples": 1}))
        (directory / "scalars.jsonl").write_text(json.dumps({"timestamp": 1, "values": {"1": {"RED:ACK": 999}}}) + "\n")
        with self.assertRaises(ValueError):
            reopen(directory)

    def test_unknown_bundle_schema_is_rejected(self):
        directory = self.temporary_directory() / "bundle"
        save_bundle(directory, DEFAULT, [])
        manifest_file = directory / "manifest.json"
        manifest = json.loads(manifest_file.read_text())
        manifest["schema_version"] = 999
        manifest_file.write_text(json.dumps(manifest))
        with self.assertRaises(ValueError):
            reopen(directory)

    def test_integrity_file_symlink_cannot_leave_bundle(self):
        temporary = self.temporary_directory()
        directory = temporary / "bundle"
        save_bundle(directory, DEFAULT, [])
        config_file = directory / "config.json"
        outside = temporary / "outside.json"
        outside.write_bytes(config_file.read_bytes())
        config_file.unlink()
        config_file.symlink_to(outside)
        with self.assertRaises(ValueError):
            reopen(directory)

    def test_shutdown_discards_pending_writes_before_next_poll(self):
        try:
            from epics_lab import ui
        except ImportError:
            self.skipTest("PySide6 is unavailable")
        worker = ui.Worker(dict(DEFAULT))
        worker.msleep = lambda milliseconds: None
        writes = []
        polls = []
        closed = []

        class FakeClient:
            def __init__(self, config):
                pass

            def write(self, case_id, suffix, value):
                writes.append((case_id, suffix, value))
                worker.running = False

            def snapshot(self, cases, **kwargs):
                polls.append(cases)
                return {}

            def close(self, **kwargs):
                closed.append(True)

        worker.commands.put(("1", "RED:SET", 10))
        worker.commands.put(("1", "RED:SET", 90))
        with patch.object(ui, "Client", FakeClient):
            worker.run()
        self.assertEqual(writes, [("1", "RED:SET", 10)])
        self.assertEqual(polls, [])
        self.assertEqual(closed, [True])

    def test_snapshot_cancellation_stops_before_another_pv_read(self):
        cancelled = [False]
        reads = []

        class FakeContext:
            def get_pvs(self, *names):
                return tuple(object() for name in names)

        client = Client.__new__(Client)
        client.context = FakeContext()
        client.cache = {}

        def read(case_id, suffix):
            reads.append((case_id, suffix))
            cancelled[0] = True
            return 0

        client.read = read
        with self.assertRaises(RuntimeError):
            client.snapshot(["1", "6"], cancelled=lambda: cancelled[0])
        self.assertEqual(len(reads), 1)


if __name__ == "__main__":
    unittest.main()
