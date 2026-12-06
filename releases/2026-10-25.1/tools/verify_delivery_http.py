"""Check documented loopback files and retain the bounded browser review record."""
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import urlopen
import zipfile

ROOT = Path(__file__).resolve().parents[1]
BASE = 'http://127.0.0.1:8771/'


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def main():
    names = [
        'manuals/index.html', 'site/manuals_en.html', 'site/manuals_zh.html',
        'site/pv_en.html', 'site/assets/site.css', 'site/assets/site.js',
        'manuals/exports/kit-15_EN.html', 'manuals/exports/kit-15_ZH.html',
        'manuals/exports/device-wago_EN.html', 'manuals/exports/device-wago_ZH.html',
        'manuals/exports/system-build_EN.html', 'manuals/exports/system-build_ZH.html',
        'manuals/exports/device-mass-flow_EN.pdf', 'manuals/exports/device-mass-flow_ZH.docx',
        'integration/diagrams/wago-bench.svg', 'integration/worksheets/device-wago.csv',
        'outputs/studio-supply_sweep-20261025-181728-815521/project-report.html',
        'outputs/studio-supply_sweep-20261025-181728-815521/project-points.csv',
        'outputs/studio-supply_sweep-20261025-181728-815521/project-trend.svg',
        'integration/evidence/zero1-20261025-160045-196727/report.html',
    ]
    files = {}
    for name in names:
        with urlopen(BASE + name, timeout=10) as response:
            data = response.read()
            assert response.status == 200
        path = ROOT / name
        assert data == path.read_bytes(), name
        if path.suffix == '.pdf':
            assert data.startswith(b'%PDF-')
        if path.suffix == '.docx':
            with zipfile.ZipFile(path) as archive:
                assert 'word/document.xml' in archive.namelist()
        files[name] = sha(path)
    private = next(p for p in (ROOT/'integration/private-evidence').rglob('*') if p.is_file() and not p.name.startswith('._'))
    denied = [str(private.relative_to(ROOT)), '.venv/pyvenv.cfg',
              'manuals/exports/', 'manuals/._index.html', '../README.md']
    for name in denied:
        try:
            with urlopen(BASE + name, timeout=10):
                raise AssertionError('Preview unexpectedly served: ' + name)
        except HTTPError as error:
            assert error.code == 404, name
    screenshots = [
        'evidence/browser-manual-lesson-ZH.png', 'evidence/browser-wago-diagram-EN.png',
        'evidence/browser-pv-units-EN.png', 'evidence/browser-supply-report.png',
        'evidence/browser-supply-plots.png',
    ]
    result = {
        'status': 'PASS', 'generated_utc': datetime.now(timezone.utc).isoformat(),
        'evidence_class': 'representative_actual_browser_UI_plus_exact_HTTP_file_checks',
        'browser': 'Codex in-app browser, browser2/tab1, normal side-panel viewport',
        'observed_UI_checks': [
            'Manual library search15 showed only kit15; English to Chinese retained that manual.',
            'Chinese contents link opened the intended principle section.',
            'Unmatched manual search showed explicit Chinese empty-result text.',
            'device-wago search showed one card; its Read control opened the English WAGO manual.',
            'WAGO language control retained the same guide; its diagram contents link displayed the editable concept.',
            'PV search found TRAIN:SIM:LAB:THERMAL:KI:CMD with display unit%/(degC*s), linked to thermal contract.',
            'Native ZERO1 report visibly showed command/echo/STOP results and saved CSV link.',
            'Studio supply report visibly showed COMPLETED/confirmedSTOP, nine phase observations, curves and CSV controls.',
        ],
        'HTTP_files_sha256': files, 'denied_routes': denied,
        'screenshots_sha256': {name: sha(ROOT/name) for name in screenshots},
        'limitations': [
            'Representative browser workflows, not a fresh-user timing study.',
            'No browser device control; no connected-device evidence.',
            'No download was written outside this project.',
            'Every manual link/export is checked separately by static and manual-library validators.',
        ],
        'validator_sha256': sha(__file__),
    }
    (ROOT/'evidence/BROWSER_DELIVERY.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({'status':'PASS','exact_HTTP_files':len(files),'denied_routes':len(denied)}))


if __name__ == '__main__':
    main()
