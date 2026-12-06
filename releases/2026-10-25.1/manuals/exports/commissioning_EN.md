# Physical commissioning and maintenance

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

## Prepare a separately verified physical experiment

Studio currently supplies synthetic process models. Before adding a physical backend, complete a device-specific commissioning record and approve its measured limits. Keep physical mode and PV prefixes separate from simulation, preserve one connection owner, and begin with a verified low-energy input/output pair.

| Required fact or test | Current status and required evidence |
| --- | --- |
| Device manufacturer model revision serial | UNVERIFIED; record label photographs and exact manuals |
| Supply and logic levels protective limits | UNVERIFIED; verify specifications and measure before connection |
| Connector pin and signal direction | UNVERIFIED; create an exact-model drawing and wire table; no pins are inferred here |
| Driver stages grounds isolation interlocks | UNVERIFIED; review actual circuit and fail-safe behavior |
| WAGO controller ordered terminals process image | UNVERIFIED; establish register numbering, signedness, scale and bit/word order for that stack |
| I2C SPI UART bus addresses and conflicts | UNVERIFIED; inventory every connected device and allocate resources |
| Readback meaning and calibration | UNVERIFIED; distinguish device echo from independent measured feedback |
| STOP timeout disconnect restart behavior | UNVERIFIED; observe actual safe states with the operator and retain measurements |

The software connection diagrams above cannot authorize wiring or establish a safety, medical or high-voltage capability. Archive the physical acceptance record separately from simulator runs. The [41 kit practice guides](<../../site/more-examples_en.html>) remain available for further virtual lessons; use their source-case references only after checking exact physical identities.

## 8 Physical commissioning and maintenance

Physical commissioning is a later independent track. Start with one identified board, one input and a low-energy output after its wiring and electrical profile are verified. An unidentified module does not prevent simulator development. Record exact model/revision, firmware/library versions, wiring, supply, input/output levels, driver stages, bus allocation and approved limits before enabling a physical backend.

For each test, record operator/date, configuration and source hashes, independent reference instrument, expected result, tolerance, observation and evidence file. Test inactive startup, explicit enable, request/readback relation, STOP, disconnect and restart under a bounded procedure. Compare real observations with the approved criterion; a software acknowledgement alone cannot close a physical test.

Maintain a connection revision and calibration record. After replacing a module, changing a power source or rewiring a bus, recheck the affected profile and tests. Keep the initial as-built record and later changes rather than overwriting history. Do not publish credentials, private endpoints or licensed raw sources through the documentation site.

## Commissioning worksheet

| Field | Record to complete |
| --- | --- |
| Device model, revision, serial and firmware | UNVERIFIED / 未核实 |
| Exact circuit/wire-table revision and reviewer | UNVERIFIED / 未核实 |
| Supply, logic levels and measured reference | UNVERIFIED / 未核实 |
| Bus/controller ownership, addresses and conflicts | UNVERIFIED / 未核实 |
| Inactive startup and explicit-enable observation | UNVERIFIED / 未核实 |
| Request, echo and independently measured feedback | UNVERIFIED / 未核实 |
| STOP deadline and measured inactive state | UNVERIFIED / 未核实 |
| Disconnect/reconnect and restart without replay | UNVERIFIED / 未核实 |
| Calibration, uncertainty, tolerance and pass/fail | UNVERIFIED / 未核实 |
| Operator, date, evidence file and change history | UNVERIFIED / 未核实 |

## Source and update record

Manual ID: `commissioning`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `docs/content/HANDBOOK_EN.md`
- `docs/content/STUDIO_SETUP_EN.md`
- `tools/manual_content.py`
