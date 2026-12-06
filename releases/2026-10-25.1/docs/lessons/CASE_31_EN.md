# Case 31 MPU6050 acceleration/gyro

B5 · I2C MPU6050

## Learning goal

Include board-to-world axes, library-unit check, bias and range; do not claim integrated position accuracy.

## Principle and worked example

An MPU6050 reports three acceleration and three angular-rate channels plus temperature. Scale factors depend on selected full-scale settings; accelerometer readings include gravity. A stationary board may show about one g in total, but synthetic values do not calibrate axes, bias or orientation. Its default I2C address can conflict with the RTC lesson.

## Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified MPU6050 acceleration/gyro module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

## Source and inspection

Source reference: `31.MPU6050陀螺仪加速度传感器实验.ipynb`. Original source SHA256:

`8637c6e982312f561b4762a90c43a1bc8ab525561ebb7eaa99cca5cbdc9eea55`

mpu6050(0x68), accel/gyro/temp,0.5s; units delegated to dependency.

- Exact library/version and configured full-scale/units not pinned by notebook.

## Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | Not explicitly recorded |
| I2C addresses observed in source | 0x68 |
| ADC channels observed in source | Not explicitly recorded |

Verify address, axis orientation, full-scale configuration and dependency unit conversion; resolve address0x68 conflict with DS1307 before combined use.

## PV reference {#pv-reference}

SIM: `TRAIN:SIM:KIT:31:`  HW: `TRAIN:HW:KIT:31:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `ACCEL:X` | float | ro | m/s^2 | sample |
| `ACCEL:Y` | float | ro | m/s^2 | sample |
| `ACCEL:Z` | float | ro | m/s^2 | sample |
| `GYRO:X` | float | ro | deg/s | sample |
| `GYRO:Y` | float | ro | deg/s | sample |
| `GYRO:Z` | float | ro | deg/s | sample |
| `TEMP` | float | ro | degC | sample |

## Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 31. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

## Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Static gravity vectors and controlled angular-rate traces; explicit units. |
| invalid | Axis swap/sign, saturation, missing sample and bus errors. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Reject invalid acquisition settings; no actuator limit test for this input-only lesson. |
| stop | Not an actuator lesson; pausing acquisition marks quality PAUSED and preserves the last sample timestamp. |

## Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Observe gravity response for labelled orientations and controlled rotation direction; calibrate bias separately.
