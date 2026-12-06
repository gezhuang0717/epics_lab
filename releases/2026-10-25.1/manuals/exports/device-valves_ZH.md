# 阀门：从线圈反馈到验证操作

手册版2026-10-25.1。先完成可用模拟练习，已有准确设备及实物验收仍未核实。

## 阀门不只是一个数字位

命令只是请求动作；线圈电压、执行器运动、限位反馈和过程气密隔离是不同观察。记录直动电磁、气动先导、手动、电动或比例阀。24V标签不能确定流向、故障状态、压力限制及接头。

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

## 代表性官方商品和文档

按列明有限范围于2026年10月25日检查。这些是比较/询价候选，不是已知已有型号或保证替代品。芬兰/中国报价须列完整货号、附件、协议/软件授权、交期、本地支持及商务条款，预算和数量仍未知。

| 候选 | 核实范围 | 官方链接 |
|---|---|---|
| Bürkert Type6011 representative article134111 | 代表型常闭二位二通直动电磁阀，24VDC4W、G1/8不锈钢/FKM配置；接头、介质和压力限制取决于准确货号。 | [product](https://www.burkert-usa.com/en/products/134111) · [manual/reference](https://www.burkert.com/en/Media/plm/MAN/MA/ma6011-standard-eu-ml.pdf) |
| VAT Series01.0 Mini UHV Gate Valve | 有手动和气动版本，执行器可弹簧关闭、弹簧开启或双作用；限位/电磁阀/法兰选件不同。 | [product](https://www.vatgroup.com/series/mini-uhv-gate-valve) · [manual/reference](https://www.vatgroup.com/series/mini-uhv-gate-valve/01032-UE42) |

[WAGO/iseg/MPOD供应商清单和询价表](<purchasing_ZH.md>)

## 选择实物阀及故障状态

小型过程电磁阀与UHV闸阀不可替代。明确介质、清洁度、密封、连接/法兰、压力和开启压差、漏率、导通/孔径及占空比；气动阀另需气源质量、调压、管、先导、单/双作用和失气行为。

常闭只表示所选执行器/回路在规定失电条件趋向关闭，不保证零泄漏或任意压力下行为。VAT01.0有弹簧关、弹簧开和双作用选件，应识别完整货号，并在调试测失电/失气态。

## 线圈供电和驱动回路

线圈不是Pi GPIO负载。用额定WAGO输出/工业驱动或批准继电器接口，外部电源、熔断及负载保护。确认源型PNP、汇型NPN、隔离触点或其他拓扑，以及公共参考和隔离要求。

电气计算例：代表24VDC4W线圈名义稳态电流I=P/V=4/24=0.167A，这不证明与0.5A输出兼容，还需浪涌、占空、线、温升、端子总电流及保护。

感性DC线圈需厂商批准抑制。二极管有极性且可能延迟释放，带LED/抑制插头也可能有极性。不能按线色猜二极管方向/抑制器，释放时间须符合故障状态。AC线圈保护不同。

```text
approvedDC -> fuse -> rated output/driver -> valvecoil -> approvedreturn
                                 |
                         approved suppression

open/closed limits -> compatibleDI -> measuredposition/status
EPICSrequest -> driverrequest    (not directPiGPIO)
```

## 反馈及状态机

可用时区分开请求、关/停止请求、命令确认及独立开/关反馈。未来适配器状态为UNKNOWN、CLOSED、OPENING、OPEN、CLOSING、FAULT，不是已实现阀PV名。

机械堵塞时开命令也可能确认；两个限位同时真可能接线/极性错，同时假可能中间态或故障，依准确执行器而定。每次动作有限期限，按厂商开关语义解释。未知/过期反馈不能断言安全关闭。

EPICS许可监督常规操作；过程保护、急停及独立气体/HV隔离另需工程回路，软件位不能认证。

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

## 先用指示器调试，再用阀

1. 断开真实线圈及过程管，用额定指示器/模拟负载及两个独立开/关输入夹具。

2. 验证启动OFF、显式使能、一次开请求及有限超时，发请求后才切反馈夹具，显示须区分命令ACK与开反馈。

3. 测矛盾反馈、极性错、无反馈、过期/断连及输出驱动失败，新请求须被禁止或明显失败，不自动重复脉冲。

4. STOP/取消清空排队开请求并回到批准模拟状态，bo.HIGH是定时回零，不是消抖或机械关闭证明。

5. 电气验收后才按批准气动/流体流程在压力隔离及合格组装下测试，测真实行程、失电/失气及所需泄漏/关闭性能，不能从指示器试验推断。

## 可编辑电缆及针脚工作表

按准确连接器配合面图填写，不能仅按线色接线。线侧视图可能与设备正面镜像。上电前记录两端及连续性；以下UNVERIFIED为有意保留，未识别实物不能继承某设备族针脚。

| 功能 | 起点连接器/针脚 | 终点连接器/针脚 | 信号/供电 | 证据/核实人 |
|---|---|---|---|---|
| Coilpositive | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Coilreturn | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Suppressor | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Driverrequest | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Drivercommon/isolation | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Openfeedback | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Closedfeedback | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Feedbacksupply | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Feedbackcommon | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Pneumaticinlet | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Processinlet/outlet | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |

[下载可编辑CSV](<../../integration/worksheets/device-valves.csv>).

## 分层排障

无线圈电压：查使能、输出型式、熔断及现场电源。有正确电压无动作：停止，查准确线圈、插头、执行器、压力/气源及机械状态。动作但反馈错：查开关类型、供电、公共端、输入极性及通道图。反馈关闭仍流动：按过程/关闭失败处理，不能反转EPICS标签掩盖。失气或断连按批准故障状态处理，不反复带电清错。

## 测量验收及回退

下表是所选阀/执行器的实物验收表。运行前按准确设备定义数值容差及最长停止期限，软件ACK或寄存器回显不能填写独立测量列。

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

Manual ID: `device-valves`. [System catalogue](<../../integration/SYSTEM_MANUAL_CATALOGUE.json>) · [Product verification](<../../integration/SYSTEM_PRODUCTS.json>)

源哈希绑定当前模型/UI/配置、检查凭据及图。概念图、源审查、模拟、原生软IOC及实测分开记录，原14本集成指南保持不变。
