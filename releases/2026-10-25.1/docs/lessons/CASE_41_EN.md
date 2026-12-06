# Case 41 Integrated temperature teaching system

B8 · 1-wire + SPI MCP3008 + GPIO RGB/buzzer

## Learning goal

Show state diagram, threshold transaction, faults versus temperature band, independent buzzer mute and combined wiring.

## Principle and worked example

The integrated lesson combines temperature, joystick selection, colour indication and buzzer state. Define ordered low and high limits and a clear band policy, for example low below L, normal from L to H inclusive, high above H. Invalid or stale temperature must not be classified as a new valid normal reading. Shared pins need a new allocated physical profile.

## Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified Integrated temperature teaching system module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

## Source and inspection

Source reference: `41.综合案例-智能温度测量系统.ipynb`. Original source SHA256:

`c72c5083937f30a9b13bef45aac8134477f817ffc1c9e933475fc11bc700f459`

DS18B20 ID discovery, ADC0/1/2 joystick, RGB17/18/19,buzzer20 active-low; low29C/high31C;source accepts-20..100C.

- Pressed versus pressed makes exit unreachable; threshold branch checks adjust opposite limits inconsistently; invalid1000 sentinel/CRC ignored; blocking beeps delay control; buzzer cleanup absent.

## Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | 17, 18, 19, 20 |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | 0, 1, 2 |

Create dedicated combined pin/bus allocation, explicit sensor ID and supply budget; verify ADC chip-select and 1-wire GPIO against RGB/buzzer.

## PV reference {#pv-reference}

SIM: `TRAIN:SIM:KIT:41:`  HW: `TRAIN:HW:KIT:41:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `TEMP` | float | ro | degC | sample |
| `TEMP:LOW` | float | rw | degC | configured parameter -40 .. 80 |
| `TEMP:HIGH` | float | rw | degC | configured parameter -40 .. 80 |
| `BAND:STATE` | enum | ro |  | sample |
| `JOYSTICK:STATE` | enum | ro |  | sample |
| `RGB:ACK` | float_array | ro | % | driver ack |
| `BUZZER:ACK` | enum | ro |  | driver ack |
| `BUZZER:MUTE` | enum | wo |  | command 0 .. 1 |

## Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 41. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

## Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Temperature below/in/above band; atomic LOW<HIGH edits, joystick changes and responsive mute/stop. |
| invalid | Threshold inversion/equality, invalid/stale temperature, repeated joystick hold, missing devices and stop during beep. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Use the explicit proposed PV validation bounds; approve physical limits from the exact module before enabling its hardware backend. |
| stop | STOP requests the lesson-specific inactive state; verify acknowledgement deadline in simulation and later observe the physical state. Reconnect/restart requires explicit re-enable. |

## Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. First commission each module separately, then combined supply/wiring; observe all bands and fault indication with reference temperature.
