# Kit case 26: Rotary encoder

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

Accumulate reverse steps, hold and reset

## Do one complete experiment

1. Open **Start_Kit_Examples.command** in this release. Select **case 26** in the lesson selector and click **Start simulation**. Wait for connected, fresh **SIM** data.
2. Choose a named example in the example selector. Click **Load example**: this fills the named controls and sends no device request.
3. If this page says the example requires output enable, click **Enable outputs**. Loading an example never enables outputs.
4. Click **Apply example** once. It sends the listed bounded sequence, waits for its observations and displays **PASS** or **FAIL** against model criteria. Watch the values while it runs; the panel may round them, while the automatic checks use the precise tolerances below. If the sequence lists STOP, it sends STOP automatically before finishing. Alternatively, edit one named field and click its adjacent **Apply**; those individual changes are your own experiment.
5. Click **Save selected lesson**, then **Open saved result**. The desktop displays the exact folder path under `outputs/example-26-YYYYMMDD-HHMMSS-microseconds/`. In `report.html`, find this case, its saved readbacks and quality. Cards show the final value and **Recorded range**; after a sequence ends with STOP, a final output ACK can be zero. Use the **Scalar CSV** link (`scalars.csv`) to locate the earlier step values, and `commands.jsonl` in the saved folder for requests. Record the folder path with your notes. A failed save is not a saved result.
6. Click **STOP** and wait for disabled outputs/stop acknowledgement where present; then click **Stop simulation**. Open the saved result again. Opening the HTML report sends no device requests.

The website is a reading guide. Its links do not start the desktop or send controls. Only the localhost simulator is used; no board or wire is required.

## Exact examples and observations


**Output enable: not required by this example.**

### Accumulate reverse steps, hold and reset

| Step | Requests sent by Apply example | Expected software observation |
| --- | --- | --- |
| 1 | Encoder increment per successful sample (`SIM:INPUT`) → `0`; Reset encoder count (`COUNT:RESET`) → `1` | After approximately 0.5 s: Synthetic encoder position count (`COUNT`) = `0`. Hold the fixture at 0 and reset the counter. |
| 2 | Encoder increment per successful sample (`SIM:INPUT`) → `-2` | After approximately 0.5 s: Synthetic encoder position count (`COUNT`) ≤ `-2`; Model direction code (`DIRECTION`) = `0`. Apply -2 per successful sample; the count becomes negative and direction 0. |
| 3 | Encoder increment per successful sample (`SIM:INPUT`) → `0` | After approximately 0.5 s: Synthetic encoder position count (`COUNT`) ≤ `-2`. Hold at 0; count remains negative. This is a per-sample increment, not an absolute angle. |
| 4 | Reset encoder count (`COUNT:RESET`) → `1` | After approximately 0.5 s: Synthetic encoder position count (`COUNT`) = `0`. With fixture 0, reset to an exact zero. |


## Named controls for your next attempt

| Control | Accepted range/options | Unit | Meaning |
| --- | --- | --- | --- |
| Encoder increment per successful sample (`SIM:INPUT`) | -10 … 10 | count/sample | int(input) is added on every successful sample while held. This is not an absolute angle or a one-click pulse; set 0 to hold. Direction is 1 for input>=0, otherwise 0. BUTTON is not modeled. |
| Reset encoder count (`COUNT:RESET`) | 0 … 1 |  | Set increment fixture to 0 before reset, or the next sample immediately adds another increment. |
| Sample interval (`SAMPLE:PERIOD`) | 0.05 … 10 | s | The examples assume 0.2 s sampling; a sample occurs no more often than this interval. |
| Acquisition request (`ACQ:ENABLE`) | Pause (`0`); Acquire (`1`) |  |  |
| Synthetic sample fault (`SIM:FAULT`) | Normal (`normal`); Freeze (`freeze`); Malformed (`malformed`); Disconnect (`disconnect`) |  | Freeze holds samples and eventually ages STALE; malformed invalidates; disconnect also stops outputs. Restoring normal does not re-enable outputs. |

## What the numbers mean

| Readback | Unit | Model/equation | Interpretation | Evidence kind |
| --- | --- | --- | --- | --- |
| Synthetic encoder position count (`COUNT`) | count | +int(input) each successful sample; COUNT:RESET sets 0 before next sample | Accumulated fixture increments; not physical shaft feedback. | synthetic_sample |
| Model direction code (`DIRECTION`) |  | Joystick: centre=0/high=1/low=2; encoder: input>=0→1; fan: ACK>=0→1 | Case-specific synthetic state; zero-speed fan and held encoder report 1. | synthetic_sample |
| Encoder button (not modeled) (`BUTTON`) |  | Remains initial 0 | Placeholder; SIM:PRESS does not update this field. | synthetic_sample |
| Sample quality (`QUALITY`) |  | normal → GOOD; freeze with age > stale limit → STALE; malformed → INVALID; disconnect → DISCONNECTED | Synthetic freshness and fault status; does not certify hardware. | synthetic_sample |

## If the expected result does not appear

Check connected/fresh data first. Confirm **Load example** was followed by **Apply example**, and enable outputs only when required. Read the displayed failure; a requested value is different from an ACK. After STOP or restart, output enable must be requested again. Save any failure evidence before changing the experiment. Do not reuse a PASS from another case or run.

The checks above are expected behavior of authored synthetic models. An ACK is a simulated driver acknowledgement; it is not independent physical measurement. This page supplies no verified physical wiring, pin allocation, module identity or WAGO register map. Those require separate verification before connecting actual equipment.

[Return to the learning route](<../../site/more-examples_en.html>) · [Earlier full case reference](<../../site/lesson-26_en.html>) · [Editable route source](<../../docs/content/MORE_EXAMPLES_EN.md>)

B6 · GPIO quadrature + button

## Learning goal

Explain quadrature decoding, count limits, event timing and reset semantics.

## Principle and worked example

A quadrature encoder has two phase-shifted digital channels. A defined transition table determines direction and increments. State skipping or impossible transitions should be counted or rejected. Commanded counts become angle only after specifying pulses per revolution, edge multiplier and gearing.

## Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified Rotary encoder module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

## Source and inspection

Source reference: `26.旋转编码器实验.ipynb`. Original source SHA256:

`348eb13965cf9d423cdc2e3320ea811852ee8f4cd6eb08eca96df9388785951e`

A17/B18, button27; source polls0.1s, adds encoder.steps then clears; button resets count.

- No additional defect established in this static pass; this is not a correctness certificate.

## Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | 17, 18, 27 |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | Not explicitly recorded |

Verify A/B/SW polarity, pull-ups and steps-per-detent; reserve pins; do not assume default max_steps is unlimited.

## PV reference 

SIM: `TRAIN:SIM:KIT:26:`  HW: `TRAIN:HW:KIT:26:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `COUNT` | integer | ro | count | sample |
| `DIRECTION` | enum | ro |  | sample |
| `BUTTON` | enum | ro |  | sample |
| `COUNT:RESET` | enum | wo |  | command 0 .. 1 |

## Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 26. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

## Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Replay forward/reverse quadrature and reset without lost increments. |
| invalid | Illegal transition, bounce, reset race and bursts exceeding polling interval. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Reject invalid acquisition settings; no actuator limit test for this input-only lesson. |
| stop | Not an actuator lesson; pausing acquisition marks quality PAUSED and preserves the last sample timestamp. |

## Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Manually count equal clockwise/anticlockwise detents and reset; record sign and detent ratio.

## Editable physical connection record — draft

The rows below transcribe source observations only. No wire is approved by this table. Complete the destination terminal, physical-pin number, direction, voltage domain, supply/ground, driver stage, bus ownership, reference drawing and reviewer before physical use. Power and ground are deliberately not inferred.

| Observed source | Exact destination | Numbering | Direction / voltage | Verification evidence |
| --- | --- | --- | --- | --- |
| BCM 17 | UNVERIFIED — record exact equipment | BCM; physical pin unverified | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |
| BCM 18 | UNVERIFIED — record exact equipment | BCM; physical pin unverified | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |
| BCM 27 | UNVERIFIED — record exact equipment | BCM; physical pin unverified | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |

## Source and update record

Manual ID: `kit-26`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`
