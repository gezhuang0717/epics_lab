"""LAB wall-clock integration; no server or physical device is created."""
import math
import unittest

from epics_lab.lab_ioc import SamplingPause, advance_elapsed
from epics_lab.lab_models import LabSimulation


class LabTimingTests(unittest.TestCase):
    def setUp(self):
        self.lab = LabSimulation()
        self.addCleanup(self.lab.close)
        for device in self.lab.devices.values():
            device.write("OUTPUT:ENABLE", 1)

    def test_delayed_publication_integrates_all_elapsed_seconds(self):
        vacuum = self.lab.devices["VACUUM"]
        vacuum.write("PUMP:CMD", 1)
        supply = self.lab.devices["SUPPLY"]
        supply.write("VOLTAGE:CMD", 10.)
        supply.write("RAMP:RATE", 2.)
        values = advance_elapsed(self.lab, 2.4)
        self.assertAlmostEqual(values["VACUUM"]["PRESSURE:RB"],
                               1e-6 + (.001 - 1e-6) * math.exp(-2.4))
        self.assertAlmostEqual(values["SUPPLY"]["VOLTAGE:RB"], 4.8)
        self.assertAlmostEqual(values["SUPPLY"]["TIMESTAMP"], 2.4)
        self.assertEqual(values["SUPPLY"]["HEARTBEAT"], 3)

    def test_long_pause_stops_and_retains_last_sample_as_stale(self):
        advance_elapsed(self.lab, .2)
        stamps = {family: device.values["TIMESTAMP"] for family, device in self.lab.devices.items()}
        with self.assertRaises(SamplingPause):
            advance_elapsed(self.lab, 3.1)
        for family, device in self.lab.devices.items():
            self.assertEqual(device.values["OUTPUT:ENABLED"], 0)
            self.assertEqual(device.values["CONNECTED"], 0)
            self.assertEqual(device.values["QUALITY"], "STALE")
            self.assertEqual(device.values["TIMESTAMP"], stamps[family])
            self.assertEqual(device.values["DATA:AGE"], 3.1)

    def test_invalid_interval_does_not_advance_the_model(self):
        for seconds in (0., -1., float("nan"), float("inf")):
            with self.assertRaises(ValueError):
                advance_elapsed(self.lab, seconds)
        self.assertTrue(all(device.elapsed == 0 for device in self.lab.devices.values()))
