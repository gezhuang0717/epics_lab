# Pressure gauges, controllers, cables and valid measurements

Manual edition 2026-10-25.1. Begin with the available simulator exercise. Exact owned hardware and physical acceptance remain unverified.

## Separate the pressure sensor, controller and EPICS

A gauge head senses a physical quantity; a controller may supply/identify the head and display a pressure; an IOC transports values/status; a GUI presents them. Some active gauges provide their own analog/digital output, while other heads require a compatible controller. Identify both the head and controller, not just the display brand.

## First working exercise: exact controls

This is a real available software exercise through localhost Channel Access. It is not a physical WAGO/iseg/valve/gauge/MFC driver. Start with it so that the request→ACK→trend→saved result workflow is understood before wiring.

1. Open `Start_Lab_Controls.command` in the release folder. Opening the window does not start the IOC.

2. Select **Vacuum and gas** and **V1 · Pump down**.

3. Click **Start simulation / 开始模拟**, wait for connected fresh GOOD data, then **Enable outputs / 启用输出**.

4. Click **Apply preset / 应用预设**. Settings are: pump ON, valve CLOSED, flow 0, leak 0.

5. From a fresh model, pressure falls from 0.001 to about 7.73 e-6 mbar after 5 s.

6. Click **Save my run / 保存本次**, then **Open my result / 打开结果**. Copy the actual displayed output path into your notebook.

7. Finish with **STOP outputs / 停止输出 → Stop simulation / 结束模拟**. Use **Reopen saved run / 重开记录** to inspect saved data without replay.

Fault practice: select **Freeze sample / 冻结采样 → Apply fault / 应用故障** and observe STALE. Select **Normal / 正常 → Apply fault**, wait for fresh data and explicitly enable outputs again. A reconnect is never an automatic enable. Save the fault run separately and compare quality/timestamps, not just numbers.

## Representative official products and documents

Checked 25 October 2026 for the stated limited scope. These are comparison/quotation candidates, not known owned models or guaranteed replacements. Finland/China quotes must identify full article number, accessories, protocol/software entitlement, lead time, local support and commercial terms; budget and quantities remain unknown.

| Candidate | Verified scope | Official links |
|---|---|---|
| INFICON TPG 361/TPG 362 controller family | Gauge-dependent readout with serial/USB/Ethernet interfaces and analog outputs; connector and protocol details are revision-specific. Official manual IG 3500 BEN 2016-07 provides the reference. | [product](https://www.inficon.com/en/products/vacuum-gauge-and-controller/tpg36x) · [manual/reference](https://www.inficon.com/media/10089/download/Operating-Manual-TPG36x.pdf?inline=true&language=en&v=1) |

[WAGO/iseg/MPOD supplier shortlist and quotation worksheet](<purchasing_EN.md>)

## Choose a signal path

| Path | What is needed | What it proves |
|---|---|---|
| Analog voltage | Head/controller output compatible with selected AI range/reference | Voltage plus verified pressure transfer/status |
| 4..20 mA | Exact transmitter/source-sink/loop/isolation | Current plus calibrated pressure and faults |
| RS232/RS485 | Exact protocol, cable, baud, address, termination | Complete frames/status; not generic PR 1 float |
| Ethernet/USB | Supported service/driver, port and ownership | Transport availability does not identify gauge |

## Mechanical and electrical connection

Confirm flange/seal compatibility, pressure range, gas/material compatibility, allowed mounting, cleanliness and any controller power limits. A gas-dependent Pirani/ionization reading and a capacitance manometer do not share one universal calibration. Do not use a generic pressure threshold to start a pump or enable HV before the correct gauge/status logic is approved.

Use the original compatible head cable. Its connector may carry supply, measurement, identification and control signals; it is not interchangeable with a generic serial or Ethernet cable. A controller's sensor port, analog/control port, relay port, RS485, USB and Ethernet have different functions even when nearby. Connector names in the representative TPG manual guide cable selection only after its exact revision matches the actual unit.

For analog AI, record signal/common/shield, load and allowed common-mode. For RS485 record the actual D+/D- or A/B definitions rather than assuming naming polarity, plus reference/shield and termination. USB supplies/grounds can alter an isolation scheme.

## Pressure units, logarithms and valid status

Keep the sensor unit and displayed unit explicit: 1 mbar=100 Pa; 1 Pa=0.01 mbar. A unitless raw value, 0 V, sensor OFF, underrange, overrange and communication failure are not interchangeable pressure values. A stable old number is stale if its source timestamp stops advancing.

Many analog vacuum signals are logarithmic or piecewise. Use the exact head/controller transfer and error range, not a linearly scaled 0..10 V pressure assumption. Worked mathematical fixture only: define P=10^-3*10^((U-1)/1)mbar, where U is volts. U=1 V gives 10^-3 mbar; U=3 V gives 0.1 mbar. This is a deliberately chosen teaching transfer, not the TPG/gauge calibration.

Keep raw voltage/current, device status, selected gas/scale, calculated pressure, quality, source UTC and age. Guard calculation against nonfinite/out-of-range data. A held last-good pressure must not continue authorizing dependent valves/HV after a fault.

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

## Start with read-only identity and one complete reply

Use the controller front panel to record head identity, unit, status and firmware while outputs/relay actions remain disabled. Select only its documented protocol. For a TPG-style mnemonic interface, the command/ACK-or NAK/ENQ/reply sequence matters; sending PR 1 then reading an unqualified float is not a complete implementation. For the nominated VACOM ATMIGRAF source, the exchange is binary framed and different again.

Capture one normal raw reply and one documented status-error case using an isolated emulator before the real controller. Validate framing, channel, checksum where defined, pressure/unit/status and bounded timeout. Each physical connection has one owner; a terminal program and IOC must not interleave queries. Do not issue degas, reset, tare/offset or gauge activation commands as an identity test.

[VACOM source-specific guide](<server-mrtof_pressure_EN.md>)

## Editable cable and pin worksheet

Use the actual connector mating-face drawing, not cable colour alone. A plug viewed from the wire side may mirror the device view. Record both cable ends and continuity before applying power. The UNVERIFIED fields below are intentional; no source-family pin is approved for an unidentified owned device.

| Function | From connector/pin | To connector/pin | Signal/supply | Evidence/reviewer |
|---|---|---|---|---|
| Gauge head cable | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Controller supply | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Analog pressure | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Analog common | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Shield | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| RS232 TX/RX/reference | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| RS485 pair/reference | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| USB | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Ethernet | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Setpoint relay | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |

[Download the editable CSV](<../../integration/worksheets/device-gauges.csv>).

## Commission with independent reference points

For an analog interface, disconnect process controls and use known voltage/current fixtures first. For a physical gauge, compare against a suitable traceable reference under the approved mechanical procedure. Record gas, pressure/temperature conditions, reference uncertainty and tolerance; a successful atmosphere point alone does not validate high vacuum performance.

Test head missing, invalid status, under/overrange, unit change, truncated/wrong channel reply, frozen timestamp, cable loss and controller reboot. A gauge may report a number while its head is OFF or warming up; status and validity must be checked together. STOP for this read-only adapter stops requests/recording as defined, not necessarily deactivates a physical gauge or pump; those actions need separate documented commands.

## Measured acceptance and rollback

The rows below are the physical acceptance sheet for the selected gauge/controller. Define numerical tolerances and a maximum stop deadline from the exact equipment before the run. A software ACK or register echo cannot fill the independent-measurement column.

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

## Save, reopen and hand off

Record the actual saved result folder, source/configuration versions, requests, acknowledgements, measured feedback, units, quality and source UTC. In Studio, Save/Open/Reopen controls may be below the plots: scroll the main content when necessary. Reopening an existing run is read-only and must not write hardware or replay outputs. Keep the original and failed receipts together with a new dated acceptance sheet.

## Source and update record

Manual ID: `device-gauges`. [System catalogue](<../../integration/SYSTEM_MANUAL_CATALOGUE.json>) · [Product verification](<../../integration/SYSTEM_PRODUCTS.json>)

Source hashes bind the current model/UI/configuration, check receipts and diagrams. Conceptual diagrams, source inspection, simulation, native softIOC and physical measurements have separate status. The previous 14 integration guides remain unchanged.
