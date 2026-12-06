# 离子阱/平台/引出 I/O、偏转和弯转计算

Manual edition 2026-10-25.1. 本版为源审查后的未来集成指南。实际隔离测试、导出页面审查和实物调试属于不同证据类别。

## 此集成用于什么

在明确共享节点所有权下映射离子阱/平台/引出模拟控制及弯转/压力计算。

目标命名空间为 `TRAIN:SIM:LEGACY:WAGO_TRAP:`. 替换命名空间用于未来夹具，不表示该族IOC已实现。

## 先获得一个有用结果

使用本版本 `Start_Lab_Studio.command` 打开模拟器，运行相关电源/真空/温度项目并打开保存报告，再运行下方静态/宏检查。在实物适配器受关卡限制时，先得到可重复学习结果。

[从零开始EPICS安装](<future-installation_ZH.md>) · [设备及供应商指南](<purchasing_ZH.md>)

## 入口文件和依赖

| 项目 | 源码观察值 |
|---|---|
| 文件 | 22 |
| 直接记录定义 | 28 |
| 含历史版本的替换行 | 44 |
| 接口 | Modbus TCP |
| 所需依赖 | EPICS Base; asyn; modbus; global_wago_templates |
| 当前实物证据 | 未进行 |

只作文字检查，勿执行下列入口：

- `wago_trap/st.cmd`
- `wago_trap/st_bk.cmd`

## 完整本地源文件列表

路径相对于指定epics-servers-main源目录。完整哈希见清单，以下短前缀便于比对。源许可证尚未确认，本指南不分发原始旧源码。

| 文件 | SHA-256 前缀 |
|---|---|
| wago_trap/adel-values.txt | ff852655e2771eaf |
| wago_trap/alias.db | a94ee96d0640c752 |
| wago_trap/pid.txt | 497809d49fdee963 |
| wago_trap/pressure_calib.db | 8782cfa91d784580 |
| wago_trap/st.cmd | 9ae824eb89dad542 |
| wago_trap/st_bk.cmd | 22b2d9e17d3f3d91 |
| wago_trap/templates/ai.template | 7224d1e76b3be9dc |
| wago_trap/templates/ai_average.template | e93a298e44b8913c |
| wago_trap/templates/ai_smooth.template | 84d8c7c604aaee5a |
| wago_trap/templates/ai_smooth_for_keithley.template | 3ea0cc1554e54d6a |
| wago_trap/templates/ai_wago_alarms.template | a64cd022bbe0934b |
| wago_trap/templates/ao.template | d469cbbdb931d88e |
| wago_trap/templates/ao_wago_alarms.template | 6cb2843b43406fa3 |
| wago_trap/templates/asynRecord.template | 294e934f65baec29 |
| wago_trap/templates/bi_bit.template | 0736bbb48f1fb783 |
| wago_trap/templates/bi_word.template | 9e95ea1e73293e41 |
| wago_trap/templates/bo_bit.template | 0312093f865d34e2 |
| wago_trap/templates/bo_bit_with_HIGH.template | 247a9a4b3dce079e |
| wago_trap/templates/wago_ai.template | 7224d1e76b3be9dc |
| wago_trap/templates/wago_ao.template | 66d808731afec513 |
| wago_trap/trap.substitutions | bcb69ba17faae6af |
| wago_trap/trapbend.db | bfc4173578cc0649 |

## 设备特定解释与修复

1. st.cmd与st_bk.cmd是不同历史映射，不得合并通道数。观察映射表保留每个源位置，区分版本。

2. 对称/非对称模拟模板和trapbend计算须用已知极性/比例夹具验证。数学反演不是磁场或电极电压实测。

3. 压力校准和电流平滑保留旧系数及平均行为，核实单位及滤波后来源时间戳，不能把过期输入当新测量。

4. 先测一个模拟输入，再测一个低能模拟输出、弯转派生值、输出钳位、共享传输冲突、STOP、重连和重启。隔离获批前平台电源保持实物断开。

## 已就绪、缺少或恢复的内容

原始源：0/1份完整替换文件已展开，1份仍阻塞。宏展开不等于数据库/驱动/实物验证。

只读恢复模板候选：1/1份完整替换文件已展开，0份仍阻塞。宏展开不等于数据库/驱动/实物验证。

采用恢复模板及锁定正式asynRecord的新候选：1/1份完整文件宏展开PASS。完整候选集22/22份通过，产生2788条记录定义。这不替代历史19/22凭据，也不证明已安装驱动版本。

断连配置：`integration/profiles/wago_trap.json` — `PASS`, 28个未来契约名；断连时读写操作明确拒绝I/O。原生驱动：BLOCKED；实物：未核实。

本族清单发现6条未解决加载声明（5个唯一目标）及0项解析发现。外部Base/模块路径属于前提，缺少本地模板或启动文件需恢复或独立编写替代。

| 原始未解决目标 |
|---|
| $(EPICS_BASE)/dbd/modbusApp.dbd |
| ../global_wago_templates/WAGO_analog_IO.template |
| ../global_wago_templates/WAGO_analog_IO_asym.template |
| ../global_wago_templates/ai_average_v2.template |
| ../global_wago_templates/bo_bit_with_HIGH.template |

恢复审查找到19个全局模板候选和5个HPRF源码/补丁候选。所选19个全局模板与比较的同级树一致；这是有限文件比较，不是全树身份或已安装版本保证。

修复后重新检查凭据，不得用笼统通过替代阻塞结果；恢复模板可能不同于历史安装版本。

[SOURCE_MACRO_CHECK](<../../integration/evidence/SOURCE_MACRO_CHECK.json>) · [SOURCE_MACRO_RECOVERY_CHECK](<../../integration/evidence/SOURCE_MACRO_RECOVERY_CHECK.json>) · [PINNED_ASYN_CHECK](<../../integration/evidence/SOURCE_PINNED_ASYN_CHECK.json>) · [SERVER_PREFLIGHT](<../../integration/evidence/SERVER_PREFLIGHT.json>)

## 设备身份和连接图

清点平台/引出WAGO节点、电源编程/监测通道、规管及接地/隔离。电极/磁铁传递函数依赖具体设备。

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
| st.cmd:31 | Trap_AI | FC4 / 0 / 16 | 0 / 100 | 源 |
| st.cmd:32 | Trap_AO | FC6 / 0 / 8 | 0 / 1 | 源 |
| st.cmd:33 | Trap_DO | FC5 / 0 / 8 | 0 / 1 | 源 |
| st.cmd:35 | Trap_platform_AI | FC4 / 0 / 12 | 0 / 100 | 源 |
| st.cmd:36 | Trap_platform_AO | FC6 / 0 / 8 | 0 / 1 | 源 |
| st.cmd:37 | Trap_platform_DO | FC5 / 0 / 4 | 0 / 1 | 源 |
| st.cmd:39 | TrapExt_DI | FC2 / 0 / 2 | 0 / 100 | 源 |
| st.cmd:40 | TrapExt_DO | FC5 / 0 / 12 | 0 / 1 | 源 |
| st.cmd:41 | TrapExt_AI | FC4 / 0 / 22 | 0 / 100 | 源 |
| st.cmd:42 | TrapExt_AO | FC6 / 0 / 12 | 0 / 1 | 源 |
| st_bk.cmd:31 | Trap_AI | FC4 / 0 / 12 | 0 / 100 | 历史 |
| st_bk.cmd:32 | Trap_AO | FC6 / 0 / 8 | 0 / 1 | 历史 |
| st_bk.cmd:33 | Trap_DO | FC5 / 0 / 8 | 0 / 1 | 历史 |
| st_bk.cmd:35 | Trap_platform_AI | FC4 / 0 / 12 | 0 / 100 | 历史 |
| st_bk.cmd:36 | Trap_platform_AO | FC6 / 0 / 8 | 0 / 1 | 历史 |
| st_bk.cmd:37 | Trap_platform_DO | FC5 / 0 / 4 | 0 / 1 | 历史 |
| st_bk.cmd:39 | TrapExt_DI | FC2 / 0 / 2 | 0 / 100 | 历史 |
| st_bk.cmd:40 | TrapExt_DO | FC5 / 0 / 12 | 0 / 1 | 历史 |
| st_bk.cmd:41 | TrapExt_AI | FC4 / 0 / 22 | 0 / 100 | 历史 |
| st_bk.cmd:42 | TrapExt_AO | FC6 / 0 / 12 | 0 / 1 | 历史 |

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

Manual ID: `server-wago_trap`. 完整输入和SHA-256见集成手册目录；源码、依赖或证据变化后重新生成。

[Integration catalogue](<../../integration/MANUAL_CATALOGUE.json>) · [Source audit](<../../integration/SERVER_SOURCE_INVENTORY.json>)
