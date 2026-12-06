# Device, protocol and PV reference

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

## 5 Device protocol and PV reference

The portable authority is `epics_lab/data/cases.json`. Tables in the lesson pages and website are generated from it. Production laboratory PV names and endpoints do not belong in the training configuration. The two namespace forms are `TRAIN:SIM:KIT:<case>:` and the reserved future `TRAIN:HW:KIT:<case>:`. This release rejects an unsupported hardware configuration.

Suffixes use uppercase spelling. Units and configured limits accompany numeric fields. Never infer an output-enable command for every instrument model; capability differences belong in an adapter's explicit model profile. Physical WAGO integration requires the exact controller, ordered terminals, register map and process image. A generic Modbus example is not a commissioned map.

The IOC owns a bounded request stream. A late response cannot acknowledge a newer command. Restart and reconnect do not replay output-enable or motion commands. Each physical connection will have one owner and serialized bounded operations. Current simulator behavior and future physical guarantees require their own validation records.

## Shared kit PV contracts

## DEVICE COMMON

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `MODE` | string | ro |  | sample |
| `CONNECTED` | enum | ro |  | sample |
| `QUALITY` | string | ro |  | sample |
| `TIMESTAMP` | string | ro | UTC | sample |
| `AGE` | float | ro | s | sample |
| `HEARTBEAT` | integer | ro | count | sample |
| `ERROR:CODE` | integer | ro |  | sample |
| `ERROR:TEXT` | string | ro |  | sample |
| `SAMPLE:PERIOD` | float | rw | s | configured parameter 0.05 .. 10 |
| `STALE:AFTER` | float | rw | s | configured parameter 0.1 .. 60 |
| `ACQ:ENABLE` | enum | rw |  | configured parameter 0 .. 1 |

## OUTPUT COMMON

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `ENABLE` | enum | wo |  | command 0 .. 1 |
| `STOP` | enum | wo |  | command 0 .. 1 |
| `ENABLED` | enum | ro |  | driver ack |
| `STOP:ACK` | enum | ro |  | driver ack |
| `READBACK:KIND` | string | ro |  | sample |

## SIMULATOR CONTROLS

| Suffix | Type | Access | Unit | Meaning and limits |
| --- | --- | --- | --- | --- |
| `SIM:INPUT` | float | rw | fixture | -1000000 .. 1000000 |
| `SIM:FAULT` | string | rw |  | ASCII ≤39 chars |
| `SIM:DELAY` | float | rw | s | 0 .. 5 |
| `SIM:PRESS` | enum | wo |  | 0 .. 1 |

## Vacuum and gas

`TRAIN:SIM:LAB:VACUUM:`



| Suffix | Type | Access | Unit | Limits |
| --- | --- | --- | --- | --- |
| `MODE` | string | ro | 1 |  |
| `CONNECTED` | int | ro | 1 |  |
| `OUTPUT:ENABLE` | int | rw | 1 | 0 … 1 |
| `OUTPUT:ENABLED` | int | ro | 1 |  |
| `STOP` | int | rw | 1 | 0 … 1 |
| `STOP:ACK` | int | ro | 1 |  |
| `FAULT:MODE` | int | rw | 1 | 0 … 2 |
| `QUALITY` | string | ro | 1 |  |
| `DATA:AGE` | float | ro | s |  |
| `TIMESTAMP` | float | ro | s |  |
| `HEARTBEAT` | int | ro | 1 |  |
| `ERROR:TEXT` | string | ro | 1 |  |
| `PUMP:CMD` | int | rw | 1 | 0 … 1 |
| `VALVE:CMD` | int | rw | 1 | 0 … 1 |
| `FLOW:CMD` | float | rw | sccm | 0 … 10 |
| `LEAK:CMD` | float | rw | mbar | 0 … 0.01 |
| `PUMP:ACK` | int | ro | 1 |  |
| `VALVE:ACK` | int | ro | 1 |  |
| `FLOW:ACK` | float | ro | sccm |  |
| `PRESSURE:RB` | float | ro | mbar |  |

## DC supply and current limit

`TRAIN:SIM:LAB:SUPPLY:`



| Suffix | Type | Access | Unit | Limits |
| --- | --- | --- | --- | --- |
| `MODE` | string | ro | 1 |  |
| `CONNECTED` | int | ro | 1 |  |
| `OUTPUT:ENABLE` | int | rw | 1 | 0 … 1 |
| `OUTPUT:ENABLED` | int | ro | 1 |  |
| `STOP` | int | rw | 1 | 0 … 1 |
| `STOP:ACK` | int | ro | 1 |  |
| `FAULT:MODE` | int | rw | 1 | 0 … 2 |
| `QUALITY` | string | ro | 1 |  |
| `DATA:AGE` | float | ro | s |  |
| `TIMESTAMP` | float | ro | s |  |
| `HEARTBEAT` | int | ro | 1 |  |
| `ERROR:TEXT` | string | ro | 1 |  |
| `VOLTAGE:CMD` | float | rw | V | 0 … 30 |
| `CURRENT:LIMIT` | float | rw | A | 0.01 … 3 |
| `LOAD:OHM` | float | rw | ohm | 1 … 1000 |
| `RAMP:RATE` | float | rw | V/s | 0.05 … 30 |
| `VOLTAGE:ACK` | float | ro | V |  |
| `VOLTAGE:RB` | float | ro | V |  |
| `CURRENT:RB` | float | ro | A |  |
| `POWER:RB` | float | ro | W |  |
| `REGULATION` | string | ro | 1 |  |

## Temperature controller

`TRAIN:SIM:LAB:THERMAL:`



| Suffix | Type | Access | Unit | Limits |
| --- | --- | --- | --- | --- |
| `MODE` | string | ro | 1 |  |
| `CONNECTED` | int | ro | 1 |  |
| `OUTPUT:ENABLE` | int | rw | 1 | 0 … 1 |
| `OUTPUT:ENABLED` | int | ro | 1 |  |
| `STOP` | int | rw | 1 | 0 … 1 |
| `STOP:ACK` | int | ro | 1 |  |
| `FAULT:MODE` | int | rw | 1 | 0 … 2 |
| `QUALITY` | string | ro | 1 |  |
| `DATA:AGE` | float | ro | s |  |
| `TIMESTAMP` | float | ro | s |  |
| `HEARTBEAT` | int | ro | 1 |  |
| `ERROR:TEXT` | string | ro | 1 |  |
| `SETPOINT:CMD` | float | rw | degC | 22 … 65 |
| `DISTURBANCE:CMD` | float | rw | degC/s | -0.5 … 0.5 |
| `KP:CMD` | float | rw | %/degC | 1 … 30 |
| `KI:CMD` | float | rw | %/(degC*s); CA %/C/s (scale 1) | 0 … 5 |
| `SETPOINT:ACK` | float | ro | degC |  |
| `TEMP:RB` | float | ro | degC |  |
| `HEATER:RB` | float | ro | % |  |
| `ERROR:RB` | float | ro | degC |  |
| `INTEGRAL:RB` | float | ro | % |  |

The individual kit manuals contain every case-specific PV table, named request, range, formula and source observation. The three laboratory manuals contain all nine presets; the three Studio manuals contain complete phase definitions. Hardware prefixes remain reserved.

## Source and update record

Manual ID: `reference`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `docs/content/HANDBOOK_EN.md`
- `docs/content/STUDIO_SETUP_EN.md`
- `epics_lab/catalogue.py`
- `epics_lab/data/cases.json`
- `epics_lab/lab_models.py`
- `tools/manual_content.py`
