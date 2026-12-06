# 套件、线缆与第一次实物连接

版本 2026-10-25.2 · 2026 年 10 月 25 日 · 项目私有手册。

先按照[从零开始安装手册](GETTING_STARTED_ZH.md)保存一次模拟实验结果。该实验只需要电脑和项目 Python 环境，**不需要任何套件线缆**。本手册随后帮助准备独立实物工作台。目前 EPICS 程序使用合成模型，**没有经过调试验收的套件硬件后端**；其启动、使能、应用和 STOP 控件不能控制下面的电路。

## 1. 确认工作台上实际有哪些设备

拍摄每块板卡的正反面、端子标记和电源标签。为物件编号，例如 CTRL-01、LED-01、PSU-01；记录型号、修订、序列号、接口、供电范围和逻辑电平。文件夹名称、模拟 PASS 或笔记本中的导入语句不能证明实物身份。

资料目录名为 `树莓派5 传感器入门套件客户资料 2024-4-11`。其中供应商文件 `1.学前先看/发货清单/树莓派5 学习套件清单.pdf` 共三页，列出可选套餐，不能证明用户已收到全部物件：

| 供应商套餐 | 与连接有关的清单内容 |
| --- | --- |
| A 基础套餐 | 树莓派 5，4/8 GB 可选；散热器；IO 扩展板；32 GB TF 卡与 USB 2.0 读卡器；5.1 V 5 A PD 电源；底板；中、小面包板；定制短 40 针排线一条；面包板线一套；五金与纸质教程 |
| B，在 A 上增加 | LED、开关、蜂鸣器、ADC、模拟/数字传感器；RFID 读卡器；直流电机/风扇及驱动；步进电机及驱动；40 针公对母线一套 |
| C，在 B 上增加 | I2C LCD1602、BMP280、MPU6050、DS1307、光学脉搏传感器、ToF 和 16×16 点阵；提取文本中 DS1307 数量不清楚，须查原页 |
| D，在 C 上增加 | 7 英寸显示屏一块和树莓派 5 micro-HDMI 线一条 |
| F，在 D 上增加 | 云台、摄像头、30 cm FPC 一条、PCA9685 舵机驱动与安装物件 |
| E，独立视觉套餐 | 树莓派 5、电源/存储/底板、云台/摄像头/PCA9685、面包板、40 针排线、面包板线、公对母线和 30 cm FPC |

实际收到的型号、模块端子顺序、电阻值、线缆类型及数量均**尚未核实**。发货清单不是电路图。案例 40 源目录描述两个 HT16K33 16×8 背板，应先与供应商的 16×16 点阵描述核对再采购或连接。案例 38 的标题写 MAX30120，助手代码使用 MAX30102。已清点的原始笔记本没有案例 3。

## 2. 为一个工作台准备线缆与小元件

下列数量是**建议工作台配置**，不代表已下单或已随套件提供。只选择与实物照片一致的控制器路线，不必购买所有替代路线。

| 物件 / 数量 | 接口或选择规则 | 用途 |
| --- | --- | --- |
| 电脑一台 | 现有 Mac 足以模拟 | 学习、文件和报告 |
| 已识别控制器一块 | Pi、Arduino、BeagleBone 分别为独立路线 | 初次实验不要把控制器互相接线 |
| 控制器电源一个 | Pi 4：合适的 USB-C 5 V/3 A 等级电源；Pi 5：推荐支持 5 V/5 A 的 27 W USB-C 电源 | 板卡供电；核查电源及外设的完整功率预算 |
| 以太网跳线一条 | RJ45 对 RJ45，合适的 Cat5e 或以上；经交换机时再增加一条 | 可选隔离工作台网络；此处不提供外部 IOC 地址 |
| 显示线零或一条 | Pi 4/5 的 micro-HDMI 接显示屏相应输入，常见为 HDMI；无头方式可不使用 | 视频；Pi 的 USB-C 电源口不是显示器接口 |
| 键盘、鼠标各零或一个 | 板卡支持的 USB；已准备好的无头路线可省略 | Pi 本地配置 |
| microSD 卡与读卡器各一个 | 存储卡匹配系统映像，读卡器匹配电脑 USB-A/C | 系统存储；烧录会覆盖选定卡，须先保存其原数据 |
| 母对公跳线八条可用、两条备用 | 2.54 mm 母端接 Pi 排针，公端接面包板 | 下文 LED/按钮参考的八条电气路径；使用短线 |
| 公对公跳线约十条 | 适合面包板的实心插针 | 局部连线与后续简单电路 |
| 母对母跳线约六条 | 仅连接已识别模块的公排针 | 后续模块与控制器连接 |
| 面包板一块、LED 两只、常开按钮一只 | 分立双脚小电流可见光 LED 与裸常开开关 | 参考练习；三/四针 LED 模块是另一种电路 |
| 1 kΩ 电阻三只、备用两只 | 确认标称值，例如 ¼ W 元件；断开时测量 | 每只 LED 各一个，按钮信号串联一个 |
| 数字万用表一个、标签一套 | 具备直流电压、电阻、通断功能及合适表笔 | 测量与标记；通电电路不得使用电阻/通断档 |

Pi 电源与显示接口依据官方[首次配置接口表](https://github.com/raspberrypi/documentation/blob/master/documentation/asciidoc/computers/getting-started/setting-up.adoc)；Pi 5 供电能力也见[产品页](https://www.raspberrypi.com/products/raspberry-pi-5/)。这是接口备料表，不是新的采购建议。

其他路线应选择自己的线缆，而不是套用 Pi GPIO 转接：

| 条件路线 | 最小初始线缆配置 | 连接前核查 |
| --- | --- | --- |
| Arduino UNO R3 | 一条电脑 USB-A/C 对 USB-B **数据线** | 核对板卡标签与 USB 串口；兼容板可能不同。见 [Arduino 上传说明](https://support.arduino.cc/hc/en-us/articles/4733418441116-Upload-a-sketch-in-Arduino-IDE) |
| Arduino UNO R4 Minima | 一条电脑 USB-A/C 对 USB-C 数据线 | USB-C 可供电、编程和通信；其 GPIO 为 5 V 域，不能默认兼容 Pi。见 [R4 官方资料](https://docs.arduino.cc/hardware/uno-r4-minima) |
| 其他 Arduino | 依据实物 USB 插座选择一条数据线 | Nano、MKR、兼容板均须查准确型号 |
| BeagleBone Black | 一条电脑 USB-A/C 对 Mini-B 数据线；可选 RJ45 网络线 | 原版 Black 与 Black Wireless、其他 Beagle 不同；先确认型号再选电源。见[官方线缆表](https://docs.beagleboard.org/accessories/cables.html)和 [Black 接口资料](https://docs.beagleboard.org/boards/beaglebone/black/ch07.html) |
| WAGO 端子栈 | 识别控制器后准备一条 RJ45 网络线；准确端子线和电源线仍待定 | 逐个记录控制器和有序端子的型号、供电组、线径与剥线要求。[750-362 厂商页](https://www.wago.com/global/i-o-systems/fieldbus-coupler-modbus-tcp/p/750-362)仅示范型号查询，不代表本工作台型号 |
| 官方 Pi 摄像头 | 一条准确匹配摄像头和板卡的 FPC | Pi 4 通常标准 15 对 15；Pi 5 为标准 15 摄像头端对 mini 22 板卡端，仍须核查实际摄像头。见[官方安装说明](https://www.raspberrypi.com/documentation/accessories/camera.html#install-a-raspberry-pi-camera) |
| USB 摄像头 | 一条兼容的 USB 数据连接 | USB 摄像头与 CSI FPC 路线不同；核查设备和系统支持 |

仅充电 USB 线可能点亮板卡，却不能建立串口或网络设备。先确认设备枚举与有效测试通信，再认定数据线可用。不要通过排针电源脚把独立电源并接。40 针 GPIO 排线、摄像头 FPC 与显示排线用途不同，外形或针数相同不等于兼容。摄像头 FPC 须在断电后，按准确说明核对锁扣与触点朝向再插入。

## 3. 接控制器前先测清面包板

1. 移除所有电源，包括 USB 与单独供电模块。拍摄空板。
2. 用通断档确认哪些五孔组相连、中央沟槽两侧是否隔离、每条长电源轨在哪处分段。彩色标线本身不能证明导通。
3. 选定一条地轨并贴 `GND-REF`。参考练习不使用正电源轨。确认地与未使用轨、信号行之间没有短路。
4. 在电路外测量每只标称 1 kΩ 电阻并记录。依据准确零件资料或合适万用表二极管档确认 LED 极性。测清按钮触点：四脚按钮常有内部相连脚对，应找出仅按下时才相连的两条网络。
5. 若采用扩展板或排线，断电逐路测通并记录排针 1 脚、朝向与端到端路径。第一次参考练习可直接用单根排针跳线，避免未核实排线映射。
6. 每条线两端贴相同编号，记录 `线号 → 起点 → 终点 → 信号 → 电压域 → 证据`。拍摄最终断电组件并逐项核对接线表。

## 4. 有条件的裸 Pi LED 与按钮参考

只适用于已确认型号、带标准已焊接 40 针排针的经典 Pi，以及上表分立元件。这是本项目编写的参考电路，**不是**任何供应商模块的接线；其分配也不同于源案例 6。官方 [Raspberry Pi 硬件针脚表](https://www.raspberrypi.com/documentation/computers/raspberry-pi.html#gpio)将物理脚 11/12/13 对应 GPIO17/18/27，物理脚 6 为地，GPIO 使用 3.3 V 逻辑。接线前结合准确板卡标记和 `pinout` 再核对。BCM 是软件编号，不是排针物理位置。

| 线号 | 起点 | 终点 | 功能 |
| --- | --- | --- | --- |
| W01 | Pi 物理脚 6，GND | `GND-REF` 地轨 | 公共回路 |
| W02 | Pi 物理脚 11，BCM17 | R1，1 kΩ，第一端 | LED A 输出 |
| W03 | R1 第二端 | LED A 阳极 | 限流路径 |
| W04 | LED A 阴极 | `GND-REF` | LED 回路 |
| W05 | Pi 物理脚 12，BCM18 | R2，1 kΩ，第一端 | LED B 输出 |
| W06 | R2 第二端 | LED B 阳极 | 限流路径 |
| W07 | LED B 阴极 | `GND-REF` | LED 回路 |
| W08 | Pi 物理脚 13，BCM27 | R3，1 kΩ，再经常开按钮到 `GND-REF` | 按钮输入，配置内部上拉 |

正确分配面包板行后，元件引脚可直接构成 W03/W06 和按钮短连线；八个编号表示电气路径，不要求添加多余跳线。此参考不用排针上的 5 V 或 3.3 V 电源脚。不得直接照搬到端子未知的模块。在理想 3.3 V 和 1 kΩ 情况下，单个电阻将 LED 路径电流限制在不超过 3.3 mA；实际 LED 压降、电阻容差与 GPIO 限制仍须核对。

[GPIO Zero 基础示例](https://gpiozero.readthedocs.io/en/stable/recipes.html)说明 BCM 编号、LED 输出及上拉按钮。完成工作台核查后，可另行审阅本地 GPIO 测试，并在上述分配上采用这些概念。本版本未包含或执行该实物测试，也没有实物 STOP 保证。

后续本地测试应先设置两路输出非激活，并将 BCM27 配置为上拉输入，再使能。依次观察 LED A 灭/亮/灭、LED B 灭/亮/灭，不得换成电机、继电器或激光。LED 点亮时测电阻两端直流电压，按 `I = V_R / 实测 R` 计算电流；不得把电流表直接跨接 GPIO。测量按钮释放与按下时的输入电压，再核对本地软件是否报告两种状态。记录实测值、按准确元件确定的预期判据及通过/失败。结束时使两路输出非激活，观察熄灭，关闭 GPIO 所有者，关闭 Pi 并断电后再改线。如启动出现意外状态，应断电查明再继续。

## 5. 增加模块前分配接口资源

| 接口 | 必须记录的信号路径 | 电源 / 冲突核查 |
| --- | --- | --- |
| GPIO 输入/输出/PWM | 起止脚、方向、有效极性、初始状态和上下拉 | 逻辑兼容、输出电流、GPIO 共用；PWM 确认值不是波形测量 |
| SPI / MCP3008 | 时钟、控制器输出/输入、片选和 ADC 通道 | 分别核查 ADC VDD/VREF/地；输入范围与片选所有权；源通道 0 不是排针脚号 |
| I2C | SDA、SCL、地址、总线所有者和上拉电压域 | 电压兼容且单一所有者；核查上拉和地址。源 MPU6050 与 DS1307 均为 0x68，不得不作修改直接接同一总线 |
| UART / RFID | TX 对 RX 方向、地、电平、帧格式、使能极性 | TTL UART 不等于 RS-232/RS-485；核查收发器和端口所有权 |
| 1-wire / DS18B20 | 明确设备 ID、数据路径和上拉电路 | 准确探头脚位、供电和接地；源发现逻辑不能分配物理引脚 |
| DHT / 超声波 | 数据或触发/回波方向、时序与超时 | 逐路核实返回电压，需要时采用已验证电平接口 |
| 电机/继电器/蜂鸣器 | 控制器逻辑到已识别驱动；另画输出/负载 | 电流、公共回路/隔离域、抑制元件、非激活极性与独立断能；GPIO 不供负载 |
| WAGO / 以太网 | 主机/网络、控制器、有序端子、通道和准确寄存器 | 系统/现场供电与保护线另列；写入前核实字节/字序、缩放、输出限值 |
| 摄像头/显示 | 准确接口族、针数、触点面和主机端口 | CSI、DSI、GPIO 排线、HDMI、USB 各不相同，不得强插 |

每次只连接一个已核实课程。多个源案例重复使用 BCM17/18/27，是独立示例，不能合并成一套线束。案例 22 没有明确接收器脚位；案例 25 没有分配物理 1-wire 脚；案例 39 及案例 40 第一个显示器没有明确 I2C 地址。不得按常见器件默认值偷偷补齐。

## 6. 全部 41 个源案例的连接观察

下表是从 `releases/2026-10-25.1/epics_lab/data/cases.json` 转录的**静态源码观察**。`—` 表示清点中没有明确数值，不代表不需要接线。GPIO 为 BCM；地址来自源码，不是总线扫描结果。每个链接的套件手册均包含源文件名/哈希、核查内容和可编辑但未经批准的接线记录。此表不推断模块目标端子、电源线或实物验收。

| 案例 / 套件手册 | 源接口 | 观察到的分配；仍未经批准 |
| --- | --- | --- |
| [1 双色 LED](../../../2026-10-25.1/manuals/source/kit-1_ZH.md) | GPIO PWM | 17 红；18 绿 |
| [2 RGB LED 灯](../../../2026-10-25.1/manuals/source/kit-2_ZH.md) | GPIO PWM | 17/18/27 RGB |
| [4 继电器](../../../2026-10-25.1/manuals/source/kit-4_ZH.md) | GPIO digital output | 17 输出；非激活极性待定 |
| [5 激光模块输出](../../../2026-10-25.1/manuals/source/kit-5_ZH.md) | GPIO digital output | 17 输出；名称/实现冲突 |
| [6 轻触按键](../../../2026-10-25.1/manuals/source/kit-6_ZH.md) | GPIO digital input + indicator outputs | 17 输入；18/27 LED |
| [7 倾斜开关](../../../2026-10-25.1/manuals/source/kit-7_ZH.md) | GPIO digital input + indicator outputs | 17 输入；18/27 LED |
| [8 振动开关](../../../2026-10-25.1/manuals/source/kit-8_ZH.md) | GPIO digital input + indicator outputs | 17 输入；18/27 LED |
| [9-1 有源蜂鸣器](../../../2026-10-25.1/manuals/source/kit-9-1_ZH.md) | GPIO digital output | 17，低有效 |
| [9-2 无源音调蜂鸣器](../../../2026-10-25.1/manuals/source/kit-9-2_ZH.md) | GPIO tone/PWM | 17 音调 |
| [10 干簧管开关](../../../2026-10-25.1/manuals/source/kit-10_ZH.md) | GPIO digital input + indicator outputs | 17 输入；18/27 LED |
| [11 U 型光电开关](../../../2026-10-25.1/manuals/source/kit-11_ZH.md) | GPIO digital input + indicator outputs | 17 输入；18/27 LED |
| [12 ADC 模数转换模块](../../../2026-10-25.1/manuals/source/kit-12_ZH.md) | SPI MCP3008 + GPIO | 17 PWM；ADC 0 |
| [13 雨滴探测](../../../2026-10-25.1/manuals/source/kit-13_ZH.md) | SPI MCP3008 + GPIO | 17 DO；ADC 0 |
| [14 PS2 操纵杆](../../../2026-10-25.1/manuals/source/kit-14_ZH.md) | SPI MCP3008 | ADC 0/1/2 |
| [15 电位器](../../../2026-10-25.1/manuals/source/kit-15_ZH.md) | SPI MCP3008 + GPIO | 17 PWM；ADC 0 |
| [16 模拟霍尔传感器](../../../2026-10-25.1/manuals/source/kit-16_ZH.md) | SPI MCP3008 | ADC 0 |
| [17 模拟温度/热敏电阻](../../../2026-10-25.1/manuals/source/kit-17_ZH.md) | SPI MCP3008 + GPIO | 17 DO；ADC 0 |
| [18 声音传感器](../../../2026-10-25.1/manuals/source/kit-18_ZH.md) | SPI MCP3008 | ADC 0 |
| [19 光敏传感器](../../../2026-10-25.1/manuals/source/kit-19_ZH.md) | SPI MCP3008 | ADC 0 |
| [20 火焰检测教学输入](../../../2026-10-25.1/manuals/source/kit-20_ZH.md) | SPI MCP3008 + GPIO | 17 DO；ADC 0 |
| [21 烟雾/气体模块教学输入](../../../2026-10-25.1/manuals/source/kit-21_ZH.md) | SPI MCP3008 + GPIO | 17 DO；18 蜂鸣器；ADC 0 |
| [22 红外遥控解码及 RGB](../../../2026-10-25.1/manuals/source/kit-22_ZH.md) | LIRC receiver + GPIO RGB | 18/19/20 RGB；接收脚未说明 |
| [23 触摸开关](../../../2026-10-25.1/manuals/source/kit-23_ZH.md) | GPIO digital input + indicator outputs | 17 输入、下拉；18/27 LED |
| [24 超声波测距](../../../2026-10-25.1/manuals/source/kit-24_ZH.md) | GPIO trigger/echo timing | 17 回波；18 触发 |
| [25 DS18B20 温度](../../../2026-10-25.1/manuals/source/kit-25_ZH.md) | Linux 1-wire sysfs | 设备 ID/脚位未指定 |
| [26 旋转编码器](../../../2026-10-25.1/manuals/source/kit-26_ZH.md) | GPIO quadrature + button | 17 A；18 B；27 按钮 |
| [27 DHT11 温湿度](../../../2026-10-25.1/manuals/source/kit-27_ZH.md) | GPIO DHT timing | 17 数据 |
| [28 红外避障开关](../../../2026-10-25.1/manuals/source/kit-28_ZH.md) | GPIO digital input | 17 输入、上拉 |
| [29 I²C LCD1602液晶](../../../2026-10-25.1/manuals/source/kit-29_ZH.md) | I2C LCD backpack | 总线 1；0x27 |
| [30 BMP280 气压/温度](../../../2026-10-25.1/manuals/source/kit-30_ZH.md) | I2C BMP280 | 0x76 |
| [31 MPU6050 加速度/陀螺仪](../../../2026-10-25.1/manuals/source/kit-31_ZH.md) | I2C MPU6050 | 0x68 |
| [32 DS1307 实时时钟](../../../2026-10-25.1/manuals/source/kit-32_ZH.md) | I2C DS1307 | 总线 1；0x68；启动写时间 |
| [33 循迹开关](../../../2026-10-25.1/manuals/source/kit-33_ZH.md) | GPIO digital input | 17 输入、上拉 |
| [34 UART RFID 读卡器](../../../2026-10-25.1/manuals/source/kit-34_ZH.md) | UART 2400 8N1 + GPIO enable | 17 使能低有效；ttyAMA0，2400 8N1 |
| [35 直流电机/风扇](../../../2026-10-25.1/manuals/source/kit-35_ZH.md) | GPIO motor-driver inputs | 17 正转；18 反转；19 使能 |
| [36 减速步进电机](../../../2026-10-25.1/manuals/source/kit-36_ZH.md) | GPIO four-coil driver | 17/18/19/20 驱动 |
| [37 PIR 热释电运动指示](../../../2026-10-25.1/manuals/source/kit-37_ZH.md) | GPIO PIR + RGB outputs | 17 PIR；18/19/27 RGB |
| [38 MAX30102 光电脉搏教学传感器](../../../2026-10-25.1/manuals/source/kit-38_ZH.md) | I2C MAX30102 FIFO | 总线 1；0x57；型号标题冲突 |
| [39 VL53L0X ToF 测距](../../../2026-10-25.1/manuals/source/kit-39_ZH.md) | I2C VL53L0X | SDA/SCL；地址未说明 |
| [40 双 HT16K33 16×8 点阵背包](../../../2026-10-25.1/manuals/source/kit-40_ZH.md) | I2C HT16K33 | 第二块 0x71；第一块地址未说明 |
| [41 综合温度教学系统](../../../2026-10-25.1/manuals/source/kit-41_ZH.md) | 1-wire + SPI MCP3008 + GPIO RGB/buzzer | 17/18/19 RGB；20 蜂鸣器；ADC 0/1/2；1-wire ID 未指定 |

## 7. 调试一条连接并保存结果

先完成身份、供电、电平和端子核查。只接一个已核实设备，其他模块断开，由单一进程拥有连接。不得为了“看看会发生什么”而运行导入的笔记本或 IOC 启动脚本。WAGO 必须先建立准确过程映像，再从单独审阅的只读程序开始；本手册不提供通用寄存器地址。

在项目内 `outputs/physical-YYYYMMDD-<device-id>/` 保存以下记录。这些是实际实验时要建立的模板，不是现有结果：

| 记录 | 必须内容 |
| --- | --- |
| `equipment.csv` | 物件 ID、照片对应的准确型号/修订/序列号、供电/逻辑额定值、准确手册与校准参考 |
| `wires.csv` | 线号、起止端子、适用时 BCM 与物理编号、方向、电压域、驱动/隔离、照片/图纸版本、核实人 |
| `checks.csv` | 测试 ID、预期值与容差、独立测量结果、仪器 ID、时间、通过/失败和证据文件名 |
| `notes.txt` | 操作员/日期、软件/固件/配置版本或哈希、初始状态、使能、停止、断线/重启观察、未解决限制 |

检查非激活启动、明确使能、输入响应、请求与确认及独立实测的区别、停止、断线和重启不自动使能。软件 ACK 只能结束软件观察项。STOP 不是紧急停机电路。按照实际测量与预先声明判据完成实物验收，所有未做项目标 `UNTESTED`。保留失败记录和旧接线版本；改线、更换电源或器件后重做受影响检查。

## 8. 来源与证据边界

维护输入为 `releases/2026-10-25.1/epics_lab/data/cases.json`、41 个 `releases/2026-10-25.1/manuals/source/kit-*_ZH.md` 参考及第 1 节记录的供应商发货清单文件名。原始供应商图片仍在其 `3.程序案例/makerobo_code/images/` 中，例如 `1_01.png`、`1_02.png`；本手册未复制。查图前须与实物照片核对。以上官方接口/针脚资料于 2026 年 10 月 25 日查阅，型号规格不能证明用户的接线正确。

本版提供线缆计划、自编有条件分立元件参考、源码观察和调试记录表。编写期间没有识别、接线、上电、测量或驱动任何实际套件；未验收 WAGO 映射、摄像头功能或 Pi/Arduino/BeagleBone 全新安装。
