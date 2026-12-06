# Project file map

This snapshot lists 11,649 files, symlinks and any other non-directory filesystem entries under `/Volumes/PSSD/codex/epics`. It includes hidden files, AppleDouble metadata, runtime dependencies, earlier releases, outputs and evidence. It does not follow symlinks, list directory entries, or read file contents. Only this `file-lists/` output subtree is excluded to avoid inventorying its own changing output. Scan errors and the UTC scan interval are recorded in `INVENTORY_RECEIPT.json`; this is a filesystem snapshot, not an atomic backup.

| File | Use |
| --- | --- |
| `ALL_PROJECT_FILES.csv` | Filterable full list: project-relative path, kind, bytes, UTC modification time, group |
| `ALL_PROJECT_FILES.txt` | Same complete list as tab-separated readable text |
| `CASE_SOURCE_DEVICE_PV_TEST_MANUAL.csv` | All 41 canonical cases: original notebook, device/interface, all 923 SIM PVs, code, inherited native test receipt and separate EN/ZH lessons |
| `INVENTORY_RECEIPT.json` | Scope, counts, self-checks, source/output hashes, scan errors and storage reserve |

Start with the .25.2 zero-to-one guide and the preserved .23.3 `Start_First_Lesson.command`. `.23.3/epics_lab/` is application code; `examples/` holds configurations; `tests/` and `evidence/` record different checks; `outputs/` contains saved runs; `docs/lessons/` contains the individual EN/ZH guides; `runtime/` is the owner Mac environment. Planning and older releases preserve history. The unfinished .25.1 manual library retains its own separate scope.

The case map rechecks the existing .23.3 receipt's bound code hashes; it does not rerun cases or rehash original vendor notebooks. Notebook paths and recorded hashes come from the source manifest. GPIO values are source references, not approved physical wiring. Physical hardware and clean installation on another machine remain unverified.

| Project group | Entries |
| --- | ---: |
| `00_START_HERE.app` | 2 |
| `beginner-supplements` | 101 |
| `planning` | 30 |
| `project-root` | 8 |
| `releases` | 6,353 |
| `runtime` | 5,155 |

Regenerate from the project root:

```sh
runtime/py312/bin/python -B releases/2026-10-25.2/tools/build_file_lists.py
```
