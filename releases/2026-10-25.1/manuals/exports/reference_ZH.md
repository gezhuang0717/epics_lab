# 设备、协议与 PV 参考

手册版本 2026-10-25.1。本手册用于模拟学习与参考。实际 IOC/客户端检查、文档页面检查与实物调试各自保留独立证据，请查阅当前交接和验证记录。合成模型观察与 ACK 不是独立实物测量。

## 5 设备协议与 PV 参考

可移植权威目录为 `epics_lab/data/cases.json`，课程和网站表格均由其生成。教学配置不得包含生产实验室 PV 名称和端点。命名空间形式为 `TRAIN:SIM:KIT:<case>:`，未来预留 `TRAIN:HW:KIT:<case>:`。本版拒绝尚未支持的硬件配置。

后缀统一大写，数值附带单位和配置限值。不能假设每个仪器型号都有输出使能命令，能力差异应在适配器型号配置中明确。WAGO 实物集成需要准确控制器、端子顺序、寄存器映射与过程映像，通用 Modbus 示例不是已调试映射。

IOC 管理有界请求流，迟到应答不能确认较新的命令。重启和重连不能回放输出使能或运动命令。每个实物连接将由一个所有者管理，串行执行有超时操作。当前模拟行为与未来实物保证应分别验证。

## 套件公共 PV 契约

## DEVICE COMMON

| 后缀 | 类型 | 访问 | 单位 | 含义与限值 |
| --- | --- | --- | --- | --- |
| `MODE` | string | ro |  | sample |
| `CONNECTED` | enum | ro |  | sample |
| `QUALITY` | string | ro |  | sample |
| `TIMESTAMP` | string | ro | UTC | sample |
| `AGE` | float | ro | s | sample |
| `HEARTBEAT` | integer | ro | count | sample |
| `ERROR:CODE` | integer | ro |  | sample |
| `ERROR:TEXT` | string | ro |  | sample |
| `SAMPLE:PERIOD` | float | rw | s | configured parameter 0.05 .. 10 |
| `STALE:AFTER` | float | rw | s | configured parameter 0.1 .. 60 |
| `ACQ:ENABLE` | enum | rw |  | configured parameter 0 .. 1 |

## OUTPUT COMMON

| 后缀 | 类型 | 访问 | 单位 | 含义与限值 |
| --- | --- | --- | --- | --- |
| `ENABLE` | enum | wo |  | command 0 .. 1 |
| `STOP` | enum | wo |  | command 0 .. 1 |
| `ENABLED` | enum | ro |  | driver ack |
| `STOP:ACK` | enum | ro |  | driver ack |
| `READBACK:KIND` | string | ro |  | sample |

## SIMULATOR CONTROLS

| 后缀 | 类型 | 访问 | 单位 | 含义与限值 |
| --- | --- | --- | --- | --- |
| `SIM:INPUT` | float | rw | fixture | -1000000 .. 1000000 |
| `SIM:FAULT` | string | rw |  | ASCII ≤39 chars |
| `SIM:DELAY` | float | rw | s | 0 .. 5 |
| `SIM:PRESS` | enum | wo |  | 0 .. 1 |

## 真空与气体

`TRAIN:SIM:LAB:VACUUM:`



| 后缀 | 类型 | 访问 | 单位 | 限值 |
| --- | --- | --- | --- | --- |
| `MODE` | string | ro | 1 |  |
| `CONNECTED` | int | ro | 1 |  |
| `OUTPUT:ENABLE` | int | rw | 1 | 0 … 1 |
| `OUTPUT:ENABLED` | int | ro | 1 |  |
| `STOP` | int | rw | 1 | 0 … 1 |
| `STOP:ACK` | int | ro | 1 |  |
| `FAULT:MODE` | int | rw | 1 | 0 … 2 |
| `QUALITY` | string | ro | 1 |  |
| `DATA:AGE` | float | ro | s |  |
| `TIMESTAMP` | float | ro | s |  |
| `HEARTBEAT` | int | ro | 1 |  |
| `ERROR:TEXT` | string | ro | 1 |  |
| `PUMP:CMD` | int | rw | 1 | 0 … 1 |
| `VALVE:CMD` | int | rw | 1 | 0 … 1 |
| `FLOW:CMD` | float | rw | sccm | 0 … 10 |
| `LEAK:CMD` | float | rw | mbar | 0 … 0.01 |
| `PUMP:ACK` | int | ro | 1 |  |
| `VALVE:ACK` | int | ro | 1 |  |
| `FLOW:ACK` | float | ro | sccm |  |
| `PRESSURE:RB` | float | ro | mbar |  |

## 直流电源与限流

`TRAIN:SIM:LAB:SUPPLY:`



| 后缀 | 类型 | 访问 | 单位 | 限值 |
| --- | --- | --- | --- | --- |
| `MODE` | string | ro | 1 |  |
| `CONNECTED` | int | ro | 1 |  |
| `OUTPUT:ENABLE` | int | rw | 1 | 0 … 1 |
| `OUTPUT:ENABLED` | int | ro | 1 |  |
| `STOP` | int | rw | 1 | 0 … 1 |
| `STOP:ACK` | int | ro | 1 |  |
| `FAULT:MODE` | int | rw | 1 | 0 … 2 |
| `QUALITY` | string | ro | 1 |  |
| `DATA:AGE` | float | ro | s |  |
| `TIMESTAMP` | float | ro | s |  |
| `HEARTBEAT` | int | ro | 1 |  |
| `ERROR:TEXT` | string | ro | 1 |  |
| `VOLTAGE:CMD` | float | rw | V | 0 … 30 |
| `CURRENT:LIMIT` | float | rw | A | 0.01 … 3 |
| `LOAD:OHM` | float | rw | ohm | 1 … 1000 |
| `RAMP:RATE` | float | rw | V/s | 0.05 … 30 |
| `VOLTAGE:ACK` | float | ro | V |  |
| `VOLTAGE:RB` | float | ro | V |  |
| `CURRENT:RB` | float | ro | A |  |
| `POWER:RB` | float | ro | W |  |
| `REGULATION` | string | ro | 1 |  |

## 温度控制器

`TRAIN:SIM:LAB:THERMAL:`



| 后缀 | 类型 | 访问 | 单位 | 限值 |
| --- | --- | --- | --- | --- |
| `MODE` | string | ro | 1 |  |
| `CONNECTED` | int | ro | 1 |  |
| `OUTPUT:ENABLE` | int | rw | 1 | 0 … 1 |
| `OUTPUT:ENABLED` | int | ro | 1 |  |
| `STOP` | int | rw | 1 | 0 … 1 |
| `STOP:ACK` | int | ro | 1 |  |
| `FAULT:MODE` | int | rw | 1 | 0 … 2 |
| `QUALITY` | string | ro | 1 |  |
| `DATA:AGE` | float | ro | s |  |
| `TIMESTAMP` | float | ro | s |  |
| `HEARTBEAT` | int | ro | 1 |  |
| `ERROR:TEXT` | string | ro | 1 |  |
| `SETPOINT:CMD` | float | rw | degC | 22 … 65 |
| `DISTURBANCE:CMD` | float | rw | degC/s | -0.5 … 0.5 |
| `KP:CMD` | float | rw | %/degC | 1 … 30 |
| `KI:CMD` | float | rw | %/(degC*s); CA %/C/s (scale 1) | 0 … 5 |
| `SETPOINT:ACK` | float | ro | degC |  |
| `TEMP:RB` | float | ro | degC |  |
| `HEATER:RB` | float | ro | % |  |
| `ERROR:RB` | float | ro | degC |  |
| `INTEGRAL:RB` | float | ro | % |  |

各套件手册包含每个案例的专用 PV 表、有名称的请求、范围、公式和源码观察。三个实验室设备族手册包含全部九个预设，三个 Studio 项目手册包含完整阶段定义。硬件前缀仍为预留。

## 来源与更新记录

手册 ID：`reference`。来源哈希随本 ID 保存在[目录](<../CATALOGUE.json>)。修改下列已维护来源或代码元数据后重建；不能通过修改生成手册来改变设备行为。

- `docs/content/HANDBOOK_ZH.md`
- `docs/content/STUDIO_SETUP_ZH.md`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/lab_models.py`
- `tools/manual_content.py`
