# Case 37 PIR motion indicator

B6 · GPIO PIR + RGB outputs

## Learning goal

Explain motion versus occupancy, warm-up and configurable delay.

## Principle and worked example

A PIR module detects changes in thermal radiation over its sensing pattern. Warmup and retrigger timing affect the digital output. A motion indication is not a count of people or a measured temperature; teach warmup quality and accepted-event counting.

## Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified PIR motion indicator module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

## Source and inspection

Source reference: `37.PIR人热释电感应模块实验.ipynb`. Original source SHA256:

`2ceb6200e8dba4cfe1f903dd90fc3202a874325d22e00a3501bf6c6b852175d8`

MotionSensor17, RGB18/19/27; active yellow, inactive blue,loop0.1s.

- No additional defect established in this static pass; this is not a correctness certificate.

## Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | 17, 18, 19, 27 |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | Not explicitly recorded |

Verify PIR supply/logic, warm-up, retrigger and sensitivity; its RGB pins differ from case2.

## PV reference {#pv-reference}

SIM: `TRAIN:SIM:KIT:37:`  HW: `TRAIN:HW:KIT:37:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `MOTION` | enum | ro |  | sample |
| `EVENT:COUNT` | integer | ro | count | sample |
| `WARMUP` | float | rw | s | configured parameter 0 .. 120 |
| `RGB:ACK` | float_array | ro | % | driver ack |

## Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 37. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

## Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Warm-up then motion/no-motion transitions with hold/retrigger model. |
| invalid | Warm-up and retrigger chatter do not become repeated presence counts; simulate stuck output. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Use the explicit proposed PV validation bounds; approve physical limits from the exact module before enabling its hardware backend. |
| stop | STOP requests the lesson-specific inactive state; verify acknowledgement deadline in simulation and later observe the physical state. Reconnect/restart requires explicit re-enable. |

## Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Record warm-up and detection/reset timing for controlled movement; absence is not proof of no person.
