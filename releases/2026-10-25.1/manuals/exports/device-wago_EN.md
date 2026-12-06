# WAGO from supply and terminals to measured I/O

Manual edition 2026-10-25.1. Begin with the available simulator exercise. Exact owned hardware and physical acceptance remain unverified.

## What a WAGO node is

A node combines a head station, ordered I/O terminals, required supply feeds and an end module. The head station translates network data to the local I/O bus. A coupler exposes process I/O; a programmable PLC may also execute its own logic. Decide who owns outputs before allowing an IOC and PLC to write the same channel.

## First working exercise: exact controls

This is a real available software exercise through localhost Channel Access. It is not a physical WAGO/iseg/valve/gauge/MFC driver. Start with it so that the request→ACK→trend→saved result workflow is understood before wiring.

1. Open `Start_Lab_Controls.command` in the release folder. Opening the window does not start the IOC.

2. Select **DC supply and current limit** and **S2 · Current limit**.

3. Click **Start simulation / 开始模拟**, wait for connected fresh GOOD data, then **Enable outputs / 启用输出**.

4. Click **Apply preset / 应用预设**. Settings are: 12 V request, 0.2 A current limit, 10 ohm load, 5 V/s ramp.

5. After about 2 s the model reaches 2 V, 0.2 A, 0.4 W and CC, while the requested voltage remains 12 V.

6. Click **Save my run / 保存本次**, then **Open my result / 打开结果**. Copy the actual displayed output path into your notebook.

7. Finish with **STOP outputs / 停止输出 → Stop simulation / 结束模拟**. Use **Reopen saved run / 重开记录** to inspect saved data without replay.

Fault practice: select **Freeze sample / 冻结采样 → Apply fault / 应用故障** and observe STALE. Select **Normal / 正常 → Apply fault**, wait for fresh data and explicitly enable outputs again. A reconnect is never an automatic enable. Save the fault run separately and compare quality/timestamps, not just numbers.

## Identify and select the terminals

The existing source mentions 750-352; the current official shortlist includes 750-362 as a candidate, not an approved replacement. Match the actual head and firmware. For the learning bench, the shortlist includes 750-430 DI, 750-530 DO, 750-468 voltage AI and 750-559 AO, plus appropriate feeds/end module. Exact suffixes, current budget and module support must be confirmed before ordering.

750-468 accepts single-ended voltage; it is not an RTD terminal. An RTD/thermocouple/current input must match the sensor and exact terminal variant. Use only the selected model's service tool/web configuration; do not follow old instructions that mix a fieldbus coupler with a different PLC programming environment.

## Power domains, cable and load budget

Draw system power and field power separately. Some terminals do not pass every field-power contact; a correct data-bus connection does not prove that a downstream coil has the right supply. Add feeds only where required by the actual ordered assembly and permitted current.

Worked budget example, not a parts specification: if the verified head/system demand is 0.20 A and two field loads each require 0.10 A, the continuous total is 0.40 A before other loads, losses and startup/inrush. The supply must also meet the manufacturer's head/system rules, load transients and fuse coordination. A nominal 5 A supply does not make every individual terminal 5 A capable.

Choose wire cross-section, strip length, ferrules, fusing, shield and bonding from the actual drawings. DC common and protective earth have different jobs. Where isolation is required, an arbitrary common jumper can defeat it.

## IP addressing and communication layers

The addresses below are a fictional isolated teaching bench, not this owner's network. Use a separate Ethernet adapter/switch and leave the office/laboratory control LAN disconnected during this exercise. Do not apply these addresses to an existing laboratory. Assign real addresses only after the device identities and an unused local subnet are verified.

| Role | Example only | Mask |
|---|---|---|
| Host / 主机 | 192.168.50.10 | 255.255.255.0 |
| WAGO example / 示例 | 192.168.50.20 | 255.255.255.0 |
| iseg controller example / 示例 | 192.168.50.30 | 255.255.255.0 |
| Gauge bridge example / 规管桥示例 | 192.168.50.40 | 255.255.255.0 |
| Ethernet MFC option / 选装MFC | 192.168.50.50 | 255.255.255.0 |

In this isolated example leave gateway/DNS blank; a serial-only device has no IP address. USB and CAN also do not acquire an IP merely because the computer has Ethernet. Use the selected device's supported address tool or web configuration after identifying it. Record MAC, model, firmware, IP, mask and ownership; a link LED or ping reply proves neither the instrument protocol nor correct channels.

| Protocol/service | Port | Meaning |
|---|---|---|
| Modbus TCP | 502/TCP | IOC to verified WAGO/process device |
| Channel Access default | 5064 TCP/UDP;5065 beacons/repeater | Client to IOC, not direct Modbus |
| Kit simulator | 6064/6065 loopback | Current first-lesson config |
| LAB/Studio simulator | 6074/6075 loopback | Current lab_sim.json |
| Native ZERO1 | 6264/6265 loopback | Bounded authored check; owned children stop |
| SNMP default | 161/UDP | Only when selected controller supports SNMP |
| Serial bridge TCP | Configured, not universal | Old source 4001 is not a new default |

Inspect the chosen adapter in macOS System Settings → Network or the Linux network settings. Set only the isolated adapter, not Wi-Fi or a shared control interface. On macOS `networksetup -listallhardwareports` lists adapters; on Linux `ip -br addr` displays configured interfaces. These are diagnostic commands, not an instruction to reconfigure a production network.

```sh
# Only after assigning this example to an isolated bench:
ping -c 2 192.168.50.20
nc -vz -w 2 192.168.50.20 502
```

Expected: a reachable verified bench node may answer ping and accept TCP 502. Some devices disable ping. A timeout is a network/service diagnostic, not permission to try random registers, reset firmware or enable outputs. No physical network command was executed for this guide.

## Build the real process image

Never derive addresses just from front-panel channel count. For each ordered module record its input/output words or bits, optional status/control bytes, alignment and any special registers. Record Modbus function, PDU start address, length, data type, status mask and scale for each block. The address displayed as 40001 in some documents is not automatically the driver start 40001.

The inherited source has 81 observed map declarations across different historical families. These remain evidence of old configurations, not approved addresses for this node. Numeric datatype 0 must be resolved against the chosen driver release. Output-image readback is an echo, not a measured voltage or valve position.

| Position | Actual module/suffix | Input/output width | FC/start/length | Status/scale |
|---|---|---|---|---|
| 1 | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| 2 | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| 3 | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| 4 | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| 5 | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| 6 | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |

## Install software and verify the boundary

The following commands run authored software checks and source processing only. They do not execute the imported server startup scripts and do not contact hardware. Run them from the current release, preserving the earlier receipts.

```sh
cd /Volumes/PSSD/codex/epics/releases/2026-10-25.1
../../runtime/py312/bin/python -B -m epics_lab doctor
../../runtime/py312/bin/python -B integration/tools/validate_zero1.py
../../runtime/py312/bin/python -B integration/tools/preflight_servers.py
```

Expected evidence: native ZERO1 PASS covers disabled startup, explicit enable, calculated echo, native ao limit, STOP, restart without replay, CSV reopen and owned-process cleanup. The 12 profile preflight passes disconnected contracts and explicitly rejects physical I/O. The 22/22 pinned-asyn macro result is database macro expansion only. None of these is a physical-device pass.

[ZERO1 receipt](<../../integration/evidence/ZERO1_IOC_CHECK.json>) · [12 profile receipt](<../../integration/evidence/SERVER_PREFLIGHT.json>) · [Macro receipt](<../../integration/evidence/SOURCE_PINNED_ASYN_CHECK.json>)

[Traditional EPICS software installation, pinned source build and first IOC](<future-installation_EN.md>)

## Commission DI, DO, AI and AO in order

DI: with outputs disconnected, apply only the rated switch/contact circuit and record both states. Prove the selected raw bit belongs to that physical terminal; toggle one input at a time.

DO: start with a rated indicator or dummy driver. Verify startup OFF, explicit enable, ON, OFF and STOP using a meter/indicator. Check per-channel/total current and suppression for any inductive load.

AI: inject a known reference within the approved input type and record raw/status/engineering values at zero, midrange and high reference. Single-ended channels need the specified common reference and allowed common-mode range.

AO: disconnect actual supplies. Measure a known approved low output with an independent DMM, then a midrange point; stop and restart to confirm zero/inactive behavior. Do not assume 12 bit resolution means the raw word is 0..4095; the module may align data/status differently.

Only after these steps connect an external instrument through its verified analog interface, including enable, monitor and interlock semantics. A signal cable must not defeat galvanic isolation or connect an unexpected power rail.

## Editable cable and pin worksheet

Use the actual connector mating-face drawing, not cable colour alone. A plug viewed from the wire side may mirror the device view. Record both cable ends and continuity before applying power. The UNVERIFIED fields below are intentional; no source-family pin is approved for an unidentified owned device.

| Function | From connector/pin | To connector/pin | Signal/supply | Evidence/reviewer |
|---|---|---|---|---|
| System 24 V | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| System 0 V | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Field 24 V | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Field 0 V | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Protective bonding | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| DI channel | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| DO channel | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| AI signal/common | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| AO signal/common | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Shield | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Ethernet | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |

[Download the editable CSV](<../../integration/worksheets/device-wago.csv>).

## Diagnose a value that is wrong or missing

No link: check the selected adapter, cable, power and one unused IP. TCP 502 refused: confirm the correct head/service, not CA settings. Protocol timeout: check unit ID, function, block length and supported addressing; do not scan arbitrary blocks. Plausible but wrong value: inspect raw word, status bits, signedness, word order and scale before changing calibration. Wrong output: STOP and verify the physical channel map with all process loads disconnected.

A software freeze, actual cable loss, head reboot and IOC restart are different tests. Save each result with source timestamp and quality. Unknown, invalid or stale data inhibits dependent new output requests. Reconnect never re-enables the output or restores the last setpoint.

## Measured acceptance and rollback

The rows below are the physical acceptance sheet for WAGO. Define numerical tolerances and a maximum stop deadline from the exact equipment before the run. A software ACK or register echo cannot fill the independent-measurement column.

| Case | Required evidence | Current physical status |
|---|---|---|
| Identity | Model/suffix, serial, firmware, photo, manual revision, approved range | UNVERIFIED |
| Wiring | Both connector views, pins, polarity, continuity, supply, isolation, driver/load | UNVERIFIED |
| Initial state | Inactive output; actual feedback checked before explicit enable | NOT RUN |
| Read-only | Identity/status plus known reference; units and quality checked | NOT RUN |
| Normal request | Only one approved low energy request; independent feedback compared | NOT RUN |
| Fault | Invalid/stale/disconnect/partial reply/late acknowledgement; new dependent requests inhibited | NOT RUN |
| STOP | Bounded cancel/stop confirmed independently; unconfirmed stop reported | NOT RUN |
| Restart | No automatic enable or output replay; file reopening read-only | NOT RUN |
| Evidence | Raw data, commands, quality/timestamps, source/configuration hashes, operator, date, tolerance | NOT RUN |

Do not erase a failed trial or relabel a model test as measured hardware. Preserve the previous working profile, correct only the affected working copy, rerun the affected cases and add a new dated receipt.

## Whole-system concept drawing

These editable concept diagrams show interface roles. They are not pinout, supply, pressure or safety approval; the exact owned-device worksheet governs physical wiring.

![Concept only - physical connections unverified](<../../integration/diagrams/wago-bench.svg>)

## Save, reopen and hand off

Record the actual saved result folder, source/configuration versions, requests, acknowledgements, measured feedback, units, quality and source UTC. In Studio, Save/Open/Reopen controls may be below the plots: scroll the main content when necessary. Reopening an existing run is read-only and must not write hardware or replay outputs. Keep the original and failed receipts together with a new dated acceptance sheet.

## Source and update record

Manual ID: `device-wago`. [System catalogue](<../../integration/SYSTEM_MANUAL_CATALOGUE.json>) · [Product verification](<../../integration/SYSTEM_PRODUCTS.json>)

Source hashes bind the current model/UI/configuration, check receipts and diagrams. Conceptual diagrams, source inspection, simulation, native softIOC and physical measurements have separate status. The previous 14 integration guides remain unchanged.
