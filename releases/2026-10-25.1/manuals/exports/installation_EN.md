# Installation and environment setup

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

## The quickest start on the prepared Mac

Double-click **Start_Lab_Studio.command**. It now selects this release's checked `.venv` first. Choose **Voltage current sweep → Quick preview → Start simulation → Enable outputs → Run experiment**. Wait for **COMPLETED**, then scroll the central panel down to **Open report**, **Save experiment** and **Reopen**. Keep the whole timestamped result folder. The pinned control dependencies do not include the document toolchain or legacy device drivers. For physical systems continue with [system build](<system-build_EN.md>) and [native EPICS installation](<future-installation_EN.md>).

## Files and software you need

Keep a complete release folder together. Do not launch a single copied Python file. Preserve the earlier .1 and .2 releases, original notebooks, and existing result folders.

| Location | Purpose |
| --- | --- |
| `Start_Lab_Studio.command` | Opens the new Studio using the chosen Python runtime |
| `epics_lab/studio.py` | Studio interface over the existing laboratory window and CA client |
| `epics_lab/projects.py` | Three project definitions, phases, profiles, runner, and project result logic |
| `epics_lab/lab_models.py` | Bounded vacuum, supply, and thermal models, PV metadata and equations |
| `epics_lab/lab_ioc.py` and `lab_client.py` | Local CA service and client |
| `examples/lab_sim.json` | Localhost-only laboratory simulator configuration |
| `requirements.lock` | Pinned runtime package versions |
| `outputs/` | New experiment folders and reports; use the displayed exact path |
| `manuals/exports/<ID>_EN.*` | English per-topic and complete MD, HTML, TeX, PDF and Word editions |
| `evidence/manual-library/editions/` | Document build logs, hashes and rendered-page review material |

The runtime lock contains caproto 1.2.0, NumPy 2.2.6, PySide6 Essentials 6.8.3 and shiboken6 6.8.3. It does not install a physical driver, WAGO register map, compiler, or document-rendering suite.

## Use the installed Mac environment

The existing owner runtime is inside this project. Start from the release directory:

```sh
cd '/Volumes/PSSD/codex/epics/releases/2026-10-25.1'
../../runtime/py312/bin/python --version
../../runtime/py312/bin/python -B -m epics_lab doctor
../../runtime/py312/bin/python -B -m epics_lab.studio
```

Look for Python 3.12 and the Studio window. The doctor command checks the installed software environment; the subsequent actual experiment establishes its own IOC/client and GUI evidence. Keep at least 4 GiB free on PSSD before dependencies, tests, copying or rendering:

```sh
df -h /Volumes/PSSD
```

The program deliberately starts with outputs disabled. After STOP, a fault, a family change or a fresh simulation, explicitly enable again when the program permits it. Do not start another laboratory IOC while Studio owns its ports.

## Set up a clean Python environment

A new isolated environment was created and the four locked wheel packages installed on this macOS15.3.2/arm64 host with Python3.12.14; all124 software tests, imports and pip dependency checks passed. See [the installation receipt](<../../evidence/CLEAN_INSTALLATION.json>). This verifies environment creation using an existing Python, not installation of macOS/Python from an empty computer or fresh-user timings. Use a complete release copy in a writable folder with space above the 4 GiB reserve. Use Python 3.12 of the correct architecture for your computer. If `python3.12` is absent, obtain Python through the official Python distribution or your approved local installation procedure before continuing.

1. Open Terminal in the chosen release folder. Confirm its contents before installing:

```sh
pwd
ls requirements.lock epics_lab/studio.py examples/lab_sim.json
python3.12 --version
```

2. If `.venv` already exists, inspect it before reusing it; keep another project's environment separate. Create this release's environment and install its lock file:

```sh
python3.12 -m venv .venv
mkdir -p .runtime/pip-cache .runtime/install-tmp
PIP_CACHE_DIR="$PWD/.runtime/pip-cache" TMPDIR="$PWD/.runtime/install-tmp" .venv/bin/python -m pip install --only-binary=:all: -r requirements.lock
.venv/bin/python -m pip check
```

3. Check imports, then open the program with that exact interpreter:

```sh
.venv/bin/python -c 'import caproto, numpy, PySide6; print("Runtime imports OK")'
.venv/bin/python -B -m epics_lab doctor
.venv/bin/python -B -m epics_lab.studio
```

4. To use the shell launcher with the same environment, from the release folder run:

```sh
EPICS_LAB_PYTHON="$PWD/.venv/bin/python" ./Start_Lab_Studio.command
```

Do not copy a virtual environment from another computer. Recreate it from the lock file at its new location. The command patterns follow the [Python 3.12 venv documentation](https://docs.python.org/3.12/library/venv.html) and [pip requirements documentation](https://pip.pypa.io/en/stable/reference/requirements-file-format/).

This new environment is checked on this Mac. Windows, Linux, Raspberry Pi and fresh-user acceptance still need their own recorded runs. Document exports use an additional authoring toolchain described later; they are not prerequisites for running Studio.

## 2 Installation and environment troubleshooting

Keep the new Python 3.12 environment separate from existing PyQt applications. The release dependency lock is the authority for tested versions. A general setup on a computer that already has Python 3.12 is:

```sh
python3.12 -m venv .venv
source .venv/bin/activate
PIP_CACHE_DIR="$PWD/.runtime/pip-cache" TMPDIR="$PWD/.runtime/install-tmp" python -m pip install -r requirements.lock
python -m epics_lab doctor
```

Installing dependencies may need network access. A copied virtual environment is not a portable installer. Use the package files and dependency record to create an environment on the receiving computer. A project-local launch helper may choose an already installed compatible environment, but that convenience does not make the owner's environment part of the portable distribution.

If Python cannot import caproto, run the import using the same executable that starts the program. If the desktop dependency is unavailable, the terminal IOC and recorder remain separately testable. If no PV is discovered, confirm that an IOC is running, mode is SIM, the loopback address and ports match and automatic external discovery is disabled. A running process is not proof of successful PV communication; read a known PV.

If a stale or disconnected state appears, inspect `QUALITY`, `CONNECTED`, `AGE`, `TIMESTAMP`, `ERROR:CODE` and `ERROR:TEXT`. Check the simulator fault selection before inspecting network settings. If the application cannot record, select an existing writable project folder, check free space and preserve the error message. Do not silently discard a failed recording.

macOS is the first validation target. Read the current validation record for the actual tested OS and runtime. Linux, Pi and Windows need their own installation and workflow records before being advertised as tested.

## Source and update record

Manual ID: `installation`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `docs/content/HANDBOOK_EN.md`
- `docs/content/HANDBOOK_ZH.md`
- `docs/content/STUDIO_SETUP_EN.md`
- `docs/content/STUDIO_SETUP_ZH.md`
- `manuals/overrides/installation_EN.md`
- `manuals/overrides/installation_ZH.md`
- `tools/manual_content.py`
- `tools/merge_manual_catalogues.py`
