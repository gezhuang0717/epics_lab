# Valves from coil and feedback to tested operation

Manual edition 2026-10-25.1. Begin with the available simulator exercise. Exact owned hardware and physical acceptance remain unverified.

## A valve is more than a digital bit

A command requests an action; coil voltage, actuator motion, end-switch feedback and leak-tight process isolation are different observations. Record whether the valve is direct solenoid, pneumatic with pilot solenoid, manual, motorized or a proportional control valve. A 24 V label does not identify its flow direction, actuator fail-state, pressure limits or connector.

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

## Representative official products and documents

Checked 25 October 2026 for the stated limited scope. These are comparison/quotation candidates, not known owned models or guaranteed replacements. Finland/China quotes must identify full article number, accessories, protocol/software entitlement, lead time, local support and commercial terms; budget and quantities remain unknown.

| Candidate | Verified scope | Official links |
|---|---|---|
| Bürkert Type 6011 representative article 134111 | Representative normally closed 2/2 direct solenoid, 24 VDC 4 W, G 1/8 stainless/FKM variant. Connector, media and pressure limits are article-specific. | [product](https://www.burkert-usa.com/en/products/134111) · [manual/reference](https://www.burkert.com/en/Media/plm/MAN/MA/ma6011-standard-eu-ml.pdf) |
| VAT Series 01.0 Mini UHV Gate Valve | Manual and pneumatic versions; actuator may close on spring, open on spring or be double acting. Position-indicator/solenoid/flange options differ. | [product](https://www.vatgroup.com/series/mini-uhv-gate-valve) · [manual/reference](https://www.vatgroup.com/series/mini-uhv-gate-valve/01032-UE42) |

[WAGO/iseg/MPOD supplier shortlist and quotation worksheet](<purchasing_EN.md>)

## Choose the physical valve and fail-state

A small process-solenoid example and a UHV gate valve are not substitutes. Specify media compatibility, cleanliness, seals, connector/flange, pressure and opening pressure-difference limits, leak rate, conductance/orifice and duty cycle. For a pneumatic valve also specify air quality, regulator, tubing, pilot valves, single/double action and loss-of-air behavior.

Normally closed means the selected actuator/circuit returns toward closed in its stated deenergized condition; it is not a guarantee of zero leakage or behavior under every pressure. VAT series 01.0 includes closing-spring, opening-spring and double-acting choices. Identify the complete article, not only the series. Measure the actual no-power/no-air state during commissioning.

## Coil supply and driver circuit

A valve coil is not a Pi GPIO load. Use a rated WAGO output/industrial driver or approved relay interface with an external supply, fuse and load protection. Confirm output topology: sourcing PNP, sinking NPN, isolated contact or another driver type. Confirm common/reference and whether isolation must be retained.

Worked electrical example only: a representative 24 VDC 4 W coil has nominal steady current I=P/V=4/24=0.167 A. That does not prove compatibility with a 0.5 A output: inrush, duty, wiring, thermal limits, total terminal current and protection still matter.

An inductive DC coil needs the manufacturer-approved suppression. A diode has polarity and can slow release; a plug with LED/suppressor may also impose polarity. Do not choose a generic flyback orientation or suppressor from wire colour. Verify release time against the required fail-state. AC coils need a different rated protection approach.

```text
approvedDC -> fuse -> rated output/driver -> valvecoil -> approvedreturn
                                 |
                         approved suppression

open/closed limits -> compatibleDI -> measuredposition/status
EPICSrequest -> driverrequest    (not directPiGPIO)
```

## Feedback and state machine

Use separate OPEN_REQUEST and CLOSE/STOP requests, command acknowledgement and independent OPEN/CLOSED feedback where available. Proposed physical states are UNKNOWN, CLOSED, OPENING, OPEN, CLOSING and FAULT. These are a future adapter contract, not implemented valve PV names.

An opening command may be acknowledged while the mechanism is blocked. Both end-switches true may indicate wiring/polarity failure; both false may be intermediate or faulty depending on the exact actuator. Give every move a bounded deadline and use manufacturer-defined switch semantics. Unknown/stale feedback cannot assert a safe closed position.

An EPICS permit supervises normal operation. Process protection, emergency stop and independent gas/HV isolation need their separately engineered circuits; a software bit cannot certify them.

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

## Commission using an indicator before a valve

1. Disconnect the real coil and process line. Use a rated indicator/dummy load and two independent input fixtures for open/closed feedback.

2. Verify startup OFF, explicit enable, one opening request and its bounded timeout. Toggle the feedback fixture only after the request; the display must distinguish command ACK from open feedback.

3. Test contradictory feedback, wrong polarity, no feedback, stale/disconnected input and output driver failure. The new request must be inhibited or fail visibly; no automatic repeat pulse is permitted.

4. Verify STOP/cancel clears queued opening requests and returns the approved dummy state. A bo.HIGH pulse is a timed return to zero, not debounce and not proof of mechanical closure.

5. Only after electrical acceptance, complete the approved pneumatic/fluidic procedure with isolated pressure and qualified assembly. Measure actual travel, no-power/no-air state and required leak/shutoff performance; do not derive them from the indicator trial.

## Editable cable and pin worksheet

Use the actual connector mating-face drawing, not cable colour alone. A plug viewed from the wire side may mirror the device view. Record both cable ends and continuity before applying power. The UNVERIFIED fields below are intentional; no source-family pin is approved for an unidentified owned device.

| Function | From connector/pin | To connector/pin | Signal/supply | Evidence/reviewer |
|---|---|---|---|---|
| Coil positive | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Coil return | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Suppressor | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Driver request | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Driver common/isolation | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Open feedback | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Closed feedback | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Feedback supply | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Feedback common | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Pneumatic inlet | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Process inlet/outlet | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |

[Download the editable CSV](<../../integration/worksheets/device-valves.csv>).

## Troubleshooting by layer

No coil voltage: inspect enable, output type, fuse and field supply. Correct voltage but no motion: stop and check the exact coil, plug, actuator, pressure/air and mechanical condition. Motion but wrong feedback: inspect switch type, supply, common, input polarity and channel map. Closed feedback but continuing flow: treat as a process/shutoff failure, not a reason to invert the EPICS label. Loss of air or communication must follow its approved fail state; do not repeatedly energize to clear an error.

## Measured acceptance and rollback

The rows below are the physical acceptance sheet for the selected valve/actuator. Define numerical tolerances and a maximum stop deadline from the exact equipment before the run. A software ACK or register echo cannot fill the independent-measurement column.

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

Manual ID: `device-valves`. [System catalogue](<../../integration/SYSTEM_MANUAL_CATALOGUE.json>) · [Product verification](<../../integration/SYSTEM_PRODUCTS.json>)

Source hashes bind the current model/UI/configuration, check receipts and diagrams. Conceptual diagrams, source inspection, simulation, native softIOC and physical measurements have separate status. The previous 14 integration guides remain unchanged.
