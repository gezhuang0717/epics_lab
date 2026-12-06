# Kit case 18: Sound sensor

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

Cross the synthetic sound threshold

## Do one complete experiment

1. Open **Start_Kit_Examples.command** in this release. Select **case 18** in the lesson selector and click **Start simulation**. Wait for connected, fresh **SIM** data.
2. Choose a named example in the example selector. Click **Load example**: this fills the named controls and sends no device request.
3. If this page says the example requires output enable, click **Enable outputs**. Loading an example never enables outputs.
4. Click **Apply example** once. It sends the listed bounded sequence, waits for its observations and displays **PASS** or **FAIL** against model criteria. Watch the values while it runs; the panel may round them, while the automatic checks use the precise tolerances below. If the sequence lists STOP, it sends STOP automatically before finishing. Alternatively, edit one named field and click its adjacent **Apply**; those individual changes are your own experiment.
5. Click **Save selected lesson**, then **Open saved result**. The desktop displays the exact folder path under `outputs/example-18-YYYYMMDD-HHMMSS-microseconds/`. In `report.html`, find this case, its saved readbacks and quality. Cards show the final value and **Recorded range**; after a sequence ends with STOP, a final output ACK can be zero. Use the **Scalar CSV** link (`scalars.csv`) to locate the earlier step values, and `commands.jsonl` in the saved folder for requests. Record the folder path with your notes. A failed save is not a saved result.
6. Click **STOP** and wait for disabled outputs/stop acknowledgement where present; then click **Stop simulation**. Open the saved result again. Opening the HTML report sends no device requests.

The website is a reading guide. Its links do not start the desktop or send controls. Only the localhost simulator is used; no board or wire is required.

## Exact examples and observations


**Output enable: not required by this example.**

### Cross the synthetic sound threshold

| Step | Requests sent by Apply example | Expected software observation |
| --- | --- | --- |
| 1 | Sound event threshold (`THRESHOLD`) → `180`; Sound envelope code (`SIM:INPUT`) → `60` | After approximately 0.5 s: ADC conversion code (`ADC:RAW`) = `60`. Set threshold 180 and low code 60. |
| 2 | Sound envelope code (`SIM:INPUT`) → `220` | After approximately 0.8 s: Accepted event count (`EVENT:COUNT`) ≥ `1`. Hold 220 for at least 0.8 s; synthetic event count grows. |
| 3 | Sound envelope code (`SIM:INPUT`) → `60` | After approximately 0.5 s: ADC conversion code (`ADC:RAW`) = `60`; Accepted event count (`EVENT:COUNT`) ≥ `1`. Return to 60; the event count is retained. |


## Named controls for your next attempt

| Control | Accepted range/options | Unit | Meaning |
| --- | --- | --- | --- |
| Sound envelope code (`SIM:INPUT`) | 0 … 255 | 8-bit code | Synthetic 0..255 converter code, not volts or a calibrated physical quantity. Raw is rounded/clipped; forced digital companion is 1 for any positive fixture, not an analog threshold. |
| ADC reference voltage (`ADC:VREF`) | 0.1 … 5 | V | Calculated voltage = ADC:NORM × VREF; no voltage PV is published and RAW/NORM do not change with VREF. |
| Sound event threshold (`THRESHOLD`) | 0 … 255 | count | RAW must exceed this value; sustained high input adds at most one count per >0.5 s, not an acoustic calibration. |
| Sample interval (`SAMPLE:PERIOD`) | 0.05 … 10 | s | The examples assume 0.2 s sampling; a sample occurs no more often than this interval. |
| Acquisition request (`ACQ:ENABLE`) | Pause (`0`); Acquire (`1`) |  |  |
| Synthetic sample fault (`SIM:FAULT`) | Normal (`normal`); Freeze (`freeze`); Malformed (`malformed`); Disconnect (`disconnect`) |  | Freeze holds samples and eventually ages STALE; malformed invalidates; disconnect also stops outputs. Restoring normal does not re-enable outputs. |

## What the numbers mean

| Readback | Unit | Model/equation | Interpretation | Evidence kind |
| --- | --- | --- | --- | --- |
| ADC conversion code (`ADC:RAW`) | count | round(clamp(SIM:INPUT,0,255)) | Synthetic 8-bit code, not an ADC hardware measurement. | synthetic_sample |
| Normalized conversion (`ADC:NORM`) | 1 | ADC:RAW/255; optional calculated volts=ADC:NORM×ADC:VREF | Derived dimensionless sample; volts are a calculation, not another PV. | synthetic_sample |
| Accepted event count (`EVENT:COUNT`) | count | +1 on accepted inactive→active edge; sound case uses RAW>THRESHOLD with >0.5 s spacing | Synthetic events, not independently observed physical pulses; STOP does not reset this count. | synthetic_sample |
| Sample quality (`QUALITY`) |  | normal → GOOD; freeze with age > stale limit → STALE; malformed → INVALID; disconnect → DISCONNECTED | Synthetic freshness and fault status; does not certify hardware. | synthetic_sample |

## If the expected result does not appear

Check connected/fresh data first. Confirm **Load example** was followed by **Apply example**, and enable outputs only when required. Read the displayed failure; a requested value is different from an ACK. After STOP or restart, output enable must be requested again. Save any failure evidence before changing the experiment. Do not reuse a PASS from another case or run.

The checks above are expected behavior of authored synthetic models. An ACK is a simulated driver acknowledgement; it is not independent physical measurement. This page supplies no verified physical wiring, pin allocation, module identity or WAGO register map. Those require separate verification before connecting actual equipment.

[Return to the learning route](<../../site/more-examples_en.html>) · [Earlier full case reference](<../../site/lesson-18_en.html>) · [Editable route source](<../../docs/content/MORE_EXAMPLES_EN.md>)

B4 · SPI MCP3008

## Learning goal

Distinguish analog envelope/amplitude and event counts from acoustic sound pressure.

## Principle and worked example

A sound teaching module outputs a microphone-derived voltage. Threshold crossings can illustrate event detection. Without calibrated microphone sensitivity, bandwidth and RMS processing, ADC codes cannot be presented as decibels or sound pressure level.

## Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified Sound sensor module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

## Source and inspection

Source reference: `18.声音传感器模块实验.ipynb`. Original source SHA256:

`5f73e49e3591c53be1428411de4fdb2e177cea738af81ec900dea5684d2cfd44`

MCP3008 ch0 to 0..255; source increments count when nonzero and <100; sleeps only for nonzero.

- Count is per sample below threshold, not sound-event edges; zero input has no sleep; comment threshold80 differs from code100.

## Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | Not explicitly recorded |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | 0 |

Verify exact analog module, supply/output swing, ADC reference and shared SPI/chip-select; allocate channels instead of reusing ch0 across simultaneous lessons.

## PV reference 

SIM: `TRAIN:SIM:KIT:18:`  HW: `TRAIN:HW:KIT:18:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `ADC:RAW` | integer | ro | count | sample |
| `ADC:NORM` | float | ro | 1 | sample |
| `ADC:VREF` | float | rw | V | configured parameter 0.1 .. 5 |
| `EVENT:COUNT` | integer | ro | count | sample |
| `THRESHOLD` | float | rw | count | configured parameter 0 .. 255 |

## Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 18. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

## Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | baseline, pulse and sustained signal |
| invalid | Test zero input CPU-rate bound and threshold crossing without multiple event counts. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Reject invalid acquisition settings; no actuator limit test for this input-only lesson. |
| stop | Not an actuator lesson; pausing acquisition marks quality PAUSED and preserves the last sample timestamp. |

## Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Observe response to repeatable sound without claiming calibrated dB.

## Editable physical connection record — draft

The rows below transcribe source observations only. No wire is approved by this table. Complete the destination terminal, physical-pin number, direction, voltage domain, supply/ground, driver stage, bus ownership, reference drawing and reviewer before physical use. Power and ground are deliberately not inferred.

| Observed source | Exact destination | Numbering | Direction / voltage | Verification evidence |
| --- | --- | --- | --- | --- |
| ADC channel 0 | UNVERIFIED — record exact equipment | Source channel only | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |

## Source and update record

Manual ID: `kit-18`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`
