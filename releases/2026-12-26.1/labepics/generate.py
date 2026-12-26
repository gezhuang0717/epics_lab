"""Write the EPICS files for one IOC each: database, start-up script, access rules.

Output goes to build/<sim|hardware>/<ioc>/. Nothing there is meant to be edited.
"""
import csv
import os
from pathlib import Path

from .model import ENDINGS, GAUGES, PFEIFFER

ROOT = Path(__file__).resolve().parent.parent
BUILD = Path(os.environ.get("LAB_BUILD", ROOT / "build"))       # the tests use their own folders
DATA = Path(os.environ.get("LAB_DATA", ROOT / "data"))
DB = ROOT / "ioc" / "labIocApp" / "Db"


def _text(value, limit=40):
    """Text that is safe inside a database field."""
    return "".join(c for c in str(value) if c not in '"\\$')[:limit]


class Plan:
    """Where everything runs: simulated on this PC, or the real addresses."""

    def __init__(self, lab, hardware, base_port=5100):
        self.lab, self.hardware = lab, hardware
        self.mode = "hardware" if hardware else "sim"
        self.dir = BUILD / self.mode
        self.ioc_port = {i: base_port + 2 * n for n, i in enumerate(lab.iocs)}
        self.sim_port = {d: base_port + 50 + n for n, d in enumerate(lab.devices)}
        self.sim_control = base_port + 49
        # A second system on the same PC (the tests) must not take the first one's web port.
        self.web_port = lab.web + base_port - 5100 if lab.web else 0

    def address(self, device):
        return device.address if self.hardware else f"127.0.0.1:{self.sim_port[device.name]}"

    def serial(self, device):
        """(port, baud) when a real serial port is used; the simulator always uses the network."""
        return device.serial if self.hardware else None

    def client_env(self):
        """Channel Access settings for clients and IOCs.

        A simulation talks only to this PC on its own ports, so it can neither see
        nor disturb a real EPICS network the PC may be connected to.
        """
        if self.hardware:
            return {}
        return {"EPICS_CA_AUTO_ADDR_LIST": "NO",
                "EPICS_CA_ADDR_LIST": " ".join(f"127.0.0.1:{p}" for p in self.ioc_port.values())}

    def server_env(self, ioc):
        if self.hardware:
            return {}
        return {"EPICS_CAS_INTF_ADDR_LIST": "127.0.0.1", "EPICS_CAS_AUTO_BEACON_ADDR_LIST": "NO",
                "EPICS_CAS_BEACON_ADDR_LIST": "127.0.0.1", "EPICS_CAS_SERVER_PORT": str(self.ioc_port[ioc])}


def _alarms(opt):
    out = {}
    for key, field, severity in (("hihi", "HIHI", "MAJOR"), ("high", "HIGH", "MINOR"),
                                 ("low", "LOW", "MINOR"), ("lolo", "LOLO", "MAJOR")):
        if key in opt:
            out[field] = opt[key]
            out[{"HIHI": "HHSV", "HIGH": "HSV", "LOW": "LSV", "LOLO": "LLSV"}[field]] = severity
    return out


def _records(c, lab, info):
    """(template, macros) for every template instance one channel needs."""
    d, o, n = lab.devices[c.device], c.opt, lab.prefix + c.name
    wago = d.type == "wago"
    base = {"N": n, "DESC": _text(o.get("desc", c.name)), "UNIT": _text(c.unit, 15), "PREC": c.decimals}
    scan = ".2 second" if wago else ".5 second"
    warn = {"WARN": o["warn"], "WSEV": "MINOR"} if "warn" in o else {}

    if c.kind == "pressure" and wago:
        curve, unit, lo, hi = GAUGES[o["gauge"]]
        yield "pressure", {**base, **warn, "UNIT": unit, "DTYP": "asynInt32", "SCAN": scan,
                           "INP": f"@asyn({d.name}_AI {o['ai']})MODBUS_DATA",
                           "SLO": 10 / d.counts, "CURVE": curve, "VMIN": lo, "VMAX": hi}
    elif c.kind == "pressure" and d.type == "tpg":
        yield "tpg", {**base, **warn, "PORT": d.name, "CH": o["channel"]}
    elif c.kind == "pressure":
        yield "vacom", {**base, **warn, "PORT": d.name, "PMIN": 5e-11}
    elif c.kind == "analog":
        m = {**base, **_alarms(o), "SCAN": scan}
        if wago:
            slope = o["scale"] if "scale" in o else (o["to"] - o["from"]) / d.counts
            m.update(DTYP="asynInt32", INP=f"@asyn({d.name}_AI {o['ai']})MODBUS_DATA",
                     SLO=slope, OFF=o.get("offset", 0) + o.get("from", 0))
            if "from" in o:
                m.update(LO=min(o["from"], o["to"]), HI=max(o["from"], o["to"]))
        elif d.type == "pfeiffer":
            number, factor, unit, digits = PFEIFFER[o["read"]]
            m.update(DTYP="stream", INP=f"@pfeiffer.proto get({o['channel']:03d},{number}) {d.name}", SCAN="1 second",
                     SLO=factor, UNIT=o.get("unit", unit), PREC=o.get("decimals", digits))
        else:
            ask = f"own.proto {_own(c)}_get" if "ask" in o else f"{_proto(d)} get({o['read']})"
            m.update(DTYP="stream", INP=f"@{ask} {d.name}", SLO=o.get("scale", 1), OFF=o.get("offset", 0))
        yield "analog", m
    elif c.kind == "digital":
        off, on = o.get("labels", ["Off", "On"])
        m = {"N": n, "DESC": base["DESC"], "DTYP": "asynUInt32Digital", "SCAN": scan,
             "INP": f"@asynMask({d.name}_DI {o['di']} 0x1)MODBUS_DATA", "ZNAM": _text(off), "ONAM": _text(on)}
        if "alarm_when" in o:
            m["OSV" if o["alarm_when"] else "ZSV"] = "MAJOR"
        yield "digital", m
    elif c.kind == "setting":
        yield "setting", {**base, "MIN": o["min"], "MAX": o["max"], "TOL": 0.6 * 10.0 ** -c.decimals,
                          "OUT": f"@own.proto {_own(c)}_set {d.name}" if "send" in o else
                                 f"@{_proto(d)} set({o['set']},{c.decimals}) {d.name}",
                          "INP": f"@own.proto {_own(c)}_get {d.name}" if "send" in o else
                                 f"@{_proto(d)} get({o['set']}?) {d.name}", "ISCAN": scan}
    elif c.kind in ("switch", "valve"):
        off, on = o.get("labels", ["Closed", "Open"] if c.kind == "valve" else ["Off", "On"])
        m = {"N": n, "DESC": base["DESC"], "ZNAM": _text(off), "ONAM": _text(on), "ISCAN": scan,
             "UP": info + ":Uptime", "HIGH": o.get("pulse", 0), **_bit(d, o.get("do"), o.get("set"), o.get("channel"))}
        yield "switch", m
        if "opened" in o:
            for word, key in (("Opened", "opened"), ("Closed", "closed")):
                yield "digital", {"N": f"{n}:{word}", "DESC": f"End switch: {key}", "SCAN": scan,
                                  "DTYP": "asynUInt32Digital", "ZNAM": "No", "ONAM": "Yes",
                                  "INP": f"@asynMask({d.name}_DI {o[key]} 0x1)MODBUS_DATA"}
            yield "valve_status", {"N": n, "OPENED": n + ":Opened", "CLOSED": n + ":Closed",
                                   "TRAVEL": o.get("travel", 5)}
        else:
            yield "switch_status", {"N": n, "ZNAM": _text(off), "ONAM": _text(on)}
    elif c.kind == "supply":
        step = o["range"] / d.counts if wago else 10.0 ** -c.decimals
        m = {**base, "MAX": o["max"], "RAMP": o["ramp"], "RAMPMAX": o.get("ramp_max", 5 * o["ramp"]),
             "LSB": o.get("resolution", step), "THR": o["range"] * 0.001, "TOL": o.get("tolerance", 0.02 * o["range"]),
             "ISCAN": scan, "UP": info + ":Uptime", "EFF": n + ":Out:RBV"}
        if wago:
            m.update(ODTYP="asynInt32", OUT=f"@asyn({d.name}_AO {o['ao']})MODBUS_DATA", OSLO=step,
                     IDTYP="asynInt32", RBVINP=f"@asyn({d.name}_AO_RB {o['ao']})MODBUS_DATA", ISLO=step,
                     MDTYP="asynInt32", MONINP=f"@asyn({d.name}_AI {o['ai']})MODBUS_DATA" if "ai" in o else f"@asyn({d.name}_AO_RB {o['ao']})MODBUS_DATA", MSLO=step, MOFF=0)
        else:
            # PVs always show the magnitude; a negative supply gets the minus sign here.
            sign = -1 if o.get("polarity") == "negative" else 1
            if d.type == "iseg":
                ch, f = o["channel"], "@iseg.proto "
                out, back, mon = f"{f}set({ch},{c.decimals})", f"{f}get_set({ch})", f"{f}get_mon({ch})"
            else:
                out = f"@{_proto(d)} set({o['set']},{c.decimals})"
                back, mon = f"@{_proto(d)} get({o['set']}?)", f"@{_proto(d)} get({o['read']})"
            m.update(ODTYP="stream", OUT=f"{out} {d.name}", OSLO=sign, IDTYP="stream",
                     RBVINP=f"{back} {d.name}", ISLO=sign, MDTYP="stream", MONINP=f"{mon} {d.name}", MSLO=sign, MOFF=0)
        if d.type == "iseg":
            m.update(EFF=n + ":Eff", AFTER=n + ":Output:Step")
            yield "iseg_status", {"N": n, "CH": o["channel"], "PORT": d.name}
            yield "supply_output", {"N": n, "ISCAN": scan, "ODTYP": "stream",
                                    "OUT": f"@iseg.proto switch({o['channel']}) {d.name}",
                                    "IDTYP": "Soft Channel", "INP": f"{n}:IsOn NPP MS"}
            yield "current", {"N": n, "UNIT": "uA", "SLO": sign * 1e6, "INP": f"@iseg.proto get_cur({o['channel']}) {d.name}"}
        elif "current" in o:
            yield "current", {"N": n, "UNIT": "A", "SLO": 1, "INP": f"@{_proto(d)} get({o['current']}) {d.name}"}
        if "output" in o:
            m.update(EFF=n + ":Eff", AFTER=n + ":Output:Step")
            yield "supply_output", {"N": n, "ISCAN": scan, **_bit(d, None, o["output"])}
        yield "supply", m


def _proto(d):
    """Protocol file for a scpi box: one per line ending."""
    return "scpi.proto" if d.ending == "lf" else f"scpi_{d.ending}.proto"


def _own(c):
    """Protocol name for a channel with its own ask/send/answer texts."""
    return "p_" + "".join(x if x.isalnum() else f"_{ord(x):x}_" for x in c.name)


def _own_protocols(lab, ioc):
    """own.proto: the texts of all channels that use ask, send and answer."""
    out = ["# Generated from mylab.yaml - do not edit.", "ReplyTimeout = 1000; ReadTimeout = 200; LockTimeout = 5000;", "ExtraInput = Ignore;"]
    for c in lab.of_ioc(ioc):
        if "ask" not in c.opt:
            continue
        end = f"Terminator = {ENDINGS[lab.devices[c.device].ending]};"
        text = lambda s, number: '"' + s.replace("%", "%%").replace("{}", number) + '"'
        out.append(f'{_own(c)}_get {{ {end} out {text(c.opt["ask"], "")}; in {text(c.opt.get("answer", "{}"), "%f")}; }}')
        if "send" in c.opt:
            out.append(f'{_own(c)}_set {{ {end} out {text(c.opt["send"], f"%.{c.decimals}f")}; }}')
    return "\n".join(out) + "\n"


def _bit(d, do, command, channel=None):
    """Links for one on/off output and its read-back."""
    if d.type == "wago":
        return {"ODTYP": "asynUInt32Digital", "OUT": f"@asynMask({d.name}_DO {do} 0x1)MODBUS_DATA",
                "IDTYP": "asynUInt32Digital", "INP": f"@asynMask({d.name}_DO_RB {do} 0x1)MODBUS_DATA"}
    if d.type == "pfeiffer":                              # parameter 010 = pumping station
        return {"ODTYP": "stream", "OUT": f"@pfeiffer.proto set_bit({channel:03d},010) {d.name}",
                "IDTYP": "stream", "INP": f"@pfeiffer.proto get_bit({channel:03d},010) {d.name}"}
    return {"ODTYP": "stream", "OUT": f"@{_proto(d)} set_bit({command}) {d.name}",
            "IDTYP": "stream", "INP": f"@{_proto(d)} get_bit({command}?) {d.name}"}


def _interlock(c, lab, info):
    n = lab.prefix + c.name
    macros = {"N": n, "STOP": "0" if c.opt.get("on_stop") == "keep" else info + ":Stop CP NMS"}
    here = lab.devices[c.device].ioc
    for i, cond in enumerate(c.conditions):
        m = {"N": n, "I": i + 1, "PV": lab.prefix + cond.pv, "TEST": cond.test, "TEXT": _text(cond.text)}
        if cond.ioc != here:
            m["SILENT"] = f"{info}:Watch:{cond.ioc}"
        yield "condition", m
        macros[f"C{i}"] = f"{n}:Ilk{i + 1}"
        macros[f"S{i}"] = f"{n}:Ilk{i + 1}.SEVR"
    yield "permit", macros


def _substitutions(items):
    """Rows as an EPICS .substitutions file. Values are formatted once, here."""
    out = ["# Generated from mylab.yaml - do not edit."]
    for template, macros in items:
        row = ", ".join(f'{k}="{v:.12g}"' if isinstance(v, float) else f'{k}="{v}"' for k, v in macros.items())
        out.append(f'file "{template}.template" {{ {{ {row} }} }}')
    return "\n".join(out) + "\n"


def _start_script(lab, plan, ioc, folder, saved):
    q = lambda p: str(p).replace("\\", "/")
    s = ["# Generated from mylab.yaml - do not edit.",
         'on error break',
         f'epicsEnvSet("EPICS_DB_INCLUDE_PATH", "{q(DB)}")',
         f'epicsEnvSet("STREAM_PROTOCOL_PATH", "{q(DB)}:{q(folder)}")',
         f'epicsEnvSet("IOCSH_PS1", "{ioc}> ")']
    s += [f'epicsEnvSet("{k}", "{v}")' for k, v in {**plan.client_env(), **plan.server_env(ioc)}.items()]
    s += [f'dbLoadDatabase("{q(ROOT / "ioc/dbd/labIoc.dbd")}")',
          'labIoc_registerRecordDeviceDriver(pdbbase)', ""]
    for d in lab.devices.values():
        if d.ioc != ioc:
            continue
        s.append(f"# {d.name}: {d.type}")
        # Last argument 1 = no line-end handling: Modbus and VACOM frames are binary,
        # and StreamDevice adds the terminator for SCPI itself.
        serial = plan.serial(d)
        if serial:
            s.append(f'drvAsynSerialPortConfigure("{d.name}", "{serial[0]}", 0, 0, 1)')
            s += [f'asynSetOption("{d.name}", 0, "{k}", "{v}")' for k, v in
                  (("baud", serial[1]), ("bits", 8), ("parity", "none"), ("stop", 1), ("clocal", "Y"), ("crtscts", "N"))]
        else:
            s.append(f'drvAsynIPPortConfigure("{d.name}", "{plan.address(d)}", 0, 0, 1)')
        if d.type == "wago":
            s.append(f'modbusInterposeConfig("{d.name}", 0, 1000, 0)')
            # drvModbusAsynConfigure(port, tcp port, slave, function, start, length, type, poll ms, PLC)
            # Outputs are read back at 512 (0x200), the WAGO 750 output image.
            for io, rows in {
                "ai": [("AI", 4, 0, "INT16", 100)],
                "ao": [("AO", 6, 0, "INT16", 1), ("AO_RB", 4, 512, "INT16", 100)],
                "di": [("DI", 2, 0, "UINT16", 100)],
                "do": [("DO", 5, 0, "UINT16", 1), ("DO_RB", 1, 512, "UINT16", 100)],
            }.items():
                if d.count[io]:
                    s += [f'drvModbusAsynConfigure("{d.name}_{port}", "{d.name}", 0, {fn}, {start}, '
                          f'{d.count[io]}, "{kind}", {poll}, "Wago")' for port, fn, start, kind, poll in rows]
        s.append("")
    s += [f'asSetFilename("{q(folder / "access.acf")}")',
          f'dbLoadTemplate("{q(folder / "ioc.substitutions")}")',
          ""]
    if saved:
        s += ["# Remember VSet and Ramp over a restart. Outputs themselves are never restored.",
              f'set_requestfile_path("{q(folder)}")', f'set_savefile_path("{q(folder / "autosave")}")',
              "save_restoreSet_DatedBackupFiles(0)", 'set_pass0_restoreFile("settings.sav")', ""]
    s += ["iocInit()", ""]
    if saved:
        s.append('create_monitor_set("settings.req", 5)')
    s += [f'dbl > "{q(folder / "pvs.txt")}"', ""]
    return "\n".join(s)


def _access(lab):
    """Everyone may read. Only control_hosts may write, and nobody writes internals."""
    if not lab.control_hosts:
        return ("# Generated. No control_hosts given: every PC on the network may write.\n"
                "ASG(DEFAULT) { RULE(1, READ) RULE(1, WRITE, TRAPWRITE) }\n"
                "ASG(INTERNAL) { RULE(1, READ) }\n")
    hosts = ", ".join(f'"{h}"' for h in lab.control_hosts)
    return (f"# Generated from control_hosts.\nHAG(control) {{ {hosts} }}\n"
            "ASG(DEFAULT) { RULE(1, READ) RULE(1, WRITE, TRAPWRITE) { HAG(control) } }\n"
            "ASG(INTERNAL) { RULE(1, READ) }\n")


def write(lab, plan):
    """Generate every IOC. Returns the folder."""
    for ioc in lab.iocs:
        folder = plan.dir / ioc
        (folder / "autosave").mkdir(parents=True, exist_ok=True)
        info = f"{lab.prefix}IOC:{ioc}"
        items, saved = [("iocinfo", {"I": info})], []
        others = {x.ioc for c in lab.of_ioc(ioc) for x in c.conditions} - {ioc}
        items += [("watch", {"W": f"{info}:Watch:{o}", "OTHER": f"{lab.prefix}IOC:{o}"}) for o in sorted(others)]
        for c in lab.of_ioc(ioc):
            items += _records(c, lab, info)
            if c.kind in ("supply", "switch", "valve"):
                items += _interlock(c, lab, info)
            if c.kind == "supply":
                saved += [f"{lab.prefix}{c.name}:VSet", f"{lab.prefix}{c.name}:Ramp"]
        script = _start_script(lab, plan, ioc, folder, saved)
        if lab.control_hosts:
            # Compare real IP addresses, not the PC name a client claims to have.
            script = script.replace("asSetFilename", 'var("asCheckClientIP", 1)\nasSetFilename', 1)
        _put(folder / "own.proto", _own_protocols(lab, ioc))
        for ending in {d.ending for d in lab.devices.values() if d.ioc == ioc} - {"lf"}:
            text = (DB / "scpi.proto").read_text(encoding="utf-8")
            _put(folder / f"scpi_{ending}.proto", text.replace("= LF;", f"= {ENDINGS[ending]};"))
        _put(folder / "ioc.substitutions", _substitutions(items))
        _put(folder / "st.cmd", script)
        _put(folder / "access.acf", _access(lab))
        _put(folder / "settings.req", "\n".join(saved) + "\n")
    with open(plan.dir / "channels.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["pv", "group", "kind", "ioc", "device", "terminal or command", "interlock"])
        for c in lab.channels.values():
            where = " ".join(f"{k}={c.opt[k]}" for k in
                             ("ai", "ao", "di", "do", "opened", "closed", "channel", "set", "send", "read", "ask", "output") if k in c.opt)
            w.writerow([lab.prefix + c.name, c.group, c.kind, lab.devices[c.device].ioc, c.device, where,
                        " AND ".join(x.text for x in c.conditions)])
    return plan.dir


def _put(path, text):
    """Replace a file in one step, so an IOC never reads half of one."""
    tmp = path.with_suffix(path.suffix + ".new")
    tmp.write_text(text, encoding="utf-8")
    os.replace(tmp, path)
