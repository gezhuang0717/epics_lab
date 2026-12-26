"""Draws the beamline from the 'beamline' list in mylab.yaml, with live values.

All sizes are in a drawing 400 units high; paintEvent scales it to the window. Every
symbol registers its rectangle in self.hot, so a click opens that channel.
"""
from pyqtgraph.Qt import QtCore, QtGui, QtWidgets as W

from ..hub import show_number
from .theme import T
from .widgets import nice

QC, QP, QR = QtGui.QColor, QtCore.QPointF, QtCore.QRectF
CENTER = QtCore.Qt.AlignmentFlag.AlignCenter
HEIGHT, AXIS = 372, 190
SLOT = 104                  # width of one electrode inside a chamber


class Synoptic(W.QWidget):
    def __init__(self, lab, hub, open_channel):
        super().__init__()
        self.lab, self.hub, self.open_channel, self.hot = lab, hub, open_channel, []
        self.parts = lab.beamline or self.automatic()
        for part in self.parts:
            for name in self.names(part):
                c = lab.channels[name]
                hub.watch(lab.main_pv(c))
                if c.kind in ("supply", "switch", "valve"):
                    hub.watch(name + ":Status")
        self.total = sum(self.width_of(p) for p in self.parts) + 30 * (len(self.parts) - 1)
        self.setMinimumHeight(260)
        self.setMouseTracking(True)

    def automatic(self):
        """Without a 'beamline' list: one chamber per pressure, supplies in the last one."""
        kind = lambda k: [c.name for c in self.lab.channels.values() if c.kind == k]
        parts = [{"draw": "chamber", "name": nice(p).replace("Pressure ", ""), "pressure": p} for p in kind("pressure")[:4]]
        if parts and kind("supply"):
            parts[-1]["inside"] = kind("supply")[:4]
        return parts + [{"draw": "valve", "channel": v} for v in kind("valve")[:2]]

    @staticmethod
    def names(part):
        out = []
        for key, value in part.items():
            if key not in ("draw", "name"):
                out += value if isinstance(value, list) else [value]
        return out

    @staticmethod
    def width_of(part):
        return {"lens": 96, "valve": 84, "detector": 104}.get(part["draw"], max(140, 30 + SLOT * len(part.get("inside", []))))

    def refresh(self):
        self.update()

    # -------------------------------------------------------------- mouse --
    def at(self, event):
        p = event.position() if hasattr(event, "position") else event.localPos()
        p = QP((p.x() - self.dx) / self.scale, (p.y() - self.dy) / self.scale)
        return next((n for r, n in reversed(self.hot) if r.contains(p)), None)

    def mousePressEvent(self, event):
        name = self.at(event)
        if name:
            self.open_channel(name)

    def mouseMoveEvent(self, event):
        name = self.at(event)
        shape = QtCore.Qt.CursorShape
        self.setCursor(shape.PointingHandCursor if name else shape.ArrowCursor)
        self.setToolTip(f"{nice(name)} - click for details" if name else "")

    # ------------------------------------------------------------ drawing --
    scale, dx, dy = 1.0, 0.0, 0.0

    def paintEvent(self, _):
        g = QtGui.QPainter(self)
        g.setRenderHint(QtGui.QPainter.RenderHint.Antialiasing)
        self.scale = min(self.width() / (self.total + 24), self.height() / HEIGHT)
        self.dx = (self.width() - self.total * self.scale) / 2
        self.dy = (self.height() - HEIGHT * self.scale) / 2
        g.translate(self.dx, self.dy)
        g.scale(self.scale, self.scale)
        self.g, self.hot = g, []
        x, places = 0.0, []
        for part in self.parts:
            w = self.width_of(part)
            places.append((x, w, part))
            x += w + 30
        for (x1, w1, _), (x2, _, _) in zip(places, places[1:]):          # pipes between parts
            self.box(QR(x1 + w1 - 6, AXIS - 15, x2 - x1 - w1 + 12, 30), T.panel, T.soft, 0)
        for x, w, part in places:
            if part["draw"] in ("source", "chamber"):
                self.vessel(x, w, part)
        self.beam(places)
        for x, w, part in places:
            getattr(self, "draw_" + part["draw"])(x, w, part)
        g.end()

    def box(self, r, fill, line, radius=6, width=1.4):
        self.g.setPen(QtGui.QPen(QC(line), width))
        self.g.setBrush(QC(fill))
        self.g.drawRoundedRect(r, radius, radius)

    def text(self, r, s, colour=None, size=12, bold=False):
        f = QtGui.QFont(self.font())
        f.setPixelSize(size)
        f.setBold(bold)
        self.g.setFont(f)
        self.g.setPen(QC(colour or T.ink))
        self.g.drawText(r, CENTER, s)

    def state(self, name):
        """(colour, state text) of an output."""
        pv = name + ":Status"
        s, v = self.hub.severity(pv), self.hub.value(pv)
        if s:
            return T.severity(s), self.hub.text(pv) if s < 4 else "No IOC"
        return (T.active if v else T.line), self.hub.text(pv)

    def measured(self, name):
        c = self.lab.channels[name]
        pv = self.lab.main_pv(c)
        s = self.hub.severity(pv)
        return (show_number(self.hub.value(pv), 0 if c.kind == "supply" else c.decimals, c.unit) if s < 3 else "no valid data"), s

    def beam(self, places):
        """Solid while the way is open, dashed behind the first closed valve."""
        stop = next((x for x, _, p in places if p["draw"] == "valve" and self.hub.value(p["channel"] + ":Status") != 1), None)
        first, last = places[0][0] + 24, places[-1][0] + places[-1][1] - 30
        cut = last if stop is None else stop + 20
        self.g.setPen(QtGui.QPen(QC(T.active), 2.2))
        self.g.drawLine(QP(first, AXIS), QP(cut, AXIS))
        if cut < last:
            self.g.setPen(QtGui.QPen(QC(T.soft), 1.6, QtCore.Qt.PenStyle.DashLine))
            self.g.drawLine(QP(cut, AXIS), QP(last, AXIS))

    def vessel(self, x, w, part):
        s = self.hub.severity(part["pressure"]) if "pressure" in part else 0
        for fx in (x - 5, x + w - 5):                                      # end flanges
            self.box(QR(fx, AXIS - 74, 10, 148), T.raised, T.soft, 2)
        self.box(QR(x, AXIS - 64, w, 128), T.panel, T.severity(s) if s else T.soft, 5, 2.2 if s else 1.4)

    def heading(self, x, w, part):
        self.text(QR(x - 20, 16, w + 40, 20), part.get("name", ""), bold=True, size=14)
        if "pressure" in part:
            value, s = self.measured(part["pressure"])
            self.text(QR(x - 20, 38, w + 40, 24), value, T.severity(s), 16, True)
            # a short gauge stub on the vessel
            self.g.setPen(QtGui.QPen(QC(T.soft), 1.4))
            self.g.drawLine(QP(x + w / 2, 66), QP(x + w / 2, AXIS - 64))
            self.box(QR(x + w / 2 - 9, 66, 18, 16), T.raised, T.severity(s) if s else T.soft, 3)
            self.hot.append((QR(x, 34, w, 60), part["pressure"]))

    def draw_chamber(self, x, w, part):
        self.heading(x, w, part)
        inside = part.get("inside", [])
        for i, name in enumerate(inside):
            cx = x + w / 2 + (i - (len(inside) - 1) / 2) * SLOT
            if self.lab.channels[name].kind == "switch":
                self.rods(cx, name)
            else:
                self.plates(cx, name)
        if "pump" in part:
            self.pump(x + w / 2, part["pump"])

    def draw_source(self, x, w, part):
        self.draw_chamber(x, w, part)
        self.g.setBrush(QC(T.active))
        self.g.setPen(QtCore.Qt.PenStyle.NoPen)
        self.g.drawEllipse(QP(x + 24, AXIS), 6, 6)

    def caption(self, cx, y, name, width=SLOT):
        value, s = self.measured(name)
        self.text(QR(cx - width / 2, y, width, 15), nice(name).split(" ", 1)[-1], T.soft, 11)
        if self.lab.channels[name].kind == "supply":
            self.text(QR(cx - width / 2, y + 14, width, 16), value, T.severity(s), 12, True)

    def plates(self, cx, name):
        """An electrode: one plate above, one below the beam."""
        colour, _ = self.state(name)
        for y in (AXIS - 34, AXIS + 14):
            self.box(QR(cx - 30, y, 60, 20 if y < AXIS else 12), colour, T.soft, 3)
        self.caption(cx, AXIS + 28, name)
        self.hot.append((QR(cx - SLOT / 2, AXIS - 40, SLOT, 100), name))

    def rods(self, cx, name):
        """An RF quadrupole: two rods and a sine."""
        colour, text = self.state(name)
        for y in (AXIS - 32, AXIS + 16):
            self.box(QR(cx - 46, y, 92, 14), colour, T.soft, 6)
        path = QtGui.QPainterPath(QP(cx - 14, AXIS - 46))
        path.cubicTo(QP(cx - 6, AXIS - 62), QP(cx - 4, AXIS - 62), QP(cx, AXIS - 46))
        path.cubicTo(QP(cx + 4, AXIS - 32), QP(cx + 6, AXIS - 32), QP(cx + 14, AXIS - 46))
        self.g.setBrush(QtCore.Qt.BrushStyle.NoBrush)
        self.g.setPen(QtGui.QPen(QC(T.soft), 1.8))
        self.g.drawPath(path)
        self.text(QR(cx - 52, AXIS + 34, 104, 18), "RF " + text.lower(), T.ink, 12, True)
        self.hot.append((QR(cx - 52, AXIS - 60, 104, 120), name))

    def pump(self, cx, name):
        colour, text = self.state(name)
        self.box(QR(cx - 13, AXIS + 64, 26, 22), T.panel, T.soft, 0)
        self.g.setPen(QtGui.QPen(QC(T.soft), 1.4))
        self.g.setBrush(QC(colour))
        self.g.drawEllipse(QP(cx, AXIS + 108), 23, 23)
        # standard pump symbol: two converging lines
        self.g.setPen(QtGui.QPen(QC(T.active_ink if colour != T.line else T.soft), 1.8))
        self.g.drawLine(QP(cx - 19, AXIS + 96), QP(cx - 7, AXIS + 129))
        self.g.drawLine(QP(cx + 19, AXIS + 96), QP(cx + 7, AXIS + 129))
        self.text(QR(cx - 70, AXIS + 134, 140, 18), f"Pump {text.lower()}", T.severity(self.hub.severity(name + ":Status")), 12)
        self.hot.append((QR(cx - 30, AXIS + 64, 60, 90), name))

    def draw_lens(self, x, w, part):
        name, cx = part["channel"], x + w / 2
        colour, text = self.state(name)
        self.box(QR(x, AXIS - 50, w, 100), T.panel, T.soft, 4)
        for i, tall in ((-1, 0), (0, 1), (1, 0)):
            fill = colour if tall else T.raised
            for y in (AXIS - 40, AXIS + 14):
                self.box(QR(cx + i * 26 - 9, y, 18, 26), fill, T.soft, 2)
        self.text(QR(x - 20, 60, w + 40, 20), part.get("name", nice(name)), bold=True, size=14)
        value, s = self.measured(name)
        self.text(QR(x - 20, AXIS + 56, w + 40, 18), value, T.severity(s), 13, True)
        self.text(QR(x - 20, AXIS + 74, w + 40, 16), text, T.severity(self.hub.severity(name + ":Status")), 11)
        self.hot.append((QR(x, AXIS - 50, w, 142), name))

    def draw_valve(self, x, w, part):
        name, cx = part["channel"], x + w / 2
        colour, text = self.state(name)
        self.g.setPen(QtGui.QPen(QC(T.soft), 1.6))
        self.g.setBrush(QC(colour))
        for side in (-1, 1):
            self.g.drawPolygon(QtGui.QPolygonF([QP(cx, AXIS), QP(cx + side * 34, AXIS - 27), QP(cx + side * 34, AXIS + 27)]))
        self.g.drawLine(QP(cx, AXIS), QP(cx, AXIS - 42))
        self.box(QR(cx - 15, AXIS - 62, 30, 20), T.raised, T.soft, 3)       # actuator
        self.text(QR(x - 24, 84, w + 48, 20), part.get("name", nice(name)), bold=True, size=14)
        self.text(QR(x - 20, AXIS + 34, w + 40, 18), text, T.severity(self.hub.severity(name + ":Status")), 13, True)
        self.hot.append((QR(x, AXIS - 64, w, 120), name))

    def draw_detector(self, x, w, part):
        name, cx = part["channel"], x + w / 2
        colour, _ = self.state(name)
        self.box(QR(x, AXIS - 50, w, 100), T.panel, T.soft, 4)
        for i in range(3):
            self.box(QR(cx - 18 + i * 14, AXIS - 34, 8, 68), colour if i < 2 else T.raised, T.soft, 1)
        self.text(QR(x - 20, 60, w + 40, 20), part.get("name", nice(name)), bold=True, size=14)
        value, s = self.measured(name)
        self.text(QR(x - 20, AXIS + 56, w + 40, 18), value, T.severity(s), 13, True)
        self.hot.append((QR(x, AXIS - 50, w, 126), name))
        if "signal" in part:
            value, s = self.measured(part["signal"])
            self.text(QR(x - 20, AXIS + 82, w + 40, 24), value, T.severity(s), 17, True)
            self.text(QR(x - 20, AXIS + 106, w + 40, 16), "signal", T.soft, 11)
            self.hot.append((QR(x - 10, AXIS + 80, w + 20, 44), part["signal"]))
