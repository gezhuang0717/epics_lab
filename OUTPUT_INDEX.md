# Current file and output index — 23 October 2026

## Added 26 December 2026

| File | Purpose |
|---|---|
| [releases/2026-12-26.1/README.md](releases/2026-12-26.1/README.md) | laboratory control system, start here |
| [releases/2026-12-26.1/AGENT_HANDOFF.md](releases/2026-12-26.1/AGENT_HANDOFF.md) | state, rules, next steps |
| [releases/2026-12-26.1/finished-books/](releases/2026-12-26.1/finished-books/) | EPICS manual and basics book, EN and ZH, md tex pdf docx html |

Active workspace: `/Volumes/PSSD/codex/epics`. Current beginner continuation: `releases/2026-10-23.2`; the preserved full package is `.1`. Scope is synthetic training. Physical commissioning and fresh-user acceptance remain open.

| Updated learning entry | Purpose |
|---|---|
| [Start first lesson](releases/2026-10-23.2/Start_First_Lesson.command) | L001 with named LED buttons, visible count, next step and automatic save |
| [English short guide](releases/2026-10-23.2/site/first-steps_en.html) / [中文短指南](releases/2026-10-23.2/site/first-steps_zh.html) | Exact action → expected observation → if not, before any reference reading |
| [New home](releases/2026-10-23.2/site/home_en.html) / [新首页](releases/2026-10-23.2/site/home_zh.html) | One concrete goal and a combined first-lesson link |
| [Beginner source/build](releases/2026-10-23.2/tools/build_beginner.py) / [build receipt](releases/2026-10-23.2/evidence/BEGINNER_BUILD.json) | Reproducible short EN/ZH entry pages |
| [Focused model tests](releases/2026-10-23.2/evidence/button-model-tests.txt) / [native workflow tool](releases/2026-10-23.2/tools/validate_beginner.py) | Explicit button idle/press behavior and changed first-use workflow |
| [Passing first-use workflow](releases/2026-10-23.2/evidence/beginner-20261023-012321-641028/receipt.json) / [visual review](releases/2026-10-23.2/evidence/beginner-20261023-012321-641028/VISUAL_REVIEW.json) | Named controls, repeat clicks, save/open/Guide/STOP/read-only reopen; actual local CA |
| [Worked example report](releases/2026-10-23.2/outputs/first-lesson-20261023-042400-168339/report.html) | Real output from the programmatic lesson check; learner runs save separately |
| [Beginner delivery check](releases/2026-10-23.2/evidence/BEGINNER_DELIVERY.json) / [browser check](releases/2026-10-23.2/evidence/BROWSER_FIRST_USE.json) | Current source/guide hashes, preserved base, actual EN/ZH navigation and readable result cards |
| [Learner window](releases/2026-10-23.2/evidence/LEARNER_WINDOW.json) | Finder launched the current first-lesson command; duplicate tool window closed, initial IOC inactive |

Earlier full-release and separately produced usability/supplement entries are retained below. Their receipts keep their original scope and version.

| Output | Purpose |
|---|---|
| [Start Here app](00_START_HERE.app) | Begin here: first experiment, one-page guide, manuals and actual results folder |
| [One-page English guide](releases/2026-10-23.1-usability/FIRST_EXPERIMENT_EN.pdf) / [中文一页指南](releases/2026-10-23.1-usability/FIRST_EXPERIMENT_ZH.pdf) | Exact first-experiment clicks and saved-file location |
| [Start-window validation](releases/2026-10-23.1-usability/evidence/LAUNCH_VALIDATION.json) | Native EN/ZH screens, environment check and actual link targets; companion to the preserved release |
| [Beginner supplement](beginner-supplements/2026-10-23.1/README.md) / [validation](beginner-supplements/2026-10-23.1/VALIDATION.json) | Separate EN/ZH foundations, camera/electrical basics, learning route, 210-link reference catalogue, 96 exercise cards, existing 41-case index and 12 executed offline model examples; main exports unchanged |
| [Current pointer](CURRENT.md) | Named working release and evidence boundary |
| [Release README](releases/2026-10-23.1/README.md) | Contents → use → engineering principles, exact commands and limits |
| [Launch simulator](releases/2026-10-23.1/Start_Simulator.command) | macOS launch helper; click Start simulation inside the desktop |
| [Friend ZIP](releases/2026-10-23.1/dist/EPICS_Lab_Simulator_2026-10-23.1.zip) | Source/config/manual package without an environment or raw vendor material |
| [Package receipt](releases/2026-10-23.1/dist/PACKAGE_RECEIPT.json) | Archive bytes, SHA-256 and file verification |
| [Final delivery consistency](releases/2026-10-23.1/evidence/FINAL_VALIDATION.json) | Final archive/extracted check, export hashes, status, document manifest, links and released training ports |
| [Extracted final ZIP check](releases/2026-10-23.1/evidence/portable-20261023-010042/receipt.json) | Final archive hash matched; doctor/configuration, IOC read/write, recording and report reopen passed |
| [Website entry](releases/2026-10-23.1/site/index.html) | Local bilingual docs, 41 lessons per language, PV search and downloads |
| [English handbook](releases/2026-10-23.1/docs/generated/HANDBOOK_EN.md) / [中文手册](releases/2026-10-23.1/docs/generated/HANDBOOK_ZH.md) | Full editable handbook and all-case sections |
| [EN PDF](releases/2026-10-23.1/docs/exports/HANDBOOK_EN.pdf) / [中文 PDF](releases/2026-10-23.1/docs/exports/HANDBOOK_ZH.pdf) | Rendered separate-language handbooks |
| [EN Word](releases/2026-10-23.1/docs/exports/HANDBOOK_EN.docx) / [中文 Word](releases/2026-10-23.1/docs/exports/HANDBOOK_ZH.docx) | Editable separate-language handbooks |
| [EN TeX](releases/2026-10-23.1/docs/exports/HANDBOOK_EN.tex) / [中文 TeX](releases/2026-10-23.1/docs/exports/HANDBOOK_ZH.tex) | Editable export source |
| [Connection SVG](releases/2026-10-23.1/docs/diagrams/connection_concept.svg) | Editable conceptual drawing; physical wiring unverified |
| [Actual status](releases/2026-10-23.1/evidence/RELEASE_STATUS.json) | Independent test, UI, format, platform and hardware statuses |
| [Coverage CSV](releases/2026-10-23.1/evidence/SOURCE_DEVICE_PV_TEST_MANUAL.csv) | Source → case → PV → test → manual coverage for all 41 cases |
| [Validation guide](releases/2026-10-23.1/docs/VALIDATION_STATUS.md) | Scope, failures, receipts and untested work |
| [Model/adapter tests](releases/2026-10-23.1/evidence/model-tests.txt) | Latest executed regression log |
| [Browser checks](releases/2026-10-23.1/evidence/BROWSER_VALIDATION.json) | Actual PV search/language navigation and download URL checks |
| [Document build manifest](releases/2026-10-23.1/docs/BUILD_MANIFEST.json) / [static validation](releases/2026-10-23.1/docs/STATIC_VALIDATION.json) | Inputs, generators, outputs, links, language/PV agreement and hashes |
| [EN PDF review](releases/2026-10-23.1/evidence/pdf-en-review/reserved/EN_VISUAL_REVIEW.json) | All 119 pages through 30 contacts plus 15 individual pages; earlier failures preserved in the parent folders |
| [中文 PDF review](releases/2026-10-23.1/evidence/pdf-zh-review/final/ZH_VISUAL_REVIEW.json) | All 105 pages through contacts plus 16 standalone pages |
| [Word visual review](releases/2026-10-23.1/evidence/DOCX_VISUAL_REVIEW.json) / [render manifest](releases/2026-10-23.1/evidence/DOCX_RENDER_MANIFEST.json) | EN 133/ZH 147 pages, contact/standalone coverage, minor readable wraps |
| [EN reproduction](releases/2026-10-23.1/docs/REPRODUCTION_EN.md) / [中文复现](releases/2026-10-23.1/docs/REPRODUCTION_ZH.md) | Exact test/build/package/preview and continuation workflow |
| [Document generator](releases/2026-10-23.1/tools/build_docs.py) | Shared catalogue/content to MD/HTML/TeX/DOCX/PDF |
| [Comprehensive EN plan](planning/2026-10-23.1/MASTER_PLAN_EN.md) / [完整中文计划](planning/2026-10-23.1/MASTER_PLAN_ZH.md) | B0–B9 architecture and acceptance |
| [Laboratory catalogue](planning/2026-10-23.1/LAB_CATALOGUE.json) | 28 bounded relevant source roots and selected file hashes |
| [Repair register](planning/2026-10-23.1/REPAIR_REGISTER.json) / [work packages](planning/2026-10-23.1/WORK_PACKAGES.json) / [acceptance](planning/2026-10-23.1/ACCEPTANCE_MATRIX.json) | Original findings, all-case schedule and independent evidence gates |
| [Implementation checkpoint EN](planning/2026-10-23.1/IMPLEMENTATION_CHECKPOINT_EN.md) / [中文检查点](planning/2026-10-23.1/IMPLEMENTATION_CHECKPOINT_ZH.md) | Current bounded implementation versus remaining work |
| [Source preservation](planning/2026-10-23.1/FOUNDATION_VALIDATION.json) | All 41 source hashes and six selected relocation references matched |

Dated successful/failed IOC, native desktop and extracted-package receipts are under the release's `evidence/integration-*`, `desktop-*` and `portable-*` directories; `RELEASE_STATUS.json` selects the current passing scope. Exact physical connections and hardware measurements remain unverified. Central PSSD indexes were not modified.

## Historical planning-only index retained below

The following 21 October index is preserved history. Current artifacts and status are listed above.

# File and output index

Active workspace: `/Volumes/PSSD/codex/epics` · checkpoint: 21 October 2026 · planning only.

| File | Purpose and evidence |
|---|---|
| [README.md](README.md) | Entry point: contents, use, design principles |
| [AGENTS.md](AGENTS.md) | Scope, source boundaries and continuation rules |
| [HANDOFF.md](HANDOFF.md) | Completed work, limitations, reproduction and next batch |
| [English plan](planning/2026-10-21.1/PROJECT_PLAN_EN.md) | Architecture, all-case coverage, phases and acceptance |
| [中文计划](planning/2026-10-21.1/PROJECT_PLAN_ZH.md) | Equivalent Chinese plan |
| [Manifest generator](planning/2026-10-21.1/create_source_manifest.py) | Planning metadata only; no vendor-code execution |
| [Source manifest](planning/2026-10-21.1/SOURCE_MANIFEST.json) | All 52 notebook hashes, 41 canonical cases, duplicate aliases, six helpers and selected references |
| [Planning validation](planning/2026-10-21.1/PLANNING_VALIDATION.json) | Counts, JSON parsing, local Markdown links and planning-file hashes; not software/hardware tests |

Future TeX/PDF/DOCX/HTML manuals, diagrams, IOC, firmware, UI, virtual test results and real-device records are specified in the plans. They are not present or claimed complete at this checkpoint.
