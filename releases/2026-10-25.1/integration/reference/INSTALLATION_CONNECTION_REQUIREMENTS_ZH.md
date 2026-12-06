# IGISOL 参考审查与安装/连接要求

2026 年 10 月 25 日 · 版本 2026-10-25.1 · 源码审查与要求；未测试实物设备。

先使用保留的模拟器，再按本指南把选定实物转为可核实的集成记录。旧手册可作参考，但多个复制例子无法构建或错误描述设备。不要运行其中的启动文件。

## 采购硬件前先得到第一个结果

1. 打开本版本的 `Start_Lab_Studio.command`，选择 **Supply sweep / 电源扫描**。
2. 点击 **Start simulation / 启动模拟**，等待新鲜的 **SIM GOOD**；点击 **Enable outputs / 使能输出**，再点击 **Run experiment / 运行实验**。
3. 观察稳定过程或限流时请求电压、模拟读回及电流的差异。这是软件模型行为。
4. 运行完成并确认 STOP 后打开已保存报告；把唯一输出目录、原始采样、命令和清单一同保留。
5. 按独立 STUDIO_SETUP_EN/ZH 指南安装及排障。本审查补充未来实物要求，不替代已验收模拟器说明。

## 检查范围与证据含义

已静态阅读全部八份编写的 `.tex` 手册。对二十份本地 PDF 做了有限的身份和相关文字审查，准确页码见 `IGISOL_REFERENCE_AUDIT.json`。比较了六个代表性服务器文件，各文件 SHA-256 见源登记表。完整服务器树审查及隔离测试另有凭据。

没有执行导入 IOC、笔记本、脚本或命令片段，也没有接触生产网络。旧实验室表中的型号和 Ready 不证明本用户拥有该实物。用户报告已购买训练套件，不能据此确认 WAGO 头站、端子、真空设备或高压机箱。

## 改编代码前先纠正源资料

| ID | 发现 | 所需修正 | 来源 |
|---|---|---|---|
| R01 | 这些手册宣称链接已验证或概念测试通过，但没有对应构建、协议通信或实物验收记录。 | 仅作为文档参考；每项实际测试分别记录版本、命令和凭据。 | TEX01, TEX02, TEX03, TEX04, TEX05, TEX06, TEX07, TEX08 |
| R02 | 详细指南错误地把 asyn 写为 EPICS Base R7.0 内置模块。 | 单独构建并锁定 asyn；在 IOC 中加入路径、DBD 注册及库，再测试生成的程序。 | TEX03 38-44 |
| R03 | 2025 控制矩阵把 Base 7.1 称作最新稳定版，后续手册写 7.0.9；这些都不是经过测试的依赖锁。 | 选择真实发布版及完整源码包，验证模块兼容性；不要只把旧版本号机械替换为新标签。 | TEX01 122-128 |
| R04 | 多个例子使用 modbusAsynConfigure 或 proc modbusAsynPortDriverConfigure，未按正式驱动创建链配置。 | 按锁定模块的文档使用 drvAsynIPPortConfigure、modbusInterposeConfig、drvModbusAsynConfigure，并在隔离 IOC 中验证所有参数。 | TEX03 103-109 |
| R05 | 如 @PORT 40001 0 READ 和 COIL_WRITE 的链接不是正式通用 asyn 链接语法。 | 使用 @asyn 或 @asynMask 和正确接口绑定已创建端口，区分位/字偏移与 40001 等显示地址。 | TEX06 137-143 |
| R06 | 例子假定 40001、40201、30001 或线圈 1，但没有经核实的模块顺序和耦合器过程映像。 | 生成实物映射前记录头站、固件、端子顺序、状态/控制字宽、功能码、PDU 零基地址、位、符号、比例和看门狗行为。 | TEX06 82-88 |
| R07 | 高级指南把 750-468/469 列为 RTD，组件指南还给 750-468 添加热电偶冷端补偿描述。 | 750-468 是四通道单端 0..10 VDC 输入；RTD 或热电偶必须另外确认型号及后缀。 | TEX04 81-87 |
| R08 | 高级指南把 750-517 写成 230 VAC/16 A，而官方产品标题为 AC250 V/1 A。 | 不能按此表设计市电开关；须核实触点类别、浪涌及接触器，检查线圈抑制和独立状态反馈。 | TEX04 57-63 |
| R09 | 编写的说明混用了 750-352 现场总线耦合器与 750-881 可编程控制器工程。 | 按实际头站手册及支持的软件配置；耦合器过程 I/O 访问与 PLC 程序下载应分别编写流程。 | TEX02 106-112 |
| R10 | 一本入门指南把 WAGO-I/O-CHECK 写为免费，本地连接资料却标为付费，诊断套件资料还包含通信电缆。 | 采购前确认当前软件授权及准确服务电缆；下载页面不等于已有许可证。 | TEX06 80-86 |
| R11 | calc 例子带有 OUT 字段；calc 计算 VAL，这些链接并未实现宣称的安全功能。 | 使用有效记录类型和经审查的请求/许可结构；过期、断连、无效或未知压力都应无许可，先用假传输验证转换。 | TEX05 211-217 |
| R12 | 高压指南把 bo.INP 作为安全门并设 PINI YES，这不是正式期望输出绑定，也不是充分的互锁。 | 采用正式字段并显式检查许可；初始化禁用，重连和重启不得自动使能或重放输出。 | TEX07 216-222 |
| R13 | 采购例子把 bo.HIGH 称为消抖，入门阀门例子称其防止快速切换。 | HIGH 表示定时回零；须确认设备要求脉冲还是保持状态，并测试含处理延迟的真实转换。 | TEX08 96-102 |
| R14 | Keithley 协议使用 in 接收字面量 *OPC?，而非发送查询，随后又期待第二次输入。 | 使用 out 发送设备支持的完成查询，再用 in 解析正式回复；确认命令语言并设置有限超时。 | TEX07 78-84 |
| R15 | Pfeiffer 入门例子使用 extra 命令且缺少终止符，协议链接还没有绑定已配置总线。 | 使用有效 StreamDevice 语法、真实型号的命令/ACK/ENQ 交换、明确总线绑定及正常/错误报文证据。 | TEX06 201-207 |
| R16 | SMU 输出例子只设 +/-200 V 显示范围，未确定驱动限值、电流合规限或准确型号限值。 | 使用 DRVH/DRVL 和型号特定电流/功率限制，核实极性、负载及读回；显示范围不等于输出保护。 | TEX07 114-120 |
| R17 | ISEG VSET/VMON 和多个互不一致的 CAEN 配置函数没有绑定已确认的驱动/API。 | 先选定模块、机箱/控制器、固件和传输；按准确源码核实注册函数和参数，再用仿真器验证。 | TEX07 148-154 |
| R18 | 新版表格用后继或代表产品替换原型号并保留 Ready 状态，例如用 HiPace700 替代 TMH/TMU、ACP40 替代 Alcatel/Adixen。 | 在核实名牌/照片前保持型号未知；替代产品另建兼容和采购记录，不能继承原设施状态。 | TEX02 53-59 |
| R19 | 顺序控制草图缺少完整 SNL 状态集结构和变量声明，加载名与程序名也不一致。 | 仅标为伪代码；实现含声明 PV、确认、超时和取消测试的有限顺序器，默认关闭自动电源循环。 | TEX08 115-121 |
| R20 | 湿度比例5和偏移-20假定输入已是mA，且把20mA换算为80%而非100%；例子实际还连接了未校准原始寄存器。 | 先按准确端子把原始值/状态转换为有效 mA，再计算 RH=(I_mA-4)*100/16=6.25*I_mA-25，单独验证欠量程和断线。 | TEX05 196-202 |
| R21 | 紧急停机、高压许可和市电远程切换被描述为普通 EPICS/继电器步骤，没有完整额定硬件设计。 | EPICS 监督操作请求；安全功能另需设计并验证的硬件/PLC 链、额定元件、故障状态及操作验收。 | TEX08 109-115 |

## 实际服务器源码提供的信息

服务器 README 是 GitLab 模板，不是可工作的安装手册。代表性 WAGO 源使用 `drvAsynIPPortConfigure → modbusInterposeConfig → drvModbusAsynConfigure`，然后加载模板及 `iocInit`。这些映射可供检查，但包含旧实验室地址、共享外部路径及启动值文件，不得带入新操作配置。

一个选定节点在不同源中分别读取 14 和 18 个模拟字。这是整合差异，不能证明任何一个实物映射。旧 `dataType=0` 需按准确 modbus 版本解释，因为枚举曾变化。输出过程映像读回是软件/设备寄存器回显，不是电压表、阀位开关或束流测量。

## 从零开始的安装关卡

### 0. 确定构建目标

把已验收 Python 模拟运行时与传统 EPICS Base/asyn/modbus/StreamDevice IOC 分开。记录系统、CPU 架构、编译器、标签及源哈希。Apple Silicon 的 `EPICS_HOST_ARCH` 应来自所选 Base 构建，不能复制旧 PDF 中的 darwin-x86 路径。未来 Linux 调试主机需独立验证。

### 1. 构建一条锁定的依赖链

选定完整 EPICS Base 发布源码，先构建并运行其测试。然后单独构建 asyn，并为 modbus、StreamDevice 设置明确 `configure/RELEASE` 或受支持本地覆盖路径。仅加入实际需要的可选模块，例如 calc、autosave、seq。保留构建日志及准确配置；只执行 make 不能证明 IOC 已注册所需驱动。

### 2. 先构建隔离只读 IOC

从选定 Base 模板生成 IOC；添加正确 DBD、驱动注册及库。设置新的训练 PV 前缀和 localhost 发现。传输仅连接本地假服务，移除所有实物写出/输出启动文件。确认数据库加载没有未知字段或命令错误，并由客户端读取身份、状态、时间戳和已知输入。

### 3. 验证正常与故障回复

记录正常、格式错误、状态错误、断连、过期、延迟和错误通道报文；证明有限超时及命令身份，旧延迟回复不得确认新请求。每个实物连接只有一个串行所有者。确认停止优先和重启/重连不自动重放；不可把保留的旧正常数值作为当前许可。

### 4. 批准一个低能实物配置

填写型号、供电、端子顺序及接线表。断电接线，连接前检查并测量。首先调试一个已知输入和模拟低能输出；先只读网络访问，再允许写入。新实物配置在独立核实前保持禁用，不能替代模拟默认模式。

### 5. 保存验收和回退记录

保存配置/源码哈希、测量的原始值和工程值、质量/错误转换、命令/确认/独立反馈、停止/重启结果、操作人/日期、参考仪器及容差。只读重开并验证清单。保留旧正常配置，故障时显式禁用输出，不自动循环设备电源。

## WAGO 节点与连接工作表

```text
EPICS client -> isolated IOC -> one serialized transport owner
                                  |
                    Ethernet Modbus head station
                                  |
       verified ordered I/O terminals + required field feeds + end module
                                  |
                low-energy fixture first; physical acceptance later
```

这是概念连接路径，不是带端子号的接线图。准确头站、模块顺序、后缀及电源触点连续性尚未知。`750-602` 配送外部 24V 现场电源，不从市电产生24V。系统与现场电源均需预算，不能把猜测通道数相加形成未来映射。

| 连接 | 所需检查 | 首次验收 |
|---|---|---|
| 主机至头站 | 隔离测试以太网；本地配置准确头站地址；确认单元号和功能码 | read known input only; no output port initially |
| 系统24V馈电 | 外部稳压电源接实际耦合器标注24V/0V；按手册确定熔断保护及电流预算 | voltage/polarity/continuity measured before node start |
| 现场24V馈电 | 750-602候选为独立现场电源触点域；位置及下游连续性必须匹配实际节点 | field supply isolated/expected; no bus-power assumption |
| 电压传感器至AI | 信号接选定电压AI；参考/公共端和屏蔽按准确模块与传感器文档 | inject0/5/10V within ratings; verify channel/raw/status/scale |
| 电流变送器至AI | 选择回路供电/有源变送器和源/汇兼容端子；明确回路电源 | known4/12/20mA plus open/under-range quality tests |
| RTD至RTD端子 | 准确Pt100/Pt1000及二/三线匹配模块后缀；按实际图纸使用+R/-R/RL标签 | known reference resistor/temperature; signed decoding and openwire status |
| AO至模拟负载 | AO信号/公共端接额定范围内高阻DMM/模拟负载；最初不用真实磁铁/高压 | 0/low/midscale thenSTOP,disconnect,restart and no replay |
| DO至指示器/模拟线圈 | 额定低能负载；按DO规格设计驱动、极性、熔断及抑制；需要实际状态时加独立DI反馈 | OFF/ON/STOP; coil voltage/contact state measured independently |
| 串口仪器至网关 | 按准确型号确定RS232或RS485、电缆引脚/DTE-DCE/隔离、波特率/校验/流控/终止符 | captured identity/queryreply,timeout,malformed,latebytes,reconnect |
| 高压/真空许可链 | 厂商额定硬互锁和独立审查链；本交付只含EPICS状态/请求 | operator hardware acceptance required before energizing |

用 `CONNECTION_WORKSHEET.csv` 作为可编辑调试表。每个 UNVERIFIED 项须按实际设备解决。准确接线图需绑定完整订货号、手册版本及操作批准，不能从代表型号复制。

## 采购要求与候选零件

先清点已购零件。下表是要求清单，不是采购订单，也不宣称这些零件已拥有。数量是入门/架构依据，完整实验室 BOM 取决于核实通道、负载和接口。未推断价格、库存、交货日期或区域代理资格。

| 用途 | 候选 | 要求 | 证据 |
|---|---|---|---|
| head_station | WAGO 750-352 | 编写资料中的以太网 Modbus 耦合器；完整订货号和固件未知 | existing_identity_first |
| field_feed | WAGO 750-602 / suffix to verify | 本地正式手册为外部供电的 24V 现场配电模块，并非 AC/DC 电源转换器 | candidate_with_local_manual |
| end_module | WAGO 750-600 | 资料中的终端模块；确认完整产品和兼容性 | candidate_only |
| voltage_ai | WAGO 750-468 | 四通道单端 0..10V；仅用于兼容电压输出传感器 | official_title_verified |
| digital_do | WAGO 750-501 | 资料写两通道 24V0.5A；核对后缀、电流/浪涌、现场电源和抑制 | candidate_only |
| voltage_ao | WAGO 750-559 | 资料写四通道 0..10V；确认负载、公共端及原始编码，不得直接连接高压 | candidate_only |
| rtd_ai | WAGO 750-461 / exact suffix | 基本型 Pt100 与 /000-003 Pt1000 不同，状态和过程映像后缀很重要 | candidate_with_local_manual |
| current_ai | WAGO 750-455 | 资料写 4..20mA；核对源/汇、现场供电及传感器隔离 | candidate_only |
| other_analogue | WAGO 750-459; 750-496 | 其他电压/电流候选，不能假定与 468/455 等同 | unverified_candidate |
| thermocouple | WAGO 750-476/477 as claimed | 资料宣称的热电偶型号未独立核实；传感器类型需匹配另行确认的端子 | unverified_candidate |
| relay | WAGO 750-517 | 官方标题 AC250V1A 无源转换触点，并非资料中的16A；未批准市电搭建 | official_title_verified |
| pluggable_relay | WAGO 788/789 generic series | 完整型号、线圈、触点类别和浪涌额定值未确定 | unverified_candidate |
| diagnostics | WAGO WAGO-I/O-CHECK plus compatible cable | 本地旧资料759-302及750-923USB电缆仅供参考；确认当前授权和兼容性 | licence_and_model_confirmation_required |
| dc_supply | approved supplier regulated24VDC SELV/PELV, rating to calculate | 计算头站、系统、现场、线圈总电流及启动、熔断保护；未确认已有电源型号 | specification_required |
| passives | chosen supplier DIN35rail, end stops, terminals, fuses, labels, screened cable | 确认线径、环境、外壳、保护接地及模拟屏蔽计划 | specification_required |
| test_load | chosen supplier current-limited source, DMM, low-energy dummy load | 选择量程和可追溯参考，首次负载不用真实阀门、高压或磁铁 | specification_required |
| serial_gateway | MOXA or qualified alternative exact NPort/model unknown | 服务器路径表明串口转TCP功能，但不能证明已购网关和引脚 | existing_identity_first |
| vacuum_instrument | Edwards/Pfeiffer/Agilent/VACOM exact pump/controller/gauge separate | 先确定法兰、前级、控制器、量程及通信，勿直接购买表列后继型号 | existing_identity_first |
| measurement | Keithley/Tektronix 2400/2450/2657A/6487/6517B are separate candidates | 匹配通道、电流下限、偏压/功率、命令语言及实际串口/GPIB/以太网接口 | existing_identity_first |
| hv_system | iseg/WIENER/CAEN crate+controller+module exact BOM unknown | 明确通道数、极性、电压/电流、纹波、斜率、接头、互锁及控制器/协议授权 | engineering_specification_required |

完整 WAGO 节点询价需附：准确耦合器/控制器、固件、端子顺序和后缀、每路信号类型/量程、电气负载、系统/现场电流预算、隔离/公共端/屏蔽、诊断授权/电缆、外壳及备件。请供应商确认准确订单的过程映像文档。

高压询价须分别确认机箱、控制器与模块兼容性：通道、极性、电压/电流/功率、纹波、斜率、接头/电缆、硬互锁、SNMP/CAN/以太网能力及软件授权。仅 EHS/MPOD/CAEN 家族名称不够。真空询价还需泵/控制器/规管身份、法兰、前级、压力量程及正式通信协议。

## 已检查的正式来源

这些检查只支持列明事实，不等于验证所有旧采购链接或证明可订货。
- [wago468](https://www.wago.com/us/controllers-bus-couplers-i-o/4-channel-analog-input/p/750-468) — 4-channel 0..10 VDC single-ended voltage input, not RTD; 2026-10-25.
- [wago517](https://www.wago.com/global/i-o-systems/2-channel-relay-output/p/750-517) — 2-channel potential-free changeover relay; AC250 V, 1 A, not 16 A; 2026-10-25.
- [modbus_driver](https://epics-modbus.readthedocs.io/en/latest/creating_driver.html) — Separate asyn transport, modbusInterposeConfig, then drvModbusAsynConfigure; data-type enums changed across R3-0/R3-1; 2026-10-25.
- [modbus_records](https://epics-modbus.readthedocs.io/en/latest/device_support.html) — asyn links use @asyn/@asynMask; offsets depend on register/bit function; 2026-10-25.
- [stream_protocol](https://paulscherrerinstitute.github.io/StreamDevice/protocol.html) — out sends; in parses; no extra command; protocol and bus are distinct; 2026-10-25.
- [stream_setup](https://paulscherrerinstitute.github.io/StreamDevice/setup.html) — asyn separately built and linked; configure stream protocol path and bus; release compatibility needs testing; 2026-10-25.
- [calc_record](https://docs.epics-controls.org/projects/base/en/latest/calcRecord.html) — calc computes VAL, no output-link field OUT; 2026-10-25.
- [bo_record](https://docs.epics-controls.org/projects/base/en/latest/boRecord.html) — bo uses OUT and DOL/OMSL; HIGH is timed return to zero, not debounce; 2026-10-25.
- [ao_record](https://docs.epics-controls.org/projects/base/en/latest/aoRecord.html) — DRVH/DRVL enforce drive limits; HOPR/LOPR are not equivalent drive limits; 2026-10-25.

本次访问官方750-352基础产品URL返回410。请向 WAGO 确认当前完整订货号，不能把此链接标为已验证采购地址。本地厂商 PDF 保留各自版本日期。

## 本地源登记

下列路径相对于指定 WAGO 资料目录，ID 与上文对应。完整 SHA-256 及阅读页/行范围见 `SOURCE_REGISTER.csv` 和 `IGISOL_REFERENCE_AUDIT.json`。未包含旧端点或凭据。

| ID | 来源 |
|---|---|
| TEX01 | 1epics-control-IGISOL-manual/1control matrix for igisol.tex |
| TEX02 | 1epics-control-IGISOL-manual/Documentation of IGISOL-Like Laboratory Control System Components.tex |
| TEX03 | 1epics-control-IGISOL-manual/Detailed EPICS Integration Guide for IGISOL-Like Laboratory Control Systems.tex |
| TEX04 | 1epics-control-IGISOL-manual/Advanced EPICS and Wago Integration for Comprehensive Laboratory Control.tex |
| TEX05 | 1epics-control-IGISOL-manual/Practical EPICS IOC Examples for IGISOL-Like Laboratory Control Systems.tex |
| TEX06 | 1epics-control-IGISOL-manual/Beginner-Friendly EPICS IOC Examples for IGISOL-Like Laboratory Control Systems .tex |
| TEX07 | 1epics-control-IGISOL-manual/Beginner-Friendly EPICS Integration for Keithley Instruments and High Voltage Modules.tex |
| TEX08 | 1epics-control-IGISOL-manual/Procurement Guide and Advanced Power Control- WienerISEG MPOD.tex |
| PDF01 | Wago-all/0900766b813d2a3a.pdf |
| PDF02 | Wago-all/0900766b813d2a14.pdf |
| PDF03 | Wago-all/0900766b813d2a14-2.pdf |
| PDF04 | Wago-all/0900766b813d2a14-3.pdf |
| PDF05 | Wago-all/0900766b8111d237.pdf |
| PDF06 | Wago-all/0900766b813fcbdf.pdf |
| PDF07 | Wago-all/WAGO-I:O-CHECK 2.pdf |
| PDF08 | Wago-all/m912400e.pdf |
| PDF09 | Wago-all/m07500602-xxxxxxxx-0en.pdf |
| PDF10 | Wago-all/m075xxxxx-xxxxxxxx-0en-2.pdf |
| PDF11 | Wago-all/epics-modbus-readthedocs-io-en-latest.pdf |
| PDF12 | Wago-all/epics-modbus-readthedocs-io-en-latest copy.pdf |
| PDF13 | Wago-all/Modbus_Messaging_Implementation_Guide_V1_0b.pdf |
| PDF14 | Wago-all/Modbus_over_serial_line_V1_02.pdf |
| PDF15 | Wago-all/good/Wago Connections manuals.pdf |
| PDF16 | Wago-all/good/EPICS to WAGO PLC using Ethernet MODBUS2.pdf |
| PDF17 | Wago-all/good/EPICS Control Systems classes lectures2.pdf |
| PDF18 | 1epics-control-IGISOL-manual/AsynRecordControl.pdf |
| PDF19 | 1epics-control-IGISOL-manual/asynDriver.pdf |
| PDF20 | 1epics-control-IGISOL-manual/Creating an IOC Application — EPICS Documentation.pdf |
| SERVER01 | epics-servers-main/README.md |
| SERVER02 | epics-servers-main/wago_collinear/st_collinear.cmd |
| SERVER03 | epics-servers-main/wago_cooler/st_cooler.cmd |
| SERVER04 | epics-servers-main/wago_frontend/pressure.substitutions |
| SERVER05 | epics-servers-main/mrtof_pressure/moxa-mrtof-pressure.proto |
| SERVER06 | epics-servers-main/mrtof_pressure/moxa-mrtof-pressure.db |

## 已完成与剩余

已完成：有源哈希的审查、21项确认的修正要求、20行采购/规格候选、10项连接要求、双语安装关卡及可编辑接线表。已有模拟器和新服务器审查测试结果各自保留独立证据。

剩余：准确已购型号、端子顺序、电气机械设计、传统 IOC 依赖构建、真实传输/设备测试、校准测量、批准的安全设计及操作验收。这些文档本身不代表未来全部实验室集成完成。
