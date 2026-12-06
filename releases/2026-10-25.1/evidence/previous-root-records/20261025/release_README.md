# EPICS Laboratory Studio · 2026-10-23.3

## What is in it / 内容

**Start with a complete voltage/current experiment.** The Studio provides three guided projects with phase progress, named controls, live unit-labelled plots, numerical observations and saved reports:

- **Voltage/current sweep:** nine measured plateaus, Ohm’s law, CV/CC current limiting, power and return to zero.
- **Vacuum cycle:** pump down, inject/remove a leak, admit gas and recover on a logarithmic pressure plot.
- **Thermal response:** ambient baseline, 40°C step, cooling disturbance, recovery and a 30°C setpoint.

[Open Studio](Start_Lab_Studio.command) · [English step-by-step setup](site/studio-setup_en.html) · [中文搭建与操作手册](site/studio-setup_zh.html)

New separate **EN/ZH Markdown, HTML, TeX, PDF and DOCX** manuals explain installing Python, starting the IOC, each experiment’s settings/equations, saving/reopening, troubleshooting, code changes and document builds. [English PDF](docs/exports/STUDIO_SETUP_EN.pdf) / [中文 PDF](docs/exports/STUDIO_SETUP_ZH.pdf), [EN Word](docs/exports/STUDIO_SETUP_EN.docx) / [中文 Word](docs/exports/STUDIO_SETUP_ZH.docx).

The [kit workbench](Start_Kit_Examples.command) also has named controls and one executable scenario for **all 41 supplied kit cases**, with [EN](site/more-examples_en.html) / [中文](site/more-examples_zh.html) practice guides. [Manual lab controls](Start_Lab_Controls.command) retain nine individual vacuum, supply and temperature presets. [L001](Start_First_Lesson.command) remains available for LED/button foundations. Earlier `.1` and `.2` releases remain preserved.

## How to use it / 使用方法

On this Mac, double-click **Start_Lab_Studio.command** in this folder:

```text
/Volumes/PSSD/codex/epics/releases/2026-10-23.3
```

1. Choose **Voltage current sweep / 电压电流扫描** and **Quick preview / 快速预览**.
2. Click **Start simulation / 启动模拟**. Wait for **SIM · GOOD**.
3. Click **Enable outputs / 使能输出 → Run experiment / 运行实验**.
4. Watch voltage rise through the phases. At the 0.4 A limit and 10 ohm load, requests above 4 V remain near **4 V / 0.4 A / 1.6 W**. Raising the limit to 0.8 A permits **8 V / 0.8 A / 6.4 W** for a 10 V request.
5. Wait for **COMPLETED** with confirmed STOP. The final output is zero; the phase table and plots retain the earlier observations. The program automatically saves a terminal run. **Save experiment** makes an additional new record.
6. Click **Open report / 打开报告**. Keep the entire displayed `outputs/studio-supply_sweep-<timestamp>/` folder. **Reopen / 重开** verifies recorded files and opens read only without replaying commands.
7. For another project, select it, inspect its initial condition and explicitly enable again. **Reset model / 复位模型** restarts the simulation; use it before the thermal project so temperature begins near 22°C. Finish with **STOP all → Stop simulation**.

QUICK and FULL use the same plant equations and controller gains. QUICK holds are shorter and record transients. FULL thermal holds each response for 60 s. Nominal hold totals exclude connection, acknowledgement, ramp settling and STOP confirmation. Use one training IOC at a time; stop an existing kit/LAB simulation before starting another.

中文：先完成电源扫描，再做真空与温控。网页是说明书，桌面才执行模拟；看当前阶段、曲线和保存路径，不要先读全部参考表。温度实验前先复位，起始温度约 22℃。所有信号都是计算的模拟值，实物接线与设备驱动尚未验收。

Equivalent owner-runtime command, from this release directory:

```sh
../../runtime/py312/bin/python -B -m epics_lab.studio --config examples/lab_sim.json
```

For a clean environment, follow the separate setup manual: Python 3.12 → `.venv` → `requirements.lock` → import/doctor checks → Studio. The existing Mac runtime is verified; clean installation, fresh-user timing, Windows and Pi/Linux remain separately untested.

## Why it works / 设计原理

`studio.py` extends the preserved laboratory desktop. `projects.py` sends serial phase requests, checks acknowledgements/fresh unique source samples, applies finite deadlines, records phase means and confirms STOP before completion. Outputs require explicit enable. Stale data, unexpected setting changes and faults cancel the project; restart does not replay commands. Reopening checks raw and derived hashes before displaying the historical run.

Models use actual **localhost Channel Access**, not physical hardware: `TRAIN:SIM:LAB:<family>:` has 62 PVs on 6074/6075; the kit has 923 PVs on 6064/6065. Shared ownership prevents conflicting training IOCs. The website and saved reports remain read only. [PV search](site/pv_en.html) / [中文 PV 搜索](site/pv_zh.html) distinguishes display units and the explicit scale-one CA alias for thermal Ki.

Every Studio bundle retains the original configuration/JSONL/manifest plus `project-results.json`, `project-points.csv`, `project-trace.csv`, `project-events.jsonl`, editable `project-trend.svg`, `project-report.html` and a binding `project-manifest.json`. Phase values are averages of received simulator observations, not substituted setpoints.

[Final Studio scope](evidence/STUDIO_STATUS.json) · [Kit/LAB scope](evidence/EXPANSION_STATUS.json) · [Coverage matrix](evidence/EXAMPLE_COVERAGE.csv) · [English handoff](DELIVERY_HANDOFF_EN.md) · [中文交接](DELIVERY_HANDOFF_ZH.md)

Reproduce affected checks with this release’s simulation stopped:

```sh
../../runtime/py312/bin/python -B -m unittest discover -s tests -v
../../runtime/py312/bin/python -B tools/validate_studio.py --project supply_sweep
../../runtime/py312/bin/python -B tools/validate_studio.py --project vacuum_cycle
../../runtime/py312/bin/python -B tools/validate_studio.py --project thermal_response
../../runtime/py312/bin/python -B tools/build_studio_manuals.py --render
../../runtime/py312/bin/python -B tools/build_docs.py --formats md,html
../../runtime/py312/bin/python -B tools/validate_docs.py
../../runtime/py312/bin/python -B tools/compile_expansion_status.py
../../runtime/py312/bin/python -B tools/compile_studio_status.py
```

Inspect the latest PDF/Word renders and actual browser pages separately before accepting rebuilt exports. The long `.1` all-case TeX/PDF/DOCX handbooks and portable ZIP retain their earlier scope; the new all-format exports are specifically the Studio setup manual. No physical driver, verified wiring, fresh-user acceptance or new portable ZIP is claimed.
