# Temperature controller

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

Open **Start_Lab_Controls.command** from the same release. This is a separate desktop with three synthetic laboratory processes. Click **Start simulation**, select a family, and wait for fresh **SIM** data. The family selector stops all outputs when changed, so click **Enable outputs** again before sending that family's settings.

Choose the example ID in the preset selector, click **Enable outputs**, then **Apply preset**. **Apply preset sends the preset settings immediately**; it does not only fill fields. To try your own values, edit named controls and click **Apply controls**. Observe for the listed interval, then click **Save my run → Open my result**. Each save creates `outputs/lab-YYYYmmdd-HHMMSS-ffffff/report.html` and companion recording files. Save one result per goal and write its path beside your observation.


## Do these goals in order

<span id="t1"></span>

## T1 · Temperature step to 40

**Before applying:** For a 22 degC start, stop/start the simulation; then select Thermal and enable explicitly.

**Do:** Select **T1** in the preset selector. With outputs enabled, click **Apply preset**. It sends these named settings:

Temperature setpoint (`SETPOINT:CMD`) → `40` degC; Thermal disturbance (`DISTURBANCE:CMD`) → `0` degC/s; Proportional gain Kp (`KP:CMD`) → `8` %/degC; Integral gain Ki (`KI:CMD`) → `0.6` %/(degC*s)

**Observe for 60 s:** Heater initially saturates at 100%, then falls; temperature approaches 40 degC over about 60 s.

**Save:** Click **Save my run → Open my result**. Find this family's readbacks and request log, note your values and the displayed directory. Save before changing the next preset.

<span id="t2"></span>

## T2 · Change setpoint to 30

**Before applying:** Do this after T1 in the same family without STOP, keeping the temperature and bounded PI integral.

**Do:** Select **T2** in the preset selector. With outputs enabled, click **Apply preset**. It sends these named settings:

Temperature setpoint (`SETPOINT:CMD`) → `30` degC; Thermal disturbance (`DISTURBANCE:CMD`) → `0` degC/s; Proportional gain Kp (`KP:CMD`) → `8` %/degC; Integral gain Ki (`KI:CMD`) → `0.6` %/(degC*s)

**Observe for 60 s:** From 40 degC, heater drops and passive cooling approaches 30 degC; there is no active cooling.

**Save:** Click **Save my run → Open my result**. Find this family's readbacks and request log, note your values and the displayed directory. Save before changing the next preset.

<span id="t3"></span>

## T3 · Cooling disturbance

**Before applying:** First reapply T1 and let it approach equilibrium; note heater percentage. Then apply T3 without STOP and compare after the listed interval.

**Do:** Select **T3** in the preset selector. With outputs enabled, click **Apply preset**. It sends these named settings:

Temperature setpoint (`SETPOINT:CMD`) → `40` degC; Thermal disturbance (`DISTURBANCE:CMD`) → `-0.3` degC/s; Proportional gain Kp (`KP:CMD`) → `8` %/degC; Integral gain Ki (`KI:CMD`) → `0.6` %/(degC*s)

**Observe for 60 s:** At the same setpoint, cooling requires about 15 percentage points more heater at equilibrium.

**Save:** Click **Save my run → Open my result**. Find this family's readbacks and request log, note your values and the displayed directory. Save before changing the next preset.

## Why this model behaves this way

```text
e=SP-T; u=clip(Kp*e+integral,0,100) percent; integral+=Ki*e*dt only when unsaturated or error drives inward, bounded 0..100; Tnext=22+(T-22)*exp(-dt/25)+(2*u/100+disturbance)*25*(1-exp(-dt/25)).
```

Ambient 22 degC, time constant 25 s, full-heater gain 2 degC/s, heater only (no active cooling), setpoint 22..65 degC; disturbance -0.5..0.5 degC/s. Temperature is clipped to -20..90 degC as a simulation bound. PI defaults Kp=8 percent/degC, Ki=0.6 percent/(degC*s). No tuning or safety claim applies to hardware.

| Named control | Allowed range | Unit |
| --- | --- | --- |
| Temperature setpoint (`SETPOINT:CMD`) | 22 … 65 | degC |
| Thermal disturbance (`DISTURBANCE:CMD`) | -0.5 … 0.5 | degC/s |
| Proportional gain Kp (`KP:CMD`) | 1 … 30 | %/degC |
| Integral gain Ki (`KI:CMD`) | 0 … 5 | %/(degC*s) |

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
| `SETPOINT:ACK` | degC | float |
| `TEMP:RB` | degC | float |
| `HEATER:RB` | % | float |
| `ERROR:RB` | degC | float |
| `INTEGRAL:RB` | % | float |

## Finish and check the result

Complete/save the next goal first when it explicitly requires retained state (T1→T2, or the T1→T3 comparison). Otherwise, after saving, click **STOP outputs**. Wait for `OUTPUT:ENABLED=0` and a new `STOP:ACK`. Supply voltage/current and heater output go to zero. Vacuum pump/valve/flow acknowledgements go to zero; pressure relaxes according to the model. Thermal temperature is retained and passively cools; STOP is not an instant reset to ambient. Click **Stop simulation**. Reopening `report.html` does not start an IOC or replay commands. **Reopen saved run** opens a read-only recorded view.

For a fresh initial state, stop the simulation and start it again. Merely changing a preset does not reset the plant. Same-family changes retain model state; changing family sends STOP to all families. After any STOP/fault/restart, enable explicitly before applying settings.

## If the trend differs

Check **SIM**, connected/fresh quality and elapsed observation time. Confirm **Enable outputs** preceded **Apply preset**. A request/ACK is different from a calculated plant readback. Check the initial-state instruction above; e.g. a ramp from an existing voltage differs from a ramp from zero. Retain failure text and save evidence, then stop. The fault selector offers normal/freeze/disconnect exercises; clearing a fault leaves outputs disabled and does not replay old requests.

These are authored, bounded software models exposed by actual localhost CA. Their equations and numerical expectations do not validate a real chamber, supply, heater, sensor, protocol driver, wiring or interlock. The vacuum model uses virtual process addresses only; it supplies no physical WAGO register mapping.

[Return to all experiments](<../../site/more-examples_en.html>) · [Other language](<../../site/lab-practice_thermal_zh.html>)

## Source and update record

Manual ID: `lab-thermal`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `epics_lab/lab_ioc.py`
- `epics_lab/lab_models.py`
- `epics_lab/lab_ui.py`
- `examples/lab_sim.json`
- `tools/build_more_examples.py`
- `tools/manual_content.py`
