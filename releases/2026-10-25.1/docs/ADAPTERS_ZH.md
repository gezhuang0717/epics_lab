# 实验室适配器基础

发布版 2026-10-23.1。本指南介绍 `epics_lab/adapters.py` 与 `examples/adapters.json`。

## 包含什么

这些 API 为 B9 各类设备提供可用的离线模型与数据边界，只使用 Python 标准库。导入模块不会打开套接字、导入厂商 IOC、启动线程或子进程，也不会联系仪器。原生 EPICS、CAN 和 SNMP 条目说明后续接入条件，未提供真实通信传输。

| API | 可用行为 | 证据边界 |
|---|---|---|
| `OwnedSession` | 明确连接、进程内单一所有者、单个待处理操作、截止时间和代次令牌 | 离线会话逻辑；此处未实现跨进程所有权 |
| `SimulatedProcessIO` | 虚拟过程映像、阀/泵/流量请求和压力响应 | 教学模型；地址不是 WAGO 实物过程映像 |
| `SimulatedSCPI` | 单通道 33120A 与双通道 33500 能力、通道设置和复位 | 函数发生器模型；未实现 SCPI 传输 |
| `NativeEPICSContract` | 不可变配置标识和明确 PV 列表；始终断开 | 读写均抛出 `CapabilityError` |
| `AcquisitionService` | 有界事件采集、二进制保存和校验后重开 | 离线数据服务；不是 TDC 或定时驱动 |
| `SimulatedMotionCamera` | 有界轴运动、停止/重连行为和确定性 PGM 图像 | 模拟位置/图像；没有回零或相机驱动 |
| `RunBundleReference` | 对已有清单和文件的只读、校验引用 | 不修改现有扫描或分析应用 |
| `NumericalJob` | 明确步进的衰减模型进度、完成和取消 | 不运行外部求解器、shell 命令或任意程序 |

`integration_status()` 以结构化数据提供这些区别。CAN、SNMP 保持 `BLOCKED_PHYSICAL_PROFILE`；原生 EPICS 为 `DISCONNECTED_CONTRACT`。

## 如何使用

在 `/Volumes/PSSD/codex/epics/releases/2026-10-23.1` 中使用该发布版选定的 Python 解释器。以下脚本只在发布版内部创建一个新的示例运行。若输出名称已存在，另选名称。

```sh
python - <<'PY'
from pathlib import Path
from epics_lab.adapters import AcquisitionEvent, AcquisitionService, SimulatedProcessIO

plant = SimulatedProcessIO("SIM:EXAMPLE:VACUUM")
plant.connect()
plant.write("PUMP", True)
print(plant.step(1.0))
plant.disconnect()

acquisition = AcquisitionService(max_events=2)
acquisition.start()
acquisition.append(AcquisitionEvent(9007199254740993, 1000000001, 0))
acquisition.append(AcquisitionEvent(9007199254740994, 1000000002, 1))
acquisition.stop()
output = Path("outputs/adapter-example")
print(acquisition.save(output))
assert AcquisitionService.reopen(output) == acquisition.events
PY
```

复现专项测试：

```sh
PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -p test_adapters.py -v
```

测试在发布版 `tests` 目录下创建临时文件，完成后清除临时目录，覆盖重复所有权、命令串行化、过期回复、重连、限值、型号差异、精确 uint64 保存、数据损坏、记录失败、停止、不可变文件访问和任务取消。首次开发检查发现 macOS `/var` 与 `/private/var` 的测试路径比较问题，已改为比较解析后的路径。最终解释器和实际结果见根验证记录；本指南不宣称实物通过。

### 连接与命令生命周期

```python
from epics_lab.adapters import OwnedSession, StaleReplyError

session = OwnedSession("SIM:SHARED:DEVICE")
session.connect()
token = session.begin("set-frequency", timeout=0.5)
session.complete(token)
session.disconnect()
```

`begin()` 允许 0.001–60 秒；已有操作待处理时拒绝新操作。截止时间到后可启动新命令，旧令牌无法确认新命令。断连作废待处理令牌并增加代次。重连清空确认，不保留命令队列。应调用适配器的 `connect()`/`disconnect()`，以便同时应用模拟输出复位。

所有权只在当前进程内有效。实物驱动仍需操作系统或服务层所有权、有界 I/O、明确取消和相应通信测试。`OwnedSession` 不能中断阻塞的第三方函数，也不证明实时定时性能。

### 虚拟过程 I/O 与真空/气体

| 虚拟地址 | 名称 | 方向 | 单位与范围 |
|---|---|---|---|
| 0 | `PRESSURE` | 模型输入 | mbar，0–1000 |
| 1 | `VALVE` | 请求 | 布尔值 |
| 2 | `PUMP` | 请求 | 布尔值 |
| 3 | `FLOW` | 请求 | sccm，0–10 |
| 4 | `TEMPERATURE` | 模型输入 | degC，本固定场景为 22 |

这些虚构地址只演示过程映像概念。模型为：

`p_next = p + (p_target - p) * (1 - exp(-dt / 1 s))`。

泵运行时基础目标为 `1e-6 mbar`，否则为 `0.001 mbar`。开阀再增加 `0.001 mbar/sccm × flow`。`step()` 允许 0–10 秒。这是示意集总响应，不含流导、气负载、泵曲线或校准结论。断连与重连均复位全部输出请求。

接入 WAGO 实物前，记录控制器及固件、按顺序排列的端子型号、过程映像偏移、位/字打包、端序、比例换算、电源、接地、输入输出电平及独立保护。用另行审查的具体型号映像替换本虚拟映像，不能将它上传到控制器。

### 仪器型号能力

```python
from epics_lab.adapters import SimulatedSCPI

generator = SimulatedSCPI("33500", "SIM:BENCH:GENERATOR")
generator.connect()
generator.set_value(1, "frequency_hz", 1200.0)
generator.set_value(2, "amplitude_vpp", 0.5)
generator.set_value(2, "output_enabled", True)
print(generator.snapshot(2))
generator.disconnect()
```

33500 模型有两个逻辑通道，共用一个会话所有者。33120A 模型只有一个通道，没有输出使能操作；`output_enabled` 为 `None`。尝试该操作会抛出 `CapabilityError`。零幅度请求不能证明实物隔离。

两个配置均有意采用教学限值 0.001–1,000,000 Hz、0–10 Vpp，不代表厂商完整工作范围。断连/重连恢复模拟初值，不重放使能请求。磁铁电源和其他 SCPI 仪器需要各自的型号/能力定义，不能继承函数发生器控制。

### 采集与原始数据格式

`AcquisitionEvent` 接受精确整数：事件编号、时间戳为无符号 64 位，通道为无符号 32 位。拒绝布尔值和浮点替代值。事件编号严格递增，时间戳不递减。每个服务只启动一次，最多保留 100,000 个事件，超出容量时停止。保存要求已停止且目标目录不存在，绝不覆盖已有输出。

`events.bin` 是新的格式：小端 `<QQI`，每事件 20 字节。`acquisition.json` 记录 `epics-lab-acquisition/1`、数量、字节数和 SHA-256。最后事件编号还用十进制字符串表示，避免 JavaScript 整数精度限制。重开检查数量、长度、哈希和顺序。保存错误向调用者传递；中断保存留下的部分目录是失败证据，不能当作已接受运行。

本服务不转换 GSI/MCS/RoentDek/Swabian 数据。保留原始文件及各自整数/定时语义，后续增加针对格式且单独测试的读取器。EPICS 宜发布控制、状态、计数和文件引用，不逐事件传输。

### 运动与图像

模拟轴目标为 −10 至 +10 mm，速度 0.01–5 mm/s，更新间隔 0–1 s。`stop()` 保持当前模拟位置；重连也保持此位置，不继续先前目标。`capture()` 返回 PGM-P5 字节串，最大 256×256 像素，需要时明确保存。图像为确定性高斯光斑，其水平中心随模拟轴移动，不是光学校准。

实物运动需核实行程、回零、限位开关、驱动模式、停止距离和所有权。实物相机需核实设备身份、曝光/触发语义，并采用独立图像通道。

### 现有扫描器、分析与数值任务

用 `RunBundleReference.open(directory, manifest_name="manifest.json")` 打开已有结果；采用 `run.json` 的应用可明确传入该文件名。清单必须为不超过 1 MB 的 JSON 对象，引用固定其 SHA-256。`manifest()` 拒绝后续变化；`file(relative_path, expected_sha256)` 只允许包内文件，并校验字节。相对路径和解析后的符号链接不能越出运行包。API 返回路径和新读取的清单数据，绝不导入或编辑 Mulberry、PyMassScanner、TrapLab、Cloudberry 或 GSI studios。

`NumericalJob` 是小型生命周期示例，解析计算 `N/N0 = exp(-rate × t)`。参数为 1–100,000 步、1 µs–10 s 步长、0–1000 s⁻¹ 衰减率；每次 `advance()` 请求 1–1000 步。完成或取消后不能重启。SIMION 等许可/外部求解器需独立有界运行器，并保留各自资源所有权与证据。

## 为什么采用这些边界

既有来源体现了设备元数据、模拟对象、IOC 发布与用户界面的有用分离。新模型保留这些架构思路，使用独立 `SIM:` 资源标识；不导入正式 PV 数据库、主机名、启动脚本或来源代码。未来复制具体实现前仍需审查许可。

以下文件于 2026-10-23 静态阅读，未执行来源模块。哈希只标识这些文件，不能证明整棵目录相同。

| 来源文件 | 检查思路 | SHA-256 |
|---|---|---|
| `/Users/zhuang/Downloads/labctl/labctl/facility.py` | 单位/限值、后端边界、设置和读取字段分离 | `4f26dc2d030525c4b2fe67f59a76716f7aefc111eaea738fe2bc783f282f79a4` |
| `/Users/zhuang/Downloads/labctl/labctl/ioc/sim_ioc.py` | 设备配置驱动的模拟 PV 发布 | `dc2c0d25dca55e3c237c0e02bf0a24833f33618c22db094572c7078206dd18d5` |
| `/Users/zhuang/Downloads/brif-lab-controls/ioc/sim_ioc.py` | 对象模型与 IOC 分离；正式名称和发现配置风险 | `04b492b8eee0603d1fa7ce3d4d63044deecc0233bfb89f52c8953b868941e695` |
| `/Volumes/PSSD/codex/1_codes_IGISOL_control-gitlab/rf-generator-driver-2026-main/rf_gen_driver.py` | 双逻辑通道共享实物会话；型号输出能力不同 | `0a4995018e6080b7c502928488bed0824a6fc76ef5d80060ed4c3453f5c7a787` |
| `/Volumes/PSSD/codex/1_codes_IGISOL_control-gitlab/magnet-epics-python-drivers-main/sm6000_ioc.py` | 单工作线程拥有连接；写队列与测量/设定分离 | `53875ff49c8b8ae45d2e10976740fceb0b9af8440f763f8b28706b2db4784e0b` |

这些静态发现指导新的离线实现。来源注释中的历史仪器测试仍只是历史声明。真实协议验收、实测回读、操作者易用性和实物调试分别待完成。
