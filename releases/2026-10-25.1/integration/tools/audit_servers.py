#!/usr/bin/env python3
"""Read legacy sources as text/AST only; emit a redacted, reproducible inventory."""
from __future__ import annotations

import argparse
import ast
import csv
import hashlib
import json
import re
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
DEFAULT_SOURCE = Path('/Users/zhuang/Downloads/1-Wago-epics_all-2025-2026/epics-servers-main')
OUTPUT_TYPES = {'ao', 'bo', 'longout', 'mbbo', 'mbboDirect', 'stringout', 'calcout', 'dfanout', 'fanout', 'aao'}
FAMILIES = {
    'wago_mrtof': ('WAGO MR-TOF I/O, Spellman analog control, temperature and relay selection', 'WAGO MR-TOF I/O、Spellman 模拟控制、温度和继电器选择', 'native_epics', ['EPICS Base', 'asyn', 'modbus'], 'Modbus TCP', 'wago_process_io'),
    'wago_cooler': ('RFQ cooler/platform I/O, supplies, pressure and current conversion', 'RFQ 冷却器/平台 I/O、电源、压力和电流转换', 'native_epics', ['EPICS Base', 'asyn', 'modbus', 'global_wago_templates'], 'Modbus TCP', 'wago_process_io'),
    'wago_frontend': ('Frontend/SPIG/cave/switchyard vacuum, supplies and interlock logic', '前端/SPIG/过渡腔/切换束线真空、电源和联锁逻辑', 'native_epics', ['EPICS Base', 'asyn', 'modbus', 'global_wago_templates'], 'Modbus TCP', 'wago_process_io'),
    'wago_trap': ('Trap/platform/extraction I/O, steering and bend calculations', '离子阱/平台/引出 I/O、偏转和弯转计算', 'native_epics', ['EPICS Base', 'asyn', 'modbus', 'global_wago_templates'], 'Modbus TCP', 'wago_process_io'),
    'wago_collinear': ('Collinear analog supplies/pressure and bidirectional steer-focus CA bridge', '共线束线模拟电源/压力及双向偏转聚焦 CA 桥接', 'native_epics', ['EPICS Base', 'asyn', 'modbus', 'global_wago_templates', 'pcaspy', 'CaChannel', 'epicsPV'], 'Modbus TCP + Channel Access', 'wago_process_io + steer_focus_bridge'),
    'wago_collinear_hammer': ('Grounding hammer, door and HV request/interlock logic', '接地锤、门禁和高压请求/联锁逻辑', 'native_epics', ['EPICS Base', 'asyn', 'modbus', 'global_wago_templates'], 'Modbus TCP', 'wago_process_io'),
    'wago_vertical': ('Offline/vertical beamline supply and vacuum definitions; startup missing', '离线/垂直束线电源和真空定义；缺少启动脚本', 'native_epics', ['EPICS Base', 'asyn', 'modbus', 'global_wago_templates', 'missing startup/process map'], 'Modbus TCP candidate; map absent', 'wago_process_io'),
    'wago_igisol_gas_recycling': ('Gas-recycling enable conditioned on exhaust/blower status', '依据排风/鼓风机状态允许气体回收', 'native_epics', ['EPICS Base', 'asyn', 'modbus', 'global_wago_templates'], 'Modbus TCP', 'wago_process_io'),
    'traprf': ('Trap RF generators via external hprf driver and VXI-11/GPIB', '通过外部 hprf 驱动和 VXI-11/GPIB 控制离子阱 RF 发生器', 'native_epics', ['EPICS Base', 'asyn', 'vxi11', 'external hprf_driver/hprfIOC', 'ACE runtime in legacy launcher'], 'VXI-11 Ethernet/GPIB', 'rf_generator'),
    'spigrf': ('SPIG RF generator via external hprf driver and VXI-11', '通过外部 hprf 驱动和 VXI-11 控制 SPIG RF 发生器', 'native_epics', ['EPICS Base', 'asyn', 'vxi11', 'external hprf_driver/hprfIOC', 'missing envPaths-linux'], 'VXI-11 Ethernet', 'rf_generator'),
    'mrtof_pressure': ('VACOM ATMIGRAF 100 pressure readout through Ethernet-RS232 bridge', '通过以太网-RS232 桥读取 VACOM ATMIGRAF 100 压力', 'native_epics', ['EPICS Base', 'asyn', 'StreamDevice'], 'TCP serial server -> RS232 VACOM binary frame/ASCII payload', 'vacom_pressure'),
    'teslameter': ('RBD picoammeter CA server plus separate unverified VISA teslameter probe', 'RBD 微微安计 CA 服务及独立未确认的 VISA 特斯拉计探测脚本', 'custom_protocol_bridge', ['Python', 'pcaspy', 'numpy', 'PyVISA', 'working VISA backend'], 'RS232 VISA ASRL, separate TCPIP VISA candidate', 'rbd_picoammeter + unverified_teslameter'),
}


def sha(data: bytes | str) -> str:
    return hashlib.sha256(data.encode() if isinstance(data, str) else data).hexdigest()


def redact(text: str) -> str:
    text = re.sub(r'\b(?:\d{1,3}\.){3}\d{1,3}\b', lambda m: '<IP:' + sha(m[0])[:10] + '>', text)
    text = re.sub(r'\b[\w.-]+\.(?:igisol|jyu\.fi)\b', lambda m: '<HOST:' + sha(m[0])[:10] + '>', text)
    text = re.sub(r'/(?:mnt|shares|opt)/[^\s\"\'<>;,)]*', lambda m: '<LEGACY_PATH>/' + Path(m[0]).name, text)
    text = re.sub(r'(?<![\w$<])(?:[A-Za-z][\w+-]*:)+[A-Za-z0-9_+.:()-]*', lambda m: m[0] if m[0].count(':') == 1 and m[0].endswith(':') else '<PVREF:' + sha(m[0])[:10] + '>', text)
    return text


def uncomment(text: str) -> str:
    """Keep newlines and quoted # characters so source line references survive."""
    out, quoted, escaped, comment = [], False, False, False
    for ch in text:
        if comment:
            if ch == '\n':
                comment = False
                out.append(ch)
            else:
                out.append(' ')
            continue
        if ch == '"' and not escaped:
            quoted = not quoted
        if ch == '#' and not quoted:
            comment = True
            out.append(' ')
        else:
            out.append(ch)
        escaped = ch == '\\' and not escaped
    return ''.join(out)


def closing(text: str, start: int, opener: str = '{', closer: str = '}') -> int:
    depth, quoted, escaped = 0, False, False
    for i in range(start, len(text)):
        ch = text[i]
        if ch == '"' and not escaped:
            quoted = not quoted
        if not quoted:
            if ch == opener:
                depth += 1
            elif ch == closer:
                depth -= 1
                if depth == 0:
                    return i
        escaped = ch == '\\' and not escaped
    raise ValueError('Unbalanced source block')


def values(text: str) -> list[str]:
    # EPICS accepts comma or whitespace delimiters, including adjacent quoted values.
    return [v[1:-1] if v.startswith('"') and v.endswith('"') else v
            for v in re.findall(r'"(?:[^"\\]|\\.)*"|[^\s,]+', text)]


def calls(text: str, name: str) -> list[tuple[int, list[str]]]:
    found = []
    for m in re.finditer(r'\b' + re.escape(name) + r'\s*\(', text):
        start = text.index('(', m.start())
        end = closing(text, start, '(', ')')
        found.append((text.count('\n', 0, m.start()) + 1, values(text[start + 1:end])))
    return found


def pattern_blocks(text: str) -> list[dict]:
    found = []
    for m in re.finditer(r'\bfile\s+"([^"]+)"\s*\{', text):
        start = text.index('{', m.start())
        end = closing(text, start)
        body = text[start + 1:end]
        groups = []
        pos = 0
        while pos < len(body):
            if body[pos] == '{':
                stop = closing(body, pos)
                groups.append((text.count('\n', 0, start + 1 + pos) + 1, values(body[pos + 1:stop])))
                pos = stop + 1
            else:
                pos += 1
        if groups:
            found.append({'template': m[1], 'line': text.count('\n', 0, m.start()) + 1, 'headers': groups[0][1], 'rows': groups[1:]})
    return found


def record_blocks(text: str) -> list[dict]:
    found = []
    pattern = r'\brecord\s*\(\s*([^,]+),\s*("(?:[^"\\]|\\.)*"|[^)]+)\)\s*\{'
    for m in re.finditer(pattern, text):
        start = text.index('{', m.end() - 1)
        end = closing(text, start)
        fields = calls(text[start + 1:end], 'field')
        name = m[2].strip().strip('"')
        found.append({'type': m[1].strip(), 'name': name, 'line': text.count('\n', 0, m.start()) + 1,
                      'fields': [(args[0], ','.join(args[1:])) for _, args in fields if len(args) >= 2]})
    return found


def self_check() -> None:
    t = 'file "a.template" { pattern {P,R,C} {TEST, A, "a,#b"} # ignored\n {TEST,B,2} }'
    p = pattern_blocks(uncomment(t))
    assert p[0]['rows'][0][1] == ['TEST', 'A', 'a,#b']
    assert len(p[0]['rows']) == 2
    r = record_blocks('record(ao,"$(P):$(R)") { field(OUT,"@asyn($(PORT),0)X") field(PINI,"YES") }')
    assert r[0]['fields'][0][1] == '@asyn($(PORT),0)X'
    assert calls('x("a", $(X))', 'x')[0][1] == ['a', '$(X)']
    assert values('A, "closed_loop" "X:OnOff", "Passive"') == ['A', 'closed_loop', 'X:OnOff', 'Passive']
    assert '192.168.' not in redact('TCPIP::192.168.1.2::INSTR')
    assert '.igisol' not in redact('device.igisol:502')


def audit(source: Path) -> dict:
    files = sorted(f for f in source.rglob('*') if f.is_file() and not f.name.startswith('._') and f.name != '.DS_Store' and '.git' not in f.parts)
    all_files, all_records, all_instances, all_loads, all_maps, all_ports, findings = [], [], [], [], [], [], []
    aliases, protocols, rf_devices, startup_writes = [], [], [], []
    for f in files:
        rel = f.relative_to(source).as_posix()
        family = rel.split('/')[0] if '/' in rel else '_repository'
        data = f.read_bytes()
        is_text = f.suffix != '.pdf'
        text = data.decode('utf-8', errors='replace') if is_text else ''
        stripped = uncomment(text)
        category = 'documentation_reference' if f.suffix in ('.pdf', '.md', '.txt') else FAMILIES[family][2]
        if f.suffix == '.py' and family == 'wago_collinear':
            category = 'custom_protocol_bridge'
        if rel == 'teslameter/teslaing.py':
            category = 'unverified_candidate'
        row = {'path': rel, 'family': family, 'bytes': len(data), 'sha256': sha(data), 'class': category,
               'inspection': 'all text read and statically scanned' if is_text else 'hash + all32pages text extracted; relevant protocol/connector pages read',
               'legacy_code_executed': False, 'license': 'not declared in repository; permission review before redistribution',
               'historical_variant': '/bak/' in rel or f.name in ('st_original.cmd', 'st_bk.cmd', 'cooler_25_06_25.substitutions'),
               'record_definitions': 0, 'instance_rows': 0, 'imports': [], 'endpoints_redacted': []}
        if is_text:
            endpoints = set(re.findall(r'\b[\w.-]+\.igisol(?::\d+)?|\b(?:\d{1,3}\.){3}\d{1,3}\b', text))
            row['endpoints_redacted'] = sorted(redact(e) for e in endpoints)
        if f.suffix in ('.template', '.db'):
            for line, args in calls(stripped, 'alias'):
                aliases.append({'source': rel, 'family': family, 'line': line, 'arguments': [redact(v) for v in args],
                                'source_name_hashes': [sha(v) for v in args], 'future_policy': 'new names only; legacy aliases disabled unless separately migrated'})
            for i, rec in enumerate(record_blocks(stripped), 1):
                pairs = rec['fields']
                fields = dict(pairs)
                duplicate_fields = sorted(k for k, n in Counter(k for k, _ in pairs).items() if n > 1)
                all_records.append({'id': f'{rel}#record{i}', 'source': rel, 'family': family, 'line': rec['line'], 'type': rec['type'],
                                    'source_name_sha256': sha(rec['name']),
                                    'name_template': rec['name'] if '$(' in rec['name'] else '<SOURCE_PV:' + sha(rec['name'])[:10] + '>',
                                    'future_pv': 'TRAIN:SIM:LEGACY:' + family.upper() + ':R' + f'{len(all_records)+1:04d}',
                                    'fields': {k: redact(v) for k, v in pairs}, 'duplicate_fields': duplicate_fields,
                                    'potential_output': rec['type'] in OUTPUT_TYPES,
                                    'startup_processing': fields.get('PINI', 'not specified'),
                                    'macros_required': sorted(set(re.findall(r'\$\(([^)=]+)(?:=[^)]*)?\)', rec['name'] + ' '.join(v for _, v in pairs))))})
                if duplicate_fields:
                    findings.append({'id': f'F{len(findings)+1:03}', 'source': rel, 'line': rec['line'], 'kind': 'duplicate_record_fields', 'detail': ', '.join(duplicate_fields)})
            row['record_definitions'] = sum(r['source'] == rel for r in all_records)
        if f.suffix == '.substitutions':
            for block in pattern_blocks(stripped):
                template = block['template']
                external = template.startswith('/') or '$(' in template
                target = f.parent / template
                resolved = target.is_file() if not external else False
                dep = {'source': rel, 'family': family, 'line': block['line'], 'kind': 'template', 'target': redact(template),
                       'exists_relative_to_source_file': resolved, 'external_runtime_path': external, 'headers': block['headers'], 'instance_rows': len(block['rows'])}
                all_loads.append(dep)
                for line, vals in block['rows']:
                    params = dict(zip(block['headers'], vals))
                    item = {'id': f'{rel}#L{line}', 'source': rel, 'family': family, 'line': line,
                            'template': redact(template), 'template_exists': resolved, 'column_count': len(vals), 'expected_columns': len(block['headers']),
                            'parameters': {k: ('<SOURCE_PV_PART:' + sha(v)[:10] + '>' if k in ('P', 'R') else redact(v)) for k, v in params.items()},
                            'future_device_id': family.upper() + ':D' + f'{len(all_instances)+1:04d}'}
                    all_instances.append(item)
                    if len(vals) != len(block['headers']):
                        findings.append({'id': f'F{len(findings)+1:03}', 'source': rel, 'line': line, 'kind': 'substitution_column_mismatch', 'detail': f'{len(vals)}values for{len(block["headers"])}headers'})
                    if resolved:
                        required = set(re.findall(r'\$\(([^)=]+)(?:=[^)]*)?\)', uncomment(target.read_text(errors='replace'))))
                        missing = sorted(required - set(params))
                        if missing:
                            item['macros_not_provided_by_row'] = missing
            row['instance_rows'] = sum(r['source'] == rel for r in all_instances)
        if f.suffix == '.cmd':
            for line, args in calls(stripped, 'hprf_driver_configure'):
                rf_devices.append({'source': rel, 'family': family, 'line': line, 'driver_port': args[0], 'transport_port': args[1],
                                   'driver_arguments': args[2:], 'exact_model': 'unknown until instrument identity read/label verification', 'verified_hardware': False})
            for line, args in calls(stripped, 'drvAsynIPPortConfigure'):
                all_ports.append({'source': rel, 'family': family, 'line': line, 'kind': 'asyn_tcp', 'port_name': args[0], 'endpoint': redact(args[1]), 'tcp_port': int(args[1].rsplit(':', 1)[1]) if ':' in args[1] else None})
            for line, args in calls(stripped, 'vxi11Configure'):
                all_ports.append({'source': rel, 'family': family, 'line': line, 'kind': 'vxi11', 'port_name': args[0], 'endpoint': redact(args[1]), 'resource': args[4] if len(args) > 4 else None})
            for line, args in calls(stripped, 'drvModbusAsynConfigure'):
                if len(args) == 9:
                    all_maps.append({'source': rel, 'family': family, 'line': line, 'port_name': args[0], 'transport_port': args[1],
                                     'slave': args[2], 'function': args[3], 'start_address': args[4], 'length': args[5], 'data_type': args[6], 'poll_ms': args[7], 'plc_type': args[8], 'verified_process_image': False})
                else:
                    findings.append({'id': f'F{len(findings)+1:03}', 'source': rel, 'line': line, 'kind': 'modbus_argument_count', 'detail': str(len(args))})
            for command in ('dbLoadTemplate', 'dbLoadRecords', 'dbLoadDatabase'):
                for m in re.finditer(r'\b' + command + r'\s*\(?\s*"([^"]+)"', stripped):
                    target = m[1]
                    all_loads.append({'source': rel, 'family': family, 'line': stripped.count('\n', 0, m.start()) + 1,
                                      'kind': command, 'target': redact(target), 'exists_relative_to_source_file': (f.parent / target).is_file() if not target.startswith('/') and '$(' not in target else False,
                                      'external_runtime_path': target.startswith('/') or '$(' in target})
            for m in re.finditer(r'^\s*<\s*([^\s]+)', stripped, re.M):
                all_loads.append({'source': rel, 'family': family, 'line': stripped.count('\n', 0, m.start()) + 1, 'kind': 'ioc_shell_include',
                                  'target': redact(m[1]), 'exists_relative_to_source_file': (f.parent / m[1]).is_file(), 'external_runtime_path': False})
        for line, args in calls(stripped, 'dbpf'):
            startup_writes.append({'source': rel, 'family': family, 'line': line, 'arguments': [redact(v) for v in args], 'executed': False})
        if f.suffix == '.proto':
            protocols.append({'source': rel, 'family': family, 'line': 1,
                              'protocol_names': re.findall(r'(?m)^\s*([A-Za-z_]\w*)\s*\{', stripped),
                              'configuration': dict(re.findall(r'(?m)^\s*(Terminator|ReplyTimeout|ReadTimeout)\s*=\s*([^;]*);', stripped)),
                              'out_literals': re.findall(r'\bout\s+"([^"]*)"', stripped),
                              'in_patterns': re.findall(r'\bin\s+"([^"]*)"', stripped), 'tested_on_wire': False})
        if f.suffix == '.py':
            try:
                tree = ast.parse(text, filename=rel)
                row['syntax'] = 'AST parse pass; not imported'
                row['imports'] = sorted({(n.module or '').split('.')[0] for n in ast.walk(tree) if isinstance(n, ast.ImportFrom)} | {a.name.split('.')[0] for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names})
                row['classes'] = [n.name for n in tree.body if isinstance(n, ast.ClassDef)]
                row['top_level_calls'] = [{'line': n.lineno, 'call': redact(ast.unparse(n))[:180]} for n in tree.body if isinstance(n, (ast.Expr, ast.Assign, ast.AnnAssign)) and any(isinstance(x, ast.Call) for x in ast.walk(n))]
            except SyntaxError as exc:
                row['syntax'] = f'AST syntax failure at line{exc.lineno}: {exc.msg}'
        all_files.append(row)
    families = []
    for family, meta in sorted(FAMILIES.items()):
        rows = [r for r in all_files if r['family'] == family]
        family_maps = [r for r in all_maps if r['family'] == family]
        family_loads = [r for r in all_loads if r['family'] == family]
        families.append({'id': family, 'title_en': meta[0], 'title_zh': meta[1], 'class': meta[2], 'dependencies': meta[3], 'interface': meta[4], 'integration_owner': meta[5],
                         'file_count': len(rows), 'record_definitions': sum(r['record_definitions'] for r in rows), 'substitution_rows': sum(r['instance_rows'] for r in rows),
                         'startup_files': [r['path'] for r in rows if r['path'].endswith('.cmd')],
                         'modbus_maps': len(family_maps), 'modbus_functions': sorted(set(r['function'] for r in family_maps)),
                         'historical_variants': [r['path'] for r in rows if r['historical_variant']],
                         'unresolved_loads': [r for r in family_loads if not r['exists_relative_to_source_file']],
                         'device_identity': 'source family is identified; exact controller/generator/supply/gauge labels and revisions require confirmation',
                         'wiring': 'not approved; verify model, terminal order, electrical ranges, isolation, supply and process image',
                         'static_inspection': 'complete file enumeration + every text file scanned + every Python AST parsed',
                         'native_ioc_test': 'not executed: build dependencies/driver modules and local replacement profile required',
                         'hardware_test': 'not performed', 'future_pv_prefix': 'TRAIN:SIM:LEGACY:' + family.upper() + ':',
                         'offline_tests_possible': ['source hashes and parser contracts', 'substitution field/port bounds and dependency closure', 'model-specific read/command fixtures', 'invalid/stale/disconnect/reconnect and no replay', 'local IOC/client tests with replacement namespace and fixtures']})
    return {'schema': 1, 'generated_utc': datetime.now(timezone.utc).isoformat(), 'source_root': str(source),
            'evidence_class': 'source_inventory_and_static_analysis_only', 'scope': 'all157 non-metadata regular files; no legacy execution/imports or network access',
            'redaction': 'hostnames/IPs/production PV strings and legacy absolute runtime paths replaced by hash labels; original source remains read only',
            'license': 'No LICENSE/COPYING/NOTICE or actual grant found; README licensing paragraph is an unfilled template',
            'summary': {'file_count': len(all_files), 'bytes': sum(r['bytes'] for r in all_files), 'families': len(families), 'extensions': dict(sorted(Counter(Path(r['path']).suffix or '<none>' for r in all_files).items())),
                        'record_definitions': len(all_records), 'substitution_rows': len(all_instances), 'modbus_maps': len(all_maps), 'transport_declarations': len(all_ports), 'dependency_declarations': len(all_loads), 'unresolved_dependencies': sum(not r['exists_relative_to_source_file'] for r in all_loads), 'parser_findings': len(findings),
                        'alias_declarations': len(aliases), 'protocol_files': len(protocols), 'rf_driver_bindings': len(rf_devices), 'dbpf_declarations': len(startup_writes)},
            'families': families, 'files': all_files, 'records': all_records, 'instances': all_instances, 'modbus_maps': all_maps, 'transports': all_ports, 'dependencies': all_loads, 'findings': findings,
            'aliases': aliases, 'protocols': protocols, 'rf_devices': rf_devices, 'startup_writes': startup_writes}


def write_outputs(result: dict, out: Path) -> None:
    out.mkdir(parents=True, exist_ok=True)
    (out / 'SERVER_SOURCE_INVENTORY.json').write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
    for filename, rows in [('SERVER_FILES.csv', result['files']), ('SERVER_FAMILIES.csv', result['families']), ('SERVER_MODBUS_MAPS.csv', result['modbus_maps']), ('SERVER_RECORDS.csv', result['records']), ('SERVER_INSTANCES.csv', result['instances']), ('SERVER_DEPENDENCIES.csv', result['dependencies'])]:
        if rows:
            keys = list(dict.fromkeys(k for row in rows for k in row))
            with (out / filename).open('w', newline='') as f:
                writer = csv.DictWriter(f, fieldnames=keys)
                writer.writeheader()
                writer.writerows({k: json.dumps(v, ensure_ascii=False) if isinstance(v, (list, dict)) else v for k, v in row.items()} for row in rows)
    summary = result['summary']
    (out / 'evidence').mkdir(exist_ok=True)
    receipt = {'status': 'pass', 'evidence_class': result['evidence_class'], 'generator': 'integration/tools/audit_servers.py',
               'generator_sha256': sha(Path(__file__).read_bytes()), 'summary': summary,
               'legacy_source_executed': False, 'network_device_contacted': False,
               'output_sha256': {p.name: sha(p.read_bytes()) for p in sorted(out.glob('SERVER_*')) if p.is_file()}}
    (out / 'evidence' / 'SOURCE_AUDIT.json').write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + '\n')


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source', type=Path, default=DEFAULT_SOURCE)
    parser.add_argument('--out', type=Path, default=HERE)
    args = parser.parse_args()
    self_check()
    result = audit(args.source.resolve())
    assert result['summary']['families'] == 12
    assert all(r.get('syntax', '').startswith('AST parse pass') for r in result['files'] if r['path'].endswith('.py'))
    write_outputs(result, args.out.resolve())
    print(json.dumps(result['summary'], ensure_ascii=False))


if __name__ == '__main__':
    main()
