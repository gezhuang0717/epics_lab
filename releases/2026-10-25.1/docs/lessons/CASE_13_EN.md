# Case 13 Rain detector

B3 · SPI MCP3008 + GPIO

## Learning goal

Include electrode corrosion/cleaning, raw scaling and comparator adjustment.

## Principle and worked example

A rain board often exposes analog response and a comparator output. Compare raw ADC code with the digital threshold. Moisture, contamination and electrode corrosion alter the response; an uncalibrated raw code is not rainfall amount or a reliable leak alarm.

## Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified Rain detector module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

## Source and inspection

Source reference: `13.雨滴探测传感器实验.ipynb`. Original source SHA256:

`d00861f71120faf2b01e1f14fdfa60acd1d4675204c2a385ecb9ef6fea5dffe3`

DO Button(17), MCP3008 ch0 mapped 0..100, sample 0.2 s.

- No additional defect established in this static pass; this is not a correctness certificate.

## Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | 17 |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | 0 |

Verify exact analog module, supply/output swing, ADC reference and shared SPI/chip-select; allocate channels instead of reusing ch0 across simultaneous lessons.

## PV reference {#pv-reference}

SIM: `TRAIN:SIM:KIT:13:`  HW: `TRAIN:HW:KIT:13:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `ADC:RAW` | integer | ro | count | sample |
| `ADC:NORM` | float | ro | 1 | sample |
| `ADC:VREF` | float | rw | V | configured parameter 0.1 .. 5 |
| `RAIN:DIGITAL` | enum | ro |  | sample |

## Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 13. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

## Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | dry/wet trend and digital threshold |
| invalid | Reject NaN; compare inconsistent analog/digital signals. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Reject invalid acquisition settings; no actuator limit test for this input-only lesson. |
| stop | Not an actuator lesson; pausing acquisition marks quality PAUSED and preserves the last sample timestamp. |

## Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Observe repeatable dry/wet change and comparator setting; do not label percent as calibrated rainfall.
