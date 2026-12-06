# IGISOL reference audit and installation/connection requirements

25 October 2026 · release 2026-10-25.1 · source inspection and requirements; no physical device tested.

Start with the preserved simulator, then use this guide to turn a chosen real device into a verified integration record. These old manuals are useful references, but several copied examples would not build or would misstate the equipment. Do not run their startup files.

## First result before buying hardware

1. Open `Start_Lab_Studio.command` in this release. Select **Supply sweep**.
2. Click **Start simulation**; wait for fresh **SIM GOOD**. Click **Enable outputs**, then **Run experiment**.
3. Watch requested voltage, simulated readback and current differ during settling or current limit. This is software-model behavior.
4. After the completed run and confirmed STOP, open its saved report. Keep the unique output folder, raw samples, commands and manifest together.
5. Read the separate STUDIO_SETUP_EN/ZH guide for exact local installation and troubleshooting. This audit adds future physical requirements; it does not replace the accepted simulator instructions.

## What was checked and what it proves

All eight authored `.tex` manuals were read as static text. Twenty local PDF references received bounded identity/relevant-text review; their exact pages are recorded in `IGISOL_REFERENCE_AUDIT.json`. Six representative server files were compared. The source register records SHA-256 for each. The whole server-tree audit and isolated tests have separate receipts.

No imported IOC, notebook, script or command snippet was executed. No production network was contacted. A model name or “Ready” in an old laboratory table does not establish that this owner possesses that exact unit. The user-reported training-kit purchase does not establish the identity of WAGO heads, terminals, vacuum hardware or HV crates.

## Source corrections before adapting code

| ID | Finding | Required correction | Source |
|---|---|---|---|
| R01 | The manuals claim verified links or conceptual testing without an attached executed build, protocol trace or hardware receipt. | Treat prose as documentation_reference. Record each actual test separately, with the checked version, command and receipt. | TEX01, TEX02, TEX03, TEX04, TEX05, TEX06, TEX07, TEX08 |
| R02 | The detailed guide says asyn is included in EPICS Base R7.0; its module table repeats the assumption. | Build and pin asyn separately. Add its path, DBD registrations and library to the IOC, then test the resulting binary. | TEX03 38-44 |
| R03 | The 2025 control matrix calls Base 7.1 latest stable; later manuals name 7.0.9. Neither is a compatibility lock. | Choose a real release and complete source asset; verify module compatibility. Do not mechanically replace every old version with a current tag. | TEX01 122-128 |
| R04 | Several examples use modbusAsynConfigure or proc modbusAsynPortDriverConfigure, rather than the documented driver-creation chain. | Use drvAsynIPPortConfigure, modbusInterposeConfig and drvModbusAsynConfigure from a pinned module. Verify every argument in an isolated IOC. | TEX03 103-109 |
| R05 | Links such as @PORT 40001 0 READ and COIL_WRITE are not the documented generic asyn link grammar. | Bind records to explicitly created ports using @asyn or @asynMask and the appropriate interface. Keep bit/word offsets separate from display-style register numbers. | TEX06 137-143 |
| R06 | The examples assume 40001/40201/30001 or coil 1. No verified ordered module list or coupler process image is supplied. | Record exact head station, firmware, every ordered terminal, control/status width, function, PDU zero-based address, bit, signedness, scaling and watchdog behavior before generating a live map. | TEX06 82-88 |
| R07 | The advanced guide lists 750-468/469 as RTD variants; the component guide adds thermocouple compensation to 750-468. | 750-468 is a four-channel single-ended 0..10 VDC input. Use a separately identified RTD or thermocouple terminal, with its exact suffix. | TEX04 81-87 |
| R08 | The advanced guide rates 750-517 at 230VAC/16 A; the official product title specifies AC250 V/1 A. | Do not derive mains switching from this table. Check contact category, inrush and required contactor; verify coil suppression and independent status. | TEX04 57-63 |
| R09 | Authored instructions mix a 750-352 fieldbus coupler with programmable 750-881/controller projects. | Use the selected head-station manual and supported configuration tool. Coupler process-I/O access and PLC program deployment need separate procedures. | TEX02 106-112 |
| R10 | One beginner guide calls WAGO-I/O-CHECK free; the local connection-reference compilation identifies it as fee-based, and local kit sheet includes a service cable. | Confirm current software entitlement and the required exact service cable before buying. A download page is not proof of a licence. | TEX06 80-86 |
| R11 | calc examples contain an OUT field. calc computes VAL; the proposed linked output is not an implemented safety function. | Use valid record types and a reviewed request/permit scheme. Treat stale, disconnected, invalid and unknown pressure as no permit; prove transitions in a fake transport before any physical work. | TEX05 211-217 |
| R12 | The HV guide uses bo.INP as a safety gate and PINI YES. That is not the documented desired-output binding or a sufficient interlock. | Use documented fields with explicit permit checks; initialize disabled. Reconnect and restart must not energize or replay output requests. | TEX07 216-222 |
| R13 | The procurement example labels bo.HIGH as debounce; a beginner valve example says it prevents rapid toggling. | HIGH is a timed return to zero. Define whether the device expects a pulse or latched state, and test the actual transition including delayed processing. | TEX08 96-102 |
| R14 | The Keithley protocol reads the literal *OPC? instead of sending the query, then expects a second input. | Send a supported completion query using out, then parse its documented reply using in. Validate instrument command language and include a finite timeout. | TEX07 78-84 |
| R15 | The beginner Pfeiffer example uses extra as a protocol command and omits a terminator; protocol links also omit the configured bus. | Use valid StreamDevice grammar, a real model-specific command/ACK/ENQ exchange, explicit bus binding and captured normal/error frames. | TEX06 201-207 |
| R16 | The SMU output example sets display range to +/-200 V without establishing a drive limit, current compliance or exact model limit. | Use DRVH/DRVL plus model-specific compliance and power limits; verify polarity, load and readback. Do not treat a display range as output protection. | TEX07 114-120 |
| R17 | ISEG VSET/VMON and several incompatible CAEN configure function spellings are presented without an identified installed driver/API. | Choose module, crate/controller, firmware and transport first. Verify driver registrar/function signature from that exact source and validate with an emulator. | TEX07 148-154 |
| R18 | Updated tables substitute successors or representative products and retain Ready statuses. Examples include HiPace700 for TMH/TMU and ACP40 for Alcatel/Adixen. | Retain original model identity as unknown until photographed/nameplated. Alternatives need a separate compatibility/procurement record; do not inherit the facility status. | TEX02 53-59 |
| R19 | The sequencing sketch lacks a complete SNL state-set structure and declarations; load/program names also differ. | Label it pseudocode only. Build a bounded sequencer with declared PV variables, acknowledgements, timeout and cancel tests; disable automatic power cycling by default. | TEX08 115-121 |
| R20 | Humidity slope5 and offset-20 assume an input already in mA and map20mA to80%, not100%. The example instead binds an uncalibrated raw register. | Convert raw/status to valid mA using the exact input terminal, then RH=(I_mA-4)*100/16 =6.25*I_mA-25. Validate under-range/open-circuit separately. | TEX05 196-202 |
| R21 | Emergency shutdown, HV permits and mains remote switching are described as ordinary EPICS/relay steps without a complete rated hardware design. | EPICS supervises operational requests. Safety functions require their separately designed and tested hardware/PLC chain, rated parts, fail-state and operator acceptance. | TEX08 109-115 |

## What the actual server sources add

The server README is a GitLab scaffold, not a working installation guide. Representative WAGO sources use `drvAsynIPPortConfigure → modbusInterposeConfig → drvModbusAsynConfigure`, followed by templates and `iocInit`. They provide real mappings to inspect, but contain old laboratory endpoints, shared external paths and startup value files; keep all these out of the new operating profile.

A selected node is read as 14 analog words by one source and 18 by another. This is a consolidation discrepancy, not proof of either physical map. The old numeric `dataType=0` must be resolved against the exact modbus release; type enumeration changed across releases. An output process-image readback is a software/device-register echo, not a voltmeter, valve limit switch or beam current.

## Zero-to-one installation gates

### 0. Establish the build target

Keep the accepted Python simulator runtime separate from a traditional EPICS Base/asyn/modbus/StreamDevice IOC. Record OS, CPU architecture, compiler, release tags and source hashes. On Apple Silicon, derive `EPICS_HOST_ARCH` from the chosen Base build; do not copy an old `darwin-x86` path from a PDF. A future Linux commissioning host is a separate verified platform.

### 1. Build one pinned dependency chain

Select a complete EPICS Base source release. Build and run its tests first. Then build asyn separately; build modbus and StreamDevice with explicit `configure/RELEASE` or supported local override paths. Include only required optional modules (for example calc, autosave or seq when actually used). Save build logs and the exact configuration. A `make` command alone does not prove the IOC registered the necessary drivers.

### 2. Build a read-only isolated IOC first

Create the IOC application from the selected Base template. Add correct DBD files, driver registrations and library links. Set a new training PV prefix and localhost discovery. Point transports only at a local fake service; omit every physical write/output startup file. Confirm the binary loads its database without unknown-field/unknown-command errors. Read identity, status, timestamp and a known input fixture from a client.

### 3. Validate normal and failed replies

Record normal, malformed, status-error, disconnected, stale, delayed and wrong-channel frames. Prove bounded timeouts and command identity: a late old response must not acknowledge a new request. Keep one serialized owner per physical connection. Confirm stop priority and no automatic replay after restart/reconnect. Do not use retained last-good numeric data as a current permit.

### 4. Approve one low-energy physical profile

Complete the model, supply, ordered terminal map and wire worksheet. Power off for wiring; inspect and measure before connection. First commission one known input and a dummy low-energy output. Read-only network access precedes writes. A new physical profile remains disabled until independently checked; it never replaces the simulator default.

### 5. Save acceptance and rollback

Save configuration/source hashes, measured raw and engineering values, quality/error transitions, command/ack/independent feedback, stop/restart results, operator/date, instruments and tolerances. Reopen the run read-only and verify its manifest. Preserve the previous working profile and use explicit output-disable on failure; do not auto power-cycle equipment.

## WAGO stack and connection worksheet

```text
EPICS client -> isolated IOC -> one serialized transport owner
                                  |
                    Ethernet Modbus head station
                                  |
       verified ordered I/O terminals + required field feeds + end module
                                  |
                low-energy fixture first; physical acceptance later
```

This is a conceptual connection path, not a numbered wiring drawing. The exact head station, module order, suffixes and power-jumper continuity are unknown. `750-602` distributes an external 24V field supply; it does not generate24V from mains. System power and field power must both be budgeted. Never infer the future map by adding guessed channel counts.

| Connection | Required check | Initial acceptance |
|---|---|---|
| Host to head station | Isolated test Ethernet; exact head-station IP configured locally; Modbus unit and function confirmed | read known input only; no output port initially |
| System24V feed | External regulated supply to exact coupler labelled24V/0V; upstream fuse and current budget per actual manual | voltage/polarity/continuity measured before node start |
| Field24V feed | 750-602 candidate has separate field power jumper domain; position and downstream continuity must match the chosen stack | field supply isolated/expected; no bus-power assumption |
| Voltage sensor to AI | Sensor signal to selected voltage AI; reference/common and shield follow exact module + sensor documents | inject0/5/10V within ratings; verify channel/raw/status/scale |
| Current transmitter to AI | Choose loop-powered/active transmitter and source/sink compatible terminal; route loop supply deliberately | known4/12/20mA plus open/under-range quality tests |
| RTD to RTD terminal | Exact sensorPt100/Pt1000 and2/3wire match module suffix; use +R,-R,RL labels from selected drawing | known reference resistor/temperature; signed decoding and openwire status |
| AO to dummy load | AO signal/common to high-impedanceDMM/dummy load within voltage/current rating; no actual magnet/HV initially | 0/low/midscale thenSTOP,disconnect,restart and no replay |
| DO to indicator/dummy coil | Rated low-energyload; driver/polarity/fuse/suppression perDOspec; independentDIfeedback if state matters | OFF/ON/STOP; coil voltage/contact state measured independently |
| Serial instrument to gateway | RS232vsRS485; cablepinout/DTE-DCE/isolation, baud/parity/flow-control/terminator perexactmodel | captured identity/queryreply,timeout,malformed,latebytes,reconnect |
| HV/vacuum permit chain | Manufacturer-rated hard interlock and separately reviewed chain; EPICSstatus/request only in this deliverable | operator hardware acceptance required before energizing |

Use `CONNECTION_WORKSHEET.csv` as the editable commissioning sheet. Every UNVERIFIED field must be resolved for the particular connected device. The precise terminal drawing should be linked to its full article number, manual revision and operator approval, not copied from a representative family.

## Purchasing requirements and candidate parts

Inventory the purchased parts first. The list below is a requirements checklist, not an order or a claim that these parts are already owned. Quantities are starter/architecture bases; the complete lab BOM depends on verified channels, loads and interfaces. No price, stock, delivery date or regional authorization is inferred.

| Role | Candidate | Requirement | Evidence |
|---|---|---|---|
| head_station | WAGO 750-352 | Ethernet Modbus coupler named in authored documents; exact current order code/firmware unknown | existing_identity_first |
| field_feed | WAGO 750-602 / suffix to verify | Local official manual describes externally fed 24V field distribution, not an AC/DC power converter | candidate_with_local_manual |
| end_module | WAGO 750-600 | Named authored end module; confirm current full product and compatibility | candidate_only |
| voltage_ai | WAGO 750-468 | 4ch 0..10V single-ended; use only for a compatible voltage-output sensor | official_title_verified |
| digital_do | WAGO 750-501 | Authored 2ch24V0.5A; confirm suffix, current/inrush, field supply and suppression from actual datasheet | candidate_only |
| voltage_ao | WAGO 750-559 | Authored 4ch0..10V; confirm output load/common and raw encoding; no HV direct connection | candidate_only |
| rtd_ai | WAGO 750-461 / exact suffix | Base Pt100 and /000-003 Pt1000 differ; status/process-image suffixes matter | candidate_with_local_manual |
| current_ai | WAGO 750-455 | Authored 4..20mA; verify exact source/sink, field power and sensor isolation | candidate_only |
| other_analogue | WAGO 750-459; 750-496 | Additional voltage/current candidates; do not assume equivalence to468/455 | unverified_candidate |
| thermocouple | WAGO 750-476/477 as claimed | Source thermocouple identity not independently confirmed; sensor type needs a separately verified terminal | unverified_candidate |
| relay | WAGO 750-517 | Official title AC250V1A potential-free changeover; not source16A; no mains build approved | official_title_verified |
| pluggable_relay | WAGO 788/789 generic series | No full part number, coil, contact category or inrush rating established | unverified_candidate |
| diagnostics | WAGO WAGO-I/O-CHECK plus compatible cable | Local old sheet759-302 and750-923 USB cable are references; verify present licence/compatibility | licence_and_model_confirmation_required |
| dc_supply | approved supplier regulated24VDC SELV/PELV, rating to calculate | Calculate head-station/system/field/coil total, startup and fuses; no exact supplied unit identified | specification_required |
| passives | chosen supplier DIN35rail, end stops, terminals, fuses, labels, screened cable | Confirm wire cross-section, environment, enclosure, protective bonding and analogue shield plan | specification_required |
| test_load | chosen supplier current-limited source, DMM, low-energy dummy load | Select ranges and traceable reference; never use an actual valve, HV or magnet as first load | specification_required |
| serial_gateway | MOXA or qualified alternative exact NPort/model unknown | Server paths imply serial-toTCP functions but do not identify purchased gateway/pinout | existing_identity_first |
| vacuum_instrument | Edwards/Pfeiffer/Agilent/VACOM exact pump/controller/gauge separate | Do not buy listed successors until flange, backing, controller, range and communications are specified | existing_identity_first |
| measurement | Keithley/Tektronix 2400/2450/2657A/6487/6517B are separate candidates | Match channel, current floor, bias/power, command language and actual serial/GPIB/Ethernet interface | existing_identity_first |
| hv_system | iseg/WIENER/CAEN crate+controller+module exact BOM unknown | Specify channel count, polarity, V/I, ripple, ramp, connector, interlock and controller/protocol licence | engineering_specification_required |

An inquiry for a complete WAGO node should attach: exact coupler/controller, firmware, ordered terminals and suffixes, each signal type/range, per-channel electrical load, system/field current budget, isolation/common/shield plan, required diagnostics entitlement/cable, enclosure and spares. Ask the supplier to confirm the process-image documentation for that exact order.

HV quotes require separate crate, controller and module compatibility: channel count, polarity, V/I/power, ripple, ramp, connectors/cables, hardware interlock, SNMP/CAN/Ethernet controller capability and software entitlement. A generic EHS/MPOD/CAEN family name is insufficient. Vacuum quotes additionally require pump/controller/gauge identity, flange, backing, pressure range and supported communication protocol.

## Verified primary references

These checks support the named claims only. They do not validate every old purchase link or establish order availability.
- [wago468](https://www.wago.com/us/controllers-bus-couplers-i-o/4-channel-analog-input/p/750-468) — 4-channel 0..10 VDC single-ended voltage input, not RTD; 2026-10-25.
- [wago517](https://www.wago.com/global/i-o-systems/2-channel-relay-output/p/750-517) — 2-channel potential-free changeover relay; AC250 V, 1 A, not 16 A; 2026-10-25.
- [modbus_driver](https://epics-modbus.readthedocs.io/en/latest/creating_driver.html) — Separate asyn transport, modbusInterposeConfig, then drvModbusAsynConfigure; data-type enums changed across R3-0/R3-1; 2026-10-25.
- [modbus_records](https://epics-modbus.readthedocs.io/en/latest/device_support.html) — asyn links use @asyn/@asynMask; offsets depend on register/bit function; 2026-10-25.
- [stream_protocol](https://paulscherrerinstitute.github.io/StreamDevice/protocol.html) — out sends; in parses; no extra command; protocol and bus are distinct; 2026-10-25.
- [stream_setup](https://paulscherrerinstitute.github.io/StreamDevice/setup.html) — asyn separately built and linked; configure stream protocol path and bus; release compatibility needs testing; 2026-10-25.
- [calc_record](https://docs.epics-controls.org/projects/base/en/latest/calcRecord.html) — calc computes VAL, no output-link field OUT; 2026-10-25.
- [bo_record](https://docs.epics-controls.org/projects/base/en/latest/boRecord.html) — bo uses OUT and DOL/OMSL; HIGH is timed return to zero, not debounce; 2026-10-25.
- [ao_record](https://docs.epics-controls.org/projects/base/en/latest/aoRecord.html) — DRVH/DRVL enforce drive limits; HOPR/LOPR are not equivalent drive limits; 2026-10-25.

The attempted official750-352 base product URL returned410 in this browser fetch. Confirm the current full order code directly with WAGO; do not label this a verified purchase URL. Local vendor PDFs retain their own version dates.

## Local source register

The paths below are source locators relative to the named WAGO collection, with stable IDs used above. Full SHA-256 and inspected page/line scopes are in `SOURCE_REGISTER.csv` and `IGISOL_REFERENCE_AUDIT.json`. No old endpoint or credential is included.

| ID | Source |
|---|---|
| TEX01 | 1epics-control-IGISOL-manual/1control matrix for igisol.tex |
| TEX02 | 1epics-control-IGISOL-manual/Documentation of IGISOL-Like Laboratory Control System Components.tex |
| TEX03 | 1epics-control-IGISOL-manual/Detailed EPICS Integration Guide for IGISOL-Like Laboratory Control Systems.tex |
| TEX04 | 1epics-control-IGISOL-manual/Advanced EPICS and Wago Integration for Comprehensive Laboratory Control.tex |
| TEX05 | 1epics-control-IGISOL-manual/Practical EPICS IOC Examples for IGISOL-Like Laboratory Control Systems.tex |
| TEX06 | 1epics-control-IGISOL-manual/Beginner-Friendly EPICS IOC Examples for IGISOL-Like Laboratory Control Systems .tex |
| TEX07 | 1epics-control-IGISOL-manual/Beginner-Friendly EPICS Integration for Keithley Instruments and High Voltage Modules.tex |
| TEX08 | 1epics-control-IGISOL-manual/Procurement Guide and Advanced Power Control- WienerISEG MPOD.tex |
| PDF01 | Wago-all/0900766b813d2a3a.pdf |
| PDF02 | Wago-all/0900766b813d2a14.pdf |
| PDF03 | Wago-all/0900766b813d2a14-2.pdf |
| PDF04 | Wago-all/0900766b813d2a14-3.pdf |
| PDF05 | Wago-all/0900766b8111d237.pdf |
| PDF06 | Wago-all/0900766b813fcbdf.pdf |
| PDF07 | Wago-all/WAGO-I:O-CHECK 2.pdf |
| PDF08 | Wago-all/m912400e.pdf |
| PDF09 | Wago-all/m07500602-xxxxxxxx-0en.pdf |
| PDF10 | Wago-all/m075xxxxx-xxxxxxxx-0en-2.pdf |
| PDF11 | Wago-all/epics-modbus-readthedocs-io-en-latest.pdf |
| PDF12 | Wago-all/epics-modbus-readthedocs-io-en-latest copy.pdf |
| PDF13 | Wago-all/Modbus_Messaging_Implementation_Guide_V1_0b.pdf |
| PDF14 | Wago-all/Modbus_over_serial_line_V1_02.pdf |
| PDF15 | Wago-all/good/Wago Connections manuals.pdf |
| PDF16 | Wago-all/good/EPICS to WAGO PLC using Ethernet MODBUS2.pdf |
| PDF17 | Wago-all/good/EPICS Control Systems classes lectures2.pdf |
| PDF18 | 1epics-control-IGISOL-manual/AsynRecordControl.pdf |
| PDF19 | 1epics-control-IGISOL-manual/asynDriver.pdf |
| PDF20 | 1epics-control-IGISOL-manual/Creating an IOC Application — EPICS Documentation.pdf |
| SERVER01 | epics-servers-main/README.md |
| SERVER02 | epics-servers-main/wago_collinear/st_collinear.cmd |
| SERVER03 | epics-servers-main/wago_cooler/st_cooler.cmd |
| SERVER04 | epics-servers-main/wago_frontend/pressure.substitutions |
| SERVER05 | epics-servers-main/mrtof_pressure/moxa-mrtof-pressure.proto |
| SERVER06 | epics-servers-main/mrtof_pressure/moxa-mrtof-pressure.db |

## Ready and remaining

Ready: source-hashed audit,21 confirmed correction requirements,20 candidate procurement/specification rows,10 connection requirements, bilingual installation gates and editable connection worksheet. The inherited simulator and newly audited server test results keep their own evidence.

Remaining: exact purchased identities, terminal order, electrical and mechanical design, a chosen traditional IOC dependency build, real transport/device tests, calibrated measurements, approved safety design and operator acceptance. These documents alone do not complete all future laboratory integrations.
