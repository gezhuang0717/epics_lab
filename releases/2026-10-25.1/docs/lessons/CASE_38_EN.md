# Case 38 MAX30102 optical pulse teaching sensor

B8 · I2C MAX30102 FIFO

## Learning goal

Explain sample clock/window, two validity flags, raw versus derived outputs and educational scope.

## Principle and worked example

The helper identifies MAX30102 although a source filename says MAX30120. Red and IR FIFO samples are optical teaching waveforms. Any generated heart-rate or oxygen fields are synthetic demonstrations with validity flags held false; they are not physiological measurements. Keep raw waveforms and algorithm assumptions distinct.

## Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified MAX30102 optical pulse teaching sensor module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

## Source and inspection

Source reference: `38.MAX30120脉搏血氧及心率传感器实验.ipynb`. Original source SHA256:

`3aec8647580c706d83720672a6e0c12e8b24375ee2d801490fa758a57d62b4c1`

Title MAX30120 but helper MAX30102 bus1 addr0x57;15s run;100-sample window; hrcalc25Hz assumption, device100Hz/average4 configuration.

- MAX30120/MAX30102 naming mismatch; helper prints SpO2 without using valid_spo2; thread errors and timeout join are not surfaced robustly.

## Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | Not explicitly recorded |
| I2C addresses observed in source | 0x57 |
| ADC channels observed in source | Not explicitly recorded |

Resolve exact chip/model, power/logic and sample-rate/averaging correspondence; LED register limits need model-specific approval.

## PV reference {#pv-reference}

SIM: `TRAIN:SIM:KIT:38:`  HW: `TRAIN:HW:KIT:38:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `PPG:RED` | integer_array | ro | count | sample |
| `PPG:IR` | integer_array | ro | count | sample |
| `HEART_RATE:DEMO` | float | ro | beat/min | sample |
| `SPO2:DEMO` | float | ro | % | sample |
| `HR:VALID` | enum | ro |  | sample |
| `SPO2:VALID` | enum | ro |  | sample |
| `RUN:DURATION` | float | rw | s | configured parameter 0.1 .. 60 |
| `ACQ:STOP` | enum | wo |  | command 0 .. 1 |

## Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 38. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

## Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Use synthetic PPG with known period; preserve raw arrays and validity of each derived teaching metric. |
| invalid | No finger, saturation, short window, invalid algorithm flags, FIFO overflow and thread exception; shutdown must join or report failure. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Reject invalid acquisition settings; no actuator limit test for this input-only lesson. |
| stop | Not an actuator lesson; pausing acquisition marks quality PAUSED and preserves the last sample timestamp. |

## Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Verify identity and raw optical response; compare only educational waveform repeatability; no medical accuracy acceptance.
