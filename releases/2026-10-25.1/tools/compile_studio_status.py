"""Bind final native Studio, derived-result, document and browser evidence."""
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import shutil
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from epics_lab.projects import PROJECTS, verify_project


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    expansion = json.loads((ROOT / "evidence/EXPANSION_STATUS.json").read_text())
    assert expansion["status"] == "pass_declared_scope"
    checks, bound = {}, {}
    for pid in PROJECTS:
        accepted = []
        for path in sorted((ROOT / "evidence").glob("studio-*/receipt.json")):
            record = json.loads(path.read_text())
            if record.get("project_id") != pid or record.get("status") != "pass" or record.get("evidence_class") != "NATIVE_STUDIO_ACTUAL_LOCALHOST_CA_SIM":
                continue
            hashes = record.get("source_sha256", {})
            if not hashes or any(digest(ROOT / name) != value for name, value in hashes.items()):
                continue
            assert not record["source_changes_during_run"] and not record["qt_slot_errors"]
            assert record["checks"]["stop_reopen_read_only_no_replay"]
            assert record["checks"]["completed_stop_ack_autosave"]
            assert record["checks"]["ports_released"] and record["checks"]["shared_owner_lock_released"]
            accepted.append((path, record))
        assert accepted, "Missing current passing native project: " + pid
        path, record = accepted[-1]
        bundle = ROOT / record["bundle"]
        results = verify_project(bundle)
        assert results["state"] == "COMPLETED" and results["stop_confirmed"]
        assert results["source_evidence_class"] == "STUDIO_LOCALHOST_CA_SIM"
        checks[pid] = {"receipt": str(path.relative_to(ROOT)), "bundle": record["bundle"],
                       "report": record["bundle"] + "/project-report.html", "profile": results["profile"],
                       "phase_count": len(results["points"]), "unique_samples": len(results["trace"]),
                       "duration_s": results["duration_s"], "physical": "unverified"}
        bound[str(path.relative_to(ROOT))] = digest(path)
        bound[str((bundle / "project-manifest.json").relative_to(ROOT))] = digest(bundle / "project-manifest.json")
    manual_path = ROOT / "evidence/studio-manuals/BUILD.json"
    manual = json.loads(manual_path.read_text())
    assert manual["rendered"] and set(manual["languages"]) == {"en", "zh"}
    assert set(manual["formats"]) >= {"md", "html", "tex", "pdf", "docx"}
    for name, value in manual["inputs"].items():
        assert digest(ROOT / name) == value, name
    for name, item in manual["outputs"].items():
        assert digest(ROOT / name) == item["sha256"], name
    review_path = ROOT / "evidence/studio-manuals/VISUAL_REVIEW.json"
    review = json.loads(review_path.read_text())
    assert review["status"] == "pass"
    browser_path = ROOT / "evidence/BROWSER_STUDIO.json"
    browser = json.loads(browser_path.read_text())
    assert browser["status"] == "pass"
    for name, value in browser["file_sha256"].items():
        assert digest(ROOT / name) == value, name
    for path in (manual_path, review_path, browser_path, ROOT / "evidence/EXPANSION_STATUS.json"):
        bound[str(path.relative_to(ROOT))] = digest(path)
    free = shutil.disk_usage(ROOT).free
    assert free >= 4 * 2**30
    result = {"release": "2026-10-23.3", "generated_utc": datetime.now(timezone.utc).isoformat(),
              "status": "pass_declared_scope", "scope": "Three QUICK guided Studio experiments through native Qt and actual localhost CA; separate rendered EN/ZH setup manuals in all five formats",
              "projects": checks, "kit_cases": expansion["kit_cases"], "regression_tests": expansion["regression_tests"],
              "manual_build": str(manual_path.relative_to(ROOT)), "manual_review": str(review_path.relative_to(ROOT)),
              "browser": str(browser_path.relative_to(ROOT)), "evidence_sha256": bound, "free_bytes": free,
              "limits": ["Physical devices, wiring and protocol drivers remain unverified", "FULL thermal trajectories are deterministic-model tests; native Studio acceptance used QUICK", "Clean installation, fresh-user timing, Linux/Pi and Windows remain untested", "Kit native coverage spans bounded runs; earlier failures are retained", "The all-case .1 handbooks and portable ZIP retain their earlier scope"]}
    (ROOT / "evidence/STUDIO_STATUS.json").write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({"status": result["status"], "projects": list(checks), "regression_tests": result["regression_tests"]}))


if __name__ == "__main__":
    main()
