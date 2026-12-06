# 电压电流扫描与平台读回

手册版本 2026-10-25.1。本手册用于模拟学习与参考。实际 IOC/客户端检查、文档页面检查与实物调试各自保留独立证据，请查阅当前交接和验证记录。合成模型观察与 ACK 不是独立实物测量。

## 搭建并启动本项目

在版本目录打开 **Start_Lab_Studio.command**，在侧栏选择本项目与 QUICK 或 FULL 档。点击 **Start simulation**，等待 SIM 已连接且来源新鲜，再点 **Enable outputs → Run experiment**。引导步骤运行时不要修改 Manual controls。环境未安装时先读安装手册；程序不会自动选择实物。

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

每个阶段必须同时满足墙钟保持时间和已观察来源样本时间戳的跨度；缓存旧数据不能完成来源保持。`project-points.csv` 中 `hold_s` 是墙钟时间，`source_hold_s` 是来源观察时长，对应 JSON 字段为 `source_hold_duration_s`。标称保持是最短观察窗口；确认、稳定与通信会增加实际总运行时间。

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

前述软件连接图不能授权接线，也不能证明安全、医疗或高压能力。实物验收记录与模拟运行分开保存。后续虚拟学习可使用 [41 个套件练习指南](<../../site/more-examples_zh.html>)；引用原始案例前先核实准确实物身份。

## 来源与更新记录

手册 ID：`project-supply_sweep`。来源哈希随本 ID 保存在[目录](<../CATALOGUE.json>)。修改下列已维护来源或代码元数据后重建；不能通过修改生成手册来改变设备行为。

- `Start_Lab_Studio.command`
- `docs/content/STUDIO_SETUP_ZH.md`
- `epics_lab/lab_models.py`
- `epics_lab/projects.py`
- `epics_lab/studio.py`
- `tools/build_studio_manuals.py`
- `tools/manual_content.py`
