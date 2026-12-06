# Kit case 34: UART RFID reader

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

Read the fixed valid frame and disable the reader

## Do one complete experiment

1. Open **Start_Kit_Examples.command** in this release. Select **case 34** in the lesson selector and click **Start simulation**. Wait for connected, fresh **SIM** data.
2. Choose a named example in the example selector. Click **Load example**: this fills the named controls and sends no device request.
3. If this page says the example requires output enable, click **Enable outputs**. Loading an example never enables outputs.
4. Click **Apply example** once. It sends the listed bounded sequence, waits for its observations and displays **PASS** or **FAIL** against model criteria. Watch the values while it runs; the panel may round them, while the automatic checks use the precise tolerances below. If the sequence lists STOP, it sends STOP automatically before finishing. Alternatively, edit one named field and click its adjacent **Apply**; those individual changes are your own experiment.
5. Click **Save selected lesson**, then **Open saved result**. The desktop displays the exact folder path under `outputs/example-34-YYYYMMDD-HHMMSS-microseconds/`. In `report.html`, find this case, its saved readbacks and quality. Cards show the final value and **Recorded range**; after a sequence ends with STOP, a final output ACK can be zero. Use the **Scalar CSV** link (`scalars.csv`) to locate the earlier step values, and `commands.jsonl` in the saved folder for requests. Record the folder path with your notes. A failed save is not a saved result.
6. Click **STOP** and wait for disabled outputs/stop acknowledgement where present; then click **Stop simulation**. Open the saved result again. Opening the HTML report sends no device requests.

The website is a reading guide. Its links do not start the desktop or send controls. Only the localhost simulator is used; no board or wire is required.

## Exact examples and observations


**Output enable: required before Apply example.**

### Read the fixed valid frame and disable the reader

| Step | Requests sent by Apply example | Expected software observation |
| --- | --- | --- |
| 1 | RFID reader command (`READER:ENABLE`) → `1` | After approximately 0.5 s: Reader enabled ACK (`READER:ENABLE:ACK`) = `1`; Synthetic RFID frame flag (`FRAME:VALID`) = `1`; Fixed synthetic card identifier (`CARD:ID`) = `0123456789`; RFID successful sample count (`READ:COUNT`) ≥ `1`. Explicitly enable the reader after global output permission; inspect fixed card 0123456789. |
| 2 | RFID reader command (`READER:ENABLE`) → `0` | After approximately 0.5 s: Reader enabled ACK (`READER:ENABLE:ACK`) = `0`. Disable the reader; the last frame/card may remain displayed as historical values. |
| 3 | STOP and disable outputs (`STOP`) → `1` | After approximately 0.5 s: Output permission ACK (`ENABLED`) = `0`; STOP:ACK (`STOP:ACK`) = `1`. The example sends STOP; confirm outputs are disabled before saving the run. |


## Named controls for your next attempt

| Control | Accepted range/options | Unit | Meaning |
| --- | --- | --- | --- |
| Unused fixture (this model) (`SIM:INPUT`) | 0 … 255 | unused | This case does not consume SIM:INPUT. Use the named commands or time-based channels below; changing this number has no device-specific effect. |
| RFID reader command (`READER:ENABLE`) | Disable reader (`0`); Enable reader (`1`) |  | Requires global ENABLE first. Model repeats one fixed valid card every successful sample; READ:COUNT counts samples, not unique cards. |
| Sample interval (`SAMPLE:PERIOD`) | 0.05 … 10 | s | The examples assume 0.2 s sampling; a sample occurs no more often than this interval. |
| Acquisition request (`ACQ:ENABLE`) | Pause (`0`); Acquire (`1`) |  |  |
| Synthetic sample fault (`SIM:FAULT`) | Normal (`normal`); Freeze (`freeze`); Malformed (`malformed`); Disconnect (`disconnect`) |  | Freeze holds samples and eventually ages STALE; malformed invalidates; disconnect also stops outputs. Restoring normal does not re-enable outputs. |
| Enable outputs explicitly (`ENABLE`) | 0 … 1 |  |  |
| STOP and disable outputs (`STOP`) | 0 … 1 |  |  |

## What the numbers mean

| Readback | Unit | Model/equation | Interpretation | Evidence kind |
| --- | --- | --- | --- | --- |
| Fixed synthetic card identifier (`CARD:ID`) |  | 0123456789 while reader is acknowledged enabled | Parsed fixed test frame; not an observed card or user-programmable fixture. | synthetic_sample |
| Synthetic RFID frame flag (`FRAME:VALID`) |  | Fixed valid frame→1 | Last frame flag may remain 1 after reader disable; check READER:ENABLE:ACK and QUALITY. | synthetic_sample |
| RFID successful sample count (`READ:COUNT`) | count | +1 per sample with reader enabled | Counts repeated fixed-frame samples, not distinct card presentations. | synthetic_sample |
| Reader enabled ACK (`READER:ENABLE:ACK`) |  | Explicit reader enable→1; reader disable/STOP→0 | Simulated reader permission, separate from global ENABLED. | accepted_command |
| Output permission ACK (`ENABLED`) |  | Explicit ENABLE → 1; STOP → 0 | Accepted simulator permission, not observed electrical energization. | accepted_command |
| Sample quality (`QUALITY`) |  | normal → GOOD; freeze with age > stale limit → STALE; malformed → INVALID; disconnect → DISCONNECTED | Synthetic freshness and fault status; does not certify hardware. | synthetic_sample |

## If the expected result does not appear

Check connected/fresh data first. Confirm **Load example** was followed by **Apply example**, and enable outputs only when required. Read the displayed failure; a requested value is different from an ACK. After STOP or restart, output enable must be requested again. Save any failure evidence before changing the experiment. Do not reuse a PASS from another case or run.

The checks above are expected behavior of authored synthetic models. An ACK is a simulated driver acknowledgement; it is not independent physical measurement. This page supplies no verified physical wiring, pin allocation, module identity or WAGO register map. Those require separate verification before connecting actual equipment.

[Return to the learning route](<../../site/more-examples_en.html>) · [Earlier full case reference](<../../site/lesson-34_en.html>) · [Editable route source](<../../docs/content/MORE_EXAMPLES_EN.md>)

B6 · UART 2400 8N1 + GPIO enable

## Learning goal

Show RX/TX signal direction, enable polarity, framing and identity privacy handling.

## Principle and worked example

The supplied RFID example uses UART 2400 baud, eight data bits, no parity and one stop bit, with a 12-byte frame. Serial reads can split or combine frames; a bounded parser must resynchronize and validate before incrementing a read count. Card identifiers are data, not authentication evidence.

## Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified UART RFID reader module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

## Source and inspection

Source reference: `34.RFID 射频卡模块实验.ipynb`. Original source SHA256:

`10c7e6167bf9c7562f1b0561beb6a4ed22bf3ee4a59fb0e0547a4ed9e8d4768e`

/dev/ttyAMA0,2400baud8N1,timeout1s; ENABLE17 active low;12-byte frame LF +10 chars+CR.

- except Exception does not bind e but prints e; no reliable finally cleanup; short serial reads assumed complete.

## Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | 17 |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | Not explicitly recorded |

Verify actual reader model/protocol and TTL versus RS232 levels; confirm Pi4 UART mapping and console ownership, not Pi5 comment alone.

## PV reference 

SIM: `TRAIN:SIM:KIT:34:`  HW: `TRAIN:HW:KIT:34:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `CARD:ID` | string | ro |  | sample |
| `FRAME:VALID` | enum | ro |  | sample |
| `READ:COUNT` | integer | ro | count | sample |
| `READER:ENABLE` | enum | wo |  | command 0 .. 1 |
| `READER:ENABLE:ACK` | enum | ro |  | driver ack |

## Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 34. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

## Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Stream valid card frames across arbitrary byte boundaries and handle repeat policy. |
| invalid | Partial/concatenated/non-ASCII/incorrect delimiters and serial timeout must not accept false IDs. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Use the explicit proposed PV validation bounds; approve physical limits from the exact module before enabling its hardware backend. |
| stop | STOP requests the lesson-specific inactive state; verify acknowledgement deadline in simulation and later observe the physical state. Reconnect/restart requires explicit re-enable. |

## Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Read known purchased tags, record IDs/protocol, test disable and physical serial disconnect/reconnect.

## Editable physical connection record — draft

The rows below transcribe source observations only. No wire is approved by this table. Complete the destination terminal, physical-pin number, direction, voltage domain, supply/ground, driver stage, bus ownership, reference drawing and reviewer before physical use. Power and ground are deliberately not inferred.

| Observed source | Exact destination | Numbering | Direction / voltage | Verification evidence |
| --- | --- | --- | --- | --- |
| BCM 17 | UNVERIFIED — record exact equipment | BCM; physical pin unverified | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |

## Source and update record

Manual ID: `kit-34`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`
