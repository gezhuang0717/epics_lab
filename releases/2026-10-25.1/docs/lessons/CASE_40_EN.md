# Case 40 Two HT16K33 16x8 matrix backpacks

B8 · I2C HT16K33

## Learning goal

Provide editable pixel map and generated patterns, asset manifest and visual acceptance sheet.

## Principle and worked example

The inspected code addresses two HT16K33 16 by 8 matrix backpacks, despite a misleading 16 by 16 title. Define frame dimensions, bit order and device order before conversion. A frame acknowledgement proves accepted data only; LED orientation, brightness and visible pixels require physical observation.

## Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified Two HT16K33 16x8 matrix backpacks module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

## Source and inspection

Source reference: `40.16X16点阵模块显示实验.ipynb`. Original source SHA256:

`e0eb7678497158cb3acad503cfc30a18125d15f2fe444e865c8d9ff443052285`

Two MatrixBackpack16x8; first dependency-default address,second0x71; source refers undefined display;0.5s shifts;local image assets.

- Undefined display variable; notebook prose unrelated; title16x16 versus two16x8 needs assembly verification; external images required.

## Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | Not explicitly recorded |
| I2C addresses observed in source | 0x71 |
| ADC channels observed in source | Not explicitly recorded |

Verify two-board geometry/orientation, both addresses, voltage and current; identify image assets/licence and actual assembled16x16 arrangement.

## PV reference {#pv-reference}

SIM: `TRAIN:SIM:KIT:40:`  HW: `TRAIN:HW:KIT:40:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `FRAME:SET` | byte_array | rw | bit | requested value 32 bytes 0..255 |
| `BRIGHTNESS` | float | rw | % | configured parameter 0 .. 100 |
| `BLINK:RATE` | float | rw | Hz | configured parameter 0 .. 2 |
| `CLEAR` | enum | wo |  | command 0 .. 1 |
| `FRAME:ACK` | string | ro |  | driver ack |

## Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 40. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

## Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Generated test pattern, both halves, controlled shift, brightness and clear. |
| invalid | Wrong frame shape, missing asset, one-board NACK and invalid brightness/blink. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Use the explicit proposed PV validation bounds; approve physical limits from the exact module before enabling its hardware backend. |
| stop | STOP requests the lesson-specific inactive state; verify acknowledgement deadline in simulation and later observe the physical state. Reconnect/restart requires explicit re-enable. |

## Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Observe row/column orientation, both displays, brightness and clear; save physical image as observation.
