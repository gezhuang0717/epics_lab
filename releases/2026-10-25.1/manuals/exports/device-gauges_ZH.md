# 压力规管、控制器、电缆及有效测量

手册版2026-10-25.1。先完成可用模拟练习，已有准确设备及实物验收仍未核实。

## 区分压力传感器、控制器和EPICS

规管感知物理量，控制器可能供电/识别并显示压力，IOC传输值/状态，GUI展示。有些有源规自带模拟/数字输出，另一些探头需要兼容控制器，须同时识别探头与控制器，不能仅看显示品牌。

## 第一个可运行练习：准确控件

这是已可用、通过本机Channel Access运行的软件练习，不是实物WAGO/iseg/阀/规管/MFC驱动。先学习请求→ACK→趋势→保存流程，再开始接线。

1. 打开版本目录的`Start_Lab_Controls.command`，打开窗口不会启动IOC。

2. 选择 **真空与气体** 及 **V1 · 抽真空**。

3. 点击 **Start simulation / 开始模拟**，等待连接且来源新鲜GOOD，再点 **Enable outputs / 启用输出**。

4. 点击 **Apply preset / 应用预设**，设置为：泵开启、阀关闭、流量0、漏气0。

5. 新模型从0.001mbar开始，5秒后约7.73e-6mbar。

6. 点击 **Save my run / 保存本次**，再点 **Open my result / 打开结果**，把真实显示的结果路径记入实验记录。

7. 完成后点 **STOP outputs / 停止输出 → Stop simulation / 结束模拟**，用 **Reopen saved run / 重开记录** 只读查看，不重放请求。

故障练习：选择 **Freeze sample / 冻结采样 → Apply fault / 应用故障**，观察STALE；选择 **Normal / 正常 → Apply fault**，等待新数据后再次显式使能。重连从不自动使能。故障运行单独保存，比较质量和时间戳，不能仅比较数值。

## 代表性官方商品和文档

按列明有限范围于2026年10月25日检查。这些是比较/询价候选，不是已知已有型号或保证替代品。芬兰/中国报价须列完整货号、附件、协议/软件授权、交期、本地支持及商务条款，预算和数量仍未知。

| 候选 | 核实范围 | 官方链接 |
|---|---|---|
| INFICON TPG361/TPG362 controller family | 读数取决于规管，有串口/USB/以太网及模拟输出；连接器和协议取决于版本，参考正式手册IG3500BEN2016-07。 | [product](https://www.inficon.com/en/products/vacuum-gauge-and-controller/tpg36x) · [manual/reference](https://www.inficon.com/media/10089/download/Operating-Manual-TPG36x.pdf?inline=true&language=en&v=1) |

[WAGO/iseg/MPOD供应商清单和询价表](<purchasing_ZH.md>)

## 选择信号路径

| 路径 | 所需条件 | 含义 |
|---|---|---|
| Analogvoltage | 探头/控制器输出匹配AI范围/参考 | 电压及核实压力传递/状态 |
| 4..20mA | 准确变送器、源/汇、回路及隔离 | 电流及校准压力/故障 |
| RS232/RS485 | 准确协议、电缆、波特率、地址、终止 | 完整报文/状态，不是通用PR1浮点 |
| Ethernet/USB | 支持服务/驱动、端口和所有权 | 传输可用不等于规管身份 |

## 机械及电气连接

确认法兰/密封、量程、气体/材料、安装、清洁及控制器供电限制。气体依赖Pirani/电离规与电容规不共用通用校准。正确规管/状态逻辑批准前，不用通用压力阈值启泵或使能HV。

使用原装兼容探头电缆，可能同时带供电、测量、识别和控制，不可换普通串口/以太网线。控制器传感口、模拟/控制口、继电器、RS485、USB和以太网各不相同；代表TPG手册的连接器名称仅在版本匹配后用于选线。

模拟AI记录信号/公共端/屏蔽、负载及共模，RS485记录真实D+/D-或A/B定义而非假定名称极性，并含参考/屏蔽和端接。USB供电/接地也可能改变隔离。

## 压力单位、对数及有效状态

明确传感器和显示单位：1mbar=100Pa，1Pa=0.01mbar。无单位原始值、0V、探头OFF、欠量程、过量程及通信失败不是同一压力值；来源时间戳不变时，稳定旧数字也过期。

许多模拟真空信号是对数或分段，必须使用准确传递及错误范围，不能把0..10V线性当压力。纯数学夹具例：定义P=10^-3*10^((U-1)/1)mbar，U以V计；1V得10^-3mbar，3V得0.1mbar。这是刻意教学函数，不是TPG/规管校准。

保留原始电压/电流、设备状态、气体/比例、计算压力、质量、来源UTC及年龄，拒绝非有限/越界值。故障后保留旧正常压力不得继续许可阀或HV。

## IP地址及通信层

下列地址是虚构隔离教学台，并非用户网络。练习使用独立以太网适配器/交换机，断开办公/实验控制LAN。不能把这些地址直接应用于已有实验室；核实设备身份及空闲本地子网后才分配真实地址。

| 角色 | 仅示例 | 掩码 |
|---|---|---|
| Host / 主机 | 192.168.50.10 | 255.255.255.0 |
| WAGO example / 示例 | 192.168.50.20 | 255.255.255.0 |
| iseg controller example / 示例 | 192.168.50.30 | 255.255.255.0 |
| Gauge bridge example / 规管桥示例 | 192.168.50.40 | 255.255.255.0 |
| Ethernet MFC option / 选装MFC | 192.168.50.50 | 255.255.255.0 |

隔离示例中网关/DNS留空；纯串口设备没有IP。计算机带以太网也不会让USB或CAN自动拥有IP。识别设备后使用其支持的地址工具/网页配置，记录MAC、型号、固件、IP、掩码和所有者。链路灯或ping回复不能证明仪器协议和通道正确。

| 协议/服务 | 端口 | 含义 |
|---|---|---|
| Modbus TCP | 502/TCP | IOC至核实WAGO/过程设备 |
| Channel Access default | 5064 TCP/UDP;5065 beacons/repeater | 客户端至IOC，不是直接Modbus |
| Kit simulator | 6064/6065 loopback | 当前入门配置 |
| LAB/Studio simulator | 6074/6075 loopback | 当前lab_sim.json |
| NativeZERO1 | 6264/6265 loopback | 有限新编写检查，关闭所属进程 |
| SNMP default | 161/UDP | 仅选定控制器支持SNMP时 |
| SerialbridgeTCP | 按配置，无通用值 | 旧源码4001不是新默认 |

## 安装软件并核实边界

下列命令只运行新编写的软件检查和源处理，不执行导入服务器启动脚本，也不接触实物。当前版本目录运行，保留早期凭据。

```sh
cd /Volumes/PSSD/codex/epics/releases/2026-10-25.1
../../runtime/py312/bin/python -B -m epics_lab doctor
../../runtime/py312/bin/python -B integration/tools/validate_zero1.py
../../runtime/py312/bin/python -B integration/tools/preflight_servers.py
```

预期证据：原生ZERO1PASS覆盖禁用启动、显式使能、计算回显、原生ao限值、STOP、重启不重放、CSV重开及所属进程清理。12配置预检通过断连契约并明确拒绝实物I/O。22/22锁定asyn结果仅为数据库宏展开，均非实物设备通过。

[ZERO1 receipt](<../../integration/evidence/ZERO1_IOC_CHECK.json>) · [12 profile receipt](<../../integration/evidence/SERVER_PREFLIGHT.json>) · [Macro receipt](<../../integration/evidence/SOURCE_PINNED_ASYN_CHECK.json>)

[传统EPICS安装、锁定源码构建及首个IOC](<future-installation_ZH.md>)

## 先只读身份及一个完整回复

在控制器前面板记录探头身份、单位、状态、固件，输出/继电器动作保持禁用，只选正式支持协议。TPG式助记接口需完整命令、ACK或NAK、ENQ、回复，发PR1后读无条件浮点并非完整实现。指定VACOM ATMIGRAF源另为二进制报文，不同协议。

先隔离仿真器采集一条正常原始回复及一条正式状态错误，验证报文、通道、规定校验、压力/单位/状态及有限超时。每个连接唯一所有者，终端与IOC不能交错查询。身份测试不发除气、复位、去皮/偏移或探头激活命令。

[VACOM源特定指南](<server-mrtof_pressure_ZH.md>)

## 可编辑电缆及针脚工作表

按准确连接器配合面图填写，不能仅按线色接线。线侧视图可能与设备正面镜像。上电前记录两端及连续性；以下UNVERIFIED为有意保留，未识别实物不能继承某设备族针脚。

| 功能 | 起点连接器/针脚 | 终点连接器/针脚 | 信号/供电 | 证据/核实人 |
|---|---|---|---|---|
| Gaugeheadcable | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Controllersupply | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Analogpressure | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Analogcommon | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Shield | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| RS232TX/RX/reference | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| RS485pair/reference | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| USB | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Ethernet | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Setpointrelay | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |

[下载可编辑CSV](<../../integration/worksheets/device-gauges.csv>).

## 用独立参考点调试

模拟接口先断开过程控制并用已知电压/电流夹具。实物规按批准机械流程与合适可追溯参考比较，记录气体、压力/温度、参考不确定度及容差。大气点通过不代表高真空性能。

测试缺探头、无效状态、欠/过量程、单位改变、截断/错通道回复、冻结时间戳、拔线及控制器重启。探头OFF或预热时设备可能仍给数，状态和有效性须同时检查。只读适配器STOP按定义停止请求/记录，不一定关闭规管或泵，这些动作须单独正式命令。

## 测量验收及回退

下表是所选规管/控制器的实物验收表。运行前按准确设备定义数值容差及最长停止期限，软件ACK或寄存器回显不能填写独立测量列。

| 案例 | 所需证据 | 当前实物状态 |
|---|---|---|
| 身份 | 型号/后缀、序列号、固件、照片、手册版及批准范围 | 未核实 |
| 接线 | 两端连接器视图、针脚、极性、连续性、供电、隔离、驱动/负载 | 未核实 |
| 初态 | 输出非活动，显式使能前检查真实反馈 | 未运行 |
| 只读 | 身份/状态及已知参考，检查单位和质量 | 未运行 |
| 正常请求 | 仅一个已批准低能请求，比较独立反馈 | 未运行 |
| 故障 | 无效/过期/断连/部分回复/旧确认，禁止新的依赖请求 | 未运行 |
| STOP | 有限取消/停止经独立确认，明确报告未确认停止 | 未运行 |
| 重启 | 不自动使能或重放输出，文件只读重开 | 未运行 |
| 证据 | 原始数据、命令、质量/时间戳、源/配置哈希、操作人、日期和容差 | 未运行 |

不能删除失败尝试，也不能把模型测试改称实测。保留旧正常配置，仅修正相关工作副本，重测受影响案例并增加新的日期凭据。

## 整体系统概念图

以下可编辑概念图表示接口角色，不批准针脚、供电、压力或安全，实物接线以准确设备工作表为准。

![仅概念，实物连接未核实](<../../integration/diagrams/system-overview.svg>)

## 保存、重开及交接

记录真实结果目录、源/配置版本、请求、确认、实测反馈、单位、质量及来源UTC。Studio的Save/Open/Reopen可能位于图下，必要时滚动主内容。重开旧运行只读，不得写实物或重放输出，原始及失败凭据与新日期验收表一起保留。

## 来源及更新记录

Manual ID: `device-gauges`. [System catalogue](<../../integration/SYSTEM_MANUAL_CATALOGUE.json>) · [Product verification](<../../integration/SYSTEM_PRODUCTS.json>)

源哈希绑定当前模型/UI/配置、检查凭据及图。概念图、源审查、模拟、原生软IOC及实测分开记录，原14本集成指南保持不变。
