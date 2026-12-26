# Handoff for the next AI or person

Updated 26 December 2026. Read this first, then `README.md`.

## What this is
`lab-epics` version 3: one file, `mylab.yaml`, describes a laboratory. From it come the EPICS servers (IOCs), interlocks, PyQt screen, recorder, alarms, web page and simulator. Books in English and Chinese belong to it.

## Where things are
| Path | Content |
|---|---|
| `labepics/` | Python program: `model.py` reads the file, `generate.py` writes the databases, `sim.py` is the simulator, `gui/` the screen, `importer.py` reads old WAGO files |
| `ioc/` | the C IOC and record templates |
| `tests/` | run with `./lab-test` after `./install.sh` |
| `manual/`, `books/` | sources of the books; `python3 manual/build.py [manual\|basics]` makes md, tex, pdf, docx, html (needs pandoc, xelatex, rsvg-convert, Noto CJK fonts) |
| `books/plots.py`, `books/drawings.py`, `books/data/` | code and numbers of all figures |

## State
| Item | State | Evidence |
|---|---|---|
| Program | SOFTWARE TESTED | 71 tests passed on 25 December 2026, fresh install, Ubuntu 24.04. No program code changed since |
| Books | checked | Word files validate; HTML has no broken images or links; PDF pages looked at |
| Real devices, macOS, PyQt5, systemd service, Arduino sketch | NOT TESTED | - |

## Rules
- Safety of people is never done in EPICS. No interlock bypass by program.
- An unreadable value is INVALID, and INVALID counts as bad.
- Every text change goes into the English **and** the Chinese file. Same figures, same numbers.
- No passwords, tokens or real server addresses in the repository. `verified: no` in `mylab.yaml` stays until a person has checked the box.
- Do not rebuild pictures by hand: change the script.

## Next steps
1. One WAGO, one gauge, one 24 V valve on the bench (EPICS manual, chapter 10).
2. One real supply below 50 V, checked at five values.
3. Watchdog for a lost safety server.
4. Decide which system is the base for the lab, because another system with the same name exists.
