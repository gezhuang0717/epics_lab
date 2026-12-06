"""Future server profiles cannot acquire or write a physical connection."""
import importlib.util
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('server_preflight',ROOT/'integration/tools/preflight_servers.py')
module = importlib.util.module_from_spec(spec); spec.loader.exec_module(module)


class ServerProfileTests(unittest.TestCase):
    def test_all_definitions_and_declared_python_controls_are_disconnected(self):
        inventory = json.loads((ROOT/'integration/SERVER_SOURCE_INVENTORY.json').read_text())
        schema = json.loads((ROOT/'integration/PYTHON_PV_SCHEMA.json').read_text())
        rows = module.profiles(inventory,schema)
        self.assertEqual(len(rows),12)
        self.assertEqual(sum(len(r['future_pv_names']) for r in rows),359)
        self.assertTrue(all(r['connection_state']=='DISCONNECTED' and not r['runtime_available'] and not r['auto_start'] and not r['restore_outputs'] for r in rows))
        self.assertEqual(len(next(r for r in rows if r['id']=='teslameter')['future_pv_names']),2)

    def test_duplicate_future_names_are_rejected(self):
        inventory = json.loads((ROOT/'integration/SERVER_SOURCE_INVENTORY.json').read_text())
        schema = json.loads((ROOT/'integration/PYTHON_PV_SCHEMA.json').read_text())
        grouped = [row for row in inventory['records'] if row['family']=='spigrf']
        grouped[1]['future_pv'] = grouped[0]['future_pv']
        with self.assertRaisesRegex(ValueError,'duplicate'):
            module.profiles(inventory,schema)


if __name__=='__main__': unittest.main()
