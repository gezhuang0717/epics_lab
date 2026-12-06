#!/usr/bin/env python3
"""Check source identity, paired requirements and non-live evidence boundaries."""
import csv
import hashlib
import json
import re
from pathlib import Path

root=Path(__file__).resolve().parent
record=json.loads((root/'IGISOL_REFERENCE_AUDIT.json').read_text())
collection=Path(record['source_collection'])
for source in record['sources']:
    path=collection/source['relative_path']
    assert hashlib.sha256(path.read_bytes()).hexdigest()==source['sha256'],str(path)
assert len(record['sources'])==34
assert len(record['findings'])==21
assert len({f['id'] for f in record['findings']})==21
assert len(record['bom_requirements'])==20
assert len(record['connection_requirements'])==10
for finding in record['findings']:
    for low,high in finding['local_anchor']['line_ranges']:
        assert low<=high
    for key in ['finding_en','finding_zh','required_change_en','required_change_zh']:
        assert finding[key]
for language in ['EN','ZH']:
    text=(root/f'INSTALLATION_CONNECTION_REQUIREMENTS_{language}.md').read_text()
    assert all('| '+f['id']+' |' in text for f in record['findings'])
    assert not re.search(r'\b(?:\d{1,3}\.){3}\d{1,3}\b',text)
    assert '.igisol' not in text
    assert 'RH=(I_mA-4)*100/16' in text
    assert len(text.splitlines())==199
for key in ['hardware_tested','live_connections_attempted','imported_code_executed','source_modified']:
    assert record[key] is False
with (root/'CONNECTION_WORKSHEET.csv').open() as stream:
    rows=list(csv.reader(stream))
assert len(rows)==11 and all(len(row)==15 for row in rows)
assert [6.25*i-25 for i in [4,12,20]]==[0,50,100]
receipt={
 'status':'passed','checked_local_date':'2026-10-25',
 'checks':['34 current source hashes','21 anchored findings and bilingual corrections','20 BOM rows','10 connection rows and unverified worksheet','both199line manuals include allfinding IDs','no numeric or inherited private endpoint in paired guides','humidity4mA0percent12mA50percent20mA100percent'],
 'hardware_tested':False,
 'outputs':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in root.iterdir() if p.is_file() and not p.name.startswith('._') and p.name!='VALIDATION.json'}
}
(root/'VALIDATION.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps({'status':'passed','source_hashes':34,'finding_pairs':21,'files_bound':len(receipt['outputs'])}))
