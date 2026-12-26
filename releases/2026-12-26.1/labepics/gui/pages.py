"""One class per page. refresh() runs five times a second while the page is visible,
second(now) once a second always. To add a page, write a class here and list it in
PAGES at the end of this file.
"""
import csv
import math
import threading
import time

import pyqtgraph as pg
from pyqtgraph.Qt import QtCore, QtGui, QtWidgets as W

from .. import generate, snapshot
from ..hub import show_number
from ..scan import Scan, ScanStopped
from .base import Page, cell, table
from .more_pages import LogbookPage, Procedures, Setup, TunePage
from .synoptic import Synoptic
from .theme import T
from .widgets import (Align, Chip, Conditions, Entry, Live, Plot, Reading, RIGHT, RollingPlot, Switch, Why, button, card,
                      label, nice, switch_words)


# ----------------------------------------------------------------- Overview --
class Overview(Page):
    title = "Overview"

    def build(self):
        self.drawing = Synoptic(self.lab, self.hub, self.main.open_channel)
        self.box.addWidget(self.drawing, 5)
        row = W.QHBoxLayout()
        row.setSpacing(10)
        self.box.addLayout(row, 3)
        self.plots = []
        pressures = [(c.name, nice(c.name)) for c in self.lab.channels.values() if c.kind == "pressure"]
        if pressures:
            f, v = card("Pressure")
            self.plots.append(RollingPlot(self.hub, self.store, pressures, log=True, unit="mbar"))
            v.addWidget(self.plots[-1])
            row.addWidget(f, 1)
        signals = [p["signal"] for p in self.lab.beamline if "signal" in p]
        if signals:
            c = self.lab.channels[signals[0]]
            f, v = card("Detector")
            self.plots.append(RollingPlot(self.hub, self.store, [(c.name, nice(c.name))], unit=c.unit))
            v.addWidget(self.plots[-1])
            row.addWidget(f, 1)
        f, v = card("Latest events")
        self.events = W.QListWidget()
        v.addWidget(self.events)
        row.addWidget(f, 1)
        self.seen = None

    def refresh(self):
        self.drawing.refresh()
        book = self.main.book
        if (len(book.events), T.name, book.events[:1]) != self.seen:
            self.seen = (len(book.events), T.name, book.events[:1])
            self.events.clear()
            for when, name, severity, text in book.events[:40]:
                item = W.QListWidgetItem(f"{time.strftime('%H:%M:%S', time.localtime(when))}  {nice(name)}: {text}")
                item.setForeground(QtGui.QColor(T.severity(severity)))
                self.events.addItem(item)

    def second(self, now):
        for p in self.plots:
            p.sample(now)


# ------------------------------------------------------------------ Control --
class Control(Page):
    title = "Control"
    COLUMNS = (165, 132, 100, 126, 92, 225)

    def build(self):
        self.live, self.rows = [], []
        self.search = W.QLineEdit()
        self.search.setPlaceholderText("Show only channels with these letters, e.g. mirror")
        self.search.setClearButtonEnabled(True)
        self.search.textChanged.connect(self.filter)
        self.box.addWidget(self.search)
        inner = W.QWidget()
        inner.setObjectName("page")
        column = W.QVBoxLayout(inner)
        column.setContentsMargins(0, 0, 6, 0)
        column.setSpacing(10)
        for group, channels in self.lab.groups.items():
            column.addWidget(self.group(group, channels))
        column.addStretch(1)
        scroll = W.QScrollArea()
        scroll.setWidget(inner)
        scroll.setWidgetResizable(True)
        self.box.addWidget(scroll)

    def group(self, title, channels):
        f = W.QFrame()
        f.setObjectName("card")
        grid = W.QGridLayout(f)
        grid.setContentsMargins(12, 9, 12, 11)
        grid.setHorizontalSpacing(12)
        grid.setVerticalSpacing(5)
        grid.addWidget(label(title, "heading"), 0, 0)
        if {c.kind for c in channels} & {"supply", "setting"}:
            grid.addWidget(label("Measured", "soft", RIGHT), 0, 1)
            grid.addWidget(label("Set value", "soft", RIGHT), 0, 2)
        for n, c in enumerate(channels, 1):
            name = button(nice(c.name), lambda c=c: self.main.open_channel(c.name), "name")
            name.setToolTip("Click for details")
            grid.addWidget(name, n, 0)
            row = [name]
            self.rows.append((f, f"{title} {nice(c.name)} {c.name}".lower(), row))
            for col, w in self.cells(c).items():
                self.live.append(w)
                row.append(w)
                grid.addWidget(w, n, col, Align.AlignRight if col == 1 else Align.AlignVCenter)
        for col, width in enumerate(self.COLUMNS):          # keeps all cards in line
            spacer = W.QWidget()
            spacer.setFixedHeight(1)
            spacer.setMinimumWidth(width)
            if col < 5:                                     # the last column takes the spare room
                spacer.setMaximumWidth(width)
            grid.addWidget(spacer, len(channels) + 1, col)
        grid.setColumnStretch(5, 1)
        return f

    def cells(self, c):
        """Widgets of one row by column number."""
        hub, out = self.hub, {}
        if c.kind == "digital":
            return {1: Chip(hub, c.name, quiet=True)}
        if c.kind in ("pressure", "analog", "setting", "supply"):
            out[1] = Reading(hub, self.lab.main_pv(c), c.decimals, c.unit)
        if c.kind == "setting":
            out[2] = Entry(hub, c.name, c.decimals, c.opt["min"], c.opt["max"], c.unit)
        if c.kind == "supply":
            out[2] = Entry(hub, c.name + ":VSet", c.decimals, 0, c.opt["max"], c.unit)
        if c.kind in ("supply", "switch", "valve"):
            out[3] = Switch(hub, c.name + ":OnOff", *(["Off", "On"] if c.kind == "supply" else switch_words(c)))
            out[4] = Chip(hub, c.name + ":Status")
            out[5] = Why(Conditions(hub, self.lab, c))
        return out

    def filter(self, text):
        words, used = text.lower().split(), set()
        for frame, name, widgets in self.rows:
            show = all(x in name for x in words)
            for w in widgets:
                w.setVisible(show)
            if show:
                used.add(frame)
        for frame, _, _ in self.rows:
            frame.setVisible(frame in used)

    def refresh(self):
        for w in self.live:
            if w.isVisible():
                w.refresh()


# ------------------------------------------------------------------- Trends --
class Trends(Page):
    title = "Trends"
    RANGES = [("10 minutes", 600), ("1 hour", 3600), ("8 hours", 28800), ("24 hours", 86400), ("7 days", 604800)]

    def build(self):
        row = W.QHBoxLayout()
        row.setSpacing(10)
        self.box.addLayout(row)
        f, v = card("Show")
        f.setFixedWidth(245)
        self.pick = W.QListWidget()
        checked = QtCore.Qt.CheckState
        for c in self.lab.channels.values():
            pvs = {"supply": [self.lab.main_pv(c)], "digital": [], "switch": [], "valve": []}.get(c.kind, [self.lab.main_pv(c)])
            for pv in pvs:
                item = W.QListWidgetItem(nice(c.name))
                item.setData(QtCore.Qt.ItemDataRole.UserRole, (pv, c.unit, c.kind == "pressure"))
                item.setCheckState(checked.Checked if c.kind == "pressure" else checked.Unchecked)
                self.pick.addItem(item)
        self.pick.itemChanged.connect(lambda _: self.rebuild())
        v.addWidget(self.pick)
        self.range = W.QComboBox()
        for text, seconds in self.RANGES:
            self.range.addItem(text, seconds)
        self.range.currentIndexChanged.connect(lambda _: self.load())
        v.addWidget(self.range)
        v.addWidget(button("Save shown data as CSV", self.save))
        row.addWidget(f)
        self.area = W.QVBoxLayout()
        row.addLayout(self.area, 1)
        self.plots, self.data, self.next = [], {}, 0
        self.rebuild()

    def chosen(self):
        role, on = QtCore.Qt.ItemDataRole.UserRole, QtCore.Qt.CheckState.Checked
        items = [self.pick.item(i) for i in range(self.pick.count())]
        return [(*i.data(role), i.text()) for i in items if i.checkState() == on]

    def rebuild(self):
        """One plot per unit, so different quantities never share an axis."""
        while self.area.count():
            w = self.area.takeAt(0).widget()
            if w:
                w.hide()
                w.deleteLater()
        self.plots, units = [], {}
        for pv, unit, log, title in self.chosen():
            units.setdefault((unit, log), []).append((pv, title))
        for (unit, log), items in units.items():
            p = Plot(log, unit)
            p.curves(items)
            self.plots.append((p, items))
            self.area.addWidget(p, 1)
        if not units:
            self.area.addWidget(label("Tick something on the left.", "soft", Align.AlignCenter))
        self.load()

    def load(self):
        seconds, now = self.range.currentData(), time.time()
        self.data = {}
        for p, items in self.plots:
            p.paint_theme()
            for pv, _ in items:
                self.data[pv] = self.store.past(pv, seconds, thin=4000)
                p.show_points(pv, self.data[pv])
            p.setXRange(now - seconds, now, padding=0)
        # Long ranges change slowly; reading them every second would only cost time.
        self.next = now + max(1, seconds / 600)

    def second(self, now):
        if self.isVisible() and now >= self.next:
            self.load()

    def shown(self):
        self.load()

    def save(self):
        folder = generate.DATA / "exports"
        folder.mkdir(parents=True, exist_ok=True)
        path = folder / f"trend_{time.strftime('%Y%m%d_%H%M%S')}.csv"
        with open(path, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["local_time", "unix_time", "pv", "value"])
            for pv, points in self.data.items():
                for t, y in points:
                    w.writerow([time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(t)), f"{t:.3f}", self.lab.prefix + pv,
                                "" if y is None or math.isnan(y) else f"{y:.8g}"])
        self.main.say(f"Saved {path}")


# ------------------------------------------------------------------- Alarms --
class Alarms(Page):
    title = "Alarms"

    def build(self):
        self.box.addWidget(label("Active now", "heading"))
        self.active = table(["Since", "Channel", "Problem", "What to do"], stretch=3)
        self.box.addWidget(self.active, 2)
        row = W.QHBoxLayout()
        row.addWidget(label("Everything since this window was opened (older entries: Logbook)", "heading"))
        row.addStretch(1)
        self.sound = button("Sound on new alarm", lambda: None, checkable=True)
        row.addWidget(self.sound)
        self.box.addLayout(row)
        self.log = table(["Time", "Channel", "Change"], stretch=2)
        self.box.addWidget(self.log, 3)
        self.seen = None

    def refresh(self):
        book = self.main.book
        now = [(n, *s) for n, s in book.state.items() if s[0]]
        key = (tuple(now), len(book.events), book.events[:1], T.name)
        if key == self.seen:
            return
        self.seen = key
        now.sort(key=lambda r: (-r[1], r[3]))
        self.active.setRowCount(max(1, len(now)))
        self.active.clearContents()
        if not now:
            cell(self.active, 0, 1, "No alarms", T.soft)
        for i, (name, severity, text, since) in enumerate(now):
            cell(self.active, i, 0, time.strftime("%H:%M:%S", time.localtime(since)))
            cell(self.active, i, 1, nice(name))
            cell(self.active, i, 2, text, T.severity(severity))
            cell(self.active, i, 3, book.advice(name))
        events = book.events[:300]
        self.log.setRowCount(len(events))
        for i, (when, name, severity, text) in enumerate(events):
            cell(self.log, i, 0, time.strftime("%d.%m. %H:%M:%S", time.localtime(when)))
            cell(self.log, i, 1, nice(name))
            cell(self.log, i, 2, text, T.severity(severity))


# --------------------------------------------------------------- Interlocks --
class Interlocks(Page):
    title = "Interlocks"

    def build(self):
        self.box.addWidget(label("Which condition holds which output off. A tick means the condition is met now; "
                                 "a cross blocks the output.", "soft"))
        self.outputs = [Conditions(self.hub, self.lab, c) for c in self.lab.channels.values()
                        if c.kind in ("supply", "switch", "valve")]
        texts = list(dict.fromkeys(t for o in self.outputs for _, t in o.each))
        self.t = table(["Output", "May be on", "Rules"] + [t.replace(" ", "\n", 1) for t in texts])
        self.t.setRowCount(len(self.outputs))
        self.t.horizontalHeader().setDefaultAlignment(Align.AlignCenter)
        self.columns = {t: i + 3 for i, t in enumerate(texts)}
        self.box.addWidget(self.t)

    def refresh(self):
        for r, o in enumerate(self.outputs):
            cell(self.t, r, 0, nice(o.c.name))
            ok = self.hub.value(o.permit) == 1 and self.hub.severity(o.permit) < 3
            stopped = self.hub.value(o.stop) and o.c.opt.get("on_stop") != "keep"
            cell(self.t, r, 1, "yes" if ok else "STOP" if stopped else "no", T.ink if ok else T.major, Align.AlignCenter)
            cell(self.t, r, 2, str(len(o.each)) if o.each else "none", T.ink if o.each else T.minor, Align.AlignCenter)
            for pv, text in o.each:
                met = o.met(pv)
                cell(self.t, r, self.columns[text], "\u2713" if met else "\u2717", T.ink if met else T.major, Align.AlignCenter)


# --------------------------------------------------------------------- Scan --
class ScanPage(Page):
    title = "Scan"
    point = QtCore.pyqtSignal(float, float, float)
    ended = QtCore.pyqtSignal(str, bool)

    def build(self):
        row = W.QHBoxLayout()
        row.setSpacing(10)
        self.box.addLayout(row)
        f, v = card("Step a value and record a signal")
        f.setFixedWidth(330)
        form = W.QFormLayout()
        v.addLayout(form)
        channels = self.lab.channels.values()
        self.what, self.signal = W.QComboBox(), W.QComboBox()
        for c in channels:
            if c.kind in ("supply", "setting"):
                self.what.addItem(nice(c.name), c.name)
            if c.kind in ("analog", "pressure", "supply"):
                self.signal.addItem(nice(c.name), c.name)
        for part in self.lab.beamline:                       # sensible first choice
            if "signal" in part:
                self.signal.setCurrentIndex(self.signal.findData(part["signal"]))
            if part["draw"] == "lens":
                self.what.setCurrentIndex(self.what.findData(part["channel"]))
        form.addRow("Step", self.what)
        self.fields = {}
        for key, text, value in (("start", "From", "600"), ("stop", "To", "1100"), ("points", "Points", "21"),
                                 ("settle", "Wait at each step, s", "1"), ("average", "Readings per point", "5")):
            self.fields[key] = W.QLineEdit(value)
            form.addRow(text, self.fields[key])
        form.addRow("Record", self.signal)
        self.go = button("Start scan", self.start)
        self.halt = button("Stop scan", self.stop)
        self.halt.setEnabled(False)
        line = W.QHBoxLayout()
        line.addWidget(self.go)
        line.addWidget(self.halt)
        v.addLayout(line)
        self.info = label("The set value returns to where it was when the scan ends. The interlocks stay active.", "soft")
        self.info.setWordWrap(True)
        v.addWidget(self.info)
        v.addStretch(1)
        row.addWidget(f)
        self.plot = pg.PlotWidget()
        self.plot.getPlotItem().setMenuEnabled(False)
        self.bars = pg.ErrorBarItem(beam=0)
        row.addWidget(self.plot, 1)
        self.scan, self.x, self.y, self.e, self.themed = None, [], [], [], None
        self.point.connect(self.add_point)
        self.ended.connect(self.finish)

    def start(self):
        try:
            v = {k: float(w.text().replace(",", ".")) for k, w in self.fields.items()}
            scan = Scan(self.lab, self.what.currentData(), self.signal.currentData(), v["start"], v["stop"],
                        int(v["points"]), v["settle"], int(v["average"]), generate.DATA / "scans")
        except ValueError as e:
            self.tell(str(e) if "could not convert" not in str(e) else "Please type numbers only.", True)
            return
        self.scan, self.x, self.y, self.e = scan, [], [], []
        for pv in scan.pvs():
            self.hub.watch(pv)
        self.labels()
        self.redraw()
        self.go.setEnabled(False)
        self.halt.setEnabled(True)
        self.main.log("command", f"Scan started: {scan.c.name} from {v['start']:g} to {v['stop']:g}, file {scan.path.name}")
        self.tell("Scanning", False)
        threading.Thread(target=self.work, args=(scan,), daemon=True).start()

    def work(self, scan):
        """Runs in its own thread; talks to the page only through signals."""
        time.sleep(0.5)                                   # newly watched PVs connect
        try:
            path = scan.run(self.hub.pair, self.hub.put, lambda *p: self.point.emit(*map(float, p)))
            self.ended.emit(f"Finished. Saved {path}", False)
        except ScanStopped as e:
            self.ended.emit(f"{e} Points so far are in {scan.path}", True)
        except Exception as e:                            # noqa: BLE001 - must reach the operator
            self.ended.emit(f"Scan failed: {e}", True)

    def stop(self):
        if self.scan:
            self.scan.cancel = True

    def add_point(self, x, y, e):
        self.x.append(x)
        self.y.append(y)
        self.e.append(e)
        best = max(range(len(self.y)), key=self.y.__getitem__)
        self.tell(f"{len(self.x)} of {len(self.scan.values)} points. Highest so far: {self.y[best]:.4g} "
                  f"{self.scan.d.unit} at {self.x[best]:g} {self.scan.c.unit}.", False)
        self.redraw()

    def finish(self, text, bad):
        self.go.setEnabled(True)
        self.halt.setEnabled(False)
        self.main.log("command", text, severity=2 if bad else 0)
        self.tell(text, bad)

    def tell(self, text, bad):
        self.info.setText(text)
        self.info.setStyleSheet(f"color: {T.major if bad else T.ink};")

    def labels(self):
        item = self.plot.getPlotItem()
        if self.scan:
            item.setLabel("bottom", f"{nice(self.scan.c.name)}, {self.scan.c.unit}", color=T.ink)
            item.setLabel("left", f"{nice(self.scan.d.name)}, {self.scan.d.unit}", color=T.ink)
        for side in ("left", "bottom"):
            item.getAxis(side).setTextPen(T.soft)
            item.getAxis(side).setPen(T.line)
            item.getAxis(side).enableAutoSIPrefix(False)
        item.showGrid(x=True, y=True, alpha=0.18)
        self.plot.setBackground(T.plot)

    def redraw(self):
        self.plot.clear()
        if self.x:
            import numpy as np
            x, y, e = map(np.array, (self.x, self.y, self.e))
            self.bars.setData(x=x, y=y, top=e, bottom=e, pen=pg.mkPen(T.curves[0]))
            self.plot.addItem(self.bars)
            self.plot.plot(x, y, pen=pg.mkPen(T.curves[0], width=2), symbol="o", symbolSize=7,
                           symbolBrush=T.curves[0], symbolPen=None)

    def refresh(self):
        if self.themed != T.name:
            self.themed = T.name
            self.labels()
            self.redraw()


# ---------------------------------------------------------------- Snapshots --
class Snapshots(Page):
    title = "Snapshots"

    def build(self):
        self.pvs = [self.hub.watch(pv) for pv in snapshot.set_pvs(self.lab)]
        row = W.QHBoxLayout()
        row.setSpacing(10)
        self.box.addLayout(row)
        f, v = card("Saved set values")
        f.setFixedWidth(300)
        self.list = W.QListWidget()
        self.list.currentTextChanged.connect(lambda _: self.compare())
        v.addWidget(self.list, 1)
        self.name = W.QLineEdit()
        self.name.setPlaceholderText("Name, e.g. 85Rb good transmission")
        self.name.returnPressed.connect(self.save)
        v.addWidget(self.name)
        v.addWidget(button("Save present values", self.save))
        self.load = button("Load selected snapshot", self.restore)
        v.addWidget(self.load)
        row.addWidget(f)
        right = W.QVBoxLayout()
        row.addLayout(right, 1)
        self.head = label("", "heading")
        right.addWidget(self.head)
        self.t = table(["Set value", "Now", "Saved", "Unit"], stretch=0)
        right.addWidget(self.t)
        self.changes, self.next = [], 0

    def shown(self):
        current = self.list.currentItem().text() if self.list.currentItem() else None
        self.list.blockSignals(True)
        self.list.clear()
        self.list.addItems(snapshot.names())
        self.list.blockSignals(False)
        found = [i for i in range(self.list.count()) if self.list.item(i).text() == current]
        if self.list.count():
            self.list.setCurrentRow(found[0] if found else 0)
        self.compare()

    def compare(self):
        item = self.list.currentItem()
        self.changes = []
        if not item:
            self.head.setText("Nothing saved yet. Type a name and save the present values.")
        else:
            try:
                d = snapshot.read(item.text())
                self.changes = snapshot.differences(self.lab, d["values"], {p: self.hub.value(p) for p in self.pvs})
                n = len(self.changes)
                self.head.setText(f"{item.text()}, saved {d['saved']}: "
                                  + (f"{n} value{'s' if n > 1 else ''} different now" if n else "same as now"))
            except (OSError, ValueError, KeyError) as e:
                self.head.setText(f"Cannot read this snapshot: {e}")
        self.t.setRowCount(len(self.changes))
        for i, (pv, saved, now, unit) in enumerate(self.changes):
            cell(self.t, i, 0, nice(pv))
            cell(self.t, i, 1, "not connected" if now is None else f"{now:g}", align=RIGHT)
            cell(self.t, i, 2, f"{saved:g}", T.active, RIGHT)
            cell(self.t, i, 3, unit)
        self.load.setEnabled(bool(self.changes))

    def second(self, now):
        if self.isVisible():
            self.compare()

    def save(self):
        values = {p: self.hub.value(p) for p in self.pvs}
        missing = [p for p, v in values.items() if v is None]
        name = self.name.text().strip()
        if missing:
            self.main.say("Not saved. Not connected: " + ", ".join(missing[:4]), True)
            return
        try:
            exists = snapshot.path(name).exists()
        except ValueError as e:
            self.main.say(str(e), True)
            return
        if exists and not self.main.ask(f"Replace the snapshot '{name}'?"):
            return
        snapshot.write(name, values)
        self.main.log("command", f"Snapshot '{name}' saved")
        self.name.clear()
        self.main.say(f"Saved '{name}'.")
        self.shown()

    def restore(self):
        lines = [f"{nice(pv)}: {'?' if now is None else format(now, 'g')} to {saved:g} {unit}" for pv, saved, now, unit in self.changes]
        more = f"\n... and {len(lines) - 12} more" if len(lines) > 12 else ""
        if self.main.ask("Change these set values? Supplies that are on will ramp there.\n\n" + "\n".join(lines[:12]) + more):
            for pv, saved, _, _ in self.changes:
                self.hub.put(pv, saved)
            self.main.log("command", f"Snapshot '{self.list.currentItem().text()}' loaded: {len(lines)} values")
            self.main.say(f"{len(lines)} values sent.")


# ------------------------------------------------------------------ Devices --
class Devices(Page):
    title = "Devices"

    def build(self):
        self.box.addWidget(label("A box counts as connected when at least one of its channels delivers valid data.", "soft"))
        self.t = table(["Box", "Type", "Address", "Server", "Connection", "Channels", "Checked by you"], stretch=2)
        self.t.setRowCount(len(self.lab.devices))
        self.box.addWidget(self.t)
        self.watch = {}
        for name in self.lab.devices:
            pvs = []
            for c in self.lab.channels.values():
                if c.device == name:
                    # Raw or read-back values: a gauge out of range is a gauge problem, not a lost box.
                    raw = self.lab.devices[name].type == "wago" and c.kind == "pressure"
                    pvs.append(self.hub.watch(c.name + ":Raw" if raw else self.lab.main_pv(c)))
            self.watch[name] = pvs

    def refresh(self):
        for r, (name, d) in enumerate(self.lab.devices.items()):
            pvs = self.watch[name]
            best = min((self.hub.severity(p) for p in pvs), default=0)
            state, s = ("connected", 0) if best < 3 else ("no answer from the box", 3) if best == 3 else ("server not running", 2)
            real = self.main.plan.hardware
            for col, text in enumerate((name, d.type, self.main.plan.address(d) + ("" if real else "  (simulated)"), d.ioc)):
                cell(self.t, r, col, text)
            cell(self.t, r, 4, state if pvs else "no channels used", T.severity(s))
            cell(self.t, r, 5, str(len(pvs)), align=Align.AlignCenter)
            cell(self.t, r, 6, "yes" if d.verified else "not yet", T.ink if d.verified else T.soft)


PAGES = [Overview, Control, Trends, Alarms, Interlocks, Procedures, ScanPage, TunePage, Snapshots, LogbookPage, Devices, Setup]
