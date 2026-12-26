"""Mistakes in mylab.yaml must be caught before anything starts."""
import copy
from pathlib import Path

import pytest
import yaml

from labepics import generate, model

EXAMPLE = Path(__file__).parent.parent / "mylab.yaml"


@pytest.fixture
def raw():
    return copy.deepcopy(yaml.load(EXAMPLE.read_text(), Loader=model._NoRepeats))


def problems(raw):
    with pytest.raises(model.LabError) as e:
        model.parse(raw)
    return str(e.value)


def test_example_is_valid(raw):
    assert len(model.parse(raw).channels) == 24


def test_interlock_on_a_name_that_does_not_exist(raw):
    """The fault found in the old trapbend.db: a link to nothing that counted as safe."""
    raw["groups"]["High voltage"]["HV:Mirror1"]["interlock"] = ["Pressure:Tarp < 1e-5"]
    assert "Pressure:Tarp" in problems(raw)


def test_two_channels_on_one_terminal(raw):
    raw["groups"]["High voltage"]["HV:Mirror2"]["ao"] = 0
    assert "already used by HV:Mirror1" in problems(raw)


def test_terminal_that_is_not_fitted(raw):
    raw["groups"]["Vacuum"]["Valve:Gate"]["do"] = 8
    assert "does not exist" in problems(raw)


def test_limit_above_supply_range(raw):
    raw["groups"]["High voltage"]["HV:Mirror1"]["max"] = 6000
    assert "not above range" in problems(raw)


def test_misspelt_setting(raw):
    raw["groups"]["High voltage"]["HV:Mirror1"]["interlok"] = []
    assert "interlok" in problems(raw)


def test_one_box_in_two_places(raw):
    raw["devices"]["WAGO2"]["address"] = raw["devices"]["WAGO1"]["address"]
    assert "same address" in problems(raw)


def test_number_written_as_text(raw):
    raw["groups"]["High voltage"]["HV:Mirror1"]["ramp"] = "fast"
    assert "must be a number" in problems(raw)


def test_command_cannot_break_out_of_its_link(raw):
    raw["groups"]["RF"]["RF:Buncher:Frequency"]["set"] = 'FREQ) X"'
    assert "'set' may use only" in problems(raw)


def test_repeated_name():
    with pytest.raises(model.LabError, match="appears twice"):
        yaml.load("a: {x: 1, x: 2}", Loader=model._NoRepeats)


def test_drawing_with_a_name_that_does_not_exist(raw):
    raw["beamline"][1]["channel"] = "HV:Einzl"
    assert "HV:Einzl" in problems(raw)


def test_two_supplies_on_one_iseg_channel(raw):
    raw["groups"]["High voltage"]["HV:MCP"]["channel"] = 0
    assert "already serves HV:Source" in problems(raw)


def test_serial_port_address(raw):
    raw["devices"]["GAUGE2"]["address"] = "/dev/ttyUSB0@9600"
    lab = model.parse(raw)
    plan = generate.Plan(lab, hardware=True)
    script = generate._start_script(lab, plan, "vacuum", Path("/tmp"), [])
    assert 'drvAsynSerialPortConfigure("GAUGE2", "/dev/ttyUSB0"' in script and '"baud", "9600"' in script
    raw["devices"]["WAGO1"]["address"] = "/dev/ttyUSB1@9600"
    assert "network address" in problems(raw)


def test_snapshot_names_stay_inside_their_folder(tmp_path, monkeypatch):
    from labepics import snapshot
    monkeypatch.setattr(generate, "DATA", tmp_path)
    for name in ("../x", "a/b", "", ".hidden"):
        with pytest.raises(ValueError):
            snapshot.path(name)


def test_write_access_limited_to_listed_pcs(raw):
    raw["control_hosts"] = ["192.168.50.2"]
    text = generate._access(model.parse(raw))
    assert "HAG(control)" in text and '"192.168.50.2"' in text
