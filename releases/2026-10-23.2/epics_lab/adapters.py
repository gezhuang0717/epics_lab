"""Bounded, offline laboratory adapter models and immutable data interfaces."""

from __future__ import annotations

from dataclasses import dataclass
import hashlib
import json
import math
from pathlib import Path
import struct
import threading
import time
from typing import Callable, ClassVar, Mapping
import weakref


class AdapterError(RuntimeError):
    pass


class OwnershipError(AdapterError):
    pass


class BusyError(AdapterError):
    pass


class StaleReplyError(AdapterError):
    pass


class CapabilityError(AdapterError):
    pass


def _number(value: object, minimum: float, maximum: float, label: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{label} must be a finite number")
    value = float(value)
    if not math.isfinite(value) or not minimum <= value <= maximum:
        raise ValueError(f"{label} must be within [{minimum}, {maximum}]")
    return value


def _integer(value: object, minimum: int, maximum: int, label: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int):
        raise ValueError(f"{label} must be an integer")
    if not minimum <= value <= maximum:
        raise ValueError(f"{label} must be within [{minimum}, {maximum}]")
    return value


@dataclass(frozen=True)
class CommandToken:
    generation: int
    sequence: int
    operation: str
    deadline: float


class OwnedSession:
    """One in-process owner and one outstanding command for a named resource."""

    _owners: ClassVar[weakref.WeakValueDictionary[str, OwnedSession]] = weakref.WeakValueDictionary()
    _ownership_lock: ClassVar[threading.RLock] = threading.RLock()

    def __init__(self, resource: str, clock: Callable[[], float] = time.monotonic):
        if not isinstance(resource, str) or not resource.strip():
            raise ValueError("resource must be a nonempty logical name")
        self.resource = resource
        self._clock = clock
        self._lock = threading.RLock()
        self.connected = False
        self.generation = 0
        self._sequence = 0
        self._pending: CommandToken | None = None
        self.last_ack: CommandToken | None = None

    def connect(self) -> None:
        with self._ownership_lock, self._lock:
            owner = self._owners.get(self.resource)
            if owner is not None and owner is not self:
                raise OwnershipError(f"{self.resource} already has an owner; disconnect it first")
            if self.connected:
                return
            self._owners[self.resource] = self
            self.generation += 1
            self.connected = True
            self._pending = None
            self.last_ack = None

    def disconnect(self) -> None:
        with self._ownership_lock, self._lock:
            self.connected = False
            self.generation += 1
            self._pending = None
            self.last_ack = None
            if self._owners.get(self.resource) is self:
                del self._owners[self.resource]

    def begin(self, operation: str, timeout: float = 1.0) -> CommandToken:
        timeout = _number(timeout, 0.001, 60.0, "timeout seconds")
        if not isinstance(operation, str) or not operation.strip():
            raise ValueError("operation must be a nonempty name")
        with self._lock:
            if not self.connected:
                raise AdapterError(f"{self.resource} is disconnected; connect explicitly")
            now = self._clock()
            if self._pending is not None and now > self._pending.deadline:
                self._pending = None
            if self._pending is not None:
                raise BusyError(f"{self.resource} has an outstanding operation")
            self._sequence += 1
            token = CommandToken(self.generation, self._sequence, operation, now + timeout)
            self._pending = token
            return token

    def complete(self, token: CommandToken) -> None:
        with self._lock:
            if not self.connected or self._pending is not token or token.generation != self.generation:
                raise StaleReplyError("reply belongs to a disconnected, expired or different command")
            if self._clock() > token.deadline:
                self._pending = None
                raise StaleReplyError("reply arrived after its command deadline")
            self.last_ack = token
            self._pending = None

    def acknowledge(self, operation: str) -> CommandToken:
        token = self.begin(operation)
        self.complete(token)
        return token


@dataclass(frozen=True)
class VirtualRegister:
    name: str
    address: int
    unit: str
    writable: bool
    minimum: float
    maximum: float
    boolean: bool = False


VIRTUAL_PROCESS_MAP = (
    VirtualRegister("PRESSURE", 0, "mbar", False, 0.0, 1000.0),
    VirtualRegister("VALVE", 1, "", True, 0, 1, True),
    VirtualRegister("PUMP", 2, "", True, 0, 1, True),
    VirtualRegister("FLOW", 3, "sccm", True, 0.0, 10.0),
    VirtualRegister("TEMPERATURE", 4, "degC", False, -20.0, 80.0),
)


class SimulatedProcessIO:
    """Virtual process image; these addresses are never a WAGO hardware map."""

    def __init__(self, resource: str = "SIM:WAGO:PROCESS"):
        self.session = OwnedSession(resource)
        self._registers = {item.name: item for item in VIRTUAL_PROCESS_MAP}
        self._values: dict[str, float | bool] = {
            "PRESSURE": 0.001, "VALVE": False, "PUMP": False, "FLOW": 0.0, "TEMPERATURE": 22.0
        }

    def connect(self) -> None:
        if not self.session.connected:
            self.session.connect()
            self._reset_outputs()

    def _reset_outputs(self) -> None:
        self._values.update(VALVE=False, PUMP=False, FLOW=0.0)

    def disconnect(self) -> None:
        self._reset_outputs()
        self.session.disconnect()

    def write(self, name: str, value: float | bool) -> None:
        spec = self._registers[name]
        if not spec.writable:
            raise CapabilityError(f"{name} is a simulated input")
        if spec.boolean:
            if not isinstance(value, bool):
                raise ValueError(f"{name} requires True or False")
            accepted: float | bool = value
        else:
            accepted = _number(value, spec.minimum, spec.maximum, name)
        self.session.acknowledge(f"write:{name}")
        self._values[name] = accepted

    def step(self, seconds: float) -> Mapping[str, float | bool]:
        seconds = _number(seconds, 0.0, 10.0, "step seconds")
        self.session.acknowledge("sample")
        target = 1e-6 if self._values["PUMP"] else 0.001
        if self._values["VALVE"]:
            target += 0.001 * float(self._values["FLOW"])
        self._values["PRESSURE"] += (target - float(self._values["PRESSURE"])) * (1.0 - math.exp(-seconds))
        return dict(self._values)

    def snapshot(self) -> Mapping[str, float | bool]:
        self.session.acknowledge("read")
        return dict(self._values)


@dataclass(frozen=True)
class SCPICapabilities:
    model: str
    channels: int
    output_enable: bool
    frequency_limit_hz: float = 1_000_000.0
    amplitude_limit_vpp: float = 10.0


SCPI_MODELS = {
    "33120A": SCPICapabilities("33120A", 1, False),
    "33500": SCPICapabilities("33500", 2, True),
}


class SimulatedSCPI:
    """Function-generator teaching model with explicit per-model capabilities."""

    def __init__(self, model: str, resource: str = "SIM:SCPI:GENERATOR"):
        if model not in SCPI_MODELS:
            raise CapabilityError(f"unsupported simulated model {model!r}; choose 33120A or 33500")
        self.capabilities = SCPI_MODELS[model]
        self.session = OwnedSession(resource)
        self._channels: dict[int, dict[str, float | bool | None]] = {}
        self._reset()

    def _reset(self) -> None:
        self._channels = {
            channel: {"frequency_hz": 1000.0, "amplitude_vpp": 0.0,
                      "output_enabled": False if self.capabilities.output_enable else None}
            for channel in range(1, self.capabilities.channels + 1)
        }

    def connect(self) -> None:
        if not self.session.connected:
            self.session.connect()
            self._reset()

    def disconnect(self) -> None:
        self._reset()
        self.session.disconnect()

    def set_value(self, channel: int, field: str, value: float | bool) -> None:
        channel = _integer(channel, 1, self.capabilities.channels, "channel")
        if field == "output_enabled":
            if not self.capabilities.output_enable:
                raise CapabilityError("33120A has no output-enable command; zero amplitude is not isolation")
            if not isinstance(value, bool):
                raise ValueError("output_enabled requires True or False")
            accepted: float | bool = value
        elif field == "frequency_hz":
            accepted = _number(value, 0.001, self.capabilities.frequency_limit_hz, field)
        elif field == "amplitude_vpp":
            accepted = _number(value, 0.0, self.capabilities.amplitude_limit_vpp, field)
        else:
            raise CapabilityError(f"unsupported field {field!r}")
        self.session.acknowledge(f"set:{channel}:{field}")
        self._channels[channel][field] = accepted

    def snapshot(self, channel: int = 1) -> Mapping[str, float | bool | None]:
        channel = _integer(channel, 1, self.capabilities.channels, "channel")
        self.session.acknowledge(f"read:{channel}")
        return dict(self._channels[channel])


@dataclass(frozen=True)
class NativeEPICSContract:
    pv_names: tuple[str, ...]
    profile_id: str
    connection_state: str = "DISCONNECTED"

    def __post_init__(self) -> None:
        if not isinstance(self.profile_id, str) or not self.profile_id or not isinstance(self.pv_names, (list, tuple)) or not self.pv_names:
            raise ValueError("profile_id and explicit PV names are required")
        if any(not isinstance(name, str) or not name or any(character.isspace() for character in name) for name in self.pv_names):
            raise ValueError("PV names must be nonempty text without whitespace")
        object.__setattr__(self, "pv_names", tuple(self.pv_names))
        if len(set(self.pv_names)) != len(self.pv_names):
            raise ValueError("duplicate PV names")
        if self.connection_state != "DISCONNECTED":
            raise ValueError("native EPICS connections are not implemented in this offline contract")

    def read(self, pv_name: str) -> None:
        raise CapabilityError("native EPICS transport requires a separately verified adapter")

    def write(self, pv_name: str, value: object) -> None:
        raise CapabilityError("native EPICS writes are unavailable in this offline contract")


@dataclass(frozen=True)
class AcquisitionEvent:
    event_id: int
    timestamp_ns: int
    channel: int

    def __post_init__(self) -> None:
        _integer(self.event_id, 0, 2**64 - 1, "event_id")
        _integer(self.timestamp_ns, 0, 2**64 - 1, "timestamp_ns")
        _integer(self.channel, 0, 2**32 - 1, "channel")


class AcquisitionService:
    """Bounded event collector with a new, explicitly versioned binary format."""

    RECORD = struct.Struct("<QQI")

    def __init__(self, max_events: int = 10000):
        self.max_events = _integer(max_events, 1, 100000, "max_events")
        self.running = False
        self._started = False
        self._events: list[AcquisitionEvent] = []

    @property
    def events(self) -> tuple[AcquisitionEvent, ...]:
        return tuple(self._events)

    def start(self) -> None:
        if self._started:
            raise AdapterError("create a new acquisition service for another run")
        self._started = True
        self.running = True

    def append(self, event: AcquisitionEvent) -> None:
        if not self.running:
            raise AdapterError("acquisition is stopped")
        if not isinstance(event, AcquisitionEvent):
            raise TypeError("append requires AcquisitionEvent")
        if len(self._events) >= self.max_events:
            self.running = False
            raise AdapterError("event capacity reached; run stopped")
        if self._events and (event.event_id <= self._events[-1].event_id or event.timestamp_ns < self._events[-1].timestamp_ns):
            raise ValueError("event IDs must increase and timestamps must not decrease")
        self._events.append(event)

    def stop(self) -> None:
        self.running = False

    def save(self, directory: str | Path) -> Path:
        if self.running or not self._started:
            raise AdapterError("start and stop acquisition before saving")
        directory = Path(directory)
        directory.mkdir(parents=True, exist_ok=False)
        payload = b"".join(self.RECORD.pack(event.event_id, event.timestamp_ns, event.channel) for event in self._events)
        with (directory / "events.bin").open("xb") as stream:
            stream.write(payload)
        manifest = {
            "schema": "epics-lab-acquisition/1", "evidence_class": "model-simulation",
            "record_format": "little-endian uint64 event_id, uint64 timestamp_ns, uint32 channel",
            "record_bytes": self.RECORD.size, "event_count": len(self._events),
            "raw_file": "events.bin", "sha256": hashlib.sha256(payload).hexdigest(),
            "last_event_id_decimal": str(self._events[-1].event_id) if self._events else None,
            "source_formats_preserved": "No imported acquisition format is converted by this service.",
        }
        with (directory / "acquisition.json").open("x", encoding="utf-8") as stream:
            json.dump(manifest, stream, indent=2)
            stream.write("\n")
        return directory / "acquisition.json"

    @classmethod
    def reopen(cls, directory: str | Path) -> tuple[AcquisitionEvent, ...]:
        directory = Path(directory).resolve(strict=True)
        manifest_file = directory / "acquisition.json"
        if not manifest_file.resolve(strict=True).is_relative_to(directory) or manifest_file.stat().st_size > 10000:
            raise ValueError("acquisition manifest must remain inside the bundle and below 10 KB")
        manifest = json.loads(manifest_file.read_text(encoding="utf-8"))
        if manifest.get("schema") != "epics-lab-acquisition/1" or manifest.get("raw_file") != "events.bin":
            raise ValueError("unsupported acquisition schema or raw-file path")
        event_count = _integer(manifest.get("event_count"), 0, 100000, "event_count")
        expected_size = event_count * cls.RECORD.size
        raw_file = directory / "events.bin"
        if not raw_file.resolve(strict=True).is_relative_to(directory):
            raise ValueError("event file escapes the acquisition bundle")
        if raw_file.stat().st_size != expected_size or manifest.get("record_bytes") != cls.RECORD.size:
            raise ValueError("event file length does not match the manifest")
        payload = raw_file.read_bytes()
        if hashlib.sha256(payload).hexdigest() != manifest.get("sha256"):
            raise ValueError("event file checksum mismatch")
        events = tuple(AcquisitionEvent(*values) for values in cls.RECORD.iter_unpack(payload))
        if any(second.event_id <= first.event_id or second.timestamp_ns < first.timestamp_ns for first, second in zip(events, events[1:])):
            raise ValueError("event ordering is invalid")
        return events


class SimulatedMotionCamera:
    """A millimetre axis and deterministic grayscale image teaching model."""

    def __init__(self, resource: str = "SIM:MOTION:CAMERA"):
        self.session = OwnedSession(resource)
        self.position_mm = 0.0
        self.target_mm = 0.0
        self.speed_mm_s = 1.0

    def connect(self) -> None:
        if not self.session.connected:
            self.session.connect()
            self.target_mm = self.position_mm

    def disconnect(self) -> None:
        self.target_mm = self.position_mm
        self.session.disconnect()

    def move(self, target_mm: float, speed_mm_s: float = 1.0) -> None:
        target_mm = _number(target_mm, -10.0, 10.0, "target mm")
        speed_mm_s = _number(speed_mm_s, 0.01, 5.0, "speed mm/s")
        self.session.acknowledge("move")
        self.target_mm = target_mm
        self.speed_mm_s = speed_mm_s

    def stop(self) -> None:
        self.session.acknowledge("stop")
        self.target_mm = self.position_mm

    def step(self, seconds: float) -> float:
        seconds = _number(seconds, 0.0, 1.0, "step seconds")
        self.session.acknowledge("sample-position")
        distance = self.target_mm - self.position_mm
        self.position_mm += math.copysign(min(abs(distance), self.speed_mm_s * seconds), distance)
        return self.position_mm

    def capture(self, width: int = 64, height: int = 48) -> bytes:
        width = _integer(width, 1, 256, "width")
        height = _integer(height, 1, 256, "height")
        self.session.acknowledge("capture")
        centre = (self.position_mm + 10.0) / 20.0 * (width - 1)
        pixels = bytes(round(255.0 * math.exp(-((column - centre) ** 2 + (row - (height - 1) / 2.0) ** 2) / 50.0))
                       for row in range(height) for column in range(width))
        return f"P5\n{width} {height}\n255\n".encode("ascii") + pixels


@dataclass(frozen=True)
class RunBundleReference:
    directory: Path
    manifest_name: str
    manifest_sha256: str

    @classmethod
    def open(cls, directory: str | Path, manifest_name: str = "manifest.json") -> RunBundleReference:
        directory = Path(directory).resolve(strict=True)
        if Path(manifest_name).name != manifest_name or manifest_name in {".", ".."}:
            raise ValueError("manifest_name must be one filename")
        manifest_path = directory / manifest_name
        if not manifest_path.resolve(strict=True).is_relative_to(directory):
            raise ValueError("manifest escapes the bundle")
        if manifest_path.stat().st_size > 1_000_000:
            raise ValueError("manifest exceeds 1 MB")
        manifest_bytes = manifest_path.read_bytes()
        manifest = json.loads(manifest_bytes)
        if not isinstance(manifest, dict):
            raise ValueError("manifest must be a JSON object")
        return cls(directory, manifest_name, hashlib.sha256(manifest_bytes).hexdigest())

    def manifest(self) -> dict[str, object]:
        manifest_path = self.directory / self.manifest_name
        if not manifest_path.resolve(strict=True).is_relative_to(self.directory):
            raise ValueError("manifest escapes the bundle")
        if manifest_path.stat().st_size > 1_000_000:
            raise ValueError("manifest exceeds 1 MB")
        payload = manifest_path.read_bytes()
        if hashlib.sha256(payload).hexdigest() != self.manifest_sha256:
            raise AdapterError("bundle manifest changed; open an explicit new reference")
        return json.loads(payload)

    def file(self, relative_path: str, sha256: str) -> Path:
        self.manifest()
        if not isinstance(relative_path, str) or Path(relative_path).is_absolute():
            raise ValueError("bundle files require relative paths")
        result = (self.directory / relative_path).resolve(strict=True)
        if not result.is_relative_to(self.directory) or not result.is_file():
            raise ValueError("file must remain inside its bundle")
        digest = hashlib.sha256()
        with result.open("rb") as stream:
            for block in iter(lambda: stream.read(1024 * 1024), b""):
                digest.update(block)
        if digest.hexdigest() != sha256:
            raise AdapterError("bundle file checksum mismatch")
        return result


class NumericalJob:
    """An explicitly stepped decay-model job; never executes external programs."""

    def __init__(self, steps: int = 100, timestep_s: float = 0.1, decay_rate_s: float = 1.0):
        self.steps = _integer(steps, 1, 100000, "steps")
        self.timestep_s = _number(timestep_s, 0.000001, 10.0, "timestep seconds")
        self.decay_rate_s = _number(decay_rate_s, 0.0, 1000.0, "decay rate 1/s")
        self.state = "PENDING"
        self.completed_steps = 0
        self.population_fraction = 1.0

    def start(self) -> None:
        if self.state != "PENDING":
            raise AdapterError("a job can start only once")
        self.state = "RUNNING"

    def advance(self, steps: int = 1) -> dict[str, object]:
        steps = _integer(steps, 1, 1000, "advance steps")
        if self.state != "RUNNING":
            raise AdapterError("job is not running")
        self.completed_steps = min(self.steps, self.completed_steps + steps)
        self.population_fraction = math.exp(-self.decay_rate_s * self.completed_steps * self.timestep_s)
        if self.completed_steps == self.steps:
            self.state = "COMPLETED"
        return self.status()

    def cancel(self) -> None:
        if self.state in {"PENDING", "RUNNING"}:
            self.state = "CANCELLED"

    def status(self) -> dict[str, object]:
        return {"state": self.state, "completed_steps": self.completed_steps, "steps": self.steps,
                "progress": self.completed_steps / self.steps, "population_fraction": self.population_fraction,
                "model": "dN/dt=-rate*N", "evidence_class": "model-simulation"}


def integration_status() -> dict[str, dict[str, str]]:
    return {
        "wago": {"status": "SIMULATED", "gate": "Exact controller, terminal order and process image required for physical use"},
        "scpi": {"status": "SIMULATED", "gate": "Exact model, capability profile and verified transport required"},
        "native_epics": {"status": "DISCONNECTED_CONTRACT", "gate": "Reviewed PV allowlist and a separately tested client required"},
        "can": {"status": "BLOCKED_PHYSICAL_PROFILE", "gate": "Exact model, CAN protocol, bus settings and limits required"},
        "snmp": {"status": "BLOCKED_PHYSICAL_PROFILE", "gate": "Exact model, parsed MIB, OIDs and access policy required"},
        "acquisition": {"status": "OFFLINE_FILE_SERVICE", "gate": "Device timing and imported raw formats remain separate"},
        "motion_camera": {"status": "SIMULATED", "gate": "Travel limits, homing, driver and camera identity required"},
        "scanner_analysis": {"status": "IMMUTABLE_FILE_REFERENCE", "gate": "Existing application schema and round-trip checks required"},
        "numerical_jobs": {"status": "STEPPED_MODEL", "gate": "External programs need separate bounded and licensed runners"},
    }
