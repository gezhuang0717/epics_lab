# EPICS 实验室 Studio 安装与实验操作手册

版本 2026-10-23.3。本手册帮助你安装本机模拟器、运行三个完整实验、检查数值结果，并复现软件与文档。先完成下面的真空实验并保存一次结果。程序通过真实的本机 Channel Access 提供合成实验室过程；实物设备调试是独立且尚未核实的工作。

## 完成第一次实验并保存

1. 在这台 Mac 保持 PSSD 连接。在访达按 Command Shift G 打开以下目录，双击 **Start_Lab_Studio.command**，保持其终端窗口打开。

   ```text
   /Volumes/PSSD/codex/epics/releases/2026-10-23.3
   ```
2. 在 Studio 侧栏选择真空项目，第一次使用 **Quick preview 快速预览**。阅读目的及初始状态要求。快速预览只缩短观察时间，过程方程和控制器增益与完整实验相同。
3. 点击 **Start simulation 启动模拟**，等待 **SIM**、已连接及来源数据新鲜。仅打开程序不会启动 IOC。
4. 点击 **Enable outputs 使能输出**，再点 **Run experiment 运行实验**。观察当前阶段和曲线，依次为抽气、漏气、漏气后恢复、通气、通气后恢复。引导实验运行期间不要修改手动控制。
5. 等待实验进入终态。判定完成前阅读失败阶段或停止确认。标称保持时间不包含连接、确认和稳定等待时间。
6. 点击 **Save experiment 保存实验**，再点 **Open report 打开报告**。记下程序显示的真实保存目录。在报告查找项目 ID、运行档、阶段观察、曲线、实际采集的模拟样本与最终状态。保存错误不代表已有结果。
7. 点击 **STOP all 全部停止**，等待输出禁用和停止确认，再通过程序结束模拟。重新打开保存报告；报告是只读记录，不发送命令。

如果数据已经陈旧、其他实例占用端口或阶段失败，按后面的排查步骤处理并保留失败记录。能够找到并重开第一次结果后，再尝试完整实验。

## 需要保留的文件与软件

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
| `docs/exports/STUDIO_SETUP_ZH.*` | 新中文 MD、HTML、TeX、PDF 与 Word 版本 |
| `evidence/studio-manuals/` | 文档构建日志、哈希与页面渲染审查材料 |

运行锁文件包含 caproto 1.2.0、NumPy 2.2.6、PySide6 Essentials 6.8.3 与 shiboken6 6.8.3。它不会安装实物驱动、WAGO 寄存器映射、编译器或文档渲染工具链。

## 使用这台 Mac 已安装的环境

所有者已有运行时位于本项目内部。从发布目录执行：

```sh
cd '/Volumes/PSSD/codex/epics/releases/2026-10-23.3'
../../runtime/py312/bin/python --version
../../runtime/py312/bin/python -B -m epics_lab doctor
../../runtime/py312/bin/python -B -m epics_lab.studio
```

检查 Python 3.12 与 Studio 窗口。doctor 检查已安装软件环境；后续实际实验独立建立 IOC、客户端和界面证据。安装依赖、测试、复制和渲染前，PSSD 至少保留 4 GiB 可用空间：

```sh
df -h /Volumes/PSSD
```

程序初始输出禁用。STOP、故障、切换设备族或新模拟之后，在界面允许时重新明确使能。Studio 已占用端口时不要再启动另一个实验室 IOC。

## 安装独立的 Python 环境

以下是安装步骤，不等同于已经验证全新安装。将完整发布版放在可写目录，并在 4 GiB 保留空间之外为环境预留容量。使用与电脑架构对应的 Python 3.12。若没有 `python3.12`，先通过 Python 官方发行版或认可的本地安装流程安装，再继续。

1. 在所选发布目录打开终端，先确认文件及解释器：

```sh
pwd
ls requirements.lock epics_lab/studio.py examples/lab_sim.json
python3.12 --version
```

2. 如果已有 `.venv`，先检查再复用，保持其他项目环境独立。创建本发布版环境并安装锁文件：

```sh
python3.12 -m venv .venv
.venv/bin/python -m pip install --no-cache-dir -r requirements.lock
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

应用首先在这台 Mac 验证。全新安装、Windows、Linux 和 Raspberry Pi 各需自己的运行记录。后文的文档导出依赖额外写作工具链，运行 Studio 不需要它们。

## 认识 Studio 控件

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

## 理解软件连接关系

![Studio 软件连接图](../diagrams/studio-software_zh.png){width=5.8in}

Studio 拥有一个客户端与 IOC 会话。有界命令队列串行处理请求，并优先执行 STOP。IOC 在 `127.0.0.1` 上提供 `TRAIN:SIM:LAB:` 命名空间，使用 CA 服务端口 6074 和 repeater 端口 6075。独立套件工作台使用 6064/6065。每对端口只允许一个拥有者。这些是本机软件端点，不是实物设备地址。

请求值、模拟驱动确认与计算过程读回含义不同。例如电源 `VOLTAGE:ACK` 可以确认 10 V 请求，但限流使 `VOLTAGE:RB` 仍约为 4 V。质量与来源时间戳伴随这些数值；客户端连接成功不代表旧样本变得新鲜。

![实验阶段流程](../diagrams/studio-flow_zh.png){width=5.8in}

可编辑原件为 `docs/diagrams/studio-software_zh.svg` 与 `studio-flow_zh.svg`，描述软件拥有关系与实验流程，不是实物接线图。

<!-- PROJECTS BEGIN -->

## 真空循环 抽气、漏气、进气与恢复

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


## 电压电流扫描与平台读回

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


## 温度阶跃、冷却扰动与恢复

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


<!-- PROJECTS END -->

## 保存并解释完整结果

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

## 每次排查一个问题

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

## 复现与修改程序

在后续有名称的发布副本内修改。先读本版 README、handoff、输出索引、项目定义及验证记录。改变阶段时修改 `projects.py`，改变数值过程时修改 `lab_models.py`，改变 Studio 界面时修改 `studio.py`。保留套件案例配方与第一课。

使用项目运行时测试软件：

```sh
../../runtime/py312/bin/python -B -m unittest discover -s tests -v
```

模型测试、离线 Qt 与假客户端测试、真实本机 CA、可见界面流程、新用户计时和实物验收是不同证据类别。改源码后重跑受影响检查，再完成保存实验和只读重开。保留失败收据、源码哈希、准确命令、输出与限制，更新版本 README、输出索引和 handoff。

在所有者已配置机器上，仅重建本次新手册：

```sh
../../runtime/py312/bin/python -B tools/build_studio_manuals.py
../../runtime/py312/bin/python -B tools/build_studio_manuals.py --render --dpi 96
```

构建器使用已配置的 Codex 文档 Python 与 Node 依赖、已有 Pandoc 与 XeLaTeX、macOS 字体及保留的项目渲染器，不会安装写作依赖或启动 IOC。页面 PNG 和日志位于 `evidence/studio-manuals/`。`BUILD.json` 将手册字节与源码哈希绑定；布局验收必须明确审查最新 PDF 和 Word 页面图像。本次导出不替换早期手册。

## 准备独立核实的实物实验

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

前述软件连接图不能授权接线，也不能证明安全、医疗或高压能力。实物验收记录与模拟运行分开保存。后续虚拟学习可使用 [41 个套件练习指南](../../site/more-examples_zh.html)；引用原始案例前先核实准确实物身份。
