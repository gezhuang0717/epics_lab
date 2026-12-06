# Vacuum and gas

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

Open **Start_Lab_Controls.command** from the same release. This is a separate desktop with three synthetic laboratory processes. Click **Start simulation**, select a family, and wait for fresh **SIM** data. The family selector stops all outputs when changed, so click **Enable outputs** again before sending that family's settings.

Choose the example ID in the preset selector, click **Enable outputs**, then **Apply preset**. **Apply preset sends the preset settings immediately**; it does not only fill fields. To try your own values, edit named controls and click **Apply controls**. Observe for the listed interval, then click **Save my run → Open my result**. Each save creates `outputs/lab-YYYYmmdd-HHMMSS-ffffff/report.html` and companion recording files. Save one result per goal and write its path beside your observation.


## Do these goals in order

<span id="v1"></span>

## V1 · Pump down

**Before applying:** Use a fresh simulation for the quoted 5 s value.

**Do:** Select **V1** in the preset selector. With outputs enabled, click **Apply preset**. It sends these named settings:

Pump (`PUMP:CMD`) → `1` ; Gas valve (`VALVE:CMD`) → `0` ; Gas flow (`FLOW:CMD`) → `0` sccm; Leak disturbance (`LEAK:CMD`) → `0` mbar

**Observe for 5 s:** Pressure falls from about 0.001 to 7.73e-6 mbar after 5 s from a fresh model.

**Save:** Click **Save my run → Open my result**. Find this family's readbacks and request log, note your values and the displayed directory. Save before changing the next preset.

<span id="v2"></span>

## V2 · Find a leak

**Before applying:** Continue from V1 with the same family.

**Do:** Select **V2** in the preset selector. With outputs enabled, click **Apply preset**. It sends these named settings:

Pump (`PUMP:CMD`) → `1` ; Gas valve (`VALVE:CMD`) → `0` ; Gas flow (`FLOW:CMD`) → `0` sccm; Leak disturbance (`LEAK:CMD`) → `0.003` mbar

**Observe for 5 s:** Pumping remains on; added leak raises the equilibrium toward 0.003001 mbar.

**Save:** Click **Save my run → Open my result**. Find this family's readbacks and request log, note your values and the displayed directory. Save before changing the next preset.

<span id="v3"></span>

## V3 · Admit gas

**Before applying:** Continue from V2; this preset also removes the leak disturbance.

**Do:** Select **V3** in the preset selector. With outputs enabled, click **Apply preset**. It sends these named settings:

Pump (`PUMP:CMD`) → `1` ; Gas valve (`VALVE:CMD`) → `1` ; Gas flow (`FLOW:CMD`) → `2` sccm; Leak disturbance (`LEAK:CMD`) → `0` mbar

**Observe for 5 s:** At 2 sccm with valve and pump on, pressure approaches 0.002001 mbar; close the valve to recover.

**Save:** Click **Save my run → Open my result**. Find this family's readbacks and request log, note your values and the displayed directory. Save before changing the next preset.

## Why this model behaves this way

```text
Pbase(n+1)=Ptarget+(Pbase(n)-Ptarget)*exp(-dt/1 s); Ptarget=(1e-6 if pump else 0.001)+0.001*flow*valve mbar; Pleak(n+1)=leak+(Pleak(n)-leak)*exp(-dt/1 s); P=Pbase+Pleak.
```

Synthetic 1 s time constant; flow 0..10 sccm; leak 0..0.01 mbar is an added equilibrium-pressure disturbance. No chamber volume, real pumping speed or WAGO register map is inferred.

| Named control | Allowed range | Unit |
| --- | --- | --- |
| Pump (`PUMP:CMD`) | 0 … 1 |  |
| Gas valve (`VALVE:CMD`) | 0 … 1 |  |
| Gas flow (`FLOW:CMD`) | 0 … 10 | sccm |
| Leak disturbance (`LEAK:CMD`) | 0 … 0.01 | mbar |

| Readback/status PV | Unit | Type |
| --- | --- | --- |
| `MODE` |  | string |
| `CONNECTED` |  | int |
| `OUTPUT:ENABLED` |  | int |
| `STOP:ACK` |  | int |
| `QUALITY` |  | string |
| `DATA:AGE` | s | float |
| `TIMESTAMP` | s | float |
| `HEARTBEAT` |  | int |
| `ERROR:TEXT` |  | string |
| `PUMP:ACK` |  | int |
| `VALVE:ACK` |  | int |
| `FLOW:ACK` | sccm | float |
| `PRESSURE:RB` | mbar | float |

## Finish and check the result

Complete/save the next goal first when it explicitly requires retained state (T1→T2, or the T1→T3 comparison). Otherwise, after saving, click **STOP outputs**. Wait for `OUTPUT:ENABLED=0` and a new `STOP:ACK`. Supply voltage/current and heater output go to zero. Vacuum pump/valve/flow acknowledgements go to zero; pressure relaxes according to the model. Thermal temperature is retained and passively cools; STOP is not an instant reset to ambient. Click **Stop simulation**. Reopening `report.html` does not start an IOC or replay commands. **Reopen saved run** opens a read-only recorded view.

For a fresh initial state, stop the simulation and start it again. Merely changing a preset does not reset the plant. Same-family changes retain model state; changing family sends STOP to all families. After any STOP/fault/restart, enable explicitly before applying settings.

## If the trend differs

Check **SIM**, connected/fresh quality and elapsed observation time. Confirm **Enable outputs** preceded **Apply preset**. A request/ACK is different from a calculated plant readback. Check the initial-state instruction above; e.g. a ramp from an existing voltage differs from a ramp from zero. Retain failure text and save evidence, then stop. The fault selector offers normal/freeze/disconnect exercises; clearing a fault leaves outputs disabled and does not replay old requests.

These are authored, bounded software models exposed by actual localhost CA. Their equations and numerical expectations do not validate a real chamber, supply, heater, sensor, protocol driver, wiring or interlock. The vacuum model uses virtual process addresses only; it supplies no physical WAGO register mapping.

[Return to all experiments](<../../site/more-examples_en.html>) · [Other language](<../../site/lab-practice_vacuum_zh.html>)

## Source and update record

Manual ID: `lab-vacuum`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `epics_lab/lab_ioc.py`
- `epics_lab/lab_models.py`
- `epics_lab/lab_ui.py`
- `examples/lab_sim.json`
- `tools/build_more_examples.py`
- `tools/manual_content.py`
