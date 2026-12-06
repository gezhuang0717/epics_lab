# 从零搭建第一套完整EPICS实验台

手册版2026-10-25.1。先完成可用模拟练习，已有准确设备及实物验收仍未核实。

## 第一套完整台架

首个目标应简单且可观察：开关改变输入，低能指示器响应显式请求，独立电表读取模拟输出，保存运行可重开。先模拟完成，再对每台设备重复身份、连接、协议、反馈和验收记录，逐步建立未来完整实验室。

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

## 采购前理解每个部件

| 部件 | 作用 | 首台架条件 |
|---|---|---|
| Host/主机 | 运行IOC/客户端并保存 | 先现有Mac，新Linux独立验证 |
| Supply/电源 | 提供批准直流电压/电流 | 封闭限流，核实准确额定值 |
| Head/头站 | 以太网Modbus连接模块I/O | 区分耦合器与PLC |
| DI/数字输入 | 读取额定开关/传感器 | 24V DI不是Pi3.3V GPIO |
| DO/数字输出 | 请求额定指示器/驱动 | 核实负载及线圈抑制 |
| AI/模拟输入 | 读取与端子匹配电压/电流/RTD | 电压与RTD不可混用 |
| AO/模拟输出 | 发送低电平设定 | 先独立DMM，最初不接HV输入 |
| Endmodule/端站 | 结束所需I/O总线 | 准确货号及位置 |
| Switch/cable/交换机电缆 | 传输以太网帧 | 独立隔离台架网络 |

## 画出整个系统

画两张图：供电/接地/现场接线图和数据/协议图。网线不能代替电源回流，EPICS记录不能代替反馈开关。下图只定义角色，实物端子顺序须按选定WAGO头站及模块手册填写。

```text
Host GUI/client --Channel Access--> IOC --Modbus TCP--> WAGO head
                                                         |
         approved DC supply -> system/field feeds -> ordered I/O -> end
                                                         |
           switch -> DI      DO -> rated indicator/driver
    known reference -> AI    AO -> independent DMM first

Other device paths: IOC -> serial/TCP/SNMP/CAN -> exact instrument
                    instrument status/independent feedback -> recorder
```

## 断电准备和组装

1. 拍摄所有铭牌，按完整型号/后缀/版本匹配手册，填写含现场馈电及端站的模块顺序，资料目录不能当作设备。

2. 做端子和电源预算：头站/系统电流、现场电子设备和每个输出负载分开，核实外部电源、熔断、线缆额定、保护接地和外壳。现场馈电端子只分配电源，不产生DC。

3. 按批准设计安装DIN轨、止挡及标签，依准确手册确认组装、间距、触点连续性及接地；不规定通用模拟/数字顺序。

4. 断电检查连续性、极性、短路、屏蔽及24V不进入纯信号输入，首次夹具断开真实阀、磁铁、加热器及HV输出。

5. 仅施加核实系统/现场供电并查看状态；异常发热、故障灯或电压错误时停止并查接线/配置，不能换寄存器尝试。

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

## 调试一个输入输出回路

先只读。查看核实身份/状态并测试一个已知DI或AI夹具。开关记录释放/按下及输入极性，显示ON不等于触点实测。模拟输入至少比较三个批准范围内已知点，记录原始计数、状态、工程单位和电表值。

之后才经批准DO/驱动连接额定低能指示器。启动禁用，显式使能，一个有限请求，验证实测状态，再STOP并测非活动态。

AO先用额定负载内高阻电表/模拟输入，从零到批准小值及中量程，区分请求、寄存器回显与独立电表。AO回AI有帮助但共享硬件/校准，不能代替独立电表。首个负载不能是未知HV或磁铁电源。

## 可编辑电缆及针脚工作表

按准确连接器配合面图填写，不能仅按线色接线。线侧视图可能与设备正面镜像。上电前记录两端及连续性；以下UNVERIFIED为有意保留，未识别实物不能继承某设备族针脚。

| 功能 | 起点连接器/针脚 | 终点连接器/针脚 | 信号/供电 | 证据/核实人 |
|---|---|---|---|---|
| DC supply to head | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Field feed | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Switch toDI | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| DO toindicator | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| AO tometer | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| AI fromreference | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Ethernet | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Instrument adapter | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |

[下载可编辑CSV](<../../integration/worksheets/system-build.csv>).

## 记录并扩展实验室

每个验收设备增加小型竣工记录：身份/照片、顺序映像、接线版、地址/协议、锁定软件、请求/确认/实测约定、限值、测试、校准和保存运行。所有权与故障处理清晰后再增加下一族；套件、WAGO、iseg、阀、规管和流量控制分别命名及管理连接。

大波形/图像/事件保留文件或专门采集服务，EPICS发布控制、状态、摘要和文件引用。质量流量或压力须含单位、气体/参考条件、状态和来源时间戳，而非仅数值。

## 测量验收及回退

下表是整套学习台的实物验收表。运行前按准确设备定义数值容差及最长停止期限，软件ACK或寄存器回显不能填写独立测量列。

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

![仅概念，实物连接未核实](<../../integration/diagrams/wago-bench.svg>)

## 保存、重开及交接

记录真实结果目录、源/配置版本、请求、确认、实测反馈、单位、质量及来源UTC。Studio的Save/Open/Reopen可能位于图下，必要时滚动主内容。重开旧运行只读，不得写实物或重放输出，原始及失败凭据与新日期验收表一起保留。

## 来源及更新记录

Manual ID: `system-build`. [System catalogue](<../../integration/SYSTEM_MANUAL_CATALOGUE.json>) · [Product verification](<../../integration/SYSTEM_PRODUCTS.json>)

源哈希绑定当前模型/UI/配置、检查凭据及图。概念图、源审查、模拟、原生软IOC及实测分开记录，原14本集成指南保持不变。
