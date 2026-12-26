---
title: "Build your own EPICS laboratory"
subtitle: "From an empty bench to a running MR-TOF beamline: buying, wiring, installing, operating and extending"
author: "lab-epics manual for Zhuang Ge"
cover: "screens/overview.png"
date: "Edition of 25 December 2026"
lang: en-GB
---

# Start here

This book takes you from nothing to a working control system for a small nuclear-physics laboratory: vacuum, high voltage, RF and detectors. You need no knowledge of EPICS. You should be able to type commands on a Linux PC.

**If you have ten minutes**, do chapter 2. You will operate a simulated beamline with no hardware at all.

**If you are building the lab**, read chapters 3 to 10 in order. They follow the order of the real work: plan, buy, wire, connect, install, configure, test.

**If the system already runs**, chapter 11 is the operator's guide and chapter 15 is for problems.

| You want to | Go to |
|:--|:--|
| see it working | Chapter 2 |
| know what to buy, with links | Chapter 4 |
| wire a device | Chapter 6 |
| install EPICS | Chapter 7 |
| learn how EPICS works inside | Chapter 8 |
| describe your lab in `mylab.yaml` | Chapter 9 |
| switch on for the first time | Chapter 10 |
| add a new instrument | Chapter 13 |
| find a fault | Chapter 15 |

## Two books that belong together

| Book | Answers |
|:--|:--|
| **EPICS manual** (this one) | How do I buy, wire, install, use and extend the control system? |
| **The laboratory from 0 to 1** (`Lab_basics_0_to_1_EN`) | What do the machines do and why? Vacuum, high voltage, RF, traps, MR-TOF, detectors, electronics |

## What has been tested, and what has not

Please read this once. It tells you how far to trust each part.

| Part | State |
|:--|:--|
| Real EPICS servers against simulated devices: 71 automatic tests, with crashes, frozen servers, power cuts and pulled cables | **Software tested** |
| Clean installation on Ubuntu 24.04, screen with PyQt6 | **Software tested** |
| Reading a TPG gauge through a serial port of the PC (virtual port) | **Software tested** |
| Alerts by web hook and e-mail, against test servers on the same PC | **Software tested** |
| Any real WAGO, supply, gauge, pump, generator or valve | **Not tested** |
| Device commands and terminal numbers | From the manufacturers' manuals, linked where used |
| macOS, PyQt5, automatic start with systemd, the Arduino sketch | **Not tested** |

Most pictures of devices are drawings made for this book. Some come from open documentation; their licence stands below them. They show where things are, not exact shapes. Each device has a link to the manufacturer, where you find photographs, data sheets and dealers.

## Safety first {#safety}

**High voltage can kill.** The supplies in this book reach thousands of volts, and a charged electrode or cable stays dangerous after switching off.

1. The software interlocks in this book protect **equipment**. They do not protect **people**.
2. People are protected by hardware that works without any computer: a closed cage, door switches, an emergency stop, a safety relay and solid earthing (chapter 6.7).
3. Before you touch anything: switch off, disconnect the mains, wait, then connect an earthing stick to the electrode and leave it there while you work.
4. Mains wiring (230 V) is work for a qualified electrician.
5. Voltages above about 5 kV in vacuum can produce X-rays. Ask your radiation safety officer before you use them.
6. Never work alone on high voltage. Follow the rules of your institute; they take priority over this book.

# Ten minutes without hardware

You need a PC with Ubuntu or Debian Linux, about 1.5 GB of free disk space and an internet connection.

Unpack `lab-epics.zip`, open a terminal in the folder, and run:

```sh
sudo apt install git build-essential perl python3-venv libreadline-dev \
     libtirpc-dev rpcsvc-proto libxcb-cursor0
./install.sh
./lab demo
```

The installation took 6 to 9 minutes on a two-core machine. It downloads and compiles EPICS itself. Everything stays in this one folder; to uninstall, delete it.

`./lab demo` starts a simulator, three EPICS servers and the operator screen.

![The Overview page. Blue means active, grey means off. Click any part to open its details.](screens/overview.png){width=100%}

Now try your first experiment:

1. **Wait about 20 seconds.** The simulated pumps bring the pressure down from 10^-3^ mbar.
2. Open **Control** on the left. Next to *HV Einzel*, type `850`, press Enter, and click **On**. The voltage climbs at the ramp speed.
3. Click **Open** next to *Valve Gate*. On the Overview page the beam line becomes solid.
4. Open a second terminal in the same folder and spoil the vacuum:

   ```sh
   ./lab simulate set Pressure:Trap 1e-3
   ```

5. The high voltage drops to 0 and the valve closes. The Alarms page says why.
6. Repair the vacuum: `./lab simulate free Pressure:Trap`. The voltage stays off until **you** click On. That is intended.
7. Switch the lens on again, open **Scan** and click **Start scan**. The program looks for the best lens voltage. The simulated answer is 850 V.

![A scan of the simulated einzel lens. Every point is also saved to a CSV file.](screens/scan.png){width=100%}

Close the window. Everything stops.

# Plan the laboratory

## The four layers

![Every request travels through the same four layers.](figures/system_en.png){width=100%}

EPICS (Experimental Physics and Industrial Control System) is free software used at many accelerators and telescopes. Its idea is simple: **every value in the lab gets a name**, such as `LAB:HV:Mirror1:VMon`, and any program on the network can ask for that name.

| Word | Meaning |
|:--|:--|
| **PV** (process variable) | one named value: a pressure, a voltage, an on/off command |
| **IOC** (input/output controller) | a small program that talks to devices and serves PVs |
| **Channel Access** | the network language between IOCs and screens |
| **Record** | the description of one PV inside an IOC |
| **Interlock** | a rule that switches something off when a condition is lost |

## Before you buy: seven questions

Write the answers down. They become your `mylab.yaml` in chapter 9.

1. Which vacuum chambers are there, and what pressure do you expect in each?
2. Which electrodes need voltage: how many volts, which polarity, how much current?
3. How fast must a voltage change? The control described here updates outputs five times a second. Fast switching, such as MR-TOF mirror pulsing, needs a pulse generator and HV switches; EPICS only sets their parameters.
4. Which RF frequencies and amplitudes are needed?
5. What must switch off when something fails? Make a list: *output, condition, limit*.
6. Which instruments do you already own? Note the exact model and its interface (LAN, RS-232, RS-485, USB, GPIB, 0 to 10 V).
7. Who may change values, and from which PCs?

## Give everything a name

Good names are the most valuable part of a control system. Use `Group:Place:What`, always in the same order:

| Good | Not so good | Why |
|:--|:--|:--|
| `Pressure:Trap` | `Gauge3` | the gauge may be replaced, the place stays |
| `HV:Mirror1:VMon` | `voltage_new` | says what it is and what is measured |
| `Valve:Gate` | `VE20` | a visitor understands it |

Names may contain letters, digits, `_`, `-`, `+` and `:`. The endings `VSet`, `VMon` and `OnOff` are the ones used in the older IGISOL files, so existing scripts need only a new prefix.

## Cabinet

![Keep signals and high voltage apart, and connect everything to one earth point.](figures/rack_en.png){width=88%}

# What to buy, and where {#buy}

## How to use this list

The models are **examples that fit this book**, not the only choice. Check three things before ordering: the exact order number including the suffix, the interface you need, and the ranges.

- **Manufacturer link**: photographs, data sheet, manual, and a list of dealers for your country.
- **Prices** are given only where I saw one in a shop, on 25 December 2026, without tax. They change. For everything else, ask for a quotation.
- **In Finland**: RS and other distributors deliver WAGO, Moxa and safety parts. Vacuum and high-voltage makers sell through their own offices.
- **In China**: use the manufacturer's Chinese site or its authorised dealer, for example [Moxa China](https://www.moxa.com.cn/), [Keysight China](https://www.keysight.com.cn/) or [RS Hong Kong](https://hkcn.rs-online.com/web/p/plcs-programmable-logic-controllers/2885276). Be careful with marketplace offers of safety parts and vacuum gauges.

## Stage 1: a learning bench without danger

With these parts you can do chapters 5 to 9 at 24 V, without high voltage or vacuum. I recommend it: mistakes here cost nothing.

| Part | For | Example | Links |
|:--|:--|:--|:--|
| PC with two network ports | runs EPICS | any PC with Ubuntu 24.04 | your institute |
| Network switch, 8 ports | lab network | any unmanaged switch | your institute |
| Modbus coupler | the head of a WAGO station | WAGO 750-362 | [maker](https://www.wago.com/global/i-o-systems/fieldbus-coupler-modbus-tcp/p/750-362), [RS, 320 EUR](https://ie.rs-online.com/web/p/plcs-programmable-logic-controllers/2885276) |
| 24 V field feed | power for valves and contacts | WAGO 750-602 | [maker](https://www.wago.com/750-602) |
| 8 digital inputs | end switches, door, water | WAGO 750-430 | [maker](https://www.wago.com/global/i-o-systems/8-channel-digital-input/p/750-430) |
| 8 digital outputs | valves, pumps | WAGO 750-530 | [maker](https://www.wago.com/global/i-o-systems/8-channel-digital-output/p/750-530) |
| 4 analog inputs | gauges, monitors | WAGO 750-457 (±10 V) | [maker](https://www.wago.com/750-457), [manual](https://www.wago.com/wagoweb/documentation/750/eng_manu/modules/m07500457_00xx0000_0en.pdf) |
| 4 analog outputs | set values | WAGO 750-559 (0 to 10 V) | [maker](https://www.wago.com/global/i-o-systems/4-channel-analog-output/p/750-559), [manual](https://www.wago.com/wagoweb/documentation/750/eng_manu/modules/m07500559_00xx0000_0en.pdf) |
| End module | required at the end of the rail | WAGO 750-600 | [maker](https://www.wago.com/us/controllers-bus-couplers-i-o/end-module/p/750-600) |
| 24 V supply | power | WAGO 787-722, 5 A | [maker](https://www.wago.com/global/power-supply-modules/power-supply/p/787-722) |
| Small parts | | DIN rail, 0.5 to 1.5 mm² wire, ferrules, fuse terminals, lamp, push button, multimeter | any electronics dealer |

## Stage 2: vacuum

| Part | For | Example | Links |
|:--|:--|:--|:--|
| Full-range gauge | 10^-9^ to 1000 mbar | Pfeiffer PKR 361 | [data sheet](https://www.ajvs.com/library/PKR361_KF25_PTT03140010.en.pdf), [manual](https://www.ajvs.com/library/Pfeiffer_Vacuum_PKR_361_IKR_361.pdf), [maker](https://www.pfeiffer-vacuum.com/) |
| Pirani gauge | foreline | Pfeiffer TPR 280 family | [maker](https://www.pfeiffer-vacuum.com/) |
| Gauge controller (instead of WAGO inputs) | display and serial output | TPG 361 / 362 | [protocol](https://www.oir.caltech.edu/twiki_oir/pub/Palomar/ZTF/PressureGauge/TPG_361_Communications_Protocol_Manual.pdf), [Inficon version](https://www.inficon.com/en/products/vacuum-gauge-and-controller/tpg36x) |
| Turbo pump with drive | high vacuum | HiPace 80 with TC 110 | [drive manual](https://www.idealvac.com/files/brochures/Pfeiffer_TC_110_Operating_Instructions.pdf) |
| Gate valve, pneumatic, with position indicator | separates chambers | VAT series 01.0 | [maker](https://www.vatgroup.com/series/mini-uhv-gate-valve) |
| Solenoid valve | small gas lines (not a gate valve) | Bürkert 6011 | [maker](https://www.burkert-usa.com/en/products/134111) |
| Serial-to-network converter | gauges and instruments with RS-232 or RS-485 | Moxa NPort 5150 | [maker](https://www.moxa.com/en/products/industrial-edge-connectivity/serial-device-servers/general-device-servers/nport-5100-series/nport-5150), [quick guide](https://www.moxa.com/getmedia/52728e78-d95c-468d-9cd7-7dfc478dad88/moxa-nport-5100-series-qig-v4.3.pdf) |

## Stage 3: high voltage and RF

| Part | For | Example | Links |
|:--|:--|:--|:--|
| Safety relay | cuts the high voltage | Pilz PNOZ s4 | [maker](https://www.pilz.com/en-INT/products/relay-modules/safety-relays-protection-relays/pnozsigma-safety-relays), [manual](https://www.pilz.com/download/open/OM_PNOZ_s4_21396-EN-23.pdf) |
| Multi-channel HV supply | electrodes, MCP | iseg SHR, NHR, EHS | [maker](https://iseg-hv.com/en/products/detail/EHS), [commands](https://iseg-hv.com/download/SOFTWARE/isegSCPI/SCPI_Programmers_Guide_en.pdf) |
| HV crate | many channels | WIENER MPOD | [maker](https://www.wiener-d.com/product/mpod-full-size-crate/) |
| HV feedthrough, SHV-5 | into the chamber, 5 kV | MDC 9232005 (DN 16 CF) | [shop, 184 USD](https://www.mdcprecision.com/9232005-shv-5-coaxial-feedthrough-1-pin-exposed-grounded-shield-1-33-inch-conflat-flange-dn16cf), [others](https://www.accuglassproducts.com/coaxial/shv-5-coaxial) |
| Function generator with LAN | RFQ, excitation | Keysight FG33530 or Rigol DG1000Z | [Keysight guide](https://www.keysight.com/us/en/assets/9925-01347/programming-guides/FG33530-Series-Arbitrary-Waveform-Generator-Programming-Guide.pdf), [Rigol guide](https://intranet.ee.ucl.ac.uk/facilities/teaching-lab/dg1000z-programming-guide.pdf) |
| Picoammeter | beam current on a Faraday cup | RBD 9103 | [maker](https://www.rbdinstruments.com/products/picoammeter.html) |
| Home-made sensors | temperature, humidity, light | Arduino UNO R4 WiFi | [guide](https://docs.arduino.cc/tutorials/uno-r4-wifi/cheat-sheet) |

## How many modules?

Count your channels, add 20 % spare, and round up to whole modules. For the example beamline:

| Signal | Needed | With spare | Modules |
|:--|--:|--:|:--|
| Digital in (2 end switches, water, door) | 4 | 5 | 1 × 750-430 (8) |
| Digital out (2 pumps, valve) | 3 | 4 | 1 × 750-530 (8) |
| Analog in, WAGO1 (2 gauges, temperature) | 3 | 4 | 1 × 750-457 (4) |
| Analog in, WAGO2 (3 monitors) | 3 | 4 | 1 × 750-457 (4) |
| Analog out, WAGO2 (3 set values) | 3 | 4 | 1 × 750-559 (4) |

The numbers in the example file are larger because the example assumes more modules on the rail. Your file must state what is really fitted. `./lab probe` checks that.

# Get to know the devices

## WAGO: many small signals, one network address

![A WAGO 750 station.](figures/wago_en.png){width=100%}

The coupler finds the modules by itself and makes a table of their values. The PC reads and writes this table over the network with Modbus TCP.

- **System power and field power are separate.** The coupler gets 24 V directly; the modules' field side gets 24 V through a feed module such as the 750-602.
- **Order matters.** Modules of the same kind are numbered from left to right. If you add a module in the middle, the channel numbers behind it change.
- **Counting starts at 0** in this book: `ai: 0` is the first analog input.
- **The end module is required.** Without it the station does not run.

What the numbers mean, from the 750-457 manual: +10 V is 32752 counts, 0 V is 0, and −10 V is −32768. The resolution is 12 bits plus sign, about 2.4 mV. For a 5000 V supply this is 1.2 V, so do not expect better.

**Watchdog.** If the PC or the cable fails, a WAGO keeps its last outputs. The coupler has a watchdog that notices this, but [it is not enabled by default](https://www.manualslib.com/manual/1609840/Wago-750-341.html?page=152) (that manual is for the 750-341; check yours). Switch it on in the coupler's web page and test it: pull the network cable and see whether the outputs go to 0.

## Vacuum gauges

Most modern gauges give 0 to 10 V, where equal steps in voltage mean equal *factors* in pressure:

$$p = 10^{\,1.667\,U - 11.33}\ \text{mbar} \qquad \text{(PKR 251, PKR 361; } U \text{ in volts)}$$

| Signal | Pressure | Meaning |
|--:|--:|:--|
| 0 V | (4.7 × 10^-12^) | **gauge is off.** Not a pressure! |
| 2.6 V | 1.0 × 10^-7^ mbar | good high vacuum |
| 5.0 V | 1.0 × 10^-3^ mbar | a pump problem |
| 8.6 V | 1.0 × 10^3^ mbar | air |
| above 9.5 V | none | sensor broken |

The first row is a trap. A gauge without power would report the best vacuum in the world. This system therefore calls every signal outside the valid range *invalid*, and an invalid value blocks interlocks. The old IGISOL files did not do this (chapter 14).

## High-voltage supplies

![Analog control or network control.](figures/supply_en.png){width=100%}

**Analog modules** are simple and robust, but you see only what the monitor output tells you. **Network supplies** also report current and status, and they ramp by themselves. Choose network supplies for new equipment if the budget allows.

## Everything with a text interface

Generators, meters, counters and many supplies understand SCPI: short text lines such as `FREQ 650000` or `MEAS:VOLT?`. Keysight instruments [use TCP port 5025](https://www.keysight.com/hk/en/lib/resources/user-manuals/direct-instrument-connection-using-lan-572739.html), and each line ends with a line feed.

![From generator to ions.](figures/generator_en.png){width=100%}

# Wiring, step by step

Work with everything switched off. Label both ends of every wire **before** you connect it. After each section, check with a multimeter, then tick it off.

## 24 V power

![One supply, four fused branches.](figures/power_en.png){width=100%}

1. Mount the supply, fuse terminals and WAGO on the DIN rail.
2. Let an electrician connect the mains side.
3. Wire the four branches. Red for +24 V, black for 0 V.
4. With **no** branch connected, switch on and measure 24 V. Switch off.
5. Connect one branch at a time, and measure again each time.

The fuse values are examples. Choose each one from the current of its branch and the wire size.

## Vacuum gauge to WAGO

![PKR 361 to a 750-457 input.](figures/gauge_en.png){width=100%}

| Gauge pin | Function | Goes to |
|:--|:--|:--|
| 1 | identification | not connected |
| 2 | signal + | 750-457 terminal 1 (AI 1) |
| 3 | signal − | 750-457 terminal 2 (ground) |
| 4 | supply, 14.5 to 30 V | +24 V, fused at 1 A or less |
| 5 | supply 0 V | 0 V |
| 6 | screen | earth, at the cabinet end only |

Source: [PKR 361 manual](https://www.ajvs.com/library/Pfeiffer_Vacuum_PKR_361_IKR_361.pdf). Other channels of the 750-457: AI 2 = 5 and 6, AI 3 = 3 and 4, AI 4 = 7 and 8 ([WAGO manual](https://www.wago.com/wagoweb/documentation/750/eng_manu/modules/m07500457_00xx0000_0en.pdf)).

**Check:** in air the signal is about 8.6 V.

## Serial instrument to the network

![TPG 361 through a serial server.](figures/serial_en.png){width=100%}

1. Connect the serial server directly to the PC. The Moxa NPort starts at address `192.168.127.254`, with the password `moxa`. Change this password.
2. In its web page set the new address, for example `192.168.50.22`, the mode **TCP Server**, and the data port **4001**.
3. Set the serial side: 9600 baud, 8 data bits, no parity, 1 stop bit for a TPG 361 on RS-485.
4. Connect the instrument. If nothing answers on RS-232, swap wires 2 and 3.

![What travels on a serial line: one start bit, the data, a parity bit if chosen, a stop bit. Both ends must agree on all of it. Picture: Arduino documentation, CC BY-SA 4.0.](pictures/arduino_uart.png){width=70%}

**RS-485 with several devices.** Connect A to A, B to B and ground to ground, from one device to the next like a chain, not like a star. Put 120 Ω at both ends. Some makers swap the names A and B: if nothing answers, exchange the two wires.

![RS-485 between two small industrial controllers, with their 24 V supply. Such a controller speaks Modbus, like the WAGO. Picture: Arduino documentation, CC BY-SA 4.0.](pictures/arduino_opta_rs485.png){width=80%}

A serial port of the PC works too. Then the address in `mylab.yaml` is `"/dev/ttyUSB0@9600"`.

## High-voltage supply, analog

| WAGO | Supply | Note |
|:--|:--|:--|
| 750-559, output | V set, 0 to 10 V | terminal numbers: see the print on the module |
| 750-457, input | V mon, 0 to 10 V | |
| ground of **both** modules | signal ground | not the housing |

**Check before connecting the electrode.** Set 1 % of the range and compare the supply's own display with a suitable high-voltage probe.

## Gate valve

![Output, solenoid, air, end switches.](figures/valve_en.png){width=100%}

- The **diode** across the coil absorbs the voltage pulse when the coil switches off. The ring side goes to +24 V. Many connectors have it built in.
- Each end switch connects +24 V to a digital input.
- **Choose the safe position.** Decide what the valve must do when power or air fails, and order it that way: normally closed for most beamlines.

**Check:** move the valve by hand control or air; the correct input lamp must light in each position.

## Pumps

![Pumping system.](figures/pump_en.png){width=100%}

The HiPace drive unit TC 110 has a 15-pin connector with 24 V signals: inputs for start and standby, and an output that becomes active at 80 % of full speed. The pin numbers depend on the version; use the table in *your* manual.

**Over the serial line** you get more: speed, power, current and temperature, and on/off. The drive speaks the [Pfeiffer Vacuum protocol](https://manualshive.com/en/manual/pfeiffer/tc-110-pb/1534855?page=31) on RS-485.

![A turbo pump through a serial server.](figures/turbo_en.png){width=100%}

1. Connect D+ to D+ and D− to D−. The pin numbers are in the manual of your drive.
2. Set the serial server to two-wire RS-485. Look up the speed of the line in the drive's manual.
3. Each drive on one line needs its own address, 1 to 255. It is set in the drive.
4. The drive must allow commands from the serial line, and its *motor pump* setting must be on. Both are in its parameter list.

In `mylab.yaml` this is `type: pfeiffer`, and `channel` is the address.

STOP ALL does not stop the pumps in the example file (`on_stop: keep`). Losing the pumps in an emergency would make things worse.

## The safety circuit {#hardware-safety}

![This circuit must work with the computer switched off.](figures/safety_en.png){width=100%}

1. Emergency stop and door switch each have **two** contacts. They open when pressed or when the door opens.
2. They are wired in series into both channels of the safety relay (S11–S12 and S21–S22 on a PNOZ s4).
3. The relay's safety contacts switch off the mains contactor of the HV rack and the interlock input of the supplies.
4. One spare contact tells the WAGO that the cage is closed. This is for information only.
5. After an emergency stop, somebody must press **Reset**.

Have the circuit designed or checked by a person who is responsible for machine safety. Test it every month, and write the date down.

# Network and installation

## One small network for the lab

![The lab network is separate from the institute network.](figures/network_en.png){width=100%}

Control devices have weak passwords or none. Keep them on their own switch, never on the internet or the institute network.

1. Make a table of addresses. The book uses `192.168.50.x`: PCs from .2, WAGO from .11, serial servers from .21, supplies from .31, instruments from .41.
2. Give the PC's second network card a fixed address:

   ```sh
   nmcli device                     # find the name of the card, e.g. enp3s0
   sudo nmcli connection add type ethernet ifname enp3s0 con-name lab \
        ipv4.method manual ipv4.addresses 192.168.50.2/24
   sudo nmcli connection up lab
   ```

3. Give each device its address, **one device at a time**:

| Device | How |
|:--|:--|
| WAGO 750-362 | Address switch on the front: 1 to 254 sets the last number. Then open the coupler's web page to set the other numbers. [The first login is](https://support.gridx.ai/en/articles/626047-wago-750-362-fieldbus-coupler) `admin` / `wago`; change it. Switch the coupler off and on after changing the switch. |
| Moxa NPort | web page at `192.168.127.254` |
| iseg | starts at `192.168.16.221`, or `192.168.16.13` for HPS 300/800 W; data port 10001 |
| Generator | menu *Utility*, *LAN* or *I/O* on the front panel |

   To reach a device that still has a foreign address, give the PC a temporary second address in the same range, for example `sudo ip address add 192.168.127.1/24 dev enp3s0`.

4. Test each one with `ping 192.168.50.11`.

## Install everything with one command

```sh
./install.sh
```

The script checks the tools, downloads fixed versions, compiles them, and makes a private Python environment. You can run it again at any time.

| Part | Version | What it does |
|:--|:--|:--|
| [EPICS Base](https://github.com/epics-base/epics-base) | 7.0.10 | the core: records, IOC, `caget`, `caput` |
| [asyn](https://github.com/epics-modules/asyn) | R4-46 | network and serial connections |
| [modbus](https://epics-modbus.readthedocs.io/) | R3-5 | WAGO and other Modbus devices |
| [StreamDevice](https://github.com/paulscherrerinstitute/StreamDevice) | 2.8.26 | instruments with text or byte messages |
| [autosave](https://github.com/epics-modules/autosave) | R6-0 | remembers set values |

## Or install EPICS by hand

Do this once if you want to understand it. These are the same steps that `install.sh` performs. The official guide is [here](https://docs.epics-controls.org/en/latest/getting-started/installation-linux.html).

**1. EPICS Base**

```sh
mkdir -p ~/epics && cd ~/epics
git clone --recurse-submodules -b R7.0.10 https://github.com/epics-base/epics-base base
make -C base -j4
```

**2. Tell your terminal where it is.** Add these lines to `~/.bashrc`, then open a new terminal:

```sh
export EPICS_BASE=~/epics/base
export EPICS_HOST_ARCH=$($EPICS_BASE/startup/EpicsHostArch)
export PATH=$EPICS_BASE/bin/$EPICS_HOST_ARCH:$PATH
```

**3. Test it.** `softIoc` is a ready-made IOC. You should see the prompt `epics>`. Leave it with `exit`.

**4. The driver modules**

```sh
cd ~/epics
git clone -b R4-46  https://github.com/epics-modules/asyn
git clone -b R3-5   https://github.com/epics-modules/modbus
git clone -b 2.8.26 https://github.com/paulscherrerinstitute/StreamDevice stream
cat > RELEASE.local <<EOF
EPICS_BASE=$HOME/epics/base
SUPPORT=$HOME/epics
ASYN=$HOME/epics/asyn
MODBUS=$HOME/epics/modbus
CALC=
PCRE=
SNCSEQ=
IPAC=
SSCAN=
EOF
echo "TIRPC=YES" > asyn/configure/CONFIG_SITE.local
make -C asyn -j4 && make -C modbus -j4
make -C stream configure.install src.install
```

The empty lines switch off extras that are not needed. Without them the build stops with "cannot find".

# Learn EPICS in one hour

Skip this chapter if you only want to use the system. Read it if you want to change it.

![Servers (IOC) and operator screens (CWS) on one network. Picture: EPICS documentation, EPICS Open License.](pictures/epics_system.png){width=50%}

![Inside an IOC. The database holds the records, scanners run them in time, and drivers talk to the hardware. Picture: EPICS documentation, EPICS Open License.](pictures/epics_ioc.png){width=60%}

![A PV is more than a number.](figures/pv_en.png){width=100%}

## Your first IOC

Write a file `first.db`:

```
record(ao, "DEMO:Set") {
    field(DESC, "Wanted voltage")
    field(EGU,  "V")
    field(DRVL, "0")
    field(DRVH, "100")
    field(FLNK, "DEMO:Double")
}
record(calc, "DEMO:Double") {
    field(INPA, "DEMO:Set")
    field(CALC, "A*2")
    field(HIGH, "150")
    field(HSV,  "MINOR")
}
```

If you installed with `./install.sh`, first run this in the lab-epics folder, in both terminals: `export PATH=$PWD/support/base/bin/linux-x86_64:$PATH`.

Start it with `softIoc -d first.db`. In a second terminal:

```
$ caput DEMO:Set 80
Old : DEMO:Set                       0
New : DEMO:Set                       80
$ caget -a DEMO:Double
DEMO:Double                    2026-12-25 03:56:47.233944 160 HIGH MINOR
$ caput DEMO:Set 500
Old : DEMO:Set                       80
New : DEMO:Set                       100
```

You have just seen the four most important ideas:

- **Limits live in the IOC** (`DRVH`). You asked for 500 and got 100. No screen can go around this.
- **Records are linked.** Writing `DEMO:Set` processed `DEMO:Double`, because of `FLNK`.
- **Every value carries its alarm state.** `HIGH MINOR` appeared by itself.
- **Every value carries its time.**

## The records used in this system

| Record | Use | Important fields |
|:--|:--|:--|
| `ai`, `ao` | number in, number out | `EGU`, `PREC`, `HIHI`, `HIGH`, `LOW`, `LOLO`, `DRVH`, `DRVL` |
| `bi`, `bo` | yes/no in, yes/no out | `ZNAM`, `ONAM` (the two words) |
| `mbbi` | one of several states | `ZRST`, `ONST`, ... |
| `calc` | formula | `INPA` to `INPL`, `CALC` |
| `calcout` | formula that also writes | `OOPT` (when to write), `OCAL`, `OUT` |
| `seq` | several writes in order | `DOL1`, `LNK1`, ... |

`SCAN` says when a record works: `".2 second"`, `"I/O Intr"` (when data arrives) or `"Passive"` (when asked).

## Severity: the most important field

| Severity | Number | Meaning | Effect here |
|:--|:--|:--|:--|
| NO_ALARM | 0 | fine | |
| MINOR | 1 | look at it | amber |
| MAJOR | 2 | act | red |
| INVALID | 3 | **the value must not be believed** | purple, blocks interlocks |

A rule for all your future EPICS work: *an interlock must test the severity as well as the value.* When a link breaks, a `calc` record keeps its **old value** and only turns INVALID. Comparing the value alone would then compare the past.

## How the computer talks to the devices

### Modbus TCP (WAGO)

![Real bytes, as sent on the cable.](figures/modbus_en.png){width=100%}

| Function | Does | Used for |
|:--|:--|:--|
| 1 | read outputs (bits) | read-back of digital outputs, from address 512 |
| 2 | read inputs (bits) | digital inputs, from 0 |
| 4 | read registers | analog inputs from 0, read-back of analog outputs from 512 |
| 5 | write one bit | one digital output |
| 6 | write one register | one analog output |

The offset 512 (hexadecimal 200) is [special to WAGO](https://epics.anl.gov/tech-talk/2012/msg00183.php). The EPICS driver knows it when its last argument contains the word `Wago`.

### Text over a socket (SCPI)

You can talk to an instrument by hand, which is the best first test. Install `netcat-openbsd` and type:

```
$ nc 192.168.50.41 5025
*IDN?
FREQ?
```

In EPICS, StreamDevice does the same. This is a complete protocol:

```
Terminator = LF;
get { out "\$1"; in "%f"; }
set { out "\$1 %.\$2f"; }
```

### iseg

From the [iseg SCPI guide](https://iseg-hv.com/download/SOFTWARE/isegSCPI/SCPI_Programmers_Guide_en.pdf), version 3.3. Channels count from 0, and lines end with CR LF.

| You send | It answers | Meaning |
|:--|:--|:--|
| `:VOLT 1000,(@0)` | | set 1000 V on channel 0 |
| `:VOLT ON,(@0)` | | switch on |
| `:READ:VOLT? (@0)` | `1.00000E3V` | the set value |
| `:MEAS:VOLT? (@0)` | `0.99987E3V` | the measured value |
| `:READ:CHAN:STATUS? (@0)` | a whole number | this system reads "is on" from bit 3 (value 8). Compare it once with your device. |

### TPG gauge controller

| PC sends | Controller answers |
|:--|:--|
| `PR1` and CR | ACK, CR LF |
| ENQ (one byte, 05) | `0,+8.1000E-08` CR LF |

The first digit is the status: 0 good, 1 under range, 2 over range, 3 sensor error, 4 sensor off, 5 no sensor, 6 wrong identification. Only 0 is accepted here. **Under range therefore also blocks the interlocks**, although it usually means very good vacuum. This is deliberate: the safe side.

### VACOM ATMIGRAF

Frames of 24 bytes with a CRC-16 checksum. The IOC rejects every frame with a wrong checksum.

# Describe your lab

Everything about your lab is in **one file**, `mylab.yaml`. From it the program makes the EPICS databases, start-up scripts, interlocks, screen, web page, logger and simulator. Never edit files in `build/`.

## The boxes

```yaml
devices:
  WAGO1:  {type: wago, address: "192.168.50.11:502", ioc: vacuum,
           ai: 8, di: 8, do: 8, verified: no}
  GAUGE2: {type: tpg,  address: "192.168.50.22:4001", ioc: vacuum, verified: no}
```

| Key | Meaning |
|:--|:--|
| `type` | `wago`, `scpi`, `iseg`, `tpg`, `vacom` or `pfeiffer` |
| `address` | `"IP:port"`, or `"/dev/ttyUSB0@9600"` for a serial port (not for WAGO) |
| `ioc` | which server talks to it. One box belongs to exactly one server. |
| `ai`, `ao`, `di`, `do` | how many channels are fitted (WAGO only) |
| `ending` | end of line for `scpi`: `lf` (if left out), `cr` or `crlf` |
| `counts` | counts at full analog signal. Leave it out for 32767. |
| `verified` | `yes` only after you have checked this box (chapter 10) |

**How many IOCs?** One per subsystem. Then you can restart high voltage without disturbing the vacuum.

## The channels

```yaml
groups:
  High voltage:
    HV:Mirror1:
      kind: supply
      device: WAGO2
      ao: 0                 # output that sets the voltage
      ai: 0                 # input that measures it
      range: 5000           # volts at 10 V signal
      max: 4200             # the operator cannot go higher
      ramp: 200             # volts per second
      interlock: ["Pressure:Trap < 1e-5", "Cage:Closed == 1"]
```

| Kind | What it is | Device types | Settings |
|:--|:--|:--|:--|
| `supply` | voltage or current with ramp | wago, scpi, iseg | `range`, `max`, `ramp`; wago: `ao`, `ai`; iseg: `channel`; scpi: `set`, `read`, `output`, `current` |
| `valve` | valve, with or without end switches | wago | `do`, `opened`, `closed`, `travel` |
| `switch` | relay, pump, RF output | wago, scpi, pfeiffer | `do`, `set` or `channel`; `on_stop: keep`; `pulse: 5` goes back to off after 5 s |
| `pressure` | vacuum gauge | wago, tpg, vacom | wago: `ai`, `gauge` (`pkr251`, `pkr361`, `tpr280`); tpg: `channel` 1 or 2; `warn` |
| `analog` | temperature, flow, counts | wago, scpi, pfeiffer | `from` and `to`, or `scale`; `low`, `lolo`, `high`, `hihi`; pfeiffer: `read` = `speed`, `power`, `current` or `temperature` |
| `digital` | contact | wago | `di`, `labels`, `alarm_when` |
| `setting` | number kept by an instrument | scpi | `set`, `min`, `max`, `decimals` |

Other useful settings for a supply:

- `polarity: negative`: you type and read positive numbers, the program sends the minus sign (iseg and scpi).
- `tolerance`: how far the measured value may differ before an alarm (2 % of the range if left out).
- `ramp_max`: the fastest ramp an operator may choose (five times `ramp` if left out).
- `resolution`: the smallest step your supply really makes, if it rounds.
- Without `ai`, a WAGO supply has no measurement: `VMon` only repeats the output. Use this only when nothing measures the voltage.

## Interlocks

`interlock` is a list of up to five conditions. **All** must be true.

- Write `Name < number`, `>`, `<=`, `>=` or `==`. Use spaces around the sign.
- The name must exist in the file. `./lab check` refuses a name with a typing error.
- A missing or invalid value counts as **false**.
- If the other server is silent for more than 3 seconds, the condition is false.

![What an output can do.](figures/states_en.png){width=100%}

Three rules are built in:

1. **Starting an IOC changes nothing.** The program reads the hardware first and continues from there.
2. **An old command is never sent again.** If a WAGO loses power, its outputs stay off until someone switches them on.
3. **A trip stays.** The output goes to 0 at once, and a person must switch it on again.

## The drawing on the Overview page

```yaml
beamline:
  - {draw: source,   name: "Ion source", pressure: Pressure:Source, inside: [HV:Source]}
  - {draw: lens,     name: "Einzel lens", channel: HV:Einzel}
  - {draw: valve,    name: "Gate valve", channel: Valve:Gate}
  - {draw: chamber,  name: "MR-TOF", pressure: Pressure:Trap, pump: Pump:Trap,
                     inside: [HV:Mirror1, HV:DriftTube, HV:Mirror2]}
  - {draw: detector, name: "MCP", channel: HV:MCP, signal: Detector:Counts}
```

The parts appear from left to right. Leave the section out, and the program draws a simple picture by itself.

## Procedures

A procedure is a fixed list of steps, so that a start-up is done the same way every time.

```yaml
procedures:
  High voltage up:
    steps:
      - ask: "Is nobody inside the cage, and is the door closed?"
      - wait: "Pressure:Trap < 1e-6"
        within: 600                       # seconds, then it gives up
      - set: {HV:MCP: 0}
      - on: [HV:Source, HV:MCP]
      - set: {HV:Source: 2000}
      - climb: {channel: HV:MCP, to: 1500, step: 100, hold: 30}
    if_it_fails:
      - off: [HV:MCP, HV:Source]
```

| Step | Does |
|:--|:--|
| `ask` | shows a question and waits for a person |
| `wait` | waits for a condition, at most `within` seconds (600 if left out) |
| `on`, `off` | switches, then checks that it happened |
| `set` | sets values, then waits until they have arrived |
| `climb` | raises one supply slowly; `hold` is the pause at each step |
| `pause` | waits some seconds |

A procedure can do no more than an operator: limits, ramps and interlocks still apply. It stops if a step fails or if an output it switched on goes off, and then does `if_it_fails`.

**A supply remembers its last value.** Before a slow `climb`, set it to 0 first, as above. Otherwise it goes straight to the old voltage when it is switched on.

## Messages to your phone or by e-mail

![The watcher.](figures/watch_en.png){width=100%}

```yaml
alerts:
  after: 10                 # seconds a problem must last
  repeat: 60                # minutes until a reminder, 0 = none
  webhook: $LAB_WEBHOOK
```

The example uses [ntfy](https://docs.ntfy.sh/publish), a free service with a phone app:

1. Install the app and subscribe to a topic with a long random name. Anyone who knows the name can read it, so treat it as a password.
2. Write a file `secrets.env` next to `mylab.yaml` with one line: `LAB_WEBHOOK=https://ntfy.sh/your-long-random-name`
3. Run `./lab alert-test`.
4. Run `./lab restart`.

For Slack or Mattermost add `format: slack` and use the address of an incoming web hook. For e-mail use the lines in the example file; the password goes into `secrets.env` too.

Messages leave your building. Ask your institute whether that is allowed. The lab network needs a way out for them; if it has none, use the mail server of your institute.

Only red and purple states are sent, not warnings. In simulation nothing is sent, but the logbook shows what would have been. **An alert is a help, not a safety device:** a dead PC or network sends nothing.

## Check and start

```sh
./lab check          # finds mistakes and explains them
./lab restart        # uses the new file, still simulated
./lab gui
```

Example of a mistake that `check` finds:

```
Please fix mylab.yaml:
  - HV:Mirror1: interlock uses 'Pressure:Tarp', which is not a channel in this file.
  - HV:Mirror2: WAGO2 ao 0 is already used by HV:Mirror1.
```

# First switch-on

Do this slowly, one box at a time, with **no** high voltage connected to electrodes. Print the chapter and fill in the tables.

## Step 1: can the PC reach the box?

```sh
./lab probe --hardware
```

This only reads. It never changes an output, so it is allowed before a box is marked `verified`.

```
  WAGO1      ok    coupler 750-362, fitted: 0 ao, 8 ai, 8 do, 8 di
  WAGO2      FAIL  ... CHECK: ai is 16 in mylab.yaml but 12 on the rail
  HVPS1      FAIL  no answer in 2 s. Wrong address, box off, cable, or already in use by an IOC?
```

(The first lines come from the simulator. The module count comes from status registers of the coupler, and this has not been tried on a real WAGO. If the module counts look wrong but the rail is right, trust the rail.)

## Step 2: is every input right?

1. Set `verified: yes` for this box. Take the other boxes and their channels out of the file for now, or finish all probes first.
2. Start with `./lab start --hardware` and open `./lab gui --hardware`. The badge must say **REAL HARDWARE**.
3. Change each input for real and compare it with an independent instrument.

| Input | What I did | Independent instrument | Screen | Good? |
|:--|:--|:--|:--|:--|
| Pressure:Trap | in air | 8.6 V on the multimeter | | |
| Cage:Closed | opened the door | | | |
| | | | | |

## Step 3: is every output right?

Begin with 1 % of the range, then 10 %, then 50 %.

| Output | Set | Display of the supply | Screen (VMon) | Good? |
|:--|:--|:--|:--|:--|
| HV:Mirror1 | 50 V | | | |
| HV:Mirror1 | 500 V | | | |

If the factor is wrong everywhere, `range` is wrong. If only the measured value is wrong, look at the monitor output of the supply.

## Step 4: does every interlock really work?

Cause each fault **for real**. A test that you only imagine is not a test.

| Test | Expected | Seen | Date |
|:--|:--|:--|:--|
| Raise the pressure above the limit (small leak) | output at 0, *Tripped* | | |
| Switch the gauge off | *no valid data*, output at 0 | | |
| Open the cage door | hardware cuts the HV; screen shows *Tripped* | | |
| Press the emergency stop **with the PC switched off** | HV is off | | |
| Stop the vacuum server: `./lab stop vacuum --hardware` | HV at 0 within a few seconds | | |
| Pull the network cable of the WAGO | outputs at 0 if the watchdog is set | | |
| Close the valve's air supply | *Fault* after the travel time | | |

## Step 5: allow only your control PCs

```yaml
control_hosts: ["192.168.50.2", "192.168.50.3"]
```

All other PCs can then read but not write. EPICS compares the real IP address, not the name a PC claims to have.

## Step 6: start at boot

```sh
./lab services --hardware
```

This writes one service file per IOC and prints the three commands that install them. Each IOC restarts by itself after a crash. Restarting does not change your voltages.

# Daily operation

## The screen

| Page | Keys | Use it to |
|:--|:--|:--|
| Overview | Ctrl+1 | see everything at a glance; click a part for details |
| Control | Ctrl+2 | set values, switch on and off |
| Trends | Ctrl+3 | look back up to 7 days, save as CSV |
| Alarms | Ctrl+4 | see what is wrong **and what to do** |
| Interlocks | Ctrl+5 | see which condition blocks which output |
| Procedures | Ctrl+6 | start fixed lists of steps |
| Scan | Ctrl+7 | step one value and record a signal |
| Tune | Ctrl+8 | find the best combination of several values |
| Snapshots | Ctrl+9 | save and restore a set of values |
| Logbook | | see what happened and write notes |
| Devices | | see which box does not answer |
| Setup | | change `mylab.yaml` with a check while you type |

![Control page after two faults. The text on the right says what each output needs.](screens/control_trip.png){width=100%}

**Setting a value.** Type it and press **Enter**. An amber frame means *typed but not yet sent*. Leaving the field without Enter discards it.

**Colours.** Grey is idle, blue is active. Amber is a warning, red an alarm, purple means that the value cannot be trusted.

![Click a name to open its details.](screens/faceplate.png){width=52%}

**Many channels?** Type a few letters in the field at the top of the Control page, for example `mirror`.

**STOP ALL** sets all supplies to 0 and switches outputs off, except those marked `on_stop: keep`. Afterwards click *Release STOP*, then switch each output on again. It is a software button; the red mushroom button on the wall is the real one.

## Alarms

![Every active alarm comes with advice.](screens/alarms.png){width=100%}

![The interlock table: a cross blocks the output in that row.](screens/interlocks.png){width=100%}

## Trends

![Different units get separate plots. A gap means that there was no valid data.](screens/trends.png){width=100%}

## Scans

Choose what to step, the range, the number of points and the signal. The scan waits until the voltage has arrived, waits a little more, averages the readings, and goes on. It stops by itself if the supply trips or data is lost, and it always puts the old value back.

```sh
./lab scan HV:Einzel 600 1100 26 Detector:Counts --settle 1 --average 5
```

**How long should it wait?** Longer than the slowest part of your system: supply, electrode and detector together. If a scan upwards and a scan downwards give different curves, wait longer.

The error bars are the standard error of the readings at each point. They contain noise, not drifts or calibration errors.

## Procedures on the screen

![A procedure asks before it starts.](screens/procedure_ask.png){width=100%}

Choose a procedure on the left and click *Start procedure*. The table shows the present step. The grey lines at the end are done only if something fails; *Stop procedure* also does them. In a terminal: `./lab procedure "High voltage up"`.

## Tuning several values together

![Automatic tuning of two voltages in the simulator. Dots are measurements, the line is the best so far.](screens/tune.png){width=100%}

1. Switch the supplies on and get some signal first. Without a signal there is nothing to follow.
2. Choose up to four values and a range for each. Nothing leaves these ranges.
3. Choose the signal and click *Start*.

The program tries points, moves towards the better ones, and takes smaller steps near the top (the Nelder-Mead method). At the end it measures the start and the best point again with more readings. **It keeps the new values only if they are better by more than twice the uncertainty.** Otherwise the old values come back.

It finds a top near your start, which may not be the highest one. Try again from another start, or make a map first.

![A map of two voltages: every combination is measured.](screens/map.png){width=100%}

A map takes long: 20 × 20 points at 4 s each are 27 minutes. In a terminal:

```sh
./lab tune Detector:Counts HV:Einzel=600..1100 HV:Source=1700..2300 --points 60
./lab map HV:Einzel 700 1000 7 HV:Source 1800 2200 5 Detector:Counts
```

## Snapshots

![Compare before you load.](screens/snapshots.png){width=100%}

Save a snapshot when the beam is good. A snapshot contains set values and ramp speeds. **It never switches anything on.** The files are in `data/snapshots/` as readable text.

## The logbook

![Alarms, commands and your notes in one list.](screens/logbook.png){width=100%}

The watcher writes every trip and state change, also at night with no screen open. The screen writes who set what. You write why: *Changed the MCP*. Entries cannot be deleted or changed; correct a mistake with a second note.

Values changed by your own scripts appear in the recorded data (Trends), but without a name in the logbook.

```sh
./lab note "Beam time starts, 85Rb"
./lab logbook --hours 48 tripped > trips.csv
```

## The Setup page

![A typing mistake in an interlock is found at once.](screens/setup_error.png){width=100%}

You can edit `mylab.yaml` in any editor or here. The file is checked while you type, and only a file without mistakes can be saved. *Insert an example* adds a line to start from. The old version is kept in `data/config/`. Changes take effect after `./lab restart`.

## A look from your phone

`web: 8080` in `mylab.yaml` starts a page at `http://192.168.50.2:8080`. It shows all values and cannot change anything. It has no password, so keep it inside the lab network.

![The web page.](screens/web.png){width=62%}

## All commands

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

Add `--hardware` to work with the real devices. Without it, every command uses the simulator.

# Data, scripts and backup

## Where the data is

| Folder | Content |
|:--|:--|
| `data/hardware.sqlite` | all measured values and commands |
| `data/hardware_logbook.sqlite` | the logbook |
| `data/scans/` | one CSV file per scan, map or tuning |
| `data/snapshots/` | saved set values |
| `data/exports/` | CSV files saved from Trends |

A value is stored when it changes, at most once per second, and at least once per minute. Lost connections are stored as *disconnected*, so old data never looks new.

**Old data is thinned.** After `keep_days` (60 in the example) only the lowest and highest value and the worst state of each minute stay. Short spikes therefore remain visible for years. For full detail for ever, set a large number and use a large disk. The logbook warns when less than 2 GB are free.

## Your own Python scripts

```python
import epics                                  # in this folder: .venv/bin/python

pressure = epics.caget("LAB:Pressure:Trap")
if pressure is not None and pressure < 1e-6:
    epics.caput("LAB:HV:Einzel:VSet", 850, wait=True)

def changed(pvname=None, value=None, severity=0, **more):
    print(pvname, value, "INVALID" if severity == 3 else "")

pv = epics.PV("LAB:Detector:Counts", callback=changed, form="time")
```

Limits and interlocks also apply to scripts, because they are inside the IOC.

In simulation, tell the script where the simulated servers are:

```sh
export EPICS_CA_AUTO_ADDR_LIST=NO
export EPICS_CA_ADDR_LIST="127.0.0.1:5100 127.0.0.1:5102 127.0.0.1:5104"
```

## Backup

```sh
./lab backup /media/backup
```

This makes one file with `mylab.yaml`, all recorded data, the logbook, snapshots and scans. It works while the system runs, and checks the databases first. `secrets.env` is left out on purpose; keep it in your password manager.

Put the folder on **another machine**, and do it every week. To run it every Sunday at 03:00, type `crontab -e` and add this line with your own paths:

```
0 3 * * 0  /home/lab/lab-epics/lab backup /mnt/other-pc/lab
```

**To restore:** install lab-epics, stop it, unpack the file in its folder (`tar xzf lab_backup_....tar.gz`), start it. Try this once before you need it.

## When the lab grows

| Need | Tool |
|:--|:--|
| years of data, many PVs | [EPICS Archiver Appliance](https://epicsarchiver.readthedocs.io/en/stable/sysadmin/quickstart.html); `build/hardware/channels.csv` is its PV list |
| screens drawn with a mouse, a logbook, an alarm server | [Phoebus / CS-Studio](https://control-system-studio.readthedocs.io/en/latest/) |

Both use the same PVs. Nothing in this system has to change.

![Phoebus Data Browser with two values. Picture: Phoebus documentation, Eclipse Public License 1.0.](pictures/phoebus_databrowser.png){width=78%}

![The alarm system of Phoebus: a server watches the PVs and tells all screens. It needs Kafka and is worth the work only for a large lab. Picture: Phoebus documentation, Eclipse Public License 1.0.](pictures/phoebus_alarm.png){width=32%}

![Electronic logbook with pictures and tables. Picture: Phoebus documentation, Eclipse Public License 1.0.](pictures/phoebus_log.png){width=72%}

# Extend the system

## Case 1: a device of a known type

Only edit `mylab.yaml`. Most instruments fall in this group, because `scpi` fits every device that answers text on a network or serial port.

**Example: a home-made thermometer**

![Arduino UNO R4 WiFi with a TMP36 sensor.](figures/arduino_en.png){width=100%}

![The board itself. Power and analog pins are at the bottom, digital pins at the top. Picture: Arduino documentation, CC BY-SA 4.0.](pictures/arduino_unor4.png){width=45%}

![All pins of the Uno R4 WiFi. Picture: Arduino documentation, CC BY-SA 4.0.](pictures/arduino_pinout.png){width=88%}

1. Wire the sensor as shown. Turned around, a TMP36 gets hot: switch off at once.
2. Open `extras/arduino_thermometer/arduino_thermometer.ino` in the [Arduino program](https://docs.arduino.cc/tutorials/uno-r4-wifi/cheat-sheet), type your Wi-Fi name and password, and upload it. (The sketch has not been tried on a real board.)
3. Test it by hand: `nc 192.168.50.61 5025`, then type `TEMP?`.
4. Add four lines and restart:

   ```yaml
   # under devices:
     ARD1: {type: scpi, address: "192.168.50.61:5025", ioc: rf, verified: no}
   # under groups, Monitoring:
       Temp:Room: {kind: analog, device: ARD1, read: "TEMP?", unit: degC,
                   decimals: 1, high: 28, sim: 22}
   ```

The new value is now on the screen, in the trends, in the log and on the web page. You can use it in interlocks.

**Instruments with their own language.** Some do not repeat the command when you ask. Then write the complete texts; `{}` is the place of the number. This example is for an SRS DG645 [delay generator](https://epics-modules.github.io/delaygen/dg645):

```yaml
devices:
  DELAY1: {type: scpi, address: "192.168.50.43:5025", ioc: rf, ending: crlf, verified: no}
groups:
  Timing:
    Delay:Capture: {kind: setting, device: DELAY1, send: "DLAY 2,0,{}", ask: "DLAY?2",
                    answer: "0,{}", unit: s, min: 0, max: 0.01, decimals: 9}
```

It reads: set channel 2 (output A) to so many seconds after channel 0 (T0).

## Case 2: a new gauge curve

Add one line to `GAUGES` in `labepics/model.py`: the formula (A = volts), the unit, and the lowest and highest valid voltage.

```python
"mygauge": ("10**(A-5.5)", "mbar", 2.2, 8.55),
```

Never leave out the valid range. It is what notices a gauge that is switched off.

## Case 3: a new kind of conversation

For a device with its own protocol, use `tpg` as the pattern. It needs five small changes:

| File | Change |
|:--|:--|
| `ioc/labIocApp/Db/NEW.proto` | what to send, what comes back |
| `ioc/labIocApp/Db/NEW.template` | the record, with its unit and alarms |
| `labepics/model.py` | the type in `DEVICE_TYPES`, and its settings |
| `labepics/generate.py` | one branch in `_records` |
| `labepics/sim.py` | a class that answers like the device |

Then add a test in `tests/test_system.py`. **Write the simulator before you have the device.** You then find most mistakes at your desk.

## Case 4: a new page on the screen

Write a class in `labepics/gui/pages.py` and add it to the list `PAGES` at the end. `refresh()` is called five times a second while the page is visible. `self.hub.value("Pressure:Trap")` gives you any value.

## Case 5: motors

A motor needs three things: a **driver** with its own supply, **limit switches** wired so that they stop the motor without any program, and a **stop command** that always works.

![Stepper motor, driver and separate supply. The grounds are joined; the motor current does not run through the Arduino. Picture: Arduino documentation, CC BY-SA 4.0.](pictures/arduino_stepper.png){width=48%}

In `mylab.yaml` the motor is an `scpi` device: one `setting` for the position, one `analog` for the measured position, and one command for stop. The Arduino checks the limits itself. For many axes use the [EPICS motor module](https://github.com/epics-modules/motor), which is not included here.

## Case 6: a Raspberry Pi as a helper

![Raspberry Pi 4 Model B. Picture: Raspberry Pi documentation, CC BY-SA 4.0.](pictures/raspberry_4b.jpg){width=52%}

![Pins of the Raspberry Pi. They stand 3.3 V only. Picture: Raspberry Pi documentation, CC BY-SA 4.0.](pictures/raspberry_gpio.png){width=78%}

It is a small Linux computer. Good uses: a screen on the wall, a serial gateway in a far corner, a camera on a beam spot. Because EPICS Base builds on Linux with ARM processors, the servers should run there too. **I have not tested this.** Expect the first build to take much longer than on a PC. Use a solid-state disk instead of the memory card for anything that writes data all day.

![The camera module with exchangeable lens. Picture: Raspberry Pi documentation, CC BY-SA 4.0.](pictures/raspberry_camera.jpg){width=70%}

## Ideas for the next steps

| Idea | Way |
|:--|:--|
| time-of-flight spectra | keep the fast data acquisition separate; publish only rate, run number and state as PVs |
| magnetic field, NMR probe | `scpi` over serial |
| gas flow controller | `scpi`, or WAGO `ao` and `ai` |
| WIENER MPOD crate | with an iseg controller it can serve EPICS itself; otherwise it needs an SNMP driver, which is **not** included |
| GPIB instruments | the driver (VXI-11) is compiled in, but `mylab.yaml` does not support it yet |
| the screen in Chinese | all texts stand in `labepics/gui/`; the manual already exists in Chinese |
| beam profile, camera | the EPICS module areaDetector as its own server |

After every change run `./lab-test`.

# The old IGISOL files {#old}

The repository `epics_bk` contains older server files. I loaded the original databases, unchanged, into a separate EPICS 7.0.10 server and tested them. Two of them have faults that concern safety. **The files in use at the lab may be different. Check there first.**

Repaired versions are in `old-igisol-fixes/repaired/`. The script `old-igisol-fixes/run_test.sh` compares old and new:

| Trap bender: does the relay move? | Original | Repaired |
|:--|:--|:--|
| all supplies at 0 V (should switch) | switches | switches |
| all supplies at 5000 V | **switches** | stays |
| only one of QPR+, QPR−, QPS+, QPS− at 5000 V | **switches** | stays |
| only Line at 5000 V | **switches** | stays |
| 0 V, but one supply cannot be read | **switches** | stays |

| Valve interlock: is this side good? | Original | Repaired |
|:--|:--|:--|
| 10^-7^ mbar | Ok | Ok |
| air | too high | too high |
| gauge switched off (0 V) | **Ok** | too high |
| broken filament (10 V) | too high | too high |

**Why the bender lockout fails.** It reads `Trap:QPR:VMon` and `Trap:QPS:VMon`. The supplies are now called `QPR+`, `QPR-`, `QPS+` and `QPS-`. A `calc` record with a broken link does not calculate at all, so it even ignores the `Line` voltage. If another server still provides the old names, the lockout may work.

## Your lab as a draft

`./lab import` reads old WAGO files (`.substitutions` and start scripts) and writes a `mylab.yaml`. I used it on `epics_bk`. The result lists real network names, so it is not in this public copy. You can make it again:

| Item | Number |
|:--|--:|
| channels translated | 400 |
| WAGO stations | 18 |
| outputs without an interlock in the draft | 243 |
| points for you to decide | 104 |

```sh
./lab import epics_bk --out igisol.yaml
./lab --config igisol.yaml demo                # the whole draft in the simulator
```

Read `igisol_report.md` first. The program translates only what is certain and lists the rest. Many old interlocks stood in separate files with their own logic, so they are **missing** in the draft and marked `NO INTERLOCK`. All boxes stay `verified: no`, so the draft cannot start on real hardware. The `ramp` values are my guess (5 % of the range per second), because the old files had none.

**One finding to check.** In `cooler.substitutions`, two outputs use the same relay contact (`Cooler_platform_DO`, number 0): `RFQ:BendToTrapRelaySet` and `Cooler:PlatformISEG:Power`. If both are in use, switching one also switches the other.

## Repair the running system

**Step by step:** copy the live file, compare it with `original/`, take over the lines marked `REPAIRED`, restart the server at a time without beam, and test it with a low voltage above 50 V.

# When something does not work

First run `./lab status`. Then look at the **Alarms** page, which gives advice for each problem.

| You see | Likely cause | Do this |
|:--|:--|:--|
| *no connection* next to a server name | IOC not running | `./lab start`, then read `build/sim/run/NAME.log` (or `build/hardware/run/`) |
| *no valid data* for one gauge | gauge off, out of range, plug | measure the signal: under 0.5 V means no supply |
| *no valid data* for all channels of a box | network, power, wrong address | `ping`, then `./lab probe NAME --hardware` |
| probe says "already in use" | the IOC holds the only connection | stop that IOC first |
| *Tripped*, and it will not switch on | a condition is not met | Interlocks page: look for the cross |
| *Fault* on a valve | end switch not reached | compressed air, end switches, `travel` |
| voltage jumps back to an old number | the supply did not accept the value | its own limits; is it set to remote control? |
| VMon wrong by a constant factor | `range` | read the range on the supply |
| VMon noisy | grounding, cable | screen connected at one end only; keep away from HV cables |
| pressure slightly wrong, and it changes when valves or pumps switch | signal measured against the 24 V ground | gauge pin 3, not pin 5 |
| `caget` finds nothing, but the IOC runs | the program asks on the wrong network | see the variables in chapter 12.2; check the firewall: ports 5064 and 5065 |
| "Identical process variable names on multiple servers" | the same IOC runs twice | `./lab status` on every PC |
| screen does not open, "xcb" in the message | a library is missing | `sudo apt install libxcb-cursor0` |
| build stops with "rpc.h" | libtirpc is missing | run the `apt` line of chapter 2 again |

**Ask the IOC itself.** Run an IOC in the foreground and type at its prompt:

```
$ ./lab stop hv
$ ioc/bin/linux-x86_64/labIoc build/sim/hv/st.cmd
hv> dbpr LAB:HV:Mirror1:Out 3
hv> asynReport 1
hv> asynSetTraceMask HVPS1 0 9
hv> asynSetTraceIOMask HVPS1 0 2
```

`dbpr` prints a record. The last two lines show every byte exchanged with `HVPS1`. This answers most questions about instruments. Use `asynSetTraceMask HVPS1 0 1` to stop it.

**Where to ask people:** the EPICS mailing list [tech-talk](https://epics.anl.gov/tech-talk/) has answers from twenty years, and friendly people.

# Reference

## Check lists

**Every day:** pressures normal? any alarm? enough space on the disk?

**Every month:** press the emergency stop. Open the door with a low voltage on. Switch one gauge off and see the trip. Copy the data.

**After every change of wiring or `mylab.yaml`:** `./lab check`, then the tests of chapter 10 for everything you touched.

## Words

| Word | Meaning |
|:--|:--|
| AI, AO, DI, DO | analog/digital input/output, seen from the control system |
| CRC | a number that shows whether a message arrived without errors |
| DIN rail | metal rail in cabinets on which modules are clipped |
| Foreline | the pipe between turbo pump and backing pump |
| MCP | microchannel plate, an ion detector |
| Modbus | a simple industrial language for reading and writing numbers |
| MR-TOF | multi-reflection time-of-flight mass spectrometer |
| RFQ | radio-frequency quadrupole; here a cooler and buncher |
| SCPI | standard text commands for instruments |
| SHV | safe high-voltage connector |
| Watchdog | switches outputs off when nobody has called for a while |

## Picture licences

| Marked | Source | Licence |
|:--|:--|:--|
| Arduino | [Arduino documentation](https://github.com/arduino/docs-content) | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) |
| Raspberry Pi | [Raspberry Pi documentation](https://github.com/raspberrypi/documentation) | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) |
| EPICS | [EPICS documentation](https://github.com/epics-docs/epics-docs) | EPICS Open License |
| Phoebus | [Phoebus](https://github.com/ControlSystemStudio/phoebus) | Eclipse Public License 1.0 |
| all others | drawings and screens made for this book | yours |

The marked pictures were only made smaller. If you pass them on, keep the licence line.

## Sources

Checked on 25 December 2026. Pages marked * were read in part or as a search summary; the others only as link targets.

| Topic | Source |
|:--|:--|
| EPICS installation | [docs.epics-controls.org](https://docs.epics-controls.org/en/latest/getting-started/installation-linux.html)* |
| Modbus driver, WAGO note | [epics-modbus.readthedocs.io](https://epics-modbus.readthedocs.io/)* and [tech-talk 2012](https://epics.anl.gov/tech-talk/2012/msg01088.php)* |
| StreamDevice | [paulscherrerinstitute.github.io/StreamDevice](https://paulscherrerinstitute.github.io/StreamDevice/) |
| WAGO 750-362 | [product page](https://www.wago.com/750-362)*, [set-up guide](https://support.gridx.ai/en/articles/626047-wago-750-362-fieldbus-coupler)* |
| WAGO 750-457 | [manual](https://www.wago.com/wagoweb/documentation/750/eng_manu/modules/m07500457_00xx0000_0en.pdf)* |
| WAGO watchdog | [750-341 manual, page 152](https://www.manualslib.com/manual/1609840/Wago-750-341.html?page=152)* |
| PKR 361 | [manual BG 5164](https://www.ajvs.com/library/Pfeiffer_Vacuum_PKR_361_IKR_361.pdf)* |
| PKR 251 | [manual](https://wiki.physics.wisc.edu/yavuz/images/e/ee/PKR251_manual_2008-04.pdf)* |
| TPR 280 | [manual](https://www.scribd.com/document/459795485/PFEIFFER-TPR-280-pdf)* |
| TPG 361/362 | [protocol BG 5510](https://www.oir.caltech.edu/twiki_oir/pub/Palomar/ZTF/PressureGauge/TPG_361_Communications_Protocol_Manual.pdf)* |
| TC 110 drive | [manual](https://www.idealvac.com/files/brochures/Pfeiffer_TC_110_Operating_Instructions.pdf)*, [signals](https://manualshive.com/en/manual/pfeiffer/tc-110-pb/1534855?page=17)* |
| iseg commands | [SCPI guide 3.3](https://iseg-hv.com/download/SOFTWARE/isegSCPI/SCPI_Programmers_Guide_en.pdf)* |
| Moxa NPort | [quick guide](https://www.moxa.com/getmedia/52728e78-d95c-468d-9cd7-7dfc478dad88/moxa-nport-5100-series-qig-v4.3.pdf)*, [TCP Server mode](https://www.moxa.com.cn/getmedia/b7cfb9b4-0694-41c0-829e-f078d6c947a1/moxa-tcp-server-mode-for-nport-tech-note-v2.0.pdf)* |
| Port 5025 | [Keysight](https://www.keysight.com/hk/en/lib/resources/user-manuals/direct-instrument-connection-using-lan-572739.html)* |
| PNOZ s4 | [data sheet](https://www.farnell.com/datasheets/1679412.pdf)*, [overview](https://www.pilz.com/en-INT/products/relay-modules/safety-relays-protection-relays/pnozsigma-safety-relays)* |
| Pfeiffer protocol | [telegrams](https://manualshive.com/en/manual/pfeiffer/tc-110-pb/1534855?page=31)*, [parameters](https://manualshive.com/en/manual/pfeiffer/tc-110-pb/1534855?page=21)* |
| SRS DG645 | [EPICS module notes](https://epics-modules.github.io/delaygen/dg645)*, [manual](https://thinksrs.com/downloads/pdfs/manuals/DG645m.pdf), [product page](https://thinksrs.com/products/dg645.html)* |
| ntfy | [sending messages](https://docs.ntfy.sh/publish)* |
| Arduino UNO R4 WiFi | [network examples](https://docs.arduino.cc/tutorials/uno-r4-wifi/wifi-examples)* |
