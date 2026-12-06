# 更多实验：改一项、观察、保存、停止

从 **案例 15：电位器** 开始。你将设置合成输入，观察换算后的数值，保存报告并停止。无需电子学或 Python 基础。桌面程序执行实验，网页提供操作说明。

## 先完成案例 15

1. 在访达按 **Command–Shift–G**，输入 `/Volumes/PSSD/codex/epics/releases/2026-10-25.1`，双击 **Start_Kit_Examples.command**，保持其终端窗口打开。
2. 选择 **案例 15**，点击 **Start simulation**，等待 **SIM** 数据已连接且新鲜。
3. 选一个示例，点击 **Load example**，只填入可见控件。这个示例需要输出使能，因此点击 **Enable outputs**；再点 **Apply example**。按照 [案例 15 练习页](../../site/practice_15_zh.html) 核对每个读回值，包括准确数值和公式。
4. 点击 **Save selected lesson → Open saved result**，在 `report.html` 找到案例 15 的卡片和 **Recorded range（记录范围）**。步骤最后发送 STOP，所以最后的 LED ACK 为零；**Scalar CSV** 保留之前输入平台及对应 LED 数值。新目录为 `outputs/example-15-<timestamp>/`，桌面显示完整路径。
5. 点击 **STOP**，等待停止确认、输出禁用，再点 **Stop simulation**。重新打开已保存报告，确认仍能读到保存值。

示例的 **PASS** 是软件模型判据。记下你实际看到的数值和结果目录后再继续。如果还没有保存过结果，可以先做 [L001：双色灯与一次按键](../../site/first-steps_zh.html)。


## 案例 15：第一次准确核对

示例运行时观察这些数值。表格按界面方式四舍五入；练习页保留自动判据的精确容差。最后一步由程序自动发送 STOP，结束后保存已记录的两个平台。

| 步骤 | 有名称的请求 | 显示观察（已四舍五入） |
| --- | --- | --- |
| 1 | 电位器滑臂码 → `64` | ADC 转换码 = `64` count; 归一化转换值 ≈ `0.251`; 合成 LED 占空比 ≈ `25.1` % |
| 2 | 电位器滑臂码 → `192` | ADC 转换码 = `192` count; 归一化转换值 ≈ `0.7529`; 合成 LED 占空比 ≈ `75.29` % |
| 3 | 电位器滑臂码 → `128` | ADC 转换码 = `128` count |
| 4 | STOP并禁用输出 → `1` | 输出许可确认 = `0`; STOP:ACK = `1` |

## 按顺序完成十二个套件实验

每次只完成一行。练习页提供精确控件、请求值、等待时间、预期观察、公式、保存方法与结束操作。自行发送一个值时，修改有名称的输入框，再点旁边的 **Apply**。单独点 **Load example** 不会发送；**Apply example** 才会执行明确步骤。

| 顺序 | 练习页 | 你将学到什么 |
| --- | --- | --- |
| 1 | [案例 15 · 电位器](../../site/practice_15_zh.html) | 旋转虚拟电位器 |
| 2 | [案例 12 · ADC 模数转换模块](../../site/practice_12_zh.html) | 转换两个ADC码 |
| 3 | [案例 14 · PS2 操纵杆](../../site/practice_14_zh.html) | 找到摇杆中心与两个方向 |
| 4 | [案例 25 · DS18B20 温度](../../site/practice_25_zh.html) | 改变探头温度并注入CRC失败 |
| 5 | [案例 27 · DHT11 温湿度](../../site/practice_27_zh.html) | 改变温度，湿度按时间变化 |
| 6 | [案例 2 · RGB LED 灯](../../site/practice_2_zh.html) | 混合红、蓝与品红 |
| 7 | [案例 29 · I²C LCD1602液晶](../../site/practice_29_zh.html) | 写LCD两行，再清空 |
| 8 | [案例 24 · 超声波测距](../../site/practice_24_zh.html) | 把厘米换算为距离及回波时间 |
| 9 | [案例 34 · UART RFID 读卡器](../../site/practice_34_zh.html) | 读取固定有效帧并禁用读卡器 |
| 10 | [案例 26 · 旋转编码器](../../site/practice_26_zh.html) | 累计反向步数、保持并清零 |
| 11 | [案例 36 · 减速步进电机](../../site/practice_36_zh.html) | 命令64步，再返回64步 |
| 12 | [案例 40 · 双 HT16K33 16×8 点阵背包](../../site/practice_40_zh.html) | 确认生成点阵图案并清空 |

## 九个实验室过程目标

在同一版本目录打开 **Start_Lab_Controls.command**。这是含三个合成实验室过程的独立桌面。点击 **Start simulation**，选择一个设备族，等待新鲜的 **SIM** 数据。改变设备族会停止全部输出，因此发送新设备族设置前要再次点击 **Enable outputs**。

在预设选择框按 ID 选示例，先点 **Enable outputs**，再点 **Apply preset**。**Apply preset 会立即发送预设参数**，并非只填输入框。自行尝试时修改有名称的控件，再点 **Apply controls**。按所列时间观察，然后点 **Save my run → Open my result**。每次保存会创建 `outputs/lab-YYYYmmdd-HHMMSS-ffffff/report.html` 及配套记录文件。每个目标保存一次，记录观察结果和对应路径。


[打开已有的模拟保存记录](../../site/../outputs/lab-20261025-175456-453305/report.html) — 你的运行会保存到另一个带时间戳的目录。

| 目标 | 设备族 | 观察时长 | 初始状态与预期观察 |
| --- | --- | --- | --- |
| [V1 · 抽真空](../../site/lab-practice_vacuum_zh.html#v1) | 真空与气体 | 5 s | 所引用的 5 s 数值要求从新模拟开始。 从新模型开始，5 s 后压强由约 0.001 降至 7.73e-6 mbar。 |
| [V2 · 观察漏气](../../site/lab-practice_vacuum_zh.html#v2) | 真空与气体 | 5 s | 保持同一设备族，接着 V1 做。 泵保持开启，漏气使平衡压强趋近 0.003001 mbar。 |
| [V3 · 通入气体](../../site/lab-practice_vacuum_zh.html#v3) | 真空与气体 | 5 s | 接着 V2 做；本预设也会清除漏气扰动。 泵和阀开启、流量 2 sccm 时压强趋近 0.002001 mbar；关闭阀后恢复。 |
| [S1 · 设为 5 V](../../site/lab-practice_supply_zh.html#s1) | 直流电源与限流 | 2 s | 选择电源族会停止全部输出；应用前重新明确使能。 10 ohm 负载时电压达 5 V、电流为 0.5 A，状态为 CV。 |
| [S2 · 限流](../../site/lab-practice_supply_zh.html#s2) | 直流电源与限流 | 2 s | 不切换设备族，接着 S1 做。 10 ohm 负载下，请求 12 V 被限制为 2 V、0.2 A，状态为 CC。 |
| [S3 · 缓慢电压斜坡](../../site/lab-practice_supply_zh.html#s3) | 直流电源与限流 | 10 s | 先点 STOP outputs，再点 Enable outputs，使本预设的起始电压为零。 从零开始电压按 1 V/s 升至 10 V，电流趋近 1 A。 |
| [T1 · 阶跃至 40 度](../../site/lab-practice_thermal_zh.html#t1) | 温度控制器 | 60 s | 若需从 22 degC 开始，停止再启动模拟，然后选择温控族并明确使能。 加热器最初饱和至 100%，随后下降；约 60 s 内温度趋近 40 degC。 |
| [T2 · 设定值改为 30 度](../../site/lab-practice_thermal_zh.html#t2) | 温度控制器 | 60 s | 在同一设备族完成 T1 后做，不点 STOP；保留温度和有界 PI 积分状态。 从 40 degC 开始，加热减弱并经被动冷却趋近 30 degC；无主动制冷。 |
| [T3 · 冷却扰动](../../site/lab-practice_thermal_zh.html#t3) | 温度控制器 | 60 s | 先重新应用 T1，等待接近平衡，记下加热百分比；不点 STOP，应用 T3，按所列时间后比较。 相同设定值下，平衡时冷却扰动需要额外约 15 个百分点的加热功率。 |

每个目标保存后按练习页结束。T2/T3 特意保留温度状态：先完成所述比较，再停止。最终点击 **STOP outputs → Stop simulation**。重置初始状态需要停止再启动 IOC，单独 STOP 会保留当前温度。


## 全部 41 个套件练习页

上面是建议的入门顺序。想学习其他设备行为时使用下表。原始资料中没有案例 3；9-1 与 9-2 是两个独立案例。

| 案例 | 练习 | 目标 |
| --- | --- | --- |
| 1 | [双色 LED](../../site/practice_1_zh.html) | 比较两个LED占空比 |
| 2 | [RGB LED 灯](../../site/practice_2_zh.html) | 混合红、蓝与品红 |
| 4 | [继电器](../../site/practice_4_zh.html) | 请求继电器开，再关 |
| 5 | [激光模块输出](../../site/practice_5_zh.html) | 观察自动开启时限 |
| 6 | [轻触按键](../../site/practice_6_zh.html) | 按下再松开按键一次 |
| 7 | [倾斜开关](../../site/practice_7_zh.html) | 倾斜并复位虚拟开关 |
| 8 | [振动开关](../../site/practice_8_zh.html) | 施加再释放一次振动电平事件 |
| 9-1 | [有源蜂鸣器](../../site/practice_9-1_zh.html) | 观察有时限的有源蜂鸣脉冲 |
| 9-2 | [无源音调蜂鸣器](../../site/practice_9-2_zh.html) | 准备并播放一次模拟A4音调 |
| 10 | [干簧管开关](../../site/practice_10_zh.html) | 激活再释放虚拟干簧管 |
| 11 | [U 型光电开关](../../site/practice_11_zh.html) | 遮挡并清除虚拟槽 |
| 12 | [ADC 模数转换模块](../../site/practice_12_zh.html) | 转换两个ADC码 |
| 13 | [雨滴探测](../../site/practice_13_zh.html) | 比较合成湿润度码 |
| 14 | [PS2 操纵杆](../../site/practice_14_zh.html) | 找到摇杆中心与两个方向 |
| 15 | [电位器](../../site/practice_15_zh.html) | 旋转虚拟电位器 |
| 16 | [模拟霍尔传感器](../../site/practice_16_zh.html) | 比较霍尔相对区间 |
| 17 | [模拟温度/热敏电阻](../../site/practice_17_zh.html) | 计算温度并识别无效端点 |
| 18 | [声音传感器](../../site/practice_18_zh.html) | 跨越合成声音阈值 |
| 19 | [光敏传感器](../../site/practice_19_zh.html) | 比较两个光敏分压码 |
| 20 | [火焰检测教学输入](../../site/practice_20_zh.html) | 比较火焰模块教学码 |
| 21 | [烟雾/气体模块教学输入](../../site/practice_21_zh.html) | 触发并静音合成气体指示 |
| 22 | [红外遥控解码及 RGB](../../site/practice_22_zh.html) | 查看固定按键及映射局限 |
| 23 | [触摸开关](../../site/practice_23_zh.html) | 触摸并释放虚拟开关 |
| 24 | [超声波测距](../../site/practice_24_zh.html) | 把厘米换算为距离及回波时间 |
| 25 | [DS18B20 温度](../../site/practice_25_zh.html) | 改变探头温度并注入CRC失败 |
| 26 | [旋转编码器](../../site/practice_26_zh.html) | 累计反向步数、保持并清零 |
| 27 | [DHT11 温湿度](../../site/practice_27_zh.html) | 改变温度，湿度按时间变化 |
| 28 | [红外避障开关](../../site/practice_28_zh.html) | 引入再移除虚拟障碍 |
| 29 | [I²C LCD1602液晶](../../site/practice_29_zh.html) | 写LCD两行，再清空 |
| 30 | [BMP280 气压/温度](../../site/practice_30_zh.html) | 比较气压高度参考设置 |
| 31 | [MPU6050 加速度/陀螺仪](../../site/practice_31_zh.html) | 查看类重力Z及时间运动通道 |
| 32 | [DS1307 实时时钟](../../site/practice_32_zh.html) | 准备UTC时间戳并明确应用 |
| 33 | [循迹开关](../../site/practice_33_zh.html) | 跨过再离开虚拟线 |
| 34 | [UART RFID 读卡器](../../site/practice_34_zh.html) | 读取固定有效帧并禁用读卡器 |
| 35 | [直流电机/风扇](../../site/practice_35_zh.html) | 风扇接受命令正向斜升再反向 |
| 36 | [减速步进电机](../../site/practice_36_zh.html) | 命令64步，再返回64步 |
| 37 | [PIR 热释电运动指示](../../site/practice_37_zh.html) | 预热后比较PIR静止与运动 |
| 38 | [MAX30102 光电脉搏教学传感器](../../site/practice_38_zh.html) | 采集光学演示数据并查看无效生理标志 |
| 39 | [VL53L0X ToF 测距](../../site/practice_39_zh.html) | 把测试量换算成ToF毫米 |
| 40 | [双 HT16K33 16×8 点阵背包](../../site/practice_40_zh.html) | 确认生成点阵图案并清空 |
| 41 | [综合温度教学系统](../../site/practice_41_zh.html) | 依次进入低温、正常和高温区，再静音 |

## 做完以后，再理解 PV、IOC、模型与证据

**PV** 是一个有名称的值或请求，**IOC** 提供 PV 并处理命令。本桌面通过真实的 **Channel Access（CA）** 与仅绑定本机的模拟器通信。有名称的控件方便你设置 PV，打开指南不是控制命令。需要技术名称时可查看高级 PV 表。

每个练习页的模型公式解释本软件的行为，并说明单位和假设。模拟 ACK 只是软件确认，不能证明实物亮度、流量、位置、压力、电流或温度。板卡/模块身份、供电、逻辑电平、接线、总线冲突与准确 WAGO 寄存器表仍待核实。教学模块不构成安全或医学功能验证。

请结合请求值、模拟确认值、质量、时间戳与保存结果判断实验。案例 38 特意以采集暂停、最后样本 **STALE** 结束；保存这个预期的历史状态，下一次运行按练习页的明确重启路线操作。非预期的数据陈旧、注入故障或断连时，保留失败信息，点击 **STOP** 并停止模拟。重启后输出保持禁用，直到你明确使能。已保存报告是只读记录，打开时不会发送请求。

## 终端备用方式与指南复现

双击无法打开套件工作台时，在终端运行：

```sh
cd '/Volumes/PSSD/codex/epics/releases/2026-10-25.1'
./Start_Kit_Examples.command
```

三个独立过程模型使用同一目录中的 `./Start_Lab_Controls.command`。套件 IOC 使用本机 **6064/6065** 端口，过程模型使用 **6074/6075**。每对端口只启动一个实例。出现“address already in use”表示端口被占用，先关闭你启动的那个实例，再重试。

使用项目已安装运行时重新生成本次 MD/HTML 指南：

```sh
cd '/Volumes/PSSD/codex/epics/releases/2026-10-25.1'
../../runtime/py312/bin/python -B tools/build_more_examples.py
```

若客户端提示 **source sample is old despite IOC GOOD**，表示服务器没有发布新采样。面板保留的上次观察属于历史，不能当作新鲜反馈。保存错误文字并停止、重启模拟；即使收不到新快照，示例执行也有有限截止时间。

切换套件课程会取消序列、丢弃排队请求并停止输出。等待新课程采样后，再明确使能。正在执行的有界 CA 操作结束后，STOP 优先处理。重开运行属于只读：替换观察内容、清除上一示例 PASS，不能把它另存为新实验；需要先启动新模拟。

生成器读取 `epics_lab/recipes.py` 与 `epics_lab/lab_models.py`，收据为 `evidence/MORE_EXAMPLES_BUILD.json`。它只生成文档，不执行设备动作。保留的 .1 PDF/DOCX/TeX 长篇手册仍是参考版本，本次 .3 新指南仅为 MD/HTML。文档生成成功与模型测试、真实 IOC/客户端检查、原生界面观察和操作员实物验收分别记录。
