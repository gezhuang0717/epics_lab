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
