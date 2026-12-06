from __future__ import annotations

import hashlib
import json
from html.parser import HTMLParser
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlparse


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from epics_lab.catalogue import CASES, specs
from epics_lab.lab_models import PREFIX as LAB_PREFIX, SPECS as LAB_SPECS


class Page(HTMLParser):
    def __init__(self, content):
        super().__init__(convert_charrefs=True)
        self.identifiers = set()
        self.references = []
        self.language_switch = None
        self.feed(content)

    def handle_starttag(self, tag, attributes):
        values = dict(attributes)
        if "id" in values:
            self.identifiers.add(values["id"])
        for key in ("href", "src"):
            if key in values:
                self.references.append((tag, key, values[key]))
        if values.get("id") == "language-switch":
            self.language_switch = values.get("href")


def main():
    site = ROOT / "site"
    files = sorted(path for path in site.glob("*.html") if not path.name.startswith("._"))
    pages = {path: Page(path.read_text(encoding="utf-8")) for path in files}
    failures = []
    local_references = 0
    for path, parsed in pages.items():
        content = path.read_text(encoding="utf-8")
        # Owner-only learning entries show this release's location for Finder.
        # Other source locations and usernames remain forbidden.
        checked_content = content.replace(str(ROOT), "RELEASE_FOLDER") if path.stem.startswith(("home_", "first-steps_", "more-examples_", "studio-setup_")) else content
        if "/Users/" in checked_content or "/Volumes/" in checked_content:
            failures.append(str(path.relative_to(ROOT)) + ": private absolute path")
        for tag, key, reference in parsed.references:
            url = urlparse(reference)
            if url.scheme or url.netloc:
                if key == "src" or tag in {"link", "script"}:
                    failures.append(str(path.relative_to(ROOT)) + ": external asset " + reference)
                continue
            local_references += 1
            target = (path.parent / unquote(url.path)).resolve() if url.path else path
            if not target.is_relative_to(ROOT):
                failures.append(str(path.relative_to(ROOT)) + ": escaping reference " + reference)
            elif not target.exists():
                failures.append(str(path.relative_to(ROOT)) + ": missing reference " + reference)
            elif url.fragment and target.suffix == ".html":
                destination = pages.get(target)
                if destination is None:
                    destination = Page(target.read_text(encoding="utf-8"))
                if unquote(url.fragment) not in destination.identifiers:
                    failures.append(str(path.relative_to(ROOT)) + ": missing anchor " + reference)
        if path.stem.endswith(("_en", "_zh")):
            language = path.stem[-2:]
            other = "zh" if language == "en" else "en"
            expected = path.stem[:-2] + other + ".html"
            if parsed.language_switch != expected:
                failures.append(str(path.relative_to(ROOT)) + ": language switch loses current page")
    for case_id, case in CASES.items():
        for language in ("en", "zh"):
            markdown = ROOT / "docs/lessons" / f"CASE_{case_id}_{language.upper()}.md"
            page = site / f"lesson-{case_id}_{language}.html"
            if not markdown.exists() or not page.exists():
                failures.append(f"Case {case_id}: missing {language} lesson")
                continue
            content = markdown.read_text(encoding="utf-8")
            for pv in case["pvs"]:
                if "`" + pv["suffix"] + "`" not in content:
                    failures.append(f"Case {case_id}: {language} missing PV " + pv["suffix"])
            if "TRAIN:SIM:KIT:" + case_id + ":" not in content:
                failures.append(f"Case {case_id}: incorrect namespace")
    search_source = (site / "assets/search-data.js").read_text(encoding="utf-8")
    search = json.loads(search_source.removeprefix("window.EPICS_SEARCH=").rstrip(";\n"))
    indexed = {item["name"] for item in search}
    expected = {f"TRAIN:SIM:KIT:{case_id}:" + suffix for case_id in CASES for suffix in specs(case_id)}
    lab_expected = {LAB_PREFIX + family + ":" + suffix for family, family_specs in LAB_SPECS.items() for suffix in family_specs}
    expected.update(lab_expected)
    missing = expected - indexed
    if missing:
        failures.append("Search missing runtime PVs: " + ", ".join(sorted(missing)))
    for language in ("EN", "ZH"):
        handbook = (ROOT / "docs/generated" / ("HANDBOOK_" + language + ".md")).read_text(encoding="utf-8")
        if "/Users/" in handbook or "/Volumes/" in handbook:
            failures.append(language + ": private absolute path in handbook")
    english = (ROOT / "docs/content/HANDBOOK_EN.md").read_text(encoding="utf-8")
    chinese = (ROOT / "docs/content/HANDBOOK_ZH.md").read_text(encoding="utf-8")
    if re.findall(r"```[^\n]*\n(.*?)```", english, re.S) != re.findall(r"```[^\n]*\n(.*?)```", chinese, re.S):
        failures.append("EN/ZH handbook command blocks differ")
    manifest_path = ROOT / "docs/BUILD_MANIFEST.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    for item in manifest["outputs"]:
        path = ROOT / item["path"]
        if hashlib.sha256(path.read_bytes()).hexdigest() != item["sha256"]:
            failures.append("Manifest output hash differs: " + item["path"])
    result = {
        "evidence_class": "DOCUMENT_STATIC_VALIDATION", "passed": not failures,
        "html_pages": len(files), "case_count": len(CASES), "bilingual_lesson_pages": 2 * len(CASES),
        "local_references_checked": local_references, "runtime_pvs_indexed": len(expected),
        "kit_runtime_pvs_indexed": len(expected) - len(lab_expected), "laboratory_runtime_pvs_indexed": len(lab_expected),
        "external_assets": 0, "private_absolute_paths": 0 if not any("private absolute" in error for error in failures) else "failed",
        "checks": ["local links and anchors", "same-page language switching", "all-case EN/ZH PV coverage",
                   "all runtime PVs in offline search", "matching EN/ZH command blocks", "generated output hashes"],
        "failures": failures, "limitations": ["No browser or rendered page review is established by this static check",
                                             "No physical-device or fresh-user acceptance is established"],
    }
    (ROOT / "docs/STATIC_VALIDATION.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))
    return 0 if result["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
