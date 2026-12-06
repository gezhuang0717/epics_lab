#!/usr/bin/env python3
"""Prepare all twelve disconnected future-lab contracts without legacy imports."""
import csv
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from epics_lab.adapters import CapabilityError, NativeEPICSContract


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def profiles(inventory, python_schema):
    result = []
    assert len(inventory['families']) == 12
    for family in inventory['families']:
        identifier = family['id']
        records = [row for row in inventory['records'] if row['family'] == identifier]
        names = [row['future_pv'] for row in records]
        if identifier == 'teslameter':
            names += [family['future_pv_prefix']+row['future_suffix'] for row in python_schema['teslameter']['declared_pvs']]
        if identifier == 'wago_collinear':
            names += [family['future_pv_prefix']+f'BIPOLAR{index}:{suffix}' for index in (1, 2) for suffix in ('POWER', 'ASYM')]
            names += [family['future_pv_prefix']+'GROUND:SOFT']
        contract = NativeEPICSContract(tuple(names), identifier)
        assert all(name.startswith(family['future_pv_prefix']) for name in contract.pv_names)
        # Contract creation must never imply transport/command availability.
        for action in (lambda: contract.read(names[0]), lambda: contract.write(names[0], 0)):
            try: action()
            except CapabilityError: pass
            else: raise AssertionError('Disconnected contract allowed I/O')
        result.append({'id':identifier,'title_en':family['title_en'],'title_zh':family['title_zh'],
                       'connection_state':'DISCONNECTED','runtime_available':False,'auto_start':False,'restore_outputs':False,
                       'interface':family['interface'],'dependencies':family['dependencies'],
                       'record_definition_refs':[row['id'] for row in records], 'future_pv_names':names,
                       'observed_modbus_maps':[row for row in inventory['modbus_maps'] if row['family']==identifier],
                       'manual_en':f'manuals/exports/server-{identifier}_EN.html',
                       'manual_zh':f'manuals/exports/server-{identifier}_ZH.html',
                       'static_contract_test':'PASS','native_driver_test':'BLOCKED: dependency build and replacement transport required',
                       'physical_test':'UNVERIFIED: exact device, connection and commissioning required',
                       'limit':'Names identify source definitions, not expanded installed hardware channels; no legacy startup or transport is imported.'})
    assert len({row['id'] for row in result}) == 12
    assert sum(len(row['record_definition_refs']) for row in result) == len(inventory['records']) == 352
    return result


def main():
    inventory_file = ROOT/'integration/SERVER_SOURCE_INVENTORY.json'
    schema_file = ROOT/'integration/PYTHON_PV_SCHEMA.json'
    inventory = json.loads(inventory_file.read_text())
    schema = json.loads(schema_file.read_text())
    result = profiles(inventory, schema)
    target = ROOT/'integration/profiles'; target.mkdir(exist_ok=True)
    for row in result:
        (target/(row['id']+'.json')).write_text(json.dumps(row,indent=2,ensure_ascii=False)+'\n')
    with (ROOT/'integration/SERVER_TEST_COVERAGE.csv').open('w',newline='') as stream:
        keys = ['id','static_contract_test','native_driver_test','physical_test','manual_en','manual_zh']
        writer = csv.DictWriter(stream,fieldnames=keys);writer.writeheader()
        writer.writerows({key:row[key] for key in keys} for row in result)
    receipt = {'status':'PASS','scope':'12 disconnected metadata/adapter contracts; no native legacy IOC or physical device run',
               'families':len(result),'source_record_definitions':352,'future_contract_names':sum(len(row['future_pv_names']) for row in result),
               'legacy_imports':False,'network_contacted':False,'physical_hardware':'not_used',
               'inputs':{str(path.relative_to(ROOT)):sha(path) for path in (inventory_file,schema_file,Path(__file__),ROOT/'epics_lab/adapters.py')},
               'outputs':{str(path.relative_to(ROOT)):sha(path) for path in target.glob('*.json') if not path.name.startswith('._')}}
    assert len(receipt['outputs'])==12
    (ROOT/'integration/evidence/SERVER_PREFLIGHT.json').write_text(json.dumps(receipt,indent=2)+'\n')
    print(json.dumps({key:receipt[key] for key in ('status','families','source_record_definitions','future_contract_names','scope')}))


if __name__ == '__main__':
    main()
