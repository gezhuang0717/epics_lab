import hashlib
import json
import os
import signal
import subprocess
import sys
import time
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from epics_lab.client import Client
from epics_lab.config import load


def main():
    destination = ROOT / "evidence" / time.strftime("portable-%Y%m%d-%H%M%S", time.gmtime())
    destination.mkdir()
    archive_path = ROOT / "dist/EPICS_Lab_Simulator_2026-10-23.1.zip"
    receipt = {"evidence_class": "EXTRACTED_PACKAGE_LOCAL_SIM", "archive_sha256": hashlib.sha256(archive_path.read_bytes()).hexdigest(), "platform": sys.platform, "independent_dependency_install": "not_tested_reuses_verified_Python312", "checks": {}}
    with zipfile.ZipFile(archive_path) as archive:
        for name in archive.namelist():
            if not name.startswith("EPICS_Lab_Simulator/") or ".." in Path(name).parts:
                raise ValueError("Unexpected archive path")
        archive.extractall(destination)
    portable = destination / "EPICS_Lab_Simulator"
    manifest = json.loads((portable / "PACKAGE_MANIFEST.json").read_text())
    for name, expected in manifest["files"].items():
        assert hashlib.sha256((portable / name).read_bytes()).hexdigest() == expected
    receipt["checks"]["all_file_hashes"] = len(manifest["files"])
    environment = os.environ | {"PYTHONPATH": "", "PYTHONNOUSERSITE": "1", "PYTHONDONTWRITEBYTECODE": "1"}
    def command(*arguments):
        result = subprocess.run([sys.executable, "-B", "-m", "epics_lab", *arguments], cwd=portable, env=environment, capture_output=True, text=True, timeout=45)
        (destination / (arguments[0] + ".log")).write_text(result.stdout + result.stderr)
        if result.returncode:
            raise RuntimeError(f"{arguments[0]} failed: {result.stderr}")
        return result
    process = None
    client = None
    try:
        command("doctor")
        command("validate-config", "examples/first_lesson.json")
        receipt["checks"]["doctor_and_validate_config"] = "pass"
        log = (destination / "ioc.log").open("w")
        process = subprocess.Popen([sys.executable, "-B", "-m", "epics_lab", "run", "--config", "examples/first_lesson.json"], cwd=portable, env=environment, stdout=log, stderr=log)
        client = Client(load(ROOT / "examples/first_lesson.json"))
        deadline = time.monotonic() + 30
        while True:
            try:
                assert client.read("1", "MODE") == "SIM"
                break
            except Exception:
                if time.monotonic() > deadline:
                    raise
                time.sleep(0.2)
        client.write("1", "ENABLE", 1)
        client.write("1", "RED:SET", 45)
        time.sleep(0.4)
        assert client.read("1", "RED:ACK") == 45
        receipt["checks"]["extracted_ioc_get_put"] = "pass"
        command("record", "--config", "examples/first_lesson.json", "--seconds", "1", "--output", "outputs/portable-cli-run")
        receipt["checks"]["cli_record"] = "pass"
        journal = portable / ".runtime/commands.jsonl"
        before = journal.read_bytes()
        command("report", "outputs/portable-cli-run")
        assert journal.read_bytes() == before
        run = portable / "outputs/portable-cli-run"
        assert all((run / name).is_file() for name in ("manifest.json", "scalars.jsonl", "commands.jsonl", "events.jsonl", "report.html", "scalars.csv", "trend.svg"))
        receipt["checks"]["cli_report_csv_svg_no_replay"] = "pass"
        command("validate-config", "examples/sim.json")
        receipt["status"] = "pass"
    except Exception as error:
        receipt["status"] = "failed"
        receipt["error"] = f"{type(error).__name__}: {error}"
        raise
    finally:
        if client:
            client.close()
        if process and process.poll() is None:
            process.send_signal(signal.SIGINT)
            try:
                process.wait(timeout=8)
            except subprocess.TimeoutExpired:
                process.kill()
                process.wait()
        (destination / "receipt.json").write_text(json.dumps(receipt, indent=2) + "\n")
        print(destination)


if __name__ == "__main__":
    main()
