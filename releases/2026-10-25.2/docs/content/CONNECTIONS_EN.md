# Kits, cables and first physical connections

Edition 2026-10-25.2 · 25 October 2026 · private project manual.

Start by saving a simulator result using [the zero-to-one installation guide](GETTING_STARTED_EN.md). That experiment needs your computer and this project's Python environment; it needs **zero kit cables**. This guide then prepares a separate physical bench. The current EPICS application supplies synthetic models and has **no commissioned kit hardware backend**. Its Start, Enable, Apply and STOP controls cannot operate the circuits below.

## 1. Identify what is actually on your bench

Photograph both faces of each board, the connector labels and the supply label. Give each item an ID, such as CTRL-01, LED-01 and PSU-01. Record model, revision, serial, connector, supply range and logic level. A folder title, simulated PASS or notebook import is not a physical identification.

The supplied reference folder is named `树莓派5 传感器入门套件客户资料 2024-4-11`. Its vendor file `1.学前先看/发货清单/树莓派5 学习套件清单.pdf` has three pages. It lists offered packages, not proof of what the owner received:

| Vendor package | Listed equipment relevant to connections |
| --- | --- |
| A, basic | Pi 5, optional 4/8 GB; cooler; IO expansion board; 32 GB TF card and USB 2.0 card reader; 5.1 V 5 A PD supply; baseplate; medium and small breadboards; one custom short 40-pin ribbon; one breadboard wire set; hardware and paper tutorial |
| B, adds to A | LED, switch, buzzer, ADC, analog and digital sensor modules; RFID reader; DC motor/fan and driver; stepper and driver; one 40-pin male-to-female wire set |
| C, adds to B | I2C LCD1602, BMP280, MPU6050, DS1307, optical pulse sensor, ToF sensor and 16×16 matrix. The DS1307 quantity is not legible in extracted text; confirm the original page |
| D, adds to C | One 7-inch display and one Pi 5 micro-HDMI cable |
| F, adds to D | Gimbal, camera, one 30 cm FPC, PCA9685 servo driver and mounting items |
| E, separate vision package | Pi 5, power/storage/baseplate, gimbal/camera/PCA9685, breadboards, 40-pin ribbon, breadboard wires, male-to-female set and 30 cm FPC |

All actual received models, module terminal orders, resistor values, included cable types and quantities remain **unverified**. The shipping list does not establish an electrical schematic. The source catalogue calls case 40 two HT16K33 16×8 backpacks; compare that description with the vendor's 16×16 matrix before buying or connecting it. Case 38 has a MAX30120 title versus MAX30102 helper. No source notebook for case 3 was inventoried.

## 2. Prepare cables and small parts for one bench

These quantities are a **proposed bench allocation**, not an order or a claim that parts are supplied. Select the controller row that matches the photographed board. Do not buy all controller alternatives.

| Item / quantity | Connector or selection rule | Purpose |
| --- | --- | --- |
| Computer, 1 | Existing Mac is sufficient for simulation | Learning, files and reports |
| Identified controller, 1 | Pi, Arduino or BeagleBone is a separate route | Do not wire boards together as an initial test |
| Controller supply, 1 | Pi 4: suitable USB-C 5 V/3 A class supply; Pi 5: recommended 27 W USB-C supply with 5 V/5 A capability | Board power; verify full supply and attached-peripheral budget |
| Ethernet patch cable, 1 | RJ45 to RJ45, suitable Cat5e or better; second cable if using a switch | Optional isolated bench network; no external IOC address is supplied |
| Display cable, 0 or 1 | Pi 4/5 use micro-HDMI to the display's matching input, commonly HDMI; headless work needs none | Video; USB-C power is not a Pi monitor connection |
| Keyboard and mouse, 0 or 1 each | Board-supported USB; omit for a prepared headless route | Local Pi setup |
| microSD card and reader, 1 each | Card appropriate to OS image; reader matches host USB-A/C port | OS storage; imaging overwrites the chosen card, so preserve its contents first |
| Female-to-male jumpers, 8 working + 2 spare | 2.54 mm female socket to Pi header, male end to breadboard | Eight routes in the LED/button reference below; use short leads |
| Male-to-male jumpers, about 10 | Breadboard-compatible solid pins | Local rail links and later simple circuits |
| Female-to-female jumpers, about 6 | Only for identified module male headers | Later module-to-header connections |
| Breadboard, 1; LEDs, 2; NO button, 1 | Discrete two-lead low-current visible LEDs and bare normally-open switch | Reference exercise; a 3/4-pin LED module is a different circuit |
| 1 kΩ resistors, 3 + 2 spare | Identified nominal value, e.g. ¼ W parts; measure while disconnected | One per LED, one in series with the button signal |
| Digital multimeter, 1; labels, 1 set | DC voltage, resistance and continuity functions with suitable probes | Measure and label; never use resistance/continuity on a powered circuit |

Pi power and display choices follow the official [getting-started connector table](https://github.com/raspberrypi/documentation/blob/master/documentation/asciidoc/computers/getting-started/setting-up.adoc); the Pi 5 power capability is also specified on the [Pi 5 product page](https://www.raspberrypi.com/products/raspberry-pi-5/). This is a connector shortlist, not a new purchase recommendation.

Other routes need their own cable, not a Pi GPIO adapter:

| Conditional route | Small initial cable allocation | Check before connection |
| --- | --- | --- |
| Arduino UNO R3 | One host USB-A/C to USB-B **data** cable | Exact board label and USB serial device; clones can differ. See [Arduino upload instructions](https://support.arduino.cc/hc/en-us/articles/4733418441116-Upload-a-sketch-in-Arduino-IDE) |
| Arduino UNO R4 Minima | One host USB-A/C to USB-C data cable | Its USB-C powers/programs/communicates; its GPIO domain is 5 V. Never infer Pi compatibility. See [official R4 documentation](https://docs.arduino.cc/hardware/uno-r4-minima) |
| Other Arduino | One data cable selected from the actual USB socket | Nano, MKR and clones need exact-model identification |
| BeagleBone Black | One host USB-A/C to Mini-B data cable; optional RJ45 network cable | Original Black differs from Black Wireless and other Beagles; verify model before supply selection. See [BeagleBoard cable table](https://docs.beagleboard.org/accessories/cables.html) and [Black connector reference](https://docs.beagleboard.org/boards/beaglebone/black/ch07.html) |
| WAGO stack | One RJ45 network cable only after controller identification; exact terminal wiring and power cables remain TBD | Read controller and every ordered terminal's part number, supply groups, conductor range and stripping specification. A [750-362 manufacturer page](https://www.wago.com/global/i-o-systems/fieldbus-coupler-modbus-tcp/p/750-362) is an identification example, not the identity of this bench |
| Official Pi camera | One exact camera-to-board FPC | Pi 4 typically standard 15-to-15; Pi 5 standard 15 camera end to mini 22 board end. Check the actual camera too. See [official camera installation](https://www.raspberrypi.com/documentation/accessories/camera.html#install-a-raspberry-pi-camera) |
| USB camera | One compatible USB data connection | USB camera is a different route from CSI FPC; verify device/OS support |

Power-only USB leads can light a board without creating a serial/network device. Confirm enumeration and a valid test exchange before marking a data cable good. Do not join separate power supplies through header power pins. A 40-pin GPIO ribbon, camera FPC and display ribbon have different jobs; connector shape or equal pin count does not establish compatibility. Connect camera FPC with power removed and latch/contact orientation checked against its own manual.

## 3. Map the breadboard before connecting a controller

1. Remove every source of power, including USB and separately powered modules. Photograph the empty board.
2. Use continuity mode to determine which five-hole groups connect, which sides are separated by the centre trench, and where each long rail is split. Rail stripes alone are not evidence of continuity.
3. Label a deliberately selected ground rail `GND-REF`. Leave positive rails unused for the reference exercise. Check that ground does not short to any unused rail or signal row.
4. Measure each nominal 1 kΩ resistor off circuit and record the reading. Verify LED polarity using its exact part information or a suitable meter diode test. Map the button contacts: four-leg switches often have internally joined pairs; identify which two nets join only when pressed.
5. If using an IO expansion board or ribbon, prove each chosen route with power removed. Record header pin 1, orientation and end-to-end continuity. For the first reference, direct individual header leads avoid an unverified ribbon mapping.
6. Label both ends of every lead. Record `wire ID → source → destination → signal → voltage domain → evidence`. Photograph the final unpowered assembly and recheck it against the table.

## 4. A conditional bare-Pi LED and button reference

Use only an identified classic Pi with the standard populated 40-pin header and the discrete parts above. This authored reference is **not** any vendor module's wiring and uses a different allocation from source case 6. The official [Raspberry Pi hardware pin table](https://www.raspberrypi.com/documentation/computers/raspberry-pi.html#gpio) identifies physical pins 11/12/13 as GPIO17/18/27, and pin 6 as ground; GPIO uses 3.3 V logic. Confirm on the exact board using its markings and `pinout` before connecting. BCM numbers are software identifiers, not physical positions.

| Wire | From | To | Function |
| --- | --- | --- | --- |
| W01 | Pi physical pin 6, GND | `GND-REF` rail | Common return |
| W02 | Pi physical pin 11, BCM17 | R1, 1 kΩ, first end | LED A output |
| W03 | R1 second end | LED A anode | Current-limited path |
| W04 | LED A cathode | `GND-REF` | LED return |
| W05 | Pi physical pin 12, BCM18 | R2, 1 kΩ, first end | LED B output |
| W06 | R2 second end | LED B anode | Current-limited path |
| W07 | LED B cathode | `GND-REF` | LED return |
| W08 | Pi physical pin 13, BCM27 | R3, 1 kΩ, then normally-open switch to `GND-REF` | Button input, configured with internal pull-up |

Component legs can provide W03/W06 and the short switch links when rows are correctly allocated; the eight IDs describe electrical routes, not a requirement to add unnecessary wires. No connection uses header 5 V or 3.3 V power pins. Do not move these routes to a module with unknown pin order. With ideal 3.3 V and 1 kΩ the resistor alone bounds LED-path current to 3.3 mA; actual LED voltage, resistor tolerance and GPIO limits still require checking.

The [GPIO Zero basic recipes](https://gpiozero.readthedocs.io/en/stable/recipes.html) explain BCM numbering, LED outputs and pull-up button examples. A separately reviewed local GPIO test may use those concepts on these allocated pins after the bench checks. This release does not include or execute such a test and does not provide a physical STOP guarantee.

For that later local test, set both outputs inactive and configure BCM27 as an input with pull-up before enabling. Observe LED A off/on/off, then LED B off/on/off, never substituting a motor/relay/laser. Measure DC voltage across each resistor while on and calculate `I = V_R / measured R`; do not put an ammeter across the GPIO. Check button input voltage released and pressed, then verify the local software reports both states. Record actual values, expected criteria from the identified components, and pass/fail. Finish with both outputs inactive; observe them off, close the GPIO owner, shut down the Pi and remove power before rewiring. If software startup leaves an unexpected state, disconnect power and investigate before continuing.

## 5. Allocate each interface before adding modules

| Interface | Signal path to document | Power / conflict check |
| --- | --- | --- |
| GPIO input/output/PWM | Source and destination pin, direction, active polarity, initial state and pull resistor | Logic compatibility, output current, shared GPIO; PWM acknowledgement does not measure a waveform |
| SPI / MCP3008 | Clock, controller out/in, chip-select and ADC channel | Separate ADC VDD/VREF/ground; verify input limits and chip-select ownership; source channel 0 is not a header pin |
| I2C | SDA, SCL, address, bus owner and pull-up domain | One voltage-compatible bus; verify pull-ups and addresses. Source MPU6050 and DS1307 both use 0x68: do not place both unchanged on one bus |
| UART / RFID | TX-to-RX direction, ground, logic levels, framing and enable polarity | TTL UART is not RS-232/RS-485; verify any transceiver and port ownership |
| 1-wire / DS18B20 | Explicit device ID, data route and pull-up circuit | Exact probe pinout/supply and grounding; source discovery is not a wire allocation |
| DHT / ultrasonic | Data or trigger/echo direction, timing and timeout | Verify every return-signal voltage; use a proven level interface when required |
| Motor / relay / buzzer | Controller logic to identified driver; output/load separately drawn | Supply current, return/isolated domain, suppression, inactive polarity and independent shutdown; no load from GPIO |
| WAGO / Ethernet | Host/network route, controller identity, terminal order, channel and exact register | System/field supplies and protective wiring are separate; establish byte/word order, scaling and written-output limits before any write |
| Camera / display | Exact connector family, pin count, contact side and host port | CSI, DSI, GPIO ribbon, HDMI and USB are distinct; no forced insertion |

Connect one verified lesson at a time. Repeated BCM17/18/27 assignments across the source cases are independent examples, not a single combined harness. Case 22 does not explicitly state the receiver pin; case 25 does not allocate a physical 1-wire pin; cases 39 and the first case-40 display do not explicitly state the I2C address. Do not silently fill those gaps from typical devices.

## 6. All 41 source-case connection observations

The table below is an index of **static source observations**, transcribed from `releases/2026-10-25.1/epics_lab/data/cases.json`. `—` means no explicit value was inventoried; it does not mean no connection is needed. GPIO means BCM. Addresses are source values, not bus-scan results. Each linked kit manual contains the source filename/hash, checks and an editable unapproved wire record. No destination module terminal, power wire or physical acceptance is inferred here.

| Case / kit manual | Source interface | Observed allocation; still unapproved |
| --- | --- | --- |
| [1 Dual-colour LED](../../../2026-10-25.1/manuals/source/kit-1_EN.md) | GPIO PWM | 17 red; 18 green |
| [2 RGB LED](../../../2026-10-25.1/manuals/source/kit-2_EN.md) | GPIO PWM | 17/18/27 RGB |
| [4 Relay](../../../2026-10-25.1/manuals/source/kit-4_EN.md) | GPIO digital output | 17 output; inactive polarity TBD |
| [5 Laser module output](../../../2026-10-25.1/manuals/source/kit-5_EN.md) | GPIO digital output | 17 output; identity mismatch |
| [6 Push button](../../../2026-10-25.1/manuals/source/kit-6_EN.md) | GPIO digital input + indicator outputs | 17 input; 18/27 LEDs |
| [7 Tilt switch](../../../2026-10-25.1/manuals/source/kit-7_EN.md) | GPIO digital input + indicator outputs | 17 input; 18/27 LEDs |
| [8 Vibration switch](../../../2026-10-25.1/manuals/source/kit-8_EN.md) | GPIO digital input + indicator outputs | 17 input; 18/27 LEDs |
| [9-1 Active buzzer](../../../2026-10-25.1/manuals/source/kit-9-1_EN.md) | GPIO digital output | 17, active-low |
| [9-2 Passive tonal buzzer](../../../2026-10-25.1/manuals/source/kit-9-2_EN.md) | GPIO tone/PWM | 17 tone |
| [10 Reed switch](../../../2026-10-25.1/manuals/source/kit-10_EN.md) | GPIO digital input + indicator outputs | 17 input; 18/27 LEDs |
| [11 U-slot photoelectric switch](../../../2026-10-25.1/manuals/source/kit-11_EN.md) | GPIO digital input + indicator outputs | 17 input; 18/27 LEDs |
| [12 ADC conversion module](../../../2026-10-25.1/manuals/source/kit-12_EN.md) | SPI MCP3008 + GPIO | 17 PWM; ADC 0 |
| [13 Rain detector](../../../2026-10-25.1/manuals/source/kit-13_EN.md) | SPI MCP3008 + GPIO | 17 DO; ADC 0 |
| [14 PS2 joystick](../../../2026-10-25.1/manuals/source/kit-14_EN.md) | SPI MCP3008 | ADC 0/1/2 |
| [15 Potentiometer](../../../2026-10-25.1/manuals/source/kit-15_EN.md) | SPI MCP3008 + GPIO | 17 PWM; ADC 0 |
| [16 Analog Hall sensor](../../../2026-10-25.1/manuals/source/kit-16_EN.md) | SPI MCP3008 | ADC 0 |
| [17 Analog temperature / thermistor](../../../2026-10-25.1/manuals/source/kit-17_EN.md) | SPI MCP3008 + GPIO | 17 DO; ADC 0 |
| [18 Sound sensor](../../../2026-10-25.1/manuals/source/kit-18_EN.md) | SPI MCP3008 | ADC 0 |
| [19 Photoresistor](../../../2026-10-25.1/manuals/source/kit-19_EN.md) | SPI MCP3008 | ADC 0 |
| [20 Flame detector teaching input](../../../2026-10-25.1/manuals/source/kit-20_EN.md) | SPI MCP3008 + GPIO | 17 DO; ADC 0 |
| [21 Smoke / gas module teaching input](../../../2026-10-25.1/manuals/source/kit-21_EN.md) | SPI MCP3008 + GPIO | 17 DO; 18 buzzer; ADC 0 |
| [22 IR remote decoding and RGB](../../../2026-10-25.1/manuals/source/kit-22_EN.md) | LIRC receiver + GPIO RGB | 18/19/20 RGB; receiver pin unstated |
| [23 Touch switch](../../../2026-10-25.1/manuals/source/kit-23_EN.md) | GPIO digital input + indicator outputs | 17 input, pull-down; 18/27 LEDs |
| [24 Ultrasonic range](../../../2026-10-25.1/manuals/source/kit-24_EN.md) | GPIO trigger/echo timing | 17 echo; 18 trigger |
| [25 DS18B20 temperature](../../../2026-10-25.1/manuals/source/kit-25_EN.md) | Linux 1-wire sysfs | device ID/pin unstated |
| [26 Rotary encoder](../../../2026-10-25.1/manuals/source/kit-26_EN.md) | GPIO quadrature + button | 17 A; 18 B; 27 button |
| [27 DHT11 temperature/humidity](../../../2026-10-25.1/manuals/source/kit-27_EN.md) | GPIO DHT timing | 17 data |
| [28 IR obstacle switch](../../../2026-10-25.1/manuals/source/kit-28_EN.md) | GPIO digital input | 17 input, pull-up |
| [29 I2C LCD1602](../../../2026-10-25.1/manuals/source/kit-29_EN.md) | I2C LCD backpack | bus 1; 0x27 |
| [30 BMP280 pressure/temperature](../../../2026-10-25.1/manuals/source/kit-30_EN.md) | I2C BMP280 | 0x76 |
| [31 MPU6050 acceleration/gyro](../../../2026-10-25.1/manuals/source/kit-31_EN.md) | I2C MPU6050 | 0x68 |
| [32 DS1307 real-time clock](../../../2026-10-25.1/manuals/source/kit-32_EN.md) | I2C DS1307 | bus 1; 0x68; startup time write |
| [33 Line-tracking switch](../../../2026-10-25.1/manuals/source/kit-33_EN.md) | GPIO digital input | 17 input, pull-up |
| [34 UART RFID reader](../../../2026-10-25.1/manuals/source/kit-34_EN.md) | UART 2400 8N1 + GPIO enable | 17 enable active-low; ttyAMA0, 2400 8N1 |
| [35 DC motor / fan](../../../2026-10-25.1/manuals/source/kit-35_EN.md) | GPIO motor-driver inputs | 17 forward; 18 reverse; 19 enable |
| [36 Geared stepper motor](../../../2026-10-25.1/manuals/source/kit-36_EN.md) | GPIO four-coil driver | 17/18/19/20 driver |
| [37 PIR motion indicator](../../../2026-10-25.1/manuals/source/kit-37_EN.md) | GPIO PIR + RGB outputs | 17 PIR; 18/19/27 RGB |
| [38 MAX30102 optical pulse teaching sensor](../../../2026-10-25.1/manuals/source/kit-38_EN.md) | I2C MAX30102 FIFO | bus 1; 0x57; model-title mismatch |
| [39 VL53L0X ToF range](../../../2026-10-25.1/manuals/source/kit-39_EN.md) | I2C VL53L0X | SDA/SCL; address unstated |
| [40 Two HT16K33 16x8 matrix backpacks](../../../2026-10-25.1/manuals/source/kit-40_EN.md) | I2C HT16K33 | second 0x71; first address unstated |
| [41 Integrated temperature teaching system](../../../2026-10-25.1/manuals/source/kit-41_EN.md) | 1-wire + SPI MCP3008 + GPIO RGB/buzzer | 17/18/19 RGB; 20 buzzer; ADC 0/1/2; 1-wire ID unset |

## 7. Commission one connection and retain the result

Complete identity, supply, logic and terminal checks first. Attach one verified device, keep other modules disconnected, and use one process as connection owner. Do not run imported notebooks or IOC startup scripts to find out what they do. For WAGO, begin with a separately reviewed read-only procedure only after the exact process image is established; no generic register address is supplied here.

Save a project-local record under `outputs/physical-YYYYMMDD-<device-id>/` with these fields. These are templates to create for the actual experiment, not existing results:

| Record | Required content |
| --- | --- |
| `equipment.csv` | Item ID, photographed exact model/revision/serial, supply/logic ratings, exact manual and calibration reference |
| `wires.csv` | Wire ID, source and destination terminal, BCM and physical numbering where applicable, direction, voltage domain, driver/isolation, photograph/drawing revision, reviewer |
| `checks.csv` | Test ID, expected value and tolerance, observed independent measurement, instrument ID, timestamp, pass/fail and evidence filename |
| `notes.txt` | Operator/date, software/firmware/configuration versions or hashes, initial state, enable, stop, disconnect/restart observations, unresolved limits |

Check inactive startup, explicit enable, input response, request versus acknowledgement versus independent measurement, stop, disconnection and restart without automatic rearming. A software ACK closes only a software observation. STOP is not an emergency-stop circuit. Approve physical acceptance from measured observations and declared criteria; mark every unperformed check `UNTESTED`. Keep failed runs and previous wiring revisions. After any rewiring, supply change or replacement, repeat the affected checks.

## 8. Source and evidence boundary

Maintained local inputs: `releases/2026-10-25.1/epics_lab/data/cases.json`, the 41 `releases/2026-10-25.1/manuals/source/kit-*_EN.md` references, and the vendor shipping-list filename recorded in section 1. Original vendor images remain in its `3.程序案例/makerobo_code/images/` folder (for example `1_01.png` and `1_02.png`); none is reproduced here. Match the photographed module before consulting any such diagram. Official connector/pin references linked above were checked on 25 October 2026. Their model specifications do not verify the owner's wiring.

This edition provides a cable plan, an authored conditional discrete-parts reference, source observations and commissioning worksheets. No kit was physically identified, wired, powered, measured or driven during document preparation. No WAGO map, camera operation or clean Pi/Arduino/BeagleBone installation was accepted.
