# From zero to a future EPICS laboratory

Manual edition 2026-10-25.1. This edition is a source-audited future-integration guide. Actual isolated tests, exported-page review and physical commissioning are independent evidence classes.

## First result on this Mac

The maintained Python simulator and a traditional EPICS Base IOC are two separate environments. Start the existing simulator from `Start_Lab_Studio.command` to run a complete guided supply/vacuum/thermal experiment, save it and reopen its report. The native zero-to-one check below then verifies a small newly authored IOC against the installed EPICS tools; it does not start any inherited server.

[First simulated experiment](<start-here_EN.md>) · [Python simulator installation](<installation_EN.md>)

## Run the bounded native zero-to-one check

```sh
cd /Volumes/PSSD/codex/epics/releases/2026-10-25.1
../../runtime/py312/bin/python -B integration/tools/validate_zero1.py
```

Read `integration/evidence/ZERO1_IOC_CHECK.json` after execution. Only its actual status and named observations establish a pass. The script must own and stop its local IOC/client processes, use the replacement namespace and loopback interface, and leave physical devices disconnected.

Current saved receipt status: `PASS`. Inspect its test scope before reusing evidence. A newly authored demo is not proof that the 12 legacy families build or control real instruments.

[ZERO1_IOC_CHECK.json](<../../integration/evidence/ZERO1_IOC_CHECK.json>)

## Native example: action and expected observation

These are the observed software checks in the saved PASS receipt. They do not measure real electrical outputs.

[Open the saved native example report](<../../integration/evidence/zero1-20261025-160045-196727/report.html>)

| Step | Value or file | Meaning |
|---|---|---|
| Namespace | TRAIN:SIM:ZERO1: | New local teaching records only |
| Inactive start | ENABLE=0, REQUEST=0, ACK=0 | No output is enabled |
| Disabled request | Request 5 V while disabled -\> ACK 0 V | Demand and acknowledgement remain distinct |
| Explicit enable | ENABLE=1 -\> ACK 5 V | ACK is a calculated echo, not a voltage measurement |
| Native drive limit | Request 31 V -\> REQUEST 10 V | The native ao drive limit clamps the software demand |
| STOP | STOP request -\> ENABLE 0, ACK 0 | STOP removes the software permit |
| Restart | REQUEST 0, ENABLE 0, ACK 0 | No demand or enable replay |
| Saved result | events.csv plus report.html and receipt.json | CSV reopening checked |
| Ownership | Ports 6264/6265 and owned children released | Resource conflict and cleanup checked |

## Software versions and support boundary

The installed Mac EPICS toolchain is preserved and tested separately from the future Linux build selection. Keep its binary architecture and version in the receipt. Do not overwrite it while learning. The following selected source references were verified against official repositories; that verifies their identities, not their mutual build compatibility or a completed Linux installation.

[SOFTWARE_LOCK.json](<../../integration/SOFTWARE_LOCK.json>)

Installed Mac tools: Base 7.0.5, architecture darwin-x86. The local path remains in the installation record; set EPICS_BASE to an existing chosen installation when needed.

| Repository | Tag | Commit prefix | Reference |
|---|---|---|---|
| epics-base/epics-base | R7.0.10 | bf11a0c31c919ba8 | [official source](https://github.com/epics-base/epics-base/tree/R7.0.10) |
| epics-modules/asyn | R4-46 | 76f6164757d54b0b | [official source](https://github.com/epics-modules/asyn/tree/R4-46) |
| epics-modules/modbus | R3-4 | 4a1276b0efa6f378 | [official source](https://github.com/epics-modules/modbus/tree/R3-4) |
| paulscherrerinstitute/StreamDevice | 2.8.26 | 668d1d525509604a | [official source](https://github.com/paulscherrerinstitute/StreamDevice/tree/2.8.26) |

The commands below verify the full recorded commit after clone. Tags are selected candidates; the combined stack is NOT build-tested.

## Build a future Linux IOC environment

The exact download/build commands follow the verified software lock. This Linux path is a documented procedure, not an executed Linux build in this release.

```sh
set -euo pipefail
# Run in the project release directory on the chosen Linux host.
sudo apt-get update
sudo apt-get install build-essential perl git libreadline-dev
export EPICS_FUTURE_ROOT="$PWD/integration/native-build"
mkdir -p "$EPICS_FUTURE_ROOT/logs"
git clone --recursive --branch R7.0.10 https://github.com/epics-base/epics-base.git \
  "$EPICS_FUTURE_ROOT/base"
test "$(git -C "$EPICS_FUTURE_ROOT/base" rev-parse HEAD)" = \
  "bf11a0c31c919ba85ba2e23b72bcf0b5f9f62e77"
git -C "$EPICS_FUTURE_ROOT/base" submodule update --init --recursive
git clone --recursive --branch R4-46 https://github.com/epics-modules/asyn.git \
  "$EPICS_FUTURE_ROOT/asyn"
test "$(git -C "$EPICS_FUTURE_ROOT/asyn" rev-parse HEAD)" = \
  "76f6164757d54b0b7dae22a911fe78fd20a95525"
git -C "$EPICS_FUTURE_ROOT/asyn" submodule update --init --recursive
git clone --recursive --branch R3-4 https://github.com/epics-modules/modbus.git \
  "$EPICS_FUTURE_ROOT/modbus"
test "$(git -C "$EPICS_FUTURE_ROOT/modbus" rev-parse HEAD)" = \
  "4a1276b0efa6f378a6dcbe58a10a1d73a44c7ed3"
git -C "$EPICS_FUTURE_ROOT/modbus" submodule update --init --recursive
git clone --recursive --branch 2.8.26 https://github.com/paulscherrerinstitute/StreamDevice.git \
  "$EPICS_FUTURE_ROOT/stream"
test "$(git -C "$EPICS_FUTURE_ROOT/stream" rev-parse HEAD)" = \
  "668d1d525509604ab4ccd7382022dfb469c99841"
git -C "$EPICS_FUTURE_ROOT/stream" submodule update --init --recursive
make -C "$EPICS_FUTURE_ROOT/base" -j2 2>&1 | tee "$EPICS_FUTURE_ROOT/logs/base.log"
make -C "$EPICS_FUTURE_ROOT/base" runtests 2>&1 | tee "$EPICS_FUTURE_ROOT/logs/base-tests.log"
export EPICS_BASE="$EPICS_FUTURE_ROOT/base"
export EPICS_HOST_ARCH="$("$EPICS_BASE/startup/EpicsHostArch")"
export PATH="$EPICS_BASE/bin/$EPICS_HOST_ARCH:$PATH"
printf 'EPICS_BASE=%s\n' \
  "$EPICS_BASE" > "$EPICS_FUTURE_ROOT/asyn/configure/RELEASE.local"
make -C "$EPICS_FUTURE_ROOT/asyn" -j2 2>&1 | tee "$EPICS_FUTURE_ROOT/logs/asyn.log"
printf 'EPICS_BASE=%s\nASYN=%s\n' \
  "$EPICS_BASE" "$EPICS_FUTURE_ROOT/asyn" \
  > "$EPICS_FUTURE_ROOT/modbus/configure/RELEASE.local"
make -C "$EPICS_FUTURE_ROOT/modbus" -j2 2>&1 | tee "$EPICS_FUTURE_ROOT/logs/modbus.log"
printf 'EPICS_BASE=%s\nASYN=%s\nCALC=\nPCRE=\n' \
  "$EPICS_BASE" "$EPICS_FUTURE_ROOT/asyn" \
  > "$EPICS_FUTURE_ROOT/stream/configure/RELEASE.local"
make -C "$EPICS_FUTURE_ROOT/stream" -j2 2>&1 | tee "$EPICS_FUTURE_ROOT/logs/stream.log"
```

Before each build, inspect configure/RELEASE.local or the documented override. Set EPICS_BASE to the selected Base directory and ASYN to the chosen asyn source/build top for dependants. Optional support such as calc, autosave, seq, PCRE or vendor SDKs is installed only when that family requires it. Preserve source archive hashes, tags/commits, compiler/architecture and build logs. Do not copy the legacy numeric Modbus datatype without resolving its release meaning.

## Create the first isolated application

Use the selected Base makeBaseApp.pl to create an example application, then edit configure/RELEASE.local and the application Makefile/DBD explicitly. Keep the exact paths to separately built asyn/modbus/StreamDevice. Load only a newly authored read-only fixture database first; no inherited st.cmd, shell include, value-restore file or network endpoint is an installation test.

An IOC binary needs the correct DBD registrations and linked libraries; naming ASYN or MODBUS in RELEASE alone does not register its commands. For a serial/TCP protocol, set STREAM_PROTOCOL_PATH and bind a defined asyn bus. For Modbus, configure transport, interpose layer and the actual selected function/address block.

```sh
mkdir -p integration/native-build/firstIOC
cd integration/native-build/firstIOC
"$EPICS_FUTURE_ROOT/base/bin/$EPICS_HOST_ARCH/makeBaseApp.pl" -t example firstIOC
"$EPICS_FUTURE_ROOT/base/bin/$EPICS_HOST_ARCH/makeBaseApp.pl" -i -t example firstIOC
```

The commands above assume the Base path and EPICS_HOST_ARCH established by the preceding build instructions. Generated example I/O must remain local and disconnected from hardware.

## Use the correct Modbus and StreamDevice contracts

Modbus startup chain: `drvAsynIPPortConfigure → modbusInterposeConfig → drvModbusAsynConfigure`. Verify function code, zero-based PDU address, count, signedness, byte/word order and scaling for the exact device. Links use documented `@asyn`/`@asynMask` interfaces; invented READ/COIL_WRITE suffixes are not substitutes.

StreamDevice protocols send with `out` and parse with `in`; a query such as *OPC? must be sent, then its documented reply parsed. Model-specific ACK/ENQ or binary framing must be preserved. Protocol selection without a bus binding is incomplete. Separate requested values, device acknowledgement and independent measurements.

## Bring in all twelve legacy families safely

All nominated families have their own installation, source, connection and acceptance guide:

- [mrtof_pressure](<server-mrtof_pressure_EN.md>)
- [spigrf](<server-spigrf_EN.md>)
- [traprf](<server-traprf_EN.md>)
- [teslameter](<server-teslameter_EN.md>)
- [wago_collinear](<server-wago_collinear_EN.md>)
- [wago_collinear_hammer](<server-wago_collinear_hammer_EN.md>)
- [wago_cooler](<server-wago_cooler_EN.md>)
- [wago_frontend](<server-wago_frontend_EN.md>)
- [wago_igisol_gas_recycling](<server-wago_igisol_gas_recycling_EN.md>)
- [wago_mrtof](<server-wago_mrtof_EN.md>)
- [wago_trap](<server-wago_trap_EN.md>)
- [wago_vertical](<server-wago_vertical_EN.md>)

Use the source catalogue and macro-expansion receipts first. Recover 19 global-template candidates and the HPRF source candidate by recorded hash, not by blindly replacing the complete source tree. The current inventory retains historical variants and blocked dependencies. Only a family-specific local IOC/client run can close that family's software integration gate; only connected-device measurements can close physical acceptance.

## Connect one physical device

Inventory exact device/controller/terminal revisions and ordered module process image. Complete the connection worksheet with supply, signal range/direction, pin labels, common/shield, isolation, driver/load and independent feedback. Begin with one known input and one low-energy dummy output. The simulator remains default; commissioning is an explicit disabled profile.

Read identity/status first, compare known reference points, test invalid/stale/disconnect, then explicitly enable one bounded output. Verify STOP, timeout, restart and reopen without replay; save raw samples/commands, configuration/source hashes, tolerances and operator observations. Never copy an unverified 40001 map, a generic safety-permit record or a startup-true software interlock into real equipment.

[CONNECTION_WORKSHEET.csv](<../../integration/reference/CONNECTION_WORKSHEET.csv>) · [Conditional BOM and official links](<purchasing_EN.md>)

## Troubleshooting and what remains untested

Unknown IOC command usually means the binary lacks the driver registrar/DBD/library, not that a different IP is needed. A missing template is a dependency problem; use the exact recovered candidate and inspect its macros. Wrong numerical values require raw/status/unit checks before calibration changes. Duplicate PVs or shared transports require one owner. A timeout/stale value inhibits new dependent requests and never triggers automatic reenable.

A successful native Mac demo does not certify a new Linux build, every legacy IOC, a VISA backend, real serial/RF/Modbus transport or physical safety. Record these as separate pending/blocked outcomes and preserve the previous working release.

## Source and update record

Manual ID: `future-installation`. Full inputs and SHA-256 are recorded in the integration manual catalogue. Rebuild after any source, dependency or evidence change.

[Integration catalogue](<../../integration/MANUAL_CATALOGUE.json>) · [Source audit](<../../integration/SERVER_SOURCE_INVENTORY.json>)
