# Controls, operation, recording and analysis

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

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

## 4 Experiment operation connections and principles

Use the generated lesson pages for all 41 source cases. Each contains the learning principle, source provenance, interface, source pin/address observations, physical verification questions, PV list, guided simulation exercises and separate acceptance records. The course groups digital/PWM, ADC, environmental/I²C, framed inputs, ranging, displays and motion without hiding individual cases.

Every physical wire table must include source terminal, destination terminal, pin numbering scheme, signal direction, voltage domain, wire label and verification evidence. Separate power from logic connections and show the driver stage explicitly where required. Do not join source notebook wiring profiles simply because the simulator can run all cases together. Repeated GPIO numbers and the MPU6050/DS1307 0x68 collision require a new allocation.

The optical teaching fields in case 38 are synthetic. Their heart-rate and oxygen validity flags remain false; they are not physiological measurements. Flame and gas teaching inputs are synthetic threshold exercises and do not establish protective functions. Motion position based on commanded steps stays labelled commanded, because real steps can be missed.

## 6 Recording scans and analysis workflows

A run bundle should identify its schema/release, configuration, source catalogue hash, command history, UTC times, quality, scalar samples, events and any raw-file references. Preserve integer identifiers when acquisition formats require them. A report must read the bundle without issuing device commands. Keep original acquisition formats when integrating existing scanners or studios.

For a simple teaching scan, choose one bounded request variable, state its limits, list the intended values and record acknowledgement plus quality at every point. Stop on invalid, stale or disconnected data according to the declared procedure. A synthetic curve demonstrates workflow only; it does not validate instrument calibration or a scientific inference.

Mulberry, PyMassScanner, TrapLab, Cloudberry and GSI studios retain their own interfaces and environments. Later integration uses documented adapters or versioned file bundles. A numerical model can publish bounded job status without becoming a physical controller. Use the local laboratory catalogue and work packages to choose the next specific adapter family.

A phase must satisfy both its wall-clock hold and the elapsed timestamps of observed source samples. Cached data cannot complete the source hold. In `project-points.csv`, `hold_s` records wall time and `source_hold_s` records source exposure; the corresponding JSON field is `source_hold_duration_s`. Nominal holds are minimum observation windows; acknowledgements, settling and communication add to the actual run duration.

On a laptop display, scroll the experiment body vertically to reach results and the saved path. Start, Enable, Run and STOP remain visible above the scroll area.

## Source and update record

Manual ID: `operation-recording`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `docs/content/HANDBOOK_EN.md`
- `docs/content/STUDIO_SETUP_EN.md`
- `tools/manual_content.py`
