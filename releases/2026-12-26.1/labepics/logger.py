"""Record every measured value and command to a file: data/<mode>.sqlite.

A value is stored when it changes (at most once a second per PV) and at least once
a minute. Gaps are stored as "disconnected" rather than left looking like old data.
Values older than keep_days (mylab.yaml) are thinned to the extremes of each minute.
For a large lab or years of data, move to the EPICS Archiver Appliance; the PV
list for it is the same (build/<mode>/channels.csv).
"""
import csv
import sqlite3
import sys
import time

SCHEMA = """
CREATE TABLE IF NOT EXISTS pv(id INTEGER PRIMARY KEY, name TEXT UNIQUE NOT NULL);
CREATE TABLE IF NOT EXISTS sample(
    pv INTEGER NOT NULL REFERENCES pv(id), time REAL NOT NULL,   -- seconds since 1970, UTC
    value REAL, severity INTEGER NOT NULL,       -- 0 ok 1 minor 2 major 3 invalid 4 disconnected
    PRIMARY KEY(pv, time)) WITHOUT ROWID;
"""
KEEP_ALIVE = 60


def connect(path):
    db = sqlite3.connect(path, timeout=10)
    db.execute("PRAGMA journal_mode=WAL")        # lets others read while we write
    db.executescript(SCHEMA)
    return db


def record(names, path, keep_days=60):
    """Run forever."""
    import epics
    from . import care
    db = connect(path)
    db.executemany("INSERT OR IGNORE INTO pv(name) VALUES(?)", [(n,) for n in names])
    db.commit()
    ids = dict(db.execute("SELECT name, id FROM pv"))
    pvs = [epics.PV(n, form="time", auto_monitor=True) for n in names]
    last, next_thin = {}, time.time() + 300
    while True:
        now, rows = time.time(), []
        for p in pvs:
            if p.connected and p.value is not None:
                new = (float(p.value), int(p.severity or 0))
            else:
                new = (None, 4)
            old = last.get(p.pvname)
            if old is None or new != old[0] or now - old[1] >= KEEP_ALIVE:
                rows.append((ids[p.pvname], now, *new))
                last[p.pvname] = (new, now)
        if rows:
            with db:
                db.executemany("INSERT OR REPLACE INTO sample VALUES(?,?,?,?)", rows)
        if now >= next_thin:
            # One step per minute while there is old data left, otherwise look again in an hour.
            next_thin = now + (60 if care.thin(db, keep_days) else 3600)
        time.sleep(max(0.05, 1 - (time.time() - now)))


def export(path, name, hours, out=sys.stdout):
    """One PV as CSV: local time, seconds since 1970, value, severity."""
    db = sqlite3.connect(f"file:{path}?mode=ro", uri=True, timeout=10)
    rows = db.execute("SELECT s.time, s.value, s.severity FROM sample s JOIN pv ON pv.id = s.pv "
                      "WHERE pv.name = ? AND s.time >= ? ORDER BY s.time",
                      (name, time.time() - 3600 * hours)).fetchall()
    w = csv.writer(out)
    w.writerow(["local_time", "unix_time", name, "severity"])
    words = ["ok", "minor", "major", "invalid", "disconnected"]
    for t, v, s in rows:
        w.writerow([time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(t)), f"{t:.3f}",
                    "" if v is None else f"{v:.10g}", words[s]])
    return len(rows)
