# Manuals, website and beginner usability plan

21 October 2026 · revision 2 · **Planning only. All interfaces, formats, examples and acceptance thresholds below are proposed; no product, manuals export, website or hardware validation is claimed.**

## M01 — What a friend should receive

Deliver a self-contained versioned release under `releases/<version>/`, containing the application, permitted adapted examples, configuration templates, offline EN/ZH documentation, sample results and a visible output index. A friend must not need the owner's Downloads folders, private laboratory hosts, administrator account, chat history or personal filesystem paths. Record redistribution permissions before packaging vendor materials; replace unavailable licensed examples with project-authored explanations and provenance references.

Provide a clearly labelled simulator edition first. Its opening screen shows release, language, **SIMULATION**, selected lesson, connection health, Start, Stop and Open results. A read-only website explains lessons without starting controllers. Hardware profiles are separate, initially unavailable until their model-specific checks are complete. Read-only site pages never silently become control clients.

Support tiers must be explicit: first release targets a currently verified macOS/Python environment; Pi/Linux and Windows obtain their own installation and acceptance records before being advertised as supported. Publish minimum versions, capacity estimate, tested combinations and known limitations with each release. An offline package includes documentation and examples; dependency download or an optional bundled environment must have an honest online/offline label.

## M02 — First-session journey and routine workflow

1. **Open:** choose English/中文 and “Practice without hardware.” Show a one-page explanation of PV, IOC, requested value and observed value with a labelled diagram.
2. **Check:** a local preflight reports environment, writable result directory, available space, occupied ports and conflicting IOC prefixes. Every failure offers one concrete remedy and a Copy diagnostics action.
3. **Practice:** open L001, start the simulator and select Connect. The panel shows a healthy heartbeat and sample age before controls become usable. Set an LED request, observe acknowledgement, press the simulated button and watch the event count.
4. **Recover:** inject a disconnect, read the visible fault, reconnect and confirm that the lesson's documented restart state applies. No reconnect silently reenables a physical output.
5. **Save:** stop, save a run and open the actual result directory. Reopen the saved configuration in a fresh session. Show whether it restores layout/settings or issues commands; restoring the former must not imply the latter.
6. **Share:** export a small sanitized support package containing revision, configuration, logs, run summary and evidence class. Preview included files; exclude credentials, private endpoints and raw licensed source.

The future command interface may use `epics-practice doctor --offline`, `epics-practice lesson L001 --backend sim`, and `epics-practice run-report <run-id>`. **These are proposed interface strings, not commands available in this checkpoint.** Implementation must replace them with tested copyable commands and expected output. Provide GUI steps and equivalent CLI steps; neither may depend on an unstated current directory. Store relative package paths in portable profiles and select results through a path chooser or explicit argument. An unwritable external drive must produce an actionable error, with no silent write to Downloads or an internal volume.

## M03 — Documentation map and lesson contract

| Reader | Main document | Concrete questions answered |
|---|---|---|
| New friend | Start here; 15-minute simulator guide; glossary | What do I open, click, expect and save? |
| Learner | Lesson handbook; electronics/EPICS principles | What changes, which quantity is measured, why? |
| Physical operator | Exact-model wiring and commissioning sheets | Which terminals, supplies, checks and stop procedure? |
| Developer | Architecture, backend/protocol, PV and update guides | Where is behavior defined and how is a change verified? |
| Maintainer/teacher | Release checklist, fault library, exercise answers | Which versions, evidence and incomplete cases can be taught? |

Every lesson follows **what is included → how to use → why it works**. Stable IDs connect its learning goals, source aliases, BOM, wiring profile, PV catalogue, code, tests, figures and evidence. Include prerequisites, expected duration, equipment, simulator scope, observation worksheet, guided exercise, independent challenge, answer notes and cleanup. Separate source observations, proposed behavior and verified results.

The operation section includes initial state, each action, expected value/state, timing bound, save location and recovery action. The principles section explains signal flow and the implemented equations with symbols, units, parameter provenance and assumptions. Examples include ADC raw-code conversion using the actual bit depth/reference/transfer function, calibration `y = a x + b` with coefficient units and uncertainty, and event rate `f = ΔN/Δt` in Hz. A sensor-specific equation must follow its verified datasheet and driver convention; no generic formula substitutes for device calibration. Include one worked numerical example from a recorded simulation fixture and label it simulated.

## M04 — Exact-model BOM and connection package

One approved wiring profile belongs to one verified combination of board, module revision, firmware, driver and lesson. BOM fields include manufacturer, exact part/revision, quantity, readable markings, photograph reference, source manual/version, connector orientation, supply range, logic levels, current requirements, interface/address and verification status. “Kit LED,” “WAGO analog input” and filename-derived names are insufficient final identities.

The connection package contains an editable electrical schematic, annotated board/terminal view, optional breadboard view, wire table and power-up checklist. Wire-table columns are wire ID, source model/terminal, destination model/terminal, signal/direction, voltage domain, ground/reference, colour, protection/driver and verification evidence. Colours help identification but never replace labels. Show Pi physical-pin and BCM identifiers together; distinguish Arduino connector labels and WAGO terminal numbering. Document bus addresses, termination/pull-ups where applicable, shared-ground decisions, motor supply separation and integrated pin conflicts.

Final diagrams require a model-specific reviewer and an independent continuity/power check during physical commissioning. Photographs supplement readable terminal diagrams. Unverified electrical fields display **UNVERIFIED — physical connection pending**, including in exported PDFs; they cannot appear as completed wiring instructions. WAGO diagrams additionally identify controller/module order, process-image offsets, addressing convention, channel scaling and read/write direction from the verified manual.

## M05 — Filled lesson brief: L001 LED and button

**Purpose:** learn the EPICS set → acknowledge → observe sequence and distinguish button level, debounced event and counter. This is a proposed combined teaching lesson based on kit case 1 (dual LED) and case 6 (button); it is not a claim that the original notebooks already implement the combination. Source paths/hashes remain linked through the manifest. Proposed duration: 15 minutes virtual plus a later separately commissioned physical session.

**Virtual equipment:** release, local simulator, IOC, beginner panel and empty result directory. Proposed initial state: LED request/acknowledgement 0, button released, count 0, output disabled until simulation Start. Simulator signals represent logical states; they do not establish active-high/active-low physical polarity.

| Proposed PV suffix under `TRAIN:SIM:L001:` | Meaning | Expected check |
|---|---|---|
| `LED:REQ`, `LED:ACK` | Requested and accepted logical state, enum 0/1 | Write 1; acknowledgement becomes 1 within proposed 0.5 s local budget |
| `BUTTON:RAW`, `BUTTON:STATE` | Simulated raw and debounced state, enum 0/1 | Bounce fixture produces one accepted press |
| `BUTTON:COUNT` | Accepted press count, integer, unit count | Ten distinct presses produce exactly 10 |
| `CONN`, `QUALITY`, `HEARTBEAT`, `SAMPLE_AGE` | Health, quality, activity and age in s | Disconnect becomes visible within proposed 2 s |

The catalogue will also specify access, data type, alarms, timestamps and reset authority. An explicit counter-reset action is required. LED acknowledgement represents backend acceptance; independent physical observation is a separate evidence item, never a renamed software echo. Proposed bounce fixture: five transitions over 20 ms followed by a stable level, with a configurable 30 ms debounce window. These values define an initial software exercise, not sensor specifications.

**Physical placeholders:** `[BOARD_MODEL]`, `[LED_MODEL_AND_POLARITY]`, `[BUTTON_MODEL]`, `[SUPPLY]`, `[SERIES_RESISTOR]`, `[PIN_LED]`, `[PIN_BUTTON]`, `[PULL_CONFIGURATION]` and `[DRIVER_IF_REQUIRED]` remain UNVERIFIED. Do not wire from this brief. Explain resistor design through `R ≥ (Vdrive,max − Vf,min)/Iallow` and `P = I²R`, then select a verified value/rating using actual board/module limits. Modules with built-in circuitry need their own schematic analysis. No numerical current or GPIO tolerance is assumed.

**Exercise/evidence:** start the virtual lesson; record initial state; toggle LED; execute bounce fixture and ten presses; disconnect/reconnect; stop/save; reopen. Expected artifacts are a PV trace, event log, run summary and configuration snapshot under the selected `<results>/<run-id>/`. Record software/configuration hashes and timing distribution, with model simulation and IOC/client integration reported separately. A later physical sheet records terminal checks, observed LED state, button readings, timestamps and operator; all remain pending now.

## M06 — Format generation, bilingual parity and revision control

Use canonical lesson metadata/PV/wiring tables and separate equivalent EN/ZH narrative sources. Preserve stable IDs and language-neutral code/PV tokens. A reviewed build specification later generates Markdown, standalone TeX sources with assets, PDF, DOCX and static HTML. Select actual converters/fonts after checking runtime availability, licences and disk space; this plan installs nothing.

Each format carries release, content revision, language, source hash and evidence date. Download filenames use `<lesson>_<revision>_EN` and `_ZH`. A manifest links source files, generated files and checksums. Parity validation compares section IDs, lesson counts, tables, equations, parameter values, units, warnings, figure captions and code blocks. A missing translation or export blocks that format's release claim, while remaining visible in the coverage matrix.

Review generated PDF/DOCX pages at readable dimensions for CJK glyphs, equation rendering, line breaks, table splits, code clipping and clickable references. Check HTML desktop/mobile layout, keyboard navigation, labels, language metadata, alternative text and focus visibility. Rebuild from a clean copy; compare semantic content and record tool versions rather than assuming binary reproducibility of metadata-bearing documents. Preserve generators, editable diagrams and review evidence.

## M07 — Documentation website and operator panel

Proposed local site sections: Start, Lessons, Devices/connections, EPICS/PVs, Workflows, Troubleshooting, Developer/update guide, Downloads and Evidence/status. Search indexes both languages, lesson/source IDs, device aliases, protocols and exact PV tokens. Each lesson links its source provenance, exact profile, panel explanation, PV table, simulation evidence, physical evidence and same-revision downloads. Language switching preserves lesson/section; missing translations remain explicit. Search and core lessons must work offline; a static file mode needs a compatible search approach, otherwise document the tested local preview server.

The panel displays SIMULATION/HARDWARE text, profile, connected/stale/fault state, units, sample age, requested/acknowledged/measured fields, output limits and recording path. Required states are Not started, Starting, Ready, Running, Disconnected, Stale, Fault, Stopping and Stopped. Each state defines allowed controls and recovery. Disable invalid actions with a reason. Show pending writes and command failures without presenting old data as current. Colour supports text/icons. Stop remains reachable while an action is pending; any hardware stop claim needs its own physical evidence.

## M08 — Troubleshooting and release usability acceptance

| Observation | First check | User-visible remedy/evidence |
|---|---|---|
| No PVs | IOC process, mode/prefix and local client settings | Show local diagnostic; retain IOC log; avoid guessing laboratory addresses |
| Value frozen | Sample age, quality and connection | Mark stale; reconnect deliberately; preserve last-good timestamp |
| Request changes, device does not | Acknowledgement, enable and measured/observed channel | Identify which stage failed; do not claim movement from a write |
| Startup conflict | Port/prefix ownership and selected profile | Name conflicting local process/configuration; offer another simulator instance |
| Cannot save | Selected directory permission and capacity | Choose another directory; preserve unsaved result in memory if feasible |
| Wrong wiring/model | Markings and approved profile revision | Block physical commissioning; reopen verification worksheet |

Before a friend release, observe at least two fresh beginner sessions using only the package. Proposed acceptance: each finds the simulator within 2 minutes, completes L001 within 15 minutes with at most one non-leading hint, correctly identifies simulation and acknowledgement in four of four questions, locates saved files within 1 minute, recovers one injected disconnect within 3 minutes, and reopens configuration without an unintended command. All critical tasks must pass in both EN/ZH editions; bilingual reviewers verify meaning, while beginner testers verify usability. Record failures as issues and retest affected journeys after changes. These are target criteria, not achieved results.

The release checklist also requires no owner-specific absolute paths, offline documentation/search checks, portable profile/result checks, complete same-revision downloads, a changelog, known issues, uninstall/rollback instructions and a visible evidence matrix. Publish honest statuses per lesson: inventory, static review, model simulation, IOC/client integration, physical pending/pass/fail. A large number of pages or green tests does not replace the observed beginner workflow.
