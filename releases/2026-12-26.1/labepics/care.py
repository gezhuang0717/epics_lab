"""Long-term care of the recorded data: thinning and backup."""
import io
import json
import sqlite3
import tarfile
import tempfile
import time
from pathlib import Path


def thin(db, days, now=None, limit=20000):
    """Older than `days`: keep the lowest, the highest and every worst-severity sample of each
    minute. Works in small steps so the logger is never blocked for long. Returns rows deleted."""
    edge = (now or time.time()) - 86400 * days
    db.execute("CREATE TABLE IF NOT EXISTS thinned(pv INTEGER PRIMARY KEY, until REAL NOT NULL)")
    deleted = 0
    for (pv,) in db.execute("SELECT id FROM pv").fetchall():
        done = db.execute("SELECT until FROM thinned WHERE pv = ?", (pv,)).fetchone()
        rows = db.execute("SELECT time, value, severity FROM sample WHERE pv = ? AND time > ? AND time < ? ORDER BY time LIMIT ?",
                          (pv, done[0] if done else 0, edge, limit)).fetchall()
        if not rows:
            continue
        last, minutes = int(rows[-1][0] // 60), {}
        if len(rows) == limit:                               # the last minute may be incomplete
            whole = [r for r in rows if int(r[0] // 60) != last]
            rows = whole or rows
        for t, v, s in rows:
            minutes.setdefault(int(t // 60), []).append((t, v, s))
        drop = []
        for part in minutes.values():
            good = [r for r in part if r[1] is not None]
            keep = {min(good, key=lambda r: r[1])[0], max(good, key=lambda r: r[1])[0]} if good else set()
            worst = max(r[2] for r in part)
            keep.add(next(r[0] for r in part if r[2] == worst))
            drop += [(pv, r[0]) for r in part if r[0] not in keep]
        with db:
            db.executemany("DELETE FROM sample WHERE pv = ? AND time = ?", drop)
            db.execute("INSERT OR REPLACE INTO thinned VALUES(?, ?)", (pv, rows[-1][0]))
        deleted += len(drop)
    return deleted


def backup(data, config, folder):
    """One .tar.gz with mylab.yaml, snapshots, scans and a consistent copy of each database.
    secrets.env is left out on purpose. The databases are checked before they are packed."""
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / f"lab_backup_{time.strftime('%Y%m%d_%H%M%S')}.tar.gz"
    part, listed = target.with_suffix(".part"), []
    with tempfile.TemporaryDirectory(dir=folder) as tmp, tarfile.open(part, "w:gz", compresslevel=5) as tar:
        def add(file, name):
            tar.add(file, name)
            listed.append(name)
        add(config, "mylab.yaml")
        for f in sorted(Path(data).glob("*.sqlite")):
            copy = Path(tmp) / f.name
            source, out = sqlite3.connect(f"file:{f}?mode=ro", uri=True, timeout=30), sqlite3.connect(copy)
            try:
                source.backup(out)                           # consistent although the logger is writing
                answer = out.execute("PRAGMA integrity_check").fetchone()[0]
            finally:
                source.close(), out.close()
            if answer != "ok":
                raise ValueError(f"{f.name} is damaged: {answer}")
            add(copy, f"data/{f.name}")
        for sub in ("snapshots", "scans", "exports", "config"):
            for f in sorted((Path(data) / sub).glob("*")):
                if f.is_file():
                    add(f, f"data/{sub}/{f.name}")
        info = json.dumps({"made": time.strftime("%Y-%m-%d %H:%M:%S"), "files": listed}, indent=1).encode()
        entry = tarfile.TarInfo("backup.json")
        entry.size, entry.mtime = len(info), time.time()
        tar.addfile(entry, io.BytesIO(info))
    part.replace(target)
    return target, len(listed)
