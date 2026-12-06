# Build your first complete EPICS laboratory bench

Manual edition 2026-10-25.1. Begin with the available simulator exercise. Exact owned hardware and physical acceptance remain unverified.

## Your first complete bench

The first goal is simple and observable: a switch changes an input, a low-energy indicator follows an explicit request, an analog output is read by an independent meter, and a saved run can be reopened. Do this in simulation first. A complete future laboratory is assembled by repeating the same identity, connection, protocol, feedback and acceptance record for each device.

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

## Understand each box before buying

| Box | Purpose | First bench condition |
|---|---|---|
| Host/主机 | Runs IOC/client and saves results | Existing Mac first; new Linux separately validated |
| Supply/电源 | Provides approved DC voltage/current | Enclosed, current limited; exact rating verified |
| Head/头站 | Ethernet Modbus link to modular I/O | Coupler versus PLC identified |
| DI/数字输入 | Reads a rated switch/sensor | 24 V DI is not Pi 3.3 V GPIO |
| DO/数字输出 | Requests a rated indicator/driver | Load and coil suppression verified |
| AI/模拟输入 | Reads voltage/current/RTD matching terminal | No voltage/RTD interchangeability |
| AO/模拟输出 | Sends low-level setpoint | Independent DMM first; no HV input initially |
| End module/端站 | Completes the required I/O bus | Correct full article and placement |
| Switch/cable/交换机电缆 | Carries Ethernet frames | Separate isolated bench network |

## Draw the whole system

Make two drawings: one for power/earth/field wiring and one for data/protocols. A network cable cannot replace a power return, and an EPICS record cannot replace a feedback switch. The diagram here defines roles only; the physical terminal order is filled from the chosen WAGO head and module manuals.

```text
Host GUI/client --Channel Access--> IOC --Modbus TCP--> WAGO head
                                                         |
         approved DC supply -> system/field feeds -> ordered I/O -> end
                                                         |
           switch -> DI      DO -> rated indicator/driver
    known reference -> AI    AO -> independent DMM first

Other device paths: IOC -> serial/TCP/SNMP/CAN -> exact instrument
                    instrument status/independent feedback -> recorder
```

## Prepare and assemble with power off

1. Photograph every label and match the full model/suffix/revision to its manual. Write an ordered module list, including field-feed modules and the end module. Do not count a library folder as equipment.

2. Make a terminal/power budget: head/system current, field electronics and each output load are separate. Verify the external supply, fuses, cable ratings, protective bonding and enclosure. A field-feed terminal distributes supply; it does not create DC power.

3. Mount the approved components on a suitable DIN rail with end stops and labels. Follow the exact manuals for assembly, spacing, power-jumper continuity and bonding. The example does not prescribe a universal analog/digital order.

4. With power removed, check wire continuity, polarity, shorts, shield termination and that no 24 V feed reaches a signal-only input. Disconnect all actual valves, magnets, heaters and HV outputs from this first fixture.

5. Apply only the verified system/field supply and check the head/terminal status. Unexpected heating, fault LED or wrong measured voltage means stop and inspect the wiring/profile, not try a different register.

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

## Commission one input/output loop

Read-only comes first. Use the verified device identity/status view and one known DI or AI fixture. For a switch, record released/pressed values and the input polarity; a display label ON is not a contact-state measurement. For analog input, compare at least three known points within the approved range and record raw count, status, engineering units and meter reading.

Only then connect the rated low-energy indicator through its approved DO/driver circuit. Keep the output disabled on startup; enable explicitly, make one bounded request, verify its measured state, then STOP and measure the inactive state.

For AO, use a high-impedance meter/dummy input within the module load limit. Start at zero, then an approved small value and midrange, checking request, register echo and independent meter separately. An AO-to AI loop is useful but shares hardware/common calibration; it does not replace the independent meter. Never connect an analog-setpoint cable to an unknown HV or magnet supply as the first load.

## Editable cable and pin worksheet

Use the actual connector mating-face drawing, not cable colour alone. A plug viewed from the wire side may mirror the device view. Record both cable ends and continuity before applying power. The UNVERIFIED fields below are intentional; no source-family pin is approved for an unidentified owned device.

| Function | From connector/pin | To connector/pin | Signal/supply | Evidence/reviewer |
|---|---|---|---|---|
| DC supply to head | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Field feed | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Switch to DI | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| DO to indicator | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| AO to meter | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| AI from reference | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Ethernet | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Instrument adapter | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |

[Download the editable CSV](<../../integration/worksheets/system-build.csv>).

## Record and grow the lab

Each accepted device adds a small as-built folder: identity/photos, ordered map, wiring revision, address/protocol, locked software, request/ACK/measured contract, limits, tests, calibration and one saved run. Add the next family only when ownership and failure handling remain clear. Use separate namespaces and process ownership for the purchased kit, WAGO, iseg, valves, gauges and flow control.

Keep bulk waveforms/images/events in files or dedicated acquisition services; publish control/status/summary/file references through EPICS. A mass-flow or pressure value carries units, gas/reference conditions, status and source timestamp, not just a number.

## Measured acceptance and rollback

The rows below are the physical acceptance sheet for the whole learning bench. Define numerical tolerances and a maximum stop deadline from the exact equipment before the run. A software ACK or register echo cannot fill the independent-measurement column.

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

![Concept only - physical connections unverified](<../../integration/diagrams/system-overview.svg>)

![Concept only - physical connections unverified](<../../integration/diagrams/wago-bench.svg>)

## Save, reopen and hand off

Record the actual saved result folder, source/configuration versions, requests, acknowledgements, measured feedback, units, quality and source UTC. In Studio, Save/Open/Reopen controls may be below the plots: scroll the main content when necessary. Reopening an existing run is read-only and must not write hardware or replay outputs. Keep the original and failed receipts together with a new dated acceptance sheet.

## Source and update record

Manual ID: `system-build`. [System catalogue](<../../integration/SYSTEM_MANUAL_CATALOGUE.json>) · [Product verification](<../../integration/SYSTEM_PRODUCTS.json>)

Source hashes bind the current model/UI/configuration, check receipts and diagrams. Conceptual diagrams, source inspection, simulation, native softIOC and physical measurements have separate status. The previous 14 integration guides remain unchanged.
