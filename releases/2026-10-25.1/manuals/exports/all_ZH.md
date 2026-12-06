# EPICS实验室完整手册

手册版本 2026-10-25.1。本手册用于模拟学习与参考。实际 IOC/客户端检查、文档页面检查与实物调试各自保留独立证据，请查阅当前交接和验证记录。合成模型观察与 ACK 不是独立实物测量。

本书包含全部75本主题手册：八本操作指南、41个套件案例、含九个预设的三个实验室设备族、三个引导Studio项目、12本旧服务器指南及八本系统/安装/采购/设备指南。先保存一次虚拟结果，再按系统搭建章节推进。实物调试与来源审查采用独立证据；缺少的源码案例3仍为清单缺口。

## 目录

1. [从这里开始：第一次实验与保存](#manual-start-here)
2. [安装与环境搭建](#manual-installation)
3. [电子学、接口与 EPICS 基础](#manual-fundamentals)
4. [控制、操作、记录与分析](#manual-operation-recording)
5. [设备、协议与 PV 参考](#manual-reference)
6. [开发、复现与发布指南](#manual-developer)
7. [故障排查与恢复](#manual-troubleshooting)
8. [实物调试与维护](#manual-commissioning)
9. [套件案例 1：双色 LED](#manual-kit-1)
10. [套件案例 2：RGB LED 灯](#manual-kit-2)
11. [套件案例 4：继电器](#manual-kit-4)
12. [套件案例 5：激光模块输出](#manual-kit-5)
13. [套件案例 6：轻触按键](#manual-kit-6)
14. [套件案例 7：倾斜开关](#manual-kit-7)
15. [套件案例 8：振动开关](#manual-kit-8)
16. [套件案例 9-1：有源蜂鸣器](#manual-kit-9-1)
17. [套件案例 9-2：无源音调蜂鸣器](#manual-kit-9-2)
18. [套件案例 10：干簧管开关](#manual-kit-10)
19. [套件案例 11：U 型光电开关](#manual-kit-11)
20. [套件案例 12：ADC 模数转换模块](#manual-kit-12)
21. [套件案例 13：雨滴探测](#manual-kit-13)
22. [套件案例 14：PS2 操纵杆](#manual-kit-14)
23. [套件案例 15：电位器](#manual-kit-15)
24. [套件案例 16：模拟霍尔传感器](#manual-kit-16)
25. [套件案例 17：模拟温度/热敏电阻](#manual-kit-17)
26. [套件案例 18：声音传感器](#manual-kit-18)
27. [套件案例 19：光敏传感器](#manual-kit-19)
28. [套件案例 20：火焰检测教学输入](#manual-kit-20)
29. [套件案例 21：烟雾/气体模块教学输入](#manual-kit-21)
30. [套件案例 22：红外遥控解码及 RGB](#manual-kit-22)
31. [套件案例 23：触摸开关](#manual-kit-23)
32. [套件案例 24：超声波测距](#manual-kit-24)
33. [套件案例 25：DS18B20 温度](#manual-kit-25)
34. [套件案例 26：旋转编码器](#manual-kit-26)
35. [套件案例 27：DHT11 温湿度](#manual-kit-27)
36. [套件案例 28：红外避障开关](#manual-kit-28)
37. [套件案例 29：I²C LCD1602液晶](#manual-kit-29)
38. [套件案例 30：BMP280 气压/温度](#manual-kit-30)
39. [套件案例 31：MPU6050 加速度/陀螺仪](#manual-kit-31)
40. [套件案例 32：DS1307 实时时钟](#manual-kit-32)
41. [套件案例 33：循迹开关](#manual-kit-33)
42. [套件案例 34：UART RFID 读卡器](#manual-kit-34)
43. [套件案例 35：直流电机/风扇](#manual-kit-35)
44. [套件案例 36：减速步进电机](#manual-kit-36)
45. [套件案例 37：PIR 热释电运动指示](#manual-kit-37)
46. [套件案例 38：MAX30102 光电脉搏教学传感器](#manual-kit-38)
47. [套件案例 39：VL53L0X ToF 测距](#manual-kit-39)
48. [套件案例 40：双 HT16K33 16×8 点阵背包](#manual-kit-40)
49. [套件案例 41：综合温度教学系统](#manual-kit-41)
50. [真空与气体](#manual-lab-vacuum)
51. [直流电源与限流](#manual-lab-supply)
52. [温度控制器](#manual-lab-thermal)
53. [真空循环：抽气、漏气、进气与恢复](#manual-project-vacuum_cycle)
54. [电压电流扫描与平台读回](#manual-project-supply_sweep)
55. [温度阶跃、冷却扰动与恢复](#manual-project-thermal_response)
56. [通过以太网-RS232 桥读取 VACOM ATMIGRAF 100 压力](#manual-server-mrtof_pressure)
57. [通过外部 hprf 驱动和 VXI-11 控制 SPIG RF 发生器](#manual-server-spigrf)
58. [RBD 微微安计 CA 服务及独立未确认的 VISA 特斯拉计探测脚本](#manual-server-teslameter)
59. [通过外部 hprf 驱动和 VXI-11/GPIB 控制离子阱 RF 发生器](#manual-server-traprf)
60. [共线束线模拟电源/压力及双向偏转聚焦 CA 桥接](#manual-server-wago_collinear)
61. [接地锤、门禁和高压请求/联锁逻辑](#manual-server-wago_collinear_hammer)
62. [RFQ 冷却器/平台 I/O、电源、压力和电流转换](#manual-server-wago_cooler)
63. [前端/SPIG/过渡腔/切换束线真空、电源和联锁逻辑](#manual-server-wago_frontend)
64. [依据排风/鼓风机状态允许气体回收](#manual-server-wago_igisol_gas_recycling)
65. [WAGO MR-TOF I/O、Spellman 模拟控制、温度和继电器选择](#manual-server-wago_mrtof)
66. [离子阱/平台/引出 I/O、偏转和弯转计算](#manual-server-wago_trap)
67. [离线/垂直束线电源和真空定义；缺少启动脚本](#manual-server-wago_vertical)
68. [从零建立未来EPICS实验室](#manual-future-installation)
69. [实验室设备、连接及供应商指南](#manual-purchasing)
70. [从零搭建第一套完整EPICS实验台](#manual-system-build)
71. [WAGO：从供电端子到实测I/O](#manual-device-wago)
72. [iseg与MPOD：识别、电缆及通信](#manual-device-iseg)
73. [阀门：从线圈反馈到验证操作](#manual-device-valves)
74. [压力规管、控制器、电缆及有效测量](#manual-device-gauges)
75. [质量流量：从气体规格到实测控制](#manual-device-mass-flow)


## 1. 从这里开始：第一次实验与保存 {#manual-start-here}

手册版本 2026-10-25.1。本手册用于模拟学习与参考。实际 IOC/客户端检查、文档页面检查与实物调试各自保留独立证据，请查阅当前交接和验证记录。合成模型观察与 ACK 不是独立实物测量。

### 完成第一次实验并保存

1. 在这台 Mac 保持 PSSD 连接。在访达按 Command Shift G 打开以下目录，双击 **Start_Lab_Studio.command**，保持其终端窗口打开。

   ```text
   /Volumes/PSSD/codex/epics/releases/2026-10-25.1
   ```
2. 在 Studio 侧栏选择真空项目，第一次使用 **Quick preview 快速预览**。阅读目的及初始状态要求。快速预览只缩短观察时间，过程方程和控制器增益与完整实验相同。
3. 点击 **Start simulation 启动模拟**，等待 **SIM**、已连接及来源数据新鲜。仅打开程序不会启动 IOC。
4. 点击 **Enable outputs 使能输出**，再点 **Run experiment 运行实验**。观察当前阶段和曲线，依次为抽气、漏气、漏气后恢复、通气、通气后恢复。引导实验运行期间不要修改手动控制。
5. 等待实验进入终态。判定完成前阅读失败阶段或停止确认。标称保持时间不包含连接、确认和稳定等待时间。
6. 点击 **Save experiment 保存实验**，再点 **Open report 打开报告**。记下程序显示的真实保存目录。在报告查找项目 ID、运行档、阶段观察、曲线、实际采集的模拟样本与最终状态。保存错误不代表已有结果。
7. 点击 **STOP all 全部停止**，等待输出禁用和停止确认，再通过程序结束模拟。重新打开保存报告；报告是只读记录，不发送命令。

如果数据已经陈旧、其他实例占用端口或阶段失败，按后面的排查步骤处理并保留失败记录。能够找到并重开第一次结果后，再尝试完整实验。

### LED 与按钮基础课

在这台 Mac 上预计用 5–10 分钟完成。这是学习时间估计，尚不是新用户实测成绩。
你将设置两盏虚拟 LED、记录一次按键、保存报告，再停止实验。
开始前不用读完整手册、不用懂 Python，也不用连接电子元件。

#### 从这里开始

网站负责提供阅读指南，另一个桌面窗口负责运行虚拟实验。
在网站点击课程链接，不会启动模拟。
这台 Mac 已安装本项目依赖。请保持 PSSD 硬盘连接。
使用本次 `2026-10-25.1` 版本，保留此前版本。

##### 1. 打开桌面程序——约一分钟

**操作：** 在 Finder 中按 **Command–Shift–G**，粘贴以下文件夹路径并按回车：

```text
/Volumes/PSSD/codex/epics/releases/2026-10-25.1
```

双击 **Start_First_Lesson.command**。可能同时出现 Terminal 窗口，暂时让它保持打开。
**应看到：** EPICS Lab 桌面和 **L001** 课程，其中组合了案例 **1** 和 **6**。
**如果没出现：** 检查 PSSD 是否已挂载、文件夹名称是否一致。双击无法启动时，使用下方 Terminal 备用方法。

##### 2. 启动虚拟实验——约一分钟

**操作：** 保持选择 **L001**，点击一次 **Start simulation**（启动模拟）。等待几秒建立连接。
**应看到：** **SIM** 模式、已连接且正在更新的数据、两个彩色 LED 圆圈和醒目的按键计数。
全新模拟启动后，计数从 **0** 开始，LED 初始处于未输出状态。
**如果显示断连或数据过期：** 先等待连接再继续。若另有一个训练模拟器正在运行，请关闭它；训练端口一次只能由一个实例使用。

##### 3. 允许虚拟输出——几秒钟

**操作：** 点击 **Enable outputs**（使能输出）。
**应看到：** 输出状态变成 enabled。发出设置请求前，两盏 LED 的数值仍为零。
**如果仍未使能：** 检查模拟是否已连接。停止或重启后，需要再次明确点击使能。

##### 4. 设置两盏 LED——约一分钟

**操作：** 点击 **Red 25%**（红灯 25%），等待确认，再点击 **Green 75%**（绿灯 75%）。
**应看到：** 红色圆圈的 **ACK** 数值为 **25%**，绿色圆圈为 **75%**。
圆圈提供直观提示，比较设置时以数字为准。
**如果 ACK 没变化：** 检查使能及连接状态。只有请求值发生变化，还不能说明模拟器接受了请求。
若数据过期或断连，点击 **STOP**，停止并重新启动模拟，重新使能，再做本步骤。

##### 5. 记录一次按键——约一分钟

**操作：** 记下当前醒目的计数。点击一次 **Press + release once**（按下并松开一次），等待下次更新。
**应看到：** 计数增加 **一**；通常为 **0 → 1**，也可以是所记数值 **N → N + 1**。
不用一直按住键盘按键，也不用连接实物按钮。
**如果计数没增加：** 检查是否有已连接的最新数据。等待更新后再点击，避免额外点击造成混淆。
屏幕上的步骤清单可帮助你确认已完成哪些入门操作。

##### 6. 保存并查看结果——约两分钟

**操作：** LED 确认值仍为 **25% / 75%** 时，点击一次 **Save my first run**（保存我的首次运行）。
**应看到：** 桌面显示完整结果文件夹路径。接着点击 **Open my result**（打开我的结果），在浏览器查看 HTML 报告。
这里不会弹出选择文件夹的对话框。程序在本版本的 `outputs` 文件夹中自动新建目录：

```text
/Volumes/PSSD/codex/epics/releases/2026-10-25.1/outputs/first-lesson-YYYYMMDD-HHMMSS-microseconds/
```

日期时间部分会替换为实际保存时间。查找结果时，使用桌面显示的真实完整路径。
在报告中找到保存的 LED 确认值和按键计数。这是已保存的模拟数据记录。
**如果浏览器没打开：** 点击 **Open my result**（打开我的结果）；或在 Finder 按 **Command–Shift–G**，粘贴显示的结果目录，再双击 `report.html`。
**如果保存报错：** 保持桌面打开，检查 PSSD 是否可用且有剩余空间，再重试。不能把错误提示当作保存成功。

##### 7. 正确停止，再打开保存的结果——约一分钟

**操作：** 点击 **STOP**。等待两盏 LED 的确认值都回到 **0%**，输出变为 disabled。
然后点击 **Stop simulation**（停止模拟）。
**应看到：** 虚拟实验停止，结果文件夹路径仍可找到。
点击 **Open my result**，再次阅读保存的报告。其中仍是第 6 步保存时的数值。
**如果 LED 确认值未归零：** 检查连接和状态提示，不能直接认定 STOP 已获得确认。停止模拟并保留错误文字。
打开报告不会发送设备命令。以后可用高级 **Reopen** 操作选择已保存文件夹进行检查。

#### 做完以后，再理解这些词

**EPICS** 是一套工具，让控制面板与实验设备交换带名称的数值和命令。
**PV**（过程变量）就是一个有名称的值，例如 LED 占空比或按键计数。本课可以一直隐藏 **Advanced PV table**（高级 PV 表）。
**IOC** 是提供这些数值、处理请求的程序；这里由它在本机提供虚拟设备。
**Duty**（占空比）表示每个重复开关周期中“开”的时间百分比。这里的 **25% / 75%** 是模拟设置。
**ACK** 表示模拟驱动已确认设置，不代表独立仪器测得的实物亮度。
保存的报告说明你完成了一次本机软件实验，没有测试实物设备。

#### 启动文件打不开时

打开 Terminal，把下面两行一起粘贴进去，按回车：

```sh
cd '/Volumes/PSSD/codex/epics/releases/2026-10-25.1'
../../runtime/py312/bin/python -B -m epics_lab run --config examples/first_lesson.json --desktop
```

使用桌面期间保持这个 Terminal 窗口打开。若出现错误，请保留完整原文。
“Address already in use” 通常表示已有训练实例占用了端口；关闭该实例后再重试。
若提示找不到 `epics_lab`，检查 `cd` 路径。若 Python 文件不存在，说明项目运行时不可用；只打开文档网页不能运行实验。

#### 接下来学什么

完成 L001 后，依次尝试 **案例 15：电位器**、**案例 25：DS18B20 温度**、**案例 12：ADC 模数转换模块**。
一次跟随一个案例的指南；L001 的百分比快捷按钮属于本入门课。
它们依次帮助你理解变化的输入、带单位和质量状态的温度，以及如何将模拟输入转换成数值。
进入实物阶段前，必须核实该设备的准确板卡/模块身份、供电、信号电平、接线和总线分配。

#### 三个自检问题

1. 哪两个 ACK 数字说明模拟器接受了你的 LED 请求？
2. 点击一次 **Press + release once** 前后，计数分别是多少？
3. 能否找到保存的 `report.html`，并在停止模拟后重新打开？

能回答这三个问题，就完成了第一节虚拟实验课。请把桌面显示的结果路径记在笔记中。

### 选择下一本手册

保存一个结果后，换电脑时阅读安装手册，理解概念时阅读基础手册，下一次实验阅读对应套件、设备族或项目手册。完整合订本包含全部主题，是参考书，不是第一次运行前的必读材料。

### 来源与更新记录

手册 ID：`start-here`。来源哈希随本 ID 保存在[目录](<../CATALOGUE.json>)。修改下列已维护来源或代码元数据后重建；不能通过修改生成手册来改变设备行为。

- `docs/content/FIRST_STEPS_ZH.md`
- `docs/content/HANDBOOK_ZH.md`
- `docs/content/STUDIO_SETUP_ZH.md`
- `tools/manual_content.py`

## 2. 安装与环境搭建 {#manual-installation}

手册版本 2026-10-25.1。本手册用于模拟学习与参考。实际 IOC/客户端检查、文档页面检查与实物调试各自保留独立证据，请查阅当前交接和验证记录。合成模型观察与 ACK 不是独立实物测量。

### 已准备Mac的最快开始方式

双击 **Start_Lab_Studio.command**，优先使用本版本已检查的`.venv`。选择 **Voltage current sweep → Quick preview → Start simulation → Enable outputs → Run experiment**。等待 **COMPLETED**，向下滚动中间面板，找到 **Open report**、**Save experiment**和**Reopen**。保留整个带时间戳结果目录。锁定控制依赖不包含文档工具链或旧设备驱动。实物系统继续阅读[系统搭建](<system-build_ZH.md>)和[原生EPICS安装](<future-installation_ZH.md>)。

### 需要保留的文件与软件

保持完整发布目录，不要只复制单个 Python 文件运行。保留早期 .1、.2 版本、原始笔记本和已有结果目录。

| 位置 | 用途 |
| --- | --- |
| `Start_Lab_Studio.command` | 使用所选 Python 运行时打开新 Studio |
| `epics_lab/studio.py` | 复用实验室窗口与 CA 客户端的 Studio 界面 |
| `epics_lab/projects.py` | 三个项目的定义、阶段、运行档、执行器与项目结果逻辑 |
| `epics_lab/lab_models.py` | 有界真空、电源和温控模型、PV 元数据与方程 |
| `epics_lab/lab_ioc.py` 和 `lab_client.py` | 本机 CA 服务与客户端 |
| `examples/lab_sim.json` | 仅本机使用的实验室模拟配置 |
| `requirements.lock` | 固定的运行依赖版本 |
| `outputs/` | 新实验目录与报告，以程序显示的准确路径为准 |
| `manuals/exports/<ID>_ZH.*` | 新中文 MD、HTML、TeX、PDF 与 Word 版本 |
| `evidence/manual-library/editions/` | 文档构建日志、哈希与页面渲染审查材料 |

运行锁文件包含 caproto 1.2.0、NumPy 2.2.6、PySide6 Essentials 6.8.3 与 shiboken6 6.8.3。它不会安装实物驱动、WAGO 寄存器映射、编译器或文档渲染工具链。

### 使用这台 Mac 已安装的环境

所有者已有运行时位于本项目内部。从发布目录执行：

```sh
cd '/Volumes/PSSD/codex/epics/releases/2026-10-25.1'
../../runtime/py312/bin/python --version
../../runtime/py312/bin/python -B -m epics_lab doctor
../../runtime/py312/bin/python -B -m epics_lab.studio
```

检查 Python 3.12 与 Studio 窗口。doctor 检查已安装软件环境；后续实际实验独立建立 IOC、客户端和界面证据。安装依赖、测试、复制和渲染前，PSSD 至少保留 4 GiB 可用空间：

```sh
df -h /Volumes/PSSD
```

程序初始输出禁用。STOP、故障、切换设备族或新模拟之后，在界面允许时重新明确使能。Studio 已占用端口时不要再启动另一个实验室 IOC。

### 安装独立的 Python 环境

本机macOS15.3.2/arm64使用已有Python3.12.14建立了新的独立环境并安装四项锁定wheel依赖，124项软件测试、导入及pip依赖检查通过，见[安装收据](<../../evidence/CLEAN_INSTALLATION.json>)。这验证已有Python基础上的环境建立，不代表空电脑安装macOS/Python或新用户计时。将完整发布版放在可写目录，并在 4 GiB 保留空间之外为环境预留容量。使用与电脑架构对应的 Python 3.12。若没有 `python3.12`，先通过 Python 官方发行版或认可的本地安装流程安装，再继续。

1. 在所选发布目录打开终端，先确认文件及解释器：

```sh
pwd
ls requirements.lock epics_lab/studio.py examples/lab_sim.json
python3.12 --version
```

2. 如果已有 `.venv`，先检查再复用，保持其他项目环境独立。创建本发布版环境并安装锁文件：

```sh
python3.12 -m venv .venv
mkdir -p .runtime/pip-cache .runtime/install-tmp
PIP_CACHE_DIR="$PWD/.runtime/pip-cache" TMPDIR="$PWD/.runtime/install-tmp" .venv/bin/python -m pip install --only-binary=:all: -r requirements.lock
.venv/bin/python -m pip check
```

3. 检查导入，再使用这个准确解释器打开程序：

```sh
.venv/bin/python -c 'import caproto, numpy, PySide6; print("Runtime imports OK")'
.venv/bin/python -B -m epics_lab doctor
.venv/bin/python -B -m epics_lab.studio
```

4. 需要让 shell 启动器使用同一环境时，从发布目录执行：

```sh
EPICS_LAB_PYTHON="$PWD/.venv/bin/python" ./Start_Lab_Studio.command
```

不要从其他电脑复制虚拟环境，在新位置按照锁文件重新创建。命令方式依据 [Python 3.12 venv 文档](https://docs.python.org/3.12/library/venv.html) 与 [pip requirements 文档](https://pip.pypa.io/en/stable/reference/requirements-file-format/)。

本机的新独立环境已有检查；Windows、Linux、Raspberry Pi和新用户验收仍需各自记录。文档导出依赖额外写作工具链，运行Studio不需要它们。

### 2 安装与环境排错

新的 Python 3.12 环境应与现有 PyQt 应用分开。本版本依赖锁定文件是测试版本的依据。计算机已安装 Python 3.12 时，可按以下方式建立环境：

```sh
python3.12 -m venv .venv
source .venv/bin/activate
PIP_CACHE_DIR="$PWD/.runtime/pip-cache" TMPDIR="$PWD/.runtime/install-tmp" python -m pip install -r requirements.lock
python -m epics_lab doctor
```

安装依赖可能需要网络。复制虚拟环境不等于可移植安装器，应使用软件包和依赖记录在接收方计算机建立环境。本地启动助手可选择已安装的兼容环境，但不能把作者环境当作可移植发行包的一部分。

若无法导入 caproto，用启动程序的同一个 Python 检查导入。若桌面依赖缺失，终端 IOC 与记录器仍可分别测试。若找不到 PV，确认 IOC 已运行、模式为 SIM、回环地址和端口一致，并关闭自动外部发现。进程在运行不能证明 PV 通信成功，应读取已知 PV。

出现陈旧或失联状态时，检查 `QUALITY`、`CONNECTED`、`AGE`、`TIMESTAMP`、`ERROR:CODE`、`ERROR:TEXT`，先确认模拟故障选择，再检查网络配置。无法记录时，选择已存在且可写的项目目录、检查空间并保存错误信息，不能静默丢弃失败记录。

macOS 是首个验证目标。实际测试的系统与运行时以当前验证记录为准。Linux、Pi、Windows 应有独立安装与流程记录，才能声明已测试。

### 来源与更新记录

手册 ID：`installation`。来源哈希随本 ID 保存在[目录](<../CATALOGUE.json>)。修改下列已维护来源或代码元数据后重建；不能通过修改生成手册来改变设备行为。

- `docs/content/HANDBOOK_EN.md`
- `docs/content/HANDBOOK_ZH.md`
- `docs/content/STUDIO_SETUP_EN.md`
- `docs/content/STUDIO_SETUP_ZH.md`
- `manuals/overrides/installation_EN.md`
- `manuals/overrides/installation_ZH.md`
- `tools/manual_content.py`
- `tools/merge_manual_catalogues.py`

## 3. 电子学、接口与 EPICS 基础 {#manual-fundamentals}

手册版本 2026-10-25.1。本手册用于模拟学习与参考。实际 IOC/客户端检查、文档页面检查与实物调试各自保留独立证据，请查阅当前交接和验证记录。合成模型观察与 ACK 不是独立实物测量。

### 3 电子接口与 EPICS 基础

IOC 发布过程变量 PV，客户端通过 Channel Access 读取、监视或写入，后端产生设备状态。桌面程序是客户端，显示数值时应附带质量与年龄。模拟器帮助理解这些边界而无需设备。

区分四种含义：请求是用户想要的值；驱动确认是后端接受的状态；样本是后端的输入观察；独立实物测量由合适仪器和记录方法获得。网络写入成功不能替代最后一种证据。

数字接口表示状态或跳变，PWM 改变导通比例，ADC 把模拟电压转换为有限码。I²C 用共享时钟和数据寻址器件，SPI 用时钟、数据和片选，UART 传输帧字节，1-wire 在共享数据线上识别器件。电气规则依赖准确设备。课程中源设置仅是观察，不是批准接线。

公共元数据包括模式、连接、质量、时间戳、年龄、心跳、错误、采样周期、陈旧阈值和采集使能。输出课程还提供明确使能、停止、使能状态、停止确认及读回含义。暂停或冻结的数据源不能发布新的成功时间戳。大型图像、事件流和波形保存在合适文件或服务中，PV 用于控制、摘要和引用。

模拟故障值为 `normal`、`disconnect`、`freeze`、`malformed`。`SIM:INPUT` 提供合成数值，`SIM:PRESS` 提供合成数字跳变，`SIM:DELAY` 注入有界延迟。类型、范围与案例含义见自动生成的 PV 参考。合成传感器数值不是校准测量。

### 理解软件连接关系

![Studio 软件连接图](<../../docs/diagrams/studio-software_zh.png>){width=5.8in}

Studio 拥有一个客户端与 IOC 会话。有界命令队列串行处理请求，并优先执行 STOP。IOC 在 `127.0.0.1` 上提供 `TRAIN:SIM:LAB:` 命名空间，使用 CA 服务端口 6074 和 repeater 端口 6075。独立套件工作台使用 6064/6065。每对端口只允许一个拥有者。这些是本机软件端点，不是实物设备地址。

请求值、模拟驱动确认与计算过程读回含义不同。例如电源 `VOLTAGE:ACK` 可以确认 10 V 请求，但限流使 `VOLTAGE:RB` 仍约为 4 V。质量与来源时间戳伴随这些数值；客户端连接成功不代表旧样本变得新鲜。

![实验阶段流程](<../../docs/diagrams/studio-flow_zh.png>){width=5.8in}

可编辑原件为 `docs/diagrams/studio-software_zh.svg` 与 `studio-flow_zh.svg`，描述软件拥有关系与实验流程，不是实物接线图。

### 来源与更新记录

手册 ID：`fundamentals`。来源哈希随本 ID 保存在[目录](<../CATALOGUE.json>)。修改下列已维护来源或代码元数据后重建；不能通过修改生成手册来改变设备行为。

- `docs/content/HANDBOOK_ZH.md`
- `docs/content/STUDIO_SETUP_ZH.md`
- `tools/manual_content.py`

## 4. 控制、操作、记录与分析 {#manual-operation-recording}

手册版本 2026-10-25.1。本手册用于模拟学习与参考。实际 IOC/客户端检查、文档页面检查与实物调试各自保留独立证据，请查阅当前交接和验证记录。合成模型观察与 ACK 不是独立实物测量。

### 认识 Studio 控件

使用 **English / 中文** 切换主要帮助文字和项目标题。控件保持双语，方便两种手册识别同一按钮。项目卡片选择完整引导实验；**Manual controls 手动控制** 打开保留的单设备控制，用于独立实验。

| 控件 | 动作与观察 |
| --- | --- |
| Start simulation 启动模拟 | 启动自己拥有的本机 IOC 与客户端，检查连接、模式、质量和来源年龄 |
| Enable outputs 使能输出 | 明确允许模拟执行器，不会自行运行项目 |
| Run experiment 运行实验 | 通过初始状态检查后执行所选项目和运行档 |
| STOP all 全部停止 | 使用优先停止通道；检查确认，不能只根据点击判断成功 |
| Save experiment 保存实验 | 将真实记录的模拟样本、项目状态及配套文件保存到新目录 |
| Open report 打开报告 | 打开已保存 HTML 报告，不写 PV |
| Reopen 重开 | 停止实时工作，以只读方式显示保存记录，不重放请求 |
| Manual controls 手动控制 | 打开设备层命名参数和预设，在引导序列之外使用 |

用 **Quick preview 快速预览** 熟悉阶段变化，用 **Full experiment 完整实验** 获得较长观察窗口和所述近稳态比较。快速预览不会加速模型时间或改变控制器增益。切换项目、取消、失败、STOP 与重启是不同状态；阅读可见状态并保留未完成运行，不要标为成功。

### 保存并解释完整结果

切换项目或重启模拟前先保存，以 Studio 在 `outputs/studio-<project-id>-YYYYMMDD-HHMMSS-microseconds/` 下显示的完整目录为准。保持整个目录，避免配置、样本、命令与事件、阶段汇总、曲线和完整性哈希分离。

| 保存文件 | 用途 |
| --- | --- |
| `project-report.html` | Open report 打开的 Studio 主报告 |
| `project-results.json` | 项目状态、运行档、阶段观察与停止确认 |
| `project-points.csv` | 阶段或平台样本均值及实际最后值 |
| `project-trace.csv` | 含时间、质量及单位的完整独立来源样本 |
| `project-trend.svg` | 由记录样本生成的可编辑曲线 |
| `project-events.jsonl` | 项目转换与失败事件 |
| `project-manifest.json` | 与原始运行清单、项目定义绑定的派生文件哈希 |
| `manifest.json` 和 `report.html` | 原始运行完整性清单与通用标量报告 |

CSV 用于数值检查，SVG 用于编辑曲线。保持原始 JSONL 文件及其清单与这些项目派生文件放在一起。

记录项目 ID、QUICK 或 FULL 运行档、实际初值、已完成阶段、持续时间、质量和最终状态。平台平均值必须来自满足稳定与保持条件后记录的模拟样本，不能用标称设定值冒充平台读回。取消、失败或停止的部分运行必须在报告中保留该状态。

完整序列可能在保存前停止输出，所以最后的电压、加热、泵或阀确认值可以为零。比较早期阶段样本、记录范围和阶段结果，不能只看最后卡片。停止的温控模型保留温度并被动冷却，STOP 不会瞬间重置到 22 degC。

使用 **Reopen 重开** 检查已有结果。重开不得使能、运行序列或重放命令。只读记录不能当成新的实时实验再次保存。新实验先启动新模拟，保持原始结果不变。

### 4 实验操作接线与原理

41 个源案例均有生成的课程页面，包含学习原理、来源、接口、源码针脚与地址观察、实物核实问题、PV 清单、模拟操作与独立验收记录。课程按数字或 PWM、ADC、环境或 I²C、帧输入、测距、显示、运动分组，同时保留每个案例。

每份实物线表应记录源端子、目标端子、编号体系、方向、电压域、线标与核实证据。电源与逻辑连接分开，必要时明确画出驱动级。模拟器能同时运行所有案例，不代表可以拼接源笔记本接线。重复 GPIO 与 MPU6050、DS1307 的 0x68 地址冲突需要重新分配。

案例 38 光学教学字段为合成数据，心率与血氧有效标志保持为假，不能作为生理测量。火焰和气体输入用于合成阈值教学，不代表保护功能。按命令步数得到的位置必须标记为命令值，因为实际可能丢步。

### 6 记录扫描与分析流程

运行包应标识格式和版本、配置、源目录哈希、命令历史、UTC 时间、质量、标量样本、事件及原始文件引用。采集格式要求整数标识符时应保留整数。报告读取运行包而不发送命令。与扫描器或工作室集成时应保留原始采集格式。

简单教学扫描先选择一个有界请求变量，说明限值、列出扫描点，并逐点记录确认和质量。按声明流程在无效、陈旧或失联时停止。合成曲线只展示流程，不能验证仪器校准或科学推断。

Mulberry、PyMassScanner、TrapLab、Cloudberry 和 GSI 工作室保留自己的界面与环境，后续通过适配器或版本化文件包连接。数值模型可发布有界任务状态，而不成为实物控制器。选择下一具体适配器族时参考项目实验室目录和工作包。

每个阶段必须同时满足墙钟保持时间和已观察来源样本时间戳的跨度；缓存旧数据不能完成来源保持。`project-points.csv` 中 `hold_s` 是墙钟时间，`source_hold_s` 是来源观察时长，对应 JSON 字段为 `source_hold_duration_s`。标称保持是最短观察窗口；确认、稳定与通信会增加实际总运行时间。

在笔记本屏幕上，垂直滚动实验内容区域即可查看结果与保存路径；启动、使能、运行与 STOP 控件保留在滚动区域上方。

### 来源与更新记录

手册 ID：`operation-recording`。来源哈希随本 ID 保存在[目录](<../CATALOGUE.json>)。修改下列已维护来源或代码元数据后重建；不能通过修改生成手册来改变设备行为。

- `docs/content/HANDBOOK_ZH.md`
- `docs/content/STUDIO_SETUP_ZH.md`
- `tools/manual_content.py`

## 5. 设备、协议与 PV 参考 {#manual-reference}

手册版本 2026-10-25.1。本手册用于模拟学习与参考。实际 IOC/客户端检查、文档页面检查与实物调试各自保留独立证据，请查阅当前交接和验证记录。合成模型观察与 ACK 不是独立实物测量。

### 5 设备协议与 PV 参考

可移植权威目录为 `epics_lab/data/cases.json`，课程和网站表格均由其生成。教学配置不得包含生产实验室 PV 名称和端点。命名空间形式为 `TRAIN:SIM:KIT:<case>:`，未来预留 `TRAIN:HW:KIT:<case>:`。本版拒绝尚未支持的硬件配置。

后缀统一大写，数值附带单位和配置限值。不能假设每个仪器型号都有输出使能命令，能力差异应在适配器型号配置中明确。WAGO 实物集成需要准确控制器、端子顺序、寄存器映射与过程映像，通用 Modbus 示例不是已调试映射。

IOC 管理有界请求流，迟到应答不能确认较新的命令。重启和重连不能回放输出使能或运动命令。每个实物连接将由一个所有者管理，串行执行有超时操作。当前模拟行为与未来实物保证应分别验证。

### 套件公共 PV 契约

### DEVICE COMMON

| 后缀 | 类型 | 访问 | 单位 | 含义与限值 |
| --- | --- | --- | --- | --- |
| `MODE` | string | ro |  | sample |
| `CONNECTED` | enum | ro |  | sample |
| `QUALITY` | string | ro |  | sample |
| `TIMESTAMP` | string | ro | UTC | sample |
| `AGE` | float | ro | s | sample |
| `HEARTBEAT` | integer | ro | count | sample |
| `ERROR:CODE` | integer | ro |  | sample |
| `ERROR:TEXT` | string | ro |  | sample |
| `SAMPLE:PERIOD` | float | rw | s | configured parameter 0.05 .. 10 |
| `STALE:AFTER` | float | rw | s | configured parameter 0.1 .. 60 |
| `ACQ:ENABLE` | enum | rw |  | configured parameter 0 .. 1 |

### OUTPUT COMMON

| 后缀 | 类型 | 访问 | 单位 | 含义与限值 |
| --- | --- | --- | --- | --- |
| `ENABLE` | enum | wo |  | command 0 .. 1 |
| `STOP` | enum | wo |  | command 0 .. 1 |
| `ENABLED` | enum | ro |  | driver ack |
| `STOP:ACK` | enum | ro |  | driver ack |
| `READBACK:KIND` | string | ro |  | sample |

### SIMULATOR CONTROLS

| 后缀 | 类型 | 访问 | 单位 | 含义与限值 |
| --- | --- | --- | --- | --- |
| `SIM:INPUT` | float | rw | fixture | -1000000 .. 1000000 |
| `SIM:FAULT` | string | rw |  | ASCII ≤39 chars |
| `SIM:DELAY` | float | rw | s | 0 .. 5 |
| `SIM:PRESS` | enum | wo |  | 0 .. 1 |

### 真空与气体

`TRAIN:SIM:LAB:VACUUM:`



| 后缀 | 类型 | 访问 | 单位 | 限值 |
| --- | --- | --- | --- | --- |
| `MODE` | string | ro | 1 |  |
| `CONNECTED` | int | ro | 1 |  |
| `OUTPUT:ENABLE` | int | rw | 1 | 0 … 1 |
| `OUTPUT:ENABLED` | int | ro | 1 |  |
| `STOP` | int | rw | 1 | 0 … 1 |
| `STOP:ACK` | int | ro | 1 |  |
| `FAULT:MODE` | int | rw | 1 | 0 … 2 |
| `QUALITY` | string | ro | 1 |  |
| `DATA:AGE` | float | ro | s |  |
| `TIMESTAMP` | float | ro | s |  |
| `HEARTBEAT` | int | ro | 1 |  |
| `ERROR:TEXT` | string | ro | 1 |  |
| `PUMP:CMD` | int | rw | 1 | 0 … 1 |
| `VALVE:CMD` | int | rw | 1 | 0 … 1 |
| `FLOW:CMD` | float | rw | sccm | 0 … 10 |
| `LEAK:CMD` | float | rw | mbar | 0 … 0.01 |
| `PUMP:ACK` | int | ro | 1 |  |
| `VALVE:ACK` | int | ro | 1 |  |
| `FLOW:ACK` | float | ro | sccm |  |
| `PRESSURE:RB` | float | ro | mbar |  |

### 直流电源与限流

`TRAIN:SIM:LAB:SUPPLY:`



| 后缀 | 类型 | 访问 | 单位 | 限值 |
| --- | --- | --- | --- | --- |
| `MODE` | string | ro | 1 |  |
| `CONNECTED` | int | ro | 1 |  |
| `OUTPUT:ENABLE` | int | rw | 1 | 0 … 1 |
| `OUTPUT:ENABLED` | int | ro | 1 |  |
| `STOP` | int | rw | 1 | 0 … 1 |
| `STOP:ACK` | int | ro | 1 |  |
| `FAULT:MODE` | int | rw | 1 | 0 … 2 |
| `QUALITY` | string | ro | 1 |  |
| `DATA:AGE` | float | ro | s |  |
| `TIMESTAMP` | float | ro | s |  |
| `HEARTBEAT` | int | ro | 1 |  |
| `ERROR:TEXT` | string | ro | 1 |  |
| `VOLTAGE:CMD` | float | rw | V | 0 … 30 |
| `CURRENT:LIMIT` | float | rw | A | 0.01 … 3 |
| `LOAD:OHM` | float | rw | ohm | 1 … 1000 |
| `RAMP:RATE` | float | rw | V/s | 0.05 … 30 |
| `VOLTAGE:ACK` | float | ro | V |  |
| `VOLTAGE:RB` | float | ro | V |  |
| `CURRENT:RB` | float | ro | A |  |
| `POWER:RB` | float | ro | W |  |
| `REGULATION` | string | ro | 1 |  |

### 温度控制器

`TRAIN:SIM:LAB:THERMAL:`



| 后缀 | 类型 | 访问 | 单位 | 限值 |
| --- | --- | --- | --- | --- |
| `MODE` | string | ro | 1 |  |
| `CONNECTED` | int | ro | 1 |  |
| `OUTPUT:ENABLE` | int | rw | 1 | 0 … 1 |
| `OUTPUT:ENABLED` | int | ro | 1 |  |
| `STOP` | int | rw | 1 | 0 … 1 |
| `STOP:ACK` | int | ro | 1 |  |
| `FAULT:MODE` | int | rw | 1 | 0 … 2 |
| `QUALITY` | string | ro | 1 |  |
| `DATA:AGE` | float | ro | s |  |
| `TIMESTAMP` | float | ro | s |  |
| `HEARTBEAT` | int | ro | 1 |  |
| `ERROR:TEXT` | string | ro | 1 |  |
| `SETPOINT:CMD` | float | rw | degC | 22 … 65 |
| `DISTURBANCE:CMD` | float | rw | degC/s | -0.5 … 0.5 |
| `KP:CMD` | float | rw | %/degC | 1 … 30 |
| `KI:CMD` | float | rw | %/(degC*s); CA %/C/s (scale 1) | 0 … 5 |
| `SETPOINT:ACK` | float | ro | degC |  |
| `TEMP:RB` | float | ro | degC |  |
| `HEATER:RB` | float | ro | % |  |
| `ERROR:RB` | float | ro | degC |  |
| `INTEGRAL:RB` | float | ro | % |  |

各套件手册包含每个案例的专用 PV 表、有名称的请求、范围、公式和源码观察。三个实验室设备族手册包含全部九个预设，三个 Studio 项目手册包含完整阶段定义。硬件前缀仍为预留。

### 来源与更新记录

手册 ID：`reference`。来源哈希随本 ID 保存在[目录](<../CATALOGUE.json>)。修改下列已维护来源或代码元数据后重建；不能通过修改生成手册来改变设备行为。

- `docs/content/HANDBOOK_ZH.md`
- `docs/content/STUDIO_SETUP_ZH.md`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/lab_models.py`
- `tools/manual_content.py`

## 6. 开发、复现与发布指南 {#manual-developer}

手册版本 2026-10-25.1。本手册用于模拟学习与参考。实际 IOC/客户端检查、文档页面检查与实物调试各自保留独立证据，请查阅当前交接和验证记录。合成模型观察与 ACK 不是独立实物测量。

### 每次修改一种行为，并保留证据

在本项目内的具名版本中工作，保留Downloads、早期版本、失败收据和仪器原始格式。修改前阅读版本README与交接。不能仅为阅读而导入旧设备模块或运行启动文件。

| 修改目的 | 维护来源 | 必需检查 |
|---|---|---|
| 套件控件与预期观察 | `epics_lab/recipes.py`、`model.py`、`catalogue.py` | 相关模型测试，以及真实本机IOC上的对应命名案例 |
| 真空、电源或温度方程 | `epics_lab/lab_models.py` | 单位、限值、动态及受影响LAB/Studio原生流程 |
| 引导实验阶段 | `epics_lab/projects.py` | 请求/确认顺序、新鲜来源保持、有界STOP和保存记录核验 |
| 桌面控件或监控 | `lab_ui.py`、`lab_client.py`、`studio.py` | 界面响应、断连/重连、有界读取、保存/重开与原生显示 |
| 未来服务器映像或修复 | `integration/`审查、配置与修复登记 | 来源哈希、明确型号/协议、离线夹具、原生驱动测试，再实物验收 |
| 手册文字或表格 | 维护的生成器及`manuals/overrides/` | 中英文一致、真实Pandoc表格结构、全部PDF/Word渲染页 |

LAB客户端为每个PV订阅一次，不再每次刷新发送62次读取。它拒绝停止的心跳，同时保留可检查的故障注入STALE/INVALID值。模型时间按实际经过时间推进，过长调度暂停会锁存禁用和过期状态。引导阶段同时要求墙钟及已观察来源时间覆盖，避免看似快速的曲线或缓存值错误完成实验。

### 复现软件检查

原生测试前停止训练模拟。以下使用已有所有者运行时，也可换成安装手册建立的`.venv/bin/python`。

```sh
../../runtime/py312/bin/python -B -m unittest discover -s tests -v
../../runtime/py312/bin/python -B tools/validate_lab_controls.py
../../runtime/py312/bin/python -B tools/validate_studio.py --project supply_sweep
../../runtime/py312/bin/python -B tools/validate_studio.py --project vacuum_cycle
../../runtime/py312/bin/python -B tools/validate_studio.py --project thermal_response
../../runtime/py312/bin/python -B integration/tools/preflight_servers.py
../../runtime/py312/bin/python -B integration/tools/validate_zero1.py
```

原生验证器使用真实回环Channel Access与桌面。保存的CSV/JSON、清单、截图和收据只说明对应合成范围。服务器预检测试断开的契约；从零示例测试原生EPICS Base软记录。二者均不启动导入的旧IOC，也不证明已连接仪器。41个套件案例的生产来源未变化时复用绑定哈希的既有收据，不为增加数量重跑无关长测试。

### 重建完整手册库

在本版本目录使用已配置写作工具，保留至少4GiB空闲。以下生成75本主题手册及一本完整合订本，分别输出中英文Markdown、HTML、TeX、PDF和Word。写作运行时、Pandoc、XeLaTeX、字体和捆绑LibreOffice独立于四项锁定的控制依赖。

```sh
../../runtime/py312/bin/python -B tools/manual_content.py
../../runtime/py312/bin/python -B integration/tools/build_server_manuals.py
../../runtime/py312/bin/python -B integration/tools/build_system_manuals.py
../../runtime/py312/bin/python -B tools/merge_manual_catalogues.py
EPICS_DOCS_PENDING_EXPORTS=1 ../../runtime/py312/bin/python -B tools/build_docs.py --formats md,html
../../runtime/py312/bin/python -B tools/build_manual_library.py --ids '*' --languages en,zh --formats md,html,tex,pdf,docx --render
../../runtime/py312/bin/python -B tools/build_docs.py --formats md,html
../../runtime/py312/bin/python -B tools/validate_manual_library.py
../../runtime/py312/bin/python -B tools/validate_docs.py
```

中间网站构建用于准备稳定依赖，不能作为发布验收。最新PDF和Word每页检查前，渲染仍为待验。在`evidence/manual-library/editions/<ID>_<LANG>/VISUAL_REVIEW.json`记录准确导出与页面哈希。相同页面哈希可明确继承以前检查；变化页需重新检查。验证器拒绝过期输入、缺失格式、坏链接、不完整页面检查及错误语言切换。

局部修复可在重建相关来源/目录后运行`tools/build_manual_library.py --ids kit-29 --languages en,zh --formats md,html,tex,pdf,docx --render`。这修复手册，不是实物设备。保留的旧Studio专用生成器及早期合订本保持历史范围。

### 发布与未来驱动条件

每个实物传输只有一个所有者。替换旧端点和生产PV；不复用初始化写入、联锁旁路或快照输出状态。区分请求、已接受命令、寄存器回显和独立测量。连接设备前记录来源、准确型号/固件、接口、电缆、电源、端子顺序、传递方程、不确定度和验收程序。

查阅[服务器修复登记](<../../integration/SOURCE_REPAIRS.json>)、[测试覆盖](<../../integration/SERVER_TEST_COVERAGE.csv>)、[调试手册](<commissioning_ZH.md>)及[系统搭建](<system-build_ZH.md>)。在README、交接和输出索引记录通过、失败和未测范围。新用户计时、干净安装、其他操作系统和连接实物各需独立记录，源码扫描、构建、模拟或渲染不能代替它们。

### 来源与更新记录

手册 ID：`developer`。来源哈希随本 ID 保存在[目录](<../CATALOGUE.json>)。修改下列已维护来源或代码元数据后重建；不能通过修改生成手册来改变设备行为。

- `docs/REPRODUCTION_EN.md`
- `docs/REPRODUCTION_ZH.md`
- `docs/UPDATE_EN.md`
- `docs/UPDATE_ZH.md`
- `docs/content/HANDBOOK_EN.md`
- `docs/content/HANDBOOK_ZH.md`
- `docs/content/STUDIO_SETUP_EN.md`
- `docs/content/STUDIO_SETUP_ZH.md`
- `manuals/overrides/developer_EN.md`
- `manuals/overrides/developer_ZH.md`
- `tools/manual_content.py`
- `tools/merge_manual_catalogues.py`

## 7. 故障排查与恢复 {#manual-troubleshooting}

手册版本 2026-10-25.1。本手册用于模拟学习与参考。实际 IOC/客户端检查、文档页面检查与实物调试各自保留独立证据，请查阅当前交接和验证记录。合成模型观察与 ACK 不是独立实物测量。

### 每次排查一个问题

| 现象 | 下一步与恢复观察 |
| --- | --- |
| 没有窗口 | 使用前述准确解释器命令，保留终端错误，检查当前目录及导入 |
| 地址已占用 | 关闭你自己启动的实验室实例；6074/6075 只允许一个拥有者，不终止未确认的进程 |
| 断连或来源陈旧 | 保留失败信息，全部停止，检查连接并重启自己的模拟，再明确使能 |
| 拒绝运行 | 阅读初始条件、输出许可、运行档和质量；温控项目要求新模拟的环境温度起点 |
| 请求不同于读回 | 检查 ACK、单位、限流、斜率和阶段经过时间；CC 电源读回低于电压请求可能完全正确 |
| 阶段超时 | 保存失败或部分记录，检查命令确认与来源样本，停止后按记录的初始条件重试 |
| 保存失败 | 检查 PSSD 挂载、目录可写和空间，保留错误并重试到新目录 |
| 报告无法打开 | 在访达进入显示的保存目录并打开 `project-report.html`，原始标量报告为 `report.html`，不能假定缺失的报告已经保存 |
| 导出缺中文字形 | 使用项目字体配置与捆绑渲染器，保留失败渲染，审查新文件的最终页面 |

不要清除注入故障后就期待旧请求自动重放。恢复路径保持输出禁用，直到明确使能。后续独立运行成功，也不能把早期失败改成没有条件的 PASS。

### 来源新鲜度、所有权与重启

同时检查模式、连接、质量、来源时间戳与输出使能。传输连接正常仍可能保留旧样本。STOP、重启、故障或切换设备族后必须明确重新使能，不应自动重放输出。恢复前保存准确错误和部分运行。案例 38 会按设计停止采集，最后样本变为 STALE，应按专用手册明确重启采集。案例 9-1 的短脉冲可能在调度繁忙时无法直接看到，专用手册说明不改变默认步骤的三秒手动变体。把保留值判为失败前，先核对本案例规定的质量与超时。IOC 意外暂停采样超过 3 s 时，会锁存 STOP 与陈旧/失联状态：先 Reset 或停止再启动本实例模拟，再明确使能输出后重试。

### 保存与导出失败

保存失败不能当作完整运行包。不要修改已有结果目录，不能用派生 CSV 替代原始采集格式。核对空间、权限和显示路径，再保存到新目录。PDF 或 Word 若缺字、表格断裂或命令被裁切，保留可编辑 Markdown/TeX，使用配置好的字体重建；生成成功不代表视觉验收通过。

### 来源与更新记录

手册 ID：`troubleshooting`。来源哈希随本 ID 保存在[目录](<../CATALOGUE.json>)。修改下列已维护来源或代码元数据后重建；不能通过修改生成手册来改变设备行为。

- `docs/content/HANDBOOK_ZH.md`
- `docs/content/STUDIO_SETUP_ZH.md`
- `tools/manual_content.py`

## 8. 实物调试与维护 {#manual-commissioning}

手册版本 2026-10-25.1。本手册用于模拟学习与参考。实际 IOC/客户端检查、文档页面检查与实物调试各自保留独立证据，请查阅当前交接和验证记录。合成模型观察与 ACK 不是独立实物测量。

### 准备独立核实的实物实验

Studio 当前提供合成过程模型。增加实物后端前，完成具体设备调试记录并确认实测限制。实物模式与 PV 前缀同模拟分开，保留单一连接拥有者，先验证一组低能量输入与输出。

| 必须明确的事实或测试 | 当前状态与所需证据 |
| --- | --- |
| 厂商 型号 修订 序列号 | UNVERIFIED 未核实；记录铭牌照片与准确手册 |
| 供电 逻辑电平 保护限值 | UNVERIFIED 未核实；连接前核实规格并测量 |
| 接头 引脚 信号方向 | UNVERIFIED 未核实；绘制准确型号图纸与线表，本手册不推断引脚 |
| 驱动级 接地 隔离 联锁 | UNVERIFIED 未核实；审查实际电路与失效安全行为 |
| WAGO 控制器 顺序端子 过程映像 | UNVERIFIED 未核实；为该堆栈确定寄存器编号、符号、比例及位字顺序 |
| I2C SPI UART 地址与冲突 | UNVERIFIED 未核实；清点所有连接设备并分配资源 |
| 读回含义与校准 | UNVERIFIED 未核实；区分设备回显与独立测量反馈 |
| STOP 超时 断连 重启行为 | UNVERIFIED 未核实；由操作者观察实际安全状态并保留测量 |

前述软件连接图不能授权接线，也不能证明安全、医疗或高压能力。实物验收记录与模拟运行分开保存。后续虚拟学习可使用 [41 个套件练习指南](<../../site/more-examples_zh.html>)；引用原始案例前先核实准确实物身份。

### 8 实物调试与维护

实物调试是后续独立轨道。准确板卡、一个输入和低能输出的接线与电气配置核实后，再开始首个实物测试。模块未识别不阻塞模拟器开发。启用实物后端前记录准确型号或版本、固件和库、接线、供电、电平、驱动级、总线分配与批准限值。

每次测试记录操作者和日期、配置和来源哈希、独立参考仪器、预期结果、容差、观察与证据文件。按有限流程测试未激活启动、明确使能、请求和读回关系、STOP、失联及重启。用批准标准比较实测结果，软件确认不能完成实物验收。

维护接线版本与校准记录。替换模块、更换电源或重接总线后，重新检查受影响配置和测试。保留初始竣工记录及后续变更，不覆盖历史。网站不得发布凭据、私有端点或受许可限制的原始资料。

### 实物调试记录表

| 字段 | 待填写记录 |
| --- | --- |
| 设备型号、版本、序号与固件 | UNVERIFIED / 未核实 |
| 准确电路/线表版本与审核人 | UNVERIFIED / 未核实 |
| 供电、逻辑电平和实测参考 | UNVERIFIED / 未核实 |
| 总线/控制器所有权、地址与冲突 | UNVERIFIED / 未核实 |
| 禁用启动与明确使能观察 | UNVERIFIED / 未核实 |
| 请求、回显与独立实测反馈 | UNVERIFIED / 未核实 |
| STOP 期限与实测禁用状态 | UNVERIFIED / 未核实 |
| 断连/重连、重启不重放 | UNVERIFIED / 未核实 |
| 校准、不确定度、容差与判据 | UNVERIFIED / 未核实 |
| 操作者、日期、证据文件与修改记录 | UNVERIFIED / 未核实 |

### 来源与更新记录

手册 ID：`commissioning`。来源哈希随本 ID 保存在[目录](<../CATALOGUE.json>)。修改下列已维护来源或代码元数据后重建；不能通过修改生成手册来改变设备行为。

- `docs/content/HANDBOOK_ZH.md`
- `docs/content/STUDIO_SETUP_ZH.md`
- `tools/manual_content.py`

## 9. 套件案例 1：双色 LED {#manual-kit-1}

手册版本 2026-10-25.1。本手册用于模拟学习与参考。实际 IOC/客户端检查、文档页面检查与实物调试各自保留独立证据，请查阅当前交接和验证记录。合成模型观察与 ACK 不是独立实物测量。

比较两个LED占空比

### 做完一个完整实验

1. 在本版本目录打开 **Start_Kit_Examples.command**。在课程选择框选 **案例 1**，点击 **Start simulation**，等到 **SIM** 数据已连接且新鲜。
2. 在示例选择框选一个有名称的示例。点击 **Load example**：只填入有名称的控件，不发送设备请求。
3. 如果本页说明示例需要使能输出，点击 **Enable outputs**。载入示例不会自动使能。
4. 点击一次 **Apply example**。程序发送下面列出的有界步骤，等待预期观察，并按模型判据显示 **PASS** 或 **FAIL**。运行时观察数值；界面显示可能四舍五入，自动检查则使用下表的精确容差。如果步骤列出 STOP，程序会在结束前自动发送 STOP。也可改一个有名称的输入框，再点击相邻的 **Apply**，完成你自己的单项实验。
5. 点击 **Save selected lesson**，再点击 **Open saved result**。桌面在 `outputs/example-1-YYYYMMDD-HHMMSS-microseconds/` 下显示真实的完整结果目录。在 `report.html` 找到本案例、读回值与质量。卡片显示最后值和 **Recorded range（记录范围）**；步骤以 STOP 结束时，最后的输出 ACK 可能为零。通过 **Scalar CSV** 链接（`scalars.csv`）查找先前各步数值，通过目录中的 `commands.jsonl` 查看请求，并记下完整目录。保存报错不代表已有结果。
6. 点击 **STOP**，有相应状态时等到输出已禁用、停止已确认；再点击 **Stop simulation**。重新打开已保存结果。打开 HTML 报告不会发送设备请求。

网页用于阅读，链接不会启动桌面或发送控制。这里仅使用本机模拟器，无需板卡或接线。

### 精确示例与观察结果


**输出使能：点击 Apply example 前必须使能。**

#### 比较两个LED占空比

| 步骤 | Apply example 发出的请求 | 预期软件观察 |
| --- | --- | --- |
| 1 | 红色占空比 (`RED:SET`) → `25`; 绿色占空比 (`GREEN:SET`) → `75` | 约 0.5 s 后：红色已接受占空比 (`RED:ACK`) = `25`; 绿色已接受占空比 (`GREEN:ACK`) = `75`. 请求红25%、绿75%；查看两个ACK。 |
| 2 | 红色占空比 (`RED:SET`) → `75`; 绿色占空比 (`GREEN:SET`) → `25` | 约 0.5 s 后：红色已接受占空比 (`RED:ACK`) = `75`; 绿色已接受占空比 (`GREEN:ACK`) = `25`. 交换红绿占空比，观察ACK变化。 |
| 3 | STOP并禁用输出 (`STOP`) → `1` | 约 0.5 s 后：输出许可确认 (`ENABLED`) = `0`; STOP:ACK (`STOP:ACK`) = `1`. 示例发送 STOP；确认输出已禁用，再保存运行。 |


### 下次可自行修改的控件

| 控件 | 允许范围/选项 | 单位 | 含义 |
| --- | --- | --- | --- |
| 未使用的测试量（当前模型） (`SIM:INPUT`) | 0 … 255 | unused | 此案例不使用 SIM:INPUT。请使用下方命名命令或随时间变化的通道；修改此数值不产生案例特有效果。 |
| 红色占空比 (`RED:SET`) | 0 … 100 | % |  |
| 绿色占空比 (`GREEN:SET`) | 0 … 100 | % |  |
| PWM 频率设置 (`PWM:FREQUENCY`) | 1 … 20000 | Hz | 仅接受配置；此标量模型不合成 PWM 波形。 |
| 采样间隔 (`SAMPLE:PERIOD`) | 0.05 … 10 | s | 示例假定0.2秒采样；有效采样不快于此间隔。 |
| 采集请求 (`ACQ:ENABLE`) | 暂停 (`0`); 采集 (`1`) |  |  |
| 合成样本故障 (`SIM:FAULT`) | 正常 (`normal`); 冻结 (`freeze`); 畸形 (`malformed`); 断连 (`disconnect`) |  | 冻结保持样本并最终老化为STALE；畸形使无效；断连还停止输出。恢复正常不会重新使能输出。 |
| 明确使能输出 (`ENABLE`) | 0 … 1 |  |  |
| STOP并禁用输出 (`STOP`) | 0 … 1 |  |  |

### 这些数值表示什么

| 读回值 | 单位 | 模型/公式 | 解释 | 证据类别 |
| --- | --- | --- | --- | --- |
| 红色已接受占空比 (`RED:ACK`) | % | 采样／延迟后等于最近接受的 RED:SET | 模拟驱动确认；没有实测亮度。 | accepted_command |
| 绿色已接受占空比 (`GREEN:ACK`) | % | 采样／延迟后等于最近接受的 GREEN:SET | 模拟驱动确认；没有实测亮度。 | accepted_command |
| 输出许可确认 (`ENABLED`) |  | 明确 ENABLE→1；STOP→0 | 模拟器接受的许可，并非电气通电观察。 | accepted_command |
| 采样质量 (`QUALITY`) |  | 正常→GOOD；冻结并超过时限→STALE；畸形→INVALID；断连→DISCONNECTED | 合成新鲜度与故障状态；不能认证硬件。 | synthetic_sample |

### 看不到预期结果时

先检查已连接、数据新鲜。确认 **Load example** 之后又点了 **Apply example**，需要时已使能输出。阅读界面失败信息；请求值与 ACK 是两个概念。STOP 或重启后必须重新明确使能。改变实验前先保存失败证据，不要把其他案例或运行的 PASS 当成本次结果。

以上判据是自主编写的合成模型预期行为。ACK 是模拟驱动确认，不是独立实物测量。本页不提供已核实的实物接线、引脚分配、模块身份或 WAGO 寄存器表；连接真实设备前必须另行核实。

[返回学习路线](<../../site/more-examples_zh.html>) · [早期完整案例参考](<../../site/lesson-1_zh.html>) · [可编辑路线源码](<../../docs/content/MORE_EXAMPLES_ZH.md>)

B1 · GPIO PWM

### 学习目标

说明打包颜色字节与占空比、极性、电阻选择及请求/确认/观察状态。

### 原理与计算示例

双色 LED 含两个发光结。PWM 占空比是每周期导通时间的比例：占空比百分数 = 100 × 导通时间 / 周期。源颜色字节 b 换算为 100 × b / 255 百分数，b = 128 时约为 50.2%。模拟器确认占空比请求；亮度、电流与极性需要实测。

### 前提与器材

模拟只需要本版本和兼容 Python 环境，无需板卡或源笔记本。后续实物器材暂定为已识别的双色 LED模块、合适控制器或接口、已核实供电，以及所需驱动或电平转换。准确元件型号与额定值尚未核实。

### 来源与静态阅读

来源引用: `1.双色LED实验.ipynb`. 原始来源 SHA256:

`844f481caa857ae5865b31cd0279bcf9c08735aeca7c0f4de0f78505ece0aea5`

红灯 GPIO17、绿灯 GPIO18；源 PWM 为 2000 Hz，将打包颜色 0..255 映射至 0..1 占空比，0.5 s 切换。

- 本次静态阅读未确认其他缺陷；不代表代码正确性认证。

### 连接与资源分配

实物接线草案  准确设备尚未核实. 这些值来自提供的源码，不是批准线表。必须按准确板卡核对 BCM 与物理针脚编号。在分配共享管脚、地址、功率和接口所有权之前，不能同时连接多个课程。

| 接口 | 来源引用 |
| --- | --- |
| 源码中的 BCM GPIO | 17, 18 |
| 源码明确的 I²C 地址 | 未明确记录 |
| 源码中的 ADC 通道 | 未明确记录 |

确认共阳/共阴、串联电阻、极性及逻辑驱动电流；上述管脚仅属本课配置。

### PV 参考 

SIM: `TRAIN:SIM:KIT:1:`  HW: `TRAIN:HW:KIT:1:`

公共设备、输出元数据和模拟控制见手册与 PV 搜索。下表为本案例目录中的通道。硬件命名空间为后续已核实后端预留。

| 后缀 | 类型 | 访问 | 单位 | 含义与限值 |
| --- | --- | --- | --- | --- |
| `RED:SET` | float | rw | % | requested value 0 .. 100 |
| `RED:ACK` | float | ro | % | driver ack |
| `GREEN:SET` | float | rw | % | requested value 0 .. 100 |
| `GREEN:ACK` | float | ro | % | driver ack |
| `PWM:FREQUENCY` | float | rw | Hz | configured parameter 1 .. 20000 |

### 模拟操作

1. 运行 `doctor`，校验 `examples/sim.json`，再执行 `python -m epics_lab run --desktop`。
2. 选择案例 1，确认 SIM 模式、连接、质量及最后有效样本的年龄。
3. 观察基线。输入课程使用合成输入或按键控制；输出课程先明确使能，再修改允许范围内请求并比较确认。类型与限值见表。
4. 按下表练习正常场景。通过 `record` 或桌面操作保存，使用 `report` 重新打开，检查配置、质量、样本与输出位置。
5. 恢复 normal 故障状态，输出课程请求 STOP，停止记录并关闭本实例拥有的模拟器。

### 故障练习与结束清理

使用 `SIM:FAULT` 选择 `freeze`、`disconnect`、`malformed`，之后恢复 `normal`。冻结保留最后成功时间戳，超过配置阈值后陈旧；失联必须显示失联质量。无效值应被拒绝，不能把旧确认当作新接受。`SIM:DELAY` 用于有界延迟。输出在重连后需要明确重新使能。这里的场景是待执行程序，不是已有通过证书。

| 场景 | 步骤 |
| --- | --- |
| normal | 分别设置红绿通道并回放源代码四种颜色；ACK 反映已接受请求。 |
| invalid | 拒绝负值、超过 100%、NaN 及非正频率；启动时不自动输出。 |
| stale | 冻结成功采样；超过配置时限后 QUALITY 为 STALE，时间戳不再推进。 |
| disconnect | 注入适配器失联；标记 DISCONNECTED，不再发布新的有效采样，再验证有限重试及重连。 |
| limits | 按拟定 PV 边界校验输入；启用实物后端前，依据准确模块型号批准电气及工作限值。 |
| stop | STOP 请求本课的非激活状态；模拟验证确认时限，实物阶段观察输出。重连或重启后必须明确重新使能。 |

### 验收记录

分别记录模拟输入、预期值和观察值，IOC 读写监视与时间戳，界面任务、保存和重开，双语内容和每种格式渲染。链接实际验证文件，未执行项目标为未测试。

实物记录仍未完成。填写准确设备和固件、已批准线表、供电、操作者和日期、参考仪器、容差、实测结果与证据路径。观察独立颜色、关闭及多档占空比；记录已核实接线表，可用时测量 PWM。

### 可编辑实物接线记录——草案

下表仅转录源码观察，不能批准任何接线。实物使用前逐项填写目标端子、物理针脚、方向、电压域、供电/地、驱动级、总线所有权、参考图与核实人员。这里不推断电源与接地。

| 源码观察 | 准确目标端子 | 编号体系 | 方向/电平 | 核实证据 |
| --- | --- | --- | --- | --- |
| BCM 17 | 未核实——填写准确设备 | BCM；物理针脚未核实 | 未核实——填写准确设备 | 未核实——填写准确设备 |
| BCM 18 | 未核实——填写准确设备 | BCM；物理针脚未核实 | 未核实——填写准确设备 | 未核实——填写准确设备 |

### 来源与更新记录

手册 ID：`kit-1`。来源哈希随本 ID 保存在[目录](<../CATALOGUE.json>)。修改下列已维护来源或代码元数据后重建；不能通过修改生成手册来改变设备行为。

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 10. 套件案例 2：RGB LED 灯 {#manual-kit-2}

手册版本 2026-10-25.1。本手册用于模拟学习与参考。实际 IOC/客户端检查、文档页面检查与实物调试各自保留独立证据，请查阅当前交接和验证记录。合成模型观察与 ACK 不是独立实物测量。

混合红、蓝与品红

### 做完一个完整实验

1. 在本版本目录打开 **Start_Kit_Examples.command**。在课程选择框选 **案例 2**，点击 **Start simulation**，等到 **SIM** 数据已连接且新鲜。
2. 在示例选择框选一个有名称的示例。点击 **Load example**：只填入有名称的控件，不发送设备请求。
3. 如果本页说明示例需要使能输出，点击 **Enable outputs**。载入示例不会自动使能。
4. 点击一次 **Apply example**。程序发送下面列出的有界步骤，等待预期观察，并按模型判据显示 **PASS** 或 **FAIL**。运行时观察数值；界面显示可能四舍五入，自动检查则使用下表的精确容差。如果步骤列出 STOP，程序会在结束前自动发送 STOP。也可改一个有名称的输入框，再点击相邻的 **Apply**，完成你自己的单项实验。
5. 点击 **Save selected lesson**，再点击 **Open saved result**。桌面在 `outputs/example-2-YYYYMMDD-HHMMSS-microseconds/` 下显示真实的完整结果目录。在 `report.html` 找到本案例、读回值与质量。卡片显示最后值和 **Recorded range（记录范围）**；步骤以 STOP 结束时，最后的输出 ACK 可能为零。通过 **Scalar CSV** 链接（`scalars.csv`）查找先前各步数值，通过目录中的 `commands.jsonl` 查看请求，并记下完整目录。保存报错不代表已有结果。
6. 点击 **STOP**，有相应状态时等到输出已禁用、停止已确认；再点击 **Stop simulation**。重新打开已保存结果。打开 HTML 报告不会发送设备请求。

网页用于阅读，链接不会启动桌面或发送控制。这里仅使用本机模拟器，无需板卡或接线。

### 精确示例与观察结果


**输出使能：点击 Apply example 前必须使能。**

#### 混合红、蓝与品红

| 步骤 | Apply example 发出的请求 | 预期软件观察 |
| --- | --- | --- |
| 1 | 红色占空比 (`RED:SET`) → `100`; 绿色占空比 (`GREEN:SET`) → `0`; 蓝色占空比 (`BLUE:SET`) → `0` | 约 0.5 s 后：红色已接受占空比 (`RED:ACK`) = `100`; 绿色已接受占空比 (`GREEN:ACK`) = `0`; 蓝色已接受占空比 (`BLUE:ACK`) = `0`. 仅请求红色。 |
| 2 | 蓝色占空比 (`BLUE:SET`) → `100` | 约 0.5 s 后：红色已接受占空比 (`RED:ACK`) = `100`; 蓝色已接受占空比 (`BLUE:ACK`) = `100`. 加蓝得到已确认品红三元组[100,0,100]；各通道分别写入。 |
| 3 | 红色占空比 (`RED:SET`) → `0` | 约 0.5 s 后：红色已接受占空比 (`RED:ACK`) = `0`; 蓝色已接受占空比 (`BLUE:ACK`) = `100`. 移除红色，仅留蓝色。 |
| 4 | STOP并禁用输出 (`STOP`) → `1` | 约 0.5 s 后：输出许可确认 (`ENABLED`) = `0`; STOP:ACK (`STOP:ACK`) = `1`. 示例发送 STOP；确认输出已禁用，再保存运行。 |


### 下次可自行修改的控件

| 控件 | 允许范围/选项 | 单位 | 含义 |
| --- | --- | --- | --- |
| 未使用的测试量（当前模型） (`SIM:INPUT`) | 0 … 255 | unused | 此案例不使用 SIM:INPUT。请使用下方命名命令或随时间变化的通道；修改此数值不产生案例特有效果。 |
| 红色占空比 (`RED:SET`) | 0 … 100 | % |  |
| 绿色占空比 (`GREEN:SET`) | 0 … 100 | % |  |
| 蓝色占空比 (`BLUE:SET`) | 0 … 100 | % |  |
| 采样间隔 (`SAMPLE:PERIOD`) | 0.05 … 10 | s | 示例假定0.2秒采样；有效采样不快于此间隔。 |
| 采集请求 (`ACQ:ENABLE`) | 暂停 (`0`); 采集 (`1`) |  |  |
| 合成样本故障 (`SIM:FAULT`) | 正常 (`normal`); 冻结 (`freeze`); 畸形 (`malformed`); 断连 (`disconnect`) |  | 冻结保持样本并最终老化为STALE；畸形使无效；断连还停止输出。恢复正常不会重新使能输出。 |
| 明确使能输出 (`ENABLE`) | 0 … 1 |  |  |
| STOP并禁用输出 (`STOP`) | 0 … 1 |  |  |

### 这些数值表示什么

| 读回值 | 单位 | 模型/公式 | 解释 | 证据类别 |
| --- | --- | --- | --- | --- |
| 红色已接受占空比 (`RED:ACK`) | % | 采样／延迟后等于最近接受的 RED:SET | 模拟驱动确认；没有实测亮度。 | accepted_command |
| 绿色已接受占空比 (`GREEN:ACK`) | % | 采样／延迟后等于最近接受的 GREEN:SET | 模拟驱动确认；没有实测亮度。 | accepted_command |
| 蓝色已接受占空比 (`BLUE:ACK`) | % | 采样／延迟后等于最近接受的 BLUE:SET | 模拟驱动确认；各通道分别发命令。 | accepted_command |
| 输出许可确认 (`ENABLED`) |  | 明确 ENABLE→1；STOP→0 | 模拟器接受的许可，并非电气通电观察。 | accepted_command |
| 采样质量 (`QUALITY`) |  | 正常→GOOD；冻结并超过时限→STALE；畸形→INVALID；断连→DISCONNECTED | 合成新鲜度与故障状态；不能认证硬件。 | synthetic_sample |

### 看不到预期结果时

先检查已连接、数据新鲜。确认 **Load example** 之后又点了 **Apply example**，需要时已使能输出。阅读界面失败信息；请求值与 ACK 是两个概念。STOP 或重启后必须重新明确使能。改变实验前先保存失败证据，不要把其他案例或运行的 PASS 当成本次结果。

以上判据是自主编写的合成模型预期行为。ACK 是模拟驱动确认，不是独立实物测量。本页不提供已核实的实物接线、引脚分配、模块身份或 WAGO 寄存器表；连接真实设备前必须另行核实。

[返回学习路线](<../../site/more-examples_zh.html>) · [早期完整案例参考](<../../site/lesson-2_zh.html>) · [可编辑路线源码](<../../docs/content/MORE_EXAMPLES_ZH.md>)

B2 · GPIO PWM

### 学习目标

包含混色、三通道原子更新及初学者预设。

### 原理与计算示例

RGB 颜色由三个独立通道合成。颜色字节 (255, 128, 0) 对应占空比约为 (100, 50.2, 0)%。该换算未包含 LED 光谱与人眼灵敏度。实物需确认共阳或共阴结构，并分别限制各通道电流。

### 前提与器材

模拟只需要本版本和兼容 Python 环境，无需板卡或源笔记本。后续实物器材暂定为已识别的RGB LED 灯模块、合适控制器或接口、已核实供电，以及所需驱动或电平转换。准确元件型号与额定值尚未核实。

### 来源与静态阅读

来源引用: `2.RGB-LED灯实验.ipynb`. 原始来源 SHA256:

`68c82912a7e2cdbb1686773766b8903b74a9216acac850d436ace523486d939f`

RGBLED 使用 GPIO17/18/27，0.5 s 依次显示红绿蓝黄品红青。

- 本次静态阅读未确认其他缺陷；不代表代码正确性认证。

### 连接与资源分配

实物接线草案  准确设备尚未核实. 这些值来自提供的源码，不是批准线表。必须按准确板卡核对 BCM 与物理针脚编号。在分配共享管脚、地址、功率和接口所有权之前，不能同时连接多个课程。

| 接口 | 来源引用 |
| --- | --- |
| 源码中的 BCM GPIO | 17, 18, 27 |
| 源码明确的 I²C 地址 | 未明确记录 |
| 源码中的 ADC 通道 | 未明确记录 |

确认颜色通道次序及公共端；案例 37 使用不同 RGB 配置。

### PV 参考 

SIM: `TRAIN:SIM:KIT:2:`  HW: `TRAIN:HW:KIT:2:`

公共设备、输出元数据和模拟控制见手册与 PV 搜索。下表为本案例目录中的通道。硬件命名空间为后续已核实后端预留。

| 后缀 | 类型 | 访问 | 单位 | 含义与限值 |
| --- | --- | --- | --- | --- |
| `RED:SET` | float | rw | % | requested value 0 .. 100 |
| `RED:ACK` | float | ro | % | driver ack |
| `GREEN:SET` | float | rw | % | requested value 0 .. 100 |
| `GREEN:ACK` | float | ro | % | driver ack |
| `BLUE:SET` | float | rw | % | requested value 0 .. 100 |
| `BLUE:ACK` | float | ro | % | driver ack |

### 模拟操作

1. 运行 `doctor`，校验 `examples/sim.json`，再执行 `python -m epics_lab run --desktop`。
2. 选择案例 2，确认 SIM 模式、连接、质量及最后有效样本的年龄。
3. 观察基线。输入课程使用合成输入或按键控制；输出课程先明确使能，再修改允许范围内请求并比较确认。类型与限值见表。
4. 按下表练习正常场景。通过 `record` 或桌面操作保存，使用 `report` 重新打开，检查配置、质量、样本与输出位置。
5. 恢复 normal 故障状态，输出课程请求 STOP，停止记录并关闭本实例拥有的模拟器。

### 故障练习与结束清理

使用 `SIM:FAULT` 选择 `freeze`、`disconnect`、`malformed`，之后恢复 `normal`。冻结保留最后成功时间戳，超过配置阈值后陈旧；失联必须显示失联质量。无效值应被拒绝，不能把旧确认当作新接受。`SIM:DELAY` 用于有界延迟。输出在重连后需要明确重新使能。这里的场景是待执行程序，不是已有通过证书。

| 场景 | 步骤 |
| --- | --- |
| normal | 回放原色及混色，并核对百分比值。 |
| invalid | 拒绝错误三元组、通道越界及部分更新；颜色须原子提交。 |
| stale | 冻结成功采样；超过配置时限后 QUALITY 为 STALE，时间戳不再推进。 |
| disconnect | 注入适配器失联；标记 DISCONNECTED，不再发布新的有效采样，再验证有限重试及重连。 |
| limits | 按拟定 PV 边界校验输入；启用实物后端前，依据准确模块型号批准电气及工作限值。 |
| stop | STOP 请求本课的非激活状态；模拟验证确认时限，实物阶段观察输出。重连或重启后必须明确重新使能。 |

### 验收记录

分别记录模拟输入、预期值和观察值，IOC 读写监视与时间戳，界面任务、保存和重开，双语内容和每种格式渲染。链接实际验证文件，未执行项目标为未测试。

实物记录仍未完成。填写准确设备和固件、已批准线表、供电、操作者和日期、参考仪器、容差、实测结果与证据路径。核实接线后观察三个独立通道及六种命名颜色。

### 可编辑实物接线记录——草案

下表仅转录源码观察，不能批准任何接线。实物使用前逐项填写目标端子、物理针脚、方向、电压域、供电/地、驱动级、总线所有权、参考图与核实人员。这里不推断电源与接地。

| 源码观察 | 准确目标端子 | 编号体系 | 方向/电平 | 核实证据 |
| --- | --- | --- | --- | --- |
| BCM 17 | 未核实——填写准确设备 | BCM；物理针脚未核实 | 未核实——填写准确设备 | 未核实——填写准确设备 |
| BCM 18 | 未核实——填写准确设备 | BCM；物理针脚未核实 | 未核实——填写准确设备 | 未核实——填写准确设备 |
| BCM 27 | 未核实——填写准确设备 | BCM；物理针脚未核实 | 未核实——填写准确设备 | 未核实——填写准确设备 |

### 来源与更新记录

手册 ID：`kit-2`。来源哈希随本 ID 保存在[目录](<../CATALOGUE.json>)。修改下列已维护来源或代码元数据后重建；不能通过修改生成手册来改变设备行为。

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 11. 套件案例 4：继电器 {#manual-kit-4}

手册版本 2026-10-25.1。本手册用于模拟学习与参考。实际 IOC/客户端检查、文档页面检查与实物调试各自保留独立证据，请查阅当前交接和验证记录。合成模型观察与 ACK 不是独立实物测量。

请求继电器开，再关

### 做完一个完整实验

1. 在本版本目录打开 **Start_Kit_Examples.command**。在课程选择框选 **案例 4**，点击 **Start simulation**，等到 **SIM** 数据已连接且新鲜。
2. 在示例选择框选一个有名称的示例。点击 **Load example**：只填入有名称的控件，不发送设备请求。
3. 如果本页说明示例需要使能输出，点击 **Enable outputs**。载入示例不会自动使能。
4. 点击一次 **Apply example**。程序发送下面列出的有界步骤，等待预期观察，并按模型判据显示 **PASS** 或 **FAIL**。运行时观察数值；界面显示可能四舍五入，自动检查则使用下表的精确容差。如果步骤列出 STOP，程序会在结束前自动发送 STOP。也可改一个有名称的输入框，再点击相邻的 **Apply**，完成你自己的单项实验。
5. 点击 **Save selected lesson**，再点击 **Open saved result**。桌面在 `outputs/example-4-YYYYMMDD-HHMMSS-microseconds/` 下显示真实的完整结果目录。在 `report.html` 找到本案例、读回值与质量。卡片显示最后值和 **Recorded range（记录范围）**；步骤以 STOP 结束时，最后的输出 ACK 可能为零。通过 **Scalar CSV** 链接（`scalars.csv`）查找先前各步数值，通过目录中的 `commands.jsonl` 查看请求，并记下完整目录。保存报错不代表已有结果。
6. 点击 **STOP**，有相应状态时等到输出已禁用、停止已确认；再点击 **Stop simulation**。重新打开已保存结果。打开 HTML 报告不会发送设备请求。

网页用于阅读，链接不会启动桌面或发送控制。这里仅使用本机模拟器，无需板卡或接线。

### 精确示例与观察结果


**输出使能：点击 Apply example 前必须使能。**

#### 请求继电器开，再关

| 步骤 | Apply example 发出的请求 | 预期软件观察 |
| --- | --- | --- |
| 1 | 输出请求 (`STATE:SET`) → `1` | 约 0.5 s 后：已接受输出状态 (`STATE:ACK`) = `1`. 明确发送开启命令；STATE:SET只写，请读STATE:ACK。 |
| 2 | 输出请求 (`STATE:SET`) → `0` | 约 0.5 s 后：已接受输出状态 (`STATE:ACK`) = `0`. 发送关闭，确认接受状态恢复0。 |
| 3 | STOP并禁用输出 (`STOP`) → `1` | 约 0.5 s 后：输出许可确认 (`ENABLED`) = `0`; 停止确认 (`STOP:ACK`) = `1`. 示例发送 STOP；确认输出已禁用，再保存运行。 |


### 下次可自行修改的控件

| 控件 | 允许范围/选项 | 单位 | 含义 |
| --- | --- | --- | --- |
| 未使用的测试量（当前模型） (`SIM:INPUT`) | 0 … 255 | unused | 此案例不使用 SIM:INPUT。请使用下方命名命令或随时间变化的通道；修改此数值不产生案例特有效果。 |
| 输出请求 (`STATE:SET`) | 关闭／未激活 (`0`); 开启／激活 (`1`) |  |  |
| 采样间隔 (`SAMPLE:PERIOD`) | 0.05 … 10 | s | 示例假定0.2秒采样；有效采样不快于此间隔。 |
| 采集请求 (`ACQ:ENABLE`) | 暂停 (`0`); 采集 (`1`) |  |  |
| 合成样本故障 (`SIM:FAULT`) | 正常 (`normal`); 冻结 (`freeze`); 畸形 (`malformed`); 断连 (`disconnect`) |  | 冻结保持样本并最终老化为STALE；畸形使无效；断连还停止输出。恢复正常不会重新使能输出。 |
| 明确使能输出 (`ENABLE`) | 0 … 1 |  |  |
| STOP并禁用输出 (`STOP`) | 0 … 1 |  |  |

### 这些数值表示什么

| 读回值 | 单位 | 模型/公式 | 解释 | 证据类别 |
| --- | --- | --- | --- | --- |
| 已接受输出状态 (`STATE:ACK`) |  | 已接受 STATE:SET→STATE:ACK | 仅驱动确认；没有继电器触点、光束或声音测量。 | accepted_command |
| 输出许可确认 (`ENABLED`) |  | 明确 ENABLE→1；STOP→0 | 模拟器接受的许可，并非电气通电观察。 | accepted_command |
| 停止确认 (`STOP:ACK`) |  | STOP→1 | 合成驱动停止确认。 | accepted_command |
| 采样质量 (`QUALITY`) |  | 正常→GOOD；冻结并超过时限→STALE；畸形→INVALID；断连→DISCONNECTED | 合成新鲜度与故障状态；不能认证硬件。 | synthetic_sample |

### 看不到预期结果时

先检查已连接、数据新鲜。确认 **Load example** 之后又点了 **Apply example**，需要时已使能输出。阅读界面失败信息；请求值与 ACK 是两个概念。STOP 或重启后必须重新明确使能。改变实验前先保存失败证据，不要把其他案例或运行的 PASS 当成本次结果。

以上判据是自主编写的合成模型预期行为。ACK 是模拟驱动确认，不是独立实物测量。本页不提供已核实的实物接线、引脚分配、模块身份或 WAGO 寄存器表；连接真实设备前必须另行核实。

[返回学习路线](<../../site/more-examples_zh.html>) · [早期完整案例参考](<../../site/lesson-4_zh.html>) · [可编辑路线源码](<../../docs/content/MORE_EXAMPLES_ZH.md>)

B7 · GPIO digital output

### 学习目标

给出触点图，区分控制电压、被控回路及线圈驱动。

### 原理与计算示例

继电器命令通过合适驱动级控制线圈。软件确认表示线圈请求已接受，不能证明触点导通。实物测试前需核实常开、常闭、公共端、线圈供电、续流保护与触点额定值。

### 前提与器材

模拟只需要本版本和兼容 Python 环境，无需板卡或源笔记本。后续实物器材暂定为已识别的继电器模块、合适控制器或接口、已核实供电，以及所需驱动或电平转换。准确元件型号与额定值尚未核实。

### 来源与静态阅读

来源引用: `4.继电器实验.ipynb`. 原始来源 SHA256:

`a27bd612affa8d31b9b1a4a9632e5120da78d5ec84378c2cb1b5661fcbee83a0`

源代码用 LED(17) 抽象继电器，初始化关闭，0.5 s 开关交替。

- 本次静态阅读未确认其他缺陷；不代表代码正确性认证。

### 连接与资源分配

实物接线草案  准确设备尚未核实. 这些值来自提供的源码，不是批准线表。必须按准确板卡核对 BCM 与物理针脚编号。在分配共享管脚、地址、功率和接口所有权之前，不能同时连接多个课程。

| 接口 | 来源引用 |
| --- | --- |
| 源码中的 BCM GPIO | 17 |
| 源码明确的 I²C 地址 | 未明确记录 |
| 源码中的 ADC 通道 | 未明确记录 |

确认触发极性、线圈/驱动供电、隔离及 COM/NO/NC；首个实物练习采用隔离低能量负载。

### PV 参考 

SIM: `TRAIN:SIM:KIT:4:`  HW: `TRAIN:HW:KIT:4:`

公共设备、输出元数据和模拟控制见手册与 PV 搜索。下表为本案例目录中的通道。硬件命名空间为后续已核实后端预留。

| 后缀 | 类型 | 访问 | 单位 | 含义与限值 |
| --- | --- | --- | --- | --- |
| `STATE:SET` | enum | wo |  | command 0 .. 1 |
| `STATE:ACK` | enum | ro |  | driver ack |

### 模拟操作

1. 运行 `doctor`，校验 `examples/sim.json`，再执行 `python -m epics_lab run --desktop`。
2. 选择案例 4，确认 SIM 模式、连接、质量及最后有效样本的年龄。
3. 观察基线。输入课程使用合成输入或按键控制；输出课程先明确使能，再修改允许范围内请求并比较确认。类型与限值见表。
4. 按下表练习正常场景。通过 `record` 或桌面操作保存，使用 `report` 重新打开，检查配置、质量、样本与输出位置。
5. 恢复 normal 故障状态，输出课程请求 STOP，停止记录并关闭本实例拥有的模拟器。

### 故障练习与结束清理

使用 `SIM:FAULT` 选择 `freeze`、`disconnect`、`malformed`，之后恢复 `normal`。冻结保留最后成功时间戳，超过配置阈值后陈旧；失联必须显示失联质量。无效值应被拒绝，不能把旧确认当作新接受。`SIM:DELAY` 用于有界延迟。输出在重连后需要明确重新使能。这里的场景是待执行程序，不是已有通过证书。

| 场景 | 步骤 |
| --- | --- |
| normal | 使能后切换逻辑状态，验证默认关闭及明确使能。 |
| invalid | 拒绝非布尔状态及超过本课配置频率的快速切换。 |
| stale | 冻结成功采样；超过配置时限后 QUALITY 为 STALE，时间戳不再推进。 |
| disconnect | 注入适配器失联；标记 DISCONNECTED，不再发布新的有效采样，再验证有限重试及重连。 |
| limits | 按拟定 PV 边界校验输入；启用实物后端前，依据准确模块型号批准电气及工作限值。 |
| stop | STOP 请求本课的非激活状态；模拟验证确认时限，实物阶段观察输出。重连或重启后必须明确重新使能。 |

### 验收记录

分别记录模拟输入、预期值和观察值，IOC 读写监视与时间戳，界面任务、保存和重开，双语内容和每种格式渲染。链接实际验证文件，未执行项目标为未测试。

实物记录仍未完成。填写准确设备和固件、已批准线表、供电、操作者和日期、参考仪器、容差、实测结果与证据路径。观察两态及停止、重启、失联时触点导通性；仅驱动确认不足。

### 可编辑实物接线记录——草案

下表仅转录源码观察，不能批准任何接线。实物使用前逐项填写目标端子、物理针脚、方向、电压域、供电/地、驱动级、总线所有权、参考图与核实人员。这里不推断电源与接地。

| 源码观察 | 准确目标端子 | 编号体系 | 方向/电平 | 核实证据 |
| --- | --- | --- | --- | --- |
| BCM 17 | 未核实——填写准确设备 | BCM；物理针脚未核实 | 未核实——填写准确设备 | 未核实——填写准确设备 |

### 来源与更新记录

手册 ID：`kit-4`。来源哈希随本 ID 保存在[目录](<../CATALOGUE.json>)。修改下列已维护来源或代码元数据后重建；不能通过修改生成手册来改变设备行为。

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 12. 套件案例 5：激光模块输出 {#manual-kit-5}

手册版本 2026-10-25.1。本手册用于模拟学习与参考。实际 IOC/客户端检查、文档页面检查与实物调试各自保留独立证据，请查阅当前交接和验证记录。合成模型观察与 ACK 不是独立实物测量。

观察自动开启时限

### 做完一个完整实验

1. 在本版本目录打开 **Start_Kit_Examples.command**。在课程选择框选 **案例 5**，点击 **Start simulation**，等到 **SIM** 数据已连接且新鲜。
2. 在示例选择框选一个有名称的示例。点击 **Load example**：只填入有名称的控件，不发送设备请求。
3. 如果本页说明示例需要使能输出，点击 **Enable outputs**。载入示例不会自动使能。
4. 点击一次 **Apply example**。程序发送下面列出的有界步骤，等待预期观察，并按模型判据显示 **PASS** 或 **FAIL**。运行时观察数值；界面显示可能四舍五入，自动检查则使用下表的精确容差。如果步骤列出 STOP，程序会在结束前自动发送 STOP。也可改一个有名称的输入框，再点击相邻的 **Apply**，完成你自己的单项实验。
5. 点击 **Save selected lesson**，再点击 **Open saved result**。桌面在 `outputs/example-5-YYYYMMDD-HHMMSS-microseconds/` 下显示真实的完整结果目录。在 `report.html` 找到本案例、读回值与质量。卡片显示最后值和 **Recorded range（记录范围）**；步骤以 STOP 结束时，最后的输出 ACK 可能为零。通过 **Scalar CSV** 链接（`scalars.csv`）查找先前各步数值，通过目录中的 `commands.jsonl` 查看请求，并记下完整目录。保存报错不代表已有结果。
6. 点击 **STOP**，有相应状态时等到输出已禁用、停止已确认；再点击 **Stop simulation**。重新打开已保存结果。打开 HTML 报告不会发送设备请求。

网页用于阅读，链接不会启动桌面或发送控制。这里仅使用本机模拟器，无需板卡或接线。

### 精确示例与观察结果


**输出使能：点击 Apply example 前必须使能。**

#### 观察自动开启时限

| 步骤 | Apply example 发出的请求 | 预期软件观察 |
| --- | --- | --- |
| 1 | 模拟最大开启时间 (`ON:MAX_DURATION`) → `1`; 输出请求 (`STATE:SET`) → `1` | 约 0.4 s 后：已接受输出状态 (`STATE:ACK`) = `1`. 设一秒时限，再明确开启模拟模块。 |
| 2 | 不发送新请求，只观察 | 约 1.5 s 后：已接受输出状态 (`STATE:ACK`) = `0`; 输出许可确认 (`ENABLED`) = `0`. 等过时限；模型停止并禁用自身。 |
| 3 | STOP并禁用输出 (`STOP`) → `1` | 约 0.5 s 后：输出许可确认 (`ENABLED`) = `0`; 停止确认 (`STOP:ACK`) = `1`. 示例发送 STOP；确认输出已禁用，再保存运行。 |


### 下次可自行修改的控件

| 控件 | 允许范围/选项 | 单位 | 含义 |
| --- | --- | --- | --- |
| 未使用的测试量（当前模型） (`SIM:INPUT`) | 0 … 255 | unused | 此案例不使用 SIM:INPUT。请使用下方命名命令或随时间变化的通道；修改此数值不产生案例特有效果。 |
| 输出请求 (`STATE:SET`) | 关闭／未激活 (`0`); 开启／激活 (`1`) |  |  |
| 模拟最大开启时间 (`ON:MAX_DURATION`) | 0.05 … 10 | s |  |
| 采样间隔 (`SAMPLE:PERIOD`) | 0.05 … 10 | s | 示例假定0.2秒采样；有效采样不快于此间隔。 |
| 采集请求 (`ACQ:ENABLE`) | 暂停 (`0`); 采集 (`1`) |  |  |
| 合成样本故障 (`SIM:FAULT`) | 正常 (`normal`); 冻结 (`freeze`); 畸形 (`malformed`); 断连 (`disconnect`) |  | 冻结保持样本并最终老化为STALE；畸形使无效；断连还停止输出。恢复正常不会重新使能输出。 |
| 明确使能输出 (`ENABLE`) | 0 … 1 |  |  |
| STOP并禁用输出 (`STOP`) | 0 … 1 |  |  |

### 这些数值表示什么

| 读回值 | 单位 | 模型/公式 | 解释 | 证据类别 |
| --- | --- | --- | --- | --- |
| 已接受输出状态 (`STATE:ACK`) |  | 已接受 STATE:SET→STATE:ACK | 仅驱动确认；没有继电器触点、光束或声音测量。 | accepted_command |
| 输出许可确认 (`ENABLED`) |  | 明确 ENABLE→1；STOP→0 | 模拟器接受的许可，并非电气通电观察。 | accepted_command |
| 停止确认 (`STOP:ACK`) |  | STOP→1 | 合成驱动停止确认。 | accepted_command |
| 采样质量 (`QUALITY`) |  | 正常→GOOD；冻结并超过时限→STALE；畸形→INVALID；断连→DISCONNECTED | 合成新鲜度与故障状态；不能认证硬件。 | synthetic_sample |

### 看不到预期结果时

先检查已连接、数据新鲜。确认 **Load example** 之后又点了 **Apply example**，需要时已使能输出。阅读界面失败信息；请求值与 ACK 是两个概念。STOP 或重启后必须重新明确使能。改变实验前先保存失败证据，不要把其他案例或运行的 PASS 当成本次结果。

以上判据是自主编写的合成模型预期行为。ACK 是模拟驱动确认，不是独立实物测量。本页不提供已核实的实物接线、引脚分配、模块身份或 WAGO 寄存器表；连接真实设备前必须另行核实。

[返回学习路线](<../../site/more-examples_zh.html>) · [早期完整案例参考](<../../site/lesson-5_zh.html>) · [可编辑路线源码](<../../docs/content/MORE_EXAMPLES_ZH.md>)

B7 · GPIO digital output

### 学习目标

说明源程序控制发光器，不提供实测距离或光束存在回读。

### 原理与计算示例

本课用有时限的数字输出来表示激光模块控制。导通时限仅是教学软件参数，不能证明光功率、激光等级或实物联锁。先练习模拟状态变化，再依据准确模块资料制定实物流程。

### 前提与器材

模拟只需要本版本和兼容 Python 环境，无需板卡或源笔记本。后续实物器材暂定为已识别的激光模块输出模块、合适控制器或接口、已核实供电，以及所需驱动或电平转换。准确元件型号与额定值尚未核实。

### 来源与静态阅读

来源引用: `5.激光传感器实验.ipynb`. 原始来源 SHA256:

`b859ce97226e97e42eea2f3d1a44b31d5a07b40f3fd6384db20ce60f5b67b5cf`

源代码用 LED(17)，初始化关闭，0.5 s 交替开关；文件名称其为传感器。

- 文件标题为传感器，但程序仅输出控制；准确模块待确认。

### 连接与资源分配

实物接线草案  准确设备尚未核实. 这些值来自提供的源码，不是批准线表。必须按准确板卡核对 BCM 与物理针脚编号。在分配共享管脚、地址、功率和接口所有权之前，不能同时连接多个课程。

| 接口 | 来源引用 |
| --- | --- |
| 源码中的 BCM GPIO | 17 |
| 源码明确的 I²C 地址 | 未明确记录 |
| 源码中的 ADC 通道 | 未明确记录 |

确认发光模块型号、额定参数、极性与驱动；使能前核实受控演示布置。

### PV 参考 

SIM: `TRAIN:SIM:KIT:5:`  HW: `TRAIN:HW:KIT:5:`

公共设备、输出元数据和模拟控制见手册与 PV 搜索。下表为本案例目录中的通道。硬件命名空间为后续已核实后端预留。

| 后缀 | 类型 | 访问 | 单位 | 含义与限值 |
| --- | --- | --- | --- | --- |
| `STATE:SET` | enum | wo |  | command 0 .. 1 |
| `STATE:ACK` | enum | ro |  | driver ack |
| `ON:MAX_DURATION` | float | rw | s | configured parameter 0.05 .. 10 |

### 模拟操作

1. 运行 `doctor`，校验 `examples/sim.json`，再执行 `python -m epics_lab run --desktop`。
2. 选择案例 5，确认 SIM 模式、连接、质量及最后有效样本的年龄。
3. 观察基线。输入课程使用合成输入或按键控制；输出课程先明确使能，再修改允许范围内请求并比较确认。类型与限值见表。
4. 按下表练习正常场景。通过 `record` 或桌面操作保存，使用 `report` 重新打开，检查配置、质量、样本与输出位置。
5. 恢复 normal 故障状态，输出课程请求 STOP，停止记录并关闭本实例拥有的模拟器。

### 故障练习与结束清理

使用 `SIM:FAULT` 选择 `freeze`、`disconnect`、`malformed`，之后恢复 `normal`。冻结保留最后成功时间戳，超过配置阈值后陈旧；失联必须显示失联质量。无效值应被拒绝，不能把旧确认当作新接受。`SIM:DELAY` 用于有界延迟。输出在重连后需要明确重新使能。这里的场景是待执行程序，不是已有通过证书。

| 场景 | 步骤 |
| --- | --- |
| normal | 按最大开启时长限制脉冲，并回到非激活状态。 |
| invalid | 拒绝超长脉冲、无效时长及未使能的开启。 |
| stale | 冻结成功采样；超过配置时限后 QUALITY 为 STALE，时间戳不再推进。 |
| disconnect | 注入适配器失联；标记 DISCONNECTED，不再发布新的有效采样，再验证有限重试及重连。 |
| limits | 按拟定 PV 边界校验输入；启用实物后端前，依据准确模块型号批准电气及工作限值。 |
| stop | STOP 请求本课的非激活状态；模拟验证确认时限，实物阶段观察输出。重连或重启后必须明确重新使能。 |

### 验收记录

分别记录模拟输入、预期值和观察值，IOC 读写监视与时间戳，界面任务、保存和重开，双语内容和每种格式渲染。链接实际验证文件，未执行项目标为未测试。

实物记录仍未完成。填写准确设备和固件、已批准线表、供电、操作者和日期、参考仪器、容差、实测结果与证据路径。完成身份及布置核查后，使用适合目标观察关/开/关及失联/停止行为。

### 可编辑实物接线记录——草案

下表仅转录源码观察，不能批准任何接线。实物使用前逐项填写目标端子、物理针脚、方向、电压域、供电/地、驱动级、总线所有权、参考图与核实人员。这里不推断电源与接地。

| 源码观察 | 准确目标端子 | 编号体系 | 方向/电平 | 核实证据 |
| --- | --- | --- | --- | --- |
| BCM 17 | 未核实——填写准确设备 | BCM；物理针脚未核实 | 未核实——填写准确设备 | 未核实——填写准确设备 |

### 来源与更新记录

手册 ID：`kit-5`。来源哈希随本 ID 保存在[目录](<../CATALOGUE.json>)。修改下列已维护来源或代码元数据后重建；不能通过修改生成手册来改变设备行为。

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 13. 套件案例 6：轻触按键 {#manual-kit-6}

手册版本 2026-10-25.1。本手册用于模拟学习与参考。实际 IOC/客户端检查、文档页面检查与实物调试各自保留独立证据，请查阅当前交接和验证记录。合成模型观察与 ACK 不是独立实物测量。

按下再松开按键一次

### 做完一个完整实验

1. 在本版本目录打开 **Start_Kit_Examples.command**。在课程选择框选 **案例 6**，点击 **Start simulation**，等到 **SIM** 数据已连接且新鲜。
2. 在示例选择框选一个有名称的示例。点击 **Load example**：只填入有名称的控件，不发送设备请求。
3. 如果本页说明示例需要使能输出，点击 **Enable outputs**。载入示例不会自动使能。
4. 点击一次 **Apply example**。程序发送下面列出的有界步骤，等待预期观察，并按模型判据显示 **PASS** 或 **FAIL**。运行时观察数值；界面显示可能四舍五入，自动检查则使用下表的精确容差。如果步骤列出 STOP，程序会在结束前自动发送 STOP。也可改一个有名称的输入框，再点击相邻的 **Apply**，完成你自己的单项实验。
5. 点击 **Save selected lesson**，再点击 **Open saved result**。桌面在 `outputs/example-6-YYYYMMDD-HHMMSS-microseconds/` 下显示真实的完整结果目录。在 `report.html` 找到本案例、读回值与质量。卡片显示最后值和 **Recorded range（记录范围）**；步骤以 STOP 结束时，最后的输出 ACK 可能为零。通过 **Scalar CSV** 链接（`scalars.csv`）查找先前各步数值，通过目录中的 `commands.jsonl` 查看请求，并记下完整目录。保存报错不代表已有结果。
6. 点击 **STOP**，有相应状态时等到输出已禁用、停止已确认；再点击 **Stop simulation**。重新打开已保存结果。打开 HTML 报告不会发送设备请求。

网页用于阅读，链接不会启动桌面或发送控制。这里仅使用本机模拟器，无需板卡或接线。

### 精确示例与观察结果


**输出使能：点击 Apply example 前必须使能。**

#### 按下再松开按键一次

| 步骤 | Apply example 发出的请求 | 预期软件观察 |
| --- | --- | --- |
| 1 | 按键电平 (`SIM:INPUT`) → `0` | 约 0.5 s 后：按键激活 (`BUTTON:STATE`) = `0`. 输入未激活0，等待采到释放。 |
| 2 | 按键电平 (`SIM:INPUT`) → `1` | 约 0.5 s 后：按键激活 (`BUTTON:STATE`) = `1`. 输入激活1，保持到可见已采样激活状态。 |
| 3 | 按键电平 (`SIM:INPUT`) → `0` | 约 0.5 s 后：按键激活 (`BUTTON:STATE`) = `0`. 释放为0；保存完整的未激活→激活→未激活轨迹。 |
| 4 | STOP并禁用输出 (`STOP`) → `1` | 约 0.5 s 后：ENABLED (`ENABLED`) = `0`; STOP:ACK (`STOP:ACK`) = `1`. 示例发送 STOP；确认输出已禁用，再保存运行。 |


### 下次可自行修改的控件

| 控件 | 允许范围/选项 | 单位 | 含义 |
| --- | --- | --- | --- |
| 按键电平 (`SIM:INPUT`) | 关闭／未激活 (`0`); 开启／激活 (`1`) |  | 强制合成电平：0 未激活、1 激活。极性是教学约定，并非已核实接线。 |
| 最短有效边沿间隔 (`DEBOUNCE`) | 0 … 2 | s | 模型忽略间隔更短的状态变化；不合成触点波形。 |
| 采样间隔 (`SAMPLE:PERIOD`) | 0.05 … 10 | s | 示例假定0.2秒采样；有效采样不快于此间隔。 |
| 采集请求 (`ACQ:ENABLE`) | 暂停 (`0`); 采集 (`1`) |  |  |
| 合成样本故障 (`SIM:FAULT`) | 正常 (`normal`); 冻结 (`freeze`); 畸形 (`malformed`); 断连 (`disconnect`) |  | 冻结保持样本并最终老化为STALE；畸形使无效；断连还停止输出。恢复正常不会重新使能输出。 |
| 明确使能输出 (`ENABLE`) | 0 … 1 |  |  |
| STOP并禁用输出 (`STOP`) | 0 … 1 |  |  |

### 这些数值表示什么

| 读回值 | 单位 | 模型/公式 | 解释 | 证据类别 |
| --- | --- | --- | --- | --- |
| 按键激活 (`BUTTON:STATE`) |  | 强制输入>0→1；输入=0→0；可用时应用边沿间隔；PIR预热期间抑制 | 具有教学极性约定的合成电平，并非独立观察的传感器反馈。 | synthetic_sample |
| 已接受事件计数 (`EVENT:COUNT`) | count | 有效未激活→激活边沿 +1；声音案例在 RAW>THRESHOLD 且间隔>0.5 s 时增加 | 合成事件，并非独立观察的物理脉冲；STOP 不清零此计数。 | synthetic_sample |
| 激活状态红灯 (`IND:RED:ACK`) | % | 使能时为 100×状态，否则为 0 | 合成指示灯占空比确认。 | accepted_command |
| 未激活状态绿灯 (`IND:GREEN:ACK`) | % | 使能时为 100×(1-状态)，否则为 0 | 合成指示灯占空比确认。 | accepted_command |
| 采样质量 (`QUALITY`) |  | 正常→GOOD；冻结并超过时限→STALE；畸形→INVALID；断连→DISCONNECTED | 合成新鲜度与故障状态；不能认证硬件。 | synthetic_sample |

### 看不到预期结果时

先检查已连接、数据新鲜。确认 **Load example** 之后又点了 **Apply example**，需要时已使能输出。阅读界面失败信息；请求值与 ACK 是两个概念。STOP 或重启后必须重新明确使能。改变实验前先保存失败证据，不要把其他案例或运行的 PASS 当成本次结果。

以上判据是自主编写的合成模型预期行为。ACK 是模拟驱动确认，不是独立实物测量。本页不提供已核实的实物接线、引脚分配、模块身份或 WAGO 寄存器表；连接真实设备前必须另行核实。

[返回学习路线](<../../site/more-examples_zh.html>) · [早期完整案例参考](<../../site/lesson-6_zh.html>) · [可编辑路线源码](<../../docs/content/MORE_EXAMPLES_ZH.md>)

B1 · GPIO digital input + indicator outputs

### 学习目标

展示原始/激活/消抖状态与计数，区分暂停采集和关闭指示灯。

### 原理与计算示例

机械开关可能连续抖动。消抖要求状态满足配置的时间条件，事件计数器统计接受的上升沿。消抖时间为 0.05 s 时，间隔仅 0.01 s 的跳变不应被视为五次独立按键。输入有效极性与上下拉方式取决于实际模块。

### 前提与器材

模拟只需要本版本和兼容 Python 环境，无需板卡或源笔记本。后续实物器材暂定为已识别的轻触按键模块、合适控制器或接口、已核实供电，以及所需驱动或电平转换。准确元件型号与额定值尚未核实。

### 来源与静态阅读

来源引用: `6.轻触按键实验.ipynb`. 原始来源 SHA256:

`2a5d720bd417b49206671777ac7fd9d01904379a94e36ca2748d2931a43e18b6`

输入 GPIO17，红灯 GPIO18、绿灯 GPIO27；Button 默认上拉需核对依赖及实际模块。

- 源清理未明确关闭输入对象，仅清理指示灯，需修订。

### 连接与资源分配

实物接线草案  准确设备尚未核实. 这些值来自提供的源码，不是批准线表。必须按准确板卡核对 BCM 与物理针脚编号。在分配共享管脚、地址、功率和接口所有权之前，不能同时连接多个课程。

| 接口 | 来源引用 |
| --- | --- |
| 源码中的 BCM GPIO | 17, 18, 27 |
| 源码明确的 I²C 地址 | 未明确记录 |
| 源码中的 ADC 通道 | 未明确记录 |

确认模块电平极性、上下拉、供电及指示灯电阻；独占三个管脚。

### PV 参考 

SIM: `TRAIN:SIM:KIT:6:`  HW: `TRAIN:HW:KIT:6:`

公共设备、输出元数据和模拟控制见手册与 PV 搜索。下表为本案例目录中的通道。硬件命名空间为后续已核实后端预留。

| 后缀 | 类型 | 访问 | 单位 | 含义与限值 |
| --- | --- | --- | --- | --- |
| `BUTTON:STATE` | enum | ro |  | sample |
| `EVENT:COUNT` | integer | ro | count | sample |
| `DEBOUNCE` | float | rw | s | configured parameter 0 .. 2 |
| `IND:RED:ACK` | float | ro | % | driver ack |
| `IND:GREEN:ACK` | float | ro | % | driver ack |

### 模拟操作

1. 运行 `doctor`，校验 `examples/sim.json`，再执行 `python -m epics_lab run --desktop`。
2. 选择案例 6，确认 SIM 模式、连接、质量及最后有效样本的年龄。
3. 观察基线。输入课程使用合成输入或按键控制；输出课程先明确使能，再修改允许范围内请求并比较确认。类型与限值见表。
4. 按下表练习正常场景。通过 `record` 或桌面操作保存，使用 `report` 重新打开，检查配置、质量、样本与输出位置。
5. 恢复 normal 故障状态，输出课程请求 STOP，停止记录并关闭本实例拥有的模拟器。

### 故障练习与结束清理

使用 `SIM:FAULT` 选择 `freeze`、`disconnect`、`malformed`，之后恢复 `normal`。冻结保留最后成功时间戳，超过配置阈值后陈旧；失联必须显示失联质量。无效值应被拒绝，不能把旧确认当作新接受。`SIM:DELAY` 用于有界延迟。输出在重连后需要明确重新使能。这里的场景是待执行程序，不是已有通过证书。

| 场景 | 步骤 |
| --- | --- |
| normal | 回放按下/释放及抖动，统计消抖事件并更新指示灯。 |
| invalid | 注入抖动、窄脉冲及无效电平，说明事件与轮询能力边界。 |
| stale | 冻结成功采样；超过配置时限后 QUALITY 为 STALE，时间戳不再推进。 |
| disconnect | 注入适配器失联；标记 DISCONNECTED，不再发布新的有效采样，再验证有限重试及重连。 |
| limits | 按拟定 PV 边界校验输入；启用实物后端前，依据准确模块型号批准电气及工作限值。 |
| stop | STOP 请求本课的非激活状态；模拟验证确认时限，实物阶段观察输出。重连或重启后必须明确重新使能。 |

### 验收记录

分别记录模拟输入、预期值和观察值，IOC 读写监视与时间戳，界面任务、保存和重开，双语内容和每种格式渲染。链接实际验证文件，未执行项目标为未测试。

实物记录仍未完成。填写准确设备和固件、已批准线表、供电、操作者和日期、参考仪器、容差、实测结果与证据路径。多次操作实物输入，记录实际极性、事件计数与指示灯关系。

### 可编辑实物接线记录——草案

下表仅转录源码观察，不能批准任何接线。实物使用前逐项填写目标端子、物理针脚、方向、电压域、供电/地、驱动级、总线所有权、参考图与核实人员。这里不推断电源与接地。

| 源码观察 | 准确目标端子 | 编号体系 | 方向/电平 | 核实证据 |
| --- | --- | --- | --- | --- |
| BCM 17 | 未核实——填写准确设备 | BCM；物理针脚未核实 | 未核实——填写准确设备 | 未核实——填写准确设备 |
| BCM 18 | 未核实——填写准确设备 | BCM；物理针脚未核实 | 未核实——填写准确设备 | 未核实——填写准确设备 |
| BCM 27 | 未核实——填写准确设备 | BCM；物理针脚未核实 | 未核实——填写准确设备 | 未核实——填写准确设备 |

### 来源与更新记录

手册 ID：`kit-6`。来源哈希随本 ID 保存在[目录](<../CATALOGUE.json>)。修改下列已维护来源或代码元数据后重建；不能通过修改生成手册来改变设备行为。

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 14. 套件案例 7：倾斜开关 {#manual-kit-7}

手册版本 2026-10-25.1。本手册用于模拟学习与参考。实际 IOC/客户端检查、文档页面检查与实物调试各自保留独立证据，请查阅当前交接和验证记录。合成模型观察与 ACK 不是独立实物测量。

倾斜并复位虚拟开关

### 做完一个完整实验

1. 在本版本目录打开 **Start_Kit_Examples.command**。在课程选择框选 **案例 7**，点击 **Start simulation**，等到 **SIM** 数据已连接且新鲜。
2. 在示例选择框选一个有名称的示例。点击 **Load example**：只填入有名称的控件，不发送设备请求。
3. 如果本页说明示例需要使能输出，点击 **Enable outputs**。载入示例不会自动使能。
4. 点击一次 **Apply example**。程序发送下面列出的有界步骤，等待预期观察，并按模型判据显示 **PASS** 或 **FAIL**。运行时观察数值；界面显示可能四舍五入，自动检查则使用下表的精确容差。如果步骤列出 STOP，程序会在结束前自动发送 STOP。也可改一个有名称的输入框，再点击相邻的 **Apply**，完成你自己的单项实验。
5. 点击 **Save selected lesson**，再点击 **Open saved result**。桌面在 `outputs/example-7-YYYYMMDD-HHMMSS-microseconds/` 下显示真实的完整结果目录。在 `report.html` 找到本案例、读回值与质量。卡片显示最后值和 **Recorded range（记录范围）**；步骤以 STOP 结束时，最后的输出 ACK 可能为零。通过 **Scalar CSV** 链接（`scalars.csv`）查找先前各步数值，通过目录中的 `commands.jsonl` 查看请求，并记下完整目录。保存报错不代表已有结果。
6. 点击 **STOP**，有相应状态时等到输出已禁用、停止已确认；再点击 **Stop simulation**。重新打开已保存结果。打开 HTML 报告不会发送设备请求。

网页用于阅读，链接不会启动桌面或发送控制。这里仅使用本机模拟器，无需板卡或接线。

### 精确示例与观察结果


**输出使能：点击 Apply example 前必须使能。**

#### 倾斜并复位虚拟开关

| 步骤 | Apply example 发出的请求 | 预期软件观察 |
| --- | --- | --- |
| 1 | 倾斜开关电平 (`SIM:INPUT`) → `0` | 约 0.5 s 后：倾斜开关激活 (`TILT:STATE`) = `0`. 输入未激活0，等待采到释放。 |
| 2 | 倾斜开关电平 (`SIM:INPUT`) → `1` | 约 0.5 s 后：倾斜开关激活 (`TILT:STATE`) = `1`. 输入激活1，保持到可见已采样激活状态。 |
| 3 | 倾斜开关电平 (`SIM:INPUT`) → `0` | 约 0.5 s 后：倾斜开关激活 (`TILT:STATE`) = `0`. 释放为0；保存完整的未激活→激活→未激活轨迹。 |
| 4 | STOP并禁用输出 (`STOP`) → `1` | 约 0.5 s 后：ENABLED (`ENABLED`) = `0`; STOP:ACK (`STOP:ACK`) = `1`. 示例发送 STOP；确认输出已禁用，再保存运行。 |


### 下次可自行修改的控件

| 控件 | 允许范围/选项 | 单位 | 含义 |
| --- | --- | --- | --- |
| 倾斜开关电平 (`SIM:INPUT`) | 关闭／未激活 (`0`); 开启／激活 (`1`) |  | 强制合成电平：0 未激活、1 激活。极性是教学约定，并非已核实接线。 |
| 最短有效边沿间隔 (`DEBOUNCE`) | 0 … 2 | s | 模型忽略间隔更短的状态变化；不合成触点波形。 |
| 采样间隔 (`SAMPLE:PERIOD`) | 0.05 … 10 | s | 示例假定0.2秒采样；有效采样不快于此间隔。 |
| 采集请求 (`ACQ:ENABLE`) | 暂停 (`0`); 采集 (`1`) |  |  |
| 合成样本故障 (`SIM:FAULT`) | 正常 (`normal`); 冻结 (`freeze`); 畸形 (`malformed`); 断连 (`disconnect`) |  | 冻结保持样本并最终老化为STALE；畸形使无效；断连还停止输出。恢复正常不会重新使能输出。 |
| 明确使能输出 (`ENABLE`) | 0 … 1 |  |  |
| STOP并禁用输出 (`STOP`) | 0 … 1 |  |  |

### 这些数值表示什么

| 读回值 | 单位 | 模型/公式 | 解释 | 证据类别 |
| --- | --- | --- | --- | --- |
| 倾斜开关激活 (`TILT:STATE`) |  | 强制输入>0→1；输入=0→0；可用时应用边沿间隔；PIR预热期间抑制 | 具有教学极性约定的合成电平，并非独立观察的传感器反馈。 | synthetic_sample |
| 已接受事件计数 (`EVENT:COUNT`) | count | 有效未激活→激活边沿 +1；声音案例在 RAW>THRESHOLD 且间隔>0.5 s 时增加 | 合成事件，并非独立观察的物理脉冲；STOP 不清零此计数。 | synthetic_sample |
| 激活状态红灯 (`IND:RED:ACK`) | % | 使能时为 100×状态，否则为 0 | 合成指示灯占空比确认。 | accepted_command |
| 未激活状态绿灯 (`IND:GREEN:ACK`) | % | 使能时为 100×(1-状态)，否则为 0 | 合成指示灯占空比确认。 | accepted_command |
| 采样质量 (`QUALITY`) |  | 正常→GOOD；冻结并超过时限→STALE；畸形→INVALID；断连→DISCONNECTED | 合成新鲜度与故障状态；不能认证硬件。 | synthetic_sample |

### 看不到预期结果时

先检查已连接、数据新鲜。确认 **Load example** 之后又点了 **Apply example**，需要时已使能输出。阅读界面失败信息；请求值与 ACK 是两个概念。STOP 或重启后必须重新明确使能。改变实验前先保存失败证据，不要把其他案例或运行的 PASS 当成本次结果。

以上判据是自主编写的合成模型预期行为。ACK 是模拟驱动确认，不是独立实物测量。本页不提供已核实的实物接线、引脚分配、模块身份或 WAGO 寄存器表；连接真实设备前必须另行核实。

[返回学习路线](<../../site/more-examples_zh.html>) · [早期完整案例参考](<../../site/lesson-7_zh.html>) · [可编辑路线源码](<../../docs/content/MORE_EXAMPLES_ZH.md>)

B2 · GPIO digital input + indicator outputs

### 学习目标

展示原始/激活/消抖状态与计数，区分暂停采集和关闭指示灯。

### 原理与计算示例

倾斜开关随姿态改变触点状态。观察稳定输入与抖动输入的消抖计数差异。二值触点不能测量倾角、加速度或三维姿态。

### 前提与器材

模拟只需要本版本和兼容 Python 环境，无需板卡或源笔记本。后续实物器材暂定为已识别的倾斜开关模块、合适控制器或接口、已核实供电，以及所需驱动或电平转换。准确元件型号与额定值尚未核实。

### 来源与静态阅读

来源引用: `7.倾斜开关实验.ipynb`. 原始来源 SHA256:

`3843fac73e8fa73d03aa742010aeedabcedbb66f8f3e2ccdc17b94ae39aa0128`

输入 GPIO17，红灯 GPIO18、绿灯 GPIO27；Button 默认上拉需核对依赖及实际模块。

- 源清理未明确关闭输入对象，仅清理指示灯，需修订。

### 连接与资源分配

实物接线草案  准确设备尚未核实. 这些值来自提供的源码，不是批准线表。必须按准确板卡核对 BCM 与物理针脚编号。在分配共享管脚、地址、功率和接口所有权之前，不能同时连接多个课程。

| 接口 | 来源引用 |
| --- | --- |
| 源码中的 BCM GPIO | 17, 18, 27 |
| 源码明确的 I²C 地址 | 未明确记录 |
| 源码中的 ADC 通道 | 未明确记录 |

确认模块电平极性、上下拉、供电及指示灯电阻；独占三个管脚。

### PV 参考 

SIM: `TRAIN:SIM:KIT:7:`  HW: `TRAIN:HW:KIT:7:`

公共设备、输出元数据和模拟控制见手册与 PV 搜索。下表为本案例目录中的通道。硬件命名空间为后续已核实后端预留。

| 后缀 | 类型 | 访问 | 单位 | 含义与限值 |
| --- | --- | --- | --- | --- |
| `TILT:STATE` | enum | ro |  | sample |
| `EVENT:COUNT` | integer | ro | count | sample |
| `DEBOUNCE` | float | rw | s | configured parameter 0 .. 2 |
| `IND:RED:ACK` | float | ro | % | driver ack |
| `IND:GREEN:ACK` | float | ro | % | driver ack |

### 模拟操作

1. 运行 `doctor`，校验 `examples/sim.json`，再执行 `python -m epics_lab run --desktop`。
2. 选择案例 7，确认 SIM 模式、连接、质量及最后有效样本的年龄。
3. 观察基线。输入课程使用合成输入或按键控制；输出课程先明确使能，再修改允许范围内请求并比较确认。类型与限值见表。
4. 按下表练习正常场景。通过 `record` 或桌面操作保存，使用 `report` 重新打开，检查配置、质量、样本与输出位置。
5. 恢复 normal 故障状态，输出课程请求 STOP，停止记录并关闭本实例拥有的模拟器。

### 故障练习与结束清理

使用 `SIM:FAULT` 选择 `freeze`、`disconnect`、`malformed`，之后恢复 `normal`。冻结保留最后成功时间戳，超过配置阈值后陈旧；失联必须显示失联质量。无效值应被拒绝，不能把旧确认当作新接受。`SIM:DELAY` 用于有界延迟。输出在重连后需要明确重新使能。这里的场景是待执行程序，不是已有通过证书。

| 场景 | 步骤 |
| --- | --- |
| normal | 回放两种稳定姿态及抖动，统计消抖事件并更新指示灯。 |
| invalid | 注入抖动、窄脉冲及无效电平，说明事件与轮询能力边界。 |
| stale | 冻结成功采样；超过配置时限后 QUALITY 为 STALE，时间戳不再推进。 |
| disconnect | 注入适配器失联；标记 DISCONNECTED，不再发布新的有效采样，再验证有限重试及重连。 |
| limits | 按拟定 PV 边界校验输入；启用实物后端前，依据准确模块型号批准电气及工作限值。 |
| stop | STOP 请求本课的非激活状态；模拟验证确认时限，实物阶段观察输出。重连或重启后必须明确重新使能。 |

### 验收记录

分别记录模拟输入、预期值和观察值，IOC 读写监视与时间戳，界面任务、保存和重开，双语内容和每种格式渲染。链接实际验证文件，未执行项目标为未测试。

实物记录仍未完成。填写准确设备和固件、已批准线表、供电、操作者和日期、参考仪器、容差、实测结果与证据路径。多次操作实物输入，记录实际极性、事件计数与指示灯关系。

### 可编辑实物接线记录——草案

下表仅转录源码观察，不能批准任何接线。实物使用前逐项填写目标端子、物理针脚、方向、电压域、供电/地、驱动级、总线所有权、参考图与核实人员。这里不推断电源与接地。

| 源码观察 | 准确目标端子 | 编号体系 | 方向/电平 | 核实证据 |
| --- | --- | --- | --- | --- |
| BCM 17 | 未核实——填写准确设备 | BCM；物理针脚未核实 | 未核实——填写准确设备 | 未核实——填写准确设备 |
| BCM 18 | 未核实——填写准确设备 | BCM；物理针脚未核实 | 未核实——填写准确设备 | 未核实——填写准确设备 |
| BCM 27 | 未核实——填写准确设备 | BCM；物理针脚未核实 | 未核实——填写准确设备 | 未核实——填写准确设备 |

### 来源与更新记录

手册 ID：`kit-7`。来源哈希随本 ID 保存在[目录](<../CATALOGUE.json>)。修改下列已维护来源或代码元数据后重建；不能通过修改生成手册来改变设备行为。

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 15. 套件案例 8：振动开关 {#manual-kit-8}

手册版本 2026-10-25.1。本手册用于模拟学习与参考。实际 IOC/客户端检查、文档页面检查与实物调试各自保留独立证据，请查阅当前交接和验证记录。合成模型观察与 ACK 不是独立实物测量。

施加再释放一次振动电平事件

### 做完一个完整实验

1. 在本版本目录打开 **Start_Kit_Examples.command**。在课程选择框选 **案例 8**，点击 **Start simulation**，等到 **SIM** 数据已连接且新鲜。
2. 在示例选择框选一个有名称的示例。点击 **Load example**：只填入有名称的控件，不发送设备请求。
3. 如果本页说明示例需要使能输出，点击 **Enable outputs**。载入示例不会自动使能。
4. 点击一次 **Apply example**。程序发送下面列出的有界步骤，等待预期观察，并按模型判据显示 **PASS** 或 **FAIL**。运行时观察数值；界面显示可能四舍五入，自动检查则使用下表的精确容差。如果步骤列出 STOP，程序会在结束前自动发送 STOP。也可改一个有名称的输入框，再点击相邻的 **Apply**，完成你自己的单项实验。
5. 点击 **Save selected lesson**，再点击 **Open saved result**。桌面在 `outputs/example-8-YYYYMMDD-HHMMSS-microseconds/` 下显示真实的完整结果目录。在 `report.html` 找到本案例、读回值与质量。卡片显示最后值和 **Recorded range（记录范围）**；步骤以 STOP 结束时，最后的输出 ACK 可能为零。通过 **Scalar CSV** 链接（`scalars.csv`）查找先前各步数值，通过目录中的 `commands.jsonl` 查看请求，并记下完整目录。保存报错不代表已有结果。
6. 点击 **STOP**，有相应状态时等到输出已禁用、停止已确认；再点击 **Stop simulation**。重新打开已保存结果。打开 HTML 报告不会发送设备请求。

网页用于阅读，链接不会启动桌面或发送控制。这里仅使用本机模拟器，无需板卡或接线。

### 精确示例与观察结果


**输出使能：点击 Apply example 前必须使能。**

#### 施加再释放一次振动电平事件

| 步骤 | Apply example 发出的请求 | 预期软件观察 |
| --- | --- | --- |
| 1 | 振动开关电平 (`SIM:INPUT`) → `0` | 约 0.5 s 后：振动开关激活 (`VIBRATION:STATE`) = `0`. 输入未激活0，等待采到释放。 |
| 2 | 振动开关电平 (`SIM:INPUT`) → `1` | 约 0.5 s 后：振动开关激活 (`VIBRATION:STATE`) = `1`. 输入激活1，保持到可见已采样激活状态。 |
| 3 | 振动开关电平 (`SIM:INPUT`) → `0` | 约 0.5 s 后：振动开关激活 (`VIBRATION:STATE`) = `0`. 释放为0；保存完整的未激活→激活→未激活轨迹。 |
| 4 | STOP并禁用输出 (`STOP`) → `1` | 约 0.5 s 后：ENABLED (`ENABLED`) = `0`; STOP:ACK (`STOP:ACK`) = `1`. 示例发送 STOP；确认输出已禁用，再保存运行。 |


### 下次可自行修改的控件

| 控件 | 允许范围/选项 | 单位 | 含义 |
| --- | --- | --- | --- |
| 振动开关电平 (`SIM:INPUT`) | 关闭／未激活 (`0`); 开启／激活 (`1`) |  | 强制合成电平：0 未激活、1 激活。极性是教学约定，并非已核实接线。 |
| 最短有效边沿间隔 (`DEBOUNCE`) | 0 … 2 | s | 模型忽略间隔更短的状态变化；不合成触点波形。 |
| 采样间隔 (`SAMPLE:PERIOD`) | 0.05 … 10 | s | 示例假定0.2秒采样；有效采样不快于此间隔。 |
| 采集请求 (`ACQ:ENABLE`) | 暂停 (`0`); 采集 (`1`) |  |  |
| 合成样本故障 (`SIM:FAULT`) | 正常 (`normal`); 冻结 (`freeze`); 畸形 (`malformed`); 断连 (`disconnect`) |  | 冻结保持样本并最终老化为STALE；畸形使无效；断连还停止输出。恢复正常不会重新使能输出。 |
| 明确使能输出 (`ENABLE`) | 0 … 1 |  |  |
| STOP并禁用输出 (`STOP`) | 0 … 1 |  |  |

### 这些数值表示什么

| 读回值 | 单位 | 模型/公式 | 解释 | 证据类别 |
| --- | --- | --- | --- | --- |
| 振动开关激活 (`VIBRATION:STATE`) |  | 强制输入>0→1；输入=0→0；可用时应用边沿间隔；PIR预热期间抑制 | 具有教学极性约定的合成电平，并非独立观察的传感器反馈。 | synthetic_sample |
| 已接受事件计数 (`EVENT:COUNT`) | count | 有效未激活→激活边沿 +1；声音案例在 RAW>THRESHOLD 且间隔>0.5 s 时增加 | 合成事件，并非独立观察的物理脉冲；STOP 不清零此计数。 | synthetic_sample |
| 激活状态红灯 (`IND:RED:ACK`) | % | 使能时为 100×状态，否则为 0 | 合成指示灯占空比确认。 | accepted_command |
| 未激活状态绿灯 (`IND:GREEN:ACK`) | % | 使能时为 100×(1-状态)，否则为 0 | 合成指示灯占空比确认。 | accepted_command |
| 采样质量 (`QUALITY`) |  | 正常→GOOD；冻结并超过时限→STALE；畸形→INVALID；断连→DISCONNECTED | 合成新鲜度与故障状态；不能认证硬件。 | synthetic_sample |

### 看不到预期结果时

先检查已连接、数据新鲜。确认 **Load example** 之后又点了 **Apply example**，需要时已使能输出。阅读界面失败信息；请求值与 ACK 是两个概念。STOP 或重启后必须重新明确使能。改变实验前先保存失败证据，不要把其他案例或运行的 PASS 当成本次结果。

以上判据是自主编写的合成模型预期行为。ACK 是模拟驱动确认，不是独立实物测量。本页不提供已核实的实物接线、引脚分配、模块身份或 WAGO 寄存器表；连接真实设备前必须另行核实。

[返回学习路线](<../../site/more-examples_zh.html>) · [早期完整案例参考](<../../site/lesson-8_zh.html>) · [可编辑路线源码](<../../docs/content/MORE_EXAMPLES_ZH.md>)

B2 · GPIO digital input + indicator outputs

### 学习目标

展示原始/激活/消抖状态与计数，区分暂停采集和关闭指示灯。

### 原理与计算示例

振动开关产生间歇触点跳变。必须说明采样与消抖策略后再统计事件。计数不等于校准后的振幅或频谱，轮询可能漏掉短脉冲。

### 前提与器材

模拟只需要本版本和兼容 Python 环境，无需板卡或源笔记本。后续实物器材暂定为已识别的振动开关模块、合适控制器或接口、已核实供电，以及所需驱动或电平转换。准确元件型号与额定值尚未核实。

### 来源与静态阅读

来源引用: `8.振动传感器实验.ipynb`. 原始来源 SHA256:

`dcbd3739b2856ce52dd6b7995d1941bc5070db7f542a228f0da3bd86bd371b2b`

输入 GPIO17，红灯 GPIO18、绿灯 GPIO27；Button 默认上拉需核对依赖及实际模块。

- 源清理未明确关闭输入对象，仅清理指示灯，需修订。

### 连接与资源分配

实物接线草案  准确设备尚未核实. 这些值来自提供的源码，不是批准线表。必须按准确板卡核对 BCM 与物理针脚编号。在分配共享管脚、地址、功率和接口所有权之前，不能同时连接多个课程。

| 接口 | 来源引用 |
| --- | --- |
| 源码中的 BCM GPIO | 17, 18, 27 |
| 源码明确的 I²C 地址 | 未明确记录 |
| 源码中的 ADC 通道 | 未明确记录 |

确认模块电平极性、上下拉、供电及指示灯电阻；独占三个管脚。

### PV 参考 

SIM: `TRAIN:SIM:KIT:8:`  HW: `TRAIN:HW:KIT:8:`

公共设备、输出元数据和模拟控制见手册与 PV 搜索。下表为本案例目录中的通道。硬件命名空间为后续已核实后端预留。

| 后缀 | 类型 | 访问 | 单位 | 含义与限值 |
| --- | --- | --- | --- | --- |
| `VIBRATION:STATE` | enum | ro |  | sample |
| `EVENT:COUNT` | integer | ro | count | sample |
| `DEBOUNCE` | float | rw | s | configured parameter 0 .. 2 |
| `IND:RED:ACK` | float | ro | % | driver ack |
| `IND:GREEN:ACK` | float | ro | % | driver ack |

### 模拟操作

1. 运行 `doctor`，校验 `examples/sim.json`，再执行 `python -m epics_lab run --desktop`。
2. 选择案例 8，确认 SIM 模式、连接、质量及最后有效样本的年龄。
3. 观察基线。输入课程使用合成输入或按键控制；输出课程先明确使能，再修改允许范围内请求并比较确认。类型与限值见表。
4. 按下表练习正常场景。通过 `record` 或桌面操作保存，使用 `report` 重新打开，检查配置、质量、样本与输出位置。
5. 恢复 normal 故障状态，输出课程请求 STOP，停止记录并关闭本实例拥有的模拟器。

### 故障练习与结束清理

使用 `SIM:FAULT` 选择 `freeze`、`disconnect`、`malformed`，之后恢复 `normal`。冻结保留最后成功时间戳，超过配置阈值后陈旧；失联必须显示失联质量。无效值应被拒绝，不能把旧确认当作新接受。`SIM:DELAY` 用于有界延迟。输出在重连后需要明确重新使能。这里的场景是待执行程序，不是已有通过证书。

| 场景 | 步骤 |
| --- | --- |
| normal | 回放短脉冲与持续激活，统计消抖事件并更新指示灯。 |
| invalid | 注入抖动、窄脉冲及无效电平，说明事件与轮询能力边界。 |
| stale | 冻结成功采样；超过配置时限后 QUALITY 为 STALE，时间戳不再推进。 |
| disconnect | 注入适配器失联；标记 DISCONNECTED，不再发布新的有效采样，再验证有限重试及重连。 |
| limits | 按拟定 PV 边界校验输入；启用实物后端前，依据准确模块型号批准电气及工作限值。 |
| stop | STOP 请求本课的非激活状态；模拟验证确认时限，实物阶段观察输出。重连或重启后必须明确重新使能。 |

### 验收记录

分别记录模拟输入、预期值和观察值，IOC 读写监视与时间戳，界面任务、保存和重开，双语内容和每种格式渲染。链接实际验证文件，未执行项目标为未测试。

实物记录仍未完成。填写准确设备和固件、已批准线表、供电、操作者和日期、参考仪器、容差、实测结果与证据路径。多次操作实物输入，记录实际极性、事件计数与指示灯关系。

### 可编辑实物接线记录——草案

下表仅转录源码观察，不能批准任何接线。实物使用前逐项填写目标端子、物理针脚、方向、电压域、供电/地、驱动级、总线所有权、参考图与核实人员。这里不推断电源与接地。

| 源码观察 | 准确目标端子 | 编号体系 | 方向/电平 | 核实证据 |
| --- | --- | --- | --- | --- |
| BCM 17 | 未核实——填写准确设备 | BCM；物理针脚未核实 | 未核实——填写准确设备 | 未核实——填写准确设备 |
| BCM 18 | 未核实——填写准确设备 | BCM；物理针脚未核实 | 未核实——填写准确设备 | 未核实——填写准确设备 |
| BCM 27 | 未核实——填写准确设备 | BCM；物理针脚未核实 | 未核实——填写准确设备 | 未核实——填写准确设备 |

### 来源与更新记录

手册 ID：`kit-8`。来源哈希随本 ID 保存在[目录](<../CATALOGUE.json>)。修改下列已维护来源或代码元数据后重建；不能通过修改生成手册来改变设备行为。

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 16. 套件案例 9-1：有源蜂鸣器 {#manual-kit-9-1}

手册版本 2026-10-25.1。本手册用于模拟学习与参考。实际 IOC/客户端检查、文档页面检查与实物调试各自保留独立证据，请查阅当前交接和验证记录。合成模型观察与 ACK 不是独立实物测量。

观察有时限的有源蜂鸣脉冲

### 做完一个完整实验

1. 在本版本目录打开 **Start_Kit_Examples.command**。在课程选择框选 **案例 9-1**，点击 **Start simulation**，等到 **SIM** 数据已连接且新鲜。
2. 在示例选择框选一个有名称的示例。点击 **Load example**：只填入有名称的控件，不发送设备请求。
3. 如果本页说明示例需要使能输出，点击 **Enable outputs**。载入示例不会自动使能。
4. 点击一次 **Apply example**。程序发送下面列出的有界步骤，等待预期观察，并按模型判据显示 **PASS** 或 **FAIL**。运行时观察数值；界面显示可能四舍五入，自动检查则使用下表的精确容差。如果步骤列出 STOP，程序会在结束前自动发送 STOP。也可改一个有名称的输入框，再点击相邻的 **Apply**，完成你自己的单项实验。
5. 点击 **Save selected lesson**，再点击 **Open saved result**。桌面在 `outputs/example-9-1-YYYYMMDD-HHMMSS-microseconds/` 下显示真实的完整结果目录。在 `report.html` 找到本案例、读回值与质量。卡片显示最后值和 **Recorded range（记录范围）**；步骤以 STOP 结束时，最后的输出 ACK 可能为零。通过 **Scalar CSV** 链接（`scalars.csv`）查找先前各步数值，通过目录中的 `commands.jsonl` 查看请求，并记下完整目录。保存报错不代表已有结果。
6. 点击 **STOP**，有相应状态时等到输出已禁用、停止已确认；再点击 **Stop simulation**。重新打开已保存结果。打开 HTML 报告不会发送设备请求。

网页用于阅读，链接不会启动桌面或发送控制。这里仅使用本机模拟器，无需板卡或接线。

### 精确示例与观察结果

**看清短脉冲。** 一次原生检查因调度延迟未看到一秒的开启状态；失败与后续成功轨迹分别保留。想慢一些做手动练习时，将 `BEEP:DURATION` 设为 **3 s**，点相邻 **Apply**，使能输出，再把 `STATE:SET` 设为 **On** 并点该字段的 **Apply**。观察 ACK 1、自动恢复 ACK 0 与输出禁用，然后保存。本变体不要点 **Apply example**，它会恢复固定的一秒示例。桌面观察不能测量实物脉冲时序。


**输出使能：点击 Apply example 前必须使能。**

#### 观察有时限的有源蜂鸣脉冲

| 步骤 | Apply example 发出的请求 | 预期软件观察 |
| --- | --- | --- |
| 1 | 蜂鸣时长 (`BEEP:DURATION`) → `1`; 输出请求 (`STATE:SET`) → `1` | 约 0.4 s 后：已接受输出状态 (`STATE:ACK`) = `1`. 准备一秒蜂鸣，再明确发送开启。 |
| 2 | 不发送新请求，只观察 | 约 1.5 s 后：已接受输出状态 (`STATE:ACK`) = `0`; 输出许可确认 (`ENABLED`) = `0`. 等到时限，观察自动禁用。 |
| 3 | STOP并禁用输出 (`STOP`) → `1` | 约 0.5 s 后：输出许可确认 (`ENABLED`) = `0`; 停止确认 (`STOP:ACK`) = `1`. 示例发送 STOP；确认输出已禁用，再保存运行。 |


### 下次可自行修改的控件

| 控件 | 允许范围/选项 | 单位 | 含义 |
| --- | --- | --- | --- |
| 未使用的测试量（当前模型） (`SIM:INPUT`) | 0 … 255 | unused | 此案例不使用 SIM:INPUT。请使用下方命名命令或随时间变化的通道；修改此数值不产生案例特有效果。 |
| 输出请求 (`STATE:SET`) | 关闭／未激活 (`0`); 开启／激活 (`1`) |  |  |
| 蜂鸣时长 (`BEEP:DURATION`) | 0.05 … 10 | s |  |
| 采样间隔 (`SAMPLE:PERIOD`) | 0.05 … 10 | s | 示例假定0.2秒采样；有效采样不快于此间隔。 |
| 采集请求 (`ACQ:ENABLE`) | 暂停 (`0`); 采集 (`1`) |  |  |
| 合成样本故障 (`SIM:FAULT`) | 正常 (`normal`); 冻结 (`freeze`); 畸形 (`malformed`); 断连 (`disconnect`) |  | 冻结保持样本并最终老化为STALE；畸形使无效；断连还停止输出。恢复正常不会重新使能输出。 |
| 明确使能输出 (`ENABLE`) | 0 … 1 |  |  |
| STOP并禁用输出 (`STOP`) | 0 … 1 |  |  |

### 这些数值表示什么

| 读回值 | 单位 | 模型/公式 | 解释 | 证据类别 |
| --- | --- | --- | --- | --- |
| 已接受输出状态 (`STATE:ACK`) |  | 已接受 STATE:SET→STATE:ACK | 仅驱动确认；没有继电器触点、光束或声音测量。 | accepted_command |
| 输出许可确认 (`ENABLED`) |  | 明确 ENABLE→1；STOP→0 | 模拟器接受的许可，并非电气通电观察。 | accepted_command |
| 停止确认 (`STOP:ACK`) |  | STOP→1 | 合成驱动停止确认。 | accepted_command |
| 采样质量 (`QUALITY`) |  | 正常→GOOD；冻结并超过时限→STALE；畸形→INVALID；断连→DISCONNECTED | 合成新鲜度与故障状态；不能认证硬件。 | synthetic_sample |

### 看不到预期结果时

先检查已连接、数据新鲜。确认 **Load example** 之后又点了 **Apply example**，需要时已使能输出。阅读界面失败信息；请求值与 ACK 是两个概念。STOP 或重启后必须重新明确使能。改变实验前先保存失败证据，不要把其他案例或运行的 PASS 当成本次结果。

以上判据是自主编写的合成模型预期行为。ACK 是模拟驱动确认，不是独立实物测量。本页不提供已核实的实物接线、引脚分配、模块身份或 WAGO 寄存器表；连接真实设备前必须另行核实。

[返回学习路线](<../../site/more-examples_zh.html>) · [早期完整案例参考](<../../site/lesson-9-1_zh.html>) · [可编辑路线源码](<../../docs/content/MORE_EXAMPLES_ZH.md>)

B7 · GPIO digital output

### 学习目标

说明低电平逻辑、演示最大时长及停止行为。

### 原理与计算示例

有源蜂鸣器内置振荡器，由开关信号控制。定时发声应可结束且不阻塞界面。驱动确认不能测量声压，也不能证明蜂鸣器实际发声。

### 前提与器材

模拟只需要本版本和兼容 Python 环境，无需板卡或源笔记本。后续实物器材暂定为已识别的有源蜂鸣器模块、合适控制器或接口、已核实供电，以及所需驱动或电平转换。准确元件型号与额定值尚未核实。

### 来源与静态阅读

来源引用: `9-1.有源蜂鸣器实验.ipynb`. 原始来源 SHA256:

`d4d1c08bbc01b7aab55574eb2448407293a6022bce8fc211ccd191b903d15f05`

GPIO17，Buzzer 设置 active_high=False，0.5 s 开关。

- destroy() 引用未定义 p_G，未关闭 bz。

### 连接与资源分配

实物接线草案  准确设备尚未核实. 这些值来自提供的源码，不是批准线表。必须按准确板卡核对 BCM 与物理针脚编号。在分配共享管脚、地址、功率和接口所有权之前，不能同时连接多个课程。

| 接口 | 来源引用 |
| --- | --- |
| 源码中的 BCM GPIO | 17 |
| 源码明确的 I²C 地址 | 未明确记录 |
| 源码中的 ADC 通道 | 未明确记录 |

确认有源蜂鸣器、低电平触发及驱动电流，区分无源蜂鸣器。

### PV 参考 

SIM: `TRAIN:SIM:KIT:9-1:`  HW: `TRAIN:HW:KIT:9-1:`

公共设备、输出元数据和模拟控制见手册与 PV 搜索。下表为本案例目录中的通道。硬件命名空间为后续已核实后端预留。

| 后缀 | 类型 | 访问 | 单位 | 含义与限值 |
| --- | --- | --- | --- | --- |
| `STATE:SET` | enum | wo |  | command 0 .. 1 |
| `STATE:ACK` | enum | ro |  | driver ack |
| `BEEP:DURATION` | float | rw | s | configured parameter 0.05 .. 10 |

### 模拟操作

1. 运行 `doctor`，校验 `examples/sim.json`，再执行 `python -m epics_lab run --desktop`。
2. 选择案例 9-1，确认 SIM 模式、连接、质量及最后有效样本的年龄。
3. 观察基线。输入课程使用合成输入或按键控制；输出课程先明确使能，再修改允许范围内请求并比较确认。类型与限值见表。
4. 按下表练习正常场景。通过 `record` 或桌面操作保存，使用 `report` 重新打开，检查配置、质量、样本与输出位置。
5. 恢复 normal 故障状态，输出课程请求 STOP，停止记录并关闭本实例拥有的模拟器。

### 故障练习与结束清理

使用 `SIM:FAULT` 选择 `freeze`、`disconnect`、`malformed`，之后恢复 `normal`。冻结保留最后成功时间戳，超过配置阈值后陈旧；失联必须显示失联质量。无效值应被拒绝，不能把旧确认当作新接受。`SIM:DELAY` 用于有界延迟。输出在重连后需要明确重新使能。这里的场景是待执行程序，不是已有通过证书。

| 场景 | 步骤 |
| --- | --- |
| normal | 单次受限鸣叫及带停顿序列。 |
| invalid | 拒绝负时长；STOP 中断序列，无需等待全部结束。 |
| stale | 冻结成功采样；超过配置时限后 QUALITY 为 STALE，时间戳不再推进。 |
| disconnect | 注入适配器失联；标记 DISCONNECTED，不再发布新的有效采样，再验证有限重试及重连。 |
| limits | 按拟定 PV 边界校验输入；启用实物后端前，依据准确模块型号批准电气及工作限值。 |
| stop | STOP 请求本课的非激活状态；模拟验证确认时限，实物阶段观察输出。重连或重启后必须明确重新使能。 |

### 验收记录

分别记录模拟输入、预期值和观察值，IOC 读写监视与时间戳，界面任务、保存和重开，双语内容和每种格式渲染。链接实际验证文件，未执行项目标为未测试。

实物记录仍未完成。填写准确设备和固件、已批准线表、供电、操作者和日期、参考仪器、容差、实测结果与证据路径。观察激活/非激活极性，以及停止、进程退出、重连后的静音。

### 可编辑实物接线记录——草案

下表仅转录源码观察，不能批准任何接线。实物使用前逐项填写目标端子、物理针脚、方向、电压域、供电/地、驱动级、总线所有权、参考图与核实人员。这里不推断电源与接地。

| 源码观察 | 准确目标端子 | 编号体系 | 方向/电平 | 核实证据 |
| --- | --- | --- | --- | --- |
| BCM 17 | 未核实——填写准确设备 | BCM；物理针脚未核实 | 未核实——填写准确设备 | 未核实——填写准确设备 |

### 来源与更新记录

手册 ID：`kit-9-1`。来源哈希随本 ID 保存在[目录](<../CATALOGUE.json>)。修改下列已维护来源或代码元数据后重建；不能通过修改生成手册来改变设备行为。

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 17. 套件案例 9-2：无源音调蜂鸣器 {#manual-kit-9-2}

手册版本 2026-10-25.1。本手册用于模拟学习与参考。实际 IOC/客户端检查、文档页面检查与实物调试各自保留独立证据，请查阅当前交接和验证记录。合成模型观察与 ACK 不是独立实物测量。

准备并播放一次模拟A4音调

### 做完一个完整实验

1. 在本版本目录打开 **Start_Kit_Examples.command**。在课程选择框选 **案例 9-2**，点击 **Start simulation**，等到 **SIM** 数据已连接且新鲜。
2. 在示例选择框选一个有名称的示例。点击 **Load example**：只填入有名称的控件，不发送设备请求。
3. 如果本页说明示例需要使能输出，点击 **Enable outputs**。载入示例不会自动使能。
4. 点击一次 **Apply example**。程序发送下面列出的有界步骤，等待预期观察，并按模型判据显示 **PASS** 或 **FAIL**。运行时观察数值；界面显示可能四舍五入，自动检查则使用下表的精确容差。如果步骤列出 STOP，程序会在结束前自动发送 STOP。也可改一个有名称的输入框，再点击相邻的 **Apply**，完成你自己的单项实验。
5. 点击 **Save selected lesson**，再点击 **Open saved result**。桌面在 `outputs/example-9-2-YYYYMMDD-HHMMSS-microseconds/` 下显示真实的完整结果目录。在 `report.html` 找到本案例、读回值与质量。卡片显示最后值和 **Recorded range（记录范围）**；步骤以 STOP 结束时，最后的输出 ACK 可能为零。通过 **Scalar CSV** 链接（`scalars.csv`）查找先前各步数值，通过目录中的 `commands.jsonl` 查看请求，并记下完整目录。保存报错不代表已有结果。
6. 点击 **STOP**，有相应状态时等到输出已禁用、停止已确认；再点击 **Stop simulation**。重新打开已保存结果。打开 HTML 报告不会发送设备请求。

网页用于阅读，链接不会启动桌面或发送控制。这里仅使用本机模拟器，无需板卡或接线。

### 精确示例与观察结果


**输出使能：点击 Apply example 前必须使能。**

#### 准备并播放一次模拟A4音调

| 步骤 | Apply example 发出的请求 | 预期软件观察 |
| --- | --- | --- |
| 1 | 音调频率设置 (`TONE:FREQUENCY`) → `440`; 音调时长 (`TONE:DURATION`) → `1`; 播放一次模拟音调 (`PLAY`) → `1` | 约 0.4 s 后：模拟音调活动状态 (`PLAYING`) = `1`. 设440 Hz和一秒，再明确点击PLAY。 |
| 2 | 不发送新请求，只观察 | 约 1.5 s 后：模拟音调活动状态 (`PLAYING`) = `0`; 输出许可确认 (`ENABLED`) = `0`. 等待音调计时结束；PLAYING恢复0，输出禁用。 |
| 3 | STOP并禁用输出 (`STOP`) → `1` | 约 0.5 s 后：输出许可确认 (`ENABLED`) = `0`; 停止确认 (`STOP:ACK`) = `1`. 示例发送 STOP；确认输出已禁用，再保存运行。 |


### 下次可自行修改的控件

| 控件 | 允许范围/选项 | 单位 | 含义 |
| --- | --- | --- | --- |
| 未使用的测试量（当前模型） (`SIM:INPUT`) | 0 … 255 | unused | 此案例不使用 SIM:INPUT。请使用下方命名命令或随时间变化的通道；修改此数值不产生案例特有效果。 |
| 音调频率设置 (`TONE:FREQUENCY`) | 20 … 10000 | Hz | 保存设置；模拟器不发出声音。 |
| 音调时长 (`TONE:DURATION`) | 0.05 … 10 | s |  |
| 播放一次模拟音调 (`PLAY`) | 0 … 1 |  |  |
| 采样间隔 (`SAMPLE:PERIOD`) | 0.05 … 10 | s | 示例假定0.2秒采样；有效采样不快于此间隔。 |
| 采集请求 (`ACQ:ENABLE`) | 暂停 (`0`); 采集 (`1`) |  |  |
| 合成样本故障 (`SIM:FAULT`) | 正常 (`normal`); 冻结 (`freeze`); 畸形 (`malformed`); 断连 (`disconnect`) |  | 冻结保持样本并最终老化为STALE；畸形使无效；断连还停止输出。恢复正常不会重新使能输出。 |
| 明确使能输出 (`ENABLE`) | 0 … 1 |  |  |
| STOP并禁用输出 (`STOP`) | 0 … 1 |  |  |

### 这些数值表示什么

| 读回值 | 单位 | 模型/公式 | 解释 | 证据类别 |
| --- | --- | --- | --- | --- |
| 模拟音调活动状态 (`PLAYING`) |  | PLAY 后保持 1 达 TONE:DURATION，随后 STOP | 仅限时状态；无音频波形。 | accepted_command |
| 输出许可确认 (`ENABLED`) |  | 明确 ENABLE→1；STOP→0 | 模拟器接受的许可，并非电气通电观察。 | accepted_command |
| 停止确认 (`STOP:ACK`) |  | STOP→1 | 合成驱动停止确认。 | accepted_command |
| 采样质量 (`QUALITY`) |  | 正常→GOOD；冻结并超过时限→STALE；畸形→INVALID；断连→DISCONNECTED | 合成新鲜度与故障状态；不能认证硬件。 | synthetic_sample |

### 看不到预期结果时

先检查已连接、数据新鲜。确认 **Load example** 之后又点了 **Apply example**，需要时已使能输出。阅读界面失败信息；请求值与 ACK 是两个概念。STOP 或重启后必须重新明确使能。改变实验前先保存失败证据，不要把其他案例或运行的 PASS 当成本次结果。

以上判据是自主编写的合成模型预期行为。ACK 是模拟驱动确认，不是独立实物测量。本页不提供已核实的实物接线、引脚分配、模块身份或 WAGO 寄存器表；连接真实设备前必须另行核实。

[返回学习路线](<../../site/more-examples_zh.html>) · [早期完整案例参考](<../../site/lesson-9-2_zh.html>) · [可编辑路线源码](<../../docs/content/MORE_EXAMPLES_ZH.md>)

B7 · GPIO tone/PWM

### 学习目标

说明频率、周期和时长，单独记录乐谱数据来源及许可。

### 原理与计算示例

无源蜂鸣器需要交变波形。周期 T = 1 / 频率，1000 Hz 对应 1 ms。音调命令应有明确时长并支持取消。模拟频率是命令值，不是声学测量值。

### 前提与器材

模拟只需要本版本和兼容 Python 环境，无需板卡或源笔记本。后续实物器材暂定为已识别的无源音调蜂鸣器模块、合适控制器或接口、已核实供电，以及所需驱动或电平转换。准确元件型号与额定值尚未核实。

### 来源与静态阅读

来源引用: `9-2.无源蜂鸣器实验.ipynb`. 原始来源 SHA256:

`cbff434240a59e60ed0c6fc23c40d56702f11ca6f5d0678ffaf8f2d93fec85cd`

GPIO17 TonalBuzzer；源音表为 220..880 Hz，节拍以 0.5 s 为倍数，循环从索引 1 开始。

- 源歌曲从索引 1 开始，跳过首音；资源关闭及音符/节拍长度待复核。

### 连接与资源分配

实物接线草案  准确设备尚未核实. 这些值来自提供的源码，不是批准线表。必须按准确板卡核对 BCM 与物理针脚编号。在分配共享管脚、地址、功率和接口所有权之前，不能同时连接多个课程。

| 接口 | 来源引用 |
| --- | --- |
| 源码中的 BCM GPIO | 17 |
| 源码明确的 I²C 地址 | 未明确记录 |
| 源码中的 ADC 通道 | 未明确记录 |

核实无源器件、驱动与支持频率；源频率仅为示例，不是器件限值。

### PV 参考 

SIM: `TRAIN:SIM:KIT:9-2:`  HW: `TRAIN:HW:KIT:9-2:`

公共设备、输出元数据和模拟控制见手册与 PV 搜索。下表为本案例目录中的通道。硬件命名空间为后续已核实后端预留。

| 后缀 | 类型 | 访问 | 单位 | 含义与限值 |
| --- | --- | --- | --- | --- |
| `TONE:FREQUENCY` | float | rw | Hz | configured parameter 20 .. 10000 |
| `TONE:DURATION` | float | rw | s | configured parameter 0.05 .. 10 |
| `PLAY` | enum | wo |  | command 0 .. 1 |
| `PLAYING` | enum | ro |  | driver ack |

### 模拟操作

1. 运行 `doctor`，校验 `examples/sim.json`，再执行 `python -m epics_lab run --desktop`。
2. 选择案例 9-2，确认 SIM 模式、连接、质量及最后有效样本的年龄。
3. 观察基线。输入课程使用合成输入或按键控制；输出课程先明确使能，再修改允许范围内请求并比较确认。类型与限值见表。
4. 按下表练习正常场景。通过 `record` 或桌面操作保存，使用 `report` 重新打开，检查配置、质量、样本与输出位置。
5. 恢复 normal 故障状态，输出课程请求 STOP，停止记录并关闭本实例拥有的模拟器。

### 故障练习与结束清理

使用 `SIM:FAULT` 选择 `freeze`、`disconnect`、`malformed`，之后恢复 `normal`。冻结保留最后成功时间戳，超过配置阈值后陈旧；失联必须显示失联质量。无效值应被拒绝，不能把旧确认当作新接受。`SIM:DELAY` 用于有界延迟。输出在重连后需要明确重新使能。这里的场景是待执行程序，不是已有通过证书。

| 场景 | 步骤 |
| --- | --- |
| normal | 播放新生成短音序及间隔，保持停止可响应。 |
| invalid | 拒绝不支持频率/时长及错误音序，校验音符与节拍长度。 |
| stale | 冻结成功采样；超过配置时限后 QUALITY 为 STALE，时间戳不再推进。 |
| disconnect | 注入适配器失联；标记 DISCONNECTED，不再发布新的有效采样，再验证有限重试及重连。 |
| limits | 按拟定 PV 边界校验输入；启用实物后端前，依据准确模块型号批准电气及工作限值。 |
| stop | STOP 请求本课的非激活状态；模拟验证确认时限，实物阶段观察输出。重连或重启后必须明确重新使能。 |

### 验收记录

分别记录模拟输入、预期值和观察值，IOC 读写监视与时间戳，界面任务、保存和重开，双语内容和每种格式渲染。链接实际验证文件，未执行项目标为未测试。

实物记录仍未完成。填写准确设备和固件、已批准线表、供电、操作者和日期、参考仪器、容差、实测结果与证据路径。验证少量受限音调与停止后静音，有设备时测量频率。

### 可编辑实物接线记录——草案

下表仅转录源码观察，不能批准任何接线。实物使用前逐项填写目标端子、物理针脚、方向、电压域、供电/地、驱动级、总线所有权、参考图与核实人员。这里不推断电源与接地。

| 源码观察 | 准确目标端子 | 编号体系 | 方向/电平 | 核实证据 |
| --- | --- | --- | --- | --- |
| BCM 17 | 未核实——填写准确设备 | BCM；物理针脚未核实 | 未核实——填写准确设备 | 未核实——填写准确设备 |

### 来源与更新记录

手册 ID：`kit-9-2`。来源哈希随本 ID 保存在[目录](<../CATALOGUE.json>)。修改下列已维护来源或代码元数据后重建；不能通过修改生成手册来改变设备行为。

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 18. 套件案例 10：干簧管开关 {#manual-kit-10}

手册版本 2026-10-25.1。本手册用于模拟学习与参考。实际 IOC/客户端检查、文档页面检查与实物调试各自保留独立证据，请查阅当前交接和验证记录。合成模型观察与 ACK 不是独立实物测量。

激活再释放虚拟干簧管

### 做完一个完整实验

1. 在本版本目录打开 **Start_Kit_Examples.command**。在课程选择框选 **案例 10**，点击 **Start simulation**，等到 **SIM** 数据已连接且新鲜。
2. 在示例选择框选一个有名称的示例。点击 **Load example**：只填入有名称的控件，不发送设备请求。
3. 如果本页说明示例需要使能输出，点击 **Enable outputs**。载入示例不会自动使能。
4. 点击一次 **Apply example**。程序发送下面列出的有界步骤，等待预期观察，并按模型判据显示 **PASS** 或 **FAIL**。运行时观察数值；界面显示可能四舍五入，自动检查则使用下表的精确容差。如果步骤列出 STOP，程序会在结束前自动发送 STOP。也可改一个有名称的输入框，再点击相邻的 **Apply**，完成你自己的单项实验。
5. 点击 **Save selected lesson**，再点击 **Open saved result**。桌面在 `outputs/example-10-YYYYMMDD-HHMMSS-microseconds/` 下显示真实的完整结果目录。在 `report.html` 找到本案例、读回值与质量。卡片显示最后值和 **Recorded range（记录范围）**；步骤以 STOP 结束时，最后的输出 ACK 可能为零。通过 **Scalar CSV** 链接（`scalars.csv`）查找先前各步数值，通过目录中的 `commands.jsonl` 查看请求，并记下完整目录。保存报错不代表已有结果。
6. 点击 **STOP**，有相应状态时等到输出已禁用、停止已确认；再点击 **Stop simulation**。重新打开已保存结果。打开 HTML 报告不会发送设备请求。

网页用于阅读，链接不会启动桌面或发送控制。这里仅使用本机模拟器，无需板卡或接线。

### 精确示例与观察结果


**输出使能：点击 Apply example 前必须使能。**

#### 激活再释放虚拟干簧管

| 步骤 | Apply example 发出的请求 | 预期软件观察 |
| --- | --- | --- |
| 1 | 干簧管电平 (`SIM:INPUT`) → `0` | 约 0.5 s 后：干簧管激活 (`REED:STATE`) = `0`. 输入未激活0，等待采到释放。 |
| 2 | 干簧管电平 (`SIM:INPUT`) → `1` | 约 0.5 s 后：干簧管激活 (`REED:STATE`) = `1`. 输入激活1，保持到可见已采样激活状态。 |
| 3 | 干簧管电平 (`SIM:INPUT`) → `0` | 约 0.5 s 后：干簧管激活 (`REED:STATE`) = `0`. 释放为0；保存完整的未激活→激活→未激活轨迹。 |
| 4 | STOP并禁用输出 (`STOP`) → `1` | 约 0.5 s 后：ENABLED (`ENABLED`) = `0`; STOP:ACK (`STOP:ACK`) = `1`. 示例发送 STOP；确认输出已禁用，再保存运行。 |


### 下次可自行修改的控件

| 控件 | 允许范围/选项 | 单位 | 含义 |
| --- | --- | --- | --- |
| 干簧管电平 (`SIM:INPUT`) | 关闭／未激活 (`0`); 开启／激活 (`1`) |  | 强制合成电平：0 未激活、1 激活。极性是教学约定，并非已核实接线。 |
| 最短有效边沿间隔 (`DEBOUNCE`) | 0 … 2 | s | 模型忽略间隔更短的状态变化；不合成触点波形。 |
| 采样间隔 (`SAMPLE:PERIOD`) | 0.05 … 10 | s | 示例假定0.2秒采样；有效采样不快于此间隔。 |
| 采集请求 (`ACQ:ENABLE`) | 暂停 (`0`); 采集 (`1`) |  |  |
| 合成样本故障 (`SIM:FAULT`) | 正常 (`normal`); 冻结 (`freeze`); 畸形 (`malformed`); 断连 (`disconnect`) |  | 冻结保持样本并最终老化为STALE；畸形使无效；断连还停止输出。恢复正常不会重新使能输出。 |
| 明确使能输出 (`ENABLE`) | 0 … 1 |  |  |
| STOP并禁用输出 (`STOP`) | 0 … 1 |  |  |

### 这些数值表示什么

| 读回值 | 单位 | 模型/公式 | 解释 | 证据类别 |
| --- | --- | --- | --- | --- |
| 干簧管激活 (`REED:STATE`) |  | 强制输入>0→1；输入=0→0；可用时应用边沿间隔；PIR预热期间抑制 | 具有教学极性约定的合成电平，并非独立观察的传感器反馈。 | synthetic_sample |
| 已接受事件计数 (`EVENT:COUNT`) | count | 有效未激活→激活边沿 +1；声音案例在 RAW>THRESHOLD 且间隔>0.5 s 时增加 | 合成事件，并非独立观察的物理脉冲；STOP 不清零此计数。 | synthetic_sample |
| 激活状态红灯 (`IND:RED:ACK`) | % | 使能时为 100×状态，否则为 0 | 合成指示灯占空比确认。 | accepted_command |
| 未激活状态绿灯 (`IND:GREEN:ACK`) | % | 使能时为 100×(1-状态)，否则为 0 | 合成指示灯占空比确认。 | accepted_command |
| 采样质量 (`QUALITY`) |  | 正常→GOOD；冻结并超过时限→STALE；畸形→INVALID；断连→DISCONNECTED | 合成新鲜度与故障状态；不能认证硬件。 | synthetic_sample |

### 看不到预期结果时

先检查已连接、数据新鲜。确认 **Load example** 之后又点了 **Apply example**，需要时已使能输出。阅读界面失败信息；请求值与 ACK 是两个概念。STOP 或重启后必须重新明确使能。改变实验前先保存失败证据，不要把其他案例或运行的 PASS 当成本次结果。

以上判据是自主编写的合成模型预期行为。ACK 是模拟驱动确认，不是独立实物测量。本页不提供已核实的实物接线、引脚分配、模块身份或 WAGO 寄存器表；连接真实设备前必须另行核实。

[返回学习路线](<../../site/more-examples_zh.html>) · [早期完整案例参考](<../../site/lesson-10_zh.html>) · [可编辑路线源码](<../../docs/content/MORE_EXAMPLES_ZH.md>)

B2 · GPIO digital input + indicator outputs

### 学习目标

展示原始/激活/消抖状态与计数，区分暂停采集和关闭指示灯。

### 原理与计算示例

干簧管在磁场作用下改变触点状态。它提供带机械滞后的阈值信息，不能测量磁场大小。后续实物配置需核实磁体位置、触点额定值、有效极性与消抖表现。

### 前提与器材

模拟只需要本版本和兼容 Python 环境，无需板卡或源笔记本。后续实物器材暂定为已识别的干簧管开关模块、合适控制器或接口、已核实供电，以及所需驱动或电平转换。准确元件型号与额定值尚未核实。

### 来源与静态阅读

来源引用: `10.干簧管传感器实验.ipynb`. 原始来源 SHA256:

`9945f7e05b834efd92a983746e534894277865e64e254a10d6de2e9d0421d7fc`

输入 GPIO17，红灯 GPIO18、绿灯 GPIO27；Button 默认上拉需核对依赖及实际模块。

- 源清理未明确关闭输入对象，仅清理指示灯，需修订。

### 连接与资源分配

实物接线草案  准确设备尚未核实. 这些值来自提供的源码，不是批准线表。必须按准确板卡核对 BCM 与物理针脚编号。在分配共享管脚、地址、功率和接口所有权之前，不能同时连接多个课程。

| 接口 | 来源引用 |
| --- | --- |
| 源码中的 BCM GPIO | 17, 18, 27 |
| 源码明确的 I²C 地址 | 未明确记录 |
| 源码中的 ADC 通道 | 未明确记录 |

确认模块电平极性、上下拉、供电及指示灯电阻；独占三个管脚。

### PV 参考 

SIM: `TRAIN:SIM:KIT:10:`  HW: `TRAIN:HW:KIT:10:`

公共设备、输出元数据和模拟控制见手册与 PV 搜索。下表为本案例目录中的通道。硬件命名空间为后续已核实后端预留。

| 后缀 | 类型 | 访问 | 单位 | 含义与限值 |
| --- | --- | --- | --- | --- |
| `REED:STATE` | enum | ro |  | sample |
| `EVENT:COUNT` | integer | ro | count | sample |
| `DEBOUNCE` | float | rw | s | configured parameter 0 .. 2 |
| `IND:RED:ACK` | float | ro | % | driver ack |
| `IND:GREEN:ACK` | float | ro | % | driver ack |

### 模拟操作

1. 运行 `doctor`，校验 `examples/sim.json`，再执行 `python -m epics_lab run --desktop`。
2. 选择案例 10，确认 SIM 模式、连接、质量及最后有效样本的年龄。
3. 观察基线。输入课程使用合成输入或按键控制；输出课程先明确使能，再修改允许范围内请求并比较确认。类型与限值见表。
4. 按下表练习正常场景。通过 `record` 或桌面操作保存，使用 `report` 重新打开，检查配置、质量、样本与输出位置。
5. 恢复 normal 故障状态，输出课程请求 STOP，停止记录并关闭本实例拥有的模拟器。

### 故障练习与结束清理

使用 `SIM:FAULT` 选择 `freeze`、`disconnect`、`malformed`，之后恢复 `normal`。冻结保留最后成功时间戳，超过配置阈值后陈旧；失联必须显示失联质量。无效值应被拒绝，不能把旧确认当作新接受。`SIM:DELAY` 用于有界延迟。输出在重连后需要明确重新使能。这里的场景是待执行程序，不是已有通过证书。

| 场景 | 步骤 |
| --- | --- |
| normal | 回放磁体靠近/移开及抖动，统计消抖事件并更新指示灯。 |
| invalid | 注入抖动、窄脉冲及无效电平，说明事件与轮询能力边界。 |
| stale | 冻结成功采样；超过配置时限后 QUALITY 为 STALE，时间戳不再推进。 |
| disconnect | 注入适配器失联；标记 DISCONNECTED，不再发布新的有效采样，再验证有限重试及重连。 |
| limits | 按拟定 PV 边界校验输入；启用实物后端前，依据准确模块型号批准电气及工作限值。 |
| stop | STOP 请求本课的非激活状态；模拟验证确认时限，实物阶段观察输出。重连或重启后必须明确重新使能。 |

### 验收记录

分别记录模拟输入、预期值和观察值，IOC 读写监视与时间戳，界面任务、保存和重开，双语内容和每种格式渲染。链接实际验证文件，未执行项目标为未测试。

实物记录仍未完成。填写准确设备和固件、已批准线表、供电、操作者和日期、参考仪器、容差、实测结果与证据路径。多次操作实物输入，记录实际极性、事件计数与指示灯关系。

### 可编辑实物接线记录——草案

下表仅转录源码观察，不能批准任何接线。实物使用前逐项填写目标端子、物理针脚、方向、电压域、供电/地、驱动级、总线所有权、参考图与核实人员。这里不推断电源与接地。

| 源码观察 | 准确目标端子 | 编号体系 | 方向/电平 | 核实证据 |
| --- | --- | --- | --- | --- |
| BCM 17 | 未核实——填写准确设备 | BCM；物理针脚未核实 | 未核实——填写准确设备 | 未核实——填写准确设备 |
| BCM 18 | 未核实——填写准确设备 | BCM；物理针脚未核实 | 未核实——填写准确设备 | 未核实——填写准确设备 |
| BCM 27 | 未核实——填写准确设备 | BCM；物理针脚未核实 | 未核实——填写准确设备 | 未核实——填写准确设备 |

### 来源与更新记录

手册 ID：`kit-10`。来源哈希随本 ID 保存在[目录](<../CATALOGUE.json>)。修改下列已维护来源或代码元数据后重建；不能通过修改生成手册来改变设备行为。

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 19. 套件案例 11：U 型光电开关 {#manual-kit-11}

手册版本 2026-10-25.1。本手册用于模拟学习与参考。实际 IOC/客户端检查、文档页面检查与实物调试各自保留独立证据，请查阅当前交接和验证记录。合成模型观察与 ACK 不是独立实物测量。

遮挡并清除虚拟槽

### 做完一个完整实验

1. 在本版本目录打开 **Start_Kit_Examples.command**。在课程选择框选 **案例 11**，点击 **Start simulation**，等到 **SIM** 数据已连接且新鲜。
2. 在示例选择框选一个有名称的示例。点击 **Load example**：只填入有名称的控件，不发送设备请求。
3. 如果本页说明示例需要使能输出，点击 **Enable outputs**。载入示例不会自动使能。
4. 点击一次 **Apply example**。程序发送下面列出的有界步骤，等待预期观察，并按模型判据显示 **PASS** 或 **FAIL**。运行时观察数值；界面显示可能四舍五入，自动检查则使用下表的精确容差。如果步骤列出 STOP，程序会在结束前自动发送 STOP。也可改一个有名称的输入框，再点击相邻的 **Apply**，完成你自己的单项实验。
5. 点击 **Save selected lesson**，再点击 **Open saved result**。桌面在 `outputs/example-11-YYYYMMDD-HHMMSS-microseconds/` 下显示真实的完整结果目录。在 `report.html` 找到本案例、读回值与质量。卡片显示最后值和 **Recorded range（记录范围）**；步骤以 STOP 结束时，最后的输出 ACK 可能为零。通过 **Scalar CSV** 链接（`scalars.csv`）查找先前各步数值，通过目录中的 `commands.jsonl` 查看请求，并记下完整目录。保存报错不代表已有结果。
6. 点击 **STOP**，有相应状态时等到输出已禁用、停止已确认；再点击 **Stop simulation**。重新打开已保存结果。打开 HTML 报告不会发送设备请求。

网页用于阅读，链接不会启动桌面或发送控制。这里仅使用本机模拟器，无需板卡或接线。

### 精确示例与观察结果


**输出使能：点击 Apply example 前必须使能。**

#### 遮挡并清除虚拟槽

| 步骤 | Apply example 发出的请求 | 预期软件观察 |
| --- | --- | --- |
| 1 | 槽被遮挡电平 (`SIM:INPUT`) → `0` | 约 0.5 s 后：槽被遮挡 (`BLOCKED:STATE`) = `0`. 输入未激活0，等待采到释放。 |
| 2 | 槽被遮挡电平 (`SIM:INPUT`) → `1` | 约 0.5 s 后：槽被遮挡 (`BLOCKED:STATE`) = `1`. 输入激活1，保持到可见已采样激活状态。 |
| 3 | 槽被遮挡电平 (`SIM:INPUT`) → `0` | 约 0.5 s 后：槽被遮挡 (`BLOCKED:STATE`) = `0`. 释放为0；保存完整的未激活→激活→未激活轨迹。 |
| 4 | STOP并禁用输出 (`STOP`) → `1` | 约 0.5 s 后：ENABLED (`ENABLED`) = `0`; STOP:ACK (`STOP:ACK`) = `1`. 示例发送 STOP；确认输出已禁用，再保存运行。 |


### 下次可自行修改的控件

| 控件 | 允许范围/选项 | 单位 | 含义 |
| --- | --- | --- | --- |
| 槽被遮挡电平 (`SIM:INPUT`) | 关闭／未激活 (`0`); 开启／激活 (`1`) |  | 强制合成电平：0 未激活、1 激活。极性是教学约定，并非已核实接线。 |
| 最短有效边沿间隔 (`DEBOUNCE`) | 0 … 2 | s | 模型忽略间隔更短的状态变化；不合成触点波形。 |
| 采样间隔 (`SAMPLE:PERIOD`) | 0.05 … 10 | s | 示例假定0.2秒采样；有效采样不快于此间隔。 |
| 采集请求 (`ACQ:ENABLE`) | 暂停 (`0`); 采集 (`1`) |  |  |
| 合成样本故障 (`SIM:FAULT`) | 正常 (`normal`); 冻结 (`freeze`); 畸形 (`malformed`); 断连 (`disconnect`) |  | 冻结保持样本并最终老化为STALE；畸形使无效；断连还停止输出。恢复正常不会重新使能输出。 |
| 明确使能输出 (`ENABLE`) | 0 … 1 |  |  |
| STOP并禁用输出 (`STOP`) | 0 … 1 |  |  |

### 这些数值表示什么

| 读回值 | 单位 | 模型/公式 | 解释 | 证据类别 |
| --- | --- | --- | --- | --- |
| 槽被遮挡 (`BLOCKED:STATE`) |  | 强制输入>0→1；输入=0→0；可用时应用边沿间隔；PIR预热期间抑制 | 具有教学极性约定的合成电平，并非独立观察的传感器反馈。 | synthetic_sample |
| 已接受事件计数 (`EVENT:COUNT`) | count | 有效未激活→激活边沿 +1；声音案例在 RAW>THRESHOLD 且间隔>0.5 s 时增加 | 合成事件，并非独立观察的物理脉冲；STOP 不清零此计数。 | synthetic_sample |
| 激活状态红灯 (`IND:RED:ACK`) | % | 使能时为 100×状态，否则为 0 | 合成指示灯占空比确认。 | accepted_command |
| 未激活状态绿灯 (`IND:GREEN:ACK`) | % | 使能时为 100×(1-状态)，否则为 0 | 合成指示灯占空比确认。 | accepted_command |
| 采样质量 (`QUALITY`) |  | 正常→GOOD；冻结并超过时限→STALE；畸形→INVALID；断连→DISCONNECTED | 合成新鲜度与故障状态；不能认证硬件。 | synthetic_sample |

### 看不到预期结果时

先检查已连接、数据新鲜。确认 **Load example** 之后又点了 **Apply example**，需要时已使能输出。阅读界面失败信息；请求值与 ACK 是两个概念。STOP 或重启后必须重新明确使能。改变实验前先保存失败证据，不要把其他案例或运行的 PASS 当成本次结果。

以上判据是自主编写的合成模型预期行为。ACK 是模拟驱动确认，不是独立实物测量。本页不提供已核实的实物接线、引脚分配、模块身份或 WAGO 寄存器表；连接真实设备前必须另行核实。

[返回学习路线](<../../site/more-examples_zh.html>) · [早期完整案例参考](<../../site/lesson-11_zh.html>) · [可编辑路线源码](<../../docs/content/MORE_EXAMPLES_ZH.md>)

B2 · GPIO digital input + indicator outputs

### 学习目标

展示原始/激活/消抖状态与计数，区分暂停采集和关闭指示灯。

### 原理与计算示例

U 型光电开关通过发光端与接收阈值判断遮挡。遮挡光路会改变数字状态。脉冲计数必须说明最小脉宽与事件速率限制，模块本身不能直接确定物体速度或位置。

### 前提与器材

模拟只需要本版本和兼容 Python 环境，无需板卡或源笔记本。后续实物器材暂定为已识别的U 型光电开关模块、合适控制器或接口、已核实供电，以及所需驱动或电平转换。准确元件型号与额定值尚未核实。

### 来源与静态阅读

来源引用: `11.U 型光电传感器实验.ipynb`. 原始来源 SHA256:

`fe3c71e88aa0ffa03519ac70b4e9580bad65fa0274a3b4e6076a79c5ddf8cbef`

输入 GPIO17，红灯 GPIO18、绿灯 GPIO27；Button 默认上拉需核对依赖及实际模块。

- 源清理未明确关闭输入对象，仅清理指示灯，需修订。

### 连接与资源分配

实物接线草案  准确设备尚未核实. 这些值来自提供的源码，不是批准线表。必须按准确板卡核对 BCM 与物理针脚编号。在分配共享管脚、地址、功率和接口所有权之前，不能同时连接多个课程。

| 接口 | 来源引用 |
| --- | --- |
| 源码中的 BCM GPIO | 17, 18, 27 |
| 源码明确的 I²C 地址 | 未明确记录 |
| 源码中的 ADC 通道 | 未明确记录 |

确认模块电平极性、上下拉、供电及指示灯电阻；独占三个管脚。

### PV 参考 

SIM: `TRAIN:SIM:KIT:11:`  HW: `TRAIN:HW:KIT:11:`

公共设备、输出元数据和模拟控制见手册与 PV 搜索。下表为本案例目录中的通道。硬件命名空间为后续已核实后端预留。

| 后缀 | 类型 | 访问 | 单位 | 含义与限值 |
| --- | --- | --- | --- | --- |
| `BLOCKED:STATE` | enum | ro |  | sample |
| `EVENT:COUNT` | integer | ro | count | sample |
| `DEBOUNCE` | float | rw | s | configured parameter 0 .. 2 |
| `IND:RED:ACK` | float | ro | % | driver ack |
| `IND:GREEN:ACK` | float | ro | % | driver ack |

### 模拟操作

1. 运行 `doctor`，校验 `examples/sim.json`，再执行 `python -m epics_lab run --desktop`。
2. 选择案例 11，确认 SIM 模式、连接、质量及最后有效样本的年龄。
3. 观察基线。输入课程使用合成输入或按键控制；输出课程先明确使能，再修改允许范围内请求并比较确认。类型与限值见表。
4. 按下表练习正常场景。通过 `record` 或桌面操作保存，使用 `report` 重新打开，检查配置、质量、样本与输出位置。
5. 恢复 normal 故障状态，输出课程请求 STOP，停止记录并关闭本实例拥有的模拟器。

### 故障练习与结束清理

使用 `SIM:FAULT` 选择 `freeze`、`disconnect`、`malformed`，之后恢复 `normal`。冻结保留最后成功时间戳，超过配置阈值后陈旧；失联必须显示失联质量。无效值应被拒绝，不能把旧确认当作新接受。`SIM:DELAY` 用于有界延迟。输出在重连后需要明确重新使能。这里的场景是待执行程序，不是已有通过证书。

| 场景 | 步骤 |
| --- | --- |
| normal | 回放遮挡/畅通极性，统计消抖事件并更新指示灯。 |
| invalid | 注入抖动、窄脉冲及无效电平，说明事件与轮询能力边界。 |
| stale | 冻结成功采样；超过配置时限后 QUALITY 为 STALE，时间戳不再推进。 |
| disconnect | 注入适配器失联；标记 DISCONNECTED，不再发布新的有效采样，再验证有限重试及重连。 |
| limits | 按拟定 PV 边界校验输入；启用实物后端前，依据准确模块型号批准电气及工作限值。 |
| stop | STOP 请求本课的非激活状态；模拟验证确认时限，实物阶段观察输出。重连或重启后必须明确重新使能。 |

### 验收记录

分别记录模拟输入、预期值和观察值，IOC 读写监视与时间戳，界面任务、保存和重开，双语内容和每种格式渲染。链接实际验证文件，未执行项目标为未测试。

实物记录仍未完成。填写准确设备和固件、已批准线表、供电、操作者和日期、参考仪器、容差、实测结果与证据路径。多次操作实物输入，记录实际极性、事件计数与指示灯关系。

### 可编辑实物接线记录——草案

下表仅转录源码观察，不能批准任何接线。实物使用前逐项填写目标端子、物理针脚、方向、电压域、供电/地、驱动级、总线所有权、参考图与核实人员。这里不推断电源与接地。

| 源码观察 | 准确目标端子 | 编号体系 | 方向/电平 | 核实证据 |
| --- | --- | --- | --- | --- |
| BCM 17 | 未核实——填写准确设备 | BCM；物理针脚未核实 | 未核实——填写准确设备 | 未核实——填写准确设备 |
| BCM 18 | 未核实——填写准确设备 | BCM；物理针脚未核实 | 未核实——填写准确设备 | 未核实——填写准确设备 |
| BCM 27 | 未核实——填写准确设备 | BCM；物理针脚未核实 | 未核实——填写准确设备 | 未核实——填写准确设备 |

### 来源与更新记录

手册 ID：`kit-11`。来源哈希随本 ID 保存在[目录](<../CATALOGUE.json>)。修改下列已维护来源或代码元数据后重建；不能通过修改生成手册来改变设备行为。

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 20. 套件案例 12：ADC 模数转换模块 {#manual-kit-12}

手册版本 2026-10-25.1。本手册用于模拟学习与参考。实际 IOC/客户端检查、文档页面检查与实物调试各自保留独立证据，请查阅当前交接和验证记录。合成模型观察与 ACK 不是独立实物测量。

转换两个ADC码

### 做完一个完整实验

1. 在本版本目录打开 **Start_Kit_Examples.command**。在课程选择框选 **案例 12**，点击 **Start simulation**，等到 **SIM** 数据已连接且新鲜。
2. 在示例选择框选一个有名称的示例。点击 **Load example**：只填入有名称的控件，不发送设备请求。
3. 如果本页说明示例需要使能输出，点击 **Enable outputs**。载入示例不会自动使能。
4. 点击一次 **Apply example**。程序发送下面列出的有界步骤，等待预期观察，并按模型判据显示 **PASS** 或 **FAIL**。运行时观察数值；界面显示可能四舍五入，自动检查则使用下表的精确容差。如果步骤列出 STOP，程序会在结束前自动发送 STOP。也可改一个有名称的输入框，再点击相邻的 **Apply**，完成你自己的单项实验。
5. 点击 **Save selected lesson**，再点击 **Open saved result**。桌面在 `outputs/example-12-YYYYMMDD-HHMMSS-microseconds/` 下显示真实的完整结果目录。在 `report.html` 找到本案例、读回值与质量。卡片显示最后值和 **Recorded range（记录范围）**；步骤以 STOP 结束时，最后的输出 ACK 可能为零。通过 **Scalar CSV** 链接（`scalars.csv`）查找先前各步数值，通过目录中的 `commands.jsonl` 查看请求，并记下完整目录。保存报错不代表已有结果。
6. 点击 **STOP**，有相应状态时等到输出已禁用、停止已确认；再点击 **Stop simulation**。重新打开已保存结果。打开 HTML 报告不会发送设备请求。

网页用于阅读，链接不会启动桌面或发送控制。这里仅使用本机模拟器，无需板卡或接线。

### 精确示例与观察结果


**输出使能：点击 Apply example 前必须使能。**

#### 转换两个ADC码

| 步骤 | Apply example 发出的请求 | 预期软件观察 |
| --- | --- | --- |
| 1 | ADC 输入码 (`SIM:INPUT`) → `64` | 约 0.5 s 后：ADC 转换码 (`ADC:RAW`) = `64`; 归一化转换值 (`ADC:NORM`) ≈ `0.25098039215686274` ± 1e-09; 合成 LED 占空比 (`LED:DUTY:ACK`) ≈ `25.098039215686274` ± 1e-08. 应用码64；比较原始码、归一化值及可用时的LED值。 |
| 2 | ADC 输入码 (`SIM:INPUT`) → `192` | 约 0.5 s 后：ADC 转换码 (`ADC:RAW`) = `192`; 归一化转换值 (`ADC:NORM`) ≈ `0.7529411764705882` ± 1e-09; 合成 LED 占空比 (`LED:DUTY:ACK`) ≈ `75.29411764705883` ± 1e-08. 应用码192；归一化值为192/255。 |
| 3 | ADC 输入码 (`SIM:INPUT`) → `128` | 约 0.5 s 后：ADC 转换码 (`ADC:RAW`) = `128`. 把测试输入恢复为128，保存两个平台。 |
| 4 | STOP并禁用输出 (`STOP`) → `1` | 约 0.5 s 后：输出许可确认 (`ENABLED`) = `0`; STOP:ACK (`STOP:ACK`) = `1`. 示例发送 STOP；确认输出已禁用，再保存运行。 |


### 下次可自行修改的控件

| 控件 | 允许范围/选项 | 单位 | 含义 |
| --- | --- | --- | --- |
| ADC 输入码 (`SIM:INPUT`) | 0 … 255 | 8-bit code | 合成 0..255 转换码，不是电压或经标定的物理量。 RAW 四舍五入并裁剪；有数字伴随通道时，任何正输入都令其为 1，并非模拟阈值判断。 |
| ADC 参考电压 (`ADC:VREF`) | 0.1 … 5 | V | 计算电压 = ADC:NORM × VREF；未发布电压 PV，VREF 不改变 RAW/NORM。 |
| 采样间隔 (`SAMPLE:PERIOD`) | 0.05 … 10 | s | 示例假定0.2秒采样；有效采样不快于此间隔。 |
| 采集请求 (`ACQ:ENABLE`) | 暂停 (`0`); 采集 (`1`) |  |  |
| 合成样本故障 (`SIM:FAULT`) | 正常 (`normal`); 冻结 (`freeze`); 畸形 (`malformed`); 断连 (`disconnect`) |  | 冻结保持样本并最终老化为STALE；畸形使无效；断连还停止输出。恢复正常不会重新使能输出。 |
| 明确使能输出 (`ENABLE`) | 0 … 1 |  |  |
| STOP并禁用输出 (`STOP`) | 0 … 1 |  |  |

### 这些数值表示什么

| 读回值 | 单位 | 模型/公式 | 解释 | 证据类别 |
| --- | --- | --- | --- | --- |
| ADC 转换码 (`ADC:RAW`) | count | round(clamp(SIM:INPUT,0,255)) | 合成 8 位码，并非 ADC 实物测量。 | synthetic_sample |
| 归一化转换值 (`ADC:NORM`) | 1 | ADC:RAW/255；可另算电压=ADC:NORM×ADC:VREF | 派生无量纲样本；电压是计算值，不是另一 PV。 | synthetic_sample |
| 已接受 ADC 参考电压 (`ADC:VREF`) | V | 仅为配置值 | 接受的转换参考；修改它不会改变 RAW/NORM。 | accepted_configuration |
| 合成 LED 占空比 (`LED:DUTY:ACK`) | % | 使能时为 100×ADC:NORM，否则为 0 | 模拟驱动确认，并非观察的光输出。 | accepted_command |
| 输出许可确认 (`ENABLED`) |  | 明确 ENABLE→1；STOP→0 | 模拟器接受的许可，并非电气通电观察。 | accepted_command |
| 采样质量 (`QUALITY`) |  | 正常→GOOD；冻结并超过时限→STALE；畸形→INVALID；断连→DISCONNECTED | 合成新鲜度与故障状态；不能认证硬件。 | synthetic_sample |

### 看不到预期结果时

先检查已连接、数据新鲜。确认 **Load example** 之后又点了 **Apply example**，需要时已使能输出。阅读界面失败信息；请求值与 ACK 是两个概念。STOP 或重启后必须重新明确使能。改变实验前先保存失败证据，不要把其他案例或运行的 PASS 当成本次结果。

以上判据是自主编写的合成模型预期行为。ACK 是模拟驱动确认，不是独立实物测量。本页不提供已核实的实物接线、引脚分配、模块身份或 WAGO 寄存器表；连接真实设备前必须另行核实。

[返回学习路线](<../../site/more-examples_zh.html>) · [早期完整案例参考](<../../site/lesson-12_zh.html>) · [可编辑路线源码](<../../docs/content/MORE_EXAMPLES_ZH.md>)

B3 · SPI MCP3008 + GPIO

### 学习目标

使用实测参考电压换算，勿预设 3.3 V；记录端点码约定。

### 原理与计算示例

MCP3008 原生转换为 10 位，但本教学模拟器采用与课程风格一致的 0 至 255 合成量程。对此合成值，归一值 = 码值 / 255，理想电压 = 码值 × Vref / 255。参考电压配置为 3.3 V 时，码值 128 对应约 1.656 V。后续原生 10 位读取应使用 0 至 1023 及分母 1023。必须明确数据表示；参考误差、输入范围与源阻抗需实物核实。

### 前提与器材

模拟只需要本版本和兼容 Python 环境，无需板卡或源笔记本。后续实物器材暂定为已识别的ADC 模数转换模块模块、合适控制器或接口、已核实供电，以及所需驱动或电平转换。准确元件型号与额定值尚未核实。

### 来源与静态阅读

来源引用: `12.ADC模数转换模块实验.ipynb`. 原始来源 SHA256:

`831dc560f28c511f91a8042a02e35d4c0cad3c8c1efecbb4cfbb6e37ad70223f`

MCP3008 通道 0，PWMLED(17)，归一化输入直接映射占空比。

- 本次静态阅读未确认其他缺陷；不代表代码正确性认证。

### 连接与资源分配

实物接线草案  准确设备尚未核实. 这些值来自提供的源码，不是批准线表。必须按准确板卡核对 BCM 与物理针脚编号。在分配共享管脚、地址、功率和接口所有权之前，不能同时连接多个课程。

| 接口 | 来源引用 |
| --- | --- |
| 源码中的 BCM GPIO | 17 |
| 源码明确的 I²C 地址 | 未明确记录 |
| 源码中的 ADC 通道 | 0 |

确认模拟模块型号、供电/输出范围、ADC 参考及共享 SPI/片选；组合练习须分配通道，不能同时重复占用通道0。

### PV 参考 

SIM: `TRAIN:SIM:KIT:12:`  HW: `TRAIN:HW:KIT:12:`

公共设备、输出元数据和模拟控制见手册与 PV 搜索。下表为本案例目录中的通道。硬件命名空间为后续已核实后端预留。

| 后缀 | 类型 | 访问 | 单位 | 含义与限值 |
| --- | --- | --- | --- | --- |
| `ADC:RAW` | integer | ro | count | sample |
| `ADC:NORM` | float | ro | 1 | sample |
| `ADC:VREF` | float | rw | V | configured parameter 0.1 .. 5 |
| `LED:DUTY:ACK` | float | ro | % | driver ack |

### 模拟操作

1. 运行 `doctor`，校验 `examples/sim.json`，再执行 `python -m epics_lab run --desktop`。
2. 选择案例 12，确认 SIM 模式、连接、质量及最后有效样本的年龄。
3. 观察基线。输入课程使用合成输入或按键控制；输出课程先明确使能，再修改允许范围内请求并比较确认。类型与限值见表。
4. 按下表练习正常场景。通过 `record` 或桌面操作保存，使用 `report` 重新打开，检查配置、质量、样本与输出位置。
5. 恢复 normal 故障状态，输出课程请求 STOP，停止记录并关闭本实例拥有的模拟器。

### 故障练习与结束清理

使用 `SIM:FAULT` 选择 `freeze`、`disconnect`、`malformed`，之后恢复 `normal`。冻结保留最后成功时间戳，超过配置阈值后陈旧；失联必须显示失联质量。无效值应被拒绝，不能把旧确认当作新接受。`SIM:DELAY` 用于有界延迟。输出在重连后需要明确重新使能。这里的场景是待执行程序，不是已有通过证书。

| 场景 | 步骤 |
| --- | --- |
| normal | 扫描 ADC 两端及中点 |
| invalid | 拒绝超过 ADC 分辨率范围及无效归一化值。 |
| stale | 冻结成功采样；超过配置时限后 QUALITY 为 STALE，时间戳不再推进。 |
| disconnect | 注入适配器失联；标记 DISCONNECTED，不再发布新的有效采样，再验证有限重试及重连。 |
| limits | 按拟定 PV 边界校验输入；启用实物后端前，依据准确模块型号批准电气及工作限值。 |
| stop | STOP 请求本课的非激活状态；模拟验证确认时限，实物阶段观察输出。重连或重启后必须明确重新使能。 |

### 验收记录

分别记录模拟输入、预期值和观察值，IOC 读写监视与时间戳，界面任务、保存和重开，双语内容和每种格式渲染。链接实际验证文件，未执行项目标为未测试。

实物记录仍未完成。填写准确设备和固件、已批准线表、供电、操作者和日期、参考仪器、容差、实测结果与证据路径。施加已核实参考/中间电压，对比原始码、归一化值和 LED 占空比。

### 可编辑实物接线记录——草案

下表仅转录源码观察，不能批准任何接线。实物使用前逐项填写目标端子、物理针脚、方向、电压域、供电/地、驱动级、总线所有权、参考图与核实人员。这里不推断电源与接地。

| 源码观察 | 准确目标端子 | 编号体系 | 方向/电平 | 核实证据 |
| --- | --- | --- | --- | --- |
| BCM 17 | 未核实——填写准确设备 | BCM；物理针脚未核实 | 未核实——填写准确设备 | 未核实——填写准确设备 |
| ADC channel 0 | 未核实——填写准确设备 | 仅源码通道 | 未核实——填写准确设备 | 未核实——填写准确设备 |

### 来源与更新记录

手册 ID：`kit-12`。来源哈希随本 ID 保存在[目录](<../CATALOGUE.json>)。修改下列已维护来源或代码元数据后重建；不能通过修改生成手册来改变设备行为。

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 21. 套件案例 13：雨滴探测 {#manual-kit-13}

手册版本 2026-10-25.1。本手册用于模拟学习与参考。实际 IOC/客户端检查、文档页面检查与实物调试各自保留独立证据，请查阅当前交接和验证记录。合成模型观察与 ACK 不是独立实物测量。

比较合成湿润度码

### 做完一个完整实验

1. 在本版本目录打开 **Start_Kit_Examples.command**。在课程选择框选 **案例 13**，点击 **Start simulation**，等到 **SIM** 数据已连接且新鲜。
2. 在示例选择框选一个有名称的示例。点击 **Load example**：只填入有名称的控件，不发送设备请求。
3. 如果本页说明示例需要使能输出，点击 **Enable outputs**。载入示例不会自动使能。
4. 点击一次 **Apply example**。程序发送下面列出的有界步骤，等待预期观察，并按模型判据显示 **PASS** 或 **FAIL**。运行时观察数值；界面显示可能四舍五入，自动检查则使用下表的精确容差。如果步骤列出 STOP，程序会在结束前自动发送 STOP。也可改一个有名称的输入框，再点击相邻的 **Apply**，完成你自己的单项实验。
5. 点击 **Save selected lesson**，再点击 **Open saved result**。桌面在 `outputs/example-13-YYYYMMDD-HHMMSS-microseconds/` 下显示真实的完整结果目录。在 `report.html` 找到本案例、读回值与质量。卡片显示最后值和 **Recorded range（记录范围）**；步骤以 STOP 结束时，最后的输出 ACK 可能为零。通过 **Scalar CSV** 链接（`scalars.csv`）查找先前各步数值，通过目录中的 `commands.jsonl` 查看请求，并记下完整目录。保存报错不代表已有结果。
6. 点击 **STOP**，有相应状态时等到输出已禁用、停止已确认；再点击 **Stop simulation**。重新打开已保存结果。打开 HTML 报告不会发送设备请求。

网页用于阅读，链接不会启动桌面或发送控制。这里仅使用本机模拟器，无需板卡或接线。

### 精确示例与观察结果


**输出使能：本示例无需使能。**

#### 比较合成湿润度码

| 步骤 | Apply example 发出的请求 | 预期软件观察 |
| --- | --- | --- |
| 1 | 雨滴模拟码 (`SIM:INPUT`) → `64` | 约 0.5 s 后：ADC 转换码 (`ADC:RAW`) = `64`; 归一化转换值 (`ADC:NORM`) ≈ `0.25098039215686274` ± 1e-09. 应用码64；比较原始码、归一化值及可用时的LED值。 |
| 2 | 雨滴模拟码 (`SIM:INPUT`) → `192` | 约 0.5 s 后：ADC 转换码 (`ADC:RAW`) = `192`; 归一化转换值 (`ADC:NORM`) ≈ `0.7529411764705882` ± 1e-09. 应用码192；归一化值为192/255。 |
| 3 | 雨滴模拟码 (`SIM:INPUT`) → `128` | 约 0.5 s 后：ADC 转换码 (`ADC:RAW`) = `128`. 把测试输入恢复为128，保存两个平台。 |


### 下次可自行修改的控件

| 控件 | 允许范围/选项 | 单位 | 含义 |
| --- | --- | --- | --- |
| 雨滴模拟码 (`SIM:INPUT`) | 0 … 255 | 8-bit code | 合成 0..255 转换码，不是电压或经标定的物理量。 RAW 四舍五入并裁剪；有数字伴随通道时，任何正输入都令其为 1，并非模拟阈值判断。 |
| ADC 参考电压 (`ADC:VREF`) | 0.1 … 5 | V | 计算电压 = ADC:NORM × VREF；未发布电压 PV，VREF 不改变 RAW/NORM。 |
| 采样间隔 (`SAMPLE:PERIOD`) | 0.05 … 10 | s | 示例假定0.2秒采样；有效采样不快于此间隔。 |
| 采集请求 (`ACQ:ENABLE`) | 暂停 (`0`); 采集 (`1`) |  |  |
| 合成样本故障 (`SIM:FAULT`) | 正常 (`normal`); 冻结 (`freeze`); 畸形 (`malformed`); 断连 (`disconnect`) |  | 冻结保持样本并最终老化为STALE；畸形使无效；断连还停止输出。恢复正常不会重新使能输出。 |

### 这些数值表示什么

| 读回值 | 单位 | 模型/公式 | 解释 | 证据类别 |
| --- | --- | --- | --- | --- |
| ADC 转换码 (`ADC:RAW`) | count | round(clamp(SIM:INPUT,0,255)) | 合成 8 位码，并非 ADC 实物测量。 | synthetic_sample |
| 归一化转换值 (`ADC:NORM`) | 1 | ADC:RAW/255；可另算电压=ADC:NORM×ADC:VREF | 派生无量纲样本；电压是计算值，不是另一 PV。 | synthetic_sample |
| 雨滴数字伴随值 (`RAIN:DIGITAL`) |  | 强制输入>0→1；输入=0→0；可用时应用边沿间隔；PIR预热期间抑制 | 具有教学极性约定的合成电平，并非独立观察的传感器反馈。 | synthetic_sample |
| 采样质量 (`QUALITY`) |  | 正常→GOOD；冻结并超过时限→STALE；畸形→INVALID；断连→DISCONNECTED | 合成新鲜度与故障状态；不能认证硬件。 | synthetic_sample |

### 看不到预期结果时

先检查已连接、数据新鲜。确认 **Load example** 之后又点了 **Apply example**，需要时已使能输出。阅读界面失败信息；请求值与 ACK 是两个概念。STOP 或重启后必须重新明确使能。改变实验前先保存失败证据，不要把其他案例或运行的 PASS 当成本次结果。

以上判据是自主编写的合成模型预期行为。ACK 是模拟驱动确认，不是独立实物测量。本页不提供已核实的实物接线、引脚分配、模块身份或 WAGO 寄存器表；连接真实设备前必须另行核实。

[返回学习路线](<../../site/more-examples_zh.html>) · [早期完整案例参考](<../../site/lesson-13_zh.html>) · [可编辑路线源码](<../../docs/content/MORE_EXAMPLES_ZH.md>)

B3 · SPI MCP3008 + GPIO

### 学习目标

包含电极腐蚀/清洁、原始缩放及比较器调整。

### 原理与计算示例

雨滴板常提供模拟响应与比较器数字输出。比较 ADC 原始值与数字阈值。水分、污染和电极腐蚀会改变响应，未经校准的码值不代表降雨量或可靠漏水报警。

### 前提与器材

模拟只需要本版本和兼容 Python 环境，无需板卡或源笔记本。后续实物器材暂定为已识别的雨滴探测模块、合适控制器或接口、已核实供电，以及所需驱动或电平转换。准确元件型号与额定值尚未核实。

### 来源与静态阅读

来源引用: `13.雨滴探测传感器实验.ipynb`. 原始来源 SHA256:

`d00861f71120faf2b01e1f14fdfa60acd1d4675204c2a385ecb9ef6fea5dffe3`

数字量 GPIO17，MCP3008 通道 0 映射 0..100，0.2 s 采样。

- 本次静态阅读未确认其他缺陷；不代表代码正确性认证。

### 连接与资源分配

实物接线草案  准确设备尚未核实. 这些值来自提供的源码，不是批准线表。必须按准确板卡核对 BCM 与物理针脚编号。在分配共享管脚、地址、功率和接口所有权之前，不能同时连接多个课程。

| 接口 | 来源引用 |
| --- | --- |
| 源码中的 BCM GPIO | 17 |
| 源码明确的 I²C 地址 | 未明确记录 |
| 源码中的 ADC 通道 | 0 |

确认模拟模块型号、供电/输出范围、ADC 参考及共享 SPI/片选；组合练习须分配通道，不能同时重复占用通道0。

### PV 参考 

SIM: `TRAIN:SIM:KIT:13:`  HW: `TRAIN:HW:KIT:13:`

公共设备、输出元数据和模拟控制见手册与 PV 搜索。下表为本案例目录中的通道。硬件命名空间为后续已核实后端预留。

| 后缀 | 类型 | 访问 | 单位 | 含义与限值 |
| --- | --- | --- | --- | --- |
| `ADC:RAW` | integer | ro | count | sample |
| `ADC:NORM` | float | ro | 1 | sample |
| `ADC:VREF` | float | rw | V | configured parameter 0.1 .. 5 |
| `RAIN:DIGITAL` | enum | ro |  | sample |

### 模拟操作

1. 运行 `doctor`，校验 `examples/sim.json`，再执行 `python -m epics_lab run --desktop`。
2. 选择案例 13，确认 SIM 模式、连接、质量及最后有效样本的年龄。
3. 观察基线。输入课程使用合成输入或按键控制；输出课程先明确使能，再修改允许范围内请求并比较确认。类型与限值见表。
4. 按下表练习正常场景。通过 `record` 或桌面操作保存，使用 `report` 重新打开，检查配置、质量、样本与输出位置。
5. 恢复 normal 故障状态，输出课程请求 STOP，停止记录并关闭本实例拥有的模拟器。

### 故障练习与结束清理

使用 `SIM:FAULT` 选择 `freeze`、`disconnect`、`malformed`，之后恢复 `normal`。冻结保留最后成功时间戳，超过配置阈值后陈旧；失联必须显示失联质量。无效值应被拒绝，不能把旧确认当作新接受。`SIM:DELAY` 用于有界延迟。输出在重连后需要明确重新使能。这里的场景是待执行程序，不是已有通过证书。

| 场景 | 步骤 |
| --- | --- |
| normal | 干湿趋势及数字阈值 |
| invalid | 拒绝 NaN，并标记模拟/数字不一致。 |
| stale | 冻结成功采样；超过配置时限后 QUALITY 为 STALE，时间戳不再推进。 |
| disconnect | 注入适配器失联；标记 DISCONNECTED，不再发布新的有效采样，再验证有限重试及重连。 |
| limits | 拒绝无效采样参数；本案例仅采集，无执行器限值测试。 |
| stop | 本课无执行器；暂停采集须标记 PAUSED，并保留最后有效采样时间戳。 |

### 验收记录

分别记录模拟输入、预期值和观察值，IOC 读写监视与时间戳，界面任务、保存和重开，双语内容和每种格式渲染。链接实际验证文件，未执行项目标为未测试。

实物记录仍未完成。填写准确设备和固件、已批准线表、供电、操作者和日期、参考仪器、容差、实测结果与证据路径。观察可重复干湿变化及比较器设定，不将百分比标为校准降雨量。

### 可编辑实物接线记录——草案

下表仅转录源码观察，不能批准任何接线。实物使用前逐项填写目标端子、物理针脚、方向、电压域、供电/地、驱动级、总线所有权、参考图与核实人员。这里不推断电源与接地。

| 源码观察 | 准确目标端子 | 编号体系 | 方向/电平 | 核实证据 |
| --- | --- | --- | --- | --- |
| BCM 17 | 未核实——填写准确设备 | BCM；物理针脚未核实 | 未核实——填写准确设备 | 未核实——填写准确设备 |
| ADC channel 0 | 未核实——填写准确设备 | 仅源码通道 | 未核实——填写准确设备 | 未核实——填写准确设备 |

### 来源与更新记录

手册 ID：`kit-13`。来源哈希随本 ID 保存在[目录](<../CATALOGUE.json>)。修改下列已维护来源或代码元数据后重建；不能通过修改生成手册来改变设备行为。

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 22. 套件案例 14：PS2 操纵杆 {#manual-kit-14}

手册版本 2026-10-25.1。本手册用于模拟学习与参考。实际 IOC/客户端检查、文档页面检查与实物调试各自保留独立证据，请查阅当前交接和验证记录。合成模型观察与 ACK 不是独立实物测量。

找到摇杆中心与两个方向

### 做完一个完整实验

1. 在本版本目录打开 **Start_Kit_Examples.command**。在课程选择框选 **案例 14**，点击 **Start simulation**，等到 **SIM** 数据已连接且新鲜。
2. 在示例选择框选一个有名称的示例。点击 **Load example**：只填入有名称的控件，不发送设备请求。
3. 如果本页说明示例需要使能输出，点击 **Enable outputs**。载入示例不会自动使能。
4. 点击一次 **Apply example**。程序发送下面列出的有界步骤，等待预期观察，并按模型判据显示 **PASS** 或 **FAIL**。运行时观察数值；界面显示可能四舍五入，自动检查则使用下表的精确容差。如果步骤列出 STOP，程序会在结束前自动发送 STOP。也可改一个有名称的输入框，再点击相邻的 **Apply**，完成你自己的单项实验。
5. 点击 **Save selected lesson**，再点击 **Open saved result**。桌面在 `outputs/example-14-YYYYMMDD-HHMMSS-microseconds/` 下显示真实的完整结果目录。在 `report.html` 找到本案例、读回值与质量。卡片显示最后值和 **Recorded range（记录范围）**；步骤以 STOP 结束时，最后的输出 ACK 可能为零。通过 **Scalar CSV** 链接（`scalars.csv`）查找先前各步数值，通过目录中的 `commands.jsonl` 查看请求，并记下完整目录。保存报错不代表已有结果。
6. 点击 **STOP**，有相应状态时等到输出已禁用、停止已确认；再点击 **Stop simulation**。重新打开已保存结果。打开 HTML 报告不会发送设备请求。

网页用于阅读，链接不会启动桌面或发送控制。这里仅使用本机模拟器，无需板卡或接线。

### 精确示例与观察结果


**输出使能：本示例无需使能。**

#### 找到摇杆中心与两个方向

| 步骤 | Apply example 发出的请求 | 预期软件观察 |
| --- | --- | --- |
| 1 | 摇杆中心半宽 (`DEADBAND`) → `15`; 摇杆 X 码（Y=255-X；Z=X） (`SIM:INPUT`) → `128` | 约 0.5 s 后：模型方向码 (`DIRECTION`) = `0`; 摇杆 X 码 (`X:RAW`) = `128`; 耦合摇杆 Y 码 (`Y:RAW`) = `127`; 耦合摇杆 Z 码 (`Z:RAW`) = `128`. 用15码中心半宽并输入128。 |
| 2 | 摇杆 X 码（Y=255-X；Z=X） (`SIM:INPUT`) → `220` | 约 0.5 s 后：模型方向码 (`DIRECTION`) = `1`; 耦合摇杆 Y 码 (`Y:RAW`) = `35`. 把耦合测试量移高至220；方向为1。 |
| 3 | 摇杆 X 码（Y=255-X；Z=X） (`SIM:INPUT`) → `30` | 约 0.5 s 后：模型方向码 (`DIRECTION`) = `2`; 耦合摇杆 Y 码 (`Y:RAW`) = `225`. 移低至30；方向为2。 |
| 4 | 摇杆 X 码（Y=255-X；Z=X） (`SIM:INPUT`) → `128` | 约 0.5 s 后：模型方向码 (`DIRECTION`) = `0`. 恢复中心128，保存三个状态。 |


### 下次可自行修改的控件

| 控件 | 允许范围/选项 | 单位 | 含义 |
| --- | --- | --- | --- |
| 摇杆 X 码（Y=255-X；Z=X） (`SIM:INPUT`) | 0 … 255 | 8-bit code | 合成 0..255 转换码，不是电压或经标定的物理量。 RAW 四舍五入并裁剪；有数字伴随通道时，任何正输入都令其为 1，并非模拟阈值判断。 |
| 摇杆中心半宽 (`DEADBAND`) | 0 … 127 | count | 中心判断为 \|X-127.5\| <= DEADBAND；此单输入模型中 Y=255-X、Z=X。 |
| 采样间隔 (`SAMPLE:PERIOD`) | 0.05 … 10 | s | 示例假定0.2秒采样；有效采样不快于此间隔。 |
| 采集请求 (`ACQ:ENABLE`) | 暂停 (`0`); 采集 (`1`) |  |  |
| 合成样本故障 (`SIM:FAULT`) | 正常 (`normal`); 冻结 (`freeze`); 畸形 (`malformed`); 断连 (`disconnect`) |  | 冻结保持样本并最终老化为STALE；畸形使无效；断连还停止输出。恢复正常不会重新使能输出。 |

### 这些数值表示什么

| 读回值 | 单位 | 模型/公式 | 解释 | 证据类别 |
| --- | --- | --- | --- | --- |
| 摇杆 X 码 (`X:RAW`) | count | round(clamp(输入,0,255)) | 单维测试输入；不能独立改变各轴。 | synthetic_sample |
| 耦合摇杆 Y 码 (`Y:RAW`) | count | 255-X:RAW | 合成互补轴，并非独立摇杆测量。 | synthetic_sample |
| 耦合摇杆 Z 码 (`Z:RAW`) | count | X:RAW | X 的合成副本，并非独立按压轴。 | synthetic_sample |
| 模型方向码 (`DIRECTION`) |  | 摇杆：中=0／高=1／低=2；编码器：输入>=0→1；风扇：ACK>=0→1 | 案例特定的合成状态；零速风扇与保持中的编码器报 1。 | synthetic_sample |
| 采样质量 (`QUALITY`) |  | 正常→GOOD；冻结并超过时限→STALE；畸形→INVALID；断连→DISCONNECTED | 合成新鲜度与故障状态；不能认证硬件。 | synthetic_sample |

### 看不到预期结果时

先检查已连接、数据新鲜。确认 **Load example** 之后又点了 **Apply example**，需要时已使能输出。阅读界面失败信息；请求值与 ACK 是两个概念。STOP 或重启后必须重新明确使能。改变实验前先保存失败证据，不要把其他案例或运行的 PASS 当成本次结果。

以上判据是自主编写的合成模型预期行为。ACK 是模拟驱动确认，不是独立实物测量。本页不提供已核实的实物接线、引脚分配、模块身份或 WAGO 寄存器表；连接真实设备前必须另行核实。

[返回学习路线](<../../site/more-examples_zh.html>) · [早期完整案例参考](<../../site/lesson-14_zh.html>) · [可编辑路线源码](<../../docs/content/MORE_EXAMPLES_ZH.md>)

B3 · SPI MCP3008

### 学习目标

先说明模拟按键通道、校准和独立轴，再说明方向解码。

### 原理与计算示例

操纵杆通常含两个电位器和按键。先测量中点，再设置死区以抑制抖动。可用 (码值 − 中点) / 量程 归一化，两侧量程可不同。使用前需核对源 Z 通道与实际模块引脚标签。

### 前提与器材

模拟只需要本版本和兼容 Python 环境，无需板卡或源笔记本。后续实物器材暂定为已识别的PS2 操纵杆模块、合适控制器或接口、已核实供电，以及所需驱动或电平转换。准确元件型号与额定值尚未核实。

### 来源与静态阅读

来源引用: `14.PS2操纵杆实验.ipynb`. 原始来源 SHA256:

`5708b1c26e51a5f607c543e5f84813718a233937cf449b6354eea4866dea5be7`

MCP3008 通道 0/1/2；归一化乘 1024 后按 0..1023 映射至 0..255，阈值 30/225、中心约 125。

- 乘 1024 再按 1023 映射可能越界，需核对轴标签、按键逻辑及分支优先级。

### 连接与资源分配

实物接线草案  准确设备尚未核实. 这些值来自提供的源码，不是批准线表。必须按准确板卡核对 BCM 与物理针脚编号。在分配共享管脚、地址、功率和接口所有权之前，不能同时连接多个课程。

| 接口 | 来源引用 |
| --- | --- |
| 源码中的 BCM GPIO | 未明确记录 |
| 源码明确的 I²C 地址 | 未明确记录 |
| 源码中的 ADC 通道 | 0, 1, 2 |

确认模拟模块型号、供电/输出范围、ADC 参考及共享 SPI/片选；组合练习须分配通道，不能同时重复占用通道0。

### PV 参考 

SIM: `TRAIN:SIM:KIT:14:`  HW: `TRAIN:HW:KIT:14:`

公共设备、输出元数据和模拟控制见手册与 PV 搜索。下表为本案例目录中的通道。硬件命名空间为后续已核实后端预留。

| 后缀 | 类型 | 访问 | 单位 | 含义与限值 |
| --- | --- | --- | --- | --- |
| `X:RAW` | integer | ro | count | sample |
| `Y:RAW` | integer | ro | count | sample |
| `Z:RAW` | integer | ro | count | sample |
| `DIRECTION` | enum | ro |  | sample |
| `DEADBAND` | float | rw | count | configured parameter 0 .. 127 |

### 模拟操作

1. 运行 `doctor`，校验 `examples/sim.json`，再执行 `python -m epics_lab run --desktop`。
2. 选择案例 14，确认 SIM 模式、连接、质量及最后有效样本的年龄。
3. 观察基线。输入课程使用合成输入或按键控制；输出课程先明确使能，再修改允许范围内请求并比较确认。类型与限值见表。
4. 按下表练习正常场景。通过 `record` 或桌面操作保存，使用 `report` 重新打开，检查配置、质量、样本与输出位置。
5. 恢复 normal 故障状态，输出课程请求 STOP，停止记录并关闭本实例拥有的模拟器。

### 故障练习与结束清理

使用 `SIM:FAULT` 选择 `freeze`、`disconnect`、`malformed`，之后恢复 `normal`。冻结保留最后成功时间戳，超过配置阈值后陈旧；失联必须显示失联质量。无效值应被拒绝，不能把旧确认当作新接受。`SIM:DELAY` 用于有界延迟。输出在重连后需要明确重新使能。这里的场景是待执行程序，不是已有通过证书。

| 场景 | 步骤 |
| --- | --- |
| normal | 中心、四向/斜向及按下 |
| invalid | 测试满量程舍入、死区边界及方向优先级。 |
| stale | 冻结成功采样；超过配置时限后 QUALITY 为 STALE，时间戳不再推进。 |
| disconnect | 注入适配器失联；标记 DISCONNECTED，不再发布新的有效采样，再验证有限重试及重连。 |
| limits | 拒绝无效采样参数；本案例仅采集，无执行器限值测试。 |
| stop | 本课无执行器；暂停采集须标记 PAUSED，并保留最后有效采样时间戳。 |

### 验收记录

分别记录模拟输入、预期值和观察值，IOC 读写监视与时间戳，界面任务、保存和重开，双语内容和每种格式渲染。链接实际验证文件，未执行项目标为未测试。

实物记录仍未完成。填写准确设备和固件、已批准线表、供电、操作者和日期、参考仪器、容差、实测结果与证据路径。记录实际通道、轴向、符号、按键映射及中性死区。

### 可编辑实物接线记录——草案

下表仅转录源码观察，不能批准任何接线。实物使用前逐项填写目标端子、物理针脚、方向、电压域、供电/地、驱动级、总线所有权、参考图与核实人员。这里不推断电源与接地。

| 源码观察 | 准确目标端子 | 编号体系 | 方向/电平 | 核实证据 |
| --- | --- | --- | --- | --- |
| ADC channel 0 | 未核实——填写准确设备 | 仅源码通道 | 未核实——填写准确设备 | 未核实——填写准确设备 |
| ADC channel 1 | 未核实——填写准确设备 | 仅源码通道 | 未核实——填写准确设备 | 未核实——填写准确设备 |
| ADC channel 2 | 未核实——填写准确设备 | 仅源码通道 | 未核实——填写准确设备 | 未核实——填写准确设备 |

### 来源与更新记录

手册 ID：`kit-14`。来源哈希随本 ID 保存在[目录](<../CATALOGUE.json>)。修改下列已维护来源或代码元数据后重建；不能通过修改生成手册来改变设备行为。

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 23. 套件案例 15：电位器 {#manual-kit-15}

手册版本 2026-10-25.1。本手册用于模拟学习与参考。实际 IOC/客户端检查、文档页面检查与实物调试各自保留独立证据，请查阅当前交接和验证记录。合成模型观察与 ACK 不是独立实物测量。

旋转虚拟电位器

### 做完一个完整实验

1. 在本版本目录打开 **Start_Kit_Examples.command**。在课程选择框选 **案例 15**，点击 **Start simulation**，等到 **SIM** 数据已连接且新鲜。
2. 在示例选择框选一个有名称的示例。点击 **Load example**：只填入有名称的控件，不发送设备请求。
3. 如果本页说明示例需要使能输出，点击 **Enable outputs**。载入示例不会自动使能。
4. 点击一次 **Apply example**。程序发送下面列出的有界步骤，等待预期观察，并按模型判据显示 **PASS** 或 **FAIL**。运行时观察数值；界面显示可能四舍五入，自动检查则使用下表的精确容差。如果步骤列出 STOP，程序会在结束前自动发送 STOP。也可改一个有名称的输入框，再点击相邻的 **Apply**，完成你自己的单项实验。
5. 点击 **Save selected lesson**，再点击 **Open saved result**。桌面在 `outputs/example-15-YYYYMMDD-HHMMSS-microseconds/` 下显示真实的完整结果目录。在 `report.html` 找到本案例、读回值与质量。卡片显示最后值和 **Recorded range（记录范围）**；步骤以 STOP 结束时，最后的输出 ACK 可能为零。通过 **Scalar CSV** 链接（`scalars.csv`）查找先前各步数值，通过目录中的 `commands.jsonl` 查看请求，并记下完整目录。保存报错不代表已有结果。
6. 点击 **STOP**，有相应状态时等到输出已禁用、停止已确认；再点击 **Stop simulation**。重新打开已保存结果。打开 HTML 报告不会发送设备请求。

网页用于阅读，链接不会启动桌面或发送控制。这里仅使用本机模拟器，无需板卡或接线。

### 精确示例与观察结果


**输出使能：点击 Apply example 前必须使能。**

#### 旋转虚拟电位器

| 步骤 | Apply example 发出的请求 | 预期软件观察 |
| --- | --- | --- |
| 1 | 电位器滑臂码 (`SIM:INPUT`) → `64` | 约 0.5 s 后：ADC 转换码 (`ADC:RAW`) = `64`; 归一化转换值 (`ADC:NORM`) ≈ `0.25098039215686274` ± 1e-09; 合成 LED 占空比 (`LED:DUTY:ACK`) ≈ `25.098039215686274` ± 1e-08. 应用码64；比较原始码、归一化值及可用时的LED值。 |
| 2 | 电位器滑臂码 (`SIM:INPUT`) → `192` | 约 0.5 s 后：ADC 转换码 (`ADC:RAW`) = `192`; 归一化转换值 (`ADC:NORM`) ≈ `0.7529411764705882` ± 1e-09; 合成 LED 占空比 (`LED:DUTY:ACK`) ≈ `75.29411764705883` ± 1e-08. 应用码192；归一化值为192/255。 |
| 3 | 电位器滑臂码 (`SIM:INPUT`) → `128` | 约 0.5 s 后：ADC 转换码 (`ADC:RAW`) = `128`. 把测试输入恢复为128，保存两个平台。 |
| 4 | STOP并禁用输出 (`STOP`) → `1` | 约 0.5 s 后：输出许可确认 (`ENABLED`) = `0`; STOP:ACK (`STOP:ACK`) = `1`. 示例发送 STOP；确认输出已禁用，再保存运行。 |


### 下次可自行修改的控件

| 控件 | 允许范围/选项 | 单位 | 含义 |
| --- | --- | --- | --- |
| 电位器滑臂码 (`SIM:INPUT`) | 0 … 255 | 8-bit code | 合成 0..255 转换码，不是电压或经标定的物理量。 RAW 四舍五入并裁剪；有数字伴随通道时，任何正输入都令其为 1，并非模拟阈值判断。 |
| ADC 参考电压 (`ADC:VREF`) | 0.1 … 5 | V | 计算电压 = ADC:NORM × VREF；未发布电压 PV，VREF 不改变 RAW/NORM。 |
| 采样间隔 (`SAMPLE:PERIOD`) | 0.05 … 10 | s | 示例假定0.2秒采样；有效采样不快于此间隔。 |
| 采集请求 (`ACQ:ENABLE`) | 暂停 (`0`); 采集 (`1`) |  |  |
| 合成样本故障 (`SIM:FAULT`) | 正常 (`normal`); 冻结 (`freeze`); 畸形 (`malformed`); 断连 (`disconnect`) |  | 冻结保持样本并最终老化为STALE；畸形使无效；断连还停止输出。恢复正常不会重新使能输出。 |
| 明确使能输出 (`ENABLE`) | 0 … 1 |  |  |
| STOP并禁用输出 (`STOP`) | 0 … 1 |  |  |

### 这些数值表示什么

| 读回值 | 单位 | 模型/公式 | 解释 | 证据类别 |
| --- | --- | --- | --- | --- |
| ADC 转换码 (`ADC:RAW`) | count | round(clamp(SIM:INPUT,0,255)) | 合成 8 位码，并非 ADC 实物测量。 | synthetic_sample |
| 归一化转换值 (`ADC:NORM`) | 1 | ADC:RAW/255；可另算电压=ADC:NORM×ADC:VREF | 派生无量纲样本；电压是计算值，不是另一 PV。 | synthetic_sample |
| 已接受 ADC 参考电压 (`ADC:VREF`) | V | 仅为配置值 | 接受的转换参考；修改它不会改变 RAW/NORM。 | accepted_configuration |
| 合成 LED 占空比 (`LED:DUTY:ACK`) | % | 使能时为 100×ADC:NORM，否则为 0 | 模拟驱动确认，并非观察的光输出。 | accepted_command |
| 输出许可确认 (`ENABLED`) |  | 明确 ENABLE→1；STOP→0 | 模拟器接受的许可，并非电气通电观察。 | accepted_command |
| 采样质量 (`QUALITY`) |  | 正常→GOOD；冻结并超过时限→STALE；畸形→INVALID；断连→DISCONNECTED | 合成新鲜度与故障状态；不能认证硬件。 | synthetic_sample |

### 看不到预期结果时

先检查已连接、数据新鲜。确认 **Load example** 之后又点了 **Apply example**，需要时已使能输出。阅读界面失败信息；请求值与 ACK 是两个概念。STOP 或重启后必须重新明确使能。改变实验前先保存失败证据，不要把其他案例或运行的 PASS 当成本次结果。

以上判据是自主编写的合成模型预期行为。ACK 是模拟驱动确认，不是独立实物测量。本页不提供已核实的实物接线、引脚分配、模块身份或 WAGO 寄存器表；连接真实设备前必须另行核实。

[返回学习路线](<../../site/more-examples_zh.html>) · [早期完整案例参考](<../../site/lesson-15_zh.html>) · [可编辑路线源码](<../../docs/content/MORE_EXAMPLES_ZH.md>)

B3 · SPI MCP3008 + GPIO

### 学习目标

绘出电位器三端、滑动端及参考供电。

### 原理与计算示例

电位器形成可调分压器。在 ADC 高阻输入条件下，滑端电压理想地随位置变化。把 ADC 归一值映射为 LED 占空比是教学传递函数；负载、阻值曲线与端点电阻可能导致实物非线性。

### 前提与器材

模拟只需要本版本和兼容 Python 环境，无需板卡或源笔记本。后续实物器材暂定为已识别的电位器模块、合适控制器或接口、已核实供电，以及所需驱动或电平转换。准确元件型号与额定值尚未核实。

### 来源与静态阅读

来源引用: `15.电位器传感器实验.ipynb`. 原始来源 SHA256:

`f1c3b3e3209c4ebca46ddffcbb22ba3ad4b2904aade8406ba4ad54164dbe6b01`

MCP3008 通道 0，打印归一化值乘 1000，GPIO17 PWMLED，0.5 s。

- 本次静态阅读未确认其他缺陷；不代表代码正确性认证。

### 连接与资源分配

实物接线草案  准确设备尚未核实. 这些值来自提供的源码，不是批准线表。必须按准确板卡核对 BCM 与物理针脚编号。在分配共享管脚、地址、功率和接口所有权之前，不能同时连接多个课程。

| 接口 | 来源引用 |
| --- | --- |
| 源码中的 BCM GPIO | 17 |
| 源码明确的 I²C 地址 | 未明确记录 |
| 源码中的 ADC 通道 | 0 |

确认模拟模块型号、供电/输出范围、ADC 参考及共享 SPI/片选；组合练习须分配通道，不能同时重复占用通道0。

### PV 参考 

SIM: `TRAIN:SIM:KIT:15:`  HW: `TRAIN:HW:KIT:15:`

公共设备、输出元数据和模拟控制见手册与 PV 搜索。下表为本案例目录中的通道。硬件命名空间为后续已核实后端预留。

| 后缀 | 类型 | 访问 | 单位 | 含义与限值 |
| --- | --- | --- | --- | --- |
| `ADC:RAW` | integer | ro | count | sample |
| `ADC:NORM` | float | ro | 1 | sample |
| `ADC:VREF` | float | rw | V | configured parameter 0.1 .. 5 |
| `LED:DUTY:ACK` | float | ro | % | driver ack |

### 模拟操作

1. 运行 `doctor`，校验 `examples/sim.json`，再执行 `python -m epics_lab run --desktop`。
2. 选择案例 15，确认 SIM 模式、连接、质量及最后有效样本的年龄。
3. 观察基线。输入课程使用合成输入或按键控制；输出课程先明确使能，再修改允许范围内请求并比较确认。类型与限值见表。
4. 按下表练习正常场景。通过 `record` 或桌面操作保存，使用 `report` 重新打开，检查配置、质量、样本与输出位置。
5. 恢复 normal 故障状态，输出课程请求 STOP，停止记录并关闭本实例拥有的模拟器。

### 故障练习与结束清理

使用 `SIM:FAULT` 选择 `freeze`、`disconnect`、`malformed`，之后恢复 `normal`。冻结保留最后成功时间戳，超过配置阈值后陈旧；失联必须显示失联质量。无效值应被拒绝，不能把旧确认当作新接受。`SIM:DELAY` 用于有界延迟。输出在重连后需要明确重新使能。这里的场景是待执行程序，不是已有通过证书。

| 场景 | 步骤 |
| --- | --- |
| normal | 单调旋转及 LED 占空比 |
| invalid | 注入滑动端断开、两端极值及无效参考电压。 |
| stale | 冻结成功采样；超过配置时限后 QUALITY 为 STALE，时间戳不再推进。 |
| disconnect | 注入适配器失联；标记 DISCONNECTED，不再发布新的有效采样，再验证有限重试及重连。 |
| limits | 按拟定 PV 边界校验输入；启用实物后端前，依据准确模块型号批准电气及工作限值。 |
| stop | STOP 请求本课的非激活状态；模拟验证确认时限，实物阶段观察输出。重连或重启后必须明确重新使能。 |

### 验收记录

分别记录模拟输入、预期值和观察值，IOC 读写监视与时间戳，界面任务、保存和重开，双语内容和每种格式渲染。链接实际验证文件，未执行项目标为未测试。

实物记录仍未完成。填写准确设备和固件、已批准线表、供电、操作者和日期、参考仪器、容差、实测结果与证据路径。测量端点及中间电压，观察单调性。

### 可编辑实物接线记录——草案

下表仅转录源码观察，不能批准任何接线。实物使用前逐项填写目标端子、物理针脚、方向、电压域、供电/地、驱动级、总线所有权、参考图与核实人员。这里不推断电源与接地。

| 源码观察 | 准确目标端子 | 编号体系 | 方向/电平 | 核实证据 |
| --- | --- | --- | --- | --- |
| BCM 17 | 未核实——填写准确设备 | BCM；物理针脚未核实 | 未核实——填写准确设备 | 未核实——填写准确设备 |
| ADC channel 0 | 未核实——填写准确设备 | 仅源码通道 | 未核实——填写准确设备 | 未核实——填写准确设备 |

### 来源与更新记录

手册 ID：`kit-15`。来源哈希随本 ID 保存在[目录](<../CATALOGUE.json>)。修改下列已维护来源或代码元数据后重建；不能通过修改生成手册来改变设备行为。

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 24. 套件案例 16：模拟霍尔传感器 {#manual-kit-16}

手册版本 2026-10-25.1。本手册用于模拟学习与参考。实际 IOC/客户端检查、文档页面检查与实物调试各自保留独立证据，请查阅当前交接和验证记录。合成模型观察与 ACK 不是独立实物测量。

比较霍尔相对区间

### 做完一个完整实验

1. 在本版本目录打开 **Start_Kit_Examples.command**。在课程选择框选 **案例 16**，点击 **Start simulation**，等到 **SIM** 数据已连接且新鲜。
2. 在示例选择框选一个有名称的示例。点击 **Load example**：只填入有名称的控件，不发送设备请求。
3. 如果本页说明示例需要使能输出，点击 **Enable outputs**。载入示例不会自动使能。
4. 点击一次 **Apply example**。程序发送下面列出的有界步骤，等待预期观察，并按模型判据显示 **PASS** 或 **FAIL**。运行时观察数值；界面显示可能四舍五入，自动检查则使用下表的精确容差。如果步骤列出 STOP，程序会在结束前自动发送 STOP。也可改一个有名称的输入框，再点击相邻的 **Apply**，完成你自己的单项实验。
5. 点击 **Save selected lesson**，再点击 **Open saved result**。桌面在 `outputs/example-16-YYYYMMDD-HHMMSS-microseconds/` 下显示真实的完整结果目录。在 `report.html` 找到本案例、读回值与质量。卡片显示最后值和 **Recorded range（记录范围）**；步骤以 STOP 结束时，最后的输出 ACK 可能为零。通过 **Scalar CSV** 链接（`scalars.csv`）查找先前各步数值，通过目录中的 `commands.jsonl` 查看请求，并记下完整目录。保存报错不代表已有结果。
6. 点击 **STOP**，有相应状态时等到输出已禁用、停止已确认；再点击 **Stop simulation**。重新打开已保存结果。打开 HTML 报告不会发送设备请求。

网页用于阅读，链接不会启动桌面或发送控制。这里仅使用本机模拟器，无需板卡或接线。

### 精确示例与观察结果


**输出使能：本示例无需使能。**

#### 比较霍尔相对区间

| 步骤 | Apply example 发出的请求 | 预期软件观察 |
| --- | --- | --- |
| 1 | 霍尔中性区半宽 (`HYSTERESIS`) → `5`; 霍尔模拟码 (`SIM:INPUT`) → `128` | 约 0.5 s 后：霍尔相对区间 (`POLE:RELATIVE`) = `0`. 设五码中性半宽及中点输入128。 |
| 2 | 霍尔模拟码 (`SIM:INPUT`) → `200` | 约 0.5 s 后：霍尔相对区间 (`POLE:RELATIVE`) = `1`. 输入200，得到相对区间1。 |
| 3 | 霍尔模拟码 (`SIM:INPUT`) → `60` | 约 0.5 s 后：霍尔相对区间 (`POLE:RELATIVE`) = `2`. 输入60，得到相对区间2。 |
| 4 | 霍尔模拟码 (`SIM:INPUT`) → `128` | 约 0.5 s 后：霍尔相对区间 (`POLE:RELATIVE`) = `0`. 恢复中性128。 |


### 下次可自行修改的控件

| 控件 | 允许范围/选项 | 单位 | 含义 |
| --- | --- | --- | --- |
| 霍尔模拟码 (`SIM:INPUT`) | 0 … 255 | 8-bit code | 合成 0..255 转换码，不是电压或经标定的物理量。 RAW 四舍五入并裁剪；有数字伴随通道时，任何正输入都令其为 1，并非模拟阈值判断。 |
| ADC 参考电压 (`ADC:VREF`) | 0.1 … 5 | V | 计算电压 = ADC:NORM × VREF；未发布电压 PV，VREF 不改变 RAW/NORM。 |
| 霍尔中性区半宽 (`HYSTERESIS`) | 0 … 127 | count | 模型在高于 127.5+半宽时报 1、低于 127.5-半宽时报 2，否则为 0；不保持滞后状态。 |
| 采样间隔 (`SAMPLE:PERIOD`) | 0.05 … 10 | s | 示例假定0.2秒采样；有效采样不快于此间隔。 |
| 采集请求 (`ACQ:ENABLE`) | 暂停 (`0`); 采集 (`1`) |  |  |
| 合成样本故障 (`SIM:FAULT`) | 正常 (`normal`); 冻结 (`freeze`); 畸形 (`malformed`); 断连 (`disconnect`) |  | 冻结保持样本并最终老化为STALE；畸形使无效；断连还停止输出。恢复正常不会重新使能输出。 |

### 这些数值表示什么

| 读回值 | 单位 | 模型/公式 | 解释 | 证据类别 |
| --- | --- | --- | --- | --- |
| ADC 转换码 (`ADC:RAW`) | count | round(clamp(SIM:INPUT,0,255)) | 合成 8 位码，并非 ADC 实物测量。 | synthetic_sample |
| 归一化转换值 (`ADC:NORM`) | 1 | ADC:RAW/255；可另算电压=ADC:NORM×ADC:VREF | 派生无量纲样本；电压是计算值，不是另一 PV。 | synthetic_sample |
| 霍尔相对区间 (`POLE:RELATIVE`) |  | raw>127.5+半宽→1；raw<127.5-半宽→2；否则0 | 中性区教学码，不是经标定的磁极或磁场强度。 | synthetic_sample |
| 采样质量 (`QUALITY`) |  | 正常→GOOD；冻结并超过时限→STALE；畸形→INVALID；断连→DISCONNECTED | 合成新鲜度与故障状态；不能认证硬件。 | synthetic_sample |

### 看不到预期结果时

先检查已连接、数据新鲜。确认 **Load example** 之后又点了 **Apply example**，需要时已使能输出。阅读界面失败信息；请求值与 ACK 是两个概念。STOP 或重启后必须重新明确使能。改变实验前先保存失败证据，不要把其他案例或运行的 PASS 当成本次结果。

以上判据是自主编写的合成模型预期行为。ACK 是模拟驱动确认，不是独立实物测量。本页不提供已核实的实物接线、引脚分配、模块身份或 WAGO 寄存器表；连接真实设备前必须另行核实。

[返回学习路线](<../../site/more-examples_zh.html>) · [早期完整案例参考](<../../site/lesson-16_zh.html>) · [可编辑路线源码](<../../docs/content/MORE_EXAMPLES_ZH.md>)

B3 · SPI MCP3008

### 学习目标

说明中点偏移、迟滞及原始码为何不是磁场单位。

### 原理与计算示例

线性霍尔传感器具有基线输出，并随磁场极性与强度偏移。设置中性区和滞回可避免阈值抖动。本课仅表示相对磁极响应；特斯拉或高斯单位需要准确灵敏度、供电关系与校准。

### 前提与器材

模拟只需要本版本和兼容 Python 环境，无需板卡或源笔记本。后续实物器材暂定为已识别的模拟霍尔传感器模块、合适控制器或接口、已核实供电，以及所需驱动或电平转换。准确元件型号与额定值尚未核实。

### 来源与静态阅读

来源引用: `16.模拟霍尔传感器实验.ipynb`. 原始来源 SHA256:

`e6075d2aa755c5054864b1ca34bf26dc53dd8046c2b7dbcd92ef2c3c862cdf31`

MCP3008 通道 0，缩放 0..255；源中性判断为 129..137，另用 <128 或 >138 判态。

- 恰为128/138时 makerobo_tmp 可未赋值；destroy() 未定义，磁极注释/标签不一致。

### 连接与资源分配

实物接线草案  准确设备尚未核实. 这些值来自提供的源码，不是批准线表。必须按准确板卡核对 BCM 与物理针脚编号。在分配共享管脚、地址、功率和接口所有权之前，不能同时连接多个课程。

| 接口 | 来源引用 |
| --- | --- |
| 源码中的 BCM GPIO | 未明确记录 |
| 源码明确的 I²C 地址 | 未明确记录 |
| 源码中的 ADC 通道 | 0 |

确认模拟模块型号、供电/输出范围、ADC 参考及共享 SPI/片选；组合练习须分配通道，不能同时重复占用通道0。

### PV 参考 

SIM: `TRAIN:SIM:KIT:16:`  HW: `TRAIN:HW:KIT:16:`

公共设备、输出元数据和模拟控制见手册与 PV 搜索。下表为本案例目录中的通道。硬件命名空间为后续已核实后端预留。

| 后缀 | 类型 | 访问 | 单位 | 含义与限值 |
| --- | --- | --- | --- | --- |
| `ADC:RAW` | integer | ro | count | sample |
| `ADC:NORM` | float | ro | 1 | sample |
| `ADC:VREF` | float | rw | V | configured parameter 0.1 .. 5 |
| `POLE:RELATIVE` | enum | ro |  | sample |
| `HYSTERESIS` | float | rw | count | configured parameter 0 .. 127 |

### 模拟操作

1. 运行 `doctor`，校验 `examples/sim.json`，再执行 `python -m epics_lab run --desktop`。
2. 选择案例 16，确认 SIM 模式、连接、质量及最后有效样本的年龄。
3. 观察基线。输入课程使用合成输入或按键控制；输出课程先明确使能，再修改允许范围内请求并比较确认。类型与限值见表。
4. 按下表练习正常场景。通过 `record` 或桌面操作保存，使用 `report` 重新打开，检查配置、质量、样本与输出位置。
5. 恢复 normal 故障状态，输出课程请求 STOP，停止记录并关闭本实例拥有的模拟器。

### 故障练习与结束清理

使用 `SIM:FAULT` 选择 `freeze`、`disconnect`、`malformed`，之后恢复 `normal`。冻结保留最后成功时间戳，超过配置阈值后陈旧；失联必须显示失联质量。无效值应被拒绝，不能把旧确认当作新接受。`SIM:DELAY` 用于有界延迟。输出在重连后需要明确重新使能。这里的场景是待执行程序，不是已有通过证书。

| 场景 | 步骤 |
| --- | --- |
| normal | 无磁及相反磁体姿态 |
| invalid | 测试 127、128、129、137、138、139 及迟滞。 |
| stale | 冻结成功采样；超过配置时限后 QUALITY 为 STALE，时间戳不再推进。 |
| disconnect | 注入适配器失联；标记 DISCONNECTED，不再发布新的有效采样，再验证有限重试及重连。 |
| limits | 拒绝无效采样参数；本案例仅采集，无执行器限值测试。 |
| stop | 本课无执行器；暂停采集须标记 PAUSED，并保留最后有效采样时间戳。 |

### 验收记录

分别记录模拟输入、预期值和观察值，IOC 读写监视与时间戳，界面任务、保存和重开，双语内容和每种格式渲染。链接实际验证文件，未执行项目标为未测试。

实物记录仍未完成。填写准确设备和固件、已批准线表、供电、操作者和日期、参考仪器、容差、实测结果与证据路径。使用标定磁体姿态观察极性，未校准前标注相对量。

### 可编辑实物接线记录——草案

下表仅转录源码观察，不能批准任何接线。实物使用前逐项填写目标端子、物理针脚、方向、电压域、供电/地、驱动级、总线所有权、参考图与核实人员。这里不推断电源与接地。

| 源码观察 | 准确目标端子 | 编号体系 | 方向/电平 | 核实证据 |
| --- | --- | --- | --- | --- |
| ADC channel 0 | 未核实——填写准确设备 | 仅源码通道 | 未核实——填写准确设备 | 未核实——填写准确设备 |

### 来源与更新记录

手册 ID：`kit-16`。来源哈希随本 ID 保存在[目录](<../CATALOGUE.json>)。修改下列已维护来源或代码元数据后重建；不能通过修改生成手册来改变设备行为。

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 25. 套件案例 17：模拟温度/热敏电阻 {#manual-kit-17}

手册版本 2026-10-25.1。本手册用于模拟学习与参考。实际 IOC/客户端检查、文档页面检查与实物调试各自保留独立证据，请查阅当前交接和验证记录。合成模型观察与 ACK 不是独立实物测量。

计算温度并识别无效端点

### 做完一个完整实验

1. 在本版本目录打开 **Start_Kit_Examples.command**。在课程选择框选 **案例 17**，点击 **Start simulation**，等到 **SIM** 数据已连接且新鲜。
2. 在示例选择框选一个有名称的示例。点击 **Load example**：只填入有名称的控件，不发送设备请求。
3. 如果本页说明示例需要使能输出，点击 **Enable outputs**。载入示例不会自动使能。
4. 点击一次 **Apply example**。程序发送下面列出的有界步骤，等待预期观察，并按模型判据显示 **PASS** 或 **FAIL**。运行时观察数值；界面显示可能四舍五入，自动检查则使用下表的精确容差。如果步骤列出 STOP，程序会在结束前自动发送 STOP。也可改一个有名称的输入框，再点击相邻的 **Apply**，完成你自己的单项实验。
5. 点击 **Save selected lesson**，再点击 **Open saved result**。桌面在 `outputs/example-17-YYYYMMDD-HHMMSS-microseconds/` 下显示真实的完整结果目录。在 `report.html` 找到本案例、读回值与质量。卡片显示最后值和 **Recorded range（记录范围）**；步骤以 STOP 结束时，最后的输出 ACK 可能为零。通过 **Scalar CSV** 链接（`scalars.csv`）查找先前各步数值，通过目录中的 `commands.jsonl` 查看请求，并记下完整目录。保存报错不代表已有结果。
6. 点击 **STOP**，有相应状态时等到输出已禁用、停止已确认；再点击 **Stop simulation**。重新打开已保存结果。打开 HTML 报告不会发送设备请求。

网页用于阅读，链接不会启动桌面或发送控制。这里仅使用本机模拟器，无需板卡或接线。

### 精确示例与观察结果


**输出使能：本示例无需使能。**

#### 计算温度并识别无效端点

| 步骤 | Apply example 发出的请求 | 预期软件观察 |
| --- | --- | --- |
| 1 | 热敏电阻 beta (`THERMISTOR:BETA`) → `3950`; 热敏电阻参考温度 (`THERMISTOR:T0`) → `25`; 热敏电阻分压码 (`SIM:INPUT`) → `128` | 约 0.5 s 后：合成温度 (`TEMP`) ≈ `25` ± 0.2; 采样质量 (`QUALITY`) = `GOOD`. 输入中点128，beta3950 K、参考25°C；结果接近25°C。 |
| 2 | 热敏电阻分压码 (`SIM:INPUT`) → `0` | 约 0.5 s 后：采样质量 (`QUALITY`) = `INVALID`. 输入端点0；温度转换无效。 |
| 3 | 热敏电阻分压码 (`SIM:INPUT`) → `128` | 约 0.5 s 后：采样质量 (`QUALITY`) = `GOOD`. 恢复128，得到有效推算温度。 |


### 下次可自行修改的控件

| 控件 | 允许范围/选项 | 单位 | 含义 |
| --- | --- | --- | --- |
| 热敏电阻分压码 (`SIM:INPUT`) | 0 … 255 | 8-bit code | 合成 0..255 转换码，不是电压或经标定的物理量。 RAW 四舍五入并裁剪；有数字伴随通道时，任何正输入都令其为 1，并非模拟阈值判断。 0 和 255 是无效热敏端点；温度实验请用 1..254。 |
| ADC 参考电压 (`ADC:VREF`) | 0.1 … 5 | V | 计算电压 = ADC:NORM × VREF；未发布电压 PV，VREF 不改变 RAW/NORM。 |
| 热敏电阻 beta (`THERMISTOR:BETA`) | 100 … 10000 | K |  |
| 热敏电阻标称阻值 (`THERMISTOR:R0`) | 1 … 1000000 | ohm | 接受的参考设置；在模型分压比公式中约去。 |
| 热敏电阻参考温度 (`THERMISTOR:T0`) | -100 … 200 | degC |  |
| 采样间隔 (`SAMPLE:PERIOD`) | 0.05 … 10 | s | 示例假定0.2秒采样；有效采样不快于此间隔。 |
| 采集请求 (`ACQ:ENABLE`) | 暂停 (`0`); 采集 (`1`) |  |  |
| 合成样本故障 (`SIM:FAULT`) | 正常 (`normal`); 冻结 (`freeze`); 畸形 (`malformed`); 断连 (`disconnect`) |  | 冻结保持样本并最终老化为STALE；畸形使无效；断连还停止输出。恢复正常不会重新使能输出。 |

### 这些数值表示什么

| 读回值 | 单位 | 模型/公式 | 解释 | 证据类别 |
| --- | --- | --- | --- | --- |
| ADC 转换码 (`ADC:RAW`) | count | round(clamp(SIM:INPUT,0,255)) | 合成 8 位码，并非 ADC 实物测量。 | synthetic_sample |
| 归一化转换值 (`ADC:NORM`) | 1 | ADC:RAW/255；可另算电压=ADC:NORM×ADC:VREF | 派生无量纲样本；电压是计算值，不是另一 PV。 | synthetic_sample |
| 合成温度 (`TEMP`) | degC | n=RAW/255；TEMP=1/[1/(T0+273.15)+ln(n/(1-n))/BETA]-273.15；RAW0/255无效 | 合成样本或模型热敏推算温度，并非经标定探头读数。 | synthetic_sample |
| 热敏数字伴随值 (`THERMISTOR:DIGITAL`) |  | 强制输入>0→1；输入=0→0；可用时应用边沿间隔；PIR预热期间抑制 | 具有教学极性约定的合成电平，并非独立观察的传感器反馈。 | synthetic_sample |
| 采样质量 (`QUALITY`) |  | 正常→GOOD；冻结并超过时限→STALE；畸形→INVALID；断连→DISCONNECTED | 合成新鲜度与故障状态；不能认证硬件。 | synthetic_sample |

### 看不到预期结果时

先检查已连接、数据新鲜。确认 **Load example** 之后又点了 **Apply example**，需要时已使能输出。阅读界面失败信息；请求值与 ACK 是两个概念。STOP 或重启后必须重新明确使能。改变实验前先保存失败证据，不要把其他案例或运行的 PASS 当成本次结果。

以上判据是自主编写的合成模型预期行为。ACK 是模拟驱动确认，不是独立实物测量。本页不提供已核实的实物接线、引脚分配、模块身份或 WAGO 寄存器表；连接真实设备前必须另行核实。

[返回学习路线](<../../site/more-examples_zh.html>) · [早期完整案例参考](<../../site/lesson-17_zh.html>) · [可编辑路线源码](<../../docs/content/MORE_EXAMPLES_ZH.md>)

B3 · SPI MCP3008 + GPIO

### 学习目标

展示分压方向、方程、常数及不确定度，比较器单独说明。

### 原理与计算示例

热敏电阻分压器把电阻转换成电压。核实分压拓扑后可使用 beta 模型：1/T = 1/T0 + ln(R/R0)/B，温度采用开尔文。导致零或无穷电阻的端点码应判无效。报告实测摄氏温度前必须确定 R0、T0、B、分压方向与自热。

### 前提与器材

模拟只需要本版本和兼容 Python 环境，无需板卡或源笔记本。后续实物器材暂定为已识别的模拟温度/热敏电阻模块、合适控制器或接口、已核实供电，以及所需驱动或电平转换。准确元件型号与额定值尚未核实。

### 来源与静态阅读

来源引用: `17.模拟温度传感器实验.ipynb`. 原始来源 SHA256:

`32980aca4ac0e8014260a337f2eae5ba3b0f5ca4f73e4acdc06c0a9b543e05a9`

MCP3008 通道 0 加 DO17；源假设 3.3 V、10 kΩ、beta3950、参考 25°C，0.2 s。

- ADC 端点会导致除法/对数奇点，源常数及分压方向需实物核对。

### 连接与资源分配

实物接线草案  准确设备尚未核实. 这些值来自提供的源码，不是批准线表。必须按准确板卡核对 BCM 与物理针脚编号。在分配共享管脚、地址、功率和接口所有权之前，不能同时连接多个课程。

| 接口 | 来源引用 |
| --- | --- |
| 源码中的 BCM GPIO | 17 |
| 源码明确的 I²C 地址 | 未明确记录 |
| 源码中的 ADC 通道 | 0 |

确认模拟模块型号、供电/输出范围、ADC 参考及共享 SPI/片选；组合练习须分配通道，不能同时重复占用通道0。

### PV 参考 

SIM: `TRAIN:SIM:KIT:17:`  HW: `TRAIN:HW:KIT:17:`

公共设备、输出元数据和模拟控制见手册与 PV 搜索。下表为本案例目录中的通道。硬件命名空间为后续已核实后端预留。

| 后缀 | 类型 | 访问 | 单位 | 含义与限值 |
| --- | --- | --- | --- | --- |
| `ADC:RAW` | integer | ro | count | sample |
| `ADC:NORM` | float | ro | 1 | sample |
| `ADC:VREF` | float | rw | V | configured parameter 0.1 .. 5 |
| `THERMISTOR:DIGITAL` | enum | ro |  | sample |
| `TEMP` | float | ro | degC | sample |
| `THERMISTOR:BETA` | float | rw | K | configured parameter 100 .. 10000 |
| `THERMISTOR:R0` | float | rw | ohm | configured parameter 1 .. 1000000 |
| `THERMISTOR:T0` | float | rw | degC | configured parameter -100 .. 200 |

### 模拟操作

1. 运行 `doctor`，校验 `examples/sim.json`，再执行 `python -m epics_lab run --desktop`。
2. 选择案例 17，确认 SIM 模式、连接、质量及最后有效样本的年龄。
3. 观察基线。输入课程使用合成输入或按键控制；输出课程先明确使能，再修改允许范围内请求并比较确认。类型与限值见表。
4. 按下表练习正常场景。通过 `record` 或桌面操作保存，使用 `report` 重新打开，检查配置、质量、样本与输出位置。
5. 恢复 normal 故障状态，输出课程请求 STOP，停止记录并关闭本实例拥有的模拟器。

### 故障练习与结束清理

使用 `SIM:FAULT` 选择 `freeze`、`disconnect`、`malformed`，之后恢复 `normal`。冻结保留最后成功时间戳，超过配置阈值后陈旧；失联必须显示失联质量。无效值应被拒绝，不能把旧确认当作新接受。`SIM:DELAY` 用于有界延迟。输出在重连后需要明确重新使能。这里的场景是待执行程序，不是已有通过证书。

| 场景 | 步骤 |
| --- | --- |
| normal | 已知分压电阻对应温度 |
| invalid | 对 ADC0/1、无效 beta、缺少校准进行对数/除法前校验。 |
| stale | 冻结成功采样；超过配置时限后 QUALITY 为 STALE，时间戳不再推进。 |
| disconnect | 注入适配器失联；标记 DISCONNECTED，不再发布新的有效采样，再验证有限重试及重连。 |
| limits | 拒绝无效采样参数；本案例仅采集，无执行器限值测试。 |
| stop | 本课无执行器；暂停采集须标记 PAUSED，并保留最后有效采样时间戳。 |

### 验收记录

分别记录模拟输入、预期值和观察值，IOC 读写监视与时间戳，界面任务、保存和重开，双语内容和每种格式渲染。链接实际验证文件，未执行项目标为未测试。

实物记录仍未完成。填写准确设备和固件、已批准线表、供电、操作者和日期、参考仪器、容差、实测结果与证据路径。在若干稳定条件下与参考温度计对比，使用事先批准容差。

### 可编辑实物接线记录——草案

下表仅转录源码观察，不能批准任何接线。实物使用前逐项填写目标端子、物理针脚、方向、电压域、供电/地、驱动级、总线所有权、参考图与核实人员。这里不推断电源与接地。

| 源码观察 | 准确目标端子 | 编号体系 | 方向/电平 | 核实证据 |
| --- | --- | --- | --- | --- |
| BCM 17 | 未核实——填写准确设备 | BCM；物理针脚未核实 | 未核实——填写准确设备 | 未核实——填写准确设备 |
| ADC channel 0 | 未核实——填写准确设备 | 仅源码通道 | 未核实——填写准确设备 | 未核实——填写准确设备 |

### 来源与更新记录

手册 ID：`kit-17`。来源哈希随本 ID 保存在[目录](<../CATALOGUE.json>)。修改下列已维护来源或代码元数据后重建；不能通过修改生成手册来改变设备行为。

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 26. 套件案例 18：声音传感器 {#manual-kit-18}

手册版本 2026-10-25.1。本手册用于模拟学习与参考。实际 IOC/客户端检查、文档页面检查与实物调试各自保留独立证据，请查阅当前交接和验证记录。合成模型观察与 ACK 不是独立实物测量。

跨越合成声音阈值

### 做完一个完整实验

1. 在本版本目录打开 **Start_Kit_Examples.command**。在课程选择框选 **案例 18**，点击 **Start simulation**，等到 **SIM** 数据已连接且新鲜。
2. 在示例选择框选一个有名称的示例。点击 **Load example**：只填入有名称的控件，不发送设备请求。
3. 如果本页说明示例需要使能输出，点击 **Enable outputs**。载入示例不会自动使能。
4. 点击一次 **Apply example**。程序发送下面列出的有界步骤，等待预期观察，并按模型判据显示 **PASS** 或 **FAIL**。运行时观察数值；界面显示可能四舍五入，自动检查则使用下表的精确容差。如果步骤列出 STOP，程序会在结束前自动发送 STOP。也可改一个有名称的输入框，再点击相邻的 **Apply**，完成你自己的单项实验。
5. 点击 **Save selected lesson**，再点击 **Open saved result**。桌面在 `outputs/example-18-YYYYMMDD-HHMMSS-microseconds/` 下显示真实的完整结果目录。在 `report.html` 找到本案例、读回值与质量。卡片显示最后值和 **Recorded range（记录范围）**；步骤以 STOP 结束时，最后的输出 ACK 可能为零。通过 **Scalar CSV** 链接（`scalars.csv`）查找先前各步数值，通过目录中的 `commands.jsonl` 查看请求，并记下完整目录。保存报错不代表已有结果。
6. 点击 **STOP**，有相应状态时等到输出已禁用、停止已确认；再点击 **Stop simulation**。重新打开已保存结果。打开 HTML 报告不会发送设备请求。

网页用于阅读，链接不会启动桌面或发送控制。这里仅使用本机模拟器，无需板卡或接线。

### 精确示例与观察结果


**输出使能：本示例无需使能。**

#### 跨越合成声音阈值

| 步骤 | Apply example 发出的请求 | 预期软件观察 |
| --- | --- | --- |
| 1 | 声音事件阈值 (`THRESHOLD`) → `180`; 声音包络码 (`SIM:INPUT`) → `60` | 约 0.5 s 后：ADC 转换码 (`ADC:RAW`) = `60`. 设阈值180及低码60。 |
| 2 | 声音包络码 (`SIM:INPUT`) → `220` | 约 0.8 s 后：已接受事件计数 (`EVENT:COUNT`) ≥ `1`. 保持220至少0.8秒；合成事件计数增加。 |
| 3 | 声音包络码 (`SIM:INPUT`) → `60` | 约 0.5 s 后：ADC 转换码 (`ADC:RAW`) = `60`; 已接受事件计数 (`EVENT:COUNT`) ≥ `1`. 恢复60；事件计数保留。 |


### 下次可自行修改的控件

| 控件 | 允许范围/选项 | 单位 | 含义 |
| --- | --- | --- | --- |
| 声音包络码 (`SIM:INPUT`) | 0 … 255 | 8-bit code | 合成 0..255 转换码，不是电压或经标定的物理量。 RAW 四舍五入并裁剪；有数字伴随通道时，任何正输入都令其为 1，并非模拟阈值判断。 |
| ADC 参考电压 (`ADC:VREF`) | 0.1 … 5 | V | 计算电压 = ADC:NORM × VREF；未发布电压 PV，VREF 不改变 RAW/NORM。 |
| 声音事件阈值 (`THRESHOLD`) | 0 … 255 | count | RAW 必须大于此值；持续高输入每超过 0.5 s 最多增计一次，并非声学校准。 |
| 采样间隔 (`SAMPLE:PERIOD`) | 0.05 … 10 | s | 示例假定0.2秒采样；有效采样不快于此间隔。 |
| 采集请求 (`ACQ:ENABLE`) | 暂停 (`0`); 采集 (`1`) |  |  |
| 合成样本故障 (`SIM:FAULT`) | 正常 (`normal`); 冻结 (`freeze`); 畸形 (`malformed`); 断连 (`disconnect`) |  | 冻结保持样本并最终老化为STALE；畸形使无效；断连还停止输出。恢复正常不会重新使能输出。 |

### 这些数值表示什么

| 读回值 | 单位 | 模型/公式 | 解释 | 证据类别 |
| --- | --- | --- | --- | --- |
| ADC 转换码 (`ADC:RAW`) | count | round(clamp(SIM:INPUT,0,255)) | 合成 8 位码，并非 ADC 实物测量。 | synthetic_sample |
| 归一化转换值 (`ADC:NORM`) | 1 | ADC:RAW/255；可另算电压=ADC:NORM×ADC:VREF | 派生无量纲样本；电压是计算值，不是另一 PV。 | synthetic_sample |
| 已接受事件计数 (`EVENT:COUNT`) | count | 有效未激活→激活边沿 +1；声音案例在 RAW>THRESHOLD 且间隔>0.5 s 时增加 | 合成事件，并非独立观察的物理脉冲；STOP 不清零此计数。 | synthetic_sample |
| 采样质量 (`QUALITY`) |  | 正常→GOOD；冻结并超过时限→STALE；畸形→INVALID；断连→DISCONNECTED | 合成新鲜度与故障状态；不能认证硬件。 | synthetic_sample |

### 看不到预期结果时

先检查已连接、数据新鲜。确认 **Load example** 之后又点了 **Apply example**，需要时已使能输出。阅读界面失败信息；请求值与 ACK 是两个概念。STOP 或重启后必须重新明确使能。改变实验前先保存失败证据，不要把其他案例或运行的 PASS 当成本次结果。

以上判据是自主编写的合成模型预期行为。ACK 是模拟驱动确认，不是独立实物测量。本页不提供已核实的实物接线、引脚分配、模块身份或 WAGO 寄存器表；连接真实设备前必须另行核实。

[返回学习路线](<../../site/more-examples_zh.html>) · [早期完整案例参考](<../../site/lesson-18_zh.html>) · [可编辑路线源码](<../../docs/content/MORE_EXAMPLES_ZH.md>)

B4 · SPI MCP3008

### 学习目标

区分模拟包络/幅值、事件计数和声压。

### 原理与计算示例

声音教学模块输出由麦克风产生的电压。阈值跳变可用于练习事件检测。缺少麦克风灵敏度、带宽与均方根处理的校准时，ADC 码不能写成分贝或声压级。

### 前提与器材

模拟只需要本版本和兼容 Python 环境，无需板卡或源笔记本。后续实物器材暂定为已识别的声音传感器模块、合适控制器或接口、已核实供电，以及所需驱动或电平转换。准确元件型号与额定值尚未核实。

### 来源与静态阅读

来源引用: `18.声音传感器模块实验.ipynb`. 原始来源 SHA256:

`5f73e49e3591c53be1428411de4fdb2e177cea738af81ec900dea5684d2cfd44`

MCP3008 通道 0 缩放至 0..255；源对非零且 <100 的采样计数，仅在非零时休眠。

- 低于阈值按采样计数而非事件边沿；零输入不休眠，注释80与代码100阈值不一致。

### 连接与资源分配

实物接线草案  准确设备尚未核实. 这些值来自提供的源码，不是批准线表。必须按准确板卡核对 BCM 与物理针脚编号。在分配共享管脚、地址、功率和接口所有权之前，不能同时连接多个课程。

| 接口 | 来源引用 |
| --- | --- |
| 源码中的 BCM GPIO | 未明确记录 |
| 源码明确的 I²C 地址 | 未明确记录 |
| 源码中的 ADC 通道 | 0 |

确认模拟模块型号、供电/输出范围、ADC 参考及共享 SPI/片选；组合练习须分配通道，不能同时重复占用通道0。

### PV 参考 

SIM: `TRAIN:SIM:KIT:18:`  HW: `TRAIN:HW:KIT:18:`

公共设备、输出元数据和模拟控制见手册与 PV 搜索。下表为本案例目录中的通道。硬件命名空间为后续已核实后端预留。

| 后缀 | 类型 | 访问 | 单位 | 含义与限值 |
| --- | --- | --- | --- | --- |
| `ADC:RAW` | integer | ro | count | sample |
| `ADC:NORM` | float | ro | 1 | sample |
| `ADC:VREF` | float | rw | V | configured parameter 0.1 .. 5 |
| `EVENT:COUNT` | integer | ro | count | sample |
| `THRESHOLD` | float | rw | count | configured parameter 0 .. 255 |

### 模拟操作

1. 运行 `doctor`，校验 `examples/sim.json`，再执行 `python -m epics_lab run --desktop`。
2. 选择案例 18，确认 SIM 模式、连接、质量及最后有效样本的年龄。
3. 观察基线。输入课程使用合成输入或按键控制；输出课程先明确使能，再修改允许范围内请求并比较确认。类型与限值见表。
4. 按下表练习正常场景。通过 `record` 或桌面操作保存，使用 `report` 重新打开，检查配置、质量、样本与输出位置。
5. 恢复 normal 故障状态，输出课程请求 STOP，停止记录并关闭本实例拥有的模拟器。

### 故障练习与结束清理

使用 `SIM:FAULT` 选择 `freeze`、`disconnect`、`malformed`，之后恢复 `normal`。冻结保留最后成功时间戳，超过配置阈值后陈旧；失联必须显示失联质量。无效值应被拒绝，不能把旧确认当作新接受。`SIM:DELAY` 用于有界延迟。输出在重连后需要明确重新使能。这里的场景是待执行程序，不是已有通过证书。

| 场景 | 步骤 |
| --- | --- |
| normal | 基线、脉冲及持续信号 |
| invalid | 测试零输入采样频率限制及阈值穿越，防止每采样重复计事件。 |
| stale | 冻结成功采样；超过配置时限后 QUALITY 为 STALE，时间戳不再推进。 |
| disconnect | 注入适配器失联；标记 DISCONNECTED，不再发布新的有效采样，再验证有限重试及重连。 |
| limits | 拒绝无效采样参数；本案例仅采集，无执行器限值测试。 |
| stop | 本课无执行器；暂停采集须标记 PAUSED，并保留最后有效采样时间戳。 |

### 验收记录

分别记录模拟输入、预期值和观察值，IOC 读写监视与时间戳，界面任务、保存和重开，双语内容和每种格式渲染。链接实际验证文件，未执行项目标为未测试。

实物记录仍未完成。填写准确设备和固件、已批准线表、供电、操作者和日期、参考仪器、容差、实测结果与证据路径。对可重复声音观察响应，不声称校准 dB。

### 可编辑实物接线记录——草案

下表仅转录源码观察，不能批准任何接线。实物使用前逐项填写目标端子、物理针脚、方向、电压域、供电/地、驱动级、总线所有权、参考图与核实人员。这里不推断电源与接地。

| 源码观察 | 准确目标端子 | 编号体系 | 方向/电平 | 核实证据 |
| --- | --- | --- | --- | --- |
| ADC channel 0 | 未核实——填写准确设备 | 仅源码通道 | 未核实——填写准确设备 | 未核实——填写准确设备 |

### 来源与更新记录

手册 ID：`kit-18`。来源哈希随本 ID 保存在[目录](<../CATALOGUE.json>)。修改下列已维护来源或代码元数据后重建；不能通过修改生成手册来改变设备行为。

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 27. 套件案例 19：光敏传感器 {#manual-kit-19}

手册版本 2026-10-25.1。本手册用于模拟学习与参考。实际 IOC/客户端检查、文档页面检查与实物调试各自保留独立证据，请查阅当前交接和验证记录。合成模型观察与 ACK 不是独立实物测量。

比较两个光敏分压码

### 做完一个完整实验

1. 在本版本目录打开 **Start_Kit_Examples.command**。在课程选择框选 **案例 19**，点击 **Start simulation**，等到 **SIM** 数据已连接且新鲜。
2. 在示例选择框选一个有名称的示例。点击 **Load example**：只填入有名称的控件，不发送设备请求。
3. 如果本页说明示例需要使能输出，点击 **Enable outputs**。载入示例不会自动使能。
4. 点击一次 **Apply example**。程序发送下面列出的有界步骤，等待预期观察，并按模型判据显示 **PASS** 或 **FAIL**。运行时观察数值；界面显示可能四舍五入，自动检查则使用下表的精确容差。如果步骤列出 STOP，程序会在结束前自动发送 STOP。也可改一个有名称的输入框，再点击相邻的 **Apply**，完成你自己的单项实验。
5. 点击 **Save selected lesson**，再点击 **Open saved result**。桌面在 `outputs/example-19-YYYYMMDD-HHMMSS-microseconds/` 下显示真实的完整结果目录。在 `report.html` 找到本案例、读回值与质量。卡片显示最后值和 **Recorded range（记录范围）**；步骤以 STOP 结束时，最后的输出 ACK 可能为零。通过 **Scalar CSV** 链接（`scalars.csv`）查找先前各步数值，通过目录中的 `commands.jsonl` 查看请求，并记下完整目录。保存报错不代表已有结果。
6. 点击 **STOP**，有相应状态时等到输出已禁用、停止已确认；再点击 **Stop simulation**。重新打开已保存结果。打开 HTML 报告不会发送设备请求。

网页用于阅读，链接不会启动桌面或发送控制。这里仅使用本机模拟器，无需板卡或接线。

### 精确示例与观察结果


**输出使能：本示例无需使能。**

#### 比较两个光敏分压码

| 步骤 | Apply example 发出的请求 | 预期软件观察 |
| --- | --- | --- |
| 1 | 光敏分压码 (`SIM:INPUT`) → `64` | 约 0.5 s 后：ADC 转换码 (`ADC:RAW`) = `64`; 归一化转换值 (`ADC:NORM`) ≈ `0.25098039215686274` ± 1e-09. 应用码64；比较原始码、归一化值及可用时的LED值。 |
| 2 | 光敏分压码 (`SIM:INPUT`) → `192` | 约 0.5 s 后：ADC 转换码 (`ADC:RAW`) = `192`; 归一化转换值 (`ADC:NORM`) ≈ `0.7529411764705882` ± 1e-09. 应用码192；归一化值为192/255。 |
| 3 | 光敏分压码 (`SIM:INPUT`) → `128` | 约 0.5 s 后：ADC 转换码 (`ADC:RAW`) = `128`. 把测试输入恢复为128，保存两个平台。 |


### 下次可自行修改的控件

| 控件 | 允许范围/选项 | 单位 | 含义 |
| --- | --- | --- | --- |
| 光敏分压码 (`SIM:INPUT`) | 0 … 255 | 8-bit code | 合成 0..255 转换码，不是电压或经标定的物理量。 RAW 四舍五入并裁剪；有数字伴随通道时，任何正输入都令其为 1，并非模拟阈值判断。 |
| ADC 参考电压 (`ADC:VREF`) | 0.1 … 5 | V | 计算电压 = ADC:NORM × VREF；未发布电压 PV，VREF 不改变 RAW/NORM。 |
| 采样间隔 (`SAMPLE:PERIOD`) | 0.05 … 10 | s | 示例假定0.2秒采样；有效采样不快于此间隔。 |
| 采集请求 (`ACQ:ENABLE`) | 暂停 (`0`); 采集 (`1`) |  |  |
| 合成样本故障 (`SIM:FAULT`) | 正常 (`normal`); 冻结 (`freeze`); 畸形 (`malformed`); 断连 (`disconnect`) |  | 冻结保持样本并最终老化为STALE；畸形使无效；断连还停止输出。恢复正常不会重新使能输出。 |

### 这些数值表示什么

| 读回值 | 单位 | 模型/公式 | 解释 | 证据类别 |
| --- | --- | --- | --- | --- |
| ADC 转换码 (`ADC:RAW`) | count | round(clamp(SIM:INPUT,0,255)) | 合成 8 位码，并非 ADC 实物测量。 | synthetic_sample |
| 归一化转换值 (`ADC:NORM`) | 1 | ADC:RAW/255；可另算电压=ADC:NORM×ADC:VREF | 派生无量纲样本；电压是计算值，不是另一 PV。 | synthetic_sample |
| 已接受 ADC 参考电压 (`ADC:VREF`) | V | 仅为配置值 | 接受的转换参考；修改它不会改变 RAW/NORM。 | accepted_configuration |
| 采样质量 (`QUALITY`) |  | 正常→GOOD；冻结并超过时限→STALE；畸形→INVALID；断连→DISCONNECTED | 合成新鲜度与故障状态；不能认证硬件。 | synthetic_sample |

### 看不到预期结果时

先检查已连接、数据新鲜。确认 **Load example** 之后又点了 **Apply example**，需要时已使能输出。阅读界面失败信息；请求值与 ACK 是两个概念。STOP 或重启后必须重新明确使能。改变实验前先保存失败证据，不要把其他案例或运行的 PASS 当成本次结果。

以上判据是自主编写的合成模型预期行为。ACK 是模拟驱动确认，不是独立实物测量。本页不提供已核实的实物接线、引脚分配、模块身份或 WAGO 寄存器表；连接真实设备前必须另行核实。

[返回学习路线](<../../site/more-examples_zh.html>) · [早期完整案例参考](<../../site/lesson-19_zh.html>) · [可编辑路线源码](<../../docs/content/MORE_EXAMPLES_ZH.md>)

B4 · SPI MCP3008

### 学习目标

说明分压极性和原始/校准单位。

### 原理与计算示例

光敏电阻随照度改变阻值，通常通过分压读取。比较暗、中等和亮的合成输入。响应具有非线性且依赖光谱，因此校准前 ADC 值保持原始量，不使用勒克斯。

### 前提与器材

模拟只需要本版本和兼容 Python 环境，无需板卡或源笔记本。后续实物器材暂定为已识别的光敏传感器模块、合适控制器或接口、已核实供电，以及所需驱动或电平转换。准确元件型号与额定值尚未核实。

### 来源与静态阅读

来源引用: `19.光敏传感器实验.ipynb`. 原始来源 SHA256:

`e6ecb553063fcab35b3073db08233ac0980b2556bf42af483f52a076b6bbda8a`

MCP3008 通道 0 映射 0..255，0.2 s。

- 本次静态阅读未确认其他缺陷；不代表代码正确性认证。

### 连接与资源分配

实物接线草案  准确设备尚未核实. 这些值来自提供的源码，不是批准线表。必须按准确板卡核对 BCM 与物理针脚编号。在分配共享管脚、地址、功率和接口所有权之前，不能同时连接多个课程。

| 接口 | 来源引用 |
| --- | --- |
| 源码中的 BCM GPIO | 未明确记录 |
| 源码明确的 I²C 地址 | 未明确记录 |
| 源码中的 ADC 通道 | 0 |

确认模拟模块型号、供电/输出范围、ADC 参考及共享 SPI/片选；组合练习须分配通道，不能同时重复占用通道0。

### PV 参考 

SIM: `TRAIN:SIM:KIT:19:`  HW: `TRAIN:HW:KIT:19:`

公共设备、输出元数据和模拟控制见手册与 PV 搜索。下表为本案例目录中的通道。硬件命名空间为后续已核实后端预留。

| 后缀 | 类型 | 访问 | 单位 | 含义与限值 |
| --- | --- | --- | --- | --- |
| `ADC:RAW` | integer | ro | count | sample |
| `ADC:NORM` | float | ro | 1 | sample |
| `ADC:VREF` | float | rw | V | configured parameter 0.1 .. 5 |

### 模拟操作

1. 运行 `doctor`，校验 `examples/sim.json`，再执行 `python -m epics_lab run --desktop`。
2. 选择案例 19，确认 SIM 模式、连接、质量及最后有效样本的年龄。
3. 观察基线。输入课程使用合成输入或按键控制；输出课程先明确使能，再修改允许范围内请求并比较确认。类型与限值见表。
4. 按下表练习正常场景。通过 `record` 或桌面操作保存，使用 `report` 重新打开，检查配置、质量、样本与输出位置。
5. 恢复 normal 故障状态，输出课程请求 STOP，停止记录并关闭本实例拥有的模拟器。

### 故障练习与结束清理

使用 `SIM:FAULT` 选择 `freeze`、`disconnect`、`malformed`，之后恢复 `normal`。冻结保留最后成功时间戳，超过配置阈值后陈旧；失联必须显示失联质量。无效值应被拒绝，不能把旧确认当作新接受。`SIM:DELAY` 用于有界延迟。输出在重连后需要明确重新使能。这里的场景是待执行程序，不是已有通过证书。

| 场景 | 步骤 |
| --- | --- |
| normal | 遮光到照明趋势 |
| invalid | 测试饱和及分压极性相反情况。 |
| stale | 冻结成功采样；超过配置时限后 QUALITY 为 STALE，时间戳不再推进。 |
| disconnect | 注入适配器失联；标记 DISCONNECTED，不再发布新的有效采样，再验证有限重试及重连。 |
| limits | 拒绝无效采样参数；本案例仅采集，无执行器限值测试。 |
| stop | 本课无执行器；暂停采集须标记 PAUSED，并保留最后有效采样时间戳。 |

### 验收记录

分别记录模拟输入、预期值和观察值，IOC 读写监视与时间戳，界面任务、保存和重开，双语内容和每种格式渲染。链接实际验证文件，未执行项目标为未测试。

实物记录仍未完成。填写准确设备和固件、已批准线表、供电、操作者和日期、参考仪器、容差、实测结果与证据路径。观察暗/环境/亮条件的原始响应，标为 lux 前另行校准。

### 可编辑实物接线记录——草案

下表仅转录源码观察，不能批准任何接线。实物使用前逐项填写目标端子、物理针脚、方向、电压域、供电/地、驱动级、总线所有权、参考图与核实人员。这里不推断电源与接地。

| 源码观察 | 准确目标端子 | 编号体系 | 方向/电平 | 核实证据 |
| --- | --- | --- | --- | --- |
| ADC channel 0 | 未核实——填写准确设备 | 仅源码通道 | 未核实——填写准确设备 | 未核实——填写准确设备 |

### 来源与更新记录

手册 ID：`kit-19`。来源哈希随本 ID 保存在[目录](<../CATALOGUE.json>)。修改下列已维护来源或代码元数据后重建；不能通过修改生成手册来改变设备行为。

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 28. 套件案例 20：火焰检测教学输入 {#manual-kit-20}

手册版本 2026-10-25.1。本手册用于模拟学习与参考。实际 IOC/客户端检查、文档页面检查与实物调试各自保留独立证据，请查阅当前交接和验证记录。合成模型观察与 ACK 不是独立实物测量。

比较火焰模块教学码

### 做完一个完整实验

1. 在本版本目录打开 **Start_Kit_Examples.command**。在课程选择框选 **案例 20**，点击 **Start simulation**，等到 **SIM** 数据已连接且新鲜。
2. 在示例选择框选一个有名称的示例。点击 **Load example**：只填入有名称的控件，不发送设备请求。
3. 如果本页说明示例需要使能输出，点击 **Enable outputs**。载入示例不会自动使能。
4. 点击一次 **Apply example**。程序发送下面列出的有界步骤，等待预期观察，并按模型判据显示 **PASS** 或 **FAIL**。运行时观察数值；界面显示可能四舍五入，自动检查则使用下表的精确容差。如果步骤列出 STOP，程序会在结束前自动发送 STOP。也可改一个有名称的输入框，再点击相邻的 **Apply**，完成你自己的单项实验。
5. 点击 **Save selected lesson**，再点击 **Open saved result**。桌面在 `outputs/example-20-YYYYMMDD-HHMMSS-microseconds/` 下显示真实的完整结果目录。在 `report.html` 找到本案例、读回值与质量。卡片显示最后值和 **Recorded range（记录范围）**；步骤以 STOP 结束时，最后的输出 ACK 可能为零。通过 **Scalar CSV** 链接（`scalars.csv`）查找先前各步数值，通过目录中的 `commands.jsonl` 查看请求，并记下完整目录。保存报错不代表已有结果。
6. 点击 **STOP**，有相应状态时等到输出已禁用、停止已确认；再点击 **Stop simulation**。重新打开已保存结果。打开 HTML 报告不会发送设备请求。

网页用于阅读，链接不会启动桌面或发送控制。这里仅使用本机模拟器，无需板卡或接线。

### 精确示例与观察结果


**输出使能：本示例无需使能。**

#### 比较火焰模块教学码

| 步骤 | Apply example 发出的请求 | 预期软件观察 |
| --- | --- | --- |
| 1 | 火焰教学码 (`SIM:INPUT`) → `64` | 约 0.5 s 后：ADC 转换码 (`ADC:RAW`) = `64`; 归一化转换值 (`ADC:NORM`) ≈ `0.25098039215686274` ± 1e-09. 应用码64；比较原始码、归一化值及可用时的LED值。 |
| 2 | 火焰教学码 (`SIM:INPUT`) → `192` | 约 0.5 s 后：ADC 转换码 (`ADC:RAW`) = `192`; 归一化转换值 (`ADC:NORM`) ≈ `0.7529411764705882` ± 1e-09. 应用码192；归一化值为192/255。 |
| 3 | 火焰教学码 (`SIM:INPUT`) → `128` | 约 0.5 s 后：ADC 转换码 (`ADC:RAW`) = `128`. 把测试输入恢复为128，保存两个平台。 |


### 下次可自行修改的控件

| 控件 | 允许范围/选项 | 单位 | 含义 |
| --- | --- | --- | --- |
| 火焰教学码 (`SIM:INPUT`) | 0 … 255 | 8-bit code | 合成 0..255 转换码，不是电压或经标定的物理量。 RAW 四舍五入并裁剪；有数字伴随通道时，任何正输入都令其为 1，并非模拟阈值判断。 |
| ADC 参考电压 (`ADC:VREF`) | 0.1 … 5 | V | 计算电压 = ADC:NORM × VREF；未发布电压 PV，VREF 不改变 RAW/NORM。 |
| 采样间隔 (`SAMPLE:PERIOD`) | 0.05 … 10 | s | 示例假定0.2秒采样；有效采样不快于此间隔。 |
| 采集请求 (`ACQ:ENABLE`) | 暂停 (`0`); 采集 (`1`) |  |  |
| 合成样本故障 (`SIM:FAULT`) | 正常 (`normal`); 冻结 (`freeze`); 畸形 (`malformed`); 断连 (`disconnect`) |  | 冻结保持样本并最终老化为STALE；畸形使无效；断连还停止输出。恢复正常不会重新使能输出。 |

### 这些数值表示什么

| 读回值 | 单位 | 模型/公式 | 解释 | 证据类别 |
| --- | --- | --- | --- | --- |
| ADC 转换码 (`ADC:RAW`) | count | round(clamp(SIM:INPUT,0,255)) | 合成 8 位码，并非 ADC 实物测量。 | synthetic_sample |
| 归一化转换值 (`ADC:NORM`) | 1 | ADC:RAW/255；可另算电压=ADC:NORM×ADC:VREF | 派生无量纲样本；电压是计算值，不是另一 PV。 | synthetic_sample |
| 火焰教学数字伴随值 (`FLAME:DIGITAL`) |  | 强制输入>0→1；输入=0→0；可用时应用边沿间隔；PIR预热期间抑制 | 具有教学极性约定的合成电平，并非独立观察的传感器反馈。 | synthetic_sample |
| 采样质量 (`QUALITY`) |  | 正常→GOOD；冻结并超过时限→STALE；畸形→INVALID；断连→DISCONNECTED | 合成新鲜度与故障状态；不能认证硬件。 | synthetic_sample |

### 看不到预期结果时

先检查已连接、数据新鲜。确认 **Load example** 之后又点了 **Apply example**，需要时已使能输出。阅读界面失败信息；请求值与 ACK 是两个概念。STOP 或重启后必须重新明确使能。改变实验前先保存失败证据，不要把其他案例或运行的 PASS 当成本次结果。

以上判据是自主编写的合成模型预期行为。ACK 是模拟驱动确认，不是独立实物测量。本页不提供已核实的实物接线、引脚分配、模块身份或 WAGO 寄存器表；连接真实设备前必须另行核实。

[返回学习路线](<../../site/more-examples_zh.html>) · [早期完整案例参考](<../../site/lesson-20_zh.html>) · [可编辑路线源码](<../../docs/content/MORE_EXAMPLES_ZH.md>)

B4 · SPI MCP3008 + GPIO

### 学习目标

说明光谱响应、阈值及仅教学的警报文案。

### 原理与计算示例

火焰教学模块对有限光谱范围响应，可能提供模拟值与阈值输出。本课使用合成输入。原始响应不能证明火焰存在、消防能力或仪器安全功能。

### 前提与器材

模拟只需要本版本和兼容 Python 环境，无需板卡或源笔记本。后续实物器材暂定为已识别的火焰检测教学输入模块、合适控制器或接口、已核实供电，以及所需驱动或电平转换。准确元件型号与额定值尚未核实。

### 来源与静态阅读

来源引用: `20.火焰报警实验.ipynb`. 原始来源 SHA256:

`137043e8544bbfeb7381da0f020ef9ace3c7c881ab36390443f7734bd4eba34c`

DO17 加 MCP3008 通道 0 缩放至 0..255，循环 0.2 s。

- 写入 status 而非 makerobo_status，前次状态未正确更新。

### 连接与资源分配

实物接线草案  准确设备尚未核实. 这些值来自提供的源码，不是批准线表。必须按准确板卡核对 BCM 与物理针脚编号。在分配共享管脚、地址、功率和接口所有权之前，不能同时连接多个课程。

| 接口 | 来源引用 |
| --- | --- |
| 源码中的 BCM GPIO | 17 |
| 源码明确的 I²C 地址 | 未明确记录 |
| 源码中的 ADC 通道 | 0 |

确认模拟模块型号、供电/输出范围、ADC 参考及共享 SPI/片选；组合练习须分配通道，不能同时重复占用通道0。

### PV 参考 

SIM: `TRAIN:SIM:KIT:20:`  HW: `TRAIN:HW:KIT:20:`

公共设备、输出元数据和模拟控制见手册与 PV 搜索。下表为本案例目录中的通道。硬件命名空间为后续已核实后端预留。

| 后缀 | 类型 | 访问 | 单位 | 含义与限值 |
| --- | --- | --- | --- | --- |
| `ADC:RAW` | integer | ro | count | sample |
| `ADC:NORM` | float | ro | 1 | sample |
| `ADC:VREF` | float | rw | V | configured parameter 0.1 .. 5 |
| `FLAME:DIGITAL` | enum | ro |  | sample |

### 模拟操作

1. 运行 `doctor`，校验 `examples/sim.json`，再执行 `python -m epics_lab run --desktop`。
2. 选择案例 20，确认 SIM 模式、连接、质量及最后有效样本的年龄。
3. 观察基线。输入课程使用合成输入或按键控制；输出课程先明确使能，再修改允许范围内请求并比较确认。类型与限值见表。
4. 按下表练习正常场景。通过 `record` 或桌面操作保存，使用 `report` 重新打开，检查配置、质量、样本与输出位置。
5. 恢复 normal 故障状态，输出课程请求 STOP，停止记录并关闭本实例拥有的模拟器。

### 故障练习与结束清理

使用 `SIM:FAULT` 选择 `freeze`、`disconnect`、`malformed`，之后恢复 `normal`。冻结保留最后成功时间戳，超过配置阈值后陈旧；失联必须显示失联质量。无效值应被拒绝，不能把旧确认当作新接受。`SIM:DELAY` 用于有界延迟。输出在重连后需要明确重新使能。这里的场景是待执行程序，不是已有通过证书。

| 场景 | 步骤 |
| --- | --- |
| normal | 模拟趋势及比较事件 |
| invalid | 检测不一致、饱和及重复状态日志。 |
| stale | 冻结成功采样；超过配置时限后 QUALITY 为 STALE，时间戳不再推进。 |
| disconnect | 注入适配器失联；标记 DISCONNECTED，不再发布新的有效采样，再验证有限重试及重连。 |
| limits | 拒绝无效采样参数；本案例仅采集，无执行器限值测试。 |
| stop | 本课无执行器；暂停采集须标记 PAUSED，并保留最后有效采样时间戳。 |

### 验收记录

分别记录模拟输入、预期值和观察值，IOC 读写监视与时间戳，界面任务、保存和重开，双语内容和每种格式渲染。链接实际验证文件，未执行项目标为未测试。

实物记录仍未完成。填写准确设备和固件、已批准线表、供电、操作者和日期、参考仪器、容差、实测结果与证据路径。使用合适受控光刺激记录原始/比较器响应，不作为安全系统验收。

### 可编辑实物接线记录——草案

下表仅转录源码观察，不能批准任何接线。实物使用前逐项填写目标端子、物理针脚、方向、电压域、供电/地、驱动级、总线所有权、参考图与核实人员。这里不推断电源与接地。

| 源码观察 | 准确目标端子 | 编号体系 | 方向/电平 | 核实证据 |
| --- | --- | --- | --- | --- |
| BCM 17 | 未核实——填写准确设备 | BCM；物理针脚未核实 | 未核实——填写准确设备 | 未核实——填写准确设备 |
| ADC channel 0 | 未核实——填写准确设备 | 仅源码通道 | 未核实——填写准确设备 | 未核实——填写准确设备 |

### 来源与更新记录

手册 ID：`kit-20`。来源哈希随本 ID 保存在[目录](<../CATALOGUE.json>)。修改下列已维护来源或代码元数据后重建；不能通过修改生成手册来改变设备行为。

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 29. 套件案例 21：烟雾/气体模块教学输入 {#manual-kit-21}

手册版本 2026-10-25.1。本手册用于模拟学习与参考。实际 IOC/客户端检查、文档页面检查与实物调试各自保留独立证据，请查阅当前交接和验证记录。合成模型观察与 ACK 不是独立实物测量。

触发并静音合成气体指示

### 做完一个完整实验

1. 在本版本目录打开 **Start_Kit_Examples.command**。在课程选择框选 **案例 21**，点击 **Start simulation**，等到 **SIM** 数据已连接且新鲜。
2. 在示例选择框选一个有名称的示例。点击 **Load example**：只填入有名称的控件，不发送设备请求。
3. 如果本页说明示例需要使能输出，点击 **Enable outputs**。载入示例不会自动使能。
4. 点击一次 **Apply example**。程序发送下面列出的有界步骤，等待预期观察，并按模型判据显示 **PASS** 或 **FAIL**。运行时观察数值；界面显示可能四舍五入，自动检查则使用下表的精确容差。如果步骤列出 STOP，程序会在结束前自动发送 STOP。也可改一个有名称的输入框，再点击相邻的 **Apply**，完成你自己的单项实验。
5. 点击 **Save selected lesson**，再点击 **Open saved result**。桌面在 `outputs/example-21-YYYYMMDD-HHMMSS-microseconds/` 下显示真实的完整结果目录。在 `report.html` 找到本案例、读回值与质量。卡片显示最后值和 **Recorded range（记录范围）**；步骤以 STOP 结束时，最后的输出 ACK 可能为零。通过 **Scalar CSV** 链接（`scalars.csv`）查找先前各步数值，通过目录中的 `commands.jsonl` 查看请求，并记下完整目录。保存报错不代表已有结果。
6. 点击 **STOP**，有相应状态时等到输出已禁用、停止已确认；再点击 **Stop simulation**。重新打开已保存结果。打开 HTML 报告不会发送设备请求。

网页用于阅读，链接不会启动桌面或发送控制。这里仅使用本机模拟器，无需板卡或接线。

### 精确示例与观察结果


**输出使能：点击 Apply example 前必须使能。**

#### 触发并静音合成气体指示

| 步骤 | Apply example 发出的请求 | 预期软件观察 |
| --- | --- | --- |
| 1 | 蜂鸣器静音命令 (`BUZZER:MUTE`) → `0`; 气体教学码 (`SIM:INPUT`) → `0` | 约 0.5 s 后：气体教学数字伴随值 (`GAS:DIGITAL`) = `0`; 蜂鸣器状态确认 (`BUZZER:ACK`) = `0`. 取消静音并输入0；气体标志和蜂鸣器均为0。 |
| 2 | 气体教学码 (`SIM:INPUT`) → `200` | 约 0.5 s 后：气体教学数字伴随值 (`GAS:DIGITAL`) = `1`; 蜂鸣器状态确认 (`BUZZER:ACK`) = `1`. 输入200；强制正输入使气体伴随值和蜂鸣器为1。 |
| 3 | 蜂鸣器静音命令 (`BUZZER:MUTE`) → `1` | 约 0.5 s 后：气体教学数字伴随值 (`GAS:DIGITAL`) = `1`; 蜂鸣器状态确认 (`BUZZER:ACK`) = `0`. 保持气体标志激活时静音蜂鸣器。 |
| 4 | 气体教学码 (`SIM:INPUT`) → `0`; 蜂鸣器静音命令 (`BUZZER:MUTE`) → `0` | 约 0.5 s 后：蜂鸣器状态确认 (`BUZZER:ACK`) = `0`. 把测试输入恢复0，再取消静音。 |
| 5 | STOP并禁用输出 (`STOP`) → `1` | 约 0.5 s 后：ENABLED (`ENABLED`) = `0`; STOP:ACK (`STOP:ACK`) = `1`. 示例发送 STOP；确认输出已禁用，再保存运行。 |


### 下次可自行修改的控件

| 控件 | 允许范围/选项 | 单位 | 含义 |
| --- | --- | --- | --- |
| 气体教学码 (`SIM:INPUT`) | 0 … 255 | 8-bit code | 合成 0..255 转换码，不是电压或经标定的物理量。 RAW 四舍五入并裁剪；有数字伴随通道时，任何正输入都令其为 1，并非模拟阈值判断。 |
| ADC 参考电压 (`ADC:VREF`) | 0.1 … 5 | V | 计算电压 = ADC:NORM × VREF；未发布电压 PV，VREF 不改变 RAW/NORM。 |
| 蜂鸣器静音命令 (`BUZZER:MUTE`) | 取消静音 (`0`); 静音 (`1`) |  | 只写命令：命令 PV 保持 0；请查看 BUZZER:ACK。 |
| 采样间隔 (`SAMPLE:PERIOD`) | 0.05 … 10 | s | 示例假定0.2秒采样；有效采样不快于此间隔。 |
| 采集请求 (`ACQ:ENABLE`) | 暂停 (`0`); 采集 (`1`) |  |  |
| 合成样本故障 (`SIM:FAULT`) | 正常 (`normal`); 冻结 (`freeze`); 畸形 (`malformed`); 断连 (`disconnect`) |  | 冻结保持样本并最终老化为STALE；畸形使无效；断连还停止输出。恢复正常不会重新使能输出。 |
| 明确使能输出 (`ENABLE`) | 0 … 1 |  |  |
| STOP并禁用输出 (`STOP`) | 0 … 1 |  |  |

### 这些数值表示什么

| 读回值 | 单位 | 模型/公式 | 解释 | 证据类别 |
| --- | --- | --- | --- | --- |
| ADC 转换码 (`ADC:RAW`) | count | round(clamp(SIM:INPUT,0,255)) | 合成 8 位码，并非 ADC 实物测量。 | synthetic_sample |
| 归一化转换值 (`ADC:NORM`) | 1 | ADC:RAW/255；可另算电压=ADC:NORM×ADC:VREF | 派生无量纲样本；电压是计算值，不是另一 PV。 | synthetic_sample |
| 气体教学数字伴随值 (`GAS:DIGITAL`) |  | 强制输入>0→1；输入=0→0；可用时应用边沿间隔；PIR预热期间抑制 | 具有教学极性约定的合成电平，并非独立观察的传感器反馈。 | synthetic_sample |
| 蜂鸣器状态确认 (`BUZZER:ACK`) |  | 使能且处于报警温区／气体激活且未静音 | 仅模拟驱动确认；并非可听见的硬件证据。 | accepted_command |
| 采样质量 (`QUALITY`) |  | 正常→GOOD；冻结并超过时限→STALE；畸形→INVALID；断连→DISCONNECTED | 合成新鲜度与故障状态；不能认证硬件。 | synthetic_sample |

### 看不到预期结果时

先检查已连接、数据新鲜。确认 **Load example** 之后又点了 **Apply example**，需要时已使能输出。阅读界面失败信息；请求值与 ACK 是两个概念。STOP 或重启后必须重新明确使能。改变实验前先保存失败证据，不要把其他案例或运行的 PASS 当成本次结果。

以上判据是自主编写的合成模型预期行为。ACK 是模拟驱动确认，不是独立实物测量。本页不提供已核实的实物接线、引脚分配、模块身份或 WAGO 寄存器表；连接真实设备前必须另行核实。

[返回学习路线](<../../site/more-examples_zh.html>) · [早期完整案例参考](<../../site/lesson-21_zh.html>) · [可编辑路线源码](<../../docs/content/MORE_EXAMPLES_ZH.md>)

B4 · SPI MCP3008 + GPIO

### 学习目标

记录加热器电流、原始信号、比较器、预热及蜂鸣器静音。

### 原理与计算示例

部分气体教学模块含电阻敏感元件、加热器与比较器。模拟阈值和静音功能用于学习报警显示。实物浓度单位需要准确型号、加热供电、预热、气体种类与校准，不能从通用 ADC 码推断浓度。

### 前提与器材

模拟只需要本版本和兼容 Python 环境，无需板卡或源笔记本。后续实物器材暂定为已识别的烟雾/气体模块教学输入模块、合适控制器或接口、已核实供电，以及所需驱动或电平转换。准确元件型号与额定值尚未核实。

### 来源与静态阅读

来源引用: `21.烟雾传感器检测.ipynb`. 原始来源 SHA256:

`e37d2c6ed16a6446f9c889e660b3f8334a1670526eb0c4f2ed22db1fea5a7623`

DO17、MCP3008 通道 0、低电平蜂鸣器18，源每0.2s切换蜂鸣器。

- 本次静态阅读未确认其他缺陷；不代表代码正确性认证。

### 连接与资源分配

实物接线草案  准确设备尚未核实. 这些值来自提供的源码，不是批准线表。必须按准确板卡核对 BCM 与物理针脚编号。在分配共享管脚、地址、功率和接口所有权之前，不能同时连接多个课程。

| 接口 | 来源引用 |
| --- | --- |
| 源码中的 BCM GPIO | 17, 18 |
| 源码明确的 I²C 地址 | 未明确记录 |
| 源码中的 ADC 通道 | 0 |

确认模拟模块型号、供电/输出范围、ADC 参考及共享 SPI/片选；组合练习须分配通道，不能同时重复占用通道0。

### PV 参考 

SIM: `TRAIN:SIM:KIT:21:`  HW: `TRAIN:HW:KIT:21:`

公共设备、输出元数据和模拟控制见手册与 PV 搜索。下表为本案例目录中的通道。硬件命名空间为后续已核实后端预留。

| 后缀 | 类型 | 访问 | 单位 | 含义与限值 |
| --- | --- | --- | --- | --- |
| `ADC:RAW` | integer | ro | count | sample |
| `ADC:NORM` | float | ro | 1 | sample |
| `ADC:VREF` | float | rw | V | configured parameter 0.1 .. 5 |
| `GAS:DIGITAL` | enum | ro |  | sample |
| `BUZZER:MUTE` | enum | wo |  | command 0 .. 1 |
| `BUZZER:ACK` | enum | ro |  | driver ack |

### 模拟操作

1. 运行 `doctor`，校验 `examples/sim.json`，再执行 `python -m epics_lab run --desktop`。
2. 选择案例 21，确认 SIM 模式、连接、质量及最后有效样本的年龄。
3. 观察基线。输入课程使用合成输入或按键控制；输出课程先明确使能，再修改允许范围内请求并比较确认。类型与限值见表。
4. 按下表练习正常场景。通过 `record` 或桌面操作保存，使用 `report` 重新打开，检查配置、质量、样本与输出位置。
5. 恢复 normal 故障状态，输出课程请求 STOP，停止记录并关闭本实例拥有的模拟器。

### 故障练习与结束清理

使用 `SIM:FAULT` 选择 `freeze`、`disconnect`、`malformed`，之后恢复 `normal`。冻结保留最后成功时间戳，超过配置阈值后陈旧；失联必须显示失联质量。无效值应被拒绝，不能把旧确认当作新接受。`SIM:DELAY` 用于有界延迟。输出在重连后需要明确重新使能。这里的场景是待执行程序，不是已有通过证书。

| 场景 | 步骤 |
| --- | --- |
| normal | 基线、越阈值及受限蜂鸣器 |
| invalid | 测试预热/无效读数、传感器缺失和停止静音。 |
| stale | 冻结成功采样；超过配置时限后 QUALITY 为 STALE，时间戳不再推进。 |
| disconnect | 注入适配器失联；标记 DISCONNECTED，不再发布新的有效采样，再验证有限重试及重连。 |
| limits | 按拟定 PV 边界校验输入；启用实物后端前，依据准确模块型号批准电气及工作限值。 |
| stop | STOP 请求本课的非激活状态；模拟验证确认时限，实物阶段观察输出。重连或重启后必须明确重新使能。 |

### 验收记录

分别记录模拟输入、预期值和观察值，IOC 读写监视与时间戳，界面任务、保存和重开，双语内容和每种格式渲染。链接实际验证文件，未执行项目标为未测试。

实物记录仍未完成。填写准确设备和固件、已批准线表、供电、操作者和日期、参考仪器、容差、实测结果与证据路径。确认模块/加热器供电及预热，以受控方法观察响应，不声称气体浓度或安全认证。

### 可编辑实物接线记录——草案

下表仅转录源码观察，不能批准任何接线。实物使用前逐项填写目标端子、物理针脚、方向、电压域、供电/地、驱动级、总线所有权、参考图与核实人员。这里不推断电源与接地。

| 源码观察 | 准确目标端子 | 编号体系 | 方向/电平 | 核实证据 |
| --- | --- | --- | --- | --- |
| BCM 17 | 未核实——填写准确设备 | BCM；物理针脚未核实 | 未核实——填写准确设备 | 未核实——填写准确设备 |
| BCM 18 | 未核实——填写准确设备 | BCM；物理针脚未核实 | 未核实——填写准确设备 | 未核实——填写准确设备 |
| ADC channel 0 | 未核实——填写准确设备 | 仅源码通道 | 未核实——填写准确设备 | 未核实——填写准确设备 |

### 来源与更新记录

手册 ID：`kit-21`。来源哈希随本 ID 保存在[目录](<../CATALOGUE.json>)。修改下列已维护来源或代码元数据后重建；不能通过修改生成手册来改变设备行为。

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 30. 套件案例 22：红外遥控解码及 RGB {#manual-kit-22}

手册版本 2026-10-25.1。本手册用于模拟学习与参考。实际 IOC/客户端检查、文档页面检查与实物调试各自保留独立证据，请查阅当前交接和验证记录。合成模型观察与 ACK 不是独立实物测量。

查看固定按键及映射局限

### 做完一个完整实验

1. 在本版本目录打开 **Start_Kit_Examples.command**。在课程选择框选 **案例 22**，点击 **Start simulation**，等到 **SIM** 数据已连接且新鲜。
2. 在示例选择框选一个有名称的示例。点击 **Load example**：只填入有名称的控件，不发送设备请求。
3. 如果本页说明示例需要使能输出，点击 **Enable outputs**。载入示例不会自动使能。
4. 点击一次 **Apply example**。程序发送下面列出的有界步骤，等待预期观察，并按模型判据显示 **PASS** 或 **FAIL**。运行时观察数值；界面显示可能四舍五入，自动检查则使用下表的精确容差。如果步骤列出 STOP，程序会在结束前自动发送 STOP。也可改一个有名称的输入框，再点击相邻的 **Apply**，完成你自己的单项实验。
5. 点击 **Save selected lesson**，再点击 **Open saved result**。桌面在 `outputs/example-22-YYYYMMDD-HHMMSS-microseconds/` 下显示真实的完整结果目录。在 `report.html` 找到本案例、读回值与质量。卡片显示最后值和 **Recorded range（记录范围）**；步骤以 STOP 结束时，最后的输出 ACK 可能为零。通过 **Scalar CSV** 链接（`scalars.csv`）查找先前各步数值，通过目录中的 `commands.jsonl` 查看请求，并记下完整目录。保存报错不代表已有结果。
6. 点击 **STOP**，有相应状态时等到输出已禁用、停止已确认；再点击 **Stop simulation**。重新打开已保存结果。打开 HTML 报告不会发送设备请求。

网页用于阅读，链接不会启动桌面或发送控制。这里仅使用本机模拟器，无需板卡或接线。

### 精确示例与观察结果


**输出使能：点击 Apply example 前必须使能。**

#### 查看固定按键及映射局限

| 步骤 | Apply example 发出的请求 | 预期软件观察 |
| --- | --- | --- |
| 1 | 按键映射 JSON（仅接受） (`KEY:MAP:LOAD`) → `{"SIM-KEY-1":"blue"}` | 约 0.5 s 后：固定合成红外按键 (`KEY`) = `SIM-KEY-1`; 合成 RGB 占空比三元组 (`RGB:ACK`) = `[100, 0, 0]`; 红外重复计数（未模拟） (`REPEAT:COUNT`) = `0`. 加载语法有效的蓝色映射。模型仍生成固定红色按键响应。 |
| 2 | 按键映射 JSON（仅接受） (`KEY:MAP:LOAD`) → `{"SIM-KEY-1":"red"}` | 约 0.5 s 后：固定合成红外按键 (`KEY`) = `SIM-KEY-1`. 恢复红色参考映射；区分接受配置与实际实现行为。 |
| 3 | STOP并禁用输出 (`STOP`) → `1` | 约 0.5 s 后：输出许可确认 (`ENABLED`) = `0`; STOP:ACK (`STOP:ACK`) = `1`. 示例发送 STOP；确认输出已禁用，再保存运行。 |


### 下次可自行修改的控件

| 控件 | 允许范围/选项 | 单位 | 含义 |
| --- | --- | --- | --- |
| 未使用的测试量（当前模型） (`SIM:INPUT`) | 0 … 255 | unused | 此案例不使用 SIM:INPUT。请使用下方命名命令或随时间变化的通道；修改此数值不产生案例特有效果。 |
| 按键映射 JSON（仅接受） (`KEY:MAP:LOAD`) | 0 … 39 | ASCII | 要求 ASCII JSON 对象且不超过 39 字符。当前模型校验此命令，但始终生成固定按键 SIM-KEY-1 及红色，不应用该映射。 |
| 采样间隔 (`SAMPLE:PERIOD`) | 0.05 … 10 | s | 示例假定0.2秒采样；有效采样不快于此间隔。 |
| 采集请求 (`ACQ:ENABLE`) | 暂停 (`0`); 采集 (`1`) |  |  |
| 合成样本故障 (`SIM:FAULT`) | 正常 (`normal`); 冻结 (`freeze`); 畸形 (`malformed`); 断连 (`disconnect`) |  | 冻结保持样本并最终老化为STALE；畸形使无效；断连还停止输出。恢复正常不会重新使能输出。 |
| 明确使能输出 (`ENABLE`) | 0 … 1 |  |  |
| STOP并禁用输出 (`STOP`) | 0 … 1 |  |  |

### 这些数值表示什么

| 读回值 | 单位 | 模型/公式 | 解释 | 证据类别 |
| --- | --- | --- | --- | --- |
| 固定合成红外按键 (`KEY`) |  | 每次有效采样均为 SIM-KEY-1 | 当前模型无红外边沿解码、用户按键注入或已加载映射解释。 | synthetic_sample |
| 红外重复计数（未模拟） (`REPEAT:COUNT`) | count | 保持初值0 | 占位读回；不能证明重复码解码。 | synthetic_sample |
| 合成 RGB 占空比三元组 (`RGB:ACK`) | % | 红外固定红；PIR运动红／静止绿；温度低蓝／正常绿／高红；禁用→[0,0,0] | 模拟驱动确认，并非各通道实测亮度。 | accepted_command |
| 输出许可确认 (`ENABLED`) |  | 明确 ENABLE→1；STOP→0 | 模拟器接受的许可，并非电气通电观察。 | accepted_command |
| 采样质量 (`QUALITY`) |  | 正常→GOOD；冻结并超过时限→STALE；畸形→INVALID；断连→DISCONNECTED | 合成新鲜度与故障状态；不能认证硬件。 | synthetic_sample |

### 看不到预期结果时

先检查已连接、数据新鲜。确认 **Load example** 之后又点了 **Apply example**，需要时已使能输出。阅读界面失败信息；请求值与 ACK 是两个概念。STOP 或重启后必须重新明确使能。改变实验前先保存失败证据，不要把其他案例或运行的 PASS 当成本次结果。

以上判据是自主编写的合成模型预期行为。ACK 是模拟驱动确认，不是独立实物测量。本页不提供已核实的实物接线、引脚分配、模块身份或 WAGO 寄存器表；连接真实设备前必须另行核实。

[返回学习路线](<../../site/more-examples_zh.html>) · [早期完整案例参考](<../../site/lesson-22_zh.html>) · [可编辑路线源码](<../../docs/content/MORE_EXAMPLES_ZH.md>)

B6 · LIRC receiver + GPIO RGB

### 学习目标

包含接收器接线、码采集/映射工作流及输出极性。

### 原理与计算示例

红外接收器将调制光信号转换为按键帧。键值表把已知帧映射到动作，重复帧必须与新按键区分。未知或不完整帧不应触发输出命令。

### 前提与器材

模拟只需要本版本和兼容 Python 环境，无需板卡或源笔记本。后续实物器材暂定为已识别的红外遥控解码及 RGB模块、合适控制器或接口、已核实供电，以及所需驱动或电平转换。准确元件型号与额定值尚未核实。

### 来源与静态阅读

来源引用: `22.红外遥控器控制.ipynb`. 原始来源 SHA256:

`cfe2eed4bd9a9a8cb7258c447abfe9848dcc64e002dac1c06f8da4428a30f4e9`

pylirc 配置 /etc/lirc/conf，接收端管脚未写明；RGB18/19/20，反向映射100/20/0。

- 笔记本未提供完整 LIRC 外部配置及接收端管脚。

### 连接与资源分配

实物接线草案  准确设备尚未核实. 这些值来自提供的源码，不是批准线表。必须按准确板卡核对 BCM 与物理针脚编号。在分配共享管脚、地址、功率和接口所有权之前，不能同时连接多个课程。

| 接口 | 来源引用 |
| --- | --- |
| 源码中的 BCM GPIO | 18, 19, 20 |
| 源码明确的 I²C 地址 | 未明确记录 |
| 源码中的 ADC 通道 | 未明确记录 |

确认接收器型号/管脚/接口与键映射，核对 RGB 极性，勿直接导入主机 /etc 路径。

### PV 参考 

SIM: `TRAIN:SIM:KIT:22:`  HW: `TRAIN:HW:KIT:22:`

公共设备、输出元数据和模拟控制见手册与 PV 搜索。下表为本案例目录中的通道。硬件命名空间为后续已核实后端预留。

| 后缀 | 类型 | 访问 | 单位 | 含义与限值 |
| --- | --- | --- | --- | --- |
| `KEY` | string | ro |  | sample |
| `REPEAT:COUNT` | integer | ro | count | sample |
| `KEY:MAP:LOAD` | string | wo |  | command ASCII ≤39 chars |
| `RGB:ACK` | float_array | ro | % | driver ack |

### 模拟操作

1. 运行 `doctor`，校验 `examples/sim.json`，再执行 `python -m epics_lab run --desktop`。
2. 选择案例 22，确认 SIM 模式、连接、质量及最后有效样本的年龄。
3. 观察基线。输入课程使用合成输入或按键控制；输出课程先明确使能，再修改允许范围内请求并比较确认。类型与限值见表。
4. 按下表练习正常场景。通过 `record` 或桌面操作保存，使用 `report` 重新打开，检查配置、质量、样本与输出位置。
5. 恢复 normal 故障状态，输出课程请求 STOP，停止记录并关闭本实例拥有的模拟器。

### 故障练习与结束清理

使用 `SIM:FAULT` 选择 `freeze`、`disconnect`、`malformed`，之后恢复 `normal`。冻结保留最后成功时间戳，超过配置阈值后陈旧；失联必须显示失联质量。无效值应被拒绝，不能把旧确认当作新接受。`SIM:DELAY` 用于有界延迟。输出在重连后需要明确重新使能。这里的场景是待执行程序，不是已有通过证书。

| 场景 | 步骤 |
| --- | --- |
| normal | 回放已知按键及重复帧，按配置动作更新对应通道。 |
| invalid | 未知/截断按键及长按重复不能触发无界动作。 |
| stale | 冻结成功采样；超过配置时限后 QUALITY 为 STALE，时间戳不再推进。 |
| disconnect | 注入适配器失联；标记 DISCONNECTED，不再发布新的有效采样，再验证有限重试及重连。 |
| limits | 按拟定 PV 边界校验输入；启用实物后端前，依据准确模块型号批准电气及工作限值。 |
| stop | STOP 请求本课的非激活状态；模拟验证确认时限，实物阶段观察输出。重连或重启后必须明确重新使能。 |

### 验收记录

分别记录模拟输入、预期值和观察值，IOC 读写监视与时间戳，界面任务、保存和重开，双语内容和每种格式渲染。链接实际验证文件，未执行项目标为未测试。

实物记录仍未完成。填写准确设备和固件、已批准线表、供电、操作者和日期、参考仪器、容差、实测结果与证据路径。采集实际遥控码，验证长按行为及观察到的指示灯响应。

### 可编辑实物接线记录——草案

下表仅转录源码观察，不能批准任何接线。实物使用前逐项填写目标端子、物理针脚、方向、电压域、供电/地、驱动级、总线所有权、参考图与核实人员。这里不推断电源与接地。

| 源码观察 | 准确目标端子 | 编号体系 | 方向/电平 | 核实证据 |
| --- | --- | --- | --- | --- |
| BCM 18 | 未核实——填写准确设备 | BCM；物理针脚未核实 | 未核实——填写准确设备 | 未核实——填写准确设备 |
| BCM 19 | 未核实——填写准确设备 | BCM；物理针脚未核实 | 未核实——填写准确设备 | 未核实——填写准确设备 |
| BCM 20 | 未核实——填写准确设备 | BCM；物理针脚未核实 | 未核实——填写准确设备 | 未核实——填写准确设备 |

### 来源与更新记录

手册 ID：`kit-22`。来源哈希随本 ID 保存在[目录](<../CATALOGUE.json>)。修改下列已维护来源或代码元数据后重建；不能通过修改生成手册来改变设备行为。

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 31. 套件案例 23：触摸开关 {#manual-kit-23}

手册版本 2026-10-25.1。本手册用于模拟学习与参考。实际 IOC/客户端检查、文档页面检查与实物调试各自保留独立证据，请查阅当前交接和验证记录。合成模型观察与 ACK 不是独立实物测量。

触摸并释放虚拟开关

### 做完一个完整实验

1. 在本版本目录打开 **Start_Kit_Examples.command**。在课程选择框选 **案例 23**，点击 **Start simulation**，等到 **SIM** 数据已连接且新鲜。
2. 在示例选择框选一个有名称的示例。点击 **Load example**：只填入有名称的控件，不发送设备请求。
3. 如果本页说明示例需要使能输出，点击 **Enable outputs**。载入示例不会自动使能。
4. 点击一次 **Apply example**。程序发送下面列出的有界步骤，等待预期观察，并按模型判据显示 **PASS** 或 **FAIL**。运行时观察数值；界面显示可能四舍五入，自动检查则使用下表的精确容差。如果步骤列出 STOP，程序会在结束前自动发送 STOP。也可改一个有名称的输入框，再点击相邻的 **Apply**，完成你自己的单项实验。
5. 点击 **Save selected lesson**，再点击 **Open saved result**。桌面在 `outputs/example-23-YYYYMMDD-HHMMSS-microseconds/` 下显示真实的完整结果目录。在 `report.html` 找到本案例、读回值与质量。卡片显示最后值和 **Recorded range（记录范围）**；步骤以 STOP 结束时，最后的输出 ACK 可能为零。通过 **Scalar CSV** 链接（`scalars.csv`）查找先前各步数值，通过目录中的 `commands.jsonl` 查看请求，并记下完整目录。保存报错不代表已有结果。
6. 点击 **STOP**，有相应状态时等到输出已禁用、停止已确认；再点击 **Stop simulation**。重新打开已保存结果。打开 HTML 报告不会发送设备请求。

网页用于阅读，链接不会启动桌面或发送控制。这里仅使用本机模拟器，无需板卡或接线。

### 精确示例与观察结果


**输出使能：点击 Apply example 前必须使能。**

#### 触摸并释放虚拟开关

| 步骤 | Apply example 发出的请求 | 预期软件观察 |
| --- | --- | --- |
| 1 | 触摸开关电平 (`SIM:INPUT`) → `0` | 约 0.5 s 后：触摸激活 (`TOUCH:STATE`) = `0`. 输入未激活0，等待采到释放。 |
| 2 | 触摸开关电平 (`SIM:INPUT`) → `1` | 约 0.5 s 后：触摸激活 (`TOUCH:STATE`) = `1`. 输入激活1，保持到可见已采样激活状态。 |
| 3 | 触摸开关电平 (`SIM:INPUT`) → `0` | 约 0.5 s 后：触摸激活 (`TOUCH:STATE`) = `0`. 释放为0；保存完整的未激活→激活→未激活轨迹。 |
| 4 | STOP并禁用输出 (`STOP`) → `1` | 约 0.5 s 后：ENABLED (`ENABLED`) = `0`; STOP:ACK (`STOP:ACK`) = `1`. 示例发送 STOP；确认输出已禁用，再保存运行。 |


### 下次可自行修改的控件

| 控件 | 允许范围/选项 | 单位 | 含义 |
| --- | --- | --- | --- |
| 触摸开关电平 (`SIM:INPUT`) | 关闭／未激活 (`0`); 开启／激活 (`1`) |  | 强制合成电平：0 未激活、1 激活。极性是教学约定，并非已核实接线。 |
| 最短有效边沿间隔 (`DEBOUNCE`) | 0 … 2 | s | 模型忽略间隔更短的状态变化；不合成触点波形。 |
| 采样间隔 (`SAMPLE:PERIOD`) | 0.05 … 10 | s | 示例假定0.2秒采样；有效采样不快于此间隔。 |
| 采集请求 (`ACQ:ENABLE`) | 暂停 (`0`); 采集 (`1`) |  |  |
| 合成样本故障 (`SIM:FAULT`) | 正常 (`normal`); 冻结 (`freeze`); 畸形 (`malformed`); 断连 (`disconnect`) |  | 冻结保持样本并最终老化为STALE；畸形使无效；断连还停止输出。恢复正常不会重新使能输出。 |
| 明确使能输出 (`ENABLE`) | 0 … 1 |  |  |
| STOP并禁用输出 (`STOP`) | 0 … 1 |  |  |

### 这些数值表示什么

| 读回值 | 单位 | 模型/公式 | 解释 | 证据类别 |
| --- | --- | --- | --- | --- |
| 触摸激活 (`TOUCH:STATE`) |  | 强制输入>0→1；输入=0→0；可用时应用边沿间隔；PIR预热期间抑制 | 具有教学极性约定的合成电平，并非独立观察的传感器反馈。 | synthetic_sample |
| 已接受事件计数 (`EVENT:COUNT`) | count | 有效未激活→激活边沿 +1；声音案例在 RAW>THRESHOLD 且间隔>0.5 s 时增加 | 合成事件，并非独立观察的物理脉冲；STOP 不清零此计数。 | synthetic_sample |
| 激活状态红灯 (`IND:RED:ACK`) | % | 使能时为 100×状态，否则为 0 | 合成指示灯占空比确认。 | accepted_command |
| 未激活状态绿灯 (`IND:GREEN:ACK`) | % | 使能时为 100×(1-状态)，否则为 0 | 合成指示灯占空比确认。 | accepted_command |
| 采样质量 (`QUALITY`) |  | 正常→GOOD；冻结并超过时限→STALE；畸形→INVALID；断连→DISCONNECTED | 合成新鲜度与故障状态；不能认证硬件。 | synthetic_sample |

### 看不到预期结果时

先检查已连接、数据新鲜。确认 **Load example** 之后又点了 **Apply example**，需要时已使能输出。阅读界面失败信息；请求值与 ACK 是两个概念。STOP 或重启后必须重新明确使能。改变实验前先保存失败证据，不要把其他案例或运行的 PASS 当成本次结果。

以上判据是自主编写的合成模型预期行为。ACK 是模拟驱动确认，不是独立实物测量。本页不提供已核实的实物接线、引脚分配、模块身份或 WAGO 寄存器表；连接真实设备前必须另行核实。

[返回学习路线](<../../site/more-examples_zh.html>) · [早期完整案例参考](<../../site/lesson-23_zh.html>) · [可编辑路线源码](<../../docs/content/MORE_EXAMPLES_ZH.md>)

B2 · GPIO digital input + indicator outputs

### 学习目标

展示原始/激活/消抖状态与计数，区分暂停采集和关闭指示灯。

### 原理与计算示例

电容触摸板通过阈值判断感应电极变化。练习稳定触摸、释放与抖动。二值状态取决于模块模式、接地与环境，不能当作校准电容或压力测量。

### 前提与器材

模拟只需要本版本和兼容 Python 环境，无需板卡或源笔记本。后续实物器材暂定为已识别的触摸开关模块、合适控制器或接口、已核实供电，以及所需驱动或电平转换。准确元件型号与额定值尚未核实。

### 来源与静态阅读

来源引用: `23.触摸开关传感器实验.ipynb`. 原始来源 SHA256:

`9fefcd30ceae2cbb938b43807bdf0b4c879826cf4cadb96853daab6c6521f833`

输入 GPIO17，红灯 GPIO18、绿灯 GPIO27；源设置 pull_up=False。

- 源清理未明确关闭输入对象，仅清理指示灯，需修订。

### 连接与资源分配

实物接线草案  准确设备尚未核实. 这些值来自提供的源码，不是批准线表。必须按准确板卡核对 BCM 与物理针脚编号。在分配共享管脚、地址、功率和接口所有权之前，不能同时连接多个课程。

| 接口 | 来源引用 |
| --- | --- |
| 源码中的 BCM GPIO | 17, 18, 27 |
| 源码明确的 I²C 地址 | 未明确记录 |
| 源码中的 ADC 通道 | 未明确记录 |

确认模块电平极性、上下拉、供电及指示灯电阻；独占三个管脚。

### PV 参考 

SIM: `TRAIN:SIM:KIT:23:`  HW: `TRAIN:HW:KIT:23:`

公共设备、输出元数据和模拟控制见手册与 PV 搜索。下表为本案例目录中的通道。硬件命名空间为后续已核实后端预留。

| 后缀 | 类型 | 访问 | 单位 | 含义与限值 |
| --- | --- | --- | --- | --- |
| `TOUCH:STATE` | enum | ro |  | sample |
| `EVENT:COUNT` | integer | ro | count | sample |
| `DEBOUNCE` | float | rw | s | configured parameter 0 .. 2 |
| `IND:RED:ACK` | float | ro | % | driver ack |
| `IND:GREEN:ACK` | float | ro | % | driver ack |

### 模拟操作

1. 运行 `doctor`，校验 `examples/sim.json`，再执行 `python -m epics_lab run --desktop`。
2. 选择案例 23，确认 SIM 模式、连接、质量及最后有效样本的年龄。
3. 观察基线。输入课程使用合成输入或按键控制；输出课程先明确使能，再修改允许范围内请求并比较确认。类型与限值见表。
4. 按下表练习正常场景。通过 `record` 或桌面操作保存，使用 `report` 重新打开，检查配置、质量、样本与输出位置。
5. 恢复 normal 故障状态，输出课程请求 STOP，停止记录并关闭本实例拥有的模拟器。

### 故障练习与结束清理

使用 `SIM:FAULT` 选择 `freeze`、`disconnect`、`malformed`，之后恢复 `normal`。冻结保留最后成功时间戳，超过配置阈值后陈旧；失联必须显示失联质量。无效值应被拒绝，不能把旧确认当作新接受。`SIM:DELAY` 用于有界延迟。输出在重连后需要明确重新使能。这里的场景是待执行程序，不是已有通过证书。

| 场景 | 步骤 |
| --- | --- |
| normal | 回放触摸/释放及启动状态，统计消抖事件并更新指示灯。 |
| invalid | 注入抖动、窄脉冲及无效电平，说明事件与轮询能力边界。 |
| stale | 冻结成功采样；超过配置时限后 QUALITY 为 STALE，时间戳不再推进。 |
| disconnect | 注入适配器失联；标记 DISCONNECTED，不再发布新的有效采样，再验证有限重试及重连。 |
| limits | 按拟定 PV 边界校验输入；启用实物后端前，依据准确模块型号批准电气及工作限值。 |
| stop | STOP 请求本课的非激活状态；模拟验证确认时限，实物阶段观察输出。重连或重启后必须明确重新使能。 |

### 验收记录

分别记录模拟输入、预期值和观察值，IOC 读写监视与时间戳，界面任务、保存和重开，双语内容和每种格式渲染。链接实际验证文件，未执行项目标为未测试。

实物记录仍未完成。填写准确设备和固件、已批准线表、供电、操作者和日期、参考仪器、容差、实测结果与证据路径。多次操作实物输入，记录实际极性、事件计数与指示灯关系。

### 可编辑实物接线记录——草案

下表仅转录源码观察，不能批准任何接线。实物使用前逐项填写目标端子、物理针脚、方向、电压域、供电/地、驱动级、总线所有权、参考图与核实人员。这里不推断电源与接地。

| 源码观察 | 准确目标端子 | 编号体系 | 方向/电平 | 核实证据 |
| --- | --- | --- | --- | --- |
| BCM 17 | 未核实——填写准确设备 | BCM；物理针脚未核实 | 未核实——填写准确设备 | 未核实——填写准确设备 |
| BCM 18 | 未核实——填写准确设备 | BCM；物理针脚未核实 | 未核实——填写准确设备 | 未核实——填写准确设备 |
| BCM 27 | 未核实——填写准确设备 | BCM；物理针脚未核实 | 未核实——填写准确设备 | 未核实——填写准确设备 |

### 来源与更新记录

手册 ID：`kit-23`。来源哈希随本 ID 保存在[目录](<../CATALOGUE.json>)。修改下列已维护来源或代码元数据后重建；不能通过修改生成手册来改变设备行为。

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 32. 套件案例 24：超声波测距 {#manual-kit-24}

手册版本 2026-10-25.1。本手册用于模拟学习与参考。实际 IOC/客户端检查、文档页面检查与实物调试各自保留独立证据，请查阅当前交接和验证记录。合成模型观察与 ACK 不是独立实物测量。

把厘米换算为距离及回波时间

### 做完一个完整实验

1. 在本版本目录打开 **Start_Kit_Examples.command**。在课程选择框选 **案例 24**，点击 **Start simulation**，等到 **SIM** 数据已连接且新鲜。
2. 在示例选择框选一个有名称的示例。点击 **Load example**：只填入有名称的控件，不发送设备请求。
3. 如果本页说明示例需要使能输出，点击 **Enable outputs**。载入示例不会自动使能。
4. 点击一次 **Apply example**。程序发送下面列出的有界步骤，等待预期观察，并按模型判据显示 **PASS** 或 **FAIL**。运行时观察数值；界面显示可能四舍五入，自动检查则使用下表的精确容差。如果步骤列出 STOP，程序会在结束前自动发送 STOP。也可改一个有名称的输入框，再点击相邻的 **Apply**，完成你自己的单项实验。
5. 点击 **Save selected lesson**，再点击 **Open saved result**。桌面在 `outputs/example-24-YYYYMMDD-HHMMSS-microseconds/` 下显示真实的完整结果目录。在 `report.html` 找到本案例、读回值与质量。卡片显示最后值和 **Recorded range（记录范围）**；步骤以 STOP 结束时，最后的输出 ACK 可能为零。通过 **Scalar CSV** 链接（`scalars.csv`）查找先前各步数值，通过目录中的 `commands.jsonl` 查看请求，并记下完整目录。保存报错不代表已有结果。
6. 点击 **STOP**，有相应状态时等到输出已禁用、停止已确认；再点击 **Stop simulation**。重新打开已保存结果。打开 HTML 报告不会发送设备请求。

网页用于阅读，链接不会启动桌面或发送控制。这里仅使用本机模拟器，无需板卡或接线。

### 精确示例与观察结果


**输出使能：本示例无需使能。**

#### 把厘米换算为距离及回波时间

| 步骤 | Apply example 发出的请求 | 预期软件观察 |
| --- | --- | --- |
| 1 | 超声距离上限 (`RANGE:MAX`) → `4`; 合成目标距离 (`SIM:INPUT`) → `100` | 约 0.5 s 后：合成距离 (`DISTANCE`) = `1`; 推算回波往返时间 (`ECHO:TIME`) ≈ `0.0058309037900874635` ± 1e-09. 设4m上限及100cm测试量；预期1m、约5.83ms。 |
| 2 | 合成目标距离 (`SIM:INPUT`) → `500` | 约 0.5 s 后：合成距离 (`DISTANCE`) = `4`; 推算回波往返时间 (`ECHO:TIME`) ≈ `0.023323615160349854` ± 1e-09. 输入500cm；距离裁剪为4m，回波约23.32ms。 |
| 3 | 合成目标距离 (`SIM:INPUT`) → `100` | 约 0.5 s 后：合成距离 (`DISTANCE`) = `1`. 恢复100cm。 |


### 下次可自行修改的控件

| 控件 | 允许范围/选项 | 单位 | 含义 |
| --- | --- | --- | --- |
| 合成目标距离 (`SIM:INPUT`) | 0 … 1000 | cm | 模型距离=min(RANGE:MAX,max(0,输入/100)) 米；回波时间=2×距离/343 秒；不合成声学超时或目标物理过程。 |
| 超声距离上限 (`RANGE:MAX`) | 0.01 … 10 | m |  |
| 近距离参考（仅保存） (`NEAR:THRESHOLD`) | 0 … 10 | m | 接受的参考参数；此模型没有近距／报警输出或阈值比较。 |
| 采样间隔 (`SAMPLE:PERIOD`) | 0.05 … 10 | s | 示例假定0.2秒采样；有效采样不快于此间隔。 |
| 采集请求 (`ACQ:ENABLE`) | 暂停 (`0`); 采集 (`1`) |  |  |
| 合成样本故障 (`SIM:FAULT`) | 正常 (`normal`); 冻结 (`freeze`); 畸形 (`malformed`); 断连 (`disconnect`) |  | 冻结保持样本并最终老化为STALE；畸形使无效；断连还停止输出。恢复正常不会重新使能输出。 |

### 这些数值表示什么

| 读回值 | 单位 | 模型/公式 | 解释 | 证据类别 |
| --- | --- | --- | --- | --- |
| 合成距离 (`DISTANCE`) | m | 超声：clamp(输入/100,0,RANGE:MAX) m；ToF：max(0,4×输入) mm | 模型距离，并非实物回波／测距证据；注意所显示单位。 | synthetic_sample |
| 推算回波往返时间 (`ECHO:TIME`) | s | 2×DISTANCE/343 | 使用固定声速343 m/s推算；并非独立计时的脉冲。 | synthetic_sample |
| 已接受超声上限 (`RANGE:MAX`) | m | 配置的米制上限 | 模型裁剪设置，并非已验证传感器量程。 | accepted_configuration |
| 采样质量 (`QUALITY`) |  | 正常→GOOD；冻结并超过时限→STALE；畸形→INVALID；断连→DISCONNECTED | 合成新鲜度与故障状态；不能认证硬件。 | synthetic_sample |

### 看不到预期结果时

先检查已连接、数据新鲜。确认 **Load example** 之后又点了 **Apply example**，需要时已使能输出。阅读界面失败信息；请求值与 ACK 是两个概念。STOP 或重启后必须重新明确使能。改变实验前先保存失败证据，不要把其他案例或运行的 PASS 当成本次结果。

以上判据是自主编写的合成模型预期行为。ACK 是模拟驱动确认，不是独立实物测量。本页不提供已核实的实物接线、引脚分配、模块身份或 WAGO 寄存器表；连接真实设备前必须另行核实。

[返回学习路线](<../../site/more-examples_zh.html>) · [早期完整案例参考](<../../site/lesson-24_zh.html>) · [可编辑路线源码](<../../docs/content/MORE_EXAMPLES_ZH.md>)

B6 · GPIO trigger/echo timing

### 学习目标

给出往返计时方程及环境假设；源3m不是已验证量程。

### 原理与计算示例

脉冲回波超声测距满足 距离 = 声速 × 回波时间 / 2。假定声速为 343 m/s，1 ms 往返对应 0.1715 m。缺失回波应超时，不能变成零距离。温度、目标几何、盲区与回波电平需按准确型号核实。

### 前提与器材

模拟只需要本版本和兼容 Python 环境，无需板卡或源笔记本。后续实物器材暂定为已识别的超声波测距模块、合适控制器或接口、已核实供电，以及所需驱动或电平转换。准确元件型号与额定值尚未核实。

### 来源与静态阅读

来源引用: `24.超声波传感器距离检测.ipynb`. 原始来源 SHA256:

`69b4ab680c845bc18a644e6beeceb80931c0257d7af7c53ad6d486073c85e064`

echo17、trigger18、最大距离3m、阈值0.2m，输出cm，间隔0.3s。

- 本次静态阅读未确认其他缺陷；不代表代码正确性认证。

### 连接与资源分配

实物接线草案  准确设备尚未核实. 这些值来自提供的源码，不是批准线表。必须按准确板卡核对 BCM 与物理针脚编号。在分配共享管脚、地址、功率和接口所有权之前，不能同时连接多个课程。

| 接口 | 来源引用 |
| --- | --- |
| 源码中的 BCM GPIO | 17, 18 |
| 源码明确的 I²C 地址 | 未明确记录 |
| 源码中的 ADC 通道 | 未明确记录 |

核对传感器型号及回波电压兼容性/电平转换；计时采集在 Pi/设备端完成。

### PV 参考 

SIM: `TRAIN:SIM:KIT:24:`  HW: `TRAIN:HW:KIT:24:`

公共设备、输出元数据和模拟控制见手册与 PV 搜索。下表为本案例目录中的通道。硬件命名空间为后续已核实后端预留。

| 后缀 | 类型 | 访问 | 单位 | 含义与限值 |
| --- | --- | --- | --- | --- |
| `DISTANCE` | float | ro | m | sample |
| `ECHO:TIME` | float | ro | s | sample |
| `RANGE:MAX` | float | rw | m | configured parameter 0.01 .. 10 |
| `NEAR:THRESHOLD` | float | rw | m | configured parameter 0 .. 10 |

### 模拟操作

1. 运行 `doctor`，校验 `examples/sim.json`，再执行 `python -m epics_lab run --desktop`。
2. 选择案例 24，确认 SIM 模式、连接、质量及最后有效样本的年龄。
3. 观察基线。输入课程使用合成输入或按键控制；输出课程先明确使能，再修改允许范围内请求并比较确认。类型与限值见表。
4. 按下表练习正常场景。通过 `record` 或桌面操作保存，使用 `report` 重新打开，检查配置、质量、样本与输出位置。
5. 恢复 normal 故障状态，输出课程请求 STOP，停止记录并关闭本实例拥有的模拟器。

### 故障练习与结束清理

使用 `SIM:FAULT` 选择 `freeze`、`disconnect`、`malformed`，之后恢复 `normal`。冻结保留最后成功时间戳，超过配置阈值后陈旧；失联必须显示失联质量。无效值应被拒绝，不能把旧确认当作新接受。`SIM:DELAY` 用于有界延迟。输出在重连后需要明确重新使能。这里的场景是待执行程序，不是已有通过证书。

| 场景 | 步骤 |
| --- | --- |
| normal | 模拟若干距离及近距阈值，并验证单位换算。 |
| invalid | 无回波、回波卡死、越界及超时不得成为有效零距离。 |
| stale | 冻结成功采样；超过配置时限后 QUALITY 为 STALE，时间戳不再推进。 |
| disconnect | 注入适配器失联；标记 DISCONNECTED，不再发布新的有效采样，再验证有限重试及重连。 |
| limits | 拒绝无效采样参数；本案例仅采集，无执行器限值测试。 |
| stop | 本课无执行器；暂停采集须标记 PAUSED，并保留最后有效采样时间戳。 |

### 验收记录

分别记录模拟输入、预期值和观察值，IOC 读写监视与时间戳，界面任务、保存和重开，双语内容和每种格式渲染。链接实际验证文件，未执行项目标为未测试。

实物记录仍未完成。填写准确设备和固件、已批准线表、供电、操作者和日期、参考仪器、容差、实测结果与证据路径。在批准可用范围内对比多个实测目标距离，包含无目标及停止采集。

### 可编辑实物接线记录——草案

下表仅转录源码观察，不能批准任何接线。实物使用前逐项填写目标端子、物理针脚、方向、电压域、供电/地、驱动级、总线所有权、参考图与核实人员。这里不推断电源与接地。

| 源码观察 | 准确目标端子 | 编号体系 | 方向/电平 | 核实证据 |
| --- | --- | --- | --- | --- |
| BCM 17 | 未核实——填写准确设备 | BCM；物理针脚未核实 | 未核实——填写准确设备 | 未核实——填写准确设备 |
| BCM 18 | 未核实——填写准确设备 | BCM；物理针脚未核实 | 未核实——填写准确设备 | 未核实——填写准确设备 |

### 来源与更新记录

手册 ID：`kit-24`。来源哈希随本 ID 保存在[目录](<../CATALOGUE.json>)。修改下列已维护来源或代码元数据后重建；不能通过修改生成手册来改变设备行为。

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 33. 套件案例 25：DS18B20 温度 {#manual-kit-25}

手册版本 2026-10-25.1。本手册用于模拟学习与参考。实际 IOC/客户端检查、文档页面检查与实物调试各自保留独立证据，请查阅当前交接和验证记录。合成模型观察与 ACK 不是独立实物测量。

改变探头温度并注入CRC失败

### 做完一个完整实验

1. 在本版本目录打开 **Start_Kit_Examples.command**。在课程选择框选 **案例 25**，点击 **Start simulation**，等到 **SIM** 数据已连接且新鲜。
2. 在示例选择框选一个有名称的示例。点击 **Load example**：只填入有名称的控件，不发送设备请求。
3. 如果本页说明示例需要使能输出，点击 **Enable outputs**。载入示例不会自动使能。
4. 点击一次 **Apply example**。程序发送下面列出的有界步骤，等待预期观察，并按模型判据显示 **PASS** 或 **FAIL**。运行时观察数值；界面显示可能四舍五入，自动检查则使用下表的精确容差。如果步骤列出 STOP，程序会在结束前自动发送 STOP。也可改一个有名称的输入框，再点击相邻的 **Apply**，完成你自己的单项实验。
5. 点击 **Save selected lesson**，再点击 **Open saved result**。桌面在 `outputs/example-25-YYYYMMDD-HHMMSS-microseconds/` 下显示真实的完整结果目录。在 `report.html` 找到本案例、读回值与质量。卡片显示最后值和 **Recorded range（记录范围）**；步骤以 STOP 结束时，最后的输出 ACK 可能为零。通过 **Scalar CSV** 链接（`scalars.csv`）查找先前各步数值，通过目录中的 `commands.jsonl` 查看请求，并记下完整目录。保存报错不代表已有结果。
6. 点击 **STOP**，有相应状态时等到输出已禁用、停止已确认；再点击 **Stop simulation**。重新打开已保存结果。打开 HTML 报告不会发送设备请求。

网页用于阅读，链接不会启动桌面或发送控制。这里仅使用本机模拟器，无需板卡或接线。

### 精确示例与观察结果


**输出使能：本示例无需使能。**

#### 改变探头温度并注入CRC失败

| 步骤 | Apply example 发出的请求 | 预期软件观察 |
| --- | --- | --- |
| 1 | 合成温度 (`SIM:INPUT`) → `18` | 约 0.5 s 后：合成温度 (`TEMP`) = `18`; 合成探头标识 (`SENSOR:ID`) = `SIM-28-000001`; 合成 CRC 标志 (`CRC:OK`) = `1`. 输入18°C；查看固定模拟探头ID及CRC标志。 |
| 2 | 合成温度 (`SIM:INPUT`) → `32` | 约 0.5 s 后：合成温度 (`TEMP`) = `32`. 输入32°C后注入畸形数据；温度保留，质量为INVALID、CRC为0。 |
| 3 | 合成样本故障 (`SIM:FAULT`) → `malformed` | 约 0.5 s 后：采样质量 (`QUALITY`) = `INVALID`; 合成 CRC 标志 (`CRC:OK`) = `0`. 注入畸形样本。 |
| 4 | 合成样本故障 (`SIM:FAULT`) → `normal`; 合成温度 (`SIM:INPUT`) → `25` | 约 0.5 s 后：合成温度 (`TEMP`) = `25`; 采样质量 (`QUALITY`) = `GOOD`; 合成 CRC 标志 (`CRC:OK`) = `1`. 恢复正常采样及25°C，保存恢复过程。 |


### 下次可自行修改的控件

| 控件 | 允许范围/选项 | 单位 | 含义 |
| --- | --- | --- | --- |
| 合成温度 (`SIM:INPUT`) | -40 … 80 | degC | 直接设置 TEMP。其他通道继续各自的确定性时间函数；不设置湿度、气压、加速度或独立摇杆轴。 |
| 采样间隔 (`SAMPLE:PERIOD`) | 0.05 … 10 | s | 示例假定0.2秒采样；有效采样不快于此间隔。 |
| 采集请求 (`ACQ:ENABLE`) | 暂停 (`0`); 采集 (`1`) |  |  |
| 合成样本故障 (`SIM:FAULT`) | 正常 (`normal`); 冻结 (`freeze`); 畸形 (`malformed`); 断连 (`disconnect`) |  | 冻结保持样本并最终老化为STALE；畸形使无效；断连还停止输出。恢复正常不会重新使能输出。 |

### 这些数值表示什么

| 读回值 | 单位 | 模型/公式 | 解释 | 证据类别 |
| --- | --- | --- | --- | --- |
| 合成温度 (`TEMP`) | degC | 直接以°C输入；案例17用 beta 分压公式；无强制输入时为25+5sin(t/10) | 合成样本或模型热敏推算温度，并非经标定探头读数。 | synthetic_sample |
| 合成探头标识 (`SENSOR:ID`) |  | SIM-28-000001 | 固定模拟器标识，并非发现的实物序列号。 | synthetic_sample |
| 合成 CRC 标志 (`CRC:OK`) |  | 正常采样→1；畸形故障→0 | 注入的解析有效标志；未进行1-wire实物CRC事务。 | synthetic_sample |
| 采样质量 (`QUALITY`) |  | 正常→GOOD；冻结并超过时限→STALE；畸形→INVALID；断连→DISCONNECTED | 合成新鲜度与故障状态；不能认证硬件。 | synthetic_sample |
| 有效采样次数 (`HEARTBEAT`) | count | 每次有效采样 +1 | 仅在采集使能且故障正常时增加。 | synthetic_sample |

### 看不到预期结果时

先检查已连接、数据新鲜。确认 **Load example** 之后又点了 **Apply example**，需要时已使能输出。阅读界面失败信息；请求值与 ACK 是两个概念。STOP 或重启后必须重新明确使能。改变实验前先保存失败证据，不要把其他案例或运行的 PASS 当成本次结果。

以上判据是自主编写的合成模型预期行为。ACK 是模拟驱动确认，不是独立实物测量。本页不提供已核实的实物接线、引脚分配、模块身份或 WAGO 寄存器表；连接真实设备前必须另行核实。

[返回学习路线](<../../site/more-examples_zh.html>) · [早期完整案例参考](<../../site/lesson-25_zh.html>) · [可编辑路线源码](<../../docs/content/MORE_EXAMPLES_ZH.md>)

B5 · Linux 1-wire sysfs

### 学习目标

将 overlay 设置作为明确安装步骤，记录 CRC、唯一身份及转换周期。

### 原理与计算示例

通过 Linux 1-wire 读取 DS18B20 时包含 CRC 结果与温度文本。只有配置的设备 ID、有效 CRC 和完整解析均满足后才能接受温度。损坏记录应保持无效质量，不能悄悄转换为 0 摄氏度。

### 前提与器材

模拟只需要本版本和兼容 Python 环境，无需板卡或源笔记本。后续实物器材暂定为已识别的DS18B20 温度模块、合适控制器或接口、已核实供电，以及所需驱动或电平转换。准确元件型号与额定值尚未核实。

### 来源与静态阅读

来源引用: `25.DS18B20温度传感器实验.ipynb`. 原始来源 SHA256:

`68da5b5ade0ad91207c29849b029e3b30f696b6ca6e20d0a6fc02fa1a7cc4248`

导入即 modprobe w1-gpio/w1-therm；扫描 /sys/bus/w1/devices，采用最后非主设备 ID，t/1000。

- 导入改变内核状态；忽略CRC；解析错误返回0；任意设备选择、重复读取且循环无休眠。

### 连接与资源分配

实物接线草案  准确设备尚未核实. 这些值来自提供的源码，不是批准线表。必须按准确板卡核对 BCM 与物理针脚编号。在分配共享管脚、地址、功率和接口所有权之前，不能同时连接多个课程。

| 接口 | 来源引用 |
| --- | --- |
| 源码中的 BCM GPIO | 未明确记录 |
| 源码明确的 I²C 地址 | 未明确记录 |
| 源码中的 ADC 通道 | 未明确记录 |

确认传感器类型、寄生/外供电拓扑、上拉及明确指定唯一 ID；笔记本未给出 overlay 管脚。

### PV 参考 

SIM: `TRAIN:SIM:KIT:25:`  HW: `TRAIN:HW:KIT:25:`

公共设备、输出元数据和模拟控制见手册与 PV 搜索。下表为本案例目录中的通道。硬件命名空间为后续已核实后端预留。

| 后缀 | 类型 | 访问 | 单位 | 含义与限值 |
| --- | --- | --- | --- | --- |
| `TEMP` | float | ro | degC | sample |
| `SENSOR:ID` | string | ro |  | sample |
| `CRC:OK` | enum | ro |  | sample |

### 模拟操作

1. 运行 `doctor`，校验 `examples/sim.json`，再执行 `python -m epics_lab run --desktop`。
2. 选择案例 25，确认 SIM 模式、连接、质量及最后有效样本的年龄。
3. 观察基线。输入课程使用合成输入或按键控制；输出课程先明确使能，再修改允许范围内请求并比较确认。类型与限值见表。
4. 按下表练习正常场景。通过 `record` 或桌面操作保存，使用 `report` 重新打开，检查配置、质量、样本与输出位置。
5. 恢复 normal 故障状态，输出课程请求 STOP，停止记录并关闭本实例拥有的模拟器。

### 故障练习与结束清理

使用 `SIM:FAULT` 选择 `freeze`、`disconnect`、`malformed`，之后恢复 `normal`。冻结保留最后成功时间戳，超过配置阈值后陈旧；失联必须显示失联质量。无效值应被拒绝，不能把旧确认当作新接受。`SIM:DELAY` 用于有界延迟。输出在重连后需要明确重新使能。这里的场景是待执行程序，不是已有通过证书。

| 场景 | 步骤 |
| --- | --- |
| normal | 解析正温、负温及有效0°C文件并检查 CRC 元数据。 |
| invalid | 缺失/短文件、CRC失败、不可解析载荷须为无效，不能变为有效0°C。 |
| stale | 冻结成功采样；超过配置时限后 QUALITY 为 STALE，时间戳不再推进。 |
| disconnect | 注入适配器失联；标记 DISCONNECTED，不再发布新的有效采样，再验证有限重试及重连。 |
| limits | 拒绝无效采样参数；本案例仅采集，无执行器限值测试。 |
| stop | 本课无执行器；暂停采集须标记 PAUSED，并保留最后有效采样时间戳。 |

### 验收记录

分别记录模拟输入、预期值和观察值，IOC 读写监视与时间戳，界面任务、保存和重开，双语内容和每种格式渲染。链接实际验证文件，未执行项目标为未测试。

实物记录仍未完成。填写准确设备和固件、已批准线表、供电、操作者和日期、参考仪器、容差、实测结果与证据路径。核实选定 ID，以参考仪表比较稳定温度，验证同一设备重连。

### 可编辑实物接线记录——草案

下表仅转录源码观察，不能批准任何接线。实物使用前逐项填写目标端子、物理针脚、方向、电压域、供电/地、驱动级、总线所有权、参考图与核实人员。这里不推断电源与接地。

| 源码观察 | 准确目标端子 | 编号体系 | 方向/电平 | 核实证据 |
| --- | --- | --- | --- | --- |
| 未核实——填写准确设备 | 未核实——填写准确设备 | 未核实——填写准确设备 | 未核实——填写准确设备 | 未核实——填写准确设备 |

### 来源与更新记录

手册 ID：`kit-25`。来源哈希随本 ID 保存在[目录](<../CATALOGUE.json>)。修改下列已维护来源或代码元数据后重建；不能通过修改生成手册来改变设备行为。

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 34. 套件案例 26：旋转编码器 {#manual-kit-26}

手册版本 2026-10-25.1。本手册用于模拟学习与参考。实际 IOC/客户端检查、文档页面检查与实物调试各自保留独立证据，请查阅当前交接和验证记录。合成模型观察与 ACK 不是独立实物测量。

累计反向步数、保持并清零

### 做完一个完整实验

1. 在本版本目录打开 **Start_Kit_Examples.command**。在课程选择框选 **案例 26**，点击 **Start simulation**，等到 **SIM** 数据已连接且新鲜。
2. 在示例选择框选一个有名称的示例。点击 **Load example**：只填入有名称的控件，不发送设备请求。
3. 如果本页说明示例需要使能输出，点击 **Enable outputs**。载入示例不会自动使能。
4. 点击一次 **Apply example**。程序发送下面列出的有界步骤，等待预期观察，并按模型判据显示 **PASS** 或 **FAIL**。运行时观察数值；界面显示可能四舍五入，自动检查则使用下表的精确容差。如果步骤列出 STOP，程序会在结束前自动发送 STOP。也可改一个有名称的输入框，再点击相邻的 **Apply**，完成你自己的单项实验。
5. 点击 **Save selected lesson**，再点击 **Open saved result**。桌面在 `outputs/example-26-YYYYMMDD-HHMMSS-microseconds/` 下显示真实的完整结果目录。在 `report.html` 找到本案例、读回值与质量。卡片显示最后值和 **Recorded range（记录范围）**；步骤以 STOP 结束时，最后的输出 ACK 可能为零。通过 **Scalar CSV** 链接（`scalars.csv`）查找先前各步数值，通过目录中的 `commands.jsonl` 查看请求，并记下完整目录。保存报错不代表已有结果。
6. 点击 **STOP**，有相应状态时等到输出已禁用、停止已确认；再点击 **Stop simulation**。重新打开已保存结果。打开 HTML 报告不会发送设备请求。

网页用于阅读，链接不会启动桌面或发送控制。这里仅使用本机模拟器，无需板卡或接线。

### 精确示例与观察结果


**输出使能：本示例无需使能。**

#### 累计反向步数、保持并清零

| 步骤 | Apply example 发出的请求 | 预期软件观察 |
| --- | --- | --- |
| 1 | 每次有效采样的编码器增量 (`SIM:INPUT`) → `0`; 清零编码器计数 (`COUNT:RESET`) → `1` | 约 0.5 s 后：合成编码器位置计数 (`COUNT`) = `0`. 把测试量保持0并清零计数。 |
| 2 | 每次有效采样的编码器增量 (`SIM:INPUT`) → `-2` | 约 0.5 s 后：合成编码器位置计数 (`COUNT`) ≤ `-2`; 模型方向码 (`DIRECTION`) = `0`. 每次有效采样输入-2；计数变负、方向0。 |
| 3 | 每次有效采样的编码器增量 (`SIM:INPUT`) → `0` | 约 0.5 s 后：合成编码器位置计数 (`COUNT`) ≤ `-2`. 输入0保持；计数保持负值。这是每样本增量，并非绝对角度。 |
| 4 | 清零编码器计数 (`COUNT:RESET`) → `1` | 约 0.5 s 后：合成编码器位置计数 (`COUNT`) = `0`. 测试量为0时清零，得到精确零值。 |


### 下次可自行修改的控件

| 控件 | 允许范围/选项 | 单位 | 含义 |
| --- | --- | --- | --- |
| 每次有效采样的编码器增量 (`SIM:INPUT`) | -10 … 10 | count/sample | 保持期间每次有效采样累加 int(输入)。不是绝对角度或一次点击脉冲；设为 0 才停止累加。输入>=0 时方向为 1，否则为 0。未模拟 BUTTON。 |
| 清零编码器计数 (`COUNT:RESET`) | 0 … 1 |  | 清零前把增量设为 0，否则下次采样立即继续累加。 |
| 采样间隔 (`SAMPLE:PERIOD`) | 0.05 … 10 | s | 示例假定0.2秒采样；有效采样不快于此间隔。 |
| 采集请求 (`ACQ:ENABLE`) | 暂停 (`0`); 采集 (`1`) |  |  |
| 合成样本故障 (`SIM:FAULT`) | 正常 (`normal`); 冻结 (`freeze`); 畸形 (`malformed`); 断连 (`disconnect`) |  | 冻结保持样本并最终老化为STALE；畸形使无效；断连还停止输出。恢复正常不会重新使能输出。 |

### 这些数值表示什么

| 读回值 | 单位 | 模型/公式 | 解释 | 证据类别 |
| --- | --- | --- | --- | --- |
| 合成编码器位置计数 (`COUNT`) | count | 每次有效采样+int(输入)；COUNT:RESET在下次采样前置0 | 累计测试增量，并非实物转轴反馈。 | synthetic_sample |
| 模型方向码 (`DIRECTION`) |  | 摇杆：中=0／高=1／低=2；编码器：输入>=0→1；风扇：ACK>=0→1 | 案例特定的合成状态；零速风扇与保持中的编码器报 1。 | synthetic_sample |
| 编码器按键（未模拟） (`BUTTON`) |  | 保持初值0 | 占位通道；SIM:PRESS不更新此字段。 | synthetic_sample |
| 采样质量 (`QUALITY`) |  | 正常→GOOD；冻结并超过时限→STALE；畸形→INVALID；断连→DISCONNECTED | 合成新鲜度与故障状态；不能认证硬件。 | synthetic_sample |

### 看不到预期结果时

先检查已连接、数据新鲜。确认 **Load example** 之后又点了 **Apply example**，需要时已使能输出。阅读界面失败信息；请求值与 ACK 是两个概念。STOP 或重启后必须重新明确使能。改变实验前先保存失败证据，不要把其他案例或运行的 PASS 当成本次结果。

以上判据是自主编写的合成模型预期行为。ACK 是模拟驱动确认，不是独立实物测量。本页不提供已核实的实物接线、引脚分配、模块身份或 WAGO 寄存器表；连接真实设备前必须另行核实。

[返回学习路线](<../../site/more-examples_zh.html>) · [早期完整案例参考](<../../site/lesson-26_zh.html>) · [可编辑路线源码](<../../docs/content/MORE_EXAMPLES_ZH.md>)

B6 · GPIO quadrature + button

### 学习目标

说明正交解码、计数边界、事件时序及复位语义。

### 原理与计算示例

正交编码器有两路相移数字信号。明确的跳变表决定方向与增量。跳态或不可能的转换应计错或拒绝。只有明确每转脉冲数、边沿倍频与齿轮比后，计数才能换算成角度。

### 前提与器材

模拟只需要本版本和兼容 Python 环境，无需板卡或源笔记本。后续实物器材暂定为已识别的旋转编码器模块、合适控制器或接口、已核实供电，以及所需驱动或电平转换。准确元件型号与额定值尚未核实。

### 来源与静态阅读

来源引用: `26.旋转编码器实验.ipynb`. 原始来源 SHA256:

`348eb13965cf9d423cdc2e3320ea811852ee8f4cd6eb08eca96df9388785951e`

A17/B18、按键27；源0.1s轮询，累加 encoder.steps 后清零，按键复位。

- 本次静态阅读未确认其他缺陷；不代表代码正确性认证。

### 连接与资源分配

实物接线草案  准确设备尚未核实. 这些值来自提供的源码，不是批准线表。必须按准确板卡核对 BCM 与物理针脚编号。在分配共享管脚、地址、功率和接口所有权之前，不能同时连接多个课程。

| 接口 | 来源引用 |
| --- | --- |
| 源码中的 BCM GPIO | 17, 18, 27 |
| 源码明确的 I²C 地址 | 未明确记录 |
| 源码中的 ADC 通道 | 未明确记录 |

确认A/B/SW极性、上拉及每卡位步数，独占管脚；勿假设默认 max_steps 无上限。

### PV 参考 

SIM: `TRAIN:SIM:KIT:26:`  HW: `TRAIN:HW:KIT:26:`

公共设备、输出元数据和模拟控制见手册与 PV 搜索。下表为本案例目录中的通道。硬件命名空间为后续已核实后端预留。

| 后缀 | 类型 | 访问 | 单位 | 含义与限值 |
| --- | --- | --- | --- | --- |
| `COUNT` | integer | ro | count | sample |
| `DIRECTION` | enum | ro |  | sample |
| `BUTTON` | enum | ro |  | sample |
| `COUNT:RESET` | enum | wo |  | command 0 .. 1 |

### 模拟操作

1. 运行 `doctor`，校验 `examples/sim.json`，再执行 `python -m epics_lab run --desktop`。
2. 选择案例 26，确认 SIM 模式、连接、质量及最后有效样本的年龄。
3. 观察基线。输入课程使用合成输入或按键控制；输出课程先明确使能，再修改允许范围内请求并比较确认。类型与限值见表。
4. 按下表练习正常场景。通过 `record` 或桌面操作保存，使用 `report` 重新打开，检查配置、质量、样本与输出位置。
5. 恢复 normal 故障状态，输出课程请求 STOP，停止记录并关闭本实例拥有的模拟器。

### 故障练习与结束清理

使用 `SIM:FAULT` 选择 `freeze`、`disconnect`、`malformed`，之后恢复 `normal`。冻结保留最后成功时间戳，超过配置阈值后陈旧；失联必须显示失联质量。无效值应被拒绝，不能把旧确认当作新接受。`SIM:DELAY` 用于有界延迟。输出在重连后需要明确重新使能。这里的场景是待执行程序，不是已有通过证书。

| 场景 | 步骤 |
| --- | --- |
| normal | 回放正反正交序列及复位，避免丢计数。 |
| invalid | 测试非法跳变、抖动、复位竞争及快于轮询的突发。 |
| stale | 冻结成功采样；超过配置时限后 QUALITY 为 STALE，时间戳不再推进。 |
| disconnect | 注入适配器失联；标记 DISCONNECTED，不再发布新的有效采样，再验证有限重试及重连。 |
| limits | 拒绝无效采样参数；本案例仅采集，无执行器限值测试。 |
| stop | 本课无执行器；暂停采集须标记 PAUSED，并保留最后有效采样时间戳。 |

### 验收记录

分别记录模拟输入、预期值和观察值，IOC 读写监视与时间戳，界面任务、保存和重开，双语内容和每种格式渲染。链接实际验证文件，未执行项目标为未测试。

实物记录仍未完成。填写准确设备和固件、已批准线表、供电、操作者和日期、参考仪器、容差、实测结果与证据路径。手动计相等正反卡位并复位，记录符号及卡位比。

### 可编辑实物接线记录——草案

下表仅转录源码观察，不能批准任何接线。实物使用前逐项填写目标端子、物理针脚、方向、电压域、供电/地、驱动级、总线所有权、参考图与核实人员。这里不推断电源与接地。

| 源码观察 | 准确目标端子 | 编号体系 | 方向/电平 | 核实证据 |
| --- | --- | --- | --- | --- |
| BCM 17 | 未核实——填写准确设备 | BCM；物理针脚未核实 | 未核实——填写准确设备 | 未核实——填写准确设备 |
| BCM 18 | 未核实——填写准确设备 | BCM；物理针脚未核实 | 未核实——填写准确设备 | 未核实——填写准确设备 |
| BCM 27 | 未核实——填写准确设备 | BCM；物理针脚未核实 | 未核实——填写准确设备 | 未核实——填写准确设备 |

### 来源与更新记录

手册 ID：`kit-26`。来源哈希随本 ID 保存在[目录](<../CATALOGUE.json>)。修改下列已维护来源或代码元数据后重建；不能通过修改生成手册来改变设备行为。

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 35. 套件案例 27：DHT11 温湿度 {#manual-kit-27}

手册版本 2026-10-25.1。本手册用于模拟学习与参考。实际 IOC/客户端检查、文档页面检查与实物调试各自保留独立证据，请查阅当前交接和验证记录。合成模型观察与 ACK 不是独立实物测量。

改变温度，湿度按时间变化

### 做完一个完整实验

1. 在本版本目录打开 **Start_Kit_Examples.command**。在课程选择框选 **案例 27**，点击 **Start simulation**，等到 **SIM** 数据已连接且新鲜。
2. 在示例选择框选一个有名称的示例。点击 **Load example**：只填入有名称的控件，不发送设备请求。
3. 如果本页说明示例需要使能输出，点击 **Enable outputs**。载入示例不会自动使能。
4. 点击一次 **Apply example**。程序发送下面列出的有界步骤，等待预期观察，并按模型判据显示 **PASS** 或 **FAIL**。运行时观察数值；界面显示可能四舍五入，自动检查则使用下表的精确容差。如果步骤列出 STOP，程序会在结束前自动发送 STOP。也可改一个有名称的输入框，再点击相邻的 **Apply**，完成你自己的单项实验。
5. 点击 **Save selected lesson**，再点击 **Open saved result**。桌面在 `outputs/example-27-YYYYMMDD-HHMMSS-microseconds/` 下显示真实的完整结果目录。在 `report.html` 找到本案例、读回值与质量。卡片显示最后值和 **Recorded range（记录范围）**；步骤以 STOP 结束时，最后的输出 ACK 可能为零。通过 **Scalar CSV** 链接（`scalars.csv`）查找先前各步数值，通过目录中的 `commands.jsonl` 查看请求，并记下完整目录。保存报错不代表已有结果。
6. 点击 **STOP**，有相应状态时等到输出已禁用、停止已确认；再点击 **Stop simulation**。重新打开已保存结果。打开 HTML 报告不会发送设备请求。

网页用于阅读，链接不会启动桌面或发送控制。这里仅使用本机模拟器，无需板卡或接线。

### 精确示例与观察结果


**输出使能：本示例无需使能。**

#### 改变温度，湿度按时间变化

| 步骤 | Apply example 发出的请求 | 预期软件观察 |
| --- | --- | --- |
| 1 | 合成温度 (`SIM:INPUT`) → `18` | 约 0.5 s 后：合成温度 (`TEMP`) = `18`; 合成相对湿度 (`HUMIDITY`) ≥ `40`; 合成相对湿度 (`HUMIDITY`) ≤ `60`. 输入18°C；湿度继续独立的40..60%RH时间函数。 |
| 2 | 合成温度 (`SIM:INPUT`) → `32` | 约 0.5 s 后：合成温度 (`TEMP`) = `32`; 读取失败数（未累计） (`READ:FAILURES`) = `0`. 输入32°C；不合成与湿度或失败计数的关系。 |
| 3 | 合成温度 (`SIM:INPUT`) → `25` | 约 0.5 s 后：合成温度 (`TEMP`) = `25`. 恢复25°C。 |


### 下次可自行修改的控件

| 控件 | 允许范围/选项 | 单位 | 含义 |
| --- | --- | --- | --- |
| 合成温度 (`SIM:INPUT`) | -40 … 80 | degC | 直接设置 TEMP。其他通道继续各自的确定性时间函数；不设置湿度、气压、加速度或独立摇杆轴。 |
| 采样间隔 (`SAMPLE:PERIOD`) | 0.05 … 10 | s | 示例假定0.2秒采样；有效采样不快于此间隔。 |
| 采集请求 (`ACQ:ENABLE`) | 暂停 (`0`); 采集 (`1`) |  |  |
| 合成样本故障 (`SIM:FAULT`) | 正常 (`normal`); 冻结 (`freeze`); 畸形 (`malformed`); 断连 (`disconnect`) |  | 冻结保持样本并最终老化为STALE；畸形使无效；断连还停止输出。恢复正常不会重新使能输出。 |

### 这些数值表示什么

| 读回值 | 单位 | 模型/公式 | 解释 | 证据类别 |
| --- | --- | --- | --- | --- |
| 合成温度 (`TEMP`) | degC | 直接以°C输入；案例17用 beta 分压公式；无强制输入时为25+5sin(t/10) | 合成样本或模型热敏推算温度，并非经标定探头读数。 | synthetic_sample |
| 合成相对湿度 (`HUMIDITY`) | %RH | 50+10sin(t/5) | 独立于温度输入的时间函数；并非湿空气模型。 | synthetic_sample |
| 读取失败数（未累计） (`READ:FAILURES`) | count | 保持初值0 | 故障状态由QUALITY显示；此模型不增加此占位计数。 | synthetic_sample |
| 采样质量 (`QUALITY`) |  | 正常→GOOD；冻结并超过时限→STALE；畸形→INVALID；断连→DISCONNECTED | 合成新鲜度与故障状态；不能认证硬件。 | synthetic_sample |

### 看不到预期结果时

先检查已连接、数据新鲜。确认 **Load example** 之后又点了 **Apply example**，需要时已使能输出。阅读界面失败信息；请求值与 ACK 是两个概念。STOP 或重启后必须重新明确使能。改变实验前先保存失败证据，不要把其他案例或运行的 PASS 当成本次结果。

以上判据是自主编写的合成模型预期行为。ACK 是模拟驱动确认，不是独立实物测量。本页不提供已核实的实物接线、引脚分配、模块身份或 WAGO 寄存器表；连接真实设备前必须另行核实。

[返回学习路线](<../../site/more-examples_zh.html>) · [早期完整案例参考](<../../site/lesson-27_zh.html>) · [可编辑路线源码](<../../docs/content/MORE_EXAMPLES_ZH.md>)

B5 · GPIO DHT timing

### 学习目标

说明最小采样间隔、重试次数及样本有效性。

### 原理与计算示例

DHT11 通过定时数字帧提供温湿度。应遵守型号规定的最小读取间隔、校验帧并记录失败次数。最后有效值超龄后应标记陈旧，不能把旧值显示为新测量。

### 前提与器材

模拟只需要本版本和兼容 Python 环境，无需板卡或源笔记本。后续实物器材暂定为已识别的DHT11 温湿度模块、合适控制器或接口、已核实供电，以及所需驱动或电平转换。准确元件型号与额定值尚未核实。

### 来源与静态阅读

来源引用: `27.湿度传感器检测实验.ipynb`. 原始来源 SHA256:

`aef3bab5dd1fc25394c06f0a5c797e2ffb8bbcb55581dd92871c279abb37b672`

adafruit_dht.DHT11(board.D17)，间隔2s，RuntimeError重试。

- 异常分支用未定义 dhtDevice，而非 makerobo_dhtDevice；缺少关闭清理。

### 连接与资源分配

实物接线草案  准确设备尚未核实. 这些值来自提供的源码，不是批准线表。必须按准确板卡核对 BCM 与物理针脚编号。在分配共享管脚、地址、功率和接口所有权之前，不能同时连接多个课程。

| 接口 | 来源引用 |
| --- | --- |
| 源码中的 BCM GPIO | 17 |
| 源码明确的 I²C 地址 | 未明确记录 |
| 源码中的 ADC 通道 | 未明确记录 |

核实DHT11身份、供电/逻辑、上拉及准确Pi/系统上的库计时支持。

### PV 参考 

SIM: `TRAIN:SIM:KIT:27:`  HW: `TRAIN:HW:KIT:27:`

公共设备、输出元数据和模拟控制见手册与 PV 搜索。下表为本案例目录中的通道。硬件命名空间为后续已核实后端预留。

| 后缀 | 类型 | 访问 | 单位 | 含义与限值 |
| --- | --- | --- | --- | --- |
| `TEMP` | float | ro | degC | sample |
| `HUMIDITY` | float | ro | %RH | sample |
| `READ:FAILURES` | integer | ro | count | sample |

### 模拟操作

1. 运行 `doctor`，校验 `examples/sim.json`，再执行 `python -m epics_lab run --desktop`。
2. 选择案例 27，确认 SIM 模式、连接、质量及最后有效样本的年龄。
3. 观察基线。输入课程使用合成输入或按键控制；输出课程先明确使能，再修改允许范围内请求并比较确认。类型与限值见表。
4. 按下表练习正常场景。通过 `record` 或桌面操作保存，使用 `report` 重新打开，检查配置、质量、样本与输出位置。
5. 恢复 normal 故障状态，输出课程请求 STOP，停止记录并关闭本实例拥有的模拟器。

### 故障练习与结束清理

使用 `SIM:FAULT` 选择 `freeze`、`disconnect`、`malformed`，之后恢复 `normal`。冻结保留最后成功时间戳，超过配置阈值后陈旧；失联必须显示失联质量。无效值应被拒绝，不能把旧确认当作新接受。`SIM:DELAY` 用于有界延迟。输出在重连后需要明确重新使能。这里的场景是待执行程序，不是已有通过证书。

| 场景 | 步骤 |
| --- | --- |
| normal | 有效温湿度采样及短暂错误后的重试恢复。 |
| invalid | 校验/计时错误、不可能湿度及过快采样须维持无效质量。 |
| stale | 冻结成功采样；超过配置时限后 QUALITY 为 STALE，时间戳不再推进。 |
| disconnect | 注入适配器失联；标记 DISCONNECTED，不再发布新的有效采样，再验证有限重试及重连。 |
| limits | 拒绝无效采样参数；本案例仅采集，无执行器限值测试。 |
| stop | 本课无执行器；暂停采集须标记 PAUSED，并保留最后有效采样时间戳。 |

### 验收记录

分别记录模拟输入、预期值和观察值，IOC 读写监视与时间戳，界面任务、保存和重开，双语内容和每种格式渲染。链接实际验证文件，未执行项目标为未测试。

实物记录仍未完成。填写准确设备和固件、已批准线表、供电、操作者和日期、参考仪器、容差、实测结果与证据路径。在稳定环境以数据手册容差与参考仪表对比，观察断连恢复。

### 可编辑实物接线记录——草案

下表仅转录源码观察，不能批准任何接线。实物使用前逐项填写目标端子、物理针脚、方向、电压域、供电/地、驱动级、总线所有权、参考图与核实人员。这里不推断电源与接地。

| 源码观察 | 准确目标端子 | 编号体系 | 方向/电平 | 核实证据 |
| --- | --- | --- | --- | --- |
| BCM 17 | 未核实——填写准确设备 | BCM；物理针脚未核实 | 未核实——填写准确设备 | 未核实——填写准确设备 |

### 来源与更新记录

手册 ID：`kit-27`。来源哈希随本 ID 保存在[目录](<../CATALOGUE.json>)。修改下列已维护来源或代码元数据后重建；不能通过修改生成手册来改变设备行为。

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 36. 套件案例 28：红外避障开关 {#manual-kit-28}

手册版本 2026-10-25.1。本手册用于模拟学习与参考。实际 IOC/客户端检查、文档页面检查与实物调试各自保留独立证据，请查阅当前交接和验证记录。合成模型观察与 ACK 不是独立实物测量。

引入再移除虚拟障碍

### 做完一个完整实验

1. 在本版本目录打开 **Start_Kit_Examples.command**。在课程选择框选 **案例 28**，点击 **Start simulation**，等到 **SIM** 数据已连接且新鲜。
2. 在示例选择框选一个有名称的示例。点击 **Load example**：只填入有名称的控件，不发送设备请求。
3. 如果本页说明示例需要使能输出，点击 **Enable outputs**。载入示例不会自动使能。
4. 点击一次 **Apply example**。程序发送下面列出的有界步骤，等待预期观察，并按模型判据显示 **PASS** 或 **FAIL**。运行时观察数值；界面显示可能四舍五入，自动检查则使用下表的精确容差。如果步骤列出 STOP，程序会在结束前自动发送 STOP。也可改一个有名称的输入框，再点击相邻的 **Apply**，完成你自己的单项实验。
5. 点击 **Save selected lesson**，再点击 **Open saved result**。桌面在 `outputs/example-28-YYYYMMDD-HHMMSS-microseconds/` 下显示真实的完整结果目录。在 `report.html` 找到本案例、读回值与质量。卡片显示最后值和 **Recorded range（记录范围）**；步骤以 STOP 结束时，最后的输出 ACK 可能为零。通过 **Scalar CSV** 链接（`scalars.csv`）查找先前各步数值，通过目录中的 `commands.jsonl` 查看请求，并记下完整目录。保存报错不代表已有结果。
6. 点击 **STOP**，有相应状态时等到输出已禁用、停止已确认；再点击 **Stop simulation**。重新打开已保存结果。打开 HTML 报告不会发送设备请求。

网页用于阅读，链接不会启动桌面或发送控制。这里仅使用本机模拟器，无需板卡或接线。

### 精确示例与观察结果


**输出使能：本示例无需使能。**

#### 引入再移除虚拟障碍

| 步骤 | Apply example 发出的请求 | 预期软件观察 |
| --- | --- | --- |
| 1 | 避障开关电平 (`SIM:INPUT`) → `0` | 约 0.5 s 后：避障激活 (`OBSTACLE`) = `0`. 输入未激活0，等待采到释放。 |
| 2 | 避障开关电平 (`SIM:INPUT`) → `1` | 约 0.5 s 后：避障激活 (`OBSTACLE`) = `1`. 输入激活1，保持到可见已采样激活状态。 |
| 3 | 避障开关电平 (`SIM:INPUT`) → `0` | 约 0.5 s 后：避障激活 (`OBSTACLE`) = `0`. 释放为0；保存完整的未激活→激活→未激活轨迹。 |


### 下次可自行修改的控件

| 控件 | 允许范围/选项 | 单位 | 含义 |
| --- | --- | --- | --- |
| 避障开关电平 (`SIM:INPUT`) | 关闭／未激活 (`0`); 开启／激活 (`1`) |  | 强制合成电平：0 未激活、1 激活。极性是教学约定，并非已核实接线。 |
| 最短有效边沿间隔 (`DEBOUNCE`) | 0 … 2 | s | 模型忽略间隔更短的状态变化；不合成触点波形。 |
| 采样间隔 (`SAMPLE:PERIOD`) | 0.05 … 10 | s | 示例假定0.2秒采样；有效采样不快于此间隔。 |
| 采集请求 (`ACQ:ENABLE`) | 暂停 (`0`); 采集 (`1`) |  |  |
| 合成样本故障 (`SIM:FAULT`) | 正常 (`normal`); 冻结 (`freeze`); 畸形 (`malformed`); 断连 (`disconnect`) |  | 冻结保持样本并最终老化为STALE；畸形使无效；断连还停止输出。恢复正常不会重新使能输出。 |

### 这些数值表示什么

| 读回值 | 单位 | 模型/公式 | 解释 | 证据类别 |
| --- | --- | --- | --- | --- |
| 避障激活 (`OBSTACLE`) |  | 强制输入>0→1；输入=0→0；可用时应用边沿间隔；PIR预热期间抑制 | 具有教学极性约定的合成电平，并非独立观察的传感器反馈。 | synthetic_sample |
| 已接受事件计数 (`EVENT:COUNT`) | count | 有效未激活→激活边沿 +1；声音案例在 RAW>THRESHOLD 且间隔>0.5 s 时增加 | 合成事件，并非独立观察的物理脉冲；STOP 不清零此计数。 | synthetic_sample |
| 采样质量 (`QUALITY`) |  | 正常→GOOD；冻结并超过时限→STALE；畸形→INVALID；断连→DISCONNECTED | 合成新鲜度与故障状态；不能认证硬件。 | synthetic_sample |
| 有效采样次数 (`HEARTBEAT`) | count | 每次有效采样 +1 | 仅在采集使能且故障正常时增加。 | synthetic_sample |

### 看不到预期结果时

先检查已连接、数据新鲜。确认 **Load example** 之后又点了 **Apply example**，需要时已使能输出。阅读界面失败信息；请求值与 ACK 是两个概念。STOP 或重启后必须重新明确使能。改变实验前先保存失败证据，不要把其他案例或运行的 PASS 当成本次结果。

以上判据是自主编写的合成模型预期行为。ACK 是模拟驱动确认，不是独立实物测量。本页不提供已核实的实物接线、引脚分配、模块身份或 WAGO 寄存器表；连接真实设备前必须另行核实。

[返回学习路线](<../../site/more-examples_zh.html>) · [早期完整案例参考](<../../site/lesson-28_zh.html>) · [可编辑路线源码](<../../docs/content/MORE_EXAMPLES_ZH.md>)

B4 · GPIO digital input

### 学习目标

说明比较器调整及其与测距传感器的区别。

### 原理与计算示例

红外避障板通过反射光阈值判断物体。二值避障指示受反射率、环境光与几何影响，不能直接测量绝对距离；应分别学习有效极性与事件过滤。

### 前提与器材

模拟只需要本版本和兼容 Python 环境，无需板卡或源笔记本。后续实物器材暂定为已识别的红外避障开关模块、合适控制器或接口、已核实供电，以及所需驱动或电平转换。准确元件型号与额定值尚未核实。

### 来源与静态阅读

来源引用: `28.红外避障传感器实验.ipynb`. 原始来源 SHA256:

`2560ce2e44212144379d4c7d687f5fdea476ea126453fe219c08cd81c243b48f`

Button17，pull_up=True；源仅激活时休眠1s。

- 非激活时无休眠，源可能忙循环，未明确清理输入。

### 连接与资源分配

实物接线草案  准确设备尚未核实. 这些值来自提供的源码，不是批准线表。必须按准确板卡核对 BCM 与物理针脚编号。在分配共享管脚、地址、功率和接口所有权之前，不能同时连接多个课程。

| 接口 | 来源引用 |
| --- | --- |
| 源码中的 BCM GPIO | 17 |
| 源码明确的 I²C 地址 | 未明确记录 |
| 源码中的 ADC 通道 | 未明确记录 |

确认光阈值、信号极性、供电及目标反射率影响。

### PV 参考 

SIM: `TRAIN:SIM:KIT:28:`  HW: `TRAIN:HW:KIT:28:`

公共设备、输出元数据和模拟控制见手册与 PV 搜索。下表为本案例目录中的通道。硬件命名空间为后续已核实后端预留。

| 后缀 | 类型 | 访问 | 单位 | 含义与限值 |
| --- | --- | --- | --- | --- |
| `OBSTACLE` | enum | ro |  | sample |
| `EVENT:COUNT` | integer | ro | count | sample |
| `DEBOUNCE` | float | rw | s | configured parameter 0 .. 2 |

### 模拟操作

1. 运行 `doctor`，校验 `examples/sim.json`，再执行 `python -m epics_lab run --desktop`。
2. 选择案例 28，确认 SIM 模式、连接、质量及最后有效样本的年龄。
3. 观察基线。输入课程使用合成输入或按键控制；输出课程先明确使能，再修改允许范围内请求并比较确认。类型与限值见表。
4. 按下表练习正常场景。通过 `record` 或桌面操作保存，使用 `report` 重新打开，检查配置、质量、样本与输出位置。
5. 恢复 normal 故障状态，输出课程请求 STOP，停止记录并关闭本实例拥有的模拟器。

### 故障练习与结束清理

使用 `SIM:FAULT` 选择 `freeze`、`disconnect`、`malformed`，之后恢复 `normal`。冻结保留最后成功时间戳，超过配置阈值后陈旧；失联必须显示失联质量。无效值应被拒绝，不能把旧确认当作新接受。`SIM:DELAY` 用于有界延迟。输出在重连后需要明确重新使能。这里的场景是待执行程序，不是已有通过证书。

| 场景 | 步骤 |
| --- | --- |
| normal | 以受限采样频率回放有/无障碍转换。 |
| invalid | 持续无遮挡不得忙循环；注入抖动及饱和。 |
| stale | 冻结成功采样；超过配置时限后 QUALITY 为 STALE，时间戳不再推进。 |
| disconnect | 注入适配器失联；标记 DISCONNECTED，不再发布新的有效采样，再验证有限重试及重连。 |
| limits | 拒绝无效采样参数；本案例仅采集，无执行器限值测试。 |
| stop | 本课无执行器；暂停采集须标记 PAUSED，并保留最后有效采样时间戳。 |

### 验收记录

分别记录模拟输入、预期值和观察值，IOC 读写监视与时间戳，界面任务、保存和重开，双语内容和每种格式渲染。链接实际验证文件，未执行项目标为未测试。

实物记录仍未完成。填写准确设备和固件、已批准线表、供电、操作者和日期、参考仪器、容差、实测结果与证据路径。观察若干表面及距离，记录比较状态，不声称校准测距。

### 可编辑实物接线记录——草案

下表仅转录源码观察，不能批准任何接线。实物使用前逐项填写目标端子、物理针脚、方向、电压域、供电/地、驱动级、总线所有权、参考图与核实人员。这里不推断电源与接地。

| 源码观察 | 准确目标端子 | 编号体系 | 方向/电平 | 核实证据 |
| --- | --- | --- | --- | --- |
| BCM 17 | 未核实——填写准确设备 | BCM；物理针脚未核实 | 未核实——填写准确设备 | 未核实——填写准确设备 |

### 来源与更新记录

手册 ID：`kit-28`。来源哈希随本 ID 保存在[目录](<../CATALOGUE.json>)。修改下列已维护来源或代码元数据后重建；不能通过修改生成手册来改变设备行为。

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 37. 套件案例 29：I²C LCD1602液晶 {#manual-kit-29}

手册版本 2026-10-25.1。本手册用于模拟学习与参考。实际 IOC/客户端检查、文档页面检查与实物调试各自保留独立证据，请查阅当前交接和验证记录。合成模型观察与 ACK 不是独立实物测量。

写LCD两行，再清空

### 做完一个完整实验

1. 在本版本目录打开 **Start_Kit_Examples.command**。在课程选择框选 **案例 29**，点击 **Start simulation**，等到 **SIM** 数据已连接且新鲜。
2. 在示例选择框选一个有名称的示例。点击 **Load example**：只填入有名称的控件，不发送设备请求。
3. 如果本页说明示例需要使能输出，点击 **Enable outputs**。载入示例不会自动使能。
4. 点击一次 **Apply example**。程序发送下面列出的有界步骤，等待预期观察，并按模型判据显示 **PASS** 或 **FAIL**。运行时观察数值；界面显示可能四舍五入，自动检查则使用下表的精确容差。如果步骤列出 STOP，程序会在结束前自动发送 STOP。也可改一个有名称的输入框，再点击相邻的 **Apply**，完成你自己的单项实验。
5. 点击 **Save selected lesson**，再点击 **Open saved result**。桌面在 `outputs/example-29-YYYYMMDD-HHMMSS-microseconds/` 下显示真实的完整结果目录。在 `report.html` 找到本案例、读回值与质量。卡片显示最后值和 **Recorded range（记录范围）**；步骤以 STOP 结束时，最后的输出 ACK 可能为零。通过 **Scalar CSV** 链接（`scalars.csv`）查找先前各步数值，通过目录中的 `commands.jsonl` 查看请求，并记下完整目录。保存报错不代表已有结果。
6. 点击 **STOP**，有相应状态时等到输出已禁用、停止已确认；再点击 **Stop simulation**。重新打开已保存结果。打开 HTML 报告不会发送设备请求。

网页用于阅读，链接不会启动桌面或发送控制。这里仅使用本机模拟器，无需板卡或接线。

### 精确示例与观察结果


**输出使能：点击 Apply example 前必须使能。**

#### 写LCD两行，再清空

| 步骤 | Apply example 发出的请求 | 预期软件观察 |
| --- | --- | --- |
| 1 | LCD 第一行 (`TEXT:ROW1`) → `EPICS Lab`; LCD 第二行 (`TEXT:ROW2`) → `Hello EPICS` | 约 0.5 s 后：已接受 LCD 文字 (`TEXT:ACK`) = `EPICS Lab\|Hello EPICS`. 写入EPICS Lab与Hello EPICS；比较请求行与组合ACK。 |
| 2 | LCD 第二行 (`TEXT:ROW2`) → `Saved example` | 约 0.5 s 后：已接受 LCD 文字 (`TEXT:ACK`) = `EPICS Lab\|Saved example`. 把第二行换成Saved example。 |
| 3 | 清空显示 (`CLEAR`) → `1` | 约 0.5 s 后：已接受 LCD 文字 (`TEXT:ACK`) = `""`; LCD第一行请求 (`TEXT:ROW1`) = `""`; LCD第二行请求 (`TEXT:ROW2`) = `""`. 明确清空两行。 |
| 4 | STOP并禁用输出 (`STOP`) → `1` | 约 0.5 s 后：输出许可确认 (`ENABLED`) = `0`; STOP:ACK (`STOP:ACK`) = `1`. 示例发送 STOP；确认输出已禁用，再保存运行。 |


### 下次可自行修改的控件

| 控件 | 允许范围/选项 | 单位 | 含义 |
| --- | --- | --- | --- |
| 未使用的测试量（当前模型） (`SIM:INPUT`) | 0 … 255 | unused | 此案例不使用 SIM:INPUT。请使用下方命名命令或随时间变化的通道；修改此数值不产生案例特有效果。 |
| LCD 第一行 (`TEXT:ROW1`) | 0 … 16 | ASCII |  |
| LCD 第二行 (`TEXT:ROW2`) | 0 … 16 | ASCII |  |
| 清空显示 (`CLEAR`) | 0 … 1 |  |  |
| 滚动周期参考（仅保存） (`SCROLL:PERIOD`) | 0.05 … 10 | s | 模型接受此设置，但不模拟 LCD 滚动。 |
| 采样间隔 (`SAMPLE:PERIOD`) | 0.05 … 10 | s | 示例假定0.2秒采样；有效采样不快于此间隔。 |
| 采集请求 (`ACQ:ENABLE`) | 暂停 (`0`); 采集 (`1`) |  |  |
| 合成样本故障 (`SIM:FAULT`) | 正常 (`normal`); 冻结 (`freeze`); 畸形 (`malformed`); 断连 (`disconnect`) |  | 冻结保持样本并最终老化为STALE；畸形使无效；断连还停止输出。恢复正常不会重新使能输出。 |
| 明确使能输出 (`ENABLE`) | 0 … 1 |  |  |
| STOP并禁用输出 (`STOP`) | 0 … 1 |  |  |

### 这些数值表示什么

| 读回值 | 单位 | 模型/公式 | 解释 | 证据类别 |
| --- | --- | --- | --- | --- |
| LCD第一行请求 (`TEXT:ROW1`) |  | 最近填写的ASCII行，最多16字符 | 请求文字；驱动确认见TEXT:ACK。 | accepted_configuration |
| LCD第二行请求 (`TEXT:ROW2`) |  | 最近填写的ASCII行，最多16字符 | 请求文字；驱动确认见TEXT:ACK。 | accepted_configuration |
| 已接受 LCD 文字 (`TEXT:ACK`) |  | 第一行+'\|'+第二行；CLEAR→空 | 模拟驱动文字确认，并非LCD照片。 | accepted_command |
| 输出许可确认 (`ENABLED`) |  | 明确 ENABLE→1；STOP→0 | 模拟器接受的许可，并非电气通电观察。 | accepted_command |
| 采样质量 (`QUALITY`) |  | 正常→GOOD；冻结并超过时限→STALE；畸形→INVALID；断连→DISCONNECTED | 合成新鲜度与故障状态；不能认证硬件。 | synthetic_sample |

### 看不到预期结果时

先检查已连接、数据新鲜。确认 **Load example** 之后又点了 **Apply example**，需要时已使能输出。阅读界面失败信息；请求值与 ACK 是两个概念。STOP 或重启后必须重新明确使能。改变实验前先保存失败证据，不要把其他案例或运行的 PASS 当成本次结果。

以上判据是自主编写的合成模型预期行为。ACK 是模拟驱动确认，不是独立实物测量。本页不提供已核实的实物接线、引脚分配、模块身份或 WAGO 寄存器表；连接真实设备前必须另行核实。

[返回学习路线](<../../site/more-examples_zh.html>) · [早期完整案例参考](<../../site/lesson-29_zh.html>) · [可编辑路线源码](<../../docs/content/MORE_EXAMPLES_ZH.md>)

B5 · I2C LCD backpack

### 学习目标

给出行列边界、字符编码及实物观察栏。

### 原理与计算示例

LCD1602 通过 I²C 背包接收两行有限字符集文本。更新前需校验行长度与编码。通信确认不能证明可见字符正确；地址、对比度、背光供电与控制器映射需检查。

### 前提与器材

模拟只需要本版本和兼容 Python 环境，无需板卡或源笔记本。后续实物器材暂定为已识别的I²C LCD1602液晶模块、合适控制器或接口、已核实供电，以及所需驱动或电平转换。准确元件型号与额定值尚未核实。

### 来源与静态阅读

来源引用: `29.I2C LCD1602液晶显示实验.ipynb`. 原始来源 SHA256:

`953d14dda6118bcccc32b329918301a1dae40e0d8cbc3342a9f85223066eba02`

LCD1602助手使用SMBus1、地址0x27、背光1、16字符行，源0.8s滚动。

- 本次静态阅读未确认其他缺陷；不代表代码正确性认证。

### 连接与资源分配

实物接线草案  准确设备尚未核实. 这些值来自提供的源码，不是批准线表。必须按准确板卡核对 BCM 与物理针脚编号。在分配共享管脚、地址、功率和接口所有权之前，不能同时连接多个课程。

| 接口 | 来源引用 |
| --- | --- |
| 源码中的 BCM GPIO | 未明确记录 |
| 源码明确的 I²C 地址 | 0x27 |
| 源码中的 ADC 通道 | 未明确记录 |

核实背包芯片/地址/电压、上拉电源、对比度及字符ROM，不预设支持汉字。

### PV 参考 

SIM: `TRAIN:SIM:KIT:29:`  HW: `TRAIN:HW:KIT:29:`

公共设备、输出元数据和模拟控制见手册与 PV 搜索。下表为本案例目录中的通道。硬件命名空间为后续已核实后端预留。

| 后缀 | 类型 | 访问 | 单位 | 含义与限值 |
| --- | --- | --- | --- | --- |
| `TEXT:ROW1` | string | rw |  | configured parameter ASCII ≤39 chars; row ≤16 |
| `TEXT:ROW2` | string | rw |  | configured parameter ASCII ≤39 chars; row ≤16 |
| `CLEAR` | enum | wo |  | command 0 .. 1 |
| `TEXT:ACK` | string | ro |  | driver ack |
| `SCROLL:PERIOD` | float | rw | s | configured parameter 0.05 .. 10 |

### 模拟操作

1. 运行 `doctor`，校验 `examples/sim.json`，再执行 `python -m epics_lab run --desktop`。
2. 选择案例 29，确认 SIM 模式、连接、质量及最后有效样本的年龄。
3. 观察基线。输入课程使用合成输入或按键控制；输出课程先明确使能，再修改允许范围内请求并比较确认。类型与限值见表。
4. 按下表练习正常场景。通过 `record` 或桌面操作保存，使用 `report` 重新打开，检查配置、质量、样本与输出位置。
5. 恢复 normal 故障状态，输出课程请求 STOP，停止记录并关闭本实例拥有的模拟器。

### 故障练习与结束清理

使用 `SIM:FAULT` 选择 `freeze`、`disconnect`、`malformed`，之后恢复 `normal`。冻结保留最后成功时间戳，超过配置阈值后陈旧；失联必须显示失联质量。无效值应被拒绝，不能把旧确认当作新接受。`SIM:DELAY` 用于有界延迟。输出在重连后需要明确重新使能。这里的场景是待执行程序，不是已有通过证书。

| 场景 | 步骤 |
| --- | --- |
| normal | 写两行、清屏，并按明确填充规则滚动确定文本。 |
| invalid | 测试超长/不支持字符、NACK及总线恢复，明确拒绝/截断策略。 |
| stale | 冻结成功采样；超过配置时限后 QUALITY 为 STALE，时间戳不再推进。 |
| disconnect | 注入适配器失联；标记 DISCONNECTED，不再发布新的有效采样，再验证有限重试及重连。 |
| limits | 按拟定 PV 边界校验输入；启用实物后端前，依据准确模块型号批准电气及工作限值。 |
| stop | STOP 请求本课的非激活状态；模拟验证确认时限，实物阶段观察输出。重连或重启后必须明确重新使能。 |

### 验收记录

分别记录模拟输入、预期值和观察值，IOC 读写监视与时间戳，界面任务、保存和重开，双语内容和每种格式渲染。链接实际验证文件，未执行项目标为未测试。

实物记录仍未完成。填写准确设备和固件、已批准线表、供电、操作者和日期、参考仪器、容差、实测结果与证据路径。操作员观察文字/背光及清屏，I²C确认不等于屏幕文字可见。

### 可编辑实物接线记录——草案

下表仅转录源码观察，不能批准任何接线。实物使用前逐项填写目标端子、物理针脚、方向、电压域、供电/地、驱动级、总线所有权、参考图与核实人员。这里不推断电源与接地。

| 源码观察 | 准确目标端子 | 编号体系 | 方向/电平 | 核实证据 |
| --- | --- | --- | --- | --- |
| I2C 0x27 | 未核实——填写准确设备 | 仅源码地址 | 未核实——填写准确设备 | 未核实——填写准确设备 |

### 来源与更新记录

手册 ID：`kit-29`。来源哈希随本 ID 保存在[目录](<../CATALOGUE.json>)。修改下列已维护来源或代码元数据后重建；不能通过修改生成手册来改变设备行为。

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 38. 套件案例 30：BMP280 气压/温度 {#manual-kit-30}

手册版本 2026-10-25.1。本手册用于模拟学习与参考。实际 IOC/客户端检查、文档页面检查与实物调试各自保留独立证据，请查阅当前交接和验证记录。合成模型观察与 ACK 不是独立实物测量。

比较气压高度参考设置

### 做完一个完整实验

1. 在本版本目录打开 **Start_Kit_Examples.command**。在课程选择框选 **案例 30**，点击 **Start simulation**，等到 **SIM** 数据已连接且新鲜。
2. 在示例选择框选一个有名称的示例。点击 **Load example**：只填入有名称的控件，不发送设备请求。
3. 如果本页说明示例需要使能输出，点击 **Enable outputs**。载入示例不会自动使能。
4. 点击一次 **Apply example**。程序发送下面列出的有界步骤，等待预期观察，并按模型判据显示 **PASS** 或 **FAIL**。运行时观察数值；界面显示可能四舍五入，自动检查则使用下表的精确容差。如果步骤列出 STOP，程序会在结束前自动发送 STOP。也可改一个有名称的输入框，再点击相邻的 **Apply**，完成你自己的单项实验。
5. 点击 **Save selected lesson**，再点击 **Open saved result**。桌面在 `outputs/example-30-YYYYMMDD-HHMMSS-microseconds/` 下显示真实的完整结果目录。在 `report.html` 找到本案例、读回值与质量。卡片显示最后值和 **Recorded range（记录范围）**；步骤以 STOP 结束时，最后的输出 ACK 可能为零。通过 **Scalar CSV** 链接（`scalars.csv`）查找先前各步数值，通过目录中的 `commands.jsonl` 查看请求，并记下完整目录。保存报错不代表已有结果。
6. 点击 **STOP**，有相应状态时等到输出已禁用、停止已确认；再点击 **Stop simulation**。重新打开已保存结果。打开 HTML 报告不会发送设备请求。

网页用于阅读，链接不会启动桌面或发送控制。这里仅使用本机模拟器，无需板卡或接线。

### 精确示例与观察结果


**输出使能：本示例无需使能。**

#### 比较气压高度参考设置

| 步骤 | Apply example 发出的请求 | 预期软件观察 |
| --- | --- | --- |
| 1 | 海平面参考气压 (`SEA_LEVEL_PRESSURE`) → `1013.25`; 合成温度 (`SIM:INPUT`) → `25` | 约 0.5 s 后：合成站点气压 (`PRESSURE`) ≥ `995`; 合成站点气压 (`PRESSURE`) ≤ `1005`; 气压推算海拔 (`ALTITUDE:DERIVED`) ≥ `0`. 用1013.25hPa参考；气压继续1000±5hPa时间函数。 |
| 2 | 海平面参考气压 (`SEA_LEVEL_PRESSURE`) → `1000` | 约 0.5 s 后：气压推算海拔 (`ALTITUDE:DERIVED`) ≥ `-45`; 气压推算海拔 (`ALTITUDE:DERIVED`) ≤ `45`. 用1000hPa参考；海拔此时约在±45m内。 |
| 3 | 海平面参考气压 (`SEA_LEVEL_PRESSURE`) → `1013.25` | 约 0.5 s 后：采样质量 (`QUALITY`) = `GOOD`. 恢复1013.25hPa参考。 |


### 下次可自行修改的控件

| 控件 | 允许范围/选项 | 单位 | 含义 |
| --- | --- | --- | --- |
| 合成温度 (`SIM:INPUT`) | -40 … 80 | degC | 直接设置 TEMP。其他通道继续各自的确定性时间函数；不设置湿度、气压、加速度或独立摇杆轴。 |
| 海平面参考气压 (`SEA_LEVEL_PRESSURE`) | 800 … 1200 | hPa |  |
| 采样间隔 (`SAMPLE:PERIOD`) | 0.05 … 10 | s | 示例假定0.2秒采样；有效采样不快于此间隔。 |
| 采集请求 (`ACQ:ENABLE`) | 暂停 (`0`); 采集 (`1`) |  |  |
| 合成样本故障 (`SIM:FAULT`) | 正常 (`normal`); 冻结 (`freeze`); 畸形 (`malformed`); 断连 (`disconnect`) |  | 冻结保持样本并最终老化为STALE；畸形使无效；断连还停止输出。恢复正常不会重新使能输出。 |

### 这些数值表示什么

| 读回值 | 单位 | 模型/公式 | 解释 | 证据类别 |
| --- | --- | --- | --- | --- |
| 合成温度 (`TEMP`) | degC | 直接以°C输入；案例17用 beta 分压公式；无强制输入时为25+5sin(t/10) | 合成样本或模型热敏推算温度，并非经标定探头读数。 | synthetic_sample |
| 合成站点气压 (`PRESSURE`) | hPa | 1000+5sin(t/10) | 时间函数气压样本；温度测试输入不控制它。 | synthetic_sample |
| 气压推算海拔 (`ALTITUDE:DERIVED`) | m | 44330×[1-(PRESSURE/SEA_LEVEL_PRESSURE)^0.1903] | 标准大气教学推算值，并非测绘高度。 | synthetic_sample |
| 采样质量 (`QUALITY`) |  | 正常→GOOD；冻结并超过时限→STALE；畸形→INVALID；断连→DISCONNECTED | 合成新鲜度与故障状态；不能认证硬件。 | synthetic_sample |

### 看不到预期结果时

先检查已连接、数据新鲜。确认 **Load example** 之后又点了 **Apply example**，需要时已使能输出。阅读界面失败信息；请求值与 ACK 是两个概念。STOP 或重启后必须重新明确使能。改变实验前先保存失败证据，不要把其他案例或运行的 PASS 当成本次结果。

以上判据是自主编写的合成模型预期行为。ACK 是模拟驱动确认，不是独立实物测量。本页不提供已核实的实物接线、引脚分配、模块身份或 WAGO 寄存器表；连接真实设备前必须另行核实。

[返回学习路线](<../../site/more-examples_zh.html>) · [早期完整案例参考](<../../site/lesson-30_zh.html>) · [可编辑路线源码](<../../docs/content/MORE_EXAMPLES_ZH.md>)

B5 · I2C BMP280

### 学习目标

说明hPa换算、参考气压及高度推算假设。

### 原理与计算示例

BMP280 使用芯片校准系数补偿气压与温度。常见推导高度近似为 h = 44330 × [1 − (p/p0)^0.1903] 米，依赖参考大气与 p0。即使设备未移动，天气变化也会改变推导高度。气压与推导高度必须区分。

### 前提与器材

模拟只需要本版本和兼容 Python 环境，无需板卡或源笔记本。后续实物器材暂定为已识别的BMP280 气压/温度模块、合适控制器或接口、已核实供电，以及所需驱动或电平转换。准确元件型号与额定值尚未核实。

### 来源与静态阅读

来源引用: `30.BMP280气压传感器实验.ipynb`. 原始来源 SHA256:

`445c62172c316e03faa8b25ef67d6b1b3c7717ee0739be717718189e15983e7e`

board.I2C()，明确0x76；海平面参考1013.25hPa，2s采样。

- 本次静态阅读未确认其他缺陷；不代表代码正确性认证。

### 连接与资源分配

实物接线草案  准确设备尚未核实. 这些值来自提供的源码，不是批准线表。必须按准确板卡核对 BCM 与物理针脚编号。在分配共享管脚、地址、功率和接口所有权之前，不能同时连接多个课程。

| 接口 | 来源引用 |
| --- | --- |
| 源码中的 BCM GPIO | 未明确记录 |
| 源码明确的 I²C 地址 | 0x76 |
| 源码中的 ADC 通道 | 未明确记录 |

核实是BMP280而非BME280、地址脚、总线电压及气压孔状态。

### PV 参考 

SIM: `TRAIN:SIM:KIT:30:`  HW: `TRAIN:HW:KIT:30:`

公共设备、输出元数据和模拟控制见手册与 PV 搜索。下表为本案例目录中的通道。硬件命名空间为后续已核实后端预留。

| 后缀 | 类型 | 访问 | 单位 | 含义与限值 |
| --- | --- | --- | --- | --- |
| `TEMP` | float | ro | degC | sample |
| `PRESSURE` | float | ro | hPa | sample |
| `ALTITUDE:DERIVED` | float | ro | m | sample |
| `SEA_LEVEL_PRESSURE` | float | rw | hPa | configured parameter 800 .. 1200 |

### 模拟操作

1. 运行 `doctor`，校验 `examples/sim.json`，再执行 `python -m epics_lab run --desktop`。
2. 选择案例 30，确认 SIM 模式、连接、质量及最后有效样本的年龄。
3. 观察基线。输入课程使用合成输入或按键控制；输出课程先明确使能，再修改允许范围内请求并比较确认。类型与限值见表。
4. 按下表练习正常场景。通过 `record` 或桌面操作保存，使用 `report` 重新打开，检查配置、质量、样本与输出位置。
5. 恢复 normal 故障状态，输出课程请求 STOP，停止记录并关闭本实例拥有的模拟器。

### 故障练习与结束清理

使用 `SIM:FAULT` 选择 `freeze`、`disconnect`、`malformed`，之后恢复 `normal`。冻结保留最后成功时间戳，超过配置阈值后陈旧；失联必须显示失联质量。无效值应被拒绝，不能把旧确认当作新接受。`SIM:DELAY` 用于有界延迟。输出在重连后需要明确重新使能。这里的场景是待执行程序，不是已有通过证书。

| 场景 | 步骤 |
| --- | --- |
| normal | 压力变化时重算高度，并支持配置参考气压。 |
| invalid | 无效压力/参考、NACK及陈旧采样使派生高度无效。 |
| stale | 冻结成功采样；超过配置时限后 QUALITY 为 STALE，时间戳不再推进。 |
| disconnect | 注入适配器失联；标记 DISCONNECTED，不再发布新的有效采样，再验证有限重试及重连。 |
| limits | 拒绝无效采样参数；本案例仅采集，无执行器限值测试。 |
| stop | 本课无执行器；暂停采集须标记 PAUSED，并保留最后有效采样时间戳。 |

### 验收记录

分别记录模拟输入、预期值和观察值，IOC 读写监视与时间戳，界面任务、保存和重开，双语内容和每种格式渲染。链接实际验证文件，未执行项目标为未测试。

实物记录仍未完成。填写准确设备和固件、已批准线表、供电、操作者和日期、参考仪器、容差、实测结果与证据路径。稳定条件下以合适参考对比气压/温度，高度仍标为派生量。

### 可编辑实物接线记录——草案

下表仅转录源码观察，不能批准任何接线。实物使用前逐项填写目标端子、物理针脚、方向、电压域、供电/地、驱动级、总线所有权、参考图与核实人员。这里不推断电源与接地。

| 源码观察 | 准确目标端子 | 编号体系 | 方向/电平 | 核实证据 |
| --- | --- | --- | --- | --- |
| I2C 0x76 | 未核实——填写准确设备 | 仅源码地址 | 未核实——填写准确设备 | 未核实——填写准确设备 |

### 来源与更新记录

手册 ID：`kit-30`。来源哈希随本 ID 保存在[目录](<../CATALOGUE.json>)。修改下列已维护来源或代码元数据后重建；不能通过修改生成手册来改变设备行为。

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 39. 套件案例 31：MPU6050 加速度/陀螺仪 {#manual-kit-31}

手册版本 2026-10-25.1。本手册用于模拟学习与参考。实际 IOC/客户端检查、文档页面检查与实物调试各自保留独立证据，请查阅当前交接和验证记录。合成模型观察与 ACK 不是独立实物测量。

查看类重力Z及时间运动通道

### 做完一个完整实验

1. 在本版本目录打开 **Start_Kit_Examples.command**。在课程选择框选 **案例 31**，点击 **Start simulation**，等到 **SIM** 数据已连接且新鲜。
2. 在示例选择框选一个有名称的示例。点击 **Load example**：只填入有名称的控件，不发送设备请求。
3. 如果本页说明示例需要使能输出，点击 **Enable outputs**。载入示例不会自动使能。
4. 点击一次 **Apply example**。程序发送下面列出的有界步骤，等待预期观察，并按模型判据显示 **PASS** 或 **FAIL**。运行时观察数值；界面显示可能四舍五入，自动检查则使用下表的精确容差。如果步骤列出 STOP，程序会在结束前自动发送 STOP。也可改一个有名称的输入框，再点击相邻的 **Apply**，完成你自己的单项实验。
5. 点击 **Save selected lesson**，再点击 **Open saved result**。桌面在 `outputs/example-31-YYYYMMDD-HHMMSS-microseconds/` 下显示真实的完整结果目录。在 `report.html` 找到本案例、读回值与质量。卡片显示最后值和 **Recorded range（记录范围）**；步骤以 STOP 结束时，最后的输出 ACK 可能为零。通过 **Scalar CSV** 链接（`scalars.csv`）查找先前各步数值，通过目录中的 `commands.jsonl` 查看请求，并记下完整目录。保存报错不代表已有结果。
6. 点击 **STOP**，有相应状态时等到输出已禁用、停止已确认；再点击 **Stop simulation**。重新打开已保存结果。打开 HTML 报告不会发送设备请求。

网页用于阅读，链接不会启动桌面或发送控制。这里仅使用本机模拟器，无需板卡或接线。

### 精确示例与观察结果


**输出使能：本示例无需使能。**

#### 查看类重力Z及时间运动通道

| 步骤 | Apply example 发出的请求 | 预期软件观察 |
| --- | --- | --- |
| 1 | 合成温度 (`SIM:INPUT`) → `25` | 约 0.5 s 后：合成温度 (`TEMP`) = `25`; 合成Z加速度 (`ACCEL:Z`) ≈ `9.80665` ± 1e-09. 向TEMP输入25°C；Z加速度保持9.80665m/s²。 |
| 2 | 合成温度 (`SIM:INPUT`) → `35` | 约 0.5 s 后：合成温度 (`TEMP`) = `35`; 合成X加速度 (`ACCEL:X`) ≥ `-0.1`; 合成X加速度 (`ACCEL:X`) ≤ `0.1`. 输入35°C；加速度继续独立有界时间函数。 |
| 3 | 合成温度 (`SIM:INPUT`) → `25` | 约 0.5 s 后：合成温度 (`TEMP`) = `25`. 恢复25°C；这些是合成通道，并非朝向测量。 |


### 下次可自行修改的控件

| 控件 | 允许范围/选项 | 单位 | 含义 |
| --- | --- | --- | --- |
| 合成温度 (`SIM:INPUT`) | -40 … 80 | degC | 直接设置 TEMP。其他通道继续各自的确定性时间函数；不设置湿度、气压、加速度或独立摇杆轴。 |
| 采样间隔 (`SAMPLE:PERIOD`) | 0.05 … 10 | s | 示例假定0.2秒采样；有效采样不快于此间隔。 |
| 采集请求 (`ACQ:ENABLE`) | 暂停 (`0`); 采集 (`1`) |  |  |
| 合成样本故障 (`SIM:FAULT`) | 正常 (`normal`); 冻结 (`freeze`); 畸形 (`malformed`); 断连 (`disconnect`) |  | 冻结保持样本并最终老化为STALE；畸形使无效；断连还停止输出。恢复正常不会重新使能输出。 |

### 这些数值表示什么

| 读回值 | 单位 | 模型/公式 | 解释 | 证据类别 |
| --- | --- | --- | --- | --- |
| 合成X加速度 (`ACCEL:X`) | m/s^2 | 0.1sin(t) | 时间函数，并非SIM:INPUT注入的运动。 | synthetic_sample |
| 合成Y加速度 (`ACCEL:Y`) | m/s^2 | 0.1sin(t) | 与X相同的测试函数；不能独立改变。 | synthetic_sample |
| 合成Z加速度 (`ACCEL:Z`) | m/s^2 | 9.80665 | 类重力的固定教学值，并非传感器朝向证据。 | synthetic_sample |
| 合成X角速度 (`GYRO:X`) | deg/s | sin(t/2)；Y和Z使用相同函数 | 随时间变化的合成角速度。 | synthetic_sample |
| 合成温度 (`TEMP`) | degC | 直接以°C输入；案例17用 beta 分压公式；无强制输入时为25+5sin(t/10) | 合成样本或模型热敏推算温度，并非经标定探头读数。 | synthetic_sample |
| 采样质量 (`QUALITY`) |  | 正常→GOOD；冻结并超过时限→STALE；畸形→INVALID；断连→DISCONNECTED | 合成新鲜度与故障状态；不能认证硬件。 | synthetic_sample |

### 看不到预期结果时

先检查已连接、数据新鲜。确认 **Load example** 之后又点了 **Apply example**，需要时已使能输出。阅读界面失败信息；请求值与 ACK 是两个概念。STOP 或重启后必须重新明确使能。改变实验前先保存失败证据，不要把其他案例或运行的 PASS 当成本次结果。

以上判据是自主编写的合成模型预期行为。ACK 是模拟驱动确认，不是独立实物测量。本页不提供已核实的实物接线、引脚分配、模块身份或 WAGO 寄存器表；连接真实设备前必须另行核实。

[返回学习路线](<../../site/more-examples_zh.html>) · [早期完整案例参考](<../../site/lesson-31_zh.html>) · [可编辑路线源码](<../../docs/content/MORE_EXAMPLES_ZH.md>)

B5 · I2C MPU6050

### 学习目标

包含板体/世界坐标轴、库单位检查、偏置及量程，不声称积分位置精度。

### 原理与计算示例

MPU6050 提供三轴加速度、三轴角速度与温度。比例因子取决于量程设置，加速度包含重力。静止板的合加速度可约为一个 g，但合成数值不能校准轴向、偏置或姿态。其默认 I²C 地址可能与 RTC 课程冲突。

### 前提与器材

模拟只需要本版本和兼容 Python 环境，无需板卡或源笔记本。后续实物器材暂定为已识别的MPU6050 加速度/陀螺仪模块、合适控制器或接口、已核实供电，以及所需驱动或电平转换。准确元件型号与额定值尚未核实。

### 来源与静态阅读

来源引用: `31.MPU6050陀螺仪加速度传感器实验.ipynb`. 原始来源 SHA256:

`8637c6e982312f561b4762a90c43a1bc8ab525561ebb7eaa99cca5cbdc9eea55`

mpu6050(0x68)，加速度/角速度/温度，0.5s；单位由依赖库决定。

- 笔记本未锁定准确库版本、满量程及单位配置。

### 连接与资源分配

实物接线草案  准确设备尚未核实. 这些值来自提供的源码，不是批准线表。必须按准确板卡核对 BCM 与物理针脚编号。在分配共享管脚、地址、功率和接口所有权之前，不能同时连接多个课程。

| 接口 | 来源引用 |
| --- | --- |
| 源码中的 BCM GPIO | 未明确记录 |
| 源码明确的 I²C 地址 | 0x68 |
| 源码中的 ADC 通道 | 未明确记录 |

核实地址、轴向、满量程及依赖库单位换算，组合前解决与DS1307的0x68冲突。

### PV 参考 

SIM: `TRAIN:SIM:KIT:31:`  HW: `TRAIN:HW:KIT:31:`

公共设备、输出元数据和模拟控制见手册与 PV 搜索。下表为本案例目录中的通道。硬件命名空间为后续已核实后端预留。

| 后缀 | 类型 | 访问 | 单位 | 含义与限值 |
| --- | --- | --- | --- | --- |
| `ACCEL:X` | float | ro | m/s^2 | sample |
| `ACCEL:Y` | float | ro | m/s^2 | sample |
| `ACCEL:Z` | float | ro | m/s^2 | sample |
| `GYRO:X` | float | ro | deg/s | sample |
| `GYRO:Y` | float | ro | deg/s | sample |
| `GYRO:Z` | float | ro | deg/s | sample |
| `TEMP` | float | ro | degC | sample |

### 模拟操作

1. 运行 `doctor`，校验 `examples/sim.json`，再执行 `python -m epics_lab run --desktop`。
2. 选择案例 31，确认 SIM 模式、连接、质量及最后有效样本的年龄。
3. 观察基线。输入课程使用合成输入或按键控制；输出课程先明确使能，再修改允许范围内请求并比较确认。类型与限值见表。
4. 按下表练习正常场景。通过 `record` 或桌面操作保存，使用 `report` 重新打开，检查配置、质量、样本与输出位置。
5. 恢复 normal 故障状态，输出课程请求 STOP，停止记录并关闭本实例拥有的模拟器。

### 故障练习与结束清理

使用 `SIM:FAULT` 选择 `freeze`、`disconnect`、`malformed`，之后恢复 `normal`。冻结保留最后成功时间戳，超过配置阈值后陈旧；失联必须显示失联质量。无效值应被拒绝，不能把旧确认当作新接受。`SIM:DELAY` 用于有界延迟。输出在重连后需要明确重新使能。这里的场景是待执行程序，不是已有通过证书。

| 场景 | 步骤 |
| --- | --- |
| normal | 静态重力向量及受控角速度序列，单位明确。 |
| invalid | 测试轴互换/符号、饱和、缺样及总线错误。 |
| stale | 冻结成功采样；超过配置时限后 QUALITY 为 STALE，时间戳不再推进。 |
| disconnect | 注入适配器失联；标记 DISCONNECTED，不再发布新的有效采样，再验证有限重试及重连。 |
| limits | 拒绝无效采样参数；本案例仅采集，无执行器限值测试。 |
| stop | 本课无执行器；暂停采集须标记 PAUSED，并保留最后有效采样时间戳。 |

### 验收记录

分别记录模拟输入、预期值和观察值，IOC 读写监视与时间戳，界面任务、保存和重开，双语内容和每种格式渲染。链接实际验证文件，未执行项目标为未测试。

实物记录仍未完成。填写准确设备和固件、已批准线表、供电、操作者和日期、参考仪器、容差、实测结果与证据路径。以标记姿态观察重力响应，并核对受控旋转方向，另行校准偏置。

### 可编辑实物接线记录——草案

下表仅转录源码观察，不能批准任何接线。实物使用前逐项填写目标端子、物理针脚、方向、电压域、供电/地、驱动级、总线所有权、参考图与核实人员。这里不推断电源与接地。

| 源码观察 | 准确目标端子 | 编号体系 | 方向/电平 | 核实证据 |
| --- | --- | --- | --- | --- |
| I2C 0x68 | 未核实——填写准确设备 | 仅源码地址 | 未核实——填写准确设备 | 未核实——填写准确设备 |

### 来源与更新记录

手册 ID：`kit-31`。来源哈希随本 ID 保存在[目录](<../CATALOGUE.json>)。修改下列已维护来源或代码元数据后重建；不能通过修改生成手册来改变设备行为。

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 40. 套件案例 32：DS1307 实时时钟 {#manual-kit-32}

手册版本 2026-10-25.1。本手册用于模拟学习与参考。实际 IOC/客户端检查、文档页面检查与实物调试各自保留独立证据，请查阅当前交接和验证记录。合成模型观察与 ACK 不是独立实物测量。

准备UTC时间戳并明确应用

### 做完一个完整实验

1. 在本版本目录打开 **Start_Kit_Examples.command**。在课程选择框选 **案例 32**，点击 **Start simulation**，等到 **SIM** 数据已连接且新鲜。
2. 在示例选择框选一个有名称的示例。点击 **Load example**：只填入有名称的控件，不发送设备请求。
3. 如果本页说明示例需要使能输出，点击 **Enable outputs**。载入示例不会自动使能。
4. 点击一次 **Apply example**。程序发送下面列出的有界步骤，等待预期观察，并按模型判据显示 **PASS** 或 **FAIL**。运行时观察数值；界面显示可能四舍五入，自动检查则使用下表的精确容差。如果步骤列出 STOP，程序会在结束前自动发送 STOP。也可改一个有名称的输入框，再点击相邻的 **Apply**，完成你自己的单项实验。
5. 点击 **Save selected lesson**，再点击 **Open saved result**。桌面在 `outputs/example-32-YYYYMMDD-HHMMSS-microseconds/` 下显示真实的完整结果目录。在 `report.html` 找到本案例、读回值与质量。卡片显示最后值和 **Recorded range（记录范围）**；步骤以 STOP 结束时，最后的输出 ACK 可能为零。通过 **Scalar CSV** 链接（`scalars.csv`）查找先前各步数值，通过目录中的 `commands.jsonl` 查看请求，并记下完整目录。保存报错不代表已有结果。
6. 点击 **STOP**，有相应状态时等到输出已禁用、停止已确认；再点击 **Stop simulation**。重新打开已保存结果。打开 HTML 报告不会发送设备请求。

网页用于阅读，链接不会启动桌面或发送控制。这里仅使用本机模拟器，无需板卡或接线。

### 精确示例与观察结果


**输出使能：点击 Apply example 前必须使能。**

#### 准备UTC时间戳并明确应用

| 步骤 | Apply example 发出的请求 | 预期软件观察 |
| --- | --- | --- |
| 1 | 待应用的 UTC 时间 (`RTC:SET:UTC`) → `2026-10-23T12:00:00Z` | 约 0.5 s 后：RTC:SET:UTC (`RTC:SET:UTC`) = `2026-10-23T12:00:00Z`. 准备UTC文字；应用是单独命令。 |
| 2 | 应用已填写的 UTC 时间 (`RTC:APPLY`) → `1` | 约 0.5 s 后：已确认UTC请求 (`RTC:SET:ACK`) = `2026-10-23T12:00:00Z`. 应用准备的时间；ACK保留请求文字，RTC:UTC继续前进。 |
| 3 | STOP并禁用输出 (`STOP`) → `1` | 约 0.5 s 后：输出许可确认 (`ENABLED`) = `0`; STOP:ACK (`STOP:ACK`) = `1`. 示例发送 STOP；确认输出已禁用，再保存运行。 |


### 下次可自行修改的控件

| 控件 | 允许范围/选项 | 单位 | 含义 |
| --- | --- | --- | --- |
| 未使用的测试量（当前模型） (`SIM:INPUT`) | 0 … 255 | unused | 此案例不使用 SIM:INPUT。请使用下方命名命令或随时间变化的通道；修改此数值不产生案例特有效果。 |
| 待应用的 UTC 时间 (`RTC:SET:UTC`) | 0 … 39 | ASCII | 先填写时间，再明确点击“应用 UTC”。时区偏移必须为零；仅写文字不会改时钟。 |
| 应用已填写的 UTC 时间 (`RTC:APPLY`) | 0 … 1 |  |  |
| 采样间隔 (`SAMPLE:PERIOD`) | 0.05 … 10 | s | 示例假定0.2秒采样；有效采样不快于此间隔。 |
| 采集请求 (`ACQ:ENABLE`) | 暂停 (`0`); 采集 (`1`) |  |  |
| 合成样本故障 (`SIM:FAULT`) | 正常 (`normal`); 冻结 (`freeze`); 畸形 (`malformed`); 断连 (`disconnect`) |  | 冻结保持样本并最终老化为STALE；畸形使无效；断连还停止输出。恢复正常不会重新使能输出。 |
| 明确使能输出 (`ENABLE`) | 0 … 1 |  |  |
| STOP并禁用输出 (`STOP`) | 0 … 1 |  |  |

### 这些数值表示什么

| 读回值 | 单位 | 模型/公式 | 解释 | 证据类别 |
| --- | --- | --- | --- | --- |
| 合成运行UTC (`RTC:UTC`) |  | 模型时间+RTC:OFFSET | 软件时钟表示，并非后备电池实时时钟验证。 | synthetic_sample |
| 已应用软件时钟偏移 (`RTC:OFFSET`) | s | 解析请求UTC-应用采样时间 | 模拟器接受的偏移。 | synthetic_sample |
| 已确认UTC请求 (`RTC:SET:ACK`) |  | 明确RTC:APPLY后接受RTC:SET:UTC | 已确认请求文字；其后运行UTC继续推进。 | accepted_command |
| 输出许可确认 (`ENABLED`) |  | 明确 ENABLE→1；STOP→0 | 模拟器接受的许可，并非电气通电观察。 | accepted_command |
| 采样质量 (`QUALITY`) |  | 正常→GOOD；冻结并超过时限→STALE；畸形→INVALID；断连→DISCONNECTED | 合成新鲜度与故障状态；不能认证硬件。 | synthetic_sample |

### 看不到预期结果时

先检查已连接、数据新鲜。确认 **Load example** 之后又点了 **Apply example**，需要时已使能输出。阅读界面失败信息；请求值与 ACK 是两个概念。STOP 或重启后必须重新明确使能。改变实验前先保存失败证据，不要把其他案例或运行的 PASS 当成本次结果。

以上判据是自主编写的合成模型预期行为。ACK 是模拟驱动确认，不是独立实物测量。本页不提供已核实的实物接线、引脚分配、模块身份或 WAGO 寄存器表；连接真实设备前必须另行核实。

[返回学习路线](<../../site/more-examples_zh.html>) · [早期完整案例参考](<../../site/lesson-32_zh.html>) · [可编辑路线源码](<../../docs/content/MORE_EXAMPLES_ZH.md>)

B5 · I2C DS1307

### 学习目标

说明UTC/本地显示、明确写操作、回读及后备行为。

### 原理与计算示例

实时时钟通过后备电源保持时间。读取与设置应分开：RTC:SET:UTC 暂存时间，RTC:APPLY 明确执行设置。导入代码或重新打开配置不能修改时钟。若同时使用 MPU6050，默认 0x68 地址需要单独分配总线。

### 前提与器材

模拟只需要本版本和兼容 Python 环境，无需板卡或源笔记本。后续实物器材暂定为已识别的DS1307 实时时钟模块、合适控制器或接口、已核实供电，以及所需驱动或电平转换。准确元件型号与额定值尚未核实。

### 来源与静态阅读

来源引用: `32.DS1307实时时钟模块实验.ipynb`. 原始来源 SHA256:

`91d4d9d15f2145ff45eaf89b2a74e5c5a89a320febae4adc52a3416c82ce56de`

SDL_DS1307 总线1、地址0x68；顶层执行 write_now()，每10s读取。

- 导入即无条件写RTC，本地时间写/显示与utcnow计时混用，调用私有方法。

### 连接与资源分配

实物接线草案  准确设备尚未核实. 这些值来自提供的源码，不是批准线表。必须按准确板卡核对 BCM 与物理针脚编号。在分配共享管脚、地址、功率和接口所有权之前，不能同时连接多个课程。

| 接口 | 来源引用 |
| --- | --- |
| 源码中的 BCM GPIO | 未明确记录 |
| 源码明确的 I²C 地址 | 0x68 |
| 源码中的 ADC 通道 | 未明确记录 |

核实后备电池/模块、上拉电压及时间制，解决MPU6050的0x68冲突。

### PV 参考 

SIM: `TRAIN:SIM:KIT:32:`  HW: `TRAIN:HW:KIT:32:`

公共设备、输出元数据和模拟控制见手册与 PV 搜索。下表为本案例目录中的通道。硬件命名空间为后续已核实后端预留。

| 后缀 | 类型 | 访问 | 单位 | 含义与限值 |
| --- | --- | --- | --- | --- |
| `RTC:UTC` | string | ro |  | sample |
| `RTC:OFFSET` | float | ro | s | sample |
| `RTC:SET:UTC` | string | rw |  | requested value ASCII ≤39 chars |
| `RTC:APPLY` | enum | wo |  | command 0 .. 1 |
| `RTC:SET:ACK` | string | ro |  | driver ack |

### 模拟操作

1. 运行 `doctor`，校验 `examples/sim.json`，再执行 `python -m epics_lab run --desktop`。
2. 选择案例 32，确认 SIM 模式、连接、质量及最后有效样本的年龄。
3. 观察基线。输入课程使用合成输入或按键控制；输出课程先明确使能，再修改允许范围内请求并比较确认。类型与限值见表。
4. 按下表练习正常场景。通过 `record` 或桌面操作保存，使用 `report` 重新打开，检查配置、质量、样本与输出位置。
5. 恢复 normal 故障状态，输出课程请求 STOP，停止记录并关闭本实例拥有的模拟器。

### 故障练习与结束清理

使用 `SIM:FAULT` 选择 `freeze`、`disconnect`、`malformed`，之后恢复 `normal`。冻结保留最后成功时间戳，超过配置阈值后陈旧；失联必须显示失联质量。无效值应被拒绝，不能把旧确认当作新接受。`SIM:DELAY` 用于有界延迟。输出在重连后需要明确重新使能。这里的场景是待执行程序，不是已有通过证书。

| 场景 | 步骤 |
| --- | --- |
| normal | 只读启动；明确暂存/应用UTC设置，再核对回读。 |
| invalid | 测试非法日期/BCD、时钟停止、失电模型及时间偏移错误，重启不能自动校时。 |
| stale | 冻结成功采样；超过配置时限后 QUALITY 为 STALE，时间戳不再推进。 |
| disconnect | 注入适配器失联；标记 DISCONNECTED，不再发布新的有效采样，再验证有限重试及重连。 |
| limits | 按拟定 PV 边界校验输入；启用实物后端前，依据准确模块型号批准电气及工作限值。 |
| stop | STOP 请求本课的非激活状态；模拟验证确认时限，实物阶段观察输出。重连或重启后必须明确重新使能。 |

### 验收记录

分别记录模拟输入、预期值和观察值，IOC 读写监视与时间戳，界面任务、保存和重开，双语内容和每种格式渲染。链接实际验证文件，未执行项目标为未测试。

实物记录仍未完成。填写准确设备和固件、已批准线表、供电、操作者和日期、参考仪器、容差、实测结果与证据路径。记录参考时间、进位、明确校时、漂移区间及断电保持。

### 可编辑实物接线记录——草案

下表仅转录源码观察，不能批准任何接线。实物使用前逐项填写目标端子、物理针脚、方向、电压域、供电/地、驱动级、总线所有权、参考图与核实人员。这里不推断电源与接地。

| 源码观察 | 准确目标端子 | 编号体系 | 方向/电平 | 核实证据 |
| --- | --- | --- | --- | --- |
| I2C 0x68 | 未核实——填写准确设备 | 仅源码地址 | 未核实——填写准确设备 | 未核实——填写准确设备 |

### 来源与更新记录

手册 ID：`kit-32`。来源哈希随本 ID 保存在[目录](<../CATALOGUE.json>)。修改下列已维护来源或代码元数据后重建；不能通过修改生成手册来改变设备行为。

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 41. 套件案例 33：循迹开关 {#manual-kit-33}

手册版本 2026-10-25.1。本手册用于模拟学习与参考。实际 IOC/客户端检查、文档页面检查与实物调试各自保留独立证据，请查阅当前交接和验证记录。合成模型观察与 ACK 不是独立实物测量。

跨过再离开虚拟线

### 做完一个完整实验

1. 在本版本目录打开 **Start_Kit_Examples.command**。在课程选择框选 **案例 33**，点击 **Start simulation**，等到 **SIM** 数据已连接且新鲜。
2. 在示例选择框选一个有名称的示例。点击 **Load example**：只填入有名称的控件，不发送设备请求。
3. 如果本页说明示例需要使能输出，点击 **Enable outputs**。载入示例不会自动使能。
4. 点击一次 **Apply example**。程序发送下面列出的有界步骤，等待预期观察，并按模型判据显示 **PASS** 或 **FAIL**。运行时观察数值；界面显示可能四舍五入，自动检查则使用下表的精确容差。如果步骤列出 STOP，程序会在结束前自动发送 STOP。也可改一个有名称的输入框，再点击相邻的 **Apply**，完成你自己的单项实验。
5. 点击 **Save selected lesson**，再点击 **Open saved result**。桌面在 `outputs/example-33-YYYYMMDD-HHMMSS-microseconds/` 下显示真实的完整结果目录。在 `report.html` 找到本案例、读回值与质量。卡片显示最后值和 **Recorded range（记录范围）**；步骤以 STOP 结束时，最后的输出 ACK 可能为零。通过 **Scalar CSV** 链接（`scalars.csv`）查找先前各步数值，通过目录中的 `commands.jsonl` 查看请求，并记下完整目录。保存报错不代表已有结果。
6. 点击 **STOP**，有相应状态时等到输出已禁用、停止已确认；再点击 **Stop simulation**。重新打开已保存结果。打开 HTML 报告不会发送设备请求。

网页用于阅读，链接不会启动桌面或发送控制。这里仅使用本机模拟器，无需板卡或接线。

### 精确示例与观察结果


**输出使能：本示例无需使能。**

#### 跨过再离开虚拟线

| 步骤 | Apply example 发出的请求 | 预期软件观察 |
| --- | --- | --- |
| 1 | 循迹开关电平 (`SIM:INPUT`) → `0` | 约 0.5 s 后：循迹激活 (`LINE:STATE`) = `0`. 输入未激活0，等待采到释放。 |
| 2 | 循迹开关电平 (`SIM:INPUT`) → `1` | 约 0.5 s 后：循迹激活 (`LINE:STATE`) = `1`. 输入激活1，保持到可见已采样激活状态。 |
| 3 | 循迹开关电平 (`SIM:INPUT`) → `0` | 约 0.5 s 后：循迹激活 (`LINE:STATE`) = `0`. 释放为0；保存完整的未激活→激活→未激活轨迹。 |


### 下次可自行修改的控件

| 控件 | 允许范围/选项 | 单位 | 含义 |
| --- | --- | --- | --- |
| 循迹开关电平 (`SIM:INPUT`) | 关闭／未激活 (`0`); 开启／激活 (`1`) |  | 强制合成电平：0 未激活、1 激活。极性是教学约定，并非已核实接线。 |
| 最短有效边沿间隔 (`DEBOUNCE`) | 0 … 2 | s | 模型忽略间隔更短的状态变化；不合成触点波形。 |
| 采样间隔 (`SAMPLE:PERIOD`) | 0.05 … 10 | s | 示例假定0.2秒采样；有效采样不快于此间隔。 |
| 采集请求 (`ACQ:ENABLE`) | 暂停 (`0`); 采集 (`1`) |  |  |
| 合成样本故障 (`SIM:FAULT`) | 正常 (`normal`); 冻结 (`freeze`); 畸形 (`malformed`); 断连 (`disconnect`) |  | 冻结保持样本并最终老化为STALE；畸形使无效；断连还停止输出。恢复正常不会重新使能输出。 |

### 这些数值表示什么

| 读回值 | 单位 | 模型/公式 | 解释 | 证据类别 |
| --- | --- | --- | --- | --- |
| 循迹激活 (`LINE:STATE`) |  | 强制输入>0→1；输入=0→0；可用时应用边沿间隔；PIR预热期间抑制 | 具有教学极性约定的合成电平，并非独立观察的传感器反馈。 | synthetic_sample |
| 循迹原始电平 (`RAW:STATE`) |  | 强制输入>0→1；输入=0→0；可用时应用边沿间隔；PIR预热期间抑制 | 具有教学极性约定的合成电平，并非独立观察的传感器反馈。 | synthetic_sample |
| 采样质量 (`QUALITY`) |  | 正常→GOOD；冻结并超过时限→STALE；畸形→INVALID；断连→DISCONNECTED | 合成新鲜度与故障状态；不能认证硬件。 | synthetic_sample |
| 有效采样次数 (`HEARTBEAT`) | count | 每次有效采样 +1 | 仅在采集使能且故障正常时增加。 | synthetic_sample |

### 看不到预期结果时

先检查已连接、数据新鲜。确认 **Load example** 之后又点了 **Apply example**，需要时已使能输出。阅读界面失败信息；请求值与 ACK 是两个概念。STOP 或重启后必须重新明确使能。改变实验前先保存失败证据，不要把其他案例或运行的 PASS 当成本次结果。

以上判据是自主编写的合成模型预期行为。ACK 是模拟驱动确认，不是独立实物测量。本页不提供已核实的实物接线、引脚分配、模块身份或 WAGO 寄存器表；连接真实设备前必须另行核实。

[返回学习路线](<../../site/more-examples_zh.html>) · [早期完整案例参考](<../../site/lesson-33_zh.html>) · [可编辑路线源码](<../../docs/content/MORE_EXAMPLES_ZH.md>)

B4 · GPIO digital input

### 学习目标

说明反射、极性与阈值，避免标为绝对颜色识别。

### 原理与计算示例

循迹传感器把表面反射率转换为阈值状态。应明确原始极性与逻辑线状态。阈值受表面、传感器高度和环境光影响，单个二值检测器不能确定横向位置或构成完整导航系统。

### 前提与器材

模拟只需要本版本和兼容 Python 环境，无需板卡或源笔记本。后续实物器材暂定为已识别的循迹开关模块、合适控制器或接口、已核实供电，以及所需驱动或电平转换。准确元件型号与额定值尚未核实。

### 来源与静态阅读

来源引用: `33.循迹传感器实验.ipynb`. 原始来源 SHA256:

`4801a189a1999ba925fb3fa8ef301475073dc1b5948d8c9c745dca16a9a6a0b9`

Button17，pull_up=True，0.2s；源激活标白线、非激活标黑线。

- 本次静态阅读未确认其他缺陷；不代表代码正确性认证。

### 连接与资源分配

实物接线草案  准确设备尚未核实. 这些值来自提供的源码，不是批准线表。必须按准确板卡核对 BCM 与物理针脚编号。在分配共享管脚、地址、功率和接口所有权之前，不能同时连接多个课程。

| 接口 | 来源引用 |
| --- | --- |
| 源码中的 BCM GPIO | 17 |
| 源码明确的 I²C 地址 | 未明确记录 |
| 源码中的 ADC 通道 | 未明确记录 |

在实际高度及照明下核对白/黑映射，颜色极性并不通用。

### PV 参考 

SIM: `TRAIN:SIM:KIT:33:`  HW: `TRAIN:HW:KIT:33:`

公共设备、输出元数据和模拟控制见手册与 PV 搜索。下表为本案例目录中的通道。硬件命名空间为后续已核实后端预留。

| 后缀 | 类型 | 访问 | 单位 | 含义与限值 |
| --- | --- | --- | --- | --- |
| `LINE:STATE` | enum | ro |  | sample |
| `RAW:STATE` | enum | ro |  | sample |
| `DEBOUNCE` | float | rw | s | configured parameter 0 .. 2 |

### 模拟操作

1. 运行 `doctor`，校验 `examples/sim.json`，再执行 `python -m epics_lab run --desktop`。
2. 选择案例 33，确认 SIM 模式、连接、质量及最后有效样本的年龄。
3. 观察基线。输入课程使用合成输入或按键控制；输出课程先明确使能，再修改允许范围内请求并比较确认。类型与限值见表。
4. 按下表练习正常场景。通过 `record` 或桌面操作保存，使用 `report` 重新打开，检查配置、质量、样本与输出位置。
5. 恢复 normal 故障状态，输出课程请求 STOP，停止记录并关闭本实例拥有的模拟器。

### 故障练习与结束清理

使用 `SIM:FAULT` 选择 `freeze`、`disconnect`、`malformed`，之后恢复 `normal`。冻结保留最后成功时间戳，超过配置阈值后陈旧；失联必须显示失联质量。无效值应被拒绝，不能把旧确认当作新接受。`SIM:DELAY` 用于有界延迟。输出在重连后需要明确重新使能。这里的场景是待执行程序，不是已有通过证书。

| 场景 | 步骤 |
| --- | --- |
| normal | 通过明确极性配置回放白/黑转换。 |
| invalid | 测试抖动、未知反射率及极性反转。 |
| stale | 冻结成功采样；超过配置时限后 QUALITY 为 STALE，时间戳不再推进。 |
| disconnect | 注入适配器失联；标记 DISCONNECTED，不再发布新的有效采样，再验证有限重试及重连。 |
| limits | 拒绝无效采样参数；本案例仅采集，无执行器限值测试。 |
| stop | 本课无执行器；暂停采集须标记 PAUSED，并保留最后有效采样时间戳。 |

### 验收记录

分别记录模拟输入、预期值和观察值，IOC 读写监视与时间戳，界面任务、保存和重开，双语内容和每种格式渲染。链接实际验证文件，未执行项目标为未测试。

实物记录仍未完成。填写准确设备和固件、已批准线表、供电、操作者和日期、参考仪器、容差、实测结果与证据路径。观察实际黑/白表面，记录阈值及高度。

### 可编辑实物接线记录——草案

下表仅转录源码观察，不能批准任何接线。实物使用前逐项填写目标端子、物理针脚、方向、电压域、供电/地、驱动级、总线所有权、参考图与核实人员。这里不推断电源与接地。

| 源码观察 | 准确目标端子 | 编号体系 | 方向/电平 | 核实证据 |
| --- | --- | --- | --- | --- |
| BCM 17 | 未核实——填写准确设备 | BCM；物理针脚未核实 | 未核实——填写准确设备 | 未核实——填写准确设备 |

### 来源与更新记录

手册 ID：`kit-33`。来源哈希随本 ID 保存在[目录](<../CATALOGUE.json>)。修改下列已维护来源或代码元数据后重建；不能通过修改生成手册来改变设备行为。

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 42. 套件案例 34：UART RFID 读卡器 {#manual-kit-34}

手册版本 2026-10-25.1。本手册用于模拟学习与参考。实际 IOC/客户端检查、文档页面检查与实物调试各自保留独立证据，请查阅当前交接和验证记录。合成模型观察与 ACK 不是独立实物测量。

读取固定有效帧并禁用读卡器

### 做完一个完整实验

1. 在本版本目录打开 **Start_Kit_Examples.command**。在课程选择框选 **案例 34**，点击 **Start simulation**，等到 **SIM** 数据已连接且新鲜。
2. 在示例选择框选一个有名称的示例。点击 **Load example**：只填入有名称的控件，不发送设备请求。
3. 如果本页说明示例需要使能输出，点击 **Enable outputs**。载入示例不会自动使能。
4. 点击一次 **Apply example**。程序发送下面列出的有界步骤，等待预期观察，并按模型判据显示 **PASS** 或 **FAIL**。运行时观察数值；界面显示可能四舍五入，自动检查则使用下表的精确容差。如果步骤列出 STOP，程序会在结束前自动发送 STOP。也可改一个有名称的输入框，再点击相邻的 **Apply**，完成你自己的单项实验。
5. 点击 **Save selected lesson**，再点击 **Open saved result**。桌面在 `outputs/example-34-YYYYMMDD-HHMMSS-microseconds/` 下显示真实的完整结果目录。在 `report.html` 找到本案例、读回值与质量。卡片显示最后值和 **Recorded range（记录范围）**；步骤以 STOP 结束时，最后的输出 ACK 可能为零。通过 **Scalar CSV** 链接（`scalars.csv`）查找先前各步数值，通过目录中的 `commands.jsonl` 查看请求，并记下完整目录。保存报错不代表已有结果。
6. 点击 **STOP**，有相应状态时等到输出已禁用、停止已确认；再点击 **Stop simulation**。重新打开已保存结果。打开 HTML 报告不会发送设备请求。

网页用于阅读，链接不会启动桌面或发送控制。这里仅使用本机模拟器，无需板卡或接线。

### 精确示例与观察结果


**输出使能：点击 Apply example 前必须使能。**

#### 读取固定有效帧并禁用读卡器

| 步骤 | Apply example 发出的请求 | 预期软件观察 |
| --- | --- | --- |
| 1 | RFID 读卡器命令 (`READER:ENABLE`) → `1` | 约 0.5 s 后：读卡器使能确认 (`READER:ENABLE:ACK`) = `1`; 合成RFID帧标志 (`FRAME:VALID`) = `1`; 固定合成卡标识 (`CARD:ID`) = `0123456789`; RFID有效采样计数 (`READ:COUNT`) ≥ `1`. 全局输出许可后明确启用读卡器；查看固定卡0123456789。 |
| 2 | RFID 读卡器命令 (`READER:ENABLE`) → `0` | 约 0.5 s 后：读卡器使能确认 (`READER:ENABLE:ACK`) = `0`. 禁用读卡器；最后的帧／卡值可能作为历史值保留。 |
| 3 | STOP并禁用输出 (`STOP`) → `1` | 约 0.5 s 后：输出许可确认 (`ENABLED`) = `0`; STOP:ACK (`STOP:ACK`) = `1`. 示例发送 STOP；确认输出已禁用，再保存运行。 |


### 下次可自行修改的控件

| 控件 | 允许范围/选项 | 单位 | 含义 |
| --- | --- | --- | --- |
| 未使用的测试量（当前模型） (`SIM:INPUT`) | 0 … 255 | unused | 此案例不使用 SIM:INPUT。请使用下方命名命令或随时间变化的通道；修改此数值不产生案例特有效果。 |
| RFID 读卡器命令 (`READER:ENABLE`) | 禁用读卡器 (`0`); 启用读卡器 (`1`) |  | 先全局使能。模型每次有效采样重复一张固定有效卡；READ:COUNT 统计采样次数，不是不同卡数。 |
| 采样间隔 (`SAMPLE:PERIOD`) | 0.05 … 10 | s | 示例假定0.2秒采样；有效采样不快于此间隔。 |
| 采集请求 (`ACQ:ENABLE`) | 暂停 (`0`); 采集 (`1`) |  |  |
| 合成样本故障 (`SIM:FAULT`) | 正常 (`normal`); 冻结 (`freeze`); 畸形 (`malformed`); 断连 (`disconnect`) |  | 冻结保持样本并最终老化为STALE；畸形使无效；断连还停止输出。恢复正常不会重新使能输出。 |
| 明确使能输出 (`ENABLE`) | 0 … 1 |  |  |
| STOP并禁用输出 (`STOP`) | 0 … 1 |  |  |

### 这些数值表示什么

| 读回值 | 单位 | 模型/公式 | 解释 | 证据类别 |
| --- | --- | --- | --- | --- |
| 固定合成卡标识 (`CARD:ID`) |  | 读卡器确认使能时为0123456789 | 解析固定测试帧，并非观察的实物卡或可编程卡输入。 | synthetic_sample |
| 合成RFID帧标志 (`FRAME:VALID`) |  | 固定有效帧→1 | 禁用读卡后最后帧标志可能仍为1；请查看READER:ENABLE:ACK和QUALITY。 | synthetic_sample |
| RFID有效采样计数 (`READ:COUNT`) | count | 读卡器使能时每次采样+1 | 统计重复固定帧的采样次数，并非不同刷卡次数。 | synthetic_sample |
| 读卡器使能确认 (`READER:ENABLE:ACK`) |  | 明确读卡使能→1；禁用／STOP→0 | 模拟读卡许可，与全局ENABLED分开。 | accepted_command |
| 输出许可确认 (`ENABLED`) |  | 明确 ENABLE→1；STOP→0 | 模拟器接受的许可，并非电气通电观察。 | accepted_command |
| 采样质量 (`QUALITY`) |  | 正常→GOOD；冻结并超过时限→STALE；畸形→INVALID；断连→DISCONNECTED | 合成新鲜度与故障状态；不能认证硬件。 | synthetic_sample |

### 看不到预期结果时

先检查已连接、数据新鲜。确认 **Load example** 之后又点了 **Apply example**，需要时已使能输出。阅读界面失败信息；请求值与 ACK 是两个概念。STOP 或重启后必须重新明确使能。改变实验前先保存失败证据，不要把其他案例或运行的 PASS 当成本次结果。

以上判据是自主编写的合成模型预期行为。ACK 是模拟驱动确认，不是独立实物测量。本页不提供已核实的实物接线、引脚分配、模块身份或 WAGO 寄存器表；连接真实设备前必须另行核实。

[返回学习路线](<../../site/more-examples_zh.html>) · [早期完整案例参考](<../../site/lesson-34_zh.html>) · [可编辑路线源码](<../../docs/content/MORE_EXAMPLES_ZH.md>)

B6 · UART 2400 8N1 + GPIO enable

### 学习目标

展示RX/TX方向、使能极性、帧格式及身份数据隐私处理。

### 原理与计算示例

资料中的 RFID 示例使用 UART 2400 波特、8 数据位、无校验、1 停止位及 12 字节帧。串口读取可能拆分或合并帧；有限解析器需重同步并校验后再增加读取计数。卡号是数据，不能当作认证证明。

### 前提与器材

模拟只需要本版本和兼容 Python 环境，无需板卡或源笔记本。后续实物器材暂定为已识别的UART RFID 读卡器模块、合适控制器或接口、已核实供电，以及所需驱动或电平转换。准确元件型号与额定值尚未核实。

### 来源与静态阅读

来源引用: `34.RFID 射频卡模块实验.ipynb`. 原始来源 SHA256:

`10c7e6167bf9c7562f1b0561beb6a4ed22bf3ee4a59fb0e0547a4ed9e8d4768e`

/dev/ttyAMA0、2400波特8N1、超时1s；ENABLE17低有效，12字节帧为LF+10字符+CR。

- except Exception 未绑定e却打印e，无可靠finally清理，将串口短读当完整帧。

### 连接与资源分配

实物接线草案  准确设备尚未核实. 这些值来自提供的源码，不是批准线表。必须按准确板卡核对 BCM 与物理针脚编号。在分配共享管脚、地址、功率和接口所有权之前，不能同时连接多个课程。

| 接口 | 来源引用 |
| --- | --- |
| 源码中的 BCM GPIO | 17 |
| 源码明确的 I²C 地址 | 未明确记录 |
| 源码中的 ADC 通道 | 未明确记录 |

确认读卡器型号/协议及TTL或RS232电平，核对Pi4 UART映射与串口控制台占用，不能仅依赖Pi5注释。

### PV 参考 

SIM: `TRAIN:SIM:KIT:34:`  HW: `TRAIN:HW:KIT:34:`

公共设备、输出元数据和模拟控制见手册与 PV 搜索。下表为本案例目录中的通道。硬件命名空间为后续已核实后端预留。

| 后缀 | 类型 | 访问 | 单位 | 含义与限值 |
| --- | --- | --- | --- | --- |
| `CARD:ID` | string | ro |  | sample |
| `FRAME:VALID` | enum | ro |  | sample |
| `READ:COUNT` | integer | ro | count | sample |
| `READER:ENABLE` | enum | wo |  | command 0 .. 1 |
| `READER:ENABLE:ACK` | enum | ro |  | driver ack |

### 模拟操作

1. 运行 `doctor`，校验 `examples/sim.json`，再执行 `python -m epics_lab run --desktop`。
2. 选择案例 34，确认 SIM 模式、连接、质量及最后有效样本的年龄。
3. 观察基线。输入课程使用合成输入或按键控制；输出课程先明确使能，再修改允许范围内请求并比较确认。类型与限值见表。
4. 按下表练习正常场景。通过 `record` 或桌面操作保存，使用 `report` 重新打开，检查配置、质量、样本与输出位置。
5. 恢复 normal 故障状态，输出课程请求 STOP，停止记录并关闭本实例拥有的模拟器。

### 故障练习与结束清理

使用 `SIM:FAULT` 选择 `freeze`、`disconnect`、`malformed`，之后恢复 `normal`。冻结保留最后成功时间戳，超过配置阈值后陈旧；失联必须显示失联质量。无效值应被拒绝，不能把旧确认当作新接受。`SIM:DELAY` 用于有界延迟。输出在重连后需要明确重新使能。这里的场景是待执行程序，不是已有通过证书。

| 场景 | 步骤 |
| --- | --- |
| normal | 跨任意分片边界接收有效卡帧，按规则处理重复。 |
| invalid | 分片/粘连/非ASCII/错分隔及串口超时不得接受错误ID。 |
| stale | 冻结成功采样；超过配置时限后 QUALITY 为 STALE，时间戳不再推进。 |
| disconnect | 注入适配器失联；标记 DISCONNECTED，不再发布新的有效采样，再验证有限重试及重连。 |
| limits | 按拟定 PV 边界校验输入；启用实物后端前，依据准确模块型号批准电气及工作限值。 |
| stop | STOP 请求本课的非激活状态；模拟验证确认时限，实物阶段观察输出。重连或重启后必须明确重新使能。 |

### 验收记录

分别记录模拟输入、预期值和观察值，IOC 读写监视与时间戳，界面任务、保存和重开，双语内容和每种格式渲染。链接实际验证文件，未执行项目标为未测试。

实物记录仍未完成。填写准确设备和固件、已批准线表、供电、操作者和日期、参考仪器、容差、实测结果与证据路径。读取已购已知卡片，记录ID/协议，测试禁用及实际串口断连/重连。

### 可编辑实物接线记录——草案

下表仅转录源码观察，不能批准任何接线。实物使用前逐项填写目标端子、物理针脚、方向、电压域、供电/地、驱动级、总线所有权、参考图与核实人员。这里不推断电源与接地。

| 源码观察 | 准确目标端子 | 编号体系 | 方向/电平 | 核实证据 |
| --- | --- | --- | --- | --- |
| BCM 17 | 未核实——填写准确设备 | BCM；物理针脚未核实 | 未核实——填写准确设备 | 未核实——填写准确设备 |

### 来源与更新记录

手册 ID：`kit-34`。来源哈希随本 ID 保存在[目录](<../CATALOGUE.json>)。修改下列已维护来源或代码元数据后重建；不能通过修改生成手册来改变设备行为。

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 43. 套件案例 35：直流电机/风扇 {#manual-kit-35}

手册版本 2026-10-25.1。本手册用于模拟学习与参考。实际 IOC/客户端检查、文档页面检查与实物调试各自保留独立证据，请查阅当前交接和验证记录。合成模型观察与 ACK 不是独立实物测量。

风扇接受命令正向斜升再反向

### 做完一个完整实验

1. 在本版本目录打开 **Start_Kit_Examples.command**。在课程选择框选 **案例 35**，点击 **Start simulation**，等到 **SIM** 数据已连接且新鲜。
2. 在示例选择框选一个有名称的示例。点击 **Load example**：只填入有名称的控件，不发送设备请求。
3. 如果本页说明示例需要使能输出，点击 **Enable outputs**。载入示例不会自动使能。
4. 点击一次 **Apply example**。程序发送下面列出的有界步骤，等待预期观察，并按模型判据显示 **PASS** 或 **FAIL**。运行时观察数值；界面显示可能四舍五入，自动检查则使用下表的精确容差。如果步骤列出 STOP，程序会在结束前自动发送 STOP。也可改一个有名称的输入框，再点击相邻的 **Apply**，完成你自己的单项实验。
5. 点击 **Save selected lesson**，再点击 **Open saved result**。桌面在 `outputs/example-35-YYYYMMDD-HHMMSS-microseconds/` 下显示真实的完整结果目录。在 `report.html` 找到本案例、读回值与质量。卡片显示最后值和 **Recorded range（记录范围）**；步骤以 STOP 结束时，最后的输出 ACK 可能为零。通过 **Scalar CSV** 链接（`scalars.csv`）查找先前各步数值，通过目录中的 `commands.jsonl` 查看请求，并记下完整目录。保存报错不代表已有结果。
6. 点击 **STOP**，有相应状态时等到输出已禁用、停止已确认；再点击 **Stop simulation**。重新打开已保存结果。打开 HTML 报告不会发送设备请求。

网页用于阅读，链接不会启动桌面或发送控制。这里仅使用本机模拟器，无需板卡或接线。

### 精确示例与观察结果


**输出使能：点击 Apply example 前必须使能。**

#### 风扇接受命令正向斜升再反向

| 步骤 | Apply example 发出的请求 | 预期软件观察 |
| --- | --- | --- |
| 1 | 速度变化 100 百分点的时间 (`RAMP:TIME`) → `1`; 风扇速度请求 (`SPEED:SET`) → `50` | 约 1 s 后：合成风扇速度命令确认 (`SPEED:ACK`) ≈ `50` ± 0.1; 模型方向码 (`DIRECTION`) = `1`. 设一秒变化100百分点，要求+50%。 |
| 2 | 风扇速度请求 (`SPEED:SET`) → `-50` | 约 1.5 s 后：合成风扇速度命令确认 (`SPEED:ACK`) ≈ `-50` ± 0.1; 模型方向码 (`DIRECTION`) = `0`. 请求-50%；留时间跨越100百分点。 |
| 3 | 风扇速度请求 (`SPEED:SET`) → `0` | 约 1 s 后：合成风扇速度命令确认 (`SPEED:ACK`) ≈ `0` ± 0.1. 请求0，等待接受命令稳定。 |
| 4 | STOP并禁用输出 (`STOP`) → `1` | 约 0.5 s 后：输出许可确认 (`ENABLED`) = `0`; STOP:ACK (`STOP:ACK`) = `1`. 示例发送 STOP；确认输出已禁用，再保存运行。 |


### 下次可自行修改的控件

| 控件 | 允许范围/选项 | 单位 | 含义 |
| --- | --- | --- | --- |
| 未使用的测试量（当前模型） (`SIM:INPUT`) | 0 … 255 | unused | 此案例不使用 SIM:INPUT。请使用下方命名命令或随时间变化的通道；修改此数值不产生案例特有效果。 |
| 风扇速度请求 (`SPEED:SET`) | -100 … 100 | % | 带符号模型命令；负值反向。SPEED:ACK是带斜率命令，并非转速表。 |
| 速度变化 100 百分点的时间 (`RAMP:TIME`) | 0.05 … 60 | s | 模型斜率上限为 100/RAMP:TIME 百分点每秒，与请求幅度无关。 |
| 采样间隔 (`SAMPLE:PERIOD`) | 0.05 … 10 | s | 示例假定0.2秒采样；有效采样不快于此间隔。 |
| 采集请求 (`ACQ:ENABLE`) | 暂停 (`0`); 采集 (`1`) |  |  |
| 合成样本故障 (`SIM:FAULT`) | 正常 (`normal`); 冻结 (`freeze`); 畸形 (`malformed`); 断连 (`disconnect`) |  | 冻结保持样本并最终老化为STALE；畸形使无效；断连还停止输出。恢复正常不会重新使能输出。 |
| 明确使能输出 (`ENABLE`) | 0 … 1 |  |  |
| STOP并禁用输出 (`STOP`) | 0 … 1 |  |  |

### 这些数值表示什么

| 读回值 | 单位 | 模型/公式 | 解释 | 证据类别 |
| --- | --- | --- | --- | --- |
| 合成风扇速度命令确认 (`SPEED:ACK`) | % | 以<=100/RAMP:TIME百分点每秒接近目标 | 带斜率的已接受命令；无转速表或实物速度测量。 | accepted_command |
| 模型方向码 (`DIRECTION`) |  | 摇杆：中=0／高=1／低=2；编码器：输入>=0→1；风扇：ACK>=0→1 | 案例特定的合成状态；零速风扇与保持中的编码器报 1。 | accepted_command |
| 输出许可确认 (`ENABLED`) |  | 明确 ENABLE→1；STOP→0 | 模拟器接受的许可，并非电气通电观察。 | accepted_command |
| 采样质量 (`QUALITY`) |  | 正常→GOOD；冻结并超过时限→STALE；畸形→INVALID；断连→DISCONNECTED | 合成新鲜度与故障状态；不能认证硬件。 | synthetic_sample |

### 看不到预期结果时

先检查已连接、数据新鲜。确认 **Load example** 之后又点了 **Apply example**，需要时已使能输出。阅读界面失败信息；请求值与 ACK 是两个概念。STOP 或重启后必须重新明确使能。改变实验前先保存失败证据，不要把其他案例或运行的 PASS 当成本次结果。

以上判据是自主编写的合成模型预期行为。ACK 是模拟驱动确认，不是独立实物测量。本页不提供已核实的实物接线、引脚分配、模块身份或 WAGO 寄存器表；连接真实设备前必须另行核实。

[返回学习路线](<../../site/more-examples_zh.html>) · [早期完整案例参考](<../../site/lesson-35_zh.html>) · [可编辑路线源码](<../../docs/content/MORE_EXAMPLES_ZH.md>)

B7 · GPIO motor-driver inputs

### 学习目标

展示功率/逻辑分离、换向互锁、输出斜坡及无测速反馈事实。

### 原理与计算示例

直流电机或风扇需要额定驱动器，并在需要时单独计算供电预算。占空比请求和方向命令不是实测转速。应使用有限斜坡和明确停止，实物前核实驱动真值表、滑行或制动行为以及感性保护。

### 前提与器材

模拟只需要本版本和兼容 Python 环境，无需板卡或源笔记本。后续实物器材暂定为已识别的直流电机/风扇模块、合适控制器或接口、已核实供电，以及所需驱动或电平转换。准确元件型号与额定值尚未核实。

### 来源与静态阅读

来源引用: `35.直流电机风扇模块实验.ipynb`. 原始来源 SHA256:

`6bcdb927ff698a45f8435856886a69e1a15c218ff4421ef080e4e40201497dd7`

Motor 正向17/反向18/使能19，正转/停/反转/停各5s。

- 本次静态阅读未确认其他缺陷；不代表代码正确性认证。

### 连接与资源分配

实物接线草案  准确设备尚未核实. 这些值来自提供的源码，不是批准线表。必须按准确板卡核对 BCM 与物理针脚编号。在分配共享管脚、地址、功率和接口所有权之前，不能同时连接多个课程。

| 接口 | 来源引用 |
| --- | --- |
| 源码中的 BCM GPIO | 17, 18, 19 |
| 源码明确的 I²C 地址 | 未明确记录 |
| 源码中的 ADC 通道 | 未明确记录 |

核对驱动拓扑、电机/电源额定值、共地、保护、使能极性及换向行为，GPIO不可直接驱动电机。

### PV 参考 

SIM: `TRAIN:SIM:KIT:35:`  HW: `TRAIN:HW:KIT:35:`

公共设备、输出元数据和模拟控制见手册与 PV 搜索。下表为本案例目录中的通道。硬件命名空间为后续已核实后端预留。

| 后缀 | 类型 | 访问 | 单位 | 含义与限值 |
| --- | --- | --- | --- | --- |
| `SPEED:SET` | float | rw | % | requested value -100 .. 100 |
| `SPEED:ACK` | float | ro | % | driver ack |
| `DIRECTION` | enum | ro |  | driver ack |
| `RAMP:TIME` | float | rw | s | configured parameter 0.05 .. 60 |

### 模拟操作

1. 运行 `doctor`，校验 `examples/sim.json`，再执行 `python -m epics_lab run --desktop`。
2. 选择案例 35，确认 SIM 模式、连接、质量及最后有效样本的年龄。
3. 观察基线。输入课程使用合成输入或按键控制；输出课程先明确使能，再修改允许范围内请求并比较确认。类型与限值见表。
4. 按下表练习正常场景。通过 `record` 或桌面操作保存，使用 `report` 重新打开，检查配置、质量、样本与输出位置。
5. 恢复 normal 故障状态，输出课程请求 STOP，停止记录并关闭本实例拥有的模拟器。

### 故障练习与结束清理

使用 `SIM:FAULT` 选择 `freeze`、`disconnect`、`malformed`，之后恢复 `normal`。冻结保留最后成功时间戳，超过配置阈值后陈旧；失联必须显示失联质量。无效值应被拒绝，不能把旧确认当作新接受。`SIM:DELAY` 用于有界延迟。输出在重连后需要明确重新使能。这里的场景是待执行程序，不是已有通过证书。

| 场景 | 步骤 |
| --- | --- |
| normal | 受限斜坡、停止及带明确死区的换向。 |
| invalid | 拒绝速度越界、方向冲突及重连自动使能；堵转模型须明确。 |
| stale | 冻结成功采样；超过配置时限后 QUALITY 为 STALE，时间戳不再推进。 |
| disconnect | 注入适配器失联；标记 DISCONNECTED，不再发布新的有效采样，再验证有限重试及重连。 |
| limits | 按拟定 PV 边界校验输入；启用实物后端前，依据准确模块型号批准电气及工作限值。 |
| stop | STOP 请求本课的非激活状态；模拟验证确认时限，实物阶段观察输出。重连或重启后必须明确重新使能。 |

### 验收记录

分别记录模拟输入、预期值和观察值，IOC 读写监视与时间戳，界面任务、保存和重开，双语内容和每种格式渲染。链接实际验证文件，未执行项目标为未测试。

实物记录仍未完成。填写准确设备和固件、已批准线表、供电、操作者和日期、参考仪器、容差、实测结果与证据路径。观察旋转方向及停止，按批准方式测量供电/电流；RPM须增加测速器，不能用命令回显。

### 可编辑实物接线记录——草案

下表仅转录源码观察，不能批准任何接线。实物使用前逐项填写目标端子、物理针脚、方向、电压域、供电/地、驱动级、总线所有权、参考图与核实人员。这里不推断电源与接地。

| 源码观察 | 准确目标端子 | 编号体系 | 方向/电平 | 核实证据 |
| --- | --- | --- | --- | --- |
| BCM 17 | 未核实——填写准确设备 | BCM；物理针脚未核实 | 未核实——填写准确设备 | 未核实——填写准确设备 |
| BCM 18 | 未核实——填写准确设备 | BCM；物理针脚未核实 | 未核实——填写准确设备 | 未核实——填写准确设备 |
| BCM 19 | 未核实——填写准确设备 | BCM；物理针脚未核实 | 未核实——填写准确设备 | 未核实——填写准确设备 |

### 来源与更新记录

手册 ID：`kit-35`。来源哈希随本 ID 保存在[目录](<../CATALOGUE.json>)。修改下列已维护来源或代码元数据后重建；不能通过修改生成手册来改变设备行为。

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 44. 套件案例 36：减速步进电机 {#manual-kit-36}

手册版本 2026-10-25.1。本手册用于模拟学习与参考。实际 IOC/客户端检查、文档页面检查与实物调试各自保留独立证据，请查阅当前交接和验证记录。合成模型观察与 ACK 不是独立实物测量。

命令64步，再返回64步

### 做完一个完整实验

1. 在本版本目录打开 **Start_Kit_Examples.command**。在课程选择框选 **案例 36**，点击 **Start simulation**，等到 **SIM** 数据已连接且新鲜。
2. 在示例选择框选一个有名称的示例。点击 **Load example**：只填入有名称的控件，不发送设备请求。
3. 如果本页说明示例需要使能输出，点击 **Enable outputs**。载入示例不会自动使能。
4. 点击一次 **Apply example**。程序发送下面列出的有界步骤，等待预期观察，并按模型判据显示 **PASS** 或 **FAIL**。运行时观察数值；界面显示可能四舍五入，自动检查则使用下表的精确容差。如果步骤列出 STOP，程序会在结束前自动发送 STOP。也可改一个有名称的输入框，再点击相邻的 **Apply**，完成你自己的单项实验。
5. 点击 **Save selected lesson**，再点击 **Open saved result**。桌面在 `outputs/example-36-YYYYMMDD-HHMMSS-microseconds/` 下显示真实的完整结果目录。在 `report.html` 找到本案例、读回值与质量。卡片显示最后值和 **Recorded range（记录范围）**；步骤以 STOP 结束时，最后的输出 ACK 可能为零。通过 **Scalar CSV** 链接（`scalars.csv`）查找先前各步数值，通过目录中的 `commands.jsonl` 查看请求，并记下完整目录。保存报错不代表已有结果。
6. 点击 **STOP**，有相应状态时等到输出已禁用、停止已确认；再点击 **Stop simulation**。重新打开已保存结果。打开 HTML 报告不会发送设备请求。

网页用于阅读，链接不会启动桌面或发送控制。这里仅使用本机模拟器，无需板卡或接线。

### 精确示例与观察结果


**输出使能：点击 Apply example 前必须使能。**

#### 命令64步，再返回64步

| 步骤 | Apply example 发出的请求 | 预期软件观察 |
| --- | --- | --- |
| 1 | 步进速度请求 (`SPEED:SET`) → `6`; 相对移动步数 (`MOVE:STEPS`) → `64`; 开始已准备的相对移动 (`MOVE:START`) → `1` | 约 1.5 s 后：累计命令步数 (`STEPS:COMMANDED`) = `64`; 合成移动活动状态 (`BUSY`) = `0`. 准备6rpm及+64步；明确开始有界移动。 |
| 2 | 相对移动步数 (`MOVE:STEPS`) → `-64`; 开始已准备的相对移动 (`MOVE:START`) → `1` | 约 1.5 s 后：累计命令步数 (`STEPS:COMMANDED`) = `0`; 合成移动活动状态 (`BUSY`) = `0`. 准备-64步并开始；软件累计命令数恢复0。 |
| 3 | STOP并禁用输出 (`STOP`) → `1` | 约 0.5 s 后：输出许可确认 (`ENABLED`) = `0`; STOP:ACK (`STOP:ACK`) = `1`. 示例发送 STOP；确认输出已禁用，再保存运行。 |


### 下次可自行修改的控件

| 控件 | 允许范围/选项 | 单位 | 含义 |
| --- | --- | --- | --- |
| 未使用的测试量（当前模型） (`SIM:INPUT`) | 0 … 255 | unused | 此案例不使用 SIM:INPUT。请使用下方命名命令或随时间变化的通道；修改此数值不产生案例特有效果。 |
| 步进速度请求 (`SPEED:SET`) | 0 … 120 | rpm | 开环模型用每圈2048步。先设相对步数，再明确开始；仅设速度不启动移动。 |
| 相对移动步数 (`MOVE:STEPS`) | -10000 … 10000 | step |  |
| 开始已准备的相对移动 (`MOVE:START`) | 0 … 1 |  |  |
| 采样间隔 (`SAMPLE:PERIOD`) | 0.05 … 10 | s | 示例假定0.2秒采样；有效采样不快于此间隔。 |
| 采集请求 (`ACQ:ENABLE`) | 暂停 (`0`); 采集 (`1`) |  |  |
| 合成样本故障 (`SIM:FAULT`) | 正常 (`normal`); 冻结 (`freeze`); 畸形 (`malformed`); 断连 (`disconnect`) |  | 冻结保持样本并最终老化为STALE；畸形使无效；断连还停止输出。恢复正常不会重新使能输出。 |
| 明确使能输出 (`ENABLE`) | 0 … 1 |  |  |
| STOP并禁用输出 (`STOP`) | 0 … 1 |  |  |

### 这些数值表示什么

| 读回值 | 单位 | 模型/公式 | 解释 | 证据类别 |
| --- | --- | --- | --- | --- |
| 步进速度请求 (`SPEED:SET`) | rpm | 配置rpm；rpm>0时每样本步数=max(1,int(rpm×2048/60×间隔)) | 开环速度请求，并非转轴速度反馈。 | accepted_configuration |
| 累计命令步数 (`STEPS:COMMANDED`) | step | 累计有界相对移动；STOP保留累计数 | 仅开环软件步数；无编码器、回零或位置验证。 | synthetic_sample |
| 合成移动活动状态 (`BUSY`) |  | 剩余步数不为0时为1；STOP→0 | 模型运动状态，并非实物限位或堵转检查。 | accepted_command |
| 输出许可确认 (`ENABLED`) |  | 明确 ENABLE→1；STOP→0 | 模拟器接受的许可，并非电气通电观察。 | accepted_command |
| 采样质量 (`QUALITY`) |  | 正常→GOOD；冻结并超过时限→STALE；畸形→INVALID；断连→DISCONNECTED | 合成新鲜度与故障状态；不能认证硬件。 | synthetic_sample |

### 看不到预期结果时

先检查已连接、数据新鲜。确认 **Load example** 之后又点了 **Apply example**，需要时已使能输出。阅读界面失败信息；请求值与 ACK 是两个概念。STOP 或重启后必须重新明确使能。改变实验前先保存失败证据，不要把其他案例或运行的 PASS 当成本次结果。

以上判据是自主编写的合成模型预期行为。ACK 是模拟驱动确认，不是独立实物测量。本页不提供已核实的实物接线、引脚分配、模块身份或 WAGO 寄存器表；连接真实设备前必须另行核实。

[返回学习路线](<../../site/more-examples_zh.html>) · [早期完整案例参考](<../../site/lesson-36_zh.html>) · [可编辑路线源码](<../../docs/content/MORE_EXAMPLES_ZH.md>)

B7 · GPIO four-coil driver

### 学习目标

说明请求与实际步数、减速比近似、有界移动及线圈策略。

### 原理与计算示例

步进驱动器按序施加线圈状态。命令步数代表已发出的转换，丢步时不能证明实际位置。每步角度取决于电机步数、驱动序列和减速比。每次移动都应有限长并可取消，同时说明线圈关闭行为。

### 前提与器材

模拟只需要本版本和兼容 Python 环境，无需板卡或源笔记本。后续实物器材暂定为已识别的减速步进电机模块、合适控制器或接口、已核实供电，以及所需驱动或电平转换。准确元件型号与额定值尚未核实。

### 来源与静态阅读

来源引用: `36.步进电机驱动模块实验.ipynb`. 原始来源 SHA256:

`fa371c96b34aaef80aba6d70a16d2b4def9e61e362efac107baf4b0f3c8d8ec3`

管脚17/18/19/20；源300rpm、32内部步×64减速=2048请求步，助手step()为阻塞。

- 无限重复移动、无电机清理、助手阻塞且不可取消；方向符号及300rpm待核实。

### 连接与资源分配

实物接线草案  准确设备尚未核实. 这些值来自提供的源码，不是批准线表。必须按准确板卡核对 BCM 与物理针脚编号。在分配共享管脚、地址、功率和接口所有权之前，不能同时连接多个课程。

| 接口 | 来源引用 |
| --- | --- |
| 源码中的 BCM GPIO | 17, 18, 19, 20 |
| 源码明确的 I²C 地址 | 未明确记录 |
| 源码中的 ADC 通道 | 未明确记录 |

核对电机/驱动、线圈次序、减速比及可行步频，单独定义停止保持/断电策略；只有真实限位/原点装置才能加入相应验收。

### PV 参考 

SIM: `TRAIN:SIM:KIT:36:`  HW: `TRAIN:HW:KIT:36:`

公共设备、输出元数据和模拟控制见手册与 PV 搜索。下表为本案例目录中的通道。硬件命名空间为后续已核实后端预留。

| 后缀 | 类型 | 访问 | 单位 | 含义与限值 |
| --- | --- | --- | --- | --- |
| `SPEED:SET` | float | rw | rpm | configured parameter 0 .. 120 |
| `MOVE:STEPS` | integer | rw | step | requested value -10000 .. 10000 |
| `MOVE:START` | enum | wo |  | command 0 .. 1 |
| `STEPS:COMMANDED` | integer | ro | step | inferred step count |
| `BUSY` | enum | ro |  | driver ack |

### 模拟操作

1. 运行 `doctor`，校验 `examples/sim.json`，再执行 `python -m epics_lab run --desktop`。
2. 选择案例 36，确认 SIM 模式、连接、质量及最后有效样本的年龄。
3. 观察基线。输入课程使用合成输入或按键控制；输出课程先明确使能，再修改允许范围内请求并比较确认。类型与限值见表。
4. 按下表练习正常场景。通过 `record` 或桌面操作保存，使用 `report` 重新打开，检查配置、质量、样本与输出位置。
5. 恢复 normal 故障状态，输出课程请求 STOP，停止记录并关闭本实例拥有的模拟器。

### 故障练习与结束清理

使用 `SIM:FAULT` 选择 `freeze`、`disconnect`、`malformed`，之后恢复 `normal`。冻结保留最后成功时间戳，超过配置阈值后陈旧；失联必须显示失联质量。无效值应被拒绝，不能把旧确认当作新接受。`SIM:DELAY` 用于有界延迟。输出在重连后需要明确重新使能。这里的场景是待执行程序，不是已有通过证书。

| 场景 | 步骤 |
| --- | --- |
| normal | 有限正反步进，支持有界取消并记录命令步数。 |
| invalid | 测试零/负/过高速度、过长移动、移动中停止及模型失步，不把命令步数推断为实际位置。 |
| stale | 冻结成功采样；超过配置时限后 QUALITY 为 STALE，时间戳不再推进。 |
| disconnect | 注入适配器失联；标记 DISCONNECTED，不再发布新的有效采样，再验证有限重试及重连。 |
| limits | 按拟定 PV 边界校验输入；启用实物后端前，依据准确模块型号批准电气及工作限值。 |
| stop | STOP 请求本课的非激活状态；模拟验证确认时限，实物阶段观察输出。重连或重启后必须明确重新使能。 |

### 验收记录

分别记录模拟输入、预期值和观察值，IOC 读写监视与时间戳，界面任务、保存和重开，双语内容和每种格式渲染。链接实际验证文件，未执行项目标为未测试。

实物记录仍未完成。填写准确设备和固件、已批准线表、供电、操作者和日期、参考仪器、容差、实测结果与证据路径。观察已知有限移动/方向及停止延迟，独立核实减速比；实测位置需编码器/参考。

### 可编辑实物接线记录——草案

下表仅转录源码观察，不能批准任何接线。实物使用前逐项填写目标端子、物理针脚、方向、电压域、供电/地、驱动级、总线所有权、参考图与核实人员。这里不推断电源与接地。

| 源码观察 | 准确目标端子 | 编号体系 | 方向/电平 | 核实证据 |
| --- | --- | --- | --- | --- |
| BCM 17 | 未核实——填写准确设备 | BCM；物理针脚未核实 | 未核实——填写准确设备 | 未核实——填写准确设备 |
| BCM 18 | 未核实——填写准确设备 | BCM；物理针脚未核实 | 未核实——填写准确设备 | 未核实——填写准确设备 |
| BCM 19 | 未核实——填写准确设备 | BCM；物理针脚未核实 | 未核实——填写准确设备 | 未核实——填写准确设备 |
| BCM 20 | 未核实——填写准确设备 | BCM；物理针脚未核实 | 未核实——填写准确设备 | 未核实——填写准确设备 |

### 来源与更新记录

手册 ID：`kit-36`。来源哈希随本 ID 保存在[目录](<../CATALOGUE.json>)。修改下列已维护来源或代码元数据后重建；不能通过修改生成手册来改变设备行为。

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 45. 套件案例 37：PIR 热释电运动指示 {#manual-kit-37}

手册版本 2026-10-25.1。本手册用于模拟学习与参考。实际 IOC/客户端检查、文档页面检查与实物调试各自保留独立证据，请查阅当前交接和验证记录。合成模型观察与 ACK 不是独立实物测量。

预热后比较PIR静止与运动

### 做完一个完整实验

1. 在本版本目录打开 **Start_Kit_Examples.command**。在课程选择框选 **案例 37**，点击 **Start simulation**，等到 **SIM** 数据已连接且新鲜。
2. 在示例选择框选一个有名称的示例。点击 **Load example**：只填入有名称的控件，不发送设备请求。
3. 如果本页说明示例需要使能输出，点击 **Enable outputs**。载入示例不会自动使能。
4. 点击一次 **Apply example**。程序发送下面列出的有界步骤，等待预期观察，并按模型判据显示 **PASS** 或 **FAIL**。运行时观察数值；界面显示可能四舍五入，自动检查则使用下表的精确容差。如果步骤列出 STOP，程序会在结束前自动发送 STOP。也可改一个有名称的输入框，再点击相邻的 **Apply**，完成你自己的单项实验。
5. 点击 **Save selected lesson**，再点击 **Open saved result**。桌面在 `outputs/example-37-YYYYMMDD-HHMMSS-microseconds/` 下显示真实的完整结果目录。在 `report.html` 找到本案例、读回值与质量。卡片显示最后值和 **Recorded range（记录范围）**；步骤以 STOP 结束时，最后的输出 ACK 可能为零。通过 **Scalar CSV** 链接（`scalars.csv`）查找先前各步数值，通过目录中的 `commands.jsonl` 查看请求，并记下完整目录。保存报错不代表已有结果。
6. 点击 **STOP**，有相应状态时等到输出已禁用、停止已确认；再点击 **Stop simulation**。重新打开已保存结果。打开 HTML 报告不会发送设备请求。

网页用于阅读，链接不会启动桌面或发送控制。这里仅使用本机模拟器，无需板卡或接线。

### 精确示例与观察结果


**输出使能：点击 Apply example 前必须使能。**

#### 预热后比较PIR静止与运动

| 步骤 | Apply example 发出的请求 | 预期软件观察 |
| --- | --- | --- |
| 1 | PIR 启动抑制时间 (`WARMUP`) → `0`; PIR 运动电平 (`SIM:INPUT`) → `0` | 约 0.5 s 后：PIR运动标志 (`MOTION`) = `0`; 合成 RGB 占空比三元组 (`RGB:ACK`) = `[0, 100, 0]`. 教学预热设0秒并输入未激活；预期绿色。 |
| 2 | PIR 运动电平 (`SIM:INPUT`) → `1` | 约 0.5 s 后：PIR运动标志 (`MOTION`) = `1`; 合成 RGB 占空比三元组 (`RGB:ACK`) = `[100, 0, 0]`; 已接受事件计数 (`EVENT:COUNT`) ≥ `1`. 输入运动1；红色出现、事件计数增加。 |
| 3 | PIR 运动电平 (`SIM:INPUT`) → `0`; PIR 启动抑制时间 (`WARMUP`) → `1` | 约 0.5 s 后：PIR运动标志 (`MOTION`) = `0`. 恢复未激活0及一秒参考预热。 |
| 4 | STOP并禁用输出 (`STOP`) → `1` | 约 0.5 s 后：输出许可确认 (`ENABLED`) = `0`; STOP:ACK (`STOP:ACK`) = `1`. 示例发送 STOP；确认输出已禁用，再保存运行。 |


### 下次可自行修改的控件

| 控件 | 允许范围/选项 | 单位 | 含义 |
| --- | --- | --- | --- |
| PIR 运动电平 (`SIM:INPUT`) | 关闭／未激活 (`0`); 开启／激活 (`1`) |  | 强制合成电平：0 未激活、1 激活。极性是教学约定，并非已核实接线。 |
| PIR 启动抑制时间 (`WARMUP`) | 0 … 120 | s | 从模型创建时开始计时，而非修改此设置时；期间强制运动状态为 0。 |
| 采样间隔 (`SAMPLE:PERIOD`) | 0.05 … 10 | s | 示例假定0.2秒采样；有效采样不快于此间隔。 |
| 采集请求 (`ACQ:ENABLE`) | 暂停 (`0`); 采集 (`1`) |  |  |
| 合成样本故障 (`SIM:FAULT`) | 正常 (`normal`); 冻结 (`freeze`); 畸形 (`malformed`); 断连 (`disconnect`) |  | 冻结保持样本并最终老化为STALE；畸形使无效；断连还停止输出。恢复正常不会重新使能输出。 |
| 明确使能输出 (`ENABLE`) | 0 … 1 |  |  |
| STOP并禁用输出 (`STOP`) | 0 … 1 |  |  |

### 这些数值表示什么

| 读回值 | 单位 | 模型/公式 | 解释 | 证据类别 |
| --- | --- | --- | --- | --- |
| PIR运动标志 (`MOTION`) |  | 强制输入>0→1；输入=0→0；可用时应用边沿间隔；PIR预热期间抑制 | 具有教学极性约定的合成电平，并非独立观察的传感器反馈。 | synthetic_sample |
| 已接受事件计数 (`EVENT:COUNT`) | count | 有效未激活→激活边沿 +1；声音案例在 RAW>THRESHOLD 且间隔>0.5 s 时增加 | 合成事件，并非独立观察的物理脉冲；STOP 不清零此计数。 | synthetic_sample |
| 合成 RGB 占空比三元组 (`RGB:ACK`) | % | 红外固定红；PIR运动红／静止绿；温度低蓝／正常绿／高红；禁用→[0,0,0] | 模拟驱动确认，并非各通道实测亮度。 | accepted_command |
| 输出许可确认 (`ENABLED`) |  | 明确 ENABLE→1；STOP→0 | 模拟器接受的许可，并非电气通电观察。 | accepted_command |
| 采样质量 (`QUALITY`) |  | 正常→GOOD；冻结并超过时限→STALE；畸形→INVALID；断连→DISCONNECTED | 合成新鲜度与故障状态；不能认证硬件。 | synthetic_sample |

### 看不到预期结果时

先检查已连接、数据新鲜。确认 **Load example** 之后又点了 **Apply example**，需要时已使能输出。阅读界面失败信息；请求值与 ACK 是两个概念。STOP 或重启后必须重新明确使能。改变实验前先保存失败证据，不要把其他案例或运行的 PASS 当成本次结果。

以上判据是自主编写的合成模型预期行为。ACK 是模拟驱动确认，不是独立实物测量。本页不提供已核实的实物接线、引脚分配、模块身份或 WAGO 寄存器表；连接真实设备前必须另行核实。

[返回学习路线](<../../site/more-examples_zh.html>) · [早期完整案例参考](<../../site/lesson-37_zh.html>) · [可编辑路线源码](<../../docs/content/MORE_EXAMPLES_ZH.md>)

B6 · GPIO PIR + RGB outputs

### 学习目标

说明运动与占用状态区别、预热及可调延迟。

### 原理与计算示例

PIR 模块检测视场中热辐射的变化。预热与再触发时间影响数字输出。运动指示既不是人数，也不是温度测量；本课学习预热质量状态与有效事件计数。

### 前提与器材

模拟只需要本版本和兼容 Python 环境，无需板卡或源笔记本。后续实物器材暂定为已识别的PIR 热释电运动指示模块、合适控制器或接口、已核实供电，以及所需驱动或电平转换。准确元件型号与额定值尚未核实。

### 来源与静态阅读

来源引用: `37.PIR人热释电感应模块实验.ipynb`. 原始来源 SHA256:

`2ceb6200e8dba4cfe1f903dd90fc3202a874325d22e00a3501bf6c6b852175d8`

MotionSensor17、RGB18/19/27；激活黄、非激活蓝，循环0.1s。

- 本次静态阅读未确认其他缺陷；不代表代码正确性认证。

### 连接与资源分配

实物接线草案  准确设备尚未核实. 这些值来自提供的源码，不是批准线表。必须按准确板卡核对 BCM 与物理针脚编号。在分配共享管脚、地址、功率和接口所有权之前，不能同时连接多个课程。

| 接口 | 来源引用 |
| --- | --- |
| 源码中的 BCM GPIO | 17, 18, 19, 27 |
| 源码明确的 I²C 地址 | 未明确记录 |
| 源码中的 ADC 通道 | 未明确记录 |

核实PIR供电/逻辑、预热、重触发及灵敏度，RGB管脚与案例2不同。

### PV 参考 

SIM: `TRAIN:SIM:KIT:37:`  HW: `TRAIN:HW:KIT:37:`

公共设备、输出元数据和模拟控制见手册与 PV 搜索。下表为本案例目录中的通道。硬件命名空间为后续已核实后端预留。

| 后缀 | 类型 | 访问 | 单位 | 含义与限值 |
| --- | --- | --- | --- | --- |
| `MOTION` | enum | ro |  | sample |
| `EVENT:COUNT` | integer | ro | count | sample |
| `WARMUP` | float | rw | s | configured parameter 0 .. 120 |
| `RGB:ACK` | float_array | ro | % | driver ack |

### 模拟操作

1. 运行 `doctor`，校验 `examples/sim.json`，再执行 `python -m epics_lab run --desktop`。
2. 选择案例 37，确认 SIM 模式、连接、质量及最后有效样本的年龄。
3. 观察基线。输入课程使用合成输入或按键控制；输出课程先明确使能，再修改允许范围内请求并比较确认。类型与限值见表。
4. 按下表练习正常场景。通过 `record` 或桌面操作保存，使用 `report` 重新打开，检查配置、质量、样本与输出位置。
5. 恢复 normal 故障状态，输出课程请求 STOP，停止记录并关闭本实例拥有的模拟器。

### 故障练习与结束清理

使用 `SIM:FAULT` 选择 `freeze`、`disconnect`、`malformed`，之后恢复 `normal`。冻结保留最后成功时间戳，超过配置阈值后陈旧；失联必须显示失联质量。无效值应被拒绝，不能把旧确认当作新接受。`SIM:DELAY` 用于有界延迟。输出在重连后需要明确重新使能。这里的场景是待执行程序，不是已有通过证书。

| 场景 | 步骤 |
| --- | --- |
| normal | 预热后模拟有/无运动，并包含保持/重触发模型。 |
| invalid | 预热及重触发抖动不能重复计人，模拟输出卡死。 |
| stale | 冻结成功采样；超过配置时限后 QUALITY 为 STALE，时间戳不再推进。 |
| disconnect | 注入适配器失联；标记 DISCONNECTED，不再发布新的有效采样，再验证有限重试及重连。 |
| limits | 按拟定 PV 边界校验输入；启用实物后端前，依据准确模块型号批准电气及工作限值。 |
| stop | STOP 请求本课的非激活状态；模拟验证确认时限，实物阶段观察输出。重连或重启后必须明确重新使能。 |

### 验收记录

分别记录模拟输入、预期值和观察值，IOC 读写监视与时间戳，界面任务、保存和重开，双语内容和每种格式渲染。链接实际验证文件，未执行项目标为未测试。

实物记录仍未完成。填写准确设备和固件、已批准线表、供电、操作者和日期、参考仪器、容差、实测结果与证据路径。记录受控运动下预热、检测/复位时序，未触发不等于无人。

### 可编辑实物接线记录——草案

下表仅转录源码观察，不能批准任何接线。实物使用前逐项填写目标端子、物理针脚、方向、电压域、供电/地、驱动级、总线所有权、参考图与核实人员。这里不推断电源与接地。

| 源码观察 | 准确目标端子 | 编号体系 | 方向/电平 | 核实证据 |
| --- | --- | --- | --- | --- |
| BCM 17 | 未核实——填写准确设备 | BCM；物理针脚未核实 | 未核实——填写准确设备 | 未核实——填写准确设备 |
| BCM 18 | 未核实——填写准确设备 | BCM；物理针脚未核实 | 未核实——填写准确设备 | 未核实——填写准确设备 |
| BCM 19 | 未核实——填写准确设备 | BCM；物理针脚未核实 | 未核实——填写准确设备 | 未核实——填写准确设备 |
| BCM 27 | 未核实——填写准确设备 | BCM；物理针脚未核实 | 未核实——填写准确设备 | 未核实——填写准确设备 |

### 来源与更新记录

手册 ID：`kit-37`。来源哈希随本 ID 保存在[目录](<../CATALOGUE.json>)。修改下列已维护来源或代码元数据后重建；不能通过修改生成手册来改变设备行为。

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 46. 套件案例 38：MAX30102 光电脉搏教学传感器 {#manual-kit-38}

手册版本 2026-10-25.1。本手册用于模拟学习与参考。实际 IOC/客户端检查、文档页面检查与实物调试各自保留独立证据，请查阅当前交接和验证记录。合成模型观察与 ACK 不是独立实物测量。

采集光学演示数据并查看无效生理标志

### 做完一个完整实验

1. 在本版本目录打开 **Start_Kit_Examples.command**。在课程选择框选 **案例 38**，点击 **Start simulation**，等待 **SIM** 已连接、**合成样本故障 = 正常**。新鲜的 **GOOD** 数据可以开始；已连接、故障正常、采集暂停的 **ACQ:ENABLE=0 / QUALITY=STALE** 状态也可执行本案例的明确重启示例。
2. 在示例选择框选一个有名称的示例。点击 **Load example**：只填入有名称的控件，不发送设备请求。
3. 如果本页说明示例需要使能输出，点击 **Enable outputs**。载入示例不会自动使能。
4. 点击一次 **Apply example**。程序发送下面列出的有界步骤，等待预期观察，并按模型判据显示 **PASS** 或 **FAIL**。运行时观察数值；界面显示可能四舍五入，自动检查则使用下表的精确容差。如果步骤列出 STOP，程序会在结束前自动发送 STOP。也可改一个有名称的输入框，再点击相邻的 **Apply**，完成你自己的单项实验。
5. 点击 **Save selected lesson**，再点击 **Open saved result**。桌面在 `outputs/example-38-YYYYMMDD-HHMMSS-microseconds/` 下显示真实的完整结果目录。在 `report.html` 找到本案例、读回值与质量。卡片显示最后值和 **Recorded range（记录范围）**；步骤以 STOP 结束时，最后的输出 ACK 可能为零。通过 **Scalar CSV** 链接（`scalars.csv`）查找先前各步数值，通过目录中的 `commands.jsonl` 查看请求，并记下完整目录。保存报错不代表已有结果。
6. 点击 **STOP**，有相应状态时等到输出已禁用、停止已确认；再点击 **Stop simulation**。重新打开已保存结果。打开 HTML 报告不会发送设备请求。

网页用于阅读，链接不会启动桌面或发送控制。这里仅使用本机模拟器，无需板卡或接线。

### 精确示例与观察结果

**案例 38：预期的 STALE 与重试。** 光学运行结束会暂停采集，因此最后样本随后老化为 **STALE**。连接正常、故障为 **normal**、采集已暂停时，再点 **Load example → Apply example**：第一步会明确暂停、准备时长并重启采集，无需输出使能。下表最后的 **STALE** 是预期观察，可作为历史记录保存；它不是新鲜测量，也不代表模型判据失败。真正断连或注入故障时，须先恢复再重试。


**输出使能：本示例无需使能。**

#### 采集光学演示数据并查看无效生理标志

| 步骤 | Apply example 发出的请求 | 预期软件观察 |
| --- | --- | --- |
| 1 | 采集请求 (`ACQ:ENABLE`) → `0`; 光学演示采集时长 (`RUN:DURATION`) → `2`; 采集请求 (`ACQ:ENABLE`) → `1` | 约 0.5 s 后：采集请求状态 (`ACQ:ENABLE`) = `1`; 无效演示心率常数 (`HEART_RATE:DEMO`) = `72`; 无效演示血氧常数 (`SPO2:DEMO`) = `98`; 心率有效性 (`HR:VALID`) = `0`; 血氧有效性 (`SPO2:VALID`) = `0`. 暂停、准备两秒运行，再明确重启。生成数组出现；心率／血氧有效性仍为0。 |
| 2 | 不发送新请求，只观察 | 约 3.5 s 后：采集请求状态 (`ACQ:ENABLE`) = `0`; 采样质量 (`QUALITY`) = `STALE`. 等待超过两秒运行及一秒新鲜度时限；采集停止，最后样本老化为STALE。 |
| 3 | 停止光学采集 (`ACQ:STOP`) → `1` | 约 0.5 s 后：采集请求状态 (`ACQ:ENABLE`) = `0`; 采样质量 (`QUALITY`) = `STALE`. 保存前保持采集停止；保留样本属于历史记录。 |


### 下次可自行修改的控件

| 控件 | 允许范围/选项 | 单位 | 含义 |
| --- | --- | --- | --- |
| 未使用的测试量（当前模型） (`SIM:INPUT`) | 0 … 255 | unused | 此案例不使用 SIM:INPUT。请使用下方命名命令或随时间变化的通道；修改此数值不产生案例特有效果。 |
| 光学演示采集时长 (`RUN:DURATION`) | 0.1 … 60 | s | 从初始采集或最近一次由禁用到使能计时。心率／血氧始终为无效的演示常数。 |
| 停止光学采集 (`ACQ:STOP`) | 0 … 1 |  |  |
| 采样间隔 (`SAMPLE:PERIOD`) | 0.05 … 10 | s | 示例假定0.2秒采样；有效采样不快于此间隔。 |
| 采集请求 (`ACQ:ENABLE`) | 暂停 (`0`); 采集 (`1`) |  |  |
| 合成样本故障 (`SIM:FAULT`) | 正常 (`normal`); 冻结 (`freeze`); 畸形 (`malformed`); 断连 (`disconnect`) |  | 冻结保持样本并最终老化为STALE；畸形使无效；断连还停止输出。恢复正常不会重新使能输出。 |

### 这些数值表示什么

| 读回值 | 单位 | 模型/公式 | 解释 | 证据类别 |
| --- | --- | --- | --- | --- |
| 合成红光PPG样本 (`PPG:RED`) | count | 32样本：int(50000+1000sin(t+i/8)) | 生成的光学教学波形；无人体验证。 | synthetic_sample |
| 合成红外PPG样本 (`PPG:IR`) | count | 32样本：int(60000+1500sin(t+i/8)) | 生成波形；并非光学实物原始数据。 | synthetic_sample |
| 无效演示心率常数 (`HEART_RATE:DEMO`) | beat/min | 72；HR:VALID=0 | 仅为演示值；不能作生理推断。 | synthetic_sample |
| 无效演示血氧常数 (`SPO2:DEMO`) | % | 98；SPO2:VALID=0 | 仅为演示值；非医疗数据。 | synthetic_sample |
| 心率有效性 (`HR:VALID`) |  | 此教学模型中恒为0 | 明确无效的演示输出。 | synthetic_sample |
| 血氧有效性 (`SPO2:VALID`) |  | 此教学模型中恒为0 | 明确无效的演示输出。 | synthetic_sample |
| 采集请求状态 (`ACQ:ENABLE`) |  | 0暂停；1采样；光学运行达到RUN:DURATION后结束 | 配置的采集状态，并非输出许可；暂停后模型最终老化为STALE。 | accepted_configuration |
| 采样质量 (`QUALITY`) |  | 正常→GOOD；冻结并超过时限→STALE；畸形→INVALID；断连→DISCONNECTED | 合成新鲜度与故障状态；不能认证硬件。 | synthetic_sample |

### 看不到预期结果时

先检查连接与故障模式。上面所述预期的暂停 STALE 状态可执行本案例的明确采集重启；不要一直等待已停止的采集自行刷新。确认 **Load example** 之后又点了 **Apply example**，需要时已使能输出。阅读界面失败信息；请求值与 ACK 是两个概念。STOP 或重启后必须重新明确使能。改变实验前先保存失败证据，不要把其他案例或运行的 PASS 当成本次结果。

以上判据是自主编写的合成模型预期行为。ACK 是模拟驱动确认，不是独立实物测量。本页不提供已核实的实物接线、引脚分配、模块身份或 WAGO 寄存器表；连接真实设备前必须另行核实。

[返回学习路线](<../../site/more-examples_zh.html>) · [早期完整案例参考](<../../site/lesson-38_zh.html>) · [可编辑路线源码](<../../docs/content/MORE_EXAMPLES_ZH.md>)

B8 · I2C MAX30102 FIFO

### 学习目标

说明采样时钟/窗口、两个有效标志、原始/派生输出及教学范围。

### 原理与计算示例

辅助代码标识 MAX30102，而源文件名写成 MAX30120。红光与红外 FIFO 样本仅用于光学波形教学。生成的心率或血氧字段是合成演示，有效标志保持为假，不能当作生理测量。原始波形与算法假设必须分开。

### 前提与器材

模拟只需要本版本和兼容 Python 环境，无需板卡或源笔记本。后续实物器材暂定为已识别的MAX30102 光电脉搏教学传感器模块、合适控制器或接口、已核实供电，以及所需驱动或电平转换。准确元件型号与额定值尚未核实。

### 来源与静态阅读

来源引用: `38.MAX30120脉搏血氧及心率传感器实验.ipynb`. 原始来源 SHA256:

`3aec8647580c706d83720672a6e0c12e8b24375ee2d801490fa758a57d62b4c1`

标题MAX30120而助手为MAX30102，总线1地址0x57；运行15s、100样本窗；算法假设25Hz，器件配置100Hz/平均4。

- MAX30120/MAX30102命名不一致；助手打印SpO2但未使用valid_spo2，线程异常及join超时未可靠上报。

### 连接与资源分配

实物接线草案  准确设备尚未核实. 这些值来自提供的源码，不是批准线表。必须按准确板卡核对 BCM 与物理针脚编号。在分配共享管脚、地址、功率和接口所有权之前，不能同时连接多个课程。

| 接口 | 来源引用 |
| --- | --- |
| 源码中的 BCM GPIO | 未明确记录 |
| 源码明确的 I²C 地址 | 0x57 |
| 源码中的 ADC 通道 | 未明确记录 |

确定准确芯片型号、电源/逻辑及采样率/平均对应关系，LED寄存器限值需按型号批准。

### PV 参考 

SIM: `TRAIN:SIM:KIT:38:`  HW: `TRAIN:HW:KIT:38:`

公共设备、输出元数据和模拟控制见手册与 PV 搜索。下表为本案例目录中的通道。硬件命名空间为后续已核实后端预留。

| 后缀 | 类型 | 访问 | 单位 | 含义与限值 |
| --- | --- | --- | --- | --- |
| `PPG:RED` | integer_array | ro | count | sample |
| `PPG:IR` | integer_array | ro | count | sample |
| `HEART_RATE:DEMO` | float | ro | beat/min | sample |
| `SPO2:DEMO` | float | ro | % | sample |
| `HR:VALID` | enum | ro |  | sample |
| `SPO2:VALID` | enum | ro |  | sample |
| `RUN:DURATION` | float | rw | s | configured parameter 0.1 .. 60 |
| `ACQ:STOP` | enum | wo |  | command 0 .. 1 |

### 模拟操作

1. 运行 `doctor`，校验 `examples/sim.json`，再执行 `python -m epics_lab run --desktop`。
2. 选择案例 38，确认 SIM 模式、连接、质量及最后有效样本的年龄。
3. 观察基线。输入课程使用合成输入或按键控制；输出课程先明确使能，再修改允许范围内请求并比较确认。类型与限值见表。
4. 按下表练习正常场景。通过 `record` 或桌面操作保存，使用 `report` 重新打开，检查配置、质量、样本与输出位置。
5. 恢复 normal 故障状态，输出课程请求 STOP，停止记录并关闭本实例拥有的模拟器。

### 故障练习与结束清理

使用 `SIM:FAULT` 选择 `freeze`、`disconnect`、`malformed`，之后恢复 `normal`。冻结保留最后成功时间戳，超过配置阈值后陈旧；失联必须显示失联质量。无效值应被拒绝，不能把旧确认当作新接受。`SIM:DELAY` 用于有界延迟。输出在重连后需要明确重新使能。这里的场景是待执行程序，不是已有通过证书。

| 场景 | 步骤 |
| --- | --- |
| normal | 用已知周期合成PPG，保留原始数组及每个教学派生指标有效性。 |
| invalid | 测试无手指、饱和、短窗、算法无效标志、FIFO溢出及线程异常，关闭须完成join或报告失败。 |
| stale | 冻结成功采样；超过配置时限后 QUALITY 为 STALE，时间戳不再推进。 |
| disconnect | 注入适配器失联；标记 DISCONNECTED，不再发布新的有效采样，再验证有限重试及重连。 |
| limits | 拒绝无效采样参数；本案例仅采集，无执行器限值测试。 |
| stop | 本课无执行器；暂停采集须标记 PAUSED，并保留最后有效采样时间戳。 |

### 验收记录

分别记录模拟输入、预期值和观察值，IOC 读写监视与时间戳，界面任务、保存和重开，双语内容和每种格式渲染。链接实际验证文件，未执行项目标为未测试。

实物记录仍未完成。填写准确设备和固件、已批准线表、供电、操作者和日期、参考仪器、容差、实测结果与证据路径。核实身份及原始光学响应，仅比较教学波形重复性，不做医疗精度验收。

### 可编辑实物接线记录——草案

下表仅转录源码观察，不能批准任何接线。实物使用前逐项填写目标端子、物理针脚、方向、电压域、供电/地、驱动级、总线所有权、参考图与核实人员。这里不推断电源与接地。

| 源码观察 | 准确目标端子 | 编号体系 | 方向/电平 | 核实证据 |
| --- | --- | --- | --- | --- |
| I2C 0x57 | 未核实——填写准确设备 | 仅源码地址 | 未核实——填写准确设备 | 未核实——填写准确设备 |

### 来源与更新记录

手册 ID：`kit-38`。来源哈希随本 ID 保存在[目录](<../CATALOGUE.json>)。修改下列已维护来源或代码元数据后重建；不能通过修改生成手册来改变设备行为。

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 47. 套件案例 39：VL53L0X ToF 测距 {#manual-kit-39}

手册版本 2026-10-25.1。本手册用于模拟学习与参考。实际 IOC/客户端检查、文档页面检查与实物调试各自保留独立证据，请查阅当前交接和验证记录。合成模型观察与 ACK 不是独立实物测量。

把测试量换算成ToF毫米

### 做完一个完整实验

1. 在本版本目录打开 **Start_Kit_Examples.command**。在课程选择框选 **案例 39**，点击 **Start simulation**，等到 **SIM** 数据已连接且新鲜。
2. 在示例选择框选一个有名称的示例。点击 **Load example**：只填入有名称的控件，不发送设备请求。
3. 如果本页说明示例需要使能输出，点击 **Enable outputs**。载入示例不会自动使能。
4. 点击一次 **Apply example**。程序发送下面列出的有界步骤，等待预期观察，并按模型判据显示 **PASS** 或 **FAIL**。运行时观察数值；界面显示可能四舍五入，自动检查则使用下表的精确容差。如果步骤列出 STOP，程序会在结束前自动发送 STOP。也可改一个有名称的输入框，再点击相邻的 **Apply**，完成你自己的单项实验。
5. 点击 **Save selected lesson**，再点击 **Open saved result**。桌面在 `outputs/example-39-YYYYMMDD-HHMMSS-microseconds/` 下显示真实的完整结果目录。在 `report.html` 找到本案例、读回值与质量。卡片显示最后值和 **Recorded range（记录范围）**；步骤以 STOP 结束时，最后的输出 ACK 可能为零。通过 **Scalar CSV** 链接（`scalars.csv`）查找先前各步数值，通过目录中的 `commands.jsonl` 查看请求，并记下完整目录。保存报错不代表已有结果。
6. 点击 **STOP**，有相应状态时等到输出已禁用、停止已确认；再点击 **Stop simulation**。重新打开已保存结果。打开 HTML 报告不会发送设备请求。

网页用于阅读，链接不会启动桌面或发送控制。这里仅使用本机模拟器，无需板卡或接线。

### 精确示例与观察结果


**输出使能：本示例无需使能。**

#### 把测试量换算成ToF毫米

| 步骤 | Apply example 发出的请求 | 预期软件观察 |
| --- | --- | --- |
| 1 | ToF 预算参考（仅保存） (`TIMING:BUDGET`) → `33`; ToF 测试量（距离=4×测试量） (`SIM:INPUT`) → `25` | 约 0.5 s 后：合成距离 (`DISTANCE`) = `100`; 合成ToF状态 (`RANGE:STATUS`) = `0`. 输入25测试单位；发布距离为100mm，并非25mm。 |
| 2 | ToF 测试量（距离=4×测试量） (`SIM:INPUT`) → `250` | 约 0.5 s 后：合成距离 (`DISTANCE`) = `1000`. 输入250测试单位，得到1000mm。 |
| 3 | ToF 测试量（距离=4×测试量） (`SIM:INPUT`) → `25` | 约 0.5 s 后：合成距离 (`DISTANCE`) = `100`. 恢复25测试单位。 |


### 下次可自行修改的控件

| 控件 | 允许范围/选项 | 单位 | 含义 |
| --- | --- | --- | --- |
| ToF 测试量（距离=4×测试量） (`SIM:INPUT`) | 0 … 500 | fixture unit (4 mm) | 当前模型把此测试量乘 4 后以 mm 发布；输入 250 得 1000 mm。不注入测距状态错误。 |
| ToF 预算参考（仅保存） (`TIMING:BUDGET`) | 20 … 200 | ms | 接受的配置；不改变模型采样周期或噪声。 |
| 采样间隔 (`SAMPLE:PERIOD`) | 0.05 … 10 | s | 示例假定0.2秒采样；有效采样不快于此间隔。 |
| 采集请求 (`ACQ:ENABLE`) | 暂停 (`0`); 采集 (`1`) |  |  |
| 合成样本故障 (`SIM:FAULT`) | 正常 (`normal`); 冻结 (`freeze`); 畸形 (`malformed`); 断连 (`disconnect`) |  | 冻结保持样本并最终老化为STALE；畸形使无效；断连还停止输出。恢复正常不会重新使能输出。 |

### 这些数值表示什么

| 读回值 | 单位 | 模型/公式 | 解释 | 证据类别 |
| --- | --- | --- | --- | --- |
| 合成距离 (`DISTANCE`) | mm | 超声：clamp(输入/100,0,RANGE:MAX) m；ToF：max(0,4×输入) mm | 模型距离，并非实物回波／测距证据；注意所显示单位。 | synthetic_sample |
| 合成ToF状态 (`RANGE:STATUS`) |  | 正常模型采样→0 | 固定状态，未模拟弱信号或测距错误。 | synthetic_sample |
| 采样质量 (`QUALITY`) |  | 正常→GOOD；冻结并超过时限→STALE；畸形→INVALID；断连→DISCONNECTED | 合成新鲜度与故障状态；不能认证硬件。 | synthetic_sample |
| 有效采样次数 (`HEARTBEAT`) | count | 每次有效采样 +1 | 仅在采集使能且故障正常时增加。 | synthetic_sample |

### 看不到预期结果时

先检查已连接、数据新鲜。确认 **Load example** 之后又点了 **Apply example**，需要时已使能输出。阅读界面失败信息；请求值与 ACK 是两个概念。STOP 或重启后必须重新明确使能。改变实验前先保存失败证据，不要把其他案例或运行的 PASS 当成本次结果。

以上判据是自主编写的合成模型预期行为。ACK 是模拟驱动确认，不是独立实物测量。本页不提供已核实的实物接线、引脚分配、模块身份或 WAGO 寄存器表；连接真实设备前必须另行核实。

[返回学习路线](<../../site/more-examples_zh.html>) · [早期完整案例参考](<../../site/lesson-39_zh.html>) · [可编辑路线源码](<../../docs/content/MORE_EXAMPLES_ZH.md>)

B6 · I2C VL53L0X

### 学习目标

说明mm/m单位、时序预算及有效性，不承诺固定可靠最大距离。

### 原理与计算示例

VL53L0X 在内部估计光飞行时间距离。距离必须与量程状态和定时预算一起显示。超量程或失败测量不能变成有效零距离。反射率、环境光、盖板和准确载板电压会影响后续实物表现。

### 前提与器材

模拟只需要本版本和兼容 Python 环境，无需板卡或源笔记本。后续实物器材暂定为已识别的VL53L0X ToF 测距模块、合适控制器或接口、已核实供电，以及所需驱动或电平转换。准确元件型号与额定值尚未核实。

### 来源与静态阅读

来源引用: `39.VL53L0X ToF激光雷达距离传感器实验.ipynb`. 原始来源 SHA256:

`52df51020c182e800edd6f2ee59a5dc8d9da7b2091c67e7ef5ad91ec8ebd8b56`

busio.I2C(board.SCL,board.SDA)，库默认地址未明确，1s输出mm。

- 本次静态阅读未确认其他缺陷；不代表代码正确性认证。

### 连接与资源分配

实物接线草案  准确设备尚未核实. 这些值来自提供的源码，不是批准线表。必须按准确板卡核对 BCM 与物理针脚编号。在分配共享管脚、地址、功率和接口所有权之前，不能同时连接多个课程。

| 接口 | 来源引用 |
| --- | --- |
| 源码中的 BCM GPIO | 未明确记录 |
| 源码明确的 I²C 地址 | 未明确记录 |
| 源码中的 ADC 通道 | 未明确记录 |

核对模块、总线电压、库默认地址、XSHUT/改址支持及光学目标限制。

### PV 参考 

SIM: `TRAIN:SIM:KIT:39:`  HW: `TRAIN:HW:KIT:39:`

公共设备、输出元数据和模拟控制见手册与 PV 搜索。下表为本案例目录中的通道。硬件命名空间为后续已核实后端预留。

| 后缀 | 类型 | 访问 | 单位 | 含义与限值 |
| --- | --- | --- | --- | --- |
| `DISTANCE` | float | ro | mm | sample |
| `RANGE:STATUS` | enum | ro |  | sample |
| `TIMING:BUDGET` | float | rw | ms | configured parameter 20 .. 200 |

### 模拟操作

1. 运行 `doctor`，校验 `examples/sim.json`，再执行 `python -m epics_lab run --desktop`。
2. 选择案例 39，确认 SIM 模式、连接、质量及最后有效样本的年龄。
3. 观察基线。输入课程使用合成输入或按键控制；输出课程先明确使能，再修改允许范围内请求并比较确认。类型与限值见表。
4. 按下表练习正常场景。通过 `record` 或桌面操作保存，使用 `report` 重新打开，检查配置、质量、样本与输出位置。
5. 恢复 normal 故障状态，输出课程请求 STOP，停止记录并关闭本实例拥有的模拟器。

### 故障练习与结束清理

使用 `SIM:FAULT` 选择 `freeze`、`disconnect`、`malformed`，之后恢复 `normal`。冻结保留最后成功时间戳，超过配置阈值后陈旧；失联必须显示失联质量。无效值应被拒绝，不能把旧确认当作新接受。`SIM:DELAY` 用于有界延迟。输出在重连后需要明确重新使能。这里的场景是待执行程序，不是已有通过证书。

| 场景 | 步骤 |
| --- | --- |
| normal | 已知距离序列，时序预算与状态明确。 |
| invalid | 越量程、弱信号、状态错误及总线丢失不得保留新鲜有效距离。 |
| stale | 冻结成功采样；超过配置时限后 QUALITY 为 STALE，时间戳不再推进。 |
| disconnect | 注入适配器失联；标记 DISCONNECTED，不再发布新的有效采样，再验证有限重试及重连。 |
| limits | 拒绝无效采样参数；本案例仅采集，无执行器限值测试。 |
| stop | 本课无执行器；暂停采集须标记 PAUSED，并保留最后有效采样时间戳。 |

### 验收记录

分别记录模拟输入、预期值和观察值，IOC 读写监视与时间戳，界面任务、保存和重开，双语内容和每种格式渲染。链接实际验证文件，未执行项目标为未测试。

实物记录仍未完成。填写准确设备和固件、已批准线表、供电、操作者和日期、参考仪器、容差、实测结果与证据路径。对适合目标在实测距离上比较，记录环境/目标条件及状态。

### 可编辑实物接线记录——草案

下表仅转录源码观察，不能批准任何接线。实物使用前逐项填写目标端子、物理针脚、方向、电压域、供电/地、驱动级、总线所有权、参考图与核实人员。这里不推断电源与接地。

| 源码观察 | 准确目标端子 | 编号体系 | 方向/电平 | 核实证据 |
| --- | --- | --- | --- | --- |
| 未核实——填写准确设备 | 未核实——填写准确设备 | 未核实——填写准确设备 | 未核实——填写准确设备 | 未核实——填写准确设备 |

### 来源与更新记录

手册 ID：`kit-39`。来源哈希随本 ID 保存在[目录](<../CATALOGUE.json>)。修改下列已维护来源或代码元数据后重建；不能通过修改生成手册来改变设备行为。

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 48. 套件案例 40：双 HT16K33 16×8 点阵背包 {#manual-kit-40}

手册版本 2026-10-25.1。本手册用于模拟学习与参考。实际 IOC/客户端检查、文档页面检查与实物调试各自保留独立证据，请查阅当前交接和验证记录。合成模型观察与 ACK 不是独立实物测量。

确认生成点阵图案并清空

### 做完一个完整实验

1. 在本版本目录打开 **Start_Kit_Examples.command**。在课程选择框选 **案例 40**，点击 **Start simulation**，等到 **SIM** 数据已连接且新鲜。
2. 在示例选择框选一个有名称的示例。点击 **Load example**：只填入有名称的控件，不发送设备请求。
3. 如果本页说明示例需要使能输出，点击 **Enable outputs**。载入示例不会自动使能。
4. 点击一次 **Apply example**。程序发送下面列出的有界步骤，等待预期观察，并按模型判据显示 **PASS** 或 **FAIL**。运行时观察数值；界面显示可能四舍五入，自动检查则使用下表的精确容差。如果步骤列出 STOP，程序会在结束前自动发送 STOP。也可改一个有名称的输入框，再点击相邻的 **Apply**，完成你自己的单项实验。
5. 点击 **Save selected lesson**，再点击 **Open saved result**。桌面在 `outputs/example-40-YYYYMMDD-HHMMSS-microseconds/` 下显示真实的完整结果目录。在 `report.html` 找到本案例、读回值与质量。卡片显示最后值和 **Recorded range（记录范围）**；步骤以 STOP 结束时，最后的输出 ACK 可能为零。通过 **Scalar CSV** 链接（`scalars.csv`）查找先前各步数值，通过目录中的 `commands.jsonl` 查看请求，并记下完整目录。保存报错不代表已有结果。
6. 点击 **STOP**，有相应状态时等到输出已禁用、停止已确认；再点击 **Stop simulation**。重新打开已保存结果。打开 HTML 报告不会发送设备请求。

网页用于阅读，链接不会启动桌面或发送控制。这里仅使用本机模拟器，无需板卡或接线。

### 精确示例与观察结果


**输出使能：点击 Apply example 前必须使能。**

#### 确认生成点阵图案并清空

| 步骤 | Apply example 发出的请求 | 预期软件观察 |
| --- | --- | --- |
| 1 | 点阵亮度参考 (`BRIGHTNESS`) → `25`; 点阵闪烁参考 (`BLINK:RATE`) → `0`; 点阵 32 字节图案 (`FRAME:SET`) → `[170, 85, 170, 85, 170, 85, 170, 85, 170, 85, 170, 85, 170, 85, 170, 85, 170, 85, 170, 85, 170, 85, 170, 85, 170, 85, 170, 85, 170, 85, 170, 85]` | 约 0.5 s 后：已接受点阵帧摘要 (`FRAME:ACK`) = `6e6372a77cfc23170b554daa2b09c62c`. 准备25%亮度参考及32交替字节；比较返回摘要。 |
| 2 | 清空显示 (`CLEAR`) → `1` | 约 0.5 s 后：已接受点阵帧摘要 (`FRAME:ACK`) = `clear`. 明确清空帧；ACK变为单词clear。 |
| 3 | STOP并禁用输出 (`STOP`) → `1` | 约 0.5 s 后：输出许可确认 (`ENABLED`) = `0`; STOP:ACK (`STOP:ACK`) = `1`. 示例发送 STOP；确认输出已禁用，再保存运行。 |


### 下次可自行修改的控件

| 控件 | 允许范围/选项 | 单位 | 含义 |
| --- | --- | --- | --- |
| 未使用的测试量（当前模型） (`SIM:INPUT`) | 0 … 255 | unused | 此案例不使用 SIM:INPUT。请使用下方命名命令或随时间变化的通道；修改此数值不产生案例特有效果。 |
| 点阵 32 字节图案 (`FRAME:SET`) | 0 … 255 | byte | 恰好 32 个十进制字节，每个 0..255。ACK 是 SHA-256 前 32 个十六进制字符，并非实物像素观察；双板朝向尚未核实。 |
| 点阵亮度参考 (`BRIGHTNESS`) | 0 … 100 | % | 保存的设置，并非实测光强，也不合成亮度。 |
| 点阵闪烁参考 (`BLINK:RATE`) | 0 … 2 | Hz | 保存的设置；模型确认帧字节，不模拟闪烁时序。 |
| 清空显示 (`CLEAR`) | 0 … 1 |  |  |
| 采样间隔 (`SAMPLE:PERIOD`) | 0.05 … 10 | s | 示例假定0.2秒采样；有效采样不快于此间隔。 |
| 采集请求 (`ACQ:ENABLE`) | 暂停 (`0`); 采集 (`1`) |  |  |
| 合成样本故障 (`SIM:FAULT`) | 正常 (`normal`); 冻结 (`freeze`); 畸形 (`malformed`); 断连 (`disconnect`) |  | 冻结保持样本并最终老化为STALE；畸形使无效；断连还停止输出。恢复正常不会重新使能输出。 |
| 明确使能输出 (`ENABLE`) | 0 … 1 |  |  |
| STOP并禁用输出 (`STOP`) | 0 … 1 |  |  |

### 这些数值表示什么

| 读回值 | 单位 | 模型/公式 | 解释 | 证据类别 |
| --- | --- | --- | --- | --- |
| 已接受点阵帧摘要 (`FRAME:ACK`) |  | sha256(bytes(FRAME:SET)).hexdigest()[:32]；CLEAR→'clear' | 驱动摘要确认，并非已核实像素排列。 | accepted_command |
| 已接受点阵亮度参考 (`BRIGHTNESS`) | % | 保存0..100参考值 | 仅接受配置；无光学亮度反馈。 | accepted_configuration |
| 输出许可确认 (`ENABLED`) |  | 明确 ENABLE→1；STOP→0 | 模拟器接受的许可，并非电气通电观察。 | accepted_command |
| 采样质量 (`QUALITY`) |  | 正常→GOOD；冻结并超过时限→STALE；畸形→INVALID；断连→DISCONNECTED | 合成新鲜度与故障状态；不能认证硬件。 | synthetic_sample |

### 看不到预期结果时

先检查已连接、数据新鲜。确认 **Load example** 之后又点了 **Apply example**，需要时已使能输出。阅读界面失败信息；请求值与 ACK 是两个概念。STOP 或重启后必须重新明确使能。改变实验前先保存失败证据，不要把其他案例或运行的 PASS 当成本次结果。

以上判据是自主编写的合成模型预期行为。ACK 是模拟驱动确认，不是独立实物测量。本页不提供已核实的实物接线、引脚分配、模块身份或 WAGO 寄存器表；连接真实设备前必须另行核实。

[返回学习路线](<../../site/more-examples_zh.html>) · [早期完整案例参考](<../../site/lesson-40_zh.html>) · [可编辑路线源码](<../../docs/content/MORE_EXAMPLES_ZH.md>)

B8 · I2C HT16K33

### 学习目标

提供可编辑像素图、生成图案、资源清单及视觉验收单。

### 原理与计算示例

已读代码控制两个 HT16K33 16×8 点阵背包，标题却写成 16×16。转换前应规定帧尺寸、位序与器件顺序。帧确认仅证明数据被接受，LED 方向、亮度和可见像素需要实物观察。

### 前提与器材

模拟只需要本版本和兼容 Python 环境，无需板卡或源笔记本。后续实物器材暂定为已识别的双 HT16K33 16×8 点阵背包模块、合适控制器或接口、已核实供电，以及所需驱动或电平转换。准确元件型号与额定值尚未核实。

### 来源与静态阅读

来源引用: `40.16X16点阵模块显示实验.ipynb`. 原始来源 SHA256:

`e0eb7678497158cb3acad503cfc30a18125d15f2fe444e865c8d9ff443052285`

两个MatrixBackpack16x8，首个地址为库默认、第二0x71；源引用未定义display，0.5s移位，依赖本地图像。

- display变量未定义，说明文字无关，标题16×16与双16×8需核对拼接，依赖外部图像。

### 连接与资源分配

实物接线草案  准确设备尚未核实. 这些值来自提供的源码，不是批准线表。必须按准确板卡核对 BCM 与物理针脚编号。在分配共享管脚、地址、功率和接口所有权之前，不能同时连接多个课程。

| 接口 | 来源引用 |
| --- | --- |
| 源码中的 BCM GPIO | 未明确记录 |
| 源码明确的 I²C 地址 | 0x71 |
| 源码中的 ADC 通道 | 未明确记录 |

核实双板几何/朝向、两个地址、电压及电流，确认图像资源/许可及实际16×16拼接方式。

### PV 参考 

SIM: `TRAIN:SIM:KIT:40:`  HW: `TRAIN:HW:KIT:40:`

公共设备、输出元数据和模拟控制见手册与 PV 搜索。下表为本案例目录中的通道。硬件命名空间为后续已核实后端预留。

| 后缀 | 类型 | 访问 | 单位 | 含义与限值 |
| --- | --- | --- | --- | --- |
| `FRAME:SET` | byte_array | rw | bit | requested value 32 bytes 0..255 |
| `BRIGHTNESS` | float | rw | % | configured parameter 0 .. 100 |
| `BLINK:RATE` | float | rw | Hz | configured parameter 0 .. 2 |
| `CLEAR` | enum | wo |  | command 0 .. 1 |
| `FRAME:ACK` | string | ro |  | driver ack |

### 模拟操作

1. 运行 `doctor`，校验 `examples/sim.json`，再执行 `python -m epics_lab run --desktop`。
2. 选择案例 40，确认 SIM 模式、连接、质量及最后有效样本的年龄。
3. 观察基线。输入课程使用合成输入或按键控制；输出课程先明确使能，再修改允许范围内请求并比较确认。类型与限值见表。
4. 按下表练习正常场景。通过 `record` 或桌面操作保存，使用 `report` 重新打开，检查配置、质量、样本与输出位置。
5. 恢复 normal 故障状态，输出课程请求 STOP，停止记录并关闭本实例拥有的模拟器。

### 故障练习与结束清理

使用 `SIM:FAULT` 选择 `freeze`、`disconnect`、`malformed`，之后恢复 `normal`。冻结保留最后成功时间戳，超过配置阈值后陈旧；失联必须显示失联质量。无效值应被拒绝，不能把旧确认当作新接受。`SIM:DELAY` 用于有界延迟。输出在重连后需要明确重新使能。这里的场景是待执行程序，不是已有通过证书。

| 场景 | 步骤 |
| --- | --- |
| normal | 生成测试图案，覆盖两半屏、受控移位、亮度及清屏。 |
| invalid | 测试错误帧尺寸、资源缺失、单板NACK及无效亮度/闪烁。 |
| stale | 冻结成功采样；超过配置时限后 QUALITY 为 STALE，时间戳不再推进。 |
| disconnect | 注入适配器失联；标记 DISCONNECTED，不再发布新的有效采样，再验证有限重试及重连。 |
| limits | 按拟定 PV 边界校验输入；启用实物后端前，依据准确模块型号批准电气及工作限值。 |
| stop | STOP 请求本课的非激活状态；模拟验证确认时限，实物阶段观察输出。重连或重启后必须明确重新使能。 |

### 验收记录

分别记录模拟输入、预期值和观察值，IOC 读写监视与时间戳，界面任务、保存和重开，双语内容和每种格式渲染。链接实际验证文件，未执行项目标为未测试。

实物记录仍未完成。填写准确设备和固件、已批准线表、供电、操作者和日期、参考仪器、容差、实测结果与证据路径。观察行列方向、两块屏、亮度及清屏，保存实物照片作为观察证据。

### 可编辑实物接线记录——草案

下表仅转录源码观察，不能批准任何接线。实物使用前逐项填写目标端子、物理针脚、方向、电压域、供电/地、驱动级、总线所有权、参考图与核实人员。这里不推断电源与接地。

| 源码观察 | 准确目标端子 | 编号体系 | 方向/电平 | 核实证据 |
| --- | --- | --- | --- | --- |
| I2C 0x71 | 未核实——填写准确设备 | 仅源码地址 | 未核实——填写准确设备 | 未核实——填写准确设备 |

### 来源与更新记录

手册 ID：`kit-40`。来源哈希随本 ID 保存在[目录](<../CATALOGUE.json>)。修改下列已维护来源或代码元数据后重建；不能通过修改生成手册来改变设备行为。

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 49. 套件案例 41：综合温度教学系统 {#manual-kit-41}

手册版本 2026-10-25.1。本手册用于模拟学习与参考。实际 IOC/客户端检查、文档页面检查与实物调试各自保留独立证据，请查阅当前交接和验证记录。合成模型观察与 ACK 不是独立实物测量。

依次进入低温、正常和高温区，再静音

### 做完一个完整实验

1. 在本版本目录打开 **Start_Kit_Examples.command**。在课程选择框选 **案例 41**，点击 **Start simulation**，等到 **SIM** 数据已连接且新鲜。
2. 在示例选择框选一个有名称的示例。点击 **Load example**：只填入有名称的控件，不发送设备请求。
3. 如果本页说明示例需要使能输出，点击 **Enable outputs**。载入示例不会自动使能。
4. 点击一次 **Apply example**。程序发送下面列出的有界步骤，等待预期观察，并按模型判据显示 **PASS** 或 **FAIL**。运行时观察数值；界面显示可能四舍五入，自动检查则使用下表的精确容差。如果步骤列出 STOP，程序会在结束前自动发送 STOP。也可改一个有名称的输入框，再点击相邻的 **Apply**，完成你自己的单项实验。
5. 点击 **Save selected lesson**，再点击 **Open saved result**。桌面在 `outputs/example-41-YYYYMMDD-HHMMSS-microseconds/` 下显示真实的完整结果目录。在 `report.html` 找到本案例、读回值与质量。卡片显示最后值和 **Recorded range（记录范围）**；步骤以 STOP 结束时，最后的输出 ACK 可能为零。通过 **Scalar CSV** 链接（`scalars.csv`）查找先前各步数值，通过目录中的 `commands.jsonl` 查看请求，并记下完整目录。保存报错不代表已有结果。
6. 点击 **STOP**，有相应状态时等到输出已禁用、停止已确认；再点击 **Stop simulation**。重新打开已保存结果。打开 HTML 报告不会发送设备请求。

网页用于阅读，链接不会启动桌面或发送控制。这里仅使用本机模拟器，无需板卡或接线。

### 精确示例与观察结果


**输出使能：点击 Apply example 前必须使能。**

#### 依次进入低温、正常和高温区，再静音

| 步骤 | Apply example 发出的请求 | 预期软件观察 |
| --- | --- | --- |
| 1 | 低温区上界 (`TEMP:LOW`) → `20`; 高温区下界 (`TEMP:HIGH`) → `30`; 蜂鸣器静音命令 (`BUZZER:MUTE`) → `0`; 合成温度 (`SIM:INPUT`) → `15` | 约 0.5 s 后：温度区间 (`BAND:STATE`) = `1`; 合成 RGB 占空比三元组 (`RGB:ACK`) = `[0, 0, 100]`; 蜂鸣器状态确认 (`BUZZER:ACK`) = `1`. 设有效20/30°C界限、取消静音并输入15°C；预期蓝色及蜂鸣器1。 |
| 2 | 合成温度 (`SIM:INPUT`) → `25` | 约 0.5 s 后：温度区间 (`BAND:STATE`) = `0`; 合成 RGB 占空比三元组 (`RGB:ACK`) = `[0, 100, 0]`; 蜂鸣器状态确认 (`BUZZER:ACK`) = `0`. 输入25°C；预期绿色、静音正常区。 |
| 3 | 合成温度 (`SIM:INPUT`) → `35` | 约 0.5 s 后：温度区间 (`BAND:STATE`) = `2`; 合成 RGB 占空比三元组 (`RGB:ACK`) = `[100, 0, 0]`; 蜂鸣器状态确认 (`BUZZER:ACK`) = `1`. 输入35°C；预期红色及蜂鸣器1。 |
| 4 | 蜂鸣器静音命令 (`BUZZER:MUTE`) → `1` | 约 0.5 s 后：蜂鸣器状态确认 (`BUZZER:ACK`) = `0`; 温度区间 (`BAND:STATE`) = `2`. 高温时静音；红色温区仍可见。 |
| 5 | 合成温度 (`SIM:INPUT`) → `25`; 蜂鸣器静音命令 (`BUZZER:MUTE`) → `0` | 约 0.5 s 后：温度区间 (`BAND:STATE`) = `0`; 蜂鸣器状态确认 (`BUZZER:ACK`) = `0`. 恢复25°C，再取消静音。 |
| 6 | STOP并禁用输出 (`STOP`) → `1` | 约 0.5 s 后：输出许可确认 (`ENABLED`) = `0`; STOP:ACK (`STOP:ACK`) = `1`. 示例发送 STOP；确认输出已禁用，再保存运行。 |


### 下次可自行修改的控件

| 控件 | 允许范围/选项 | 单位 | 含义 |
| --- | --- | --- | --- |
| 合成温度 (`SIM:INPUT`) | -40 … 80 | degC | 直接设置 TEMP。其他通道继续各自的确定性时间函数；不设置湿度、气压、加速度或独立摇杆轴。 |
| 低温区上界 (`TEMP:LOW`) | -40 … 80 | degC | 必须低于当前高温界限；温度恰等于边界时属于正常区。 |
| 高温区下界 (`TEMP:HIGH`) | -40 … 80 | degC | 必须高于当前低温界限；每次只提交一个仍然有效的边界。 |
| 蜂鸣器静音命令 (`BUZZER:MUTE`) | 取消静音 (`0`); 静音 (`1`) |  | 只写命令：命令 PV 保持 0；请查看 BUZZER:ACK。 |
| 采样间隔 (`SAMPLE:PERIOD`) | 0.05 … 10 | s | 示例假定0.2秒采样；有效采样不快于此间隔。 |
| 采集请求 (`ACQ:ENABLE`) | 暂停 (`0`); 采集 (`1`) |  |  |
| 合成样本故障 (`SIM:FAULT`) | 正常 (`normal`); 冻结 (`freeze`); 畸形 (`malformed`); 断连 (`disconnect`) |  | 冻结保持样本并最终老化为STALE；畸形使无效；断连还停止输出。恢复正常不会重新使能输出。 |
| 明确使能输出 (`ENABLE`) | 0 … 1 |  |  |
| STOP并禁用输出 (`STOP`) | 0 … 1 |  |  |

### 这些数值表示什么

| 读回值 | 单位 | 模型/公式 | 解释 | 证据类别 |
| --- | --- | --- | --- | --- |
| 合成温度 (`TEMP`) | degC | 直接以°C输入；案例17用 beta 分压公式；无强制输入时为25+5sin(t/10) | 合成样本或模型热敏推算温度，并非经标定探头读数。 | synthetic_sample |
| 温度区间 (`BAND:STATE`) |  | TEMP<LOW→1；TEMP>HIGH→2；否则0 | 派生教学比较；正常区包含两端点。 | synthetic_sample |
| 耦合综合摇杆标志 (`JOYSTICK:STATE`) |  | 强制输入>0→1，否则0 | 在此简化模型中共用温度测试量；不能独立改变。 | synthetic_sample |
| 合成 RGB 占空比三元组 (`RGB:ACK`) | % | 红外固定红；PIR运动红／静止绿；温度低蓝／正常绿／高红；禁用→[0,0,0] | 模拟驱动确认，并非各通道实测亮度。 | accepted_command |
| 蜂鸣器状态确认 (`BUZZER:ACK`) |  | 使能且处于报警温区／气体激活且未静音 | 仅模拟驱动确认；并非可听见的硬件证据。 | accepted_command |
| 输出许可确认 (`ENABLED`) |  | 明确 ENABLE→1；STOP→0 | 模拟器接受的许可，并非电气通电观察。 | accepted_command |
| 采样质量 (`QUALITY`) |  | 正常→GOOD；冻结并超过时限→STALE；畸形→INVALID；断连→DISCONNECTED | 合成新鲜度与故障状态；不能认证硬件。 | synthetic_sample |

### 看不到预期结果时

先检查已连接、数据新鲜。确认 **Load example** 之后又点了 **Apply example**，需要时已使能输出。阅读界面失败信息；请求值与 ACK 是两个概念。STOP 或重启后必须重新明确使能。改变实验前先保存失败证据，不要把其他案例或运行的 PASS 当成本次结果。

以上判据是自主编写的合成模型预期行为。ACK 是模拟驱动确认，不是独立实物测量。本页不提供已核实的实物接线、引脚分配、模块身份或 WAGO 寄存器表；连接真实设备前必须另行核实。

[返回学习路线](<../../site/more-examples_zh.html>) · [早期完整案例参考](<../../site/lesson-41_zh.html>) · [可编辑路线源码](<../../docs/content/MORE_EXAMPLES_ZH.md>)

B8 · 1-wire + SPI MCP3008 + GPIO RGB/buzzer

### 学习目标

给出状态图、阈值事务、故障与温区区别、独立静音及组合接线。

### 原理与计算示例

综合课程结合温度、操纵杆选择、颜色指示与蜂鸣器。应规定有序的上下限和明确区间，例如低于 L 为低温，L 至 H 含边界为正常，高于 H 为高温。无效或陈旧温度不能当作新的正常读数。共享管脚需要重新分配实物配置。

### 前提与器材

模拟只需要本版本和兼容 Python 环境，无需板卡或源笔记本。后续实物器材暂定为已识别的综合温度教学系统模块、合适控制器或接口、已核实供电，以及所需驱动或电平转换。准确元件型号与额定值尚未核实。

### 来源与静态阅读

来源引用: `41.综合案例-智能温度测量系统.ipynb`. 原始来源 SHA256:

`c72c5083937f30a9b13bef45aac8134477f817ffc1c9e933475fc11bc700f459`

DS18B20搜索ID、ADC0/1/2摇杆、RGB17/18/19、低电平蜂鸣器20；低29°C/高31°C，源接受-20..100°C。

- Pressed/pressed大小写使退出不可达；阈值分支检查与修改对象不一致；无效1000哨兵且忽略CRC；阻塞蜂鸣延迟控制，无蜂鸣器清理。

### 连接与资源分配

实物接线草案  准确设备尚未核实. 这些值来自提供的源码，不是批准线表。必须按准确板卡核对 BCM 与物理针脚编号。在分配共享管脚、地址、功率和接口所有权之前，不能同时连接多个课程。

| 接口 | 来源引用 |
| --- | --- |
| 源码中的 BCM GPIO | 17, 18, 19, 20 |
| 源码明确的 I²C 地址 | 未明确记录 |
| 源码中的 ADC 通道 | 0, 1, 2 |

建立独立组合管脚/总线分配、明确传感器ID及电源预算，检查ADC片选与1-wire GPIO是否冲突RGB/蜂鸣器。

### PV 参考 

SIM: `TRAIN:SIM:KIT:41:`  HW: `TRAIN:HW:KIT:41:`

公共设备、输出元数据和模拟控制见手册与 PV 搜索。下表为本案例目录中的通道。硬件命名空间为后续已核实后端预留。

| 后缀 | 类型 | 访问 | 单位 | 含义与限值 |
| --- | --- | --- | --- | --- |
| `TEMP` | float | ro | degC | sample |
| `TEMP:LOW` | float | rw | degC | configured parameter -40 .. 80 |
| `TEMP:HIGH` | float | rw | degC | configured parameter -40 .. 80 |
| `BAND:STATE` | enum | ro |  | sample |
| `JOYSTICK:STATE` | enum | ro |  | sample |
| `RGB:ACK` | float_array | ro | % | driver ack |
| `BUZZER:ACK` | enum | ro |  | driver ack |
| `BUZZER:MUTE` | enum | wo |  | command 0 .. 1 |

### 模拟操作

1. 运行 `doctor`，校验 `examples/sim.json`，再执行 `python -m epics_lab run --desktop`。
2. 选择案例 41，确认 SIM 模式、连接、质量及最后有效样本的年龄。
3. 观察基线。输入课程使用合成输入或按键控制；输出课程先明确使能，再修改允许范围内请求并比较确认。类型与限值见表。
4. 按下表练习正常场景。通过 `record` 或桌面操作保存，使用 `report` 重新打开，检查配置、质量、样本与输出位置。
5. 恢复 normal 故障状态，输出课程请求 STOP，停止记录并关闭本实例拥有的模拟器。

### 故障练习与结束清理

使用 `SIM:FAULT` 选择 `freeze`、`disconnect`、`malformed`，之后恢复 `normal`。冻结保留最后成功时间戳，超过配置阈值后陈旧；失联必须显示失联质量。无效值应被拒绝，不能把旧确认当作新接受。`SIM:DELAY` 用于有界延迟。输出在重连后需要明确重新使能。这里的场景是待执行程序，不是已有通过证书。

| 场景 | 步骤 |
| --- | --- |
| normal | 低于/处于/高于温区，LOW<HIGH原子编辑、摇杆修改及可响应静音/停止。 |
| invalid | 测试阈值颠倒/相等、无效/陈旧温度、摇杆长按、设备缺失及蜂鸣中停止。 |
| stale | 冻结成功采样；超过配置时限后 QUALITY 为 STALE，时间戳不再推进。 |
| disconnect | 注入适配器失联；标记 DISCONNECTED，不再发布新的有效采样，再验证有限重试及重连。 |
| limits | 按拟定 PV 边界校验输入；启用实物后端前，依据准确模块型号批准电气及工作限值。 |
| stop | STOP 请求本课的非激活状态；模拟验证确认时限，实物阶段观察输出。重连或重启后必须明确重新使能。 |

### 验收记录

分别记录模拟输入、预期值和观察值，IOC 读写监视与时间戳，界面任务、保存和重开，双语内容和每种格式渲染。链接实际验证文件，未执行项目标为未测试。

实物记录仍未完成。填写准确设备和固件、已批准线表、供电、操作者和日期、参考仪器、容差、实测结果与证据路径。先逐件验收，再核对组合供电/接线，以参考温度观察全部温区及故障指示。

### 可编辑实物接线记录——草案

下表仅转录源码观察，不能批准任何接线。实物使用前逐项填写目标端子、物理针脚、方向、电压域、供电/地、驱动级、总线所有权、参考图与核实人员。这里不推断电源与接地。

| 源码观察 | 准确目标端子 | 编号体系 | 方向/电平 | 核实证据 |
| --- | --- | --- | --- | --- |
| BCM 17 | 未核实——填写准确设备 | BCM；物理针脚未核实 | 未核实——填写准确设备 | 未核实——填写准确设备 |
| BCM 18 | 未核实——填写准确设备 | BCM；物理针脚未核实 | 未核实——填写准确设备 | 未核实——填写准确设备 |
| BCM 19 | 未核实——填写准确设备 | BCM；物理针脚未核实 | 未核实——填写准确设备 | 未核实——填写准确设备 |
| BCM 20 | 未核实——填写准确设备 | BCM；物理针脚未核实 | 未核实——填写准确设备 | 未核实——填写准确设备 |
| ADC channel 0 | 未核实——填写准确设备 | 仅源码通道 | 未核实——填写准确设备 | 未核实——填写准确设备 |
| ADC channel 1 | 未核实——填写准确设备 | 仅源码通道 | 未核实——填写准确设备 | 未核实——填写准确设备 |
| ADC channel 2 | 未核实——填写准确设备 | 仅源码通道 | 未核实——填写准确设备 | 未核实——填写准确设备 |

### 来源与更新记录

手册 ID：`kit-41`。来源哈希随本 ID 保存在[目录](<../CATALOGUE.json>)。修改下列已维护来源或代码元数据后重建；不能通过修改生成手册来改变设备行为。

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 50. 真空与气体 {#manual-lab-vacuum}

手册版本 2026-10-25.1。本手册用于模拟学习与参考。实际 IOC/客户端检查、文档页面检查与实物调试各自保留独立证据，请查阅当前交接和验证记录。合成模型观察与 ACK 不是独立实物测量。

在同一版本目录打开 **Start_Lab_Controls.command**。这是含三个合成实验室过程的独立桌面。点击 **Start simulation**，选择一个设备族，等待新鲜的 **SIM** 数据。改变设备族会停止全部输出，因此发送新设备族设置前要再次点击 **Enable outputs**。

在预设选择框按 ID 选示例，先点 **Enable outputs**，再点 **Apply preset**。**Apply preset 会立即发送预设参数**，并非只填输入框。自行尝试时修改有名称的控件，再点 **Apply controls**。按所列时间观察，然后点 **Save my run → Open my result**。每次保存会创建 `outputs/lab-YYYYmmdd-HHMMSS-ffffff/report.html` 及配套记录文件。每个目标保存一次，记录观察结果和对应路径。


### 按顺序完成这些目标

<span id="v1"></span>

### V1 · 抽真空

**应用前：** 所引用的 5 s 数值要求从新模拟开始。

**操作：** 在预设选择框选 **V1**，输出已使能时点击 **Apply preset**，发送以下有名称的设置：

泵 (`PUMP:CMD`) → `1` ; 进气阀 (`VALVE:CMD`) → `0` ; 气体流量 (`FLOW:CMD`) → `0` sccm; 漏气扰动 (`LEAK:CMD`) → `0` mbar

**观察 5 s：** 从新模型开始，5 s 后压强由约 0.001 降至 7.73e-6 mbar。

**保存：** 点击 **Save my run → Open my result**，找到本设备族读回值及请求记录，记下观察数值和完整目录。改变下一个预设前先保存。

<span id="v2"></span>

### V2 · 观察漏气

**应用前：** 保持同一设备族，接着 V1 做。

**操作：** 在预设选择框选 **V2**，输出已使能时点击 **Apply preset**，发送以下有名称的设置：

泵 (`PUMP:CMD`) → `1` ; 进气阀 (`VALVE:CMD`) → `0` ; 气体流量 (`FLOW:CMD`) → `0` sccm; 漏气扰动 (`LEAK:CMD`) → `0.003` mbar

**观察 5 s：** 泵保持开启，漏气使平衡压强趋近 0.003001 mbar。

**保存：** 点击 **Save my run → Open my result**，找到本设备族读回值及请求记录，记下观察数值和完整目录。改变下一个预设前先保存。

<span id="v3"></span>

### V3 · 通入气体

**应用前：** 接着 V2 做；本预设也会清除漏气扰动。

**操作：** 在预设选择框选 **V3**，输出已使能时点击 **Apply preset**，发送以下有名称的设置：

泵 (`PUMP:CMD`) → `1` ; 进气阀 (`VALVE:CMD`) → `1` ; 气体流量 (`FLOW:CMD`) → `2` sccm; 漏气扰动 (`LEAK:CMD`) → `0` mbar

**观察 5 s：** 泵和阀开启、流量 2 sccm 时压强趋近 0.002001 mbar；关闭阀后恢复。

**保存：** 点击 **Save my run → Open my result**，找到本设备族读回值及请求记录，记下观察数值和完整目录。改变下一个预设前先保存。

### 模型为何这样变化

```text
Pbase(n+1)=Ptarget+(Pbase(n)-Ptarget)*exp(-dt/1 s); Ptarget=(1e-6 if pump else 0.001)+0.001*flow*valve mbar; Pleak(n+1)=leak+(Pleak(n)-leak)*exp(-dt/1 s); P=Pbase+Pleak.
```

合成时间常数为 1 s；流量范围 0..10 sccm；漏气 0..0.01 mbar 表示附加的平衡压强扰动。不推断实际容积、抽速或 WAGO 寄存器映射。

| 有名称的控件 | 允许范围 | 单位 |
| --- | --- | --- |
| 泵 (`PUMP:CMD`) | 0 … 1 |  |
| 进气阀 (`VALVE:CMD`) | 0 … 1 |  |
| 气体流量 (`FLOW:CMD`) | 0 … 10 | sccm |
| 漏气扰动 (`LEAK:CMD`) | 0 … 0.01 | mbar |

| 读回/状态 PV | 单位 | 类型 |
| --- | --- | --- |
| `MODE` |  | string |
| `CONNECTED` |  | int |
| `OUTPUT:ENABLED` |  | int |
| `STOP:ACK` |  | int |
| `QUALITY` |  | string |
| `DATA:AGE` | s | float |
| `TIMESTAMP` | s | float |
| `HEARTBEAT` |  | int |
| `ERROR:TEXT` |  | string |
| `PUMP:ACK` |  | int |
| `VALVE:ACK` |  | int |
| `FLOW:ACK` | sccm | float |
| `PRESSURE:RB` | mbar | float |

### 结束并检查结果

如果下一个目标明确要求保留状态（T1→T2，或 T1→T3 比较），先完成并保存该目标。其他情况下，保存后点击 **STOP outputs**，等待 `OUTPUT:ENABLED=0` 与新的 `STOP:ACK`。电源电压/电流及加热输出归零；真空泵、阀和流量确认归零，压强继续按模型弛豫。温控模型保留温度并被动冷却；STOP 不会瞬间回到环境温度。点击 **Stop simulation**。重新打开 `report.html` 不会启动 IOC 或重放请求。**Reopen saved run** 打开只读记录视图。

需要新初始状态时，停止模拟后再启动。只换预设不会重置过程；同族预设保留模型状态，切换设备族则向全部族发送 STOP。STOP、故障或重启后，发送设置前必须再次明确使能。

### 趋势不同时

检查 **SIM**、已连接、质量新鲜及观察时间。确认先点 **Enable outputs** 再点 **Apply preset**。请求/ACK 与计算的过程读回值有区别。核对上面的初始状态要求，例如从已有电压开始的斜坡与从零开始不同。保留失败信息、保存证据，然后停止。故障选择器提供正常/冻结/断连练习；清除故障后输出仍禁用，不重放旧请求。

这里是通过真实本机 CA 提供的自主编写、有界软件模型。公式与数值预期不能验证真实真空腔、电源、加热器、传感器、协议驱动、接线或联锁。真空模型仅使用虚拟过程地址，不提供实物 WAGO 寄存器映射。

[返回全部实验](<../../site/more-examples_zh.html>) · [另一种语言](<../../site/lab-practice_vacuum_en.html>)

### 来源与更新记录

手册 ID：`lab-vacuum`。来源哈希随本 ID 保存在[目录](<../CATALOGUE.json>)。修改下列已维护来源或代码元数据后重建；不能通过修改生成手册来改变设备行为。

- `epics_lab/lab_ioc.py`
- `epics_lab/lab_models.py`
- `epics_lab/lab_ui.py`
- `examples/lab_sim.json`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 51. 直流电源与限流 {#manual-lab-supply}

手册版本 2026-10-25.1。本手册用于模拟学习与参考。实际 IOC/客户端检查、文档页面检查与实物调试各自保留独立证据，请查阅当前交接和验证记录。合成模型观察与 ACK 不是独立实物测量。

在同一版本目录打开 **Start_Lab_Controls.command**。这是含三个合成实验室过程的独立桌面。点击 **Start simulation**，选择一个设备族，等待新鲜的 **SIM** 数据。改变设备族会停止全部输出，因此发送新设备族设置前要再次点击 **Enable outputs**。

在预设选择框按 ID 选示例，先点 **Enable outputs**，再点 **Apply preset**。**Apply preset 会立即发送预设参数**，并非只填输入框。自行尝试时修改有名称的控件，再点 **Apply controls**。按所列时间观察，然后点 **Save my run → Open my result**。每次保存会创建 `outputs/lab-YYYYmmdd-HHMMSS-ffffff/report.html` 及配套记录文件。每个目标保存一次，记录观察结果和对应路径。


### 按顺序完成这些目标

<span id="s1"></span>

### S1 · 设为 5 V

**应用前：** 选择电源族会停止全部输出；应用前重新明确使能。

**操作：** 在预设选择框选 **S1**，输出已使能时点击 **Apply preset**，发送以下有名称的设置：

电压请求 (`VOLTAGE:CMD`) → `5` V; 电流限制 (`CURRENT:LIMIT`) → `1` A; 电阻负载 (`LOAD:OHM`) → `10` ohm; 电压斜率 (`RAMP:RATE`) → `5` V/s

**观察 2 s：** 10 ohm 负载时电压达 5 V、电流为 0.5 A，状态为 CV。

**保存：** 点击 **Save my run → Open my result**，找到本设备族读回值及请求记录，记下观察数值和完整目录。改变下一个预设前先保存。

<span id="s2"></span>

### S2 · 限流

**应用前：** 不切换设备族，接着 S1 做。

**操作：** 在预设选择框选 **S2**，输出已使能时点击 **Apply preset**，发送以下有名称的设置：

电压请求 (`VOLTAGE:CMD`) → `12` V; 电流限制 (`CURRENT:LIMIT`) → `0.2` A; 电阻负载 (`LOAD:OHM`) → `10` ohm; 电压斜率 (`RAMP:RATE`) → `5` V/s

**观察 2 s：** 10 ohm 负载下，请求 12 V 被限制为 2 V、0.2 A，状态为 CC。

**保存：** 点击 **Save my run → Open my result**，找到本设备族读回值及请求记录，记下观察数值和完整目录。改变下一个预设前先保存。

<span id="s3"></span>

### S3 · 缓慢电压斜坡

**应用前：** 先点 STOP outputs，再点 Enable outputs，使本预设的起始电压为零。

**操作：** 在预设选择框选 **S3**，输出已使能时点击 **Apply preset**，发送以下有名称的设置：

电压请求 (`VOLTAGE:CMD`) → `10` V; 电流限制 (`CURRENT:LIMIT`) → `2` A; 电阻负载 (`LOAD:OHM`) → `10` ohm; 电压斜率 (`RAMP:RATE`) → `1` V/s

**观察 10 s：** 从零开始电压按 1 V/s 升至 10 V，电流趋近 1 A。

**保存：** 点击 **Save my run → Open my result**，找到本设备族读回值及请求记录，记下观察数值和完整目录。改变下一个预设前先保存。

### 模型为何这样变化

```text
Vtarget=min(Vset,Ilimit*R); Vnext=V+clip(Vtarget-V,-ramp*dt,+ramp*dt); Vnext=min(Vnext,Ilimit*R); I=Vnext/R; power=Vnext*I.
```

理想电阻负载 1..1000 ohm、电压 0..30 V、限流 0.01..3 A、斜率 0.05..30 V/s；降低限流立即钳位。CV/CC 是计算状态，不代表高压、电感、具体 SCPI 型号或实测反馈。

| 有名称的控件 | 允许范围 | 单位 |
| --- | --- | --- |
| 电压请求 (`VOLTAGE:CMD`) | 0 … 30 | V |
| 电流限制 (`CURRENT:LIMIT`) | 0.01 … 3 | A |
| 电阻负载 (`LOAD:OHM`) | 1 … 1000 | ohm |
| 电压斜率 (`RAMP:RATE`) | 0.05 … 30 | V/s |

| 读回/状态 PV | 单位 | 类型 |
| --- | --- | --- |
| `MODE` |  | string |
| `CONNECTED` |  | int |
| `OUTPUT:ENABLED` |  | int |
| `STOP:ACK` |  | int |
| `QUALITY` |  | string |
| `DATA:AGE` | s | float |
| `TIMESTAMP` | s | float |
| `HEARTBEAT` |  | int |
| `ERROR:TEXT` |  | string |
| `VOLTAGE:ACK` | V | float |
| `VOLTAGE:RB` | V | float |
| `CURRENT:RB` | A | float |
| `POWER:RB` | W | float |
| `REGULATION` |  | string |

### 结束并检查结果

如果下一个目标明确要求保留状态（T1→T2，或 T1→T3 比较），先完成并保存该目标。其他情况下，保存后点击 **STOP outputs**，等待 `OUTPUT:ENABLED=0` 与新的 `STOP:ACK`。电源电压/电流及加热输出归零；真空泵、阀和流量确认归零，压强继续按模型弛豫。温控模型保留温度并被动冷却；STOP 不会瞬间回到环境温度。点击 **Stop simulation**。重新打开 `report.html` 不会启动 IOC 或重放请求。**Reopen saved run** 打开只读记录视图。

需要新初始状态时，停止模拟后再启动。只换预设不会重置过程；同族预设保留模型状态，切换设备族则向全部族发送 STOP。STOP、故障或重启后，发送设置前必须再次明确使能。

### 趋势不同时

检查 **SIM**、已连接、质量新鲜及观察时间。确认先点 **Enable outputs** 再点 **Apply preset**。请求/ACK 与计算的过程读回值有区别。核对上面的初始状态要求，例如从已有电压开始的斜坡与从零开始不同。保留失败信息、保存证据，然后停止。故障选择器提供正常/冻结/断连练习；清除故障后输出仍禁用，不重放旧请求。

这里是通过真实本机 CA 提供的自主编写、有界软件模型。公式与数值预期不能验证真实真空腔、电源、加热器、传感器、协议驱动、接线或联锁。真空模型仅使用虚拟过程地址，不提供实物 WAGO 寄存器映射。

[返回全部实验](<../../site/more-examples_zh.html>) · [另一种语言](<../../site/lab-practice_supply_en.html>)

### 来源与更新记录

手册 ID：`lab-supply`。来源哈希随本 ID 保存在[目录](<../CATALOGUE.json>)。修改下列已维护来源或代码元数据后重建；不能通过修改生成手册来改变设备行为。

- `epics_lab/lab_ioc.py`
- `epics_lab/lab_models.py`
- `epics_lab/lab_ui.py`
- `examples/lab_sim.json`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 52. 温度控制器 {#manual-lab-thermal}

手册版本 2026-10-25.1。本手册用于模拟学习与参考。实际 IOC/客户端检查、文档页面检查与实物调试各自保留独立证据，请查阅当前交接和验证记录。合成模型观察与 ACK 不是独立实物测量。

在同一版本目录打开 **Start_Lab_Controls.command**。这是含三个合成实验室过程的独立桌面。点击 **Start simulation**，选择一个设备族，等待新鲜的 **SIM** 数据。改变设备族会停止全部输出，因此发送新设备族设置前要再次点击 **Enable outputs**。

在预设选择框按 ID 选示例，先点 **Enable outputs**，再点 **Apply preset**。**Apply preset 会立即发送预设参数**，并非只填输入框。自行尝试时修改有名称的控件，再点 **Apply controls**。按所列时间观察，然后点 **Save my run → Open my result**。每次保存会创建 `outputs/lab-YYYYmmdd-HHMMSS-ffffff/report.html` 及配套记录文件。每个目标保存一次，记录观察结果和对应路径。


### 按顺序完成这些目标

<span id="t1"></span>

### T1 · 阶跃至 40 度

**应用前：** 若需从 22 degC 开始，停止再启动模拟，然后选择温控族并明确使能。

**操作：** 在预设选择框选 **T1**，输出已使能时点击 **Apply preset**，发送以下有名称的设置：

温度设定值 (`SETPOINT:CMD`) → `40` degC; 热扰动 (`DISTURBANCE:CMD`) → `0` degC/s; 比例增益 Kp (`KP:CMD`) → `8` %/degC; 积分增益 Ki (`KI:CMD`) → `0.6` %/(degC*s)

**观察 60 s：** 加热器最初饱和至 100%，随后下降；约 60 s 内温度趋近 40 degC。

**保存：** 点击 **Save my run → Open my result**，找到本设备族读回值及请求记录，记下观察数值和完整目录。改变下一个预设前先保存。

<span id="t2"></span>

### T2 · 设定值改为 30 度

**应用前：** 在同一设备族完成 T1 后做，不点 STOP；保留温度和有界 PI 积分状态。

**操作：** 在预设选择框选 **T2**，输出已使能时点击 **Apply preset**，发送以下有名称的设置：

温度设定值 (`SETPOINT:CMD`) → `30` degC; 热扰动 (`DISTURBANCE:CMD`) → `0` degC/s; 比例增益 Kp (`KP:CMD`) → `8` %/degC; 积分增益 Ki (`KI:CMD`) → `0.6` %/(degC*s)

**观察 60 s：** 从 40 degC 开始，加热减弱并经被动冷却趋近 30 degC；无主动制冷。

**保存：** 点击 **Save my run → Open my result**，找到本设备族读回值及请求记录，记下观察数值和完整目录。改变下一个预设前先保存。

<span id="t3"></span>

### T3 · 冷却扰动

**应用前：** 先重新应用 T1，等待接近平衡，记下加热百分比；不点 STOP，应用 T3，按所列时间后比较。

**操作：** 在预设选择框选 **T3**，输出已使能时点击 **Apply preset**，发送以下有名称的设置：

温度设定值 (`SETPOINT:CMD`) → `40` degC; 热扰动 (`DISTURBANCE:CMD`) → `-0.3` degC/s; 比例增益 Kp (`KP:CMD`) → `8` %/degC; 积分增益 Ki (`KI:CMD`) → `0.6` %/(degC*s)

**观察 60 s：** 相同设定值下，平衡时冷却扰动需要额外约 15 个百分点的加热功率。

**保存：** 点击 **Save my run → Open my result**，找到本设备族读回值及请求记录，记下观察数值和完整目录。改变下一个预设前先保存。

### 模型为何这样变化

```text
e=SP-T; u=clip(Kp*e+integral,0,100) percent; integral+=Ki*e*dt only when unsaturated or error drives inward, bounded 0..100; Tnext=22+(T-22)*exp(-dt/25)+(2*u/100+disturbance)*25*(1-exp(-dt/25)).
```

环境 22 degC、时间常数 25 s、满功率升温项 2 degC/s、仅加热无主动制冷；设定值 22..65 degC，扰动 -0.5..0.5 degC/s。模拟温度界限 -20..90 degC。PI 默认 Kp=8 percent/degC，Ki=0.6 percent/(degC*s)。不作为实物整定或安全结论。

| 有名称的控件 | 允许范围 | 单位 |
| --- | --- | --- |
| 温度设定值 (`SETPOINT:CMD`) | 22 … 65 | degC |
| 热扰动 (`DISTURBANCE:CMD`) | -0.5 … 0.5 | degC/s |
| 比例增益 Kp (`KP:CMD`) | 1 … 30 | %/degC |
| 积分增益 Ki (`KI:CMD`) | 0 … 5 | %/(degC*s) |

| 读回/状态 PV | 单位 | 类型 |
| --- | --- | --- |
| `MODE` |  | string |
| `CONNECTED` |  | int |
| `OUTPUT:ENABLED` |  | int |
| `STOP:ACK` |  | int |
| `QUALITY` |  | string |
| `DATA:AGE` | s | float |
| `TIMESTAMP` | s | float |
| `HEARTBEAT` |  | int |
| `ERROR:TEXT` |  | string |
| `SETPOINT:ACK` | degC | float |
| `TEMP:RB` | degC | float |
| `HEATER:RB` | % | float |
| `ERROR:RB` | degC | float |
| `INTEGRAL:RB` | % | float |

### 结束并检查结果

如果下一个目标明确要求保留状态（T1→T2，或 T1→T3 比较），先完成并保存该目标。其他情况下，保存后点击 **STOP outputs**，等待 `OUTPUT:ENABLED=0` 与新的 `STOP:ACK`。电源电压/电流及加热输出归零；真空泵、阀和流量确认归零，压强继续按模型弛豫。温控模型保留温度并被动冷却；STOP 不会瞬间回到环境温度。点击 **Stop simulation**。重新打开 `report.html` 不会启动 IOC 或重放请求。**Reopen saved run** 打开只读记录视图。

需要新初始状态时，停止模拟后再启动。只换预设不会重置过程；同族预设保留模型状态，切换设备族则向全部族发送 STOP。STOP、故障或重启后，发送设置前必须再次明确使能。

### 趋势不同时

检查 **SIM**、已连接、质量新鲜及观察时间。确认先点 **Enable outputs** 再点 **Apply preset**。请求/ACK 与计算的过程读回值有区别。核对上面的初始状态要求，例如从已有电压开始的斜坡与从零开始不同。保留失败信息、保存证据，然后停止。故障选择器提供正常/冻结/断连练习；清除故障后输出仍禁用，不重放旧请求。

这里是通过真实本机 CA 提供的自主编写、有界软件模型。公式与数值预期不能验证真实真空腔、电源、加热器、传感器、协议驱动、接线或联锁。真空模型仅使用虚拟过程地址，不提供实物 WAGO 寄存器映射。

[返回全部实验](<../../site/more-examples_zh.html>) · [另一种语言](<../../site/lab-practice_thermal_en.html>)

### 来源与更新记录

手册 ID：`lab-thermal`。来源哈希随本 ID 保存在[目录](<../CATALOGUE.json>)。修改下列已维护来源或代码元数据后重建；不能通过修改生成手册来改变设备行为。

- `epics_lab/lab_ioc.py`
- `epics_lab/lab_models.py`
- `epics_lab/lab_ui.py`
- `examples/lab_sim.json`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 53. 真空循环：抽气、漏气、进气与恢复 {#manual-project-vacuum_cycle}

手册版本 2026-10-25.1。本手册用于模拟学习与参考。实际 IOC/客户端检查、文档页面检查与实物调试各自保留独立证据，请查阅当前交接和验证记录。合成模型观察与 ACK 不是独立实物测量。

### 搭建并启动本项目

在版本目录打开 **Start_Lab_Studio.command**，在侧栏选择本项目与 QUICK 或 FULL 档。点击 **Start simulation**，等待 SIM 已连接且来源新鲜，再点 **Enable outputs → Run experiment**。引导步骤运行时不要修改 Manual controls。环境未安装时先读安装手册；程序不会自动选择实物。

### 真空循环 抽气、漏气、进气与恢复

记录完整压强响应，比较漏气与受控进气负载。

选择项目 **真空循环：抽气、漏气、进气与恢复** 与所需运行档。项目 ID 为 `vacuum_cycle`，设备族为 `VACUUM`。标称保持时间总计 **QUICK 17 s / FULL 34 s**，另加确认、稳定与最终 STOP 确认时间。

**初始状态。** 参考起始压强为新模拟的 0.001 mbar；始终保留记录中的实际起始值。

1. 启动模拟并选择此项目和运行档，确认 SIM 已连接、数据新鲜且满足初始条件。
2. 点击 **Enable outputs 使能输出 → Run experiment 运行实验**。项目不会代替你使能，而是逐阶段发送参数、等待确认并记录独立来源样本。
3. 不改手动控制，观察下列阶段，比较曲线、单位、阶段状态和数值。
4. 终态 **COMPLETED** 要求输出禁用且有新的 STOP 确认。故障或取消先进入 **STOPPING**，确认后变为 **FAILED** 或 **CANCELLED**，保存实际终态或部分状态。
5. 点击 **Save experiment 保存实验 → Open report 打开报告**，查找本项目阶段表、CSV、SVG 与完整性清单。

| 阶段 | PV 后缀与请求值 | QUICK FULL 保持秒数 |
| --- | --- | --- |
| 1 抽真空 | `PUMP:CMD`=1 ; `VALVE:CMD`=0 ; `FLOW:CMD`=0 sccm; `LEAK:CMD`=0 mbar | 4 / 8 |
| 2 施加漏气 | `PUMP:CMD`=1 ; `VALVE:CMD`=0 ; `FLOW:CMD`=0 sccm; `LEAK:CMD`=0.003 mbar | 3 / 6 |
| 3 漏气后恢复 | `PUMP:CMD`=1 ; `VALVE:CMD`=0 ; `FLOW:CMD`=0 sccm; `LEAK:CMD`=0 mbar | 3 / 6 |
| 4 通入 2 sccm 气体 | `PUMP:CMD`=1 ; `VALVE:CMD`=1 ; `FLOW:CMD`=2 sccm; `LEAK:CMD`=0 mbar | 3 / 6 |
| 5 关阀恢复 | `PUMP:CMD`=1 ; `VALVE:CMD`=0 ; `FLOW:CMD`=0 sccm; `LEAK:CMD`=0 mbar | 4 / 8 |

抽气趋近 1e-6 mbar；0.003 mbar 漏气使压强趋近 0.003001 mbar；2 sccm 进气使其趋近 0.002001 mbar。恢复阶段关阀并清除漏气、继续抽气。

PV 前缀为 `TRAIN:SIM:LAB:VACUUM:`. 以下后缀是记录的观察量。

| 观察量 | PV 后缀 | 单位 |
| --- | --- | --- |
| 压强 | `PRESSURE:RB` | mbar |
| 已接受流量 | `FLOW:ACK` | sccm |
| 泵状态 | `PUMP:ACK` | 1 |
| 阀状态 | `VALVE:ACK` | 1 |

压强模型时间常数为 1 s。泵开启时基础平衡值为 $10^{-6}$ mbar；阀状态 $v$ 为 0 或 1，$F$ 为 sccm 流量，$L$ 为 mbar 附加漏气压强。

$$P(t)=P_{\infty}+[P(0)-P_{\infty}]e^{-t/\tau},\qquad P_{\infty}=P_{\mathrm{base}}+10^{-3}Fv+L.$$

合成时间常数为 1 s；流量范围 0..10 sccm；漏气 0..0.01 mbar 表示附加的平衡压强扰动。不推断实际容积、抽速或 WAGO 寄存器映射。

来自 Studio 本机 CA 客户端的合成读回；未验证实物。控制器只接收快照，不创建通信连接。

每个阶段必须同时满足墙钟保持时间和已观察来源样本时间戳的跨度；缓存旧数据不能完成来源保持。`project-points.csv` 中 `hold_s` 是墙钟时间，`source_hold_s` 是来源观察时长，对应 JSON 字段为 `source_hold_duration_s`。标称保持是最短观察窗口；确认、稳定与通信会增加实际总运行时间。

### 保存并解释完整结果

切换项目或重启模拟前先保存，以 Studio 在 `outputs/studio-<project-id>-YYYYMMDD-HHMMSS-microseconds/` 下显示的完整目录为准。保持整个目录，避免配置、样本、命令与事件、阶段汇总、曲线和完整性哈希分离。

| 保存文件 | 用途 |
| --- | --- |
| `project-report.html` | Open report 打开的 Studio 主报告 |
| `project-results.json` | 项目状态、运行档、阶段观察与停止确认 |
| `project-points.csv` | 阶段或平台样本均值及实际最后值 |
| `project-trace.csv` | 含时间、质量及单位的完整独立来源样本 |
| `project-trend.svg` | 由记录样本生成的可编辑曲线 |
| `project-events.jsonl` | 项目转换与失败事件 |
| `project-manifest.json` | 与原始运行清单、项目定义绑定的派生文件哈希 |
| `manifest.json` 和 `report.html` | 原始运行完整性清单与通用标量报告 |

CSV 用于数值检查，SVG 用于编辑曲线。保持原始 JSONL 文件及其清单与这些项目派生文件放在一起。

记录项目 ID、QUICK 或 FULL 运行档、实际初值、已完成阶段、持续时间、质量和最终状态。平台平均值必须来自满足稳定与保持条件后记录的模拟样本，不能用标称设定值冒充平台读回。取消、失败或停止的部分运行必须在报告中保留该状态。

完整序列可能在保存前停止输出，所以最后的电压、加热、泵或阀确认值可以为零。比较早期阶段样本、记录范围和阶段结果，不能只看最后卡片。停止的温控模型保留温度并被动冷却，STOP 不会瞬间重置到 22 degC。

使用 **Reopen 重开** 检查已有结果。重开不得使能、运行序列或重放命令。只读记录不能当成新的实时实验再次保存。新实验先启动新模拟，保持原始结果不变。

### 每次排查一个问题

| 现象 | 下一步与恢复观察 |
| --- | --- |
| 没有窗口 | 使用前述准确解释器命令，保留终端错误，检查当前目录及导入 |
| 地址已占用 | 关闭你自己启动的实验室实例；6074/6075 只允许一个拥有者，不终止未确认的进程 |
| 断连或来源陈旧 | 保留失败信息，全部停止，检查连接并重启自己的模拟，再明确使能 |
| 拒绝运行 | 阅读初始条件、输出许可、运行档和质量；温控项目要求新模拟的环境温度起点 |
| 请求不同于读回 | 检查 ACK、单位、限流、斜率和阶段经过时间；CC 电源读回低于电压请求可能完全正确 |
| 阶段超时 | 保存失败或部分记录，检查命令确认与来源样本，停止后按记录的初始条件重试 |
| 保存失败 | 检查 PSSD 挂载、目录可写和空间，保留错误并重试到新目录 |
| 报告无法打开 | 在访达进入显示的保存目录并打开 `project-report.html`，原始标量报告为 `report.html`，不能假定缺失的报告已经保存 |
| 导出缺中文字形 | 使用项目字体配置与捆绑渲染器，保留失败渲染，审查新文件的最终页面 |

不要清除注入故障后就期待旧请求自动重放。恢复路径保持输出禁用，直到明确使能。后续独立运行成功，也不能把早期失败改成没有条件的 PASS。

### 准备独立核实的实物实验

Studio 当前提供合成过程模型。增加实物后端前，完成具体设备调试记录并确认实测限制。实物模式与 PV 前缀同模拟分开，保留单一连接拥有者，先验证一组低能量输入与输出。

| 必须明确的事实或测试 | 当前状态与所需证据 |
| --- | --- |
| 厂商 型号 修订 序列号 | UNVERIFIED 未核实；记录铭牌照片与准确手册 |
| 供电 逻辑电平 保护限值 | UNVERIFIED 未核实；连接前核实规格并测量 |
| 接头 引脚 信号方向 | UNVERIFIED 未核实；绘制准确型号图纸与线表，本手册不推断引脚 |
| 驱动级 接地 隔离 联锁 | UNVERIFIED 未核实；审查实际电路与失效安全行为 |
| WAGO 控制器 顺序端子 过程映像 | UNVERIFIED 未核实；为该堆栈确定寄存器编号、符号、比例及位字顺序 |
| I2C SPI UART 地址与冲突 | UNVERIFIED 未核实；清点所有连接设备并分配资源 |
| 读回含义与校准 | UNVERIFIED 未核实；区分设备回显与独立测量反馈 |
| STOP 超时 断连 重启行为 | UNVERIFIED 未核实；由操作者观察实际安全状态并保留测量 |

前述软件连接图不能授权接线，也不能证明安全、医疗或高压能力。实物验收记录与模拟运行分开保存。后续虚拟学习可使用 [41 个套件练习指南](<../../site/more-examples_zh.html>)；引用原始案例前先核实准确实物身份。

### 来源与更新记录

手册 ID：`project-vacuum_cycle`。来源哈希随本 ID 保存在[目录](<../CATALOGUE.json>)。修改下列已维护来源或代码元数据后重建；不能通过修改生成手册来改变设备行为。

- `Start_Lab_Studio.command`
- `docs/content/STUDIO_SETUP_ZH.md`
- `epics_lab/lab_models.py`
- `epics_lab/projects.py`
- `epics_lab/studio.py`
- `tools/build_studio_manuals.py`
- `tools/manual_content.py`

## 54. 电压电流扫描与平台读回 {#manual-project-supply_sweep}

手册版本 2026-10-25.1。本手册用于模拟学习与参考。实际 IOC/客户端检查、文档页面检查与实物调试各自保留独立证据，请查阅当前交接和验证记录。合成模型观察与 ACK 不是独立实物测量。

### 搭建并启动本项目

在版本目录打开 **Start_Lab_Studio.command**，在侧栏选择本项目与 QUICK 或 FULL 档。点击 **Start simulation**，等待 SIM 已连接且来源新鲜，再点 **Enable outputs → Run experiment**。引导步骤运行时不要修改 Manual controls。环境未安装时先读安装手册；程序不会自动选择实物。

### 电压电流扫描与平台读回

对 10 ohm 负载扫描，跨越 CV/CC 状态，平均每个平台的实际读回，再比较较高限流值。

选择项目 **电压电流扫描与平台读回** 与所需运行档。项目 ID 为 `supply_sweep`，设备族为 `SUPPLY`。标称保持时间总计 **QUICK 9 s / FULL 27 s**，另加确认、稳定与最终 STOP 确认时间。

**初始状态。** 首阶段请求零电压。模拟斜率始终为 10 V/s，不加速模型时间。

1. 启动模拟并选择此项目和运行档，确认 SIM 已连接、数据新鲜且满足初始条件。
2. 点击 **Enable outputs 使能输出 → Run experiment 运行实验**。项目不会代替你使能，而是逐阶段发送参数、等待确认并记录独立来源样本。
3. 不改手动控制，观察下列阶段，比较曲线、单位、阶段状态和数值。
4. 终态 **COMPLETED** 要求输出禁用且有新的 STOP 确认。故障或取消先进入 **STOPPING**，确认后变为 **FAILED** 或 **CANCELLED**，保存实际终态或部分状态。
5. 点击 **Save experiment 保存实验 → Open report 打开报告**，查找本项目阶段表、CSV、SVG 与完整性清单。

| 阶段 | PV 后缀与请求值 | QUICK FULL 保持秒数 |
| --- | --- | --- |
| 1 零电压基线 | `LOAD:OHM`=10 ohm; `CURRENT:LIMIT`=0.4 A; `RAMP:RATE`=10 V/s; `VOLTAGE:CMD`=0 V | 1 / 3 |
| 2 0.4 A 限流时请求 2 V | `LOAD:OHM`=10 ohm; `CURRENT:LIMIT`=0.4 A; `RAMP:RATE`=10 V/s; `VOLTAGE:CMD`=2 V | 1 / 3 |
| 3 0.4 A 限流时请求 4 V | `LOAD:OHM`=10 ohm; `CURRENT:LIMIT`=0.4 A; `RAMP:RATE`=10 V/s; `VOLTAGE:CMD`=4 V | 1 / 3 |
| 4 0.4 A 限流时请求 6 V | `LOAD:OHM`=10 ohm; `CURRENT:LIMIT`=0.4 A; `RAMP:RATE`=10 V/s; `VOLTAGE:CMD`=6 V | 1 / 3 |
| 5 0.4 A 限流时请求 8 V | `LOAD:OHM`=10 ohm; `CURRENT:LIMIT`=0.4 A; `RAMP:RATE`=10 V/s; `VOLTAGE:CMD`=8 V | 1 / 3 |
| 6 0.4 A 限流时请求 10 V | `LOAD:OHM`=10 ohm; `CURRENT:LIMIT`=0.4 A; `RAMP:RATE`=10 V/s; `VOLTAGE:CMD`=10 V | 1 / 3 |
| 7 限流升至 0.8 A | `LOAD:OHM`=10 ohm; `CURRENT:LIMIT`=0.8 A; `RAMP:RATE`=10 V/s; `VOLTAGE:CMD`=10 V | 1 / 3 |
| 8 以 CV 返回 6 V | `LOAD:OHM`=10 ohm; `CURRENT:LIMIT`=0.8 A; `RAMP:RATE`=10 V/s; `VOLTAGE:CMD`=6 V | 1 / 3 |
| 9 返回零电压 | `LOAD:OHM`=10 ohm; `CURRENT:LIMIT`=0.8 A; `RAMP:RATE`=10 V/s; `VOLTAGE:CMD`=0 V | 1 / 3 |

0.4 A 限流、10 ohm 负载下，2 V 对应 0.2 A；请求超过 4 V 后平台约为 4 V/0.4 A。限流升至 0.8 A 时，请求 10 V 得到约 8 V/0.8 A。请求确认与计算读回分别保留。

PV 前缀为 `TRAIN:SIM:LAB:SUPPLY:`. 以下后缀是记录的观察量。

| 观察量 | PV 后缀 | 单位 |
| --- | --- | --- |
| 已接受电压请求 | `VOLTAGE:ACK` | V |
| 电压读回 | `VOLTAGE:RB` | V |
| 电流读回 | `CURRENT:RB` | A |
| 功率读回 | `POWER:RB` | W |
| 调节状态 | `REGULATION` | 1 |

电源平台使用实际采样：斜坡后电压、电流分别在目标 0.03 V、0.003 A 范围内保持 0.4 s，然后 QUICK 保持 1 s 或 FULL 保持 3 s，并记录至少三个独立来源样本。因此九个一秒保持不表示总运行只有九秒。

$$V_{\mathrm{target}}=\min(V_{\mathrm{set}},I_{\mathrm{limit}}R),\qquad I=V/R,\qquad P=VI,\qquad |\Delta V|\le r\Delta t.$$

10 ohm、0.4 A 时钳位为 4 V、1.6 W，升至 0.8 A 后为 8 V、6.4 W。这是计算模型预期；报告平台均值来自样本。CV/CC 是模型调节状态，不是实物电源验证。

理想电阻负载 1..1000 ohm、电压 0..30 V、限流 0.01..3 A、斜率 0.05..30 V/s；降低限流立即钳位。CV/CC 是计算状态，不代表高压、电感、具体 SCPI 型号或实测反馈。

来自 Studio 本机 CA 客户端的合成读回；未验证实物。控制器只接收快照，不创建通信连接。

每个阶段必须同时满足墙钟保持时间和已观察来源样本时间戳的跨度；缓存旧数据不能完成来源保持。`project-points.csv` 中 `hold_s` 是墙钟时间，`source_hold_s` 是来源观察时长，对应 JSON 字段为 `source_hold_duration_s`。标称保持是最短观察窗口；确认、稳定与通信会增加实际总运行时间。

### 保存并解释完整结果

切换项目或重启模拟前先保存，以 Studio 在 `outputs/studio-<project-id>-YYYYMMDD-HHMMSS-microseconds/` 下显示的完整目录为准。保持整个目录，避免配置、样本、命令与事件、阶段汇总、曲线和完整性哈希分离。

| 保存文件 | 用途 |
| --- | --- |
| `project-report.html` | Open report 打开的 Studio 主报告 |
| `project-results.json` | 项目状态、运行档、阶段观察与停止确认 |
| `project-points.csv` | 阶段或平台样本均值及实际最后值 |
| `project-trace.csv` | 含时间、质量及单位的完整独立来源样本 |
| `project-trend.svg` | 由记录样本生成的可编辑曲线 |
| `project-events.jsonl` | 项目转换与失败事件 |
| `project-manifest.json` | 与原始运行清单、项目定义绑定的派生文件哈希 |
| `manifest.json` 和 `report.html` | 原始运行完整性清单与通用标量报告 |

CSV 用于数值检查，SVG 用于编辑曲线。保持原始 JSONL 文件及其清单与这些项目派生文件放在一起。

记录项目 ID、QUICK 或 FULL 运行档、实际初值、已完成阶段、持续时间、质量和最终状态。平台平均值必须来自满足稳定与保持条件后记录的模拟样本，不能用标称设定值冒充平台读回。取消、失败或停止的部分运行必须在报告中保留该状态。

完整序列可能在保存前停止输出，所以最后的电压、加热、泵或阀确认值可以为零。比较早期阶段样本、记录范围和阶段结果，不能只看最后卡片。停止的温控模型保留温度并被动冷却，STOP 不会瞬间重置到 22 degC。

使用 **Reopen 重开** 检查已有结果。重开不得使能、运行序列或重放命令。只读记录不能当成新的实时实验再次保存。新实验先启动新模拟，保持原始结果不变。

### 每次排查一个问题

| 现象 | 下一步与恢复观察 |
| --- | --- |
| 没有窗口 | 使用前述准确解释器命令，保留终端错误，检查当前目录及导入 |
| 地址已占用 | 关闭你自己启动的实验室实例；6074/6075 只允许一个拥有者，不终止未确认的进程 |
| 断连或来源陈旧 | 保留失败信息，全部停止，检查连接并重启自己的模拟，再明确使能 |
| 拒绝运行 | 阅读初始条件、输出许可、运行档和质量；温控项目要求新模拟的环境温度起点 |
| 请求不同于读回 | 检查 ACK、单位、限流、斜率和阶段经过时间；CC 电源读回低于电压请求可能完全正确 |
| 阶段超时 | 保存失败或部分记录，检查命令确认与来源样本，停止后按记录的初始条件重试 |
| 保存失败 | 检查 PSSD 挂载、目录可写和空间，保留错误并重试到新目录 |
| 报告无法打开 | 在访达进入显示的保存目录并打开 `project-report.html`，原始标量报告为 `report.html`，不能假定缺失的报告已经保存 |
| 导出缺中文字形 | 使用项目字体配置与捆绑渲染器，保留失败渲染，审查新文件的最终页面 |

不要清除注入故障后就期待旧请求自动重放。恢复路径保持输出禁用，直到明确使能。后续独立运行成功，也不能把早期失败改成没有条件的 PASS。

### 准备独立核实的实物实验

Studio 当前提供合成过程模型。增加实物后端前，完成具体设备调试记录并确认实测限制。实物模式与 PV 前缀同模拟分开，保留单一连接拥有者，先验证一组低能量输入与输出。

| 必须明确的事实或测试 | 当前状态与所需证据 |
| --- | --- |
| 厂商 型号 修订 序列号 | UNVERIFIED 未核实；记录铭牌照片与准确手册 |
| 供电 逻辑电平 保护限值 | UNVERIFIED 未核实；连接前核实规格并测量 |
| 接头 引脚 信号方向 | UNVERIFIED 未核实；绘制准确型号图纸与线表，本手册不推断引脚 |
| 驱动级 接地 隔离 联锁 | UNVERIFIED 未核实；审查实际电路与失效安全行为 |
| WAGO 控制器 顺序端子 过程映像 | UNVERIFIED 未核实；为该堆栈确定寄存器编号、符号、比例及位字顺序 |
| I2C SPI UART 地址与冲突 | UNVERIFIED 未核实；清点所有连接设备并分配资源 |
| 读回含义与校准 | UNVERIFIED 未核实；区分设备回显与独立测量反馈 |
| STOP 超时 断连 重启行为 | UNVERIFIED 未核实；由操作者观察实际安全状态并保留测量 |

前述软件连接图不能授权接线，也不能证明安全、医疗或高压能力。实物验收记录与模拟运行分开保存。后续虚拟学习可使用 [41 个套件练习指南](<../../site/more-examples_zh.html>)；引用原始案例前先核实准确实物身份。

### 来源与更新记录

手册 ID：`project-supply_sweep`。来源哈希随本 ID 保存在[目录](<../CATALOGUE.json>)。修改下列已维护来源或代码元数据后重建；不能通过修改生成手册来改变设备行为。

- `Start_Lab_Studio.command`
- `docs/content/STUDIO_SETUP_ZH.md`
- `epics_lab/lab_models.py`
- `epics_lab/projects.py`
- `epics_lab/studio.py`
- `tools/build_studio_manuals.py`
- `tools/manual_content.py`

## 55. 温度阶跃、冷却扰动与恢复 {#manual-project-thermal_response}

手册版本 2026-10-25.1。本手册用于模拟学习与参考。实际 IOC/客户端检查、文档页面检查与实物调试各自保留独立证据，请查阅当前交接和验证记录。合成模型观察与 ACK 不是独立实物测量。

### 搭建并启动本项目

在版本目录打开 **Start_Lab_Studio.command**，在侧栏选择本项目与 QUICK 或 FULL 档。点击 **Start simulation**，等待 SIM 已连接且来源新鲜，再点 **Enable outputs → Run experiment**。引导步骤运行时不要修改 Manual controls。环境未安装时先读安装手册；程序不会自动选择实物。

### 温度阶跃、冷却扰动与恢复

记录温度、设定值和加热响应，比较冷却扰动，然后通过被动冷却降低温度。

选择项目 **温度阶跃、冷却扰动与恢复** 与所需运行档。项目 ID 为 `thermal_response`，设备族为 `THERMAL`。标称保持时间总计 **QUICK 56 s / FULL 245 s**，另加确认、稳定与最终 STOP 确认时间。

**初始状态。** 开始前重启模拟：起始温度需为 21.5..22.5 degC。点击运行实验前必须明确启用输出。

1. 启动模拟并选择此项目和运行档，确认 SIM 已连接、数据新鲜且满足初始条件。
2. 点击 **Enable outputs 使能输出 → Run experiment 运行实验**。项目不会代替你使能，而是逐阶段发送参数、等待确认并记录独立来源样本。
3. 不改手动控制，观察下列阶段，比较曲线、单位、阶段状态和数值。
4. 终态 **COMPLETED** 要求输出禁用且有新的 STOP 确认。故障或取消先进入 **STOPPING**，确认后变为 **FAILED** 或 **CANCELLED**，保存实际终态或部分状态。
5. 点击 **Save experiment 保存实验 → Open report 打开报告**，查找本项目阶段表、CSV、SVG 与完整性清单。

| 阶段 | PV 后缀与请求值 | QUICK FULL 保持秒数 |
| --- | --- | --- |
| 1 记录环境基线 | `SETPOINT:CMD`=22 degC; `DISTURBANCE:CMD`=0 degC/s; `KP:CMD`=8 %/degC; `KI:CMD`=0.6 %/(degC*s) | 2 / 5 |
| 2 阶跃至 40 degC | `SETPOINT:CMD`=40 degC; `DISTURBANCE:CMD`=0 degC/s; `KP:CMD`=8 %/degC; `KI:CMD`=0.6 %/(degC*s) | 15 / 60 |
| 3 施加冷却扰动 | `SETPOINT:CMD`=40 degC; `DISTURBANCE:CMD`=-0.3 degC/s; `KP:CMD`=8 %/degC; `KI:CMD`=0.6 %/(degC*s) | 12 / 60 |
| 4 清除冷却扰动 | `SETPOINT:CMD`=40 degC; `DISTURBANCE:CMD`=0 degC/s; `KP:CMD`=8 %/degC; `KI:CMD`=0.6 %/(degC*s) | 12 / 60 |
| 5 设定值降至 30 degC | `SETPOINT:CMD`=30 degC; `DISTURBANCE:CMD`=0 degC/s; `KP:CMD`=8 %/degC; `KI:CMD`=0.6 %/(degC*s) | 15 / 60 |

FULL 每段响应保持 60 s：40 degC 平衡约需 36% 加热；-0.3 degC/s 冷却约需 51%；清除扰动后回到约 36%；30 degC 约需 16%。QUICK 记录瞬态，不声称达到平衡。

PV 前缀为 `TRAIN:SIM:LAB:THERMAL:`. 以下后缀是记录的观察量。

| 观察量 | PV 后缀 | 单位 |
| --- | --- | --- |
| 已接受设定值 | `SETPOINT:ACK` | degC |
| 温度 | `TEMP:RB` | degC |
| 加热输出 | `HEATER:RB` | % |
| 温度误差 | `ERROR:RB` | degC |

从约 22 degC 的新模型开始。该过程只加热，降低设定值依赖被动冷却。加热量 $u$ 以百分比计，扰动 $d$ 以 degC/s 计，其精确离散更新所代表的连续模型为

$$\frac{dT}{dt}=-\frac{T-22}{25}+2\frac{u}{100}+d,\qquad u=\operatorname{clip}(K_p(SP-T)+J,0,100).$$

PI 积分 $J$ 仅在未饱和或误差指向内部时更新，并限制为 0 到 100%。平衡时 $u=2(T-22)-50d$ 百分比：40 degC 需要 36%，加入 $d=-0.3$ 后需要 51%，增加 15 个百分点；30 degC 需要 16%。QUICK 的瞬态曲线不构成平衡测试。

环境 22 degC、时间常数 25 s、满功率升温项 2 degC/s、仅加热无主动制冷；设定值 22..65 degC，扰动 -0.5..0.5 degC/s。模拟温度界限 -20..90 degC。PI 默认 Kp=8 percent/degC，Ki=0.6 percent/(degC*s)。不作为实物整定或安全结论。

来自 Studio 本机 CA 客户端的合成读回；未验证实物。控制器只接收快照，不创建通信连接。

每个阶段必须同时满足墙钟保持时间和已观察来源样本时间戳的跨度；缓存旧数据不能完成来源保持。`project-points.csv` 中 `hold_s` 是墙钟时间，`source_hold_s` 是来源观察时长，对应 JSON 字段为 `source_hold_duration_s`。标称保持是最短观察窗口；确认、稳定与通信会增加实际总运行时间。

### 保存并解释完整结果

切换项目或重启模拟前先保存，以 Studio 在 `outputs/studio-<project-id>-YYYYMMDD-HHMMSS-microseconds/` 下显示的完整目录为准。保持整个目录，避免配置、样本、命令与事件、阶段汇总、曲线和完整性哈希分离。

| 保存文件 | 用途 |
| --- | --- |
| `project-report.html` | Open report 打开的 Studio 主报告 |
| `project-results.json` | 项目状态、运行档、阶段观察与停止确认 |
| `project-points.csv` | 阶段或平台样本均值及实际最后值 |
| `project-trace.csv` | 含时间、质量及单位的完整独立来源样本 |
| `project-trend.svg` | 由记录样本生成的可编辑曲线 |
| `project-events.jsonl` | 项目转换与失败事件 |
| `project-manifest.json` | 与原始运行清单、项目定义绑定的派生文件哈希 |
| `manifest.json` 和 `report.html` | 原始运行完整性清单与通用标量报告 |

CSV 用于数值检查，SVG 用于编辑曲线。保持原始 JSONL 文件及其清单与这些项目派生文件放在一起。

记录项目 ID、QUICK 或 FULL 运行档、实际初值、已完成阶段、持续时间、质量和最终状态。平台平均值必须来自满足稳定与保持条件后记录的模拟样本，不能用标称设定值冒充平台读回。取消、失败或停止的部分运行必须在报告中保留该状态。

完整序列可能在保存前停止输出，所以最后的电压、加热、泵或阀确认值可以为零。比较早期阶段样本、记录范围和阶段结果，不能只看最后卡片。停止的温控模型保留温度并被动冷却，STOP 不会瞬间重置到 22 degC。

使用 **Reopen 重开** 检查已有结果。重开不得使能、运行序列或重放命令。只读记录不能当成新的实时实验再次保存。新实验先启动新模拟，保持原始结果不变。

### 每次排查一个问题

| 现象 | 下一步与恢复观察 |
| --- | --- |
| 没有窗口 | 使用前述准确解释器命令，保留终端错误，检查当前目录及导入 |
| 地址已占用 | 关闭你自己启动的实验室实例；6074/6075 只允许一个拥有者，不终止未确认的进程 |
| 断连或来源陈旧 | 保留失败信息，全部停止，检查连接并重启自己的模拟，再明确使能 |
| 拒绝运行 | 阅读初始条件、输出许可、运行档和质量；温控项目要求新模拟的环境温度起点 |
| 请求不同于读回 | 检查 ACK、单位、限流、斜率和阶段经过时间；CC 电源读回低于电压请求可能完全正确 |
| 阶段超时 | 保存失败或部分记录，检查命令确认与来源样本，停止后按记录的初始条件重试 |
| 保存失败 | 检查 PSSD 挂载、目录可写和空间，保留错误并重试到新目录 |
| 报告无法打开 | 在访达进入显示的保存目录并打开 `project-report.html`，原始标量报告为 `report.html`，不能假定缺失的报告已经保存 |
| 导出缺中文字形 | 使用项目字体配置与捆绑渲染器，保留失败渲染，审查新文件的最终页面 |

不要清除注入故障后就期待旧请求自动重放。恢复路径保持输出禁用，直到明确使能。后续独立运行成功，也不能把早期失败改成没有条件的 PASS。

### 准备独立核实的实物实验

Studio 当前提供合成过程模型。增加实物后端前，完成具体设备调试记录并确认实测限制。实物模式与 PV 前缀同模拟分开，保留单一连接拥有者，先验证一组低能量输入与输出。

| 必须明确的事实或测试 | 当前状态与所需证据 |
| --- | --- |
| 厂商 型号 修订 序列号 | UNVERIFIED 未核实；记录铭牌照片与准确手册 |
| 供电 逻辑电平 保护限值 | UNVERIFIED 未核实；连接前核实规格并测量 |
| 接头 引脚 信号方向 | UNVERIFIED 未核实；绘制准确型号图纸与线表，本手册不推断引脚 |
| 驱动级 接地 隔离 联锁 | UNVERIFIED 未核实；审查实际电路与失效安全行为 |
| WAGO 控制器 顺序端子 过程映像 | UNVERIFIED 未核实；为该堆栈确定寄存器编号、符号、比例及位字顺序 |
| I2C SPI UART 地址与冲突 | UNVERIFIED 未核实；清点所有连接设备并分配资源 |
| 读回含义与校准 | UNVERIFIED 未核实；区分设备回显与独立测量反馈 |
| STOP 超时 断连 重启行为 | UNVERIFIED 未核实；由操作者观察实际安全状态并保留测量 |

前述软件连接图不能授权接线，也不能证明安全、医疗或高压能力。实物验收记录与模拟运行分开保存。后续虚拟学习可使用 [41 个套件练习指南](<../../site/more-examples_zh.html>)；引用原始案例前先核实准确实物身份。

### 来源与更新记录

手册 ID：`project-thermal_response`。来源哈希随本 ID 保存在[目录](<../CATALOGUE.json>)。修改下列已维护来源或代码元数据后重建；不能通过修改生成手册来改变设备行为。

- `Start_Lab_Studio.command`
- `docs/content/STUDIO_SETUP_ZH.md`
- `epics_lab/lab_models.py`
- `epics_lab/projects.py`
- `epics_lab/studio.py`
- `tools/build_studio_manuals.py`
- `tools/manual_content.py`

## 56. 通过以太网-RS232 桥读取 VACOM ATMIGRAF 100 压力 {#manual-server-mrtof_pressure}

Manual edition 2026-10-25.1. 本版为源审查后的未来集成指南。实际隔离测试、导出页面审查和实物调试属于不同证据类别。

### 此集成用于什么

经串口服务器读取 VACOM ATMIGRAF 100 压力；未实现压力控制输出。

目标命名空间为 `TRAIN:SIM:LEGACY:MRTOF_PRESSURE:`. 替换命名空间用于未来夹具，不表示该族IOC已实现。

### 先获得一个有用结果

使用本版本 `Start_Lab_Studio.command` 打开模拟器，运行相关电源/真空/温度项目并打开保存报告，再运行下方静态/宏检查。在实物适配器受关卡限制时，先得到可重复学习结果。

[从零开始EPICS安装](<future-installation_ZH.md>) · [设备及供应商指南](<purchasing_ZH.md>)

### 入口文件和依赖

| 项目 | 源码观察值 |
|---|---|
| 文件 | 4 |
| 直接记录定义 | 1 |
| 含历史版本的替换行 | 0 |
| 接口 | TCP serial server -\> RS232 VACOM binary frame/ASCII payload |
| 所需依赖 | EPICS Base; asyn; StreamDevice |
| 当前实物证据 | 未进行 |

只作文字检查，勿执行下列入口：

- `mrtof_pressure/moxa-mrtof-pressure_start.cmd`

### 完整本地源文件列表

路径相对于指定epics-servers-main源目录。完整哈希见清单，以下短前缀便于比对。源许可证尚未确认，本指南不分发原始旧源码。

| 文件 | SHA-256 前缀 |
|---|---|
| mrtof_pressure/manual_atmigraf100_en.pdf | 1e8425225aa5083b |
| mrtof_pressure/moxa-mrtof-pressure.db | d89458a412ed47bb |
| mrtof_pressure/moxa-mrtof-pressure.proto | 2b3182f5bc8db6fa |
| mrtof_pressure/moxa-mrtof-pressure_start.cmd | 889442033889c851 |

### 设备特定解释与修复

1. 源协议发送24字节二进制请求，匹配固定回复头及 `%f`。接受数值前按准确控制器手册核实完整报文、长度、校验/状态与单位。

2. `.db` 设2秒扫描及mbar，`.proto` 设回复300ms、读取100ms超时。这些是源码设置，并非测得延迟限制。

3. 二进制数据须保持二进制；不要附加文本终止符、把控制字节变成可打印转义串，或套用普通 Pfeiffer PR1协议。

4. 本地夹具测试：正常压力、截断报头、错误命令/通道、无效状态、分段报文、旧回复延迟及断连。格式/状态错误须使新鲜度无效，不能保留GOOD。

### 已就绪、缺少或恢复的内容

原始源：没有适用的替换文件展开。

只读恢复模板候选：没有适用的替换文件展开。

断连配置：`integration/profiles/mrtof_pressure.json` — `PASS`, 1个未来契约名；断连时读写操作明确拒绝I/O。原生驱动：BLOCKED；实物：未核实。

本族清单发现1条未解决加载声明（1个唯一目标）及0项解析发现。外部Base/模块路径属于前提，缺少本地模板或启动文件需恢复或独立编写替代。

| 原始未解决目标 |
|---|
| \<LEGACY_PATH\>/streamApp.dbd |

恢复审查找到19个全局模板候选和5个HPRF源码/补丁候选。所选19个全局模板与比较的同级树一致；这是有限文件比较，不是全树身份或已安装版本保证。

修复后重新检查凭据，不得用笼统通过替代阻塞结果；恢复模板可能不同于历史安装版本。

[SOURCE_MACRO_CHECK](<../../integration/evidence/SOURCE_MACRO_CHECK.json>) · [SOURCE_MACRO_RECOVERY_CHECK](<../../integration/evidence/SOURCE_MACRO_RECOVERY_CHECK.json>) · [PINNED_ASYN_CHECK](<../../integration/evidence/SOURCE_PINNED_ASYN_CHECK.json>) · [SERVER_PREFLIGHT](<../../integration/evidence/SERVER_PREFLIGHT.json>)

### 设备身份和连接图

准确 ATMIGRAF 100 控制器版本、兼容规管/探头、原装串口电缆/引脚、隔离以太网-RS232服务器及批准电源。旧串口服务器名称不能证明其型号。

下图为逻辑接口路径，不是已批准实物接线；连接前填写准确型号/版本、供电、端子、公共端/屏蔽、方向和核实人。

```text
CA client -> read-only IOC -> StreamDevice -> local serial emulator
                                          -> approved Ethernet/RS232 bridge -> ATMIGRAF 100
```

| 接口 | 连接 | 验证 |
|---|---|---|
| 以太网 | IOC至隔离串口服务器/仿真端口 | 记录实际端口；源码4001并非仪器通用端口 |
| RS232 | 经准确电缆连接控制器TX/RX/参考端 | 核实DTE/DCE、连接器引脚、波特率/校验/流控 |
| 规管 | 兼容探头至控制器 | 记录规管型号、量程、气体依赖及校准 |
| 供电 | 控制器和桥接器电源 | 分别核对额定值与隔离 |

可编辑记录：[CONNECTION_WORKSHEET.csv](<../../integration/reference/CONNECTION_WORKSHEET.csv>). 不从名称推断端子编号或电源轨。

### 协议与地址约定

本族没有Modbus映射。应按上文型号特定字节、VISA或RF约定；缺少所需过程映像时按真实节点建立。记录请求、完整回复、超时、报文/状态、单位换算和通道所有权。

### 从零开始构建与离线检查

在版本目录运行。下列命令使用已安装正式EPICS `msi` 宏展开器，不启动IOC或执行启动文件。原始展开内容保留私有，生成摘要已脱敏。

```sh
cd /Volumes/PSSD/codex/epics/releases/2026-10-25.1
../../runtime/py312/bin/python -B integration/tools/check_sources.py
../../runtime/py312/bin/python -B integration/tools/check_with_asyn_template.py
../../runtime/py312/bin/python -B integration/tools/preflight_servers.py
```

预期：第一项保留原始/恢复的展开及阻塞数量；锁定asyn候选22/22份宏文件通过；预检12个断连契约通过且必须拒绝读写。这些均不代表全部设备PASS。查看本族行，不能转移其他族通过证据；原始源不变。

1. 阅读未来安装指南，确认准确Base/asyn/modbus/StreamDevice或Python依赖链及架构。

2. 在本项目新建禁用配置，替换训练命名空间、本地夹具端点和明确有限超时，删除生产路径、启动数值及自动输出恢复。

3. 按恢复凭据解决原始缺模板，检查源哈希、宏名、列数及有效展开数据库，仅在新工作副本中修复。

4. 仅用所需驱动构建最小IOC，列出注册命令并加载只读数据库；未知命令/字段或未解决宏均为失败。

5. 连接本族本地假传输，执行上文正常与故障夹具，记录CA值、来源时间戳、质量、请求ID、确认ID及独立已知夹具值。

6. 上述检查后才创建型号特定实物调试配置；接线表及测量验收完成前实物输出保持禁用。

### 实物调试验收

下表是验收要求，不是已完成结果。运行前按真实设备规格确定数值容差和安全状态期限。

| 案例 | 所需观察 | 实物状态 |
|---|---|---|
| 身份和接线 | 型号/版本/序列号、端子顺序、固件、电源/极性、电缆图、量程、隔离及核实人 | 未核实 |
| 只读已知输入 | 至少3个已知夹具点，比较原始/工程值及批准容差 | 未运行 |
| 无效/过期/断连 | 质量无效，禁止依赖的新输出请求，不得缓存GOOD许可 | 未运行 |
| 显式低能输出 | 仅操作使能后执行，独立测量真实输出含钳位/限制 | 未运行 |
| STOP/取消/超时 | 有限停止、命令队列清空、实测非活动态，明确报告未确认停止 | 未运行 |
| 重连/重启/重开 | 不自动使能、运动、脉冲或带能重放；结果只读重开 | 未运行 |
| 记录/回退 | 配置/源哈希、时间戳、采样/命令日志、独立参考、容差、操作人/日期及旧正常配置 | 未运行 |

### 排障及完成边界

未知IOC命令：检查可执行程序DBD/注册函数/库版本，模板不能生成缺少的驱动。缺少模板：查看源/依赖清单及恢复候选凭据。数值错误：先比较原始字节/寄存器、状态、比例和独立参考，再修改校准。反复超时：停止写入，检查实物传输设置及过期状态，不自动重复上一输出。

本指南完成表示该族有可追溯集成规范及检查路径，不表示实物支持已完成。保留失败运行、旧正常版本和准确配置。

### 来源与更新记录

Manual ID: `server-mrtof_pressure`. 完整输入和SHA-256见集成手册目录；源码、依赖或证据变化后重新生成。

[Integration catalogue](<../../integration/MANUAL_CATALOGUE.json>) · [Source audit](<../../integration/SERVER_SOURCE_INVENTORY.json>)

## 57. 通过外部 hprf 驱动和 VXI-11 控制 SPIG RF 发生器 {#manual-server-spigrf}

Manual edition 2026-10-25.1. 本版为源审查后的未来集成指南。实际隔离测试、导出页面审查和实物调试属于不同证据类别。

### 此集成用于什么

通过外部 hprf 驱动及 VXI-11 发布 SPIG RF 发生器状态、频率、幅值及调制。

目标命名空间为 `TRAIN:SIM:LEGACY:SPIGRF:`. 替换命名空间用于未来夹具，不表示该族IOC已实现。

### 先获得一个有用结果

使用本版本 `Start_Lab_Studio.command` 打开模拟器，运行相关电源/真空/温度项目并打开保存报告，再运行下方静态/宏检查。在实物适配器受关卡限制时，先得到可重复学习结果。

[从零开始EPICS安装](<future-installation_ZH.md>) · [设备及供应商指南](<purchasing_ZH.md>)

### 入口文件和依赖

| 项目 | 源码观察值 |
|---|---|
| 文件 | 3 |
| 直接记录定义 | 22 |
| 含历史版本的替换行 | 1 |
| 接口 | VXI-11 Ethernet |
| 所需依赖 | EPICS Base; asyn; vxi11; external hprf_driver/hprfIOC; missing envPaths-linux |
| 当前实物证据 | 未进行 |

只作文字检查，勿执行下列入口：

- `spigrf/st.cmd`

### 完整本地源文件列表

路径相对于指定epics-servers-main源目录。完整哈希见清单，以下短前缀便于比对。源许可证尚未确认，本指南不分发原始旧源码。

| 文件 | SHA-256 前缀 |
|---|---|
| spigrf/hprf.template | 5d130be0f16f02ca |
| spigrf/rf.substitutions | 9134b97b91c0df2e |
| spigrf/st.cmd | ed792bb16286d84c |

### 设备特定解释与修复

1. 源码不是独立驱动，依赖外部 hprf_driver/hprfIOC及环境文件。先按来源恢复候选源码并构建，再宣称支持实物。

2. 替换表给出0.5 MHz..10 MHz和幅值0.050..10.0的源码边界。须确认幅值单位Vpp、Vrms或其他，以及发生器按50欧或高阻负载定义。

3. 若干波形/调制/突发记录使用需由驱动解释的asyn掩码形式，应按恢复的驱动核实链接，不套用通用SCPI模板。

4. 测试初始输出OFF、身份查询、有限频率/幅值请求、调制/突发枚举、关闭、延迟回复及重启；初始化不能自动复位或使能RF。

### 已就绪、缺少或恢复的内容

原始源：1/1份完整替换文件已展开，0份仍阻塞。宏展开不等于数据库/驱动/实物验证。

只读恢复模板候选：1/1份完整替换文件已展开，0份仍阻塞。宏展开不等于数据库/驱动/实物验证。

采用恢复模板及锁定正式asynRecord的新候选：1/1份完整文件宏展开PASS。完整候选集22/22份通过，产生2788条记录定义。这不替代历史19/22凭据，也不证明已安装驱动版本。

断连配置：`integration/profiles/spigrf.json` — `PASS`, 22个未来契约名；断连时读写操作明确拒绝I/O。原生驱动：BLOCKED；实物：未核实。

本族清单发现2条未解决加载声明（2个唯一目标）及0项解析发现。外部Base/模块路径属于前提，缺少本地模板或启动文件需恢复或独立编写替代。

| 原始未解决目标 |
|---|
| \<LEGACY_PATH\>/hprf_driver.dbd |
| envPaths-linux |

恢复审查找到19个全局模板候选和5个HPRF源码/补丁候选。所选19个全局模板与比较的同级树一致；这是有限文件比较，不是全树身份或已安装版本保证。

恢复的驱动源含型号分支：33120A, 33210A, 33220A, 33250A, 33520B. 这些是代码分支，不是已确认拥有的发生器；本源审查未编译或加载此候选。

修复后重新检查凭据，不得用笼统通过替代阻塞结果；恢复模板可能不同于历史安装版本。

[SOURCE_MACRO_CHECK](<../../integration/evidence/SOURCE_MACRO_CHECK.json>) · [SOURCE_MACRO_RECOVERY_CHECK](<../../integration/evidence/SOURCE_MACRO_RECOVERY_CHECK.json>) · [PINNED_ASYN_CHECK](<../../integration/evidence/SOURCE_PINNED_ASYN_CHECK.json>) · [SERVER_PREFLIGHT](<../../integration/evidence/SERVER_PREFLIGHT.json>)

### 设备身份和连接图

确认发生器型号/固件、VXI-11或网关支持、输出阻抗、安全模拟端接及测量探头。驱动型号代码不能替代实物铭牌。

下图为逻辑接口路径，不是已批准实物接线；连接前填写准确型号/版本、供电、端子、公共端/屏蔽、方向和核实人。

```text
CA client -> hprf IOC -> asyn/VXI-11 -> local RF emulator
                                    -> approved generator -> rated dummy load
```

| 接口 | 连接 | 验证 |
|---|---|---|
| 网络/GPIB | 唯一所有者至准确发生器/网关 | 确认VXI-11/GPIB能力和地址 |
| RF输出 | 额定模拟端接 | 确认阻抗、幅值定义及探头量程 |
| 触发/参考 | 仅经核实兼容端口 | 确认电平、极性、时序；CA标量不证明时序 |
| 供电/互锁 | 厂商批准供电/互锁 | 首测不连接放大器或离子阱 |

可编辑记录：[CONNECTION_WORKSHEET.csv](<../../integration/reference/CONNECTION_WORKSHEET.csv>). 不从名称推断端子编号或电源轨。

### 协议与地址约定

本族没有Modbus映射。应按上文型号特定字节、VISA或RF约定；缺少所需过程映像时按真实节点建立。记录请求、完整回复、超时、报文/状态、单位换算和通道所有权。

### 从零开始构建与离线检查

在版本目录运行。下列命令使用已安装正式EPICS `msi` 宏展开器，不启动IOC或执行启动文件。原始展开内容保留私有，生成摘要已脱敏。

```sh
cd /Volumes/PSSD/codex/epics/releases/2026-10-25.1
../../runtime/py312/bin/python -B integration/tools/check_sources.py
../../runtime/py312/bin/python -B integration/tools/check_with_asyn_template.py
../../runtime/py312/bin/python -B integration/tools/preflight_servers.py
```

预期：第一项保留原始/恢复的展开及阻塞数量；锁定asyn候选22/22份宏文件通过；预检12个断连契约通过且必须拒绝读写。这些均不代表全部设备PASS。查看本族行，不能转移其他族通过证据；原始源不变。

1. 阅读未来安装指南，确认准确Base/asyn/modbus/StreamDevice或Python依赖链及架构。

2. 在本项目新建禁用配置，替换训练命名空间、本地夹具端点和明确有限超时，删除生产路径、启动数值及自动输出恢复。

3. 按恢复凭据解决原始缺模板，检查源哈希、宏名、列数及有效展开数据库，仅在新工作副本中修复。

4. 仅用所需驱动构建最小IOC，列出注册命令并加载只读数据库；未知命令/字段或未解决宏均为失败。

5. 连接本族本地假传输，执行上文正常与故障夹具，记录CA值、来源时间戳、质量、请求ID、确认ID及独立已知夹具值。

6. 上述检查后才创建型号特定实物调试配置；接线表及测量验收完成前实物输出保持禁用。

### 实物调试验收

下表是验收要求，不是已完成结果。运行前按真实设备规格确定数值容差和安全状态期限。

| 案例 | 所需观察 | 实物状态 |
|---|---|---|
| 身份和接线 | 型号/版本/序列号、端子顺序、固件、电源/极性、电缆图、量程、隔离及核实人 | 未核实 |
| 只读已知输入 | 至少3个已知夹具点，比较原始/工程值及批准容差 | 未运行 |
| 无效/过期/断连 | 质量无效，禁止依赖的新输出请求，不得缓存GOOD许可 | 未运行 |
| 显式低能输出 | 仅操作使能后执行，独立测量真实输出含钳位/限制 | 未运行 |
| STOP/取消/超时 | 有限停止、命令队列清空、实测非活动态，明确报告未确认停止 | 未运行 |
| 重连/重启/重开 | 不自动使能、运动、脉冲或带能重放；结果只读重开 | 未运行 |
| 记录/回退 | 配置/源哈希、时间戳、采样/命令日志、独立参考、容差、操作人/日期及旧正常配置 | 未运行 |

### 排障及完成边界

未知IOC命令：检查可执行程序DBD/注册函数/库版本，模板不能生成缺少的驱动。缺少模板：查看源/依赖清单及恢复候选凭据。数值错误：先比较原始字节/寄存器、状态、比例和独立参考，再修改校准。反复超时：停止写入，检查实物传输设置及过期状态，不自动重复上一输出。

本指南完成表示该族有可追溯集成规范及检查路径，不表示实物支持已完成。保留失败运行、旧正常版本和准确配置。

### 来源与更新记录

Manual ID: `server-spigrf`. 完整输入和SHA-256见集成手册目录；源码、依赖或证据变化后重新生成。

[Integration catalogue](<../../integration/MANUAL_CATALOGUE.json>) · [Source audit](<../../integration/SERVER_SOURCE_INVENTORY.json>)

## 58. RBD 微微安计 CA 服务及独立未确认的 VISA 特斯拉计探测脚本 {#manual-server-teslameter}

Manual edition 2026-10-25.1. 本版为源审查后的未来集成指南。实际隔离测试、导出页面审查和实物调试属于不同证据类别。

### 此集成用于什么

将RBD式微微安计CA桥与另一个未完成VISA特斯拉计探测脚本分开。

目标命名空间为 `TRAIN:SIM:LEGACY:TESLAMETER:`. 替换命名空间用于未来夹具，不表示该族IOC已实现。

### 先获得一个有用结果

使用本版本 `Start_Lab_Studio.command` 打开模拟器，运行相关电源/真空/温度项目并打开保存报告，再运行下方静态/宏检查。在实物适配器受关卡限制时，先得到可重复学习结果。

[从零开始EPICS安装](<future-installation_ZH.md>) · [设备及供应商指南](<purchasing_ZH.md>)

### 入口文件和依赖

| 项目 | 源码观察值 |
|---|---|
| 文件 | 3 |
| 直接记录定义 | 0 |
| 含历史版本的替换行 | 0 |
| 接口 | RS232 VISA ASRL, separate TCPIP VISA candidate |
| 所需依赖 | Python; pcaspy; numpy; PyVISA; working VISA backend |
| 当前实物证据 | 未进行 |

本族没有IOC启动文件；Python桥入口或替换定义仍需显式配置适配器。

### 完整本地源文件列表

路径相对于指定epics-servers-main源目录。完整哈希见清单，以下短前缀便于比对。源许可证尚未确认，本指南不分发原始旧源码。

| 文件 | SHA-256 前缀 |
|---|---|
| teslameter/pcaspy_picoammeter.py | 93e8f681b6c078a6 |
| teslameter/picoammeter.py | 7a4dcc05d00cc245 |
| teslameter/teslaing.py | 7a46155200aca17f |

### 设备特定解释与修复

1. picoammeter.py在导入时创建VISA ResourceManager，构造时打开串口并改变滤波/量程/间隔；teslaing.py在导入时打开网络资源。只作文字检查。

2. 电流解析假定逗号分隔及已知单位前缀。测试空/短/错误行、未知单位、纯A、负数和过量程，不能发布貌似合理的旧电流。

3. 桥仅声明Current和Filter，却映射额外Range/Interval设置器；需修复写返回/错误处理、队列增长及关闭。循环运行不等于设备验收。

4. 先用假VISA对象。57600波特率/CRLF须按准确设备核实，再测试只读身份、电流换算、有界队列、故障告警、关闭/STOP及重开不写配置。

### 已就绪、缺少或恢复的内容

原始源：没有适用的替换文件展开。

只读恢复模板候选：没有适用的替换文件展开。

断连配置：`integration/profiles/teslameter.json` — `PASS`, 2个未来契约名；断连时读写操作明确拒绝I/O。原生驱动：BLOCKED；实物：未核实。

本族清单发现0条未解决加载声明（0个唯一目标）及0项解析发现。外部Base/模块路径属于前提，缺少本地模板或启动文件需恢复或独立编写替代。

恢复审查找到19个全局模板候选和5个HPRF源码/补丁候选。所选19个全局模板与比较的同级树一致；这是有限文件比较，不是全树身份或已安装版本保证。

声明的初始Current=0.001A是占位值，不是测量样本；完整有效仪器回复前应发布无效/尚未采样。

修复后重新检查凭据，不得用笼统通过替代阻塞结果；恢复模板可能不同于历史安装版本。

[SOURCE_MACRO_CHECK](<../../integration/evidence/SOURCE_MACRO_CHECK.json>) · [SOURCE_MACRO_RECOVERY_CHECK](<../../integration/evidence/SOURCE_MACRO_RECOVERY_CHECK.json>) · [PINNED_ASYN_CHECK](<../../integration/evidence/SOURCE_PINNED_ASYN_CHECK.json>) · [SERVER_PREFLIGHT](<../../integration/evidence/SERVER_PREFLIGHT.json>)

### 设备身份和连接图

确认真实微微安计、量程、串口/电缆、VISA后端及有保护的低电流参考源。特斯拉计型号未核实，不能按文件名购买磁场探头。

下图为逻辑接口路径，不是已批准实物接线；连接前填写准确型号/版本、供电、端子、公共端/屏蔽、方向和核实人。

```text
CA client -> serialized picoammeter service -> fake VISA/RS232 resource
                                           -> identified picoammeter -> current fixture
Separate future service -> identified teslameter/probe (not implemented)
```

| 接口 | 连接 | 验证 |
|---|---|---|
| 串口 | 准确微微安计至隔离适配器 | 确认连接器、波特率及命令协议 |
| 电流输入 | 有保护参考源 | 确认输入合规/过载，不连接高压 |
| VISA后端 | 先用配置的假资源 | 禁止导入时发现/打开资源 |
| 特斯拉计 | 另行确认探头/仪器 | 未确定等同型号 |

可编辑记录：[CONNECTION_WORKSHEET.csv](<../../integration/reference/CONNECTION_WORKSHEET.csv>). 不从名称推断端子编号或电源轨。

### 协议与地址约定

本族没有Modbus映射。应按上文型号特定字节、VISA或RF约定；缺少所需过程映像时按真实节点建立。记录请求、完整回复、超时、报文/状态、单位换算和通道所有权。

### 从零开始构建与离线检查

在版本目录运行。下列命令使用已安装正式EPICS `msi` 宏展开器，不启动IOC或执行启动文件。原始展开内容保留私有，生成摘要已脱敏。

```sh
cd /Volumes/PSSD/codex/epics/releases/2026-10-25.1
../../runtime/py312/bin/python -B integration/tools/check_sources.py
../../runtime/py312/bin/python -B integration/tools/check_with_asyn_template.py
../../runtime/py312/bin/python -B integration/tools/preflight_servers.py
```

预期：第一项保留原始/恢复的展开及阻塞数量；锁定asyn候选22/22份宏文件通过；预检12个断连契约通过且必须拒绝读写。这些均不代表全部设备PASS。查看本族行，不能转移其他族通过证据；原始源不变。

1. 阅读未来安装指南，确认准确Base/asyn/modbus/StreamDevice或Python依赖链及架构。

2. 在本项目新建禁用配置，替换训练命名空间、本地夹具端点和明确有限超时，删除生产路径、启动数值及自动输出恢复。

3. 按恢复凭据解决原始缺模板，检查源哈希、宏名、列数及有效展开数据库，仅在新工作副本中修复。

4. 仅用所需驱动构建最小IOC，列出注册命令并加载只读数据库；未知命令/字段或未解决宏均为失败。

5. 连接本族本地假传输，执行上文正常与故障夹具，记录CA值、来源时间戳、质量、请求ID、确认ID及独立已知夹具值。

6. 上述检查后才创建型号特定实物调试配置；接线表及测量验收完成前实物输出保持禁用。

### 实物调试验收

下表是验收要求，不是已完成结果。运行前按真实设备规格确定数值容差和安全状态期限。

| 案例 | 所需观察 | 实物状态 |
|---|---|---|
| 身份和接线 | 型号/版本/序列号、端子顺序、固件、电源/极性、电缆图、量程、隔离及核实人 | 未核实 |
| 只读已知输入 | 至少3个已知夹具点，比较原始/工程值及批准容差 | 未运行 |
| 无效/过期/断连 | 质量无效，禁止依赖的新输出请求，不得缓存GOOD许可 | 未运行 |
| 显式低能输出 | 仅操作使能后执行，独立测量真实输出含钳位/限制 | 未运行 |
| STOP/取消/超时 | 有限停止、命令队列清空、实测非活动态，明确报告未确认停止 | 未运行 |
| 重连/重启/重开 | 不自动使能、运动、脉冲或带能重放；结果只读重开 | 未运行 |
| 记录/回退 | 配置/源哈希、时间戳、采样/命令日志、独立参考、容差、操作人/日期及旧正常配置 | 未运行 |

### 排障及完成边界

未知IOC命令：检查可执行程序DBD/注册函数/库版本，模板不能生成缺少的驱动。缺少模板：查看源/依赖清单及恢复候选凭据。数值错误：先比较原始字节/寄存器、状态、比例和独立参考，再修改校准。反复超时：停止写入，检查实物传输设置及过期状态，不自动重复上一输出。

本指南完成表示该族有可追溯集成规范及检查路径，不表示实物支持已完成。保留失败运行、旧正常版本和准确配置。

### 来源与更新记录

Manual ID: `server-teslameter`. 完整输入和SHA-256见集成手册目录；源码、依赖或证据变化后重新生成。

[Integration catalogue](<../../integration/MANUAL_CATALOGUE.json>) · [Source audit](<../../integration/SERVER_SOURCE_INVENTORY.json>)

## 59. 通过外部 hprf 驱动和 VXI-11/GPIB 控制离子阱 RF 发生器 {#manual-server-traprf}

Manual edition 2026-10-25.1. 本版为源审查后的未来集成指南。实际隔离测试、导出页面审查和实物调试属于不同证据类别。

### 此集成用于什么

通过外部 hprf 实现协调离子阱 RF 发生器通道、调制及突发参数。

目标命名空间为 `TRAIN:SIM:LEGACY:TRAPRF:`. 替换命名空间用于未来夹具，不表示该族IOC已实现。

### 先获得一个有用结果

使用本版本 `Start_Lab_Studio.command` 打开模拟器，运行相关电源/真空/温度项目并打开保存报告，再运行下方静态/宏检查。在实物适配器受关卡限制时，先得到可重复学习结果。

[从零开始EPICS安装](<future-installation_ZH.md>) · [设备及供应商指南](<purchasing_ZH.md>)

### 入口文件和依赖

| 项目 | 源码观察值 |
|---|---|
| 文件 | 10 |
| 直接记录定义 | 96 |
| 含历史版本的替换行 | 17 |
| 接口 | VXI-11 Ethernet/GPIB |
| 所需依赖 | EPICS Base; asyn; vxi11; external hprf_driver/hprfIOC; ACE runtime in legacy launcher |
| 当前实物证据 | 未进行 |

只作文字检查，勿执行下列入口：

- `traprf/bak/st.cmd`
- `traprf/st.cmd`

### 完整本地源文件列表

路径相对于指定epics-servers-main源目录。完整哈希见清单，以下短前缀便于比对。源许可证尚未确认，本指南不分发原始旧源码。

| 文件 | SHA-256 前缀 |
|---|---|
| traprf/bak/hprf.template | 8d23314460c89940 |
| traprf/bak/rf.substitutions | 06afde96298cb20d |
| traprf/bak/st.cmd | ead2d3d6b5357eb8 |
| traprf/envPaths-linux | 0886120db9b8930d |
| traprf/hprf.template | 5d130be0f16f02ca |
| traprf/hprf_2ch.template | 3af73fe8e569f7be |
| traprf/hprf_setModAfterFreqChange.template | 47c2a9bee9b516d8 |
| traprf/rf.substitutions | 20fd1a5bd113c5a0 |
| traprf/run-qad.sh | 609e39ef02ab4e28 |
| traprf/st.cmd | 5587b7a864303cde |

### 设备特定解释与修复

1. 明确选用当前st.cmd及其模板；bak/st.cmd和旧模板只保留为历史。不能同时启动造成重复通道。

2. 双通道模板及改频后设置调制模板包含顺序假设；验证改频不会隐式改变调制，也不会在确认前启动突发。

3. 旧run-qad.sh带外部运行时依赖，并非便携启动器。为目标架构构建恢复的驱动，记录注册函数/API兼容性。

4. 逐通道测试身份、幅值/频率/相位限值、触发/突发停止、通道寻址、长操作超时、局部失败和重启禁用RF。两个CA标量不能证明实际相位相干。

### 已就绪、缺少或恢复的内容

原始源：2/2份完整替换文件已展开，0份仍阻塞。宏展开不等于数据库/驱动/实物验证。

只读恢复模板候选：2/2份完整替换文件已展开，0份仍阻塞。宏展开不等于数据库/驱动/实物验证。

采用恢复模板及锁定正式asynRecord的新候选：2/2份完整文件宏展开PASS。完整候选集22/22份通过，产生2788条记录定义。这不替代历史19/22凭据，也不证明已安装驱动版本。

断连配置：`integration/profiles/traprf.json` — `PASS`, 96个未来契约名；断连时读写操作明确拒绝I/O。原生驱动：BLOCKED；实物：未核实。

本族清单发现3条未解决加载声明（3个唯一目标）及0项解析发现。外部Base/模块路径属于前提，缺少本地模板或启动文件需恢复或独立编写替代。

| 原始未解决目标 |
|---|
| /usr/lib/epics/dbd/hprf_driver.dbd |
| \<LEGACY_PATH\>/hprf_driver.dbd |
| envPaths-linux |

恢复审查找到19个全局模板候选和5个HPRF源码/补丁候选。所选19个全局模板与比较的同级树一致；这是有限文件比较，不是全树身份或已安装版本保证。

恢复的驱动源含型号分支：33120A, 33210A, 33220A, 33250A, 33520B. 这些是代码分支，不是已确认拥有的发生器；本源审查未编译或加载此候选。

修复后重新检查凭据，不得用笼统通过替代阻塞结果；恢复模板可能不同于历史安装版本。

[SOURCE_MACRO_CHECK](<../../integration/evidence/SOURCE_MACRO_CHECK.json>) · [SOURCE_MACRO_RECOVERY_CHECK](<../../integration/evidence/SOURCE_MACRO_RECOVERY_CHECK.json>) · [PINNED_ASYN_CHECK](<../../integration/evidence/SOURCE_PINNED_ASYN_CHECK.json>) · [SERVER_PREFLIGHT](<../../integration/evidence/SERVER_PREFLIGHT.json>)

### 设备身份和连接图

确认每台RF发生器、通道数、相位参考/触发线、VXI-11/GPIB网关及额定测量负载。备份目录是历史版本，不是额外获批仪器。

下图为逻辑接口路径，不是已批准实物接线；连接前填写准确型号/版本、供电、端子、公共端/屏蔽、方向和核实人。

```text
CA client -> one RF IOC/connection owner -> asyn VXI-11/GPIB
                                        -> generator channel1/2 -> dummy loads
```

| 接口 | 连接 | 验证 |
|---|---|---|
| 网络/GPIB | 唯一所有者至准确发生器/网关 | 确认VXI-11/GPIB能力和地址 |
| RF输出 | 额定模拟端接 | 确认阻抗、幅值定义及探头量程 |
| 触发/参考 | 仅经核实兼容端口 | 确认电平、极性、时序；CA标量不证明时序 |
| 供电/互锁 | 厂商批准供电/互锁 | 首测不连接放大器或离子阱 |

可编辑记录：[CONNECTION_WORKSHEET.csv](<../../integration/reference/CONNECTION_WORKSHEET.csv>). 不从名称推断端子编号或电源轨。

### 协议与地址约定

本族没有Modbus映射。应按上文型号特定字节、VISA或RF约定；缺少所需过程映像时按真实节点建立。记录请求、完整回复、超时、报文/状态、单位换算和通道所有权。

### 从零开始构建与离线检查

在版本目录运行。下列命令使用已安装正式EPICS `msi` 宏展开器，不启动IOC或执行启动文件。原始展开内容保留私有，生成摘要已脱敏。

```sh
cd /Volumes/PSSD/codex/epics/releases/2026-10-25.1
../../runtime/py312/bin/python -B integration/tools/check_sources.py
../../runtime/py312/bin/python -B integration/tools/check_with_asyn_template.py
../../runtime/py312/bin/python -B integration/tools/preflight_servers.py
```

预期：第一项保留原始/恢复的展开及阻塞数量；锁定asyn候选22/22份宏文件通过；预检12个断连契约通过且必须拒绝读写。这些均不代表全部设备PASS。查看本族行，不能转移其他族通过证据；原始源不变。

1. 阅读未来安装指南，确认准确Base/asyn/modbus/StreamDevice或Python依赖链及架构。

2. 在本项目新建禁用配置，替换训练命名空间、本地夹具端点和明确有限超时，删除生产路径、启动数值及自动输出恢复。

3. 按恢复凭据解决原始缺模板，检查源哈希、宏名、列数及有效展开数据库，仅在新工作副本中修复。

4. 仅用所需驱动构建最小IOC，列出注册命令并加载只读数据库；未知命令/字段或未解决宏均为失败。

5. 连接本族本地假传输，执行上文正常与故障夹具，记录CA值、来源时间戳、质量、请求ID、确认ID及独立已知夹具值。

6. 上述检查后才创建型号特定实物调试配置；接线表及测量验收完成前实物输出保持禁用。

### 实物调试验收

下表是验收要求，不是已完成结果。运行前按真实设备规格确定数值容差和安全状态期限。

| 案例 | 所需观察 | 实物状态 |
|---|---|---|
| 身份和接线 | 型号/版本/序列号、端子顺序、固件、电源/极性、电缆图、量程、隔离及核实人 | 未核实 |
| 只读已知输入 | 至少3个已知夹具点，比较原始/工程值及批准容差 | 未运行 |
| 无效/过期/断连 | 质量无效，禁止依赖的新输出请求，不得缓存GOOD许可 | 未运行 |
| 显式低能输出 | 仅操作使能后执行，独立测量真实输出含钳位/限制 | 未运行 |
| STOP/取消/超时 | 有限停止、命令队列清空、实测非活动态，明确报告未确认停止 | 未运行 |
| 重连/重启/重开 | 不自动使能、运动、脉冲或带能重放；结果只读重开 | 未运行 |
| 记录/回退 | 配置/源哈希、时间戳、采样/命令日志、独立参考、容差、操作人/日期及旧正常配置 | 未运行 |

### 排障及完成边界

未知IOC命令：检查可执行程序DBD/注册函数/库版本，模板不能生成缺少的驱动。缺少模板：查看源/依赖清单及恢复候选凭据。数值错误：先比较原始字节/寄存器、状态、比例和独立参考，再修改校准。反复超时：停止写入，检查实物传输设置及过期状态，不自动重复上一输出。

本指南完成表示该族有可追溯集成规范及检查路径，不表示实物支持已完成。保留失败运行、旧正常版本和准确配置。

### 来源与更新记录

Manual ID: `server-traprf`. 完整输入和SHA-256见集成手册目录；源码、依赖或证据变化后重新生成。

[Integration catalogue](<../../integration/MANUAL_CATALOGUE.json>) · [Source audit](<../../integration/SERVER_SOURCE_INVENTORY.json>)

## 60. 共线束线模拟电源/压力及双向偏转聚焦 CA 桥接 {#manual-server-wago_collinear}

Manual edition 2026-10-25.1. 本版为源审查后的未来集成指南。实际隔离测试、导出页面审查和实物调试属于不同证据类别。

### 此集成用于什么

复用共线束线模拟控制和压力定义，同时隔离双向偏转/聚焦CA桥。

目标命名空间为 `TRAIN:SIM:LEGACY:WAGO_COLLINEAR:`. 替换命名空间用于未来夹具，不表示该族IOC已实现。

### 先获得一个有用结果

使用本版本 `Start_Lab_Studio.command` 打开模拟器，运行相关电源/真空/温度项目并打开保存报告，再运行下方静态/宏检查。在实物适配器受关卡限制时，先得到可重复学习结果。

[从零开始EPICS安装](<future-installation_ZH.md>) · [设备及供应商指南](<purchasing_ZH.md>)

### 入口文件和依赖

| 项目 | 源码观察值 |
|---|---|
| 文件 | 10 |
| 直接记录定义 | 10 |
| 含历史版本的替换行 | 13 |
| 接口 | Modbus TCP + Channel Access |
| 所需依赖 | EPICS Base; asyn; modbus; global_wago_templates; pcaspy; CaChannel; epicsPV |
| 当前实物证据 | 未进行 |

只作文字检查，勿执行下列入口：

- `wago_collinear/st_collinear.cmd`
- `wago_collinear/st_collinear_calc_pressures.cmd`

### 完整本地源文件列表

路径相对于指定epics-servers-main源目录。完整哈希见清单，以下短前缀便于比对。源许可证尚未确认，本指南不分发原始旧源码。

| 文件 | SHA-256 前缀 |
|---|---|
| wago_collinear/adel-values.txt | d3fa218af6b3c3f2 |
| wago_collinear/calc.db | 52981323b286f96e |
| wago_collinear/laser.substitutions | e2e1d4f59116cc63 |
| wago_collinear/local_templates/ai_smooth.template | 84d8c7c604aaee5a |
| wago_collinear/local_templates/valve_interlock.template | a99d1e31614f15c0 |
| wago_collinear/st_collinear.cmd | 5fc4b74698e2b362 |
| wago_collinear/st_collinear_calc_pressures.cmd | b4fad717fd6e24ed |
| wago_collinear/steer_focus/steer_focus_EPICS_functionality.py | 27ff69601616e654 |
| wago_collinear/steer_focus/steer_focus_EPICS_server.py | 15754928b5a10695 |
| wago_collinear/steer_focus/steer_focus_definitions.py | c27b782853d4fba0 |

### 设备特定解释与修复

1. 启动源读取14个AI字，另一设备族却对同一旧逻辑节点读取18个。需核实所有权与真实过程映像，不能直接选较大长度。

2. 压力换算先独立只读；检查规管传递函数、原始电压及有效状态后再使用。calc.db重复HSV字段应明确修复。

3. 偏转/聚焦桥会写下游CA通道，导入或启动可能改变其他IOC。新代码须用替换PV、有限事务和每个实物输出唯一所有者。

4. 用对称/非对称电极夹具测试正逆变换、饱和、无效/过期输入、单通道写失败及STOP；显示逻辑请求和每个物理通道确认值。

### 已就绪、缺少或恢复的内容

原始源：0/1份完整替换文件已展开，1份仍阻塞。宏展开不等于数据库/驱动/实物验证。

只读恢复模板候选：1/1份完整替换文件已展开，0份仍阻塞。宏展开不等于数据库/驱动/实物验证。

采用恢复模板及锁定正式asynRecord的新候选：1/1份完整文件宏展开PASS。完整候选集22/22份通过，产生2788条记录定义。这不替代历史19/22凭据，也不证明已安装驱动版本。

断连配置：`integration/profiles/wago_collinear.json` — `PASS`, 15个未来契约名；断连时读写操作明确拒绝I/O。原生驱动：BLOCKED；实物：未核实。

本族清单发现3条未解决加载声明（3个唯一目标）及2项解析发现。外部Base/模块路径属于前提，缺少本地模板或启动文件需恢复或独立编写替代。

| 原始未解决目标 |
|---|
| $(EPICS_BASE)/dbd/modbusApp.dbd |
| ../global_wago_templates/WAGO_analog_IO.template |
| \<LEGACY_PATH\>/modbus.dbd |

| 发现 | 源/行 | 细节 |
|---|---|---|
| duplicate_record_fields | wago_collinear/calc.db:18 | HSV |
| duplicate_record_fields | wago_collinear/calc.db:44 | HSV |

恢复审查找到19个全局模板候选和5个HPRF源码/补丁候选。所选19个全局模板与比较的同级树一致；这是有限文件比较，不是全树身份或已安装版本保证。

源码变换计算例：采用正向继电器约定，p1=6 V、p2=4 V、line=0 V，则POWER=p1+p2=10 V，ASYM=p1-p2-2*line=2 V。此POWER是电压坐标，不是瓦特，反变换得到6V/4V。离线测试公式，不能按此例连接电极。

修复后重新检查凭据，不得用笼统通过替代阻塞结果；恢复模板可能不同于历史安装版本。

[SOURCE_MACRO_CHECK](<../../integration/evidence/SOURCE_MACRO_CHECK.json>) · [SOURCE_MACRO_RECOVERY_CHECK](<../../integration/evidence/SOURCE_MACRO_RECOVERY_CHECK.json>) · [PINNED_ASYN_CHECK](<../../integration/evidence/SOURCE_PINNED_ASYN_CHECK.json>) · [SERVER_PREFLIGHT](<../../integration/evidence/SERVER_PREFLIGHT.json>)

### 设备身份和连接图

准确WAGO头站与电压AI/AO端子顺序；兼容电源编程/监测接口；独立电压表。偏转/聚焦逻辑变换需核实电极极性及范围。

下图为逻辑接口路径，不是已批准实物接线；连接前填写准确型号/版本、供电、端子、公共端/屏蔽、方向和核实人。

```text
CA client -> isolated IOC -> serialized Modbus TCP owner
                          -> exact WAGO head -> ordered I/O + field feeds + end
                          -> low-energy fixture / independent measured feedback
```

| 接口 | 连接 | 验证 |
|---|---|---|
| 以太网 | IOC至准确WAGO头站 | 唯一所有者、隔离测试端口、不使用旧端点 |
| 系统/现场电源 | 已核实电源域及熔断器 | 计算系统/现场/线圈电流及触点连续性 |
| AI/DI | 已知电压/电流/开关夹具 | 准确端子范围、公共端/屏蔽、极性和状态 |
| AO/DO | 首次仅DMM/模拟负载 | 额定负载、抑制、禁用启动和停止状态 |
| 独立反馈 | 分开的测量监测/限位 | 不可把请求/寄存器回显称实物状态 |

可编辑记录：[CONNECTION_WORKSHEET.csv](<../../integration/reference/CONNECTION_WORKSHEET.csv>). 不从名称推断端子编号或电源轨。

### 观察到的Modbus映射，不是已批准映射

FC/起始/长度为源码字面声明。起始是驱动地址，不是40001显示编号；位功能长度按位，寄存器功能按16位字。数字类型0须按所选modbus版本解释；轮询AO映像回显不是独立实物反馈。

| 源/行 | 逻辑端口 | FC / start / n | 类型/轮询ms | 版本 |
|---|---|---|---|---|
| st_collinear.cmd:36 | Laser_AI | FC4 / 0 / 14 | 0 / 100 | 源 |
| st_collinear.cmd:38 | Laser_AO | FC6 / 0 / 12 | 0 / 1 | 源 |

核实准确模块顺序、可选状态/控制字节、符号、位/字顺序、比例、看门狗和上电行为。表中任何行均不批准实物写入。

### 从零开始构建与离线检查

在版本目录运行。下列命令使用已安装正式EPICS `msi` 宏展开器，不启动IOC或执行启动文件。原始展开内容保留私有，生成摘要已脱敏。

```sh
cd /Volumes/PSSD/codex/epics/releases/2026-10-25.1
../../runtime/py312/bin/python -B integration/tools/check_sources.py
../../runtime/py312/bin/python -B integration/tools/check_with_asyn_template.py
../../runtime/py312/bin/python -B integration/tools/preflight_servers.py
```

预期：第一项保留原始/恢复的展开及阻塞数量；锁定asyn候选22/22份宏文件通过；预检12个断连契约通过且必须拒绝读写。这些均不代表全部设备PASS。查看本族行，不能转移其他族通过证据；原始源不变。

1. 阅读未来安装指南，确认准确Base/asyn/modbus/StreamDevice或Python依赖链及架构。

2. 在本项目新建禁用配置，替换训练命名空间、本地夹具端点和明确有限超时，删除生产路径、启动数值及自动输出恢复。

3. 按恢复凭据解决原始缺模板，检查源哈希、宏名、列数及有效展开数据库，仅在新工作副本中修复。

4. 仅用所需驱动构建最小IOC，列出注册命令并加载只读数据库；未知命令/字段或未解决宏均为失败。

5. 连接本族本地假传输，执行上文正常与故障夹具，记录CA值、来源时间戳、质量、请求ID、确认ID及独立已知夹具值。

6. 上述检查后才创建型号特定实物调试配置；接线表及测量验收完成前实物输出保持禁用。

### 实物调试验收

下表是验收要求，不是已完成结果。运行前按真实设备规格确定数值容差和安全状态期限。

| 案例 | 所需观察 | 实物状态 |
|---|---|---|
| 身份和接线 | 型号/版本/序列号、端子顺序、固件、电源/极性、电缆图、量程、隔离及核实人 | 未核实 |
| 只读已知输入 | 至少3个已知夹具点，比较原始/工程值及批准容差 | 未运行 |
| 无效/过期/断连 | 质量无效，禁止依赖的新输出请求，不得缓存GOOD许可 | 未运行 |
| 显式低能输出 | 仅操作使能后执行，独立测量真实输出含钳位/限制 | 未运行 |
| STOP/取消/超时 | 有限停止、命令队列清空、实测非活动态，明确报告未确认停止 | 未运行 |
| 重连/重启/重开 | 不自动使能、运动、脉冲或带能重放；结果只读重开 | 未运行 |
| 记录/回退 | 配置/源哈希、时间戳、采样/命令日志、独立参考、容差、操作人/日期及旧正常配置 | 未运行 |

### 排障及完成边界

未知IOC命令：检查可执行程序DBD/注册函数/库版本，模板不能生成缺少的驱动。缺少模板：查看源/依赖清单及恢复候选凭据。数值错误：先比较原始字节/寄存器、状态、比例和独立参考，再修改校准。反复超时：停止写入，检查实物传输设置及过期状态，不自动重复上一输出。

本指南完成表示该族有可追溯集成规范及检查路径，不表示实物支持已完成。保留失败运行、旧正常版本和准确配置。

### 来源与更新记录

Manual ID: `server-wago_collinear`. 完整输入和SHA-256见集成手册目录；源码、依赖或证据变化后重新生成。

[Integration catalogue](<../../integration/MANUAL_CATALOGUE.json>) · [Source audit](<../../integration/SERVER_SOURCE_INVENTORY.json>)

## 61. 接地锤、门禁和高压请求/联锁逻辑 {#manual-server-wago_collinear_hammer}

Manual edition 2026-10-25.1. 本版为源审查后的未来集成指南。实际隔离测试、导出页面审查和实物调试属于不同证据类别。

### 此集成用于什么

仅用模拟开关学习接地锤、门和高压请求/许可逻辑。

目标命名空间为 `TRAIN:SIM:LEGACY:WAGO_COLLINEAR_HAMMER:`. 替换命名空间用于未来夹具，不表示该族IOC已实现。

### 先获得一个有用结果

使用本版本 `Start_Lab_Studio.command` 打开模拟器，运行相关电源/真空/温度项目并打开保存报告，再运行下方静态/宏检查。在实物适配器受关卡限制时，先得到可重复学习结果。

[从零开始EPICS安装](<future-installation_ZH.md>) · [设备及供应商指南](<purchasing_ZH.md>)

### 入口文件和依赖

| 项目 | 源码观察值 |
|---|---|
| 文件 | 4 |
| 直接记录定义 | 12 |
| 含历史版本的替换行 | 12 |
| 接口 | Modbus TCP |
| 所需依赖 | EPICS Base; asyn; modbus; global_wago_templates |
| 当前实物证据 | 未进行 |

只作文字检查，勿执行下列入口：

- `wago_collinear_hammer/st_wago_collinear_hammer.cmd`

### 完整本地源文件列表

路径相对于指定epics-servers-main源目录。完整哈希见清单，以下短前缀便于比对。源许可证尚未确认，本指南不分发原始旧源码。

| 文件 | SHA-256 前缀 |
|---|---|
| wago_collinear_hammer/collinear_hammer.db | cf82d2d4e6f204c4 |
| wago_collinear_hammer/collinear_hammer.substitutions | 4293bbc1ed3a6187 |
| wago_collinear_hammer/st_wago_collinear_hammer.cmd | 90b96d6f89a5e281 |
| wago_collinear_hammer/wago_DO_control_with_interlocks.template | 7b7b99d7f9fd9591 |

### 设备特定解释与修复

1. 源码用门、接地锤和急停状态计算高压许可，并计算独立锤/门许可。布尔真值表不能证明实际安全状态及传感器极性。

2. 部分输出用HIGH脉冲；HIGH是定时回零，不是开关消抖。核实执行器需要脉冲、锁存命令还是持续供电。

3. 首次夹具覆盖矛盾的锤上/下限位、断线、急停、过期限位及节点断连；未知状态一律禁止新请求。

4. 首次测试断开所有机械/高压输出。STOP取消请求；重启、快照恢复或重连不得动作接地锤或使能高压。

### 已就绪、缺少或恢复的内容

原始源：0/1份完整替换文件已展开，1份仍阻塞。宏展开不等于数据库/驱动/实物验证。

只读恢复模板候选：1/1份完整替换文件已展开，0份仍阻塞。宏展开不等于数据库/驱动/实物验证。

采用恢复模板及锁定正式asynRecord的新候选：1/1份完整文件宏展开PASS。完整候选集22/22份通过，产生2788条记录定义。这不替代历史19/22凭据，也不证明已安装驱动版本。

断连配置：`integration/profiles/wago_collinear_hammer.json` — `PASS`, 12个未来契约名；断连时读写操作明确拒绝I/O。原生驱动：BLOCKED；实物：未核实。

本族清单发现4条未解决加载声明（4个唯一目标）及0项解析发现。外部Base/模块路径属于前提，缺少本地模板或启动文件需恢复或独立编写替代。

| 原始未解决目标 |
|---|
| $(EPICS_BASE)/dbd/modbusApp.dbd |
| ../global_wago_templates/bi_bit.template |
| ../global_wago_templates/bo_bit_with_HIGH.template |
| ../global_wago_templates/wago_DO_control_with_interlocks.template |

恢复审查找到19个全局模板候选和5个HPRF源码/补丁候选。所选19个全局模板与比较的同级树一致；这是有限文件比较，不是全树身份或已安装版本保证。

修复后重新检查凭据，不得用笼统通过替代阻塞结果；恢复模板可能不同于历史安装版本。

[SOURCE_MACRO_CHECK](<../../integration/evidence/SOURCE_MACRO_CHECK.json>) · [SOURCE_MACRO_RECOVERY_CHECK](<../../integration/evidence/SOURCE_MACRO_RECOVERY_CHECK.json>) · [PINNED_ASYN_CHECK](<../../integration/evidence/SOURCE_PINNED_ASYN_CHECK.json>) · [SERVER_PREFLIGHT](<../../integration/evidence/SERVER_PREFLIGHT.json>)

### 设备身份和连接图

不能按此软件选购接地锤或高压设备。实物前须确定独立安全链、真实限位开关、接触器反馈和额定执行器。

下图为逻辑接口路径，不是已批准实物接线；连接前填写准确型号/版本、供电、端子、公共端/屏蔽、方向和核实人。

```text
CA client -> isolated IOC -> serialized Modbus TCP owner
                          -> exact WAGO head -> ordered I/O + field feeds + end
                          -> low-energy fixture / independent measured feedback
```

| 接口 | 连接 | 验证 |
|---|---|---|
| 以太网 | IOC至准确WAGO头站 | 唯一所有者、隔离测试端口、不使用旧端点 |
| 系统/现场电源 | 已核实电源域及熔断器 | 计算系统/现场/线圈电流及触点连续性 |
| AI/DI | 已知电压/电流/开关夹具 | 准确端子范围、公共端/屏蔽、极性和状态 |
| AO/DO | 首次仅DMM/模拟负载 | 额定负载、抑制、禁用启动和停止状态 |
| 独立反馈 | 分开的测量监测/限位 | 不可把请求/寄存器回显称实物状态 |

可编辑记录：[CONNECTION_WORKSHEET.csv](<../../integration/reference/CONNECTION_WORKSHEET.csv>). 不从名称推断端子编号或电源轨。

### 观察到的Modbus映射，不是已批准映射

FC/起始/长度为源码字面声明。起始是驱动地址，不是40001显示编号；位功能长度按位，寄存器功能按16位字。数字类型0须按所选modbus版本解释；轮询AO映像回显不是独立实物反馈。

| 源/行 | 逻辑端口 | FC / start / n | 类型/轮询ms | 版本 |
|---|---|---|---|---|
| st_wago_collinear_hammer.cmd:21 | collinear_hammer_DO | FC5 / 0 / 8 | 0 / 1 | 源 |
| st_wago_collinear_hammer.cmd:22 | collinear_hammer_DI | FC2 / 0 / 8 | 0 / 100 | 源 |

核实准确模块顺序、可选状态/控制字节、符号、位/字顺序、比例、看门狗和上电行为。表中任何行均不批准实物写入。

### 从零开始构建与离线检查

在版本目录运行。下列命令使用已安装正式EPICS `msi` 宏展开器，不启动IOC或执行启动文件。原始展开内容保留私有，生成摘要已脱敏。

```sh
cd /Volumes/PSSD/codex/epics/releases/2026-10-25.1
../../runtime/py312/bin/python -B integration/tools/check_sources.py
../../runtime/py312/bin/python -B integration/tools/check_with_asyn_template.py
../../runtime/py312/bin/python -B integration/tools/preflight_servers.py
```

预期：第一项保留原始/恢复的展开及阻塞数量；锁定asyn候选22/22份宏文件通过；预检12个断连契约通过且必须拒绝读写。这些均不代表全部设备PASS。查看本族行，不能转移其他族通过证据；原始源不变。

1. 阅读未来安装指南，确认准确Base/asyn/modbus/StreamDevice或Python依赖链及架构。

2. 在本项目新建禁用配置，替换训练命名空间、本地夹具端点和明确有限超时，删除生产路径、启动数值及自动输出恢复。

3. 按恢复凭据解决原始缺模板，检查源哈希、宏名、列数及有效展开数据库，仅在新工作副本中修复。

4. 仅用所需驱动构建最小IOC，列出注册命令并加载只读数据库；未知命令/字段或未解决宏均为失败。

5. 连接本族本地假传输，执行上文正常与故障夹具，记录CA值、来源时间戳、质量、请求ID、确认ID及独立已知夹具值。

6. 上述检查后才创建型号特定实物调试配置；接线表及测量验收完成前实物输出保持禁用。

### 实物调试验收

下表是验收要求，不是已完成结果。运行前按真实设备规格确定数值容差和安全状态期限。

| 案例 | 所需观察 | 实物状态 |
|---|---|---|
| 身份和接线 | 型号/版本/序列号、端子顺序、固件、电源/极性、电缆图、量程、隔离及核实人 | 未核实 |
| 只读已知输入 | 至少3个已知夹具点，比较原始/工程值及批准容差 | 未运行 |
| 无效/过期/断连 | 质量无效，禁止依赖的新输出请求，不得缓存GOOD许可 | 未运行 |
| 显式低能输出 | 仅操作使能后执行，独立测量真实输出含钳位/限制 | 未运行 |
| STOP/取消/超时 | 有限停止、命令队列清空、实测非活动态，明确报告未确认停止 | 未运行 |
| 重连/重启/重开 | 不自动使能、运动、脉冲或带能重放；结果只读重开 | 未运行 |
| 记录/回退 | 配置/源哈希、时间戳、采样/命令日志、独立参考、容差、操作人/日期及旧正常配置 | 未运行 |

### 排障及完成边界

未知IOC命令：检查可执行程序DBD/注册函数/库版本，模板不能生成缺少的驱动。缺少模板：查看源/依赖清单及恢复候选凭据。数值错误：先比较原始字节/寄存器、状态、比例和独立参考，再修改校准。反复超时：停止写入，检查实物传输设置及过期状态，不自动重复上一输出。

本指南完成表示该族有可追溯集成规范及检查路径，不表示实物支持已完成。保留失败运行、旧正常版本和准确配置。

### 来源与更新记录

Manual ID: `server-wago_collinear_hammer`. 完整输入和SHA-256见集成手册目录；源码、依赖或证据变化后重新生成。

[Integration catalogue](<../../integration/MANUAL_CATALOGUE.json>) · [Source audit](<../../integration/SERVER_SOURCE_INVENTORY.json>)

## 62. RFQ 冷却器/平台 I/O、电源、压力和电流转换 {#manual-server-wago_cooler}

Manual edition 2026-10-25.1. 本版为源审查后的未来集成指南。实际隔离测试、导出页面审查和实物调试属于不同证据类别。

### 此集成用于什么

映射RFQ冷却器/平台模拟电源、气路压力和电流监测换算，不导入原设施设定值。

目标命名空间为 `TRAIN:SIM:LEGACY:WAGO_COOLER:`. 替换命名空间用于未来夹具，不表示该族IOC已实现。

### 先获得一个有用结果

使用本版本 `Start_Lab_Studio.command` 打开模拟器，运行相关电源/真空/温度项目并打开保存报告，再运行下方静态/宏检查。在实物适配器受关卡限制时，先得到可重复学习结果。

[从零开始EPICS安装](<future-installation_ZH.md>) · [设备及供应商指南](<purchasing_ZH.md>)

### 入口文件和依赖

| 项目 | 源码观察值 |
|---|---|
| 文件 | 23 |
| 直接记录定义 | 35 |
| 含历史版本的替换行 | 204 |
| 接口 | Modbus TCP |
| 所需依赖 | EPICS Base; asyn; modbus; global_wago_templates |
| 当前实物证据 | 未进行 |

只作文字检查，勿执行下列入口：

- `wago_cooler/st_cooler.cmd`

### 完整本地源文件列表

路径相对于指定epics-servers-main源目录。完整哈希见清单，以下短前缀便于比对。源许可证尚未确认，本指南不分发原始旧源码。

| 文件 | SHA-256 前缀 |
|---|---|
| wago_cooler/RFQ_RF_comm_status.db | f334c03d635a50ee |
| wago_cooler/adel-values.txt | 36ca14907d743589 |
| wago_cooler/alias.db | 461fd7e90f6c0806 |
| wago_cooler/cooler.substitutions | ea6cd9e74ba27a89 |
| wago_cooler/cooler_25_06_25.substitutions | 123ab332ca83de19 |
| wago_cooler/gasline_pressure_pi_calc.db | f6ff421fa1b55832 |
| wago_cooler/rfqbend.db | fec6fa874e6067c3 |
| wago_cooler/st_cooler.cmd | 3f283120cb5f268f |
| wago_cooler/templates/ai.template | 7224d1e76b3be9dc |
| wago_cooler/templates/ai_average.template | e93a298e44b8913c |
| wago_cooler/templates/ai_smooth.template | 84d8c7c604aaee5a |
| wago_cooler/templates/ai_smooth_for_keithley.template | 3ea0cc1554e54d6a |
| wago_cooler/templates/ai_wago_alarms.template | a64cd022bbe0934b |
| wago_cooler/templates/ao.template | d469cbbdb931d88e |
| wago_cooler/templates/ao_wago_alarms.template | 6cb2843b43406fa3 |
| wago_cooler/templates/asynRecord.template | 294e934f65baec29 |
| wago_cooler/templates/bi_bit.template | 0736bbb48f1fb783 |
| wago_cooler/templates/bi_word.template | 9e95ea1e73293e41 |
| wago_cooler/templates/bo_bit.template | 0312093f865d34e2 |
| wago_cooler/templates/bo_bit_with_HIGH.template | b4135c848937ffe9 |
| wago_cooler/templates/current_to_voltage_converter.template | d46479b7f911f73f |
| wago_cooler/templates/wago_ai.template | 7224d1e76b3be9dc |
| wago_cooler/templates/wago_ao.template | 66d808731afec513 |

### 设备特定解释与修复

1. 当前启动引用多个共享WAGO节点，不仅一个冷却器；应拆分传输所有权，避免其他设备族同时写同一输出。

2. cooler.substitutions和cooler_25_06_25.substitutions是版本差异，不是叠加设备表。较短bo行省略未使用的SCAN宏，已检查模板不引用它，属可接受省略而非确认缺陷。

3. 电流、电压和压力各需独立传递/校准记录。512附近AO映像读回是寄存器回显，不是独立电源监测。

4. 不要执行iocInit后的adel/数值文件。测试禁用启动、低能模拟设定、饱和/合规状态、气压质量丢失、停止及恢复/重连不重放。

### 已就绪、缺少或恢复的内容

原始源：0/2份完整替换文件已展开，2份仍阻塞。宏展开不等于数据库/驱动/实物验证。

只读恢复模板候选：2/2份完整替换文件已展开，0份仍阻塞。宏展开不等于数据库/驱动/实物验证。

采用恢复模板及锁定正式asynRecord的新候选：2/2份完整文件宏展开PASS。完整候选集22/22份通过，产生2788条记录定义。这不替代历史19/22凭据，也不证明已安装驱动版本。

断连配置：`integration/profiles/wago_cooler.json` — `PASS`, 35个未来契约名；断连时读写操作明确拒绝I/O。原生驱动：BLOCKED；实物：未核实。

本族清单发现18条未解决加载声明（10个唯一目标）及0项解析发现。外部Base/模块路径属于前提，缺少本地模板或启动文件需恢复或独立编写替代。

22条较短bo行仅省略已检查模板未使用的SCAN列，属于可接受源约定而非确认缺陷。模板变化后仍需重新核对列数/字段。

| 原始未解决目标 |
|---|
| $(EPICS_BASE)/dbd/modbusApp.dbd |
| ../global_wago_templates/ai_FR_calib.template |
| ../global_wago_templates/ai_average.template |
| ../global_wago_templates/ai_slope.template |
| ../global_wago_templates/ai_smooth.template |
| ../global_wago_templates/bi_bit.template |
| ../global_wago_templates/bo_bit.template |
| ../global_wago_templates/spellman_MPS_series_io_with_interlocks.template |
| ../global_wago_templates/spellman_manual_relay.template |
| \<LEGACY_PATH\>/WAGO_analog_IO.template |

恢复审查找到19个全局模板候选和5个HPRF源码/补丁候选。所选19个全局模板与比较的同级树一致；这是有限文件比较，不是全树身份或已安装版本保证。

修复后重新检查凭据，不得用笼统通过替代阻塞结果；恢复模板可能不同于历史安装版本。

[SOURCE_MACRO_CHECK](<../../integration/evidence/SOURCE_MACRO_CHECK.json>) · [SOURCE_MACRO_RECOVERY_CHECK](<../../integration/evidence/SOURCE_MACRO_RECOVERY_CHECK.json>) · [PINNED_ASYN_CHECK](<../../integration/evidence/SOURCE_PINNED_ASYN_CHECK.json>) · [SERVER_PREFLIGHT](<../../integration/evidence/SERVER_PREFLIGHT.json>)

### 设备身份和连接图

确认每个WAGO节点和AI/AO/DI/DO顺序、每台Spellman/其他电源模拟接口、压力变送器、电流电压转换器及隔离平台接地。

下图为逻辑接口路径，不是已批准实物接线；连接前填写准确型号/版本、供电、端子、公共端/屏蔽、方向和核实人。

```text
CA client -> isolated IOC -> serialized Modbus TCP owner
                          -> exact WAGO head -> ordered I/O + field feeds + end
                          -> low-energy fixture / independent measured feedback
```

| 接口 | 连接 | 验证 |
|---|---|---|
| 以太网 | IOC至准确WAGO头站 | 唯一所有者、隔离测试端口、不使用旧端点 |
| 系统/现场电源 | 已核实电源域及熔断器 | 计算系统/现场/线圈电流及触点连续性 |
| AI/DI | 已知电压/电流/开关夹具 | 准确端子范围、公共端/屏蔽、极性和状态 |
| AO/DO | 首次仅DMM/模拟负载 | 额定负载、抑制、禁用启动和停止状态 |
| 独立反馈 | 分开的测量监测/限位 | 不可把请求/寄存器回显称实物状态 |

可编辑记录：[CONNECTION_WORKSHEET.csv](<../../integration/reference/CONNECTION_WORKSHEET.csv>). 不从名称推断端子编号或电源轨。

### 观察到的Modbus映射，不是已批准映射

FC/起始/长度为源码字面声明。起始是驱动地址，不是40001显示编号；位功能长度按位，寄存器功能按16位字。数字类型0须按所选modbus版本解释；轮询AO映像回显不是独立实物反馈。

| 源/行 | 逻辑端口 | FC / start / n | 类型/轮询ms | 版本 |
|---|---|---|---|---|
| st_cooler.cmd:35 | Cooler_DO | FC5 / 0 / 6 | 0 / 1 | 源 |
| st_cooler.cmd:36 | Cooler_AI | FC4 / 0 / 22 | 0 / 100 | 源 |
| st_cooler.cmd:37 | Cooler_AO_RB | FC4 / 512 / 28 | 0 / 100 | 源 |
| st_cooler.cmd:38 | Cooler_AO | FC6 / 0 / 28 | 0 / 1 | 源 |
| st_cooler.cmd:39 | Cooler-2_AO_RB | FC4 / 512 / 12 | 0 / 100 | 源 |
| st_cooler.cmd:40 | Cooler-2_AO | FC6 / 0 / 12 | 0 / 1 | 源 |
| st_cooler.cmd:42 | Laser_AI | FC4 / 0 / 18 | 0 / 100 | 源 |
| st_cooler.cmd:44 | Cooler_platform_DO | FC5 / 0 / 4 | 0 / 1 | 源 |
| st_cooler.cmd:45 | Cooler_platform_AI | FC4 / 0 / 28 | 0 / 100 | 源 |
| st_cooler.cmd:46 | Cooler_platform_AO | FC6 / 0 / 32 | 0 / 1 | 源 |
| st_cooler.cmd:47 | SWYard_AI | FC4 / 0 / 40 | 0 / 100 | 源 |
| st_cooler.cmd:48 | SWYard_AO | FC6 / 0 / 36 | 0 / 1 | 源 |
| st_cooler.cmd:49 | SWYard_DO | FC5 / 0 / 20 | 0 / 1 | 源 |
| st_cooler.cmd:50 | Prog3_DO | FC5 / 0 / 12 | 0 / 100 | 源 |
| st_cooler.cmd:51 | Prog3_DI | FC2 / 0 / 4 | 0 / 100 | 源 |
| st_cooler.cmd:52 | Prog3_AI | FC4 / 0 / 12 | 0 / 100 | 源 |
| st_cooler.cmd:53 | Prog3_FB_AI | FC4 / 256 / 8 | 0 / 100 | 源 |
| st_cooler.cmd:57 | valves_fcs_etc1_DO | FC5 / 0 / 16 | 0 / 100 | 源 |
| st_cooler.cmd:58 | valves_fcs_etc1_DI | FC2 / 0 / 16 | 0 / 100 | 源 |
| st_cooler.cmd:59 | Vacuum_DO | FC5 / 0 / 48 | 0 / 1 | 源 |

核实准确模块顺序、可选状态/控制字节、符号、位/字顺序、比例、看门狗和上电行为。表中任何行均不批准实物写入。

### 从零开始构建与离线检查

在版本目录运行。下列命令使用已安装正式EPICS `msi` 宏展开器，不启动IOC或执行启动文件。原始展开内容保留私有，生成摘要已脱敏。

```sh
cd /Volumes/PSSD/codex/epics/releases/2026-10-25.1
../../runtime/py312/bin/python -B integration/tools/check_sources.py
../../runtime/py312/bin/python -B integration/tools/check_with_asyn_template.py
../../runtime/py312/bin/python -B integration/tools/preflight_servers.py
```

预期：第一项保留原始/恢复的展开及阻塞数量；锁定asyn候选22/22份宏文件通过；预检12个断连契约通过且必须拒绝读写。这些均不代表全部设备PASS。查看本族行，不能转移其他族通过证据；原始源不变。

1. 阅读未来安装指南，确认准确Base/asyn/modbus/StreamDevice或Python依赖链及架构。

2. 在本项目新建禁用配置，替换训练命名空间、本地夹具端点和明确有限超时，删除生产路径、启动数值及自动输出恢复。

3. 按恢复凭据解决原始缺模板，检查源哈希、宏名、列数及有效展开数据库，仅在新工作副本中修复。

4. 仅用所需驱动构建最小IOC，列出注册命令并加载只读数据库；未知命令/字段或未解决宏均为失败。

5. 连接本族本地假传输，执行上文正常与故障夹具，记录CA值、来源时间戳、质量、请求ID、确认ID及独立已知夹具值。

6. 上述检查后才创建型号特定实物调试配置；接线表及测量验收完成前实物输出保持禁用。

### 实物调试验收

下表是验收要求，不是已完成结果。运行前按真实设备规格确定数值容差和安全状态期限。

| 案例 | 所需观察 | 实物状态 |
|---|---|---|
| 身份和接线 | 型号/版本/序列号、端子顺序、固件、电源/极性、电缆图、量程、隔离及核实人 | 未核实 |
| 只读已知输入 | 至少3个已知夹具点，比较原始/工程值及批准容差 | 未运行 |
| 无效/过期/断连 | 质量无效，禁止依赖的新输出请求，不得缓存GOOD许可 | 未运行 |
| 显式低能输出 | 仅操作使能后执行，独立测量真实输出含钳位/限制 | 未运行 |
| STOP/取消/超时 | 有限停止、命令队列清空、实测非活动态，明确报告未确认停止 | 未运行 |
| 重连/重启/重开 | 不自动使能、运动、脉冲或带能重放；结果只读重开 | 未运行 |
| 记录/回退 | 配置/源哈希、时间戳、采样/命令日志、独立参考、容差、操作人/日期及旧正常配置 | 未运行 |

### 排障及完成边界

未知IOC命令：检查可执行程序DBD/注册函数/库版本，模板不能生成缺少的驱动。缺少模板：查看源/依赖清单及恢复候选凭据。数值错误：先比较原始字节/寄存器、状态、比例和独立参考，再修改校准。反复超时：停止写入，检查实物传输设置及过期状态，不自动重复上一输出。

本指南完成表示该族有可追溯集成规范及检查路径，不表示实物支持已完成。保留失败运行、旧正常版本和准确配置。

### 来源与更新记录

Manual ID: `server-wago_cooler`. 完整输入和SHA-256见集成手册目录；源码、依赖或证据变化后重新生成。

[Integration catalogue](<../../integration/MANUAL_CATALOGUE.json>) · [Source audit](<../../integration/SERVER_SOURCE_INVENTORY.json>)

## 63. 前端/SPIG/过渡腔/切换束线真空、电源和联锁逻辑 {#manual-server-wago_frontend}

Manual edition 2026-10-25.1. 本版为源审查后的未来集成指南。实际隔离测试、导出页面审查和实物调试属于不同证据类别。

### 此集成用于什么

把前端、转换场、真空、阀门及电源定义整理为明确的过程I/O所有权组。

目标命名空间为 `TRAIN:SIM:LEGACY:WAGO_FRONTEND:`. 替换命名空间用于未来夹具，不表示该族IOC已实现。

### 先获得一个有用结果

使用本版本 `Start_Lab_Studio.command` 打开模拟器，运行相关电源/真空/温度项目并打开保存报告，再运行下方静态/宏检查。在实物适配器受关卡限制时，先得到可重复学习结果。

[从零开始EPICS安装](<future-installation_ZH.md>) · [设备及供应商指南](<purchasing_ZH.md>)

### 入口文件和依赖

| 项目 | 源码观察值 |
|---|---|
| 文件 | 23 |
| 直接记录定义 | 80 |
| 含历史版本的替换行 | 219 |
| 接口 | Modbus TCP |
| 所需依赖 | EPICS Base; asyn; modbus; global_wago_templates |
| 当前实物证据 | 未进行 |

只作文字检查，勿执行下列入口：

- `wago_frontend/st_frontend.cmd`
- `wago_frontend/st_just_calc_for_pressures.cmd`

### 完整本地源文件列表

路径相对于指定epics-servers-main源目录。完整哈希见清单，以下短前缀便于比对。源许可证尚未确认，本指南不分发原始旧源码。

| 文件 | SHA-256 前缀 |
|---|---|
| wago_frontend/adel-values.txt | e79f05eb7b82ca00 |
| wago_frontend/alias.db | 0c5d5937db3a5f7f |
| wago_frontend/calc.db | a153faab8c1f1b7c |
| wago_frontend/cave.substitutions | b8b5052970027c57 |
| wago_frontend/dump-valve-ilck.db | 5f8e366557c17081 |
| wago_frontend/dump-valve-ilck.substitutions | e3b0c44298fc1c14 |
| wago_frontend/hv-analog-read-ilck.substitutions | 6a7d22473e59255b |
| wago_frontend/ilck.db | 50cc18f8071ffd28 |
| wago_frontend/local_templates/ai_smooth.template | 84d8c7c604aaee5a |
| wago_frontend/local_templates/ai_smooth_for_keithley.template | 3ea0cc1554e54d6a |
| wago_frontend/local_templates/valve_interlock.template | a99d1e31614f15c0 |
| wago_frontend/pressure.substitutions | 011e6e9854070dec |
| wago_frontend/safety.db | cb7b324a337a6c89 |
| wago_frontend/safety.substitutions | 824b8bd4cbe3d5c6 |
| wago_frontend/spig.substitutions | a539e4574b53a647 |
| wago_frontend/st_frontend.cmd | 7c9f4a0c9ee67377 |
| wago_frontend/st_just_calc_for_pressures.cmd | ece6a51e99c21e40 |
| wago_frontend/swyard.substitutions | 0f71cd7c95a72f13 |
| wago_frontend/swyard2.db | de92c164b8cf0ce0 |
| wago_frontend/swyard2.substitutions | e33d7c16916df98e |
| wago_frontend/vacuum.substitutions | 19cc8fe94a86f444 |
| wago_frontend/valve_interlocks.substitutions | 5df8685f9564de18 |
| wago_frontend/valves_actuators_etc.substitutions | 49e226dcda8b6ee2 |

### 设备特定解释与修复

1. 本族含多个传输及219行源码替换项，包含共享节点。与冷却器/离子阱族合并前先确定权威过程映像和唯一实物连接所有者。

2. vacuum.substitutions较短bo行省略未使用SCAN宏，属可接受省略；calc.db与ilck.db仍有需审查的重复告警字段。检查有效展开字段及无效链接行为。

3. 模拟压力换算、真空泄放阀许可、辐射/安全状态和执行器输出需要不同证据；安全功能保留在独立审查硬件链中。

4. 先测只读电压夹具，再测一个带两路独立限位夹具的模拟阀请求。覆盖中间/矛盾位置、过期压力、停止、重启和保存值不重放。

### 已就绪、缺少或恢复的内容

原始源：2/11份完整替换文件已展开，9份仍阻塞。宏展开不等于数据库/驱动/实物验证。

只读恢复模板候选：8/11份完整替换文件已展开，3份仍阻塞。宏展开不等于数据库/驱动/实物验证。

采用恢复模板及锁定正式asynRecord的新候选：11/11份完整文件宏展开PASS。完整候选集22/22份通过，产生2788条记录定义。这不替代历史19/22凭据，也不证明已安装驱动版本。

断连配置：`integration/profiles/wago_frontend.json` — `PASS`, 80个未来契约名；断连时读写操作明确拒绝I/O。原生驱动：BLOCKED；实物：未核实。

本族清单发现28条未解决加载声明（11个唯一目标）及10项解析发现。外部Base/模块路径属于前提，缺少本地模板或启动文件需恢复或独立编写替代。

15条较短bo行仅省略已检查模板未使用的SCAN列，属于可接受源约定而非确认缺陷。模板变化后仍需重新核对列数/字段。

| 原始未解决目标 |
|---|
| $(EPICS_BASE)/db/asynRecord.db |
| $(EPICS_BASE)/dbd/modbusApp.dbd |
| ../global_wago_templates/WAGO_analog_IO.template |
| ../global_wago_templates/ai_average.template |
| ../global_wago_templates/ai_smooth.template |
| ../global_wago_templates/ao.template |
| ../global_wago_templates/bi_bit.template |
| ../global_wago_templates/bo_bit.template |
| ../global_wago_templates/bo_bit_with_HIGH.template |
| ../global_wago_templates/spellman_MPS_series_io_with_interlocks.template |
| \<LEGACY_PATH\>/modbus.dbd |

| 发现 | 源/行 | 细节 |
|---|---|---|
| duplicate_record_fields | wago_frontend/calc.db:28 | HSV |
| duplicate_record_fields | wago_frontend/calc.db:54 | HSV |
| duplicate_record_fields | wago_frontend/calc.db:80 | HSV |
| duplicate_record_fields | wago_frontend/calc.db:105 | HSV |
| duplicate_record_fields | wago_frontend/calc.db:130 | HSV |
| duplicate_record_fields | wago_frontend/calc.db:154 | HSV |
| duplicate_record_fields | wago_frontend/calc.db:179 | HSV |
| duplicate_record_fields | wago_frontend/calc.db:305 | HSV |
| duplicate_record_fields | wago_frontend/calc.db:348 | HSV |
| duplicate_record_fields | wago_frontend/ilck.db:2 | ZSV |

恢复审查找到19个全局模板候选和5个HPRF源码/补丁候选。所选19个全局模板与比较的同级树一致；这是有限文件比较，不是全树身份或已安装版本保证。

修复后重新检查凭据，不得用笼统通过替代阻塞结果；恢复模板可能不同于历史安装版本。

[SOURCE_MACRO_CHECK](<../../integration/evidence/SOURCE_MACRO_CHECK.json>) · [SOURCE_MACRO_RECOVERY_CHECK](<../../integration/evidence/SOURCE_MACRO_RECOVERY_CHECK.json>) · [PINNED_ASYN_CHECK](<../../integration/evidence/SOURCE_PINNED_ASYN_CHECK.json>) · [SERVER_PREFLIGHT](<../../integration/evidence/SERVER_PREFLIGHT.json>)

### 设备身份和连接图

清点每个WAGO节点、规管/控制器、阀门/执行器故障状态、模拟电源及独立限位/监测输入。源分组是逻辑束线角色，不是完整采购BOM。

下图为逻辑接口路径，不是已批准实物接线；连接前填写准确型号/版本、供电、端子、公共端/屏蔽、方向和核实人。

```text
CA client -> isolated IOC -> serialized Modbus TCP owner
                          -> exact WAGO head -> ordered I/O + field feeds + end
                          -> low-energy fixture / independent measured feedback
```

| 接口 | 连接 | 验证 |
|---|---|---|
| 以太网 | IOC至准确WAGO头站 | 唯一所有者、隔离测试端口、不使用旧端点 |
| 系统/现场电源 | 已核实电源域及熔断器 | 计算系统/现场/线圈电流及触点连续性 |
| AI/DI | 已知电压/电流/开关夹具 | 准确端子范围、公共端/屏蔽、极性和状态 |
| AO/DO | 首次仅DMM/模拟负载 | 额定负载、抑制、禁用启动和停止状态 |
| 独立反馈 | 分开的测量监测/限位 | 不可把请求/寄存器回显称实物状态 |

可编辑记录：[CONNECTION_WORKSHEET.csv](<../../integration/reference/CONNECTION_WORKSHEET.csv>). 不从名称推断端子编号或电源轨。

### 观察到的Modbus映射，不是已批准映射

FC/起始/长度为源码字面声明。起始是驱动地址，不是40001显示编号；位功能长度按位，寄存器功能按16位字。数字类型0须按所选modbus版本解释；轮询AO映像回显不是独立实物反馈。

| 源/行 | 逻辑端口 | FC / start / n | 类型/轮询ms | 版本 |
|---|---|---|---|---|
| st_frontend.cmd:63 | SPIG_DO | FC5 / 0 / 12 | 0 / 1 | 源 |
| st_frontend.cmd:65 | SPIG_DI | FC2 / 0 / 5 | 0 / 100 | 源 |
| st_frontend.cmd:67 | SPIG_AI | FC4 / 0 / 35 | 0 / 100 | 源 |
| st_frontend.cmd:69 | SPIG_AO | FC6 / 0 / 16 | 0 / 1 | 源 |
| st_frontend.cmd:77 | Cave_DO | FC5 / 0 / 4 | 0 / 1 | 源 |
| st_frontend.cmd:79 | Cave_AI | FC4 / 0 / 16 | 0 / 100 | 源 |
| st_frontend.cmd:81 | Cave_AO | FC6 / 0 / 16 | 0 / 1 | 源 |
| st_frontend.cmd:89 | SWYard_DO | FC5 / 0 / 16 | 0 / 1 | 源 |
| st_frontend.cmd:91 | SWYard_AI | FC4 / 0 / 40 | 0 / 100 | 源 |
| st_frontend.cmd:93 | SWYard_AO | FC6 / 0 / 36 | 0 / 1 | 源 |
| st_frontend.cmd:102 | SWYard2_DO | FC5 / 0 / 16 | 0 / 1 | 源 |
| st_frontend.cmd:104 | SWYard2_DI | FC2 / 0 / 16 | 0 / 100 | 源 |
| st_frontend.cmd:106 | SWYard2_AI | FC4 / 0 / 9 | 0 / 100 | 源 |
| st_frontend.cmd:107 | SWYard2_AI_signed | FC4 / 9 / 1 | 4 / 100 | 源 |
| st_frontend.cmd:116 | valves_fcs_etc1_DO | FC5 / 0 / 20 | 0 / 100 | 源 |
| st_frontend.cmd:118 | valves_fcs_etc1_DI | FC2 / 0 / 16 | 0 / 100 | 源 |
| st_frontend.cmd:123 | Trap_AI | FC4 / 0 / 12 | 0 / 100 | 源 |
| st_frontend.cmd:124 | Trap_DO | FC5 / 0 / 4 | 0 / 1 | 源 |
| st_frontend.cmd:125 | TrapExt_DO | FC5 / 0 / 6 | 0 / 1 | 源 |
| st_frontend.cmd:126 | TrapExt_AI | FC4 / 0 / 4 | 0 / 100 | 源 |
| st_frontend.cmd:148 | Prog3_DO | FC5 / 0 / 12 | 0 / 100 | 源 |
| st_frontend.cmd:149 | Prog3_DI | FC2 / 0 / 4 | 0 / 100 | 源 |
| st_frontend.cmd:150 | Prog3_AI | FC4 / 0 / 12 | 0 / 100 | 源 |
| st_frontend.cmd:151 | Prog3_FB_AI | FC4 / 256 / 8 | 0 / 100 | 源 |
| st_frontend.cmd:159 | Vacuum_DI | FC2 / 0 / 56 | 0 / 100 | 源 |
| st_frontend.cmd:160 | Vacuum_DO | FC5 / 0 / 48 | 0 / 1 | 源 |

核实准确模块顺序、可选状态/控制字节、符号、位/字顺序、比例、看门狗和上电行为。表中任何行均不批准实物写入。

### 从零开始构建与离线检查

在版本目录运行。下列命令使用已安装正式EPICS `msi` 宏展开器，不启动IOC或执行启动文件。原始展开内容保留私有，生成摘要已脱敏。

```sh
cd /Volumes/PSSD/codex/epics/releases/2026-10-25.1
../../runtime/py312/bin/python -B integration/tools/check_sources.py
../../runtime/py312/bin/python -B integration/tools/check_with_asyn_template.py
../../runtime/py312/bin/python -B integration/tools/preflight_servers.py
```

预期：第一项保留原始/恢复的展开及阻塞数量；锁定asyn候选22/22份宏文件通过；预检12个断连契约通过且必须拒绝读写。这些均不代表全部设备PASS。查看本族行，不能转移其他族通过证据；原始源不变。

1. 阅读未来安装指南，确认准确Base/asyn/modbus/StreamDevice或Python依赖链及架构。

2. 在本项目新建禁用配置，替换训练命名空间、本地夹具端点和明确有限超时，删除生产路径、启动数值及自动输出恢复。

3. 按恢复凭据解决原始缺模板，检查源哈希、宏名、列数及有效展开数据库，仅在新工作副本中修复。

4. 仅用所需驱动构建最小IOC，列出注册命令并加载只读数据库；未知命令/字段或未解决宏均为失败。

5. 连接本族本地假传输，执行上文正常与故障夹具，记录CA值、来源时间戳、质量、请求ID、确认ID及独立已知夹具值。

6. 上述检查后才创建型号特定实物调试配置；接线表及测量验收完成前实物输出保持禁用。

### 实物调试验收

下表是验收要求，不是已完成结果。运行前按真实设备规格确定数值容差和安全状态期限。

| 案例 | 所需观察 | 实物状态 |
|---|---|---|
| 身份和接线 | 型号/版本/序列号、端子顺序、固件、电源/极性、电缆图、量程、隔离及核实人 | 未核实 |
| 只读已知输入 | 至少3个已知夹具点，比较原始/工程值及批准容差 | 未运行 |
| 无效/过期/断连 | 质量无效，禁止依赖的新输出请求，不得缓存GOOD许可 | 未运行 |
| 显式低能输出 | 仅操作使能后执行，独立测量真实输出含钳位/限制 | 未运行 |
| STOP/取消/超时 | 有限停止、命令队列清空、实测非活动态，明确报告未确认停止 | 未运行 |
| 重连/重启/重开 | 不自动使能、运动、脉冲或带能重放；结果只读重开 | 未运行 |
| 记录/回退 | 配置/源哈希、时间戳、采样/命令日志、独立参考、容差、操作人/日期及旧正常配置 | 未运行 |

### 排障及完成边界

未知IOC命令：检查可执行程序DBD/注册函数/库版本，模板不能生成缺少的驱动。缺少模板：查看源/依赖清单及恢复候选凭据。数值错误：先比较原始字节/寄存器、状态、比例和独立参考，再修改校准。反复超时：停止写入，检查实物传输设置及过期状态，不自动重复上一输出。

本指南完成表示该族有可追溯集成规范及检查路径，不表示实物支持已完成。保留失败运行、旧正常版本和准确配置。

### 来源与更新记录

Manual ID: `server-wago_frontend`. 完整输入和SHA-256见集成手册目录；源码、依赖或证据变化后重新生成。

[Integration catalogue](<../../integration/MANUAL_CATALOGUE.json>) · [Source audit](<../../integration/SERVER_SOURCE_INVENTORY.json>)

## 64. 依据排风/鼓风机状态允许气体回收 {#manual-server-wago_igisol_gas_recycling}

Manual edition 2026-10-25.1. 本版为源审查后的未来集成指南。实际隔离测试、导出页面审查和实物调试属于不同证据类别。

### 此集成用于什么

先用数字夹具表示依据排风/鼓风状态允许的气体回收请求。

目标命名空间为 `TRAIN:SIM:LEGACY:WAGO_IGISOL_GAS_RECYCLING:`. 替换命名空间用于未来夹具，不表示该族IOC已实现。

### 先获得一个有用结果

使用本版本 `Start_Lab_Studio.command` 打开模拟器，运行相关电源/真空/温度项目并打开保存报告，再运行下方静态/宏检查。在实物适配器受关卡限制时，先得到可重复学习结果。

[从零开始EPICS安装](<future-installation_ZH.md>) · [设备及供应商指南](<purchasing_ZH.md>)

### 入口文件和依赖

| 项目 | 源码观察值 |
|---|---|
| 文件 | 3 |
| 直接记录定义 | 1 |
| 含历史版本的替换行 | 3 |
| 接口 | Modbus TCP |
| 所需依赖 | EPICS Base; asyn; modbus; global_wago_templates |
| 当前实物证据 | 未进行 |

只作文字检查，勿执行下列入口：

- `wago_igisol_gas_recycling/st_igisol_gas_recycling.cmd`

### 完整本地源文件列表

路径相对于指定epics-servers-main源目录。完整哈希见清单，以下短前缀便于比对。源许可证尚未确认，本指南不分发原始旧源码。

| 文件 | SHA-256 前缀 |
|---|---|
| wago_igisol_gas_recycling/igisol_gas_recycling.db | 7c7a1bb4f2ee9160 |
| wago_igisol_gas_recycling/igisol_gas_recycling.substitutions | b9fef1215da8790d |
| wago_igisol_gas_recycling/st_igisol_gas_recycling.cmd | 1483166c8f2210ff |

### 设备特定解释与修复

1. 本族仅一条直接数据库记录及三行替换项。源码的软件测试许可初值为真，不能变成实物默认许可为真。

2. 输出请求与鼓风/排风测量反馈分开，确认极性以及断电时回收路径关闭还是打开。

3. 真值表测试正常排风、鼓风停止、矛盾反馈、断线、过期/断连输入及DO确认延迟。

4. 最初用低压指示器代替气阀。STOP、断连及重启不得恢复气体回收，须操作复位及显式新请求。

### 已就绪、缺少或恢复的内容

原始源：0/1份完整替换文件已展开，1份仍阻塞。宏展开不等于数据库/驱动/实物验证。

只读恢复模板候选：1/1份完整替换文件已展开，0份仍阻塞。宏展开不等于数据库/驱动/实物验证。

采用恢复模板及锁定正式asynRecord的新候选：1/1份完整文件宏展开PASS。完整候选集22/22份通过，产生2788条记录定义。这不替代历史19/22凭据，也不证明已安装驱动版本。

断连配置：`integration/profiles/wago_igisol_gas_recycling.json` — `PASS`, 1个未来契约名；断连时读写操作明确拒绝I/O。原生驱动：BLOCKED；实物：未核实。

本族清单发现4条未解决加载声明（4个唯一目标）及0项解析发现。外部Base/模块路径属于前提，缺少本地模板或启动文件需恢复或独立编写替代。

| 原始未解决目标 |
|---|
| $(EPICS_BASE)/dbd/modbusApp.dbd |
| ../global_wago_templates/bi_bit.template |
| ../global_wago_templates/bo_bit.template |
| ../global_wago_templates/wago_DO_control_with_interlocks.template |

恢复审查找到19个全局模板候选和5个HPRF源码/补丁候选。所选19个全局模板与比较的同级树一致；这是有限文件比较，不是全树身份或已安装版本保证。

修复后重新检查凭据，不得用笼统通过替代阻塞结果；恢复模板可能不同于历史安装版本。

[SOURCE_MACRO_CHECK](<../../integration/evidence/SOURCE_MACRO_CHECK.json>) · [SOURCE_MACRO_RECOVERY_CHECK](<../../integration/evidence/SOURCE_MACRO_RECOVERY_CHECK.json>) · [PINNED_ASYN_CHECK](<../../integration/evidence/SOURCE_PINNED_ASYN_CHECK.json>) · [SERVER_PREFLIGHT](<../../integration/evidence/SERVER_PREFLIGHT.json>)

### 设备身份和连接图

确认真实鼓风/排风反馈、回收执行器类型、故障状态和独立气体/过程保护设计。软件test-interlock记录不能认证过程。

下图为逻辑接口路径，不是已批准实物接线；连接前填写准确型号/版本、供电、端子、公共端/屏蔽、方向和核实人。

```text
CA client -> isolated IOC -> serialized Modbus TCP owner
                          -> exact WAGO head -> ordered I/O + field feeds + end
                          -> low-energy fixture / independent measured feedback
```

| 接口 | 连接 | 验证 |
|---|---|---|
| 以太网 | IOC至准确WAGO头站 | 唯一所有者、隔离测试端口、不使用旧端点 |
| 系统/现场电源 | 已核实电源域及熔断器 | 计算系统/现场/线圈电流及触点连续性 |
| AI/DI | 已知电压/电流/开关夹具 | 准确端子范围、公共端/屏蔽、极性和状态 |
| AO/DO | 首次仅DMM/模拟负载 | 额定负载、抑制、禁用启动和停止状态 |
| 独立反馈 | 分开的测量监测/限位 | 不可把请求/寄存器回显称实物状态 |

可编辑记录：[CONNECTION_WORKSHEET.csv](<../../integration/reference/CONNECTION_WORKSHEET.csv>). 不从名称推断端子编号或电源轨。

### 观察到的Modbus映射，不是已批准映射

FC/起始/长度为源码字面声明。起始是驱动地址，不是40001显示编号；位功能长度按位，寄存器功能按16位字。数字类型0须按所选modbus版本解释；轮询AO映像回显不是独立实物反馈。

| 源/行 | 逻辑端口 | FC / start / n | 类型/轮询ms | 版本 |
|---|---|---|---|---|
| st_igisol_gas_recycling.cmd:33 | Upstairs_Ground_DI | FC2 / 2 / 2 | 0 / 100 | 源 |
| st_igisol_gas_recycling.cmd:37 | valves_fcs_etc1_DO | FC5 / 16 / 4 | 0 / 100 | 源 |

核实准确模块顺序、可选状态/控制字节、符号、位/字顺序、比例、看门狗和上电行为。表中任何行均不批准实物写入。

### 从零开始构建与离线检查

在版本目录运行。下列命令使用已安装正式EPICS `msi` 宏展开器，不启动IOC或执行启动文件。原始展开内容保留私有，生成摘要已脱敏。

```sh
cd /Volumes/PSSD/codex/epics/releases/2026-10-25.1
../../runtime/py312/bin/python -B integration/tools/check_sources.py
../../runtime/py312/bin/python -B integration/tools/check_with_asyn_template.py
../../runtime/py312/bin/python -B integration/tools/preflight_servers.py
```

预期：第一项保留原始/恢复的展开及阻塞数量；锁定asyn候选22/22份宏文件通过；预检12个断连契约通过且必须拒绝读写。这些均不代表全部设备PASS。查看本族行，不能转移其他族通过证据；原始源不变。

1. 阅读未来安装指南，确认准确Base/asyn/modbus/StreamDevice或Python依赖链及架构。

2. 在本项目新建禁用配置，替换训练命名空间、本地夹具端点和明确有限超时，删除生产路径、启动数值及自动输出恢复。

3. 按恢复凭据解决原始缺模板，检查源哈希、宏名、列数及有效展开数据库，仅在新工作副本中修复。

4. 仅用所需驱动构建最小IOC，列出注册命令并加载只读数据库；未知命令/字段或未解决宏均为失败。

5. 连接本族本地假传输，执行上文正常与故障夹具，记录CA值、来源时间戳、质量、请求ID、确认ID及独立已知夹具值。

6. 上述检查后才创建型号特定实物调试配置；接线表及测量验收完成前实物输出保持禁用。

### 实物调试验收

下表是验收要求，不是已完成结果。运行前按真实设备规格确定数值容差和安全状态期限。

| 案例 | 所需观察 | 实物状态 |
|---|---|---|
| 身份和接线 | 型号/版本/序列号、端子顺序、固件、电源/极性、电缆图、量程、隔离及核实人 | 未核实 |
| 只读已知输入 | 至少3个已知夹具点，比较原始/工程值及批准容差 | 未运行 |
| 无效/过期/断连 | 质量无效，禁止依赖的新输出请求，不得缓存GOOD许可 | 未运行 |
| 显式低能输出 | 仅操作使能后执行，独立测量真实输出含钳位/限制 | 未运行 |
| STOP/取消/超时 | 有限停止、命令队列清空、实测非活动态，明确报告未确认停止 | 未运行 |
| 重连/重启/重开 | 不自动使能、运动、脉冲或带能重放；结果只读重开 | 未运行 |
| 记录/回退 | 配置/源哈希、时间戳、采样/命令日志、独立参考、容差、操作人/日期及旧正常配置 | 未运行 |

### 排障及完成边界

未知IOC命令：检查可执行程序DBD/注册函数/库版本，模板不能生成缺少的驱动。缺少模板：查看源/依赖清单及恢复候选凭据。数值错误：先比较原始字节/寄存器、状态、比例和独立参考，再修改校准。反复超时：停止写入，检查实物传输设置及过期状态，不自动重复上一输出。

本指南完成表示该族有可追溯集成规范及检查路径，不表示实物支持已完成。保留失败运行、旧正常版本和准确配置。

### 来源与更新记录

Manual ID: `server-wago_igisol_gas_recycling`. 完整输入和SHA-256见集成手册目录；源码、依赖或证据变化后重新生成。

[Integration catalogue](<../../integration/MANUAL_CATALOGUE.json>) · [Source audit](<../../integration/SERVER_SOURCE_INVENTORY.json>)

## 65. WAGO MR-TOF I/O、Spellman 模拟控制、温度和继电器选择 {#manual-server-wago_mrtof}

Manual edition 2026-10-25.1. 本版为源审查后的未来集成指南。实际隔离测试、导出页面审查和实物调试属于不同证据类别。

### 此集成用于什么

把MR-TOF WAGO I/O、Spellman模拟比例、温度和继电器选择定义复用为未来适配器规范。

目标命名空间为 `TRAIN:SIM:LEGACY:WAGO_MRTOF:`. 替换命名空间用于未来夹具，不表示该族IOC已实现。

### 先获得一个有用结果

使用本版本 `Start_Lab_Studio.command` 打开模拟器，运行相关电源/真空/温度项目并打开保存报告，再运行下方静态/宏检查。在实物适配器受关卡限制时，先得到可重复学习结果。

[从零开始EPICS安装](<future-installation_ZH.md>) · [设备及供应商指南](<purchasing_ZH.md>)

### 入口文件和依赖

| 项目 | 源码观察值 |
|---|---|
| 文件 | 44 |
| 直接记录定义 | 53 |
| 含历史版本的替换行 | 18 |
| 接口 | Modbus TCP |
| 所需依赖 | EPICS Base; asyn; modbus |
| 当前实物证据 | 未进行 |

只作文字检查，勿执行下列入口：

- `wago_mrtof/st_original.cmd`
- `wago_mrtof/st_wago_mrtof.cmd`

### 完整本地源文件列表

路径相对于指定epics-servers-main源目录。完整哈希见清单，以下短前缀便于比对。源许可证尚未确认，本指南不分发原始旧源码。

| 文件 | SHA-256 前缀 |
|---|---|
| wago_mrtof/alias.db | 06844fb9c686781c |
| wago_mrtof/commands_used_to_start_epics.txt | e09cb9457731fe36 |
| wago_mrtof/db/WAGO_analog_IO.template | f08bc7aec5552993 |
| wago_mrtof/db/ai.template | b5fb6cac3794324f |
| wago_mrtof/db/aiFloat64.template | 05d948cced715e53 |
| wago_mrtof/db/ai_average.template | b34fb8b4b08d42d3 |
| wago_mrtof/db/ai_rawvalue.template | d06069d47bbd96c9 |
| wago_mrtof/db/ai_smooth.template | 60995b6c4e013b26 |
| wago_mrtof/db/ai_smooth_linear_conversion.template | fa4267f74c40c8eb |
| wago_mrtof/db/ao.template | 66d808731afec513 |
| wago_mrtof/db/aoFloat64.template | f8bc1a23d1032ecb |
| wago_mrtof/db/aoOffline.template | 89356c9641883269 |
| wago_mrtof/db/aoOfflineIL.template | 687ace7817ab02af |
| wago_mrtof/db/asynRecord.template | 294e934f65baec29 |
| wago_mrtof/db/bi_bit.template | c3f8c825952e9302 |
| wago_mrtof/db/bi_word.template | 9e95ea1e73293e41 |
| wago_mrtof/db/boOffline.template | 5e97fcfa9d1ac5a6 |
| wago_mrtof/db/bo_bit.template | 167b8191380d20c0 |
| wago_mrtof/db/bo_bit_with_HIGH.template | b4135c848937ffe9 |
| wago_mrtof/db/bo_enable.template | ac965fcacfd4b6a8 |
| wago_mrtof/db/bo_word.template | 517534a711c28ad5 |
| wago_mrtof/db/calcPressure.template | 45b840e86d53cb85 |
| wago_mrtof/db/calcPressureCapacitive.template | 47b9c1c8332edec6 |
| wago_mrtof/db/calcPressureHighPressureHe.template | 712bda14a04e9db6 |
| wago_mrtof/db/calcoutInitOnOffOffline.template | c09e33a21bbdb4b3 |
| wago_mrtof/db/calcoutInitValueOffline.template | 4a3faf29ff598b96 |
| wago_mrtof/db/calcoutOffline.template | 0a744ab32e1e3509 |
| wago_mrtof/db/dfanoutOffline.template | fbe17089ae82b65e |
| wago_mrtof/db/fanoutOffline.template | 0d4ab9eb215b805a |
| wago_mrtof/db/intarray_in.template | b26106162b9b5267 |
| wago_mrtof/db/intarray_out.template | 4c43c1d43df9c886 |
| wago_mrtof/db/longin.template | 53062f9e204aa585 |
| wago_mrtof/db/longinInt32.template | 62669780185af12d |
| wago_mrtof/db/longout.template | 7219bdff44e24204 |
| wago_mrtof/db/longoutInt32.template | 8e9cd584729c44df |
| wago_mrtof/db/mbbiDirect.template | 39f83a108f1e0055 |
| wago_mrtof/db/mbboDirect.template | 30abc3afb5edd362 |
| wago_mrtof/db/poll_delay.template | 14f80f1391100218 |
| wago_mrtof/db/statistics.template | fab31858848f7faf |
| wago_mrtof/dc1_calibration.txt | e3b0c44298fc1c14 |
| wago_mrtof/mrtof.substitutions | 0d2e0f53342c7f6e |
| wago_mrtof/spellman_calib.txt | a3e103ef186e5195 |
| wago_mrtof/st_original.cmd | 3758fac9494fc544 |
| wago_mrtof/st_wago_mrtof.cmd | 64fd2975983df116 |

### 设备特定解释与修复

1. 目录有较大的本地db模板库，但部分替换项仍指向外部全局模板。同名本地文件只可作为恢复候选，不能证明原版本等同。

2. st_original.cmd是历史，须明确选用st_wago_mrtof.cmd。校准文本保留作源证据，仅把经型号/序列号核实的系数转录进新配置。

3. aoOffline及初值/初始开关模板说明离线/初始化行为，不能证明加载无影响。任何真实IOC加载前检查所有PINI、前向链接及初始输出。

4. 夹具区分请求电压、AO映像回显、电源监测和独立DMM，并测试符号/极性、继电器选择冲突、温度无效/断线、STOP及重启不重放。

### 已就绪、缺少或恢复的内容

原始源：0/1份完整替换文件已展开，1份仍阻塞。宏展开不等于数据库/驱动/实物验证。

只读恢复模板候选：1/1份完整替换文件已展开，0份仍阻塞。宏展开不等于数据库/驱动/实物验证。

采用恢复模板及锁定正式asynRecord的新候选：1/1份完整文件宏展开PASS。完整候选集22/22份通过，产生2788条记录定义。这不替代历史19/22凭据，也不证明已安装驱动版本。

断连配置：`integration/profiles/wago_mrtof.json` — `PASS`, 53个未来契约名；断连时读写操作明确拒绝I/O。原生驱动：BLOCKED；实物：未核实。

本族清单发现5条未解决加载声明（5个唯一目标）及0项解析发现。外部Base/模块路径属于前提，缺少本地模板或启动文件需恢复或独立编写替代。

| 原始未解决目标 |
|---|
| $(EPICS_BASE)/dbd/modbusApp.dbd |
| ../global_wago_templates/ai_average.template |
| ../global_wago_templates/bo_bit_with_HIGH.template |
| \<LEGACY_PATH\>/modbus.dbd |
| envPaths |

恢复审查找到19个全局模板候选和5个HPRF源码/补丁候选。所选19个全局模板与比较的同级树一致；这是有限文件比较，不是全树身份或已安装版本保证。

修复后重新检查凭据，不得用笼统通过替代阻塞结果；恢复模板可能不同于历史安装版本。

[SOURCE_MACRO_CHECK](<../../integration/evidence/SOURCE_MACRO_CHECK.json>) · [SOURCE_MACRO_RECOVERY_CHECK](<../../integration/evidence/SOURCE_MACRO_RECOVERY_CHECK.json>) · [PINNED_ASYN_CHECK](<../../integration/evidence/SOURCE_PINNED_ASYN_CHECK.json>) · [SERVER_PREFLIGHT](<../../integration/evidence/SERVER_PREFLIGHT.json>)

### 设备身份和连接图

确认WAGO头站/端子、Spellman真实型号/极性/模拟范围、温度传感器/接口、继电器/负载及独立电压/电流反馈。

下图为逻辑接口路径，不是已批准实物接线；连接前填写准确型号/版本、供电、端子、公共端/屏蔽、方向和核实人。

```text
CA client -> isolated IOC -> serialized Modbus TCP owner
                          -> exact WAGO head -> ordered I/O + field feeds + end
                          -> low-energy fixture / independent measured feedback
```

| 接口 | 连接 | 验证 |
|---|---|---|
| 以太网 | IOC至准确WAGO头站 | 唯一所有者、隔离测试端口、不使用旧端点 |
| 系统/现场电源 | 已核实电源域及熔断器 | 计算系统/现场/线圈电流及触点连续性 |
| AI/DI | 已知电压/电流/开关夹具 | 准确端子范围、公共端/屏蔽、极性和状态 |
| AO/DO | 首次仅DMM/模拟负载 | 额定负载、抑制、禁用启动和停止状态 |
| 独立反馈 | 分开的测量监测/限位 | 不可把请求/寄存器回显称实物状态 |

可编辑记录：[CONNECTION_WORKSHEET.csv](<../../integration/reference/CONNECTION_WORKSHEET.csv>). 不从名称推断端子编号或电源轨。

### 观察到的Modbus映射，不是已批准映射

FC/起始/长度为源码字面声明。起始是驱动地址，不是40001显示编号；位功能长度按位，寄存器功能按16位字。数字类型0须按所选modbus版本解释；轮询AO映像回显不是独立实物反馈。

| 源/行 | 逻辑端口 | FC / start / n | 类型/轮询ms | 版本 |
|---|---|---|---|---|
| st_original.cmd:35 | MRTOF_AI | FC4 / 0 / 4 | 0 / 100 | 历史 |
| st_original.cmd:37 | MRTOF_AO | FC6 / 0 / 4 | 0 / 1 | 历史 |
| st_original.cmd:39 | MRTOF_DO | FC5 / 0 / 6 | 0 / 1 | 历史 |
| st_original.cmd:41 | MRTOF_DI | FC2 / 0 / 2 | 0 / 100 | 历史 |
| st_wago_mrtof.cmd:31 | MRTOF_AI_TEMP | FC4 / 0 / 8 | 4 / 1 | 源 |
| st_wago_mrtof.cmd:32 | MRTOF_AI | FC4 / 0 / 8 | 0 / 100 | 源 |
| st_wago_mrtof.cmd:34 | MRTOF_AO | FC6 / 0 / 4 | 0 / 1 | 源 |
| st_wago_mrtof.cmd:36 | MRTOF_DO | FC5 / 0 / 14 | 0 / 1 | 源 |
| st_wago_mrtof.cmd:38 | MRTOF_DI | FC2 / 0 / 2 | 0 / 100 | 源 |

核实准确模块顺序、可选状态/控制字节、符号、位/字顺序、比例、看门狗和上电行为。表中任何行均不批准实物写入。

### 从零开始构建与离线检查

在版本目录运行。下列命令使用已安装正式EPICS `msi` 宏展开器，不启动IOC或执行启动文件。原始展开内容保留私有，生成摘要已脱敏。

```sh
cd /Volumes/PSSD/codex/epics/releases/2026-10-25.1
../../runtime/py312/bin/python -B integration/tools/check_sources.py
../../runtime/py312/bin/python -B integration/tools/check_with_asyn_template.py
../../runtime/py312/bin/python -B integration/tools/preflight_servers.py
```

预期：第一项保留原始/恢复的展开及阻塞数量；锁定asyn候选22/22份宏文件通过；预检12个断连契约通过且必须拒绝读写。这些均不代表全部设备PASS。查看本族行，不能转移其他族通过证据；原始源不变。

1. 阅读未来安装指南，确认准确Base/asyn/modbus/StreamDevice或Python依赖链及架构。

2. 在本项目新建禁用配置，替换训练命名空间、本地夹具端点和明确有限超时，删除生产路径、启动数值及自动输出恢复。

3. 按恢复凭据解决原始缺模板，检查源哈希、宏名、列数及有效展开数据库，仅在新工作副本中修复。

4. 仅用所需驱动构建最小IOC，列出注册命令并加载只读数据库；未知命令/字段或未解决宏均为失败。

5. 连接本族本地假传输，执行上文正常与故障夹具，记录CA值、来源时间戳、质量、请求ID、确认ID及独立已知夹具值。

6. 上述检查后才创建型号特定实物调试配置；接线表及测量验收完成前实物输出保持禁用。

### 实物调试验收

下表是验收要求，不是已完成结果。运行前按真实设备规格确定数值容差和安全状态期限。

| 案例 | 所需观察 | 实物状态 |
|---|---|---|
| 身份和接线 | 型号/版本/序列号、端子顺序、固件、电源/极性、电缆图、量程、隔离及核实人 | 未核实 |
| 只读已知输入 | 至少3个已知夹具点，比较原始/工程值及批准容差 | 未运行 |
| 无效/过期/断连 | 质量无效，禁止依赖的新输出请求，不得缓存GOOD许可 | 未运行 |
| 显式低能输出 | 仅操作使能后执行，独立测量真实输出含钳位/限制 | 未运行 |
| STOP/取消/超时 | 有限停止、命令队列清空、实测非活动态，明确报告未确认停止 | 未运行 |
| 重连/重启/重开 | 不自动使能、运动、脉冲或带能重放；结果只读重开 | 未运行 |
| 记录/回退 | 配置/源哈希、时间戳、采样/命令日志、独立参考、容差、操作人/日期及旧正常配置 | 未运行 |

### 排障及完成边界

未知IOC命令：检查可执行程序DBD/注册函数/库版本，模板不能生成缺少的驱动。缺少模板：查看源/依赖清单及恢复候选凭据。数值错误：先比较原始字节/寄存器、状态、比例和独立参考，再修改校准。反复超时：停止写入，检查实物传输设置及过期状态，不自动重复上一输出。

本指南完成表示该族有可追溯集成规范及检查路径，不表示实物支持已完成。保留失败运行、旧正常版本和准确配置。

### 来源与更新记录

Manual ID: `server-wago_mrtof`. 完整输入和SHA-256见集成手册目录；源码、依赖或证据变化后重新生成。

[Integration catalogue](<../../integration/MANUAL_CATALOGUE.json>) · [Source audit](<../../integration/SERVER_SOURCE_INVENTORY.json>)

## 66. 离子阱/平台/引出 I/O、偏转和弯转计算 {#manual-server-wago_trap}

Manual edition 2026-10-25.1. 本版为源审查后的未来集成指南。实际隔离测试、导出页面审查和实物调试属于不同证据类别。

### 此集成用于什么

在明确共享节点所有权下映射离子阱/平台/引出模拟控制及弯转/压力计算。

目标命名空间为 `TRAIN:SIM:LEGACY:WAGO_TRAP:`. 替换命名空间用于未来夹具，不表示该族IOC已实现。

### 先获得一个有用结果

使用本版本 `Start_Lab_Studio.command` 打开模拟器，运行相关电源/真空/温度项目并打开保存报告，再运行下方静态/宏检查。在实物适配器受关卡限制时，先得到可重复学习结果。

[从零开始EPICS安装](<future-installation_ZH.md>) · [设备及供应商指南](<purchasing_ZH.md>)

### 入口文件和依赖

| 项目 | 源码观察值 |
|---|---|
| 文件 | 22 |
| 直接记录定义 | 28 |
| 含历史版本的替换行 | 44 |
| 接口 | Modbus TCP |
| 所需依赖 | EPICS Base; asyn; modbus; global_wago_templates |
| 当前实物证据 | 未进行 |

只作文字检查，勿执行下列入口：

- `wago_trap/st.cmd`
- `wago_trap/st_bk.cmd`

### 完整本地源文件列表

路径相对于指定epics-servers-main源目录。完整哈希见清单，以下短前缀便于比对。源许可证尚未确认，本指南不分发原始旧源码。

| 文件 | SHA-256 前缀 |
|---|---|
| wago_trap/adel-values.txt | ff852655e2771eaf |
| wago_trap/alias.db | a94ee96d0640c752 |
| wago_trap/pid.txt | 497809d49fdee963 |
| wago_trap/pressure_calib.db | 8782cfa91d784580 |
| wago_trap/st.cmd | 9ae824eb89dad542 |
| wago_trap/st_bk.cmd | 22b2d9e17d3f3d91 |
| wago_trap/templates/ai.template | 7224d1e76b3be9dc |
| wago_trap/templates/ai_average.template | e93a298e44b8913c |
| wago_trap/templates/ai_smooth.template | 84d8c7c604aaee5a |
| wago_trap/templates/ai_smooth_for_keithley.template | 3ea0cc1554e54d6a |
| wago_trap/templates/ai_wago_alarms.template | a64cd022bbe0934b |
| wago_trap/templates/ao.template | d469cbbdb931d88e |
| wago_trap/templates/ao_wago_alarms.template | 6cb2843b43406fa3 |
| wago_trap/templates/asynRecord.template | 294e934f65baec29 |
| wago_trap/templates/bi_bit.template | 0736bbb48f1fb783 |
| wago_trap/templates/bi_word.template | 9e95ea1e73293e41 |
| wago_trap/templates/bo_bit.template | 0312093f865d34e2 |
| wago_trap/templates/bo_bit_with_HIGH.template | 247a9a4b3dce079e |
| wago_trap/templates/wago_ai.template | 7224d1e76b3be9dc |
| wago_trap/templates/wago_ao.template | 66d808731afec513 |
| wago_trap/trap.substitutions | bcb69ba17faae6af |
| wago_trap/trapbend.db | bfc4173578cc0649 |

### 设备特定解释与修复

1. st.cmd与st_bk.cmd是不同历史映射，不得合并通道数。观察映射表保留每个源位置，区分版本。

2. 对称/非对称模拟模板和trapbend计算须用已知极性/比例夹具验证。数学反演不是磁场或电极电压实测。

3. 压力校准和电流平滑保留旧系数及平均行为，核实单位及滤波后来源时间戳，不能把过期输入当新测量。

4. 先测一个模拟输入，再测一个低能模拟输出、弯转派生值、输出钳位、共享传输冲突、STOP、重连和重启。隔离获批前平台电源保持实物断开。

### 已就绪、缺少或恢复的内容

原始源：0/1份完整替换文件已展开，1份仍阻塞。宏展开不等于数据库/驱动/实物验证。

只读恢复模板候选：1/1份完整替换文件已展开，0份仍阻塞。宏展开不等于数据库/驱动/实物验证。

采用恢复模板及锁定正式asynRecord的新候选：1/1份完整文件宏展开PASS。完整候选集22/22份通过，产生2788条记录定义。这不替代历史19/22凭据，也不证明已安装驱动版本。

断连配置：`integration/profiles/wago_trap.json` — `PASS`, 28个未来契约名；断连时读写操作明确拒绝I/O。原生驱动：BLOCKED；实物：未核实。

本族清单发现6条未解决加载声明（5个唯一目标）及0项解析发现。外部Base/模块路径属于前提，缺少本地模板或启动文件需恢复或独立编写替代。

| 原始未解决目标 |
|---|
| $(EPICS_BASE)/dbd/modbusApp.dbd |
| ../global_wago_templates/WAGO_analog_IO.template |
| ../global_wago_templates/WAGO_analog_IO_asym.template |
| ../global_wago_templates/ai_average_v2.template |
| ../global_wago_templates/bo_bit_with_HIGH.template |

恢复审查找到19个全局模板候选和5个HPRF源码/补丁候选。所选19个全局模板与比较的同级树一致；这是有限文件比较，不是全树身份或已安装版本保证。

修复后重新检查凭据，不得用笼统通过替代阻塞结果；恢复模板可能不同于历史安装版本。

[SOURCE_MACRO_CHECK](<../../integration/evidence/SOURCE_MACRO_CHECK.json>) · [SOURCE_MACRO_RECOVERY_CHECK](<../../integration/evidence/SOURCE_MACRO_RECOVERY_CHECK.json>) · [PINNED_ASYN_CHECK](<../../integration/evidence/SOURCE_PINNED_ASYN_CHECK.json>) · [SERVER_PREFLIGHT](<../../integration/evidence/SERVER_PREFLIGHT.json>)

### 设备身份和连接图

清点平台/引出WAGO节点、电源编程/监测通道、规管及接地/隔离。电极/磁铁传递函数依赖具体设备。

下图为逻辑接口路径，不是已批准实物接线；连接前填写准确型号/版本、供电、端子、公共端/屏蔽、方向和核实人。

```text
CA client -> isolated IOC -> serialized Modbus TCP owner
                          -> exact WAGO head -> ordered I/O + field feeds + end
                          -> low-energy fixture / independent measured feedback
```

| 接口 | 连接 | 验证 |
|---|---|---|
| 以太网 | IOC至准确WAGO头站 | 唯一所有者、隔离测试端口、不使用旧端点 |
| 系统/现场电源 | 已核实电源域及熔断器 | 计算系统/现场/线圈电流及触点连续性 |
| AI/DI | 已知电压/电流/开关夹具 | 准确端子范围、公共端/屏蔽、极性和状态 |
| AO/DO | 首次仅DMM/模拟负载 | 额定负载、抑制、禁用启动和停止状态 |
| 独立反馈 | 分开的测量监测/限位 | 不可把请求/寄存器回显称实物状态 |

可编辑记录：[CONNECTION_WORKSHEET.csv](<../../integration/reference/CONNECTION_WORKSHEET.csv>). 不从名称推断端子编号或电源轨。

### 观察到的Modbus映射，不是已批准映射

FC/起始/长度为源码字面声明。起始是驱动地址，不是40001显示编号；位功能长度按位，寄存器功能按16位字。数字类型0须按所选modbus版本解释；轮询AO映像回显不是独立实物反馈。

| 源/行 | 逻辑端口 | FC / start / n | 类型/轮询ms | 版本 |
|---|---|---|---|---|
| st.cmd:31 | Trap_AI | FC4 / 0 / 16 | 0 / 100 | 源 |
| st.cmd:32 | Trap_AO | FC6 / 0 / 8 | 0 / 1 | 源 |
| st.cmd:33 | Trap_DO | FC5 / 0 / 8 | 0 / 1 | 源 |
| st.cmd:35 | Trap_platform_AI | FC4 / 0 / 12 | 0 / 100 | 源 |
| st.cmd:36 | Trap_platform_AO | FC6 / 0 / 8 | 0 / 1 | 源 |
| st.cmd:37 | Trap_platform_DO | FC5 / 0 / 4 | 0 / 1 | 源 |
| st.cmd:39 | TrapExt_DI | FC2 / 0 / 2 | 0 / 100 | 源 |
| st.cmd:40 | TrapExt_DO | FC5 / 0 / 12 | 0 / 1 | 源 |
| st.cmd:41 | TrapExt_AI | FC4 / 0 / 22 | 0 / 100 | 源 |
| st.cmd:42 | TrapExt_AO | FC6 / 0 / 12 | 0 / 1 | 源 |
| st_bk.cmd:31 | Trap_AI | FC4 / 0 / 12 | 0 / 100 | 历史 |
| st_bk.cmd:32 | Trap_AO | FC6 / 0 / 8 | 0 / 1 | 历史 |
| st_bk.cmd:33 | Trap_DO | FC5 / 0 / 8 | 0 / 1 | 历史 |
| st_bk.cmd:35 | Trap_platform_AI | FC4 / 0 / 12 | 0 / 100 | 历史 |
| st_bk.cmd:36 | Trap_platform_AO | FC6 / 0 / 8 | 0 / 1 | 历史 |
| st_bk.cmd:37 | Trap_platform_DO | FC5 / 0 / 4 | 0 / 1 | 历史 |
| st_bk.cmd:39 | TrapExt_DI | FC2 / 0 / 2 | 0 / 100 | 历史 |
| st_bk.cmd:40 | TrapExt_DO | FC5 / 0 / 12 | 0 / 1 | 历史 |
| st_bk.cmd:41 | TrapExt_AI | FC4 / 0 / 22 | 0 / 100 | 历史 |
| st_bk.cmd:42 | TrapExt_AO | FC6 / 0 / 12 | 0 / 1 | 历史 |

核实准确模块顺序、可选状态/控制字节、符号、位/字顺序、比例、看门狗和上电行为。表中任何行均不批准实物写入。

### 从零开始构建与离线检查

在版本目录运行。下列命令使用已安装正式EPICS `msi` 宏展开器，不启动IOC或执行启动文件。原始展开内容保留私有，生成摘要已脱敏。

```sh
cd /Volumes/PSSD/codex/epics/releases/2026-10-25.1
../../runtime/py312/bin/python -B integration/tools/check_sources.py
../../runtime/py312/bin/python -B integration/tools/check_with_asyn_template.py
../../runtime/py312/bin/python -B integration/tools/preflight_servers.py
```

预期：第一项保留原始/恢复的展开及阻塞数量；锁定asyn候选22/22份宏文件通过；预检12个断连契约通过且必须拒绝读写。这些均不代表全部设备PASS。查看本族行，不能转移其他族通过证据；原始源不变。

1. 阅读未来安装指南，确认准确Base/asyn/modbus/StreamDevice或Python依赖链及架构。

2. 在本项目新建禁用配置，替换训练命名空间、本地夹具端点和明确有限超时，删除生产路径、启动数值及自动输出恢复。

3. 按恢复凭据解决原始缺模板，检查源哈希、宏名、列数及有效展开数据库，仅在新工作副本中修复。

4. 仅用所需驱动构建最小IOC，列出注册命令并加载只读数据库；未知命令/字段或未解决宏均为失败。

5. 连接本族本地假传输，执行上文正常与故障夹具，记录CA值、来源时间戳、质量、请求ID、确认ID及独立已知夹具值。

6. 上述检查后才创建型号特定实物调试配置；接线表及测量验收完成前实物输出保持禁用。

### 实物调试验收

下表是验收要求，不是已完成结果。运行前按真实设备规格确定数值容差和安全状态期限。

| 案例 | 所需观察 | 实物状态 |
|---|---|---|
| 身份和接线 | 型号/版本/序列号、端子顺序、固件、电源/极性、电缆图、量程、隔离及核实人 | 未核实 |
| 只读已知输入 | 至少3个已知夹具点，比较原始/工程值及批准容差 | 未运行 |
| 无效/过期/断连 | 质量无效，禁止依赖的新输出请求，不得缓存GOOD许可 | 未运行 |
| 显式低能输出 | 仅操作使能后执行，独立测量真实输出含钳位/限制 | 未运行 |
| STOP/取消/超时 | 有限停止、命令队列清空、实测非活动态，明确报告未确认停止 | 未运行 |
| 重连/重启/重开 | 不自动使能、运动、脉冲或带能重放；结果只读重开 | 未运行 |
| 记录/回退 | 配置/源哈希、时间戳、采样/命令日志、独立参考、容差、操作人/日期及旧正常配置 | 未运行 |

### 排障及完成边界

未知IOC命令：检查可执行程序DBD/注册函数/库版本，模板不能生成缺少的驱动。缺少模板：查看源/依赖清单及恢复候选凭据。数值错误：先比较原始字节/寄存器、状态、比例和独立参考，再修改校准。反复超时：停止写入，检查实物传输设置及过期状态，不自动重复上一输出。

本指南完成表示该族有可追溯集成规范及检查路径，不表示实物支持已完成。保留失败运行、旧正常版本和准确配置。

### 来源与更新记录

Manual ID: `server-wago_trap`. 完整输入和SHA-256见集成手册目录；源码、依赖或证据变化后重新生成。

[Integration catalogue](<../../integration/MANUAL_CATALOGUE.json>) · [Source audit](<../../integration/SERVER_SOURCE_INVENTORY.json>)

## 67. 离线/垂直束线电源和真空定义；缺少启动脚本 {#manual-server-wago_vertical}

Manual edition 2026-10-25.1. 本版为源审查后的未来集成指南。实际隔离测试、导出页面审查和实物调试属于不同证据类别。

### 此集成用于什么

恢复离线/垂直束线电源和真空定义，同时明确缺少启动/过程映像。

目标命名空间为 `TRAIN:SIM:LEGACY:WAGO_VERTICAL:`. 替换命名空间用于未来夹具，不表示该族IOC已实现。

### 先获得一个有用结果

使用本版本 `Start_Lab_Studio.command` 打开模拟器，运行相关电源/真空/温度项目并打开保存报告，再运行下方静态/宏检查。在实物适配器受关卡限制时，先得到可重复学习结果。

[从零开始EPICS安装](<future-installation_ZH.md>) · [设备及供应商指南](<purchasing_ZH.md>)

### 入口文件和依赖

| 项目 | 源码观察值 |
|---|---|
| 文件 | 7 |
| 直接记录定义 | 14 |
| 含历史版本的替换行 | 43 |
| 接口 | Modbus TCP candidate; map absent |
| 所需依赖 | EPICS Base; asyn; modbus; global_wago_templates; missing startup/process map |
| 当前实物证据 | 未进行 |

本族没有IOC启动文件；Python桥入口或替换定义仍需显式配置适配器。

### 完整本地源文件列表

路径相对于指定epics-servers-main源目录。完整哈希见清单，以下短前缀便于比对。源许可证尚未确认，本指南不分发原始旧源码。

| 文件 | SHA-256 前缀 |
|---|---|
| wago_vertical/local_templates/ai_smooth.template | 60995b6c4e013b26 |
| wago_vertical/local_templates/bo_enable.template | ac965fcacfd4b6a8 |
| wago_vertical/local_templates/calcPressure.template | 45b840e86d53cb85 |
| wago_vertical/local_templates/calcPressureCapacitive.template | 47b9c1c8332edec6 |
| wago_vertical/local_templates/calcPressureHighPressureHe.template | 712bda14a04e9db6 |
| wago_vertical/upstairs_offline.substitutions | 15ab933aec937f8e |
| wago_vertical/vertical_safety.db | 386858e7a85ca0c5 |

### 设备特定解释与修复

1. 存在upstairs_offline.substitutions与vertical_safety.db，但没有启动文件或drvModbusAsynConfigure声明，不能称为就绪实物IOC。

2. 恢复候选后可测试模板/记录宏展开，但传输、单元号、功能码、起始地址、长度及上电行为仍未核实。

3. 不要因端口名相似就复制前端/离子阱映射。仅按未来准确节点顺序生成新的禁用配置。

4. 实物写入前须提供经审查的新启动文件、本地假Modbus夹具、命名空间所有权、质量/超时测试及禁用启动/STOP/不重放证据；此前实物调试正确状态为BLOCKED。

### 已就绪、缺少或恢复的内容

原始源：0/1份完整替换文件已展开，1份仍阻塞。宏展开不等于数据库/驱动/实物验证。

只读恢复模板候选：1/1份完整替换文件已展开，0份仍阻塞。宏展开不等于数据库/驱动/实物验证。

采用恢复模板及锁定正式asynRecord的新候选：1/1份完整文件宏展开PASS。完整候选集22/22份通过，产生2788条记录定义。这不替代历史19/22凭据，也不证明已安装驱动版本。

断连配置：`integration/profiles/wago_vertical.json` — `PASS`, 14个未来契约名；断连时读写操作明确拒绝I/O。原生驱动：BLOCKED；实物：未核实。

本族清单发现5条未解决加载声明（5个唯一目标）及0项解析发现。外部Base/模块路径属于前提，缺少本地模板或启动文件需恢复或独立编写替代。

| 原始未解决目标 |
|---|
| ../global_wago_templates/ai.template |
| ../global_wago_templates/ao.template |
| ../global_wago_templates/bi_bit.template |
| ../global_wago_templates/bo_bit.template |
| ../global_wago_templates/spellman_MPS_series_io_with_interlocks.template |

恢复审查找到19个全局模板候选和5个HPRF源码/补丁候选。所选19个全局模板与比较的同级树一致；这是有限文件比较，不是全树身份或已安装版本保证。

修复后重新检查凭据，不得用笼统通过替代阻塞结果；恢复模板可能不同于历史安装版本。

[SOURCE_MACRO_CHECK](<../../integration/evidence/SOURCE_MACRO_CHECK.json>) · [SOURCE_MACRO_RECOVERY_CHECK](<../../integration/evidence/SOURCE_MACRO_RECOVERY_CHECK.json>) · [PINNED_ASYN_CHECK](<../../integration/evidence/SOURCE_PINNED_ASYN_CHECK.json>) · [SERVER_PREFLIGHT](<../../integration/evidence/SERVER_PREFLIGHT.json>)

### 设备身份和连接图

没有启动源确认头站或通道映像。选定实物前确认未来耦合器/控制器、端子顺序、电源、规管及执行器。

下图为逻辑接口路径，不是已批准实物接线；连接前填写准确型号/版本、供电、端子、公共端/屏蔽、方向和核实人。

```text
CA client -> isolated IOC -> serialized Modbus TCP owner
                          -> exact WAGO head -> ordered I/O + field feeds + end
                          -> low-energy fixture / independent measured feedback
```

| 接口 | 连接 | 验证 |
|---|---|---|
| 以太网 | IOC至准确WAGO头站 | 唯一所有者、隔离测试端口、不使用旧端点 |
| 系统/现场电源 | 已核实电源域及熔断器 | 计算系统/现场/线圈电流及触点连续性 |
| AI/DI | 已知电压/电流/开关夹具 | 准确端子范围、公共端/屏蔽、极性和状态 |
| AO/DO | 首次仅DMM/模拟负载 | 额定负载、抑制、禁用启动和停止状态 |
| 独立反馈 | 分开的测量监测/限位 | 不可把请求/寄存器回显称实物状态 |

可编辑记录：[CONNECTION_WORKSHEET.csv](<../../integration/reference/CONNECTION_WORKSHEET.csv>). 不从名称推断端子编号或电源轨。

### 协议与地址约定

本族没有Modbus映射。应按上文型号特定字节、VISA或RF约定；缺少所需过程映像时按真实节点建立。记录请求、完整回复、超时、报文/状态、单位换算和通道所有权。

### 从零开始构建与离线检查

在版本目录运行。下列命令使用已安装正式EPICS `msi` 宏展开器，不启动IOC或执行启动文件。原始展开内容保留私有，生成摘要已脱敏。

```sh
cd /Volumes/PSSD/codex/epics/releases/2026-10-25.1
../../runtime/py312/bin/python -B integration/tools/check_sources.py
../../runtime/py312/bin/python -B integration/tools/check_with_asyn_template.py
../../runtime/py312/bin/python -B integration/tools/preflight_servers.py
```

预期：第一项保留原始/恢复的展开及阻塞数量；锁定asyn候选22/22份宏文件通过；预检12个断连契约通过且必须拒绝读写。这些均不代表全部设备PASS。查看本族行，不能转移其他族通过证据；原始源不变。

1. 阅读未来安装指南，确认准确Base/asyn/modbus/StreamDevice或Python依赖链及架构。

2. 在本项目新建禁用配置，替换训练命名空间、本地夹具端点和明确有限超时，删除生产路径、启动数值及自动输出恢复。

3. 按恢复凭据解决原始缺模板，检查源哈希、宏名、列数及有效展开数据库，仅在新工作副本中修复。

4. 仅用所需驱动构建最小IOC，列出注册命令并加载只读数据库；未知命令/字段或未解决宏均为失败。

5. 连接本族本地假传输，执行上文正常与故障夹具，记录CA值、来源时间戳、质量、请求ID、确认ID及独立已知夹具值。

6. 上述检查后才创建型号特定实物调试配置；接线表及测量验收完成前实物输出保持禁用。

### 实物调试验收

下表是验收要求，不是已完成结果。运行前按真实设备规格确定数值容差和安全状态期限。

| 案例 | 所需观察 | 实物状态 |
|---|---|---|
| 身份和接线 | 型号/版本/序列号、端子顺序、固件、电源/极性、电缆图、量程、隔离及核实人 | 未核实 |
| 只读已知输入 | 至少3个已知夹具点，比较原始/工程值及批准容差 | 未运行 |
| 无效/过期/断连 | 质量无效，禁止依赖的新输出请求，不得缓存GOOD许可 | 未运行 |
| 显式低能输出 | 仅操作使能后执行，独立测量真实输出含钳位/限制 | 未运行 |
| STOP/取消/超时 | 有限停止、命令队列清空、实测非活动态，明确报告未确认停止 | 未运行 |
| 重连/重启/重开 | 不自动使能、运动、脉冲或带能重放；结果只读重开 | 未运行 |
| 记录/回退 | 配置/源哈希、时间戳、采样/命令日志、独立参考、容差、操作人/日期及旧正常配置 | 未运行 |

### 排障及完成边界

未知IOC命令：检查可执行程序DBD/注册函数/库版本，模板不能生成缺少的驱动。缺少模板：查看源/依赖清单及恢复候选凭据。数值错误：先比较原始字节/寄存器、状态、比例和独立参考，再修改校准。反复超时：停止写入，检查实物传输设置及过期状态，不自动重复上一输出。

本指南完成表示该族有可追溯集成规范及检查路径，不表示实物支持已完成。保留失败运行、旧正常版本和准确配置。

### 来源与更新记录

Manual ID: `server-wago_vertical`. 完整输入和SHA-256见集成手册目录；源码、依赖或证据变化后重新生成。

[Integration catalogue](<../../integration/MANUAL_CATALOGUE.json>) · [Source audit](<../../integration/SERVER_SOURCE_INVENTORY.json>)

## 68. 从零建立未来EPICS实验室 {#manual-future-installation}

Manual edition 2026-10-25.1. 本版为源审查后的未来集成指南。实际隔离测试、导出页面审查和实物调试属于不同证据类别。

### 先在这台Mac得到第一个结果

维护中的Python模拟器和传统EPICS Base IOC属于两个独立环境。通过`Start_Lab_Studio.command`运行完整电源/真空/温度实验、保存并重开报告。下方原生从零检查使用已安装EPICS工具验证新编写的小型IOC，不启动任何导入服务器。

[第一次模拟实验](<start-here_ZH.md>) · [Python模拟器安装](<installation_ZH.md>)

### 运行有限的原生从零检查

```sh
cd /Volumes/PSSD/codex/epics/releases/2026-10-25.1
../../runtime/py312/bin/python -B integration/tools/validate_zero1.py
```

运行后阅读`integration/evidence/ZERO1_IOC_CHECK.json`。只有实际状态及列明观察才能证明通过。脚本须管理并关闭自己的本地IOC/客户端，使用替换命名空间和回环网络，实物设备保持断开。

当前保存凭据状态：`PASS`. 复用证据前检查测试范围；新编写演示不证明12个旧设备族已构建或可控制真实仪器。

[ZERO1_IOC_CHECK.json](<../../integration/evidence/ZERO1_IOC_CHECK.json>)

### 原生示例：操作及预期观察

以下为保存PASS凭据中的软件观察，不是实物电气输出测量。

[打开已保存原生示例报告](<../../integration/evidence/zero1-20261025-160045-196727/report.html>)

| 步骤 | 数值或文件 | 含义 |
|---|---|---|
| 命名空间 | TRAIN:SIM:ZERO1: | 仅新编写的本地教学记录 |
| 非活动启动 | ENABLE=0、REQUEST=0、ACK=0 | 没有使能输出 |
| 禁用时请求 | 禁用时请求5V -\> ACK 0 V | 请求与确认保持分开 |
| 显式使能 | ENABLE=1 -\> ACK 5 V | ACK是计算回显，不是电压测量 |
| 原生驱动限值 | 请求31V -\> REQUEST 10 V | 原生ao驱动限值钳制软件请求 |
| STOP | STOP请求 -\> ENABLE 0、ACK 0 | STOP撤销软件许可 |
| 重启 | REQUEST 0、ENABLE 0、ACK 0 | 不重放请求或使能 |
| 保存结果 | events.csv、report.html及receipt.json | 已检查CSV重开 |
| 所有权 | 端口6264/6265及所属子进程释放 | 已检查资源冲突及清理 |

### 软件版本及支持边界

已安装Mac EPICS工具链保留，并与未来Linux构建选择独立测试；其二进制架构和版本记录在凭据中。学习时不要覆盖。下列源码引用已按正式仓库核实，这证明身份，不证明相互构建兼容性或Linux已安装完成。

[SOFTWARE_LOCK.json](<../../integration/SOFTWARE_LOCK.json>)

已安装Mac工具：Base 7.0.5，架构darwin-x86。本地路径保留在安装记录，必要时把EPICS_BASE设为所选现有安装。

| 仓库 | 标签 | 提交前缀 | 参考 |
|---|---|---|---|
| epics-base/epics-base | R7.0.10 | bf11a0c31c919ba8 | [official source](https://github.com/epics-base/epics-base/tree/R7.0.10) |
| epics-modules/asyn | R4-46 | 76f6164757d54b0b | [official source](https://github.com/epics-modules/asyn/tree/R4-46) |
| epics-modules/modbus | R3-4 | 4a1276b0efa6f378 | [official source](https://github.com/epics-modules/modbus/tree/R3-4) |
| paulscherrerinstitute/StreamDevice | 2.8.26 | 668d1d525509604a | [official source](https://github.com/paulscherrerinstitute/StreamDevice/tree/2.8.26) |

下方命令在克隆后核实完整提交。标签是选定候选，组合驱动栈尚未经构建测试。

### 构建未来Linux IOC环境

准确下载/构建命令按已核实软件锁。本Linux路线是文档流程，不是本版本已执行的Linux构建。

```sh
set -euo pipefail
# Run in the project release directory on the chosen Linux host.
sudo apt-get update
sudo apt-get install build-essential perl git libreadline-dev
export EPICS_FUTURE_ROOT="$PWD/integration/native-build"
mkdir -p "$EPICS_FUTURE_ROOT/logs"
git clone --recursive --branch R7.0.10 https://github.com/epics-base/epics-base.git \
  "$EPICS_FUTURE_ROOT/base"
test "$(git -C "$EPICS_FUTURE_ROOT/base" rev-parse HEAD)" = \
  "bf11a0c31c919ba85ba2e23b72bcf0b5f9f62e77"
git -C "$EPICS_FUTURE_ROOT/base" submodule update --init --recursive
git clone --recursive --branch R4-46 https://github.com/epics-modules/asyn.git \
  "$EPICS_FUTURE_ROOT/asyn"
test "$(git -C "$EPICS_FUTURE_ROOT/asyn" rev-parse HEAD)" = \
  "76f6164757d54b0b7dae22a911fe78fd20a95525"
git -C "$EPICS_FUTURE_ROOT/asyn" submodule update --init --recursive
git clone --recursive --branch R3-4 https://github.com/epics-modules/modbus.git \
  "$EPICS_FUTURE_ROOT/modbus"
test "$(git -C "$EPICS_FUTURE_ROOT/modbus" rev-parse HEAD)" = \
  "4a1276b0efa6f378a6dcbe58a10a1d73a44c7ed3"
git -C "$EPICS_FUTURE_ROOT/modbus" submodule update --init --recursive
git clone --recursive --branch 2.8.26 https://github.com/paulscherrerinstitute/StreamDevice.git \
  "$EPICS_FUTURE_ROOT/stream"
test "$(git -C "$EPICS_FUTURE_ROOT/stream" rev-parse HEAD)" = \
  "668d1d525509604ab4ccd7382022dfb469c99841"
git -C "$EPICS_FUTURE_ROOT/stream" submodule update --init --recursive
make -C "$EPICS_FUTURE_ROOT/base" -j2 2>&1 | tee "$EPICS_FUTURE_ROOT/logs/base.log"
make -C "$EPICS_FUTURE_ROOT/base" runtests 2>&1 | tee "$EPICS_FUTURE_ROOT/logs/base-tests.log"
export EPICS_BASE="$EPICS_FUTURE_ROOT/base"
export EPICS_HOST_ARCH="$("$EPICS_BASE/startup/EpicsHostArch")"
export PATH="$EPICS_BASE/bin/$EPICS_HOST_ARCH:$PATH"
printf 'EPICS_BASE=%s\n' \
  "$EPICS_BASE" > "$EPICS_FUTURE_ROOT/asyn/configure/RELEASE.local"
make -C "$EPICS_FUTURE_ROOT/asyn" -j2 2>&1 | tee "$EPICS_FUTURE_ROOT/logs/asyn.log"
printf 'EPICS_BASE=%s\nASYN=%s\n' \
  "$EPICS_BASE" "$EPICS_FUTURE_ROOT/asyn" \
  > "$EPICS_FUTURE_ROOT/modbus/configure/RELEASE.local"
make -C "$EPICS_FUTURE_ROOT/modbus" -j2 2>&1 | tee "$EPICS_FUTURE_ROOT/logs/modbus.log"
printf 'EPICS_BASE=%s\nASYN=%s\nCALC=\nPCRE=\n' \
  "$EPICS_BASE" "$EPICS_FUTURE_ROOT/asyn" \
  > "$EPICS_FUTURE_ROOT/stream/configure/RELEASE.local"
make -C "$EPICS_FUTURE_ROOT/stream" -j2 2>&1 | tee "$EPICS_FUTURE_ROOT/logs/stream.log"
```

每次构建前检查configure/RELEASE.local或文档规定的覆盖文件，设置EPICS_BASE为所选Base目录，依赖模块ASYN为所选asyn构建顶层。仅当本族需要时安装calc、autosave、seq、PCRE或厂商SDK等可选支持。保留源包哈希、标签/提交、编译器/架构和构建日志。旧Modbus数值类型必须按版本解释后再用。

### 建立第一个隔离应用

使用所选Base的makeBaseApp.pl建立示例应用，再明确编辑configure/RELEASE.local及应用Makefile/DBD，保持单独构建asyn/modbus/StreamDevice的准确路径。先仅加载新编写只读夹具数据库；旧st.cmd、shell包含、数值恢复文件或网络端点都不是安装测试。

IOC二进制需要正确DBD注册及链接库，仅在RELEASE写ASYN或MODBUS不会注册命令。串口/TCP协议需设置STREAM_PROTOCOL_PATH并绑定已定义asyn总线；Modbus需配置传输、interpose层及选定功能/地址块。

```sh
mkdir -p integration/native-build/firstIOC
cd integration/native-build/firstIOC
"$EPICS_FUTURE_ROOT/base/bin/$EPICS_HOST_ARCH/makeBaseApp.pl" -t example firstIOC
"$EPICS_FUTURE_ROOT/base/bin/$EPICS_HOST_ARCH/makeBaseApp.pl" -i -t example firstIOC
```

以上命令依赖前文已建立的Base路径及EPICS_HOST_ARCH。生成示例I/O保持本地，与实物断开。

### 使用正确Modbus和StreamDevice约定

Modbus启动链为`drvAsynIPPortConfigure → modbusInterposeConfig → drvModbusAsynConfigure`。按准确设备核实功能码、PDU零基地址、数量、符号、字节/字序和比例；链接使用正式`@asyn`/`@asynMask`接口，不能以虚构READ/COIL_WRITE后缀替代。

StreamDevice以`out`发送、`in`解析；例如*OPC?必须发出后再解析正式回复。保留具体型号的ACK/ENQ或二进制报文。仅选协议而未绑定总线是不完整配置。请求、设备确认及独立测量必须区分。

### 有序引入全部十二个旧设备族

全部指定设备族均有独立安装、源、连接及验收指南：

- [mrtof_pressure](<server-mrtof_pressure_ZH.md>)
- [spigrf](<server-spigrf_ZH.md>)
- [traprf](<server-traprf_ZH.md>)
- [teslameter](<server-teslameter_ZH.md>)
- [wago_collinear](<server-wago_collinear_ZH.md>)
- [wago_collinear_hammer](<server-wago_collinear_hammer_ZH.md>)
- [wago_cooler](<server-wago_cooler_ZH.md>)
- [wago_frontend](<server-wago_frontend_ZH.md>)
- [wago_igisol_gas_recycling](<server-wago_igisol_gas_recycling_ZH.md>)
- [wago_mrtof](<server-wago_mrtof_ZH.md>)
- [wago_trap](<server-wago_trap_ZH.md>)
- [wago_vertical](<server-wago_vertical_ZH.md>)

先使用源目录及宏展开凭据。按记录哈希恢复19个全局模板候选及HPRF源码候选，不盲目替换整树。当前清单保留历史版本和阻塞依赖。只有本族本地IOC/客户端运行才能关闭其软件集成关卡，只有连接设备测量才能关闭实物验收。

### 连接一个实物设备

清点准确设备/控制器/端子版本及按顺序的过程映像。接线表填写供电、信号范围/方向、针脚标签、公共端/屏蔽、隔离、驱动/负载及独立反馈。以一个已知输入和一个低能模拟输出开始。默认仍为模拟，实物调试是显式禁用配置。

先读取身份/状态并比较已知参考点，测试无效/过期/断连，再显式使能一个有限输出。验证STOP、超时、重启和重开不重放，保存原始采样/命令、配置/源哈希、容差及操作观察。不得把未经核实40001映射、普通安全许可记录或初值为真的软件互锁直接用于实物。

[CONNECTION_WORKSHEET.csv](<../../integration/reference/CONNECTION_WORKSHEET.csv>) · [附条件BOM及官方链接](<purchasing_ZH.md>)

### 排障及尚未测试内容

未知IOC命令通常表示二进制缺少驱动注册/DBD/库，不是需要换IP。缺模板是依赖问题，按准确恢复候选检查宏。数值错误先查原始值/状态/单位，再改校准。重复PV或共享传输需唯一所有者。超时/过期禁止新的依赖请求，绝不自动重使能。

Mac原生演示成功不能认证新Linux构建、所有旧IOC、VISA后端、真实串口/RF/Modbus传输或实物安全。这些分别保留待定/阻塞状态，并保留旧正常版本。

### 来源与更新记录

Manual ID: `future-installation`. 完整输入和SHA-256见集成手册目录；源码、依赖或证据变化后重新生成。

[Integration catalogue](<../../integration/MANUAL_CATALOGUE.json>) · [Source audit](<../../integration/SERVER_SOURCE_INVENTORY.json>)

## 69. 实验室设备、连接及供应商指南 {#manual-purchasing}

Manual edition 2026-10-25.1. 本版为源审查后的未来集成指南。实际隔离测试、导出页面审查和实物调试属于不同证据类别。

### 为明确实验采购

收货地区为芬兰和中国。现有准确设备型号、预算及首个实物子系统仍未知。订货前清点已购套件和设备。最小学习台为一个已确认输入、一个低能输出、限流电源及独立电表，优先复用兼容已有设备。未来完整实验室需另行批准BOM。

### 按此顺序选择

1. 填写身份/照片清单：厂商、完整订货号/后缀、版本、序列号、固件、电缆、手册和当前归属。资料文件名或历史Ready状态不证明已拥有。

2. 选择首个学习结果：WAGO电压/开关夹具、已确认串口规管、台式电源或其他有限设备族。明确类型/量程、通道数、更新率、质量及停止状态。

3. 向厂商或确认的区域代理询价完整兼容包，含控制器、端子、现场电源馈入、终端、服务电缆/软件、连接器、外壳和测试负载。

4. 把报价转成订单前解决下列条件项。本指南没有采购、发送联系消息或比较价格。

### 芬兰和中国询价表

| 问题 | 每个目的地分别记录 |
|---|---|
| 交付 | 芬兰或中国、收货地址、所需日期及本地支持联系人 |
| 准确配置 | 完整型号/后缀/版本、模块顺序、信号范围、通道及附件 |
| 电气兼容 | 厂商批准输入电源/插头、系统/现场24V预算、隔离及外壳，不假定市电额定值 |
| 商务条款 | 币种、税费/运输/进口处理、报价有效期、保修及本地维修，由销售方确认 |
| 软件和协议 | 所需许可、固件、诊断电缆、SDK/运行时及正式协议文档 |
| 验收 | 出厂证据、所选本地低能调试计划及退回/维修流程 |

### 正式公司和商品链接

以下链接按列明身份/规格范围于2026-10-25检查。商品页面不等于库存、价格、特定负载适用性或区域代理资格证明。使用官方国家选择器，或请厂商确认当前芬兰/中国销售渠道。

### WAGO · 750-362

未来过程I/O头站候选

已检查规格：第4代Modbus TCP现场总线耦合器

选择条件：先确认已有头站；并非已批准的旧750-352直接替代。核实固件、端子支持及过程映像。

数量依据：One only if required by verified bench design

[官方公司](https://www.wago.com/) · [官方商品](https://www.wago.com/global/i-o-systems/fieldbus-coupler-modbus-tcp/p/750-362)

核实范围：Official product page checked 2026-10-25; no price, availability or installed-device compatibility verified

### WAGO · 750-430

开关/限位教学输入

已检查规格：8路24VDC数字输入，3ms

选择条件：24V输入须用合适传感器/触点接线；不能直连Pi3.3V GPIO。

数量依据：One only if required by verified bench design

[官方公司](https://www.wago.com/) · [官方商品](https://www.wago.com/global/i-o-systems/8-channel-digital-input/p/750-430)

核实范围：Official product page checked 2026-10-25; no price, availability or installed-device compatibility verified

### WAGO · 750-530

低能指示灯/驱动请求

已检查规格：8路24VDC数字输出，0.5A

选择条件：核实单路/总负载、保护、抑制及独立供电；不能当安全继电器。

数量依据：One only if required by verified bench design

[官方公司](https://www.wago.com/) · [官方商品](https://www.wago.com/global/i-o-systems/8-channel-digital-output/p/750-530)

核实范围：Official product page checked 2026-10-25; no price, availability or installed-device compatibility verified

### WAGO · 750-468

电压监测教学输入

已检查规格：4路0..10V单端模拟输入

选择条件：这不是RTD端子。核实公共参考及原始编码。

数量依据：One only if required by verified bench design

[官方公司](https://www.wago.com/) · [官方商品](https://www.wago.com/us/controllers-bus-couplers-i-o/4-channel-analog-input/p/750-468)

核实范围：Official product page checked 2026-10-25; no price, availability or installed-device compatibility verified

### WAGO · 750-559

向电表/模拟输入输出教学设定

已检查规格：4路0..10V模拟输出

选择条件：验证量程/比例和电表读回；首课不接高压电源。

数量依据：One only if required by verified bench design

[官方公司](https://www.wago.com/) · [官方商品](https://www.wago.com/global/i-o-systems/4-channel-analog-output/p/750-559)

核实范围：Official product page checked 2026-10-25; no price, availability or installed-device compatibility verified

### WAGO · 750-461

可选温度传感器输入

已检查规格：2路Pt100/RTD输入

选择条件：完整后缀重要：Pt100/Pt1000及状态编码不同。匹配探头和2/3/4线支持。

数量依据：One only if required by verified bench design

[官方公司](https://www.wago.com/) · [官方商品](https://www.wago.com/global/i-o-systems/2-channel-analog-input/p/750-461)

核实范围：Official product page checked 2026-10-25; no price, availability or installed-device compatibility verified

### WAGO · 750-517

可选隔离低能触点

已检查规格：2路转换继电器输出，AC250V、1A

选择条件：额定1A而非16A。按准确负载类别及独立隔离/保护选用。

数量依据：One only if required by verified bench design

[官方公司](https://www.wago.com/) · [官方商品](https://www.wago.com/global/i-o-systems/2-channel-relay-output/p/750-517)

核实范围：Official product page checked 2026-10-25; no price, availability or installed-device compatibility verified

### WAGO · 750-600

节点端站

已检查规格：I/O端站模块

选择条件：包括正确端站及完整有序端子表。

数量依据：One only if required by verified bench design

[官方公司](https://www.wago.com/) · [官方商品](https://www.wago.com/us/controllers-bus-couplers-i-o/end-module/p/750-600)

核实范围：Official product page checked 2026-10-25; no price, availability or installed-device compatibility verified

### WAGO · 787-722

可选工程柜供电

已检查规格：Eco电源，24VDC、5A输出

选择条件：市电安装需合适外壳、保护和合格安装。初学台架优先批准的封闭限流24V电源。750-602只是无源现场馈电，并非AC/DC电源。

数量依据：One only if required by verified bench design

[官方公司](https://www.wago.com/) · [官方商品](https://www.wago.com/global/power-supply-modules/power-supply/p/787-722)

核实范围：Official product page checked 2026-10-25; no price, availability or installed-device compatibility verified

### Moxa · NPort5150

可选以太网串口桥

已检查规格：RS232/422/485串口设备服务器

选择条件：选择透明TCP服务器模式、准确串口设置和电缆；先核实已有桥。真正RS232不是TTL UART。

数量依据：One only if required by verified bench design

[官方公司](https://www.moxa.com/) · [官方商品](https://www.moxa.com/en/products/industrial-edge-connectivity/serial-device-servers/general-device-servers/nport-5100-series/nport-5150)

核实范围：Official product page checked 2026-10-25; no price, availability or installed-device compatibility verified

### RBD Instruments · 9103 variants

可选电流测量

已检查规格：USB控制微微安计系列；偏置/高压版本不同

选择条件：报价前确认准确型号、浮地/偏置能力、屏蔽电缆及校准。teslameter文件名不能证明磁传感器。

数量依据：One only if required by verified bench design

[官方公司](https://www.rbdinstruments.com/) · [官方商品](https://www.rbdinstruments.com/products/picoammeter.html)

核实范围：Official product page checked 2026-10-25; no price, availability or installed-device compatibility verified

### iseg · EHS family

后续工程高压分支

已检查规格：多路高压模块系列

选择条件：指定电压/极性/电流/路数、兼容机箱/控制器、连接器及独立联锁后再报价。

数量依据：No beginner purchase; per approved experiment design

[官方公司](https://iseg-hv.com/) · [官方商品](https://iseg-hv.com/en/products/detail/EHS)

核实范围：Official product page checked 2026-10-25; no price, availability or installed-device compatibility verified

### Spellman · MPS family

后续模拟编程高压分支

已检查规格：10W高压模块系列；型号/选件决定接口

选择条件：准确极性/额定/选件改变接线；旧映像不能作为采购批准。需要独立禁止输出。

数量依据：No beginner purchase; per approved experiment design

[官方公司](https://www.spellmanhv.com/) · [官方商品](https://www.spellmanhv.com/-/media/en/Products/MPS.pdf)

核实范围：Official product page checked 2026-10-25; no price, availability or installed-device compatibility verified

### WIENER · MPOD system

可选原生EPICS/SNMP机箱分支

已检查规格：带不同控制器选项的模块式低/高压机箱系列

选择条件：匹配机箱/背板/模块/控制器/连接器；购买前确认实际原生IOC或SNMP选项。

数量依据：No beginner purchase; per approved experiment design

[官方公司](https://www.wiener-d.com/) · [官方商品](https://www.wiener-d.com/power-supplies/mpod-lv-hv/)

核实范围：Official product page checked 2026-10-25; no price, availability or installed-device compatibility verified

### WAGO整包要求

区分以太网耦合器和可编程控制器，其支持软件不同。给出完整后缀及可选状态/控制字节的端子顺序。分别计算头站/系统电流与现场/线圈负载，包含电源馈入、熔断、触点连续性、公共端/屏蔽及隔离。750-602候选配送外部24V现场电源，并非AC/DC转换器。

750-468是电压输入而非RTD；750-461后缀须匹配Pt100/Pt1000及二/三线。750-517不是旧手册所称16A继电器；按准确手册选择负载类别和浪涌。本指南不批准市电开关电路。确认诊断授权及服务电缆，不假定软件免费。

### 按设备族附条件采购

RF：准确发生器/通道、VXI-11/GPIB支持、幅值定义、阻抗、触发电平和额定模拟端接。

真空：分别确认泵与控制器、兼容规管/探头、法兰、前级、压力量程、气体依赖、电缆及真实串口/模拟协议。后继型号不能继承旧仪器配置。

电流测量：输入下限/量程、保护、合规限、偏压及真实RS232/GPIB/以太网接口；teslameter目录中的微微安计文件不能确定磁场探头。

高压：机箱、控制器和模块需成兼容整套，指定通道数、极性、电压/电流/功率、纹波/斜率、接头/电缆及硬互锁；SNMP/CAN/iCS/SCPI能力取决于具体型号/控制器。

运动/气体/接地锤：执行器力/行程、传感器、故障状态、供电及独立保护另行指定，软件设备族表不是完整机械或安全规格。

### 可编辑清点、BOM及连接记录

订货或连接前使用这些项目记录：

- [BOM_REQUIREMENTS.csv](<../../integration/reference/BOM_REQUIREMENTS.csv>)
- [CONNECTION_WORKSHEET.csv](<../../integration/reference/CONNECTION_WORKSHEET.csv>)
- [OFFICIAL_PRODUCTS.json](<../../integration/OFFICIAL_PRODUCTS.json>)

除选定最小学习夹具外，数量均附条件；现有硬件在记录身份及附件清单前保持未核实，实物验收仍未进行。

### 来源与更新记录

Manual ID: `purchasing`. 完整输入和SHA-256见集成手册目录；源码、依赖或证据变化后重新生成。

[Integration catalogue](<../../integration/MANUAL_CATALOGUE.json>) · [Source audit](<../../integration/SERVER_SOURCE_INVENTORY.json>)

## 70. 从零搭建第一套完整EPICS实验台 {#manual-system-build}

手册版2026-10-25.1。先完成可用模拟练习，已有准确设备及实物验收仍未核实。

### 第一套完整台架

首个目标应简单且可观察：开关改变输入，低能指示器响应显式请求，独立电表读取模拟输出，保存运行可重开。先模拟完成，再对每台设备重复身份、连接、协议、反馈和验收记录，逐步建立未来完整实验室。

### 第一个可运行练习：准确控件

这是已可用、通过本机Channel Access运行的软件练习，不是实物WAGO/iseg/阀/规管/MFC驱动。先学习请求→ACK→趋势→保存流程，再开始接线。

1. 打开版本目录的`Start_Lab_Controls.command`，打开窗口不会启动IOC。

2. 选择 **直流电源与限流** 及 **S2 · 限流**。

3. 点击 **Start simulation / 开始模拟**，等待连接且来源新鲜GOOD，再点 **Enable outputs / 启用输出**。

4. 点击 **Apply preset / 应用预设**，设置为：请求12V、限流0.2A、负载10ohm、斜率5V/s。

5. 约2秒后模型达2V、0.2A、0.4W及CC，请求电压仍为12V。

6. 点击 **Save my run / 保存本次**，再点 **Open my result / 打开结果**，把真实显示的结果路径记入实验记录。

7. 完成后点 **STOP outputs / 停止输出 → Stop simulation / 结束模拟**，用 **Reopen saved run / 重开记录** 只读查看，不重放请求。

故障练习：选择 **Freeze sample / 冻结采样 → Apply fault / 应用故障**，观察STALE；选择 **Normal / 正常 → Apply fault**，等待新数据后再次显式使能。重连从不自动使能。故障运行单独保存，比较质量和时间戳，不能仅比较数值。

### 采购前理解每个部件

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

### 画出整个系统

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

### 断电准备和组装

1. 拍摄所有铭牌，按完整型号/后缀/版本匹配手册，填写含现场馈电及端站的模块顺序，资料目录不能当作设备。

2. 做端子和电源预算：头站/系统电流、现场电子设备和每个输出负载分开，核实外部电源、熔断、线缆额定、保护接地和外壳。现场馈电端子只分配电源，不产生DC。

3. 按批准设计安装DIN轨、止挡及标签，依准确手册确认组装、间距、触点连续性及接地；不规定通用模拟/数字顺序。

4. 断电检查连续性、极性、短路、屏蔽及24V不进入纯信号输入，首次夹具断开真实阀、磁铁、加热器及HV输出。

5. 仅施加核实系统/现场供电并查看状态；异常发热、故障灯或电压错误时停止并查接线/配置，不能换寄存器尝试。

### IP地址及通信层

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

### 安装软件并核实边界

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

### 调试一个输入输出回路

先只读。查看核实身份/状态并测试一个已知DI或AI夹具。开关记录释放/按下及输入极性，显示ON不等于触点实测。模拟输入至少比较三个批准范围内已知点，记录原始计数、状态、工程单位和电表值。

之后才经批准DO/驱动连接额定低能指示器。启动禁用，显式使能，一个有限请求，验证实测状态，再STOP并测非活动态。

AO先用额定负载内高阻电表/模拟输入，从零到批准小值及中量程，区分请求、寄存器回显与独立电表。AO回AI有帮助但共享硬件/校准，不能代替独立电表。首个负载不能是未知HV或磁铁电源。

### 可编辑电缆及针脚工作表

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

### 记录并扩展实验室

每个验收设备增加小型竣工记录：身份/照片、顺序映像、接线版、地址/协议、锁定软件、请求/确认/实测约定、限值、测试、校准和保存运行。所有权与故障处理清晰后再增加下一族；套件、WAGO、iseg、阀、规管和流量控制分别命名及管理连接。

大波形/图像/事件保留文件或专门采集服务，EPICS发布控制、状态、摘要和文件引用。质量流量或压力须含单位、气体/参考条件、状态和来源时间戳，而非仅数值。

### 测量验收及回退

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

### 整体系统概念图

以下可编辑概念图表示接口角色，不批准针脚、供电、压力或安全，实物接线以准确设备工作表为准。

![仅概念，实物连接未核实](<../../integration/diagrams/system-overview.svg>)

![仅概念，实物连接未核实](<../../integration/diagrams/wago-bench.svg>)

### 保存、重开及交接

记录真实结果目录、源/配置版本、请求、确认、实测反馈、单位、质量及来源UTC。Studio的Save/Open/Reopen可能位于图下，必要时滚动主内容。重开旧运行只读，不得写实物或重放输出，原始及失败凭据与新日期验收表一起保留。

### 来源及更新记录

Manual ID: `system-build`. [System catalogue](<../../integration/SYSTEM_MANUAL_CATALOGUE.json>) · [Product verification](<../../integration/SYSTEM_PRODUCTS.json>)

源哈希绑定当前模型/UI/配置、检查凭据及图。概念图、源审查、模拟、原生软IOC及实测分开记录，原14本集成指南保持不变。

## 71. WAGO：从供电端子到实测I/O {#manual-device-wago}

手册版2026-10-25.1。先完成可用模拟练习，已有准确设备及实物验收仍未核实。

### 什么是WAGO节点

节点由头站、按顺序I/O端子、所需电源馈入和端站组成，头站把网络数据连接本地I/O总线。耦合器提供过程I/O，可编程PLC还可能运行自己的逻辑；允许IOC和PLC写同一通道前先确定输出所有权。

### 第一个可运行练习：准确控件

这是已可用、通过本机Channel Access运行的软件练习，不是实物WAGO/iseg/阀/规管/MFC驱动。先学习请求→ACK→趋势→保存流程，再开始接线。

1. 打开版本目录的`Start_Lab_Controls.command`，打开窗口不会启动IOC。

2. 选择 **直流电源与限流** 及 **S2 · 限流**。

3. 点击 **Start simulation / 开始模拟**，等待连接且来源新鲜GOOD，再点 **Enable outputs / 启用输出**。

4. 点击 **Apply preset / 应用预设**，设置为：请求12V、限流0.2A、负载10ohm、斜率5V/s。

5. 约2秒后模型达2V、0.2A、0.4W及CC，请求电压仍为12V。

6. 点击 **Save my run / 保存本次**，再点 **Open my result / 打开结果**，把真实显示的结果路径记入实验记录。

7. 完成后点 **STOP outputs / 停止输出 → Stop simulation / 结束模拟**，用 **Reopen saved run / 重开记录** 只读查看，不重放请求。

故障练习：选择 **Freeze sample / 冻结采样 → Apply fault / 应用故障**，观察STALE；选择 **Normal / 正常 → Apply fault**，等待新数据后再次显式使能。重连从不自动使能。故障运行单独保存，比较质量和时间戳，不能仅比较数值。

### 识别并选择端子

旧源提到750-352，当前官方清单的750-362只是候选，不是批准替代，须匹配真实头站和固件。入门候选含750-430DI、750-530DO、750-468电压AI、750-559AO，以及适合馈电/端站；订货前确认后缀、电流预算及模块支持。

750-468是单端电压输入，不是RTD。RTD/热电偶/电流端子须匹配传感器和准确变型。仅用选定型号支持的服务工具/网页，不沿用混合耦合器与其他PLC编程环境的旧说明。

### 电源域、电缆及负载预算

系统电源和现场电源分开画。有些端子不传递全部现场电源触点，数据总线连通不能证明下游线圈供电正确。按真实顺序和允许电流在需要处增加馈电。

预算计算例，不是选型规格：核实头站/系统0.20A，两路现场负载各0.10A，则连续总量0.40A，尚不含其他负载、损耗及启动/浪涌。电源还须满足厂商规则、瞬态和熔断配合；标5A电源不会让每个端子都可5A。

线径、剥线、端头、熔断、屏蔽与接地按准确图纸，DC公共端与保护地职责不同；随意短接公共端可能破坏所需隔离。

### IP地址及通信层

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

### 建立真实过程映像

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

### 安装软件并核实边界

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

### 按DI、DO、AI、AO顺序调试

DI：输出断开时仅接额定开关/触点回路，记录两态，逐路切换证明原始位对应真实端子。

DO：先额定指示器或模拟驱动，用电表/指示器验证启动OFF、显式使能、ON、OFF及STOP，感性负载检查单路/总电流和抑制。

AI：在批准输入类型内注入已知参考，零/中/高参考点记录原始/状态/工程值，单端通道须按要求公共参考及共模范围。

AO：断开真实电源，用独立DMM测批准低输出和中量程，停止/重启确认零/非活动。不能认为12位分辨率即原始字0..4095，模块可能另有数据/状态对齐。

之后才通过核实模拟接口连接外部仪器，含使能、监测及互锁语义；信号线不得破坏隔离或接入意外电源轨。

### 可编辑电缆及针脚工作表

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

### 诊断错误或缺失数值

无链路：查所选适配器、电缆、电源和空闲IP。TCP502拒绝：查准确头站/服务，不是CA设置。协议超时：查单元号、功能码、块长及支持地址，不随机扫描。貌似合理但错误：先查原始字、状态位、符号、字序和比例再改校准。输出错：STOP并在过程负载断开下核实物理通道。

软件冻结、真实拔线、头站重启和IOC重启是不同测试，分别保存来源时间戳及质量。未知、无效、过期数据禁止依赖新请求，重连不得重新使能或恢复旧设定。

### 测量验收及回退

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

### 整体系统概念图

以下可编辑概念图表示接口角色，不批准针脚、供电、压力或安全，实物接线以准确设备工作表为准。

![仅概念，实物连接未核实](<../../integration/diagrams/wago-bench.svg>)

### 保存、重开及交接

记录真实结果目录、源/配置版本、请求、确认、实测反馈、单位、质量及来源UTC。Studio的Save/Open/Reopen可能位于图下，必要时滚动主内容。重开旧运行只读，不得写实物或重放输出，原始及失败凭据与新日期验收表一起保留。

### 来源及更新记录

Manual ID: `device-wago`. [System catalogue](<../../integration/SYSTEM_MANUAL_CATALOGUE.json>) · [Product verification](<../../integration/SYSTEM_PRODUCTS.json>)

源哈希绑定当前模型/UI/配置、检查凭据及图。概念图、源审查、模拟、原生软IOC及实测分开记录，原14本集成指南保持不变。

## 72. iseg与MPOD：识别、电缆及通信 {#manual-device-iseg}

手册版2026-10-25.1。先完成可用模拟练习，已有准确设备及实物验收仍未核实。

### 先识别完整高压系统

iseg是设备族，不是一种通用协议。记录机箱、控制器、每个模块、通道数、电压/电流/极性、输出接头/电缆、固件及独立互锁。身份/网络检查保持物理输出不带能，单一模块型号不能确定控制器及EPICS PV表。

### 第一个可运行练习：准确控件

这是已可用、通过本机Channel Access运行的软件练习，不是实物WAGO/iseg/阀/规管/MFC驱动。先学习请求→ACK→趋势→保存流程，再开始接线。

1. 打开版本目录的`Start_Lab_Controls.command`，打开窗口不会启动IOC。

2. 选择 **直流电源与限流** 及 **S2 · 限流**。

3. 点击 **Start simulation / 开始模拟**，等待连接且来源新鲜GOOD，再点 **Enable outputs / 启用输出**。

4. 点击 **Apply preset / 应用预设**，设置为：请求12V、限流0.2A、负载10ohm、斜率5V/s。

5. 约2秒后模型达2V、0.2A、0.4W及CC，请求电压仍为12V。

6. 点击 **Save my run / 保存本次**，再点 **Open my result / 打开结果**，把真实显示的结果路径记入实验记录。

7. 完成后点 **STOP outputs / 停止输出 → Stop simulation / 结束模拟**，用 **Reopen saved run / 重开记录** 只读查看，不重放请求。

故障练习：选择 **Freeze sample / 冻结采样 → Apply fault / 应用故障**，观察STALE；选择 **Normal / 正常 → Apply fault**，等待新数据后再次显式使能。重连从不自动使能。故障运行单独保存，比较质量和时间戳，不能仅比较数值。

### 选择一种通信结构

| 结构 | 所需身份 | 客户端/集成 |
|---|---|---|
| iCS/nativeEPICS | 准确CC24/iCSmini2/控制器及已使能IOC | 读取厂商生成PV表，隔离CA客户端 |
| MPOD/SNMP | 准确MPOD控制器、固件和匹配MIB | 先只读SNMP，另建唯一所有者EPICS桥 |
| DirectCAN | 准确模块CAN协议、接口、速率、ID及端接 | 唯一CAN所有者、兼容驱动及控制器策略 |
| OtherSCPI/serial | 仅准确设备正式支持时 | 型号特定适配器，不假定通用VSET/VMON |

CAN与以太网连接器可能外形相似，但不可互换。无正式仲裁时不能同时运行直接CAN主站和机箱控制器所有者。标准MPOD以太网/SNMP控制器与可选CC24/iCS服务需要不同配置和软件。

### 代表性官方商品和文档

按列明有限范围于2026年10月25日检查。这些是比较/询价候选，不是已知已有型号或保证替代品。芬兰/中国报价须列完整货号、附件、协议/软件授权、交期、本地支持及商务条款，预算和数量仍未知。

| 候选 | 核实范围 | 官方链接 |
|---|---|---|
| iseg MMS CC24/CC23 controller family | CC24主/CC23从结构及含EPICS、SNMP的iCS服务；控制器CAN扩展与以太网客户端接口不同。 | [product](https://iseg-hv.com/en/products/detail/MMS-Controller) · [manual/reference](https://iseg-hv.com/download/ACCESSORIES/iCSmini2/archive/iseg_manual_iCSmini2_en_2.6.pdf) |
| WIENER MPOD full size system; controller option matters | 模块化机箱/控制器；标准以太网SNMP与可选iseg CC24/iCS的EPICS是不同配置。MPOD3.2手册描述读取命令及MIB通道索引。 | [product](https://www.wiener-d.com/product/mpod-full-size-crate/) · [manual/reference](https://iseg-hv.com/download/SYSTEMS/MMS/MPOD/WIENER_MPOD_Manual_3.2.pdf) |

[WAGO/iseg/MPOD供应商清单和询价表](<purchasing_ZH.md>)

### 电缆、接地及互锁记录

输出接头和额定电缆按厂商规定极性、电压、电流、屏蔽及回流。类似BNC不能证明HV额定，记录共享回流或浮地及允许隔离电压。普通接地示波器/DMM在量程/类别及接地影响批准前不连接。

CAN需准确针脚、拓扑、长度/速率、参考/屏蔽及指定端接，按手册断电核对连续性。以太网用标准跳线接控制器以太网口，不能接未识别CAN/串口。

硬禁止/互锁是独立额定回路，定义断线和失电状态。WAGO可监督状态或批准请求接口，但普通DO/calc记录不会成为安全继电器，需独立反馈真实禁止/禁用态。

### IP地址及通信层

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

### 安装软件并核实边界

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

### 输出前先读身份和状态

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

### 可编辑电缆及针脚工作表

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

### 按独立批准流程调试一通道

通用SUPPLY仅训练类比，不是iseg实物后端。实物带能前明确准确负载/电缆/外壳、放电路径、极性、最大电压/电流/功率、斜率及跳闸/禁止行为。操作批准流程从全部输出禁用和一个选定通道开始，限值由设备/负载确定，不是模拟器30V。

区分设定、协议确认、内部测量监测及独立参考，测试通道、限值/跳闸、禁止、有限斜坡取消/STOP和重启禁用。软件OFF在所需状态/读回及放电验收观察前仍未确认，错误恢复不自动循环机箱电源。

### 测量验收及回退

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

### 整体系统概念图

以下可编辑概念图表示接口角色，不批准针脚、供电、压力或安全，实物接线以准确设备工作表为准。

![仅概念，实物连接未核实](<../../integration/diagrams/iseg-paths.svg>)

### 保存、重开及交接

记录真实结果目录、源/配置版本、请求、确认、实测反馈、单位、质量及来源UTC。Studio的Save/Open/Reopen可能位于图下，必要时滚动主内容。重开旧运行只读，不得写实物或重放输出，原始及失败凭据与新日期验收表一起保留。

### 来源及更新记录

Manual ID: `device-iseg`. [System catalogue](<../../integration/SYSTEM_MANUAL_CATALOGUE.json>) · [Product verification](<../../integration/SYSTEM_PRODUCTS.json>)

源哈希绑定当前模型/UI/配置、检查凭据及图。概念图、源审查、模拟、原生软IOC及实测分开记录，原14本集成指南保持不变。

## 73. 阀门：从线圈反馈到验证操作 {#manual-device-valves}

手册版2026-10-25.1。先完成可用模拟练习，已有准确设备及实物验收仍未核实。

### 阀门不只是一个数字位

命令只是请求动作；线圈电压、执行器运动、限位反馈和过程气密隔离是不同观察。记录直动电磁、气动先导、手动、电动或比例阀。24V标签不能确定流向、故障状态、压力限制及接头。

### 第一个可运行练习：准确控件

这是已可用、通过本机Channel Access运行的软件练习，不是实物WAGO/iseg/阀/规管/MFC驱动。先学习请求→ACK→趋势→保存流程，再开始接线。

1. 打开版本目录的`Start_Lab_Controls.command`，打开窗口不会启动IOC。

2. 选择 **真空与气体** 及 **V3 · 通入气体**。

3. 点击 **Start simulation / 开始模拟**，等待连接且来源新鲜GOOD，再点 **Enable outputs / 启用输出**。

4. 点击 **Apply preset / 应用预设**，设置为：泵开启、阀开启、流量2sccm、漏气0。

5. 压力趋近0.002001mbar，关闭Gas valve并Apply controls后恢复。

6. 点击 **Save my run / 保存本次**，再点 **Open my result / 打开结果**，把真实显示的结果路径记入实验记录。

7. 完成后点 **STOP outputs / 停止输出 → Stop simulation / 结束模拟**，用 **Reopen saved run / 重开记录** 只读查看，不重放请求。

故障练习：选择 **Freeze sample / 冻结采样 → Apply fault / 应用故障**，观察STALE；选择 **Normal / 正常 → Apply fault**，等待新数据后再次显式使能。重连从不自动使能。故障运行单独保存，比较质量和时间戳，不能仅比较数值。

### 代表性官方商品和文档

按列明有限范围于2026年10月25日检查。这些是比较/询价候选，不是已知已有型号或保证替代品。芬兰/中国报价须列完整货号、附件、协议/软件授权、交期、本地支持及商务条款，预算和数量仍未知。

| 候选 | 核实范围 | 官方链接 |
|---|---|---|
| Bürkert Type6011 representative article134111 | 代表型常闭二位二通直动电磁阀，24VDC4W、G1/8不锈钢/FKM配置；接头、介质和压力限制取决于准确货号。 | [product](https://www.burkert-usa.com/en/products/134111) · [manual/reference](https://www.burkert.com/en/Media/plm/MAN/MA/ma6011-standard-eu-ml.pdf) |
| VAT Series01.0 Mini UHV Gate Valve | 有手动和气动版本，执行器可弹簧关闭、弹簧开启或双作用；限位/电磁阀/法兰选件不同。 | [product](https://www.vatgroup.com/series/mini-uhv-gate-valve) · [manual/reference](https://www.vatgroup.com/series/mini-uhv-gate-valve/01032-UE42) |

[WAGO/iseg/MPOD供应商清单和询价表](<purchasing_ZH.md>)

### 选择实物阀及故障状态

小型过程电磁阀与UHV闸阀不可替代。明确介质、清洁度、密封、连接/法兰、压力和开启压差、漏率、导通/孔径及占空比；气动阀另需气源质量、调压、管、先导、单/双作用和失气行为。

常闭只表示所选执行器/回路在规定失电条件趋向关闭，不保证零泄漏或任意压力下行为。VAT01.0有弹簧关、弹簧开和双作用选件，应识别完整货号，并在调试测失电/失气态。

### 线圈供电和驱动回路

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

### 反馈及状态机

可用时区分开请求、关/停止请求、命令确认及独立开/关反馈。未来适配器状态为UNKNOWN、CLOSED、OPENING、OPEN、CLOSING、FAULT，不是已实现阀PV名。

机械堵塞时开命令也可能确认；两个限位同时真可能接线/极性错，同时假可能中间态或故障，依准确执行器而定。每次动作有限期限，按厂商开关语义解释。未知/过期反馈不能断言安全关闭。

EPICS许可监督常规操作；过程保护、急停及独立气体/HV隔离另需工程回路，软件位不能认证。

### IP地址及通信层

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

### 安装软件并核实边界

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

### 先用指示器调试，再用阀

1. 断开真实线圈及过程管，用额定指示器/模拟负载及两个独立开/关输入夹具。

2. 验证启动OFF、显式使能、一次开请求及有限超时，发请求后才切反馈夹具，显示须区分命令ACK与开反馈。

3. 测矛盾反馈、极性错、无反馈、过期/断连及输出驱动失败，新请求须被禁止或明显失败，不自动重复脉冲。

4. STOP/取消清空排队开请求并回到批准模拟状态，bo.HIGH是定时回零，不是消抖或机械关闭证明。

5. 电气验收后才按批准气动/流体流程在压力隔离及合格组装下测试，测真实行程、失电/失气及所需泄漏/关闭性能，不能从指示器试验推断。

### 可编辑电缆及针脚工作表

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

### 分层排障

无线圈电压：查使能、输出型式、熔断及现场电源。有正确电压无动作：停止，查准确线圈、插头、执行器、压力/气源及机械状态。动作但反馈错：查开关类型、供电、公共端、输入极性及通道图。反馈关闭仍流动：按过程/关闭失败处理，不能反转EPICS标签掩盖。失气或断连按批准故障状态处理，不反复带电清错。

### 测量验收及回退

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

### 整体系统概念图

以下可编辑概念图表示接口角色，不批准针脚、供电、压力或安全，实物接线以准确设备工作表为准。

![仅概念，实物连接未核实](<../../integration/diagrams/gas-line.svg>)

### 保存、重开及交接

记录真实结果目录、源/配置版本、请求、确认、实测反馈、单位、质量及来源UTC。Studio的Save/Open/Reopen可能位于图下，必要时滚动主内容。重开旧运行只读，不得写实物或重放输出，原始及失败凭据与新日期验收表一起保留。

### 来源及更新记录

Manual ID: `device-valves`. [System catalogue](<../../integration/SYSTEM_MANUAL_CATALOGUE.json>) · [Product verification](<../../integration/SYSTEM_PRODUCTS.json>)

源哈希绑定当前模型/UI/配置、检查凭据及图。概念图、源审查、模拟、原生软IOC及实测分开记录，原14本集成指南保持不变。

## 74. 压力规管、控制器、电缆及有效测量 {#manual-device-gauges}

手册版2026-10-25.1。先完成可用模拟练习，已有准确设备及实物验收仍未核实。

### 区分压力传感器、控制器和EPICS

规管感知物理量，控制器可能供电/识别并显示压力，IOC传输值/状态，GUI展示。有些有源规自带模拟/数字输出，另一些探头需要兼容控制器，须同时识别探头与控制器，不能仅看显示品牌。

### 第一个可运行练习：准确控件

这是已可用、通过本机Channel Access运行的软件练习，不是实物WAGO/iseg/阀/规管/MFC驱动。先学习请求→ACK→趋势→保存流程，再开始接线。

1. 打开版本目录的`Start_Lab_Controls.command`，打开窗口不会启动IOC。

2. 选择 **真空与气体** 及 **V1 · 抽真空**。

3. 点击 **Start simulation / 开始模拟**，等待连接且来源新鲜GOOD，再点 **Enable outputs / 启用输出**。

4. 点击 **Apply preset / 应用预设**，设置为：泵开启、阀关闭、流量0、漏气0。

5. 新模型从0.001mbar开始，5秒后约7.73e-6mbar。

6. 点击 **Save my run / 保存本次**，再点 **Open my result / 打开结果**，把真实显示的结果路径记入实验记录。

7. 完成后点 **STOP outputs / 停止输出 → Stop simulation / 结束模拟**，用 **Reopen saved run / 重开记录** 只读查看，不重放请求。

故障练习：选择 **Freeze sample / 冻结采样 → Apply fault / 应用故障**，观察STALE；选择 **Normal / 正常 → Apply fault**，等待新数据后再次显式使能。重连从不自动使能。故障运行单独保存，比较质量和时间戳，不能仅比较数值。

### 代表性官方商品和文档

按列明有限范围于2026年10月25日检查。这些是比较/询价候选，不是已知已有型号或保证替代品。芬兰/中国报价须列完整货号、附件、协议/软件授权、交期、本地支持及商务条款，预算和数量仍未知。

| 候选 | 核实范围 | 官方链接 |
|---|---|---|
| INFICON TPG361/TPG362 controller family | 读数取决于规管，有串口/USB/以太网及模拟输出；连接器和协议取决于版本，参考正式手册IG3500BEN2016-07。 | [product](https://www.inficon.com/en/products/vacuum-gauge-and-controller/tpg36x) · [manual/reference](https://www.inficon.com/media/10089/download/Operating-Manual-TPG36x.pdf?inline=true&language=en&v=1) |

[WAGO/iseg/MPOD供应商清单和询价表](<purchasing_ZH.md>)

### 选择信号路径

| 路径 | 所需条件 | 含义 |
|---|---|---|
| Analogvoltage | 探头/控制器输出匹配AI范围/参考 | 电压及核实压力传递/状态 |
| 4..20mA | 准确变送器、源/汇、回路及隔离 | 电流及校准压力/故障 |
| RS232/RS485 | 准确协议、电缆、波特率、地址、终止 | 完整报文/状态，不是通用PR1浮点 |
| Ethernet/USB | 支持服务/驱动、端口和所有权 | 传输可用不等于规管身份 |

### 机械及电气连接

确认法兰/密封、量程、气体/材料、安装、清洁及控制器供电限制。气体依赖Pirani/电离规与电容规不共用通用校准。正确规管/状态逻辑批准前，不用通用压力阈值启泵或使能HV。

使用原装兼容探头电缆，可能同时带供电、测量、识别和控制，不可换普通串口/以太网线。控制器传感口、模拟/控制口、继电器、RS485、USB和以太网各不相同；代表TPG手册的连接器名称仅在版本匹配后用于选线。

模拟AI记录信号/公共端/屏蔽、负载及共模，RS485记录真实D+/D-或A/B定义而非假定名称极性，并含参考/屏蔽和端接。USB供电/接地也可能改变隔离。

### 压力单位、对数及有效状态

明确传感器和显示单位：1mbar=100Pa，1Pa=0.01mbar。无单位原始值、0V、探头OFF、欠量程、过量程及通信失败不是同一压力值；来源时间戳不变时，稳定旧数字也过期。

许多模拟真空信号是对数或分段，必须使用准确传递及错误范围，不能把0..10V线性当压力。纯数学夹具例：定义P=10^-3*10^((U-1)/1)mbar，U以V计；1V得10^-3mbar，3V得0.1mbar。这是刻意教学函数，不是TPG/规管校准。

保留原始电压/电流、设备状态、气体/比例、计算压力、质量、来源UTC及年龄，拒绝非有限/越界值。故障后保留旧正常压力不得继续许可阀或HV。

### IP地址及通信层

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

### 安装软件并核实边界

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

### 先只读身份及一个完整回复

在控制器前面板记录探头身份、单位、状态、固件，输出/继电器动作保持禁用，只选正式支持协议。TPG式助记接口需完整命令、ACK或NAK、ENQ、回复，发PR1后读无条件浮点并非完整实现。指定VACOM ATMIGRAF源另为二进制报文，不同协议。

先隔离仿真器采集一条正常原始回复及一条正式状态错误，验证报文、通道、规定校验、压力/单位/状态及有限超时。每个连接唯一所有者，终端与IOC不能交错查询。身份测试不发除气、复位、去皮/偏移或探头激活命令。

[VACOM源特定指南](<server-mrtof_pressure_ZH.md>)

### 可编辑电缆及针脚工作表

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

### 用独立参考点调试

模拟接口先断开过程控制并用已知电压/电流夹具。实物规按批准机械流程与合适可追溯参考比较，记录气体、压力/温度、参考不确定度及容差。大气点通过不代表高真空性能。

测试缺探头、无效状态、欠/过量程、单位改变、截断/错通道回复、冻结时间戳、拔线及控制器重启。探头OFF或预热时设备可能仍给数，状态和有效性须同时检查。只读适配器STOP按定义停止请求/记录，不一定关闭规管或泵，这些动作须单独正式命令。

### 测量验收及回退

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

### 整体系统概念图

以下可编辑概念图表示接口角色，不批准针脚、供电、压力或安全，实物接线以准确设备工作表为准。

![仅概念，实物连接未核实](<../../integration/diagrams/system-overview.svg>)

### 保存、重开及交接

记录真实结果目录、源/配置版本、请求、确认、实测反馈、单位、质量及来源UTC。Studio的Save/Open/Reopen可能位于图下，必要时滚动主内容。重开旧运行只读，不得写实物或重放输出，原始及失败凭据与新日期验收表一起保留。

### 来源及更新记录

Manual ID: `device-gauges`. [System catalogue](<../../integration/SYSTEM_MANUAL_CATALOGUE.json>) · [Product verification](<../../integration/SYSTEM_PRODUCTS.json>)

源哈希绑定当前模型/UI/配置、检查凭据及图。概念图、源审查、模拟、原生软IOC及实测分开记录，原14本集成指南保持不变。

## 75. 质量流量：从气体规格到实测控制 {#manual-device-mass-flow}

手册版2026-10-25.1。先完成可用模拟练习，已有准确设备及实物验收仍未核实。

### 控制的是什么

质量流量控制器MFC包含传感器和调节阀，其设定、报告流量、阀驱动、上下游压力及独立流量参考不同。质量流量计可能仅测量不执行，MFC调节阀不自动等同气密隔离或紧急切断阀。

### 第一个可运行练习：准确控件

这是已可用、通过本机Channel Access运行的软件练习，不是实物WAGO/iseg/阀/规管/MFC驱动。先学习请求→ACK→趋势→保存流程，再开始接线。

1. 打开版本目录的`Start_Lab_Controls.command`，打开窗口不会启动IOC。

2. 选择 **真空与气体** 及 **V3 · 通入气体**。

3. 点击 **Start simulation / 开始模拟**，等待连接且来源新鲜GOOD，再点 **Enable outputs / 启用输出**。

4. 点击 **Apply preset / 应用预设**，设置为：泵开启、阀开启、流量2sccm、漏气0。

5. 压力趋近0.002001mbar，关闭Gas valve并Apply controls后恢复。

6. 点击 **Save my run / 保存本次**，再点 **Open my result / 打开结果**，把真实显示的结果路径记入实验记录。

7. 完成后点 **STOP outputs / 停止输出 → Stop simulation / 结束模拟**，用 **Reopen saved run / 重开记录** 只读查看，不重放请求。

故障练习：选择 **Freeze sample / 冻结采样 → Apply fault / 应用故障**，观察STALE；选择 **Normal / 正常 → Apply fault**，等待新数据后再次显式使能。重连从不自动使能。故障运行单独保存，比较质量和时间戳，不能仅比较数值。

### 当前模拟器做什么、没有测什么

VACUUM的FLOW:CMD及FLOW:ACK是合成请求/确认，FLOW:ACK不是独立测量MFC流量。PRESSURE:RB来自编写的腔体模型，不能证明真实气路、校准、漏率或抽速。未来实物MFC适配器需独立测量FLOW、气体、参考条件、状态和质量。

### 代表性官方商品和文档

按列明有限范围于2026年10月25日检查。这些是比较/询价候选，不是已知已有型号或保证替代品。芬兰/中国报价须列完整货号、附件、协议/软件授权、交期、本地支持及商务条款，预算和数量仍未知。

| 候选 | 核实范围 | 官方链接 |
|---|---|---|
| Alicat Scientific MC series laminar differential-pressure mass flow controller | 测量质量/体积流量、压力及温度；须选择准确量程、阀、连接器及通信。2020-02-05Rev0手册描述模拟/串口所有权和代表8针MiniDIN。 | [product](https://www.alicat.com/products/gas-flow/mass-flow-controller/laminar-dp-mass-flow-controllers/) · [manual/reference](https://documents.alicat.com/manuals/DOC-MANUAL-MC.pdf) |

[WAGO/iseg/MPOD供应商清单和询价表](<purchasing_ZH.md>)

### 质量、实际体积和标准体积

记录所选设备sccm/slpm的准确含义，数值必须伴随标准参考温度及绝对压力。标准体积流量与质量流量通过参考气体密度相关，区别于当前管路压力/温度下实际ccm。选择正确气体/校准或混合物，不能盲把空气校准用于氦。

理想气体教学式，温度用K、压力绝对：Qref=Qactual*(Pactual/Pref)*(Tref/Tactual)，更一般式含Zref/Zactual压缩因子。相同温度、两倍参考压力下实际100ccm，则理想参考流量200sccm。这是物理计算例，不是校准过程，也不宣称所有MFC使用简式。

满量程20sccm模拟夹具，2sccm为10%FS，准确0..5V映射对应0.5V，0..10V对应1V，4..20mA对应5.6mA。映射有条件，按订购信号及配置满量程选择，再独立测量证明。

### 阀带能前先设计气路

确认气体/材料、清洁/过滤、满量程/范围、进出绝对压力、所需压差余量、接头/密封、方向、校准、关闭泄漏及最高压力。调压器、手动隔离、独立切断及安全排气/过程连接是独立部件，不假定MFC对任意真空/背压都可调节。

按批准设备流程从无过程气流及零请求开始。机械组装、压力/泄漏试验和气体释放路径在流控前解决。由操作人选择批准惰性教学介质及条件；对未知设备本指南不规定气瓶压力或调压设定。

```text
approved gas/source -> regulator/filter -> manual isolation -> MFC(direction)
                                                           |
                            independent flow reference <- process/exhaust
                 separately engineered shutoff + status/feedback as required
```

### 明确唯一设定值所有者

选择订购接口：模拟电压/电流、RS232、RS485ASCII、ModbusRTU或准确以太网选件。RS485插口不表示Modbus，ASCII单元字母不是ModbusID。写请求前记录物理电平、电缆、波特率/校验/报文、地址、终止符及字段。

代表Alicat文档区分模拟和串口/前面板设定；所选源允许时，前面板更改可能覆盖串口值。须明确所有权，不运行两个控制程序。软件零请求、断连动作、上电设定和独立切断分别配置；按实际固件检查。默认空闲行为可能保持请求，不能假定拔线停止流量。

### 连接器示例，对已有设备仍为草案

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

### IP地址及通信层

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

### 安装软件并核实边界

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

### 可编辑电缆及针脚工作表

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

### 只读及低流量调试

任何流量请求前读取身份、固件、气体、参考条件、满量程、单位、通信、当前设定源、压力/温度及故障。按厂商查询序列，只读适配器启动不得隐式去皮、改气、开阀或改限。

先假报文/模拟夹具测试零、低、中量程、错单位/气体、无效、截断/延迟、过期及断连。未来PV约定含请求、设备ACK、实测流量、参考条件、质量及时间戳，运行保留原单位。

实物气体获批后以独立参考比较低流量，再批准中量程，记录进出压力和控制余量、稳定窗口、不确定度及容差。零请求漏/关闭单独验；需要切断时独立测阀/触点/流量证据。

STOP请求选定安全动作，断连时明确未确认。所需独立切断路径仍负责保护。重连/重启不得恢复流量，须操作复位及新显式请求。

### 测量验收及回退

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

### 整体系统概念图

以下可编辑概念图表示接口角色，不批准针脚、供电、压力或安全，实物接线以准确设备工作表为准。

![仅概念，实物连接未核实](<../../integration/diagrams/gas-line.svg>)

### 保存、重开及交接

记录真实结果目录、源/配置版本、请求、确认、实测反馈、单位、质量及来源UTC。Studio的Save/Open/Reopen可能位于图下，必要时滚动主内容。重开旧运行只读，不得写实物或重放输出，原始及失败凭据与新日期验收表一起保留。

### 来源及更新记录

Manual ID: `device-mass-flow`. [System catalogue](<../../integration/SYSTEM_MANUAL_CATALOGUE.json>) · [Product verification](<../../integration/SYSTEM_PRODUCTS.json>)

源哈希绑定当前模型/UI/配置、检查凭据及图。概念图、源审查、模拟、原生软IOC及实测分开记录，原14本集成指南保持不变。

## 来源与更新记录

手册 ID：`all`。来源哈希随本 ID 保存在[目录](<../CATALOGUE.json>)。修改下列已维护来源或代码元数据后重建；不能通过修改生成手册来改变设备行为。

- `Start_Lab_Controls.command`
- `Start_Lab_Studio.command`
- `docs/REPRODUCTION_EN.md`
- `docs/REPRODUCTION_ZH.md`
- `docs/UPDATE_EN.md`
- `docs/UPDATE_ZH.md`
- `docs/content/FIRST_STEPS_EN.md`
- `docs/content/FIRST_STEPS_ZH.md`
- `docs/content/HANDBOOK_EN.md`
- `docs/content/HANDBOOK_ZH.md`
- `docs/content/STUDIO_SETUP_EN.md`
- `docs/content/STUDIO_SETUP_ZH.md`
- `docs/principles.json`
- `epics_lab/adapters.py`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/lab_ioc.py`
- `epics_lab/lab_models.py`
- `epics_lab/lab_ui.py`
- `epics_lab/model.py`
- `epics_lab/projects.py`
- `epics_lab/recipes.py`
- `epics_lab/studio.py`
- `examples/first_lesson.json`
- `examples/lab_sim.json`
- `integration/OFFICIAL_PRODUCTS.json`
- `integration/PYTHON_PV_SCHEMA.json`
- `integration/SERVER_OWNERSHIP_CONFLICTS.json`
- `integration/SERVER_REUSE_PROVENANCE.json`
- `integration/SERVER_SOURCE_INVENTORY.json`
- `integration/SOFTWARE_LOCK.json`
- `integration/SOURCE_REPAIRS.json`
- `integration/SYSTEM_PRODUCTS.json`
- `integration/diagrams/gas-line.svg`
- `integration/diagrams/iseg-paths.svg`
- `integration/diagrams/system-overview.svg`
- `integration/diagrams/wago-bench.svg`
- `integration/evidence/SERVER_PREFLIGHT.json`
- `integration/evidence/SOURCE_MACRO_CHECK.json`
- `integration/evidence/SOURCE_MACRO_RECOVERY_CHECK.json`
- `integration/evidence/SOURCE_PINNED_ASYN_CHECK.json`
- `integration/evidence/ZERO1_IOC_CHECK.json`
- `integration/profiles/mrtof_pressure.json`
- `integration/profiles/spigrf.json`
- `integration/profiles/teslameter.json`
- `integration/profiles/traprf.json`
- `integration/profiles/wago_collinear.json`
- `integration/profiles/wago_collinear_hammer.json`
- `integration/profiles/wago_cooler.json`
- `integration/profiles/wago_frontend.json`
- `integration/profiles/wago_igisol_gas_recycling.json`
- `integration/profiles/wago_mrtof.json`
- `integration/profiles/wago_trap.json`
- `integration/profiles/wago_vertical.json`
- `integration/reference/BOM_REQUIREMENTS.json`
- `integration/reference/CONNECTION_REQUIREMENTS.json`
- `integration/reference/IGISOL_REFERENCE_AUDIT.json`
- `integration/tools/build_server_manuals.py`
- `integration/tools/build_system_manuals.py`
- `integration/tools/check_sources.py`
- `integration/tools/check_with_asyn_template.py`
- `integration/tools/preflight_servers.py`
- `integration/tools/validate_zero1.py`
- `integration/vendor/ASYN_PROVENANCE.json`
- `integration/worksheets/device-gauges.csv`
- `integration/worksheets/device-iseg.csv`
- `integration/worksheets/device-mass-flow.csv`
- `integration/worksheets/device-valves.csv`
- `integration/worksheets/device-wago.csv`
- `integration/worksheets/system-build.csv`
- `manuals/overrides/developer_EN.md`
- `manuals/overrides/developer_ZH.md`
- `manuals/overrides/installation_EN.md`
- `manuals/overrides/installation_ZH.md`
- `manuals/source/commissioning_EN.md`
- `manuals/source/commissioning_ZH.md`
- `manuals/source/developer_EN.md`
- `manuals/source/developer_ZH.md`
- `manuals/source/device-gauges_EN.md`
- `manuals/source/device-gauges_ZH.md`
- `manuals/source/device-iseg_EN.md`
- `manuals/source/device-iseg_ZH.md`
- `manuals/source/device-mass-flow_EN.md`
- `manuals/source/device-mass-flow_ZH.md`
- `manuals/source/device-valves_EN.md`
- `manuals/source/device-valves_ZH.md`
- `manuals/source/device-wago_EN.md`
- `manuals/source/device-wago_ZH.md`
- `manuals/source/fundamentals_EN.md`
- `manuals/source/fundamentals_ZH.md`
- `manuals/source/future-installation_EN.md`
- `manuals/source/future-installation_ZH.md`
- `manuals/source/installation_EN.md`
- `manuals/source/installation_ZH.md`
- `manuals/source/kit-10_EN.md`
- `manuals/source/kit-10_ZH.md`
- `manuals/source/kit-11_EN.md`
- `manuals/source/kit-11_ZH.md`
- `manuals/source/kit-12_EN.md`
- `manuals/source/kit-12_ZH.md`
- `manuals/source/kit-13_EN.md`
- `manuals/source/kit-13_ZH.md`
- `manuals/source/kit-14_EN.md`
- `manuals/source/kit-14_ZH.md`
- `manuals/source/kit-15_EN.md`
- `manuals/source/kit-15_ZH.md`
- `manuals/source/kit-16_EN.md`
- `manuals/source/kit-16_ZH.md`
- `manuals/source/kit-17_EN.md`
- `manuals/source/kit-17_ZH.md`
- `manuals/source/kit-18_EN.md`
- `manuals/source/kit-18_ZH.md`
- `manuals/source/kit-19_EN.md`
- `manuals/source/kit-19_ZH.md`
- `manuals/source/kit-1_EN.md`
- `manuals/source/kit-1_ZH.md`
- `manuals/source/kit-20_EN.md`
- `manuals/source/kit-20_ZH.md`
- `manuals/source/kit-21_EN.md`
- `manuals/source/kit-21_ZH.md`
- `manuals/source/kit-22_EN.md`
- `manuals/source/kit-22_ZH.md`
- `manuals/source/kit-23_EN.md`
- `manuals/source/kit-23_ZH.md`
- `manuals/source/kit-24_EN.md`
- `manuals/source/kit-24_ZH.md`
- `manuals/source/kit-25_EN.md`
- `manuals/source/kit-25_ZH.md`
- `manuals/source/kit-26_EN.md`
- `manuals/source/kit-26_ZH.md`
- `manuals/source/kit-27_EN.md`
- `manuals/source/kit-27_ZH.md`
- `manuals/source/kit-28_EN.md`
- `manuals/source/kit-28_ZH.md`
- `manuals/source/kit-29_EN.md`
- `manuals/source/kit-29_ZH.md`
- `manuals/source/kit-2_EN.md`
- `manuals/source/kit-2_ZH.md`
- `manuals/source/kit-30_EN.md`
- `manuals/source/kit-30_ZH.md`
- `manuals/source/kit-31_EN.md`
- `manuals/source/kit-31_ZH.md`
- `manuals/source/kit-32_EN.md`
- `manuals/source/kit-32_ZH.md`
- `manuals/source/kit-33_EN.md`
- `manuals/source/kit-33_ZH.md`
- `manuals/source/kit-34_EN.md`
- `manuals/source/kit-34_ZH.md`
- `manuals/source/kit-35_EN.md`
- `manuals/source/kit-35_ZH.md`
- `manuals/source/kit-36_EN.md`
- `manuals/source/kit-36_ZH.md`
- `manuals/source/kit-37_EN.md`
- `manuals/source/kit-37_ZH.md`
- `manuals/source/kit-38_EN.md`
- `manuals/source/kit-38_ZH.md`
- `manuals/source/kit-39_EN.md`
- `manuals/source/kit-39_ZH.md`
- `manuals/source/kit-40_EN.md`
- `manuals/source/kit-40_ZH.md`
- `manuals/source/kit-41_EN.md`
- `manuals/source/kit-41_ZH.md`
- `manuals/source/kit-4_EN.md`
- `manuals/source/kit-4_ZH.md`
- `manuals/source/kit-5_EN.md`
- `manuals/source/kit-5_ZH.md`
- `manuals/source/kit-6_EN.md`
- `manuals/source/kit-6_ZH.md`
- `manuals/source/kit-7_EN.md`
- `manuals/source/kit-7_ZH.md`
- `manuals/source/kit-8_EN.md`
- `manuals/source/kit-8_ZH.md`
- `manuals/source/kit-9-1_EN.md`
- `manuals/source/kit-9-1_ZH.md`
- `manuals/source/kit-9-2_EN.md`
- `manuals/source/kit-9-2_ZH.md`
- `manuals/source/lab-supply_EN.md`
- `manuals/source/lab-supply_ZH.md`
- `manuals/source/lab-thermal_EN.md`
- `manuals/source/lab-thermal_ZH.md`
- `manuals/source/lab-vacuum_EN.md`
- `manuals/source/lab-vacuum_ZH.md`
- `manuals/source/operation-recording_EN.md`
- `manuals/source/operation-recording_ZH.md`
- `manuals/source/project-supply_sweep_EN.md`
- `manuals/source/project-supply_sweep_ZH.md`
- `manuals/source/project-thermal_response_EN.md`
- `manuals/source/project-thermal_response_ZH.md`
- `manuals/source/project-vacuum_cycle_EN.md`
- `manuals/source/project-vacuum_cycle_ZH.md`
- `manuals/source/purchasing_EN.md`
- `manuals/source/purchasing_ZH.md`
- `manuals/source/reference_EN.md`
- `manuals/source/reference_ZH.md`
- `manuals/source/server-mrtof_pressure_EN.md`
- `manuals/source/server-mrtof_pressure_ZH.md`
- `manuals/source/server-spigrf_EN.md`
- `manuals/source/server-spigrf_ZH.md`
- `manuals/source/server-teslameter_EN.md`
- `manuals/source/server-teslameter_ZH.md`
- `manuals/source/server-traprf_EN.md`
- `manuals/source/server-traprf_ZH.md`
- `manuals/source/server-wago_collinear_EN.md`
- `manuals/source/server-wago_collinear_ZH.md`
- `manuals/source/server-wago_collinear_hammer_EN.md`
- `manuals/source/server-wago_collinear_hammer_ZH.md`
- `manuals/source/server-wago_cooler_EN.md`
- `manuals/source/server-wago_cooler_ZH.md`
- `manuals/source/server-wago_frontend_EN.md`
- `manuals/source/server-wago_frontend_ZH.md`
- `manuals/source/server-wago_igisol_gas_recycling_EN.md`
- `manuals/source/server-wago_igisol_gas_recycling_ZH.md`
- `manuals/source/server-wago_mrtof_EN.md`
- `manuals/source/server-wago_mrtof_ZH.md`
- `manuals/source/server-wago_trap_EN.md`
- `manuals/source/server-wago_trap_ZH.md`
- `manuals/source/server-wago_vertical_EN.md`
- `manuals/source/server-wago_vertical_ZH.md`
- `manuals/source/start-here_EN.md`
- `manuals/source/start-here_ZH.md`
- `manuals/source/system-build_EN.md`
- `manuals/source/system-build_ZH.md`
- `manuals/source/troubleshooting_EN.md`
- `manuals/source/troubleshooting_ZH.md`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/build_studio_manuals.py`
- `tools/manual_content.py`
- `tools/merge_manual_catalogues.py`
