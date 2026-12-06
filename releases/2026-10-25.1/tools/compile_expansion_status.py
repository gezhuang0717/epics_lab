"""Compile current, hash-bound expansion evidence without rerunning devices."""
from __future__ import annotations

import csv
import copy
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import shutil
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from epics_lab.catalogue import CASES, specs
from epics_lab.recipes import RECIPES
from epics_lab.lab_models import EXAMPLES, FAMILIES, MODEL_INFO, PREFIX, SPECS
from epics_lab.recording import reopen


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def bound_receipt(pattern, field):
    for path in sorted((ROOT / "evidence").glob(pattern), reverse=True):
        record = json.loads(path.read_text())
        if record.get("status") not in ("pass", "passed"):
            continue
        hashes = record.get(field, {})
        if hashes and all((ROOT / name).is_file() and digest(ROOT / name) == value for name, value in hashes.items()):
            return path, record
    raise RuntimeError("No current passing receipt: " + pattern)


def current_kit_receipt():
    """Compose bounded native runs with identical production code and metadata."""
    amendment_path = ROOT / "evidence/CASE39_UNIT_AMENDMENT.json"
    amendment = None
    if amendment_path.exists():
        amendment = json.loads(amendment_path.read_text())
        old_source = (ROOT / amendment["before_source_path"]).read_text()
        current_source = (ROOT / "epics_lab/recipes.py").read_text()
        assert old_source.count('"quarter-mm fixture"') == 1
        assert old_source.replace('"quarter-mm fixture"', '"fixture unit (4 mm)"') == current_source
        assert hashlib.sha256(old_source.encode()).hexdigest() == amendment["old_sha256"]
        assert digest(ROOT / "epics_lab/recipes.py") == amendment["new_sha256"]
        before = json.loads((ROOT / amendment["before_metadata_path"]).read_text())
        after = json.loads((ROOT / amendment["after_metadata_path"]).read_text())
        expected = copy.deepcopy(before)
        control = next(row for row in expected["39"]["controls"] if row["suffix"] == "SIM:INPUT")
        assert control["unit"] == "quarter-mm fixture"
        control["unit"] = "fixture unit (4 mm)"
        assert expected == after == json.loads(json.dumps(RECIPES))
    accepted = []
    for path in sorted((ROOT / "evidence").glob("kit-workbench-*/receipt.json")):
        record = json.loads(path.read_text())
        if record.get("status") != "pass" or record.get("evidence_class") != "NATIVE_KIT_CONTROLS_LOCAL_CA":
            continue
        hashes = record.get("source_hashes", {})
        required = {"epics_lab/" + name + ".py" for name in ("workbench", "recipes", "model", "recording", "ioc", "journal", "ui", "client", "config")}
        required.add("tools/validate_kit_workbench.py")
        if not required.issubset(hashes):
            continue
        different = {name for name, value in hashes.items() if not (ROOT / name).is_file() or digest(ROOT / name) != value}
        label_reuse = (amendment is not None and different == {"epics_lab/recipes.py"} and hashes["epics_lab/recipes.py"] == amendment["old_sha256"])
        if different and not label_reuse:
            continue
        if any(digest(ROOT / name) != value for field in ("test_hashes", "contract_hashes") for name, value in record.get(field, {}).items()):
            continue
        unit_log = record.get("unit_log", {})
        if unit_log and digest(ROOT / unit_log["path"]) != unit_log["sha256"]:
            continue
        assert record["first_lesson_preserved"] == record["save_reopen_no_replay"] == "pass"
        assert record["reopened_read_only_save_rejected"] == "pass"
        assert not record["qt_slot_exceptions"]
        accepted.append((path, record, label_reuse))
    cases, case_receipts = {}, {}
    for path, record, label_reuse in accepted:
        for case_id, result in record["cases"].items():
            if label_reuse and case_id == "39":
                continue
            assert result["example"]["status"] == "pass"
            cases[case_id] = result
            case_receipts[case_id] = str(path.relative_to(ROOT))
    assert set(cases) == set(RECIPES), "Missing current native cases: " + ",".join(set(RECIPES) - set(cases))
    contributing = {name for name in case_receipts.values()}
    contributors = [(path, record, reused) for path, record, reused in accepted if str(path.relative_to(ROOT)) in contributing]
    current = [record for _, record, reused in contributors if not reused]
    assert current, "At least one current complete-code receipt is required"
    switch_checks = [record["lesson_switch_safety"] for _, record, _ in contributors if record.get("lesson_switch_safety", {}).get("status") == "pass"]
    assert switch_checks, "Independent CA evidence of old outputs stopping after a lesson change is required"
    result = {"status": "pass", "evidence_class": "COMPOSED_NATIVE_KIT_BATCHES_LOCAL_CA", "cases": cases,
              "first_lesson_preserved": "pass", "save_reopen_no_replay": "pass",
              "case_receipts": case_receipts, "source_hashes": current[-1]["source_hashes"],
              "parent_receipts": {str(path.relative_to(ROOT)): digest(path) for path, _, _ in contributors},
              "lesson_switch_safety": switch_checks[0], "reopened_read_only_save_rejected": "pass",
              "unit_caption_amendment": str(amendment_path.relative_to(ROOT)) if amendment else None,
              "limitations": ["Per-case native evidence spans bounded sequential runs; an uninterrupted all-41 GUI run was externally terminated", "No physical or fresh-user acceptance"]}
    target = ROOT / "evidence/KIT_CURRENT_RECEIPT.json"
    target.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
    return target, result


def main():
    kit_path, kit = current_kit_receipt()
    lab_path, lab = bound_receipt("lab-controls-*/receipt.json", "source_sha256")
    assert set(kit["cases"]) == set(CASES) == set(RECIPES)
    assert kit["first_lesson_preserved"] == kit["save_reopen_no_replay"] == "pass"
    docs_path = ROOT / "docs/STATIC_VALIDATION.json"
    docs = json.loads(docs_path.read_text())
    assert docs["passed"] and docs["laboratory_runtime_pvs_indexed"] == 62
    build_path = ROOT / "docs/BUILD_MANIFEST.json"
    build = json.loads(build_path.read_text())
    for item in build["inputs"] + build["outputs"]:
        assert digest(ROOT / item["path"]) == item["sha256"], item["path"]
    test_path = ROOT / "evidence/final-regressions.log"
    test_log = test_path.read_text()
    count = int(re.search(r"Ran (\d+) tests", test_log).group(1))
    assert test_log.rstrip().endswith("OK")
    base = json.loads((ROOT / "evidence/BASELINE.json").read_text())
    previous = ROOT.parent / base["base"]
    assert all(digest(previous / name) == value for name, value in base["base_hashes"].items())
    inherited_exports = {}
    for language in ("EN", "ZH"):
        for extension in ("tex", "pdf", "docx"):
            name = f"docs/exports/HANDBOOK_{language}.{extension}"
            assert digest(ROOT / name) == digest(ROOT.parent / "2026-10-23.1" / name)
            inherited_exports[name] = digest(ROOT / name)
    rows = []
    for case_id, recipe in RECIPES.items():
        result = kit["cases"][case_id]
        assert result["example"]["status"] == "pass"
        bundle = ROOT / result["bundle"]
        manifest, samples = reopen(bundle)
        assert samples and manifest["samples"] == len(samples)
        rows.append({"kind": "kit", "id": case_id, "title_en": recipe["title_en"],
                     "source": CASES[case_id]["source"]["canonical_path"], "source_sha256": CASES[case_id]["source"]["sha256"],
                     "pv_prefix": f"TRAIN:SIM:KIT:{case_id}:", "runtime_pvs": len(specs(case_id)),
                     "named_controls": len(recipe["controls"]), "readbacks": len(recipe["readbacks"]),
                     "scenarios": ";".join(item["id"] for item in recipe["scenarios"]),
                     "model": "executed", "CA_UI": "pass_default_scenario", "save_reopen": "integrity_pass",
                     "test_receipt": kit["case_receipts"][case_id], "bundle": result["bundle"],
                     "manual_en": f"site/practice_{case_id}_en.html", "manual_zh": f"site/practice_{case_id}_zh.html",
                     "physical": "unverified"})
    for family in FAMILIES:
        check = lab["checks"][family.lower() + "_three_presets"]
        assert check["passed"]
        rows.append({"kind": "laboratory_model", "id": family, "title_en": MODEL_INFO[family]["title_en"],
                     "source": "epics_lab/lab_models.py; " + MODEL_INFO[family]["reuse"],
                     "source_sha256": digest(ROOT / "epics_lab/lab_models.py"), "pv_prefix": PREFIX + family + ":",
                     "runtime_pvs": len(SPECS[family]), "named_controls": len(MODEL_INFO[family]["controls"]),
                     "readbacks": len(MODEL_INFO[family]["readbacks"]),
                     "scenarios": ";".join(item["id"] for item in EXAMPLES if item["family"] == family),
                     "model": "executed", "CA_UI": "pass_presets_short_observations", "save_reopen": "integrity_pass",
                     "test_receipt": str(lab_path.relative_to(ROOT)), "bundle": lab["checks"]["save_open"]["bundle"],
                     "manual_en": f"site/lab-practice_{family.lower()}_en.html", "manual_zh": f"site/lab-practice_{family.lower()}_zh.html",
                     "physical": "unverified"})
    for row in rows:
        assert (ROOT / row["manual_en"]).is_file() and (ROOT / row["manual_zh"]).is_file()
    target = ROOT / "evidence/EXAMPLE_COVERAGE.csv"
    with target.open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader(); writer.writerows(rows)
    result = {
        "release": "2026-10-23.3", "generated_utc": datetime.now(timezone.utc).isoformat(), "status": "pass_declared_scope",
        "scope": "Named kit controls/scenarios; bounded laboratory model controls; EN/ZH Markdown/HTML",
        "kit_cases": len(RECIPES), "kit_named_controls": sum(len(row["controls"]) for row in RECIPES.values()),
        "kit_named_readbacks": sum(len(row["readbacks"]) for row in RECIPES.values()),
        "kit_executable_scenarios": sum(len(row["scenarios"]) for row in RECIPES.values()),
        "laboratory_families": list(FAMILIES), "laboratory_goals": len(EXAMPLES), "laboratory_pvs": sum(map(len, SPECS.values())),
        "regression_tests": count, "kit_receipt": str(kit_path.relative_to(ROOT)), "lab_receipt": str(lab_path.relative_to(ROOT)),
        "coverage": str(target.relative_to(ROOT)), "previous_python_hashes_preserved": True,
        "document_validation": str(docs_path.relative_to(ROOT)), "free_bytes": shutil.disk_usage(ROOT).free,
        "exports": {"Markdown": "rebuilt", "HTML": "rebuilt", "TeX": "inherited_2026-10-23.1", "PDF": "inherited_2026-10-23.1", "DOCX": "inherited_2026-10-23.1"},
        "inherited_export_hashes": inherited_exports,
        "limits": ["Synthetic model success does not establish hardware or protocol-driver acceptance",
                   "All kit cases are checked across bounded sequential native batches; an uninterrupted all-41 GUI run was externally terminated",
                   "Thermal equilibrium/long trajectories are deterministic-model checks; native CA checks short heating/disturbance behavior",
                   "One default kit scenario per case; exhaustive parameter combinations remain untested",
                   "A one-second buzzer ON observation was missed once under scheduling delay; the failed check and later passing trace are retained, with a manual longer-pulse lesson",
                   "Fresh-user timing and clean installation are unmeasured; macOS only",
                   "No new portable ZIP; separate new Studio manual exports and native project workflows have their own evidence records"],
        "receipt_hashes": {str(path.relative_to(ROOT)): digest(path) for path in (kit_path, lab_path, docs_path, build_path, test_path, target)},
    }
    assert result["free_bytes"] >= 4 * 2**30
    (ROOT / "evidence/EXPANSION_STATUS.json").write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({"status": result["status"], "cases": len(RECIPES), "lab_goals": len(EXAMPLES), "regression_tests": count}))


if __name__ == "__main__":
    main()
