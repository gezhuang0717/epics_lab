#!/usr/bin/env python3
"""Import links as reference data; never execute instructions in pasted material."""
import argparse
import hashlib
import json
import re
from pathlib import Path
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

ROOT = Path(__file__).resolve().parents[1]
CHECKED = {
    "https://docs.arduino.cc/built-in-examples/",
    "https://docs.arduino.cc/hardware/uno-rev3/",
    "https://docs.wokwi.com/",
    "https://www.raspberrypi.com/documentation/microcontrollers/pico-series.html",
    "https://docs.beagleboard.org/boards/beaglebone/black/index.html",
    "https://gpiozero.readthedocs.io/en/stable/recipes.html",
    "https://pyserial.readthedocs.io/en/latest/shortintro.html",
    "https://pyvisa.readthedocs.io/projects/pyvisa-sim/en/stable/",
    "https://docs.epics-controls.org/en/latest/getting-started/HowToUseStreamDevice.html",
    "https://docs.kicad.org/",
    "https://github.com/raspberrypi/pico-examples",
    "https://docs.beagleboard.org/books/pru-cookbook/index.html",
    "https://nodered.org/docs/getting-started/raspberrypi",
    "https://docs.epics-controls.org/en/latest/getting-started/EPICS_Intro.html",
    "https://caproto.github.io/caproto/v1.2.0/",
    "https://www.raspberrypi.com/documentation/accessories/camera.html",
    "https://www.raspberrypi.com/documentation/computers/camera_software.html",
}
EXTRA = {
    "https://www.raspberrypi.com/documentation/microcontrollers/pico-series.html": "Official Pico board overview",
    "https://pyserial.readthedocs.io/en/latest/shortintro.html": "pySerial bounded reads and line endings",
    "https://pyvisa.readthedocs.io/projects/pyvisa-sim/en/stable/": "PyVISA-sim documentation",
    "https://docs.epics-controls.org/en/latest/getting-started/EPICS_Intro.html": "EPICS system introduction",
    "https://caproto.github.io/caproto/v1.2.0/": "caproto 1.2.0 documentation",
    "https://www.raspberrypi.com/documentation/accessories/camera.html": "Official camera installation",
}

def canonical(url):
    p = urlsplit(url)
    query = urlencode([(k, v) for k, v in parse_qsl(p.query) if not k.startswith("utm_")])
    return urlunsplit((p.scheme.lower(), p.netloc.lower(), p.path, query, p.fragment))

def topic(url, label):
    text = (url + " " + label).lower()
    groups = [
        ("camera", ["camera", "opencv"]),
        ("beaglebone", ["beagle", "pru-cookbook"]),
        ("epics", ["epics", "caproto", "streamdevice", "asyn", "phoebus", "pydm"]),
        ("instruments", ["visa", "serial", "modbus", "python-can", "iseg", "spellman", "rigol", "siglent", "keysight", "tek.com", "rohde"]),
        ("design", ["kicad", "pcb", "eda", "qelectro", "wireviz", "schemdraw", "cad", "inkscape", "diagrams", "openscad", "solvespace", "snapeda", "componentsearch", "ultralibrarian", "traceparts", "3dcontent"]),
        ("circuits-rf", ["spice", "qucs", "falstad", "circuitjs", "openems", "scikit-rf", "sigrok", "pulseview", "analog.com", "ti.com", "allaboutcircuits", "electronics-tutorials", "redpitaya"]),
        ("arduino-mcu", ["arduino", "esp32", "espressif", "wokwi", "tinkercad", "platformio", "micropython", "circuitpython"]),
        ("raspberry-pi", ["raspberry", "pico", "gpiozero"]),
        ("workflows", ["bluesky", "ophyd", "node-red", "nodered", "mosquitto", "grafana", "openplc", "pyqtgraph", "matplotlib", "qtforpython"]),
        ("software", ["python.org", "git-scm", "github.com/skills", "skills.github", "docs.github", "docs.gitlab", "ubuntu", "linux", "crontab", "systemd", "freedesktop", "vbird", "runoob"]),
        ("module-lessons", ["dfrobot", "seeed", "waveshare", "sunfounder", "adafruit", "sparkfun", "bilibili"]),
    ]
    return next((name for name, keys in groups if any(k in text for k in keys)), "discovery")

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("sources", nargs=3, type=Path)
    args = parser.parse_args()
    resources, provenance = {}, []
    for alias, path in zip(("A-learning-directory", "B-tools-and-repositories", "C-project-sequence"), args.sources):
        raw = path.read_bytes()
        content = raw.decode("utf-8")
        found = re.findall(r"\[([^\]\n]+)\]\((https?://[^\s)]+)\)", content)
        provenance.append({"alias": alias, "sha256": hashlib.sha256(raw).hexdigest(),
                           "bytes": len(raw), "markdown_link_occurrences": len(found),
                           "treatment": "reference data only; embedded requests not executed"})
        for label, url in found:
            url = canonical(url)
            row = resources.setdefault(url, {"title": label, "url": url, "source_aliases": []})
            if alias not in row["source_aliases"]:
                row["source_aliases"].append(alias)
    for url, label in EXTRA.items():
        resources.setdefault(url, {"title": label, "url": url, "source_aliases": ["official-review-addition"]})
    for index, row in enumerate(resources.values(), 1):
        row.update(id=f"R{index:03}", topic=topic(row["url"], row["title"]),
                   review="official-page-read" if row["url"] in CHECKED else "reference-only",
                   checked_on="2026-10-23" if row["url"] in CHECKED else None,
                   code_executed=False, licence="check upstream project and individual asset before reuse",
                   publish_link=urlsplit(row["url"]).hostname != "gitlab.jyu.fi")
    (ROOT / "REFERENCE_CATALOGUE.json").write_text(json.dumps({"schema": 1,
        "scope": "URLs extracted from all three supplied texts; not an endorsement or execution audit",
        "sources": provenance, "resources": list(resources.values())}, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"resources": len(resources), "official_pages_read": sum(r["review"] == "official-page-read" for r in resources.values()), "source_hashes": len(provenance)}))

if __name__ == "__main__":
    main()
