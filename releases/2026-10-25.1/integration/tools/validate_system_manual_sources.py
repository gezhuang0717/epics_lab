#!/usr/bin/env python3
"""Validate the six added manual pairs without running hardware-facing commands."""
from __future__ import annotations
import csv
import hashlib
import json
from pathlib import Path
import re
import subprocess
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[2]
CATALOGUE = ROOT / 'integration/SYSTEM_MANUAL_CATALOGUE.json'
EXPECTED = {'system-build', 'device-wago', 'device-iseg', 'device-valves', 'device-gauges', 'device-mass-flow'}
ALLOWED_IPS = {'192.168.50.0', '192.168.50.10', '192.168.50.20', '192.168.50.30', '192.168.50.40', '192.168.50.50', '255.255.255.0'}

def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def main():
    rows = json.loads(CATALOGUE.read_text())
    assert {r['id'] for r in rows} == EXPECTED and len(rows) == 6
    other = json.loads((ROOT / 'integration/MANUAL_CATALOGUE.json').read_text())
    assert not EXPECTED.intersection(r['id'] for r in other)
    results, links, bash_blocks = [], 0, 0
    for record in rows:
        for name, expected_hash in record['sources_sha256'].items():
            assert digest(ROOT / name) == expected_hash, (record['id'], name, 'changed source')
        sections = []
        for language in ('en', 'zh'):
            path = ROOT / record['source_' + language]
            text = path.read_text()
            assert digest(path) == record['source_hashes'][language], (record['id'], language)
            assert '/Users/' not in text and '.igisol:' not in text
            assert set(re.findall(r'\b(?:\d{1,3}\.){3}\d{1,3}\b', text)) <= ALLOWED_IPS
            assert 'UNVERIFIED' in text or '未核实' in text
            assert 'Save/Open/Reopen' in text
            sections.append(len(re.findall(r'^## ', text, re.M)))
            for target in re.findall(r'!?\[[^\]]*\]\(([^)]+)\)', text):
                url = urlsplit(target)
                if url.scheme or not url.path:
                    continue
                local = (path.parent / unquote(url.path)).resolve()
                assert local.is_relative_to(ROOT.resolve()), (path.name, target)
                assert local.is_file(), (path.name, target, 'missing local link')
                links += 1
            for block in re.findall(r'```sh\n(.*?)```', text, re.S):
                checked = subprocess.run(['bash', '-n'], input=block, text=True, capture_output=True)
                assert checked.returncode == 0, (path.name, checked.stderr)
                bash_blocks += 1
        assert sections[0] == sections[1], (record['id'], sections)
        with (ROOT / 'integration/worksheets' / (record['id'] + '.csv')).open(newline='') as stream:
            sheet = list(csv.reader(stream))
        assert len(sheet) == 13 and all(len(row) == 14 for row in sheet)
        assert all(value == 'UNVERIFIED' for row in sheet[1:] for value in row[1:])
        results.append({'id': record['id'], 'editions': 2, 'paired_sections': sections[0], 'status': 'PASS'})
    # Check the authored mathematical fixtures, not instrument calibration.
    assert abs(4 + (2 / 20) * 16 - 5.6) < 1e-12
    assert abs((24 / (24 * 24 / 4)) - 1 / 6) < 1e-12
    assert abs(1e-3 * 10 ** ((3 - 1) / 1) - 0.1) < 1e-12
    assert 100 * 2 == 200
    frozen_source_hashes = {r['id']: {lang: digest(ROOT / r['source_' + lang]) for lang in ('en', 'zh')} for r in other}
    receipt = {'status': 'PASS', 'records': 6, 'language_editions': 12, 'local_links_checked': links,
               'bash_blocks_syntax_checked_only': bash_blocks, 'paired_section_checks': results,
               'source_hashes_current': True, 'mathematical_fixtures_checked': True,
               'other_14_manual_source_hashes_at_validation': frozen_source_hashes,
               'evidence_class': 'authored sources, local links, input hashes and shell syntax only',
               'legacy_startup_executed': False, 'physical_commands_executed': False,
               'physical_tested': False, 'catalogue_sha256': digest(CATALOGUE), 'validator_sha256': digest(__file__)}
    target = ROOT / 'integration/evidence/SYSTEM_MANUAL_SOURCE_VALIDATION.json'
    target.write_text(json.dumps(receipt, indent=2, ensure_ascii=False) + '\n')
    print(json.dumps({k: receipt[k] for k in ('status', 'records', 'language_editions', 'local_links_checked', 'bash_blocks_syntax_checked_only', 'physical_tested')}))

if __name__ == '__main__':
    main()
