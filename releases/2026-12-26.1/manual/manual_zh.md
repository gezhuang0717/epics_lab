---
title: "从零搭建 EPICS 实验室"
subtitle: "从空实验台到运行中的 MR-TOF 束线：采购、接线、安装、操作与扩展"
author: "lab-epics 手册，为葛壮编写"
cover: "screens/overview.png"
date: "2026 年 12 月 25 日版"
lang: zh-CN
---

# 从这里开始

本书带您从零开始，为一个小型核物理实验室搭建可运行的控制系统，涵盖真空、高压、射频和探测器。您不需要了解 EPICS，只需会在 Linux 电脑上输入命令。

**如果您只有十分钟**，请做第 2 章。不需要任何硬件，就能操作一条模拟束线。

**如果您正在建实验室**，请按顺序阅读第 3 至第 10 章。它们按实际工作的顺序编排：规划、采购、接线、联网、安装、配置、测试。

**如果系统已在运行**，第 11 章是操作指南，第 15 章用于排除故障。

| 您想要 | 请看 |
|:--|:--|
| 看到系统运行 | 第 2 章 |
| 知道买什么（附链接） | 第 4 章 |
| 给设备接线 | 第 6 章 |
| 安装 EPICS | 第 7 章 |
| 了解 EPICS 的内部原理 | 第 8 章 |
| 在 `mylab.yaml` 中描述实验室 | 第 9 章 |
| 第一次通电 | 第 10 章 |
| 添加新仪器 | 第 13 章 |
| 查找故障 | 第 15 章 |

## 两本配套的书

| 书 | 回答的问题 |
|:--|:--|
| **EPICS 手册**（本书） | 控制系统如何采购、接线、安装、使用和扩展？ |
| **实验室从 0 到 1**（`Lab_basics_0_to_1_ZH`） | 各种设备做什么、为什么？真空、高压、射频、离子阱、MR-TOF、探测器、电子学 |

## 哪些已经测试，哪些没有

请先读一遍。它说明每一部分的可信程度。

| 部分 | 状态 |
|:--|:--|
| 真实 EPICS 服务器配合模拟设备：71 项自动测试，包括崩溃、卡死、断电和拔线 | **已做软件测试** |
| 在 Ubuntu 24.04 上全新安装，界面使用 PyQt6 | **已做软件测试** |
| 通过电脑串口读取 TPG 真空规（虚拟串口） | **已做软件测试** |
| 通过网络钩子和邮件发送通知（对本机测试服务器） | **已做软件测试** |
| 任何真实的 WAGO、电源、真空规、泵、信号发生器或阀门 | **未测试** |
| 设备命令和端子编号 | 取自厂家手册，使用处附有链接 |
| macOS、PyQt5、systemd 自动启动、Arduino 程序 | **未测试** |

书中的设备图大多是为本书绘制的示意图，少数来自开放文档，许可写在图下。示意图表示各部分的位置，并非精确外形。每种设备都附有厂家链接，可在那里查看照片、数据手册和经销商。

## 安全第一 {#safety}

**高压可以致命。** 本书涉及的电源可达数千伏。关机之后，带电的电极或电缆仍然危险。

1. 本书中的软件联锁保护的是**设备**，不保护**人身安全**。
2. 人身安全靠不依赖任何电脑的硬件：封闭的高压笼、门开关、急停按钮、安全继电器和可靠接地（第 6.7 节）。
3. 接触任何部件之前：关机，断开市电，等待，然后把接地棒接到电极上，并在工作期间一直保持。
4. 市电（230 V）接线必须由有资质的电工完成。
5. 真空中约 5 kV 以上的电压可能产生 X 射线。使用前请咨询辐射安全负责人。
6. 绝不单独进行高压作业。请遵守所在单位的规定，单位规定优先于本书。

# 不接硬件的十分钟

您需要一台装有 Ubuntu 或 Debian Linux 的电脑、约 1.5 GB 空闲磁盘和互联网连接。

解压 `lab-epics.zip`，在该文件夹中打开终端，运行：

```sh
sudo apt install git build-essential perl python3-venv libreadline-dev \
     libtirpc-dev rpcsvc-proto libxcb-cursor0
./install.sh
./lab demo
```

在双核电脑上，安装用了 6 到 9 分钟。脚本会自动下载并编译 EPICS。所有内容都在这一个文件夹内；要卸载，删除该文件夹即可。

`./lab demo` 会启动模拟器、三个 EPICS 服务器和操作界面。

![Overview（总览）页面。蓝色表示工作中，灰色表示关闭。点击任一部件可查看详情。](screens/overview.png){width=100%}

现在做您的第一个实验：

1. **等待约 20 秒。** 模拟泵把压强从 10^-3^ mbar 降下来。
2. 点左侧的 **Control**。在 *HV Einzel* 旁输入 `850`，按回车，再点 **On**。电压按设定速率上升。
3. 点 *Valve Gate* 旁的 **Open**。Overview 页面上的束流线变为实线。
4. 在同一文件夹打开第二个终端，破坏真空：

   ```sh
   ./lab simulate set Pressure:Trap 1e-3
   ```

5. 高压降到 0，阀门关闭。Alarms 页面会说明原因。
6. 恢复真空：`./lab simulate free Pressure:Trap`。电压保持关闭，直到**您**点 On。这是有意的设计。
7. 重新打开透镜，进入 **Scan**，点 **Start scan**。程序会寻找最佳透镜电压。模拟的答案是 850 V。

![模拟单透镜的扫描结果。每个点同时保存到 CSV 文件。](screens/scan.png){width=100%}

关闭窗口，所有程序随之停止。

# 规划实验室

## 四个层次

![每个请求都经过同样的四层。](figures/system_zh.png){width=100%}

EPICS（实验物理与工业控制系统）是许多加速器和望远镜使用的免费软件。它的思想很简单：**实验室里的每个数值都有一个名字**，例如 `LAB:HV:Mirror1:VMon`，网络上的任何程序都可以按名字查询。

| 术语 | 含义 |
|:--|:--|
| **PV**（过程变量） | 一个有名字的数值：压强、电压或开关命令 |
| **IOC**（输入输出控制器） | 与设备通信并提供 PV 的小程序 |
| **Channel Access** | IOC 与界面之间的网络语言 |
| **记录**（record） | IOC 内部对一个 PV 的描述 |
| **联锁**（interlock） | 条件不满足时关闭某个输出的规则 |

## 采购前的七个问题

请写下答案。它们将成为第 9 章的 `mylab.yaml`。

1. 有哪些真空室？每个的预期压强是多少？
2. 哪些电极需要电压？多少伏，什么极性，多大电流？
3. 电压需要变化多快？本书的控制每秒更新输出五次。MR-TOF 反射镜脉冲等快速切换需要脉冲发生器和高压开关，EPICS 只设定它们的参数。
4. 需要哪些射频频率和幅度？
5. 出现故障时，哪些东西必须关闭？列表：*输出、条件、限值*。
6. 您已有哪些仪器？记下准确型号和接口（网口、RS-232、RS-485、USB、GPIB、0 至 10 V）。
7. 谁可以修改数值？在哪些电脑上？

## 给每样东西起名

好名字是控制系统最宝贵的部分。请使用 `类别:位置:内容`，顺序始终一致：

| 好 | 不太好 | 原因 |
|:--|:--|:--|
| `Pressure:Trap` | `Gauge3` | 真空规会更换，位置不变 |
| `HV:Mirror1:VMon` | `voltage_new` | 说明了是什么、测的是什么 |
| `Valve:Gate` | `VE20` | 访客也能看懂 |

名字可以包含字母、数字、`_`、`-`、`+` 和 `:`。后缀 `VSet`、`VMon`、`OnOff` 与原 IGISOL 文件相同，因此现有脚本只需更换前缀。

## 机柜

![信号与高压分开，所有部分接到同一接地点。](figures/rack_zh.png){width=88%}

# 买什么，在哪里买 {#buy}

## 如何使用本清单

所列型号是**与本书配套的示例**，不是唯一选择。订购前请核对三点：含后缀的准确订货号、所需接口、量程。

- **厂家链接**：可查看照片、数据手册、说明书和您所在国家的经销商。
- **价格**：仅列出我于 2026 年 12 月 25 日在商店页面看到的价格，不含税，可能变动。其他产品请询价。
- **在芬兰**：RS 等分销商供应 WAGO、Moxa 和安全元件。真空与高压厂家通过自己的办事处销售。
- **在中国**：请使用厂家中文网站或授权经销商，例如 [Moxa 中国](https://www.moxa.com.cn/)、[是德科技中国](https://www.keysight.com.cn/) 或 [RS 香港](https://hkcn.rs-online.com/web/p/plcs-programmable-logic-controllers/2885276)。对电商平台上的安全元件和真空规请格外谨慎。

## 第一阶段：没有危险的学习台

用这些部件，您可以在 24 V 下完成第 5 至第 9 章，不涉及高压和真空。推荐先做这一步：在这里犯错没有代价。

| 部件 | 用途 | 示例 | 链接 |
|:--|:--|:--|:--|
| 带两个网口的电脑 | 运行 EPICS | 任何装有 Ubuntu 24.04 的电脑 | 所在单位 |
| 8 口网络交换机 | 实验室网络 | 任何非网管型交换机 | 所在单位 |
| Modbus 耦合器 | WAGO 站的头部 | WAGO 750-362 | [厂家](https://www.wago.com/global/i-o-systems/fieldbus-coupler-modbus-tcp/p/750-362)、[RS，320 欧元](https://ie.rs-online.com/web/p/plcs-programmable-logic-controllers/2885276) |
| 24 V 现场馈电 | 为阀门和触点供电 | WAGO 750-602 | [厂家](https://www.wago.com/750-602) |
| 8 路数字输入 | 到位开关、门、水流 | WAGO 750-430 | [厂家](https://www.wago.com/global/i-o-systems/8-channel-digital-input/p/750-430) |
| 8 路数字输出 | 阀门、泵 | WAGO 750-530 | [厂家](https://www.wago.com/global/i-o-systems/8-channel-digital-output/p/750-530) |
| 4 路模拟输入 | 真空规、监测信号 | WAGO 750-457（±10 V） | [厂家](https://www.wago.com/750-457)、[手册](https://www.wago.com/wagoweb/documentation/750/eng_manu/modules/m07500457_00xx0000_0en.pdf) |
| 4 路模拟输出 | 设定值 | WAGO 750-559（0 至 10 V） | [厂家](https://www.wago.com/global/i-o-systems/4-channel-analog-output/p/750-559)、[手册](https://www.wago.com/wagoweb/documentation/750/eng_manu/modules/m07500559_00xx0000_0en.pdf) |
| 末端模块 | 导轨末端必需 | WAGO 750-600 | [厂家](https://www.wago.com/us/controllers-bus-couplers-i-o/end-module/p/750-600) |
| 24 V 电源 | 供电 | WAGO 787-722，5 A | [厂家](https://www.wago.com/global/power-supply-modules/power-supply/p/787-722) |
| 小件 | | DIN 导轨、0.5 至 1.5 mm² 导线、线鼻子、保险丝端子、指示灯、按钮、万用表 | 任何电子元件商 |

## 第二阶段：真空

| 部件 | 用途 | 示例 | 链接 |
|:--|:--|:--|:--|
| 全量程真空规 | 10^-9^ 至 1000 mbar | Pfeiffer PKR 361 | [数据手册](https://www.ajvs.com/library/PKR361_KF25_PTT03140010.en.pdf)、[说明书](https://www.ajvs.com/library/Pfeiffer_Vacuum_PKR_361_IKR_361.pdf)、[厂家](https://www.pfeiffer-vacuum.com/) |
| 皮拉尼规 | 前级管路 | Pfeiffer TPR 280 系列 | [厂家](https://www.pfeiffer-vacuum.com/) |
| 真空规控制器（代替 WAGO 输入） | 显示并提供串口输出 | TPG 361 / 362 | [协议](https://www.oir.caltech.edu/twiki_oir/pub/Palomar/ZTF/PressureGauge/TPG_361_Communications_Protocol_Manual.pdf)、[Inficon 版本](https://www.inficon.com/en/products/vacuum-gauge-and-controller/tpg36x) |
| 带驱动器的涡轮泵 | 高真空 | HiPace 80 配 TC 110 | [驱动器手册](https://www.idealvac.com/files/brochures/Pfeiffer_TC_110_Operating_Instructions.pdf) |
| 带位置指示的气动闸阀 | 隔离真空室 | VAT 01.0 系列 | [厂家](https://www.vatgroup.com/series/mini-uhv-gate-valve) |
| 电磁阀 | 小型气路（不能代替闸阀） | Bürkert 6011 | [厂家](https://www.burkert-usa.com/en/products/134111) |
| 串口转网口服务器 | RS-232 或 RS-485 仪器 | Moxa NPort 5150 | [厂家](https://www.moxa.com/en/products/industrial-edge-connectivity/serial-device-servers/general-device-servers/nport-5100-series/nport-5150)、[快速指南](https://www.moxa.com/getmedia/52728e78-d95c-468d-9cd7-7dfc478dad88/moxa-nport-5100-series-qig-v4.3.pdf) |

## 第三阶段：高压与射频

| 部件 | 用途 | 示例 | 链接 |
|:--|:--|:--|:--|
| 安全继电器 | 切断高压 | Pilz PNOZ s4 | [厂家](https://www.pilz.com/en-INT/products/relay-modules/safety-relays-protection-relays/pnozsigma-safety-relays)、[手册](https://www.pilz.com/download/open/OM_PNOZ_s4_21396-EN-23.pdf) |
| 多通道高压电源 | 电极、MCP | iseg SHR、NHR、EHS | [厂家](https://iseg-hv.com/en/products/detail/EHS)、[命令集](https://iseg-hv.com/download/SOFTWARE/isegSCPI/SCPI_Programmers_Guide_en.pdf) |
| 高压机箱 | 通道较多时 | WIENER MPOD | [厂家](https://www.wiener-d.com/product/mpod-full-size-crate/) |
| 高压馈通 SHV-5 | 进入真空室，5 kV | MDC 9232005（DN 16 CF） | [商店，184 美元](https://www.mdcprecision.com/9232005-shv-5-coaxial-feedthrough-1-pin-exposed-grounded-shield-1-33-inch-conflat-flange-dn16cf)、[其他](https://www.accuglassproducts.com/coaxial/shv-5-coaxial) |
| 带网口的函数发生器 | RFQ、激发 | Keysight FG33530 或 Rigol DG1000Z | [Keysight 指南](https://www.keysight.com/us/en/assets/9925-01347/programming-guides/FG33530-Series-Arbitrary-Waveform-Generator-Programming-Guide.pdf)、[Rigol 指南](https://intranet.ee.ucl.ac.uk/facilities/teaching-lab/dg1000z-programming-guide.pdf) |
| 皮安表 | 法拉第杯束流 | RBD 9103 | [厂家](https://www.rbdinstruments.com/products/picoammeter.html) |
| 自制传感器 | 温度、湿度、光 | Arduino UNO R4 WiFi | [指南](https://docs.arduino.cc/tutorials/uno-r4-wifi/cheat-sheet) |

## 需要多少模块？

数出通道数，加 20 % 备用，再向上取整到整块模块。以示例束线为例：

| 信号 | 需要 | 含备用 | 模块 |
|:--|--:|--:|:--|
| 数字输入（2 个到位开关、水流、门） | 4 | 5 | 1 × 750-430（8 路） |
| 数字输出（2 台泵、阀门） | 3 | 4 | 1 × 750-530（8 路） |
| WAGO1 模拟输入（2 只真空规、温度） | 3 | 4 | 1 × 750-457（4 路） |
| WAGO2 模拟输入（3 路监测） | 3 | 4 | 1 × 750-457（4 路） |
| WAGO2 模拟输出（3 路设定） | 3 | 4 | 1 × 750-559（4 路） |

示例文件中的数字更大，因为它假定导轨上有更多模块。您的文件必须写实际安装的数量，`./lab probe` 会核对。

# 认识设备

## WAGO：许多小信号，一个网络地址

![一个 WAGO 750 站。](figures/wago_zh.png){width=100%}

耦合器会自动识别模块，并把它们的数值排成一张表。电脑通过网络用 Modbus TCP 读写这张表。

- **系统供电与现场供电是分开的。** 耦合器直接接 24 V；模块的现场侧通过 750-602 等馈电模块取得 24 V。
- **顺序很重要。** 同类模块从左到右编号。若在中间插入一块模块，后面的通道编号都会改变。
- **本书从 0 开始计数**：`ai: 0` 是第一路模拟输入。
- **末端模块是必需的。** 没有它，整个站不会运行。

数值的含义（取自 750-457 手册）：+10 V 为 32752，0 V 为 0，−10 V 为 −32768。分辨率为 12 位加符号位，约 2.4 mV。对 5000 V 电源，这相当于 1.2 V，不要期望更高的精度。

**看门狗。** 如果电脑或网线出现故障，WAGO 会保持最后的输出。耦合器带有可发现此情况的看门狗，但[默认没有启用](https://www.manualslib.com/manual/1609840/Wago-750-341.html?page=152)（该手册针对 750-341，请查阅您型号的手册）。请在耦合器网页中启用并测试：拔掉网线，看输出是否归零。

## 真空规

多数现代真空规输出 0 至 10 V。电压每增加相同的量，压强就乘以相同的*倍数*：

$$p = 10^{\,1.667\,U - 11.33}\ \text{mbar} \qquad \text{(PKR 251, PKR 361; } U \text{ in V)}$$

| 信号 | 压强 | 含义 |
|--:|--:|:--|
| 0 V | （4.7 × 10^-12^） | **真空规已关闭。** 这不是压强！ |
| 2.6 V | 1.0 × 10^-7^ mbar | 良好的高真空 |
| 5.0 V | 1.0 × 10^-3^ mbar | 泵有问题 |
| 8.6 V | 1.0 × 10^3^ mbar | 大气 |
| 高于 9.5 V | 无 | 传感器损坏 |

第一行是个陷阱：没有供电的真空规会报告"世界上最好的真空"。因此，本系统把有效范围以外的信号都标为*无效*，而无效数值会阻止联锁放行。原 IGISOL 文件没有这样做（第 14 章）。

## 高压电源

![模拟控制或网络控制。](figures/supply_zh.png){width=100%}

**模拟控制的模块**简单可靠，但您只能看到监测输出提供的信息。**网络电源**还能报告电流和状态，并自行控制升降速率。预算允许时，新设备请选网络型。

## 带文本接口的仪器

信号发生器、万用表、计数器和许多电源都懂 SCPI，即 `FREQ 650000` 或 `MEAS:VOLT?` 这样的短文本。Keysight 仪器[使用 TCP 端口 5025](https://www.keysight.com/hk/en/lib/resources/user-manuals/direct-instrument-connection-using-lan-572739.html)，每行以换行符结束。

![从信号发生器到离子。](figures/generator_zh.png){width=100%}

# 逐步接线

全程断电作业。**接线之前**先给每根线的两端贴标签。每完成一节，用万用表检查，再打勾。

## 24 V 供电

![一台电源，四条带保险丝的支路。](figures/power_zh.png){width=100%}

1. 把电源、保险丝端子和 WAGO 装到 DIN 导轨上。
2. 请电工接市电侧。
3. 接四条支路：红线为 +24 V，黑线为 0 V。
4. **不接任何**支路，通电并测量 24 V，然后断电。
5. 逐条接上支路，每次都重新测量。

图中保险丝规格仅为示例，请按各支路电流和导线截面选择。

## 真空规接到 WAGO

![PKR 361 接到 750-457 输入。](figures/gauge_zh.png){width=100%}

| 真空规针脚 | 功能 | 接到 |
|:--|:--|:--|
| 1 | 识别 | 不接 |
| 2 | 信号 + | 750-457 端子 1（AI 1） |
| 3 | 信号 − | 750-457 端子 2（地） |
| 4 | 供电 14.5 至 30 V | +24 V，保险丝不大于 1 A |
| 5 | 供电 0 V | 0 V |
| 6 | 屏蔽 | 接地，仅在机柜一端 |

来源：[PKR 361 手册](https://www.ajvs.com/library/Pfeiffer_Vacuum_PKR_361_IKR_361.pdf)。750-457 的其他通道：AI 2 为端子 5 和 6，AI 3 为 3 和 4，AI 4 为 7 和 8（[WAGO 手册](https://www.wago.com/wagoweb/documentation/750/eng_manu/modules/m07500457_00xx0000_0en.pdf)）。

**检查：** 在大气中，信号约为 8.6 V。

## 串口仪器接入网络

![TPG 361 经串口服务器接入。](figures/serial_zh.png){width=100%}

1. 把串口服务器直接连到电脑。Moxa NPort 出厂地址为 `192.168.127.254`，密码为 `moxa`。请修改此密码。
2. 在其网页中设定新地址（如 `192.168.50.22`）、模式 **TCP Server** 和数据端口 **4001**。
3. 设定串口参数：TPG 361 的 RS-485 为 9600 波特、8 数据位、无校验、1 停止位。
4. 接上仪器。若 RS-232 完全没有回应，对调 2、3 线。

![串口线上传送的内容：一个起始位、数据、可选的校验位、停止位。两端的设置必须完全一致。图片：Arduino 文档，CC BY-SA 4.0。](pictures/arduino_uart.png){width=70%}

**RS-485 接多台设备。** A 接 A，B 接 B，地接地，像链条一样逐台相连，不要接成星形。两端各接 120 Ω。有些厂家把 A 和 B 的名称对调：若没有回应，交换这两根线。

![两台小型工业控制器之间的 RS-485，以及 24 V 供电。这种控制器与 WAGO 一样使用 Modbus。图片：Arduino 文档，CC BY-SA 4.0。](pictures/arduino_opta_rs485.png){width=80%}

也可以使用电脑自带的串口，此时 `mylab.yaml` 中的地址写为 `"/dev/ttyUSB0@9600"`。

## 模拟控制的高压电源

| WAGO | 电源 | 说明 |
|:--|:--|:--|
| 750-559 输出 | V set，0 至 10 V | 端子编号以模块印字为准 |
| 750-457 输入 | V mon，0 至 10 V | |
| **两块**模块的地 | 信号地 | 不是外壳 |

**连接电极之前先检查。** 设定量程的 1 %，用合适的高压探头核对电源自身的显示。

## 闸阀

![输出、电磁阀、压缩空气、到位开关。](figures/valve_zh.png){width=100%}

- 线圈两端的**二极管**吸收断电时的电压脉冲，带色环的一端接 +24 V。许多插头已内置。
- 每个到位开关把 +24 V 接到一路数字输入。
- **选择安全位置。** 先决定断电或断气时阀门应处于什么状态，再按此订购。多数束线应选常闭。

**检查：** 手动或用气驱动阀门，每个位置都应有对应的输入指示灯亮起。

## 泵

![抽气系统。](figures/pump_zh.png){width=100%}

HiPace 的 TC 110 驱动器有一个 15 针接口，使用 24 V 信号：启动和待机输入，以及在达到额定转速 80 % 时变为有效的输出。针号因版本而异，请使用*您的*手册中的表格。

**通过串口**可以得到更多信息：转速、功率、电流、温度，并可开关。驱动器在 RS-485 上使用 [Pfeiffer Vacuum 协议](https://manualshive.com/en/manual/pfeiffer/tc-110-pb/1534855?page=31)。

![涡轮泵经串口服务器接入网络。](figures/turbo_zh.png){width=100%}

1. D+ 接 D+，D− 接 D−。针号见您的驱动器手册。
2. 把串口服务器设为两线制 RS-485。波特率请查驱动器手册。
3. 同一条线上的每个驱动器需要各自的地址，1 到 255，在驱动器中设定。
4. 驱动器必须允许来自串口的命令，并且其 *motor pump* 参数必须为开。两者都在参数表中。

在 `mylab.yaml` 中写 `type: pfeiffer`，`channel` 就是地址。

在示例文件中，STOP ALL 不会停泵（`on_stop: keep`）。紧急情况下失去抽气只会让情况更糟。

## 安全电路 {#hardware-safety}

![此电路在电脑关机时也必须起作用。](figures/safety_zh.png){width=100%}

1. 急停按钮和门开关各有**两个**触点，按下或开门时断开。
2. 它们串联接入安全继电器的两个通道（PNOZ s4 上为 S11–S12 和 S21–S22）。
3. 继电器的安全触点切断高压机架的市电接触器和电源的联锁输入。
4. 一个备用触点告诉 WAGO 笼门已关，仅供显示。
5. 急停之后，必须有人按**复位**。

请由负责机械安全的人员设计或审查此电路。每月测试一次，并记录日期。

# 网络与安装

## 为实验室单独建一个小网络

![实验室网络与单位网络分开。](figures/network_zh.png){width=100%}

控制设备的密码很弱，甚至没有密码。请把它们放在独立的交换机上，绝不要接入互联网或单位网络。

1. 制作地址表。本书使用 `192.168.50.x`：电脑从 .2 起，WAGO 从 .11 起，串口服务器从 .21 起，电源从 .31 起，仪器从 .41 起。
2. 给电脑的第二块网卡设固定地址：

   ```sh
   nmcli device                     # 查看网卡名称，例如 enp3s0
   sudo nmcli connection add type ethernet ifname enp3s0 con-name lab \
        ipv4.method manual ipv4.addresses 192.168.50.2/24
   sudo nmcli connection up lab
   ```

3. **逐台**给设备设定地址：

| 设备 | 方法 |
|:--|:--|
| WAGO 750-362 | 正面的地址开关：1 至 254 设定地址最后一段。然后在耦合器网页中设定其余各段。[首次登录](https://support.gridx.ai/en/articles/626047-wago-750-362-fieldbus-coupler)为 `admin` / `wago`，请修改。拨动开关后需断电重启。 |
| Moxa NPort | 网页 `192.168.127.254` |
| iseg | 出厂地址 `192.168.16.221`；HPS 300/800 W 为 `192.168.16.13`；数据端口 10001 |
| 信号发生器 | 面板菜单 *Utility*、*LAN* 或 *I/O* |

   若设备仍是其他网段的地址，可给电脑临时加一个同网段地址，例如 `sudo ip address add 192.168.127.1/24 dev enp3s0`。

4. 用 `ping 192.168.50.11` 逐台测试。

## 一条命令完成安装

```sh
./install.sh
```

脚本会检查工具、下载固定版本、编译，并建立独立的 Python 环境。可以随时重复运行。

| 组件 | 版本 | 作用 |
|:--|:--|:--|
| [EPICS Base](https://github.com/epics-base/epics-base) | 7.0.10 | 核心：记录、IOC、`caget`、`caput` |
| [asyn](https://github.com/epics-modules/asyn) | R4-46 | 网络和串口连接 |
| [modbus](https://epics-modbus.readthedocs.io/) | R3-5 | WAGO 及其他 Modbus 设备 |
| [StreamDevice](https://github.com/paulscherrerinstitute/StreamDevice) | 2.8.26 | 使用文本或字节消息的仪器 |
| [autosave](https://github.com/epics-modules/autosave) | R6-0 | 记住设定值 |

## 或者手动安装 EPICS

如果想理解原理，请做一次。步骤与 `install.sh` 相同。官方指南在[这里](https://docs.epics-controls.org/en/latest/getting-started/installation-linux.html)。

**1. EPICS Base**

```sh
mkdir -p ~/epics && cd ~/epics
git clone --recurse-submodules -b R7.0.10 https://github.com/epics-base/epics-base base
make -C base -j4
```

**2. 告诉终端它的位置。** 把以下几行加入 `~/.bashrc`，然后打开新终端：

```sh
export EPICS_BASE=~/epics/base
export EPICS_HOST_ARCH=$($EPICS_BASE/startup/EpicsHostArch)
export PATH=$EPICS_BASE/bin/$EPICS_HOST_ARCH:$PATH
```

**3. 测试。** `softIoc` 是现成的 IOC。应看到提示符 `epics>`，输入 `exit` 退出。

**4. 驱动模块**

```sh
cd ~/epics
git clone -b R4-46  https://github.com/epics-modules/asyn
git clone -b R3-5   https://github.com/epics-modules/modbus
git clone -b 2.8.26 https://github.com/paulscherrerinstitute/StreamDevice stream
cat > RELEASE.local <<EOF
EPICS_BASE=$HOME/epics/base
SUPPORT=$HOME/epics
ASYN=$HOME/epics/asyn
MODBUS=$HOME/epics/modbus
CALC=
PCRE=
SNCSEQ=
IPAC=
SSCAN=
EOF
echo "TIRPC=YES" > asyn/configure/CONFIG_SITE.local
make -C asyn -j4 && make -C modbus -j4
make -C stream configure.install src.install
```

空白项用于关闭不需要的附加功能。没有它们，编译会因"找不到"而停止。

# 一小时学会 EPICS

如果只想使用系统，可跳过本章。如果想修改系统，请阅读。

![同一网络上的服务器（IOC）与操作界面（CWS）。图片：EPICS 文档，EPICS Open License。](pictures/epics_system.png){width=50%}

![IOC 内部。数据库保存记录，扫描器按时间运行它们，驱动程序与硬件通信。图片：EPICS 文档，EPICS Open License。](pictures/epics_ioc.png){width=60%}

![PV 不只是一个数字。](figures/pv_zh.png){width=100%}

## 您的第一个 IOC

编写文件 `first.db`：

```
record(ao, "DEMO:Set") {
    field(DESC, "Wanted voltage")
    field(EGU,  "V")
    field(DRVL, "0")
    field(DRVH, "100")
    field(FLNK, "DEMO:Double")
}
record(calc, "DEMO:Double") {
    field(INPA, "DEMO:Set")
    field(CALC, "A*2")
    field(HIGH, "150")
    field(HSV,  "MINOR")
}
```

如果您是用 `./install.sh` 安装的，请先在 lab-epics 文件夹中（两个终端都要）运行：`export PATH=$PWD/support/base/bin/linux-x86_64:$PATH`。

用 `softIoc -d first.db` 启动。在第二个终端中：

```
$ caput DEMO:Set 80
Old : DEMO:Set                       0
New : DEMO:Set                       80
$ caget -a DEMO:Double
DEMO:Double                    2026-12-25 03:56:47.233944 160 HIGH MINOR
$ caput DEMO:Set 500
Old : DEMO:Set                       80
New : DEMO:Set                       100
```

您刚刚看到了四个最重要的概念：

- **限值在 IOC 内部**（`DRVH`）。您要求 500，得到 100。任何界面都无法绕过。
- **记录可以相互链接。** 因为有 `FLNK`，写入 `DEMO:Set` 就会处理 `DEMO:Double`。
- **每个数值都带有报警状态。** `HIGH MINOR` 自动出现。
- **每个数值都带有时间。**

## 本系统使用的记录

| 记录 | 用途 | 重要字段 |
|:--|:--|:--|
| `ai`、`ao` | 数值输入、输出 | `EGU`、`PREC`、`HIHI`、`HIGH`、`LOW`、`LOLO`、`DRVH`、`DRVL` |
| `bi`、`bo` | 是/否输入、输出 | `ZNAM`、`ONAM`（两个状态的文字） |
| `mbbi` | 多种状态之一 | `ZRST`、`ONST` 等 |
| `calc` | 公式 | `INPA` 至 `INPL`、`CALC` |
| `calcout` | 带输出的公式 | `OOPT`（何时写出）、`OCAL`、`OUT` |
| `seq` | 按顺序多次写入 | `DOL1`、`LNK1` 等 |

`SCAN` 决定记录何时工作：`".2 second"`（定时）、`"I/O Intr"`（数据到达时）或 `"Passive"`（被请求时）。

## 严重程度：最重要的字段

| 严重程度 | 数值 | 含义 | 在本系统中 |
|:--|:--|:--|:--|
| NO_ALARM | 0 | 正常 | |
| MINOR | 1 | 请留意 | 琥珀色 |
| MAJOR | 2 | 请处理 | 红色 |
| INVALID | 3 | **数值不可信** | 紫色，阻止联锁放行 |

今后做任何 EPICS 工作都请遵守一条规则：*联锁必须同时检查严重程度和数值。* 当链接断开时，`calc` 记录会保留**旧值**，只是变为 INVALID。只比较数值，就是在比较过去。

## 电脑如何与设备对话

### Modbus TCP（WAGO）

![网线上实际传输的字节。](figures/modbus_zh.png){width=100%}

| 功能码 | 作用 | 用于 |
|:--|:--|:--|
| 1 | 读输出（位） | 数字输出回读，从地址 512 起 |
| 2 | 读输入（位） | 数字输入，从 0 起 |
| 4 | 读寄存器 | 模拟输入从 0 起，模拟输出回读从 512 起 |
| 5 | 写一位 | 一路数字输出 |
| 6 | 写一个寄存器 | 一路模拟输出 |

偏移 512（十六进制 200）是 [WAGO 特有的](https://epics.anl.gov/tech-talk/2012/msg00183.php)。当 EPICS 驱动的最后一个参数包含 `Wago` 时，驱动会自动处理。

### 网络文本（SCPI）

可以手动与仪器对话，这是最好的初步测试。安装 `netcat-openbsd` 后输入：

```
$ nc 192.168.50.41 5025
*IDN?
FREQ?
```

在 EPICS 中，由 StreamDevice 完成同样的事。以下就是一个完整的协议：

```
Terminator = LF;
get { out "\$1"; in "%f"; }
set { out "\$1 %.\$2f"; }
```

### iseg

取自 [iseg SCPI 指南](https://iseg-hv.com/download/SOFTWARE/isegSCPI/SCPI_Programmers_Guide_en.pdf) 3.3 版。通道从 0 计数，每行以 CR LF 结束。

| 您发送 | 它回答 | 含义 |
|:--|:--|:--|
| `:VOLT 1000,(@0)` | | 通道 0 设为 1000 V |
| `:VOLT ON,(@0)` | | 打开 |
| `:READ:VOLT? (@0)` | `1.00000E3V` | 设定值 |
| `:MEAS:VOLT? (@0)` | `0.99987E3V` | 测量值 |
| `:READ:CHAN:STATUS? (@0)` | 一个整数 | 本系统从第 3 位（数值 8）读取"已打开"。请用您的设备核对一次。 |

### TPG 真空规控制器

| 电脑发送 | 控制器回答 |
|:--|:--|
| `PR1` 和 CR | ACK、CR LF |
| ENQ（一个字节，05） | `0,+8.1000E-08` CR LF |

第一位数字是状态：0 正常，1 低于量程，2 高于量程，3 传感器错误，4 传感器关闭，5 无传感器，6 识别错误。本系统只接受 0。**因此低于量程同样会阻止联锁放行**，尽管这通常表示真空非常好。这是有意选择安全的一侧。

### VACOM ATMIGRAF

24 字节的数据帧，带 CRC-16 校验。IOC 会拒收校验错误的数据帧。

# 描述您的实验室

实验室的一切都在**一个文件** `mylab.yaml` 中。程序由它生成 EPICS 数据库、启动脚本、联锁、界面、网页、数据记录和模拟器。不要编辑 `build/` 中的文件。

## 设备

```yaml
devices:
  WAGO1:  {type: wago, address: "192.168.50.11:502", ioc: vacuum,
           ai: 8, di: 8, do: 8, verified: no}
  GAUGE2: {type: tpg,  address: "192.168.50.22:4001", ioc: vacuum, verified: no}
```

| 键 | 含义 |
|:--|:--|
| `type` | `wago`、`scpi`、`iseg`、`tpg`、`vacom` 或 `pfeiffer` |
| `address` | `"IP:端口"`，串口写 `"/dev/ttyUSB0@9600"`（WAGO 除外） |
| `ioc` | 由哪个服务器与它通信。一台设备只属于一个服务器。 |
| `ai`、`ao`、`di`、`do` | 实际安装的通道数（仅 WAGO） |
| `ending` | `scpi` 的行结束符：`lf`（省略时）、`cr` 或 `crlf` |
| `counts` | 模拟满量程对应的计数，省略则为 32767 |
| `verified` | 只有在您检查过该设备之后（第 10 章）才写 `yes` |

**需要几个 IOC？** 每个子系统一个。这样重启高压时不会影响真空。

## 通道

```yaml
groups:
  High voltage:
    HV:Mirror1:
      kind: supply
      device: WAGO2
      ao: 0                 # 设定电压的输出
      ai: 0                 # 测量电压的输入
      range: 5000           # 10 V 信号对应的电压
      max: 4200             # 操作者不能超过此值
      ramp: 200             # 每秒变化的伏数
      interlock: ["Pressure:Trap < 1e-5", "Cage:Closed == 1"]
```

| kind | 含义 | 设备类型 | 设置 |
|:--|:--|:--|:--|
| `supply` | 带升降速率的电压或电流 | wago、scpi、iseg | `range`、`max`、`ramp`；wago：`ao`、`ai`；iseg：`channel`；scpi：`set`、`read`、`output`、`current` |
| `valve` | 阀门，可带或不带到位开关 | wago | `do`、`opened`、`closed`、`travel` |
| `switch` | 继电器、泵、射频输出 | wago、scpi、pfeiffer | `do`、`set` 或 `channel`；`on_stop: keep`；`pulse: 5` 表示 5 秒后自动关闭 |
| `pressure` | 真空规 | wago、tpg、vacom | wago：`ai`、`gauge`（`pkr251`、`pkr361`、`tpr280`）；tpg：`channel` 1 或 2；`warn` |
| `analog` | 温度、流量、计数 | wago、scpi、pfeiffer | `from` 和 `to`，或 `scale`；`low`、`lolo`、`high`、`hihi`；pfeiffer：`read` = `speed`、`power`、`current` 或 `temperature` |
| `digital` | 触点 | wago | `di`、`labels`、`alarm_when` |
| `setting` | 仪器内保存的数值 | scpi | `set`、`min`、`max`、`decimals` |

电源的其他有用设置：

- `polarity: negative`：您输入和看到的都是正数，由程序发送负号（iseg 和 scpi）。
- `tolerance`：测量值允许偏差多少才报警（省略则为量程的 2 %）。
- `ramp_max`：操作者可选的最快速率（省略则为 `ramp` 的五倍）。
- `resolution`：若电源会取整，填写其实际最小步长。
- WAGO 电源若不写 `ai`，就没有测量：`VMon` 只是重复输出值。仅在确实没有电压监测时使用。

## 联锁

`interlock` 是最多五个条件的列表，必须**全部**满足。

- 写成 `名字 < 数字`，也可用 `>`、`<=`、`>=`、`==`。符号两侧留空格。
- 名字必须在文件中存在。拼写错误会被 `./lab check` 拒绝。
- 缺失或无效的数值按**不满足**处理。
- 如果另一个服务器超过 3 秒没有消息，该条件即为不满足。

![一个输出可能的状态。](figures/states_zh.png){width=100%}

系统内置三条规则：

1. **启动 IOC 不改变任何东西。** 程序先读取硬件，再从该状态继续。
2. **绝不重发旧命令。** WAGO 断电后，其输出保持关闭，直到有人重新打开。
3. **触发后会锁定。** 输出立即归零，必须由人重新打开。

## Overview 页面上的图

```yaml
beamline:
  - {draw: source,   name: "Ion source", pressure: Pressure:Source, inside: [HV:Source]}
  - {draw: lens,     name: "Einzel lens", channel: HV:Einzel}
  - {draw: valve,    name: "Gate valve", channel: Valve:Gate}
  - {draw: chamber,  name: "MR-TOF", pressure: Pressure:Trap, pump: Pump:Trap,
                     inside: [HV:Mirror1, HV:DriftTube, HV:Mirror2]}
  - {draw: detector, name: "MCP", channel: HV:MCP, signal: Detector:Counts}
```

各部件从左到右显示。省略这一节时，程序会自动画一张简图。

## 操作流程

操作流程是固定的步骤列表，使每次启动都按同样的方式进行。

```yaml
procedures:
  High voltage up:
    steps:
      - ask: "高压笼内没有人，门已关好？"
      - wait: "Pressure:Trap < 1e-6"
        within: 600                       # 秒，超时则放弃
      - set: {HV:MCP: 0}
      - on: [HV:Source, HV:MCP]
      - set: {HV:Source: 2000}
      - climb: {channel: HV:MCP, to: 1500, step: 100, hold: 30}
    if_it_fails:
      - off: [HV:MCP, HV:Source]
```

| 步骤 | 作用 |
|:--|:--|
| `ask` | 显示问题并等待人回答 |
| `wait` | 等待条件满足，最多 `within` 秒（省略则为 600） |
| `on`、`off` | 开关，然后检查是否真的动作 |
| `set` | 设定数值，然后等待到达 |
| `climb` | 缓慢升高一台电源；`hold` 为每一步的停留时间 |
| `pause` | 等待若干秒 |

操作流程的权限不超过操作者：限值、升降速率和联锁仍然有效。如果某一步失败，或它打开的某个输出又关闭了，流程就停止，然后执行 `if_it_fails`。

**电源会记住上一次的数值。** 缓慢 `climb` 之前，要像上面那样先设为 0。否则一打开就会直接升到旧电压。

## 向手机或邮箱发送通知

![监视程序。](figures/watch_zh.png){width=100%}

```yaml
alerts:
  after: 10                 # 问题须持续的秒数
  repeat: 60                # 多少分钟后再次提醒，0 = 不提醒
  webhook: $LAB_WEBHOOK
```

示例使用 [ntfy](https://docs.ntfy.sh/publish)，这是一项带手机应用的免费服务：

1. 安装应用，订阅一个又长又随机的主题名。知道名字的人都能读到内容，所以要像密码一样保管。
2. 在 `mylab.yaml` 旁边新建文件 `secrets.env`，写一行：`LAB_WEBHOOK=https://ntfy.sh/您的长随机名称`
3. 运行 `./lab alert-test`。
4. 运行 `./lab restart`。

使用 Slack 或 Mattermost 时，加上 `format: slack`，并填写其 incoming web hook 地址。使用邮件时，参考示例文件中的写法；密码同样放在 `secrets.env` 中。

通知内容会离开您的单位，请先确认单位是否允许。实验室网络需要有对外出口；若没有，请使用单位的邮件服务器。

只发送红色和紫色状态，不发送警告。模拟模式下不会真的发送，但日志中会写明本应发送的内容。**通知只是辅助，不是安全装置：**电脑或网络失效时，什么都不会发出。

## 检查并启动

```sh
./lab check          # 查找错误并说明
./lab restart        # 使用新文件，仍为模拟
./lab gui
```

`check` 能发现的错误示例：

```
Please fix mylab.yaml:
  - HV:Mirror1: interlock uses 'Pressure:Tarp', which is not a channel in this file.
  - HV:Mirror2: WAGO2 ao 0 is already used by HV:Mirror1.
```

意思是：联锁用到的 `Pressure:Tarp` 在文件中不存在；WAGO2 的 ao 0 已被 HV:Mirror1 使用。

# 第一次通电

慢慢来，一次一台设备，并且**不要**把高压接到电极。请打印本章并填写表格。

## 第一步：电脑能找到设备吗？

```sh
./lab probe --hardware
```

此命令只读取，从不改变输出，因此在设备标为 `verified` 之前就可以使用。

```
  WAGO1      ok    coupler 750-362, fitted: 0 ao, 8 ai, 8 do, 8 di
  WAGO2      FAIL  ... CHECK: ai is 16 in mylab.yaml but 12 on the rail
  HVPS1      FAIL  no answer in 2 s. Wrong address, box off, cable, or already in use by an IOC?
```

（前几行来自模拟器。模块数量取自耦合器的状态寄存器，尚未在真实 WAGO 上试过。如果数量看起来不对而导轨是对的，请以导轨为准。）

## 第二步：每个输入都正确吗？

1. 将该设备设为 `verified: yes`。其他设备及其通道暂时从文件中移除，或先完成所有设备的探测。
2. 运行 `./lab start --hardware`，再打开 `./lab gui --hardware`。标志必须显示 **REAL HARDWARE**。
3. 真实地改变每个输入，并与独立仪表比较。

| 输入 | 我做了什么 | 独立仪表 | 界面 | 正确？ |
|:--|:--|:--|:--|:--|
| Pressure:Trap | 大气中 | 万用表 8.6 V | | |
| Cage:Closed | 打开门 | | | |
| | | | | |

## 第三步：每个输出都正确吗？

从量程的 1 % 开始，然后 10 %，再到 50 %。

| 输出 | 设定 | 电源显示 | 界面（VMon） | 正确？ |
|:--|:--|:--|:--|:--|
| HV:Mirror1 | 50 V | | | |
| HV:Mirror1 | 500 V | | | |

如果处处都差同一倍数，说明 `range` 有误。如果只有测量值不对，请检查电源的监测输出。

## 第四步：每个联锁真的有效吗？

**真实地**制造每种故障。只在脑中想象的测试不算测试。

| 测试 | 预期 | 实际 | 日期 |
|:--|:--|:--|:--|
| 让压强超过限值（微量漏气） | 输出为 0，*Tripped* | | |
| 关闭真空规 | *no valid data*，输出为 0 | | |
| 打开高压笼门 | 硬件切断高压；界面显示 *Tripped* | | |
| **在电脑关机时**按急停 | 高压关闭 | | |
| 停止真空服务器：`./lab stop vacuum --hardware` | 数秒内高压为 0 | | |
| 拔掉 WAGO 网线 | 若已设看门狗，输出为 0 | | |
| 关闭阀门气源 | 超过行程时间后显示 *Fault* | | |

## 第五步：只允许您的控制电脑操作

```yaml
control_hosts: ["192.168.50.2", "192.168.50.3"]
```

其他电脑就只能读取，不能写入。EPICS 比较的是真实 IP 地址，而不是电脑自称的名字。

## 第六步：开机自动启动

```sh
./lab services --hardware
```

该命令为每个 IOC 生成一个服务文件，并显示安装它们的三条命令。IOC 崩溃后会自动重启，重启不会改变您的电压。

# 日常操作

## 界面

| 页面 | 快捷键 | 用途 |
|:--|:--|:--|
| Overview（总览） | Ctrl+1 | 一眼看清全局；点击部件看详情 |
| Control（控制） | Ctrl+2 | 设定数值、开关 |
| Trends（趋势） | Ctrl+3 | 回看最多 7 天，保存为 CSV |
| Alarms（报警） | Ctrl+4 | 看哪里有问题，**以及该怎么办** |
| Interlocks（联锁） | Ctrl+5 | 看哪个条件阻止了哪个输出 |
| Procedures（操作流程） | Ctrl+6 | 启动固定的步骤列表 |
| Scan（扫描） | Ctrl+7 | 逐步改变一个数值并记录信号 |
| Tune（调节） | Ctrl+8 | 寻找多个数值的最佳组合 |
| Snapshots（快照） | Ctrl+9 | 保存和恢复一组设定值 |
| Logbook（日志） | | 查看发生了什么，并写笔记 |
| Devices（设备） | | 看哪台设备没有应答 |
| Setup（设置） | | 修改 `mylab.yaml`，边输入边检查 |

![出现两个故障后的 Control 页面。右侧文字说明每个输出需要什么。](screens/control_trip.png){width=100%}

**设定数值。** 输入后按**回车**。琥珀色边框表示*已输入但未发送*。不按回车离开输入框，则放弃输入。

**颜色。** 灰色为空闲，蓝色为工作中；琥珀色为警告，红色为报警，紫色表示数值不可信。

![点击名字打开详情窗口。](screens/faceplate.png){width=52%}

**通道很多？** 在 Control 页面顶部的输入框中输入几个字母，例如 `mirror`。

**STOP ALL** 把所有电源设为 0 并关闭各输出，标有 `on_stop: keep` 的除外。之后点 *Release STOP*，再逐个重新打开。它只是软件按钮，墙上的红色蘑菇头按钮才是真正的急停。

## 报警

![每条报警都附有建议。](screens/alarms.png){width=100%}

![联锁表：叉号表示该条件阻止了这一行的输出。](screens/interlocks.png){width=100%}

## 趋势

![不同单位分别作图。曲线中断表示当时没有有效数据。](screens/trends.png){width=100%}

## 扫描

选择要步进的量、范围、点数和信号。扫描会等电压到位，再多等一会儿，对读数取平均，然后继续。如果电源触发联锁或数据丢失，扫描会自动停止；无论如何都会恢复原来的设定值。

```sh
./lab scan HV:Einzel 600 1100 26 Detector:Counts --settle 1 --average 5
```

**该等多久？** 要比系统中最慢的部分更久，包括电源、电极和探测器。如果向上扫描和向下扫描的曲线不同，请延长等待时间。

误差棒是每个点读数的标准误差，只包含噪声，不包含漂移或校准误差。

## 在界面上运行操作流程

![操作流程开始前先提问。](screens/procedure_ask.png){width=100%}

在左侧选择流程，点 *Start procedure*。表格显示当前步骤。末尾的灰色行只在失败时执行，点 *Stop procedure* 时也会执行。在终端中：`./lab procedure "High voltage up"`。

## 同时调节多个数值

![在模拟器中自动调节两个电压。圆点为测量值，折线为目前最佳值。](screens/tune.png){width=100%}

1. 先打开电源，并获得一些信号。没有信号就无从判断方向。
2. 最多选择四个数值，并为每个数值填写范围。程序不会超出这些范围。
3. 选择信号，点 *Start*。

程序尝试一些点，向更好的方向移动，接近峰顶时减小步长（Nelder-Mead 方法）。最后，它用更多读数重新测量起点和最佳点。**只有当改善超过不确定度的两倍时，才保留新数值。** 否则恢复原来的数值。

它找到的是起点附近的峰，未必是最高的峰。请换一个起点再试，或先做一张二维图。

![两个电压的二维图：测量每一种组合。](screens/map.png){width=100%}

二维图很费时间：20 × 20 个点、每点 4 秒，需要 27 分钟。在终端中：

```sh
./lab tune Detector:Counts HV:Einzel=600..1100 HV:Source=1700..2300 --points 60
./lab map HV:Einzel 700 1000 7 HV:Source 1800 2200 5 Detector:Counts
```

## 快照

![加载之前先比较。](screens/snapshots.png){width=100%}

束流状态良好时保存一份快照。快照包含设定值和升降速率，**绝不会打开任何东西**。文件在 `data/snapshots/`，是可读文本。

## 日志

![报警、命令和您的笔记都在同一张列表中。](screens/logbook.png){width=100%}

监视程序记录每次跳闸和状态变化，夜间不开界面时也一样。界面记录谁设定了什么。您来写原因，例如：*更换了 MCP*。条目不能删除或修改；写错了就再写一条更正。

由您自己的脚本改变的数值会出现在记录数据（Trends）中，但日志里没有操作者姓名。

```sh
./lab note "Beam time starts, 85Rb"
./lab logbook --hours 48 tripped > trips.csv
```

## Setup 页面

![联锁中的拼写错误立即被发现。](screens/setup_error.png){width=100%}

您可以用任何编辑器或在此页面修改 `mylab.yaml`。输入时即进行检查，只有没有错误的文件才能保存。*Insert an example* 可插入一行示例。旧版本保存在 `data/config/`。修改在 `./lab restart` 之后生效。

## 用手机查看

`mylab.yaml` 中的 `web: 8080` 会在 `http://192.168.50.2:8080` 提供一个网页，显示所有数值，但不能修改任何内容。它没有密码，请只在实验室网络内使用。

![网页。](screens/web.png){width=62%}

## 全部命令

| 命令 | 作用 |
|:--|:--|
| `./lab check` | 读取 `mylab.yaml` 并报告错误 |
| `./lab start`、`stop`、`restart`、`status` | 全部，或只操作一部分：`./lab restart hv` |
| `./lab gui` | 打开界面，可同时打开多个 |
| `./lab demo` | 模拟器和界面一起启动 |
| `./lab probe` | 测试与每台设备的连接 |
| `./lab history HV:Mirror1:VMon --hours 8 > data.csv` | 导出已记录的数据 |
| `./lab snapshot save 名称`、`list`、`compare 名称`、`load 名称` | 设定值快照 |
| `./lab scan ...` | 在终端中扫描 |
| `./lab simulate ...` | 在模拟器中制造故障 |
| `./lab tune ...`、`./lab map ...` | 在终端中调节和绘制二维图 |
| `./lab procedure "名称"` | 运行操作流程；不写名称则列出全部 |
| `./lab note "文字"`、`./lab logbook` | 写笔记，导出日志 |
| `./lab sheets` | 可打印的接线表和测试记录，中英文 |
| `./lab backup 文件夹` | 打包配置、数据和日志 |
| `./lab alert-test` | 发送一条测试通知 |
| `./lab import 文件夹 --out new.yaml` | 转换旧的 WAGO 文件（第 14 章） |
| `./lab services --hardware` | 生成开机启动文件 |
| `./lab-test` | 全部 71 项测试，约 10 分钟 |

操作真实设备时加上 `--hardware`。不加则所有命令都使用模拟器。

# 数据、脚本与备份

## 数据在哪里

| 文件夹 | 内容 |
|:--|:--|
| `data/hardware.sqlite` | 所有测量值和命令 |
| `data/hardware_logbook.sqlite` | 日志 |
| `data/scans/` | 每次扫描、二维图或调节一个 CSV 文件 |
| `data/snapshots/` | 已保存的设定值 |
| `data/exports/` | 从 Trends 保存的 CSV 文件 |

数值变化时记录，每秒最多一次，每分钟至少一次。连接中断会记录为 *disconnected*，因此旧数据不会看起来像新数据。

**旧数据会被精简。** 超过 `keep_days`（示例为 60 天）之后，每分钟只保留最低值、最高值和最严重的状态，因此短暂的尖峰多年后仍然可见。若要永久保留全部细节，请填一个很大的数字，并准备大容量硬盘。可用空间低于 2 GB 时，日志会发出警告。

## 您自己的 Python 脚本

```python
import epics                                  # 本文件夹中使用 .venv/bin/python

pressure = epics.caget("LAB:Pressure:Trap")
if pressure is not None and pressure < 1e-6:
    epics.caput("LAB:HV:Einzel:VSet", 850, wait=True)

def changed(pvname=None, value=None, severity=0, **more):
    print(pvname, value, "INVALID" if severity == 3 else "")

pv = epics.PV("LAB:Detector:Counts", callback=changed, form="time")
```

限值和联锁对脚本同样有效，因为它们在 IOC 内部。

在模拟模式下，要告诉脚本模拟服务器在哪里：

```sh
export EPICS_CA_AUTO_ADDR_LIST=NO
export EPICS_CA_ADDR_LIST="127.0.0.1:5100 127.0.0.1:5102 127.0.0.1:5104"
```

## 备份

```sh
./lab backup /media/backup
```

该命令生成一个文件，包含 `mylab.yaml`、全部记录数据、日志、快照和扫描结果。系统运行时也可以执行，并会先检查数据库。`secrets.env` 有意不包含在内，请存放在密码管理器中。

备份文件夹应在**另一台机器**上，每周备份一次。若要每周日 03:00 自动运行，输入 `crontab -e` 并加入下面一行，路径改成您自己的：

```
0 3 * * 0  /home/lab/lab-epics/lab backup /mnt/other-pc/lab
```

**恢复：** 安装 lab-epics，停止运行，在其文件夹中解压备份（`tar xzf lab_backup_....tar.gz`），再启动。请在真正需要之前先演练一次。

## 实验室扩大以后

| 需求 | 工具 |
|:--|:--|
| 多年数据、大量 PV | [EPICS Archiver Appliance](https://epicsarchiver.readthedocs.io/en/stable/sysadmin/quickstart.html)；`build/hardware/channels.csv` 就是它的 PV 列表 |
| 用鼠标绘制界面、电子日志、报警服务器 | [Phoebus / CS-Studio](https://control-system-studio.readthedocs.io/en/latest/) |

两者使用相同的 PV，本系统无需任何改动。

![Phoebus Data Browser，显示两个数值。图片：Phoebus 文档，Eclipse Public License 1.0。](pictures/phoebus_databrowser.png){width=78%}

![Phoebus 的报警系统：由服务器监视 PV 并通知所有界面。它需要 Kafka，只有大型实验室才值得投入。图片：Phoebus 文档，Eclipse Public License 1.0。](pictures/phoebus_alarm.png){width=32%}

![带图片和表格的电子日志。图片：Phoebus 文档，Eclipse Public License 1.0。](pictures/phoebus_log.png){width=72%}

# 扩展系统

## 情形一：已知类型的设备

只需编辑 `mylab.yaml`。多数仪器属于这一类，因为 `scpi` 适用于任何通过网络或串口应答文本的设备。

**示例：自制温度计**

![Arduino UNO R4 WiFi 与 TMP36 传感器。](figures/arduino_zh.png){width=100%}

![开发板实物图。电源和模拟引脚在下方，数字引脚在上方。图片：Arduino 文档，CC BY-SA 4.0。](pictures/arduino_unor4.png){width=45%}

![Uno R4 WiFi 的全部引脚。图片：Arduino 文档，CC BY-SA 4.0。](pictures/arduino_pinout.png){width=88%}

1. 按图接线。TMP36 接反会发烫，请立即断电。
2. 在 [Arduino 软件](https://docs.arduino.cc/tutorials/uno-r4-wifi/cheat-sheet)中打开 `extras/arduino_thermometer/arduino_thermometer.ino`，填写 Wi-Fi 名称和密码并上传。（此程序尚未在真实开发板上试过。）
3. 手动测试：`nc 192.168.50.61 5025`，然后输入 `TEMP?`。
4. 加入以下几行并重启：

   ```yaml
   # 在 devices 下：
     ARD1: {type: scpi, address: "192.168.50.61:5025", ioc: rf, verified: no}
   # 在 groups 的 Monitoring 下：
       Temp:Room: {kind: analog, device: ARD1, read: "TEMP?", unit: degC,
                   decimals: 1, high: 28, sim: 22}
   ```

新数值随即出现在界面、趋势、记录和网页中，也可用于联锁。

**使用自己语言的仪器。** 有些仪器查询时不是重复命令。这时写出完整文本，`{}` 是数字的位置。下例用于 SRS DG645 [延时发生器](https://epics-modules.github.io/delaygen/dg645)：

```yaml
devices:
  DELAY1: {type: scpi, address: "192.168.50.43:5025", ioc: rf, ending: crlf, verified: no}
groups:
  Timing:
    Delay:Capture: {kind: setting, device: DELAY1, send: "DLAY 2,0,{}", ask: "DLAY?2",
                    answer: "0,{}", unit: s, min: 0, max: 0.01, decimals: 9}
```

含义：把通道 2（输出 A）设为通道 0（T0）之后若干秒。

## 情形二：新的真空规曲线

在 `labepics/model.py` 的 `GAUGES` 中加一行：公式（A 为电压）、单位、最低和最高有效电压。

```python
"mygauge": ("10**(A-5.5)", "mbar", 2.2, 8.55),
```

绝不要省略有效范围。正是它能发现真空规已关闭。

## 情形三：新的通信协议

对于使用自有协议的设备，请以 `tpg` 为样板，需要五处小修改：

| 文件 | 修改 |
|:--|:--|
| `ioc/labIocApp/Db/NEW.proto` | 发送什么、返回什么 |
| `ioc/labIocApp/Db/NEW.template` | 记录及其单位和报警 |
| `labepics/model.py` | `DEVICE_TYPES` 中的类型及其设置 |
| `labepics/generate.py` | `_records` 中的一个分支 |
| `labepics/sim.py` | 一个像设备那样应答的类 |

然后在 `tests/test_system.py` 中加一项测试。**在设备到货之前先写模拟器**，这样大多数错误在书桌前就能发现。

## 情形四：界面上的新页面

在 `labepics/gui/pages.py` 中写一个类，并加入文件末尾的 `PAGES` 列表。页面可见时，`refresh()` 每秒调用五次。`self.hub.value("Pressure:Trap")` 可取得任意数值。

## 情形五：电机

电机需要三样东西：带独立电源的**驱动器**；不依赖任何程序就能让电机停下的**限位开关**；任何时候都有效的**停止命令**。

![步进电机、驱动器与独立电源。各处的地相连，电机电流不经过 Arduino。图片：Arduino 文档，CC BY-SA 4.0。](pictures/arduino_stepper.png){width=48%}

在 `mylab.yaml` 中，电机是一个 `scpi` 设备：一个 `setting` 设定位置，一个 `analog` 读实际位置，一个命令用于停止。限位由 Arduino 自己检查。轴数很多时，请使用 [EPICS motor 模块](https://github.com/epics-modules/motor)，本系统未包含它。

## 情形六：用 Raspberry Pi 作助手

![Raspberry Pi 4 Model B。图片：Raspberry Pi 文档，CC BY-SA 4.0。](pictures/raspberry_4b.jpg){width=52%}

![Raspberry Pi 的引脚，只能承受 3.3 V。图片：Raspberry Pi 文档，CC BY-SA 4.0。](pictures/raspberry_gpio.png){width=78%}

这是一台小型 Linux 计算机，适合作墙上显示屏、远处角落的串口网关，或观察束斑的相机。EPICS Base 可在 ARM 处理器的 Linux 上编译，因此服务器应该也能运行。**我没有测试过。** 第一次编译会比在电脑上慢得多。凡是整天写数据的用途，请用固态硬盘代替存储卡。

![可更换镜头的相机模块。图片：Raspberry Pi 文档，CC BY-SA 4.0。](pictures/raspberry_camera.jpg){width=70%}

## 后续设想

| 设想 | 方法 |
|:--|:--|
| 飞行时间谱 | 高速数据采集保持独立，只把计数率、运行编号和状态发布为 PV |
| 磁场、NMR 探头 | 通过串口使用 `scpi` |
| 气体流量控制器 | `scpi`，或 WAGO 的 `ao` 和 `ai` |
| WIENER MPOD 机箱 | 配 iseg 控制器时可自行提供 EPICS；否则需要 SNMP 驱动，本系统**不含**该驱动 |
| GPIB 仪器 | 驱动（VXI-11）已编译在内，但 `mylab.yaml` 尚不支持 |
| 中文界面 | 所有文字都在 `labepics/gui/` 中；手册已有中文版 |
| 束斑、相机 | 使用 EPICS 模块 areaDetector，作为独立服务器 |

每次修改后请运行 `./lab-test`。

# 原 IGISOL 文件 {#old}

仓库 `epics_bk` 中有较早的服务器文件。我把原始数据库不加修改地载入独立的 EPICS 7.0.10 服务器并进行了测试，其中两个存在涉及安全的缺陷。**实验室正在使用的文件可能不同，请先在现场核对。**

修复后的版本在 `old-igisol-fixes/repaired/`。脚本 `old-igisol-fixes/run_test.sh` 会对比新旧两版：

| 阱偏转器：继电器会动作吗？ | 原版 | 修复后 |
|:--|:--|:--|
| 所有电源为 0 V（应当切换） | 切换 | 切换 |
| 所有电源为 5000 V | **切换** | 不动 |
| 仅 QPR+、QPR−、QPS+、QPS− 之一为 5000 V | **切换** | 不动 |
| 仅 Line 为 5000 V | **切换** | 不动 |
| 0 V，但有一台电源读不到 | **切换** | 不动 |

| 阀门联锁：这一侧正常吗？ | 原版 | 修复后 |
|:--|:--|:--|
| 10^-7^ mbar | Ok | Ok |
| 大气 | too high | too high |
| 真空规关闭（0 V） | **Ok** | too high |
| 灯丝断裂（10 V） | too high | too high |

**偏转器锁定失效的原因。** 它读取 `Trap:QPR:VMon` 和 `Trap:QPS:VMon`，而电源现在的名字是 `QPR+`、`QPR-`、`QPS+` 和 `QPS-`。只要有一个链接断开，`calc` 记录就完全不计算，因此连 `Line` 电压也被忽略。如果另有服务器仍提供旧名字，锁定可能有效。

## 您的实验室草稿

`./lab import` 读取旧的 WAGO 文件（`.substitutions` 和启动脚本），并写出 `mylab.yaml`。我把它用于 `epics_bk`，结果含有真实的网络名称，因此不放在这个公开版本中。您可以重新生成：

| 项目 | 数量 |
|:--|--:|
| 已转换的通道 | 400 |
| WAGO 站 | 18 |
| 草稿中没有联锁的输出 | 243 |
| 需要您决定的事项 | 104 |

```sh
./lab import epics_bk --out igisol.yaml       
./lab --config igisol.yaml demo                # 在模拟器中运行整个草稿
```

请先阅读 `igisol_report_ZH.md`。程序只转换确定的内容，其余列入报告。许多旧联锁写在带有自身逻辑的单独文件中，因此草稿里**没有**这些联锁，并标有 `NO INTERLOCK`。所有设备保持 `verified: no`，所以草稿不能在真实硬件上启动。`ramp` 数值是我的估计（每秒量程的 5 %），因为旧文件中没有。

**有一处需要核对。** 在 `cooler.substitutions` 中，两个输出使用同一个继电器触点（`Cooler_platform_DO`，编号 0）：`RFQ:BendToTrapRelaySet` 和 `Cooler:PlatformISEG:Power`。如果两者都在使用，切换其中一个也会切换另一个。

## 修复正在运行的系统

**步骤：** 复制现场文件，与 `original/` 比较，采用标有 `REPAIRED` 的行，在没有束流时重启服务器，并用略高于 50 V 的低电压测试。

# 出现问题时

先运行 `./lab status`，再看 **Alarms** 页面，那里对每个问题都有建议。

| 现象 | 可能原因 | 处理方法 |
|:--|:--|:--|
| 服务器名旁显示 *no connection* | IOC 未运行 | `./lab start`，然后查看 `build/sim/run/名称.log`（或 `build/hardware/run/`） |
| 某只真空规显示 *no valid data* | 真空规关闭、超量程、插头 | 测量信号：低于 0.5 V 表示没有供电 |
| 一台设备的所有通道都无数据 | 网络、供电、地址错误 | `ping`，然后 `./lab probe 名称 --hardware` |
| probe 提示 "already in use" | IOC 占用了唯一的连接 | 先停止该 IOC |
| *Tripped* 且无法打开 | 某个条件不满足 | 在 Interlocks 页面找叉号 |
| 阀门显示 *Fault* | 未到达到位开关 | 压缩空气、到位开关、`travel` |
| 电压跳回旧数值 | 电源没有接受该值 | 电源自身限值；是否处于远程控制？ |
| VMon 差一个固定倍数 | `range` | 核对电源量程 |
| VMon 噪声大 | 接地、电缆 | 屏蔽只在一端接地；远离高压电缆 |
| 压强略有偏差，且随阀门或泵的开关变化 | 信号以 24 V 地为参考 | 用真空规 3 脚，不是 5 脚 |
| `caget` 找不到 PV，但 IOC 在运行 | 程序在错误的网络上查询 | 见第 12.2 节的变量；检查防火墙端口 5064 和 5065 |
| "Identical process variable names on multiple servers" | 同一 IOC 运行了两份 | 在每台电脑上运行 `./lab status` |
| 界面打不开，提示含 "xcb" | 缺少库 | `sudo apt install libxcb-cursor0` |
| 编译停在 "rpc.h" | 缺少 libtirpc | 重新运行第 2 章的 `apt` 命令 |

**直接询问 IOC。** 在前台运行 IOC，并在提示符下输入：

```
$ ./lab stop hv
$ ioc/bin/linux-x86_64/labIoc build/sim/hv/st.cmd
hv> dbpr LAB:HV:Mirror1:Out 3
hv> asynReport 1
hv> asynSetTraceMask HVPS1 0 9
hv> asynSetTraceIOMask HVPS1 0 2
```

`dbpr` 显示一条记录。最后两行会显示与 `HVPS1` 交换的每个字节，能解答大多数仪器问题。用 `asynSetTraceMask HVPS1 0 1` 停止显示。

**向谁请教：** EPICS 邮件列表 [tech-talk](https://epics.anl.gov/tech-talk/) 有二十年的问答，那里的人也很友善。

# 参考资料

## 检查清单

**每天：** 压强正常吗？有报警吗？磁盘空间够吗？

**每月：** 按一次急停。在低电压下打开门。关闭一只真空规，确认联锁触发。复制数据。

**每次改动接线或 `mylab.yaml` 之后：** 运行 `./lab check`，再对改动过的部分重做第 10 章的测试。

## 术语

| 术语 | 含义 |
|:--|:--|
| AI、AO、DI、DO | 模拟/数字 输入/输出，以控制系统为参照 |
| CRC | 用于判断消息是否完整无误的校验数 |
| DIN 导轨 | 机柜中用来卡装模块的金属导轨 |
| 前级管路 | 涡轮泵与前级泵之间的管道 |
| MCP | 微通道板，一种离子探测器 |
| Modbus | 读写数值的简单工业通信语言 |
| MR-TOF | 多次反射飞行时间质谱仪 |
| RFQ | 射频四极装置，此处用作冷却聚束器 |
| SCPI | 仪器的标准文本命令 |
| SHV | 安全型高压连接器 |
| 看门狗 | 一段时间无人联系时关闭输出的机制 |

## 图片许可

| 标记 | 来源 | 许可 |
|:--|:--|:--|
| Arduino | [Arduino 文档](https://github.com/arduino/docs-content) | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) |
| Raspberry Pi | [Raspberry Pi 文档](https://github.com/raspberrypi/documentation) | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) |
| EPICS | [EPICS 文档](https://github.com/epics-docs/epics-docs) | EPICS Open License |
| Phoebus | [Phoebus](https://github.com/ControlSystemStudio/phoebus) | Eclipse Public License 1.0 |
| 其余全部 | 为本书绘制的图和截取的界面 | 属于您 |

有标记的图片只做了缩小。转交他人时请保留许可说明。

## 来源

核对日期：2026 年 12 月 25 日。标 * 的页面读过部分内容或搜索摘要，其余仅作为链接目标列出。

| 主题 | 来源 |
|:--|:--|
| EPICS 安装 | [docs.epics-controls.org](https://docs.epics-controls.org/en/latest/getting-started/installation-linux.html)* |
| Modbus 驱动与 WAGO 说明 | [epics-modbus.readthedocs.io](https://epics-modbus.readthedocs.io/)*、[tech-talk 2012](https://epics.anl.gov/tech-talk/2012/msg01088.php)* |
| StreamDevice | [paulscherrerinstitute.github.io/StreamDevice](https://paulscherrerinstitute.github.io/StreamDevice/) |
| WAGO 750-362 | [产品页](https://www.wago.com/750-362)*、[设置指南](https://support.gridx.ai/en/articles/626047-wago-750-362-fieldbus-coupler)* |
| WAGO 750-457 | [手册](https://www.wago.com/wagoweb/documentation/750/eng_manu/modules/m07500457_00xx0000_0en.pdf)* |
| WAGO 看门狗 | [750-341 手册第 152 页](https://www.manualslib.com/manual/1609840/Wago-750-341.html?page=152)* |
| PKR 361 | [手册 BG 5164](https://www.ajvs.com/library/Pfeiffer_Vacuum_PKR_361_IKR_361.pdf)* |
| PKR 251 | [手册](https://wiki.physics.wisc.edu/yavuz/images/e/ee/PKR251_manual_2008-04.pdf)* |
| TPR 280 | [手册](https://www.scribd.com/document/459795485/PFEIFFER-TPR-280-pdf)* |
| TPG 361/362 | [协议 BG 5510](https://www.oir.caltech.edu/twiki_oir/pub/Palomar/ZTF/PressureGauge/TPG_361_Communications_Protocol_Manual.pdf)* |
| TC 110 驱动器 | [手册](https://www.idealvac.com/files/brochures/Pfeiffer_TC_110_Operating_Instructions.pdf)*、[信号说明](https://manualshive.com/en/manual/pfeiffer/tc-110-pb/1534855?page=17)* |
| iseg 命令 | [SCPI 指南 3.3](https://iseg-hv.com/download/SOFTWARE/isegSCPI/SCPI_Programmers_Guide_en.pdf)* |
| Moxa NPort | [快速指南](https://www.moxa.com/getmedia/52728e78-d95c-468d-9cd7-7dfc478dad88/moxa-nport-5100-series-qig-v4.3.pdf)*、[TCP Server 模式](https://www.moxa.com.cn/getmedia/b7cfb9b4-0694-41c0-829e-f078d6c947a1/moxa-tcp-server-mode-for-nport-tech-note-v2.0.pdf)* |
| 端口 5025 | [Keysight](https://www.keysight.com/hk/en/lib/resources/user-manuals/direct-instrument-connection-using-lan-572739.html)* |
| PNOZ s4 | [数据手册](https://www.farnell.com/datasheets/1679412.pdf)*、[概览](https://www.pilz.com/en-INT/products/relay-modules/safety-relays-protection-relays/pnozsigma-safety-relays)* |
| Pfeiffer 协议 | [报文](https://manualshive.com/en/manual/pfeiffer/tc-110-pb/1534855?page=31)*，[参数](https://manualshive.com/en/manual/pfeiffer/tc-110-pb/1534855?page=21)* |
| SRS DG645 | [EPICS 模块说明](https://epics-modules.github.io/delaygen/dg645)*，[手册](https://thinksrs.com/downloads/pdfs/manuals/DG645m.pdf)，[产品页](https://thinksrs.com/products/dg645.html)* |
| ntfy | [发送通知](https://docs.ntfy.sh/publish)* |
| Arduino UNO R4 WiFi | [网络示例](https://docs.arduino.cc/tutorials/uno-r4-wifi/wifi-examples)* |
