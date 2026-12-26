"""Small live widgets. Each has refresh(), called five times a second while visible."""
import math
from collections import deque

import pyqtgraph as pg
from pyqtgraph.Qt import QtCore, QtGui, QtWidgets as W

from ..hub import show_number
from .theme import MONO, T

Align = QtCore.Qt.AlignmentFlag
RIGHT = Align.AlignRight | Align.AlignVCenter


def label(text="", name=None, align=None):
    w = W.QLabel(text)
    if name:
        w.setObjectName(name)
    if align is not None:
        w.setAlignment(align)
    return w


def button(text, action, name=None, checkable=False):
    b = W.QPushButton(text)
    if name:
        b.setObjectName(name)
    b.setCheckable(checkable)
    b.clicked.connect(lambda *_: action())
    return b


def card(title=None):
    """(frame, layout) of a titled panel."""
    f = W.QFrame()
    f.setObjectName("card")
    v = W.QVBoxLayout(f)
    v.setContentsMargins(12, 9, 12, 11)
    if title:
        v.addWidget(label(title, "heading"))
    return f, v


def nice(name):
    return name.replace(":", " ")


class Live:
    """Remembers what is shown, so an unchanged value costs nothing."""
    last = None

    def changed(self, *now):
        now += (T.name,)
        if now == self.last:
            return False
        self.last = now
        return True


class Reading(W.QLabel, Live):
    """A measured number that takes the alarm colour of its PV."""

    def __init__(self, hub, pv, decimals, unit, size=14):
        super().__init__()
        self.hub, self.pv, self.decimals, self.unit, self.size_ = hub, hub.watch(pv), decimals, unit, size
        self.setAlignment(RIGHT)
        self.setMinimumWidth(128)

    def refresh(self):
        s = self.hub.severity(self.pv)
        text = show_number(self.hub.value(self.pv), self.decimals, self.unit) if s < 3 else "no valid data"
        if self.changed(text, s):
            self.setText(text)
            self.setStyleSheet(f"font-family: {MONO}; font-size: {self.size_}px; color: {T.severity(s)};"
                               + ("font-weight: 700;" if s else ""))


class Chip(W.QLabel, Live):
    """State in words: On, Ramping, Tripped, Offline ..."""

    def __init__(self, hub, pv, quiet=False):
        """quiet: a contact in its normal state is not 'active', so it stays grey."""
        super().__init__()
        self.hub, self.pv, self.quiet = hub, hub.watch(pv), quiet
        self.setAlignment(Align.AlignCenter)
        self.setFixedWidth(92)

    def refresh(self):
        s = self.hub.severity(self.pv)
        text = self.hub.text(self.pv) if s < 4 else "No IOC"
        if self.changed(text, s):
            idle = self.quiet or self.hub.value(self.pv) in (0, None)
            back = T.severity(s) if s else T.raised if idle else T.active
            ink = T.bg if s and T.name == "dark" else "white" if s or not idle else T.ink
            self.setText(text)
            self.setStyleSheet(f"background: {back}; color: {ink}; border: 1px solid {back if s or not idle else T.line};"
                               "border-radius: 4px; padding: 3px; font-weight: 600;")


class Entry(W.QLineEdit):
    """Type a value, press Enter to send. Amber border = typed but not sent."""

    def __init__(self, hub, pv, decimals, low=None, high=None, unit=""):
        super().__init__()
        self.hub, self.pv, self.decimals = hub, hub.watch(pv), decimals
        self.setAlignment(Align.AlignRight)
        self.setFixedWidth(100)
        limits = f" ({low:g} to {high:g} {unit})" if high is not None else ""
        self.setToolTip("Type a value and press Enter" + limits)
        self.returnPressed.connect(self.send)
        self.textEdited.connect(lambda _: self.setStyleSheet(f"border: 2px solid {T.minor};"))

    def send(self):
        try:
            value = float(self.text().replace(",", ".").replace("\u2009", ""))
        except ValueError:
            return                                       # stays amber
        if not math.isfinite(value):
            return
        self.hub.command(self.pv, value)
        self.setStyleSheet("")
        self.clearFocus()

    def refresh(self):
        self.setEnabled(self.hub.writable(self.pv))
        v = self.hub.value(self.pv)
        if not self.hasFocus() and v is not None:
            text = f"{v:.{self.decimals}f}"
            if text != self.text():
                self.setText(text)

    def focusOutEvent(self, event):
        self.setStyleSheet("")                           # leaving without Enter discards the text
        super().focusOutEvent(event)


class Switch(W.QWidget):
    """Two buttons, so a click always asks for one definite state."""

    def __init__(self, hub, pv, off, on):
        super().__init__()
        self.hub, self.pv = hub, hub.watch(pv)
        row = W.QHBoxLayout(self)
        row.setContentsMargins(0, 0, 0, 0)
        row.setSpacing(0)
        self.buttons = []
        for value, text in ((0, off), (1, on)):
            b = W.QPushButton(text)
            b.setCheckable(True)
            b.setMinimumWidth(62)
            b.clicked.connect(lambda _, v=value: self.hub.command(self.pv, v))
            row.addWidget(b)
            self.buttons.append(b)

    def refresh(self):
        v = self.hub.value(self.pv)
        for i, b in enumerate(self.buttons):
            b.setEnabled(self.hub.writable(self.pv))
            b.setChecked(v == i)


def switch_words(c):
    return c.opt.get("labels", ["Close", "Open"] if c.kind == "valve" else ["Off", "On"])


class Conditions:
    """The interlock of one output, ready to be shown."""

    def __init__(self, hub, lab, c):
        self.hub, self.c = hub, c
        self.stop = hub.watch(f"IOC:{lab.devices[c.device].ioc}:Stop")
        self.trip = hub.watch(c.name + ":Trip")
        self.permit = hub.watch(c.name + ":Permit")
        self.each = [(hub.watch(f"{c.name}:Ilk{i + 1}"), x.text) for i, x in enumerate(c.conditions)]

    def met(self, pv):
        return self.hub.value(pv) == 1 and self.hub.severity(pv) < 3

    def reason(self):
        """(text, severity) - why this output is off, or what to do next."""
        if self.hub.severity(self.trip) == 4:
            return "", 0
        if self.hub.value(self.stop) and self.c.opt.get("on_stop") != "keep":
            return "STOP is pressed", 2
        missing = [t for pv, t in self.each if not self.met(pv)]
        if missing:
            return "Needs " + missing[0] + (f"  (+{len(missing) - 1})" if len(missing) > 1 else ""), 2
        if self.hub.value(self.trip):
            return "Interlock clear. Switch on again.", 1
        return "", 0


class Why(W.QLabel, Live):
    def __init__(self, conditions):
        super().__init__()
        self.conditions = conditions
        self.setMinimumWidth(225)

    def refresh(self):
        text, s = self.conditions.reason()
        if self.changed(text, s):
            self.setText(text)
            self.setStyleSheet(f"color: {T.severity(s) if s else T.soft};")


class Plot(pg.PlotWidget):
    """Curves against clock time."""

    def __init__(self, log=False, unit=""):
        super().__init__(axisItems={"bottom": pg.DateAxisItem()})
        self.log, self.unit, self.lines = log, unit, {}
        item = self.getPlotItem()
        item.setLogMode(y=log)
        item.setMenuEnabled(False)
        item.hideButtons()
        item.getAxis("left").setWidth(62)
        item.getAxis("left").enableAutoSIPrefix(False)
        self.legend = item.addLegend(offset=(8, 4))
        self.setMinimumHeight(140)
        self.themed = None
        self.paint_theme()

    def paint_theme(self):
        if self.themed == T.name:
            return
        self.themed = T.name
        self.setBackground(T.plot)
        item = self.getPlotItem()
        item.showGrid(y=True, alpha=0.18)
        for side in ("left", "bottom"):
            item.getAxis(side).setTextPen(T.soft)
            item.getAxis(side).setPen(T.line)
        if self.unit:
            item.setLabel("left", self.unit, color=T.soft)
        self.legend.setLabelTextColor(T.ink)
        back = QtGui.QColor(T.plot)
        back.setAlpha(215)
        self.legend.setBrush(back)
        for i, line in enumerate(self.lines.values()):
            line.setPen(pg.mkPen(T.curves[i % len(T.curves)], width=2))
        for _, text in self.legend.items:
            text.setText(text.text, color=T.ink)

    def curves(self, items):
        """items: [(key, title)]"""
        self.legend.clear()
        self.getPlotItem().clear()
        self.lines = {k: self.plot(pen=pg.mkPen(T.curves[i % len(T.curves)], width=2), name=title, connect="finite")
                      for i, (k, title) in enumerate(items)}

    def show_points(self, key, points):
        xs = [t for t, _ in points]
        ys = [math.nan if y is None or self.log and not y > 0 else y for _, y in points]
        self.lines[key].setData(xs, ys)


class RollingPlot(Plot):
    """The last minutes, fed once a second from the hub."""

    def __init__(self, hub, store, items, log=False, unit="", seconds=600):
        super().__init__(log, unit)
        self.hub, self.seconds, self.points = hub, seconds, {}
        self.curves(items)
        for pv, _ in items:
            hub.watch(pv)
            self.points[pv] = deque(store.past(pv, seconds))

    def sample(self, now):
        self.paint_theme()
        for pv, points in self.points.items():
            v = self.hub.value(pv)
            points.append((now, float(v) if v is not None and self.hub.severity(pv) < 3 else math.nan))
            while points and points[0][0] < now - self.seconds:
                points.popleft()
            self.show_points(pv, points)
        self.setXRange(now - self.seconds, now, padding=0)


class Faceplate(W.QDialog):
    """Everything about one channel. Opened by clicking its name or its symbol."""

    def __init__(self, parent, hub, lab, store, c):
        super().__init__(parent)
        self.live, d = [], lab.devices[c.device]
        self.setWindowTitle(nice(c.name))
        self.setMinimumWidth(440)
        v = W.QVBoxLayout(self)
        v.setContentsMargins(16, 14, 16, 16)
        v.setSpacing(10)
        top = W.QHBoxLayout()
        top.addWidget(label(nice(c.name), "title"))
        top.addStretch(1)
        if c.kind in ("supply", "switch", "valve"):
            top.addWidget(self.add(Chip(hub, c.name + ":Status")))
        v.addLayout(top)
        where = " ".join(f"{k} {c.opt[k]}" for k in ("ai", "ao", "di", "do", "channel", "set", "read") if k in c.opt)
        v.addWidget(label(f"{lab.prefix}{c.name}    {c.device} ({d.type}) {where}    server {d.ioc}", "soft"))
        if c.kind not in ("switch", "valve"):
            big = self.add(Chip(hub, c.name, quiet=True) if c.kind == "digital" else Reading(hub, lab.main_pv(c), c.decimals, c.unit, 30))
            v.addWidget(big, 0, Align.AlignRight)
        form = W.QFormLayout()
        if c.kind == "supply":
            form.addRow("Set value, " + c.unit, self.add(Entry(hub, c.name + ":VSet", c.decimals, 0, c.opt["max"], c.unit)))
            form.addRow("", self.steps(hub, c))
            form.addRow(f"Ramp, {c.unit} per s", self.add(Entry(hub, c.name + ":Ramp", c.decimals)))
            if lab.has_current(c):
                form.addRow("Current", self.add(Reading(hub, c.name + ":IMon", 3, "uA" if d.type == "iseg" else "A")))
        elif c.kind == "setting":
            form.addRow("Set value, " + c.unit, self.add(Entry(hub, c.name, c.decimals, c.opt["min"], c.opt["max"], c.unit)))
        if c.kind in ("supply", "switch", "valve"):
            words = ["Off", "On"] if c.kind == "supply" else switch_words(c)
            form.addRow("", self.add(Switch(hub, c.name + ":OnOff", *words)))
        v.addLayout(form)
        if c.conditions:
            v.addWidget(label("Interlock", "heading"))
            self.conditions = Conditions(hub, lab, c)
            for pv, text in self.conditions.each:
                v.addWidget(self.add(ConditionLine(self.conditions, pv, text)))
            v.addWidget(self.add(Why(self.conditions)))
        self.plot = None
        if c.kind not in ("digital", "switch", "valve"):
            self.plot = RollingPlot(hub, store, [(lab.main_pv(c), nice(c.name))], c.kind == "pressure", c.unit)
            self.plot.setMinimumHeight(180)
            v.addWidget(self.plot, 1)

    def add(self, w):
        self.live.append(w)
        return w

    @staticmethod
    def steps(hub, c):
        """Buttons for small changes from the present set value."""
        box = W.QWidget()
        row = W.QHBoxLayout(box)
        row.setContentsMargins(0, 0, 0, 0)
        pv = c.name + ":VSet"
        for step in (-100, -10, -1, 1, 10, 100):
            row.addWidget(button(f"{step:+d}", lambda s=step: hub.value(pv) is not None and hub.command(pv, hub.value(pv) + s)))
        return box

    def refresh(self):
        for w in self.live:
            w.refresh()

    def second(self, now):
        if self.plot:
            self.plot.sample(now)


class ConditionLine(W.QLabel, Live):
    def __init__(self, conditions, pv, text):
        super().__init__()
        self.conditions, self.pv, self.text_ = conditions, pv, text

    def refresh(self):
        met = self.conditions.met(self.pv)
        if self.changed(met):
            self.setText(("\u2713  " if met else "\u2717  ") + self.text_)
            self.setStyleSheet(f"color: {T.ink if met else T.major};")
