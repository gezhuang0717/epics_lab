import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT.parents[1] / "planning/2026-10-21.2/CASE_REQUIREMENTS.json"
BATCHES = {
    "B1": ["1", "6"], "B2": ["2", "7", "8", "10", "11", "23"],
    "B3": ["12", "13", "14", "15", "16", "17"],
    "B4": ["18", "19", "20", "21", "28", "33"],
    "B5": ["25", "27", "29", "30", "31", "32"],
    "B6": ["22", "24", "26", "34", "37", "39"],
    "B7": ["4", "5", "9-1", "9-2", "35", "36"], "B8": ["38", "40", "41"],
}


def main():
    data = json.loads(SOURCE.read_text())
    data["schema_version"] = "3.0"
    data["source_contract_sha256"] = hashlib.sha256(SOURCE.read_bytes()).hexdigest()
    data["batches"] = BATCHES
    for profile in data["common_pv_profiles"].values():
        for spec in profile:
            if spec["suffix"] in ("MODE", "QUALITY", "READBACK:KIND"):
                spec["type"] = "string"
    for row in data["cases"]:
        row["phase"] = next(batch for batch, cases in BATCHES.items() if row["case_id"] in cases)
        row["source"]["canonical_path"] = Path(row["source"]["canonical_path"]).name
        row["source"]["duplicate_paths"] = [Path(name).name for name in row["source"]["duplicate_paths"]]
    target = ROOT / "epics_lab/data/cases.json"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")


if __name__ == "__main__":
    main()
