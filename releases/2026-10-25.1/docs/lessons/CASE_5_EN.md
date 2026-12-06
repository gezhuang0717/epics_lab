# Case 5 Laser module output

B7 · GPIO digital output

## Learning goal

Clarify that this source drives an emitter and supplies no measured distance or beam-presence readback.

## Principle and worked example

This lesson represents a bounded digital output for a laser module. The on-duration limit is a software teaching parameter. It does not establish emitted optical power, laser class or a physical interlock. Start with simulated state transitions; use the exact module documentation before proposing a physical procedure.

## Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified Laser module output module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

## Source and inspection

Source reference: `5.激光传感器实验.ipynb`. Original source SHA256:

`b859ce97226e97e42eea2f3d1a44b31d5a07b40f3fd6384db20ce60f5b67b5cf`

Source calls LED(17), setup off, 0.5 s on/off; filename calls it a sensor.

- Sensor title conflicts with output-only implementation; exact module identity pending.

## Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | 17 |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | Not explicitly recorded |

Identify exact emitter module, rating, polarity and driver; verify a contained demonstration arrangement before enabling.

## PV reference {#pv-reference}

SIM: `TRAIN:SIM:KIT:5:`  HW: `TRAIN:HW:KIT:5:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `STATE:SET` | enum | wo |  | command 0 .. 1 |
| `STATE:ACK` | enum | ro |  | driver ack |
| `ON:MAX_DURATION` | float | rw | s | configured parameter 0.05 .. 10 |

## Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 5. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

## Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Bound a requested pulse by maximum on duration and return inactive. |
| invalid | Reject overlong pulse, invalid duration and unarmed activation. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Use the explicit proposed PV validation bounds; approve physical limits from the exact module before enabling its hardware backend. |
| stop | STOP requests the lesson-specific inactive state; verify acknowledgement deadline in simulation and later observe the physical state. Reconnect/restart requires explicit re-enable. |

## Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. After identity and setup checks, observe off/on/off and loss/stop behavior with a suitable target arrangement.
