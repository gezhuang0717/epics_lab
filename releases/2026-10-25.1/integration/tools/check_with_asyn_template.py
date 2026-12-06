#!/usr/bin/env python3
"""Offline msi check with the pinned official asynRecord template, no IOC."""
import hashlib
import json
from pathlib import Path
import subprocess
from audit_servers import record_blocks, uncomment

ROOT = Path(__file__).resolve().parents[2]
HERE = ROOT / 'integration'


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def main():
    previous = json.loads((HERE/'evidence/SOURCE_MACRO_RECOVERY_CHECK.json').read_text())
    official = json.loads((HERE/'vendor/ASYN_PROVENANCE.json').read_text())
    assert all(sha(ROOT/r['path']) == r['sha256'] for r in official['files'])
    msi = Path('/Users/zhuang/opt/anaconda3/epics/bin/darwin-x86/msi')
    rows = []
    for item in previous['files']:
        stem = 'recovered__'+item['source'].replace('/', '__').replace('.substitutions', '')
        source = HERE/'private-evidence/msi'/f'{stem}.substitutions'
        assert sha(source) == item['generated_substitution_sha256']
        # msi does not apply -M to file-path macros in substitution files.
        # Resolve this one known external template explicitly in a new copy.
        resolved = source.with_name('pinned_asyn__'+source.name)
        original_text = source.read_text()
        resolved.write_text(original_text.replace('$(EPICS_BASE)/db/asynRecord.db', str(HERE/'vendor/asyn-R4-46/db/asynRecord.db')))
        command = [str(msi), '-V', '-S'+str(resolved)]
        result = subprocess.run(command, capture_output=True, timeout=10)
        target = source.with_name('pinned_asyn__'+source.stem+'.db'); target.write_bytes(result.stdout)
        target.with_suffix('.stderr.txt').write_bytes(result.stderr)
        text = result.stdout.decode()
        rows.append({'source':item['source'], 'status':'PASS' if result.returncode == 0 and '$(' not in text else 'BLOCKED',
                     'source_substitution_sha256':sha(source), 'resolved_substitution_sha256':sha(resolved),
                     'external_path_replacements':original_text.count('$(EPICS_BASE)/db/asynRecord.db'), 'result_sha256':sha(target),
                     'record_definitions':len(record_blocks(uncomment(text))), 'returncode':result.returncode,
                     'diagnostics':result.stderr.decode().replace(str(ROOT), '<RELEASE>')})
    receipt = {'schema':1, 'status':'PASS' if all(r['status']=='PASS' for r in rows) else 'BLOCKED',
               'scope':'macro expansion only with recovered global templates and pinned official asynRecord candidate',
               'no_ioc_started':True,'no_legacy_imports':True,'files':rows,
               'summary':{'files':len(rows),'expanded':sum(r['status']=='PASS' for r in rows),
                          'record_definitions':sum(r['record_definitions'] for r in rows if r['status']=='PASS')},
               'inputs':{'integration/tools/check_with_asyn_template.py':sha(__file__),
                         'integration/vendor/ASYN_PROVENANCE.json':sha(HERE/'vendor/ASYN_PROVENANCE.json'),
                         'integration/evidence/SOURCE_MACRO_RECOVERY_CHECK.json':sha(HERE/'evidence/SOURCE_MACRO_RECOVERY_CHECK.json')},
               'limits':'New asyn template is a candidate, not proof of historical installed dependency. No database semantics/driver build/hardware acceptance. Private expanded databases excluded from publication.'}
    (HERE/'evidence/SOURCE_PINNED_ASYN_CHECK.json').write_text(json.dumps(receipt,indent=2)+'\n')
    print(json.dumps(receipt['summary']))
    assert receipt['status']=='PASS', receipt['summary']


if __name__ == '__main__':
    main()
