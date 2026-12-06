# Case 14 PS2 joystick

B3 · SPI MCP3008

## Learning goal

Explain analog switch channel, calibration and independent axes before direction decoding.

## Principle and worked example

A joystick uses two potentiometers and often a push switch. Center each axis and define a deadband around the measured center to avoid jitter. Normalization can use (code − center) / span, with separate spans on either side. Confirm the source Z channel and real module pin labels before use.

## Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified PS2 joystick module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

## Source and inspection

Source reference: `14.PS2操纵杆实验.ipynb`. Original source SHA256:

`5708b1c26e51a5f607c543e5f84813718a233937cf449b6354eea4866dea5be7`

MCP3008 ch0/1/2; normalized*1024 then map 0..1023 to 0..255; thresholds 30/225 and center about 125.

- Multiplication by 1024 then 1023 mapping can overshoot; verify axis labels, press logic and branch priority.

## Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | Not explicitly recorded |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | 0, 1, 2 |

Verify exact analog module, supply/output swing, ADC reference and shared SPI/chip-select; allocate channels instead of reusing ch0 across simultaneous lessons.

## PV reference {#pv-reference}

SIM: `TRAIN:SIM:KIT:14:`  HW: `TRAIN:HW:KIT:14:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `X:RAW` | integer | ro | count | sample |
| `Y:RAW` | integer | ro | count | sample |
| `Z:RAW` | integer | ro | count | sample |
| `DIRECTION` | enum | ro |  | sample |
| `DEADBAND` | float | rw | count | configured parameter 0 .. 127 |

## Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 14. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

## Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | center, cardinal/diagonal directions and press |
| invalid | Test full-scale rounding, deadband boundaries and direction priority. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Reject invalid acquisition settings; no actuator limit test for this input-only lesson. |
| stop | Not an actuator lesson; pausing acquisition marks quality PAUSED and preserves the last sample timestamp. |

## Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Record actual channel/axis/sign/press mapping and neutral deadband.
