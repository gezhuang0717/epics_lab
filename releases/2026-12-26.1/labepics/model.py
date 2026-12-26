"""Read mylab.yaml and refuse anything that could not work or would be unsafe.

Everything else in this package takes the Lab object made here, so a mistake in
the file is reported once, in plain words, before any IOC is started.
"""
import re
from dataclasses import dataclass, field

import yaml

# Vacuum gauges with a 0-10 V output: (EPICS CALC formula with A = volts, unit,
# lowest and highest voltage that is a real measurement). Outside = gauge off or broken.
GAUGES = {
    "pkr251": ("10**(1.667*A-11.33)", "mbar", 1.8, 8.65),
    "pkr361": ("10**(1.667*A-11.33)", "mbar", 1.397, 8.65),
    "tpr280": ("10**(A-5.5)", "mbar", 2.2, 8.55),
}
DEVICE_TYPES = {
    "wago": {"pressure", "analog", "digital", "switch", "valve", "supply"},
    "scpi": {"analog", "switch", "supply", "setting"},
    "iseg": {"supply"},
    "vacom": {"pressure"},
    "tpg": {"pressure"},
    "pfeiffer": {"analog", "switch"},
}
KINDS = {
    # kind: (required keys, optional keys) besides kind/device/desc/sim
    "pressure": (set(), {"ai", "gauge", "warn", "channel"}),
    "analog": (set(), {"ai", "read", "ask", "answer", "channel", "from", "to", "scale", "offset", "unit", "decimals",
                       "low", "lolo", "high", "hihi"}),
    "digital": ({"di"}, {"labels", "alarm_when"}),
    "switch": (set(), {"do", "set", "labels", "on_stop", "pulse", "channel", "interlock"}),
    "valve": ({"do"}, {"opened", "closed", "travel", "on_stop", "interlock"}),
    "supply": ({"range", "max", "ramp"}, {"ao", "ai", "set", "read", "output", "unit", "decimals",
                                          "ramp_max", "tolerance", "resolution", "channel", "polarity",
                                          "current", "interlock"}),
    "setting": ({"min", "max"}, {"set", "send", "ask", "answer", "unit", "decimals"}),
}
# What a Pfeiffer pump drive can report: name -> (parameter, factor, unit, decimals)
PFEIFFER = {"speed": ("309", 1, "Hz", 0), "current": ("310", 0.01, "A", 2), "power": ("316", 1, "W", 0),
            "temperature": ("326", 1, "degC", 0)}
ENDINGS = {"lf": "LF", "cr": "CR", "crlf": "CR LF"}
DEVICE_KEYS = {"ending", "type", "address", "ioc", "ai", "ao", "di", "do", "counts", "verified"}
SERIAL = re.compile(r"^(/dev/[\w./-]+)@(\d+)$")       # /dev/ttyUSB0@9600
OUTPUTS = {"switch", "valve", "supply"}
DAC_STEPS = 32767            # WAGO 750 analog modules: counts at full signal (see 'counts')
CONDITION = re.compile(r"^\s*(\S+)\s*(<=|>=|==|<|>)\s*([-+0-9.eE]+)\s*$")


class LabError(Exception):
    """All problems found in mylab.yaml, one per line."""


@dataclass
class Condition:
    text: str
    pv: str            # PV name without the lab prefix
    test: str          # e.g. "<1e-5"
    ioc: str           # the IOC that serves it


@dataclass
class Channel:
    name: str
    group: str
    kind: str
    device: str
    opt: dict
    conditions: list = field(default_factory=list)

    @property
    def unit(self):
        default = {"supply": "V", "pressure": "mbar"}.get(self.kind, "")
        return self.opt.get("unit", default)

    @property
    def decimals(self):
        return self.opt.get("decimals", 1)


@dataclass
class Device:
    name: str
    type: str
    address: str
    ioc: str
    count: dict        # fitted ai/ao/di/do channels
    verified: bool
    counts: int = DAC_STEPS      # analog value at full signal
    ending: str = "lf"           # scpi: characters that end a line

    @property
    def serial(self):
        """(port, baud) for a serial address, else None."""
        m = SERIAL.match(self.address)
        return (m[1], int(m[2])) if m else None


@dataclass
class Lab:
    title: str
    prefix: str
    control_hosts: list
    devices: dict
    channels: dict
    beamline: list = field(default_factory=list)      # what the Overview page draws
    web: int = 0                                      # port of the read-only web page, 0 = none
    alerts: dict = field(default_factory=dict)
    procedures: dict = field(default_factory=dict)
    keep_days: int = 60                               # full detail of recorded values, then one-minute steps

    @property
    def iocs(self):
        """IOC names in file order."""
        return list(dict.fromkeys(d.ioc for d in self.devices.values()))

    @property
    def groups(self):
        out = {}
        for c in self.channels.values():
            out.setdefault(c.group, []).append(c)
        return out

    def of_ioc(self, ioc):
        return [c for c in self.channels.values() if self.devices[c.device].ioc == ioc]

    def has_current(self, channel):
        return channel.kind == "supply" and (self.devices[channel.device].type == "iseg" or "current" in channel.opt)

    def main_pv(self, channel):
        """The PV holding a channel's measured value or state, without prefix."""
        suffix = {"supply": ":VMon", "setting": ":RBV", "switch": ":RBV", "valve": ":RBV"}
        return channel.name + suffix.get(channel.kind, "")

    def logged_pvs(self):
        """PVs worth keeping history of, without prefix."""
        out = []
        for c in self.channels.values():
            out.append(self.main_pv(c))
            if c.kind == "supply":
                out += [c.name + ":VSet", c.name + ":OnOff", c.name + ":Status"]
                if self.has_current(c):
                    out.append(c.name + ":IMon")
            if c.kind in ("switch", "valve"):
                out += [c.name + ":OnOff", c.name + ":Status"]
        return out + [f"IOC:{i}:Stop" for i in self.iocs]


class _NoRepeats(yaml.SafeLoader):
    """Plain YAML silently keeps the last of two equal keys; here that is an error."""


def _mapping(loader, node, deep=False):
    seen = set()
    for key, _ in node.value:
        k = loader.construct_object(key, deep=True)
        if k in seen:
            raise LabError(f"'{k}' appears twice (line {key.start_mark.line + 1}).")
        seen.add(k)
    return yaml.SafeLoader.construct_mapping(loader, node, deep=True)


_NoRepeats.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, _mapping)
# YAML 1.1 reads 1e-5 as text; accept it as a number, as everyone expects.
_NoRepeats.add_implicit_resolver(
    "tag:yaml.org,2002:float", re.compile(r"^[-+]?[0-9]+(\.[0-9]*)?[eE][-+]?[0-9]+$"), list("-+0123456789"))


def load(path):
    try:
        with open(path, encoding="utf-8") as f:
            raw = yaml.load(f, Loader=_NoRepeats) or {}
    except yaml.YAMLError as e:
        raise LabError(f"{path} is not valid YAML: {e}") from None
    return parse(raw)


def parse(raw):
    bad = []
    for key in set(raw) - {"lab", "prefix", "control_hosts", "web", "devices", "groups", "beamline", "alerts", "procedures", "keep_days"}:
        bad.append(f"Unknown section '{key}'.")
    prefix = str(raw.get("prefix", "LAB:"))
    if not re.fullmatch(r"[A-Za-z0-9_\-:]+", prefix):
        bad.append(f"prefix '{prefix}' may use only letters, digits, _ - and :")
    devices = {n: _device(n, d or {}, bad) for n, d in (raw.get("devices") or {}).items()}
    channels = {}
    for group, items in (raw.get("groups") or {}).items():
        for name, opt in (items or {}).items():
            if name in channels:
                bad.append(f"{name}: used in two groups.")
            c = _channel(name, group, dict(opt or {}), devices, prefix, bad)
            if c:
                channels[name] = c
    lab = Lab(str(raw.get("lab", "Lab")), prefix, list(raw.get("control_hosts") or []), devices, channels,
              list(raw.get("beamline") or []), raw.get("web") or 0, raw.get("alerts") or {},
              raw.get("procedures") or {}, raw.get("keep_days", 60))
    if not channels:
        bad.append("No channels defined under 'groups'.")
    _check_terminals(lab, bad)
    _check_addresses(lab, bad)
    for c in channels.values():
        _interlock(c, lab, bad)
    _check_beamline(lab, bad)
    if not isinstance(lab.web, int) or lab.web and not 1024 <= lab.web <= 65535:
        bad.append("web must be a port number from 1024 to 65535.")
    if not isinstance(lab.keep_days, int) or isinstance(lab.keep_days, bool) or not 1 <= lab.keep_days <= 36500:
        bad.append("keep_days must be a whole number of days, 1 or more.")
    _check_alerts(lab, bad)
    from . import procedure
    procedure.check(lab, bad)
    if bad:
        raise LabError("\n".join(bad))
    return lab


def _device(name, d, bad):
    for key in set(d) - DEVICE_KEYS:
        bad.append(f"{name}: unknown key '{key}'.")
    if d.get("type") not in DEVICE_TYPES:
        bad.append(f"{name}: type must be one of {', '.join(DEVICE_TYPES)}.")
    address = str(d.get("address", ""))
    if not re.fullmatch(r"[\w.\-]+:\d+", address) and not SERIAL.match(address):
        bad.append(f"{name}: address must look like 192.168.50.11:502, or /dev/ttyUSB0@9600 for a serial port.")
    if SERIAL.match(address) and d.get("type") == "wago":
        bad.append(f"{name}: a WAGO Modbus-TCP coupler needs a network address.")
    if d.get("ending", "lf") not in ENDINGS or "ending" in d and d.get("type") != "scpi":
        bad.append(f"{name}: ending is only for scpi and must be lf, cr or crlf.")
    counts = d.get("counts", DAC_STEPS)
    if not isinstance(counts, int) or not 1000 <= counts <= 32767:
        bad.append(f"{name}: counts must be a whole number from 1000 to 32767.")
        counts = DAC_STEPS
    ioc = str(d.get("ioc", ""))
    if not re.fullmatch(r"[a-z][a-z0-9_]*", ioc):
        bad.append(f"{name}: ioc must be a short lower-case name, e.g. vacuum.")
    if not re.fullmatch(r"\w+", name):
        bad.append(f"{name}: device names may use only letters, digits and _.")
    count = {k: d.get(k, 0) for k in ("ai", "ao", "di", "do")}
    for k, n in count.items():
        if not isinstance(n, int) or not 0 <= n <= 120:
            bad.append(f"{name}: {k} must be a whole number from 0 to 120.")
            count[k] = 0
    return Device(name, d.get("type", ""), address, ioc, count, d.get("verified") is True, counts,
                  d.get("ending", "lf") if d.get("ending", "lf") in ENDINGS else "lf")


def _channel(name, group, opt, devices, prefix, bad):
    kind, device = opt.pop("kind", None), opt.pop("device", None)
    if kind not in KINDS:
        bad.append(f"{name}: kind must be one of {', '.join(KINDS)}.")
        return None
    if device not in devices:
        bad.append(f"{name}: device '{device}' is not listed under devices.")
        return None
    if not re.fullmatch(r"[A-Za-z0-9_\-+:]+", name):
        bad.append(f"{name}: names may use only letters, digits, _ - + and :")
    if len(prefix + name) > 45:       # EPICS record names stop at 60 characters
        bad.append(f"{name}: name is too long (prefix + name may be 45 characters).")
    needed, allowed = KINDS[kind]
    for key in sorted(needed - set(opt)):
        bad.append(f"{name}: '{key}' is missing.")
    for key in sorted(set(opt) - needed - allowed - {"desc", "sim"}):
        bad.append(f"{name}: a {kind} has no setting '{key}'.")
    numeric = {"range", "max", "min", "ramp", "ramp_max", "tolerance", "resolution", "from", "to", "scale", "offset",
               "low", "lolo", "high", "hihi", "warn", "travel", "decimals", "pulse"}
    for key in sorted(numeric & set(opt)):
        if isinstance(opt[key], bool) or not isinstance(opt[key], (int, float)):
            bad.append(f"{name}: '{key}' must be a number, not '{opt[key]}'.")
            return None
    if needed - set(opt):
        return None
    _check_kind(name, kind, devices[device], opt, bad)
    if devices[device].type == "pfeiffer" and opt.get("read") in PFEIFFER:
        opt.setdefault("unit", PFEIFFER[opt["read"]][2])
        opt.setdefault("decimals", PFEIFFER[opt["read"]][3])
    return Channel(name, group, kind, device, opt)


def _check_kind(name, kind, dev, opt, bad):
    def need(*keys):
        for k in keys:
            if k not in opt:
                bad.append(f"{name}: '{k}' is missing (needed for a {dev.type} {kind}).")

    if dev.type in DEVICE_TYPES and kind not in DEVICE_TYPES[dev.type]:
        bad.append(f"{name}: a {dev.type} device cannot provide a {kind}.")
        return
    if dev.type == "wago":
        if kind == "pressure":
            need("ai", "gauge")
            if opt.get("gauge") not in GAUGES:
                bad.append(f"{name}: gauge must be one of {', '.join(GAUGES)}.")
        elif kind == "analog":
            need("ai")
            if ("from" in opt) != ("to" in opt) or ("from" in opt) == ("scale" in opt):
                bad.append(f"{name}: give either from+to (value at 0 % and 100 %) or scale.")
        elif kind == "supply":
            need("ao")                      # without ai, VMon repeats the output register
        elif kind == "switch":
            need("do")
    elif dev.type == "scpi":
        own = "ask" in opt or "send" in opt or "answer" in opt      # full texts instead of NAME value / NAME?
        need(*{"analog": ["ask"] if own else ["read"], "supply": ["set", "read"], "switch": ["set"],
               "setting": ["send", "ask"] if own else ["set"]}[kind])
        for k in ("send", "ask", "answer"):
            if k in opt and (not isinstance(opt[k], str) or re.search(r'["\\\\]|[^ -~]', opt[k])
                             or opt[k].count("{}") != (k != "ask") or re.search(r"[{}]", opt[k].replace("{}", ""))):
                bad.append(f"{name}: '{k}' must be plain text " + ("without { }." if k == "ask" else "with {} once, where the number goes."))
        for k in ("set", "read", "output", "current"):
            # These characters would break out of the generated EPICS link.
            if k in opt and not re.fullmatch(r"[\w:.*? ]+", str(opt[k])):
                bad.append(f"{name}: '{k}' may use only letters, digits, spaces and : . * ?")
    elif dev.type in ("iseg", "tpg"):
        need("channel")
        first, last = (0, 47) if dev.type == "iseg" else (1, 2)
        n = opt.get("channel", first)
        if not isinstance(n, int) or isinstance(n, bool) or not first <= n <= last:
            bad.append(f"{name}: channel must be from {first} to {last} for a {dev.type}.")
    elif dev.type == "pfeiffer":
        need("channel", *["read"] * (kind == "analog"))
        n = opt.get("channel", 1)
        if not isinstance(n, int) or isinstance(n, bool) or not 1 <= n <= 255:
            bad.append(f"{name}: channel is the RS-485 address of the pump, 1 to 255.")
        if kind == "analog" and opt.get("read") not in PFEIFFER:
            bad.append(f"{name}: read must be one of {', '.join(PFEIFFER)}.")
    if opt.get("polarity", "positive") not in ("positive", "negative"):
        bad.append(f"{name}: polarity must be positive or negative.")
    if "current" in opt and dev.type != "scpi":
        bad.append(f"{name}: 'current' is only for scpi supplies (iseg reads it by itself).")
    labels = opt.get("labels")
    if labels is not None and not (isinstance(labels, list) and len(labels) == 2
                                   and all(isinstance(x, str) and 0 < len(x) < 26 for x in labels)):
        bad.append(f'{name}: labels must be two short texts for 0 and 1, e.g. ["Open", "Closed"].')
    if opt.get("on_stop", "off") not in ("off", False, "keep"):     # YAML reads a bare off as False
        bad.append(f"{name}: on_stop must be off or keep.")
    if kind == "supply":
        if not 0 < opt["max"] <= opt["range"]:
            bad.append(f"{name}: max must be above 0 and not above range ({opt['range']}).")
        if opt["ramp"] <= 0:
            bad.append(f"{name}: ramp must be above 0.")
        if opt.get("ramp_max", opt["ramp"]) < opt["ramp"]:
            bad.append(f"{name}: ramp_max is below ramp.")
    if not 0 <= opt.get("pulse", 0) <= 86400:
        bad.append(f"{name}: pulse must be from 0 to 86400 seconds.")
    if kind == "setting" and not opt["min"] < opt["max"]:
        bad.append(f"{name}: min must be below max.")
    if kind == "valve" and ("opened" in opt) != ("closed" in opt):
        bad.append(f"{name}: give both end switches (opened and closed) or neither.")


def _check_terminals(lab, bad):
    """Each terminal exists and is used once."""
    used = {}
    for c in lab.channels.values():
        d = lab.devices[c.device]
        if d.type in ("vacom", "iseg", "tpg"):
            key = (d.name, "channel", c.opt.get("channel", 0))
            if key in used:
                bad.append(f"{c.name}: this channel of {d.name} already serves {used[key]}.")
            used[key] = c.name
        if d.type != "wago":
            continue
        for key, io in (("ai", "ai"), ("ao", "ao"), ("di", "di"), ("do", "do"),
                        ("opened", "di"), ("closed", "di")):
            if key not in c.opt:
                continue
            n = c.opt[key]
            if not isinstance(n, int) or isinstance(n, bool) or not 0 <= n < d.count[io]:
                bad.append(f"{c.name}: {key} {n} does not exist; {d.name} has {d.count[io]} {io} channels, counted from 0.")
            elif (d.name, io, n) in used:
                bad.append(f"{c.name}: {d.name} {io} {n} is already used by {used[(d.name, io, n)]}.")
            else:
                used[(d.name, io, n)] = c.name


def _check_alerts(lab, bad):
    a = lab.alerts
    if not isinstance(a, dict) or set(a) - {"after", "repeat", "webhook", "format", "email", "in_simulation"}:
        bad.append("alerts: allowed are after, repeat, webhook, format, email and in_simulation.")
        lab.alerts = {}
        return
    for k in ("after", "repeat"):
        if k in a and (isinstance(a[k], bool) or not isinstance(a[k], (int, float)) or a[k] < 0):
            bad.append(f"alerts: {k} must be a number.")
    if "webhook" in a and not re.fullmatch(r"\$\w+|https?://\S+", str(a["webhook"])):
        bad.append("alerts: webhook must be a web address or $NAME (value in secrets.env).")
    if a.get("format", "text") not in ("text", "slack"):
        bad.append("alerts: format must be text or slack.")
    m = a.get("email")
    if m is not None and not (isinstance(m, dict) and {"to", "from", "server"} <= set(m) <= {"to", "from", "server", "user", "password"}
                              and isinstance(m["to"], list)):
        bad.append("alerts: email needs to: [...], from: and server: (and user:, password: $NAME if the server asks).")
    elif m and "password" in m and not re.fullmatch(r"\$\w+", str(m["password"])):
        bad.append("alerts: never write a password into this file. Use password: $NAME and put NAME=... into secrets.env.")


def _check_addresses(lab, bad):
    seen = {}
    for d in lab.devices.values():
        if d.address in seen:
            bad.append(f"{d.name}: same address as {seen[d.address]}. One box = one entry.")
        seen[d.address] = d.name


# Parts the Overview page can draw: what each may contain -> allowed channel kinds.
PARTS = {
    "chamber": {"pressure": {"pressure"}, "pump": {"switch"}, "inside": {"supply", "setting", "switch"}},
    "source": {"pressure": {"pressure"}, "pump": {"switch"}, "inside": {"supply", "setting", "switch"}},
    "valve": {"channel": {"valve"}},
    "lens": {"channel": {"supply"}},
    "detector": {"channel": {"supply"}, "signal": {"analog"}},
}


def _check_beamline(lab, bad):
    for part in lab.beamline:
        shape = part.get("draw") if isinstance(part, dict) else None
        if shape not in PARTS:
            bad.append(f"beamline: each line needs draw: one of {', '.join(PARTS)}.")
            continue
        for key, value in part.items():
            if key in ("draw", "name"):
                continue
            if key not in PARTS[shape]:
                bad.append(f"beamline: a {shape} has no '{key}'.")
                continue
            for name in value if isinstance(value, list) else [value]:
                if name not in lab.channels:
                    bad.append(f"beamline: '{name}' is not a channel in this file.")
                elif lab.channels[name].kind not in PARTS[shape][key]:
                    bad.append(f"beamline: {name} is a {lab.channels[name].kind} and cannot be a {key}.")


def _interlock(c, lab, bad):
    lines = c.opt.get("interlock", [])
    if not isinstance(lines, list):
        bad.append(f"{c.name}: interlock must be a list in [ ].")
        return
    if len(lines) > 5:
        bad.append(f"{c.name}: at most 5 interlock lines.")
        return
    for line in lines:
        m = CONDITION.match(str(line))
        if not m:
            bad.append(f"{c.name}: cannot read interlock '{line}'. Write it like: Pressure:Trap < 1e-5")
            continue
        other, op, number = m.groups()
        try:
            float(number)
        except ValueError:
            bad.append(f"{c.name}: '{number}' in interlock '{line}' is not a number.")
            continue
        # The check that matters most: an interlock on a name that does not exist
        # would otherwise be a link to nothing.
        if other not in lab.channels:
            bad.append(f"{c.name}: interlock uses '{other}', which is not a channel in this file.")
            continue
        if other == c.name:
            bad.append(f"{c.name}: an interlock cannot depend on itself.")
            continue
        c.conditions.append(Condition(str(line), lab.main_pv(lab.channels[other]),
                                      op.replace("==", "=") + number,
                                      lab.devices[lab.channels[other].device].ioc))
