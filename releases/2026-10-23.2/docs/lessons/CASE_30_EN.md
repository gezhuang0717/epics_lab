# Case 30 BMP280 pressure/temperature

B5 · I2C BMP280

## Learning goal

Explain hPa conversion, reference atmosphere and altitude assumptions.

## Principle and worked example

BMP280 uses device calibration coefficients to compensate pressure and temperature. A common derived-altitude approximation is h = 44330 × [1 − (p/p0)^0.1903] metres. It assumes a reference atmosphere and p0; weather changes can shift derived altitude without motion. Pressure and derived altitude must remain distinct.

## Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified BMP280 pressure/temperature module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

## Source and inspection

Source reference: `30.BMP280气压传感器实验.ipynb`. Original source SHA256:

`445c62172c316e03faa8b25ef67d6b1b3c7717ee0739be717718189e15983e7e`

board.I2C(),explicit0x76; sea_level_pressure1013.25hPa;2s samples.

- No additional defect established in this static pass; this is not a correctness certificate.

## Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | Not explicitly recorded |
| I2C addresses observed in source | 0x76 |
| ADC channels observed in source | Not explicitly recorded |

Verify BMP280 rather than BME280, address strap, bus voltage and pressure-port condition.

## PV reference {#pv-reference}

SIM: `TRAIN:SIM:KIT:30:`  HW: `TRAIN:HW:KIT:30:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `TEMP` | float | ro | degC | sample |
| `PRESSURE` | float | ro | hPa | sample |
| `ALTITUDE:DERIVED` | float | ro | m | sample |
| `SEA_LEVEL_PRESSURE` | float | rw | hPa | configured parameter 800 .. 1200 |

## Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 30. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

## Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Pressure changes with recalculated altitude and configurable reference pressure. |
| invalid | Invalid pressure/reference, NACK and stale samples invalidate derived altitude. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Reject invalid acquisition settings; no actuator limit test for this input-only lesson. |
| stop | Not an actuator lesson; pausing acquisition marks quality PAUSED and preserves the last sample timestamp. |

## Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Compare pressure/temperature with a suitable reference at stable conditions; altitude remains derived.
