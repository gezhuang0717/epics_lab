"""The real EPICS IOCs against the simulated devices.

Each test starts from the same quiet state: good vacuum, everything off.
Run with:  ./lab-test      (about ten minutes)
"""
import json
import os
import signal
import struct
import subprocess
import sys
import time
from pathlib import Path

import pytest

ROOT = Path(__file__).parent.parent
PORT = "6100"
if not list((ROOT / "ioc" / "bin").glob("*/labIoc")):
    pytest.skip("EPICS program not built (run ./install.sh)", allow_module_level=True)


class System:
    def __init__(self, folder):
        self.env = {**os.environ, "LAB_BUILD": str(folder / "build"), "LAB_DATA": str(folder / "data"),
                    "LAB_BASE_PORT": PORT, "PYTHONPATH": str(ROOT)}
        self.folder = folder

    def lab(self, *words, ok=True):
        r = subprocess.run([sys.executable, "-m", "labepics", *words], env=self.env, cwd=ROOT,
                           capture_output=True, text=True)
        assert not ok or r.returncode == 0, r.stdout + r.stderr
        return r.stdout + r.stderr

    def sim(self, *words):
        answer = self.lab("simulate", *map(str, words)).strip()
        assert not answer.startswith("error"), answer
        return answer

    def peek(self, box):
        return json.loads(self.sim("peek", box))

    def pid(self, name):
        return int((self.folder / "build/sim/run" / f"{name}.pid").read_text().split()[0])


@pytest.fixture(scope="module")
def s(tmp_path_factory):
    system = System(tmp_path_factory.mktemp("lab"))
    base = int(PORT)
    os.environ.update(EPICS_CA_AUTO_ADDR_LIST="NO",
                      EPICS_CA_ADDR_LIST=" ".join(f"127.0.0.1:{base + i}" for i in (0, 2, 4)))
    out = system.lab("start")
    assert "!" not in out, out                       # no complaints in any IOC log
    yield system
    system.lab("stop")


def get(name, text=False):
    import epics
    return epics.caget("LAB:" + name, as_string=text, timeout=3, use_monitor=False)


def put(name, value):
    import epics
    assert epics.caput("LAB:" + name, value, wait=True, timeout=5) == 1


def until(check, seconds=15, what=""):
    end = time.time() + seconds
    while time.time() < end:
        try:
            if check():
                return time.time()
        except TypeError:                            # PV not connected yet
            pass
        time.sleep(0.05)
    pytest.fail(f"not within {seconds} s: {what}")


def status(name, wanted, seconds=15):
    return until(lambda: get(name + ":Status", True) == wanted, seconds, f"{name} {wanted}")


@pytest.fixture(autouse=True)
def quiet(request):
    if "s" not in request.fixturenames:
        yield
        return
    s = request.getfixturevalue("s")
    s.lab("start")
    for box in ("WAGO1", "WAGO2", "HVPS1", "GAUGE1", "GAUGE2", "ISEG1", "RFGEN1", "TURBO1", "DELAY1"):
        s.sim("plug", box)
    for name in ("Pressure:Source", "Pressure:Trap", "Pressure:Foreline", "Pressure:RFQ", "Cage:Closed", "Cooling:Water",
                 "Valve:Gate", "HV:Mirror1"):
        s.sim("free", name)
    for ioc in ("vacuum", "hv", "rf"):
        until(lambda: get(f"IOC:{ioc}:Stop") is not None, 20, ioc)
        put(f"IOC:{ioc}:Stop", 0)
    for name in ("HV:Mirror1", "HV:DriftTube", "HV:Source", "HV:MCP", "HV:Einzel", "Valve:Gate", "RF:Buncher:Output", "Pump:Source",
                 "HV:Mirror2", "Turbo:Trap"):
        until(lambda: get(name + ":Permit") == 1 and get(name + ":Ready") == 1, 40, name)
        put(name + ":OnOff", 0)
        put(name + ":Trip", 0)
    put("HV:Mirror1:Ramp", 1000)
    put("HV:Mirror2:Ramp", 1000)
    put("HV:DriftTube:Ramp", 500)
    put("HV:Source:Ramp", 1000)
    put("HV:MCP:Ramp", 500)
    put("HV:Einzel:Ramp", 1000)
    status("HV:Mirror1", "Off", 20)
    status("HV:DriftTube", "Off", 20)
    status("HV:Source", "Off", 20)
    status("Valve:Gate", "Closed", 20)
    yield


def hv_on(volts=1000):
    put("HV:Mirror1:VSet", volts)
    put("HV:Mirror1:OnOff", 1)
    status("HV:Mirror1", "On")


def raw(volts):
    return round(volts / 5000 * 32767)


# ---------------------------------------------------------------- normal use --
def test_first_start_writes_nothing_to_hardware(tmp_path):
    x = System(tmp_path)
    x.env["LAB_BASE_PORT"] = "6300"
    try:
        x.lab("start")
        time.sleep(14)                               # past the 10 s start-up wait
        assert [x.peek(b)["writes"] for b in ("WAGO1", "WAGO2", "HVPS1", "ISEG1", "RFGEN1")] == [0] * 5
    finally:
        x.lab("stop")


def test_supply_ramps_no_faster_than_set(s):
    put("HV:Mirror1:Ramp", 400)
    put("HV:Mirror1:VSet", 1200)
    t0 = time.time()
    put("HV:Mirror1:OnOff", 1)
    biggest, last = 0, 0
    while get("HV:Mirror1:Status", True) != "On":
        v = get("HV:Mirror1:Out")
        biggest, last = max(biggest, v - last), v
        assert time.time() - t0 < 10
        time.sleep(0.05)
    assert 2.5 < time.time() - t0 < 5                # 1200 V at 400 V/s
    assert biggest <= 400 * 0.2 * 2 + 1              # one or two .2 s steps between looks
    until(lambda: abs(get("HV:Mirror1:VMon") - 1200) < 5, 3)
    assert s.peek("WAGO2")["ao"][0] == raw(1200)


@pytest.mark.parametrize("name", ["HV:Mirror1", "HV:DriftTube", "HV:Source"])
def test_long_ramp_reaches_the_value_asked_for(s, name):
    """Readback lag during a ramp must not be taken for a front-panel change."""
    put(name + ":Ramp", 300)
    put(name + ":VSet", 2400)
    put(name + ":OnOff", 1)
    end = time.time() + 25
    while get(name + ":Status", True) != "On":
        assert get(name + ":Ready") == 1 and get(name + ":VSet") == 2400
        assert time.time() < end
        time.sleep(0.1)
    until(lambda: abs(get(name + ":VMon") - 2400) < 5, 3)


def test_limits_are_enforced(s):
    put("HV:Mirror1:VSet", 99999)
    assert get("HV:Mirror1:VSet") == 4200
    put("HV:Mirror1:VSet", -50)
    assert get("HV:Mirror1:VSet") == 0


def test_supply_with_own_output_switch(s):
    put("HV:DriftTube:VSet", 500)
    put("HV:DriftTube:OnOff", 1)
    status("HV:DriftTube", "On")
    until(lambda: s.peek("HVPS1")["text"].get("OUTP") == 1, 3)
    put("HV:DriftTube:OnOff", 0)
    status("HV:DriftTube", "Off")
    until(lambda: s.peek("HVPS1")["text"]["OUTP"] == 0, 3)


# ------------------------------------------------------------------ interlocks --
def test_bad_vacuum_trips_hv_and_it_stays_off(s):
    hv_on()
    t0 = time.time()
    s.sim("set", "Pressure:Trap", 1e-3)
    t = until(lambda: s.peek("WAGO2")["ao"][0] == 0, 5, "output at 0") - t0
    assert t < 3                                     # gauge is read once a second
    status("HV:Mirror1", "Tripped", 3)
    s.sim("free", "Pressure:Trap")
    until(lambda: get("HV:Mirror1:Permit") == 1, 30)
    time.sleep(2)
    assert s.peek("WAGO2")["ao"][0] == 0             # good vacuum again: still off
    put("HV:Mirror1:OnOff", 1)                       # a person switches it on
    status("HV:Mirror1", "On")
    assert get("HV:Mirror1:Trip") == 0


def test_cage_door_trips_within_a_second(s):
    hv_on()
    t0 = time.time()
    s.sim("set", "Cage:Closed", 0)
    assert until(lambda: s.peek("WAGO2")["ao"][0] == 0, 5) - t0 < 1.5


def test_gauge_switched_off_is_not_good_vacuum(s):
    """0 V through the usual formula is 5e-12 mbar. It must block, not permit."""
    s.sim("off", "Pressure:Source")
    until(lambda: get("Pressure:Source.SEVR") == 3, 5, "INVALID")
    until(lambda: get("Valve:Gate:Permit") == 0, 1.5)
    put("Valve:Gate:OnOff", 1)
    time.sleep(1)
    assert s.peek("WAGO1")["do"][2] == 0


def test_serial_gauge_off_and_wrong_checksum_block(s):
    s.sim("off", "Pressure:Trap")
    until(lambda: get("HV:Mirror1:Permit") == 0, 5)
    s.sim("free", "Pressure:Trap")
    until(lambda: get("HV:Mirror1:Permit") == 1, 30)
    s.sim("garble", "GAUGE1")
    until(lambda: get("HV:Mirror1:Permit") == 0, 5)


def test_losing_the_vacuum_ioc_trips_hv(s):
    hv_on()
    os.kill(s.pid("vacuum"), signal.SIGKILL)
    until(lambda: s.peek("WAGO2")["ao"][0] == 0, 40, "HV off without vacuum data")


def test_frozen_vacuum_ioc_trips_hv(s):
    """The IOC hangs but its connections stay open, so nothing is 'disconnected' at once."""
    hv_on()
    pid = s.pid("vacuum")
    os.kill(pid, signal.SIGSTOP)
    try:
        t0 = time.time()
        t = until(lambda: s.peek("WAGO2")["ao"][0] == 0, 60) - t0
        assert t < 6, f"took {t:.0f} s"
    finally:
        os.kill(pid, signal.SIGCONT)


def test_unplugged_gauge_trips_hv(s):
    hv_on()
    s.sim("unplug", "GAUGE1")
    until(lambda: s.peek("WAGO2")["ao"][0] == 0, 8)


def test_stop_button(s):
    hv_on()
    put("IOC:hv:Stop", 1)
    until(lambda: s.peek("WAGO2")["ao"][0] == 0, 1.5)
    put("IOC:hv:Stop", 0)
    time.sleep(1.5)
    assert s.peek("WAGO2")["ao"][0] == 0


def test_stop_closes_the_valve_but_keeps_the_pump(s):
    put("Pump:Source:OnOff", 1)
    put("Valve:Gate:OnOff", 1)
    status("Valve:Gate", "Open")
    put("IOC:vacuum:Stop", 1)
    until(lambda: s.peek("WAGO1")["do"][:3] == [1, 0, 0], 2)


def test_valve_closes_on_bad_vacuum_and_reports_a_stuck_valve(s):
    put("Valve:Gate:OnOff", 1)
    status("Valve:Gate", "Open")
    s.sim("set", "Pressure:Source", 1e-2)
    status("Valve:Gate", "Tripped", 6)
    assert s.peek("WAGO1")["do"][2] == 0
    s.sim("free", "Pressure:Source")
    until(lambda: get("Valve:Gate:Permit") == 1, 30)
    s.sim("off", "Valve:Gate")                       # end switches frozen
    put("Valve:Gate:OnOff", 1)
    status("Valve:Gate", "Fault", 10)


# ------------------------------------------------- restarts and lost connections --
def test_ioc_restart_does_not_disturb_running_hv(s):
    hv_on(1500)
    before = s.peek("WAGO2")["writes"]
    s.lab("restart", "hv")
    for _ in range(60):
        assert s.peek("WAGO2")["ao"][0] == raw(1500)
        time.sleep(0.1)
    status("HV:Mirror1", "On")
    assert abs(get("HV:Mirror1:VSet") - 1500) < 0.5
    assert s.peek("WAGO2")["writes"] == before       # not even a repeated write


def test_wago_power_cycle_leaves_hv_off(s):
    hv_on()
    s.sim("reboot", "WAGO2")
    status("HV:Mirror1", "Off", 15)
    time.sleep(5)
    assert s.peek("WAGO2")["ao"][0] == 0
    assert get("HV:Mirror1:OnOff") == 0


def test_network_cable_out_and_back(s):
    hv_on()
    s.sim("unplug", "WAGO2")
    status("HV:Mirror1", "Offline", 10)
    put("HV:Mirror1:VSet", 3000)                     # typed while blind
    put("HV:Mirror1:OnOff", 0)
    s.sim("plug", "WAGO2")
    status("HV:Mirror1", "On", 40)                   # shows what the hardware is really doing
    assert s.peek("WAGO2")["ao"][0] == raw(1000)
    assert abs(get("HV:Mirror1:VSet") - 1000) < 1


def test_stored_voltage_on_a_switched_off_supply_stays_off(s):
    s.sim("poke", "HVPS1", "VOLT", 1000)
    s.lab("restart", "hv")
    until(lambda: get("HV:DriftTube:Ready") == 1, 20)
    time.sleep(3)
    t = s.peek("HVPS1")["text"]
    assert t.get("OUTP", 0) == 0
    status("HV:DriftTube", "Off")


def test_change_on_the_front_panel_is_followed(s):
    s.sim("poke", "RFGEN1", "SOUR1:FREQ", 512000)
    until(lambda: get("RF:Buncher:Frequency") == 512000, 8)
    put("RF:Buncher:Frequency", 600000)
    until(lambda: s.peek("RFGEN1")["text"]["SOUR1:FREQ"] == 600000, 3)
    time.sleep(4)
    assert get("RF:Buncher:Frequency") == 600000


# ----------------------------------------------------- iseg supplies and TPG gauges --
def test_iseg_channel(s):
    put("HV:Source:VSet", 1500)
    put("HV:Source:OnOff", 1)
    status("HV:Source", "On")
    t = s.peek("ISEG1")["text"]
    assert t["SET0"] == 1500 and t["ON0"] == 1 and t.get("ON1", 0) == 0
    until(lambda: abs(get("HV:Source:VMon") - 1500) < 2, 3)
    until(lambda: abs(get("HV:Source:IMon") - 1.5) < 0.1, 3)
    s.sim("set", "Cage:Closed", 0)
    until(lambda: s.peek("ISEG1")["text"]["ON0"] == 0 and s.peek("ISEG1")["text"]["SET0"] == 0, 4, "off")


def test_negative_supply_shows_the_magnitude(s):
    put("HV:MCP:VSet", 800)
    put("HV:MCP:OnOff", 1)
    status("HV:MCP", "On")
    assert s.peek("ISEG1")["text"]["SET1"] == -800
    until(lambda: abs(get("HV:MCP:VMon") - 800) < 2, 3)
    s.lab("restart", "hv")
    status("HV:MCP", "On", 25)
    assert s.peek("ISEG1")["text"]["SET1"] == -800


def test_iseg_with_a_stored_voltage_but_off_stays_off(s):
    s.sim("poke", "ISEG1", "SET0", 900)
    s.lab("restart", "hv")
    until(lambda: get("HV:Source:Ready") == 1, 20)
    time.sleep(3)
    assert s.peek("ISEG1")["text"].get("ON0", 0) == 0


def test_tpg_gauge_reads_and_blocks_when_off(s):
    s.sim("set", "Pressure:RFQ", 4.2e-3)
    until(lambda: abs(get("Pressure:RFQ") - 4.2e-3) < 1e-5, 4)
    s.sim("off", "Pressure:RFQ")
    until(lambda: get("Pressure:RFQ.SEVR") == 3 and get("RF:Buncher:Output:Permit") == 0, 5)


# -------------------------------------------- pump drives and own texts --
def test_turbo_pump_over_its_serial_line(s):
    s.sim("set", "Pressure:Foreline", 0.02)
    until(lambda: get("Turbo:Trap:Permit") == 1, 5)
    put("Turbo:Trap:OnOff", 1)
    status("Turbo:Trap", "On")
    assert s.peek("TURBO1")["text"]["PUMP1"] == 1
    until(lambda: get("Turbo:Trap:Speed") > 1000, 20)
    until(lambda: get("Turbo:Trap:Power") > 5, 5)
    s.sim("garble", "TURBO1")                                 # wrong checksums must not be believed
    until(lambda: get("Turbo:Trap:Speed.SEVR") == 3, 8)
    s.sim("plug", "TURBO1")
    until(lambda: get("Turbo:Trap:Speed.SEVR") == 0, 8)
    status("Turbo:Trap", "On")
    s.sim("set", "Pressure:Foreline", 0.3)
    status("Turbo:Trap", "Tripped")
    until(lambda: s.peek("TURBO1")["text"]["PUMP1"] == 0, 5)


def test_instrument_with_its_own_texts_and_line_ending(s):
    until(lambda: abs(get("Delay:Capture") - 12.5e-6) < 1e-9, 8, "takes the value of the instrument")
    put("Delay:Capture", 20e-6)
    until(lambda: s.peek("DELAY1")["text"]["OWN DELAY:CAPTURE"] == 20e-6, 5)
    until(lambda: abs(get("Delay:Capture:RBV") - 20e-6) < 1e-9, 5)


def test_a_pulse_output_goes_back_by_itself(s, tmp_path):
    system = System(tmp_path)
    system.env["LAB_BASE_PORT"] = "6300"
    f = tmp_path / "pulse.yaml"
    f.write_text("""
prefix: "PULSE:"
devices:
  W: {type: wago, address: "10.0.0.1:502", ioc: one, do: 2, ao: 2, verified: no}
groups:
  A:
    Reset: {kind: switch, device: W, do: 0, pulse: 2}
    Blind: {kind: supply, device: W, ao: 1, range: 1000, max: 800, ramp: 400}
""")
    import epics
    old = os.environ["EPICS_CA_ADDR_LIST"]
    run = lambda *w: subprocess.run([sys.executable, "-m", "labepics", "--config", str(f), *w], env=system.env, cwd=ROOT,
                                    capture_output=True, text=True).stdout
    ask = lambda pv: subprocess.run([str(next((ROOT / "support/base/bin").glob("*/caget"))), "-t", "-w", "3", "PULSE:" + pv],
                                    env={**system.env, "EPICS_CA_ADDR_LIST": "127.0.0.1:6300"}, capture_output=True, text=True).stdout.strip()
    say = lambda pv, v: subprocess.run([str(next((ROOT / "support/base/bin").glob("*/caput"))), "-t", "-w", "3", "PULSE:" + pv, str(v)],
                                       env={**system.env, "EPICS_CA_ADDR_LIST": "127.0.0.1:6300"}, capture_output=True, text=True)
    try:
        out = run("start")
        assert "!" not in out, out
        until(lambda: ask("Reset:Status") == "Off" and ask("Blind:Status") == "Off", 20)
        say("Reset:OnOff", 1)
        until(lambda: json.loads(run("simulate", "peek", "W"))["do"][0] == 1, 2)
        until(lambda: json.loads(run("simulate", "peek", "W"))["do"][0] == 0, 5, "pulse ends")
        until(lambda: ask("Reset:Status") == "Off", 3)
        say("Blind:VSet", 500)
        say("Blind:OnOff", 1)
        until(lambda: ask("Blind:Status") == "On", 10)
        assert abs(float(ask("Blind:VMon")) - 500) < 1               # no monitor input: repeats the output
    finally:
        run("stop")
        os.environ["EPICS_CA_ADDR_LIST"] = old
        del epics


# --------------------------------------------- procedures, tuning, logbook --
def test_procedure_runs_and_cleans_up_after_a_trip(s):
    for n in ("Source", "Trap"):
        s.sim("set", f"Pressure:{n}", 1e-7)
    out = s.lab("procedure", "High voltage up", "--yes")
    assert "Finished" in out
    assert get("HV:MCP:VSet") == 1500 and get("HV:Mirror1:Status", True) == "On"
    out = s.lab("procedure", "High voltage down", "--yes")
    assert "Finished" in out and get("HV:Mirror1:Status", True) == "Off"
    p = subprocess.Popen([sys.executable, "-m", "labepics", "procedure", "High voltage up", "--yes"], env=s.env, cwd=ROOT,
                         stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    status("HV:Mirror1", "Ramping", 20)
    s.sim("set", "Cage:Closed", 0)
    out, _ = p.communicate(timeout=40)
    assert p.returncode != 0 and "no longer on" in out and "cleanup" in out
    assert all(get(f"HV:{n}:OnOff") == 0 for n in ("Source", "Einzel", "Mirror1", "Mirror2", "DriftTube", "MCP"))


def test_procedure_stops_when_a_question_is_answered_with_no(s):
    r = subprocess.run([sys.executable, "-m", "labepics", "procedure", "High voltage up"], env=s.env, cwd=ROOT, input="n\n",
                       capture_output=True, text=True, timeout=60)
    assert r.returncode != 0 and "answered with No" in r.stdout + r.stderr and get("HV:Mirror1:OnOff") == 0


def test_tuning_finds_the_top_of_two_voltages(s):
    for n in ("Source", "Trap"):
        s.sim("set", f"Pressure:{n}", 1e-7)
    for n, v in (("Einzel", 760), ("Source", 1850)):
        put(f"HV:{n}:VSet", v)
        put(f"HV:{n}:OnOff", 1)
        status(f"HV:{n}", "On", 20)
    out = s.lab("tune", "Detector:Counts", "HV:Einzel=650..1050", "HV:Source=1700..2300", "--points", "30", "--average", "2", "--settle", "0.6")
    assert "Improved" in out, out
    assert abs(get("HV:Einzel:VSet") - 850) < 25 and abs(get("HV:Source:VSet") - 2000) < 60
    assert "may only be set" in s.lab("tune", "Detector:Counts", "HV:Einzel=0..9999", ok=False)


def test_map_visits_every_point_and_goes_back(s):
    for n in ("Source", "Trap"):
        s.sim("set", f"Pressure:{n}", 1e-7)
    for n, v in (("Einzel", 800), ("Source", 1900)):
        put(f"HV:{n}:VSet", v)
        put(f"HV:{n}:OnOff", 1)
        status(f"HV:{n}", "On", 20)
    s.lab("map", "HV:Einzel", "800", "900", "3", "HV:Source", "1900", "2000", "2", "Detector:Counts", "--average", "1", "--settle", "0.6")
    rows = [r.split(",") for r in sorted((s.folder / "data/scans").glob("map*.csv"))[-1].read_text().splitlines()[1:]]
    assert {(r[1], r[3]) for r in rows} == {(a, b) for a in ("800", "850", "900") for b in ("1900", "2000")}
    until(lambda: get("HV:Einzel:VSet") == 800 and get("HV:Source:VSet") == 1900, 3)


def test_watcher_writes_trips_into_the_logbook_without_a_screen(s):
    s.lab("note", "test", "note", "42")
    put("HV:Einzel:VSet", 300)
    put("HV:Einzel:OnOff", 1)
    status("HV:Einzel", "On")
    s.sim("set", "Cage:Closed", 0)
    status("HV:Einzel", "Tripped")
    until(lambda: "HV:Einzel,2,Tripped" in s.lab("logbook"), 8)
    assert "test note 42" in s.lab("logbook", "note", "42")


# ------------------------------------------------------------------- tools --
def test_probe_compares_the_modules_with_the_file(s, tmp_path):
    out = s.lab("probe")
    assert out.count(" ok ") == 10, out
    wrong = tmp_path / "wrong.yaml"
    wrong.write_text((ROOT / "mylab.yaml").read_text().replace("ai: 12, ao: 8", "ai: 16, ao: 8"))
    out = s.lab("--config", str(wrong), "probe", "WAGO2", ok=False)
    assert "ai is 16 in mylab.yaml but 12 on the rail" in out


def test_snapshot_restores_values_but_switches_nothing_on(s):
    put("HV:Einzel:VSet", 777)
    s.lab("snapshot", "save", "t1")
    put("HV:Einzel:VSet", 300)
    assert "777" in s.lab("snapshot", "compare", "t1")
    s.lab("snapshot", "load", "t1")
    assert get("HV:Einzel:VSet") == 777 and get("HV:Einzel:OnOff") == 0


def test_scan_finds_the_best_voltage_and_puts_the_old_one_back(s):
    put("HV:Einzel:VSet", 500)
    put("HV:Einzel:OnOff", 1)
    status("HV:Einzel", "On")
    s.lab("scan", "HV:Einzel", "750", "950", "5", "Detector:Counts", "--average", "3")
    path = sorted((s.folder / "data/scans").glob("scan*.csv"))[-1]
    rows = [r.split(",") for r in path.read_text().splitlines()[1:]]
    assert max(rows, key=lambda r: float(r[3]))[1] == "850"
    until(lambda: get("HV:Einzel:VSet") == 500, 3)


def test_scan_stops_on_a_trip(s):
    put("HV:Einzel:VSet", 500)
    put("HV:Einzel:OnOff", 1)
    status("HV:Einzel", "On")
    p = subprocess.Popen([sys.executable, "-m", "labepics", "scan", "HV:Einzel", "600", "1000", "30", "Detector:Counts"],
                         env=s.env, cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    time.sleep(6)
    s.sim("set", "Cage:Closed", 0)
    out, _ = p.communicate(timeout=20)
    assert p.returncode != 0 and "not on" in out
    assert s.peek("WAGO2")["ao"][2] == 0


def test_scan_refuses_values_above_the_limit(s):
    assert "may only be set" in s.lab("scan", "HV:Einzel", "0", "9000", "5", "Detector:Counts", ok=False)


def test_web_page_shows_values_and_refuses_writes(s):
    import urllib.error
    import urllib.request
    url = f"http://127.0.0.1:{8080 + int(PORT) - 5100}/"
    until(lambda: b"mbar" in urllib.request.urlopen(url + "values.json", timeout=3).read(), 10)
    assert b"<!DOCTYPE html>" in urllib.request.urlopen(url, timeout=3).read()
    with pytest.raises(urllib.error.HTTPError) as e:
        urllib.request.urlopen(urllib.request.Request(url, data=b"HV:Einzel:OnOff=1"), timeout=3)
    assert e.value.code == 501


def test_every_page_of_the_screen_opens(s):
    code = """
import os, sys, time
from labepics import model, generate
lab = model.load('mylab.yaml'); plan = generate.Plan(lab, False, int(os.environ['LAB_BASE_PORT']))
os.environ.update(plan.client_env())
import labepics.gui.window as gw, pyqtgraph as pg
app = pg.mkQApp(); w = gw.Window(lab, plan); w.show()
def spin(t):
    e = time.time() + t
    while time.time() < e: app.processEvents(); time.sleep(.01)
spin(3)
for theme in range(2):
    for i in range(len(w.pages)): w.show_page(i); spin(.4)
    w.toggle_theme()
for name in lab.channels: w.open_channel(name)
spin(2.5)
assert w.hub.value('Pressure:Trap') is not None
print('all pages fine')
"""
    r = subprocess.run([sys.executable, "-c", code], env={**s.env, "QT_QPA_PLATFORM": "offscreen"}, cwd=ROOT,
                       capture_output=True, text=True, timeout=90)
    assert "all pages fine" in r.stdout and "Traceback" not in r.stderr, r.stderr[-2000:]


# ------------------------------------------------------------------- the rest --
def test_internal_values_cannot_be_written(s):
    import epics
    pv = epics.PV("LAB:HV:Mirror1:Out", connection_timeout=3)
    assert pv.wait_for_connection(3) and not pv.write_access and pv.read_access
    assert epics.PV("LAB:HV:Mirror1:VSet", connection_timeout=3).get_ctrlvars(timeout=3) is not None


def test_logger_records_values_and_gaps(s):
    s.sim("set", "Pressure:Source", 3e-5)
    time.sleep(3)
    s.lab("stop", "vacuum")
    time.sleep(3)
    s.lab("start")
    text = s.lab("history", "Pressure:Source", "--hours", "1")
    assert "minor" in text and "disconnected" in text


def test_real_hardware_needs_every_box_verified(s):
    out = s.lab("start", "--hardware", ok=False)
    assert "Not starting on real hardware" in out and "WAGO1" in out


def test_checksum_matches_the_gauge_manual():
    from labepics.sim import crc16
    ask = bytes.fromhex("a55000000100") + bytes(16)
    answer = bytes.fromhex("a57000000100") + b"Atmigraf100" + bytes(5)
    assert crc16(ask) == bytes.fromhex("69ef") and crc16(answer) == bytes.fromhex("c8ce")
    assert struct.calcsize("<f") == 4
