# Kit case 17: Analog temperature / thermistor

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

Calculate temperature and reject an endpoint

## Do one complete experiment

1. Open **Start_Kit_Examples.command** in this release. Select **case 17** in the lesson selector and click **Start simulation**. Wait for connected, fresh **SIM** data.
2. Choose a named example in the example selector. Click **Load example**: this fills the named controls and sends no device request.
3. If this page says the example requires output enable, click **Enable outputs**. Loading an example never enables outputs.
4. Click **Apply example** once. It sends the listed bounded sequence, waits for its observations and displays **PASS** or **FAIL** against model criteria. Watch the values while it runs; the panel may round them, while the automatic checks use the precise tolerances below. If the sequence lists STOP, it sends STOP automatically before finishing. Alternatively, edit one named field and click its adjacent **Apply**; those individual changes are your own experiment.
5. Click **Save selected lesson**, then **Open saved result**. The desktop displays the exact folder path under `outputs/example-17-YYYYMMDD-HHMMSS-microseconds/`. In `report.html`, find this case, its saved readbacks and quality. Cards show the final value and **Recorded range**; after a sequence ends with STOP, a final output ACK can be zero. Use the **Scalar CSV** link (`scalars.csv`) to locate the earlier step values, and `commands.jsonl` in the saved folder for requests. Record the folder path with your notes. A failed save is not a saved result.
6. Click **STOP** and wait for disabled outputs/stop acknowledgement where present; then click **Stop simulation**. Open the saved result again. Opening the HTML report sends no device requests.

The website is a reading guide. Its links do not start the desktop or send controls. Only the localhost simulator is used; no board or wire is required.

## Exact examples and observations


**Output enable: not required by this example.**

### Calculate temperature and reject an endpoint

| Step | Requests sent by Apply example | Expected software observation |
| --- | --- | --- |
| 1 | Thermistor beta (`THERMISTOR:BETA`) → `3950`; Thermistor reference temperature (`THERMISTOR:T0`) → `25`; Thermistor divider code (`SIM:INPUT`) → `128` | After approximately 0.5 s: Synthetic temperature (`TEMP`) ≈ `25` ± 0.2; Sample quality (`QUALITY`) = `GOOD`. Apply midpoint 128 with beta 3950 K and reference 25 C; the result is near 25 C. |
| 2 | Thermistor divider code (`SIM:INPUT`) → `0` | After approximately 0.5 s: Sample quality (`QUALITY`) = `INVALID`. Apply endpoint 0; temperature conversion is invalid. |
| 3 | Thermistor divider code (`SIM:INPUT`) → `128` | After approximately 0.5 s: Sample quality (`QUALITY`) = `GOOD`. Restore 128 to recover a valid derived temperature. |


## Named controls for your next attempt

| Control | Accepted range/options | Unit | Meaning |
| --- | --- | --- | --- |
| Thermistor divider code (`SIM:INPUT`) | 0 … 255 | 8-bit code | Synthetic 0..255 converter code, not volts or a calibrated physical quantity. Raw is rounded/clipped; forced digital companion is 1 for any positive fixture, not an analog threshold. Codes 0 and 255 are invalid thermistor endpoints; use 1..254 for temperature. |
| ADC reference voltage (`ADC:VREF`) | 0.1 … 5 | V | Calculated voltage = ADC:NORM × VREF; no voltage PV is published and RAW/NORM do not change with VREF. |
| Thermistor beta (`THERMISTOR:BETA`) | 100 … 10000 | K |  |
| Nominal thermistor resistance (`THERMISTOR:R0`) | 1 … 1000000 | ohm | Accepted reference setting; it cancels from the model's divider-ratio formula. |
| Thermistor reference temperature (`THERMISTOR:T0`) | -100 … 200 | degC |  |
| Sample interval (`SAMPLE:PERIOD`) | 0.05 … 10 | s | The examples assume 0.2 s sampling; a sample occurs no more often than this interval. |
| Acquisition request (`ACQ:ENABLE`) | Pause (`0`); Acquire (`1`) |  |  |
| Synthetic sample fault (`SIM:FAULT`) | Normal (`normal`); Freeze (`freeze`); Malformed (`malformed`); Disconnect (`disconnect`) |  | Freeze holds samples and eventually ages STALE; malformed invalidates; disconnect also stops outputs. Restoring normal does not re-enable outputs. |

## What the numbers mean

| Readback | Unit | Model/equation | Interpretation | Evidence kind |
| --- | --- | --- | --- | --- |
| ADC conversion code (`ADC:RAW`) | count | round(clamp(SIM:INPUT,0,255)) | Synthetic 8-bit code, not an ADC hardware measurement. | synthetic_sample |
| Normalized conversion (`ADC:NORM`) | 1 | ADC:RAW/255; optional calculated volts=ADC:NORM×ADC:VREF | Derived dimensionless sample; volts are a calculation, not another PV. | synthetic_sample |
| Synthetic temperature (`TEMP`) | degC | n=RAW/255; TEMP=1/[1/(T0+273.15)+ln(n/(1-n))/BETA]-273.15; RAW0/255 invalid | Synthetic sample or model-derived thermistor temperature, not a calibrated probe reading. | synthetic_sample |
| Thermistor digital companion (`THERMISTOR:DIGITAL`) |  | Forced fixture>0→1; fixture=0→0; debounce where available; PIR suppressed during warmup | Synthetic level with teaching polarity, not independently observed sensor feedback. | synthetic_sample |
| Sample quality (`QUALITY`) |  | normal → GOOD; freeze with age > stale limit → STALE; malformed → INVALID; disconnect → DISCONNECTED | Synthetic freshness and fault status; does not certify hardware. | synthetic_sample |

## If the expected result does not appear

Check connected/fresh data first. Confirm **Load example** was followed by **Apply example**, and enable outputs only when required. Read the displayed failure; a requested value is different from an ACK. After STOP or restart, output enable must be requested again. Save any failure evidence before changing the experiment. Do not reuse a PASS from another case or run.

The checks above are expected behavior of authored synthetic models. An ACK is a simulated driver acknowledgement; it is not independent physical measurement. This page supplies no verified physical wiring, pin allocation, module identity or WAGO register map. Those require separate verification before connecting actual equipment.

[Return to the learning route](<../../site/more-examples_en.html>) · [Earlier full case reference](<../../site/lesson-17_en.html>) · [Editable route source](<../../docs/content/MORE_EXAMPLES_EN.md>)

B3 · SPI MCP3008 + GPIO

## Learning goal

Show divider orientation, equation, constants and uncertainty; comparator is separate.

## Principle and worked example

A thermistor divider converts resistance to voltage. For a verified divider topology, the beta model is 1/T = 1/T0 + ln(R/R0)/B, where temperatures are kelvin. End codes causing zero or infinite resistance must be invalid. R0, T0, B, divider orientation and self-heating must be known before reporting physical degrees Celsius.

## Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified Analog temperature / thermistor module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

## Source and inspection

Source reference: `17.模拟温度传感器实验.ipynb`. Original source SHA256:

`32980aca4ac0e8014260a337f2eae5ba3b0f5ca4f73e4acdc06c0a9b543e05a9`

MCP3008 ch0 + DO17; source assumes 3.3 V, 10 kohm, beta3950, reference25 C; 0.2 s.

- ADC endpoints cause division/log singularities; source constants and divider orientation need physical verification.

## Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | 17 |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | 0 |

Verify exact analog module, supply/output swing, ADC reference and shared SPI/chip-select; allocate channels instead of reusing ch0 across simultaneous lessons.

## PV reference 

SIM: `TRAIN:SIM:KIT:17:`  HW: `TRAIN:HW:KIT:17:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `ADC:RAW` | integer | ro | count | sample |
| `ADC:NORM` | float | ro | 1 | sample |
| `ADC:VREF` | float | rw | V | configured parameter 0.1 .. 5 |
| `THERMISTOR:DIGITAL` | enum | ro |  | sample |
| `TEMP` | float | ro | degC | sample |
| `THERMISTOR:BETA` | float | rw | K | configured parameter 100 .. 10000 |
| `THERMISTOR:R0` | float | rw | ohm | configured parameter 1 .. 1000000 |
| `THERMISTOR:T0` | float | rw | degC | configured parameter -100 .. 200 |

## Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 17. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

## Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | known divider resistances produce temperatures |
| invalid | Test ADC0/1 before logarithm/division, invalid beta and missing calibration. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Reject invalid acquisition settings; no actuator limit test for this input-only lesson. |
| stop | Not an actuator lesson; pausing acquisition marks quality PAUSED and preserves the last sample timestamp. |

## Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Compare against a reference thermometer at several steady conditions with approved tolerances.

## Editable physical connection record — draft

The rows below transcribe source observations only. No wire is approved by this table. Complete the destination terminal, physical-pin number, direction, voltage domain, supply/ground, driver stage, bus ownership, reference drawing and reviewer before physical use. Power and ground are deliberately not inferred.

| Observed source | Exact destination | Numbering | Direction / voltage | Verification evidence |
| --- | --- | --- | --- | --- |
| BCM 17 | UNVERIFIED — record exact equipment | BCM; physical pin unverified | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |
| ADC channel 0 | UNVERIFIED — record exact equipment | Source channel only | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |

## Source and update record

Manual ID: `kit-17`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`
