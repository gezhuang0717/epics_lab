# DC supply and current limit

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

Open **Start_Lab_Controls.command** from the same release. This is a separate desktop with three synthetic laboratory processes. Click **Start simulation**, select a family, and wait for fresh **SIM** data. The family selector stops all outputs when changed, so click **Enable outputs** again before sending that family's settings.

Choose the example ID in the preset selector, click **Enable outputs**, then **Apply preset**. **Apply preset sends the preset settings immediately**; it does not only fill fields. To try your own values, edit named controls and click **Apply controls**. Observe for the listed interval, then click **Save my run → Open my result**. Each save creates `outputs/lab-YYYYmmdd-HHMMSS-ffffff/report.html` and companion recording files. Save one result per goal and write its path beside your observation.


## Do these goals in order

<span id="s1"></span>

## S1 · Set 5 V

**Before applying:** Select Supply; this stops all outputs. Explicitly enable before applying.

**Do:** Select **S1** in the preset selector. With outputs enabled, click **Apply preset**. It sends these named settings:

Voltage request (`VOLTAGE:CMD`) → `5` V; Current limit (`CURRENT:LIMIT`) → `1` A; Resistive load (`LOAD:OHM`) → `10` ohm; Voltage ramp (`RAMP:RATE`) → `5` V/s

**Observe for 2 s:** At 10 ohm, voltage reaches 5 V and current 0.5 A; regulation becomes CV.

**Save:** Click **Save my run → Open my result**. Find this family's readbacks and request log, note your values and the displayed directory. Save before changing the next preset.

<span id="s2"></span>

## S2 · Current limit

**Before applying:** Continue from S1 without changing family.

**Do:** Select **S2** in the preset selector. With outputs enabled, click **Apply preset**. It sends these named settings:

Voltage request (`VOLTAGE:CMD`) → `12` V; Current limit (`CURRENT:LIMIT`) → `0.2` A; Resistive load (`LOAD:OHM`) → `10` ohm; Voltage ramp (`RAMP:RATE`) → `5` V/s

**Observe for 2 s:** A 12 V request is limited to 2 V and 0.2 A on 10 ohm; regulation is CC.

**Save:** Click **Save my run → Open my result**. Find this family's readbacks and request log, note your values and the displayed directory. Save before changing the next preset.

<span id="s3"></span>

## S3 · Slow voltage ramp

**Before applying:** Click STOP outputs, then Enable outputs before this preset so the voltage starts from zero.

**Do:** Select **S3** in the preset selector. With outputs enabled, click **Apply preset**. It sends these named settings:

Voltage request (`VOLTAGE:CMD`) → `10` V; Current limit (`CURRENT:LIMIT`) → `2` A; Resistive load (`LOAD:OHM`) → `10` ohm; Voltage ramp (`RAMP:RATE`) → `1` V/s

**Observe for 10 s:** From zero, voltage rises 1 V/s toward 10 V; current rises toward 1 A.

**Save:** Click **Save my run → Open my result**. Find this family's readbacks and request log, note your values and the displayed directory. Save before changing the next preset.

## Why this model behaves this way

```text
Vtarget=min(Vset,Ilimit*R); Vnext=V+clip(Vtarget-V,-ramp*dt,+ramp*dt); Vnext=min(Vnext,Ilimit*R); I=Vnext/R; power=Vnext*I.
```

Ideal resistive load 1..1000 ohm, 0..30 V, 0.01..3 A; slew 0.05..30 V/s. Lower current limits clamp immediately. CV/CC are calculated model states. No high voltage, inductance, SCPI model or hardware readback is represented.

| Named control | Allowed range | Unit |
| --- | --- | --- |
| Voltage request (`VOLTAGE:CMD`) | 0 … 30 | V |
| Current limit (`CURRENT:LIMIT`) | 0.01 … 3 | A |
| Resistive load (`LOAD:OHM`) | 1 … 1000 | ohm |
| Voltage ramp (`RAMP:RATE`) | 0.05 … 30 | V/s |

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
| `VOLTAGE:ACK` | V | float |
| `VOLTAGE:RB` | V | float |
| `CURRENT:RB` | A | float |
| `POWER:RB` | W | float |
| `REGULATION` |  | string |

## Finish and check the result

Complete/save the next goal first when it explicitly requires retained state (T1→T2, or the T1→T3 comparison). Otherwise, after saving, click **STOP outputs**. Wait for `OUTPUT:ENABLED=0` and a new `STOP:ACK`. Supply voltage/current and heater output go to zero. Vacuum pump/valve/flow acknowledgements go to zero; pressure relaxes according to the model. Thermal temperature is retained and passively cools; STOP is not an instant reset to ambient. Click **Stop simulation**. Reopening `report.html` does not start an IOC or replay commands. **Reopen saved run** opens a read-only recorded view.

For a fresh initial state, stop the simulation and start it again. Merely changing a preset does not reset the plant. Same-family changes retain model state; changing family sends STOP to all families. After any STOP/fault/restart, enable explicitly before applying settings.

## If the trend differs

Check **SIM**, connected/fresh quality and elapsed observation time. Confirm **Enable outputs** preceded **Apply preset**. A request/ACK is different from a calculated plant readback. Check the initial-state instruction above; e.g. a ramp from an existing voltage differs from a ramp from zero. Retain failure text and save evidence, then stop. The fault selector offers normal/freeze/disconnect exercises; clearing a fault leaves outputs disabled and does not replay old requests.

These are authored, bounded software models exposed by actual localhost CA. Their equations and numerical expectations do not validate a real chamber, supply, heater, sensor, protocol driver, wiring or interlock. The vacuum model uses virtual process addresses only; it supplies no physical WAGO register mapping.

[Return to all experiments](<../../site/more-examples_en.html>) · [Other language](<../../site/lab-practice_supply_zh.html>)

## Source and update record

Manual ID: `lab-supply`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `epics_lab/lab_ioc.py`
- `epics_lab/lab_models.py`
- `epics_lab/lab_ui.py`
- `examples/lab_sim.json`
- `tools/build_more_examples.py`
- `tools/manual_content.py`
