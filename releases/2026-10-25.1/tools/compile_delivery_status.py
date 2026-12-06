"""Combine current bounded evidence; never run or infer a hardware test."""
from datetime import datetime,timezone
import csv
import hashlib
import json
from pathlib import Path
import re
import sys

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from epics_lab.catalogue import CASES,specs
from epics_lab.lab_models import SPECS
from epics_lab.projects import verify_project
from epics_lab.recording import reopen


def sha(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def load(name):return json.loads((ROOT/name).read_text())


def bound(pattern,field):
    for path in sorted((ROOT/'evidence').glob(pattern),reverse=True):
        row=json.loads(path.read_text())
        if str(row.get('status','')).lower() not in ('pass','passed'):continue
        hashes=row.get(field,{})
        if hashes and all((ROOT/name).is_file() and sha(ROOT/name)==value for name,value in hashes.items()):
            assert not row.get('qt_slot_errors')
            return str(path.relative_to(ROOT)),row
    raise AssertionError('No current receipt: '+pattern)


def main():
    inherited=load('evidence/INHERITED_KIT_CHECK.json')
    assert inherited['status']=='PASS' and inherited['cases']==41
    assert all(sha(ROOT/name)==value for name,value in inherited['source_hashes'].items())
    parent=ROOT/inherited['parent_release']
    assert sha(parent/inherited['parent_receipt'])==inherited['parent_receipt_sha256']
    for item in inherited['bundles'].values():
        assert sha(parent/item['bundle']/'manifest.json')==item['manifest_sha256']
        reopen(parent/item['bundle'])
    lab_path,lab=bound('lab-controls-*/receipt.json','source_sha256')
    studios={}
    for identity in ('vacuum_cycle','supply_sweep','thermal_response'):
        path,row=bound('studio-*-'+identity+'/receipt.json','source_sha256')
        project=verify_project(ROOT/row['bundle'])
        assert project['state']=='COMPLETED' and project['stop_confirmed']
        studios[identity]={'status':'PASS','receipt':path,'receipt_sha256':sha(ROOT/path),'profile':row['profile'],
                           'bundle':row['bundle'],'report':row['bundle']+'/project-report.html','scope':'native Qt and actual localhost CA synthetic workflow'}
    log=(ROOT/'evidence/final-regressions.log').read_text()
    count=int(re.search(r'Ran (\d+) tests',log)[1]);assert log.rstrip().endswith('OK')
    install=load('evidence/CLEAN_INSTALLATION.json');assert install['status']=='PASS'
    zero=load('integration/evidence/ZERO1_IOC_CHECK.json');assert zero['status']=='PASS' and zero['checks']['owned_processes_and_ports_cleaned']
    preflight=load('integration/evidence/SERVER_PREFLIGHT.json');assert preflight['status']=='PASS' and preflight['families']==12
    msi=load('integration/evidence/SOURCE_PINNED_ASYN_CHECK.json');assert msi['status']=='PASS' and msi['summary']['expanded']==22
    manuals=load('evidence/MANUAL_LIBRARY_VALIDATION.json') if (ROOT/'evidence/MANUAL_LIBRARY_VALIDATION.json').exists() else {'status':'PENDING'}
    website=load('docs/STATIC_VALIDATION.json') if (ROOT/'docs/STATIC_VALIDATION.json').exists() else {'passed':False}
    browser=load('evidence/BROWSER_DELIVERY.json') if (ROOT/'evidence/BROWSER_DELIVERY.json').exists() else {'status':'PENDING'}
    complete=manuals['status']=='PASS' and website.get('passed') and browser['status']=='PASS'
    status='complete_for_declared_simulator_and_manual_scope' if complete else 'software_verified_document_review_in_progress'
    matrix=[]
    for identity in CASES:
        matrix.append({'source':'epics_lab/data/cases.json','device':'kit-'+identity,'PVs':len(specs(identity)),
                       'inspection':'catalogued','model':'PASS','native_test':'inherited named scenario PASS',
                       'evidence':'evidence/INHERITED_KIT_CHECK.json','manual_EN':f'manuals/exports/kit-{identity}_EN.html',
                       'manual_ZH':f'manuals/exports/kit-{identity}_ZH.html','physical':'UNVERIFIED'})
    for family in SPECS:
        matrix.append({'source':'epics_lab/lab_models.py','device':family,'PVs':len(SPECS[family]),'inspection':'authored model',
                       'model':'PASS','native_test':'three presets PASS','evidence':lab_path,
                       'manual_EN':f'manuals/exports/lab-{family.lower()}_EN.html','manual_ZH':f'manuals/exports/lab-{family.lower()}_ZH.html','physical':'UNVERIFIED'})
    inventory=load('integration/SERVER_SOURCE_INVENTORY.json')
    for family in inventory['families']:
        identity=family['id']
        matrix.append({'source':'integration/SERVER_SOURCE_INVENTORY.json','device':identity,'PVs':'source definitions '+str(family['record_definitions']),
                       'inspection':'all files static; substitution expansion candidate PASS','model':'disconnected contract PASS',
                       'native_test':'BLOCKED: driver build + model-specific fixture','evidence':'integration/evidence/SERVER_PREFLIGHT.json',
                       'manual_EN':f'manuals/exports/server-{identity}_EN.html','manual_ZH':f'manuals/exports/server-{identity}_ZH.html','physical':'UNVERIFIED'})
    with (ROOT/'evidence/SOURCE_DEVICE_PV_TEST_MANUAL.csv').open('w',newline='') as stream:
        writer=csv.DictWriter(stream,fieldnames=list(matrix[0]));writer.writeheader();writer.writerows(matrix)
    common={'release':ROOT.name,'generated_utc':datetime.now(timezone.utc).isoformat(),'status':status,
            'scope':'41 kit simulations,9 LAB presets,3 QUICK Studio projects, native Base soft-record exercise,75 topic manuals + complete EN/ZH book.12 legacy server families inspected/preflighted; native legacy drivers and physical devices unaccepted.',
            'tests':{'count':count,'log':'evidence/final-regressions.log','sha256':sha(ROOT/'evidence/final-regressions.log')},
            'native_lab':{'receipt':lab_path,'sha256':sha(ROOT/lab_path)},'studio_projects':studios,
            'kit':'evidence/INHERITED_KIT_CHECK.json','installation':'evidence/CLEAN_INSTALLATION.json',
            'zero_to_one':'integration/evidence/ZERO1_IOC_CHECK.json','source_preflight':'integration/evidence/SERVER_PREFLIGHT.json',
            'macro_expansion':'integration/evidence/SOURCE_PINNED_ASYN_CHECK.json','manuals':{'status':manuals['status'],'receipt':'evidence/MANUAL_LIBRARY_VALIDATION.json'},
            'website':website.get('passed',False),'browser':browser['status'],
            'hardware':'UNVERIFIED_NOT_USED','fresh_user':'NOT_MEASURED','Linux_Windows_Pi':'NOT_VERIFIED',
            'native_legacy_driver_builds':'NOT_PERFORMED','FULL_native_Studio_profiles':'NOT_PERFORMED',
            'generator_sha256':sha(__file__)}
    for name in ('DELIVERY_STATUS.json','EXPANSION_STATUS.json','STUDIO_STATUS.json'):
        (ROOT/'evidence'/name).write_text(json.dumps(common,indent=2)+'\n')
    from tools.build_docs import BATCHES
    release=dict(common,source_cases=41,runtime_pvs=985,cases=[{'case_id':i,'batch':next(b for b,m in BATCHES.items() if i in m),
                 'ioc_client':{'normal':'pass','scope':'one inherited named scenario'},'desktop':'native_panel_sample_displayed','physical':'UNVERIFIED'} for i in CASES])
    (ROOT/'evidence/RELEASE_STATUS.json').write_text(json.dumps(release,indent=2)+'\n')
    print(json.dumps({'status':status,'tests':count,'kit':41,'lab_presets':9,'Studio_QUICK':3,'legacy_families_static_only':12,'manual_review':manuals['status']}))


if __name__=='__main__':main()
