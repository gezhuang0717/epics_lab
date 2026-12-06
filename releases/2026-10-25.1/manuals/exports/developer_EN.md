# Developer, reproduction and release guide

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

## Change one behavior and keep the evidence

Work in a named release inside this project. Preserve Downloads, earlier releases, failed receipts and original instrument formats. Read the release README and handoff before editing. Never import a legacy device module or run its startup file merely to inspect it.

| Intended change | Maintained source | Required check |
|---|---|---|
| Kit controls and expected observations | `epics_lab/recipes.py`, `model.py`, `catalogue.py` | Relevant model tests and named case on the real localhost IOC |
| Vacuum, supply or thermal equations | `epics_lab/lab_models.py` | Units, limits, dynamics and affected LAB/Studio native workflow |
| Guided experiment phases | `epics_lab/projects.py` | Command/ACK ordering, fresh source hold, finite STOP and saved-run verification |
| Desktop controls or monitoring | `lab_ui.py`, `lab_client.py`, `studio.py` | Responsive UI, disconnect/reconnect, bounded reads, save/reopen and native view |
| Future server mapping or repair | `integration/` audit, profiles and repair register | Source hash, explicit model/protocol, offline fixture, native driver test, then physical acceptance |
| Manual wording or tables | Maintained generators and `manuals/overrides/` | EN/ZH parity, actual Pandoc table structure, all rendered PDF/Word pages |

The LAB client subscribes once to each PV instead of issuing 62 reads every display poll. It rejects a stopped heartbeat, while intentional STALE/INVALID fault values remain inspectable. Plant time uses measured elapsed time. A long scheduler pause latches a disabled stale state. Guided phases require both wall time and observed source-time coverage. These prevent a fast-looking plot or cached value from completing an experiment incorrectly.

## Reproduce the software checks

Stop the training simulation before native tests. Use the existing owner runtime below, or the installed `.venv/bin/python` from the Installation manual.

```sh
../../runtime/py312/bin/python -B -m unittest discover -s tests -v
../../runtime/py312/bin/python -B tools/validate_lab_controls.py
../../runtime/py312/bin/python -B tools/validate_studio.py --project supply_sweep
../../runtime/py312/bin/python -B tools/validate_studio.py --project vacuum_cycle
../../runtime/py312/bin/python -B tools/validate_studio.py --project thermal_response
../../runtime/py312/bin/python -B integration/tools/preflight_servers.py
../../runtime/py312/bin/python -B integration/tools/validate_zero1.py
```

Native validators use real loopback Channel Access and the desktop. Their saved CSV/JSON, manifests, screenshots and receipts establish their named synthetic scope. The server preflight tests disconnected contracts; the zero-to-one example tests native EPICS Base soft records. Neither starts an imported legacy IOC or proves a connected instrument. Reuse the hash-bound inherited 41-case kit receipt when its production sources have not changed; do not repeat unrelated long tests just to increase counts.

## Rebuild the complete manual library

Run from this release folder with the configured authoring tools. Keep at least 4 GiB free. These commands generate the 75 topic manuals and one complete book in separate EN/ZH Markdown, HTML, TeX, PDF and Word editions. The authoring runtime, Pandoc, XeLaTeX, fonts and bundled LibreOffice are separate from the four locked control dependencies.

```sh
../../runtime/py312/bin/python -B tools/manual_content.py
../../runtime/py312/bin/python -B integration/tools/build_server_manuals.py
../../runtime/py312/bin/python -B integration/tools/build_system_manuals.py
../../runtime/py312/bin/python -B tools/merge_manual_catalogues.py
EPICS_DOCS_PENDING_EXPORTS=1 ../../runtime/py312/bin/python -B tools/build_docs.py --formats md,html
../../runtime/py312/bin/python -B tools/build_manual_library.py --ids '*' --languages en,zh --formats md,html,tex,pdf,docx --render
../../runtime/py312/bin/python -B tools/build_docs.py --formats md,html
../../runtime/py312/bin/python -B tools/validate_manual_library.py
../../runtime/py312/bin/python -B tools/validate_docs.py
```

The intermediate website build prepares stable dependencies; it is not a release acceptance. A render remains pending until every latest PDF and Word page is reviewed. Record that review with the exact export and page hashes in `evidence/manual-library/editions/<ID>_<LANG>/VISUAL_REVIEW.json`. Identical rendered page hashes can carry an explicitly recorded prior inspection; changed pages need inspection. The validator rejects stale inputs, missing formats, broken links, incomplete page reviews and wrong language switches.

Use `tools/build_manual_library.py --ids kit-29 --languages en,zh --formats md,html,tex,pdf,docx --render` for a bounded repair after regenerating the affected source/catalogue. This fixes a manual, not the physical device. The preserved older Studio-only exporter and earlier book editions retain their historical scope.

## Release and future driver gates

Keep one physical transport owner. Replace inherited endpoints and production PV names; do not reuse initialization writes, interlock bypasses, or output states from snapshots. Distinguish demand, accepted command, register echo and independent measurement. Record source, exact model/firmware, interface, cable, supply, terminal order, transfer equation, uncertainty and acceptance procedure before connecting a device.

Consult [the server repair register](<../../integration/SOURCE_REPAIRS.json>), [test coverage](<../../integration/SERVER_TEST_COVERAGE.csv>), [commissioning manual](<commissioning_EN.md>) and [system build guide](<system-build_EN.md>). Update README, handoff and output index with what passed, what failed and what remains untested. Fresh-user timings, clean installation, other operating systems and connected hardware need their own records. A source scan, build, simulation, or document render cannot establish them.

## Source and update record

Manual ID: `developer`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `docs/REPRODUCTION_EN.md`
- `docs/REPRODUCTION_ZH.md`
- `docs/UPDATE_EN.md`
- `docs/UPDATE_ZH.md`
- `docs/content/HANDBOOK_EN.md`
- `docs/content/HANDBOOK_ZH.md`
- `docs/content/STUDIO_SETUP_EN.md`
- `docs/content/STUDIO_SETUP_ZH.md`
- `manuals/overrides/developer_EN.md`
- `manuals/overrides/developer_ZH.md`
- `tools/manual_content.py`
- `tools/merge_manual_catalogues.py`
