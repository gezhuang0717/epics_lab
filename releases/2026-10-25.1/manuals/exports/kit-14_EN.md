# Kit case 14: PS2 joystick

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

Find the joystick centre and two directions

## Do one complete experiment

1. Open **Start_Kit_Examples.command** in this release. Select **case 14** in the lesson selector and click **Start simulation**. Wait for connected, fresh **SIM** data.
2. Choose a named example in the example selector. Click **Load example**: this fills the named controls and sends no device request.
3. If this page says the example requires output enable, click **Enable outputs**. Loading an example never enables outputs.
4. Click **Apply example** once. It sends the listed bounded sequence, waits for its observations and displays **PASS** or **FAIL** against model criteria. Watch the values while it runs; the panel may round them, while the automatic checks use the precise tolerances below. If the sequence lists STOP, it sends STOP automatically before finishing. Alternatively, edit one named field and click its adjacent **Apply**; those individual changes are your own experiment.
5. Click **Save selected lesson**, then **Open saved result**. The desktop displays the exact folder path under `outputs/example-14-YYYYMMDD-HHMMSS-microseconds/`. In `report.html`, find this case, its saved readbacks and quality. Cards show the final value and **Recorded range**; after a sequence ends with STOP, a final output ACK can be zero. Use the **Scalar CSV** link (`scalars.csv`) to locate the earlier step values, and `commands.jsonl` in the saved folder for requests. Record the folder path with your notes. A failed save is not a saved result.
6. Click **STOP** and wait for disabled outputs/stop acknowledgement where present; then click **Stop simulation**. Open the saved result again. Opening the HTML report sends no device requests.

The website is a reading guide. Its links do not start the desktop or send controls. Only the localhost simulator is used; no board or wire is required.

## Exact examples and observations


**Output enable: not required by this example.**

### Find the joystick centre and two directions

| Step | Requests sent by Apply example | Expected software observation |
| --- | --- | --- |
| 1 | Joystick centre half-width (`DEADBAND`) → `15`; Joystick X code (Y=255-X; Z=X) (`SIM:INPUT`) → `128` | After approximately 0.5 s: Model direction code (`DIRECTION`) = `0`; Joystick X code (`X:RAW`) = `128`; Coupled joystick Y code (`Y:RAW`) = `127`; Coupled joystick Z code (`Z:RAW`) = `128`. Use a 15-count centre half-width and input 128. |
| 2 | Joystick X code (Y=255-X; Z=X) (`SIM:INPUT`) → `220` | After approximately 0.5 s: Model direction code (`DIRECTION`) = `1`; Coupled joystick Y code (`Y:RAW`) = `35`. Move the coupled fixture high to 220; direction is 1. |
| 3 | Joystick X code (Y=255-X; Z=X) (`SIM:INPUT`) → `30` | After approximately 0.5 s: Model direction code (`DIRECTION`) = `2`; Coupled joystick Y code (`Y:RAW`) = `225`. Move low to 30; direction is 2. |
| 4 | Joystick X code (Y=255-X; Z=X) (`SIM:INPUT`) → `128` | After approximately 0.5 s: Model direction code (`DIRECTION`) = `0`. Return to centre 128 and save the three states. |


## Named controls for your next attempt

| Control | Accepted range/options | Unit | Meaning |
| --- | --- | --- | --- |
| Joystick X code (Y=255-X; Z=X) (`SIM:INPUT`) | 0 … 255 | 8-bit code | Synthetic 0..255 converter code, not volts or a calibrated physical quantity. Raw is rounded/clipped; forced digital companion is 1 for any positive fixture, not an analog threshold. |
| Joystick centre half-width (`DEADBAND`) | 0 … 127 | count | Centre test uses \|X - 127.5\| <= DEADBAND; Y is 255-X and Z equals X in this one-input model. |
| Sample interval (`SAMPLE:PERIOD`) | 0.05 … 10 | s | The examples assume 0.2 s sampling; a sample occurs no more often than this interval. |
| Acquisition request (`ACQ:ENABLE`) | Pause (`0`); Acquire (`1`) |  |  |
| Synthetic sample fault (`SIM:FAULT`) | Normal (`normal`); Freeze (`freeze`); Malformed (`malformed`); Disconnect (`disconnect`) |  | Freeze holds samples and eventually ages STALE; malformed invalidates; disconnect also stops outputs. Restoring normal does not re-enable outputs. |

## What the numbers mean

| Readback | Unit | Model/equation | Interpretation | Evidence kind |
| --- | --- | --- | --- | --- |
| Joystick X code (`X:RAW`) | count | round(clamp(input,0,255)) | One-dimensional fixture; axes cannot be varied independently. | synthetic_sample |
| Coupled joystick Y code (`Y:RAW`) | count | 255-X:RAW | Synthetic complementary axis, not independent joystick measurement. | synthetic_sample |
| Coupled joystick Z code (`Z:RAW`) | count | X:RAW | Synthetic copy of X, not an independent press axis. | synthetic_sample |
| Model direction code (`DIRECTION`) |  | Joystick: centre=0/high=1/low=2; encoder: input>=0→1; fan: ACK>=0→1 | Case-specific synthetic state; zero-speed fan and held encoder report 1. | synthetic_sample |
| Sample quality (`QUALITY`) |  | normal → GOOD; freeze with age > stale limit → STALE; malformed → INVALID; disconnect → DISCONNECTED | Synthetic freshness and fault status; does not certify hardware. | synthetic_sample |

## If the expected result does not appear

Check connected/fresh data first. Confirm **Load example** was followed by **Apply example**, and enable outputs only when required. Read the displayed failure; a requested value is different from an ACK. After STOP or restart, output enable must be requested again. Save any failure evidence before changing the experiment. Do not reuse a PASS from another case or run.

The checks above are expected behavior of authored synthetic models. An ACK is a simulated driver acknowledgement; it is not independent physical measurement. This page supplies no verified physical wiring, pin allocation, module identity or WAGO register map. Those require separate verification before connecting actual equipment.

[Return to the learning route](<../../site/more-examples_en.html>) · [Earlier full case reference](<../../site/lesson-14_en.html>) · [Editable route source](<../../docs/content/MORE_EXAMPLES_EN.md>)

B3 · SPI MCP3008

## Learning goal

Explain analog switch channel, calibration and independent axes before direction decoding.

## Principle and worked example

A joystick uses two potentiometers and often a push switch. Center each axis and define a deadband around the measured center to avoid jitter. Normalization can use (code − center) / span, with separate spans on either side. Confirm the source Z channel and real module pin labels before use.

## Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified PS2 joystick module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

## Source and inspection

Source reference: `14.PS2操纵杆实验.ipynb`. Original source SHA256:

`5708b1c26e51a5f607c543e5f84813718a233937cf449b6354eea4866dea5be7`

MCP3008 ch0/1/2; normalized*1024 then map 0..1023 to 0..255; thresholds 30/225 and center about 125.

- Multiplication by 1024 then 1023 mapping can overshoot; verify axis labels, press logic and branch priority.

## Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | Not explicitly recorded |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | 0, 1, 2 |

Verify exact analog module, supply/output swing, ADC reference and shared SPI/chip-select; allocate channels instead of reusing ch0 across simultaneous lessons.

## PV reference 

SIM: `TRAIN:SIM:KIT:14:`  HW: `TRAIN:HW:KIT:14:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `X:RAW` | integer | ro | count | sample |
| `Y:RAW` | integer | ro | count | sample |
| `Z:RAW` | integer | ro | count | sample |
| `DIRECTION` | enum | ro |  | sample |
| `DEADBAND` | float | rw | count | configured parameter 0 .. 127 |

## Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 14. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

## Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | center, cardinal/diagonal directions and press |
| invalid | Test full-scale rounding, deadband boundaries and direction priority. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Reject invalid acquisition settings; no actuator limit test for this input-only lesson. |
| stop | Not an actuator lesson; pausing acquisition marks quality PAUSED and preserves the last sample timestamp. |

## Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Record actual channel/axis/sign/press mapping and neutral deadband.

## Editable physical connection record — draft

The rows below transcribe source observations only. No wire is approved by this table. Complete the destination terminal, physical-pin number, direction, voltage domain, supply/ground, driver stage, bus ownership, reference drawing and reviewer before physical use. Power and ground are deliberately not inferred.

| Observed source | Exact destination | Numbering | Direction / voltage | Verification evidence |
| --- | --- | --- | --- | --- |
| ADC channel 0 | UNVERIFIED — record exact equipment | Source channel only | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |
| ADC channel 1 | UNVERIFIED — record exact equipment | Source channel only | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |
| ADC channel 2 | UNVERIFIED — record exact equipment | Source channel only | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |

## Source and update record

Manual ID: `kit-14`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`
