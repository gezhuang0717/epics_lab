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
