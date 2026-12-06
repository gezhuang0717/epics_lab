# Case 9-2 Passive tonal buzzer

B7 · GPIO tone/PWM

## Learning goal

Explain frequency, period and duration; keep music data provenance/licensing separate.

## Principle and worked example

A passive buzzer is driven by a time-varying waveform. Period T = 1 / frequency; 1000 Hz corresponds to 1 ms. A finite tone command needs a duration and cancellable playback. The simulated frequency is a command value, not an acoustic measurement.

## Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified Passive tonal buzzer module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

## Source and inspection

Source reference: `9-2.无源蜂鸣器实验.ipynb`. Original source SHA256:

`cbff434240a59e60ed0c6fc23c40d56702f11ca6f5d0678ffaf8f2d93fec85cd`

GPIO17 TonalBuzzer; source table spans 220..880 Hz and beat duration 0.5 s multiples; song loop begins at index 1.

- Source starts songs at index 1, skipping first note; resource closing and note/beat cardinality need review.

## Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | 17 |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | Not explicitly recorded |

Verify passive transducer, required driver and supported tone range; source frequencies are examples, not device limits.

## PV reference {#pv-reference}

SIM: `TRAIN:SIM:KIT:9-2:`  HW: `TRAIN:HW:KIT:9-2:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `TONE:FREQUENCY` | float | rw | Hz | configured parameter 20 .. 10000 |
| `TONE:DURATION` | float | rw | s | configured parameter 0.05 .. 10 |
| `PLAY` | enum | wo |  | command 0 .. 1 |
| `PLAYING` | enum | ro |  | driver ack |

## Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 9-2. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

## Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Play a generated short tone sequence and pause gaps; keep stop responsive. |
| invalid | Reject unsupported frequency/duration and malformed sequence; compare note/beat lengths. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Use the explicit proposed PV validation bounds; approve physical limits from the exact module before enabling its hardware backend. |
| stop | STOP requests the lesson-specific inactive state; verify acknowledgement deadline in simulation and later observe the physical state. Reconnect/restart requires explicit re-enable. |

## Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Verify a few bounded tones and silence after stop; measure frequency if equipment is available.
