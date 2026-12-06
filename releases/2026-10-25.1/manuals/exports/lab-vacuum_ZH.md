# 真空与气体

手册版本 2026-10-25.1。本手册用于模拟学习与参考。实际 IOC/客户端检查、文档页面检查与实物调试各自保留独立证据，请查阅当前交接和验证记录。合成模型观察与 ACK 不是独立实物测量。

在同一版本目录打开 **Start_Lab_Controls.command**。这是含三个合成实验室过程的独立桌面。点击 **Start simulation**，选择一个设备族，等待新鲜的 **SIM** 数据。改变设备族会停止全部输出，因此发送新设备族设置前要再次点击 **Enable outputs**。

在预设选择框按 ID 选示例，先点 **Enable outputs**，再点 **Apply preset**。**Apply preset 会立即发送预设参数**，并非只填输入框。自行尝试时修改有名称的控件，再点 **Apply controls**。按所列时间观察，然后点 **Save my run → Open my result**。每次保存会创建 `outputs/lab-YYYYmmdd-HHMMSS-ffffff/report.html` 及配套记录文件。每个目标保存一次，记录观察结果和对应路径。


## 按顺序完成这些目标

<span id="v1"></span>

## V1 · 抽真空

**应用前：** 所引用的 5 s 数值要求从新模拟开始。

**操作：** 在预设选择框选 **V1**，输出已使能时点击 **Apply preset**，发送以下有名称的设置：

泵 (`PUMP:CMD`) → `1` ; 进气阀 (`VALVE:CMD`) → `0` ; 气体流量 (`FLOW:CMD`) → `0` sccm; 漏气扰动 (`LEAK:CMD`) → `0` mbar

**观察 5 s：** 从新模型开始，5 s 后压强由约 0.001 降至 7.73e-6 mbar。

**保存：** 点击 **Save my run → Open my result**，找到本设备族读回值及请求记录，记下观察数值和完整目录。改变下一个预设前先保存。

<span id="v2"></span>

## V2 · 观察漏气

**应用前：** 保持同一设备族，接着 V1 做。

**操作：** 在预设选择框选 **V2**，输出已使能时点击 **Apply preset**，发送以下有名称的设置：

泵 (`PUMP:CMD`) → `1` ; 进气阀 (`VALVE:CMD`) → `0` ; 气体流量 (`FLOW:CMD`) → `0` sccm; 漏气扰动 (`LEAK:CMD`) → `0.003` mbar

**观察 5 s：** 泵保持开启，漏气使平衡压强趋近 0.003001 mbar。

**保存：** 点击 **Save my run → Open my result**，找到本设备族读回值及请求记录，记下观察数值和完整目录。改变下一个预设前先保存。

<span id="v3"></span>

## V3 · 通入气体

**应用前：** 接着 V2 做；本预设也会清除漏气扰动。

**操作：** 在预设选择框选 **V3**，输出已使能时点击 **Apply preset**，发送以下有名称的设置：

泵 (`PUMP:CMD`) → `1` ; 进气阀 (`VALVE:CMD`) → `1` ; 气体流量 (`FLOW:CMD`) → `2` sccm; 漏气扰动 (`LEAK:CMD`) → `0` mbar

**观察 5 s：** 泵和阀开启、流量 2 sccm 时压强趋近 0.002001 mbar；关闭阀后恢复。

**保存：** 点击 **Save my run → Open my result**，找到本设备族读回值及请求记录，记下观察数值和完整目录。改变下一个预设前先保存。

## 模型为何这样变化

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

## 结束并检查结果

如果下一个目标明确要求保留状态（T1→T2，或 T1→T3 比较），先完成并保存该目标。其他情况下，保存后点击 **STOP outputs**，等待 `OUTPUT:ENABLED=0` 与新的 `STOP:ACK`。电源电压/电流及加热输出归零；真空泵、阀和流量确认归零，压强继续按模型弛豫。温控模型保留温度并被动冷却；STOP 不会瞬间回到环境温度。点击 **Stop simulation**。重新打开 `report.html` 不会启动 IOC 或重放请求。**Reopen saved run** 打开只读记录视图。

需要新初始状态时，停止模拟后再启动。只换预设不会重置过程；同族预设保留模型状态，切换设备族则向全部族发送 STOP。STOP、故障或重启后，发送设置前必须再次明确使能。

## 趋势不同时

检查 **SIM**、已连接、质量新鲜及观察时间。确认先点 **Enable outputs** 再点 **Apply preset**。请求/ACK 与计算的过程读回值有区别。核对上面的初始状态要求，例如从已有电压开始的斜坡与从零开始不同。保留失败信息、保存证据，然后停止。故障选择器提供正常/冻结/断连练习；清除故障后输出仍禁用，不重放旧请求。

这里是通过真实本机 CA 提供的自主编写、有界软件模型。公式与数值预期不能验证真实真空腔、电源、加热器、传感器、协议驱动、接线或联锁。真空模型仅使用虚拟过程地址，不提供实物 WAGO 寄存器映射。

[返回全部实验](<../../site/more-examples_zh.html>) · [另一种语言](<../../site/lab-practice_vacuum_en.html>)

## 来源与更新记录

手册 ID：`lab-vacuum`。来源哈希随本 ID 保存在[目录](<../CATALOGUE.json>)。修改下列已维护来源或代码元数据后重建；不能通过修改生成手册来改变设备行为。

- `epics_lab/lab_ioc.py`
- `epics_lab/lab_models.py`
- `epics_lab/lab_ui.py`
- `examples/lab_sim.json`
- `tools/build_more_examples.py`
- `tools/manual_content.py`
