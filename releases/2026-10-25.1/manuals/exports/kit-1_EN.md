# Kit case 1: Dual-colour LED

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

Compare two LED duties

## Do one complete experiment

1. Open **Start_Kit_Examples.command** in this release. Select **case 1** in the lesson selector and click **Start simulation**. Wait for connected, fresh **SIM** data.
2. Choose a named example in the example selector. Click **Load example**: this fills the named controls and sends no device request.
3. If this page says the example requires output enable, click **Enable outputs**. Loading an example never enables outputs.
4. Click **Apply example** once. It sends the listed bounded sequence, waits for its observations and displays **PASS** or **FAIL** against model criteria. Watch the values while it runs; the panel may round them, while the automatic checks use the precise tolerances below. If the sequence lists STOP, it sends STOP automatically before finishing. Alternatively, edit one named field and click its adjacent **Apply**; those individual changes are your own experiment.
5. Click **Save selected lesson**, then **Open saved result**. The desktop displays the exact folder path under `outputs/example-1-YYYYMMDD-HHMMSS-microseconds/`. In `report.html`, find this case, its saved readbacks and quality. Cards show the final value and **Recorded range**; after a sequence ends with STOP, a final output ACK can be zero. Use the **Scalar CSV** link (`scalars.csv`) to locate the earlier step values, and `commands.jsonl` in the saved folder for requests. Record the folder path with your notes. A failed save is not a saved result.
6. Click **STOP** and wait for disabled outputs/stop acknowledgement where present; then click **Stop simulation**. Open the saved result again. Opening the HTML report sends no device requests.

The website is a reading guide. Its links do not start the desktop or send controls. Only the localhost simulator is used; no board or wire is required.

## Exact examples and observations


**Output enable: required before Apply example.**

### Compare two LED duties

| Step | Requests sent by Apply example | Expected software observation |
| --- | --- | --- |
| 1 | Red duty (`RED:SET`) → `25`; Green duty (`GREEN:SET`) → `75` | After approximately 0.5 s: Red accepted duty (`RED:ACK`) = `25`; Green accepted duty (`GREEN:ACK`) = `75`. Request red 25% and green 75%; inspect both ACKs. |
| 2 | Red duty (`RED:SET`) → `75`; Green duty (`GREEN:SET`) → `25` | After approximately 0.5 s: Red accepted duty (`RED:ACK`) = `75`; Green accepted duty (`GREEN:ACK`) = `25`. Swap red/green duties and observe the ACKs change. |
| 3 | STOP and disable outputs (`STOP`) → `1` | After approximately 0.5 s: Output permission ACK (`ENABLED`) = `0`; STOP:ACK (`STOP:ACK`) = `1`. The example sends STOP; confirm outputs are disabled before saving the run. |


## Named controls for your next attempt

| Control | Accepted range/options | Unit | Meaning |
| --- | --- | --- | --- |
| Unused fixture (this model) (`SIM:INPUT`) | 0 … 255 | unused | This case does not consume SIM:INPUT. Use the named commands or time-based channels below; changing this number has no device-specific effect. |
| Red duty (`RED:SET`) | 0 … 100 | % |  |
| Green duty (`GREEN:SET`) | 0 … 100 | % |  |
| PWM frequency setting (`PWM:FREQUENCY`) | 1 … 20000 | Hz | Accepted configuration; this scalar model does not synthesize a PWM waveform. |
| Sample interval (`SAMPLE:PERIOD`) | 0.05 … 10 | s | The examples assume 0.2 s sampling; a sample occurs no more often than this interval. |
| Acquisition request (`ACQ:ENABLE`) | Pause (`0`); Acquire (`1`) |  |  |
| Synthetic sample fault (`SIM:FAULT`) | Normal (`normal`); Freeze (`freeze`); Malformed (`malformed`); Disconnect (`disconnect`) |  | Freeze holds samples and eventually ages STALE; malformed invalidates; disconnect also stops outputs. Restoring normal does not re-enable outputs. |
| Enable outputs explicitly (`ENABLE`) | 0 … 1 |  |  |
| STOP and disable outputs (`STOP`) | 0 … 1 |  |  |

## What the numbers mean

| Readback | Unit | Model/equation | Interpretation | Evidence kind |
| --- | --- | --- | --- | --- |
| Red accepted duty (`RED:ACK`) | % | RED:ACK=latest accepted RED:SET after sampling/delay | Simulated driver acknowledgement; no measured brightness. | accepted_command |
| Green accepted duty (`GREEN:ACK`) | % | GREEN:ACK=latest accepted GREEN:SET after sampling/delay | Simulated driver acknowledgement; no measured brightness. | accepted_command |
| Output permission ACK (`ENABLED`) |  | Explicit ENABLE → 1; STOP → 0 | Accepted simulator permission, not observed electrical energization. | accepted_command |
| Sample quality (`QUALITY`) |  | normal → GOOD; freeze with age > stale limit → STALE; malformed → INVALID; disconnect → DISCONNECTED | Synthetic freshness and fault status; does not certify hardware. | synthetic_sample |

## If the expected result does not appear

Check connected/fresh data first. Confirm **Load example** was followed by **Apply example**, and enable outputs only when required. Read the displayed failure; a requested value is different from an ACK. After STOP or restart, output enable must be requested again. Save any failure evidence before changing the experiment. Do not reuse a PASS from another case or run.

The checks above are expected behavior of authored synthetic models. An ACK is a simulated driver acknowledgement; it is not independent physical measurement. This page supplies no verified physical wiring, pin allocation, module identity or WAGO register map. Those require separate verification before connecting actual equipment.

[Return to the learning route](<../../site/more-examples_en.html>) · [Earlier full case reference](<../../site/lesson-1_en.html>) · [Editable route source](<../../docs/content/MORE_EXAMPLES_EN.md>)

B1 · GPIO PWM

## Learning goal

Explain packed RGB bytes versus percent duty, polarity, resistor selection and requested/acknowledged/observed state.

## Principle and worked example

A two-colour LED has two emitting junctions. PWM duty is the fraction of each period spent on: duty percent = 100 × on time / period. A source byte b maps to 100 × b / 255 percent. For b = 128 this is about 50.2 percent. The simulator acknowledges requested duty; brightness, current and polarity require physical measurements.

## Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified Dual-colour LED module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

## Source and inspection

Source reference: `1.双色LED实验.ipynb`. Original source SHA256:

`844f481caa857ae5865b31cd0279bcf9c08735aeca7c0f4de0f78505ece0aea5`

GPIO17 red, GPIO18 green; source PWM 2000 Hz, 0..255 packed colour mapped to 0..1 duty; changes every 0.5 s.

- No additional defect established in this static pass; this is not a correctness certificate.

## Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | 17, 18 |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | Not explicitly recorded |

Verify common-anode/cathode, series resistors, polarity and logic current; treat pins as one lesson profile.

## PV reference 

SIM: `TRAIN:SIM:KIT:1:`  HW: `TRAIN:HW:KIT:1:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `RED:SET` | float | rw | % | requested value 0 .. 100 |
| `RED:ACK` | float | ro | % | driver ack |
| `GREEN:SET` | float | rw | % | requested value 0 .. 100 |
| `GREEN:ACK` | float | ro | % | driver ack |
| `PWM:FREQUENCY` | float | rw | Hz | configured parameter 1 .. 20000 |

## Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 1. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

## Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Set red/green independently and replay the four source colours; ACK follows the accepted request. |
| invalid | Reject negative, >100%, NaN and nonpositive frequency; no implicit output at startup. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Use the explicit proposed PV validation bounds; approve physical limits from the exact module before enabling its hardware backend. |
| stop | STOP requests the lesson-specific inactive state; verify acknowledgement deadline in simulation and later observe the physical state. Reconnect/restart requires explicit re-enable. |

## Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Observe each colour, off and several duty levels; record verified pin table and measured PWM where available.

## Editable physical connection record — draft

The rows below transcribe source observations only. No wire is approved by this table. Complete the destination terminal, physical-pin number, direction, voltage domain, supply/ground, driver stage, bus ownership, reference drawing and reviewer before physical use. Power and ground are deliberately not inferred.

| Observed source | Exact destination | Numbering | Direction / voltage | Verification evidence |
| --- | --- | --- | --- | --- |
| BCM 17 | UNVERIFIED — record exact equipment | BCM; physical pin unverified | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |
| BCM 18 | UNVERIFIED — record exact equipment | BCM; physical pin unverified | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |

## Source and update record

Manual ID: `kit-1`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`
