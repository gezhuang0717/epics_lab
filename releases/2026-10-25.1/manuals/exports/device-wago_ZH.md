# WAGO：从供电端子到实测I/O

手册版2026-10-25.1。先完成可用模拟练习，已有准确设备及实物验收仍未核实。

## 什么是WAGO节点

节点由头站、按顺序I/O端子、所需电源馈入和端站组成，头站把网络数据连接本地I/O总线。耦合器提供过程I/O，可编程PLC还可能运行自己的逻辑；允许IOC和PLC写同一通道前先确定输出所有权。

## 第一个可运行练习：准确控件

这是已可用、通过本机Channel Access运行的软件练习，不是实物WAGO/iseg/阀/规管/MFC驱动。先学习请求→ACK→趋势→保存流程，再开始接线。

1. 打开版本目录的`Start_Lab_Controls.command`，打开窗口不会启动IOC。

2. 选择 **直流电源与限流** 及 **S2 · 限流**。

3. 点击 **Start simulation / 开始模拟**，等待连接且来源新鲜GOOD，再点 **Enable outputs / 启用输出**。

4. 点击 **Apply preset / 应用预设**，设置为：请求12V、限流0.2A、负载10ohm、斜率5V/s。

5. 约2秒后模型达2V、0.2A、0.4W及CC，请求电压仍为12V。

6. 点击 **Save my run / 保存本次**，再点 **Open my result / 打开结果**，把真实显示的结果路径记入实验记录。

7. 完成后点 **STOP outputs / 停止输出 → Stop simulation / 结束模拟**，用 **Reopen saved run / 重开记录** 只读查看，不重放请求。

故障练习：选择 **Freeze sample / 冻结采样 → Apply fault / 应用故障**，观察STALE；选择 **Normal / 正常 → Apply fault**，等待新数据后再次显式使能。重连从不自动使能。故障运行单独保存，比较质量和时间戳，不能仅比较数值。

## 识别并选择端子

旧源提到750-352，当前官方清单的750-362只是候选，不是批准替代，须匹配真实头站和固件。入门候选含750-430DI、750-530DO、750-468电压AI、750-559AO，以及适合馈电/端站；订货前确认后缀、电流预算及模块支持。

750-468是单端电压输入，不是RTD。RTD/热电偶/电流端子须匹配传感器和准确变型。仅用选定型号支持的服务工具/网页，不沿用混合耦合器与其他PLC编程环境的旧说明。

## 电源域、电缆及负载预算

系统电源和现场电源分开画。有些端子不传递全部现场电源触点，数据总线连通不能证明下游线圈供电正确。按真实顺序和允许电流在需要处增加馈电。

预算计算例，不是选型规格：核实头站/系统0.20A，两路现场负载各0.10A，则连续总量0.40A，尚不含其他负载、损耗及启动/浪涌。电源还须满足厂商规则、瞬态和熔断配合；标5A电源不会让每个端子都可5A。

线径、剥线、端头、熔断、屏蔽与接地按准确图纸，DC公共端与保护地职责不同；随意短接公共端可能破坏所需隔离。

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

在macOS系统设置→网络或Linux网络设置查看选定适配器。仅配置隔离适配器，不改Wi-Fi或共享控制接口。macOS用`networksetup -listallhardwareports`列出适配器，Linux用`ip -br addr`查看地址。这些是诊断命令，不要求改生产网络。

```sh
# Only after assigning this example to an isolated bench:
ping -c 2 192.168.50.20
nc -vz -w 2 192.168.50.20 502
```

预期：核实台架节点可能回复ping并接受TCP502，部分设备禁用ping。超时只说明网络/服务诊断，不能据此随机试寄存器、复位固件或使能输出。本指南未执行任何实物网络命令。

## 建立真实过程映像

不能只按面板通道数推导地址。逐模块记录输入/输出字或位、可选状态/控制字节、对齐及特殊寄存器，逐块记录Modbus功能码、PDU起始地址、长度、数据类型、状态掩码和比例。有些文档显示40001，不等于驱动起始40001。

旧源有81条跨历史设备族映射声明，是旧配置证据，不是本节点批准地址。数值类型0需按所选驱动版本解释，输出映像读回只是回显，不是电压或阀位实测。

| 位置 | 真实模块/后缀 | 输入/输出宽度 | 功能码/起始/长度 | 状态/比例 |
|---|---|---|---|---|
| 1 | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| 2 | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| 3 | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| 4 | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| 5 | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| 6 | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |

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

## 按DI、DO、AI、AO顺序调试

DI：输出断开时仅接额定开关/触点回路，记录两态，逐路切换证明原始位对应真实端子。

DO：先额定指示器或模拟驱动，用电表/指示器验证启动OFF、显式使能、ON、OFF及STOP，感性负载检查单路/总电流和抑制。

AI：在批准输入类型内注入已知参考，零/中/高参考点记录原始/状态/工程值，单端通道须按要求公共参考及共模范围。

AO：断开真实电源，用独立DMM测批准低输出和中量程，停止/重启确认零/非活动。不能认为12位分辨率即原始字0..4095，模块可能另有数据/状态对齐。

之后才通过核实模拟接口连接外部仪器，含使能、监测及互锁语义；信号线不得破坏隔离或接入意外电源轨。

## 可编辑电缆及针脚工作表

按准确连接器配合面图填写，不能仅按线色接线。线侧视图可能与设备正面镜像。上电前记录两端及连续性；以下UNVERIFIED为有意保留，未识别实物不能继承某设备族针脚。

| 功能 | 起点连接器/针脚 | 终点连接器/针脚 | 信号/供电 | 证据/核实人 |
|---|---|---|---|---|
| System24V | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| System0V | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Field24V | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Field0V | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Protective bonding | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| DI channel | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| DO channel | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| AI signal/common | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| AO signal/common | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Shield | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Ethernet | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |

[下载可编辑CSV](<../../integration/worksheets/device-wago.csv>).

## 诊断错误或缺失数值

无链路：查所选适配器、电缆、电源和空闲IP。TCP502拒绝：查准确头站/服务，不是CA设置。协议超时：查单元号、功能码、块长及支持地址，不随机扫描。貌似合理但错误：先查原始字、状态位、符号、字序和比例再改校准。输出错：STOP并在过程负载断开下核实物理通道。

软件冻结、真实拔线、头站重启和IOC重启是不同测试，分别保存来源时间戳及质量。未知、无效、过期数据禁止依赖新请求，重连不得重新使能或恢复旧设定。

## 测量验收及回退

下表是WAGO的实物验收表。运行前按准确设备定义数值容差及最长停止期限，软件ACK或寄存器回显不能填写独立测量列。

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

![仅概念，实物连接未核实](<../../integration/diagrams/wago-bench.svg>)

## 保存、重开及交接

记录真实结果目录、源/配置版本、请求、确认、实测反馈、单位、质量及来源UTC。Studio的Save/Open/Reopen可能位于图下，必要时滚动主内容。重开旧运行只读，不得写实物或重放输出，原始及失败凭据与新日期验收表一起保留。

## 来源及更新记录

Manual ID: `device-wago`. [System catalogue](<../../integration/SYSTEM_MANUAL_CATALOGUE.json>) · [Product verification](<../../integration/SYSTEM_PRODUCTS.json>)

源哈希绑定当前模型/UI/配置、检查凭据及图。概念图、源审查、模拟、原生软IOC及实测分开记录，原14本集成指南保持不变。
