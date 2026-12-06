# EPICS electronics and Raspberry Pi camera foundations

[Learning route](LEARNING_PATH_EN.html) · [96 practice cards](EXAMPLES_EN.html) · [Resource directory](RESOURCES_EN.html) · [中文](BASICS_ZH.html)

This manual starts before the first wire or terminal command. Its aim is to help a fresh user understand what each part does, install the learning software, recognise electrical and connector labels, and prepare a Raspberry Pi camera correctly. Read one section, perform only the applicable verified steps, and save the expected evidence. Commands below are instructions for the learner; they were not executed on a Raspberry Pi during writing.

## 1 The whole system in one picture

![EPICS data path and separate electrical connection](assets/epics-path.svg)

A computer screen is the operator interface. An IOC serves named values over a network. A backend talks to a simulated device or to identified physical equipment. The physical device uses its own supply and electrical interface. Installing EPICS on a Mac does not give the Mac Raspberry Pi GPIO pins, install a camera on a remote Pi, or verify a connected device.

First identify four separate things: **which computer runs the screen, which runs the IOC, which interface reaches the device, and which supply powers it**. They may share one computer in simulation and occupy several boxes in a laboratory.

## 2 What EPICS means

EPICS expands to **Experimental Physics and Industrial Control System**. It is a collection of tools and conventions for distributed monitoring and control. An **IOC**, or Input/Output Controller, is a server process. A **client** can be a GUI, recorder or command-line program. A **PV**, or Process Variable, is a named channel such as a temperature value or LED duty request.

**Channel Access (CA)** and **pvAccess (PVA)** are EPICS network protocols. This project's first teaching release uses CA through caproto. That choice does not mean every EPICS feature or hardware driver is included. EPICS networking supervises devices; precise pulse timing often belongs in dedicated electronics or firmware. See the [official introduction](https://docs.epics-controls.org/en/latest/getting-started/EPICS_Intro.html) and [EPICS overview](https://epics-controls.org/about-epics/).

## 3 How a value travels

For a sensor, the path is physical quantity → sensor signal → interface/driver → IOC PV → client display → saved data. For an output, the path starts with a client request and returns an acknowledgement; an independent measurement is a separate path.

For example, `TRAIN:SIM:KIT:1:RED:SET = 25` requests 25 percent simulated duty. `RED:ACK = 25` says the simulated backend accepted/applied its model state. It does not prove that a real LED emits light or that an oscilloscope measured 25 percent duty. The `SIM` part of the name matters.

Learn three operations: **read** gets a value, **write** sends a request where allowed, and **monitor** receives updates. Always inspect units, time, age, quality and connection state alongside the number. A retained value can look plausible after its source stops updating.

## 4 The first real software screenshot

![Actual native simulator screenshot with mode, controls and recorded values](../../releases/2026-10-23.1/evidence/desktop-20261023-002019/first-lesson.png)

This is a previously captured native simulator screen, not a drawing or a photograph of hardware. Find the SIM banner, lesson selector, Start simulation, Enable, STOP, request value, acknowledgements, quality, Save run and output location. Use the lesson guide to connect each action to an expected observation. Save your own screenshot after completing the same task; a picture of this manual is not equivalent evidence.

## 5 Computer and terminal basics

A terminal runs commands. A command has a program name and arguments; `--config examples/sim.json` tells a program which configuration to read. A **working directory** is the folder relative paths start from. `cd` changes it, `pwd` prints it and `ls` lists files on macOS/Linux. A **path** identifies a file or folder. Quote a path containing spaces.

A **Python interpreter** runs Python code. A **virtual environment** keeps one project's packages separate. **pip** installs Python packages into the interpreter selected by `python -m pip`. **PATH** helps the shell find programs; it is not a list of Python packages. The prompt symbols `$`, `%` and `>>>` shown in examples are not normally part of the command to copy. `Ctrl+C` requests interruption of a foreground program; do not confuse it with a device's verified physical stop.

## 6 Install the software learning package

There are different installation routes. Choose the small simulator package first; EPICS Base is a separate later learning route. Camera software runs on the Pi and is another installation.

On the owner's Mac, open `releases/2026-10-23.1/Start_Simulator.command` from the project. It selects an existing compatible environment. On another computer, install Python 3.12 using its official distribution for that operating system, open a terminal **in the extracted release directory**, then use:

```sh
python3.12 --version
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.lock
python -m epics_lab doctor
python -m epics_lab validate-config examples/first_lesson.json
python -m epics_lab run --config examples/first_lesson.json --desktop
```

`source` above is for a macOS/Linux shell. Windows uses its own environment activation procedure and has a separate untested support status in this release. A virtual environment copied from another machine is not a portable installer. Do not run `sudo pip` to force packages into the system Python. caproto's [official documentation](https://caproto.github.io/caproto/v1.2.0/) explains the Python CA toolkit; the project lock file selects this release's versions.

Expected result: `doctor` reports the chosen interpreter/dependencies; configuration validation reports a valid SIM profile; the desktop opens. Choose L001, start simulation, enable outputs explicitly, set a permitted duty, press/release the synthetic button, save a new run, stop and reopen it. Installation success alone is not this workflow's acceptance.

## 7 Learn EPICS Base separately

EPICS Base is the core C/C++ toolkit used by traditional IOCs. Its installation needs compatible build tools and a selected Base release. On Linux/macOS, follow the [official installation instructions](https://docs.epics-controls.org/en/latest/getting-started/installation-linux.html); on Windows use the [separate Windows instructions](https://docs.epics-controls.org/en/latest/getting-started/installation-windows.html). Do not assume Linux package-manager commands work on macOS.

After a supported Base build, architecture-specific binaries must be on PATH. `softIoc` opens an IOC shell; `caget`, `caput` and `camonitor` are CA client tools. Their presence is not guaranteed by installing this project's Python requirements. A teaching record database belongs in a new local training folder; do not start an inherited laboratory IOC script just to try these commands. This supplement does not claim that EPICS Base was installed or tested.

## 8 Network basics before remote EPICS

`localhost` or `127.0.0.1` means this computer. An IP address identifies a network endpoint; a **port** identifies a service on that endpoint. A **hostname** must be resolved to an address. Ethernet and Wi-Fi carry network traffic; neither name specifies a sensor's electrical interface.

The learning profile uses local CA ports 6064/6065 with explicit discovery. Common EPICS installations use other/default settings. Match the actual profile instead of copying ports blindly. Keep the first exercise local. A PV that cannot connect may indicate a stopped IOC, wrong prefix, wrong address/port, duplicate instance or network policy; it does not prove the sensor is faulty. Camera previews over SSH also have different display requirements from a Pi desktop.

## 9 Voltage current resistance and power

**Voltage V** is a potential difference between two points, measured in volts. **Current I** is charge flow through a path, measured in amperes. **Resistance R** opposes current, measured in ohms. For a resistor, `V = I × R`; electrical power is `P = V × I`.

A 5 V supply rated 3 A can provide up to its specified capacity; it does not force 3 A through every attached load. The load, wiring and supply behavior determine actual current. A module's acceptable supply range, current demand and signal limits are separate specifications.

Worked design example, not an approved wiring value: with a 3.3 V source, an assumed 2.0 V LED forward drop and a chosen 2 mA current, `R = (3.3 - 2.0) / 0.002 = 650 ohm`. A nearby standard value such as 680 ohm changes the estimated current. Real LED/module polarity, resistor presence, forward voltage, GPIO limits and driver behavior must be checked first.

## 10 What ground means

In a small DC circuit, **GND** is usually the chosen voltage reference and a return path. Saying “3.3 V” is incomplete unless it means 3.3 V relative to the relevant reference. A signal wire without its required reference/return can produce meaningless or unreliable readings.

Circuit ground, supply negative, cable shield, chassis and protective earth are related concepts with different roles; they are not universal substitutes. For a verified non-isolated low-voltage UART setup, the two endpoints commonly share a signal reference. With isolated equipment or independently grounded laboratory systems, do not defeat isolation by joining grounds indiscriminately. Wire colour alone never establishes function.

## 11 What 3.3 V and 5 V are for

![Power and signal voltage are different specifications](assets/voltage-and-uart.svg)

| Label | Meaning to check | Frequent mistake |
|---|---|---|
| 3V3 / 3.3V supply | A regulated supply rail for compatible loads, within its current budget | Treating it as an unlimited power source |
| 5V supply / USB VBUS | A supply rail; available current depends on the source and connection | Feeding it into a 3.3 V input |
| GPIO high/low | Logic states relative to the relevant reference | Assuming all controllers use the same voltage |
| VCC / VDD / VIN | A part-specific supply/input label | Assuming it always means 5 V |
| GND / 0V | Reference/return as defined by the circuit | Assuming it always means protective earth |

Raspberry Pi header GPIO signals use 3.3 V levels; the header's dedicated 5 V supply pins do not make GPIO inputs 5 V tolerant. Check the exact board's [official hardware documentation](https://www.raspberrypi.com/documentation/computers/raspberry-pi.html). A sensor powered at 5 V may still need signal-level translation. Some modules provide it and some do not. Level compatibility must be established in both directions and for pull-up resistors as well as active outputs.

Do not power motors or relay coils directly from GPIO signals. Their current and switching behavior need a suitable driver and power arrangement. This is a connection-design requirement, not something EPICS software can fix.

## 12 RX TX RA and other labels

| Marking | Beginner meaning | Connection rule |
|---|---|---|
| TX / TXD | Transmit data from the labelled endpoint | Connect to the other endpoint's compatible RX, after verification |
| RX / RXD | Receive data at the labelled endpoint | Connect to the other endpoint's compatible TX |
| RA / RA0 | Not a universal interface label | Read the exact board/manual; do not guess TX, power or ground |
| SDA / SCL | I2C data / clock | Bus pull-up voltage and addresses matter |
| MOSI / MISO / SCLK / CS | Common SPI signal names | Direction is defined relative to the controller; verify the part's naming |
| A0 / ADC | Often an analog channel or pin name | Meaning, range and resolution are device-specific |
| PWM | A timed output technique | Not automatically a true variable analog voltage |
| D+ / D- | USB differential data pair in common USB interfaces | Not UART RX/TX jumper signals |

UART also needs matching baud rate, data bits, parity and stop bits; “9600 8N1” is an example, not the setting for every module. A USB-to-UART adapter converts interfaces and has its own logic-voltage specification. A voltage-selection jumper may control its power output without changing every signal level; read its actual documentation. TTL/CMOS UART, RS-232 and RS-485 are different electrical interfaces.

## 13 Wires connectors and breadboards

A jumper wire joins terminals; an FFC ribbon carries several defined contacts; a USB cable contains a specified power/data arrangement. Male/female describes a connector's mechanical contact style. Pins can be mirrored between a front view, back view and solder-side drawing. Count from the documented pin-1 mark, not from a photograph's left edge.

A breadboard connects groups of holes internally. Its power rails may be split in the middle and opposite rails may be independent. With power removed, use a suitable continuity check to understand the actual board. Make a wire table containing source terminal, destination terminal, function, direction, voltage domain, wire label and verification.

A charge-only or damaged USB cable can supply power while data fails. USB-A, USB-B, Micro-USB and USB-C describe connector families; appearance alone does not establish speed, power capability or the device protocol. Do not choose a Pi power supply or camera ribbon just because its plug seems to fit.

## 14 GPIO pin numbering inputs and outputs

**Physical pin number** means a position on the connector. **BCM/GPIO number** identifies a controller signal. They are different numbering systems. Record both only after checking the exact board's pinout. Supply and GND pins are not ordinary configurable GPIO.

An input observes a signal. An output drives a signal. A floating input lacks a defined default state; pull-up/down resistors establish one where appropriate. **Active-low** means a low level represents the asserted action. **Debounce** rejects unwanted rapid transitions from a mechanical contact. An input's maximum permitted voltage is not the same specification as its threshold for recognising high.

## 15 I2C SPI UART 1-wire ADC and PWM

I2C lets addressed devices share data/clock wires; duplicate addresses on one bus need resolution. SPI commonly uses clock, directional data and device selection. UART is asynchronous framed serial communication. 1-wire is a separate protocol, not a claim that no power/reference connection is needed. USB is a host/device interface with its own signaling and enumeration.

An ADC converts an allowed analog input to an integer code. An ideal unipolar N-bit example is `voltage ≈ code × Vref / (2^N - 1)` under that conversion convention. Real reference voltage, transfer function, input range and calibration matter. A teaching fixture's 0..255 scale must not be substituted for a physical converter's native resolution.

PWM varies on-time fraction. At frequency `f`, period `T = 1/f`; duty `D = on_time/T`. A 2 kHz, 25 percent example has period 0.5 ms and on-time 0.125 ms. It is still a switching waveform, not automatically a steady 0.825 V output. Filtering and load response are separate topics.

## 16 Prepare Raspberry Pi OS

Record the Pi's exact model, approved power source, storage and camera model. A Raspberry Pi single-board computer, a Pi Pico microcontroller and an Arduino board have different software and electrical requirements. Use the [official getting-started guide](https://www.raspberrypi.com/documentation/computers/getting-started.html) and Raspberry Pi Imager for a supported OS image. Selecting a storage device to write an image is destructive: identify the target carefully and preserve needed files first.

Choose hostname, user credentials and network settings in the supported setup workflow; do not publish them in manual screenshots. After boot, record the OS release and board model. Learn whether you are typing on the Pi desktop or in a remote SSH session. The following are read-only identification commands on the Pi, not on a Mac:

```sh
cat /etc/os-release
cat /proc/device-tree/model
uname -m
```

These identify software/hardware context; they do not prove a camera works. Keep the Pi's system camera packages separate from the Mac's simulator environment.

## 17 Identify a CSI camera or USB webcam

A Raspberry Pi CSI camera uses a specific ribbon connector and driver stack. A USB webcam connects through USB and is not installed by inserting its cable into CSI. A display ribbon connector is not interchangeable with a camera connector merely because it looks similar.

For official camera configurations, Pi 4-era flagship boards use the standard 15-contact camera connector, while Pi 5 and Zero use the smaller 22-contact board connector with the appropriate camera cable. Other boards/adapters and third-party cameras need their own documentation. Verify contact count, pitch, cable type and orientation against the [official camera hardware guide](https://www.raspberrypi.com/documentation/accessories/camera.html).

## 18 Connect a CSI camera step by step

1. Photograph the exact Pi name, camera identification and both connectors. Identify the correct cable before touching the latch.
2. Shut down the Pi and remove power. Account for other connected power sources. Handle the camera using appropriate static precautions.
3. Locate the documented camera connector and operate its latch as specified. Do not remove the latch or force a cable into a mismatched socket.
4. Insert the ribbon straight to the indicated depth, with contact orientation determined from that board and camera's instructions. “Blue side always faces this way” is not a universal rule.
5. Close the latch, check the cable is square/retained and arrange strain relief. Recheck the camera end as well as the Pi end.
6. Restore power, boot the supported OS and identify the detected camera using the commands below.

The conceptual figure in this supplement is not a connector-orientation photograph. The final physical lesson needs before/after photographs of the actual board and both cable ends.

## 19 Detect preview and save a camera image

Modern Raspberry Pi OS documentation uses `rpicam-*` tools; old `raspistill`/`raspivid` and the original Picamera tutorials describe a different legacy stack. See the [current software guide](https://www.raspberrypi.com/documentation/computers/camera_software.html).

On the Pi with a supported detected CSI camera, use:

```sh
rpicam-hello --list-cameras
rpicam-hello --timeout 5000
mkdir -p camera-results
rpicam-still --output camera-results/first-camera.jpg
ls -lh camera-results/first-camera.jpg
```

Expected result: a camera identity/mode list, then a preview in a supported display environment, followed by a nonempty JPEG you can open. A process exit or filename alone does not establish image quality: inspect focus, orientation, exposure and the intended scene. In a headless session, preview behavior differs; use the documented no-preview option where appropriate rather than treating lack of a desktop window as proof of sensor failure.

If tools are missing, first identify the OS/version and inspect its supported package instructions; a supported Raspberry Pi OS route uses `sudo apt update` followed by `sudo apt install rpicam-apps`. These are Pi OS package-manager commands, not commands to run on macOS. Picamera2 is the supported Python camera route discussed in the [official manual](https://datasheets.raspberrypi.com/camera/picamera2-manual.pdf); prefer its OS packages for the relevant installation. Do not mix a random pip camera package into a working system stack merely because a legacy tutorial says so.

For a USB webcam, follow its Linux/UVC/V4L2 support path instead; CSI camera commands do not automatically apply. Device nodes and camera selection can change with connected devices, so record actual identities rather than assuming the first index always means your camera.

## 20 Connect camera results to EPICS later

First prove that the camera itself detects and produces a readable image. Then add a service that owns capture and stores images. EPICS can publish acquisition state, exposure settings where supported, frame count, quality and file references. A file reference is not the image bytes themselves. Scientific detector applications may use areaDetector or other dedicated services; the correct route depends on the device and throughput.

The current training package has offline camera concepts, not a commissioned Pi camera IOC. A screenshot of a simulated camera does not close physical camera acceptance. Never put credentials, private network endpoints or unrelated people/documents from a camera scene into a published manual.

## 21 Measure and troubleshoot systematically

For a low-voltage DC measurement, identify the meter's function, range, leads and reference point. Voltage is measured across two points; current measurement requires a different connection and often a different meter socket. Putting an ammeter directly across a supply can create a short. Continuity/resistance checks normally use an unpowered circuit. Follow the actual meter and equipment instructions.

Work through one layer at a time: supply → wiring → electrical levels → interface detection → driver → IOC → client → recording. Keep the last known working setup. Change one thing, record the result and keep the failed evidence.

| Symptom | First useful checks |
|---|---|
| Pi powers on but serial data fails | Data-capable cable, device node, logic levels, TX/RX direction, reference, framing |
| Input is random | Floating input, wrong reference, pull resistor, wrong numbering or active polarity |
| LED stays dark despite ACK | SIM versus HW, polarity, actual wiring, resistor/driver/supply and independent observation |
| Camera is not detected | Exact connector/cable, both ends, unpowered reseating, supported sensor/OS/driver |
| Camera listed but preview fails | Desktop/headless display path, competing capture process, command options |
| PV connects but value is old | Quality, sample time, age, acquisition state and frozen backend |
| A module works alone but not together | Shared pins, addresses, power budget and connection ownership |

## 22 What every illustrated lesson must show

Include a prerequisites checklist, labelled equipment photo, connector close-up, editable diagram, wire table, power/signal limits, software setup screenshots, numbered actions, expected values/figures, output location, save/reopen, stop/cleanup and recovery. Each screenshot needs its software version, mode, action and interpretation. Each measured photo/plot needs the conditions and method.

For the camera lesson, the outstanding physical evidence is: model labels, correct cable ends, latch open/closed, final routing, OS/version, detection output, preview and saved image. Mark missing evidence as pending. Do not draw a plausible connector and describe it as an observed installation.

## 23 Continue the foundations course

Additional topics belong in the course as they become useful: binary/hexadecimal and units; datasheets and schematics; polarity and protection; transistors/MOSFETs and flyback paths; pull-ups and open-drain buses; calibration and uncertainty; sampling, aliasing and timestamps; files/JSON/CSV; Python errors and logs; network discovery and access control; EPICS records/fields/alarms/archiving; version control and reproducible releases; camera exposure/gain/frame rate/focus; and source, simulator, integration, operator and physical evidence.

Teach each topic with a small example, an illustration, a worked calculation where relevant and a check the learner can perform. Do not introduce every advanced concept before the first successful simulated lesson.

## 24 Sources and evidence limits

Official source pages were checked on 23 October 2026. Linked documentation supports EPICS roles/protocols, installation routes, Pi GPIO levels and camera model/cable/software distinctions. General circuit examples are explanatory design examples. Exact owner hardware, wiring and camera installation remain unverified. No commands above were executed by this writing task. Separate EN/ZH content and static HTML checks are document evidence, not physical acceptance.
