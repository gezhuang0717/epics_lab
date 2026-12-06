# Trap RF generators via external hprf driver and VXI-11/GPIB

Manual edition 2026-10-25.1. This edition is a source-audited future-integration guide. Actual isolated tests, exported-page review and physical commissioning are independent evidence classes.

## What this integration does

Coordinate trap RF generator channels, modulation and burst parameters through the external hprf implementation.

The target namespace is `TRAIN:SIM:LEGACY:TRAPRF:`. This replacement namespace identifies future fixtures; it does not mean an IOC for this family is already implemented.

## Get one useful result first

Open the release simulator with `Start_Lab_Studio.command`, run the relevant supply/vacuum/thermal project and open the saved report. Then run the static/macro checks below. This provides a repeatable learning result while the physical adapter remains gated.

[Zero-to-one EPICS installation](<future-installation_EN.md>) · [Equipment and supplier guide](<purchasing_EN.md>)

## Source entry files and dependencies

| Item | Observed source value |
|---|---|
| Files | 10 |
| Direct record definitions | 96 |
| Substitution rows including historical variants | 17 |
| Interface | VXI-11 Ethernet/GPIB |
| Required dependencies | EPICS Base; asyn; vxi11; external hprf_driver/hprfIOC; ACE runtime in legacy launcher |
| Current hardware evidence | NOT PERFORMED |

Inspect these entry files as text; do not execute them:

- `traprf/bak/st.cmd`
- `traprf/st.cmd`

## Complete local source list

Paths are relative to the nominated epics-servers-main source. Full hashes are in the inventory; the prefixes below are convenient cross-checks. Source licences are unestablished, so this guide does not redistribute raw legacy source.

| File | SHA-256 prefix |
|---|---|
| traprf/bak/hprf.template | 8d23314460c89940 |
| traprf/bak/rf.substitutions | 06afde96298cb20d |
| traprf/bak/st.cmd | ead2d3d6b5357eb8 |
| traprf/envPaths-linux | 0886120db9b8930d |
| traprf/hprf.template | 5d130be0f16f02ca |
| traprf/hprf_2ch.template | 3af73fe8e569f7be |
| traprf/hprf_setModAfterFreqChange.template | 47c2a9bee9b516d8 |
| traprf/rf.substitutions | 20fd1a5bd113c5a0 |
| traprf/run-qad.sh | 609e39ef02ab4e28 |
| traprf/st.cmd | 5587b7a864303cde |

## Device-specific interpretation and repairs

1. Choose current st.cmd and its templates deliberately; keep bak/st.cmd and old templates as historical variants. Do not start both and create duplicate channels.

2. The two channel template and set-modulation-after-frequency-change template encode sequencing assumptions. Validate that a frequency change neither silently alters modulation nor starts a burst before acknowledgement.

3. Legacy run-qad.sh carries an external runtime dependency; it is not a portable launcher. Build the recovered driver for the target architecture and record registrar/API compatibility.

4. Exercise per channel identity, amplitude/frequency/phase limits, trigger/burst stop, channel addressing, long operation timeout, partial failure and restart with RF disabled. Never infer real phase coherence from two scalar CA values.

## What is ready, missing or recovered

Original source: 2/2 full substitution files expanded; 0 remain blocked. Macro expansion is not database/driver/hardware validation.

Read-only recovered-template candidate: 2/2 full substitution files expanded; 0 remain blocked. Macro expansion is not database/driver/hardware validation.

New candidate using the recovered templates plus the pinned official asynRecord: 2/2 full files PASS macro expansion. The complete candidate set passes 22/22 files, producing 2788 record definitions. This does not replace the historical 19/22 receipt or establish an installed driver version.

Disconnected profile: `integration/profiles/traprf.json` — `PASS`, 96 future contract names; read/write operations explicitly reject I/O while disconnected. Native driver: BLOCKED; physical device: UNVERIFIED.

Inventory found 3 unresolved load declarations (3 unique targets) and 0 parser findings in this family. External Base/module paths are prerequisites; absent local templates and startup files need recovery or an independently authored replacement.

| Unresolved original target |
|---|
| /usr/lib/epics/dbd/hprf_driver.dbd |
| \<LEGACY_PATH\>/hprf_driver.dbd |
| envPaths-linux |

Recovery review found 19 global-template candidates and 5 HPRF source/patch candidates. All 19 selected global templates matched the compared sibling tree; this is a bounded file comparison, not full-tree identity or an installed-version guarantee.

Recovered driver source contains model branches: 33120A, 33210A, 33220A, 33250A, 33520B. These are code branches, not identified owned generators. The candidate has not been compiled/loaded by this source audit.

Recheck the linked receipts after repairs; do not replace a blocked result with a generic pass. Restored template files may differ from the historically installed revision.

[SOURCE_MACRO_CHECK](<../../integration/evidence/SOURCE_MACRO_CHECK.json>) · [SOURCE_MACRO_RECOVERY_CHECK](<../../integration/evidence/SOURCE_MACRO_RECOVERY_CHECK.json>) · [PINNED_ASYN_CHECK](<../../integration/evidence/SOURCE_PINNED_ASYN_CHECK.json>) · [SERVER_PREFLIGHT](<../../integration/evidence/SERVER_PREFLIGHT.json>)

## Equipment identity and connection drawing

Identify each RF generator, channel count, phase reference/trigger cables, VXI-11/GPIB gateway and rated measurement load. The backup folder is history, not an additional approved instrument.

The drawing below is a logical interface path, not approved physical wiring. Fill exact model/revision, supply, terminals, common/shield, direction and reviewer before connection.

```text
CA client -> one RF IOC/connection owner -> asyn VXI-11/GPIB
                                        -> generator channel1/2 -> dummy loads
```

| Interface | Connection | Verification |
|---|---|---|
| Network/GPIB | Single owner to exact generator/gateway | Confirm VXI-11/GPIB capability and address |
| RF output | Rated dummy termination | Confirm impedance, amplitude definition and probe range |
| Trigger/reference | Only verified compatible ports | Confirm levels, polarity and timing; scalar CA does not prove timing |
| Power/interlock | Manufacturer-approved supply/interlock | No amplifier or trap connected in first test |

Editable record: [CONNECTION_WORKSHEET.csv](<../../integration/reference/CONNECTION_WORKSHEET.csv>). No terminal numbers or voltage rails are inferred from names.

## Protocol and addressing contract

No Modbus map is present for this family. Use the model-specific byte, VISA or RF contract described above. Where a required process map is absent, establish it from the actual node. Record request, expected complete reply, timeout, framing/status, unit conversion and channel ownership.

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

Manual ID: `server-traprf`. Full inputs and SHA-256 are recorded in the integration manual catalogue. Rebuild after any source, dependency or evidence change.

[Integration catalogue](<../../integration/MANUAL_CATALOGUE.json>) · [Source audit](<../../integration/SERVER_SOURCE_INVENTORY.json>)
