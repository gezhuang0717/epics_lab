import json
from pathlib import Path

from .catalogue import CASES

DEFAULT = {"schema_version": 1, "mode": "SIM", "cases": list(CASES), "interfaces": ["127.0.0.1"], "port": 6064, "repeater_port": 6065, "sample_period": 0.2}


def load(path=None):
    config = json.loads(Path(path).read_text()) if path else dict(DEFAULT)
    unknown = set(config) - set(DEFAULT)
    if unknown:
        raise ValueError(f"Unknown configuration keys: {sorted(unknown)}")
    config = DEFAULT | config
    if type(config["schema_version"]) is not int or config["schema_version"] != 1:
        raise ValueError("Unsupported configuration schema_version; expected 1")
    if config["mode"] != "SIM":
        raise ValueError("This release supports SIM only. Physical profiles require verified identity, wiring and a commissioned backend.")
    if config["interfaces"] != ["127.0.0.1"]:
        raise ValueError("Training IOC must bind only to 127.0.0.1")
    selected = config["cases"]
    if not isinstance(selected, list) or not selected or len(set(selected)) != len(selected) or set(selected) - set(CASES):
        raise ValueError("cases must be a nonempty unique list of known source IDs")
    for key in ("port", "repeater_port"):
        if type(config[key]) is not int or not 1024 <= config[key] <= 65535:
            raise ValueError(f"{key} must be an integer between 1024 and 65535")
    if config["port"] == config["repeater_port"]:
        raise ValueError("IOC and repeater ports must differ")
    if type(config["sample_period"]) not in (int, float) or not 0.05 <= config["sample_period"] <= 10:
        raise ValueError("sample_period must be between 0.05 and 10 s")
    return config
