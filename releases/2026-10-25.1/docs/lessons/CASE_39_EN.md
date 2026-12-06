# Case 39 VL53L0X ToF range

B6 · I2C VL53L0X

## Learning goal

Show mm/m units, timing budget and validity rather than constant reliable max range.

## Principle and worked example

A VL53L0X estimates optical time-of-flight distance internally. Publish distance with the sensor range-status and timing budget. Out-of-range or failed measurements must not become valid zero distance. Reflectivity, ambient light, cover glass and exact carrier voltage affect later physical performance.

## Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified VL53L0X ToF range module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

## Source and inspection

Source reference: `39.VL53L0X ToF激光雷达距离传感器实验.ipynb`. Original source SHA256:

`52df51020c182e800edd6f2ee59a5dc8d9da7b2091c67e7ef5ad91ec8ebd8b56`

busio.I2C(board.SCL,board.SDA), library default address not explicit; printsmm every1s.

- No additional defect established in this static pass; this is not a correctness certificate.

## Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | Not explicitly recorded |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | Not explicitly recorded |

Verify module identity, bus voltage, dependency default address, XSHUT/address-change support and optical target constraints.

## PV reference {#pv-reference}

SIM: `TRAIN:SIM:KIT:39:`  HW: `TRAIN:HW:KIT:39:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `DISTANCE` | float | ro | mm | sample |
| `RANGE:STATUS` | enum | ro |  | sample |
| `TIMING:BUDGET` | float | rw | ms | configured parameter 20 .. 200 |

## Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 39. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

## Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Known ranges with explicit timing budget and status. |
| invalid | Out of range, low signal, status errors and bus loss must not retain fresh valid distance. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Reject invalid acquisition settings; no actuator limit test for this input-only lesson. |
| stop | Not an actuator lesson; pausing acquisition marks quality PAUSED and preserves the last sample timestamp. |

## Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Compare suitable targets at measured distances; record ambient/target conditions and status.
