# Kit case 25: DS18B20 temperature

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

Change probe temperature and inject a CRC failure

## Do one complete experiment

1. Open **Start_Kit_Examples.command** in this release. Select **case 25** in the lesson selector and click **Start simulation**. Wait for connected, fresh **SIM** data.
2. Choose a named example in the example selector. Click **Load example**: this fills the named controls and sends no device request.
3. If this page says the example requires output enable, click **Enable outputs**. Loading an example never enables outputs.
4. Click **Apply example** once. It sends the listed bounded sequence, waits for its observations and displays **PASS** or **FAIL** against model criteria. Watch the values while it runs; the panel may round them, while the automatic checks use the precise tolerances below. If the sequence lists STOP, it sends STOP automatically before finishing. Alternatively, edit one named field and click its adjacent **Apply**; those individual changes are your own experiment.
5. Click **Save selected lesson**, then **Open saved result**. The desktop displays the exact folder path under `outputs/example-25-YYYYMMDD-HHMMSS-microseconds/`. In `report.html`, find this case, its saved readbacks and quality. Cards show the final value and **Recorded range**; after a sequence ends with STOP, a final output ACK can be zero. Use the **Scalar CSV** link (`scalars.csv`) to locate the earlier step values, and `commands.jsonl` in the saved folder for requests. Record the folder path with your notes. A failed save is not a saved result.
6. Click **STOP** and wait for disabled outputs/stop acknowledgement where present; then click **Stop simulation**. Open the saved result again. Opening the HTML report sends no device requests.

The website is a reading guide. Its links do not start the desktop or send controls. Only the localhost simulator is used; no board or wire is required.

## Exact examples and observations


**Output enable: not required by this example.**

### Change probe temperature and inject a CRC failure

| Step | Requests sent by Apply example | Expected software observation |
| --- | --- | --- |
| 1 | Synthetic temperature (`SIM:INPUT`) → `18` | After approximately 0.5 s: Synthetic temperature (`TEMP`) = `18`; Synthetic probe identifier (`SENSOR:ID`) = `SIM-28-000001`; Synthetic CRC flag (`CRC:OK`) = `1`. Apply 18 C; inspect the fixed simulator probe ID and CRC flag. |
| 2 | Synthetic temperature (`SIM:INPUT`) → `32` | After approximately 0.5 s: Synthetic temperature (`TEMP`) = `32`. Apply 32 C and then inject malformed input; last temperature remains, but quality isINVALID and CRC0. |
| 3 | Synthetic sample fault (`SIM:FAULT`) → `malformed` | After approximately 0.5 s: Sample quality (`QUALITY`) = `INVALID`; Synthetic CRC flag (`CRC:OK`) = `0`. Inject malformed sample. |
| 4 | Synthetic sample fault (`SIM:FAULT`) → `normal`; Synthetic temperature (`SIM:INPUT`) → `25` | After approximately 0.5 s: Synthetic temperature (`TEMP`) = `25`; Sample quality (`QUALITY`) = `GOOD`; Synthetic CRC flag (`CRC:OK`) = `1`. Restore normal samples at 25 C and save recovery. |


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
| Synthetic temperature (`TEMP`) | degC | Direct fixture in degC; case 17 uses beta divider equation; without fixture 25+5 sin(t/10) | Synthetic sample or model-derived thermistor temperature, not a calibrated probe reading. | synthetic_sample |
| Synthetic probe identifier (`SENSOR:ID`) |  | SIM-28-000001 | Fixed simulator identity, not a discovered physical serial number. | synthetic_sample |
| Synthetic CRC flag (`CRC:OK`) |  | normal sample→1; malformed fault→0 | Injected parser-validity flag; no 1-wire hardware CRC transaction occurs. | synthetic_sample |
| Sample quality (`QUALITY`) |  | normal → GOOD; freeze with age > stale limit → STALE; malformed → INVALID; disconnect → DISCONNECTED | Synthetic freshness and fault status; does not certify hardware. | synthetic_sample |
| Successful sample count (`HEARTBEAT`) | count | +1 per successful sample | Advances only when acquisition is active and fault is normal. | synthetic_sample |

## If the expected result does not appear

Check connected/fresh data first. Confirm **Load example** was followed by **Apply example**, and enable outputs only when required. Read the displayed failure; a requested value is different from an ACK. After STOP or restart, output enable must be requested again. Save any failure evidence before changing the experiment. Do not reuse a PASS from another case or run.

The checks above are expected behavior of authored synthetic models. An ACK is a simulated driver acknowledgement; it is not independent physical measurement. This page supplies no verified physical wiring, pin allocation, module identity or WAGO register map. Those require separate verification before connecting actual equipment.

[Return to the learning route](<../../site/more-examples_en.html>) · [Earlier full case reference](<../../site/lesson-25_en.html>) · [Editable route source](<../../docs/content/MORE_EXAMPLES_EN.md>)

B5 · Linux 1-wire sysfs

## Learning goal

Document overlay setup as explicit installation step, CRC, unique identity and conversion cadence.

## Principle and worked example

DS18B20 data read through Linux 1-wire includes a CRC result and temperature text. Accept a temperature only after valid CRC and complete parsing for the configured device ID. A malformed record must retain invalid quality instead of being silently converted to 0 degrees Celsius.

## Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified DS18B20 temperature module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

## Source and inspection

Source reference: `25.DS18B20温度传感器实验.ipynb`. Original source SHA256:

`68da5b5ade0ad91207c29849b029e3b30f696b6ca6e20d0a6fc02fa1a7cc4248`

modprobe w1-gpio/w1-therm at import; scans all /sys/bus/w1/devices and keeps last nonmaster ID; t/1000.

- Import changes kernel state; CRC ignored; parse error returns0; arbitrary sensor selection, double read and busy loop.

## Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | Not explicitly recorded |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | Not explicitly recorded |

Verify sensor type, parasite/externally powered topology, pull-up and explicitly selected unique sensor ID; GPIO overlay pin not given by notebook.

## PV reference 

SIM: `TRAIN:SIM:KIT:25:`  HW: `TRAIN:HW:KIT:25:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `TEMP` | float | ro | degC | sample |
| `SENSOR:ID` | string | ro |  | sample |
| `CRC:OK` | enum | ro |  | sample |

## Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 25. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

## Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Parse positive, negative and valid0C files with CRC metadata. |
| invalid | Missing/short/bad CRC/unparsable payload gives invalid quality, never valid0C. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Reject invalid acquisition settings; no actuator limit test for this input-only lesson. |
| stop | Not an actuator lesson; pausing acquisition marks quality PAUSED and preserves the last sample timestamp. |

## Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Verify selected ID, compare steady temperatures with reference and reconnect the same device.

## Editable physical connection record — draft

The rows below transcribe source observations only. No wire is approved by this table. Complete the destination terminal, physical-pin number, direction, voltage domain, supply/ground, driver stage, bus ownership, reference drawing and reviewer before physical use. Power and ground are deliberately not inferred.

| Observed source | Exact destination | Numbering | Direction / voltage | Verification evidence |
| --- | --- | --- | --- | --- |
| UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |

## Source and update record

Manual ID: `kit-25`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`
