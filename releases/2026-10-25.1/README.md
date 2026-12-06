# EPICS Laboratory Studio and build manuals · 2026-10-25.1

Start with one saved voltage/current experiment, then follow the system-building guide. The desktop controls a local simulator; the website and saved reports are read only.

[Open Studio](Start_Lab_Studio.command) · [English first project](manuals/exports/project-supply_sweep_EN.html) · [中文第一个项目](manuals/exports/project-supply_sweep_ZH.html) · [All manuals / 全部手册](manuals/index.html)

1. Open **Start_Lab_Studio.command**. Choose **Voltage current sweep / 电压电流扫描** and **Quick preview / 快速预览**.
2. Click **Start simulation / 启动模拟** and wait for fresh **SIM · GOOD** data.
3. Click **Enable outputs / 使能输出 → Run experiment / 运行实验**. Watch the phase, unit-labelled curves and observations. Scroll the central panel to reach recording controls; STOP remains accessible.
4. At the 0.4 A limit with a 10 ohm load, requests above 4 V give about **4 V, 0.4 A and 1.6 W**. Raising the limit to0.8 A permits **8 V, 0.8 A and 6.4 W** for a10 V request. These are synthetic received readbacks.
5. Wait for **COMPLETED** and confirmed STOP. A complete run is saved automatically. Click **Open report / 打开报告**; **Save experiment / 保存实验** makes another record. Keep the entire displayed `outputs/studio-supply_sweep-<timestamp>/` folder.
6. Click **STOP all → Stop simulation**. **Reopen / 重开** verifies raw and derived file hashes and opens the saved run without replaying commands.

[A completed example report](outputs/studio-supply_sweep-20261025-181728-815521/project-report.html) · [Its phase CSV](outputs/studio-supply_sweep-20261025-181728-815521/project-points.csv)

先完成上述电源扫描，再学习真空循环和温度响应。网页用于阅读，桌面执行模拟；先看阶段、曲线与保存结果，再查参考表。温度实验前复位模型，使初始温度回到约22°C。所有实物型号、接线及测量验收仍待确认。

## Build the future laboratory / 从零搭建未来实验室

Each guide covers identity, parts, power, cable roles, an editable pin worksheet, an example isolated network, protocol ownership, software, a working simulator exercise, fault diagnosis, STOP/restart and measured acceptance.

| Topic | English | 中文 |
|---|---|---|
| Complete bench build | [Step by step](manuals/exports/system-build_EN.html) | [从零搭建](manuals/exports/system-build_ZH.html) |
| Native EPICS installation and first IOC | [Install and test](manuals/exports/future-installation_EN.html) | [安装与测试](manuals/exports/future-installation_ZH.html) |
| WAGO power, terminals, process image and I/O | [WAGO](manuals/exports/device-wago_EN.html) | [WAGO接线与调试](manuals/exports/device-wago_ZH.html) |
| iseg / MPOD identity and CAN, CA or SNMP path | [iseg](manuals/exports/device-iseg_EN.html) | [iseg与MPOD](manuals/exports/device-iseg_ZH.html) |
| Valves, coil drivers and position feedback | [Valves](manuals/exports/device-valves_EN.html) | [阀门](manuals/exports/device-valves_ZH.html) |
| Gauges, controllers, analog/serial measurements | [Pressure gauges](manuals/exports/device-gauges_EN.html) | [压力规管](manuals/exports/device-gauges_ZH.html) |
| Mass flow, gas conditions, analog and serial control | [Mass flow](manuals/exports/device-mass-flow_EN.html) | [质量流量](manuals/exports/device-mass-flow_ZH.html) |
| Official products and Finland/China quote checklist | [Purchasing](manuals/exports/purchasing_EN.html) | [设备与采购](manuals/exports/purchasing_ZH.html) |

There are **75 individual topics plus a complete book**, each in separate EN/ZH Markdown, HTML, TeX, PDF and DOCX. Begin with the relevant short manual; use the complete book as a reference. Export acceptance is governed by [manual-library validation](evidence/MANUAL_LIBRARY_VALIDATION.json).

[Complete EN PDF](manuals/exports/all_EN.pdf) · [完整中文PDF](manuals/exports/all_ZH.pdf) · [EN Word](manuals/exports/all_EN.docx) · [中文Word](manuals/exports/all_ZH.docx) · [Searchable library](site/manuals_en.html) · [中文检索](site/manuals_zh.html)

The [editable connection diagrams](integration/diagrams/) explain interface roles. The [CSV cable worksheets](integration/worksheets/) require exact owned-model drawings before physical use. Example `192.168.50.x` addresses describe a fictional isolated bench. Product links are candidates for quotation, without price, stock or compatibility guarantees. Finland and China are the requested purchasing regions; exact owned models, quantities and budget remain unknown.

## Working examples and evidence / 示例与证据

- [Kit workbench](Start_Kit_Examples.command): all41 supplied cases,923 PVs. Earlier native scenarios are inherited only after production-source, receipt and saved-bundle integrity checks.
- [Manual laboratory controls](Start_Lab_Controls.command): nine presets across vacuum/gas, current-limited supply and temperature control;62 actual localhost Channel Access PVs.
- [Studio](Start_Lab_Studio.command): three guided QUICK projects, plots, phase analysis, automatic recording, STOP confirmation and read-only reopen. FULL profiles remain separately untested.
- [First LED/button lesson](Start_First_Lesson.command): a smaller guided learning route.
- [Native EPICS example](Start_Native_EPICS_Example.command): an authored soft-record IOC on loopback6264/6265, with request, enable, calculated ACK, limits, STOP, CSV recording and no-replay restart. ACK is a software calculation, not a measured voltage.
- All157 files in12 legacy server families are statically catalogued. All22 substitution files expand with recovered templates and a pinned official asyn template:2,788 record definitions. Twelve disconnected profiles pass preflight. No imported startup script was run; native legacy drivers remain unbuilt and unaccepted.

[Delivery status](evidence/DELIVERY_STATUS.json) · [Source/device/PV/test/manual matrix](evidence/SOURCE_DEVICE_PV_TEST_MANUAL.csv) · [Source review EN](integration/SOURCE_REVIEW_EN.md) · [中文源代码审查](integration/SOURCE_REVIEW_ZH.md) · [Repair gates](integration/SOURCE_REPAIRS.json)

The release has124 unit/offline checks and current native LAB/Studio checks. Clean `.venv` dependency installation, imports, doctor, pip check, those124 checks and a native supply run were verified on this Mac. The Python installation itself was reused. Windows, Linux/Pi, fresh-user timing and physical devices have no acceptance claim. No new portable ZIP was made. Previous releases and original sources are preserved.

## Install and maintain / 安装与维护

Use [installation EN](manuals/exports/installation_EN.html) / [中文安装](manuals/exports/installation_ZH.html). Launchers select this release's `.venv` first; the existing owner runtime remains available. Plain-Python entry points are preserved:

```sh
cd /Volumes/PSSD/codex/epics/releases/2026-10-25.1
.venv/bin/python -B -m epics_lab doctor
.venv/bin/python -B -m epics_lab.studio --config examples/lab_sim.json
.venv/bin/python -B -m epics_lab.lab_ui --config examples/lab_sim.json
```

Stop the current training IOC before starting another. Requested values, backend acknowledgements and measured feedback are separate. Stale/disconnected data inhibits outputs; restart/reconnect does not replay enables. Studio bundles retain configuration, raw records, CSV tables, event logs, editable SVG and integrity manifests.

For source repairs, bounded retesting and documentation builds use [developer EN](manuals/exports/developer_EN.html) / [中文开发手册](manuals/exports/developer_ZH.html), [handoff EN](DELIVERY_HANDOFF_EN.md) / [中文交接](DELIVERY_HANDOFF_ZH.md). Preserve the frozen exporter, generators, original receipts and current provenance amendments. Never execute imported legacy startups to inspect them.

The technical package version preserves its prior core lineage; this folder identifies the continued release. The project-local [output index](../../OUTPUT_INDEX.md) lists current artifacts. Central PSSD indexes and original Downloads sources were not modified.
