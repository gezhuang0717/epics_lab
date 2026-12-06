# 前端/SPIG/过渡腔/切换束线真空、电源和联锁逻辑

Manual edition 2026-10-25.1. 本版为源审查后的未来集成指南。实际隔离测试、导出页面审查和实物调试属于不同证据类别。

## 此集成用于什么

把前端、转换场、真空、阀门及电源定义整理为明确的过程I/O所有权组。

目标命名空间为 `TRAIN:SIM:LEGACY:WAGO_FRONTEND:`. 替换命名空间用于未来夹具，不表示该族IOC已实现。

## 先获得一个有用结果

使用本版本 `Start_Lab_Studio.command` 打开模拟器，运行相关电源/真空/温度项目并打开保存报告，再运行下方静态/宏检查。在实物适配器受关卡限制时，先得到可重复学习结果。

[从零开始EPICS安装](<future-installation_ZH.md>) · [设备及供应商指南](<purchasing_ZH.md>)

## 入口文件和依赖

| 项目 | 源码观察值 |
|---|---|
| 文件 | 23 |
| 直接记录定义 | 80 |
| 含历史版本的替换行 | 219 |
| 接口 | Modbus TCP |
| 所需依赖 | EPICS Base; asyn; modbus; global_wago_templates |
| 当前实物证据 | 未进行 |

只作文字检查，勿执行下列入口：

- `wago_frontend/st_frontend.cmd`
- `wago_frontend/st_just_calc_for_pressures.cmd`

## 完整本地源文件列表

路径相对于指定epics-servers-main源目录。完整哈希见清单，以下短前缀便于比对。源许可证尚未确认，本指南不分发原始旧源码。

| 文件 | SHA-256 前缀 |
|---|---|
| wago_frontend/adel-values.txt | e79f05eb7b82ca00 |
| wago_frontend/alias.db | 0c5d5937db3a5f7f |
| wago_frontend/calc.db | a153faab8c1f1b7c |
| wago_frontend/cave.substitutions | b8b5052970027c57 |
| wago_frontend/dump-valve-ilck.db | 5f8e366557c17081 |
| wago_frontend/dump-valve-ilck.substitutions | e3b0c44298fc1c14 |
| wago_frontend/hv-analog-read-ilck.substitutions | 6a7d22473e59255b |
| wago_frontend/ilck.db | 50cc18f8071ffd28 |
| wago_frontend/local_templates/ai_smooth.template | 84d8c7c604aaee5a |
| wago_frontend/local_templates/ai_smooth_for_keithley.template | 3ea0cc1554e54d6a |
| wago_frontend/local_templates/valve_interlock.template | a99d1e31614f15c0 |
| wago_frontend/pressure.substitutions | 011e6e9854070dec |
| wago_frontend/safety.db | cb7b324a337a6c89 |
| wago_frontend/safety.substitutions | 824b8bd4cbe3d5c6 |
| wago_frontend/spig.substitutions | a539e4574b53a647 |
| wago_frontend/st_frontend.cmd | 7c9f4a0c9ee67377 |
| wago_frontend/st_just_calc_for_pressures.cmd | ece6a51e99c21e40 |
| wago_frontend/swyard.substitutions | 0f71cd7c95a72f13 |
| wago_frontend/swyard2.db | de92c164b8cf0ce0 |
| wago_frontend/swyard2.substitutions | e33d7c16916df98e |
| wago_frontend/vacuum.substitutions | 19cc8fe94a86f444 |
| wago_frontend/valve_interlocks.substitutions | 5df8685f9564de18 |
| wago_frontend/valves_actuators_etc.substitutions | 49e226dcda8b6ee2 |

## 设备特定解释与修复

1. 本族含多个传输及219行源码替换项，包含共享节点。与冷却器/离子阱族合并前先确定权威过程映像和唯一实物连接所有者。

2. vacuum.substitutions较短bo行省略未使用SCAN宏，属可接受省略；calc.db与ilck.db仍有需审查的重复告警字段。检查有效展开字段及无效链接行为。

3. 模拟压力换算、真空泄放阀许可、辐射/安全状态和执行器输出需要不同证据；安全功能保留在独立审查硬件链中。

4. 先测只读电压夹具，再测一个带两路独立限位夹具的模拟阀请求。覆盖中间/矛盾位置、过期压力、停止、重启和保存值不重放。

## 已就绪、缺少或恢复的内容

原始源：2/11份完整替换文件已展开，9份仍阻塞。宏展开不等于数据库/驱动/实物验证。

只读恢复模板候选：8/11份完整替换文件已展开，3份仍阻塞。宏展开不等于数据库/驱动/实物验证。

采用恢复模板及锁定正式asynRecord的新候选：11/11份完整文件宏展开PASS。完整候选集22/22份通过，产生2788条记录定义。这不替代历史19/22凭据，也不证明已安装驱动版本。

断连配置：`integration/profiles/wago_frontend.json` — `PASS`, 80个未来契约名；断连时读写操作明确拒绝I/O。原生驱动：BLOCKED；实物：未核实。

本族清单发现28条未解决加载声明（11个唯一目标）及10项解析发现。外部Base/模块路径属于前提，缺少本地模板或启动文件需恢复或独立编写替代。

15条较短bo行仅省略已检查模板未使用的SCAN列，属于可接受源约定而非确认缺陷。模板变化后仍需重新核对列数/字段。

| 原始未解决目标 |
|---|
| $(EPICS_BASE)/db/asynRecord.db |
| $(EPICS_BASE)/dbd/modbusApp.dbd |
| ../global_wago_templates/WAGO_analog_IO.template |
| ../global_wago_templates/ai_average.template |
| ../global_wago_templates/ai_smooth.template |
| ../global_wago_templates/ao.template |
| ../global_wago_templates/bi_bit.template |
| ../global_wago_templates/bo_bit.template |
| ../global_wago_templates/bo_bit_with_HIGH.template |
| ../global_wago_templates/spellman_MPS_series_io_with_interlocks.template |
| \<LEGACY_PATH\>/modbus.dbd |

| 发现 | 源/行 | 细节 |
|---|---|---|
| duplicate_record_fields | wago_frontend/calc.db:28 | HSV |
| duplicate_record_fields | wago_frontend/calc.db:54 | HSV |
| duplicate_record_fields | wago_frontend/calc.db:80 | HSV |
| duplicate_record_fields | wago_frontend/calc.db:105 | HSV |
| duplicate_record_fields | wago_frontend/calc.db:130 | HSV |
| duplicate_record_fields | wago_frontend/calc.db:154 | HSV |
| duplicate_record_fields | wago_frontend/calc.db:179 | HSV |
| duplicate_record_fields | wago_frontend/calc.db:305 | HSV |
| duplicate_record_fields | wago_frontend/calc.db:348 | HSV |
| duplicate_record_fields | wago_frontend/ilck.db:2 | ZSV |

恢复审查找到19个全局模板候选和5个HPRF源码/补丁候选。所选19个全局模板与比较的同级树一致；这是有限文件比较，不是全树身份或已安装版本保证。

修复后重新检查凭据，不得用笼统通过替代阻塞结果；恢复模板可能不同于历史安装版本。

[SOURCE_MACRO_CHECK](<../../integration/evidence/SOURCE_MACRO_CHECK.json>) · [SOURCE_MACRO_RECOVERY_CHECK](<../../integration/evidence/SOURCE_MACRO_RECOVERY_CHECK.json>) · [PINNED_ASYN_CHECK](<../../integration/evidence/SOURCE_PINNED_ASYN_CHECK.json>) · [SERVER_PREFLIGHT](<../../integration/evidence/SERVER_PREFLIGHT.json>)

## 设备身份和连接图

清点每个WAGO节点、规管/控制器、阀门/执行器故障状态、模拟电源及独立限位/监测输入。源分组是逻辑束线角色，不是完整采购BOM。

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
| st_frontend.cmd:63 | SPIG_DO | FC5 / 0 / 12 | 0 / 1 | 源 |
| st_frontend.cmd:65 | SPIG_DI | FC2 / 0 / 5 | 0 / 100 | 源 |
| st_frontend.cmd:67 | SPIG_AI | FC4 / 0 / 35 | 0 / 100 | 源 |
| st_frontend.cmd:69 | SPIG_AO | FC6 / 0 / 16 | 0 / 1 | 源 |
| st_frontend.cmd:77 | Cave_DO | FC5 / 0 / 4 | 0 / 1 | 源 |
| st_frontend.cmd:79 | Cave_AI | FC4 / 0 / 16 | 0 / 100 | 源 |
| st_frontend.cmd:81 | Cave_AO | FC6 / 0 / 16 | 0 / 1 | 源 |
| st_frontend.cmd:89 | SWYard_DO | FC5 / 0 / 16 | 0 / 1 | 源 |
| st_frontend.cmd:91 | SWYard_AI | FC4 / 0 / 40 | 0 / 100 | 源 |
| st_frontend.cmd:93 | SWYard_AO | FC6 / 0 / 36 | 0 / 1 | 源 |
| st_frontend.cmd:102 | SWYard2_DO | FC5 / 0 / 16 | 0 / 1 | 源 |
| st_frontend.cmd:104 | SWYard2_DI | FC2 / 0 / 16 | 0 / 100 | 源 |
| st_frontend.cmd:106 | SWYard2_AI | FC4 / 0 / 9 | 0 / 100 | 源 |
| st_frontend.cmd:107 | SWYard2_AI_signed | FC4 / 9 / 1 | 4 / 100 | 源 |
| st_frontend.cmd:116 | valves_fcs_etc1_DO | FC5 / 0 / 20 | 0 / 100 | 源 |
| st_frontend.cmd:118 | valves_fcs_etc1_DI | FC2 / 0 / 16 | 0 / 100 | 源 |
| st_frontend.cmd:123 | Trap_AI | FC4 / 0 / 12 | 0 / 100 | 源 |
| st_frontend.cmd:124 | Trap_DO | FC5 / 0 / 4 | 0 / 1 | 源 |
| st_frontend.cmd:125 | TrapExt_DO | FC5 / 0 / 6 | 0 / 1 | 源 |
| st_frontend.cmd:126 | TrapExt_AI | FC4 / 0 / 4 | 0 / 100 | 源 |
| st_frontend.cmd:148 | Prog3_DO | FC5 / 0 / 12 | 0 / 100 | 源 |
| st_frontend.cmd:149 | Prog3_DI | FC2 / 0 / 4 | 0 / 100 | 源 |
| st_frontend.cmd:150 | Prog3_AI | FC4 / 0 / 12 | 0 / 100 | 源 |
| st_frontend.cmd:151 | Prog3_FB_AI | FC4 / 256 / 8 | 0 / 100 | 源 |
| st_frontend.cmd:159 | Vacuum_DI | FC2 / 0 / 56 | 0 / 100 | 源 |
| st_frontend.cmd:160 | Vacuum_DO | FC5 / 0 / 48 | 0 / 1 | 源 |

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

Manual ID: `server-wago_frontend`. 完整输入和SHA-256见集成手册目录；源码、依赖或证据变化后重新生成。

[Integration catalogue](<../../integration/MANUAL_CATALOGUE.json>) · [Source audit](<../../integration/SERVER_SOURCE_INVENTORY.json>)
