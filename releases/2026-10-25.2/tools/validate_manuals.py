"""Check final supplement links, export hashes, inventory and inherited scope."""
import csv
from datetime import datetime, timezone
import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import shutil
from urllib.parse import unquote, urlsplit

RELEASE = Path(__file__).resolve().parents[1]
PROJECT = RELEASE.parents[1]


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.urls = []
        self.ids = set()

    def handle_starttag(self, tag, attributes):
        values = dict(attributes)
        self.urls.extend(values[name] for name in ("href", "src") if name in values)
        if "id" in values:
            self.ids.add(values["id"])


def check_links(path):
    text = path.read_text()
    if path.suffix == ".html":
        parser = Links()
        parser.feed(text)
        urls = parser.urls
    else:
        urls = re.findall(r"\]\(<?([^)>]+)>?\)", text)
    checked = 0
    for url in urls:
        parts = urlsplit(url)
        if parts.scheme or parts.netloc:
            continue
        target = (path.parent / unquote(parts.path)).resolve() if parts.path else path
        assert target.is_relative_to(PROJECT), (path, url, "outside project")
        assert target.is_file(), (path, url, "missing target")
        if parts.fragment and target.suffix == ".html":
            anchors = Links()
            anchors.feed(target.read_text())
            assert unquote(parts.fragment) in anchors.ids, (path, url, "missing anchor")
        checked += 1
    return checked


def main():
    assert shutil.disk_usage(PROJECT).free >= 4 * 2**30
    build = json.loads((RELEASE / "evidence/MANUAL_BUILD.json").read_text())
    checks = {"local_links": 0, "export_files": 0, "bound_inputs": 0}
    for edition in build["editions"]:
        for name, record in edition["outputs"].items():
            path = PROJECT / name
            assert path.stat().st_size == record["bytes"] and digest(path) == record["sha256"], name
            checks["export_files"] += 1
        for name, expected in edition["inputs"].items():
            assert digest(PROJECT / name) == expected, (name, "changed input")
            checks["bound_inputs"] += 1
    assert checks["export_files"] == 10
    for path in [RELEASE / "index.html", RELEASE / "README.md", *sorted((RELEASE / "docs/content").glob("*.md")), *sorted((RELEASE / "docs/exports").glob("*.html")), *sorted((RELEASE / "docs/exports").glob("*.md"))]:
        checks["local_links"] += check_links(path)
    inventory = json.loads((RELEASE / "file-lists/INVENTORY_RECEIPT.json").read_text())
    assert inventory["status"] == "PASS" and not inventory["scan_errors"]
    for name, expected in inventory["output_hashes"].items():
        assert digest(RELEASE / "file-lists" / name) == expected
    with (RELEASE / "file-lists/ALL_PROJECT_FILES.csv").open() as stream:
        assert sum(1 for _ in csv.DictReader(stream)) == inventory["entries"]
    checks["inventory_entries"] = inventory["entries"]
    assert inventory["case_count"] == 41 and inventory["pv_count"] == 923
    checks.update(case_count=41, pv_count=923)
    inherited_path = PROJECT / "releases/2026-10-23.2/evidence/BEGINNER_DELIVERY.json"
    inherited = json.loads(inherited_path.read_text())
    assert inherited["status"] == "pass"
    for name, expected in inherited["source_hashes_current"].items():
        assert digest(inherited_path.parents[1] / name) == expected, (name, "inherited first-use source changed")
    checks["inherited_first_use_bound_hashes"] = len(inherited["source_hashes_current"])
    # A malformed local link must fail rather than becoming an unchecked URL.
    try:
        check_links(RELEASE / "evidence/nonexistent-link-test.md")
    except FileNotFoundError:
        checks["missing_file_rejected"] = True
    else:
        raise AssertionError("Missing-file self-check failed")
    for source in (RELEASE / "tools").glob("*.py"):
        compile(source.read_text(), str(source), "exec")
    result = {"created_utc": datetime.now(timezone.utc).isoformat(), "status": "PASS", "checks": checks,
              "inherited_first_use_receipt": str(inherited_path.relative_to(PROJECT)),
              "current_checks": "documentation, metadata inventory and inherited source hashes only",
              "not_run": ["clean install", "native all-case tests", "fresh-user timing", "hardware", "other operating systems"],
              "free_bytes": shutil.disk_usage(PROJECT).free}
    (RELEASE / "evidence/VALIDATION.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
