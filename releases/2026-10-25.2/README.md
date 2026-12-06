# EPICS from zero documentation supplement

Open [the manual entry page](index.html). Read the separate [English guide](docs/exports/zero-to-one_EN.html) or [中文手册](docs/exports/zero-to-one_ZH.html). Each is available as MD, HTML, TeX, PDF and DOCX from that page.

This edition explains the checked LED/button first lesson, clean environment installation, exact controls and saved results, kit identification, vendor packing-list cables, conditional physical connection references, all 41 source cases and commissioning records. The first experiment uses the preserved `2026-10-23.2` application. Expanded kit/Studio references retain `2026-10-23.3` and their per-check evidence. The unfinished `.25.1` library remains preserved.

[Complete project CSV](file-lists/ALL_PROJECT_FILES.csv) · [TXT](file-lists/ALL_PROJECT_FILES.txt) · [41-case source/device/PV/test/manual map](file-lists/CASE_SOURCE_DEVICE_PV_TEST_MANUAL.csv) · [EN file map](file-lists/README_EN.md) · [中文文件地图](file-lists/README_ZH.md)

Only documentation, file inventories, generators and checks are added here. No application source, original notebook, existing run, physical device or running IOC is modified. Clean installation, a fresh user's timed run and actual hardware require separate evidence. Candidate kit cables and conditional reference circuits do not identify or commission the owner's equipment.

Rebuild from `/Volumes/PSSD/codex/epics`:

```sh
runtime/py312/bin/python -B releases/2026-10-25.2/tools/build_file_lists.py
/Users/zhuang/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python3 -B releases/2026-10-25.2/tools/build_manuals.py
runtime/py312/bin/python -B releases/2026-10-25.2/tools/validate_manuals.py
```

The build reuses the installed `.25.1` document exporter without editing it. Read [the build record](evidence/MANUAL_BUILD.json), [validation](evidence/VALIDATION.json), [page review](evidence/VISUAL_REVIEW.json) and [inventory scope](file-lists/INVENTORY_RECEIPT.json) for actual evidence. Rebuilding changes the exported bytes and requires a new page review. Inventory is a dated non-atomic metadata snapshot, includes hidden/runtime/history files, does not follow symlinks, and excludes its own output subtree.
