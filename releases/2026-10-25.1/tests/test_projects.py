"""Deterministic injected-source tests; Studio actual-CA evidence is separate."""
import csv
import hashlib
import json
from pathlib import Path
import tempfile
import unittest

from epics_lab.lab_models import DEFAULT_CONFIG, LabSimulation
from epics_lab.projects import PROJECTS, ProjectController, ProjectError, export_project, verify_project
from epics_lab.recording import reopen, save_bundle

ROOT = Path(__file__).resolve().parents[1]

class Fixture:
    def __init__(self, enabled=True, drop_commands=False):
        self.now, self.commands, self.snapshots = 0., [], []
        self.lab = LabSimulation()
        self.drop_commands = drop_commands
        if enabled:
            for device in self.lab.devices.values(): device.write("OUTPUT:ENABLE", 1)
        self.refresh()
        self.controller = ProjectController(self.submit, lambda:self.packet, clock=lambda:self.now, wall_clock=lambda:self.now)

    def refresh(self):
        self.packet = {"timestamp":self.now, "evidence_class":"DETERMINISTIC_MODEL_TEST",
                       "values":{family:dict(device.values) for family,device in self.lab.devices.items()}}
        self.snapshots.append(self.packet)

    def submit(self, commands):
        self.commands.extend(commands)
        for family,suffix,value in commands:
            if not self.drop_commands or suffix=="STOP": self.lab.devices[family].write(suffix,value)

    def advance(self, dt=.1, frozen=False):
        self.now += dt
        if not frozen: self.lab.tick(dt)
        self.refresh()
        self.controller.tick(self.now)

    def finish(self, maximum=1000):
        for _ in range(round(maximum*10)):
            if self.controller.state not in self.controller.ACTIVE: return
            self.advance()
        raise AssertionError("Controller did not meet finite deadline")

    def close(self): self.lab.close()

class ProjectTests(unittest.TestCase):
    def fixture(self, **kwargs):
        fixture=Fixture(**kwargs);self.addCleanup(fixture.close);return fixture

    def test_all_quick_projects_complete_real_model_phases_and_confirm_stop(self):
        for identifier in PROJECTS:
            fixture=self.fixture();controller=fixture.controller
            controller.start(identifier,"QUICK");fixture.finish()
            self.assertEqual(controller.state,"COMPLETED",controller.reason)
            self.assertTrue(controller.results["stop_confirmed"])
            self.assertEqual(len(controller.results["points"]),len(PROJECTS[identifier]["phases"]))
            self.assertTrue(all(point["samples"]>=3 for point in controller.results["points"]))
            self.assertEqual(fixture.lab.devices[PROJECTS[identifier]["family"]].values["OUTPUT:ENABLED"],0)
            self.assertFalse(any(suffix=="OUTPUT:ENABLE" for family,suffix,value in fixture.commands))
            self.assertEqual(controller.progress,1.)
            if identifier=="vacuum_cycle":
                points={point["phase_id"]:point for point in controller.results["points"]}
                self.assertGreater(points["leak"]["last_values"]["PRESSURE:RB"],.002)
                self.assertLess(points["recover_gas"]["last_values"]["PRESSURE:RB"],.0001)
            if identifier=="supply_sweep":
                points={point["phase_id"]:point for point in controller.results["points"]}
                self.assertAlmostEqual(points["v6"]["means"]["VOLTAGE:RB"],4.,delta=.03)
                self.assertAlmostEqual(points["v6"]["means"]["CURRENT:RB"],.4,delta=.003)
                self.assertEqual(points["v6"]["last_values"]["REGULATION"],"CC")
                self.assertAlmostEqual(points["higher_limit"]["means"]["VOLTAGE:RB"],8.,delta=.03)

    def test_full_thermal_uses_original_physics_and_reaches_expected_last_values(self):
        fixture=self.fixture();controller=fixture.controller
        controller.start("thermal_response","FULL");fixture.finish()
        self.assertEqual(controller.state,"COMPLETED",controller.reason)
        points={point["phase_id"]:point for point in controller.results["points"]}
        self.assertAlmostEqual(points["heat40"]["last_values"]["TEMP:RB"],40,delta=.15)
        self.assertAlmostEqual(points["cooling"]["last_values"]["HEATER:RB"],51,delta=.5)
        self.assertAlmostEqual(points["recover"]["last_values"]["HEATER:RB"],36,delta=.5)
        self.assertAlmostEqual(points["cool30"]["last_values"]["TEMP:RB"],30,delta=.15)
        self.assertGreaterEqual(controller.results["duration_s"],245)

    def test_wall_time_does_not_complete_a_hold_before_source_observation(self):
        fixture=self.fixture(); controller=fixture.controller
        controller.start("vacuum_cycle"); fixture.advance()
        for _ in range(10):
            fixture.now += .5
            fixture.lab.tick(.05)
            fixture.refresh(); controller.tick()
        self.assertEqual(controller.phase_index,0)
        self.assertEqual(controller.stage,"holding")
        self.assertFalse(controller.results["points"])
        while controller.phase_index==0:
            fixture.advance()
        point=controller.results["points"][0]
        self.assertGreaterEqual(point["source_hold_duration_s"],4)
        self.assertGreaterEqual(point["hold_duration_s"],4)
        self.assertLess(point["last_values"]["PRESSURE:RB"],.0001)

    def test_start_requires_explicit_enable_fresh_quality_and_fresh_thermal_model(self):
        fixture=self.fixture(enabled=False)
        with self.assertRaisesRegex(ProjectError,"Enable outputs"):fixture.controller.start("vacuum_cycle")
        self.assertFalse(fixture.commands)
        fixture=self.fixture();fixture.packet["values"]["VACUUM"]["QUALITY"]="STALE"
        with self.assertRaises(ProjectError):fixture.controller.start("vacuum_cycle")
        self.assertFalse(fixture.commands)
        fixture=self.fixture();fixture.packet["values"]["THERMAL"]["TEMP:RB"]=35
        with self.assertRaisesRegex(ProjectError,"fresh model"):fixture.controller.start("thermal_response")
        self.assertFalse(fixture.commands)

    def test_fault_stops_and_no_phase_is_replayed(self):
        fixture=self.fixture();controller=fixture.controller;controller.start("vacuum_cycle")
        fixture.advance();fixture.lab.devices["VACUUM"].write("FAULT:MODE",2)
        fixture.advance();self.assertEqual(controller.state,"STOPPING")
        fixture.advance();self.assertEqual(controller.state,"FAILED")
        self.assertTrue(controller.results["stop_confirmed"])
        count=len(fixture.commands)
        fixture.lab.devices["VACUUM"].write("FAULT:MODE",0)
        for _ in range(10):fixture.advance()
        self.assertEqual(len(fixture.commands),count)
        self.assertEqual(fixture.lab.devices["VACUUM"].values["OUTPUT:ENABLED"],0)

    def test_ack_and_heartbeat_deadlines_are_finite(self):
        fixture=self.fixture(drop_commands=True);controller=fixture.controller;controller.start("vacuum_cycle")
        fixture.finish(20)
        self.assertEqual(controller.state,"FAILED");self.assertIn("acknowledgement",controller.reason)
        fixture=self.fixture();controller=fixture.controller;controller.start("vacuum_cycle")
        for _ in range(50):
            fixture.advance(frozen=True)
            if controller.state not in controller.ACTIVE:break
        self.assertEqual(controller.state,"FAILED");self.assertIn("heartbeat",controller.reason)

    def test_cancel_waits_for_stop_ack_and_unconfirmed_stop_is_failed(self):
        fixture=self.fixture();controller=fixture.controller;controller.start("supply_sweep");fixture.advance()
        controller.cancel("operator STOP");self.assertEqual(controller.state,"STOPPING")
        fixture.advance();self.assertEqual(controller.state,"CANCELLED")
        self.assertTrue(controller.results["stop_confirmed"])
        count=len(fixture.commands);fixture.advance();self.assertEqual(len(fixture.commands),count)
        fixture=self.fixture();controller=fixture.controller;controller.start("vacuum_cycle")
        controller.current_snapshot=lambda:None
        controller.cancel("operator STOP")
        for _ in range(60):fixture.advance()
        self.assertEqual(controller.state,"FAILED")
        self.assertFalse(controller.results["stop_confirmed"])
        self.assertIn("not confirmed",controller.reason)

    def test_external_setting_change_and_invalid_clock_fail_safely(self):
        fixture=self.fixture();controller=fixture.controller;controller.start("vacuum_cycle");fixture.advance()
        fixture.lab.devices["VACUUM"].write("PUMP:CMD",0);fixture.advance();fixture.advance()
        self.assertEqual(controller.state,"FAILED");self.assertIn("settings changed",controller.reason)
        fixture=self.fixture();controller=fixture.controller;controller.start("vacuum_cycle");fixture.advance()
        controller.tick(-1);self.assertEqual(controller.state,"STOPPING");fixture.advance()
        self.assertEqual(controller.state,"FAILED");self.assertIn("clock",controller.reason)

    def test_export_binds_csv_svg_base_hashes_and_refuses_overwrite(self):
        fixture=self.fixture();controller=fixture.controller;controller.start("supply_sweep");fixture.finish()
        with tempfile.TemporaryDirectory(prefix="project-test-",dir=ROOT/"evidence") as directory:
            bundle=Path(directory)/"run";save_bundle(bundle,DEFAULT_CONFIG,fixture.snapshots)
            original=json.loads((bundle/"manifest.json").read_text())
            report=export_project(bundle,controller.results,controller.events,PROJECTS["supply_sweep"])
            self.assertTrue(report.exists())
            manifest=json.loads((bundle/"project-manifest.json").read_text())
            self.assertEqual(manifest["base_files"],original["files"])
            for name,expected in manifest["files"].items():self.assertEqual(hashlib.sha256((bundle/name).read_bytes()).hexdigest(),expected)
            _,snapshots=reopen(bundle);self.assertEqual(len(snapshots),len(fixture.snapshots))
            with (bundle/"project-points.csv").open() as stream:
                rows=list(csv.DictReader(stream))
            self.assertEqual(len(rows),9)
            row=next(row for row in rows if row["phase_id"]=="v6")
            self.assertAlmostEqual(float(row["mean:VOLTAGE:RB [V]"]),4.,delta=.03)
            self.assertIn("Measured plateau",(bundle/"project-trend.svg").read_text())
            with self.assertRaises(FileExistsError):export_project(bundle,controller.results,controller.events,PROJECTS["supply_sweep"])

    def test_verify_project_rejects_derivative_definition_source_and_path_tampering(self):
        fixture=self.fixture();controller=fixture.controller;controller.start("vacuum_cycle");fixture.finish()
        with tempfile.TemporaryDirectory(prefix="project-integrity-",dir=ROOT/"evidence") as directory:
            bundle=Path(directory)/"run";save_bundle(bundle,DEFAULT_CONFIG,fixture.snapshots)
            export_project(bundle,controller.results,controller.events,PROJECTS["vacuum_cycle"])
            self.assertEqual(verify_project(bundle)["state"],"COMPLETED")
            report=bundle/"project-report.html";original_report=report.read_bytes()
            report.write_text("tampered result")
            with self.assertRaisesRegex(ValueError,"integrity"):verify_project(bundle)
            report.write_bytes(original_report)
            manifest_path=bundle/"project-manifest.json";original_manifest=manifest_path.read_text()
            manifest=json.loads(original_manifest);manifest["definition"]["title_en"]="tampered definition"
            manifest_path.write_text(json.dumps(manifest))
            with self.assertRaisesRegex(ValueError,"definition"):verify_project(bundle)
            manifest=json.loads(original_manifest);manifest["source_sha256"]["epics_lab/projects.py"]="0"*64
            manifest_path.write_text(json.dumps(manifest))
            with self.assertRaisesRegex(ValueError,"source binding"):verify_project(bundle)
            manifest=json.loads(original_manifest);manifest["files"]["../escape.json"]="0"*64
            manifest_path.write_text(json.dumps(manifest))
            with self.assertRaises(ValueError):verify_project(bundle)
            manifest_path.write_text(original_manifest)
            # Historical source identity is checked as a binding, not against
            # whatever files happen to be installed when a record is reopened.
            manifest=json.loads(original_manifest)
            manifest["source_sha256"]["epics_lab/projects.py"]="1"*64
            manifest["source_binding_sha256"]=hashlib.sha256(json.dumps(manifest["source_sha256"],sort_keys=True).encode()).hexdigest()
            manifest_path.write_text(json.dumps(manifest))
            self.assertEqual(verify_project(bundle)["project_id"],"vacuum_cycle")

if __name__=="__main__":unittest.main()
