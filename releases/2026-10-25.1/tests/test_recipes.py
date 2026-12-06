"""Executable teaching-profile contracts and independent model checks.

No imported notebook, IOC, network or hardware is run by these tests.
"""

import hashlib
import math
import unittest

from epics_lab.catalogue import CASES, specs
from epics_lab.model import Device
from epics_lab.recipes import RECIPES, recipe_for


def advance(device, start, duration, quantum=0.025):
    """Use repeated model samples, as a live IOC does, rather than one big tick."""
    count = max(1, math.ceil(duration / quantum))
    for index in range(1, count + 1):
        device.tick(round(start + duration * index / count, 9))
    return round(start + duration, 9)


def check_condition(test, values, expected):
    actual = values[expected["suffix"]]
    requested = expected["value"]
    op = expected["op"]
    if op == "eq":
        test.assertEqual(actual, requested)
    elif op == "approx":
        test.assertAlmostEqual(actual, requested, delta=expected.get("tolerance", 1e-6))
    elif op == "gte":
        test.assertGreaterEqual(actual, requested)
    elif op == "lte":
        test.assertLessEqual(actual, requested)
    else:
        test.fail(f"Unknown expectation operator {op}")


class RecipeContractTests(unittest.TestCase):
    def test_inventory_remains_41_cases_with_source_gap_and_split_buzzers(self):
        self.assertEqual(set(RECIPES), set(CASES))
        self.assertEqual(len(RECIPES), 41)
        self.assertNotIn("3", RECIPES)
        self.assertIn("9-1", RECIPES)
        self.assertIn("9-2", RECIPES)
        self.assertGreaterEqual(sum(row["recommended"] for row in RECIPES.values()), 15)

    def test_controls_are_real_writable_bounded_and_bilingual(self):
        for case_id, recipe in RECIPES.items():
            device = Device(case_id)
            contract = specs(case_id)
            suffixes = [c["suffix"] for c in recipe["controls"]]
            self.assertEqual(len(suffixes), len(set(suffixes)), case_id)
            self.assertIn("SIM:INPUT", suffixes)
            # Every case-specific writable configuration/command is reachable.
            for item in CASES[case_id]["pvs"]:
                if item["access"] != "ro":
                    self.assertIn(item["suffix"], suffixes, (case_id, item["suffix"]))
            for control in recipe["controls"]:
                with self.subTest(case_id=case_id, suffix=control["suffix"]):
                    spec = contract[control["suffix"]]
                    self.assertIn(spec["access"], ("rw", "wo"))
                    self.assertIn(control["kind"], ("number", "choice", "text", "bytes", "action"))
                    for language in ("en", "zh"):
                        self.assertTrue(control[f"label_{language}"])
                    self.assertTrue(math.isfinite(control["min"]))
                    self.assertTrue(math.isfinite(control["max"]))
                    self.assertLessEqual(control["min"], control["max"])
                    self.assertEqual(device._validate(control["suffix"], control["default"]), control["default"])
                    if control["kind"] in ("number", "action"):
                        self.assertLessEqual(control["min"], control["default"])
                        self.assertLessEqual(control["default"], control["max"])
                    if control["kind"] == "text":
                        self.assertLessEqual(len(control["default"]), control["max"])
                    if control["kind"] == "bytes":
                        self.assertEqual(len(control["default"]), control["length"])
                    if control["kind"] == "choice":
                        self.assertIn(control["default"], [o["value"] for o in control["options"]])
                    for preset in control.get("presets", []):
                        device._validate(control["suffix"], preset["value"])
                        self.assertTrue(preset["label_en"])
                        self.assertTrue(preset["label_zh"])

    def test_readbacks_and_guides_are_selected_and_explain_evidence(self):
        for case_id, recipe in RECIPES.items():
            with self.subTest(case_id=case_id):
                self.assertGreaterEqual(len(recipe["readbacks"]), 4)
                self.assertLessEqual(len(recipe["readbacks"]), 8)
                self.assertEqual(len(recipe["steps_en"]), len(recipe["steps_zh"]))
                for language in ("en", "zh"):
                    self.assertTrue(recipe[f"goal_{language}"])
                    self.assertTrue(recipe[f"title_{language}"])
                for field in recipe["readbacks"]:
                    self.assertIn(field["suffix"], specs(case_id))
                    self.assertNotEqual(specs(case_id)[field["suffix"]]["access"], "wo")
                    self.assertEqual(field["unit"], specs(case_id)[field["suffix"]].get("unit", ""))
                    self.assertIn(field["evidence_kind"], ("accepted_command", "accepted_configuration", "requested_value", "synthetic_sample"))
                    for language in ("en", "zh"):
                        for key in ("label", "formula", "meaning"):
                            self.assertTrue(field[f"{key}_{language}"])

    def test_scenarios_require_explicit_output_permission_and_real_commands(self):
        for case_id, recipe in RECIPES.items():
            self.assertGreaterEqual(len(recipe["scenarios"]), 1)
            contract = specs(case_id)
            for scenario in recipe["scenarios"]:
                self.assertEqual(scenario["requires_enable"], CASES[case_id]["has_output"])
                for step in scenario["steps"]:
                    self.assertGreaterEqual(step["settle"], 0.4)
                    self.assertLessEqual(step["settle"], 10)
                    self.assertTrue(step["text_en"])
                    self.assertTrue(step["text_zh"])
                    for suffix, value in step["writes"]:
                        self.assertIn(suffix, contract)
                        self.assertNotEqual(contract[suffix]["access"], "ro")
                        self.assertNotEqual(suffix, "ENABLE", "A recipe must never silently enable outputs")
                        Device(case_id)._validate(suffix, value)
                    for expected in step["expected"]:
                        self.assertIn(expected["suffix"], contract)
                        self.assertNotEqual(contract[expected["suffix"]]["access"], "wo")
                        self.assertIn(expected["op"], ("eq", "approx", "gte", "lte"))

    def test_every_published_scenario_executes_with_sampled_model_conditions(self):
        for case_id, recipe in RECIPES.items():
            for scenario in recipe["scenarios"]:
                device = Device(case_id)
                now = 0.0
                if scenario["requires_enable"]:
                    device.write("ENABLE", 1, now)  # Explicit operator prerequisite.
                for index, step in enumerate(scenario["steps"]):
                    with self.subTest(case_id=case_id, scenario=scenario["id"], step=index):
                        for suffix, value in step["writes"]:
                            device.write(suffix, value, now)
                        now = advance(device, now, step["settle"])
                        for expected in step["expected"]:
                            check_condition(self, device.values, expected)
                if scenario["requires_enable"]:
                    self.assertEqual(device.values["ENABLED"], 0, case_id)
                self.assertEqual(device.motion_remaining, 0, case_id)

    def test_loading_metadata_does_not_enable_or_send_outputs(self):
        for case_id, row in CASES.items():
            device = Device(case_id)
            profile = recipe_for(case_id)
            self.assertEqual(device.events, [])
            if row["has_output"]:
                self.assertEqual(device.values["ENABLED"], 0)
            profile["controls"][0]["label_en"] = "local widget edit"
            self.assertNotEqual(profile["controls"][0]["label_en"], RECIPES[case_id]["controls"][0]["label_en"])


class PhysicalMeaningTests(unittest.TestCase):
    """Independent observations prevent metadata from asserting unsupported physics."""

    def test_adc_reference_changes_calculation_not_published_conversion(self):
        device = Device("12")
        device.write("ENABLE", 1, 0)
        device.write("SIM:INPUT", 128, 0)
        device.tick(0.25)
        norm = device.values["ADC:NORM"]
        device.write("ADC:VREF", 5, 0.25)
        device.tick(0.5)
        self.assertEqual(device.values["ADC:RAW"], 128)
        self.assertEqual(device.values["ADC:NORM"], norm)
        self.assertAlmostEqual(norm * 5, 2.5098039215686274)
        self.assertAlmostEqual(device.values["LED:DUTY:ACK"], 50.19607843137255)

    def test_forced_rain_digital_is_positive_level_not_half_scale_threshold(self):
        device = Device("13")
        device.write("SIM:INPUT", 1, 0)
        device.tick(0.25)
        self.assertEqual(device.values["RAIN:DIGITAL"], 1)
        self.assertLess(device.values["ADC:NORM"], 0.01)

    def test_joystick_fixture_has_coupled_axes_and_editable_centre_band(self):
        device = Device("14")
        device.write("SIM:INPUT", 150, 0)
        device.tick(0.25)
        self.assertEqual((device.values["X:RAW"], device.values["Y:RAW"], device.values["Z:RAW"]), (150, 105, 150))
        self.assertEqual(device.values["DIRECTION"], 1)
        device.write("DEADBAND", 30, 0.25)
        device.tick(0.5)
        self.assertEqual(device.values["DIRECTION"], 0)

    def test_thermistor_midpoint_and_reference_parameters_have_real_effect(self):
        device = Device("17")
        device.write("SIM:INPUT", 128, 0)
        device.tick(0.25)
        near_reference = device.values["TEMP"]
        self.assertAlmostEqual(near_reference, 25, delta=0.2)
        device.write("SIM:INPUT", 192, 0.25)
        device.tick(0.5)
        self.assertLess(device.values["TEMP"], near_reference)
        before = device.values["TEMP"]
        device.write("THERMISTOR:R0", 20000, 0.5)
        device.tick(0.75)
        self.assertEqual(device.values["TEMP"], before, "R0 is not an independently modeled resistance")

    def test_invalid_thermistor_quality_survives_between_successful_samples(self):
        device = Device("17")
        device.write("SIM:INPUT", 0, 0)
        device.tick(0.25)
        self.assertEqual(device.values["QUALITY"], "INVALID")
        device.tick(0.3)
        self.assertEqual(device.values["QUALITY"], "INVALID", "The latest invalid sample must not look GOOD between sample ticks")
        device.write("SIM:INPUT", 128, 0.3)
        device.tick(0.35)
        self.assertEqual(device.values["QUALITY"], "INVALID", "Changing a fixture alone is not a new sample")
        device.tick(0.5)
        self.assertEqual(device.values["QUALITY"], "GOOD")

    def test_ultrasound_and_tof_use_distinct_fixture_scales(self):
        ultrasound, tof = Device("24"), Device("39")
        for device in (ultrasound, tof):
            device.write("SIM:INPUT", 100, 0)
            device.tick(0.25)
        self.assertEqual(ultrasound.values["DISTANCE"], 1)  # metres from centimetres
        self.assertEqual(tof.values["DISTANCE"], 400)      # mm from quarter-mm fixture
        self.assertAlmostEqual(ultrasound.values["ECHO:TIME"], 2/343)

    def test_encoder_fixture_continues_per_sample_until_neutralized(self):
        device = Device("26")
        device.write("SIM:INPUT", 3, 0)
        for instant in (0.25, 0.5, 0.75):
            device.tick(instant)
        self.assertEqual(device.values["COUNT"], 9)
        device.write("SIM:INPUT", 0, 0.75)
        device.tick(1)
        self.assertEqual(device.values["COUNT"], 9)
        device.write("COUNT:RESET", 1, 1)
        device.tick(1.25)
        self.assertEqual(device.values["COUNT"], 0)

    def test_ir_map_and_rfid_fixture_limits_are_explicit(self):
        ir = Device("22")
        ir.write("ENABLE", 1, 0)
        ir.write("KEY:MAP:LOAD", '{"SIM-KEY-1":"blue"}', 0)
        ir.write("SIM:INPUT", 222, 0)
        ir.tick(0.25)
        self.assertEqual(ir.values["KEY"], "SIM-KEY-1")
        self.assertEqual(ir.values["RGB:ACK"], [100, 0, 0])
        reader = Device("34")
        reader.write("ENABLE", 1, 0)
        reader.write("READER:ENABLE", 1, 0)
        reader.tick(0.25)
        reader.tick(0.5)
        self.assertEqual(reader.values["CARD:ID"], "0123456789")
        self.assertEqual(reader.values["READ:COUNT"], 2)
        reader.write("READER:ENABLE", 0, 0.5)
        reader.tick(0.75)
        self.assertEqual(reader.values["READ:COUNT"], 2)
        self.assertEqual(reader.values["FRAME:VALID"], 1, "Last frame is historical after reader disable")

    def test_lcd_clear_and_matrix_digest_are_driver_acknowledgements(self):
        lcd, matrix = Device("29"), Device("40")
        for device in (lcd, matrix):
            device.write("ENABLE", 1, 0)
        lcd.write("TEXT:ROW1", "Lesson", 0)
        lcd.write("TEXT:ROW2", "Saved", 0)
        lcd.tick(0.25)
        self.assertEqual(lcd.values["TEXT:ACK"], "Lesson|Saved")
        lcd.write("CLEAR", 1, 0.25)
        lcd.tick(0.5)
        self.assertEqual(lcd.values["TEXT:ACK"], "")
        pattern = [170, 85]*16
        matrix.write("FRAME:SET", pattern, 0)
        matrix.tick(0.25)
        self.assertEqual(matrix.values["FRAME:ACK"], hashlib.sha256(bytes(pattern)).hexdigest()[:32])

    def test_fan_slew_is_visible_before_settling_and_stop_is_immediate(self):
        device = Device("35")
        device.write("ENABLE", 1, 0)
        device.write("RAMP:TIME", 2, 0)
        device.write("SPEED:SET", 100, 0)
        device.tick(0.25)
        self.assertAlmostEqual(device.values["SPEED:ACK"], 12.5)
        self.assertLess(device.values["SPEED:ACK"], device.values["SPEED:SET"])
        device.write("STOP", 1, 0.25)
        self.assertEqual(device.values["SPEED:ACK"], 0)
        self.assertEqual(device.values["ENABLED"], 0)

    def test_stepper_start_is_explicit_and_stop_preserves_commanded_history(self):
        device = Device("36")
        device.write("ENABLE", 1, 0)
        device.write("SPEED:SET", 6, 0)
        device.write("MOVE:STEPS", 100, 0)
        device.tick(0.25)
        self.assertEqual(device.values["STEPS:COMMANDED"], 0)
        device.write("MOVE:START", 1, 0.25)
        device.tick(0.5)
        before = device.values["STEPS:COMMANDED"]
        self.assertGreater(before, 0)
        self.assertLess(before, 100)
        device.write("STOP", 1, 0.5)
        device.tick(0.75)
        self.assertEqual(device.values["STEPS:COMMANDED"], before)
        self.assertEqual(device.motion_remaining, 0)

    def test_temperature_band_edges_are_normal_and_mute_keeps_colour(self):
        device = Device("41")
        device.write("ENABLE", 1, 0)
        for instant, temperature in ((0.25, 20), (0.5, 30)):
            device.write("SIM:INPUT", temperature, instant - 0.1)
            device.tick(instant)
            self.assertEqual(device.values["BAND:STATE"], 0)
        device.write("SIM:INPUT", 35, 0.5)
        device.tick(0.75)
        self.assertEqual(device.values["BUZZER:ACK"], 1)
        device.write("BUZZER:MUTE", 1, 0.75)
        device.tick(1)
        self.assertEqual(device.values["BUZZER:ACK"], 0)
        self.assertEqual(device.values["RGB:ACK"], [100, 0, 0])

    def test_optical_demo_constants_always_have_invalid_flags(self):
        device = Device("38")
        device.tick(0.25)
        self.assertEqual(len(device.values["PPG:RED"]), 32)
        self.assertEqual(len(device.values["PPG:IR"]), 32)
        self.assertEqual(device.values["HEART_RATE:DEMO"], 72)
        self.assertEqual(device.values["SPO2:DEMO"], 98)
        self.assertEqual(device.values["HR:VALID"], 0)
        self.assertEqual(device.values["SPO2:VALID"], 0)


if __name__ == "__main__":
    unittest.main()
