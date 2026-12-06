# 开发、复现与发布指南

手册版本 2026-10-25.1。本手册用于模拟学习与参考。实际 IOC/客户端检查、文档页面检查与实物调试各自保留独立证据，请查阅当前交接和验证记录。合成模型观察与 ACK 不是独立实物测量。

## 每次修改一种行为，并保留证据

在本项目内的具名版本中工作，保留Downloads、早期版本、失败收据和仪器原始格式。修改前阅读版本README与交接。不能仅为阅读而导入旧设备模块或运行启动文件。

| 修改目的 | 维护来源 | 必需检查 |
|---|---|---|
| 套件控件与预期观察 | `epics_lab/recipes.py`、`model.py`、`catalogue.py` | 相关模型测试，以及真实本机IOC上的对应命名案例 |
| 真空、电源或温度方程 | `epics_lab/lab_models.py` | 单位、限值、动态及受影响LAB/Studio原生流程 |
| 引导实验阶段 | `epics_lab/projects.py` | 请求/确认顺序、新鲜来源保持、有界STOP和保存记录核验 |
| 桌面控件或监控 | `lab_ui.py`、`lab_client.py`、`studio.py` | 界面响应、断连/重连、有界读取、保存/重开与原生显示 |
| 未来服务器映像或修复 | `integration/`审查、配置与修复登记 | 来源哈希、明确型号/协议、离线夹具、原生驱动测试，再实物验收 |
| 手册文字或表格 | 维护的生成器及`manuals/overrides/` | 中英文一致、真实Pandoc表格结构、全部PDF/Word渲染页 |

LAB客户端为每个PV订阅一次，不再每次刷新发送62次读取。它拒绝停止的心跳，同时保留可检查的故障注入STALE/INVALID值。模型时间按实际经过时间推进，过长调度暂停会锁存禁用和过期状态。引导阶段同时要求墙钟及已观察来源时间覆盖，避免看似快速的曲线或缓存值错误完成实验。

## 复现软件检查

原生测试前停止训练模拟。以下使用已有所有者运行时，也可换成安装手册建立的`.venv/bin/python`。

```sh
../../runtime/py312/bin/python -B -m unittest discover -s tests -v
../../runtime/py312/bin/python -B tools/validate_lab_controls.py
../../runtime/py312/bin/python -B tools/validate_studio.py --project supply_sweep
../../runtime/py312/bin/python -B tools/validate_studio.py --project vacuum_cycle
../../runtime/py312/bin/python -B tools/validate_studio.py --project thermal_response
../../runtime/py312/bin/python -B integration/tools/preflight_servers.py
../../runtime/py312/bin/python -B integration/tools/validate_zero1.py
```

原生验证器使用真实回环Channel Access与桌面。保存的CSV/JSON、清单、截图和收据只说明对应合成范围。服务器预检测试断开的契约；从零示例测试原生EPICS Base软记录。二者均不启动导入的旧IOC，也不证明已连接仪器。41个套件案例的生产来源未变化时复用绑定哈希的既有收据，不为增加数量重跑无关长测试。

## 重建完整手册库

在本版本目录使用已配置写作工具，保留至少4GiB空闲。以下生成75本主题手册及一本完整合订本，分别输出中英文Markdown、HTML、TeX、PDF和Word。写作运行时、Pandoc、XeLaTeX、字体和捆绑LibreOffice独立于四项锁定的控制依赖。

```sh
../../runtime/py312/bin/python -B tools/manual_content.py
../../runtime/py312/bin/python -B integration/tools/build_server_manuals.py
../../runtime/py312/bin/python -B integration/tools/build_system_manuals.py
../../runtime/py312/bin/python -B tools/merge_manual_catalogues.py
EPICS_DOCS_PENDING_EXPORTS=1 ../../runtime/py312/bin/python -B tools/build_docs.py --formats md,html
../../runtime/py312/bin/python -B tools/build_manual_library.py --ids '*' --languages en,zh --formats md,html,tex,pdf,docx --render
../../runtime/py312/bin/python -B tools/build_docs.py --formats md,html
../../runtime/py312/bin/python -B tools/validate_manual_library.py
../../runtime/py312/bin/python -B tools/validate_docs.py
```

中间网站构建用于准备稳定依赖，不能作为发布验收。最新PDF和Word每页检查前，渲染仍为待验。在`evidence/manual-library/editions/<ID>_<LANG>/VISUAL_REVIEW.json`记录准确导出与页面哈希。相同页面哈希可明确继承以前检查；变化页需重新检查。验证器拒绝过期输入、缺失格式、坏链接、不完整页面检查及错误语言切换。

局部修复可在重建相关来源/目录后运行`tools/build_manual_library.py --ids kit-29 --languages en,zh --formats md,html,tex,pdf,docx --render`。这修复手册，不是实物设备。保留的旧Studio专用生成器及早期合订本保持历史范围。

## 发布与未来驱动条件

每个实物传输只有一个所有者。替换旧端点和生产PV；不复用初始化写入、联锁旁路或快照输出状态。区分请求、已接受命令、寄存器回显和独立测量。连接设备前记录来源、准确型号/固件、接口、电缆、电源、端子顺序、传递方程、不确定度和验收程序。

查阅[服务器修复登记](<../../integration/SOURCE_REPAIRS.json>)、[测试覆盖](<../../integration/SERVER_TEST_COVERAGE.csv>)、[调试手册](<commissioning_ZH.md>)及[系统搭建](<system-build_ZH.md>)。在README、交接和输出索引记录通过、失败和未测范围。新用户计时、干净安装、其他操作系统和连接实物各需独立记录，源码扫描、构建、模拟或渲染不能代替它们。

## 来源与更新记录

手册 ID：`developer`。来源哈希随本 ID 保存在[目录](<../CATALOGUE.json>)。修改下列已维护来源或代码元数据后重建；不能通过修改生成手册来改变设备行为。

- `docs/REPRODUCTION_EN.md`
- `docs/REPRODUCTION_ZH.md`
- `docs/UPDATE_EN.md`
- `docs/UPDATE_ZH.md`
- `docs/content/HANDBOOK_EN.md`
- `docs/content/HANDBOOK_ZH.md`
- `docs/content/STUDIO_SETUP_EN.md`
- `docs/content/STUDIO_SETUP_ZH.md`
- `manuals/overrides/developer_EN.md`
- `manuals/overrides/developer_ZH.md`
- `tools/manual_content.py`
- `tools/merge_manual_catalogues.py`
