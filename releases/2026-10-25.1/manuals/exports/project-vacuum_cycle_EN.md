# Vacuum cycle: pump, leak, gas and recovery

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

## Set up and start this project

Open **Start_Lab_Studio.command** in the release folder. Select this project's sidebar card and QUICK or FULL profile. Click **Start simulation**, wait for connected fresh SIM data, then **Enable outputs → Run experiment**. Do not change Manual controls during a guided sequence. Use the Installation manual if the environment is missing. The program never automatically selects hardware.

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

Manual ID: `project-vacuum_cycle`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `Start_Lab_Studio.command`
- `docs/content/STUDIO_SETUP_EN.md`
- `epics_lab/lab_models.py`
- `epics_lab/projects.py`
- `epics_lab/studio.py`
- `tools/build_studio_manuals.py`
- `tools/manual_content.py`
