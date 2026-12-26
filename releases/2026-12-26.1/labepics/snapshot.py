"""Save all set values under a name, compare them with the present, and restore them.

A snapshot holds VSet and Ramp of every supply and every setting. It deliberately holds no
on/off state: loading a snapshot can change values but never switches anything on.
Files are plain JSON in data/snapshots/, so they can be read, copied and kept in Git.
"""
import json
import re
import time

from . import generate


def folder():
    d = generate.DATA / "snapshots"
    d.mkdir(parents=True, exist_ok=True)
    return d


def path(name):
    if not re.fullmatch(r"[\w\-. ]{1,60}", name) or name.startswith("."):
        raise ValueError("A snapshot name may use letters, digits, spaces and _ - . (at most 60).")
    return folder() / f"{name}.json"


def names():
    """Newest first."""
    return [p.stem for p in sorted(folder().glob("*.json"), key=lambda p: p.stat().st_mtime, reverse=True)]


def set_pvs(lab):
    """PVs a snapshot contains, without prefix, with their unit and smallest shown step."""
    out = {}
    for c in lab.channels.values():
        step = 10.0 ** -c.decimals
        if c.kind == "supply":
            out[c.name + ":VSet"] = (c.unit, step)
            out[c.name + ":Ramp"] = (c.unit + "/s", step)
        elif c.kind == "setting":
            out[c.name] = (c.unit, step)
    return out


def write(name, values, note=""):
    p = path(name)
    tmp = p.with_suffix(".new")
    tmp.write_text(json.dumps({"saved": time.strftime("%Y-%m-%d %H:%M:%S"), "note": note, "values": values},
                              indent=1, ensure_ascii=False), encoding="utf-8")
    tmp.replace(p)
    return p


def read(name):
    return json.loads(path(name).read_text(encoding="utf-8"))


def differences(lab, saved, present):
    """[(pv, saved, present, unit)] for every value that differs by more than its last digit."""
    out = []
    for pv, (unit, step) in set_pvs(lab).items():
        a, b = saved.get(pv), present.get(pv)
        if a is not None and (b is None or abs(a - b) > 0.6 * step):
            out.append((pv, a, b, unit))
    return out
