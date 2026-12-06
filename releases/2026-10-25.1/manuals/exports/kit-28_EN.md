# Kit case 28: IR obstacle switch

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

Introduce and remove a virtual obstacle

## Do one complete experiment

1. Open **Start_Kit_Examples.command** in this release. Select **case 28** in the lesson selector and click **Start simulation**. Wait for connected, fresh **SIM** data.
2. Choose a named example in the example selector. Click **Load example**: this fills the named controls and sends no device request.
3. If this page says the example requires output enable, click **Enable outputs**. Loading an example never enables outputs.
4. Click **Apply example** once. It sends the listed bounded sequence, waits for its observations and displays **PASS** or **FAIL** against model criteria. Watch the values while it runs; the panel may round them, while the automatic checks use the precise tolerances below. If the sequence lists STOP, it sends STOP automatically before finishing. Alternatively, edit one named field and click its adjacent **Apply**; those individual changes are your own experiment.
5. Click **Save selected lesson**, then **Open saved result**. The desktop displays the exact folder path under `outputs/example-28-YYYYMMDD-HHMMSS-microseconds/`. In `report.html`, find this case, its saved readbacks and quality. Cards show the final value and **Recorded range**; after a sequence ends with STOP, a final output ACK can be zero. Use the **Scalar CSV** link (`scalars.csv`) to locate the earlier step values, and `commands.jsonl` in the saved folder for requests. Record the folder path with your notes. A failed save is not a saved result.
6. Click **STOP** and wait for disabled outputs/stop acknowledgement where present; then click **Stop simulation**. Open the saved result again. Opening the HTML report sends no device requests.

The website is a reading guide. Its links do not start the desktop or send controls. Only the localhost simulator is used; no board or wire is required.

## Exact examples and observations


**Output enable: not required by this example.**

### Introduce and remove a virtual obstacle

| Step | Requests sent by Apply example | Expected software observation |
| --- | --- | --- |
| 1 | Obstacle-switch level (`SIM:INPUT`) → `0` | After approximately 0.5 s: Obstacle active (`OBSTACLE`) = `0`. Apply inactive 0 and wait for a sampled release. |
| 2 | Obstacle-switch level (`SIM:INPUT`) → `1` | After approximately 0.5 s: Obstacle active (`OBSTACLE`) = `1`. Apply active 1 and hold until a sampled active state is visible. |
| 3 | Obstacle-switch level (`SIM:INPUT`) → `0` | After approximately 0.5 s: Obstacle active (`OBSTACLE`) = `0`. Release to 0; save the complete inactive→active→inactive trace. |


## Named controls for your next attempt

| Control | Accepted range/options | Unit | Meaning |
| --- | --- | --- | --- |
| Obstacle-switch level (`SIM:INPUT`) | Off / inactive (`0`); On / active (`1`) |  | Forced synthetic level: 0 inactive, 1 active. Polarity is a teaching convention, not verified wiring. |
| Minimum accepted edge spacing (`DEBOUNCE`) | 0 … 2 | s | The model rejects transitions closer than this interval; it does not simulate contact waveforms. |
| Sample interval (`SAMPLE:PERIOD`) | 0.05 … 10 | s | The examples assume 0.2 s sampling; a sample occurs no more often than this interval. |
| Acquisition request (`ACQ:ENABLE`) | Pause (`0`); Acquire (`1`) |  |  |
| Synthetic sample fault (`SIM:FAULT`) | Normal (`normal`); Freeze (`freeze`); Malformed (`malformed`); Disconnect (`disconnect`) |  | Freeze holds samples and eventually ages STALE; malformed invalidates; disconnect also stops outputs. Restoring normal does not re-enable outputs. |

## What the numbers mean

| Readback | Unit | Model/equation | Interpretation | Evidence kind |
| --- | --- | --- | --- | --- |
| Obstacle active (`OBSTACLE`) |  | Forced fixture>0→1; fixture=0→0; debounce where available; PIR suppressed during warmup | Synthetic level with teaching polarity, not independently observed sensor feedback. | synthetic_sample |
| Accepted event count (`EVENT:COUNT`) | count | +1 on accepted inactive→active edge; sound case uses RAW>THRESHOLD with >0.5 s spacing | Synthetic events, not independently observed physical pulses; STOP does not reset this count. | synthetic_sample |
| Sample quality (`QUALITY`) |  | normal → GOOD; freeze with age > stale limit → STALE; malformed → INVALID; disconnect → DISCONNECTED | Synthetic freshness and fault status; does not certify hardware. | synthetic_sample |
| Successful sample count (`HEARTBEAT`) | count | +1 per successful sample | Advances only when acquisition is active and fault is normal. | synthetic_sample |

## If the expected result does not appear

Check connected/fresh data first. Confirm **Load example** was followed by **Apply example**, and enable outputs only when required. Read the displayed failure; a requested value is different from an ACK. After STOP or restart, output enable must be requested again. Save any failure evidence before changing the experiment. Do not reuse a PASS from another case or run.

The checks above are expected behavior of authored synthetic models. An ACK is a simulated driver acknowledgement; it is not independent physical measurement. This page supplies no verified physical wiring, pin allocation, module identity or WAGO register map. Those require separate verification before connecting actual equipment.

[Return to the learning route](<../../site/more-examples_en.html>) · [Earlier full case reference](<../../site/lesson-28_en.html>) · [Editable route source](<../../docs/content/MORE_EXAMPLES_EN.md>)

B4 · GPIO digital input

## Learning goal

Explain comparator adjustment and distinction from a distance sensor.

## Principle and worked example

An IR obstacle board compares reflected light with a threshold. A binary obstacle indication depends on reflectivity, ambient illumination and geometry. It is not an absolute distance measurement; teach polarity and event filtering separately.

## Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified IR obstacle switch module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

## Source and inspection

Source reference: `28.红外避障传感器实验.ipynb`. Original source SHA256:

`2560ce2e44212144379d4c7d687f5fdea476ea126453fe219c08cd81c243b48f`

Button17,pull_up=True; source sleeps1s only when active.

- No sleep when inactive; source can busy-loop; no explicit input cleanup.

## Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | 17 |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | Not explicitly recorded |

Verify optical threshold, signal polarity, supply and response to target reflectivity.

## PV reference 

SIM: `TRAIN:SIM:KIT:28:`  HW: `TRAIN:HW:KIT:28:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `OBSTACLE` | enum | ro |  | sample |
| `EVENT:COUNT` | integer | ro | count | sample |
| `DEBOUNCE` | float | rw | s | configured parameter 0 .. 2 |

## Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 28. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

## Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Obstacle present/absent transitions at bounded acquisition rate. |
| invalid | Persistent clear state must not produce a busy loop; inject chatter and saturation. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Reject invalid acquisition settings; no actuator limit test for this input-only lesson. |
| stop | Not an actuator lesson; pausing acquisition marks quality PAUSED and preserves the last sample timestamp. |

## Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Observe several target surfaces and distances; record comparator state without claiming calibrated range.

## Editable physical connection record — draft

The rows below transcribe source observations only. No wire is approved by this table. Complete the destination terminal, physical-pin number, direction, voltage domain, supply/ground, driver stage, bus ownership, reference drawing and reviewer before physical use. Power and ground are deliberately not inferred.

| Observed source | Exact destination | Numbering | Direction / voltage | Verification evidence |
| --- | --- | --- | --- | --- |
| BCM 17 | UNVERIFIED — record exact equipment | BCM; physical pin unverified | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |

## Source and update record

Manual ID: `kit-28`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`
