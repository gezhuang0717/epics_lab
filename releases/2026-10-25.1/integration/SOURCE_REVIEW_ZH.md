# 全部服务器源码审查与未来集成发现

2026年10月25日。本文件记录有边界的完整源码清单与离线宏展开检查，不代表旧硬件服务器已可运行。

## 如何使用本审查

先使用现有模拟器及安装手册。再从下表12个系列中选择一个未来适配器。确认设备铭牌和接线配置，修复其依赖，随后依次完成协议样例、局域 IOC/客户端和操作人员见证的实物测试。

JSON/CSV 保留哈希、行号、原文件名、安全命名映射、宏、记录字段、Modbus 映像与依赖闭合；生产 PV 名称和端点已脱敏。原始资料及两个恢复来源均只读。

## 检查范围与证据

共157个普通文件、1479054字节、12个系列；静态扫描器读取全部156个文本文件，6个Python文件仅做AST解析而未导入。352个记录定义、574个替换行、81个Modbus映像声明及36个传输声明含备份和替代快照；它们是源码计数，不是在线设备/PV数量。

使用官方EPICS msi检查全部22个替换文件和88个模板块。原始检出：5个完整文件可展开（其中1个为空），17个受阻；28个块展开550个记录。加入哈希绑定的IGISOL恢复候选后：19个完整文件可展开、3个受阻；85个块展开2785个记录。剩余3块需要外部asynRecord.db。msi只验证宏展开；没有启动IOC、加载数据库或连接设备。

恢复的19个全局模板与选定兄弟副本逐字节一致，不代表整树相同。原157文件比较和5个HPRF候选文件见SERVER_REUSE_PROVENANCE.json。

| 系列 | 文件 | 记录定义 | 替换行 | Modbus声明 | 接口/未来所有者 |
|---|---:|---:|---:|---:|---|
| `mrtof_pressure` | 4 | 1 | 0 | 0 | TCP serial server -> RS232 VACOM binary frame/ASCII payload; `vacom_pressure` |
| `spigrf` | 3 | 22 | 1 | 0 | VXI-11 Ethernet; `rf_generator` |
| `teslameter` | 3 | 0 | 0 | 0 | RS232 VISA ASRL, separate TCPIP VISA candidate; `rbd_picoammeter + unverified_teslameter` |
| `traprf` | 10 | 96 | 17 | 0 | VXI-11 Ethernet/GPIB; `rf_generator` |
| `wago_collinear` | 10 | 10 | 13 | 2 | Modbus TCP + Channel Access; `wago_process_io + steer_focus_bridge` |
| `wago_collinear_hammer` | 4 | 12 | 12 | 2 | Modbus TCP; `wago_process_io` |
| `wago_cooler` | 23 | 35 | 204 | 20 | Modbus TCP; `wago_process_io` |
| `wago_frontend` | 23 | 80 | 219 | 26 | Modbus TCP; `wago_process_io` |
| `wago_igisol_gas_recycling` | 3 | 1 | 3 | 2 | Modbus TCP; `wago_process_io` |
| `wago_mrtof` | 44 | 53 | 18 | 9 | Modbus TCP; `wago_process_io` |
| `wago_trap` | 22 | 28 | 44 | 20 | Modbus TCP; `wago_process_io` |
| `wago_vertical` | 7 | 14 | 43 | 0 | Modbus TCP candidate; map absent; `wago_process_io` |

## 逐系列路线与型号边界

### mrtof_pressure

通过以太网-RS232 桥读取 VACOM ATMIGRAF 100 压力.

依赖：EPICS Base, asyn, StreamDevice.

未来隔离前缀：`TRAIN:SIM:LEGACY:MRTOF_PRESSURE:`.

文件夹名称不能确定WAGO控制器/端子顺序或仪器准确型号。需要铭牌清单、匹配的厂家手册、连接器/引脚表、电源/逻辑电平及实测反馈；旧映像/限值不是未来批准接线。

### spigrf

通过外部 hprf 驱动和 VXI-11 控制 SPIG RF 发生器.

依赖：EPICS Base, asyn, vxi11, external hprf_driver/hprfIOC, missing envPaths-linux.

未来隔离前缀：`TRAIN:SIM:LEGACY:SPIGRF:`.

文件夹名称不能确定WAGO控制器/端子顺序或仪器准确型号。需要铭牌清单、匹配的厂家手册、连接器/引脚表、电源/逻辑电平及实测反馈；旧映像/限值不是未来批准接线。

### teslameter

RBD 微微安计 CA 服务及独立未确认的 VISA 特斯拉计探测脚本.

依赖：Python, pcaspy, numpy, PyVISA, working VISA backend.

未来隔离前缀：`TRAIN:SIM:LEGACY:TESLAMETER:`.

文件夹名称不能确定WAGO控制器/端子顺序或仪器准确型号。需要铭牌清单、匹配的厂家手册、连接器/引脚表、电源/逻辑电平及实测反馈；旧映像/限值不是未来批准接线。

### traprf

通过外部 hprf 驱动和 VXI-11/GPIB 控制离子阱 RF 发生器.

依赖：EPICS Base, asyn, vxi11, external hprf_driver/hprfIOC, ACE runtime in legacy launcher.

未来隔离前缀：`TRAIN:SIM:LEGACY:TRAPRF:`.

文件夹名称不能确定WAGO控制器/端子顺序或仪器准确型号。需要铭牌清单、匹配的厂家手册、连接器/引脚表、电源/逻辑电平及实测反馈；旧映像/限值不是未来批准接线。

### wago_collinear

共线束线模拟电源/压力及双向偏转聚焦 CA 桥接.

依赖：EPICS Base, asyn, modbus, global_wago_templates, pcaspy, CaChannel, epicsPV.

未来隔离前缀：`TRAIN:SIM:LEGACY:WAGO_COLLINEAR:`.

文件夹名称不能确定WAGO控制器/端子顺序或仪器准确型号。需要铭牌清单、匹配的厂家手册、连接器/引脚表、电源/逻辑电平及实测反馈；旧映像/限值不是未来批准接线。

### wago_collinear_hammer

接地锤、门禁和高压请求/联锁逻辑.

依赖：EPICS Base, asyn, modbus, global_wago_templates.

未来隔离前缀：`TRAIN:SIM:LEGACY:WAGO_COLLINEAR_HAMMER:`.

文件夹名称不能确定WAGO控制器/端子顺序或仪器准确型号。需要铭牌清单、匹配的厂家手册、连接器/引脚表、电源/逻辑电平及实测反馈；旧映像/限值不是未来批准接线。

### wago_cooler

RFQ 冷却器/平台 I/O、电源、压力和电流转换.

依赖：EPICS Base, asyn, modbus, global_wago_templates.

未来隔离前缀：`TRAIN:SIM:LEGACY:WAGO_COOLER:`.

文件夹名称不能确定WAGO控制器/端子顺序或仪器准确型号。需要铭牌清单、匹配的厂家手册、连接器/引脚表、电源/逻辑电平及实测反馈；旧映像/限值不是未来批准接线。

### wago_frontend

前端/SPIG/过渡腔/切换束线真空、电源和联锁逻辑.

依赖：EPICS Base, asyn, modbus, global_wago_templates.

未来隔离前缀：`TRAIN:SIM:LEGACY:WAGO_FRONTEND:`.

文件夹名称不能确定WAGO控制器/端子顺序或仪器准确型号。需要铭牌清单、匹配的厂家手册、连接器/引脚表、电源/逻辑电平及实测反馈；旧映像/限值不是未来批准接线。

### wago_igisol_gas_recycling

依据排风/鼓风机状态允许气体回收.

依赖：EPICS Base, asyn, modbus, global_wago_templates.

未来隔离前缀：`TRAIN:SIM:LEGACY:WAGO_IGISOL_GAS_RECYCLING:`.

文件夹名称不能确定WAGO控制器/端子顺序或仪器准确型号。需要铭牌清单、匹配的厂家手册、连接器/引脚表、电源/逻辑电平及实测反馈；旧映像/限值不是未来批准接线。

### wago_mrtof

WAGO MR-TOF I/O、Spellman 模拟控制、温度和继电器选择.

依赖：EPICS Base, asyn, modbus.

未来隔离前缀：`TRAIN:SIM:LEGACY:WAGO_MRTOF:`.

文件夹名称不能确定WAGO控制器/端子顺序或仪器准确型号。需要铭牌清单、匹配的厂家手册、连接器/引脚表、电源/逻辑电平及实测反馈；旧映像/限值不是未来批准接线。

### wago_trap

离子阱/平台/引出 I/O、偏转和弯转计算.

依赖：EPICS Base, asyn, modbus, global_wago_templates.

未来隔离前缀：`TRAIN:SIM:LEGACY:WAGO_TRAP:`.

文件夹名称不能确定WAGO控制器/端子顺序或仪器准确型号。需要铭牌清单、匹配的厂家手册、连接器/引脚表、电源/逻辑电平及实测反馈；旧映像/限值不是未来批准接线。

### wago_vertical

离线/垂直束线电源和真空定义；缺少启动脚本.

依赖：EPICS Base, asyn, modbus, global_wago_templates, missing startup/process map.

未来隔离前缀：`TRAIN:SIM:LEGACY:WAGO_VERTICAL:`.

文件夹名称不能确定WAGO控制器/端子顺序或仪器准确型号。需要铭牌清单、匹配的厂家手册、连接器/引脚表、电源/逻辑电平及实测反馈；旧映像/限值不是未来批准接线。

## 必要源码修复与回归场景

### R01 依赖闭合和版本

`all .cmd / substitutions`

从已记录哈希的 IGISOL 候选来源恢复全局模板，再提供兼容的 Base/asyn/modbus/StreamDevice/HPRF 构建；可恢复的引用并不等于原实验室安装版本。

### R02 命名空间、端点和资源所有权

`all .cmd / .db / .py`

在新配置中替换实验室端点和生产 PV 名称；每个实物连接只能有一个所有者。八组端点哈希跨越多个系列（含历史版本），不能把旧 IOC 全部同时启动。

### R03 启动处理和命令重放

`wago_mrtof/db/bo_bit.template:7; global templates`

PINI YES/1/RUNNING 与初始化 fanout 可能处理输出或恢复设定/开关值；恢复的 bo_bit 模板还每0.1秒扫描输出。需只读启动、明确使能且不重放输出，并分别测试重启与重连。

### R04 不得直接继承联锁旁路作为安全决策

`recovered spellman_MPS_series_io_with_interlocks.template:64-147`

旧模板含低设定值阈值分支和 1200 秒临时联锁旁路。仅作为已审阅的历史逻辑保存；未来实物配置需要独立批准的硬接线保护和策略。

### R05 核实实际过程映像

`all drvModbusAsynConfigure declarations`

功能码 2/4 读、5/6 写、长度、符号、掩码及 512/256 偏移均只是源代码设定。连接前核实 WAGO 控制器、模块顺序、端子宽度与电气范围。

### R06 分离设备校准

`wago_mrtof/db/WAGO_analog_IO.template:35; mrtof.substitutions:4-12`

被多个通道实例化的模板含硬编码修正；需逐设备重建校准、极性、单位及测量证据，不可把一台电源的修正套到所有通道。

### R07 补齐并协调启动文件

`wago_frontend/st_frontend.cmd:46; wago_vertical`

前端对已注释掉的传输端口调用 modbusInterposeConfig；垂直束线缺少启动脚本。须明确修复并选择当前文件而非备份，才能声明原生 IOC 可用。

### R08 消除导入时设备探测/打开

`teslameter/teslaing.py:4-8; picoammeter.py:24`

teslaing.py 导入即枚举 VISA 并打开 TCPIP 资源；picoammeter.py 导入即创建 VISA 管理器。连接应延迟到明确的构造/启动流程，并有界地清理。

### R09 RBD 解析和事务错误

`teslameter/picoammeter.py:44-114`

构造器会写滤波/量程/间隔默认值；识别假定回复非空，采样假定字段数、数值和 SI 前缀有效。需严格型号/回复/单位校验、有界超时和无效数据质量，同时保留合法负电流。

### R10 对齐可写 PV 与工作线程生命周期

`teslameter/pcaspy_picoammeter.py:14-89`

实际只声明 Current 和 Filter；Range/Interval 有映射但未声明，RESET/TEST/ACKNOWLEDGE 队列类型未处理。写入无明确成功返回，广泛异常隐藏失败，读取缺错误路径，清理可能引用未创建的 driver；需串行化、边界、错误状态和可靠关闭。

### R11 偏转/聚焦初始化与竞态

`wago_collinear/steer_focus/steer_focus_EPICS_functionality.py`

初始化写 CA 值，递归重连可能累积调用栈，回调与轮询存在竞态，双极板更新并非原子事务。需分离纯正/逆变换、数值校验、确认与明确的串行输出；重连不能自动切换极性继电器。

### R12 VACOM 帧、CRC 与超时

`mrtof_pressure/moxa-mrtof-pressure.proto:6-18; PDFpp23-27`

源代码用 24 字节 VACOM 帧请求 ASCII mbar 数据，%f 本身合理。需校验完整长度、ACK/NAK、命令、有限数值与 CRC16(0xA001，初值0xFFFF)。300ms 回复限制短于手册的500ms 上限；需测试分片、损坏、超时与重同步。

### R13 RF 型号能力与识别解析

`recovered labctl/epics_patches/hprf/hprf_driver.cpp:441-481,595-637`

补丁候选识别 33120A/33210A/33220A/33250A/33520B。对33120A，query_output 假定开，set_output 不发送 OFF 就返回成功；char model[10] 配 sscanf 宽度10 也没有给10字符标识符留终止符位置。构建或接实物前需在工作副本中检查修复并逐型号测试。

### R14 重复报警字段与可接受短行

`12 record definitions listed in SERVER_SOURCE_INVENTORY.json`

十二个记录重复 HSV 或 ZSV。37 个短替换行省略尾部 SCAN 列，而恢复的 bo_bit 模板不使用该宏，官方宏展开成功。msi 也支持逗号/空白分隔，包括垂直束线相邻引号值。这些可接受格式不是语法故障；需核实报警字段，并在所选模板更换时重新检查宏契约。

### R15 源码许可与发布

`README.md; recovered templates and HPRF headers`

仓库 README 是默认模板，没有实际许可授权。已检查的恢复驱动有作者信息但无许可声明。原始/受许可资料及私有展开结果保留本地；经许可和来源审查后再发布独立编写的接口。

## 所附VACOM手册的只读协议事实

所附32页、2012年7月手册标识ATMI100 / ATMIGRAF100及ATMION真空计。印刷第9页（PDF第11页）：RS232、19200baud、8N1。印刷第12页（PDF第14页）：9针母座、屏蔽直通串口延长线；须以实际采购设备核对连接器图。印刷第21-25页（PDF第23-27页）：24字节帧、16字节载荷、多字节小端数据及CRC16多项式0xA001/初值0xFFFF。压力字符串读取使用命令0x20/子命令0x10。未发送固件、校准、除气或设定点命令；厂家原PDF留在原文件夹。

## 重现与审阅输出

```sh
cd /Volumes/PSSD/codex/epics/releases/2026-10-25.1
../../runtime/py312/bin/python -B integration/tools/audit_servers.py
../../runtime/py312/bin/python -B integration/tools/check_sources.py
../../runtime/py312/bin/python -B integration/tools/review_reuse.py
```

源码比较使用本地IGISOL恢复树，msi使用现有EPICS Base7.0.5程序；路径不同可传入--msi/--recover-from。不要把这些原始启动脚本加入自动启动服务。

| 输出 | 用途 |
|---|---|
| [SERVER_SOURCE_INVENTORY.json](SERVER_SOURCE_INVENTORY.json) | 全部文件/系列/记录/实例/端口/映像/依赖 |
| [SOURCE_REPAIRS.json](SOURCE_REPAIRS.json) | 15项双语修复与调试关口 |
| [PYTHON_PV_SCHEMA.json](PYTHON_PV_SCHEMA.json) | 实际2个RBD声明及5个偏转聚焦软PV |
| [SERVER_REUSE_PROVENANCE.json](SERVER_REUSE_PROVENANCE.json) | 哈希、比较与恢复候选 |
| [SERVER_OWNERSHIP_CONFLICTS.json](SERVER_OWNERSHIP_CONFLICTS.json) | 共享端点哈希组 |
| [Macro baseline](evidence/SOURCE_MACRO_CHECK.json) / [recovered candidates](evidence/SOURCE_MACRO_RECOVERY_CHECK.json) | 官方离线展开收据 |

未执行：原生设备支持构建、实际协议交换及实物测试。风险：未确认的型号/接线、旧启动写入/旁路逻辑、未知源码许可及RF不支持的输出关闭行为仍是实物调试阻挡项。
