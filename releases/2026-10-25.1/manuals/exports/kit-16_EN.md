# Kit case 16: Analog Hall sensor

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

Compare relative Hall bands

## Do one complete experiment

1. Open **Start_Kit_Examples.command** in this release. Select **case 16** in the lesson selector and click **Start simulation**. Wait for connected, fresh **SIM** data.
2. Choose a named example in the example selector. Click **Load example**: this fills the named controls and sends no device request.
3. If this page says the example requires output enable, click **Enable outputs**. Loading an example never enables outputs.
4. Click **Apply example** once. It sends the listed bounded sequence, waits for its observations and displays **PASS** or **FAIL** against model criteria. Watch the values while it runs; the panel may round them, while the automatic checks use the precise tolerances below. If the sequence lists STOP, it sends STOP automatically before finishing. Alternatively, edit one named field and click its adjacent **Apply**; those individual changes are your own experiment.
5. Click **Save selected lesson**, then **Open saved result**. The desktop displays the exact folder path under `outputs/example-16-YYYYMMDD-HHMMSS-microseconds/`. In `report.html`, find this case, its saved readbacks and quality. Cards show the final value and **Recorded range**; after a sequence ends with STOP, a final output ACK can be zero. Use the **Scalar CSV** link (`scalars.csv`) to locate the earlier step values, and `commands.jsonl` in the saved folder for requests. Record the folder path with your notes. A failed save is not a saved result.
6. Click **STOP** and wait for disabled outputs/stop acknowledgement where present; then click **Stop simulation**. Open the saved result again. Opening the HTML report sends no device requests.

The website is a reading guide. Its links do not start the desktop or send controls. Only the localhost simulator is used; no board or wire is required.

## Exact examples and observations


**Output enable: not required by this example.**

### Compare relative Hall bands

| Step | Requests sent by Apply example | Expected software observation |
| --- | --- | --- |
| 1 | Hall neutral-band half-width (`HYSTERESIS`) → `5`; Hall analog code (`SIM:INPUT`) → `128` | After approximately 0.5 s: Relative Hall band (`POLE:RELATIVE`) = `0`. Set a five-code neutral half-width and middle input 128. |
| 2 | Hall analog code (`SIM:INPUT`) → `200` | After approximately 0.5 s: Relative Hall band (`POLE:RELATIVE`) = `1`. Apply 200 for relative band 1. |
| 3 | Hall analog code (`SIM:INPUT`) → `60` | After approximately 0.5 s: Relative Hall band (`POLE:RELATIVE`) = `2`. Apply 60 for relative band 2. |
| 4 | Hall analog code (`SIM:INPUT`) → `128` | After approximately 0.5 s: Relative Hall band (`POLE:RELATIVE`) = `0`. Return to neutral 128. |


## Named controls for your next attempt

| Control | Accepted range/options | Unit | Meaning |
| --- | --- | --- | --- |
| Hall analog code (`SIM:INPUT`) | 0 … 255 | 8-bit code | Synthetic 0..255 converter code, not volts or a calibrated physical quantity. Raw is rounded/clipped; forced digital companion is 1 for any positive fixture, not an analog threshold. |
| ADC reference voltage (`ADC:VREF`) | 0.1 … 5 | V | Calculated voltage = ADC:NORM × VREF; no voltage PV is published and RAW/NORM do not change with VREF. |
| Hall neutral-band half-width (`HYSTERESIS`) | 0 … 127 | count | Model reports 1 above 127.5+width, 2 below 127.5-width, otherwise 0; it has no retained hysteresis state. |
| Sample interval (`SAMPLE:PERIOD`) | 0.05 … 10 | s | The examples assume 0.2 s sampling; a sample occurs no more often than this interval. |
| Acquisition request (`ACQ:ENABLE`) | Pause (`0`); Acquire (`1`) |  |  |
| Synthetic sample fault (`SIM:FAULT`) | Normal (`normal`); Freeze (`freeze`); Malformed (`malformed`); Disconnect (`disconnect`) |  | Freeze holds samples and eventually ages STALE; malformed invalidates; disconnect also stops outputs. Restoring normal does not re-enable outputs. |

## What the numbers mean

| Readback | Unit | Model/equation | Interpretation | Evidence kind |
| --- | --- | --- | --- | --- |
| ADC conversion code (`ADC:RAW`) | count | round(clamp(SIM:INPUT,0,255)) | Synthetic 8-bit code, not an ADC hardware measurement. | synthetic_sample |
| Normalized conversion (`ADC:NORM`) | 1 | ADC:RAW/255; optional calculated volts=ADC:NORM×ADC:VREF | Derived dimensionless sample; volts are a calculation, not another PV. | synthetic_sample |
| Relative Hall band (`POLE:RELATIVE`) |  | raw>127.5+width→1; raw<127.5-width→2; else 0 | Neutral-band teaching code, not calibrated magnetic polarity or field strength. | synthetic_sample |
| Sample quality (`QUALITY`) |  | normal → GOOD; freeze with age > stale limit → STALE; malformed → INVALID; disconnect → DISCONNECTED | Synthetic freshness and fault status; does not certify hardware. | synthetic_sample |

## If the expected result does not appear

Check connected/fresh data first. Confirm **Load example** was followed by **Apply example**, and enable outputs only when required. Read the displayed failure; a requested value is different from an ACK. After STOP or restart, output enable must be requested again. Save any failure evidence before changing the experiment. Do not reuse a PASS from another case or run.

The checks above are expected behavior of authored synthetic models. An ACK is a simulated driver acknowledgement; it is not independent physical measurement. This page supplies no verified physical wiring, pin allocation, module identity or WAGO register map. Those require separate verification before connecting actual equipment.

[Return to the learning route](<../../site/more-examples_en.html>) · [Earlier full case reference](<../../site/lesson-16_en.html>) · [Editable route source](<../../docs/content/MORE_EXAMPLES_EN.md>)

B3 · SPI MCP3008

## Learning goal

Explain midpoint offset, hysteresis and why raw code is not magnetic-field units.

## Principle and worked example

A linear Hall sensor has a baseline output and shifts with magnetic-field polarity and strength. Use a neutral band and hysteresis to avoid threshold chatter. The lesson labels relative pole response; tesla or gauss requires the exact sensitivity, supply dependence and calibration.

## Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified Analog Hall sensor module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

## Source and inspection

Source reference: `16.模拟霍尔传感器实验.ipynb`. Original source SHA256:

`e6075d2aa755c5054864b1ca34bf26dc53dd8046c2b7dbcd92ef2c3c862cdf31`

MCP3008 ch0; scaled 0..255; source neutral test 129..137, <128 or >138 other states.

- Source can leave makerobo_tmp unset at exactly128/138; destroy() undefined; pole comments/labels inconsistent.

## Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | Not explicitly recorded |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | 0 |

Verify exact analog module, supply/output swing, ADC reference and shared SPI/chip-select; allocate channels instead of reusing ch0 across simultaneous lessons.

## PV reference 

SIM: `TRAIN:SIM:KIT:16:`  HW: `TRAIN:HW:KIT:16:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `ADC:RAW` | integer | ro | count | sample |
| `ADC:NORM` | float | ro | 1 | sample |
| `ADC:VREF` | float | rw | V | configured parameter 0.1 .. 5 |
| `POLE:RELATIVE` | enum | ro |  | sample |
| `HYSTERESIS` | float | rw | count | configured parameter 0 .. 127 |

## Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 16. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

## Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | neutral and opposite magnet orientations |
| invalid | Exercise 127,128,129,137,138,139 and hysteresis. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Reject invalid acquisition settings; no actuator limit test for this input-only lesson. |
| stop | Not an actuator lesson; pausing acquisition marks quality PAUSED and preserves the last sample timestamp. |

## Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Observe polarity with identified magnet orientation; label result relative until calibrated.

## Editable physical connection record — draft

The rows below transcribe source observations only. No wire is approved by this table. Complete the destination terminal, physical-pin number, direction, voltage domain, supply/ground, driver stage, bus ownership, reference drawing and reviewer before physical use. Power and ground are deliberately not inferred.

| Observed source | Exact destination | Numbering | Direction / voltage | Verification evidence |
| --- | --- | --- | --- | --- |
| ADC channel 0 | UNVERIFIED — record exact equipment | Source channel only | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |

## Source and update record

Manual ID: `kit-16`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`
