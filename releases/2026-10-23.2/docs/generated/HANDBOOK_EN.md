# EPICS Laboratory Simulator Handbook

Release 2026-10-23.1. This handbook helps a learner run a virtual experiment, understand the signals, save evidence and prepare a later physical test. The package contains a portable catalogue for 41 source cases. Case 3 is absent from the supplied inventory. L001 combines cases 1 and 6 on one screen while retaining each case's own PV prefix.

The current program uses synthetic devices. A successful command, simulator test or generated manual cannot establish electrical behavior or connected-device performance. Current test results belong in the release validation records; the procedures below are instructions to reproduce a result, not a claim that a fresh user or physical device has passed.

## 1 Start Here and the first experiment

### What you need

Use a computer with Python 3.12 and the dependencies listed by this release. No sensor board, breadboard or Downloads source folder is required for simulation. Keep this release directory together when sharing it. The offline website opens at `site/index.html` and contains lesson pages, PV search and downloads.

On macOS, open `Start_Simulator.command` to use the launch helper. It checks `.venv`, the project runtime and an installed Python 3.12; it does not install dependencies. From the release directory, you can also activate the selected Python environment and run:

```sh
python -m epics_lab doctor
python -m epics_lab validate-config examples/sim.json
python -m epics_lab run --config examples/sim.json --desktop
```

Read the environment report before continuing. The configured simulator listens on loopback interface `127.0.0.1`, using Channel Access server port 6064 and repeater port 6065. Only one training instance may own these ports. If a port is occupied, close the previous training instance or identify its owner before restarting. The program must give an actionable conflict message.

### Complete L001

1. Choose L001, the combined dual-colour LED and button lesson, then click Start simulation. Confirm the visible mode is SIM and the connection is healthy.
2. Observe the inactive output state. Click Enable outputs. Choose Case 1 and suffix RED:SET, enter 25 and click Apply request. Choose GREEN:SET, enter 75 and apply it. Compare each request with its acknowledgement in the table.
3. Enable the case 6 indicators if required. Use the simulated press and release control three times, with enough time between presses for the configured debounce interval. Observe button state and the event count. A synthetic press is a simulator input, not a keyboard event from an attached board.
4. Click Save run and choose a new clearly named output folder. Click Open results and check its timestamps, configuration, evidence class and scalar samples. Use Reopen run to read the bundle without enabling outputs.
5. Click STOP and check the stopped acknowledgement and inactive output state. Click Stop simulation when finished.

The case 1 prefix is `TRAIN:SIM:KIT:1:`. Case 6 uses `TRAIN:SIM:KIT:6:`. Do not substitute a lesson-specific prefix. `RED:SET` and `GREEN:SET` are percent-duty requests. `RED:ACK` and `GREEN:ACK` report simulated driver state. They are not optical brightness measurements. Case 6 `EVENT:COUNT` counts accepted synthetic events; `BUTTON:STATE` reports its simulated state.

### Reproduce the Channel Access actions

With the simulator running, start another Python process in the release environment. Set discovery before importing the client:

```python
import os
import time
os.environ.update({
    "EPICS_CA_ADDR_LIST": "127.0.0.1:6064",
    "EPICS_CA_AUTO_ADDR_LIST": "NO",
    "EPICS_CA_SERVER_PORT": "6064",
    "EPICS_CA_REPEATER_PORT": "6065",
})
from caproto.sync.client import read, write

led = "TRAIN:SIM:KIT:1:"
button = "TRAIN:SIM:KIT:6:"
write(led + "ENABLE", 1, timeout=2, notify=True)
write(led + "RED:SET", 25, timeout=2, notify=True)
write(led + "GREEN:SET", 75, timeout=2, notify=True)
time.sleep(0.3)
print(read(led + "RED:ACK", timeout=2).data)
print(read(led + "GREEN:ACK", timeout=2).data)
write(button + "SIM:PRESS", 1, timeout=2, notify=True)
time.sleep(0.3)
write(button + "SIM:PRESS", 0, timeout=2, notify=True)
time.sleep(0.3)
print(read(button + "EVENT:COUNT", timeout=2).data)
write(led + "STOP", 1, timeout=2, notify=True)
```

Repeat the recording independently of the desktop save action:

```sh
python -m epics_lab record --seconds 5 --output runs/first-virtual-run
python -m epics_lab report runs/first-virtual-run
```

Use a new output directory for each run. Keep recording failure visible if the directory cannot be written or storage becomes unavailable. A report reopens recorded data; it must not replay commands.

### Expected observations and worked example

PWM duty percent = 100 × on time / period. At 2000 Hz, the period is 0.5 ms. A 25 percent request corresponds to an ideal on time of 0.125 ms per period. This calculation explains the command; it does not prove a real output waveform. A packed source colour byte 128 maps to about 50.2 percent using 100 × 128 / 255.

For the button, write down the starting event count and compare the change after three accepted presses. A rapidly repeated transition inside the debounce policy may be ignored. A polling input cannot promise capture of arbitrarily short pulses. Preserve the configured debounce value with the result.

### B1 connection concept and provisional equipment

Simulation connections are desktop client → localhost Channel Access IOC → synthetic backend. The editable bilingual drawing is `docs/diagrams/connection_concept.svg`.

The later physical BOM is provisional: identified board, identified dual-colour LED/module, verified current-limiting components, identified button/module, jumpers, suitable power source and measurement equipment. Exact models, values and voltages have not been verified. The source case 1 mentions BCM17 and BCM18; case 6 mentions BCM17, BCM18 and BCM27. These overlap. Their notebooks must not be combined as physical wiring without a newly allocated profile.

| Connection field | Required physical record |
|---|---|
| Board and module | Exact model, revision, connector labels and photographs |
| Supply and reference | Approved voltage, current budget and ground/reference path |
| LED channels | Polarity, common anode/cathode, resistor and driver calculations |
| Button input | Active level, pull resistor, input limit and debounce behavior |
| Pin numbering | Both BCM number and board physical pin verified against exact-board documentation |
| Observation | Measured waveform or visible state, instrument and declared tolerance |

Do not fill missing physical pin numbers from a generic board assumption. If a resistor is needed, the basic design relation is R ≥ (supply voltage − forward voltage − driver drop) / selected current, using verified values and component ratings. This is a design method, not an approved component selection.

## 2 Installation and environment troubleshooting

Keep the new Python 3.12 environment separate from existing PyQt applications. The release dependency lock is the authority for tested versions. A general setup on a computer that already has Python 3.12 is:

```sh
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.lock
python -m epics_lab doctor
```

Installing dependencies may need network access. A copied virtual environment is not a portable installer. Use the package files and dependency record to create an environment on the receiving computer. A project-local launch helper may choose an already installed compatible environment, but that convenience does not make the owner's environment part of the portable distribution.

If Python cannot import caproto, run the import using the same executable that starts the program. If the desktop dependency is unavailable, the terminal IOC and recorder remain separately testable. If no PV is discovered, confirm that an IOC is running, mode is SIM, the loopback address and ports match and automatic external discovery is disabled. A running process is not proof of successful PV communication; read a known PV.

If a stale or disconnected state appears, inspect `QUALITY`, `CONNECTED`, `AGE`, `TIMESTAMP`, `ERROR:CODE` and `ERROR:TEXT`. Check the simulator fault selection before inspecting network settings. If the application cannot record, select an existing writable project folder, check free space and preserve the error message. Do not silently discard a failed recording.

macOS is the first validation target. Read the current validation record for the actual tested OS and runtime. Linux, Pi and Windows need their own installation and workflow records before being advertised as tested.

## 3 Electronics interfaces and EPICS fundamentals

An IOC publishes process variables, or PVs. A client reads, monitors or writes a PV through Channel Access. A backend produces device state. The desktop is a client; its displayed value must include quality and age. The simulator is useful for learning these boundaries without equipment.

Keep four meanings separate. A request is the value a user asks for. A driver acknowledgement is the accepted backend state. A sample is the backend's input observation. An independent physical measurement comes from suitable equipment and a documented method. A successful network write cannot substitute for the last of these.

Digital interfaces carry states or transitions. PWM changes on-time fraction. ADC converts an analog voltage to a finite code. I²C uses addressed devices sharing clock and data, SPI uses clock/data and device selection, UART carries framed bytes, and 1-wire identifies devices on a shared data line. Their electrical rules depend on exact equipment. The lesson catalogue records source settings as observations, not approved wiring.

The common metadata includes mode, connection, quality, timestamps, age, heartbeat, error text, sampling interval, stale threshold and acquisition enable. Output cases also expose explicit enable, stop, enabled state, stopped acknowledgement and readback meaning. A paused or frozen source must not publish a fresh successful timestamp. Large images, event streams and waveforms belong in suitable files/services; PVs carry controls, summaries and references.

The simulation fault values are `normal`, `disconnect`, `freeze` and `malformed`. `SIM:INPUT` provides a synthetic numeric input, `SIM:PRESS` provides a synthetic digital transition and `SIM:DELAY` injects a bounded delay. Check the generated PV reference for type, range and case meaning. Synthetic sensor values are not calibrated measurements.

## 4 Experiment operation connections and principles

Use the generated lesson pages for all 41 source cases. Each contains the learning principle, source provenance, interface, source pin/address observations, physical verification questions, PV list, guided simulation exercises and separate acceptance records. The course groups digital/PWM, ADC, environmental/I²C, framed inputs, ranging, displays and motion without hiding individual cases.

Every physical wire table must include source terminal, destination terminal, pin numbering scheme, signal direction, voltage domain, wire label and verification evidence. Separate power from logic connections and show the driver stage explicitly where required. Do not join source notebook wiring profiles simply because the simulator can run all cases together. Repeated GPIO numbers and the MPU6050/DS1307 0x68 collision require a new allocation.

The optical teaching fields in case 38 are synthetic. Their heart-rate and oxygen validity flags remain false; they are not physiological measurements. Flame and gas teaching inputs are synthetic threshold exercises and do not establish protective functions. Motion position based on commanded steps stays labelled commanded, because real steps can be missed.

## 5 Device protocol and PV reference

The portable authority is `epics_lab/data/cases.json`. Tables in the lesson pages and website are generated from it. Production laboratory PV names and endpoints do not belong in the training configuration. The two namespace forms are `TRAIN:SIM:KIT:<case>:` and the reserved future `TRAIN:HW:KIT:<case>:`. This release rejects an unsupported hardware configuration.

Suffixes use uppercase spelling. Units and configured limits accompany numeric fields. Never infer an output-enable command for every instrument model; capability differences belong in an adapter's explicit model profile. Physical WAGO integration requires the exact controller, ordered terminals, register map and process image. A generic Modbus example is not a commissioned map.

The IOC owns a bounded request stream. A late response cannot acknowledge a newer command. Restart and reconnect do not replay output-enable or motion commands. Each physical connection will have one owner and serialized bounded operations. Current simulator behavior and future physical guarantees require their own validation records.

## 6 Recording scans and analysis workflows

A run bundle should identify its schema/release, configuration, source catalogue hash, command history, UTC times, quality, scalar samples, events and any raw-file references. Preserve integer identifiers when acquisition formats require them. A report must read the bundle without issuing device commands. Keep original acquisition formats when integrating existing scanners or studios.

For a simple teaching scan, choose one bounded request variable, state its limits, list the intended values and record acknowledgement plus quality at every point. Stop on invalid, stale or disconnected data according to the declared procedure. A synthetic curve demonstrates workflow only; it does not validate instrument calibration or a scientific inference.

Mulberry, PyMassScanner, TrapLab, Cloudberry and GSI studios retain their own interfaces and environments. Later integration uses documented adapters or versioned file bundles. A numerical model can publish bounded job status without becoming a physical controller. Use the local laboratory catalogue and work packages to choose the next specific adapter family.

## 7 Developer updates testing and release

Preserve original sources and earlier releases. Update a named working release inside the project. Record the original reference, hash, changed behavior, regression scenario and affected lesson for each repair. Do not run imported startup scripts or notebook cells merely to inspect them. Legacy examples may contain output writes at import/startup.

Run tests affected by code changes, then regenerate the relevant documentation. The documentation build command is:

```sh
python tools/build_docs.py
python tools/build_docs.py --formats md,html,tex,docx,pdf
```

The default creates editable Markdown and the offline site. Pandoc creates the export sources and DOCX; XeLaTeX creates PDF. Export command logs and file hashes are retained under `docs/`. Generated files are not automatically visually accepted: render PDF/DOCX, inspect every page, record the review and correct layout defects before delivery. Check site navigation, PV search and language switching using a browser with local assets only.

Track source inspection, implementation, model behavior, IOC/client integration, UI workflow, both languages, every format and hardware evidence independently. A source inventory, a passing unit test and an operator-observed physical result establish different things. Preserve failures and untested scope. A previous working release remains available until its successor passes its declared scope.

Fresh-user acceptance is still to be measured: first virtual result within 15 minutes after dependencies are installed, mode identified within 5 seconds, saved files found within 1 minute and injected disconnect recovered within 3 minutes using the guide. Configuration reopening must cause no unintended command. Record tester, platform, timings, coaching and failures before claiming these targets were met.

## 8 Physical commissioning and maintenance

Physical commissioning is a later independent track. Start with one identified board, one input and a low-energy output after its wiring and electrical profile are verified. An unidentified module does not prevent simulator development. Record exact model/revision, firmware/library versions, wiring, supply, input/output levels, driver stages, bus allocation and approved limits before enabling a physical backend.

For each test, record operator/date, configuration and source hashes, independent reference instrument, expected result, tolerance, observation and evidence file. Test inactive startup, explicit enable, request/readback relation, STOP, disconnect and restart under a bounded procedure. Compare real observations with the approved criterion; a software acknowledgement alone cannot close a physical test.

Maintain a connection revision and calibration record. After replacing a module, changing a power source or rewiring a bus, recheck the affected profile and tests. Keep the initial as-built record and later changes rather than overwriting history. Do not publish credentials, private endpoints or licensed raw sources through the documentation site.

## Further reading

- caproto official documentation: https://caproto.github.io/caproto/v1.2.0/
- EPICS Modbus documentation: https://epics-modbus.readthedocs.io/en/latest/
- Qt for Python documentation: https://doc.qt.io/qtforpython-6/


# Laboratory adapter foundations

Release 2026-10-23.1. This guide describes `epics_lab/adapters.py` and `examples/adapters.json`.

## What is included

These APIs provide working offline models and data boundaries for the B9 families. They use only the Python standard library. Importing the module opens no socket, imports no vendor IOC, starts no thread or subprocess, and contacts no instrument. The native EPICS, CAN and SNMP entries describe outstanding integration gates. They do not provide a live transport.

| API | Available behavior | Evidence boundary |
|---|---|---|
| `OwnedSession` | Explicit connection, one in-process owner, one outstanding operation, deadline and generation tokens | Offline session logic; cross-process ownership is not implemented here |
| `SimulatedProcessIO` | Virtual process image, valve/pump/flow requests and pressure response | Teaching model; addresses are not a WAGO process image |
| `SimulatedSCPI` | One-channel 33120A and two-channel 33500 capabilities, channel settings and reset | Function-generator model; SCPI command transport is absent |
| `NativeEPICSContract` | Immutable profile identifier and explicit PV list; always disconnected | Reads and writes raise `CapabilityError` |
| `AcquisitionService` | Bounded event collection, binary save and checksum-verified reopen | Offline data service; no TDC or timing driver |
| `SimulatedMotionCamera` | Bounded axis movement, stop/reconnect behavior and deterministic PGM frames | Simulated position/image; no homing or camera driver |
| `RunBundleReference` | Read-only, checksum-verified references to existing manifests/files | No modifications to existing scanner or analysis applications |
| `NumericalJob` | Explicitly stepped decay-model progress, completion and cancellation | No external solver, shell command or arbitrary program execution |

`integration_status()` exposes these distinctions as structured data. CAN and SNMP remain `BLOCKED_PHYSICAL_PROFILE`; the native EPICS entry is `DISCONNECTED_CONTRACT`.

## How to use it

From `2026-10-23.1`, use the release's selected Python interpreter. The following script writes only a new example run inside the release. Choose a different output name if it already exists.

```sh
python - <<'PY'
from pathlib import Path
from epics_lab.adapters import AcquisitionEvent, AcquisitionService, SimulatedProcessIO

plant = SimulatedProcessIO("SIM:EXAMPLE:VACUUM")
plant.connect()
plant.write("PUMP", True)
print(plant.step(1.0))
plant.disconnect()

acquisition = AcquisitionService(max_events=2)
acquisition.start()
acquisition.append(AcquisitionEvent(9007199254740993, 1000000001, 0))
acquisition.append(AcquisitionEvent(9007199254740994, 1000000002, 1))
acquisition.stop()
output = Path("outputs/adapter-example")
print(acquisition.save(output))
assert AcquisitionService.reopen(output) == acquisition.events
PY
```

Reproduce the focused tests:

```sh
PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -p test_adapters.py -v
```

Tests create temporary files beneath the release's `tests` directory and remove those temporary directories on completion. They exercise duplicate ownership, command serialization, stale replies, reconnect, limits, model differences, exact uint64 persistence, corruption, recording failure, stop, immutable file access and job cancellation. The first development pass found a macOS `/var` versus `/private/var` test-path comparison and corrected the assertion to compare resolved paths. The root validation record states the final interpreter and observed result; this guide makes no hardware claim.

### Connection and command lifecycle

```python
from epics_lab.adapters import OwnedSession, StaleReplyError

session = OwnedSession("SIM:SHARED:DEVICE")
session.connect()
token = session.begin("set-frequency", timeout=0.5)
session.complete(token)
session.disconnect()
```

`begin()` accepts 0.001–60 seconds and fails while another operation is pending. After a deadline expires, a new command may start; the previous token can no longer acknowledge it. Disconnect invalidates pending tokens and increments the generation. Reconnect clears acknowledgements and carries no command queue. Call the adapter's `connect()`/`disconnect()` methods so its simulated output reset is also applied.

Ownership is limited to this process. A physical driver will need an operating-system or service ownership mechanism, bounded I/O, explicit cancellation and the relevant transport tests. `OwnedSession` does not interrupt a blocking third-party function and does not establish real-time timing.

### Virtual process I/O and vacuum/gas

| Virtual address | Name | Direction | Unit and range |
|---|---|---|---|
| 0 | `PRESSURE` | Model input | mbar, 0–1000 |
| 1 | `VALVE` | Request | Boolean |
| 2 | `PUMP` | Request | Boolean |
| 3 | `FLOW` | Request | sccm, 0–10 |
| 4 | `TEMPERATURE` | Model input | degC, fixed 22 in this fixture |

These invented addresses demonstrate process-image concepts only. The model uses

`p_next = p + (p_target - p) * (1 - exp(-dt / 1 s))`.

The base target is `1e-6 mbar` with the pump active and `0.001 mbar` otherwise. An open valve adds `0.001 mbar/sccm × flow`. `step()` accepts 0–10 seconds. This lumped response is an illustrative fixture, with no conductance, gas load, pump curve or calibration claim. All output requests reset on disconnect and reconnect.

Before physical WAGO work, record the exact controller and firmware, ordered terminal models, process-image offsets, bit/word packing, endianness, scaling, supply, grounding, input/output electrical levels and independent protection. Replace this virtual map with a separately reviewed model-specific map. Do not upload it to a controller.

### Instrument model capabilities

```python
from epics_lab.adapters import SimulatedSCPI

generator = SimulatedSCPI("33500", "SIM:BENCH:GENERATOR")
generator.connect()
generator.set_value(1, "frequency_hz", 1200.0)
generator.set_value(2, "amplitude_vpp", 0.5)
generator.set_value(2, "output_enabled", True)
print(generator.snapshot(2))
generator.disconnect()
```

The 33500 model has two logical channels with one shared session owner. The 33120A model has one channel and no output-enable operation; `output_enabled` is `None`. Attempting that operation raises `CapabilityError`. A zero amplitude request does not establish physical isolation.

Both profiles deliberately use teaching limits of 0.001–1,000,000 Hz and 0–10 Vpp; these are not complete manufacturer operating ranges. Disconnect/reconnect restores the initial simulated settings and never replays enable requests. Magnet supplies and other SCPI instruments need their own models and capabilities rather than inheriting function-generator controls.

### Acquisition and original data formats

`AcquisitionEvent` accepts exact integers: event ID and timestamp are unsigned 64-bit; channel is unsigned 32-bit. Booleans and floating-point substitutes are rejected. IDs increase strictly and timestamps do not decrease. Each service starts once, holds at most 100,000 events and stops when capacity is exceeded. Save requires a stopped run and a new directory; existing output is never overwritten.

`events.bin` is a new format: little-endian `<QQI`, 20 bytes per event. `acquisition.json` records schema `epics-lab-acquisition/1`, count, byte size and SHA-256. The last event ID is also represented as a decimal string to avoid JavaScript's integer precision limit. Reopen checks count, size, hash and ordering. Saving errors propagate to the caller; a partial directory remains evidence of an interrupted save and is not a valid accepted run.

This service does not convert GSI/MCS/RoentDek/Swabian data. Preserve original raw files and their native integer/timing semantics; add a format-specific, separately tested reader later. EPICS should publish controls, status, count and file references rather than every event.

### Motion and images

The simulated axis accepts targets −10 to +10 mm, speeds 0.01–5 mm/s and update intervals 0–1 s. `stop()` holds the present simulated position. Reconnection holds that position and does not resume the previous target. `capture()` returns a PGM-P5 byte string, at most 256×256 pixels; save it explicitly if needed. Image intensity is a deterministic Gaussian spot whose horizontal centre follows the simulated axis. It is not an optical calibration.

Physical motion requires verified travel limits, homing, limit switches, drive mode, stopping distance and ownership. Physical camera integration requires device identity, exposure/trigger semantics and a separate image pipeline.

### Existing scanners, analysis and numerical jobs

Open an existing result with `RunBundleReference.open(directory, manifest_name="manifest.json")`; applications using `run.json` can pass that filename explicitly. The manifest must be a JSON object no larger than 1 MB. The reference freezes its SHA-256. `manifest()` rejects later changes. `file(relative_path, expected_sha256)` permits only contained files and checks their bytes. Relative paths and resolved symlinks cannot escape the bundle. The API returns paths and fresh manifest data; it never imports or edits Mulberry, PyMassScanner, TrapLab, Cloudberry or the GSI studios.

`NumericalJob` is a small lifecycle example, solving `N/N0 = exp(-rate × t)` analytically. Parameters are steps 1–100,000, timestep 1 µs–10 s and decay rate 0–1000 s⁻¹. Each `advance()` call requests 1–1000 steps. A completed/cancelled job cannot restart. SIMION and other licensed/external solvers need separately bounded runners with their own resource ownership and evidence.

## Why these boundaries exist

The existing sources show useful separation between facility metadata, simulated plants, IOC publication and user interfaces. The new models retain those architectural ideas with distinct `SIM:` resource identifiers. They do not import production PV databases, hostnames, startup scripts or source code. Licence review remains necessary before copying source implementation into future adapters.

Selected sources were read statically on 2026-10-23; no source module was executed. Hashes identify only these files, not whole-tree equivalence.

| Source file | Inspected pattern | SHA-256 |
|---|---|---|
| `facility.py` | Device units/limits, backend boundary, separate set/read fields | `4f26dc2d030525c4b2fe67f59a76716f7aefc111eaea738fe2bc783f282f79a4` |
| `sim_ioc.py` | Facility-driven simulated PV publication | `dc2c0d25dca55e3c237c0e02bf0a24833f33618c22db094572c7078206dd18d5` |
| `sim_ioc.py` | Plant model separate from IOC; production-name and discovery hazards | `04b492b8eee0603d1fa7ce3d4d63044deecc0233bfb89f52c8953b868941e695` |
| `rf_gen_driver.py` | Shared physical session for dual logical channels; model-specific output support | `0a4995018e6080b7c502928488bed0824a6fc76ef5d80060ed4c3453f5c7a787` |
| `sm6000_ioc.py` | Single worker owns connection; queued writes and measured/setpoint separation | `53875ff49c8b8ae45d2e10976740fceb0b9af8440f763f8b28706b2db4784e0b` |

These source observations guide a new offline implementation. Historical source comments about tested instruments remain historical claims. Real protocol acceptance, measured readbacks, operator usability and hardware commissioning are outstanding independently.


# Course lessons

Export scope: all

## DEVICE COMMON

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `MODE` | string | ro |  | sample |
| `CONNECTED` | enum | ro |  | sample |
| `QUALITY` | string | ro |  | sample |
| `TIMESTAMP` | string | ro | UTC | sample |
| `AGE` | float | ro | s | sample |
| `HEARTBEAT` | integer | ro | count | sample |
| `ERROR:CODE` | integer | ro |  | sample |
| `ERROR:TEXT` | string | ro |  | sample |
| `SAMPLE:PERIOD` | float | rw | s | configured parameter 0.05 .. 10 |
| `STALE:AFTER` | float | rw | s | configured parameter 0.1 .. 60 |
| `ACQ:ENABLE` | enum | rw |  | configured parameter 0 .. 1 |

## OUTPUT COMMON

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `ENABLE` | enum | wo |  | command 0 .. 1 |
| `STOP` | enum | wo |  | command 0 .. 1 |
| `ENABLED` | enum | ro |  | driver ack |
| `STOP:ACK` | enum | ro |  | driver ack |
| `READBACK:KIND` | string | ro |  | sample |

## SIMULATOR CONTROLS

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `SIM:INPUT` | float | rw | fixture | -1000000 .. 1000000 |
| `SIM:FAULT` | string | rw |  | ASCII ≤39 chars |
| `SIM:DELAY` | float | rw | s | 0 .. 5 |
| `SIM:PRESS` | enum | wo |  | 0 .. 1 |

# Case 1 Dual-colour LED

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

## PV reference {#pv-reference}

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


# Case 2 RGB LED

B2 · GPIO PWM

## Learning goal

Include colour mixing, atomic multi-channel updates and beginner presets.

## Principle and worked example

RGB colour combines three independently driven channels. For channel bytes (255, 128, 0), the corresponding duties are (100, 50.2, 0) percent. This arithmetic does not include LED spectral response or eye sensitivity. Confirm common-anode versus common-cathode wiring and an individual current limit for each channel.

## Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified RGB LED module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

## Source and inspection

Source reference: `2.RGB-LED灯实验.ipynb`. Original source SHA256:

`68c82912a7e2cdbb1686773766b8903b74a9216acac850d436ace523486d939f`

RGBLED GPIO17/18/27; red, green, blue, yellow, magenta, cyan at 0.5 s.

- No additional defect established in this static pass; this is not a correctness certificate.

## Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | 17, 18, 27 |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | Not explicitly recorded |

Verify channel order and common terminal; do not assume case 37 uses the same RGB profile.

## PV reference {#pv-reference}

SIM: `TRAIN:SIM:KIT:2:`  HW: `TRAIN:HW:KIT:2:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `RED:SET` | float | rw | % | requested value 0 .. 100 |
| `RED:ACK` | float | ro | % | driver ack |
| `GREEN:SET` | float | rw | % | requested value 0 .. 100 |
| `GREEN:ACK` | float | ro | % | driver ack |
| `BLUE:SET` | float | rw | % | requested value 0 .. 100 |
| `BLUE:ACK` | float | ro | % | driver ack |

## Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 2. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

## Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Replay primary and mixed colours and verify percent values. |
| invalid | Reject malformed triplets, out-of-range channel values and partial updates; apply colour atomically. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Use the explicit proposed PV validation bounds; approve physical limits from the exact module before enabling its hardware backend. |
| stop | STOP requests the lesson-specific inactive state; verify acknowledgement deadline in simulation and later observe the physical state. Reconnect/restart requires explicit re-enable. |

## Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Observe three separate channels and six named colours after wiring verification.


# Case 4 Relay

B7 · GPIO digital output

## Learning goal

Show contact diagram and distinguish control voltage from switched circuit and coil drive.

## Principle and worked example

A relay command energizes a coil through a suitable driver. Software acknowledgement describes the accepted coil request; it does not measure contact continuity. Verify NO, NC and COM terminals, coil supply, flyback protection and contact ratings before any separate physical test.

## Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified Relay module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

## Source and inspection

Source reference: `4.继电器实验.ipynb`. Original source SHA256:

`a27bd612affa8d31b9b1a4a9632e5120da78d5ec84378c2cb1b5661fcbee83a0`

LED(17) abstraction; off in setup; alternates 0.5 s on/off.

- No additional defect established in this static pass; this is not a correctness certificate.

## Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | 17 |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | Not explicitly recorded |

Verify input polarity, coil/driver supply, isolation and COM/NO/NC; first physical exercise uses an isolated low-energy load.

## PV reference {#pv-reference}

SIM: `TRAIN:SIM:KIT:4:`  HW: `TRAIN:HW:KIT:4:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `STATE:SET` | enum | wo |  | command 0 .. 1 |
| `STATE:ACK` | enum | ro |  | driver ack |

## Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 4. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

## Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Enable then toggle logical relay state; verify default off and explicit arm. |
| invalid | Reject nonboolean state and fast toggle requests beyond configured lesson rate. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Use the explicit proposed PV validation bounds; approve physical limits from the exact module before enabling its hardware backend. |
| stop | STOP requests the lesson-specific inactive state; verify acknowledgement deadline in simulation and later observe the physical state. Reconnect/restart requires explicit re-enable. |

## Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Observe contact continuity in both states and on stop, restart and adapter loss; driver ACK alone is insufficient.


# Case 5 Laser module output

B7 · GPIO digital output

## Learning goal

Clarify that this source drives an emitter and supplies no measured distance or beam-presence readback.

## Principle and worked example

This lesson represents a bounded digital output for a laser module. The on-duration limit is a software teaching parameter. It does not establish emitted optical power, laser class or a physical interlock. Start with simulated state transitions; use the exact module documentation before proposing a physical procedure.

## Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified Laser module output module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

## Source and inspection

Source reference: `5.激光传感器实验.ipynb`. Original source SHA256:

`b859ce97226e97e42eea2f3d1a44b31d5a07b40f3fd6384db20ce60f5b67b5cf`

Source calls LED(17), setup off, 0.5 s on/off; filename calls it a sensor.

- Sensor title conflicts with output-only implementation; exact module identity pending.

## Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | 17 |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | Not explicitly recorded |

Identify exact emitter module, rating, polarity and driver; verify a contained demonstration arrangement before enabling.

## PV reference {#pv-reference}

SIM: `TRAIN:SIM:KIT:5:`  HW: `TRAIN:HW:KIT:5:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `STATE:SET` | enum | wo |  | command 0 .. 1 |
| `STATE:ACK` | enum | ro |  | driver ack |
| `ON:MAX_DURATION` | float | rw | s | configured parameter 0.05 .. 10 |

## Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 5. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

## Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Bound a requested pulse by maximum on duration and return inactive. |
| invalid | Reject overlong pulse, invalid duration and unarmed activation. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Use the explicit proposed PV validation bounds; approve physical limits from the exact module before enabling its hardware backend. |
| stop | STOP requests the lesson-specific inactive state; verify acknowledgement deadline in simulation and later observe the physical state. Reconnect/restart requires explicit re-enable. |

## Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. After identity and setup checks, observe off/on/off and loss/stop behavior with a suitable target arrangement.


# Case 6 Push button

B1 · GPIO digital input + indicator outputs

## Learning goal

Show raw/active/debounced states and event counter; distinguish input stop from indicator off.

## Principle and worked example

A mechanical switch may bounce through several transitions. Debouncing accepts a change only after the configured interval, while an event counter counts accepted rising edges. For a 0.05 s debounce interval, transitions only 0.01 s apart must not be interpreted as five independent presses. Input polarity and pull resistors depend on the actual module.

## Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified Push button module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

## Source and inspection

Source reference: `6.轻触按键实验.ipynb`. Original source SHA256:

`2a5d720bd417b49206671777ac7fd9d01904379a94e36ca2748d2931a43e18b6`

Signal GPIO17; red GPIO18, green GPIO27; Button default pull-up must be confirmed.

- Input device is not explicitly closed by source cleanup; indicator-only cleanup requires review.

## Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | 17, 18, 27 |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | Not explicitly recorded |

Verify module signal polarity, pull-up/down, supply and indicator resistors; reserve all three pins.

## PV reference {#pv-reference}

SIM: `TRAIN:SIM:KIT:6:`  HW: `TRAIN:HW:KIT:6:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `BUTTON:STATE` | enum | ro |  | sample |
| `EVENT:COUNT` | integer | ro | count | sample |
| `DEBOUNCE` | float | rw | s | configured parameter 0 .. 2 |
| `IND:RED:ACK` | float | ro | % | driver ack |
| `IND:GREEN:ACK` | float | ro | % | driver ack |

## Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 6. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

## Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Replay press/release and bounce; count debounced events and update indicators. |
| invalid | Inject chatter, narrow pulses and invalid levels; document event versus polling limits. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Use the explicit proposed PV validation bounds; approve physical limits from the exact module before enabling its hardware backend. |
| stop | STOP requests the lesson-specific inactive state; verify acknowledgement deadline in simulation and later observe the physical state. Reconnect/restart requires explicit re-enable. |

## Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Operate the physical input several times; record observed polarity, event count and indicator relation.


# Case 7 Tilt switch

B2 · GPIO digital input + indicator outputs

## Learning goal

Show raw/active/debounced states and event counter; distinguish input stop from indicator off.

## Principle and worked example

A tilt switch changes a contact state with orientation. Count debounced transitions and compare stable versus chattering input. A binary contact does not measure tilt angle, acceleration or orientation in three dimensions.

## Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified Tilt switch module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

## Source and inspection

Source reference: `7.倾斜开关实验.ipynb`. Original source SHA256:

`3843fac73e8fa73d03aa742010aeedabcedbb66f8f3e2ccdc17b94ae39aa0128`

Signal GPIO17; red GPIO18, green GPIO27; Button default pull-up must be confirmed.

- Input device is not explicitly closed by source cleanup; indicator-only cleanup requires review.

## Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | 17, 18, 27 |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | Not explicitly recorded |

Verify module signal polarity, pull-up/down, supply and indicator resistors; reserve all three pins.

## PV reference {#pv-reference}

SIM: `TRAIN:SIM:KIT:7:`  HW: `TRAIN:HW:KIT:7:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `TILT:STATE` | enum | ro |  | sample |
| `EVENT:COUNT` | integer | ro | count | sample |
| `DEBOUNCE` | float | rw | s | configured parameter 0 .. 2 |
| `IND:RED:ACK` | float | ro | % | driver ack |
| `IND:GREEN:ACK` | float | ro | % | driver ack |

## Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 7. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

## Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Replay two stable orientations and chatter; count debounced events and update indicators. |
| invalid | Inject chatter, narrow pulses and invalid levels; document event versus polling limits. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Use the explicit proposed PV validation bounds; approve physical limits from the exact module before enabling its hardware backend. |
| stop | STOP requests the lesson-specific inactive state; verify acknowledgement deadline in simulation and later observe the physical state. Reconnect/restart requires explicit re-enable. |

## Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Operate the physical input several times; record observed polarity, event count and indicator relation.


# Case 8 Vibration switch

B2 · GPIO digital input + indicator outputs

## Learning goal

Show raw/active/debounced states and event counter; distinguish input stop from indicator off.

## Principle and worked example

A vibration switch produces intermittent contact transitions. Count accepted events within a stated sampling and debounce policy. Event counts are not a calibrated vibration amplitude or frequency spectrum; short pulses may be missed by a polling interface.

## Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified Vibration switch module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

## Source and inspection

Source reference: `8.振动传感器实验.ipynb`. Original source SHA256:

`dcbd3739b2856ce52dd6b7995d1941bc5070db7f542a228f0da3bd86bd371b2b`

Signal GPIO17; red GPIO18, green GPIO27; Button default pull-up must be confirmed.

- Input device is not explicitly closed by source cleanup; indicator-only cleanup requires review.

## Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | 17, 18, 27 |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | Not explicitly recorded |

Verify module signal polarity, pull-up/down, supply and indicator resistors; reserve all three pins.

## PV reference {#pv-reference}

SIM: `TRAIN:SIM:KIT:8:`  HW: `TRAIN:HW:KIT:8:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `VIBRATION:STATE` | enum | ro |  | sample |
| `EVENT:COUNT` | integer | ro | count | sample |
| `DEBOUNCE` | float | rw | s | configured parameter 0 .. 2 |
| `IND:RED:ACK` | float | ro | % | driver ack |
| `IND:GREEN:ACK` | float | ro | % | driver ack |

## Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 8. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

## Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Replay short impulses versus sustained active; count debounced events and update indicators. |
| invalid | Inject chatter, narrow pulses and invalid levels; document event versus polling limits. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Use the explicit proposed PV validation bounds; approve physical limits from the exact module before enabling its hardware backend. |
| stop | STOP requests the lesson-specific inactive state; verify acknowledgement deadline in simulation and later observe the physical state. Reconnect/restart requires explicit re-enable. |

## Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Operate the physical input several times; record observed polarity, event count and indicator relation.


# Case 9-1 Active buzzer

B7 · GPIO digital output

## Learning goal

Explain active-low logic, maximum demonstration duration and stop behavior.

## Principle and worked example

An active buzzer includes an oscillator and is controlled by an on/off signal. A duration command should terminate without blocking the user interface. Driver acknowledgement does not measure sound pressure or guarantee that the buzzer is audible.

## Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified Active buzzer module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

## Source and inspection

Source reference: `9-1.有源蜂鸣器实验.ipynb`. Original source SHA256:

`d4d1c08bbc01b7aab55574eb2448407293a6022bce8fc211ccd191b903d15f05`

GPIO17 Buzzer active_high=False; 0.5 s on/off.

- destroy() references undefined p_G and does not close bz.

## Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | 17 |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | Not explicitly recorded |

Confirm active buzzer, active-low trigger and module driver current; distinguish from passive buzzer.

## PV reference {#pv-reference}

SIM: `TRAIN:SIM:KIT:9-1:`  HW: `TRAIN:HW:KIT:9-1:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `STATE:SET` | enum | wo |  | command 0 .. 1 |
| `STATE:ACK` | enum | ro |  | driver ack |
| `BEEP:DURATION` | float | rw | s | configured parameter 0.05 .. 10 |

## Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 9-1. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

## Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Single bounded beep and repeated sequence with inactive gaps. |
| invalid | Reject negative duration; stop interrupts a sequence rather than waiting for it to finish. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Use the explicit proposed PV validation bounds; approve physical limits from the exact module before enabling its hardware backend. |
| stop | STOP requests the lesson-specific inactive state; verify acknowledgement deadline in simulation and later observe the physical state. Reconnect/restart requires explicit re-enable. |

## Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Observe active/inactive polarity and bounded silence after stop, process exit and reconnect.


# Case 9-2 Passive tonal buzzer

B7 · GPIO tone/PWM

## Learning goal

Explain frequency, period and duration; keep music data provenance/licensing separate.

## Principle and worked example

A passive buzzer is driven by a time-varying waveform. Period T = 1 / frequency; 1000 Hz corresponds to 1 ms. A finite tone command needs a duration and cancellable playback. The simulated frequency is a command value, not an acoustic measurement.

## Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified Passive tonal buzzer module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

## Source and inspection

Source reference: `9-2.无源蜂鸣器实验.ipynb`. Original source SHA256:

`cbff434240a59e60ed0c6fc23c40d56702f11ca6f5d0678ffaf8f2d93fec85cd`

GPIO17 TonalBuzzer; source table spans 220..880 Hz and beat duration 0.5 s multiples; song loop begins at index 1.

- Source starts songs at index 1, skipping first note; resource closing and note/beat cardinality need review.

## Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | 17 |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | Not explicitly recorded |

Verify passive transducer, required driver and supported tone range; source frequencies are examples, not device limits.

## PV reference {#pv-reference}

SIM: `TRAIN:SIM:KIT:9-2:`  HW: `TRAIN:HW:KIT:9-2:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `TONE:FREQUENCY` | float | rw | Hz | configured parameter 20 .. 10000 |
| `TONE:DURATION` | float | rw | s | configured parameter 0.05 .. 10 |
| `PLAY` | enum | wo |  | command 0 .. 1 |
| `PLAYING` | enum | ro |  | driver ack |

## Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 9-2. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

## Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Play a generated short tone sequence and pause gaps; keep stop responsive. |
| invalid | Reject unsupported frequency/duration and malformed sequence; compare note/beat lengths. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Use the explicit proposed PV validation bounds; approve physical limits from the exact module before enabling its hardware backend. |
| stop | STOP requests the lesson-specific inactive state; verify acknowledgement deadline in simulation and later observe the physical state. Reconnect/restart requires explicit re-enable. |

## Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Verify a few bounded tones and silence after stop; measure frequency if equipment is available.


# Case 10 Reed switch

B2 · GPIO digital input + indicator outputs

## Learning goal

Show raw/active/debounced states and event counter; distinguish input stop from indicator off.

## Principle and worked example

A reed switch changes its contact state in a magnetic field. It provides a threshold observation with mechanical hysteresis, not a magnetic-field magnitude. Verify the magnet position, contact rating, polarity and debounce behavior in the eventual physical profile.

## Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified Reed switch module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

## Source and inspection

Source reference: `10.干簧管传感器实验.ipynb`. Original source SHA256:

`9945f7e05b834efd92a983746e534894277865e64e254a10d6de2e9d0421d7fc`

Signal GPIO17; red GPIO18, green GPIO27; Button default pull-up must be confirmed.

- Input device is not explicitly closed by source cleanup; indicator-only cleanup requires review.

## Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | 17, 18, 27 |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | Not explicitly recorded |

Verify module signal polarity, pull-up/down, supply and indicator resistors; reserve all three pins.

## PV reference {#pv-reference}

SIM: `TRAIN:SIM:KIT:10:`  HW: `TRAIN:HW:KIT:10:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `REED:STATE` | enum | ro |  | sample |
| `EVENT:COUNT` | integer | ro | count | sample |
| `DEBOUNCE` | float | rw | s | configured parameter 0 .. 2 |
| `IND:RED:ACK` | float | ro | % | driver ack |
| `IND:GREEN:ACK` | float | ro | % | driver ack |

## Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 10. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

## Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Replay magnet approach/removal and bounce; count debounced events and update indicators. |
| invalid | Inject chatter, narrow pulses and invalid levels; document event versus polling limits. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Use the explicit proposed PV validation bounds; approve physical limits from the exact module before enabling its hardware backend. |
| stop | STOP requests the lesson-specific inactive state; verify acknowledgement deadline in simulation and later observe the physical state. Reconnect/restart requires explicit re-enable. |

## Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Operate the physical input several times; record observed polarity, event count and indicator relation.


# Case 11 U-slot photoelectric switch

B2 · GPIO digital input + indicator outputs

## Learning goal

Show raw/active/debounced states and event counter; distinguish input stop from indicator off.

## Principle and worked example

A U-slot switch compares transmitted light with a receiver threshold. Blocking the slot changes a digital state. Pulse counting requires a documented minimum pulse width and event-rate limit; the module alone does not establish object speed or position.

## Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified U-slot photoelectric switch module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

## Source and inspection

Source reference: `11.U 型光电传感器实验.ipynb`. Original source SHA256:

`fe3c71e88aa0ffa03519ac70b4e9580bad65fa0274a3b4e6076a79c5ddf8cbef`

Signal GPIO17; red GPIO18, green GPIO27; Button default pull-up must be confirmed.

- Input device is not explicitly closed by source cleanup; indicator-only cleanup requires review.

## Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | 17, 18, 27 |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | Not explicitly recorded |

Verify module signal polarity, pull-up/down, supply and indicator resistors; reserve all three pins.

## PV reference {#pv-reference}

SIM: `TRAIN:SIM:KIT:11:`  HW: `TRAIN:HW:KIT:11:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `BLOCKED:STATE` | enum | ro |  | sample |
| `EVENT:COUNT` | integer | ro | count | sample |
| `DEBOUNCE` | float | rw | s | configured parameter 0 .. 2 |
| `IND:RED:ACK` | float | ro | % | driver ack |
| `IND:GREEN:ACK` | float | ro | % | driver ack |

## Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 11. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

## Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Replay blocked/clear polarity; count debounced events and update indicators. |
| invalid | Inject chatter, narrow pulses and invalid levels; document event versus polling limits. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Use the explicit proposed PV validation bounds; approve physical limits from the exact module before enabling its hardware backend. |
| stop | STOP requests the lesson-specific inactive state; verify acknowledgement deadline in simulation and later observe the physical state. Reconnect/restart requires explicit re-enable. |

## Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Operate the physical input several times; record observed polarity, event count and indicator relation.


# Case 12 ADC conversion module

B3 · SPI MCP3008 + GPIO

## Learning goal

Derive voltage from measured reference, not an assumed 3.3 V; document code endpoint convention.

## Principle and worked example

MCP3008 has a native 10-bit conversion, but this teaching simulator uses a source-style 0 through 255 fixture scale. For this fixture, normalized value = code / 255 and ideal voltage = code × Vref / 255. Code 128 at a configured 3.3 V reference gives about 1.656 V. A future native 10-bit reader instead uses 0 through 1023 and denominator 1023. Keep the representation explicit; reference error, input range and source impedance require physical verification.

## Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified ADC conversion module module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

## Source and inspection

Source reference: `12.ADC模数转换模块实验.ipynb`. Original source SHA256:

`831dc560f28c511f91a8042a02e35d4c0cad3c8c1efecbb4cfbb6e37ad70223f`

MCP3008(channel=0), PWMLED(17), direct normalized input-to-duty link.

- No additional defect established in this static pass; this is not a correctness certificate.

## Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | 17 |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | 0 |

Verify exact analog module, supply/output swing, ADC reference and shared SPI/chip-select; allocate channels instead of reusing ch0 across simultaneous lessons.

## PV reference {#pv-reference}

SIM: `TRAIN:SIM:KIT:12:`  HW: `TRAIN:HW:KIT:12:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `ADC:RAW` | integer | ro | count | sample |
| `ADC:NORM` | float | ro | 1 | sample |
| `ADC:VREF` | float | rw | V | configured parameter 0.1 .. 5 |
| `LED:DUTY:ACK` | float | ro | % | driver ack |

## Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 12. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

## Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | sweep ADC endpoints and midscale |
| invalid | Reject raw beyond ADC resolution and invalid normalized values. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Use the explicit proposed PV validation bounds; approve physical limits from the exact module before enabling its hardware backend. |
| stop | STOP requests the lesson-specific inactive state; verify acknowledgement deadline in simulation and later observe the physical state. Reconnect/restart requires explicit re-enable. |

## Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Apply verified reference/midscale input and compare raw code, normalized value and LED duty.


# Case 13 Rain detector

B3 · SPI MCP3008 + GPIO

## Learning goal

Include electrode corrosion/cleaning, raw scaling and comparator adjustment.

## Principle and worked example

A rain board often exposes analog response and a comparator output. Compare raw ADC code with the digital threshold. Moisture, contamination and electrode corrosion alter the response; an uncalibrated raw code is not rainfall amount or a reliable leak alarm.

## Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified Rain detector module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

## Source and inspection

Source reference: `13.雨滴探测传感器实验.ipynb`. Original source SHA256:

`d00861f71120faf2b01e1f14fdfa60acd1d4675204c2a385ecb9ef6fea5dffe3`

DO Button(17), MCP3008 ch0 mapped 0..100, sample 0.2 s.

- No additional defect established in this static pass; this is not a correctness certificate.

## Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | 17 |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | 0 |

Verify exact analog module, supply/output swing, ADC reference and shared SPI/chip-select; allocate channels instead of reusing ch0 across simultaneous lessons.

## PV reference {#pv-reference}

SIM: `TRAIN:SIM:KIT:13:`  HW: `TRAIN:HW:KIT:13:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `ADC:RAW` | integer | ro | count | sample |
| `ADC:NORM` | float | ro | 1 | sample |
| `ADC:VREF` | float | rw | V | configured parameter 0.1 .. 5 |
| `RAIN:DIGITAL` | enum | ro |  | sample |

## Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 13. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

## Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | dry/wet trend and digital threshold |
| invalid | Reject NaN; compare inconsistent analog/digital signals. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Reject invalid acquisition settings; no actuator limit test for this input-only lesson. |
| stop | Not an actuator lesson; pausing acquisition marks quality PAUSED and preserves the last sample timestamp. |

## Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Observe repeatable dry/wet change and comparator setting; do not label percent as calibrated rainfall.


# Case 14 PS2 joystick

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

## PV reference {#pv-reference}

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


# Case 15 Potentiometer

B3 · SPI MCP3008 + GPIO

## Learning goal

Show three potentiometer terminals, wiper and reference supply.

## Principle and worked example

A potentiometer forms an adjustable divider. With a high-impedance ADC input, wiper voltage ideally tracks position between the end terminals. Mapping normalized ADC value to LED duty is a teaching transfer function; loading, taper and endpoint resistance can make the physical response nonlinear.

## Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified Potentiometer module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

## Source and inspection

Source reference: `15.电位器传感器实验.ipynb`. Original source SHA256:

`f1c3b3e3209c4ebca46ddffcbb22ba3ad4b2904aade8406ba4ad54164dbe6b01`

MCP3008 ch0; printed normalized*1000; PWMLED GPIO17; 0.5 s.

- No additional defect established in this static pass; this is not a correctness certificate.

## Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | 17 |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | 0 |

Verify exact analog module, supply/output swing, ADC reference and shared SPI/chip-select; allocate channels instead of reusing ch0 across simultaneous lessons.

## PV reference {#pv-reference}

SIM: `TRAIN:SIM:KIT:15:`  HW: `TRAIN:HW:KIT:15:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `ADC:RAW` | integer | ro | count | sample |
| `ADC:NORM` | float | ro | 1 | sample |
| `ADC:VREF` | float | rw | V | configured parameter 0.1 .. 5 |
| `LED:DUTY:ACK` | float | ro | % | driver ack |

## Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 15. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

## Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | monotonic sweep and LED duty |
| invalid | Inject wiper disconnection, endpoints and invalid reference. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Use the explicit proposed PV validation bounds; approve physical limits from the exact module before enabling its hardware backend. |
| stop | STOP requests the lesson-specific inactive state; verify acknowledgement deadline in simulation and later observe the physical state. Reconnect/restart requires explicit re-enable. |

## Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Measure endpoint and midpoint voltages and observe monotonicity.


# Case 16 Analog Hall sensor

B3 · SPI MCP3008

## Learning goal

Explain midpoint offset, hysteresis and why raw code is not magnetic-field units.

## Principle and worked example

A linear Hall sensor has a baseline output and shifts with magnetic-field polarity and strength. Use a neutral band and hysteresis to avoid threshold chatter. The lesson labels relative pole response; tesla or gauss requires the exact sensitivity, supply dependence and calibration.

## Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified Analog Hall sensor module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

## Source and inspection

Source reference: `16.模拟霍尔传感器实验.ipynb`. Original source SHA256:

`e6075d2aa755c5054864b1ca34bf26dc53dd8046c2b7dbcd92ef2c3c862cdf31`

MCP3008 ch0; scaled 0..255; source neutral test 129..137, <128 or >138 other states.

- Source can leave makerobo_tmp unset at exactly128/138; destroy() undefined; pole comments/labels inconsistent.

## Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | Not explicitly recorded |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | 0 |

Verify exact analog module, supply/output swing, ADC reference and shared SPI/chip-select; allocate channels instead of reusing ch0 across simultaneous lessons.

## PV reference {#pv-reference}

SIM: `TRAIN:SIM:KIT:16:`  HW: `TRAIN:HW:KIT:16:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `ADC:RAW` | integer | ro | count | sample |
| `ADC:NORM` | float | ro | 1 | sample |
| `ADC:VREF` | float | rw | V | configured parameter 0.1 .. 5 |
| `POLE:RELATIVE` | enum | ro |  | sample |
| `HYSTERESIS` | float | rw | count | configured parameter 0 .. 127 |

## Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 16. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

## Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | neutral and opposite magnet orientations |
| invalid | Exercise 127,128,129,137,138,139 and hysteresis. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Reject invalid acquisition settings; no actuator limit test for this input-only lesson. |
| stop | Not an actuator lesson; pausing acquisition marks quality PAUSED and preserves the last sample timestamp. |

## Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Observe polarity with identified magnet orientation; label result relative until calibrated.


# Case 17 Analog temperature / thermistor

B3 · SPI MCP3008 + GPIO

## Learning goal

Show divider orientation, equation, constants and uncertainty; comparator is separate.

## Principle and worked example

A thermistor divider converts resistance to voltage. For a verified divider topology, the beta model is 1/T = 1/T0 + ln(R/R0)/B, where temperatures are kelvin. End codes causing zero or infinite resistance must be invalid. R0, T0, B, divider orientation and self-heating must be known before reporting physical degrees Celsius.

## Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified Analog temperature / thermistor module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

## Source and inspection

Source reference: `17.模拟温度传感器实验.ipynb`. Original source SHA256:

`32980aca4ac0e8014260a337f2eae5ba3b0f5ca4f73e4acdc06c0a9b543e05a9`

MCP3008 ch0 + DO17; source assumes 3.3 V, 10 kohm, beta3950, reference25 C; 0.2 s.

- ADC endpoints cause division/log singularities; source constants and divider orientation need physical verification.

## Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | 17 |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | 0 |

Verify exact analog module, supply/output swing, ADC reference and shared SPI/chip-select; allocate channels instead of reusing ch0 across simultaneous lessons.

## PV reference {#pv-reference}

SIM: `TRAIN:SIM:KIT:17:`  HW: `TRAIN:HW:KIT:17:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `ADC:RAW` | integer | ro | count | sample |
| `ADC:NORM` | float | ro | 1 | sample |
| `ADC:VREF` | float | rw | V | configured parameter 0.1 .. 5 |
| `THERMISTOR:DIGITAL` | enum | ro |  | sample |
| `TEMP` | float | ro | degC | sample |
| `THERMISTOR:BETA` | float | rw | K | configured parameter 100 .. 10000 |
| `THERMISTOR:R0` | float | rw | ohm | configured parameter 1 .. 1000000 |
| `THERMISTOR:T0` | float | rw | degC | configured parameter -100 .. 200 |

## Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 17. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

## Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | known divider resistances produce temperatures |
| invalid | Test ADC0/1 before logarithm/division, invalid beta and missing calibration. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Reject invalid acquisition settings; no actuator limit test for this input-only lesson. |
| stop | Not an actuator lesson; pausing acquisition marks quality PAUSED and preserves the last sample timestamp. |

## Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Compare against a reference thermometer at several steady conditions with approved tolerances.


# Case 18 Sound sensor

B4 · SPI MCP3008

## Learning goal

Distinguish analog envelope/amplitude and event counts from acoustic sound pressure.

## Principle and worked example

A sound teaching module outputs a microphone-derived voltage. Threshold crossings can illustrate event detection. Without calibrated microphone sensitivity, bandwidth and RMS processing, ADC codes cannot be presented as decibels or sound pressure level.

## Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified Sound sensor module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

## Source and inspection

Source reference: `18.声音传感器模块实验.ipynb`. Original source SHA256:

`5f73e49e3591c53be1428411de4fdb2e177cea738af81ec900dea5684d2cfd44`

MCP3008 ch0 to 0..255; source increments count when nonzero and <100; sleeps only for nonzero.

- Count is per sample below threshold, not sound-event edges; zero input has no sleep; comment threshold80 differs from code100.

## Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | Not explicitly recorded |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | 0 |

Verify exact analog module, supply/output swing, ADC reference and shared SPI/chip-select; allocate channels instead of reusing ch0 across simultaneous lessons.

## PV reference {#pv-reference}

SIM: `TRAIN:SIM:KIT:18:`  HW: `TRAIN:HW:KIT:18:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `ADC:RAW` | integer | ro | count | sample |
| `ADC:NORM` | float | ro | 1 | sample |
| `ADC:VREF` | float | rw | V | configured parameter 0.1 .. 5 |
| `EVENT:COUNT` | integer | ro | count | sample |
| `THRESHOLD` | float | rw | count | configured parameter 0 .. 255 |

## Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 18. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

## Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | baseline, pulse and sustained signal |
| invalid | Test zero input CPU-rate bound and threshold crossing without multiple event counts. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Reject invalid acquisition settings; no actuator limit test for this input-only lesson. |
| stop | Not an actuator lesson; pausing acquisition marks quality PAUSED and preserves the last sample timestamp. |

## Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Observe response to repeatable sound without claiming calibrated dB.


# Case 19 Photoresistor

B4 · SPI MCP3008

## Learning goal

Show divider polarity and raw-versus-calibrated units.

## Principle and worked example

A photoresistor changes resistance with illumination and is normally read through a divider. Compare dark, intermediate and bright synthetic inputs. Response is nonlinear and spectrum-dependent, so raw ADC values remain raw rather than lux until calibrated against a suitable reference.

## Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified Photoresistor module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

## Source and inspection

Source reference: `19.光敏传感器实验.ipynb`. Original source SHA256:

`e6ecb553063fcab35b3073db08233ac0980b2556bf42af483f52a076b6bbda8a`

MCP3008 ch0 to 0..255, 0.2 s.

- No additional defect established in this static pass; this is not a correctness certificate.

## Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | Not explicitly recorded |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | 0 |

Verify exact analog module, supply/output swing, ADC reference and shared SPI/chip-select; allocate channels instead of reusing ch0 across simultaneous lessons.

## PV reference {#pv-reference}

SIM: `TRAIN:SIM:KIT:19:`  HW: `TRAIN:HW:KIT:19:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `ADC:RAW` | integer | ro | count | sample |
| `ADC:NORM` | float | ro | 1 | sample |
| `ADC:VREF` | float | rw | V | configured parameter 0.1 .. 5 |

## Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 19. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

## Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | covered-to-illuminated trend |
| invalid | Test saturation and reversed divider polarity. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Reject invalid acquisition settings; no actuator limit test for this input-only lesson. |
| stop | Not an actuator lesson; pausing acquisition marks quality PAUSED and preserves the last sample timestamp. |

## Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Observe dark/ambient/bright raw response; calibrate separately before claiming lux.


# Case 20 Flame detector teaching input

B4 · SPI MCP3008 + GPIO

## Learning goal

Explain spectral response, threshold and teaching-only alarm wording.

## Principle and worked example

A flame teaching module responds to a limited optical band and may expose an analog value plus threshold output. Use synthetic input for this lesson. Raw response does not establish flame presence, fire protection or an instrument safety function.

## Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified Flame detector teaching input module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

## Source and inspection

Source reference: `20.火焰报警实验.ipynb`. Original source SHA256:

`137043e8544bbfeb7381da0f020ef9ace3c7c881ab36390443f7734bd4eba34c`

DO17 + MCP3008 ch0 to0..255; source loop0.2s.

- Writes status instead of makerobo_status, so prior state is not updated correctly.

## Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | 17 |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | 0 |

Verify exact analog module, supply/output swing, ADC reference and shared SPI/chip-select; allocate channels instead of reusing ch0 across simultaneous lessons.

## PV reference {#pv-reference}

SIM: `TRAIN:SIM:KIT:20:`  HW: `TRAIN:HW:KIT:20:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `ADC:RAW` | integer | ro | count | sample |
| `ADC:NORM` | float | ro | 1 | sample |
| `ADC:VREF` | float | rw | V | configured parameter 0.1 .. 5 |
| `FLAME:DIGITAL` | enum | ro |  | sample |

## Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 20. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

## Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | analog trend and comparator events |
| invalid | Detect mismatch, saturation and repeated-state logging. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Reject invalid acquisition settings; no actuator limit test for this input-only lesson. |
| stop | Not an actuator lesson; pausing acquisition marks quality PAUSED and preserves the last sample timestamp. |

## Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Use an appropriate controlled optical stimulus and record raw/comparator response; no safety-system acceptance.


# Case 21 Smoke / gas module teaching input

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

## PV reference {#pv-reference}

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


# Case 22 IR remote decoding and RGB

B6 · LIRC receiver + GPIO RGB

## Learning goal

Include receiver wiring, capture/mapping workflow and output polarity.

## Principle and worked example

An IR receiver turns optical modulation into decoded key frames. A key map assigns known frames to actions and repeat frames must be distinguished from new key presses. Unknown or partial frames should not execute an output command.

## Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified IR remote decoding and RGB module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

## Source and inspection

Source reference: `22.红外遥控器控制.ipynb`. Original source SHA256:

`cfe2eed4bd9a9a8cb7258c447abfe9848dcc64e002dac1c06f8da4428a30f4e9`

pylirc config /etc/lirc/conf; receiver pin not stated; RGB18/19/20; inverse mapping100/20/0.

- External LIRC configuration and receiver pin are not supplied by this notebook.

## Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | 18, 19, 20 |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | Not explicitly recorded |

Identify receiver model/pin/interface and keymap; verify RGB polarity; do not import host /etc paths.

## PV reference {#pv-reference}

SIM: `TRAIN:SIM:KIT:22:`  HW: `TRAIN:HW:KIT:22:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `KEY` | string | ro |  | sample |
| `REPEAT:COUNT` | integer | ro | count | sample |
| `KEY:MAP:LOAD` | string | wo |  | command ASCII ≤39 chars |
| `RGB:ACK` | float_array | ro | % | driver ack |

## Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 22. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

## Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Replay known keys and repeats; update matching channel once per configured action. |
| invalid | Unknown/truncated keys and held-key repeat do not trigger unbounded actions. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Use the explicit proposed PV validation bounds; approve physical limits from the exact module before enabling its hardware backend. |
| stop | STOP requests the lesson-specific inactive state; verify acknowledgement deadline in simulation and later observe the physical state. Reconnect/restart requires explicit re-enable. |

## Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Capture actual remote keycodes, verify held-key behavior and measured indicator response.


# Case 23 Touch switch

B2 · GPIO digital input + indicator outputs

## Learning goal

Show raw/active/debounced states and event counter; distinguish input stop from indicator off.

## Principle and worked example

A capacitive touch board compares a sensing electrode with a threshold. Exercise stable touch, release and chatter. The binary state depends on module mode, grounding and environment; it is not a calibrated capacitance or force measurement.

## Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified Touch switch module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

## Source and inspection

Source reference: `23.触摸开关传感器实验.ipynb`. Original source SHA256:

`9fefcd30ceae2cbb938b43807bdf0b4c879826cf4cadb96853daab6c6521f833`

Signal GPIO17; red GPIO18, green GPIO27; pull_up=False.

- Input device is not explicitly closed by source cleanup; indicator-only cleanup requires review.

## Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | 17, 18, 27 |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | Not explicitly recorded |

Verify module signal polarity, pull-up/down, supply and indicator resistors; reserve all three pins.

## PV reference {#pv-reference}

SIM: `TRAIN:SIM:KIT:23:`  HW: `TRAIN:HW:KIT:23:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `TOUCH:STATE` | enum | ro |  | sample |
| `EVENT:COUNT` | integer | ro | count | sample |
| `DEBOUNCE` | float | rw | s | configured parameter 0 .. 2 |
| `IND:RED:ACK` | float | ro | % | driver ack |
| `IND:GREEN:ACK` | float | ro | % | driver ack |

## Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 23. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

## Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Replay touch/release and startup state; count debounced events and update indicators. |
| invalid | Inject chatter, narrow pulses and invalid levels; document event versus polling limits. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Use the explicit proposed PV validation bounds; approve physical limits from the exact module before enabling its hardware backend. |
| stop | STOP requests the lesson-specific inactive state; verify acknowledgement deadline in simulation and later observe the physical state. Reconnect/restart requires explicit re-enable. |

## Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Operate the physical input several times; record observed polarity, event count and indicator relation.


# Case 24 Ultrasonic range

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

## PV reference {#pv-reference}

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


# Case 25 DS18B20 temperature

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

## PV reference {#pv-reference}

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


# Case 26 Rotary encoder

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

## PV reference {#pv-reference}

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


# Case 27 DHT11 temperature/humidity

B5 · GPIO DHT timing

## Learning goal

Explain minimum sample interval, retry counts and sample validity.

## Principle and worked example

DHT11 provides a timed digital temperature and humidity frame. Respect the model-specific minimum reading interval, validate the frame and retain failure counts. A last valid value must be labelled stale when it ages; an old value must not look like a new successful measurement.

## Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified DHT11 temperature/humidity module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

## Source and inspection

Source reference: `27.湿度传感器检测实验.ipynb`. Original source SHA256:

`aef3bab5dd1fc25394c06f0a5c797e2ffb8bbcb55581dd92871c279abb37b672`

adafruit_dht.DHT11(board.D17), interval2s; RuntimeError retried.

- Exception handler references undefined dhtDevice instead of makerobo_dhtDevice; shutdown cleanup missing.

## Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | 17 |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | Not explicitly recorded |

Verify DHT11 identity, supply/logic, pull-up and library timing support on exact Pi/OS.

## PV reference {#pv-reference}

SIM: `TRAIN:SIM:KIT:27:`  HW: `TRAIN:HW:KIT:27:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `TEMP` | float | ro | degC | sample |
| `HUMIDITY` | float | ro | %RH | sample |
| `READ:FAILURES` | integer | ro | count | sample |

## Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 27. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

## Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Valid temperature/humidity samples and transient-retry recovery. |
| invalid | Checksum/timing error, impossible humidity and sample-too-fast requests retain invalid quality. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Reject invalid acquisition settings; no actuator limit test for this input-only lesson. |
| stop | Not an actuator lesson; pausing acquisition marks quality PAUSED and preserves the last sample timestamp. |

## Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Compare with reference under stable conditions using datasheet-based tolerances and observe disconnect recovery.


# Case 28 IR obstacle switch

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

## PV reference {#pv-reference}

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


# Case 29 I2C LCD1602

B5 · I2C LCD backpack

## Learning goal

Show row/column limits, character encoding and physical observation field.

## Principle and worked example

An LCD1602 accepts two rows with a limited character repertoire through an I2C backpack. Validate row length and encoding before updating. A transport acknowledgement does not prove the visible display matches the text; address, contrast, backlight supply and controller mapping require inspection.

## Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified I2C LCD1602 module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

## Source and inspection

Source reference: `29.I2C LCD1602液晶显示实验.ipynb`. Original source SHA256:

`953d14dda6118bcccc32b329918301a1dae40e0d8cbc3342a9f85223066eba02`

LCD1602 helper SMBus1, address0x27, backlight1,16-character rows, source scroll0.8s.

- No additional defect established in this static pass; this is not a correctness certificate.

## Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | Not explicitly recorded |
| I2C addresses observed in source | 0x27 |
| ADC channels observed in source | Not explicitly recorded |

Verify backpack chip/address/voltage, pull-up rail, LCD contrast and character ROM; do not assume Chinese glyph support.

## PV reference {#pv-reference}

SIM: `TRAIN:SIM:KIT:29:`  HW: `TRAIN:HW:KIT:29:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `TEXT:ROW1` | string | rw |  | configured parameter ASCII ≤39 chars; row ≤16 |
| `TEXT:ROW2` | string | rw |  | configured parameter ASCII ≤39 chars; row ≤16 |
| `CLEAR` | enum | wo |  | command 0 .. 1 |
| `TEXT:ACK` | string | ro |  | driver ack |
| `SCROLL:PERIOD` | float | rw | s | configured parameter 0.05 .. 10 |

## Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 29. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

## Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Write both rows, clear and scroll deterministic text with defined padding. |
| invalid | Overlength/non-supported characters, NACK and bus recovery; define reject/truncate policy. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Use the explicit proposed PV validation bounds; approve physical limits from the exact module before enabling its hardware backend. |
| stop | STOP requests the lesson-specific inactive state; verify acknowledgement deadline in simulation and later observe the physical state. Reconnect/restart requires explicit re-enable. |

## Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Operator observes text/backlight and clear; I2C ACK is not proof of visible characters.


# Case 30 BMP280 pressure/temperature

B5 · I2C BMP280

## Learning goal

Explain hPa conversion, reference atmosphere and altitude assumptions.

## Principle and worked example

BMP280 uses device calibration coefficients to compensate pressure and temperature. A common derived-altitude approximation is h = 44330 × [1 − (p/p0)^0.1903] metres. It assumes a reference atmosphere and p0; weather changes can shift derived altitude without motion. Pressure and derived altitude must remain distinct.

## Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified BMP280 pressure/temperature module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

## Source and inspection

Source reference: `30.BMP280气压传感器实验.ipynb`. Original source SHA256:

`445c62172c316e03faa8b25ef67d6b1b3c7717ee0739be717718189e15983e7e`

board.I2C(),explicit0x76; sea_level_pressure1013.25hPa;2s samples.

- No additional defect established in this static pass; this is not a correctness certificate.

## Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | Not explicitly recorded |
| I2C addresses observed in source | 0x76 |
| ADC channels observed in source | Not explicitly recorded |

Verify BMP280 rather than BME280, address strap, bus voltage and pressure-port condition.

## PV reference {#pv-reference}

SIM: `TRAIN:SIM:KIT:30:`  HW: `TRAIN:HW:KIT:30:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `TEMP` | float | ro | degC | sample |
| `PRESSURE` | float | ro | hPa | sample |
| `ALTITUDE:DERIVED` | float | ro | m | sample |
| `SEA_LEVEL_PRESSURE` | float | rw | hPa | configured parameter 800 .. 1200 |

## Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 30. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

## Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Pressure changes with recalculated altitude and configurable reference pressure. |
| invalid | Invalid pressure/reference, NACK and stale samples invalidate derived altitude. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Reject invalid acquisition settings; no actuator limit test for this input-only lesson. |
| stop | Not an actuator lesson; pausing acquisition marks quality PAUSED and preserves the last sample timestamp. |

## Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Compare pressure/temperature with a suitable reference at stable conditions; altitude remains derived.


# Case 31 MPU6050 acceleration/gyro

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

## PV reference {#pv-reference}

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


# Case 32 DS1307 real-time clock

B5 · I2C DS1307

## Learning goal

Explain UTC/local display, explicit write operation, readback and backup behavior.

## Principle and worked example

A real-time clock retains time using a backup supply. Separate reading time from setting time: RTC:SET:UTC stages a value and RTC:APPLY explicitly applies it. Importing code or reopening a configuration must not set the clock. The 0x68 default address requires a bus allocation if MPU6050 is also present.

## Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified DS1307 real-time clock module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

## Source and inspection

Source reference: `32.DS1307实时时钟模块实验.ipynb`. Original source SHA256:

`91d4d9d15f2145ff45eaf89b2a74e5c5a89a320febae4adc52a3416c82ce56de`

SDL_DS1307 bus1 address0x68; write_now() runs at top level; reads every10s.

- Import unconditionally writes the RTC; mixes local-time write/display and utcnow bookkeeping; private helper methods used.

## Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | Not explicitly recorded |
| I2C addresses observed in source | 0x68 |
| ADC channels observed in source | Not explicitly recorded |

Verify backup cell/module, pull-up voltage and timezone convention; resolve MPU6050 address0x68 conflict.

## PV reference {#pv-reference}

SIM: `TRAIN:SIM:KIT:32:`  HW: `TRAIN:HW:KIT:32:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `RTC:UTC` | string | ro |  | sample |
| `RTC:OFFSET` | float | ro | s | sample |
| `RTC:SET:UTC` | string | rw |  | requested value ASCII ≤39 chars |
| `RTC:APPLY` | enum | wo |  | command 0 .. 1 |
| `RTC:SET:ACK` | string | ro |  | driver ack |

## Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 32. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

## Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Read without writing; explicitly stage/apply a UTC set and verify readback. |
| invalid | Invalid calendar/BCD, clock halt, battery-loss model and timezone offset errors; restart must not set clock. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Use the explicit proposed PV validation bounds; approve physical limits from the exact module before enabling its hardware backend. |
| stop | STOP requests the lesson-specific inactive state; verify acknowledgement deadline in simulation and later observe the physical state. Reconnect/restart requires explicit re-enable. |

## Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Record reference time, rollover, explicit set, drift interval and power-cycle retention.


# Case 33 Line-tracking switch

B4 · GPIO digital input

## Learning goal

Explain reflectance, polarity and threshold rather than absolute colour detection.

## Principle and worked example

A line tracker converts surface reflectance into a thresholded state. Keep raw polarity and logical line state explicit. The threshold changes with surface, sensor height and ambient light; a single binary detector does not establish lateral position or a complete navigation system.

## Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified Line-tracking switch module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

## Source and inspection

Source reference: `33.循迹传感器实验.ipynb`. Original source SHA256:

`4801a189a1999ba925fb3fa8ef301475073dc1b5948d8c9c745dca16a9a6a0b9`

Button17 pull_up=True,0.2s; code labels active white and inactive black.

- No additional defect established in this static pass; this is not a correctness certificate.

## Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | 17 |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | Not explicitly recorded |

Verify black/white mapping at actual height and illumination; no universal colour polarity.

## PV reference {#pv-reference}

SIM: `TRAIN:SIM:KIT:33:`  HW: `TRAIN:HW:KIT:33:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `LINE:STATE` | enum | ro |  | sample |
| `RAW:STATE` | enum | ro |  | sample |
| `DEBOUNCE` | float | rw | s | configured parameter 0 .. 2 |

## Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 33. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

## Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Known white/black transitions with explicit polarity configuration. |
| invalid | Chatter, unknown reflectance and reversed polarity. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Reject invalid acquisition settings; no actuator limit test for this input-only lesson. |
| stop | Not an actuator lesson; pausing acquisition marks quality PAUSED and preserves the last sample timestamp. |

## Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Observe actual black/white surfaces and capture threshold/height settings.


# Case 34 UART RFID reader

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

## PV reference {#pv-reference}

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


# Case 35 DC motor / fan

B7 · GPIO motor-driver inputs

## Learning goal

Show power/logic separation, reversal interlock, output ramp and absent speed measurement.

## Principle and worked example

A DC motor or fan needs a rated driver and separate power budget where required. Duty request and a direction command are not measured shaft speed. Use a finite ramp and explicit stop; inspect driver truth table, coast/brake behavior and inductive protection before physical operation.

## Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified DC motor / fan module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

## Source and inspection

Source reference: `35.直流电机风扇模块实验.ipynb`. Original source SHA256:

`6bcdb927ff698a45f8435856886a69e1a15c218ff4421ef080e4e40201497dd7`

Motor forward17/backward18/enable19; forward/STOP/reverse/STOP each5s.

- No additional defect established in this static pass; this is not a correctness certificate.

## Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | 17, 18, 19 |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | Not explicitly recorded |

Verify driver topology, motor/supply rating, common ground, protection, enable polarity and reversal behavior; GPIO cannot drive the motor directly.

## PV reference {#pv-reference}

SIM: `TRAIN:SIM:KIT:35:`  HW: `TRAIN:HW:KIT:35:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `SPEED:SET` | float | rw | % | requested value -100 .. 100 |
| `SPEED:ACK` | float | ro | % | driver ack |
| `DIRECTION` | enum | ro |  | driver ack |
| `RAMP:TIME` | float | rw | s | configured parameter 0.05 .. 60 |

## Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 35. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

## Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Bounded ramp, stop and reversal with explicit dead time. |
| invalid | Reject speed beyond bounds, conflicting direction and re-enable on reconnect; stalled-rotor model is explicit. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Use the explicit proposed PV validation bounds; approve physical limits from the exact module before enabling its hardware backend. |
| stop | STOP requests the lesson-specific inactive state; verify acknowledgement deadline in simulation and later observe the physical state. Reconnect/restart requires explicit re-enable. |

## Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Observe rotation direction and stop; measure supply/current as approved; RPM requires added tachometer rather than command echo.


# Case 36 Geared stepper motor

B7 · GPIO four-coil driver

## Learning goal

Explain requested versus physical steps, gear approximation, bounded moves and coil policy.

## Principle and worked example

A stepper driver applies a sequence of coil states. Commanded steps represent issued transitions; they do not prove position when steps can be missed. Angle per command depends on motor steps, drive sequence and gearbox ratio. Every move needs finite length and cancellation, with coil shutdown behavior documented.

## Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified Geared stepper motor module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

## Source and inspection

Source reference: `36.步进电机驱动模块实验.ipynb`. Original source SHA256:

`fa371c96b34aaef80aba6d70a16d2b4def9e61e362efac107baf4b0f3c8d8ec3`

Pins17/18/19/20; source300rpm,32 internal steps*64 reduction=2048 requested output steps; helper blocks in step().

- Infinite repeated moves; no motor cleanup; helper blocks without cancel; direction labels/sign and300rpm need verification.

## Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | 17, 18, 19, 20 |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | Not explicitly recorded |

Verify motor/driver, coil order, gearing and achievable step rate; separately define stop coil-hold/de-energize policy; add limits/home only with actual hardware.

## PV reference {#pv-reference}

SIM: `TRAIN:SIM:KIT:36:`  HW: `TRAIN:HW:KIT:36:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `SPEED:SET` | float | rw | rpm | configured parameter 0 .. 120 |
| `MOVE:STEPS` | integer | rw | step | requested value -10000 .. 10000 |
| `MOVE:START` | enum | wo |  | command 0 .. 1 |
| `STEPS:COMMANDED` | integer | ro | step | inferred step count |
| `BUSY` | enum | ro |  | driver ack |

## Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 36. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

## Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Finite forward/reverse steps with bounded cancellation and logged commanded count. |
| invalid | Zero/negative/overspeed, excessive move length, stop during move and model missed steps; no inferred actual position. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Use the explicit proposed PV validation bounds; approve physical limits from the exact module before enabling its hardware backend. |
| stop | STOP requests the lesson-specific inactive state; verify acknowledgement deadline in simulation and later observe the physical state. Reconnect/restart requires explicit re-enable. |

## Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Observe known finite moves/direction and stop latency; verify gear ratio independently; measured position needs encoder/reference.


# Case 37 PIR motion indicator

B6 · GPIO PIR + RGB outputs

## Learning goal

Explain motion versus occupancy, warm-up and configurable delay.

## Principle and worked example

A PIR module detects changes in thermal radiation over its sensing pattern. Warmup and retrigger timing affect the digital output. A motion indication is not a count of people or a measured temperature; teach warmup quality and accepted-event counting.

## Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified PIR motion indicator module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

## Source and inspection

Source reference: `37.PIR人热释电感应模块实验.ipynb`. Original source SHA256:

`2ceb6200e8dba4cfe1f903dd90fc3202a874325d22e00a3501bf6c6b852175d8`

MotionSensor17, RGB18/19/27; active yellow, inactive blue,loop0.1s.

- No additional defect established in this static pass; this is not a correctness certificate.

## Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | 17, 18, 19, 27 |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | Not explicitly recorded |

Verify PIR supply/logic, warm-up, retrigger and sensitivity; its RGB pins differ from case2.

## PV reference {#pv-reference}

SIM: `TRAIN:SIM:KIT:37:`  HW: `TRAIN:HW:KIT:37:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `MOTION` | enum | ro |  | sample |
| `EVENT:COUNT` | integer | ro | count | sample |
| `WARMUP` | float | rw | s | configured parameter 0 .. 120 |
| `RGB:ACK` | float_array | ro | % | driver ack |

## Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 37. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

## Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Warm-up then motion/no-motion transitions with hold/retrigger model. |
| invalid | Warm-up and retrigger chatter do not become repeated presence counts; simulate stuck output. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Use the explicit proposed PV validation bounds; approve physical limits from the exact module before enabling its hardware backend. |
| stop | STOP requests the lesson-specific inactive state; verify acknowledgement deadline in simulation and later observe the physical state. Reconnect/restart requires explicit re-enable. |

## Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Record warm-up and detection/reset timing for controlled movement; absence is not proof of no person.


# Case 38 MAX30102 optical pulse teaching sensor

B8 · I2C MAX30102 FIFO

## Learning goal

Explain sample clock/window, two validity flags, raw versus derived outputs and educational scope.

## Principle and worked example

The helper identifies MAX30102 although a source filename says MAX30120. Red and IR FIFO samples are optical teaching waveforms. Any generated heart-rate or oxygen fields are synthetic demonstrations with validity flags held false; they are not physiological measurements. Keep raw waveforms and algorithm assumptions distinct.

## Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified MAX30102 optical pulse teaching sensor module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

## Source and inspection

Source reference: `38.MAX30120脉搏血氧及心率传感器实验.ipynb`. Original source SHA256:

`3aec8647580c706d83720672a6e0c12e8b24375ee2d801490fa758a57d62b4c1`

Title MAX30120 but helper MAX30102 bus1 addr0x57;15s run;100-sample window; hrcalc25Hz assumption, device100Hz/average4 configuration.

- MAX30120/MAX30102 naming mismatch; helper prints SpO2 without using valid_spo2; thread errors and timeout join are not surfaced robustly.

## Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | Not explicitly recorded |
| I2C addresses observed in source | 0x57 |
| ADC channels observed in source | Not explicitly recorded |

Resolve exact chip/model, power/logic and sample-rate/averaging correspondence; LED register limits need model-specific approval.

## PV reference {#pv-reference}

SIM: `TRAIN:SIM:KIT:38:`  HW: `TRAIN:HW:KIT:38:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `PPG:RED` | integer_array | ro | count | sample |
| `PPG:IR` | integer_array | ro | count | sample |
| `HEART_RATE:DEMO` | float | ro | beat/min | sample |
| `SPO2:DEMO` | float | ro | % | sample |
| `HR:VALID` | enum | ro |  | sample |
| `SPO2:VALID` | enum | ro |  | sample |
| `RUN:DURATION` | float | rw | s | configured parameter 0.1 .. 60 |
| `ACQ:STOP` | enum | wo |  | command 0 .. 1 |

## Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 38. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

## Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Use synthetic PPG with known period; preserve raw arrays and validity of each derived teaching metric. |
| invalid | No finger, saturation, short window, invalid algorithm flags, FIFO overflow and thread exception; shutdown must join or report failure. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Reject invalid acquisition settings; no actuator limit test for this input-only lesson. |
| stop | Not an actuator lesson; pausing acquisition marks quality PAUSED and preserves the last sample timestamp. |

## Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Verify identity and raw optical response; compare only educational waveform repeatability; no medical accuracy acceptance.


# Case 39 VL53L0X ToF range

B6 · I2C VL53L0X

## Learning goal

Show mm/m units, timing budget and validity rather than constant reliable max range.

## Principle and worked example

A VL53L0X estimates optical time-of-flight distance internally. Publish distance with the sensor range-status and timing budget. Out-of-range or failed measurements must not become valid zero distance. Reflectivity, ambient light, cover glass and exact carrier voltage affect later physical performance.

## Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified VL53L0X ToF range module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

## Source and inspection

Source reference: `39.VL53L0X ToF激光雷达距离传感器实验.ipynb`. Original source SHA256:

`52df51020c182e800edd6f2ee59a5dc8d9da7b2091c67e7ef5ad91ec8ebd8b56`

busio.I2C(board.SCL,board.SDA), library default address not explicit; printsmm every1s.

- No additional defect established in this static pass; this is not a correctness certificate.

## Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | Not explicitly recorded |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | Not explicitly recorded |

Verify module identity, bus voltage, dependency default address, XSHUT/address-change support and optical target constraints.

## PV reference {#pv-reference}

SIM: `TRAIN:SIM:KIT:39:`  HW: `TRAIN:HW:KIT:39:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `DISTANCE` | float | ro | mm | sample |
| `RANGE:STATUS` | enum | ro |  | sample |
| `TIMING:BUDGET` | float | rw | ms | configured parameter 20 .. 200 |

## Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 39. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

## Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Known ranges with explicit timing budget and status. |
| invalid | Out of range, low signal, status errors and bus loss must not retain fresh valid distance. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Reject invalid acquisition settings; no actuator limit test for this input-only lesson. |
| stop | Not an actuator lesson; pausing acquisition marks quality PAUSED and preserves the last sample timestamp. |

## Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Compare suitable targets at measured distances; record ambient/target conditions and status.


# Case 40 Two HT16K33 16x8 matrix backpacks

B8 · I2C HT16K33

## Learning goal

Provide editable pixel map and generated patterns, asset manifest and visual acceptance sheet.

## Principle and worked example

The inspected code addresses two HT16K33 16 by 8 matrix backpacks, despite a misleading 16 by 16 title. Define frame dimensions, bit order and device order before conversion. A frame acknowledgement proves accepted data only; LED orientation, brightness and visible pixels require physical observation.

## Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified Two HT16K33 16x8 matrix backpacks module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

## Source and inspection

Source reference: `40.16X16点阵模块显示实验.ipynb`. Original source SHA256:

`e0eb7678497158cb3acad503cfc30a18125d15f2fe444e865c8d9ff443052285`

Two MatrixBackpack16x8; first dependency-default address,second0x71; source refers undefined display;0.5s shifts;local image assets.

- Undefined display variable; notebook prose unrelated; title16x16 versus two16x8 needs assembly verification; external images required.

## Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | Not explicitly recorded |
| I2C addresses observed in source | 0x71 |
| ADC channels observed in source | Not explicitly recorded |

Verify two-board geometry/orientation, both addresses, voltage and current; identify image assets/licence and actual assembled16x16 arrangement.

## PV reference {#pv-reference}

SIM: `TRAIN:SIM:KIT:40:`  HW: `TRAIN:HW:KIT:40:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `FRAME:SET` | byte_array | rw | bit | requested value 32 bytes 0..255 |
| `BRIGHTNESS` | float | rw | % | configured parameter 0 .. 100 |
| `BLINK:RATE` | float | rw | Hz | configured parameter 0 .. 2 |
| `CLEAR` | enum | wo |  | command 0 .. 1 |
| `FRAME:ACK` | string | ro |  | driver ack |

## Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 40. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

## Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Generated test pattern, both halves, controlled shift, brightness and clear. |
| invalid | Wrong frame shape, missing asset, one-board NACK and invalid brightness/blink. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Use the explicit proposed PV validation bounds; approve physical limits from the exact module before enabling its hardware backend. |
| stop | STOP requests the lesson-specific inactive state; verify acknowledgement deadline in simulation and later observe the physical state. Reconnect/restart requires explicit re-enable. |

## Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Observe row/column orientation, both displays, brightness and clear; save physical image as observation.


# Case 41 Integrated temperature teaching system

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

## PV reference {#pv-reference}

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
