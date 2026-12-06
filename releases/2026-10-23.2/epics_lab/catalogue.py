import json
from pathlib import Path

DATA = json.loads((Path(__file__).parent / "data/cases.json").read_text())
CASES = {row["case_id"]: row for row in DATA["cases"]}
SIM_PVS = [
    {"suffix": "SIM:INPUT", "type": "float", "access": "rw", "unit": "fixture", "proposed_limits": [-1000000, 1000000]},
    {"suffix": "SIM:FAULT", "type": "string", "access": "rw", "unit": ""},
    {"suffix": "SIM:DELAY", "type": "float", "access": "rw", "unit": "s", "proposed_limits": [0, 5]},
    {"suffix": "SIM:PRESS", "type": "enum", "access": "wo", "unit": "", "proposed_limits": [0, 1]},
]


def specs(case_id):
    row = CASES[case_id]
    profiles = DATA["common_pv_profiles"]
    combined = profiles["DEVICE_COMMON"] + (profiles["OUTPUT_COMMON"] if row["has_output"] else []) + row["pvs"] + SIM_PVS
    return {item["suffix"]: item for item in combined}


def prefix(case_id):
    return f"TRAIN:SIM:KIT:{case_id}:"
