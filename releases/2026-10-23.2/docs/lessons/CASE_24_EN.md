# Case 24 Ultrasonic range

B6 · GPIO trigger/echo timing

## Learning goal

Show round-trip timing equation and environmental assumptions; source3m is not a verified range.

## Principle and worked example

For pulse-echo ultrasound, distance = sound speed × echo time / 2. At an assumed 343 m/s, a 1 ms round trip corresponds to 0.1715 m. Missing echo must time out, not become zero distance. Temperature, target geometry, blanking and echo voltage levels need exact-model verification.

## Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified Ultrasonic range module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

## Source and inspection

Source reference: `24.超声波传感器距离检测.ipynb`. Original source SHA256:

`69b4ab680c845bc18a644e6beeceb80931c0257d7af7c53ad6d486073c85e064`

echo17, trigger18, max_distance3m, threshold0.2m, outputcm, interval0.3s.

- No additional defect established in this static pass; this is not a correctness certificate.

## Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | 17, 18 |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | Not explicitly recorded |

Verify exact sensor and echo voltage compatibility/level shifting; timing acquisition belongs on the Pi/device side.

## PV reference {#pv-reference}

SIM: `TRAIN:SIM:KIT:24:`  HW: `TRAIN:HW:KIT:24:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `DISTANCE` | float | ro | m | sample |
| `ECHO:TIME` | float | ro | s | sample |
| `RANGE:MAX` | float | rw | m | configured parameter 0.01 .. 10 |
| `NEAR:THRESHOLD` | float | rw | m | configured parameter 0 .. 10 |

## Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 24. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

## Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Model several distances and near threshold with unit conversion. |
| invalid | No echo, stuck echo, out-of-range and timeout cannot become a valid zero distance. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Reject invalid acquisition settings; no actuator limit test for this input-only lesson. |
| stop | Not an actuator lesson; pausing acquisition marks quality PAUSED and preserves the last sample timestamp. |

## Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Compare several measured target distances within approved usable range, including no target and stop sampling.
