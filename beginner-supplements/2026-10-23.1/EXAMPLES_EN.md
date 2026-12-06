# Practice cookbook

[Foundations](BASICS_EN.html) · [Learning route](LEARNING_PATH_EN.html) · [Exercises](EXAMPLES_EN.html) · [Resources](RESOURCES_EN.html) · [中文](EXAMPLES_ZH.html)

96 guided cards in eight groups; 12 have executable local offline models. The other 84 are **unexecuted guided exercises**. Existing kit lessons are indexed separately below; overlapping skills are not counted as new independent experiments. Physical wiring is not approved by a practice card.

![Synthetic trace produced by the local debounce example / 本地去抖例程生成的合成曲线](evidence/offline-20261023-r2/debounce.svg)

This plot is generated from the saved [CSV](evidence/offline-20261023-r2/debounce.csv) by [the example source](examples/offline_practice.py). Orange is raw logic, blue is the accepted state. Sample index is not a measured time axis; no physical button was measured. [Open all saved model results](evidence/offline-20261023-r2/report.html).

## Use every card in the same order

1. Read its prerequisites and linked source; identify the actual version/model.
2. Perform the stated action in simulation first, or prepare the verified physical procedure.
3. Compare the expected observation; record a normal and an invalid/fault case.
4. Save configuration, source version, logs/data, an actual screenshot or setup photo, and output path. Close and reopen the result.
5. Record the evidence class. Stop/release the owned resources; do not replay a saved output on reopening.

## F — Electrical and computer foundations

Foundations manual; calculations and drawings first.

Reading (see directory for individual review status): [Python 官方中文教程](https://docs.python.org/zh-cn/3/tutorial/) · [Git 官方中文书](https://git-scm.com/book/zh/v2) · [Python socket documentation—中文](https://docs.python.org/zh-cn/3/library/socket.html)

### F001 Identify the system

Draw client, IOC, backend, device and supply as separate boxes.

**Expected:** Every connection has a named purpose.

**Fault/inspection focus:** wrong unit, mirrored connector or missing reference.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### F002 Working directory

Locate a file using pwd, ls and a quoted path; explain relative paths.

**Expected:** The same file can be found again after reopening a terminal.

**Fault/inspection focus:** wrong unit, mirrored connector or missing reference.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### F003 Environment identity

Record the interpreter path/version and distinguish pip from python -m pip.

**Expected:** Package installation target is unambiguous.

**Fault/inspection focus:** wrong unit, mirrored connector or missing reference.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### F004 LED resistor calculation

Compare estimated current for four resistor values under stated assumptions.

**Expected:** 680 ohm gives about 1.912 mA for the stated 1.3 V drop.

**Fault/inspection focus:** wrong unit, mirrored connector or missing reference.

**Evidence:** local offline model executed; see [receipt](evidence/offline-20261023-r2/receipt.json), [CSV](evidence/offline-20261023-r2/ohms.csv), [JSON](evidence/offline-20261023-r2/ohms.json).

```sh
python3 -B examples/offline_practice.py --case ohms --output my-ohms-run
```

### F005 Ground and return

Label signal reference, supply return, chassis and protective earth on a conceptual drawing.

**Expected:** No automatic instruction to join isolated references.

**Fault/inspection focus:** wrong unit, mirrored connector or missing reference.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### F006 Supply versus signal

Make separate supply-range and I/O-level columns for an identified module.

**Expected:** A 5 V supply label is not accepted as 5 V GPIO tolerance.

**Fault/inspection focus:** wrong unit, mirrored connector or missing reference.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### F007 Connector orientation

Draw pin 1, contact side and viewing direction for a verified connector.

**Expected:** A mirrored plug cannot silently reverse the wire table.

**Fault/inspection focus:** wrong unit, mirrored connector or missing reference.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### F008 Breadboard continuity

With power removed, map rails and strip connections using the meter's continuity mode.

**Expected:** Split rails and unconnected strips are documented.

**Fault/inspection focus:** wrong unit, mirrored connector or missing reference.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### F009 Units and prefixes

Convert 2 mA, 500 microseconds and 2 kHz; keep units in every calculation.

**Expected:** A factor-of-1000 mistake is detectable.

**Fault/inspection focus:** wrong unit, mirrored connector or missing reference.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### F010 Binary and hexadecimal

Convert a byte between decimal, binary and hex; label each bit.

**Expected:** Bit masks and byte values remain distinct concepts.

**Fault/inspection focus:** wrong unit, mirrored connector or missing reference.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### F011 Datasheet reading

Find recommended operating conditions, absolute limits and pin function tables.

**Expected:** An absolute maximum is not used as an operating target.

**Fault/inspection focus:** wrong unit, mirrored connector or missing reference.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### F012 Measure voltage correctly

Plan a parallel voltage measurement with correct mode, range, leads and reference.

**Expected:** No current-mode short is introduced across a supply.

**Fault/inspection focus:** wrong unit, mirrored connector or missing reference.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

## A — Arduino and firmware

Identify the exact UNO/board and USB cable; onboard lesson before external wiring.

Reading (see directory for individual review status): [Arduino built-in examples](https://docs.arduino.cc/built-in-examples/) · [Arduino UNO R3 documentation](https://docs.arduino.cc/hardware/uno-rev3/) · [Wokwi documentation](https://docs.wokwi.com/)

### A001 Onboard Blink

Compile and upload Blink to the identified board; compare two periods.

**Expected:** Upload evidence and observed complete cycle are saved.

**Fault/inspection focus:** bouncing input, invalid argument or incomplete serial frame.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### A002 Input pull-up

Read a verified switch using an internal pull-up and document active-low meaning.

**Expected:** Released and pressed states are explained electrically.

**Fault/inspection focus:** bouncing input, invalid argument or incomplete serial frame.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### A003 Debounced edge count

Compare raw bouncing samples against a three-sample stable filter.

**Expected:** The supplied sequence produces two accepted presses.

**Fault/inspection focus:** bouncing input, invalid argument or incomplete serial frame.

**Evidence:** local offline model executed; see [receipt](evidence/offline-20261023-r2/receipt.json), [CSV](evidence/offline-20261023-r2/debounce.csv), [JSON](evidence/offline-20261023-r2/debounce.json).

```sh
python3 -B examples/offline_practice.py --case debounce --output my-debounce-run
```

### A004 Responsive timing

Replace long delay-based blinking with a millis-based state machine.

**Expected:** Button and serial handling continue during blinking.

**Fault/inspection focus:** bouncing input, invalid argument or incomplete serial frame.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### A005 Integer wraparound

Review elapsed-time subtraction across an unsigned timer wrap.

**Expected:** A wrap does not create a huge blocking wait.

**Fault/inspection focus:** bouncing input, invalid argument or incomplete serial frame.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### A006 Serial framing

Compare LF, CRLF, incomplete messages and multiple messages in one read.

**Expected:** Only complete bounded messages reach command parsing.

**Fault/inspection focus:** bouncing input, invalid argument or incomplete serial frame.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### A007 ADC endpoint scaling

Convert assumed 10-bit codes using a declared endpoint-scale convention.

**Expected:** 0 and 1023 map to 0 and 3.3 V; invalid codes fail.

**Fault/inspection focus:** bouncing input, invalid argument or incomplete serial frame.

**Evidence:** local offline model executed; see [receipt](evidence/offline-20261023-r2/receipt.json), [CSV](evidence/offline-20261023-r2/adc.csv), [JSON](evidence/offline-20261023-r2/adc.json).

```sh
python3 -B examples/offline_practice.py --case adc --output my-adc-run
```

### A008 Smoothing and lag

Apply a three-point moving mean to a noisy step.

**Expected:** Noise and response delay are considered together.

**Fault/inspection focus:** bouncing input, invalid argument or incomplete serial frame.

**Evidence:** local offline model executed; see [receipt](evidence/offline-20261023-r2/receipt.json), [CSV](evidence/offline-20261023-r2/smoothing.csv), [JSON](evidence/offline-20261023-r2/smoothing.json).

```sh
python3 -B examples/offline_practice.py --case smoothing --output my-smoothing-run
```

### A009 Two-channel joystick

After identification, log both ADC channels and establish a neutral deadband.

**Expected:** Raw codes and scaled coordinates are both retained.

**Fault/inspection focus:** bouncing input, invalid argument or incomplete serial frame.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### A010 PWM timing

Calculate high time for 2 kHz at 0, 25, 50, 75 and 100 percent duty.

**Expected:** 25 percent corresponds to 0.125 ms; invalid duty is rejected.

**Fault/inspection focus:** bouncing input, invalid argument or incomplete serial frame.

**Evidence:** local offline model executed; see [receipt](evidence/offline-20261023-r2/receipt.json), [CSV](evidence/offline-20261023-r2/pwm.csv), [JSON](evidence/offline-20261023-r2/pwm.json).

```sh
python3 -B examples/offline_practice.py --case pwm --output my-pwm-run
```

### A011 LCD status display

Identify controller/address and display status plus a stale-data indicator.

**Expected:** Display success does not imply sensor freshness.

**Fault/inspection focus:** bouncing input, invalid argument or incomplete serial frame.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### A012 Small instrument protocol

Send valid, malformed, oversized and incomplete messages to the local model.

**Expected:** Invalid requests return errors without changing the LED latch.

**Fault/inspection focus:** bouncing input, invalid argument or incomplete serial frame.

**Evidence:** local offline model executed; see [receipt](evidence/offline-20261023-r2/receipt.json), [CSV](evidence/offline-20261023-r2/protocol.csv), [JSON](evidence/offline-20261023-r2/protocol.json).

```sh
python3 -B examples/offline_practice.py --case protocol --output my-protocol-run
```

## P — Pi, Pico and BeagleBone

Exact board, image and electrical limits; optional routes, no board assumed present.

Reading (see directory for individual review status): [GPIO Zero basic recipes](https://gpiozero.readthedocs.io/en/stable/recipes.html) · [Node-RED on Raspberry Pi](https://nodered.org/docs/getting-started/raspberrypi) · [raspberrypi/pico-examples](https://github.com/raspberrypi/pico-examples)

### P001 Pi OS identity

Record board model, OS release, architecture and supply specification.

**Expected:** Linux Pi and Pico are not confused.

**Fault/inspection focus:** wrong board variant, pin scheme or resource owner.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### P002 OS imaging checklist

Identify the destination storage before following the official Imager procedure.

**Expected:** No unrelated disk is selected for erasure.

**Fault/inspection focus:** wrong board variant, pin scheme or resource owner.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### P003 SSH first login

Configure access on the identified Pi and record the host identity privately.

**Expected:** No password or private host address appears in public screenshots.

**Fault/inspection focus:** wrong board variant, pin scheme or resource owner.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### P004 GPIO numbering

Translate one verified physical pin to BCM and label the connector view.

**Expected:** A physical number is never silently used as BCM.

**Fault/inspection focus:** wrong board variant, pin scheme or resource owner.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### P005 GPIO resource lifecycle

Plan one owner, startup input state, bounded output and cleanup.

**Expected:** Restart does not replay output commands.

**Fault/inspection focus:** wrong board variant, pin scheme or resource owner.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### P006 External ADC on Pi

Choose a documented ADC and verify supply, bus and input range separately.

**Expected:** The Pi GPIO header is not treated as an analog input.

**Fault/inspection focus:** wrong board variant, pin scheme or resource owner.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### P007 Pico MicroPython Blink

Use the exact Pico variant's official firmware and onboard LED recipe.

**Expected:** Wireless/non-wireless LED differences are checked.

**Fault/inspection focus:** wrong board variant, pin scheme or resource owner.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### P008 Pico ADC and external DAC

Read the official ADC example; separately select and document an external DAC.

**Expected:** ADC capability is not mistaken for a general analog output.

**Fault/inspection focus:** wrong board variant, pin scheme or resource owner.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### P009 Pico PIO timing

Study a bounded official PIO pulse example and its clock/pin allocation.

**Expected:** Firmware timing is measured independently of Linux scheduling.

**Fault/inspection focus:** wrong board variant, pin scheme or resource owner.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### P010 BBB local I/O

Check board image, pinmux and per-pin electrical limits before a local lesson.

**Expected:** Analog and digital ranges are not assumed identical.

**Fault/inspection focus:** wrong board variant, pin scheme or resource owner.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### P011 BBB second IOC

Design two device owners and monitor both without duplicate hardware ownership.

**Expected:** One IOC can disconnect without hiding the other's status.

**Fault/inspection focus:** wrong board variant, pin scheme or resource owner.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### P012 PRU pulse comparison

Follow the PRU cookbook with verified pinmux; compare measured jitter classes.

**Expected:** No promise of hard timing is inferred from an EPICS update.

**Fault/inspection focus:** wrong board variant, pin scheme or resource owner.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

## C — Cameras and images

Read foundations camera chapters; identify camera, Pi and both cable ends.

Reading (see directory for individual review status): [Camera software documentation](https://www.raspberrypi.com/documentation/computers/camera_software.html) · [Official camera installation](https://www.raspberrypi.com/documentation/accessories/camera.html) · [Picamera2 source and examples](https://github.com/raspberrypi/picamera2)

### C001 Identify CSI or USB

Photograph model labels and identify the camera interface before choosing software.

**Expected:** A USB webcam is not assumed to use Picamera2.

**Fault/inspection focus:** missing camera, failed save or stale frame.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### C002 CSI cable orientation

Compare both connectors against the exact-model official installation drawing.

**Expected:** Contact side, pitch and pin count are recorded with power disconnected.

**Fault/inspection focus:** missing camera, failed save or stale frame.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### C003 List cameras

Use the modern rpicam camera-list step on the identified supported Pi OS.

**Expected:** Sensor identity is captured; an empty list remains a fault.

**Fault/inspection focus:** missing camera, failed save or stale frame.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### C004 First still image

Save one image and open it to inspect focus, brightness and framing.

**Expected:** A successful exit alone is not image acceptance.

**Fault/inspection focus:** missing camera, failed save or stale frame.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### C005 Headless capture

Distinguish capture success from preview display availability over SSH.

**Expected:** Missing preview does not automatically mean missing camera.

**Fault/inspection focus:** missing camera, failed save or stale frame.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### C006 Exposure and gain

Compare controlled illumination with recorded exposure/gain settings.

**Expected:** Brightness changes are not confused with target changes.

**Fault/inspection focus:** missing camera, failed save or stale frame.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### C007 Image timing metadata

Compare synthetic request, exposure and receive times plus frame ID.

**Expected:** Request time differs from exposure time and is labelled correctly.

**Fault/inspection focus:** missing camera, failed save or stale frame.

**Evidence:** local offline model executed; see [receipt](evidence/offline-20261023-r2/receipt.json), [CSV](evidence/offline-20261023-r2/camera_metadata.csv), [JSON](evidence/offline-20261023-r2/camera_metadata.json).

```sh
python3 -B examples/offline_practice.py --case camera_metadata --output my-camera_metadata-run
```

### C008 Event-associated image

Associate one event identifier with an image path and acquisition outcome.

**Expected:** The association survives reopen without assuming exact simultaneity.

**Fault/inspection focus:** missing camera, failed save or stale frame.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### C009 Bounded image queue

Specify queue size, busy behavior and dropped-request reporting.

**Expected:** Repeated button presses cannot create an unlimited queue.

**Fault/inspection focus:** missing camera, failed save or stale frame.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### C010 Camera disconnect

Plan a disconnect test that reports a fault while the GUI remains responsive.

**Expected:** Old thumbnails are labelled stale.

**Fault/inspection focus:** missing camera, failed save or stale frame.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### C011 ROI statistics

Calculate mean and saturation fraction in a fixed image region.

**Expected:** ROI coordinates, dtype and image scaling are stored.

**Fault/inspection focus:** missing camera, failed save or stale frame.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### C012 Image provenance

Record checksum, camera identity, settings, raw path and derived-image generator.

**Expected:** A processed image can be traced back to its original.

**Fault/inspection focus:** missing camera, failed save or stale frame.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

## E — EPICS and operator interfaces

Use the existing SIM profile; no physical IOC is created by these cards.

Reading (see directory for individual review status): [StreamDevice tutorial](https://docs.epics-controls.org/en/latest/getting-started/HowToUseStreamDevice.html) · [EPICS system introduction](https://docs.epics-controls.org/en/latest/getting-started/EPICS_Intro.html) · [caproto 1.2.0 documentation](https://caproto.github.io/caproto/v1.2.0/)

### E001 PV and IOC vocabulary

Identify one IOC, client, PV and backend in the local learning release.

**Expected:** A PV is a named interface, not a wire or a driver by itself.

**Fault/inspection focus:** stale source, disconnect, late reply or duplicate instance.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### E002 Read and monitor

Read one SIM PV, then monitor changes using the release's documented client route.

**Expected:** Actual namespace, discovery profile and update time are saved.

**Fault/inspection focus:** stale source, disconnect, late reply or duplicate instance.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### E003 Requested and accepted

Compare the kit request value against backend acknowledgement and physical evidence class.

**Expected:** Acknowledgement is not labelled independent measurement.

**Fault/inspection focus:** stale source, disconnect, late reply or duplicate instance.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### E004 Units and limits

Find a PV's units, allowed range and invalid-write behavior in the catalogue.

**Expected:** Out-of-range requests have visible outcomes.

**Fault/inspection focus:** stale source, disconnect, late reply or duplicate instance.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### E005 Freshness and quality

Keep a synthetic value constant while its age crosses a freshness threshold.

**Expected:** The unchanged number becomes STALE after the threshold.

**Fault/inspection focus:** stale source, disconnect, late reply or duplicate instance.

**Evidence:** local offline model executed; see [receipt](evidence/offline-20261023-r2/receipt.json), [CSV](evidence/offline-20261023-r2/stale.csv), [JSON](evidence/offline-20261023-r2/stale.json).

```sh
python3 -B examples/offline_practice.py --case stale --output my-stale-run
```

### E006 Duplicate instance

Read the existing port-ownership diagnostic and choose one training IOC owner.

**Expected:** The conflict is resolved without changing to hardware mode.

**Fault/inspection focus:** stale source, disconnect, late reply or duplicate instance.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### E007 Disconnect and reconnect

Use the documented SIM fault workflow and observe monitoring recovery.

**Expected:** Reconnection does not replay an enable or motion command.

**Fault/inspection focus:** stale source, disconnect, late reply or duplicate instance.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### E008 Late reply fencing

Feed old-sequence and old-session replies into a tagged-request model.

**Expected:** Only the current generation/sequence pair is accepted.

**Fault/inspection focus:** stale source, disconnect, late reply or duplicate instance.

**Evidence:** local offline model executed; see [receipt](evidence/offline-20261023-r2/receipt.json), [CSV](evidence/offline-20261023-r2/late_reply.csv), [JSON](evidence/offline-20261023-r2/late_reply.json).

```sh
python3 -B examples/offline_practice.py --case late_reply --output my-late_reply-run
```

### E009 Operator panel layout

Locate mode, start, enable, stop, quality and output location in a real screenshot.

**Expected:** A new user can point to each control and its effect.

**Fault/inspection focus:** stale source, disconnect, late reply or duplicate instance.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### E010 Save and reopen

Save a new SIM run, close its view and reopen the bundle read-only.

**Expected:** Reopen produces no device command.

**Fault/inspection focus:** stale source, disconnect, late reply or duplicate instance.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### E011 Base record comparison

Study a separate soft record after a verified EPICS Base installation.

**Expected:** Base tools and caproto package commands are distinguished.

**Fault/inspection focus:** stale source, disconnect, late reply or duplicate instance.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### E012 StreamDevice comparison

Map a documented teaching protocol into a separate Base/asyn/StreamDevice exercise.

**Expected:** No real instrument is addressed by copied tutorial endpoints.

**Fault/inspection focus:** stale source, disconnect, late reply or duplicate instance.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

## I — Instrument and acquisition models

Model first; physical commands need exact manufacturer/model/protocol verification.

Reading (see directory for individual review status): [pyvisa.readthedocs.io](https://pyvisa.readthedocs.io/projects/pyvisa-sim/en/stable/) · [pySerial bounded reads and line endings](https://pyserial.readthedocs.io/en/latest/shortintro.html) · [InputPullupSerial](https://docs.arduino.cc/built-in-examples/digital/InputPullupSerial/)

### I001 Instrument identity

Find exact model, interface option and programming manual before defining commands.

**Expected:** A vendor family name is not treated as a complete driver specification.

**Fault/inspection focus:** unsupported command, timeout or out-of-range request.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### I002 Ramp and fault model

Run a finite synthetic ramp and inject a latched fault after completion.

**Expected:** State distinguishes RAMPING, ON and FAULT.

**Fault/inspection focus:** unsupported command, timeout or out-of-range request.

**Evidence:** local offline model executed; see [receipt](evidence/offline-20261023-r2/receipt.json), [CSV](evidence/offline-20261023-r2/ramp.csv), [JSON](evidence/offline-20261023-r2/ramp.json).

```sh
python3 -B examples/offline_practice.py --case ramp --output my-ramp-run
```

### I003 PyVISA-sim session

In a separate environment, select an explicit simulated backend and read identity.

**Expected:** No default backend silently opens a physical instrument.

**Fault/inspection focus:** unsupported command, timeout or out-of-range request.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### I004 SCPI framing

Document termination, query/response rules and timeout for one selected simulator.

**Expected:** Command dialect is not generalized across all supplies.

**Fault/inspection focus:** unsupported command, timeout or out-of-range request.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### I005 Capability differences

Compare models with and without an output-enable command.

**Expected:** Unsupported operations are explicit.

**Fault/inspection focus:** unsupported command, timeout or out-of-range request.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### I006 Modbus map worksheet

Record function code, register convention, word order and scale without sending requests.

**Expected:** A generic address is not claimed to be a WAGO process image.

**Fault/inspection focus:** unsupported command, timeout or out-of-range request.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### I007 CAN and SNMP identity

List required node/OID, bitrate/network and model-specific access permissions.

**Expected:** No broadcast write or guessed command is issued.

**Fault/inspection focus:** unsupported command, timeout or out-of-range request.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### I008 Finite cancelled scan

Run a synthetic scan that cancels before point six.

**Expected:** Exactly six earlier points are preserved and no later point runs.

**Fault/inspection focus:** unsupported command, timeout or out-of-range request.

**Evidence:** local offline model executed; see [receipt](evidence/offline-20261023-r2/receipt.json), [CSV](evidence/offline-20261023-r2/scan.csv), [JSON](evidence/offline-20261023-r2/scan.json).

```sh
python3 -B examples/offline_practice.py --case scan --output my-scan-run
```

### I009 Ultrasonic timeout

Model no-echo and valid pulse durations before verified physical wiring.

**Expected:** Timeout becomes invalid data, not zero distance.

**Fault/inspection focus:** unsupported command, timeout or out-of-range request.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### I010 Wetness hysteresis

Choose separate enter/exit thresholds and test a noisy synthetic trace.

**Expected:** Alarm does not toggle on every threshold crossing.

**Fault/inspection focus:** unsupported command, timeout or out-of-range request.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### I011 Motion state estimate

Plan finite steps, software limits, timeout and a measured reference.

**Expected:** Step count is labelled estimated position until independently verified.

**Fault/inspection focus:** unsupported command, timeout or out-of-range request.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### I012 Acquisition file handoff

Keep raw waveform/event files separate and publish status plus immutable references.

**Expected:** A PV scalar summary does not replace the raw acquisition format.

**Fault/inspection focus:** unsupported command, timeout or out-of-range request.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

## W — Data, software and operation

Use saved synthetic data; publishing and service installation are separate actions.

Reading (see directory for individual review status): [Qt for Python tutorials](https://doc.qt.io/qtforpython-6/tutorials/index.html) · [PyQtGraph](https://www.pyqtgraph.org/) · [Node-RED documentation](https://nodered.org/docs/)

### W001 CSV and JSON

Open the same saved example in both formats and compare types and units.

**Expected:** Headers, units and missing values are explicit.

**Fault/inspection focus:** missing unit, type conversion or inaccessible result path.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### W002 Time semantics

Label source time, receive time, UTC wall clock and monotonic elapsed time.

**Expected:** Clock synchronization is not inferred from similar timestamps.

**Fault/inspection focus:** missing unit, type conversion or inaccessible result path.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### W003 Calibration version

Retain raw values and save the calibration coefficients/version separately.

**Expected:** Changing calibration does not overwrite raw measurements.

**Fault/inspection focus:** missing unit, type conversion or inaccessible result path.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### W004 Uncertainty budget

List repeatability, reference, resolution and model contributions with units.

**Expected:** Fit precision is not automatically instrument accuracy.

**Fault/inspection focus:** missing unit, type conversion or inaccessible result path.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### W005 Sampling and aliasing

Compare sampled versions of a synthetic waveform at several rates.

**Expected:** A smooth plot is not accepted as proof that fast signals were resolved.

**Fault/inspection focus:** missing unit, type conversion or inaccessible result path.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### W006 Exact event identifiers

Round-trip decimal identifiers around 2^53 and near the uint64 limit.

**Expected:** Decimal strings preserve IDs that binary64 cannot exactly store.

**Fault/inspection focus:** missing unit, type conversion or inaccessible result path.

**Evidence:** local offline model executed; see [receipt](evidence/offline-20261023-r2/receipt.json), [CSV](evidence/offline-20261023-r2/event_ids.csv), [JSON](evidence/offline-20261023-r2/event_ids.json).

```sh
python3 -B examples/offline_practice.py --case event_ids --output my-event_ids-run
```

### W007 Logging without secrets

Record errors and versions while redacting credentials/private endpoints from shared evidence.

**Expected:** A diagnostic log remains useful without exposing account details.

**Fault/inspection focus:** missing unit, type conversion or inaccessible result path.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### W008 Configuration provenance

Hash the active configuration and store it beside a run.

**Expected:** The settings behind a plot can be recovered.

**Fault/inspection focus:** missing unit, type conversion or inaccessible result path.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### W009 Git local history

Practise a local diff and commit in a separate training repository.

**Expected:** Code and wiring changes have readable history; no push is implied.

**Fault/inspection focus:** missing unit, type conversion or inaccessible result path.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### W010 Node-RED read-only flow

Design a read-only simulated value-to-log flow before output control.

**Expected:** Deploy/restart cannot replay an energizing action.

**Fault/inspection focus:** missing unit, type conversion or inaccessible result path.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### W011 Service and timer roles

Compare a continuously running IOC service with a short reporting job.

**Expected:** Scheduling is not used for precise experimental pulse timing.

**Fault/inspection focus:** missing unit, type conversion or inaccessible result path.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### W012 Friend handoff

Follow open, environment check, lesson, run, save, stop and reopen on a clean setup.

**Expected:** Time and failures are measured; untested platforms stay labelled.

**Fault/inspection focus:** missing unit, type conversion or inaccessible result path.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

## D — Drawing, PCB, circuits and RF

Draw/simulate first; component, electrical and mechanical review precedes fabrication.

Reading (see directory for individual review status): [KiCad documentation](https://docs.kicad.org/) · [KiCad 中文文档](https://docs.kicad.org/9.0/zh/) · [KiCad source on GitLab](https://gitlab.com/kicad/code/kicad)

### D001 Editable schematic

Draw a low-voltage teaching circuit with power, reference and net labels.

**Expected:** Editable source and exported figure remain linked.

**Fault/inspection focus:** wrong footprint, connector orientation or invalid model assumption.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### D002 BOM and footprint

Compare exact part number, symbol pin numbers and footprint dimensions.

**Expected:** A visually similar library model is not accepted without checking.

**Fault/inspection focus:** wrong footprint, connector orientation or invalid model assumption.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### D003 Electrical rule checks

Run schematic checks and explain each intentional exception.

**Expected:** A clean rule check is not claimed as physical validation.

**Fault/inspection focus:** wrong footprint, connector orientation or invalid model assumption.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### D004 Connector test points

Label accessible test points, pin 1 and mating connector in the design.

**Expected:** Measurements can be reproduced without guessing a pad.

**Fault/inspection focus:** wrong footprint, connector orientation or invalid model assumption.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### D005 Harness and terminals

Create a wire table and connector drawing with both endpoint references.

**Expected:** Wire colour is supplementary, never the only identification.

**Fault/inspection focus:** wrong footprint, connector orientation or invalid model assumption.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### D006 Enclosure fit

Compare a simple mechanical model against actual connector clearances.

**Expected:** Cable bend and mounting access are documented.

**Fault/inspection focus:** wrong footprint, connector orientation or invalid model assumption.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### D007 RC step model

Simulate an RC step with declared R, C and initial condition.

**Expected:** Time constant and measurement assumptions are stated.

**Fault/inspection focus:** wrong footprint, connector orientation or invalid model assumption.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### D008 MOSFET driver concept

Draw a verified low-voltage load driver with gate reference and protection paths.

**Expected:** A motor is not connected directly to GPIO.

**Fault/inspection focus:** wrong footprint, connector orientation or invalid model assumption.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### D009 Op-amp limits

Compare an amplifier model with supply, common-mode and output swing specifications.

**Expected:** A mathematically valid gain does not imply reachable output.

**Fault/inspection focus:** wrong footprint, connector orientation or invalid model assumption.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### D010 RF network analysis

Study a documented S-parameter dataset with impedance and frequency units.

**Expected:** Magnitude conventions and calibration plane are explicit.

**Fault/inspection focus:** wrong footprint, connector orientation or invalid model assumption.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### D011 Logic analyzer decode

Capture only a verified voltage-compatible low-energy bus and record decoder settings.

**Expected:** A decode result is checked against raw transitions.

**Fault/inspection focus:** wrong footprint, connector orientation or invalid model assumption.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

### D012 Manufacturing release

Prepare schematic, BOM, layout, drawings and revision checks without ordering or publishing.

**Expected:** Simulation, fabrication and bench acceptance remain separate gates.

**Fault/inspection focus:** wrong footprint, connector orientation or invalid model assumption.

**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.

## Existing 41 kit lessons

These links reuse the current release. They do not add hardware evidence. Case 3 remains an inventory gap; 9-1 and 9-2 are separate supplied cases. L001 combines 1 and 6. The source catalogue remains authoritative for names and PVs.

| Case / 案例 | Lesson / 课程 | Connection verification / 接线核对 |
|---|---|---|
| 1 | [Dual-colour LED](../../releases/2026-10-23.1/site/lesson-1_en.html) | Verify common-anode/cathode, series resistors, polarity and logic current; treat pins as one lesson profile. |
| 2 | [RGB LED](../../releases/2026-10-23.1/site/lesson-2_en.html) | Verify channel order and common terminal; do not assume case 37 uses the same RGB profile. |
| 4 | [Relay](../../releases/2026-10-23.1/site/lesson-4_en.html) | Verify input polarity, coil/driver supply, isolation and COM/NO/NC; first physical exercise uses an isolated low-energy load. |
| 5 | [Laser module output](../../releases/2026-10-23.1/site/lesson-5_en.html) | Identify exact emitter module, rating, polarity and driver; verify a contained demonstration arrangement before enabling. |
| 6 | [Push button](../../releases/2026-10-23.1/site/lesson-6_en.html) | Verify module signal polarity, pull-up/down, supply and indicator resistors; reserve all three pins. |
| 7 | [Tilt switch](../../releases/2026-10-23.1/site/lesson-7_en.html) | Verify module signal polarity, pull-up/down, supply and indicator resistors; reserve all three pins. |
| 8 | [Vibration switch](../../releases/2026-10-23.1/site/lesson-8_en.html) | Verify module signal polarity, pull-up/down, supply and indicator resistors; reserve all three pins. |
| 9-1 | [Active buzzer](../../releases/2026-10-23.1/site/lesson-9-1_en.html) | Confirm active buzzer, active-low trigger and module driver current; distinguish from passive buzzer. |
| 9-2 | [Passive tonal buzzer](../../releases/2026-10-23.1/site/lesson-9-2_en.html) | Verify passive transducer, required driver and supported tone range; source frequencies are examples, not device limits. |
| 10 | [Reed switch](../../releases/2026-10-23.1/site/lesson-10_en.html) | Verify module signal polarity, pull-up/down, supply and indicator resistors; reserve all three pins. |
| 11 | [U-slot photoelectric switch](../../releases/2026-10-23.1/site/lesson-11_en.html) | Verify module signal polarity, pull-up/down, supply and indicator resistors; reserve all three pins. |
| 12 | [ADC conversion module](../../releases/2026-10-23.1/site/lesson-12_en.html) | Verify exact analog module, supply/output swing, ADC reference and shared SPI/chip-select; allocate channels instead of reusing ch0 across simultaneous lessons. |
| 13 | [Rain detector](../../releases/2026-10-23.1/site/lesson-13_en.html) | Verify exact analog module, supply/output swing, ADC reference and shared SPI/chip-select; allocate channels instead of reusing ch0 across simultaneous lessons. |
| 14 | [PS2 joystick](../../releases/2026-10-23.1/site/lesson-14_en.html) | Verify exact analog module, supply/output swing, ADC reference and shared SPI/chip-select; allocate channels instead of reusing ch0 across simultaneous lessons. |
| 15 | [Potentiometer](../../releases/2026-10-23.1/site/lesson-15_en.html) | Verify exact analog module, supply/output swing, ADC reference and shared SPI/chip-select; allocate channels instead of reusing ch0 across simultaneous lessons. |
| 16 | [Analog Hall sensor](../../releases/2026-10-23.1/site/lesson-16_en.html) | Verify exact analog module, supply/output swing, ADC reference and shared SPI/chip-select; allocate channels instead of reusing ch0 across simultaneous lessons. |
| 17 | [Analog temperature / thermistor](../../releases/2026-10-23.1/site/lesson-17_en.html) | Verify exact analog module, supply/output swing, ADC reference and shared SPI/chip-select; allocate channels instead of reusing ch0 across simultaneous lessons. |
| 18 | [Sound sensor](../../releases/2026-10-23.1/site/lesson-18_en.html) | Verify exact analog module, supply/output swing, ADC reference and shared SPI/chip-select; allocate channels instead of reusing ch0 across simultaneous lessons. |
| 19 | [Photoresistor](../../releases/2026-10-23.1/site/lesson-19_en.html) | Verify exact analog module, supply/output swing, ADC reference and shared SPI/chip-select; allocate channels instead of reusing ch0 across simultaneous lessons. |
| 20 | [Flame detector teaching input](../../releases/2026-10-23.1/site/lesson-20_en.html) | Verify exact analog module, supply/output swing, ADC reference and shared SPI/chip-select; allocate channels instead of reusing ch0 across simultaneous lessons. |
| 21 | [Smoke / gas module teaching input](../../releases/2026-10-23.1/site/lesson-21_en.html) | Verify exact analog module, supply/output swing, ADC reference and shared SPI/chip-select; allocate channels instead of reusing ch0 across simultaneous lessons. |
| 22 | [IR remote decoding and RGB](../../releases/2026-10-23.1/site/lesson-22_en.html) | Identify receiver model/pin/interface and keymap; verify RGB polarity; do not import host /etc paths. |
| 23 | [Touch switch](../../releases/2026-10-23.1/site/lesson-23_en.html) | Verify module signal polarity, pull-up/down, supply and indicator resistors; reserve all three pins. |
| 24 | [Ultrasonic range](../../releases/2026-10-23.1/site/lesson-24_en.html) | Verify exact sensor and echo voltage compatibility/level shifting; timing acquisition belongs on the Pi/device side. |
| 25 | [DS18B20 temperature](../../releases/2026-10-23.1/site/lesson-25_en.html) | Verify sensor type, parasite/externally powered topology, pull-up and explicitly selected unique sensor ID; GPIO overlay pin not given by notebook. |
| 26 | [Rotary encoder](../../releases/2026-10-23.1/site/lesson-26_en.html) | Verify A/B/SW polarity, pull-ups and steps-per-detent; reserve pins; do not assume default max_steps is unlimited. |
| 27 | [DHT11 temperature/humidity](../../releases/2026-10-23.1/site/lesson-27_en.html) | Verify DHT11 identity, supply/logic, pull-up and library timing support on exact Pi/OS. |
| 28 | [IR obstacle switch](../../releases/2026-10-23.1/site/lesson-28_en.html) | Verify optical threshold, signal polarity, supply and response to target reflectivity. |
| 29 | [I2C LCD1602](../../releases/2026-10-23.1/site/lesson-29_en.html) | Verify backpack chip/address/voltage, pull-up rail, LCD contrast and character ROM; do not assume Chinese glyph support. |
| 30 | [BMP280 pressure/temperature](../../releases/2026-10-23.1/site/lesson-30_en.html) | Verify BMP280 rather than BME280, address strap, bus voltage and pressure-port condition. |
| 31 | [MPU6050 acceleration/gyro](../../releases/2026-10-23.1/site/lesson-31_en.html) | Verify address, axis orientation, full-scale configuration and dependency unit conversion; resolve address0x68 conflict with DS1307 before combined use. |
| 32 | [DS1307 real-time clock](../../releases/2026-10-23.1/site/lesson-32_en.html) | Verify backup cell/module, pull-up voltage and timezone convention; resolve MPU6050 address0x68 conflict. |
| 33 | [Line-tracking switch](../../releases/2026-10-23.1/site/lesson-33_en.html) | Verify black/white mapping at actual height and illumination; no universal colour polarity. |
| 34 | [UART RFID reader](../../releases/2026-10-23.1/site/lesson-34_en.html) | Verify actual reader model/protocol and TTL versus RS232 levels; confirm Pi4 UART mapping and console ownership, not Pi5 comment alone. |
| 35 | [DC motor / fan](../../releases/2026-10-23.1/site/lesson-35_en.html) | Verify driver topology, motor/supply rating, common ground, protection, enable polarity and reversal behavior; GPIO cannot drive the motor directly. |
| 36 | [Geared stepper motor](../../releases/2026-10-23.1/site/lesson-36_en.html) | Verify motor/driver, coil order, gearing and achievable step rate; separately define stop coil-hold/de-energize policy; add limits/home only with actual hardware. |
| 37 | [PIR motion indicator](../../releases/2026-10-23.1/site/lesson-37_en.html) | Verify PIR supply/logic, warm-up, retrigger and sensitivity; its RGB pins differ from case2. |
| 38 | [MAX30102 optical pulse teaching sensor](../../releases/2026-10-23.1/site/lesson-38_en.html) | Resolve exact chip/model, power/logic and sample-rate/averaging correspondence; LED register limits need model-specific approval. |
| 39 | [VL53L0X ToF range](../../releases/2026-10-23.1/site/lesson-39_en.html) | Verify module identity, bus voltage, dependency default address, XSHUT/address-change support and optical target constraints. |
| 40 | [Two HT16K33 16x8 matrix backpacks](../../releases/2026-10-23.1/site/lesson-40_en.html) | Verify two-board geometry/orientation, both addresses, voltage and current; identify image assets/licence and actual assembled16x16 arrangement. |
| 41 | [Integrated temperature teaching system](../../releases/2026-10-23.1/site/lesson-41_en.html) | Create dedicated combined pin/bus allocation, explicit sensor ID and supply budget; verify ADC chip-select and 1-wire GPIO against RGB/buzzer. |
