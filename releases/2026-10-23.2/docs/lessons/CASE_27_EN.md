# Case 27 DHT11 temperature/humidity

B5 · GPIO DHT timing

## Learning goal

Explain minimum sample interval, retry counts and sample validity.

## Principle and worked example

DHT11 provides a timed digital temperature and humidity frame. Respect the model-specific minimum reading interval, validate the frame and retain failure counts. A last valid value must be labelled stale when it ages; an old value must not look like a new successful measurement.

## Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified DHT11 temperature/humidity module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

## Source and inspection

Source reference: `27.湿度传感器检测实验.ipynb`. Original source SHA256:

`aef3bab5dd1fc25394c06f0a5c797e2ffb8bbcb55581dd92871c279abb37b672`

adafruit_dht.DHT11(board.D17), interval2s; RuntimeError retried.

- Exception handler references undefined dhtDevice instead of makerobo_dhtDevice; shutdown cleanup missing.

## Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | 17 |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | Not explicitly recorded |

Verify DHT11 identity, supply/logic, pull-up and library timing support on exact Pi/OS.

## PV reference {#pv-reference}

SIM: `TRAIN:SIM:KIT:27:`  HW: `TRAIN:HW:KIT:27:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `TEMP` | float | ro | degC | sample |
| `HUMIDITY` | float | ro | %RH | sample |
| `READ:FAILURES` | integer | ro | count | sample |

## Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 27. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

## Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Valid temperature/humidity samples and transient-retry recovery. |
| invalid | Checksum/timing error, impossible humidity and sample-too-fast requests retain invalid quality. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Reject invalid acquisition settings; no actuator limit test for this input-only lesson. |
| stop | Not an actuator lesson; pausing acquisition marks quality PAUSED and preserves the last sample timestamp. |

## Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Compare with reference under stable conditions using datasheet-based tolerances and observe disconnect recovery.
