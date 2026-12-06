# 案例到EPICS规划矩阵

2026-10-21 · revision 2 · 仅规划/静态检查

41个源案例，本文件为拟定实现/测试/手册契约，不是可运行设备代码或完成版手册。

41个独立案例 / 52个笔记本 / 11份重复别名；缺案例3。

仅静态读取笔记本代码及选定助手文本；实现、模拟、IOC/客户端、硬件、手册及导出均为planned，未运行供应商单元或启动脚本。

## 如何阅读与使用本矩阵

从案例1与6组成一个完整虚拟课程，再按项目计划阶段推进。数字案例顺序是源标识，不是实现优先级。

完整结构记录在[JSON](CASE_REQUIREMENTS.json)，[CSV](CASE_REQUIREMENTS.csv)可供表格筛选；其中保留完整原路径、64位哈希、别名、PV元数据、逐例状态及准确共享资源重叠。

清单内无案例3笔记本。P0阶段向供应商/BOM核实；不能虚构已购模块或以自造课程充当原案例覆盖。

## 通用设备/PV/测试规则

全部后缀均为拟定；SIM/HW为互斥部署配置。*_ACK是驱动确认，实测反馈需独立核实传感器，源数值不会自动成为电气限值。

PV单位：`count`原始码、`1`归一化、`%`命令占空比，以及`degC`、`%RH`、`m`、`mm`、`hPa`、`s`、`Hz`；无换算证据时不使用校准工程单位。

公共后缀： `MODE`, `CONNECTED`, `QUALITY`, `TIMESTAMP`, `AGE`, `HEARTBEAT`, `ERROR:CODE`, `ERROR:TEXT`, `SAMPLE:PERIOD`, `STALE:AFTER`, `ACQ:ENABLE`.

输出课程额外定义： `ENABLE`, `STOP`, `ENABLED`, `STOP:ACK`, `READBACK:KIND`.

所列命令均为PV契约提案，并非现有可运行命令行程序；源配置数值不等于已批准电气工作限值。

- `COMMON`: 检查PV类型/有限值、采样年龄/陈旧、适配器失联/重连、超时、配置保存/重开及SIM与硬件隔离。
- `OUTPUT`: 启动非激活、明确使能、拒绝无效/越界、原子更新、有界STOP、迟到/重复确认、重连/重启不自动使能；软件停止与实物观察分别验证。
- `EDGE`: 消抖、脉宽、升降边沿、重复事件及有限计数溢出，记录事件速率边界。
- `ADC`: 原始端点/中点、参考电压、饱和及无效/NaN，区分归一化与校准工程量。
- `I2C`: 错误/缺失地址、NACK、超时、短读、总线恢复及地址冲突，模拟不自动探测未知硬件。
- `ONEWIRE`: 明确设备ID，CRC正误、畸形/短/缺文件、重复样本及有限重试，哨兵值不能当作有效温度。
- `FRAME`: 确定性字节/事件流，跨分片帧、未知键/ID、重复、错误输入及重连重同步。
- `DISPLAY`: 文本/帧尺寸/编码边界、空/清屏、动画有界取消、部分更新失败及确认与可见图像区别。
- `MOTION`: 有限命令长度、速度/斜坡/方向约束、非阻塞取消/停止、堵转/失步模型及诚实命令位置标签。

## 接线及硬件证据关卡

- 按实物照片核实板卡/模块型号、端子、供电/逻辑电平、极性、驱动/电平转换，再依据准确型号权威资料核对BCM与物理脚对应。
- 连接前建立已批准独立接线配置与功率预算，组合案例须分配GPIO/总线/地址/通道。
- 下列笔记本分配仅为源观察；硬件清点关卡通过前，实物接线图、准确电压与器件数值均未核实。

记录操作员/日期、准确硬件/固件/库版本、源/配置哈希、已核实接线表、参考仪器、明确容差、观察与证据路径。测试前据准确数据手册及参考设备批准数值容差，模拟通过不能关闭实物关卡。

每例提供等价EN/ZH课程：内容、入门任务、BOM/照片、已核实原理图与接线表、SIM及后续HW流程、PV类型/单位/范围、预期界面/趋势/日志、故障恢复、保存/重开、原理、排障及实物验收单；可编辑源生成Markdown/TeX/PDF/DOCX/HTML与本地站点卡片，目前无导出物。

夹具文件名是后续版本化测试建议，并非现存文件。优先合成序列及生成图案，实测/供应商样本保留来源，不公开许可受限笔记本或资源。

## 覆盖总览

| 案例 | 课程 | 阶段 | 设备连接 |
|---|---|---|---|
| 1 | [双色 LED](#case-1) | P2 | GPIO PWM |
| 2 | [RGB LED 灯](#case-2) | P3a | GPIO PWM |
| 4 | [继电器](#case-4) | P4a | GPIO digital output |
| 5 | [激光模块输出](#case-5) | P4a | GPIO digital output |
| 6 | [轻触按键](#case-6) | P2 | GPIO digital input + indicator outputs |
| 7 | [倾斜开关](#case-7) | P3a | GPIO digital input + indicator outputs |
| 8 | [振动开关](#case-8) | P3a | GPIO digital input + indicator outputs |
| 9-1 | [有源蜂鸣器](#case-9-1) | P4a | GPIO digital output |
| 9-2 | [无源音调蜂鸣器](#case-9-2) | P4a | GPIO tone/PWM |
| 10 | [干簧管开关](#case-10) | P3a | GPIO digital input + indicator outputs |
| 11 | [U 型光电开关](#case-11) | P3a | GPIO digital input + indicator outputs |
| 12 | [ADC 模数转换模块](#case-12) | P3b | SPI MCP3008 + GPIO |
| 13 | [雨滴探测](#case-13) | P3b | SPI MCP3008 + GPIO |
| 14 | [PS2 操纵杆](#case-14) | P3b | SPI MCP3008 |
| 15 | [电位器](#case-15) | P3b | SPI MCP3008 + GPIO |
| 16 | [模拟霍尔传感器](#case-16) | P3b | SPI MCP3008 |
| 17 | [模拟温度/热敏电阻](#case-17) | P3b | SPI MCP3008 + GPIO |
| 18 | [声音传感器](#case-18) | P3b | SPI MCP3008 |
| 19 | [光敏传感器](#case-19) | P3b | SPI MCP3008 |
| 20 | [火焰检测教学输入](#case-20) | P3b | SPI MCP3008 + GPIO |
| 21 | [烟雾/气体模块教学输入](#case-21) | P3b | SPI MCP3008 + GPIO |
| 22 | [红外遥控解码及 RGB](#case-22) | P3c | LIRC receiver + GPIO RGB |
| 23 | [触摸开关](#case-23) | P3a | GPIO digital input + indicator outputs |
| 24 | [超声波测距](#case-24) | P3c | GPIO trigger/echo timing |
| 25 | [DS18B20 温度](#case-25) | P3c | Linux 1-wire sysfs |
| 26 | [旋转编码器](#case-26) | P3c | GPIO quadrature + button |
| 27 | [DHT11 温湿度](#case-27) | P3c | GPIO DHT timing |
| 28 | [红外避障开关](#case-28) | P3a | GPIO digital input |
| 29 | [I²C LCD1602液晶](#case-29) | P3d | I2C LCD backpack |
| 30 | [BMP280 气压/温度](#case-30) | P3d | I2C BMP280 |
| 31 | [MPU6050 加速度/陀螺仪](#case-31) | P3d | I2C MPU6050 |
| 32 | [DS1307 实时时钟](#case-32) | P3d | I2C DS1307 |
| 33 | [循迹开关](#case-33) | P3a | GPIO digital input |
| 34 | [UART RFID 读卡器](#case-34) | P3c | UART 2400 8N1 + GPIO enable |
| 35 | [直流电机/风扇](#case-35) | P4b | GPIO motor-driver inputs |
| 36 | [减速步进电机](#case-36) | P4b | GPIO four-coil driver |
| 37 | [PIR 热释电运动指示](#case-37) | P3a | GPIO PIR + RGB outputs |
| 38 | [MAX30102 光电脉搏教学传感器](#case-38) | P3e | I2C MAX30102 FIFO |
| 39 | [VL53L0X ToF 测距](#case-39) | P3d | I2C VL53L0X |
| 40 | [双 HT16K33 16×8 点阵背包](#case-40) | P3d | I2C HT16K33 |
| 41 | [综合温度教学系统](#case-41) | P4c | 1-wire + SPI MCP3008 + GPIO RGB/buzzer |

## 逐例契约

### 输出

<a id="case-1"></a>

#### 1 — 双色 LED (P2)

源： 1.双色LED实验.ipynb · SHA-256 `844f481caa857ae5865b31cd0279bcf9c08735aeca7c0f4de0f78505ece0aea5` · 1 个重复别名

源观察配置： 红灯 GPIO17、绿灯 GPIO18；源 PWM 为 2000 Hz，将打包颜色 0..255 映射至 0..1 占空比，0.5 s 切换。

拟定PV： `RED:SET` rw [%]; `RED:ACK` ro [%]; `GREEN:SET` rw [%]; `GREEN:ACK` ro [%]; `PWM:FREQUENCY` rw [Hz].

接线核实条件： 确认共阳/共阴、串联电阻、极性及逻辑驱动电流；上述管脚仅属本课配置。

虚拟验收： 分别设置红绿通道并回放源代码四种颜色；ACK 反映已接受请求。 拒绝负值、超过 100%、NaN 及非正频率；启动时不自动输出。 测试配置 `COMMON`, `OUTPUT`; 未来夹具 `led_levels_and_colour_sequence.json`.

后续实物验收： 观察独立颜色、关闭及多档占空比；记录已核实接线表，可用时测量 PWM。

手册重点： 说明打包颜色字节与占空比、极性、电阻选择及请求/确认/观察状态。

静态发现/待审核： 本次静态阅读未确认其他缺陷；不代表代码正确性认证。

<a id="case-2"></a>

#### 2 — RGB LED 灯 (P3a)

源： 2.RGB-LED灯实验.ipynb · SHA-256 `68c82912a7e2cdbb1686773766b8903b74a9216acac850d436ace523486d939f` · 1 个重复别名

源观察配置： RGBLED 使用 GPIO17/18/27，0.5 s 依次显示红绿蓝黄品红青。

拟定PV： `RED:SET` rw [%]; `RED:ACK` ro [%]; `GREEN:SET` rw [%]; `GREEN:ACK` ro [%]; `BLUE:SET` rw [%]; `BLUE:ACK` ro [%].

接线核实条件： 确认颜色通道次序及公共端；案例 37 使用不同 RGB 配置。

虚拟验收： 回放原色及混色，并核对百分比值。 拒绝错误三元组、通道越界及部分更新；颜色须原子提交。 测试配置 `COMMON`, `OUTPUT`; 未来夹具 `rgb_primary_secondary_atomic.json`.

后续实物验收： 核实接线后观察三个独立通道及六种命名颜色。

手册重点： 包含混色、三通道原子更新及初学者预设。

静态发现/待审核： 本次静态阅读未确认其他缺陷；不代表代码正确性认证。

<a id="case-4"></a>

#### 4 — 继电器 (P4a)

源： 4.继电器实验.ipynb · SHA-256 `a27bd612affa8d31b9b1a4a9632e5120da78d5ec84378c2cb1b5661fcbee83a0` · 1 个重复别名

源观察配置： 源代码用 LED(17) 抽象继电器，初始化关闭，0.5 s 开关交替。

拟定PV： `STATE:SET` wo; `STATE:ACK` ro.

接线核实条件： 确认触发极性、线圈/驱动供电、隔离及 COM/NO/NC；首个实物练习采用隔离低能量负载。

虚拟验收： 使能后切换逻辑状态，验证默认关闭及明确使能。 拒绝非布尔状态及超过本课配置频率的快速切换。 测试配置 `COMMON`, `OUTPUT`; 未来夹具 `relay_startup_stop_and_reconnect.json`.

后续实物验收： 观察两态及停止、重启、失联时触点导通性；仅驱动确认不足。

手册重点： 给出触点图，区分控制电压、被控回路及线圈驱动。

静态发现/待审核： 本次静态阅读未确认其他缺陷；不代表代码正确性认证。

<a id="case-5"></a>

#### 5 — 激光模块输出 (P4a)

源： 5.激光传感器实验.ipynb · SHA-256 `b859ce97226e97e42eea2f3d1a44b31d5a07b40f3fd6384db20ce60f5b67b5cf` · 1 个重复别名

源观察配置： 源代码用 LED(17)，初始化关闭，0.5 s 交替开关；文件名称其为传感器。

拟定PV： `STATE:SET` wo; `STATE:ACK` ro; `ON:MAX_DURATION` rw [s].

接线核实条件： 确认发光模块型号、额定参数、极性与驱动；使能前核实受控演示布置。

虚拟验收： 按最大开启时长限制脉冲，并回到非激活状态。 拒绝超长脉冲、无效时长及未使能的开启。 测试配置 `COMMON`, `OUTPUT`; 未来夹具 `laser_bounded_pulse.json`.

后续实物验收： 完成身份及布置核查后，使用适合目标观察关/开/关及失联/停止行为。

手册重点： 说明源程序控制发光器，不提供实测距离或光束存在回读。

静态发现/待审核： 文件标题为传感器，但程序仅输出控制；准确模块待确认。

<a id="case-9-1"></a>

#### 9-1 — 有源蜂鸣器 (P4a)

源： 9-1.有源蜂鸣器实验.ipynb · SHA-256 `d4d1c08bbc01b7aab55574eb2448407293a6022bce8fc211ccd191b903d15f05` · 1 个重复别名

源观察配置： GPIO17，Buzzer 设置 active_high=False，0.5 s 开关。

拟定PV： `STATE:SET` wo; `STATE:ACK` ro; `BEEP:DURATION` rw [s].

接线核实条件： 确认有源蜂鸣器、低电平触发及驱动电流，区分无源蜂鸣器。

虚拟验收： 单次受限鸣叫及带停顿序列。 拒绝负时长；STOP 中断序列，无需等待全部结束。 测试配置 `COMMON`, `OUTPUT`; 未来夹具 `active_buzzer_sequence.json`.

后续实物验收： 观察激活/非激活极性，以及停止、进程退出、重连后的静音。

手册重点： 说明低电平逻辑、演示最大时长及停止行为。

静态发现/待审核： destroy() 引用未定义 p_G，未关闭 bz。

<a id="case-9-2"></a>

#### 9-2 — 无源音调蜂鸣器 (P4a)

源： 9-2.无源蜂鸣器实验.ipynb · SHA-256 `cbff434240a59e60ed0c6fc23c40d56702f11ca6f5d0678ffaf8f2d93fec85cd` · 1 个重复别名

源观察配置： GPIO17 TonalBuzzer；源音表为 220..880 Hz，节拍以 0.5 s 为倍数，循环从索引 1 开始。

拟定PV： `TONE:FREQUENCY` rw [Hz]; `TONE:DURATION` rw [s]; `PLAY` wo; `PLAYING` ro.

接线核实条件： 核实无源器件、驱动与支持频率；源频率仅为示例，不是器件限值。

虚拟验收： 播放新生成短音序及间隔，保持停止可响应。 拒绝不支持频率/时长及错误音序，校验音符与节拍长度。 测试配置 `COMMON`, `OUTPUT`; 未来夹具 `passive_buzzer_generated_tones.json`.

后续实物验收： 验证少量受限音调与停止后静音，有设备时测量频率。

手册重点： 说明频率、周期和时长，单独记录乐谱数据来源及许可。

静态发现/待审核： 源歌曲从索引 1 开始，跳过首音；资源关闭及音符/节拍长度待复核。

### 数字输入与指示

<a id="case-6"></a>

#### 6 — 轻触按键 (P2)

源： 6.轻触按键实验.ipynb · SHA-256 `2a5d720bd417b49206671777ac7fd9d01904379a94e36ca2748d2931a43e18b6` · 1 个重复别名

源观察配置： 输入 GPIO17，红灯 GPIO18、绿灯 GPIO27；Button 默认上拉需核对依赖及实际模块。

拟定PV： `BUTTON:STATE` ro; `EVENT:COUNT` ro [count]; `DEBOUNCE` rw [s]; `IND:RED:ACK` ro [%]; `IND:GREEN:ACK` ro [%].

接线核实条件： 确认模块电平极性、上下拉、供电及指示灯电阻；独占三个管脚。

虚拟验收： 回放按下/释放及抖动，统计消抖事件并更新指示灯。 注入抖动、窄脉冲及无效电平，说明事件与轮询能力边界。 测试配置 `COMMON`, `EDGE`, `OUTPUT`; 未来夹具 `button_edges_debounce.csv`.

后续实物验收： 多次操作实物输入，记录实际极性、事件计数与指示灯关系。

手册重点： 展示原始/激活/消抖状态与计数，区分暂停采集和关闭指示灯。

静态发现/待审核： 源清理未明确关闭输入对象，仅清理指示灯，需修订。

<a id="case-7"></a>

#### 7 — 倾斜开关 (P3a)

源： 7.倾斜开关实验.ipynb · SHA-256 `3843fac73e8fa73d03aa742010aeedabcedbb66f8f3e2ccdc17b94ae39aa0128` · 1 个重复别名

源观察配置： 输入 GPIO17，红灯 GPIO18、绿灯 GPIO27；Button 默认上拉需核对依赖及实际模块。

拟定PV： `TILT:STATE` ro; `EVENT:COUNT` ro [count]; `DEBOUNCE` rw [s]; `IND:RED:ACK` ro [%]; `IND:GREEN:ACK` ro [%].

接线核实条件： 确认模块电平极性、上下拉、供电及指示灯电阻；独占三个管脚。

虚拟验收： 回放两种稳定姿态及抖动，统计消抖事件并更新指示灯。 注入抖动、窄脉冲及无效电平，说明事件与轮询能力边界。 测试配置 `COMMON`, `EDGE`, `OUTPUT`; 未来夹具 `tilt_edges_debounce.csv`.

后续实物验收： 多次操作实物输入，记录实际极性、事件计数与指示灯关系。

手册重点： 展示原始/激活/消抖状态与计数，区分暂停采集和关闭指示灯。

静态发现/待审核： 源清理未明确关闭输入对象，仅清理指示灯，需修订。

<a id="case-8"></a>

#### 8 — 振动开关 (P3a)

源： 8.振动传感器实验.ipynb · SHA-256 `dcbd3739b2856ce52dd6b7995d1941bc5070db7f542a228f0da3bd86bd371b2b` · 1 个重复别名

源观察配置： 输入 GPIO17，红灯 GPIO18、绿灯 GPIO27；Button 默认上拉需核对依赖及实际模块。

拟定PV： `VIBRATION:STATE` ro; `EVENT:COUNT` ro [count]; `DEBOUNCE` rw [s]; `IND:RED:ACK` ro [%]; `IND:GREEN:ACK` ro [%].

接线核实条件： 确认模块电平极性、上下拉、供电及指示灯电阻；独占三个管脚。

虚拟验收： 回放短脉冲与持续激活，统计消抖事件并更新指示灯。 注入抖动、窄脉冲及无效电平，说明事件与轮询能力边界。 测试配置 `COMMON`, `EDGE`, `OUTPUT`; 未来夹具 `vibration_edges_debounce.csv`.

后续实物验收： 多次操作实物输入，记录实际极性、事件计数与指示灯关系。

手册重点： 展示原始/激活/消抖状态与计数，区分暂停采集和关闭指示灯。

静态发现/待审核： 源清理未明确关闭输入对象，仅清理指示灯，需修订。

<a id="case-10"></a>

#### 10 — 干簧管开关 (P3a)

源： 10.干簧管传感器实验.ipynb · SHA-256 `9945f7e05b834efd92a983746e534894277865e64e254a10d6de2e9d0421d7fc` · 1 个重复别名

源观察配置： 输入 GPIO17，红灯 GPIO18、绿灯 GPIO27；Button 默认上拉需核对依赖及实际模块。

拟定PV： `REED:STATE` ro; `EVENT:COUNT` ro [count]; `DEBOUNCE` rw [s]; `IND:RED:ACK` ro [%]; `IND:GREEN:ACK` ro [%].

接线核实条件： 确认模块电平极性、上下拉、供电及指示灯电阻；独占三个管脚。

虚拟验收： 回放磁体靠近/移开及抖动，统计消抖事件并更新指示灯。 注入抖动、窄脉冲及无效电平，说明事件与轮询能力边界。 测试配置 `COMMON`, `EDGE`, `OUTPUT`; 未来夹具 `reed_edges_debounce.csv`.

后续实物验收： 多次操作实物输入，记录实际极性、事件计数与指示灯关系。

手册重点： 展示原始/激活/消抖状态与计数，区分暂停采集和关闭指示灯。

静态发现/待审核： 源清理未明确关闭输入对象，仅清理指示灯，需修订。

<a id="case-11"></a>

#### 11 — U 型光电开关 (P3a)

源： 11.U 型光电传感器实验.ipynb · SHA-256 `fe3c71e88aa0ffa03519ac70b4e9580bad65fa0274a3b4e6076a79c5ddf8cbef` · 1 个重复别名

源观察配置： 输入 GPIO17，红灯 GPIO18、绿灯 GPIO27；Button 默认上拉需核对依赖及实际模块。

拟定PV： `BLOCKED:STATE` ro; `EVENT:COUNT` ro [count]; `DEBOUNCE` rw [s]; `IND:RED:ACK` ro [%]; `IND:GREEN:ACK` ro [%].

接线核实条件： 确认模块电平极性、上下拉、供电及指示灯电阻；独占三个管脚。

虚拟验收： 回放遮挡/畅通极性，统计消抖事件并更新指示灯。 注入抖动、窄脉冲及无效电平，说明事件与轮询能力边界。 测试配置 `COMMON`, `EDGE`, `OUTPUT`; 未来夹具 `blocked_edges_debounce.csv`.

后续实物验收： 多次操作实物输入，记录实际极性、事件计数与指示灯关系。

手册重点： 展示原始/激活/消抖状态与计数，区分暂停采集和关闭指示灯。

静态发现/待审核： 源清理未明确关闭输入对象，仅清理指示灯，需修订。

<a id="case-23"></a>

#### 23 — 触摸开关 (P3a)

源： 23.触摸开关传感器实验.ipynb · SHA-256 `9fefcd30ceae2cbb938b43807bdf0b4c879826cf4cadb96853daab6c6521f833`

源观察配置： 输入 GPIO17，红灯 GPIO18、绿灯 GPIO27；源设置 pull_up=False。

拟定PV： `TOUCH:STATE` ro; `EVENT:COUNT` ro [count]; `DEBOUNCE` rw [s]; `IND:RED:ACK` ro [%]; `IND:GREEN:ACK` ro [%].

接线核实条件： 确认模块电平极性、上下拉、供电及指示灯电阻；独占三个管脚。

虚拟验收： 回放触摸/释放及启动状态，统计消抖事件并更新指示灯。 注入抖动、窄脉冲及无效电平，说明事件与轮询能力边界。 测试配置 `COMMON`, `EDGE`, `OUTPUT`; 未来夹具 `touch_edges_debounce.csv`.

后续实物验收： 多次操作实物输入，记录实际极性、事件计数与指示灯关系。

手册重点： 展示原始/激活/消抖状态与计数，区分暂停采集和关闭指示灯。

静态发现/待审核： 源清理未明确关闭输入对象，仅清理指示灯，需修订。

<a id="case-28"></a>

#### 28 — 红外避障开关 (P3a)

源： 28.红外避障传感器实验.ipynb · SHA-256 `2560ce2e44212144379d4c7d687f5fdea476ea126453fe219c08cd81c243b48f`

源观察配置： Button17，pull_up=True；源仅激活时休眠1s。

拟定PV： `OBSTACLE` ro; `EVENT:COUNT` ro [count]; `DEBOUNCE` rw [s].

接线核实条件： 确认光阈值、信号极性、供电及目标反射率影响。

虚拟验收： 以受限采样频率回放有/无障碍转换。 持续无遮挡不得忙循环；注入抖动及饱和。 测试配置 `COMMON`, `EDGE`; 未来夹具 `obstacle_state_changes.csv`.

后续实物验收： 观察若干表面及距离，记录比较状态，不声称校准测距。

手册重点： 说明比较器调整及其与测距传感器的区别。

静态发现/待审核： 非激活时无休眠，源可能忙循环，未明确清理输入。

<a id="case-33"></a>

#### 33 — 循迹开关 (P3a)

源： 33.循迹传感器实验.ipynb · SHA-256 `4801a189a1999ba925fb3fa8ef301475073dc1b5948d8c9c745dca16a9a6a0b9`

源观察配置： Button17，pull_up=True，0.2s；源激活标白线、非激活标黑线。

拟定PV： `LINE:STATE` ro; `RAW:STATE` ro; `DEBOUNCE` rw [s].

接线核实条件： 在实际高度及照明下核对白/黑映射，颜色极性并不通用。

虚拟验收： 通过明确极性配置回放白/黑转换。 测试抖动、未知反射率及极性反转。 测试配置 `COMMON`, `EDGE`; 未来夹具 `line_reflectance_states.csv`.

后续实物验收： 观察实际黑/白表面，记录阈值及高度。

手册重点： 说明反射、极性与阈值，避免标为绝对颜色识别。

静态发现/待审核： 本次静态阅读未确认其他缺陷；不代表代码正确性认证。

<a id="case-37"></a>

#### 37 — PIR 热释电运动指示 (P3a)

源： 37.PIR人热释电感应模块实验.ipynb · SHA-256 `2ceb6200e8dba4cfe1f903dd90fc3202a874325d22e00a3501bf6c6b852175d8`

源观察配置： MotionSensor17、RGB18/19/27；激活黄、非激活蓝，循环0.1s。

拟定PV： `MOTION` ro; `EVENT:COUNT` ro [count]; `WARMUP` rw [s]; `RGB:ACK` ro [%].

接线核实条件： 核实PIR供电/逻辑、预热、重触发及灵敏度，RGB管脚与案例2不同。

虚拟验收： 预热后模拟有/无运动，并包含保持/重触发模型。 预热及重触发抖动不能重复计人，模拟输出卡死。 测试配置 `COMMON`, `EDGE`, `OUTPUT`; 未来夹具 `pir_warmup_retrigger.csv`.

后续实物验收： 记录受控运动下预热、检测/复位时序，未触发不等于无人。

手册重点： 说明运动与占用状态区别、预热及可调延迟。

静态发现/待审核： 本次静态阅读未确认其他缺陷；不代表代码正确性认证。

### ADC与模拟输入

<a id="case-12"></a>

#### 12 — ADC 模数转换模块 (P3b)

源： 12.ADC模数转换模块实验.ipynb · SHA-256 `831dc560f28c511f91a8042a02e35d4c0cad3c8c1efecbb4cfbb6e37ad70223f`

源观察配置： MCP3008 通道 0，PWMLED(17)，归一化输入直接映射占空比。

拟定PV： `ADC:RAW` ro [count]; `ADC:NORM` ro [1]; `ADC:VREF` rw [V]; `LED:DUTY:ACK` ro [%].

接线核实条件： 确认模拟模块型号、供电/输出范围、ADC 参考及共享 SPI/片选；组合练习须分配通道，不能同时重复占用通道0。

虚拟验收： 扫描 ADC 两端及中点 拒绝超过 ADC 分辨率范围及无效归一化值。 测试配置 `COMMON`, `ADC`, `OUTPUT`; 未来夹具 `adc_raw_and_faults.csv`.

后续实物验收： 施加已核实参考/中间电压，对比原始码、归一化值和 LED 占空比。

手册重点： 使用实测参考电压换算，勿预设 3.3 V；记录端点码约定。

静态发现/待审核： 本次静态阅读未确认其他缺陷；不代表代码正确性认证。

<a id="case-13"></a>

#### 13 — 雨滴探测 (P3b)

源： 13.雨滴探测传感器实验.ipynb · SHA-256 `d00861f71120faf2b01e1f14fdfa60acd1d4675204c2a385ecb9ef6fea5dffe3`

源观察配置： 数字量 GPIO17，MCP3008 通道 0 映射 0..100，0.2 s 采样。

拟定PV： `ADC:RAW` ro [count]; `ADC:NORM` ro [1]; `ADC:VREF` rw [V]; `RAIN:DIGITAL` ro.

接线核实条件： 确认模拟模块型号、供电/输出范围、ADC 参考及共享 SPI/片选；组合练习须分配通道，不能同时重复占用通道0。

虚拟验收： 干湿趋势及数字阈值 拒绝 NaN，并标记模拟/数字不一致。 测试配置 `COMMON`, `ADC`; 未来夹具 `rain_raw_and_faults.csv`.

后续实物验收： 观察可重复干湿变化及比较器设定，不将百分比标为校准降雨量。

手册重点： 包含电极腐蚀/清洁、原始缩放及比较器调整。

静态发现/待审核： 本次静态阅读未确认其他缺陷；不代表代码正确性认证。

<a id="case-14"></a>

#### 14 — PS2 操纵杆 (P3b)

源： 14.PS2操纵杆实验.ipynb · SHA-256 `5708b1c26e51a5f607c543e5f84813718a233937cf449b6354eea4866dea5be7`

源观察配置： MCP3008 通道 0/1/2；归一化乘 1024 后按 0..1023 映射至 0..255，阈值 30/225、中心约 125。

拟定PV： `X:RAW` ro [count]; `Y:RAW` ro [count]; `Z:RAW` ro [count]; `DIRECTION` ro; `DEADBAND` rw [count].

接线核实条件： 确认模拟模块型号、供电/输出范围、ADC 参考及共享 SPI/片选；组合练习须分配通道，不能同时重复占用通道0。

虚拟验收： 中心、四向/斜向及按下 测试满量程舍入、死区边界及方向优先级。 测试配置 `COMMON`, `ADC`; 未来夹具 `joystick_raw_and_faults.csv`.

后续实物验收： 记录实际通道、轴向、符号、按键映射及中性死区。

手册重点： 先说明模拟按键通道、校准和独立轴，再说明方向解码。

静态发现/待审核： 乘 1024 再按 1023 映射可能越界，需核对轴标签、按键逻辑及分支优先级。

<a id="case-15"></a>

#### 15 — 电位器 (P3b)

源： 15.电位器传感器实验.ipynb · SHA-256 `f1c3b3e3209c4ebca46ddffcbb22ba3ad4b2904aade8406ba4ad54164dbe6b01`

源观察配置： MCP3008 通道 0，打印归一化值乘 1000，GPIO17 PWMLED，0.5 s。

拟定PV： `ADC:RAW` ro [count]; `ADC:NORM` ro [1]; `ADC:VREF` rw [V]; `LED:DUTY:ACK` ro [%].

接线核实条件： 确认模拟模块型号、供电/输出范围、ADC 参考及共享 SPI/片选；组合练习须分配通道，不能同时重复占用通道0。

虚拟验收： 单调旋转及 LED 占空比 注入滑动端断开、两端极值及无效参考电压。 测试配置 `COMMON`, `ADC`, `OUTPUT`; 未来夹具 `pot_raw_and_faults.csv`.

后续实物验收： 测量端点及中间电压，观察单调性。

手册重点： 绘出电位器三端、滑动端及参考供电。

静态发现/待审核： 本次静态阅读未确认其他缺陷；不代表代码正确性认证。

<a id="case-16"></a>

#### 16 — 模拟霍尔传感器 (P3b)

源： 16.模拟霍尔传感器实验.ipynb · SHA-256 `e6075d2aa755c5054864b1ca34bf26dc53dd8046c2b7dbcd92ef2c3c862cdf31`

源观察配置： MCP3008 通道 0，缩放 0..255；源中性判断为 129..137，另用 <128 或 >138 判态。

拟定PV： `ADC:RAW` ro [count]; `ADC:NORM` ro [1]; `ADC:VREF` rw [V]; `POLE:RELATIVE` ro; `HYSTERESIS` rw [count].

接线核实条件： 确认模拟模块型号、供电/输出范围、ADC 参考及共享 SPI/片选；组合练习须分配通道，不能同时重复占用通道0。

虚拟验收： 无磁及相反磁体姿态 测试 127、128、129、137、138、139 及迟滞。 测试配置 `COMMON`, `ADC`; 未来夹具 `hall_raw_and_faults.csv`.

后续实物验收： 使用标定磁体姿态观察极性，未校准前标注相对量。

手册重点： 说明中点偏移、迟滞及原始码为何不是磁场单位。

静态发现/待审核： 恰为128/138时 makerobo_tmp 可未赋值；destroy() 未定义，磁极注释/标签不一致。

<a id="case-17"></a>

#### 17 — 模拟温度/热敏电阻 (P3b)

源： 17.模拟温度传感器实验.ipynb · SHA-256 `32980aca4ac0e8014260a337f2eae5ba3b0f5ca4f73e4acdc06c0a9b543e05a9`

源观察配置： MCP3008 通道 0 加 DO17；源假设 3.3 V、10 kΩ、beta3950、参考 25℃，0.2 s。

拟定PV： `ADC:RAW` ro [count]; `ADC:NORM` ro [1]; `ADC:VREF` rw [V]; `THERMISTOR:DIGITAL` ro; `TEMP` ro [degC]; `THERMISTOR:BETA` rw [K]; `THERMISTOR:R0` rw [ohm]; `THERMISTOR:T0` rw [degC].

接线核实条件： 确认模拟模块型号、供电/输出范围、ADC 参考及共享 SPI/片选；组合练习须分配通道，不能同时重复占用通道0。

虚拟验收： 已知分压电阻对应温度 对 ADC0/1、无效 beta、缺少校准进行对数/除法前校验。 测试配置 `COMMON`, `ADC`; 未来夹具 `thermistor_raw_and_faults.csv`.

后续实物验收： 在若干稳定条件下与参考温度计对比，使用事先批准容差。

手册重点： 展示分压方向、方程、常数及不确定度，比较器单独说明。

静态发现/待审核： ADC 端点会导致除法/对数奇点，源常数及分压方向需实物核对。

<a id="case-18"></a>

#### 18 — 声音传感器 (P3b)

源： 18.声音传感器模块实验.ipynb · SHA-256 `5f73e49e3591c53be1428411de4fdb2e177cea738af81ec900dea5684d2cfd44`

源观察配置： MCP3008 通道 0 缩放至 0..255；源对非零且 <100 的采样计数，仅在非零时休眠。

拟定PV： `ADC:RAW` ro [count]; `ADC:NORM` ro [1]; `ADC:VREF` rw [V]; `EVENT:COUNT` ro [count]; `THRESHOLD` rw [count].

接线核实条件： 确认模拟模块型号、供电/输出范围、ADC 参考及共享 SPI/片选；组合练习须分配通道，不能同时重复占用通道0。

虚拟验收： 基线、脉冲及持续信号 测试零输入采样频率限制及阈值穿越，防止每采样重复计事件。 测试配置 `COMMON`, `ADC`; 未来夹具 `sound_raw_and_faults.csv`.

后续实物验收： 对可重复声音观察响应，不声称校准 dB。

手册重点： 区分模拟包络/幅值、事件计数和声压。

静态发现/待审核： 低于阈值按采样计数而非事件边沿；零输入不休眠，注释80与代码100阈值不一致。

<a id="case-19"></a>

#### 19 — 光敏传感器 (P3b)

源： 19.光敏传感器实验.ipynb · SHA-256 `e6ecb553063fcab35b3073db08233ac0980b2556bf42af483f52a076b6bbda8a`

源观察配置： MCP3008 通道 0 映射 0..255，0.2 s。

拟定PV： `ADC:RAW` ro [count]; `ADC:NORM` ro [1]; `ADC:VREF` rw [V].

接线核实条件： 确认模拟模块型号、供电/输出范围、ADC 参考及共享 SPI/片选；组合练习须分配通道，不能同时重复占用通道0。

虚拟验收： 遮光到照明趋势 测试饱和及分压极性相反情况。 测试配置 `COMMON`, `ADC`; 未来夹具 `light_raw_and_faults.csv`.

后续实物验收： 观察暗/环境/亮条件的原始响应，标为 lux 前另行校准。

手册重点： 说明分压极性和原始/校准单位。

静态发现/待审核： 本次静态阅读未确认其他缺陷；不代表代码正确性认证。

<a id="case-20"></a>

#### 20 — 火焰检测教学输入 (P3b)

源： 20.火焰报警实验.ipynb · SHA-256 `137043e8544bbfeb7381da0f020ef9ace3c7c881ab36390443f7734bd4eba34c`

源观察配置： DO17 加 MCP3008 通道 0 缩放至 0..255，循环 0.2 s。

拟定PV： `ADC:RAW` ro [count]; `ADC:NORM` ro [1]; `ADC:VREF` rw [V]; `FLAME:DIGITAL` ro.

接线核实条件： 确认模拟模块型号、供电/输出范围、ADC 参考及共享 SPI/片选；组合练习须分配通道，不能同时重复占用通道0。

虚拟验收： 模拟趋势及比较事件 检测不一致、饱和及重复状态日志。 测试配置 `COMMON`, `ADC`; 未来夹具 `flame_raw_and_faults.csv`.

后续实物验收： 使用合适受控光刺激记录原始/比较器响应，不作为安全系统验收。

手册重点： 说明光谱响应、阈值及仅教学的警报文案。

静态发现/待审核： 写入 status 而非 makerobo_status，前次状态未正确更新。

<a id="case-21"></a>

#### 21 — 烟雾/气体模块教学输入 (P3b)

源： 21.烟雾传感器检测.ipynb · SHA-256 `e37d2c6ed16a6446f9c889e660b3f8334a1670526eb0c4f2ed22db1fea5a7623`

源观察配置： DO17、MCP3008 通道 0、低电平蜂鸣器18，源每0.2s切换蜂鸣器。

拟定PV： `ADC:RAW` ro [count]; `ADC:NORM` ro [1]; `ADC:VREF` rw [V]; `GAS:DIGITAL` ro; `BUZZER:MUTE` wo; `BUZZER:ACK` ro.

接线核实条件： 确认模拟模块型号、供电/输出范围、ADC 参考及共享 SPI/片选；组合练习须分配通道，不能同时重复占用通道0。

虚拟验收： 基线、越阈值及受限蜂鸣器 测试预热/无效读数、传感器缺失和停止静音。 测试配置 `COMMON`, `ADC`, `OUTPUT`; 未来夹具 `gas_raw_and_faults.csv`.

后续实物验收： 确认模块/加热器供电及预热，以受控方法观察响应，不声称气体浓度或安全认证。

手册重点： 记录加热器电流、原始信号、比较器、预热及蜂鸣器静音。

静态发现/待审核： 本次静态阅读未确认其他缺陷；不代表代码正确性认证。

### 解码输入

<a id="case-22"></a>

#### 22 — 红外遥控解码及 RGB (P3c)

源： 22.红外遥控器控制.ipynb · SHA-256 `cfe2eed4bd9a9a8cb7258c447abfe9848dcc64e002dac1c06f8da4428a30f4e9`

源观察配置： pylirc 配置 /etc/lirc/conf，接收端管脚未写明；RGB18/19/20，反向映射100/20/0。

拟定PV： `KEY` ro; `REPEAT:COUNT` ro [count]; `KEY:MAP:LOAD` wo; `RGB:ACK` ro [%].

接线核实条件： 确认接收器型号/管脚/接口与键映射，核对 RGB 极性，勿直接导入主机 /etc 路径。

虚拟验收： 回放已知按键及重复帧，按配置动作更新对应通道。 未知/截断按键及长按重复不能触发无界动作。 测试配置 `COMMON`, `FRAME`, `OUTPUT`; 未来夹具 `ir_keys_repeats.jsonl`.

后续实物验收： 采集实际遥控码，验证长按行为及观察到的指示灯响应。

手册重点： 包含接收器接线、码采集/映射工作流及输出极性。

静态发现/待审核： 笔记本未提供完整 LIRC 外部配置及接收端管脚。

<a id="case-26"></a>

#### 26 — 旋转编码器 (P3c)

源： 26.旋转编码器实验.ipynb · SHA-256 `348eb13965cf9d423cdc2e3320ea811852ee8f4cd6eb08eca96df9388785951e`

源观察配置： A17/B18、按键27；源0.1s轮询，累加 encoder.steps 后清零，按键复位。

拟定PV： `COUNT` ro [count]; `DIRECTION` ro; `BUTTON` ro; `COUNT:RESET` wo.

接线核实条件： 确认A/B/SW极性、上拉及每卡位步数，独占管脚；勿假设默认 max_steps 无上限。

虚拟验收： 回放正反正交序列及复位，避免丢计数。 测试非法跳变、抖动、复位竞争及快于轮询的突发。 测试配置 `COMMON`; 未来夹具 `encoder_quadrature_edges.csv`.

后续实物验收： 手动计相等正反卡位并复位，记录符号及卡位比。

手册重点： 说明正交解码、计数边界、事件时序及复位语义。

静态发现/待审核： 本次静态阅读未确认其他缺陷；不代表代码正确性认证。

<a id="case-34"></a>

#### 34 — UART RFID 读卡器 (P3c)

源： 34.RFID 射频卡模块实验.ipynb · SHA-256 `10c7e6167bf9c7562f1b0561beb6a4ed22bf3ee4a59fb0e0547a4ed9e8d4768e`

源观察配置： /dev/ttyAMA0、2400波特8N1、超时1s；ENABLE17低有效，12字节帧为LF+10字符+CR。

拟定PV： `CARD:ID` ro; `FRAME:VALID` ro; `READ:COUNT` ro [count]; `READER:ENABLE` wo; `READER:ENABLE:ACK` ro.

接线核实条件： 确认读卡器型号/协议及TTL或RS232电平，核对Pi4 UART映射与串口控制台占用，不能仅依赖Pi5注释。

虚拟验收： 跨任意分片边界接收有效卡帧，按规则处理重复。 分片/粘连/非ASCII/错分隔及串口超时不得接受错误ID。 测试配置 `COMMON`, `FRAME`, `OUTPUT`; 未来夹具 `rfid_2400_8n1_byte_chunks.jsonl`.

后续实物验收： 读取已购已知卡片，记录ID/协议，测试禁用及实际串口断连/重连。

手册重点： 展示RX/TX方向、使能极性、帧格式及身份数据隐私处理。

静态发现/待审核： except Exception 未绑定e却打印e，无可靠finally清理，将串口短读当完整帧。

### 距离

<a id="case-24"></a>

#### 24 — 超声波测距 (P3c)

源： 24.超声波传感器距离检测.ipynb · SHA-256 `69b4ab680c845bc18a644e6beeceb80931c0257d7af7c53ad6d486073c85e064`

源观察配置： echo17、trigger18、最大距离3m、阈值0.2m，输出cm，间隔0.3s。

拟定PV： `DISTANCE` ro [m]; `ECHO:TIME` ro [s]; `RANGE:MAX` rw [m]; `NEAR:THRESHOLD` rw [m].

接线核实条件： 核对传感器型号及回波电压兼容性/电平转换；计时采集在 Pi/设备端完成。

虚拟验收： 模拟若干距离及近距阈值，并验证单位换算。 无回波、回波卡死、越界及超时不得成为有效零距离。 测试配置 `COMMON`; 未来夹具 `ultrasonic_echo_timing.csv`.

后续实物验收： 在批准可用范围内对比多个实测目标距离，包含无目标及停止采集。

手册重点： 给出往返计时方程及环境假设；源3m不是已验证量程。

静态发现/待审核： 本次静态阅读未确认其他缺陷；不代表代码正确性认证。

<a id="case-39"></a>

#### 39 — VL53L0X ToF 测距 (P3d)

源： 39.VL53L0X ToF激光雷达距离传感器实验.ipynb · SHA-256 `52df51020c182e800edd6f2ee59a5dc8d9da7b2091c67e7ef5ad91ec8ebd8b56`

源观察配置： busio.I2C(board.SCL,board.SDA)，库默认地址未明确，1s输出mm。

拟定PV： `DISTANCE` ro [mm]; `RANGE:STATUS` ro; `TIMING:BUDGET` rw [ms].

接线核实条件： 核对模块、总线电压、库默认地址、XSHUT/改址支持及光学目标限制。

虚拟验收： 已知距离序列，时序预算与状态明确。 越量程、弱信号、状态错误及总线丢失不得保留新鲜有效距离。 测试配置 `COMMON`, `I2C`; 未来夹具 `vl53l0x_range_status.csv`.

后续实物验收： 对适合目标在实测距离上比较，记录环境/目标条件及状态。

手册重点： 说明mm/m单位、时序预算及有效性，不承诺固定可靠最大距离。

静态发现/待审核： 本次静态阅读未确认其他缺陷；不代表代码正确性认证。

### 环境与惯性

<a id="case-25"></a>

#### 25 — DS18B20 温度 (P3c)

源： 25.DS18B20温度传感器实验.ipynb · SHA-256 `68da5b5ade0ad91207c29849b029e3b30f696b6ca6e20d0a6fc02fa1a7cc4248`

源观察配置： 导入即 modprobe w1-gpio/w1-therm；扫描 /sys/bus/w1/devices，采用最后非主设备 ID，t/1000。

拟定PV： `TEMP` ro [degC]; `SENSOR:ID` ro; `CRC:OK` ro.

接线核实条件： 确认传感器类型、寄生/外供电拓扑、上拉及明确指定唯一 ID；笔记本未给出 overlay 管脚。

虚拟验收： 解析正温、负温及有效0℃文件并检查 CRC 元数据。 缺失/短文件、CRC失败、不可解析载荷须为无效，不能变为有效0℃。 测试配置 `COMMON`, `ONEWIRE`; 未来夹具 `w1_slave_valid_crc_bad_missing.txt`.

后续实物验收： 核实选定 ID，以参考仪表比较稳定温度，验证同一设备重连。

手册重点： 将 overlay 设置作为明确安装步骤，记录 CRC、唯一身份及转换周期。

静态发现/待审核： 导入改变内核状态；忽略CRC；解析错误返回0；任意设备选择、重复读取且循环无休眠。

<a id="case-27"></a>

#### 27 — DHT11 温湿度 (P3c)

源： 27.湿度传感器检测实验.ipynb · SHA-256 `aef3bab5dd1fc25394c06f0a5c797e2ffb8bbcb55581dd92871c279abb37b672`

源观察配置： adafruit_dht.DHT11(board.D17)，间隔2s，RuntimeError重试。

拟定PV： `TEMP` ro [degC]; `HUMIDITY` ro [%RH]; `READ:FAILURES` ro [count].

接线核实条件： 核实DHT11身份、供电/逻辑、上拉及准确Pi/系统上的库计时支持。

虚拟验收： 有效温湿度采样及短暂错误后的重试恢复。 校验/计时错误、不可能湿度及过快采样须维持无效质量。 测试配置 `COMMON`; 未来夹具 `dht11_success_runtime_error.jsonl`.

后续实物验收： 在稳定环境以数据手册容差与参考仪表对比，观察断连恢复。

手册重点： 说明最小采样间隔、重试次数及样本有效性。

静态发现/待审核： 异常分支用未定义 dhtDevice，而非 makerobo_dhtDevice；缺少关闭清理。

<a id="case-30"></a>

#### 30 — BMP280 气压/温度 (P3d)

源： 30.BMP280气压传感器实验.ipynb · SHA-256 `445c62172c316e03faa8b25ef67d6b1b3c7717ee0739be717718189e15983e7e`

源观察配置： board.I2C()，明确0x76；海平面参考1013.25hPa，2s采样。

拟定PV： `TEMP` ro [degC]; `PRESSURE` ro [hPa]; `ALTITUDE:DERIVED` ro [m]; `SEA_LEVEL_PRESSURE` rw [hPa].

接线核实条件： 核实是BMP280而非BME280、地址脚、总线电压及气压孔状态。

虚拟验收： 压力变化时重算高度，并支持配置参考气压。 无效压力/参考、NACK及陈旧采样使派生高度无效。 测试配置 `COMMON`, `I2C`; 未来夹具 `bmp280_pressure_reference.csv`.

后续实物验收： 稳定条件下以合适参考对比气压/温度，高度仍标为派生量。

手册重点： 说明hPa换算、参考气压及高度推算假设。

静态发现/待审核： 本次静态阅读未确认其他缺陷；不代表代码正确性认证。

<a id="case-31"></a>

#### 31 — MPU6050 加速度/陀螺仪 (P3d)

源： 31.MPU6050陀螺仪加速度传感器实验.ipynb · SHA-256 `8637c6e982312f561b4762a90c43a1bc8ab525561ebb7eaa99cca5cbdc9eea55`

源观察配置： mpu6050(0x68)，加速度/角速度/温度，0.5s；单位由依赖库决定。

拟定PV： `ACCEL:X` ro [m/s^2]; `ACCEL:Y` ro [m/s^2]; `ACCEL:Z` ro [m/s^2]; `GYRO:X` ro [deg/s]; `GYRO:Y` ro [deg/s]; `GYRO:Z` ro [deg/s]; `TEMP` ro [degC].

接线核实条件： 核实地址、轴向、满量程及依赖库单位换算，组合前解决与DS1307的0x68冲突。

虚拟验收： 静态重力向量及受控角速度序列，单位明确。 测试轴互换/符号、饱和、缺样及总线错误。 测试配置 `COMMON`, `I2C`; 未来夹具 `mpu6050_axes_stationary_rotation.csv`.

后续实物验收： 以标记姿态观察重力响应，并核对受控旋转方向，另行校准偏置。

手册重点： 包含板体/世界坐标轴、库单位检查、偏置及量程，不声称积分位置精度。

静态发现/待审核： 笔记本未锁定准确库版本、满量程及单位配置。

已知冲突：案例31与32均明确使用0x68。组合连接前须选择独立总线、已验证改址或复用器。

### 时钟

<a id="case-32"></a>

#### 32 — DS1307 实时时钟 (P3d)

源： 32.DS1307实时时钟模块实验.ipynb · SHA-256 `91d4d9d15f2145ff45eaf89b2a74e5c5a89a320febae4adc52a3416c82ce56de`

源观察配置： SDL_DS1307 总线1、地址0x68；顶层执行 write_now()，每10s读取。

拟定PV： `RTC:UTC` ro; `RTC:OFFSET` ro [s]; `RTC:SET:UTC` rw; `RTC:APPLY` wo; `RTC:SET:ACK` ro.

接线核实条件： 核实后备电池/模块、上拉电压及时间制，解决MPU6050的0x68冲突。

虚拟验收： 只读启动；明确暂存/应用UTC设置，再核对回读。 测试非法日期/BCD、时钟停止、失电模型及时间偏移错误，重启不能自动校时。 测试配置 `COMMON`, `I2C`, `OUTPUT`; 未来夹具 `rtc_rollover_bcd_invalid.json`.

后续实物验收： 记录参考时间、进位、明确校时、漂移区间及断电保持。

手册重点： 说明UTC/本地显示、明确写操作、回读及后备行为。

静态发现/待审核： 导入即无条件写RTC，本地时间写/显示与utcnow计时混用，调用私有方法。

已知冲突：案例31与32均明确使用0x68。组合连接前须选择独立总线、已验证改址或复用器。

### 显示

<a id="case-29"></a>

#### 29 — I²C LCD1602液晶 (P3d)

源： 29.I2C LCD1602液晶显示实验.ipynb · SHA-256 `953d14dda6118bcccc32b329918301a1dae40e0d8cbc3342a9f85223066eba02`

源观察配置： LCD1602助手使用SMBus1、地址0x27、背光1、16字符行，源0.8s滚动。

拟定PV： `TEXT:ROW1` rw; `TEXT:ROW2` rw; `CLEAR` wo; `TEXT:ACK` ro; `SCROLL:PERIOD` rw [s].

接线核实条件： 核实背包芯片/地址/电压、上拉电源、对比度及字符ROM，不预设支持汉字。

虚拟验收： 写两行、清屏，并按明确填充规则滚动确定文本。 测试超长/不支持字符、NACK及总线恢复，明确拒绝/截断策略。 测试配置 `COMMON`, `I2C`, `DISPLAY`, `OUTPUT`; 未来夹具 `lcd_rows_ascii_and_errors.json`.

后续实物验收： 操作员观察文字/背光及清屏，I²C确认不等于屏幕文字可见。

手册重点： 给出行列边界、字符编码及实物观察栏。

静态发现/待审核： 本次静态阅读未确认其他缺陷；不代表代码正确性认证。

<a id="case-40"></a>

#### 40 — 双 HT16K33 16×8 点阵背包 (P3d)

源： 40.16X16点阵模块显示实验.ipynb · SHA-256 `e0eb7678497158cb3acad503cfc30a18125d15f2fe444e865c8d9ff443052285`

源观察配置： 两个MatrixBackpack16x8，首个地址为库默认、第二0x71；源引用未定义display，0.5s移位，依赖本地图像。

拟定PV： `FRAME:SET` rw [bit]; `BRIGHTNESS` rw [%]; `BLINK:RATE` rw [Hz]; `CLEAR` wo; `FRAME:ACK` ro.

接线核实条件： 核实双板几何/朝向、两个地址、电压及电流，确认图像资源/许可及实际16×16拼接方式。

虚拟验收： 生成测试图案，覆盖两半屏、受控移位、亮度及清屏。 测试错误帧尺寸、资源缺失、单板NACK及无效亮度/闪烁。 测试配置 `COMMON`, `I2C`, `DISPLAY`, `OUTPUT`; 未来夹具 `matrix_generated_checkerboard_and_rows.json`.

后续实物验收： 观察行列方向、两块屏、亮度及清屏，保存实物照片作为观察证据。

手册重点： 提供可编辑像素图、生成图案、资源清单及视觉验收单。

静态发现/待审核： display变量未定义，说明文字无关，标题16×16与双16×8需核对拼接，依赖外部图像。

### 光学教学传感器

<a id="case-38"></a>

#### 38 — MAX30102 光电脉搏教学传感器 (P3e)

源： 38.MAX30120脉搏血氧及心率传感器实验.ipynb · SHA-256 `3aec8647580c706d83720672a6e0c12e8b24375ee2d801490fa758a57d62b4c1`

源观察配置： 标题MAX30120而助手为MAX30102，总线1地址0x57；运行15s、100样本窗；算法假设25Hz，器件配置100Hz/平均4。

拟定PV： `PPG:RED` ro [count]; `PPG:IR` ro [count]; `HEART_RATE:DEMO` ro [beat/min]; `SPO2:DEMO` ro [%]; `HR:VALID` ro; `SPO2:VALID` ro; `RUN:DURATION` rw [s]; `ACQ:STOP` wo.

接线核实条件： 确定准确芯片型号、电源/逻辑及采样率/平均对应关系，LED寄存器限值需按型号批准。

虚拟验收： 用已知周期合成PPG，保留原始数组及每个教学派生指标有效性。 测试无手指、饱和、短窗、算法无效标志、FIFO溢出及线程异常，关闭须完成join或报告失败。 测试配置 `COMMON`, `I2C`; 未来夹具 `synthetic_ppg_25hz_valid_invalid.csv`.

后续实物验收： 核实身份及原始光学响应，仅比较教学波形重复性，不做医疗精度验收。

手册重点： 说明采样时钟/窗口、两个有效标志、原始/派生输出及教学范围。

静态发现/待审核： MAX30120/MAX30102命名不一致；助手打印SpO2但未使用valid_spo2，线程异常及join超时未可靠上报。

### 运动

<a id="case-35"></a>

#### 35 — 直流电机/风扇 (P4b)

源： 35.直流电机风扇模块实验.ipynb · SHA-256 `6bcdb927ff698a45f8435856886a69e1a15c218ff4421ef080e4e40201497dd7`

源观察配置： Motor 正向17/反向18/使能19，正转/停/反转/停各5s。

拟定PV： `SPEED:SET` rw [%]; `SPEED:ACK` ro [%]; `DIRECTION` ro; `RAMP:TIME` rw [s].

接线核实条件： 核对驱动拓扑、电机/电源额定值、共地、保护、使能极性及换向行为，GPIO不可直接驱动电机。

虚拟验收： 受限斜坡、停止及带明确死区的换向。 拒绝速度越界、方向冲突及重连自动使能；堵转模型须明确。 测试配置 `COMMON`, `MOTION`, `OUTPUT`; 未来夹具 `fan_speed_ramp_reversal_stop.json`.

后续实物验收： 观察旋转方向及停止，按批准方式测量供电/电流；RPM须增加测速器，不能用命令回显。

手册重点： 展示功率/逻辑分离、换向互锁、输出斜坡及无测速反馈事实。

静态发现/待审核： 本次静态阅读未确认其他缺陷；不代表代码正确性认证。

<a id="case-36"></a>

#### 36 — 减速步进电机 (P4b)

源： 36.步进电机驱动模块实验.ipynb · SHA-256 `fa371c96b34aaef80aba6d70a16d2b4def9e61e362efac107baf4b0f3c8d8ec3`

源观察配置： 管脚17/18/19/20；源300rpm、32内部步×64减速=2048请求步，助手step()为阻塞。

拟定PV： `SPEED:SET` rw [rpm]; `MOVE:STEPS` rw [step]; `MOVE:START` wo; `STEPS:COMMANDED` ro [step]; `BUSY` ro.

接线核实条件： 核对电机/驱动、线圈次序、减速比及可行步频，单独定义停止保持/断电策略；只有真实限位/原点装置才能加入相应验收。

虚拟验收： 有限正反步进，支持有界取消并记录命令步数。 测试零/负/过高速度、过长移动、移动中停止及模型失步，不把命令步数推断为实际位置。 测试配置 `COMMON`, `MOTION`, `OUTPUT`; 未来夹具 `stepper_moves_cancel_missed_steps.json`.

后续实物验收： 观察已知有限移动/方向及停止延迟，独立核实减速比；实测位置需编码器/参考。

手册重点： 说明请求与实际步数、减速比近似、有界移动及线圈策略。

静态发现/待审核： 无限重复移动、无电机清理、助手阻塞且不可取消；方向符号及300rpm待核实。

### 综合案例

<a id="case-41"></a>

#### 41 — 综合温度教学系统 (P4c)

源： 41.综合案例-智能温度测量系统.ipynb · SHA-256 `c72c5083937f30a9b13bef45aac8134477f817ffc1c9e933475fc11bc700f459`

源观察配置： DS18B20搜索ID、ADC0/1/2摇杆、RGB17/18/19、低电平蜂鸣器20；低29℃/高31℃，源接受-20..100℃。

拟定PV： `TEMP` ro [degC]; `TEMP:LOW` rw [degC]; `TEMP:HIGH` rw [degC]; `BAND:STATE` ro; `JOYSTICK:STATE` ro; `RGB:ACK` ro [%]; `BUZZER:ACK` ro; `BUZZER:MUTE` wo.

接线核实条件： 建立独立组合管脚/总线分配、明确传感器ID及电源预算，检查ADC片选与1-wire GPIO是否冲突RGB/蜂鸣器。

虚拟验收： 低于/处于/高于温区，LOW<HIGH原子编辑、摇杆修改及可响应静音/停止。 测试阈值颠倒/相等、无效/陈旧温度、摇杆长按、设备缺失及蜂鸣中停止。 测试配置 `COMMON`, `ADC`, `ONEWIRE`, `OUTPUT`; 未来夹具 `integrated_temp_bands_joystick_faults.jsonl`.

后续实物验收： 先逐件验收，再核对组合供电/接线，以参考温度观察全部温区及故障指示。

手册重点： 给出状态图、阈值事务、故障与温区区别、独立静音及组合接线。

静态发现/待审核： Pressed/pressed大小写使退出不可达；阈值分支检查与修改对象不一致；无效1000哨兵且忽略CRC；阻塞蜂鸣延迟控制，无蜂鸣器清理。

## 实现前剩余缺口

准确已购BOM及板卡修订、案例3、源/依赖许可、六个助手模块完整审核、替代示例差异、驱动有界计时、按型号工作限值、准确管脚/电压图、实物批准容差。配套项目计划将安排这些关卡。
