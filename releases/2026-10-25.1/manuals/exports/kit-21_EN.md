# Kit case 21: Smoke / gas module teaching input

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

Trigger and mute the synthetic gas indicator

## Do one complete experiment

1. Open **Start_Kit_Examples.command** in this release. Select **case 21** in the lesson selector and click **Start simulation**. Wait for connected, fresh **SIM** data.
2. Choose a named example in the example selector. Click **Load example**: this fills the named controls and sends no device request.
3. If this page says the example requires output enable, click **Enable outputs**. Loading an example never enables outputs.
4. Click **Apply example** once. It sends the listed bounded sequence, waits for its observations and displays **PASS** or **FAIL** against model criteria. Watch the values while it runs; the panel may round them, while the automatic checks use the precise tolerances below. If the sequence lists STOP, it sends STOP automatically before finishing. Alternatively, edit one named field and click its adjacent **Apply**; those individual changes are your own experiment.
5. Click **Save selected lesson**, then **Open saved result**. The desktop displays the exact folder path under `outputs/example-21-YYYYMMDD-HHMMSS-microseconds/`. In `report.html`, find this case, its saved readbacks and quality. Cards show the final value and **Recorded range**; after a sequence ends with STOP, a final output ACK can be zero. Use the **Scalar CSV** link (`scalars.csv`) to locate the earlier step values, and `commands.jsonl` in the saved folder for requests. Record the folder path with your notes. A failed save is not a saved result.
6. Click **STOP** and wait for disabled outputs/stop acknowledgement where present; then click **Stop simulation**. Open the saved result again. Opening the HTML report sends no device requests.

The website is a reading guide. Its links do not start the desktop or send controls. Only the localhost simulator is used; no board or wire is required.

## Exact examples and observations


**Output enable: required before Apply example.**

### Trigger and mute the synthetic gas indicator

| Step | Requests sent by Apply example | Expected software observation |
| --- | --- | --- |
| 1 | Buzzer mute command (`BUZZER:MUTE`) → `0`; Gas teaching code (`SIM:INPUT`) → `0` | After approximately 0.5 s: Gas teaching digital companion (`GAS:DIGITAL`) = `0`; Buzzer state ACK (`BUZZER:ACK`) = `0`. Unmute and apply zero; gas flag and buzzer are 0. |
| 2 | Gas teaching code (`SIM:INPUT`) → `200` | After approximately 0.5 s: Gas teaching digital companion (`GAS:DIGITAL`) = `1`; Buzzer state ACK (`BUZZER:ACK`) = `1`. Apply 200; forced positive input makes the gas companion and buzzer 1. |
| 3 | Buzzer mute command (`BUZZER:MUTE`) → `1` | After approximately 0.5 s: Gas teaching digital companion (`GAS:DIGITAL`) = `1`; Buzzer state ACK (`BUZZER:ACK`) = `0`. Mute the buzzer while keeping the gas flag active. |
| 4 | Gas teaching code (`SIM:INPUT`) → `0`; Buzzer mute command (`BUZZER:MUTE`) → `0` | After approximately 0.5 s: Buzzer state ACK (`BUZZER:ACK`) = `0`. Return the fixture to zero and unmute. |
| 5 | STOP and disable outputs (`STOP`) → `1` | After approximately 0.5 s: ENABLED (`ENABLED`) = `0`; STOP:ACK (`STOP:ACK`) = `1`. The example sends STOP; confirm outputs are disabled before saving the run. |


## Named controls for your next attempt

| Control | Accepted range/options | Unit | Meaning |
| --- | --- | --- | --- |
| Gas teaching code (`SIM:INPUT`) | 0 … 255 | 8-bit code | Synthetic 0..255 converter code, not volts or a calibrated physical quantity. Raw is rounded/clipped; forced digital companion is 1 for any positive fixture, not an analog threshold. |
| ADC reference voltage (`ADC:VREF`) | 0.1 … 5 | V | Calculated voltage = ADC:NORM × VREF; no voltage PV is published and RAW/NORM do not change with VREF. |
| Buzzer mute command (`BUZZER:MUTE`) | Unmute (`0`); Mute (`1`) |  | Write-only command: the command PV remains 0; check BUZZER:ACK. |
| Sample interval (`SAMPLE:PERIOD`) | 0.05 … 10 | s | The examples assume 0.2 s sampling; a sample occurs no more often than this interval. |
| Acquisition request (`ACQ:ENABLE`) | Pause (`0`); Acquire (`1`) |  |  |
| Synthetic sample fault (`SIM:FAULT`) | Normal (`normal`); Freeze (`freeze`); Malformed (`malformed`); Disconnect (`disconnect`) |  | Freeze holds samples and eventually ages STALE; malformed invalidates; disconnect also stops outputs. Restoring normal does not re-enable outputs. |
| Enable outputs explicitly (`ENABLE`) | 0 … 1 |  |  |
| STOP and disable outputs (`STOP`) | 0 … 1 |  |  |

## What the numbers mean

| Readback | Unit | Model/equation | Interpretation | Evidence kind |
| --- | --- | --- | --- | --- |
| ADC conversion code (`ADC:RAW`) | count | round(clamp(SIM:INPUT,0,255)) | Synthetic 8-bit code, not an ADC hardware measurement. | synthetic_sample |
| Normalized conversion (`ADC:NORM`) | 1 | ADC:RAW/255; optional calculated volts=ADC:NORM×ADC:VREF | Derived dimensionless sample; volts are a calculation, not another PV. | synthetic_sample |
| Gas teaching digital companion (`GAS:DIGITAL`) |  | Forced fixture>0→1; fixture=0→0; debounce where available; PIR suppressed during warmup | Synthetic level with teaching polarity, not independently observed sensor feedback. | synthetic_sample |
| Buzzer state ACK (`BUZZER:ACK`) |  | Enabled AND alarm-band/gas-active AND not muted | Simulated driver acknowledgement only; not audible hardware evidence. | accepted_command |
| Sample quality (`QUALITY`) |  | normal → GOOD; freeze with age > stale limit → STALE; malformed → INVALID; disconnect → DISCONNECTED | Synthetic freshness and fault status; does not certify hardware. | synthetic_sample |

## If the expected result does not appear

Check connected/fresh data first. Confirm **Load example** was followed by **Apply example**, and enable outputs only when required. Read the displayed failure; a requested value is different from an ACK. After STOP or restart, output enable must be requested again. Save any failure evidence before changing the experiment. Do not reuse a PASS from another case or run.

The checks above are expected behavior of authored synthetic models. An ACK is a simulated driver acknowledgement; it is not independent physical measurement. This page supplies no verified physical wiring, pin allocation, module identity or WAGO register map. Those require separate verification before connecting actual equipment.

[Return to the learning route](<../../site/more-examples_en.html>) · [Earlier full case reference](<../../site/lesson-21_en.html>) · [Editable route source](<../../docs/content/MORE_EXAMPLES_EN.md>)

B4 · SPI MCP3008 + GPIO

## Learning goal

Document heater current, raw signal, comparator, warm-up and optional buzzer mute.

## Principle and worked example

A gas teaching module has a resistive element, heater and comparator on some variants. Simulated threshold and mute controls teach alarm presentation. Physical concentration units require exact model, heater supply, warmup, gas species and calibration; no concentration is inferred from a generic ADC code.

## Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified Smoke / gas module teaching input module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

## Source and inspection

Source reference: `21.烟雾传感器检测.ipynb`. Original source SHA256:

`e37d2c6ed16a6446f9c889e660b3f8334a1670526eb0c4f2ed22db1fea5a7623`

DO17, MCP3008 ch0, active-low buzzer18; source0.2s toggles buzzer.

- No additional defect established in this static pass; this is not a correctness certificate.

## Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | 17, 18 |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | 0 |

Verify exact analog module, supply/output swing, ADC reference and shared SPI/chip-select; allocate channels instead of reusing ch0 across simultaneous lessons.

## PV reference 

SIM: `TRAIN:SIM:KIT:21:`  HW: `TRAIN:HW:KIT:21:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `ADC:RAW` | integer | ro | count | sample |
| `ADC:NORM` | float | ro | 1 | sample |
| `ADC:VREF` | float | rw | V | configured parameter 0.1 .. 5 |
| `GAS:DIGITAL` | enum | ro |  | sample |
| `BUZZER:MUTE` | enum | wo |  | command 0 .. 1 |
| `BUZZER:ACK` | enum | ro |  | driver ack |

## Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 21. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

## Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | baseline, threshold excursion and bounded buzzer |
| invalid | Test warm-up/invalid readings, missing sensor and silence on stop. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Use the explicit proposed PV validation bounds; approve physical limits from the exact module before enabling its hardware backend. |
| stop | STOP requests the lesson-specific inactive state; verify acknowledgement deadline in simulation and later observe the physical state. Reconnect/restart requires explicit re-enable. |

## Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Verify module/heater supply and warm-up; observe controlled supplied-test response without claiming concentration or safety certification.

## Editable physical connection record — draft

The rows below transcribe source observations only. No wire is approved by this table. Complete the destination terminal, physical-pin number, direction, voltage domain, supply/ground, driver stage, bus ownership, reference drawing and reviewer before physical use. Power and ground are deliberately not inferred.

| Observed source | Exact destination | Numbering | Direction / voltage | Verification evidence |
| --- | --- | --- | --- | --- |
| BCM 17 | UNVERIFIED — record exact equipment | BCM; physical pin unverified | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |
| BCM 18 | UNVERIFIED — record exact equipment | BCM; physical pin unverified | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |
| ADC channel 0 | UNVERIFIED — record exact equipment | Source channel only | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |

## Source and update record

Manual ID: `kit-21`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`
