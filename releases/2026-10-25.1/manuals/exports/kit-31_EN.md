# Kit case 31: MPU6050 acceleration/gyro

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

Inspect gravity-like Z and time-based motion channels

## Do one complete experiment

1. Open **Start_Kit_Examples.command** in this release. Select **case 31** in the lesson selector and click **Start simulation**. Wait for connected, fresh **SIM** data.
2. Choose a named example in the example selector. Click **Load example**: this fills the named controls and sends no device request.
3. If this page says the example requires output enable, click **Enable outputs**. Loading an example never enables outputs.
4. Click **Apply example** once. It sends the listed bounded sequence, waits for its observations and displays **PASS** or **FAIL** against model criteria. Watch the values while it runs; the panel may round them, while the automatic checks use the precise tolerances below. If the sequence lists STOP, it sends STOP automatically before finishing. Alternatively, edit one named field and click its adjacent **Apply**; those individual changes are your own experiment.
5. Click **Save selected lesson**, then **Open saved result**. The desktop displays the exact folder path under `outputs/example-31-YYYYMMDD-HHMMSS-microseconds/`. In `report.html`, find this case, its saved readbacks and quality. Cards show the final value and **Recorded range**; after a sequence ends with STOP, a final output ACK can be zero. Use the **Scalar CSV** link (`scalars.csv`) to locate the earlier step values, and `commands.jsonl` in the saved folder for requests. Record the folder path with your notes. A failed save is not a saved result.
6. Click **STOP** and wait for disabled outputs/stop acknowledgement where present; then click **Stop simulation**. Open the saved result again. Opening the HTML report sends no device requests.

The website is a reading guide. Its links do not start the desktop or send controls. Only the localhost simulator is used; no board or wire is required.

## Exact examples and observations


**Output enable: not required by this example.**

### Inspect gravity-like Z and time-based motion channels

| Step | Requests sent by Apply example | Expected software observation |
| --- | --- | --- |
| 1 | Synthetic temperature (`SIM:INPUT`) → `25` | After approximately 0.5 s: Synthetic temperature (`TEMP`) = `25`; Synthetic Z acceleration (`ACCEL:Z`) ≈ `9.80665` ± 1e-09. Apply 25 C to TEMP; Z acceleration remains 9.80665 m/s². |
| 2 | Synthetic temperature (`SIM:INPUT`) → `35` | After approximately 0.5 s: Synthetic temperature (`TEMP`) = `35`; Synthetic X acceleration (`ACCEL:X`) ≥ `-0.1`; Synthetic X acceleration (`ACCEL:X`) ≤ `0.1`. Apply 35 C; acceleration channels continue independent bounded time functions. |
| 3 | Synthetic temperature (`SIM:INPUT`) → `25` | After approximately 0.5 s: Synthetic temperature (`TEMP`) = `25`. Return to 25 C; these are synthetic channels, not orientation measurement. |


## Named controls for your next attempt

| Control | Accepted range/options | Unit | Meaning |
| --- | --- | --- | --- |
| Synthetic temperature (`SIM:INPUT`) | -40 … 80 | degC | Directly sets TEMP. Other channels keep their own deterministic time functions; it does not set humidity, pressure, acceleration or independent joystick axes. |
| Sample interval (`SAMPLE:PERIOD`) | 0.05 … 10 | s | The examples assume 0.2 s sampling; a sample occurs no more often than this interval. |
| Acquisition request (`ACQ:ENABLE`) | Pause (`0`); Acquire (`1`) |  |  |
| Synthetic sample fault (`SIM:FAULT`) | Normal (`normal`); Freeze (`freeze`); Malformed (`malformed`); Disconnect (`disconnect`) |  | Freeze holds samples and eventually ages STALE; malformed invalidates; disconnect also stops outputs. Restoring normal does not re-enable outputs. |

## What the numbers mean

| Readback | Unit | Model/equation | Interpretation | Evidence kind |
| --- | --- | --- | --- | --- |
| Synthetic X acceleration (`ACCEL:X`) | m/s^2 | 0.1sin(t) | Time function, not motion injected by SIM:INPUT. | synthetic_sample |
| Synthetic Y acceleration (`ACCEL:Y`) | m/s^2 | 0.1sin(t) | Same fixture as X; not independently variable. | synthetic_sample |
| Synthetic Z acceleration (`ACCEL:Z`) | m/s^2 | 9.80665 | Constant gravity-like teaching value, not sensor orientation evidence. | synthetic_sample |
| Synthetic X angular rate (`GYRO:X`) | deg/s | sin(t/2); Y and Z use the same function | Time-based synthetic angular rate. | synthetic_sample |
| Synthetic temperature (`TEMP`) | degC | Direct fixture in degC; case 17 uses beta divider equation; without fixture 25+5 sin(t/10) | Synthetic sample or model-derived thermistor temperature, not a calibrated probe reading. | synthetic_sample |
| Sample quality (`QUALITY`) |  | normal → GOOD; freeze with age > stale limit → STALE; malformed → INVALID; disconnect → DISCONNECTED | Synthetic freshness and fault status; does not certify hardware. | synthetic_sample |

## If the expected result does not appear

Check connected/fresh data first. Confirm **Load example** was followed by **Apply example**, and enable outputs only when required. Read the displayed failure; a requested value is different from an ACK. After STOP or restart, output enable must be requested again. Save any failure evidence before changing the experiment. Do not reuse a PASS from another case or run.

The checks above are expected behavior of authored synthetic models. An ACK is a simulated driver acknowledgement; it is not independent physical measurement. This page supplies no verified physical wiring, pin allocation, module identity or WAGO register map. Those require separate verification before connecting actual equipment.

[Return to the learning route](<../../site/more-examples_en.html>) · [Earlier full case reference](<../../site/lesson-31_en.html>) · [Editable route source](<../../docs/content/MORE_EXAMPLES_EN.md>)

B5 · I2C MPU6050

## Learning goal

Include board-to-world axes, library-unit check, bias and range; do not claim integrated position accuracy.

## Principle and worked example

An MPU6050 reports three acceleration and three angular-rate channels plus temperature. Scale factors depend on selected full-scale settings; accelerometer readings include gravity. A stationary board may show about one g in total, but synthetic values do not calibrate axes, bias or orientation. Its default I2C address can conflict with the RTC lesson.

## Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified MPU6050 acceleration/gyro module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

## Source and inspection

Source reference: `31.MPU6050陀螺仪加速度传感器实验.ipynb`. Original source SHA256:

`8637c6e982312f561b4762a90c43a1bc8ab525561ebb7eaa99cca5cbdc9eea55`

mpu6050(0x68), accel/gyro/temp,0.5s; units delegated to dependency.

- Exact library/version and configured full-scale/units not pinned by notebook.

## Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | Not explicitly recorded |
| I2C addresses observed in source | 0x68 |
| ADC channels observed in source | Not explicitly recorded |

Verify address, axis orientation, full-scale configuration and dependency unit conversion; resolve address0x68 conflict with DS1307 before combined use.

## PV reference 

SIM: `TRAIN:SIM:KIT:31:`  HW: `TRAIN:HW:KIT:31:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `ACCEL:X` | float | ro | m/s^2 | sample |
| `ACCEL:Y` | float | ro | m/s^2 | sample |
| `ACCEL:Z` | float | ro | m/s^2 | sample |
| `GYRO:X` | float | ro | deg/s | sample |
| `GYRO:Y` | float | ro | deg/s | sample |
| `GYRO:Z` | float | ro | deg/s | sample |
| `TEMP` | float | ro | degC | sample |

## Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 31. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

## Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Static gravity vectors and controlled angular-rate traces; explicit units. |
| invalid | Axis swap/sign, saturation, missing sample and bus errors. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Reject invalid acquisition settings; no actuator limit test for this input-only lesson. |
| stop | Not an actuator lesson; pausing acquisition marks quality PAUSED and preserves the last sample timestamp. |

## Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Observe gravity response for labelled orientations and controlled rotation direction; calibrate bias separately.

## Editable physical connection record — draft

The rows below transcribe source observations only. No wire is approved by this table. Complete the destination terminal, physical-pin number, direction, voltage domain, supply/ground, driver stage, bus ownership, reference drawing and reviewer before physical use. Power and ground are deliberately not inferred.

| Observed source | Exact destination | Numbering | Direction / voltage | Verification evidence |
| --- | --- | --- | --- | --- |
| I2C 0x68 | UNVERIFIED — record exact equipment | Source address only | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |

## Source and update record

Manual ID: `kit-31`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`
