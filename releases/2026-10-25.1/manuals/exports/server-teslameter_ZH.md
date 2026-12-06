# RBD 微微安计 CA 服务及独立未确认的 VISA 特斯拉计探测脚本

Manual edition 2026-10-25.1. 本版为源审查后的未来集成指南。实际隔离测试、导出页面审查和实物调试属于不同证据类别。

## 此集成用于什么

将RBD式微微安计CA桥与另一个未完成VISA特斯拉计探测脚本分开。

目标命名空间为 `TRAIN:SIM:LEGACY:TESLAMETER:`. 替换命名空间用于未来夹具，不表示该族IOC已实现。

## 先获得一个有用结果

使用本版本 `Start_Lab_Studio.command` 打开模拟器，运行相关电源/真空/温度项目并打开保存报告，再运行下方静态/宏检查。在实物适配器受关卡限制时，先得到可重复学习结果。

[从零开始EPICS安装](<future-installation_ZH.md>) · [设备及供应商指南](<purchasing_ZH.md>)

## 入口文件和依赖

| 项目 | 源码观察值 |
|---|---|
| 文件 | 3 |
| 直接记录定义 | 0 |
| 含历史版本的替换行 | 0 |
| 接口 | RS232 VISA ASRL, separate TCPIP VISA candidate |
| 所需依赖 | Python; pcaspy; numpy; PyVISA; working VISA backend |
| 当前实物证据 | 未进行 |

本族没有IOC启动文件；Python桥入口或替换定义仍需显式配置适配器。

## 完整本地源文件列表

路径相对于指定epics-servers-main源目录。完整哈希见清单，以下短前缀便于比对。源许可证尚未确认，本指南不分发原始旧源码。

| 文件 | SHA-256 前缀 |
|---|---|
| teslameter/pcaspy_picoammeter.py | 93e8f681b6c078a6 |
| teslameter/picoammeter.py | 7a4dcc05d00cc245 |
| teslameter/teslaing.py | 7a46155200aca17f |

## 设备特定解释与修复

1. picoammeter.py在导入时创建VISA ResourceManager，构造时打开串口并改变滤波/量程/间隔；teslaing.py在导入时打开网络资源。只作文字检查。

2. 电流解析假定逗号分隔及已知单位前缀。测试空/短/错误行、未知单位、纯A、负数和过量程，不能发布貌似合理的旧电流。

3. 桥仅声明Current和Filter，却映射额外Range/Interval设置器；需修复写返回/错误处理、队列增长及关闭。循环运行不等于设备验收。

4. 先用假VISA对象。57600波特率/CRLF须按准确设备核实，再测试只读身份、电流换算、有界队列、故障告警、关闭/STOP及重开不写配置。

## 已就绪、缺少或恢复的内容

原始源：没有适用的替换文件展开。

只读恢复模板候选：没有适用的替换文件展开。

断连配置：`integration/profiles/teslameter.json` — `PASS`, 2个未来契约名；断连时读写操作明确拒绝I/O。原生驱动：BLOCKED；实物：未核实。

本族清单发现0条未解决加载声明（0个唯一目标）及0项解析发现。外部Base/模块路径属于前提，缺少本地模板或启动文件需恢复或独立编写替代。

恢复审查找到19个全局模板候选和5个HPRF源码/补丁候选。所选19个全局模板与比较的同级树一致；这是有限文件比较，不是全树身份或已安装版本保证。

声明的初始Current=0.001A是占位值，不是测量样本；完整有效仪器回复前应发布无效/尚未采样。

修复后重新检查凭据，不得用笼统通过替代阻塞结果；恢复模板可能不同于历史安装版本。

[SOURCE_MACRO_CHECK](<../../integration/evidence/SOURCE_MACRO_CHECK.json>) · [SOURCE_MACRO_RECOVERY_CHECK](<../../integration/evidence/SOURCE_MACRO_RECOVERY_CHECK.json>) · [PINNED_ASYN_CHECK](<../../integration/evidence/SOURCE_PINNED_ASYN_CHECK.json>) · [SERVER_PREFLIGHT](<../../integration/evidence/SERVER_PREFLIGHT.json>)

## 设备身份和连接图

确认真实微微安计、量程、串口/电缆、VISA后端及有保护的低电流参考源。特斯拉计型号未核实，不能按文件名购买磁场探头。

下图为逻辑接口路径，不是已批准实物接线；连接前填写准确型号/版本、供电、端子、公共端/屏蔽、方向和核实人。

```text
CA client -> serialized picoammeter service -> fake VISA/RS232 resource
                                           -> identified picoammeter -> current fixture
Separate future service -> identified teslameter/probe (not implemented)
```

| 接口 | 连接 | 验证 |
|---|---|---|
| 串口 | 准确微微安计至隔离适配器 | 确认连接器、波特率及命令协议 |
| 电流输入 | 有保护参考源 | 确认输入合规/过载，不连接高压 |
| VISA后端 | 先用配置的假资源 | 禁止导入时发现/打开资源 |
| 特斯拉计 | 另行确认探头/仪器 | 未确定等同型号 |

可编辑记录：[CONNECTION_WORKSHEET.csv](<../../integration/reference/CONNECTION_WORKSHEET.csv>). 不从名称推断端子编号或电源轨。

## 协议与地址约定

本族没有Modbus映射。应按上文型号特定字节、VISA或RF约定；缺少所需过程映像时按真实节点建立。记录请求、完整回复、超时、报文/状态、单位换算和通道所有权。

## 从零开始构建与离线检查

在版本目录运行。下列命令使用已安装正式EPICS `msi` 宏展开器，不启动IOC或执行启动文件。原始展开内容保留私有，生成摘要已脱敏。

```sh
cd /Volumes/PSSD/codex/epics/releases/2026-10-25.1
../../runtime/py312/bin/python -B integration/tools/check_sources.py
../../runtime/py312/bin/python -B integration/tools/check_with_asyn_template.py
../../runtime/py312/bin/python -B integration/tools/preflight_servers.py
```

预期：第一项保留原始/恢复的展开及阻塞数量；锁定asyn候选22/22份宏文件通过；预检12个断连契约通过且必须拒绝读写。这些均不代表全部设备PASS。查看本族行，不能转移其他族通过证据；原始源不变。

1. 阅读未来安装指南，确认准确Base/asyn/modbus/StreamDevice或Python依赖链及架构。

2. 在本项目新建禁用配置，替换训练命名空间、本地夹具端点和明确有限超时，删除生产路径、启动数值及自动输出恢复。

3. 按恢复凭据解决原始缺模板，检查源哈希、宏名、列数及有效展开数据库，仅在新工作副本中修复。

4. 仅用所需驱动构建最小IOC，列出注册命令并加载只读数据库；未知命令/字段或未解决宏均为失败。

5. 连接本族本地假传输，执行上文正常与故障夹具，记录CA值、来源时间戳、质量、请求ID、确认ID及独立已知夹具值。

6. 上述检查后才创建型号特定实物调试配置；接线表及测量验收完成前实物输出保持禁用。

## 实物调试验收

下表是验收要求，不是已完成结果。运行前按真实设备规格确定数值容差和安全状态期限。

| 案例 | 所需观察 | 实物状态 |
|---|---|---|
| 身份和接线 | 型号/版本/序列号、端子顺序、固件、电源/极性、电缆图、量程、隔离及核实人 | 未核实 |
| 只读已知输入 | 至少3个已知夹具点，比较原始/工程值及批准容差 | 未运行 |
| 无效/过期/断连 | 质量无效，禁止依赖的新输出请求，不得缓存GOOD许可 | 未运行 |
| 显式低能输出 | 仅操作使能后执行，独立测量真实输出含钳位/限制 | 未运行 |
| STOP/取消/超时 | 有限停止、命令队列清空、实测非活动态，明确报告未确认停止 | 未运行 |
| 重连/重启/重开 | 不自动使能、运动、脉冲或带能重放；结果只读重开 | 未运行 |
| 记录/回退 | 配置/源哈希、时间戳、采样/命令日志、独立参考、容差、操作人/日期及旧正常配置 | 未运行 |

## 排障及完成边界

未知IOC命令：检查可执行程序DBD/注册函数/库版本，模板不能生成缺少的驱动。缺少模板：查看源/依赖清单及恢复候选凭据。数值错误：先比较原始字节/寄存器、状态、比例和独立参考，再修改校准。反复超时：停止写入，检查实物传输设置及过期状态，不自动重复上一输出。

本指南完成表示该族有可追溯集成规范及检查路径，不表示实物支持已完成。保留失败运行、旧正常版本和准确配置。

## 来源与更新记录

Manual ID: `server-teslameter`. 完整输入和SHA-256见集成手册目录；源码、依赖或证据变化后重新生成。

[Integration catalogue](<../../integration/MANUAL_CATALOGUE.json>) · [Source audit](<../../integration/SERVER_SOURCE_INVENTORY.json>)
