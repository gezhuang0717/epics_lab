"""LAB display/CA unit contract, separate from the frozen model regressions."""
import math
import unittest
from epics_lab.lab_models import SPECS, LabDevice

class LabUnitContractTest(unittest.TestCase):
    def test_wire_units_fit_and_ki_alias_preserves_the_integral_equation(self):
        aliases = []
        for family, entries in SPECS.items():
            for suffix, entry in entries.items():
                display = entry["unit"]
                wire = entry.get("ca_unit", display)
                self.assertLessEqual(len(wire.encode("ascii")), 8, f"{family}:{suffix}")
                if len(display.encode("ascii")) > 8:
                    self.assertIn("ca_unit", entry)
                if "ca_unit" in entry:
                    self.assertTrue(math.isfinite(entry["ca_unit_scale_to_display"]))
                    self.assertEqual(entry["ca_unit_scale_to_display"], 1.0)
                    self.assertTrue(entry["ca_unit_definition"])
                    aliases.append((family, suffix, display, wire))
        self.assertEqual(aliases, [("THERMAL", "KI:CMD", "%/(degC*s)", "%/C/s")])
        # Independent worked dimensions: 0.6 percent/(degree*s) * 4 degrees
        # * 0.5 s = 1.2 percent. Celsius temperature differences have scale 1.
        device = LabDevice("THERMAL")
        self.addCleanup(device.close)
        device.write("OUTPUT:ENABLE", 1)
        device.write("KP:CMD", 1.)
        device.write("KI:CMD", .6)
        device.write("SETPOINT:CMD", 26.)
        device.tick(.5)
        expected_percent = .6 * 4. * .5
        self.assertAlmostEqual(expected_percent, 1.2)
        self.assertAlmostEqual(device.values["INTEGRAL:RB"], expected_percent)

if __name__ == "__main__":
    unittest.main()
