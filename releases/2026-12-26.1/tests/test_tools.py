"""Parts that need no EPICS server: importer, logbook, alerts, data care, printed sheets, checks."""
import http.server
import sqlite3
import socketserver
import tarfile
import threading
from pathlib import Path

import pytest

from labepics import alerts, care, importer, logger, model, sheets
from labepics.logbook import Logbook

ROOT = Path(__file__).parent.parent


def example(**changes):
    raw = model.yaml.load((ROOT / "mylab.yaml").read_text(encoding="utf-8"), Loader=model._NoRepeats)
    raw.update(changes)
    return raw


def problems(raw):
    with pytest.raises(model.LabError) as e:
        model.parse(raw)
    return str(e.value)


# ---------------------------------------------------------------- importer --
OLD_CMD = '''drvAsynIPPortConfigure("Trap", "wago-trap.example:502", 0, 0, 1)
drvModbusAsynConfigure("Trap_AI", "Trap", 0, 4, 0, 16, 0, 100, "Wago")
drvModbusAsynConfigure("Trap_AO", "Trap", 0, 6, 0, 8, 0, 1, "Wago")
drvModbusAsynConfigure("Trap_AO_RB", "Trap", 0, 4, 512, 8, 0, 100, "Wago")
drvModbusAsynConfigure("Trap_DI", "Trap", 0, 2, 2, 4, 0, 100, "Wago")
drvModbusAsynConfigure("Trap_DO", "Trap", 0, 5, 0, 4, 0, 1, "Wago")
#dbLoadTemplate "unused.substitutions"
dbLoadTemplate "trap.substitutions"
'''
OLD_SUBS = '''file "x/WAGO_analog_IO.template"{ pattern
{P, R, PORT_AO, OFFSET_AO, BITS_AO, PORT_AI, OFFSET_AI, BITS_AI, PREC_AO, PREC_AI, DRVL, DRVH, EGUL, EGUF, ILK_PV1, ILK_PV2}
{Trap, QPR+ , Trap_AO, 1, 15, Trap_AI, 1, 15, 3, 0, 0, 4000, 0, 5000, Trap:Cage, Trap:Unknown}
#{Trap, Dead , Trap_AO, 2, 15, Trap_AI, 2, 15, 3, 0, 0, 4000, 0, 5000, Trap:Cage, Trap:Cage}
{Trap, Blind , Trap_AO, 3, 15, Trap_AO_RB, 3, 15, 3, 0, 0, 100, 0, 1000, , }
}
file "bi_bit.template" { pattern
{P, R, PORT, OFFSET, ZNAM, ONAM, ZSV, OSV, SCAN}
{Trap:, Cage, Trap_DI, 0, "Open", "Secured", MAJOR, NO_ALARM, "1 second"}
}
file "bo_bit_with_HIGH.template" { pattern
{P, R, PORT, OFFSET, ZNAM, ONAM, ZSV, OSV, HIGH}
{Trap, Reset, Trap_DO, 2, "on", "off", 0, 0, 5}
{Trap, Again, Trap_DO, 2, "on", "off", 0, 0, 0}
}
file "calcPressure.template" { pattern
{P, R, INPVALUE}
{Pressure:, Trap, "Pressure:TrapRaw"}
}
file "ai_smooth.template" { pattern
{P, R, PORT, OFFSET, BITS, EGUL, EGUF, PREC, SCAN}
{Pressure:, TrapRaw, Trap_AI, 5, 15, 0, 10, 4, ".5 second"}
}
'''


def test_importer_translates_what_is_certain_and_reports_the_rest(tmp_path):
    old = tmp_path / "wago_trap"
    old.mkdir()
    (old / "st.cmd").write_text(OLD_CMD)
    (old / "trap.substitutions").write_text(OLD_SUBS)
    (old / "unused.substitutions").write_text(OLD_SUBS.replace("QPR+", "Unused"))
    (old / "trapbend.db").write_text("record(calc, x) {}")
    lab, job = importer.run([tmp_path], tmp_path / "new.yaml", "Test")
    assert set(lab.channels) == {"Trap:QPR+", "Trap:Blind", "Trap:Cage", "Trap:Reset", "Pressure:Trap"}
    q = lab.channels["Trap:QPR+"]
    assert (q.opt["ao"], q.opt["range"], q.opt["max"]) == (1, 5000, 4000) and [c.text for c in q.conditions] == ["Trap:Cage == 1"]
    assert "ai" not in lab.channels["Trap:Blind"].opt                       # it only read its own output
    assert lab.channels["Trap:Cage"].opt["di"] == 2 and lab.channels["Trap:Cage"].opt["alarm_when"] == 0     # start address 2
    assert lab.channels["Trap:Reset"].opt["pulse"] == 5
    assert lab.channels["Pressure:Trap"].opt["gauge"] == "pkr251" and lab.channels["Pressure:Trap"].opt["ai"] == 5
    d = lab.devices["Trap"]
    assert d.address == "wago-trap.example:502" and not d.verified and d.count == {"ai": 16, "ao": 8, "di": 6, "do": 4}
    assert set(job.bare) == {"Trap:Blind", "Trap:Reset"} and job.partly == ["Trap:QPR+"]
    report = (tmp_path / "new_report.md").read_text()
    assert all(x in report for x in ("Trap:Unknown", "trapbend.db", "terminal already used by Trap:Reset"))
    assert "未转换" in (tmp_path / "new_report_ZH.md").read_text(encoding="utf-8")
    with pytest.raises(ValueError):                                        # never overwrites
        importer.run([tmp_path], tmp_path / "new.yaml", "Test")


# ------------------------------------------------------ configuration checks --
def test_procedures_are_checked_with_the_rest_of_the_file():
    text = problems(example(procedures={
        "A": {"steps": [{"on": ["HV:Nothing"]}, {"set": {"HV:MCP": 99999}}, {"wait": "Pressure:Trap 1e-5"}, {"jump": 1}]},
        "B": {"steps": [{"climb": {"channel": "RF:Buncher:Frequency", "to": 1, "step": 1, "hold": 1}}]},
        "C": {"steps": []}}))
    for part in ("'HV:Nothing' is not a channel", "HV:MCP may only be set", "cannot read 'Pressure:Trap 1e-5'", "jump",
                 "RF:Buncher:Frequency is a setting", "procedure 'C'"):
        assert part in text


def test_a_password_in_the_file_is_refused():
    mail = {"to": ["a@b.c"], "from": "a@b.c", "server": "x:25", "password": "secret"}
    assert "never write a password" in problems(example(alerts={"email": mail}))
    assert "web address" in problems(example(alerts={"webhook": "ftp://x"}))


def test_own_texts_and_pump_drives_are_checked():
    raw = example()
    raw["groups"]["Timing"]["Delay:Capture"].update(send="DLAY 2,0", ask='A"B')
    raw["groups"]["Vacuum"]["Turbo:Trap:Speed"].update(read="colour", channel=300)
    raw["devices"]["WAGO1"]["ending"] = "cr"
    text = problems(raw)
    for part in ("'send' must be plain text with {} once", "'ask' must be plain text", "read must be one of speed", "1 to 255", "ending is only for scpi"):
        assert part in text


# ------------------------------------------------------------------ logbook --
def test_logbook_finds_and_keeps_entries(tmp_path):
    book = Logbook(tmp_path / "l.sqlite")
    assert book.find() == []
    book.add("note", "Changed the 100% MCP", who="ann@pc")
    book.add("alarm", "Tripped", "HV:MCP", 2, who="watcher")
    assert [r[5] for r in book.find()] == ["Tripped", "Changed the 100% MCP"]
    assert len(book.find("mcp ann")) == 1 and len(book.find("100%")) == 1 and book.find("1%0") == []
    assert [r[3] for r in book.find(kinds=["alarm"])] == ["HV:MCP"]


# ------------------------------------------------------------------- alerts --
class Book:
    def __init__(self):
        self.state = {}

    def active(self):
        return [(n, *s) for n, s in self.state.items() if s[0]]

    def advice(self, name):
        return "Look."


def test_alerts_wait_collect_and_remind():
    lab, sent = model.parse(example(alerts={"after": 10, "repeat": 1})), []
    book = Book()
    a = alerts.Alerter(lab, book, lambda title, text: sent.append((title, text)))
    book.state = {"HV:MCP": (2, "Tripped", 100), "Pressure:Trap": (1, "warning", 100)}
    a.update(105)
    assert not sent                                                        # not yet long enough
    book.state["HV:Source"] = (2, "Tripped", 100)
    a.update(111)
    assert len(sent) == 1 and "2 problems" in sent[0][0] and "Pressure" not in sent[0][1]     # one message, no minor alarm
    a.update(120)
    assert len(sent) == 1
    del book.state["HV:MCP"]
    a.update(121)
    book.state["HV:MCP"] = (2, "Tripped", 122)                             # flicker: no second message
    a.update(135)
    assert len(sent) == 1
    a.update(175)
    assert len(sent) == 2                                                  # the reminder


def test_alerts_reach_a_web_hook_and_a_mail_server(tmp_path):
    got = []

    class Hook(http.server.BaseHTTPRequestHandler):
        def do_POST(self):
            got.append(self.rfile.read(int(self.headers["Content-Length"])).decode())
            self.send_response(200)
            self.end_headers()

        def log_message(self, *_):
            pass

    class Mail(socketserver.StreamRequestHandler):
        def handle(self):
            self.wfile.write(b"220 test\r\n")
            data = False
            for line in self.rfile:
                line = line.decode().rstrip("\r\n")
                if data:
                    got.append(line)
                    if line == ".":
                        data = False
                        self.wfile.write(b"250 ok\r\n")
                elif line.upper() == "DATA":
                    data = True
                    self.wfile.write(b"354 go\r\n")
                elif line.upper() == "QUIT":
                    self.wfile.write(b"221 bye\r\n")
                    return
                else:
                    self.wfile.write(b"250 ok\r\n")

    web, mail = http.server.HTTPServer(("127.0.0.1", 0), Hook), socketserver.TCPServer(("127.0.0.1", 0), Mail)
    for x in (web, mail):
        threading.Thread(target=x.serve_forever, daemon=True).start()
    (tmp_path / "secrets.env").write_text(f'LAB_WEBHOOK="http://127.0.0.1:{web.server_port}/topic"\n')
    known = alerts.secrets(tmp_path / "mylab.yaml")
    settings = {"webhook": "$LAB_WEBHOOK", "format": "slack",
                "email": {"to": ["a@example.org"], "from": "lab@example.org", "server": f"127.0.0.1:{mail.server_address[1]}"}}
    assert alerts.send(settings, known, "Trip", "HV MCP tripped") == []
    assert '"text": "*Trip*' in got[0] and "Subject: Trip" in got and "HV MCP tripped" in got
    bad = alerts.send({"webhook": "$MISSING"}, known, "x", "y")
    assert bad == ["webhook: MISSING is not in secrets.env."]
    web.shutdown(), mail.shutdown()
    failed = alerts.send({"webhook": "$LAB_WEBHOOK"}, {"LAB_WEBHOOK": "http://127.0.0.1:1/private-topic"}, "x", "y")
    assert failed and "private-topic" not in failed[0]                     # a private address is never repeated


# ---------------------------------------------------------------- data care --
def test_old_data_is_thinned_but_extremes_and_gaps_stay(tmp_path):
    db = logger.connect(tmp_path / "d.sqlite")
    db.execute("INSERT INTO pv(name) VALUES('X')")
    now, old = 1_000_000_000, 1_000_000_000 - 10 * 86400
    old -= old % 60
    rows = [(1, old + i, 5.0, 0) for i in range(180)]
    rows[20], rows[70], rows[130] = (1, old + 20, 99.0, 2), (1, old + 70, -7.0, 0), (1, old + 130, None, 4)
    rows += [(1, now - 100 + i, 5.0, 0) for i in range(50)]
    with db:
        db.executemany("INSERT INTO sample VALUES(?,?,?,?)", rows)
    while care.thin(db, 5, now, limit=70):
        pass
    left = db.execute("SELECT time, value, severity FROM sample ORDER BY time").fetchall()
    recent = [r for r in left if r[0] > now - 200]
    assert len(recent) == 50 and len(left) - 50 <= 9
    assert (old + 20, 99.0, 2) in left and (old + 70, -7.0, 0) in left and (old + 130, None, 4) in left


def test_backup_holds_everything_except_secrets(tmp_path):
    data = tmp_path / "data"
    (data / "snapshots").mkdir(parents=True)
    (data / "snapshots" / "a.json").write_text("{}")
    db = logger.connect(data / "sim.sqlite")                               # stays open, as with a running logger
    with db:
        db.execute("INSERT INTO pv(name) VALUES('X')")
    (tmp_path / "mylab.yaml").write_text("lab: x")
    (tmp_path / "secrets.env").write_text("A=b")
    target, _ = care.backup(data, tmp_path / "mylab.yaml", tmp_path / "out")
    with tarfile.open(target) as t:
        names = t.getnames()
        t.extract("data/sim.sqlite", tmp_path / "back", filter="data")
    assert {"mylab.yaml", "data/sim.sqlite", "data/snapshots/a.json"} <= set(names) and not any("secret" in n for n in names)
    assert sqlite3.connect(tmp_path / "back/data/sim.sqlite").execute("SELECT name FROM pv").fetchall() == [("X",)]


# ------------------------------------------------------------------- sheets --
def test_sheets_list_every_terminal_and_every_interlock(tmp_path):
    lab = model.load(ROOT / "mylab.yaml")
    en, zh = [f.read_text(encoding="utf-8") for f in sheets.write(lab, tmp_path)]
    for c in lab.channels.values():
        assert c.name in en and c.name in zh
        assert all(sheets.html.escape(x.text) in en for x in c.conditions)
    assert en.count('class="spare"') == sum(sum(d.count.values()) for d in lab.devices.values()) - en.count('WAGO1-') - en.count('WAGO2-')
    assert "接线" in zh


def test_the_pump_telegram_has_the_right_checksum():
    """Sum of all characters modulo 256: '1230030902=?' is 624, so 112."""
    assert sum(b"1230030902=?") % 256 == 112 and sum(b"1231030906000633") % 256 == 37

