"""Change values, wait, average a signal, repeat.

  Scan   one value in steps                      ./lab scan   and the Scan page
  Map    two values, every combination           ./lab map
  Tune   up to six values, looks for the best    ./lab tune   and the Tune page

All of them stop, and put the start values back, if
  - any PV they use becomes INVALID or disconnects,
  - a supply they change is not On (tripped, switched off, offline),
  - a supply does not reach a step within the time it should need plus 10 s,
  - someone stops them.
Every point is written to the CSV file at once, so a crash loses nothing.
"""
import csv
import math
import time
from pathlib import Path


class ScanStopped(Exception):
    pass


class Stepper:
    """What the three have in common. ranges: [(channel name, low, high)]"""
    kind = "scan"

    def __init__(self, lab, ranges, signal, settle=1.0, average=5, folder=Path(".")):
        self.moved = []
        for channel, start, stop in ranges:
            c = lab.channels.get(channel)
            if c is None or c.kind not in ("supply", "setting"):
                raise ValueError(f"'{channel}' is not a supply or a setting.")
            low, high = (0, c.opt["max"]) if c.kind == "supply" else (c.opt["min"], c.opt["max"])
            if not (low <= start <= high and low <= stop <= high):
                raise ValueError(f"{channel} may only be set from {low} to {high} {c.unit}.")
            if c in self.moved:
                raise ValueError(f"{channel} is listed twice.")
            self.moved.append(c)
        d = lab.channels.get(signal)
        if d is None or d.kind not in ("analog", "pressure", "supply"):
            raise ValueError(f"'{signal}' is not a measured number.")
        if not 1 <= average <= 1000 or not 0 <= settle <= 3600:
            raise ValueError("Use 1 to 1000 readings per point and 0 to 3600 s settling.")
        self.lab, self.d, self.settle, self.average = lab, d, settle, average
        self.signal_pv = lab.main_pv(d)
        what = "_".join(c.name.replace(":", "_") for c in self.moved)[:60]
        self.path = Path(folder) / f"{self.kind}_{time.strftime('%Y%m%d_%H%M%S')}_{what}.csv"
        self.cancel = False

    @staticmethod
    def set_pv(c):
        return c.name + (":VSet" if c.kind == "supply" else "")

    def pvs(self):
        """Everything that must be connected."""
        out = [self.signal_pv]
        for c in self.moved:
            out += [self.set_pv(c), self.lab.main_pv(c)]
            if c.kind == "supply":
                out += [c.name + ":Status", c.name + ":Ramp"]
        return out

    def run(self, get, put, on_point=lambda *point: None):
        """get(pv) -> (value, severity); put(pv, value). Blocks until done. Returns the file."""
        self.get, self.put = get, put
        self._check()
        before = [get(self.set_pv(c))[0] for c in self.moved]
        self.path.parent.mkdir(parents=True, exist_ok=True)
        keep = None
        try:
            with open(self.path, "w", newline="", encoding="utf-8") as f:
                self.file, self.csv = f, csv.writer(f)
                self.csv.writerow(["time"] + [f"{c.name} {w} [{c.unit}]" for c in self.moved for w in ("set", "measured")]
                                  + [f"{self.d.name} mean [{self.d.unit}]", "standard error", "readings"])
                keep = self.go(before, on_point)
        finally:
            for c, x in zip(self.moved, keep or before):
                put(self.set_pv(c), x)
        return self.path

    def point(self, values):
        """Go there and measure. Returns (mean, standard error)."""
        for c, x in zip(self.moved, values):
            if self.get(self.set_pv(c))[0] != x:
                self.put(self.set_pv(c), x)
        for c, x in zip(self.moved, values):
            self._arrive(c, x)
        self._wait(self.settle)
        got = []
        for _ in range(self.average):
            got.append(self._check())
            self._wait(0.5)                                      # the PVs update twice a second
        mean = sum(got) / len(got)
        error = math.sqrt(sum((v - mean) ** 2 for v in got) / (len(got) - 1) / len(got)) if len(got) > 1 else 0.0
        both = [f"{v:.6g}" for c, x in zip(self.moved, values) for v in (x, self.get(self.lab.main_pv(c))[0])]
        self.csv.writerow([time.strftime("%Y-%m-%d %H:%M:%S"), *both, f"{mean:.6g}", f"{error:.3g}", len(got)])
        self.file.flush()
        return mean, error

    def _check(self):
        if self.cancel:
            raise ScanStopped("Stopped by the operator.")
        for pv in self.pvs():
            value, severity = self.get(pv)
            if value is None or severity >= 3:
                raise ScanStopped(f"{pv} has no valid data.")
        for c in self.moved:
            if c.kind == "supply" and self.get(c.name + ":Status")[0] not in (1, 2):
                raise ScanStopped(f"{c.name} is not on. Switch it on before scanning.")
        return self.get(self.signal_pv)[0]

    def _wait(self, seconds):
        end = time.time() + seconds
        while time.time() < end:
            self._check()
            time.sleep(min(0.05, max(0.0, end - time.time())))

    def _arrive(self, c, x):
        """Wait for the ramp. The allowed difference is the channel's own tolerance."""
        get, read = self.get, self.lab.main_pv(c)
        if c.kind == "supply":
            near = c.opt.get("tolerance", 0.02 * c.opt["range"])
            limit = abs(get(read)[0] - x) / max(get(c.name + ":Ramp")[0], 1e-9) + 10
        else:
            near, limit = 0.6 * 10.0 ** -c.decimals, 10
        end = time.time() + limit
        self._wait(0.4)                                          # let the state change to Ramping
        while abs(get(read)[0] - x) > near or (c.kind == "supply" and get(c.name + ":Status")[0] != 2):
            if time.time() > end:
                raise ScanStopped(f"{c.name} did not reach {x:g} {c.unit}.")
            self._wait(0.1)


def steps(start, stop, points):
    if not 2 <= points <= 2000:
        raise ValueError("Use 2 to 2000 points.")
    return [start + (stop - start) * i / (points - 1) for i in range(points)]


class Scan(Stepper):
    def __init__(self, lab, channel, signal, start, stop, points, settle=1.0, average=5, folder=Path(".")):
        super().__init__(lab, [(channel, start, stop)], signal, settle, average, folder)
        self.c, self.values = self.moved[0], steps(start, stop, points)

    def go(self, before, on_point):
        for x in self.values:
            on_point(x, *self.point([x]))


class Map(Stepper):
    """on_point(column, row, mean, error). Rows alternate direction, so no long way back is needed."""
    kind = "map"

    def __init__(self, lab, first, second, signal, settle=1.0, average=3, folder=Path(".")):
        """first, second: (channel, start, stop, points)"""
        super().__init__(lab, [first[:3], second[:3]], signal, settle, average, folder)
        self.x, self.y = steps(*first[1:]), steps(*second[1:])

    def go(self, before, on_point):
        for j, y in enumerate(self.y):
            order = range(len(self.x)) if j % 2 == 0 else reversed(range(len(self.x)))
            for i in order:
                on_point(i, j, *self.point([self.x[i], y]))


class Tune(Stepper):
    """Nelder-Mead search inside the given limits. on_point(number, values, mean, error).

    A noisy signal can make a bad point look good. So at the end the start and the best
    point are measured again with more readings, and the best is kept only if it is better by
    more than twice the combined standard error. Otherwise the start values come back.
    It finds a nearby optimum, not necessarily the highest one: try other start values too.
    """
    kind = "tune"

    def __init__(self, lab, ranges, signal, points=60, settle=1.0, average=5, lowest=False, folder=Path(".")):
        if not 1 <= len(ranges) <= 6:
            raise ValueError("Tune from 1 to 6 values together.")
        if any(not low < high for _, low, high in ranges):
            raise ValueError("Each range needs a lower and a higher limit.")
        if not 10 <= points <= 1000:
            raise ValueError("Use 10 to 1000 points.")
        super().__init__(lab, ranges, signal, settle, average, folder)
        self.low, self.high = [r[1] for r in ranges], [r[2] for r in ranges]
        self.points, self.sign, self.result = points, 1 if lowest else -1, ""

    def go(self, before, on_point):
        n, seen = len(self.moved), []

        def measure(u):
            """u: position in units of the range, 0..1. Returns the cost (smaller = better)."""
            if len(seen) >= self.points:
                raise StopIteration
            u = [min(1.0, max(0.0, v)) for v in u]
            x = [round(lo + v * (hi - lo), c.decimals) for v, lo, hi, c in zip(u, self.low, self.high, self.moved)]
            mean, error = self.point(x)
            seen.append((self.sign * mean, x))
            on_point(len(seen), x, mean, error)
            return self.sign * mean, u

        start = [min(hi, max(lo, b)) for b, lo, hi in zip(before, self.low, self.high)]
        u0 = [(b - lo) / (hi - lo) for b, lo, hi in zip(start, self.low, self.high)]
        try:
            simplex = [measure(u0)]
            for i in range(n):
                u = list(u0)
                u[i] += 0.2 if u[i] <= 0.6 else -0.2
                simplex.append(measure(u))
            while max(abs(a - b) for _, u in simplex[1:] for a, b in zip(u, simplex[0][1])) > 0.01:
                simplex.sort()
                worst = simplex[-1]
                centre = [sum(u[i] for _, u in simplex[:-1]) / n for i in range(n)]
                along = lambda t: measure([c + t * (c - w) for c, w in zip(centre, worst[1])])
                new = along(1.0)
                if new[0] < simplex[0][0]:
                    new = min(new, along(2.0))
                elif new[0] >= simplex[-2][0]:
                    new = min(worst, along(0.5 if new[0] < worst[0] else -0.5))
                if new[0] < worst[0]:
                    simplex[-1] = new
                else:                                            # shrink towards the best
                    best = simplex[0][1]
                    simplex[1:] = [measure([(a + b) / 2 for a, b in zip(best, u)]) for _, u in simplex[1:]]
        except StopIteration:
            pass
        best, normal = min(seen)[1], self.average
        self.average = max(10, 2 * normal)
        a, ea = self.point(start)
        b, eb = self.point(best)
        self.average, u = normal, self.d.unit
        better = self.sign * (b - a) < -2 * math.hypot(ea, eb)
        text = ", ".join(f"{c.name.replace(':', ' ')} {x:g} {c.unit}" for c, x in zip(self.moved, best))
        if better:
            self.result = f"Improved from {a:.4g} to {b:.4g} {u} at {text}. These values are set now."
            return best
        self.result = f"No real improvement: {a:.4g} at the start, {b:.4g} {u} at {text}. The start values are back."
        return None
