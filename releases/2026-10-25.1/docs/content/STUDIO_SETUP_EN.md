# EPICS Laboratory Studio Setup and Experiment Manual

Release 2026-10-23.3. Use this manual to set up the local simulator, run three complete experiments, inspect their numerical results, and reproduce the software and documents. Start with one saved vacuum experiment below. The program serves synthetic laboratory processes through actual localhost Channel Access. Physical equipment commissioning remains a separate, unverified task.

## Make your first saved experiment

1. On this Mac, keep PSSD connected. In Finder press Command Shift G and open the following directory. Double-click **Start_Lab_Studio.command** and keep its Terminal window open.

   ```text
   /Volumes/PSSD/codex/epics/releases/2026-10-23.3
   ```
2. In the Studio sidebar select the vacuum project. Choose **Quick preview** for the first run. Read its purpose and initial-state note. Quick preview shortens observation time; it uses the same plant equations and gains as Full experiment.
3. Click **Start simulation**. Wait for **SIM**, connected data, and fresh source values. Opening the program alone does not start the IOC.
4. Click **Enable outputs**, then **Run experiment**. Follow the current phase and plot: pump down, leak, leak recovery, admitted gas, gas recovery. Do not edit Manual controls during a guided run.
5. Wait for the experiment to reach its terminal state. Read any failed phase or stop acknowledgement before calling the run complete. The nominal holds exclude connection, acknowledgement, and settling time.
6. Click **Save experiment**, then **Open report**. Record the exact saved directory displayed by the program. In the report find project ID, profile, phase observations, plots, measured simulator samples, and final state. A save error is not a saved result.
7. Click **STOP all**, wait for disabled outputs and stop acknowledgement, then stop the simulation from the program. Open the saved report again. The report is a read-only record and sends no commands.

If data is already stale, a second instance owns the ports, or a phase reports a failure, use Troubleshooting below. Preserve the failure record. Try Full experiment only after you can find and reopen your first result.

## Files and software you need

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
| `docs/exports/STUDIO_SETUP_EN.*` | New English MD, HTML, TeX, PDF and Word editions |
| `evidence/studio-manuals/` | Document build logs, hashes and rendered-page review material |

The runtime lock contains caproto 1.2.0, NumPy 2.2.6, PySide6 Essentials 6.8.3 and shiboken6 6.8.3. It does not install a physical driver, WAGO register map, compiler, or document-rendering suite.

## Use the installed Mac environment

The existing owner runtime is inside this project. Start from the release directory:

```sh
cd '/Volumes/PSSD/codex/epics/releases/2026-10-23.3'
../../runtime/py312/bin/python --version
../../runtime/py312/bin/python -B -m epics_lab doctor
../../runtime/py312/bin/python -B -m epics_lab.studio
```

Look for Python 3.12 and the Studio window. The doctor command checks the installed software environment; the subsequent actual experiment establishes its own IOC/client and GUI evidence. Keep at least 4 GiB free on PSSD before dependencies, tests, copying or rendering:

```sh
df -h /Volumes/PSSD
```

The program deliberately starts with outputs disabled. After STOP, a fault, a family change or a fresh simulation, explicitly enable again when the program permits it. Do not start another laboratory IOC while Studio owns its ports.

## Set up a clean Python environment

These are setup instructions, separate from evidence that a clean installation has been tested. Use a complete release copy in a writable folder with space above the 4 GiB reserve. Use Python 3.12 of the correct architecture for your computer. If `python3.12` is absent, obtain Python through the official Python distribution or your approved local installation procedure before continuing.

1. Open Terminal in the chosen release folder. Confirm its contents before installing:

```sh
pwd
ls requirements.lock epics_lab/studio.py examples/lab_sim.json
python3.12 --version
```

2. If `.venv` already exists, inspect it before reusing it; keep another project's environment separate. Create this release's environment and install its lock file:

```sh
python3.12 -m venv .venv
.venv/bin/python -m pip install --no-cache-dir -r requirements.lock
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

The application is first verified on this Mac. Clean installation, Windows, Linux and Raspberry Pi acceptance each need their own recorded run. Document exports use an additional authoring toolchain described later; they are not prerequisites for running Studio.

## Understand the Studio controls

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

## Follow the software connection

![Studio software connection diagram](../diagrams/studio-software_en.png){width=5.8in}

Studio owns one client/IOC session. A bounded command queue serializes requests and gives STOP priority. The IOC serves `TRAIN:SIM:LAB:` namespaces on `127.0.0.1`, using CA server port 6074 and repeater port 6075. The independent kit workbench uses 6064/6065. Start only one owner per port pair. These are local software endpoints, not addresses of physical equipment.

Requested values, simulated driver acknowledgements, and calculated plant readbacks have different meanings. For example, supply `VOLTAGE:ACK` can acknowledge a 10 V request while current limiting keeps `VOLTAGE:RB` near 4 V. Quality and source timestamps accompany those values. A connected client alone does not make an old sample fresh.

![Experiment phase flow](../diagrams/studio-flow_en.png){width=5.8in}

The editable originals are `docs/diagrams/studio-software_en.svg` and `studio-flow_en.svg`. They describe software ownership and experiment flow. They are not physical wiring drawings.

<!-- PROJECTS BEGIN -->

## Vacuum cycle  pump  leak  gas and recovery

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


## Voltage and current sweep with measured plateaus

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


## Thermal step  cooling disturbance and recovery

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


<!-- PROJECTS END -->

## Save and interpret the complete result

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

## Troubleshoot one failure at a time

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

## Reproduce and change the program

Keep edits inside a later named release copy. Read this release's README, handoff, output index, project definitions, and validation records first. Change a project phase in `projects.py`, a numerical process in `lab_models.py`, or the Studio interface in `studio.py` according to the behavior you intend to change. Keep case-specific kit recipes and the earlier first lesson intact.

Use the project runtime for software tests:

```sh
../../runtime/py312/bin/python -B -m unittest discover -s tests -v
```

Model tests, offline Qt/fake-client tests, actual localhost CA checks, visible GUI workflows, fresh-user timing and physical acceptance are separate evidence classes. Re-run affected checks after changing source, then repeat the complete saved experiment and read-only reopen. Preserve failure receipts, source hashes, exact commands, outputs and limitations. Update the release README, output index and handoff.

To rebuild only these new manual editions on the configured owner machine:

```sh
../../runtime/py312/bin/python -B tools/build_studio_manuals.py
../../runtime/py312/bin/python -B tools/build_studio_manuals.py --render --dpi 96
```

The builder uses the configured Codex document Python/Node dependencies, installed Pandoc and XeLaTeX, existing macOS fonts and the preserved project renderer. It does not install those authoring dependencies or start an IOC. Rendered PNGs and build logs stay under `evidence/studio-manuals/`. `BUILD.json` binds the manual bytes to source hashes; an explicit visual review of the latest PDF and Word page images is required before claiming layout acceptance. The new exports do not replace the earlier handbook editions.

## Prepare a separately verified physical experiment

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

The software connection diagrams above cannot authorize wiring or establish a safety, medical or high-voltage capability. Archive the physical acceptance record separately from simulator runs. The [41 kit practice guides](../../site/more-examples_en.html) remain available for further virtual lessons; use their source-case references only after checking exact physical identities.
