# RBD picoammeter CA server plus separate unverified VISA teslameter probe

Manual edition 2026-10-25.1. This edition is a source-audited future-integration guide. Actual isolated tests, exported-page review and physical commissioning are independent evidence classes.

## What this integration does

Separate an RBD-style picoammeter CA bridge from an unrelated unfinished VISA teslameter probe.

The target namespace is `TRAIN:SIM:LEGACY:TESLAMETER:`. This replacement namespace identifies future fixtures; it does not mean an IOC for this family is already implemented.

## Get one useful result first

Open the release simulator with `Start_Lab_Studio.command`, run the relevant supply/vacuum/thermal project and open the saved report. Then run the static/macro checks below. This provides a repeatable learning result while the physical adapter remains gated.

[Zero-to-one EPICS installation](<future-installation_EN.md>) · [Equipment and supplier guide](<purchasing_EN.md>)

## Source entry files and dependencies

| Item | Observed source value |
|---|---|
| Files | 3 |
| Direct record definitions | 0 |
| Substitution rows including historical variants | 0 |
| Interface | RS232 VISA ASRL, separate TCPIP VISA candidate |
| Required dependencies | Python; pcaspy; numpy; PyVISA; working VISA backend |
| Current hardware evidence | NOT PERFORMED |

No IOC startup file exists in this family. Python bridge entry files or substitute definitions still require an explicitly configured adapter.

## Complete local source list

Paths are relative to the nominated epics-servers-main source. Full hashes are in the inventory; the prefixes below are convenient cross-checks. Source licences are unestablished, so this guide does not redistribute raw legacy source.

| File | SHA-256 prefix |
|---|---|
| teslameter/pcaspy_picoammeter.py | 93e8f681b6c078a6 |
| teslameter/picoammeter.py | 7a4dcc05d00cc245 |
| teslameter/teslaing.py | 7a46155200aca17f |

## Device-specific interpretation and repairs

1. picoammeter.py creates a VISA ResourceManager at import; construction opens a serial resource and changes filter/range/interval. teslaing.py opens a network resource at import. Inspect as text only.

2. The current decoder assumes comma-separated data and a known unit prefix. Test blank/short/malformed rows, unknown units, plain A, signed values and over-range without publishing a plausible stale current.

3. The bridge declares Current and Filter but maps extra Range/Interval setters. Its write return/error handling, queue growth and shutdown need repairs; a running loop is not device acceptance.

4. Use a fake VISA object first. Validate 57600 baud/CRLF only against the exact unit; then verify read-only identity, current conversion, bounded queue, failure alarms, close/STOP and no configuration writes on reopen.

## What is ready, missing or recovered

Original source: No substitution-file expansion applies.

Read-only recovered-template candidate: No substitution-file expansion applies.

Disconnected profile: `integration/profiles/teslameter.json` — `PASS`, 2 future contract names; read/write operations explicitly reject I/O while disconnected. Native driver: BLOCKED; physical device: UNVERIFIED.

Inventory found 0 unresolved load declarations (0 unique targets) and 0 parser findings in this family. External Base/module paths are prerequisites; absent local templates and startup files need recovery or an independently authored replacement.

Recovery review found 19 global-template candidates and 5 HPRF source/patch candidates. All 19 selected global templates matched the compared sibling tree; this is a bounded file comparison, not full-tree identity or an installed-version guarantee.

The declared startup Current=0.001A is a placeholder, not a measured sample. Publish invalid/not-yet-sampled until a complete valid instrument reply arrives.

Recheck the linked receipts after repairs; do not replace a blocked result with a generic pass. Restored template files may differ from the historically installed revision.

[SOURCE_MACRO_CHECK](<../../integration/evidence/SOURCE_MACRO_CHECK.json>) · [SOURCE_MACRO_RECOVERY_CHECK](<../../integration/evidence/SOURCE_MACRO_RECOVERY_CHECK.json>) · [PINNED_ASYN_CHECK](<../../integration/evidence/SOURCE_PINNED_ASYN_CHECK.json>) · [SERVER_PREFLIGHT](<../../integration/evidence/SERVER_PREFLIGHT.json>)

## Equipment identity and connection drawing

Identify actual picoammeter and current range, serial interface/cable, VISA backend and guarded low-current test source. The teslameter model is unverified; do not buy a field probe from this filename.

The drawing below is a logical interface path, not approved physical wiring. Fill exact model/revision, supply, terminals, common/shield, direction and reviewer before connection.

```text
CA client -> serialized picoammeter service -> fake VISA/RS232 resource
                                           -> identified picoammeter -> current fixture
Separate future service -> identified teslameter/probe (not implemented)
```

| Interface | Connection | Verification |
|---|---|---|
| Serial | Exact picoammeter to isolated adapter | Confirm connector, baud and command protocol |
| Current input | Guarded reference source | Confirm input compliance/overload; noHV connection |
| VISA backend | Configured fake resource first | No import-time resource discovery/open |
| Teslameter | Separate identified probe/instrument | No equivalent model established |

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

Manual ID: `server-teslameter`. Full inputs and SHA-256 are recorded in the integration manual catalogue. Rebuild after any source, dependency or evidence change.

[Integration catalogue](<../../integration/MANUAL_CATALOGUE.json>) · [Source audit](<../../integration/SERVER_SOURCE_INVENTORY.json>)
