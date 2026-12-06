# Kit case 38: MAX30102 optical pulse teaching sensor

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

Acquire optical demo data with explicit invalid physiology flags

## Do one complete experiment

1. Open **Start_Kit_Examples.command** in this release. Select **case 38** in the lesson selector and click **Start simulation**. Wait for connected **SIM** data with **Synthetic sample fault = Normal**. Fresh **GOOD** data is valid; connected, fault-normal, paused **ACQ:ENABLE=0 / QUALITY=STALE** is also valid for this case's explicit restart example.
2. Choose a named example in the example selector. Click **Load example**: this fills the named controls and sends no device request.
3. If this page says the example requires output enable, click **Enable outputs**. Loading an example never enables outputs.
4. Click **Apply example** once. It sends the listed bounded sequence, waits for its observations and displays **PASS** or **FAIL** against model criteria. Watch the values while it runs; the panel may round them, while the automatic checks use the precise tolerances below. If the sequence lists STOP, it sends STOP automatically before finishing. Alternatively, edit one named field and click its adjacent **Apply**; those individual changes are your own experiment.
5. Click **Save selected lesson**, then **Open saved result**. The desktop displays the exact folder path under `outputs/example-38-YYYYMMDD-HHMMSS-microseconds/`. In `report.html`, find this case, its saved readbacks and quality. Cards show the final value and **Recorded range**; after a sequence ends with STOP, a final output ACK can be zero. Use the **Scalar CSV** link (`scalars.csv`) to locate the earlier step values, and `commands.jsonl` in the saved folder for requests. Record the folder path with your notes. A failed save is not a saved result.
6. Click **STOP** and wait for disabled outputs/stop acknowledgement where present; then click **Stop simulation**. Open the saved result again. Opening the HTML report sends no device requests.

The website is a reading guide. Its links do not start the desktop or send controls. Only the localhost simulator is used; no board or wire is required.

## Exact examples and observations

**Case 38: planned STALE and retry.** A completed optical run stops acquisition, so its last sample eventually becomes **STALE**. With the connection healthy, fault mode **normal**, and acquisition paused, click **Load example → Apply example** again: its first step explicitly pauses, prepares the duration, and restarts acquisition. Output enable is not required. The final **STALE** observation listed below is expected and may be saved as a historical record; it is not a fresh measurement or a failed model check. Restore an actual disconnect or injected fault before retrying.


**Output enable: not required by this example.**

### Acquire optical demo data with explicit invalid physiology flags

| Step | Requests sent by Apply example | Expected software observation |
| --- | --- | --- |
| 1 | Acquisition request (`ACQ:ENABLE`) → `0`; Optical demo acquisition duration (`RUN:DURATION`) → `2`; Acquisition request (`ACQ:ENABLE`) → `1` | After approximately 0.5 s: Acquisition request state (`ACQ:ENABLE`) = `1`; Invalid demo heart-rate constant (`HEART_RATE:DEMO`) = `72`; Invalid demo SpO2 constant (`SPO2:DEMO`) = `98`; Heart-rate validity (`HR:VALID`) = `0`; SpO2 validity (`SPO2:VALID`) = `0`. Pause, prepare a two-second run, then explicitly restart. Generated arrays appear; HR/SpO2 validity remains 0. |
| 2 | Observe without a new request | After approximately 3.5 s: Acquisition request state (`ACQ:ENABLE`) = `0`; Sample quality (`QUALITY`) = `STALE`. Wait past the two-second run and one-second freshness limit; acquisition stops and the last sample ages STALE. |
| 3 | Stop optical acquisition (`ACQ:STOP`) → `1` | After approximately 0.5 s: Acquisition request state (`ACQ:ENABLE`) = `0`; Sample quality (`QUALITY`) = `STALE`. Keep acquisition stopped before saving; retained samples are historical. |


## Named controls for your next attempt

| Control | Accepted range/options | Unit | Meaning |
| --- | --- | --- | --- |
| Unused fixture (this model) (`SIM:INPUT`) | 0 … 255 | unused | This case does not consume SIM:INPUT. Use the named commands or time-based channels below; changing this number has no device-specific effect. |
| Optical demo acquisition duration (`RUN:DURATION`) | 0.1 … 60 | s | Measured from initial acquisition or the latest disabled-to-enabled transition. HR/SpO2 remain invalid demonstration constants. |
| Stop optical acquisition (`ACQ:STOP`) | 0 … 1 |  |  |
| Sample interval (`SAMPLE:PERIOD`) | 0.05 … 10 | s | The examples assume 0.2 s sampling; a sample occurs no more often than this interval. |
| Acquisition request (`ACQ:ENABLE`) | Pause (`0`); Acquire (`1`) |  |  |
| Synthetic sample fault (`SIM:FAULT`) | Normal (`normal`); Freeze (`freeze`); Malformed (`malformed`); Disconnect (`disconnect`) |  | Freeze holds samples and eventually ages STALE; malformed invalidates; disconnect also stops outputs. Restoring normal does not re-enable outputs. |

## What the numbers mean

| Readback | Unit | Model/equation | Interpretation | Evidence kind |
| --- | --- | --- | --- | --- |
| Synthetic red PPG samples (`PPG:RED`) | count | 32 samples: int(50000+1000 sin(t+i/8)) | Generated optical teaching waveform; no human measurement. | synthetic_sample |
| Synthetic infrared PPG samples (`PPG:IR`) | count | 32 samples: int(60000+1500 sin(t+i/8)) | Generated waveform; not raw optical hardware data. | synthetic_sample |
| Invalid demo heart-rate constant (`HEART_RATE:DEMO`) | beat/min | 72; HR:VALID=0 | Demonstration value only; no physiological inference. | synthetic_sample |
| Invalid demo SpO2 constant (`SPO2:DEMO`) | % | 98; SPO2:VALID=0 | Demonstration value only; not medical data. | synthetic_sample |
| Heart-rate validity (`HR:VALID`) |  | Always 0 in this teaching model | Explicitly invalid demonstration output. | synthetic_sample |
| SpO2 validity (`SPO2:VALID`) |  | Always 0 in this teaching model | Explicitly invalid demonstration output. | synthetic_sample |
| Acquisition request state (`ACQ:ENABLE`) |  | 0 pauses; 1 samples; optical run ends at RUN:DURATION | Configured acquisition state, not output permission; paused model later ages STALE. | accepted_configuration |
| Sample quality (`QUALITY`) |  | normal → GOOD; freeze with age > stale limit → STALE; malformed → INVALID; disconnect → DISCONNECTED | Synthetic freshness and fault status; does not certify hardware. | synthetic_sample |

## If the expected result does not appear

Check connection and fault mode first. The planned paused STALE state above is allowed for this case's explicit acquisition restart; do not wait indefinitely for a stopped acquisition to refresh itself. Confirm **Load example** was followed by **Apply example**, and enable outputs only when required. Read the displayed failure; a requested value is different from an ACK. After STOP or restart, output enable must be requested again. Save any failure evidence before changing the experiment. Do not reuse a PASS from another case or run.

The checks above are expected behavior of authored synthetic models. An ACK is a simulated driver acknowledgement; it is not independent physical measurement. This page supplies no verified physical wiring, pin allocation, module identity or WAGO register map. Those require separate verification before connecting actual equipment.

[Return to the learning route](<../../site/more-examples_en.html>) · [Earlier full case reference](<../../site/lesson-38_en.html>) · [Editable route source](<../../docs/content/MORE_EXAMPLES_EN.md>)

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

## PV reference 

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

## Editable physical connection record — draft

The rows below transcribe source observations only. No wire is approved by this table. Complete the destination terminal, physical-pin number, direction, voltage domain, supply/ground, driver stage, bus ownership, reference drawing and reviewer before physical use. Power and ground are deliberately not inferred.

| Observed source | Exact destination | Numbering | Direction / voltage | Verification evidence |
| --- | --- | --- | --- | --- |
| I2C 0x57 | UNVERIFIED — record exact equipment | Source address only | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |

## Source and update record

Manual ID: `kit-38`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`
