# Case 36 Geared stepper motor

B7 · GPIO four-coil driver

## Learning goal

Explain requested versus physical steps, gear approximation, bounded moves and coil policy.

## Principle and worked example

A stepper driver applies a sequence of coil states. Commanded steps represent issued transitions; they do not prove position when steps can be missed. Angle per command depends on motor steps, drive sequence and gearbox ratio. Every move needs finite length and cancellation, with coil shutdown behavior documented.

## Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified Geared stepper motor module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

## Source and inspection

Source reference: `36.步进电机驱动模块实验.ipynb`. Original source SHA256:

`fa371c96b34aaef80aba6d70a16d2b4def9e61e362efac107baf4b0f3c8d8ec3`

Pins17/18/19/20; source300rpm,32 internal steps*64 reduction=2048 requested output steps; helper blocks in step().

- Infinite repeated moves; no motor cleanup; helper blocks without cancel; direction labels/sign and300rpm need verification.

## Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | 17, 18, 19, 20 |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | Not explicitly recorded |

Verify motor/driver, coil order, gearing and achievable step rate; separately define stop coil-hold/de-energize policy; add limits/home only with actual hardware.

## PV reference {#pv-reference}

SIM: `TRAIN:SIM:KIT:36:`  HW: `TRAIN:HW:KIT:36:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `SPEED:SET` | float | rw | rpm | configured parameter 0 .. 120 |
| `MOVE:STEPS` | integer | rw | step | requested value -10000 .. 10000 |
| `MOVE:START` | enum | wo |  | command 0 .. 1 |
| `STEPS:COMMANDED` | integer | ro | step | inferred step count |
| `BUSY` | enum | ro |  | driver ack |

## Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 36. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

## Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Finite forward/reverse steps with bounded cancellation and logged commanded count. |
| invalid | Zero/negative/overspeed, excessive move length, stop during move and model missed steps; no inferred actual position. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Use the explicit proposed PV validation bounds; approve physical limits from the exact module before enabling its hardware backend. |
| stop | STOP requests the lesson-specific inactive state; verify acknowledgement deadline in simulation and later observe the physical state. Reconnect/restart requires explicit re-enable. |

## Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Observe known finite moves/direction and stop latency; verify gear ratio independently; measured position needs encoder/reference.
