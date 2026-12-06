# 代码与学习更新 · 2026-10-23.3

本次扩展既有桌面、模型和运行记录格式。原厂笔记本、已维护的实验室程序及 .1/.2 发布版保持不变。新增 41 个由元数据驱动的套件示例，以及独立的三类实验室过程桌面；尚未实现实物仪器驱动。

| 文件 | 用途与更新规则 |
|---|---|
| `epics_lab/recipes.py` | 每个套件案例的命名控件、允许值、公式、限制和可执行预期。套件课程变化时先改这里。 |
| `epics_lab/workbench.py` | 在保留的 Qt/CA 桌面上建立命名控件与有界示例执行。Load 仅填写，Apply 才提交请求；STOP、切换案例和重开记录会取消后续步骤。 |
| `epics_lab/lab_models.py` | 三个确定性过程模型、62 个 PV 接口、九个预设目标、单位和公式。不能隐去具体设备的能力差异。 |
| `epics_lab/lab_ioc.py`, `lab_client.py`, `lab_ui.py` | 独立的真实本机 CA 服务、客户端及 Qt 桌面，与套件 IOC 共用所有权锁。 |
| `epics_lab/journal.py` | 两种 IOC 共用的有界后台请求日志。慢磁盘写入不在 CA 请求/采样循环中运行；日志故障时 STOP 仍可用。 |
| `epics_lab/client.py` | 根据来源时间戳拒绝“GOOD 但发布已冻结”的快照，不改写线路 PV 值；预期的 INVALID/STALE 记录仍可查看。 |
| `epics_lab/recording.py` | 保留带完整性校验的运行格式；新增命名结果卡和范围，保留 STOP 前的观察。 |
| `tools/build_more_examples.py` | 同一元数据生成两种语言，并向沿用参考页加入实践入口。 |
| `tools/compile_expansion_status.py` | 要求当前原生检查成功、源码哈希吻合、运行包完整且文档哈希有效；生成来源→PV→测试→手册覆盖表。 |

## 修复与回归证据

1. **案例 17 热敏电阻无效采样：** 来源记录在 `epics_lab/data/cases.json`。旧合成模型未收到新的有效转换也会在采样间恢复 GOOD；现保留 INVALID，直到真正出现有效转换。冻结的无效采样仍可老化到 STALE。`tests/test_sample_quality.py` 验证两个转换，案例 17 的命名示例包含端点与恢复。
2. **案例 38 有限时长光学采集：** 较晚切入时，采集可能已停止、末次采样为 STALE。仅在已连接、正常故障模式且采集暂停时，明确执行示例才允许重新采集；最终 STALE 属于预期历史数据。原生测试还会从该状态重复执行；不会自动重启或使能实物。
3. **原生案例 24 发布停顿：** 保留的失败收据位于 `evidence/kit-workbench-20261023-021718/`，显示输入 500 已接受，但来源时间戳仍旧。已把日志移出采样循环，并拒绝冻结 GOOD 时间戳。针对性重试达到正确的 4 m 裁剪值。这是软件缓解与回归证据，没有独立证明具体文件系统调度原因。
4. **不再收到快照：** 即使没有新快照也会检查示例截止时间，产生有限的失败记录，不会一直等待。
5. **Qt 案例/设备族重建：** 先保留控件对象引用，再脱离父对象并删除。此前槽函数异常可能使旧读回卡保留；现原生验证会捕获 Qt 异常，并逐案例核对完整读回卡集合。
6. **切换、STOP 与只读记录：** 课程代号拒绝旧的在途帧；切课丢弃排队写入并请求停止输出。STOP 在当前有界 CA 操作结束后优先处理。重开记录会替换采样缓冲、清除上次示例结果，并禁止把历史视图保存为新运行。来源错误或冻结的 GOOD 数据会阻止启动新示例及后续步骤。

`evidence/final-regressions.log` 是当前完整单元测试记录；`evidence/EXPANSION_STATUS.json` 选择源码哈希吻合的套件/实验室原生收据。早先中断及失败运行仍保留。温控长时间轨迹属于确定性模型证据；原生 CA 检查预设传递与短时加热/扰动响应。

## 修改、验证与重建

从发布目录开始，先修改元数据/模型及受影响的回归场景，执行完整单元测试，再运行受影响的原生流程；本版本不能同时运行另一 IOC。本次验收脚本为 `validate_kit_workbench.py` 与 `validate_lab_controls.py`。文档重建命令：

```sh
../../runtime/py312/bin/python -B tools/build_docs.py --formats md,html
../../runtime/py312/bin/python -B tools/validate_docs.py
../../runtime/py312/bin/python -B tools/compile_expansion_status.py
```

截图和代表性保存报告需另行查看。构建收据不能证明浏览器渲染、独立安装、新用户计时或实物验收。新增独立 Studio 安装手册提供 TeX/PDF/DOCX；原 .1 全案例长手册保留原有身份，新便携 ZIP 尚未制作。

下一项设备工作需要精确板卡/模块身份及经核实的电气配置。WAGO 映射、具体型号 SCPI/CAN/SNMP、相机/运动/采集服务、扫描器/分析适配仍按综合计划的独立工作包推进。通用电源模型不是所购物理电源的已验证驱动。

## 引导式 Studio 项目

主入口为 `Start_Lab_Studio.command`。`epics_lab/studio.py` 扩展保留的实验室桌面，提供电源扫描、真空循环和温度响应三个完整实验。`epics_lab/projects.py` 实现新鲜来源检查、串行确认阶段、有界保持与超时、独立 CA 样本、STOP 确认及 CSV/SVG/HTML 导出。QUICK 与 FULL 使用相同过程方程，只改变保持时间。用 `tools/validate_studio.py --project supply_sweep`（或 `vacuum_cycle`、`thermal_response`）分别检查本机原生窗口流程。

新增独立 `STUDIO_SETUP_EN/ZH` 手册包含 Markdown、HTML、TeX、PDF 和 DOCX；构建与最终渲染审查记录在 `evidence/studio-manuals/`。先用 `tools/build_studio_manuals.py --render` 构建并审查，再更新主网站与状态。原 .1 全案例长手册保留原有身份；没有宣称新的便携 ZIP 或实物验收。91 项套件基线日志保持不变，最终扩展回归记录为 `evidence/final-regressions.log`。
