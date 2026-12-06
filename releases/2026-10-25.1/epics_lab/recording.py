import hashlib
import csv
import html
import json
import math
import re
import time
from pathlib import Path

from . import __version__
from .ioc import ROOT


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def save_bundle(path, config, snapshots, commands=()):
    path = Path(path)
    path.mkdir(parents=True, exist_ok=False)
    try:
        (path / "config.json").write_text(json.dumps(config, indent=2) + "\n")
        with (path / "scalars.jsonl").open("w") as stream:
            for snapshot in snapshots:
                stream.write(json.dumps(snapshot, allow_nan=False) + "\n")
        with (path / "commands.jsonl").open("w") as stream:
            for command in commands:
                stream.write(json.dumps(command, allow_nan=False) + "\n")
        (path / "events.jsonl").write_text(json.dumps({"kind": "record_saved", "timestamp": time.time(), "samples": len(snapshots)}) + "\n")
        files = {name: digest(path / name) for name in ("config.json", "scalars.jsonl", "commands.jsonl", "events.jsonl")}
        source_hashes = {str(source.relative_to(ROOT)): digest(source) for source in sorted((ROOT / "epics_lab").rglob("*.py")) if not source.name.startswith("._")}
        manifest = {"schema_version": 1, "release": __version__, "evidence_class": "IOC_CLIENT_SIM", "created_utc_epoch": time.time(), "samples": len(snapshots), "raw_file_references": [], "source_hashes": source_hashes, "catalogue_sha256": digest(ROOT / "epics_lab/data/cases.json"), "files": files, "state": "complete"}
        (path / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
        report(path)
    except Exception as error:
        (path / "FAILED.txt").write_text(f"Recording incomplete: {type(error).__name__}: {error}\n")
        raise
    return path


def reopen(path):
    path = Path(path)
    manifest = json.loads((path / "manifest.json").read_text())
    if manifest.get("schema_version") != 1 or manifest.get("state") != "complete" or (path / "FAILED.txt").exists():
        raise ValueError("Bundle is incomplete")
    required = {"config.json", "scalars.jsonl", "commands.jsonl", "events.jsonl"}
    if not isinstance(manifest.get("files"), dict) or set(manifest["files"]) != required:
        raise ValueError("Bundle must declare every required file hash")
    for name, expected in manifest["files"].items():
        target = path / name
        if target.is_symlink() or target.resolve().parent != path.resolve() or not isinstance(expected, str) or not re.fullmatch(r"[0-9a-f]{64}", expected) or digest(target) != expected:
            raise ValueError(f"Bundle integrity failure: {name}")
    snapshots = [json.loads(line) for line in (path / "scalars.jsonl").read_text().splitlines()]
    if len(snapshots) != manifest["samples"]:
        raise ValueError("Bundle sample count mismatch")
    for snapshot in snapshots:
        if not isinstance(snapshot, dict) or not isinstance(snapshot.get("values"), dict) or type(snapshot.get("timestamp")) not in (int, float):
            raise ValueError("Bundle snapshot schema mismatch")
    return manifest, snapshots


def report(path):
    path = Path(path)
    manifest, snapshots = reopen(path)
    rows = []
    with (path / "scalars.csv").open("w", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["timestamp", "case_id", "pv_suffix", "value"])
        for snapshot in snapshots:
            for case_id, values in snapshot["values"].items():
                for suffix, value in values.items():
                    writer.writerow([snapshot["timestamp"], case_id, suffix, json.dumps(value)])
    trace = []
    trace_name = ""
    if snapshots:
        last = snapshots[-1]["values"]
        for candidate in ("PRESSURE:RB", "VOLTAGE:RB", "TEMP:RB", "RED:ACK", "TEMP", "DISTANCE", "ADC:NORM", "EVENT:COUNT", "HEARTBEAT"):
            selected = next((case_id for case_id, values in last.items() if candidate in values), None)
            if selected:
                trace_name = f"Case {selected} {candidate}"
                trace = [(sample["timestamp"], sample["values"].get(selected, {}).get(candidate)) for sample in snapshots]
                trace = [(stamp, value) for stamp, value in trace if isinstance(value, (int, float))]
                break
    if trace:
        minimum = min(value for _, value in trace)
        maximum = max(value for _, value in trace)
        duration = max(1e-9, trace[-1][0] - trace[0][0])
        span = maximum - minimum or 1
        points = " ".join(f"{60 + 680 * (stamp - trace[0][0]) / duration:.2f},{230 - 180 * (value - minimum) / span:.2f}" for stamp, value in trace)
        svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 290"><rect width="800" height="290" fill="white"/><text x="60" y="25" font-family="sans-serif" font-size="18">{html.escape(trace_name)} · synthetic recorded values</text><path d="M60 45V230H750" fill="none" stroke="#555"/><polyline points="{points}" fill="none" stroke="#176b65" stroke-width="3"/><text x="60" y="265" font-family="sans-serif" font-size="14">Elapsed time 0 .. {duration:.3g} s · values {minimum:.4g} .. {maximum:.4g}</text></svg>'
        (path / "trend.svg").write_text(svg)
    if snapshots:
        for case_id, values in snapshots[-1]["values"].items():
            for suffix, value in values.items():
                rows.append(f"<tr><td>{html.escape(case_id)}</td><td>{html.escape(suffix)}</td><td>{html.escape(str(value))}</td></tr>")
    document = '<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>EPICS simulation result</title><style>body{font:16px system-ui;max-width:1100px;margin:2rem auto;padding:1rem}td,th{border-bottom:1px solid #ddd;padding:.5rem;text-align:left}table{width:100%}</style><h1>EPICS simulation result</h1>'
    if snapshots and {"1", "6"}.issubset(snapshots[-1]["values"]):
        last = snapshots[-1]["values"]
        summary = (("Red LED / 红灯", f"{last['1']['RED:ACK']:.0f}% ACK"),
                   ("Green LED / 绿灯", f"{last['1']['GREEN:ACK']:.0f}% ACK"),
                   ("Button count / 按键计数", str(last['6']['EVENT:COUNT'])))
        document += '<h2>Your saved first lesson / 保存的第一课</h2><div style="display:flex;flex-wrap:wrap;gap:14px">'
        for label, value in summary:
            document += f'<section style="background:#edf5f2;padding:18px;min-width:180px;border-radius:8px"><div>{label}</div><strong style="font-size:30px">{html.escape(value)}</strong></section>'
        document += '</div><p>These are the last values when you saved. They stay available after the simulator stops.<br>这些是保存时的最后数值，结束模拟后仍可查看。</p><p>ACK is the accepted simulated setting, not measured light brightness. / ACK 是模拟器接受的设置，并非实测亮度。</p>'
    elif snapshots:
        from .recipes import RECIPES
        from .lab_models import MODEL_INFO, SPECS
        document += '<h2>Your saved controls and observations / 保存的控制与观察</h2>'
        for case_id, values in snapshots[-1]["values"].items():
            if case_id in RECIPES:
                profile = RECIPES[case_id]
                name = profile["title_en"] + " / " + profile["title_zh"]
                readbacks = profile["readbacks"]
            elif case_id in MODEL_INFO:
                profile = MODEL_INFO[case_id]
                name = profile["title_en"] + " / " + profile["title_zh"]
                readbacks = [dict(SPECS[case_id][suffix], suffix=suffix) for suffix in profile["readbacks"]]
            else:
                continue
            document += f'<h3>{html.escape(name)}</h3><p>Quality / 数据质量: {html.escape(str(values.get("QUALITY", "unavailable")))}</p><div style="display:flex;flex-wrap:wrap;gap:12px">'
            for readback in readbacks:
                label = (readback.get("label_en") or readback["suffix"]) + " / " + (readback.get("label_zh") or readback["suffix"])
                value = values.get(readback["suffix"], "unavailable")
                text = f"{value:.6g}" if isinstance(value, float) else str(value)
                if isinstance(value, list) and len(value) > 8:
                    text = str(value[:8]) + " … (full array below / 完整数组见下表)"
                history = [sample["values"][case_id].get(readback["suffix"]) for sample in snapshots if case_id in sample["values"] and sample["values"][case_id].get("QUALITY") == "GOOD"]
                numeric_history = [item for item in history if isinstance(item, (int, float)) and math.isfinite(item)]
                detail = ""
                if numeric_history:
                    detail = f"Recorded range / 记录范围: {min(numeric_history):.6g} … {max(numeric_history):.6g}"
                elif isinstance(value, str):
                    earlier = next((item for item in reversed(history) if isinstance(item, str) and item and item != value), None)
                    if earlier:
                        detail = "Earlier saved value / 之前记录值: " + earlier
                document += f'<section style="background:#edf5f2;padding:14px;min-width:160px;max-width:320px;border-radius:8px;overflow-wrap:anywhere"><div>{html.escape(label)}</div><strong style="font-size:23px">{html.escape(text)} {html.escape(readback.get("unit", ""))}</strong><div>{html.escape(detail)}</div></section>'
            document += '</div>'
        document += '<p>These are saved model values, not physical measurements. / 这是保存的模型数值，并非实物测量。</p>'
    document += f"<p>{manifest['samples']} snapshots · IOC_CLIENT_SIM · hardware unverified</p><p>Configuration reopening is read only. This report issues no device commands.</p><table><tr><th>Case</th><th>PV suffix</th><th>Last recorded value</th></tr>{''.join(rows)}</table></html>"
    if trace:
        document = document.replace("<table>", '<p><a href="scalars.csv">Scalar CSV</a> · <a href="trend.svg">Editable trend SVG</a></p><img src="trend.svg" alt="Recorded synthetic trend" style="max-width:100%"><table>', 1)
    (path / "report.html").write_text(document)
    return path / "report.html"
