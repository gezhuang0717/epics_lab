# Case 34 UART RFID reader

B6 · UART 2400 8N1 + GPIO enable

## Learning goal

Show RX/TX signal direction, enable polarity, framing and identity privacy handling.

## Principle and worked example

The supplied RFID example uses UART 2400 baud, eight data bits, no parity and one stop bit, with a 12-byte frame. Serial reads can split or combine frames; a bounded parser must resynchronize and validate before incrementing a read count. Card identifiers are data, not authentication evidence.

## Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified UART RFID reader module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

## Source and inspection

Source reference: `34.RFID 射频卡模块实验.ipynb`. Original source SHA256:

`10c7e6167bf9c7562f1b0561beb6a4ed22bf3ee4a59fb0e0547a4ed9e8d4768e`

/dev/ttyAMA0,2400baud8N1,timeout1s; ENABLE17 active low;12-byte frame LF +10 chars+CR.

- except Exception does not bind e but prints e; no reliable finally cleanup; short serial reads assumed complete.

## Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | 17 |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | Not explicitly recorded |

Verify actual reader model/protocol and TTL versus RS232 levels; confirm Pi4 UART mapping and console ownership, not Pi5 comment alone.

## PV reference {#pv-reference}

SIM: `TRAIN:SIM:KIT:34:`  HW: `TRAIN:HW:KIT:34:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `CARD:ID` | string | ro |  | sample |
| `FRAME:VALID` | enum | ro |  | sample |
| `READ:COUNT` | integer | ro | count | sample |
| `READER:ENABLE` | enum | wo |  | command 0 .. 1 |
| `READER:ENABLE:ACK` | enum | ro |  | driver ack |

## Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 34. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

## Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Stream valid card frames across arbitrary byte boundaries and handle repeat policy. |
| invalid | Partial/concatenated/non-ASCII/incorrect delimiters and serial timeout must not accept false IDs. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Use the explicit proposed PV validation bounds; approve physical limits from the exact module before enabling its hardware backend. |
| stop | STOP requests the lesson-specific inactive state; verify acknowledgement deadline in simulation and later observe the physical state. Reconnect/restart requires explicit re-enable. |

## Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Read known purchased tags, record IDs/protocol, test disable and physical serial disconnect/reconnect.
