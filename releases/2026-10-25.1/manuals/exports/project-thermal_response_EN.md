# Thermal step, cooling disturbance and recovery

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

## Set up and start this project

Open **Start_Lab_Studio.command** in the release folder. Select this project's sidebar card and QUICK or FULL profile. Click **Start simulation**, wait for connected fresh SIM data, then **Enable outputs → Run experiment**. Do not change Manual controls during a guided sequence. Use the Installation manual if the environment is missing. The program never automatically selects hardware.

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

A phase must satisfy both its wall-clock hold and the elapsed timestamps of observed source samples. Cached data cannot complete the source hold. In `project-points.csv`, `hold_s` records wall time and `source_hold_s` records source exposure; the corresponding JSON field is `source_hold_duration_s`. Nominal holds are minimum observation windows; acknowledgements, settling and communication add to the actual run duration.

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

The software connection diagrams above cannot authorize wiring or establish a safety, medical or high-voltage capability. Archive the physical acceptance record separately from simulator runs. The [41 kit practice guides](<../../site/more-examples_en.html>) remain available for further virtual lessons; use their source-case references only after checking exact physical identities.

## Source and update record

Manual ID: `project-thermal_response`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `Start_Lab_Studio.command`
- `docs/content/STUDIO_SETUP_EN.md`
- `epics_lab/lab_models.py`
- `epics_lab/projects.py`
- `epics_lab/studio.py`
- `tools/build_studio_manuals.py`
- `tools/manual_content.py`
