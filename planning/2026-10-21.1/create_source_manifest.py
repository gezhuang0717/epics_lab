"""Planning metadata only: hash selected sources without executing vendor code."""
from pathlib import Path
from collections import defaultdict
import hashlib
import json
import re
import sys

HERE = Path(__file__).resolve().parent
WAGO = Path('/Users/zhuang/Downloads/1-Wago-epics_all-2025-2026')
IGISOL = Path('/Users/zhuang/Downloads/1_codes_IGISOL_control-gitlab')
KIT = WAGO / '3.程序案例/makerobo_code'


def metadata(path):
    data = path.read_bytes()
    return {'path': str(path), 'bytes': len(data),
            'sha256': hashlib.sha256(data).hexdigest()}


notebooks = []
groups = defaultdict(list)
for path in sorted(KIT.rglob('*.ipynb')):
    if path.name.startswith('._'):
        continue
    item = metadata(path)
    notebook = json.loads(path.read_text(encoding='utf-8'))
    item['cells'] = len(notebook.get('cells', []))
    match = re.match(r'(\d+(?:-\d+)?)', path.name)
    item['case_id'] = match.group(1) if match else None
    notebooks.append(item)
    groups[item['sha256']].append(item)

cases = []
for digest, entries in groups.items():
    canonical = min(entries, key=lambda item: ('(1)' in item['path'],
                                              len(item['path'])))
    cases.append({'case_id': canonical['case_id'],
                  'canonical_path': canonical['path'], 'sha256': digest,
                  'duplicate_paths': [e['path'] for e in entries
                                      if e is not canonical]})
cases.sort(key=lambda item: tuple(int(s) for s in item['case_id'].split('-')))

selected = [
    WAGO / 'epics-servers-main/wago_mrtof/st_wago_mrtof.cmd',
    WAGO / 'epics-servers-main/wago_mrtof/mrtof.substitutions',
    WAGO / 'epics-servers-main/wago_mrtof/db/bo_bit.template',
    IGISOL / 'labctl/labctl/ioc/sim_ioc.py',
    IGISOL / 'epics-web-main/igisol_pressures/app.py',
    IGISOL / 'pymassscanner-zhuang/simple_epics_server.py',
    IGISOL / 'pymassscanner-zhuang/epics_GUI_demo.py',
    IGISOL / 'magnet-epics-python-drivers-main/README.md',
    IGISOL / 'higisol-platform-control_arduino-master/higisol_platform_ver02.ino',
    Path('/Volumes/PSSD/codex/1recent/Laboratory_Electronics_Instrumentation_Control_ZH_APS_v3/English/code_examples/wago_modbus_readonly_template.py'),
    Path('/Volumes/PSSD/codex/mulberry/memory/gui-features-20261018/integration/epics_commands.py'),
]
alternate = WAGO / '树莓派5 传感器入门套件客户资料 2024-4-11/树莓派code-good-2024-4-11'
selected += [alternate / name for name in [
    '6.轻触按键实验.ipynb', '16.模拟霍尔传感器实验.ipynb',
    '27.湿度传感器检测实验.ipynb']]

result = {
    'date': '2026-10-21', 'timezone': 'Europe/Helsinki',
    'scope': 'Planning inventory and selected static reading only; no source execution',
    'generator_python': sys.version,
    'source_roots': [str(WAGO), str(IGISOL)],
    'notebook_count': len(notebooks), 'distinct_case_count': len(cases),
    'duplicate_count': len(notebooks) - len(cases),
    'notebooks': notebooks, 'cases': cases,
    'helpers': [metadata(p) for p in sorted(KIT.glob('*.py'))
                if not p.name.startswith('._')],
    'selected_references': [metadata(p) for p in selected],
    'limits': ['Physical BOM is unverified',
               'Full cell audit and source-version comparison remain pending',
               'No credentials or archive contents included',
               'Hashes bind source bytes at generation, not hardware behavior'],
}
target = HERE / 'SOURCE_MANIFEST.json'
target.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n',
                  encoding='utf-8')
print(json.dumps({'manifest': str(target), 'notebooks': len(notebooks),
                  'distinct_cases': len(cases),
                  'duplicates': len(notebooks) - len(cases),
                  'helpers': len(result['helpers']),
                  'selected_references': len(selected)}, ensure_ascii=False))
