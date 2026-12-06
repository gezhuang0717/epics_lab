import math
import unittest

from epics_lab.model import Device


class BeginnerButtonTests(unittest.TestCase):
    def test_idle_button_stays_released_until_explicit_input(self):
        button = Device("6")
        for sample in range(1, 81):
            button.tick(sample * 0.25)
            self.assertEqual(button.values["BUTTON:STATE"], 0)
            self.assertEqual(button.values["EVENT:COUNT"], 0)
        self.assertGreater(button.values["HEARTBEAT"], 0)

    def test_sampled_press_hold_release_and_repress(self):
        button = Device("6")
        button.tick(1.0)
        self.assertEqual(button.values["EVENT:COUNT"], 0)
        button.write("SIM:PRESS", 1, 1.1)
        button.tick(1.25)
        self.assertEqual(button.values["BUTTON:STATE"], 1)
        self.assertEqual(button.values["EVENT:COUNT"], 1)
        for moment in (1.5, 1.75, 2.0):
            button.tick(moment)
            self.assertEqual(button.values["EVENT:COUNT"], 1)
        button.write("SIM:PRESS", 0, 2.1)
        button.tick(2.25)
        self.assertEqual(button.values["BUTTON:STATE"], 0)
        self.assertEqual(button.values["EVENT:COUNT"], 1)
        button.write("SIM:PRESS", 1, 2.6)
        button.tick(2.75)
        self.assertEqual(button.values["BUTTON:STATE"], 1)
        self.assertEqual(button.values["EVENT:COUNT"], 2)

    def test_explicit_numeric_input_can_press_and_release(self):
        button = Device("6")
        button.tick(1.0)
        self.assertEqual(button.values["EVENT:COUNT"], 0)
        button.write("SIM:INPUT", 1, 1.1)
        button.tick(1.25)
        self.assertEqual(button.values["BUTTON:STATE"], 1)
        self.assertEqual(button.values["EVENT:COUNT"], 1)
        button.write("SIM:INPUT", 0, 1.6)
        button.tick(1.75)
        self.assertEqual(button.values["BUTTON:STATE"], 0)
        button.tick(5.0)
        self.assertEqual(button.values["BUTTON:STATE"], 0)
        self.assertEqual(button.values["EVENT:COUNT"], 1)

    def test_other_automatic_analog_and_digital_fixtures_are_unchanged(self):
        analog = Device("12")
        digital = Device("7")
        for moment in (0.25, 2.0, 4.0, 6.0, 8.0):
            analog.tick(moment)
            digital.tick(moment)
            fixture = 127.5 * (1 + math.sin(moment))
            self.assertEqual(analog.values["ADC:RAW"], round(fixture))
            self.assertEqual(digital.values["TILT:STATE"], int(fixture > 127.5))


if __name__ == "__main__":
    unittest.main()
