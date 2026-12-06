# Case 11 U-slot photoelectric switch

B2 · GPIO digital input + indicator outputs

## Learning goal

Show raw/active/debounced states and event counter; distinguish input stop from indicator off.

## Principle and worked example

A U-slot switch compares transmitted light with a receiver threshold. Blocking the slot changes a digital state. Pulse counting requires a documented minimum pulse width and event-rate limit; the module alone does not establish object speed or position.

## Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified U-slot photoelectric switch module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

## Source and inspection

Source reference: `11.U 型光电传感器实验.ipynb`. Original source SHA256:

`fe3c71e88aa0ffa03519ac70b4e9580bad65fa0274a3b4e6076a79c5ddf8cbef`

Signal GPIO17; red GPIO18, green GPIO27; Button default pull-up must be confirmed.

- Input device is not explicitly closed by source cleanup; indicator-only cleanup requires review.

## Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | 17, 18, 27 |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | Not explicitly recorded |

Verify module signal polarity, pull-up/down, supply and indicator resistors; reserve all three pins.

## PV reference {#pv-reference}

SIM: `TRAIN:SIM:KIT:11:`  HW: `TRAIN:HW:KIT:11:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `BLOCKED:STATE` | enum | ro |  | sample |
| `EVENT:COUNT` | integer | ro | count | sample |
| `DEBOUNCE` | float | rw | s | configured parameter 0 .. 2 |
| `IND:RED:ACK` | float | ro | % | driver ack |
| `IND:GREEN:ACK` | float | ro | % | driver ack |

## Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 11. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

## Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Replay blocked/clear polarity; count debounced events and update indicators. |
| invalid | Inject chatter, narrow pulses and invalid levels; document event versus polling limits. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Use the explicit proposed PV validation bounds; approve physical limits from the exact module before enabling its hardware backend. |
| stop | STOP requests the lesson-specific inactive state; verify acknowledgement deadline in simulation and later observe the physical state. Reconnect/restart requires explicit re-enable. |

## Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Operate the physical input several times; record observed polarity, event count and indicator relation.
