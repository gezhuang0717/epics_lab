# Case 32 DS1307 real-time clock

B5 · I2C DS1307

## Learning goal

Explain UTC/local display, explicit write operation, readback and backup behavior.

## Principle and worked example

A real-time clock retains time using a backup supply. Separate reading time from setting time: RTC:SET:UTC stages a value and RTC:APPLY explicitly applies it. Importing code or reopening a configuration must not set the clock. The 0x68 default address requires a bus allocation if MPU6050 is also present.

## Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified DS1307 real-time clock module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

## Source and inspection

Source reference: `32.DS1307实时时钟模块实验.ipynb`. Original source SHA256:

`91d4d9d15f2145ff45eaf89b2a74e5c5a89a320febae4adc52a3416c82ce56de`

SDL_DS1307 bus1 address0x68; write_now() runs at top level; reads every10s.

- Import unconditionally writes the RTC; mixes local-time write/display and utcnow bookkeeping; private helper methods used.

## Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | Not explicitly recorded |
| I2C addresses observed in source | 0x68 |
| ADC channels observed in source | Not explicitly recorded |

Verify backup cell/module, pull-up voltage and timezone convention; resolve MPU6050 address0x68 conflict.

## PV reference {#pv-reference}

SIM: `TRAIN:SIM:KIT:32:`  HW: `TRAIN:HW:KIT:32:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `RTC:UTC` | string | ro |  | sample |
| `RTC:OFFSET` | float | ro | s | sample |
| `RTC:SET:UTC` | string | rw |  | requested value ASCII ≤39 chars |
| `RTC:APPLY` | enum | wo |  | command 0 .. 1 |
| `RTC:SET:ACK` | string | ro |  | driver ack |

## Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 32. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

## Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Read without writing; explicitly stage/apply a UTC set and verify readback. |
| invalid | Invalid calendar/BCD, clock halt, battery-loss model and timezone offset errors; restart must not set clock. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Use the explicit proposed PV validation bounds; approve physical limits from the exact module before enabling its hardware backend. |
| stop | STOP requests the lesson-specific inactive state; verify acknowledgement deadline in simulation and later observe the physical state. Reconnect/restart requires explicit re-enable. |

## Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Record reference time, rollover, explicit set, drift interval and power-cycle retention.
