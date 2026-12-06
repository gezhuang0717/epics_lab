# 直流电源与限流

手册版本 2026-10-25.1。本手册用于模拟学习与参考。实际 IOC/客户端检查、文档页面检查与实物调试各自保留独立证据，请查阅当前交接和验证记录。合成模型观察与 ACK 不是独立实物测量。

在同一版本目录打开 **Start_Lab_Controls.command**。这是含三个合成实验室过程的独立桌面。点击 **Start simulation**，选择一个设备族，等待新鲜的 **SIM** 数据。改变设备族会停止全部输出，因此发送新设备族设置前要再次点击 **Enable outputs**。

在预设选择框按 ID 选示例，先点 **Enable outputs**，再点 **Apply preset**。**Apply preset 会立即发送预设参数**，并非只填输入框。自行尝试时修改有名称的控件，再点 **Apply controls**。按所列时间观察，然后点 **Save my run → Open my result**。每次保存会创建 `outputs/lab-YYYYmmdd-HHMMSS-ffffff/report.html` 及配套记录文件。每个目标保存一次，记录观察结果和对应路径。


## 按顺序完成这些目标

<span id="s1"></span>

## S1 · 设为 5 V

**应用前：** 选择电源族会停止全部输出；应用前重新明确使能。

**操作：** 在预设选择框选 **S1**，输出已使能时点击 **Apply preset**，发送以下有名称的设置：

电压请求 (`VOLTAGE:CMD`) → `5` V; 电流限制 (`CURRENT:LIMIT`) → `1` A; 电阻负载 (`LOAD:OHM`) → `10` ohm; 电压斜率 (`RAMP:RATE`) → `5` V/s

**观察 2 s：** 10 ohm 负载时电压达 5 V、电流为 0.5 A，状态为 CV。

**保存：** 点击 **Save my run → Open my result**，找到本设备族读回值及请求记录，记下观察数值和完整目录。改变下一个预设前先保存。

<span id="s2"></span>

## S2 · 限流

**应用前：** 不切换设备族，接着 S1 做。

**操作：** 在预设选择框选 **S2**，输出已使能时点击 **Apply preset**，发送以下有名称的设置：

电压请求 (`VOLTAGE:CMD`) → `12` V; 电流限制 (`CURRENT:LIMIT`) → `0.2` A; 电阻负载 (`LOAD:OHM`) → `10` ohm; 电压斜率 (`RAMP:RATE`) → `5` V/s

**观察 2 s：** 10 ohm 负载下，请求 12 V 被限制为 2 V、0.2 A，状态为 CC。

**保存：** 点击 **Save my run → Open my result**，找到本设备族读回值及请求记录，记下观察数值和完整目录。改变下一个预设前先保存。

<span id="s3"></span>

## S3 · 缓慢电压斜坡

**应用前：** 先点 STOP outputs，再点 Enable outputs，使本预设的起始电压为零。

**操作：** 在预设选择框选 **S3**，输出已使能时点击 **Apply preset**，发送以下有名称的设置：

电压请求 (`VOLTAGE:CMD`) → `10` V; 电流限制 (`CURRENT:LIMIT`) → `2` A; 电阻负载 (`LOAD:OHM`) → `10` ohm; 电压斜率 (`RAMP:RATE`) → `1` V/s

**观察 10 s：** 从零开始电压按 1 V/s 升至 10 V，电流趋近 1 A。

**保存：** 点击 **Save my run → Open my result**，找到本设备族读回值及请求记录，记下观察数值和完整目录。改变下一个预设前先保存。

## 模型为何这样变化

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

## 结束并检查结果

如果下一个目标明确要求保留状态（T1→T2，或 T1→T3 比较），先完成并保存该目标。其他情况下，保存后点击 **STOP outputs**，等待 `OUTPUT:ENABLED=0` 与新的 `STOP:ACK`。电源电压/电流及加热输出归零；真空泵、阀和流量确认归零，压强继续按模型弛豫。温控模型保留温度并被动冷却；STOP 不会瞬间回到环境温度。点击 **Stop simulation**。重新打开 `report.html` 不会启动 IOC 或重放请求。**Reopen saved run** 打开只读记录视图。

需要新初始状态时，停止模拟后再启动。只换预设不会重置过程；同族预设保留模型状态，切换设备族则向全部族发送 STOP。STOP、故障或重启后，发送设置前必须再次明确使能。

## 趋势不同时

检查 **SIM**、已连接、质量新鲜及观察时间。确认先点 **Enable outputs** 再点 **Apply preset**。请求/ACK 与计算的过程读回值有区别。核对上面的初始状态要求，例如从已有电压开始的斜坡与从零开始不同。保留失败信息、保存证据，然后停止。故障选择器提供正常/冻结/断连练习；清除故障后输出仍禁用，不重放旧请求。

这里是通过真实本机 CA 提供的自主编写、有界软件模型。公式与数值预期不能验证真实真空腔、电源、加热器、传感器、协议驱动、接线或联锁。真空模型仅使用虚拟过程地址，不提供实物 WAGO 寄存器映射。

[返回全部实验](<../../site/more-examples_zh.html>) · [另一种语言](<../../site/lab-practice_supply_en.html>)

## 来源与更新记录

手册 ID：`lab-supply`。来源哈希随本 ID 保存在[目录](<../CATALOGUE.json>)。修改下列已维护来源或代码元数据后重建；不能通过修改生成手册来改变设备行为。

- `epics_lab/lab_ioc.py`
- `epics_lab/lab_models.py`
- `epics_lab/lab_ui.py`
- `examples/lab_sim.json`
- `tools/build_more_examples.py`
- `tools/manual_content.py`
