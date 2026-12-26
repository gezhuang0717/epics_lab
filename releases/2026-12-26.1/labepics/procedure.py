"""Procedures: fixed lists of steps from mylab.yaml, carried out one after the other.

  procedures:
    High voltage up:
      steps:
        - ask: "Is nobody inside the cage?"        waits for a person's OK
        - wait: "Pressure:Trap < 1e-5"             up to "within" seconds (default 600)
          within: 1800
        - on: [HV:Einzel, HV:Mirror1]              and waits until each reports On
        - set: {HV:Einzel: 850, HV:Mirror1: 3000}  and waits until each has arrived
        - climb: {channel: HV:MCP, to: 1800, step: 100, hold: 30}
        - pause: 5
        - off: [Pump:Source]
      if_it_fails:                                 done after any failure or Stop
        - off: [HV:Einzel, HV:Mirror1]

A procedure uses the same commands as an operator, so limits, ramps and interlocks apply.
It stops when a step fails or when any output it has switched on is no longer on.
"""
import time

from .model import CONDITION

STATES = {"supply": (1, 2), "switch": (1,), "valve": (1,)}       # "on" values of :Status
DOWN = {"supply": (0, 3), "switch": (0, 4), "valve": (0, 4)}     # off or tripped


class Failed(Exception):
    pass


def describe(step):
    word = next(k for k in step if k != "within")
    v = step[word]
    nice = lambda n: n.replace(":", " ")
    if word == "climb":
        return f"Raise {nice(v['channel'])} to {v['to']:g} in steps of {v['step']:g}, {v['hold']:g} s each"
    if word == "set":
        return "Set " + ", ".join(f"{nice(k)} to {x:g}" for k, x in v.items())
    if word in ("on", "off"):
        return f"Switch {word}: " + ", ".join(map(nice, v))
    return {"ask": f"{v}", "wait": f"Wait for {v}", "pause": f"Wait {v} s"}[word]


class Procedure:
    def __init__(self, lab, name, get, put, ask, tell=lambda i, state, text="": None):
        """get(pv) -> (value, severity); put(pv, value); ask(text) -> bool, may block;
        tell(step number, "running" | "done" | "failed" | "cleanup", text)"""
        self.lab, self.name, self.get, self.put, self.ask, self.tell = lab, name, get, put, ask, tell
        self.steps, self.rescue = lab.procedures[name]["steps"], lab.procedures[name].get("if_it_fails", [])
        self.mine, self.cancel, self.guard = set(), False, True

    def pvs(self):
        """Everything that must be connected before starting."""
        out = []
        for step in self.steps + self.rescue:
            for name in names(step):
                c = self.lab.channels[name]
                out += [self.lab.main_pv(c)]
                if c.kind in STATES:
                    out += [name + ":OnOff", name + ":Status"]
                if c.kind == "supply":
                    out += [name + ":VSet", name + ":Ramp"]
                if c.kind == "setting":
                    out += [name]
        return list(dict.fromkeys(out))

    def run(self):
        """Blocks until done. Raises Failed with a sentence for the operator."""
        i = 0
        try:
            for i, step in enumerate(self.steps):
                self.tell(i, "running")
                self.check()
                self.do(step)
                self.tell(i, "done")
        except Failed as e:
            self.tell(i, "failed", str(e))
            self.guard = False
            for step in self.rescue:
                self.tell(i, "cleanup", describe(step))
                try:
                    self.do(step)
                except Failed as second:                  # carry on: later steps may still help
                    self.tell(i, "cleanup", f"Could not finish '{describe(step)}': {second}")
            raise

    def check(self):
        if not self.guard:
            return
        if self.cancel:
            raise Failed("Stopped by the operator.")
        for name in self.mine:
            c = self.lab.channels[name]
            value, severity = self.get(name + ":Status")
            if value not in STATES[c.kind] or severity >= 3:
                raise Failed(f"{name.replace(':', ' ')} is no longer on. See the Alarms page.")

    def until(self, test, seconds, problem):
        end = time.time() + seconds
        while not test():
            self.check()
            if time.time() > end:
                raise Failed(problem)
            time.sleep(0.1)

    def do(self, step):
        word = next(k for k in step if k != "within")
        v = step[word]
        if word == "ask":
            if not self.ask(v):
                raise Failed("The question was answered with No.")
        elif word == "pause":
            end = time.time() + v
            self.until(lambda: time.time() >= end, v + 1, "")
        elif word == "wait":
            name, op, number = CONDITION.match(v).groups()
            pv = self.lab.main_pv(self.lab.channels[name])
            compare = {"<": lambda a, b: a < b, ">": lambda a, b: a > b, "<=": lambda a, b: a <= b,
                       ">=": lambda a, b: a >= b, "==": lambda a, b: a == b}[op]

            def met():
                value, severity = self.get(pv)
                return value is not None and severity < 3 and compare(value, float(number))
            self.until(met, step.get("within", 600), f"'{v}' was not reached in {step.get('within', 600):g} s.")
        elif word == "on":
            for name in v:
                self.put(name + ":OnOff", 1)
                good = STATES[self.lab.channels[name].kind]
                self.until(lambda: self.get(name + ":Status")[0] in good, 15,
                           f"{name.replace(':', ' ')} did not switch on. Look at its interlocks.")
                self.mine.add(name)
        elif word == "off":
            for name in v:
                self.mine.discard(name)
                self.put(name + ":OnOff", 0)
            for name in v:
                ramp = 0
                if self.lab.channels[name].kind == "supply":
                    ramp = (self.get(name + ":VMon")[0] or 0) / max(self.get(name + ":Ramp")[0] or 1, 1e-9)
                self.until(lambda: self.get(name + ":Status")[0] in DOWN[self.lab.channels[name].kind], ramp + 20,
                           f"{name.replace(':', ' ')} did not switch off.")
        elif word == "set":
            for name, x in v.items():
                self.put(name + (":VSet" if self.lab.channels[name].kind == "supply" else ""), x)
            for name, x in v.items():
                self.arrive(name, x)
        elif word == "climb":
            name, x = v["channel"], self.get(v["channel"] + ":VMon")[0] or 0
            while x < v["to"]:
                x = min(v["to"], x + v["step"])
                self.put(name + ":VSet", x)
                self.arrive(name, x)
                self.do({"pause": v["hold"]})

    def arrive(self, name, x):
        c = self.lab.channels[name]
        if c.kind == "supply":
            if self.get(name + ":OnOff")[0] != 1:
                return                                    # off: the value is stored, nothing moves
            near = c.opt.get("tolerance", 0.02 * c.opt["range"])
            seconds = abs((self.get(name + ":VMon")[0] or 0) - x) / max(self.get(name + ":Ramp")[0] or 1, 1e-9) + 15
            time.sleep(0.4)                               # let the state change to Ramping

            def there():
                state = self.get(name + ":Status")[0]
                if state not in STATES["supply"]:
                    raise Failed(f"{name.replace(':', ' ')} is no longer on. See the Alarms page.")
                return state == 2 and abs(self.get(name + ":VMon")[0] - x) <= near
            self.until(there, seconds,
                       f"{name.replace(':', ' ')} did not reach {x:g} {c.unit}.")
        else:
            near = 0.6 * 10.0 ** -c.decimals
            self.until(lambda: self.get(self.lab.main_pv(c))[0] is not None and abs(self.get(self.lab.main_pv(c))[0] - x) <= near,
                       10, f"{name.replace(':', ' ')} did not accept {x:g} {c.unit}.")


def names(step):
    """Channels one step uses."""
    word = next(k for k in step if k != "within")
    v = step[word]
    if word == "wait":
        return [CONDITION.match(v)[1]]
    return list(v) if word in ("on", "off", "set") else [v["channel"]] if word == "climb" else []


def check(lab, bad):
    """Problems in the procedures section, in the same words as the rest of mylab.yaml."""
    number = lambda x: isinstance(x, (int, float)) and not isinstance(x, bool)
    for title, p in lab.procedures.items():
        if not isinstance(p, dict) or not isinstance(p.get("steps"), list) or not p["steps"] or set(p) - {"steps", "if_it_fails"}:
            bad.append(f"procedure '{title}': write it as steps: [...] and, if you like, if_it_fails: [...].")
            continue
        for step in p["steps"] + (p.get("if_it_fails") or []):
            where = f"procedure '{title}'"
            if isinstance(step, dict):                    # YAML reads a bare on/off as true/false
                for old, new in ((True, "on"), (False, "off")):
                    if old in step:
                        step[new] = step.pop(old)
            words = [k for k in step if k != "within"] if isinstance(step, dict) else []
            if len(words) != 1 or words[0] not in ("ask", "wait", "on", "off", "set", "climb", "pause"):
                bad.append(f"{where}: each step needs exactly one of ask, wait, on, off, set, climb, pause (found {step}).")
                continue
            word, v = words[0], step[words[0]]
            if "within" in step and (word != "wait" or not number(step["within"]) or step["within"] <= 0):
                bad.append(f"{where}: 'within' belongs to a wait step and is a number of seconds.")
            if word == "ask" and not isinstance(v, str) or word == "pause" and not (number(v) and v >= 0):
                bad.append(f"{where}: {word} needs {'a text' if word == 'ask' else 'a number of seconds'}.")
                continue
            if word == "wait" and not CONDITION.match(str(v)):
                bad.append(f"{where}: cannot read '{v}'. Write it like: Pressure:Trap < 1e-5")
                continue
            if word in ("on", "off") and not isinstance(v, list) or word in ("set", "climb") and not isinstance(v, dict):
                bad.append(f"{where}: {word} needs {'a list in [ ]' if word in ('on', 'off') else 'values in { }'}.")
                continue
            if word == "climb" and (set(v) != {"channel", "to", "step", "hold"} or not all(number(v[k]) for k in ("to", "step", "hold"))
                                    or v["step"] <= 0 or v["hold"] < 0):
                bad.append(f"{where}: climb needs channel, to, step and hold, e.g. {{channel: HV:MCP, to: 1800, step: 100, hold: 30}}.")
                continue
            kinds = {"on": STATES, "off": STATES, "set": ("supply", "setting"), "climb": ("supply",)}.get(word)
            for name in names(step):
                c = lab.channels.get(name)
                if c is None:
                    bad.append(f"{where}: '{name}' is not a channel in this file.")
                elif kinds and c.kind not in kinds:
                    bad.append(f"{where}: {name} is a {c.kind}; '{word}' does not work with it.")
                elif word in ("set", "climb"):
                    x = v[name] if word == "set" else v["to"]
                    low, high = (0, c.opt["max"]) if c.kind == "supply" else (c.opt["min"], c.opt["max"])
                    if not number(x) or not low <= x <= high:
                        bad.append(f"{where}: {name} may only be set from {low} to {high} {c.unit}.")
