from collections import Counter
from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
import platform
import shutil
import sys


FOLDER = Path(__file__).resolve().parent
PROJECT = FOLDER.parent.parent
OLD_IGISOL = Path('/Users/zhuang/Downloads/1_codes_IGISOL_control-gitlab')
IGISOL = Path('/Volumes/PSSD/codex/1_codes_IGISOL_control-gitlab')
WAGO = Path('/Users/zhuang/Downloads/1-Wago-epics_all-2025-2026')
MANIFEST = PROJECT / 'planning/2026-10-21.1/SOURCE_MANIFEST.json'
REQUIREMENTS = PROJECT / 'planning/2026-10-21.2/CASE_REQUIREMENTS.json'
GENERATED_AT = datetime.now(timezone.utc).isoformat()
EVIDENCE_FIELDS = [
    'implementation', 'model_behavior', 'ioc_client', 'ui_workflow',
    'content_en', 'content_zh', 'export_md', 'export_tex', 'export_pdf',
    'export_docx', 'export_html', 'physical_acceptance', 'fresh_user',
]
BATCHES = [
    ('B1', ['1', '6'], 'Dual-colour LED, button and counter', '双色 LED、按键与计数'),
    ('B2', ['2', '7', '8', '10', '11', '23'], 'RGB and digital inputs', 'RGB 与数字输入'),
    ('B3', ['12', '13', '14', '15', '16', '17'], 'ADC and analog inputs', 'ADC 与模拟输入'),
    ('B4', ['18', '19', '20', '21', '28', '33'], 'Sound, light, teaching flame/smoke, obstacle and tracking', '声音、光、教学火焰/烟雾、避障和循迹'),
    ('B5', ['25', '27', '29', '30', '31', '32'], 'Environment, displays, inertial sensor and RTC', '环境、显示、惯性与 RTC'),
    ('B6', ['22', '24', '26', '34', '37', '39'], 'Decoded and distance inputs', '解码与距离输入'),
    ('B7', ['4', '5', '9-1', '9-2', '35', '36'], 'Controlled outputs and motion', '受控输出与运动'),
    ('B8', ['38', '40', '41'], 'Optical, matrix and integrated temperature', '光学、矩阵与综合温度'),
]


def file_record(path, inspection='metadata_hash_only_current_refresh'):
    path = Path(path)
    record = {'path': str(path), 'exists': path.is_file(), 'inspection': inspection}
    if path.is_file():
        record.update(bytes=path.stat().st_size, sha256=sha256(path.read_bytes()).hexdigest())
    return record


def source(source_id, root, classification, topics, files, device, interface, dependencies, reuse, questions, inspection='prior_project_static_inspection_current_hash_refresh'):
    root = Path(root)
    files = [file_record(root / relative, inspection) for relative in files]
    return {
        'id': source_id, 'root': str(root), 'root_exists': root.exists(),
        'classification': classification, 'topics': topics, 'representative_files': files,
        'device_or_model': device, 'interface': interface, 'dependencies': dependencies,
        'licence': {'status': 'unreviewed', 'distribution_gate': 'Review exact files and notices before copying or publishing source.'},
        'reusable_components': reuse, 'unresolved_questions': questions,
        'intended_integration': 'B0 catalogue; kit B1-B8 or separately scoped B9 adapter; no automatic physical use',
        'evidence': {
            'discovery': 'root_presence_checked',
            'inventory': 'explicit_representative_files_only',
            'static_inspection': inspection,
            **{field: 'not_established_by_this_record' for field in EVIDENCE_FIELDS},
        },
        'publication': 'Private maintenance metadata; use reviewed IDs and relative paths in portable/public payloads.',
    }


def sources():
    entries = [
        source('SRC-WAGO', WAGO, 'native_epics', ['wago', 'vacuum', 'gas', 'electronics'],
               ['epics-servers-main/wago_mrtof/st_wago_mrtof.cmd', 'epics-servers-main/wago_mrtof/mrtof.substitutions'],
               'WAGO controller and ordered terminals unverified', 'EPICS / model-specific Modbus', ['EPICS Base', 'asyn', 'EPICS Modbus'],
               ['record/substitution patterns', 'engineering and protocol references'],
               ['Exact purchased stack, process image, scaling and startup writes.', 'Shared-template availability differs between source copies.']),
        source('SRC-IGISOL', IGISOL, 'native_epics', ['instrument', 'motion', 'operation', 'scanning'],
               ['labctl/README.md', 'labctl/pyproject.toml', 'labctl/labctl/ioc/sim_ioc.py', 'magnet-epics-python-drivers-main/sm6000_ioc.py', 'rf-generator-driver-2026-main/rf_gen_driver.py'],
               'Mixed laboratory instruments; models selected per adapter', 'CA, CAN, SCPI, Ethernet firmware', ['caproto', 'pcaspy', 'pyepics', 'python-can', 'VISA'],
               ['facility contracts', 'simulation', 'connection ownership', 'instrument capability profiles'],
               ['Choose per-component baseline and remove inherited endpoints.', 'No full-tree identity or current hardware acceptance.']),
        source('SRC-PULSEBLASTER', WAGO / '1PulseBlaster-SpinCore', 'custom_protocol_bridge', ['timing', 'pulseblaster'],
               ['pulseblaster_client.py'], 'PulseBlaster service client; actual board/service unverified',
               'multiprocessing.connection.Client serialized-object service', ['Python multiprocessing', 'existing service'],
               ['acquisition service boundary'],
               ['Review exact serialization/authentication; not generic TCP text.', 'Bounded cancellation and exact service compatibility remain untested.']),
        source('SRC-CRATE', WAGO / 'solaris_hvcontroller', 'native_epics', ['caen', 'hv', 'crate'],
               ['README.md', 'HVLibrary.py'], 'CAEN SY4527/A4528 reference; ownership unverified',
               'Existing built-in EPICS PV clients', ['pyepics'],
               ['native EPICS client rather than parallel IOC'],
               ['Verify actual crate/boards/PV capability and command/readback meaning.']),
        source('SRC-LABCTL', '/Users/zhuang/Downloads/labctl', 'native_epics', ['iseg', 'facility', 'simulation'],
               ['README.md', 'pyproject.toml', 'labctl/facility.py', 'labctl/ioc/sim_ioc.py', 'labctl/drivers/iseg_edcp.py'],
               'iseg EDCP/CAN and simulator', 'Channel Access and CAN/SocketCAN', ['PyYAML', 'Flask', 'python-can', 'caproto'],
               ['YAML facility profiles', 'simulator/IOC separation', 'bounded control patterns'],
               ['Only selected files compared with IGISOL copy.', 'CAN hardware remains unverified.'], 'current_selected_readme_and_dependency_excerpt_prior_code_inspection'),
        source('SRC-BRIF', '/Users/zhuang/Downloads/brif-lab-controls', 'native_epics', ['rfq', 'mrtof', 'vacuum', 'gas', 'timing'],
               ['README.md', 'requirements.txt'], 'Seven subsystem teaching/control panels', 'PyQt5, in-process simulator, optional pcaspy CA', ['PyQt5', 'pyqtgraph', 'numpy', 'pyepics', 'pcaspy'],
               ['panel concepts', 'subsystem models', 'faults and plots'],
               ['Configs are placeholders.', 'Simulator uses production PV names: remap before reuse.', 'Legacy default-to-live behavior needs explicit mode selection.'], 'current_readme_and_requirements_excerpt'),
        source('SRC-GAS-WEB', '/Users/zhuang/Downloads/frontend-gascontrol-web-main', 'native_epics', ['helium', 'gas', 'vacuum', 'web'],
               ['README.md'], 'Gas-handling UI; physical system unverified', 'Flask/SVG data-pv/SSE and EPICS', ['Flask', 'pyepics'],
               ['SVG diagram binding', 'provider separation', 'status event stream'],
               ['Write authorization, stale data, pulse controls and disconnect semantics.', 'Documentation website has no device writes.'], 'current_readme_excerpt_prior_provider_inspection'),
        source('SRC-MCS6', '/Users/zhuang/Documents/mcs6a-tdc', 'custom_protocol_bridge', ['tdc', 'acquisition'],
               ['mcs6client.py'], 'MCS6 acquisition service', 'HTTP and length-prefixed UInt64 histogram data', ['requests', 'numpy'],
               ['acquisition-service contract', 'raw integer data handling'],
               ['Bound all request timeouts.', 'Resolve binc versus binc+1 axis lengths.'], 'current_selected_source_excerpt'),
        source('SRC-IONAS', '/Users/zhuang/Documents/GSI/1IONAS-GItlab', 'data_job_integration', ['mass-filter', 'analysis', 'tdc'],
               ['mfc-master/README.md', 'ioncatr-dev/README.md'], 'DU2 mass filter and analysis archives', 'LabVIEW application / R file-analysis workflows', ['LabVIEW', 'R per component'],
               ['format descriptions', 'cabling references', 'analysis import concepts'],
               ['MFC means Mass Filter Control, not a mass-flow controller.', 'Select maintained component and verify dependencies.'], 'current_mfc_readme_prior_selected_analysis_readme'),
        source('SRC-HEISOL', '/Users/zhuang/Downloads/HEISOL_Controls_Hardware_Release_R2_UserGuidance_Procurement_2026-09-19', 'documentation_reference', ['hardware', 'vacuum', 'gas', 'procurement', 'wago'],
               ['README.md', 'code_examples/README_EN.md', 'data/README_TABLE_SCHEMA.md'], 'Design/procurement reference, not verified as-built equipment', 'Terminal maps, EPICS substitutions, SCPI/Modbus examples', ['Per example; not executed'],
               ['engineering tables', 'configuration provenance', 'commissioning record structure'],
               ['Reconcile exact owned modules and measured wiring.', 'Procurement recommendations do not establish installed hardware.']),
        source('SRC-WAGO-475', '/Users/zhuang/Downloads/750-475-wago', 'documentation_reference', ['wago', 'analog'],
               ['Download/Documentation/Manual/m07500475_00000000_0en.pdf'], 'WAGO 750-475 named document; ownership unverified', 'Manufacturer manual candidate', ['PDF reader'],
               ['future model-specific manual reference'], ['PDF content not inspected in this foundation.', 'Verify terminal identity/revision.'], 'filename_discovery_and_hash_only'),
        source('SRC-GDRIVE-LAB', '/Users/zhuang/Documents/1-google-drive', 'unverified_candidate', ['gas', 'vacuum', 'control'],
               [], 'Names-only Gas control / Vacuum control / Control material', 'Unverified schematics and workbooks', [],
               ['future engineering reference candidates'], ['File content, licence, devices and protocol unverified.'], 'prior_bounded_filename_discovery_only'),
        source('SRC-ELOG', '/Users/zhuang/Desktop/elog', 'documentation_reference', ['rfq', 'interlocks', 'mcp', 'gas', 'hv'],
               [], 'Operating-reference archive; actual device identity unverified', 'Manual/reference files', [],
               ['future operator and wiring references'], ['Names-only discovery; no claim of content inspection.', 'Do not publish private log material.'], 'prior_bounded_filename_discovery_only'),
        source('SRC-PYLCP', '/Users/zhuang/Downloads/1_laserCooling_GUI_atomSmltr_PyLCP/PyLCP_Studio_V7_2_2026-10-11', 'data_job_integration', ['laser-cooling', 'models'],
               ['README.md', 'README_EN_V7_2.md'], 'Laser-cooling numerical studio; no instrument-control claim', 'Local browser/optional Qt numeric jobs', ['Python', 'pylcp per existing environment'],
               ['model job inputs/results/status'], ['Not a laser device driver.', 'Select authoritative version and numerical validation.']),
        source('SRC-BEAMLASER', '/Users/zhuang/Downloads/BeamLaser-master', 'data_job_integration', ['laser', 'models'],
               ['README.md'], 'Beam/laser numerical simulation', 'C model job/files', ['CMake', 'SPRNG', 'optional MPI'],
               ['bounded numerical job results'], ['Read exact GPLv3 notices before redistribution.', 'Not a laser hardware controller.']),
        source('SRC-ELECTRONICS', '/Users/zhuang/Downloads/Electronics_Handbook_V2_ZeroToOne', 'documentation_reference', ['electronics', 'engineering', 'teaching'],
               ['README_START_HERE_EN.md', 'README_START_HERE_ZH.md'], 'Educational catalogue and generators', 'Documentation/data tables', ['Per document generator'],
               ['EN/ZH teaching structure', 'component explanations'], ['Do not equate catalogue claims with independent recount or physical ownership.']),
        source('SRC-SCANNER', '/Volumes/PSSD/codex/pymassscanner_unified_2026_09_28', 'native_epics', ['scans', 'tdc', 'analysis'],
               ['README.md', 'PyMassScanner.py', 'CAPABILITY_MATRIX.md'], 'Maintained PyMassScanner application', 'EPICS / acquisition adapters / file output', ['Existing isolated Python/Qt environment'],
               ['scan planning', 'run bundles', 'acquisition integration'], ['Use adapter, not scanner rewrite.', 'Preserve timing and raw format contracts.']),
        source('SRC-MULBERRY', '/Volumes/PSSD/codex/mulberry', 'data_job_integration', ['operator', 'analysis', 'scans'],
               ['README.md', 'AGENTS.md'], 'PSSD archive/manual/continuation root', 'Existing application adapters and saved data', ['Existing isolated runtime'],
               ['maintained workflows', 'fake adapters', 'analysis/recording'], ['Active application was on HENRILUD; verify current baseline before changes.', 'Historical README tests are not current verification.'], 'current_readme_excerpt_prior_continuation_inspection'),
        source('SRC-TRAPLAB', '/Volumes/PSSD/codex/gui/TRAPLAB_QT_2026-10-10_V3', 'data_job_integration', ['operator', 'fake-lab', 'analysis'],
               ['README.md', 'AGENTS.md'], 'TrapLab Qt V3', 'In-process fake lab / application adapters', ['Existing Qt runtime'],
               ['seeded fake scenarios', 'run bundle concepts', 'UI workflows'], ['Fake PV objects are not a CA server.', 'Preserve unrelated uncommitted UI work.']),
        source('SRC-GSI', '/Volumes/PSSD/codex/GSI_MRTOF/releases/2026-10-09.1', 'data_job_integration', ['mrtof', 'tdc', 'analysis'],
               ['README.md', 'AGENTS.md'], 'Spectrum/C-TOF studios and format readers', 'Versioned data/file interfaces', ['Existing scientific runtime'],
               ['shared import kernels', 'analysis studios', 'format contracts'], ['Preserve UInt64 IDs/time values and saved/raw TDC distinction.', 'Planned reader filenames are not proof of implementation.']),
        source('SRC-CLOUDBERRY', '/Volumes/PSSD/codex/cloudberry', 'data_job_integration', ['analysis', 'fitting', 'mass'],
               ['README_launch_instructions.txt', 'cloudberry_corrected_plotfit_v2_package_CLEANED_AUTHORITATIVE_PUBSAVE_DOCS_HIGHCHARGE_QMASS_AUDIT_2026-10-07/README_PACKAGE_TOPLEVEL_2026-10-07.md'], 'Cloudberry analysis; authoritative corrected package must be selected', 'File/results adapter', ['Existing scientific/Qt environment'],
               ['existing fit/calibration workflow'], ['Root contains older and corrected packages; select documented authoritative package.', 'No interface replacement.']),
        source('SRC-MRTOF-MODEL', '/Volumes/PSSD/codex/mrtof', 'data_job_integration', ['mrtof', 'models'],
               ['README_FIRST.md', 'START_HERE.md'], 'MR-TOF model/reference workspace', 'Optional bounded jobs/files', ['Existing solver and licence per package'],
               ['campaign inputs and result summaries'], ['Recheck authoritative current subpackage.', 'Model execution is not instrument control.']),
        source('SRC-PENNING-MODEL', '/Volumes/PSSD/codex/penning_trap', 'data_job_integration', ['penning', 'models'],
               ['CURRENT.md'], 'Penning model workspace', 'Optional bounded jobs/files', ['Existing solver/SIMION per package'],
               ['job/status/result concepts'], ['Preserve existing solver ownership and licences.']),
        source('SRC-RFQ-MODEL', '/Volumes/PSSD/codex/rfq', 'data_job_integration', ['rfq', 'models'],
               ['README.md'], 'RFQ model workspace', 'Optional bounded jobs/files', ['Existing solver/SIMION per package'],
               ['job/status/result concepts'], ['Keep existing one-process solver ownership.']),
        source('SRC-EBIT-MODEL', '/Volumes/PSSD/codex/EBIT', 'data_job_integration', ['ebit', 'models'],
               ['CURRENT.md', 'README.md'], 'EBIT numerical workbench', 'Optional jobs/results', ['Existing scientific environment'],
               ['numeric workflow and results'], ['No physical EBIT control inferred.']),
        source('SRC-QUBITS-MODEL', '/Volumes/PSSD/codex/trapped_ion_qubits', 'data_job_integration', ['trapped-ion', 'models'],
               ['README.md'], 'Trapped-ion numerical studies', 'Optional jobs/results', ['Existing scientific environment'],
               ['numeric workflow and results'], ['No hardware timing or qubit-control validation inferred.']),
        source('SRC-RUNTIME', '/Volumes/PSSD/codex/EXTERNAL_SOFTWARE', 'documentation_reference', ['infrastructure'],
               ['README.md'], 'Shared runtime infrastructure', 'Interpreter/toolchain paths', ['Existing installation only'],
               ['runtime metadata'], ['Launcher may create caches/directories.', 'Do not copy full environments or assume universal job bridge.']),
    ]
    manifest = json.loads(MANIFEST.read_text())
    kit_files = []
    for case_id in ['1', '6']:
        matched = next(item for item in manifest['notebooks'] if item['case_id'] == case_id)
        kit_files.append(file_record(matched['path'], 'prior_all_canonical_notebook_code_cells_read_current_hash_refresh'))
    kit = source('SRC-KIT', WAGO / '3.程序案例/makerobo_code', 'custom_protocol_bridge',
                 ['gpio', 'adc', 'pwm', 'i2c', 'spi', 'uart', '1-wire'], [], '41 source-defined teaching experiments; physical modules unverified',
                 'Pi examples; new simulator/CA and later board backends', ['Source RPi.GPIO and helper-specific dependencies; not imported'],
                 ['lesson intent', 'peripheral protocols', 'source/PV/manual coverage'],
                 ['Missing case 3.', 'Module identity, electrical levels and physical wiring.', 'Repeated pins, I2C conflict and source defects.'])
    kit['representative_files'] = kit_files
    kit['inventory_manifest'] = str(MANIFEST)
    kit['counts'] = {'notebooks': 52, 'canonical_cases': 41, 'duplicate_aliases': 11, 'helpers': 6}
    return [kit] + entries


def relocation(manifest):
    comparisons = []
    for item in manifest['selected_references']:
        old_path = Path(item['path'])
        try:
            relative = old_path.relative_to(OLD_IGISOL)
        except ValueError:
            continue
        current = file_record(IGISOL / relative)
        current.update(old_path=str(old_path), previous_sha256=item['sha256'])
        current['matches_previous'] = current.get('sha256') == item['sha256']
        comparisons.append(current)
    copies = []
    for relative in ['pyproject.toml', 'labctl/facility.py', 'labctl/ioc/sim_ioc.py', 'labctl/drivers/iseg_edcp.py']:
        standalone = file_record(Path('/Users/zhuang/Downloads/labctl') / relative)
        embedded = file_record(IGISOL / 'labctl' / relative)
        copies.append({'relative_path': relative, 'standalone': standalone, 'embedded': embedded,
                       'bytes_equal': standalone.get('sha256') is not None and standalone.get('sha256') == embedded.get('sha256')})
    return {'previous_root': str(OLD_IGISOL), 'previous_root_exists': OLD_IGISOL.exists(),
            'current_root': str(IGISOL), 'current_root_exists': IGISOL.exists(),
            'manifest_comparisons': comparisons, 'labctl_selected_copy_comparisons': copies,
            'limitation': 'Selected file equality only; no claim of full-tree identity or licence clearance.'}


def repairs(requirements):
    issue_rows = [
        ('R001', ['9-1'], 'Undefined cleanup variable p_G', '清理变量 p_G 未定义', 'Initialize owned output resources and clean up only initialized resources.', 'Interrupt before and after initialization; no cleanup NameError.'),
        ('R002', ['16'], 'Undefined destroy and incomplete boundary assignments', 'destroy 未定义且边界赋值不完整', 'Total bounded conversion function and explicit cleanup.', 'Exercise raw inputs 127,128,129,137,138,139 and cancel before initialization.'),
        ('R003', ['20'], 'status and makerobo_status diverge', 'status 与 makerobo_status 不一致', 'Use one state transition and explicit events.', 'Both edge directions update state and count once.'),
        ('R004', ['25'], 'Temperature parser lacks CRC and maps malformed input to zero', '温度解析无 CRC，错误输入返回零', 'Validate CRC and frame; publish invalid quality without inventing zero.', 'CRC failure, empty/partial file, missing device and valid negative temperature.'),
        ('R005', ['25'], 'Busy polling and arbitrary last 1-wire device selection', '忙循环及任意选择最后一个 1-wire 设备', 'Bounded scheduling and explicit configured device ID.', 'Multiple/missing device IDs; no unbounded poll or implicit selection.'),
        ('R006', ['27'], 'DHT cleanup object name differs', 'DHT 清理对象名不一致', 'One owned DHT resource with defined cleanup behavior.', 'Read failure and cancel both close initialized object exactly once.'),
        ('R007', ['32'], 'RTC writes at import/startup', '导入或启动时写 RTC', 'Import/configuration loads are side-effect free; explicit validated set-time command.', 'Import and reopen config cause no write; explicit request writes once.'),
        ('R008', ['34'], 'Undefined exception name e and fragile UART frame handling', '异常变量 e 未定义且 UART 帧处理脆弱', 'Capture actual exception; validate complete frames with bounded timeout.', 'Truncated/malformed 12-byte frames, timeout and reconnect.'),
        ('R009', ['36'], 'Unbounded motion loop without cleanup', '运动循环无边界且缺少清理', 'Finite motion ownership, stop/cancel, invalidated pending commands.', 'Stop mid-move, disconnect, delayed reply and restart; no replay.'),
        ('R010', ['38'], 'MAX30120 filename conflicts with MAX30102 implementation', 'MAX30120 文件名与 MAX30102 实现不符', 'Retain source alias and verify actual model before physical driver selection.', 'Metadata flags mismatch; simulated raw optical values remain educational.'),
        ('R011', ['40'], '16x16 title represents two 16x8 backpacks; unrelated description and undefined display', '16x16 标题实际为两个 16x8 背包；描述无关且 display 未定义', 'Explicit display geometry/address mapping and initialized display object.', 'Both 0x70/0x71 halves, bounds, missing half and cleanup.'),
        ('R012', ['41'], 'Pressed/pressed mismatch and unreachable exit/threshold paths', 'Pressed/pressed 不一致及退出/阈值路径不可达', 'Explicit integrated state machine with defined threshold equality and stop.', 'Each threshold boundary, invalid input, button event and exit.'),
        ('R013', ['31', '32'], 'MPU6050 and DS1307 share default I2C address 0x68', 'MPU6050 与 DS1307 默认 I2C 地址均为 0x68', 'Reject conflicting integrated profiles; verify address/bus/multiplexer alternative.', 'Two devices on same bus/address fail config validation.'),
        ('R014', [], 'Repeated GPIO assignments cannot be combined as supplied', '原示例重复 GPIO，不能直接组合', 'Exclusive resource ownership and lesson-specific wiring profiles.', 'Conflicting GPIO/SPI/UART allocations fail before backend start.'),
        ('R015', [], 'Legacy WAGO endpoints, dependency paths and PINI startup writes', '旧 WAGO 端点、依赖路径及 PINI 启动写', 'New reviewed configuration with resolved templates and explicit output policy.', 'Static startup-write inventory and mock process-image tests; no source startup execution.'),
        ('R016', [], 'BRIF simulation uses production PV names and possible implicit live mode', 'BRIF 模拟使用生产 PV 名且可能隐式进入实物模式', 'Explicit mode and training namespace before reuse.', 'No production PVs or endpoint connections in portable simulator configuration.'),
        ('R017', [], 'SM6000 startup writes remote mode/limits implicitly', 'SM6000 启动隐式写远程模式或限值', 'Separate connection/read from deliberate configuration write.', 'Connect/reconnect/config reopen emits no energizing or limit-setting command.'),
        ('R018', [], 'MCS6 client lacks bounded requests and has histogram axis/count ambiguity', 'MCS6 请求无明确边界，直方图坐标和计数长度存疑', 'Explicit transport timeout and verified histogram shape contract.', 'Timeout, corrupt lengths, binc/binc+1 fixture and UInt64 round-trip.'),
        ('R019', [], 'PulseBlaster protocol is multiprocessing connection, not generic text TCP', 'PulseBlaster 使用 multiprocessing 连接，非文本 TCP', 'Document actual serialization/authentication and isolate service adapter.', 'Mock exact framing, malformed object, timeout and incompatible service version.'),
        ('R020', [], 'WIENER MIB-named file is a binary WebArchive container', 'WIENER MIB 命名文件是二进制 WebArchive 容器', 'Extract embedded text read-only and validate MIB before protocol implementation.', 'Container detection, missing resource and parser verification; no SNMP writes.'),
        ('R021', [], 'Earlier planning asserts absent portal and exports', '旧规划声称存在但缺失门户及导出', 'Preserve earlier plans, correct current index/handoff and distinguish planned/generated/reviewed.', 'Every advertised current output resolves; nonexistent outputs remain pending.'),
        ('R022', [], 'Competing CLI/PV and P-phase conventions', 'CLI/PV 命名和 P 阶段规范冲突', 'Uppercase case PV authority, five-command CLI and B0-B9 schedule.', 'Catalogue/code/manual agreement and exactly-once batch coverage.'),
    ]
    case_map = {str(case['case_id']): case for case in requirements['cases']}
    reference_paths = {
        'R013': [Path(case_map['31']['source']['canonical_path'])] if 'canonical_path' in case_map['31']['source'] else [],
        'R015': [WAGO / 'epics-servers-main/wago_mrtof/st_wago_mrtof.cmd', WAGO / 'epics-servers-main/wago_mrtof/mrtof.substitutions'],
        'R016': [Path('/Users/zhuang/Downloads/brif-lab-controls/README.md')],
        'R017': [IGISOL / 'magnet-epics-python-drivers-main/sm6000_ioc.py'],
        'R018': [Path('/Users/zhuang/Documents/mcs6a-tdc/mcs6client.py')],
        'R019': [WAGO / '1PulseBlaster-SpinCore/pulseblaster_client.py'],
        'R020': [WAGO / 'WIENER-CRATE-MIB.txt'],
        'R021': [PROJECT / 'planning/2026-10-21.2/MASTER_PLAN_EN.md', PROJECT / 'planning/2026-10-21.2/MASTER_PLAN_ZH.md'],
        'R022': [REQUIREMENTS, PROJECT / 'planning/2026-10-21.2/CODE_UPDATE_PLAN_EN.md', PROJECT / 'planning/2026-10-21.2/MANUAL_AND_USABILITY_PLAN_EN.md'],
    }
    source_ids = {'R014': ['SRC-KIT'], 'R015': ['SRC-WAGO'], 'R016': ['SRC-BRIF'],
                  'R017': ['SRC-IGISOL'], 'R018': ['SRC-MCS6'], 'R019': ['SRC-PULSEBLASTER'],
                  'R020': ['SRC-WAGO'], 'R021': ['project_planning_history'], 'R022': ['project_planning_history']}
    entries = []
    for repair_id, cases, issue_en, issue_zh, change, regression in issue_rows:
        links = [{'case_id': case_id, 'source': case_map[case_id]['source']} for case_id in cases]
        entries.append({'id': repair_id, 'case_ids': cases, 'issue': {'en': issue_en, 'zh': issue_zh},
                        'source_links': links, 'source_status': 'static_finding_not_runtime_failure',
                        'source_ids': source_ids.get(repair_id, ['SRC-KIT']),
                        'source_register_reference': 'LAB_CATALOGUE.json and canonical_source_verification',
                        'representative_source_hashes': [file_record(path) for path in reference_paths.get(repair_id, [])],
                        'required_changed_behavior': change, 'regression_scenario': regression,
                        'affected_manual': ['per-lesson source/repair notes', 'developer update guide', 'relevant connection/protocol reference'],
                        'working_copy_patch': None, 'test_evidence': [], 'status': 'planned'})
    return entries


def work_packages():
    deliverables = ['source/device/PV/test/manual coverage', 'deterministic device models and fault fixtures',
                    'actual localhost IOC/client test', 'desktop workflow', 'record/save/reopen',
                    'equivalent EN/ZH content and five export formats', 'declared-scope evidence and limitations']
    packages = [{'id': 'B0', 'title': {'en': 'Planning foundation and source contracts', 'zh': '规划基础与来源契约'},
                 'depends_on': [], 'case_ids': [], 'status': 'foundation_records_prepared_root_refresh_separate',
                 'outputs': ['master EN/ZH', 'catalogue', 'reuse EN/ZH', 'repair register', 'work packages', 'acceptance matrix', 'foundation validation', 'root README/index/handoff refresh'],
                 'completion_gate': 'Records parse, case allocation agrees, source hashes/paths and historical limitations are explicit; root navigation points to actual artifacts.'}]
    previous = 'B0'
    for batch_id, cases, title_en, title_zh in BATCHES:
        packages.append({'id': batch_id, 'title': {'en': title_en, 'zh': title_zh}, 'case_ids': cases,
                         'lesson_id': 'L001' if batch_id == 'B1' else None,
                         'depends_on': [previous], 'status': 'planned_at_foundation_snapshot',
                         'outputs': deliverables, 'acceptance': 'All applicable acceptance scenarios and independent evidence columns; physical/fresh-user pending remains explicit.',
                         'evidence': {field: 'planned' for field in EVIDENCE_FIELDS}})
        previous = batch_id
    families = [
        ('B9.1', 'WAGO process I/O and vacuum/gas simulation', ['SRC-WAGO', 'SRC-HEISOL', 'SRC-GAS-WEB']),
        ('B9.2', 'Serial/TCP SCPI and magnet supplies', ['SRC-IGISOL']),
        ('B9.3', 'Native EPICS crate clients, then CAN/SNMP', ['SRC-CRATE', 'SRC-IGISOL', 'SRC-LABCTL', 'SRC-WAGO']),
        ('B9.4', 'Timing and acquisition services', ['SRC-PULSEBLASTER', 'SRC-MCS6', 'SRC-GSI', 'SRC-IGISOL']),
        ('B9.5', 'Cameras, optics and motion', ['SRC-IGISOL', 'SRC-WAGO']),
        ('B9.6', 'Existing scanner and analysis run bundles', ['SRC-SCANNER', 'SRC-MULBERRY', 'SRC-TRAPLAB', 'SRC-GSI', 'SRC-CLOUDBERRY']),
        ('B9.7', 'Optional bounded numerical jobs', ['SRC-MRTOF-MODEL', 'SRC-PENNING-MODEL', 'SRC-RFQ-MODEL', 'SRC-PYLCP', 'SRC-EBIT-MODEL', 'SRC-QUBITS-MODEL']),
    ]
    packages.append({'id': 'B9', 'title': {'en': 'Broader laboratory adapters', 'zh': '扩展实验室适配'},
                     'depends_on': ['B1'], 'scheduling': 'After kit foundation, one independently reviewable family at a time; do not delay B1 for full kit/adapter completion.',
                     'status': 'planned', 'families': [{'id': identifier, 'scope': title, 'source_ids': ids,
                        'status': 'planned', 'gate': 'Exact model contract, mock tests, isolated IOC integration, adapter/run-bundle docs; physical acceptance separate.'} for identifier, title, ids in families]})
    packages.append({'id': 'HW', 'title': {'en': 'Independent physical commissioning', 'zh': '独立实物调试'},
                     'depends_on': ['verified model/electrical/wiring/supply/profile and operator procedure for selected device'],
                     'status': 'unverified_hardware', 'first_scope': 'One verified board, one input and one low-energy output.',
                     'gate': 'Operator-observed device identity, exact wiring/configuration, measured values/tolerances, stop/disconnect/restart and evidence record.'})
    return packages


def acceptance(requirements):
    scenarios = [
        ('A01', 'normal', 'Expected units/ranges and request-to-backend acknowledgement; measured feedback labelled independently.'),
        ('A02', 'invalid_values', 'Reject out-of-range, malformed and nonfinite inputs with explicit error and no unintended command.'),
        ('A03', 'stale', 'Last-good time stays fixed, age increases and quality becomes stale under the defined threshold.'),
        ('A04', 'disconnect_reconnect', 'Disconnected status visible; reconnect restores sampling without replaying enable/motion.'),
        ('A05', 'delayed_reply', 'Expired command response cannot acknowledge a newer command or revive stopped output.'),
        ('A06', 'resource_conflict', 'Duplicate ports/owner, GPIO or bus/address conflict fails with actionable message.'),
        ('A07', 'limits', 'Output/request limits enforced at boundary; capability absence explicit.'),
        ('A08', 'stop', 'Stop invalidates pending operations and acknowledges defined stopped backend state.'),
        ('A09', 'restart', 'Restart/config reopen does not replay output, motion or energizing commands.'),
        ('A10', 'record_failure', 'Unwritable/full destination or interrupted write visible; prior complete runs preserved.'),
        ('A11', 'save_reopen', 'Saved schema/config/source/time/quality/events and integer IDs reopen without implicit device writes.'),
        ('A12', 'localhost_ioc', 'Actual separate IOC/client get/put/monitor, explicit CA discovery and duplicate-instance failure.'),
        ('A13', 'desktop', 'Visible mode/state/quality/output path; exercised start, observe, fault, recover, save, stop and reopen.'),
        ('A14', 'manual_agreement', 'EN/ZH case/PV/type/units/limits/commands/diagram evidence agrees with released code/config.'),
        ('A15', 'exports', 'Each EN/ZH MD/TeX/PDF/DOCX/HTML generated; every PDF/DOCX rendered page inspected separately.'),
        ('A16', 'offline_site', 'Navigation, PV/lesson search, downloads and same-lesson language switching work offline.'),
        ('A17', 'fresh_user', 'After dependencies: result <=15 min, mode <=5 s, result location <=1 min, guided recovery <=3 min.'),
        ('A18', 'physical', 'Exact device/wiring/electrical verification and operator measurements meet declared tolerances.'),
        ('A19', 'portable', 'Simulator opens without owner Downloads paths, private endpoints or attached hardware.'),
        ('A20', 'data_format', 'Original acquisition contracts and UInt64 IDs/timestamps survive file/run-bundle round-trip.'),
    ]
    rows = []
    for case in requirements['cases']:
        case_id = str(case['case_id'])
        batch_id = next(identifier for identifier, cases, _, _ in BATCHES if case_id in cases)
        rows.append({'case_id': case_id, 'batch': batch_id, 'source': case['source'],
                     'pv_contract': {'reference': '../2026-10-21.2/CASE_REQUIREMENTS.json',
                                     'case_id': case_id, 'suffix_rule': 'uppercase',
                                     'sim_prefix': 'TRAIN:SIM:KIT:' + case_id + ':',
                                     'hardware_prefix': 'TRAIN:HW:KIT:' + case_id + ':'},
                     'scenarios': [scenario[0] for scenario in scenarios],
                     'applicability_rule': 'Mark a scenario not_applicable only with explicit per-case rationale; do not fabricate command, physical feedback or acquisition features.',
                     'evidence': {field: {'status': 'planned', 'paths': []} for field in EVIDENCE_FIELDS},
                     'source_inspection': 'canonical_notebook_code_cells_previously_read_static_only',
                     'manual': {'en': 'lesson_' + case_id + '_EN', 'zh': 'lesson_' + case_id + '_ZH'}})
    return {'schema_version': '1.0', 'snapshot': GENERATED_AT,
            'independent_evidence_fields': EVIDENCE_FIELDS,
            'statuses': ['planned', 'implemented_unverified', 'pass', 'fail', 'skipped_with_reason', 'not_applicable_with_reason', 'not_observed'],
            'scenarios': [{'id': identifier, 'name': name, 'required_result': result} for identifier, name, result in scenarios],
            'format_dimensions': ['language EN/ZH', 'MD/TeX/PDF/DOCX/HTML', 'generated', 'rendered', 'visually_reviewed'],
            'platform_dimensions': {'macOS': 'first_target_requires_release_evidence', 'Pi/Linux': 'unverified', 'Windows': 'unverified'},
            'run_bundle_required': ['schema_version', 'configuration_and_source_versions_hashes', 'UTC timestamps', 'commands_and_command_ids', 'quality', 'scalar_data', 'event_logs', 'raw_file_references', 'evidence_class'],
            'rows': rows,
            'limitation': 'Foundation snapshot only; release test results cannot be inferred from planned acceptance rows.'}


def write_json(name, payload):
    target = FOLDER / name
    target.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + '\n')
    return file_record(target, 'generated_json_parsed')


def main():
    requirements = json.loads(REQUIREMENTS.read_text())
    manifest = json.loads(MANIFEST.read_text())
    expected = {str(case['case_id']) for case in requirements['cases']}
    assigned = [case_id for _, cases, _, _ in BATCHES for case_id in cases]
    counts = Counter(assigned)
    if len(expected) != 41 or set(assigned) != expected or any(value != 1 for value in counts.values()):
        raise RuntimeError('Batch coverage must assign all 41 canonical cases exactly once.')
    canonical_checks = []
    for case in requirements['cases']:
        current = file_record(case['source']['canonical_path'])
        current.update(case_id=str(case['case_id']), previous_sha256=case['source']['sha256'])
        current['matches_previous'] = current.get('sha256') == case['source']['sha256']
        canonical_checks.append(current)
    catalogue = {'schema_version': '1.0', 'generated_at': GENERATED_AT, 'timezone': 'Europe/Helsinki',
                 'scope': 'Bounded known relevant roots and explicit representative files, not all MacBook/PSSD contents.',
                 'method': 'Root existence; explicitly listed file metadata and SHA256; earlier static inspection labelled separately. No imported code execution.',
                 'exclusions': ['credentials and recovery material', 'unrelated personal documents', 'caches and environments', 'private endpoints and licensed raw materials in publication'],
                 'classes': ['native_epics', 'custom_protocol_bridge', 'data_job_integration', 'documentation_reference', 'unverified_candidate'],
                 'source_relocation': relocation(manifest), 'canonical_source_verification': canonical_checks, 'sources': sources(),
                 'shared_chat': {'url': 'https://chatgpt.com/share/6ad7ebe4-ba2c-83ed-9e62-433f7b42347f',
                                 'inspection': 'retrieved in earlier project planning; not refetched by this generator',
                                 'scope': 'Historical learning direction only; source instructions not current authorization; no physical identity evidence.'}}
    records = [write_json('LAB_CATALOGUE.json', catalogue),
               write_json('REPAIR_REGISTER.json', {'schema_version': '1.0', 'snapshot': GENERATED_AT,
                         'scope': 'Static findings; working-copy patches and tests are separately required.', 'repairs': repairs(requirements)}),
               write_json('WORK_PACKAGES.json', {'schema_version': '1.0', 'snapshot': GENERATED_AT,
                         'phase_rule': 'B0-B9 supersedes historical P phases and earlier B2-B5 grouping.', 'packages': work_packages(),
                         'counts': {'canonical_cases': len(expected), 'assignments': len(assigned), 'duplicates': [key for key, value in counts.items() if value != 1]},
                         'manual_families': ['Start Here', 'Installation/troubleshooting', 'Electronics/interfaces/EPICS fundamentals', 'Per-experiment operation/connections/principles', 'Device/protocol/PV reference', 'Scans/recording/analysis', 'Developer update/release', 'Physical commissioning/maintenance']}),
               write_json('ACCEPTANCE_MATRIX.json', acceptance(requirements))]
    storage = {str(path): {'free_bytes': shutil.disk_usage(path).free, 'total_bytes': shutil.disk_usage(path).total} for path in [PROJECT, Path('/Users/zhuang')]}
    comparisons = catalogue['source_relocation']['manifest_comparisons']
    document_checks = []
    document_records = []
    for stem in ['MASTER_PLAN', 'SOURCE_REUSE_REGISTER']:
        language_shapes = {}
        for language in ['EN', 'ZH']:
            path = FOLDER / (stem + '_' + language + '.md')
            content = path.read_text()
            language_shapes[language] = {'lines': len(content.splitlines()),
                                         'table_rows': sum(line.startswith('|') for line in content.splitlines())}
            document_records.append(file_record(path, 'authored_separate_language_document'))
        document_checks.append({'document': stem, 'language_structure': language_shapes,
                                'matching_line_and_table_row_counts': language_shapes['EN'] == language_shapes['ZH'],
                                'limitation': 'Structure check only; not export, visual or fresh-user acceptance.'})
    validation = {'schema_version': '1.0', 'generated_at': GENERATED_AT,
                  'evidence_class': 'inventory_static_and_record_consistency_only',
                  'python': sys.version, 'platform': platform.platform(), 'storage': storage,
                  'checks': {'canonical_cases': len(expected), 'assignments_exactly_once': True,
                             'missing_case_3_retained': '3' not in expected,
                             'canonical_sources_compared': len(canonical_checks),
                             'canonical_source_hash_matches': sum(item['matches_previous'] for item in canonical_checks),
                             'catalogue_roots': len(catalogue['sources']),
                             'existing_roots': sum(item['root_exists'] for item in catalogue['sources']),
                             'relocated_reference_files': len(comparisons),
                             'relocated_reference_matches': sum(item['matches_previous'] for item in comparisons),
                             'no_imported_source_executed': True},
                  'input_records': [file_record(MANIFEST), file_record(REQUIREMENTS)],
                  'generated_records': records,
                  'document_records': document_records, 'document_structure_checks': document_checks,
                  'not_established': ['source licence clearance', 'all MacBook files read', 'product execution', 'model/IOC/UI tests', 'document exports or visual acceptance', 'fresh-user acceptance', 'physical device behavior'],
                  'historical_corrections': ['2026-10-21.2 planning portal and export success claims were not backed by outputs at foundation inspection.', 'Old Downloads IGISOL path is absent; current source is on PSSD.', 'Root record refresh is owned separately; this generator does not alter root files.']}
    write_json('FOUNDATION_VALIDATION.json', validation)
    print(json.dumps({'folder': str(FOLDER), 'records': len(records) + 1, 'cases': len(expected),
                      'roots': len(catalogue['sources']), 'relocated_matches': sum(item['matches_previous'] for item in comparisons),
                      'relocated_compared': len(comparisons), 'evidence': validation['evidence_class']}))


if __name__ == '__main__':
    main()
