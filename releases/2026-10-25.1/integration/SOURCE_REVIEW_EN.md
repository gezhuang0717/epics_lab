# All-server source audit and future integration findings

25 October2026. This is a complete bounded source inventory and offline macro check, not a claim that the old hardware servers run.

## How to use this review

Start with the existing simulator and its setup manual. Use the12-family table below to choose one future adapter. Confirm the exact equipment label and wiring profile, repair its declared dependencies, then progress from protocol fixtures to local IOC/client tests to operator-observed hardware tests.

The JSON/CSV files retain hashes, lines, original file names, safe namespace mappings, macros, record fields, Modbus maps and dependency closure. Production PV names/endpoints are redacted. Original sources and both recovery trees are read only.

## What was inspected and checked

157 regular files,1479054bytes;12families; all156text files read by the static scanner;6Python files AST-parsed without importing.352record definitions,574substitution rows,81Modbus map declarations and36transport declarations include backups/alternate snapshots. These are source counts, not live device/PV counts.

Official EPICS msi checked all22substitution files and88template blocks. Original checkout:5full files expand (one empty),17blocked;28blocks expand550records. With hash-bound IGISOL recovery candidates:19full files expand,3blocked;85blocks expand2785records. Remaining3blocks require external asynRecord.db. msi is macro expansion only; no IOC was started, no database was loaded and no device was contacted.

19recovered global templates match the selected sibling copy byte for byte; this does not establish full-tree identity. SeeSERVER_REUSE_PROVENANCE.json for the original157-file comparison and5HPRF candidate files.

| Family | Files | Record definitions | Substitution rows | Modbus declarations | Interface / future owner |
|---|---:|---:|---:|---:|---|
| `mrtof_pressure` | 4 | 1 | 0 | 0 | TCP serial server -> RS232 VACOM binary frame/ASCII payload; `vacom_pressure` |
| `spigrf` | 3 | 22 | 1 | 0 | VXI-11 Ethernet; `rf_generator` |
| `teslameter` | 3 | 0 | 0 | 0 | RS232 VISA ASRL, separate TCPIP VISA candidate; `rbd_picoammeter + unverified_teslameter` |
| `traprf` | 10 | 96 | 17 | 0 | VXI-11 Ethernet/GPIB; `rf_generator` |
| `wago_collinear` | 10 | 10 | 13 | 2 | Modbus TCP + Channel Access; `wago_process_io + steer_focus_bridge` |
| `wago_collinear_hammer` | 4 | 12 | 12 | 2 | Modbus TCP; `wago_process_io` |
| `wago_cooler` | 23 | 35 | 204 | 20 | Modbus TCP; `wago_process_io` |
| `wago_frontend` | 23 | 80 | 219 | 26 | Modbus TCP; `wago_process_io` |
| `wago_igisol_gas_recycling` | 3 | 1 | 3 | 2 | Modbus TCP; `wago_process_io` |
| `wago_mrtof` | 44 | 53 | 18 | 9 | Modbus TCP; `wago_process_io` |
| `wago_trap` | 22 | 28 | 44 | 20 | Modbus TCP; `wago_process_io` |
| `wago_vertical` | 7 | 14 | 43 | 0 | Modbus TCP candidate; map absent; `wago_process_io` |

## Per-family route and exact identity limits

### mrtof_pressure

VACOM ATMIGRAF 100 pressure readout through Ethernet-RS232 bridge.

Dependencies: EPICS Base, asyn, StreamDevice.

Future isolated prefix: `TRAIN:SIM:LEGACY:MRTOF_PRESSURE:`.

Exact WAGO controller/terminal order or instrument model is not established by the folder name. Need inventory label, matching manufacturer manual, connector/pin schedule, supply/logic ranges and measured readback. Source maps/limits are not approved future wiring.

### spigrf

SPIG RF generator via external hprf driver and VXI-11.

Dependencies: EPICS Base, asyn, vxi11, external hprf_driver/hprfIOC, missing envPaths-linux.

Future isolated prefix: `TRAIN:SIM:LEGACY:SPIGRF:`.

Exact WAGO controller/terminal order or instrument model is not established by the folder name. Need inventory label, matching manufacturer manual, connector/pin schedule, supply/logic ranges and measured readback. Source maps/limits are not approved future wiring.

### teslameter

RBD picoammeter CA server plus separate unverified VISA teslameter probe.

Dependencies: Python, pcaspy, numpy, PyVISA, working VISA backend.

Future isolated prefix: `TRAIN:SIM:LEGACY:TESLAMETER:`.

Exact WAGO controller/terminal order or instrument model is not established by the folder name. Need inventory label, matching manufacturer manual, connector/pin schedule, supply/logic ranges and measured readback. Source maps/limits are not approved future wiring.

### traprf

Trap RF generators via external hprf driver and VXI-11/GPIB.

Dependencies: EPICS Base, asyn, vxi11, external hprf_driver/hprfIOC, ACE runtime in legacy launcher.

Future isolated prefix: `TRAIN:SIM:LEGACY:TRAPRF:`.

Exact WAGO controller/terminal order or instrument model is not established by the folder name. Need inventory label, matching manufacturer manual, connector/pin schedule, supply/logic ranges and measured readback. Source maps/limits are not approved future wiring.

### wago_collinear

Collinear analog supplies/pressure and bidirectional steer-focus CA bridge.

Dependencies: EPICS Base, asyn, modbus, global_wago_templates, pcaspy, CaChannel, epicsPV.

Future isolated prefix: `TRAIN:SIM:LEGACY:WAGO_COLLINEAR:`.

Exact WAGO controller/terminal order or instrument model is not established by the folder name. Need inventory label, matching manufacturer manual, connector/pin schedule, supply/logic ranges and measured readback. Source maps/limits are not approved future wiring.

### wago_collinear_hammer

Grounding hammer, door and HV request/interlock logic.

Dependencies: EPICS Base, asyn, modbus, global_wago_templates.

Future isolated prefix: `TRAIN:SIM:LEGACY:WAGO_COLLINEAR_HAMMER:`.

Exact WAGO controller/terminal order or instrument model is not established by the folder name. Need inventory label, matching manufacturer manual, connector/pin schedule, supply/logic ranges and measured readback. Source maps/limits are not approved future wiring.

### wago_cooler

RFQ cooler/platform I/O, supplies, pressure and current conversion.

Dependencies: EPICS Base, asyn, modbus, global_wago_templates.

Future isolated prefix: `TRAIN:SIM:LEGACY:WAGO_COOLER:`.

Exact WAGO controller/terminal order or instrument model is not established by the folder name. Need inventory label, matching manufacturer manual, connector/pin schedule, supply/logic ranges and measured readback. Source maps/limits are not approved future wiring.

### wago_frontend

Frontend/SPIG/cave/switchyard vacuum, supplies and interlock logic.

Dependencies: EPICS Base, asyn, modbus, global_wago_templates.

Future isolated prefix: `TRAIN:SIM:LEGACY:WAGO_FRONTEND:`.

Exact WAGO controller/terminal order or instrument model is not established by the folder name. Need inventory label, matching manufacturer manual, connector/pin schedule, supply/logic ranges and measured readback. Source maps/limits are not approved future wiring.

### wago_igisol_gas_recycling

Gas-recycling enable conditioned on exhaust/blower status.

Dependencies: EPICS Base, asyn, modbus, global_wago_templates.

Future isolated prefix: `TRAIN:SIM:LEGACY:WAGO_IGISOL_GAS_RECYCLING:`.

Exact WAGO controller/terminal order or instrument model is not established by the folder name. Need inventory label, matching manufacturer manual, connector/pin schedule, supply/logic ranges and measured readback. Source maps/limits are not approved future wiring.

### wago_mrtof

WAGO MR-TOF I/O, Spellman analog control, temperature and relay selection.

Dependencies: EPICS Base, asyn, modbus.

Future isolated prefix: `TRAIN:SIM:LEGACY:WAGO_MRTOF:`.

Exact WAGO controller/terminal order or instrument model is not established by the folder name. Need inventory label, matching manufacturer manual, connector/pin schedule, supply/logic ranges and measured readback. Source maps/limits are not approved future wiring.

### wago_trap

Trap/platform/extraction I/O, steering and bend calculations.

Dependencies: EPICS Base, asyn, modbus, global_wago_templates.

Future isolated prefix: `TRAIN:SIM:LEGACY:WAGO_TRAP:`.

Exact WAGO controller/terminal order or instrument model is not established by the folder name. Need inventory label, matching manufacturer manual, connector/pin schedule, supply/logic ranges and measured readback. Source maps/limits are not approved future wiring.

### wago_vertical

Offline/vertical beamline supply and vacuum definitions; startup missing.

Dependencies: EPICS Base, asyn, modbus, global_wago_templates, missing startup/process map.

Future isolated prefix: `TRAIN:SIM:LEGACY:WAGO_VERTICAL:`.

Exact WAGO controller/terminal order or instrument model is not established by the folder name. Need inventory label, matching manufacturer manual, connector/pin schedule, supply/logic ranges and measured readback. Source maps/limits are not approved future wiring.

## Required source repairs and regression scenarios

### R01 Dependency closure and versions

`all .cmd / substitutions`

Recover global templates from the hash-recorded IGISOL candidate, then supply compatible Base/asyn/modbus/StreamDevice/HPRF builds. A recoverable reference is not the original installed revision.

### R02 Namespace, endpoint and resource ownership

`all .cmd / .db / .py`

Replace laboratory endpoints and production PV names in a new profile. One physical connection has one owner. Eight endpoint hash groups occur in more than one family, including historical variants; do not launch every legacy IOC together.

### R03 Startup processing and command replay

`wago_mrtof/db/bo_bit.template:7; global templates`

PINI YES/1/RUNNING and initialization fanouts can process outputs or restore requested/on-off values. The recovered bo_bit template also scans outputs every0.1s. Stage read-only startup, explicit enable and no output replay; test restart/reconnect separately.

### R04 Do not inherit bypass as a safety decision

`recovered spellman_MPS_series_io_with_interlocks.template:64-147`

The legacy template contains a low-demand threshold branch and a 1200-second temporary interlock bypass. Preserve as reviewed historical logic only; a future hardware profile needs separately approved hardwired protection and policy.

### R05 Verify the actual process image

`all drvModbusAsynConfigure declarations`

Function2/4 reads and5/6 writes, lengths, signedness, masks and 512/256 offsets are source settings only. Confirm exact WAGO controller, ordered modules, terminal widths and electrical ranges before connecting.

### R06 Separate device calibration

`wago_mrtof/db/WAGO_analog_IO.template:35; mrtof.substitutions:4-12`

A hard-coded correction is embedded in the template instantiated for multiple channels. Re-establish per-device calibration, polarity, units and measurement evidence; do not carry one supply correction to every channel.

### R07 Complete and reconcile startup files

`wago_frontend/st_frontend.cmd:46; wago_vertical`

Frontend calls modbusInterposeConfig for a commented-out transport; vertical contains no startup script. Resolve these explicitly and select current files over backups before declaring any native IOC usable.

### R08 Remove import-time device discovery/open

`teslameter/teslaing.py:4-8; picoammeter.py:24`

teslaing.py enumerates VISA resources and opens a TCPIP resource at import; picoammeter.py creates a VISA resource manager at import. Constructors/start methods must own deferred connection and bounded cleanup.

### R09 RBD parser and transaction errors

`teslameter/picoammeter.py:44-114`

Constructor writes filter/range/interval defaults. Identification assumes a nonempty reply; sample parser assumes field count, numeric value and a supported SI prefix. Add strict model/response/unit checks, finite timeouts and invalid-data quality; preserve valid negative current.

### R10 Align writable PV schema and worker lifecycle

`teslameter/pcaspy_picoammeter.py:14-89`

Only Current and Filter are declared. Range/Interval are mapped but not declared; RESET/TEST/ACKNOWLEDGE queue types are not handled. Writes lack explicit success, broad exceptions hide failures, reads lack a failure path and cleanup can reference an uncreated driver. Add serialization, bounds, error status and guaranteed shutdown.

### R11 Steer/focus initialization and races

`wago_collinear/steer_focus/steer_focus_EPICS_functionality.py`

Initialization writes CA values, recursive reconnect can grow the stack, callbacks race with polling and two-plate updates are not atomic. Separate pure forward/inverse equations, finite validation and acknowledgement from explicit serialized output application; cancellation must not reverse relay polarity on reconnect.

### R12 VACOM framing, CRC and timeout

`mrtof_pressure/moxa-mrtof-pressure.proto:6-18; PDFpp23-27`

The source requests ASCII mbar data in a24-byte VACOM frame, so %f is plausible. Validate full response length, ACK/NAK, command, finite value and CRC16(0xA001, init0xFFFF). The300ms reply limit is shorter than the manual500ms maximum. Test fragmentation, corruption, timeout and resynchronization.

### R13 Model-specific RF capability and identity parsing

`recovered labctl/epics_patches/hprf/hprf_driver.cpp:441-481,595-637`

The patched candidate recognizes33120A/33210A/33220A/33250A/33520B. For33120A query_output assumes true and set_output returns success without sending OFF. char model[10] with sscanf width10 also leaves no space for a terminator for a10-character token. Inspect/repair the working copy and test exact models before compiling or using hardware.

### R14 Duplicate alarm fields and accepted short rows

`12 record definitions listed in SERVER_SOURCE_INVENTORY.json`

Twelve records repeat HSV or ZSV. The37 short substitution rows omit a trailing SCAN column that the recovered bo_bit template does not consume; their official macro expansion succeeds. msi also accepts comma/whitespace delimiters, including vertical adjacent quoted values. These accepted formatting cases are not syntax defects. Verify intended alarm fields and recheck macro contracts if the selected template changes.

### R15 Source licence and publication

`README.md; recovered templates and HPRF headers`

Repository README is a stock template with no actual licence grant. Recovered driver has authorship but no licence declaration in the inspected files. Keep original licensed/raw material and private expansions local; publish independently authored interfaces only after a licence/provenance review.

## Read-only protocol facts from the supplied VACOM manual

The supplied32-page July2012manual identifies ATMI100 / ATMIGRAF100 with ATMION gauge. Printedp9 (PDFp11): RS23219200baud8N1. Printedp12 (PDFp14):9-pin female, shielded straight-through serial extension; the connector drawing must be checked against the exact purchased unit. Printedpp21-25 (PDFpp23-27):24-byte frame,16-byte payload, little-endian multibyte data and CRC16polynomial0xA001/init0xFFFF. Pressure-string read is command0x20/subcommand0x10. No firmware, calibration, degas or setpoint commands were sent. Raw manufacturer PDF remains in the original folder.

## Reproduce and review outputs

```sh
cd /Volumes/PSSD/codex/epics/releases/2026-10-25.1
../../runtime/py312/bin/python -B integration/tools/audit_servers.py
../../runtime/py312/bin/python -B integration/tools/check_sources.py
../../runtime/py312/bin/python -B integration/tools/review_reuse.py
```

Source comparison uses the local IGISOL recovery tree; msi uses the existing EPICS Base7.0.5binary. Supply --msi/--recover-from if local paths differ. Do not add these raw startup scripts to an auto-launch service.

| Output | Purpose |
|---|---|
| [SERVER_SOURCE_INVENTORY.json](SERVER_SOURCE_INVENTORY.json) | All files/families/records/instances/ports/maps/dependencies |
| [SOURCE_REPAIRS.json](SOURCE_REPAIRS.json) | 15bilingual repair and commissioning gates |
| [PYTHON_PV_SCHEMA.json](PYTHON_PV_SCHEMA.json) | Actual2RBD declarations and5steer-focus soft PVs |
| [SERVER_REUSE_PROVENANCE.json](SERVER_REUSE_PROVENANCE.json) | Hashes, comparison and recovery candidates |
| [SERVER_OWNERSHIP_CONFLICTS.json](SERVER_OWNERSHIP_CONFLICTS.json) | Shared endpoint hash groups |
| [Macro baseline](evidence/SOURCE_MACRO_CHECK.json) / [recovered candidates](evidence/SOURCE_MACRO_RECOVERY_CHECK.json) | Official offline expansion receipts |

Skipped: native device-support builds, actual protocol exchange and physical testing. Risks: unresolved models/wiring, legacy startup writes/bypass logic, unknown source licences and unsupported RF output-disable behavior remain commissioning blockers.
