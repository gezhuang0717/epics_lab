"""Verify every declared edition, current input, local link and page review."""
import csv
import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path
import sys
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from epics_lab.catalogue import CASES, specs
from epics_lab.lab_models import FAMILIES, SPECS
from epics_lab.projects import PROJECTS


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class Page(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.ids, self.references, self.language = set(), [], None
        self.feed(text)

    def handle_starttag(self, tag, attributes):
        values = dict(attributes)
        if "id" in values:
            self.ids.add(values["id"])
        for key in ("href", "src"):
            if key in values:
                self.references.append(values[key])
        if values.get("id") == "language-switch":
            self.language = values.get("href")


def main():
    records = json.loads((ROOT / "manuals/CATALOGUE.json").read_text())
    failures, rows, pages, outputs = [], [], {}, {}
    assert len(records) == 76 and len({row["id"] for row in records}) == 76
    assert sum(row['id'].startswith('server-') for row in records) == 12
    assert {'system-build','device-wago','device-iseg','device-valves','device-gauges','device-mass-flow','future-installation','purchasing'}.issubset({row['id'] for row in records})
    assert {row["id"].removeprefix("kit-") for row in records if row["kind"] == "kit"} == set(CASES)
    assert {"project-" + identity for identity in PROJECTS}.issubset({row["id"] for row in records})
    for record in records:
        for name, value in record["sources_sha256"].items():
            assert digest(ROOT / name) == value, name
        for language in ("en", "zh"):
            identity = f'{record["id"]}_{language.upper()}'
            try:
                source = ROOT / record["source_" + language]
                assert digest(source) == record["source_hashes"][language]
                text = source.read_text()
                assert "/Users/" not in text and "2026-10-23.3" not in text
                if record["kind"] == "kit":
                    case_id = record["id"].removeprefix("kit-")
                    assert all(suffix in text for suffix in specs(case_id)), "Missing PV suffix"
                if record["kind"] == "laboratory":
                    family = record["id"].removeprefix("lab-").upper()
                    assert all(suffix in text for suffix in SPECS[family]), "Missing laboratory PV suffix"
                folder = ROOT / "evidence/manual-library/editions" / identity
                build = json.loads((folder / "BUILD.json").read_text())
                stale = [name for name,value in build['inputs'].items() if digest(ROOT/name)!=value]
                if stale:
                    from rebind_manual_provenance import validate
                    validate(record,language,records)
                assert set(build["formats"]) == {"md", "html", "tex", "pdf", "docx"}
                for name, item in build["outputs"].items():
                    assert digest(ROOT / name) == item["sha256"], "Stale output: " + name
                    outputs[name] = item["sha256"]
                for extension in ("md", "html", "tex", "pdf", "docx"):
                    assert f"manuals/exports/{identity}.{extension}" in build["outputs"]
                review = json.loads((folder / "VISUAL_REVIEW.json").read_text())
                assert review["status"].upper() == "PASS"
                counts = {}
                for kind in ("pdf", "docx"):
                    rendered, accepted = build["rendered"][kind], review["formats"][kind]
                    assert accepted["status"].upper() == "PASS"
                    assert digest(ROOT / accepted["export"]) == accepted["export_sha256"]
                    assert accepted["reviewed_page_images"] == rendered["images"], "Incomplete page review"
                    assert accepted["page_count"] == rendered["pages"] == len(rendered["images"])
                    for name, value in rendered["images"].items():
                        assert digest(ROOT / name) == value, "Stale page image: " + name
                    counts[kind] = rendered["pages"]
                html_path = ROOT / f"manuals/exports/{identity}.html"
                pages[html_path] = Page(html_path.read_text())
                other = "ZH" if language == "en" else "EN"
                assert pages[html_path].language == f'{record["id"]}_{other}.html'
                rows.append({"id": record["id"], "kind": record["kind"], "language": language,
                             "title": record["title_" + language], "source": record["source_" + language],
                             "PDF_pages": counts["pdf"], "DOCX_pages": counts["docx"],
                             "formats": "md;html;tex;pdf;docx", "render_review": "PASS",
                             "receipt": str((folder / "BUILD.json").relative_to(ROOT)), "physical": "UNVERIFIED"})
            except Exception as error:
                failures.append(identity + ": " + str(error))
    local_links = 0
    for path, page in pages.items():
        for reference in page.references:
            parsed = urlsplit(reference)
            if parsed.scheme or parsed.netloc:
                continue
            target = (path.parent / unquote(parsed.path)).resolve() if parsed.path else path
            local_links += 1
            if not target.is_relative_to(ROOT) or not target.exists():
                failures.append(str(path.relative_to(ROOT)) + ": missing local link " + reference)
            elif parsed.fragment and target.suffix == ".html":
                destination = pages.get(target) or Page(target.read_text())
                if unquote(parsed.fragment) not in destination.ids:
                    failures.append(str(path.relative_to(ROOT)) + ": missing anchor " + reference)
    coverage = ROOT / "manuals/COVERAGE.csv"
    if rows:
        with coverage.open("w", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
            writer.writeheader(); writer.writerows(rows)
    result = {"release": ROOT.name, "status": "PASS" if not failures and len(rows) == 2*len(records) else "FAIL",
              "topic_manuals": len(records)-1, "complete_compilations": 2, "language_editions": len(rows),
              "export_files": len(outputs), "local_links": local_links,
              "PDF_pages": sum(row["PDF_pages"] for row in rows), "DOCX_pages": sum(row["DOCX_pages"] for row in rows),
              "catalogue_sha256": digest(ROOT / "manuals/CATALOGUE.json"), "exports_sha256": outputs,
              "failures": failures, "physical": "UNVERIFIED", "fresh_user": "NOT_MEASURED"}
    (ROOT / "evidence/MANUAL_LIBRARY_VALIDATION.json").write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({key: value for key, value in result.items() if key != "exports_sha256"}, ensure_ascii=False))
    return result["status"] != "PASS"


if __name__ == "__main__":
    raise SystemExit(main())
