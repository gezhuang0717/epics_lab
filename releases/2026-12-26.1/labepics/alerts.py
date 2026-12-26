"""Send serious alarms to a phone or by e-mail. Set up under "alerts:" in mylab.yaml.

Passwords and private addresses do not belong in mylab.yaml. Write $NAME there and put
NAME=value into the file secrets.env next to it (never shared, never in Git).
"""
import json
import os
import re
import smtplib
import ssl
import time
import urllib.request
from email.message import EmailMessage
from pathlib import Path


def secrets(config):
    """Variables from secrets.env; the program's environment wins."""
    out, file = {}, Path(config).with_name("secrets.env")
    if file.exists():
        for line in file.read_text(encoding="utf-8").splitlines():
            name, eq, value = line.partition("=")
            if eq and re.fullmatch(r"\w+", name.strip()):
                out[name.strip()] = value.strip().strip("\"'")
    return {**out, **os.environ}


def fill(value, known):
    """Replace a value of the form $NAME. A missing one is an error, never an empty password."""
    m = re.fullmatch(r"\$(\w+)", str(value))
    if not m:
        return str(value)
    if m[1] not in known:
        raise ValueError(f"{m[1]} is not in secrets.env.")
    return known[m[1]]


def send(settings, known, subject, text):
    """Try every way that is set up. Returns a list of problems (empty = all sent)."""
    problems = []
    if settings.get("webhook"):
        try:
            url = fill(settings["webhook"], known)
            if settings.get("format", "text") == "slack":            # also Mattermost
                body, kind = json.dumps({"text": f"*{subject}*\n{text}"}).encode(), "application/json"
            else:                                                    # e.g. ntfy
                body, kind = f"{subject}\n{text}".encode(), "text/plain; charset=utf-8"
            r = urllib.request.Request(url, data=body, headers={"Content-Type": kind})
            urllib.request.urlopen(r, timeout=10).close()
        except (OSError, ValueError) as e:
            problems.append(f"webhook: {type(e).__name__} {getattr(e, 'code', '')}".strip()
                            if not isinstance(e, ValueError) else f"webhook: {e}")   # never prints the address
    mail = settings.get("email")
    if mail:
        try:
            m = EmailMessage()
            m["Subject"], m["From"], m["To"] = subject, mail["from"], ", ".join(mail["to"])
            m.set_content(text)
            host, _, port = str(mail["server"]).partition(":")
            port = int(port or 25)
            with (smtplib.SMTP_SSL(host, port, timeout=15, context=ssl.create_default_context()) if port == 465
                  else smtplib.SMTP(host, port, timeout=15)) as s:
                if port == 587:
                    s.starttls(context=ssl.create_default_context())
                if mail.get("user"):
                    s.login(fill(mail["user"], known), fill(mail.get("password", "$LAB_MAIL_PASSWORD"), known))
                s.send_message(m)
        except (OSError, ValueError, smtplib.SMTPException) as e:
            problems.append(f"email: {e}")
    return problems


class Alerter:
    """Decides when to send: a problem must last, one message collects all, reminders are rare."""

    def __init__(self, lab, book, deliver):
        self.lab, self.book, self.deliver = lab, book, deliver
        self.after = lab.alerts.get("after", 10)
        self.repeat = lab.alerts.get("repeat", 60) * 60
        self.told = {}                                   # channel -> (text, time told)
        self.extra = {}                                  # other problems, e.g. a full disk

    def problems(self, now):
        out = {n: (text, since) for n, severity, text, since in self.book.active() if severity >= 2}
        return {**out, **{k: (v, 0) for k, v in self.extra.items()}}

    def update(self, now):
        present = self.problems(now)
        due = [n for n, (text, since) in present.items() if now - since >= self.after and
               (n not in self.told or self.told[n][0] != text or self.repeat and now - self.told[n][1] >= self.repeat)]
        # Short dropouts must not produce a message per flicker: forget only after a quiet minute.
        for n in [n for n in self.told if n not in present and now - self.told[n][1] > 60]:
            del self.told[n]
        if not due:
            return
        lines = []
        for n in due[:12]:
            advice = self.book.advice(n) if n in self.book.state else ""
            lines.append(f"{n.replace(':', ' ')}: {present[n][0]}. {advice}".strip())
        if len(due) > 12:
            lines.append(f"... and {len(due) - 12} more")
        for n in due:
            self.told[n] = (present[n][0], now)
        title = f"{self.lab.title}: " + (f"{due[0].replace(':', ' ')} {present[due[0]][0]}" if len(due) == 1 else f"{len(due)} problems")
        self.deliver(title, "\n".join(lines) + time.strftime("\n%Y-%m-%d %H:%M:%S", time.localtime(now)))
