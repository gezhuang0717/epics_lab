import csv
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from epics_lab.catalogue import CASES, DATA, specs


def latest_pass(pattern):
    candidates = []
    for path in ROOT.glob(pattern):
        if path.name.startswith("._"):
            continue
        data = json.loads(path.read_text())
        if data.get("status") == "pass":
            candidates.append((path, data))
    return max(candidates, key=lambda pair: str(pair[0])) if candidates else (None, {})


def main():
    evidence = ROOT / "evidence"
    integration_path, integration = latest_pass("evidence/integration-*/receipt.json")
    desktop_path, desktop = latest_pass("evidence/desktop-*/receipt.json")
    log = (evidence / "model-tests.txt").read_text()
    count = re.search(r"Ran (\d+) tests", log)
    tests = {"status": "pass" if count and "\nOK\n" in log else "unverified", "count": int(count[1]) if count else None, "receipt": "evidence/model-tests.txt"}
    formats = {}
    for language in ("EN", "ZH"):
        for extension in ("md", "html", "tex", "pdf", "docx"):
            path = ROOT / (f"docs/generated/HANDBOOK_{language}.md" if extension == "md" else f"site/home_{language.lower()}.html" if extension == "html" else f"docs/exports/HANDBOOK_{language}.{extension}")
            formats[f"{language}_{extension}"] = {"generated": path.exists(), "path": str(path.relative_to(ROOT)), "sha256": hashlib.sha256(path.read_bytes()).hexdigest() if path.exists() else None, "visual_review": "see hash-bound visual receipt" if extension in ("pdf", "docx") else "content/static/browser scope recorded separately"}
            if extension == "pdf":
                for receipt_path in sorted(evidence.glob(f"pdf-{language.lower()}-review/**/{language}_VISUAL_REVIEW.json")):
                    review = json.loads(receipt_path.read_text())
                    if review.get("input_sha256", review.get("source_sha256")) == formats[f"{language}_{extension}"]["sha256"]:
                        formats[f"{language}_{extension}"]["visual_review"] = {"status": review["status"], "receipt": str(receipt_path.relative_to(ROOT)), "scope": "all-page contact sheets plus listed standalone pages"}
            elif extension == "docx" and (evidence / "DOCX_VISUAL_REVIEW.json").exists():
                review = json.loads((evidence / "DOCX_VISUAL_REVIEW.json").read_text())
                if review["documents"][language]["source"]["sha256"] == formats[f"{language}_{extension}"]["sha256"]:
                    formats[f"{language}_{extension}"]["visual_review"] = {"status": review["status"], "receipt": "evidence/DOCX_VISUAL_REVIEW.json", "scope": "all-page contact sheets plus listed standalone pages"}
    cases = []
    for case_id, case in CASES.items():
        cases.append({"case_id": case_id, "batch": case["phase"], "title_en": case["title"]["en"], "title_zh": case["title"]["zh"], "source": case["source"]["canonical_path"], "source_sha256": case["source"]["sha256"], "pv_prefix": f"TRAIN:SIM:KIT:{case_id}:", "pv_count": len(specs(case_id)), "implementation": "baseline_synthetic_model", "model": tests["status"] + "_shared_and_selected_device_scenarios", "ioc_client": integration.get("cases", {}).get(case_id, {}), "desktop": desktop.get("cases", {}).get(case_id, "untested"), "manual_en": f"docs/lessons/CASE_{case_id}_EN.md", "manual_zh": f"docs/lessons/CASE_{case_id}_ZH.md", "format_scope": "all-case handbook sections in separate EN/ZH formats", "exhaustive_case_specific_scenarios": "not_established", "physical_wiring": "unverified_draft", "operator_hardware_evidence": "unverified"})
    result = {
        "schema_version": 1, "release": "2026-10-23.1", "created_utc": datetime.now(timezone.utc).isoformat(),
        "scope": "41 baseline synthetic lessons; local IOC/client and desktop; offline adapter foundations",
        "overall": "simulation_working_release_hardware_and_fresh_user_acceptance_open",
        "source_cases": 41, "runtime_pvs": sum(len(specs(case_id)) for case_id in CASES), "batches": DATA["batches"],
        "tests": tests, "integration_receipt": str(integration_path.relative_to(ROOT)) if integration_path else None,
        "integration_checks": integration.get("checks", {}), "desktop_receipt": str(desktop_path.relative_to(ROOT)) if desktop_path else None,
        "desktop_status": desktop.get("status", "unverified"), "formats": formats, "cases": cases,
        "hardware": "unverified_no_hardware_backend", "fresh_user_acceptance": "not_measured", "platforms": {"macOS": "executed_local_checks", "Linux_Pi": "untested", "Windows": "untested"},
        "broader_adapters": "offline_simulated_APIs_and_file_contracts_only; physical_protocol_drivers_and_existing_app_integration_open",
        "limits": ["Generic teaching fixtures are not full electrical/protocol emulators", "Shared normal/fault checks do not prove every proposed case-specific scenario", "Physical BOM, pin tables, electrical levels and WAGO maps remain verification gates", "No existing laboratory application's GUI/code was replaced", "Sources outside the bounded catalogue were not comprehensively read"],
    }
    (evidence / "RELEASE_STATUS.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    fields = ["case_id", "batch", "title_en", "title_zh", "source", "source_sha256", "pv_prefix", "pv_count", "implementation", "model", "desktop", "manual_en", "manual_zh", "format_scope", "exhaustive_case_specific_scenarios", "physical_wiring", "operator_hardware_evidence"]
    with (evidence / "SOURCE_DEVICE_PV_TEST_MANUAL.csv").open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(cases)
    print(json.dumps({"cases": len(cases), "pvs": result["runtime_pvs"], "tests": tests, "integration": result["integration_receipt"], "desktop": result["desktop_receipt"]}, indent=2))


if __name__ == "__main__":
    main()
