"""Present state of every channel in words, a list of changes, and advice. Used by the
screen and by the watcher (which writes the logbook and sends alerts)."""
import time


class AlarmBook:
    def __init__(self, lab, hub):
        self.lab, self.hub = lab, hub
        self.state, self.events, self.told, self.started = {}, [], {}, time.time()
        for c in lab.channels.values():
            hub.watch(self.pv(c))
            if c.kind == "supply":
                hub.watch(c.name + ":Deviation")
            for i in range(len(c.conditions)):
                hub.watch(f"{c.name}:Ilk{i + 1}")

    def pv(self, c):
        return c.name + ":Status" if c.kind in ("supply", "switch", "valve") else self.lab.main_pv(c)

    def update(self, now):
        """Once a second. Returns the new events, newest last: (time, channel, severity, text)."""
        fresh = []
        for c in self.lab.channels.values():
            pv = self.pv(c)
            severity = self.hub.severity(pv)
            words = pv.endswith(":Status") or c.kind == "digital"
            text = self.hub.text(pv) if words and severity < 4 else \
                ("back to normal", "warning", "alarm", "no valid data", "no connection to the server")[severity]
            if c.kind == "supply" and (self.hub.value(c.name + ":Deviation") or 0) > 3 and severity < 3:
                severity, text = 2, "measured value does not follow the set value"
            old = self.state.get(c.name)
            if old and old[:2] == (severity, text):
                continue
            self.state[c.name] = (severity, text, now)
            # Skip the picture at start-up; report every change after it.
            if text in ("Ramping", "Moving"):
                continue
            repeated, self.told[c.name] = self.told.get(c.name) == text, text     # e.g. every step of a scan
            if old and now - self.started > 4 and not repeated:
                fresh.append((now, c.name, severity, text))
        for e in fresh:
            self.events.insert(0, e)
        del self.events[2000:]
        return fresh

    def active(self):
        return [(n, *s) for n, s in self.state.items() if s[0]]

    def advice(self, name):
        """One helpful sentence for an active alarm."""
        c = self.lab.channels[name]
        severity, text, _ = self.state[name]
        d = self.lab.devices[c.device]
        if severity == 4:
            return f"Server '{d.ioc}' is not running. Run ./lab status, then ./lab start."
        if text == "Tripped":
            missing = [x.text for i, x in enumerate(c.conditions) if self.hub.now.get(f"{name}:Ilk{i + 1}", (1, 0, ""))[0] != 1]
            return f"Interlock: needs {missing[0]}." if missing else "The interlock is clear now. Switch it on again."
        if severity == 3 or text == "Offline":
            if c.kind == "pressure":
                return f"Gauge off, unplugged or out of range? If not, check {c.device} at {d.address}."
            return f"No answer from {c.device} ({d.address}). Check power and network cable."
        if text == "Fault":
            return "The valve did not reach its end switch in time. Check compressed air and switches."
        if "does not follow" in text:
            return "Check cable, current limit and sparking."
        return "Outside the limits set in mylab.yaml."
