# Start one EPICS experiment

## What is in it

Version 2026-10-23.2 fixes the first learning experience: one LED/button lesson, direct named controls, visible simulated lights and count, a yellow next-step prompt and automatic saving. The earlier full release is preserved at `../2026-10-23.1/`.

## How to use it

1. Double-click **Start_First_Lesson.command**. This Mac already has the project dependencies.
2. Leave **L001** selected. Click **Start simulation**, then **Enable outputs**.
3. Click **Red 25%**, then **Green 75%**. Wait for those accepted values on the circles.
4. Click **Press + release once**. Wait for the count to increase by one.
5. Click **Save my first run**, then **Open my result**. The full result path appears at the bottom.
6. Click **STOP**, observe both accepted LED levels return to zero, then **Stop simulation**.

No board, wires, terminal commands or PV selection are needed for this first lesson. Close an older training instance if the app reports occupied ports.

Read [the short English guide](docs/content/FIRST_STEPS_EN.md) or [中文入门指南](docs/content/FIRST_STEPS_ZH.md), with action → observation → troubleshooting. The browser guide is `site/home_en.html` or `site/home_zh.html`; the desktop runs the experiment. The long reference handbooks and exports retain their .1 edition; the new short guide describes the .2 controls.

If double-clicking fails, use Terminal:

```sh
cd /Volumes/PSSD/codex/epics/releases/2026-10-23.2
../../runtime/py312/bin/python -B -m epics_lab run --config examples/first_lesson.json --desktop
```

After your first saved result, learn PV/IOC/ACK in the short guide, then try case 15 (potentiometer), case 25 (temperature) and case 12 (ADC). `Start_Simulator.command` opens the full chooser. The first-lesson launcher loads only cases 1 and 6.

## Why it works

The buttons send actual localhost Channel Access requests to a synthetic IOC. The circles show accepted simulated duty values. The button stays idle until explicitly pressed. Reports read saved data, and reopening stops live updates before displaying a saved bundle. The website sends no device commands.

Code reading order after doing the lesson: `epics_lab/ui.py` (button action) → `client.py` (CA request) → `ioc.py` (published value) → `model.py` (virtual device) → `recording.py` (saved result).

Current changed-path evidence is under `evidence/beginner-*`; focused button tests are `evidence/button-model-tests.txt`. These are programmatic checks, not fresh-user timings or physical acceptance. Original full-release reviews remain in `.1/evidence` and are not relabelled as .2 passes. No new .2 ZIP/PDF/Word acceptance is advertised.

Rebuild the entry pages with `../../runtime/py312/bin/python -B tools/build_beginner.py`; rebuild all MD/HTML with `tools/build_docs.py --formats md,html`. Test this workflow with `../../runtime/py312/bin/python -B tools/validate_beginner.py` after stopping other instances. The full-package release/status tools inherited from .1 need requalification before a later full portable release.

## Earlier technical README retained as reference

The following text describes the base .1 package, not new .2 acceptance.

# EPICS laboratory learning simulator

## What is in it

This release implements all 41 supplied kit cases as synthetic teaching models with 923 local Channel Access PVs, a PySide6 desktop, integrity-checked run bundles, separate English/Chinese lessons and an offline documentation website. L001 combines source cases 1 and 6. Source case 3 is absent. The project also contains bounded offline adapter models for process I/O, instrument capabilities, acquisition, motion/camera and numerical jobs.

Physical backends and connected-device acceptance remain open. The catalogue records source pin/address observations as wiring drafts. Existing laboratory applications retain their own environments and interfaces; this release does not replace them.

| Location | Contents |
|---|---|
| `epics_lab/` | Catalogue, models, configuration, IOC, client, desktop, recorder and offline adapters |
| `examples/sim.json` | All 41 synthetic cases on localhost ports 6064/6065 |
| `examples/first_lesson.json` | B1 cases 1 and 6 only |
| `docs/generated/` | Full equivalent EN/ZH handbook Markdown |
| `docs/lessons/` | 82 separate lesson sources |
| `docs/exports/` | Editable TeX/Word and rendered PDF editions |
| `site/index.html` | Bilingual documentation entry point |
| `tests/`, `tools/`, `evidence/` | Regression checks, generators and actual validation receipts |
| `outputs/` | Default new user run location; created when needed |

## How to use it

On the owner's Mac, open `Start_Simulator.command`. Choose L001 and click **Start simulation**. Click **Enable outputs**, request an LED level, press/release the synthetic button, save a new run, open the result and stop the simulator. Reopen reads saved values without replaying commands. Use **Guide** for the selected lesson.

From this release directory, the currently verified runtime is:

```sh
../../runtime/py312/bin/python -B -m epics_lab doctor
../../runtime/py312/bin/python -B -m epics_lab validate-config examples/sim.json
../../runtime/py312/bin/python -B -m epics_lab run --config examples/sim.json --desktop
```

For a friend with Python 3.12 already installed, run `Setup_Simulator.command` or create `.venv` and install `requirements.lock`. The launcher chooses `.venv`, then the project runtime, then `python3.12`; `EPICS_LAB_PYTHON` can select a compatible executable by its absolute path. Virtual environments are machine-specific and are excluded from the portable archive. macOS is tested; Windows, Linux and Pi require separate validation. The ZIP includes selected compact validation receipts; their referenced raw runs and rendered QA images remain in the owner's project, as explained in `evidence/PORTABLE_EVIDENCE.md` inside the archive.

For terminal operation, start the IOC in one terminal, then record in another:

```sh
../../runtime/py312/bin/python -B -m epics_lab run --config examples/first_lesson.json
../../runtime/py312/bin/python -B -m epics_lab record --config examples/first_lesson.json --seconds 3 --output outputs/my-first-run
../../runtime/py312/bin/python -B -m epics_lab report outputs/my-first-run
```

A run contains configuration, source/catalogue hashes, timestamped scalar JSONL, commands and events, a manifest, an HTML report and derived CSV/SVG views. Use a new directory each time. A failed write remains visible; old runs are not overwritten. Reports verify the required file hashes. This is integrity checking, not cryptographic authentication of a third-party bundle.

Reproduce the checks and documents:

```sh
mkdir -p evidence
../../runtime/py312/bin/python -B -m unittest discover -s tests -v
../../runtime/py312/bin/python -B tools/validate_integration.py
../../runtime/py312/bin/python -B tools/validate_desktop.py
python tools/build_docs.py --formats md,html,tex,docx,pdf
python tools/validate_docs.py
```

Close a running training instance before integration/desktop tests. Pandoc and XeLaTeX are build dependencies, not simulator requirements. DOCX rendering uses the bundled Codex document runtime and project font configuration; see the visual review record. Keep at least 4 GiB free on the project volume. Recording duration is bounded to 60 seconds per CLI invocation; the desktop retains up to 10,000 recent snapshots. Source inspection never executes vendor notebooks or startup scripts.

## Why it works

The simulator owns device state, the IOC publishes uppercase PV contracts, and the desktop communicates through actual Channel Access. Every output starts inactive and needs explicit enable. STOP, reconnect and restart discard pending output work. A generation/sequence check prevents delayed older requests from replacing newer acknowledgements. One process owns the release and the two local ports; the IOC and its repeater bind to `127.0.0.1`.

Requests, simulated driver acknowledgements and independent physical measurements have different meanings. PWM duty is `100 * on_time / period`; ultrasonic distance is `343 * echo_time / 2` in metres for the teaching model. ADC fixtures use a documented 0..255 teaching scale, which must not be confused with native 10-bit MCP3008 codes. Optical pulse/oxygen fields are synthetic and their validity flags remain false. Motion position is commanded steps, not measured position.

The IOC anchors UTC to startup wall time and uses a monotonic elapsed clock for sampling and deadlines. Explicit `TIMESTAMP`, `AGE` and `QUALITY`, plus CA sample timestamps, identify freshness. Numeric simulation results do not establish calibration, electronics timing, protective behavior or hardware performance. All 41 cases have common source/model/IOC/UI evidence; device-specific exhaustive scenarios, fresh-user timings and physical commissioning retain independent open statuses in `evidence/RELEASE_STATUS.json`.

Source notebooks remain unchanged outside this release. Their names/hashes and proposed interfaces are transformed into portable catalogue records; no vendor notebook/helper code or licensed raw reference documents are redistributed. See `docs/SOURCE_PROVENANCE.md`, `docs/CHANGES_FROM_SOURCE.md`, `docs/VALIDATION_STATUS.md` and the project output index for provenance, actual results and unfinished work.
