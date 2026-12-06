# Code update and release plan

21 October 2026 · planning revision 2 · **proposed work only**

## What this plan contains

This is the implementation specification for the EPICS learning package requested by the owner. It extends the [first project plan](../2026-10-21.1/PROJECT_PLAN_EN.md), using the [source manifest](../2026-10-21.1/SOURCE_MANIFEST.json). No product code, dependency installation, IOC execution or hardware operation is part of this revision. Every implementation path and command below is proposed, unless explicitly described as an existing reference. The next three batches establish a reliable pattern; later bounded batches complete all 41 distinct kit cases.

Originals remain in the two Downloads collections. New implementation belongs under `/Volumes/PSSD/codex/epics/releases/<version>/`; `v0.1.0-dev` is the proposed first working version. Keep earlier releases and record source hashes, reuse decisions and local changes. Source licences and redistribution rights must be checked before copying vendor material into distributable packages.

## How the existing code will be updated

| Existing reference | Decision and proposed change | Proof needed |
|---|---|---|
| WAGO kit notebooks and six helpers | Reuse algorithms and teaching sequence where justified; extract pure decoding/conversion functions into small modules. Replace notebook infinite loops with managed acquisition tasks. Preserve an annotated notebook route later. | Source-cell mapping, conversion fixtures, cleanup/fault tests, EN/ZH lesson coverage. |
| Alternate Pi kit examples | Compare canonical code cells, dependencies and wiring text with the existing set. Keep meaningful improvements; record identical aliases once. | Content comparison receipt; no filename-based assumption of recency. |
| IGISOL `labctl/labctl/ioc/sim_ioc.py` | Extend the existing caproto/backend/facility pattern when its contract fits. Compare its state ownership and verification hooks before creating an abstraction. | Small contract comparison and isolated IOC/client test. |
| IGISOL `magnet-epics-python-drivers-main` | Reuse one connection owner, bounded write queue, polling and reconnect concepts. Adapt startup behavior and separate acknowledged settings from measurements. | Fake transport traces, timeout ordering, stale data and no startup-write tests. |
| IGISOL `pymassscanner-zhuang/simple_epics_server.py` and `epics_GUI_demo.py` | Retain as teaching comparisons for pcaspy/PyQt5/epicsQt. Choose one primary learning client; do not maintain several equivalent frontends initially. | Dependency/platform comparison; PV type and monitor compatibility checks. |
| IGISOL `epics-web-main/igisol_pressures/app.py` | Reuse demo/live-provider separation and JSON sanitizing ideas. Its control route requires explicit access design before adaptation. Documentation and live control stay separate processes. | Read-only browsing works without a control gateway; unauthorized and invalid writes are rejected in gateway tests. |
| IGISOL Arduino Ethernet platform firmware | Learn framing, limits and calibration; design a smaller versioned USB serial protocol for the first UNO lesson. Ethernet motion remains a separate adapter. | Parser fixtures, disconnect behavior, command IDs and device capability handshake. |
| WAGO IOC startup/templates/substitutions | Reconstruct include dependencies and model-specific register mapping in a clean training configuration. Replace laboratory endpoints with placeholders and opt-in private configuration. | Mock process image, reviewed map, no implicit startup output processing. |

A comparison record will classify each item as `reuse`, `extend`, `replace-with-reason`, `reference-only` or `defer`, with source hash, licence status, changed behavior and test IDs. “Copied” is not an acceptance state. Other Mac projects are consulted selectively for an identified gap; broad personal-file scans are outside scope.

## Ordered file and module work

All paths in this table are relative to the proposed release root. They are not existing deliverables.

| Order | Proposed files | Responsibility and completion condition |
|---|---|---|
| 1 | `provenance/source_reuse.csv`, `provenance/defects.csv`, `schemas/device.schema.json`, `schemas/run.schema.json` | Record provenance, unresolved defects and versioned device/run contracts; validate a small good/bad fixture set. |
| 2 | `configs/sim/led_button.yaml`, `configs/examples/hardware.template.yaml`, `src/epics_practice/config.py` | Strict configuration parsing, unique PVs, resource claims, units/limits and explicit mode; hardware template is incomplete until verified. |
| 3 | `src/epics_practice/core/{contracts,state,commands,quality,resources}.py` | Typed samples/commands; one state owner; command lifecycle; quality rules; exclusive bus/pin/port ownership. |
| 4 | `src/epics_practice/backends/{base,sim}.py`, `sim/scenarios/*.yaml` | Deterministic, seeded models and bounded fault injection; no real transport imports/opens in SIM mode. |
| 5 | `src/epics_practice/ioc/{server,pv_factory,alarm_mapping}.py`, `catalog/pvs.csv` | Generate PVs and reference tables from one definition; enforce writable/read-only fields, alarms and timestamps. |
| 6 | `src/epics_practice/client/{cli,recorder}.py`, `tools/preflight.py` | Discover, read, set, monitor, stop and record; explain configuration errors and exact result paths. |
| 7 | `src/epics_practice/devices/{digital,adc,temperature,display,motion}.py` | Capability-specific behavior and pure conversions; add only modules required by the current batch. |
| 8 | `src/epics_practice/backends/{pi,serial,wago}.py`, `firmware/uno_led_button/` | Separately packaged hardware adapters; initially proposed interfaces or mock fixtures. Physical transport activation requires a verified profile. |
| 9 | `tests/{unit,contract,integration,scenarios}/`, `docs/{EN,ZH}/`, `tools/build_docs.py` | Validate meaningful behavior and generate equivalent manuals/PV tables. No tests merely mirroring trivial getters. |
| 10 | `release_manifest.json`, `CHANGELOG.md`, `evidence/<run-id>/`, `outputs/<run-id>/` | Reproducible release manifest, checksums, known gaps and evidence-class receipts; connect to project index/handoff. |

Dependencies flow from device algorithms to backend interface to IOC/client; device modules do not import GUI code or directly open sockets. Constructors and imports perform no I/O. Hardware imports are lazy and restricted to the selected adapter. A static content website reads exported data and documentation; it does not acquire device ownership.

## Device, configuration and PV contract

Each device definition includes stable case/device IDs, source references, backend, capabilities, resource claims, sample period, timeout, units/ranges, calibration identifier and startup policy. Hardware adds verified model, board revision, physical/BCM pins or terminal labels, logic/supply levels, bus/address or private endpoint reference. Missing verification is an explicit value, never a guessed default. Unknown fields and unresolved resource conflicts prevent startup. Configuration schema changes require a migration note; the previous file remains available.

Use distinct `TRAIN:SIM:<DEVICE>:` and `TRAIN:HW:<DEVICE>:` prefixes. Candidate common fields are `Mode`, `Connected`, `Quality`, `Heartbeat`, `LastGoodTime`, `Age`, `ErrorCode`, `ErrorText`, `ConfigID` and `DriverVersion`. The catalogue fixes type, units, enum values, limits, update semantics and access for every field. EPICS record metadata and alarm state complement these fields; `Quality` does not replace alarms.

Output-capable devices add `Set`, `Ack`, `Measured` where available, `CommandID`, `CommandState`, `Enable` and `Stop`. `Set` means accepted request; `Ack` means driver/device confirmation at a specified protocol level. `Measured` exists only with an identified measurement channel and evidence kind. Step count, written GPIO state and simulated position are labelled appropriately. Rejected requests produce a visible result without changing acknowledged or measured values. A stop command is idempotent and preempts queued ordinary actions; it does not claim hardware emergency-stop certification.

Sample quality distinguishes valid, initializing, stale, disconnected, invalid and fault. Store last valid data with its original timestamp while raising quality/alarm indicators; never refresh its timestamp merely because a client reconnects. Define per-device stale thresholds and distinguish a paused poll from a new sample. Invalid numerical values and lost serial frames remain identifiable through logs and client rendering. Calibration changes preserve raw readings and record the transformation/version.

Each physical connection has one worker/actor. Bus locks serialize transfers, write queues have bounded length, and command IDs prevent a late acknowledgement being attributed to a newer command. Continuous setpoints may coalesce only when documented; move/step/stop commands never disappear silently. Blocking libraries run outside the IOC event loop with bounded timeouts. Reconnect uses bounded backoff, marks stale data and does not replay motion, enable or other queued physical writes automatically.

SIM starts without hardware dependencies, private addresses or GPIO access. Hardware activation is a separate startup choice and verified profile, not a live toggle in a panel. Hardware initially starts disabled/read-only as appropriate; outputs are not restored from autosaved setpoints. Re-enabling after restart, transport loss or fault is explicit. Define each device’s shutdown and communications-loss behavior; a software attempt to set a safe value is logged as an attempt until confirmed. Controller loss may require firmware/watchdog or physical measures; its behavior is recorded in the later hardware acceptance sheet.

Persist user preferences, calibration and approved configuration separately from process commands. Result files append under a new run ID; disk-full conditions raise a visible recording fault. Mode, configuration hash, clock basis, sample source, command ID and evidence class accompany observations. Log redaction removes credentials and private endpoint details from export bundles.

## Platforms and dependency choices

First validate existing Mac Python/architecture, available EPICS client tooling and storage; the inventory ran under Python 3.8.20, which is evidence of the inventory environment only. Choose and pin a maintained compatible runtime during implementation after checking official package support. A minimal simulation environment contains caproto and the chosen schema/configuration parser. GPIO, I²C/SPI, serial, traditional EPICS and GUI dependencies are optional groups, so a learner can run SIM without platform-specific drivers.

Document separate matrices for Mac arm64/x86_64 if present, the verified Pi model/OS/GPIO library, UNO board/bootloader/firmware tools, BBB and exact WAGO controller/modules. Pi 4 and Pi 5 compatibility is not implied by a kit title. pcaspy/PyQt/epicsQt and the legacy Windows-specific Huckleberry route require separate compatibility decisions. Traditional Base/asyn/StreamDevice/Modbus examples are a later comparison track with explicit versions and build instructions, not prerequisites for first success.

Lock Python dependencies per supported platform; record firmware/toolchain and external module versions in manifests. Separate runtime from documentation/rendering dependencies. Recheck PSSD and internal-volume capacity before environments, copies, tests and rendering; set project-local cache/output paths. Do not copy whole Downloads trees, install system services or alter global shells during a teaching release.

## Source-defect repair backlog

These are static findings to verify in versioned working copies, not current runtime failures.

| ID | Finding | Planned repair and acceptance |
|---|---|---|
| D01 | Case 27 calls `dhtDevice.exit()` although the acquisition variable is `makerobo_dhtDevice`. | One owned cleanup path, including partial startup and read exceptions; fake-device test proves cleanup exactly once. |
| D02 | Case 34 catches `Exception` but prints undefined `e`. | Bind the exception, preserve useful context, disable/close on failure; malformed/truncated frame and reconnect tests. |
| D03 | Case 40 creates `matrix1`/`matrix2` but uses undefined `display`; description is inconsistent. | Confirm actual two-backpack layout, apply properties to the proper objects, verify buffer dimensions/addresses and cleanup. |
| D04 | Case 38 filename MAX30120 conflicts with MAX30102 implementation. | Trace helper/chip identity and register expectations; use a provisional identity until hardware verification; derived physiological values remain teaching outputs. |
| D05 | MPU6050/DS1307 default address collision and repeated GPIO assignments. | Machine-check resource claims; fail combined startup until an explicit alternate-address/bus/wiring profile is selected. |
| D06 | Legacy WAGO paths/templates are incomplete; some outputs process at startup. | Reconstruct dependency bill, audit `PINI`/initialization writes, disable implicit restoration and compare mock transaction traces. |
| D07 | Several source variants, blocking loops and hardware imports obscure ownership. | Compare variants, select canonical sources, introduce bounded tasks and lazy adapters; no-I/O import/configuration tests. |
| D08 | Existing readback terminology may mean confirmed setting rather than independently measured output. | Review protocol/manual semantics and use separate catalogue evidence fields; test that software echoes cannot become physical measurements. |

## Next three bounded implementation batches

1. **B1: foundation and first success, proposed `v0.1.0`.** Complete the source comparison needed for cases 1 and 6; implement SIM LED/button/counter, IOC, CLI, recorder and both language lessons. Exit requires a clean setup path, set→ack→monitor→record→reopen, disconnect/stale/restart scenarios, duplicate-prefix/resource rejection and zero hardware transport opens. The command documentation, generated PV table and output index must agree. Physical connections remain unverified.
2. **B2: six additional lessons, proposed `v0.2.0`.** Cases 12, 14, 15, 25, 27 and 29: ADC, joystick, potentiometer, DS18B20, DHT and LCD. Add conversion/calibration, multi-channel and bounded display contracts; repair D01. Exit requires per-case valid/invalid/stale cases, persistence/reopen, EN/ZH wiring drafts clearly marked unverified, automated PV coverage and reviewed render samples. Additional sensors wait for a later batch rather than expanding this one.
3. **B3: supervised outputs and WAGO mock, proposed `v0.3.0`.** Cases 4, 35, 36 and 41 with simulated relay/fan/stepper/integrated temperature behavior; add one explicit illustrative WAGO process image, clearly separate from any real module map. Exit requires queue/stop/limit/restart/fault tests, combined resource validation, command-versus-measurement labelling and model-map fixtures. Real WAGO register assignment and all hardware acceptance stay pending.

The remaining canonical cases retain individual backlog rows and are implemented in later lots of at most six lessons or one substantial adapter. Completion means all 41 rows close their simulation, integration and bilingual-documentation gates; physical status is tracked independently. BBB, camera, laboratory instruments and traditional IOC comparisons each need their own bounded batch.

## Testing, release and rollback

Use unit tests for decoding, conversions, limits and state transitions; contract tests to run the same expectations against SIM and fake adapters; and a few IOC/client integrations for read/write/monitor, timestamps and alarm transitions. Scenario tests target disconnect during a write, delayed reply, queue saturation, stale reads, malformed data, repeated stop, restart and disk-full recording. Add protocol frame fixtures before physical access. Live-device tests are opt-in, separately selected, and never part of a default test command.

Proposed command interface, **not currently implemented**:

```text
epics-practice doctor --mode sim
epics-practice validate-config configs/sim/led_button.yaml
epics-practice run --mode sim --config configs/sim/led_button.yaml
epics-practice record --prefix TRAIN:SIM: --duration 30 --output outputs/<run-id>/
epics-practice report --run evidence/<run-id>/
```

The implementation must provide exact release-root commands and expected output examples in both languages before those commands are advertised as usable. The first friendly workflow is preflight→choose lesson→start SIM→perform three guided actions→view saved results→stop→reopen; a novice review checks whether these steps work without editing Python or knowing PV names.

Before a release, validate configuration/PV/manual coverage, selected behavior tests, bilingual links and actual generated PDF/DOCX/HTML appearance. Save commands, exit codes, versions, hashes, timing limits and explicit untested items in `evidence/<run-id>/validation.json`. Evidence states are `inventory`, `static-review`, `model`, `ioc-client`, and `operator-hardware`; a higher state requires its own record. A passing simulator does not close an electrical, device-identity or physical-readback gap.

Freeze a release only after its scoped gates pass. Package a manifest, compact examples, source mappings, documentation and known limitations; exclude virtual environments, vendor archives, private configurations and large transient data. Update project README, output index and handoff. Future Git hosting/publishing requires the owner’s selected destination and appropriate authorization; no remote action is part of this plan.

Rollback means stop the new processes, retain its logs/configuration, select the previous immutable release with its matching environment, validate the previous configuration and restart in SIM or disabled hardware mode. Do not replay output commands or downgrade firmware automatically. Configuration migrations need reversible copies; any later firmware rollback requires an explicit board-specific procedure and physical verification.
