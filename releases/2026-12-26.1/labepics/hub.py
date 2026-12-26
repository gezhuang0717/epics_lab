"""All PVs of one program: newest value, severity and text by short name (without prefix).

EPICS calls _value and _connection from its own threads; each only replaces one tuple, so
the screen, the web page and the scan can read at any time without locks.
"""
import math
import time

import epics

NOTHING = (None, 4, "")            # value, severity (4 = not connected), text


class Hub:
    def __init__(self, prefix):
        self.prefix, self.pvs, self.now = prefix, {}, {}
        self.on_command = lambda pv, value: None           # the screen writes these into the logbook

    def watch(self, name):
        if name not in self.pvs:
            self.now[name] = NOTHING
            self.pvs[name] = epics.PV(self.prefix + name, form="ctrl", auto_monitor=True,
                                      callback=self._value, connection_callback=self._connection)
        return name

    def _value(self, pvname=None, value=None, severity=0, char_value="", **_):
        self.now[pvname[len(self.prefix):]] = (value, severity or 0, char_value or "")

    def _connection(self, pvname=None, conn=None, **_):
        if not conn:
            self.now[pvname[len(self.prefix):]] = NOTHING

    def value(self, name):
        return self.now[name][0]

    def severity(self, name):
        return self.now[name][1]

    def text(self, name):
        return self.now[name][2]

    def pair(self, name):
        return self.now[name][:2]

    def number(self, name, decimals, unit):
        return show_number(self.value(name), decimals, unit)

    def put(self, name, value):
        if self.pvs[name].connected:
            self.pvs[name].put(value, wait=False)

    def command(self, name, value):
        """A value a person has typed or clicked (put is for programs)."""
        self.put(name, value)
        self.on_command(name, value)

    def writable(self, name):
        p = self.pvs[name]
        return bool(p.connected and p.write_access)

    def wait(self, names, seconds=5):
        """Names that are still missing after the given time."""
        end = time.time() + seconds
        for n in names:
            self.watch(n)
        while time.time() < end and any(self.now[n][0] is None for n in names):
            time.sleep(0.05)
        return [n for n in names if self.now[n][0] is None]


def show_number(value, decimals, unit):
    if value is None or (isinstance(value, float) and math.isnan(value)):
        return "no data"
    if unit == "mbar":
        return f"{value:.1e} mbar"
    return f"{value:,.{decimals}f} {unit}".replace(",", "\u2009").strip()
