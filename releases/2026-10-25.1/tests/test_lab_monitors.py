"""LAB snapshots monitor once, retain wire values, and reject lost sources."""
from types import SimpleNamespace
import threading
import unittest
from unittest.mock import patch

from epics_lab.lab_client import LabClient
from epics_lab.lab_models import DEFAULT_CONFIG, LabSimulation, PREFIX


class FakePV:
    def __init__(self, value):
        self.value, self.callback = value, None
        self.channel_ready = threading.Event(); self.channel_ready.set()
        self.subscriptions = self.removed = 0

    def subscribe(self):
        self.subscriptions += 1
        return self

    def add_callback(self, callback):
        self.callback = callback
        self.publish(self.value)
        return 1

    def publish(self, value):
        self.value = value
        self.callback(self, SimpleNamespace(data=[value]))

    def remove_callback(self, token):
        assert token == 1
        self.removed += 1

    def read(self, **kwargs):
        raise AssertionError("A UI snapshot must not issue a per-PV read")


class LabMonitorTests(unittest.TestCase):
    def setUp(self):
        self.lab = LabSimulation()
        self.addCleanup(self.lab.close)
        self.values = self.lab.tick(.1)
        self.pvs = {PREFIX+family+":"+suffix: FakePV(value)
                    for family, fields in self.values.items() for suffix, value in fields.items()}
        self.context = SimpleNamespace(get_pvs=lambda *names: [self.pvs[name] for name in names],
                                       disconnect=lambda **kwargs: None)
        with patch("caproto.threading.client.Context", return_value=self.context), patch("epics_lab.lab_client.configure_network"):
            self.client = LabClient(DEFAULT_CONFIG)
        self.addCleanup(self.client.close)

    def test_repeated_snapshots_use_one_monitor_and_receive_new_values(self):
        for _ in range(10):
            self.assertEqual(self.client.snapshot(), self.values)
        self.assertTrue(all(pv.subscriptions == 1 for pv in self.pvs.values()))
        self.pvs[PREFIX+"VACUUM:PRESSURE:RB"].publish(.002)
        self.assertEqual(self.client.snapshot()["VACUUM"]["PRESSURE:RB"], .002)

    def test_stopped_heartbeat_rejected_but_intentional_fault_is_inspectable(self):
        for key in self.client._heartbeat_received:
            self.client._heartbeat_received[key] -= 2.
        with self.assertRaisesRegex(TimeoutError, "heartbeat stopped"):
            self.client.snapshot()
        for family in self.values:
            self.pvs[PREFIX+family+":FAULT:MODE"].publish(1)
            self.pvs[PREFIX+family+":QUALITY"].publish(b"STALE")
        self.assertTrue(all(fields["QUALITY"] == "STALE" for fields in self.client.snapshot().values()))

    def test_cancel_and_disconnect_do_not_return_cached_success(self):
        with self.assertRaisesRegex(RuntimeError, "cancelled"):
            self.client.snapshot(cancelled=lambda: True)
        next(iter(self.pvs.values())).channel_ready.clear()
        with patch("epics_lab.lab_client.time.monotonic", side_effect=[0., 7.]):
            with self.assertRaisesRegex(TimeoutError, "monitors unavailable"):
                self.client.snapshot()

    def test_close_removes_all_monitor_callbacks(self):
        self.client.close()
        self.assertTrue(all(pv.removed == 1 for pv in self.pvs.values()))
        self.client._subscriptions.clear()


if __name__ == "__main__":
    unittest.main()
