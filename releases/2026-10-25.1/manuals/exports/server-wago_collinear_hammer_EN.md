# Grounding hammer, door and HV request/interlock logic

Manual edition 2026-10-25.1. This edition is a source-audited future-integration guide. Actual isolated tests, exported-page review and physical commissioning are independent evidence classes.

## What this integration does

Study the grounding-hammer, door and HV request/permit logic using simulated switches only.

The target namespace is `TRAIN:SIM:LEGACY:WAGO_COLLINEAR_HAMMER:`. This replacement namespace identifies future fixtures; it does not mean an IOC for this family is already implemented.

## Get one useful result first

Open the release simulator with `Start_Lab_Studio.command`, run the relevant supply/vacuum/thermal project and open the saved report. Then run the static/macro checks below. This provides a repeatable learning result while the physical adapter remains gated.

[Zero-to-one EPICS installation](<future-installation_EN.md>) · [Equipment and supplier guide](<purchasing_EN.md>)

## Source entry files and dependencies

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

## Complete local source list

Paths are relative to the nominated epics-servers-main source. Full hashes are in the inventory; the prefixes below are convenient cross-checks. Source licences are unestablished, so this guide does not redistribute raw legacy source.

| File | SHA-256 prefix |
|---|---|
| wago_collinear_hammer/collinear_hammer.db | cf82d2d4e6f204c4 |
| wago_collinear_hammer/collinear_hammer.substitutions | 4293bbc1ed3a6187 |
| wago_collinear_hammer/st_wago_collinear_hammer.cmd | 90b96d6f89a5e281 |
| wago_collinear_hammer/wago_DO_control_with_interlocks.template | 7b7b99d7f9fd9591 |

## Device-specific interpretation and repairs

1. The source computes HV permit from door/hammer/emergency-state inputs, and separate hammer/door permits. A boolean truth table does not prove the physical safe state or sensor polarity.

2. Some outputs are pulsed with HIGH. HIGH causes timed return to zero; it is not switch debounce. Confirm whether the actuator expects a pulse, latched command or maintained supply.

3. Initial test must represent contradictory hammer-up/down switches, broken wire, emergency input, stale switch and disconnected node. Every unknown state inhibits a new request.

4. Keep all mechanical/HV outputs disconnected in the first fixture. STOP must cancel requests; restarting, restoring a snapshot or reconnecting never actuates the hammer or enables HV.

## What is ready, missing or recovered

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

## Equipment identity and connection drawing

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

## Observed Modbus maps, not approved maps

FC/start/length are literal source declarations. The start value is the driver address, not a display style 40001 reference. The length counts bits for bit functions and 16 bit words for register functions. Numeric datatype 0 must be resolved against the chosen modbus release. Polled AO-image echo is not independent physical feedback.

| Source/line | Logical port | FC / start / n | Type/poll ms | Variant |
|---|---|---|---|---|
| st_wago_collinear_hammer.cmd:21 | collinear_hammer_DO | FC5 / 0 / 8 | 0 / 1 | source |
| st_wago_collinear_hammer.cmd:22 | collinear_hammer_DI | FC2 / 0 / 8 | 0 / 100 | source |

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

Manual ID: `server-wago_collinear_hammer`. Full inputs and SHA-256 are recorded in the integration manual catalogue. Rebuild after any source, dependency or evidence change.

[Integration catalogue](<../../integration/MANUAL_CATALOGUE.json>) · [Source audit](<../../integration/SERVER_SOURCE_INVENTORY.json>)
