# VACOM ATMIGRAF 100 pressure readout through Ethernet-RS232 bridge

Manual edition 2026-10-25.1. This edition is a source-audited future-integration guide. Actual isolated tests, exported-page review and physical commissioning are independent evidence classes.

## What this integration does

Read pressure from the VACOM ATMIGRAF 100 through a serial server; no pressure-control output is implemented.

The target namespace is `TRAIN:SIM:LEGACY:MRTOF_PRESSURE:`. This replacement namespace identifies future fixtures; it does not mean an IOC for this family is already implemented.

## Get one useful result first

Open the release simulator with `Start_Lab_Studio.command`, run the relevant supply/vacuum/thermal project and open the saved report. Then run the static/macro checks below. This provides a repeatable learning result while the physical adapter remains gated.

[Zero-to-one EPICS installation](<future-installation_EN.md>) · [Equipment and supplier guide](<purchasing_EN.md>)

## Source entry files and dependencies

| Item | Observed source value |
|---|---|
| Files | 4 |
| Direct record definitions | 1 |
| Substitution rows including historical variants | 0 |
| Interface | TCP serial server -\> RS232 VACOM binary frame/ASCII payload |
| Required dependencies | EPICS Base; asyn; StreamDevice |
| Current hardware evidence | NOT PERFORMED |

Inspect these entry files as text; do not execute them:

- `mrtof_pressure/moxa-mrtof-pressure_start.cmd`

## Complete local source list

Paths are relative to the nominated epics-servers-main source. Full hashes are in the inventory; the prefixes below are convenient cross-checks. Source licences are unestablished, so this guide does not redistribute raw legacy source.

| File | SHA-256 prefix |
|---|---|
| mrtof_pressure/manual_atmigraf100_en.pdf | 1e8425225aa5083b |
| mrtof_pressure/moxa-mrtof-pressure.db | d89458a412ed47bb |
| mrtof_pressure/moxa-mrtof-pressure.proto | 2b3182f5bc8db6fa |
| mrtof_pressure/moxa-mrtof-pressure_start.cmd | 889442033889c851 |

## Device-specific interpretation and repairs

1. The source protocol sends a 24 byte binary request and matches a fixed reply header followed by `%f`. Check complete framing, payload length, checksum/status and units against the exact controller manual before accepting a number.

2. The `.db` selects a 2 second scan and mbar. The `.proto` sets ReplyTimeout=300 ms and ReadTimeout=100 ms. These are observed settings, not measured latency limits.

3. Keep binary data binary. Do not append text terminators, convert control bytes to printable escape strings or apply a generic Pfeiffer PR1 protocol.

4. Local fixture cases: valid pressure, truncated header, wrong command/channel, invalid status, partial frame, delayed old response and disconnect. Every malformed/status-error frame must invalidate freshness rather than retaining GOOD.

## What is ready, missing or recovered

Original source: No substitution-file expansion applies.

Read-only recovered-template candidate: No substitution-file expansion applies.

Disconnected profile: `integration/profiles/mrtof_pressure.json` — `PASS`, 1 future contract names; read/write operations explicitly reject I/O while disconnected. Native driver: BLOCKED; physical device: UNVERIFIED.

Inventory found 1 unresolved load declarations (1 unique targets) and 0 parser findings in this family. External Base/module paths are prerequisites; absent local templates and startup files need recovery or an independently authored replacement.

| Unresolved original target |
|---|
| \<LEGACY_PATH\>/streamApp.dbd |

Recovery review found 19 global-template candidates and 5 HPRF source/patch candidates. All 19 selected global templates matched the compared sibling tree; this is a bounded file comparison, not full-tree identity or an installed-version guarantee.

Recheck the linked receipts after repairs; do not replace a blocked result with a generic pass. Restored template files may differ from the historically installed revision.

[SOURCE_MACRO_CHECK](<../../integration/evidence/SOURCE_MACRO_CHECK.json>) · [SOURCE_MACRO_RECOVERY_CHECK](<../../integration/evidence/SOURCE_MACRO_RECOVERY_CHECK.json>) · [PINNED_ASYN_CHECK](<../../integration/evidence/SOURCE_PINNED_ASYN_CHECK.json>) · [SERVER_PREFLIGHT](<../../integration/evidence/SERVER_PREFLIGHT.json>)

## Equipment identity and connection drawing

Exact ATMIGRAF 100 controller revision, compatible gauge/head, original serial cable/pinout, isolated Ethernet-RS232 server and approved supply. The inherited serial-server name does not identify its model.

The drawing below is a logical interface path, not approved physical wiring. Fill exact model/revision, supply, terminals, common/shield, direction and reviewer before connection.

```text
CA client -> read-only IOC -> StreamDevice -> local serial emulator
                                          -> approved Ethernet/RS232 bridge -> ATMIGRAF 100
```

| Interface | Connection | Verification |
|---|---|---|
| Ethernet | IOC to isolated serial-server/emulator port | Record actual port; source port 4001 is not a universal instrument port |
| RS232 | Approved controller TX/RX/reference via exact cable | Confirm DTE/DCE, connector pinout, baud/parity/flow control |
| Pressure head | Compatible head to controller | Record gauge model, pressure range, gas dependence and calibration |
| Power | Controller and bridge supplies | Verify ratings and isolation separately |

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

Manual ID: `server-mrtof_pressure`. Full inputs and SHA-256 are recorded in the integration manual catalogue. Rebuild after any source, dependency or evidence change.

[Integration catalogue](<../../integration/MANUAL_CATALOGUE.json>) · [Source audit](<../../integration/SERVER_SOURCE_INVENTORY.json>)
