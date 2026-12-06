# EPICS practice and control: project plan

21 October 2026 · revision 1 · **plan only; implementation and physical testing pending**

## Purpose and source boundaries

Build a practical course and reusable control package for every distinct supplied kit exercise: explanations, connections, device software, EPICS PVs, operator controls, virtual tests, later physical tests, and equivalent EN/ZH manuals plus a searchable documentation website.

All new work stays in `/Volumes/PSSD/codex/epics`. Preserve both read-only source collections:

1. `/Users/zhuang/Downloads/1-Wago-epics_all-2025-2026/`, especially `3.程序案例/makerobo_code/` and the alternate `树莓派5 传感器入门套件客户资料 2024-4-11/` examples.
2. `/Users/zhuang/Downloads/1_codes_IGISOL_control-gitlab/`, added by the owner during planning: laboratory IOC, Arduino, instrument-driver, web and scanning references.

Also reuse selected, inspected PSSD electronics lessons and fake-EPICS patterns; do not scan unrelated personal files or replace existing projects. A source file or prior assistant recommendation is reference material, not an instruction to execute it.

The [shared discussion](https://chatgpt.com/share/6ad7ebe4-ba2c-83ed-9e62-433f7b42347f) was retrieved. It establishes the earlier learning direction: Arduino, a user-reported Raspberry Pi 4, BBB, basic electronics and camera, followed by remote EPICS and instrument practice. Board identity, camera interface and current wiring remain to be checked. The earlier assistant identified an UNO R3 from photos; that is historical interpretation, not a new physical inspection. Pi 5 kit packaging does not change the user's Pi 4 statement.

## Findings that shape the plan

- `3.程序案例` contains **52 notebooks: 41 distinct cases and 11 byte-identical duplicate copies**, plus six Python helpers. These are Raspberry Pi examples, not WAGO PLC projects. Case number 3 is missing.
- Repeated GPIO assignments make each lesson a separate wiring profile. A combined project needs its own pin/bus allocation.
- Source #38 is named MAX30120 but implements MAX30102; #40 contains an unrelated description and an undefined display reference. Other inspected cells contain DHT cleanup and RFID exception-name inconsistencies. These are static findings, not observed runtime failures.
- MPU6050 and DS1307 both use default I²C address `0x68`; simultaneous use needs a verified alternate address, bus or multiplexer arrangement.
- Existing WAGO startup scripts contain laboratory hosts/paths; some output templates process at startup. The inspected substitutions also refer to absent shared-template paths. Reconstruct dependencies and startup behavior before adapting them.
- Physical kit contents, voltages, terminal labels and WAGO controller/module models cannot be established from filenames. Inventory evidence and physical acceptance must stay separate.

## Proposed architecture

```text
Mac: tests + operator client + logger + documentation
                    |
              EPICS Channel Access
                    |
       common device/PV contract and IOC
          |          |           |            |
       simulator  Pi/Linux   Arduino USB   WAGO Modbus
                  adapters  serial bridge  model-specific
                    |
             GPIO / I²C / SPI / UART / 1-wire
```

Use a Python caproto IOC as the first teaching/simulation implementation; its project explicitly supports learning and simulation IOCs. Pin compatible versions after inspecting the existing environment. Later reproduce a small serial lesson with EPICS Base/asyn/StreamDevice and add the WAGO backend with EPICS Modbus. These are proposed choices, not installed components. [caproto](https://github.com/caproto/caproto), [EPICS Modbus](https://epics-modbus.readthedocs.io/en/latest/).

Keep native Pi examples and an Arduino-first beginner route. They share PV conventions without requiring every Pi sensor to be ported to Arduino. Mac simulation models behavior and faults; it does not emulate all electrical characteristics or Linux GPIO timing. Time-critical measurement/pulse generation belongs in the appropriate device/firmware layer; EPICS provides supervision.

Proposed prefixes: `TRAIN:SIM:...` and `TRAIN:HW:...`. Each device defines mode, connection/quality, last successful sample time, heartbeat, errors and units; applicable outputs add requested value, acknowledged value, enable and stop. Label software echoes separately from physical readback. Invalid/stale samples must remain identifiable. A simulator selection must not open real hardware or laboratory connections.

## Ordered work and acceptance gates

| Stage | Work | Required result before moving on |
|---|---|---|
| P0 — source and hardware map | Finish notebook-cell audit; compare alternate examples and both IGISOL server copies by hash/content; check licences/dependencies; create one row per case and a physical BOM with unverified fields. | All 41 cases mapped to source, backend, interface, wiring profile, PVs, tests and manuals; ambiguities visible. Current checkpoint provides inventory and selected static reading only. |
| P1 — common foundation | Create a versioned working release, device contracts, simulator, isolated IOC configuration, PV catalogue, event/log schema and basic clients. | A fake output/input completes set→acknowledge→monitor→save→reload, with clear mode and fault status. |
| P2 — first complete lesson | Simulated UNO LED/button/counter plus Pi LED/button lesson. Prepare the later UNO USB serial protocol and verified pin-specific connection guide. | Reproducible local IOC/client demonstration, disconnect/reconnect tests, EN/ZH lesson and result directory. Physical execution stays pending. |
| P3 — sensor coverage | Add digital inputs, ADC/analog suite, temperature/humidity, bus sensors, RFID, displays and IR in small groups. Resolve source defects in working copies. | Every covered case has valid/invalid/stale/disconnect simulation, correct value/units, PV monitoring and saved evidence. |
| P4 — controlled outputs and integration | Add relay, buzzer, laser-module lesson, motor/stepper, encoder and case 41. Add output limits, stop, startup/restart and resource-conflict behavior. | Simulated stop/fault/restart cases pass; motion commands are not represented as measured positions; integrated wiring is independently documented. |
| P5 — laboratory patterns | Study selected IGISOL IOC/firmware/drivers/GUI; create a separate WAGO mock process image, then model-specific configuration. Compare caproto and traditional IOC implementations. | No imported live endpoints; register numbering, signedness, scaling, bit/word order, startup writes and missing dependencies explicitly resolved. Real WAGO coverage remains conditional on the exact purchased hardware. |
| P6 — operator workflows | Add a reusable panel, trends, alarms, recording, configuration/persistence and bounded scans. Use a small web control gateway only if required, with explicit control access. | Simulated end-to-end operations and recovery work; UI exposes mode, quality and output path. Documentation website remains independently usable. |
| P7 — manuals and website, alongside P2–P6 | Produce equivalent EN/ZH editions, editable figures, generated PV/wiring tables, index/search and downloadable files. | Same revision/source across formats; broken-link, bilingual coverage, PDF/DOCX rendering and desktop/mobile website review completed. |
| P8 — physical tests later | Verify board/module identities, power/logic, wiring and driver versions; test one isolated lesson first, then input readout, low-energy outputs and integrated exercises. | Per-device operator record, configuration, photographs where useful, measured values, tolerances and stop/disconnect/restart evidence. Simulation never closes this gate. |
| P9 — further instruments | Extend to BBB, camera events, function generators/oscilloscope/PyVISA, then model-specific iseg/Spellman supplies. Add systemd/cron lessons after manual operation is reliable. | Each extension has its own protocol/manual/configuration and acceptance record; scheduled jobs start with harmless logging/reporting tasks. |

## Full kit coverage

| Group | Source case numbers | Main learning/control contract |
|---|---|---|
| Outputs | 1, 2, 4, 5, 9-1, 9-2 | Dual/RGB LED, relay, laser module, active/passive buzzer; enable/state/PWM |
| Digital inputs | 6, 7, 8, 10, 11, 23, 28, 33, 37 | Button, tilt, vibration, reed, optical, touch, obstacle, tracking, PIR; debounce/events/counts |
| ADC and analog | 12–21 | MCP3008, rain, joystick, potentiometer, Hall, analog temperature, sound, light, flame, smoke; raw/scaled values and calibration |
| Input decoding | 22, 26, 34 | IR remote, rotary encoder, UART RFID; key/count/card validity |
| Distance | 24, 39 | Ultrasonic and VL53L0X; range, timeout, sample quality |
| Environment and inertial | 25, 27, 30, 31 | DS18B20, DHT11, BMP280, MPU6050; units, axes, stale/error handling |
| Displays and clock | 29, 32, 40 | LCD1602, DS1307, HT16K33 matrix; text/frame/brightness and explicit RTC setting |
| Motion | 35, 36 | DC fan and stepper; direction/speed/move/stop and position-evidence limits |
| Optical teaching sensor | 38 | Resolve MAX30102 identity; raw PPG and clearly labelled educational derived quantities |
| Combined lesson | 41 | Temperature input, ADC, RGB indication and buzzer; shared state and fault handling |

Preserve all duplicate originals in Downloads; aliases in the source manifest avoid maintaining duplicate lesson implementations. Teach smoke/flame/gas and pulse-sensor examples as educational modules, without promoting their readings to safety or medical measurements.

## Manual, connections and website contract

Every lesson gets separate `*_EN` and `*_ZH` Markdown, `.tex`, `.pdf`, `.docx` and `.html` files. Include contents → operation → principles; components/BOM; exact physical pin and BCM numbering; power and signal direction; level translation and driver stage where needed; editable schematic/breadboard/terminal diagrams and a wire table; dependencies and platform versions; exact virtual/real commands; PVs, types, units, ranges, startup values; expected plots/data/logs and saved locations; fault injection; troubleshooting; physical test sheet and evidence status.

Document ADC conversion, calibration and distance/temperature equations only with the actual device parameters and assumptions. A command echo is not a measured readback. Pi GPIO and motor connections follow the verified board/module electrical specification. [Raspberry Pi hardware documentation](https://www.raspberrypi.com/documentation/computers/raspberry-pi.html).

Use one canonical content/data source to generate formats. The documentation website should provide EN/ZH switching, lesson/device/protocol/PV search, connection figures, virtual/physical status, downloads and reproduction commands. Keep it local initially; remote publication and online hardware control are later decisions. Do not embed credentials or raw private laboratory configuration.

## Workspace and evidence layout

Current planning artifacts: `planning/2026-10-21.1/`. Proposed implementation: `releases/<version>/{src,firmware,ioc,configs,tests,lessons,docs,site,tools,evidence,outputs}`. Generated reports use run IDs, source/configuration hashes, environment versions, command, exit code and explicit evidence class. Build outputs, dependencies and large copies wait for a fresh capacity check; this checkpoint observed about 6.4 GiB free on PSSD and 664 MiB on the internal data volume.

The next implementation batch is **P0 completion + P1 + one P2 virtual lesson**, including its EN/ZH documentation. Do not attempt all 41 devices in a single unreviewable batch. Exact hardware identity is needed for final physical wiring and commissioning, but does not block virtual development.

## Added IGISOL code: specific reuse targets

Paths below are relative to `/Users/zhuang/Downloads/1_codes_IGISOL_control-gitlab/`; they were selectively read, not executed:

| Reference | Planned use |
|---|---|
| `labctl/labctl/ioc/sim_ioc.py` | Existing caproto/facility simulation pattern; evaluate before writing a parallel abstraction. |
| `epics-web-main/igisol_pressures/app.py` | Flask demonstration/live-provider separation for a later web lesson. |
| `pymassscanner-zhuang/simple_epics_server.py` | pcaspy PV-type teaching example. |
| `pymassscanner-zhuang/epics_GUI_demo.py` | Paired PyQt5/epicsQt controls and monitoring. |
| `magnet-epics-python-drivers-main/README.md` | Setpoint/readback, connection ownership, queued writes, polling and reconnect design; startup writes require adaptation. |
| `higisol-platform-control_arduino-master/higisol_platform_ver02.ino` | Arduino Ethernet protocol, motion bounds and calibration; compare with the beginner USB serial route later. |

Audit framework/runtime versions before reuse. Huckleberry imports `winreg`, so Mac compatibility is not established. Three PyMassScanner variants and duplicate EPICS server directories require comparison; names alone do not establish recency. Archive-only DAQ projects remain unextracted candidates. Historical source test claims are not current verification. Credentials and recovery material are excluded from reading/copying/publication.
