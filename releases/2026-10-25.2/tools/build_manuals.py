"""Build only the zero-to-one supplement with the existing local exporter."""
from datetime import datetime, timezone
import hashlib
import importlib.util
import json
from pathlib import Path
import re
import shutil
import sys

RELEASE = Path(__file__).resolve().parents[1]
PROJECT = RELEASE.parents[1]
EXPORTER = PROJECT / "releases/2026-10-25.1/tools/build_manual_library.py"
AUTHOR_PYTHON = Path("/Users/zhuang/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python3")


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def combine(language):
    content = RELEASE / "docs/content"
    start = (content / f"GETTING_STARTED_{language}.md").read_text()
    connections = (content / f"CONNECTIONS_{language}.md").read_text()
    assert start.startswith("# ") and connections.startswith("# ")
    connections = re.sub(r"\A# [^\n]+", "## " + ("8 Prepare the physical kit and cables" if language == "EN" else "8 准备实物套件与线缆"), connections, count=1)
    # Keep the connection chapter's original sections subordinate to chapter 8.
    lines = connections.splitlines()
    fenced = False
    for index, line in enumerate(lines[1:], 1):
        if line.startswith("```"):
            fenced = not fenced
        if not fenced and line.startswith("##"):
            lines[index] = "#" + line
    result = start.rstrip() + "\n\n" + "\n".join(lines).rstrip() + "\n"
    target = content / f"ZERO_TO_ONE_{language}.md"
    target.write_text(result)
    return target


def main():
    if shutil.disk_usage(PROJECT).free < 4 * 2**30:
        raise RuntimeError("Preserve the 4 GiB free-space reserve")
    if Path(sys.executable).absolute() != AUTHOR_PYTHON.absolute():
        raise RuntimeError(f"Use the bundled document interpreter: {AUTHOR_PYTHON}")
    spec = importlib.util.spec_from_file_location("existing_manual_exporter", EXPORTER)
    exporter = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(exporter)
    exporter_hash = digest(EXPORTER)
    exporter.ROOT = PROJECT
    exporter.EXPORTS = RELEASE / "docs/exports"
    exporter.QA = RELEASE / "evidence/manuals"
    exporter.PREVIOUS = PROJECT / "releases/2026-10-23.1"
    record = {"id": "ZERO_TO_ONE", "kind": "beginner-supplement",
              "title_en": "EPICS installation first experiment and kit connections",
              "title_zh": "EPICS 安装首次实验与套件接线手册"}
    # The exporter accepts lowercase IDs and adds the uppercase language suffix.
    record["id"] = "zero-to-one"
    for language in ("EN", "ZH"):
        record[f"source_{language.lower()}"] = str(combine(language).relative_to(PROJECT))
    receipts = []
    for language in ("en", "zh"):
        receipt = exporter.export(record, language, render=True, dpi=100)
        html = exporter.EXPORTS / f"zero-to-one_{language.upper()}.html"
        page = html.read_text().replace(f"../../site/manuals_{language}.html", "../../index.html")
        html.write_text(page)
        receipt["outputs"][str(html.relative_to(PROJECT))]["sha256"] = digest(html)
        receipt["outputs"][str(html.relative_to(PROJECT))]["bytes"] = html.stat().st_size
        receipt["inputs"].pop("tools/build_manual_library.py", None)
        receipt["inputs"][str(EXPORTER.relative_to(PROJECT))] = digest(EXPORTER)
        receipt["inputs"][str(Path(__file__).relative_to(PROJECT))] = digest(Path(__file__))
        for name in ("GETTING_STARTED", "CONNECTIONS"):
            path = RELEASE / f"docs/content/{name}_{language.upper()}.md"
            receipt["inputs"][str(path.relative_to(PROJECT))] = digest(path)
        receipt["generator"] = str(Path(__file__).relative_to(PROJECT))
        output = exporter.QA / "editions" / f"zero-to-one_{language.upper()}" / "BUILD.json"
        output.write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n")
        receipts.append(receipt)
        print(json.dumps({"language": language, "pages": {kind: row["pages"] for kind, row in receipt["rendered"].items()}}, ensure_ascii=False), flush=True)
    assert digest(EXPORTER) == exporter_hash, "Exporter changed during this build; rebuild before accepting"
    links = ""
    for language, title in (("EN", "English"), ("ZH", "中文")):
        formats = " · ".join(f'<a href="docs/exports/zero-to-one_{language}.{kind}">{kind.upper()}</a>' for kind in exporter.FORMATS)
        links += f"<h2>{title}</h2><p>{formats}</p>"
    (RELEASE / "index.html").write_text('''<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>EPICS from zero 从零开始</title>
<style>body{max-width:850px;margin:2rem auto;padding:1rem;font:19px/1.65 system-ui;color:#17252d;background:white}a{color:#075b7c}h1,h2{line-height:1.25}code{overflow-wrap:anywhere}</style>
<body><h1>EPICS from zero 从零开始</h1>
<p>Begin with the LED and button simulation. Then install on another computer, identify your kit, prepare cables, and record physical checks.</p>
<p>先完成 LED 与按钮模拟，再学习新电脑安装、套件辨认、线缆准备与实物检查。</p>
''' + links + '''<h2>File lists 文件清单</h2>
<p><a href="file-lists/README_EN.md">File map EN</a> · <a href="file-lists/README_ZH.md">中文文件地图</a></p>
<p><a href="file-lists/ALL_PROJECT_FILES.csv">All project files CSV</a> · <a href="file-lists/ALL_PROJECT_FILES.txt">TXT</a> · <a href="file-lists/CASE_SOURCE_DEVICE_PV_TEST_MANUAL.csv">41 cases and 923 PVs</a></p>
<h2>First experiment 第一次实验</h2><p>Finder → Command Shift G → <code>/Volumes/PSSD/codex/epics/releases/2026-10-23.2</code> → <code>Start_First_Lesson.command</code>.</p>
<p>Start simulation → Enable outputs → Red 25% → Green 75% → Press + release once → Save my first run → Open my result → STOP → Stop simulation.</p>
<p>This is a local documentation supplement. Physical connections and clean installation remain unverified. 实物接线与全新安装仍待验证。</p></body></html>''')
    (RELEASE / "evidence/MANUAL_BUILD.json").write_text(json.dumps({
        "created_utc": datetime.now(timezone.utc).isoformat(), "status": "BUILT",
        "visual_review": "PENDING", "editions": receipts,
        "application_changed": False, "physical_acceptance": "UNVERIFIED"
    }, ensure_ascii=False, indent=2) + "\n")


if __name__ == "__main__":
    main()
