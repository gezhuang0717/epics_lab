"""Procedures, Tune, Logbook and Setup. Same rules as pages.py: refresh() five times a second
while visible, second(now) once a second always."""
import os
import re
import shutil
import threading
import time
from pathlib import Path

import pyqtgraph as pg
from pyqtgraph.Qt import QtCore, QtGui, QtWidgets as W

from .. import generate, model
from ..logbook import Logbook, path as logbook_path, write_csv
from ..procedure import Failed, Procedure, describe
from ..scan import Map, ScanStopped, Tune
from .base import Page, cell, table
from .theme import MONO, T
from .widgets import button, card, label, nice


# --------------------------------------------------------------- Procedures --
class Procedures(Page):
    title = "Procedures"
    step = QtCore.pyqtSignal(int, str, str)
    ended = QtCore.pyqtSignal(str, bool)
    question = QtCore.pyqtSignal(str)
    MARK = {"": "", "running": "now", "done": "\u2713", "failed": "\u2717"}

    def build(self):
        row = W.QHBoxLayout()
        row.setSpacing(10)
        self.box.addLayout(row)
        f, v = card("Procedures")
        f.setFixedWidth(270)
        self.list = W.QListWidget()
        self.list.addItems(list(self.lab.procedures))
        self.list.currentTextChanged.connect(lambda _: self.show_steps())
        v.addWidget(self.list, 1)
        self.go = button("Start procedure", self.start)
        self.halt = button("Stop procedure", self.stop)
        self.halt.setEnabled(False)
        v.addWidget(self.go)
        v.addWidget(self.halt)
        row.addWidget(f)
        right = W.QVBoxLayout()
        right.setSpacing(8)
        row.addLayout(right, 1)
        self.head = label("", "heading")
        right.addWidget(self.head)
        self.t = table(["Step", "", "What happens"], stretch=2)
        right.addWidget(self.t, 1)
        self.info = label("", None)
        self.info.setWordWrap(True)
        right.addWidget(self.info)
        # The question of an "ask" step is part of the page: nothing covers the STOP button.
        self.ask_box = W.QFrame()
        self.ask_box.setObjectName("card")
        line = W.QHBoxLayout(self.ask_box)
        line.setContentsMargins(14, 12, 14, 12)
        self.ask_text = label("", "heading")
        self.ask_text.setWordWrap(True)
        line.addWidget(self.ask_text, 1)
        line.addWidget(button("Yes, continue", lambda: self.reply(True)))
        line.addWidget(button("No, stop", lambda: self.reply(False)))
        self.ask_box.hide()
        right.addWidget(self.ask_box)
        self.job, self.marks, self.answer, self.answered = None, {}, False, threading.Event()
        self.step.connect(self.mark)
        self.ended.connect(self.finish)
        self.question.connect(self.show_question)
        if self.list.count():
            self.list.setCurrentRow(0)
        else:
            self.go.setEnabled(False)
            self.head.setText("No procedures yet. Add them under 'procedures:' in mylab.yaml.")

    def chosen(self):
        return self.list.currentItem().text() if self.list.currentItem() else None

    def show_steps(self):
        name = self.chosen()
        if not name:
            return
        if not self.job:
            self.marks = {}
        steps = self.lab.procedures[name]["steps"]
        rescue = self.lab.procedures[name].get("if_it_fails", [])
        self.head.setText(name)
        self.t.setRowCount(len(steps) + len(rescue))
        for i, s in enumerate(steps):
            mark = self.marks.get(i, "")
            cell(self.t, i, 0, str(i + 1))
            cell(self.t, i, 1, self.MARK[mark], {"failed": T.major, "running": T.active}.get(mark, T.ink))
            cell(self.t, i, 2, describe(s), {"failed": T.major, "running": T.active}.get(mark, T.ink))
        for i, s in enumerate(rescue, len(steps)):
            cell(self.t, i, 0, "if it fails")
            cell(self.t, i, 1, "")
            cell(self.t, i, 2, describe(s), T.soft)

    def start(self):
        name = self.chosen()
        self.marks = {}
        self.job = Procedure(self.lab, name, self.hub.pair, self.hub.put, self.ask, lambda *a: self.step.emit(a[0], a[1], a[2] if len(a) > 2 else ""))
        for pv in self.job.pvs():
            self.hub.watch(pv)
        self.list.setEnabled(False)
        self.go.setEnabled(False)
        self.halt.setEnabled(True)
        self.main.log("command", f"Procedure '{name}' started")
        self.tell("Running", False)
        threading.Thread(target=self.work, args=(self.job,), daemon=True).start()

    def work(self, job):
        time.sleep(0.5)                                   # newly watched PVs connect
        try:
            job.run()
            self.ended.emit("Finished.", False)
        except Failed as e:
            self.ended.emit(str(e), True)
        except Exception as e:                            # noqa: BLE001 - must reach the operator
            self.ended.emit(f"Procedure failed: {e}", True)

    def ask(self, text):
        """Called in the working thread; waits for the buttons, or for Stop."""
        self.answered.clear()
        self.answer = False
        self.question.emit(text)
        while not self.answered.wait(0.2):
            if self.job and self.job.cancel:
                raise Failed("Stopped by the operator.")
        return self.answer

    def show_question(self, text):
        self.ask_text.setText(text)
        self.ask_box.show()
        self.main.show_page(self.main.pages.index(self))

    def reply(self, yes):
        self.ask_box.hide()
        self.answer = yes
        self.answered.set()

    def stop(self):
        if self.job:
            self.job.cancel = True

    def mark(self, i, state, text):
        if state == "cleanup":
            self.tell(f"Cleaning up: {text}", True)
            return
        self.marks[i] = state
        self.show_steps()
        self.t.scrollToItem(self.t.item(i, 0))

    def finish(self, text, bad):
        name, self.job = self.job.name, None
        self.ask_box.hide()
        self.list.setEnabled(True)
        self.go.setEnabled(True)
        self.halt.setEnabled(False)
        self.tell(text if not bad else f"Stopped: {text}", bad)
        self.main.log("command", f"Procedure '{name}' " + (f"stopped: {text}" if bad else "finished"), severity=2 if bad else 0)

    def tell(self, text, bad):
        self.info.setText(text)
        self.info.setStyleSheet(f"color: {T.major if bad else T.ink}; font-weight: 600;")


# --------------------------------------------------------------------- Tune --
class TunePage(Page):
    title = "Tune"
    point = QtCore.pyqtSignal(object)
    ended = QtCore.pyqtSignal(str, bool)
    ROWS = 4

    def build(self):
        row = W.QHBoxLayout()
        row.setSpacing(10)
        self.box.addLayout(row)
        f, v = card("Change several values together")
        f.setFixedWidth(430)
        self.mode = W.QComboBox()
        self.mode.addItems(["Look for the highest signal", "Look for the lowest signal", "Map: every combination of two values"])
        self.mode.currentIndexChanged.connect(lambda _: self.mode_changed())
        v.addWidget(self.mode)
        grid = W.QGridLayout()
        v.addLayout(grid)
        self.steps_head = label("Steps", "soft")
        for col, w in enumerate((label("Value", "soft"), label("From", "soft"), label("To", "soft"), self.steps_head)):
            grid.addWidget(w, 0, col)
        channels = [c for c in self.lab.channels.values() if c.kind in ("supply", "setting")]
        self.rows = []
        for r in range(self.ROWS):
            what = W.QComboBox()
            what.setMinimumWidth(170)
            what.addItem("(not used)", None)
            for c in channels:
                what.addItem(nice(c.name), c.name)
            low, high, n = W.QLineEdit(), W.QLineEdit(), W.QLineEdit("7")
            for w in (low, high, n):
                w.setFixedWidth(68)
            for col, w in enumerate((what, low, high, n)):
                grid.addWidget(w, r + 1, col)
            what.currentIndexChanged.connect(lambda _, r=r: self.propose(r))
            self.rows.append((what, low, high, n))
        form = W.QFormLayout()
        v.addLayout(form)
        self.signal = W.QComboBox()
        for c in self.lab.channels.values():
            if c.kind in ("analog", "pressure", "supply"):
                self.signal.addItem(nice(c.name), c.name)
        form.addRow("Signal", self.signal)
        self.fields = {}
        for key, text, value in (("points", "At most so many points", "60"), ("settle", "Wait at each point, s", "1"),
                                 ("average", "Readings per point", "5")):
            self.fields[key] = W.QLineEdit(value)
            form.addRow(text, self.fields[key])
        self.points_label = form.labelForField(self.fields["points"])
        line = W.QHBoxLayout()
        self.go, self.halt = button("Start", self.start), button("Stop", self.stop)
        self.halt.setEnabled(False)
        line.addWidget(self.go)
        line.addWidget(self.halt)
        v.addLayout(line)
        self.info = label("Switch the supplies on first. The interlocks stay active, and nothing leaves the ranges you type here.", "soft")
        self.info.setWordWrap(True)
        v.addWidget(self.info)
        v.addStretch(1)
        row.addWidget(f)
        self.plot = pg.PlotWidget()
        self.plot.getPlotItem().setMenuEnabled(False)
        row.addWidget(self.plot, 1)
        self.job, self.data, self.themed = None, [], None
        self.point.connect(self.add_point)
        self.ended.connect(self.finish)
        for part in self.lab.beamline:                       # sensible first choice
            if "signal" in part:
                self.signal.setCurrentIndex(self.signal.findData(part["signal"]))
        first = [p["channel"] for p in self.lab.beamline if p["draw"] == "lens"] + \
                [n for p in self.lab.beamline if p["draw"] == "source" for n in p.get("inside", []) if self.lab.channels[n].kind == "supply"]
        for (what, *_), name in zip(self.rows, first):
            what.setCurrentIndex(what.findData(name))
        self.mode_changed()

    def shown(self):
        for r in range(self.ROWS):                           # present values may not have been there at start-up
            if not self.rows[r][1].text():
                self.propose(r)

    def propose(self, r):
        """Suggest the present value plus and minus 10 % of the range, inside the limits."""
        what, low, high, _ = self.rows[r]
        c = self.lab.channels.get(what.currentData())
        if c is None:
            low.clear(), high.clear()
            return
        lo, hi = (0, c.opt["max"]) if c.kind == "supply" else (c.opt["min"], c.opt["max"])
        now = self.hub.value(self.hub.watch(c.name + (":VSet" if c.kind == "supply" else "")))
        if now is None:
            return
        span = 0.1 * (c.opt["range"] if c.kind == "supply" else hi - lo)
        low.setText(f"{max(lo, now - span):.{c.decimals}f}")
        high.setText(f"{min(hi, now + span):.{c.decimals}f}")

    def mode_changed(self):
        is_map = self.mode.currentIndex() == 2
        self.steps_head.setVisible(is_map)
        for r, (what, low, high, n) in enumerate(self.rows):
            n.setVisible(is_map)
            for w in (what, low, high):
                w.setVisible(not is_map or r < 2)
            if r >= 2:
                n.hide()
        self.fields["points"].setVisible(not is_map)
        self.points_label.setVisible(not is_map)

    def start(self):
        number = lambda w: float(w.text().replace(",", "."))
        used = [(w[0].currentData(), *w[1:]) for w in self.rows if w[0].currentData() and not w[0].isHidden()]
        folder = generate.DATA / "scans"
        try:
            if self.mode.currentIndex() == 2:
                if len(used) != 2:
                    raise ValueError("A map needs exactly two values.")
                a, b = [(n, number(lo), number(hi), int(number(k))) for n, lo, hi, k in used]
                job = Map(self.lab, a, b, self.signal.currentData(), number(self.fields["settle"]), int(number(self.fields["average"])), folder)
                size = len(job.x) * len(job.y)
                if size > 400 and not self.main.ask(f"This map has {size} points. Start it?"):
                    return
            else:
                job = Tune(self.lab, [(n, number(lo), number(hi)) for n, lo, hi, _ in used], self.signal.currentData(),
                           int(number(self.fields["points"])), number(self.fields["settle"]), int(number(self.fields["average"])),
                           self.mode.currentIndex() == 1, folder)
        except ValueError as e:
            self.tell(str(e) if "could not convert" not in str(e) else "Please type numbers in all fields.", True)
            return
        self.job, self.data = job, []
        for pv in job.pvs():
            self.hub.watch(pv)
        self.go.setEnabled(False)
        self.halt.setEnabled(True)
        self.main.log("command", f"{'Map' if isinstance(job, Map) else 'Tuning'} started: " + ", ".join(c.name for c in job.moved))
        self.tell("Running", False)
        self.redraw()
        threading.Thread(target=self.work, args=(job,), daemon=True).start()

    def work(self, job):
        time.sleep(0.5)
        try:
            path = job.run(self.hub.pair, self.hub.put, lambda *p: self.point.emit(p))
            self.ended.emit(getattr(job, "result", "Finished. The start values are back.") + f"\nSaved {path}", False)
        except ScanStopped as e:
            self.ended.emit(f"{e} The start values are back. Points so far are in {job.path}", True)
        except Exception as e:                               # noqa: BLE001 - must reach the operator
            self.ended.emit(f"It failed: {e}", True)

    def stop(self):
        if self.job:
            self.job.cancel = True

    def add_point(self, p):
        self.data.append(p)
        c = self.job.moved
        if isinstance(self.job, Map):
            best = max(self.data, key=lambda q: q[2])
            x = (self.job.x[best[0]], self.job.y[best[1]])
            text, y = f"{len(self.data)} of {len(self.job.x) * len(self.job.y)} points. Highest so far", best[2]
        else:
            best = min(self.data, key=lambda q: self.job.sign * q[2])
            x, y = best[1], best[2]
            text = f"Point {len(self.data)}. Best so far"
        self.tell(f"{text}: {y:.4g} {self.job.d.unit} at " + ", ".join(f"{nice(k.name)} {v:g} {k.unit}" for k, v in zip(c, x)), False)
        self.redraw()

    def finish(self, text, bad):
        self.go.setEnabled(True)
        self.halt.setEnabled(False)
        self.main.log("command", text.splitlines()[0], severity=2 if bad else 0)
        self.tell(text, bad)

    def tell(self, text, bad):
        self.info.setText(text)
        self.info.setStyleSheet(f"color: {T.major if bad else T.ink};")

    def redraw(self):
        import numpy as np
        p, item = self.plot, self.plot.getPlotItem()
        p.clear()
        item.setTitle(None)
        p.setBackground(T.plot)
        for side in ("left", "bottom"):
            item.getAxis(side).setTextPen(T.soft)
            item.getAxis(side).setPen(T.line)
            item.getAxis(side).enableAutoSIPrefix(False)
        if not self.job:
            return
        if isinstance(self.job, Map):
            j = self.job
            z = np.full((len(j.x), len(j.y)), np.nan)
            for a, b, mean, _ in self.data:
                z[a, b] = mean
            item.setLabel("bottom", f"{nice(j.moved[0].name)}, {j.moved[0].unit}", color=T.ink)
            item.setLabel("left", f"{nice(j.moved[1].name)}, {j.moved[1].unit}", color=T.ink)
            item.showGrid(x=False, y=False)
            if self.data:
                low, high = np.nanmin(z), np.nanmax(z)
                ends = ("#e9f1f7", "#0b3a5b") if T.name == "light" else ("#16242f", "#8fd0f5")
                image = pg.ImageItem(z)
                image.setColorMap(pg.ColorMap([0.0, 1.0], [QtGui.QColor(c) for c in ends]))
                image.setLevels((low, high if high > low else low + 1))
                dx, dy = j.x[1] - j.x[0], j.y[1] - j.y[0]
                image.setRect(QtCore.QRectF(j.x[0] - dx / 2, j.y[0] - dy / 2, dx * len(j.x), dy * len(j.y)))
                p.addItem(image)
                pale, strong = ("Light", "dark") if T.name == "light" else ("Dark", "bright")
                item.setTitle(f"{nice(j.d.name)}: {pale} {low:.4g}, {strong} {high:.4g} {j.d.unit}", color=T.ink, size="10pt")
                a, b = np.unravel_index(np.nanargmax(z), z.shape)
                mark = pg.TextItem(f"highest {high:.4g} {j.d.unit}", color=T.ink, anchor=(0.5, 1.3), fill=pg.mkBrush(T.plot))
                mark.setPos(j.x[a], j.y[b])
                p.addItem(mark)
            return
        item.setLabel("bottom", "Point number", color=T.ink)
        item.setLabel("left", f"{nice(self.job.d.name)}, {self.job.d.unit}", color=T.ink)
        item.showGrid(x=True, y=True, alpha=0.18)
        if self.data:
            x = np.arange(1, len(self.data) + 1)
            y, e = np.array([q[2] for q in self.data]), np.array([q[3] for q in self.data])
            p.addItem(pg.ErrorBarItem(x=x, y=y, top=e, bottom=e, pen=pg.mkPen(T.curves[0])))
            p.plot(x, y, pen=None, symbol="o", symbolSize=7, symbolBrush=T.curves[0], symbolPen=None)
            best = np.minimum.accumulate(self.job.sign * y) * self.job.sign
            p.plot(x, best, pen=pg.mkPen(T.curves[0], width=2))

    def refresh(self):
        if self.themed != T.name:
            self.themed = T.name
            self.redraw()


# ------------------------------------------------------------------ Logbook --
class LogbookPage(Page):
    title = "Logbook"
    KINDS = {"Everything": None, "Notes": ["note"], "Alarms and state changes": ["alarm"], "Commands": ["command"], "System": ["system"]}

    def build(self):
        self.log = Logbook(logbook_path(self.main.plan))
        row = W.QHBoxLayout()
        self.note = W.QLineEdit()
        self.note.setPlaceholderText("Write a note, e.g. Changed the MCP. Press Enter to save it.")
        self.note.returnPressed.connect(self.add)
        row.addWidget(self.note, 1)
        row.addWidget(button("Add note", self.add))
        self.box.addLayout(row)
        row = W.QHBoxLayout()
        self.search = W.QLineEdit()
        self.search.setPlaceholderText("Search")
        self.search.textChanged.connect(lambda _: self.load())
        row.addWidget(self.search, 1)
        self.kind = W.QComboBox()
        self.kind.addItems(list(self.KINDS))
        self.kind.currentIndexChanged.connect(lambda _: self.load())
        row.addWidget(self.kind)
        self.span = W.QComboBox()
        for text, hours in (("24 hours", 24), ("7 days", 168), ("30 days", 720), ("Everything", None)):
            self.span.addItem(text, hours)
        self.span.currentIndexChanged.connect(lambda _: self.load())
        row.addWidget(self.span)
        row.addWidget(button("Save shown entries as CSV", self.save))
        self.box.addLayout(row)
        self.t = table(["Time", "Who", "Channel", "Entry"], stretch=3)
        self.box.addWidget(self.t)
        self.seen, self.rows = None, []

    def add(self):
        text = self.note.text().strip()
        if text:
            self.main.log("note", text)
            self.note.clear()
            self.load()

    def load(self):
        self.rows = self.log.find(self.search.text(), self.KINDS[self.kind.currentText()], self.span.currentData())
        key = (self.rows[:1], len(self.rows), T.name)
        if key == self.seen:
            return
        self.seen = key
        self.t.setRowCount(len(self.rows))
        for i, (when, who, kind, channel, severity, text) in enumerate(self.rows):
            colour = T.severity(severity) if severity else T.active if kind == "note" else T.ink
            cell(self.t, i, 0, time.strftime("%d.%m.%Y %H:%M:%S", time.localtime(when)), T.soft)
            cell(self.t, i, 1, who.split("@")[0], T.soft)
            cell(self.t, i, 2, nice(channel))
            cell(self.t, i, 3, text, colour)

    def shown(self):
        self.seen = None
        self.load()

    def second(self, now):
        if self.isVisible():
            self.load()

    def save(self):
        folder = generate.DATA / "exports"
        folder.mkdir(parents=True, exist_ok=True)
        file = folder / f"logbook_{time.strftime('%Y%m%d_%H%M%S')}.csv"
        with open(file, "w", newline="", encoding="utf-8") as f:
            write_csv(self.rows, f)
        self.main.say(f"Saved {file}")


# -------------------------------------------------------------------- Setup --
SNIPPETS = {
    "WAGO box": ("devices", "  WAGO3: {type: wago, address: \"192.168.50.13:502\", ioc: hv, ai: 8, ao: 4, di: 8, do: 8, verified: no}"),
    "SCPI instrument": ("devices", "  METER1: {type: scpi, address: \"192.168.50.51:5025\", ioc: rf, verified: no}"),
    "Supply on a WAGO": ("groups", "    HV:New: {kind: supply, device: WAGO3, ao: 0, ai: 0, range: 3000, max: 2500, ramp: 100, interlock: [\"Pressure:Trap < 1e-5\"]}"),
    "Supply with SCPI": ("groups", "    HV:New: {kind: supply, device: METER1, set: \"VOLT\", read: \"MEAS:VOLT?\", output: \"OUTP\", range: 1000, max: 800, ramp: 50, interlock: [\"Pressure:Trap < 1e-5\"]}"),
    "Vacuum gauge": ("groups", "    Pressure:New: {kind: pressure, device: WAGO3, ai: 1, gauge: pkr251, warn: 1e-5}"),
    "Measured value": ("groups", "    Temp:New: {kind: analog, device: METER1, read: \"MEAS:TEMP?\", unit: degC, decimals: 1, high: 40}"),
    "Contact": ("groups", "    Door:New: {kind: digital, device: WAGO3, di: 0, labels: [\"Open\", \"Closed\"], alarm_when: 0}"),
    "Relay or pump": ("groups", "    Relay:New: {kind: switch, device: WAGO3, do: 0, interlock: [\"Door:New == 1\"]}"),
    "Valve": ("groups", "    Valve:New: {kind: valve, device: WAGO3, do: 1, opened: 1, closed: 2, travel: 5}"),
}


class Colours(QtGui.QSyntaxHighlighter):
    def highlightBlock(self, text):
        for pattern, colour in ((r"[\w:+\-]+(?=:\s|:$)", T.active), (r"\"[^\"]*\"", T.curves[2] if len(T.curves) > 2 else T.ink), (r"(^|\s)#.*$", T.soft)):
            f = QtGui.QTextCharFormat()
            f.setForeground(QtGui.QColor(colour))
            for m in re.finditer(pattern, text):
                self.setFormat(m.start(), m.end() - m.start(), f)


class Setup(Page):
    title = "Setup"

    def build(self):
        self.path = Path(os.environ.get("LAB_CONFIG", generate.ROOT / "mylab.yaml"))
        row = W.QHBoxLayout()
        self.head = label(self.path.name, "heading")
        row.addWidget(self.head)
        row.addStretch(1)
        self.insert = W.QComboBox()
        self.insert.addItem("Insert an example ...")
        self.insert.addItems(list(SNIPPETS))
        self.insert.activated.connect(lambda _: self.add())
        row.addWidget(self.insert)
        self.undo = button("Discard changes", self.load)
        row.addWidget(self.undo)
        self.keep = button("Save", self.save)
        row.addWidget(self.keep)
        self.box.addLayout(row)
        self.edit = W.QPlainTextEdit()
        self.edit.setLineWrapMode(W.QPlainTextEdit.LineWrapMode.NoWrap)
        self.colours = Colours(self.edit.document())
        self.box.addWidget(self.edit, 1)
        self.result = label("")
        self.result.setWordWrap(True)
        self.result.setTextInteractionFlags(QtCore.Qt.TextInteractionFlag.TextSelectableByMouse)
        self.box.addWidget(self.result)
        self.timer = QtCore.QTimer(self, singleShot=True, interval=500, timeout=self.check)
        self.edit.textChanged.connect(self.timer.start)
        self.saved, self.good, self.themed = None, False, None

    def shown(self):
        if self.saved is None:
            self.load()

    def load(self):
        try:
            self.saved = self.path.read_text(encoding="utf-8")
        except OSError as e:
            self.result.setText(str(e))
            return
        self.edit.setPlainText(self.saved)
        self.check()

    def changed(self):
        return self.edit.toPlainText() != self.saved

    def check(self):
        """Exactly the check of ./lab check, half a second after the last key."""
        try:
            raw = model.yaml.load(self.edit.toPlainText(), Loader=model._NoRepeats) or {}
            lab = model.parse(raw)
            self.good, bad = True, False
            text = f"No mistakes found: {len(lab.channels)} channels on {len(lab.devices)} boxes."
            if self.changed():
                text += " Not saved yet."
        except (model.LabError, model.yaml.YAMLError, AttributeError, TypeError, ValueError) as e:
            self.good, bad = False, True
            lines = str(e).splitlines()
            text = "Please fix:\n" + "\n".join("\u2022 " + x for x in lines[:8]) + (f"\n... and {len(lines) - 8} more" if len(lines) > 8 else "")
        self.result.setText(text)
        self.result.setStyleSheet(f"color: {T.major if bad else T.ink};")
        self.keep.setEnabled(self.good and self.changed())
        self.undo.setEnabled(self.changed())

    def add(self):
        name = self.insert.currentText()
        self.insert.setCurrentIndex(0)
        if name in SNIPPETS:
            section, line = SNIPPETS[name]
            cursor = self.edit.textCursor()
            cursor.movePosition(QtGui.QTextCursor.MoveOperation.EndOfLine)
            cursor.insertText("\n" + line)
            self.edit.setTextCursor(cursor)
            self.main.say(f"Inserted below the cursor. This line belongs under '{section}:'. Change the name, numbers and address.")

    def save(self):
        """Only a file without mistakes can be saved. The old one is kept in data/config/."""
        self.check()
        if not self.good:
            return
        try:
            if self.path.read_text(encoding="utf-8") != self.saved:
                self.main.say("The file was changed by someone else. Discard your changes to see the new version.", True)
                return
            old = generate.DATA / "config"
            old.mkdir(parents=True, exist_ok=True)
            shutil.copy2(self.path, old / f"{self.path.stem}_{time.strftime('%Y%m%d_%H%M%S')}.yaml")
            text = self.edit.toPlainText()
            tmp = self.path.with_suffix(".new")
            tmp.write_text(text, encoding="utf-8")
            os.replace(tmp, self.path)
        except OSError as e:
            self.main.say(f"Not saved: {e}", True)
            return
        self.saved = text
        self.main.log("command", f"{self.path.name} changed on the Setup page")
        self.check()
        self.main.say("Saved. It takes effect after ./lab restart, and the screen must be opened again.")

    def refresh(self):
        if self.themed != T.name:
            self.themed = T.name
            self.edit.setStyleSheet(f"font-family: {MONO}; font-size: 13px;")
            self.colours.rehighlight()
