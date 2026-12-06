# Kit case 41: Integrated temperature teaching system

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

Visit cold, normal and hot bands, then mute

## Do one complete experiment

1. Open **Start_Kit_Examples.command** in this release. Select **case 41** in the lesson selector and click **Start simulation**. Wait for connected, fresh **SIM** data.
2. Choose a named example in the example selector. Click **Load example**: this fills the named controls and sends no device request.
3. If this page says the example requires output enable, click **Enable outputs**. Loading an example never enables outputs.
4. Click **Apply example** once. It sends the listed bounded sequence, waits for its observations and displays **PASS** or **FAIL** against model criteria. Watch the values while it runs; the panel may round them, while the automatic checks use the precise tolerances below. If the sequence lists STOP, it sends STOP automatically before finishing. Alternatively, edit one named field and click its adjacent **Apply**; those individual changes are your own experiment.
5. Click **Save selected lesson**, then **Open saved result**. The desktop displays the exact folder path under `outputs/example-41-YYYYMMDD-HHMMSS-microseconds/`. In `report.html`, find this case, its saved readbacks and quality. Cards show the final value and **Recorded range**; after a sequence ends with STOP, a final output ACK can be zero. Use the **Scalar CSV** link (`scalars.csv`) to locate the earlier step values, and `commands.jsonl` in the saved folder for requests. Record the folder path with your notes. A failed save is not a saved result.
6. Click **STOP** and wait for disabled outputs/stop acknowledgement where present; then click **Stop simulation**. Open the saved result again. Opening the HTML report sends no device requests.

The website is a reading guide. Its links do not start the desktop or send controls. Only the localhost simulator is used; no board or wire is required.

## Exact examples and observations


**Output enable: required before Apply example.**

### Visit cold, normal and hot bands, then mute

| Step | Requests sent by Apply example | Expected software observation |
| --- | --- | --- |
| 1 | Cold-band upper boundary (`TEMP:LOW`) → `20`; Hot-band lower boundary (`TEMP:HIGH`) → `30`; Buzzer mute command (`BUZZER:MUTE`) → `0`; Synthetic temperature (`SIM:INPUT`) → `15` | After approximately 0.5 s: Temperature band (`BAND:STATE`) = `1`; Synthetic RGB duty triplet (`RGB:ACK`) = `[0, 0, 100]`; Buzzer state ACK (`BUZZER:ACK`) = `1`. Set valid 20/30 C boundaries, unmute and apply 15 C; expect blue and buzzer 1. |
| 2 | Synthetic temperature (`SIM:INPUT`) → `25` | After approximately 0.5 s: Temperature band (`BAND:STATE`) = `0`; Synthetic RGB duty triplet (`RGB:ACK`) = `[0, 100, 0]`; Buzzer state ACK (`BUZZER:ACK`) = `0`. Apply 25 C; expect green and silent normal band. |
| 3 | Synthetic temperature (`SIM:INPUT`) → `35` | After approximately 0.5 s: Temperature band (`BAND:STATE`) = `2`; Synthetic RGB duty triplet (`RGB:ACK`) = `[100, 0, 0]`; Buzzer state ACK (`BUZZER:ACK`) = `1`. Apply 35 C; expect red and buzzer 1. |
| 4 | Buzzer mute command (`BUZZER:MUTE`) → `1` | After approximately 0.5 s: Buzzer state ACK (`BUZZER:ACK`) = `0`; Temperature band (`BAND:STATE`) = `2`. Mute while hot; red band remains visible. |
| 5 | Synthetic temperature (`SIM:INPUT`) → `25`; Buzzer mute command (`BUZZER:MUTE`) → `0` | After approximately 0.5 s: Temperature band (`BAND:STATE`) = `0`; Buzzer state ACK (`BUZZER:ACK`) = `0`. Return to 25 C, then unmute. |
| 6 | STOP and disable outputs (`STOP`) → `1` | After approximately 0.5 s: Output permission ACK (`ENABLED`) = `0`; STOP:ACK (`STOP:ACK`) = `1`. The example sends STOP; confirm outputs are disabled before saving the run. |


## Named controls for your next attempt

| Control | Accepted range/options | Unit | Meaning |
| --- | --- | --- | --- |
| Synthetic temperature (`SIM:INPUT`) | -40 … 80 | degC | Directly sets TEMP. Other channels keep their own deterministic time functions; it does not set humidity, pressure, acceleration or independent joystick axes. |
| Cold-band upper boundary (`TEMP:LOW`) | -40 … 80 | degC | Must remain below the current high boundary; equal boundary temperatures are normal-band. |
| Hot-band lower boundary (`TEMP:HIGH`) | -40 … 80 | degC | Must remain above the current low boundary; edit one valid boundary at a time. |
| Buzzer mute command (`BUZZER:MUTE`) | Unmute (`0`); Mute (`1`) |  | Write-only command: the command PV remains 0; check BUZZER:ACK. |
| Sample interval (`SAMPLE:PERIOD`) | 0.05 … 10 | s | The examples assume 0.2 s sampling; a sample occurs no more often than this interval. |
| Acquisition request (`ACQ:ENABLE`) | Pause (`0`); Acquire (`1`) |  |  |
| Synthetic sample fault (`SIM:FAULT`) | Normal (`normal`); Freeze (`freeze`); Malformed (`malformed`); Disconnect (`disconnect`) |  | Freeze holds samples and eventually ages STALE; malformed invalidates; disconnect also stops outputs. Restoring normal does not re-enable outputs. |
| Enable outputs explicitly (`ENABLE`) | 0 … 1 |  |  |
| STOP and disable outputs (`STOP`) | 0 … 1 |  |  |

## What the numbers mean

| Readback | Unit | Model/equation | Interpretation | Evidence kind |
| --- | --- | --- | --- | --- |
| Synthetic temperature (`TEMP`) | degC | Direct fixture in degC; case 17 uses beta divider equation; without fixture 25+5 sin(t/10) | Synthetic sample or model-derived thermistor temperature, not a calibrated probe reading. | synthetic_sample |
| Temperature band (`BAND:STATE`) |  | TEMP<LOW→1; TEMP>HIGH→2; otherwise 0 | Derived teaching comparison with inclusive normal endpoints. | synthetic_sample |
| Coupled integrated joystick flag (`JOYSTICK:STATE`) |  | Forced fixture>0→1, else 0 | Shares the temperature fixture in this reduced model; cannot be varied independently. | synthetic_sample |
| Synthetic RGB duty triplet (`RGB:ACK`) | % | IR fixed red; PIR motion red/idle green; temperature cold blue/normal green/hot red; disabled→[0,0,0] | Simulated driver acknowledgement, not observed channel brightness. | accepted_command |
| Buzzer state ACK (`BUZZER:ACK`) |  | Enabled AND alarm-band/gas-active AND not muted | Simulated driver acknowledgement only; not audible hardware evidence. | accepted_command |
| Output permission ACK (`ENABLED`) |  | Explicit ENABLE → 1; STOP → 0 | Accepted simulator permission, not observed electrical energization. | accepted_command |
| Sample quality (`QUALITY`) |  | normal → GOOD; freeze with age > stale limit → STALE; malformed → INVALID; disconnect → DISCONNECTED | Synthetic freshness and fault status; does not certify hardware. | synthetic_sample |

## If the expected result does not appear

Check connected/fresh data first. Confirm **Load example** was followed by **Apply example**, and enable outputs only when required. Read the displayed failure; a requested value is different from an ACK. After STOP or restart, output enable must be requested again. Save any failure evidence before changing the experiment. Do not reuse a PASS from another case or run.

The checks above are expected behavior of authored synthetic models. An ACK is a simulated driver acknowledgement; it is not independent physical measurement. This page supplies no verified physical wiring, pin allocation, module identity or WAGO register map. Those require separate verification before connecting actual equipment.

[Return to the learning route](<../../site/more-examples_en.html>) · [Earlier full case reference](<../../site/lesson-41_en.html>) · [Editable route source](<../../docs/content/MORE_EXAMPLES_EN.md>)

B8 · 1-wire + SPI MCP3008 + GPIO RGB/buzzer

## Learning goal

Show state diagram, threshold transaction, faults versus temperature band, independent buzzer mute and combined wiring.

## Principle and worked example

The integrated lesson combines temperature, joystick selection, colour indication and buzzer state. Define ordered low and high limits and a clear band policy, for example low below L, normal from L to H inclusive, high above H. Invalid or stale temperature must not be classified as a new valid normal reading. Shared pins need a new allocated physical profile.

## Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified Integrated temperature teaching system module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

## Source and inspection

Source reference: `41.综合案例-智能温度测量系统.ipynb`. Original source SHA256:

`c72c5083937f30a9b13bef45aac8134477f817ffc1c9e933475fc11bc700f459`

DS18B20 ID discovery, ADC0/1/2 joystick, RGB17/18/19,buzzer20 active-low; low29C/high31C;source accepts-20..100C.

- Pressed versus pressed makes exit unreachable; threshold branch checks adjust opposite limits inconsistently; invalid1000 sentinel/CRC ignored; blocking beeps delay control; buzzer cleanup absent.

## Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | 17, 18, 19, 20 |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | 0, 1, 2 |

Create dedicated combined pin/bus allocation, explicit sensor ID and supply budget; verify ADC chip-select and 1-wire GPIO against RGB/buzzer.

## PV reference 

SIM: `TRAIN:SIM:KIT:41:`  HW: `TRAIN:HW:KIT:41:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `TEMP` | float | ro | degC | sample |
| `TEMP:LOW` | float | rw | degC | configured parameter -40 .. 80 |
| `TEMP:HIGH` | float | rw | degC | configured parameter -40 .. 80 |
| `BAND:STATE` | enum | ro |  | sample |
| `JOYSTICK:STATE` | enum | ro |  | sample |
| `RGB:ACK` | float_array | ro | % | driver ack |
| `BUZZER:ACK` | enum | ro |  | driver ack |
| `BUZZER:MUTE` | enum | wo |  | command 0 .. 1 |

## Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 41. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

## Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Temperature below/in/above band; atomic LOW<HIGH edits, joystick changes and responsive mute/stop. |
| invalid | Threshold inversion/equality, invalid/stale temperature, repeated joystick hold, missing devices and stop during beep. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Use the explicit proposed PV validation bounds; approve physical limits from the exact module before enabling its hardware backend. |
| stop | STOP requests the lesson-specific inactive state; verify acknowledgement deadline in simulation and later observe the physical state. Reconnect/restart requires explicit re-enable. |

## Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. First commission each module separately, then combined supply/wiring; observe all bands and fault indication with reference temperature.

## Editable physical connection record — draft

The rows below transcribe source observations only. No wire is approved by this table. Complete the destination terminal, physical-pin number, direction, voltage domain, supply/ground, driver stage, bus ownership, reference drawing and reviewer before physical use. Power and ground are deliberately not inferred.

| Observed source | Exact destination | Numbering | Direction / voltage | Verification evidence |
| --- | --- | --- | --- | --- |
| BCM 17 | UNVERIFIED — record exact equipment | BCM; physical pin unverified | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |
| BCM 18 | UNVERIFIED — record exact equipment | BCM; physical pin unverified | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |
| BCM 19 | UNVERIFIED — record exact equipment | BCM; physical pin unverified | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |
| BCM 20 | UNVERIFIED — record exact equipment | BCM; physical pin unverified | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |
| ADC channel 0 | UNVERIFIED — record exact equipment | Source channel only | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |
| ADC channel 1 | UNVERIFIED — record exact equipment | Source channel only | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |
| ADC channel 2 | UNVERIFIED — record exact equipment | Source channel only | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |

## Source and update record

Manual ID: `kit-41`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`
