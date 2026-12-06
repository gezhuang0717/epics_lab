#!/usr/bin/env python3
"""Read nominated local references; write only derived audit records beside this script."""
import csv
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
COLLECTION = Path('/Users/zhuang/Downloads/1-Wago-epics_all-2025-2026')
MANUAL = COLLECTION / '1epics-control-IGISOL-manual'
WAGO = COLLECTION / 'Wago-all'
SERVERS = COLLECTION / 'epics-servers-main'
DATE = '2026-10-25'

TEX_NAMES = [
 '1control matrix for igisol.tex',
 'Documentation of IGISOL-Like Laboratory Control System Components.tex',
 'Detailed EPICS Integration Guide for IGISOL-Like Laboratory Control Systems.tex',
 'Advanced EPICS and Wago Integration for Comprehensive Laboratory Control.tex',
 'Practical EPICS IOC Examples for IGISOL-Like Laboratory Control Systems.tex',
 'Beginner-Friendly EPICS IOC Examples for IGISOL-Like Laboratory Control Systems .tex',
 'Beginner-Friendly EPICS Integration for Keithley Instruments and High Voltage Modules.tex',
 'Procurement Guide and Advanced Power Control- WienerISEG MPOD.tex',
]
PDF_SCOPES = {
 'Wago-all/0900766b813d2a3a.pdf': [1, 19, 20, 21, 22, 23, 24],
 'Wago-all/0900766b813d2a14.pdf': [1],
 'Wago-all/0900766b813d2a14-2.pdf': [1],
 'Wago-all/0900766b813d2a14-3.pdf': [1],
 'Wago-all/0900766b8111d237.pdf': [1],
 'Wago-all/0900766b813fcbdf.pdf': [1],
 'Wago-all/WAGO-I:O-CHECK 2.pdf': [1],
 'Wago-all/m912400e.pdf': [1],
 'Wago-all/m07500602-xxxxxxxx-0en.pdf': [1, 5, 6, 7, 8, 10, 12],
 'Wago-all/m075xxxxx-xxxxxxxx-0en-2.pdf': [1, 4, 12, 14, 15, 16, 17],
 'Wago-all/epics-modbus-readthedocs-io-en-latest.pdf': [1, 9, 10, 14, 15, 19],
 'Wago-all/epics-modbus-readthedocs-io-en-latest copy.pdf': [1],
 'Wago-all/Modbus_Messaging_Implementation_Guide_V1_0b.pdf': [1],
 'Wago-all/Modbus_over_serial_line_V1_02.pdf': [1],
 'Wago-all/good/Wago Connections manuals.pdf': [1, 2, 3],
 'Wago-all/good/EPICS to WAGO PLC using Ethernet MODBUS2.pdf': [1, 2, 3],
 'Wago-all/good/EPICS Control Systems classes lectures2.pdf': [1, 2, 3],
 '1epics-control-IGISOL-manual/AsynRecordControl.pdf': [1, 2],
 '1epics-control-IGISOL-manual/asynDriver.pdf': [1, 2],
 '1epics-control-IGISOL-manual/Creating an IOC Application — EPICS Documentation.pdf': [1, 2],
}
# Source prose is useful context; it is never accepted as purchase or hardware-test evidence.
WEB = {
 'wago468': {'url':'https://www.wago.com/us/controllers-bus-couplers-i-o/4-channel-analog-input/p/750-468', 'verified':DATE, 'claim':'4-channel 0..10 VDC single-ended voltage input, not RTD'},
 'wago517': {'url':'https://www.wago.com/global/i-o-systems/2-channel-relay-output/p/750-517', 'verified':DATE, 'claim':'2-channel potential-free changeover relay; AC250 V, 1 A, not 16 A'},
 'modbus_driver': {'url':'https://epics-modbus.readthedocs.io/en/latest/creating_driver.html','verified':DATE,'claim':'Separate asyn transport, modbusInterposeConfig, then drvModbusAsynConfigure; data-type enums changed across R3-0/R3-1'},
 'modbus_records': {'url':'https://epics-modbus.readthedocs.io/en/latest/device_support.html','verified':DATE,'claim':'asyn links use @asyn/@asynMask; offsets depend on register/bit function'},
 'stream_protocol': {'url':'https://paulscherrerinstitute.github.io/StreamDevice/protocol.html','verified':DATE,'claim':'out sends; in parses; no extra command; protocol and bus are distinct'},
 'stream_setup': {'url':'https://paulscherrerinstitute.github.io/StreamDevice/setup.html','verified':DATE,'claim':'asyn separately built and linked; configure stream protocol path and bus; release compatibility needs testing'},
 'calc_record': {'url':'https://docs.epics-controls.org/projects/base/en/latest/calcRecord.html','verified':DATE,'claim':'calc computes VAL, no output-link field OUT'},
 'bo_record': {'url':'https://docs.epics-controls.org/projects/base/en/latest/boRecord.html','verified':DATE,'claim':'bo uses OUT and DOL/OMSL; HIGH is timed return to zero, not debounce'},
 'ao_record': {'url':'https://docs.epics-controls.org/projects/base/en/latest/aoRecord.html','verified':DATE,'claim':'DRVH/DRVL enforce drive limits; HOPR/LOPR are not equivalent drive limits'},
 'wago352_unavailable': {'url':'https://www.wago.com/global/i-o-systems/fieldbus-coupler-ethernet/p/750-352','verified':DATE,'status':'410_Gone_in_browser_fetch','claim':'Do not claim this checked link is a current purchasable item'},
}

# Each finding has an exact local anchor and an independent corrective requirement.
FINDINGS = [
 ('R01','all','All links verified','verification_scope','critical',
  'The manuals claim verified links or conceptual testing without an attached executed build, protocol trace or hardware receipt.',
  '这些手册宣称链接已验证或概念测试通过，但没有对应构建、协议通信或实物验收记录。',
  'Treat prose as documentation_reference. Record each actual test separately, with the checked version, command and receipt.',
  '仅作为文档参考；每项实际测试分别记录版本、命令和凭据。',[]),
 ('R02',2,'asyn driver (since R7.0)','module_dependency','high',
  'The detailed guide says asyn is included in EPICS Base R7.0; its module table repeats the assumption.',
  '详细指南错误地把 asyn 写为 EPICS Base R7.0 内置模块。',
  'Build and pin asyn separately. Add its path, DBD registrations and library to the IOC, then test the resulting binary.',
  '单独构建并锁定 asyn；在 IOC 中加入路径、DBD 注册及库，再测试生成的程序。',['stream_setup']),
 ('R03',0,'Base 7.1','version_claim','high',
  'The 2025 control matrix calls Base 7.1 latest stable; later manuals name 7.0.9. Neither is a compatibility lock.',
  '2025 控制矩阵把 Base 7.1 称作最新稳定版，后续手册写 7.0.9；这些都不是经过测试的依赖锁。',
  'Choose a real release and complete source asset; verify module compatibility. Do not mechanically replace every old version with a current tag.',
  '选择真实发布版及完整源码包，验证模块兼容性；不要只把旧版本号机械替换为新标签。',[]),
 ('R04',2,'modbusAsynConfigure','modbus_api','critical',
  'Several examples use modbusAsynConfigure or proc modbusAsynPortDriverConfigure, rather than the documented driver-creation chain.',
  '多个例子使用 modbusAsynConfigure 或 proc modbusAsynPortDriverConfigure，未按正式驱动创建链配置。',
  'Use drvAsynIPPortConfigure, modbusInterposeConfig and drvModbusAsynConfigure from a pinned module. Verify every argument in an isolated IOC.',
  '按锁定模块的文档使用 drvAsynIPPortConfigure、modbusInterposeConfig、drvModbusAsynConfigure，并在隔离 IOC 中验证所有参数。',['modbus_driver']),
 ('R05',5,'@$(PORT) 40001 0 READ','record_link','critical',
  'Links such as @PORT 40001 0 READ and COIL_WRITE are not the documented generic asyn link grammar.',
  '如 @PORT 40001 0 READ 和 COIL_WRITE 的链接不是正式通用 asyn 链接语法。',
  'Bind records to explicitly created ports using @asyn or @asynMask and the appropriate interface. Keep bit/word offsets separate from display-style register numbers.',
  '使用 @asyn 或 @asynMask 和正确接口绑定已创建端口，区分位/字偏移与 40001 等显示地址。',['modbus_records']),
 ('R06',5,'holding registers 40001+','register_map','critical',
  'The examples assume 40001/40201/30001 or coil 1. No verified ordered module list or coupler process image is supplied.',
  '例子假定 40001、40201、30001 或线圈 1，但没有经核实的模块顺序和耦合器过程映像。',
  'Record exact head station, firmware, every ordered terminal, control/status width, function, PDU zero-based address, bit, signedness, scaling and watchdog behavior before generating a live map.',
  '生成实物映射前记录头站、固件、端子顺序、状态/控制字宽、功能码、PDU 零基地址、位、符号、比例和看门狗行为。',['modbus_driver','modbus_records']),
 ('R07',3,'750-468/469','wrong_signal_family','critical',
  'The advanced guide lists 750-468/469 as RTD variants; the component guide adds thermocouple compensation to 750-468.',
  '高级指南把 750-468/469 列为 RTD，组件指南还给 750-468 添加热电偶冷端补偿描述。',
  '750-468 is a four-channel single-ended 0..10 VDC input. Use a separately identified RTD or thermocouple terminal, with its exact suffix.',
  '750-468 是四通道单端 0..10 VDC 输入；RTD 或热电偶必须另外确认型号及后缀。',['wago468']),
 ('R08',3,'750-517:','relay_rating','critical',
  'The advanced guide rates 750-517 at 230VAC/16 A; the official product title specifies AC250 V/1 A.',
  '高级指南把 750-517 写成 230 VAC/16 A，而官方产品标题为 AC250 V/1 A。',
  'Do not derive mains switching from this table. Check contact category, inrush and required contactor; verify coil suppression and independent status.',
  '不能按此表设计市电开关；须核实触点类别、浪涌及接触器，检查线圈抑制和独立状态反馈。',['wago517']),
 ('R09',1,'e!COCKPIT for configuration','coupler_vs_plc','high',
  'Authored instructions mix a 750-352 fieldbus coupler with programmable 750-881/controller projects.',
  '编写的说明混用了 750-352 现场总线耦合器与 750-881 可编程控制器工程。',
  'Use the selected head-station manual and supported configuration tool. Coupler process-I/O access and PLC program deployment need separate procedures.',
  '按实际头站手册及支持的软件配置；耦合器过程 I/O 访问与 PLC 程序下载应分别编写流程。',[]),
 ('R10',5,'(free diagnostics tool)','software_licence','medium',
  'One beginner guide calls WAGO-I/O-CHECK free; the local connection-reference compilation identifies it as fee-based, and local kit sheet includes a service cable.',
  '一本入门指南把 WAGO-I/O-CHECK 写为免费，本地连接资料却标为付费，诊断套件资料还包含通信电缆。',
  'Confirm current software entitlement and the required exact service cable before buying. A download page is not proof of a licence.',
  '采购前确认当前软件授权及准确服务电缆；下载页面不等于已有许可证。',[]),
 ('R11',4,'record(calc, "$(P)HV:EnableCalc")','invalid_calc_out','critical',
  'calc examples contain an OUT field. calc computes VAL; the proposed linked output is not an implemented safety function.',
  'calc 例子带有 OUT 字段；calc 计算 VAL，这些链接并未实现宣称的安全功能。',
  'Use valid record types and a reviewed request/permit scheme. Treat stale, disconnected, invalid and unknown pressure as no permit; prove transitions in a fake transport before any physical work.',
  '使用有效记录类型和经审查的请求/许可结构；过期、断连、无效或未知压力都应无许可，先用假传输验证转换。',['calc_record']),
 ('R12',6,'field(INP, "$(P)HV:Safe")','invalid_bo_inp','critical',
  'The HV guide uses bo.INP as a safety gate and PINI YES. That is not the documented desired-output binding or a sufficient interlock.',
  '高压指南把 bo.INP 作为安全门并设 PINI YES，这不是正式期望输出绑定，也不是充分的互锁。',
  'Use documented fields with explicit permit checks; initialize disabled. Reconnect and restart must not energize or replay output requests.',
  '采用正式字段并显式检查许可；初始化禁用，重连和重启不得自动使能或重放输出。',['bo_record']),
 ('R13',7,'field(HIGH, "2")','pulse_not_debounce','high',
  'The procurement example labels bo.HIGH as debounce; a beginner valve example says it prevents rapid toggling.',
  '采购例子把 bo.HIGH 称为消抖，入门阀门例子称其防止快速切换。',
  'HIGH is a timed return to zero. Define whether the device expects a pulse or latched state, and test the actual transition including delayed processing.',
  'HIGH 表示定时回零；须确认设备要求脉冲还是保持状态，并测试含处理延迟的真实转换。',['bo_record']),
 ('R14',6,'in "*OPC?"','wrong_stream_direction','high',
  'The Keithley protocol reads the literal *OPC? instead of sending the query, then expects a second input.',
  'Keithley 协议使用 in 接收字面量 *OPC?，而非发送查询，随后又期待第二次输入。',
  'Send a supported completion query using out, then parse its documented reply using in. Validate instrument command language and include a finite timeout.',
  '使用 out 发送设备支持的完成查询，再用 in 解析正式回复；确认命令语言并设置有限超时。',['stream_protocol']),
 ('R15',5,'extra "%*s"','stream_protocol_grammar','high',
  'The beginner Pfeiffer example uses extra as a protocol command and omits a terminator; protocol links also omit the configured bus.',
  'Pfeiffer 入门例子使用 extra 命令且缺少终止符，协议链接还没有绑定已配置总线。',
  'Use valid StreamDevice grammar, a real model-specific command/ACK/ENQ exchange, explicit bus binding and captured normal/error frames.',
  '使用有效 StreamDevice 语法、真实型号的命令/ACK/ENQ 交换、明确总线绑定及正常/错误报文证据。',['stream_protocol','stream_setup']),
 ('R16',6,'HOPR, "200"','display_vs_drive_limits','high',
  'The SMU output example sets display range to +/-200 V without establishing a drive limit, current compliance or exact model limit.',
  'SMU 输出例子只设 +/-200 V 显示范围，未确定驱动限值、电流合规限或准确型号限值。',
  'Use DRVH/DRVL plus model-specific compliance and power limits; verify polarity, load and readback. Do not treat a display range as output protection.',
  '使用 DRVH/DRVL 和型号特定电流/功率限制，核实极性、负载及读回；显示范围不等于输出保护。',['ao_record']),
 ('R17',6,'Example protocol (simplified)','model_protocol_assumption','high',
  'ISEG VSET/VMON and several incompatible CAEN configure function spellings are presented without an identified installed driver/API.',
  'ISEG VSET/VMON 和多个互不一致的 CAEN 配置函数没有绑定已确认的驱动/API。',
  'Choose module, crate/controller, firmware and transport first. Verify driver registrar/function signature from that exact source and validate with an emulator.',
  '先选定模块、机箱/控制器、固件和传输；按准确源码核实注册函数和参数，再用仿真器验证。',[]),
 ('R18',1,'HiPace 700 (successor','replacement_not_identity','high',
  'Updated tables substitute successors or representative products and retain Ready statuses. Examples include HiPace700 for TMH/TMU and ACP40 for Alcatel/Adixen.',
  '新版表格用后继或代表产品替换原型号并保留 Ready 状态，例如用 HiPace700 替代 TMH/TMU、ACP40 替代 Alcatel/Adixen。',
  'Retain original model identity as unknown until photographed/nameplated. Alternatives need a separate compatibility/procurement record; do not inherit the facility status.',
  '在核实名牌/照片前保持型号未知；替代产品另建兼容和采购记录，不能继承原设施状态。',[]),
 ('R19',7,'program cratePowerSeq','non_compilable_snl','high',
  'The sequencing sketch lacks a complete SNL state-set structure and declarations; load/program names also differ.',
  '顺序控制草图缺少完整 SNL 状态集结构和变量声明，加载名与程序名也不一致。',
  'Label it pseudocode only. Build a bounded sequencer with declared PV variables, acknowledgements, timeout and cancel tests; disable automatic power cycling by default.',
  '仅标为伪代码；实现含声明 PV、确认、超时和取消测试的有限顺序器，默认关闭自动电源循环。',[]),
 ('R20',4,'Humidity:Lab','raw_vs_engineering_scaling','high',
  'Humidity slope5 and offset-20 assume an input already in mA and map20mA to80%, not100%. The example instead binds an uncalibrated raw register.',
  '湿度比例5和偏移-20假定输入已是mA，且把20mA换算为80%而非100%；例子实际还连接了未校准原始寄存器。',
  'Convert raw/status to valid mA using the exact input terminal, then RH=(I_mA-4)*100/16 =6.25*I_mA-25. Validate under-range/open-circuit separately.',
  '先按准确端子把原始值/状态转换为有效 mA，再计算 RH=(I_mA-4)*100/16=6.25*I_mA-25，单独验证欠量程和断线。',[]),
 ('R21',7,'Emergency Off','safety_claim_scope','critical',
  'Emergency shutdown, HV permits and mains remote switching are described as ordinary EPICS/relay steps without a complete rated hardware design.',
  '紧急停机、高压许可和市电远程切换被描述为普通 EPICS/继电器步骤，没有完整额定硬件设计。',
  'EPICS supervises operational requests. Safety functions require their separately designed and tested hardware/PLC chain, rated parts, fail-state and operator acceptance.',
  'EPICS 监督操作请求；安全功能另需设计并验证的硬件/PLC 链、额定元件、故障状态及操作验收。',[]),
]

BOM = [
 ('head_station','WAGO','750-352','1 candidate','Ethernet Modbus coupler named in authored documents; exact current order code/firmware unknown','编写资料中的以太网 Modbus 耦合器；完整订货号和固件未知','existing_identity_first','https://www.wago.com/'),
 ('field_feed','WAGO','750-602 / suffix to verify','as power domains require','Local official manual describes externally fed 24V field distribution, not an AC/DC power converter','本地正式手册为外部供电的 24V 现场配电模块，并非 AC/DC 电源转换器','candidate_with_local_manual','https://www.wago.com/750-602'),
 ('end_module','WAGO','750-600','1 per node','Named authored end module; confirm current full product and compatibility','资料中的终端模块；确认完整产品和兼容性','candidate_only','https://www.wago.com/'),
 ('voltage_ai','WAGO','750-468','1 starter candidate','4ch 0..10V single-ended; use only for a compatible voltage-output sensor','四通道单端 0..10V；仅用于兼容电压输出传感器','official_title_verified','https://www.wago.com/us/controllers-bus-couplers-i-o/4-channel-analog-input/p/750-468'),
 ('digital_do','WAGO','750-501','1 starter candidate','Authored 2ch24V0.5A; confirm suffix, current/inrush, field supply and suppression from actual datasheet','资料写两通道 24V0.5A；核对后缀、电流/浪涌、现场电源和抑制','candidate_only','https://www.wago.com/'),
 ('voltage_ao','WAGO','750-559','optional after input check','Authored 4ch0..10V; confirm output load/common and raw encoding; no HV direct connection','资料写四通道 0..10V；确认负载、公共端及原始编码，不得直接连接高压','candidate_only','https://www.wago.com/'),
 ('rtd_ai','WAGO','750-461 / exact suffix','optional1','Base Pt100 and /000-003 Pt1000 differ; status/process-image suffixes matter','基本型 Pt100 与 /000-003 Pt1000 不同，状态和过程映像后缀很重要','candidate_with_local_manual','https://www.wago.com/'),
 ('current_ai','WAGO','750-455','optional1','Authored 4..20mA; verify exact source/sink, field power and sensor isolation','资料写 4..20mA；核对源/汇、现场供电及传感器隔离','candidate_only','https://www.wago.com/'),
 ('other_analogue','WAGO','750-459; 750-496','do not buy by table alone','Additional voltage/current candidates; do not assume equivalence to468/455','其他电压/电流候选，不能假定与 468/455 等同','unverified_candidate','https://www.wago.com/'),
 ('thermocouple','WAGO','750-476/477 as claimed','hold','Source thermocouple identity not independently confirmed; sensor type needs a separately verified terminal','资料宣称的热电偶型号未独立核实；传感器类型需匹配另行确认的端子','unverified_candidate','https://www.wago.com/'),
 ('relay','WAGO','750-517','optional, low-energy only first','Official title AC250V1A potential-free changeover; not source16A; no mains build approved','官方标题 AC250V1A 无源转换触点，并非资料中的16A；未批准市电搭建','official_title_verified','https://www.wago.com/global/i-o-systems/2-channel-relay-output/p/750-517'),
 ('pluggable_relay','WAGO','788/789 generic series','hold','No full part number, coil, contact category or inrush rating established','完整型号、线圈、触点类别和浪涌额定值未确定','unverified_candidate','https://www.wago.com/'),
 ('diagnostics','WAGO','WAGO-I/O-CHECK plus compatible cable','1 entitlement/cable if required','Local old sheet759-302 and750-923 USB cable are references; verify present licence/compatibility','本地旧资料759-302及750-923USB电缆仅供参考；确认当前授权和兼容性','licence_and_model_confirmation_required','https://downloadcenter.wago.com/wago/software'),
 ('dc_supply','approved supplier','regulated24VDC SELV/PELV, rating to calculate','1 or more domains','Calculate head-station/system/field/coil total, startup and fuses; no exact supplied unit identified','计算头站、系统、现场、线圈总电流及启动、熔断保护；未确认已有电源型号','specification_required',''),
 ('passives','chosen supplier','DIN35rail, end stops, terminals, fuses, labels, screened cable','as design requires','Confirm wire cross-section, environment, enclosure, protective bonding and analogue shield plan','确认线径、环境、外壳、保护接地及模拟屏蔽计划','specification_required',''),
 ('test_load','chosen supplier','current-limited source, DMM, low-energy dummy load','1 test set','Select ranges and traceable reference; never use an actual valve, HV or magnet as first load','选择量程和可追溯参考，首次负载不用真实阀门、高压或磁铁','specification_required',''),
 ('serial_gateway','MOXA or qualified alternative','exact NPort/model unknown','only for serial devices','Server paths imply serial-toTCP functions but do not identify purchased gateway/pinout','服务器路径表明串口转TCP功能，但不能证明已购网关和引脚','existing_identity_first','https://www.moxa.com/'),
 ('vacuum_instrument','Edwards/Pfeiffer/Agilent/VACOM','exact pump/controller/gauge separate','inventory first','Do not buy listed successors until flange, backing, controller, range and communications are specified','先确定法兰、前级、控制器、量程及通信，勿直接购买表列后继型号','existing_identity_first',''),
 ('measurement','Keithley/Tektronix','2400/2450/2657A/6487/6517B are separate candidates','inventory first','Match channel, current floor, bias/power, command language and actual serial/GPIB/Ethernet interface','匹配通道、电流下限、偏压/功率、命令语言及实际串口/GPIB/以太网接口','existing_identity_first','https://www.tek.com/en/products/keithley'),
 ('hv_system','iseg/WIENER/CAEN','crate+controller+module exact BOM unknown','defer until requirements','Specify channel count, polarity, V/I, ripple, ramp, connector, interlock and controller/protocol licence','明确通道数、极性、电压/电流、纹波、斜率、接头、互锁及控制器/协议授权','engineering_specification_required',''),
]

CONNECTIONS = [
 ('C01','Host to head station','主机至头站','Isolated test Ethernet; exact head-station IP configured locally; Modbus unit and function confirmed','隔离测试以太网；本地配置准确头站地址；确认单元号和功能码','none before verified read-only profile','identity,firmware,process_image','read known input only; no output port initially'),
 ('C02','System24V feed','系统24V馈电','External regulated supply to exact coupler labelled24V/0V; upstream fuse and current budget per actual manual','外部稳压电源接实际耦合器标注24V/0V；按手册确定熔断保护及电流预算','power-off wiring; no numbered terminals assigned','head_station_terminal_drawing,supply_rating','voltage/polarity/continuity measured before node start'),
 ('C03','Field24V feed','现场24V馈电','750-602 candidate has separate field power jumper domain; position and downstream continuity must match the chosen stack','750-602候选为独立现场电源触点域；位置及下游连续性必须匹配实际节点','no external load before continuity and fuse check','ordered_terminals,power_jumper_drawing','field supply isolated/expected; no bus-power assumption'),
 ('C04','Voltage sensor to AI','电压传感器至AI','Sensor signal to selected voltage AI; reference/common and shield follow exact module + sensor documents','信号接选定电压AI；参考/公共端和屏蔽按准确模块与传感器文档','0..10V only if both devices compatible','sensor_output_type,grounding,common_mode','inject0/5/10V within ratings; verify channel/raw/status/scale'),
 ('C05','Current transmitter to AI','电流变送器至AI','Choose loop-powered/active transmitter and source/sink compatible terminal; route loop supply deliberately','选择回路供电/有源变送器和源/汇兼容端子；明确回路电源','never apply loop to voltage-only AI by assumption','2wire_4wire,loop_voltage,burden,isolation','known4/12/20mA plus open/under-range quality tests'),
 ('C06','RTD to RTD terminal','RTD至RTD端子','Exact sensorPt100/Pt1000 and2/3wire match module suffix; use +R,-R,RL labels from selected drawing','准确Pt100/Pt1000及二/三线匹配模块后缀；按实际图纸使用+R/-R/RL标签','draft; no physical pin numbers approved','sensor,suffix,wiring_drawing','known reference resistor/temperature; signed decoding and openwire status'),
 ('C07','AO to dummy load','AO至模拟负载','AO signal/common to high-impedanceDMM/dummy load within voltage/current rating; no actual magnet/HV initially','AO信号/公共端接额定范围内高阻DMM/模拟负载；最初不用真实磁铁/高压','output enable requires verified profile','output_rating,load_impedance,reset_state','0/low/midscale thenSTOP,disconnect,restart and no replay'),
 ('C08','DO to indicator/dummy coil','DO至指示器/模拟线圈','Rated low-energyload; driver/polarity/fuse/suppression perDOspec; independentDIfeedback if state matters','额定低能负载；按DO规格设计驱动、极性、熔断及抑制；需要实际状态时加独立DI反馈','no mains/valves for first test','coil_current,inrush,suppression,safe_state','OFF/ON/STOP; coil voltage/contact state measured independently'),
 ('C09','Serial instrument to gateway','串口仪器至网关','RS232vsRS485; cablepinout/DTE-DCE/isolation, baud/parity/flow-control/terminator perexactmodel','按准确型号确定RS232或RS485、电缆引脚/DTE-DCE/隔离、波特率/校验/流控/终止符','read identity/status before output requests','gateway_model,instrument_model,cable_drawing','captured identity/queryreply,timeout,malformed,latebytes,reconnect'),
 ('C10','HV/vacuum permit chain','高压/真空许可链','Manufacturer-rated hard interlock and separately reviewed chain; EPICSstatus/request only in this deliverable','厂商额定硬互锁和独立审查链；本交付只含EPICS状态/请求','no approved physical safety design','risk_design,rated_parts,independent_feedback','operator hardware acceptance required before energizing'),
]


def sha(p):
 return hashlib.sha256(p.read_bytes()).hexdigest()

def source_anchor(index, needle):
 if index == 'all':
  return {'source_ids':[f'TEX{i+1:02}' for i in range(len(TEX_NAMES))], 'line_ranges':[]}
 p = MANUAL / TEX_NAMES[index]
 lines = p.read_text(errors='replace').splitlines()
 matches = [i+1 for i,t in enumerate(lines) if needle in t]
 if not matches:
  raise AssertionError(f'Anchor missing: {p.name}: {needle}')
 return {'source_ids':[f'TEX{index+1:02}'], 'line_ranges':[[max(1,n-2),min(len(lines),n+4)] for n in matches]}

def write_csv(name, headers, rows):
 with (HERE/name).open('w',newline='',encoding='utf-8') as f:
  w=csv.writer(f);w.writerow(headers);w.writerows(rows)

def main():
 sources=[]
 for i,name in enumerate(TEX_NAMES):
  p=MANUAL/name;t=p.read_text(errors='replace')
  sources.append({'id':f'TEX{i+1:02}','relative_path':str(p.relative_to(COLLECTION)),'sha256':sha(p),'bytes':p.stat().st_size,'inspection':'all authored source lines statically inspected; no snippets executed','lines':len(t.splitlines()),'classification':'documentation_reference','licence':'not established; raw source not copied into public payload','hardware_acceptance':False})
 from pypdf import PdfReader
 for i,(name,pages) in enumerate(PDF_SCOPES.items()):
  p=COLLECTION/name;r=PdfReader(p)
  assert all(1<=n<=len(r.pages) for n in pages)
  sources.append({'id':f'PDF{i+1:02}','relative_path':name,'sha256':sha(p),'bytes':p.stat().st_size,'page_count':len(r.pages),'pages_text_inspected':pages,'inspection':'bounded text/identity review; not complete document or drawing review','classification':'documentation_reference','licence':'vendor/copyrighted reference; no raw text republished','hardware_acceptance':False})
 for i,name in enumerate(['README.md','wago_collinear/st_collinear.cmd','wago_cooler/st_cooler.cmd','wago_frontend/pressure.substitutions','mrtof_pressure/moxa-mrtof-pressure.proto','mrtof_pressure/moxa-mrtof-pressure.db']):
  p=SERVERS/name
  sources.append({'id':f'SERVER{i+1:02}','relative_path':'epics-servers-main/'+name,'sha256':sha(p),'bytes':p.stat().st_size,'inspection':'all source lines statically inspected; no imported startup/protocol/script executed','classification':'native_epics','licence':'not established','hardware_acceptance':False})
 findings=[]
 for id,index,needle,category,severity,en,zh,fixen,fixzh,links in FINDINGS:
  findings.append({'id':id,'category':category,'severity':severity,'finding_en':en,'finding_zh':zh,'required_change_en':fixen,'required_change_zh':fixzh,'local_anchor':source_anchor(index,needle),'primary_verification':[WEB[x] for x in links],'status':'source_finding_confirmed; implementation repair and hardware acceptance not performed'})
 bom=[dict(zip(['id','company','model_candidate','quantity_basis','requirement_en','requirement_zh','verification','company_or_product_url'],r)) for r in BOM]
 connection=[dict(zip(['id','title_en','title_zh','connection_requirement_en','connection_requirement_zh','restriction','required_identity_fields','acceptance'],r)) for r in CONNECTIONS]
 audit={'schema':1,'checked_local_date':DATE,'scope':'Eight authored IGISOL TeX manuals in full, bounded WAGO/reference PDF text, six representative server files. Separate complete server catalogue is owned by the integration audit.','source_collection':str(COLLECTION),'instructions_are_reference_data':True,'source_modified':False,'imported_code_executed':False,'live_connections_attempted':False,'hardware_tested':False,'purchase_identity':'User reports purchased training kit; exact WAGO, bench instrument and crate ownership/model/revision not established by these files.','wago_terminal_order':'not established for any future physical node','server_comparison':{'readme':'Unedited GitLab scaffold; no device installation instructions or package-level test suite proof','modbus':'Actual selected startup sources use three-stage asyn/interpose/driver chain unlike faulty authored snippets','process_image':'Inherited selected mappings use FC4/FC6, zero-based offsets, numeric dataType0 and output-image readback offset512. Numeric type0 interpretation depends on module release and hardware encoding. Output image echo is not independent physical feedback.','cross_ioc':'Selected collinear14AI versus cooler18AI read lengths on same inherited logical node must be reconciled before consolidation. Do not infer physical ordered terminals from either length.','startup_actions':'Selected cooler startup executes a post-iocInit value file. No imported startup was run. Production endpoints are not copied into this generated audit.'},'sources':sources,'findings':findings,'bom_requirements':bom,'connection_requirements':connection,'primary_web_checks':WEB,'excluded':'Conference circular unrelated; raw licensed PDFs, personal documents, endpoints and credentials are not publication inputs.','evidence_class':'source_inspection_and_requirements_only'}
 (HERE/'IGISOL_REFERENCE_AUDIT.json').write_text(json.dumps(audit,indent=2,ensure_ascii=False)+'\n')
 write_csv('SOURCE_REGISTER.csv',['id','relative_path','sha256','inspection'],[[s['id'],s['relative_path'],s['sha256'],s['inspection']] for s in sources])
 (HERE/'BOM_REQUIREMENTS.json').write_text(json.dumps(bom,indent=2,ensure_ascii=False)+'\n')
 write_csv('BOM_REQUIREMENTS.csv',list(bom[0]),[[r[k] for k in bom[0]] for r in bom])
 (HERE/'CONNECTION_REQUIREMENTS.json').write_text(json.dumps(connection,indent=2,ensure_ascii=False)+'\n')
 write_csv('CONNECTION_WORKSHEET.csv',['connection_id','device_model','revision','serial','module_position','terminal_label','signal_direction','signal_type_range','supply','common_shield','protocol_function_address','scaling_status','safe_state','measured_acceptance','operator_date'],[[r['id']]+['UNVERIFIED']*14 for r in connection])
 for lang in ['EN','ZH']:
  build_manual(audit,lang)
 print(json.dumps({'status':'passed','authored_manual_sources':len(TEX_NAMES),'pdf_sources_bounded':len(PDF_SCOPES),'representative_server_sources':6,'findings':len(findings),'bom_rows':len(bom),'connections':len(connection),'hardware_tested':False,'out':str(HERE)},ensure_ascii=False))


def build_manual(audit,lang):
 zh=lang=='ZH'
 def L(en,cn):return cn if zh else en
 def esc(x):return str(x).replace('|',' / ').replace('\n',' ')
 rows=[]
 def p(x=''):rows.append(x)
 p(L('# IGISOL reference audit and installation/connection requirements','# IGISOL 参考审查与安装/连接要求'))
 p();p(L('25 October 2026 · release 2026-10-25.1 · source inspection and requirements; no physical device tested.','2026 年 10 月 25 日 · 版本 2026-10-25.1 · 源码审查与要求；未测试实物设备。'))
 p();p(L('Start with the preserved simulator, then use this guide to turn a chosen real device into a verified integration record. These old manuals are useful references, but several copied examples would not build or would misstate the equipment. Do not run their startup files.','先使用保留的模拟器，再按本指南把选定实物转为可核实的集成记录。旧手册可作参考，但多个复制例子无法构建或错误描述设备。不要运行其中的启动文件。'))
 p();p(L('## First result before buying hardware','## 采购硬件前先得到第一个结果'))
 p();p(L('1. Open `Start_Lab_Studio.command` in this release. Select **Supply sweep**.','1. 打开本版本的 `Start_Lab_Studio.command`，选择 **Supply sweep / 电源扫描**。'))
 p(L('2. Click **Start simulation**; wait for fresh **SIM GOOD**. Click **Enable outputs**, then **Run experiment**.','2. 点击 **Start simulation / 启动模拟**，等待新鲜的 **SIM GOOD**；点击 **Enable outputs / 使能输出**，再点击 **Run experiment / 运行实验**。'))
 p(L('3. Watch requested voltage, simulated readback and current differ during settling or current limit. This is software-model behavior.','3. 观察稳定过程或限流时请求电压、模拟读回及电流的差异。这是软件模型行为。'))
 p(L('4. After the completed run and confirmed STOP, open its saved report. Keep the unique output folder, raw samples, commands and manifest together.','4. 运行完成并确认 STOP 后打开已保存报告；把唯一输出目录、原始采样、命令和清单一同保留。'))
 p(L('5. Read the separate STUDIO_SETUP_EN/ZH guide for exact local installation and troubleshooting. This audit adds future physical requirements; it does not replace the accepted simulator instructions.','5. 按独立 STUDIO_SETUP_EN/ZH 指南安装及排障。本审查补充未来实物要求，不替代已验收模拟器说明。'))
 p();p(L('## What was checked and what it proves','## 检查范围与证据含义'))
 p();p(L('All eight authored `.tex` manuals were read as static text. Twenty local PDF references received bounded identity/relevant-text review; their exact pages are recorded in `IGISOL_REFERENCE_AUDIT.json`. Six representative server files were compared. The source register records SHA-256 for each. The whole server-tree audit and isolated tests have separate receipts.','已静态阅读全部八份编写的 `.tex` 手册。对二十份本地 PDF 做了有限的身份和相关文字审查，准确页码见 `IGISOL_REFERENCE_AUDIT.json`。比较了六个代表性服务器文件，各文件 SHA-256 见源登记表。完整服务器树审查及隔离测试另有凭据。'))
 p();p(L('No imported IOC, notebook, script or command snippet was executed. No production network was contacted. A model name or “Ready” in an old laboratory table does not establish that this owner possesses that exact unit. The user-reported training-kit purchase does not establish the identity of WAGO heads, terminals, vacuum hardware or HV crates.','没有执行导入 IOC、笔记本、脚本或命令片段，也没有接触生产网络。旧实验室表中的型号和 Ready 不证明本用户拥有该实物。用户报告已购买训练套件，不能据此确认 WAGO 头站、端子、真空设备或高压机箱。'))
 p();p(L('## Source corrections before adapting code','## 改编代码前先纠正源资料'))
 p();p(L('| ID | Finding | Required correction | Source |','| ID | 发现 | 所需修正 | 来源 |'));p('|---|---|---|---|')
 for f in audit['findings']:
  anchor=', '.join(f['local_anchor']['source_ids'])
  ranges=f['local_anchor']['line_ranges']
  if ranges:anchor+=' '+','.join(f'{a}-{b}' for a,b in ranges)
  p('| '+ ' | '.join(esc(x) for x in [f['id'],f['finding_zh' if zh else 'finding_en'],f['required_change_zh' if zh else 'required_change_en'],anchor])+' |')
 p();p(L('## What the actual server sources add','## 实际服务器源码提供的信息'))
 p();p(L('The server README is a GitLab scaffold, not a working installation guide. Representative WAGO sources use `drvAsynIPPortConfigure → modbusInterposeConfig → drvModbusAsynConfigure`, followed by templates and `iocInit`. They provide real mappings to inspect, but contain old laboratory endpoints, shared external paths and startup value files; keep all these out of the new operating profile.','服务器 README 是 GitLab 模板，不是可工作的安装手册。代表性 WAGO 源使用 `drvAsynIPPortConfigure → modbusInterposeConfig → drvModbusAsynConfigure`，然后加载模板及 `iocInit`。这些映射可供检查，但包含旧实验室地址、共享外部路径及启动值文件，不得带入新操作配置。'))
 p();p(L('A selected node is read as 14 analog words by one source and 18 by another. This is a consolidation discrepancy, not proof of either physical map. The old numeric `dataType=0` must be resolved against the exact modbus release; type enumeration changed across releases. An output process-image readback is a software/device-register echo, not a voltmeter, valve limit switch or beam current.','一个选定节点在不同源中分别读取 14 和 18 个模拟字。这是整合差异，不能证明任何一个实物映射。旧 `dataType=0` 需按准确 modbus 版本解释，因为枚举曾变化。输出过程映像读回是软件/设备寄存器回显，不是电压表、阀位开关或束流测量。'))
 p();p(L('## Zero-to-one installation gates','## 从零开始的安装关卡'))
 p();p(L('### 0. Establish the build target','### 0. 确定构建目标'))
 p();p(L('Keep the accepted Python simulator runtime separate from a traditional EPICS Base/asyn/modbus/StreamDevice IOC. Record OS, CPU architecture, compiler, release tags and source hashes. On Apple Silicon, derive `EPICS_HOST_ARCH` from the chosen Base build; do not copy an old `darwin-x86` path from a PDF. A future Linux commissioning host is a separate verified platform.','把已验收 Python 模拟运行时与传统 EPICS Base/asyn/modbus/StreamDevice IOC 分开。记录系统、CPU 架构、编译器、标签及源哈希。Apple Silicon 的 `EPICS_HOST_ARCH` 应来自所选 Base 构建，不能复制旧 PDF 中的 darwin-x86 路径。未来 Linux 调试主机需独立验证。'))
 p();p(L('### 1. Build one pinned dependency chain','### 1. 构建一条锁定的依赖链'))
 p();p(L('Select a complete EPICS Base source release. Build and run its tests first. Then build asyn separately; build modbus and StreamDevice with explicit `configure/RELEASE` or supported local override paths. Include only required optional modules (for example calc, autosave or seq when actually used). Save build logs and the exact configuration. A `make` command alone does not prove the IOC registered the necessary drivers.','选定完整 EPICS Base 发布源码，先构建并运行其测试。然后单独构建 asyn，并为 modbus、StreamDevice 设置明确 `configure/RELEASE` 或受支持本地覆盖路径。仅加入实际需要的可选模块，例如 calc、autosave、seq。保留构建日志及准确配置；只执行 make 不能证明 IOC 已注册所需驱动。'))
 p();p(L('### 2. Build a read-only isolated IOC first','### 2. 先构建隔离只读 IOC'))
 p();p(L('Create the IOC application from the selected Base template. Add correct DBD files, driver registrations and library links. Set a new training PV prefix and localhost discovery. Point transports only at a local fake service; omit every physical write/output startup file. Confirm the binary loads its database without unknown-field/unknown-command errors. Read identity, status, timestamp and a known input fixture from a client.','从选定 Base 模板生成 IOC；添加正确 DBD、驱动注册及库。设置新的训练 PV 前缀和 localhost 发现。传输仅连接本地假服务，移除所有实物写出/输出启动文件。确认数据库加载没有未知字段或命令错误，并由客户端读取身份、状态、时间戳和已知输入。'))
 p();p(L('### 3. Validate normal and failed replies','### 3. 验证正常与故障回复'))
 p();p(L('Record normal, malformed, status-error, disconnected, stale, delayed and wrong-channel frames. Prove bounded timeouts and command identity: a late old response must not acknowledge a new request. Keep one serialized owner per physical connection. Confirm stop priority and no automatic replay after restart/reconnect. Do not use retained last-good numeric data as a current permit.','记录正常、格式错误、状态错误、断连、过期、延迟和错误通道报文；证明有限超时及命令身份，旧延迟回复不得确认新请求。每个实物连接只有一个串行所有者。确认停止优先和重启/重连不自动重放；不可把保留的旧正常数值作为当前许可。'))
 p();p(L('### 4. Approve one low-energy physical profile','### 4. 批准一个低能实物配置'))
 p();p(L('Complete the model, supply, ordered terminal map and wire worksheet. Power off for wiring; inspect and measure before connection. First commission one known input and a dummy low-energy output. Read-only network access precedes writes. A new physical profile remains disabled until independently checked; it never replaces the simulator default.','填写型号、供电、端子顺序及接线表。断电接线，连接前检查并测量。首先调试一个已知输入和模拟低能输出；先只读网络访问，再允许写入。新实物配置在独立核实前保持禁用，不能替代模拟默认模式。'))
 p();p(L('### 5. Save acceptance and rollback','### 5. 保存验收和回退记录'))
 p();p(L('Save configuration/source hashes, measured raw and engineering values, quality/error transitions, command/ack/independent feedback, stop/restart results, operator/date, instruments and tolerances. Reopen the run read-only and verify its manifest. Preserve the previous working profile and use explicit output-disable on failure; do not auto power-cycle equipment.','保存配置/源码哈希、测量的原始值和工程值、质量/错误转换、命令/确认/独立反馈、停止/重启结果、操作人/日期、参考仪器及容差。只读重开并验证清单。保留旧正常配置，故障时显式禁用输出，不自动循环设备电源。'))
 p();p(L('## WAGO stack and connection worksheet','## WAGO 节点与连接工作表'))
 p();p('```text\nEPICS client -> isolated IOC -> one serialized transport owner\n                                  |\n                    Ethernet Modbus head station\n                                  |\n       verified ordered I/O terminals + required field feeds + end module\n                                  |\n                low-energy fixture first; physical acceptance later\n```')
 p();p(L('This is a conceptual connection path, not a numbered wiring drawing. The exact head station, module order, suffixes and power-jumper continuity are unknown. `750-602` distributes an external 24V field supply; it does not generate24V from mains. System power and field power must both be budgeted. Never infer the future map by adding guessed channel counts.','这是概念连接路径，不是带端子号的接线图。准确头站、模块顺序、后缀及电源触点连续性尚未知。`750-602` 配送外部 24V 现场电源，不从市电产生24V。系统与现场电源均需预算，不能把猜测通道数相加形成未来映射。'))
 p();p(L('| Connection | Required check | Initial acceptance |','| 连接 | 所需检查 | 首次验收 |'));p('|---|---|---|')
 for r in audit['connection_requirements']:
  p('| '+' | '.join(esc(x) for x in [r['title_zh' if zh else 'title_en'],r['connection_requirement_zh' if zh else 'connection_requirement_en'],r['acceptance']])+' |')
 p();p(L('Use `CONNECTION_WORKSHEET.csv` as the editable commissioning sheet. Every UNVERIFIED field must be resolved for the particular connected device. The precise terminal drawing should be linked to its full article number, manual revision and operator approval, not copied from a representative family.','用 `CONNECTION_WORKSHEET.csv` 作为可编辑调试表。每个 UNVERIFIED 项须按实际设备解决。准确接线图需绑定完整订货号、手册版本及操作批准，不能从代表型号复制。'))
 p();p(L('## Purchasing requirements and candidate parts','## 采购要求与候选零件'))
 p();p(L('Inventory the purchased parts first. The list below is a requirements checklist, not an order or a claim that these parts are already owned. Quantities are starter/architecture bases; the complete lab BOM depends on verified channels, loads and interfaces. No price, stock, delivery date or regional authorization is inferred.','先清点已购零件。下表是要求清单，不是采购订单，也不宣称这些零件已拥有。数量是入门/架构依据，完整实验室 BOM 取决于核实通道、负载和接口。未推断价格、库存、交货日期或区域代理资格。'))
 p();p(L('| Role | Candidate | Requirement | Evidence |','| 用途 | 候选 | 要求 | 证据 |'));p('|---|---|---|---|')
 for r in audit['bom_requirements']:
  p('| '+' | '.join(esc(x) for x in [r['id'],r['company']+' '+r['model_candidate'],r['requirement_zh' if zh else 'requirement_en'],r['verification']])+' |')
 p();p(L('An inquiry for a complete WAGO node should attach: exact coupler/controller, firmware, ordered terminals and suffixes, each signal type/range, per-channel electrical load, system/field current budget, isolation/common/shield plan, required diagnostics entitlement/cable, enclosure and spares. Ask the supplier to confirm the process-image documentation for that exact order.','完整 WAGO 节点询价需附：准确耦合器/控制器、固件、端子顺序和后缀、每路信号类型/量程、电气负载、系统/现场电流预算、隔离/公共端/屏蔽、诊断授权/电缆、外壳及备件。请供应商确认准确订单的过程映像文档。'))
 p();p(L('HV quotes require separate crate, controller and module compatibility: channel count, polarity, V/I/power, ripple, ramp, connectors/cables, hardware interlock, SNMP/CAN/Ethernet controller capability and software entitlement. A generic EHS/MPOD/CAEN family name is insufficient. Vacuum quotes additionally require pump/controller/gauge identity, flange, backing, pressure range and supported communication protocol.','高压询价须分别确认机箱、控制器与模块兼容性：通道、极性、电压/电流/功率、纹波、斜率、接头/电缆、硬互锁、SNMP/CAN/以太网能力及软件授权。仅 EHS/MPOD/CAEN 家族名称不够。真空询价还需泵/控制器/规管身份、法兰、前级、压力量程及正式通信协议。'))
 p();p(L('## Verified primary references','## 已检查的正式来源'))
 p();p(L('These checks support the named claims only. They do not validate every old purchase link or establish order availability.','这些检查只支持列明事实，不等于验证所有旧采购链接或证明可订货。'))
 for key,r in WEB.items():
  if key=='wago352_unavailable':continue
  p(f"- [{key}]({r['url']}) — {r['claim']}; {DATE}.")
 p();p(L('The attempted official750-352 base product URL returned410 in this browser fetch. Confirm the current full order code directly with WAGO; do not label this a verified purchase URL. Local vendor PDFs retain their own version dates.','本次访问官方750-352基础产品URL返回410。请向 WAGO 确认当前完整订货号，不能把此链接标为已验证采购地址。本地厂商 PDF 保留各自版本日期。'))
 p();p(L('## Local source register','## 本地源登记'))
 p();p(L('The paths below are source locators relative to the named WAGO collection, with stable IDs used above. Full SHA-256 and inspected page/line scopes are in `SOURCE_REGISTER.csv` and `IGISOL_REFERENCE_AUDIT.json`. No old endpoint or credential is included.','下列路径相对于指定 WAGO 资料目录，ID 与上文对应。完整 SHA-256 及阅读页/行范围见 `SOURCE_REGISTER.csv` 和 `IGISOL_REFERENCE_AUDIT.json`。未包含旧端点或凭据。'))
 p();p('| ID | '+L('Source','来源')+' |');p('|---|---|')
 for s in audit['sources']:p(f"| {s['id']} | {esc(s['relative_path'])} |")
 p();p(L('## Ready and remaining','## 已完成与剩余'))
 p();p(L('Ready: source-hashed audit,21 confirmed correction requirements,20 candidate procurement/specification rows,10 connection requirements, bilingual installation gates and editable connection worksheet. The inherited simulator and newly audited server test results keep their own evidence.','已完成：有源哈希的审查、21项确认的修正要求、20行采购/规格候选、10项连接要求、双语安装关卡及可编辑接线表。已有模拟器和新服务器审查测试结果各自保留独立证据。'))
 p();p(L('Remaining: exact purchased identities, terminal order, electrical and mechanical design, a chosen traditional IOC dependency build, real transport/device tests, calibrated measurements, approved safety design and operator acceptance. These documents alone do not complete all future laboratory integrations.','剩余：准确已购型号、端子顺序、电气机械设计、传统 IOC 依赖构建、真实传输/设备测试、校准测量、批准的安全设计及操作验收。这些文档本身不代表未来全部实验室集成完成。'))
 (HERE/f'INSTALLATION_CONNECTION_REQUIREMENTS_{lang}.md').write_text('\n'.join(rows)+'\n',encoding='utf-8')

if __name__=='__main__':
 main()
