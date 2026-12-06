# 质量流量：从气体规格到实测控制

手册版2026-10-25.1。先完成可用模拟练习，已有准确设备及实物验收仍未核实。

## 控制的是什么

质量流量控制器MFC包含传感器和调节阀，其设定、报告流量、阀驱动、上下游压力及独立流量参考不同。质量流量计可能仅测量不执行，MFC调节阀不自动等同气密隔离或紧急切断阀。

## 第一个可运行练习：准确控件

这是已可用、通过本机Channel Access运行的软件练习，不是实物WAGO/iseg/阀/规管/MFC驱动。先学习请求→ACK→趋势→保存流程，再开始接线。

1. 打开版本目录的`Start_Lab_Controls.command`，打开窗口不会启动IOC。

2. 选择 **真空与气体** 及 **V3 · 通入气体**。

3. 点击 **Start simulation / 开始模拟**，等待连接且来源新鲜GOOD，再点 **Enable outputs / 启用输出**。

4. 点击 **Apply preset / 应用预设**，设置为：泵开启、阀开启、流量2sccm、漏气0。

5. 压力趋近0.002001mbar，关闭Gas valve并Apply controls后恢复。

6. 点击 **Save my run / 保存本次**，再点 **Open my result / 打开结果**，把真实显示的结果路径记入实验记录。

7. 完成后点 **STOP outputs / 停止输出 → Stop simulation / 结束模拟**，用 **Reopen saved run / 重开记录** 只读查看，不重放请求。

故障练习：选择 **Freeze sample / 冻结采样 → Apply fault / 应用故障**，观察STALE；选择 **Normal / 正常 → Apply fault**，等待新数据后再次显式使能。重连从不自动使能。故障运行单独保存，比较质量和时间戳，不能仅比较数值。

## 当前模拟器做什么、没有测什么

VACUUM的FLOW:CMD及FLOW:ACK是合成请求/确认，FLOW:ACK不是独立测量MFC流量。PRESSURE:RB来自编写的腔体模型，不能证明真实气路、校准、漏率或抽速。未来实物MFC适配器需独立测量FLOW、气体、参考条件、状态和质量。

## 代表性官方商品和文档

按列明有限范围于2026年10月25日检查。这些是比较/询价候选，不是已知已有型号或保证替代品。芬兰/中国报价须列完整货号、附件、协议/软件授权、交期、本地支持及商务条款，预算和数量仍未知。

| 候选 | 核实范围 | 官方链接 |
|---|---|---|
| Alicat Scientific MC series laminar differential-pressure mass flow controller | 测量质量/体积流量、压力及温度；须选择准确量程、阀、连接器及通信。2020-02-05Rev0手册描述模拟/串口所有权和代表8针MiniDIN。 | [product](https://www.alicat.com/products/gas-flow/mass-flow-controller/laminar-dp-mass-flow-controllers/) · [manual/reference](https://documents.alicat.com/manuals/DOC-MANUAL-MC.pdf) |

[WAGO/iseg/MPOD供应商清单和询价表](<purchasing_ZH.md>)

## 质量、实际体积和标准体积

记录所选设备sccm/slpm的准确含义，数值必须伴随标准参考温度及绝对压力。标准体积流量与质量流量通过参考气体密度相关，区别于当前管路压力/温度下实际ccm。选择正确气体/校准或混合物，不能盲把空气校准用于氦。

理想气体教学式，温度用K、压力绝对：Qref=Qactual*(Pactual/Pref)*(Tref/Tactual)，更一般式含Zref/Zactual压缩因子。相同温度、两倍参考压力下实际100ccm，则理想参考流量200sccm。这是物理计算例，不是校准过程，也不宣称所有MFC使用简式。

满量程20sccm模拟夹具，2sccm为10%FS，准确0..5V映射对应0.5V，0..10V对应1V，4..20mA对应5.6mA。映射有条件，按订购信号及配置满量程选择，再独立测量证明。

## 阀带能前先设计气路

确认气体/材料、清洁/过滤、满量程/范围、进出绝对压力、所需压差余量、接头/密封、方向、校准、关闭泄漏及最高压力。调压器、手动隔离、独立切断及安全排气/过程连接是独立部件，不假定MFC对任意真空/背压都可调节。

按批准设备流程从无过程气流及零请求开始。机械组装、压力/泄漏试验和气体释放路径在流控前解决。由操作人选择批准惰性教学介质及条件；对未知设备本指南不规定气瓶压力或调压设定。

```text
approved gas/source -> regulator/filter -> manual isolation -> MFC(direction)
                                                           |
                            independent flow reference <- process/exhaust
                 separately engineered shutoff + status/feedback as required
```

## 明确唯一设定值所有者

选择订购接口：模拟电压/电流、RS232、RS485ASCII、ModbusRTU或准确以太网选件。RS485插口不表示Modbus，ASCII单元字母不是ModbusID。写请求前记录物理电平、电缆、波特率/校验/报文、地址、终止符及字段。

代表Alicat文档区分模拟和串口/前面板设定；所选源允许时，前面板更改可能覆盖串口值。须明确所有权，不运行两个控制程序。软件零请求、断连动作、上电设定和独立切断分别配置；按实际固件检查。默认空闲行为可能保持请求，不能假定拔线停止流量。

## 连接器示例，对已有设备仍为草案

仅针对代表MC手册Rev0（2020-02-05），下表转录标准8针MiniDIN源信息，不批准实际控制器；其他接头/选件/版本不同。须匹配校准标签、准确针图和配合面并测连续性，此处不分配线色。

| 参考针 | 参考功能 | 已有设备状态 |
|---|---|---|
| 3 | RS232RX / RS485 option as specified | UNVERIFIED |
| 4 | 模拟设定 | UNVERIFIED |
| 5 | RS232TX / RS485 option as specified | UNVERIFIED |
| 6 | 主电压监测选件 | UNVERIFIED |
| 7 | 按准确额定供电输入 | UNVERIFIED |
| 8 | 指定电源/信号公共端 | UNVERIFIED |
| 1/2 | 选件/保留功能，不能猜作电源 | UNVERIFIED |

尽量用原装兼容电缆。RS232不是TTL，不能直连Pi GPIO。4..20mA源输出不能未经兼容输入/隔离就按回路供电变送器接。不能凭桶形插口推断电源额定。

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

## 可编辑电缆及针脚工作表

按准确连接器配合面图填写，不能仅按线色接线。线侧视图可能与设备正面镜像。上电前记录两端及连续性；以下UNVERIFIED为有意保留，未识别实物不能继承某设备族针脚。

| 功能 | 起点连接器/针脚 | 终点连接器/针脚 | 信号/供电 | 证据/核实人 |
|---|---|---|---|---|
| Supplypositive | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Supplycommon | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Analogsetpoint | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Analogmonitor | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| SerialRX | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| SerialTX | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| RS485pair | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Shield | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Shutoffrequest | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Shutofffeedback | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Gasinlet | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Gasoutlet | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |

[下载可编辑CSV](<../../integration/worksheets/device-mass-flow.csv>).

## 只读及低流量调试

任何流量请求前读取身份、固件、气体、参考条件、满量程、单位、通信、当前设定源、压力/温度及故障。按厂商查询序列，只读适配器启动不得隐式去皮、改气、开阀或改限。

先假报文/模拟夹具测试零、低、中量程、错单位/气体、无效、截断/延迟、过期及断连。未来PV约定含请求、设备ACK、实测流量、参考条件、质量及时间戳，运行保留原单位。

实物气体获批后以独立参考比较低流量，再批准中量程，记录进出压力和控制余量、稳定窗口、不确定度及容差。零请求漏/关闭单独验；需要切断时独立测阀/触点/流量证据。

STOP请求选定安全动作，断连时明确未确认。所需独立切断路径仍负责保护。重连/重启不得恢复流量，须操作复位及新显式请求。

## 测量验收及回退

下表是所选MFC/气路的实物验收表。运行前按准确设备定义数值容差及最长停止期限，软件ACK或寄存器回显不能填写独立测量列。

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

![仅概念，实物连接未核实](<../../integration/diagrams/gas-line.svg>)

## 保存、重开及交接

记录真实结果目录、源/配置版本、请求、确认、实测反馈、单位、质量及来源UTC。Studio的Save/Open/Reopen可能位于图下，必要时滚动主内容。重开旧运行只读，不得写实物或重放输出，原始及失败凭据与新日期验收表一起保留。

## 来源及更新记录

Manual ID: `device-mass-flow`. [System catalogue](<../../integration/SYSTEM_MANUAL_CATALOGUE.json>) · [Product verification](<../../integration/SYSTEM_PRODUCTS.json>)

源哈希绑定当前模型/UI/配置、检查凭据及图。概念图、源审查、模拟、原生软IOC及实测分开记录，原14本集成指南保持不变。
