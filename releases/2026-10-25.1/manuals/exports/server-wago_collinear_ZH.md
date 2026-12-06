# 共线束线模拟电源/压力及双向偏转聚焦 CA 桥接

Manual edition 2026-10-25.1. 本版为源审查后的未来集成指南。实际隔离测试、导出页面审查和实物调试属于不同证据类别。

## 此集成用于什么

复用共线束线模拟控制和压力定义，同时隔离双向偏转/聚焦CA桥。

目标命名空间为 `TRAIN:SIM:LEGACY:WAGO_COLLINEAR:`. 替换命名空间用于未来夹具，不表示该族IOC已实现。

## 先获得一个有用结果

使用本版本 `Start_Lab_Studio.command` 打开模拟器，运行相关电源/真空/温度项目并打开保存报告，再运行下方静态/宏检查。在实物适配器受关卡限制时，先得到可重复学习结果。

[从零开始EPICS安装](<future-installation_ZH.md>) · [设备及供应商指南](<purchasing_ZH.md>)

## 入口文件和依赖

| 项目 | 源码观察值 |
|---|---|
| 文件 | 10 |
| 直接记录定义 | 10 |
| 含历史版本的替换行 | 13 |
| 接口 | Modbus TCP + Channel Access |
| 所需依赖 | EPICS Base; asyn; modbus; global_wago_templates; pcaspy; CaChannel; epicsPV |
| 当前实物证据 | 未进行 |

只作文字检查，勿执行下列入口：

- `wago_collinear/st_collinear.cmd`
- `wago_collinear/st_collinear_calc_pressures.cmd`

## 完整本地源文件列表

路径相对于指定epics-servers-main源目录。完整哈希见清单，以下短前缀便于比对。源许可证尚未确认，本指南不分发原始旧源码。

| 文件 | SHA-256 前缀 |
|---|---|
| wago_collinear/adel-values.txt | d3fa218af6b3c3f2 |
| wago_collinear/calc.db | 52981323b286f96e |
| wago_collinear/laser.substitutions | e2e1d4f59116cc63 |
| wago_collinear/local_templates/ai_smooth.template | 84d8c7c604aaee5a |
| wago_collinear/local_templates/valve_interlock.template | a99d1e31614f15c0 |
| wago_collinear/st_collinear.cmd | 5fc4b74698e2b362 |
| wago_collinear/st_collinear_calc_pressures.cmd | b4fad717fd6e24ed |
| wago_collinear/steer_focus/steer_focus_EPICS_functionality.py | 27ff69601616e654 |
| wago_collinear/steer_focus/steer_focus_EPICS_server.py | 15754928b5a10695 |
| wago_collinear/steer_focus/steer_focus_definitions.py | c27b782853d4fba0 |

## 设备特定解释与修复

1. 启动源读取14个AI字，另一设备族却对同一旧逻辑节点读取18个。需核实所有权与真实过程映像，不能直接选较大长度。

2. 压力换算先独立只读；检查规管传递函数、原始电压及有效状态后再使用。calc.db重复HSV字段应明确修复。

3. 偏转/聚焦桥会写下游CA通道，导入或启动可能改变其他IOC。新代码须用替换PV、有限事务和每个实物输出唯一所有者。

4. 用对称/非对称电极夹具测试正逆变换、饱和、无效/过期输入、单通道写失败及STOP；显示逻辑请求和每个物理通道确认值。

## 已就绪、缺少或恢复的内容

原始源：0/1份完整替换文件已展开，1份仍阻塞。宏展开不等于数据库/驱动/实物验证。

只读恢复模板候选：1/1份完整替换文件已展开，0份仍阻塞。宏展开不等于数据库/驱动/实物验证。

采用恢复模板及锁定正式asynRecord的新候选：1/1份完整文件宏展开PASS。完整候选集22/22份通过，产生2788条记录定义。这不替代历史19/22凭据，也不证明已安装驱动版本。

断连配置：`integration/profiles/wago_collinear.json` — `PASS`, 15个未来契约名；断连时读写操作明确拒绝I/O。原生驱动：BLOCKED；实物：未核实。

本族清单发现3条未解决加载声明（3个唯一目标）及2项解析发现。外部Base/模块路径属于前提，缺少本地模板或启动文件需恢复或独立编写替代。

| 原始未解决目标 |
|---|
| $(EPICS_BASE)/dbd/modbusApp.dbd |
| ../global_wago_templates/WAGO_analog_IO.template |
| \<LEGACY_PATH\>/modbus.dbd |

| 发现 | 源/行 | 细节 |
|---|---|---|
| duplicate_record_fields | wago_collinear/calc.db:18 | HSV |
| duplicate_record_fields | wago_collinear/calc.db:44 | HSV |

恢复审查找到19个全局模板候选和5个HPRF源码/补丁候选。所选19个全局模板与比较的同级树一致；这是有限文件比较，不是全树身份或已安装版本保证。

源码变换计算例：采用正向继电器约定，p1=6 V、p2=4 V、line=0 V，则POWER=p1+p2=10 V，ASYM=p1-p2-2*line=2 V。此POWER是电压坐标，不是瓦特，反变换得到6V/4V。离线测试公式，不能按此例连接电极。

修复后重新检查凭据，不得用笼统通过替代阻塞结果；恢复模板可能不同于历史安装版本。

[SOURCE_MACRO_CHECK](<../../integration/evidence/SOURCE_MACRO_CHECK.json>) · [SOURCE_MACRO_RECOVERY_CHECK](<../../integration/evidence/SOURCE_MACRO_RECOVERY_CHECK.json>) · [PINNED_ASYN_CHECK](<../../integration/evidence/SOURCE_PINNED_ASYN_CHECK.json>) · [SERVER_PREFLIGHT](<../../integration/evidence/SERVER_PREFLIGHT.json>)

## 设备身份和连接图

准确WAGO头站与电压AI/AO端子顺序；兼容电源编程/监测接口；独立电压表。偏转/聚焦逻辑变换需核实电极极性及范围。

下图为逻辑接口路径，不是已批准实物接线；连接前填写准确型号/版本、供电、端子、公共端/屏蔽、方向和核实人。

```text
CA client -> isolated IOC -> serialized Modbus TCP owner
                          -> exact WAGO head -> ordered I/O + field feeds + end
                          -> low-energy fixture / independent measured feedback
```

| 接口 | 连接 | 验证 |
|---|---|---|
| 以太网 | IOC至准确WAGO头站 | 唯一所有者、隔离测试端口、不使用旧端点 |
| 系统/现场电源 | 已核实电源域及熔断器 | 计算系统/现场/线圈电流及触点连续性 |
| AI/DI | 已知电压/电流/开关夹具 | 准确端子范围、公共端/屏蔽、极性和状态 |
| AO/DO | 首次仅DMM/模拟负载 | 额定负载、抑制、禁用启动和停止状态 |
| 独立反馈 | 分开的测量监测/限位 | 不可把请求/寄存器回显称实物状态 |

可编辑记录：[CONNECTION_WORKSHEET.csv](<../../integration/reference/CONNECTION_WORKSHEET.csv>). 不从名称推断端子编号或电源轨。

## 观察到的Modbus映射，不是已批准映射

FC/起始/长度为源码字面声明。起始是驱动地址，不是40001显示编号；位功能长度按位，寄存器功能按16位字。数字类型0须按所选modbus版本解释；轮询AO映像回显不是独立实物反馈。

| 源/行 | 逻辑端口 | FC / start / n | 类型/轮询ms | 版本 |
|---|---|---|---|---|
| st_collinear.cmd:36 | Laser_AI | FC4 / 0 / 14 | 0 / 100 | 源 |
| st_collinear.cmd:38 | Laser_AO | FC6 / 0 / 12 | 0 / 1 | 源 |

核实准确模块顺序、可选状态/控制字节、符号、位/字顺序、比例、看门狗和上电行为。表中任何行均不批准实物写入。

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

Manual ID: `server-wago_collinear`. 完整输入和SHA-256见集成手册目录；源码、依赖或证据变化后重新生成。

[Integration catalogue](<../../integration/MANUAL_CATALOGUE.json>) · [Source audit](<../../integration/SERVER_SOURCE_INVENTORY.json>)
