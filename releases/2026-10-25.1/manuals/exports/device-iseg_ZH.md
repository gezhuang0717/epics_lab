# iseg与MPOD：识别、电缆及通信

手册版2026-10-25.1。先完成可用模拟练习，已有准确设备及实物验收仍未核实。

## 先识别完整高压系统

iseg是设备族，不是一种通用协议。记录机箱、控制器、每个模块、通道数、电压/电流/极性、输出接头/电缆、固件及独立互锁。身份/网络检查保持物理输出不带能，单一模块型号不能确定控制器及EPICS PV表。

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

## 选择一种通信结构

| 结构 | 所需身份 | 客户端/集成 |
|---|---|---|
| iCS/nativeEPICS | 准确CC24/iCSmini2/控制器及已使能IOC | 读取厂商生成PV表，隔离CA客户端 |
| MPOD/SNMP | 准确MPOD控制器、固件和匹配MIB | 先只读SNMP，另建唯一所有者EPICS桥 |
| DirectCAN | 准确模块CAN协议、接口、速率、ID及端接 | 唯一CAN所有者、兼容驱动及控制器策略 |
| OtherSCPI/serial | 仅准确设备正式支持时 | 型号特定适配器，不假定通用VSET/VMON |

CAN与以太网连接器可能外形相似，但不可互换。无正式仲裁时不能同时运行直接CAN主站和机箱控制器所有者。标准MPOD以太网/SNMP控制器与可选CC24/iCS服务需要不同配置和软件。

## 代表性官方商品和文档

按列明有限范围于2026年10月25日检查。这些是比较/询价候选，不是已知已有型号或保证替代品。芬兰/中国报价须列完整货号、附件、协议/软件授权、交期、本地支持及商务条款，预算和数量仍未知。

| 候选 | 核实范围 | 官方链接 |
|---|---|---|
| iseg MMS CC24/CC23 controller family | CC24主/CC23从结构及含EPICS、SNMP的iCS服务；控制器CAN扩展与以太网客户端接口不同。 | [product](https://iseg-hv.com/en/products/detail/MMS-Controller) · [manual/reference](https://iseg-hv.com/download/ACCESSORIES/iCSmini2/archive/iseg_manual_iCSmini2_en_2.6.pdf) |
| WIENER MPOD full size system; controller option matters | 模块化机箱/控制器；标准以太网SNMP与可选iseg CC24/iCS的EPICS是不同配置。MPOD3.2手册描述读取命令及MIB通道索引。 | [product](https://www.wiener-d.com/product/mpod-full-size-crate/) · [manual/reference](https://iseg-hv.com/download/SYSTEMS/MMS/MPOD/WIENER_MPOD_Manual_3.2.pdf) |

[WAGO/iseg/MPOD供应商清单和询价表](<purchasing_ZH.md>)

## 电缆、接地及互锁记录

输出接头和额定电缆按厂商规定极性、电压、电流、屏蔽及回流。类似BNC不能证明HV额定，记录共享回流或浮地及允许隔离电压。普通接地示波器/DMM在量程/类别及接地影响批准前不连接。

CAN需准确针脚、拓扑、长度/速率、参考/屏蔽及指定端接，按手册断电核对连续性。以太网用标准跳线接控制器以太网口，不能接未识别CAN/串口。

硬禁止/互锁是独立额定回路，定义断线和失电状态。WAGO可监督状态或批准请求接口，但普通DO/calc记录不会成为安全继电器，需独立反馈真实禁止/禁用态。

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

## 输出前先读身份和状态

原生iCS先从该控制器配置服务取得当前生成数据库/替换/PV表，私有保存版本/哈希，仅在审查后的桥/配置中重命名。输出禁用时读取身份、模块/通道状态、配置限值及监测值，不能猜旧实验室PV。

MPOD/SNMP安装兼容Net-SNMP和准确控制器MIB，只读机箱身份/状态。使用本地配置只读凭据，此处不打印默认或真实community。下例是明确识别隔离台架后手动命令，不是编写文档时已执行。

```sh
# Variables must name only an identified isolated bench.
: "${ISEG_IP:?Set the approved isolated controller address}"
: "${MIB_DIR:?Set the matching local MIB directory}"
: "${SNMP_READ_COMMUNITY:?Use a private read-only configuration}"
snmpget -v 2c -t 1 -r 0 -M +"$MIB_DIR" \
  -m +WIENER-CRATE-MIB -c "$SNMP_READ_COMMUNITY" \
  "$ISEG_IP" sysMainSwitch.0
```

预期只返回选定机箱状态，不改变状态。超时不能据此snmpset、复位机箱或尝试凭据。创建通道记录前按当前MIB及控制器核实槽/通道/OID映射。

## 可编辑电缆及针脚工作表

按准确连接器配合面图填写，不能仅按线色接线。线侧视图可能与设备正面镜像。上电前记录两端及连续性；以下UNVERIFIED为有意保留，未识别实物不能继承某设备族针脚。

| 功能 | 起点连接器/针脚 | 终点连接器/针脚 | 信号/供电 | 证据/核实人 |
|---|---|---|---|---|
| ControllerEthernet | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| CANH | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| CANL | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| CANreference/shield | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| CANtermination | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Interlock | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| HVoutput | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| HVreturn | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Voltage/currentmonitor | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Protectiveearth | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |

[下载可编辑CSV](<../../integration/worksheets/device-iseg.csv>).

## 按独立批准流程调试一通道

通用SUPPLY仅训练类比，不是iseg实物后端。实物带能前明确准确负载/电缆/外壳、放电路径、极性、最大电压/电流/功率、斜率及跳闸/禁止行为。操作批准流程从全部输出禁用和一个选定通道开始，限值由设备/负载确定，不是模拟器30V。

区分设定、协议确认、内部测量监测及独立参考，测试通道、限值/跳闸、禁止、有限斜坡取消/STOP和重启禁用。软件OFF在所需状态/读回及放电验收观察前仍未确认，错误恢复不自动循环机箱电源。

## 测量验收及回退

下表是iseg/MPOD的实物验收表。运行前按准确设备定义数值容差及最长停止期限，软件ACK或寄存器回显不能填写独立测量列。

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

![仅概念，实物连接未核实](<../../integration/diagrams/iseg-paths.svg>)

## 保存、重开及交接

记录真实结果目录、源/配置版本、请求、确认、实测反馈、单位、质量及来源UTC。Studio的Save/Open/Reopen可能位于图下，必要时滚动主内容。重开旧运行只读，不得写实物或重放输出，原始及失败凭据与新日期验收表一起保留。

## 来源及更新记录

Manual ID: `device-iseg`. [System catalogue](<../../integration/SYSTEM_MANUAL_CATALOGUE.json>) · [Product verification](<../../integration/SYSTEM_PRODUCTS.json>)

源哈希绑定当前模型/UI/配置、检查凭据及图。概念图、源审查、模拟、原生软IOC及实测分开记录，原14本集成指南保持不变。
