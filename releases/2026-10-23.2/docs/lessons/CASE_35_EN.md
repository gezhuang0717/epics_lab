# Case 35 DC motor / fan

B7 · GPIO motor-driver inputs

## Learning goal

Show power/logic separation, reversal interlock, output ramp and absent speed measurement.

## Principle and worked example

A DC motor or fan needs a rated driver and separate power budget where required. Duty request and a direction command are not measured shaft speed. Use a finite ramp and explicit stop; inspect driver truth table, coast/brake behavior and inductive protection before physical operation.

## Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified DC motor / fan module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

## Source and inspection

Source reference: `35.直流电机风扇模块实验.ipynb`. Original source SHA256:

`6bcdb927ff698a45f8435856886a69e1a15c218ff4421ef080e4e40201497dd7`

Motor forward17/backward18/enable19; forward/STOP/reverse/STOP each5s.

- No additional defect established in this static pass; this is not a correctness certificate.

## Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | 17, 18, 19 |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | Not explicitly recorded |

Verify driver topology, motor/supply rating, common ground, protection, enable polarity and reversal behavior; GPIO cannot drive the motor directly.

## PV reference {#pv-reference}

SIM: `TRAIN:SIM:KIT:35:`  HW: `TRAIN:HW:KIT:35:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `SPEED:SET` | float | rw | % | requested value -100 .. 100 |
| `SPEED:ACK` | float | ro | % | driver ack |
| `DIRECTION` | enum | ro |  | driver ack |
| `RAMP:TIME` | float | rw | s | configured parameter 0.05 .. 60 |

## Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 35. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

## Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Bounded ramp, stop and reversal with explicit dead time. |
| invalid | Reject speed beyond bounds, conflicting direction and re-enable on reconnect; stalled-rotor model is explicit. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Use the explicit proposed PV validation bounds; approve physical limits from the exact module before enabling its hardware backend. |
| stop | STOP requests the lesson-specific inactive state; verify acknowledgement deadline in simulation and later observe the physical state. Reconnect/restart requires explicit re-enable. |

## Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Observe rotation direction and stop; measure supply/current as approved; RPM requires added tachometer rather than command echo.
