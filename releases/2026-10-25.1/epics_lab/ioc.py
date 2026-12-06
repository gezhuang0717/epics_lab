import contextlib
import fcntl
import json
import os
import socket
import subprocess
import sys
import time
from pathlib import Path

from .catalogue import prefix
from .model import Laboratory, LIMITS
from .journal import CommandJournal

ROOT = Path(__file__).resolve().parents[1]


def configure_network(config):
    settings = {
        "EPICS_CA_AUTO_ADDR_LIST": "NO", "EPICS_CA_ADDR_LIST": f"127.0.0.1:{config['port']}",
        "EPICS_CA_SERVER_PORT": str(config["port"]), "EPICS_CA_REPEATER_PORT": str(config["repeater_port"]),
        "EPICS_CAS_INTF_ADDR_LIST": "127.0.0.1", "EPICS_CAS_AUTO_BEACON_ADDR_LIST": "NO",
        "EPICS_CAS_BEACON_ADDR_LIST": f"127.0.0.1:{config['repeater_port']}",
    }
    os.environ.update(settings)
    return settings


@contextlib.contextmanager
def ownership(config):
    runtime = ROOT / ".runtime"
    runtime.mkdir(exist_ok=True)
    with (runtime / "instance.lock").open("a+") as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError as error:
            raise RuntimeError("A training IOC already owns this release. Stop it before starting another instance.") from error
        sockets = []
        try:
            for kind, port in ((socket.SOCK_STREAM, config["port"]), (socket.SOCK_DGRAM, config["port"]), (socket.SOCK_DGRAM, config["repeater_port"])):
                probe = socket.socket(socket.AF_INET, kind)
                sockets.append(probe)
                probe.bind(("127.0.0.1", port))
        except OSError as error:
            raise RuntimeError(f"Local IOC/repeater ports {config['port']}/{config['repeater_port']} are occupied; stop the owning process or choose another port.") from error
        finally:
            for probe in sockets:
                probe.close()
        lock.seek(0)
        lock.truncate()
        lock.write(json.dumps({"pid": os.getpid(), "config": config}))
        lock.flush()
        yield runtime


def serve(config):
    configure_network(config)
    from caproto import ChannelType
    from caproto.server import PVGroup, pvproperty, run

    with ownership(config) as runtime:
        utc_origin = time.time() - time.monotonic()
        lab = Laboratory(config, time.monotonic() + utc_origin)
        attributes = {}
        lookup = {}
        event_log = runtime / "commands.jsonl"
        journal = CommandJournal(event_log)

        def make_putter(case_id, suffix):
            async def putter(group, instance, value):
                device = lab.devices[case_id]
                if device.specs[suffix]["type"] == "string":
                    value = value[0] if not isinstance(value, str) else value
                    if isinstance(value, bytes):
                        value = value.decode("ascii")
                elif device.specs[suffix]["type"].endswith("array"):
                    value = [int(item) for item in value]
                else:
                    value = value.item() if hasattr(value, "item") else value[0] if hasattr(value, "__len__") else value
                if suffix != "STOP":
                    journal.healthy()
                try:
                    accepted = device.write(suffix, value, time.monotonic() + utc_origin)
                except ValueError as error:
                    device.values["ERROR:CODE"] = 1
                    device.values["ERROR:TEXT"] = str(error)[:39]
                    raise
                try:
                    journal.append({"timestamp": time.time(), "case_id": case_id, "suffix": suffix, "value": value, "evidence_class": "IOC_CLIENT_SIM"})
                except RuntimeError:
                    if suffix != "STOP":
                        raise
                return accepted
            return putter

        for case_id, device in lab.devices.items():
            for suffix, spec in device.specs.items():
                attribute = f"pv_{len(lookup)}"
                value = device.values[suffix]
                dtype = ChannelType.STRING if isinstance(value, str) else float if spec["type"] in ("float", "float_array") else int
                metadata = {}
                if dtype in (float, int):
                    metadata["units"] = spec.get("unit", "")
                    bounds = spec.get("proposed_limits", LIMITS.get(suffix))
                    if isinstance(bounds, (list, tuple)):
                        metadata.update(lower_ctrl_limit=bounds[0], upper_ctrl_limit=bounds[1])
                attributes[attribute] = pvproperty(
                    name=prefix(case_id) + suffix, value=value, dtype=dtype,
                    max_length=32 if spec["type"].endswith("array") else 1,
                    read_only=spec["access"] == "ro",
                    alarm_group=attribute,
                    put=None if spec["access"] == "ro" else make_putter(case_id, suffix),
                    **metadata,
                )
                lookup[attribute] = (case_id, suffix)

        async def startup(group, instance, async_lib):
            published = {}
            journal_failed = False
            while True:
                lab.tick(time.monotonic() + utc_origin)
                try:
                    journal.healthy()
                except RuntimeError:
                    for device in lab.devices.values():
                        if not journal_failed:
                            device.stop(time.monotonic() + utc_origin)
                        device.sample_quality = device.values["QUALITY"] = "INVALID"
                        device.values["ERROR:CODE"] = 4
                        device.values["ERROR:TEXT"] = "Journal I/O failed; outputs stopped"
                    journal_failed = True
                for attribute, (case_id, suffix) in lookup.items():
                    device = lab.devices[case_id]
                    value = device.values[suffix]
                    key = (tuple(value) if isinstance(value, list) else value, device.last_sample)
                    if published.get(attribute) != key:
                        await getattr(group, attribute).write(value, verify_value=False, timestamp=device.last_sample)
                        published[attribute] = key
                    if int(attribute.removeprefix("pv_")) % 64 == 0:
                        await async_lib.library.sleep(0)
                await async_lib.library.sleep(0.05)

        first = next(iter(attributes))
        attributes[first].startup(startup)
        group = type("TrainingIOC", (PVGroup,), attributes)(prefix="")
        (runtime / "active.json").write_text(json.dumps(config, indent=2) + "\n")
        print(json.dumps({"status": "starting", "mode": "SIM", "cases": len(lab.devices), "pvs": len(group.pvdb), "port": config["port"]}), flush=True)
        repeater = subprocess.Popen([sys.executable, "-B", "-c", "from caproto.sync.repeater import run; run(host='127.0.0.1')"])
        try:
            time.sleep(0.25)
            run(group.pvdb, interfaces=["127.0.0.1"], log_pv_names=False)
        finally:
            repeater.terminate()
            try:
                repeater.wait(timeout=1)
            except subprocess.TimeoutExpired:
                repeater.kill()
                repeater.wait(timeout=1)
            journal.close()
