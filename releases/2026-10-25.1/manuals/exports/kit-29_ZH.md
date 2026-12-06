# 套件案例 29：I²C LCD1602液晶

手册版本 2026-10-25.1。本手册用于模拟学习与参考。实际 IOC/客户端检查、文档页面检查与实物调试各自保留独立证据，请查阅当前交接和验证记录。合成模型观察与 ACK 不是独立实物测量。

写LCD两行，再清空

## 做完一个完整实验

1. 在本版本目录打开 **Start_Kit_Examples.command**。在课程选择框选 **案例 29**，点击 **Start simulation**，等到 **SIM** 数据已连接且新鲜。
2. 在示例选择框选一个有名称的示例。点击 **Load example**：只填入有名称的控件，不发送设备请求。
3. 如果本页说明示例需要使能输出，点击 **Enable outputs**。载入示例不会自动使能。
4. 点击一次 **Apply example**。程序发送下面列出的有界步骤，等待预期观察，并按模型判据显示 **PASS** 或 **FAIL**。运行时观察数值；界面显示可能四舍五入，自动检查则使用下表的精确容差。如果步骤列出 STOP，程序会在结束前自动发送 STOP。也可改一个有名称的输入框，再点击相邻的 **Apply**，完成你自己的单项实验。
5. 点击 **Save selected lesson**，再点击 **Open saved result**。桌面在 `outputs/example-29-YYYYMMDD-HHMMSS-microseconds/` 下显示真实的完整结果目录。在 `report.html` 找到本案例、读回值与质量。卡片显示最后值和 **Recorded range（记录范围）**；步骤以 STOP 结束时，最后的输出 ACK 可能为零。通过 **Scalar CSV** 链接（`scalars.csv`）查找先前各步数值，通过目录中的 `commands.jsonl` 查看请求，并记下完整目录。保存报错不代表已有结果。
6. 点击 **STOP**，有相应状态时等到输出已禁用、停止已确认；再点击 **Stop simulation**。重新打开已保存结果。打开 HTML 报告不会发送设备请求。

网页用于阅读，链接不会启动桌面或发送控制。这里仅使用本机模拟器，无需板卡或接线。

## 精确示例与观察结果


**输出使能：点击 Apply example 前必须使能。**

### 写LCD两行，再清空

| 步骤 | Apply example 发出的请求 | 预期软件观察 |
| --- | --- | --- |
| 1 | LCD 第一行 (`TEXT:ROW1`) → `EPICS Lab`; LCD 第二行 (`TEXT:ROW2`) → `Hello EPICS` | 约 0.5 s 后：已接受 LCD 文字 (`TEXT:ACK`) = `EPICS Lab\|Hello EPICS`. 写入EPICS Lab与Hello EPICS；比较请求行与组合ACK。 |
| 2 | LCD 第二行 (`TEXT:ROW2`) → `Saved example` | 约 0.5 s 后：已接受 LCD 文字 (`TEXT:ACK`) = `EPICS Lab\|Saved example`. 把第二行换成Saved example。 |
| 3 | 清空显示 (`CLEAR`) → `1` | 约 0.5 s 后：已接受 LCD 文字 (`TEXT:ACK`) = `""`; LCD第一行请求 (`TEXT:ROW1`) = `""`; LCD第二行请求 (`TEXT:ROW2`) = `""`. 明确清空两行。 |
| 4 | STOP并禁用输出 (`STOP`) → `1` | 约 0.5 s 后：输出许可确认 (`ENABLED`) = `0`; STOP:ACK (`STOP:ACK`) = `1`. 示例发送 STOP；确认输出已禁用，再保存运行。 |


## 下次可自行修改的控件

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

## 这些数值表示什么

| 读回值 | 单位 | 模型/公式 | 解释 | 证据类别 |
| --- | --- | --- | --- | --- |
| LCD第一行请求 (`TEXT:ROW1`) |  | 最近填写的ASCII行，最多16字符 | 请求文字；驱动确认见TEXT:ACK。 | accepted_configuration |
| LCD第二行请求 (`TEXT:ROW2`) |  | 最近填写的ASCII行，最多16字符 | 请求文字；驱动确认见TEXT:ACK。 | accepted_configuration |
| 已接受 LCD 文字 (`TEXT:ACK`) |  | 第一行+'\|'+第二行；CLEAR→空 | 模拟驱动文字确认，并非LCD照片。 | accepted_command |
| 输出许可确认 (`ENABLED`) |  | 明确 ENABLE→1；STOP→0 | 模拟器接受的许可，并非电气通电观察。 | accepted_command |
| 采样质量 (`QUALITY`) |  | 正常→GOOD；冻结并超过时限→STALE；畸形→INVALID；断连→DISCONNECTED | 合成新鲜度与故障状态；不能认证硬件。 | synthetic_sample |

## 看不到预期结果时

先检查已连接、数据新鲜。确认 **Load example** 之后又点了 **Apply example**，需要时已使能输出。阅读界面失败信息；请求值与 ACK 是两个概念。STOP 或重启后必须重新明确使能。改变实验前先保存失败证据，不要把其他案例或运行的 PASS 当成本次结果。

以上判据是自主编写的合成模型预期行为。ACK 是模拟驱动确认，不是独立实物测量。本页不提供已核实的实物接线、引脚分配、模块身份或 WAGO 寄存器表；连接真实设备前必须另行核实。

[返回学习路线](<../../site/more-examples_zh.html>) · [早期完整案例参考](<../../site/lesson-29_zh.html>) · [可编辑路线源码](<../../docs/content/MORE_EXAMPLES_ZH.md>)

B5 · I2C LCD backpack

## 学习目标

给出行列边界、字符编码及实物观察栏。

## 原理与计算示例

LCD1602 通过 I²C 背包接收两行有限字符集文本。更新前需校验行长度与编码。通信确认不能证明可见字符正确；地址、对比度、背光供电与控制器映射需检查。

## 前提与器材

模拟只需要本版本和兼容 Python 环境，无需板卡或源笔记本。后续实物器材暂定为已识别的I²C LCD1602液晶模块、合适控制器或接口、已核实供电，以及所需驱动或电平转换。准确元件型号与额定值尚未核实。

## 来源与静态阅读

来源引用: `29.I2C LCD1602液晶显示实验.ipynb`. 原始来源 SHA256:

`953d14dda6118bcccc32b329918301a1dae40e0d8cbc3342a9f85223066eba02`

LCD1602助手使用SMBus1、地址0x27、背光1、16字符行，源0.8s滚动。

- 本次静态阅读未确认其他缺陷；不代表代码正确性认证。

## 连接与资源分配

实物接线草案  准确设备尚未核实. 这些值来自提供的源码，不是批准线表。必须按准确板卡核对 BCM 与物理针脚编号。在分配共享管脚、地址、功率和接口所有权之前，不能同时连接多个课程。

| 接口 | 来源引用 |
| --- | --- |
| 源码中的 BCM GPIO | 未明确记录 |
| 源码明确的 I²C 地址 | 0x27 |
| 源码中的 ADC 通道 | 未明确记录 |

核实背包芯片/地址/电压、上拉电源、对比度及字符ROM，不预设支持汉字。

## PV 参考 

SIM: `TRAIN:SIM:KIT:29:`  HW: `TRAIN:HW:KIT:29:`

公共设备、输出元数据和模拟控制见手册与 PV 搜索。下表为本案例目录中的通道。硬件命名空间为后续已核实后端预留。

| 后缀 | 类型 | 访问 | 单位 | 含义与限值 |
| --- | --- | --- | --- | --- |
| `TEXT:ROW1` | string | rw |  | configured parameter ASCII ≤39 chars; row ≤16 |
| `TEXT:ROW2` | string | rw |  | configured parameter ASCII ≤39 chars; row ≤16 |
| `CLEAR` | enum | wo |  | command 0 .. 1 |
| `TEXT:ACK` | string | ro |  | driver ack |
| `SCROLL:PERIOD` | float | rw | s | configured parameter 0.05 .. 10 |

## 模拟操作

1. 运行 `doctor`，校验 `examples/sim.json`，再执行 `python -m epics_lab run --desktop`。
2. 选择案例 29，确认 SIM 模式、连接、质量及最后有效样本的年龄。
3. 观察基线。输入课程使用合成输入或按键控制；输出课程先明确使能，再修改允许范围内请求并比较确认。类型与限值见表。
4. 按下表练习正常场景。通过 `record` 或桌面操作保存，使用 `report` 重新打开，检查配置、质量、样本与输出位置。
5. 恢复 normal 故障状态，输出课程请求 STOP，停止记录并关闭本实例拥有的模拟器。

## 故障练习与结束清理

使用 `SIM:FAULT` 选择 `freeze`、`disconnect`、`malformed`，之后恢复 `normal`。冻结保留最后成功时间戳，超过配置阈值后陈旧；失联必须显示失联质量。无效值应被拒绝，不能把旧确认当作新接受。`SIM:DELAY` 用于有界延迟。输出在重连后需要明确重新使能。这里的场景是待执行程序，不是已有通过证书。

| 场景 | 步骤 |
| --- | --- |
| normal | 写两行、清屏，并按明确填充规则滚动确定文本。 |
| invalid | 测试超长/不支持字符、NACK及总线恢复，明确拒绝/截断策略。 |
| stale | 冻结成功采样；超过配置时限后 QUALITY 为 STALE，时间戳不再推进。 |
| disconnect | 注入适配器失联；标记 DISCONNECTED，不再发布新的有效采样，再验证有限重试及重连。 |
| limits | 按拟定 PV 边界校验输入；启用实物后端前，依据准确模块型号批准电气及工作限值。 |
| stop | STOP 请求本课的非激活状态；模拟验证确认时限，实物阶段观察输出。重连或重启后必须明确重新使能。 |

## 验收记录

分别记录模拟输入、预期值和观察值，IOC 读写监视与时间戳，界面任务、保存和重开，双语内容和每种格式渲染。链接实际验证文件，未执行项目标为未测试。

实物记录仍未完成。填写准确设备和固件、已批准线表、供电、操作者和日期、参考仪器、容差、实测结果与证据路径。操作员观察文字/背光及清屏，I²C确认不等于屏幕文字可见。

## 可编辑实物接线记录——草案

下表仅转录源码观察，不能批准任何接线。实物使用前逐项填写目标端子、物理针脚、方向、电压域、供电/地、驱动级、总线所有权、参考图与核实人员。这里不推断电源与接地。

| 源码观察 | 准确目标端子 | 编号体系 | 方向/电平 | 核实证据 |
| --- | --- | --- | --- | --- |
| I2C 0x27 | 未核实——填写准确设备 | 仅源码地址 | 未核实——填写准确设备 | 未核实——填写准确设备 |

## 来源与更新记录

手册 ID：`kit-29`。来源哈希随本 ID 保存在[目录](<../CATALOGUE.json>)。修改下列已维护来源或代码元数据后重建；不能通过修改生成手册来改变设备行为。

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`
