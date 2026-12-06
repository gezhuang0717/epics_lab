# EPICS Practice Project Detailed Plan

Revision 2026-10-21.2 · Europe/Helsinki · planning and documentation only

## What this revision provides

The goal is a complete learning and control package for the 41 distinct supplied kit experiments, with a consistent EPICS interface, virtual exercises, later physical tests, detailed connections, and usable English and Chinese documentation. This revision defines how to build, update, test and hand the package to a friend. It adds file-level code work, a requirement row for each case, manual contents, a novice journey and observable completion criteria.

No IOC, hardware adapter or production control panel is implemented by this planning revision. The planning HTML and downloadable documents describe the proposed system. Product commands shown as examples in the specifications are not available launch commands yet.

The working root is `/Volumes/PSSD/codex/epics`. Revision 1 remains preserved in `planning/2026-10-21.1/`. This revision is in `planning/2026-10-21.2/`. Both named Downloads collections remain unchanged. The shared conversation is recorded in revision 1; its user-reported Pi 4, Arduino, BBB and camera establish the intended learning route, while current physical models remain unverified.

## How to read and use the plan

Start here, then read the code update plan and the manual and usability plan. The case matrix is the lesson catalogue; its JSON/CSV contains detailed requirements and status fields. The work package register defines the order and acceptance gates. The generated planning portal links these documents, offers lesson search and provides downloads. It contains no device-control operations.

| Reader | Start with | Decision or task |
|---|---|---|
| Owner | This master plan and work packages | Confirm the next bounded implementation batch and track actual completion |
| Learner or friend | Manual and usability plan | Understand the planned first-run journey and required help |
| Developer | Code update plan and case requirements | Reuse sources, implement adapters and preserve contracts |
| Hardware operator | Connection and acceptance requirements | Supply verified identities, pinouts, measurements and commissioning evidence later |
| Next AI or maintainer | Root handoff and current index | Continue at the next open task without repeating the inventory |

## Scope and source learning

The kit folder contains 52 notebooks with 41 distinct contents, 11 duplicate copies and six Python helpers. There is no case 3. The course retains each source case ID, including 9-1 and 9-2, and assigns lesson IDs separately so the combined introductory lesson can use cases 1 and 6 without hiding either source.

The first source collection supplies Pi examples, WAGO configurations, laboratory EPICS records, electronics references and instrument material. The added IGISOL collection supplies existing caproto simulation, Flask demo/live separation, pcaspy/PyQt teaching examples, Arduino Ethernet control and larger operator/scanning projects. Review existing abstractions before creating replacements. Compare duplicate/versioned source trees by actual content, dependency history and suitability; filenames and archive dates alone do not establish the correct baseline.

Source reading has expanded to the code cells of every canonical kit notebook. This is static inspection only. Findings include undefined cleanup variables, inconsistent status variables, unbounded loops, RTC writes during import, fragile temperature parsing and misleading model names. Each finding must be confirmed, repaired and tested in a versioned working copy. Source outputs and comments are not proof that an exercise worked on the present hardware.

## Why the architecture is structured this way

Device behavior, transport, EPICS publication and presentation have different responsibilities. A backend owns one physical connection and returns values plus quality. The IOC publishes the contract. Panels display current state and issue validated requests. Logging records what actually happened. A lesson combines these components with explanation and tests.

The proposed layers are:

1. Device specifications and configuration: identity, units, parameter limits, resource ownership, PV names and wiring references.
2. Backends: deterministic simulator first, then Pi/Linux, Arduino serial, WAGO Modbus and individual instrument protocols.
3. IOC: common PV contract, connection state, timestamps, alarms, commands and acknowledgements.
4. Clients: command-line examples, a reusable operator panel and bounded scans.
5. Evidence and manuals: run reports, saved data, connection drawings, lessons and bilingual exports.

The first IOC candidate is caproto, which supports Python Channel Access clients and servers and lists simulation and learning among its uses. Traditional EPICS Base/asyn/StreamDevice and EPICS Modbus are later comparison and integration tracks. Exact versions will be chosen after compatibility checks. [caproto](https://github.com/caproto/caproto), [EPICS Modbus](https://epics-modbus.readthedocs.io/en/latest/).

Use the same semantic contract for virtual and physical devices, with distinct PV prefixes and visible mode. Simulators implement ranges, delays, disconnections and device faults; they do not establish electrical behavior, calibration or hard real-time timing. Requested values, transport acknowledgements, driver state and independently measured physical readbacks are separate quantities.

## Release sequence and useful increments

| Increment | Contents | Required visible outcome |
|---|---|---|
| B0 source contracts | Canonical sources, licence/dependency review, case requirements, source-defect register, portable configuration design | A reviewer can trace every source case and see unresolved physical assumptions |
| B1 first virtual lesson | Simulator, IOC, LED/button/counter, small operator screen, logging, EN/ZH quick start | A new user completes the first simulated experiment and opens its saved result |
| B2 sensor groups | Digital inputs, ADC/analog, environment and I²C/SPI/UART/1-wire groups | Each group has device-specific data quality, calibration/units and injected-fault examples |
| B3 outputs and integration | Displays, IR, relay/buzzer, motion/encoder and case 41 | Stop, restart, resource conflicts and output limits behave as specified in simulation |
| B4 laboratory adapters | WAGO mock map, serial IOC comparison, selected IGISOL patterns, later instrument simulators | Reuse is documented; model-specific mappings and live prerequisites are explicit |
| B5 physical commissioning | Verified first board, one input and low-energy output, then selected groups | Real measurements and operator records exist for the tested subset only |

The first coding session should implement a narrow part of B0/B1: source baseline choice, one contract, one simulator, one IOC/client path and one complete lesson. Do not wait for the whole course or every manual before making this usable increment. Documentation and usability checks belong in each increment.

## Device and protocol coverage

The case requirements define every experiment separately: digital inputs/outputs, PWM, MCP3008 analog conversion, remote/encoder/RFID decoding, distance, environmental and inertial sensors, displays/RTC, motors and the combined temperature lesson. Each row specifies proposed channels and units, resource dependencies, simulation scenarios, later physical acceptance and source defects.

Four physical integration questions remain open without blocking simulation: exact board and OS; exact module revisions and electrical levels; supply/driver/connector details; and WAGO controller plus ordered I/O modules. Camera and BBB are extension tracks with their own interface checks. Integrated lessons must resolve repeated GPIO assignments and the MPU6050/DS1307 default address collision. Source address/pin settings are evidence of the supplied example, not approved wiring for the user's boards.

## User experience and friend handoff

The default experience is simulation. A new user selects language, opens the quick start, checks the environment, launches one lesson, changes a value, observes the response, saves a run and locates the result. Hardware mode is an explicit separate choice tied to a verified profile. The novice screen shows mode, connection, last valid sample, requested/actual values, recording state and output folder.

Proposed measurable usability goals, to be validated later, are: first virtual result within 15 minutes after dependencies are installed; current mode identifiable within 5 seconds; saved result opened within 30 seconds; one injected communication failure diagnosed and recovered using the guide within 3 minutes. These are design targets, not measured achievements. Ask a friend or fresh tester to attempt the tasks without spoken coaching before calling the release user-friendly.

A friend receives a reviewed portable release with sample data, simulator, locked dependencies, setup/start scripts, EN/ZH guides, licence notices and troubleshooting. It must not require the author's absolute Downloads paths, private IP addresses, account credentials or hardware to try the introductory simulator. Windows and Linux support receive explicit tested/unverified labels; macOS documentation generation is not cross-platform product validation.

## Manuals and project website

Provide a quick start, learner course, installation guide, per-experiment connection/operation/principles guide, developer maintenance guide, PV/protocol reference, test/reproduction guide and later commissioning book. Each has separate equivalent EN/ZH canonical content, diagrams and MD/TeX/PDF/DOCX/HTML outputs. Use tables and generator data for PVs, wires and test status so formats do not drift.

The documentation site is the entry point for learning and reference. It needs a Start Here route, lesson catalogue, protocol/device index, search, language switching, wiring figures, output examples and downloads. Device controls are a separate later component; a documentation page must not quietly enable writes to hardware.

The current planning exports are a first demonstration of document packaging only. Their successful generation does not mean the course, launcher, tested code or operational manuals already exist.

## Validation and evidence

| Evidence class | What must be recorded | What it establishes |
|---|---|---|
| Source and static | Source hash, inspected cells/files and defect notes | Source presence and inspection findings |
| Model behavior | Fixture/seed, expected values, boundary/fault scenarios | Simulator logic for specified conditions |
| IOC and client integration | Real local IOC process, network configuration, PV get/put/monitor and timestamps | Channel Access integration under the tested local setup |
| GUI and workflow | Observed tasks, screenshots, saved/reopened outputs | The exercised interface behavior |
| Document and export | Language coverage, links, build logs and rendered-page review | Readable and consistent planning/manual artifacts |
| Physical device | Model/serial, wiring/profile, operator, measurements, tolerances and logs | Only the connected devices and conditions actually tested |

Run records include an ID, configuration/source version, command, environment, start/stop, exit status, data paths and explicit evidence class. A failed or skipped prerequisite stays visible. A software command acknowledgement alone does not establish relay contact state, motor position, exposure time or calibrated sensor accuracy.

## Updating code without losing working versions

Preserve originals and accepted releases. Import a selected source baseline with hashes and a small changes-from-source record. Keep modifications in the active versioned release. For each update: name the affected lessons/PVs/configuration, change the working copy, run relevant model/integration/workflow checks, regenerate affected manuals, inspect outputs, record limitations, and promote a new version only when its stated gate passes.

Configuration, result and PV contracts need explicit versions. Migrations must retain old runs and explain any incompatible field or name change. Rollback selects the prior release and its compatible configuration; it does not delete newer evidence or overwrite original sources. Future Git operations and publication targets are handled as separate actions with the relevant repository and privacy verified.

## Resources and unresolved decisions

This planning turn measured approximately 6.3 GiB free on PSSD and 625 MiB on the internal data volume. Keep authored content and outputs on PSSD, reuse installed runtimes, and inspect capacity before copies, builds and rendering. Do not delete unrelated files or install a large toolchain to complete a planning document.

Resolve runtime compatibility and source licences during B0. Resolve physical identity, wiring, supply, bus and register mapping before the affected hardware task. Decide whether an operator web gateway is needed after the local client workflow works. These decisions have different deadlines; they should not all hold up the first simulator.

## Definition of a completed course release

A release is ready for its stated scope only when its included case rows, code, documentation, configurations and evidence agree; the promised simulator lessons work from a clean reviewed package; output paths and recovery steps are clear; equivalent EN/ZH deliverables render correctly; and a fresh user completes the defined tasks. Hardware remains explicitly unverified for cases that have not passed physical acceptance.
