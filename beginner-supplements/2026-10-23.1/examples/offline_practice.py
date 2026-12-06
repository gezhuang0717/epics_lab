#!/usr/bin/env python3
"""Twelve bounded synthetic exercises. Standard library only; no device/network I/O."""
import argparse
import csv
import hashlib
import html
import json
import math
import platform
from datetime import datetime, timezone
from pathlib import Path


def require(ok, message):
    if not ok:
        raise AssertionError(message)


def ohms():
    rows = []
    for resistor in (330, 470, 680, 1000):
        current = (3.3 - 2.0) / resistor
        rows.append({"resistor_ohm": resistor, "estimated_current_mA": current * 1000,
                     "resistor_power_mW": current * current * resistor * 1000})
    require(math.isclose(rows[2]["estimated_current_mA"], 1.9117647058823528), "Ohm calculation")
    return rows, "Assumed 3.3 V source and 2.0 V LED drop; illustrative calculation, not approved wiring."


def debounce():
    # Three consecutive equal samples accept a change; one count on a rising edge.
    raw = [0, 0, 0, 1, 0, 1, 1, 1, 1, 0, 1, 0, 0, 0, 1, 1, 1]
    state = candidate = streak = count = 0
    rows = []
    for i, value in enumerate(raw):
        streak = streak + 1 if value == candidate else 1
        candidate = value
        if streak >= 3 and state != candidate:
            state = candidate
            count += int(state == 1)
        rows.append({"sample": i, "raw": value, "filtered": state, "count": count})
    require(count == 2, "Bouncing press should yield exactly two accepted rising edges")
    return rows, "A sampled teaching filter; physical bounce and polling rate require measurement."


def adc():
    def voltage(code):
        if type(code) is not int or not 0 <= code <= 1023:
            raise ValueError("expected integer 0..1023")
        return code * 3.3 / 1023  # Endpoint-scale convention, not a transfer-function specification.
    for bad in (-1, 1024, 1.5, True):
        try:
            voltage(bad)
        except ValueError:
            continue
        raise AssertionError("invalid ADC code accepted")
    rows = [{"code": x, "endpoint_scaled_V": voltage(x)} for x in (0, 1, 256, 512, 768, 1023)]
    require(rows[0]["endpoint_scaled_V"] == 0 and rows[-1]["endpoint_scaled_V"] == 3.3, "ADC endpoints")
    return rows, "Assumed 10-bit code and 3.3 V reference. Code scaling is not calibration or proof of a board's ADC."


def smoothing():
    raw = [10, 10, 11, 9, 10, 20, 20, 20, 20]
    rows = [{"sample": i, "raw": x, "mean_3": sum(raw[max(0, i-2):i+1]) / len(raw[max(0, i-2):i+1])}
            for i, x in enumerate(raw)]
    require(rows[5]["mean_3"] < 20 and rows[7]["mean_3"] == 20, "Moving mean must lag the step")
    return rows, "Smoothing trades noise reduction for delay; this deterministic trace is synthetic."


def pwm():
    def timing(duty):
        if not math.isfinite(duty) or not 0 <= duty <= 100:
            raise ValueError("duty must be finite and between 0 and 100")
        return 0.5 * duty / 100  # Period of 2 kHz in milliseconds.
    rows = [{"duty_percent": d, "period_ms": 0.5, "high_time_ms": timing(d)} for d in (0, 25, 50, 75, 100)]
    require(rows[1]["high_time_ms"] == 0.125, "PWM unit conversion")
    for bad in (-1, 101, float("nan")):
        try:
            timing(bad)
        except ValueError:
            continue
        raise AssertionError("invalid duty accepted")
    return rows, "PWM toggles logic levels. It is not a general analog-voltage output."


class Trainer:
    def __init__(self):
        self.led = 0
        self.button = 0
        self.count = 0

    def query(self, line):
        if len(line) > 64:
            return "ERR LENGTH"
        if not line.endswith("\n") or "\n" in line[:-1]:
            return "ERR FRAME"
        try:
            line.encode("ascii")
        except UnicodeEncodeError:
            return "ERR ENCODING"
        cmd = line[:-1].removesuffix("\r")
        if cmd == "ID?":
            return "OFFLINE_TRAINER,1.0"
        if cmd == "LED?":
            return str(self.led)
        if cmd in ("LED 0", "LED 1"):
            self.led = int(cmd[-1])
            return "OK"
        if cmd == "BUTTON?":
            return str(self.button)
        if cmd == "COUNT?":
            return str(self.count)
        if cmd == "COUNT RESET":
            self.count = 0
            return "OK"
        return "ERR UNKNOWN_COMMAND"


def protocol():
    device = Trainer()
    commands = ["ID?\n", "LED 1\n", "LED?\n", "BUTTON?\n", "COUNT?\n", "COUNT RESET\n",
                "LED 2\n", "BOGUS\n", "LED 0", "LED 0\nLED 1\n", "x" * 65 + "\n", "灯\n"]
    rows = [{"request": c, "reply": device.query(c)} for c in commands]
    require(device.led == 1, "Invalid frames must not change output")
    require(rows[6]["reply"].startswith("ERR") and rows[8]["reply"] == "ERR FRAME", "Protocol rejection")
    return rows, "In-memory line contract only; no bytes are sent to firmware or a serial port."


def stale():
    last_good = 0.0
    rows = [{"now_s": t, "value": 22.5, "age_s": t-last_good,
             "quality": "GOOD" if t-last_good <= 2 else "STALE"} for t in (0, 1, 2, 3, 4)]
    require(rows[-1]["value"] == rows[0]["value"] and rows[-1]["quality"] == "STALE", "Retained value is not fresh")
    return rows, "A displayed number stays unchanged while its freshness becomes invalid."


def late_reply():
    pending = (1, 2)  # Generation and request sequence after request 1 timed out.
    events = [(1, 1), (1, 2), (0, 2)]
    rows = []
    for generation, sequence in events:
        accepted = (generation, sequence) == pending
        rows.append({"generation": generation, "sequence": sequence, "accepted": accepted})
    require([r["accepted"] for r in rows] == [False, True, False], "Late/old-session acknowledgement fence")
    return rows, "Sequence-aware protocol model; untagged serial protocols need a different resynchronization policy."


def ramp():
    actual, target, step = 0.0, 5.0, 0.5
    rows = []
    for i in range(14):
        fault = i >= 11
        if not fault:
            actual = min(target, actual + step)
        rows.append({"tick": i, "setpoint": target, "model_value": actual,
                     "state": "FAULT" if fault else ("ON" if actual == target else "RAMPING")})
    require(rows[9]["state"] == "ON" and rows[-1]["state"] == "FAULT", "Bounded ramp and latched fault")
    return rows, "Imaginary low-range supply model. Fault handling here is not a real supply discharge or interlock."


def scan():
    rows = []
    cancelled = False
    for i in range(11):
        if i == 6:
            cancelled = True
            break
        x = i / 10
        rows.append({"point": i, "setpoint": x, "synthetic_signal": math.exp(-((x-.3)/.2)**2)})
    require(cancelled and len(rows) == 6 and rows[-1]["point"] == 5, "Cancel must prevent subsequent points")
    return rows, "Finite synthetic scan cancelled before point 6; no output is sent to a device."


def camera_metadata():
    rows = [{"frame_id": i, "request_s": 1 + i, "exposure_start_s": 1.012 + i,
             "receive_s": 1.080 + i, "image": "synthetic-frame.svg"} for i in range(3)]
    require(rows[0]["request_s"] != rows[0]["exposure_start_s"], "Request time differs from exposure")
    return rows, "Invented times with a labelled synthetic frame; no camera or clock synchronization was tested."


def event_ids():
    ids = [2**53-1, 2**53, 2**53+1, 2**64-1]
    rows = [{"event_id_decimal": str(i), "float_roundtrip_equal": int(float(i)) == i} for i in ids]
    require(not rows[2]["float_roundtrip_equal"], "Demonstrate binary64 loss above exact integer range")
    require([int(r["event_id_decimal"]) for r in rows] == ids, "Decimal identifiers must round-trip exactly")
    return rows, "Store uint64 identifiers as exact integers in supported formats or explicit decimal strings; avoid float conversion."


CASES = {f.__name__: f for f in (ohms, debounce, adc, smoothing, pwm, protocol, stale, late_reply,
                                ramp, scan, camera_metadata, event_ids)}


def plot(rows, path):
    points = " ".join(f"{55+r['sample']*42},{215-r['raw']*130}" for r in rows)
    filtered = " ".join(f"{55+r['sample']*42},{215-r['filtered']*130}" for r in rows)
    path.write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="820" height="310" viewBox="0 0 820 310">
<rect width="820" height="310" fill="white"/><g font-family="sans-serif" font-size="16" fill="#14283f">
<text x="35" y="30">Synthetic button: raw and three-sample debounce</text>
<path d="M55 65V240H775" fill="none" stroke="#475569"/>
<polyline points="{points}" fill="none" stroke="#d97706" stroke-width="2"/>
<polyline points="{filtered}" fill="none" stroke="#0369a1" stroke-width="3"/>
<text x="55" y="275">Sample index / 采样序号</text><text x="500" y="275">Orange: raw · Blue: filtered</text>
<text x="20" y="220">0</text><text x="20" y="90">1</text>
<text x="55" y="300">SIMULATED DATA / 合成数据 — no physical button was measured</text></g></svg>''', encoding="utf-8")


def run(names, output):
    # Refuse overwriting a prior run, including a non-directory path.
    output.mkdir(parents=True, exist_ok=False)
    results = []
    for name in names:
        rows, note = CASES[name]()
        (output / f"{name}.json").write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        with (output / f"{name}.csv").open("w", newline="", encoding="utf-8") as stream:
            writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)
        results.append({"example": name, "rows": len(rows), "checks": "passed", "note": note})
        if name == "debounce":
            plot(rows, output / "debounce.svg")
    if "camera_metadata" in names:
        (output / "synthetic-frame.svg").write_text('''<svg xmlns="http://www.w3.org/2000/svg" width="640" height="240">
<rect width="640" height="240" fill="#17324d"/><circle cx="95" cy="115" r="50" fill="#eab308"/>
<g fill="white" font-family="sans-serif" font-size="21"><text x="175" y="90">SYNTHETIC FRAME / 合成图像</text>
<text x="175" y="135">Not a camera photograph</text><text x="175" y="170">不是相机实拍图</text></g></svg>''', encoding="utf-8")
    items = "".join(f"<li><strong>{r['example']}</strong>: {html.escape(r['note'])} "
                    f"<a href='{r['example']}.csv'>CSV</a> · <a href='{r['example']}.json'>JSON</a></li>" for r in results)
    figure = "<img src='debounce.svg' alt='Synthetic debounce trace' style='max-width:100%'>" if "debounce" in names else ""
    (output / "report.html").write_text(f"<!doctype html><html lang='en'><meta charset='utf-8'><title>Offline model results</title>"
        f"<body><h1>Offline synthetic results / 离线合成结果</h1><p>No hardware or EPICS network used.</p>"
        f"{figure}<ul>{items}</ul></body></html>", encoding="utf-8")
    hashes = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(output.iterdir())
              if p.is_file() and not p.name.startswith("._")}
    receipt = {"scope": "bounded offline Python models only", "time_utc": datetime.now(timezone.utc).isoformat(),
               "python": platform.python_version(), "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
               "results": results, "sha256": hashes, "hardware": "not accessed", "ioc_client": "not exercised"}
    (output / "receipt.json").write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"examples_passed": len(results), "output": str(output.resolve()), "scope": receipt["scope"]}))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--list", action="store_true")
    parser.add_argument("--case", choices=["all", *CASES], default="all")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.list:
        print("\n".join(CASES))
        return
    if args.output is None:
        parser.error("--output must name a new run directory")
    try:
        run(list(CASES) if args.case == "all" else [args.case], args.output)
    except FileExistsError:
        parser.error("output exists; choose a new directory to preserve the previous run")


if __name__ == "__main__":
    main()
