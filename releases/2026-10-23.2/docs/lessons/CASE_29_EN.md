# Case 29 I2C LCD1602

B5 · I2C LCD backpack

## Learning goal

Show row/column limits, character encoding and physical observation field.

## Principle and worked example

An LCD1602 accepts two rows with a limited character repertoire through an I2C backpack. Validate row length and encoding before updating. A transport acknowledgement does not prove the visible display matches the text; address, contrast, backlight supply and controller mapping require inspection.

## Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified I2C LCD1602 module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

## Source and inspection

Source reference: `29.I2C LCD1602液晶显示实验.ipynb`. Original source SHA256:

`953d14dda6118bcccc32b329918301a1dae40e0d8cbc3342a9f85223066eba02`

LCD1602 helper SMBus1, address0x27, backlight1,16-character rows, source scroll0.8s.

- No additional defect established in this static pass; this is not a correctness certificate.

## Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | Not explicitly recorded |
| I2C addresses observed in source | 0x27 |
| ADC channels observed in source | Not explicitly recorded |

Verify backpack chip/address/voltage, pull-up rail, LCD contrast and character ROM; do not assume Chinese glyph support.

## PV reference {#pv-reference}

SIM: `TRAIN:SIM:KIT:29:`  HW: `TRAIN:HW:KIT:29:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `TEXT:ROW1` | string | rw |  | configured parameter ASCII ≤39 chars; row ≤16 |
| `TEXT:ROW2` | string | rw |  | configured parameter ASCII ≤39 chars; row ≤16 |
| `CLEAR` | enum | wo |  | command 0 .. 1 |
| `TEXT:ACK` | string | ro |  | driver ack |
| `SCROLL:PERIOD` | float | rw | s | configured parameter 0.05 .. 10 |

## Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 29. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

## Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Write both rows, clear and scroll deterministic text with defined padding. |
| invalid | Overlength/non-supported characters, NACK and bus recovery; define reject/truncate policy. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Use the explicit proposed PV validation bounds; approve physical limits from the exact module before enabling its hardware backend. |
| stop | STOP requests the lesson-specific inactive state; verify acknowledgement deadline in simulation and later observe the physical state. Reconnect/restart requires explicit re-enable. |

## Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Operator observes text/backlight and clear; I2C ACK is not proof of visible characters.
