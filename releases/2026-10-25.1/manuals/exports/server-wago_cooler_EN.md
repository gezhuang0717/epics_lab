# RFQ cooler/platform I/O, supplies, pressure and current conversion

Manual edition 2026-10-25.1. This edition is a source-audited future-integration guide. Actual isolated tests, exported-page review and physical commissioning are independent evidence classes.

## What this integration does

Map RFQ cooler/platform analog supplies, gasline pressure and current-monitor conversions without importing facility setpoints.

The target namespace is `TRAIN:SIM:LEGACY:WAGO_COOLER:`. This replacement namespace identifies future fixtures; it does not mean an IOC for this family is already implemented.

## Get one useful result first

Open the release simulator with `Start_Lab_Studio.command`, run the relevant supply/vacuum/thermal project and open the saved report. Then run the static/macro checks below. This provides a repeatable learning result while the physical adapter remains gated.

[Zero-to-one EPICS installation](<future-installation_EN.md>) · [Equipment and supplier guide](<purchasing_EN.md>)

## Source entry files and dependencies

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

## Complete local source list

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

## Device-specific interpretation and repairs

1. The current startup references several shared WAGO nodes, not just one cooler. Split transport ownership so another family cannot write the same output concurrently.

2. cooler.substitutions and cooler_25_06_25.substitutions are variants, not additive device lists. The short bo rows omit an unused SCAN macro; the inspected template does not reference it. They are accepted omissions, not confirmed defects.

3. Current, voltage and pressure conversions need separate transfer/calibration records. An AO-image readback near offset 512 is an output register echo, not an independent supply monitor.

4. Do not execute the post-iocInit adel/value file. Test disabled startup, low dummy setpoint, saturation/compliance indication, gas-pressure quality loss, stop and no restore/reconnect replay.

## What is ready, missing or recovered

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

## Equipment identity and connection drawing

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

## Observed Modbus maps, not approved maps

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

Manual ID: `server-wago_cooler`. Full inputs and SHA-256 are recorded in the integration manual catalogue. Rebuild after any source, dependency or evidence change.

[Integration catalogue](<../../integration/MANUAL_CATALOGUE.json>) · [Source audit](<../../integration/SERVER_SOURCE_INVENTORY.json>)
