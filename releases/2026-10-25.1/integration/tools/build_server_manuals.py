#!/usr/bin/env python3
"""Generate source-bound EN/ZH future-lab guides; never import or run legacy IOCs."""
from __future__ import annotations

import hashlib
import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
INTEGRATION = ROOT / 'integration'
SOURCE = ROOT / 'manuals/source'
SCRIPT = 'integration/tools/build_server_manuals.py'
LANGUAGES = ('en', 'zh')
EDITION = '2026-10-25.1'

# Keep device-specific work and acceptance separate from shared packaging.
PROFILES = {
 'mrtof_pressure': {
  'role_en':'Read pressure from the VACOM ATMIGRAF 100 through a serial server; no pressure-control output is implemented.',
  'role_zh':'经串口服务器读取 VACOM ATMIGRAF 100 压力；未实现压力控制输出。',
  'equipment_en':'Exact ATMIGRAF 100 controller revision, compatible gauge/head, original serial cable/pinout, isolated Ethernet-RS232 server and approved supply. The inherited serial-server name does not identify its model.',
  'equipment_zh':'准确 ATMIGRAF 100 控制器版本、兼容规管/探头、原装串口电缆/引脚、隔离以太网-RS232服务器及批准电源。旧串口服务器名称不能证明其型号。',
  'diagram':'CA client -> read-only IOC -> StreamDevice -> local serial emulator\n                                          -> approved Ethernet/RS232 bridge -> ATMIGRAF 100',
  'specific_en':[
   'The source protocol sends a 24 byte binary request and matches a fixed reply header followed by `%f`. Check complete framing, payload length, checksum/status and units against the exact controller manual before accepting a number.',
   'The `.db` selects a 2 second scan and mbar. The `.proto` sets ReplyTimeout=300 ms and ReadTimeout=100 ms. These are observed settings, not measured latency limits.',
   'Keep binary data binary. Do not append text terminators, convert control bytes to printable escape strings or apply a generic Pfeiffer PR1 protocol.',
   'Local fixture cases: valid pressure, truncated header, wrong command/channel, invalid status, partial frame, delayed old response and disconnect. Every malformed/status-error frame must invalidate freshness rather than retaining GOOD.'
  ],
  'specific_zh':[
   '源协议发送24字节二进制请求，匹配固定回复头及 `%f`。接受数值前按准确控制器手册核实完整报文、长度、校验/状态与单位。',
   '`.db` 设2秒扫描及mbar，`.proto` 设回复300ms、读取100ms超时。这些是源码设置，并非测得延迟限制。',
   '二进制数据须保持二进制；不要附加文本终止符、把控制字节变成可打印转义串，或套用普通 Pfeiffer PR1协议。',
   '本地夹具测试：正常压力、截断报头、错误命令/通道、无效状态、分段报文、旧回复延迟及断连。格式/状态错误须使新鲜度无效，不能保留GOOD。'
  ],
  'wire_en':[['Ethernet','IOC to isolated serial-server/emulator port','Record actual port; source port 4001 is not a universal instrument port'],['RS232','Approved controller TX/RX/reference via exact cable','Confirm DTE/DCE, connector pinout, baud/parity/flow control'],['Pressure head','Compatible head to controller','Record gauge model, pressure range, gas dependence and calibration'],['Power','Controller and bridge supplies','Verify ratings and isolation separately']],
  'wire_zh':[['以太网','IOC至隔离串口服务器/仿真端口','记录实际端口；源码4001并非仪器通用端口'],['RS232','经准确电缆连接控制器TX/RX/参考端','核实DTE/DCE、连接器引脚、波特率/校验/流控'],['规管','兼容探头至控制器','记录规管型号、量程、气体依赖及校准'],['供电','控制器和桥接器电源','分别核对额定值与隔离']]
 },
 'spigrf': {
  'role_en':'Expose SPIG RF generator state, frequency, amplitude and modulation through an external hprf driver over VXI-11.',
  'role_zh':'通过外部 hprf 驱动及 VXI-11 发布 SPIG RF 发生器状态、频率、幅值及调制。',
  'equipment_en':'Identify generator model/firmware, supported VXI-11 or gateway, output impedance, safe dummy termination and measurement probe. A driver model code is not a verified equipment label.',
  'equipment_zh':'确认发生器型号/固件、VXI-11或网关支持、输出阻抗、安全模拟端接及测量探头。驱动型号代码不能替代实物铭牌。',
  'diagram':'CA client -> hprf IOC -> asyn/VXI-11 -> local RF emulator\n                                    -> approved generator -> rated dummy load',
  'specific_en':[
   'The source is not a standalone driver: it requires external hprf_driver/hprfIOC plus an environment file. Recover a source candidate with provenance and build it before advertising live support.',
   'The substitution specifies0.5 MHz..10 MHz and amplitude 0.050..10.0 as source bounds. Verify whether amplitude is Vpp, Vrms or another quantity and whether the generator assumes 50 ohm or high-impedance load.',
   'Several shape/modulation/burst records use asyn-mask forms that require driver-specific interpretation. Validate record links against the recovered driver, not a generic SCPI template.',
   'Test output initially OFF, identity query, bounded frequency/amplitude requests, modulation/burst enums, output OFF, delayed replies and restart. Initialisation must not reset or enable RF automatically.'
  ],
  'specific_zh':[
   '源码不是独立驱动，依赖外部 hprf_driver/hprfIOC及环境文件。先按来源恢复候选源码并构建，再宣称支持实物。',
   '替换表给出0.5 MHz..10 MHz和幅值0.050..10.0的源码边界。须确认幅值单位Vpp、Vrms或其他，以及发生器按50欧或高阻负载定义。',
   '若干波形/调制/突发记录使用需由驱动解释的asyn掩码形式，应按恢复的驱动核实链接，不套用通用SCPI模板。',
   '测试初始输出OFF、身份查询、有限频率/幅值请求、调制/突发枚举、关闭、延迟回复及重启；初始化不能自动复位或使能RF。'
  ]
 },
 'traprf': {
  'role_en':'Coordinate trap RF generator channels, modulation and burst parameters through the external hprf implementation.',
  'role_zh':'通过外部 hprf 实现协调离子阱 RF 发生器通道、调制及突发参数。',
  'equipment_en':'Identify each RF generator, channel count, phase reference/trigger cables, VXI-11/GPIB gateway and rated measurement load. The backup folder is history, not an additional approved instrument.',
  'equipment_zh':'确认每台RF发生器、通道数、相位参考/触发线、VXI-11/GPIB网关及额定测量负载。备份目录是历史版本，不是额外获批仪器。',
  'diagram':'CA client -> one RF IOC/connection owner -> asyn VXI-11/GPIB\n                                        -> generator channel1/2 -> dummy loads',
  'specific_en':[
   'Choose current st.cmd and its templates deliberately; keep bak/st.cmd and old templates as historical variants. Do not start both and create duplicate channels.',
   'The two channel template and set-modulation-after-frequency-change template encode sequencing assumptions. Validate that a frequency change neither silently alters modulation nor starts a burst before acknowledgement.',
   'Legacy run-qad.sh carries an external runtime dependency; it is not a portable launcher. Build the recovered driver for the target architecture and record registrar/API compatibility.',
   'Exercise per channel identity, amplitude/frequency/phase limits, trigger/burst stop, channel addressing, long operation timeout, partial failure and restart with RF disabled. Never infer real phase coherence from two scalar CA values.'
  ],
  'specific_zh':[
   '明确选用当前st.cmd及其模板；bak/st.cmd和旧模板只保留为历史。不能同时启动造成重复通道。',
   '双通道模板及改频后设置调制模板包含顺序假设；验证改频不会隐式改变调制，也不会在确认前启动突发。',
   '旧run-qad.sh带外部运行时依赖，并非便携启动器。为目标架构构建恢复的驱动，记录注册函数/API兼容性。',
   '逐通道测试身份、幅值/频率/相位限值、触发/突发停止、通道寻址、长操作超时、局部失败和重启禁用RF。两个CA标量不能证明实际相位相干。'
  ]
 },
 'teslameter': {
  'role_en':'Separate an RBD-style picoammeter CA bridge from an unrelated unfinished VISA teslameter probe.',
  'role_zh':'将RBD式微微安计CA桥与另一个未完成VISA特斯拉计探测脚本分开。',
  'equipment_en':'Identify actual picoammeter and current range, serial interface/cable, VISA backend and guarded low-current test source. The teslameter model is unverified; do not buy a field probe from this filename.',
  'equipment_zh':'确认真实微微安计、量程、串口/电缆、VISA后端及有保护的低电流参考源。特斯拉计型号未核实，不能按文件名购买磁场探头。',
  'diagram':'CA client -> serialized picoammeter service -> fake VISA/RS232 resource\n                                           -> identified picoammeter -> current fixture\nSeparate future service -> identified teslameter/probe (not implemented)',
  'specific_en':[
   'picoammeter.py creates a VISA ResourceManager at import; construction opens a serial resource and changes filter/range/interval. teslaing.py opens a network resource at import. Inspect as text only.',
   'The current decoder assumes comma-separated data and a known unit prefix. Test blank/short/malformed rows, unknown units, plain A, signed values and over-range without publishing a plausible stale current.',
   'The bridge declares Current and Filter but maps extra Range/Interval setters. Its write return/error handling, queue growth and shutdown need repairs; a running loop is not device acceptance.',
   'Use a fake VISA object first. Validate 57600 baud/CRLF only against the exact unit; then verify read-only identity, current conversion, bounded queue, failure alarms, close/STOP and no configuration writes on reopen.'
  ],
  'specific_zh':[
   'picoammeter.py在导入时创建VISA ResourceManager，构造时打开串口并改变滤波/量程/间隔；teslaing.py在导入时打开网络资源。只作文字检查。',
   '电流解析假定逗号分隔及已知单位前缀。测试空/短/错误行、未知单位、纯A、负数和过量程，不能发布貌似合理的旧电流。',
   '桥仅声明Current和Filter，却映射额外Range/Interval设置器；需修复写返回/错误处理、队列增长及关闭。循环运行不等于设备验收。',
   '先用假VISA对象。57600波特率/CRLF须按准确设备核实，再测试只读身份、电流换算、有界队列、故障告警、关闭/STOP及重开不写配置。'
  ]
 },
 'wago_collinear': {
  'role_en':'Reuse collinear analog-control and pressure definitions, while isolating the bidirectional steer/focus CA bridge.',
  'role_zh':'复用共线束线模拟控制和压力定义，同时隔离双向偏转/聚焦CA桥。',
  'equipment_en':'Exact WAGO head and ordered voltageAI/AO terminals; compatible power-supply programming/monitor interfaces; independent voltmeter. The steer/focus logical transform needs verified electrode polarity and range.',
  'equipment_zh':'准确WAGO头站与电压AI/AO端子顺序；兼容电源编程/监测接口；独立电压表。偏转/聚焦逻辑变换需核实电极极性及范围。',
  'specific_en':[
   'Source startup reads 14 AI words, while another family reads 18 on the inherited logical node. Resolve ownership and the actual process image; do not simply take the larger length.',
   'Keep pressure conversion in a separate read-only path until gauge transfer function, raw voltage and valid status have been checked. Duplicate HSV field findings in calc.db need deliberate repair.',
   'The steer/focus bridge writes underlying CA channels; importing or launching it can change another IOC. New code must use replacement PVs, finite transactions and one owner for each physical output.',
   'Test forward/inverse transform with symmetric and asymmetric electrode fixtures, saturation, invalid/stale input, one-channel write failure and STOP. Display both requested logical values and each acknowledged physical channel.'
  ],
  'specific_zh':[
   '启动源读取14个AI字，另一设备族却对同一旧逻辑节点读取18个。需核实所有权与真实过程映像，不能直接选较大长度。',
   '压力换算先独立只读；检查规管传递函数、原始电压及有效状态后再使用。calc.db重复HSV字段应明确修复。',
   '偏转/聚焦桥会写下游CA通道，导入或启动可能改变其他IOC。新代码须用替换PV、有限事务和每个实物输出唯一所有者。',
   '用对称/非对称电极夹具测试正逆变换、饱和、无效/过期输入、单通道写失败及STOP；显示逻辑请求和每个物理通道确认值。'
  ]
 },
 'wago_collinear_hammer': {
  'role_en':'Study the grounding-hammer, door and HV request/permit logic using simulated switches only.',
  'role_zh':'仅用模拟开关学习接地锤、门和高压请求/许可逻辑。',
  'equipment_en':'Do not select grounding-hammer or HV equipment from this software. Identify a separately engineered safety chain, real limit switches, contactor feedback and rated actuators before physical work.',
  'equipment_zh':'不能按此软件选购接地锤或高压设备。实物前须确定独立安全链、真实限位开关、接触器反馈和额定执行器。',
  'specific_en':[
   'The source computes HV permit from door/hammer/emergency-state inputs, and separate hammer/door permits. A boolean truth table does not prove the physical safe state or sensor polarity.',
   'Some outputs are pulsed with HIGH. HIGH causes timed return to zero; it is not switch debounce. Confirm whether the actuator expects a pulse, latched command or maintained supply.',
   'Initial test must represent contradictory hammer-up/down switches, broken wire, emergency input, stale switch and disconnected node. Every unknown state inhibits a new request.',
   'Keep all mechanical/HV outputs disconnected in the first fixture. STOP must cancel requests; restarting, restoring a snapshot or reconnecting never actuates the hammer or enables HV.'
  ],
  'specific_zh':[
   '源码用门、接地锤和急停状态计算高压许可，并计算独立锤/门许可。布尔真值表不能证明实际安全状态及传感器极性。',
   '部分输出用HIGH脉冲；HIGH是定时回零，不是开关消抖。核实执行器需要脉冲、锁存命令还是持续供电。',
   '首次夹具覆盖矛盾的锤上/下限位、断线、急停、过期限位及节点断连；未知状态一律禁止新请求。',
   '首次测试断开所有机械/高压输出。STOP取消请求；重启、快照恢复或重连不得动作接地锤或使能高压。'
  ]
 },
 'wago_cooler': {
  'role_en':'Map RFQ cooler/platform analog supplies, gasline pressure and current-monitor conversions without importing facility setpoints.',
  'role_zh':'映射RFQ冷却器/平台模拟电源、气路压力和电流监测换算，不导入原设施设定值。',
  'equipment_en':'Identify every WAGO node and ordered AI/AO/DI/DO terminals, each Spellman/other supply analog interface, pressure transmitter, current-to-voltage converter and isolated platform grounding scheme.',
  'equipment_zh':'确认每个WAGO节点和AI/AO/DI/DO顺序、每台Spellman/其他电源模拟接口、压力变送器、电流电压转换器及隔离平台接地。',
  'specific_en':[
   'The current startup references several shared WAGO nodes, not just one cooler. Split transport ownership so another family cannot write the same output concurrently.',
   'cooler.substitutions and cooler_25_06_25.substitutions are variants, not additive device lists. The short bo rows omit an unused SCAN macro; the inspected template does not reference it. They are accepted omissions, not confirmed defects.',
   'Current, voltage and pressure conversions need separate transfer/calibration records. An AO-image readback near offset 512 is an output register echo, not an independent supply monitor.',
   'Do not execute the post-iocInit adel/value file. Test disabled startup, low dummy setpoint, saturation/compliance indication, gas-pressure quality loss, stop and no restore/reconnect replay.'
  ],
  'specific_zh':[
   '当前启动引用多个共享WAGO节点，不仅一个冷却器；应拆分传输所有权，避免其他设备族同时写同一输出。',
   'cooler.substitutions和cooler_25_06_25.substitutions是版本差异，不是叠加设备表。较短bo行省略未使用的SCAN宏，已检查模板不引用它，属可接受省略而非确认缺陷。',
   '电流、电压和压力各需独立传递/校准记录。512附近AO映像读回是寄存器回显，不是独立电源监测。',
   '不要执行iocInit后的adel/数值文件。测试禁用启动、低能模拟设定、饱和/合规状态、气压质量丢失、停止及恢复/重连不重放。'
  ]
 },
 'wago_frontend': {
  'role_en':'Consolidate frontend, switchyard, vacuum, valves and supply definitions into explicit process-I/O ownership groups.',
  'role_zh':'把前端、转换场、真空、阀门及电源定义整理为明确的过程I/O所有权组。',
  'equipment_en':'Inventory each physical WAGO stack, gauge/controller, valve/actuator fail-state, analog supply and independent limit/monitor inputs. Source groups are logical beamline roles, not a complete purchase BOM.',
  'equipment_zh':'清点每个WAGO节点、规管/控制器、阀门/执行器故障状态、模拟电源及独立限位/监测输入。源分组是逻辑束线角色，不是完整采购BOM。',
  'specific_en':[
   'This family contains many transport declarations and 219 source substitution rows including shared nodes. Decide one authoritative process map and one physical connection owner before merging with cooler/trap families.',
   'The short bo rows in vacuum.substitutions omit an unused SCAN macro and are accepted. calc.db and ilck.db contain duplicate alarm fields that still require review. Inspect effective expanded fields and invalid-link behavior.',
   'Analog pressure conversion, vacuum-dump valve interlock, radiation/safety status and actuator outputs have different evidence requirements. Keep safety functions in their separately reviewed hardware chain.',
   'Test a read-only voltage fixture first, then one dummy valve request with two independent end-switch fixtures. Cover intermediate/contradictory positions, stale pressure, stop, restart and no saved-value replay.'
  ],
  'specific_zh':[
   '本族含多个传输及219行源码替换项，包含共享节点。与冷却器/离子阱族合并前先确定权威过程映像和唯一实物连接所有者。',
   'vacuum.substitutions较短bo行省略未使用SCAN宏，属可接受省略；calc.db与ilck.db仍有需审查的重复告警字段。检查有效展开字段及无效链接行为。',
   '模拟压力换算、真空泄放阀许可、辐射/安全状态和执行器输出需要不同证据；安全功能保留在独立审查硬件链中。',
   '先测只读电压夹具，再测一个带两路独立限位夹具的模拟阀请求。覆盖中间/矛盾位置、过期压力、停止、重启和保存值不重放。'
  ]
 },
 'wago_igisol_gas_recycling': {
  'role_en':'Represent gas-recycling requests conditional on exhaust/blower state, first with digital fixtures.',
  'role_zh':'先用数字夹具表示依据排风/鼓风状态允许的气体回收请求。',
  'equipment_en':'Identify real blower/exhaust feedback, recycling actuator type, fail-state and separately designed gas/process protection. A software test-interlock record cannot certify the process.',
  'equipment_zh':'确认真实鼓风/排风反馈、回收执行器类型、故障状态和独立气体/过程保护设计。软件test-interlock记录不能认证过程。',
  'specific_en':[
   'The family has only one direct database record plus three substitution rows. A software test permit starts true in the source; it must not become a default-true physical permit.',
   'Treat an output request and blower/exhaust measured feedback as separate channels. Confirm polarity and whether a loss of power closes or opens the recycling path.',
   'Test truth table with normal exhaust, stopped blower, contradictory feedback, broken wire, stale/disconnected input and a delayed DO acknowledgement.',
   'Use a low-voltage indicator instead of a gas valve initially. STOP, disconnect and restart must not resume gas recycling; operator reset and explicit request are required.'
  ],
  'specific_zh':[
   '本族仅一条直接数据库记录及三行替换项。源码的软件测试许可初值为真，不能变成实物默认许可为真。',
   '输出请求与鼓风/排风测量反馈分开，确认极性以及断电时回收路径关闭还是打开。',
   '真值表测试正常排风、鼓风停止、矛盾反馈、断线、过期/断连输入及DO确认延迟。',
   '最初用低压指示器代替气阀。STOP、断连及重启不得恢复气体回收，须操作复位及显式新请求。'
  ]
 },
 'wago_mrtof': {
  'role_en':'Reuse MR-TOF WAGO I/O, Spellman analog scaling, temperature and relay-selection definitions as a future adapter specification.',
  'role_zh':'把MR-TOF WAGO I/O、Spellman模拟比例、温度和继电器选择定义复用为未来适配器规范。',
  'equipment_en':'Identify the WAGO head/terminals, actual Spellman model/polarity and analog ranges, temperature sensor/interface, relays/loads and independent voltage/current feedback.',
  'equipment_zh':'确认WAGO头站/端子、Spellman真实型号/极性/模拟范围、温度传感器/接口、继电器/负载及独立电压/电流反馈。',
  'specific_en':[
   'The folder includes a large local db template library, but some substitutions still refer to external global templates. A similarly named local file is a recovery candidate, not proof of original equivalence.',
   'st_original.cmd is historical; choose st_wago_mrtof.cmd deliberately. Preserve calibration text as source evidence and transcribe only verified model/serial-specific coefficients into a new profile.',
   'aoOffline, init-value and init-on/off templates express offline/initialisation behavior, not proof that loading them is harmless. Review every PINI, forward link and initial output before any actual IOC load.',
   'Fixture tests must separate command voltage, AO-image echo, supply monitor and independent DMM. Add signedness/polarity, relay selection conflicts, temperature invalid/open-wire, STOP and restart-no-replay cases.'
  ],
  'specific_zh':[
   '目录有较大的本地db模板库，但部分替换项仍指向外部全局模板。同名本地文件只可作为恢复候选，不能证明原版本等同。',
   'st_original.cmd是历史，须明确选用st_wago_mrtof.cmd。校准文本保留作源证据，仅把经型号/序列号核实的系数转录进新配置。',
   'aoOffline及初值/初始开关模板说明离线/初始化行为，不能证明加载无影响。任何真实IOC加载前检查所有PINI、前向链接及初始输出。',
   '夹具区分请求电压、AO映像回显、电源监测和独立DMM，并测试符号/极性、继电器选择冲突、温度无效/断线、STOP及重启不重放。'
  ]
 },
 'wago_trap': {
  'role_en':'Map trap/platform/extraction analog control and bend/pressure calculations with explicit shared-node ownership.',
  'role_zh':'在明确共享节点所有权下映射离子阱/平台/引出模拟控制及弯转/压力计算。',
  'equipment_en':'Inventory platform/extraction WAGO stacks, supply programming/monitor channels, pressure gauges and grounding/isolation. Electrode/magnet transfer functions are device-specific.',
  'equipment_zh':'清点平台/引出WAGO节点、电源编程/监测通道、规管及接地/隔离。电极/磁铁传递函数依赖具体设备。',
  'specific_en':[
   'st.cmd and st_bk.cmd are alternative historical maps; do not combine their channel counts. The full observed map table retains each source locator so variants remain distinguishable.',
   'Symmetric/asymmetric analog templates and trapbend calculations must be validated with known polarity/scale fixtures. Mathematical reversal is not measured field or electrode voltage.',
   'Pressure calibration and current smoothing retain older coefficients and averaging behavior; verify signal units and source timestamp after filtering. Stop processing stale inputs as if they were new measurements.',
   'Test one analog input first, then one low dummy output, derived bend values, output clamp, shared transport conflict, STOP, reconnect and restart. Platform supplies remain physically disconnected until isolation is approved.'
  ],
  'specific_zh':[
   'st.cmd与st_bk.cmd是不同历史映射，不得合并通道数。观察映射表保留每个源位置，区分版本。',
   '对称/非对称模拟模板和trapbend计算须用已知极性/比例夹具验证。数学反演不是磁场或电极电压实测。',
   '压力校准和电流平滑保留旧系数及平均行为，核实单位及滤波后来源时间戳，不能把过期输入当新测量。',
   '先测一个模拟输入，再测一个低能模拟输出、弯转派生值、输出钳位、共享传输冲突、STOP、重连和重启。隔离获批前平台电源保持实物断开。'
  ]
 },
 'wago_vertical': {
  'role_en':'Recover offline/vertical supply and vacuum definitions while keeping the missing startup/process map explicit.',
  'role_zh':'恢复离线/垂直束线电源和真空定义，同时明确缺少启动/过程映像。',
  'equipment_en':'No source startup establishes a head station or channel map. Identify the future coupler/controller, ordered terminals, supply models, gauges and actuators before selecting physical equipment.',
  'equipment_zh':'没有启动源确认头站或通道映像。选定实物前确认未来耦合器/控制器、端子顺序、电源、规管及执行器。',
  'specific_en':[
   'upstairs_offline.substitutions and vertical_safety.db exist, but there is no startup or drvModbusAsynConfigure declaration. This family cannot be called a ready physical IOC.',
   'Template/record macro expansion can be tested after candidate recovery; transport, unit ID, function, start address, lengths and power-up behavior remain unverified.',
   'Do not copy a map from frontend/trap simply because port names look familiar. Generate a fresh disabled profile only from the exact ordered future node.',
   'Before any physical write, supply a new reviewed startup, local fake Modbus fixture, namespace ownership, quality/timeout tests and proof of disabled startup/STOP/no replay. Until then the correct outcome is BLOCKED for live commissioning.'
  ],
  'specific_zh':[
   '存在upstairs_offline.substitutions与vertical_safety.db，但没有启动文件或drvModbusAsynConfigure声明，不能称为就绪实物IOC。',
   '恢复候选后可测试模板/记录宏展开，但传输、单元号、功能码、起始地址、长度及上电行为仍未核实。',
   '不要因端口名相似就复制前端/离子阱映射。仅按未来准确节点顺序生成新的禁用配置。',
   '实物写入前须提供经审查的新启动文件、本地假Modbus夹具、命名空间所有权、质量/超时测试及禁用启动/STOP/不重放证据；此前实物调试正确状态为BLOCKED。'
  ]
 }
}


def digest(path):
 return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def load(relative, default=None):
 path=ROOT/relative
 return json.loads(path.read_text()) if path.exists() else default

def table(headers, rows):
 def cell(value):
  return str(value).replace('|',' / ').replace('\n',' ').replace('<', '\\<').replace('>', '\\>')
 return '| '+' | '.join(headers)+' |\n|'+'|'.join('---' for _ in headers)+'|\n'+'\n'.join('| '+' | '.join(cell(c) for c in row)+' |' for row in rows)

def link_record(identity, language, label):
 return f'[{label}]({identity}_{language.upper()}.md)'

def edition(title, text, language, identity):
 note=('This edition is a source-audited future-integration guide. Actual isolated tests, exported-page review and physical commissioning are independent evidence classes.' if language=='en' else '本版为源审查后的未来集成指南。实际隔离测试、导出页面审查和实物调试属于不同证据类别。')
 return f'# {title}\n\nManual edition {EDITION}. {note}\n\n'+text.strip()+f'\n\n## '+('Source and update record' if language=='en' else '来源与更新记录')+f'\n\nManual ID: `{identity}`. '+('Full inputs and SHA-256 are recorded in the integration manual catalogue. Rebuild after any source, dependency or evidence change.' if language=='en' else '完整输入和SHA-256见集成手册目录；源码、依赖或证据变化后重新生成。')+'\n\n[Integration catalogue](../../integration/MANUAL_CATALOGUE.json) · [Source audit](../../integration/SERVER_SOURCE_INVENTORY.json)\n'

def family_guide(inventory,family,language):
 en=language=='en'; p=PROFILES[family['id']]; key='en' if en else 'zh'; identity=family['id']
 def L(a,b):return a if en else b
 parts=[]
 def add(title,body):parts.append('## '+title+'\n\n'+body)
 add(L('What this integration does','此集成用于什么'),p['role_'+key]+'\n\n'+L('The target namespace is ', '目标命名空间为 ')+f"`{family['future_pv_prefix']}`. "+L('This replacement namespace identifies future fixtures; it does not mean an IOC for this family is already implemented.','替换命名空间用于未来夹具，不表示该族IOC已实现。'))
 add(L('Get one useful result first','先获得一个有用结果'),L('Open the release simulator with `Start_Lab_Studio.command`, run the relevant supply/vacuum/thermal project and open the saved report. Then run the static/macro checks below. This provides a repeatable learning result while the physical adapter remains gated.','使用本版本 `Start_Lab_Studio.command` 打开模拟器，运行相关电源/真空/温度项目并打开保存报告，再运行下方静态/宏检查。在实物适配器受关卡限制时，先得到可重复学习结果。')+'\n\n'+link_record('future-installation',language,L('Zero-to-one EPICS installation','从零开始EPICS安装'))+' · '+link_record('purchasing',language,L('Equipment and supplier guide','设备及供应商指南')))
 facts=[[L('Files','文件'),family['file_count']],[L('Direct record definitions','直接记录定义'),family['record_definitions']],[L('Substitution rows including historical variants','含历史版本的替换行'),family['substitution_rows']],[L('Interface','接口'),family['interface']],[L('Required dependencies','所需依赖'),'; '.join(family['dependencies'])],[L('Current hardware evidence','当前实物证据'),L('NOT PERFORMED','未进行')]]
 add(L('Source entry files and dependencies','入口文件和依赖'),table([L('Item','项目'),L('Observed source value','源码观察值')],facts)+'\n\n'+L('Inspect these entry files as text; do not execute them:','只作文字检查，勿执行下列入口：')+'\n\n'+'\n'.join('- `'+x+'`' for x in family['startup_files']) if family['startup_files'] else table([L('Item','项目'),L('Observed source value','源码观察值')],facts)+'\n\n'+L('No IOC startup file exists in this family. Python bridge entry files or substitute definitions still require an explicitly configured adapter.','本族没有IOC启动文件；Python桥入口或替换定义仍需显式配置适配器。'))
 files=[f for f in inventory['files'] if f['family']==identity]
 add(L('Complete local source list','完整本地源文件列表'),L('Paths are relative to the nominated epics-servers-main source. Full hashes are in the inventory; the prefixes below are convenient cross-checks. Source licences are unestablished, so this guide does not redistribute raw legacy source.','路径相对于指定epics-servers-main源目录。完整哈希见清单，以下短前缀便于比对。源许可证尚未确认，本指南不分发原始旧源码。')+'\n\n'+table([L('File','文件'),'SHA-256 '+L('prefix','前缀')],[[f['path'],f['sha256'][:16]] for f in files]))
 add(L('Device-specific interpretation and repairs','设备特定解释与修复'),'\n\n'.join(f'{i+1}. {x}' for i,x in enumerate(p['specific_'+key])))
 all_notices=[f for f in inventory['findings'] if f['source'].startswith(identity+'/')]
 short_rows=[f for f in all_notices if f['kind']=='substitution_column_mismatch']
 issues=[f for f in all_notices if f['kind']!='substitution_column_mismatch']
 missing=family['unresolved_loads']; unique={str(x['target']) for x in missing}
 recovered=load('integration/evidence/SOURCE_MACRO_RECOVERY_CHECK.json',{})
 original=load('integration/evidence/SOURCE_MACRO_CHECK.json',{})
 pinned=load('integration/evidence/SOURCE_PINNED_ASYN_CHECK.json',{})
 profile=load(f'integration/profiles/{identity}.json',{})
 def macro_summary(receipt):
  items=[x for x in receipt.get('files',[]) if x['family']==identity]
  if not items:return L('No substitution-file expansion applies.','没有适用的替换文件展开。')
  okay=sum(x['status']=='expanded' for x in items)
  return L(f'{okay}/{len(items)} full substitution files expanded; {len(items)-okay} remain blocked. Macro expansion is not database/driver/hardware validation.',f'{okay}/{len(items)}份完整替换文件已展开，{len(items)-okay}份仍阻塞。宏展开不等于数据库/驱动/实物验证。')
 status=L('Original source: ','原始源：')+macro_summary(original)+'\n\n'+L('Read-only recovered-template candidate: ','只读恢复模板候选：')+macro_summary(recovered)
 final_files=[item for item in pinned.get('files',[]) if item['source'].startswith(identity+'/')]
 if final_files:
  count=sum(item['status']=='PASS' for item in final_files)
  status+='\n\n'+L(f'New candidate using the recovered templates plus the pinned official asynRecord: {count}/{len(final_files)} full files PASS macro expansion. The complete candidate set passes 22/22 files, producing 2788 record definitions. This does not replace the historical 19/22 receipt or establish an installed driver version.',f'采用恢复模板及锁定正式asynRecord的新候选：{count}/{len(final_files)}份完整文件宏展开PASS。完整候选集22/22份通过，产生2788条记录定义。这不替代历史19/22凭据，也不证明已安装驱动版本。')
 status+='\n\n'+L('Disconnected profile: ','断连配置：')+f"`integration/profiles/{identity}.json` — `{profile.get('static_contract_test','PENDING')}`, "+L(f"{len(profile.get('future_pv_names',[]))} future contract names; read/write operations explicitly reject I/O while disconnected. Native driver: BLOCKED; physical device: UNVERIFIED.",f"{len(profile.get('future_pv_names',[]))}个未来契约名；断连时读写操作明确拒绝I/O。原生驱动：BLOCKED；实物：未核实。")
 status+='\n\n'+L(f'Inventory found {len(missing)} unresolved load declarations ({len(unique)} unique targets) and {len(issues)} parser findings in this family. External Base/module paths are prerequisites; absent local templates and startup files need recovery or an independently authored replacement.',f'本族清单发现{len(missing)}条未解决加载声明（{len(unique)}个唯一目标）及{len(issues)}项解析发现。外部Base/模块路径属于前提，缺少本地模板或启动文件需恢复或独立编写替代。')
 if short_rows:status+='\n\n'+L(f'{len(short_rows)} short bo rows omit only the unused SCAN column in the inspected templates. These are accepted source conventions, not confirmed defects. Count/field review remains necessary when a template changes.',f'{len(short_rows)}条较短bo行仅省略已检查模板未使用的SCAN列，属于可接受源约定而非确认缺陷。模板变化后仍需重新核对列数/字段。')
 if unique:status+='\n\n'+table([L('Unresolved original target','原始未解决目标')],[[x] for x in sorted(unique)])
 if issues:status+='\n\n'+table([L('Finding','发现'),L('Source / line','源/行'),L('Detail','细节')],[[i['kind'],i['source']+':'+str(i['line']),i.get('detail','')] for i in issues])
 reuse=load('integration/SERVER_REUSE_PROVENANCE.json',{})
 status+='\n\n'+L(f"Recovery review found {len(reuse.get('global_templates',[]))} global-template candidates and {len(reuse.get('hprf_candidates',[]))} HPRF source/patch candidates. All 19 selected global templates matched the compared sibling tree; this is a bounded file comparison, not full-tree identity or an installed-version guarantee.",f"恢复审查找到{len(reuse.get('global_templates',[]))}个全局模板候选和{len(reuse.get('hprf_candidates',[]))}个HPRF源码/补丁候选。所选19个全局模板与比较的同级树一致；这是有限文件比较，不是全树身份或已安装版本保证。")
 if identity in ('spigrf','traprf'):
  status+='\n\n'+L('Recovered driver source contains model branches: ','恢复的驱动源含型号分支：')+', '.join(reuse.get('verified_rf_model_branches',[]))+'. '+L('These are code branches, not identified owned generators. The candidate has not been compiled/loaded by this source audit.','这些是代码分支，不是已确认拥有的发生器；本源审查未编译或加载此候选。')
 if identity=='teslameter':
  status+='\n\n'+L('The declared startup Current=0.001A is a placeholder, not a measured sample. Publish invalid/not-yet-sampled until a complete valid instrument reply arrives.','声明的初始Current=0.001A是占位值，不是测量样本；完整有效仪器回复前应发布无效/尚未采样。')
 if identity=='wago_collinear':
  status+='\n\n'+L('Worked source-transform fixture: with positive relay convention, p1=6 V, p2=4 V and line=0 V, POWER=p1+p2=10 V and ASYM=p1-p2-2*line=2 V. POWER here is a voltage coordinate, not watts. The inverse yields 6 V/4 V. Test the equations offline; do not connect electrodes from this example.','源码变换计算例：采用正向继电器约定，p1=6 V、p2=4 V、line=0 V，则POWER=p1+p2=10 V，ASYM=p1-p2-2*line=2 V。此POWER是电压坐标，不是瓦特，反变换得到6V/4V。离线测试公式，不能按此例连接电极。')
 status+='\n\n'+L('Recheck the linked receipts after repairs; do not replace a blocked result with a generic pass. Restored template files may differ from the historically installed revision.','修复后重新检查凭据，不得用笼统通过替代阻塞结果；恢复模板可能不同于历史安装版本。')+'\n\n[SOURCE_MACRO_CHECK](../../integration/evidence/SOURCE_MACRO_CHECK.json) · [SOURCE_MACRO_RECOVERY_CHECK](../../integration/evidence/SOURCE_MACRO_RECOVERY_CHECK.json)'
 status+=' · [PINNED_ASYN_CHECK](../../integration/evidence/SOURCE_PINNED_ASYN_CHECK.json) · [SERVER_PREFLIGHT](../../integration/evidence/SERVER_PREFLIGHT.json)'
 add(L('What is ready, missing or recovered','已就绪、缺少或恢复的内容'),status)
 add(L('Equipment identity and connection drawing','设备身份和连接图'),p['equipment_'+key]+'\n\n'+L('The drawing below is a logical interface path, not approved physical wiring. Fill exact model/revision, supply, terminals, common/shield, direction and reviewer before connection.','下图为逻辑接口路径，不是已批准实物接线；连接前填写准确型号/版本、供电、端子、公共端/屏蔽、方向和核实人。')+'\n\n```text\n'+p.get('diagram','CA client -> isolated IOC -> serialized Modbus TCP owner\n                          -> exact WAGO head -> ordered I/O + field feeds + end\n                          -> low-energy fixture / independent measured feedback')+'\n```\n\n'+connection_table(identity,p,key)+'\n\n'+L('Editable record: ','可编辑记录：')+'[CONNECTION_WORKSHEET.csv](../../integration/reference/CONNECTION_WORKSHEET.csv). '+L('No terminal numbers or voltage rails are inferred from names.','不从名称推断端子编号或电源轨。'))
 maps=[m for m in inventory['modbus_maps'] if m['family']==identity]
 if maps:
  maprows=[]
  for m in maps:
   history=m['source'] in family['historical_variants']
   maprows.append([m['source'].split('/')[-1]+':'+str(m['line']),m['port_name'],f"FC{m['function']} / {m['start_address']} / {m['length']}",f"{m['data_type']} / {m['poll_ms']}",L('historical','历史') if history else L('source','源')])
  add(L('Observed Modbus maps, not approved maps','观察到的Modbus映射，不是已批准映射'),L('FC/start/length are literal source declarations. The start value is the driver address, not a display style 40001 reference. The length counts bits for bit functions and 16 bit words for register functions. Numeric datatype 0 must be resolved against the chosen modbus release. Polled AO-image echo is not independent physical feedback.','FC/起始/长度为源码字面声明。起始是驱动地址，不是40001显示编号；位功能长度按位，寄存器功能按16位字。数字类型0须按所选modbus版本解释；轮询AO映像回显不是独立实物反馈。')+'\n\n'+table([L('Source/line','源/行'),L('Logical port','逻辑端口'),'FC / start / n',L('Type/poll ms','类型/轮询ms'),L('Variant','版本')],maprows)+'\n\n'+L('Verify exact ordered modules, optional status/control bytes, signedness, bit/word order, scaling, watchdog and power-up behavior. Table rows never authorize a physical write.','核实准确模块顺序、可选状态/控制字节、符号、位/字顺序、比例、看门狗和上电行为。表中任何行均不批准实物写入。'))
 else:
  add(L('Protocol and addressing contract','协议与地址约定'),L('No Modbus map is present for this family. Use the model-specific byte, VISA or RF contract described above. Where a required process map is absent, establish it from the actual node. Record request, expected complete reply, timeout, framing/status, unit conversion and channel ownership.','本族没有Modbus映射。应按上文型号特定字节、VISA或RF约定；缺少所需过程映像时按真实节点建立。记录请求、完整回复、超时、报文/状态、单位换算和通道所有权。'))
 add(L('Zero-to-one build and offline check','从零开始构建与离线检查'),offline_steps(identity,language))
 add(L('Physical commissioning acceptance','实物调试验收'),commissioning(identity,language))
 add(L('Troubleshooting and completion boundary','排障及完成边界'),L('Unknown IOC command: inspect the executable DBD/registrar/library versions; a template cannot create a missing driver. Missing template: use the source/dependency inventory and recovered candidate receipt. Wrong value: compare raw bytes/registers, status, scaling and independent reference before changing calibration. Repeated timeout: stop writes, inspect physical transport settings and stale state; do not repeat the last output automatically.\n\nCompletion of this guide means the family has a traceable integration specification and check path. It does not mean physical support is finished. Retain failed runs, previous working releases and the exact configuration.','未知IOC命令：检查可执行程序DBD/注册函数/库版本，模板不能生成缺少的驱动。缺少模板：查看源/依赖清单及恢复候选凭据。数值错误：先比较原始字节/寄存器、状态、比例和独立参考，再修改校准。反复超时：停止写入，检查实物传输设置及过期状态，不自动重复上一输出。\n\n本指南完成表示该族有可追溯集成规范及检查路径，不表示实物支持已完成。保留失败运行、旧正常版本和准确配置。'))
 return '\n\n'.join(parts)


def connection_table(identity,p,key):
 en=key=='en'
 if 'wire_'+key in p:rows=p['wire_'+key]
 elif identity in ('spigrf','traprf'):
  rows=([['Network/GPIB','Single owner to exact generator/gateway','Confirm VXI-11/GPIB capability and address'],['RF output','Rated dummy termination','Confirm impedance, amplitude definition and probe range'],['Trigger/reference','Only verified compatible ports','Confirm levels, polarity and timing; scalar CA does not prove timing'],['Power/interlock','Manufacturer-approved supply/interlock','No amplifier or trap connected in first test']] if en else [['网络/GPIB','唯一所有者至准确发生器/网关','确认VXI-11/GPIB能力和地址'],['RF输出','额定模拟端接','确认阻抗、幅值定义及探头量程'],['触发/参考','仅经核实兼容端口','确认电平、极性、时序；CA标量不证明时序'],['供电/互锁','厂商批准供电/互锁','首测不连接放大器或离子阱']])
 elif identity=='teslameter':
  rows=([['Serial','Exact picoammeter to isolated adapter','Confirm connector, baud and command protocol'],['Current input','Guarded reference source','Confirm input compliance/overload; noHV connection'],['VISA backend','Configured fake resource first','No import-time resource discovery/open'],['Teslameter','Separate identified probe/instrument','No equivalent model established']] if en else [['串口','准确微微安计至隔离适配器','确认连接器、波特率及命令协议'],['电流输入','有保护参考源','确认输入合规/过载，不连接高压'],['VISA后端','先用配置的假资源','禁止导入时发现/打开资源'],['特斯拉计','另行确认探头/仪器','未确定等同型号']])
 else:
  rows=([['Ethernet','IOC to exact WAGO head','One owner, isolated test port; no inherited endpoint'],['System/field power','Verified supply domains and fuses','Calculate system/field/coil currents and jumper continuity'],['AI/DI','Known voltage/current/switch fixture','Exact terminal range, common/shield, polarity and valid status'],['AO/DO','DMM/dummy load only initially','Rated load, suppression, disabled startup, stop state'],['Independentfeedback','Separate measured monitor/limits','Do not label command/register echo as physical state']] if en else [['以太网','IOC至准确WAGO头站','唯一所有者、隔离测试端口、不使用旧端点'],['系统/现场电源','已核实电源域及熔断器','计算系统/现场/线圈电流及触点连续性'],['AI/DI','已知电压/电流/开关夹具','准确端子范围、公共端/屏蔽、极性和状态'],['AO/DO','首次仅DMM/模拟负载','额定负载、抑制、禁用启动和停止状态'],['独立反馈','分开的测量监测/限位','不可把请求/寄存器回显称实物状态']])
 return table(['Interface' if en else '接口','Connection' if en else '连接','Verification' if en else '验证'],rows)


def offline_steps(identity,language):
 en=language=='en'
 text=('Run from the release folder. The command below uses the installed official EPICS `msi` macro expander; it does not start an IOC or execute a startup file. Raw expansions remain private and generated summaries are redacted.\n\n' if en else '在版本目录运行。下列命令使用已安装正式EPICS `msi` 宏展开器，不启动IOC或执行启动文件。原始展开内容保留私有，生成摘要已脱敏。\n\n')
 text+='```sh\ncd /Volumes/PSSD/codex/epics/releases/2026-10-25.1\n../../runtime/py312/bin/python -B integration/tools/check_sources.py\n../../runtime/py312/bin/python -B integration/tools/check_with_asyn_template.py\n../../runtime/py312/bin/python -B integration/tools/preflight_servers.py\n```\n\n'
 text+=('Expected: the first check preserves original/recovered expanded and blocked counts. The pinned-asyn candidate passes 22/22 macro files. Preflight passes 12 disconnected contracts; it must reject reads/writes. None of these outcomes means all devices PASS. Read this family\'s rows; another family\'s pass is not transferable. Original sources are unchanged.\n\n' if en else '预期：第一项保留原始/恢复的展开及阻塞数量；锁定asyn候选22/22份宏文件通过；预检12个断连契约通过且必须拒绝读写。这些均不代表全部设备PASS。查看本族行，不能转移其他族通过证据；原始源不变。\n\n')
 steps=([
  'Read the future-installation guide; confirm the exact Base/asyn/modbus/StreamDevice or Python dependency chain and architecture.',
  'Create a new disabled profile under this project. Substitute the training namespace, local fixture endpoint and explicit finite timeouts; omit production paths, startup values and automatic output restore.',
  'Resolve original missing templates using the recovery receipt. Review source hash, macro names, field counts and effective expanded database; repair only in the new working copy.',
  'Build a minimal IOC using only the necessary drivers; list registered commands and load a read-only database. Unknown commands/fields or unresolved macros are failures.',
  'Attach a local family-specific fake transport and exercise the normal and failure fixtures above. Record CA value, source timestamp, quality, request ID, acknowledgement ID and independently known fixture value.',
  'Only after those checks, create a model-specific physical commissioning profile. Keep physical outputs disabled until its worksheet and measured acceptance are complete.'
 ] if en else [
  '阅读未来安装指南，确认准确Base/asyn/modbus/StreamDevice或Python依赖链及架构。',
  '在本项目新建禁用配置，替换训练命名空间、本地夹具端点和明确有限超时，删除生产路径、启动数值及自动输出恢复。',
  '按恢复凭据解决原始缺模板，检查源哈希、宏名、列数及有效展开数据库，仅在新工作副本中修复。',
  '仅用所需驱动构建最小IOC，列出注册命令并加载只读数据库；未知命令/字段或未解决宏均为失败。',
  '连接本族本地假传输，执行上文正常与故障夹具，记录CA值、来源时间戳、质量、请求ID、确认ID及独立已知夹具值。',
  '上述检查后才创建型号特定实物调试配置；接线表及测量验收完成前实物输出保持禁用。'
 ])
 return text+'\n\n'.join(f'{i+1}. {x}' for i,x in enumerate(steps))


def commissioning(identity,language):
 en=language=='en'
 rows=([
  ['Identity and wiring','Model/revision/serial, ordered terminals, firmware, supply/polarity, cable drawing, range, isolation, reviewer','UNVERIFIED'],
  ['Read-only known input','Compare at least 3 known fixture points with raw+engineering values and approved tolerance','NOT RUN'],
  ['Invalid/stale/disconnect','Quality invalid; dependent new output requests inhibited; no cached GOOD permit','NOT RUN'],
  ['Explicit low energy output','Only after operator enable; measure actual output independently, including clamp/limit','NOT RUN'],
  ['STOP/cancel/timeout','Bounded stop, command queue cleared, inactive state measured; failed confirmation clearly reported','NOT RUN'],
  ['Reconnect/restart/reopen','No reenable, motion, pulse or energizing replay; result reopen read only','NOT RUN'],
  ['Record/rollback','Configuration/source hash, timestamps, sample/command log, independent reference, tolerance, operator/date, previous working profile','NOT RUN']
 ] if en else [
  ['身份和接线','型号/版本/序列号、端子顺序、固件、电源/极性、电缆图、量程、隔离及核实人','未核实'],
  ['只读已知输入','至少3个已知夹具点，比较原始/工程值及批准容差','未运行'],
  ['无效/过期/断连','质量无效，禁止依赖的新输出请求，不得缓存GOOD许可','未运行'],
  ['显式低能输出','仅操作使能后执行，独立测量真实输出含钳位/限制','未运行'],
  ['STOP/取消/超时','有限停止、命令队列清空、实测非活动态，明确报告未确认停止','未运行'],
  ['重连/重启/重开','不自动使能、运动、脉冲或带能重放；结果只读重开','未运行'],
  ['记录/回退','配置/源哈希、时间戳、采样/命令日志、独立参考、容差、操作人/日期及旧正常配置','未运行']
 ])
 return ('Use these as acceptance requirements, not completed results. Set numerical tolerances and safe-state deadlines from the actual device specification before the run.\n\n' if en else '下表是验收要求，不是已完成结果。运行前按真实设备规格确定数值容差和安全状态期限。\n\n')+table(['Case' if en else '案例','Required observation' if en else '所需观察','Physical status' if en else '实物状态'],rows)


def build_sources():
 if shutil.disk_usage(ROOT).free<4*1024**3:raise RuntimeError('Preserve4GiB free reserve')
 inventory=load('integration/SERVER_SOURCE_INVENTORY.json')
 assert {f['id'] for f in inventory['families']}==set(PROFILES), 'Every family must have explicit manual content'
 SOURCE.mkdir(parents=True,exist_ok=True)
 records=[]
 def add(identity,kind,titles,contents,sources):
  record={'id':identity,'kind':kind,'title_en':titles[0],'title_zh':titles[1],'sources':sorted(set([SCRIPT,*sources]))}
  for language in LANGUAGES:
   target=SOURCE/f'{identity}_{language.upper()}.md'
   text=edition(titles[0 if language=='en' else 1],contents[language],language,identity)
   assert not re.search(r'\b(?:\d{1,3}\.){3}\d{1,3}\b',text),'No inherited IP in public manuals'
   assert '.igisol:' not in text
   target.write_text(text)
   record[f'source_{language}']=target.relative_to(ROOT).as_posix()
  record['sources_sha256']={p:digest(ROOT/p) for p in record['sources']}
  record['source_hashes']={language:digest(ROOT/record[f'source_{language}']) for language in LANGUAGES}
  record['evidence_scope']='Source-audited future integration; isolated software evidence and physical acceptance kept separate'
  records.append(record)
 common=['integration/SERVER_REUSE_PROVENANCE.json','integration/PYTHON_PV_SCHEMA.json','integration/SERVER_OWNERSHIP_CONFLICTS.json','integration/SOURCE_REPAIRS.json','integration/SERVER_SOURCE_INVENTORY.json','integration/evidence/SOURCE_MACRO_CHECK.json','integration/evidence/SOURCE_MACRO_RECOVERY_CHECK.json','integration/evidence/SOURCE_PINNED_ASYN_CHECK.json','integration/evidence/SERVER_PREFLIGHT.json','integration/tools/check_sources.py','integration/tools/check_with_asyn_template.py','integration/tools/preflight_servers.py','epics_lab/adapters.py','integration/vendor/ASYN_PROVENANCE.json','integration/reference/IGISOL_REFERENCE_AUDIT.json','integration/reference/CONNECTION_REQUIREMENTS.json']
 for family in inventory['families']:
  add('server-'+family['id'],'server-integration',(family['title_en'],family['title_zh']),{language:family_guide(inventory,family,language) for language in LANGUAGES},common+[f"integration/profiles/{family['id']}.json"])
 # The parent writes verified product and native-build records; final generation requires those inputs.
 products=load('integration/OFFICIAL_PRODUCTS.json')
 zero1=load('integration/evidence/ZERO1_IOC_CHECK.json')
 if products is not None and (ROOT/'integration/tools/validate_zero1.py').is_file() and (ROOT/'integration/SOFTWARE_LOCK.json').is_file():
  add('future-installation','installation',('From zero to a future EPICS laboratory','从零建立未来EPICS实验室'),{language:installation_content(language) for language in LANGUAGES},common+['integration/tools/validate_zero1.py','integration/OFFICIAL_PRODUCTS.json','integration/SOFTWARE_LOCK.json']+(['integration/evidence/ZERO1_IOC_CHECK.json'] if zero1 else []))
  add('purchasing','procurement',('Laboratory equipment, connections and supplier guide','实验室设备、连接及供应商指南'),{language:purchasing_content(products,language) for language in LANGUAGES},common+['integration/OFFICIAL_PRODUCTS.json','integration/reference/BOM_REQUIREMENTS.json'])
 assert len(records) in (12,14)
 (INTEGRATION/'MANUAL_CATALOGUE.json').write_text(json.dumps(records,ensure_ascii=False,indent=2)+'\n')
 receipt={'status':'ready' if len(records)==14 else 'family_sources_ready_awaiting_parent_product_zero1_inputs','records':len(records),'editions':len(records)*2,'families':12,'catalogue_sha256':digest(INTEGRATION/'MANUAL_CATALOGUE.json'),'source_hashes':{record['id']:record['source_hashes'] for record in records},'physical_tested':False,'legacy_code_executed':False}
 (INTEGRATION/'evidence/SERVER_MANUAL_SOURCES.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
 print(json.dumps({key:receipt[key] for key in ('status','records','editions','families','physical_tested','legacy_code_executed')},ensure_ascii=False))
 return records



def purchasing_content(products,language):
 en=language=='en'
 def L(a,b):return a if en else b
 parts=[]
 def add(title,body):parts.append('## '+title+'\n\n'+body)
 regions=products['regions']
 add(L('Buy for a defined experiment','为明确实验采购'),L('Delivery destinations are Finland and China. Existing exact device models, budget and first physical subsystem are still unknown. Inventory the purchased kit and equipment before ordering. The minimum learning bench is one identified input and one low-energy output with a current-limited supply and independent meter; reuse compatible owned equipment. A future full laboratory needs a separately approved BOM.','收货地区为芬兰和中国。现有准确设备型号、预算及首个实物子系统仍未知。订货前清点已购套件和设备。最小学习台为一个已确认输入、一个低能输出、限流电源及独立电表，优先复用兼容已有设备。未来完整实验室需另行批准BOM。'))
 add(L('Choose in this order','按此顺序选择'),L('1. Complete an identity/photo inventory: manufacturer, full article number/suffix, revision, serial, firmware, supplied cables, manuals and current ownership. A library filename or historical Ready status is not proof of ownership.\n\n2. Choose the first learning result: WAGO voltage/switch fixture, identified serial gauge, bench supply or other bounded family. Specify signal type/range, channel count, update rate, quality and stop state.\n\n3. Ask the manufacturer or confirmed regional distributor for one complete compatible package, including controller, terminals, field feeds, end module, service cable/software, connectors, enclosure and test load.\n\n4. Resolve every conditional item below before converting a quote into an order. No purchase, contact message or price comparison was performed by this guide.','1. 填写身份/照片清单：厂商、完整订货号/后缀、版本、序列号、固件、电缆、手册和当前归属。资料文件名或历史Ready状态不证明已拥有。\n\n2. 选择首个学习结果：WAGO电压/开关夹具、已确认串口规管、台式电源或其他有限设备族。明确类型/量程、通道数、更新率、质量及停止状态。\n\n3. 向厂商或确认的区域代理询价完整兼容包，含控制器、端子、现场电源馈入、终端、服务电缆/软件、连接器、外壳和测试负载。\n\n4. 把报价转成订单前解决下列条件项。本指南没有采购、发送联系消息或比较价格。'))
 add(L('Finland and China quotation sheet','芬兰和中国询价表'),table([L('Question','问题'),L('Record separately for each destination','每个目的地分别记录')],[
  [L('Delivery','交付'),L('Destination Finland or China, delivery address, required date and local support contact','芬兰或中国、收货地址、所需日期及本地支持联系人')],
  [L('Exact configuration','准确配置'),L('Full model/suffix/revision, module order, signal ranges, channels and included accessories','完整型号/后缀/版本、模块顺序、信号范围、通道及附件')],
  [L('Electrical compatibility','电气兼容'),L('Manufacturer-approved input power/plug, system/field24V budget, isolation and enclosure; no mains rating assumed','厂商批准输入电源/插头、系统/现场24V预算、隔离及外壳，不假定市电额定值')],
  [L('Commercial terms','商务条款'),L('Currency, tax/shipping/import handling, quote validity, warranty and local repair; ask the seller to confirm','币种、税费/运输/进口处理、报价有效期、保修及本地维修，由销售方确认')],
  [L('Software and protocol','软件和协议'),L('Required licences, firmware, diagnostic cable, SDK/runtime and supported protocol documentation','所需许可、固件、诊断电缆、SDK/运行时及正式协议文档')],
  [L('Acceptance','验收'),L('Factory evidence plus the chosen local low-energy commissioning plan and return/repair procedure','出厂证据、所选本地低能调试计划及退回/维修流程')]
 ]))
 add(L('Official company and product links','正式公司和商品链接'),L('Links below were checked for the stated identity/specification scope on '+str(products['verified_date'])+'. A product page is not confirmation of stock, price, suitability for a particular load or regional distribution rights. Follow the official country selector or ask the manufacturer to identify its current Finland/China sales channel.','以下链接按列明身份/规格范围于'+str(products['verified_date'])+'检查。商品页面不等于库存、价格、特定负载适用性或区域代理资格证明。使用官方国家选择器，或请厂商确认当前芬兰/中国销售渠道。'))
 for product in products['products']:
  title=product['company']+' · '+product['model']
  text=product['role_en' if en else 'role_zh']+'\n\n'
  text+=L('Specification checked: ','已检查规格：')+product['spec_en' if en else 'spec_zh']+'\n\n'
  text+=L('Selection condition: ','选择条件：')+product['selection_en' if en else 'selection_zh']+'\n\n'
  text+=L('Quantity basis: ','数量依据：')+str(product['quantity_basis'])+'\n\n'
  text+='['+L('Official company','官方公司')+']('+product['company_url']+') · ['+L('Official product','官方商品')+']('+product['product_url']+')\n\n'
  verification=product['verification']
  text+=L('Verification scope: ','核实范围：')+(verification if isinstance(verification,str) else json.dumps(verification,ensure_ascii=False))
  add(title,text)
 add(L('WAGO package requirements','WAGO整包要求'),L('Confirm an Ethernet coupler versus programmable controller; exact software support differs. Specify the ordered terminal list with full suffixes and optional status/control bytes. Calculate head-station/system current and field/coil load separately, with supply feeds, fusing, jumper continuity, common/shield and isolation. A 750-602 candidate distributes external 24 V field power; it is not an AC/DC converter.\n\n750-468 is voltage input, not RTD. A 750-461 suffix must match Pt100/Pt1000 and 2/3 wire. A 750-517 is not the 16 A relay claimed in an old manual; select contact/load category and inrush from the exact datasheet. No mains-switching circuit is approved here. Confirm diagnostics entitlement and compatible service cable instead of assuming free software.','区分以太网耦合器和可编程控制器，其支持软件不同。给出完整后缀及可选状态/控制字节的端子顺序。分别计算头站/系统电流与现场/线圈负载，包含电源馈入、熔断、触点连续性、公共端/屏蔽及隔离。750-602候选配送外部24V现场电源，并非AC/DC转换器。\n\n750-468是电压输入而非RTD；750-461后缀须匹配Pt100/Pt1000及二/三线。750-517不是旧手册所称16A继电器；按准确手册选择负载类别和浪涌。本指南不批准市电开关电路。确认诊断授权及服务电缆，不假定软件免费。'))
 add(L('Family-specific conditional shopping','按设备族附条件采购'),L('RF: exact generator/channel count, VXI-11/GPIB support, amplitude definition, impedance, trigger levels and rated dummy termination.\n\nVacuum: pump and controller separately, compatible gauge/head, flange, backing, pressure range, gas dependence, cables and actual serial/analog protocol. A successor model does not inherit an old instrument profile.\n\nCurrent measurement: input floor/range, guarding, compliance, bias and actual RS232/GPIB/Ethernet interface; a picoammeter file under teslameter does not identify a magnetic-field probe.\n\nHV: crate, controller and modules must form a compatible set with specified channel count, polarity, voltage/current/power, ripple/ramp, connector/cable and hardware interlock. Native SNMP/CAN/iCS/SCPI support is model/controller-specific.\n\nMotion/gas/grounding hammer: actuator force/stroke, sensors, fail-state, supply and independently designed protection are separate requirements; no software family table is a complete mechanical or safety specification.','RF：准确发生器/通道、VXI-11/GPIB支持、幅值定义、阻抗、触发电平和额定模拟端接。\n\n真空：分别确认泵与控制器、兼容规管/探头、法兰、前级、压力量程、气体依赖、电缆及真实串口/模拟协议。后继型号不能继承旧仪器配置。\n\n电流测量：输入下限/量程、保护、合规限、偏压及真实RS232/GPIB/以太网接口；teslameter目录中的微微安计文件不能确定磁场探头。\n\n高压：机箱、控制器和模块需成兼容整套，指定通道数、极性、电压/电流/功率、纹波/斜率、接头/电缆及硬互锁；SNMP/CAN/iCS/SCPI能力取决于具体型号/控制器。\n\n运动/气体/接地锤：执行器力/行程、传感器、故障状态、供电及独立保护另行指定，软件设备族表不是完整机械或安全规格。'))
 add(L('Editable inventory, BOM and connection records','可编辑清点、BOM及连接记录'),L('Use these project-local records before an order or connection:','订货或连接前使用这些项目记录：')+'\n\n- [BOM_REQUIREMENTS.csv](../../integration/reference/BOM_REQUIREMENTS.csv)\n- [CONNECTION_WORKSHEET.csv](../../integration/reference/CONNECTION_WORKSHEET.csv)\n- [OFFICIAL_PRODUCTS.json](../../integration/OFFICIAL_PRODUCTS.json)\n\n'+L('All quantities remain conditional except the chosen minimum learning fixture. Existing hardware is UNVERIFIED until its identity and accessory list are recorded. Physical acceptance remains NOT PERFORMED.','除选定最小学习夹具外，数量均附条件；现有硬件在记录身份及附件清单前保持未核实，实物验收仍未进行。'))
 return '\n\n'.join(parts)


def installation_content(language):
 en=language=='en'
 def L(a,b):return a if en else b
 lock=load('integration/SOFTWARE_LOCK.json')
 zero=load('integration/evidence/ZERO1_IOC_CHECK.json',{})
 parts=[]
 def add(title,body):parts.append('## '+title+'\n\n'+body)
 add(L('First result on this Mac','先在这台Mac得到第一个结果'),L('The maintained Python simulator and a traditional EPICS Base IOC are two separate environments. Start the existing simulator from `Start_Lab_Studio.command` to run a complete guided supply/vacuum/thermal experiment, save it and reopen its report. The native zero-to-one check below then verifies a small newly authored IOC against the installed EPICS tools; it does not start any inherited server.','维护中的Python模拟器和传统EPICS Base IOC属于两个独立环境。通过`Start_Lab_Studio.command`运行完整电源/真空/温度实验、保存并重开报告。下方原生从零检查使用已安装EPICS工具验证新编写的小型IOC，不启动任何导入服务器。')+'\n\n'+link_record('start-here',language,L('First simulated experiment','第一次模拟实验'))+' · '+link_record('installation',language,L('Python simulator installation','Python模拟器安装')))
 add(L('Run the bounded native zero-to-one check','运行有限的原生从零检查'),'```sh\ncd /Volumes/PSSD/codex/epics/releases/2026-10-25.1\n../../runtime/py312/bin/python -B integration/tools/validate_zero1.py\n```\n\n'+L('Read `integration/evidence/ZERO1_IOC_CHECK.json` after execution. Only its actual status and named observations establish a pass. The script must own and stop its local IOC/client processes, use the replacement namespace and loopback interface, and leave physical devices disconnected.','运行后阅读`integration/evidence/ZERO1_IOC_CHECK.json`。只有实际状态及列明观察才能证明通过。脚本须管理并关闭自己的本地IOC/客户端，使用替换命名空间和回环网络，实物设备保持断开。')+'\n\n'+L('Current saved receipt status: ','当前保存凭据状态：')+f"`{zero.get('status','PENDING - no receipt yet')}`. "+L('Inspect its test scope before reusing evidence. A newly authored demo is not proof that the 12 legacy families build or control real instruments.','复用证据前检查测试范围；新编写演示不证明12个旧设备族已构建或可控制真实仪器。')+'\n\n[ZERO1_IOC_CHECK.json](../../integration/evidence/ZERO1_IOC_CHECK.json)')
 observations=([
  ['Namespace','TRAIN:SIM:ZERO1:','New local teaching records only'],
  ['Inactive start','ENABLE=0, REQUEST=0, ACK=0','No output is enabled'],
  ['Disabled request','Request 5 V while disabled -> ACK 0 V','Demand and acknowledgement remain distinct'],
  ['Explicit enable','ENABLE=1 -> ACK 5 V','ACK is a calculated echo, not a voltage measurement'],
  ['Native drive limit','Request 31 V -> REQUEST 10 V','The native ao drive limit clamps the software demand'],
  ['STOP','STOP request -> ENABLE 0, ACK 0','STOP removes the software permit'],
  ['Restart','REQUEST 0, ENABLE 0, ACK 0','No demand or enable replay'],
  ['Saved result','events.csv plus report.html and receipt.json','CSV reopening checked'],
  ['Ownership','Ports 6264/6265 and owned children released','Resource conflict and cleanup checked']
 ] if en else [
  ['命名空间','TRAIN:SIM:ZERO1:','仅新编写的本地教学记录'],
  ['非活动启动','ENABLE=0、REQUEST=0、ACK=0','没有使能输出'],
  ['禁用时请求','禁用时请求5V -> ACK 0 V','请求与确认保持分开'],
  ['显式使能','ENABLE=1 -> ACK 5 V','ACK是计算回显，不是电压测量'],
  ['原生驱动限值','请求31V -> REQUEST 10 V','原生ao驱动限值钳制软件请求'],
  ['STOP','STOP请求 -> ENABLE 0、ACK 0','STOP撤销软件许可'],
  ['重启','REQUEST 0、ENABLE 0、ACK 0','不重放请求或使能'],
  ['保存结果','events.csv、report.html及receipt.json','已检查CSV重开'],
  ['所有权','端口6264/6265及所属子进程释放','已检查资源冲突及清理']
 ])
 scope=L('These are the observed software checks in the saved PASS receipt. They do not measure real electrical outputs.','以下为保存PASS凭据中的软件观察，不是实物电气输出测量。') if zero.get('status')=='PASS' else L('These are required expected observations; no PASS is claimed until the saved receipt passes.','以下是所需预期观察，保存凭据通过前不宣称PASS。')
 result=zero.get('result_folder')
 if result:scope+='\n\n['+L('Open the saved native example report','打开已保存原生示例报告')+'](../../'+result+'/report.html)'
 add(L('Native example: action and expected observation','原生示例：操作及预期观察'),scope+'\n\n'+table([L('Step','步骤'),L('Value or file','数值或文件'),L('Meaning','含义')],observations))
 add(L('Software versions and support boundary','软件版本及支持边界'),L('The installed Mac EPICS toolchain is preserved and tested separately from the future Linux build selection. Keep its binary architecture and version in the receipt. Do not overwrite it while learning. The following selected source references were verified against official repositories; that verifies their identities, not their mutual build compatibility or a completed Linux installation.','已安装Mac EPICS工具链保留，并与未来Linux构建选择独立测试；其二进制架构和版本记录在凭据中。学习时不要覆盖。下列源码引用已按正式仓库核实，这证明身份，不证明相互构建兼容性或Linux已安装完成。')+'\n\n[SOFTWARE_LOCK.json](../../integration/SOFTWARE_LOCK.json)\n\n'+software_summary(lock,language))
 add(L('Build a future Linux IOC environment','构建未来Linux IOC环境'),linux_steps(lock,language))
 add(L('Create the first isolated application','建立第一个隔离应用'),L('Use the selected Base makeBaseApp.pl to create an example application, then edit configure/RELEASE.local and the application Makefile/DBD explicitly. Keep the exact paths to separately built asyn/modbus/StreamDevice. Load only a newly authored read-only fixture database first; no inherited st.cmd, shell include, value-restore file or network endpoint is an installation test.\n\nAn IOC binary needs the correct DBD registrations and linked libraries; naming ASYN or MODBUS in RELEASE alone does not register its commands. For a serial/TCP protocol, set STREAM_PROTOCOL_PATH and bind a defined asyn bus. For Modbus, configure transport, interpose layer and the actual selected function/address block.','使用所选Base的makeBaseApp.pl建立示例应用，再明确编辑configure/RELEASE.local及应用Makefile/DBD，保持单独构建asyn/modbus/StreamDevice的准确路径。先仅加载新编写只读夹具数据库；旧st.cmd、shell包含、数值恢复文件或网络端点都不是安装测试。\n\nIOC二进制需要正确DBD注册及链接库，仅在RELEASE写ASYN或MODBUS不会注册命令。串口/TCP协议需设置STREAM_PROTOCOL_PATH并绑定已定义asyn总线；Modbus需配置传输、interpose层及选定功能/地址块。')+'\n\n```sh\nmkdir -p integration/native-build/firstIOC\ncd integration/native-build/firstIOC\n"$EPICS_FUTURE_ROOT/base/bin/$EPICS_HOST_ARCH/makeBaseApp.pl" -t example firstIOC\n"$EPICS_FUTURE_ROOT/base/bin/$EPICS_HOST_ARCH/makeBaseApp.pl" -i -t example firstIOC\n```\n\n'+L('The commands above assume the Base path and EPICS_HOST_ARCH established by the preceding build instructions. Generated example I/O must remain local and disconnected from hardware.','以上命令依赖前文已建立的Base路径及EPICS_HOST_ARCH。生成示例I/O保持本地，与实物断开。'))
 add(L('Use the correct Modbus and StreamDevice contracts','使用正确Modbus和StreamDevice约定'),L('Modbus startup chain: `drvAsynIPPortConfigure → modbusInterposeConfig → drvModbusAsynConfigure`. Verify function code, zero-based PDU address, count, signedness, byte/word order and scaling for the exact device. Links use documented `@asyn`/`@asynMask` interfaces; invented READ/COIL_WRITE suffixes are not substitutes.\n\nStreamDevice protocols send with `out` and parse with `in`; a query such as *OPC? must be sent, then its documented reply parsed. Model-specific ACK/ENQ or binary framing must be preserved. Protocol selection without a bus binding is incomplete. Separate requested values, device acknowledgement and independent measurements.','Modbus启动链为`drvAsynIPPortConfigure → modbusInterposeConfig → drvModbusAsynConfigure`。按准确设备核实功能码、PDU零基地址、数量、符号、字节/字序和比例；链接使用正式`@asyn`/`@asynMask`接口，不能以虚构READ/COIL_WRITE后缀替代。\n\nStreamDevice以`out`发送、`in`解析；例如*OPC?必须发出后再解析正式回复。保留具体型号的ACK/ENQ或二进制报文。仅选协议而未绑定总线是不完整配置。请求、设备确认及独立测量必须区分。'))
 add(L('Bring in all twelve legacy families safely','有序引入全部十二个旧设备族'),L('All nominated families have their own installation, source, connection and acceptance guide:','全部指定设备族均有独立安装、源、连接及验收指南：')+'\n\n'+'\n'.join('- '+link_record('server-'+identity,language,identity) for identity in PROFILES)+'\n\n'+L('Use the source catalogue and macro-expansion receipts first. Recover 19 global-template candidates and the HPRF source candidate by recorded hash, not by blindly replacing the complete source tree. The current inventory retains historical variants and blocked dependencies. Only a family-specific local IOC/client run can close that family\'s software integration gate; only connected-device measurements can close physical acceptance.','先使用源目录及宏展开凭据。按记录哈希恢复19个全局模板候选及HPRF源码候选，不盲目替换整树。当前清单保留历史版本和阻塞依赖。只有本族本地IOC/客户端运行才能关闭其软件集成关卡，只有连接设备测量才能关闭实物验收。'))
 add(L('Connect one physical device','连接一个实物设备'),L('Inventory exact device/controller/terminal revisions and ordered module process image. Complete the connection worksheet with supply, signal range/direction, pin labels, common/shield, isolation, driver/load and independent feedback. Begin with one known input and one low-energy dummy output. The simulator remains default; commissioning is an explicit disabled profile.\n\nRead identity/status first, compare known reference points, test invalid/stale/disconnect, then explicitly enable one bounded output. Verify STOP, timeout, restart and reopen without replay; save raw samples/commands, configuration/source hashes, tolerances and operator observations. Never copy an unverified 40001 map, a generic safety-permit record or a startup-true software interlock into real equipment.','清点准确设备/控制器/端子版本及按顺序的过程映像。接线表填写供电、信号范围/方向、针脚标签、公共端/屏蔽、隔离、驱动/负载及独立反馈。以一个已知输入和一个低能模拟输出开始。默认仍为模拟，实物调试是显式禁用配置。\n\n先读取身份/状态并比较已知参考点，测试无效/过期/断连，再显式使能一个有限输出。验证STOP、超时、重启和重开不重放，保存原始采样/命令、配置/源哈希、容差及操作观察。不得把未经核实40001映射、普通安全许可记录或初值为真的软件互锁直接用于实物。')+'\n\n[CONNECTION_WORKSHEET.csv](../../integration/reference/CONNECTION_WORKSHEET.csv) · '+link_record('purchasing',language,L('Conditional BOM and official links','附条件BOM及官方链接')))
 add(L('Troubleshooting and what remains untested','排障及尚未测试内容'),L('Unknown IOC command usually means the binary lacks the driver registrar/DBD/library, not that a different IP is needed. A missing template is a dependency problem; use the exact recovered candidate and inspect its macros. Wrong numerical values require raw/status/unit checks before calibration changes. Duplicate PVs or shared transports require one owner. A timeout/stale value inhibits new dependent requests and never triggers automatic reenable.\n\nA successful native Mac demo does not certify a new Linux build, every legacy IOC, a VISA backend, real serial/RF/Modbus transport or physical safety. Record these as separate pending/blocked outcomes and preserve the previous working release.','未知IOC命令通常表示二进制缺少驱动注册/DBD/库，不是需要换IP。缺模板是依赖问题，按准确恢复候选检查宏。数值错误先查原始值/状态/单位，再改校准。重复PV或共享传输需唯一所有者。超时/过期禁止新的依赖请求，绝不自动重使能。\n\nMac原生演示成功不能认证新Linux构建、所有旧IOC、VISA后端、真实串口/RF/Modbus传输或实物安全。这些分别保留待定/阻塞状态，并保留旧正常版本。'))
 return '\n\n'.join(parts)


def software_summary(lock,language):
 en=language=='en'
 local=lock['local_verified_base']
 prefix=(f"Installed Mac tools: Base {local['version']}, architecture {local['host_arch']}. The local path remains in the installation record; set EPICS_BASE to an existing chosen installation when needed.\n\n" if en else f"已安装Mac工具：Base {local['version']}，架构{local['host_arch']}。本地路径保留在安装记录，必要时把EPICS_BASE设为所选现有安装。\n\n")
 rows=[[item['repository'],item['tag'],item['commit']['sha'][:16],f"[official source]({item['source_url']})"] for item in lock['future_candidate_stack']]
 return prefix+table(['Repository' if en else '仓库','Tag' if en else '标签','Commit prefix' if en else '提交前缀','Reference' if en else '参考'],rows)+'\n\n'+('The commands below verify the full recorded commit after clone. Tags are selected candidates; the combined stack is NOT build-tested.' if en else '下方命令在克隆后核实完整提交。标签是选定候选，组合驱动栈尚未经构建测试。')


def linux_steps(lock,language):
 en=language=='en'
 return ('The exact download/build commands follow the verified software lock. This Linux path is a documented procedure, not an executed Linux build in this release.\n\n' if en else '准确下载/构建命令按已核实软件锁。本Linux路线是文档流程，不是本版本已执行的Linux构建。\n\n')+linux_commands(lock)+'\n\n'+('Before each build, inspect configure/RELEASE.local or the documented override. Set EPICS_BASE to the selected Base directory and ASYN to the chosen asyn source/build top for dependants. Optional support such as calc, autosave, seq, PCRE or vendor SDKs is installed only when that family requires it. Preserve source archive hashes, tags/commits, compiler/architecture and build logs. Do not copy the legacy numeric Modbus datatype without resolving its release meaning.' if en else '每次构建前检查configure/RELEASE.local或文档规定的覆盖文件，设置EPICS_BASE为所选Base目录，依赖模块ASYN为所选asyn构建顶层。仅当本族需要时安装calc、autosave、seq、PCRE或厂商SDK等可选支持。保留源包哈希、标签/提交、编译器/架构和构建日志。旧Modbus数值类型必须按版本解释后再用。')


def linux_commands(lock):
 items=lock['future_candidate_stack']
 names={'epics-base/epics-base':'base','epics-modules/asyn':'asyn','epics-modules/modbus':'modbus','paulscherrerinstitute/StreamDevice':'stream'}
 lines=['set -euo pipefail','# Run in the project release directory on the chosen Linux host.','sudo apt-get update','sudo apt-get install build-essential perl git libreadline-dev','export EPICS_FUTURE_ROOT="$PWD/integration/native-build"','mkdir -p "$EPICS_FUTURE_ROOT/logs"']
 for item in items:
  name=names[item['repository']]
  commit=item['commit']['sha']
  lines += [
   f"git clone --recursive --branch {item['tag']} https://github.com/{item['repository']}.git "+'\\',
   f'  "$EPICS_FUTURE_ROOT/{name}"',
   f'test "$(git -C "$EPICS_FUTURE_ROOT/{name}" rev-parse HEAD)" = '+ '\\',
   f'  "{commit}"',
   f'git -C "$EPICS_FUTURE_ROOT/{name}" submodule update --init --recursive'
  ]
 lines += [
  'make -C "$EPICS_FUTURE_ROOT/base" -j2 2>&1 | tee "$EPICS_FUTURE_ROOT/logs/base.log"',
  'make -C "$EPICS_FUTURE_ROOT/base" runtests 2>&1 | tee "$EPICS_FUTURE_ROOT/logs/base-tests.log"',
  'export EPICS_BASE="$EPICS_FUTURE_ROOT/base"',
  'export EPICS_HOST_ARCH="$("$EPICS_BASE/startup/EpicsHostArch")"',
  'export PATH="$EPICS_BASE/bin/$EPICS_HOST_ARCH:$PATH"',
  r"printf 'EPICS_BASE=%s\n' "+'\\',
  '  "$EPICS_BASE" > "$EPICS_FUTURE_ROOT/asyn/configure/RELEASE.local"',
  'make -C "$EPICS_FUTURE_ROOT/asyn" -j2 2>&1 | tee "$EPICS_FUTURE_ROOT/logs/asyn.log"',
  r"printf 'EPICS_BASE=%s\nASYN=%s\n' "+'\\',
  '  "$EPICS_BASE" "$EPICS_FUTURE_ROOT/asyn" '+ '\\',
  '  > "$EPICS_FUTURE_ROOT/modbus/configure/RELEASE.local"',
  'make -C "$EPICS_FUTURE_ROOT/modbus" -j2 2>&1 | tee "$EPICS_FUTURE_ROOT/logs/modbus.log"',
  r"printf 'EPICS_BASE=%s\nASYN=%s\nCALC=\nPCRE=\n' "+'\\',
  '  "$EPICS_BASE" "$EPICS_FUTURE_ROOT/asyn" '+ '\\',
  '  > "$EPICS_FUTURE_ROOT/stream/configure/RELEASE.local"',
  'make -C "$EPICS_FUTURE_ROOT/stream" -j2 2>&1 | tee "$EPICS_FUTURE_ROOT/logs/stream.log"'
 ]
 return '```sh\n'+'\n'.join(lines)+'\n```'


if __name__=='__main__':
 build_sources()
