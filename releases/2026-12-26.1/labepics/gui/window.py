"""The main window: header with STOP, side bar, pages, and the alarm book."""
import json
import math
import signal
import sqlite3
import time

import pyqtgraph as pg
from pyqtgraph.Qt import QtCore, QtGui, QtWidgets as W

from .. import generate
from ..alarms import AlarmBook
from ..hub import Hub
from ..logbook import Logbook, path as logbook_path
from .pages import PAGES, Alarms
from .theme import T, style
from .widgets import Faceplate, button, label, nice

SETTINGS = "screen.json"


class Store:
    """Reads what the logger recorded. Opened read-only for each question."""

    def __init__(self, lab, plan):
        self.path, self.prefix = generate.DATA / f"{plan.mode}.sqlite", lab.prefix

    def past(self, pv, seconds, thin=0):
        if not self.path.exists():
            return []
        try:
            db = sqlite3.connect(f"file:{self.path}?mode=ro", uri=True, timeout=1)
            rows = db.execute("SELECT s.time, s.value, s.severity FROM sample s JOIN pv ON pv.id = s.pv "
                              "WHERE pv.name = ? AND s.time > ? ORDER BY s.time",
                              (self.prefix + pv, time.time() - seconds)).fetchall()
            db.close()
        except sqlite3.Error:
            return []
        if thin and len(rows) > thin:
            # Keep the highest and lowest of each stretch, so short spikes stay visible.
            size, kept = math.ceil(2 * len(rows) / thin), []
            for i in range(0, len(rows), size):
                part = rows[i:i + size]
                good = [r for r in part if r[1] is not None]
                gaps = [r for r in part if r[1] is None or r[2] >= 3][:1]
                kept += sorted({min(good, key=lambda r: r[1]), max(good, key=lambda r: r[1])} | set(gaps)) if good else gaps
            rows = kept
        return [(t, math.nan if v is None or s >= 3 else v) for t, v, s in rows]


class Window(W.QMainWindow):
    def __init__(self, lab, plan):
        super().__init__()
        self.lab, self.plan, self.hub, self.store = lab, plan, Hub(lab.prefix), Store(lab, plan)
        self.book, self.faceplates = AlarmBook(lab, self.hub), {}
        self.logbook = Logbook(logbook_path(plan))
        self.hub.on_command = lambda pv, value: self.log("command", f"{pv} set to {value:g}", pv.rsplit(":", 1)[0] if pv.endswith((":OnOff", ":VSet", ":Ramp")) else pv)
        self.setWindowTitle(lab.title)
        root = W.QWidget()
        root.setObjectName("page")
        self.setCentralWidget(root)
        outer = W.QVBoxLayout(root)
        outer.setContentsMargins(0, 0, 0, 0)
        outer.setSpacing(0)
        outer.addWidget(self.header())
        body = W.QHBoxLayout()
        body.setSpacing(0)
        outer.addLayout(body, 1)
        self.stack = W.QStackedWidget()
        self.pages = [cls(self) for cls in PAGES]
        for p in self.pages:
            self.stack.addWidget(p)
        body.addWidget(self.side())
        body.addWidget(self.stack, 1)
        self.line = label("", "soft")
        self.line.setContentsMargins(14, 4, 14, 6)
        outer.addWidget(self.line)
        self.said = 0
        self.show_page(0)
        self.fast = QtCore.QTimer(self, timeout=self.refresh, interval=200)
        self.slow = QtCore.QTimer(self, timeout=self.second, interval=1000)
        self.fast.start()
        self.slow.start()
        size = QtGui.QGuiApplication.primaryScreen().availableGeometry()
        self.resize(min(1500, size.width()), min(920, size.height()))

    # ------------------------------------------------------------ building --
    def header(self):
        head = W.QWidget()
        head.setObjectName("head")
        row = W.QHBoxLayout(head)
        row.setContentsMargins(14, 9, 12, 9)
        row.setSpacing(12)
        row.addWidget(label(self.lab.title, "title"))
        self.badge = label("REAL HARDWARE" if self.plan.hardware else "SIMULATION")
        row.addWidget(self.badge)
        row.addStretch(1)
        self.iocs = {}
        for i in self.lab.iocs:
            self.hub.watch(f"IOC:{i}:Uptime")
            self.hub.watch(f"IOC:{i}:Stop")
            self.iocs[i] = label(i)
            row.addWidget(self.iocs[i])
        self.release = button("Release STOP", lambda: self.stop_all(0))
        row.addWidget(self.release)
        stop = button("STOP ALL", lambda: self.stop_all(1), "stop")
        stop.setToolTip("All supplies to 0 and switches off, on every server\n(except channels marked 'on_stop: keep').\n"
                        "This is software: it does not replace the emergency stop circuit.")
        row.addWidget(stop)
        return head

    def side(self):
        side = W.QWidget()
        side.setObjectName("side")
        side.setFixedWidth(168)
        col = W.QVBoxLayout(side)
        col.setContentsMargins(8, 12, 8, 10)
        col.setSpacing(3)
        self.nav = []
        for i, p in enumerate(self.pages):
            b = button(p.title, lambda i=i: self.show_page(i), "nav", checkable=True)
            if i < 9:
                b.setShortcut(f"Ctrl+{i + 1}")
                b.setToolTip(f"Ctrl+{i + 1}")
            self.nav.append(b)
            col.addWidget(b)
        col.addStretch(1)
        self.theme_button = button("", self.toggle_theme)
        col.addWidget(self.theme_button)
        self.theme_changed()
        return side

    # ------------------------------------------------------------- actions --
    def show_page(self, i):
        self.stack.setCurrentIndex(i)
        for n, b in enumerate(self.nav):
            b.setChecked(n == i)
        self.pages[i].shown()
        self.pages[i].refresh()

    def open_channel(self, name):
        f = self.faceplates.get(name)
        if f is None:
            f = self.faceplates[name] = Faceplate(self, self.hub, self.lab, self.store, self.lab.channels[name])
        f.refresh()
        f.show()
        f.raise_()

    def stop_all(self, value):
        for i in self.lab.iocs:                              # first the action, then the paperwork
            self.hub.put(f"IOC:{i}:Stop", value)
        self.log("command", "STOP ALL pressed" if value else "STOP ALL released", severity=2 if value else 0)

    def log(self, kind, text, channel="", severity=0):
        try:
            self.logbook.add(kind, text, channel, severity)
        except Exception as e:                               # noqa: BLE001 - control must go on without a logbook
            self.say(f"The logbook cannot be written: {e}", True)

    def say(self, text, bad=False):
        """One line at the bottom of the window, for ten seconds."""
        self.line.setText(text)
        self.line.setStyleSheet(f"color: {T.major if bad else T.ink};")
        self.said = time.time()

    def ask(self, question):
        b = W.QMessageBox.StandardButton
        return W.QMessageBox.question(self, self.lab.title, question, b.Yes | b.Cancel, b.Cancel) == b.Yes

    def toggle_theme(self):
        T.use("light" if T.name == "dark" else "dark")
        W.QApplication.instance().setStyleSheet(style())
        self.theme_changed()
        try:
            generate.DATA.mkdir(parents=True, exist_ok=True)
            (generate.DATA / SETTINGS).write_text(json.dumps({"theme": T.name}))
        except OSError:
            pass                                        # only a convenience

    def theme_changed(self):
        self.theme_button.setText("Light screen" if T.name == "dark" else "Dark screen")
        back, ink = (T.active, T.active_ink) if self.plan.hardware else ("#e8d9a8", "#1b2730")
        self.badge.setStyleSheet(f"background: {back}; color: {ink}; border-radius: 4px; padding: 3px 9px; font-weight: 700;")

    def closeEvent(self, event):
        """A scan or procedure lives in this window: end it properly instead of cutting it off."""
        busy = [p for p in self.pages if hasattr(p, "halt") and p.halt.isEnabled()]
        if busy and not self.ask(f"{busy[0].title} is still running. Stop it and close the window?"):
            event.ignore()
            return
        for p in busy:
            p.stop()
        end = time.time() + 30
        while any(p.halt.isEnabled() for p in busy) and time.time() < end:
            W.QApplication.processEvents()
            time.sleep(0.05)
        event.accept()

    # ------------------------------------------------------------- running --
    def refresh(self):
        self.stack.currentWidget().refresh()
        for f in self.faceplates.values():
            if f.isVisible():
                f.refresh()
        stopped = False
        for i, w in self.iocs.items():
            alive = self.hub.severity(f"IOC:{i}:Uptime") < 4
            halted = bool(self.hub.value(f"IOC:{i}:Stop"))
            stopped |= halted
            text = f"{i}: " + ("STOP" if halted else "running" if alive else "no connection")
            colour = T.soft if alive and not halted else T.major
            if (w.text(), w.property("c")) != (text, colour):
                w.setText(text)
                w.setProperty("c", colour)
                w.setStyleSheet(f"color: {colour};" + ("" if colour == T.soft else "font-weight: 700;"))
        self.release.setVisible(stopped)
        n = len(self.book.active())
        page = next(i for i, p in enumerate(self.pages) if isinstance(p, Alarms))
        text = f"Alarms ({n})" if n else "Alarms"
        if self.nav[page].text() != text:
            self.nav[page].setText(text)
            self.nav[page].setShortcut(f"Ctrl+{page + 1}")          # setText clears it
            self.nav[page].setStyleSheet(f"#nav:!checked {{ color: {T.major}; font-weight: 700; }}" if n else "")

    def second(self):
        now = time.time()
        worst = max((e[2] for e in self.book.update(now)), default=0)
        alarms = next(p for p in self.pages if isinstance(p, Alarms))
        if worst >= 2 and alarms.sound.isChecked():
            W.QApplication.beep()
        for p in self.pages:
            p.second(now)
        for f in self.faceplates.values():
            if f.isVisible():
                f.second(now)
        if self.said and now - self.said > 10:
            self.said = 0
            self.line.setText("")


def run(lab, plan):
    app = pg.mkQApp(lab.title)
    app.setStyle("Fusion")
    try:
        T.use(json.loads((generate.DATA / SETTINGS).read_text())["theme"])
    except (OSError, ValueError, KeyError):
        pass
    app.setStyleSheet(style())
    pg.setConfigOptions(antialias=True)
    window = Window(lab, plan)
    window.show()
    # Ctrl-C closes the window properly, so that "./lab demo" can stop what it started.
    for sig in (signal.SIGINT, signal.SIGTERM):
        signal.signal(sig, lambda *_: app.quit())
    return app.exec() if hasattr(app, "exec") else app.exec_()
