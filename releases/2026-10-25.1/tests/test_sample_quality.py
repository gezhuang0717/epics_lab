import unittest
from epics_lab.model import Device


class SampleQualityTests(unittest.TestCase):
    def test_invalid_sample_remains_invalid_between_samples(self):
        device = Device("17")
        device.write("SIM:INPUT", 0, 0)
        device.tick(.25)
        self.assertEqual(device.values["QUALITY"], "INVALID")
        device.tick(.30)
        self.assertEqual(device.values["QUALITY"], "INVALID")
        device.write("SIM:INPUT", 128, .31)
        device.tick(.32)
        self.assertEqual(device.values["QUALITY"], "INVALID")
        device.tick(.5)
        self.assertEqual(device.values["QUALITY"], "GOOD")

    def test_invalid_sample_can_age_to_stale_when_frozen(self):
        device = Device("17")
        device.write("SIM:INPUT", 255, 0)
        device.tick(.25)
        device.write("SIM:FAULT", "freeze", .3)
        device.tick(.4)
        self.assertEqual(device.values["QUALITY"], "INVALID")
        device.tick(1.5)
        self.assertEqual(device.values["QUALITY"], "STALE")


if __name__ == "__main__":
    unittest.main()
