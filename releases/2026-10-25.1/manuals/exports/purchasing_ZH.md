# 实验室设备、连接及供应商指南

Manual edition 2026-10-25.1. 本版为源审查后的未来集成指南。实际隔离测试、导出页面审查和实物调试属于不同证据类别。

## 为明确实验采购

收货地区为芬兰和中国。现有准确设备型号、预算及首个实物子系统仍未知。订货前清点已购套件和设备。最小学习台为一个已确认输入、一个低能输出、限流电源及独立电表，优先复用兼容已有设备。未来完整实验室需另行批准BOM。

## 按此顺序选择

1. 填写身份/照片清单：厂商、完整订货号/后缀、版本、序列号、固件、电缆、手册和当前归属。资料文件名或历史Ready状态不证明已拥有。

2. 选择首个学习结果：WAGO电压/开关夹具、已确认串口规管、台式电源或其他有限设备族。明确类型/量程、通道数、更新率、质量及停止状态。

3. 向厂商或确认的区域代理询价完整兼容包，含控制器、端子、现场电源馈入、终端、服务电缆/软件、连接器、外壳和测试负载。

4. 把报价转成订单前解决下列条件项。本指南没有采购、发送联系消息或比较价格。

## 芬兰和中国询价表

| 问题 | 每个目的地分别记录 |
|---|---|
| 交付 | 芬兰或中国、收货地址、所需日期及本地支持联系人 |
| 准确配置 | 完整型号/后缀/版本、模块顺序、信号范围、通道及附件 |
| 电气兼容 | 厂商批准输入电源/插头、系统/现场24V预算、隔离及外壳，不假定市电额定值 |
| 商务条款 | 币种、税费/运输/进口处理、报价有效期、保修及本地维修，由销售方确认 |
| 软件和协议 | 所需许可、固件、诊断电缆、SDK/运行时及正式协议文档 |
| 验收 | 出厂证据、所选本地低能调试计划及退回/维修流程 |

## 正式公司和商品链接

以下链接按列明身份/规格范围于2026-10-25检查。商品页面不等于库存、价格、特定负载适用性或区域代理资格证明。使用官方国家选择器，或请厂商确认当前芬兰/中国销售渠道。

## WAGO · 750-362

未来过程I/O头站候选

已检查规格：第4代Modbus TCP现场总线耦合器

选择条件：先确认已有头站；并非已批准的旧750-352直接替代。核实固件、端子支持及过程映像。

数量依据：One only if required by verified bench design

[官方公司](https://www.wago.com/) · [官方商品](https://www.wago.com/global/i-o-systems/fieldbus-coupler-modbus-tcp/p/750-362)

核实范围：Official product page checked 2026-10-25; no price, availability or installed-device compatibility verified

## WAGO · 750-430

开关/限位教学输入

已检查规格：8路24VDC数字输入，3ms

选择条件：24V输入须用合适传感器/触点接线；不能直连Pi3.3V GPIO。

数量依据：One only if required by verified bench design

[官方公司](https://www.wago.com/) · [官方商品](https://www.wago.com/global/i-o-systems/8-channel-digital-input/p/750-430)

核实范围：Official product page checked 2026-10-25; no price, availability or installed-device compatibility verified

## WAGO · 750-530

低能指示灯/驱动请求

已检查规格：8路24VDC数字输出，0.5A

选择条件：核实单路/总负载、保护、抑制及独立供电；不能当安全继电器。

数量依据：One only if required by verified bench design

[官方公司](https://www.wago.com/) · [官方商品](https://www.wago.com/global/i-o-systems/8-channel-digital-output/p/750-530)

核实范围：Official product page checked 2026-10-25; no price, availability or installed-device compatibility verified

## WAGO · 750-468

电压监测教学输入

已检查规格：4路0..10V单端模拟输入

选择条件：这不是RTD端子。核实公共参考及原始编码。

数量依据：One only if required by verified bench design

[官方公司](https://www.wago.com/) · [官方商品](https://www.wago.com/us/controllers-bus-couplers-i-o/4-channel-analog-input/p/750-468)

核实范围：Official product page checked 2026-10-25; no price, availability or installed-device compatibility verified

## WAGO · 750-559

向电表/模拟输入输出教学设定

已检查规格：4路0..10V模拟输出

选择条件：验证量程/比例和电表读回；首课不接高压电源。

数量依据：One only if required by verified bench design

[官方公司](https://www.wago.com/) · [官方商品](https://www.wago.com/global/i-o-systems/4-channel-analog-output/p/750-559)

核实范围：Official product page checked 2026-10-25; no price, availability or installed-device compatibility verified

## WAGO · 750-461

可选温度传感器输入

已检查规格：2路Pt100/RTD输入

选择条件：完整后缀重要：Pt100/Pt1000及状态编码不同。匹配探头和2/3/4线支持。

数量依据：One only if required by verified bench design

[官方公司](https://www.wago.com/) · [官方商品](https://www.wago.com/global/i-o-systems/2-channel-analog-input/p/750-461)

核实范围：Official product page checked 2026-10-25; no price, availability or installed-device compatibility verified

## WAGO · 750-517

可选隔离低能触点

已检查规格：2路转换继电器输出，AC250V、1A

选择条件：额定1A而非16A。按准确负载类别及独立隔离/保护选用。

数量依据：One only if required by verified bench design

[官方公司](https://www.wago.com/) · [官方商品](https://www.wago.com/global/i-o-systems/2-channel-relay-output/p/750-517)

核实范围：Official product page checked 2026-10-25; no price, availability or installed-device compatibility verified

## WAGO · 750-600

节点端站

已检查规格：I/O端站模块

选择条件：包括正确端站及完整有序端子表。

数量依据：One only if required by verified bench design

[官方公司](https://www.wago.com/) · [官方商品](https://www.wago.com/us/controllers-bus-couplers-i-o/end-module/p/750-600)

核实范围：Official product page checked 2026-10-25; no price, availability or installed-device compatibility verified

## WAGO · 787-722

可选工程柜供电

已检查规格：Eco电源，24VDC、5A输出

选择条件：市电安装需合适外壳、保护和合格安装。初学台架优先批准的封闭限流24V电源。750-602只是无源现场馈电，并非AC/DC电源。

数量依据：One only if required by verified bench design

[官方公司](https://www.wago.com/) · [官方商品](https://www.wago.com/global/power-supply-modules/power-supply/p/787-722)

核实范围：Official product page checked 2026-10-25; no price, availability or installed-device compatibility verified

## Moxa · NPort5150

可选以太网串口桥

已检查规格：RS232/422/485串口设备服务器

选择条件：选择透明TCP服务器模式、准确串口设置和电缆；先核实已有桥。真正RS232不是TTL UART。

数量依据：One only if required by verified bench design

[官方公司](https://www.moxa.com/) · [官方商品](https://www.moxa.com/en/products/industrial-edge-connectivity/serial-device-servers/general-device-servers/nport-5100-series/nport-5150)

核实范围：Official product page checked 2026-10-25; no price, availability or installed-device compatibility verified

## RBD Instruments · 9103 variants

可选电流测量

已检查规格：USB控制微微安计系列；偏置/高压版本不同

选择条件：报价前确认准确型号、浮地/偏置能力、屏蔽电缆及校准。teslameter文件名不能证明磁传感器。

数量依据：One only if required by verified bench design

[官方公司](https://www.rbdinstruments.com/) · [官方商品](https://www.rbdinstruments.com/products/picoammeter.html)

核实范围：Official product page checked 2026-10-25; no price, availability or installed-device compatibility verified

## iseg · EHS family

后续工程高压分支

已检查规格：多路高压模块系列

选择条件：指定电压/极性/电流/路数、兼容机箱/控制器、连接器及独立联锁后再报价。

数量依据：No beginner purchase; per approved experiment design

[官方公司](https://iseg-hv.com/) · [官方商品](https://iseg-hv.com/en/products/detail/EHS)

核实范围：Official product page checked 2026-10-25; no price, availability or installed-device compatibility verified

## Spellman · MPS family

后续模拟编程高压分支

已检查规格：10W高压模块系列；型号/选件决定接口

选择条件：准确极性/额定/选件改变接线；旧映像不能作为采购批准。需要独立禁止输出。

数量依据：No beginner purchase; per approved experiment design

[官方公司](https://www.spellmanhv.com/) · [官方商品](https://www.spellmanhv.com/-/media/en/Products/MPS.pdf)

核实范围：Official product page checked 2026-10-25; no price, availability or installed-device compatibility verified

## WIENER · MPOD system

可选原生EPICS/SNMP机箱分支

已检查规格：带不同控制器选项的模块式低/高压机箱系列

选择条件：匹配机箱/背板/模块/控制器/连接器；购买前确认实际原生IOC或SNMP选项。

数量依据：No beginner purchase; per approved experiment design

[官方公司](https://www.wiener-d.com/) · [官方商品](https://www.wiener-d.com/power-supplies/mpod-lv-hv/)

核实范围：Official product page checked 2026-10-25; no price, availability or installed-device compatibility verified

## WAGO整包要求

区分以太网耦合器和可编程控制器，其支持软件不同。给出完整后缀及可选状态/控制字节的端子顺序。分别计算头站/系统电流与现场/线圈负载，包含电源馈入、熔断、触点连续性、公共端/屏蔽及隔离。750-602候选配送外部24V现场电源，并非AC/DC转换器。

750-468是电压输入而非RTD；750-461后缀须匹配Pt100/Pt1000及二/三线。750-517不是旧手册所称16A继电器；按准确手册选择负载类别和浪涌。本指南不批准市电开关电路。确认诊断授权及服务电缆，不假定软件免费。

## 按设备族附条件采购

RF：准确发生器/通道、VXI-11/GPIB支持、幅值定义、阻抗、触发电平和额定模拟端接。

真空：分别确认泵与控制器、兼容规管/探头、法兰、前级、压力量程、气体依赖、电缆及真实串口/模拟协议。后继型号不能继承旧仪器配置。

电流测量：输入下限/量程、保护、合规限、偏压及真实RS232/GPIB/以太网接口；teslameter目录中的微微安计文件不能确定磁场探头。

高压：机箱、控制器和模块需成兼容整套，指定通道数、极性、电压/电流/功率、纹波/斜率、接头/电缆及硬互锁；SNMP/CAN/iCS/SCPI能力取决于具体型号/控制器。

运动/气体/接地锤：执行器力/行程、传感器、故障状态、供电及独立保护另行指定，软件设备族表不是完整机械或安全规格。

## 可编辑清点、BOM及连接记录

订货或连接前使用这些项目记录：

- [BOM_REQUIREMENTS.csv](<../../integration/reference/BOM_REQUIREMENTS.csv>)
- [CONNECTION_WORKSHEET.csv](<../../integration/reference/CONNECTION_WORKSHEET.csv>)
- [OFFICIAL_PRODUCTS.json](<../../integration/OFFICIAL_PRODUCTS.json>)

除选定最小学习夹具外，数量均附条件；现有硬件在记录身份及附件清单前保持未核实，实物验收仍未进行。

## 来源与更新记录

Manual ID: `purchasing`. 完整输入和SHA-256见集成手册目录；源码、依赖或证据变化后重新生成。

[Integration catalogue](<../../integration/MANUAL_CATALOGUE.json>) · [Source audit](<../../integration/SERVER_SOURCE_INVENTORY.json>)
