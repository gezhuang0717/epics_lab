# Complete EPICS Laboratory Manual

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

This book contains all75 topic manuals: eight operating guides,41 kit cases,three laboratory families with nine presets,three guided Studio projects,12 legacy server guides,and eight system/installation/purchasing/device guides. Begin with one saved virtual result,then follow the system-build chapter. Physical commissioning and source inspection have separate evidence. Missing source case3 remains an inventory gap.

## Contents

1. [Start Here: first saved experiment](#manual-start-here)
2. [Installation and environment setup](#manual-installation)
3. [Electronics, interfaces and EPICS fundamentals](#manual-fundamentals)
4. [Controls, operation, recording and analysis](#manual-operation-recording)
5. [Device, protocol and PV reference](#manual-reference)
6. [Developer, reproduction and release guide](#manual-developer)
7. [Troubleshooting and recovery](#manual-troubleshooting)
8. [Physical commissioning and maintenance](#manual-commissioning)
9. [Kit case 1: Dual-colour LED](#manual-kit-1)
10. [Kit case 2: RGB LED](#manual-kit-2)
11. [Kit case 4: Relay](#manual-kit-4)
12. [Kit case 5: Laser module output](#manual-kit-5)
13. [Kit case 6: Push button](#manual-kit-6)
14. [Kit case 7: Tilt switch](#manual-kit-7)
15. [Kit case 8: Vibration switch](#manual-kit-8)
16. [Kit case 9-1: Active buzzer](#manual-kit-9-1)
17. [Kit case 9-2: Passive tonal buzzer](#manual-kit-9-2)
18. [Kit case 10: Reed switch](#manual-kit-10)
19. [Kit case 11: U-slot photoelectric switch](#manual-kit-11)
20. [Kit case 12: ADC conversion module](#manual-kit-12)
21. [Kit case 13: Rain detector](#manual-kit-13)
22. [Kit case 14: PS2 joystick](#manual-kit-14)
23. [Kit case 15: Potentiometer](#manual-kit-15)
24. [Kit case 16: Analog Hall sensor](#manual-kit-16)
25. [Kit case 17: Analog temperature / thermistor](#manual-kit-17)
26. [Kit case 18: Sound sensor](#manual-kit-18)
27. [Kit case 19: Photoresistor](#manual-kit-19)
28. [Kit case 20: Flame detector teaching input](#manual-kit-20)
29. [Kit case 21: Smoke / gas module teaching input](#manual-kit-21)
30. [Kit case 22: IR remote decoding and RGB](#manual-kit-22)
31. [Kit case 23: Touch switch](#manual-kit-23)
32. [Kit case 24: Ultrasonic range](#manual-kit-24)
33. [Kit case 25: DS18B20 temperature](#manual-kit-25)
34. [Kit case 26: Rotary encoder](#manual-kit-26)
35. [Kit case 27: DHT11 temperature/humidity](#manual-kit-27)
36. [Kit case 28: IR obstacle switch](#manual-kit-28)
37. [Kit case 29: I2C LCD1602](#manual-kit-29)
38. [Kit case 30: BMP280 pressure/temperature](#manual-kit-30)
39. [Kit case 31: MPU6050 acceleration/gyro](#manual-kit-31)
40. [Kit case 32: DS1307 real-time clock](#manual-kit-32)
41. [Kit case 33: Line-tracking switch](#manual-kit-33)
42. [Kit case 34: UART RFID reader](#manual-kit-34)
43. [Kit case 35: DC motor / fan](#manual-kit-35)
44. [Kit case 36: Geared stepper motor](#manual-kit-36)
45. [Kit case 37: PIR motion indicator](#manual-kit-37)
46. [Kit case 38: MAX30102 optical pulse teaching sensor](#manual-kit-38)
47. [Kit case 39: VL53L0X ToF range](#manual-kit-39)
48. [Kit case 40: Two HT16K33 16x8 matrix backpacks](#manual-kit-40)
49. [Kit case 41: Integrated temperature teaching system](#manual-kit-41)
50. [Vacuum and gas](#manual-lab-vacuum)
51. [DC supply and current limit](#manual-lab-supply)
52. [Temperature controller](#manual-lab-thermal)
53. [Vacuum cycle: pump, leak, gas and recovery](#manual-project-vacuum_cycle)
54. [Voltage and current sweep with measured plateaus](#manual-project-supply_sweep)
55. [Thermal step, cooling disturbance and recovery](#manual-project-thermal_response)
56. [VACOM ATMIGRAF 100 pressure readout through Ethernet-RS232 bridge](#manual-server-mrtof_pressure)
57. [SPIG RF generator via external hprf driver and VXI-11](#manual-server-spigrf)
58. [RBD picoammeter CA server plus separate unverified VISA teslameter probe](#manual-server-teslameter)
59. [Trap RF generators via external hprf driver and VXI-11/GPIB](#manual-server-traprf)
60. [Collinear analog supplies/pressure and bidirectional steer-focus CA bridge](#manual-server-wago_collinear)
61. [Grounding hammer, door and HV request/interlock logic](#manual-server-wago_collinear_hammer)
62. [RFQ cooler/platform I/O, supplies, pressure and current conversion](#manual-server-wago_cooler)
63. [Frontend/SPIG/cave/switchyard vacuum, supplies and interlock logic](#manual-server-wago_frontend)
64. [Gas-recycling enable conditioned on exhaust/blower status](#manual-server-wago_igisol_gas_recycling)
65. [WAGO MR-TOF I/O, Spellman analog control, temperature and relay selection](#manual-server-wago_mrtof)
66. [Trap/platform/extraction I/O, steering and bend calculations](#manual-server-wago_trap)
67. [Offline/vertical beamline supply and vacuum definitions; startup missing](#manual-server-wago_vertical)
68. [From zero to a future EPICS laboratory](#manual-future-installation)
69. [Laboratory equipment, connections and supplier guide](#manual-purchasing)
70. [Build your first complete EPICS laboratory bench](#manual-system-build)
71. [WAGO from supply and terminals to measured I/O](#manual-device-wago)
72. [iseg and MPOD identification, cables and communication](#manual-device-iseg)
73. [Valves from coil and feedback to tested operation](#manual-device-valves)
74. [Pressure gauges, controllers, cables and valid measurements](#manual-device-gauges)
75. [Mass flow from gas specification to measured control](#manual-device-mass-flow)


## 1. Start Here: first saved experiment {#manual-start-here}

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

### Make your first saved experiment

1. On this Mac, keep PSSD connected. In Finder press Command Shift G and open the following directory. Double-click **Start_Lab_Studio.command** and keep its Terminal window open.

   ```text
   /Volumes/PSSD/codex/epics/releases/2026-10-25.1
   ```
2. In the Studio sidebar select the vacuum project. Choose **Quick preview** for the first run. Read its purpose and initial-state note. Quick preview shortens observation time; it uses the same plant equations and gains as Full experiment.
3. Click **Start simulation**. Wait for **SIM**, connected data, and fresh source values. Opening the program alone does not start the IOC.
4. Click **Enable outputs**, then **Run experiment**. Follow the current phase and plot: pump down, leak, leak recovery, admitted gas, gas recovery. Do not edit Manual controls during a guided run.
5. Wait for the experiment to reach its terminal state. Read any failed phase or stop acknowledgement before calling the run complete. The nominal holds exclude connection, acknowledgement, and settling time.
6. Click **Save experiment**, then **Open report**. Record the exact saved directory displayed by the program. In the report find project ID, profile, phase observations, plots, measured simulator samples, and final state. A save error is not a saved result.
7. Click **STOP all**, wait for disabled outputs and stop acknowledgement, then stop the simulation from the program. Open the saved report again. The report is a read-only record and sends no commands.

If data is already stale, a second instance owns the ports, or a phase reports a failure, use Troubleshooting below. Preserve the failure record. Try Full experiment only after you can find and reopen your first result.

### LED and button foundation

Aim for 5–10 minutes on this Mac. This is an estimated learning time, not a measured first-user result.
You will set two virtual LEDs, count one button press, save a report and stop the experiment.
You do not need to read the full handbook, understand Python or connect any electronics first.

#### Start here

The website is your reading guide. The separate desktop window runs the virtual experiment.
Clicking a lesson link in the website does not start a simulation.
This Mac already has the project dependencies installed. Keep the PSSD drive connected.
Use this release, `2026-10-25.1`; keep the earlier release as it is.

##### 1. Open the desktop — about one minute

**Do:** In Finder, press **Command–Shift–G**, paste the following folder and press Return:

```text
/Volumes/PSSD/codex/epics/releases/2026-10-25.1
```

Double-click **Start_First_Lesson.command**. A Terminal window may also appear; leave it open for now.
**Look for:** The EPICS Lab desktop and the lesson **L001**, combining cases **1** and **6**.
**If it does not appear:** Confirm the PSSD drive is mounted and the folder name matches. Use the Terminal fallback below if double-clicking fails.

##### 2. Start the virtual experiment — about one minute

**Do:** Keep **L001** selected and click **Start simulation** once. Allow a few seconds for connection.
**Look for:** **SIM** mode, connected/current data, two coloured LED circles and a large button count.
The count starts at **0** in a fresh simulation. The LEDs start inactive.
**If data is disconnected or stale:** Wait for a connection before continuing. Close a second training simulator if one is open; only one can use the training ports.

##### 3. Allow the virtual outputs — a few seconds

**Do:** Click **Enable outputs**.
**Look for:** The output state changes to enabled. The LED values remain zero until you request a setting.
**If it stays disabled:** Check that the simulation is connected. After a stop or restart, you must enable outputs again explicitly.

##### 4. Set the two LEDs — about one minute

**Do:** Click **Red 25%**, wait for its acknowledgement, then click **Green 75%**.
**Look for:** The red circle shows **25%** and the green circle **75%** in their **ACK** values.
The circles give a visual hint; use the numbers to compare the settings.
**If the ACK does not change:** Check enabled/connected status. A requested value alone does not show that the simulator accepted it.
If data becomes stale or disconnected, click **STOP**, stop/start the simulation, enable outputs and repeat this step.

##### 5. Count one press — about one minute

**Do:** Note the current large count. Click **Press + release once** once, then wait for the next update.
**Look for:** The count increases by **one**: normally **0 → 1**, or your noted count **N → N + 1**.
You do not need to hold down a key or connect a physical button.
**If the count does not increase:** Check that fresh connected data is arriving. Wait for the update before clicking again, so extra clicks do not confuse the result.
The on-screen checklist helps you see which first-lesson actions have been completed.

##### 6. Save and see your result — about two minutes

**Do:** While the LED acknowledgements still show **25% / 75%**, click **Save my first run** once.
**Look for:** A displayed full result-folder path. Now click **Open my result** to open the HTML report in your browser.
There is no folder-selection dialog. A new folder is created inside this release's `outputs` folder:

```text
/Volumes/PSSD/codex/epics/releases/2026-10-25.1/outputs/first-lesson-YYYYMMDD-HHMMSS-microseconds/
```

The date/time part is replaced by your actual save time. Use the exact path displayed in the desktop.
In the report, find the saved LED acknowledgements and button count. This is a saved record of simulation data.
**If the browser does not open:** Click **Open my result**, or use Finder's **Command–Shift–G** with the displayed folder path and double-click `report.html`.
**If saving reports an error:** Keep the desktop open, check that PSSD is available and has free space, then retry. Do not treat an error message as a saved result.

##### 7. Stop cleanly, then open the saved result — about one minute

**Do:** Click **STOP**. Wait for both LED acknowledgements to return to **0%** and outputs to become disabled.
Then click **Stop simulation**.
**Look for:** The virtual experiment stops; the result-folder path remains available.
Click **Open my result** to read the saved report again. Its recorded values remain the values saved in step 6.
**If an LED acknowledgement does not return to zero:** Check the connection/status message before claiming STOP was acknowledged. Stop the simulation and retain any error text.
Opening the report sends no device commands. The advanced **Reopen** action can load a saved folder for inspection later.

#### Only now: what did you learn?

**EPICS** is a toolkit that lets control panels and experiment equipment exchange named values and commands.
A **PV** (process variable) is one named value, such as LED duty or button count. You can leave the **Advanced PV table** hidden for this lesson.
An **IOC** is the program serving those values and handling requests; here it serves virtual devices on this Mac.
**Duty** is the percentage of each repeating on/off cycle spent on. Here **25% / 75%** are simulated settings.
**ACK** means the simulated driver acknowledged the setting. It is not an independently measured physical brightness.
Your saved report demonstrates a local software experiment; no physical device was tested.

#### If the launcher does not open

Open Terminal, paste these two lines together and press Return:

```sh
cd '/Volumes/PSSD/codex/epics/releases/2026-10-25.1'
../../runtime/py312/bin/python -B -m epics_lab run --config examples/first_lesson.json --desktop
```

Keep that Terminal window open while using the desktop. If it shows an error, retain the exact message.
“Address already in use” usually means another training instance owns the ports; close that instance before retrying.
If `epics_lab` cannot be found, check the `cd` path. If the Python file is absent, the project runtime is unavailable; a documentation page alone cannot run the experiment.

#### What to try next

After L001, try **case 15: Potentiometer**, then **case 25: DS18B20 temperature**, then **case 12: ADC conversion module**.
Follow one case's guide at a time; the L001 percentage buttons belong to this first lesson.
These teach changing input, temperature with units/quality, then conversion of analogue input to numbers.
Move to hardware only after the exact board/module identity, supply, signal levels, wiring and bus allocation have been verified for that device.

#### Three checks for yourself

1. Which two ACK numbers showed that your LED requests were accepted?
2. What was the count before and after one **Press + release once**?
3. Can you find your saved `report.html` and open it after stopping the simulation?

If you can answer these, you have completed your first virtual lesson. Keep the displayed result path with your notes.

### Choose the next manual

After saving one result, read Installation for another computer, Fundamentals for concepts, and the selected kit, laboratory or project manual for the next experiment. The complete compilation contains every topic, but it is a reference book rather than a prerequisite for your first run.

### Source and update record

Manual ID: `start-here`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `docs/content/FIRST_STEPS_EN.md`
- `docs/content/HANDBOOK_EN.md`
- `docs/content/STUDIO_SETUP_EN.md`
- `tools/manual_content.py`

## 2. Installation and environment setup {#manual-installation}

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

### The quickest start on the prepared Mac

Double-click **Start_Lab_Studio.command**. It now selects this release's checked `.venv` first. Choose **Voltage current sweep → Quick preview → Start simulation → Enable outputs → Run experiment**. Wait for **COMPLETED**, then scroll the central panel down to **Open report**, **Save experiment** and **Reopen**. Keep the whole timestamped result folder. The pinned control dependencies do not include the document toolchain or legacy device drivers. For physical systems continue with [system build](<system-build_EN.md>) and [native EPICS installation](<future-installation_EN.md>).

### Files and software you need

Keep a complete release folder together. Do not launch a single copied Python file. Preserve the earlier .1 and .2 releases, original notebooks, and existing result folders.

| Location | Purpose |
| --- | --- |
| `Start_Lab_Studio.command` | Opens the new Studio using the chosen Python runtime |
| `epics_lab/studio.py` | Studio interface over the existing laboratory window and CA client |
| `epics_lab/projects.py` | Three project definitions, phases, profiles, runner, and project result logic |
| `epics_lab/lab_models.py` | Bounded vacuum, supply, and thermal models, PV metadata and equations |
| `epics_lab/lab_ioc.py` and `lab_client.py` | Local CA service and client |
| `examples/lab_sim.json` | Localhost-only laboratory simulator configuration |
| `requirements.lock` | Pinned runtime package versions |
| `outputs/` | New experiment folders and reports; use the displayed exact path |
| `manuals/exports/<ID>_EN.*` | English per-topic and complete MD, HTML, TeX, PDF and Word editions |
| `evidence/manual-library/editions/` | Document build logs, hashes and rendered-page review material |

The runtime lock contains caproto 1.2.0, NumPy 2.2.6, PySide6 Essentials 6.8.3 and shiboken6 6.8.3. It does not install a physical driver, WAGO register map, compiler, or document-rendering suite.

### Use the installed Mac environment

The existing owner runtime is inside this project. Start from the release directory:

```sh
cd '/Volumes/PSSD/codex/epics/releases/2026-10-25.1'
../../runtime/py312/bin/python --version
../../runtime/py312/bin/python -B -m epics_lab doctor
../../runtime/py312/bin/python -B -m epics_lab.studio
```

Look for Python 3.12 and the Studio window. The doctor command checks the installed software environment; the subsequent actual experiment establishes its own IOC/client and GUI evidence. Keep at least 4 GiB free on PSSD before dependencies, tests, copying or rendering:

```sh
df -h /Volumes/PSSD
```

The program deliberately starts with outputs disabled. After STOP, a fault, a family change or a fresh simulation, explicitly enable again when the program permits it. Do not start another laboratory IOC while Studio owns its ports.

### Set up a clean Python environment

A new isolated environment was created and the four locked wheel packages installed on this macOS15.3.2/arm64 host with Python3.12.14; all124 software tests, imports and pip dependency checks passed. See [the installation receipt](<../../evidence/CLEAN_INSTALLATION.json>). This verifies environment creation using an existing Python, not installation of macOS/Python from an empty computer or fresh-user timings. Use a complete release copy in a writable folder with space above the 4 GiB reserve. Use Python 3.12 of the correct architecture for your computer. If `python3.12` is absent, obtain Python through the official Python distribution or your approved local installation procedure before continuing.

1. Open Terminal in the chosen release folder. Confirm its contents before installing:

```sh
pwd
ls requirements.lock epics_lab/studio.py examples/lab_sim.json
python3.12 --version
```

2. If `.venv` already exists, inspect it before reusing it; keep another project's environment separate. Create this release's environment and install its lock file:

```sh
python3.12 -m venv .venv
mkdir -p .runtime/pip-cache .runtime/install-tmp
PIP_CACHE_DIR="$PWD/.runtime/pip-cache" TMPDIR="$PWD/.runtime/install-tmp" .venv/bin/python -m pip install --only-binary=:all: -r requirements.lock
.venv/bin/python -m pip check
```

3. Check imports, then open the program with that exact interpreter:

```sh
.venv/bin/python -c 'import caproto, numpy, PySide6; print("Runtime imports OK")'
.venv/bin/python -B -m epics_lab doctor
.venv/bin/python -B -m epics_lab.studio
```

4. To use the shell launcher with the same environment, from the release folder run:

```sh
EPICS_LAB_PYTHON="$PWD/.venv/bin/python" ./Start_Lab_Studio.command
```

Do not copy a virtual environment from another computer. Recreate it from the lock file at its new location. The command patterns follow the [Python 3.12 venv documentation](https://docs.python.org/3.12/library/venv.html) and [pip requirements documentation](https://pip.pypa.io/en/stable/reference/requirements-file-format/).

This new environment is checked on this Mac. Windows, Linux, Raspberry Pi and fresh-user acceptance still need their own recorded runs. Document exports use an additional authoring toolchain described later; they are not prerequisites for running Studio.

### 2 Installation and environment troubleshooting

Keep the new Python 3.12 environment separate from existing PyQt applications. The release dependency lock is the authority for tested versions. A general setup on a computer that already has Python 3.12 is:

```sh
python3.12 -m venv .venv
source .venv/bin/activate
PIP_CACHE_DIR="$PWD/.runtime/pip-cache" TMPDIR="$PWD/.runtime/install-tmp" python -m pip install -r requirements.lock
python -m epics_lab doctor
```

Installing dependencies may need network access. A copied virtual environment is not a portable installer. Use the package files and dependency record to create an environment on the receiving computer. A project-local launch helper may choose an already installed compatible environment, but that convenience does not make the owner's environment part of the portable distribution.

If Python cannot import caproto, run the import using the same executable that starts the program. If the desktop dependency is unavailable, the terminal IOC and recorder remain separately testable. If no PV is discovered, confirm that an IOC is running, mode is SIM, the loopback address and ports match and automatic external discovery is disabled. A running process is not proof of successful PV communication; read a known PV.

If a stale or disconnected state appears, inspect `QUALITY`, `CONNECTED`, `AGE`, `TIMESTAMP`, `ERROR:CODE` and `ERROR:TEXT`. Check the simulator fault selection before inspecting network settings. If the application cannot record, select an existing writable project folder, check free space and preserve the error message. Do not silently discard a failed recording.

macOS is the first validation target. Read the current validation record for the actual tested OS and runtime. Linux, Pi and Windows need their own installation and workflow records before being advertised as tested.

### Source and update record

Manual ID: `installation`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `docs/content/HANDBOOK_EN.md`
- `docs/content/HANDBOOK_ZH.md`
- `docs/content/STUDIO_SETUP_EN.md`
- `docs/content/STUDIO_SETUP_ZH.md`
- `manuals/overrides/installation_EN.md`
- `manuals/overrides/installation_ZH.md`
- `tools/manual_content.py`
- `tools/merge_manual_catalogues.py`

## 3. Electronics, interfaces and EPICS fundamentals {#manual-fundamentals}

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

### 3 Electronics interfaces and EPICS fundamentals

An IOC publishes process variables, or PVs. A client reads, monitors or writes a PV through Channel Access. A backend produces device state. The desktop is a client; its displayed value must include quality and age. The simulator is useful for learning these boundaries without equipment.

Keep four meanings separate. A request is the value a user asks for. A driver acknowledgement is the accepted backend state. A sample is the backend's input observation. An independent physical measurement comes from suitable equipment and a documented method. A successful network write cannot substitute for the last of these.

Digital interfaces carry states or transitions. PWM changes on-time fraction. ADC converts an analog voltage to a finite code. I²C uses addressed devices sharing clock and data, SPI uses clock/data and device selection, UART carries framed bytes, and 1-wire identifies devices on a shared data line. Their electrical rules depend on exact equipment. The lesson catalogue records source settings as observations, not approved wiring.

The common metadata includes mode, connection, quality, timestamps, age, heartbeat, error text, sampling interval, stale threshold and acquisition enable. Output cases also expose explicit enable, stop, enabled state, stopped acknowledgement and readback meaning. A paused or frozen source must not publish a fresh successful timestamp. Large images, event streams and waveforms belong in suitable files/services; PVs carry controls, summaries and references.

The simulation fault values are `normal`, `disconnect`, `freeze` and `malformed`. `SIM:INPUT` provides a synthetic numeric input, `SIM:PRESS` provides a synthetic digital transition and `SIM:DELAY` injects a bounded delay. Check the generated PV reference for type, range and case meaning. Synthetic sensor values are not calibrated measurements.

### Follow the software connection

![Studio software connection diagram](<../../docs/diagrams/studio-software_en.png>){width=5.8in}

Studio owns one client/IOC session. A bounded command queue serializes requests and gives STOP priority. The IOC serves `TRAIN:SIM:LAB:` namespaces on `127.0.0.1`, using CA server port 6074 and repeater port 6075. The independent kit workbench uses 6064/6065. Start only one owner per port pair. These are local software endpoints, not addresses of physical equipment.

Requested values, simulated driver acknowledgements, and calculated plant readbacks have different meanings. For example, supply `VOLTAGE:ACK` can acknowledge a 10 V request while current limiting keeps `VOLTAGE:RB` near 4 V. Quality and source timestamps accompany those values. A connected client alone does not make an old sample fresh.

![Experiment phase flow](<../../docs/diagrams/studio-flow_en.png>){width=5.8in}

The editable originals are `docs/diagrams/studio-software_en.svg` and `studio-flow_en.svg`. They describe software ownership and experiment flow. They are not physical wiring drawings.

### Source and update record

Manual ID: `fundamentals`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `docs/content/HANDBOOK_EN.md`
- `docs/content/STUDIO_SETUP_EN.md`
- `tools/manual_content.py`

## 4. Controls, operation, recording and analysis {#manual-operation-recording}

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

### Understand the Studio controls

Use **English / 中文** to switch primary help and project titles. Controls remain bilingual so the same button can be identified in either manual. Project cards select a complete guided experiment; **Manual controls** opens the preserved individual device controls for separate experiments.

| Control | Action and observation |
| --- | --- |
| Start simulation | Starts the owned local IOC and client; inspect connection, mode, quality and source age |
| Enable outputs | Explicitly permits simulated actuators; it does not run a project |
| Run experiment | Starts the selected project and profile after its initial-state checks |
| STOP all | Sends the priority stop path; check acknowledgements rather than assuming the click succeeded |
| Save experiment | Saves actual recorded simulator samples, project state and supporting files to a new directory |
| Open report | Opens the saved HTML report; it does not write PVs |
| Reopen | Stops live work and shows a saved record read only; it does not replay requests |
| Manual controls | Opens device-level named fields and presets; use outside a guided sequence |

Select **Quick preview** to learn phase transitions. Select **Full experiment** for the longer observation windows and stated near-equilibrium comparisons. Quick preview does not accelerate model time or change controller gains. Project switching, cancellation, failure, STOP, and restart are distinct states; read the visible state and retain an incomplete run instead of labelling it successful.

### Save and interpret the complete result

Save before changing the project or restarting the simulation. Always use the exact directory displayed by Studio under `outputs/studio-<project-id>-YYYYMMDD-HHMMSS-microseconds/`. Keep the whole folder together so its configuration, recorded samples, command/event records, phase summary, plots and integrity hashes remain associated.

| Saved file | Use |
| --- | --- |
| `project-report.html` | Main Studio report opened by Open report |
| `project-results.json` | Project state, profile, phase observations and stop confirmation |
| `project-points.csv` | Phase or plateau sample means and actual final values |
| `project-trace.csv` | Full unique source samples with time, quality and units |
| `project-trend.svg` | Editable plots derived from recorded samples |
| `project-events.jsonl` | Project transition and failure events |
| `project-manifest.json` | Derived file hashes bound to the raw bundle manifest and project definition |
| `manifest.json` and `report.html` | Raw bundle integrity manifest and general scalar report |

CSV supports numerical inspection and SVG supports editable plots. Retain the raw JSONL files and their manifest alongside these derived project files.

Record project ID, QUICK or FULL profile, actual initial values, completed phases, duration, quality and final status. Reported plateau means must come from recorded simulator samples after the phase's settling/hold conditions; nominal setpoints are not measured plateaus. A cancelled, failed or stopped partial run must retain that state in its report.

A completed sequence may stop outputs before saving. Its final voltage, heater, pump or valve acknowledgement can therefore be zero. Compare the earlier phase samples, recorded ranges and phase results, not only the final card. Stopped thermal models retain temperature and cool passively; STOP does not instantly reset them to 22 degC.

Use **Reopen** to inspect a previous result. Reopening must not enable outputs, run a sequence, or replay commands. Read-only records cannot be saved as if they were new live experiments. Start a new simulation for a new experiment. Keep the original result unchanged.

### 4 Experiment operation connections and principles

Use the generated lesson pages for all 41 source cases. Each contains the learning principle, source provenance, interface, source pin/address observations, physical verification questions, PV list, guided simulation exercises and separate acceptance records. The course groups digital/PWM, ADC, environmental/I²C, framed inputs, ranging, displays and motion without hiding individual cases.

Every physical wire table must include source terminal, destination terminal, pin numbering scheme, signal direction, voltage domain, wire label and verification evidence. Separate power from logic connections and show the driver stage explicitly where required. Do not join source notebook wiring profiles simply because the simulator can run all cases together. Repeated GPIO numbers and the MPU6050/DS1307 0x68 collision require a new allocation.

The optical teaching fields in case 38 are synthetic. Their heart-rate and oxygen validity flags remain false; they are not physiological measurements. Flame and gas teaching inputs are synthetic threshold exercises and do not establish protective functions. Motion position based on commanded steps stays labelled commanded, because real steps can be missed.

### 6 Recording scans and analysis workflows

A run bundle should identify its schema/release, configuration, source catalogue hash, command history, UTC times, quality, scalar samples, events and any raw-file references. Preserve integer identifiers when acquisition formats require them. A report must read the bundle without issuing device commands. Keep original acquisition formats when integrating existing scanners or studios.

For a simple teaching scan, choose one bounded request variable, state its limits, list the intended values and record acknowledgement plus quality at every point. Stop on invalid, stale or disconnected data according to the declared procedure. A synthetic curve demonstrates workflow only; it does not validate instrument calibration or a scientific inference.

Mulberry, PyMassScanner, TrapLab, Cloudberry and GSI studios retain their own interfaces and environments. Later integration uses documented adapters or versioned file bundles. A numerical model can publish bounded job status without becoming a physical controller. Use the local laboratory catalogue and work packages to choose the next specific adapter family.

A phase must satisfy both its wall-clock hold and the elapsed timestamps of observed source samples. Cached data cannot complete the source hold. In `project-points.csv`, `hold_s` records wall time and `source_hold_s` records source exposure; the corresponding JSON field is `source_hold_duration_s`. Nominal holds are minimum observation windows; acknowledgements, settling and communication add to the actual run duration.

On a laptop display, scroll the experiment body vertically to reach results and the saved path. Start, Enable, Run and STOP remain visible above the scroll area.

### Source and update record

Manual ID: `operation-recording`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `docs/content/HANDBOOK_EN.md`
- `docs/content/STUDIO_SETUP_EN.md`
- `tools/manual_content.py`

## 5. Device, protocol and PV reference {#manual-reference}

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

### 5 Device protocol and PV reference

The portable authority is `epics_lab/data/cases.json`. Tables in the lesson pages and website are generated from it. Production laboratory PV names and endpoints do not belong in the training configuration. The two namespace forms are `TRAIN:SIM:KIT:<case>:` and the reserved future `TRAIN:HW:KIT:<case>:`. This release rejects an unsupported hardware configuration.

Suffixes use uppercase spelling. Units and configured limits accompany numeric fields. Never infer an output-enable command for every instrument model; capability differences belong in an adapter's explicit model profile. Physical WAGO integration requires the exact controller, ordered terminals, register map and process image. A generic Modbus example is not a commissioned map.

The IOC owns a bounded request stream. A late response cannot acknowledge a newer command. Restart and reconnect do not replay output-enable or motion commands. Each physical connection will have one owner and serialized bounded operations. Current simulator behavior and future physical guarantees require their own validation records.

### Shared kit PV contracts

### DEVICE COMMON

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

### OUTPUT COMMON

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `ENABLE` | enum | wo |  | command 0 .. 1 |
| `STOP` | enum | wo |  | command 0 .. 1 |
| `ENABLED` | enum | ro |  | driver ack |
| `STOP:ACK` | enum | ro |  | driver ack |
| `READBACK:KIND` | string | ro |  | sample |

### SIMULATOR CONTROLS

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `SIM:INPUT` | float | rw | fixture | -1000000 .. 1000000 |
| `SIM:FAULT` | string | rw |  | ASCII ≤39 chars |
| `SIM:DELAY` | float | rw | s | 0 .. 5 |
| `SIM:PRESS` | enum | wo |  | 0 .. 1 |

### Vacuum and gas

`TRAIN:SIM:LAB:VACUUM:`



| Suffix | Type | Access | Unit | Limits |
| --- | --- | --- | --- | --- |
| `MODE` | string | ro | 1 |  |
| `CONNECTED` | int | ro | 1 |  |
| `OUTPUT:ENABLE` | int | rw | 1 | 0 … 1 |
| `OUTPUT:ENABLED` | int | ro | 1 |  |
| `STOP` | int | rw | 1 | 0 … 1 |
| `STOP:ACK` | int | ro | 1 |  |
| `FAULT:MODE` | int | rw | 1 | 0 … 2 |
| `QUALITY` | string | ro | 1 |  |
| `DATA:AGE` | float | ro | s |  |
| `TIMESTAMP` | float | ro | s |  |
| `HEARTBEAT` | int | ro | 1 |  |
| `ERROR:TEXT` | string | ro | 1 |  |
| `PUMP:CMD` | int | rw | 1 | 0 … 1 |
| `VALVE:CMD` | int | rw | 1 | 0 … 1 |
| `FLOW:CMD` | float | rw | sccm | 0 … 10 |
| `LEAK:CMD` | float | rw | mbar | 0 … 0.01 |
| `PUMP:ACK` | int | ro | 1 |  |
| `VALVE:ACK` | int | ro | 1 |  |
| `FLOW:ACK` | float | ro | sccm |  |
| `PRESSURE:RB` | float | ro | mbar |  |

### DC supply and current limit

`TRAIN:SIM:LAB:SUPPLY:`



| Suffix | Type | Access | Unit | Limits |
| --- | --- | --- | --- | --- |
| `MODE` | string | ro | 1 |  |
| `CONNECTED` | int | ro | 1 |  |
| `OUTPUT:ENABLE` | int | rw | 1 | 0 … 1 |
| `OUTPUT:ENABLED` | int | ro | 1 |  |
| `STOP` | int | rw | 1 | 0 … 1 |
| `STOP:ACK` | int | ro | 1 |  |
| `FAULT:MODE` | int | rw | 1 | 0 … 2 |
| `QUALITY` | string | ro | 1 |  |
| `DATA:AGE` | float | ro | s |  |
| `TIMESTAMP` | float | ro | s |  |
| `HEARTBEAT` | int | ro | 1 |  |
| `ERROR:TEXT` | string | ro | 1 |  |
| `VOLTAGE:CMD` | float | rw | V | 0 … 30 |
| `CURRENT:LIMIT` | float | rw | A | 0.01 … 3 |
| `LOAD:OHM` | float | rw | ohm | 1 … 1000 |
| `RAMP:RATE` | float | rw | V/s | 0.05 … 30 |
| `VOLTAGE:ACK` | float | ro | V |  |
| `VOLTAGE:RB` | float | ro | V |  |
| `CURRENT:RB` | float | ro | A |  |
| `POWER:RB` | float | ro | W |  |
| `REGULATION` | string | ro | 1 |  |

### Temperature controller

`TRAIN:SIM:LAB:THERMAL:`



| Suffix | Type | Access | Unit | Limits |
| --- | --- | --- | --- | --- |
| `MODE` | string | ro | 1 |  |
| `CONNECTED` | int | ro | 1 |  |
| `OUTPUT:ENABLE` | int | rw | 1 | 0 … 1 |
| `OUTPUT:ENABLED` | int | ro | 1 |  |
| `STOP` | int | rw | 1 | 0 … 1 |
| `STOP:ACK` | int | ro | 1 |  |
| `FAULT:MODE` | int | rw | 1 | 0 … 2 |
| `QUALITY` | string | ro | 1 |  |
| `DATA:AGE` | float | ro | s |  |
| `TIMESTAMP` | float | ro | s |  |
| `HEARTBEAT` | int | ro | 1 |  |
| `ERROR:TEXT` | string | ro | 1 |  |
| `SETPOINT:CMD` | float | rw | degC | 22 … 65 |
| `DISTURBANCE:CMD` | float | rw | degC/s | -0.5 … 0.5 |
| `KP:CMD` | float | rw | %/degC | 1 … 30 |
| `KI:CMD` | float | rw | %/(degC*s); CA %/C/s (scale 1) | 0 … 5 |
| `SETPOINT:ACK` | float | ro | degC |  |
| `TEMP:RB` | float | ro | degC |  |
| `HEATER:RB` | float | ro | % |  |
| `ERROR:RB` | float | ro | degC |  |
| `INTEGRAL:RB` | float | ro | % |  |

The individual kit manuals contain every case-specific PV table, named request, range, formula and source observation. The three laboratory manuals contain all nine presets; the three Studio manuals contain complete phase definitions. Hardware prefixes remain reserved.

### Source and update record

Manual ID: `reference`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `docs/content/HANDBOOK_EN.md`
- `docs/content/STUDIO_SETUP_EN.md`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/lab_models.py`
- `tools/manual_content.py`

## 6. Developer, reproduction and release guide {#manual-developer}

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

### Change one behavior and keep the evidence

Work in a named release inside this project. Preserve Downloads, earlier releases, failed receipts and original instrument formats. Read the release README and handoff before editing. Never import a legacy device module or run its startup file merely to inspect it.

| Intended change | Maintained source | Required check |
|---|---|---|
| Kit controls and expected observations | `epics_lab/recipes.py`, `model.py`, `catalogue.py` | Relevant model tests and named case on the real localhost IOC |
| Vacuum, supply or thermal equations | `epics_lab/lab_models.py` | Units, limits, dynamics and affected LAB/Studio native workflow |
| Guided experiment phases | `epics_lab/projects.py` | Command/ACK ordering, fresh source hold, finite STOP and saved-run verification |
| Desktop controls or monitoring | `lab_ui.py`, `lab_client.py`, `studio.py` | Responsive UI, disconnect/reconnect, bounded reads, save/reopen and native view |
| Future server mapping or repair | `integration/` audit, profiles and repair register | Source hash, explicit model/protocol, offline fixture, native driver test, then physical acceptance |
| Manual wording or tables | Maintained generators and `manuals/overrides/` | EN/ZH parity, actual Pandoc table structure, all rendered PDF/Word pages |

The LAB client subscribes once to each PV instead of issuing 62 reads every display poll. It rejects a stopped heartbeat, while intentional STALE/INVALID fault values remain inspectable. Plant time uses measured elapsed time. A long scheduler pause latches a disabled stale state. Guided phases require both wall time and observed source-time coverage. These prevent a fast-looking plot or cached value from completing an experiment incorrectly.

### Reproduce the software checks

Stop the training simulation before native tests. Use the existing owner runtime below, or the installed `.venv/bin/python` from the Installation manual.

```sh
../../runtime/py312/bin/python -B -m unittest discover -s tests -v
../../runtime/py312/bin/python -B tools/validate_lab_controls.py
../../runtime/py312/bin/python -B tools/validate_studio.py --project supply_sweep
../../runtime/py312/bin/python -B tools/validate_studio.py --project vacuum_cycle
../../runtime/py312/bin/python -B tools/validate_studio.py --project thermal_response
../../runtime/py312/bin/python -B integration/tools/preflight_servers.py
../../runtime/py312/bin/python -B integration/tools/validate_zero1.py
```

Native validators use real loopback Channel Access and the desktop. Their saved CSV/JSON, manifests, screenshots and receipts establish their named synthetic scope. The server preflight tests disconnected contracts; the zero-to-one example tests native EPICS Base soft records. Neither starts an imported legacy IOC or proves a connected instrument. Reuse the hash-bound inherited 41-case kit receipt when its production sources have not changed; do not repeat unrelated long tests just to increase counts.

### Rebuild the complete manual library

Run from this release folder with the configured authoring tools. Keep at least 4 GiB free. These commands generate the 75 topic manuals and one complete book in separate EN/ZH Markdown, HTML, TeX, PDF and Word editions. The authoring runtime, Pandoc, XeLaTeX, fonts and bundled LibreOffice are separate from the four locked control dependencies.

```sh
../../runtime/py312/bin/python -B tools/manual_content.py
../../runtime/py312/bin/python -B integration/tools/build_server_manuals.py
../../runtime/py312/bin/python -B integration/tools/build_system_manuals.py
../../runtime/py312/bin/python -B tools/merge_manual_catalogues.py
EPICS_DOCS_PENDING_EXPORTS=1 ../../runtime/py312/bin/python -B tools/build_docs.py --formats md,html
../../runtime/py312/bin/python -B tools/build_manual_library.py --ids '*' --languages en,zh --formats md,html,tex,pdf,docx --render
../../runtime/py312/bin/python -B tools/build_docs.py --formats md,html
../../runtime/py312/bin/python -B tools/validate_manual_library.py
../../runtime/py312/bin/python -B tools/validate_docs.py
```

The intermediate website build prepares stable dependencies; it is not a release acceptance. A render remains pending until every latest PDF and Word page is reviewed. Record that review with the exact export and page hashes in `evidence/manual-library/editions/<ID>_<LANG>/VISUAL_REVIEW.json`. Identical rendered page hashes can carry an explicitly recorded prior inspection; changed pages need inspection. The validator rejects stale inputs, missing formats, broken links, incomplete page reviews and wrong language switches.

Use `tools/build_manual_library.py --ids kit-29 --languages en,zh --formats md,html,tex,pdf,docx --render` for a bounded repair after regenerating the affected source/catalogue. This fixes a manual, not the physical device. The preserved older Studio-only exporter and earlier book editions retain their historical scope.

### Release and future driver gates

Keep one physical transport owner. Replace inherited endpoints and production PV names; do not reuse initialization writes, interlock bypasses, or output states from snapshots. Distinguish demand, accepted command, register echo and independent measurement. Record source, exact model/firmware, interface, cable, supply, terminal order, transfer equation, uncertainty and acceptance procedure before connecting a device.

Consult [the server repair register](<../../integration/SOURCE_REPAIRS.json>), [test coverage](<../../integration/SERVER_TEST_COVERAGE.csv>), [commissioning manual](<commissioning_EN.md>) and [system build guide](<system-build_EN.md>). Update README, handoff and output index with what passed, what failed and what remains untested. Fresh-user timings, clean installation, other operating systems and connected hardware need their own records. A source scan, build, simulation, or document render cannot establish them.

### Source and update record

Manual ID: `developer`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `docs/REPRODUCTION_EN.md`
- `docs/REPRODUCTION_ZH.md`
- `docs/UPDATE_EN.md`
- `docs/UPDATE_ZH.md`
- `docs/content/HANDBOOK_EN.md`
- `docs/content/HANDBOOK_ZH.md`
- `docs/content/STUDIO_SETUP_EN.md`
- `docs/content/STUDIO_SETUP_ZH.md`
- `manuals/overrides/developer_EN.md`
- `manuals/overrides/developer_ZH.md`
- `tools/manual_content.py`
- `tools/merge_manual_catalogues.py`

## 7. Troubleshooting and recovery {#manual-troubleshooting}

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

### Troubleshoot one failure at a time

| Symptom | Next action and expected recovery |
| --- | --- |
| No window | Run the exact interpreter command above and retain Terminal error text; confirm current folder and imports |
| Address already in use | Close the laboratory instance you started; one owner is allowed on 6074/6075. Do not kill an unidentified process |
| Disconnected or stale source | Preserve the failure text, STOP all, check the connection and restart the owned simulation; re-enable explicitly |
| Run refuses to start | Read the initial-state condition, output permission, profile and quality; thermal projects need a fresh ambient start |
| Request differs from readback | Check ACK, units, current limit, ramp rate and elapsed phase time; a supply in CC can correctly read below the voltage request |
| A phase times out | Save the failed/partial record, inspect its command acknowledgement and source samples, then stop and retry from documented initial conditions |
| Save fails | Check mounted PSSD, writable directory and free space; retain the error and retry to a new directory |
| Report does not open | Use the displayed saved directory in Finder and open `project-report.html`; the raw scalar report is `report.html`. Do not assume a missing report was saved |
| Chinese glyphs missing in an export | Use the project's font configuration and bundled renderer; preserve the failed render and review the new file's final pages |

Do not clear an injected fault and assume that old requests should replay. The recovery path leaves outputs disabled until explicit enable. Do not replace a failure with an unqualified PASS because a later independent run succeeded.

### Source freshness, ownership and restart

Inspect mode, connection, quality, source timestamp and output enable together. A connected transport may still contain an old sample. After STOP, restart, a fault or a device-family switch, enable explicitly; no automatic output replay is expected. Keep the exact error and save a partial run before recovery. For kit case 38, acquisition intentionally stops and its last sample becomes STALE: use its documented explicit acquisition restart. For case 9-1, a short pulse can be missed visually under scheduling load; its individual manual describes a three-second manual variation without changing the default recipe. Read each case's own expected quality and timeout before interpreting a retained value as a failure. An unexpected IOC sampling pause longer than 3 s latches STOP and stale/disconnected status: Reset or stop/start the owned simulation, then explicitly Enable outputs before another run.

### Recording and export failures

Keep an unsuccessful save distinct from a complete bundle. Do not edit existing run folders or replace original acquisition files with a derived CSV. Check free space, permissions and the displayed path, then save to a new folder. If a PDF or Word edition has missing glyphs, broken tables or clipped commands, retain its editable Markdown/TeX and rebuild with the configured fonts; generation alone is not visual acceptance.

### Source and update record

Manual ID: `troubleshooting`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `docs/content/HANDBOOK_EN.md`
- `docs/content/STUDIO_SETUP_EN.md`
- `tools/manual_content.py`

## 8. Physical commissioning and maintenance {#manual-commissioning}

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

### Prepare a separately verified physical experiment

Studio currently supplies synthetic process models. Before adding a physical backend, complete a device-specific commissioning record and approve its measured limits. Keep physical mode and PV prefixes separate from simulation, preserve one connection owner, and begin with a verified low-energy input/output pair.

| Required fact or test | Current status and required evidence |
| --- | --- |
| Device manufacturer model revision serial | UNVERIFIED; record label photographs and exact manuals |
| Supply and logic levels protective limits | UNVERIFIED; verify specifications and measure before connection |
| Connector pin and signal direction | UNVERIFIED; create an exact-model drawing and wire table; no pins are inferred here |
| Driver stages grounds isolation interlocks | UNVERIFIED; review actual circuit and fail-safe behavior |
| WAGO controller ordered terminals process image | UNVERIFIED; establish register numbering, signedness, scale and bit/word order for that stack |
| I2C SPI UART bus addresses and conflicts | UNVERIFIED; inventory every connected device and allocate resources |
| Readback meaning and calibration | UNVERIFIED; distinguish device echo from independent measured feedback |
| STOP timeout disconnect restart behavior | UNVERIFIED; observe actual safe states with the operator and retain measurements |

The software connection diagrams above cannot authorize wiring or establish a safety, medical or high-voltage capability. Archive the physical acceptance record separately from simulator runs. The [41 kit practice guides](<../../site/more-examples_en.html>) remain available for further virtual lessons; use their source-case references only after checking exact physical identities.

### 8 Physical commissioning and maintenance

Physical commissioning is a later independent track. Start with one identified board, one input and a low-energy output after its wiring and electrical profile are verified. An unidentified module does not prevent simulator development. Record exact model/revision, firmware/library versions, wiring, supply, input/output levels, driver stages, bus allocation and approved limits before enabling a physical backend.

For each test, record operator/date, configuration and source hashes, independent reference instrument, expected result, tolerance, observation and evidence file. Test inactive startup, explicit enable, request/readback relation, STOP, disconnect and restart under a bounded procedure. Compare real observations with the approved criterion; a software acknowledgement alone cannot close a physical test.

Maintain a connection revision and calibration record. After replacing a module, changing a power source or rewiring a bus, recheck the affected profile and tests. Keep the initial as-built record and later changes rather than overwriting history. Do not publish credentials, private endpoints or licensed raw sources through the documentation site.

### Commissioning worksheet

| Field | Record to complete |
| --- | --- |
| Device model, revision, serial and firmware | UNVERIFIED / 未核实 |
| Exact circuit/wire-table revision and reviewer | UNVERIFIED / 未核实 |
| Supply, logic levels and measured reference | UNVERIFIED / 未核实 |
| Bus/controller ownership, addresses and conflicts | UNVERIFIED / 未核实 |
| Inactive startup and explicit-enable observation | UNVERIFIED / 未核实 |
| Request, echo and independently measured feedback | UNVERIFIED / 未核实 |
| STOP deadline and measured inactive state | UNVERIFIED / 未核实 |
| Disconnect/reconnect and restart without replay | UNVERIFIED / 未核实 |
| Calibration, uncertainty, tolerance and pass/fail | UNVERIFIED / 未核实 |
| Operator, date, evidence file and change history | UNVERIFIED / 未核实 |

### Source and update record

Manual ID: `commissioning`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `docs/content/HANDBOOK_EN.md`
- `docs/content/STUDIO_SETUP_EN.md`
- `tools/manual_content.py`

## 9. Kit case 1: Dual-colour LED {#manual-kit-1}

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

Compare two LED duties

### Do one complete experiment

1. Open **Start_Kit_Examples.command** in this release. Select **case 1** in the lesson selector and click **Start simulation**. Wait for connected, fresh **SIM** data.
2. Choose a named example in the example selector. Click **Load example**: this fills the named controls and sends no device request.
3. If this page says the example requires output enable, click **Enable outputs**. Loading an example never enables outputs.
4. Click **Apply example** once. It sends the listed bounded sequence, waits for its observations and displays **PASS** or **FAIL** against model criteria. Watch the values while it runs; the panel may round them, while the automatic checks use the precise tolerances below. If the sequence lists STOP, it sends STOP automatically before finishing. Alternatively, edit one named field and click its adjacent **Apply**; those individual changes are your own experiment.
5. Click **Save selected lesson**, then **Open saved result**. The desktop displays the exact folder path under `outputs/example-1-YYYYMMDD-HHMMSS-microseconds/`. In `report.html`, find this case, its saved readbacks and quality. Cards show the final value and **Recorded range**; after a sequence ends with STOP, a final output ACK can be zero. Use the **Scalar CSV** link (`scalars.csv`) to locate the earlier step values, and `commands.jsonl` in the saved folder for requests. Record the folder path with your notes. A failed save is not a saved result.
6. Click **STOP** and wait for disabled outputs/stop acknowledgement where present; then click **Stop simulation**. Open the saved result again. Opening the HTML report sends no device requests.

The website is a reading guide. Its links do not start the desktop or send controls. Only the localhost simulator is used; no board or wire is required.

### Exact examples and observations


**Output enable: required before Apply example.**

#### Compare two LED duties

| Step | Requests sent by Apply example | Expected software observation |
| --- | --- | --- |
| 1 | Red duty (`RED:SET`) → `25`; Green duty (`GREEN:SET`) → `75` | After approximately 0.5 s: Red accepted duty (`RED:ACK`) = `25`; Green accepted duty (`GREEN:ACK`) = `75`. Request red 25% and green 75%; inspect both ACKs. |
| 2 | Red duty (`RED:SET`) → `75`; Green duty (`GREEN:SET`) → `25` | After approximately 0.5 s: Red accepted duty (`RED:ACK`) = `75`; Green accepted duty (`GREEN:ACK`) = `25`. Swap red/green duties and observe the ACKs change. |
| 3 | STOP and disable outputs (`STOP`) → `1` | After approximately 0.5 s: Output permission ACK (`ENABLED`) = `0`; STOP:ACK (`STOP:ACK`) = `1`. The example sends STOP; confirm outputs are disabled before saving the run. |


### Named controls for your next attempt

| Control | Accepted range/options | Unit | Meaning |
| --- | --- | --- | --- |
| Unused fixture (this model) (`SIM:INPUT`) | 0 … 255 | unused | This case does not consume SIM:INPUT. Use the named commands or time-based channels below; changing this number has no device-specific effect. |
| Red duty (`RED:SET`) | 0 … 100 | % |  |
| Green duty (`GREEN:SET`) | 0 … 100 | % |  |
| PWM frequency setting (`PWM:FREQUENCY`) | 1 … 20000 | Hz | Accepted configuration; this scalar model does not synthesize a PWM waveform. |
| Sample interval (`SAMPLE:PERIOD`) | 0.05 … 10 | s | The examples assume 0.2 s sampling; a sample occurs no more often than this interval. |
| Acquisition request (`ACQ:ENABLE`) | Pause (`0`); Acquire (`1`) |  |  |
| Synthetic sample fault (`SIM:FAULT`) | Normal (`normal`); Freeze (`freeze`); Malformed (`malformed`); Disconnect (`disconnect`) |  | Freeze holds samples and eventually ages STALE; malformed invalidates; disconnect also stops outputs. Restoring normal does not re-enable outputs. |
| Enable outputs explicitly (`ENABLE`) | 0 … 1 |  |  |
| STOP and disable outputs (`STOP`) | 0 … 1 |  |  |

### What the numbers mean

| Readback | Unit | Model/equation | Interpretation | Evidence kind |
| --- | --- | --- | --- | --- |
| Red accepted duty (`RED:ACK`) | % | RED:ACK=latest accepted RED:SET after sampling/delay | Simulated driver acknowledgement; no measured brightness. | accepted_command |
| Green accepted duty (`GREEN:ACK`) | % | GREEN:ACK=latest accepted GREEN:SET after sampling/delay | Simulated driver acknowledgement; no measured brightness. | accepted_command |
| Output permission ACK (`ENABLED`) |  | Explicit ENABLE → 1; STOP → 0 | Accepted simulator permission, not observed electrical energization. | accepted_command |
| Sample quality (`QUALITY`) |  | normal → GOOD; freeze with age > stale limit → STALE; malformed → INVALID; disconnect → DISCONNECTED | Synthetic freshness and fault status; does not certify hardware. | synthetic_sample |

### If the expected result does not appear

Check connected/fresh data first. Confirm **Load example** was followed by **Apply example**, and enable outputs only when required. Read the displayed failure; a requested value is different from an ACK. After STOP or restart, output enable must be requested again. Save any failure evidence before changing the experiment. Do not reuse a PASS from another case or run.

The checks above are expected behavior of authored synthetic models. An ACK is a simulated driver acknowledgement; it is not independent physical measurement. This page supplies no verified physical wiring, pin allocation, module identity or WAGO register map. Those require separate verification before connecting actual equipment.

[Return to the learning route](<../../site/more-examples_en.html>) · [Earlier full case reference](<../../site/lesson-1_en.html>) · [Editable route source](<../../docs/content/MORE_EXAMPLES_EN.md>)

B1 · GPIO PWM

### Learning goal

Explain packed RGB bytes versus percent duty, polarity, resistor selection and requested/acknowledged/observed state.

### Principle and worked example

A two-colour LED has two emitting junctions. PWM duty is the fraction of each period spent on: duty percent = 100 × on time / period. A source byte b maps to 100 × b / 255 percent. For b = 128 this is about 50.2 percent. The simulator acknowledges requested duty; brightness, current and polarity require physical measurements.

### Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified Dual-colour LED module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

### Source and inspection

Source reference: `1.双色LED实验.ipynb`. Original source SHA256:

`844f481caa857ae5865b31cd0279bcf9c08735aeca7c0f4de0f78505ece0aea5`

GPIO17 red, GPIO18 green; source PWM 2000 Hz, 0..255 packed colour mapped to 0..1 duty; changes every 0.5 s.

- No additional defect established in this static pass; this is not a correctness certificate.

### Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | 17, 18 |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | Not explicitly recorded |

Verify common-anode/cathode, series resistors, polarity and logic current; treat pins as one lesson profile.

### PV reference 

SIM: `TRAIN:SIM:KIT:1:`  HW: `TRAIN:HW:KIT:1:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `RED:SET` | float | rw | % | requested value 0 .. 100 |
| `RED:ACK` | float | ro | % | driver ack |
| `GREEN:SET` | float | rw | % | requested value 0 .. 100 |
| `GREEN:ACK` | float | ro | % | driver ack |
| `PWM:FREQUENCY` | float | rw | Hz | configured parameter 1 .. 20000 |

### Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 1. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

### Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Set red/green independently and replay the four source colours; ACK follows the accepted request. |
| invalid | Reject negative, >100%, NaN and nonpositive frequency; no implicit output at startup. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Use the explicit proposed PV validation bounds; approve physical limits from the exact module before enabling its hardware backend. |
| stop | STOP requests the lesson-specific inactive state; verify acknowledgement deadline in simulation and later observe the physical state. Reconnect/restart requires explicit re-enable. |

### Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Observe each colour, off and several duty levels; record verified pin table and measured PWM where available.

### Editable physical connection record — draft

The rows below transcribe source observations only. No wire is approved by this table. Complete the destination terminal, physical-pin number, direction, voltage domain, supply/ground, driver stage, bus ownership, reference drawing and reviewer before physical use. Power and ground are deliberately not inferred.

| Observed source | Exact destination | Numbering | Direction / voltage | Verification evidence |
| --- | --- | --- | --- | --- |
| BCM 17 | UNVERIFIED — record exact equipment | BCM; physical pin unverified | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |
| BCM 18 | UNVERIFIED — record exact equipment | BCM; physical pin unverified | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |

### Source and update record

Manual ID: `kit-1`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 10. Kit case 2: RGB LED {#manual-kit-2}

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

Mix red, blue and magenta

### Do one complete experiment

1. Open **Start_Kit_Examples.command** in this release. Select **case 2** in the lesson selector and click **Start simulation**. Wait for connected, fresh **SIM** data.
2. Choose a named example in the example selector. Click **Load example**: this fills the named controls and sends no device request.
3. If this page says the example requires output enable, click **Enable outputs**. Loading an example never enables outputs.
4. Click **Apply example** once. It sends the listed bounded sequence, waits for its observations and displays **PASS** or **FAIL** against model criteria. Watch the values while it runs; the panel may round them, while the automatic checks use the precise tolerances below. If the sequence lists STOP, it sends STOP automatically before finishing. Alternatively, edit one named field and click its adjacent **Apply**; those individual changes are your own experiment.
5. Click **Save selected lesson**, then **Open saved result**. The desktop displays the exact folder path under `outputs/example-2-YYYYMMDD-HHMMSS-microseconds/`. In `report.html`, find this case, its saved readbacks and quality. Cards show the final value and **Recorded range**; after a sequence ends with STOP, a final output ACK can be zero. Use the **Scalar CSV** link (`scalars.csv`) to locate the earlier step values, and `commands.jsonl` in the saved folder for requests. Record the folder path with your notes. A failed save is not a saved result.
6. Click **STOP** and wait for disabled outputs/stop acknowledgement where present; then click **Stop simulation**. Open the saved result again. Opening the HTML report sends no device requests.

The website is a reading guide. Its links do not start the desktop or send controls. Only the localhost simulator is used; no board or wire is required.

### Exact examples and observations


**Output enable: required before Apply example.**

#### Mix red, blue and magenta

| Step | Requests sent by Apply example | Expected software observation |
| --- | --- | --- |
| 1 | Red duty (`RED:SET`) → `100`; Green duty (`GREEN:SET`) → `0`; Blue duty (`BLUE:SET`) → `0` | After approximately 0.5 s: Red accepted duty (`RED:ACK`) = `100`; Green accepted duty (`GREEN:ACK`) = `0`; Blue accepted duty (`BLUE:ACK`) = `0`. Request red only. |
| 2 | Blue duty (`BLUE:SET`) → `100` | After approximately 0.5 s: Red accepted duty (`RED:ACK`) = `100`; Blue accepted duty (`BLUE:ACK`) = `100`. Add blue to make the acknowledged magenta triplet [100,0,100]. Channels are separate writes. |
| 3 | Red duty (`RED:SET`) → `0` | After approximately 0.5 s: Red accepted duty (`RED:ACK`) = `0`; Blue accepted duty (`BLUE:ACK`) = `100`. Remove red for blue only. |
| 4 | STOP and disable outputs (`STOP`) → `1` | After approximately 0.5 s: Output permission ACK (`ENABLED`) = `0`; STOP:ACK (`STOP:ACK`) = `1`. The example sends STOP; confirm outputs are disabled before saving the run. |


### Named controls for your next attempt

| Control | Accepted range/options | Unit | Meaning |
| --- | --- | --- | --- |
| Unused fixture (this model) (`SIM:INPUT`) | 0 … 255 | unused | This case does not consume SIM:INPUT. Use the named commands or time-based channels below; changing this number has no device-specific effect. |
| Red duty (`RED:SET`) | 0 … 100 | % |  |
| Green duty (`GREEN:SET`) | 0 … 100 | % |  |
| Blue duty (`BLUE:SET`) | 0 … 100 | % |  |
| Sample interval (`SAMPLE:PERIOD`) | 0.05 … 10 | s | The examples assume 0.2 s sampling; a sample occurs no more often than this interval. |
| Acquisition request (`ACQ:ENABLE`) | Pause (`0`); Acquire (`1`) |  |  |
| Synthetic sample fault (`SIM:FAULT`) | Normal (`normal`); Freeze (`freeze`); Malformed (`malformed`); Disconnect (`disconnect`) |  | Freeze holds samples and eventually ages STALE; malformed invalidates; disconnect also stops outputs. Restoring normal does not re-enable outputs. |
| Enable outputs explicitly (`ENABLE`) | 0 … 1 |  |  |
| STOP and disable outputs (`STOP`) | 0 … 1 |  |  |

### What the numbers mean

| Readback | Unit | Model/equation | Interpretation | Evidence kind |
| --- | --- | --- | --- | --- |
| Red accepted duty (`RED:ACK`) | % | RED:ACK=latest accepted RED:SET after sampling/delay | Simulated driver acknowledgement; no measured brightness. | accepted_command |
| Green accepted duty (`GREEN:ACK`) | % | GREEN:ACK=latest accepted GREEN:SET after sampling/delay | Simulated driver acknowledgement; no measured brightness. | accepted_command |
| Blue accepted duty (`BLUE:ACK`) | % | BLUE:ACK=latest accepted BLUE:SET after sampling/delay | Simulated driver acknowledgement; channels are separate commands. | accepted_command |
| Output permission ACK (`ENABLED`) |  | Explicit ENABLE → 1; STOP → 0 | Accepted simulator permission, not observed electrical energization. | accepted_command |
| Sample quality (`QUALITY`) |  | normal → GOOD; freeze with age > stale limit → STALE; malformed → INVALID; disconnect → DISCONNECTED | Synthetic freshness and fault status; does not certify hardware. | synthetic_sample |

### If the expected result does not appear

Check connected/fresh data first. Confirm **Load example** was followed by **Apply example**, and enable outputs only when required. Read the displayed failure; a requested value is different from an ACK. After STOP or restart, output enable must be requested again. Save any failure evidence before changing the experiment. Do not reuse a PASS from another case or run.

The checks above are expected behavior of authored synthetic models. An ACK is a simulated driver acknowledgement; it is not independent physical measurement. This page supplies no verified physical wiring, pin allocation, module identity or WAGO register map. Those require separate verification before connecting actual equipment.

[Return to the learning route](<../../site/more-examples_en.html>) · [Earlier full case reference](<../../site/lesson-2_en.html>) · [Editable route source](<../../docs/content/MORE_EXAMPLES_EN.md>)

B2 · GPIO PWM

### Learning goal

Include colour mixing, atomic multi-channel updates and beginner presets.

### Principle and worked example

RGB colour combines three independently driven channels. For channel bytes (255, 128, 0), the corresponding duties are (100, 50.2, 0) percent. This arithmetic does not include LED spectral response or eye sensitivity. Confirm common-anode versus common-cathode wiring and an individual current limit for each channel.

### Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified RGB LED module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

### Source and inspection

Source reference: `2.RGB-LED灯实验.ipynb`. Original source SHA256:

`68c82912a7e2cdbb1686773766b8903b74a9216acac850d436ace523486d939f`

RGBLED GPIO17/18/27; red, green, blue, yellow, magenta, cyan at 0.5 s.

- No additional defect established in this static pass; this is not a correctness certificate.

### Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | 17, 18, 27 |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | Not explicitly recorded |

Verify channel order and common terminal; do not assume case 37 uses the same RGB profile.

### PV reference 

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

### Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 2. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

### Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Replay primary and mixed colours and verify percent values. |
| invalid | Reject malformed triplets, out-of-range channel values and partial updates; apply colour atomically. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Use the explicit proposed PV validation bounds; approve physical limits from the exact module before enabling its hardware backend. |
| stop | STOP requests the lesson-specific inactive state; verify acknowledgement deadline in simulation and later observe the physical state. Reconnect/restart requires explicit re-enable. |

### Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Observe three separate channels and six named colours after wiring verification.

### Editable physical connection record — draft

The rows below transcribe source observations only. No wire is approved by this table. Complete the destination terminal, physical-pin number, direction, voltage domain, supply/ground, driver stage, bus ownership, reference drawing and reviewer before physical use. Power and ground are deliberately not inferred.

| Observed source | Exact destination | Numbering | Direction / voltage | Verification evidence |
| --- | --- | --- | --- | --- |
| BCM 17 | UNVERIFIED — record exact equipment | BCM; physical pin unverified | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |
| BCM 18 | UNVERIFIED — record exact equipment | BCM; physical pin unverified | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |
| BCM 27 | UNVERIFIED — record exact equipment | BCM; physical pin unverified | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |

### Source and update record

Manual ID: `kit-2`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 11. Kit case 4: Relay {#manual-kit-4}

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

Request relay on, then off

### Do one complete experiment

1. Open **Start_Kit_Examples.command** in this release. Select **case 4** in the lesson selector and click **Start simulation**. Wait for connected, fresh **SIM** data.
2. Choose a named example in the example selector. Click **Load example**: this fills the named controls and sends no device request.
3. If this page says the example requires output enable, click **Enable outputs**. Loading an example never enables outputs.
4. Click **Apply example** once. It sends the listed bounded sequence, waits for its observations and displays **PASS** or **FAIL** against model criteria. Watch the values while it runs; the panel may round them, while the automatic checks use the precise tolerances below. If the sequence lists STOP, it sends STOP automatically before finishing. Alternatively, edit one named field and click its adjacent **Apply**; those individual changes are your own experiment.
5. Click **Save selected lesson**, then **Open saved result**. The desktop displays the exact folder path under `outputs/example-4-YYYYMMDD-HHMMSS-microseconds/`. In `report.html`, find this case, its saved readbacks and quality. Cards show the final value and **Recorded range**; after a sequence ends with STOP, a final output ACK can be zero. Use the **Scalar CSV** link (`scalars.csv`) to locate the earlier step values, and `commands.jsonl` in the saved folder for requests. Record the folder path with your notes. A failed save is not a saved result.
6. Click **STOP** and wait for disabled outputs/stop acknowledgement where present; then click **Stop simulation**. Open the saved result again. Opening the HTML report sends no device requests.

The website is a reading guide. Its links do not start the desktop or send controls. Only the localhost simulator is used; no board or wire is required.

### Exact examples and observations


**Output enable: required before Apply example.**

#### Request relay on, then off

| Step | Requests sent by Apply example | Expected software observation |
| --- | --- | --- |
| 1 | Output request (`STATE:SET`) → `1` | After approximately 0.5 s: Accepted output state (`STATE:ACK`) = `1`. Send the explicit On command; read STATE:ACK, since STATE:SET is write-only. |
| 2 | Output request (`STATE:SET`) → `0` | After approximately 0.5 s: Accepted output state (`STATE:ACK`) = `0`. Send Off and verify the accepted state returns to 0. |
| 3 | STOP and disable outputs (`STOP`) → `1` | After approximately 0.5 s: Output permission ACK (`ENABLED`) = `0`; Stop acknowledgement (`STOP:ACK`) = `1`. The example sends STOP; confirm outputs are disabled before saving the run. |


### Named controls for your next attempt

| Control | Accepted range/options | Unit | Meaning |
| --- | --- | --- | --- |
| Unused fixture (this model) (`SIM:INPUT`) | 0 … 255 | unused | This case does not consume SIM:INPUT. Use the named commands or time-based channels below; changing this number has no device-specific effect. |
| Output request (`STATE:SET`) | Off / inactive (`0`); On / active (`1`) |  |  |
| Sample interval (`SAMPLE:PERIOD`) | 0.05 … 10 | s | The examples assume 0.2 s sampling; a sample occurs no more often than this interval. |
| Acquisition request (`ACQ:ENABLE`) | Pause (`0`); Acquire (`1`) |  |  |
| Synthetic sample fault (`SIM:FAULT`) | Normal (`normal`); Freeze (`freeze`); Malformed (`malformed`); Disconnect (`disconnect`) |  | Freeze holds samples and eventually ages STALE; malformed invalidates; disconnect also stops outputs. Restoring normal does not re-enable outputs. |
| Enable outputs explicitly (`ENABLE`) | 0 … 1 |  |  |
| STOP and disable outputs (`STOP`) | 0 … 1 |  |  |

### What the numbers mean

| Readback | Unit | Model/equation | Interpretation | Evidence kind |
| --- | --- | --- | --- | --- |
| Accepted output state (`STATE:ACK`) |  | Accepted STATE:SET → STATE:ACK | Driver acknowledgement only; no relay contact, beam or sound measurement. | accepted_command |
| Output permission ACK (`ENABLED`) |  | Explicit ENABLE → 1; STOP → 0 | Accepted simulator permission, not observed electrical energization. | accepted_command |
| Stop acknowledgement (`STOP:ACK`) |  | STOP → 1 | Synthetic driver stop acknowledgement. | accepted_command |
| Sample quality (`QUALITY`) |  | normal → GOOD; freeze with age > stale limit → STALE; malformed → INVALID; disconnect → DISCONNECTED | Synthetic freshness and fault status; does not certify hardware. | synthetic_sample |

### If the expected result does not appear

Check connected/fresh data first. Confirm **Load example** was followed by **Apply example**, and enable outputs only when required. Read the displayed failure; a requested value is different from an ACK. After STOP or restart, output enable must be requested again. Save any failure evidence before changing the experiment. Do not reuse a PASS from another case or run.

The checks above are expected behavior of authored synthetic models. An ACK is a simulated driver acknowledgement; it is not independent physical measurement. This page supplies no verified physical wiring, pin allocation, module identity or WAGO register map. Those require separate verification before connecting actual equipment.

[Return to the learning route](<../../site/more-examples_en.html>) · [Earlier full case reference](<../../site/lesson-4_en.html>) · [Editable route source](<../../docs/content/MORE_EXAMPLES_EN.md>)

B7 · GPIO digital output

### Learning goal

Show contact diagram and distinguish control voltage from switched circuit and coil drive.

### Principle and worked example

A relay command energizes a coil through a suitable driver. Software acknowledgement describes the accepted coil request; it does not measure contact continuity. Verify NO, NC and COM terminals, coil supply, flyback protection and contact ratings before any separate physical test.

### Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified Relay module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

### Source and inspection

Source reference: `4.继电器实验.ipynb`. Original source SHA256:

`a27bd612affa8d31b9b1a4a9632e5120da78d5ec84378c2cb1b5661fcbee83a0`

LED(17) abstraction; off in setup; alternates 0.5 s on/off.

- No additional defect established in this static pass; this is not a correctness certificate.

### Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | 17 |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | Not explicitly recorded |

Verify input polarity, coil/driver supply, isolation and COM/NO/NC; first physical exercise uses an isolated low-energy load.

### PV reference 

SIM: `TRAIN:SIM:KIT:4:`  HW: `TRAIN:HW:KIT:4:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `STATE:SET` | enum | wo |  | command 0 .. 1 |
| `STATE:ACK` | enum | ro |  | driver ack |

### Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 4. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

### Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Enable then toggle logical relay state; verify default off and explicit arm. |
| invalid | Reject nonboolean state and fast toggle requests beyond configured lesson rate. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Use the explicit proposed PV validation bounds; approve physical limits from the exact module before enabling its hardware backend. |
| stop | STOP requests the lesson-specific inactive state; verify acknowledgement deadline in simulation and later observe the physical state. Reconnect/restart requires explicit re-enable. |

### Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Observe contact continuity in both states and on stop, restart and adapter loss; driver ACK alone is insufficient.

### Editable physical connection record — draft

The rows below transcribe source observations only. No wire is approved by this table. Complete the destination terminal, physical-pin number, direction, voltage domain, supply/ground, driver stage, bus ownership, reference drawing and reviewer before physical use. Power and ground are deliberately not inferred.

| Observed source | Exact destination | Numbering | Direction / voltage | Verification evidence |
| --- | --- | --- | --- | --- |
| BCM 17 | UNVERIFIED — record exact equipment | BCM; physical pin unverified | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |

### Source and update record

Manual ID: `kit-4`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 12. Kit case 5: Laser module output {#manual-kit-5}

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

Observe an automatic on-time limit

### Do one complete experiment

1. Open **Start_Kit_Examples.command** in this release. Select **case 5** in the lesson selector and click **Start simulation**. Wait for connected, fresh **SIM** data.
2. Choose a named example in the example selector. Click **Load example**: this fills the named controls and sends no device request.
3. If this page says the example requires output enable, click **Enable outputs**. Loading an example never enables outputs.
4. Click **Apply example** once. It sends the listed bounded sequence, waits for its observations and displays **PASS** or **FAIL** against model criteria. Watch the values while it runs; the panel may round them, while the automatic checks use the precise tolerances below. If the sequence lists STOP, it sends STOP automatically before finishing. Alternatively, edit one named field and click its adjacent **Apply**; those individual changes are your own experiment.
5. Click **Save selected lesson**, then **Open saved result**. The desktop displays the exact folder path under `outputs/example-5-YYYYMMDD-HHMMSS-microseconds/`. In `report.html`, find this case, its saved readbacks and quality. Cards show the final value and **Recorded range**; after a sequence ends with STOP, a final output ACK can be zero. Use the **Scalar CSV** link (`scalars.csv`) to locate the earlier step values, and `commands.jsonl` in the saved folder for requests. Record the folder path with your notes. A failed save is not a saved result.
6. Click **STOP** and wait for disabled outputs/stop acknowledgement where present; then click **Stop simulation**. Open the saved result again. Opening the HTML report sends no device requests.

The website is a reading guide. Its links do not start the desktop or send controls. Only the localhost simulator is used; no board or wire is required.

### Exact examples and observations


**Output enable: required before Apply example.**

#### Observe an automatic on-time limit

| Step | Requests sent by Apply example | Expected software observation |
| --- | --- | --- |
| 1 | Maximum simulated on time (`ON:MAX_DURATION`) → `1`; Output request (`STATE:SET`) → `1` | After approximately 0.4 s: Accepted output state (`STATE:ACK`) = `1`. Set a one-second limit, then explicitly turn on the simulated module. |
| 2 | Observe without a new request | After approximately 1.5 s: Accepted output state (`STATE:ACK`) = `0`; Output permission ACK (`ENABLED`) = `0`. Wait past the limit; the model stops and disables itself. |
| 3 | STOP and disable outputs (`STOP`) → `1` | After approximately 0.5 s: Output permission ACK (`ENABLED`) = `0`; Stop acknowledgement (`STOP:ACK`) = `1`. The example sends STOP; confirm outputs are disabled before saving the run. |


### Named controls for your next attempt

| Control | Accepted range/options | Unit | Meaning |
| --- | --- | --- | --- |
| Unused fixture (this model) (`SIM:INPUT`) | 0 … 255 | unused | This case does not consume SIM:INPUT. Use the named commands or time-based channels below; changing this number has no device-specific effect. |
| Output request (`STATE:SET`) | Off / inactive (`0`); On / active (`1`) |  |  |
| Maximum simulated on time (`ON:MAX_DURATION`) | 0.05 … 10 | s |  |
| Sample interval (`SAMPLE:PERIOD`) | 0.05 … 10 | s | The examples assume 0.2 s sampling; a sample occurs no more often than this interval. |
| Acquisition request (`ACQ:ENABLE`) | Pause (`0`); Acquire (`1`) |  |  |
| Synthetic sample fault (`SIM:FAULT`) | Normal (`normal`); Freeze (`freeze`); Malformed (`malformed`); Disconnect (`disconnect`) |  | Freeze holds samples and eventually ages STALE; malformed invalidates; disconnect also stops outputs. Restoring normal does not re-enable outputs. |
| Enable outputs explicitly (`ENABLE`) | 0 … 1 |  |  |
| STOP and disable outputs (`STOP`) | 0 … 1 |  |  |

### What the numbers mean

| Readback | Unit | Model/equation | Interpretation | Evidence kind |
| --- | --- | --- | --- | --- |
| Accepted output state (`STATE:ACK`) |  | Accepted STATE:SET → STATE:ACK | Driver acknowledgement only; no relay contact, beam or sound measurement. | accepted_command |
| Output permission ACK (`ENABLED`) |  | Explicit ENABLE → 1; STOP → 0 | Accepted simulator permission, not observed electrical energization. | accepted_command |
| Stop acknowledgement (`STOP:ACK`) |  | STOP → 1 | Synthetic driver stop acknowledgement. | accepted_command |
| Sample quality (`QUALITY`) |  | normal → GOOD; freeze with age > stale limit → STALE; malformed → INVALID; disconnect → DISCONNECTED | Synthetic freshness and fault status; does not certify hardware. | synthetic_sample |

### If the expected result does not appear

Check connected/fresh data first. Confirm **Load example** was followed by **Apply example**, and enable outputs only when required. Read the displayed failure; a requested value is different from an ACK. After STOP or restart, output enable must be requested again. Save any failure evidence before changing the experiment. Do not reuse a PASS from another case or run.

The checks above are expected behavior of authored synthetic models. An ACK is a simulated driver acknowledgement; it is not independent physical measurement. This page supplies no verified physical wiring, pin allocation, module identity or WAGO register map. Those require separate verification before connecting actual equipment.

[Return to the learning route](<../../site/more-examples_en.html>) · [Earlier full case reference](<../../site/lesson-5_en.html>) · [Editable route source](<../../docs/content/MORE_EXAMPLES_EN.md>)

B7 · GPIO digital output

### Learning goal

Clarify that this source drives an emitter and supplies no measured distance or beam-presence readback.

### Principle and worked example

This lesson represents a bounded digital output for a laser module. The on-duration limit is a software teaching parameter. It does not establish emitted optical power, laser class or a physical interlock. Start with simulated state transitions; use the exact module documentation before proposing a physical procedure.

### Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified Laser module output module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

### Source and inspection

Source reference: `5.激光传感器实验.ipynb`. Original source SHA256:

`b859ce97226e97e42eea2f3d1a44b31d5a07b40f3fd6384db20ce60f5b67b5cf`

Source calls LED(17), setup off, 0.5 s on/off; filename calls it a sensor.

- Sensor title conflicts with output-only implementation; exact module identity pending.

### Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | 17 |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | Not explicitly recorded |

Identify exact emitter module, rating, polarity and driver; verify a contained demonstration arrangement before enabling.

### PV reference 

SIM: `TRAIN:SIM:KIT:5:`  HW: `TRAIN:HW:KIT:5:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `STATE:SET` | enum | wo |  | command 0 .. 1 |
| `STATE:ACK` | enum | ro |  | driver ack |
| `ON:MAX_DURATION` | float | rw | s | configured parameter 0.05 .. 10 |

### Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 5. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

### Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Bound a requested pulse by maximum on duration and return inactive. |
| invalid | Reject overlong pulse, invalid duration and unarmed activation. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Use the explicit proposed PV validation bounds; approve physical limits from the exact module before enabling its hardware backend. |
| stop | STOP requests the lesson-specific inactive state; verify acknowledgement deadline in simulation and later observe the physical state. Reconnect/restart requires explicit re-enable. |

### Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. After identity and setup checks, observe off/on/off and loss/stop behavior with a suitable target arrangement.

### Editable physical connection record — draft

The rows below transcribe source observations only. No wire is approved by this table. Complete the destination terminal, physical-pin number, direction, voltage domain, supply/ground, driver stage, bus ownership, reference drawing and reviewer before physical use. Power and ground are deliberately not inferred.

| Observed source | Exact destination | Numbering | Direction / voltage | Verification evidence |
| --- | --- | --- | --- | --- |
| BCM 17 | UNVERIFIED — record exact equipment | BCM; physical pin unverified | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |

### Source and update record

Manual ID: `kit-5`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 13. Kit case 6: Push button {#manual-kit-6}

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

Press and release the button once

### Do one complete experiment

1. Open **Start_Kit_Examples.command** in this release. Select **case 6** in the lesson selector and click **Start simulation**. Wait for connected, fresh **SIM** data.
2. Choose a named example in the example selector. Click **Load example**: this fills the named controls and sends no device request.
3. If this page says the example requires output enable, click **Enable outputs**. Loading an example never enables outputs.
4. Click **Apply example** once. It sends the listed bounded sequence, waits for its observations and displays **PASS** or **FAIL** against model criteria. Watch the values while it runs; the panel may round them, while the automatic checks use the precise tolerances below. If the sequence lists STOP, it sends STOP automatically before finishing. Alternatively, edit one named field and click its adjacent **Apply**; those individual changes are your own experiment.
5. Click **Save selected lesson**, then **Open saved result**. The desktop displays the exact folder path under `outputs/example-6-YYYYMMDD-HHMMSS-microseconds/`. In `report.html`, find this case, its saved readbacks and quality. Cards show the final value and **Recorded range**; after a sequence ends with STOP, a final output ACK can be zero. Use the **Scalar CSV** link (`scalars.csv`) to locate the earlier step values, and `commands.jsonl` in the saved folder for requests. Record the folder path with your notes. A failed save is not a saved result.
6. Click **STOP** and wait for disabled outputs/stop acknowledgement where present; then click **Stop simulation**. Open the saved result again. Opening the HTML report sends no device requests.

The website is a reading guide. Its links do not start the desktop or send controls. Only the localhost simulator is used; no board or wire is required.

### Exact examples and observations


**Output enable: required before Apply example.**

#### Press and release the button once

| Step | Requests sent by Apply example | Expected software observation |
| --- | --- | --- |
| 1 | Button level (`SIM:INPUT`) → `0` | After approximately 0.5 s: Button active (`BUTTON:STATE`) = `0`. Apply inactive 0 and wait for a sampled release. |
| 2 | Button level (`SIM:INPUT`) → `1` | After approximately 0.5 s: Button active (`BUTTON:STATE`) = `1`. Apply active 1 and hold until a sampled active state is visible. |
| 3 | Button level (`SIM:INPUT`) → `0` | After approximately 0.5 s: Button active (`BUTTON:STATE`) = `0`. Release to 0; save the complete inactive→active→inactive trace. |
| 4 | STOP and disable outputs (`STOP`) → `1` | After approximately 0.5 s: ENABLED (`ENABLED`) = `0`; STOP:ACK (`STOP:ACK`) = `1`. The example sends STOP; confirm outputs are disabled before saving the run. |


### Named controls for your next attempt

| Control | Accepted range/options | Unit | Meaning |
| --- | --- | --- | --- |
| Button level (`SIM:INPUT`) | Off / inactive (`0`); On / active (`1`) |  | Forced synthetic level: 0 inactive, 1 active. Polarity is a teaching convention, not verified wiring. |
| Minimum accepted edge spacing (`DEBOUNCE`) | 0 … 2 | s | The model rejects transitions closer than this interval; it does not simulate contact waveforms. |
| Sample interval (`SAMPLE:PERIOD`) | 0.05 … 10 | s | The examples assume 0.2 s sampling; a sample occurs no more often than this interval. |
| Acquisition request (`ACQ:ENABLE`) | Pause (`0`); Acquire (`1`) |  |  |
| Synthetic sample fault (`SIM:FAULT`) | Normal (`normal`); Freeze (`freeze`); Malformed (`malformed`); Disconnect (`disconnect`) |  | Freeze holds samples and eventually ages STALE; malformed invalidates; disconnect also stops outputs. Restoring normal does not re-enable outputs. |
| Enable outputs explicitly (`ENABLE`) | 0 … 1 |  |  |
| STOP and disable outputs (`STOP`) | 0 … 1 |  |  |

### What the numbers mean

| Readback | Unit | Model/equation | Interpretation | Evidence kind |
| --- | --- | --- | --- | --- |
| Button active (`BUTTON:STATE`) |  | Forced fixture>0→1; fixture=0→0; debounce where available; PIR suppressed during warmup | Synthetic level with teaching polarity, not independently observed sensor feedback. | synthetic_sample |
| Accepted event count (`EVENT:COUNT`) | count | +1 on accepted inactive→active edge; sound case uses RAW>THRESHOLD with >0.5 s spacing | Synthetic events, not independently observed physical pulses; STOP does not reset this count. | synthetic_sample |
| Active-state red indicator (`IND:RED:ACK`) | % | 100×state if enabled, else 0 | Synthetic indicator duty acknowledgement. | accepted_command |
| Inactive-state green indicator (`IND:GREEN:ACK`) | % | 100×(1-state) if enabled, else 0 | Synthetic indicator duty acknowledgement. | accepted_command |
| Sample quality (`QUALITY`) |  | normal → GOOD; freeze with age > stale limit → STALE; malformed → INVALID; disconnect → DISCONNECTED | Synthetic freshness and fault status; does not certify hardware. | synthetic_sample |

### If the expected result does not appear

Check connected/fresh data first. Confirm **Load example** was followed by **Apply example**, and enable outputs only when required. Read the displayed failure; a requested value is different from an ACK. After STOP or restart, output enable must be requested again. Save any failure evidence before changing the experiment. Do not reuse a PASS from another case or run.

The checks above are expected behavior of authored synthetic models. An ACK is a simulated driver acknowledgement; it is not independent physical measurement. This page supplies no verified physical wiring, pin allocation, module identity or WAGO register map. Those require separate verification before connecting actual equipment.

[Return to the learning route](<../../site/more-examples_en.html>) · [Earlier full case reference](<../../site/lesson-6_en.html>) · [Editable route source](<../../docs/content/MORE_EXAMPLES_EN.md>)

B1 · GPIO digital input + indicator outputs

### Learning goal

Show raw/active/debounced states and event counter; distinguish input stop from indicator off.

### Principle and worked example

A mechanical switch may bounce through several transitions. Debouncing accepts a change only after the configured interval, while an event counter counts accepted rising edges. For a 0.05 s debounce interval, transitions only 0.01 s apart must not be interpreted as five independent presses. Input polarity and pull resistors depend on the actual module.

### Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified Push button module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

### Source and inspection

Source reference: `6.轻触按键实验.ipynb`. Original source SHA256:

`2a5d720bd417b49206671777ac7fd9d01904379a94e36ca2748d2931a43e18b6`

Signal GPIO17; red GPIO18, green GPIO27; Button default pull-up must be confirmed.

- Input device is not explicitly closed by source cleanup; indicator-only cleanup requires review.

### Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | 17, 18, 27 |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | Not explicitly recorded |

Verify module signal polarity, pull-up/down, supply and indicator resistors; reserve all three pins.

### PV reference 

SIM: `TRAIN:SIM:KIT:6:`  HW: `TRAIN:HW:KIT:6:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `BUTTON:STATE` | enum | ro |  | sample |
| `EVENT:COUNT` | integer | ro | count | sample |
| `DEBOUNCE` | float | rw | s | configured parameter 0 .. 2 |
| `IND:RED:ACK` | float | ro | % | driver ack |
| `IND:GREEN:ACK` | float | ro | % | driver ack |

### Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 6. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

### Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Replay press/release and bounce; count debounced events and update indicators. |
| invalid | Inject chatter, narrow pulses and invalid levels; document event versus polling limits. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Use the explicit proposed PV validation bounds; approve physical limits from the exact module before enabling its hardware backend. |
| stop | STOP requests the lesson-specific inactive state; verify acknowledgement deadline in simulation and later observe the physical state. Reconnect/restart requires explicit re-enable. |

### Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Operate the physical input several times; record observed polarity, event count and indicator relation.

### Editable physical connection record — draft

The rows below transcribe source observations only. No wire is approved by this table. Complete the destination terminal, physical-pin number, direction, voltage domain, supply/ground, driver stage, bus ownership, reference drawing and reviewer before physical use. Power and ground are deliberately not inferred.

| Observed source | Exact destination | Numbering | Direction / voltage | Verification evidence |
| --- | --- | --- | --- | --- |
| BCM 17 | UNVERIFIED — record exact equipment | BCM; physical pin unverified | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |
| BCM 18 | UNVERIFIED — record exact equipment | BCM; physical pin unverified | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |
| BCM 27 | UNVERIFIED — record exact equipment | BCM; physical pin unverified | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |

### Source and update record

Manual ID: `kit-6`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 14. Kit case 7: Tilt switch {#manual-kit-7}

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

Tilt and restore a virtual switch

### Do one complete experiment

1. Open **Start_Kit_Examples.command** in this release. Select **case 7** in the lesson selector and click **Start simulation**. Wait for connected, fresh **SIM** data.
2. Choose a named example in the example selector. Click **Load example**: this fills the named controls and sends no device request.
3. If this page says the example requires output enable, click **Enable outputs**. Loading an example never enables outputs.
4. Click **Apply example** once. It sends the listed bounded sequence, waits for its observations and displays **PASS** or **FAIL** against model criteria. Watch the values while it runs; the panel may round them, while the automatic checks use the precise tolerances below. If the sequence lists STOP, it sends STOP automatically before finishing. Alternatively, edit one named field and click its adjacent **Apply**; those individual changes are your own experiment.
5. Click **Save selected lesson**, then **Open saved result**. The desktop displays the exact folder path under `outputs/example-7-YYYYMMDD-HHMMSS-microseconds/`. In `report.html`, find this case, its saved readbacks and quality. Cards show the final value and **Recorded range**; after a sequence ends with STOP, a final output ACK can be zero. Use the **Scalar CSV** link (`scalars.csv`) to locate the earlier step values, and `commands.jsonl` in the saved folder for requests. Record the folder path with your notes. A failed save is not a saved result.
6. Click **STOP** and wait for disabled outputs/stop acknowledgement where present; then click **Stop simulation**. Open the saved result again. Opening the HTML report sends no device requests.

The website is a reading guide. Its links do not start the desktop or send controls. Only the localhost simulator is used; no board or wire is required.

### Exact examples and observations


**Output enable: required before Apply example.**

#### Tilt and restore a virtual switch

| Step | Requests sent by Apply example | Expected software observation |
| --- | --- | --- |
| 1 | Tilt-switch level (`SIM:INPUT`) → `0` | After approximately 0.5 s: Tilt switch active (`TILT:STATE`) = `0`. Apply inactive 0 and wait for a sampled release. |
| 2 | Tilt-switch level (`SIM:INPUT`) → `1` | After approximately 0.5 s: Tilt switch active (`TILT:STATE`) = `1`. Apply active 1 and hold until a sampled active state is visible. |
| 3 | Tilt-switch level (`SIM:INPUT`) → `0` | After approximately 0.5 s: Tilt switch active (`TILT:STATE`) = `0`. Release to 0; save the complete inactive→active→inactive trace. |
| 4 | STOP and disable outputs (`STOP`) → `1` | After approximately 0.5 s: ENABLED (`ENABLED`) = `0`; STOP:ACK (`STOP:ACK`) = `1`. The example sends STOP; confirm outputs are disabled before saving the run. |


### Named controls for your next attempt

| Control | Accepted range/options | Unit | Meaning |
| --- | --- | --- | --- |
| Tilt-switch level (`SIM:INPUT`) | Off / inactive (`0`); On / active (`1`) |  | Forced synthetic level: 0 inactive, 1 active. Polarity is a teaching convention, not verified wiring. |
| Minimum accepted edge spacing (`DEBOUNCE`) | 0 … 2 | s | The model rejects transitions closer than this interval; it does not simulate contact waveforms. |
| Sample interval (`SAMPLE:PERIOD`) | 0.05 … 10 | s | The examples assume 0.2 s sampling; a sample occurs no more often than this interval. |
| Acquisition request (`ACQ:ENABLE`) | Pause (`0`); Acquire (`1`) |  |  |
| Synthetic sample fault (`SIM:FAULT`) | Normal (`normal`); Freeze (`freeze`); Malformed (`malformed`); Disconnect (`disconnect`) |  | Freeze holds samples and eventually ages STALE; malformed invalidates; disconnect also stops outputs. Restoring normal does not re-enable outputs. |
| Enable outputs explicitly (`ENABLE`) | 0 … 1 |  |  |
| STOP and disable outputs (`STOP`) | 0 … 1 |  |  |

### What the numbers mean

| Readback | Unit | Model/equation | Interpretation | Evidence kind |
| --- | --- | --- | --- | --- |
| Tilt switch active (`TILT:STATE`) |  | Forced fixture>0→1; fixture=0→0; debounce where available; PIR suppressed during warmup | Synthetic level with teaching polarity, not independently observed sensor feedback. | synthetic_sample |
| Accepted event count (`EVENT:COUNT`) | count | +1 on accepted inactive→active edge; sound case uses RAW>THRESHOLD with >0.5 s spacing | Synthetic events, not independently observed physical pulses; STOP does not reset this count. | synthetic_sample |
| Active-state red indicator (`IND:RED:ACK`) | % | 100×state if enabled, else 0 | Synthetic indicator duty acknowledgement. | accepted_command |
| Inactive-state green indicator (`IND:GREEN:ACK`) | % | 100×(1-state) if enabled, else 0 | Synthetic indicator duty acknowledgement. | accepted_command |
| Sample quality (`QUALITY`) |  | normal → GOOD; freeze with age > stale limit → STALE; malformed → INVALID; disconnect → DISCONNECTED | Synthetic freshness and fault status; does not certify hardware. | synthetic_sample |

### If the expected result does not appear

Check connected/fresh data first. Confirm **Load example** was followed by **Apply example**, and enable outputs only when required. Read the displayed failure; a requested value is different from an ACK. After STOP or restart, output enable must be requested again. Save any failure evidence before changing the experiment. Do not reuse a PASS from another case or run.

The checks above are expected behavior of authored synthetic models. An ACK is a simulated driver acknowledgement; it is not independent physical measurement. This page supplies no verified physical wiring, pin allocation, module identity or WAGO register map. Those require separate verification before connecting actual equipment.

[Return to the learning route](<../../site/more-examples_en.html>) · [Earlier full case reference](<../../site/lesson-7_en.html>) · [Editable route source](<../../docs/content/MORE_EXAMPLES_EN.md>)

B2 · GPIO digital input + indicator outputs

### Learning goal

Show raw/active/debounced states and event counter; distinguish input stop from indicator off.

### Principle and worked example

A tilt switch changes a contact state with orientation. Count debounced transitions and compare stable versus chattering input. A binary contact does not measure tilt angle, acceleration or orientation in three dimensions.

### Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified Tilt switch module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

### Source and inspection

Source reference: `7.倾斜开关实验.ipynb`. Original source SHA256:

`3843fac73e8fa73d03aa742010aeedabcedbb66f8f3e2ccdc17b94ae39aa0128`

Signal GPIO17; red GPIO18, green GPIO27; Button default pull-up must be confirmed.

- Input device is not explicitly closed by source cleanup; indicator-only cleanup requires review.

### Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | 17, 18, 27 |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | Not explicitly recorded |

Verify module signal polarity, pull-up/down, supply and indicator resistors; reserve all three pins.

### PV reference 

SIM: `TRAIN:SIM:KIT:7:`  HW: `TRAIN:HW:KIT:7:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `TILT:STATE` | enum | ro |  | sample |
| `EVENT:COUNT` | integer | ro | count | sample |
| `DEBOUNCE` | float | rw | s | configured parameter 0 .. 2 |
| `IND:RED:ACK` | float | ro | % | driver ack |
| `IND:GREEN:ACK` | float | ro | % | driver ack |

### Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 7. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

### Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Replay two stable orientations and chatter; count debounced events and update indicators. |
| invalid | Inject chatter, narrow pulses and invalid levels; document event versus polling limits. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Use the explicit proposed PV validation bounds; approve physical limits from the exact module before enabling its hardware backend. |
| stop | STOP requests the lesson-specific inactive state; verify acknowledgement deadline in simulation and later observe the physical state. Reconnect/restart requires explicit re-enable. |

### Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Operate the physical input several times; record observed polarity, event count and indicator relation.

### Editable physical connection record — draft

The rows below transcribe source observations only. No wire is approved by this table. Complete the destination terminal, physical-pin number, direction, voltage domain, supply/ground, driver stage, bus ownership, reference drawing and reviewer before physical use. Power and ground are deliberately not inferred.

| Observed source | Exact destination | Numbering | Direction / voltage | Verification evidence |
| --- | --- | --- | --- | --- |
| BCM 17 | UNVERIFIED — record exact equipment | BCM; physical pin unverified | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |
| BCM 18 | UNVERIFIED — record exact equipment | BCM; physical pin unverified | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |
| BCM 27 | UNVERIFIED — record exact equipment | BCM; physical pin unverified | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |

### Source and update record

Manual ID: `kit-7`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 15. Kit case 8: Vibration switch {#manual-kit-8}

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

Apply and release one vibration-level event

### Do one complete experiment

1. Open **Start_Kit_Examples.command** in this release. Select **case 8** in the lesson selector and click **Start simulation**. Wait for connected, fresh **SIM** data.
2. Choose a named example in the example selector. Click **Load example**: this fills the named controls and sends no device request.
3. If this page says the example requires output enable, click **Enable outputs**. Loading an example never enables outputs.
4. Click **Apply example** once. It sends the listed bounded sequence, waits for its observations and displays **PASS** or **FAIL** against model criteria. Watch the values while it runs; the panel may round them, while the automatic checks use the precise tolerances below. If the sequence lists STOP, it sends STOP automatically before finishing. Alternatively, edit one named field and click its adjacent **Apply**; those individual changes are your own experiment.
5. Click **Save selected lesson**, then **Open saved result**. The desktop displays the exact folder path under `outputs/example-8-YYYYMMDD-HHMMSS-microseconds/`. In `report.html`, find this case, its saved readbacks and quality. Cards show the final value and **Recorded range**; after a sequence ends with STOP, a final output ACK can be zero. Use the **Scalar CSV** link (`scalars.csv`) to locate the earlier step values, and `commands.jsonl` in the saved folder for requests. Record the folder path with your notes. A failed save is not a saved result.
6. Click **STOP** and wait for disabled outputs/stop acknowledgement where present; then click **Stop simulation**. Open the saved result again. Opening the HTML report sends no device requests.

The website is a reading guide. Its links do not start the desktop or send controls. Only the localhost simulator is used; no board or wire is required.

### Exact examples and observations


**Output enable: required before Apply example.**

#### Apply and release one vibration-level event

| Step | Requests sent by Apply example | Expected software observation |
| --- | --- | --- |
| 1 | Vibration-switch level (`SIM:INPUT`) → `0` | After approximately 0.5 s: Vibration switch active (`VIBRATION:STATE`) = `0`. Apply inactive 0 and wait for a sampled release. |
| 2 | Vibration-switch level (`SIM:INPUT`) → `1` | After approximately 0.5 s: Vibration switch active (`VIBRATION:STATE`) = `1`. Apply active 1 and hold until a sampled active state is visible. |
| 3 | Vibration-switch level (`SIM:INPUT`) → `0` | After approximately 0.5 s: Vibration switch active (`VIBRATION:STATE`) = `0`. Release to 0; save the complete inactive→active→inactive trace. |
| 4 | STOP and disable outputs (`STOP`) → `1` | After approximately 0.5 s: ENABLED (`ENABLED`) = `0`; STOP:ACK (`STOP:ACK`) = `1`. The example sends STOP; confirm outputs are disabled before saving the run. |


### Named controls for your next attempt

| Control | Accepted range/options | Unit | Meaning |
| --- | --- | --- | --- |
| Vibration-switch level (`SIM:INPUT`) | Off / inactive (`0`); On / active (`1`) |  | Forced synthetic level: 0 inactive, 1 active. Polarity is a teaching convention, not verified wiring. |
| Minimum accepted edge spacing (`DEBOUNCE`) | 0 … 2 | s | The model rejects transitions closer than this interval; it does not simulate contact waveforms. |
| Sample interval (`SAMPLE:PERIOD`) | 0.05 … 10 | s | The examples assume 0.2 s sampling; a sample occurs no more often than this interval. |
| Acquisition request (`ACQ:ENABLE`) | Pause (`0`); Acquire (`1`) |  |  |
| Synthetic sample fault (`SIM:FAULT`) | Normal (`normal`); Freeze (`freeze`); Malformed (`malformed`); Disconnect (`disconnect`) |  | Freeze holds samples and eventually ages STALE; malformed invalidates; disconnect also stops outputs. Restoring normal does not re-enable outputs. |
| Enable outputs explicitly (`ENABLE`) | 0 … 1 |  |  |
| STOP and disable outputs (`STOP`) | 0 … 1 |  |  |

### What the numbers mean

| Readback | Unit | Model/equation | Interpretation | Evidence kind |
| --- | --- | --- | --- | --- |
| Vibration switch active (`VIBRATION:STATE`) |  | Forced fixture>0→1; fixture=0→0; debounce where available; PIR suppressed during warmup | Synthetic level with teaching polarity, not independently observed sensor feedback. | synthetic_sample |
| Accepted event count (`EVENT:COUNT`) | count | +1 on accepted inactive→active edge; sound case uses RAW>THRESHOLD with >0.5 s spacing | Synthetic events, not independently observed physical pulses; STOP does not reset this count. | synthetic_sample |
| Active-state red indicator (`IND:RED:ACK`) | % | 100×state if enabled, else 0 | Synthetic indicator duty acknowledgement. | accepted_command |
| Inactive-state green indicator (`IND:GREEN:ACK`) | % | 100×(1-state) if enabled, else 0 | Synthetic indicator duty acknowledgement. | accepted_command |
| Sample quality (`QUALITY`) |  | normal → GOOD; freeze with age > stale limit → STALE; malformed → INVALID; disconnect → DISCONNECTED | Synthetic freshness and fault status; does not certify hardware. | synthetic_sample |

### If the expected result does not appear

Check connected/fresh data first. Confirm **Load example** was followed by **Apply example**, and enable outputs only when required. Read the displayed failure; a requested value is different from an ACK. After STOP or restart, output enable must be requested again. Save any failure evidence before changing the experiment. Do not reuse a PASS from another case or run.

The checks above are expected behavior of authored synthetic models. An ACK is a simulated driver acknowledgement; it is not independent physical measurement. This page supplies no verified physical wiring, pin allocation, module identity or WAGO register map. Those require separate verification before connecting actual equipment.

[Return to the learning route](<../../site/more-examples_en.html>) · [Earlier full case reference](<../../site/lesson-8_en.html>) · [Editable route source](<../../docs/content/MORE_EXAMPLES_EN.md>)

B2 · GPIO digital input + indicator outputs

### Learning goal

Show raw/active/debounced states and event counter; distinguish input stop from indicator off.

### Principle and worked example

A vibration switch produces intermittent contact transitions. Count accepted events within a stated sampling and debounce policy. Event counts are not a calibrated vibration amplitude or frequency spectrum; short pulses may be missed by a polling interface.

### Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified Vibration switch module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

### Source and inspection

Source reference: `8.振动传感器实验.ipynb`. Original source SHA256:

`dcbd3739b2856ce52dd6b7995d1941bc5070db7f542a228f0da3bd86bd371b2b`

Signal GPIO17; red GPIO18, green GPIO27; Button default pull-up must be confirmed.

- Input device is not explicitly closed by source cleanup; indicator-only cleanup requires review.

### Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | 17, 18, 27 |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | Not explicitly recorded |

Verify module signal polarity, pull-up/down, supply and indicator resistors; reserve all three pins.

### PV reference 

SIM: `TRAIN:SIM:KIT:8:`  HW: `TRAIN:HW:KIT:8:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `VIBRATION:STATE` | enum | ro |  | sample |
| `EVENT:COUNT` | integer | ro | count | sample |
| `DEBOUNCE` | float | rw | s | configured parameter 0 .. 2 |
| `IND:RED:ACK` | float | ro | % | driver ack |
| `IND:GREEN:ACK` | float | ro | % | driver ack |

### Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 8. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

### Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Replay short impulses versus sustained active; count debounced events and update indicators. |
| invalid | Inject chatter, narrow pulses and invalid levels; document event versus polling limits. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Use the explicit proposed PV validation bounds; approve physical limits from the exact module before enabling its hardware backend. |
| stop | STOP requests the lesson-specific inactive state; verify acknowledgement deadline in simulation and later observe the physical state. Reconnect/restart requires explicit re-enable. |

### Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Operate the physical input several times; record observed polarity, event count and indicator relation.

### Editable physical connection record — draft

The rows below transcribe source observations only. No wire is approved by this table. Complete the destination terminal, physical-pin number, direction, voltage domain, supply/ground, driver stage, bus ownership, reference drawing and reviewer before physical use. Power and ground are deliberately not inferred.

| Observed source | Exact destination | Numbering | Direction / voltage | Verification evidence |
| --- | --- | --- | --- | --- |
| BCM 17 | UNVERIFIED — record exact equipment | BCM; physical pin unverified | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |
| BCM 18 | UNVERIFIED — record exact equipment | BCM; physical pin unverified | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |
| BCM 27 | UNVERIFIED — record exact equipment | BCM; physical pin unverified | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |

### Source and update record

Manual ID: `kit-8`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 16. Kit case 9-1: Active buzzer {#manual-kit-9-1}

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

Observe a bounded active-buzzer pulse

### Do one complete experiment

1. Open **Start_Kit_Examples.command** in this release. Select **case 9-1** in the lesson selector and click **Start simulation**. Wait for connected, fresh **SIM** data.
2. Choose a named example in the example selector. Click **Load example**: this fills the named controls and sends no device request.
3. If this page says the example requires output enable, click **Enable outputs**. Loading an example never enables outputs.
4. Click **Apply example** once. It sends the listed bounded sequence, waits for its observations and displays **PASS** or **FAIL** against model criteria. Watch the values while it runs; the panel may round them, while the automatic checks use the precise tolerances below. If the sequence lists STOP, it sends STOP automatically before finishing. Alternatively, edit one named field and click its adjacent **Apply**; those individual changes are your own experiment.
5. Click **Save selected lesson**, then **Open saved result**. The desktop displays the exact folder path under `outputs/example-9-1-YYYYMMDD-HHMMSS-microseconds/`. In `report.html`, find this case, its saved readbacks and quality. Cards show the final value and **Recorded range**; after a sequence ends with STOP, a final output ACK can be zero. Use the **Scalar CSV** link (`scalars.csv`) to locate the earlier step values, and `commands.jsonl` in the saved folder for requests. Record the folder path with your notes. A failed save is not a saved result.
6. Click **STOP** and wait for disabled outputs/stop acknowledgement where present; then click **Stop simulation**. Open the saved result again. Opening the HTML report sends no device requests.

The website is a reading guide. Its links do not start the desktop or send controls. Only the localhost simulator is used; no board or wire is required.

### Exact examples and observations

**Seeing a short pulse.** One native check missed the one-second ON observation under scheduling delay; the retained failure and later passing trace are separate evidence. For a slower manual lesson, set `BEEP:DURATION` to **3 s** with its adjacent **Apply**, enable outputs, then set `STATE:SET` to **On** and click that field's **Apply**. Observe ACK 1, automatic ACK 0 and disabled outputs, then save. Do not click **Apply example** for this variation: it restores its fixed one-second recipe. This desktop observation does not measure physical pulse timing.


**Output enable: required before Apply example.**

#### Observe a bounded active-buzzer pulse

| Step | Requests sent by Apply example | Expected software observation |
| --- | --- | --- |
| 1 | Beep duration (`BEEP:DURATION`) → `1`; Output request (`STATE:SET`) → `1` | After approximately 0.4 s: Accepted output state (`STATE:ACK`) = `1`. Prepare a one-second beep and explicitly send On. |
| 2 | Observe without a new request | After approximately 1.5 s: Accepted output state (`STATE:ACK`) = `0`; Output permission ACK (`ENABLED`) = `0`. Wait for the time limit and observe automatic disable. |
| 3 | STOP and disable outputs (`STOP`) → `1` | After approximately 0.5 s: Output permission ACK (`ENABLED`) = `0`; Stop acknowledgement (`STOP:ACK`) = `1`. The example sends STOP; confirm outputs are disabled before saving the run. |


### Named controls for your next attempt

| Control | Accepted range/options | Unit | Meaning |
| --- | --- | --- | --- |
| Unused fixture (this model) (`SIM:INPUT`) | 0 … 255 | unused | This case does not consume SIM:INPUT. Use the named commands or time-based channels below; changing this number has no device-specific effect. |
| Output request (`STATE:SET`) | Off / inactive (`0`); On / active (`1`) |  |  |
| Beep duration (`BEEP:DURATION`) | 0.05 … 10 | s |  |
| Sample interval (`SAMPLE:PERIOD`) | 0.05 … 10 | s | The examples assume 0.2 s sampling; a sample occurs no more often than this interval. |
| Acquisition request (`ACQ:ENABLE`) | Pause (`0`); Acquire (`1`) |  |  |
| Synthetic sample fault (`SIM:FAULT`) | Normal (`normal`); Freeze (`freeze`); Malformed (`malformed`); Disconnect (`disconnect`) |  | Freeze holds samples and eventually ages STALE; malformed invalidates; disconnect also stops outputs. Restoring normal does not re-enable outputs. |
| Enable outputs explicitly (`ENABLE`) | 0 … 1 |  |  |
| STOP and disable outputs (`STOP`) | 0 … 1 |  |  |

### What the numbers mean

| Readback | Unit | Model/equation | Interpretation | Evidence kind |
| --- | --- | --- | --- | --- |
| Accepted output state (`STATE:ACK`) |  | Accepted STATE:SET → STATE:ACK | Driver acknowledgement only; no relay contact, beam or sound measurement. | accepted_command |
| Output permission ACK (`ENABLED`) |  | Explicit ENABLE → 1; STOP → 0 | Accepted simulator permission, not observed electrical energization. | accepted_command |
| Stop acknowledgement (`STOP:ACK`) |  | STOP → 1 | Synthetic driver stop acknowledgement. | accepted_command |
| Sample quality (`QUALITY`) |  | normal → GOOD; freeze with age > stale limit → STALE; malformed → INVALID; disconnect → DISCONNECTED | Synthetic freshness and fault status; does not certify hardware. | synthetic_sample |

### If the expected result does not appear

Check connected/fresh data first. Confirm **Load example** was followed by **Apply example**, and enable outputs only when required. Read the displayed failure; a requested value is different from an ACK. After STOP or restart, output enable must be requested again. Save any failure evidence before changing the experiment. Do not reuse a PASS from another case or run.

The checks above are expected behavior of authored synthetic models. An ACK is a simulated driver acknowledgement; it is not independent physical measurement. This page supplies no verified physical wiring, pin allocation, module identity or WAGO register map. Those require separate verification before connecting actual equipment.

[Return to the learning route](<../../site/more-examples_en.html>) · [Earlier full case reference](<../../site/lesson-9-1_en.html>) · [Editable route source](<../../docs/content/MORE_EXAMPLES_EN.md>)

B7 · GPIO digital output

### Learning goal

Explain active-low logic, maximum demonstration duration and stop behavior.

### Principle and worked example

An active buzzer includes an oscillator and is controlled by an on/off signal. A duration command should terminate without blocking the user interface. Driver acknowledgement does not measure sound pressure or guarantee that the buzzer is audible.

### Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified Active buzzer module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

### Source and inspection

Source reference: `9-1.有源蜂鸣器实验.ipynb`. Original source SHA256:

`d4d1c08bbc01b7aab55574eb2448407293a6022bce8fc211ccd191b903d15f05`

GPIO17 Buzzer active_high=False; 0.5 s on/off.

- destroy() references undefined p_G and does not close bz.

### Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | 17 |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | Not explicitly recorded |

Confirm active buzzer, active-low trigger and module driver current; distinguish from passive buzzer.

### PV reference 

SIM: `TRAIN:SIM:KIT:9-1:`  HW: `TRAIN:HW:KIT:9-1:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `STATE:SET` | enum | wo |  | command 0 .. 1 |
| `STATE:ACK` | enum | ro |  | driver ack |
| `BEEP:DURATION` | float | rw | s | configured parameter 0.05 .. 10 |

### Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 9-1. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

### Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Single bounded beep and repeated sequence with inactive gaps. |
| invalid | Reject negative duration; stop interrupts a sequence rather than waiting for it to finish. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Use the explicit proposed PV validation bounds; approve physical limits from the exact module before enabling its hardware backend. |
| stop | STOP requests the lesson-specific inactive state; verify acknowledgement deadline in simulation and later observe the physical state. Reconnect/restart requires explicit re-enable. |

### Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Observe active/inactive polarity and bounded silence after stop, process exit and reconnect.

### Editable physical connection record — draft

The rows below transcribe source observations only. No wire is approved by this table. Complete the destination terminal, physical-pin number, direction, voltage domain, supply/ground, driver stage, bus ownership, reference drawing and reviewer before physical use. Power and ground are deliberately not inferred.

| Observed source | Exact destination | Numbering | Direction / voltage | Verification evidence |
| --- | --- | --- | --- | --- |
| BCM 17 | UNVERIFIED — record exact equipment | BCM; physical pin unverified | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |

### Source and update record

Manual ID: `kit-9-1`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 17. Kit case 9-2: Passive tonal buzzer {#manual-kit-9-2}

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

Prepare and play one simulated A4 tone

### Do one complete experiment

1. Open **Start_Kit_Examples.command** in this release. Select **case 9-2** in the lesson selector and click **Start simulation**. Wait for connected, fresh **SIM** data.
2. Choose a named example in the example selector. Click **Load example**: this fills the named controls and sends no device request.
3. If this page says the example requires output enable, click **Enable outputs**. Loading an example never enables outputs.
4. Click **Apply example** once. It sends the listed bounded sequence, waits for its observations and displays **PASS** or **FAIL** against model criteria. Watch the values while it runs; the panel may round them, while the automatic checks use the precise tolerances below. If the sequence lists STOP, it sends STOP automatically before finishing. Alternatively, edit one named field and click its adjacent **Apply**; those individual changes are your own experiment.
5. Click **Save selected lesson**, then **Open saved result**. The desktop displays the exact folder path under `outputs/example-9-2-YYYYMMDD-HHMMSS-microseconds/`. In `report.html`, find this case, its saved readbacks and quality. Cards show the final value and **Recorded range**; after a sequence ends with STOP, a final output ACK can be zero. Use the **Scalar CSV** link (`scalars.csv`) to locate the earlier step values, and `commands.jsonl` in the saved folder for requests. Record the folder path with your notes. A failed save is not a saved result.
6. Click **STOP** and wait for disabled outputs/stop acknowledgement where present; then click **Stop simulation**. Open the saved result again. Opening the HTML report sends no device requests.

The website is a reading guide. Its links do not start the desktop or send controls. Only the localhost simulator is used; no board or wire is required.

### Exact examples and observations


**Output enable: required before Apply example.**

#### Prepare and play one simulated A4 tone

| Step | Requests sent by Apply example | Expected software observation |
| --- | --- | --- |
| 1 | Tone frequency setting (`TONE:FREQUENCY`) → `440`; Tone duration (`TONE:DURATION`) → `1`; Play one simulated tone (`PLAY`) → `1` | After approximately 0.4 s: Simulated tone active (`PLAYING`) = `1`. Set 440 Hz and one second, then explicitly click PLAY. |
| 2 | Observe without a new request | After approximately 1.5 s: Simulated tone active (`PLAYING`) = `0`; Output permission ACK (`ENABLED`) = `0`. Wait for the tone timer; PLAYING returns to 0 and outputs disable. |
| 3 | STOP and disable outputs (`STOP`) → `1` | After approximately 0.5 s: Output permission ACK (`ENABLED`) = `0`; Stop acknowledgement (`STOP:ACK`) = `1`. The example sends STOP; confirm outputs are disabled before saving the run. |


### Named controls for your next attempt

| Control | Accepted range/options | Unit | Meaning |
| --- | --- | --- | --- |
| Unused fixture (this model) (`SIM:INPUT`) | 0 … 255 | unused | This case does not consume SIM:INPUT. Use the named commands or time-based channels below; changing this number has no device-specific effect. |
| Tone frequency setting (`TONE:FREQUENCY`) | 20 … 10000 | Hz | Stored setting; no sound is generated by the simulator. |
| Tone duration (`TONE:DURATION`) | 0.05 … 10 | s |  |
| Play one simulated tone (`PLAY`) | 0 … 1 |  |  |
| Sample interval (`SAMPLE:PERIOD`) | 0.05 … 10 | s | The examples assume 0.2 s sampling; a sample occurs no more often than this interval. |
| Acquisition request (`ACQ:ENABLE`) | Pause (`0`); Acquire (`1`) |  |  |
| Synthetic sample fault (`SIM:FAULT`) | Normal (`normal`); Freeze (`freeze`); Malformed (`malformed`); Disconnect (`disconnect`) |  | Freeze holds samples and eventually ages STALE; malformed invalidates; disconnect also stops outputs. Restoring normal does not re-enable outputs. |
| Enable outputs explicitly (`ENABLE`) | 0 … 1 |  |  |
| STOP and disable outputs (`STOP`) | 0 … 1 |  |  |

### What the numbers mean

| Readback | Unit | Model/equation | Interpretation | Evidence kind |
| --- | --- | --- | --- | --- |
| Simulated tone active (`PLAYING`) |  | PLAY → 1 for TONE:DURATION; then STOP | Time-bounded state only; no audio waveform. | accepted_command |
| Output permission ACK (`ENABLED`) |  | Explicit ENABLE → 1; STOP → 0 | Accepted simulator permission, not observed electrical energization. | accepted_command |
| Stop acknowledgement (`STOP:ACK`) |  | STOP → 1 | Synthetic driver stop acknowledgement. | accepted_command |
| Sample quality (`QUALITY`) |  | normal → GOOD; freeze with age > stale limit → STALE; malformed → INVALID; disconnect → DISCONNECTED | Synthetic freshness and fault status; does not certify hardware. | synthetic_sample |

### If the expected result does not appear

Check connected/fresh data first. Confirm **Load example** was followed by **Apply example**, and enable outputs only when required. Read the displayed failure; a requested value is different from an ACK. After STOP or restart, output enable must be requested again. Save any failure evidence before changing the experiment. Do not reuse a PASS from another case or run.

The checks above are expected behavior of authored synthetic models. An ACK is a simulated driver acknowledgement; it is not independent physical measurement. This page supplies no verified physical wiring, pin allocation, module identity or WAGO register map. Those require separate verification before connecting actual equipment.

[Return to the learning route](<../../site/more-examples_en.html>) · [Earlier full case reference](<../../site/lesson-9-2_en.html>) · [Editable route source](<../../docs/content/MORE_EXAMPLES_EN.md>)

B7 · GPIO tone/PWM

### Learning goal

Explain frequency, period and duration; keep music data provenance/licensing separate.

### Principle and worked example

A passive buzzer is driven by a time-varying waveform. Period T = 1 / frequency; 1000 Hz corresponds to 1 ms. A finite tone command needs a duration and cancellable playback. The simulated frequency is a command value, not an acoustic measurement.

### Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified Passive tonal buzzer module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

### Source and inspection

Source reference: `9-2.无源蜂鸣器实验.ipynb`. Original source SHA256:

`cbff434240a59e60ed0c6fc23c40d56702f11ca6f5d0678ffaf8f2d93fec85cd`

GPIO17 TonalBuzzer; source table spans 220..880 Hz and beat duration 0.5 s multiples; song loop begins at index 1.

- Source starts songs at index 1, skipping first note; resource closing and note/beat cardinality need review.

### Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | 17 |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | Not explicitly recorded |

Verify passive transducer, required driver and supported tone range; source frequencies are examples, not device limits.

### PV reference 

SIM: `TRAIN:SIM:KIT:9-2:`  HW: `TRAIN:HW:KIT:9-2:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `TONE:FREQUENCY` | float | rw | Hz | configured parameter 20 .. 10000 |
| `TONE:DURATION` | float | rw | s | configured parameter 0.05 .. 10 |
| `PLAY` | enum | wo |  | command 0 .. 1 |
| `PLAYING` | enum | ro |  | driver ack |

### Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 9-2. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

### Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Play a generated short tone sequence and pause gaps; keep stop responsive. |
| invalid | Reject unsupported frequency/duration and malformed sequence; compare note/beat lengths. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Use the explicit proposed PV validation bounds; approve physical limits from the exact module before enabling its hardware backend. |
| stop | STOP requests the lesson-specific inactive state; verify acknowledgement deadline in simulation and later observe the physical state. Reconnect/restart requires explicit re-enable. |

### Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Verify a few bounded tones and silence after stop; measure frequency if equipment is available.

### Editable physical connection record — draft

The rows below transcribe source observations only. No wire is approved by this table. Complete the destination terminal, physical-pin number, direction, voltage domain, supply/ground, driver stage, bus ownership, reference drawing and reviewer before physical use. Power and ground are deliberately not inferred.

| Observed source | Exact destination | Numbering | Direction / voltage | Verification evidence |
| --- | --- | --- | --- | --- |
| BCM 17 | UNVERIFIED — record exact equipment | BCM; physical pin unverified | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |

### Source and update record

Manual ID: `kit-9-2`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 18. Kit case 10: Reed switch {#manual-kit-10}

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

Activate and release a virtual reed switch

### Do one complete experiment

1. Open **Start_Kit_Examples.command** in this release. Select **case 10** in the lesson selector and click **Start simulation**. Wait for connected, fresh **SIM** data.
2. Choose a named example in the example selector. Click **Load example**: this fills the named controls and sends no device request.
3. If this page says the example requires output enable, click **Enable outputs**. Loading an example never enables outputs.
4. Click **Apply example** once. It sends the listed bounded sequence, waits for its observations and displays **PASS** or **FAIL** against model criteria. Watch the values while it runs; the panel may round them, while the automatic checks use the precise tolerances below. If the sequence lists STOP, it sends STOP automatically before finishing. Alternatively, edit one named field and click its adjacent **Apply**; those individual changes are your own experiment.
5. Click **Save selected lesson**, then **Open saved result**. The desktop displays the exact folder path under `outputs/example-10-YYYYMMDD-HHMMSS-microseconds/`. In `report.html`, find this case, its saved readbacks and quality. Cards show the final value and **Recorded range**; after a sequence ends with STOP, a final output ACK can be zero. Use the **Scalar CSV** link (`scalars.csv`) to locate the earlier step values, and `commands.jsonl` in the saved folder for requests. Record the folder path with your notes. A failed save is not a saved result.
6. Click **STOP** and wait for disabled outputs/stop acknowledgement where present; then click **Stop simulation**. Open the saved result again. Opening the HTML report sends no device requests.

The website is a reading guide. Its links do not start the desktop or send controls. Only the localhost simulator is used; no board or wire is required.

### Exact examples and observations


**Output enable: required before Apply example.**

#### Activate and release a virtual reed switch

| Step | Requests sent by Apply example | Expected software observation |
| --- | --- | --- |
| 1 | Reed-switch level (`SIM:INPUT`) → `0` | After approximately 0.5 s: Reed switch active (`REED:STATE`) = `0`. Apply inactive 0 and wait for a sampled release. |
| 2 | Reed-switch level (`SIM:INPUT`) → `1` | After approximately 0.5 s: Reed switch active (`REED:STATE`) = `1`. Apply active 1 and hold until a sampled active state is visible. |
| 3 | Reed-switch level (`SIM:INPUT`) → `0` | After approximately 0.5 s: Reed switch active (`REED:STATE`) = `0`. Release to 0; save the complete inactive→active→inactive trace. |
| 4 | STOP and disable outputs (`STOP`) → `1` | After approximately 0.5 s: ENABLED (`ENABLED`) = `0`; STOP:ACK (`STOP:ACK`) = `1`. The example sends STOP; confirm outputs are disabled before saving the run. |


### Named controls for your next attempt

| Control | Accepted range/options | Unit | Meaning |
| --- | --- | --- | --- |
| Reed-switch level (`SIM:INPUT`) | Off / inactive (`0`); On / active (`1`) |  | Forced synthetic level: 0 inactive, 1 active. Polarity is a teaching convention, not verified wiring. |
| Minimum accepted edge spacing (`DEBOUNCE`) | 0 … 2 | s | The model rejects transitions closer than this interval; it does not simulate contact waveforms. |
| Sample interval (`SAMPLE:PERIOD`) | 0.05 … 10 | s | The examples assume 0.2 s sampling; a sample occurs no more often than this interval. |
| Acquisition request (`ACQ:ENABLE`) | Pause (`0`); Acquire (`1`) |  |  |
| Synthetic sample fault (`SIM:FAULT`) | Normal (`normal`); Freeze (`freeze`); Malformed (`malformed`); Disconnect (`disconnect`) |  | Freeze holds samples and eventually ages STALE; malformed invalidates; disconnect also stops outputs. Restoring normal does not re-enable outputs. |
| Enable outputs explicitly (`ENABLE`) | 0 … 1 |  |  |
| STOP and disable outputs (`STOP`) | 0 … 1 |  |  |

### What the numbers mean

| Readback | Unit | Model/equation | Interpretation | Evidence kind |
| --- | --- | --- | --- | --- |
| Reed switch active (`REED:STATE`) |  | Forced fixture>0→1; fixture=0→0; debounce where available; PIR suppressed during warmup | Synthetic level with teaching polarity, not independently observed sensor feedback. | synthetic_sample |
| Accepted event count (`EVENT:COUNT`) | count | +1 on accepted inactive→active edge; sound case uses RAW>THRESHOLD with >0.5 s spacing | Synthetic events, not independently observed physical pulses; STOP does not reset this count. | synthetic_sample |
| Active-state red indicator (`IND:RED:ACK`) | % | 100×state if enabled, else 0 | Synthetic indicator duty acknowledgement. | accepted_command |
| Inactive-state green indicator (`IND:GREEN:ACK`) | % | 100×(1-state) if enabled, else 0 | Synthetic indicator duty acknowledgement. | accepted_command |
| Sample quality (`QUALITY`) |  | normal → GOOD; freeze with age > stale limit → STALE; malformed → INVALID; disconnect → DISCONNECTED | Synthetic freshness and fault status; does not certify hardware. | synthetic_sample |

### If the expected result does not appear

Check connected/fresh data first. Confirm **Load example** was followed by **Apply example**, and enable outputs only when required. Read the displayed failure; a requested value is different from an ACK. After STOP or restart, output enable must be requested again. Save any failure evidence before changing the experiment. Do not reuse a PASS from another case or run.

The checks above are expected behavior of authored synthetic models. An ACK is a simulated driver acknowledgement; it is not independent physical measurement. This page supplies no verified physical wiring, pin allocation, module identity or WAGO register map. Those require separate verification before connecting actual equipment.

[Return to the learning route](<../../site/more-examples_en.html>) · [Earlier full case reference](<../../site/lesson-10_en.html>) · [Editable route source](<../../docs/content/MORE_EXAMPLES_EN.md>)

B2 · GPIO digital input + indicator outputs

### Learning goal

Show raw/active/debounced states and event counter; distinguish input stop from indicator off.

### Principle and worked example

A reed switch changes its contact state in a magnetic field. It provides a threshold observation with mechanical hysteresis, not a magnetic-field magnitude. Verify the magnet position, contact rating, polarity and debounce behavior in the eventual physical profile.

### Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified Reed switch module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

### Source and inspection

Source reference: `10.干簧管传感器实验.ipynb`. Original source SHA256:

`9945f7e05b834efd92a983746e534894277865e64e254a10d6de2e9d0421d7fc`

Signal GPIO17; red GPIO18, green GPIO27; Button default pull-up must be confirmed.

- Input device is not explicitly closed by source cleanup; indicator-only cleanup requires review.

### Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | 17, 18, 27 |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | Not explicitly recorded |

Verify module signal polarity, pull-up/down, supply and indicator resistors; reserve all three pins.

### PV reference 

SIM: `TRAIN:SIM:KIT:10:`  HW: `TRAIN:HW:KIT:10:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `REED:STATE` | enum | ro |  | sample |
| `EVENT:COUNT` | integer | ro | count | sample |
| `DEBOUNCE` | float | rw | s | configured parameter 0 .. 2 |
| `IND:RED:ACK` | float | ro | % | driver ack |
| `IND:GREEN:ACK` | float | ro | % | driver ack |

### Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 10. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

### Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Replay magnet approach/removal and bounce; count debounced events and update indicators. |
| invalid | Inject chatter, narrow pulses and invalid levels; document event versus polling limits. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Use the explicit proposed PV validation bounds; approve physical limits from the exact module before enabling its hardware backend. |
| stop | STOP requests the lesson-specific inactive state; verify acknowledgement deadline in simulation and later observe the physical state. Reconnect/restart requires explicit re-enable. |

### Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Operate the physical input several times; record observed polarity, event count and indicator relation.

### Editable physical connection record — draft

The rows below transcribe source observations only. No wire is approved by this table. Complete the destination terminal, physical-pin number, direction, voltage domain, supply/ground, driver stage, bus ownership, reference drawing and reviewer before physical use. Power and ground are deliberately not inferred.

| Observed source | Exact destination | Numbering | Direction / voltage | Verification evidence |
| --- | --- | --- | --- | --- |
| BCM 17 | UNVERIFIED — record exact equipment | BCM; physical pin unverified | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |
| BCM 18 | UNVERIFIED — record exact equipment | BCM; physical pin unverified | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |
| BCM 27 | UNVERIFIED — record exact equipment | BCM; physical pin unverified | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |

### Source and update record

Manual ID: `kit-10`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 19. Kit case 11: U-slot photoelectric switch {#manual-kit-11}

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

Block and clear the virtual slot

### Do one complete experiment

1. Open **Start_Kit_Examples.command** in this release. Select **case 11** in the lesson selector and click **Start simulation**. Wait for connected, fresh **SIM** data.
2. Choose a named example in the example selector. Click **Load example**: this fills the named controls and sends no device request.
3. If this page says the example requires output enable, click **Enable outputs**. Loading an example never enables outputs.
4. Click **Apply example** once. It sends the listed bounded sequence, waits for its observations and displays **PASS** or **FAIL** against model criteria. Watch the values while it runs; the panel may round them, while the automatic checks use the precise tolerances below. If the sequence lists STOP, it sends STOP automatically before finishing. Alternatively, edit one named field and click its adjacent **Apply**; those individual changes are your own experiment.
5. Click **Save selected lesson**, then **Open saved result**. The desktop displays the exact folder path under `outputs/example-11-YYYYMMDD-HHMMSS-microseconds/`. In `report.html`, find this case, its saved readbacks and quality. Cards show the final value and **Recorded range**; after a sequence ends with STOP, a final output ACK can be zero. Use the **Scalar CSV** link (`scalars.csv`) to locate the earlier step values, and `commands.jsonl` in the saved folder for requests. Record the folder path with your notes. A failed save is not a saved result.
6. Click **STOP** and wait for disabled outputs/stop acknowledgement where present; then click **Stop simulation**. Open the saved result again. Opening the HTML report sends no device requests.

The website is a reading guide. Its links do not start the desktop or send controls. Only the localhost simulator is used; no board or wire is required.

### Exact examples and observations


**Output enable: required before Apply example.**

#### Block and clear the virtual slot

| Step | Requests sent by Apply example | Expected software observation |
| --- | --- | --- |
| 1 | Slot blocked level (`SIM:INPUT`) → `0` | After approximately 0.5 s: Slot blocked (`BLOCKED:STATE`) = `0`. Apply inactive 0 and wait for a sampled release. |
| 2 | Slot blocked level (`SIM:INPUT`) → `1` | After approximately 0.5 s: Slot blocked (`BLOCKED:STATE`) = `1`. Apply active 1 and hold until a sampled active state is visible. |
| 3 | Slot blocked level (`SIM:INPUT`) → `0` | After approximately 0.5 s: Slot blocked (`BLOCKED:STATE`) = `0`. Release to 0; save the complete inactive→active→inactive trace. |
| 4 | STOP and disable outputs (`STOP`) → `1` | After approximately 0.5 s: ENABLED (`ENABLED`) = `0`; STOP:ACK (`STOP:ACK`) = `1`. The example sends STOP; confirm outputs are disabled before saving the run. |


### Named controls for your next attempt

| Control | Accepted range/options | Unit | Meaning |
| --- | --- | --- | --- |
| Slot blocked level (`SIM:INPUT`) | Off / inactive (`0`); On / active (`1`) |  | Forced synthetic level: 0 inactive, 1 active. Polarity is a teaching convention, not verified wiring. |
| Minimum accepted edge spacing (`DEBOUNCE`) | 0 … 2 | s | The model rejects transitions closer than this interval; it does not simulate contact waveforms. |
| Sample interval (`SAMPLE:PERIOD`) | 0.05 … 10 | s | The examples assume 0.2 s sampling; a sample occurs no more often than this interval. |
| Acquisition request (`ACQ:ENABLE`) | Pause (`0`); Acquire (`1`) |  |  |
| Synthetic sample fault (`SIM:FAULT`) | Normal (`normal`); Freeze (`freeze`); Malformed (`malformed`); Disconnect (`disconnect`) |  | Freeze holds samples and eventually ages STALE; malformed invalidates; disconnect also stops outputs. Restoring normal does not re-enable outputs. |
| Enable outputs explicitly (`ENABLE`) | 0 … 1 |  |  |
| STOP and disable outputs (`STOP`) | 0 … 1 |  |  |

### What the numbers mean

| Readback | Unit | Model/equation | Interpretation | Evidence kind |
| --- | --- | --- | --- | --- |
| Slot blocked (`BLOCKED:STATE`) |  | Forced fixture>0→1; fixture=0→0; debounce where available; PIR suppressed during warmup | Synthetic level with teaching polarity, not independently observed sensor feedback. | synthetic_sample |
| Accepted event count (`EVENT:COUNT`) | count | +1 on accepted inactive→active edge; sound case uses RAW>THRESHOLD with >0.5 s spacing | Synthetic events, not independently observed physical pulses; STOP does not reset this count. | synthetic_sample |
| Active-state red indicator (`IND:RED:ACK`) | % | 100×state if enabled, else 0 | Synthetic indicator duty acknowledgement. | accepted_command |
| Inactive-state green indicator (`IND:GREEN:ACK`) | % | 100×(1-state) if enabled, else 0 | Synthetic indicator duty acknowledgement. | accepted_command |
| Sample quality (`QUALITY`) |  | normal → GOOD; freeze with age > stale limit → STALE; malformed → INVALID; disconnect → DISCONNECTED | Synthetic freshness and fault status; does not certify hardware. | synthetic_sample |

### If the expected result does not appear

Check connected/fresh data first. Confirm **Load example** was followed by **Apply example**, and enable outputs only when required. Read the displayed failure; a requested value is different from an ACK. After STOP or restart, output enable must be requested again. Save any failure evidence before changing the experiment. Do not reuse a PASS from another case or run.

The checks above are expected behavior of authored synthetic models. An ACK is a simulated driver acknowledgement; it is not independent physical measurement. This page supplies no verified physical wiring, pin allocation, module identity or WAGO register map. Those require separate verification before connecting actual equipment.

[Return to the learning route](<../../site/more-examples_en.html>) · [Earlier full case reference](<../../site/lesson-11_en.html>) · [Editable route source](<../../docs/content/MORE_EXAMPLES_EN.md>)

B2 · GPIO digital input + indicator outputs

### Learning goal

Show raw/active/debounced states and event counter; distinguish input stop from indicator off.

### Principle and worked example

A U-slot switch compares transmitted light with a receiver threshold. Blocking the slot changes a digital state. Pulse counting requires a documented minimum pulse width and event-rate limit; the module alone does not establish object speed or position.

### Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified U-slot photoelectric switch module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

### Source and inspection

Source reference: `11.U 型光电传感器实验.ipynb`. Original source SHA256:

`fe3c71e88aa0ffa03519ac70b4e9580bad65fa0274a3b4e6076a79c5ddf8cbef`

Signal GPIO17; red GPIO18, green GPIO27; Button default pull-up must be confirmed.

- Input device is not explicitly closed by source cleanup; indicator-only cleanup requires review.

### Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | 17, 18, 27 |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | Not explicitly recorded |

Verify module signal polarity, pull-up/down, supply and indicator resistors; reserve all three pins.

### PV reference 

SIM: `TRAIN:SIM:KIT:11:`  HW: `TRAIN:HW:KIT:11:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `BLOCKED:STATE` | enum | ro |  | sample |
| `EVENT:COUNT` | integer | ro | count | sample |
| `DEBOUNCE` | float | rw | s | configured parameter 0 .. 2 |
| `IND:RED:ACK` | float | ro | % | driver ack |
| `IND:GREEN:ACK` | float | ro | % | driver ack |

### Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 11. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

### Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Replay blocked/clear polarity; count debounced events and update indicators. |
| invalid | Inject chatter, narrow pulses and invalid levels; document event versus polling limits. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Use the explicit proposed PV validation bounds; approve physical limits from the exact module before enabling its hardware backend. |
| stop | STOP requests the lesson-specific inactive state; verify acknowledgement deadline in simulation and later observe the physical state. Reconnect/restart requires explicit re-enable. |

### Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Operate the physical input several times; record observed polarity, event count and indicator relation.

### Editable physical connection record — draft

The rows below transcribe source observations only. No wire is approved by this table. Complete the destination terminal, physical-pin number, direction, voltage domain, supply/ground, driver stage, bus ownership, reference drawing and reviewer before physical use. Power and ground are deliberately not inferred.

| Observed source | Exact destination | Numbering | Direction / voltage | Verification evidence |
| --- | --- | --- | --- | --- |
| BCM 17 | UNVERIFIED — record exact equipment | BCM; physical pin unverified | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |
| BCM 18 | UNVERIFIED — record exact equipment | BCM; physical pin unverified | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |
| BCM 27 | UNVERIFIED — record exact equipment | BCM; physical pin unverified | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |

### Source and update record

Manual ID: `kit-11`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 20. Kit case 12: ADC conversion module {#manual-kit-12}

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

Convert two ADC codes

### Do one complete experiment

1. Open **Start_Kit_Examples.command** in this release. Select **case 12** in the lesson selector and click **Start simulation**. Wait for connected, fresh **SIM** data.
2. Choose a named example in the example selector. Click **Load example**: this fills the named controls and sends no device request.
3. If this page says the example requires output enable, click **Enable outputs**. Loading an example never enables outputs.
4. Click **Apply example** once. It sends the listed bounded sequence, waits for its observations and displays **PASS** or **FAIL** against model criteria. Watch the values while it runs; the panel may round them, while the automatic checks use the precise tolerances below. If the sequence lists STOP, it sends STOP automatically before finishing. Alternatively, edit one named field and click its adjacent **Apply**; those individual changes are your own experiment.
5. Click **Save selected lesson**, then **Open saved result**. The desktop displays the exact folder path under `outputs/example-12-YYYYMMDD-HHMMSS-microseconds/`. In `report.html`, find this case, its saved readbacks and quality. Cards show the final value and **Recorded range**; after a sequence ends with STOP, a final output ACK can be zero. Use the **Scalar CSV** link (`scalars.csv`) to locate the earlier step values, and `commands.jsonl` in the saved folder for requests. Record the folder path with your notes. A failed save is not a saved result.
6. Click **STOP** and wait for disabled outputs/stop acknowledgement where present; then click **Stop simulation**. Open the saved result again. Opening the HTML report sends no device requests.

The website is a reading guide. Its links do not start the desktop or send controls. Only the localhost simulator is used; no board or wire is required.

### Exact examples and observations


**Output enable: required before Apply example.**

#### Convert two ADC codes

| Step | Requests sent by Apply example | Expected software observation |
| --- | --- | --- |
| 1 | ADC input code (`SIM:INPUT`) → `64` | After approximately 0.5 s: ADC conversion code (`ADC:RAW`) = `64`; Normalized conversion (`ADC:NORM`) ≈ `0.25098039215686274` ± 1e-09; Synthetic LED duty (`LED:DUTY:ACK`) ≈ `25.098039215686274` ± 1e-08. Apply code 64; compare raw, normalized and optional LED values. |
| 2 | ADC input code (`SIM:INPUT`) → `192` | After approximately 0.5 s: ADC conversion code (`ADC:RAW`) = `192`; Normalized conversion (`ADC:NORM`) ≈ `0.7529411764705882` ± 1e-09; Synthetic LED duty (`LED:DUTY:ACK`) ≈ `75.29411764705883` ± 1e-08. Apply code 192; the normalized value is 192/255. |
| 3 | ADC input code (`SIM:INPUT`) → `128` | After approximately 0.5 s: ADC conversion code (`ADC:RAW`) = `128`. Return the fixture to code 128 and save both plateaus. |
| 4 | STOP and disable outputs (`STOP`) → `1` | After approximately 0.5 s: Output permission ACK (`ENABLED`) = `0`; STOP:ACK (`STOP:ACK`) = `1`. The example sends STOP; confirm outputs are disabled before saving the run. |


### Named controls for your next attempt

| Control | Accepted range/options | Unit | Meaning |
| --- | --- | --- | --- |
| ADC input code (`SIM:INPUT`) | 0 … 255 | 8-bit code | Synthetic 0..255 converter code, not volts or a calibrated physical quantity. Raw is rounded/clipped; forced digital companion is 1 for any positive fixture, not an analog threshold. |
| ADC reference voltage (`ADC:VREF`) | 0.1 … 5 | V | Calculated voltage = ADC:NORM × VREF; no voltage PV is published and RAW/NORM do not change with VREF. |
| Sample interval (`SAMPLE:PERIOD`) | 0.05 … 10 | s | The examples assume 0.2 s sampling; a sample occurs no more often than this interval. |
| Acquisition request (`ACQ:ENABLE`) | Pause (`0`); Acquire (`1`) |  |  |
| Synthetic sample fault (`SIM:FAULT`) | Normal (`normal`); Freeze (`freeze`); Malformed (`malformed`); Disconnect (`disconnect`) |  | Freeze holds samples and eventually ages STALE; malformed invalidates; disconnect also stops outputs. Restoring normal does not re-enable outputs. |
| Enable outputs explicitly (`ENABLE`) | 0 … 1 |  |  |
| STOP and disable outputs (`STOP`) | 0 … 1 |  |  |

### What the numbers mean

| Readback | Unit | Model/equation | Interpretation | Evidence kind |
| --- | --- | --- | --- | --- |
| ADC conversion code (`ADC:RAW`) | count | round(clamp(SIM:INPUT,0,255)) | Synthetic 8-bit code, not an ADC hardware measurement. | synthetic_sample |
| Normalized conversion (`ADC:NORM`) | 1 | ADC:RAW/255; optional calculated volts=ADC:NORM×ADC:VREF | Derived dimensionless sample; volts are a calculation, not another PV. | synthetic_sample |
| Accepted ADC reference (`ADC:VREF`) | V | Configured value only | Accepted conversion reference; changing it leaves RAW/NORM unchanged. | accepted_configuration |
| Synthetic LED duty (`LED:DUTY:ACK`) | % | 100×ADC:NORM if enabled, else 0 | Simulated driver acknowledgement, not observed light output. | accepted_command |
| Output permission ACK (`ENABLED`) |  | Explicit ENABLE → 1; STOP → 0 | Accepted simulator permission, not observed electrical energization. | accepted_command |
| Sample quality (`QUALITY`) |  | normal → GOOD; freeze with age > stale limit → STALE; malformed → INVALID; disconnect → DISCONNECTED | Synthetic freshness and fault status; does not certify hardware. | synthetic_sample |

### If the expected result does not appear

Check connected/fresh data first. Confirm **Load example** was followed by **Apply example**, and enable outputs only when required. Read the displayed failure; a requested value is different from an ACK. After STOP or restart, output enable must be requested again. Save any failure evidence before changing the experiment. Do not reuse a PASS from another case or run.

The checks above are expected behavior of authored synthetic models. An ACK is a simulated driver acknowledgement; it is not independent physical measurement. This page supplies no verified physical wiring, pin allocation, module identity or WAGO register map. Those require separate verification before connecting actual equipment.

[Return to the learning route](<../../site/more-examples_en.html>) · [Earlier full case reference](<../../site/lesson-12_en.html>) · [Editable route source](<../../docs/content/MORE_EXAMPLES_EN.md>)

B3 · SPI MCP3008 + GPIO

### Learning goal

Derive voltage from measured reference, not an assumed 3.3 V; document code endpoint convention.

### Principle and worked example

MCP3008 has a native 10-bit conversion, but this teaching simulator uses a source-style 0 through 255 fixture scale. For this fixture, normalized value = code / 255 and ideal voltage = code × Vref / 255. Code 128 at a configured 3.3 V reference gives about 1.656 V. A future native 10-bit reader instead uses 0 through 1023 and denominator 1023. Keep the representation explicit; reference error, input range and source impedance require physical verification.

### Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified ADC conversion module module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

### Source and inspection

Source reference: `12.ADC模数转换模块实验.ipynb`. Original source SHA256:

`831dc560f28c511f91a8042a02e35d4c0cad3c8c1efecbb4cfbb6e37ad70223f`

MCP3008(channel=0), PWMLED(17), direct normalized input-to-duty link.

- No additional defect established in this static pass; this is not a correctness certificate.

### Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | 17 |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | 0 |

Verify exact analog module, supply/output swing, ADC reference and shared SPI/chip-select; allocate channels instead of reusing ch0 across simultaneous lessons.

### PV reference 

SIM: `TRAIN:SIM:KIT:12:`  HW: `TRAIN:HW:KIT:12:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `ADC:RAW` | integer | ro | count | sample |
| `ADC:NORM` | float | ro | 1 | sample |
| `ADC:VREF` | float | rw | V | configured parameter 0.1 .. 5 |
| `LED:DUTY:ACK` | float | ro | % | driver ack |

### Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 12. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

### Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | sweep ADC endpoints and midscale |
| invalid | Reject raw beyond ADC resolution and invalid normalized values. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Use the explicit proposed PV validation bounds; approve physical limits from the exact module before enabling its hardware backend. |
| stop | STOP requests the lesson-specific inactive state; verify acknowledgement deadline in simulation and later observe the physical state. Reconnect/restart requires explicit re-enable. |

### Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Apply verified reference/midscale input and compare raw code, normalized value and LED duty.

### Editable physical connection record — draft

The rows below transcribe source observations only. No wire is approved by this table. Complete the destination terminal, physical-pin number, direction, voltage domain, supply/ground, driver stage, bus ownership, reference drawing and reviewer before physical use. Power and ground are deliberately not inferred.

| Observed source | Exact destination | Numbering | Direction / voltage | Verification evidence |
| --- | --- | --- | --- | --- |
| BCM 17 | UNVERIFIED — record exact equipment | BCM; physical pin unverified | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |
| ADC channel 0 | UNVERIFIED — record exact equipment | Source channel only | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |

### Source and update record

Manual ID: `kit-12`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 21. Kit case 13: Rain detector {#manual-kit-13}

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

Compare synthetic wetness codes

### Do one complete experiment

1. Open **Start_Kit_Examples.command** in this release. Select **case 13** in the lesson selector and click **Start simulation**. Wait for connected, fresh **SIM** data.
2. Choose a named example in the example selector. Click **Load example**: this fills the named controls and sends no device request.
3. If this page says the example requires output enable, click **Enable outputs**. Loading an example never enables outputs.
4. Click **Apply example** once. It sends the listed bounded sequence, waits for its observations and displays **PASS** or **FAIL** against model criteria. Watch the values while it runs; the panel may round them, while the automatic checks use the precise tolerances below. If the sequence lists STOP, it sends STOP automatically before finishing. Alternatively, edit one named field and click its adjacent **Apply**; those individual changes are your own experiment.
5. Click **Save selected lesson**, then **Open saved result**. The desktop displays the exact folder path under `outputs/example-13-YYYYMMDD-HHMMSS-microseconds/`. In `report.html`, find this case, its saved readbacks and quality. Cards show the final value and **Recorded range**; after a sequence ends with STOP, a final output ACK can be zero. Use the **Scalar CSV** link (`scalars.csv`) to locate the earlier step values, and `commands.jsonl` in the saved folder for requests. Record the folder path with your notes. A failed save is not a saved result.
6. Click **STOP** and wait for disabled outputs/stop acknowledgement where present; then click **Stop simulation**. Open the saved result again. Opening the HTML report sends no device requests.

The website is a reading guide. Its links do not start the desktop or send controls. Only the localhost simulator is used; no board or wire is required.

### Exact examples and observations


**Output enable: not required by this example.**

#### Compare synthetic wetness codes

| Step | Requests sent by Apply example | Expected software observation |
| --- | --- | --- |
| 1 | Rain analog code (`SIM:INPUT`) → `64` | After approximately 0.5 s: ADC conversion code (`ADC:RAW`) = `64`; Normalized conversion (`ADC:NORM`) ≈ `0.25098039215686274` ± 1e-09. Apply code 64; compare raw, normalized and optional LED values. |
| 2 | Rain analog code (`SIM:INPUT`) → `192` | After approximately 0.5 s: ADC conversion code (`ADC:RAW`) = `192`; Normalized conversion (`ADC:NORM`) ≈ `0.7529411764705882` ± 1e-09. Apply code 192; the normalized value is 192/255. |
| 3 | Rain analog code (`SIM:INPUT`) → `128` | After approximately 0.5 s: ADC conversion code (`ADC:RAW`) = `128`. Return the fixture to code 128 and save both plateaus. |


### Named controls for your next attempt

| Control | Accepted range/options | Unit | Meaning |
| --- | --- | --- | --- |
| Rain analog code (`SIM:INPUT`) | 0 … 255 | 8-bit code | Synthetic 0..255 converter code, not volts or a calibrated physical quantity. Raw is rounded/clipped; forced digital companion is 1 for any positive fixture, not an analog threshold. |
| ADC reference voltage (`ADC:VREF`) | 0.1 … 5 | V | Calculated voltage = ADC:NORM × VREF; no voltage PV is published and RAW/NORM do not change with VREF. |
| Sample interval (`SAMPLE:PERIOD`) | 0.05 … 10 | s | The examples assume 0.2 s sampling; a sample occurs no more often than this interval. |
| Acquisition request (`ACQ:ENABLE`) | Pause (`0`); Acquire (`1`) |  |  |
| Synthetic sample fault (`SIM:FAULT`) | Normal (`normal`); Freeze (`freeze`); Malformed (`malformed`); Disconnect (`disconnect`) |  | Freeze holds samples and eventually ages STALE; malformed invalidates; disconnect also stops outputs. Restoring normal does not re-enable outputs. |

### What the numbers mean

| Readback | Unit | Model/equation | Interpretation | Evidence kind |
| --- | --- | --- | --- | --- |
| ADC conversion code (`ADC:RAW`) | count | round(clamp(SIM:INPUT,0,255)) | Synthetic 8-bit code, not an ADC hardware measurement. | synthetic_sample |
| Normalized conversion (`ADC:NORM`) | 1 | ADC:RAW/255; optional calculated volts=ADC:NORM×ADC:VREF | Derived dimensionless sample; volts are a calculation, not another PV. | synthetic_sample |
| Rain digital companion (`RAIN:DIGITAL`) |  | Forced fixture>0→1; fixture=0→0; debounce where available; PIR suppressed during warmup | Synthetic level with teaching polarity, not independently observed sensor feedback. | synthetic_sample |
| Sample quality (`QUALITY`) |  | normal → GOOD; freeze with age > stale limit → STALE; malformed → INVALID; disconnect → DISCONNECTED | Synthetic freshness and fault status; does not certify hardware. | synthetic_sample |

### If the expected result does not appear

Check connected/fresh data first. Confirm **Load example** was followed by **Apply example**, and enable outputs only when required. Read the displayed failure; a requested value is different from an ACK. After STOP or restart, output enable must be requested again. Save any failure evidence before changing the experiment. Do not reuse a PASS from another case or run.

The checks above are expected behavior of authored synthetic models. An ACK is a simulated driver acknowledgement; it is not independent physical measurement. This page supplies no verified physical wiring, pin allocation, module identity or WAGO register map. Those require separate verification before connecting actual equipment.

[Return to the learning route](<../../site/more-examples_en.html>) · [Earlier full case reference](<../../site/lesson-13_en.html>) · [Editable route source](<../../docs/content/MORE_EXAMPLES_EN.md>)

B3 · SPI MCP3008 + GPIO

### Learning goal

Include electrode corrosion/cleaning, raw scaling and comparator adjustment.

### Principle and worked example

A rain board often exposes analog response and a comparator output. Compare raw ADC code with the digital threshold. Moisture, contamination and electrode corrosion alter the response; an uncalibrated raw code is not rainfall amount or a reliable leak alarm.

### Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified Rain detector module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

### Source and inspection

Source reference: `13.雨滴探测传感器实验.ipynb`. Original source SHA256:

`d00861f71120faf2b01e1f14fdfa60acd1d4675204c2a385ecb9ef6fea5dffe3`

DO Button(17), MCP3008 ch0 mapped 0..100, sample 0.2 s.

- No additional defect established in this static pass; this is not a correctness certificate.

### Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | 17 |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | 0 |

Verify exact analog module, supply/output swing, ADC reference and shared SPI/chip-select; allocate channels instead of reusing ch0 across simultaneous lessons.

### PV reference 

SIM: `TRAIN:SIM:KIT:13:`  HW: `TRAIN:HW:KIT:13:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `ADC:RAW` | integer | ro | count | sample |
| `ADC:NORM` | float | ro | 1 | sample |
| `ADC:VREF` | float | rw | V | configured parameter 0.1 .. 5 |
| `RAIN:DIGITAL` | enum | ro |  | sample |

### Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 13. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

### Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | dry/wet trend and digital threshold |
| invalid | Reject NaN; compare inconsistent analog/digital signals. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Reject invalid acquisition settings; no actuator limit test for this input-only lesson. |
| stop | Not an actuator lesson; pausing acquisition marks quality PAUSED and preserves the last sample timestamp. |

### Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Observe repeatable dry/wet change and comparator setting; do not label percent as calibrated rainfall.

### Editable physical connection record — draft

The rows below transcribe source observations only. No wire is approved by this table. Complete the destination terminal, physical-pin number, direction, voltage domain, supply/ground, driver stage, bus ownership, reference drawing and reviewer before physical use. Power and ground are deliberately not inferred.

| Observed source | Exact destination | Numbering | Direction / voltage | Verification evidence |
| --- | --- | --- | --- | --- |
| BCM 17 | UNVERIFIED — record exact equipment | BCM; physical pin unverified | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |
| ADC channel 0 | UNVERIFIED — record exact equipment | Source channel only | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |

### Source and update record

Manual ID: `kit-13`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 22. Kit case 14: PS2 joystick {#manual-kit-14}

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

Find the joystick centre and two directions

### Do one complete experiment

1. Open **Start_Kit_Examples.command** in this release. Select **case 14** in the lesson selector and click **Start simulation**. Wait for connected, fresh **SIM** data.
2. Choose a named example in the example selector. Click **Load example**: this fills the named controls and sends no device request.
3. If this page says the example requires output enable, click **Enable outputs**. Loading an example never enables outputs.
4. Click **Apply example** once. It sends the listed bounded sequence, waits for its observations and displays **PASS** or **FAIL** against model criteria. Watch the values while it runs; the panel may round them, while the automatic checks use the precise tolerances below. If the sequence lists STOP, it sends STOP automatically before finishing. Alternatively, edit one named field and click its adjacent **Apply**; those individual changes are your own experiment.
5. Click **Save selected lesson**, then **Open saved result**. The desktop displays the exact folder path under `outputs/example-14-YYYYMMDD-HHMMSS-microseconds/`. In `report.html`, find this case, its saved readbacks and quality. Cards show the final value and **Recorded range**; after a sequence ends with STOP, a final output ACK can be zero. Use the **Scalar CSV** link (`scalars.csv`) to locate the earlier step values, and `commands.jsonl` in the saved folder for requests. Record the folder path with your notes. A failed save is not a saved result.
6. Click **STOP** and wait for disabled outputs/stop acknowledgement where present; then click **Stop simulation**. Open the saved result again. Opening the HTML report sends no device requests.

The website is a reading guide. Its links do not start the desktop or send controls. Only the localhost simulator is used; no board or wire is required.

### Exact examples and observations


**Output enable: not required by this example.**

#### Find the joystick centre and two directions

| Step | Requests sent by Apply example | Expected software observation |
| --- | --- | --- |
| 1 | Joystick centre half-width (`DEADBAND`) → `15`; Joystick X code (Y=255-X; Z=X) (`SIM:INPUT`) → `128` | After approximately 0.5 s: Model direction code (`DIRECTION`) = `0`; Joystick X code (`X:RAW`) = `128`; Coupled joystick Y code (`Y:RAW`) = `127`; Coupled joystick Z code (`Z:RAW`) = `128`. Use a 15-count centre half-width and input 128. |
| 2 | Joystick X code (Y=255-X; Z=X) (`SIM:INPUT`) → `220` | After approximately 0.5 s: Model direction code (`DIRECTION`) = `1`; Coupled joystick Y code (`Y:RAW`) = `35`. Move the coupled fixture high to 220; direction is 1. |
| 3 | Joystick X code (Y=255-X; Z=X) (`SIM:INPUT`) → `30` | After approximately 0.5 s: Model direction code (`DIRECTION`) = `2`; Coupled joystick Y code (`Y:RAW`) = `225`. Move low to 30; direction is 2. |
| 4 | Joystick X code (Y=255-X; Z=X) (`SIM:INPUT`) → `128` | After approximately 0.5 s: Model direction code (`DIRECTION`) = `0`. Return to centre 128 and save the three states. |


### Named controls for your next attempt

| Control | Accepted range/options | Unit | Meaning |
| --- | --- | --- | --- |
| Joystick X code (Y=255-X; Z=X) (`SIM:INPUT`) | 0 … 255 | 8-bit code | Synthetic 0..255 converter code, not volts or a calibrated physical quantity. Raw is rounded/clipped; forced digital companion is 1 for any positive fixture, not an analog threshold. |
| Joystick centre half-width (`DEADBAND`) | 0 … 127 | count | Centre test uses \|X - 127.5\| <= DEADBAND; Y is 255-X and Z equals X in this one-input model. |
| Sample interval (`SAMPLE:PERIOD`) | 0.05 … 10 | s | The examples assume 0.2 s sampling; a sample occurs no more often than this interval. |
| Acquisition request (`ACQ:ENABLE`) | Pause (`0`); Acquire (`1`) |  |  |
| Synthetic sample fault (`SIM:FAULT`) | Normal (`normal`); Freeze (`freeze`); Malformed (`malformed`); Disconnect (`disconnect`) |  | Freeze holds samples and eventually ages STALE; malformed invalidates; disconnect also stops outputs. Restoring normal does not re-enable outputs. |

### What the numbers mean

| Readback | Unit | Model/equation | Interpretation | Evidence kind |
| --- | --- | --- | --- | --- |
| Joystick X code (`X:RAW`) | count | round(clamp(input,0,255)) | One-dimensional fixture; axes cannot be varied independently. | synthetic_sample |
| Coupled joystick Y code (`Y:RAW`) | count | 255-X:RAW | Synthetic complementary axis, not independent joystick measurement. | synthetic_sample |
| Coupled joystick Z code (`Z:RAW`) | count | X:RAW | Synthetic copy of X, not an independent press axis. | synthetic_sample |
| Model direction code (`DIRECTION`) |  | Joystick: centre=0/high=1/low=2; encoder: input>=0→1; fan: ACK>=0→1 | Case-specific synthetic state; zero-speed fan and held encoder report 1. | synthetic_sample |
| Sample quality (`QUALITY`) |  | normal → GOOD; freeze with age > stale limit → STALE; malformed → INVALID; disconnect → DISCONNECTED | Synthetic freshness and fault status; does not certify hardware. | synthetic_sample |

### If the expected result does not appear

Check connected/fresh data first. Confirm **Load example** was followed by **Apply example**, and enable outputs only when required. Read the displayed failure; a requested value is different from an ACK. After STOP or restart, output enable must be requested again. Save any failure evidence before changing the experiment. Do not reuse a PASS from another case or run.

The checks above are expected behavior of authored synthetic models. An ACK is a simulated driver acknowledgement; it is not independent physical measurement. This page supplies no verified physical wiring, pin allocation, module identity or WAGO register map. Those require separate verification before connecting actual equipment.

[Return to the learning route](<../../site/more-examples_en.html>) · [Earlier full case reference](<../../site/lesson-14_en.html>) · [Editable route source](<../../docs/content/MORE_EXAMPLES_EN.md>)

B3 · SPI MCP3008

### Learning goal

Explain analog switch channel, calibration and independent axes before direction decoding.

### Principle and worked example

A joystick uses two potentiometers and often a push switch. Center each axis and define a deadband around the measured center to avoid jitter. Normalization can use (code − center) / span, with separate spans on either side. Confirm the source Z channel and real module pin labels before use.

### Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified PS2 joystick module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

### Source and inspection

Source reference: `14.PS2操纵杆实验.ipynb`. Original source SHA256:

`5708b1c26e51a5f607c543e5f84813718a233937cf449b6354eea4866dea5be7`

MCP3008 ch0/1/2; normalized*1024 then map 0..1023 to 0..255; thresholds 30/225 and center about 125.

- Multiplication by 1024 then 1023 mapping can overshoot; verify axis labels, press logic and branch priority.

### Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | Not explicitly recorded |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | 0, 1, 2 |

Verify exact analog module, supply/output swing, ADC reference and shared SPI/chip-select; allocate channels instead of reusing ch0 across simultaneous lessons.

### PV reference 

SIM: `TRAIN:SIM:KIT:14:`  HW: `TRAIN:HW:KIT:14:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `X:RAW` | integer | ro | count | sample |
| `Y:RAW` | integer | ro | count | sample |
| `Z:RAW` | integer | ro | count | sample |
| `DIRECTION` | enum | ro |  | sample |
| `DEADBAND` | float | rw | count | configured parameter 0 .. 127 |

### Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 14. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

### Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | center, cardinal/diagonal directions and press |
| invalid | Test full-scale rounding, deadband boundaries and direction priority. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Reject invalid acquisition settings; no actuator limit test for this input-only lesson. |
| stop | Not an actuator lesson; pausing acquisition marks quality PAUSED and preserves the last sample timestamp. |

### Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Record actual channel/axis/sign/press mapping and neutral deadband.

### Editable physical connection record — draft

The rows below transcribe source observations only. No wire is approved by this table. Complete the destination terminal, physical-pin number, direction, voltage domain, supply/ground, driver stage, bus ownership, reference drawing and reviewer before physical use. Power and ground are deliberately not inferred.

| Observed source | Exact destination | Numbering | Direction / voltage | Verification evidence |
| --- | --- | --- | --- | --- |
| ADC channel 0 | UNVERIFIED — record exact equipment | Source channel only | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |
| ADC channel 1 | UNVERIFIED — record exact equipment | Source channel only | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |
| ADC channel 2 | UNVERIFIED — record exact equipment | Source channel only | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |

### Source and update record

Manual ID: `kit-14`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 23. Kit case 15: Potentiometer {#manual-kit-15}

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

Turn a virtual potentiometer

### Do one complete experiment

1. Open **Start_Kit_Examples.command** in this release. Select **case 15** in the lesson selector and click **Start simulation**. Wait for connected, fresh **SIM** data.
2. Choose a named example in the example selector. Click **Load example**: this fills the named controls and sends no device request.
3. If this page says the example requires output enable, click **Enable outputs**. Loading an example never enables outputs.
4. Click **Apply example** once. It sends the listed bounded sequence, waits for its observations and displays **PASS** or **FAIL** against model criteria. Watch the values while it runs; the panel may round them, while the automatic checks use the precise tolerances below. If the sequence lists STOP, it sends STOP automatically before finishing. Alternatively, edit one named field and click its adjacent **Apply**; those individual changes are your own experiment.
5. Click **Save selected lesson**, then **Open saved result**. The desktop displays the exact folder path under `outputs/example-15-YYYYMMDD-HHMMSS-microseconds/`. In `report.html`, find this case, its saved readbacks and quality. Cards show the final value and **Recorded range**; after a sequence ends with STOP, a final output ACK can be zero. Use the **Scalar CSV** link (`scalars.csv`) to locate the earlier step values, and `commands.jsonl` in the saved folder for requests. Record the folder path with your notes. A failed save is not a saved result.
6. Click **STOP** and wait for disabled outputs/stop acknowledgement where present; then click **Stop simulation**. Open the saved result again. Opening the HTML report sends no device requests.

The website is a reading guide. Its links do not start the desktop or send controls. Only the localhost simulator is used; no board or wire is required.

### Exact examples and observations


**Output enable: required before Apply example.**

#### Turn a virtual potentiometer

| Step | Requests sent by Apply example | Expected software observation |
| --- | --- | --- |
| 1 | Potentiometer wiper code (`SIM:INPUT`) → `64` | After approximately 0.5 s: ADC conversion code (`ADC:RAW`) = `64`; Normalized conversion (`ADC:NORM`) ≈ `0.25098039215686274` ± 1e-09; Synthetic LED duty (`LED:DUTY:ACK`) ≈ `25.098039215686274` ± 1e-08. Apply code 64; compare raw, normalized and optional LED values. |
| 2 | Potentiometer wiper code (`SIM:INPUT`) → `192` | After approximately 0.5 s: ADC conversion code (`ADC:RAW`) = `192`; Normalized conversion (`ADC:NORM`) ≈ `0.7529411764705882` ± 1e-09; Synthetic LED duty (`LED:DUTY:ACK`) ≈ `75.29411764705883` ± 1e-08. Apply code 192; the normalized value is 192/255. |
| 3 | Potentiometer wiper code (`SIM:INPUT`) → `128` | After approximately 0.5 s: ADC conversion code (`ADC:RAW`) = `128`. Return the fixture to code 128 and save both plateaus. |
| 4 | STOP and disable outputs (`STOP`) → `1` | After approximately 0.5 s: Output permission ACK (`ENABLED`) = `0`; STOP:ACK (`STOP:ACK`) = `1`. The example sends STOP; confirm outputs are disabled before saving the run. |


### Named controls for your next attempt

| Control | Accepted range/options | Unit | Meaning |
| --- | --- | --- | --- |
| Potentiometer wiper code (`SIM:INPUT`) | 0 … 255 | 8-bit code | Synthetic 0..255 converter code, not volts or a calibrated physical quantity. Raw is rounded/clipped; forced digital companion is 1 for any positive fixture, not an analog threshold. |
| ADC reference voltage (`ADC:VREF`) | 0.1 … 5 | V | Calculated voltage = ADC:NORM × VREF; no voltage PV is published and RAW/NORM do not change with VREF. |
| Sample interval (`SAMPLE:PERIOD`) | 0.05 … 10 | s | The examples assume 0.2 s sampling; a sample occurs no more often than this interval. |
| Acquisition request (`ACQ:ENABLE`) | Pause (`0`); Acquire (`1`) |  |  |
| Synthetic sample fault (`SIM:FAULT`) | Normal (`normal`); Freeze (`freeze`); Malformed (`malformed`); Disconnect (`disconnect`) |  | Freeze holds samples and eventually ages STALE; malformed invalidates; disconnect also stops outputs. Restoring normal does not re-enable outputs. |
| Enable outputs explicitly (`ENABLE`) | 0 … 1 |  |  |
| STOP and disable outputs (`STOP`) | 0 … 1 |  |  |

### What the numbers mean

| Readback | Unit | Model/equation | Interpretation | Evidence kind |
| --- | --- | --- | --- | --- |
| ADC conversion code (`ADC:RAW`) | count | round(clamp(SIM:INPUT,0,255)) | Synthetic 8-bit code, not an ADC hardware measurement. | synthetic_sample |
| Normalized conversion (`ADC:NORM`) | 1 | ADC:RAW/255; optional calculated volts=ADC:NORM×ADC:VREF | Derived dimensionless sample; volts are a calculation, not another PV. | synthetic_sample |
| Accepted ADC reference (`ADC:VREF`) | V | Configured value only | Accepted conversion reference; changing it leaves RAW/NORM unchanged. | accepted_configuration |
| Synthetic LED duty (`LED:DUTY:ACK`) | % | 100×ADC:NORM if enabled, else 0 | Simulated driver acknowledgement, not observed light output. | accepted_command |
| Output permission ACK (`ENABLED`) |  | Explicit ENABLE → 1; STOP → 0 | Accepted simulator permission, not observed electrical energization. | accepted_command |
| Sample quality (`QUALITY`) |  | normal → GOOD; freeze with age > stale limit → STALE; malformed → INVALID; disconnect → DISCONNECTED | Synthetic freshness and fault status; does not certify hardware. | synthetic_sample |

### If the expected result does not appear

Check connected/fresh data first. Confirm **Load example** was followed by **Apply example**, and enable outputs only when required. Read the displayed failure; a requested value is different from an ACK. After STOP or restart, output enable must be requested again. Save any failure evidence before changing the experiment. Do not reuse a PASS from another case or run.

The checks above are expected behavior of authored synthetic models. An ACK is a simulated driver acknowledgement; it is not independent physical measurement. This page supplies no verified physical wiring, pin allocation, module identity or WAGO register map. Those require separate verification before connecting actual equipment.

[Return to the learning route](<../../site/more-examples_en.html>) · [Earlier full case reference](<../../site/lesson-15_en.html>) · [Editable route source](<../../docs/content/MORE_EXAMPLES_EN.md>)

B3 · SPI MCP3008 + GPIO

### Learning goal

Show three potentiometer terminals, wiper and reference supply.

### Principle and worked example

A potentiometer forms an adjustable divider. With a high-impedance ADC input, wiper voltage ideally tracks position between the end terminals. Mapping normalized ADC value to LED duty is a teaching transfer function; loading, taper and endpoint resistance can make the physical response nonlinear.

### Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified Potentiometer module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

### Source and inspection

Source reference: `15.电位器传感器实验.ipynb`. Original source SHA256:

`f1c3b3e3209c4ebca46ddffcbb22ba3ad4b2904aade8406ba4ad54164dbe6b01`

MCP3008 ch0; printed normalized*1000; PWMLED GPIO17; 0.5 s.

- No additional defect established in this static pass; this is not a correctness certificate.

### Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | 17 |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | 0 |

Verify exact analog module, supply/output swing, ADC reference and shared SPI/chip-select; allocate channels instead of reusing ch0 across simultaneous lessons.

### PV reference 

SIM: `TRAIN:SIM:KIT:15:`  HW: `TRAIN:HW:KIT:15:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `ADC:RAW` | integer | ro | count | sample |
| `ADC:NORM` | float | ro | 1 | sample |
| `ADC:VREF` | float | rw | V | configured parameter 0.1 .. 5 |
| `LED:DUTY:ACK` | float | ro | % | driver ack |

### Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 15. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

### Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | monotonic sweep and LED duty |
| invalid | Inject wiper disconnection, endpoints and invalid reference. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Use the explicit proposed PV validation bounds; approve physical limits from the exact module before enabling its hardware backend. |
| stop | STOP requests the lesson-specific inactive state; verify acknowledgement deadline in simulation and later observe the physical state. Reconnect/restart requires explicit re-enable. |

### Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Measure endpoint and midpoint voltages and observe monotonicity.

### Editable physical connection record — draft

The rows below transcribe source observations only. No wire is approved by this table. Complete the destination terminal, physical-pin number, direction, voltage domain, supply/ground, driver stage, bus ownership, reference drawing and reviewer before physical use. Power and ground are deliberately not inferred.

| Observed source | Exact destination | Numbering | Direction / voltage | Verification evidence |
| --- | --- | --- | --- | --- |
| BCM 17 | UNVERIFIED — record exact equipment | BCM; physical pin unverified | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |
| ADC channel 0 | UNVERIFIED — record exact equipment | Source channel only | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |

### Source and update record

Manual ID: `kit-15`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 24. Kit case 16: Analog Hall sensor {#manual-kit-16}

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

Compare relative Hall bands

### Do one complete experiment

1. Open **Start_Kit_Examples.command** in this release. Select **case 16** in the lesson selector and click **Start simulation**. Wait for connected, fresh **SIM** data.
2. Choose a named example in the example selector. Click **Load example**: this fills the named controls and sends no device request.
3. If this page says the example requires output enable, click **Enable outputs**. Loading an example never enables outputs.
4. Click **Apply example** once. It sends the listed bounded sequence, waits for its observations and displays **PASS** or **FAIL** against model criteria. Watch the values while it runs; the panel may round them, while the automatic checks use the precise tolerances below. If the sequence lists STOP, it sends STOP automatically before finishing. Alternatively, edit one named field and click its adjacent **Apply**; those individual changes are your own experiment.
5. Click **Save selected lesson**, then **Open saved result**. The desktop displays the exact folder path under `outputs/example-16-YYYYMMDD-HHMMSS-microseconds/`. In `report.html`, find this case, its saved readbacks and quality. Cards show the final value and **Recorded range**; after a sequence ends with STOP, a final output ACK can be zero. Use the **Scalar CSV** link (`scalars.csv`) to locate the earlier step values, and `commands.jsonl` in the saved folder for requests. Record the folder path with your notes. A failed save is not a saved result.
6. Click **STOP** and wait for disabled outputs/stop acknowledgement where present; then click **Stop simulation**. Open the saved result again. Opening the HTML report sends no device requests.

The website is a reading guide. Its links do not start the desktop or send controls. Only the localhost simulator is used; no board or wire is required.

### Exact examples and observations


**Output enable: not required by this example.**

#### Compare relative Hall bands

| Step | Requests sent by Apply example | Expected software observation |
| --- | --- | --- |
| 1 | Hall neutral-band half-width (`HYSTERESIS`) → `5`; Hall analog code (`SIM:INPUT`) → `128` | After approximately 0.5 s: Relative Hall band (`POLE:RELATIVE`) = `0`. Set a five-code neutral half-width and middle input 128. |
| 2 | Hall analog code (`SIM:INPUT`) → `200` | After approximately 0.5 s: Relative Hall band (`POLE:RELATIVE`) = `1`. Apply 200 for relative band 1. |
| 3 | Hall analog code (`SIM:INPUT`) → `60` | After approximately 0.5 s: Relative Hall band (`POLE:RELATIVE`) = `2`. Apply 60 for relative band 2. |
| 4 | Hall analog code (`SIM:INPUT`) → `128` | After approximately 0.5 s: Relative Hall band (`POLE:RELATIVE`) = `0`. Return to neutral 128. |


### Named controls for your next attempt

| Control | Accepted range/options | Unit | Meaning |
| --- | --- | --- | --- |
| Hall analog code (`SIM:INPUT`) | 0 … 255 | 8-bit code | Synthetic 0..255 converter code, not volts or a calibrated physical quantity. Raw is rounded/clipped; forced digital companion is 1 for any positive fixture, not an analog threshold. |
| ADC reference voltage (`ADC:VREF`) | 0.1 … 5 | V | Calculated voltage = ADC:NORM × VREF; no voltage PV is published and RAW/NORM do not change with VREF. |
| Hall neutral-band half-width (`HYSTERESIS`) | 0 … 127 | count | Model reports 1 above 127.5+width, 2 below 127.5-width, otherwise 0; it has no retained hysteresis state. |
| Sample interval (`SAMPLE:PERIOD`) | 0.05 … 10 | s | The examples assume 0.2 s sampling; a sample occurs no more often than this interval. |
| Acquisition request (`ACQ:ENABLE`) | Pause (`0`); Acquire (`1`) |  |  |
| Synthetic sample fault (`SIM:FAULT`) | Normal (`normal`); Freeze (`freeze`); Malformed (`malformed`); Disconnect (`disconnect`) |  | Freeze holds samples and eventually ages STALE; malformed invalidates; disconnect also stops outputs. Restoring normal does not re-enable outputs. |

### What the numbers mean

| Readback | Unit | Model/equation | Interpretation | Evidence kind |
| --- | --- | --- | --- | --- |
| ADC conversion code (`ADC:RAW`) | count | round(clamp(SIM:INPUT,0,255)) | Synthetic 8-bit code, not an ADC hardware measurement. | synthetic_sample |
| Normalized conversion (`ADC:NORM`) | 1 | ADC:RAW/255; optional calculated volts=ADC:NORM×ADC:VREF | Derived dimensionless sample; volts are a calculation, not another PV. | synthetic_sample |
| Relative Hall band (`POLE:RELATIVE`) |  | raw>127.5+width→1; raw<127.5-width→2; else 0 | Neutral-band teaching code, not calibrated magnetic polarity or field strength. | synthetic_sample |
| Sample quality (`QUALITY`) |  | normal → GOOD; freeze with age > stale limit → STALE; malformed → INVALID; disconnect → DISCONNECTED | Synthetic freshness and fault status; does not certify hardware. | synthetic_sample |

### If the expected result does not appear

Check connected/fresh data first. Confirm **Load example** was followed by **Apply example**, and enable outputs only when required. Read the displayed failure; a requested value is different from an ACK. After STOP or restart, output enable must be requested again. Save any failure evidence before changing the experiment. Do not reuse a PASS from another case or run.

The checks above are expected behavior of authored synthetic models. An ACK is a simulated driver acknowledgement; it is not independent physical measurement. This page supplies no verified physical wiring, pin allocation, module identity or WAGO register map. Those require separate verification before connecting actual equipment.

[Return to the learning route](<../../site/more-examples_en.html>) · [Earlier full case reference](<../../site/lesson-16_en.html>) · [Editable route source](<../../docs/content/MORE_EXAMPLES_EN.md>)

B3 · SPI MCP3008

### Learning goal

Explain midpoint offset, hysteresis and why raw code is not magnetic-field units.

### Principle and worked example

A linear Hall sensor has a baseline output and shifts with magnetic-field polarity and strength. Use a neutral band and hysteresis to avoid threshold chatter. The lesson labels relative pole response; tesla or gauss requires the exact sensitivity, supply dependence and calibration.

### Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified Analog Hall sensor module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

### Source and inspection

Source reference: `16.模拟霍尔传感器实验.ipynb`. Original source SHA256:

`e6075d2aa755c5054864b1ca34bf26dc53dd8046c2b7dbcd92ef2c3c862cdf31`

MCP3008 ch0; scaled 0..255; source neutral test 129..137, <128 or >138 other states.

- Source can leave makerobo_tmp unset at exactly128/138; destroy() undefined; pole comments/labels inconsistent.

### Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | Not explicitly recorded |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | 0 |

Verify exact analog module, supply/output swing, ADC reference and shared SPI/chip-select; allocate channels instead of reusing ch0 across simultaneous lessons.

### PV reference 

SIM: `TRAIN:SIM:KIT:16:`  HW: `TRAIN:HW:KIT:16:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `ADC:RAW` | integer | ro | count | sample |
| `ADC:NORM` | float | ro | 1 | sample |
| `ADC:VREF` | float | rw | V | configured parameter 0.1 .. 5 |
| `POLE:RELATIVE` | enum | ro |  | sample |
| `HYSTERESIS` | float | rw | count | configured parameter 0 .. 127 |

### Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 16. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

### Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | neutral and opposite magnet orientations |
| invalid | Exercise 127,128,129,137,138,139 and hysteresis. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Reject invalid acquisition settings; no actuator limit test for this input-only lesson. |
| stop | Not an actuator lesson; pausing acquisition marks quality PAUSED and preserves the last sample timestamp. |

### Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Observe polarity with identified magnet orientation; label result relative until calibrated.

### Editable physical connection record — draft

The rows below transcribe source observations only. No wire is approved by this table. Complete the destination terminal, physical-pin number, direction, voltage domain, supply/ground, driver stage, bus ownership, reference drawing and reviewer before physical use. Power and ground are deliberately not inferred.

| Observed source | Exact destination | Numbering | Direction / voltage | Verification evidence |
| --- | --- | --- | --- | --- |
| ADC channel 0 | UNVERIFIED — record exact equipment | Source channel only | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |

### Source and update record

Manual ID: `kit-16`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 25. Kit case 17: Analog temperature / thermistor {#manual-kit-17}

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

Calculate temperature and reject an endpoint

### Do one complete experiment

1. Open **Start_Kit_Examples.command** in this release. Select **case 17** in the lesson selector and click **Start simulation**. Wait for connected, fresh **SIM** data.
2. Choose a named example in the example selector. Click **Load example**: this fills the named controls and sends no device request.
3. If this page says the example requires output enable, click **Enable outputs**. Loading an example never enables outputs.
4. Click **Apply example** once. It sends the listed bounded sequence, waits for its observations and displays **PASS** or **FAIL** against model criteria. Watch the values while it runs; the panel may round them, while the automatic checks use the precise tolerances below. If the sequence lists STOP, it sends STOP automatically before finishing. Alternatively, edit one named field and click its adjacent **Apply**; those individual changes are your own experiment.
5. Click **Save selected lesson**, then **Open saved result**. The desktop displays the exact folder path under `outputs/example-17-YYYYMMDD-HHMMSS-microseconds/`. In `report.html`, find this case, its saved readbacks and quality. Cards show the final value and **Recorded range**; after a sequence ends with STOP, a final output ACK can be zero. Use the **Scalar CSV** link (`scalars.csv`) to locate the earlier step values, and `commands.jsonl` in the saved folder for requests. Record the folder path with your notes. A failed save is not a saved result.
6. Click **STOP** and wait for disabled outputs/stop acknowledgement where present; then click **Stop simulation**. Open the saved result again. Opening the HTML report sends no device requests.

The website is a reading guide. Its links do not start the desktop or send controls. Only the localhost simulator is used; no board or wire is required.

### Exact examples and observations


**Output enable: not required by this example.**

#### Calculate temperature and reject an endpoint

| Step | Requests sent by Apply example | Expected software observation |
| --- | --- | --- |
| 1 | Thermistor beta (`THERMISTOR:BETA`) → `3950`; Thermistor reference temperature (`THERMISTOR:T0`) → `25`; Thermistor divider code (`SIM:INPUT`) → `128` | After approximately 0.5 s: Synthetic temperature (`TEMP`) ≈ `25` ± 0.2; Sample quality (`QUALITY`) = `GOOD`. Apply midpoint 128 with beta 3950 K and reference 25 C; the result is near 25 C. |
| 2 | Thermistor divider code (`SIM:INPUT`) → `0` | After approximately 0.5 s: Sample quality (`QUALITY`) = `INVALID`. Apply endpoint 0; temperature conversion is invalid. |
| 3 | Thermistor divider code (`SIM:INPUT`) → `128` | After approximately 0.5 s: Sample quality (`QUALITY`) = `GOOD`. Restore 128 to recover a valid derived temperature. |


### Named controls for your next attempt

| Control | Accepted range/options | Unit | Meaning |
| --- | --- | --- | --- |
| Thermistor divider code (`SIM:INPUT`) | 0 … 255 | 8-bit code | Synthetic 0..255 converter code, not volts or a calibrated physical quantity. Raw is rounded/clipped; forced digital companion is 1 for any positive fixture, not an analog threshold. Codes 0 and 255 are invalid thermistor endpoints; use 1..254 for temperature. |
| ADC reference voltage (`ADC:VREF`) | 0.1 … 5 | V | Calculated voltage = ADC:NORM × VREF; no voltage PV is published and RAW/NORM do not change with VREF. |
| Thermistor beta (`THERMISTOR:BETA`) | 100 … 10000 | K |  |
| Nominal thermistor resistance (`THERMISTOR:R0`) | 1 … 1000000 | ohm | Accepted reference setting; it cancels from the model's divider-ratio formula. |
| Thermistor reference temperature (`THERMISTOR:T0`) | -100 … 200 | degC |  |
| Sample interval (`SAMPLE:PERIOD`) | 0.05 … 10 | s | The examples assume 0.2 s sampling; a sample occurs no more often than this interval. |
| Acquisition request (`ACQ:ENABLE`) | Pause (`0`); Acquire (`1`) |  |  |
| Synthetic sample fault (`SIM:FAULT`) | Normal (`normal`); Freeze (`freeze`); Malformed (`malformed`); Disconnect (`disconnect`) |  | Freeze holds samples and eventually ages STALE; malformed invalidates; disconnect also stops outputs. Restoring normal does not re-enable outputs. |

### What the numbers mean

| Readback | Unit | Model/equation | Interpretation | Evidence kind |
| --- | --- | --- | --- | --- |
| ADC conversion code (`ADC:RAW`) | count | round(clamp(SIM:INPUT,0,255)) | Synthetic 8-bit code, not an ADC hardware measurement. | synthetic_sample |
| Normalized conversion (`ADC:NORM`) | 1 | ADC:RAW/255; optional calculated volts=ADC:NORM×ADC:VREF | Derived dimensionless sample; volts are a calculation, not another PV. | synthetic_sample |
| Synthetic temperature (`TEMP`) | degC | n=RAW/255; TEMP=1/[1/(T0+273.15)+ln(n/(1-n))/BETA]-273.15; RAW0/255 invalid | Synthetic sample or model-derived thermistor temperature, not a calibrated probe reading. | synthetic_sample |
| Thermistor digital companion (`THERMISTOR:DIGITAL`) |  | Forced fixture>0→1; fixture=0→0; debounce where available; PIR suppressed during warmup | Synthetic level with teaching polarity, not independently observed sensor feedback. | synthetic_sample |
| Sample quality (`QUALITY`) |  | normal → GOOD; freeze with age > stale limit → STALE; malformed → INVALID; disconnect → DISCONNECTED | Synthetic freshness and fault status; does not certify hardware. | synthetic_sample |

### If the expected result does not appear

Check connected/fresh data first. Confirm **Load example** was followed by **Apply example**, and enable outputs only when required. Read the displayed failure; a requested value is different from an ACK. After STOP or restart, output enable must be requested again. Save any failure evidence before changing the experiment. Do not reuse a PASS from another case or run.

The checks above are expected behavior of authored synthetic models. An ACK is a simulated driver acknowledgement; it is not independent physical measurement. This page supplies no verified physical wiring, pin allocation, module identity or WAGO register map. Those require separate verification before connecting actual equipment.

[Return to the learning route](<../../site/more-examples_en.html>) · [Earlier full case reference](<../../site/lesson-17_en.html>) · [Editable route source](<../../docs/content/MORE_EXAMPLES_EN.md>)

B3 · SPI MCP3008 + GPIO

### Learning goal

Show divider orientation, equation, constants and uncertainty; comparator is separate.

### Principle and worked example

A thermistor divider converts resistance to voltage. For a verified divider topology, the beta model is 1/T = 1/T0 + ln(R/R0)/B, where temperatures are kelvin. End codes causing zero or infinite resistance must be invalid. R0, T0, B, divider orientation and self-heating must be known before reporting physical degrees Celsius.

### Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified Analog temperature / thermistor module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

### Source and inspection

Source reference: `17.模拟温度传感器实验.ipynb`. Original source SHA256:

`32980aca4ac0e8014260a337f2eae5ba3b0f5ca4f73e4acdc06c0a9b543e05a9`

MCP3008 ch0 + DO17; source assumes 3.3 V, 10 kohm, beta3950, reference25 C; 0.2 s.

- ADC endpoints cause division/log singularities; source constants and divider orientation need physical verification.

### Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | 17 |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | 0 |

Verify exact analog module, supply/output swing, ADC reference and shared SPI/chip-select; allocate channels instead of reusing ch0 across simultaneous lessons.

### PV reference 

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

### Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 17. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

### Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | known divider resistances produce temperatures |
| invalid | Test ADC0/1 before logarithm/division, invalid beta and missing calibration. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Reject invalid acquisition settings; no actuator limit test for this input-only lesson. |
| stop | Not an actuator lesson; pausing acquisition marks quality PAUSED and preserves the last sample timestamp. |

### Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Compare against a reference thermometer at several steady conditions with approved tolerances.

### Editable physical connection record — draft

The rows below transcribe source observations only. No wire is approved by this table. Complete the destination terminal, physical-pin number, direction, voltage domain, supply/ground, driver stage, bus ownership, reference drawing and reviewer before physical use. Power and ground are deliberately not inferred.

| Observed source | Exact destination | Numbering | Direction / voltage | Verification evidence |
| --- | --- | --- | --- | --- |
| BCM 17 | UNVERIFIED — record exact equipment | BCM; physical pin unverified | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |
| ADC channel 0 | UNVERIFIED — record exact equipment | Source channel only | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |

### Source and update record

Manual ID: `kit-17`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 26. Kit case 18: Sound sensor {#manual-kit-18}

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

Cross the synthetic sound threshold

### Do one complete experiment

1. Open **Start_Kit_Examples.command** in this release. Select **case 18** in the lesson selector and click **Start simulation**. Wait for connected, fresh **SIM** data.
2. Choose a named example in the example selector. Click **Load example**: this fills the named controls and sends no device request.
3. If this page says the example requires output enable, click **Enable outputs**. Loading an example never enables outputs.
4. Click **Apply example** once. It sends the listed bounded sequence, waits for its observations and displays **PASS** or **FAIL** against model criteria. Watch the values while it runs; the panel may round them, while the automatic checks use the precise tolerances below. If the sequence lists STOP, it sends STOP automatically before finishing. Alternatively, edit one named field and click its adjacent **Apply**; those individual changes are your own experiment.
5. Click **Save selected lesson**, then **Open saved result**. The desktop displays the exact folder path under `outputs/example-18-YYYYMMDD-HHMMSS-microseconds/`. In `report.html`, find this case, its saved readbacks and quality. Cards show the final value and **Recorded range**; after a sequence ends with STOP, a final output ACK can be zero. Use the **Scalar CSV** link (`scalars.csv`) to locate the earlier step values, and `commands.jsonl` in the saved folder for requests. Record the folder path with your notes. A failed save is not a saved result.
6. Click **STOP** and wait for disabled outputs/stop acknowledgement where present; then click **Stop simulation**. Open the saved result again. Opening the HTML report sends no device requests.

The website is a reading guide. Its links do not start the desktop or send controls. Only the localhost simulator is used; no board or wire is required.

### Exact examples and observations


**Output enable: not required by this example.**

#### Cross the synthetic sound threshold

| Step | Requests sent by Apply example | Expected software observation |
| --- | --- | --- |
| 1 | Sound event threshold (`THRESHOLD`) → `180`; Sound envelope code (`SIM:INPUT`) → `60` | After approximately 0.5 s: ADC conversion code (`ADC:RAW`) = `60`. Set threshold 180 and low code 60. |
| 2 | Sound envelope code (`SIM:INPUT`) → `220` | After approximately 0.8 s: Accepted event count (`EVENT:COUNT`) ≥ `1`. Hold 220 for at least 0.8 s; synthetic event count grows. |
| 3 | Sound envelope code (`SIM:INPUT`) → `60` | After approximately 0.5 s: ADC conversion code (`ADC:RAW`) = `60`; Accepted event count (`EVENT:COUNT`) ≥ `1`. Return to 60; the event count is retained. |


### Named controls for your next attempt

| Control | Accepted range/options | Unit | Meaning |
| --- | --- | --- | --- |
| Sound envelope code (`SIM:INPUT`) | 0 … 255 | 8-bit code | Synthetic 0..255 converter code, not volts or a calibrated physical quantity. Raw is rounded/clipped; forced digital companion is 1 for any positive fixture, not an analog threshold. |
| ADC reference voltage (`ADC:VREF`) | 0.1 … 5 | V | Calculated voltage = ADC:NORM × VREF; no voltage PV is published and RAW/NORM do not change with VREF. |
| Sound event threshold (`THRESHOLD`) | 0 … 255 | count | RAW must exceed this value; sustained high input adds at most one count per >0.5 s, not an acoustic calibration. |
| Sample interval (`SAMPLE:PERIOD`) | 0.05 … 10 | s | The examples assume 0.2 s sampling; a sample occurs no more often than this interval. |
| Acquisition request (`ACQ:ENABLE`) | Pause (`0`); Acquire (`1`) |  |  |
| Synthetic sample fault (`SIM:FAULT`) | Normal (`normal`); Freeze (`freeze`); Malformed (`malformed`); Disconnect (`disconnect`) |  | Freeze holds samples and eventually ages STALE; malformed invalidates; disconnect also stops outputs. Restoring normal does not re-enable outputs. |

### What the numbers mean

| Readback | Unit | Model/equation | Interpretation | Evidence kind |
| --- | --- | --- | --- | --- |
| ADC conversion code (`ADC:RAW`) | count | round(clamp(SIM:INPUT,0,255)) | Synthetic 8-bit code, not an ADC hardware measurement. | synthetic_sample |
| Normalized conversion (`ADC:NORM`) | 1 | ADC:RAW/255; optional calculated volts=ADC:NORM×ADC:VREF | Derived dimensionless sample; volts are a calculation, not another PV. | synthetic_sample |
| Accepted event count (`EVENT:COUNT`) | count | +1 on accepted inactive→active edge; sound case uses RAW>THRESHOLD with >0.5 s spacing | Synthetic events, not independently observed physical pulses; STOP does not reset this count. | synthetic_sample |
| Sample quality (`QUALITY`) |  | normal → GOOD; freeze with age > stale limit → STALE; malformed → INVALID; disconnect → DISCONNECTED | Synthetic freshness and fault status; does not certify hardware. | synthetic_sample |

### If the expected result does not appear

Check connected/fresh data first. Confirm **Load example** was followed by **Apply example**, and enable outputs only when required. Read the displayed failure; a requested value is different from an ACK. After STOP or restart, output enable must be requested again. Save any failure evidence before changing the experiment. Do not reuse a PASS from another case or run.

The checks above are expected behavior of authored synthetic models. An ACK is a simulated driver acknowledgement; it is not independent physical measurement. This page supplies no verified physical wiring, pin allocation, module identity or WAGO register map. Those require separate verification before connecting actual equipment.

[Return to the learning route](<../../site/more-examples_en.html>) · [Earlier full case reference](<../../site/lesson-18_en.html>) · [Editable route source](<../../docs/content/MORE_EXAMPLES_EN.md>)

B4 · SPI MCP3008

### Learning goal

Distinguish analog envelope/amplitude and event counts from acoustic sound pressure.

### Principle and worked example

A sound teaching module outputs a microphone-derived voltage. Threshold crossings can illustrate event detection. Without calibrated microphone sensitivity, bandwidth and RMS processing, ADC codes cannot be presented as decibels or sound pressure level.

### Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified Sound sensor module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

### Source and inspection

Source reference: `18.声音传感器模块实验.ipynb`. Original source SHA256:

`5f73e49e3591c53be1428411de4fdb2e177cea738af81ec900dea5684d2cfd44`

MCP3008 ch0 to 0..255; source increments count when nonzero and <100; sleeps only for nonzero.

- Count is per sample below threshold, not sound-event edges; zero input has no sleep; comment threshold80 differs from code100.

### Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | Not explicitly recorded |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | 0 |

Verify exact analog module, supply/output swing, ADC reference and shared SPI/chip-select; allocate channels instead of reusing ch0 across simultaneous lessons.

### PV reference 

SIM: `TRAIN:SIM:KIT:18:`  HW: `TRAIN:HW:KIT:18:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `ADC:RAW` | integer | ro | count | sample |
| `ADC:NORM` | float | ro | 1 | sample |
| `ADC:VREF` | float | rw | V | configured parameter 0.1 .. 5 |
| `EVENT:COUNT` | integer | ro | count | sample |
| `THRESHOLD` | float | rw | count | configured parameter 0 .. 255 |

### Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 18. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

### Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | baseline, pulse and sustained signal |
| invalid | Test zero input CPU-rate bound and threshold crossing without multiple event counts. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Reject invalid acquisition settings; no actuator limit test for this input-only lesson. |
| stop | Not an actuator lesson; pausing acquisition marks quality PAUSED and preserves the last sample timestamp. |

### Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Observe response to repeatable sound without claiming calibrated dB.

### Editable physical connection record — draft

The rows below transcribe source observations only. No wire is approved by this table. Complete the destination terminal, physical-pin number, direction, voltage domain, supply/ground, driver stage, bus ownership, reference drawing and reviewer before physical use. Power and ground are deliberately not inferred.

| Observed source | Exact destination | Numbering | Direction / voltage | Verification evidence |
| --- | --- | --- | --- | --- |
| ADC channel 0 | UNVERIFIED — record exact equipment | Source channel only | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |

### Source and update record

Manual ID: `kit-18`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 27. Kit case 19: Photoresistor {#manual-kit-19}

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

Compare two light-divider codes

### Do one complete experiment

1. Open **Start_Kit_Examples.command** in this release. Select **case 19** in the lesson selector and click **Start simulation**. Wait for connected, fresh **SIM** data.
2. Choose a named example in the example selector. Click **Load example**: this fills the named controls and sends no device request.
3. If this page says the example requires output enable, click **Enable outputs**. Loading an example never enables outputs.
4. Click **Apply example** once. It sends the listed bounded sequence, waits for its observations and displays **PASS** or **FAIL** against model criteria. Watch the values while it runs; the panel may round them, while the automatic checks use the precise tolerances below. If the sequence lists STOP, it sends STOP automatically before finishing. Alternatively, edit one named field and click its adjacent **Apply**; those individual changes are your own experiment.
5. Click **Save selected lesson**, then **Open saved result**. The desktop displays the exact folder path under `outputs/example-19-YYYYMMDD-HHMMSS-microseconds/`. In `report.html`, find this case, its saved readbacks and quality. Cards show the final value and **Recorded range**; after a sequence ends with STOP, a final output ACK can be zero. Use the **Scalar CSV** link (`scalars.csv`) to locate the earlier step values, and `commands.jsonl` in the saved folder for requests. Record the folder path with your notes. A failed save is not a saved result.
6. Click **STOP** and wait for disabled outputs/stop acknowledgement where present; then click **Stop simulation**. Open the saved result again. Opening the HTML report sends no device requests.

The website is a reading guide. Its links do not start the desktop or send controls. Only the localhost simulator is used; no board or wire is required.

### Exact examples and observations


**Output enable: not required by this example.**

#### Compare two light-divider codes

| Step | Requests sent by Apply example | Expected software observation |
| --- | --- | --- |
| 1 | Light-divider code (`SIM:INPUT`) → `64` | After approximately 0.5 s: ADC conversion code (`ADC:RAW`) = `64`; Normalized conversion (`ADC:NORM`) ≈ `0.25098039215686274` ± 1e-09. Apply code 64; compare raw, normalized and optional LED values. |
| 2 | Light-divider code (`SIM:INPUT`) → `192` | After approximately 0.5 s: ADC conversion code (`ADC:RAW`) = `192`; Normalized conversion (`ADC:NORM`) ≈ `0.7529411764705882` ± 1e-09. Apply code 192; the normalized value is 192/255. |
| 3 | Light-divider code (`SIM:INPUT`) → `128` | After approximately 0.5 s: ADC conversion code (`ADC:RAW`) = `128`. Return the fixture to code 128 and save both plateaus. |


### Named controls for your next attempt

| Control | Accepted range/options | Unit | Meaning |
| --- | --- | --- | --- |
| Light-divider code (`SIM:INPUT`) | 0 … 255 | 8-bit code | Synthetic 0..255 converter code, not volts or a calibrated physical quantity. Raw is rounded/clipped; forced digital companion is 1 for any positive fixture, not an analog threshold. |
| ADC reference voltage (`ADC:VREF`) | 0.1 … 5 | V | Calculated voltage = ADC:NORM × VREF; no voltage PV is published and RAW/NORM do not change with VREF. |
| Sample interval (`SAMPLE:PERIOD`) | 0.05 … 10 | s | The examples assume 0.2 s sampling; a sample occurs no more often than this interval. |
| Acquisition request (`ACQ:ENABLE`) | Pause (`0`); Acquire (`1`) |  |  |
| Synthetic sample fault (`SIM:FAULT`) | Normal (`normal`); Freeze (`freeze`); Malformed (`malformed`); Disconnect (`disconnect`) |  | Freeze holds samples and eventually ages STALE; malformed invalidates; disconnect also stops outputs. Restoring normal does not re-enable outputs. |

### What the numbers mean

| Readback | Unit | Model/equation | Interpretation | Evidence kind |
| --- | --- | --- | --- | --- |
| ADC conversion code (`ADC:RAW`) | count | round(clamp(SIM:INPUT,0,255)) | Synthetic 8-bit code, not an ADC hardware measurement. | synthetic_sample |
| Normalized conversion (`ADC:NORM`) | 1 | ADC:RAW/255; optional calculated volts=ADC:NORM×ADC:VREF | Derived dimensionless sample; volts are a calculation, not another PV. | synthetic_sample |
| Accepted ADC reference (`ADC:VREF`) | V | Configured value only | Accepted conversion reference; changing it leaves RAW/NORM unchanged. | accepted_configuration |
| Sample quality (`QUALITY`) |  | normal → GOOD; freeze with age > stale limit → STALE; malformed → INVALID; disconnect → DISCONNECTED | Synthetic freshness and fault status; does not certify hardware. | synthetic_sample |

### If the expected result does not appear

Check connected/fresh data first. Confirm **Load example** was followed by **Apply example**, and enable outputs only when required. Read the displayed failure; a requested value is different from an ACK. After STOP or restart, output enable must be requested again. Save any failure evidence before changing the experiment. Do not reuse a PASS from another case or run.

The checks above are expected behavior of authored synthetic models. An ACK is a simulated driver acknowledgement; it is not independent physical measurement. This page supplies no verified physical wiring, pin allocation, module identity or WAGO register map. Those require separate verification before connecting actual equipment.

[Return to the learning route](<../../site/more-examples_en.html>) · [Earlier full case reference](<../../site/lesson-19_en.html>) · [Editable route source](<../../docs/content/MORE_EXAMPLES_EN.md>)

B4 · SPI MCP3008

### Learning goal

Show divider polarity and raw-versus-calibrated units.

### Principle and worked example

A photoresistor changes resistance with illumination and is normally read through a divider. Compare dark, intermediate and bright synthetic inputs. Response is nonlinear and spectrum-dependent, so raw ADC values remain raw rather than lux until calibrated against a suitable reference.

### Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified Photoresistor module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

### Source and inspection

Source reference: `19.光敏传感器实验.ipynb`. Original source SHA256:

`e6ecb553063fcab35b3073db08233ac0980b2556bf42af483f52a076b6bbda8a`

MCP3008 ch0 to 0..255, 0.2 s.

- No additional defect established in this static pass; this is not a correctness certificate.

### Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | Not explicitly recorded |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | 0 |

Verify exact analog module, supply/output swing, ADC reference and shared SPI/chip-select; allocate channels instead of reusing ch0 across simultaneous lessons.

### PV reference 

SIM: `TRAIN:SIM:KIT:19:`  HW: `TRAIN:HW:KIT:19:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `ADC:RAW` | integer | ro | count | sample |
| `ADC:NORM` | float | ro | 1 | sample |
| `ADC:VREF` | float | rw | V | configured parameter 0.1 .. 5 |

### Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 19. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

### Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | covered-to-illuminated trend |
| invalid | Test saturation and reversed divider polarity. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Reject invalid acquisition settings; no actuator limit test for this input-only lesson. |
| stop | Not an actuator lesson; pausing acquisition marks quality PAUSED and preserves the last sample timestamp. |

### Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Observe dark/ambient/bright raw response; calibrate separately before claiming lux.

### Editable physical connection record — draft

The rows below transcribe source observations only. No wire is approved by this table. Complete the destination terminal, physical-pin number, direction, voltage domain, supply/ground, driver stage, bus ownership, reference drawing and reviewer before physical use. Power and ground are deliberately not inferred.

| Observed source | Exact destination | Numbering | Direction / voltage | Verification evidence |
| --- | --- | --- | --- | --- |
| ADC channel 0 | UNVERIFIED — record exact equipment | Source channel only | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |

### Source and update record

Manual ID: `kit-19`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 28. Kit case 20: Flame detector teaching input {#manual-kit-20}

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

Compare flame-module teaching codes

### Do one complete experiment

1. Open **Start_Kit_Examples.command** in this release. Select **case 20** in the lesson selector and click **Start simulation**. Wait for connected, fresh **SIM** data.
2. Choose a named example in the example selector. Click **Load example**: this fills the named controls and sends no device request.
3. If this page says the example requires output enable, click **Enable outputs**. Loading an example never enables outputs.
4. Click **Apply example** once. It sends the listed bounded sequence, waits for its observations and displays **PASS** or **FAIL** against model criteria. Watch the values while it runs; the panel may round them, while the automatic checks use the precise tolerances below. If the sequence lists STOP, it sends STOP automatically before finishing. Alternatively, edit one named field and click its adjacent **Apply**; those individual changes are your own experiment.
5. Click **Save selected lesson**, then **Open saved result**. The desktop displays the exact folder path under `outputs/example-20-YYYYMMDD-HHMMSS-microseconds/`. In `report.html`, find this case, its saved readbacks and quality. Cards show the final value and **Recorded range**; after a sequence ends with STOP, a final output ACK can be zero. Use the **Scalar CSV** link (`scalars.csv`) to locate the earlier step values, and `commands.jsonl` in the saved folder for requests. Record the folder path with your notes. A failed save is not a saved result.
6. Click **STOP** and wait for disabled outputs/stop acknowledgement where present; then click **Stop simulation**. Open the saved result again. Opening the HTML report sends no device requests.

The website is a reading guide. Its links do not start the desktop or send controls. Only the localhost simulator is used; no board or wire is required.

### Exact examples and observations


**Output enable: not required by this example.**

#### Compare flame-module teaching codes

| Step | Requests sent by Apply example | Expected software observation |
| --- | --- | --- |
| 1 | Flame teaching code (`SIM:INPUT`) → `64` | After approximately 0.5 s: ADC conversion code (`ADC:RAW`) = `64`; Normalized conversion (`ADC:NORM`) ≈ `0.25098039215686274` ± 1e-09. Apply code 64; compare raw, normalized and optional LED values. |
| 2 | Flame teaching code (`SIM:INPUT`) → `192` | After approximately 0.5 s: ADC conversion code (`ADC:RAW`) = `192`; Normalized conversion (`ADC:NORM`) ≈ `0.7529411764705882` ± 1e-09. Apply code 192; the normalized value is 192/255. |
| 3 | Flame teaching code (`SIM:INPUT`) → `128` | After approximately 0.5 s: ADC conversion code (`ADC:RAW`) = `128`. Return the fixture to code 128 and save both plateaus. |


### Named controls for your next attempt

| Control | Accepted range/options | Unit | Meaning |
| --- | --- | --- | --- |
| Flame teaching code (`SIM:INPUT`) | 0 … 255 | 8-bit code | Synthetic 0..255 converter code, not volts or a calibrated physical quantity. Raw is rounded/clipped; forced digital companion is 1 for any positive fixture, not an analog threshold. |
| ADC reference voltage (`ADC:VREF`) | 0.1 … 5 | V | Calculated voltage = ADC:NORM × VREF; no voltage PV is published and RAW/NORM do not change with VREF. |
| Sample interval (`SAMPLE:PERIOD`) | 0.05 … 10 | s | The examples assume 0.2 s sampling; a sample occurs no more often than this interval. |
| Acquisition request (`ACQ:ENABLE`) | Pause (`0`); Acquire (`1`) |  |  |
| Synthetic sample fault (`SIM:FAULT`) | Normal (`normal`); Freeze (`freeze`); Malformed (`malformed`); Disconnect (`disconnect`) |  | Freeze holds samples and eventually ages STALE; malformed invalidates; disconnect also stops outputs. Restoring normal does not re-enable outputs. |

### What the numbers mean

| Readback | Unit | Model/equation | Interpretation | Evidence kind |
| --- | --- | --- | --- | --- |
| ADC conversion code (`ADC:RAW`) | count | round(clamp(SIM:INPUT,0,255)) | Synthetic 8-bit code, not an ADC hardware measurement. | synthetic_sample |
| Normalized conversion (`ADC:NORM`) | 1 | ADC:RAW/255; optional calculated volts=ADC:NORM×ADC:VREF | Derived dimensionless sample; volts are a calculation, not another PV. | synthetic_sample |
| Flame teaching digital companion (`FLAME:DIGITAL`) |  | Forced fixture>0→1; fixture=0→0; debounce where available; PIR suppressed during warmup | Synthetic level with teaching polarity, not independently observed sensor feedback. | synthetic_sample |
| Sample quality (`QUALITY`) |  | normal → GOOD; freeze with age > stale limit → STALE; malformed → INVALID; disconnect → DISCONNECTED | Synthetic freshness and fault status; does not certify hardware. | synthetic_sample |

### If the expected result does not appear

Check connected/fresh data first. Confirm **Load example** was followed by **Apply example**, and enable outputs only when required. Read the displayed failure; a requested value is different from an ACK. After STOP or restart, output enable must be requested again. Save any failure evidence before changing the experiment. Do not reuse a PASS from another case or run.

The checks above are expected behavior of authored synthetic models. An ACK is a simulated driver acknowledgement; it is not independent physical measurement. This page supplies no verified physical wiring, pin allocation, module identity or WAGO register map. Those require separate verification before connecting actual equipment.

[Return to the learning route](<../../site/more-examples_en.html>) · [Earlier full case reference](<../../site/lesson-20_en.html>) · [Editable route source](<../../docs/content/MORE_EXAMPLES_EN.md>)

B4 · SPI MCP3008 + GPIO

### Learning goal

Explain spectral response, threshold and teaching-only alarm wording.

### Principle and worked example

A flame teaching module responds to a limited optical band and may expose an analog value plus threshold output. Use synthetic input for this lesson. Raw response does not establish flame presence, fire protection or an instrument safety function.

### Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified Flame detector teaching input module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

### Source and inspection

Source reference: `20.火焰报警实验.ipynb`. Original source SHA256:

`137043e8544bbfeb7381da0f020ef9ace3c7c881ab36390443f7734bd4eba34c`

DO17 + MCP3008 ch0 to0..255; source loop0.2s.

- Writes status instead of makerobo_status, so prior state is not updated correctly.

### Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | 17 |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | 0 |

Verify exact analog module, supply/output swing, ADC reference and shared SPI/chip-select; allocate channels instead of reusing ch0 across simultaneous lessons.

### PV reference 

SIM: `TRAIN:SIM:KIT:20:`  HW: `TRAIN:HW:KIT:20:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `ADC:RAW` | integer | ro | count | sample |
| `ADC:NORM` | float | ro | 1 | sample |
| `ADC:VREF` | float | rw | V | configured parameter 0.1 .. 5 |
| `FLAME:DIGITAL` | enum | ro |  | sample |

### Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 20. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

### Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | analog trend and comparator events |
| invalid | Detect mismatch, saturation and repeated-state logging. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Reject invalid acquisition settings; no actuator limit test for this input-only lesson. |
| stop | Not an actuator lesson; pausing acquisition marks quality PAUSED and preserves the last sample timestamp. |

### Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Use an appropriate controlled optical stimulus and record raw/comparator response; no safety-system acceptance.

### Editable physical connection record — draft

The rows below transcribe source observations only. No wire is approved by this table. Complete the destination terminal, physical-pin number, direction, voltage domain, supply/ground, driver stage, bus ownership, reference drawing and reviewer before physical use. Power and ground are deliberately not inferred.

| Observed source | Exact destination | Numbering | Direction / voltage | Verification evidence |
| --- | --- | --- | --- | --- |
| BCM 17 | UNVERIFIED — record exact equipment | BCM; physical pin unverified | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |
| ADC channel 0 | UNVERIFIED — record exact equipment | Source channel only | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |

### Source and update record

Manual ID: `kit-20`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 29. Kit case 21: Smoke / gas module teaching input {#manual-kit-21}

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

Trigger and mute the synthetic gas indicator

### Do one complete experiment

1. Open **Start_Kit_Examples.command** in this release. Select **case 21** in the lesson selector and click **Start simulation**. Wait for connected, fresh **SIM** data.
2. Choose a named example in the example selector. Click **Load example**: this fills the named controls and sends no device request.
3. If this page says the example requires output enable, click **Enable outputs**. Loading an example never enables outputs.
4. Click **Apply example** once. It sends the listed bounded sequence, waits for its observations and displays **PASS** or **FAIL** against model criteria. Watch the values while it runs; the panel may round them, while the automatic checks use the precise tolerances below. If the sequence lists STOP, it sends STOP automatically before finishing. Alternatively, edit one named field and click its adjacent **Apply**; those individual changes are your own experiment.
5. Click **Save selected lesson**, then **Open saved result**. The desktop displays the exact folder path under `outputs/example-21-YYYYMMDD-HHMMSS-microseconds/`. In `report.html`, find this case, its saved readbacks and quality. Cards show the final value and **Recorded range**; after a sequence ends with STOP, a final output ACK can be zero. Use the **Scalar CSV** link (`scalars.csv`) to locate the earlier step values, and `commands.jsonl` in the saved folder for requests. Record the folder path with your notes. A failed save is not a saved result.
6. Click **STOP** and wait for disabled outputs/stop acknowledgement where present; then click **Stop simulation**. Open the saved result again. Opening the HTML report sends no device requests.

The website is a reading guide. Its links do not start the desktop or send controls. Only the localhost simulator is used; no board or wire is required.

### Exact examples and observations


**Output enable: required before Apply example.**

#### Trigger and mute the synthetic gas indicator

| Step | Requests sent by Apply example | Expected software observation |
| --- | --- | --- |
| 1 | Buzzer mute command (`BUZZER:MUTE`) → `0`; Gas teaching code (`SIM:INPUT`) → `0` | After approximately 0.5 s: Gas teaching digital companion (`GAS:DIGITAL`) = `0`; Buzzer state ACK (`BUZZER:ACK`) = `0`. Unmute and apply zero; gas flag and buzzer are 0. |
| 2 | Gas teaching code (`SIM:INPUT`) → `200` | After approximately 0.5 s: Gas teaching digital companion (`GAS:DIGITAL`) = `1`; Buzzer state ACK (`BUZZER:ACK`) = `1`. Apply 200; forced positive input makes the gas companion and buzzer 1. |
| 3 | Buzzer mute command (`BUZZER:MUTE`) → `1` | After approximately 0.5 s: Gas teaching digital companion (`GAS:DIGITAL`) = `1`; Buzzer state ACK (`BUZZER:ACK`) = `0`. Mute the buzzer while keeping the gas flag active. |
| 4 | Gas teaching code (`SIM:INPUT`) → `0`; Buzzer mute command (`BUZZER:MUTE`) → `0` | After approximately 0.5 s: Buzzer state ACK (`BUZZER:ACK`) = `0`. Return the fixture to zero and unmute. |
| 5 | STOP and disable outputs (`STOP`) → `1` | After approximately 0.5 s: ENABLED (`ENABLED`) = `0`; STOP:ACK (`STOP:ACK`) = `1`. The example sends STOP; confirm outputs are disabled before saving the run. |


### Named controls for your next attempt

| Control | Accepted range/options | Unit | Meaning |
| --- | --- | --- | --- |
| Gas teaching code (`SIM:INPUT`) | 0 … 255 | 8-bit code | Synthetic 0..255 converter code, not volts or a calibrated physical quantity. Raw is rounded/clipped; forced digital companion is 1 for any positive fixture, not an analog threshold. |
| ADC reference voltage (`ADC:VREF`) | 0.1 … 5 | V | Calculated voltage = ADC:NORM × VREF; no voltage PV is published and RAW/NORM do not change with VREF. |
| Buzzer mute command (`BUZZER:MUTE`) | Unmute (`0`); Mute (`1`) |  | Write-only command: the command PV remains 0; check BUZZER:ACK. |
| Sample interval (`SAMPLE:PERIOD`) | 0.05 … 10 | s | The examples assume 0.2 s sampling; a sample occurs no more often than this interval. |
| Acquisition request (`ACQ:ENABLE`) | Pause (`0`); Acquire (`1`) |  |  |
| Synthetic sample fault (`SIM:FAULT`) | Normal (`normal`); Freeze (`freeze`); Malformed (`malformed`); Disconnect (`disconnect`) |  | Freeze holds samples and eventually ages STALE; malformed invalidates; disconnect also stops outputs. Restoring normal does not re-enable outputs. |
| Enable outputs explicitly (`ENABLE`) | 0 … 1 |  |  |
| STOP and disable outputs (`STOP`) | 0 … 1 |  |  |

### What the numbers mean

| Readback | Unit | Model/equation | Interpretation | Evidence kind |
| --- | --- | --- | --- | --- |
| ADC conversion code (`ADC:RAW`) | count | round(clamp(SIM:INPUT,0,255)) | Synthetic 8-bit code, not an ADC hardware measurement. | synthetic_sample |
| Normalized conversion (`ADC:NORM`) | 1 | ADC:RAW/255; optional calculated volts=ADC:NORM×ADC:VREF | Derived dimensionless sample; volts are a calculation, not another PV. | synthetic_sample |
| Gas teaching digital companion (`GAS:DIGITAL`) |  | Forced fixture>0→1; fixture=0→0; debounce where available; PIR suppressed during warmup | Synthetic level with teaching polarity, not independently observed sensor feedback. | synthetic_sample |
| Buzzer state ACK (`BUZZER:ACK`) |  | Enabled AND alarm-band/gas-active AND not muted | Simulated driver acknowledgement only; not audible hardware evidence. | accepted_command |
| Sample quality (`QUALITY`) |  | normal → GOOD; freeze with age > stale limit → STALE; malformed → INVALID; disconnect → DISCONNECTED | Synthetic freshness and fault status; does not certify hardware. | synthetic_sample |

### If the expected result does not appear

Check connected/fresh data first. Confirm **Load example** was followed by **Apply example**, and enable outputs only when required. Read the displayed failure; a requested value is different from an ACK. After STOP or restart, output enable must be requested again. Save any failure evidence before changing the experiment. Do not reuse a PASS from another case or run.

The checks above are expected behavior of authored synthetic models. An ACK is a simulated driver acknowledgement; it is not independent physical measurement. This page supplies no verified physical wiring, pin allocation, module identity or WAGO register map. Those require separate verification before connecting actual equipment.

[Return to the learning route](<../../site/more-examples_en.html>) · [Earlier full case reference](<../../site/lesson-21_en.html>) · [Editable route source](<../../docs/content/MORE_EXAMPLES_EN.md>)

B4 · SPI MCP3008 + GPIO

### Learning goal

Document heater current, raw signal, comparator, warm-up and optional buzzer mute.

### Principle and worked example

A gas teaching module has a resistive element, heater and comparator on some variants. Simulated threshold and mute controls teach alarm presentation. Physical concentration units require exact model, heater supply, warmup, gas species and calibration; no concentration is inferred from a generic ADC code.

### Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified Smoke / gas module teaching input module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

### Source and inspection

Source reference: `21.烟雾传感器检测.ipynb`. Original source SHA256:

`e37d2c6ed16a6446f9c889e660b3f8334a1670526eb0c4f2ed22db1fea5a7623`

DO17, MCP3008 ch0, active-low buzzer18; source0.2s toggles buzzer.

- No additional defect established in this static pass; this is not a correctness certificate.

### Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | 17, 18 |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | 0 |

Verify exact analog module, supply/output swing, ADC reference and shared SPI/chip-select; allocate channels instead of reusing ch0 across simultaneous lessons.

### PV reference 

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

### Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 21. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

### Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | baseline, threshold excursion and bounded buzzer |
| invalid | Test warm-up/invalid readings, missing sensor and silence on stop. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Use the explicit proposed PV validation bounds; approve physical limits from the exact module before enabling its hardware backend. |
| stop | STOP requests the lesson-specific inactive state; verify acknowledgement deadline in simulation and later observe the physical state. Reconnect/restart requires explicit re-enable. |

### Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Verify module/heater supply and warm-up; observe controlled supplied-test response without claiming concentration or safety certification.

### Editable physical connection record — draft

The rows below transcribe source observations only. No wire is approved by this table. Complete the destination terminal, physical-pin number, direction, voltage domain, supply/ground, driver stage, bus ownership, reference drawing and reviewer before physical use. Power and ground are deliberately not inferred.

| Observed source | Exact destination | Numbering | Direction / voltage | Verification evidence |
| --- | --- | --- | --- | --- |
| BCM 17 | UNVERIFIED — record exact equipment | BCM; physical pin unverified | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |
| BCM 18 | UNVERIFIED — record exact equipment | BCM; physical pin unverified | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |
| ADC channel 0 | UNVERIFIED — record exact equipment | Source channel only | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |

### Source and update record

Manual ID: `kit-21`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 30. Kit case 22: IR remote decoding and RGB {#manual-kit-22}

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

Inspect the fixed key and map limitation

### Do one complete experiment

1. Open **Start_Kit_Examples.command** in this release. Select **case 22** in the lesson selector and click **Start simulation**. Wait for connected, fresh **SIM** data.
2. Choose a named example in the example selector. Click **Load example**: this fills the named controls and sends no device request.
3. If this page says the example requires output enable, click **Enable outputs**. Loading an example never enables outputs.
4. Click **Apply example** once. It sends the listed bounded sequence, waits for its observations and displays **PASS** or **FAIL** against model criteria. Watch the values while it runs; the panel may round them, while the automatic checks use the precise tolerances below. If the sequence lists STOP, it sends STOP automatically before finishing. Alternatively, edit one named field and click its adjacent **Apply**; those individual changes are your own experiment.
5. Click **Save selected lesson**, then **Open saved result**. The desktop displays the exact folder path under `outputs/example-22-YYYYMMDD-HHMMSS-microseconds/`. In `report.html`, find this case, its saved readbacks and quality. Cards show the final value and **Recorded range**; after a sequence ends with STOP, a final output ACK can be zero. Use the **Scalar CSV** link (`scalars.csv`) to locate the earlier step values, and `commands.jsonl` in the saved folder for requests. Record the folder path with your notes. A failed save is not a saved result.
6. Click **STOP** and wait for disabled outputs/stop acknowledgement where present; then click **Stop simulation**. Open the saved result again. Opening the HTML report sends no device requests.

The website is a reading guide. Its links do not start the desktop or send controls. Only the localhost simulator is used; no board or wire is required.

### Exact examples and observations


**Output enable: required before Apply example.**

#### Inspect the fixed key and map limitation

| Step | Requests sent by Apply example | Expected software observation |
| --- | --- | --- |
| 1 | Key map JSON (stored only) (`KEY:MAP:LOAD`) → `{"SIM-KEY-1":"blue"}` | After approximately 0.5 s: Fixed synthetic IR key (`KEY`) = `SIM-KEY-1`; Synthetic RGB duty triplet (`RGB:ACK`) = `[100, 0, 0]`; IR repeat count (not modeled) (`REPEAT:COUNT`) = `0`. Load a syntactically valid blue map. The model still emits its fixed red key response. |
| 2 | Key map JSON (stored only) (`KEY:MAP:LOAD`) → `{"SIM-KEY-1":"red"}` | After approximately 0.5 s: Fixed synthetic IR key (`KEY`) = `SIM-KEY-1`. Restore the red reference map; this demonstrates accepted configuration versus implemented behavior. |
| 3 | STOP and disable outputs (`STOP`) → `1` | After approximately 0.5 s: Output permission ACK (`ENABLED`) = `0`; STOP:ACK (`STOP:ACK`) = `1`. The example sends STOP; confirm outputs are disabled before saving the run. |


### Named controls for your next attempt

| Control | Accepted range/options | Unit | Meaning |
| --- | --- | --- | --- |
| Unused fixture (this model) (`SIM:INPUT`) | 0 … 255 | unused | This case does not consume SIM:INPUT. Use the named commands or time-based channels below; changing this number has no device-specific effect. |
| Key map JSON (stored only) (`KEY:MAP:LOAD`) | 0 … 39 | ASCII | Requires an ASCII JSON object <=39 characters. The current model validates this command but always emits fixed key SIM-KEY-1 and red; it does not apply the map. |
| Sample interval (`SAMPLE:PERIOD`) | 0.05 … 10 | s | The examples assume 0.2 s sampling; a sample occurs no more often than this interval. |
| Acquisition request (`ACQ:ENABLE`) | Pause (`0`); Acquire (`1`) |  |  |
| Synthetic sample fault (`SIM:FAULT`) | Normal (`normal`); Freeze (`freeze`); Malformed (`malformed`); Disconnect (`disconnect`) |  | Freeze holds samples and eventually ages STALE; malformed invalidates; disconnect also stops outputs. Restoring normal does not re-enable outputs. |
| Enable outputs explicitly (`ENABLE`) | 0 … 1 |  |  |
| STOP and disable outputs (`STOP`) | 0 … 1 |  |  |

### What the numbers mean

| Readback | Unit | Model/equation | Interpretation | Evidence kind |
| --- | --- | --- | --- | --- |
| Fixed synthetic IR key (`KEY`) |  | SIM-KEY-1 on every successful sample | No IR edge decoder, user key injection or loaded-map interpretation in this model. | synthetic_sample |
| IR repeat count (not modeled) (`REPEAT:COUNT`) | count | Remains initial 0 | Placeholder readback; it does not prove repeat decoding. | synthetic_sample |
| Synthetic RGB duty triplet (`RGB:ACK`) | % | IR fixed red; PIR motion red/idle green; temperature cold blue/normal green/hot red; disabled→[0,0,0] | Simulated driver acknowledgement, not observed channel brightness. | accepted_command |
| Output permission ACK (`ENABLED`) |  | Explicit ENABLE → 1; STOP → 0 | Accepted simulator permission, not observed electrical energization. | accepted_command |
| Sample quality (`QUALITY`) |  | normal → GOOD; freeze with age > stale limit → STALE; malformed → INVALID; disconnect → DISCONNECTED | Synthetic freshness and fault status; does not certify hardware. | synthetic_sample |

### If the expected result does not appear

Check connected/fresh data first. Confirm **Load example** was followed by **Apply example**, and enable outputs only when required. Read the displayed failure; a requested value is different from an ACK. After STOP or restart, output enable must be requested again. Save any failure evidence before changing the experiment. Do not reuse a PASS from another case or run.

The checks above are expected behavior of authored synthetic models. An ACK is a simulated driver acknowledgement; it is not independent physical measurement. This page supplies no verified physical wiring, pin allocation, module identity or WAGO register map. Those require separate verification before connecting actual equipment.

[Return to the learning route](<../../site/more-examples_en.html>) · [Earlier full case reference](<../../site/lesson-22_en.html>) · [Editable route source](<../../docs/content/MORE_EXAMPLES_EN.md>)

B6 · LIRC receiver + GPIO RGB

### Learning goal

Include receiver wiring, capture/mapping workflow and output polarity.

### Principle and worked example

An IR receiver turns optical modulation into decoded key frames. A key map assigns known frames to actions and repeat frames must be distinguished from new key presses. Unknown or partial frames should not execute an output command.

### Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified IR remote decoding and RGB module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

### Source and inspection

Source reference: `22.红外遥控器控制.ipynb`. Original source SHA256:

`cfe2eed4bd9a9a8cb7258c447abfe9848dcc64e002dac1c06f8da4428a30f4e9`

pylirc config /etc/lirc/conf; receiver pin not stated; RGB18/19/20; inverse mapping100/20/0.

- External LIRC configuration and receiver pin are not supplied by this notebook.

### Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | 18, 19, 20 |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | Not explicitly recorded |

Identify receiver model/pin/interface and keymap; verify RGB polarity; do not import host /etc paths.

### PV reference 

SIM: `TRAIN:SIM:KIT:22:`  HW: `TRAIN:HW:KIT:22:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `KEY` | string | ro |  | sample |
| `REPEAT:COUNT` | integer | ro | count | sample |
| `KEY:MAP:LOAD` | string | wo |  | command ASCII ≤39 chars |
| `RGB:ACK` | float_array | ro | % | driver ack |

### Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 22. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

### Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Replay known keys and repeats; update matching channel once per configured action. |
| invalid | Unknown/truncated keys and held-key repeat do not trigger unbounded actions. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Use the explicit proposed PV validation bounds; approve physical limits from the exact module before enabling its hardware backend. |
| stop | STOP requests the lesson-specific inactive state; verify acknowledgement deadline in simulation and later observe the physical state. Reconnect/restart requires explicit re-enable. |

### Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Capture actual remote keycodes, verify held-key behavior and measured indicator response.

### Editable physical connection record — draft

The rows below transcribe source observations only. No wire is approved by this table. Complete the destination terminal, physical-pin number, direction, voltage domain, supply/ground, driver stage, bus ownership, reference drawing and reviewer before physical use. Power and ground are deliberately not inferred.

| Observed source | Exact destination | Numbering | Direction / voltage | Verification evidence |
| --- | --- | --- | --- | --- |
| BCM 18 | UNVERIFIED — record exact equipment | BCM; physical pin unverified | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |
| BCM 19 | UNVERIFIED — record exact equipment | BCM; physical pin unverified | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |
| BCM 20 | UNVERIFIED — record exact equipment | BCM; physical pin unverified | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |

### Source and update record

Manual ID: `kit-22`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 31. Kit case 23: Touch switch {#manual-kit-23}

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

Touch and release a virtual switch

### Do one complete experiment

1. Open **Start_Kit_Examples.command** in this release. Select **case 23** in the lesson selector and click **Start simulation**. Wait for connected, fresh **SIM** data.
2. Choose a named example in the example selector. Click **Load example**: this fills the named controls and sends no device request.
3. If this page says the example requires output enable, click **Enable outputs**. Loading an example never enables outputs.
4. Click **Apply example** once. It sends the listed bounded sequence, waits for its observations and displays **PASS** or **FAIL** against model criteria. Watch the values while it runs; the panel may round them, while the automatic checks use the precise tolerances below. If the sequence lists STOP, it sends STOP automatically before finishing. Alternatively, edit one named field and click its adjacent **Apply**; those individual changes are your own experiment.
5. Click **Save selected lesson**, then **Open saved result**. The desktop displays the exact folder path under `outputs/example-23-YYYYMMDD-HHMMSS-microseconds/`. In `report.html`, find this case, its saved readbacks and quality. Cards show the final value and **Recorded range**; after a sequence ends with STOP, a final output ACK can be zero. Use the **Scalar CSV** link (`scalars.csv`) to locate the earlier step values, and `commands.jsonl` in the saved folder for requests. Record the folder path with your notes. A failed save is not a saved result.
6. Click **STOP** and wait for disabled outputs/stop acknowledgement where present; then click **Stop simulation**. Open the saved result again. Opening the HTML report sends no device requests.

The website is a reading guide. Its links do not start the desktop or send controls. Only the localhost simulator is used; no board or wire is required.

### Exact examples and observations


**Output enable: required before Apply example.**

#### Touch and release a virtual switch

| Step | Requests sent by Apply example | Expected software observation |
| --- | --- | --- |
| 1 | Touch-switch level (`SIM:INPUT`) → `0` | After approximately 0.5 s: Touch active (`TOUCH:STATE`) = `0`. Apply inactive 0 and wait for a sampled release. |
| 2 | Touch-switch level (`SIM:INPUT`) → `1` | After approximately 0.5 s: Touch active (`TOUCH:STATE`) = `1`. Apply active 1 and hold until a sampled active state is visible. |
| 3 | Touch-switch level (`SIM:INPUT`) → `0` | After approximately 0.5 s: Touch active (`TOUCH:STATE`) = `0`. Release to 0; save the complete inactive→active→inactive trace. |
| 4 | STOP and disable outputs (`STOP`) → `1` | After approximately 0.5 s: ENABLED (`ENABLED`) = `0`; STOP:ACK (`STOP:ACK`) = `1`. The example sends STOP; confirm outputs are disabled before saving the run. |


### Named controls for your next attempt

| Control | Accepted range/options | Unit | Meaning |
| --- | --- | --- | --- |
| Touch-switch level (`SIM:INPUT`) | Off / inactive (`0`); On / active (`1`) |  | Forced synthetic level: 0 inactive, 1 active. Polarity is a teaching convention, not verified wiring. |
| Minimum accepted edge spacing (`DEBOUNCE`) | 0 … 2 | s | The model rejects transitions closer than this interval; it does not simulate contact waveforms. |
| Sample interval (`SAMPLE:PERIOD`) | 0.05 … 10 | s | The examples assume 0.2 s sampling; a sample occurs no more often than this interval. |
| Acquisition request (`ACQ:ENABLE`) | Pause (`0`); Acquire (`1`) |  |  |
| Synthetic sample fault (`SIM:FAULT`) | Normal (`normal`); Freeze (`freeze`); Malformed (`malformed`); Disconnect (`disconnect`) |  | Freeze holds samples and eventually ages STALE; malformed invalidates; disconnect also stops outputs. Restoring normal does not re-enable outputs. |
| Enable outputs explicitly (`ENABLE`) | 0 … 1 |  |  |
| STOP and disable outputs (`STOP`) | 0 … 1 |  |  |

### What the numbers mean

| Readback | Unit | Model/equation | Interpretation | Evidence kind |
| --- | --- | --- | --- | --- |
| Touch active (`TOUCH:STATE`) |  | Forced fixture>0→1; fixture=0→0; debounce where available; PIR suppressed during warmup | Synthetic level with teaching polarity, not independently observed sensor feedback. | synthetic_sample |
| Accepted event count (`EVENT:COUNT`) | count | +1 on accepted inactive→active edge; sound case uses RAW>THRESHOLD with >0.5 s spacing | Synthetic events, not independently observed physical pulses; STOP does not reset this count. | synthetic_sample |
| Active-state red indicator (`IND:RED:ACK`) | % | 100×state if enabled, else 0 | Synthetic indicator duty acknowledgement. | accepted_command |
| Inactive-state green indicator (`IND:GREEN:ACK`) | % | 100×(1-state) if enabled, else 0 | Synthetic indicator duty acknowledgement. | accepted_command |
| Sample quality (`QUALITY`) |  | normal → GOOD; freeze with age > stale limit → STALE; malformed → INVALID; disconnect → DISCONNECTED | Synthetic freshness and fault status; does not certify hardware. | synthetic_sample |

### If the expected result does not appear

Check connected/fresh data first. Confirm **Load example** was followed by **Apply example**, and enable outputs only when required. Read the displayed failure; a requested value is different from an ACK. After STOP or restart, output enable must be requested again. Save any failure evidence before changing the experiment. Do not reuse a PASS from another case or run.

The checks above are expected behavior of authored synthetic models. An ACK is a simulated driver acknowledgement; it is not independent physical measurement. This page supplies no verified physical wiring, pin allocation, module identity or WAGO register map. Those require separate verification before connecting actual equipment.

[Return to the learning route](<../../site/more-examples_en.html>) · [Earlier full case reference](<../../site/lesson-23_en.html>) · [Editable route source](<../../docs/content/MORE_EXAMPLES_EN.md>)

B2 · GPIO digital input + indicator outputs

### Learning goal

Show raw/active/debounced states and event counter; distinguish input stop from indicator off.

### Principle and worked example

A capacitive touch board compares a sensing electrode with a threshold. Exercise stable touch, release and chatter. The binary state depends on module mode, grounding and environment; it is not a calibrated capacitance or force measurement.

### Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified Touch switch module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

### Source and inspection

Source reference: `23.触摸开关传感器实验.ipynb`. Original source SHA256:

`9fefcd30ceae2cbb938b43807bdf0b4c879826cf4cadb96853daab6c6521f833`

Signal GPIO17; red GPIO18, green GPIO27; pull_up=False.

- Input device is not explicitly closed by source cleanup; indicator-only cleanup requires review.

### Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | 17, 18, 27 |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | Not explicitly recorded |

Verify module signal polarity, pull-up/down, supply and indicator resistors; reserve all three pins.

### PV reference 

SIM: `TRAIN:SIM:KIT:23:`  HW: `TRAIN:HW:KIT:23:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `TOUCH:STATE` | enum | ro |  | sample |
| `EVENT:COUNT` | integer | ro | count | sample |
| `DEBOUNCE` | float | rw | s | configured parameter 0 .. 2 |
| `IND:RED:ACK` | float | ro | % | driver ack |
| `IND:GREEN:ACK` | float | ro | % | driver ack |

### Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 23. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

### Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Replay touch/release and startup state; count debounced events and update indicators. |
| invalid | Inject chatter, narrow pulses and invalid levels; document event versus polling limits. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Use the explicit proposed PV validation bounds; approve physical limits from the exact module before enabling its hardware backend. |
| stop | STOP requests the lesson-specific inactive state; verify acknowledgement deadline in simulation and later observe the physical state. Reconnect/restart requires explicit re-enable. |

### Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Operate the physical input several times; record observed polarity, event count and indicator relation.

### Editable physical connection record — draft

The rows below transcribe source observations only. No wire is approved by this table. Complete the destination terminal, physical-pin number, direction, voltage domain, supply/ground, driver stage, bus ownership, reference drawing and reviewer before physical use. Power and ground are deliberately not inferred.

| Observed source | Exact destination | Numbering | Direction / voltage | Verification evidence |
| --- | --- | --- | --- | --- |
| BCM 17 | UNVERIFIED — record exact equipment | BCM; physical pin unverified | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |
| BCM 18 | UNVERIFIED — record exact equipment | BCM; physical pin unverified | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |
| BCM 27 | UNVERIFIED — record exact equipment | BCM; physical pin unverified | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |

### Source and update record

Manual ID: `kit-23`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 32. Kit case 24: Ultrasonic range {#manual-kit-24}

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

Convert centimetres to distance and echo time

### Do one complete experiment

1. Open **Start_Kit_Examples.command** in this release. Select **case 24** in the lesson selector and click **Start simulation**. Wait for connected, fresh **SIM** data.
2. Choose a named example in the example selector. Click **Load example**: this fills the named controls and sends no device request.
3. If this page says the example requires output enable, click **Enable outputs**. Loading an example never enables outputs.
4. Click **Apply example** once. It sends the listed bounded sequence, waits for its observations and displays **PASS** or **FAIL** against model criteria. Watch the values while it runs; the panel may round them, while the automatic checks use the precise tolerances below. If the sequence lists STOP, it sends STOP automatically before finishing. Alternatively, edit one named field and click its adjacent **Apply**; those individual changes are your own experiment.
5. Click **Save selected lesson**, then **Open saved result**. The desktop displays the exact folder path under `outputs/example-24-YYYYMMDD-HHMMSS-microseconds/`. In `report.html`, find this case, its saved readbacks and quality. Cards show the final value and **Recorded range**; after a sequence ends with STOP, a final output ACK can be zero. Use the **Scalar CSV** link (`scalars.csv`) to locate the earlier step values, and `commands.jsonl` in the saved folder for requests. Record the folder path with your notes. A failed save is not a saved result.
6. Click **STOP** and wait for disabled outputs/stop acknowledgement where present; then click **Stop simulation**. Open the saved result again. Opening the HTML report sends no device requests.

The website is a reading guide. Its links do not start the desktop or send controls. Only the localhost simulator is used; no board or wire is required.

### Exact examples and observations


**Output enable: not required by this example.**

#### Convert centimetres to distance and echo time

| Step | Requests sent by Apply example | Expected software observation |
| --- | --- | --- |
| 1 | Ultrasonic distance clamp (`RANGE:MAX`) → `4`; Synthetic target distance (`SIM:INPUT`) → `100` | After approximately 0.5 s: Synthetic distance (`DISTANCE`) = `1`; Derived echo travel time (`ECHO:TIME`) ≈ `0.0058309037900874635` ± 1e-09. Set 4 m clamp and 100 cm fixture; expect 1 m and about 5.83 ms. |
| 2 | Synthetic target distance (`SIM:INPUT`) → `500` | After approximately 0.5 s: Synthetic distance (`DISTANCE`) = `4`; Derived echo travel time (`ECHO:TIME`) ≈ `0.023323615160349854` ± 1e-09. Apply 500 cm; distance clips to 4 m and echo to about 23.32 ms. |
| 3 | Synthetic target distance (`SIM:INPUT`) → `100` | After approximately 0.5 s: Synthetic distance (`DISTANCE`) = `1`. Return to 100 cm. |


### Named controls for your next attempt

| Control | Accepted range/options | Unit | Meaning |
| --- | --- | --- | --- |
| Synthetic target distance (`SIM:INPUT`) | 0 … 1000 | cm | Model DISTANCE=min(RANGE:MAX,max(0,input/100)) metres; ECHO:TIME=2×distance/343 s. No acoustic timeout or target physics is synthesized. |
| Ultrasonic distance clamp (`RANGE:MAX`) | 0.01 … 10 | m |  |
| Near reference (stored only) (`NEAR:THRESHOLD`) | 0 … 10 | m | Accepted reference parameter; this model has no near/alarm output or threshold comparison. |
| Sample interval (`SAMPLE:PERIOD`) | 0.05 … 10 | s | The examples assume 0.2 s sampling; a sample occurs no more often than this interval. |
| Acquisition request (`ACQ:ENABLE`) | Pause (`0`); Acquire (`1`) |  |  |
| Synthetic sample fault (`SIM:FAULT`) | Normal (`normal`); Freeze (`freeze`); Malformed (`malformed`); Disconnect (`disconnect`) |  | Freeze holds samples and eventually ages STALE; malformed invalidates; disconnect also stops outputs. Restoring normal does not re-enable outputs. |

### What the numbers mean

| Readback | Unit | Model/equation | Interpretation | Evidence kind |
| --- | --- | --- | --- | --- |
| Synthetic distance (`DISTANCE`) | m | Ultrasonic: clamp(input/100,0,RANGE:MAX) m; ToF: max(0,4×input) mm | Model range, not physical echo/range evidence; check the displayed unit. | synthetic_sample |
| Derived echo travel time (`ECHO:TIME`) | s | 2×DISTANCE/343 | Derived using fixed 343 m/s sound speed; not an independently timed pulse. | synthetic_sample |
| Accepted ultrasonic clamp (`RANGE:MAX`) | m | Configured upper bound in metres | Model clipping setting, not validated sensor range. | accepted_configuration |
| Sample quality (`QUALITY`) |  | normal → GOOD; freeze with age > stale limit → STALE; malformed → INVALID; disconnect → DISCONNECTED | Synthetic freshness and fault status; does not certify hardware. | synthetic_sample |

### If the expected result does not appear

Check connected/fresh data first. Confirm **Load example** was followed by **Apply example**, and enable outputs only when required. Read the displayed failure; a requested value is different from an ACK. After STOP or restart, output enable must be requested again. Save any failure evidence before changing the experiment. Do not reuse a PASS from another case or run.

The checks above are expected behavior of authored synthetic models. An ACK is a simulated driver acknowledgement; it is not independent physical measurement. This page supplies no verified physical wiring, pin allocation, module identity or WAGO register map. Those require separate verification before connecting actual equipment.

[Return to the learning route](<../../site/more-examples_en.html>) · [Earlier full case reference](<../../site/lesson-24_en.html>) · [Editable route source](<../../docs/content/MORE_EXAMPLES_EN.md>)

B6 · GPIO trigger/echo timing

### Learning goal

Show round-trip timing equation and environmental assumptions; source3m is not a verified range.

### Principle and worked example

For pulse-echo ultrasound, distance = sound speed × echo time / 2. At an assumed 343 m/s, a 1 ms round trip corresponds to 0.1715 m. Missing echo must time out, not become zero distance. Temperature, target geometry, blanking and echo voltage levels need exact-model verification.

### Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified Ultrasonic range module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

### Source and inspection

Source reference: `24.超声波传感器距离检测.ipynb`. Original source SHA256:

`69b4ab680c845bc18a644e6beeceb80931c0257d7af7c53ad6d486073c85e064`

echo17, trigger18, max_distance3m, threshold0.2m, outputcm, interval0.3s.

- No additional defect established in this static pass; this is not a correctness certificate.

### Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | 17, 18 |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | Not explicitly recorded |

Verify exact sensor and echo voltage compatibility/level shifting; timing acquisition belongs on the Pi/device side.

### PV reference 

SIM: `TRAIN:SIM:KIT:24:`  HW: `TRAIN:HW:KIT:24:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `DISTANCE` | float | ro | m | sample |
| `ECHO:TIME` | float | ro | s | sample |
| `RANGE:MAX` | float | rw | m | configured parameter 0.01 .. 10 |
| `NEAR:THRESHOLD` | float | rw | m | configured parameter 0 .. 10 |

### Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 24. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

### Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Model several distances and near threshold with unit conversion. |
| invalid | No echo, stuck echo, out-of-range and timeout cannot become a valid zero distance. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Reject invalid acquisition settings; no actuator limit test for this input-only lesson. |
| stop | Not an actuator lesson; pausing acquisition marks quality PAUSED and preserves the last sample timestamp. |

### Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Compare several measured target distances within approved usable range, including no target and stop sampling.

### Editable physical connection record — draft

The rows below transcribe source observations only. No wire is approved by this table. Complete the destination terminal, physical-pin number, direction, voltage domain, supply/ground, driver stage, bus ownership, reference drawing and reviewer before physical use. Power and ground are deliberately not inferred.

| Observed source | Exact destination | Numbering | Direction / voltage | Verification evidence |
| --- | --- | --- | --- | --- |
| BCM 17 | UNVERIFIED — record exact equipment | BCM; physical pin unverified | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |
| BCM 18 | UNVERIFIED — record exact equipment | BCM; physical pin unverified | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |

### Source and update record

Manual ID: `kit-24`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 33. Kit case 25: DS18B20 temperature {#manual-kit-25}

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

Change probe temperature and inject a CRC failure

### Do one complete experiment

1. Open **Start_Kit_Examples.command** in this release. Select **case 25** in the lesson selector and click **Start simulation**. Wait for connected, fresh **SIM** data.
2. Choose a named example in the example selector. Click **Load example**: this fills the named controls and sends no device request.
3. If this page says the example requires output enable, click **Enable outputs**. Loading an example never enables outputs.
4. Click **Apply example** once. It sends the listed bounded sequence, waits for its observations and displays **PASS** or **FAIL** against model criteria. Watch the values while it runs; the panel may round them, while the automatic checks use the precise tolerances below. If the sequence lists STOP, it sends STOP automatically before finishing. Alternatively, edit one named field and click its adjacent **Apply**; those individual changes are your own experiment.
5. Click **Save selected lesson**, then **Open saved result**. The desktop displays the exact folder path under `outputs/example-25-YYYYMMDD-HHMMSS-microseconds/`. In `report.html`, find this case, its saved readbacks and quality. Cards show the final value and **Recorded range**; after a sequence ends with STOP, a final output ACK can be zero. Use the **Scalar CSV** link (`scalars.csv`) to locate the earlier step values, and `commands.jsonl` in the saved folder for requests. Record the folder path with your notes. A failed save is not a saved result.
6. Click **STOP** and wait for disabled outputs/stop acknowledgement where present; then click **Stop simulation**. Open the saved result again. Opening the HTML report sends no device requests.

The website is a reading guide. Its links do not start the desktop or send controls. Only the localhost simulator is used; no board or wire is required.

### Exact examples and observations


**Output enable: not required by this example.**

#### Change probe temperature and inject a CRC failure

| Step | Requests sent by Apply example | Expected software observation |
| --- | --- | --- |
| 1 | Synthetic temperature (`SIM:INPUT`) → `18` | After approximately 0.5 s: Synthetic temperature (`TEMP`) = `18`; Synthetic probe identifier (`SENSOR:ID`) = `SIM-28-000001`; Synthetic CRC flag (`CRC:OK`) = `1`. Apply 18 C; inspect the fixed simulator probe ID and CRC flag. |
| 2 | Synthetic temperature (`SIM:INPUT`) → `32` | After approximately 0.5 s: Synthetic temperature (`TEMP`) = `32`. Apply 32 C and then inject malformed input; last temperature remains, but quality isINVALID and CRC0. |
| 3 | Synthetic sample fault (`SIM:FAULT`) → `malformed` | After approximately 0.5 s: Sample quality (`QUALITY`) = `INVALID`; Synthetic CRC flag (`CRC:OK`) = `0`. Inject malformed sample. |
| 4 | Synthetic sample fault (`SIM:FAULT`) → `normal`; Synthetic temperature (`SIM:INPUT`) → `25` | After approximately 0.5 s: Synthetic temperature (`TEMP`) = `25`; Sample quality (`QUALITY`) = `GOOD`; Synthetic CRC flag (`CRC:OK`) = `1`. Restore normal samples at 25 C and save recovery. |


### Named controls for your next attempt

| Control | Accepted range/options | Unit | Meaning |
| --- | --- | --- | --- |
| Synthetic temperature (`SIM:INPUT`) | -40 … 80 | degC | Directly sets TEMP. Other channels keep their own deterministic time functions; it does not set humidity, pressure, acceleration or independent joystick axes. |
| Sample interval (`SAMPLE:PERIOD`) | 0.05 … 10 | s | The examples assume 0.2 s sampling; a sample occurs no more often than this interval. |
| Acquisition request (`ACQ:ENABLE`) | Pause (`0`); Acquire (`1`) |  |  |
| Synthetic sample fault (`SIM:FAULT`) | Normal (`normal`); Freeze (`freeze`); Malformed (`malformed`); Disconnect (`disconnect`) |  | Freeze holds samples and eventually ages STALE; malformed invalidates; disconnect also stops outputs. Restoring normal does not re-enable outputs. |

### What the numbers mean

| Readback | Unit | Model/equation | Interpretation | Evidence kind |
| --- | --- | --- | --- | --- |
| Synthetic temperature (`TEMP`) | degC | Direct fixture in degC; case 17 uses beta divider equation; without fixture 25+5 sin(t/10) | Synthetic sample or model-derived thermistor temperature, not a calibrated probe reading. | synthetic_sample |
| Synthetic probe identifier (`SENSOR:ID`) |  | SIM-28-000001 | Fixed simulator identity, not a discovered physical serial number. | synthetic_sample |
| Synthetic CRC flag (`CRC:OK`) |  | normal sample→1; malformed fault→0 | Injected parser-validity flag; no 1-wire hardware CRC transaction occurs. | synthetic_sample |
| Sample quality (`QUALITY`) |  | normal → GOOD; freeze with age > stale limit → STALE; malformed → INVALID; disconnect → DISCONNECTED | Synthetic freshness and fault status; does not certify hardware. | synthetic_sample |
| Successful sample count (`HEARTBEAT`) | count | +1 per successful sample | Advances only when acquisition is active and fault is normal. | synthetic_sample |

### If the expected result does not appear

Check connected/fresh data first. Confirm **Load example** was followed by **Apply example**, and enable outputs only when required. Read the displayed failure; a requested value is different from an ACK. After STOP or restart, output enable must be requested again. Save any failure evidence before changing the experiment. Do not reuse a PASS from another case or run.

The checks above are expected behavior of authored synthetic models. An ACK is a simulated driver acknowledgement; it is not independent physical measurement. This page supplies no verified physical wiring, pin allocation, module identity or WAGO register map. Those require separate verification before connecting actual equipment.

[Return to the learning route](<../../site/more-examples_en.html>) · [Earlier full case reference](<../../site/lesson-25_en.html>) · [Editable route source](<../../docs/content/MORE_EXAMPLES_EN.md>)

B5 · Linux 1-wire sysfs

### Learning goal

Document overlay setup as explicit installation step, CRC, unique identity and conversion cadence.

### Principle and worked example

DS18B20 data read through Linux 1-wire includes a CRC result and temperature text. Accept a temperature only after valid CRC and complete parsing for the configured device ID. A malformed record must retain invalid quality instead of being silently converted to 0 degrees Celsius.

### Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified DS18B20 temperature module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

### Source and inspection

Source reference: `25.DS18B20温度传感器实验.ipynb`. Original source SHA256:

`68da5b5ade0ad91207c29849b029e3b30f696b6ca6e20d0a6fc02fa1a7cc4248`

modprobe w1-gpio/w1-therm at import; scans all /sys/bus/w1/devices and keeps last nonmaster ID; t/1000.

- Import changes kernel state; CRC ignored; parse error returns0; arbitrary sensor selection, double read and busy loop.

### Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | Not explicitly recorded |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | Not explicitly recorded |

Verify sensor type, parasite/externally powered topology, pull-up and explicitly selected unique sensor ID; GPIO overlay pin not given by notebook.

### PV reference 

SIM: `TRAIN:SIM:KIT:25:`  HW: `TRAIN:HW:KIT:25:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `TEMP` | float | ro | degC | sample |
| `SENSOR:ID` | string | ro |  | sample |
| `CRC:OK` | enum | ro |  | sample |

### Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 25. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

### Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Parse positive, negative and valid0C files with CRC metadata. |
| invalid | Missing/short/bad CRC/unparsable payload gives invalid quality, never valid0C. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Reject invalid acquisition settings; no actuator limit test for this input-only lesson. |
| stop | Not an actuator lesson; pausing acquisition marks quality PAUSED and preserves the last sample timestamp. |

### Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Verify selected ID, compare steady temperatures with reference and reconnect the same device.

### Editable physical connection record — draft

The rows below transcribe source observations only. No wire is approved by this table. Complete the destination terminal, physical-pin number, direction, voltage domain, supply/ground, driver stage, bus ownership, reference drawing and reviewer before physical use. Power and ground are deliberately not inferred.

| Observed source | Exact destination | Numbering | Direction / voltage | Verification evidence |
| --- | --- | --- | --- | --- |
| UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |

### Source and update record

Manual ID: `kit-25`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 34. Kit case 26: Rotary encoder {#manual-kit-26}

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

Accumulate reverse steps, hold and reset

### Do one complete experiment

1. Open **Start_Kit_Examples.command** in this release. Select **case 26** in the lesson selector and click **Start simulation**. Wait for connected, fresh **SIM** data.
2. Choose a named example in the example selector. Click **Load example**: this fills the named controls and sends no device request.
3. If this page says the example requires output enable, click **Enable outputs**. Loading an example never enables outputs.
4. Click **Apply example** once. It sends the listed bounded sequence, waits for its observations and displays **PASS** or **FAIL** against model criteria. Watch the values while it runs; the panel may round them, while the automatic checks use the precise tolerances below. If the sequence lists STOP, it sends STOP automatically before finishing. Alternatively, edit one named field and click its adjacent **Apply**; those individual changes are your own experiment.
5. Click **Save selected lesson**, then **Open saved result**. The desktop displays the exact folder path under `outputs/example-26-YYYYMMDD-HHMMSS-microseconds/`. In `report.html`, find this case, its saved readbacks and quality. Cards show the final value and **Recorded range**; after a sequence ends with STOP, a final output ACK can be zero. Use the **Scalar CSV** link (`scalars.csv`) to locate the earlier step values, and `commands.jsonl` in the saved folder for requests. Record the folder path with your notes. A failed save is not a saved result.
6. Click **STOP** and wait for disabled outputs/stop acknowledgement where present; then click **Stop simulation**. Open the saved result again. Opening the HTML report sends no device requests.

The website is a reading guide. Its links do not start the desktop or send controls. Only the localhost simulator is used; no board or wire is required.

### Exact examples and observations


**Output enable: not required by this example.**

#### Accumulate reverse steps, hold and reset

| Step | Requests sent by Apply example | Expected software observation |
| --- | --- | --- |
| 1 | Encoder increment per successful sample (`SIM:INPUT`) → `0`; Reset encoder count (`COUNT:RESET`) → `1` | After approximately 0.5 s: Synthetic encoder position count (`COUNT`) = `0`. Hold the fixture at 0 and reset the counter. |
| 2 | Encoder increment per successful sample (`SIM:INPUT`) → `-2` | After approximately 0.5 s: Synthetic encoder position count (`COUNT`) ≤ `-2`; Model direction code (`DIRECTION`) = `0`. Apply -2 per successful sample; the count becomes negative and direction 0. |
| 3 | Encoder increment per successful sample (`SIM:INPUT`) → `0` | After approximately 0.5 s: Synthetic encoder position count (`COUNT`) ≤ `-2`. Hold at 0; count remains negative. This is a per-sample increment, not an absolute angle. |
| 4 | Reset encoder count (`COUNT:RESET`) → `1` | After approximately 0.5 s: Synthetic encoder position count (`COUNT`) = `0`. With fixture 0, reset to an exact zero. |


### Named controls for your next attempt

| Control | Accepted range/options | Unit | Meaning |
| --- | --- | --- | --- |
| Encoder increment per successful sample (`SIM:INPUT`) | -10 … 10 | count/sample | int(input) is added on every successful sample while held. This is not an absolute angle or a one-click pulse; set 0 to hold. Direction is 1 for input>=0, otherwise 0. BUTTON is not modeled. |
| Reset encoder count (`COUNT:RESET`) | 0 … 1 |  | Set increment fixture to 0 before reset, or the next sample immediately adds another increment. |
| Sample interval (`SAMPLE:PERIOD`) | 0.05 … 10 | s | The examples assume 0.2 s sampling; a sample occurs no more often than this interval. |
| Acquisition request (`ACQ:ENABLE`) | Pause (`0`); Acquire (`1`) |  |  |
| Synthetic sample fault (`SIM:FAULT`) | Normal (`normal`); Freeze (`freeze`); Malformed (`malformed`); Disconnect (`disconnect`) |  | Freeze holds samples and eventually ages STALE; malformed invalidates; disconnect also stops outputs. Restoring normal does not re-enable outputs. |

### What the numbers mean

| Readback | Unit | Model/equation | Interpretation | Evidence kind |
| --- | --- | --- | --- | --- |
| Synthetic encoder position count (`COUNT`) | count | +int(input) each successful sample; COUNT:RESET sets 0 before next sample | Accumulated fixture increments; not physical shaft feedback. | synthetic_sample |
| Model direction code (`DIRECTION`) |  | Joystick: centre=0/high=1/low=2; encoder: input>=0→1; fan: ACK>=0→1 | Case-specific synthetic state; zero-speed fan and held encoder report 1. | synthetic_sample |
| Encoder button (not modeled) (`BUTTON`) |  | Remains initial 0 | Placeholder; SIM:PRESS does not update this field. | synthetic_sample |
| Sample quality (`QUALITY`) |  | normal → GOOD; freeze with age > stale limit → STALE; malformed → INVALID; disconnect → DISCONNECTED | Synthetic freshness and fault status; does not certify hardware. | synthetic_sample |

### If the expected result does not appear

Check connected/fresh data first. Confirm **Load example** was followed by **Apply example**, and enable outputs only when required. Read the displayed failure; a requested value is different from an ACK. After STOP or restart, output enable must be requested again. Save any failure evidence before changing the experiment. Do not reuse a PASS from another case or run.

The checks above are expected behavior of authored synthetic models. An ACK is a simulated driver acknowledgement; it is not independent physical measurement. This page supplies no verified physical wiring, pin allocation, module identity or WAGO register map. Those require separate verification before connecting actual equipment.

[Return to the learning route](<../../site/more-examples_en.html>) · [Earlier full case reference](<../../site/lesson-26_en.html>) · [Editable route source](<../../docs/content/MORE_EXAMPLES_EN.md>)

B6 · GPIO quadrature + button

### Learning goal

Explain quadrature decoding, count limits, event timing and reset semantics.

### Principle and worked example

A quadrature encoder has two phase-shifted digital channels. A defined transition table determines direction and increments. State skipping or impossible transitions should be counted or rejected. Commanded counts become angle only after specifying pulses per revolution, edge multiplier and gearing.

### Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified Rotary encoder module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

### Source and inspection

Source reference: `26.旋转编码器实验.ipynb`. Original source SHA256:

`348eb13965cf9d423cdc2e3320ea811852ee8f4cd6eb08eca96df9388785951e`

A17/B18, button27; source polls0.1s, adds encoder.steps then clears; button resets count.

- No additional defect established in this static pass; this is not a correctness certificate.

### Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | 17, 18, 27 |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | Not explicitly recorded |

Verify A/B/SW polarity, pull-ups and steps-per-detent; reserve pins; do not assume default max_steps is unlimited.

### PV reference 

SIM: `TRAIN:SIM:KIT:26:`  HW: `TRAIN:HW:KIT:26:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `COUNT` | integer | ro | count | sample |
| `DIRECTION` | enum | ro |  | sample |
| `BUTTON` | enum | ro |  | sample |
| `COUNT:RESET` | enum | wo |  | command 0 .. 1 |

### Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 26. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

### Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Replay forward/reverse quadrature and reset without lost increments. |
| invalid | Illegal transition, bounce, reset race and bursts exceeding polling interval. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Reject invalid acquisition settings; no actuator limit test for this input-only lesson. |
| stop | Not an actuator lesson; pausing acquisition marks quality PAUSED and preserves the last sample timestamp. |

### Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Manually count equal clockwise/anticlockwise detents and reset; record sign and detent ratio.

### Editable physical connection record — draft

The rows below transcribe source observations only. No wire is approved by this table. Complete the destination terminal, physical-pin number, direction, voltage domain, supply/ground, driver stage, bus ownership, reference drawing and reviewer before physical use. Power and ground are deliberately not inferred.

| Observed source | Exact destination | Numbering | Direction / voltage | Verification evidence |
| --- | --- | --- | --- | --- |
| BCM 17 | UNVERIFIED — record exact equipment | BCM; physical pin unverified | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |
| BCM 18 | UNVERIFIED — record exact equipment | BCM; physical pin unverified | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |
| BCM 27 | UNVERIFIED — record exact equipment | BCM; physical pin unverified | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |

### Source and update record

Manual ID: `kit-26`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 35. Kit case 27: DHT11 temperature/humidity {#manual-kit-27}

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

Change temperature while humidity follows time

### Do one complete experiment

1. Open **Start_Kit_Examples.command** in this release. Select **case 27** in the lesson selector and click **Start simulation**. Wait for connected, fresh **SIM** data.
2. Choose a named example in the example selector. Click **Load example**: this fills the named controls and sends no device request.
3. If this page says the example requires output enable, click **Enable outputs**. Loading an example never enables outputs.
4. Click **Apply example** once. It sends the listed bounded sequence, waits for its observations and displays **PASS** or **FAIL** against model criteria. Watch the values while it runs; the panel may round them, while the automatic checks use the precise tolerances below. If the sequence lists STOP, it sends STOP automatically before finishing. Alternatively, edit one named field and click its adjacent **Apply**; those individual changes are your own experiment.
5. Click **Save selected lesson**, then **Open saved result**. The desktop displays the exact folder path under `outputs/example-27-YYYYMMDD-HHMMSS-microseconds/`. In `report.html`, find this case, its saved readbacks and quality. Cards show the final value and **Recorded range**; after a sequence ends with STOP, a final output ACK can be zero. Use the **Scalar CSV** link (`scalars.csv`) to locate the earlier step values, and `commands.jsonl` in the saved folder for requests. Record the folder path with your notes. A failed save is not a saved result.
6. Click **STOP** and wait for disabled outputs/stop acknowledgement where present; then click **Stop simulation**. Open the saved result again. Opening the HTML report sends no device requests.

The website is a reading guide. Its links do not start the desktop or send controls. Only the localhost simulator is used; no board or wire is required.

### Exact examples and observations


**Output enable: not required by this example.**

#### Change temperature while humidity follows time

| Step | Requests sent by Apply example | Expected software observation |
| --- | --- | --- |
| 1 | Synthetic temperature (`SIM:INPUT`) → `18` | After approximately 0.5 s: Synthetic temperature (`TEMP`) = `18`; Synthetic relative humidity (`HUMIDITY`) ≥ `40`; Synthetic relative humidity (`HUMIDITY`) ≤ `60`. Apply 18 C; humidity remains in its independent 40..60%RH time function. |
| 2 | Synthetic temperature (`SIM:INPUT`) → `32` | After approximately 0.5 s: Synthetic temperature (`TEMP`) = `32`; Read failures (not accumulated) (`READ:FAILURES`) = `0`. Apply 32 C; no humidity or failure-count relationship is synthesized. |
| 3 | Synthetic temperature (`SIM:INPUT`) → `25` | After approximately 0.5 s: Synthetic temperature (`TEMP`) = `25`. Return to 25 C. |


### Named controls for your next attempt

| Control | Accepted range/options | Unit | Meaning |
| --- | --- | --- | --- |
| Synthetic temperature (`SIM:INPUT`) | -40 … 80 | degC | Directly sets TEMP. Other channels keep their own deterministic time functions; it does not set humidity, pressure, acceleration or independent joystick axes. |
| Sample interval (`SAMPLE:PERIOD`) | 0.05 … 10 | s | The examples assume 0.2 s sampling; a sample occurs no more often than this interval. |
| Acquisition request (`ACQ:ENABLE`) | Pause (`0`); Acquire (`1`) |  |  |
| Synthetic sample fault (`SIM:FAULT`) | Normal (`normal`); Freeze (`freeze`); Malformed (`malformed`); Disconnect (`disconnect`) |  | Freeze holds samples and eventually ages STALE; malformed invalidates; disconnect also stops outputs. Restoring normal does not re-enable outputs. |

### What the numbers mean

| Readback | Unit | Model/equation | Interpretation | Evidence kind |
| --- | --- | --- | --- | --- |
| Synthetic temperature (`TEMP`) | degC | Direct fixture in degC; case 17 uses beta divider equation; without fixture 25+5 sin(t/10) | Synthetic sample or model-derived thermistor temperature, not a calibrated probe reading. | synthetic_sample |
| Synthetic relative humidity (`HUMIDITY`) | %RH | 50+10sin(t/5) | Time-based fixture independent of temperature input; not a psychrometric model. | synthetic_sample |
| Read failures (not accumulated) (`READ:FAILURES`) | count | Remains initial 0 | Fault status is shown by QUALITY; this model does not increment this placeholder. | synthetic_sample |
| Sample quality (`QUALITY`) |  | normal → GOOD; freeze with age > stale limit → STALE; malformed → INVALID; disconnect → DISCONNECTED | Synthetic freshness and fault status; does not certify hardware. | synthetic_sample |

### If the expected result does not appear

Check connected/fresh data first. Confirm **Load example** was followed by **Apply example**, and enable outputs only when required. Read the displayed failure; a requested value is different from an ACK. After STOP or restart, output enable must be requested again. Save any failure evidence before changing the experiment. Do not reuse a PASS from another case or run.

The checks above are expected behavior of authored synthetic models. An ACK is a simulated driver acknowledgement; it is not independent physical measurement. This page supplies no verified physical wiring, pin allocation, module identity or WAGO register map. Those require separate verification before connecting actual equipment.

[Return to the learning route](<../../site/more-examples_en.html>) · [Earlier full case reference](<../../site/lesson-27_en.html>) · [Editable route source](<../../docs/content/MORE_EXAMPLES_EN.md>)

B5 · GPIO DHT timing

### Learning goal

Explain minimum sample interval, retry counts and sample validity.

### Principle and worked example

DHT11 provides a timed digital temperature and humidity frame. Respect the model-specific minimum reading interval, validate the frame and retain failure counts. A last valid value must be labelled stale when it ages; an old value must not look like a new successful measurement.

### Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified DHT11 temperature/humidity module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

### Source and inspection

Source reference: `27.湿度传感器检测实验.ipynb`. Original source SHA256:

`aef3bab5dd1fc25394c06f0a5c797e2ffb8bbcb55581dd92871c279abb37b672`

adafruit_dht.DHT11(board.D17), interval2s; RuntimeError retried.

- Exception handler references undefined dhtDevice instead of makerobo_dhtDevice; shutdown cleanup missing.

### Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | 17 |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | Not explicitly recorded |

Verify DHT11 identity, supply/logic, pull-up and library timing support on exact Pi/OS.

### PV reference 

SIM: `TRAIN:SIM:KIT:27:`  HW: `TRAIN:HW:KIT:27:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `TEMP` | float | ro | degC | sample |
| `HUMIDITY` | float | ro | %RH | sample |
| `READ:FAILURES` | integer | ro | count | sample |

### Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 27. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

### Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Valid temperature/humidity samples and transient-retry recovery. |
| invalid | Checksum/timing error, impossible humidity and sample-too-fast requests retain invalid quality. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Reject invalid acquisition settings; no actuator limit test for this input-only lesson. |
| stop | Not an actuator lesson; pausing acquisition marks quality PAUSED and preserves the last sample timestamp. |

### Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Compare with reference under stable conditions using datasheet-based tolerances and observe disconnect recovery.

### Editable physical connection record — draft

The rows below transcribe source observations only. No wire is approved by this table. Complete the destination terminal, physical-pin number, direction, voltage domain, supply/ground, driver stage, bus ownership, reference drawing and reviewer before physical use. Power and ground are deliberately not inferred.

| Observed source | Exact destination | Numbering | Direction / voltage | Verification evidence |
| --- | --- | --- | --- | --- |
| BCM 17 | UNVERIFIED — record exact equipment | BCM; physical pin unverified | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |

### Source and update record

Manual ID: `kit-27`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 36. Kit case 28: IR obstacle switch {#manual-kit-28}

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

Introduce and remove a virtual obstacle

### Do one complete experiment

1. Open **Start_Kit_Examples.command** in this release. Select **case 28** in the lesson selector and click **Start simulation**. Wait for connected, fresh **SIM** data.
2. Choose a named example in the example selector. Click **Load example**: this fills the named controls and sends no device request.
3. If this page says the example requires output enable, click **Enable outputs**. Loading an example never enables outputs.
4. Click **Apply example** once. It sends the listed bounded sequence, waits for its observations and displays **PASS** or **FAIL** against model criteria. Watch the values while it runs; the panel may round them, while the automatic checks use the precise tolerances below. If the sequence lists STOP, it sends STOP automatically before finishing. Alternatively, edit one named field and click its adjacent **Apply**; those individual changes are your own experiment.
5. Click **Save selected lesson**, then **Open saved result**. The desktop displays the exact folder path under `outputs/example-28-YYYYMMDD-HHMMSS-microseconds/`. In `report.html`, find this case, its saved readbacks and quality. Cards show the final value and **Recorded range**; after a sequence ends with STOP, a final output ACK can be zero. Use the **Scalar CSV** link (`scalars.csv`) to locate the earlier step values, and `commands.jsonl` in the saved folder for requests. Record the folder path with your notes. A failed save is not a saved result.
6. Click **STOP** and wait for disabled outputs/stop acknowledgement where present; then click **Stop simulation**. Open the saved result again. Opening the HTML report sends no device requests.

The website is a reading guide. Its links do not start the desktop or send controls. Only the localhost simulator is used; no board or wire is required.

### Exact examples and observations


**Output enable: not required by this example.**

#### Introduce and remove a virtual obstacle

| Step | Requests sent by Apply example | Expected software observation |
| --- | --- | --- |
| 1 | Obstacle-switch level (`SIM:INPUT`) → `0` | After approximately 0.5 s: Obstacle active (`OBSTACLE`) = `0`. Apply inactive 0 and wait for a sampled release. |
| 2 | Obstacle-switch level (`SIM:INPUT`) → `1` | After approximately 0.5 s: Obstacle active (`OBSTACLE`) = `1`. Apply active 1 and hold until a sampled active state is visible. |
| 3 | Obstacle-switch level (`SIM:INPUT`) → `0` | After approximately 0.5 s: Obstacle active (`OBSTACLE`) = `0`. Release to 0; save the complete inactive→active→inactive trace. |


### Named controls for your next attempt

| Control | Accepted range/options | Unit | Meaning |
| --- | --- | --- | --- |
| Obstacle-switch level (`SIM:INPUT`) | Off / inactive (`0`); On / active (`1`) |  | Forced synthetic level: 0 inactive, 1 active. Polarity is a teaching convention, not verified wiring. |
| Minimum accepted edge spacing (`DEBOUNCE`) | 0 … 2 | s | The model rejects transitions closer than this interval; it does not simulate contact waveforms. |
| Sample interval (`SAMPLE:PERIOD`) | 0.05 … 10 | s | The examples assume 0.2 s sampling; a sample occurs no more often than this interval. |
| Acquisition request (`ACQ:ENABLE`) | Pause (`0`); Acquire (`1`) |  |  |
| Synthetic sample fault (`SIM:FAULT`) | Normal (`normal`); Freeze (`freeze`); Malformed (`malformed`); Disconnect (`disconnect`) |  | Freeze holds samples and eventually ages STALE; malformed invalidates; disconnect also stops outputs. Restoring normal does not re-enable outputs. |

### What the numbers mean

| Readback | Unit | Model/equation | Interpretation | Evidence kind |
| --- | --- | --- | --- | --- |
| Obstacle active (`OBSTACLE`) |  | Forced fixture>0→1; fixture=0→0; debounce where available; PIR suppressed during warmup | Synthetic level with teaching polarity, not independently observed sensor feedback. | synthetic_sample |
| Accepted event count (`EVENT:COUNT`) | count | +1 on accepted inactive→active edge; sound case uses RAW>THRESHOLD with >0.5 s spacing | Synthetic events, not independently observed physical pulses; STOP does not reset this count. | synthetic_sample |
| Sample quality (`QUALITY`) |  | normal → GOOD; freeze with age > stale limit → STALE; malformed → INVALID; disconnect → DISCONNECTED | Synthetic freshness and fault status; does not certify hardware. | synthetic_sample |
| Successful sample count (`HEARTBEAT`) | count | +1 per successful sample | Advances only when acquisition is active and fault is normal. | synthetic_sample |

### If the expected result does not appear

Check connected/fresh data first. Confirm **Load example** was followed by **Apply example**, and enable outputs only when required. Read the displayed failure; a requested value is different from an ACK. After STOP or restart, output enable must be requested again. Save any failure evidence before changing the experiment. Do not reuse a PASS from another case or run.

The checks above are expected behavior of authored synthetic models. An ACK is a simulated driver acknowledgement; it is not independent physical measurement. This page supplies no verified physical wiring, pin allocation, module identity or WAGO register map. Those require separate verification before connecting actual equipment.

[Return to the learning route](<../../site/more-examples_en.html>) · [Earlier full case reference](<../../site/lesson-28_en.html>) · [Editable route source](<../../docs/content/MORE_EXAMPLES_EN.md>)

B4 · GPIO digital input

### Learning goal

Explain comparator adjustment and distinction from a distance sensor.

### Principle and worked example

An IR obstacle board compares reflected light with a threshold. A binary obstacle indication depends on reflectivity, ambient illumination and geometry. It is not an absolute distance measurement; teach polarity and event filtering separately.

### Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified IR obstacle switch module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

### Source and inspection

Source reference: `28.红外避障传感器实验.ipynb`. Original source SHA256:

`2560ce2e44212144379d4c7d687f5fdea476ea126453fe219c08cd81c243b48f`

Button17,pull_up=True; source sleeps1s only when active.

- No sleep when inactive; source can busy-loop; no explicit input cleanup.

### Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | 17 |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | Not explicitly recorded |

Verify optical threshold, signal polarity, supply and response to target reflectivity.

### PV reference 

SIM: `TRAIN:SIM:KIT:28:`  HW: `TRAIN:HW:KIT:28:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `OBSTACLE` | enum | ro |  | sample |
| `EVENT:COUNT` | integer | ro | count | sample |
| `DEBOUNCE` | float | rw | s | configured parameter 0 .. 2 |

### Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 28. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

### Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Obstacle present/absent transitions at bounded acquisition rate. |
| invalid | Persistent clear state must not produce a busy loop; inject chatter and saturation. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Reject invalid acquisition settings; no actuator limit test for this input-only lesson. |
| stop | Not an actuator lesson; pausing acquisition marks quality PAUSED and preserves the last sample timestamp. |

### Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Observe several target surfaces and distances; record comparator state without claiming calibrated range.

### Editable physical connection record — draft

The rows below transcribe source observations only. No wire is approved by this table. Complete the destination terminal, physical-pin number, direction, voltage domain, supply/ground, driver stage, bus ownership, reference drawing and reviewer before physical use. Power and ground are deliberately not inferred.

| Observed source | Exact destination | Numbering | Direction / voltage | Verification evidence |
| --- | --- | --- | --- | --- |
| BCM 17 | UNVERIFIED — record exact equipment | BCM; physical pin unverified | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |

### Source and update record

Manual ID: `kit-28`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 37. Kit case 29: I2C LCD1602 {#manual-kit-29}

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

Write two LCD rows, then clear

### Do one complete experiment

1. Open **Start_Kit_Examples.command** in this release. Select **case 29** in the lesson selector and click **Start simulation**. Wait for connected, fresh **SIM** data.
2. Choose a named example in the example selector. Click **Load example**: this fills the named controls and sends no device request.
3. If this page says the example requires output enable, click **Enable outputs**. Loading an example never enables outputs.
4. Click **Apply example** once. It sends the listed bounded sequence, waits for its observations and displays **PASS** or **FAIL** against model criteria. Watch the values while it runs; the panel may round them, while the automatic checks use the precise tolerances below. If the sequence lists STOP, it sends STOP automatically before finishing. Alternatively, edit one named field and click its adjacent **Apply**; those individual changes are your own experiment.
5. Click **Save selected lesson**, then **Open saved result**. The desktop displays the exact folder path under `outputs/example-29-YYYYMMDD-HHMMSS-microseconds/`. In `report.html`, find this case, its saved readbacks and quality. Cards show the final value and **Recorded range**; after a sequence ends with STOP, a final output ACK can be zero. Use the **Scalar CSV** link (`scalars.csv`) to locate the earlier step values, and `commands.jsonl` in the saved folder for requests. Record the folder path with your notes. A failed save is not a saved result.
6. Click **STOP** and wait for disabled outputs/stop acknowledgement where present; then click **Stop simulation**. Open the saved result again. Opening the HTML report sends no device requests.

The website is a reading guide. Its links do not start the desktop or send controls. Only the localhost simulator is used; no board or wire is required.

### Exact examples and observations


**Output enable: required before Apply example.**

#### Write two LCD rows, then clear

| Step | Requests sent by Apply example | Expected software observation |
| --- | --- | --- |
| 1 | LCD first row (`TEXT:ROW1`) → `EPICS Lab`; LCD second row (`TEXT:ROW2`) → `Hello EPICS` | After approximately 0.5 s: Accepted LCD text (`TEXT:ACK`) = `EPICS Lab\|Hello EPICS`. Write EPICS Lab and Hello EPICS; compare requested rows with the combined ACK. |
| 2 | LCD second row (`TEXT:ROW2`) → `Saved example` | After approximately 0.5 s: Accepted LCD text (`TEXT:ACK`) = `EPICS Lab\|Saved example`. Replace row 2 with Saved example. |
| 3 | Clear display (`CLEAR`) → `1` | After approximately 0.5 s: Accepted LCD text (`TEXT:ACK`) = `""`; Requested LCD first row (`TEXT:ROW1`) = `""`; Requested LCD second row (`TEXT:ROW2`) = `""`. Explicitly clear both rows. |
| 4 | STOP and disable outputs (`STOP`) → `1` | After approximately 0.5 s: Output permission ACK (`ENABLED`) = `0`; STOP:ACK (`STOP:ACK`) = `1`. The example sends STOP; confirm outputs are disabled before saving the run. |


### Named controls for your next attempt

| Control | Accepted range/options | Unit | Meaning |
| --- | --- | --- | --- |
| Unused fixture (this model) (`SIM:INPUT`) | 0 … 255 | unused | This case does not consume SIM:INPUT. Use the named commands or time-based channels below; changing this number has no device-specific effect. |
| LCD first row (`TEXT:ROW1`) | 0 … 16 | ASCII |  |
| LCD second row (`TEXT:ROW2`) | 0 … 16 | ASCII |  |
| Clear display (`CLEAR`) | 0 … 1 |  |  |
| Scroll period reference (stored only) (`SCROLL:PERIOD`) | 0.05 … 10 | s | The model accepts the setting; it does not animate LCD scrolling. |
| Sample interval (`SAMPLE:PERIOD`) | 0.05 … 10 | s | The examples assume 0.2 s sampling; a sample occurs no more often than this interval. |
| Acquisition request (`ACQ:ENABLE`) | Pause (`0`); Acquire (`1`) |  |  |
| Synthetic sample fault (`SIM:FAULT`) | Normal (`normal`); Freeze (`freeze`); Malformed (`malformed`); Disconnect (`disconnect`) |  | Freeze holds samples and eventually ages STALE; malformed invalidates; disconnect also stops outputs. Restoring normal does not re-enable outputs. |
| Enable outputs explicitly (`ENABLE`) | 0 … 1 |  |  |
| STOP and disable outputs (`STOP`) | 0 … 1 |  |  |

### What the numbers mean

| Readback | Unit | Model/equation | Interpretation | Evidence kind |
| --- | --- | --- | --- | --- |
| Requested LCD first row (`TEXT:ROW1`) |  | Latest prepared ASCII row <=16 characters | Requested text; TEXT:ACK is the driver acknowledgement. | accepted_configuration |
| Requested LCD second row (`TEXT:ROW2`) |  | Latest prepared ASCII row <=16 characters | Requested text; TEXT:ACK is the driver acknowledgement. | accepted_configuration |
| Accepted LCD text (`TEXT:ACK`) |  | ROW1 + '\|' + ROW2; CLEAR→empty | Simulated driver text acknowledgement, not a photograph of the LCD. | accepted_command |
| Output permission ACK (`ENABLED`) |  | Explicit ENABLE → 1; STOP → 0 | Accepted simulator permission, not observed electrical energization. | accepted_command |
| Sample quality (`QUALITY`) |  | normal → GOOD; freeze with age > stale limit → STALE; malformed → INVALID; disconnect → DISCONNECTED | Synthetic freshness and fault status; does not certify hardware. | synthetic_sample |

### If the expected result does not appear

Check connected/fresh data first. Confirm **Load example** was followed by **Apply example**, and enable outputs only when required. Read the displayed failure; a requested value is different from an ACK. After STOP or restart, output enable must be requested again. Save any failure evidence before changing the experiment. Do not reuse a PASS from another case or run.

The checks above are expected behavior of authored synthetic models. An ACK is a simulated driver acknowledgement; it is not independent physical measurement. This page supplies no verified physical wiring, pin allocation, module identity or WAGO register map. Those require separate verification before connecting actual equipment.

[Return to the learning route](<../../site/more-examples_en.html>) · [Earlier full case reference](<../../site/lesson-29_en.html>) · [Editable route source](<../../docs/content/MORE_EXAMPLES_EN.md>)

B5 · I2C LCD backpack

### Learning goal

Show row/column limits, character encoding and physical observation field.

### Principle and worked example

An LCD1602 accepts two rows with a limited character repertoire through an I2C backpack. Validate row length and encoding before updating. A transport acknowledgement does not prove the visible display matches the text; address, contrast, backlight supply and controller mapping require inspection.

### Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified I2C LCD1602 module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

### Source and inspection

Source reference: `29.I2C LCD1602液晶显示实验.ipynb`. Original source SHA256:

`953d14dda6118bcccc32b329918301a1dae40e0d8cbc3342a9f85223066eba02`

LCD1602 helper SMBus1, address0x27, backlight1,16-character rows, source scroll0.8s.

- No additional defect established in this static pass; this is not a correctness certificate.

### Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | Not explicitly recorded |
| I2C addresses observed in source | 0x27 |
| ADC channels observed in source | Not explicitly recorded |

Verify backpack chip/address/voltage, pull-up rail, LCD contrast and character ROM; do not assume Chinese glyph support.

### PV reference 

SIM: `TRAIN:SIM:KIT:29:`  HW: `TRAIN:HW:KIT:29:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `TEXT:ROW1` | string | rw |  | configured parameter ASCII ≤39 chars; row ≤16 |
| `TEXT:ROW2` | string | rw |  | configured parameter ASCII ≤39 chars; row ≤16 |
| `CLEAR` | enum | wo |  | command 0 .. 1 |
| `TEXT:ACK` | string | ro |  | driver ack |
| `SCROLL:PERIOD` | float | rw | s | configured parameter 0.05 .. 10 |

### Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 29. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

### Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Write both rows, clear and scroll deterministic text with defined padding. |
| invalid | Overlength/non-supported characters, NACK and bus recovery; define reject/truncate policy. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Use the explicit proposed PV validation bounds; approve physical limits from the exact module before enabling its hardware backend. |
| stop | STOP requests the lesson-specific inactive state; verify acknowledgement deadline in simulation and later observe the physical state. Reconnect/restart requires explicit re-enable. |

### Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Operator observes text/backlight and clear; I2C ACK is not proof of visible characters.

### Editable physical connection record — draft

The rows below transcribe source observations only. No wire is approved by this table. Complete the destination terminal, physical-pin number, direction, voltage domain, supply/ground, driver stage, bus ownership, reference drawing and reviewer before physical use. Power and ground are deliberately not inferred.

| Observed source | Exact destination | Numbering | Direction / voltage | Verification evidence |
| --- | --- | --- | --- | --- |
| I2C 0x27 | UNVERIFIED — record exact equipment | Source address only | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |

### Source and update record

Manual ID: `kit-29`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 38. Kit case 30: BMP280 pressure/temperature {#manual-kit-30}

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

Compare pressure altitude reference settings

### Do one complete experiment

1. Open **Start_Kit_Examples.command** in this release. Select **case 30** in the lesson selector and click **Start simulation**. Wait for connected, fresh **SIM** data.
2. Choose a named example in the example selector. Click **Load example**: this fills the named controls and sends no device request.
3. If this page says the example requires output enable, click **Enable outputs**. Loading an example never enables outputs.
4. Click **Apply example** once. It sends the listed bounded sequence, waits for its observations and displays **PASS** or **FAIL** against model criteria. Watch the values while it runs; the panel may round them, while the automatic checks use the precise tolerances below. If the sequence lists STOP, it sends STOP automatically before finishing. Alternatively, edit one named field and click its adjacent **Apply**; those individual changes are your own experiment.
5. Click **Save selected lesson**, then **Open saved result**. The desktop displays the exact folder path under `outputs/example-30-YYYYMMDD-HHMMSS-microseconds/`. In `report.html`, find this case, its saved readbacks and quality. Cards show the final value and **Recorded range**; after a sequence ends with STOP, a final output ACK can be zero. Use the **Scalar CSV** link (`scalars.csv`) to locate the earlier step values, and `commands.jsonl` in the saved folder for requests. Record the folder path with your notes. A failed save is not a saved result.
6. Click **STOP** and wait for disabled outputs/stop acknowledgement where present; then click **Stop simulation**. Open the saved result again. Opening the HTML report sends no device requests.

The website is a reading guide. Its links do not start the desktop or send controls. Only the localhost simulator is used; no board or wire is required.

### Exact examples and observations


**Output enable: not required by this example.**

#### Compare pressure altitude reference settings

| Step | Requests sent by Apply example | Expected software observation |
| --- | --- | --- |
| 1 | Sea-level reference pressure (`SEA_LEVEL_PRESSURE`) → `1013.25`; Synthetic temperature (`SIM:INPUT`) → `25` | After approximately 0.5 s: Synthetic station pressure (`PRESSURE`) ≥ `995`; Synthetic station pressure (`PRESSURE`) ≤ `1005`; Calculated pressure altitude (`ALTITUDE:DERIVED`) ≥ `0`. Use 1013.25 hPa reference; pressure remains a 1000±5 hPa time function. |
| 2 | Sea-level reference pressure (`SEA_LEVEL_PRESSURE`) → `1000` | After approximately 0.5 s: Calculated pressure altitude (`ALTITUDE:DERIVED`) ≥ `-45`; Calculated pressure altitude (`ALTITUDE:DERIVED`) ≤ `45`. Use 1000 hPa reference; altitude now stays within roughly±45 m. |
| 3 | Sea-level reference pressure (`SEA_LEVEL_PRESSURE`) → `1013.25` | After approximately 0.5 s: Sample quality (`QUALITY`) = `GOOD`. Restore 1013.25 hPa reference. |


### Named controls for your next attempt

| Control | Accepted range/options | Unit | Meaning |
| --- | --- | --- | --- |
| Synthetic temperature (`SIM:INPUT`) | -40 … 80 | degC | Directly sets TEMP. Other channels keep their own deterministic time functions; it does not set humidity, pressure, acceleration or independent joystick axes. |
| Sea-level reference pressure (`SEA_LEVEL_PRESSURE`) | 800 … 1200 | hPa |  |
| Sample interval (`SAMPLE:PERIOD`) | 0.05 … 10 | s | The examples assume 0.2 s sampling; a sample occurs no more often than this interval. |
| Acquisition request (`ACQ:ENABLE`) | Pause (`0`); Acquire (`1`) |  |  |
| Synthetic sample fault (`SIM:FAULT`) | Normal (`normal`); Freeze (`freeze`); Malformed (`malformed`); Disconnect (`disconnect`) |  | Freeze holds samples and eventually ages STALE; malformed invalidates; disconnect also stops outputs. Restoring normal does not re-enable outputs. |

### What the numbers mean

| Readback | Unit | Model/equation | Interpretation | Evidence kind |
| --- | --- | --- | --- | --- |
| Synthetic temperature (`TEMP`) | degC | Direct fixture in degC; case 17 uses beta divider equation; without fixture 25+5 sin(t/10) | Synthetic sample or model-derived thermistor temperature, not a calibrated probe reading. | synthetic_sample |
| Synthetic station pressure (`PRESSURE`) | hPa | 1000+5sin(t/10) | Time-based pressure sample; temperature fixture does not control it. | synthetic_sample |
| Calculated pressure altitude (`ALTITUDE:DERIVED`) | m | 44330×[1-(PRESSURE/SEA_LEVEL_PRESSURE)^0.1903] | Derived standard-atmosphere teaching estimate, not surveyed height. | synthetic_sample |
| Sample quality (`QUALITY`) |  | normal → GOOD; freeze with age > stale limit → STALE; malformed → INVALID; disconnect → DISCONNECTED | Synthetic freshness and fault status; does not certify hardware. | synthetic_sample |

### If the expected result does not appear

Check connected/fresh data first. Confirm **Load example** was followed by **Apply example**, and enable outputs only when required. Read the displayed failure; a requested value is different from an ACK. After STOP or restart, output enable must be requested again. Save any failure evidence before changing the experiment. Do not reuse a PASS from another case or run.

The checks above are expected behavior of authored synthetic models. An ACK is a simulated driver acknowledgement; it is not independent physical measurement. This page supplies no verified physical wiring, pin allocation, module identity or WAGO register map. Those require separate verification before connecting actual equipment.

[Return to the learning route](<../../site/more-examples_en.html>) · [Earlier full case reference](<../../site/lesson-30_en.html>) · [Editable route source](<../../docs/content/MORE_EXAMPLES_EN.md>)

B5 · I2C BMP280

### Learning goal

Explain hPa conversion, reference atmosphere and altitude assumptions.

### Principle and worked example

BMP280 uses device calibration coefficients to compensate pressure and temperature. A common derived-altitude approximation is h = 44330 × [1 − (p/p0)^0.1903] metres. It assumes a reference atmosphere and p0; weather changes can shift derived altitude without motion. Pressure and derived altitude must remain distinct.

### Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified BMP280 pressure/temperature module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

### Source and inspection

Source reference: `30.BMP280气压传感器实验.ipynb`. Original source SHA256:

`445c62172c316e03faa8b25ef67d6b1b3c7717ee0739be717718189e15983e7e`

board.I2C(),explicit0x76; sea_level_pressure1013.25hPa;2s samples.

- No additional defect established in this static pass; this is not a correctness certificate.

### Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | Not explicitly recorded |
| I2C addresses observed in source | 0x76 |
| ADC channels observed in source | Not explicitly recorded |

Verify BMP280 rather than BME280, address strap, bus voltage and pressure-port condition.

### PV reference 

SIM: `TRAIN:SIM:KIT:30:`  HW: `TRAIN:HW:KIT:30:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `TEMP` | float | ro | degC | sample |
| `PRESSURE` | float | ro | hPa | sample |
| `ALTITUDE:DERIVED` | float | ro | m | sample |
| `SEA_LEVEL_PRESSURE` | float | rw | hPa | configured parameter 800 .. 1200 |

### Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 30. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

### Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Pressure changes with recalculated altitude and configurable reference pressure. |
| invalid | Invalid pressure/reference, NACK and stale samples invalidate derived altitude. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Reject invalid acquisition settings; no actuator limit test for this input-only lesson. |
| stop | Not an actuator lesson; pausing acquisition marks quality PAUSED and preserves the last sample timestamp. |

### Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Compare pressure/temperature with a suitable reference at stable conditions; altitude remains derived.

### Editable physical connection record — draft

The rows below transcribe source observations only. No wire is approved by this table. Complete the destination terminal, physical-pin number, direction, voltage domain, supply/ground, driver stage, bus ownership, reference drawing and reviewer before physical use. Power and ground are deliberately not inferred.

| Observed source | Exact destination | Numbering | Direction / voltage | Verification evidence |
| --- | --- | --- | --- | --- |
| I2C 0x76 | UNVERIFIED — record exact equipment | Source address only | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |

### Source and update record

Manual ID: `kit-30`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 39. Kit case 31: MPU6050 acceleration/gyro {#manual-kit-31}

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

Inspect gravity-like Z and time-based motion channels

### Do one complete experiment

1. Open **Start_Kit_Examples.command** in this release. Select **case 31** in the lesson selector and click **Start simulation**. Wait for connected, fresh **SIM** data.
2. Choose a named example in the example selector. Click **Load example**: this fills the named controls and sends no device request.
3. If this page says the example requires output enable, click **Enable outputs**. Loading an example never enables outputs.
4. Click **Apply example** once. It sends the listed bounded sequence, waits for its observations and displays **PASS** or **FAIL** against model criteria. Watch the values while it runs; the panel may round them, while the automatic checks use the precise tolerances below. If the sequence lists STOP, it sends STOP automatically before finishing. Alternatively, edit one named field and click its adjacent **Apply**; those individual changes are your own experiment.
5. Click **Save selected lesson**, then **Open saved result**. The desktop displays the exact folder path under `outputs/example-31-YYYYMMDD-HHMMSS-microseconds/`. In `report.html`, find this case, its saved readbacks and quality. Cards show the final value and **Recorded range**; after a sequence ends with STOP, a final output ACK can be zero. Use the **Scalar CSV** link (`scalars.csv`) to locate the earlier step values, and `commands.jsonl` in the saved folder for requests. Record the folder path with your notes. A failed save is not a saved result.
6. Click **STOP** and wait for disabled outputs/stop acknowledgement where present; then click **Stop simulation**. Open the saved result again. Opening the HTML report sends no device requests.

The website is a reading guide. Its links do not start the desktop or send controls. Only the localhost simulator is used; no board or wire is required.

### Exact examples and observations


**Output enable: not required by this example.**

#### Inspect gravity-like Z and time-based motion channels

| Step | Requests sent by Apply example | Expected software observation |
| --- | --- | --- |
| 1 | Synthetic temperature (`SIM:INPUT`) → `25` | After approximately 0.5 s: Synthetic temperature (`TEMP`) = `25`; Synthetic Z acceleration (`ACCEL:Z`) ≈ `9.80665` ± 1e-09. Apply 25 C to TEMP; Z acceleration remains 9.80665 m/s². |
| 2 | Synthetic temperature (`SIM:INPUT`) → `35` | After approximately 0.5 s: Synthetic temperature (`TEMP`) = `35`; Synthetic X acceleration (`ACCEL:X`) ≥ `-0.1`; Synthetic X acceleration (`ACCEL:X`) ≤ `0.1`. Apply 35 C; acceleration channels continue independent bounded time functions. |
| 3 | Synthetic temperature (`SIM:INPUT`) → `25` | After approximately 0.5 s: Synthetic temperature (`TEMP`) = `25`. Return to 25 C; these are synthetic channels, not orientation measurement. |


### Named controls for your next attempt

| Control | Accepted range/options | Unit | Meaning |
| --- | --- | --- | --- |
| Synthetic temperature (`SIM:INPUT`) | -40 … 80 | degC | Directly sets TEMP. Other channels keep their own deterministic time functions; it does not set humidity, pressure, acceleration or independent joystick axes. |
| Sample interval (`SAMPLE:PERIOD`) | 0.05 … 10 | s | The examples assume 0.2 s sampling; a sample occurs no more often than this interval. |
| Acquisition request (`ACQ:ENABLE`) | Pause (`0`); Acquire (`1`) |  |  |
| Synthetic sample fault (`SIM:FAULT`) | Normal (`normal`); Freeze (`freeze`); Malformed (`malformed`); Disconnect (`disconnect`) |  | Freeze holds samples and eventually ages STALE; malformed invalidates; disconnect also stops outputs. Restoring normal does not re-enable outputs. |

### What the numbers mean

| Readback | Unit | Model/equation | Interpretation | Evidence kind |
| --- | --- | --- | --- | --- |
| Synthetic X acceleration (`ACCEL:X`) | m/s^2 | 0.1sin(t) | Time function, not motion injected by SIM:INPUT. | synthetic_sample |
| Synthetic Y acceleration (`ACCEL:Y`) | m/s^2 | 0.1sin(t) | Same fixture as X; not independently variable. | synthetic_sample |
| Synthetic Z acceleration (`ACCEL:Z`) | m/s^2 | 9.80665 | Constant gravity-like teaching value, not sensor orientation evidence. | synthetic_sample |
| Synthetic X angular rate (`GYRO:X`) | deg/s | sin(t/2); Y and Z use the same function | Time-based synthetic angular rate. | synthetic_sample |
| Synthetic temperature (`TEMP`) | degC | Direct fixture in degC; case 17 uses beta divider equation; without fixture 25+5 sin(t/10) | Synthetic sample or model-derived thermistor temperature, not a calibrated probe reading. | synthetic_sample |
| Sample quality (`QUALITY`) |  | normal → GOOD; freeze with age > stale limit → STALE; malformed → INVALID; disconnect → DISCONNECTED | Synthetic freshness and fault status; does not certify hardware. | synthetic_sample |

### If the expected result does not appear

Check connected/fresh data first. Confirm **Load example** was followed by **Apply example**, and enable outputs only when required. Read the displayed failure; a requested value is different from an ACK. After STOP or restart, output enable must be requested again. Save any failure evidence before changing the experiment. Do not reuse a PASS from another case or run.

The checks above are expected behavior of authored synthetic models. An ACK is a simulated driver acknowledgement; it is not independent physical measurement. This page supplies no verified physical wiring, pin allocation, module identity or WAGO register map. Those require separate verification before connecting actual equipment.

[Return to the learning route](<../../site/more-examples_en.html>) · [Earlier full case reference](<../../site/lesson-31_en.html>) · [Editable route source](<../../docs/content/MORE_EXAMPLES_EN.md>)

B5 · I2C MPU6050

### Learning goal

Include board-to-world axes, library-unit check, bias and range; do not claim integrated position accuracy.

### Principle and worked example

An MPU6050 reports three acceleration and three angular-rate channels plus temperature. Scale factors depend on selected full-scale settings; accelerometer readings include gravity. A stationary board may show about one g in total, but synthetic values do not calibrate axes, bias or orientation. Its default I2C address can conflict with the RTC lesson.

### Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified MPU6050 acceleration/gyro module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

### Source and inspection

Source reference: `31.MPU6050陀螺仪加速度传感器实验.ipynb`. Original source SHA256:

`8637c6e982312f561b4762a90c43a1bc8ab525561ebb7eaa99cca5cbdc9eea55`

mpu6050(0x68), accel/gyro/temp,0.5s; units delegated to dependency.

- Exact library/version and configured full-scale/units not pinned by notebook.

### Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | Not explicitly recorded |
| I2C addresses observed in source | 0x68 |
| ADC channels observed in source | Not explicitly recorded |

Verify address, axis orientation, full-scale configuration and dependency unit conversion; resolve address0x68 conflict with DS1307 before combined use.

### PV reference 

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

### Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 31. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

### Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Static gravity vectors and controlled angular-rate traces; explicit units. |
| invalid | Axis swap/sign, saturation, missing sample and bus errors. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Reject invalid acquisition settings; no actuator limit test for this input-only lesson. |
| stop | Not an actuator lesson; pausing acquisition marks quality PAUSED and preserves the last sample timestamp. |

### Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Observe gravity response for labelled orientations and controlled rotation direction; calibrate bias separately.

### Editable physical connection record — draft

The rows below transcribe source observations only. No wire is approved by this table. Complete the destination terminal, physical-pin number, direction, voltage domain, supply/ground, driver stage, bus ownership, reference drawing and reviewer before physical use. Power and ground are deliberately not inferred.

| Observed source | Exact destination | Numbering | Direction / voltage | Verification evidence |
| --- | --- | --- | --- | --- |
| I2C 0x68 | UNVERIFIED — record exact equipment | Source address only | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |

### Source and update record

Manual ID: `kit-31`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 40. Kit case 32: DS1307 real-time clock {#manual-kit-32}

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

Prepare a UTC timestamp and apply it explicitly

### Do one complete experiment

1. Open **Start_Kit_Examples.command** in this release. Select **case 32** in the lesson selector and click **Start simulation**. Wait for connected, fresh **SIM** data.
2. Choose a named example in the example selector. Click **Load example**: this fills the named controls and sends no device request.
3. If this page says the example requires output enable, click **Enable outputs**. Loading an example never enables outputs.
4. Click **Apply example** once. It sends the listed bounded sequence, waits for its observations and displays **PASS** or **FAIL** against model criteria. Watch the values while it runs; the panel may round them, while the automatic checks use the precise tolerances below. If the sequence lists STOP, it sends STOP automatically before finishing. Alternatively, edit one named field and click its adjacent **Apply**; those individual changes are your own experiment.
5. Click **Save selected lesson**, then **Open saved result**. The desktop displays the exact folder path under `outputs/example-32-YYYYMMDD-HHMMSS-microseconds/`. In `report.html`, find this case, its saved readbacks and quality. Cards show the final value and **Recorded range**; after a sequence ends with STOP, a final output ACK can be zero. Use the **Scalar CSV** link (`scalars.csv`) to locate the earlier step values, and `commands.jsonl` in the saved folder for requests. Record the folder path with your notes. A failed save is not a saved result.
6. Click **STOP** and wait for disabled outputs/stop acknowledgement where present; then click **Stop simulation**. Open the saved result again. Opening the HTML report sends no device requests.

The website is a reading guide. Its links do not start the desktop or send controls. Only the localhost simulator is used; no board or wire is required.

### Exact examples and observations


**Output enable: required before Apply example.**

#### Prepare a UTC timestamp and apply it explicitly

| Step | Requests sent by Apply example | Expected software observation |
| --- | --- | --- |
| 1 | UTC time to apply (`RTC:SET:UTC`) → `2026-10-23T12:00:00Z` | After approximately 0.5 s: RTC:SET:UTC (`RTC:SET:UTC`) = `2026-10-23T12:00:00Z`. Prepare the UTC text; applying it is a separate command. |
| 2 | Apply prepared UTC time (`RTC:APPLY`) → `1` | After approximately 0.5 s: Acknowledged UTC request (`RTC:SET:ACK`) = `2026-10-23T12:00:00Z`. Apply the prepared time; ACK preserves the requested text while RTC:UTC advances. |
| 3 | STOP and disable outputs (`STOP`) → `1` | After approximately 0.5 s: Output permission ACK (`ENABLED`) = `0`; STOP:ACK (`STOP:ACK`) = `1`. The example sends STOP; confirm outputs are disabled before saving the run. |


### Named controls for your next attempt

| Control | Accepted range/options | Unit | Meaning |
| --- | --- | --- | --- |
| Unused fixture (this model) (`SIM:INPUT`) | 0 … 255 | unused | This case does not consume SIM:INPUT. Use the named commands or time-based channels below; changing this number has no device-specific effect. |
| UTC time to apply (`RTC:SET:UTC`) | 0 … 39 | ASCII | Prepare the time, then explicitly click Apply UTC. UTC offset must be zero; setting text alone does not change the clock. |
| Apply prepared UTC time (`RTC:APPLY`) | 0 … 1 |  |  |
| Sample interval (`SAMPLE:PERIOD`) | 0.05 … 10 | s | The examples assume 0.2 s sampling; a sample occurs no more often than this interval. |
| Acquisition request (`ACQ:ENABLE`) | Pause (`0`); Acquire (`1`) |  |  |
| Synthetic sample fault (`SIM:FAULT`) | Normal (`normal`); Freeze (`freeze`); Malformed (`malformed`); Disconnect (`disconnect`) |  | Freeze holds samples and eventually ages STALE; malformed invalidates; disconnect also stops outputs. Restoring normal does not re-enable outputs. |
| Enable outputs explicitly (`ENABLE`) | 0 … 1 |  |  |
| STOP and disable outputs (`STOP`) | 0 … 1 |  |  |

### What the numbers mean

| Readback | Unit | Model/equation | Interpretation | Evidence kind |
| --- | --- | --- | --- | --- |
| Synthetic running UTC (`RTC:UTC`) |  | model wall time+RTC:OFFSET | Software clock representation, not a battery-backed hardware check. | synthetic_sample |
| Applied software clock offset (`RTC:OFFSET`) | s | parsed requested UTC - apply sample time | Offset accepted by the simulator. | synthetic_sample |
| Acknowledged UTC request (`RTC:SET:ACK`) |  | Accepted RTC:SET:UTC after explicit RTC:APPLY | Acknowledged request text; running UTC advances afterward. | accepted_command |
| Output permission ACK (`ENABLED`) |  | Explicit ENABLE → 1; STOP → 0 | Accepted simulator permission, not observed electrical energization. | accepted_command |
| Sample quality (`QUALITY`) |  | normal → GOOD; freeze with age > stale limit → STALE; malformed → INVALID; disconnect → DISCONNECTED | Synthetic freshness and fault status; does not certify hardware. | synthetic_sample |

### If the expected result does not appear

Check connected/fresh data first. Confirm **Load example** was followed by **Apply example**, and enable outputs only when required. Read the displayed failure; a requested value is different from an ACK. After STOP or restart, output enable must be requested again. Save any failure evidence before changing the experiment. Do not reuse a PASS from another case or run.

The checks above are expected behavior of authored synthetic models. An ACK is a simulated driver acknowledgement; it is not independent physical measurement. This page supplies no verified physical wiring, pin allocation, module identity or WAGO register map. Those require separate verification before connecting actual equipment.

[Return to the learning route](<../../site/more-examples_en.html>) · [Earlier full case reference](<../../site/lesson-32_en.html>) · [Editable route source](<../../docs/content/MORE_EXAMPLES_EN.md>)

B5 · I2C DS1307

### Learning goal

Explain UTC/local display, explicit write operation, readback and backup behavior.

### Principle and worked example

A real-time clock retains time using a backup supply. Separate reading time from setting time: RTC:SET:UTC stages a value and RTC:APPLY explicitly applies it. Importing code or reopening a configuration must not set the clock. The 0x68 default address requires a bus allocation if MPU6050 is also present.

### Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified DS1307 real-time clock module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

### Source and inspection

Source reference: `32.DS1307实时时钟模块实验.ipynb`. Original source SHA256:

`91d4d9d15f2145ff45eaf89b2a74e5c5a89a320febae4adc52a3416c82ce56de`

SDL_DS1307 bus1 address0x68; write_now() runs at top level; reads every10s.

- Import unconditionally writes the RTC; mixes local-time write/display and utcnow bookkeeping; private helper methods used.

### Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | Not explicitly recorded |
| I2C addresses observed in source | 0x68 |
| ADC channels observed in source | Not explicitly recorded |

Verify backup cell/module, pull-up voltage and timezone convention; resolve MPU6050 address0x68 conflict.

### PV reference 

SIM: `TRAIN:SIM:KIT:32:`  HW: `TRAIN:HW:KIT:32:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `RTC:UTC` | string | ro |  | sample |
| `RTC:OFFSET` | float | ro | s | sample |
| `RTC:SET:UTC` | string | rw |  | requested value ASCII ≤39 chars |
| `RTC:APPLY` | enum | wo |  | command 0 .. 1 |
| `RTC:SET:ACK` | string | ro |  | driver ack |

### Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 32. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

### Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Read without writing; explicitly stage/apply a UTC set and verify readback. |
| invalid | Invalid calendar/BCD, clock halt, battery-loss model and timezone offset errors; restart must not set clock. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Use the explicit proposed PV validation bounds; approve physical limits from the exact module before enabling its hardware backend. |
| stop | STOP requests the lesson-specific inactive state; verify acknowledgement deadline in simulation and later observe the physical state. Reconnect/restart requires explicit re-enable. |

### Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Record reference time, rollover, explicit set, drift interval and power-cycle retention.

### Editable physical connection record — draft

The rows below transcribe source observations only. No wire is approved by this table. Complete the destination terminal, physical-pin number, direction, voltage domain, supply/ground, driver stage, bus ownership, reference drawing and reviewer before physical use. Power and ground are deliberately not inferred.

| Observed source | Exact destination | Numbering | Direction / voltage | Verification evidence |
| --- | --- | --- | --- | --- |
| I2C 0x68 | UNVERIFIED — record exact equipment | Source address only | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |

### Source and update record

Manual ID: `kit-32`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 41. Kit case 33: Line-tracking switch {#manual-kit-33}

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

Cross and leave the virtual line

### Do one complete experiment

1. Open **Start_Kit_Examples.command** in this release. Select **case 33** in the lesson selector and click **Start simulation**. Wait for connected, fresh **SIM** data.
2. Choose a named example in the example selector. Click **Load example**: this fills the named controls and sends no device request.
3. If this page says the example requires output enable, click **Enable outputs**. Loading an example never enables outputs.
4. Click **Apply example** once. It sends the listed bounded sequence, waits for its observations and displays **PASS** or **FAIL** against model criteria. Watch the values while it runs; the panel may round them, while the automatic checks use the precise tolerances below. If the sequence lists STOP, it sends STOP automatically before finishing. Alternatively, edit one named field and click its adjacent **Apply**; those individual changes are your own experiment.
5. Click **Save selected lesson**, then **Open saved result**. The desktop displays the exact folder path under `outputs/example-33-YYYYMMDD-HHMMSS-microseconds/`. In `report.html`, find this case, its saved readbacks and quality. Cards show the final value and **Recorded range**; after a sequence ends with STOP, a final output ACK can be zero. Use the **Scalar CSV** link (`scalars.csv`) to locate the earlier step values, and `commands.jsonl` in the saved folder for requests. Record the folder path with your notes. A failed save is not a saved result.
6. Click **STOP** and wait for disabled outputs/stop acknowledgement where present; then click **Stop simulation**. Open the saved result again. Opening the HTML report sends no device requests.

The website is a reading guide. Its links do not start the desktop or send controls. Only the localhost simulator is used; no board or wire is required.

### Exact examples and observations


**Output enable: not required by this example.**

#### Cross and leave the virtual line

| Step | Requests sent by Apply example | Expected software observation |
| --- | --- | --- |
| 1 | Line-switch level (`SIM:INPUT`) → `0` | After approximately 0.5 s: Line active (`LINE:STATE`) = `0`. Apply inactive 0 and wait for a sampled release. |
| 2 | Line-switch level (`SIM:INPUT`) → `1` | After approximately 0.5 s: Line active (`LINE:STATE`) = `1`. Apply active 1 and hold until a sampled active state is visible. |
| 3 | Line-switch level (`SIM:INPUT`) → `0` | After approximately 0.5 s: Line active (`LINE:STATE`) = `0`. Release to 0; save the complete inactive→active→inactive trace. |


### Named controls for your next attempt

| Control | Accepted range/options | Unit | Meaning |
| --- | --- | --- | --- |
| Line-switch level (`SIM:INPUT`) | Off / inactive (`0`); On / active (`1`) |  | Forced synthetic level: 0 inactive, 1 active. Polarity is a teaching convention, not verified wiring. |
| Minimum accepted edge spacing (`DEBOUNCE`) | 0 … 2 | s | The model rejects transitions closer than this interval; it does not simulate contact waveforms. |
| Sample interval (`SAMPLE:PERIOD`) | 0.05 … 10 | s | The examples assume 0.2 s sampling; a sample occurs no more often than this interval. |
| Acquisition request (`ACQ:ENABLE`) | Pause (`0`); Acquire (`1`) |  |  |
| Synthetic sample fault (`SIM:FAULT`) | Normal (`normal`); Freeze (`freeze`); Malformed (`malformed`); Disconnect (`disconnect`) |  | Freeze holds samples and eventually ages STALE; malformed invalidates; disconnect also stops outputs. Restoring normal does not re-enable outputs. |

### What the numbers mean

| Readback | Unit | Model/equation | Interpretation | Evidence kind |
| --- | --- | --- | --- | --- |
| Line active (`LINE:STATE`) |  | Forced fixture>0→1; fixture=0→0; debounce where available; PIR suppressed during warmup | Synthetic level with teaching polarity, not independently observed sensor feedback. | synthetic_sample |
| Line raw level (`RAW:STATE`) |  | Forced fixture>0→1; fixture=0→0; debounce where available; PIR suppressed during warmup | Synthetic level with teaching polarity, not independently observed sensor feedback. | synthetic_sample |
| Sample quality (`QUALITY`) |  | normal → GOOD; freeze with age > stale limit → STALE; malformed → INVALID; disconnect → DISCONNECTED | Synthetic freshness and fault status; does not certify hardware. | synthetic_sample |
| Successful sample count (`HEARTBEAT`) | count | +1 per successful sample | Advances only when acquisition is active and fault is normal. | synthetic_sample |

### If the expected result does not appear

Check connected/fresh data first. Confirm **Load example** was followed by **Apply example**, and enable outputs only when required. Read the displayed failure; a requested value is different from an ACK. After STOP or restart, output enable must be requested again. Save any failure evidence before changing the experiment. Do not reuse a PASS from another case or run.

The checks above are expected behavior of authored synthetic models. An ACK is a simulated driver acknowledgement; it is not independent physical measurement. This page supplies no verified physical wiring, pin allocation, module identity or WAGO register map. Those require separate verification before connecting actual equipment.

[Return to the learning route](<../../site/more-examples_en.html>) · [Earlier full case reference](<../../site/lesson-33_en.html>) · [Editable route source](<../../docs/content/MORE_EXAMPLES_EN.md>)

B4 · GPIO digital input

### Learning goal

Explain reflectance, polarity and threshold rather than absolute colour detection.

### Principle and worked example

A line tracker converts surface reflectance into a thresholded state. Keep raw polarity and logical line state explicit. The threshold changes with surface, sensor height and ambient light; a single binary detector does not establish lateral position or a complete navigation system.

### Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified Line-tracking switch module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

### Source and inspection

Source reference: `33.循迹传感器实验.ipynb`. Original source SHA256:

`4801a189a1999ba925fb3fa8ef301475073dc1b5948d8c9c745dca16a9a6a0b9`

Button17 pull_up=True,0.2s; code labels active white and inactive black.

- No additional defect established in this static pass; this is not a correctness certificate.

### Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | 17 |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | Not explicitly recorded |

Verify black/white mapping at actual height and illumination; no universal colour polarity.

### PV reference 

SIM: `TRAIN:SIM:KIT:33:`  HW: `TRAIN:HW:KIT:33:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `LINE:STATE` | enum | ro |  | sample |
| `RAW:STATE` | enum | ro |  | sample |
| `DEBOUNCE` | float | rw | s | configured parameter 0 .. 2 |

### Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 33. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

### Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Known white/black transitions with explicit polarity configuration. |
| invalid | Chatter, unknown reflectance and reversed polarity. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Reject invalid acquisition settings; no actuator limit test for this input-only lesson. |
| stop | Not an actuator lesson; pausing acquisition marks quality PAUSED and preserves the last sample timestamp. |

### Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Observe actual black/white surfaces and capture threshold/height settings.

### Editable physical connection record — draft

The rows below transcribe source observations only. No wire is approved by this table. Complete the destination terminal, physical-pin number, direction, voltage domain, supply/ground, driver stage, bus ownership, reference drawing and reviewer before physical use. Power and ground are deliberately not inferred.

| Observed source | Exact destination | Numbering | Direction / voltage | Verification evidence |
| --- | --- | --- | --- | --- |
| BCM 17 | UNVERIFIED — record exact equipment | BCM; physical pin unverified | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |

### Source and update record

Manual ID: `kit-33`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 42. Kit case 34: UART RFID reader {#manual-kit-34}

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

Read the fixed valid frame and disable the reader

### Do one complete experiment

1. Open **Start_Kit_Examples.command** in this release. Select **case 34** in the lesson selector and click **Start simulation**. Wait for connected, fresh **SIM** data.
2. Choose a named example in the example selector. Click **Load example**: this fills the named controls and sends no device request.
3. If this page says the example requires output enable, click **Enable outputs**. Loading an example never enables outputs.
4. Click **Apply example** once. It sends the listed bounded sequence, waits for its observations and displays **PASS** or **FAIL** against model criteria. Watch the values while it runs; the panel may round them, while the automatic checks use the precise tolerances below. If the sequence lists STOP, it sends STOP automatically before finishing. Alternatively, edit one named field and click its adjacent **Apply**; those individual changes are your own experiment.
5. Click **Save selected lesson**, then **Open saved result**. The desktop displays the exact folder path under `outputs/example-34-YYYYMMDD-HHMMSS-microseconds/`. In `report.html`, find this case, its saved readbacks and quality. Cards show the final value and **Recorded range**; after a sequence ends with STOP, a final output ACK can be zero. Use the **Scalar CSV** link (`scalars.csv`) to locate the earlier step values, and `commands.jsonl` in the saved folder for requests. Record the folder path with your notes. A failed save is not a saved result.
6. Click **STOP** and wait for disabled outputs/stop acknowledgement where present; then click **Stop simulation**. Open the saved result again. Opening the HTML report sends no device requests.

The website is a reading guide. Its links do not start the desktop or send controls. Only the localhost simulator is used; no board or wire is required.

### Exact examples and observations


**Output enable: required before Apply example.**

#### Read the fixed valid frame and disable the reader

| Step | Requests sent by Apply example | Expected software observation |
| --- | --- | --- |
| 1 | RFID reader command (`READER:ENABLE`) → `1` | After approximately 0.5 s: Reader enabled ACK (`READER:ENABLE:ACK`) = `1`; Synthetic RFID frame flag (`FRAME:VALID`) = `1`; Fixed synthetic card identifier (`CARD:ID`) = `0123456789`; RFID successful sample count (`READ:COUNT`) ≥ `1`. Explicitly enable the reader after global output permission; inspect fixed card 0123456789. |
| 2 | RFID reader command (`READER:ENABLE`) → `0` | After approximately 0.5 s: Reader enabled ACK (`READER:ENABLE:ACK`) = `0`. Disable the reader; the last frame/card may remain displayed as historical values. |
| 3 | STOP and disable outputs (`STOP`) → `1` | After approximately 0.5 s: Output permission ACK (`ENABLED`) = `0`; STOP:ACK (`STOP:ACK`) = `1`. The example sends STOP; confirm outputs are disabled before saving the run. |


### Named controls for your next attempt

| Control | Accepted range/options | Unit | Meaning |
| --- | --- | --- | --- |
| Unused fixture (this model) (`SIM:INPUT`) | 0 … 255 | unused | This case does not consume SIM:INPUT. Use the named commands or time-based channels below; changing this number has no device-specific effect. |
| RFID reader command (`READER:ENABLE`) | Disable reader (`0`); Enable reader (`1`) |  | Requires global ENABLE first. Model repeats one fixed valid card every successful sample; READ:COUNT counts samples, not unique cards. |
| Sample interval (`SAMPLE:PERIOD`) | 0.05 … 10 | s | The examples assume 0.2 s sampling; a sample occurs no more often than this interval. |
| Acquisition request (`ACQ:ENABLE`) | Pause (`0`); Acquire (`1`) |  |  |
| Synthetic sample fault (`SIM:FAULT`) | Normal (`normal`); Freeze (`freeze`); Malformed (`malformed`); Disconnect (`disconnect`) |  | Freeze holds samples and eventually ages STALE; malformed invalidates; disconnect also stops outputs. Restoring normal does not re-enable outputs. |
| Enable outputs explicitly (`ENABLE`) | 0 … 1 |  |  |
| STOP and disable outputs (`STOP`) | 0 … 1 |  |  |

### What the numbers mean

| Readback | Unit | Model/equation | Interpretation | Evidence kind |
| --- | --- | --- | --- | --- |
| Fixed synthetic card identifier (`CARD:ID`) |  | 0123456789 while reader is acknowledged enabled | Parsed fixed test frame; not an observed card or user-programmable fixture. | synthetic_sample |
| Synthetic RFID frame flag (`FRAME:VALID`) |  | Fixed valid frame→1 | Last frame flag may remain 1 after reader disable; check READER:ENABLE:ACK and QUALITY. | synthetic_sample |
| RFID successful sample count (`READ:COUNT`) | count | +1 per sample with reader enabled | Counts repeated fixed-frame samples, not distinct card presentations. | synthetic_sample |
| Reader enabled ACK (`READER:ENABLE:ACK`) |  | Explicit reader enable→1; reader disable/STOP→0 | Simulated reader permission, separate from global ENABLED. | accepted_command |
| Output permission ACK (`ENABLED`) |  | Explicit ENABLE → 1; STOP → 0 | Accepted simulator permission, not observed electrical energization. | accepted_command |
| Sample quality (`QUALITY`) |  | normal → GOOD; freeze with age > stale limit → STALE; malformed → INVALID; disconnect → DISCONNECTED | Synthetic freshness and fault status; does not certify hardware. | synthetic_sample |

### If the expected result does not appear

Check connected/fresh data first. Confirm **Load example** was followed by **Apply example**, and enable outputs only when required. Read the displayed failure; a requested value is different from an ACK. After STOP or restart, output enable must be requested again. Save any failure evidence before changing the experiment. Do not reuse a PASS from another case or run.

The checks above are expected behavior of authored synthetic models. An ACK is a simulated driver acknowledgement; it is not independent physical measurement. This page supplies no verified physical wiring, pin allocation, module identity or WAGO register map. Those require separate verification before connecting actual equipment.

[Return to the learning route](<../../site/more-examples_en.html>) · [Earlier full case reference](<../../site/lesson-34_en.html>) · [Editable route source](<../../docs/content/MORE_EXAMPLES_EN.md>)

B6 · UART 2400 8N1 + GPIO enable

### Learning goal

Show RX/TX signal direction, enable polarity, framing and identity privacy handling.

### Principle and worked example

The supplied RFID example uses UART 2400 baud, eight data bits, no parity and one stop bit, with a 12-byte frame. Serial reads can split or combine frames; a bounded parser must resynchronize and validate before incrementing a read count. Card identifiers are data, not authentication evidence.

### Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified UART RFID reader module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

### Source and inspection

Source reference: `34.RFID 射频卡模块实验.ipynb`. Original source SHA256:

`10c7e6167bf9c7562f1b0561beb6a4ed22bf3ee4a59fb0e0547a4ed9e8d4768e`

/dev/ttyAMA0,2400baud8N1,timeout1s; ENABLE17 active low;12-byte frame LF +10 chars+CR.

- except Exception does not bind e but prints e; no reliable finally cleanup; short serial reads assumed complete.

### Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | 17 |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | Not explicitly recorded |

Verify actual reader model/protocol and TTL versus RS232 levels; confirm Pi4 UART mapping and console ownership, not Pi5 comment alone.

### PV reference 

SIM: `TRAIN:SIM:KIT:34:`  HW: `TRAIN:HW:KIT:34:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `CARD:ID` | string | ro |  | sample |
| `FRAME:VALID` | enum | ro |  | sample |
| `READ:COUNT` | integer | ro | count | sample |
| `READER:ENABLE` | enum | wo |  | command 0 .. 1 |
| `READER:ENABLE:ACK` | enum | ro |  | driver ack |

### Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 34. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

### Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Stream valid card frames across arbitrary byte boundaries and handle repeat policy. |
| invalid | Partial/concatenated/non-ASCII/incorrect delimiters and serial timeout must not accept false IDs. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Use the explicit proposed PV validation bounds; approve physical limits from the exact module before enabling its hardware backend. |
| stop | STOP requests the lesson-specific inactive state; verify acknowledgement deadline in simulation and later observe the physical state. Reconnect/restart requires explicit re-enable. |

### Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Read known purchased tags, record IDs/protocol, test disable and physical serial disconnect/reconnect.

### Editable physical connection record — draft

The rows below transcribe source observations only. No wire is approved by this table. Complete the destination terminal, physical-pin number, direction, voltage domain, supply/ground, driver stage, bus ownership, reference drawing and reviewer before physical use. Power and ground are deliberately not inferred.

| Observed source | Exact destination | Numbering | Direction / voltage | Verification evidence |
| --- | --- | --- | --- | --- |
| BCM 17 | UNVERIFIED — record exact equipment | BCM; physical pin unverified | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |

### Source and update record

Manual ID: `kit-34`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 43. Kit case 35: DC motor / fan {#manual-kit-35}

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

Ramp the accepted fan command forward and reverse

### Do one complete experiment

1. Open **Start_Kit_Examples.command** in this release. Select **case 35** in the lesson selector and click **Start simulation**. Wait for connected, fresh **SIM** data.
2. Choose a named example in the example selector. Click **Load example**: this fills the named controls and sends no device request.
3. If this page says the example requires output enable, click **Enable outputs**. Loading an example never enables outputs.
4. Click **Apply example** once. It sends the listed bounded sequence, waits for its observations and displays **PASS** or **FAIL** against model criteria. Watch the values while it runs; the panel may round them, while the automatic checks use the precise tolerances below. If the sequence lists STOP, it sends STOP automatically before finishing. Alternatively, edit one named field and click its adjacent **Apply**; those individual changes are your own experiment.
5. Click **Save selected lesson**, then **Open saved result**. The desktop displays the exact folder path under `outputs/example-35-YYYYMMDD-HHMMSS-microseconds/`. In `report.html`, find this case, its saved readbacks and quality. Cards show the final value and **Recorded range**; after a sequence ends with STOP, a final output ACK can be zero. Use the **Scalar CSV** link (`scalars.csv`) to locate the earlier step values, and `commands.jsonl` in the saved folder for requests. Record the folder path with your notes. A failed save is not a saved result.
6. Click **STOP** and wait for disabled outputs/stop acknowledgement where present; then click **Stop simulation**. Open the saved result again. Opening the HTML report sends no device requests.

The website is a reading guide. Its links do not start the desktop or send controls. Only the localhost simulator is used; no board or wire is required.

### Exact examples and observations


**Output enable: required before Apply example.**

#### Ramp the accepted fan command forward and reverse

| Step | Requests sent by Apply example | Expected software observation |
| --- | --- | --- |
| 1 | Time for a 100-point speed change (`RAMP:TIME`) → `1`; Fan speed request (`SPEED:SET`) → `50` | After approximately 1 s: Synthetic fan speed command ACK (`SPEED:ACK`) ≈ `50` ± 0.1; Model direction code (`DIRECTION`) = `1`. Set a one-second 100-point ramp and request +50%. |
| 2 | Fan speed request (`SPEED:SET`) → `-50` | After approximately 1.5 s: Synthetic fan speed command ACK (`SPEED:ACK`) ≈ `-50` ± 0.1; Model direction code (`DIRECTION`) = `0`. Request -50%; allow time to traverse 100 percentage points. |
| 3 | Fan speed request (`SPEED:SET`) → `0` | After approximately 1 s: Synthetic fan speed command ACK (`SPEED:ACK`) ≈ `0` ± 0.1. Request 0 and wait for the accepted command to settle. |
| 4 | STOP and disable outputs (`STOP`) → `1` | After approximately 0.5 s: Output permission ACK (`ENABLED`) = `0`; STOP:ACK (`STOP:ACK`) = `1`. The example sends STOP; confirm outputs are disabled before saving the run. |


### Named controls for your next attempt

| Control | Accepted range/options | Unit | Meaning |
| --- | --- | --- | --- |
| Unused fixture (this model) (`SIM:INPUT`) | 0 … 255 | unused | This case does not consume SIM:INPUT. Use the named commands or time-based channels below; changing this number has no device-specific effect. |
| Fan speed request (`SPEED:SET`) | -100 … 100 | % | Signed model command; negative reverses direction. SPEED:ACK is a ramped command, not a tachometer. |
| Time for a 100-point speed change (`RAMP:TIME`) | 0.05 … 60 | s | Model slew limit is 100/RAMP:TIME percentage points/s, independent of requested magnitude. |
| Sample interval (`SAMPLE:PERIOD`) | 0.05 … 10 | s | The examples assume 0.2 s sampling; a sample occurs no more often than this interval. |
| Acquisition request (`ACQ:ENABLE`) | Pause (`0`); Acquire (`1`) |  |  |
| Synthetic sample fault (`SIM:FAULT`) | Normal (`normal`); Freeze (`freeze`); Malformed (`malformed`); Disconnect (`disconnect`) |  | Freeze holds samples and eventually ages STALE; malformed invalidates; disconnect also stops outputs. Restoring normal does not re-enable outputs. |
| Enable outputs explicitly (`ENABLE`) | 0 … 1 |  |  |
| STOP and disable outputs (`STOP`) | 0 … 1 |  |  |

### What the numbers mean

| Readback | Unit | Model/equation | Interpretation | Evidence kind |
| --- | --- | --- | --- | --- |
| Synthetic fan speed command ACK (`SPEED:ACK`) | % | Approaches target at <=100/RAMP:TIME percentage points/s | Ramped accepted command; no tachometer or physical speed measurement. | accepted_command |
| Model direction code (`DIRECTION`) |  | Joystick: centre=0/high=1/low=2; encoder: input>=0→1; fan: ACK>=0→1 | Case-specific synthetic state; zero-speed fan and held encoder report 1. | accepted_command |
| Output permission ACK (`ENABLED`) |  | Explicit ENABLE → 1; STOP → 0 | Accepted simulator permission, not observed electrical energization. | accepted_command |
| Sample quality (`QUALITY`) |  | normal → GOOD; freeze with age > stale limit → STALE; malformed → INVALID; disconnect → DISCONNECTED | Synthetic freshness and fault status; does not certify hardware. | synthetic_sample |

### If the expected result does not appear

Check connected/fresh data first. Confirm **Load example** was followed by **Apply example**, and enable outputs only when required. Read the displayed failure; a requested value is different from an ACK. After STOP or restart, output enable must be requested again. Save any failure evidence before changing the experiment. Do not reuse a PASS from another case or run.

The checks above are expected behavior of authored synthetic models. An ACK is a simulated driver acknowledgement; it is not independent physical measurement. This page supplies no verified physical wiring, pin allocation, module identity or WAGO register map. Those require separate verification before connecting actual equipment.

[Return to the learning route](<../../site/more-examples_en.html>) · [Earlier full case reference](<../../site/lesson-35_en.html>) · [Editable route source](<../../docs/content/MORE_EXAMPLES_EN.md>)

B7 · GPIO motor-driver inputs

### Learning goal

Show power/logic separation, reversal interlock, output ramp and absent speed measurement.

### Principle and worked example

A DC motor or fan needs a rated driver and separate power budget where required. Duty request and a direction command are not measured shaft speed. Use a finite ramp and explicit stop; inspect driver truth table, coast/brake behavior and inductive protection before physical operation.

### Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified DC motor / fan module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

### Source and inspection

Source reference: `35.直流电机风扇模块实验.ipynb`. Original source SHA256:

`6bcdb927ff698a45f8435856886a69e1a15c218ff4421ef080e4e40201497dd7`

Motor forward17/backward18/enable19; forward/STOP/reverse/STOP each5s.

- No additional defect established in this static pass; this is not a correctness certificate.

### Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | 17, 18, 19 |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | Not explicitly recorded |

Verify driver topology, motor/supply rating, common ground, protection, enable polarity and reversal behavior; GPIO cannot drive the motor directly.

### PV reference 

SIM: `TRAIN:SIM:KIT:35:`  HW: `TRAIN:HW:KIT:35:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `SPEED:SET` | float | rw | % | requested value -100 .. 100 |
| `SPEED:ACK` | float | ro | % | driver ack |
| `DIRECTION` | enum | ro |  | driver ack |
| `RAMP:TIME` | float | rw | s | configured parameter 0.05 .. 60 |

### Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 35. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

### Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Bounded ramp, stop and reversal with explicit dead time. |
| invalid | Reject speed beyond bounds, conflicting direction and re-enable on reconnect; stalled-rotor model is explicit. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Use the explicit proposed PV validation bounds; approve physical limits from the exact module before enabling its hardware backend. |
| stop | STOP requests the lesson-specific inactive state; verify acknowledgement deadline in simulation and later observe the physical state. Reconnect/restart requires explicit re-enable. |

### Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Observe rotation direction and stop; measure supply/current as approved; RPM requires added tachometer rather than command echo.

### Editable physical connection record — draft

The rows below transcribe source observations only. No wire is approved by this table. Complete the destination terminal, physical-pin number, direction, voltage domain, supply/ground, driver stage, bus ownership, reference drawing and reviewer before physical use. Power and ground are deliberately not inferred.

| Observed source | Exact destination | Numbering | Direction / voltage | Verification evidence |
| --- | --- | --- | --- | --- |
| BCM 17 | UNVERIFIED — record exact equipment | BCM; physical pin unverified | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |
| BCM 18 | UNVERIFIED — record exact equipment | BCM; physical pin unverified | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |
| BCM 19 | UNVERIFIED — record exact equipment | BCM; physical pin unverified | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |

### Source and update record

Manual ID: `kit-35`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 44. Kit case 36: Geared stepper motor {#manual-kit-36}

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

Command 64 steps, then return 64 steps

### Do one complete experiment

1. Open **Start_Kit_Examples.command** in this release. Select **case 36** in the lesson selector and click **Start simulation**. Wait for connected, fresh **SIM** data.
2. Choose a named example in the example selector. Click **Load example**: this fills the named controls and sends no device request.
3. If this page says the example requires output enable, click **Enable outputs**. Loading an example never enables outputs.
4. Click **Apply example** once. It sends the listed bounded sequence, waits for its observations and displays **PASS** or **FAIL** against model criteria. Watch the values while it runs; the panel may round them, while the automatic checks use the precise tolerances below. If the sequence lists STOP, it sends STOP automatically before finishing. Alternatively, edit one named field and click its adjacent **Apply**; those individual changes are your own experiment.
5. Click **Save selected lesson**, then **Open saved result**. The desktop displays the exact folder path under `outputs/example-36-YYYYMMDD-HHMMSS-microseconds/`. In `report.html`, find this case, its saved readbacks and quality. Cards show the final value and **Recorded range**; after a sequence ends with STOP, a final output ACK can be zero. Use the **Scalar CSV** link (`scalars.csv`) to locate the earlier step values, and `commands.jsonl` in the saved folder for requests. Record the folder path with your notes. A failed save is not a saved result.
6. Click **STOP** and wait for disabled outputs/stop acknowledgement where present; then click **Stop simulation**. Open the saved result again. Opening the HTML report sends no device requests.

The website is a reading guide. Its links do not start the desktop or send controls. Only the localhost simulator is used; no board or wire is required.

### Exact examples and observations


**Output enable: required before Apply example.**

#### Command 64 steps, then return 64 steps

| Step | Requests sent by Apply example | Expected software observation |
| --- | --- | --- |
| 1 | Stepper rate request (`SPEED:SET`) → `6`; Relative move (`MOVE:STEPS`) → `64`; Start prepared relative move (`MOVE:START`) → `1` | After approximately 1.5 s: Accumulated commanded steps (`STEPS:COMMANDED`) = `64`; Synthetic move active (`BUSY`) = `0`. Prepare 6 rpm and +64 steps; explicitly start the bounded move. |
| 2 | Relative move (`MOVE:STEPS`) → `-64`; Start prepared relative move (`MOVE:START`) → `1` | After approximately 1.5 s: Accumulated commanded steps (`STEPS:COMMANDED`) = `0`; Synthetic move active (`BUSY`) = `0`. Prepare -64 steps and start; software commanded count returns to 0. |
| 3 | STOP and disable outputs (`STOP`) → `1` | After approximately 0.5 s: Output permission ACK (`ENABLED`) = `0`; STOP:ACK (`STOP:ACK`) = `1`. The example sends STOP; confirm outputs are disabled before saving the run. |


### Named controls for your next attempt

| Control | Accepted range/options | Unit | Meaning |
| --- | --- | --- | --- |
| Unused fixture (this model) (`SIM:INPUT`) | 0 … 255 | unused | This case does not consume SIM:INPUT. Use the named commands or time-based channels below; changing this number has no device-specific effect. |
| Stepper rate request (`SPEED:SET`) | 0 … 120 | rpm | Open-loop model uses 2048 steps/revolution. Set relative steps, then explicitly start; rate alone starts no move. |
| Relative move (`MOVE:STEPS`) | -10000 … 10000 | step |  |
| Start prepared relative move (`MOVE:START`) | 0 … 1 |  |  |
| Sample interval (`SAMPLE:PERIOD`) | 0.05 … 10 | s | The examples assume 0.2 s sampling; a sample occurs no more often than this interval. |
| Acquisition request (`ACQ:ENABLE`) | Pause (`0`); Acquire (`1`) |  |  |
| Synthetic sample fault (`SIM:FAULT`) | Normal (`normal`); Freeze (`freeze`); Malformed (`malformed`); Disconnect (`disconnect`) |  | Freeze holds samples and eventually ages STALE; malformed invalidates; disconnect also stops outputs. Restoring normal does not re-enable outputs. |
| Enable outputs explicitly (`ENABLE`) | 0 … 1 |  |  |
| STOP and disable outputs (`STOP`) | 0 … 1 |  |  |

### What the numbers mean

| Readback | Unit | Model/equation | Interpretation | Evidence kind |
| --- | --- | --- | --- | --- |
| Requested stepper rate (`SPEED:SET`) | rpm | Configured rpm; steps per sample=max(1,int(rpm×2048/60×elapsed)) when rpm>0 | Requested open-loop rate, not shaft speed feedback. | accepted_configuration |
| Accumulated commanded steps (`STEPS:COMMANDED`) | step | Accumulates bounded relative moves; STOP preserves accumulated count | Open-loop software steps only; no encoder, homing or position verification. | synthetic_sample |
| Synthetic move active (`BUSY`) |  | 1 while remaining move steps !=0; STOP→0 | Model motion state, not a physical limit or stall check. | accepted_command |
| Output permission ACK (`ENABLED`) |  | Explicit ENABLE → 1; STOP → 0 | Accepted simulator permission, not observed electrical energization. | accepted_command |
| Sample quality (`QUALITY`) |  | normal → GOOD; freeze with age > stale limit → STALE; malformed → INVALID; disconnect → DISCONNECTED | Synthetic freshness and fault status; does not certify hardware. | synthetic_sample |

### If the expected result does not appear

Check connected/fresh data first. Confirm **Load example** was followed by **Apply example**, and enable outputs only when required. Read the displayed failure; a requested value is different from an ACK. After STOP or restart, output enable must be requested again. Save any failure evidence before changing the experiment. Do not reuse a PASS from another case or run.

The checks above are expected behavior of authored synthetic models. An ACK is a simulated driver acknowledgement; it is not independent physical measurement. This page supplies no verified physical wiring, pin allocation, module identity or WAGO register map. Those require separate verification before connecting actual equipment.

[Return to the learning route](<../../site/more-examples_en.html>) · [Earlier full case reference](<../../site/lesson-36_en.html>) · [Editable route source](<../../docs/content/MORE_EXAMPLES_EN.md>)

B7 · GPIO four-coil driver

### Learning goal

Explain requested versus physical steps, gear approximation, bounded moves and coil policy.

### Principle and worked example

A stepper driver applies a sequence of coil states. Commanded steps represent issued transitions; they do not prove position when steps can be missed. Angle per command depends on motor steps, drive sequence and gearbox ratio. Every move needs finite length and cancellation, with coil shutdown behavior documented.

### Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified Geared stepper motor module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

### Source and inspection

Source reference: `36.步进电机驱动模块实验.ipynb`. Original source SHA256:

`fa371c96b34aaef80aba6d70a16d2b4def9e61e362efac107baf4b0f3c8d8ec3`

Pins17/18/19/20; source300rpm,32 internal steps*64 reduction=2048 requested output steps; helper blocks in step().

- Infinite repeated moves; no motor cleanup; helper blocks without cancel; direction labels/sign and300rpm need verification.

### Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | 17, 18, 19, 20 |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | Not explicitly recorded |

Verify motor/driver, coil order, gearing and achievable step rate; separately define stop coil-hold/de-energize policy; add limits/home only with actual hardware.

### PV reference 

SIM: `TRAIN:SIM:KIT:36:`  HW: `TRAIN:HW:KIT:36:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `SPEED:SET` | float | rw | rpm | configured parameter 0 .. 120 |
| `MOVE:STEPS` | integer | rw | step | requested value -10000 .. 10000 |
| `MOVE:START` | enum | wo |  | command 0 .. 1 |
| `STEPS:COMMANDED` | integer | ro | step | inferred step count |
| `BUSY` | enum | ro |  | driver ack |

### Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 36. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

### Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Finite forward/reverse steps with bounded cancellation and logged commanded count. |
| invalid | Zero/negative/overspeed, excessive move length, stop during move and model missed steps; no inferred actual position. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Use the explicit proposed PV validation bounds; approve physical limits from the exact module before enabling its hardware backend. |
| stop | STOP requests the lesson-specific inactive state; verify acknowledgement deadline in simulation and later observe the physical state. Reconnect/restart requires explicit re-enable. |

### Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Observe known finite moves/direction and stop latency; verify gear ratio independently; measured position needs encoder/reference.

### Editable physical connection record — draft

The rows below transcribe source observations only. No wire is approved by this table. Complete the destination terminal, physical-pin number, direction, voltage domain, supply/ground, driver stage, bus ownership, reference drawing and reviewer before physical use. Power and ground are deliberately not inferred.

| Observed source | Exact destination | Numbering | Direction / voltage | Verification evidence |
| --- | --- | --- | --- | --- |
| BCM 17 | UNVERIFIED — record exact equipment | BCM; physical pin unverified | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |
| BCM 18 | UNVERIFIED — record exact equipment | BCM; physical pin unverified | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |
| BCM 19 | UNVERIFIED — record exact equipment | BCM; physical pin unverified | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |
| BCM 20 | UNVERIFIED — record exact equipment | BCM; physical pin unverified | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |

### Source and update record

Manual ID: `kit-36`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 45. Kit case 37: PIR motion indicator {#manual-kit-37}

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

Compare PIR idle and motion after warmup

### Do one complete experiment

1. Open **Start_Kit_Examples.command** in this release. Select **case 37** in the lesson selector and click **Start simulation**. Wait for connected, fresh **SIM** data.
2. Choose a named example in the example selector. Click **Load example**: this fills the named controls and sends no device request.
3. If this page says the example requires output enable, click **Enable outputs**. Loading an example never enables outputs.
4. Click **Apply example** once. It sends the listed bounded sequence, waits for its observations and displays **PASS** or **FAIL** against model criteria. Watch the values while it runs; the panel may round them, while the automatic checks use the precise tolerances below. If the sequence lists STOP, it sends STOP automatically before finishing. Alternatively, edit one named field and click its adjacent **Apply**; those individual changes are your own experiment.
5. Click **Save selected lesson**, then **Open saved result**. The desktop displays the exact folder path under `outputs/example-37-YYYYMMDD-HHMMSS-microseconds/`. In `report.html`, find this case, its saved readbacks and quality. Cards show the final value and **Recorded range**; after a sequence ends with STOP, a final output ACK can be zero. Use the **Scalar CSV** link (`scalars.csv`) to locate the earlier step values, and `commands.jsonl` in the saved folder for requests. Record the folder path with your notes. A failed save is not a saved result.
6. Click **STOP** and wait for disabled outputs/stop acknowledgement where present; then click **Stop simulation**. Open the saved result again. Opening the HTML report sends no device requests.

The website is a reading guide. Its links do not start the desktop or send controls. Only the localhost simulator is used; no board or wire is required.

### Exact examples and observations


**Output enable: required before Apply example.**

#### Compare PIR idle and motion after warmup

| Step | Requests sent by Apply example | Expected software observation |
| --- | --- | --- |
| 1 | PIR startup suppression (`WARMUP`) → `0`; PIR motion level (`SIM:INPUT`) → `0` | After approximately 0.5 s: PIR motion flag (`MOTION`) = `0`; Synthetic RGB duty triplet (`RGB:ACK`) = `[0, 100, 0]`. Use a zero-second teaching warmup and inactive fixture; expect green. |
| 2 | PIR motion level (`SIM:INPUT`) → `1` | After approximately 0.5 s: PIR motion flag (`MOTION`) = `1`; Synthetic RGB duty triplet (`RGB:ACK`) = `[100, 0, 0]`; Accepted event count (`EVENT:COUNT`) ≥ `1`. Apply motion 1; red appears and event count increases. |
| 3 | PIR motion level (`SIM:INPUT`) → `0`; PIR startup suppression (`WARMUP`) → `1` | After approximately 0.5 s: PIR motion flag (`MOTION`) = `0`. Return to inactive 0 and restore one-second reference warmup. |
| 4 | STOP and disable outputs (`STOP`) → `1` | After approximately 0.5 s: Output permission ACK (`ENABLED`) = `0`; STOP:ACK (`STOP:ACK`) = `1`. The example sends STOP; confirm outputs are disabled before saving the run. |


### Named controls for your next attempt

| Control | Accepted range/options | Unit | Meaning |
| --- | --- | --- | --- |
| PIR motion level (`SIM:INPUT`) | Off / inactive (`0`); On / active (`1`) |  | Forced synthetic level: 0 inactive, 1 active. Polarity is a teaching convention, not verified wiring. |
| PIR startup suppression (`WARMUP`) | 0 … 120 | s | Measured from model creation, not from changing this setting; motion is forced 0 during the interval. |
| Sample interval (`SAMPLE:PERIOD`) | 0.05 … 10 | s | The examples assume 0.2 s sampling; a sample occurs no more often than this interval. |
| Acquisition request (`ACQ:ENABLE`) | Pause (`0`); Acquire (`1`) |  |  |
| Synthetic sample fault (`SIM:FAULT`) | Normal (`normal`); Freeze (`freeze`); Malformed (`malformed`); Disconnect (`disconnect`) |  | Freeze holds samples and eventually ages STALE; malformed invalidates; disconnect also stops outputs. Restoring normal does not re-enable outputs. |
| Enable outputs explicitly (`ENABLE`) | 0 … 1 |  |  |
| STOP and disable outputs (`STOP`) | 0 … 1 |  |  |

### What the numbers mean

| Readback | Unit | Model/equation | Interpretation | Evidence kind |
| --- | --- | --- | --- | --- |
| PIR motion flag (`MOTION`) |  | Forced fixture>0→1; fixture=0→0; debounce where available; PIR suppressed during warmup | Synthetic level with teaching polarity, not independently observed sensor feedback. | synthetic_sample |
| Accepted event count (`EVENT:COUNT`) | count | +1 on accepted inactive→active edge; sound case uses RAW>THRESHOLD with >0.5 s spacing | Synthetic events, not independently observed physical pulses; STOP does not reset this count. | synthetic_sample |
| Synthetic RGB duty triplet (`RGB:ACK`) | % | IR fixed red; PIR motion red/idle green; temperature cold blue/normal green/hot red; disabled→[0,0,0] | Simulated driver acknowledgement, not observed channel brightness. | accepted_command |
| Output permission ACK (`ENABLED`) |  | Explicit ENABLE → 1; STOP → 0 | Accepted simulator permission, not observed electrical energization. | accepted_command |
| Sample quality (`QUALITY`) |  | normal → GOOD; freeze with age > stale limit → STALE; malformed → INVALID; disconnect → DISCONNECTED | Synthetic freshness and fault status; does not certify hardware. | synthetic_sample |

### If the expected result does not appear

Check connected/fresh data first. Confirm **Load example** was followed by **Apply example**, and enable outputs only when required. Read the displayed failure; a requested value is different from an ACK. After STOP or restart, output enable must be requested again. Save any failure evidence before changing the experiment. Do not reuse a PASS from another case or run.

The checks above are expected behavior of authored synthetic models. An ACK is a simulated driver acknowledgement; it is not independent physical measurement. This page supplies no verified physical wiring, pin allocation, module identity or WAGO register map. Those require separate verification before connecting actual equipment.

[Return to the learning route](<../../site/more-examples_en.html>) · [Earlier full case reference](<../../site/lesson-37_en.html>) · [Editable route source](<../../docs/content/MORE_EXAMPLES_EN.md>)

B6 · GPIO PIR + RGB outputs

### Learning goal

Explain motion versus occupancy, warm-up and configurable delay.

### Principle and worked example

A PIR module detects changes in thermal radiation over its sensing pattern. Warmup and retrigger timing affect the digital output. A motion indication is not a count of people or a measured temperature; teach warmup quality and accepted-event counting.

### Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified PIR motion indicator module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

### Source and inspection

Source reference: `37.PIR人热释电感应模块实验.ipynb`. Original source SHA256:

`2ceb6200e8dba4cfe1f903dd90fc3202a874325d22e00a3501bf6c6b852175d8`

MotionSensor17, RGB18/19/27; active yellow, inactive blue,loop0.1s.

- No additional defect established in this static pass; this is not a correctness certificate.

### Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | 17, 18, 19, 27 |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | Not explicitly recorded |

Verify PIR supply/logic, warm-up, retrigger and sensitivity; its RGB pins differ from case2.

### PV reference 

SIM: `TRAIN:SIM:KIT:37:`  HW: `TRAIN:HW:KIT:37:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `MOTION` | enum | ro |  | sample |
| `EVENT:COUNT` | integer | ro | count | sample |
| `WARMUP` | float | rw | s | configured parameter 0 .. 120 |
| `RGB:ACK` | float_array | ro | % | driver ack |

### Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 37. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

### Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Warm-up then motion/no-motion transitions with hold/retrigger model. |
| invalid | Warm-up and retrigger chatter do not become repeated presence counts; simulate stuck output. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Use the explicit proposed PV validation bounds; approve physical limits from the exact module before enabling its hardware backend. |
| stop | STOP requests the lesson-specific inactive state; verify acknowledgement deadline in simulation and later observe the physical state. Reconnect/restart requires explicit re-enable. |

### Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Record warm-up and detection/reset timing for controlled movement; absence is not proof of no person.

### Editable physical connection record — draft

The rows below transcribe source observations only. No wire is approved by this table. Complete the destination terminal, physical-pin number, direction, voltage domain, supply/ground, driver stage, bus ownership, reference drawing and reviewer before physical use. Power and ground are deliberately not inferred.

| Observed source | Exact destination | Numbering | Direction / voltage | Verification evidence |
| --- | --- | --- | --- | --- |
| BCM 17 | UNVERIFIED — record exact equipment | BCM; physical pin unverified | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |
| BCM 18 | UNVERIFIED — record exact equipment | BCM; physical pin unverified | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |
| BCM 19 | UNVERIFIED — record exact equipment | BCM; physical pin unverified | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |
| BCM 27 | UNVERIFIED — record exact equipment | BCM; physical pin unverified | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |

### Source and update record

Manual ID: `kit-37`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 46. Kit case 38: MAX30102 optical pulse teaching sensor {#manual-kit-38}

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

Acquire optical demo data with explicit invalid physiology flags

### Do one complete experiment

1. Open **Start_Kit_Examples.command** in this release. Select **case 38** in the lesson selector and click **Start simulation**. Wait for connected **SIM** data with **Synthetic sample fault = Normal**. Fresh **GOOD** data is valid; connected, fault-normal, paused **ACQ:ENABLE=0 / QUALITY=STALE** is also valid for this case's explicit restart example.
2. Choose a named example in the example selector. Click **Load example**: this fills the named controls and sends no device request.
3. If this page says the example requires output enable, click **Enable outputs**. Loading an example never enables outputs.
4. Click **Apply example** once. It sends the listed bounded sequence, waits for its observations and displays **PASS** or **FAIL** against model criteria. Watch the values while it runs; the panel may round them, while the automatic checks use the precise tolerances below. If the sequence lists STOP, it sends STOP automatically before finishing. Alternatively, edit one named field and click its adjacent **Apply**; those individual changes are your own experiment.
5. Click **Save selected lesson**, then **Open saved result**. The desktop displays the exact folder path under `outputs/example-38-YYYYMMDD-HHMMSS-microseconds/`. In `report.html`, find this case, its saved readbacks and quality. Cards show the final value and **Recorded range**; after a sequence ends with STOP, a final output ACK can be zero. Use the **Scalar CSV** link (`scalars.csv`) to locate the earlier step values, and `commands.jsonl` in the saved folder for requests. Record the folder path with your notes. A failed save is not a saved result.
6. Click **STOP** and wait for disabled outputs/stop acknowledgement where present; then click **Stop simulation**. Open the saved result again. Opening the HTML report sends no device requests.

The website is a reading guide. Its links do not start the desktop or send controls. Only the localhost simulator is used; no board or wire is required.

### Exact examples and observations

**Case 38: planned STALE and retry.** A completed optical run stops acquisition, so its last sample eventually becomes **STALE**. With the connection healthy, fault mode **normal**, and acquisition paused, click **Load example → Apply example** again: its first step explicitly pauses, prepares the duration, and restarts acquisition. Output enable is not required. The final **STALE** observation listed below is expected and may be saved as a historical record; it is not a fresh measurement or a failed model check. Restore an actual disconnect or injected fault before retrying.


**Output enable: not required by this example.**

#### Acquire optical demo data with explicit invalid physiology flags

| Step | Requests sent by Apply example | Expected software observation |
| --- | --- | --- |
| 1 | Acquisition request (`ACQ:ENABLE`) → `0`; Optical demo acquisition duration (`RUN:DURATION`) → `2`; Acquisition request (`ACQ:ENABLE`) → `1` | After approximately 0.5 s: Acquisition request state (`ACQ:ENABLE`) = `1`; Invalid demo heart-rate constant (`HEART_RATE:DEMO`) = `72`; Invalid demo SpO2 constant (`SPO2:DEMO`) = `98`; Heart-rate validity (`HR:VALID`) = `0`; SpO2 validity (`SPO2:VALID`) = `0`. Pause, prepare a two-second run, then explicitly restart. Generated arrays appear; HR/SpO2 validity remains 0. |
| 2 | Observe without a new request | After approximately 3.5 s: Acquisition request state (`ACQ:ENABLE`) = `0`; Sample quality (`QUALITY`) = `STALE`. Wait past the two-second run and one-second freshness limit; acquisition stops and the last sample ages STALE. |
| 3 | Stop optical acquisition (`ACQ:STOP`) → `1` | After approximately 0.5 s: Acquisition request state (`ACQ:ENABLE`) = `0`; Sample quality (`QUALITY`) = `STALE`. Keep acquisition stopped before saving; retained samples are historical. |


### Named controls for your next attempt

| Control | Accepted range/options | Unit | Meaning |
| --- | --- | --- | --- |
| Unused fixture (this model) (`SIM:INPUT`) | 0 … 255 | unused | This case does not consume SIM:INPUT. Use the named commands or time-based channels below; changing this number has no device-specific effect. |
| Optical demo acquisition duration (`RUN:DURATION`) | 0.1 … 60 | s | Measured from initial acquisition or the latest disabled-to-enabled transition. HR/SpO2 remain invalid demonstration constants. |
| Stop optical acquisition (`ACQ:STOP`) | 0 … 1 |  |  |
| Sample interval (`SAMPLE:PERIOD`) | 0.05 … 10 | s | The examples assume 0.2 s sampling; a sample occurs no more often than this interval. |
| Acquisition request (`ACQ:ENABLE`) | Pause (`0`); Acquire (`1`) |  |  |
| Synthetic sample fault (`SIM:FAULT`) | Normal (`normal`); Freeze (`freeze`); Malformed (`malformed`); Disconnect (`disconnect`) |  | Freeze holds samples and eventually ages STALE; malformed invalidates; disconnect also stops outputs. Restoring normal does not re-enable outputs. |

### What the numbers mean

| Readback | Unit | Model/equation | Interpretation | Evidence kind |
| --- | --- | --- | --- | --- |
| Synthetic red PPG samples (`PPG:RED`) | count | 32 samples: int(50000+1000 sin(t+i/8)) | Generated optical teaching waveform; no human measurement. | synthetic_sample |
| Synthetic infrared PPG samples (`PPG:IR`) | count | 32 samples: int(60000+1500 sin(t+i/8)) | Generated waveform; not raw optical hardware data. | synthetic_sample |
| Invalid demo heart-rate constant (`HEART_RATE:DEMO`) | beat/min | 72; HR:VALID=0 | Demonstration value only; no physiological inference. | synthetic_sample |
| Invalid demo SpO2 constant (`SPO2:DEMO`) | % | 98; SPO2:VALID=0 | Demonstration value only; not medical data. | synthetic_sample |
| Heart-rate validity (`HR:VALID`) |  | Always 0 in this teaching model | Explicitly invalid demonstration output. | synthetic_sample |
| SpO2 validity (`SPO2:VALID`) |  | Always 0 in this teaching model | Explicitly invalid demonstration output. | synthetic_sample |
| Acquisition request state (`ACQ:ENABLE`) |  | 0 pauses; 1 samples; optical run ends at RUN:DURATION | Configured acquisition state, not output permission; paused model later ages STALE. | accepted_configuration |
| Sample quality (`QUALITY`) |  | normal → GOOD; freeze with age > stale limit → STALE; malformed → INVALID; disconnect → DISCONNECTED | Synthetic freshness and fault status; does not certify hardware. | synthetic_sample |

### If the expected result does not appear

Check connection and fault mode first. The planned paused STALE state above is allowed for this case's explicit acquisition restart; do not wait indefinitely for a stopped acquisition to refresh itself. Confirm **Load example** was followed by **Apply example**, and enable outputs only when required. Read the displayed failure; a requested value is different from an ACK. After STOP or restart, output enable must be requested again. Save any failure evidence before changing the experiment. Do not reuse a PASS from another case or run.

The checks above are expected behavior of authored synthetic models. An ACK is a simulated driver acknowledgement; it is not independent physical measurement. This page supplies no verified physical wiring, pin allocation, module identity or WAGO register map. Those require separate verification before connecting actual equipment.

[Return to the learning route](<../../site/more-examples_en.html>) · [Earlier full case reference](<../../site/lesson-38_en.html>) · [Editable route source](<../../docs/content/MORE_EXAMPLES_EN.md>)

B8 · I2C MAX30102 FIFO

### Learning goal

Explain sample clock/window, two validity flags, raw versus derived outputs and educational scope.

### Principle and worked example

The helper identifies MAX30102 although a source filename says MAX30120. Red and IR FIFO samples are optical teaching waveforms. Any generated heart-rate or oxygen fields are synthetic demonstrations with validity flags held false; they are not physiological measurements. Keep raw waveforms and algorithm assumptions distinct.

### Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified MAX30102 optical pulse teaching sensor module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

### Source and inspection

Source reference: `38.MAX30120脉搏血氧及心率传感器实验.ipynb`. Original source SHA256:

`3aec8647580c706d83720672a6e0c12e8b24375ee2d801490fa758a57d62b4c1`

Title MAX30120 but helper MAX30102 bus1 addr0x57;15s run;100-sample window; hrcalc25Hz assumption, device100Hz/average4 configuration.

- MAX30120/MAX30102 naming mismatch; helper prints SpO2 without using valid_spo2; thread errors and timeout join are not surfaced robustly.

### Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | Not explicitly recorded |
| I2C addresses observed in source | 0x57 |
| ADC channels observed in source | Not explicitly recorded |

Resolve exact chip/model, power/logic and sample-rate/averaging correspondence; LED register limits need model-specific approval.

### PV reference 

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

### Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 38. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

### Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Use synthetic PPG with known period; preserve raw arrays and validity of each derived teaching metric. |
| invalid | No finger, saturation, short window, invalid algorithm flags, FIFO overflow and thread exception; shutdown must join or report failure. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Reject invalid acquisition settings; no actuator limit test for this input-only lesson. |
| stop | Not an actuator lesson; pausing acquisition marks quality PAUSED and preserves the last sample timestamp. |

### Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Verify identity and raw optical response; compare only educational waveform repeatability; no medical accuracy acceptance.

### Editable physical connection record — draft

The rows below transcribe source observations only. No wire is approved by this table. Complete the destination terminal, physical-pin number, direction, voltage domain, supply/ground, driver stage, bus ownership, reference drawing and reviewer before physical use. Power and ground are deliberately not inferred.

| Observed source | Exact destination | Numbering | Direction / voltage | Verification evidence |
| --- | --- | --- | --- | --- |
| I2C 0x57 | UNVERIFIED — record exact equipment | Source address only | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |

### Source and update record

Manual ID: `kit-38`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 47. Kit case 39: VL53L0X ToF range {#manual-kit-39}

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

Translate fixture units to ToF millimetres

### Do one complete experiment

1. Open **Start_Kit_Examples.command** in this release. Select **case 39** in the lesson selector and click **Start simulation**. Wait for connected, fresh **SIM** data.
2. Choose a named example in the example selector. Click **Load example**: this fills the named controls and sends no device request.
3. If this page says the example requires output enable, click **Enable outputs**. Loading an example never enables outputs.
4. Click **Apply example** once. It sends the listed bounded sequence, waits for its observations and displays **PASS** or **FAIL** against model criteria. Watch the values while it runs; the panel may round them, while the automatic checks use the precise tolerances below. If the sequence lists STOP, it sends STOP automatically before finishing. Alternatively, edit one named field and click its adjacent **Apply**; those individual changes are your own experiment.
5. Click **Save selected lesson**, then **Open saved result**. The desktop displays the exact folder path under `outputs/example-39-YYYYMMDD-HHMMSS-microseconds/`. In `report.html`, find this case, its saved readbacks and quality. Cards show the final value and **Recorded range**; after a sequence ends with STOP, a final output ACK can be zero. Use the **Scalar CSV** link (`scalars.csv`) to locate the earlier step values, and `commands.jsonl` in the saved folder for requests. Record the folder path with your notes. A failed save is not a saved result.
6. Click **STOP** and wait for disabled outputs/stop acknowledgement where present; then click **Stop simulation**. Open the saved result again. Opening the HTML report sends no device requests.

The website is a reading guide. Its links do not start the desktop or send controls. Only the localhost simulator is used; no board or wire is required.

### Exact examples and observations


**Output enable: not required by this example.**

#### Translate fixture units to ToF millimetres

| Step | Requests sent by Apply example | Expected software observation |
| --- | --- | --- |
| 1 | ToF budget reference (stored only) (`TIMING:BUDGET`) → `33`; ToF fixture (distance = 4 × fixture) (`SIM:INPUT`) → `25` | After approximately 0.5 s: Synthetic distance (`DISTANCE`) = `100`; Synthetic ToF status (`RANGE:STATUS`) = `0`. Enter 25 fixture units; published distance is 100 mm, not 25 mm. |
| 2 | ToF fixture (distance = 4 × fixture) (`SIM:INPUT`) → `250` | After approximately 0.5 s: Synthetic distance (`DISTANCE`) = `1000`. Enter 250 fixture units for 1000 mm. |
| 3 | ToF fixture (distance = 4 × fixture) (`SIM:INPUT`) → `25` | After approximately 0.5 s: Synthetic distance (`DISTANCE`) = `100`. Return to 25 fixture units. |


### Named controls for your next attempt

| Control | Accepted range/options | Unit | Meaning |
| --- | --- | --- | --- |
| ToF fixture (distance = 4 × fixture) (`SIM:INPUT`) | 0 … 500 | fixture unit (4 mm) | The current model multiplies this fixture by 4 to publish mm; enter 250 for 1000 mm. It does not inject range-status errors. |
| ToF budget reference (stored only) (`TIMING:BUDGET`) | 20 … 200 | ms | Accepted configuration; it does not alter model sample cadence or noise. |
| Sample interval (`SAMPLE:PERIOD`) | 0.05 … 10 | s | The examples assume 0.2 s sampling; a sample occurs no more often than this interval. |
| Acquisition request (`ACQ:ENABLE`) | Pause (`0`); Acquire (`1`) |  |  |
| Synthetic sample fault (`SIM:FAULT`) | Normal (`normal`); Freeze (`freeze`); Malformed (`malformed`); Disconnect (`disconnect`) |  | Freeze holds samples and eventually ages STALE; malformed invalidates; disconnect also stops outputs. Restoring normal does not re-enable outputs. |

### What the numbers mean

| Readback | Unit | Model/equation | Interpretation | Evidence kind |
| --- | --- | --- | --- | --- |
| Synthetic distance (`DISTANCE`) | mm | Ultrasonic: clamp(input/100,0,RANGE:MAX) m; ToF: max(0,4×input) mm | Model range, not physical echo/range evidence; check the displayed unit. | synthetic_sample |
| Synthetic ToF status (`RANGE:STATUS`) |  | Normal model sample→0 | Fixed status, without low-signal or range-error simulation. | synthetic_sample |
| Sample quality (`QUALITY`) |  | normal → GOOD; freeze with age > stale limit → STALE; malformed → INVALID; disconnect → DISCONNECTED | Synthetic freshness and fault status; does not certify hardware. | synthetic_sample |
| Successful sample count (`HEARTBEAT`) | count | +1 per successful sample | Advances only when acquisition is active and fault is normal. | synthetic_sample |

### If the expected result does not appear

Check connected/fresh data first. Confirm **Load example** was followed by **Apply example**, and enable outputs only when required. Read the displayed failure; a requested value is different from an ACK. After STOP or restart, output enable must be requested again. Save any failure evidence before changing the experiment. Do not reuse a PASS from another case or run.

The checks above are expected behavior of authored synthetic models. An ACK is a simulated driver acknowledgement; it is not independent physical measurement. This page supplies no verified physical wiring, pin allocation, module identity or WAGO register map. Those require separate verification before connecting actual equipment.

[Return to the learning route](<../../site/more-examples_en.html>) · [Earlier full case reference](<../../site/lesson-39_en.html>) · [Editable route source](<../../docs/content/MORE_EXAMPLES_EN.md>)

B6 · I2C VL53L0X

### Learning goal

Show mm/m units, timing budget and validity rather than constant reliable max range.

### Principle and worked example

A VL53L0X estimates optical time-of-flight distance internally. Publish distance with the sensor range-status and timing budget. Out-of-range or failed measurements must not become valid zero distance. Reflectivity, ambient light, cover glass and exact carrier voltage affect later physical performance.

### Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified VL53L0X ToF range module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

### Source and inspection

Source reference: `39.VL53L0X ToF激光雷达距离传感器实验.ipynb`. Original source SHA256:

`52df51020c182e800edd6f2ee59a5dc8d9da7b2091c67e7ef5ad91ec8ebd8b56`

busio.I2C(board.SCL,board.SDA), library default address not explicit; printsmm every1s.

- No additional defect established in this static pass; this is not a correctness certificate.

### Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | Not explicitly recorded |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | Not explicitly recorded |

Verify module identity, bus voltage, dependency default address, XSHUT/address-change support and optical target constraints.

### PV reference 

SIM: `TRAIN:SIM:KIT:39:`  HW: `TRAIN:HW:KIT:39:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `DISTANCE` | float | ro | mm | sample |
| `RANGE:STATUS` | enum | ro |  | sample |
| `TIMING:BUDGET` | float | rw | ms | configured parameter 20 .. 200 |

### Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 39. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

### Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Known ranges with explicit timing budget and status. |
| invalid | Out of range, low signal, status errors and bus loss must not retain fresh valid distance. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Reject invalid acquisition settings; no actuator limit test for this input-only lesson. |
| stop | Not an actuator lesson; pausing acquisition marks quality PAUSED and preserves the last sample timestamp. |

### Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Compare suitable targets at measured distances; record ambient/target conditions and status.

### Editable physical connection record — draft

The rows below transcribe source observations only. No wire is approved by this table. Complete the destination terminal, physical-pin number, direction, voltage domain, supply/ground, driver stage, bus ownership, reference drawing and reviewer before physical use. Power and ground are deliberately not inferred.

| Observed source | Exact destination | Numbering | Direction / voltage | Verification evidence |
| --- | --- | --- | --- | --- |
| UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |

### Source and update record

Manual ID: `kit-39`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 48. Kit case 40: Two HT16K33 16x8 matrix backpacks {#manual-kit-40}

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

Acknowledge a generated matrix pattern and clear

### Do one complete experiment

1. Open **Start_Kit_Examples.command** in this release. Select **case 40** in the lesson selector and click **Start simulation**. Wait for connected, fresh **SIM** data.
2. Choose a named example in the example selector. Click **Load example**: this fills the named controls and sends no device request.
3. If this page says the example requires output enable, click **Enable outputs**. Loading an example never enables outputs.
4. Click **Apply example** once. It sends the listed bounded sequence, waits for its observations and displays **PASS** or **FAIL** against model criteria. Watch the values while it runs; the panel may round them, while the automatic checks use the precise tolerances below. If the sequence lists STOP, it sends STOP automatically before finishing. Alternatively, edit one named field and click its adjacent **Apply**; those individual changes are your own experiment.
5. Click **Save selected lesson**, then **Open saved result**. The desktop displays the exact folder path under `outputs/example-40-YYYYMMDD-HHMMSS-microseconds/`. In `report.html`, find this case, its saved readbacks and quality. Cards show the final value and **Recorded range**; after a sequence ends with STOP, a final output ACK can be zero. Use the **Scalar CSV** link (`scalars.csv`) to locate the earlier step values, and `commands.jsonl` in the saved folder for requests. Record the folder path with your notes. A failed save is not a saved result.
6. Click **STOP** and wait for disabled outputs/stop acknowledgement where present; then click **Stop simulation**. Open the saved result again. Opening the HTML report sends no device requests.

The website is a reading guide. Its links do not start the desktop or send controls. Only the localhost simulator is used; no board or wire is required.

### Exact examples and observations


**Output enable: required before Apply example.**

#### Acknowledge a generated matrix pattern and clear

| Step | Requests sent by Apply example | Expected software observation |
| --- | --- | --- |
| 1 | Matrix brightness reference (`BRIGHTNESS`) → `25`; Matrix blink reference (`BLINK:RATE`) → `0`; Matrix 32-byte pattern (`FRAME:SET`) → `[170, 85, 170, 85, 170, 85, 170, 85, 170, 85, 170, 85, 170, 85, 170, 85, 170, 85, 170, 85, 170, 85, 170, 85, 170, 85, 170, 85, 170, 85, 170, 85]` | After approximately 0.5 s: Accepted matrix frame digest (`FRAME:ACK`) = `6e6372a77cfc23170b554daa2b09c62c`. Prepare 25% brightness reference and alternating 32 bytes; compare the returned digest. |
| 2 | Clear display (`CLEAR`) → `1` | After approximately 0.5 s: Accepted matrix frame digest (`FRAME:ACK`) = `clear`. Explicitly clear the frame; ACK becomes the word clear. |
| 3 | STOP and disable outputs (`STOP`) → `1` | After approximately 0.5 s: Output permission ACK (`ENABLED`) = `0`; STOP:ACK (`STOP:ACK`) = `1`. The example sends STOP; confirm outputs are disabled before saving the run. |


### Named controls for your next attempt

| Control | Accepted range/options | Unit | Meaning |
| --- | --- | --- | --- |
| Unused fixture (this model) (`SIM:INPUT`) | 0 … 255 | unused | This case does not consume SIM:INPUT. Use the named commands or time-based channels below; changing this number has no device-specific effect. |
| Matrix 32-byte pattern (`FRAME:SET`) | 0 … 255 | byte | Exactly 32 decimal bytes, each 0..255. ACK is the first 32 hex digits of SHA-256, not pixels observed on a board. Two-board orientation remains unverified. |
| Matrix brightness reference (`BRIGHTNESS`) | 0 … 100 | % | Stored setting, not a measured light level or a rendered brightness model. |
| Matrix blink reference (`BLINK:RATE`) | 0 … 2 | Hz | Stored setting; the model acknowledges frame bytes without simulating blink timing. |
| Clear display (`CLEAR`) | 0 … 1 |  |  |
| Sample interval (`SAMPLE:PERIOD`) | 0.05 … 10 | s | The examples assume 0.2 s sampling; a sample occurs no more often than this interval. |
| Acquisition request (`ACQ:ENABLE`) | Pause (`0`); Acquire (`1`) |  |  |
| Synthetic sample fault (`SIM:FAULT`) | Normal (`normal`); Freeze (`freeze`); Malformed (`malformed`); Disconnect (`disconnect`) |  | Freeze holds samples and eventually ages STALE; malformed invalidates; disconnect also stops outputs. Restoring normal does not re-enable outputs. |
| Enable outputs explicitly (`ENABLE`) | 0 … 1 |  |  |
| STOP and disable outputs (`STOP`) | 0 … 1 |  |  |

### What the numbers mean

| Readback | Unit | Model/equation | Interpretation | Evidence kind |
| --- | --- | --- | --- | --- |
| Accepted matrix frame digest (`FRAME:ACK`) |  | sha 256(bytes(FRAME:SET)).hexdigest()[:32]; CLEAR→'clear' | Driver digest acknowledgement, not a verified rendered pixel arrangement. | accepted_command |
| Accepted matrix brightness reference (`BRIGHTNESS`) | % | Stored 0..100 reference | Accepted configuration only; no optical brightness feedback. | accepted_configuration |
| Output permission ACK (`ENABLED`) |  | Explicit ENABLE → 1; STOP → 0 | Accepted simulator permission, not observed electrical energization. | accepted_command |
| Sample quality (`QUALITY`) |  | normal → GOOD; freeze with age > stale limit → STALE; malformed → INVALID; disconnect → DISCONNECTED | Synthetic freshness and fault status; does not certify hardware. | synthetic_sample |

### If the expected result does not appear

Check connected/fresh data first. Confirm **Load example** was followed by **Apply example**, and enable outputs only when required. Read the displayed failure; a requested value is different from an ACK. After STOP or restart, output enable must be requested again. Save any failure evidence before changing the experiment. Do not reuse a PASS from another case or run.

The checks above are expected behavior of authored synthetic models. An ACK is a simulated driver acknowledgement; it is not independent physical measurement. This page supplies no verified physical wiring, pin allocation, module identity or WAGO register map. Those require separate verification before connecting actual equipment.

[Return to the learning route](<../../site/more-examples_en.html>) · [Earlier full case reference](<../../site/lesson-40_en.html>) · [Editable route source](<../../docs/content/MORE_EXAMPLES_EN.md>)

B8 · I2C HT16K33

### Learning goal

Provide editable pixel map and generated patterns, asset manifest and visual acceptance sheet.

### Principle and worked example

The inspected code addresses two HT16K33 16 by 8 matrix backpacks, despite a misleading 16 by 16 title. Define frame dimensions, bit order and device order before conversion. A frame acknowledgement proves accepted data only; LED orientation, brightness and visible pixels require physical observation.

### Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified Two HT16K33 16x8 matrix backpacks module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

### Source and inspection

Source reference: `40.16X16点阵模块显示实验.ipynb`. Original source SHA256:

`e0eb7678497158cb3acad503cfc30a18125d15f2fe444e865c8d9ff443052285`

Two MatrixBackpack16x8; first dependency-default address,second0x71; source refers undefined display;0.5s shifts;local image assets.

- Undefined display variable; notebook prose unrelated; title16x16 versus two16x8 needs assembly verification; external images required.

### Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | Not explicitly recorded |
| I2C addresses observed in source | 0x71 |
| ADC channels observed in source | Not explicitly recorded |

Verify two-board geometry/orientation, both addresses, voltage and current; identify image assets/licence and actual assembled16x16 arrangement.

### PV reference 

SIM: `TRAIN:SIM:KIT:40:`  HW: `TRAIN:HW:KIT:40:`

Common device/output metadata and simulator controls are listed in the handbook and PV search. The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `FRAME:SET` | byte_array | rw | bit | requested value 32 bytes 0..255 |
| `BRIGHTNESS` | float | rw | % | configured parameter 0 .. 100 |
| `BLINK:RATE` | float | rw | Hz | configured parameter 0 .. 2 |
| `CLEAR` | enum | wo |  | command 0 .. 1 |
| `FRAME:ACK` | string | ro |  | driver ack |

### Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 40. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

### Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Generated test pattern, both halves, controlled shift, brightness and clear. |
| invalid | Wrong frame shape, missing asset, one-board NACK and invalid brightness/blink. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Use the explicit proposed PV validation bounds; approve physical limits from the exact module before enabling its hardware backend. |
| stop | STOP requests the lesson-specific inactive state; verify acknowledgement deadline in simulation and later observe the physical state. Reconnect/restart requires explicit re-enable. |

### Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. Observe row/column orientation, both displays, brightness and clear; save physical image as observation.

### Editable physical connection record — draft

The rows below transcribe source observations only. No wire is approved by this table. Complete the destination terminal, physical-pin number, direction, voltage domain, supply/ground, driver stage, bus ownership, reference drawing and reviewer before physical use. Power and ground are deliberately not inferred.

| Observed source | Exact destination | Numbering | Direction / voltage | Verification evidence |
| --- | --- | --- | --- | --- |
| I2C 0x71 | UNVERIFIED — record exact equipment | Source address only | UNVERIFIED — record exact equipment | UNVERIFIED — record exact equipment |

### Source and update record

Manual ID: `kit-40`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 49. Kit case 41: Integrated temperature teaching system {#manual-kit-41}

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

Visit cold, normal and hot bands, then mute

### Do one complete experiment

1. Open **Start_Kit_Examples.command** in this release. Select **case 41** in the lesson selector and click **Start simulation**. Wait for connected, fresh **SIM** data.
2. Choose a named example in the example selector. Click **Load example**: this fills the named controls and sends no device request.
3. If this page says the example requires output enable, click **Enable outputs**. Loading an example never enables outputs.
4. Click **Apply example** once. It sends the listed bounded sequence, waits for its observations and displays **PASS** or **FAIL** against model criteria. Watch the values while it runs; the panel may round them, while the automatic checks use the precise tolerances below. If the sequence lists STOP, it sends STOP automatically before finishing. Alternatively, edit one named field and click its adjacent **Apply**; those individual changes are your own experiment.
5. Click **Save selected lesson**, then **Open saved result**. The desktop displays the exact folder path under `outputs/example-41-YYYYMMDD-HHMMSS-microseconds/`. In `report.html`, find this case, its saved readbacks and quality. Cards show the final value and **Recorded range**; after a sequence ends with STOP, a final output ACK can be zero. Use the **Scalar CSV** link (`scalars.csv`) to locate the earlier step values, and `commands.jsonl` in the saved folder for requests. Record the folder path with your notes. A failed save is not a saved result.
6. Click **STOP** and wait for disabled outputs/stop acknowledgement where present; then click **Stop simulation**. Open the saved result again. Opening the HTML report sends no device requests.

The website is a reading guide. Its links do not start the desktop or send controls. Only the localhost simulator is used; no board or wire is required.

### Exact examples and observations


**Output enable: required before Apply example.**

#### Visit cold, normal and hot bands, then mute

| Step | Requests sent by Apply example | Expected software observation |
| --- | --- | --- |
| 1 | Cold-band upper boundary (`TEMP:LOW`) → `20`; Hot-band lower boundary (`TEMP:HIGH`) → `30`; Buzzer mute command (`BUZZER:MUTE`) → `0`; Synthetic temperature (`SIM:INPUT`) → `15` | After approximately 0.5 s: Temperature band (`BAND:STATE`) = `1`; Synthetic RGB duty triplet (`RGB:ACK`) = `[0, 0, 100]`; Buzzer state ACK (`BUZZER:ACK`) = `1`. Set valid 20/30 C boundaries, unmute and apply 15 C; expect blue and buzzer 1. |
| 2 | Synthetic temperature (`SIM:INPUT`) → `25` | After approximately 0.5 s: Temperature band (`BAND:STATE`) = `0`; Synthetic RGB duty triplet (`RGB:ACK`) = `[0, 100, 0]`; Buzzer state ACK (`BUZZER:ACK`) = `0`. Apply 25 C; expect green and silent normal band. |
| 3 | Synthetic temperature (`SIM:INPUT`) → `35` | After approximately 0.5 s: Temperature band (`BAND:STATE`) = `2`; Synthetic RGB duty triplet (`RGB:ACK`) = `[100, 0, 0]`; Buzzer state ACK (`BUZZER:ACK`) = `1`. Apply 35 C; expect red and buzzer 1. |
| 4 | Buzzer mute command (`BUZZER:MUTE`) → `1` | After approximately 0.5 s: Buzzer state ACK (`BUZZER:ACK`) = `0`; Temperature band (`BAND:STATE`) = `2`. Mute while hot; red band remains visible. |
| 5 | Synthetic temperature (`SIM:INPUT`) → `25`; Buzzer mute command (`BUZZER:MUTE`) → `0` | After approximately 0.5 s: Temperature band (`BAND:STATE`) = `0`; Buzzer state ACK (`BUZZER:ACK`) = `0`. Return to 25 C, then unmute. |
| 6 | STOP and disable outputs (`STOP`) → `1` | After approximately 0.5 s: Output permission ACK (`ENABLED`) = `0`; STOP:ACK (`STOP:ACK`) = `1`. The example sends STOP; confirm outputs are disabled before saving the run. |


### Named controls for your next attempt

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

### What the numbers mean

| Readback | Unit | Model/equation | Interpretation | Evidence kind |
| --- | --- | --- | --- | --- |
| Synthetic temperature (`TEMP`) | degC | Direct fixture in degC; case 17 uses beta divider equation; without fixture 25+5 sin(t/10) | Synthetic sample or model-derived thermistor temperature, not a calibrated probe reading. | synthetic_sample |
| Temperature band (`BAND:STATE`) |  | TEMP<LOW→1; TEMP>HIGH→2; otherwise 0 | Derived teaching comparison with inclusive normal endpoints. | synthetic_sample |
| Coupled integrated joystick flag (`JOYSTICK:STATE`) |  | Forced fixture>0→1, else 0 | Shares the temperature fixture in this reduced model; cannot be varied independently. | synthetic_sample |
| Synthetic RGB duty triplet (`RGB:ACK`) | % | IR fixed red; PIR motion red/idle green; temperature cold blue/normal green/hot red; disabled→[0,0,0] | Simulated driver acknowledgement, not observed channel brightness. | accepted_command |
| Buzzer state ACK (`BUZZER:ACK`) |  | Enabled AND alarm-band/gas-active AND not muted | Simulated driver acknowledgement only; not audible hardware evidence. | accepted_command |
| Output permission ACK (`ENABLED`) |  | Explicit ENABLE → 1; STOP → 0 | Accepted simulator permission, not observed electrical energization. | accepted_command |
| Sample quality (`QUALITY`) |  | normal → GOOD; freeze with age > stale limit → STALE; malformed → INVALID; disconnect → DISCONNECTED | Synthetic freshness and fault status; does not certify hardware. | synthetic_sample |

### If the expected result does not appear

Check connected/fresh data first. Confirm **Load example** was followed by **Apply example**, and enable outputs only when required. Read the displayed failure; a requested value is different from an ACK. After STOP or restart, output enable must be requested again. Save any failure evidence before changing the experiment. Do not reuse a PASS from another case or run.

The checks above are expected behavior of authored synthetic models. An ACK is a simulated driver acknowledgement; it is not independent physical measurement. This page supplies no verified physical wiring, pin allocation, module identity or WAGO register map. Those require separate verification before connecting actual equipment.

[Return to the learning route](<../../site/more-examples_en.html>) · [Earlier full case reference](<../../site/lesson-41_en.html>) · [Editable route source](<../../docs/content/MORE_EXAMPLES_EN.md>)

B8 · 1-wire + SPI MCP3008 + GPIO RGB/buzzer

### Learning goal

Show state diagram, threshold transaction, faults versus temperature band, independent buzzer mute and combined wiring.

### Principle and worked example

The integrated lesson combines temperature, joystick selection, colour indication and buzzer state. Define ordered low and high limits and a clear band policy, for example low below L, normal from L to H inclusive, high above H. Invalid or stale temperature must not be classified as a new valid normal reading. Shared pins need a new allocated physical profile.

### Prerequisites and equipment

For simulation, use this release and its compatible Python environment; no board or source notebook is required. The later physical equipment is an identified Integrated temperature teaching system module, a suitable controller/interface, verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.

### Source and inspection

Source reference: `41.综合案例-智能温度测量系统.ipynb`. Original source SHA256:

`c72c5083937f30a9b13bef45aac8134477f817ffc1c9e933475fc11bc700f459`

DS18B20 ID discovery, ADC0/1/2 joystick, RGB17/18/19,buzzer20 active-low; low29C/high31C;source accepts-20..100C.

- Pressed versus pressed makes exit unreachable; threshold branch checks adjust opposite limits inconsistently; invalid1000 sentinel/CRC ignored; blocking beeps delay control; buzzer cleanup absent.

### Connections and resource allocation

Physical wiring draft  Exact equipment not verified. These values were observed in the supplied source. They are not an approved wire table. Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons until shared pins, addresses, power and interface ownership have been allocated.

| Interface | Source reference |
| --- | --- |
| BCM GPIO observed in source | 17, 18, 19, 20 |
| I2C addresses observed in source | Not explicitly recorded |
| ADC channels observed in source | 0, 1, 2 |

Create dedicated combined pin/bus allocation, explicit sensor ID and supply budget; verify ADC chip-select and 1-wire GPIO against RGB/buzzer.

### PV reference 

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

### Guided simulation

1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.
2. Select case 41. Confirm SIM mode, connection, quality and the age of the last valid sample.
3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, change a permitted request and compare the acknowledgement. Use the table for types and limits.
4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` and verify configuration, quality, samples and output location.
5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.

### Fault exercises and cleanup

Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. `freeze` retains the last successful timestamp and becomes stale after the configured threshold. `disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. A scenario listed here is a procedure to verify, not a pre-existing pass certificate.

| Scenario | Procedure |
| --- | --- |
| normal | Temperature below/in/above band; atomic LOW<HIGH edits, joystick changes and responsive mute/stop. |
| invalid | Threshold inversion/equality, invalid/stale temperature, repeated joystick hold, missing devices and stop during beep. |
| stale | Freeze successful samples; QUALITY becomes STALE after configured age and timestamp does not advance. |
| disconnect | Inject adapter loss; mark DISCONNECTED, stop publishing fresh valid samples, then test bounded retry/reconnect. |
| limits | Use the explicit proposed PV validation bounds; approve physical limits from the exact module before enabling its hardware backend. |
| stop | STOP requests the lesson-specific inactive state; verify acknowledgement deadline in simulation and later observe the physical state. Reconnect/restart requires explicit re-enable. |

### Acceptance records

Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and mark unexecuted scenarios untested.

Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, reference instrument, tolerance, measured result and evidence path. First commission each module separately, then combined supply/wiring; observe all bands and fault indication with reference temperature.

### Editable physical connection record — draft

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

### Source and update record

Manual ID: `kit-41`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `docs/principles.json`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/model.py`
- `epics_lab/recipes.py`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 50. Vacuum and gas {#manual-lab-vacuum}

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

Open **Start_Lab_Controls.command** from the same release. This is a separate desktop with three synthetic laboratory processes. Click **Start simulation**, select a family, and wait for fresh **SIM** data. The family selector stops all outputs when changed, so click **Enable outputs** again before sending that family's settings.

Choose the example ID in the preset selector, click **Enable outputs**, then **Apply preset**. **Apply preset sends the preset settings immediately**; it does not only fill fields. To try your own values, edit named controls and click **Apply controls**. Observe for the listed interval, then click **Save my run → Open my result**. Each save creates `outputs/lab-YYYYmmdd-HHMMSS-ffffff/report.html` and companion recording files. Save one result per goal and write its path beside your observation.


### Do these goals in order

<span id="v1"></span>

### V1 · Pump down

**Before applying:** Use a fresh simulation for the quoted 5 s value.

**Do:** Select **V1** in the preset selector. With outputs enabled, click **Apply preset**. It sends these named settings:

Pump (`PUMP:CMD`) → `1` ; Gas valve (`VALVE:CMD`) → `0` ; Gas flow (`FLOW:CMD`) → `0` sccm; Leak disturbance (`LEAK:CMD`) → `0` mbar

**Observe for 5 s:** Pressure falls from about 0.001 to 7.73e-6 mbar after 5 s from a fresh model.

**Save:** Click **Save my run → Open my result**. Find this family's readbacks and request log, note your values and the displayed directory. Save before changing the next preset.

<span id="v2"></span>

### V2 · Find a leak

**Before applying:** Continue from V1 with the same family.

**Do:** Select **V2** in the preset selector. With outputs enabled, click **Apply preset**. It sends these named settings:

Pump (`PUMP:CMD`) → `1` ; Gas valve (`VALVE:CMD`) → `0` ; Gas flow (`FLOW:CMD`) → `0` sccm; Leak disturbance (`LEAK:CMD`) → `0.003` mbar

**Observe for 5 s:** Pumping remains on; added leak raises the equilibrium toward 0.003001 mbar.

**Save:** Click **Save my run → Open my result**. Find this family's readbacks and request log, note your values and the displayed directory. Save before changing the next preset.

<span id="v3"></span>

### V3 · Admit gas

**Before applying:** Continue from V2; this preset also removes the leak disturbance.

**Do:** Select **V3** in the preset selector. With outputs enabled, click **Apply preset**. It sends these named settings:

Pump (`PUMP:CMD`) → `1` ; Gas valve (`VALVE:CMD`) → `1` ; Gas flow (`FLOW:CMD`) → `2` sccm; Leak disturbance (`LEAK:CMD`) → `0` mbar

**Observe for 5 s:** At 2 sccm with valve and pump on, pressure approaches 0.002001 mbar; close the valve to recover.

**Save:** Click **Save my run → Open my result**. Find this family's readbacks and request log, note your values and the displayed directory. Save before changing the next preset.

### Why this model behaves this way

```text
Pbase(n+1)=Ptarget+(Pbase(n)-Ptarget)*exp(-dt/1 s); Ptarget=(1e-6 if pump else 0.001)+0.001*flow*valve mbar; Pleak(n+1)=leak+(Pleak(n)-leak)*exp(-dt/1 s); P=Pbase+Pleak.
```

Synthetic 1 s time constant; flow 0..10 sccm; leak 0..0.01 mbar is an added equilibrium-pressure disturbance. No chamber volume, real pumping speed or WAGO register map is inferred.

| Named control | Allowed range | Unit |
| --- | --- | --- |
| Pump (`PUMP:CMD`) | 0 … 1 |  |
| Gas valve (`VALVE:CMD`) | 0 … 1 |  |
| Gas flow (`FLOW:CMD`) | 0 … 10 | sccm |
| Leak disturbance (`LEAK:CMD`) | 0 … 0.01 | mbar |

| Readback/status PV | Unit | Type |
| --- | --- | --- |
| `MODE` |  | string |
| `CONNECTED` |  | int |
| `OUTPUT:ENABLED` |  | int |
| `STOP:ACK` |  | int |
| `QUALITY` |  | string |
| `DATA:AGE` | s | float |
| `TIMESTAMP` | s | float |
| `HEARTBEAT` |  | int |
| `ERROR:TEXT` |  | string |
| `PUMP:ACK` |  | int |
| `VALVE:ACK` |  | int |
| `FLOW:ACK` | sccm | float |
| `PRESSURE:RB` | mbar | float |

### Finish and check the result

Complete/save the next goal first when it explicitly requires retained state (T1→T2, or the T1→T3 comparison). Otherwise, after saving, click **STOP outputs**. Wait for `OUTPUT:ENABLED=0` and a new `STOP:ACK`. Supply voltage/current and heater output go to zero. Vacuum pump/valve/flow acknowledgements go to zero; pressure relaxes according to the model. Thermal temperature is retained and passively cools; STOP is not an instant reset to ambient. Click **Stop simulation**. Reopening `report.html` does not start an IOC or replay commands. **Reopen saved run** opens a read-only recorded view.

For a fresh initial state, stop the simulation and start it again. Merely changing a preset does not reset the plant. Same-family changes retain model state; changing family sends STOP to all families. After any STOP/fault/restart, enable explicitly before applying settings.

### If the trend differs

Check **SIM**, connected/fresh quality and elapsed observation time. Confirm **Enable outputs** preceded **Apply preset**. A request/ACK is different from a calculated plant readback. Check the initial-state instruction above; e.g. a ramp from an existing voltage differs from a ramp from zero. Retain failure text and save evidence, then stop. The fault selector offers normal/freeze/disconnect exercises; clearing a fault leaves outputs disabled and does not replay old requests.

These are authored, bounded software models exposed by actual localhost CA. Their equations and numerical expectations do not validate a real chamber, supply, heater, sensor, protocol driver, wiring or interlock. The vacuum model uses virtual process addresses only; it supplies no physical WAGO register mapping.

[Return to all experiments](<../../site/more-examples_en.html>) · [Other language](<../../site/lab-practice_vacuum_zh.html>)

### Source and update record

Manual ID: `lab-vacuum`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `epics_lab/lab_ioc.py`
- `epics_lab/lab_models.py`
- `epics_lab/lab_ui.py`
- `examples/lab_sim.json`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 51. DC supply and current limit {#manual-lab-supply}

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

Open **Start_Lab_Controls.command** from the same release. This is a separate desktop with three synthetic laboratory processes. Click **Start simulation**, select a family, and wait for fresh **SIM** data. The family selector stops all outputs when changed, so click **Enable outputs** again before sending that family's settings.

Choose the example ID in the preset selector, click **Enable outputs**, then **Apply preset**. **Apply preset sends the preset settings immediately**; it does not only fill fields. To try your own values, edit named controls and click **Apply controls**. Observe for the listed interval, then click **Save my run → Open my result**. Each save creates `outputs/lab-YYYYmmdd-HHMMSS-ffffff/report.html` and companion recording files. Save one result per goal and write its path beside your observation.


### Do these goals in order

<span id="s1"></span>

### S1 · Set 5 V

**Before applying:** Select Supply; this stops all outputs. Explicitly enable before applying.

**Do:** Select **S1** in the preset selector. With outputs enabled, click **Apply preset**. It sends these named settings:

Voltage request (`VOLTAGE:CMD`) → `5` V; Current limit (`CURRENT:LIMIT`) → `1` A; Resistive load (`LOAD:OHM`) → `10` ohm; Voltage ramp (`RAMP:RATE`) → `5` V/s

**Observe for 2 s:** At 10 ohm, voltage reaches 5 V and current 0.5 A; regulation becomes CV.

**Save:** Click **Save my run → Open my result**. Find this family's readbacks and request log, note your values and the displayed directory. Save before changing the next preset.

<span id="s2"></span>

### S2 · Current limit

**Before applying:** Continue from S1 without changing family.

**Do:** Select **S2** in the preset selector. With outputs enabled, click **Apply preset**. It sends these named settings:

Voltage request (`VOLTAGE:CMD`) → `12` V; Current limit (`CURRENT:LIMIT`) → `0.2` A; Resistive load (`LOAD:OHM`) → `10` ohm; Voltage ramp (`RAMP:RATE`) → `5` V/s

**Observe for 2 s:** A 12 V request is limited to 2 V and 0.2 A on 10 ohm; regulation is CC.

**Save:** Click **Save my run → Open my result**. Find this family's readbacks and request log, note your values and the displayed directory. Save before changing the next preset.

<span id="s3"></span>

### S3 · Slow voltage ramp

**Before applying:** Click STOP outputs, then Enable outputs before this preset so the voltage starts from zero.

**Do:** Select **S3** in the preset selector. With outputs enabled, click **Apply preset**. It sends these named settings:

Voltage request (`VOLTAGE:CMD`) → `10` V; Current limit (`CURRENT:LIMIT`) → `2` A; Resistive load (`LOAD:OHM`) → `10` ohm; Voltage ramp (`RAMP:RATE`) → `1` V/s

**Observe for 10 s:** From zero, voltage rises 1 V/s toward 10 V; current rises toward 1 A.

**Save:** Click **Save my run → Open my result**. Find this family's readbacks and request log, note your values and the displayed directory. Save before changing the next preset.

### Why this model behaves this way

```text
Vtarget=min(Vset,Ilimit*R); Vnext=V+clip(Vtarget-V,-ramp*dt,+ramp*dt); Vnext=min(Vnext,Ilimit*R); I=Vnext/R; power=Vnext*I.
```

Ideal resistive load 1..1000 ohm, 0..30 V, 0.01..3 A; slew 0.05..30 V/s. Lower current limits clamp immediately. CV/CC are calculated model states. No high voltage, inductance, SCPI model or hardware readback is represented.

| Named control | Allowed range | Unit |
| --- | --- | --- |
| Voltage request (`VOLTAGE:CMD`) | 0 … 30 | V |
| Current limit (`CURRENT:LIMIT`) | 0.01 … 3 | A |
| Resistive load (`LOAD:OHM`) | 1 … 1000 | ohm |
| Voltage ramp (`RAMP:RATE`) | 0.05 … 30 | V/s |

| Readback/status PV | Unit | Type |
| --- | --- | --- |
| `MODE` |  | string |
| `CONNECTED` |  | int |
| `OUTPUT:ENABLED` |  | int |
| `STOP:ACK` |  | int |
| `QUALITY` |  | string |
| `DATA:AGE` | s | float |
| `TIMESTAMP` | s | float |
| `HEARTBEAT` |  | int |
| `ERROR:TEXT` |  | string |
| `VOLTAGE:ACK` | V | float |
| `VOLTAGE:RB` | V | float |
| `CURRENT:RB` | A | float |
| `POWER:RB` | W | float |
| `REGULATION` |  | string |

### Finish and check the result

Complete/save the next goal first when it explicitly requires retained state (T1→T2, or the T1→T3 comparison). Otherwise, after saving, click **STOP outputs**. Wait for `OUTPUT:ENABLED=0` and a new `STOP:ACK`. Supply voltage/current and heater output go to zero. Vacuum pump/valve/flow acknowledgements go to zero; pressure relaxes according to the model. Thermal temperature is retained and passively cools; STOP is not an instant reset to ambient. Click **Stop simulation**. Reopening `report.html` does not start an IOC or replay commands. **Reopen saved run** opens a read-only recorded view.

For a fresh initial state, stop the simulation and start it again. Merely changing a preset does not reset the plant. Same-family changes retain model state; changing family sends STOP to all families. After any STOP/fault/restart, enable explicitly before applying settings.

### If the trend differs

Check **SIM**, connected/fresh quality and elapsed observation time. Confirm **Enable outputs** preceded **Apply preset**. A request/ACK is different from a calculated plant readback. Check the initial-state instruction above; e.g. a ramp from an existing voltage differs from a ramp from zero. Retain failure text and save evidence, then stop. The fault selector offers normal/freeze/disconnect exercises; clearing a fault leaves outputs disabled and does not replay old requests.

These are authored, bounded software models exposed by actual localhost CA. Their equations and numerical expectations do not validate a real chamber, supply, heater, sensor, protocol driver, wiring or interlock. The vacuum model uses virtual process addresses only; it supplies no physical WAGO register mapping.

[Return to all experiments](<../../site/more-examples_en.html>) · [Other language](<../../site/lab-practice_supply_zh.html>)

### Source and update record

Manual ID: `lab-supply`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `epics_lab/lab_ioc.py`
- `epics_lab/lab_models.py`
- `epics_lab/lab_ui.py`
- `examples/lab_sim.json`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 52. Temperature controller {#manual-lab-thermal}

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

Open **Start_Lab_Controls.command** from the same release. This is a separate desktop with three synthetic laboratory processes. Click **Start simulation**, select a family, and wait for fresh **SIM** data. The family selector stops all outputs when changed, so click **Enable outputs** again before sending that family's settings.

Choose the example ID in the preset selector, click **Enable outputs**, then **Apply preset**. **Apply preset sends the preset settings immediately**; it does not only fill fields. To try your own values, edit named controls and click **Apply controls**. Observe for the listed interval, then click **Save my run → Open my result**. Each save creates `outputs/lab-YYYYmmdd-HHMMSS-ffffff/report.html` and companion recording files. Save one result per goal and write its path beside your observation.


### Do these goals in order

<span id="t1"></span>

### T1 · Temperature step to 40

**Before applying:** For a 22 degC start, stop/start the simulation; then select Thermal and enable explicitly.

**Do:** Select **T1** in the preset selector. With outputs enabled, click **Apply preset**. It sends these named settings:

Temperature setpoint (`SETPOINT:CMD`) → `40` degC; Thermal disturbance (`DISTURBANCE:CMD`) → `0` degC/s; Proportional gain Kp (`KP:CMD`) → `8` %/degC; Integral gain Ki (`KI:CMD`) → `0.6` %/(degC*s)

**Observe for 60 s:** Heater initially saturates at 100%, then falls; temperature approaches 40 degC over about 60 s.

**Save:** Click **Save my run → Open my result**. Find this family's readbacks and request log, note your values and the displayed directory. Save before changing the next preset.

<span id="t2"></span>

### T2 · Change setpoint to 30

**Before applying:** Do this after T1 in the same family without STOP, keeping the temperature and bounded PI integral.

**Do:** Select **T2** in the preset selector. With outputs enabled, click **Apply preset**. It sends these named settings:

Temperature setpoint (`SETPOINT:CMD`) → `30` degC; Thermal disturbance (`DISTURBANCE:CMD`) → `0` degC/s; Proportional gain Kp (`KP:CMD`) → `8` %/degC; Integral gain Ki (`KI:CMD`) → `0.6` %/(degC*s)

**Observe for 60 s:** From 40 degC, heater drops and passive cooling approaches 30 degC; there is no active cooling.

**Save:** Click **Save my run → Open my result**. Find this family's readbacks and request log, note your values and the displayed directory. Save before changing the next preset.

<span id="t3"></span>

### T3 · Cooling disturbance

**Before applying:** First reapply T1 and let it approach equilibrium; note heater percentage. Then apply T3 without STOP and compare after the listed interval.

**Do:** Select **T3** in the preset selector. With outputs enabled, click **Apply preset**. It sends these named settings:

Temperature setpoint (`SETPOINT:CMD`) → `40` degC; Thermal disturbance (`DISTURBANCE:CMD`) → `-0.3` degC/s; Proportional gain Kp (`KP:CMD`) → `8` %/degC; Integral gain Ki (`KI:CMD`) → `0.6` %/(degC*s)

**Observe for 60 s:** At the same setpoint, cooling requires about 15 percentage points more heater at equilibrium.

**Save:** Click **Save my run → Open my result**. Find this family's readbacks and request log, note your values and the displayed directory. Save before changing the next preset.

### Why this model behaves this way

```text
e=SP-T; u=clip(Kp*e+integral,0,100) percent; integral+=Ki*e*dt only when unsaturated or error drives inward, bounded 0..100; Tnext=22+(T-22)*exp(-dt/25)+(2*u/100+disturbance)*25*(1-exp(-dt/25)).
```

Ambient 22 degC, time constant 25 s, full-heater gain 2 degC/s, heater only (no active cooling), setpoint 22..65 degC; disturbance -0.5..0.5 degC/s. Temperature is clipped to -20..90 degC as a simulation bound. PI defaults Kp=8 percent/degC, Ki=0.6 percent/(degC*s). No tuning or safety claim applies to hardware.

| Named control | Allowed range | Unit |
| --- | --- | --- |
| Temperature setpoint (`SETPOINT:CMD`) | 22 … 65 | degC |
| Thermal disturbance (`DISTURBANCE:CMD`) | -0.5 … 0.5 | degC/s |
| Proportional gain Kp (`KP:CMD`) | 1 … 30 | %/degC |
| Integral gain Ki (`KI:CMD`) | 0 … 5 | %/(degC*s) |

| Readback/status PV | Unit | Type |
| --- | --- | --- |
| `MODE` |  | string |
| `CONNECTED` |  | int |
| `OUTPUT:ENABLED` |  | int |
| `STOP:ACK` |  | int |
| `QUALITY` |  | string |
| `DATA:AGE` | s | float |
| `TIMESTAMP` | s | float |
| `HEARTBEAT` |  | int |
| `ERROR:TEXT` |  | string |
| `SETPOINT:ACK` | degC | float |
| `TEMP:RB` | degC | float |
| `HEATER:RB` | % | float |
| `ERROR:RB` | degC | float |
| `INTEGRAL:RB` | % | float |

### Finish and check the result

Complete/save the next goal first when it explicitly requires retained state (T1→T2, or the T1→T3 comparison). Otherwise, after saving, click **STOP outputs**. Wait for `OUTPUT:ENABLED=0` and a new `STOP:ACK`. Supply voltage/current and heater output go to zero. Vacuum pump/valve/flow acknowledgements go to zero; pressure relaxes according to the model. Thermal temperature is retained and passively cools; STOP is not an instant reset to ambient. Click **Stop simulation**. Reopening `report.html` does not start an IOC or replay commands. **Reopen saved run** opens a read-only recorded view.

For a fresh initial state, stop the simulation and start it again. Merely changing a preset does not reset the plant. Same-family changes retain model state; changing family sends STOP to all families. After any STOP/fault/restart, enable explicitly before applying settings.

### If the trend differs

Check **SIM**, connected/fresh quality and elapsed observation time. Confirm **Enable outputs** preceded **Apply preset**. A request/ACK is different from a calculated plant readback. Check the initial-state instruction above; e.g. a ramp from an existing voltage differs from a ramp from zero. Retain failure text and save evidence, then stop. The fault selector offers normal/freeze/disconnect exercises; clearing a fault leaves outputs disabled and does not replay old requests.

These are authored, bounded software models exposed by actual localhost CA. Their equations and numerical expectations do not validate a real chamber, supply, heater, sensor, protocol driver, wiring or interlock. The vacuum model uses virtual process addresses only; it supplies no physical WAGO register mapping.

[Return to all experiments](<../../site/more-examples_en.html>) · [Other language](<../../site/lab-practice_thermal_zh.html>)

### Source and update record

Manual ID: `lab-thermal`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `epics_lab/lab_ioc.py`
- `epics_lab/lab_models.py`
- `epics_lab/lab_ui.py`
- `examples/lab_sim.json`
- `tools/build_more_examples.py`
- `tools/manual_content.py`

## 53. Vacuum cycle: pump, leak, gas and recovery {#manual-project-vacuum_cycle}

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

### Set up and start this project

Open **Start_Lab_Studio.command** in the release folder. Select this project's sidebar card and QUICK or FULL profile. Click **Start simulation**, wait for connected fresh SIM data, then **Enable outputs → Run experiment**. Do not change Manual controls during a guided sequence. Use the Installation manual if the environment is missing. The program never automatically selects hardware.

### Vacuum cycle  pump  leak  gas and recovery

Record a complete pressure response and show how a leak differs from a controlled gas load.

Select project **Vacuum cycle: pump, leak, gas and recovery** and the required profile. Project ID is `vacuum_cycle`; family is `VACUUM`. Nominal holds total **QUICK 17 s / FULL 34 s**, plus acknowledgements, settling and final STOP confirmation.

**Initial state.** Start a fresh simulation for the reference 0.001 mbar starting pressure; the recorded actual starting value is retained.

1. Start the simulation and select this project/profile. Confirm connected, fresh SIM data and its initial condition.
2. Click **Enable outputs → Run experiment**. The project never enables outputs on your behalf. It sends each phase's settings, waits for acknowledgement and records unique source samples.
3. Observe the phases below without changing manual controls. Compare the curve, units, phase state and numerical observations.
4. A terminal **COMPLETED** state requires disabled outputs and a new STOP acknowledgement. A fault/cancel enters **STOPPING**, then **FAILED** or **CANCELLED** after confirmation. Save the actual terminal or partial state.
5. Click **Save experiment → Open report** and find this project's phase table, CSV, SVG and integrity manifest.

| Phase | Named PV suffix and request | Hold QUICK FULL in s |
| --- | --- | --- |
| 1 Pump down | `PUMP:CMD`=1 ; `VALVE:CMD`=0 ; `FLOW:CMD`=0 sccm; `LEAK:CMD`=0 mbar | 4 / 8 |
| 2 Inject a leak | `PUMP:CMD`=1 ; `VALVE:CMD`=0 ; `FLOW:CMD`=0 sccm; `LEAK:CMD`=0.003 mbar | 3 / 6 |
| 3 Recover from leak | `PUMP:CMD`=1 ; `VALVE:CMD`=0 ; `FLOW:CMD`=0 sccm; `LEAK:CMD`=0 mbar | 3 / 6 |
| 4 Admit 2 sccm gas | `PUMP:CMD`=1 ; `VALVE:CMD`=1 ; `FLOW:CMD`=2 sccm; `LEAK:CMD`=0 mbar | 3 / 6 |
| 5 Close valve and recover | `PUMP:CMD`=1 ; `VALVE:CMD`=0 ; `FLOW:CMD`=0 sccm; `LEAK:CMD`=0 mbar | 4 / 8 |

Pumping approaches 1e-6 mbar. A 0.003 mbar leak approaches 0.003001 mbar; 2 sccm admitted gas approaches 0.002001 mbar. Recovery closes the valve and removes the leak while pumping.

PV prefix is `TRAIN:SIM:LAB:VACUUM:`. The following suffixes are the recorded observables.

| Observation | PV suffix | Unit |
| --- | --- | --- |
| Pressure | `PRESSURE:RB` | mbar |
| Accepted flow | `FLOW:ACK` | sccm |
| Pump state | `PUMP:ACK` | 1 |
| Valve state | `VALVE:ACK` | 1 |

The pressure model has a 1 s time constant. With pump on, the base equilibrium is $10^{-6}$ mbar. Valve state $v$ is 0 or 1; $F$ is flow in sccm and $L$ is the added leak pressure in mbar.

$$P(t)=P_{\infty}+[P(0)-P_{\infty}]e^{-t/\tau},\qquad P_{\infty}=P_{\mathrm{base}}+10^{-3}Fv+L.$$

Synthetic 1 s time constant; flow 0..10 sccm; leak 0..0.01 mbar is an added equilibrium-pressure disturbance. No chamber volume, real pumping speed or WAGO register map is inferred.

Synthetic readbacks from Studio's localhost CA worker; no physical device validation. The controller itself receives snapshots and does not create a transport.

A phase must satisfy both its wall-clock hold and the elapsed timestamps of observed source samples. Cached data cannot complete the source hold. In `project-points.csv`, `hold_s` records wall time and `source_hold_s` records source exposure; the corresponding JSON field is `source_hold_duration_s`. Nominal holds are minimum observation windows; acknowledgements, settling and communication add to the actual run duration.

### Save and interpret the complete result

Save before changing the project or restarting the simulation. Always use the exact directory displayed by Studio under `outputs/studio-<project-id>-YYYYMMDD-HHMMSS-microseconds/`. Keep the whole folder together so its configuration, recorded samples, command/event records, phase summary, plots and integrity hashes remain associated.

| Saved file | Use |
| --- | --- |
| `project-report.html` | Main Studio report opened by Open report |
| `project-results.json` | Project state, profile, phase observations and stop confirmation |
| `project-points.csv` | Phase or plateau sample means and actual final values |
| `project-trace.csv` | Full unique source samples with time, quality and units |
| `project-trend.svg` | Editable plots derived from recorded samples |
| `project-events.jsonl` | Project transition and failure events |
| `project-manifest.json` | Derived file hashes bound to the raw bundle manifest and project definition |
| `manifest.json` and `report.html` | Raw bundle integrity manifest and general scalar report |

CSV supports numerical inspection and SVG supports editable plots. Retain the raw JSONL files and their manifest alongside these derived project files.

Record project ID, QUICK or FULL profile, actual initial values, completed phases, duration, quality and final status. Reported plateau means must come from recorded simulator samples after the phase's settling/hold conditions; nominal setpoints are not measured plateaus. A cancelled, failed or stopped partial run must retain that state in its report.

A completed sequence may stop outputs before saving. Its final voltage, heater, pump or valve acknowledgement can therefore be zero. Compare the earlier phase samples, recorded ranges and phase results, not only the final card. Stopped thermal models retain temperature and cool passively; STOP does not instantly reset them to 22 degC.

Use **Reopen** to inspect a previous result. Reopening must not enable outputs, run a sequence, or replay commands. Read-only records cannot be saved as if they were new live experiments. Start a new simulation for a new experiment. Keep the original result unchanged.

### Troubleshoot one failure at a time

| Symptom | Next action and expected recovery |
| --- | --- |
| No window | Run the exact interpreter command above and retain Terminal error text; confirm current folder and imports |
| Address already in use | Close the laboratory instance you started; one owner is allowed on 6074/6075. Do not kill an unidentified process |
| Disconnected or stale source | Preserve the failure text, STOP all, check the connection and restart the owned simulation; re-enable explicitly |
| Run refuses to start | Read the initial-state condition, output permission, profile and quality; thermal projects need a fresh ambient start |
| Request differs from readback | Check ACK, units, current limit, ramp rate and elapsed phase time; a supply in CC can correctly read below the voltage request |
| A phase times out | Save the failed/partial record, inspect its command acknowledgement and source samples, then stop and retry from documented initial conditions |
| Save fails | Check mounted PSSD, writable directory and free space; retain the error and retry to a new directory |
| Report does not open | Use the displayed saved directory in Finder and open `project-report.html`; the raw scalar report is `report.html`. Do not assume a missing report was saved |
| Chinese glyphs missing in an export | Use the project's font configuration and bundled renderer; preserve the failed render and review the new file's final pages |

Do not clear an injected fault and assume that old requests should replay. The recovery path leaves outputs disabled until explicit enable. Do not replace a failure with an unqualified PASS because a later independent run succeeded.

### Prepare a separately verified physical experiment

Studio currently supplies synthetic process models. Before adding a physical backend, complete a device-specific commissioning record and approve its measured limits. Keep physical mode and PV prefixes separate from simulation, preserve one connection owner, and begin with a verified low-energy input/output pair.

| Required fact or test | Current status and required evidence |
| --- | --- |
| Device manufacturer model revision serial | UNVERIFIED; record label photographs and exact manuals |
| Supply and logic levels protective limits | UNVERIFIED; verify specifications and measure before connection |
| Connector pin and signal direction | UNVERIFIED; create an exact-model drawing and wire table; no pins are inferred here |
| Driver stages grounds isolation interlocks | UNVERIFIED; review actual circuit and fail-safe behavior |
| WAGO controller ordered terminals process image | UNVERIFIED; establish register numbering, signedness, scale and bit/word order for that stack |
| I2C SPI UART bus addresses and conflicts | UNVERIFIED; inventory every connected device and allocate resources |
| Readback meaning and calibration | UNVERIFIED; distinguish device echo from independent measured feedback |
| STOP timeout disconnect restart behavior | UNVERIFIED; observe actual safe states with the operator and retain measurements |

The software connection diagrams above cannot authorize wiring or establish a safety, medical or high-voltage capability. Archive the physical acceptance record separately from simulator runs. The [41 kit practice guides](<../../site/more-examples_en.html>) remain available for further virtual lessons; use their source-case references only after checking exact physical identities.

### Source and update record

Manual ID: `project-vacuum_cycle`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `Start_Lab_Studio.command`
- `docs/content/STUDIO_SETUP_EN.md`
- `epics_lab/lab_models.py`
- `epics_lab/projects.py`
- `epics_lab/studio.py`
- `tools/build_studio_manuals.py`
- `tools/manual_content.py`

## 54. Voltage and current sweep with measured plateaus {#manual-project-supply_sweep}

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

### Set up and start this project

Open **Start_Lab_Studio.command** in the release folder. Select this project's sidebar card and QUICK or FULL profile. Click **Start simulation**, wait for connected fresh SIM data, then **Enable outputs → Run experiment**. Do not change Manual controls during a guided sequence. Use the Installation manual if the environment is missing. The program never automatically selects hardware.

### Voltage and current sweep with measured plateaus

Sweep a 10 ohm load through CV and CC regulation, average actual readbacks at each stable plateau, then compare a higher current limit.

Select project **Voltage and current sweep with measured plateaus** and the required profile. Project ID is `supply_sweep`; family is `SUPPLY`. Nominal holds total **QUICK 9 s / FULL 27 s**, plus acknowledgements, settling and final STOP confirmation.

**Initial state.** The first phase commands zero volts. The simulated ramp stays 10 V/s; no model time acceleration is used.

1. Start the simulation and select this project/profile. Confirm connected, fresh SIM data and its initial condition.
2. Click **Enable outputs → Run experiment**. The project never enables outputs on your behalf. It sends each phase's settings, waits for acknowledgement and records unique source samples.
3. Observe the phases below without changing manual controls. Compare the curve, units, phase state and numerical observations.
4. A terminal **COMPLETED** state requires disabled outputs and a new STOP acknowledgement. A fault/cancel enters **STOPPING**, then **FAILED** or **CANCELLED** after confirmation. Save the actual terminal or partial state.
5. Click **Save experiment → Open report** and find this project's phase table, CSV, SVG and integrity manifest.

| Phase | Named PV suffix and request | Hold QUICK FULL in s |
| --- | --- | --- |
| 1 Zero-volt baseline | `LOAD:OHM`=10 ohm; `CURRENT:LIMIT`=0.4 A; `RAMP:RATE`=10 V/s; `VOLTAGE:CMD`=0 V | 1 / 3 |
| 2 Request 2 V at 0.4 A limit | `LOAD:OHM`=10 ohm; `CURRENT:LIMIT`=0.4 A; `RAMP:RATE`=10 V/s; `VOLTAGE:CMD`=2 V | 1 / 3 |
| 3 Request 4 V at 0.4 A limit | `LOAD:OHM`=10 ohm; `CURRENT:LIMIT`=0.4 A; `RAMP:RATE`=10 V/s; `VOLTAGE:CMD`=4 V | 1 / 3 |
| 4 Request 6 V at 0.4 A limit | `LOAD:OHM`=10 ohm; `CURRENT:LIMIT`=0.4 A; `RAMP:RATE`=10 V/s; `VOLTAGE:CMD`=6 V | 1 / 3 |
| 5 Request 8 V at 0.4 A limit | `LOAD:OHM`=10 ohm; `CURRENT:LIMIT`=0.4 A; `RAMP:RATE`=10 V/s; `VOLTAGE:CMD`=8 V | 1 / 3 |
| 6 Request 10 V at 0.4 A limit | `LOAD:OHM`=10 ohm; `CURRENT:LIMIT`=0.4 A; `RAMP:RATE`=10 V/s; `VOLTAGE:CMD`=10 V | 1 / 3 |
| 7 Raise limit to 0.8 A | `LOAD:OHM`=10 ohm; `CURRENT:LIMIT`=0.8 A; `RAMP:RATE`=10 V/s; `VOLTAGE:CMD`=10 V | 1 / 3 |
| 8 Return to 6 V in CV | `LOAD:OHM`=10 ohm; `CURRENT:LIMIT`=0.8 A; `RAMP:RATE`=10 V/s; `VOLTAGE:CMD`=6 V | 1 / 3 |
| 9 Return to zero | `LOAD:OHM`=10 ohm; `CURRENT:LIMIT`=0.8 A; `RAMP:RATE`=10 V/s; `VOLTAGE:CMD`=0 V | 1 / 3 |

At 0.4 A limit and 10 ohm, 2 V gives 0.2 A; requests above 4 V plateau at about 4 V/0.4 A. Raising the limit to 0.8 A permits about 8 V/0.8 A for a 10 V request. Accepted request and calculated readback remain separate.

PV prefix is `TRAIN:SIM:LAB:SUPPLY:`. The following suffixes are the recorded observables.

| Observation | PV suffix | Unit |
| --- | --- | --- |
| Accepted voltage request | `VOLTAGE:ACK` | V |
| Voltage readback | `VOLTAGE:RB` | V |
| Current readback | `CURRENT:RB` | A |
| Power readback | `POWER:RB` | W |
| Regulation | `REGULATION` | 1 |

Supply plateaus use actual samples after the ramp settles within 0.03 V and 0.003 A of the calculated target for 0.4 s. Then the phase holds for QUICK 1 s or FULL 3 s and collects at least three unique source samples. Thus nine one-second QUICK holds do not imply a nine-second total run.

$$V_{\mathrm{target}}=\min(V_{\mathrm{set}},I_{\mathrm{limit}}R),\qquad I=V/R,\qquad P=VI,\qquad |\Delta V|\le r\Delta t.$$

For 10 ohm at 0.4 A, the clamp is 4 V and 1.6 W. At 0.8 A it becomes 8 V and 6.4 W. These are calculated model expectations; the report's plateau means are obtained from samples. CV/CC indicate model regulation, not verification of a physical supply.

Ideal resistive load 1..1000 ohm, 0..30 V, 0.01..3 A; slew 0.05..30 V/s. Lower current limits clamp immediately. CV/CC are calculated model states. No high voltage, inductance, SCPI model or hardware readback is represented.

Synthetic readbacks from Studio's localhost CA worker; no physical device validation. The controller itself receives snapshots and does not create a transport.

A phase must satisfy both its wall-clock hold and the elapsed timestamps of observed source samples. Cached data cannot complete the source hold. In `project-points.csv`, `hold_s` records wall time and `source_hold_s` records source exposure; the corresponding JSON field is `source_hold_duration_s`. Nominal holds are minimum observation windows; acknowledgements, settling and communication add to the actual run duration.

### Save and interpret the complete result

Save before changing the project or restarting the simulation. Always use the exact directory displayed by Studio under `outputs/studio-<project-id>-YYYYMMDD-HHMMSS-microseconds/`. Keep the whole folder together so its configuration, recorded samples, command/event records, phase summary, plots and integrity hashes remain associated.

| Saved file | Use |
| --- | --- |
| `project-report.html` | Main Studio report opened by Open report |
| `project-results.json` | Project state, profile, phase observations and stop confirmation |
| `project-points.csv` | Phase or plateau sample means and actual final values |
| `project-trace.csv` | Full unique source samples with time, quality and units |
| `project-trend.svg` | Editable plots derived from recorded samples |
| `project-events.jsonl` | Project transition and failure events |
| `project-manifest.json` | Derived file hashes bound to the raw bundle manifest and project definition |
| `manifest.json` and `report.html` | Raw bundle integrity manifest and general scalar report |

CSV supports numerical inspection and SVG supports editable plots. Retain the raw JSONL files and their manifest alongside these derived project files.

Record project ID, QUICK or FULL profile, actual initial values, completed phases, duration, quality and final status. Reported plateau means must come from recorded simulator samples after the phase's settling/hold conditions; nominal setpoints are not measured plateaus. A cancelled, failed or stopped partial run must retain that state in its report.

A completed sequence may stop outputs before saving. Its final voltage, heater, pump or valve acknowledgement can therefore be zero. Compare the earlier phase samples, recorded ranges and phase results, not only the final card. Stopped thermal models retain temperature and cool passively; STOP does not instantly reset them to 22 degC.

Use **Reopen** to inspect a previous result. Reopening must not enable outputs, run a sequence, or replay commands. Read-only records cannot be saved as if they were new live experiments. Start a new simulation for a new experiment. Keep the original result unchanged.

### Troubleshoot one failure at a time

| Symptom | Next action and expected recovery |
| --- | --- |
| No window | Run the exact interpreter command above and retain Terminal error text; confirm current folder and imports |
| Address already in use | Close the laboratory instance you started; one owner is allowed on 6074/6075. Do not kill an unidentified process |
| Disconnected or stale source | Preserve the failure text, STOP all, check the connection and restart the owned simulation; re-enable explicitly |
| Run refuses to start | Read the initial-state condition, output permission, profile and quality; thermal projects need a fresh ambient start |
| Request differs from readback | Check ACK, units, current limit, ramp rate and elapsed phase time; a supply in CC can correctly read below the voltage request |
| A phase times out | Save the failed/partial record, inspect its command acknowledgement and source samples, then stop and retry from documented initial conditions |
| Save fails | Check mounted PSSD, writable directory and free space; retain the error and retry to a new directory |
| Report does not open | Use the displayed saved directory in Finder and open `project-report.html`; the raw scalar report is `report.html`. Do not assume a missing report was saved |
| Chinese glyphs missing in an export | Use the project's font configuration and bundled renderer; preserve the failed render and review the new file's final pages |

Do not clear an injected fault and assume that old requests should replay. The recovery path leaves outputs disabled until explicit enable. Do not replace a failure with an unqualified PASS because a later independent run succeeded.

### Prepare a separately verified physical experiment

Studio currently supplies synthetic process models. Before adding a physical backend, complete a device-specific commissioning record and approve its measured limits. Keep physical mode and PV prefixes separate from simulation, preserve one connection owner, and begin with a verified low-energy input/output pair.

| Required fact or test | Current status and required evidence |
| --- | --- |
| Device manufacturer model revision serial | UNVERIFIED; record label photographs and exact manuals |
| Supply and logic levels protective limits | UNVERIFIED; verify specifications and measure before connection |
| Connector pin and signal direction | UNVERIFIED; create an exact-model drawing and wire table; no pins are inferred here |
| Driver stages grounds isolation interlocks | UNVERIFIED; review actual circuit and fail-safe behavior |
| WAGO controller ordered terminals process image | UNVERIFIED; establish register numbering, signedness, scale and bit/word order for that stack |
| I2C SPI UART bus addresses and conflicts | UNVERIFIED; inventory every connected device and allocate resources |
| Readback meaning and calibration | UNVERIFIED; distinguish device echo from independent measured feedback |
| STOP timeout disconnect restart behavior | UNVERIFIED; observe actual safe states with the operator and retain measurements |

The software connection diagrams above cannot authorize wiring or establish a safety, medical or high-voltage capability. Archive the physical acceptance record separately from simulator runs. The [41 kit practice guides](<../../site/more-examples_en.html>) remain available for further virtual lessons; use their source-case references only after checking exact physical identities.

### Source and update record

Manual ID: `project-supply_sweep`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `Start_Lab_Studio.command`
- `docs/content/STUDIO_SETUP_EN.md`
- `epics_lab/lab_models.py`
- `epics_lab/projects.py`
- `epics_lab/studio.py`
- `tools/build_studio_manuals.py`
- `tools/manual_content.py`

## 55. Thermal step, cooling disturbance and recovery {#manual-project-thermal_response}

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

### Set up and start this project

Open **Start_Lab_Studio.command** in the release folder. Select this project's sidebar card and QUICK or FULL profile. Click **Start simulation**, wait for connected fresh SIM data, then **Enable outputs → Run experiment**. Do not change Manual controls during a guided sequence. Use the Installation manual if the environment is missing. The program never automatically selects hardware.

### Thermal step  cooling disturbance and recovery

Record temperature, setpoint and heater response, compare cooling disturbance, then lower the setpoint using passive cooling.

Select project **Thermal step, cooling disturbance and recovery** and the required profile. Project ID is `thermal_response`; family is `THERMAL`. Nominal holds total **QUICK 56 s / FULL 245 s**, plus acknowledgements, settling and final STOP confirmation.

**Initial state.** Restart the simulation before this project: starting temperature must be 21.5..22.5 degC. Explicitly enable outputs before Run experiment.

1. Start the simulation and select this project/profile. Confirm connected, fresh SIM data and its initial condition.
2. Click **Enable outputs → Run experiment**. The project never enables outputs on your behalf. It sends each phase's settings, waits for acknowledgement and records unique source samples.
3. Observe the phases below without changing manual controls. Compare the curve, units, phase state and numerical observations.
4. A terminal **COMPLETED** state requires disabled outputs and a new STOP acknowledgement. A fault/cancel enters **STOPPING**, then **FAILED** or **CANCELLED** after confirmation. Save the actual terminal or partial state.
5. Click **Save experiment → Open report** and find this project's phase table, CSV, SVG and integrity manifest.

| Phase | Named PV suffix and request | Hold QUICK FULL in s |
| --- | --- | --- |
| 1 Record ambient baseline | `SETPOINT:CMD`=22 degC; `DISTURBANCE:CMD`=0 degC/s; `KP:CMD`=8 %/degC; `KI:CMD`=0.6 %/(degC*s) | 2 / 5 |
| 2 Step to 40 degC | `SETPOINT:CMD`=40 degC; `DISTURBANCE:CMD`=0 degC/s; `KP:CMD`=8 %/degC; `KI:CMD`=0.6 %/(degC*s) | 15 / 60 |
| 3 Apply cooling disturbance | `SETPOINT:CMD`=40 degC; `DISTURBANCE:CMD`=-0.3 degC/s; `KP:CMD`=8 %/degC; `KI:CMD`=0.6 %/(degC*s) | 12 / 60 |
| 4 Remove cooling disturbance | `SETPOINT:CMD`=40 degC; `DISTURBANCE:CMD`=0 degC/s; `KP:CMD`=8 %/degC; `KI:CMD`=0.6 %/(degC*s) | 12 / 60 |
| 5 Lower setpoint to 30 degC | `SETPOINT:CMD`=30 degC; `DISTURBANCE:CMD`=0 degC/s; `KP:CMD`=8 %/degC; `KI:CMD`=0.6 %/(degC*s) | 15 / 60 |

FULL holds each response for 60 s: the 40 degC equilibrium uses about 36% heater; -0.3 degC/s cooling needs about 51%; removing it returns toward 36%; 30 degC uses about 16%. QUICK records transient responses and does not claim equilibrium.

PV prefix is `TRAIN:SIM:LAB:THERMAL:`. The following suffixes are the recorded observables.

| Observation | PV suffix | Unit |
| --- | --- | --- |
| Accepted setpoint | `SETPOINT:ACK` | degC |
| Temperature | `TEMP:RB` | degC |
| Heater output | `HEATER:RB` | % |
| Temperature error | `ERROR:RB` | degC |

Start a new model near 22 degC. The plant only heats; a lower setpoint uses passive cooling. With heater effort $u$ in percent and disturbance $d$ in degC/s, the continuous model represented by the exact discrete update is

$$\frac{dT}{dt}=-\frac{T-22}{25}+2\frac{u}{100}+d,\qquad u=\operatorname{clip}(K_p(SP-T)+J,0,100).$$

PI integral $J$ updates only when unsaturated or when the error drives inward, with bounds 0 to 100 percent. At equilibrium $u=2(T-22)-50d$ percent: 40 degC needs 36%; adding $d=-0.3$ needs 51%, a 15 percentage-point increase; 30 degC needs 16%. QUICK's transient trace is not an equilibrium test.

Ambient 22 degC, time constant 25 s, full-heater gain 2 degC/s, heater only (no active cooling), setpoint 22..65 degC; disturbance -0.5..0.5 degC/s. Temperature is clipped to -20..90 degC as a simulation bound. PI defaults Kp=8 percent/degC, Ki=0.6 percent/(degC*s). No tuning or safety claim applies to hardware.

Synthetic readbacks from Studio's localhost CA worker; no physical device validation. The controller itself receives snapshots and does not create a transport.

A phase must satisfy both its wall-clock hold and the elapsed timestamps of observed source samples. Cached data cannot complete the source hold. In `project-points.csv`, `hold_s` records wall time and `source_hold_s` records source exposure; the corresponding JSON field is `source_hold_duration_s`. Nominal holds are minimum observation windows; acknowledgements, settling and communication add to the actual run duration.

### Save and interpret the complete result

Save before changing the project or restarting the simulation. Always use the exact directory displayed by Studio under `outputs/studio-<project-id>-YYYYMMDD-HHMMSS-microseconds/`. Keep the whole folder together so its configuration, recorded samples, command/event records, phase summary, plots and integrity hashes remain associated.

| Saved file | Use |
| --- | --- |
| `project-report.html` | Main Studio report opened by Open report |
| `project-results.json` | Project state, profile, phase observations and stop confirmation |
| `project-points.csv` | Phase or plateau sample means and actual final values |
| `project-trace.csv` | Full unique source samples with time, quality and units |
| `project-trend.svg` | Editable plots derived from recorded samples |
| `project-events.jsonl` | Project transition and failure events |
| `project-manifest.json` | Derived file hashes bound to the raw bundle manifest and project definition |
| `manifest.json` and `report.html` | Raw bundle integrity manifest and general scalar report |

CSV supports numerical inspection and SVG supports editable plots. Retain the raw JSONL files and their manifest alongside these derived project files.

Record project ID, QUICK or FULL profile, actual initial values, completed phases, duration, quality and final status. Reported plateau means must come from recorded simulator samples after the phase's settling/hold conditions; nominal setpoints are not measured plateaus. A cancelled, failed or stopped partial run must retain that state in its report.

A completed sequence may stop outputs before saving. Its final voltage, heater, pump or valve acknowledgement can therefore be zero. Compare the earlier phase samples, recorded ranges and phase results, not only the final card. Stopped thermal models retain temperature and cool passively; STOP does not instantly reset them to 22 degC.

Use **Reopen** to inspect a previous result. Reopening must not enable outputs, run a sequence, or replay commands. Read-only records cannot be saved as if they were new live experiments. Start a new simulation for a new experiment. Keep the original result unchanged.

### Troubleshoot one failure at a time

| Symptom | Next action and expected recovery |
| --- | --- |
| No window | Run the exact interpreter command above and retain Terminal error text; confirm current folder and imports |
| Address already in use | Close the laboratory instance you started; one owner is allowed on 6074/6075. Do not kill an unidentified process |
| Disconnected or stale source | Preserve the failure text, STOP all, check the connection and restart the owned simulation; re-enable explicitly |
| Run refuses to start | Read the initial-state condition, output permission, profile and quality; thermal projects need a fresh ambient start |
| Request differs from readback | Check ACK, units, current limit, ramp rate and elapsed phase time; a supply in CC can correctly read below the voltage request |
| A phase times out | Save the failed/partial record, inspect its command acknowledgement and source samples, then stop and retry from documented initial conditions |
| Save fails | Check mounted PSSD, writable directory and free space; retain the error and retry to a new directory |
| Report does not open | Use the displayed saved directory in Finder and open `project-report.html`; the raw scalar report is `report.html`. Do not assume a missing report was saved |
| Chinese glyphs missing in an export | Use the project's font configuration and bundled renderer; preserve the failed render and review the new file's final pages |

Do not clear an injected fault and assume that old requests should replay. The recovery path leaves outputs disabled until explicit enable. Do not replace a failure with an unqualified PASS because a later independent run succeeded.

### Prepare a separately verified physical experiment

Studio currently supplies synthetic process models. Before adding a physical backend, complete a device-specific commissioning record and approve its measured limits. Keep physical mode and PV prefixes separate from simulation, preserve one connection owner, and begin with a verified low-energy input/output pair.

| Required fact or test | Current status and required evidence |
| --- | --- |
| Device manufacturer model revision serial | UNVERIFIED; record label photographs and exact manuals |
| Supply and logic levels protective limits | UNVERIFIED; verify specifications and measure before connection |
| Connector pin and signal direction | UNVERIFIED; create an exact-model drawing and wire table; no pins are inferred here |
| Driver stages grounds isolation interlocks | UNVERIFIED; review actual circuit and fail-safe behavior |
| WAGO controller ordered terminals process image | UNVERIFIED; establish register numbering, signedness, scale and bit/word order for that stack |
| I2C SPI UART bus addresses and conflicts | UNVERIFIED; inventory every connected device and allocate resources |
| Readback meaning and calibration | UNVERIFIED; distinguish device echo from independent measured feedback |
| STOP timeout disconnect restart behavior | UNVERIFIED; observe actual safe states with the operator and retain measurements |

The software connection diagrams above cannot authorize wiring or establish a safety, medical or high-voltage capability. Archive the physical acceptance record separately from simulator runs. The [41 kit practice guides](<../../site/more-examples_en.html>) remain available for further virtual lessons; use their source-case references only after checking exact physical identities.

### Source and update record

Manual ID: `project-thermal_response`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `Start_Lab_Studio.command`
- `docs/content/STUDIO_SETUP_EN.md`
- `epics_lab/lab_models.py`
- `epics_lab/projects.py`
- `epics_lab/studio.py`
- `tools/build_studio_manuals.py`
- `tools/manual_content.py`

## 56. VACOM ATMIGRAF 100 pressure readout through Ethernet-RS232 bridge {#manual-server-mrtof_pressure}

Manual edition 2026-10-25.1. This edition is a source-audited future-integration guide. Actual isolated tests, exported-page review and physical commissioning are independent evidence classes.

### What this integration does

Read pressure from the VACOM ATMIGRAF 100 through a serial server; no pressure-control output is implemented.

The target namespace is `TRAIN:SIM:LEGACY:MRTOF_PRESSURE:`. This replacement namespace identifies future fixtures; it does not mean an IOC for this family is already implemented.

### Get one useful result first

Open the release simulator with `Start_Lab_Studio.command`, run the relevant supply/vacuum/thermal project and open the saved report. Then run the static/macro checks below. This provides a repeatable learning result while the physical adapter remains gated.

[Zero-to-one EPICS installation](<future-installation_EN.md>) · [Equipment and supplier guide](<purchasing_EN.md>)

### Source entry files and dependencies

| Item | Observed source value |
|---|---|
| Files | 4 |
| Direct record definitions | 1 |
| Substitution rows including historical variants | 0 |
| Interface | TCP serial server -\> RS232 VACOM binary frame/ASCII payload |
| Required dependencies | EPICS Base; asyn; StreamDevice |
| Current hardware evidence | NOT PERFORMED |

Inspect these entry files as text; do not execute them:

- `mrtof_pressure/moxa-mrtof-pressure_start.cmd`

### Complete local source list

Paths are relative to the nominated epics-servers-main source. Full hashes are in the inventory; the prefixes below are convenient cross-checks. Source licences are unestablished, so this guide does not redistribute raw legacy source.

| File | SHA-256 prefix |
|---|---|
| mrtof_pressure/manual_atmigraf100_en.pdf | 1e8425225aa5083b |
| mrtof_pressure/moxa-mrtof-pressure.db | d89458a412ed47bb |
| mrtof_pressure/moxa-mrtof-pressure.proto | 2b3182f5bc8db6fa |
| mrtof_pressure/moxa-mrtof-pressure_start.cmd | 889442033889c851 |

### Device-specific interpretation and repairs

1. The source protocol sends a 24 byte binary request and matches a fixed reply header followed by `%f`. Check complete framing, payload length, checksum/status and units against the exact controller manual before accepting a number.

2. The `.db` selects a 2 second scan and mbar. The `.proto` sets ReplyTimeout=300 ms and ReadTimeout=100 ms. These are observed settings, not measured latency limits.

3. Keep binary data binary. Do not append text terminators, convert control bytes to printable escape strings or apply a generic Pfeiffer PR1 protocol.

4. Local fixture cases: valid pressure, truncated header, wrong command/channel, invalid status, partial frame, delayed old response and disconnect. Every malformed/status-error frame must invalidate freshness rather than retaining GOOD.

### What is ready, missing or recovered

Original source: No substitution-file expansion applies.

Read-only recovered-template candidate: No substitution-file expansion applies.

Disconnected profile: `integration/profiles/mrtof_pressure.json` — `PASS`, 1 future contract names; read/write operations explicitly reject I/O while disconnected. Native driver: BLOCKED; physical device: UNVERIFIED.

Inventory found 1 unresolved load declarations (1 unique targets) and 0 parser findings in this family. External Base/module paths are prerequisites; absent local templates and startup files need recovery or an independently authored replacement.

| Unresolved original target |
|---|
| \<LEGACY_PATH\>/streamApp.dbd |

Recovery review found 19 global-template candidates and 5 HPRF source/patch candidates. All 19 selected global templates matched the compared sibling tree; this is a bounded file comparison, not full-tree identity or an installed-version guarantee.

Recheck the linked receipts after repairs; do not replace a blocked result with a generic pass. Restored template files may differ from the historically installed revision.

[SOURCE_MACRO_CHECK](<../../integration/evidence/SOURCE_MACRO_CHECK.json>) · [SOURCE_MACRO_RECOVERY_CHECK](<../../integration/evidence/SOURCE_MACRO_RECOVERY_CHECK.json>) · [PINNED_ASYN_CHECK](<../../integration/evidence/SOURCE_PINNED_ASYN_CHECK.json>) · [SERVER_PREFLIGHT](<../../integration/evidence/SERVER_PREFLIGHT.json>)

### Equipment identity and connection drawing

Exact ATMIGRAF 100 controller revision, compatible gauge/head, original serial cable/pinout, isolated Ethernet-RS232 server and approved supply. The inherited serial-server name does not identify its model.

The drawing below is a logical interface path, not approved physical wiring. Fill exact model/revision, supply, terminals, common/shield, direction and reviewer before connection.

```text
CA client -> read-only IOC -> StreamDevice -> local serial emulator
                                          -> approved Ethernet/RS232 bridge -> ATMIGRAF 100
```

| Interface | Connection | Verification |
|---|---|---|
| Ethernet | IOC to isolated serial-server/emulator port | Record actual port; source port 4001 is not a universal instrument port |
| RS232 | Approved controller TX/RX/reference via exact cable | Confirm DTE/DCE, connector pinout, baud/parity/flow control |
| Pressure head | Compatible head to controller | Record gauge model, pressure range, gas dependence and calibration |
| Power | Controller and bridge supplies | Verify ratings and isolation separately |

Editable record: [CONNECTION_WORKSHEET.csv](<../../integration/reference/CONNECTION_WORKSHEET.csv>). No terminal numbers or voltage rails are inferred from names.

### Protocol and addressing contract

No Modbus map is present for this family. Use the model-specific byte, VISA or RF contract described above. Where a required process map is absent, establish it from the actual node. Record request, expected complete reply, timeout, framing/status, unit conversion and channel ownership.

### Zero-to-one build and offline check

Run from the release folder. The command below uses the installed official EPICS `msi` macro expander; it does not start an IOC or execute a startup file. Raw expansions remain private and generated summaries are redacted.

```sh
cd /Volumes/PSSD/codex/epics/releases/2026-10-25.1
../../runtime/py312/bin/python -B integration/tools/check_sources.py
../../runtime/py312/bin/python -B integration/tools/check_with_asyn_template.py
../../runtime/py312/bin/python -B integration/tools/preflight_servers.py
```

Expected: the first check preserves original/recovered expanded and blocked counts. The pinned-asyn candidate passes 22/22 macro files. Preflight passes 12 disconnected contracts; it must reject reads/writes. None of these outcomes means all devices PASS. Read this family's rows; another family's pass is not transferable. Original sources are unchanged.

1. Read the future-installation guide; confirm the exact Base/asyn/modbus/StreamDevice or Python dependency chain and architecture.

2. Create a new disabled profile under this project. Substitute the training namespace, local fixture endpoint and explicit finite timeouts; omit production paths, startup values and automatic output restore.

3. Resolve original missing templates using the recovery receipt. Review source hash, macro names, field counts and effective expanded database; repair only in the new working copy.

4. Build a minimal IOC using only the necessary drivers; list registered commands and load a read-only database. Unknown commands/fields or unresolved macros are failures.

5. Attach a local family-specific fake transport and exercise the normal and failure fixtures above. Record CA value, source timestamp, quality, request ID, acknowledgement ID and independently known fixture value.

6. Only after those checks, create a model-specific physical commissioning profile. Keep physical outputs disabled until its worksheet and measured acceptance are complete.

### Physical commissioning acceptance

Use these as acceptance requirements, not completed results. Set numerical tolerances and safe-state deadlines from the actual device specification before the run.

| Case | Required observation | Physical status |
|---|---|---|
| Identity and wiring | Model/revision/serial, ordered terminals, firmware, supply/polarity, cable drawing, range, isolation, reviewer | UNVERIFIED |
| Read-only known input | Compare at least 3 known fixture points with raw+engineering values and approved tolerance | NOT RUN |
| Invalid/stale/disconnect | Quality invalid; dependent new output requests inhibited; no cached GOOD permit | NOT RUN |
| Explicit low energy output | Only after operator enable; measure actual output independently, including clamp/limit | NOT RUN |
| STOP/cancel/timeout | Bounded stop, command queue cleared, inactive state measured; failed confirmation clearly reported | NOT RUN |
| Reconnect/restart/reopen | No reenable, motion, pulse or energizing replay; result reopen read only | NOT RUN |
| Record/rollback | Configuration/source hash, timestamps, sample/command log, independent reference, tolerance, operator/date, previous working profile | NOT RUN |

### Troubleshooting and completion boundary

Unknown IOC command: inspect the executable DBD/registrar/library versions; a template cannot create a missing driver. Missing template: use the source/dependency inventory and recovered candidate receipt. Wrong value: compare raw bytes/registers, status, scaling and independent reference before changing calibration. Repeated timeout: stop writes, inspect physical transport settings and stale state; do not repeat the last output automatically.

Completion of this guide means the family has a traceable integration specification and check path. It does not mean physical support is finished. Retain failed runs, previous working releases and the exact configuration.

### Source and update record

Manual ID: `server-mrtof_pressure`. Full inputs and SHA-256 are recorded in the integration manual catalogue. Rebuild after any source, dependency or evidence change.

[Integration catalogue](<../../integration/MANUAL_CATALOGUE.json>) · [Source audit](<../../integration/SERVER_SOURCE_INVENTORY.json>)

## 57. SPIG RF generator via external hprf driver and VXI-11 {#manual-server-spigrf}

Manual edition 2026-10-25.1. This edition is a source-audited future-integration guide. Actual isolated tests, exported-page review and physical commissioning are independent evidence classes.

### What this integration does

Expose SPIG RF generator state, frequency, amplitude and modulation through an external hprf driver over VXI-11.

The target namespace is `TRAIN:SIM:LEGACY:SPIGRF:`. This replacement namespace identifies future fixtures; it does not mean an IOC for this family is already implemented.

### Get one useful result first

Open the release simulator with `Start_Lab_Studio.command`, run the relevant supply/vacuum/thermal project and open the saved report. Then run the static/macro checks below. This provides a repeatable learning result while the physical adapter remains gated.

[Zero-to-one EPICS installation](<future-installation_EN.md>) · [Equipment and supplier guide](<purchasing_EN.md>)

### Source entry files and dependencies

| Item | Observed source value |
|---|---|
| Files | 3 |
| Direct record definitions | 22 |
| Substitution rows including historical variants | 1 |
| Interface | VXI-11 Ethernet |
| Required dependencies | EPICS Base; asyn; vxi11; external hprf_driver/hprfIOC; missing envPaths-linux |
| Current hardware evidence | NOT PERFORMED |

Inspect these entry files as text; do not execute them:

- `spigrf/st.cmd`

### Complete local source list

Paths are relative to the nominated epics-servers-main source. Full hashes are in the inventory; the prefixes below are convenient cross-checks. Source licences are unestablished, so this guide does not redistribute raw legacy source.

| File | SHA-256 prefix |
|---|---|
| spigrf/hprf.template | 5d130be0f16f02ca |
| spigrf/rf.substitutions | 9134b97b91c0df2e |
| spigrf/st.cmd | ed792bb16286d84c |

### Device-specific interpretation and repairs

1. The source is not a standalone driver: it requires external hprf_driver/hprfIOC plus an environment file. Recover a source candidate with provenance and build it before advertising live support.

2. The substitution specifies0.5 MHz..10 MHz and amplitude 0.050..10.0 as source bounds. Verify whether amplitude is Vpp, Vrms or another quantity and whether the generator assumes 50 ohm or high-impedance load.

3. Several shape/modulation/burst records use asyn-mask forms that require driver-specific interpretation. Validate record links against the recovered driver, not a generic SCPI template.

4. Test output initially OFF, identity query, bounded frequency/amplitude requests, modulation/burst enums, output OFF, delayed replies and restart. Initialisation must not reset or enable RF automatically.

### What is ready, missing or recovered

Original source: 1/1 full substitution files expanded; 0 remain blocked. Macro expansion is not database/driver/hardware validation.

Read-only recovered-template candidate: 1/1 full substitution files expanded; 0 remain blocked. Macro expansion is not database/driver/hardware validation.

New candidate using the recovered templates plus the pinned official asynRecord: 1/1 full files PASS macro expansion. The complete candidate set passes 22/22 files, producing 2788 record definitions. This does not replace the historical 19/22 receipt or establish an installed driver version.

Disconnected profile: `integration/profiles/spigrf.json` — `PASS`, 22 future contract names; read/write operations explicitly reject I/O while disconnected. Native driver: BLOCKED; physical device: UNVERIFIED.

Inventory found 2 unresolved load declarations (2 unique targets) and 0 parser findings in this family. External Base/module paths are prerequisites; absent local templates and startup files need recovery or an independently authored replacement.

| Unresolved original target |
|---|
| \<LEGACY_PATH\>/hprf_driver.dbd |
| envPaths-linux |

Recovery review found 19 global-template candidates and 5 HPRF source/patch candidates. All 19 selected global templates matched the compared sibling tree; this is a bounded file comparison, not full-tree identity or an installed-version guarantee.

Recovered driver source contains model branches: 33120A, 33210A, 33220A, 33250A, 33520B. These are code branches, not identified owned generators. The candidate has not been compiled/loaded by this source audit.

Recheck the linked receipts after repairs; do not replace a blocked result with a generic pass. Restored template files may differ from the historically installed revision.

[SOURCE_MACRO_CHECK](<../../integration/evidence/SOURCE_MACRO_CHECK.json>) · [SOURCE_MACRO_RECOVERY_CHECK](<../../integration/evidence/SOURCE_MACRO_RECOVERY_CHECK.json>) · [PINNED_ASYN_CHECK](<../../integration/evidence/SOURCE_PINNED_ASYN_CHECK.json>) · [SERVER_PREFLIGHT](<../../integration/evidence/SERVER_PREFLIGHT.json>)

### Equipment identity and connection drawing

Identify generator model/firmware, supported VXI-11 or gateway, output impedance, safe dummy termination and measurement probe. A driver model code is not a verified equipment label.

The drawing below is a logical interface path, not approved physical wiring. Fill exact model/revision, supply, terminals, common/shield, direction and reviewer before connection.

```text
CA client -> hprf IOC -> asyn/VXI-11 -> local RF emulator
                                    -> approved generator -> rated dummy load
```

| Interface | Connection | Verification |
|---|---|---|
| Network/GPIB | Single owner to exact generator/gateway | Confirm VXI-11/GPIB capability and address |
| RF output | Rated dummy termination | Confirm impedance, amplitude definition and probe range |
| Trigger/reference | Only verified compatible ports | Confirm levels, polarity and timing; scalar CA does not prove timing |
| Power/interlock | Manufacturer-approved supply/interlock | No amplifier or trap connected in first test |

Editable record: [CONNECTION_WORKSHEET.csv](<../../integration/reference/CONNECTION_WORKSHEET.csv>). No terminal numbers or voltage rails are inferred from names.

### Protocol and addressing contract

No Modbus map is present for this family. Use the model-specific byte, VISA or RF contract described above. Where a required process map is absent, establish it from the actual node. Record request, expected complete reply, timeout, framing/status, unit conversion and channel ownership.

### Zero-to-one build and offline check

Run from the release folder. The command below uses the installed official EPICS `msi` macro expander; it does not start an IOC or execute a startup file. Raw expansions remain private and generated summaries are redacted.

```sh
cd /Volumes/PSSD/codex/epics/releases/2026-10-25.1
../../runtime/py312/bin/python -B integration/tools/check_sources.py
../../runtime/py312/bin/python -B integration/tools/check_with_asyn_template.py
../../runtime/py312/bin/python -B integration/tools/preflight_servers.py
```

Expected: the first check preserves original/recovered expanded and blocked counts. The pinned-asyn candidate passes 22/22 macro files. Preflight passes 12 disconnected contracts; it must reject reads/writes. None of these outcomes means all devices PASS. Read this family's rows; another family's pass is not transferable. Original sources are unchanged.

1. Read the future-installation guide; confirm the exact Base/asyn/modbus/StreamDevice or Python dependency chain and architecture.

2. Create a new disabled profile under this project. Substitute the training namespace, local fixture endpoint and explicit finite timeouts; omit production paths, startup values and automatic output restore.

3. Resolve original missing templates using the recovery receipt. Review source hash, macro names, field counts and effective expanded database; repair only in the new working copy.

4. Build a minimal IOC using only the necessary drivers; list registered commands and load a read-only database. Unknown commands/fields or unresolved macros are failures.

5. Attach a local family-specific fake transport and exercise the normal and failure fixtures above. Record CA value, source timestamp, quality, request ID, acknowledgement ID and independently known fixture value.

6. Only after those checks, create a model-specific physical commissioning profile. Keep physical outputs disabled until its worksheet and measured acceptance are complete.

### Physical commissioning acceptance

Use these as acceptance requirements, not completed results. Set numerical tolerances and safe-state deadlines from the actual device specification before the run.

| Case | Required observation | Physical status |
|---|---|---|
| Identity and wiring | Model/revision/serial, ordered terminals, firmware, supply/polarity, cable drawing, range, isolation, reviewer | UNVERIFIED |
| Read-only known input | Compare at least 3 known fixture points with raw+engineering values and approved tolerance | NOT RUN |
| Invalid/stale/disconnect | Quality invalid; dependent new output requests inhibited; no cached GOOD permit | NOT RUN |
| Explicit low energy output | Only after operator enable; measure actual output independently, including clamp/limit | NOT RUN |
| STOP/cancel/timeout | Bounded stop, command queue cleared, inactive state measured; failed confirmation clearly reported | NOT RUN |
| Reconnect/restart/reopen | No reenable, motion, pulse or energizing replay; result reopen read only | NOT RUN |
| Record/rollback | Configuration/source hash, timestamps, sample/command log, independent reference, tolerance, operator/date, previous working profile | NOT RUN |

### Troubleshooting and completion boundary

Unknown IOC command: inspect the executable DBD/registrar/library versions; a template cannot create a missing driver. Missing template: use the source/dependency inventory and recovered candidate receipt. Wrong value: compare raw bytes/registers, status, scaling and independent reference before changing calibration. Repeated timeout: stop writes, inspect physical transport settings and stale state; do not repeat the last output automatically.

Completion of this guide means the family has a traceable integration specification and check path. It does not mean physical support is finished. Retain failed runs, previous working releases and the exact configuration.

### Source and update record

Manual ID: `server-spigrf`. Full inputs and SHA-256 are recorded in the integration manual catalogue. Rebuild after any source, dependency or evidence change.

[Integration catalogue](<../../integration/MANUAL_CATALOGUE.json>) · [Source audit](<../../integration/SERVER_SOURCE_INVENTORY.json>)

## 58. RBD picoammeter CA server plus separate unverified VISA teslameter probe {#manual-server-teslameter}

Manual edition 2026-10-25.1. This edition is a source-audited future-integration guide. Actual isolated tests, exported-page review and physical commissioning are independent evidence classes.

### What this integration does

Separate an RBD-style picoammeter CA bridge from an unrelated unfinished VISA teslameter probe.

The target namespace is `TRAIN:SIM:LEGACY:TESLAMETER:`. This replacement namespace identifies future fixtures; it does not mean an IOC for this family is already implemented.

### Get one useful result first

Open the release simulator with `Start_Lab_Studio.command`, run the relevant supply/vacuum/thermal project and open the saved report. Then run the static/macro checks below. This provides a repeatable learning result while the physical adapter remains gated.

[Zero-to-one EPICS installation](<future-installation_EN.md>) · [Equipment and supplier guide](<purchasing_EN.md>)

### Source entry files and dependencies

| Item | Observed source value |
|---|---|
| Files | 3 |
| Direct record definitions | 0 |
| Substitution rows including historical variants | 0 |
| Interface | RS232 VISA ASRL, separate TCPIP VISA candidate |
| Required dependencies | Python; pcaspy; numpy; PyVISA; working VISA backend |
| Current hardware evidence | NOT PERFORMED |

No IOC startup file exists in this family. Python bridge entry files or substitute definitions still require an explicitly configured adapter.

### Complete local source list

Paths are relative to the nominated epics-servers-main source. Full hashes are in the inventory; the prefixes below are convenient cross-checks. Source licences are unestablished, so this guide does not redistribute raw legacy source.

| File | SHA-256 prefix |
|---|---|
| teslameter/pcaspy_picoammeter.py | 93e8f681b6c078a6 |
| teslameter/picoammeter.py | 7a4dcc05d00cc245 |
| teslameter/teslaing.py | 7a46155200aca17f |

### Device-specific interpretation and repairs

1. picoammeter.py creates a VISA ResourceManager at import; construction opens a serial resource and changes filter/range/interval. teslaing.py opens a network resource at import. Inspect as text only.

2. The current decoder assumes comma-separated data and a known unit prefix. Test blank/short/malformed rows, unknown units, plain A, signed values and over-range without publishing a plausible stale current.

3. The bridge declares Current and Filter but maps extra Range/Interval setters. Its write return/error handling, queue growth and shutdown need repairs; a running loop is not device acceptance.

4. Use a fake VISA object first. Validate 57600 baud/CRLF only against the exact unit; then verify read-only identity, current conversion, bounded queue, failure alarms, close/STOP and no configuration writes on reopen.

### What is ready, missing or recovered

Original source: No substitution-file expansion applies.

Read-only recovered-template candidate: No substitution-file expansion applies.

Disconnected profile: `integration/profiles/teslameter.json` — `PASS`, 2 future contract names; read/write operations explicitly reject I/O while disconnected. Native driver: BLOCKED; physical device: UNVERIFIED.

Inventory found 0 unresolved load declarations (0 unique targets) and 0 parser findings in this family. External Base/module paths are prerequisites; absent local templates and startup files need recovery or an independently authored replacement.

Recovery review found 19 global-template candidates and 5 HPRF source/patch candidates. All 19 selected global templates matched the compared sibling tree; this is a bounded file comparison, not full-tree identity or an installed-version guarantee.

The declared startup Current=0.001A is a placeholder, not a measured sample. Publish invalid/not-yet-sampled until a complete valid instrument reply arrives.

Recheck the linked receipts after repairs; do not replace a blocked result with a generic pass. Restored template files may differ from the historically installed revision.

[SOURCE_MACRO_CHECK](<../../integration/evidence/SOURCE_MACRO_CHECK.json>) · [SOURCE_MACRO_RECOVERY_CHECK](<../../integration/evidence/SOURCE_MACRO_RECOVERY_CHECK.json>) · [PINNED_ASYN_CHECK](<../../integration/evidence/SOURCE_PINNED_ASYN_CHECK.json>) · [SERVER_PREFLIGHT](<../../integration/evidence/SERVER_PREFLIGHT.json>)

### Equipment identity and connection drawing

Identify actual picoammeter and current range, serial interface/cable, VISA backend and guarded low-current test source. The teslameter model is unverified; do not buy a field probe from this filename.

The drawing below is a logical interface path, not approved physical wiring. Fill exact model/revision, supply, terminals, common/shield, direction and reviewer before connection.

```text
CA client -> serialized picoammeter service -> fake VISA/RS232 resource
                                           -> identified picoammeter -> current fixture
Separate future service -> identified teslameter/probe (not implemented)
```

| Interface | Connection | Verification |
|---|---|---|
| Serial | Exact picoammeter to isolated adapter | Confirm connector, baud and command protocol |
| Current input | Guarded reference source | Confirm input compliance/overload; noHV connection |
| VISA backend | Configured fake resource first | No import-time resource discovery/open |
| Teslameter | Separate identified probe/instrument | No equivalent model established |

Editable record: [CONNECTION_WORKSHEET.csv](<../../integration/reference/CONNECTION_WORKSHEET.csv>). No terminal numbers or voltage rails are inferred from names.

### Protocol and addressing contract

No Modbus map is present for this family. Use the model-specific byte, VISA or RF contract described above. Where a required process map is absent, establish it from the actual node. Record request, expected complete reply, timeout, framing/status, unit conversion and channel ownership.

### Zero-to-one build and offline check

Run from the release folder. The command below uses the installed official EPICS `msi` macro expander; it does not start an IOC or execute a startup file. Raw expansions remain private and generated summaries are redacted.

```sh
cd /Volumes/PSSD/codex/epics/releases/2026-10-25.1
../../runtime/py312/bin/python -B integration/tools/check_sources.py
../../runtime/py312/bin/python -B integration/tools/check_with_asyn_template.py
../../runtime/py312/bin/python -B integration/tools/preflight_servers.py
```

Expected: the first check preserves original/recovered expanded and blocked counts. The pinned-asyn candidate passes 22/22 macro files. Preflight passes 12 disconnected contracts; it must reject reads/writes. None of these outcomes means all devices PASS. Read this family's rows; another family's pass is not transferable. Original sources are unchanged.

1. Read the future-installation guide; confirm the exact Base/asyn/modbus/StreamDevice or Python dependency chain and architecture.

2. Create a new disabled profile under this project. Substitute the training namespace, local fixture endpoint and explicit finite timeouts; omit production paths, startup values and automatic output restore.

3. Resolve original missing templates using the recovery receipt. Review source hash, macro names, field counts and effective expanded database; repair only in the new working copy.

4. Build a minimal IOC using only the necessary drivers; list registered commands and load a read-only database. Unknown commands/fields or unresolved macros are failures.

5. Attach a local family-specific fake transport and exercise the normal and failure fixtures above. Record CA value, source timestamp, quality, request ID, acknowledgement ID and independently known fixture value.

6. Only after those checks, create a model-specific physical commissioning profile. Keep physical outputs disabled until its worksheet and measured acceptance are complete.

### Physical commissioning acceptance

Use these as acceptance requirements, not completed results. Set numerical tolerances and safe-state deadlines from the actual device specification before the run.

| Case | Required observation | Physical status |
|---|---|---|
| Identity and wiring | Model/revision/serial, ordered terminals, firmware, supply/polarity, cable drawing, range, isolation, reviewer | UNVERIFIED |
| Read-only known input | Compare at least 3 known fixture points with raw+engineering values and approved tolerance | NOT RUN |
| Invalid/stale/disconnect | Quality invalid; dependent new output requests inhibited; no cached GOOD permit | NOT RUN |
| Explicit low energy output | Only after operator enable; measure actual output independently, including clamp/limit | NOT RUN |
| STOP/cancel/timeout | Bounded stop, command queue cleared, inactive state measured; failed confirmation clearly reported | NOT RUN |
| Reconnect/restart/reopen | No reenable, motion, pulse or energizing replay; result reopen read only | NOT RUN |
| Record/rollback | Configuration/source hash, timestamps, sample/command log, independent reference, tolerance, operator/date, previous working profile | NOT RUN |

### Troubleshooting and completion boundary

Unknown IOC command: inspect the executable DBD/registrar/library versions; a template cannot create a missing driver. Missing template: use the source/dependency inventory and recovered candidate receipt. Wrong value: compare raw bytes/registers, status, scaling and independent reference before changing calibration. Repeated timeout: stop writes, inspect physical transport settings and stale state; do not repeat the last output automatically.

Completion of this guide means the family has a traceable integration specification and check path. It does not mean physical support is finished. Retain failed runs, previous working releases and the exact configuration.

### Source and update record

Manual ID: `server-teslameter`. Full inputs and SHA-256 are recorded in the integration manual catalogue. Rebuild after any source, dependency or evidence change.

[Integration catalogue](<../../integration/MANUAL_CATALOGUE.json>) · [Source audit](<../../integration/SERVER_SOURCE_INVENTORY.json>)

## 59. Trap RF generators via external hprf driver and VXI-11/GPIB {#manual-server-traprf}

Manual edition 2026-10-25.1. This edition is a source-audited future-integration guide. Actual isolated tests, exported-page review and physical commissioning are independent evidence classes.

### What this integration does

Coordinate trap RF generator channels, modulation and burst parameters through the external hprf implementation.

The target namespace is `TRAIN:SIM:LEGACY:TRAPRF:`. This replacement namespace identifies future fixtures; it does not mean an IOC for this family is already implemented.

### Get one useful result first

Open the release simulator with `Start_Lab_Studio.command`, run the relevant supply/vacuum/thermal project and open the saved report. Then run the static/macro checks below. This provides a repeatable learning result while the physical adapter remains gated.

[Zero-to-one EPICS installation](<future-installation_EN.md>) · [Equipment and supplier guide](<purchasing_EN.md>)

### Source entry files and dependencies

| Item | Observed source value |
|---|---|
| Files | 10 |
| Direct record definitions | 96 |
| Substitution rows including historical variants | 17 |
| Interface | VXI-11 Ethernet/GPIB |
| Required dependencies | EPICS Base; asyn; vxi11; external hprf_driver/hprfIOC; ACE runtime in legacy launcher |
| Current hardware evidence | NOT PERFORMED |

Inspect these entry files as text; do not execute them:

- `traprf/bak/st.cmd`
- `traprf/st.cmd`

### Complete local source list

Paths are relative to the nominated epics-servers-main source. Full hashes are in the inventory; the prefixes below are convenient cross-checks. Source licences are unestablished, so this guide does not redistribute raw legacy source.

| File | SHA-256 prefix |
|---|---|
| traprf/bak/hprf.template | 8d23314460c89940 |
| traprf/bak/rf.substitutions | 06afde96298cb20d |
| traprf/bak/st.cmd | ead2d3d6b5357eb8 |
| traprf/envPaths-linux | 0886120db9b8930d |
| traprf/hprf.template | 5d130be0f16f02ca |
| traprf/hprf_2ch.template | 3af73fe8e569f7be |
| traprf/hprf_setModAfterFreqChange.template | 47c2a9bee9b516d8 |
| traprf/rf.substitutions | 20fd1a5bd113c5a0 |
| traprf/run-qad.sh | 609e39ef02ab4e28 |
| traprf/st.cmd | 5587b7a864303cde |

### Device-specific interpretation and repairs

1. Choose current st.cmd and its templates deliberately; keep bak/st.cmd and old templates as historical variants. Do not start both and create duplicate channels.

2. The two channel template and set-modulation-after-frequency-change template encode sequencing assumptions. Validate that a frequency change neither silently alters modulation nor starts a burst before acknowledgement.

3. Legacy run-qad.sh carries an external runtime dependency; it is not a portable launcher. Build the recovered driver for the target architecture and record registrar/API compatibility.

4. Exercise per channel identity, amplitude/frequency/phase limits, trigger/burst stop, channel addressing, long operation timeout, partial failure and restart with RF disabled. Never infer real phase coherence from two scalar CA values.

### What is ready, missing or recovered

Original source: 2/2 full substitution files expanded; 0 remain blocked. Macro expansion is not database/driver/hardware validation.

Read-only recovered-template candidate: 2/2 full substitution files expanded; 0 remain blocked. Macro expansion is not database/driver/hardware validation.

New candidate using the recovered templates plus the pinned official asynRecord: 2/2 full files PASS macro expansion. The complete candidate set passes 22/22 files, producing 2788 record definitions. This does not replace the historical 19/22 receipt or establish an installed driver version.

Disconnected profile: `integration/profiles/traprf.json` — `PASS`, 96 future contract names; read/write operations explicitly reject I/O while disconnected. Native driver: BLOCKED; physical device: UNVERIFIED.

Inventory found 3 unresolved load declarations (3 unique targets) and 0 parser findings in this family. External Base/module paths are prerequisites; absent local templates and startup files need recovery or an independently authored replacement.

| Unresolved original target |
|---|
| /usr/lib/epics/dbd/hprf_driver.dbd |
| \<LEGACY_PATH\>/hprf_driver.dbd |
| envPaths-linux |

Recovery review found 19 global-template candidates and 5 HPRF source/patch candidates. All 19 selected global templates matched the compared sibling tree; this is a bounded file comparison, not full-tree identity or an installed-version guarantee.

Recovered driver source contains model branches: 33120A, 33210A, 33220A, 33250A, 33520B. These are code branches, not identified owned generators. The candidate has not been compiled/loaded by this source audit.

Recheck the linked receipts after repairs; do not replace a blocked result with a generic pass. Restored template files may differ from the historically installed revision.

[SOURCE_MACRO_CHECK](<../../integration/evidence/SOURCE_MACRO_CHECK.json>) · [SOURCE_MACRO_RECOVERY_CHECK](<../../integration/evidence/SOURCE_MACRO_RECOVERY_CHECK.json>) · [PINNED_ASYN_CHECK](<../../integration/evidence/SOURCE_PINNED_ASYN_CHECK.json>) · [SERVER_PREFLIGHT](<../../integration/evidence/SERVER_PREFLIGHT.json>)

### Equipment identity and connection drawing

Identify each RF generator, channel count, phase reference/trigger cables, VXI-11/GPIB gateway and rated measurement load. The backup folder is history, not an additional approved instrument.

The drawing below is a logical interface path, not approved physical wiring. Fill exact model/revision, supply, terminals, common/shield, direction and reviewer before connection.

```text
CA client -> one RF IOC/connection owner -> asyn VXI-11/GPIB
                                        -> generator channel1/2 -> dummy loads
```

| Interface | Connection | Verification |
|---|---|---|
| Network/GPIB | Single owner to exact generator/gateway | Confirm VXI-11/GPIB capability and address |
| RF output | Rated dummy termination | Confirm impedance, amplitude definition and probe range |
| Trigger/reference | Only verified compatible ports | Confirm levels, polarity and timing; scalar CA does not prove timing |
| Power/interlock | Manufacturer-approved supply/interlock | No amplifier or trap connected in first test |

Editable record: [CONNECTION_WORKSHEET.csv](<../../integration/reference/CONNECTION_WORKSHEET.csv>). No terminal numbers or voltage rails are inferred from names.

### Protocol and addressing contract

No Modbus map is present for this family. Use the model-specific byte, VISA or RF contract described above. Where a required process map is absent, establish it from the actual node. Record request, expected complete reply, timeout, framing/status, unit conversion and channel ownership.

### Zero-to-one build and offline check

Run from the release folder. The command below uses the installed official EPICS `msi` macro expander; it does not start an IOC or execute a startup file. Raw expansions remain private and generated summaries are redacted.

```sh
cd /Volumes/PSSD/codex/epics/releases/2026-10-25.1
../../runtime/py312/bin/python -B integration/tools/check_sources.py
../../runtime/py312/bin/python -B integration/tools/check_with_asyn_template.py
../../runtime/py312/bin/python -B integration/tools/preflight_servers.py
```

Expected: the first check preserves original/recovered expanded and blocked counts. The pinned-asyn candidate passes 22/22 macro files. Preflight passes 12 disconnected contracts; it must reject reads/writes. None of these outcomes means all devices PASS. Read this family's rows; another family's pass is not transferable. Original sources are unchanged.

1. Read the future-installation guide; confirm the exact Base/asyn/modbus/StreamDevice or Python dependency chain and architecture.

2. Create a new disabled profile under this project. Substitute the training namespace, local fixture endpoint and explicit finite timeouts; omit production paths, startup values and automatic output restore.

3. Resolve original missing templates using the recovery receipt. Review source hash, macro names, field counts and effective expanded database; repair only in the new working copy.

4. Build a minimal IOC using only the necessary drivers; list registered commands and load a read-only database. Unknown commands/fields or unresolved macros are failures.

5. Attach a local family-specific fake transport and exercise the normal and failure fixtures above. Record CA value, source timestamp, quality, request ID, acknowledgement ID and independently known fixture value.

6. Only after those checks, create a model-specific physical commissioning profile. Keep physical outputs disabled until its worksheet and measured acceptance are complete.

### Physical commissioning acceptance

Use these as acceptance requirements, not completed results. Set numerical tolerances and safe-state deadlines from the actual device specification before the run.

| Case | Required observation | Physical status |
|---|---|---|
| Identity and wiring | Model/revision/serial, ordered terminals, firmware, supply/polarity, cable drawing, range, isolation, reviewer | UNVERIFIED |
| Read-only known input | Compare at least 3 known fixture points with raw+engineering values and approved tolerance | NOT RUN |
| Invalid/stale/disconnect | Quality invalid; dependent new output requests inhibited; no cached GOOD permit | NOT RUN |
| Explicit low energy output | Only after operator enable; measure actual output independently, including clamp/limit | NOT RUN |
| STOP/cancel/timeout | Bounded stop, command queue cleared, inactive state measured; failed confirmation clearly reported | NOT RUN |
| Reconnect/restart/reopen | No reenable, motion, pulse or energizing replay; result reopen read only | NOT RUN |
| Record/rollback | Configuration/source hash, timestamps, sample/command log, independent reference, tolerance, operator/date, previous working profile | NOT RUN |

### Troubleshooting and completion boundary

Unknown IOC command: inspect the executable DBD/registrar/library versions; a template cannot create a missing driver. Missing template: use the source/dependency inventory and recovered candidate receipt. Wrong value: compare raw bytes/registers, status, scaling and independent reference before changing calibration. Repeated timeout: stop writes, inspect physical transport settings and stale state; do not repeat the last output automatically.

Completion of this guide means the family has a traceable integration specification and check path. It does not mean physical support is finished. Retain failed runs, previous working releases and the exact configuration.

### Source and update record

Manual ID: `server-traprf`. Full inputs and SHA-256 are recorded in the integration manual catalogue. Rebuild after any source, dependency or evidence change.

[Integration catalogue](<../../integration/MANUAL_CATALOGUE.json>) · [Source audit](<../../integration/SERVER_SOURCE_INVENTORY.json>)

## 60. Collinear analog supplies/pressure and bidirectional steer-focus CA bridge {#manual-server-wago_collinear}

Manual edition 2026-10-25.1. This edition is a source-audited future-integration guide. Actual isolated tests, exported-page review and physical commissioning are independent evidence classes.

### What this integration does

Reuse collinear analog-control and pressure definitions, while isolating the bidirectional steer/focus CA bridge.

The target namespace is `TRAIN:SIM:LEGACY:WAGO_COLLINEAR:`. This replacement namespace identifies future fixtures; it does not mean an IOC for this family is already implemented.

### Get one useful result first

Open the release simulator with `Start_Lab_Studio.command`, run the relevant supply/vacuum/thermal project and open the saved report. Then run the static/macro checks below. This provides a repeatable learning result while the physical adapter remains gated.

[Zero-to-one EPICS installation](<future-installation_EN.md>) · [Equipment and supplier guide](<purchasing_EN.md>)

### Source entry files and dependencies

| Item | Observed source value |
|---|---|
| Files | 10 |
| Direct record definitions | 10 |
| Substitution rows including historical variants | 13 |
| Interface | Modbus TCP + Channel Access |
| Required dependencies | EPICS Base; asyn; modbus; global_wago_templates; pcaspy; CaChannel; epicsPV |
| Current hardware evidence | NOT PERFORMED |

Inspect these entry files as text; do not execute them:

- `wago_collinear/st_collinear.cmd`
- `wago_collinear/st_collinear_calc_pressures.cmd`

### Complete local source list

Paths are relative to the nominated epics-servers-main source. Full hashes are in the inventory; the prefixes below are convenient cross-checks. Source licences are unestablished, so this guide does not redistribute raw legacy source.

| File | SHA-256 prefix |
|---|---|
| wago_collinear/adel-values.txt | d3fa218af6b3c3f2 |
| wago_collinear/calc.db | 52981323b286f96e |
| wago_collinear/laser.substitutions | e2e1d4f59116cc63 |
| wago_collinear/local_templates/ai_smooth.template | 84d8c7c604aaee5a |
| wago_collinear/local_templates/valve_interlock.template | a99d1e31614f15c0 |
| wago_collinear/st_collinear.cmd | 5fc4b74698e2b362 |
| wago_collinear/st_collinear_calc_pressures.cmd | b4fad717fd6e24ed |
| wago_collinear/steer_focus/steer_focus_EPICS_functionality.py | 27ff69601616e654 |
| wago_collinear/steer_focus/steer_focus_EPICS_server.py | 15754928b5a10695 |
| wago_collinear/steer_focus/steer_focus_definitions.py | c27b782853d4fba0 |

### Device-specific interpretation and repairs

1. Source startup reads 14 AI words, while another family reads 18 on the inherited logical node. Resolve ownership and the actual process image; do not simply take the larger length.

2. Keep pressure conversion in a separate read-only path until gauge transfer function, raw voltage and valid status have been checked. Duplicate HSV field findings in calc.db need deliberate repair.

3. The steer/focus bridge writes underlying CA channels; importing or launching it can change another IOC. New code must use replacement PVs, finite transactions and one owner for each physical output.

4. Test forward/inverse transform with symmetric and asymmetric electrode fixtures, saturation, invalid/stale input, one-channel write failure and STOP. Display both requested logical values and each acknowledged physical channel.

### What is ready, missing or recovered

Original source: 0/1 full substitution files expanded; 1 remain blocked. Macro expansion is not database/driver/hardware validation.

Read-only recovered-template candidate: 1/1 full substitution files expanded; 0 remain blocked. Macro expansion is not database/driver/hardware validation.

New candidate using the recovered templates plus the pinned official asynRecord: 1/1 full files PASS macro expansion. The complete candidate set passes 22/22 files, producing 2788 record definitions. This does not replace the historical 19/22 receipt or establish an installed driver version.

Disconnected profile: `integration/profiles/wago_collinear.json` — `PASS`, 15 future contract names; read/write operations explicitly reject I/O while disconnected. Native driver: BLOCKED; physical device: UNVERIFIED.

Inventory found 3 unresolved load declarations (3 unique targets) and 2 parser findings in this family. External Base/module paths are prerequisites; absent local templates and startup files need recovery or an independently authored replacement.

| Unresolved original target |
|---|
| $(EPICS_BASE)/dbd/modbusApp.dbd |
| ../global_wago_templates/WAGO_analog_IO.template |
| \<LEGACY_PATH\>/modbus.dbd |

| Finding | Source / line | Detail |
|---|---|---|
| duplicate_record_fields | wago_collinear/calc.db:18 | HSV |
| duplicate_record_fields | wago_collinear/calc.db:44 | HSV |

Recovery review found 19 global-template candidates and 5 HPRF source/patch candidates. All 19 selected global templates matched the compared sibling tree; this is a bounded file comparison, not full-tree identity or an installed-version guarantee.

Worked source-transform fixture: with positive relay convention, p1=6 V, p2=4 V and line=0 V, POWER=p1+p2=10 V and ASYM=p1-p2-2*line=2 V. POWER here is a voltage coordinate, not watts. The inverse yields 6 V/4 V. Test the equations offline; do not connect electrodes from this example.

Recheck the linked receipts after repairs; do not replace a blocked result with a generic pass. Restored template files may differ from the historically installed revision.

[SOURCE_MACRO_CHECK](<../../integration/evidence/SOURCE_MACRO_CHECK.json>) · [SOURCE_MACRO_RECOVERY_CHECK](<../../integration/evidence/SOURCE_MACRO_RECOVERY_CHECK.json>) · [PINNED_ASYN_CHECK](<../../integration/evidence/SOURCE_PINNED_ASYN_CHECK.json>) · [SERVER_PREFLIGHT](<../../integration/evidence/SERVER_PREFLIGHT.json>)

### Equipment identity and connection drawing

Exact WAGO head and ordered voltageAI/AO terminals; compatible power-supply programming/monitor interfaces; independent voltmeter. The steer/focus logical transform needs verified electrode polarity and range.

The drawing below is a logical interface path, not approved physical wiring. Fill exact model/revision, supply, terminals, common/shield, direction and reviewer before connection.

```text
CA client -> isolated IOC -> serialized Modbus TCP owner
                          -> exact WAGO head -> ordered I/O + field feeds + end
                          -> low-energy fixture / independent measured feedback
```

| Interface | Connection | Verification |
|---|---|---|
| Ethernet | IOC to exact WAGO head | One owner, isolated test port; no inherited endpoint |
| System/field power | Verified supply domains and fuses | Calculate system/field/coil currents and jumper continuity |
| AI/DI | Known voltage/current/switch fixture | Exact terminal range, common/shield, polarity and valid status |
| AO/DO | DMM/dummy load only initially | Rated load, suppression, disabled startup, stop state |
| Independentfeedback | Separate measured monitor/limits | Do not label command/register echo as physical state |

Editable record: [CONNECTION_WORKSHEET.csv](<../../integration/reference/CONNECTION_WORKSHEET.csv>). No terminal numbers or voltage rails are inferred from names.

### Observed Modbus maps, not approved maps

FC/start/length are literal source declarations. The start value is the driver address, not a display style 40001 reference. The length counts bits for bit functions and 16 bit words for register functions. Numeric datatype 0 must be resolved against the chosen modbus release. Polled AO-image echo is not independent physical feedback.

| Source/line | Logical port | FC / start / n | Type/poll ms | Variant |
|---|---|---|---|---|
| st_collinear.cmd:36 | Laser_AI | FC4 / 0 / 14 | 0 / 100 | source |
| st_collinear.cmd:38 | Laser_AO | FC6 / 0 / 12 | 0 / 1 | source |

Verify exact ordered modules, optional status/control bytes, signedness, bit/word order, scaling, watchdog and power-up behavior. Table rows never authorize a physical write.

### Zero-to-one build and offline check

Run from the release folder. The command below uses the installed official EPICS `msi` macro expander; it does not start an IOC or execute a startup file. Raw expansions remain private and generated summaries are redacted.

```sh
cd /Volumes/PSSD/codex/epics/releases/2026-10-25.1
../../runtime/py312/bin/python -B integration/tools/check_sources.py
../../runtime/py312/bin/python -B integration/tools/check_with_asyn_template.py
../../runtime/py312/bin/python -B integration/tools/preflight_servers.py
```

Expected: the first check preserves original/recovered expanded and blocked counts. The pinned-asyn candidate passes 22/22 macro files. Preflight passes 12 disconnected contracts; it must reject reads/writes. None of these outcomes means all devices PASS. Read this family's rows; another family's pass is not transferable. Original sources are unchanged.

1. Read the future-installation guide; confirm the exact Base/asyn/modbus/StreamDevice or Python dependency chain and architecture.

2. Create a new disabled profile under this project. Substitute the training namespace, local fixture endpoint and explicit finite timeouts; omit production paths, startup values and automatic output restore.

3. Resolve original missing templates using the recovery receipt. Review source hash, macro names, field counts and effective expanded database; repair only in the new working copy.

4. Build a minimal IOC using only the necessary drivers; list registered commands and load a read-only database. Unknown commands/fields or unresolved macros are failures.

5. Attach a local family-specific fake transport and exercise the normal and failure fixtures above. Record CA value, source timestamp, quality, request ID, acknowledgement ID and independently known fixture value.

6. Only after those checks, create a model-specific physical commissioning profile. Keep physical outputs disabled until its worksheet and measured acceptance are complete.

### Physical commissioning acceptance

Use these as acceptance requirements, not completed results. Set numerical tolerances and safe-state deadlines from the actual device specification before the run.

| Case | Required observation | Physical status |
|---|---|---|
| Identity and wiring | Model/revision/serial, ordered terminals, firmware, supply/polarity, cable drawing, range, isolation, reviewer | UNVERIFIED |
| Read-only known input | Compare at least 3 known fixture points with raw+engineering values and approved tolerance | NOT RUN |
| Invalid/stale/disconnect | Quality invalid; dependent new output requests inhibited; no cached GOOD permit | NOT RUN |
| Explicit low energy output | Only after operator enable; measure actual output independently, including clamp/limit | NOT RUN |
| STOP/cancel/timeout | Bounded stop, command queue cleared, inactive state measured; failed confirmation clearly reported | NOT RUN |
| Reconnect/restart/reopen | No reenable, motion, pulse or energizing replay; result reopen read only | NOT RUN |
| Record/rollback | Configuration/source hash, timestamps, sample/command log, independent reference, tolerance, operator/date, previous working profile | NOT RUN |

### Troubleshooting and completion boundary

Unknown IOC command: inspect the executable DBD/registrar/library versions; a template cannot create a missing driver. Missing template: use the source/dependency inventory and recovered candidate receipt. Wrong value: compare raw bytes/registers, status, scaling and independent reference before changing calibration. Repeated timeout: stop writes, inspect physical transport settings and stale state; do not repeat the last output automatically.

Completion of this guide means the family has a traceable integration specification and check path. It does not mean physical support is finished. Retain failed runs, previous working releases and the exact configuration.

### Source and update record

Manual ID: `server-wago_collinear`. Full inputs and SHA-256 are recorded in the integration manual catalogue. Rebuild after any source, dependency or evidence change.

[Integration catalogue](<../../integration/MANUAL_CATALOGUE.json>) · [Source audit](<../../integration/SERVER_SOURCE_INVENTORY.json>)

## 61. Grounding hammer, door and HV request/interlock logic {#manual-server-wago_collinear_hammer}

Manual edition 2026-10-25.1. This edition is a source-audited future-integration guide. Actual isolated tests, exported-page review and physical commissioning are independent evidence classes.

### What this integration does

Study the grounding-hammer, door and HV request/permit logic using simulated switches only.

The target namespace is `TRAIN:SIM:LEGACY:WAGO_COLLINEAR_HAMMER:`. This replacement namespace identifies future fixtures; it does not mean an IOC for this family is already implemented.

### Get one useful result first

Open the release simulator with `Start_Lab_Studio.command`, run the relevant supply/vacuum/thermal project and open the saved report. Then run the static/macro checks below. This provides a repeatable learning result while the physical adapter remains gated.

[Zero-to-one EPICS installation](<future-installation_EN.md>) · [Equipment and supplier guide](<purchasing_EN.md>)

### Source entry files and dependencies

| Item | Observed source value |
|---|---|
| Files | 4 |
| Direct record definitions | 12 |
| Substitution rows including historical variants | 12 |
| Interface | Modbus TCP |
| Required dependencies | EPICS Base; asyn; modbus; global_wago_templates |
| Current hardware evidence | NOT PERFORMED |

Inspect these entry files as text; do not execute them:

- `wago_collinear_hammer/st_wago_collinear_hammer.cmd`

### Complete local source list

Paths are relative to the nominated epics-servers-main source. Full hashes are in the inventory; the prefixes below are convenient cross-checks. Source licences are unestablished, so this guide does not redistribute raw legacy source.

| File | SHA-256 prefix |
|---|---|
| wago_collinear_hammer/collinear_hammer.db | cf82d2d4e6f204c4 |
| wago_collinear_hammer/collinear_hammer.substitutions | 4293bbc1ed3a6187 |
| wago_collinear_hammer/st_wago_collinear_hammer.cmd | 90b96d6f89a5e281 |
| wago_collinear_hammer/wago_DO_control_with_interlocks.template | 7b7b99d7f9fd9591 |

### Device-specific interpretation and repairs

1. The source computes HV permit from door/hammer/emergency-state inputs, and separate hammer/door permits. A boolean truth table does not prove the physical safe state or sensor polarity.

2. Some outputs are pulsed with HIGH. HIGH causes timed return to zero; it is not switch debounce. Confirm whether the actuator expects a pulse, latched command or maintained supply.

3. Initial test must represent contradictory hammer-up/down switches, broken wire, emergency input, stale switch and disconnected node. Every unknown state inhibits a new request.

4. Keep all mechanical/HV outputs disconnected in the first fixture. STOP must cancel requests; restarting, restoring a snapshot or reconnecting never actuates the hammer or enables HV.

### What is ready, missing or recovered

Original source: 0/1 full substitution files expanded; 1 remain blocked. Macro expansion is not database/driver/hardware validation.

Read-only recovered-template candidate: 1/1 full substitution files expanded; 0 remain blocked. Macro expansion is not database/driver/hardware validation.

New candidate using the recovered templates plus the pinned official asynRecord: 1/1 full files PASS macro expansion. The complete candidate set passes 22/22 files, producing 2788 record definitions. This does not replace the historical 19/22 receipt or establish an installed driver version.

Disconnected profile: `integration/profiles/wago_collinear_hammer.json` — `PASS`, 12 future contract names; read/write operations explicitly reject I/O while disconnected. Native driver: BLOCKED; physical device: UNVERIFIED.

Inventory found 4 unresolved load declarations (4 unique targets) and 0 parser findings in this family. External Base/module paths are prerequisites; absent local templates and startup files need recovery or an independently authored replacement.

| Unresolved original target |
|---|
| $(EPICS_BASE)/dbd/modbusApp.dbd |
| ../global_wago_templates/bi_bit.template |
| ../global_wago_templates/bo_bit_with_HIGH.template |
| ../global_wago_templates/wago_DO_control_with_interlocks.template |

Recovery review found 19 global-template candidates and 5 HPRF source/patch candidates. All 19 selected global templates matched the compared sibling tree; this is a bounded file comparison, not full-tree identity or an installed-version guarantee.

Recheck the linked receipts after repairs; do not replace a blocked result with a generic pass. Restored template files may differ from the historically installed revision.

[SOURCE_MACRO_CHECK](<../../integration/evidence/SOURCE_MACRO_CHECK.json>) · [SOURCE_MACRO_RECOVERY_CHECK](<../../integration/evidence/SOURCE_MACRO_RECOVERY_CHECK.json>) · [PINNED_ASYN_CHECK](<../../integration/evidence/SOURCE_PINNED_ASYN_CHECK.json>) · [SERVER_PREFLIGHT](<../../integration/evidence/SERVER_PREFLIGHT.json>)

### Equipment identity and connection drawing

Do not select grounding-hammer or HV equipment from this software. Identify a separately engineered safety chain, real limit switches, contactor feedback and rated actuators before physical work.

The drawing below is a logical interface path, not approved physical wiring. Fill exact model/revision, supply, terminals, common/shield, direction and reviewer before connection.

```text
CA client -> isolated IOC -> serialized Modbus TCP owner
                          -> exact WAGO head -> ordered I/O + field feeds + end
                          -> low-energy fixture / independent measured feedback
```

| Interface | Connection | Verification |
|---|---|---|
| Ethernet | IOC to exact WAGO head | One owner, isolated test port; no inherited endpoint |
| System/field power | Verified supply domains and fuses | Calculate system/field/coil currents and jumper continuity |
| AI/DI | Known voltage/current/switch fixture | Exact terminal range, common/shield, polarity and valid status |
| AO/DO | DMM/dummy load only initially | Rated load, suppression, disabled startup, stop state |
| Independentfeedback | Separate measured monitor/limits | Do not label command/register echo as physical state |

Editable record: [CONNECTION_WORKSHEET.csv](<../../integration/reference/CONNECTION_WORKSHEET.csv>). No terminal numbers or voltage rails are inferred from names.

### Observed Modbus maps, not approved maps

FC/start/length are literal source declarations. The start value is the driver address, not a display style 40001 reference. The length counts bits for bit functions and 16 bit words for register functions. Numeric datatype 0 must be resolved against the chosen modbus release. Polled AO-image echo is not independent physical feedback.

| Source/line | Logical port | FC / start / n | Type/poll ms | Variant |
|---|---|---|---|---|
| st_wago_collinear_hammer.cmd:21 | collinear_hammer_DO | FC5 / 0 / 8 | 0 / 1 | source |
| st_wago_collinear_hammer.cmd:22 | collinear_hammer_DI | FC2 / 0 / 8 | 0 / 100 | source |

Verify exact ordered modules, optional status/control bytes, signedness, bit/word order, scaling, watchdog and power-up behavior. Table rows never authorize a physical write.

### Zero-to-one build and offline check

Run from the release folder. The command below uses the installed official EPICS `msi` macro expander; it does not start an IOC or execute a startup file. Raw expansions remain private and generated summaries are redacted.

```sh
cd /Volumes/PSSD/codex/epics/releases/2026-10-25.1
../../runtime/py312/bin/python -B integration/tools/check_sources.py
../../runtime/py312/bin/python -B integration/tools/check_with_asyn_template.py
../../runtime/py312/bin/python -B integration/tools/preflight_servers.py
```

Expected: the first check preserves original/recovered expanded and blocked counts. The pinned-asyn candidate passes 22/22 macro files. Preflight passes 12 disconnected contracts; it must reject reads/writes. None of these outcomes means all devices PASS. Read this family's rows; another family's pass is not transferable. Original sources are unchanged.

1. Read the future-installation guide; confirm the exact Base/asyn/modbus/StreamDevice or Python dependency chain and architecture.

2. Create a new disabled profile under this project. Substitute the training namespace, local fixture endpoint and explicit finite timeouts; omit production paths, startup values and automatic output restore.

3. Resolve original missing templates using the recovery receipt. Review source hash, macro names, field counts and effective expanded database; repair only in the new working copy.

4. Build a minimal IOC using only the necessary drivers; list registered commands and load a read-only database. Unknown commands/fields or unresolved macros are failures.

5. Attach a local family-specific fake transport and exercise the normal and failure fixtures above. Record CA value, source timestamp, quality, request ID, acknowledgement ID and independently known fixture value.

6. Only after those checks, create a model-specific physical commissioning profile. Keep physical outputs disabled until its worksheet and measured acceptance are complete.

### Physical commissioning acceptance

Use these as acceptance requirements, not completed results. Set numerical tolerances and safe-state deadlines from the actual device specification before the run.

| Case | Required observation | Physical status |
|---|---|---|
| Identity and wiring | Model/revision/serial, ordered terminals, firmware, supply/polarity, cable drawing, range, isolation, reviewer | UNVERIFIED |
| Read-only known input | Compare at least 3 known fixture points with raw+engineering values and approved tolerance | NOT RUN |
| Invalid/stale/disconnect | Quality invalid; dependent new output requests inhibited; no cached GOOD permit | NOT RUN |
| Explicit low energy output | Only after operator enable; measure actual output independently, including clamp/limit | NOT RUN |
| STOP/cancel/timeout | Bounded stop, command queue cleared, inactive state measured; failed confirmation clearly reported | NOT RUN |
| Reconnect/restart/reopen | No reenable, motion, pulse or energizing replay; result reopen read only | NOT RUN |
| Record/rollback | Configuration/source hash, timestamps, sample/command log, independent reference, tolerance, operator/date, previous working profile | NOT RUN |

### Troubleshooting and completion boundary

Unknown IOC command: inspect the executable DBD/registrar/library versions; a template cannot create a missing driver. Missing template: use the source/dependency inventory and recovered candidate receipt. Wrong value: compare raw bytes/registers, status, scaling and independent reference before changing calibration. Repeated timeout: stop writes, inspect physical transport settings and stale state; do not repeat the last output automatically.

Completion of this guide means the family has a traceable integration specification and check path. It does not mean physical support is finished. Retain failed runs, previous working releases and the exact configuration.

### Source and update record

Manual ID: `server-wago_collinear_hammer`. Full inputs and SHA-256 are recorded in the integration manual catalogue. Rebuild after any source, dependency or evidence change.

[Integration catalogue](<../../integration/MANUAL_CATALOGUE.json>) · [Source audit](<../../integration/SERVER_SOURCE_INVENTORY.json>)

## 62. RFQ cooler/platform I/O, supplies, pressure and current conversion {#manual-server-wago_cooler}

Manual edition 2026-10-25.1. This edition is a source-audited future-integration guide. Actual isolated tests, exported-page review and physical commissioning are independent evidence classes.

### What this integration does

Map RFQ cooler/platform analog supplies, gasline pressure and current-monitor conversions without importing facility setpoints.

The target namespace is `TRAIN:SIM:LEGACY:WAGO_COOLER:`. This replacement namespace identifies future fixtures; it does not mean an IOC for this family is already implemented.

### Get one useful result first

Open the release simulator with `Start_Lab_Studio.command`, run the relevant supply/vacuum/thermal project and open the saved report. Then run the static/macro checks below. This provides a repeatable learning result while the physical adapter remains gated.

[Zero-to-one EPICS installation](<future-installation_EN.md>) · [Equipment and supplier guide](<purchasing_EN.md>)

### Source entry files and dependencies

| Item | Observed source value |
|---|---|
| Files | 23 |
| Direct record definitions | 35 |
| Substitution rows including historical variants | 204 |
| Interface | Modbus TCP |
| Required dependencies | EPICS Base; asyn; modbus; global_wago_templates |
| Current hardware evidence | NOT PERFORMED |

Inspect these entry files as text; do not execute them:

- `wago_cooler/st_cooler.cmd`

### Complete local source list

Paths are relative to the nominated epics-servers-main source. Full hashes are in the inventory; the prefixes below are convenient cross-checks. Source licences are unestablished, so this guide does not redistribute raw legacy source.

| File | SHA-256 prefix |
|---|---|
| wago_cooler/RFQ_RF_comm_status.db | f334c03d635a50ee |
| wago_cooler/adel-values.txt | 36ca14907d743589 |
| wago_cooler/alias.db | 461fd7e90f6c0806 |
| wago_cooler/cooler.substitutions | ea6cd9e74ba27a89 |
| wago_cooler/cooler_25_06_25.substitutions | 123ab332ca83de19 |
| wago_cooler/gasline_pressure_pi_calc.db | f6ff421fa1b55832 |
| wago_cooler/rfqbend.db | fec6fa874e6067c3 |
| wago_cooler/st_cooler.cmd | 3f283120cb5f268f |
| wago_cooler/templates/ai.template | 7224d1e76b3be9dc |
| wago_cooler/templates/ai_average.template | e93a298e44b8913c |
| wago_cooler/templates/ai_smooth.template | 84d8c7c604aaee5a |
| wago_cooler/templates/ai_smooth_for_keithley.template | 3ea0cc1554e54d6a |
| wago_cooler/templates/ai_wago_alarms.template | a64cd022bbe0934b |
| wago_cooler/templates/ao.template | d469cbbdb931d88e |
| wago_cooler/templates/ao_wago_alarms.template | 6cb2843b43406fa3 |
| wago_cooler/templates/asynRecord.template | 294e934f65baec29 |
| wago_cooler/templates/bi_bit.template | 0736bbb48f1fb783 |
| wago_cooler/templates/bi_word.template | 9e95ea1e73293e41 |
| wago_cooler/templates/bo_bit.template | 0312093f865d34e2 |
| wago_cooler/templates/bo_bit_with_HIGH.template | b4135c848937ffe9 |
| wago_cooler/templates/current_to_voltage_converter.template | d46479b7f911f73f |
| wago_cooler/templates/wago_ai.template | 7224d1e76b3be9dc |
| wago_cooler/templates/wago_ao.template | 66d808731afec513 |

### Device-specific interpretation and repairs

1. The current startup references several shared WAGO nodes, not just one cooler. Split transport ownership so another family cannot write the same output concurrently.

2. cooler.substitutions and cooler_25_06_25.substitutions are variants, not additive device lists. The short bo rows omit an unused SCAN macro; the inspected template does not reference it. They are accepted omissions, not confirmed defects.

3. Current, voltage and pressure conversions need separate transfer/calibration records. An AO-image readback near offset 512 is an output register echo, not an independent supply monitor.

4. Do not execute the post-iocInit adel/value file. Test disabled startup, low dummy setpoint, saturation/compliance indication, gas-pressure quality loss, stop and no restore/reconnect replay.

### What is ready, missing or recovered

Original source: 0/2 full substitution files expanded; 2 remain blocked. Macro expansion is not database/driver/hardware validation.

Read-only recovered-template candidate: 2/2 full substitution files expanded; 0 remain blocked. Macro expansion is not database/driver/hardware validation.

New candidate using the recovered templates plus the pinned official asynRecord: 2/2 full files PASS macro expansion. The complete candidate set passes 22/22 files, producing 2788 record definitions. This does not replace the historical 19/22 receipt or establish an installed driver version.

Disconnected profile: `integration/profiles/wago_cooler.json` — `PASS`, 35 future contract names; read/write operations explicitly reject I/O while disconnected. Native driver: BLOCKED; physical device: UNVERIFIED.

Inventory found 18 unresolved load declarations (10 unique targets) and 0 parser findings in this family. External Base/module paths are prerequisites; absent local templates and startup files need recovery or an independently authored replacement.

22 short bo rows omit only the unused SCAN column in the inspected templates. These are accepted source conventions, not confirmed defects. Count/field review remains necessary when a template changes.

| Unresolved original target |
|---|
| $(EPICS_BASE)/dbd/modbusApp.dbd |
| ../global_wago_templates/ai_FR_calib.template |
| ../global_wago_templates/ai_average.template |
| ../global_wago_templates/ai_slope.template |
| ../global_wago_templates/ai_smooth.template |
| ../global_wago_templates/bi_bit.template |
| ../global_wago_templates/bo_bit.template |
| ../global_wago_templates/spellman_MPS_series_io_with_interlocks.template |
| ../global_wago_templates/spellman_manual_relay.template |
| \<LEGACY_PATH\>/WAGO_analog_IO.template |

Recovery review found 19 global-template candidates and 5 HPRF source/patch candidates. All 19 selected global templates matched the compared sibling tree; this is a bounded file comparison, not full-tree identity or an installed-version guarantee.

Recheck the linked receipts after repairs; do not replace a blocked result with a generic pass. Restored template files may differ from the historically installed revision.

[SOURCE_MACRO_CHECK](<../../integration/evidence/SOURCE_MACRO_CHECK.json>) · [SOURCE_MACRO_RECOVERY_CHECK](<../../integration/evidence/SOURCE_MACRO_RECOVERY_CHECK.json>) · [PINNED_ASYN_CHECK](<../../integration/evidence/SOURCE_PINNED_ASYN_CHECK.json>) · [SERVER_PREFLIGHT](<../../integration/evidence/SERVER_PREFLIGHT.json>)

### Equipment identity and connection drawing

Identify every WAGO node and ordered AI/AO/DI/DO terminals, each Spellman/other supply analog interface, pressure transmitter, current-to-voltage converter and isolated platform grounding scheme.

The drawing below is a logical interface path, not approved physical wiring. Fill exact model/revision, supply, terminals, common/shield, direction and reviewer before connection.

```text
CA client -> isolated IOC -> serialized Modbus TCP owner
                          -> exact WAGO head -> ordered I/O + field feeds + end
                          -> low-energy fixture / independent measured feedback
```

| Interface | Connection | Verification |
|---|---|---|
| Ethernet | IOC to exact WAGO head | One owner, isolated test port; no inherited endpoint |
| System/field power | Verified supply domains and fuses | Calculate system/field/coil currents and jumper continuity |
| AI/DI | Known voltage/current/switch fixture | Exact terminal range, common/shield, polarity and valid status |
| AO/DO | DMM/dummy load only initially | Rated load, suppression, disabled startup, stop state |
| Independentfeedback | Separate measured monitor/limits | Do not label command/register echo as physical state |

Editable record: [CONNECTION_WORKSHEET.csv](<../../integration/reference/CONNECTION_WORKSHEET.csv>). No terminal numbers or voltage rails are inferred from names.

### Observed Modbus maps, not approved maps

FC/start/length are literal source declarations. The start value is the driver address, not a display style 40001 reference. The length counts bits for bit functions and 16 bit words for register functions. Numeric datatype 0 must be resolved against the chosen modbus release. Polled AO-image echo is not independent physical feedback.

| Source/line | Logical port | FC / start / n | Type/poll ms | Variant |
|---|---|---|---|---|
| st_cooler.cmd:35 | Cooler_DO | FC5 / 0 / 6 | 0 / 1 | source |
| st_cooler.cmd:36 | Cooler_AI | FC4 / 0 / 22 | 0 / 100 | source |
| st_cooler.cmd:37 | Cooler_AO_RB | FC4 / 512 / 28 | 0 / 100 | source |
| st_cooler.cmd:38 | Cooler_AO | FC6 / 0 / 28 | 0 / 1 | source |
| st_cooler.cmd:39 | Cooler-2_AO_RB | FC4 / 512 / 12 | 0 / 100 | source |
| st_cooler.cmd:40 | Cooler-2_AO | FC6 / 0 / 12 | 0 / 1 | source |
| st_cooler.cmd:42 | Laser_AI | FC4 / 0 / 18 | 0 / 100 | source |
| st_cooler.cmd:44 | Cooler_platform_DO | FC5 / 0 / 4 | 0 / 1 | source |
| st_cooler.cmd:45 | Cooler_platform_AI | FC4 / 0 / 28 | 0 / 100 | source |
| st_cooler.cmd:46 | Cooler_platform_AO | FC6 / 0 / 32 | 0 / 1 | source |
| st_cooler.cmd:47 | SWYard_AI | FC4 / 0 / 40 | 0 / 100 | source |
| st_cooler.cmd:48 | SWYard_AO | FC6 / 0 / 36 | 0 / 1 | source |
| st_cooler.cmd:49 | SWYard_DO | FC5 / 0 / 20 | 0 / 1 | source |
| st_cooler.cmd:50 | Prog3_DO | FC5 / 0 / 12 | 0 / 100 | source |
| st_cooler.cmd:51 | Prog3_DI | FC2 / 0 / 4 | 0 / 100 | source |
| st_cooler.cmd:52 | Prog3_AI | FC4 / 0 / 12 | 0 / 100 | source |
| st_cooler.cmd:53 | Prog3_FB_AI | FC4 / 256 / 8 | 0 / 100 | source |
| st_cooler.cmd:57 | valves_fcs_etc1_DO | FC5 / 0 / 16 | 0 / 100 | source |
| st_cooler.cmd:58 | valves_fcs_etc1_DI | FC2 / 0 / 16 | 0 / 100 | source |
| st_cooler.cmd:59 | Vacuum_DO | FC5 / 0 / 48 | 0 / 1 | source |

Verify exact ordered modules, optional status/control bytes, signedness, bit/word order, scaling, watchdog and power-up behavior. Table rows never authorize a physical write.

### Zero-to-one build and offline check

Run from the release folder. The command below uses the installed official EPICS `msi` macro expander; it does not start an IOC or execute a startup file. Raw expansions remain private and generated summaries are redacted.

```sh
cd /Volumes/PSSD/codex/epics/releases/2026-10-25.1
../../runtime/py312/bin/python -B integration/tools/check_sources.py
../../runtime/py312/bin/python -B integration/tools/check_with_asyn_template.py
../../runtime/py312/bin/python -B integration/tools/preflight_servers.py
```

Expected: the first check preserves original/recovered expanded and blocked counts. The pinned-asyn candidate passes 22/22 macro files. Preflight passes 12 disconnected contracts; it must reject reads/writes. None of these outcomes means all devices PASS. Read this family's rows; another family's pass is not transferable. Original sources are unchanged.

1. Read the future-installation guide; confirm the exact Base/asyn/modbus/StreamDevice or Python dependency chain and architecture.

2. Create a new disabled profile under this project. Substitute the training namespace, local fixture endpoint and explicit finite timeouts; omit production paths, startup values and automatic output restore.

3. Resolve original missing templates using the recovery receipt. Review source hash, macro names, field counts and effective expanded database; repair only in the new working copy.

4. Build a minimal IOC using only the necessary drivers; list registered commands and load a read-only database. Unknown commands/fields or unresolved macros are failures.

5. Attach a local family-specific fake transport and exercise the normal and failure fixtures above. Record CA value, source timestamp, quality, request ID, acknowledgement ID and independently known fixture value.

6. Only after those checks, create a model-specific physical commissioning profile. Keep physical outputs disabled until its worksheet and measured acceptance are complete.

### Physical commissioning acceptance

Use these as acceptance requirements, not completed results. Set numerical tolerances and safe-state deadlines from the actual device specification before the run.

| Case | Required observation | Physical status |
|---|---|---|
| Identity and wiring | Model/revision/serial, ordered terminals, firmware, supply/polarity, cable drawing, range, isolation, reviewer | UNVERIFIED |
| Read-only known input | Compare at least 3 known fixture points with raw+engineering values and approved tolerance | NOT RUN |
| Invalid/stale/disconnect | Quality invalid; dependent new output requests inhibited; no cached GOOD permit | NOT RUN |
| Explicit low energy output | Only after operator enable; measure actual output independently, including clamp/limit | NOT RUN |
| STOP/cancel/timeout | Bounded stop, command queue cleared, inactive state measured; failed confirmation clearly reported | NOT RUN |
| Reconnect/restart/reopen | No reenable, motion, pulse or energizing replay; result reopen read only | NOT RUN |
| Record/rollback | Configuration/source hash, timestamps, sample/command log, independent reference, tolerance, operator/date, previous working profile | NOT RUN |

### Troubleshooting and completion boundary

Unknown IOC command: inspect the executable DBD/registrar/library versions; a template cannot create a missing driver. Missing template: use the source/dependency inventory and recovered candidate receipt. Wrong value: compare raw bytes/registers, status, scaling and independent reference before changing calibration. Repeated timeout: stop writes, inspect physical transport settings and stale state; do not repeat the last output automatically.

Completion of this guide means the family has a traceable integration specification and check path. It does not mean physical support is finished. Retain failed runs, previous working releases and the exact configuration.

### Source and update record

Manual ID: `server-wago_cooler`. Full inputs and SHA-256 are recorded in the integration manual catalogue. Rebuild after any source, dependency or evidence change.

[Integration catalogue](<../../integration/MANUAL_CATALOGUE.json>) · [Source audit](<../../integration/SERVER_SOURCE_INVENTORY.json>)

## 63. Frontend/SPIG/cave/switchyard vacuum, supplies and interlock logic {#manual-server-wago_frontend}

Manual edition 2026-10-25.1. This edition is a source-audited future-integration guide. Actual isolated tests, exported-page review and physical commissioning are independent evidence classes.

### What this integration does

Consolidate frontend, switchyard, vacuum, valves and supply definitions into explicit process-I/O ownership groups.

The target namespace is `TRAIN:SIM:LEGACY:WAGO_FRONTEND:`. This replacement namespace identifies future fixtures; it does not mean an IOC for this family is already implemented.

### Get one useful result first

Open the release simulator with `Start_Lab_Studio.command`, run the relevant supply/vacuum/thermal project and open the saved report. Then run the static/macro checks below. This provides a repeatable learning result while the physical adapter remains gated.

[Zero-to-one EPICS installation](<future-installation_EN.md>) · [Equipment and supplier guide](<purchasing_EN.md>)

### Source entry files and dependencies

| Item | Observed source value |
|---|---|
| Files | 23 |
| Direct record definitions | 80 |
| Substitution rows including historical variants | 219 |
| Interface | Modbus TCP |
| Required dependencies | EPICS Base; asyn; modbus; global_wago_templates |
| Current hardware evidence | NOT PERFORMED |

Inspect these entry files as text; do not execute them:

- `wago_frontend/st_frontend.cmd`
- `wago_frontend/st_just_calc_for_pressures.cmd`

### Complete local source list

Paths are relative to the nominated epics-servers-main source. Full hashes are in the inventory; the prefixes below are convenient cross-checks. Source licences are unestablished, so this guide does not redistribute raw legacy source.

| File | SHA-256 prefix |
|---|---|
| wago_frontend/adel-values.txt | e79f05eb7b82ca00 |
| wago_frontend/alias.db | 0c5d5937db3a5f7f |
| wago_frontend/calc.db | a153faab8c1f1b7c |
| wago_frontend/cave.substitutions | b8b5052970027c57 |
| wago_frontend/dump-valve-ilck.db | 5f8e366557c17081 |
| wago_frontend/dump-valve-ilck.substitutions | e3b0c44298fc1c14 |
| wago_frontend/hv-analog-read-ilck.substitutions | 6a7d22473e59255b |
| wago_frontend/ilck.db | 50cc18f8071ffd28 |
| wago_frontend/local_templates/ai_smooth.template | 84d8c7c604aaee5a |
| wago_frontend/local_templates/ai_smooth_for_keithley.template | 3ea0cc1554e54d6a |
| wago_frontend/local_templates/valve_interlock.template | a99d1e31614f15c0 |
| wago_frontend/pressure.substitutions | 011e6e9854070dec |
| wago_frontend/safety.db | cb7b324a337a6c89 |
| wago_frontend/safety.substitutions | 824b8bd4cbe3d5c6 |
| wago_frontend/spig.substitutions | a539e4574b53a647 |
| wago_frontend/st_frontend.cmd | 7c9f4a0c9ee67377 |
| wago_frontend/st_just_calc_for_pressures.cmd | ece6a51e99c21e40 |
| wago_frontend/swyard.substitutions | 0f71cd7c95a72f13 |
| wago_frontend/swyard2.db | de92c164b8cf0ce0 |
| wago_frontend/swyard2.substitutions | e33d7c16916df98e |
| wago_frontend/vacuum.substitutions | 19cc8fe94a86f444 |
| wago_frontend/valve_interlocks.substitutions | 5df8685f9564de18 |
| wago_frontend/valves_actuators_etc.substitutions | 49e226dcda8b6ee2 |

### Device-specific interpretation and repairs

1. This family contains many transport declarations and 219 source substitution rows including shared nodes. Decide one authoritative process map and one physical connection owner before merging with cooler/trap families.

2. The short bo rows in vacuum.substitutions omit an unused SCAN macro and are accepted. calc.db and ilck.db contain duplicate alarm fields that still require review. Inspect effective expanded fields and invalid-link behavior.

3. Analog pressure conversion, vacuum-dump valve interlock, radiation/safety status and actuator outputs have different evidence requirements. Keep safety functions in their separately reviewed hardware chain.

4. Test a read-only voltage fixture first, then one dummy valve request with two independent end-switch fixtures. Cover intermediate/contradictory positions, stale pressure, stop, restart and no saved-value replay.

### What is ready, missing or recovered

Original source: 2/11 full substitution files expanded; 9 remain blocked. Macro expansion is not database/driver/hardware validation.

Read-only recovered-template candidate: 8/11 full substitution files expanded; 3 remain blocked. Macro expansion is not database/driver/hardware validation.

New candidate using the recovered templates plus the pinned official asynRecord: 11/11 full files PASS macro expansion. The complete candidate set passes 22/22 files, producing 2788 record definitions. This does not replace the historical 19/22 receipt or establish an installed driver version.

Disconnected profile: `integration/profiles/wago_frontend.json` — `PASS`, 80 future contract names; read/write operations explicitly reject I/O while disconnected. Native driver: BLOCKED; physical device: UNVERIFIED.

Inventory found 28 unresolved load declarations (11 unique targets) and 10 parser findings in this family. External Base/module paths are prerequisites; absent local templates and startup files need recovery or an independently authored replacement.

15 short bo rows omit only the unused SCAN column in the inspected templates. These are accepted source conventions, not confirmed defects. Count/field review remains necessary when a template changes.

| Unresolved original target |
|---|
| $(EPICS_BASE)/db/asynRecord.db |
| $(EPICS_BASE)/dbd/modbusApp.dbd |
| ../global_wago_templates/WAGO_analog_IO.template |
| ../global_wago_templates/ai_average.template |
| ../global_wago_templates/ai_smooth.template |
| ../global_wago_templates/ao.template |
| ../global_wago_templates/bi_bit.template |
| ../global_wago_templates/bo_bit.template |
| ../global_wago_templates/bo_bit_with_HIGH.template |
| ../global_wago_templates/spellman_MPS_series_io_with_interlocks.template |
| \<LEGACY_PATH\>/modbus.dbd |

| Finding | Source / line | Detail |
|---|---|---|
| duplicate_record_fields | wago_frontend/calc.db:28 | HSV |
| duplicate_record_fields | wago_frontend/calc.db:54 | HSV |
| duplicate_record_fields | wago_frontend/calc.db:80 | HSV |
| duplicate_record_fields | wago_frontend/calc.db:105 | HSV |
| duplicate_record_fields | wago_frontend/calc.db:130 | HSV |
| duplicate_record_fields | wago_frontend/calc.db:154 | HSV |
| duplicate_record_fields | wago_frontend/calc.db:179 | HSV |
| duplicate_record_fields | wago_frontend/calc.db:305 | HSV |
| duplicate_record_fields | wago_frontend/calc.db:348 | HSV |
| duplicate_record_fields | wago_frontend/ilck.db:2 | ZSV |

Recovery review found 19 global-template candidates and 5 HPRF source/patch candidates. All 19 selected global templates matched the compared sibling tree; this is a bounded file comparison, not full-tree identity or an installed-version guarantee.

Recheck the linked receipts after repairs; do not replace a blocked result with a generic pass. Restored template files may differ from the historically installed revision.

[SOURCE_MACRO_CHECK](<../../integration/evidence/SOURCE_MACRO_CHECK.json>) · [SOURCE_MACRO_RECOVERY_CHECK](<../../integration/evidence/SOURCE_MACRO_RECOVERY_CHECK.json>) · [PINNED_ASYN_CHECK](<../../integration/evidence/SOURCE_PINNED_ASYN_CHECK.json>) · [SERVER_PREFLIGHT](<../../integration/evidence/SERVER_PREFLIGHT.json>)

### Equipment identity and connection drawing

Inventory each physical WAGO stack, gauge/controller, valve/actuator fail-state, analog supply and independent limit/monitor inputs. Source groups are logical beamline roles, not a complete purchase BOM.

The drawing below is a logical interface path, not approved physical wiring. Fill exact model/revision, supply, terminals, common/shield, direction and reviewer before connection.

```text
CA client -> isolated IOC -> serialized Modbus TCP owner
                          -> exact WAGO head -> ordered I/O + field feeds + end
                          -> low-energy fixture / independent measured feedback
```

| Interface | Connection | Verification |
|---|---|---|
| Ethernet | IOC to exact WAGO head | One owner, isolated test port; no inherited endpoint |
| System/field power | Verified supply domains and fuses | Calculate system/field/coil currents and jumper continuity |
| AI/DI | Known voltage/current/switch fixture | Exact terminal range, common/shield, polarity and valid status |
| AO/DO | DMM/dummy load only initially | Rated load, suppression, disabled startup, stop state |
| Independentfeedback | Separate measured monitor/limits | Do not label command/register echo as physical state |

Editable record: [CONNECTION_WORKSHEET.csv](<../../integration/reference/CONNECTION_WORKSHEET.csv>). No terminal numbers or voltage rails are inferred from names.

### Observed Modbus maps, not approved maps

FC/start/length are literal source declarations. The start value is the driver address, not a display style 40001 reference. The length counts bits for bit functions and 16 bit words for register functions. Numeric datatype 0 must be resolved against the chosen modbus release. Polled AO-image echo is not independent physical feedback.

| Source/line | Logical port | FC / start / n | Type/poll ms | Variant |
|---|---|---|---|---|
| st_frontend.cmd:63 | SPIG_DO | FC5 / 0 / 12 | 0 / 1 | source |
| st_frontend.cmd:65 | SPIG_DI | FC2 / 0 / 5 | 0 / 100 | source |
| st_frontend.cmd:67 | SPIG_AI | FC4 / 0 / 35 | 0 / 100 | source |
| st_frontend.cmd:69 | SPIG_AO | FC6 / 0 / 16 | 0 / 1 | source |
| st_frontend.cmd:77 | Cave_DO | FC5 / 0 / 4 | 0 / 1 | source |
| st_frontend.cmd:79 | Cave_AI | FC4 / 0 / 16 | 0 / 100 | source |
| st_frontend.cmd:81 | Cave_AO | FC6 / 0 / 16 | 0 / 1 | source |
| st_frontend.cmd:89 | SWYard_DO | FC5 / 0 / 16 | 0 / 1 | source |
| st_frontend.cmd:91 | SWYard_AI | FC4 / 0 / 40 | 0 / 100 | source |
| st_frontend.cmd:93 | SWYard_AO | FC6 / 0 / 36 | 0 / 1 | source |
| st_frontend.cmd:102 | SWYard2_DO | FC5 / 0 / 16 | 0 / 1 | source |
| st_frontend.cmd:104 | SWYard2_DI | FC2 / 0 / 16 | 0 / 100 | source |
| st_frontend.cmd:106 | SWYard2_AI | FC4 / 0 / 9 | 0 / 100 | source |
| st_frontend.cmd:107 | SWYard2_AI_signed | FC4 / 9 / 1 | 4 / 100 | source |
| st_frontend.cmd:116 | valves_fcs_etc1_DO | FC5 / 0 / 20 | 0 / 100 | source |
| st_frontend.cmd:118 | valves_fcs_etc1_DI | FC2 / 0 / 16 | 0 / 100 | source |
| st_frontend.cmd:123 | Trap_AI | FC4 / 0 / 12 | 0 / 100 | source |
| st_frontend.cmd:124 | Trap_DO | FC5 / 0 / 4 | 0 / 1 | source |
| st_frontend.cmd:125 | TrapExt_DO | FC5 / 0 / 6 | 0 / 1 | source |
| st_frontend.cmd:126 | TrapExt_AI | FC4 / 0 / 4 | 0 / 100 | source |
| st_frontend.cmd:148 | Prog3_DO | FC5 / 0 / 12 | 0 / 100 | source |
| st_frontend.cmd:149 | Prog3_DI | FC2 / 0 / 4 | 0 / 100 | source |
| st_frontend.cmd:150 | Prog3_AI | FC4 / 0 / 12 | 0 / 100 | source |
| st_frontend.cmd:151 | Prog3_FB_AI | FC4 / 256 / 8 | 0 / 100 | source |
| st_frontend.cmd:159 | Vacuum_DI | FC2 / 0 / 56 | 0 / 100 | source |
| st_frontend.cmd:160 | Vacuum_DO | FC5 / 0 / 48 | 0 / 1 | source |

Verify exact ordered modules, optional status/control bytes, signedness, bit/word order, scaling, watchdog and power-up behavior. Table rows never authorize a physical write.

### Zero-to-one build and offline check

Run from the release folder. The command below uses the installed official EPICS `msi` macro expander; it does not start an IOC or execute a startup file. Raw expansions remain private and generated summaries are redacted.

```sh
cd /Volumes/PSSD/codex/epics/releases/2026-10-25.1
../../runtime/py312/bin/python -B integration/tools/check_sources.py
../../runtime/py312/bin/python -B integration/tools/check_with_asyn_template.py
../../runtime/py312/bin/python -B integration/tools/preflight_servers.py
```

Expected: the first check preserves original/recovered expanded and blocked counts. The pinned-asyn candidate passes 22/22 macro files. Preflight passes 12 disconnected contracts; it must reject reads/writes. None of these outcomes means all devices PASS. Read this family's rows; another family's pass is not transferable. Original sources are unchanged.

1. Read the future-installation guide; confirm the exact Base/asyn/modbus/StreamDevice or Python dependency chain and architecture.

2. Create a new disabled profile under this project. Substitute the training namespace, local fixture endpoint and explicit finite timeouts; omit production paths, startup values and automatic output restore.

3. Resolve original missing templates using the recovery receipt. Review source hash, macro names, field counts and effective expanded database; repair only in the new working copy.

4. Build a minimal IOC using only the necessary drivers; list registered commands and load a read-only database. Unknown commands/fields or unresolved macros are failures.

5. Attach a local family-specific fake transport and exercise the normal and failure fixtures above. Record CA value, source timestamp, quality, request ID, acknowledgement ID and independently known fixture value.

6. Only after those checks, create a model-specific physical commissioning profile. Keep physical outputs disabled until its worksheet and measured acceptance are complete.

### Physical commissioning acceptance

Use these as acceptance requirements, not completed results. Set numerical tolerances and safe-state deadlines from the actual device specification before the run.

| Case | Required observation | Physical status |
|---|---|---|
| Identity and wiring | Model/revision/serial, ordered terminals, firmware, supply/polarity, cable drawing, range, isolation, reviewer | UNVERIFIED |
| Read-only known input | Compare at least 3 known fixture points with raw+engineering values and approved tolerance | NOT RUN |
| Invalid/stale/disconnect | Quality invalid; dependent new output requests inhibited; no cached GOOD permit | NOT RUN |
| Explicit low energy output | Only after operator enable; measure actual output independently, including clamp/limit | NOT RUN |
| STOP/cancel/timeout | Bounded stop, command queue cleared, inactive state measured; failed confirmation clearly reported | NOT RUN |
| Reconnect/restart/reopen | No reenable, motion, pulse or energizing replay; result reopen read only | NOT RUN |
| Record/rollback | Configuration/source hash, timestamps, sample/command log, independent reference, tolerance, operator/date, previous working profile | NOT RUN |

### Troubleshooting and completion boundary

Unknown IOC command: inspect the executable DBD/registrar/library versions; a template cannot create a missing driver. Missing template: use the source/dependency inventory and recovered candidate receipt. Wrong value: compare raw bytes/registers, status, scaling and independent reference before changing calibration. Repeated timeout: stop writes, inspect physical transport settings and stale state; do not repeat the last output automatically.

Completion of this guide means the family has a traceable integration specification and check path. It does not mean physical support is finished. Retain failed runs, previous working releases and the exact configuration.

### Source and update record

Manual ID: `server-wago_frontend`. Full inputs and SHA-256 are recorded in the integration manual catalogue. Rebuild after any source, dependency or evidence change.

[Integration catalogue](<../../integration/MANUAL_CATALOGUE.json>) · [Source audit](<../../integration/SERVER_SOURCE_INVENTORY.json>)

## 64. Gas-recycling enable conditioned on exhaust/blower status {#manual-server-wago_igisol_gas_recycling}

Manual edition 2026-10-25.1. This edition is a source-audited future-integration guide. Actual isolated tests, exported-page review and physical commissioning are independent evidence classes.

### What this integration does

Represent gas-recycling requests conditional on exhaust/blower state, first with digital fixtures.

The target namespace is `TRAIN:SIM:LEGACY:WAGO_IGISOL_GAS_RECYCLING:`. This replacement namespace identifies future fixtures; it does not mean an IOC for this family is already implemented.

### Get one useful result first

Open the release simulator with `Start_Lab_Studio.command`, run the relevant supply/vacuum/thermal project and open the saved report. Then run the static/macro checks below. This provides a repeatable learning result while the physical adapter remains gated.

[Zero-to-one EPICS installation](<future-installation_EN.md>) · [Equipment and supplier guide](<purchasing_EN.md>)

### Source entry files and dependencies

| Item | Observed source value |
|---|---|
| Files | 3 |
| Direct record definitions | 1 |
| Substitution rows including historical variants | 3 |
| Interface | Modbus TCP |
| Required dependencies | EPICS Base; asyn; modbus; global_wago_templates |
| Current hardware evidence | NOT PERFORMED |

Inspect these entry files as text; do not execute them:

- `wago_igisol_gas_recycling/st_igisol_gas_recycling.cmd`

### Complete local source list

Paths are relative to the nominated epics-servers-main source. Full hashes are in the inventory; the prefixes below are convenient cross-checks. Source licences are unestablished, so this guide does not redistribute raw legacy source.

| File | SHA-256 prefix |
|---|---|
| wago_igisol_gas_recycling/igisol_gas_recycling.db | 7c7a1bb4f2ee9160 |
| wago_igisol_gas_recycling/igisol_gas_recycling.substitutions | b9fef1215da8790d |
| wago_igisol_gas_recycling/st_igisol_gas_recycling.cmd | 1483166c8f2210ff |

### Device-specific interpretation and repairs

1. The family has only one direct database record plus three substitution rows. A software test permit starts true in the source; it must not become a default-true physical permit.

2. Treat an output request and blower/exhaust measured feedback as separate channels. Confirm polarity and whether a loss of power closes or opens the recycling path.

3. Test truth table with normal exhaust, stopped blower, contradictory feedback, broken wire, stale/disconnected input and a delayed DO acknowledgement.

4. Use a low-voltage indicator instead of a gas valve initially. STOP, disconnect and restart must not resume gas recycling; operator reset and explicit request are required.

### What is ready, missing or recovered

Original source: 0/1 full substitution files expanded; 1 remain blocked. Macro expansion is not database/driver/hardware validation.

Read-only recovered-template candidate: 1/1 full substitution files expanded; 0 remain blocked. Macro expansion is not database/driver/hardware validation.

New candidate using the recovered templates plus the pinned official asynRecord: 1/1 full files PASS macro expansion. The complete candidate set passes 22/22 files, producing 2788 record definitions. This does not replace the historical 19/22 receipt or establish an installed driver version.

Disconnected profile: `integration/profiles/wago_igisol_gas_recycling.json` — `PASS`, 1 future contract names; read/write operations explicitly reject I/O while disconnected. Native driver: BLOCKED; physical device: UNVERIFIED.

Inventory found 4 unresolved load declarations (4 unique targets) and 0 parser findings in this family. External Base/module paths are prerequisites; absent local templates and startup files need recovery or an independently authored replacement.

| Unresolved original target |
|---|
| $(EPICS_BASE)/dbd/modbusApp.dbd |
| ../global_wago_templates/bi_bit.template |
| ../global_wago_templates/bo_bit.template |
| ../global_wago_templates/wago_DO_control_with_interlocks.template |

Recovery review found 19 global-template candidates and 5 HPRF source/patch candidates. All 19 selected global templates matched the compared sibling tree; this is a bounded file comparison, not full-tree identity or an installed-version guarantee.

Recheck the linked receipts after repairs; do not replace a blocked result with a generic pass. Restored template files may differ from the historically installed revision.

[SOURCE_MACRO_CHECK](<../../integration/evidence/SOURCE_MACRO_CHECK.json>) · [SOURCE_MACRO_RECOVERY_CHECK](<../../integration/evidence/SOURCE_MACRO_RECOVERY_CHECK.json>) · [PINNED_ASYN_CHECK](<../../integration/evidence/SOURCE_PINNED_ASYN_CHECK.json>) · [SERVER_PREFLIGHT](<../../integration/evidence/SERVER_PREFLIGHT.json>)

### Equipment identity and connection drawing

Identify real blower/exhaust feedback, recycling actuator type, fail-state and separately designed gas/process protection. A software test-interlock record cannot certify the process.

The drawing below is a logical interface path, not approved physical wiring. Fill exact model/revision, supply, terminals, common/shield, direction and reviewer before connection.

```text
CA client -> isolated IOC -> serialized Modbus TCP owner
                          -> exact WAGO head -> ordered I/O + field feeds + end
                          -> low-energy fixture / independent measured feedback
```

| Interface | Connection | Verification |
|---|---|---|
| Ethernet | IOC to exact WAGO head | One owner, isolated test port; no inherited endpoint |
| System/field power | Verified supply domains and fuses | Calculate system/field/coil currents and jumper continuity |
| AI/DI | Known voltage/current/switch fixture | Exact terminal range, common/shield, polarity and valid status |
| AO/DO | DMM/dummy load only initially | Rated load, suppression, disabled startup, stop state |
| Independentfeedback | Separate measured monitor/limits | Do not label command/register echo as physical state |

Editable record: [CONNECTION_WORKSHEET.csv](<../../integration/reference/CONNECTION_WORKSHEET.csv>). No terminal numbers or voltage rails are inferred from names.

### Observed Modbus maps, not approved maps

FC/start/length are literal source declarations. The start value is the driver address, not a display style 40001 reference. The length counts bits for bit functions and 16 bit words for register functions. Numeric datatype 0 must be resolved against the chosen modbus release. Polled AO-image echo is not independent physical feedback.

| Source/line | Logical port | FC / start / n | Type/poll ms | Variant |
|---|---|---|---|---|
| st_igisol_gas_recycling.cmd:33 | Upstairs_Ground_DI | FC2 / 2 / 2 | 0 / 100 | source |
| st_igisol_gas_recycling.cmd:37 | valves_fcs_etc1_DO | FC5 / 16 / 4 | 0 / 100 | source |

Verify exact ordered modules, optional status/control bytes, signedness, bit/word order, scaling, watchdog and power-up behavior. Table rows never authorize a physical write.

### Zero-to-one build and offline check

Run from the release folder. The command below uses the installed official EPICS `msi` macro expander; it does not start an IOC or execute a startup file. Raw expansions remain private and generated summaries are redacted.

```sh
cd /Volumes/PSSD/codex/epics/releases/2026-10-25.1
../../runtime/py312/bin/python -B integration/tools/check_sources.py
../../runtime/py312/bin/python -B integration/tools/check_with_asyn_template.py
../../runtime/py312/bin/python -B integration/tools/preflight_servers.py
```

Expected: the first check preserves original/recovered expanded and blocked counts. The pinned-asyn candidate passes 22/22 macro files. Preflight passes 12 disconnected contracts; it must reject reads/writes. None of these outcomes means all devices PASS. Read this family's rows; another family's pass is not transferable. Original sources are unchanged.

1. Read the future-installation guide; confirm the exact Base/asyn/modbus/StreamDevice or Python dependency chain and architecture.

2. Create a new disabled profile under this project. Substitute the training namespace, local fixture endpoint and explicit finite timeouts; omit production paths, startup values and automatic output restore.

3. Resolve original missing templates using the recovery receipt. Review source hash, macro names, field counts and effective expanded database; repair only in the new working copy.

4. Build a minimal IOC using only the necessary drivers; list registered commands and load a read-only database. Unknown commands/fields or unresolved macros are failures.

5. Attach a local family-specific fake transport and exercise the normal and failure fixtures above. Record CA value, source timestamp, quality, request ID, acknowledgement ID and independently known fixture value.

6. Only after those checks, create a model-specific physical commissioning profile. Keep physical outputs disabled until its worksheet and measured acceptance are complete.

### Physical commissioning acceptance

Use these as acceptance requirements, not completed results. Set numerical tolerances and safe-state deadlines from the actual device specification before the run.

| Case | Required observation | Physical status |
|---|---|---|
| Identity and wiring | Model/revision/serial, ordered terminals, firmware, supply/polarity, cable drawing, range, isolation, reviewer | UNVERIFIED |
| Read-only known input | Compare at least 3 known fixture points with raw+engineering values and approved tolerance | NOT RUN |
| Invalid/stale/disconnect | Quality invalid; dependent new output requests inhibited; no cached GOOD permit | NOT RUN |
| Explicit low energy output | Only after operator enable; measure actual output independently, including clamp/limit | NOT RUN |
| STOP/cancel/timeout | Bounded stop, command queue cleared, inactive state measured; failed confirmation clearly reported | NOT RUN |
| Reconnect/restart/reopen | No reenable, motion, pulse or energizing replay; result reopen read only | NOT RUN |
| Record/rollback | Configuration/source hash, timestamps, sample/command log, independent reference, tolerance, operator/date, previous working profile | NOT RUN |

### Troubleshooting and completion boundary

Unknown IOC command: inspect the executable DBD/registrar/library versions; a template cannot create a missing driver. Missing template: use the source/dependency inventory and recovered candidate receipt. Wrong value: compare raw bytes/registers, status, scaling and independent reference before changing calibration. Repeated timeout: stop writes, inspect physical transport settings and stale state; do not repeat the last output automatically.

Completion of this guide means the family has a traceable integration specification and check path. It does not mean physical support is finished. Retain failed runs, previous working releases and the exact configuration.

### Source and update record

Manual ID: `server-wago_igisol_gas_recycling`. Full inputs and SHA-256 are recorded in the integration manual catalogue. Rebuild after any source, dependency or evidence change.

[Integration catalogue](<../../integration/MANUAL_CATALOGUE.json>) · [Source audit](<../../integration/SERVER_SOURCE_INVENTORY.json>)

## 65. WAGO MR-TOF I/O, Spellman analog control, temperature and relay selection {#manual-server-wago_mrtof}

Manual edition 2026-10-25.1. This edition is a source-audited future-integration guide. Actual isolated tests, exported-page review and physical commissioning are independent evidence classes.

### What this integration does

Reuse MR-TOF WAGO I/O, Spellman analog scaling, temperature and relay-selection definitions as a future adapter specification.

The target namespace is `TRAIN:SIM:LEGACY:WAGO_MRTOF:`. This replacement namespace identifies future fixtures; it does not mean an IOC for this family is already implemented.

### Get one useful result first

Open the release simulator with `Start_Lab_Studio.command`, run the relevant supply/vacuum/thermal project and open the saved report. Then run the static/macro checks below. This provides a repeatable learning result while the physical adapter remains gated.

[Zero-to-one EPICS installation](<future-installation_EN.md>) · [Equipment and supplier guide](<purchasing_EN.md>)

### Source entry files and dependencies

| Item | Observed source value |
|---|---|
| Files | 44 |
| Direct record definitions | 53 |
| Substitution rows including historical variants | 18 |
| Interface | Modbus TCP |
| Required dependencies | EPICS Base; asyn; modbus |
| Current hardware evidence | NOT PERFORMED |

Inspect these entry files as text; do not execute them:

- `wago_mrtof/st_original.cmd`
- `wago_mrtof/st_wago_mrtof.cmd`

### Complete local source list

Paths are relative to the nominated epics-servers-main source. Full hashes are in the inventory; the prefixes below are convenient cross-checks. Source licences are unestablished, so this guide does not redistribute raw legacy source.

| File | SHA-256 prefix |
|---|---|
| wago_mrtof/alias.db | 06844fb9c686781c |
| wago_mrtof/commands_used_to_start_epics.txt | e09cb9457731fe36 |
| wago_mrtof/db/WAGO_analog_IO.template | f08bc7aec5552993 |
| wago_mrtof/db/ai.template | b5fb6cac3794324f |
| wago_mrtof/db/aiFloat64.template | 05d948cced715e53 |
| wago_mrtof/db/ai_average.template | b34fb8b4b08d42d3 |
| wago_mrtof/db/ai_rawvalue.template | d06069d47bbd96c9 |
| wago_mrtof/db/ai_smooth.template | 60995b6c4e013b26 |
| wago_mrtof/db/ai_smooth_linear_conversion.template | fa4267f74c40c8eb |
| wago_mrtof/db/ao.template | 66d808731afec513 |
| wago_mrtof/db/aoFloat64.template | f8bc1a23d1032ecb |
| wago_mrtof/db/aoOffline.template | 89356c9641883269 |
| wago_mrtof/db/aoOfflineIL.template | 687ace7817ab02af |
| wago_mrtof/db/asynRecord.template | 294e934f65baec29 |
| wago_mrtof/db/bi_bit.template | c3f8c825952e9302 |
| wago_mrtof/db/bi_word.template | 9e95ea1e73293e41 |
| wago_mrtof/db/boOffline.template | 5e97fcfa9d1ac5a6 |
| wago_mrtof/db/bo_bit.template | 167b8191380d20c0 |
| wago_mrtof/db/bo_bit_with_HIGH.template | b4135c848937ffe9 |
| wago_mrtof/db/bo_enable.template | ac965fcacfd4b6a8 |
| wago_mrtof/db/bo_word.template | 517534a711c28ad5 |
| wago_mrtof/db/calcPressure.template | 45b840e86d53cb85 |
| wago_mrtof/db/calcPressureCapacitive.template | 47b9c1c8332edec6 |
| wago_mrtof/db/calcPressureHighPressureHe.template | 712bda14a04e9db6 |
| wago_mrtof/db/calcoutInitOnOffOffline.template | c09e33a21bbdb4b3 |
| wago_mrtof/db/calcoutInitValueOffline.template | 4a3faf29ff598b96 |
| wago_mrtof/db/calcoutOffline.template | 0a744ab32e1e3509 |
| wago_mrtof/db/dfanoutOffline.template | fbe17089ae82b65e |
| wago_mrtof/db/fanoutOffline.template | 0d4ab9eb215b805a |
| wago_mrtof/db/intarray_in.template | b26106162b9b5267 |
| wago_mrtof/db/intarray_out.template | 4c43c1d43df9c886 |
| wago_mrtof/db/longin.template | 53062f9e204aa585 |
| wago_mrtof/db/longinInt32.template | 62669780185af12d |
| wago_mrtof/db/longout.template | 7219bdff44e24204 |
| wago_mrtof/db/longoutInt32.template | 8e9cd584729c44df |
| wago_mrtof/db/mbbiDirect.template | 39f83a108f1e0055 |
| wago_mrtof/db/mbboDirect.template | 30abc3afb5edd362 |
| wago_mrtof/db/poll_delay.template | 14f80f1391100218 |
| wago_mrtof/db/statistics.template | fab31858848f7faf |
| wago_mrtof/dc1_calibration.txt | e3b0c44298fc1c14 |
| wago_mrtof/mrtof.substitutions | 0d2e0f53342c7f6e |
| wago_mrtof/spellman_calib.txt | a3e103ef186e5195 |
| wago_mrtof/st_original.cmd | 3758fac9494fc544 |
| wago_mrtof/st_wago_mrtof.cmd | 64fd2975983df116 |

### Device-specific interpretation and repairs

1. The folder includes a large local db template library, but some substitutions still refer to external global templates. A similarly named local file is a recovery candidate, not proof of original equivalence.

2. st_original.cmd is historical; choose st_wago_mrtof.cmd deliberately. Preserve calibration text as source evidence and transcribe only verified model/serial-specific coefficients into a new profile.

3. aoOffline, init-value and init-on/off templates express offline/initialisation behavior, not proof that loading them is harmless. Review every PINI, forward link and initial output before any actual IOC load.

4. Fixture tests must separate command voltage, AO-image echo, supply monitor and independent DMM. Add signedness/polarity, relay selection conflicts, temperature invalid/open-wire, STOP and restart-no-replay cases.

### What is ready, missing or recovered

Original source: 0/1 full substitution files expanded; 1 remain blocked. Macro expansion is not database/driver/hardware validation.

Read-only recovered-template candidate: 1/1 full substitution files expanded; 0 remain blocked. Macro expansion is not database/driver/hardware validation.

New candidate using the recovered templates plus the pinned official asynRecord: 1/1 full files PASS macro expansion. The complete candidate set passes 22/22 files, producing 2788 record definitions. This does not replace the historical 19/22 receipt or establish an installed driver version.

Disconnected profile: `integration/profiles/wago_mrtof.json` — `PASS`, 53 future contract names; read/write operations explicitly reject I/O while disconnected. Native driver: BLOCKED; physical device: UNVERIFIED.

Inventory found 5 unresolved load declarations (5 unique targets) and 0 parser findings in this family. External Base/module paths are prerequisites; absent local templates and startup files need recovery or an independently authored replacement.

| Unresolved original target |
|---|
| $(EPICS_BASE)/dbd/modbusApp.dbd |
| ../global_wago_templates/ai_average.template |
| ../global_wago_templates/bo_bit_with_HIGH.template |
| \<LEGACY_PATH\>/modbus.dbd |
| envPaths |

Recovery review found 19 global-template candidates and 5 HPRF source/patch candidates. All 19 selected global templates matched the compared sibling tree; this is a bounded file comparison, not full-tree identity or an installed-version guarantee.

Recheck the linked receipts after repairs; do not replace a blocked result with a generic pass. Restored template files may differ from the historically installed revision.

[SOURCE_MACRO_CHECK](<../../integration/evidence/SOURCE_MACRO_CHECK.json>) · [SOURCE_MACRO_RECOVERY_CHECK](<../../integration/evidence/SOURCE_MACRO_RECOVERY_CHECK.json>) · [PINNED_ASYN_CHECK](<../../integration/evidence/SOURCE_PINNED_ASYN_CHECK.json>) · [SERVER_PREFLIGHT](<../../integration/evidence/SERVER_PREFLIGHT.json>)

### Equipment identity and connection drawing

Identify the WAGO head/terminals, actual Spellman model/polarity and analog ranges, temperature sensor/interface, relays/loads and independent voltage/current feedback.

The drawing below is a logical interface path, not approved physical wiring. Fill exact model/revision, supply, terminals, common/shield, direction and reviewer before connection.

```text
CA client -> isolated IOC -> serialized Modbus TCP owner
                          -> exact WAGO head -> ordered I/O + field feeds + end
                          -> low-energy fixture / independent measured feedback
```

| Interface | Connection | Verification |
|---|---|---|
| Ethernet | IOC to exact WAGO head | One owner, isolated test port; no inherited endpoint |
| System/field power | Verified supply domains and fuses | Calculate system/field/coil currents and jumper continuity |
| AI/DI | Known voltage/current/switch fixture | Exact terminal range, common/shield, polarity and valid status |
| AO/DO | DMM/dummy load only initially | Rated load, suppression, disabled startup, stop state |
| Independentfeedback | Separate measured monitor/limits | Do not label command/register echo as physical state |

Editable record: [CONNECTION_WORKSHEET.csv](<../../integration/reference/CONNECTION_WORKSHEET.csv>). No terminal numbers or voltage rails are inferred from names.

### Observed Modbus maps, not approved maps

FC/start/length are literal source declarations. The start value is the driver address, not a display style 40001 reference. The length counts bits for bit functions and 16 bit words for register functions. Numeric datatype 0 must be resolved against the chosen modbus release. Polled AO-image echo is not independent physical feedback.

| Source/line | Logical port | FC / start / n | Type/poll ms | Variant |
|---|---|---|---|---|
| st_original.cmd:35 | MRTOF_AI | FC4 / 0 / 4 | 0 / 100 | historical |
| st_original.cmd:37 | MRTOF_AO | FC6 / 0 / 4 | 0 / 1 | historical |
| st_original.cmd:39 | MRTOF_DO | FC5 / 0 / 6 | 0 / 1 | historical |
| st_original.cmd:41 | MRTOF_DI | FC2 / 0 / 2 | 0 / 100 | historical |
| st_wago_mrtof.cmd:31 | MRTOF_AI_TEMP | FC4 / 0 / 8 | 4 / 1 | source |
| st_wago_mrtof.cmd:32 | MRTOF_AI | FC4 / 0 / 8 | 0 / 100 | source |
| st_wago_mrtof.cmd:34 | MRTOF_AO | FC6 / 0 / 4 | 0 / 1 | source |
| st_wago_mrtof.cmd:36 | MRTOF_DO | FC5 / 0 / 14 | 0 / 1 | source |
| st_wago_mrtof.cmd:38 | MRTOF_DI | FC2 / 0 / 2 | 0 / 100 | source |

Verify exact ordered modules, optional status/control bytes, signedness, bit/word order, scaling, watchdog and power-up behavior. Table rows never authorize a physical write.

### Zero-to-one build and offline check

Run from the release folder. The command below uses the installed official EPICS `msi` macro expander; it does not start an IOC or execute a startup file. Raw expansions remain private and generated summaries are redacted.

```sh
cd /Volumes/PSSD/codex/epics/releases/2026-10-25.1
../../runtime/py312/bin/python -B integration/tools/check_sources.py
../../runtime/py312/bin/python -B integration/tools/check_with_asyn_template.py
../../runtime/py312/bin/python -B integration/tools/preflight_servers.py
```

Expected: the first check preserves original/recovered expanded and blocked counts. The pinned-asyn candidate passes 22/22 macro files. Preflight passes 12 disconnected contracts; it must reject reads/writes. None of these outcomes means all devices PASS. Read this family's rows; another family's pass is not transferable. Original sources are unchanged.

1. Read the future-installation guide; confirm the exact Base/asyn/modbus/StreamDevice or Python dependency chain and architecture.

2. Create a new disabled profile under this project. Substitute the training namespace, local fixture endpoint and explicit finite timeouts; omit production paths, startup values and automatic output restore.

3. Resolve original missing templates using the recovery receipt. Review source hash, macro names, field counts and effective expanded database; repair only in the new working copy.

4. Build a minimal IOC using only the necessary drivers; list registered commands and load a read-only database. Unknown commands/fields or unresolved macros are failures.

5. Attach a local family-specific fake transport and exercise the normal and failure fixtures above. Record CA value, source timestamp, quality, request ID, acknowledgement ID and independently known fixture value.

6. Only after those checks, create a model-specific physical commissioning profile. Keep physical outputs disabled until its worksheet and measured acceptance are complete.

### Physical commissioning acceptance

Use these as acceptance requirements, not completed results. Set numerical tolerances and safe-state deadlines from the actual device specification before the run.

| Case | Required observation | Physical status |
|---|---|---|
| Identity and wiring | Model/revision/serial, ordered terminals, firmware, supply/polarity, cable drawing, range, isolation, reviewer | UNVERIFIED |
| Read-only known input | Compare at least 3 known fixture points with raw+engineering values and approved tolerance | NOT RUN |
| Invalid/stale/disconnect | Quality invalid; dependent new output requests inhibited; no cached GOOD permit | NOT RUN |
| Explicit low energy output | Only after operator enable; measure actual output independently, including clamp/limit | NOT RUN |
| STOP/cancel/timeout | Bounded stop, command queue cleared, inactive state measured; failed confirmation clearly reported | NOT RUN |
| Reconnect/restart/reopen | No reenable, motion, pulse or energizing replay; result reopen read only | NOT RUN |
| Record/rollback | Configuration/source hash, timestamps, sample/command log, independent reference, tolerance, operator/date, previous working profile | NOT RUN |

### Troubleshooting and completion boundary

Unknown IOC command: inspect the executable DBD/registrar/library versions; a template cannot create a missing driver. Missing template: use the source/dependency inventory and recovered candidate receipt. Wrong value: compare raw bytes/registers, status, scaling and independent reference before changing calibration. Repeated timeout: stop writes, inspect physical transport settings and stale state; do not repeat the last output automatically.

Completion of this guide means the family has a traceable integration specification and check path. It does not mean physical support is finished. Retain failed runs, previous working releases and the exact configuration.

### Source and update record

Manual ID: `server-wago_mrtof`. Full inputs and SHA-256 are recorded in the integration manual catalogue. Rebuild after any source, dependency or evidence change.

[Integration catalogue](<../../integration/MANUAL_CATALOGUE.json>) · [Source audit](<../../integration/SERVER_SOURCE_INVENTORY.json>)

## 66. Trap/platform/extraction I/O, steering and bend calculations {#manual-server-wago_trap}

Manual edition 2026-10-25.1. This edition is a source-audited future-integration guide. Actual isolated tests, exported-page review and physical commissioning are independent evidence classes.

### What this integration does

Map trap/platform/extraction analog control and bend/pressure calculations with explicit shared-node ownership.

The target namespace is `TRAIN:SIM:LEGACY:WAGO_TRAP:`. This replacement namespace identifies future fixtures; it does not mean an IOC for this family is already implemented.

### Get one useful result first

Open the release simulator with `Start_Lab_Studio.command`, run the relevant supply/vacuum/thermal project and open the saved report. Then run the static/macro checks below. This provides a repeatable learning result while the physical adapter remains gated.

[Zero-to-one EPICS installation](<future-installation_EN.md>) · [Equipment and supplier guide](<purchasing_EN.md>)

### Source entry files and dependencies

| Item | Observed source value |
|---|---|
| Files | 22 |
| Direct record definitions | 28 |
| Substitution rows including historical variants | 44 |
| Interface | Modbus TCP |
| Required dependencies | EPICS Base; asyn; modbus; global_wago_templates |
| Current hardware evidence | NOT PERFORMED |

Inspect these entry files as text; do not execute them:

- `wago_trap/st.cmd`
- `wago_trap/st_bk.cmd`

### Complete local source list

Paths are relative to the nominated epics-servers-main source. Full hashes are in the inventory; the prefixes below are convenient cross-checks. Source licences are unestablished, so this guide does not redistribute raw legacy source.

| File | SHA-256 prefix |
|---|---|
| wago_trap/adel-values.txt | ff852655e2771eaf |
| wago_trap/alias.db | a94ee96d0640c752 |
| wago_trap/pid.txt | 497809d49fdee963 |
| wago_trap/pressure_calib.db | 8782cfa91d784580 |
| wago_trap/st.cmd | 9ae824eb89dad542 |
| wago_trap/st_bk.cmd | 22b2d9e17d3f3d91 |
| wago_trap/templates/ai.template | 7224d1e76b3be9dc |
| wago_trap/templates/ai_average.template | e93a298e44b8913c |
| wago_trap/templates/ai_smooth.template | 84d8c7c604aaee5a |
| wago_trap/templates/ai_smooth_for_keithley.template | 3ea0cc1554e54d6a |
| wago_trap/templates/ai_wago_alarms.template | a64cd022bbe0934b |
| wago_trap/templates/ao.template | d469cbbdb931d88e |
| wago_trap/templates/ao_wago_alarms.template | 6cb2843b43406fa3 |
| wago_trap/templates/asynRecord.template | 294e934f65baec29 |
| wago_trap/templates/bi_bit.template | 0736bbb48f1fb783 |
| wago_trap/templates/bi_word.template | 9e95ea1e73293e41 |
| wago_trap/templates/bo_bit.template | 0312093f865d34e2 |
| wago_trap/templates/bo_bit_with_HIGH.template | 247a9a4b3dce079e |
| wago_trap/templates/wago_ai.template | 7224d1e76b3be9dc |
| wago_trap/templates/wago_ao.template | 66d808731afec513 |
| wago_trap/trap.substitutions | bcb69ba17faae6af |
| wago_trap/trapbend.db | bfc4173578cc0649 |

### Device-specific interpretation and repairs

1. st.cmd and st_bk.cmd are alternative historical maps; do not combine their channel counts. The full observed map table retains each source locator so variants remain distinguishable.

2. Symmetric/asymmetric analog templates and trapbend calculations must be validated with known polarity/scale fixtures. Mathematical reversal is not measured field or electrode voltage.

3. Pressure calibration and current smoothing retain older coefficients and averaging behavior; verify signal units and source timestamp after filtering. Stop processing stale inputs as if they were new measurements.

4. Test one analog input first, then one low dummy output, derived bend values, output clamp, shared transport conflict, STOP, reconnect and restart. Platform supplies remain physically disconnected until isolation is approved.

### What is ready, missing or recovered

Original source: 0/1 full substitution files expanded; 1 remain blocked. Macro expansion is not database/driver/hardware validation.

Read-only recovered-template candidate: 1/1 full substitution files expanded; 0 remain blocked. Macro expansion is not database/driver/hardware validation.

New candidate using the recovered templates plus the pinned official asynRecord: 1/1 full files PASS macro expansion. The complete candidate set passes 22/22 files, producing 2788 record definitions. This does not replace the historical 19/22 receipt or establish an installed driver version.

Disconnected profile: `integration/profiles/wago_trap.json` — `PASS`, 28 future contract names; read/write operations explicitly reject I/O while disconnected. Native driver: BLOCKED; physical device: UNVERIFIED.

Inventory found 6 unresolved load declarations (5 unique targets) and 0 parser findings in this family. External Base/module paths are prerequisites; absent local templates and startup files need recovery or an independently authored replacement.

| Unresolved original target |
|---|
| $(EPICS_BASE)/dbd/modbusApp.dbd |
| ../global_wago_templates/WAGO_analog_IO.template |
| ../global_wago_templates/WAGO_analog_IO_asym.template |
| ../global_wago_templates/ai_average_v2.template |
| ../global_wago_templates/bo_bit_with_HIGH.template |

Recovery review found 19 global-template candidates and 5 HPRF source/patch candidates. All 19 selected global templates matched the compared sibling tree; this is a bounded file comparison, not full-tree identity or an installed-version guarantee.

Recheck the linked receipts after repairs; do not replace a blocked result with a generic pass. Restored template files may differ from the historically installed revision.

[SOURCE_MACRO_CHECK](<../../integration/evidence/SOURCE_MACRO_CHECK.json>) · [SOURCE_MACRO_RECOVERY_CHECK](<../../integration/evidence/SOURCE_MACRO_RECOVERY_CHECK.json>) · [PINNED_ASYN_CHECK](<../../integration/evidence/SOURCE_PINNED_ASYN_CHECK.json>) · [SERVER_PREFLIGHT](<../../integration/evidence/SERVER_PREFLIGHT.json>)

### Equipment identity and connection drawing

Inventory platform/extraction WAGO stacks, supply programming/monitor channels, pressure gauges and grounding/isolation. Electrode/magnet transfer functions are device-specific.

The drawing below is a logical interface path, not approved physical wiring. Fill exact model/revision, supply, terminals, common/shield, direction and reviewer before connection.

```text
CA client -> isolated IOC -> serialized Modbus TCP owner
                          -> exact WAGO head -> ordered I/O + field feeds + end
                          -> low-energy fixture / independent measured feedback
```

| Interface | Connection | Verification |
|---|---|---|
| Ethernet | IOC to exact WAGO head | One owner, isolated test port; no inherited endpoint |
| System/field power | Verified supply domains and fuses | Calculate system/field/coil currents and jumper continuity |
| AI/DI | Known voltage/current/switch fixture | Exact terminal range, common/shield, polarity and valid status |
| AO/DO | DMM/dummy load only initially | Rated load, suppression, disabled startup, stop state |
| Independentfeedback | Separate measured monitor/limits | Do not label command/register echo as physical state |

Editable record: [CONNECTION_WORKSHEET.csv](<../../integration/reference/CONNECTION_WORKSHEET.csv>). No terminal numbers or voltage rails are inferred from names.

### Observed Modbus maps, not approved maps

FC/start/length are literal source declarations. The start value is the driver address, not a display style 40001 reference. The length counts bits for bit functions and 16 bit words for register functions. Numeric datatype 0 must be resolved against the chosen modbus release. Polled AO-image echo is not independent physical feedback.

| Source/line | Logical port | FC / start / n | Type/poll ms | Variant |
|---|---|---|---|---|
| st.cmd:31 | Trap_AI | FC4 / 0 / 16 | 0 / 100 | source |
| st.cmd:32 | Trap_AO | FC6 / 0 / 8 | 0 / 1 | source |
| st.cmd:33 | Trap_DO | FC5 / 0 / 8 | 0 / 1 | source |
| st.cmd:35 | Trap_platform_AI | FC4 / 0 / 12 | 0 / 100 | source |
| st.cmd:36 | Trap_platform_AO | FC6 / 0 / 8 | 0 / 1 | source |
| st.cmd:37 | Trap_platform_DO | FC5 / 0 / 4 | 0 / 1 | source |
| st.cmd:39 | TrapExt_DI | FC2 / 0 / 2 | 0 / 100 | source |
| st.cmd:40 | TrapExt_DO | FC5 / 0 / 12 | 0 / 1 | source |
| st.cmd:41 | TrapExt_AI | FC4 / 0 / 22 | 0 / 100 | source |
| st.cmd:42 | TrapExt_AO | FC6 / 0 / 12 | 0 / 1 | source |
| st_bk.cmd:31 | Trap_AI | FC4 / 0 / 12 | 0 / 100 | historical |
| st_bk.cmd:32 | Trap_AO | FC6 / 0 / 8 | 0 / 1 | historical |
| st_bk.cmd:33 | Trap_DO | FC5 / 0 / 8 | 0 / 1 | historical |
| st_bk.cmd:35 | Trap_platform_AI | FC4 / 0 / 12 | 0 / 100 | historical |
| st_bk.cmd:36 | Trap_platform_AO | FC6 / 0 / 8 | 0 / 1 | historical |
| st_bk.cmd:37 | Trap_platform_DO | FC5 / 0 / 4 | 0 / 1 | historical |
| st_bk.cmd:39 | TrapExt_DI | FC2 / 0 / 2 | 0 / 100 | historical |
| st_bk.cmd:40 | TrapExt_DO | FC5 / 0 / 12 | 0 / 1 | historical |
| st_bk.cmd:41 | TrapExt_AI | FC4 / 0 / 22 | 0 / 100 | historical |
| st_bk.cmd:42 | TrapExt_AO | FC6 / 0 / 12 | 0 / 1 | historical |

Verify exact ordered modules, optional status/control bytes, signedness, bit/word order, scaling, watchdog and power-up behavior. Table rows never authorize a physical write.

### Zero-to-one build and offline check

Run from the release folder. The command below uses the installed official EPICS `msi` macro expander; it does not start an IOC or execute a startup file. Raw expansions remain private and generated summaries are redacted.

```sh
cd /Volumes/PSSD/codex/epics/releases/2026-10-25.1
../../runtime/py312/bin/python -B integration/tools/check_sources.py
../../runtime/py312/bin/python -B integration/tools/check_with_asyn_template.py
../../runtime/py312/bin/python -B integration/tools/preflight_servers.py
```

Expected: the first check preserves original/recovered expanded and blocked counts. The pinned-asyn candidate passes 22/22 macro files. Preflight passes 12 disconnected contracts; it must reject reads/writes. None of these outcomes means all devices PASS. Read this family's rows; another family's pass is not transferable. Original sources are unchanged.

1. Read the future-installation guide; confirm the exact Base/asyn/modbus/StreamDevice or Python dependency chain and architecture.

2. Create a new disabled profile under this project. Substitute the training namespace, local fixture endpoint and explicit finite timeouts; omit production paths, startup values and automatic output restore.

3. Resolve original missing templates using the recovery receipt. Review source hash, macro names, field counts and effective expanded database; repair only in the new working copy.

4. Build a minimal IOC using only the necessary drivers; list registered commands and load a read-only database. Unknown commands/fields or unresolved macros are failures.

5. Attach a local family-specific fake transport and exercise the normal and failure fixtures above. Record CA value, source timestamp, quality, request ID, acknowledgement ID and independently known fixture value.

6. Only after those checks, create a model-specific physical commissioning profile. Keep physical outputs disabled until its worksheet and measured acceptance are complete.

### Physical commissioning acceptance

Use these as acceptance requirements, not completed results. Set numerical tolerances and safe-state deadlines from the actual device specification before the run.

| Case | Required observation | Physical status |
|---|---|---|
| Identity and wiring | Model/revision/serial, ordered terminals, firmware, supply/polarity, cable drawing, range, isolation, reviewer | UNVERIFIED |
| Read-only known input | Compare at least 3 known fixture points with raw+engineering values and approved tolerance | NOT RUN |
| Invalid/stale/disconnect | Quality invalid; dependent new output requests inhibited; no cached GOOD permit | NOT RUN |
| Explicit low energy output | Only after operator enable; measure actual output independently, including clamp/limit | NOT RUN |
| STOP/cancel/timeout | Bounded stop, command queue cleared, inactive state measured; failed confirmation clearly reported | NOT RUN |
| Reconnect/restart/reopen | No reenable, motion, pulse or energizing replay; result reopen read only | NOT RUN |
| Record/rollback | Configuration/source hash, timestamps, sample/command log, independent reference, tolerance, operator/date, previous working profile | NOT RUN |

### Troubleshooting and completion boundary

Unknown IOC command: inspect the executable DBD/registrar/library versions; a template cannot create a missing driver. Missing template: use the source/dependency inventory and recovered candidate receipt. Wrong value: compare raw bytes/registers, status, scaling and independent reference before changing calibration. Repeated timeout: stop writes, inspect physical transport settings and stale state; do not repeat the last output automatically.

Completion of this guide means the family has a traceable integration specification and check path. It does not mean physical support is finished. Retain failed runs, previous working releases and the exact configuration.

### Source and update record

Manual ID: `server-wago_trap`. Full inputs and SHA-256 are recorded in the integration manual catalogue. Rebuild after any source, dependency or evidence change.

[Integration catalogue](<../../integration/MANUAL_CATALOGUE.json>) · [Source audit](<../../integration/SERVER_SOURCE_INVENTORY.json>)

## 67. Offline/vertical beamline supply and vacuum definitions; startup missing {#manual-server-wago_vertical}

Manual edition 2026-10-25.1. This edition is a source-audited future-integration guide. Actual isolated tests, exported-page review and physical commissioning are independent evidence classes.

### What this integration does

Recover offline/vertical supply and vacuum definitions while keeping the missing startup/process map explicit.

The target namespace is `TRAIN:SIM:LEGACY:WAGO_VERTICAL:`. This replacement namespace identifies future fixtures; it does not mean an IOC for this family is already implemented.

### Get one useful result first

Open the release simulator with `Start_Lab_Studio.command`, run the relevant supply/vacuum/thermal project and open the saved report. Then run the static/macro checks below. This provides a repeatable learning result while the physical adapter remains gated.

[Zero-to-one EPICS installation](<future-installation_EN.md>) · [Equipment and supplier guide](<purchasing_EN.md>)

### Source entry files and dependencies

| Item | Observed source value |
|---|---|
| Files | 7 |
| Direct record definitions | 14 |
| Substitution rows including historical variants | 43 |
| Interface | Modbus TCP candidate; map absent |
| Required dependencies | EPICS Base; asyn; modbus; global_wago_templates; missing startup/process map |
| Current hardware evidence | NOT PERFORMED |

No IOC startup file exists in this family. Python bridge entry files or substitute definitions still require an explicitly configured adapter.

### Complete local source list

Paths are relative to the nominated epics-servers-main source. Full hashes are in the inventory; the prefixes below are convenient cross-checks. Source licences are unestablished, so this guide does not redistribute raw legacy source.

| File | SHA-256 prefix |
|---|---|
| wago_vertical/local_templates/ai_smooth.template | 60995b6c4e013b26 |
| wago_vertical/local_templates/bo_enable.template | ac965fcacfd4b6a8 |
| wago_vertical/local_templates/calcPressure.template | 45b840e86d53cb85 |
| wago_vertical/local_templates/calcPressureCapacitive.template | 47b9c1c8332edec6 |
| wago_vertical/local_templates/calcPressureHighPressureHe.template | 712bda14a04e9db6 |
| wago_vertical/upstairs_offline.substitutions | 15ab933aec937f8e |
| wago_vertical/vertical_safety.db | 386858e7a85ca0c5 |

### Device-specific interpretation and repairs

1. upstairs_offline.substitutions and vertical_safety.db exist, but there is no startup or drvModbusAsynConfigure declaration. This family cannot be called a ready physical IOC.

2. Template/record macro expansion can be tested after candidate recovery; transport, unit ID, function, start address, lengths and power-up behavior remain unverified.

3. Do not copy a map from frontend/trap simply because port names look familiar. Generate a fresh disabled profile only from the exact ordered future node.

4. Before any physical write, supply a new reviewed startup, local fake Modbus fixture, namespace ownership, quality/timeout tests and proof of disabled startup/STOP/no replay. Until then the correct outcome is BLOCKED for live commissioning.

### What is ready, missing or recovered

Original source: 0/1 full substitution files expanded; 1 remain blocked. Macro expansion is not database/driver/hardware validation.

Read-only recovered-template candidate: 1/1 full substitution files expanded; 0 remain blocked. Macro expansion is not database/driver/hardware validation.

New candidate using the recovered templates plus the pinned official asynRecord: 1/1 full files PASS macro expansion. The complete candidate set passes 22/22 files, producing 2788 record definitions. This does not replace the historical 19/22 receipt or establish an installed driver version.

Disconnected profile: `integration/profiles/wago_vertical.json` — `PASS`, 14 future contract names; read/write operations explicitly reject I/O while disconnected. Native driver: BLOCKED; physical device: UNVERIFIED.

Inventory found 5 unresolved load declarations (5 unique targets) and 0 parser findings in this family. External Base/module paths are prerequisites; absent local templates and startup files need recovery or an independently authored replacement.

| Unresolved original target |
|---|
| ../global_wago_templates/ai.template |
| ../global_wago_templates/ao.template |
| ../global_wago_templates/bi_bit.template |
| ../global_wago_templates/bo_bit.template |
| ../global_wago_templates/spellman_MPS_series_io_with_interlocks.template |

Recovery review found 19 global-template candidates and 5 HPRF source/patch candidates. All 19 selected global templates matched the compared sibling tree; this is a bounded file comparison, not full-tree identity or an installed-version guarantee.

Recheck the linked receipts after repairs; do not replace a blocked result with a generic pass. Restored template files may differ from the historically installed revision.

[SOURCE_MACRO_CHECK](<../../integration/evidence/SOURCE_MACRO_CHECK.json>) · [SOURCE_MACRO_RECOVERY_CHECK](<../../integration/evidence/SOURCE_MACRO_RECOVERY_CHECK.json>) · [PINNED_ASYN_CHECK](<../../integration/evidence/SOURCE_PINNED_ASYN_CHECK.json>) · [SERVER_PREFLIGHT](<../../integration/evidence/SERVER_PREFLIGHT.json>)

### Equipment identity and connection drawing

No source startup establishes a head station or channel map. Identify the future coupler/controller, ordered terminals, supply models, gauges and actuators before selecting physical equipment.

The drawing below is a logical interface path, not approved physical wiring. Fill exact model/revision, supply, terminals, common/shield, direction and reviewer before connection.

```text
CA client -> isolated IOC -> serialized Modbus TCP owner
                          -> exact WAGO head -> ordered I/O + field feeds + end
                          -> low-energy fixture / independent measured feedback
```

| Interface | Connection | Verification |
|---|---|---|
| Ethernet | IOC to exact WAGO head | One owner, isolated test port; no inherited endpoint |
| System/field power | Verified supply domains and fuses | Calculate system/field/coil currents and jumper continuity |
| AI/DI | Known voltage/current/switch fixture | Exact terminal range, common/shield, polarity and valid status |
| AO/DO | DMM/dummy load only initially | Rated load, suppression, disabled startup, stop state |
| Independentfeedback | Separate measured monitor/limits | Do not label command/register echo as physical state |

Editable record: [CONNECTION_WORKSHEET.csv](<../../integration/reference/CONNECTION_WORKSHEET.csv>). No terminal numbers or voltage rails are inferred from names.

### Protocol and addressing contract

No Modbus map is present for this family. Use the model-specific byte, VISA or RF contract described above. Where a required process map is absent, establish it from the actual node. Record request, expected complete reply, timeout, framing/status, unit conversion and channel ownership.

### Zero-to-one build and offline check

Run from the release folder. The command below uses the installed official EPICS `msi` macro expander; it does not start an IOC or execute a startup file. Raw expansions remain private and generated summaries are redacted.

```sh
cd /Volumes/PSSD/codex/epics/releases/2026-10-25.1
../../runtime/py312/bin/python -B integration/tools/check_sources.py
../../runtime/py312/bin/python -B integration/tools/check_with_asyn_template.py
../../runtime/py312/bin/python -B integration/tools/preflight_servers.py
```

Expected: the first check preserves original/recovered expanded and blocked counts. The pinned-asyn candidate passes 22/22 macro files. Preflight passes 12 disconnected contracts; it must reject reads/writes. None of these outcomes means all devices PASS. Read this family's rows; another family's pass is not transferable. Original sources are unchanged.

1. Read the future-installation guide; confirm the exact Base/asyn/modbus/StreamDevice or Python dependency chain and architecture.

2. Create a new disabled profile under this project. Substitute the training namespace, local fixture endpoint and explicit finite timeouts; omit production paths, startup values and automatic output restore.

3. Resolve original missing templates using the recovery receipt. Review source hash, macro names, field counts and effective expanded database; repair only in the new working copy.

4. Build a minimal IOC using only the necessary drivers; list registered commands and load a read-only database. Unknown commands/fields or unresolved macros are failures.

5. Attach a local family-specific fake transport and exercise the normal and failure fixtures above. Record CA value, source timestamp, quality, request ID, acknowledgement ID and independently known fixture value.

6. Only after those checks, create a model-specific physical commissioning profile. Keep physical outputs disabled until its worksheet and measured acceptance are complete.

### Physical commissioning acceptance

Use these as acceptance requirements, not completed results. Set numerical tolerances and safe-state deadlines from the actual device specification before the run.

| Case | Required observation | Physical status |
|---|---|---|
| Identity and wiring | Model/revision/serial, ordered terminals, firmware, supply/polarity, cable drawing, range, isolation, reviewer | UNVERIFIED |
| Read-only known input | Compare at least 3 known fixture points with raw+engineering values and approved tolerance | NOT RUN |
| Invalid/stale/disconnect | Quality invalid; dependent new output requests inhibited; no cached GOOD permit | NOT RUN |
| Explicit low energy output | Only after operator enable; measure actual output independently, including clamp/limit | NOT RUN |
| STOP/cancel/timeout | Bounded stop, command queue cleared, inactive state measured; failed confirmation clearly reported | NOT RUN |
| Reconnect/restart/reopen | No reenable, motion, pulse or energizing replay; result reopen read only | NOT RUN |
| Record/rollback | Configuration/source hash, timestamps, sample/command log, independent reference, tolerance, operator/date, previous working profile | NOT RUN |

### Troubleshooting and completion boundary

Unknown IOC command: inspect the executable DBD/registrar/library versions; a template cannot create a missing driver. Missing template: use the source/dependency inventory and recovered candidate receipt. Wrong value: compare raw bytes/registers, status, scaling and independent reference before changing calibration. Repeated timeout: stop writes, inspect physical transport settings and stale state; do not repeat the last output automatically.

Completion of this guide means the family has a traceable integration specification and check path. It does not mean physical support is finished. Retain failed runs, previous working releases and the exact configuration.

### Source and update record

Manual ID: `server-wago_vertical`. Full inputs and SHA-256 are recorded in the integration manual catalogue. Rebuild after any source, dependency or evidence change.

[Integration catalogue](<../../integration/MANUAL_CATALOGUE.json>) · [Source audit](<../../integration/SERVER_SOURCE_INVENTORY.json>)

## 68. From zero to a future EPICS laboratory {#manual-future-installation}

Manual edition 2026-10-25.1. This edition is a source-audited future-integration guide. Actual isolated tests, exported-page review and physical commissioning are independent evidence classes.

### First result on this Mac

The maintained Python simulator and a traditional EPICS Base IOC are two separate environments. Start the existing simulator from `Start_Lab_Studio.command` to run a complete guided supply/vacuum/thermal experiment, save it and reopen its report. The native zero-to-one check below then verifies a small newly authored IOC against the installed EPICS tools; it does not start any inherited server.

[First simulated experiment](<start-here_EN.md>) · [Python simulator installation](<installation_EN.md>)

### Run the bounded native zero-to-one check

```sh
cd /Volumes/PSSD/codex/epics/releases/2026-10-25.1
../../runtime/py312/bin/python -B integration/tools/validate_zero1.py
```

Read `integration/evidence/ZERO1_IOC_CHECK.json` after execution. Only its actual status and named observations establish a pass. The script must own and stop its local IOC/client processes, use the replacement namespace and loopback interface, and leave physical devices disconnected.

Current saved receipt status: `PASS`. Inspect its test scope before reusing evidence. A newly authored demo is not proof that the 12 legacy families build or control real instruments.

[ZERO1_IOC_CHECK.json](<../../integration/evidence/ZERO1_IOC_CHECK.json>)

### Native example: action and expected observation

These are the observed software checks in the saved PASS receipt. They do not measure real electrical outputs.

[Open the saved native example report](<../../integration/evidence/zero1-20261025-160045-196727/report.html>)

| Step | Value or file | Meaning |
|---|---|---|
| Namespace | TRAIN:SIM:ZERO1: | New local teaching records only |
| Inactive start | ENABLE=0, REQUEST=0, ACK=0 | No output is enabled |
| Disabled request | Request 5 V while disabled -\> ACK 0 V | Demand and acknowledgement remain distinct |
| Explicit enable | ENABLE=1 -\> ACK 5 V | ACK is a calculated echo, not a voltage measurement |
| Native drive limit | Request 31 V -\> REQUEST 10 V | The native ao drive limit clamps the software demand |
| STOP | STOP request -\> ENABLE 0, ACK 0 | STOP removes the software permit |
| Restart | REQUEST 0, ENABLE 0, ACK 0 | No demand or enable replay |
| Saved result | events.csv plus report.html and receipt.json | CSV reopening checked |
| Ownership | Ports 6264/6265 and owned children released | Resource conflict and cleanup checked |

### Software versions and support boundary

The installed Mac EPICS toolchain is preserved and tested separately from the future Linux build selection. Keep its binary architecture and version in the receipt. Do not overwrite it while learning. The following selected source references were verified against official repositories; that verifies their identities, not their mutual build compatibility or a completed Linux installation.

[SOFTWARE_LOCK.json](<../../integration/SOFTWARE_LOCK.json>)

Installed Mac tools: Base 7.0.5, architecture darwin-x86. The local path remains in the installation record; set EPICS_BASE to an existing chosen installation when needed.

| Repository | Tag | Commit prefix | Reference |
|---|---|---|---|
| epics-base/epics-base | R7.0.10 | bf11a0c31c919ba8 | [official source](https://github.com/epics-base/epics-base/tree/R7.0.10) |
| epics-modules/asyn | R4-46 | 76f6164757d54b0b | [official source](https://github.com/epics-modules/asyn/tree/R4-46) |
| epics-modules/modbus | R3-4 | 4a1276b0efa6f378 | [official source](https://github.com/epics-modules/modbus/tree/R3-4) |
| paulscherrerinstitute/StreamDevice | 2.8.26 | 668d1d525509604a | [official source](https://github.com/paulscherrerinstitute/StreamDevice/tree/2.8.26) |

The commands below verify the full recorded commit after clone. Tags are selected candidates; the combined stack is NOT build-tested.

### Build a future Linux IOC environment

The exact download/build commands follow the verified software lock. This Linux path is a documented procedure, not an executed Linux build in this release.

```sh
set -euo pipefail
# Run in the project release directory on the chosen Linux host.
sudo apt-get update
sudo apt-get install build-essential perl git libreadline-dev
export EPICS_FUTURE_ROOT="$PWD/integration/native-build"
mkdir -p "$EPICS_FUTURE_ROOT/logs"
git clone --recursive --branch R7.0.10 https://github.com/epics-base/epics-base.git \
  "$EPICS_FUTURE_ROOT/base"
test "$(git -C "$EPICS_FUTURE_ROOT/base" rev-parse HEAD)" = \
  "bf11a0c31c919ba85ba2e23b72bcf0b5f9f62e77"
git -C "$EPICS_FUTURE_ROOT/base" submodule update --init --recursive
git clone --recursive --branch R4-46 https://github.com/epics-modules/asyn.git \
  "$EPICS_FUTURE_ROOT/asyn"
test "$(git -C "$EPICS_FUTURE_ROOT/asyn" rev-parse HEAD)" = \
  "76f6164757d54b0b7dae22a911fe78fd20a95525"
git -C "$EPICS_FUTURE_ROOT/asyn" submodule update --init --recursive
git clone --recursive --branch R3-4 https://github.com/epics-modules/modbus.git \
  "$EPICS_FUTURE_ROOT/modbus"
test "$(git -C "$EPICS_FUTURE_ROOT/modbus" rev-parse HEAD)" = \
  "4a1276b0efa6f378a6dcbe58a10a1d73a44c7ed3"
git -C "$EPICS_FUTURE_ROOT/modbus" submodule update --init --recursive
git clone --recursive --branch 2.8.26 https://github.com/paulscherrerinstitute/StreamDevice.git \
  "$EPICS_FUTURE_ROOT/stream"
test "$(git -C "$EPICS_FUTURE_ROOT/stream" rev-parse HEAD)" = \
  "668d1d525509604ab4ccd7382022dfb469c99841"
git -C "$EPICS_FUTURE_ROOT/stream" submodule update --init --recursive
make -C "$EPICS_FUTURE_ROOT/base" -j2 2>&1 | tee "$EPICS_FUTURE_ROOT/logs/base.log"
make -C "$EPICS_FUTURE_ROOT/base" runtests 2>&1 | tee "$EPICS_FUTURE_ROOT/logs/base-tests.log"
export EPICS_BASE="$EPICS_FUTURE_ROOT/base"
export EPICS_HOST_ARCH="$("$EPICS_BASE/startup/EpicsHostArch")"
export PATH="$EPICS_BASE/bin/$EPICS_HOST_ARCH:$PATH"
printf 'EPICS_BASE=%s\n' \
  "$EPICS_BASE" > "$EPICS_FUTURE_ROOT/asyn/configure/RELEASE.local"
make -C "$EPICS_FUTURE_ROOT/asyn" -j2 2>&1 | tee "$EPICS_FUTURE_ROOT/logs/asyn.log"
printf 'EPICS_BASE=%s\nASYN=%s\n' \
  "$EPICS_BASE" "$EPICS_FUTURE_ROOT/asyn" \
  > "$EPICS_FUTURE_ROOT/modbus/configure/RELEASE.local"
make -C "$EPICS_FUTURE_ROOT/modbus" -j2 2>&1 | tee "$EPICS_FUTURE_ROOT/logs/modbus.log"
printf 'EPICS_BASE=%s\nASYN=%s\nCALC=\nPCRE=\n' \
  "$EPICS_BASE" "$EPICS_FUTURE_ROOT/asyn" \
  > "$EPICS_FUTURE_ROOT/stream/configure/RELEASE.local"
make -C "$EPICS_FUTURE_ROOT/stream" -j2 2>&1 | tee "$EPICS_FUTURE_ROOT/logs/stream.log"
```

Before each build, inspect configure/RELEASE.local or the documented override. Set EPICS_BASE to the selected Base directory and ASYN to the chosen asyn source/build top for dependants. Optional support such as calc, autosave, seq, PCRE or vendor SDKs is installed only when that family requires it. Preserve source archive hashes, tags/commits, compiler/architecture and build logs. Do not copy the legacy numeric Modbus datatype without resolving its release meaning.

### Create the first isolated application

Use the selected Base makeBaseApp.pl to create an example application, then edit configure/RELEASE.local and the application Makefile/DBD explicitly. Keep the exact paths to separately built asyn/modbus/StreamDevice. Load only a newly authored read-only fixture database first; no inherited st.cmd, shell include, value-restore file or network endpoint is an installation test.

An IOC binary needs the correct DBD registrations and linked libraries; naming ASYN or MODBUS in RELEASE alone does not register its commands. For a serial/TCP protocol, set STREAM_PROTOCOL_PATH and bind a defined asyn bus. For Modbus, configure transport, interpose layer and the actual selected function/address block.

```sh
mkdir -p integration/native-build/firstIOC
cd integration/native-build/firstIOC
"$EPICS_FUTURE_ROOT/base/bin/$EPICS_HOST_ARCH/makeBaseApp.pl" -t example firstIOC
"$EPICS_FUTURE_ROOT/base/bin/$EPICS_HOST_ARCH/makeBaseApp.pl" -i -t example firstIOC
```

The commands above assume the Base path and EPICS_HOST_ARCH established by the preceding build instructions. Generated example I/O must remain local and disconnected from hardware.

### Use the correct Modbus and StreamDevice contracts

Modbus startup chain: `drvAsynIPPortConfigure → modbusInterposeConfig → drvModbusAsynConfigure`. Verify function code, zero-based PDU address, count, signedness, byte/word order and scaling for the exact device. Links use documented `@asyn`/`@asynMask` interfaces; invented READ/COIL_WRITE suffixes are not substitutes.

StreamDevice protocols send with `out` and parse with `in`; a query such as *OPC? must be sent, then its documented reply parsed. Model-specific ACK/ENQ or binary framing must be preserved. Protocol selection without a bus binding is incomplete. Separate requested values, device acknowledgement and independent measurements.

### Bring in all twelve legacy families safely

All nominated families have their own installation, source, connection and acceptance guide:

- [mrtof_pressure](<server-mrtof_pressure_EN.md>)
- [spigrf](<server-spigrf_EN.md>)
- [traprf](<server-traprf_EN.md>)
- [teslameter](<server-teslameter_EN.md>)
- [wago_collinear](<server-wago_collinear_EN.md>)
- [wago_collinear_hammer](<server-wago_collinear_hammer_EN.md>)
- [wago_cooler](<server-wago_cooler_EN.md>)
- [wago_frontend](<server-wago_frontend_EN.md>)
- [wago_igisol_gas_recycling](<server-wago_igisol_gas_recycling_EN.md>)
- [wago_mrtof](<server-wago_mrtof_EN.md>)
- [wago_trap](<server-wago_trap_EN.md>)
- [wago_vertical](<server-wago_vertical_EN.md>)

Use the source catalogue and macro-expansion receipts first. Recover 19 global-template candidates and the HPRF source candidate by recorded hash, not by blindly replacing the complete source tree. The current inventory retains historical variants and blocked dependencies. Only a family-specific local IOC/client run can close that family's software integration gate; only connected-device measurements can close physical acceptance.

### Connect one physical device

Inventory exact device/controller/terminal revisions and ordered module process image. Complete the connection worksheet with supply, signal range/direction, pin labels, common/shield, isolation, driver/load and independent feedback. Begin with one known input and one low-energy dummy output. The simulator remains default; commissioning is an explicit disabled profile.

Read identity/status first, compare known reference points, test invalid/stale/disconnect, then explicitly enable one bounded output. Verify STOP, timeout, restart and reopen without replay; save raw samples/commands, configuration/source hashes, tolerances and operator observations. Never copy an unverified 40001 map, a generic safety-permit record or a startup-true software interlock into real equipment.

[CONNECTION_WORKSHEET.csv](<../../integration/reference/CONNECTION_WORKSHEET.csv>) · [Conditional BOM and official links](<purchasing_EN.md>)

### Troubleshooting and what remains untested

Unknown IOC command usually means the binary lacks the driver registrar/DBD/library, not that a different IP is needed. A missing template is a dependency problem; use the exact recovered candidate and inspect its macros. Wrong numerical values require raw/status/unit checks before calibration changes. Duplicate PVs or shared transports require one owner. A timeout/stale value inhibits new dependent requests and never triggers automatic reenable.

A successful native Mac demo does not certify a new Linux build, every legacy IOC, a VISA backend, real serial/RF/Modbus transport or physical safety. Record these as separate pending/blocked outcomes and preserve the previous working release.

### Source and update record

Manual ID: `future-installation`. Full inputs and SHA-256 are recorded in the integration manual catalogue. Rebuild after any source, dependency or evidence change.

[Integration catalogue](<../../integration/MANUAL_CATALOGUE.json>) · [Source audit](<../../integration/SERVER_SOURCE_INVENTORY.json>)

## 69. Laboratory equipment, connections and supplier guide {#manual-purchasing}

Manual edition 2026-10-25.1. This edition is a source-audited future-integration guide. Actual isolated tests, exported-page review and physical commissioning are independent evidence classes.

### Buy for a defined experiment

Delivery destinations are Finland and China. Existing exact device models, budget and first physical subsystem are still unknown. Inventory the purchased kit and equipment before ordering. The minimum learning bench is one identified input and one low-energy output with a current-limited supply and independent meter; reuse compatible owned equipment. A future full laboratory needs a separately approved BOM.

### Choose in this order

1. Complete an identity/photo inventory: manufacturer, full article number/suffix, revision, serial, firmware, supplied cables, manuals and current ownership. A library filename or historical Ready status is not proof of ownership.

2. Choose the first learning result: WAGO voltage/switch fixture, identified serial gauge, bench supply or other bounded family. Specify signal type/range, channel count, update rate, quality and stop state.

3. Ask the manufacturer or confirmed regional distributor for one complete compatible package, including controller, terminals, field feeds, end module, service cable/software, connectors, enclosure and test load.

4. Resolve every conditional item below before converting a quote into an order. No purchase, contact message or price comparison was performed by this guide.

### Finland and China quotation sheet

| Question | Record separately for each destination |
|---|---|
| Delivery | Destination Finland or China, delivery address, required date and local support contact |
| Exact configuration | Full model/suffix/revision, module order, signal ranges, channels and included accessories |
| Electrical compatibility | Manufacturer-approved input power/plug, system/field24V budget, isolation and enclosure; no mains rating assumed |
| Commercial terms | Currency, tax/shipping/import handling, quote validity, warranty and local repair; ask the seller to confirm |
| Software and protocol | Required licences, firmware, diagnostic cable, SDK/runtime and supported protocol documentation |
| Acceptance | Factory evidence plus the chosen local low-energy commissioning plan and return/repair procedure |

### Official company and product links

Links below were checked for the stated identity/specification scope on 2026-10-25. A product page is not confirmation of stock, price, suitability for a particular load or regional distribution rights. Follow the official country selector or ask the manufacturer to identify its current Finland/China sales channel.

### WAGO · 750-362

Candidate future process-I/O head

Specification checked: Modbus TCP fieldbus coupler, 4th generation

Selection condition: Confirm existing head first; not an approved drop-in replacement for legacy750-352. Verify firmware, terminal support and process image.

Quantity basis: One only if required by verified bench design

[Official company](https://www.wago.com/) · [Official product](https://www.wago.com/global/i-o-systems/fieldbus-coupler-modbus-tcp/p/750-362)

Verification scope: Official product page checked 2026-10-25; no price, availability or installed-device compatibility verified

### WAGO · 750-430

Switch/limit teaching inputs

Specification checked: 8 digital inputs,24VDC,3ms

Selection condition: 24V input needs rated sensor/contact wiring; never connect directly to Pi3.3V GPIO.

Quantity basis: One only if required by verified bench design

[Official company](https://www.wago.com/) · [Official product](https://www.wago.com/global/i-o-systems/8-channel-digital-input/p/750-430)

Verification scope: Official product page checked 2026-10-25; no price, availability or installed-device compatibility verified

### WAGO · 750-530

Low-energy indicator/driver requests

Specification checked: 8 digital outputs,24VDC,0.5A

Selection condition: Check per-channel and total load, protection, suppression and separate supply; not a safety relay.

Quantity basis: One only if required by verified bench design

[Official company](https://www.wago.com/) · [Official product](https://www.wago.com/global/i-o-systems/8-channel-digital-output/p/750-530)

Verification scope: Official product page checked 2026-10-25; no price, availability or installed-device compatibility verified

### WAGO · 750-468

Voltage monitor teaching input

Specification checked: 4 analog inputs,0..10V,single-ended

Selection condition: This is not an RTD module. Confirm common reference and raw encoding.

Quantity basis: One only if required by verified bench design

[Official company](https://www.wago.com/) · [Official product](https://www.wago.com/us/controllers-bus-couplers-i-o/4-channel-analog-input/p/750-468)

Verification scope: Official product page checked 2026-10-25; no price, availability or installed-device compatibility verified

### WAGO · 750-559

Bench setpoint into a meter/dummy input

Specification checked: 4 analog outputs,0..10V

Selection condition: Validate range/scale and meter readback; do not connect a high-voltage supply for the first lesson.

Quantity basis: One only if required by verified bench design

[Official company](https://www.wago.com/) · [Official product](https://www.wago.com/global/i-o-systems/4-channel-analog-output/p/750-559)

Verification scope: Official product page checked 2026-10-25; no price, availability or installed-device compatibility verified

### WAGO · 750-461

Optional temperature sensor input

Specification checked: 2 analog inputs for Pt100/RTD

Selection condition: Exact suffix matters: Pt100/Pt1000 and status encoding differ. Match probe and2/3/4wire support.

Quantity basis: One only if required by verified bench design

[Official company](https://www.wago.com/) · [Official product](https://www.wago.com/global/i-o-systems/2-channel-analog-input/p/750-461)

Verification scope: Official product page checked 2026-10-25; no price, availability or installed-device compatibility verified

### WAGO · 750-517

Optional isolated low-energy contact

Specification checked: 2 changeover relay outputs,AC250V,1A

Selection condition: 1A rating is not16A. Apply exact load category and independent isolation/protection.

Quantity basis: One only if required by verified bench design

[Official company](https://www.wago.com/) · [Official product](https://www.wago.com/global/i-o-systems/2-channel-relay-output/p/750-517)

Verification scope: Official product page checked 2026-10-25; no price, availability or installed-device compatibility verified

### WAGO · 750-600

Required stack termination

Specification checked: End module for I/O stack

Selection condition: Include the correct end module and complete ordered terminal list.

Quantity basis: One only if required by verified bench design

[Official company](https://www.wago.com/) · [Official product](https://www.wago.com/us/controllers-bus-couplers-i-o/end-module/p/750-600)

Verification scope: Official product page checked 2026-10-25; no price, availability or installed-device compatibility verified

### WAGO · 787-722

Optional engineered cabinet power

Specification checked: Eco power supply,24VDC,5A output

Selection condition: Mains installation requires appropriate enclosure, protection and competent installation. For beginner bench prefer approved enclosed current-limited24V supply.750-602 is passive field feed, not an AC/DC supply.

Quantity basis: One only if required by verified bench design

[Official company](https://www.wago.com/) · [Official product](https://www.wago.com/global/power-supply-modules/power-supply/p/787-722)

Verification scope: Official product page checked 2026-10-25; no price, availability or installed-device compatibility verified

### Moxa · NPort5150

Optional Ethernet/serial bridge

Specification checked: RS232/422/485 serial device server

Selection condition: Choose transparent TCP server mode and exact serial settings/cable; verify installed bridge first. True RS232 is not TTL UART.

Quantity basis: One only if required by verified bench design

[Official company](https://www.moxa.com/) · [Official product](https://www.moxa.com/en/products/industrial-edge-connectivity/serial-device-servers/general-device-servers/nport-5100-series/nport-5150)

Verification scope: Official product page checked 2026-10-25; no price, availability or installed-device compatibility verified

### RBD Instruments · 9103 variants

Optional current measurement

Specification checked: USB controlled picoammeter family; bias/HV variants differ

Selection condition: Identify exact model and floating/bias capability, guard cable and calibration before quote. Filename teslameter does not identify a magnetic sensor.

Quantity basis: One only if required by verified bench design

[Official company](https://www.rbdinstruments.com/) · [Official product](https://www.rbdinstruments.com/products/picoammeter.html)

Verification scope: Official product page checked 2026-10-25; no price, availability or installed-device compatibility verified

### iseg · EHS family

Later engineered HV branch

Specification checked: Multi-channel high-voltage module family

Selection condition: Quote only after voltage/polarity/current/channel count, compatible crate/controller, connector and independent interlock are specified.

Quantity basis: No beginner purchase; per approved experiment design

[Official company](https://iseg-hv.com/) · [Official product](https://iseg-hv.com/en/products/detail/EHS)

Verification scope: Official product page checked 2026-10-25; no price, availability or installed-device compatibility verified

### Spellman · MPS family

Later analog-programmed HV branch

Specification checked: 10W high-voltage module family; model/options determine interfaces

Selection condition: Exact polarity/rating/options change wiring; reference legacy map is not purchase approval. Independent inhibited output required.

Quantity basis: No beginner purchase; per approved experiment design

[Official company](https://www.spellmanhv.com/) · [Official product](https://www.spellmanhv.com/-/media/en/Products/MPS.pdf)

Verification scope: Official product page checked 2026-10-25; no price, availability or installed-device compatibility verified

### WIENER · MPOD system

Optional nativeEPICS/SNMP crate branch

Specification checked: Modular low/high-voltage crate family with controller options

Selection condition: Match crate/backplane/module/controller/connector; confirm actual nativeIOC orSNMP options before buying.

Quantity basis: No beginner purchase; per approved experiment design

[Official company](https://www.wiener-d.com/) · [Official product](https://www.wiener-d.com/power-supplies/mpod-lv-hv/)

Verification scope: Official product page checked 2026-10-25; no price, availability or installed-device compatibility verified

### WAGO package requirements

Confirm an Ethernet coupler versus programmable controller; exact software support differs. Specify the ordered terminal list with full suffixes and optional status/control bytes. Calculate head-station/system current and field/coil load separately, with supply feeds, fusing, jumper continuity, common/shield and isolation. A 750-602 candidate distributes external 24 V field power; it is not an AC/DC converter.

750-468 is voltage input, not RTD. A 750-461 suffix must match Pt100/Pt1000 and 2/3 wire. A 750-517 is not the 16 A relay claimed in an old manual; select contact/load category and inrush from the exact datasheet. No mains-switching circuit is approved here. Confirm diagnostics entitlement and compatible service cable instead of assuming free software.

### Family-specific conditional shopping

RF: exact generator/channel count, VXI-11/GPIB support, amplitude definition, impedance, trigger levels and rated dummy termination.

Vacuum: pump and controller separately, compatible gauge/head, flange, backing, pressure range, gas dependence, cables and actual serial/analog protocol. A successor model does not inherit an old instrument profile.

Current measurement: input floor/range, guarding, compliance, bias and actual RS232/GPIB/Ethernet interface; a picoammeter file under teslameter does not identify a magnetic-field probe.

HV: crate, controller and modules must form a compatible set with specified channel count, polarity, voltage/current/power, ripple/ramp, connector/cable and hardware interlock. Native SNMP/CAN/iCS/SCPI support is model/controller-specific.

Motion/gas/grounding hammer: actuator force/stroke, sensors, fail-state, supply and independently designed protection are separate requirements; no software family table is a complete mechanical or safety specification.

### Editable inventory, BOM and connection records

Use these project-local records before an order or connection:

- [BOM_REQUIREMENTS.csv](<../../integration/reference/BOM_REQUIREMENTS.csv>)
- [CONNECTION_WORKSHEET.csv](<../../integration/reference/CONNECTION_WORKSHEET.csv>)
- [OFFICIAL_PRODUCTS.json](<../../integration/OFFICIAL_PRODUCTS.json>)

All quantities remain conditional except the chosen minimum learning fixture. Existing hardware is UNVERIFIED until its identity and accessory list are recorded. Physical acceptance remains NOT PERFORMED.

### Source and update record

Manual ID: `purchasing`. Full inputs and SHA-256 are recorded in the integration manual catalogue. Rebuild after any source, dependency or evidence change.

[Integration catalogue](<../../integration/MANUAL_CATALOGUE.json>) · [Source audit](<../../integration/SERVER_SOURCE_INVENTORY.json>)

## 70. Build your first complete EPICS laboratory bench {#manual-system-build}

Manual edition 2026-10-25.1. Begin with the available simulator exercise. Exact owned hardware and physical acceptance remain unverified.

### Your first complete bench

The first goal is simple and observable: a switch changes an input, a low-energy indicator follows an explicit request, an analog output is read by an independent meter, and a saved run can be reopened. Do this in simulation first. A complete future laboratory is assembled by repeating the same identity, connection, protocol, feedback and acceptance record for each device.

### First working exercise: exact controls

This is a real available software exercise through localhost Channel Access. It is not a physical WAGO/iseg/valve/gauge/MFC driver. Start with it so that the request→ACK→trend→saved result workflow is understood before wiring.

1. Open `Start_Lab_Controls.command` in the release folder. Opening the window does not start the IOC.

2. Select **DC supply and current limit** and **S2 · Current limit**.

3. Click **Start simulation / 开始模拟**, wait for connected fresh GOOD data, then **Enable outputs / 启用输出**.

4. Click **Apply preset / 应用预设**. Settings are: 12 V request, 0.2 A current limit, 10 ohm load, 5 V/s ramp.

5. After about 2 s the model reaches 2 V, 0.2 A, 0.4 W and CC, while the requested voltage remains 12 V.

6. Click **Save my run / 保存本次**, then **Open my result / 打开结果**. Copy the actual displayed output path into your notebook.

7. Finish with **STOP outputs / 停止输出 → Stop simulation / 结束模拟**. Use **Reopen saved run / 重开记录** to inspect saved data without replay.

Fault practice: select **Freeze sample / 冻结采样 → Apply fault / 应用故障** and observe STALE. Select **Normal / 正常 → Apply fault**, wait for fresh data and explicitly enable outputs again. A reconnect is never an automatic enable. Save the fault run separately and compare quality/timestamps, not just numbers.

### Understand each box before buying

| Box | Purpose | First bench condition |
|---|---|---|
| Host/主机 | Runs IOC/client and saves results | Existing Mac first; new Linux separately validated |
| Supply/电源 | Provides approved DC voltage/current | Enclosed, current limited; exact rating verified |
| Head/头站 | Ethernet Modbus link to modular I/O | Coupler versus PLC identified |
| DI/数字输入 | Reads a rated switch/sensor | 24 V DI is not Pi 3.3 V GPIO |
| DO/数字输出 | Requests a rated indicator/driver | Load and coil suppression verified |
| AI/模拟输入 | Reads voltage/current/RTD matching terminal | No voltage/RTD interchangeability |
| AO/模拟输出 | Sends low-level setpoint | Independent DMM first; no HV input initially |
| End module/端站 | Completes the required I/O bus | Correct full article and placement |
| Switch/cable/交换机电缆 | Carries Ethernet frames | Separate isolated bench network |

### Draw the whole system

Make two drawings: one for power/earth/field wiring and one for data/protocols. A network cable cannot replace a power return, and an EPICS record cannot replace a feedback switch. The diagram here defines roles only; the physical terminal order is filled from the chosen WAGO head and module manuals.

```text
Host GUI/client --Channel Access--> IOC --Modbus TCP--> WAGO head
                                                         |
         approved DC supply -> system/field feeds -> ordered I/O -> end
                                                         |
           switch -> DI      DO -> rated indicator/driver
    known reference -> AI    AO -> independent DMM first

Other device paths: IOC -> serial/TCP/SNMP/CAN -> exact instrument
                    instrument status/independent feedback -> recorder
```

### Prepare and assemble with power off

1. Photograph every label and match the full model/suffix/revision to its manual. Write an ordered module list, including field-feed modules and the end module. Do not count a library folder as equipment.

2. Make a terminal/power budget: head/system current, field electronics and each output load are separate. Verify the external supply, fuses, cable ratings, protective bonding and enclosure. A field-feed terminal distributes supply; it does not create DC power.

3. Mount the approved components on a suitable DIN rail with end stops and labels. Follow the exact manuals for assembly, spacing, power-jumper continuity and bonding. The example does not prescribe a universal analog/digital order.

4. With power removed, check wire continuity, polarity, shorts, shield termination and that no 24 V feed reaches a signal-only input. Disconnect all actual valves, magnets, heaters and HV outputs from this first fixture.

5. Apply only the verified system/field supply and check the head/terminal status. Unexpected heating, fault LED or wrong measured voltage means stop and inspect the wiring/profile, not try a different register.

### IP addressing and communication layers

The addresses below are a fictional isolated teaching bench, not this owner's network. Use a separate Ethernet adapter/switch and leave the office/laboratory control LAN disconnected during this exercise. Do not apply these addresses to an existing laboratory. Assign real addresses only after the device identities and an unused local subnet are verified.

| Role | Example only | Mask |
|---|---|---|
| Host / 主机 | 192.168.50.10 | 255.255.255.0 |
| WAGO example / 示例 | 192.168.50.20 | 255.255.255.0 |
| iseg controller example / 示例 | 192.168.50.30 | 255.255.255.0 |
| Gauge bridge example / 规管桥示例 | 192.168.50.40 | 255.255.255.0 |
| Ethernet MFC option / 选装MFC | 192.168.50.50 | 255.255.255.0 |

In this isolated example leave gateway/DNS blank; a serial-only device has no IP address. USB and CAN also do not acquire an IP merely because the computer has Ethernet. Use the selected device's supported address tool or web configuration after identifying it. Record MAC, model, firmware, IP, mask and ownership; a link LED or ping reply proves neither the instrument protocol nor correct channels.

| Protocol/service | Port | Meaning |
|---|---|---|
| Modbus TCP | 502/TCP | IOC to verified WAGO/process device |
| Channel Access default | 5064 TCP/UDP;5065 beacons/repeater | Client to IOC, not direct Modbus |
| Kit simulator | 6064/6065 loopback | Current first-lesson config |
| LAB/Studio simulator | 6074/6075 loopback | Current lab_sim.json |
| Native ZERO1 | 6264/6265 loopback | Bounded authored check; owned children stop |
| SNMP default | 161/UDP | Only when selected controller supports SNMP |
| Serial bridge TCP | Configured, not universal | Old source 4001 is not a new default |

Inspect the chosen adapter in macOS System Settings → Network or the Linux network settings. Set only the isolated adapter, not Wi-Fi or a shared control interface. On macOS `networksetup -listallhardwareports` lists adapters; on Linux `ip -br addr` displays configured interfaces. These are diagnostic commands, not an instruction to reconfigure a production network.

```sh
# Only after assigning this example to an isolated bench:
ping -c 2 192.168.50.20
nc -vz -w 2 192.168.50.20 502
```

Expected: a reachable verified bench node may answer ping and accept TCP 502. Some devices disable ping. A timeout is a network/service diagnostic, not permission to try random registers, reset firmware or enable outputs. No physical network command was executed for this guide.

### Install software and verify the boundary

The following commands run authored software checks and source processing only. They do not execute the imported server startup scripts and do not contact hardware. Run them from the current release, preserving the earlier receipts.

```sh
cd /Volumes/PSSD/codex/epics/releases/2026-10-25.1
../../runtime/py312/bin/python -B -m epics_lab doctor
../../runtime/py312/bin/python -B integration/tools/validate_zero1.py
../../runtime/py312/bin/python -B integration/tools/preflight_servers.py
```

Expected evidence: native ZERO1 PASS covers disabled startup, explicit enable, calculated echo, native ao limit, STOP, restart without replay, CSV reopen and owned-process cleanup. The 12 profile preflight passes disconnected contracts and explicitly rejects physical I/O. The 22/22 pinned-asyn macro result is database macro expansion only. None of these is a physical-device pass.

[ZERO1 receipt](<../../integration/evidence/ZERO1_IOC_CHECK.json>) · [12 profile receipt](<../../integration/evidence/SERVER_PREFLIGHT.json>) · [Macro receipt](<../../integration/evidence/SOURCE_PINNED_ASYN_CHECK.json>)

[Traditional EPICS software installation, pinned source build and first IOC](<future-installation_EN.md>)

### Commission one input/output loop

Read-only comes first. Use the verified device identity/status view and one known DI or AI fixture. For a switch, record released/pressed values and the input polarity; a display label ON is not a contact-state measurement. For analog input, compare at least three known points within the approved range and record raw count, status, engineering units and meter reading.

Only then connect the rated low-energy indicator through its approved DO/driver circuit. Keep the output disabled on startup; enable explicitly, make one bounded request, verify its measured state, then STOP and measure the inactive state.

For AO, use a high-impedance meter/dummy input within the module load limit. Start at zero, then an approved small value and midrange, checking request, register echo and independent meter separately. An AO-to AI loop is useful but shares hardware/common calibration; it does not replace the independent meter. Never connect an analog-setpoint cable to an unknown HV or magnet supply as the first load.

### Editable cable and pin worksheet

Use the actual connector mating-face drawing, not cable colour alone. A plug viewed from the wire side may mirror the device view. Record both cable ends and continuity before applying power. The UNVERIFIED fields below are intentional; no source-family pin is approved for an unidentified owned device.

| Function | From connector/pin | To connector/pin | Signal/supply | Evidence/reviewer |
|---|---|---|---|---|
| DC supply to head | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Field feed | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Switch to DI | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| DO to indicator | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| AO to meter | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| AI from reference | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Ethernet | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Instrument adapter | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |

[Download the editable CSV](<../../integration/worksheets/system-build.csv>).

### Record and grow the lab

Each accepted device adds a small as-built folder: identity/photos, ordered map, wiring revision, address/protocol, locked software, request/ACK/measured contract, limits, tests, calibration and one saved run. Add the next family only when ownership and failure handling remain clear. Use separate namespaces and process ownership for the purchased kit, WAGO, iseg, valves, gauges and flow control.

Keep bulk waveforms/images/events in files or dedicated acquisition services; publish control/status/summary/file references through EPICS. A mass-flow or pressure value carries units, gas/reference conditions, status and source timestamp, not just a number.

### Measured acceptance and rollback

The rows below are the physical acceptance sheet for the whole learning bench. Define numerical tolerances and a maximum stop deadline from the exact equipment before the run. A software ACK or register echo cannot fill the independent-measurement column.

| Case | Required evidence | Current physical status |
|---|---|---|
| Identity | Model/suffix, serial, firmware, photo, manual revision, approved range | UNVERIFIED |
| Wiring | Both connector views, pins, polarity, continuity, supply, isolation, driver/load | UNVERIFIED |
| Initial state | Inactive output; actual feedback checked before explicit enable | NOT RUN |
| Read-only | Identity/status plus known reference; units and quality checked | NOT RUN |
| Normal request | Only one approved low energy request; independent feedback compared | NOT RUN |
| Fault | Invalid/stale/disconnect/partial reply/late acknowledgement; new dependent requests inhibited | NOT RUN |
| STOP | Bounded cancel/stop confirmed independently; unconfirmed stop reported | NOT RUN |
| Restart | No automatic enable or output replay; file reopening read-only | NOT RUN |
| Evidence | Raw data, commands, quality/timestamps, source/configuration hashes, operator, date, tolerance | NOT RUN |

Do not erase a failed trial or relabel a model test as measured hardware. Preserve the previous working profile, correct only the affected working copy, rerun the affected cases and add a new dated receipt.

### Whole-system concept drawing

These editable concept diagrams show interface roles. They are not pinout, supply, pressure or safety approval; the exact owned-device worksheet governs physical wiring.

![Concept only - physical connections unverified](<../../integration/diagrams/system-overview.svg>)

![Concept only - physical connections unverified](<../../integration/diagrams/wago-bench.svg>)

### Save, reopen and hand off

Record the actual saved result folder, source/configuration versions, requests, acknowledgements, measured feedback, units, quality and source UTC. In Studio, Save/Open/Reopen controls may be below the plots: scroll the main content when necessary. Reopening an existing run is read-only and must not write hardware or replay outputs. Keep the original and failed receipts together with a new dated acceptance sheet.

### Source and update record

Manual ID: `system-build`. [System catalogue](<../../integration/SYSTEM_MANUAL_CATALOGUE.json>) · [Product verification](<../../integration/SYSTEM_PRODUCTS.json>)

Source hashes bind the current model/UI/configuration, check receipts and diagrams. Conceptual diagrams, source inspection, simulation, native softIOC and physical measurements have separate status. The previous 14 integration guides remain unchanged.

## 71. WAGO from supply and terminals to measured I/O {#manual-device-wago}

Manual edition 2026-10-25.1. Begin with the available simulator exercise. Exact owned hardware and physical acceptance remain unverified.

### What a WAGO node is

A node combines a head station, ordered I/O terminals, required supply feeds and an end module. The head station translates network data to the local I/O bus. A coupler exposes process I/O; a programmable PLC may also execute its own logic. Decide who owns outputs before allowing an IOC and PLC to write the same channel.

### First working exercise: exact controls

This is a real available software exercise through localhost Channel Access. It is not a physical WAGO/iseg/valve/gauge/MFC driver. Start with it so that the request→ACK→trend→saved result workflow is understood before wiring.

1. Open `Start_Lab_Controls.command` in the release folder. Opening the window does not start the IOC.

2. Select **DC supply and current limit** and **S2 · Current limit**.

3. Click **Start simulation / 开始模拟**, wait for connected fresh GOOD data, then **Enable outputs / 启用输出**.

4. Click **Apply preset / 应用预设**. Settings are: 12 V request, 0.2 A current limit, 10 ohm load, 5 V/s ramp.

5. After about 2 s the model reaches 2 V, 0.2 A, 0.4 W and CC, while the requested voltage remains 12 V.

6. Click **Save my run / 保存本次**, then **Open my result / 打开结果**. Copy the actual displayed output path into your notebook.

7. Finish with **STOP outputs / 停止输出 → Stop simulation / 结束模拟**. Use **Reopen saved run / 重开记录** to inspect saved data without replay.

Fault practice: select **Freeze sample / 冻结采样 → Apply fault / 应用故障** and observe STALE. Select **Normal / 正常 → Apply fault**, wait for fresh data and explicitly enable outputs again. A reconnect is never an automatic enable. Save the fault run separately and compare quality/timestamps, not just numbers.

### Identify and select the terminals

The existing source mentions 750-352; the current official shortlist includes 750-362 as a candidate, not an approved replacement. Match the actual head and firmware. For the learning bench, the shortlist includes 750-430 DI, 750-530 DO, 750-468 voltage AI and 750-559 AO, plus appropriate feeds/end module. Exact suffixes, current budget and module support must be confirmed before ordering.

750-468 accepts single-ended voltage; it is not an RTD terminal. An RTD/thermocouple/current input must match the sensor and exact terminal variant. Use only the selected model's service tool/web configuration; do not follow old instructions that mix a fieldbus coupler with a different PLC programming environment.

### Power domains, cable and load budget

Draw system power and field power separately. Some terminals do not pass every field-power contact; a correct data-bus connection does not prove that a downstream coil has the right supply. Add feeds only where required by the actual ordered assembly and permitted current.

Worked budget example, not a parts specification: if the verified head/system demand is 0.20 A and two field loads each require 0.10 A, the continuous total is 0.40 A before other loads, losses and startup/inrush. The supply must also meet the manufacturer's head/system rules, load transients and fuse coordination. A nominal 5 A supply does not make every individual terminal 5 A capable.

Choose wire cross-section, strip length, ferrules, fusing, shield and bonding from the actual drawings. DC common and protective earth have different jobs. Where isolation is required, an arbitrary common jumper can defeat it.

### IP addressing and communication layers

The addresses below are a fictional isolated teaching bench, not this owner's network. Use a separate Ethernet adapter/switch and leave the office/laboratory control LAN disconnected during this exercise. Do not apply these addresses to an existing laboratory. Assign real addresses only after the device identities and an unused local subnet are verified.

| Role | Example only | Mask |
|---|---|---|
| Host / 主机 | 192.168.50.10 | 255.255.255.0 |
| WAGO example / 示例 | 192.168.50.20 | 255.255.255.0 |
| iseg controller example / 示例 | 192.168.50.30 | 255.255.255.0 |
| Gauge bridge example / 规管桥示例 | 192.168.50.40 | 255.255.255.0 |
| Ethernet MFC option / 选装MFC | 192.168.50.50 | 255.255.255.0 |

In this isolated example leave gateway/DNS blank; a serial-only device has no IP address. USB and CAN also do not acquire an IP merely because the computer has Ethernet. Use the selected device's supported address tool or web configuration after identifying it. Record MAC, model, firmware, IP, mask and ownership; a link LED or ping reply proves neither the instrument protocol nor correct channels.

| Protocol/service | Port | Meaning |
|---|---|---|
| Modbus TCP | 502/TCP | IOC to verified WAGO/process device |
| Channel Access default | 5064 TCP/UDP;5065 beacons/repeater | Client to IOC, not direct Modbus |
| Kit simulator | 6064/6065 loopback | Current first-lesson config |
| LAB/Studio simulator | 6074/6075 loopback | Current lab_sim.json |
| Native ZERO1 | 6264/6265 loopback | Bounded authored check; owned children stop |
| SNMP default | 161/UDP | Only when selected controller supports SNMP |
| Serial bridge TCP | Configured, not universal | Old source 4001 is not a new default |

Inspect the chosen adapter in macOS System Settings → Network or the Linux network settings. Set only the isolated adapter, not Wi-Fi or a shared control interface. On macOS `networksetup -listallhardwareports` lists adapters; on Linux `ip -br addr` displays configured interfaces. These are diagnostic commands, not an instruction to reconfigure a production network.

```sh
# Only after assigning this example to an isolated bench:
ping -c 2 192.168.50.20
nc -vz -w 2 192.168.50.20 502
```

Expected: a reachable verified bench node may answer ping and accept TCP 502. Some devices disable ping. A timeout is a network/service diagnostic, not permission to try random registers, reset firmware or enable outputs. No physical network command was executed for this guide.

### Build the real process image

Never derive addresses just from front-panel channel count. For each ordered module record its input/output words or bits, optional status/control bytes, alignment and any special registers. Record Modbus function, PDU start address, length, data type, status mask and scale for each block. The address displayed as 40001 in some documents is not automatically the driver start 40001.

The inherited source has 81 observed map declarations across different historical families. These remain evidence of old configurations, not approved addresses for this node. Numeric datatype 0 must be resolved against the chosen driver release. Output-image readback is an echo, not a measured voltage or valve position.

| Position | Actual module/suffix | Input/output width | FC/start/length | Status/scale |
|---|---|---|---|---|
| 1 | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| 2 | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| 3 | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| 4 | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| 5 | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| 6 | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |

### Install software and verify the boundary

The following commands run authored software checks and source processing only. They do not execute the imported server startup scripts and do not contact hardware. Run them from the current release, preserving the earlier receipts.

```sh
cd /Volumes/PSSD/codex/epics/releases/2026-10-25.1
../../runtime/py312/bin/python -B -m epics_lab doctor
../../runtime/py312/bin/python -B integration/tools/validate_zero1.py
../../runtime/py312/bin/python -B integration/tools/preflight_servers.py
```

Expected evidence: native ZERO1 PASS covers disabled startup, explicit enable, calculated echo, native ao limit, STOP, restart without replay, CSV reopen and owned-process cleanup. The 12 profile preflight passes disconnected contracts and explicitly rejects physical I/O. The 22/22 pinned-asyn macro result is database macro expansion only. None of these is a physical-device pass.

[ZERO1 receipt](<../../integration/evidence/ZERO1_IOC_CHECK.json>) · [12 profile receipt](<../../integration/evidence/SERVER_PREFLIGHT.json>) · [Macro receipt](<../../integration/evidence/SOURCE_PINNED_ASYN_CHECK.json>)

[Traditional EPICS software installation, pinned source build and first IOC](<future-installation_EN.md>)

### Commission DI, DO, AI and AO in order

DI: with outputs disconnected, apply only the rated switch/contact circuit and record both states. Prove the selected raw bit belongs to that physical terminal; toggle one input at a time.

DO: start with a rated indicator or dummy driver. Verify startup OFF, explicit enable, ON, OFF and STOP using a meter/indicator. Check per-channel/total current and suppression for any inductive load.

AI: inject a known reference within the approved input type and record raw/status/engineering values at zero, midrange and high reference. Single-ended channels need the specified common reference and allowed common-mode range.

AO: disconnect actual supplies. Measure a known approved low output with an independent DMM, then a midrange point; stop and restart to confirm zero/inactive behavior. Do not assume 12 bit resolution means the raw word is 0..4095; the module may align data/status differently.

Only after these steps connect an external instrument through its verified analog interface, including enable, monitor and interlock semantics. A signal cable must not defeat galvanic isolation or connect an unexpected power rail.

### Editable cable and pin worksheet

Use the actual connector mating-face drawing, not cable colour alone. A plug viewed from the wire side may mirror the device view. Record both cable ends and continuity before applying power. The UNVERIFIED fields below are intentional; no source-family pin is approved for an unidentified owned device.

| Function | From connector/pin | To connector/pin | Signal/supply | Evidence/reviewer |
|---|---|---|---|---|
| System 24 V | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| System 0 V | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Field 24 V | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Field 0 V | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Protective bonding | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| DI channel | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| DO channel | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| AI signal/common | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| AO signal/common | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Shield | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Ethernet | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |

[Download the editable CSV](<../../integration/worksheets/device-wago.csv>).

### Diagnose a value that is wrong or missing

No link: check the selected adapter, cable, power and one unused IP. TCP 502 refused: confirm the correct head/service, not CA settings. Protocol timeout: check unit ID, function, block length and supported addressing; do not scan arbitrary blocks. Plausible but wrong value: inspect raw word, status bits, signedness, word order and scale before changing calibration. Wrong output: STOP and verify the physical channel map with all process loads disconnected.

A software freeze, actual cable loss, head reboot and IOC restart are different tests. Save each result with source timestamp and quality. Unknown, invalid or stale data inhibits dependent new output requests. Reconnect never re-enables the output or restores the last setpoint.

### Measured acceptance and rollback

The rows below are the physical acceptance sheet for WAGO. Define numerical tolerances and a maximum stop deadline from the exact equipment before the run. A software ACK or register echo cannot fill the independent-measurement column.

| Case | Required evidence | Current physical status |
|---|---|---|
| Identity | Model/suffix, serial, firmware, photo, manual revision, approved range | UNVERIFIED |
| Wiring | Both connector views, pins, polarity, continuity, supply, isolation, driver/load | UNVERIFIED |
| Initial state | Inactive output; actual feedback checked before explicit enable | NOT RUN |
| Read-only | Identity/status plus known reference; units and quality checked | NOT RUN |
| Normal request | Only one approved low energy request; independent feedback compared | NOT RUN |
| Fault | Invalid/stale/disconnect/partial reply/late acknowledgement; new dependent requests inhibited | NOT RUN |
| STOP | Bounded cancel/stop confirmed independently; unconfirmed stop reported | NOT RUN |
| Restart | No automatic enable or output replay; file reopening read-only | NOT RUN |
| Evidence | Raw data, commands, quality/timestamps, source/configuration hashes, operator, date, tolerance | NOT RUN |

Do not erase a failed trial or relabel a model test as measured hardware. Preserve the previous working profile, correct only the affected working copy, rerun the affected cases and add a new dated receipt.

### Whole-system concept drawing

These editable concept diagrams show interface roles. They are not pinout, supply, pressure or safety approval; the exact owned-device worksheet governs physical wiring.

![Concept only - physical connections unverified](<../../integration/diagrams/wago-bench.svg>)

### Save, reopen and hand off

Record the actual saved result folder, source/configuration versions, requests, acknowledgements, measured feedback, units, quality and source UTC. In Studio, Save/Open/Reopen controls may be below the plots: scroll the main content when necessary. Reopening an existing run is read-only and must not write hardware or replay outputs. Keep the original and failed receipts together with a new dated acceptance sheet.

### Source and update record

Manual ID: `device-wago`. [System catalogue](<../../integration/SYSTEM_MANUAL_CATALOGUE.json>) · [Product verification](<../../integration/SYSTEM_PRODUCTS.json>)

Source hashes bind the current model/UI/configuration, check receipts and diagrams. Conceptual diagrams, source inspection, simulation, native softIOC and physical measurements have separate status. The previous 14 integration guides remain unchanged.

## 72. iseg and MPOD identification, cables and communication {#manual-device-iseg}

Manual edition 2026-10-25.1. Begin with the available simulator exercise. Exact owned hardware and physical acceptance remain unverified.

### Identify the complete HV system first

iseg is a device family, not one universal protocol. Record crate/bin, controller, each module, channel count, voltage/current/polarity, output connector/cable, firmware and independent interlock. Keep the output physically unenergized for identity/network work. A module model alone does not determine the controller or an EPICS PV list.

### First working exercise: exact controls

This is a real available software exercise through localhost Channel Access. It is not a physical WAGO/iseg/valve/gauge/MFC driver. Start with it so that the request→ACK→trend→saved result workflow is understood before wiring.

1. Open `Start_Lab_Controls.command` in the release folder. Opening the window does not start the IOC.

2. Select **DC supply and current limit** and **S2 · Current limit**.

3. Click **Start simulation / 开始模拟**, wait for connected fresh GOOD data, then **Enable outputs / 启用输出**.

4. Click **Apply preset / 应用预设**. Settings are: 12 V request, 0.2 A current limit, 10 ohm load, 5 V/s ramp.

5. After about 2 s the model reaches 2 V, 0.2 A, 0.4 W and CC, while the requested voltage remains 12 V.

6. Click **Save my run / 保存本次**, then **Open my result / 打开结果**. Copy the actual displayed output path into your notebook.

7. Finish with **STOP outputs / 停止输出 → Stop simulation / 结束模拟**. Use **Reopen saved run / 重开记录** to inspect saved data without replay.

Fault practice: select **Freeze sample / 冻结采样 → Apply fault / 应用故障** and observe STALE. Select **Normal / 正常 → Apply fault**, wait for fresh data and explicitly enable outputs again. A reconnect is never an automatic enable. Save the fault run separately and compare quality/timestamps, not just numbers.

### Choose one communication architecture

| Architecture | Required identity | Client/integration |
|---|---|---|
| iCS/native EPICS | Exact CC24/iCSmini2/controller and enabled IOC | Read vendor-generated PV list; isolated CA client |
| MPOD/SNMP | Exact MPOD controller, firmware and matching MIB | Read-only SNMP first; separate owned EPICS bridge |
| Direct CAN | Exact module CAN protocol, interface, bitrate, IDs, termination | One CAN owner; compatible driver and controller policy |
| Other SCPI/serial | Only if exact unit documents it | Model-specific adapter; no generic VSET/VMON assumption |

A CAN connector and an Ethernet connector may be physically similar but are not interchangeable. Do not run a direct CAN master and a crate/controller owner concurrently without documented arbitration. A standard MPOD Ethernet/SNMP controller and the optional CC24/iCS services require different configuration and software.

### Representative official products and documents

Checked 25 October 2026 for the stated limited scope. These are comparison/quotation candidates, not known owned models or guaranteed replacements. Finland/China quotes must identify full article number, accessories, protocol/software entitlement, lead time, local support and commercial terms; budget and quantities remain unknown.

| Candidate | Verified scope | Official links |
|---|---|---|
| iseg MMS CC24/CC23 controller family | CC24 master/CC23 slave architecture and preconfigured iCS services including EPICS and SNMP; controller CAN extension is distinct from an Ethernet client interface. | [product](https://iseg-hv.com/en/products/detail/MMS-Controller) · [manual/reference](https://iseg-hv.com/download/ACCESSORIES/iCSmini2/archive/iseg_manual_iCSmini2_en_2.6.pdf) |
| WIENER MPOD full size system; controller option matters | Modular crate/controller; standard Ethernet SNMP and optional iseg CC24/iCS controller with EPICS are different choices. MPOD 3.2 manual describes read commands and MIB channel indexing. | [product](https://www.wiener-d.com/product/mpod-full-size-crate/) · [manual/reference](https://iseg-hv.com/download/SYSTEMS/MMS/MPOD/WIENER_MPOD_Manual_3.2.pdf) |

[WAGO/iseg/MPOD supplier shortlist and quotation worksheet](<purchasing_EN.md>)

### Cables, grounding and interlock record

Use the module manufacturer's output connector and rated cable assembly for polarity, voltage, current, shielding and return. A BNC-like connector is not proof of an HV rating. Record whether outputs share a return or float, and the permitted isolation voltage. Do not connect a grounded oscilloscope or generic DMM until its range/category and grounding effect are approved.

CAN wiring needs the exact connector pinout, bus topology, allowed length/bitrate, reference/shield and specified termination. Check unpowered continuity against the selected manual. Ethernet uses a standard patch cable to the controller's Ethernet port, not an unidentified CAN/serial socket.

The hardware inhibit/interlock is a separate rated circuit with defined open-circuit and power-loss states. WAGO may supervise status or an approved request interface; it does not make an ordinary DO or calc record a safety relay. Record independent feedback of the actual inhibited/disabled state.

### IP addressing and communication layers

The addresses below are a fictional isolated teaching bench, not this owner's network. Use a separate Ethernet adapter/switch and leave the office/laboratory control LAN disconnected during this exercise. Do not apply these addresses to an existing laboratory. Assign real addresses only after the device identities and an unused local subnet are verified.

| Role | Example only | Mask |
|---|---|---|
| Host / 主机 | 192.168.50.10 | 255.255.255.0 |
| WAGO example / 示例 | 192.168.50.20 | 255.255.255.0 |
| iseg controller example / 示例 | 192.168.50.30 | 255.255.255.0 |
| Gauge bridge example / 规管桥示例 | 192.168.50.40 | 255.255.255.0 |
| Ethernet MFC option / 选装MFC | 192.168.50.50 | 255.255.255.0 |

In this isolated example leave gateway/DNS blank; a serial-only device has no IP address. USB and CAN also do not acquire an IP merely because the computer has Ethernet. Use the selected device's supported address tool or web configuration after identifying it. Record MAC, model, firmware, IP, mask and ownership; a link LED or ping reply proves neither the instrument protocol nor correct channels.

| Protocol/service | Port | Meaning |
|---|---|---|
| Modbus TCP | 502/TCP | IOC to verified WAGO/process device |
| Channel Access default | 5064 TCP/UDP;5065 beacons/repeater | Client to IOC, not direct Modbus |
| Kit simulator | 6064/6065 loopback | Current first-lesson config |
| LAB/Studio simulator | 6074/6075 loopback | Current lab_sim.json |
| Native ZERO1 | 6264/6265 loopback | Bounded authored check; owned children stop |
| SNMP default | 161/UDP | Only when selected controller supports SNMP |
| Serial bridge TCP | Configured, not universal | Old source 4001 is not a new default |

### Install software and verify the boundary

The following commands run authored software checks and source processing only. They do not execute the imported server startup scripts and do not contact hardware. Run them from the current release, preserving the earlier receipts.

```sh
cd /Volumes/PSSD/codex/epics/releases/2026-10-25.1
../../runtime/py312/bin/python -B -m epics_lab doctor
../../runtime/py312/bin/python -B integration/tools/validate_zero1.py
../../runtime/py312/bin/python -B integration/tools/preflight_servers.py
```

Expected evidence: native ZERO1 PASS covers disabled startup, explicit enable, calculated echo, native ao limit, STOP, restart without replay, CSV reopen and owned-process cleanup. The 12 profile preflight passes disconnected contracts and explicitly rejects physical I/O. The 22/22 pinned-asyn macro result is database macro expansion only. None of these is a physical-device pass.

[ZERO1 receipt](<../../integration/evidence/ZERO1_IOC_CHECK.json>) · [12 profile receipt](<../../integration/evidence/SERVER_PREFLIGHT.json>) · [Macro receipt](<../../integration/evidence/SOURCE_PINNED_ASYN_CHECK.json>)

[Traditional EPICS software installation, pinned source build and first IOC](<future-installation_EN.md>)

### Read identity and status before any output

For native iCS, obtain the current generated database/substitution/PV list from that controller's configuration service. Preserve its version/hash privately and rename only in a reviewed bridge/profile. Read identity, module/channel status, configured limits and measured monitor values with outputs disabled; do not guess PV names from an old laboratory.

For MPOD/SNMP, install a compatible Net-SNMP client and the exact controller MIB, then read only crate identity/status. Supply a locally configured read-only credential; no default or real community is printed here. The example below is a manual command for an explicitly identified isolated bench, not an action performed during documentation.

```sh
# Variables must name only an identified isolated bench.
: "${ISEG_IP:?Set the approved isolated controller address}"
: "${MIB_DIR:?Set the matching local MIB directory}"
: "${SNMP_READ_COMMUNITY:?Use a private read-only configuration}"
snmpget -v 2c -t 1 -r 0 -M +"$MIB_DIR" \
  -m +WIENER-CRATE-MIB -c "$SNMP_READ_COMMUNITY" \
  "$ISEG_IP" sysMainSwitch.0
```

Expected: the status of the selected crate, with no state change. A timeout does not justify snmpset, resetting the crate or trying credentials. Validate slot/channel/OID mapping from the current MIB and controller before creating channel records.

### Editable cable and pin worksheet

Use the actual connector mating-face drawing, not cable colour alone. A plug viewed from the wire side may mirror the device view. Record both cable ends and continuity before applying power. The UNVERIFIED fields below are intentional; no source-family pin is approved for an unidentified owned device.

| Function | From connector/pin | To connector/pin | Signal/supply | Evidence/reviewer |
|---|---|---|---|---|
| Controller Ethernet | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| CANH | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| CANL | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| CAN reference/shield | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| CAN termination | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Interlock | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| HV output | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| HV return | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Voltage/current monitor | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Protective earth | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |

[Download the editable CSV](<../../integration/worksheets/device-iseg.csv>).

### Commission one channel under a separate approved procedure

The generic SUPPLY simulation is only a training analogy; it is not an iseg hardware backend. Before physical energizing, specify the exact load/cable/enclosure, discharge path, output polarity, maximum voltage/current/power, ramp and trip/inhibit behavior. The operator-approved procedure begins with all outputs disabled and one selected channel; its test limits are device/load-specific, not the simulator's 30 V range.

Separate setpoint, protocol acknowledgement, internal measured monitor and independent reference. Test channel addressing, limit/trip indications, inhibit, bounded ramp cancel/STOP and restart without enabling. A software OFF request is unconfirmed until the required state/readback and discharge acceptance are observed. Never auto power-cycle a crate as error recovery.

### Measured acceptance and rollback

The rows below are the physical acceptance sheet for iseg/MPOD. Define numerical tolerances and a maximum stop deadline from the exact equipment before the run. A software ACK or register echo cannot fill the independent-measurement column.

| Case | Required evidence | Current physical status |
|---|---|---|
| Identity | Model/suffix, serial, firmware, photo, manual revision, approved range | UNVERIFIED |
| Wiring | Both connector views, pins, polarity, continuity, supply, isolation, driver/load | UNVERIFIED |
| Initial state | Inactive output; actual feedback checked before explicit enable | NOT RUN |
| Read-only | Identity/status plus known reference; units and quality checked | NOT RUN |
| Normal request | Only one approved low energy request; independent feedback compared | NOT RUN |
| Fault | Invalid/stale/disconnect/partial reply/late acknowledgement; new dependent requests inhibited | NOT RUN |
| STOP | Bounded cancel/stop confirmed independently; unconfirmed stop reported | NOT RUN |
| Restart | No automatic enable or output replay; file reopening read-only | NOT RUN |
| Evidence | Raw data, commands, quality/timestamps, source/configuration hashes, operator, date, tolerance | NOT RUN |

Do not erase a failed trial or relabel a model test as measured hardware. Preserve the previous working profile, correct only the affected working copy, rerun the affected cases and add a new dated receipt.

### Whole-system concept drawing

These editable concept diagrams show interface roles. They are not pinout, supply, pressure or safety approval; the exact owned-device worksheet governs physical wiring.

![Concept only - physical connections unverified](<../../integration/diagrams/iseg-paths.svg>)

### Save, reopen and hand off

Record the actual saved result folder, source/configuration versions, requests, acknowledgements, measured feedback, units, quality and source UTC. In Studio, Save/Open/Reopen controls may be below the plots: scroll the main content when necessary. Reopening an existing run is read-only and must not write hardware or replay outputs. Keep the original and failed receipts together with a new dated acceptance sheet.

### Source and update record

Manual ID: `device-iseg`. [System catalogue](<../../integration/SYSTEM_MANUAL_CATALOGUE.json>) · [Product verification](<../../integration/SYSTEM_PRODUCTS.json>)

Source hashes bind the current model/UI/configuration, check receipts and diagrams. Conceptual diagrams, source inspection, simulation, native softIOC and physical measurements have separate status. The previous 14 integration guides remain unchanged.

## 73. Valves from coil and feedback to tested operation {#manual-device-valves}

Manual edition 2026-10-25.1. Begin with the available simulator exercise. Exact owned hardware and physical acceptance remain unverified.

### A valve is more than a digital bit

A command requests an action; coil voltage, actuator motion, end-switch feedback and leak-tight process isolation are different observations. Record whether the valve is direct solenoid, pneumatic with pilot solenoid, manual, motorized or a proportional control valve. A 24 V label does not identify its flow direction, actuator fail-state, pressure limits or connector.

### First working exercise: exact controls

This is a real available software exercise through localhost Channel Access. It is not a physical WAGO/iseg/valve/gauge/MFC driver. Start with it so that the request→ACK→trend→saved result workflow is understood before wiring.

1. Open `Start_Lab_Controls.command` in the release folder. Opening the window does not start the IOC.

2. Select **Vacuum and gas** and **V3 · Admit gas**.

3. Click **Start simulation / 开始模拟**, wait for connected fresh GOOD data, then **Enable outputs / 启用输出**.

4. Click **Apply preset / 应用预设**. Settings are: pump ON, valve OPEN, flow 2 sccm, leak 0.

5. Pressure approaches 0.002001 mbar; close Gas valve with Apply controls to recover.

6. Click **Save my run / 保存本次**, then **Open my result / 打开结果**. Copy the actual displayed output path into your notebook.

7. Finish with **STOP outputs / 停止输出 → Stop simulation / 结束模拟**. Use **Reopen saved run / 重开记录** to inspect saved data without replay.

Fault practice: select **Freeze sample / 冻结采样 → Apply fault / 应用故障** and observe STALE. Select **Normal / 正常 → Apply fault**, wait for fresh data and explicitly enable outputs again. A reconnect is never an automatic enable. Save the fault run separately and compare quality/timestamps, not just numbers.

### Representative official products and documents

Checked 25 October 2026 for the stated limited scope. These are comparison/quotation candidates, not known owned models or guaranteed replacements. Finland/China quotes must identify full article number, accessories, protocol/software entitlement, lead time, local support and commercial terms; budget and quantities remain unknown.

| Candidate | Verified scope | Official links |
|---|---|---|
| Bürkert Type 6011 representative article 134111 | Representative normally closed 2/2 direct solenoid, 24 VDC 4 W, G 1/8 stainless/FKM variant. Connector, media and pressure limits are article-specific. | [product](https://www.burkert-usa.com/en/products/134111) · [manual/reference](https://www.burkert.com/en/Media/plm/MAN/MA/ma6011-standard-eu-ml.pdf) |
| VAT Series 01.0 Mini UHV Gate Valve | Manual and pneumatic versions; actuator may close on spring, open on spring or be double acting. Position-indicator/solenoid/flange options differ. | [product](https://www.vatgroup.com/series/mini-uhv-gate-valve) · [manual/reference](https://www.vatgroup.com/series/mini-uhv-gate-valve/01032-UE42) |

[WAGO/iseg/MPOD supplier shortlist and quotation worksheet](<purchasing_EN.md>)

### Choose the physical valve and fail-state

A small process-solenoid example and a UHV gate valve are not substitutes. Specify media compatibility, cleanliness, seals, connector/flange, pressure and opening pressure-difference limits, leak rate, conductance/orifice and duty cycle. For a pneumatic valve also specify air quality, regulator, tubing, pilot valves, single/double action and loss-of-air behavior.

Normally closed means the selected actuator/circuit returns toward closed in its stated deenergized condition; it is not a guarantee of zero leakage or behavior under every pressure. VAT series 01.0 includes closing-spring, opening-spring and double-acting choices. Identify the complete article, not only the series. Measure the actual no-power/no-air state during commissioning.

### Coil supply and driver circuit

A valve coil is not a Pi GPIO load. Use a rated WAGO output/industrial driver or approved relay interface with an external supply, fuse and load protection. Confirm output topology: sourcing PNP, sinking NPN, isolated contact or another driver type. Confirm common/reference and whether isolation must be retained.

Worked electrical example only: a representative 24 VDC 4 W coil has nominal steady current I=P/V=4/24=0.167 A. That does not prove compatibility with a 0.5 A output: inrush, duty, wiring, thermal limits, total terminal current and protection still matter.

An inductive DC coil needs the manufacturer-approved suppression. A diode has polarity and can slow release; a plug with LED/suppressor may also impose polarity. Do not choose a generic flyback orientation or suppressor from wire colour. Verify release time against the required fail-state. AC coils need a different rated protection approach.

```text
approvedDC -> fuse -> rated output/driver -> valvecoil -> approvedreturn
                                 |
                         approved suppression

open/closed limits -> compatibleDI -> measuredposition/status
EPICSrequest -> driverrequest    (not directPiGPIO)
```

### Feedback and state machine

Use separate OPEN_REQUEST and CLOSE/STOP requests, command acknowledgement and independent OPEN/CLOSED feedback where available. Proposed physical states are UNKNOWN, CLOSED, OPENING, OPEN, CLOSING and FAULT. These are a future adapter contract, not implemented valve PV names.

An opening command may be acknowledged while the mechanism is blocked. Both end-switches true may indicate wiring/polarity failure; both false may be intermediate or faulty depending on the exact actuator. Give every move a bounded deadline and use manufacturer-defined switch semantics. Unknown/stale feedback cannot assert a safe closed position.

An EPICS permit supervises normal operation. Process protection, emergency stop and independent gas/HV isolation need their separately engineered circuits; a software bit cannot certify them.

### IP addressing and communication layers

The addresses below are a fictional isolated teaching bench, not this owner's network. Use a separate Ethernet adapter/switch and leave the office/laboratory control LAN disconnected during this exercise. Do not apply these addresses to an existing laboratory. Assign real addresses only after the device identities and an unused local subnet are verified.

| Role | Example only | Mask |
|---|---|---|
| Host / 主机 | 192.168.50.10 | 255.255.255.0 |
| WAGO example / 示例 | 192.168.50.20 | 255.255.255.0 |
| iseg controller example / 示例 | 192.168.50.30 | 255.255.255.0 |
| Gauge bridge example / 规管桥示例 | 192.168.50.40 | 255.255.255.0 |
| Ethernet MFC option / 选装MFC | 192.168.50.50 | 255.255.255.0 |

In this isolated example leave gateway/DNS blank; a serial-only device has no IP address. USB and CAN also do not acquire an IP merely because the computer has Ethernet. Use the selected device's supported address tool or web configuration after identifying it. Record MAC, model, firmware, IP, mask and ownership; a link LED or ping reply proves neither the instrument protocol nor correct channels.

| Protocol/service | Port | Meaning |
|---|---|---|
| Modbus TCP | 502/TCP | IOC to verified WAGO/process device |
| Channel Access default | 5064 TCP/UDP;5065 beacons/repeater | Client to IOC, not direct Modbus |
| Kit simulator | 6064/6065 loopback | Current first-lesson config |
| LAB/Studio simulator | 6074/6075 loopback | Current lab_sim.json |
| Native ZERO1 | 6264/6265 loopback | Bounded authored check; owned children stop |
| SNMP default | 161/UDP | Only when selected controller supports SNMP |
| Serial bridge TCP | Configured, not universal | Old source 4001 is not a new default |

### Install software and verify the boundary

The following commands run authored software checks and source processing only. They do not execute the imported server startup scripts and do not contact hardware. Run them from the current release, preserving the earlier receipts.

```sh
cd /Volumes/PSSD/codex/epics/releases/2026-10-25.1
../../runtime/py312/bin/python -B -m epics_lab doctor
../../runtime/py312/bin/python -B integration/tools/validate_zero1.py
../../runtime/py312/bin/python -B integration/tools/preflight_servers.py
```

Expected evidence: native ZERO1 PASS covers disabled startup, explicit enable, calculated echo, native ao limit, STOP, restart without replay, CSV reopen and owned-process cleanup. The 12 profile preflight passes disconnected contracts and explicitly rejects physical I/O. The 22/22 pinned-asyn macro result is database macro expansion only. None of these is a physical-device pass.

[ZERO1 receipt](<../../integration/evidence/ZERO1_IOC_CHECK.json>) · [12 profile receipt](<../../integration/evidence/SERVER_PREFLIGHT.json>) · [Macro receipt](<../../integration/evidence/SOURCE_PINNED_ASYN_CHECK.json>)

[Traditional EPICS software installation, pinned source build and first IOC](<future-installation_EN.md>)

### Commission using an indicator before a valve

1. Disconnect the real coil and process line. Use a rated indicator/dummy load and two independent input fixtures for open/closed feedback.

2. Verify startup OFF, explicit enable, one opening request and its bounded timeout. Toggle the feedback fixture only after the request; the display must distinguish command ACK from open feedback.

3. Test contradictory feedback, wrong polarity, no feedback, stale/disconnected input and output driver failure. The new request must be inhibited or fail visibly; no automatic repeat pulse is permitted.

4. Verify STOP/cancel clears queued opening requests and returns the approved dummy state. A bo.HIGH pulse is a timed return to zero, not debounce and not proof of mechanical closure.

5. Only after electrical acceptance, complete the approved pneumatic/fluidic procedure with isolated pressure and qualified assembly. Measure actual travel, no-power/no-air state and required leak/shutoff performance; do not derive them from the indicator trial.

### Editable cable and pin worksheet

Use the actual connector mating-face drawing, not cable colour alone. A plug viewed from the wire side may mirror the device view. Record both cable ends and continuity before applying power. The UNVERIFIED fields below are intentional; no source-family pin is approved for an unidentified owned device.

| Function | From connector/pin | To connector/pin | Signal/supply | Evidence/reviewer |
|---|---|---|---|---|
| Coil positive | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Coil return | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Suppressor | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Driver request | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Driver common/isolation | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Open feedback | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Closed feedback | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Feedback supply | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Feedback common | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Pneumatic inlet | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Process inlet/outlet | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |

[Download the editable CSV](<../../integration/worksheets/device-valves.csv>).

### Troubleshooting by layer

No coil voltage: inspect enable, output type, fuse and field supply. Correct voltage but no motion: stop and check the exact coil, plug, actuator, pressure/air and mechanical condition. Motion but wrong feedback: inspect switch type, supply, common, input polarity and channel map. Closed feedback but continuing flow: treat as a process/shutoff failure, not a reason to invert the EPICS label. Loss of air or communication must follow its approved fail state; do not repeatedly energize to clear an error.

### Measured acceptance and rollback

The rows below are the physical acceptance sheet for the selected valve/actuator. Define numerical tolerances and a maximum stop deadline from the exact equipment before the run. A software ACK or register echo cannot fill the independent-measurement column.

| Case | Required evidence | Current physical status |
|---|---|---|
| Identity | Model/suffix, serial, firmware, photo, manual revision, approved range | UNVERIFIED |
| Wiring | Both connector views, pins, polarity, continuity, supply, isolation, driver/load | UNVERIFIED |
| Initial state | Inactive output; actual feedback checked before explicit enable | NOT RUN |
| Read-only | Identity/status plus known reference; units and quality checked | NOT RUN |
| Normal request | Only one approved low energy request; independent feedback compared | NOT RUN |
| Fault | Invalid/stale/disconnect/partial reply/late acknowledgement; new dependent requests inhibited | NOT RUN |
| STOP | Bounded cancel/stop confirmed independently; unconfirmed stop reported | NOT RUN |
| Restart | No automatic enable or output replay; file reopening read-only | NOT RUN |
| Evidence | Raw data, commands, quality/timestamps, source/configuration hashes, operator, date, tolerance | NOT RUN |

Do not erase a failed trial or relabel a model test as measured hardware. Preserve the previous working profile, correct only the affected working copy, rerun the affected cases and add a new dated receipt.

### Whole-system concept drawing

These editable concept diagrams show interface roles. They are not pinout, supply, pressure or safety approval; the exact owned-device worksheet governs physical wiring.

![Concept only - physical connections unverified](<../../integration/diagrams/gas-line.svg>)

### Save, reopen and hand off

Record the actual saved result folder, source/configuration versions, requests, acknowledgements, measured feedback, units, quality and source UTC. In Studio, Save/Open/Reopen controls may be below the plots: scroll the main content when necessary. Reopening an existing run is read-only and must not write hardware or replay outputs. Keep the original and failed receipts together with a new dated acceptance sheet.

### Source and update record

Manual ID: `device-valves`. [System catalogue](<../../integration/SYSTEM_MANUAL_CATALOGUE.json>) · [Product verification](<../../integration/SYSTEM_PRODUCTS.json>)

Source hashes bind the current model/UI/configuration, check receipts and diagrams. Conceptual diagrams, source inspection, simulation, native softIOC and physical measurements have separate status. The previous 14 integration guides remain unchanged.

## 74. Pressure gauges, controllers, cables and valid measurements {#manual-device-gauges}

Manual edition 2026-10-25.1. Begin with the available simulator exercise. Exact owned hardware and physical acceptance remain unverified.

### Separate the pressure sensor, controller and EPICS

A gauge head senses a physical quantity; a controller may supply/identify the head and display a pressure; an IOC transports values/status; a GUI presents them. Some active gauges provide their own analog/digital output, while other heads require a compatible controller. Identify both the head and controller, not just the display brand.

### First working exercise: exact controls

This is a real available software exercise through localhost Channel Access. It is not a physical WAGO/iseg/valve/gauge/MFC driver. Start with it so that the request→ACK→trend→saved result workflow is understood before wiring.

1. Open `Start_Lab_Controls.command` in the release folder. Opening the window does not start the IOC.

2. Select **Vacuum and gas** and **V1 · Pump down**.

3. Click **Start simulation / 开始模拟**, wait for connected fresh GOOD data, then **Enable outputs / 启用输出**.

4. Click **Apply preset / 应用预设**. Settings are: pump ON, valve CLOSED, flow 0, leak 0.

5. From a fresh model, pressure falls from 0.001 to about 7.73 e-6 mbar after 5 s.

6. Click **Save my run / 保存本次**, then **Open my result / 打开结果**. Copy the actual displayed output path into your notebook.

7. Finish with **STOP outputs / 停止输出 → Stop simulation / 结束模拟**. Use **Reopen saved run / 重开记录** to inspect saved data without replay.

Fault practice: select **Freeze sample / 冻结采样 → Apply fault / 应用故障** and observe STALE. Select **Normal / 正常 → Apply fault**, wait for fresh data and explicitly enable outputs again. A reconnect is never an automatic enable. Save the fault run separately and compare quality/timestamps, not just numbers.

### Representative official products and documents

Checked 25 October 2026 for the stated limited scope. These are comparison/quotation candidates, not known owned models or guaranteed replacements. Finland/China quotes must identify full article number, accessories, protocol/software entitlement, lead time, local support and commercial terms; budget and quantities remain unknown.

| Candidate | Verified scope | Official links |
|---|---|---|
| INFICON TPG 361/TPG 362 controller family | Gauge-dependent readout with serial/USB/Ethernet interfaces and analog outputs; connector and protocol details are revision-specific. Official manual IG 3500 BEN 2016-07 provides the reference. | [product](https://www.inficon.com/en/products/vacuum-gauge-and-controller/tpg36x) · [manual/reference](https://www.inficon.com/media/10089/download/Operating-Manual-TPG36x.pdf?inline=true&language=en&v=1) |

[WAGO/iseg/MPOD supplier shortlist and quotation worksheet](<purchasing_EN.md>)

### Choose a signal path

| Path | What is needed | What it proves |
|---|---|---|
| Analog voltage | Head/controller output compatible with selected AI range/reference | Voltage plus verified pressure transfer/status |
| 4..20 mA | Exact transmitter/source-sink/loop/isolation | Current plus calibrated pressure and faults |
| RS232/RS485 | Exact protocol, cable, baud, address, termination | Complete frames/status; not generic PR 1 float |
| Ethernet/USB | Supported service/driver, port and ownership | Transport availability does not identify gauge |

### Mechanical and electrical connection

Confirm flange/seal compatibility, pressure range, gas/material compatibility, allowed mounting, cleanliness and any controller power limits. A gas-dependent Pirani/ionization reading and a capacitance manometer do not share one universal calibration. Do not use a generic pressure threshold to start a pump or enable HV before the correct gauge/status logic is approved.

Use the original compatible head cable. Its connector may carry supply, measurement, identification and control signals; it is not interchangeable with a generic serial or Ethernet cable. A controller's sensor port, analog/control port, relay port, RS485, USB and Ethernet have different functions even when nearby. Connector names in the representative TPG manual guide cable selection only after its exact revision matches the actual unit.

For analog AI, record signal/common/shield, load and allowed common-mode. For RS485 record the actual D+/D- or A/B definitions rather than assuming naming polarity, plus reference/shield and termination. USB supplies/grounds can alter an isolation scheme.

### Pressure units, logarithms and valid status

Keep the sensor unit and displayed unit explicit: 1 mbar=100 Pa; 1 Pa=0.01 mbar. A unitless raw value, 0 V, sensor OFF, underrange, overrange and communication failure are not interchangeable pressure values. A stable old number is stale if its source timestamp stops advancing.

Many analog vacuum signals are logarithmic or piecewise. Use the exact head/controller transfer and error range, not a linearly scaled 0..10 V pressure assumption. Worked mathematical fixture only: define P=10^-3*10^((U-1)/1)mbar, where U is volts. U=1 V gives 10^-3 mbar; U=3 V gives 0.1 mbar. This is a deliberately chosen teaching transfer, not the TPG/gauge calibration.

Keep raw voltage/current, device status, selected gas/scale, calculated pressure, quality, source UTC and age. Guard calculation against nonfinite/out-of-range data. A held last-good pressure must not continue authorizing dependent valves/HV after a fault.

### IP addressing and communication layers

The addresses below are a fictional isolated teaching bench, not this owner's network. Use a separate Ethernet adapter/switch and leave the office/laboratory control LAN disconnected during this exercise. Do not apply these addresses to an existing laboratory. Assign real addresses only after the device identities and an unused local subnet are verified.

| Role | Example only | Mask |
|---|---|---|
| Host / 主机 | 192.168.50.10 | 255.255.255.0 |
| WAGO example / 示例 | 192.168.50.20 | 255.255.255.0 |
| iseg controller example / 示例 | 192.168.50.30 | 255.255.255.0 |
| Gauge bridge example / 规管桥示例 | 192.168.50.40 | 255.255.255.0 |
| Ethernet MFC option / 选装MFC | 192.168.50.50 | 255.255.255.0 |

In this isolated example leave gateway/DNS blank; a serial-only device has no IP address. USB and CAN also do not acquire an IP merely because the computer has Ethernet. Use the selected device's supported address tool or web configuration after identifying it. Record MAC, model, firmware, IP, mask and ownership; a link LED or ping reply proves neither the instrument protocol nor correct channels.

| Protocol/service | Port | Meaning |
|---|---|---|
| Modbus TCP | 502/TCP | IOC to verified WAGO/process device |
| Channel Access default | 5064 TCP/UDP;5065 beacons/repeater | Client to IOC, not direct Modbus |
| Kit simulator | 6064/6065 loopback | Current first-lesson config |
| LAB/Studio simulator | 6074/6075 loopback | Current lab_sim.json |
| Native ZERO1 | 6264/6265 loopback | Bounded authored check; owned children stop |
| SNMP default | 161/UDP | Only when selected controller supports SNMP |
| Serial bridge TCP | Configured, not universal | Old source 4001 is not a new default |

### Install software and verify the boundary

The following commands run authored software checks and source processing only. They do not execute the imported server startup scripts and do not contact hardware. Run them from the current release, preserving the earlier receipts.

```sh
cd /Volumes/PSSD/codex/epics/releases/2026-10-25.1
../../runtime/py312/bin/python -B -m epics_lab doctor
../../runtime/py312/bin/python -B integration/tools/validate_zero1.py
../../runtime/py312/bin/python -B integration/tools/preflight_servers.py
```

Expected evidence: native ZERO1 PASS covers disabled startup, explicit enable, calculated echo, native ao limit, STOP, restart without replay, CSV reopen and owned-process cleanup. The 12 profile preflight passes disconnected contracts and explicitly rejects physical I/O. The 22/22 pinned-asyn macro result is database macro expansion only. None of these is a physical-device pass.

[ZERO1 receipt](<../../integration/evidence/ZERO1_IOC_CHECK.json>) · [12 profile receipt](<../../integration/evidence/SERVER_PREFLIGHT.json>) · [Macro receipt](<../../integration/evidence/SOURCE_PINNED_ASYN_CHECK.json>)

[Traditional EPICS software installation, pinned source build and first IOC](<future-installation_EN.md>)

### Start with read-only identity and one complete reply

Use the controller front panel to record head identity, unit, status and firmware while outputs/relay actions remain disabled. Select only its documented protocol. For a TPG-style mnemonic interface, the command/ACK-or NAK/ENQ/reply sequence matters; sending PR 1 then reading an unqualified float is not a complete implementation. For the nominated VACOM ATMIGRAF source, the exchange is binary framed and different again.

Capture one normal raw reply and one documented status-error case using an isolated emulator before the real controller. Validate framing, channel, checksum where defined, pressure/unit/status and bounded timeout. Each physical connection has one owner; a terminal program and IOC must not interleave queries. Do not issue degas, reset, tare/offset or gauge activation commands as an identity test.

[VACOM source-specific guide](<server-mrtof_pressure_EN.md>)

### Editable cable and pin worksheet

Use the actual connector mating-face drawing, not cable colour alone. A plug viewed from the wire side may mirror the device view. Record both cable ends and continuity before applying power. The UNVERIFIED fields below are intentional; no source-family pin is approved for an unidentified owned device.

| Function | From connector/pin | To connector/pin | Signal/supply | Evidence/reviewer |
|---|---|---|---|---|
| Gauge head cable | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Controller supply | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Analog pressure | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Analog common | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Shield | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| RS232 TX/RX/reference | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| RS485 pair/reference | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| USB | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Ethernet | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Setpoint relay | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |

[Download the editable CSV](<../../integration/worksheets/device-gauges.csv>).

### Commission with independent reference points

For an analog interface, disconnect process controls and use known voltage/current fixtures first. For a physical gauge, compare against a suitable traceable reference under the approved mechanical procedure. Record gas, pressure/temperature conditions, reference uncertainty and tolerance; a successful atmosphere point alone does not validate high vacuum performance.

Test head missing, invalid status, under/overrange, unit change, truncated/wrong channel reply, frozen timestamp, cable loss and controller reboot. A gauge may report a number while its head is OFF or warming up; status and validity must be checked together. STOP for this read-only adapter stops requests/recording as defined, not necessarily deactivates a physical gauge or pump; those actions need separate documented commands.

### Measured acceptance and rollback

The rows below are the physical acceptance sheet for the selected gauge/controller. Define numerical tolerances and a maximum stop deadline from the exact equipment before the run. A software ACK or register echo cannot fill the independent-measurement column.

| Case | Required evidence | Current physical status |
|---|---|---|
| Identity | Model/suffix, serial, firmware, photo, manual revision, approved range | UNVERIFIED |
| Wiring | Both connector views, pins, polarity, continuity, supply, isolation, driver/load | UNVERIFIED |
| Initial state | Inactive output; actual feedback checked before explicit enable | NOT RUN |
| Read-only | Identity/status plus known reference; units and quality checked | NOT RUN |
| Normal request | Only one approved low energy request; independent feedback compared | NOT RUN |
| Fault | Invalid/stale/disconnect/partial reply/late acknowledgement; new dependent requests inhibited | NOT RUN |
| STOP | Bounded cancel/stop confirmed independently; unconfirmed stop reported | NOT RUN |
| Restart | No automatic enable or output replay; file reopening read-only | NOT RUN |
| Evidence | Raw data, commands, quality/timestamps, source/configuration hashes, operator, date, tolerance | NOT RUN |

Do not erase a failed trial or relabel a model test as measured hardware. Preserve the previous working profile, correct only the affected working copy, rerun the affected cases and add a new dated receipt.

### Whole-system concept drawing

These editable concept diagrams show interface roles. They are not pinout, supply, pressure or safety approval; the exact owned-device worksheet governs physical wiring.

![Concept only - physical connections unverified](<../../integration/diagrams/system-overview.svg>)

### Save, reopen and hand off

Record the actual saved result folder, source/configuration versions, requests, acknowledgements, measured feedback, units, quality and source UTC. In Studio, Save/Open/Reopen controls may be below the plots: scroll the main content when necessary. Reopening an existing run is read-only and must not write hardware or replay outputs. Keep the original and failed receipts together with a new dated acceptance sheet.

### Source and update record

Manual ID: `device-gauges`. [System catalogue](<../../integration/SYSTEM_MANUAL_CATALOGUE.json>) · [Product verification](<../../integration/SYSTEM_PRODUCTS.json>)

Source hashes bind the current model/UI/configuration, check receipts and diagrams. Conceptual diagrams, source inspection, simulation, native softIOC and physical measurements have separate status. The previous 14 integration guides remain unchanged.

## 75. Mass flow from gas specification to measured control {#manual-device-mass-flow}

Manual edition 2026-10-25.1. Begin with the available simulator exercise. Exact owned hardware and physical acceptance remain unverified.

### What is being controlled

A mass flow controller contains a sensor and control valve. Its setpoint, reported flow, valve drive, upstream/downstream pressure and an independent flow reference are different quantities. A mass flow meter measures but may not actuate. An MFC control valve is not automatically a leak-tight isolation or emergency shutoff valve.

### First working exercise: exact controls

This is a real available software exercise through localhost Channel Access. It is not a physical WAGO/iseg/valve/gauge/MFC driver. Start with it so that the request→ACK→trend→saved result workflow is understood before wiring.

1. Open `Start_Lab_Controls.command` in the release folder. Opening the window does not start the IOC.

2. Select **Vacuum and gas** and **V3 · Admit gas**.

3. Click **Start simulation / 开始模拟**, wait for connected fresh GOOD data, then **Enable outputs / 启用输出**.

4. Click **Apply preset / 应用预设**. Settings are: pump ON, valve OPEN, flow 2 sccm, leak 0.

5. Pressure approaches 0.002001 mbar; close Gas valve with Apply controls to recover.

6. Click **Save my run / 保存本次**, then **Open my result / 打开结果**. Copy the actual displayed output path into your notebook.

7. Finish with **STOP outputs / 停止输出 → Stop simulation / 结束模拟**. Use **Reopen saved run / 重开记录** to inspect saved data without replay.

Fault practice: select **Freeze sample / 冻结采样 → Apply fault / 应用故障** and observe STALE. Select **Normal / 正常 → Apply fault**, wait for fresh data and explicitly enable outputs again. A reconnect is never an automatic enable. Save the fault run separately and compare quality/timestamps, not just numbers.

### What the current simulator does and does not measure

VACUUM FLOW:CMD and FLOW:ACK represent a synthetic request/acknowledgement. FLOW:ACK is not an independently measured MFC flow. PRESSURE:RB follows the authored chamber model and does not prove a real gas line, calibration, leak rate or pumping speed. A future physical MFC adapter needs separate measured FLOW, gas, reference conditions, device status and quality.

### Representative official products and documents

Checked 25 October 2026 for the stated limited scope. These are comparison/quotation candidates, not known owned models or guaranteed replacements. Finland/China quotes must identify full article number, accessories, protocol/software entitlement, lead time, local support and commercial terms; budget and quantities remain unknown.

| Candidate | Verified scope | Official links |
|---|---|---|
| Alicat Scientific MC series laminar differential-pressure mass flow controller | Measures mass/volumetric flow, pressure and temperature. Exact range, valve, connector and communication options must be chosen. Manual Rev 0 dated 2020-02-05 describes analog/serial ownership and representative 8 pin MiniDIN. | [product](https://www.alicat.com/products/gas-flow/mass-flow-controller/laminar-dp-mass-flow-controllers/) · [manual/reference](https://documents.alicat.com/manuals/DOC-MANUAL-MC.pdf) |

[WAGO/iseg/MPOD supplier shortlist and quotation worksheet](<purchasing_EN.md>)

### Mass, actual volume and standard volume

Record exactly what sccm/slpm means for the selected unit: standard reference temperature and absolute pressure must accompany the value. Standardized volume flow is related to mass flow by the gas density at those reference conditions. It is different from actual ccm at the current line pressure/temperature. Select the correct gas/calibration or mixture; do not reuse anair calibration blindly for helium.

Ideal-gas teaching relation, with temperatures in kelvin and pressures absolute: Qref=Qactual*(Pactual/Pref)*(Tref/Tactual). A more general relation includes Zref/Zactual for compressibility. If actual flow is 100 ccm at twice the reference pressure and the same temperature, the ideal reference flow is 200 sccm. This is a worked physics example, not a calibration procedure or a claim that every MFC uses this simplified model.

For an analog teaching fixture with full scale 20 sccm, 2 sccm is 10%full scale. It corresponds to 0.5 V for an exact 0..5 V mapping, 1 V for 0..10 V, or 5.6 mA for 4..20 mA. These mappings are conditional; choose the device's ordered signal and configured full scale, then prove it with independent measurement.

### Design the gas path before energizing a valve

Identify the gas/material compatibility, cleanliness/filter, full scale/range, allowed inlet/outlet absolute pressures, required differential pressure/headroom, fittings/seals, flow direction, calibration, shutoff leakage and maximum pressure rating. A supply regulator, manual isolation, independent shutoff and safe exhaust/process connection are separate components. Do not assume an MFC can regulate correctly into any vacuum or backpressure.

Start with no flowing process gas and a zero request, according to the approved device procedure. Mechanical assembly, pressure/leak tests and gas release routes must be settled before flow control trials. Choose an approved inert teaching medium and test conditions with the operator; this guide specifies no cylinder pressure or regulator setting for unidentified equipment.

```text
approved gas/source -> regulator/filter -> manual isolation -> MFC(direction)
                                                           |
                            independent flow reference <- process/exhaust
                 separately engineered shutoff + status/feedback as required
```

### Select exactly one setpoint owner

Choose the ordered interface: analog voltage/current, RS232, RS485 ASCII, Modbus RTU or an exact Ethernet option. An RS485 connector does not imply Modbus, and an ASCII unit letter is not the Modbus unit ID. Record physical level, cable, baud/parity/framing, address, terminator and field mapping before writing requests.

The representative Alicat documentation distinguishes analog and serial/front panel setpoints. An operator changing the front panel may override a serial value when that source is selected. Decide and record ownership rather than running two control programs. A zero software request, loss-of-communication action, power-up setpoint and independent shutoff are separate settings; inspect each on the actual firmware. Default idle behavior may retain a request, so do not assume cable loss stops flow.

### Connector example, still a draft for owned equipment

Only for the representative MC manual Rev 0(2020-02-05), the standard 8 pin MiniDIN table below is a source transcription. It is not approval for an actual controller: other connector/options/revisions differ. Match the calibration label, exact pinout document and mating-face view; verify continuity. Colours are intentionally not assigned.

| Reference pin | Reference function | Owned device status |
|---|---|---|
| 3 | RS232 RX / RS485 option as specified | UNVERIFIED |
| 4 | Analog setpoint | UNVERIFIED |
| 5 | RS232 TX / RS485 option as specified | UNVERIFIED |
| 6 | Primary voltage monitor option | UNVERIFIED |
| 7 | Power supply input per exact rating | UNVERIFIED |
| 8 | Common for specified power/signals | UNVERIFIED |
| 1/2 | Option/reserved function, not a guessed power feed | UNVERIFIED |

Use the supplied compatible cable where possible. RS232 is not TTL and must not be attached directly to Pi GPIO. A 4..20 mA source output must not be wired as a loop-powered transmitter without the required compatible input/isolation. Never infer supply rating from the presence of a barrel connector.

### IP addressing and communication layers

The addresses below are a fictional isolated teaching bench, not this owner's network. Use a separate Ethernet adapter/switch and leave the office/laboratory control LAN disconnected during this exercise. Do not apply these addresses to an existing laboratory. Assign real addresses only after the device identities and an unused local subnet are verified.

| Role | Example only | Mask |
|---|---|---|
| Host / 主机 | 192.168.50.10 | 255.255.255.0 |
| WAGO example / 示例 | 192.168.50.20 | 255.255.255.0 |
| iseg controller example / 示例 | 192.168.50.30 | 255.255.255.0 |
| Gauge bridge example / 规管桥示例 | 192.168.50.40 | 255.255.255.0 |
| Ethernet MFC option / 选装MFC | 192.168.50.50 | 255.255.255.0 |

In this isolated example leave gateway/DNS blank; a serial-only device has no IP address. USB and CAN also do not acquire an IP merely because the computer has Ethernet. Use the selected device's supported address tool or web configuration after identifying it. Record MAC, model, firmware, IP, mask and ownership; a link LED or ping reply proves neither the instrument protocol nor correct channels.

| Protocol/service | Port | Meaning |
|---|---|---|
| Modbus TCP | 502/TCP | IOC to verified WAGO/process device |
| Channel Access default | 5064 TCP/UDP;5065 beacons/repeater | Client to IOC, not direct Modbus |
| Kit simulator | 6064/6065 loopback | Current first-lesson config |
| LAB/Studio simulator | 6074/6075 loopback | Current lab_sim.json |
| Native ZERO1 | 6264/6265 loopback | Bounded authored check; owned children stop |
| SNMP default | 161/UDP | Only when selected controller supports SNMP |
| Serial bridge TCP | Configured, not universal | Old source 4001 is not a new default |

### Install software and verify the boundary

The following commands run authored software checks and source processing only. They do not execute the imported server startup scripts and do not contact hardware. Run them from the current release, preserving the earlier receipts.

```sh
cd /Volumes/PSSD/codex/epics/releases/2026-10-25.1
../../runtime/py312/bin/python -B -m epics_lab doctor
../../runtime/py312/bin/python -B integration/tools/validate_zero1.py
../../runtime/py312/bin/python -B integration/tools/preflight_servers.py
```

Expected evidence: native ZERO1 PASS covers disabled startup, explicit enable, calculated echo, native ao limit, STOP, restart without replay, CSV reopen and owned-process cleanup. The 12 profile preflight passes disconnected contracts and explicitly rejects physical I/O. The 22/22 pinned-asyn macro result is database macro expansion only. None of these is a physical-device pass.

[ZERO1 receipt](<../../integration/evidence/ZERO1_IOC_CHECK.json>) · [12 profile receipt](<../../integration/evidence/SERVER_PREFLIGHT.json>) · [Macro receipt](<../../integration/evidence/SOURCE_PINNED_ASYN_CHECK.json>)

[Traditional EPICS software installation, pinned source build and first IOC](<future-installation_EN.md>)

### Editable cable and pin worksheet

Use the actual connector mating-face drawing, not cable colour alone. A plug viewed from the wire side may mirror the device view. Record both cable ends and continuity before applying power. The UNVERIFIED fields below are intentional; no source-family pin is approved for an unidentified owned device.

| Function | From connector/pin | To connector/pin | Signal/supply | Evidence/reviewer |
|---|---|---|---|---|
| Supply positive | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Supply common | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Analog setpoint | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Analog monitor | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Serial RX | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Serial TX | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| RS485 pair | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Shield | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Shutoff request | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Shutoff feedback | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Gas inlet | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Gas outlet | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |

[Download the editable CSV](<../../integration/worksheets/device-mass-flow.csv>).

### Read-only and low-flow commissioning

Read identity, firmware, selected gas, reference conditions, full scale, units, communication mode, active setpoint source, pressure/temperature and device faults before any flow request. Use the vendor's documented query sequence; a read-only adapter must not silently tare, change gas, enable the valve or alter limits at startup.

Test a fake frame/analog fixture first: zero, low and midscale, wrong unit/gas, invalid status, truncated/delayed reply, stale measurement and disconnect. Define the future PV contract with requested setpoint, device ACK, measured flow, reference conditions, quality and timestamp. Preserve the original units in the run.

With physical gas approved, compare low flow against an independent reference, then approved midrange. Record inlet/outlet pressure and control headroom, settling window, uncertainty and tolerance. Validate zero-request leak/shutoff behavior separately; if shutoff is required, measure its independent valve/contact/flow evidence.

STOP must request the selected safe action and report unconfirmed state if communication is lost. The independent shutoff path remains responsible where required. Reconnect/restart must not restore flow; operator reset plus a fresh explicit request is needed.

### Measured acceptance and rollback

The rows below are the physical acceptance sheet for the selected MFC/gas path. Define numerical tolerances and a maximum stop deadline from the exact equipment before the run. A software ACK or register echo cannot fill the independent-measurement column.

| Case | Required evidence | Current physical status |
|---|---|---|
| Identity | Model/suffix, serial, firmware, photo, manual revision, approved range | UNVERIFIED |
| Wiring | Both connector views, pins, polarity, continuity, supply, isolation, driver/load | UNVERIFIED |
| Initial state | Inactive output; actual feedback checked before explicit enable | NOT RUN |
| Read-only | Identity/status plus known reference; units and quality checked | NOT RUN |
| Normal request | Only one approved low energy request; independent feedback compared | NOT RUN |
| Fault | Invalid/stale/disconnect/partial reply/late acknowledgement; new dependent requests inhibited | NOT RUN |
| STOP | Bounded cancel/stop confirmed independently; unconfirmed stop reported | NOT RUN |
| Restart | No automatic enable or output replay; file reopening read-only | NOT RUN |
| Evidence | Raw data, commands, quality/timestamps, source/configuration hashes, operator, date, tolerance | NOT RUN |

Do not erase a failed trial or relabel a model test as measured hardware. Preserve the previous working profile, correct only the affected working copy, rerun the affected cases and add a new dated receipt.

### Whole-system concept drawing

These editable concept diagrams show interface roles. They are not pinout, supply, pressure or safety approval; the exact owned-device worksheet governs physical wiring.

![Concept only - physical connections unverified](<../../integration/diagrams/gas-line.svg>)

### Save, reopen and hand off

Record the actual saved result folder, source/configuration versions, requests, acknowledgements, measured feedback, units, quality and source UTC. In Studio, Save/Open/Reopen controls may be below the plots: scroll the main content when necessary. Reopening an existing run is read-only and must not write hardware or replay outputs. Keep the original and failed receipts together with a new dated acceptance sheet.

### Source and update record

Manual ID: `device-mass-flow`. [System catalogue](<../../integration/SYSTEM_MANUAL_CATALOGUE.json>) · [Product verification](<../../integration/SYSTEM_PRODUCTS.json>)

Source hashes bind the current model/UI/configuration, check receipts and diagrams. Conceptual diagrams, source inspection, simulation, native softIOC and physical measurements have separate status. The previous 14 integration guides remain unchanged.

## Source and update record

Manual ID: `all`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `Start_Lab_Controls.command`
- `Start_Lab_Studio.command`
- `docs/REPRODUCTION_EN.md`
- `docs/REPRODUCTION_ZH.md`
- `docs/UPDATE_EN.md`
- `docs/UPDATE_ZH.md`
- `docs/content/FIRST_STEPS_EN.md`
- `docs/content/FIRST_STEPS_ZH.md`
- `docs/content/HANDBOOK_EN.md`
- `docs/content/HANDBOOK_ZH.md`
- `docs/content/STUDIO_SETUP_EN.md`
- `docs/content/STUDIO_SETUP_ZH.md`
- `docs/principles.json`
- `epics_lab/adapters.py`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/lab_ioc.py`
- `epics_lab/lab_models.py`
- `epics_lab/lab_ui.py`
- `epics_lab/model.py`
- `epics_lab/projects.py`
- `epics_lab/recipes.py`
- `epics_lab/studio.py`
- `examples/first_lesson.json`
- `examples/lab_sim.json`
- `integration/OFFICIAL_PRODUCTS.json`
- `integration/PYTHON_PV_SCHEMA.json`
- `integration/SERVER_OWNERSHIP_CONFLICTS.json`
- `integration/SERVER_REUSE_PROVENANCE.json`
- `integration/SERVER_SOURCE_INVENTORY.json`
- `integration/SOFTWARE_LOCK.json`
- `integration/SOURCE_REPAIRS.json`
- `integration/SYSTEM_PRODUCTS.json`
- `integration/diagrams/gas-line.svg`
- `integration/diagrams/iseg-paths.svg`
- `integration/diagrams/system-overview.svg`
- `integration/diagrams/wago-bench.svg`
- `integration/evidence/SERVER_PREFLIGHT.json`
- `integration/evidence/SOURCE_MACRO_CHECK.json`
- `integration/evidence/SOURCE_MACRO_RECOVERY_CHECK.json`
- `integration/evidence/SOURCE_PINNED_ASYN_CHECK.json`
- `integration/evidence/ZERO1_IOC_CHECK.json`
- `integration/profiles/mrtof_pressure.json`
- `integration/profiles/spigrf.json`
- `integration/profiles/teslameter.json`
- `integration/profiles/traprf.json`
- `integration/profiles/wago_collinear.json`
- `integration/profiles/wago_collinear_hammer.json`
- `integration/profiles/wago_cooler.json`
- `integration/profiles/wago_frontend.json`
- `integration/profiles/wago_igisol_gas_recycling.json`
- `integration/profiles/wago_mrtof.json`
- `integration/profiles/wago_trap.json`
- `integration/profiles/wago_vertical.json`
- `integration/reference/BOM_REQUIREMENTS.json`
- `integration/reference/CONNECTION_REQUIREMENTS.json`
- `integration/reference/IGISOL_REFERENCE_AUDIT.json`
- `integration/tools/build_server_manuals.py`
- `integration/tools/build_system_manuals.py`
- `integration/tools/check_sources.py`
- `integration/tools/check_with_asyn_template.py`
- `integration/tools/preflight_servers.py`
- `integration/tools/validate_zero1.py`
- `integration/vendor/ASYN_PROVENANCE.json`
- `integration/worksheets/device-gauges.csv`
- `integration/worksheets/device-iseg.csv`
- `integration/worksheets/device-mass-flow.csv`
- `integration/worksheets/device-valves.csv`
- `integration/worksheets/device-wago.csv`
- `integration/worksheets/system-build.csv`
- `manuals/overrides/developer_EN.md`
- `manuals/overrides/developer_ZH.md`
- `manuals/overrides/installation_EN.md`
- `manuals/overrides/installation_ZH.md`
- `manuals/source/commissioning_EN.md`
- `manuals/source/commissioning_ZH.md`
- `manuals/source/developer_EN.md`
- `manuals/source/developer_ZH.md`
- `manuals/source/device-gauges_EN.md`
- `manuals/source/device-gauges_ZH.md`
- `manuals/source/device-iseg_EN.md`
- `manuals/source/device-iseg_ZH.md`
- `manuals/source/device-mass-flow_EN.md`
- `manuals/source/device-mass-flow_ZH.md`
- `manuals/source/device-valves_EN.md`
- `manuals/source/device-valves_ZH.md`
- `manuals/source/device-wago_EN.md`
- `manuals/source/device-wago_ZH.md`
- `manuals/source/fundamentals_EN.md`
- `manuals/source/fundamentals_ZH.md`
- `manuals/source/future-installation_EN.md`
- `manuals/source/future-installation_ZH.md`
- `manuals/source/installation_EN.md`
- `manuals/source/installation_ZH.md`
- `manuals/source/kit-10_EN.md`
- `manuals/source/kit-10_ZH.md`
- `manuals/source/kit-11_EN.md`
- `manuals/source/kit-11_ZH.md`
- `manuals/source/kit-12_EN.md`
- `manuals/source/kit-12_ZH.md`
- `manuals/source/kit-13_EN.md`
- `manuals/source/kit-13_ZH.md`
- `manuals/source/kit-14_EN.md`
- `manuals/source/kit-14_ZH.md`
- `manuals/source/kit-15_EN.md`
- `manuals/source/kit-15_ZH.md`
- `manuals/source/kit-16_EN.md`
- `manuals/source/kit-16_ZH.md`
- `manuals/source/kit-17_EN.md`
- `manuals/source/kit-17_ZH.md`
- `manuals/source/kit-18_EN.md`
- `manuals/source/kit-18_ZH.md`
- `manuals/source/kit-19_EN.md`
- `manuals/source/kit-19_ZH.md`
- `manuals/source/kit-1_EN.md`
- `manuals/source/kit-1_ZH.md`
- `manuals/source/kit-20_EN.md`
- `manuals/source/kit-20_ZH.md`
- `manuals/source/kit-21_EN.md`
- `manuals/source/kit-21_ZH.md`
- `manuals/source/kit-22_EN.md`
- `manuals/source/kit-22_ZH.md`
- `manuals/source/kit-23_EN.md`
- `manuals/source/kit-23_ZH.md`
- `manuals/source/kit-24_EN.md`
- `manuals/source/kit-24_ZH.md`
- `manuals/source/kit-25_EN.md`
- `manuals/source/kit-25_ZH.md`
- `manuals/source/kit-26_EN.md`
- `manuals/source/kit-26_ZH.md`
- `manuals/source/kit-27_EN.md`
- `manuals/source/kit-27_ZH.md`
- `manuals/source/kit-28_EN.md`
- `manuals/source/kit-28_ZH.md`
- `manuals/source/kit-29_EN.md`
- `manuals/source/kit-29_ZH.md`
- `manuals/source/kit-2_EN.md`
- `manuals/source/kit-2_ZH.md`
- `manuals/source/kit-30_EN.md`
- `manuals/source/kit-30_ZH.md`
- `manuals/source/kit-31_EN.md`
- `manuals/source/kit-31_ZH.md`
- `manuals/source/kit-32_EN.md`
- `manuals/source/kit-32_ZH.md`
- `manuals/source/kit-33_EN.md`
- `manuals/source/kit-33_ZH.md`
- `manuals/source/kit-34_EN.md`
- `manuals/source/kit-34_ZH.md`
- `manuals/source/kit-35_EN.md`
- `manuals/source/kit-35_ZH.md`
- `manuals/source/kit-36_EN.md`
- `manuals/source/kit-36_ZH.md`
- `manuals/source/kit-37_EN.md`
- `manuals/source/kit-37_ZH.md`
- `manuals/source/kit-38_EN.md`
- `manuals/source/kit-38_ZH.md`
- `manuals/source/kit-39_EN.md`
- `manuals/source/kit-39_ZH.md`
- `manuals/source/kit-40_EN.md`
- `manuals/source/kit-40_ZH.md`
- `manuals/source/kit-41_EN.md`
- `manuals/source/kit-41_ZH.md`
- `manuals/source/kit-4_EN.md`
- `manuals/source/kit-4_ZH.md`
- `manuals/source/kit-5_EN.md`
- `manuals/source/kit-5_ZH.md`
- `manuals/source/kit-6_EN.md`
- `manuals/source/kit-6_ZH.md`
- `manuals/source/kit-7_EN.md`
- `manuals/source/kit-7_ZH.md`
- `manuals/source/kit-8_EN.md`
- `manuals/source/kit-8_ZH.md`
- `manuals/source/kit-9-1_EN.md`
- `manuals/source/kit-9-1_ZH.md`
- `manuals/source/kit-9-2_EN.md`
- `manuals/source/kit-9-2_ZH.md`
- `manuals/source/lab-supply_EN.md`
- `manuals/source/lab-supply_ZH.md`
- `manuals/source/lab-thermal_EN.md`
- `manuals/source/lab-thermal_ZH.md`
- `manuals/source/lab-vacuum_EN.md`
- `manuals/source/lab-vacuum_ZH.md`
- `manuals/source/operation-recording_EN.md`
- `manuals/source/operation-recording_ZH.md`
- `manuals/source/project-supply_sweep_EN.md`
- `manuals/source/project-supply_sweep_ZH.md`
- `manuals/source/project-thermal_response_EN.md`
- `manuals/source/project-thermal_response_ZH.md`
- `manuals/source/project-vacuum_cycle_EN.md`
- `manuals/source/project-vacuum_cycle_ZH.md`
- `manuals/source/purchasing_EN.md`
- `manuals/source/purchasing_ZH.md`
- `manuals/source/reference_EN.md`
- `manuals/source/reference_ZH.md`
- `manuals/source/server-mrtof_pressure_EN.md`
- `manuals/source/server-mrtof_pressure_ZH.md`
- `manuals/source/server-spigrf_EN.md`
- `manuals/source/server-spigrf_ZH.md`
- `manuals/source/server-teslameter_EN.md`
- `manuals/source/server-teslameter_ZH.md`
- `manuals/source/server-traprf_EN.md`
- `manuals/source/server-traprf_ZH.md`
- `manuals/source/server-wago_collinear_EN.md`
- `manuals/source/server-wago_collinear_ZH.md`
- `manuals/source/server-wago_collinear_hammer_EN.md`
- `manuals/source/server-wago_collinear_hammer_ZH.md`
- `manuals/source/server-wago_cooler_EN.md`
- `manuals/source/server-wago_cooler_ZH.md`
- `manuals/source/server-wago_frontend_EN.md`
- `manuals/source/server-wago_frontend_ZH.md`
- `manuals/source/server-wago_igisol_gas_recycling_EN.md`
- `manuals/source/server-wago_igisol_gas_recycling_ZH.md`
- `manuals/source/server-wago_mrtof_EN.md`
- `manuals/source/server-wago_mrtof_ZH.md`
- `manuals/source/server-wago_trap_EN.md`
- `manuals/source/server-wago_trap_ZH.md`
- `manuals/source/server-wago_vertical_EN.md`
- `manuals/source/server-wago_vertical_ZH.md`
- `manuals/source/start-here_EN.md`
- `manuals/source/start-here_ZH.md`
- `manuals/source/system-build_EN.md`
- `manuals/source/system-build_ZH.md`
- `manuals/source/troubleshooting_EN.md`
- `manuals/source/troubleshooting_ZH.md`
- `tools/build_docs.py`
- `tools/build_more_examples.py`
- `tools/build_studio_manuals.py`
- `tools/manual_content.py`
- `tools/merge_manual_catalogues.py`
