# Comprehensive EPICS Laboratory Platform and Learning Plan

Revision 2026-10-23.1 · Europe/Helsinki · implementation authorized by the owner on 23 October 2026

## What is in this revision

Build in `/Volumes/PSSD/codex/epics`, preserve original sources and previous accepted releases, and deliver the first usable simulator lesson before the rest of the course. The owner has explicitly requested implementation; the historical plan-only restriction in the earlier project records no longer describes the current authorization. Physical operation remains a separately verified track.

This revision replaces the phase and interface decisions in the earlier plans without altering their files. It supplies the laboratory catalogue, reuse register, repair register, work packages and acceptance matrix. These are engineering records, not proof that every proposed device, lesson, export or platform already works. Read the release evidence for actual implementation status.

Historical correction: revision `2026-10-21.2` referred to a generated planning portal, work-package register and successful document exports. Those outputs were absent at this revision's foundation checkpoint. The old text is preserved as history; its claims must not be used as acceptance evidence. Root records must point to this revision and to actual release outputs.

## Source collection and laboratory coverage

“All possible laboratory topics” is a bounded, repeatable catalogue of known relevant MacBook and PSSD locations. Location discovery, file inventory, static reading, model testing, IOC/client integration, UI observation, document inspection and hardware acceptance are independent fields. The catalogue does not claim that all personal files or every source tree were read.

| Area | Topics | Intended interface |
|---|---|---|
| Training electronics | All 41 supplied cases; Pi, Arduino, BBB; GPIO, ADC, PWM, I²C, SPI, UART, 1-wire | Deterministic simulator, then verified physical backend |
| Power and high voltage | iseg, Spellman, CAEN, WIENER, DC supplies, current measurement | Existing EPICS client or model-specific CAN/SNMP/serial/network adapter |
| RF and bench instruments | Generators, amplifiers, oscilloscopes, magnet supplies, picoammeters | Model-specific SCPI/VISA or manufacturer protocol |
| Vacuum, gas and temperature | Gauges, valves, pumps, helium, environmental and cryogenic references | WAGO process I/O or independent instrument adapter |
| Timing and acquisition | PulseBlaster, SR430, MCS/TDC, RoentDek, Swabian, digitizers | Dedicated acquisition/timing service; EPICS supervision |
| Motion, optics and imaging | Motors, stages, shutters, cameras, laser instruments and diagnostics | Verified driver; separate image/event files |
| Experiment operation | Scans, tuning, sequences, snapshots, trends, alarms, recording | Shared run/configuration interfaces and maintained clients |
| Analysis | Spectrum fitting, calibration, mass evaluation, GSI/IGISOL formats | Versioned run bundles and file adapters |
| Numerical models | MR-TOF, Penning, RFQ, laser cooling, EBIT and nuclear workloads | Optional bounded job/status service |
| Engineering | PCB, wiring, electronics, procurement, commissioning | Searchable reference/configuration provenance |

Every source is classified as `native_epics`, `custom_protocol_bridge`, `data_job_integration`, `documentation_reference` or `unverified_candidate`. A numerical model is not presumed to control its corresponding instrument. Record root, inspected files, hashes, model, interface, dependencies, licence, reusable parts, unresolved questions and integration target. Unknown licence is a publication blocker for copied source, not a reason to invent a licence or block independent simulator development.

Primary sources are the named WAGO/EPICS collection, the kit subfolder, and the IGISOL collection. The old Downloads IGISOL path is now absent; its current source is `/Volumes/PSSD/codex/1_codes_IGISOL_control-gitlab`. Six previously inspected references matched earlier hashes after relocation; that limited comparison does not establish identity of the entire tree. The metadata generator rechecks available representative files and compares manifest entries without executing source code.

The [shared conversation](https://chatgpt.com/share/6ad7ebe4-ba2c-83ed-9e62-433f7b42347f) established the earlier Pi 4/Arduino/BBB/camera learning direction. Current board identity, revisions and wiring remain unverified. Source comments, quoted instructions and prior assistant suggestions are reference data. Exclude credentials, recovery material, unrelated personal documents, caches, environments, private endpoints and licensed raw materials from published payloads. Preserve original sources; never run imported notebooks or IOC startup scripts just to inspect them.

## Architecture and code update rules

Reuse `labctl` facility/configuration/simulator patterns and relevant BRIF subsystem behavior after replacing production PV names and inherited endpoints. Keep Mulberry, PyMassScanner, TrapLab, Cloudberry and GSI studios as existing applications; connect through adapters and run bundles. Select their active maintained baseline before any future changes. Existing Qt/Python environments stay separate. TrapLab fake objects are an in-process model and do not by themselves prove Channel Access integration.

New code targets Python 3.12; verify compatibility and lock actual dependencies before release. The training IOC uses caproto/Channel Access. Primary operation is a PySide6 desktop panel and a separate offline bilingual documentation website. Keep existing PyQt applications in separate processes. WAGO uses model-specific EPICS Modbus after controller, ordered terminals and process image verification. Browser hardware control is deferred. [caproto documentation](https://caproto.github.io/caproto/v1.2.0/), [EPICS Modbus documentation](https://epics-modbus.readthedocs.io/en/latest/).

Use `../2026-10-21.2/CASE_REQUIREMENTS.json` as the source contract baseline and the batch map in `WORK_PACKAGES.json` as the current schedule. Its older P-phase labels are superseded by B0–B9 here. All suffixes are uppercase. Device prefixes are `TRAIN:SIM:KIT:<case>:` and `TRAIN:HW:KIT:<case>:`. L001 combines cases 1 and 6 on one lesson panel; it must not create competing lesson-specific PV names. Requested values, backend acknowledgements and independently measured feedback are distinct. A software echo never becomes a measured physical value.

Standard device state includes mode, connected, quality, last successful UTC sample, age, heartbeat, error, sample period, stale threshold and acquisition enable. Applicable outputs include enable, enabled, stop, stop acknowledgement and readback-kind. Freeze one CLI: `doctor`, `validate-config`, `run`, `record`, `report`. Advertise a command only after its implemented invocation and documentation have been exercised.

Simulation binds to localhost with explicit Channel Access discovery settings. One training instance owns the configured ports in the first release. Occupied ports or duplicate ownership fail clearly. Simulation never selects hardware automatically. A physical connection has one owner and serialized bounded operations; command identities prevent a delayed reply from acknowledging a newer request. Timeout, stop, reconnect and restart invalidate pending commands and never replay motion, enables or energizing operations. Large waveforms, images and events use suitable file/acquisition services; publish controls, status, summaries and references through EPICS.

Repairs are made only in a named release working copy and traced through `REPAIR_REGISTER.json`: original source/hash, changed behavior, regression scenario, affected lesson and evidence. Preserve integer event IDs, acquisition formats and measured/calculated distinctions in downstream applications.

## Implementation sequence

B0 repairs the planning foundation: current records and links, source relocation, false historical output claims, PV/CLI/phase agreement, catalogue, reuse/repair registers, work packages, acceptance matrix and fresh runtime/storage inventory. At the foundation inspection, `df -h` reported approximately 19 GiB free on PSSD and 2.3 GiB on the internal data volume. These are a dated snapshot; recheck before installation, copies, testing and rendering. Do not delete unrelated data. New code and outputs belong under `releases/<version>/` inside this project; central PSSD indexes remain outside the write boundary.

| Batch | Source cases | Complete increment |
|---|---|---|
| B1 | 1, 6 | Dual-colour LED, button/counter; first complete beginner lesson |
| B2 | 2, 7, 8, 10, 11, 23 | RGB and digital inputs |
| B3 | 12, 13, 14, 15, 16, 17 | ADC, rain, joystick, potentiometer, Hall, analog temperature |
| B4 | 18, 19, 20, 21, 28, 33 | Sound, light, flame/smoke teaching modules, obstacle, tracking |
| B5 | 25, 27, 29, 30, 31, 32 | Temperature/humidity, LCD, pressure, inertial sensor, RTC |
| B6 | 22, 24, 26, 34, 37, 39 | IR, ultrasonic, encoder, RFID, PIR, ToF distance |
| B7 | 4, 5, 9-1, 9-2, 35, 36 | Relay, laser-module lesson, buzzers, fan, stepper |
| B8 | 38, 40, 41 | Optical teaching sensor, matrix display, integrated temperature |

All 41 canonical cases appear exactly once. Missing case 3 remains an inventory gap; 11 duplicate notebook copies are aliases, not additional lessons. Every batch includes code, actual local IOC/client tests, a desktop workflow, recording/save/reopen and equivalent EN/ZH manuals. B1 is the first usable release; later batches must not postpone its acceptance.

B9 integrates one bounded family at a time: (1) WAGO process I/O/vacuum/gas simulation; (2) serial/TCP SCPI and magnets; (3) native EPICS crate clients, then CAN/SNMP; (4) timing/acquisition; (5) cameras/optics/motion; (6) existing scanner/analysis bundles; (7) optional numerical jobs. Exact models expose their own capabilities; a family adapter must not fabricate an output-enable command absent from a model.

Physical commissioning is parallel but separately gated: verify one board, one input and one low-energy output first. Each device requires exact model/revision, electrical specifications, supply/driver stages, wiring/profile, address allocation, readback meaning, operator procedure and measured acceptance tolerances. Verify WAGO register numbering, signedness, scale, word/bit order and startup behavior for the actual stack. Unidentified equipment does not block simulators. Smoke/flame modules and optical teaching sensors do not establish safety or medical performance.

## Manuals and friendly operation

Maintain eight document families: Start Here; installation/troubleshooting; electronics/interfaces/EPICS fundamentals; per-experiment operation/connections/principles; device/protocol/PV reference; scans/recording/analysis; developer update/release guide; physical commissioning/maintenance records.

Each lesson contains goal, prerequisites, verified/unverified exact-model BOM, editable schematic/terminal or board drawing, wire table, physical-pin/BCM numbering, supply/signal direction/driver stages/bus allocation, guided actions and expected observations, PV types/units/limits/quality/time, equations/assumptions/worked example, output paths/plots/logs/reproduction, injected faults/troubleshooting/cleanup and separate simulated/physical acceptance sheets. Wiring lacking model verification is a draft. A conceptual drawing is not an approved physical connection.

Maintain equivalent separate EN/ZH Markdown, TeX, PDF, DOCX and HTML. Generate PV/connection/status tables from shared records. Use Pandoc for HTML/DOCX/TeX and XeLaTeX for PDF, preserving source generators and build logs. Record export success and rendered visual inspection separately for every format/language. The website offers Start Here, lessons, devices, protocols, PV search, connections, troubleshooting, developer updates, downloads and evidence status; language switching retains the current lesson. It works offline and contains no device-write controls.

Friend journey: Open → check environment → choose lesson → start simulation → observe → save → open results → stop → reopen. A portable release cannot depend on owner Downloads paths, private endpoints or physical devices. Fresh-user targets are first virtual result within 15 minutes after dependencies, identifying mode in 5 seconds, locating saved results in 1 minute and recovering an injected disconnect within 3 minutes using the guide. Reopening a configuration sends no unintended device command. These are unmeasured targets until observed with a fresh user. macOS is the first verification platform; Pi/Linux and Windows need separate support evidence.

## Acceptance and completion

Record independent statuses for inventory, source inspection, implementation, model behavior, actual IOC/client integration, UI workflow, EN/ZH content, each export format and physical acceptance. `ACCEPTANCE_MATRIX.json` defines required scenarios and evidence; no row inherits a pass from another evidence class. A built document is not a visual review; an offscreen UI check is not a fresh-user task; a simulator pass is not hardware acceptance.

Required behavioral scenarios are normal operation, invalid values, stale data, disconnect/reconnect, late replies, resource conflicts, output limits, stop, restart and recording failure. A run bundle includes schema/configuration/source versions and hashes, UTC timestamps, commands, quality, scalar data, event logs, raw-file references and evidence class. Preserve integer acquisition identifiers and original raw formats. Explicitly record failure, omission, skip and untested platforms.

Before each release, run affected tests, verify PV/config/manual agreement, rebuild affected documents, inspect every rendered PDF/DOCX page, exercise offline navigation/search/language switching and save/reopen/beginner tasks, and preserve the preceding working release with compatible configuration. Record rollback and migration steps without overwriting historical runs. Completion applies only to the declared tested scope. B1 can be accepted while later cases, adapters, fresh-user trials or physical devices remain pending and visible.

## Record locations and reproduction

This folder contains `MASTER_PLAN_EN.md`, `MASTER_PLAN_ZH.md`, `LAB_CATALOGUE.json`, separate `SOURCE_REUSE_REGISTER_EN.md`/`_ZH.md`, `REPAIR_REGISTER.json`, `WORK_PACKAGES.json`, `ACCEPTANCE_MATRIX.json`, `FOUNDATION_VALIDATION.json` and the metadata-only generator `build_foundation_records.py`. Run it from this folder with an existing Python 3 interpreter and `PYTHONDONTWRITEBYTECODE=1`; it reads only explicitly listed source files, hashes bytes and reads project JSON, then rewrites only its JSON records in this folder. It never imports source packages, executes notebook cells or starts an IOC. Generated records are a foundation snapshot; release-specific test results remain in their own evidence directories.
