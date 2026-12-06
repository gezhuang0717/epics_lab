# Case 16 Analog Hall sensor

B3 · SPI MCP3008

## Learning goal

Explain midpoint offset, hysteresis and why raw code is not magnetic-field units.

## Principle and worked example

A linear Hall sensor has a baseline output and shifts with magnetic-field polarity and strength. Use a neutral band and hysteresis to avoid threshold chatter. The lesson labels relative pole response; tesla or gauss requires the exact sensitivity, supply dependence and calibration.

## Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified Analog Hall sensor module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

## Source and inspection

Source reference: `16.模拟霍尔传感器实验.ipynb`. Original source SHA256:

`e6075d2aa755c5054864b1ca34bf26dc53dd8046c2b7dbcd92ef2c3c862cdf31`

MCP3008 ch0; scaled 0..255; source neutral test 129..137, <128 or >138 other states.

- Source can leave makerobo_tmp unset at exactly128/138; destroy() undefined; pole comments/labels inconsistent.

## Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | Not explicitly recorded |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | 0 |

Verify exact analog module, supply/output swing, ADC reference and shared SPI/chip-select; allocate channels instead of reusing ch0 across simultaneous lessons.

## PV reference {#pv-reference}

SIM: `TRAIN:SIM:KIT:16:`  HW: `TRAIN:HW:KIT:16:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `ADC:RAW` | integer | ro | count | sample |
| `ADC:NORM` | float | ro | 1 | sample |
| `ADC:VREF` | float | rw | V | configured parameter 0.1 .. 5 |
| `POLE:RELATIVE` | enum | ro |  | sample |
| `HYSTERESIS` | float | rw | count | configured parameter 0 .. 127 |

## Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 16. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

## Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | neutral and opposite magnet orientations |
| invalid | Exercise 127,128,129,137,138,139 and hysteresis. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Reject invalid acquisition settings; no actuator limit test for this input-only lesson. |
| stop | Not an actuator lesson; pausing acquisition marks quality PAUSED and preserves the last sample timestamp. |

## Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Observe polarity with identified magnet orientation; label result relative until calibrated.
