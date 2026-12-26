"""The ./lab command."""
import argparse
import getpass
import os
import signal
import socket
import subprocess
import sys
import time
from pathlib import Path

from . import generate, logbook, logger, model

ROOT = generate.ROOT


def ioc_program():
    found = sorted((ROOT / "ioc" / "bin").glob("*/labIoc"))
    if not found:
        sys.exit("The EPICS program is not built yet. Run ./install.sh first.")
    return found[0]


class Runner:
    """Starts and stops this lab's own processes, remembered in build/<mode>/run/."""

    def __init__(self, lab, plan):
        self.lab, self.plan = lab, plan
        self.run = plan.dir / "run"
        self.data = generate.DATA / f"{plan.mode}.sqlite"

    def env(self):
        # EPICS clients look for the small helper program caRepeater on the PATH.
        tools = os.pathsep.join(str(p) for p in (ROOT / "support" / "base" / "bin").glob("*"))
        return {**os.environ, **self.plan.client_env(), "PYTHONPATH": str(ROOT),
                "PATH": tools + os.pathsep + os.environ.get("PATH", "")}

    def jobs(self):
        me = [sys.executable, "-m", "labepics", "--config", os.environ["LAB_CONFIG"]]
        if self.plan.hardware:
            me.append("--hardware")
        else:
            yield "simulator", me + ["_simulator"]
        for ioc in self.lab.iocs:
            yield ioc, [str(ioc_program()), "-S", str(self.plan.dir / ioc / "st.cmd")]
        yield "logger", me + ["_logger"]
        yield "watcher", me + ["_watcher"]
        if self.lab.web:
            yield "web", me + ["_web"]

    def pid(self, name):
        """Process number if it is still running and still ours."""
        try:
            number, command = (self.run / f"{name}.pid").read_text().split("\n", 1)
        except (OSError, ValueError):
            return None
        shown = subprocess.run(["ps", "-ww", "-p", number, "-o", "stat=,command="], capture_output=True, text=True).stdout
        return int(number) if command.strip() in shown and not shown.startswith("Z") else None

    def start(self, only=None):
        self.run.mkdir(parents=True, exist_ok=True)
        generate.DATA.mkdir(parents=True, exist_ok=True)
        for name, command in self.jobs():
            if only and name not in only or self.pid(name):
                continue
            log = open(self.run / f"{name}.log", "ab")
            p = subprocess.Popen(command, stdin=subprocess.DEVNULL, stdout=log, stderr=log,
                                 env=self.env(), cwd=ROOT, start_new_session=True)
            (self.run / f"{name}.pid").write_text(f"{p.pid}\n{' '.join(command)}")
            if name == "simulator":
                self.wait_port(self.plan.sim_control)

    @staticmethod
    def wait_port(port):
        for _ in range(100):
            try:
                socket.create_connection(("127.0.0.1", port), 0.2).close()
                return
            except OSError:
                time.sleep(0.1)
        sys.exit(f"The simulator did not start (port {port}). See build/sim/run/simulator.log")

    def stop(self, only=None):
        for name, _ in reversed(list(self.jobs())):
            pid = self.pid(name)
            if only and name not in only or not pid:
                continue
            os.kill(pid, signal.SIGTERM)
            for _ in range(50):
                if not self.pid(name):
                    break
                time.sleep(0.1)
            else:
                os.kill(pid, signal.SIGKILL)

    def problems(self):
        """Lines from an IOC log that mean its set-up is wrong."""
        out = []
        for ioc in self.lab.iocs:
            path = self.run / f"{ioc}.log"
            if path.exists():
                text = path.read_text(errors="replace").rsplit("dbLoadDatabase(", 1)[-1]
                out += [f"{ioc}: {line.strip()}" for line in text.splitlines()
                        # dbrestore reports "no saved settings yet" at the very first start
                        if "dbrestore" not in line
                        and any(w in line for w in ("ERROR", "failed", "not found", "syntax", "Can't"))]
        return out


def simulate(plan, words):
    with socket.create_connection(("127.0.0.1", plan.sim_control), 3) as s:
        s.sendall((" ".join(words) + "\n").encode())
        return s.makefile().readline().strip()


def systemd_units(lab, plan):
    """One service per IOC plus the logger: started at boot, restarted after a crash."""
    folder = plan.dir / "systemd"
    folder.mkdir(parents=True, exist_ok=True)
    user = getpass.getuser()
    for name, command in Runner(lab, plan).jobs():
        (folder / f"lab-{name}.service").write_text(
            f"[Unit]\nDescription={lab.title}: {name}\nAfter=network-online.target\nWants=network-online.target\n\n"
            f"[Service]\nUser={user}\nWorkingDirectory={ROOT}\nEnvironment=PYTHONPATH={ROOT}\n"
            f"ExecStart={' '.join(command)}\nRestart=always\nRestartSec=3\n\n"
            f"[Install]\nWantedBy=multi-user.target\n")
    return folder


def main():
    p = argparse.ArgumentParser(prog="./lab", description="Run the lab control system described in mylab.yaml.")
    p.add_argument("--config", default=os.environ.get("LAB_CONFIG", str(ROOT / "mylab.yaml")))
    p.add_argument("--hardware", action="store_true", help="use the real devices instead of the simulator")
    sub = p.add_subparsers(dest="do", required=True, metavar="command")
    for name, text in (("check", "read mylab.yaml and report mistakes"),
                       ("demo", "simulator, IOCs and screen; everything stops when you close the screen"),
                       ("start", "start in the background"), ("stop", "stop what 'start' started"),
                       ("restart", "stop, regenerate, start"), ("status", "what is running, and any errors"),
                       ("gui", "open the operator screen"),
                       ("services", "write systemd files that start the IOCs at boot")):
        c = sub.add_parser(name, help=text)
        c.add_argument("--hardware", action="store_true", default=argparse.SUPPRESS)
        if name in ("start", "stop", "restart"):
            c.add_argument("only", nargs="*", help="only these, e.g. hv")
    c = sub.add_parser("history", help="recorded values of one PV as CSV")
    c.add_argument("pv")
    c.add_argument("--hours", type=float, default=24)
    c.add_argument("--hardware", action="store_true", default=argparse.SUPPRESS)
    c = sub.add_parser("probe", help="read-only test of the connection to each box")
    c.add_argument("only", nargs="*", help="only these boxes, e.g. WAGO1")
    c.add_argument("--hardware", action="store_true", default=argparse.SUPPRESS)
    c = sub.add_parser("snapshot", help="save, compare or load all set values under a name")
    c.add_argument("action", choices=["save", "list", "compare", "load"])
    c.add_argument("name", nargs="?", default="")
    c.add_argument("--note", default="")
    c.add_argument("--hardware", action="store_true", default=argparse.SUPPRESS)
    c = sub.add_parser("scan", help="step one value and record a signal, e.g. scan HV:Einzel 600 1100 26 Detector:Counts")
    c.add_argument("channel")
    c.add_argument("start", type=float)
    c.add_argument("stop", type=float)
    c.add_argument("points", type=int)
    c.add_argument("signal")
    c.add_argument("--settle", type=float, default=1.0, help="seconds to wait after each step (1)")
    c.add_argument("--average", type=int, default=5, help="readings per point (5)")
    c.add_argument("--hardware", action="store_true", default=argparse.SUPPRESS)
    c = sub.add_parser("map", help="two values, every combination, e.g. map HV:Einzel 700 1000 7 HV:Source 1800 2200 5 Detector:Counts")
    for name in ("channel1", "start1", "stop1", "points1", "channel2", "start2", "stop2", "points2", "signal"):
        c.add_argument(name, type=float if name[:3] == "sta" or name[:3] == "sto" else int if name[:3] == "poi" else str)
    c.add_argument("--settle", type=float, default=1.0)
    c.add_argument("--average", type=int, default=3)
    c.add_argument("--hardware", action="store_true", default=argparse.SUPPRESS)
    c = sub.add_parser("tune", help="look for the best signal, e.g. tune Detector:Counts HV:Einzel=600..1100 HV:Source=1700..2300")
    c.add_argument("signal")
    c.add_argument("ranges", nargs="+", metavar="CHANNEL=LOW..HIGH")
    c.add_argument("--points", type=int, default=60, help="at most this many points (60)")
    c.add_argument("--settle", type=float, default=1.0)
    c.add_argument("--average", type=int, default=5)
    c.add_argument("--lowest", action="store_true", help="look for the lowest signal instead of the highest")
    c.add_argument("--hardware", action="store_true", default=argparse.SUPPRESS)
    c = sub.add_parser("procedure", help="run a procedure from mylab.yaml; without a name: list them")
    c.add_argument("name", nargs="?", default="")
    c.add_argument("--yes", action="store_true", help="answer every question with yes")
    c.add_argument("--hardware", action="store_true", default=argparse.SUPPRESS)
    c = sub.add_parser("note", help="write a note into the logbook")
    c.add_argument("text", nargs="+")
    c.add_argument("--hardware", action="store_true", default=argparse.SUPPRESS)
    c = sub.add_parser("logbook", help="show the logbook as CSV, newest first")
    c.add_argument("words", nargs="*", help="only entries with these words")
    c.add_argument("--hours", type=float, default=24)
    c.add_argument("--hardware", action="store_true", default=argparse.SUPPRESS)
    c = sub.add_parser("backup", help="pack configuration, data and logbook into one file")
    c.add_argument("folder")
    c = sub.add_parser("sheets", help="printable wiring list and test record (English and Chinese)")
    c.add_argument("--hardware", action="store_true", default=argparse.SUPPRESS)
    sub.add_parser("alert-test", help="send one test message with the alert settings")
    c = sub.add_parser("import", help="turn older WAGO .substitutions folders into a draft configuration")
    c.add_argument("folders", nargs="+")
    c.add_argument("--out", default="imported.yaml")
    c.add_argument("--title", default="Imported laboratory")
    c = sub.add_parser("simulate", help="act on the simulator, e.g. simulate set Pressure:Trap 1e-3")
    c.add_argument("words", nargs="+")
    sub.add_parser("_simulator")
    sub.add_parser("_logger")
    sub.add_parser("_watcher")
    sub.add_parser("_web")
    a = p.parse_args()

    if a.do == "import":                                  # needs no mylab.yaml
        from . import importer
        try:
            lab, job = importer.run(a.folders, a.out, a.title)
        except (ValueError, OSError, model.LabError) as e:
            sys.exit(str(e))
        stem = Path(a.out).with_suffix("")
        print(f"{len(lab.channels)} channels on {len(lab.devices)} boxes written to {a.out}\n"
              f"{len(job.bare)} outputs have no interlock yet; {len(job.todo)} items need a decision by hand.\n"
              f"Read {stem}_report.md (Chinese: {stem}_report_ZH.md), then try it:  ./lab --config {a.out} demo")
        return

    os.environ["LAB_CONFIG"] = os.path.abspath(a.config)
    try:
        lab = model.load(a.config)
    except (model.LabError, OSError) as e:
        sys.exit(f"Please fix {a.config}:\n" + "\n".join("  - " + x for x in str(e).splitlines()))
    plan = generate.Plan(lab, a.hardware, int(os.environ.get("LAB_BASE_PORT", "5100")))
    run = Runner(lab, plan)

    if a.hardware and a.do in ("start", "restart", "services"):
        waiting = [d.name for d in lab.devices.values() if not d.verified]
        if waiting:
            sys.exit("Not starting on real hardware. These boxes are not marked 'verified: yes' yet: "
                     + ", ".join(waiting))

    if a.do == "check":
        generate.write(lab, plan)
        print(f"{lab.title}: {len(lab.channels)} channels on {len(lab.devices)} devices, "
              f"{len(lab.iocs)} IOCs ({', '.join(lab.iocs)}). No mistakes found.")
        print(f"Channel list: {plan.dir / 'channels.csv'}")
    elif a.do in ("start", "restart"):
        if a.do == "restart":
            run.stop(a.only)
        generate.write(lab, plan)
        run.start(a.only)
        time.sleep(2)
        report(run)
    elif a.do == "stop":
        run.stop(a.only)
        report(run)
    elif a.do == "status":
        report(run)
    elif a.do in ("gui", "demo"):
        if a.do == "demo":
            if a.hardware:
                sys.exit("demo is for the simulator only.")
            generate.write(lab, plan)
            run.start()
        os.environ.update(plan.client_env())
        from . import gui
        try:
            code = gui.run(lab, plan)
        finally:
            if a.do == "demo":
                run.stop()
        sys.exit(code)
    elif a.do == "services":
        generate.write(lab, plan)
        folder = systemd_units(lab, plan)
        print(f"Service files written. To install them:\n  sudo cp {folder}/*.service /etc/systemd/system/\n"
              f"  sudo systemctl daemon-reload\n  sudo systemctl enable --now "
              + " ".join(f"lab-{n}" for n, _ in run.jobs()))
    elif a.do == "history":
        name = a.pv if a.pv.startswith(lab.prefix) else lab.prefix + a.pv
        if not run.data.exists():
            sys.exit("Nothing recorded yet.")
        if not logger.export(run.data, name, a.hours):
            sys.exit(f"No values recorded for {name}.")
    elif a.do == "simulate":
        print(simulate(plan, a.words))
    elif a.do == "probe":
        from . import probe
        bad = 0
        for name, d in lab.devices.items():
            if a.only and name not in a.only:
                continue
            ok, text = probe.device(d, plan.address(d), plan.serial(d))
            bad += ok is False
            print(f"  {name:<10} {'ok  ' if ok else '--  ' if ok is None else 'FAIL'}  {text}")
        sys.exit(1 if bad else 0)
    elif a.do == "snapshot":
        snapshots(lab, plan, a.action, a.name, a.note)
    elif a.do == "scan":
        os.environ.update(plan.client_env())
        from .hub import Hub
        from .scan import Scan, ScanStopped
        hub = Hub(lab.prefix)
        try:
            scan = Scan(lab, a.channel, a.signal, a.start, a.stop, a.points, a.settle, a.average, generate.DATA / "scans")
            missing = hub.wait(scan.pvs())
            if missing:
                sys.exit("Not connected: " + ", ".join(missing))
            print(f"Result file: {scan.path}")
            scan.run(hub.pair, hub.put, lambda x, y, e: print(f"  {x:10.4g} {scan.c.unit:<4} {y:12.6g} +- {e:.2g} {scan.d.unit}", flush=True))
        except (ValueError, ScanStopped) as e:
            sys.exit(str(e))
        except KeyboardInterrupt:
            sys.exit("Stopped. The start value was put back.")
        finally:
            time.sleep(0.5)                              # let the last write leave this program
    elif a.do == "_simulator":
        from . import sim
        sim.serve(lab, plan)
    elif a.do == "_logger":
        os.environ.update(plan.client_env())
        logger.record([lab.prefix + n for n in lab.logged_pvs()], run.data, lab.keep_days)
    elif a.do == "_watcher":
        os.environ.update(plan.client_env())
        from . import watcher
        from .hub import Hub
        generate.DATA.mkdir(parents=True, exist_ok=True)
        watcher.run(lab, plan, Hub(lab.prefix), os.environ["LAB_CONFIG"])
    elif a.do == "note":
        logbook.Logbook(logbook.path(plan)).add("note", " ".join(a.text))
        print("Written.")
    elif a.do == "logbook":
        logbook.write_csv(logbook.Logbook(logbook.path(plan)).find(" ".join(a.words), hours=a.hours, limit=100000), sys.stdout)
    elif a.do == "backup":
        from . import care
        try:
            target, n = care.backup(generate.DATA, os.environ["LAB_CONFIG"], a.folder)
        except (OSError, ValueError) as e:
            sys.exit(f"No backup made: {e}")
        print(f"{n} files, {target.stat().st_size / 1e6:.1f} MB: {target}")
    elif a.do == "sheets":
        from . import sheets
        for f in sheets.write(lab, plan.dir / "sheets"):
            print(f)
    elif a.do == "alert-test":
        from . import alerts
        if not (lab.alerts.get("webhook") or lab.alerts.get("email")):
            sys.exit("Nothing is set up under 'alerts:' in mylab.yaml.")
        problems = alerts.send(lab.alerts, alerts.secrets(os.environ["LAB_CONFIG"]), f"{lab.title}: test", "This is a test message.")
        sys.exit("Not sent. " + "; ".join(problems) if problems else print("Sent."))
    elif a.do == "procedure":
        procedure(lab, plan, a.name, a.yes)
    elif a.do in ("map", "tune"):
        search(lab, plan, a)
    elif a.do == "_web":
        os.environ.update(plan.client_env())
        from . import web
        from .hub import Hub
        web.serve(lab, Hub(lab.prefix), plan.web_port, "0.0.0.0" if a.hardware else "127.0.0.1")


def search(lab, plan, a):
    """./lab map and ./lab tune"""
    import re
    os.environ.update(plan.client_env())
    from .hub import Hub
    from .scan import Map, ScanStopped, Tune
    hub, folder = Hub(lab.prefix), generate.DATA / "scans"
    try:
        if a.do == "map":
            job = Map(lab, (a.channel1, a.start1, a.stop1, a.points1), (a.channel2, a.start2, a.stop2, a.points2),
                      a.signal, a.settle, a.average, folder)
            show = lambda i, j, y, e: print(f"  {job.x[i]:10.4g} {job.y[j]:10.4g} {y:12.6g} +- {e:.2g} {job.d.unit}", flush=True)
        else:
            ranges = []
            for text in a.ranges:
                m = re.fullmatch(r"(\S+)=([-+0-9.eE]+?)\.\.([-+0-9.eE]+)", text)
                if not m:
                    raise ValueError(f"Cannot read '{text}'. Write it like HV:Einzel=600..1100")
                ranges.append((m[1], float(m[2]), float(m[3])))
            job = Tune(lab, ranges, a.signal, a.points, a.settle, a.average, a.lowest, folder)
            show = lambda n, x, y, e: print(f"  {n:4} " + " ".join(f"{v:10.4g}" for v in x) + f" {y:12.6g} +- {e:.2g} {job.d.unit}", flush=True)
        missing = hub.wait(job.pvs())
        if missing:
            sys.exit("Not connected: " + ", ".join(missing))
        print(f"Result file: {job.path}")
        job.run(hub.pair, hub.put, show)
        if a.do == "tune":
            print(job.result)
            logbook.Logbook(logbook.path(plan)).add("command", "Tuning: " + job.result)
    except (ValueError, ScanStopped) as e:
        sys.exit(str(e))
    except KeyboardInterrupt:
        sys.exit("Stopped. The start values were put back.")
    finally:
        time.sleep(0.5)


def procedure(lab, plan, name, yes):
    from .procedure import Failed, Procedure, describe
    if not name:
        for n, p in lab.procedures.items():
            print(f"  {n}  ({len(p['steps'])} steps)")
        return
    if name not in lab.procedures:
        sys.exit(f"No procedure '{name}' in mylab.yaml.")
    os.environ.update(plan.client_env())
    from .hub import Hub
    hub, book = Hub(lab.prefix), logbook.Logbook(logbook.path(plan))
    ask = (lambda q: True) if yes else (lambda q: input(f"  {q} [y/N] ").strip().lower() in ("y", "yes"))
    steps = lab.procedures[name]["steps"]

    def tell(i, state, text=""):
        if state == "running":
            print(f"  {i + 1}/{len(steps)} {describe(steps[i])}", flush=True)
        elif state in ("failed", "cleanup"):
            print(f"      {state}: {text}", flush=True)
    job = Procedure(lab, name, hub.pair, hub.put, ask, tell)
    missing = hub.wait(job.pvs())
    if missing:
        sys.exit("Not connected: " + ", ".join(missing))
    signal.signal(signal.SIGINT, lambda *_: setattr(job, "cancel", True))     # Ctrl-C = Stop, with clean-up
    book.add("command", f"Procedure '{name}' started")
    try:
        job.run()
        book.add("command", f"Procedure '{name}' finished")
        print("Finished.")
    except Failed as e:
        book.add("command", f"Procedure '{name}' stopped: {e}", severity=2)
        sys.exit(f"Stopped: {e}")
    finally:
        time.sleep(0.5)


def snapshots(lab, plan, action, name, note):
    from . import snapshot
    if action == "list":
        for n in snapshot.names():
            d = snapshot.read(n)
            print(f"  {n:<24} {d['saved']}  {d['note']}")
        return
    os.environ.update(plan.client_env())
    from .hub import Hub
    hub = Hub(lab.prefix)
    try:
        snapshot.path(name)                              # reject a bad name before anything else
        pvs = list(snapshot.set_pvs(lab))
        missing = hub.wait(pvs)
        if action == "save":
            if missing:
                sys.exit("Not saved. Not connected: " + ", ".join(missing))
            print("Saved " + str(snapshot.write(name, {p: hub.value(p) for p in pvs}, note)))
            return
        changes = snapshot.differences(lab, snapshot.read(name)["values"], {p: hub.value(p) for p in pvs})
    except (ValueError, OSError) as e:
        sys.exit(str(e))
    for pv, saved, present, unit in changes:
        print(f"  {pv:<28} now {'?' if present is None else format(present, 'g'):>10}   saved {saved:>10g} {unit}")
    if not changes:
        print("  No differences.")
    elif action == "load":
        for pv, saved, _, _ in changes:
            hub.put(pv, saved)
        time.sleep(1)
        left = snapshot.differences(lab, {pv: s for pv, s, _, _ in changes}, {p: hub.value(p) for p in pvs})
        print(f"Loaded {len(changes) - len(left)} of {len(changes)} values. Nothing was switched on or off.")
        if left:
            sys.exit("Not accepted: " + ", ".join(pv for pv, *_ in left))


def report(run):
    for name, _ in run.jobs():
        pid = run.pid(name)
        print(f"  {name:<12} {'running' if pid else 'stopped'}")
    if run.lab.web and run.pid("web"):
        print(f"  Status page: http://localhost:{run.plan.web_port}")
    for line in run.problems():
        print("  ! " + line)
