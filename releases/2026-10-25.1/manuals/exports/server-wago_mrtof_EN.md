# WAGO MR-TOF I/O, Spellman analog control, temperature and relay selection

Manual edition 2026-10-25.1. This edition is a source-audited future-integration guide. Actual isolated tests, exported-page review and physical commissioning are independent evidence classes.

## What this integration does

Reuse MR-TOF WAGO I/O, Spellman analog scaling, temperature and relay-selection definitions as a future adapter specification.

The target namespace is `TRAIN:SIM:LEGACY:WAGO_MRTOF:`. This replacement namespace identifies future fixtures; it does not mean an IOC for this family is already implemented.

## Get one useful result first

Open the release simulator with `Start_Lab_Studio.command`, run the relevant supply/vacuum/thermal project and open the saved report. Then run the static/macro checks below. This provides a repeatable learning result while the physical adapter remains gated.

[Zero-to-one EPICS installation](<future-installation_EN.md>) · [Equipment and supplier guide](<purchasing_EN.md>)

## Source entry files and dependencies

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

## Complete local source list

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

## Device-specific interpretation and repairs

1. The folder includes a large local db template library, but some substitutions still refer to external global templates. A similarly named local file is a recovery candidate, not proof of original equivalence.

2. st_original.cmd is historical; choose st_wago_mrtof.cmd deliberately. Preserve calibration text as source evidence and transcribe only verified model/serial-specific coefficients into a new profile.

3. aoOffline, init-value and init-on/off templates express offline/initialisation behavior, not proof that loading them is harmless. Review every PINI, forward link and initial output before any actual IOC load.

4. Fixture tests must separate command voltage, AO-image echo, supply monitor and independent DMM. Add signedness/polarity, relay selection conflicts, temperature invalid/open-wire, STOP and restart-no-replay cases.

## What is ready, missing or recovered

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

## Equipment identity and connection drawing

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

## Observed Modbus maps, not approved maps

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

Manual ID: `server-wago_mrtof`. Full inputs and SHA-256 are recorded in the integration manual catalogue. Rebuild after any source, dependency or evidence change.

[Integration catalogue](<../../integration/MANUAL_CATALOGUE.json>) · [Source audit](<../../integration/SERVER_SOURCE_INVENTORY.json>)
