# EPICS practice and laboratory-control project

## What is in it / 内容

Active workspace: `/Volumes/PSSD/codex/epics`. The current deliverable is **planning only**, dated 21 October 2026, Europe/Helsinki.

- [English project plan](planning/2026-10-21.1/PROJECT_PLAN_EN.md)
- [中文项目计划](planning/2026-10-21.1/PROJECT_PLAN_ZH.md)
- [File and output index](OUTPUT_INDEX.md)
- [Continuation record](HANDOFF.md)

The planned project connects all 41 distinct supplied sensor-kit exercises to EPICS, with simulation first, physical tests later, and separate English/Chinese manuals in Markdown, TeX, PDF, DOCX and HTML. WAGO, Arduino, BBB, camera and laboratory instruments have separate integration tracks.

## How to use it / 使用方法

Read the plan and handoff before implementation. Downloads folders are read-only references. No IOC, driver, firmware, operator GUI, manual website or hardware acceptance has been implemented in this checkpoint. Source inventories are planning evidence, not runtime tests.

The source-inventory reproduction command is recorded in `HANDOFF.md`; it reads notebook JSON without running notebook cells.

## Why it works / 设计原则

One device contract will support simulated and physical backends, allowing the same EPICS clients and lessons to be used at both stages. Requested values, driver acknowledgements and independently measured physical readbacks will be identified separately. Module-specific electrical connections must be verified before physical use.

当前仅完成规划和静态资料梳理；模拟通过与实物通过将分别记录。原始 Downloads 资料保持不变，后续实现采用 PSSD 内的明确版本工作副本。
