#!/usr/bin/env python3
"""Generate bilingual source findings and provenance without importing legacy code."""
from __future__ import annotations

import ast
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

from audit_servers import DEFAULT_SOURCE, HERE, redact, sha

IGISOL = Path('/Volumes/PSSD/codex/1_codes_IGISOL_control-gitlab')
REPAIRS = [
 ('R01', 'all .cmd / substitutions', 'Dependency closure and versions', 'Recover global templates from the hash-recorded IGISOL candidate, then supply compatible Base/asyn/modbus/StreamDevice/HPRF builds. A recoverable reference is not the original installed revision.', '依赖闭合和版本', '从已记录哈希的 IGISOL 候选来源恢复全局模板，再提供兼容的 Base/asyn/modbus/StreamDevice/HPRF 构建；可恢复的引用并不等于原实验室安装版本。'),
 ('R02', 'all .cmd / .db / .py', 'Namespace, endpoint and resource ownership', 'Replace laboratory endpoints and production PV names in a new profile. One physical connection has one owner. Eight endpoint hash groups occur in more than one family, including historical variants; do not launch every legacy IOC together.', '命名空间、端点和资源所有权', '在新配置中替换实验室端点和生产 PV 名称；每个实物连接只能有一个所有者。八组端点哈希跨越多个系列（含历史版本），不能把旧 IOC 全部同时启动。'),
 ('R03', 'wago_mrtof/db/bo_bit.template:7; global templates', 'Startup processing and command replay', 'PINI YES/1/RUNNING and initialization fanouts can process outputs or restore requested/on-off values. The recovered bo_bit template also scans outputs every0.1s. Stage read-only startup, explicit enable and no output replay; test restart/reconnect separately.', '启动处理和命令重放', 'PINI YES/1/RUNNING 与初始化 fanout 可能处理输出或恢复设定/开关值；恢复的 bo_bit 模板还每0.1秒扫描输出。需只读启动、明确使能且不重放输出，并分别测试重启与重连。'),
 ('R04', 'recovered spellman_MPS_series_io_with_interlocks.template:64-147', 'Do not inherit bypass as a safety decision', 'The legacy template contains a low-demand threshold branch and a 1200-second temporary interlock bypass. Preserve as reviewed historical logic only; a future hardware profile needs separately approved hardwired protection and policy.', '不得直接继承联锁旁路作为安全决策', '旧模板含低设定值阈值分支和 1200 秒临时联锁旁路。仅作为已审阅的历史逻辑保存；未来实物配置需要独立批准的硬接线保护和策略。'),
 ('R05', 'all drvModbusAsynConfigure declarations', 'Verify the actual process image', 'Function2/4 reads and5/6 writes, lengths, signedness, masks and 512/256 offsets are source settings only. Confirm exact WAGO controller, ordered modules, terminal widths and electrical ranges before connecting.', '核实实际过程映像', '功能码 2/4 读、5/6 写、长度、符号、掩码及 512/256 偏移均只是源代码设定。连接前核实 WAGO 控制器、模块顺序、端子宽度与电气范围。'),
 ('R06', 'wago_mrtof/db/WAGO_analog_IO.template:35; mrtof.substitutions:4-12', 'Separate device calibration', 'A hard-coded correction is embedded in the template instantiated for multiple channels. Re-establish per-device calibration, polarity, units and measurement evidence; do not carry one supply correction to every channel.', '分离设备校准', '被多个通道实例化的模板含硬编码修正；需逐设备重建校准、极性、单位及测量证据，不可把一台电源的修正套到所有通道。'),
 ('R07', 'wago_frontend/st_frontend.cmd:46; wago_vertical', 'Complete and reconcile startup files', 'Frontend calls modbusInterposeConfig for a commented-out transport; vertical contains no startup script. Resolve these explicitly and select current files over backups before declaring any native IOC usable.', '补齐并协调启动文件', '前端对已注释掉的传输端口调用 modbusInterposeConfig；垂直束线缺少启动脚本。须明确修复并选择当前文件而非备份，才能声明原生 IOC 可用。'),
 ('R08', 'teslameter/teslaing.py:4-8; picoammeter.py:24', 'Remove import-time device discovery/open', 'teslaing.py enumerates VISA resources and opens a TCPIP resource at import; picoammeter.py creates a VISA resource manager at import. Constructors/start methods must own deferred connection and bounded cleanup.', '消除导入时设备探测/打开', 'teslaing.py 导入即枚举 VISA 并打开 TCPIP 资源；picoammeter.py 导入即创建 VISA 管理器。连接应延迟到明确的构造/启动流程，并有界地清理。'),
 ('R09', 'teslameter/picoammeter.py:44-114', 'RBD parser and transaction errors', 'Constructor writes filter/range/interval defaults. Identification assumes a nonempty reply; sample parser assumes field count, numeric value and a supported SI prefix. Add strict model/response/unit checks, finite timeouts and invalid-data quality; preserve valid negative current.', 'RBD 解析和事务错误', '构造器会写滤波/量程/间隔默认值；识别假定回复非空，采样假定字段数、数值和 SI 前缀有效。需严格型号/回复/单位校验、有界超时和无效数据质量，同时保留合法负电流。'),
 ('R10', 'teslameter/pcaspy_picoammeter.py:14-89', 'Align writable PV schema and worker lifecycle', 'Only Current and Filter are declared. Range/Interval are mapped but not declared; RESET/TEST/ACKNOWLEDGE queue types are not handled. Writes lack explicit success, broad exceptions hide failures, reads lack a failure path and cleanup can reference an uncreated driver. Add serialization, bounds, error status and guaranteed shutdown.', '对齐可写 PV 与工作线程生命周期', '实际只声明 Current 和 Filter；Range/Interval 有映射但未声明，RESET/TEST/ACKNOWLEDGE 队列类型未处理。写入无明确成功返回，广泛异常隐藏失败，读取缺错误路径，清理可能引用未创建的 driver；需串行化、边界、错误状态和可靠关闭。'),
 ('R11', 'wago_collinear/steer_focus/steer_focus_EPICS_functionality.py', 'Steer/focus initialization and races', 'Initialization writes CA values, recursive reconnect can grow the stack, callbacks race with polling and two-plate updates are not atomic. Separate pure forward/inverse equations, finite validation and acknowledgement from explicit serialized output application; cancellation must not reverse relay polarity on reconnect.', '偏转/聚焦初始化与竞态', '初始化写 CA 值，递归重连可能累积调用栈，回调与轮询存在竞态，双极板更新并非原子事务。需分离纯正/逆变换、数值校验、确认与明确的串行输出；重连不能自动切换极性继电器。'),
 ('R12', 'mrtof_pressure/moxa-mrtof-pressure.proto:6-18; PDFpp23-27', 'VACOM framing, CRC and timeout', 'The source requests ASCII mbar data in a24-byte VACOM frame, so %f is plausible. Validate full response length, ACK/NAK, command, finite value and CRC16(0xA001, init0xFFFF). The300ms reply limit is shorter than the manual500ms maximum. Test fragmentation, corruption, timeout and resynchronization.', 'VACOM 帧、CRC 与超时', '源代码用 24 字节 VACOM 帧请求 ASCII mbar 数据，%f 本身合理。需校验完整长度、ACK/NAK、命令、有限数值与 CRC16(0xA001，初值0xFFFF)。300ms 回复限制短于手册的500ms 上限；需测试分片、损坏、超时与重同步。'),
 ('R13', 'recovered labctl/epics_patches/hprf/hprf_driver.cpp:441-481,595-637', 'Model-specific RF capability and identity parsing', 'The patched candidate recognizes33120A/33210A/33220A/33250A/33520B. For33120A query_output assumes true and set_output returns success without sending OFF. char model[10] with sscanf width10 also leaves no space for a terminator for a10-character token. Inspect/repair the working copy and test exact models before compiling or using hardware.', 'RF 型号能力与识别解析', '补丁候选识别 33120A/33210A/33220A/33250A/33520B。对33120A，query_output 假定开，set_output 不发送 OFF 就返回成功；char model[10] 配 sscanf 宽度10 也没有给10字符标识符留终止符位置。构建或接实物前需在工作副本中检查修复并逐型号测试。'),
 ('R14', '12 record definitions listed in SERVER_SOURCE_INVENTORY.json', 'Duplicate alarm fields and accepted short rows', 'Twelve records repeat HSV or ZSV. The37 short substitution rows omit a trailing SCAN column that the recovered bo_bit template does not consume; their official macro expansion succeeds. msi also accepts comma/whitespace delimiters, including vertical adjacent quoted values. These accepted formatting cases are not syntax defects. Verify intended alarm fields and recheck macro contracts if the selected template changes.', '重复报警字段与可接受短行', '十二个记录重复 HSV 或 ZSV。37 个短替换行省略尾部 SCAN 列，而恢复的 bo_bit 模板不使用该宏，官方宏展开成功。msi 也支持逗号/空白分隔，包括垂直束线相邻引号值。这些可接受格式不是语法故障；需核实报警字段，并在所选模板更换时重新检查宏契约。'),
 ('R15', 'README.md; recovered templates and HPRF headers', 'Source licence and publication', 'Repository README is a stock template with no actual licence grant. Recovered driver has authorship but no licence declaration in the inspected files. Keep original licensed/raw material and private expansions local; publish independently authored interfaces only after a licence/provenance review.', '源码许可与发布', '仓库 README 是默认模板，没有实际许可授权。已检查的恢复驱动有作者信息但无许可声明。原始/受许可资料及私有展开结果保留本地；经许可和来源审查后再发布独立编写的接口。'),
]


def literal(node: ast.AST, names: dict):
    if isinstance(node, ast.Constant):
        return node.value
    if isinstance(node, ast.Name):
        return names[node.id]
    if isinstance(node, (ast.Tuple, ast.List)):
        return [literal(n, names) for n in node.elts]
    if isinstance(node, ast.Dict):
        return {literal(k, names): literal(v, names) for k, v in zip(node.keys, node.values)}
    raise ValueError('Only literal source data may be extracted')


def python_schema() -> dict:
    source = DEFAULT_SOURCE / 'teslameter/pcaspy_picoammeter.py'
    tree = ast.parse(source.read_text())
    pvdb = next(literal(n.value, {}) for n in tree.body if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == 'pvdb' for t in n.targets))
    definitions = DEFAULT_SOURCE / 'wago_collinear/steer_focus/steer_focus_definitions.py'
    names = {}
    for n in ast.parse(definitions.read_text()).body:
        if isinstance(n, ast.Assign) and len(n.targets) == 1 and isinstance(n.targets[0], ast.Name):
            names[n.targets[0].id] = literal(n.value, names)
    steering = []
    for i, device in enumerate(names['bipolar_devices'], 1):
        steering.append({'id': 'BIPOLAR' + str(i), 'source_plate_pv_hashes': [sha(v) for v in device[:2]], 'source_control_pv_hashes': [sha(v) for v in device[2:4]],
                         'source_line_pv_hash': sha(device[4]), 'polarity_relay_configured': device[5] is not None,
                         'generated_controls': [{'future_suffix': 'POWER', 'unit': 'V'}, {'future_suffix': 'ASYM', 'unit': 'V'}]})
    return {'evidence_class': 'AST_literal_schema_extraction_only', 'legacy_imports': False,
            'teslameter': {'source': str(source.relative_to(DEFAULT_SOURCE)), 'sha256': sha(source.read_bytes()),
                            'declared_pv_count': len(pvdb), 'declared_pvs': [{'source_suffix': k, 'future_suffix': k.upper(), 'metadata': v} for k, v in pvdb.items()],
                            'missing_declarations_for_mapped_controls': ['Range', 'Interval'], 'source_has_quality_or_status_pv': False,
                            'startup_current_value_A': 0.001, 'startup_value_is_not_a_measurement': True},
            'steer_focus': {'source': str(definitions.relative_to(DEFAULT_SOURCE)), 'sha256': sha(definitions.read_bytes()),
                            'configured_bipolar_devices': steering, 'generated_control_count': 4, 'additional_soft_ground_pv_count': 1,
                            'has_hardware_readback_or_output_ack': False,
                            'note': 'Source soft ground name replaced by a safe future namespace; no source CA values contacted.'}}


def reuse_provenance(inventory: dict) -> dict:
    roots = [IGISOL / 'epics-servers-main', IGISOL / 'epics-servers-main 2']
    globals_ = []
    for f in sorted((roots[0] / 'global_wago_templates').glob('*.template')):
        other = roots[1] / 'global_wago_templates' / f.name
        globals_.append({'name': f.name, 'path': str(f), 'sha256': sha(f.read_bytes()), 'bytes': f.stat().st_size,
                         'sibling_path': str(other), 'sibling_sha256': sha(other.read_bytes()) if other.is_file() else None,
                         'sibling_identical': other.is_file() and other.read_bytes() == f.read_bytes(),
                         'inspection': 'all text read and static record/macro review; not loaded', 'licence': 'not declared'})
    comparison = []
    for item in inventory['files']:
        f = roots[0] / item['path']
        comparison.append({'relative_path': item['path'], 'exists_in_recovery_tree': f.is_file(),
                           'source_sha256': item['sha256'], 'recovery_sha256': sha(f.read_bytes()) if f.is_file() else None,
                           'identical': f.is_file() and sha(f.read_bytes()) == item['sha256']})
    hprf = []
    for f in sorted((IGISOL / 'labctl/epics_patches/hprf').iterdir()):
        if f.is_file() and not f.name.startswith('._'):
            hprf.append({'path': str(f), 'name': f.name, 'sha256': sha(f.read_bytes()), 'bytes': f.stat().st_size,
                         'inspection': 'static text read; no compilation or driver loading', 'licence': 'authorship header present; no licence grant in inspected source'})
    return {'evidence_class': 'source_comparison_and_recovery_candidates', 'global_templates': globals_, 'hprf_candidates': hprf,
            'comparison': comparison, 'comparison_summary': {'original_files': len(comparison), 'same_named_exists': sum(r['exists_in_recovery_tree'] for r in comparison), 'same_bytes': sum(r['identical'] for r in comparison),
                                                           'different_bytes': sum(r['exists_in_recovery_tree'] and not r['identical'] for r in comparison), 'absent': sum(not r['exists_in_recovery_tree'] for r in comparison)},
            'all19_global_templates_match_selected_sibling': len(globals_) == 19 and all(r['sibling_identical'] for r in globals_),
            'verified_rf_model_branches': ['33120A', '33210A', '33220A', '33250A', '33520B'],
            'limits': ['Candidate equality is not full-tree identity or licence permission', 'No historical installed driver/template version was recovered from a live system', 'Original Downloads and IGISOL source trees remain unchanged']}


def main() -> None:
    inventory = json.loads((HERE / 'SERVER_SOURCE_INVENTORY.json').read_text())
    baseline = json.loads((HERE / 'evidence/SOURCE_MACRO_CHECK.json').read_text())
    recovered = json.loads((HERE / 'evidence/SOURCE_MACRO_RECOVERY_CHECK.json').read_text())
    provenance = reuse_provenance(inventory)
    schema = python_schema()
    repairs = [{'id': r[0], 'source': r[1], 'title_en': r[2], 'detail_en': r[3], 'title_zh': r[4], 'detail_zh': r[5], 'status': 'identified; future working-copy repair and regression required'} for r in REPAIRS]
    shared = defaultdict(list)
    for row in inventory['transports']:
        shared[row['endpoint']].append(row)
    ownership = [{'endpoint_hash_label': key, 'families': sorted(set(r['family'] for r in rows)), 'declarations': rows, 'status': 'consolidate physical connection ownership; includes historical declarations'}
                 for key, rows in shared.items() if len(set(r['family'] for r in rows)) > 1]
    (HERE / 'SERVER_REUSE_PROVENANCE.json').write_text(json.dumps(provenance, ensure_ascii=False, indent=2) + '\n')
    (HERE / 'PYTHON_PV_SCHEMA.json').write_text(json.dumps(schema, ensure_ascii=False, indent=2) + '\n')
    (HERE / 'SOURCE_REPAIRS.json').write_text(json.dumps(repairs, ensure_ascii=False, indent=2) + '\n')
    (HERE / 'SERVER_OWNERSHIP_CONFLICTS.json').write_text(json.dumps(ownership, ensure_ascii=False, indent=2) + '\n')
    for language in ('EN', 'ZH'):
        en = language == 'EN'
        lines = ['# ' + ('All-server source audit and future integration findings' if en else '全部服务器源码审查与未来集成发现'), '',
                 ('25 October2026. This is a complete bounded source inventory and offline macro check, not a claim that the old hardware servers run.' if en else '2026年10月25日。本文件记录有边界的完整源码清单与离线宏展开检查，不代表旧硬件服务器已可运行。'), '',
                 ('## How to use this review' if en else '## 如何使用本审查'), '',
                 ('Start with the existing simulator and its setup manual. Use the12-family table below to choose one future adapter. Confirm the exact equipment label and wiring profile, repair its declared dependencies, then progress from protocol fixtures to local IOC/client tests to operator-observed hardware tests.' if en else '先使用现有模拟器及安装手册。再从下表12个系列中选择一个未来适配器。确认设备铭牌和接线配置，修复其依赖，随后依次完成协议样例、局域 IOC/客户端和操作人员见证的实物测试。'), '',
                 ('The JSON/CSV files retain hashes, lines, original file names, safe namespace mappings, macros, record fields, Modbus maps and dependency closure. Production PV names/endpoints are redacted. Original sources and both recovery trees are read only.' if en else 'JSON/CSV 保留哈希、行号、原文件名、安全命名映射、宏、记录字段、Modbus 映像与依赖闭合；生产 PV 名称和端点已脱敏。原始资料及两个恢复来源均只读。'), '',
                 ('## What was inspected and checked' if en else '## 检查范围与证据'), '',
                 ('157 regular files,1479054bytes;12families; all156text files read by the static scanner;6Python files AST-parsed without importing.352record definitions,574substitution rows,81Modbus map declarations and36transport declarations include backups/alternate snapshots. These are source counts, not live device/PV counts.' if en else '共157个普通文件、1479054字节、12个系列；静态扫描器读取全部156个文本文件，6个Python文件仅做AST解析而未导入。352个记录定义、574个替换行、81个Modbus映像声明及36个传输声明含备份和替代快照；它们是源码计数，不是在线设备/PV数量。'), '',
                 ('Official EPICS msi checked all22substitution files and88template blocks. Original checkout:5full files expand (one empty),17blocked;28blocks expand550records. With hash-bound IGISOL recovery candidates:19full files expand,3blocked;85blocks expand2785records. Remaining3blocks require external asynRecord.db. msi is macro expansion only; no IOC was started, no database was loaded and no device was contacted.' if en else '使用官方EPICS msi检查全部22个替换文件和88个模板块。原始检出：5个完整文件可展开（其中1个为空），17个受阻；28个块展开550个记录。加入哈希绑定的IGISOL恢复候选后：19个完整文件可展开、3个受阻；85个块展开2785个记录。剩余3块需要外部asynRecord.db。msi只验证宏展开；没有启动IOC、加载数据库或连接设备。'), '',
                 ('19recovered global templates match the selected sibling copy byte for byte; this does not establish full-tree identity. SeeSERVER_REUSE_PROVENANCE.json for the original157-file comparison and5HPRF candidate files.' if en else '恢复的19个全局模板与选定兄弟副本逐字节一致，不代表整树相同。原157文件比较和5个HPRF候选文件见SERVER_REUSE_PROVENANCE.json。'), '',
                 '| ' + ('Family | Files | Record definitions | Substitution rows | Modbus declarations | Interface / future owner |' if en else '系列 | 文件 | 记录定义 | 替换行 | Modbus声明 | 接口/未来所有者 |'),
                 '|---|---:|---:|---:|---:|---|']
        for row in inventory['families']:
            lines.append(f'| `{row["id"]}` | {row["file_count"]} | {row["record_definitions"]} | {row["substitution_rows"]} | {row["modbus_maps"]} | {row["interface"]}; `{row["integration_owner"]}` |')
        lines += ['', ('## Per-family route and exact identity limits' if en else '## 逐系列路线与型号边界'), '']
        for row in inventory['families']:
            lines += ['### ' + row['id'], '', row['title_en' if en else 'title_zh'] + '.', '',
                      ('Dependencies: ' if en else '依赖：') + ', '.join(row['dependencies']) + '.', '',
                      ('Future isolated prefix: ' if en else '未来隔离前缀：') + '`' + row['future_pv_prefix'] + '`.', '',
                      ('Exact WAGO controller/terminal order or instrument model is not established by the folder name. Need inventory label, matching manufacturer manual, connector/pin schedule, supply/logic ranges and measured readback. Source maps/limits are not approved future wiring.' if en else '文件夹名称不能确定WAGO控制器/端子顺序或仪器准确型号。需要铭牌清单、匹配的厂家手册、连接器/引脚表、电源/逻辑电平及实测反馈；旧映像/限值不是未来批准接线。'), '']
        lines += [('## Required source repairs and regression scenarios' if en else '## 必要源码修复与回归场景'), '']
        for row in repairs:
            lines += ['### ' + row['id'] + ' ' + row['title_en' if en else 'title_zh'], '', '`' + row['source'] + '`', '', row['detail_en' if en else 'detail_zh'], '']
        lines += [('## Read-only protocol facts from the supplied VACOM manual' if en else '## 所附VACOM手册的只读协议事实'), '',
                  ('The supplied32-page July2012manual identifies ATMI100 / ATMIGRAF100 with ATMION gauge. Printedp9 (PDFp11): RS23219200baud8N1. Printedp12 (PDFp14):9-pin female, shielded straight-through serial extension; the connector drawing must be checked against the exact purchased unit. Printedpp21-25 (PDFpp23-27):24-byte frame,16-byte payload, little-endian multibyte data and CRC16polynomial0xA001/init0xFFFF. Pressure-string read is command0x20/subcommand0x10. No firmware, calibration, degas or setpoint commands were sent. Raw manufacturer PDF remains in the original folder.' if en else '所附32页、2012年7月手册标识ATMI100 / ATMIGRAF100及ATMION真空计。印刷第9页（PDF第11页）：RS232、19200baud、8N1。印刷第12页（PDF第14页）：9针母座、屏蔽直通串口延长线；须以实际采购设备核对连接器图。印刷第21-25页（PDF第23-27页）：24字节帧、16字节载荷、多字节小端数据及CRC16多项式0xA001/初值0xFFFF。压力字符串读取使用命令0x20/子命令0x10。未发送固件、校准、除气或设定点命令；厂家原PDF留在原文件夹。'), '',
                  ('## Reproduce and review outputs' if en else '## 重现与审阅输出'), '', '```sh', 'cd /Volumes/PSSD/codex/epics/releases/2026-10-25.1', '../../runtime/py312/bin/python -B integration/tools/audit_servers.py', '../../runtime/py312/bin/python -B integration/tools/check_sources.py', '../../runtime/py312/bin/python -B integration/tools/review_reuse.py', '```', '',
                  ('Source comparison uses the local IGISOL recovery tree; msi uses the existing EPICS Base7.0.5binary. Supply --msi/--recover-from if local paths differ. Do not add these raw startup scripts to an auto-launch service.' if en else '源码比较使用本地IGISOL恢复树，msi使用现有EPICS Base7.0.5程序；路径不同可传入--msi/--recover-from。不要把这些原始启动脚本加入自动启动服务。'), '',
                  '| ' + ('Output | Purpose |' if en else '输出 | 用途 |'), '|---|---|',
                  '| [SERVER_SOURCE_INVENTORY.json](SERVER_SOURCE_INVENTORY.json) | ' + ('All files/families/records/instances/ports/maps/dependencies' if en else '全部文件/系列/记录/实例/端口/映像/依赖') + ' |',
                  '| [SOURCE_REPAIRS.json](SOURCE_REPAIRS.json) | ' + ('15bilingual repair and commissioning gates' if en else '15项双语修复与调试关口') + ' |',
                  '| [PYTHON_PV_SCHEMA.json](PYTHON_PV_SCHEMA.json) | ' + ('Actual2RBD declarations and5steer-focus soft PVs' if en else '实际2个RBD声明及5个偏转聚焦软PV') + ' |',
                  '| [SERVER_REUSE_PROVENANCE.json](SERVER_REUSE_PROVENANCE.json) | ' + ('Hashes, comparison and recovery candidates' if en else '哈希、比较与恢复候选') + ' |',
                  '| [SERVER_OWNERSHIP_CONFLICTS.json](SERVER_OWNERSHIP_CONFLICTS.json) | ' + ('Shared endpoint hash groups' if en else '共享端点哈希组') + ' |',
                  '| [Macro baseline](evidence/SOURCE_MACRO_CHECK.json) / [recovered candidates](evidence/SOURCE_MACRO_RECOVERY_CHECK.json) | ' + ('Official offline expansion receipts' if en else '官方离线展开收据') + ' |', '',
                  ('Skipped: native device-support builds, actual protocol exchange and physical testing. Risks: unresolved models/wiring, legacy startup writes/bypass logic, unknown source licences and unsupported RF output-disable behavior remain commissioning blockers.' if en else '未执行：原生设备支持构建、实际协议交换及实物测试。风险：未确认的型号/接线、旧启动写入/旁路逻辑、未知源码许可及RF不支持的输出关闭行为仍是实物调试阻挡项。')]
        (HERE / ('SOURCE_REVIEW_' + language + '.md')).write_text('\n'.join(lines) + '\n')
    receipt = {'status': 'pass', 'evidence_class': 'static_source_review', 'generator_sha256': sha(Path(__file__).read_bytes()),
               'source_audit_sha256': sha((HERE / 'SERVER_SOURCE_INVENTORY.json').read_bytes()),
               'recovery_msi_receipt_sha256': sha((HERE / 'evidence/SOURCE_MACRO_RECOVERY_CHECK.json').read_bytes()),
               'outputs': {p.name: sha(p.read_bytes()) for p in [HERE / 'SERVER_REUSE_PROVENANCE.json', HERE / 'PYTHON_PV_SCHEMA.json', HERE / 'SOURCE_REPAIRS.json', HERE / 'SERVER_OWNERSHIP_CONFLICTS.json', HERE / 'SOURCE_REVIEW_EN.md', HERE / 'SOURCE_REVIEW_ZH.md']},
               'checks': {'RBD_declared_pvs': schema['teslameter']['declared_pv_count'], 'bipolar_devices': len(schema['steer_focus']['configured_bipolar_devices']), 'global_template_pairs': len(provenance['global_templates']), 'repair_gates': len(repairs), 'ownership_groups': len(ownership)}}
    assert receipt['checks'] == {'RBD_declared_pvs': 2, 'bipolar_devices': 2, 'global_template_pairs': 19, 'repair_gates': 15, 'ownership_groups': 8}
    assert all(sha((DEFAULT_SOURCE / row['path']).read_bytes()) == row['sha256'] for row in inventory['files'])
    for name in ('audit_servers.py', 'check_sources.py', 'review_reuse.py'):
        ast.parse((HERE / 'tools' / name).read_text())
    for path in HERE.glob('SERVER_*'):
        if path.is_file() and not path.name.startswith('._'):
            text = path.read_text()
            assert not re.search(r'\b(?:\d{1,3}\.){3}\d{1,3}\b', text), path
            assert not re.search(r'\b[\w.-]+\.igisol\b', text), path
    receipt['source_hashes_rechecked'] = 157
    receipt['authored_tools_ast_checked'] = 3
    receipt['public_server_inventory_ip_and_host_scan'] = 'pass'
    (HERE / 'evidence/SOURCE_REVIEW.json').write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps({'comparison': provenance['comparison_summary'], 'checks': receipt['checks']}, ensure_ascii=False))


if __name__ == '__main__':
    main()
