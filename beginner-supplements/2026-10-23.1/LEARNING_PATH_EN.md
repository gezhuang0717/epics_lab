# Learning directory and practical route

[Foundations](BASICS_EN.html) · [Exercise cookbook](EXAMPLES_EN.html) · [Resource directory](RESOURCES_EN.html) · [中文](LEARNING_PATH_ZH.html)

## 1 What was incorporated

All three supplied reading lists are catalogued by URL and source hash in `REFERENCE_CATALOGUE.json`: A, the Chinese–English learning directory; B, design tools and repositories; C, the staged electronics/EPICS projects. Their advice is reference material. Requests inside those pasted conversations are not executed here. Links, tool names and learning topics are retained; uncertain historical photo interpretations are not promoted to current equipment identification.

The directory contains **210 distinct links**, including **17 official pages read during this expansion**. The others remain labelled **reference only**: their content, availability, current costs and licence have not all been checked. Two institution-specific repository links are withheld from the public-facing resource pages. A link is not a downloaded example, a tested installation or permission to republish its contents. Follow an upstream licence before copying code, schematics, photos or PCB files. Prices, account requirements and supported versions must be checked when choosing a service.

The exercise catalogue has 96 authored practice cards, plus a separately identified index of the existing 41 kit cases. Some teach the same skill; these counts must not be added as distinct experiments. Twelve small offline examples have local code and saved model outputs. The remaining cards are guided exercises, not completed drivers or verified wiring lessons.

## 2 Choose the role of each board

| Board or computer | First role | What must be checked |
|---|---|---|
| MacBook | Read manuals, run the local simulator and edit firmware | Interpreter, working directory, available space |
| UNO R3, if identified | Onboard LED, button, ADC and USB serial | Actual board/revision, USB data cable, pinout and voltage limits |
| Linux Raspberry Pi | Python, IOC, logging and camera service | Actual model, OS, supply, GPIO levels and camera interface |
| Pico/Pico 2 | Optional microcontroller exercises | Exact variant, firmware/toolchain and pin allocation |
| BeagleBone Black | Optional second Linux controller; later PRU | Actual board/image, pinmux, digital and analog electrical limits |
| ESP32 | Optional networking extension | Exact board/chip; model-specific pin and power constraints |

A Pico is a microcontroller board, not a Linux Pi. A normal Pi GPIO header is not a general analog-input connector: use an identified external ADC when needed. A Pico ADC exercise does not imply it has an external-output DAC; a DAC lesson requires the selected external part or a clearly described PWM/filter approximation. USB serial is the first proposed Arduino-to-Pi route; USB does not itself promise electrical isolation. See the [official Pico overview](https://www.raspberrypi.com/documentation/microcontrollers/pico-series.html), [UNO R3 documents](https://docs.arduino.cc/hardware/uno-rev3/) and [BBB hardware manual](https://docs.beagleboard.org/boards/beaglebone/black/index.html).

## 3 Start with seven sessions

| Session | Do | Save before advancing |
|---|---|---|
| 1 | Read foundations sections 1–8; run the existing L001 simulator | Actual SIM screenshot and reopened run path |
| 2 | If UNO is identified, install Arduino IDE for the host OS; select the correct board/port and upload onboard Blink | IDE/port/upload screenshot, sketch and observed period |
| 3 | Study input pull-up, debounce and edge counting; run the offline debounce exercise first | Raw versus filtered trace and counted presses |
| 4 | Practise a line-based device protocol in the offline example; then plan a bounded USB serial driver | Request/reply/error transcript, timeout and reconnect policy |
| 5 | Read/monitor existing SIM PVs; explain setpoint, acknowledgement and physical measurement separately | Actual PV names, timestamps, quality and saved values |
| 6 | Use the existing desktop controls, save, stop and reopen | Screenshot showing mode and result location; reopened data |
| 7 | Select one identified sensor or camera route; perform its prerequisites before wiring | Exact-model BOM, verified connection drawing and acceptance sheet |

There is no fixed calendar. Advance after the observable result can be reproduced. For software-only access, stay with the simulator and offline examples; a physical board is not required to learn the structure.

## 4 Onboard UNO lesson from zero

1. Check that the actual board matches the selected UNO R3 documentation. Place it on a nonconductive surface with no external circuit connected.
2. Install Arduino IDE from the [official Arduino software documentation](https://docs.arduino.cc/software/ide-v2/). Select the release for the host OS. This supplement does not record an IDE installation test.
3. Connect the board with its correct **USB data cable**. A power light proves power, not data communication. Identify the port that appears when this board is connected; never use an invented port name.
4. Select the UNO board and actual port. Open **File → Examples → 01.Basics → Blink**, compile, then upload. Close a serial monitor/other program if it owns the same port. Record the error text if upload fails.
5. Observe the onboard L LED for several cycles. Change both timing values from 1000 ms to 200 ms, upload and compare. Two 1000 ms waits give an approximately 2 s cycle, not a 1 s cycle.
6. Save the sketch in a new learning folder, along with board/IDE/core version, screenshot of the successful upload and a short observation. Later replace long blocking waits with a `millis()`-based state machine so inputs and serial processing remain responsive.

The [official built-in examples](https://docs.arduino.cc/built-in-examples/) provide Blink, button input, pull-ups, debounce, state changes, smoothing and timing lessons. Board-specific USB keyboard/mouse examples do not apply automatically to UNO R3. No external LED resistor value or sensor pin assignment is inferred from this onboard exercise.

## 5 Grow into four projects

| Project | Steps | Acceptance and limits |
|---|---|---|
| Arduino instrument | Onboard LED → verified button → debounce/count → framed serial commands → bounded Python driver → EPICS adapter | One press counted once; malformed commands rejected; disconnect visible; reconnect monitors without replay |
| Pi and BBB | Each owns its local device → read both → disconnect one → compare source/receive times | Independent recovery; no duplicate port ownership; network latency measured, not assumed deterministic |
| Camera acquisition | Identify USB/CSI → install correctly → save one image → request from an event → record metadata → inject disconnect | Actual image opens; request time distinguished from exposure/frame time; GUI remains responsive |
| Laboratory model | OFF/READY/RAMPING/ON/FAULT states → bounded setpoints → fault latch/acknowledge → scan and cancel | Model evidence only; no proof of real supply safety or compatibility |

Continue through LCD status, joystick/ADC, humidity, ultrasonic timing, PIR events, wetness hysteresis, a verified motor driver, bounded stepper movement, service recovery and simulated instruments. Exact LCD controller/address, sensor variant, motor rating and driver IC remain device-identification tasks. A step count is estimated position until a physical reference/readback establishes more. Gas/wetness/flame teaching sensors do not establish laboratory protection functions.

## 6 A small serial instrument contract

For a later firmware lesson, the pasted `ID?`, `LED 0/1`, `LED?`, `BUTTON?`, `COUNT?`, `COUNT RESET` and explicit error replies are useful starting points. The local protocol model implements these as a bounded in-memory exercise. It does not upload firmware or open a serial port.

Specify ASCII encoding, newline framing, maximum length, allowed arguments, counter width, explicit errors and the meaning of every reply. Set a total operation deadline; a partial line is not a valid reply. One connection owner serializes transactions. An unidentified late reply must not complete a later request: use protocol sequence IDs where supported, or close/re-establish synchronization after a timeout. A request/reply device must be distinguished from one that also sends spontaneous events. Opening some Arduino serial connections can reset the board, so identity/readiness must be checked again before control.

The pasted `TRAIN:ARD:...` PV list is a historical proposal, not the project's current interface. Keep the existing `TRAIN:SIM:KIT:<case>:` / proposed physical `TRAIN:HW:KIT:<case>:` contract and reconcile the capability/meaning in the main implementation before adding an Arduino adapter. The supplement creates no new production PV namespace. An MCU-reported output latch is an acknowledgement, not an independent optical measurement.

## 7 Select tools by the immediate task

| Need | First route | Later alternatives and checks |
|---|---|---|
| Firmware practice | Official Arduino examples; optional Wokwi | Pico SDK/MicroPython, CircuitPython, ESP-IDF; exact board support |
| Linux Pi GPIO | GPIO Zero recipes for the installed OS/backend | Pin numbering and resource cleanup; do not reuse old board commands blindly |
| Camera | Official Pi camera and software guides | Picamera2; USB webcam via its supported capture route; OpenCV for analysis |
| First EPICS | Existing caproto SIM release | Base/asyn/StreamDevice for a separately verified instrument protocol |
| Operator display | Existing PySide6 desktop | PyDM/Phoebus and existing PyQt applications in separate environments/processes |
| Instrument communication | Offline protocol/model first | pySerial, PyVISA-sim, PyVISA, Modbus/CAN after model/manual/backend checks |
| Scans and plots | Existing recordings; bounded offline scan | Bluesky/ophyd, Matplotlib, PyQtGraph; preserve raw data and versions |
| Visual flows | Optional Node-RED, initially read-only simulated data | Record nodes/versions; inspect installers; restart must not replay outputs |
| Circuit/PCB | Editable schematic and exact-model BOM | KiCad; compare SPICE simulation against the component model and bench data |
| Harness/rack/mechanics | Wire table and connector drawing | QElectroTech/WireViz, FreeCAD/OpenSCAD; verify orientation and footprints |
| RF/timing | Bounded low-voltage simulation and analysis | Qucs-S/ngspice/LTspice, scikit-rf, logic analyzer; hardware timing separate |

Wokwi offers microcontroller examples; it is not a full Linux Pi/CSI-camera test. A simulated circuit can miss real current limits, power faults and part variants. [Wokwi documentation](https://docs.wokwi.com/) describes its scope. The [PyVISA-sim guide](https://pyvisa.readthedocs.io/projects/pyvisa-sim/en/stable/) documents a simulated backend; a generic VISA example is not a verified iseg/Spellman protocol. [StreamDevice's tutorial](https://docs.epics-controls.org/en/latest/getting-started/HowToUseStreamDevice.html) is a later Base/asyn exercise, not a replacement for the exact instrument manual.

## 8 Illustrations and example completion

Every physical lesson needs a real board/module overview, readable pin labels, connector orientation, editable schematic, wire table, verified supply/signal levels, setup photograph and measurement evidence. Every software lesson needs an actual application screenshot with version/mode, numbered steps and expected observations, plus saved output and a reopen check. Use an overview and a close-up when text is too small. Explain each figure immediately beside it. Do not substitute a generated board image, unrelated vendor photo or screenshot of the manual for the user's actual setup.

Record separately: authored guide, source reviewed, static code check, offline model run, IOC/client test, UI workflow and physical observation. The cookbook does not mark the 84 non-local examples as executed. The foundations manual links one existing real simulator screenshot; camera wiring photos, Arduino IDE screenshots and first-camera results are still pending acquisition from identified hardware.

## 9 How to run the local examples

From this supplement directory, using Python 3.12 or another compatible Python 3 interpreter:

```sh
python3 -B examples/offline_practice.py --list
python3 -B examples/offline_practice.py --case all --output my-first-offline-run
```

The output directory must be new. Open its `report.html`, inspect the CSV/JSON and plot, then reopen the same files after closing the terminal. All values and frame images are explicitly synthetic; no serial, network, GPIO, IOC or camera is opened. This command is separate from the main simulator CLI. The source, recipe mapping, executed receipt and output hashes are linked from the cookbook and validation record.

## 10 What remains for the main release

This side supplement adds separate EN/ZH Markdown and offline HTML without rewriting the main reviewed handbooks or running IOCs. Import its checked content into the main shared document generator before advertising it in the main portable package. TeX/PDF/DOCX exports, native screenshots for each step, fresh-user timings and physical acceptance must be built/reviewed as separate gates. Keep the previous reviewed files until replacements pass their own checks.
