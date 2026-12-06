"""Check delivery consistency without repeating model, UI or hardware tests."""
import ast
import hashlib
import json
import re
import shutil
import socket
import time
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    checks = {}
    assert shutil.disk_usage(ROOT).free >= 4 * 2**30
    checks["storage_reserve"] = "at_least_4_GiB"
    sources = [path for folder in ("epics_lab", "tools", "tests")
               for path in (ROOT / folder).glob("*.py") if not path.name.startswith("._")]
    for path in sources:
        ast.parse(path.read_text(), filename=str(path))
    checks["python_syntax"] = len(sources)
    status = json.loads((ROOT / "evidence/RELEASE_STATUS.json").read_text())
    assert status["source_cases"] == 41 and status["runtime_pvs"] == 923
    assert status["tests"]["status"] == "pass" and status["tests"]["count"] == 41
    assert len(status["cases"]) == 41
    for key in ("integration_receipt", "desktop_receipt"):
        assert json.loads((ROOT / status[key]).read_text())["status"] == "pass"
    for language in ("EN", "ZH"):
        for extension in ("pdf", "docx"):
            item = status["formats"][f"{language}_{extension}"]
            assert digest(ROOT / item["path"]) == item["sha256"]
            review = item["visual_review"]
            assert isinstance(review, dict) and review["status"].upper().startswith("PASS")
            assert (ROOT / review["receipt"]).is_file()
    checks["status_receipts_and_export_hashes"] = "pass"
    build = json.loads((ROOT / "docs/BUILD_MANIFEST.json").read_text())
    for item in build["inputs"] + build["outputs"]:
        assert digest(ROOT / item["path"]) == item["sha256"], item["path"]
    assert json.loads((ROOT / "docs/STATIC_VALIDATION.json").read_text())["passed"]
    checks["document_manifest"] = {"inputs": len(build["inputs"]), "outputs": len(build["outputs"])}
    package = json.loads((ROOT / "dist/PACKAGE_RECEIPT.json").read_text())
    archive_path = ROOT / package["archive"]
    assert digest(archive_path) == package["sha256"]
    with zipfile.ZipFile(archive_path) as archive:
        assert archive.testzip() is None
        prefix = "EPICS_Lab_Simulator/"
        manifest = json.loads(archive.read(prefix + "PACKAGE_MANIFEST.json"))
        for name, expected in manifest["files"].items():
            assert hashlib.sha256(archive.read(prefix + name)).hexdigest() == expected, name
        assert archive.read(prefix + "evidence/RELEASE_STATUS.json") == (ROOT / "evidence/RELEASE_STATUS.json").read_bytes()
        for key in ("integration_receipt", "desktop_receipt"):
            assert prefix + status[key] in archive.namelist()
        for item in status["formats"].values():
            review = item.get("visual_review")
            if isinstance(review, dict):
                assert prefix + review["receipt"] in archive.namelist()
    portable = []
    for path in (ROOT / "evidence").glob("portable-*/receipt.json"):
        item = json.loads(path.read_text())
        if item.get("status") == "pass" and item.get("archive_sha256") == package["sha256"]:
            portable.append(path)
    assert portable, "Final archive needs a matching extracted-package pass"
    checks["archive"] = {"sha256": package["sha256"], "files": package["file_count"],
                         "extracted_check": str(sorted(portable)[-1].relative_to(ROOT))}
    for name in ("README.md", "HANDOFF.md", "OUTPUT_INDEX.md", "CURRENT.md"):
        path = ROOT.parents[1] / name
        current_text = path.read_text().split("## Historical", 1)[0]
        for target in re.findall(r"\]\(([^)]+)\)", current_text):
            if "://" not in target and not target.startswith("#"):
                destination = path.parent / target.split("#")[0]
                assert destination == ROOT / "evidence/FINAL_VALIDATION.json" or destination.exists(), (name, target)
    checks["current_project_links"] = "pass"
    for port in (6064, 6065):
        for kind in (socket.SOCK_STREAM, socket.SOCK_DGRAM):
            with socket.socket(socket.AF_INET, kind) as probe:
                probe.bind(("127.0.0.1", port))
    checks["training_ports_released"] = [6064, 6065]
    result = {"status": "pass", "created_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
              "evidence_class": "DELIVERY_CONSISTENCY", "generator": "tools/validate_final.py",
              "generator_sha256": digest(Path(__file__)), "checks": checks,
              "limits": "No new model, UI, fresh-install, fresh-user or physical acceptance is implied."}
    (ROOT / "evidence/FINAL_VALIDATION.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
