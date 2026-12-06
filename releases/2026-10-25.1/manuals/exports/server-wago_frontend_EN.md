# Frontend/SPIG/cave/switchyard vacuum, supplies and interlock logic

Manual edition 2026-10-25.1. This edition is a source-audited future-integration guide. Actual isolated tests, exported-page review and physical commissioning are independent evidence classes.

## What this integration does

Consolidate frontend, switchyard, vacuum, valves and supply definitions into explicit process-I/O ownership groups.

The target namespace is `TRAIN:SIM:LEGACY:WAGO_FRONTEND:`. This replacement namespace identifies future fixtures; it does not mean an IOC for this family is already implemented.

## Get one useful result first

Open the release simulator with `Start_Lab_Studio.command`, run the relevant supply/vacuum/thermal project and open the saved report. Then run the static/macro checks below. This provides a repeatable learning result while the physical adapter remains gated.

[Zero-to-one EPICS installation](<future-installation_EN.md>) · [Equipment and supplier guide](<purchasing_EN.md>)

## Source entry files and dependencies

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

## Complete local source list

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

## Device-specific interpretation and repairs

1. This family contains many transport declarations and 219 source substitution rows including shared nodes. Decide one authoritative process map and one physical connection owner before merging with cooler/trap families.

2. The short bo rows in vacuum.substitutions omit an unused SCAN macro and are accepted. calc.db and ilck.db contain duplicate alarm fields that still require review. Inspect effective expanded fields and invalid-link behavior.

3. Analog pressure conversion, vacuum-dump valve interlock, radiation/safety status and actuator outputs have different evidence requirements. Keep safety functions in their separately reviewed hardware chain.

4. Test a read-only voltage fixture first, then one dummy valve request with two independent end-switch fixtures. Cover intermediate/contradictory positions, stale pressure, stop, restart and no saved-value replay.

## What is ready, missing or recovered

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

## Equipment identity and connection drawing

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

## Observed Modbus maps, not approved maps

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

## Zero-to-one build and offline check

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

## Physical commissioning acceptance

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

## Troubleshooting and completion boundary

Unknown IOC command: inspect the executable DBD/registrar/library versions; a template cannot create a missing driver. Missing template: use the source/dependency inventory and recovered candidate receipt. Wrong value: compare raw bytes/registers, status, scaling and independent reference before changing calibration. Repeated timeout: stop writes, inspect physical transport settings and stale state; do not repeat the last output automatically.

Completion of this guide means the family has a traceable integration specification and check path. It does not mean physical support is finished. Retain failed runs, previous working releases and the exact configuration.

## Source and update record

Manual ID: `server-wago_frontend`. Full inputs and SHA-256 are recorded in the integration manual catalogue. Rebuild after any source, dependency or evidence change.

[Integration catalogue](<../../integration/MANUAL_CATALOGUE.json>) · [Source audit](<../../integration/SERVER_SOURCE_INVENTORY.json>)
