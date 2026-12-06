# Case 1 Dual-colour LED

B1 · GPIO PWM

## Learning goal

Explain packed RGB bytes versus percent duty, polarity, resistor selection and requested/acknowledged/observed state.

## Principle and worked example

A two-colour LED has two emitting junctions. PWM duty is the fraction of each period spent on: duty percent = 100 × on time / period. A source byte b maps to 100 × b / 255 percent. For b = 128 this is about 50.2 percent. The simulator acknowledges requested duty; brightness, current and polarity require physical measurements.

## Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified Dual-colour LED module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

## Source and inspection

Source reference: `1.双色LED实验.ipynb`. Original source SHA256:

`844f481caa857ae5865b31cd0279bcf9c08735aeca7c0f4de0f78505ece0aea5`

GPIO17 red, GPIO18 green; source PWM 2000 Hz, 0..255 packed colour mapped to 0..1 duty; changes every 0.5 s.

- No additional defect established in this static pass; this is not a correctness certificate.

## Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | 17, 18 |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | Not explicitly recorded |

Verify common-anode/cathode, series resistors, polarity and logic current; treat pins as one lesson profile.

## PV reference {#pv-reference}

SIM: `TRAIN:SIM:KIT:1:`  HW: `TRAIN:HW:KIT:1:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `RED:SET` | float | rw | % | requested value 0 .. 100 |
| `RED:ACK` | float | ro | % | driver ack |
| `GREEN:SET` | float | rw | % | requested value 0 .. 100 |
| `GREEN:ACK` | float | ro | % | driver ack |
| `PWM:FREQUENCY` | float | rw | Hz | configured parameter 1 .. 20000 |

## Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 1. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

## Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Set red/green independently and replay the four source colours; ACK follows the accepted request. |
| invalid | Reject negative, >100%, NaN and nonpositive frequency; no implicit output at startup. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Use the explicit proposed PV validation bounds; approve physical limits from the exact module before enabling its hardware backend. |
| stop | STOP requests the lesson-specific inactive state; verify acknowledgement deadline in simulation and later observe the physical state. Reconnect/restart requires explicit re-enable. |

## Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Observe each colour, off and several duty levels; record verified pin table and measured PWM where available.
