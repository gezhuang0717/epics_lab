# IGISOL/WAGO reference audit

## What is in it

Separate English and Chinese installation/connection requirements, a source-hashed audit of eight authored manuals, bounded review of twenty PDF references, and comparison with six representative `epics-servers-main` files. This is source-inspection evidence, not physical-device acceptance. The complete server catalogue and tests are separate integration records.

- [English requirements](INSTALLATION_CONNECTION_REQUIREMENTS_EN.md) / [中文要求](INSTALLATION_CONNECTION_REQUIREMENTS_ZH.md)
- [Audit and21 corrections](IGISOL_REFERENCE_AUDIT.json)
- [Source hashes and inspection scope](SOURCE_REGISTER.csv)
- [Candidate BOM/specification requirements](BOM_REQUIREMENTS.csv)
- [Connection requirements](CONNECTION_REQUIREMENTS.json) / [editable unverified commissioning worksheet](CONNECTION_WORKSHEET.csv)
- [Validation](VALIDATION.json)

## How to use it

Begin with the simulator, using the release's `Start_Lab_Studio.command` and separate Studio setup guide. Read this reference audit before copying any old EPICS/WAGO/Keithley/HV examples. Resolve the exact model, revision, ordered terminals and wiring worksheet for one low-energy physical device before connecting it. Treat the BOM as a specification checklist; it is not a purchase order or proof of ownership.

Reproduce the records from `/Volumes/PSSD/codex/epics` with the existing bundled Python, which includes `pypdf`:

```sh
/Users/zhuang/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python3 releases/2026-10-25.1/integration/reference/build_reference_audit.py
/Users/zhuang/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python3 releases/2026-10-25.1/integration/reference/validate_reference_audit.py
```

Only derived audit files beside the generators are written. The nominated Downloads references are read only. Raw licensed PDFs, inherited private endpoints and credentials are not copied into the guides. Parser repair warnings from old PDFs do not establish drawing/layout review; exact inspected text pages are recorded separately.

## Why it works

Every correction links an exact source ID/line range, source hash and corrective requirement. Current official API/product checks are scoped separately from historical local claims. Candidate parts, a tested simulator, a compiled IOC and measured physical acceptance remain independent evidence classes. The humidity example explicitly tests `RH=6.25*I_mA-25` at4,12,20mA after raw-current conversion; voltage-input and RTD families are never conflated.

Remaining: exact purchased-device identities, complete ordered process images, electrical/mechanical drawings, selected traditional IOC builds, real transport/device tests and operator hardware acceptance.
