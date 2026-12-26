"""The logbook: what happened, who did it, and your own notes, in data/<mode>_logbook.sqlite.

kind is one of  alarm    a channel changed its state (written by the watcher)
                command  an operator used the screen or the ./lab command
                note     typed by a person
                system   watcher started, alert sent, disk nearly full
Entries are only ever added. A wrong note is corrected with a second note, as on paper.
"""
import csv
import getpass
import socket
import sqlite3
import time

SCHEMA = """CREATE TABLE IF NOT EXISTS entry(
    id INTEGER PRIMARY KEY, time REAL NOT NULL, who TEXT NOT NULL, kind TEXT NOT NULL,
    channel TEXT NOT NULL, severity INTEGER NOT NULL, text TEXT NOT NULL);
CREATE INDEX IF NOT EXISTS entry_time ON entry(time);"""


def path(plan):
    from . import generate
    return generate.DATA / f"{plan.mode}_logbook.sqlite"


def me():
    try:
        return f"{getpass.getuser()}@{socket.gethostname()}"
    except (KeyError, OSError):
        return "unknown"


class Logbook:
    def __init__(self, file):
        self.file = file

    def add(self, kind, text, channel="", severity=0, who=None, when=None):
        self.add_all([(when or time.time(), who or me(), kind, channel, severity, text)])

    def add_all(self, rows):
        self.file.parent.mkdir(parents=True, exist_ok=True)
        db = sqlite3.connect(self.file, timeout=10)
        try:
            db.execute("PRAGMA journal_mode=WAL")
            db.executescript(SCHEMA)
            with db:
                db.executemany("INSERT INTO entry(time, who, kind, channel, severity, text) VALUES(?,?,?,?,?,?)", rows)
        finally:
            db.close()

    def find(self, words="", kinds=None, hours=None, limit=500):
        """Newest first. Every word must occur in the text, the channel or the name."""
        if not self.file.exists():
            return []
        where, values = ["1"], []
        for w in words.split():
            where.append("(text || ' ' || channel || ' ' || who LIKE ? ESCAPE '!')")
            values.append("%" + w.replace("!", "!!").replace("%", "!%").replace("_", "!_") + "%")
        if kinds:
            where.append(f"kind IN ({','.join('?' * len(kinds))})")
            values += kinds
        if hours:
            where.append("time > ?")
            values.append(time.time() - 3600 * hours)
        try:
            db = sqlite3.connect(f"file:{self.file}?mode=ro", uri=True, timeout=2)
            try:
                return db.execute(f"SELECT time, who, kind, channel, severity, text FROM entry WHERE {' AND '.join(where)} "
                                  "ORDER BY time DESC, id DESC LIMIT ?", (*values, limit)).fetchall()
            finally:
                db.close()
        except sqlite3.Error:
            return []


def write_csv(rows, out):
    w = csv.writer(out)
    w.writerow(["local_time", "who", "kind", "channel", "severity", "text"])
    for t, who, kind, channel, severity, text in rows:
        w.writerow([time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(t)), who, kind, channel, severity, text])
