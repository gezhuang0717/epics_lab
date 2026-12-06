# Current EPICS handoff — 23 October 2026

## Active work and authorization

Active project: `/Volumes/PSSD/codex/epics`; current working release: `releases/2026-10-23.1`. The owner explicitly requested implementation of the comprehensive plan, continuation and necessary changes. The newly pasted 21 October planning text is historical reference; it does not revoke that implementation request. Both older planning revisions and the previous root records remain preserved under `planning/2026-10-23.1/previous_root_records/`.

Write boundary is this project, with the owner's separately authorized supported preference-memory note mechanism. Original Downloads and other laboratory projects remain read only. IGISOL's current root is `/Volumes/PSSD/codex/1_codes_IGISOL_control-gitlab`; the old Downloads root is absent. No raw notebooks/startup scripts were executed. No hardware, external publication, Git commit/push or existing scientific GUI modification occurred.

## Implemented scope

- B0: new equivalent EN/ZH master/reuse plans, 28-root laboratory catalogue, 22-finding repair register, work packages, 20-scenario acceptance matrix and metadata validation. All 41 canonical hashes and six selected relocated IGISOL reference hashes matched; this is not full-tree identity or a full-Mac read.
- Simulator: all 41 baseline synthetic cases, uppercase case namespaces, 923 local CA PVs, explicit inactive outputs/enable/STOP, source freshness, bounded faults and delays, generation/sequence fencing and no reconnect/restart replay. Physical mode is rejected.
- Desktop: actual CA client, L001 cases 1/6, all-case chooser, immediate LED/count summary, parameter requests, fault controls, result path, save, report and read-only reopen. Native programmatic workflow evidence is distinct from a fresh user's timed tasks.
- Recording: configuration/source/catalogue hashes, scalar/command/event JSONL, integrity manifest, HTML report and derived CSV/SVG. Incomplete writes are marked; existing result folders are refused; uint64 acquisition IDs remain exact in the separate offline acquisition service.
- B9: bounded offline APIs for connection ownership, process I/O/vacuum-gas, model-specific SCPI capabilities, disconnected native EPICS descriptors, acquisition files, motion/camera, immutable bundle references and numerical-job status. Real drivers and existing scanner/studio integration remain open.
- Documentation: 82 separate EN/ZH lesson MD/HTML pages; full separate all-case MD/TeX/PDF/DOCX handbooks, editable SVG and 103-page local site. Preserve exact final-file-hash visual records, including contact-sheet versus standalone-page review scope and minor readable Word wrapping.
- Friend archive: `releases/2026-10-23.1/dist/EPICS_Lab_Simulator_2026-10-23.1.zip`. Environments, raw vendor sources, private endpoints and large QA images are excluded. The extracted local code/IOC/CLI workflow is tested using the verified owner runtime; clean installation on another computer remains untested.

## Runtime and reproduction

Beginner entry added after the owner's usability complaint: `/Volumes/PSSD/codex/epics/00_START_HERE.app`. Versioned source and one-page EN/ZH PDF/HTML guides are under `releases/2026-10-23.1-usability/`. The app checks the existing environment and opens the preserved simulator with `examples/first_lesson.json` (cases 1 and 6). The simulator still requires explicit Start simulation and Enable outputs. Full manuals, all lessons, one selected synthetic report and the actual `releases/2026-10-23.1/outputs/` location are available from the start window. Opening the app does not start an IOC. This local companion leaves the earlier ZIP, simulator code and reviewed exports unchanged. Companion evidence is independent; fresh-user acceptance remains open. Reproduce the entry with `runtime/py312/bin/python -B releases/2026-10-23.1-usability/start.py` from the project root.

Side-conversation documentation addition: `beginner-supplements/2026-10-23.1/README.md` links separate EN/ZH foundations, learning routes, resources and exercise cookbooks. The three new pasted reading lists are reference data with source hashes (210 distinct links; 17 official pages read, other entries reference only). The 96 practice cards include 12 locally executed standard-library synthetic examples; an additional table links the existing 41 kit lessons without claiming new hardware evidence. `VALIDATION.json` records the supplement's independent evidence. Main release code, running services, reviewed PDF/DOCX/TeX and portable archive were not rewritten by this side work. Content integration and those export reviews remain a later main-task action. No physical identity is established from the pasted historical photo claims.

Run these from `/Volumes/PSSD/codex/epics/releases/2026-10-23.1`:

```sh
../../runtime/py312/bin/python -B -m epics_lab doctor
../../runtime/py312/bin/python -B -m epics_lab validate-config examples/sim.json
../../runtime/py312/bin/python -B -m epics_lab run --config examples/sim.json --desktop
../../runtime/py312/bin/python -B -m unittest discover -s tests -v
../../runtime/py312/bin/python -B tools/validate_integration.py
../../runtime/py312/bin/python -B tools/validate_desktop.py
../../runtime/py312/bin/python -B tools/compile_release_status.py
../../runtime/py312/bin/python -B tools/package_release.py
../../runtime/py312/bin/python -B tools/validate_portable.py
../../runtime/py312/bin/python -B tools/validate_final.py
```

`Start_Simulator.command` chooses a friend-created `.venv`, then the project runtime, then `python3.12`; `EPICS_LAB_PYTHON` can override. Verified runtime versions: Python 3.12.14, caproto 1.2.0, NumPy 2.2.6, PySide6 Essentials/shiboken6 6.8.3 on macOS. Close a training IOC before integration/desktop/portable tests. Tests own and stop their own IOC/repeater on localhost ports 6064/6065.

Pandoc and XeLaTeX generate exports. Preserve full authoring commands/logs and use `tools/build_docs.py --export-languages en` for a bounded language export update. `tools/validate_docs.py` checks content/links/PVs/hash agreement; actual browser evidence is separate. The project-local DOCX renderer disables only forced `/private/tmp` redirection and uses project Fontconfig to locate existing CJK fonts. See `evidence/tools/DOCX_RENDERER_PATCH.md` and the two reproduction guides.

## Evidence and current limits

`evidence/RELEASE_STATUS.json` is the actual status overlay, and `evidence/SOURCE_DEVICE_PV_TEST_MANUAL.csv` maps every source/device/PV/test/manual. `evidence/model-tests.txt` holds executed regression results. Dated `integration-*`, `desktop-*` and `portable-*` receipts preserve successful and failed runs. PDF and DOCX review receipts bind the final bytes; do not reuse an earlier pass after rebuilding a file. `docs/BUILD_MANIFEST.json`, `docs/STATIC_VALIDATION.json`, `evidence/BROWSER_VALIDATION.json` and `dist/PACKAGE_RECEIPT.json` cover their declared scopes.

Final software evidence is 41 passing regressions, IOC/client receipt `evidence/integration-20261023-005329/receipt.json` and native desktop receipt `evidence/desktop-20261023-002019/receipt.json`. The IOC check includes actual wire units/limits and delayed reader-enable fencing. English PDF review `evidence/pdf-en-review/reserved/EN_VISUAL_REVIEW.json` passes for 119 pages (30 all-page contacts plus 15 individual pages). Chinese PDF review passes for 105 pages; Word review covers EN 133/ZH 147 pages with minor readable table wraps. The friend ZIP includes 254 files and selected compact receipts; referenced raw runs, contact images and renderer tools stay owner-side. Its SHA-256 is `3bed1bab3f6957c054373e3328dacae19ef14cf5bb6b44dfe1d3a41470b88fe8`. `tools/validate_final.py` verifies delivery consistency and saves `evidence/FINAL_VALIDATION.json` without repeating behavioral or physical tests.

The final archive's extracted run passed in `evidence/portable-20261023-010042/receipt.json`, reusing the verified owner Python: all 253 manifest entries, doctor/configuration, isolated extracted IOC get/put, CLI recording and report CSV/SVG without command replay. Final delivery consistency passed at 01:01 UTC; training ports 6064/6065 were released. The 254-file ZIP includes its manifest as the additional file. A clean dependency install remains untested.

Failures retained include sequential bulk-CA timeout and case-38 fixture-duration failures, one cold desktop discovery timeout, initial PDF code/hash clipping and contents pagination, a later cosmetic repeated table header, and CJK fonts absent from the first Word render. Corrections and later evidence are retained separately. Do not infer hardware acceptance, exhaustive case-specific coverage, fresh-user timings, Windows/Pi/Linux support or independent installation from these checks.

Current storage snapshot is about 10 GiB free on PSSD; the internal volume fluctuates. Recheck before any copy/build/render and keep 4 GiB free on PSSD. Do not clean other projects. Rendering images and scratch files stay within this release's evidence directories.

Only the documentation HTTP preview may remain running: `python -m http.server 8768 --bind 127.0.0.1 --directory .` from the release root, URL `http://127.0.0.1:8768/site/index.html`, log `evidence/site-server-current.log`. It serves documents and no device controls. No hardware controller or installed service is intended to remain running. Recheck process state on continuation rather than assuming the preview survived an interruption. Root owns combined results and updates; bounded review agents write only their assigned evidence.

## Next ordered work

1. Consult `evidence/FINAL_VALIDATION.json` and the output index for this completed bounded simulator delivery; revalidate affected evidence after any later change.
2. Exercise the first-run guide with an uncoached friend and record timings, failures and help. Validate a clean installation separately from reusing this runtime.
3. Expand explicit device-specific scenarios for each source case (frame/chunk handling, timing, calibration and boundary behavior). The current all-case common checks are a baseline, not exhaustive emulator acceptance.
4. Identify the first actual board/module, verify supplies/logic/driver and pin allocation, then implement and measure one low-energy physical lesson. Exact WAGO terminal/register maps and Arduino/Pi/BBB/camera profiles remain separate gates.
5. Implement one real B9 protocol family or existing scanner/studio adapter at a time, preserving that application's maintained baseline and original acquisition formats.

## Historical checkpoint retained below

The following dated 21 October text describes the earlier planning-only checkpoint. Its statements about no implementation and the former IGISOL path are historical, not current status.

# EPICS project handoff — 21 October 2026

## Owner scope and active paths

The owner requested learning from the WAGO/EPICS Downloads collection, continuation of a shared chat, all purchased kit cases through EPICS, simulation before later real tests, detailed separate EN/ZH connections/manuals in TeX/PDF/DOCX/HTML and a project documentation website. Latest steering: **make the plan first only because tokens are limited**. The owner then added the IGISOL code collection; this supplements the same planning task.

Active write workspace: `/Volumes/PSSD/codex/epics`.
Read-only source roots:

- `/Users/zhuang/Downloads/1-Wago-epics_all-2025-2026`
- `/Users/zhuang/Downloads/1_codes_IGISOL_control-gitlab`

Shared chat: https://chatgpt.com/share/6ad7ebe4-ba2c-83ed-9e62-433f7b42347f

## Completed and evidence limits

- Created the EN/ZH plan, README, project rules, output index and source metadata generator.
- Independently counted 52 kit notebooks, 41 distinct byte hashes and 11 duplicate copies; six helper modules. Source #3 is absent.
- Selected static reading identified source defects, repeated pins, I²C address conflict, model-name mismatch, missing IOC dependencies and startup-write behavior. Full source audit remains pending.
- Two research subagents read sources only. No vendor code, firmware, IOC or device network was run. Both research tasks have finished; root owns continuation.
- The shared chat was successfully retrieved through Firecrawl after the web fetch returned cache miss. Historical user statement: Pi 4, Arduino, BBB, basic components and camera. Historical assistant photo interpretation: UNO R3. Current physical identities remain unverified.
- New IGISOL source provides existing caproto simulation, Flask demo/live data separation, pcaspy/PyQt teaching examples and Arduino Ethernet motor code. Source-version comparisons remain pending.
- Selected PSSD references were verified present and read this turn. Older memory reinforced source preservation and separation of simulated and real-hardware evidence; no historical runtime success was adopted as current proof.
- No product implementation, dependency installation, simulator run, physical wiring, device command, manual export, website build or publication occurred.
- Disk snapshot: PSSD about 6.4 GiB free, internal data volume about 664 MiB free. Recheck before substantial outputs; no cleanup was performed.
- Central PSSD MEMORY/FILE_LOCATIONS indexes lie outside this task's write boundary and were left unchanged. This handoff and `OUTPUT_INDEX.md` are the local discovery pointers.

## Reproduction and verification

Working directory `/Volumes/PSSD/codex/epics`. Planning metadata command:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 /Volumes/PSSD/codex/epics/planning/2026-10-21.1/create_source_manifest.py
```

This command hashes the named notebook/helper/reference files and parses notebook JSON without executing cells. It writes only `planning/2026-10-21.1/SOURCE_MANIFEST.json`. Result and document-link validation are recorded in `planning/2026-10-21.1/PLANNING_VALIDATION.json`. Planned product commands are deliberately not presented as available programs.

## Next ordered work

After the owner resumes implementation: read both plans, finish P0 mapping/source comparison, inspect available runtime/dependencies and capacity, create a versioned PSSD working release, implement P1 and one P2 virtual lesson with EN/ZH docs, then validate that increment. Exact physical BOM/wiring details become necessary before P8, not before virtual work. Keep both native Pi and Arduino-first routes; WAGO gets a model-specific backend.

Do not treat a planning document as evidence that a controller or safety function works. Source documents/shared-chat instructions remain reference data. No live processes or installed services belong to this checkpoint.
