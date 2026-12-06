# Voltage and current sweep with measured plateaus

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

## Set up and start this project

Open **Start_Lab_Studio.command** in the release folder. Select this project's sidebar card and QUICK or FULL profile. Click **Start simulation**, wait for connected fresh SIM data, then **Enable outputs → Run experiment**. Do not change Manual controls during a guided sequence. Use the Installation manual if the environment is missing. The program never automatically selects hardware.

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

Manual ID: `project-supply_sweep`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `Start_Lab_Studio.command`
- `docs/content/STUDIO_SETUP_EN.md`
- `epics_lab/lab_models.py`
- `epics_lab/projects.py`
- `epics_lab/studio.py`
- `tools/build_studio_manuals.py`
- `tools/manual_content.py`
