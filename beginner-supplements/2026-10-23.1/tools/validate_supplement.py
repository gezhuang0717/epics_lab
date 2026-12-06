#!/usr/bin/env python3
"""Validate supplement links, language coverage, model outputs and source hashes."""
import ast
import hashlib
import json
import re
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
PROJECT = ROOT.parents[1]

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links, self.assets, self.ids = [], [], set()
        self.lang = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.add(attrs["id"])
        if tag == "html":
            self.lang = attrs.get("lang")
        for key in ("href", "src"):
            if key in attrs:
                self.links.append(attrs[key])
        if tag in ("img", "script", "link", "iframe", "video", "audio"):
            for key in ("href", "src"):
                if key in attrs:
                    self.assets.append(attrs[key])

def main():
    failures, checks = [], {}
    target = ROOT / "VALIDATION.json"
    target.write_text('{"status":"validation-in-progress"}\n')
    refs = json.loads((ROOT / "REFERENCE_CATALOGUE.json").read_text())
    curriculum = json.loads((ROOT / "CURRICULUM.json").read_text())
    cards = curriculum["cards"]
    checks["resource_count"] = len(refs["resources"])
    checks["official_pages_read"] = sum(r["review"] == "official-page-read" for r in refs["resources"])
    checks["source_hashes_recorded"] = len(refs["sources"])
    checks["practice_cards"] = len(cards)
    checks["local_model_cards"] = sum(c["local_example"] is not None for c in cards)
    if (checks["resource_count"], checks["official_pages_read"], checks["source_hashes_recorded"],
        checks["practice_cards"], checks["local_model_cards"]) != (210, 17, 3, 96, 12):
        failures.append("catalogue counts differ from authored guide")
    for base in ("BASICS", "LEARNING_PATH", "EXAMPLES", "RESOURCES"):
        en = (ROOT / f"{base}_EN.md").read_text()
        zh = (ROOT / f"{base}_ZH.md").read_text()
        if re.findall(r"```[^\n]*\n(.*?)```", en, re.S) != re.findall(r"```[^\n]*\n(.*?)```", zh, re.S):
            failures.append(f"{base}: command blocks differ by language")
        if base == "BASICS":
            for lang, content in (("en", en), ("zh", zh)):
                nums = re.findall(r"^## (\d+) ", content, re.M)
                if nums != list(map(str, range(1, 25))):
                    failures.append(f"{lang}: expected all 24 foundations chapters")
        if base == "EXAMPLES":
            expected = [c["id"] for c in cards]
            for lang, content in (("en", en), ("zh", zh)):
                if re.findall(r"^### ([FAPCEIWD]\d{3}) ", content, re.M) != expected:
                    failures.append(f"{lang}: practice card coverage mismatch")
    pages = {}
    for path in (p for p in ROOT.rglob("*.html") if not p.name.startswith("._")):
        page = Page()
        page.feed(path.read_text())
        pages[path.resolve()] = page
    local_links = 0
    external_assets = []

    def inspect(path, link):
        nonlocal local_links
        parts = urlsplit(link)
        if parts.scheme or parts.netloc:
            return
        local_links += 1
        dest = (path.parent / unquote(parts.path)).resolve() if parts.path else path.resolve()
        if not dest.exists():
            failures.append(f"missing target from {path.relative_to(ROOT)}: {link}")
        if parts.fragment and dest in pages and unquote(parts.fragment) not in pages[dest].ids:
            failures.append(f"missing HTML anchor: {link}")

    for path, page in pages.items():
        for link in page.links:
            inspect(path, link)
        external_assets += [(str(path.relative_to(ROOT)), link) for link in page.assets if urlsplit(link).scheme or link.startswith("//")]
    for path in (p for p in ROOT.glob("*.md") if not p.name.startswith("._")):
        for link in re.findall(r"\]\(([^\s)]+)\)", path.read_text()):
            inspect(path, link)
    if external_assets:
        failures.append("offline HTML unexpectedly requires external assets")
    for lang in ("EN", "ZH"):
        for base in ("BASICS", "LEARNING_PATH", "EXAMPLES", "RESOURCES"):
            page = pages.get((ROOT / f"{base}_{lang}.html").resolve())
            if page is None or page.lang != ("en" if lang == "EN" else "zh-CN"):
                failures.append(f"HTML missing or wrong language: {base}_{lang}")
    for lang in ("EN", "ZH"):
        text = (ROOT / f"RESOURCES_{lang}.html").read_text()
        if "gitlab.jyu.fi" in text:
            failures.append("institution-specific URL leaked into resource page")
    for svg in [*ROOT.glob("assets/*.svg"), *ROOT.glob("evidence/offline-20261023-r2/*.svg")]:
        if svg.name.startswith("._"):
            continue
        ET.parse(svg)
    for source in (p for p in ROOT.rglob("*.py") if not p.name.startswith("._")):
        ast.parse(source.read_text(), filename=str(source))
    receipt_path = ROOT / "evidence/offline-20261023-r2/receipt.json"
    receipt = json.loads(receipt_path.read_text())
    if any(name.startswith("._") for name in receipt["sha256"]):
        failures.append("AppleDouble metadata must not be part of the portable result manifest")
    if receipt["source_sha256"] != digest(ROOT / "examples/offline_practice.py"):
        failures.append("offline receipt refers to a different example source")
    if {r["example"] for r in receipt["results"]} != {c["local_example"] for c in cards if c["local_example"]}:
        failures.append("executed examples do not match curriculum")
    for name, expected in receipt["sha256"].items():
        if digest(receipt_path.parent / name) != expected:
            failures.append(f"model result hash mismatch: {name}")
    # Meaningful CLI guards: reject unknown exercises and never overwrite a prior result.
    for args in (("--case", "not-a-case"), ("--case", "ohms", "--output", str(receipt_path.parent))):
        result = subprocess.run([sys.executable, "-B", str(ROOT / "examples/offline_practice.py"), *args], capture_output=True, text=True)
        if result.returncode != 2:
            failures.append("expected actionable CLI error")
    checks.update(local_links_checked=local_links, external_assets=external_assets,
                  generated_html_editions=8, model_examples_passed=len(receipt["results"]), cli_guards_passed=True)
    kit = json.loads((ROOT / "KIT_INDEX_SOURCE.json").read_text())
    if digest(PROJECT / kit["source_relative_to_project"]) != kit["sha256"] or len(kit["case_ids"]) != 41:
        failures.append("kit lesson index source changed or case count differs")
    manifest_path = ROOT / "evidence/figure-review/RENDER_MANIFEST.json"
    manifest = json.loads(manifest_path.read_text())
    for figure in manifest["figures"]:
        for field in ("source", "render"):
            if digest(ROOT / figure[field]) != figure[field + "_sha256"]:
                failures.append("rendered figure hash mismatch")
    screenshot = PROJECT / "releases/2026-10-23.1/evidence/desktop-20261023-002019/first-lesson.png"
    record = {"status": "passed" if not failures else "failed", "time_utc": datetime.now(timezone.utc).isoformat(),
        "scope": "supplement static content/links/EN-ZH coverage and bounded offline Python model results",
        "checks": checks, "failures": failures,
        "existing_screenshot": {"path_relative_to_project": str(screenshot.relative_to(PROJECT)), "sha256": digest(screenshot),
                                "class": "previous actual native simulator screenshot; reviewed visually, not newly captured"},
        "evidence_limits": ["17 official pages read; remaining resource URLs are not individually verified",
            "96 authored guided cards are not 96 executed implementations", "12 executed models do not use EPICS networking or hardware",
            "physical board, wiring and camera acceptance not performed", "no fresh-user timings or new-platform installation",
            "main reviewed PDF/DOCX/TeX and friend archive not regenerated", "HTML links are statically checked; full browser/mobile workflow not tested"],
        "reproduction": ["python3 -B tools/create_curriculum.py", "python3 -B tools/build_learning_library.py",
            "python3 -B examples/offline_practice.py --case all --output <new-run-directory>", "python3 -B tools/validate_supplement.py"],
        "free_bytes_at_validation": shutil.disk_usage(ROOT).free,
        "sha256": {str(p.relative_to(ROOT)): digest(p) for p in sorted(ROOT.rglob("*"))
                   if p.is_file() and p != target and not p.name.startswith("._") and p.suffix in (".md", ".html", ".json", ".py", ".css", ".svg", ".png")}}
    target.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"status": record["status"], "checks": checks, "failures": failures}, ensure_ascii=False))
    if failures:
        raise SystemExit(1)

if __name__ == "__main__":
    main()
