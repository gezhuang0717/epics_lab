# Kit case 24: Ultrasonic range

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

Convert centimetres to distance and echo time

## Do one complete experiment

1. Open **Start_Kit_Examples.command** in this release. Select **case 24** in the lesson selector and click **Start simulation**. Wait for connected, fresh **SIM** data.
2. Choose a named example in the example selector. Click **Load example**: this fills the named controls and sends no device request.
3. If this page says the example requires output enable, click **Enable outputs**. Loading an example never enables outputs.
4. Click **Apply example** once. It sends the listed bounded sequence, waits for its observations and displays **PASS** or **FAIL** against model criteria. Watch the values while it runs; the panel may round them, while the automatic checks use the precise tolerances below. If the sequence lists STOP, it sends STOP automatically before finishing. Alternatively, edit one named field and click its adjacent **Apply**; those individual changes are your own experiment.
5. Click **Save selected lesson**, then **Open saved result**. The desktop displays the exact folder path under `outputs/example-24-YYYYMMDD-HHMMSS-microseconds/`. In `report.html`, find this case, its saved readbacks and quality. Cards show the final value and **Recorded range**; after a sequence ends with STOP, a final output ACK can be zero. Use the **Scalar CSV** link (`scalars.csv`) to locate the earlier step values, and `commands.jsonl` in the saved folder for requests. Record the folder path with your notes. A failed save is not a saved result.
6. Click **STOP** and wait for disabled outputs/stop acknowledgement where present; then click **Stop simulation**. Open the saved result again. Opening the HTML report sends no device requests.

The website is a reading guide. Its links do not start the desktop or send controls. Only the localhost simulator is used; no board or wire is required.

## Exact examples and observations


**Output enable: not required by this example.**

### Convert centimetres to distance and echo time

| Step | Requests sent by Apply example | Expected software observation |
| --- | --- | --- |
| 1 | Ultrasonic distance clamp (`RANGE:MAX`) → `4`; Synthetic target distance (`SIM:INPUT`) → `100` | After approximately 0.5 s: Synthetic distance (`DISTANCE`) = `1`; Derived echo travel time (`ECHO:TIME`) ≈ `0.0058309037900874635` ± 1e-09. Set 4 m clamp and 100 cm fixture; expect 1 m and about 5.83 ms. |
| 2 | Synthetic target distance (`SIM:INPUT`) → `500` | After approximately 0.5 s: Synthetic distance (`DISTANCE`) = `4`; Derived echo travel time (`ECHO:TIME`) ≈ `0.023323615160349854` ± 1e-09. Apply 500 cm; distance clips to 4 m and echo to about 23.32 ms. |
| 3 | Synthetic target distance (`SIM:INPUT`) → `100` | After approximately 0.5 s: Synthetic distance (`DISTANCE`) = `1`. Return to 100 cm. |


## Named controls for your next attempt

| Control | Accepted range/options | Unit | Meaning |
| --- | --- | --- | --- |
| Synthetic target distance (`SIM:INPUT`) | 0 … 1000 | cm | Model DISTANCE=min(RANGE:MAX,max(0,input/100)) metres; ECHO:TIME=2×distance/343 s. No acoustic timeout or target physics is synthesized. |
| Ultrasonic distance clamp (`RANGE:MAX`) | 0.01 … 10 | m |  |
| Near reference (stored only) (`NEAR:THRESHOLD`) | 0 … 10 | m | Accepted reference parameter; this model has no near/alarm output or threshold comparison. |
| Sample interval (`SAMPLE:PERIOD`) | 0.05 … 10 | s | The examples assume 0.2 s sampling; a sample occurs no more often than this interval. |
| Acquisition request (`ACQ:ENABLE`) | Pause (`0`); Acquire (`1`) |  |  |
| Synthetic sample fault (`SIM:FAULT`) | Normal (`normal`); Freeze (`freeze`); Malformed (`malformed`); Disconnect (`disconnect`) |  | Freeze holds samples and eventually ages STALE; malformed invalidates; disconnect also stops outputs. Restoring normal does not re-enable outputs. |

## What the numbers mean

| Readback | Unit | Model/equation | Interpretation | Evidence kind |
| --- | --- | --- | --- | --- |
| Synthetic distance (`DISTANCE`) | m | Ultrasonic: clamp(input/100,0,RANGE:MAX) m; ToF: max(0,4×input) mm | Model range, not physical echo/range evidence; check the displayed unit. | synthetic_sample |
| Derived echo travel time (`ECHO:TIME`) | s | 2×DISTANCE/343 | Derived using fixed 343 m/s sound speed; not an independently timed pulse. | synthetic_sample |
| Accepted ultrasonic clamp (`RANGE:MAX`) | m | Configured upper bound in metres | Model clipping setting, not validated sensor range. | accepted_configuration |
| Sample quality (`QUALITY`) |  | normal → GOOD; freeze with age > stale limit → STALE; malformed → INVALID; disconnect → DISCONNECTED | Synthetic freshness and fault status; does not certify hardware. | synthetic_sample |

## If the expected result does not appear

Check connected/fresh data first. Confirm **Load example** was followed by **Apply example**, and enable outputs only when required. Read the displayed failure; a requested value is different from an ACK. After STOP or restart, output enable must be requested again. Save any failure evidence before changing the experiment. Do not reuse a PASS from another case or run.

The checks above are expected behavior of authored synthetic models. An ACK is a simulated driver acknowledgement; it is not independent physical measurement. This page supplies no verified physical wiring, pin allocation, module identity or WAGO register map. Those require separate verification before connecting actual equipment.

[Return to the learning route](<../../site/more-examples_en.html>) · [Earlier full case reference](<../../site/lesson-24_en.html>) · [Editable route source](<../../docs/content/MORE_EXAMPLES_EN.md>)

B6 · GPIO trigger/echo timing

## Learning goal

Show round-trip timing equation and environmental assumptions; source3m is not a verified range.

## Principle and worked example

For pulse-echo ultrasound, distance = sound speed × echo time / 2. At an assumed 343 m/s, a 1 ms round trip corresponds to 0.1715 m. Missing echo must time out, not become zero distance. Temperature, target geometry, blanking and echo voltage levels need exact-model verification.

## Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified Ultrasonic range module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

## Source and inspection

Source reference: `24.超声波传感器距离检测.ipynb`. Original source SHA256:

`69b4ab680c845bc18a644e6beeceb80931c0257d7af7c53ad6d486073c85e064`

echo17, trigger18, max_distance3m, threshold0.2m, outputcm, interval0.3s.

- No additional defect established in this static pass; this is not a correctness certificate.

## Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | 17, 18 |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | Not explicitly recorded |

Verify exact sensor and echo voltage compatibility/level shifting; timing acquisition belongs on the Pi/device side.

## PV reference 

SIM: `TRAIN:SIM:KIT:24:`  HW: `TRAIN:HW:KIT:24:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `DISTANCE` | float | ro | m | sample |
| `ECHO:TIME` | float | ro | s | sample |
| `RANGE:MAX` | float | rw | m | configured parameter 0.01 .. 10 |
| `NEAR:THRESHOLD` | float | rw | m | configured parameter 0 .. 10 |

## Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 24. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

## Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Model several distances and near threshold with unit conversion. |
| invalid | No echo, stuck echo, out-of-range and timeout cannot become a valid zero distance. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Reject invalid acquisition settings; no actuator limit test for this input-only lesson. |
| stop | Not an actuator lesson; pausing acquisition marks quality PAUSED and preserves the last sample timestamp. |

## Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Compare several measured target distances within approved usable range, including no target and stop sampling.

## Editable physical connection record — draft

The rows below transcribe source observations only. No wire is approved by this table. Complete the destination terminal, physical-pin number, direction, voltage domain, supply/ground, driver stage, bus ownership, reference drawing and reviewer before physical use. Power and ground are deliberately not inferred.

| Observed source | Exact destination | Numbering | Direction / voltage | Verification evidence |
| --- | --- | --- | --- | --- |
| BCM 17 | UNVERIFIED — record exact equipment | BCM; physical pin unverified | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |
| BCM 18 | UNVERIFIED — record exact equipment | BCM; physical pin unverified | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |

## Source and update record

Manual ID: `kit-24`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`
