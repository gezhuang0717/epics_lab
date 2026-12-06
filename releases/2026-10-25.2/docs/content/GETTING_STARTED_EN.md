# EPICS installation first experiment and kit connections

This guide takes you from an unopened project folder to one saved LED and button experiment, then to preparing a physical kit and its cables. Finish the software experiment first. It needs only this Mac and the mounted PSSD drive. Edition 2026-10-25.2 is a documentation supplement; it does not replace an application release.

## 1 Make your first saved result

On this Mac the project already has Python and the simulator dependencies. Do not install anything before trying this route. In Finder press **Command Shift G**, paste the folder below, and press Return:

```text
/Volumes/PSSD/codex/epics/releases/2026-10-23.2
```

Double click **Start_First_Lesson.command**. Keep its Terminal window open. The desktop should show **L001**, the LED and button lesson. This route uses the preserved first lesson release and its recorded native software check. Larger kit and Studio applications are introduced after the first result.

1. Keep **L001** selected. Click **Start simulation** once. Wait for **SIM**, connected fresh data, inactive LEDs and a button count of zero in a new run.
2. Click **Enable outputs**. Outputs become enabled; settings remain zero until requested.
3. Click **Red 25%**, wait for the acknowledgement, then **Green 75%**. Look for red **ACK 25%** and green **ACK 75%**. The displayed request alone is insufficient.
4. Click **Press + release once** once. Wait for the count to change from **0 to 1**, or from the count you noted to that count plus one.
5. While ACK still shows **25% / 75%**, click **Save my first run**. Copy the full folder path displayed in the desktop. Click **Open my result**. In the report check both LED values and the button count.
6. Click **STOP**. Wait for both ACK values to return to **0%** and for outputs to become disabled. Click **Stop simulation**. Open the saved report again; the saved observations remain unchanged.

Your first successful result is a new folder, not a screenshot or a running window:

```text
releases/2026-10-23.2/outputs/
  first-lesson-<actual timestamp>/
    report.html
    ...recording files and integrity manifest...
```

Keep the whole folder. Its exact timestamp and additional filenames come from your run. `report.html` is for reading; opening it sends no commands. **Reopen** loads a recorded folder for inspection without replay. Do not edit recorded files to change a result. CSV and SVG files are derived products; retain the raw recording and manifest.

If double clicking does not open the desktop, paste these lines into Terminal:

```sh
cd '/Volumes/PSSD/codex/epics/releases/2026-10-23.2'
../../runtime/py312/bin/python -B -m epics_lab run --config examples/first_lesson.json --desktop
```

**What this establishes:** an EPICS IOC serves virtual devices, the desktop communicates over local Channel Access, and you save received simulator values. ACK is a simulator acknowledgement. It is not a measured LED current or physical button edge. No board, GPIO cable or network cable is used here.

## 2 Check the folder and environment

The application release is the folder containing `requirements.lock`, `epics_lab/`, `examples/` and the launchers. This documentation supplement contains no duplicate application. Do not run application commands from the supplement folder or copy a single Python file out of its package.

```sh
cd '/Volumes/PSSD/codex/epics/releases/2026-10-23.2'
pwd
df -h /Volumes/PSSD
ls requirements.lock examples/first_lesson.json epics_lab/ui.py
../../runtime/py312/bin/python --version
../../runtime/py312/bin/python -B -m epics_lab doctor
../../runtime/py312/bin/python -B -m epics_lab validate-config examples/first_lesson.json
```

Expected: Python **3.12**, no `MISSING` dependencies in doctor, mode **SIM**, physical status **unverified**, at least **4 GiB** free, and configuration status **valid**. Doctor checks the environment; only an experiment establishes IOC/client behavior. No IOC is started by the two check commands above. Keep space above the reserve before installing, copying, testing or rendering.

The runtime lock pins **caproto 1.2.0**, **NumPy 2.2.6**, **PySide6 Essentials 6.8.3** and **shiboken6 6.8.3**. You do not need a full EPICS Base build, a TeX compiler or Word to run this Python simulator. TeX and Word are authoring/export formats.

## 3 Install on another Mac from zero

This procedure is documented, not a newly tested clean installation. Existing owner-runtime operation and installation on a new computer have separate evidence. Windows, Linux and Raspberry Pi require their own install and first-run checks.

**Gather first:** a writable copy of one complete application release, internet access for Python/dependencies, enough storage above the reserve, and Python **3.12** for that computer's architecture. Keep `epics_lab/`, `examples/`, `requirements.lock` and the launchers together. Keep documentation if you want offline help. Do not copy the owner's `runtime/`, a `.venv`, `.runtime/` process state or private run folders into a new installation. Original notebooks are reading sources, not startup programs.

1. If Python 3.12 is absent, use the [official Python macOS downloads](https://www.python.org/downloads/macos/) and choose the appropriate Python 3.12 installer. Open its downloaded `.pkg` and follow the installer. Reopen Terminal, then check `python3.12 --version`. A different Python version is not the locked environment. For the official installer procedure see [Using Python on macOS](https://docs.python.org/3.12/using/mac.html).
2. Open Terminal in your copied application release. In the commands below, replace `/path/to/EPICS_Lab` with that folder; it must contain the lock and `epics_lab`.

```sh
cd '/path/to/EPICS_Lab'
pwd
ls requirements.lock epics_lab/ui.py examples/first_lesson.json
python3.12 --version
df -h .
```

3. Create a new environment only if `.venv` is absent. If it already exists, inspect its interpreter and package versions; do not overwrite an unknown environment.

```sh
python3.12 -m venv .venv
.venv/bin/python -m pip install --no-cache-dir -r requirements.lock
.venv/bin/python -m pip check
.venv/bin/python -c 'import caproto, numpy, PySide6; print("Runtime imports OK")'
.venv/bin/python -B -m epics_lab doctor
.venv/bin/python -B -m epics_lab validate-config examples/first_lesson.json
```

4. Launch with that same interpreter:

```sh
.venv/bin/python -B -m epics_lab run --config examples/first_lesson.json --desktop
```

5. Follow section 1 through save, STOP and reopening the saved report. Record OS, CPU architecture, Python version, doctor output, package checks, exact result path and any error. Successful imports alone do not finish installation acceptance.

The macOS shell launcher can explicitly use that environment:

```sh
EPICS_LAB_PYTHON="$PWD/.venv/bin/python" ./Start_First_Lesson.command
```

`python3.12 -m venv` follows the [Python 3.12 venv documentation](https://docs.python.org/3.12/library/venv.html); `-r requirements.lock` follows [pip requirements-file documentation](https://pip.pypa.io/en/stable/reference/requirements-file-format/). If an OS blocks the downloaded launcher, use the explicit Python command and inspect the file's provenance; do not disable system protection globally.

## 4 What to read and run next

After your first saved run, use the kit workbench in the preserved expansion release:

```sh
cd '/Volumes/PSSD/codex/epics/releases/2026-10-23.3'
../../runtime/py312/bin/python -B -m epics_lab.workbench
```

Or double click **Start_Kit_Examples.command** there. Select one case and follow its named controls and expected observations in the [English kit examples](../../../2026-10-23.3/site/more-examples_en.html). Work on one case at a time. Good next lessons are case **15** potentiometer, **25** temperature/humidity and **12** ADC. Stop an existing training simulation before starting another.

For larger experiments use **Start_Lab_Studio.command** in that release and the [Studio setup manual](../../../2026-10-23.3/docs/content/STUDIO_SETUP_EN.md). It describes supply sweep, vacuum and thermal projects, quick/full holds and recorded phase results. The kit uses local CA ports **6064/6065**; laboratory/Studio uses **6074/6075**. Ownership and evidence gates still apply. Current root records and some newer library files contain unfinished status; this supplement does not turn them into accepted checks.

The 41 distinct supplied cases are indexed in the [case coverage CSV](../../file-lists/CASE_SOURCE_DEVICE_PV_TEST_MANUAL.csv). Original case **3** is absent; **9-1** and **9-2** are distinct. Eleven duplicate notebooks are aliases, not eleven extra lessons. The CSV connects source filenames, source observations, device cases, PV namespaces, test locations and existing manuals. Those physical connections remain drafts until the actual hardware is identified and measured.

## 5 Find every file

Open [the file-list instructions](../../file-lists/README_EN.md), then search one of these local inventories:

- [Complete project CSV](../../file-lists/ALL_PROJECT_FILES.csv): relative filename, kind, bytes, modification time and category, suitable for filtering in a spreadsheet.
- [Complete project text list](../../file-lists/ALL_PROJECT_FILES.txt): searchable filenames including runtime, hidden metadata and historical releases.
- [Case source and manual coverage](../../file-lists/CASE_SOURCE_DEVICE_PV_TEST_MANUAL.csv): all 41 distinct cases.

These are dated filesystem inventories, not a required reading list or a redistributable package. Their own output directory is excluded to avoid listing files while rewriting them. Symlinks are listed without following them. Later-created files require regeneration. Local source paths do not grant redistribution rights.

| Folder or file | Use it for |
| --- | --- |
| Project `README.md`, `OUTPUT_INDEX.md`, `HANDOFF.md` | Entry links, outputs, current limits and continuation |
| `planning/` | Preserved plans and source inventory records |
| `releases/2026-10-23.2/` | Checked LED/button first-use path |
| `releases/2026-10-23.3/` | Expanded kit and laboratory applications; consult per-check receipts |
| `releases/2026-10-25.1/` | Unfinished expanded manual-library work; reference only |
| `releases/2026-10-25.2/` | This new manual supplement and file lists |
| `runtime/py312/` | Existing Mac interpreter/dependencies; do not move as an installer |
| Application `examples/` | JSON configuration; inspect before use |
| Application `epics_lab/` | Maintained simulator, client, UI and recording source |
| Application `tests/` and `evidence/` | Regressions and receipts; a failed/pending receipt stays failed/pending |
| Application `outputs/` | Your saved run folders; keep originals intact |
| Downloads vendor files | Read-only kit reference material; never execute merely to inspect |

## 6 Recover when a step fails

**No window or import error:** check the exact current directory and interpreter. Run doctor with that interpreter. Save Terminal's complete error. Do not install into a different Python and assume the launcher will use it.

**Address already in use or no PVs:** stop the training simulation you own in its window. Check configuration and ports. Do not kill unrelated IOCs or discover the facility network. This simulator should remain on localhost.

**STALE, disconnected or missing ACK:** retain the error and partial result. Click STOP, stop/start the owned simulation, wait for fresh connected data, explicitly enable and repeat one action. A retained number is not a fresh observation. Do not accept request echo as readback.

**No result folder:** check the full displayed path, drive mount, free space and permissions. Save to a new folder. A failed save is not a completed recording. Keep the whole folder before copying it elsewhere.

**Physical board does not follow the desktop:** the provided application is a simulator. Its `TRAIN:HW:KIT:` names are reserved; no verified GPIO, Arduino, BBB or WAGO hardware backend is supplied by this guide. Complete the connection and commissioning chapter before separate hardware-driver work.

## 7 Evidence and rebuilding this supplement

The first lesson's inherited receipt is [BEGINNER_DELIVERY.json](../../../2026-10-23.2/evidence/BEGINNER_DELIVERY.json). New checks in this supplement cover documentation generation, local links, file inventories, current environment/configuration checks and final PDF/Word page review. They do not repeat native all-case tests or establish a clean install, fresh-user timing, physical operation or another OS.

To regenerate only this supplement from the project root:

```sh
runtime/py312/bin/python -B releases/2026-10-25.2/tools/build_file_lists.py
/Users/zhuang/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python3 -B releases/2026-10-25.2/tools/build_manuals.py
```

The second command reuses the existing document exporter and the installed authoring runtime. Reading the manuals and running the simulator do not require that authoring toolchain. New page images require a new visual review before reusing an acceptance record. Keep the generators, sources and evidence together. Continue with the physical preparation chapter below when you are ready to identify your kit.
