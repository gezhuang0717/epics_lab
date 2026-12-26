"""Turn older EPICS files (WAGO + .substitutions + st.cmd, as used at IGISOL) into a draft mylab.yaml.

    ./lab import OLD_FOLDER --out igisol.yaml

The old files are only read. Rows are recognised by their column names, not by template
name, because the shared templates are often missing from a copy. Whatever cannot be
translated with certainty is NOT guessed: it goes into a report next to the draft, and
every box stays "verified: no", so the draft can run in the simulator but not on hardware.
"""
import re
from pathlib import Path

from . import model

WORDS = {
    "en": {"title": "Import report", "boxes": "Boxes", "box": "Box", "address": "Address", "channels": "Channels",
           "made": "{n} channels were translated from {f} files.",
           "todo": "Not translated: please decide by hand", "none": "Nothing.",
           "ilk": "Outputs WITHOUT any interlock in the draft",
           "ilk_text": "The old interlock of these outputs was missing, stood in a separate file, or could not be read with certainty. "
                       "Add `interlock:` lines before you use real hardware.",
           "check": "Always check", "where": "Where", "what": "What", "why": "Why",
           "checks": ["`ramp` did not exist in the old files. The draft uses 5 % of the range per second.",
                      "Counts of fitted modules come from the old start scripts, or from the highest channel used.",
                      "Pressures listed as volts need the right gauge type (`kind: pressure`, `gauge:`).",
                      "Minor alarms and averaging of the old records are not taken over.",
                      "The draft uses the prefix `LAB:`, so it cannot be confused with the running system."]},
    "zh": {"title": "导入报告", "boxes": "设备", "box": "设备", "address": "地址", "channels": "通道数",
           "made": "从 {f} 个文件转换了 {n} 个通道。",
           "todo": "未转换：请人工决定", "none": "无。",
           "ilk": "草稿中没有任何联锁的输出",
           "ilk_text": "这些输出原来的联锁不存在、写在其他文件中，或无法可靠读取。连接真实硬件前，请补上 `interlock:`。",
           "check": "务必检查", "where": "位置", "what": "内容", "why": "原因",
           "checks": ["旧文件中没有 `ramp`（升压速度）。草稿使用每秒量程的 5 %。",
                      "模块通道数取自旧启动脚本，或取自用到的最大通道号。",
                      "以伏特列出的真空信号需要填写正确的真空规型号（`kind: pressure`，`gauge:`）。",
                      "旧记录中的次要报警和平均设置没有转换。",
                      "草稿使用前缀 `LAB:`，不会与正在运行的系统混淆。"]},
}
REASONS = {
    "no monitor": ("translated, but nothing measures the real voltage: VMon only repeats the set output", "已转换，但没有真实电压监测：VMon 只是重复输出设定值"),
    "short": ("name shortened from {x}", "名称由 {x} 缩短而来"),
    "asymmetric": ("different ranges for setting and reading", "设定与回读的量程不同"),
    "twice": ("terminal already used by {x}", "端子已被 {x} 使用"),
    "name": ("name already used", "名称已被使用"),
    "address": ("reads Modbus address {x}, outside the normal inputs", "读取 Modbus 地址 {x}，不在普通输入范围内"),
    "calc": ("calculated value; its formula must be entered by hand", "计算值，公式需人工填写"),
    "template": ("template '{x}' has no counterpart", "模板“{x}”没有对应类型"),
    "database": ("separate database with its own logic, not read", "独立数据库，含自己的逻辑，未读取"),
    "raw": ("raw counts or unusual scaling", "原始计数或特殊换算"),
    "interlock": ("old interlock missing on: {x}", "以下输出缺少该旧联锁：{x}"),
    "port": ("no address found for port {x}", "找不到端口 {x} 的地址"),
}


def _strip(text):
    return re.sub(r"(?m)#.*$", "", text)


def _cells(text):
    return [a if quoted else b for quoted, a, b in
            ((m[0].startswith('"'), m[1], m[2]) for m in re.finditer(r'"([^"]*)"|([^\s,{}"]+)', text))]


def rows(text):
    """(template, {column: value}) for every row of a .substitutions file."""
    for m in re.finditer(r'file\s+"?([^"\s{]+)"?\s*\{\s*pattern\s*\{([^{}]*)\}((?:[^{}]*\{[^{}]*\})*)', _strip(text)):
        columns = _cells(m[2])
        for row in re.findall(r"\{([^{}]*)\}", m[3]):
            yield m[1].split("/")[-1], dict(zip(columns, _cells(row)))


class Import:
    def __init__(self):
        self.tcp, self.port, self.start_len = {}, {}, {}      # asyn port -> host; modbus port -> (asyn port, function, start)
        self.devices, self.groups, self.todo, self.bare = {}, {}, [], []
        self.used, self.names, self.files, self.limits, self.wanted = {}, {}, 0, {}, {}
        self.partly = []

    # --------------------------------------------------------------- reading --
    def scripts(self, folders):
        for f in sorted(p for d in folders for p in d.glob("*.cmd")):
            text = _strip(f.read_text(errors="replace"))
            for m in re.finditer(r'drvAsynIPPortConfigure\(\s*"([^"]+)"\s*,\s*"([^"]+)"', text):
                self.tcp.setdefault(m[1].lower(), m[2])
            for m in re.finditer(r'drvModbusAsynConfigure\(\s*"([^"]+)"\s*,\s*"([^"]+)"\s*,\s*\d+\s*,\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)', text):
                fn, start, length = int(m[3]), int(m[4]), int(m[5])
                old = self.port.get(m[1])
                if old is None or start + length > old[2] + old[3]:
                    self.port[m[1]] = (m[2], fn, start, length)

    def note(self, where, what, why, x=""):
        entry = (where, what, why, x)
        if entry not in self.todo:
            self.todo.append(entry)

    def terminal(self, port, offset, io, ioc):
        """(device, channel number) for one old Modbus port, or raises KeyError(reason)."""
        if port in self.port:
            tcp, _, start, length = self.port[port]
        else:                                                 # start script missing: use the port's own name
            tcp, start, length = re.sub(r"_(AI|AO|DI|DO)$", "", port), 0, 0
        n = start + int(offset)
        if n >= 120:
            raise KeyError("address", str(n))
        address = self.tcp.get(tcp.lower())
        name = re.sub(r"\W", "_", tcp)
        if address:                                           # two port names for one box are one box
            name = next((k for k, d in self.devices.items() if d["address"] == address), name)
        d = self.devices.setdefault(name, {"address": address or f"address-missing-{name.lower()}:502", "ioc": ioc,
                                           "ai": 0, "ao": 0, "di": 0, "do": 0})
        if not address:
            self.note(name, port, "port", tcp)
        d[io] = max(d[io], n + 1, min(start + length, 120))
        return name, n

    def add(self, group, where, name, kind, device, options, uses):
        for io, n in uses:
            if (device, io, n) in self.used:
                self.note(where, name, "twice", self.used[device, io, n])
                return
        if len(name) > 41:                                    # with "LAB:" 45 characters is the limit
            full, name = name, name.replace("PressureGauge", "Gauge")[:41]
            self.note(where, name, "short", full)
            self.wanted[name] = self.wanted.pop(full, [])
        if name in self.names:
            self.note(where, name, "name")
            return
        for io, n in uses:
            self.used[device, io, n] = name
        self.names[name] = kind
        self.groups.setdefault(group, {})[name] = {"kind": kind, "device": device, **options}

    # ----------------------------------------------------------- translating --
    def folder(self, folder):
        ioc = re.sub(r"\W", "_", re.sub(r"^wago_", "", folder.name.lower()))
        ioc = ioc if ioc[0].isalpha() else "s" + ioc
        loaded = {x for c in folder.glob("*.cmd") for x in
                  re.findall(r'dbLoadTemplate\s*\(?\s*"([^"]+)"', _strip(c.read_text(errors="replace")))}
        for f in sorted(folder.glob("*.substitutions")):
            if loaded and f.name not in loaded:
                continue                                      # an old copy that no script loads
            self.files += 1
            where = f"{folder.name}/{f.name}"
            for template, r in sorted(rows(f.read_text(errors="replace")), key=lambda x: "INPVALUE" in x[1]):
                self.row(template, r, f"{ioc} {f.stem}".replace("_", " ") if f.stem != ioc else ioc, where, ioc)
        for f in sorted(folder.glob("*.db")):
            if f.name != "alias.db":
                self.note(folder.name, f.name, "database")

    def row(self, template, r, group, where, ioc):
        clean = lambda s: re.sub(r"[^A-Za-z0-9_\-+:]", "_", s.strip().strip(":"))
        if "ILK_PV" in r and "SIDE1_P" in r:                   # valve interlock: remember the pressure limits
            self.limits[r["ILK_PV"]] = [(r["SIDE1_P"], r["SIDE1_P_LIM"]), (r["SIDE2_P"], r["SIDE2_P_LIM"])]
            return
        if template == "asynRecord.db":
            return
        if "R" not in r:
            self.note(where, " ".join(r.values()), "template", template)
            return
        name = f"{clean(r.get('P', ''))}:{clean(r['R'])}"
        if "INPVALUE" in r:
            source = clean(r["INPVALUE"])
            old = next((g[source] for g in self.groups.values() if source in g), None)
            if template == "calcPressure.template" and old:    # 10^(1.667*A-11.33): PKR curve
                keep = {"device": old["device"], "ai": old["ai"], "gauge": "pkr251"}
                for g in self.groups.values():
                    if source in g:
                        g.pop(source)
                        g[name] = {"kind": "pressure", **keep}
                self.names.pop(source)
                self.names[name] = "pressure"
            else:
                self.note(where, name, "calc")
            return
        try:
            if "PORT_AO" in r:
                self.supply(r, name, group, where, ioc)
                return
            if "PORT" not in r or "OFFSET" not in r:
                self.note(where, name, "template", template)
                return
            io = {"bo": "do", "bi": "di", "ai": "ai", "ao": "ao"}.get(re.split(r"[_.]", template)[0])
            if template.startswith(("wago_DO", "spellman_manual")):
                io = "do"
            if io is None:
                self.note(where, name, "template", template)
            elif io == "ao":
                low, top = float(r["EGUL"]), float(r["EGUF"])
                if low != 0 or top <= 0 or r.get("BITS", "15") != "15":
                    self.note(where, name, "raw")
                    return
                dev, n = self.terminal(r["PORT"], r["OFFSET"], "ao", ioc)
                self.output(group, where, name, dev, n, None, top, float(r.get("DRVH") or top))
            elif io == "ai":
                if "EGUL" not in r or r.get("BITS", "15") != "15":
                    self.note(where, name, "raw")
                    return
                low, high = float(r["EGUL"]), float(r["EGUF"])
                dev, n = self.terminal(r["PORT"], r["OFFSET"], "ai", ioc)
                digits = min(12, max(0, int(float(r.get("PREC", 2)))))
                o = {"ai": n, "from": low, "to": high, "decimals": digits}
                unit = r.get("UNIT") or ("V" if name.endswith("Raw") else "")
                self.add(group, where, name, "analog", dev, {**o, **({"unit": unit} if unit else {})}, [("ai", n)])
            else:
                dev, n = self.terminal(r["PORT"], r["OFFSET"], io, ioc)
                o = {io: n}
                labels = [r.get("ZNAM", "").strip()[:25], r.get("ONAM", "").strip()[:25]]
                if all(labels):
                    o["labels"] = labels
                if io == "di":
                    for key, state in (("ZSV", 0), ("OSV", 1)):
                        if r.get(key) == "MAJOR":
                            o["alarm_when"] = state
                    self.add(group, where, name, "digital", dev, o, [(io, n)])
                else:
                    if float(r.get("HIGH") or 0) > 0:
                        o["pulse"] = float(r["HIGH"])
                    self.add(group, where, name, "switch", dev, o, [(io, n)])
                    self.wanted[name] = [r[k] for k in r if re.fullmatch(r"ILK\d+_PV", k)]
        except KeyError as e:
            self.note(where, name, *e.args)
        except ValueError:
            self.note(where, name, "raw")

    def supply(self, r, name, group, where, ioc):
        if "AI_MIN" in r:
            self.note(where, name, "asymmetric")
            return
        top = float(r["EGUF"])
        if float(r["EGUL"]) != 0 or top <= 0 or r.get("BITS_AO", "15") != "15" or float(r["DRVH"]) <= 0:
            self.note(where, name, "raw")
            return
        dev, ao = self.terminal(r["PORT_AO"], r["OFFSET_AO"], "ao", ioc)
        start = self.port.get(r["PORT_AI"], (0, 0, 0))[2]
        if start == 512 and int(r["OFFSET_AI"]) == ao:         # it "measures" its own output register
            dev2, ai = dev, None
        else:
            dev2, ai = self.terminal(r["PORT_AI"], r["OFFSET_AI"], "ai", ioc)
        if dev != dev2:
            self.note(where, name, "raw")
            return
        self.output(group, where, name, dev, ao, ai, top, float(r["DRVH"]))
        self.wanted[name] = [r[k] for k in r if re.fullmatch(r"ILK_PV\d+", k)]

    def output(self, group, where, name, dev, ao, ai, top, limit):
        decimals = 3 if top < 10 else 2 if top < 100 else 1 if top < 1000 else 0
        monitor = {} if ai is None else {"ai": ai}
        self.add(group, where, name, "supply", dev,
                 {"ao": ao, **monitor, "range": top, "max": min(top, limit), "ramp": top / 20, "decimals": decimals},
                 [("ao", ao)] + [("ai", ai)] * (ai is not None))
        if ai is None and name in self.names:
            self.note(where, name, "no monitor")

    def interlocks(self):
        """Old interlock PVs that are plain contacts in the draft become conditions."""
        missing = {}
        for g in self.groups.values():
            for name, o in g.items():
                if o["kind"] not in ("switch", "supply"):
                    continue
                lines, lost = [], False
                wanted = self.wanted.get(name, []) + [f"{p} < {limit}" for p, limit in self.limits.get(name, [])]
                for w in dict.fromkeys(wanted):
                    pv, _, rest = w.partition(" ")
                    if self.names.get(pv) == "digital" and not rest:
                        lines.append(f"{pv} == 1")
                    elif self.names.get(pv) == "pressure" and rest:
                        lines.append(w)
                    else:
                        missing.setdefault(w, []).append(name)
                        lost = True
                if lines:
                    o["interlock"] = lines
                    if lost:
                        self.partly.append(name)
                else:
                    self.bare.append(name)
        for w, names in missing.items():
            self.note("interlock", w, "interlock", ", ".join(names))

    # --------------------------------------------------------------- writing --
    def yaml(self, title):
        def show(v):
            if isinstance(v, list):
                return "[" + ", ".join(show(x) for x in v) + "]"
            if isinstance(v, float):
                return f"{v:.12g}"
            return f'"{v}"' if isinstance(v, str) and not re.fullmatch(r"[A-Za-z][A-Za-z0-9_]*", v) or v in ("on", "off", "On", "Off", "yes", "no", "Yes", "No") else str(v)
        out = ["# DRAFT made by './lab import' from older EPICS files. Read the report next to this file first.",
               "# It runs in the simulator. Check every line before you connect real hardware.", "",
               f'lab: "{title}"', 'prefix: "LAB:"', "web: 8080", "control_hosts: []", "", "devices:"]
        for n, d in self.devices.items():
            fitted = ", ".join(f"{k}: {d[k]}" for k in ("ai", "ao", "di", "do") if d[k])
            out.append(f'  {n}: {{type: wago, address: "{d["address"]}", ioc: {d["ioc"]}, {fitted}, verified: no}}')
        out += ["", "groups:"]
        for g, channels in self.groups.items():
            if channels:
                out.append(f"  {g}:")
                for n, o in channels.items():
                    out.append(f"    {n}: {{" + ", ".join(f"{k}: {show(v)}" for k, v in o.items()) + "}"
                               + ("        # NO INTERLOCK" if n in self.bare else "        # INTERLOCK INCOMPLETE" if n in self.partly else ""))
        return "\n".join(out) + "\n"

    def report(self, language, sources):
        w, col = WORDS[language], 0 if language == "en" else 1
        n = sum(len(g) for g in self.groups.values())
        count = lambda dev: sum(o["device"] == dev for g in self.groups.values() for o in g.values())
        out = [f"# {w['title']}", "", w["made"].format(n=n, f=self.files), "", f"`{sources}`", "",
               f"## {w['boxes']}", "", f"| {w['box']} | {w['address']} | {w['channels']} |", "|:--|:--|--:|"]
        out += [f"| {k} | {d['address']} | {count(k)} |" for k, d in self.devices.items()]
        out += ["", f"## {w['ilk']} ({len(self.bare)})", "", w["ilk_text"], "", ", ".join(f"`{b}`" for b in self.bare) or w["none"],
                "", f"## {w['todo']} ({len(self.todo)})", ""]
        out += [f"| {w['where']} | {w['what']} | {w['why']} |", "|:--|:--|:--|"]
        out += [f"| {a} | {b} | {REASONS[why][col].format(x=x)} |" for a, b, why, x in self.todo] or [f"| {w['none']} | | |"]
        out += ["", f"## {w['check']}", ""] + [f"- {x}" for x in w["checks"]]
        return "\n".join(out) + "\n"


def convert(folders, title="Imported laboratory"):
    """Folders may be single old servers or a folder that contains several. Returns an Import."""
    found = []
    for f in map(Path, folders):
        if not f.is_dir():
            raise ValueError(f"{f} is not a folder.")
        inside = [f] if list(f.glob("*.substitutions")) else sorted({p.parent for p in f.rglob("*.substitutions")
                                                                               if p.parent.name not in ("bak", "old", "backup")})
        found += [p for p in inside if p not in found]
    if not found:
        raise ValueError("No .substitutions files found there.")
    job = Import()
    job.scripts(found)
    for f in found:
        job.folder(f)
    job.interlocks()
    return job


def run(folders, out, title):
    """Write the draft and both reports. Returns (lab, job)."""
    out = Path(out)
    if out.exists():
        raise ValueError(f"{out} already exists. Choose another name with --out.")
    job = convert(folders)
    out.write_text(job.yaml(title), encoding="utf-8")
    names = ", ".join(Path(f).name for f in folders)
    out.with_name(out.stem + "_report.md").write_text(job.report("en", names), encoding="utf-8")
    out.with_name(out.stem + "_report_ZH.md").write_text(job.report("zh", names), encoding="utf-8")
    return model.load(out), job
