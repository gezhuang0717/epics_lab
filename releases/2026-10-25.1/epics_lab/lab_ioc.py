"""Actual localhost CA server for the three standalone LAB teaching models."""
import argparse
import json
import math
import subprocess
import sys
import time
from pathlib import Path

from .ioc import ROOT, configure_network, ownership
from .lab_models import FAMILIES, PREFIX, SPECS, LabSimulation, load_config

from .journal import CommandJournal

class SamplingPause(RuntimeError):
    pass


def advance_elapsed(lab, seconds):
    """Integrate elapsed time; a long scheduler pause requires an explicit restart."""
    if not math.isfinite(seconds) or seconds <= 0:
        raise ValueError("Elapsed sampling time must be finite and positive")
    if seconds > 3.:
        for device in lab.devices.values():
            device.write("STOP", 1)
            device.values.update(CONNECTED=0, QUALITY="STALE", **{
                "DATA:AGE": seconds, "ERROR:TEXT": "Sampling pause; restart required"})
        raise SamplingPause("Sampling pause; restart required")
    steps = math.ceil(seconds)
    for _ in range(steps):
        values = lab.tick(seconds / steps)
    return values


def serve(config):
    configure_network(config)
    from caproto import ChannelType
    from caproto.server import PVGroup, pvproperty, run
    with ownership(config) as runtime:
        lab = LabSimulation(config, origin=time.time())
        attributes, lookup = {}, {}
        log = CommandJournal(runtime / "lab-commands.jsonl")
        timing_error = ""

        def make_putter(family, suffix):
            async def putter(group, instance, value):
                scalar = value.item() if hasattr(value, "item") else value[0] if hasattr(value, "__len__") else value
                # STOP remains available even when recording storage has failed.
                if suffix != "STOP":
                    log.healthy()
                    if timing_error:
                        raise RuntimeError(timing_error)
                accepted = lab.devices[family].write(suffix, scalar)
                try:
                    log.append({"timestamp": time.time(), "family": family, "suffix": suffix, "value": scalar, "evidence_class": "IOC_CLIENT_SIM"})
                except RuntimeError:
                    if suffix != "STOP":
                        raise
                return accepted
            return putter

        for family in FAMILIES:
            for suffix, item in SPECS[family].items():
                attribute = f"pv_{len(lookup)}"
                dtype = ChannelType.STRING if item["type"] == "string" else int if item["type"] == "int" else float
                meta = {}
                if item["type"] != "string":
                    wire_unit = item.get("ca_unit", item["unit"])
                    if len(wire_unit.encode("ascii")) > 8:
                        raise ValueError(f"{family}:{suffix} needs an explicit CA unit alias of at most 8 bytes")
                    meta["units"] = wire_unit
                    if "limits" in item:
                        meta.update(lower_ctrl_limit=item["limits"][0], upper_ctrl_limit=item["limits"][1])
                attributes[attribute] = pvproperty(name=PREFIX + family + ":" + suffix,
                    value=lab.devices[family].values[suffix], dtype=dtype, max_length=1,
                    read_only=item["access"] == "ro", put=None if item["access"] == "ro" else make_putter(family, suffix), **meta)
                lookup[attribute] = (family, suffix)

        async def startup(group, instance, async_lib):
            nonlocal timing_error
            published = {}
            previous = time.monotonic()
            values = {family: dict(device.values) for family, device in lab.devices.items()}
            while True:
                if log.error:
                    for device in lab.devices.values():
                        device.write("STOP", 1)
                        device.values["ERROR:TEXT"] = "Journal I/O failed; outputs stopped"
                for attribute, (family, suffix) in lookup.items():
                    # Timestamp/age are explicit PVs; CA timestamp marks publication.
                    value = values[family][suffix]
                    if published.get(attribute) != value:
                        await getattr(group, attribute).write(value, verify_value=False)
                        published[attribute] = value
                await async_lib.library.sleep(config["sample_period"])
                now = time.monotonic()
                elapsed, previous = now - previous, now
                if timing_error:
                    for device in lab.devices.values():
                        device.values["DATA:AGE"] += elapsed
                    values = {family: dict(device.values) for family, device in lab.devices.items()}
                else:
                    try:
                        values = advance_elapsed(lab, elapsed)
                    except SamplingPause as error:
                        timing_error = str(error)
                        values = {family: dict(device.values) for family, device in lab.devices.items()}

        attributes[next(iter(attributes))].startup(startup)
        group = type("LaboratoryControlIOC", (PVGroup,), attributes)(prefix="")
        (runtime / "lab-active.json").write_text(json.dumps(config, indent=2) + "\n")
        repeater = subprocess.Popen([sys.executable, "-B", "-c", "from caproto.sync.repeater import run; run(host='127.0.0.1')"])
        try:
            time.sleep(.2)
            print(json.dumps({"status": "starting", "mode": "SIM", "platform": "LAB", "families": list(FAMILIES), "pvs": len(group.pvdb), "port": config["port"]}), flush=True)
            run(group.pvdb, interfaces=["127.0.0.1"], log_pv_names=False)
        finally:
            lab.close()
            repeater.terminate()
            try:
                repeater.wait(timeout=1)
            except subprocess.TimeoutExpired:
                repeater.kill(); repeater.wait(timeout=1)
            log.close()

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", default=str(ROOT / "examples/lab_sim.json"))
    args = parser.parse_args()
    serve(load_config(Path(args.config)))

if __name__ == "__main__":
    main()
