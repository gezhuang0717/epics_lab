# Laboratory adapter foundations

Release 2026-10-23.1. This guide describes `epics_lab/adapters.py` and `examples/adapters.json`.

## What is included

These APIs provide working offline models and data boundaries for the B9 families. They use only the Python standard library. Importing the module opens no socket, imports no vendor IOC, starts no thread or subprocess, and contacts no instrument. The native EPICS, CAN and SNMP entries describe outstanding integration gates. They do not provide a live transport.

| API | Available behavior | Evidence boundary |
|---|---|---|
| `OwnedSession` | Explicit connection, one in-process owner, one outstanding operation, deadline and generation tokens | Offline session logic; cross-process ownership is not implemented here |
| `SimulatedProcessIO` | Virtual process image, valve/pump/flow requests and pressure response | Teaching model; addresses are not a WAGO process image |
| `SimulatedSCPI` | One-channel 33120A and two-channel 33500 capabilities, channel settings and reset | Function-generator model; SCPI command transport is absent |
| `NativeEPICSContract` | Immutable profile identifier and explicit PV list; always disconnected | Reads and writes raise `CapabilityError` |
| `AcquisitionService` | Bounded event collection, binary save and checksum-verified reopen | Offline data service; no TDC or timing driver |
| `SimulatedMotionCamera` | Bounded axis movement, stop/reconnect behavior and deterministic PGM frames | Simulated position/image; no homing or camera driver |
| `RunBundleReference` | Read-only, checksum-verified references to existing manifests/files | No modifications to existing scanner or analysis applications |
| `NumericalJob` | Explicitly stepped decay-model progress, completion and cancellation | No external solver, shell command or arbitrary program execution |

`integration_status()` exposes these distinctions as structured data. CAN and SNMP remain `BLOCKED_PHYSICAL_PROFILE`; the native EPICS entry is `DISCONNECTED_CONTRACT`.

## How to use it

From `/Volumes/PSSD/codex/epics/releases/2026-10-23.1`, use the release's selected Python interpreter. The following script writes only a new example run inside the release. Choose a different output name if it already exists.

```sh
python - <<'PY'
from pathlib import Path
from epics_lab.adapters import AcquisitionEvent, AcquisitionService, SimulatedProcessIO

plant = SimulatedProcessIO("SIM:EXAMPLE:VACUUM")
plant.connect()
plant.write("PUMP", True)
print(plant.step(1.0))
plant.disconnect()

acquisition = AcquisitionService(max_events=2)
acquisition.start()
acquisition.append(AcquisitionEvent(9007199254740993, 1000000001, 0))
acquisition.append(AcquisitionEvent(9007199254740994, 1000000002, 1))
acquisition.stop()
output = Path("outputs/adapter-example")
print(acquisition.save(output))
assert AcquisitionService.reopen(output) == acquisition.events
PY
```

Reproduce the focused tests:

```sh
PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -p test_adapters.py -v
```

Tests create temporary files beneath the release's `tests` directory and remove those temporary directories on completion. They exercise duplicate ownership, command serialization, stale replies, reconnect, limits, model differences, exact uint64 persistence, corruption, recording failure, stop, immutable file access and job cancellation. The first development pass found a macOS `/var` versus `/private/var` test-path comparison and corrected the assertion to compare resolved paths. The root validation record states the final interpreter and observed result; this guide makes no hardware claim.

### Connection and command lifecycle

```python
from epics_lab.adapters import OwnedSession, StaleReplyError

session = OwnedSession("SIM:SHARED:DEVICE")
session.connect()
token = session.begin("set-frequency", timeout=0.5)
session.complete(token)
session.disconnect()
```

`begin()` accepts 0.001–60 seconds and fails while another operation is pending. After a deadline expires, a new command may start; the previous token can no longer acknowledge it. Disconnect invalidates pending tokens and increments the generation. Reconnect clears acknowledgements and carries no command queue. Call the adapter's `connect()`/`disconnect()` methods so its simulated output reset is also applied.

Ownership is limited to this process. A physical driver will need an operating-system or service ownership mechanism, bounded I/O, explicit cancellation and the relevant transport tests. `OwnedSession` does not interrupt a blocking third-party function and does not establish real-time timing.

### Virtual process I/O and vacuum/gas

| Virtual address | Name | Direction | Unit and range |
|---|---|---|---|
| 0 | `PRESSURE` | Model input | mbar, 0–1000 |
| 1 | `VALVE` | Request | Boolean |
| 2 | `PUMP` | Request | Boolean |
| 3 | `FLOW` | Request | sccm, 0–10 |
| 4 | `TEMPERATURE` | Model input | degC, fixed 22 in this fixture |

These invented addresses demonstrate process-image concepts only. The model uses

`p_next = p + (p_target - p) * (1 - exp(-dt / 1 s))`.

The base target is `1e-6 mbar` with the pump active and `0.001 mbar` otherwise. An open valve adds `0.001 mbar/sccm × flow`. `step()` accepts 0–10 seconds. This lumped response is an illustrative fixture, with no conductance, gas load, pump curve or calibration claim. All output requests reset on disconnect and reconnect.

Before physical WAGO work, record the exact controller and firmware, ordered terminal models, process-image offsets, bit/word packing, endianness, scaling, supply, grounding, input/output electrical levels and independent protection. Replace this virtual map with a separately reviewed model-specific map. Do not upload it to a controller.

### Instrument model capabilities

```python
from epics_lab.adapters import SimulatedSCPI

generator = SimulatedSCPI("33500", "SIM:BENCH:GENERATOR")
generator.connect()
generator.set_value(1, "frequency_hz", 1200.0)
generator.set_value(2, "amplitude_vpp", 0.5)
generator.set_value(2, "output_enabled", True)
print(generator.snapshot(2))
generator.disconnect()
```

The 33500 model has two logical channels with one shared session owner. The 33120A model has one channel and no output-enable operation; `output_enabled` is `None`. Attempting that operation raises `CapabilityError`. A zero amplitude request does not establish physical isolation.

Both profiles deliberately use teaching limits of 0.001–1,000,000 Hz and 0–10 Vpp; these are not complete manufacturer operating ranges. Disconnect/reconnect restores the initial simulated settings and never replays enable requests. Magnet supplies and other SCPI instruments need their own models and capabilities rather than inheriting function-generator controls.

### Acquisition and original data formats

`AcquisitionEvent` accepts exact integers: event ID and timestamp are unsigned 64-bit; channel is unsigned 32-bit. Booleans and floating-point substitutes are rejected. IDs increase strictly and timestamps do not decrease. Each service starts once, holds at most 100,000 events and stops when capacity is exceeded. Save requires a stopped run and a new directory; existing output is never overwritten.

`events.bin` is a new format: little-endian `<QQI`, 20 bytes per event. `acquisition.json` records schema `epics-lab-acquisition/1`, count, byte size and SHA-256. The last event ID is also represented as a decimal string to avoid JavaScript's integer precision limit. Reopen checks count, size, hash and ordering. Saving errors propagate to the caller; a partial directory remains evidence of an interrupted save and is not a valid accepted run.

This service does not convert GSI/MCS/RoentDek/Swabian data. Preserve original raw files and their native integer/timing semantics; add a format-specific, separately tested reader later. EPICS should publish controls, status, count and file references rather than every event.

### Motion and images

The simulated axis accepts targets −10 to +10 mm, speeds 0.01–5 mm/s and update intervals 0–1 s. `stop()` holds the present simulated position. Reconnection holds that position and does not resume the previous target. `capture()` returns a PGM-P5 byte string, at most 256×256 pixels; save it explicitly if needed. Image intensity is a deterministic Gaussian spot whose horizontal centre follows the simulated axis. It is not an optical calibration.

Physical motion requires verified travel limits, homing, limit switches, drive mode, stopping distance and ownership. Physical camera integration requires device identity, exposure/trigger semantics and a separate image pipeline.

### Existing scanners, analysis and numerical jobs

Open an existing result with `RunBundleReference.open(directory, manifest_name="manifest.json")`; applications using `run.json` can pass that filename explicitly. The manifest must be a JSON object no larger than 1 MB. The reference freezes its SHA-256. `manifest()` rejects later changes. `file(relative_path, expected_sha256)` permits only contained files and checks their bytes. Relative paths and resolved symlinks cannot escape the bundle. The API returns paths and fresh manifest data; it never imports or edits Mulberry, PyMassScanner, TrapLab, Cloudberry or the GSI studios.

`NumericalJob` is a small lifecycle example, solving `N/N0 = exp(-rate × t)` analytically. Parameters are steps 1–100,000, timestep 1 µs–10 s and decay rate 0–1000 s⁻¹. Each `advance()` call requests 1–1000 steps. A completed/cancelled job cannot restart. SIMION and other licensed/external solvers need separately bounded runners with their own resource ownership and evidence.

## Why these boundaries exist

The existing sources show useful separation between facility metadata, simulated plants, IOC publication and user interfaces. The new models retain those architectural ideas with distinct `SIM:` resource identifiers. They do not import production PV databases, hostnames, startup scripts or source code. Licence review remains necessary before copying source implementation into future adapters.

Selected sources were read statically on 2026-10-23; no source module was executed. Hashes identify only these files, not whole-tree equivalence.

| Source file | Inspected pattern | SHA-256 |
|---|---|---|
| `/Users/zhuang/Downloads/labctl/labctl/facility.py` | Device units/limits, backend boundary, separate set/read fields | `4f26dc2d030525c4b2fe67f59a76716f7aefc111eaea738fe2bc783f282f79a4` |
| `/Users/zhuang/Downloads/labctl/labctl/ioc/sim_ioc.py` | Facility-driven simulated PV publication | `dc2c0d25dca55e3c237c0e02bf0a24833f33618c22db094572c7078206dd18d5` |
| `/Users/zhuang/Downloads/brif-lab-controls/ioc/sim_ioc.py` | Plant model separate from IOC; production-name and discovery hazards | `04b492b8eee0603d1fa7ce3d4d63044deecc0233bfb89f52c8953b868941e695` |
| `/Volumes/PSSD/codex/1_codes_IGISOL_control-gitlab/rf-generator-driver-2026-main/rf_gen_driver.py` | Shared physical session for dual logical channels; model-specific output support | `0a4995018e6080b7c502928488bed0824a6fc76ef5d80060ed4c3453f5c7a787` |
| `/Volumes/PSSD/codex/1_codes_IGISOL_control-gitlab/magnet-epics-python-drivers-main/sm6000_ioc.py` | Single worker owns connection; queued writes and measured/setpoint separation | `53875ff49c8b8ae45d2e10976740fceb0b9af8440f763f8b28706b2db4784e0b` |

These source observations guide a new offline implementation. Historical source comments about tested instruments remain historical claims. Real protocol acceptance, measured readbacks, operator usability and hardware commissioning are outstanding independently.
