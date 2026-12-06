# EPICS practice and laboratory-control project

## What is in it / 内容

Active workspace: `/Volumes/PSSD/codex/epics`. Implementation resumed on 23 October 2026 after the owner's explicit request to implement the comprehensive plan.

- **[START HERE — double-click this app](00_START_HERE.app)**: first experiment, short guide, full manuals and saved results in one window.
- [Current simulator release](releases/2026-10-23.1/README.md)
- [English comprehensive plan](planning/2026-10-23.1/MASTER_PLAN_EN.md)
- [中文完整计划](planning/2026-10-23.1/MASTER_PLAN_ZH.md)
- [Documentation website](releases/2026-10-23.1/site/index.html)
- [Beginner foundations and learning library](beginner-supplements/2026-10-23.1/README.md): separate EN/ZH basics, wiring/camera guidance, three reading lists, 96 practice cards and 12 executed offline examples; separate from the main reviewed exports
- [File and output index](OUTPUT_INDEX.md)
- [Continuation record](HANDOFF.md)

The working release contains all 41 distinct supplied sensor-kit cases as synthetic models, 923 local EPICS PVs, a desktop, recording/reopening, separate EN/ZH manuals and an offline website. The laboratory catalogue covers 28 relevant source roots. WAGO, instruments, acquisition, motion/camera and numerical jobs have bounded offline adapter foundations; physical drivers and commissioning remain separate work.

## How to use it / 使用方法

In Finder, open this EPICS folder and double-click **`00_START_HERE.app`**. Click **Open the first experiment**, then **Start simulation** in the experiment window. The start window shows the remaining clicks and has direct buttons for manuals and saved results. The first lesson uses an LED and a button; no board or cables are required.

The one-page [English guide](releases/2026-10-23.1-usability/FIRST_EXPERIMENT_EN.pdf) and [中文入门指南](releases/2026-10-23.1-usability/FIRST_EXPERIMENT_ZH.pdf) explain the complete first run. Source, planning and evidence folders are reference material for later. The local start app uses the installed project runtime; the preserved portable ZIP retains its separate launcher and setup instructions.

Use `OUTPUT_INDEX.md` and `HANDOFF.md` for current validation receipts, source hashes, export review and remaining gates. Earlier plans and root records are preserved. Downloads and other Mac/PSSD projects remain unchanged; central PSSD indexes lie outside this task's write boundary.

## Why it works / 设计原则

The catalogue generates consistent PV/manual/search contracts. The IOC owns synthetic device state and accepts bounded requests; the desktop uses actual localhost Channel Access. Requested values, simulated driver acknowledgements and independently measured physical readbacks remain distinct. Device identity, levels, supply, bus allocation and exact register maps must be verified before physical use.

已建立独立版本的模拟学习包；中英文手册分别保存。模拟、IOC、界面、文档与实物证据分别记录；实物测试和新用户计时仍未完成。原始资料和前两版计划保持不变。
