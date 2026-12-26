"""The watcher: runs all the time, writes state changes to the logbook, sends alerts and
looks after the disk. It works whether or not a screen is open."""
import shutil
import threading
import time

from . import alerts, generate
from .alarms import AlarmBook
from .logbook import Logbook, path

LOW_DISK = 2e9            # bytes


def run(lab, plan, hub, config):
    log, book = Logbook(path(plan)), AlarmBook(lab, hub)
    who = "watcher"

    def deliver(title, text):
        """In its own thread: a slow mail server must not delay the logbook."""
        if not plan.hardware and not lab.alerts.get("in_simulation"):
            log.add("system", f"Alert (not sent, simulation): {text.splitlines()[0]}", who=who)
            return

        def work():
            for attempt in range(3):
                problems = alerts.send(lab.alerts, alerts.secrets(config), title, text)
                if not problems:
                    log.add("system", f"Alert sent: {title}", who=who)
                    return
                time.sleep(20)
            log.add("system", "Alert could NOT be sent. " + "; ".join(problems), severity=2, who=who)
        threading.Thread(target=work, daemon=True).start()

    use = bool(lab.alerts.get("webhook") or lab.alerts.get("email"))
    alerter = alerts.Alerter(lab, book, deliver)
    log.add("system", "Recording started", who=who)
    next_disk, was_low = 0, False
    while True:
        now = time.time()
        rows = [(t, who, "alarm", name, severity, text) for t, name, severity, text in book.update(now)]
        if rows:
            log.add_all(rows)
        if now >= next_disk:
            next_disk = now + 60
            free = shutil.disk_usage(generate.DATA).free
            low = free < LOW_DISK
            if low and not was_low:
                log.add("system", f"Only {free / 1e9:.1f} GB free on the disk", severity=2, who=who)
            was_low = low
            alerter.extra = {"Disk": f"only {free / 1e9:.1f} GB free"} if low else {}
        if use and now - book.started > 15:              # let everything connect first
            alerter.update(now)
        time.sleep(max(0.05, 1 - (time.time() - now)))
