# iseg and MPOD identification, cables and communication

Manual edition 2026-10-25.1. Begin with the available simulator exercise. Exact owned hardware and physical acceptance remain unverified.

## Identify the complete HV system first

iseg is a device family, not one universal protocol. Record crate/bin, controller, each module, channel count, voltage/current/polarity, output connector/cable, firmware and independent interlock. Keep the output physically unenergized for identity/network work. A module model alone does not determine the controller or an EPICS PV list.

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

## Choose one communication architecture

| Architecture | Required identity | Client/integration |
|---|---|---|
| iCS/native EPICS | Exact CC24/iCSmini2/controller and enabled IOC | Read vendor-generated PV list; isolated CA client |
| MPOD/SNMP | Exact MPOD controller, firmware and matching MIB | Read-only SNMP first; separate owned EPICS bridge |
| Direct CAN | Exact module CAN protocol, interface, bitrate, IDs, termination | One CAN owner; compatible driver and controller policy |
| Other SCPI/serial | Only if exact unit documents it | Model-specific adapter; no generic VSET/VMON assumption |

A CAN connector and an Ethernet connector may be physically similar but are not interchangeable. Do not run a direct CAN master and a crate/controller owner concurrently without documented arbitration. A standard MPOD Ethernet/SNMP controller and the optional CC24/iCS services require different configuration and software.

## Representative official products and documents

Checked 25 October 2026 for the stated limited scope. These are comparison/quotation candidates, not known owned models or guaranteed replacements. Finland/China quotes must identify full article number, accessories, protocol/software entitlement, lead time, local support and commercial terms; budget and quantities remain unknown.

| Candidate | Verified scope | Official links |
|---|---|---|
| iseg MMS CC24/CC23 controller family | CC24 master/CC23 slave architecture and preconfigured iCS services including EPICS and SNMP; controller CAN extension is distinct from an Ethernet client interface. | [product](https://iseg-hv.com/en/products/detail/MMS-Controller) · [manual/reference](https://iseg-hv.com/download/ACCESSORIES/iCSmini2/archive/iseg_manual_iCSmini2_en_2.6.pdf) |
| WIENER MPOD full size system; controller option matters | Modular crate/controller; standard Ethernet SNMP and optional iseg CC24/iCS controller with EPICS are different choices. MPOD 3.2 manual describes read commands and MIB channel indexing. | [product](https://www.wiener-d.com/product/mpod-full-size-crate/) · [manual/reference](https://iseg-hv.com/download/SYSTEMS/MMS/MPOD/WIENER_MPOD_Manual_3.2.pdf) |

[WAGO/iseg/MPOD supplier shortlist and quotation worksheet](<purchasing_EN.md>)

## Cables, grounding and interlock record

Use the module manufacturer's output connector and rated cable assembly for polarity, voltage, current, shielding and return. A BNC-like connector is not proof of an HV rating. Record whether outputs share a return or float, and the permitted isolation voltage. Do not connect a grounded oscilloscope or generic DMM until its range/category and grounding effect are approved.

CAN wiring needs the exact connector pinout, bus topology, allowed length/bitrate, reference/shield and specified termination. Check unpowered continuity against the selected manual. Ethernet uses a standard patch cable to the controller's Ethernet port, not an unidentified CAN/serial socket.

The hardware inhibit/interlock is a separate rated circuit with defined open-circuit and power-loss states. WAGO may supervise status or an approved request interface; it does not make an ordinary DO or calc record a safety relay. Record independent feedback of the actual inhibited/disabled state.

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

## Read identity and status before any output

For native iCS, obtain the current generated database/substitution/PV list from that controller's configuration service. Preserve its version/hash privately and rename only in a reviewed bridge/profile. Read identity, module/channel status, configured limits and measured monitor values with outputs disabled; do not guess PV names from an old laboratory.

For MPOD/SNMP, install a compatible Net-SNMP client and the exact controller MIB, then read only crate identity/status. Supply a locally configured read-only credential; no default or real community is printed here. The example below is a manual command for an explicitly identified isolated bench, not an action performed during documentation.

```sh
# Variables must name only an identified isolated bench.
: "${ISEG_IP:?Set the approved isolated controller address}"
: "${MIB_DIR:?Set the matching local MIB directory}"
: "${SNMP_READ_COMMUNITY:?Use a private read-only configuration}"
snmpget -v 2c -t 1 -r 0 -M +"$MIB_DIR" \
  -m +WIENER-CRATE-MIB -c "$SNMP_READ_COMMUNITY" \
  "$ISEG_IP" sysMainSwitch.0
```

Expected: the status of the selected crate, with no state change. A timeout does not justify snmpset, resetting the crate or trying credentials. Validate slot/channel/OID mapping from the current MIB and controller before creating channel records.

## Editable cable and pin worksheet

Use the actual connector mating-face drawing, not cable colour alone. A plug viewed from the wire side may mirror the device view. Record both cable ends and continuity before applying power. The UNVERIFIED fields below are intentional; no source-family pin is approved for an unidentified owned device.

| Function | From connector/pin | To connector/pin | Signal/supply | Evidence/reviewer |
|---|---|---|---|---|
| Controller Ethernet | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| CANH | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| CANL | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| CAN reference/shield | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| CAN termination | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Interlock | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| HV output | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| HV return | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Voltage/current monitor | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Protective earth | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |

[Download the editable CSV](<../../integration/worksheets/device-iseg.csv>).

## Commission one channel under a separate approved procedure

The generic SUPPLY simulation is only a training analogy; it is not an iseg hardware backend. Before physical energizing, specify the exact load/cable/enclosure, discharge path, output polarity, maximum voltage/current/power, ramp and trip/inhibit behavior. The operator-approved procedure begins with all outputs disabled and one selected channel; its test limits are device/load-specific, not the simulator's 30 V range.

Separate setpoint, protocol acknowledgement, internal measured monitor and independent reference. Test channel addressing, limit/trip indications, inhibit, bounded ramp cancel/STOP and restart without enabling. A software OFF request is unconfirmed until the required state/readback and discharge acceptance are observed. Never auto power-cycle a crate as error recovery.

## Measured acceptance and rollback

The rows below are the physical acceptance sheet for iseg/MPOD. Define numerical tolerances and a maximum stop deadline from the exact equipment before the run. A software ACK or register echo cannot fill the independent-measurement column.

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

![Concept only - physical connections unverified](<../../integration/diagrams/iseg-paths.svg>)

## Save, reopen and hand off

Record the actual saved result folder, source/configuration versions, requests, acknowledgements, measured feedback, units, quality and source UTC. In Studio, Save/Open/Reopen controls may be below the plots: scroll the main content when necessary. Reopening an existing run is read-only and must not write hardware or replay outputs. Keep the original and failed receipts together with a new dated acceptance sheet.

## Source and update record

Manual ID: `device-iseg`. [System catalogue](<../../integration/SYSTEM_MANUAL_CATALOGUE.json>) · [Product verification](<../../integration/SYSTEM_PRODUCTS.json>)

Source hashes bind the current model/UI/configuration, check receipts and diagrams. Conceptual diagrams, source inspection, simulation, native softIOC and physical measurements have separate status. The previous 14 integration guides remain unchanged.
