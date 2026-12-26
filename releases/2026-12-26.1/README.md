# lab-epics

An EPICS control system for a whole laboratory, described in one file, with a manual from the empty bench to the running beamline. [中文说明](README_ZH.md)

You edit `mylab.yaml`. From it come the EPICS servers (IOCs), the interlocks, the operator screen, the logger and logbook, alerts, a read-only web page, printable wiring lists and a simulator.

![Overview page](docs/screen.png)

Version of 26 December 2026, public copy: without the translated IGISOL configuration, the IGISOL control panels and the project report.

## The two books

| Book | Folder | For |
|---|---|---|
| EPICS manual | `finished-books/EPICS_manual/` | building and using this system |
| The laboratory from 0 to 1 | `finished-books/Basics_0_to_1/`, `Lab_basics_0_to_1_…` | the physics and the machines, for beginners |

Each is in English and Chinese, in five formats. `python3 manual/build.py` makes them again, in `manual/out/` and `books/out/`. `books/plots.py` calculates every plot of the basics book. Licences of the pictures from the internet are listed at the end of each book; the basics book must not be sold (OpenStax, CC BY-NC-SA 4.0).

## The EPICS manual

`finished-books/EPICS_manual/` holds it in five formats, in English and Chinese: `EPICS_lab_manual_EN` and `EPICS_lab_manual_ZH` as `.pdf`, `.docx`, `.html`, `.md` and `.tex`. It covers buying (with links), wiring, network, installing EPICS, configuring, first switch-on, operation, extending and faults. The `.html` files work alone; `.md` and `.tex` need the folders `figures` and `screens` beside them.

To change it, edit `manual/manual_en.md` or `manual/manual_zh.md` and run `python3 manual/build.py`. The drawings come from `manual/figures.py`.

## Try it without hardware

Ubuntu or Debian:

```sh
sudo apt install git build-essential perl python3-venv libreadline-dev libtirpc-dev rpcsvc-proto libxcb-cursor0
./install.sh        # about 6 to 10 minutes, everything stays in this folder
./lab demo          # simulator, IOCs and operator screen
```

Chapter 2 of the manual has a first experiment. Closing the window stops everything.

## Before you connect real hardware

**Nothing here has been tried on a real device.** Follow chapter 10 of the manual, one box at a time, with high voltage disconnected.

**The interlocks are software. They protect equipment, not people.** Door switches, emergency stop and earthing must cut the high voltage by hardware, without this program (chapter 6.7).

## Commands

| Command | Does |
|:--|:--|
| `./lab check` | reads `mylab.yaml` and reports mistakes |
| `./lab start`, `stop`, `restart`, `status` | all, or one part: `./lab restart hv` |
| `./lab gui` | opens a screen; several can be open |
| `./lab demo` | simulator and screen together |
| `./lab probe` | tests the connection to every box |
| `./lab history HV:Mirror1:VMon --hours 8 > data.csv` | exports recorded values |
| `./lab snapshot save NAME`, `list`, `compare NAME`, `load NAME` | set values |
| `./lab scan ...` | scan from the terminal |
| `./lab simulate ...` | causes faults in the simulator |
| `./lab tune ...`, `./lab map ...` | tuning and maps from the terminal |
| `./lab procedure "NAME"` | runs a procedure; without a name it lists them |
| `./lab note "TEXT"`, `./lab logbook` | writes a note, exports the logbook |
| `./lab sheets` | printable wiring list and test record, English and Chinese |
| `./lab backup FOLDER` | packs configuration, data and logbook |
| `./lab alert-test` | sends one test message |
| `./lab import FOLDER --out new.yaml` | translates older WAGO files (chapter 14) |
| `./lab services --hardware` | files for starting at boot |
| `./lab-test` | all 71 tests, about 10 minutes |

## What is where

| Folder | Content |
|---|---|
| `mylab.yaml` | your laboratory; the example is an MR-TOF beamline with 24 channels |
| `ioc/labIocApp/Db/` | EPICS records and device messages, commented |
| `labepics/` | Python: configuration, generator, simulator, logbook, alerts, procedures, scans, tuning, importer, web page; `gui/` is the screen |
| `tests/` | 71 automatic tests, run by `./lab-test` (about 10 minutes) |
| `old-igisol-fixes/` | two faults found in the older IGISOL files, with repaired versions and a test; read `docs/OLD_FILES_REVIEW.md` |
| `extras/` | Arduino thermometer sketch (not yet tried on a board) |
| `build/` | generated, never edit |

## What has and has not been tested

| | |
|---|---|
| Clean installation on Ubuntu 24.04, PyQt6 | tested |
| 71 automatic tests: real EPICS IOCs against simulated devices, including crashes, freezes, power cuts and pulled cables | passed |
| Any real WAGO, supply, generator, gauge or valve | **not tested** |
| macOS, PyQt5, the systemd services running, the Arduino sketch | **not tested** |

Versions: EPICS Base 7.0.10, asyn R4-46, modbus R3-5, StreamDevice 2.8.26, autosave R6-0.
