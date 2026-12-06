# Code and learning update · 2026-10-23.3

This increment extends the existing desktop, models and run bundles. Original vendor notebooks, maintained laboratory applications and releases .1/.2 remain unchanged. It adds 41 metadata-driven kit scenarios and a separate three-family laboratory desktop; it does not implement real instrument drivers.

| File | Purpose and update rule |
|---|---|
| `epics_lab/recipes.py` | Named controls, allowed values, formulas, limitations and executable expectations for every kit case. Change this first when a kit lesson changes. |
| `epics_lab/workbench.py` | Named widgets and bounded example sequencing over the preserved Qt/CA desktop. Load only fills fields; Apply submits the recipe. STOP, selection changes and reopening cancel future recipe steps. |
| `epics_lab/lab_models.py` | Three deterministic plant models, 62-PV contract, nine preset goals, units and equations. Physical capability differences must remain explicit. |
| `epics_lab/lab_ioc.py`, `lab_client.py`, `lab_ui.py` | Separate actual localhost CA server, client and Qt desktop. One ownership lock is shared with the kit IOC. |
| `epics_lab/journal.py` | Bounded background command logging shared by both IOCs. A slow disk write does not run in the CA request/sampling loop. STOP remains available if logging fails. |
| `epics_lab/client.py` | Rejects frozen GOOD publication using the source timestamp, while preserving wire PV values. Expected INVALID/STALE records remain inspectable. |
| `epics_lab/recording.py` | Existing integrity-checked run format; new named result cards and ranges preserve pre-STOP observations. |
| `tools/build_more_examples.py` | Generates both languages from the same metadata and adds practice pointers to inherited reference pages. |
| `tools/compile_expansion_status.py` | Requires current passing native receipts, source hashes, bundle integrity and current document hashes; writes the source→PV→test→manual matrix. |

## Repairs and regression evidence

1. **Case 17 invalid thermistor sample:** the source is identified in `epics_lab/data/cases.json`. The synthetic model previously restored GOOD between samples without receiving a new valid conversion. It now retains the last sample's INVALID quality until a valid conversion; a frozen invalid sample can still age to STALE. `tests/test_sample_quality.py` covers both transitions; case 17's named example exercises an endpoint and recovery.
2. **Finite optical acquisition, case 38:** a late visit may find acquisition already stopped and the last sample STALE. The explicit example can restart only when connected, fault mode normal and acquisition paused. Its final STALE is expected historical data. Tests include repeating the example from this state. This grants no automatic restart or hardware enable.
3. **Publication stall during native case 24:** the earlier failed receipt is retained under `evidence/kit-workbench-20261023-021718/`. It showed accepted input 500 with an unchanged older source timestamp. Journaling was moved off the sampling loop, and the client now rejects frozen GOOD timestamps. A targeted rerun reached the correct 4 m clamp. This is software mitigation and regression evidence; the exact filesystem scheduling cause was not independently proven.
4. **Missing incoming snapshots:** an example's timeout is now checked even when no fresh snapshot arrives. It produces bounded failure evidence instead of waiting indefinitely.
5. **Qt lesson/family rebuilding:** retain each widget reference before detaching/deleting it. Earlier slot exceptions could leave the previous readback cards visible. Native validation captures Qt exceptions and verifies each selected case's complete readback-card set.
6. **Switching, STOP and read-only records:** selection generations reject old in-flight frames; a lesson change drops queued writes and requests output STOP. STOP uses a priority queue after the current bounded CA operation. Reopening replaces sample buffers, clears the previous example result and blocks saving the historical view as a new run. Source errors or frozen GOOD data block a new example and further steps.

`evidence/kit-workbench-final-unit.log` preserves the 91-test kit baseline bound into native receipts. `evidence/final-regressions.log` records the final expanded suite. `evidence/EXPANSION_STATUS.json` selects the current hash-bound kit/laboratory native receipts. Earlier interrupted and failed runs are retained rather than overwritten. Long thermal behavior is deterministic-model evidence; native CA checks preset delivery and short heating/disturbance response.

## Change, verify and rebuild

From the release directory, edit metadata/model code and its affected regression first. Run the full unit suite, then the affected native workflow with no other IOC from this release active. For the current increment the acceptance scripts are `validate_kit_workbench.py` and `validate_lab_controls.py`. Rebuild with:

```sh
../../runtime/py312/bin/python -B tools/build_docs.py --formats md,html
../../runtime/py312/bin/python -B tools/validate_docs.py
../../runtime/py312/bin/python -B tools/compile_expansion_status.py
```

Inspect screenshots and representative saved reports separately. The build receipt does not establish browser rendering, independent installation, fresh-user timing or physical acceptance. The new separate `STUDIO_SETUP_EN/ZH` manuals cover the three guided projects in Markdown, HTML, TeX, PDF and DOCX. Their build and final rendered-page reviews are under `evidence/studio-manuals/`; copied .1 all-case handbooks keep their original identity. No new portable ZIP is advertised.

Next device work requires an exact board/module identity and verified electrical profile. WAGO mapping, model-specific SCPI/CAN/SNMP, camera/motion/acquisition services and scanner/analysis adapters retain their separate work packages in the comprehensive plan. A generic supply model is not a validated driver for an owned supply.

## Guided Studio projects

`epics_lab/studio.py` extends the preserved LAB desktop with three complete experiments. `epics_lab/projects.py` implements fresh-source checks, acknowledged serialized phases, finite holds/deadlines, unique CA observations, STOP confirmation and derived CSV/SVG/HTML exports. QUICK and FULL use the same plant equations with different dwell times. `tools/validate_studio.py --project supply_sweep` (or `vacuum_cycle`, `thermal_response`) checks each actual native workflow separately. `Start_Lab_Studio.command` is the primary entry. Rebuild separate manuals with `tools/build_studio_manuals.py --render`, inspect the newly rendered pages, then rebuild the main site and status. Hardware commissioning remains unverified.
