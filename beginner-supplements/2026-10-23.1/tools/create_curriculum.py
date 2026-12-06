#!/usr/bin/env python3
"""Authoring source for equivalent EN/ZH practice cards; not device configuration."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
# title EN | title ZH | action EN | action ZH | expected EN | expected ZH | local example or -
DATA = {
"F": ("Electrical and computer foundations", "电气与电脑基础", "software", "BASICS", """
Identify the system|辨认整个系统|Draw client, IOC, backend, device and supply as separate boxes.|分别画出客户端、IOC、后端、设备与电源。|Every connection has a named purpose.|每条连接都有明确用途。|-
Working directory|当前工作目录|Locate a file using pwd, ls and a quoted path; explain relative paths.|用pwd、ls和带引号路径定位文件，解释相对路径。|The same file can be found again after reopening a terminal.|重开终端后仍能找到同一文件。|-
Environment identity|环境身份|Record the interpreter path/version and distinguish pip from python -m pip.|记录解释器路径/版本，区分pip与python -m pip。|Package installation target is unambiguous.|明确包安装到哪个解释器。|-
LED resistor calculation|LED电阻计算|Compare estimated current for four resistor values under stated assumptions.|在明确假设下比较四种电阻的估计电流。|680 ohm gives about 1.912 mA for the stated 1.3 V drop.|按给定1.3 V压降，680欧对应约1.912 mA。|ohms
Ground and return|地与回流路径|Label signal reference, supply return, chassis and protective earth on a conceptual drawing.|在概念图标出信号参考、电源回流、机壳和保护地。|No automatic instruction to join isolated references.|不把隔离参考点自动连接。|-
Supply versus signal|供电与信号|Make separate supply-range and I/O-level columns for an identified module.|为已识别模块分别列出供电范围与I/O电平。|A 5 V supply label is not accepted as 5 V GPIO tolerance.|不把5 V供电标记当成GPIO耐受5 V。|-
Connector orientation|连接器方向|Draw pin 1, contact side and viewing direction for a verified connector.|为已核对连接器标出1脚、触点面与观察方向。|A mirrored plug cannot silently reverse the wire table.|插头镜像不会悄悄颠倒接线表。|-
Breadboard continuity|面包板连通性|With power removed, map rails and strip connections using the meter's continuity mode.|断电后用万用表通断档绘制电源轨与插孔连接。|Split rails and unconnected strips are documented.|记录分段电源轨与未连通孔组。|-
Units and prefixes|单位与前缀|Convert 2 mA, 500 microseconds and 2 kHz; keep units in every calculation.|换算2 mA、500微秒与2 kHz，每步保留单位。|A factor-of-1000 mistake is detectable.|能够发现1000倍单位错误。|-
Binary and hexadecimal|二进制与十六进制|Convert a byte between decimal, binary and hex; label each bit.|把一个字节在十进制、二进制、十六进制间转换并标出各位。|Bit masks and byte values remain distinct concepts.|区分位掩码与字节数值。|-
Datasheet reading|阅读数据手册|Find recommended operating conditions, absolute limits and pin function tables.|找出推荐工作条件、绝对极限与引脚功能表。|An absolute maximum is not used as an operating target.|不把绝对最大值当作正常工作目标。|-
Measure voltage correctly|正确测电压|Plan a parallel voltage measurement with correct mode, range, leads and reference.|按正确档位、量程、表笔与参考点规划并联电压测量。|No current-mode short is introduced across a supply.|不把电流档直接并接电源。|-
"""),
"A": ("Arduino and firmware", "Arduino与固件", "arduino-mcu", "identified UNO; onboard lesson before external wiring", """
Onboard Blink|板载闪灯|Compile and upload Blink to the identified board; compare two periods.|向已识别板卡编译上传Blink，比较两种周期。|Upload evidence and observed complete cycle are saved.|保存上传证据与观察到的完整周期。|-
Input pull-up|输入上拉|Read a verified switch using an internal pull-up and document active-low meaning.|用内部上拉读取已核对开关，记录低有效含义。|Released and pressed states are explained electrically.|从电路解释松开与按下状态。|-
Debounced edge count|去抖边沿计数|Compare raw bouncing samples against a three-sample stable filter.|比较抖动原始样本与连续三点稳定滤波。|The supplied sequence produces two accepted presses.|给定序列得到两次有效按下。|debounce
Responsive timing|可响应定时|Replace long delay-based blinking with a millis-based state machine.|将长delay闪灯改为基于millis的状态机。|Button and serial handling continue during blinking.|闪灯时仍处理按钮与串口。|-
Integer wraparound|整数回绕|Review elapsed-time subtraction across an unsigned timer wrap.|检查无符号定时器回绕前后的时间差计算。|A wrap does not create a huge blocking wait.|回绕不会导致异常长等待。|-
Serial framing|串口帧边界|Compare LF, CRLF, incomplete messages and multiple messages in one read.|比较LF、CRLF、半帧与一次读取多帧。|Only complete bounded messages reach command parsing.|只有完整且长度受限的帧进入命令解析。|-
ADC endpoint scaling|ADC端点换算|Convert assumed 10-bit codes using a declared endpoint-scale convention.|按明确的端点换算约定转换假定10位码值。|0 and 1023 map to 0 and 3.3 V; invalid codes fail.|0与1023映射至0与3.3 V，非法码值被拒绝。|adc
Smoothing and lag|平滑与延迟|Apply a three-point moving mean to a noisy step.|对含噪阶跃使用三点滑动平均。|Noise and response delay are considered together.|同时评价噪声与响应延迟。|smoothing
Two-channel joystick|双通道摇杆|After identification, log both ADC channels and establish a neutral deadband.|识别后记录两个ADC通道并建立中位死区。|Raw codes and scaled coordinates are both retained.|同时保留原始码值与换算坐标。|-
PWM timing|PWM定时|Calculate high time for 2 kHz at 0, 25, 50, 75 and 100 percent duty.|计算2 kHz下0、25、50、75、100百分比占空比的高电平时间。|25 percent corresponds to 0.125 ms; invalid duty is rejected.|25百分比对应0.125 ms，非法占空比被拒绝。|pwm
LCD status display|LCD状态显示|Identify controller/address and display status plus a stale-data indicator.|确认控制器/地址后显示状态与数据过期标志。|Display success does not imply sensor freshness.|显示成功不代表传感器数据新鲜。|-
Small instrument protocol|小型仪器协议|Send valid, malformed, oversized and incomplete messages to the local model.|向本地模型发送合法、错误、过长和不完整消息。|Invalid requests return errors without changing the LED latch.|错误请求返回错误且不改变LED锁存状态。|protocol
"""),
"P": ("Pi, Pico and BeagleBone", "Pi、Pico与BeagleBone", "raspberry-pi", "exact board and image identified; software-only comparison first", """
Pi OS identity|Pi系统身份|Record board model, OS release, architecture and supply specification.|记录板卡型号、系统发行版、架构与电源规格。|Linux Pi and Pico are not confused.|不会混淆Linux Pi与Pico。|-
OS imaging checklist|系统写卡检查|Identify the destination storage before following the official Imager procedure.|按官方Imager流程前先确认目标存储设备。|No unrelated disk is selected for erasure.|不会选中无关磁盘进行擦写。|-
SSH first login|SSH初次登录|Configure access on the identified Pi and record the host identity privately.|在已识别Pi上配置访问，私下记录主机身份。|No password or private host address appears in public screenshots.|公开截图不包含密码或私有主机地址。|-
GPIO numbering|GPIO编号|Translate one verified physical pin to BCM and label the connector view.|将一个已核对物理脚转换为BCM并标明观察方向。|A physical number is never silently used as BCM.|不会悄悄把物理编号当成BCM。|-
GPIO resource lifecycle|GPIO资源生命周期|Plan one owner, startup input state, bounded output and cleanup.|规划单一所有者、启动输入状态、有界输出与资源释放。|Restart does not replay output commands.|重启不重放输出命令。|-
External ADC on Pi|Pi外部ADC|Choose a documented ADC and verify supply, bus and input range separately.|选择有文档的ADC，分别核对供电、总线与输入范围。|The Pi GPIO header is not treated as an analog input.|不把Pi GPIO排针当模拟输入。|-
Pico MicroPython Blink|Pico MicroPython闪灯|Use the exact Pico variant's official firmware and onboard LED recipe.|使用精确Pico版本对应的官方固件与板载LED例程。|Wireless/non-wireless LED differences are checked.|核对无线与非无线版本LED差异。|-
Pico ADC and external DAC|Pico ADC与外部DAC|Read the official ADC example; separately select and document an external DAC.|阅读官方ADC例程，另行选择并记录外部DAC。|ADC capability is not mistaken for a general analog output.|不把ADC能力误认为通用模拟输出。|-
Pico PIO timing|Pico PIO定时|Study a bounded official PIO pulse example and its clock/pin allocation.|学习有界官方PIO脉冲例程及其时钟/引脚分配。|Firmware timing is measured independently of Linux scheduling.|固件定时与Linux调度分开测量。|-
BBB local I/O|BBB本地I/O|Check board image, pinmux and per-pin electrical limits before a local lesson.|本地练习前核对系统镜像、引脚复用与每脚电气限制。|Analog and digital ranges are not assumed identical.|不假定模拟与数字电压范围相同。|-
BBB second IOC|BBB第二个IOC|Design two device owners and monitor both without duplicate hardware ownership.|设计两个设备所有者并同时监视，避免重复拥有硬件。|One IOC can disconnect without hiding the other's status.|一个IOC断线不会隐藏另一个的状态。|-
PRU pulse comparison|PRU脉冲比较|Follow the PRU cookbook with verified pinmux; compare measured jitter classes.|按PRU教程核对引脚复用后比较实测抖动类别。|No promise of hard timing is inferred from an EPICS update.|不从EPICS更新推断硬件定时保证。|-
"""),
"C": ("Cameras and images", "相机与图像", "camera", "BASICS camera chapters; exact Pi/camera/cable identified", """
Identify CSI or USB|辨认CSI或USB|Photograph model labels and identify the camera interface before choosing software.|先拍清型号标签、辨认接口，再选择软件。|A USB webcam is not assumed to use Picamera2.|不假定USB摄像头都使用Picamera2。|-
CSI cable orientation|CSI排线方向|Compare both connectors against the exact-model official installation drawing.|按精确型号官方安装图核对两端连接器。|Contact side, pitch and pin count are recorded with power disconnected.|断电记录触点面、间距与针数。|-
List cameras|列出相机|Use the modern rpicam camera-list step on the identified supported Pi OS.|在确认支持的Pi OS上使用现代rpicam列举步骤。|Sensor identity is captured; an empty list remains a fault.|保存传感器身份，空列表仍标为故障。|-
First still image|第一张静态图|Save one image and open it to inspect focus, brightness and framing.|保存一张图并打开检查对焦、亮度与构图。|A successful exit alone is not image acceptance.|仅程序正常退出不算图像验收。|-
Headless capture|无桌面采集|Distinguish capture success from preview display availability over SSH.|区分采集成功与SSH环境预览显示能力。|Missing preview does not automatically mean missing camera.|没有预览不自动等于没有相机。|-
Exposure and gain|曝光与增益|Compare controlled illumination with recorded exposure/gain settings.|在可控照明下比较并记录曝光/增益设置。|Brightness changes are not confused with target changes.|不把曝光导致的亮度变化误认为目标变化。|-
Image timing metadata|图像时间元数据|Compare synthetic request, exposure and receive times plus frame ID.|比较合成请求、曝光、接收时间与帧编号。|Request time differs from exposure time and is labelled correctly.|请求时间与曝光时间不同且正确标记。|camera_metadata
Event-associated image|事件关联图像|Associate one event identifier with an image path and acquisition outcome.|将一个事件编号关联到图片路径与采集结果。|The association survives reopen without assuming exact simultaneity.|重开后关联仍存在，不假定严格同时。|-
Bounded image queue|有界图像队列|Specify queue size, busy behavior and dropped-request reporting.|规定队列容量、忙状态行为与丢弃请求记录。|Repeated button presses cannot create an unlimited queue.|连续按键不会形成无界队列。|-
Camera disconnect|相机断线|Plan a disconnect test that reports a fault while the GUI remains responsive.|规划断线测试，在界面继续响应时报告故障。|Old thumbnails are labelled stale.|旧缩略图标记为过期。|-
ROI statistics|ROI统计|Calculate mean and saturation fraction in a fixed image region.|计算固定图像区域均值与饱和像素比例。|ROI coordinates, dtype and image scaling are stored.|保存ROI坐标、数据类型与图像缩放。|-
Image provenance|图像来源追溯|Record checksum, camera identity, settings, raw path and derived-image generator.|记录哈希、相机身份、设置、原始路径与派生图生成器。|A processed image can be traced back to its original.|处理图可追溯至原图。|-
"""),
"E": ("EPICS and operator interfaces", "EPICS与操作界面", "epics", "existing SIM release first; no physical driver is created here", """
PV and IOC vocabulary|PV与IOC术语|Identify one IOC, client, PV and backend in the local learning release.|在本地学习版中辨认IOC、客户端、PV与后端。|A PV is a named interface, not a wire or a driver by itself.|知道PV是命名接口，本身不是导线或驱动。|-
Read and monitor|读取与监视|Read one SIM PV, then monitor changes using the release's documented client route.|按发布版客户端说明读取一个SIM PV并监视变化。|Actual namespace, discovery profile and update time are saved.|保存实际命名空间、发现配置与更新时间。|-
Requested and accepted|请求与确认|Compare the kit request value against backend acknowledgement and physical evidence class.|比较套件请求值、后端确认值与物理证据类别。|Acknowledgement is not labelled independent measurement.|不把确认值写成独立测量。|-
Units and limits|单位与范围|Find a PV's units, allowed range and invalid-write behavior in the catalogue.|在目录中查PV单位、范围与非法写入行为。|Out-of-range requests have visible outcomes.|越界请求的处理结果可见。|-
Freshness and quality|新鲜度与质量|Keep a synthetic value constant while its age crosses a freshness threshold.|保持合成数值不变，让数据年龄跨过新鲜度阈值。|The unchanged number becomes STALE after the threshold.|数值虽不变，超过阈值后变为STALE。|stale
Duplicate instance|重复实例|Read the existing port-ownership diagnostic and choose one training IOC owner.|阅读已有端口所有权诊断，只保留一个训练IOC所有者。|The conflict is resolved without changing to hardware mode.|解决冲突时不切换实物模式。|-
Disconnect and reconnect|断线与重连|Use the documented SIM fault workflow and observe monitoring recovery.|使用已有SIM故障流程并观察监视恢复。|Reconnection does not replay an enable or motion command.|重连不重放使能或运动命令。|-
Late reply fencing|迟到回复隔离|Feed old-sequence and old-session replies into a tagged-request model.|向带标识请求模型送入旧序列与旧会话回复。|Only the current generation/sequence pair is accepted.|只接受当前会话代次与序列组合。|late_reply
Operator panel layout|操作界面布局|Locate mode, start, enable, stop, quality and output location in a real screenshot.|在实际截图中找到模式、启动、使能、停止、质量与输出位置。|A new user can point to each control and its effect.|新用户能够指出各控件及其作用。|-
Save and reopen|保存与重开|Save a new SIM run, close its view and reopen the bundle read-only.|保存新的SIM运行，关闭视图后以只读方式重开。|Reopen produces no device command.|重开不发送设备命令。|-
Base record comparison|Base记录对比|Study a separate soft record after a verified EPICS Base installation.|确认EPICS Base安装后单独学习软记录。|Base tools and caproto package commands are distinguished.|区分Base工具与caproto包命令。|-
StreamDevice comparison|StreamDevice对比|Map a documented teaching protocol into a separate Base/asyn/StreamDevice exercise.|把有文档的教学协议映射为独立Base/asyn/StreamDevice练习。|No real instrument is addressed by copied tutorial endpoints.|不使用教程中的复制地址连接真实仪器。|-
"""),
"I": ("Instrument and acquisition models", "仪器与采集模型", "instruments", "model only until exact manufacturer/model/protocol is verified", """
Instrument identity|仪器身份|Find exact model, interface option and programming manual before defining commands.|定义命令前查精确型号、接口选件与编程手册。|A vendor family name is not treated as a complete driver specification.|不把厂商系列名当完整驱动规格。|-
Ramp and fault model|斜坡与故障模型|Run a finite synthetic ramp and inject a latched fault after completion.|运行有限合成斜坡，完成后注入锁存故障。|State distinguishes RAMPING, ON and FAULT.|状态区分RAMPING、ON与FAULT。|ramp
PyVISA-sim session|PyVISA模拟会话|In a separate environment, select an explicit simulated backend and read identity.|在独立环境中明确选择模拟后端并读取身份。|No default backend silently opens a physical instrument.|默认后端不会悄悄打开实物仪器。|-
SCPI framing|SCPI帧边界|Document termination, query/response rules and timeout for one selected simulator.|为选定模拟器记录结束符、问答规则与超时。|Command dialect is not generalized across all supplies.|不把一种命令方言推广到所有电源。|-
Capability differences|能力差异|Compare models with and without an output-enable command.|比较具备和不具备输出使能命令的型号。|Unsupported operations are explicit.|明确标出不支持的操作。|-
Modbus map worksheet|Modbus映射表|Record function code, register convention, word order and scale without sending requests.|不发请求，先记录功能码、寄存器编号约定、字序与比例。|A generic address is not claimed to be a WAGO process image.|不把通用地址当WAGO实际过程映像。|-
CAN and SNMP identity|CAN与SNMP身份|List required node/OID, bitrate/network and model-specific access permissions.|列出所需节点/OID、波特率/网络与型号特定访问权限。|No broadcast write or guessed command is issued.|不广播写入，也不猜测命令。|-
Finite cancelled scan|有限扫描与取消|Run a synthetic scan that cancels before point six.|运行在第六号点前取消的合成扫描。|Exactly six earlier points are preserved and no later point runs.|只保留此前六点，不执行后续点。|scan
Ultrasonic timeout|超声测距超时|Model no-echo and valid pulse durations before verified physical wiring.|核对实物接线前先模拟无回波与有效脉宽。|Timeout becomes invalid data, not zero distance.|超时标记无效数据，不当作零距离。|-
Wetness hysteresis|湿度板阈值回差|Choose separate enter/exit thresholds and test a noisy synthetic trace.|选择不同进入/退出阈值并测试含噪合成信号。|Alarm does not toggle on every threshold crossing.|报警不会在每次附近波动时反复切换。|-
Motion state estimate|运动状态估计|Plan finite steps, software limits, timeout and a measured reference.|规划有限步数、软件限位、超时与实测参考。|Step count is labelled estimated position until independently verified.|独立验证前，步数标为估计位置。|-
Acquisition file handoff|采集文件交接|Keep raw waveform/event files separate and publish status plus immutable references.|单独保留原始波形/事件文件，发布状态与不可变引用。|A PV scalar summary does not replace the raw acquisition format.|PV标量摘要不代替原始采集格式。|-
"""),
"W": ("Data, software and operation", "数据、软件与运行", "workflows", "saved offline data; no publishing or service installation performed here", """
CSV and JSON|CSV与JSON|Open the same saved example in both formats and compare types and units.|以两种格式打开同一例程结果，比较类型与单位。|Headers, units and missing values are explicit.|列名、单位与缺失值含义明确。|-
Time semantics|时间含义|Label source time, receive time, UTC wall clock and monotonic elapsed time.|标明源时间、接收时间、UTC墙钟与单调经过时间。|Clock synchronization is not inferred from similar timestamps.|不因时间戳接近就认定时钟同步。|-
Calibration version|标定版本|Retain raw values and save the calibration coefficients/version separately.|保留原始值，另存标定系数与版本。|Changing calibration does not overwrite raw measurements.|改变标定不覆盖原始测量。|-
Uncertainty budget|不确定度预算|List repeatability, reference, resolution and model contributions with units.|列出重复性、参考、分辨率与模型贡献并标单位。|Fit precision is not automatically instrument accuracy.|不把拟合精度自动当仪器准确度。|-
Sampling and aliasing|采样与混叠|Compare sampled versions of a synthetic waveform at several rates.|用不同采样率比较同一合成波形。|A smooth plot is not accepted as proof that fast signals were resolved.|不因图平滑就认为已分辨快速信号。|-
Exact event identifiers|精确事件编号|Round-trip decimal identifiers around 2^53 and near the uint64 limit.|往返读写2^53附近与uint64上限附近的十进制编号。|Decimal strings preserve IDs that binary64 cannot exactly store.|十进制字符串保留binary64无法精确存储的编号。|event_ids
Logging without secrets|不含秘密的日志|Record errors and versions while redacting credentials/private endpoints from shared evidence.|记录错误与版本，分享证据中去除凭据与私有地址。|A diagnostic log remains useful without exposing account details.|诊断日志仍有用且不暴露账户信息。|-
Configuration provenance|配置来源追溯|Hash the active configuration and store it beside a run.|对当前配置计算哈希并与运行结果一起保存。|The settings behind a plot can be recovered.|能够恢复图对应的设置。|-
Git local history|Git本地历史|Practise a local diff and commit in a separate training repository.|在独立训练仓库练习本地diff与提交。|Code and wiring changes have readable history; no push is implied.|代码与接线变更有可读历史，不隐含推送。|-
Node-RED read-only flow|Node-RED只读流程|Design a read-only simulated value-to-log flow before output control.|控制输出前先设计模拟值到日志的只读流程。|Deploy/restart cannot replay an energizing action.|部署或重启不会重放加电动作。|-
Service and timer roles|服务与定时器角色|Compare a continuously running IOC service with a short reporting job.|比较持续运行IOC服务与短时报告任务。|Scheduling is not used for precise experimental pulse timing.|不用调度器产生精密实验脉冲。|-
Friend handoff|交给朋友使用|Follow open, environment check, lesson, run, save, stop and reopen on a clean setup.|在干净环境完成打开、检查、选课、运行、保存、停止与重开。|Time and failures are measured; untested platforms stay labelled.|记录耗时与失败，未测平台继续明确标记。|-
"""),
"D": ("Drawing, PCB, circuits and RF", "绘图、PCB、电路与RF", "design", "simulation/drawing first; physical design requires component and electrical review", """
Editable schematic|可编辑原理图|Draw a low-voltage teaching circuit with power, reference and net labels.|画低压教学电路，标明电源、参考点与网络名。|Editable source and exported figure remain linked.|可编辑源文件与导出图保持关联。|-
BOM and footprint|BOM与封装|Compare exact part number, symbol pin numbers and footprint dimensions.|核对精确料号、符号引脚编号与封装尺寸。|A visually similar library model is not accepted without checking.|不直接接受外形相似但未核对的库模型。|-
Electrical rule checks|电气规则检查|Run schematic checks and explain each intentional exception.|运行原理图检查并解释每个有意保留的例外。|A clean rule check is not claimed as physical validation.|不把规则检查通过当实物验证。|-
Connector test points|连接器与测试点|Label accessible test points, pin 1 and mating connector in the design.|设计中标出可接近测试点、1脚与配对连接器。|Measurements can be reproduced without guessing a pad.|无需猜测焊盘即可重复测量。|-
Harness and terminals|线束与端子|Create a wire table and connector drawing with both endpoint references.|制作接线表与连接器图，写明两端参考位置。|Wire colour is supplementary, never the only identification.|颜色只是辅助，不是唯一标识。|-
Enclosure fit|外壳装配|Compare a simple mechanical model against actual connector clearances.|把简单机械模型与实际连接器间隙比较。|Cable bend and mounting access are documented.|记录线缆弯曲与安装可达性。|-
RC step model|RC阶跃模型|Simulate an RC step with declared R, C and initial condition.|明确R、C与初值后模拟RC阶跃。|Time constant and measurement assumptions are stated.|写明时间常数与测量假设。|-
MOSFET driver concept|MOSFET驱动概念|Draw a verified low-voltage load driver with gate reference and protection paths.|画经核对的低压负载驱动，标门极参考与保护路径。|A motor is not connected directly to GPIO.|不将电机直接接GPIO。|-
Op-amp limits|运放限制|Compare an amplifier model with supply, common-mode and output swing specifications.|将放大器模型与供电、共模及输出摆幅规格比较。|A mathematically valid gain does not imply reachable output.|数学增益有效不代表输出能达到。|-
RF network analysis|RF网络分析|Study a documented S-parameter dataset with impedance and frequency units.|研究有文档的S参数数据，注明阻抗与频率单位。|Magnitude conventions and calibration plane are explicit.|明确幅度约定与标定参考面。|-
Logic analyzer decode|逻辑分析仪解码|Capture only a verified voltage-compatible low-energy bus and record decoder settings.|仅采集已核对电压兼容的低能总线并记录解码设置。|A decode result is checked against raw transitions.|把解码结果与原始边沿核对。|-
Manufacturing release|制造资料发布检查|Prepare schematic, BOM, layout, drawings and revision checks without ordering or publishing.|准备原理图、BOM、布局、图纸与版本检查，不下单或发布。|Simulation, fabrication and bench acceptance remain separate gates.|模拟、制造与台架验收分开记录。|-
"""),
}

def main():
    groups, cards = [], []
    for prefix, (en, zh, topic, prereq, data) in DATA.items():
        groups.append({"id": prefix, "title": {"en": en, "zh": zh}, "resource_topic": topic,
                       "prerequisite_note": prereq})
        for i, line in enumerate(data.strip().splitlines(), 1):
            fields = line.split("|")
            if len(fields) != 7:
                raise ValueError(line)
            te, tz, ae, az, re, rz, local = fields
            cards.append({"id": f"{prefix}{i:03}", "group": prefix, "title": {"en": te, "zh": tz},
                          "action": {"en": ae, "zh": az}, "expected": {"en": re, "zh": rz},
                          "local_example": None if local == "-" else local,
                          "status": "offline-model-code" if local != "-" else "guided-exercise-unexecuted",
                          "wiring": "not approved by this card", "physical_acceptance": "not performed"})
    if len(cards) != 96 or sum(c["local_example"] is not None for c in cards) != 12:
        raise ValueError("unexpected curriculum count")
    (ROOT / "CURRICULUM.json").write_text(json.dumps({"schema": 1, "groups": groups, "cards": cards}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"cards": len(cards), "local_examples": 12, "groups": len(groups)}))

if __name__ == "__main__":
    main()
