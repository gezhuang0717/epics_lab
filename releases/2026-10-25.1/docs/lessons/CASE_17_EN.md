# Case 17 Analog temperature / thermistor

B3 · SPI MCP3008 + GPIO

## Learning goal

Show divider orientation, equation, constants and uncertainty; comparator is separate.

## Principle and worked example

A thermistor divider converts resistance to voltage. For a verified divider topology, the beta model is 1/T = 1/T0 + ln(R/R0)/B, where temperatures are kelvin. End codes causing zero or infinite resistance must be invalid. R0, T0, B, divider orientation and self-heating must be known before reporting physical degrees Celsius.

## Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified Analog temperature / thermistor module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

## Source and inspection

Source reference: `17.模拟温度传感器实验.ipynb`. Original source SHA256:

`32980aca4ac0e8014260a337f2eae5ba3b0f5ca4f73e4acdc06c0a9b543e05a9`

MCP3008 ch0 + DO17; source assumes 3.3 V, 10 kohm, beta3950, reference25 C; 0.2 s.

- ADC endpoints cause division/log singularities; source constants and divider orientation need physical verification.

## Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | 17 |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | 0 |

Verify exact analog module, supply/output swing, ADC reference and shared SPI/chip-select; allocate channels instead of reusing ch0 across simultaneous lessons.

## PV reference {#pv-reference}

SIM: `TRAIN:SIM:KIT:17:`  HW: `TRAIN:HW:KIT:17:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `ADC:RAW` | integer | ro | count | sample |
| `ADC:NORM` | float | ro | 1 | sample |
| `ADC:VREF` | float | rw | V | configured parameter 0.1 .. 5 |
| `THERMISTOR:DIGITAL` | enum | ro |  | sample |
| `TEMP` | float | ro | degC | sample |
| `THERMISTOR:BETA` | float | rw | K | configured parameter 100 .. 10000 |
| `THERMISTOR:R0` | float | rw | ohm | configured parameter 1 .. 1000000 |
| `THERMISTOR:T0` | float | rw | degC | configured parameter -100 .. 200 |

## Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 17. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

## Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | known divider resistances produce temperatures |
| invalid | Test ADC0/1 before logarithm/division, invalid beta and missing calibration. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Reject invalid acquisition settings; no actuator limit test for this input-only lesson. |
| stop | Not an actuator lesson; pausing acquisition marks quality PAUSED and preserves the last sample timestamp. |

## Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Compare against a reference thermometer at several steady conditions with approved tolerances.
