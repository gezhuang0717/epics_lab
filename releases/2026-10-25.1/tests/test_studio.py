"""Offscreen Studio freshness/integrity checks; no IOC or transport is started."""
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

os.environ.setdefault("QT_QPA_PLATFORM","offscreen")
from PySide6.QtWidgets import QApplication
from epics_lab import studio
from epics_lab.lab_models import DEFAULT_CONFIG, LabSimulation
from epics_lab.projects import PROJECTS, ProjectController, export_project
from epics_lab.recording import save_bundle

ROOT=Path(__file__).resolve().parents[1]

class StudioTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app=QApplication.instance() or QApplication([])

    def setUp(self):
        self.window=studio.Studio(dict(DEFAULT_CONFIG),ROOT/"examples/lab_sim.json")
        self.window.timer.stop()
        self.now,self.wall=100.,10000.
        self.monotonic=patch.object(studio.time,"monotonic",side_effect=lambda:self.now)
        self.utc=patch.object(studio.time,"time",side_effect=lambda:self.wall)
        self.monotonic.start();self.utc.start()
        self.lab=LabSimulation()
        self.lab.devices["VACUUM"].write("OUTPUT:ENABLE",1)
        self.window.worker=object()  # Presence only; no thread/client/IOC exists.
        self.packet={"timestamp":self.wall,"values":self.lab.tick(.1)}
        self.window.snapshots=[self.packet]
        self.values=self.packet["values"]["VACUUM"]
        self.window._source_progress.clear()

    def tearDown(self):
        self.window.worker=None
        self.window.timer.stop();self.window.close()
        self.lab.close()
        self.utc.stop();self.monotonic.stop()
        self.app.processEvents()

    def test_model_clock_drift_does_not_invalidate_fresh_advancing_source(self):
        self.assertLess(self.values["TIMESTAMP"],self.wall-9000)
        self.assertTrue(self.window.source_fresh("VACUUM",self.values))
        self.now+=2.;self.wall+=2.
        self.packet["timestamp"]=self.wall
        self.values["HEARTBEAT"]+=1;self.values["TIMESTAMP"]+=.1
        self.assertTrue(self.window.source_fresh("VACUUM",self.values))

    def test_frozen_heartbeat_fails_then_recovers_with_fresh_progress(self):
        self.assertTrue(self.window.source_fresh("VACUUM",self.values))
        self.now+=1.6;self.wall+=1.6;self.packet["timestamp"]=self.wall
        self.assertFalse(self.window.source_fresh("VACUUM",self.values))
        self.values["HEARTBEAT"]+=1;self.values["TIMESTAMP"]+=.1
        self.assertTrue(self.window.source_fresh("VACUUM",self.values))
        self.values["DATA:AGE"]=2.
        self.assertFalse(self.window.source_fresh("VACUUM",self.values))
        self.values["DATA:AGE"]=0.;self.packet["timestamp"]=self.wall-2.
        self.assertFalse(self.window.source_fresh("VACUUM",self.values))

    def test_tampered_project_reopen_preserves_live_view_before_base_reopen(self):
        definition=PROJECTS["vacuum_cycle"]
        results={"schema_version":1,"project_id":"vacuum_cycle","family":"VACUUM","profile":"QUICK",
                 "state":"CANCELLED","points":[],"trace":[],"stop_confirmed":True,
                 "reason":"Offscreen unit-test fixture; not a CA experiment"}
        with tempfile.TemporaryDirectory(prefix="studio-integrity-",dir=ROOT/"evidence") as directory:
            bundle=Path(directory)/"run"
            save_bundle(bundle,DEFAULT_CONFIG,[self.packet])
            export_project(bundle,results,[],definition)
            (bundle/"project-results.json").write_text(json.dumps({**results,"state":"COMPLETED"}))
            snapshots=self.window.snapshots;worker=self.window.worker
            with patch.object(studio.LabWindow,"open_bundle") as base_reopen:
                self.window.open_bundle(bundle)
                base_reopen.assert_not_called()
            self.assertIs(self.window.snapshots,snapshots)
            self.assertIs(self.window.worker,worker)
            self.assertFalse(self.window.read_only)
            self.assertIsNone(self.window.last_bundle)
            self.assertIn("Reopen failed",self.window.studio_message.text())

    def test_ca_warning_recovery_requires_priority_stop_ack_and_no_auto_enable(self):
        calls=[]
        class Worker:
            def submit(self,commands,safety=False):
                calls.append((list(commands),safety))
        self.window.worker=Worker()
        controller=ProjectController(self.window.submit,self.window.current_snapshot,
                                     clock=lambda:self.now,wall_clock=lambda:self.wall)
        self.window.controller=controller
        controller.start("vacuum_cycle")
        self.window.failed("initial connection timeout",self.window.generation)
        self.assertEqual(controller.state,"STOPPING")
        self.assertEqual(self.window.last_error,"initial connection timeout")
        commands,priority=calls[-1]
        self.assertTrue(priority)
        self.assertEqual({(family,suffix,value) for family,suffix,value in commands},
                         {(family,"STOP",1) for family in ("VACUUM","SUPPLY","THERMAL")})
        self.assertEqual(self.window._recovery_stops,{family:0 for family in self.lab.devices})
        # Merely receiving an unchecked GOOD sample cannot erase the warning.
        self.window.received(self.packet,self.window.generation)
        self.assertTrue(self.window.last_error)
        for device in self.lab.devices.values():device.write("STOP",1)
        self.now+=.2;self.wall+=.2
        values=self.lab.tick(.1)
        confirmed={"timestamp":self.wall,"values":values}
        self.window.received({"timestamp":self.wall-2.,"values":values},self.window.generation)
        self.assertTrue(self.window.last_error)
        unchecked=json.loads(json.dumps(confirmed));unchecked["values"]["THERMAL"]["STOP:ACK"]=0
        self.window.received(unchecked,self.window.generation)
        self.assertTrue(self.window.last_error)
        self.window.received(confirmed,self.window.generation)
        self.assertEqual(self.window.last_error,"")
        self.assertIsNone(self.window._recovery_stops)
        self.assertTrue(all(value["OUTPUT:ENABLED"]==0 for value in confirmed["values"].values()))
        self.assertFalse(any(suffix=="OUTPUT:ENABLE" for batch,_ in calls for _,suffix,_ in batch))
        self.assertFalse(self.window.run_button.isEnabled())

    def test_laptop_layout_keeps_stop_visible_and_plot_labels_uncovered(self):
        self.window.show()
        self.window.resize(1320, 836)
        self.app.processEvents()
        scroll = self.window.dashboard_scroll
        self.assertGreater(scroll.verticalScrollBar().maximum(), 0)
        self.assertGreaterEqual(self.window.plot_primary.height(), 230)
        self.assertLess(self.window.plot_primary.geometry().bottom(),
                        self.window.execution_card.geometry().top())
        self.assertTrue(self.window.studio_stop.isVisibleTo(self.window))
        self.assertLess(self.window.studio_stop.mapTo(self.window, self.window.studio_stop.rect().bottomRight()).y(),
                        scroll.mapTo(self.window, scroll.rect().topLeft()).y())

if __name__=="__main__":unittest.main()
