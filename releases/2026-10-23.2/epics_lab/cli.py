import argparse
import importlib.metadata
import json
import shutil
import subprocess
import sys
import time
from pathlib import Path

from .config import load
from .ioc import ROOT


def doctor():
    dependencies = {}
    for name in ("caproto", "PySide6-Essentials", "numpy", "shiboken6"):
        try:
            dependencies[name] = importlib.metadata.version(name)
        except importlib.metadata.PackageNotFoundError:
            dependencies[name] = "MISSING"
    data = {"python": sys.version, "executable": sys.executable, "platform": sys.platform, "dependencies": dependencies, "free_gib": round(shutil.disk_usage(ROOT).free / 2**30, 2), "mode": "SIM", "physical": "unverified", "release_root": str(ROOT)}
    print(json.dumps(data, indent=2))
    return int(any(value == "MISSING" for value in dependencies.values()) or sys.version_info[:2] != (3, 12) or data["free_gib"] < 4)


def main():
    parser = argparse.ArgumentParser(description="EPICS laboratory learning simulator")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("doctor")
    validate = commands.add_parser("validate-config")
    validate.add_argument("config")
    run = commands.add_parser("run")
    run.add_argument("--config")
    run.add_argument("--desktop", action="store_true")
    record = commands.add_parser("record")
    record.add_argument("--config")
    record.add_argument("--seconds", type=float, default=2)
    record.add_argument("--output", required=True)
    report = commands.add_parser("report")
    report.add_argument("bundle")
    args = parser.parse_args()
    try:
        if args.command == "doctor":
            return doctor()
        if args.command == "report":
            from .recording import report as build_report
            print(build_report(args.bundle))
            return 0
        config = load(args.config)
        if args.command == "validate-config":
            print(json.dumps({"status": "valid", "config": config}, indent=2))
        elif args.command == "run":
            if args.desktop:
                from .ui import launch
                return launch(config, args.config)
            from .ioc import serve
            serve(config)
        elif args.command == "record":
            if not 0.1 <= args.seconds <= 60:
                raise ValueError("Recording duration must be between 0.1 and 60 seconds")
            if shutil.disk_usage(ROOT).free < 4 * 2**30:
                raise ValueError("Recording requires at least 4 GiB free")
            from .client import Client
            from .recording import save_bundle
            client = Client(config)
            snapshots = []
            start = time.time()
            try:
                while time.time() - start < args.seconds:
                    snapshots.append({"timestamp": time.time(), "values": client.snapshot(config["cases"])})
                    time.sleep(config["sample_period"])
            finally:
                client.close()
            end = time.time()
            time.sleep(1.1)
            journal = ROOT / ".runtime/commands.jsonl"
            events = [event for line in journal.read_text().splitlines() if start <= (event := json.loads(line))["timestamp"] <= end] if journal.exists() else []
            print(save_bundle(args.output, config, snapshots, events))
        return 0
    except (ValueError, RuntimeError, OSError) as error:
        print(f"EPICS Lab: {error}", file=sys.stderr)
        return 2
    except KeyboardInterrupt:
        return 130


if __name__ == "__main__":
    raise SystemExit(main())
