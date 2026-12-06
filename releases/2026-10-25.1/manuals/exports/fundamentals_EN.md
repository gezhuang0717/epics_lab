# Electronics, interfaces and EPICS fundamentals

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

## 3 Electronics interfaces and EPICS fundamentals

An IOC publishes process variables, or PVs. A client reads, monitors or writes a PV through Channel Access. A backend produces device state. The desktop is a client; its displayed value must include quality and age. The simulator is useful for learning these boundaries without equipment.

Keep four meanings separate. A request is the value a user asks for. A driver acknowledgement is the accepted backend state. A sample is the backend's input observation. An independent physical measurement comes from suitable equipment and a documented method. A successful network write cannot substitute for the last of these.

Digital interfaces carry states or transitions. PWM changes on-time fraction. ADC converts an analog voltage to a finite code. I²C uses addressed devices sharing clock and data, SPI uses clock/data and device selection, UART carries framed bytes, and 1-wire identifies devices on a shared data line. Their electrical rules depend on exact equipment. The lesson catalogue records source settings as observations, not approved wiring.

The common metadata includes mode, connection, quality, timestamps, age, heartbeat, error text, sampling interval, stale threshold and acquisition enable. Output cases also expose explicit enable, stop, enabled state, stopped acknowledgement and readback meaning. A paused or frozen source must not publish a fresh successful timestamp. Large images, event streams and waveforms belong in suitable files/services; PVs carry controls, summaries and references.

The simulation fault values are `normal`, `disconnect`, `freeze` and `malformed`. `SIM:INPUT` provides a synthetic numeric input, `SIM:PRESS` provides a synthetic digital transition and `SIM:DELAY` injects a bounded delay. Check the generated PV reference for type, range and case meaning. Synthetic sensor values are not calibrated measurements.

## Follow the software connection

![Studio software connection diagram](<../../docs/diagrams/studio-software_en.png>){width=5.8in}

Studio owns one client/IOC session. A bounded command queue serializes requests and gives STOP priority. The IOC serves `TRAIN:SIM:LAB:` namespaces on `127.0.0.1`, using CA server port 6074 and repeater port 6075. The independent kit workbench uses 6064/6065. Start only one owner per port pair. These are local software endpoints, not addresses of physical equipment.

Requested values, simulated driver acknowledgements, and calculated plant readbacks have different meanings. For example, supply `VOLTAGE:ACK` can acknowledge a 10 V request while current limiting keeps `VOLTAGE:RB` near 4 V. Quality and source timestamps accompany those values. A connected client alone does not make an old sample fresh.

![Experiment phase flow](<../../docs/diagrams/studio-flow_en.png>){width=5.8in}

The editable originals are `docs/diagrams/studio-software_en.svg` and `studio-flow_en.svg`. They describe software ownership and experiment flow. They are not physical wiring drawings.

## Source and update record

Manual ID: `fundamentals`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `docs/content/HANDBOOK_EN.md`
- `docs/content/STUDIO_SETUP_EN.md`
- `tools/manual_content.py`
