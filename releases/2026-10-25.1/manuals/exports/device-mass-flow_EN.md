# Mass flow from gas specification to measured control

Manual edition 2026-10-25.1. Begin with the available simulator exercise. Exact owned hardware and physical acceptance remain unverified.

## What is being controlled

A mass flow controller contains a sensor and control valve. Its setpoint, reported flow, valve drive, upstream/downstream pressure and an independent flow reference are different quantities. A mass flow meter measures but may not actuate. An MFC control valve is not automatically a leak-tight isolation or emergency shutoff valve.

## First working exercise: exact controls

This is a real available software exercise through localhost Channel Access. It is not a physical WAGO/iseg/valve/gauge/MFC driver. Start with it so that the request→ACK→trend→saved result workflow is understood before wiring.

1. Open `Start_Lab_Controls.command` in the release folder. Opening the window does not start the IOC.

2. Select **Vacuum and gas** and **V3 · Admit gas**.

3. Click **Start simulation / 开始模拟**, wait for connected fresh GOOD data, then **Enable outputs / 启用输出**.

4. Click **Apply preset / 应用预设**. Settings are: pump ON, valve OPEN, flow 2 sccm, leak 0.

5. Pressure approaches 0.002001 mbar; close Gas valve with Apply controls to recover.

6. Click **Save my run / 保存本次**, then **Open my result / 打开结果**. Copy the actual displayed output path into your notebook.

7. Finish with **STOP outputs / 停止输出 → Stop simulation / 结束模拟**. Use **Reopen saved run / 重开记录** to inspect saved data without replay.

Fault practice: select **Freeze sample / 冻结采样 → Apply fault / 应用故障** and observe STALE. Select **Normal / 正常 → Apply fault**, wait for fresh data and explicitly enable outputs again. A reconnect is never an automatic enable. Save the fault run separately and compare quality/timestamps, not just numbers.

## What the current simulator does and does not measure

VACUUM FLOW:CMD and FLOW:ACK represent a synthetic request/acknowledgement. FLOW:ACK is not an independently measured MFC flow. PRESSURE:RB follows the authored chamber model and does not prove a real gas line, calibration, leak rate or pumping speed. A future physical MFC adapter needs separate measured FLOW, gas, reference conditions, device status and quality.

## Representative official products and documents

Checked 25 October 2026 for the stated limited scope. These are comparison/quotation candidates, not known owned models or guaranteed replacements. Finland/China quotes must identify full article number, accessories, protocol/software entitlement, lead time, local support and commercial terms; budget and quantities remain unknown.

| Candidate | Verified scope | Official links |
|---|---|---|
| Alicat Scientific MC series laminar differential-pressure mass flow controller | Measures mass/volumetric flow, pressure and temperature. Exact range, valve, connector and communication options must be chosen. Manual Rev 0 dated 2020-02-05 describes analog/serial ownership and representative 8 pin MiniDIN. | [product](https://www.alicat.com/products/gas-flow/mass-flow-controller/laminar-dp-mass-flow-controllers/) · [manual/reference](https://documents.alicat.com/manuals/DOC-MANUAL-MC.pdf) |

[WAGO/iseg/MPOD supplier shortlist and quotation worksheet](<purchasing_EN.md>)

## Mass, actual volume and standard volume

Record exactly what sccm/slpm means for the selected unit: standard reference temperature and absolute pressure must accompany the value. Standardized volume flow is related to mass flow by the gas density at those reference conditions. It is different from actual ccm at the current line pressure/temperature. Select the correct gas/calibration or mixture; do not reuse anair calibration blindly for helium.

Ideal-gas teaching relation, with temperatures in kelvin and pressures absolute: Qref=Qactual*(Pactual/Pref)*(Tref/Tactual). A more general relation includes Zref/Zactual for compressibility. If actual flow is 100 ccm at twice the reference pressure and the same temperature, the ideal reference flow is 200 sccm. This is a worked physics example, not a calibration procedure or a claim that every MFC uses this simplified model.

For an analog teaching fixture with full scale 20 sccm, 2 sccm is 10%full scale. It corresponds to 0.5 V for an exact 0..5 V mapping, 1 V for 0..10 V, or 5.6 mA for 4..20 mA. These mappings are conditional; choose the device's ordered signal and configured full scale, then prove it with independent measurement.

## Design the gas path before energizing a valve

Identify the gas/material compatibility, cleanliness/filter, full scale/range, allowed inlet/outlet absolute pressures, required differential pressure/headroom, fittings/seals, flow direction, calibration, shutoff leakage and maximum pressure rating. A supply regulator, manual isolation, independent shutoff and safe exhaust/process connection are separate components. Do not assume an MFC can regulate correctly into any vacuum or backpressure.

Start with no flowing process gas and a zero request, according to the approved device procedure. Mechanical assembly, pressure/leak tests and gas release routes must be settled before flow control trials. Choose an approved inert teaching medium and test conditions with the operator; this guide specifies no cylinder pressure or regulator setting for unidentified equipment.

```text
approved gas/source -> regulator/filter -> manual isolation -> MFC(direction)
                                                           |
                            independent flow reference <- process/exhaust
                 separately engineered shutoff + status/feedback as required
```

## Select exactly one setpoint owner

Choose the ordered interface: analog voltage/current, RS232, RS485 ASCII, Modbus RTU or an exact Ethernet option. An RS485 connector does not imply Modbus, and an ASCII unit letter is not the Modbus unit ID. Record physical level, cable, baud/parity/framing, address, terminator and field mapping before writing requests.

The representative Alicat documentation distinguishes analog and serial/front panel setpoints. An operator changing the front panel may override a serial value when that source is selected. Decide and record ownership rather than running two control programs. A zero software request, loss-of-communication action, power-up setpoint and independent shutoff are separate settings; inspect each on the actual firmware. Default idle behavior may retain a request, so do not assume cable loss stops flow.

## Connector example, still a draft for owned equipment

Only for the representative MC manual Rev 0(2020-02-05), the standard 8 pin MiniDIN table below is a source transcription. It is not approval for an actual controller: other connector/options/revisions differ. Match the calibration label, exact pinout document and mating-face view; verify continuity. Colours are intentionally not assigned.

| Reference pin | Reference function | Owned device status |
|---|---|---|
| 3 | RS232 RX / RS485 option as specified | UNVERIFIED |
| 4 | Analog setpoint | UNVERIFIED |
| 5 | RS232 TX / RS485 option as specified | UNVERIFIED |
| 6 | Primary voltage monitor option | UNVERIFIED |
| 7 | Power supply input per exact rating | UNVERIFIED |
| 8 | Common for specified power/signals | UNVERIFIED |
| 1/2 | Option/reserved function, not a guessed power feed | UNVERIFIED |

Use the supplied compatible cable where possible. RS232 is not TTL and must not be attached directly to Pi GPIO. A 4..20 mA source output must not be wired as a loop-powered transmitter without the required compatible input/isolation. Never infer supply rating from the presence of a barrel connector.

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

## Editable cable and pin worksheet

Use the actual connector mating-face drawing, not cable colour alone. A plug viewed from the wire side may mirror the device view. Record both cable ends and continuity before applying power. The UNVERIFIED fields below are intentional; no source-family pin is approved for an unidentified owned device.

| Function | From connector/pin | To connector/pin | Signal/supply | Evidence/reviewer |
|---|---|---|---|---|
| Supply positive | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Supply common | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Analog setpoint | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Analog monitor | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Serial RX | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Serial TX | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| RS485 pair | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Shield | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Shutoff request | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Shutoff feedback | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Gas inlet | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Gas outlet | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |

[Download the editable CSV](<../../integration/worksheets/device-mass-flow.csv>).

## Read-only and low-flow commissioning

Read identity, firmware, selected gas, reference conditions, full scale, units, communication mode, active setpoint source, pressure/temperature and device faults before any flow request. Use the vendor's documented query sequence; a read-only adapter must not silently tare, change gas, enable the valve or alter limits at startup.

Test a fake frame/analog fixture first: zero, low and midscale, wrong unit/gas, invalid status, truncated/delayed reply, stale measurement and disconnect. Define the future PV contract with requested setpoint, device ACK, measured flow, reference conditions, quality and timestamp. Preserve the original units in the run.

With physical gas approved, compare low flow against an independent reference, then approved midrange. Record inlet/outlet pressure and control headroom, settling window, uncertainty and tolerance. Validate zero-request leak/shutoff behavior separately; if shutoff is required, measure its independent valve/contact/flow evidence.

STOP must request the selected safe action and report unconfirmed state if communication is lost. The independent shutoff path remains responsible where required. Reconnect/restart must not restore flow; operator reset plus a fresh explicit request is needed.

## Measured acceptance and rollback

The rows below are the physical acceptance sheet for the selected MFC/gas path. Define numerical tolerances and a maximum stop deadline from the exact equipment before the run. A software ACK or register echo cannot fill the independent-measurement column.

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

![Concept only - physical connections unverified](<../../integration/diagrams/gas-line.svg>)

## Save, reopen and hand off

Record the actual saved result folder, source/configuration versions, requests, acknowledgements, measured feedback, units, quality and source UTC. In Studio, Save/Open/Reopen controls may be below the plots: scroll the main content when necessary. Reopening an existing run is read-only and must not write hardware or replay outputs. Keep the original and failed receipts together with a new dated acceptance sheet.

## Source and update record

Manual ID: `device-mass-flow`. [System catalogue](<../../integration/SYSTEM_MANUAL_CATALOGUE.json>) · [Product verification](<../../integration/SYSTEM_PRODUCTS.json>)

Source hashes bind the current model/UI/configuration, check receipts and diagrams. Conceptual diagrams, source inspection, simulation, native softIOC and physical measurements have separate status. The previous 14 integration guides remain unchanged.
