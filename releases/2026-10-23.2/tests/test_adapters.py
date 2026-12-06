import hashlib
import json
from pathlib import Path
import tempfile
import threading
import unittest

from epics_lab.adapters import (
    AcquisitionEvent, AcquisitionService, AdapterError, BusyError, CapabilityError,
    NativeEPICSContract, NumericalJob, OwnedSession, OwnershipError, RunBundleReference,
    SimulatedMotionCamera, SimulatedProcessIO, SimulatedSCPI, StaleReplyError,
    VIRTUAL_PROCESS_MAP, integration_status,
)


class SessionTests(unittest.TestCase):
    def setUp(self):
        self.now = 100.0
        self.session = OwnedSession(self.id(), clock=lambda: self.now)
        self.addCleanup(self.session.disconnect)

    def test_explicit_connection_and_duplicate_ownership(self):
        with self.assertRaises(AdapterError):
            self.session.begin("enable")
        self.session.connect()
        competitor = OwnedSession(self.id())
        with self.assertRaises(OwnershipError):
            competitor.connect()
        self.session.disconnect()
        competitor.connect()
        competitor.disconnect()

    def test_timeout_late_reply_cannot_acknowledge_newer_command(self):
        self.session.connect()
        expired = self.session.begin("old", timeout=0.5)
        self.now += 1
        current = self.session.begin("new", timeout=0.5)
        with self.assertRaises(StaleReplyError):
            self.session.complete(expired)
        self.assertIsNone(self.session.last_ack)
        self.session.complete(current)
        self.assertIs(self.session.last_ack, current)

    def test_disconnect_cancels_and_reconnect_has_no_replay(self):
        self.session.connect()
        previous = self.session.begin("motion")
        self.session.disconnect()
        self.session.connect()
        self.assertIsNone(self.session.last_ack)
        with self.assertRaises(StaleReplyError):
            self.session.complete(previous)
        current = self.session.begin("read")
        self.session.complete(current)

    def test_serialized_outstanding_command(self):
        self.session.connect()
        current = self.session.begin("first")
        failures = []

        def request():
            try:
                self.session.begin("second")
            except BusyError as error:
                failures.append(str(error))

        worker = threading.Thread(target=request)
        worker.start()
        worker.join(timeout=1)
        self.assertFalse(worker.is_alive())
        self.assertEqual(len(failures), 1)
        self.session.complete(current)

    def test_deadline_and_timeout_bounds(self):
        self.session.connect()
        for timeout in [0, -1, float("nan"), 61, True]:
            with self.assertRaises(ValueError):
                self.session.begin("bad", timeout)
        token = self.session.begin("late", 0.5)
        self.now += 0.501
        with self.assertRaises(StaleReplyError):
            self.session.complete(token)


class ProcessIOTests(unittest.TestCase):
    def setUp(self):
        self.adapter = SimulatedProcessIO(self.id())
        self.addCleanup(self.adapter.disconnect)

    def test_explicit_virtual_map_and_pressure_response(self):
        self.assertEqual([item.address for item in VIRTUAL_PROCESS_MAP], [0, 1, 2, 3, 4])
        self.adapter.connect()
        initial = self.adapter.snapshot()["PRESSURE"]
        self.adapter.write("PUMP", True)
        self.assertLess(self.adapter.step(1)["PRESSURE"], initial)
        self.adapter.write("PUMP", False)
        self.adapter.write("VALVE", True)
        self.adapter.write("FLOW", 10)
        self.assertGreater(self.adapter.step(1)["PRESSURE"], initial)

    def test_limits_inputs_and_reconnect_outputs(self):
        self.adapter.connect()
        with self.assertRaises(CapabilityError):
            self.adapter.write("PRESSURE", 1)
        with self.assertRaises(ValueError):
            self.adapter.write("VALVE", "off")
        with self.assertRaises(ValueError):
            self.adapter.write("FLOW", 10.1)
        self.adapter.write("VALVE", True)
        self.adapter.disconnect()
        self.adapter.connect()
        self.assertFalse(self.adapter.snapshot()["VALVE"])
        self.assertEqual(self.adapter.snapshot()["FLOW"], 0)


class InstrumentTests(unittest.TestCase):
    def test_33120a_omits_output_enable_and_second_channel(self):
        adapter = SimulatedSCPI("33120A", self.id())
        self.addCleanup(adapter.disconnect)
        adapter.connect()
        self.assertIsNone(adapter.snapshot()["output_enabled"])
        with self.assertRaises(CapabilityError):
            adapter.set_value(1, "output_enabled", False)
        with self.assertRaises(ValueError):
            adapter.set_value(2, "frequency_hz", 2000)

    def test_33500_channels_share_owner_and_reset(self):
        adapter = SimulatedSCPI("33500", self.id())
        competitor = SimulatedSCPI("33500", self.id())
        self.addCleanup(adapter.disconnect)
        adapter.connect()
        with self.assertRaises(OwnershipError):
            competitor.connect()
        adapter.set_value(1, "frequency_hz", 1200)
        adapter.set_value(2, "frequency_hz", 2400)
        adapter.set_value(2, "output_enabled", True)
        self.assertEqual(adapter.snapshot(1)["frequency_hz"], 1200)
        self.assertEqual(adapter.snapshot(2)["frequency_hz"], 2400)
        adapter.disconnect()
        adapter.connect()
        self.assertFalse(adapter.snapshot(2)["output_enabled"])
        self.assertEqual(adapter.snapshot(2)["amplitude_vpp"], 0)
        with self.assertRaises(ValueError):
            adapter.set_value(1, "amplitude_vpp", float("inf"))

    def test_native_epics_contract_never_connects_or_writes(self):
        contract = NativeEPICSContract(("TRAIN:SIM:EXISTING:VALUE",), "review-only")
        self.assertEqual(contract.connection_state, "DISCONNECTED")
        with self.assertRaises(CapabilityError):
            contract.read(contract.pv_names[0])
        with self.assertRaises(CapabilityError):
            contract.write(contract.pv_names[0], 1)
        with self.assertRaises(ValueError):
            NativeEPICSContract(("ONE", "ONE"), "bad")
        supplied_names = ["SIM:ONE"]
        frozen = NativeEPICSContract(supplied_names, "list-input")
        supplied_names.append("SIM:TWO")
        self.assertEqual(frozen.pv_names, ("SIM:ONE",))
        self.assertEqual(integration_status()["can"]["status"], "BLOCKED_PHYSICAL_PROFILE")
        self.assertEqual(integration_status()["snmp"]["status"], "BLOCKED_PHYSICAL_PROFILE")


class AcquisitionTests(unittest.TestCase):
    def test_uint64_save_reopen_exact_and_overwrite_refused(self):
        service = AcquisitionService(max_events=2)
        service.start()
        service.append(AcquisitionEvent(2**53 + 1, 2**63 + 3, 7))
        service.append(AcquisitionEvent(2**64 - 1, 2**64 - 1, 8))
        service.stop()
        with tempfile.TemporaryDirectory(dir=Path(__file__).resolve().parent) as temporary:
            directory = Path(temporary) / "run"
            service.save(directory)
            self.assertEqual(AcquisitionService.reopen(directory), service.events)
            manifest = json.loads((directory / "acquisition.json").read_text())
            self.assertEqual(manifest["last_event_id_decimal"], str(2**64 - 1))
            self.assertEqual((directory / "events.bin").stat().st_size, 40)
            with self.assertRaises(FileExistsError):
                service.save(directory)

    def test_capacity_order_limits_and_stop(self):
        service = AcquisitionService(max_events=1)
        service.start()
        service.append(AcquisitionEvent(1, 20, 1))
        with self.assertRaises(AdapterError):
            service.append(AcquisitionEvent(2, 21, 1))
        self.assertFalse(service.running)
        with self.assertRaises(AdapterError):
            service.start()
        for values in [(2**64, 0, 0), (0, -1, 0), (0, 0, 2**32), (True, 0, 0)]:
            with self.assertRaises(ValueError):
                AcquisitionEvent(*values)
        ordered = AcquisitionService()
        ordered.start()
        ordered.append(AcquisitionEvent(10, 20, 0))
        with self.assertRaises(ValueError):
            ordered.append(AcquisitionEvent(9, 21, 0))
        with self.assertRaises(ValueError):
            ordered.append(AcquisitionEvent(11, 19, 0))

    def test_corruption_and_recording_failure_are_visible(self):
        service = AcquisitionService()
        service.start()
        service.append(AcquisitionEvent(1, 1, 1))
        service.stop()
        with tempfile.TemporaryDirectory(dir=Path(__file__).resolve().parent) as temporary:
            directory = Path(temporary) / "run"
            service.save(directory)
            raw_file = directory / "events.bin"
            raw_file.write_bytes(b"x" * 20)
            with self.assertRaises(ValueError):
                AcquisitionService.reopen(directory)
            blocked = Path(temporary) / "occupied"
            blocked.write_text("file, not directory")
            with self.assertRaises(FileExistsError):
                service.save(blocked)

    def test_acquisition_symlink_cannot_escape_bundle(self):
        service = AcquisitionService()
        service.start()
        service.append(AcquisitionEvent(1, 1, 0))
        service.stop()
        with tempfile.TemporaryDirectory(dir=Path(__file__).resolve().parent) as temporary:
            directory = Path(temporary) / "run"
            service.save(directory)
            original = directory / "events.bin"
            outside = Path(temporary) / "outside.bin"
            outside.write_bytes(original.read_bytes())
            original.unlink()
            original.symlink_to(outside)
            with self.assertRaises(ValueError):
                AcquisitionService.reopen(directory)


class MotionAndDataTests(unittest.TestCase):
    def test_motion_stop_restart_and_camera_file(self):
        adapter = SimulatedMotionCamera(self.id())
        self.addCleanup(adapter.disconnect)
        adapter.connect()
        adapter.move(5, 2)
        self.assertEqual(adapter.step(1), 2)
        adapter.stop()
        self.assertEqual(adapter.step(1), 2)
        adapter.move(5)
        adapter.disconnect()
        adapter.connect()
        self.assertEqual(adapter.step(1), 2)
        image = adapter.capture(16, 12)
        self.assertTrue(image.startswith(b"P5\n16 12\n255\n"))
        self.assertEqual(len(image.split(b"\n", 3)[3]), 16 * 12)
        with self.assertRaises(ValueError):
            adapter.move(11)
        with self.assertRaises(ValueError):
            adapter.capture(100000, 1)

    def test_immutable_bundle_checksums_and_traversal(self):
        with tempfile.TemporaryDirectory(dir=Path(__file__).resolve().parent) as temporary:
            directory = Path(temporary) / "bundle"
            directory.mkdir()
            data = directory / "counts.bin"
            data.write_bytes(b"original-data")
            manifest_file = directory / "manifest.json"
            manifest_file.write_text('{"schema":"example/1"}')
            reference = RunBundleReference.open(directory)
            digest = hashlib.sha256(data.read_bytes()).hexdigest()
            self.assertEqual(reference.file("counts.bin", digest), data.resolve())
            outside = Path(temporary) / "outside.bin"
            outside.write_bytes(b"private")
            with self.assertRaises(ValueError):
                reference.file("../outside.bin", hashlib.sha256(b"private").hexdigest())
            with self.assertRaises(AdapterError):
                reference.file("counts.bin", "0" * 64)
            manifest_file.write_text('{"schema":"changed/2"}')
            with self.assertRaises(AdapterError):
                reference.manifest()

    def test_bundle_symlink_escape_is_rejected(self):
        with tempfile.TemporaryDirectory(dir=Path(__file__).resolve().parent) as temporary:
            directory = Path(temporary) / "bundle"
            directory.mkdir()
            (directory / "manifest.json").write_text("{}")
            outside = Path(temporary) / "outside.json"
            outside.write_text("{}")
            (directory / "escape.json").symlink_to(outside)
            with self.assertRaises(ValueError):
                RunBundleReference.open(directory, "escape.json")

    def test_bounded_job_completion_cancellation_and_invalid_inputs(self):
        job = NumericalJob(steps=10, timestep_s=0.1, decay_rate_s=1)
        job.start()
        self.assertEqual(job.advance(4)["state"], "RUNNING")
        result = job.advance(100)
        self.assertEqual(result["state"], "COMPLETED")
        self.assertAlmostEqual(result["population_fraction"], 0.36787944117144233)
        with self.assertRaises(AdapterError):
            job.start()
        with self.assertRaises(AdapterError):
            job.advance()
        cancelled = NumericalJob()
        cancelled.start()
        cancelled.cancel()
        with self.assertRaises(AdapterError):
            cancelled.advance()
        with self.assertRaises(ValueError):
            NumericalJob(steps=100001)


if __name__ == "__main__":
    unittest.main()
