import hashlib
import json
import re
import shutil
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXCLUDED = {"__pycache__", ".runtime", ".venv", "build_logs", "evidence", "outputs"}


def main():
    if shutil.disk_usage(ROOT).free < 4 * 2**30:
        raise RuntimeError("Keep at least 4 GiB free before packaging")
    destination = ROOT / "dist"
    destination.mkdir(exist_ok=True)
    selected = []
    for relative in ("epics_lab", "examples", "site", "tests", "docs/content", "docs/generated", "docs/lessons", "docs/exports", "docs/diagrams"):
        for path in (ROOT / relative).rglob("*"):
            if path.is_file() and not path.is_symlink() and not any(part in EXCLUDED or part.startswith("._") for part in path.relative_to(ROOT).parts):
                if path.suffix in (".aux", ".log", ".toc", ".out"):
                    continue
                selected.append(path)
    for relative in ("README.md", "requirements.lock", "pyproject.toml", "Start_Simulator.command", "Setup_Simulator.command", "THIRD_PARTY_NOTICES.md", "docs/principles.json", "docs/README.md", "tools/build_docs.py", "tools/validate_docs.py", "tools/validate_integration.py", "tools/validate_desktop.py"):
        selected.append(ROOT / relative)
    entries = {str(path.relative_to(ROOT)): path.read_bytes() for path in selected}
    for language in ("EN", "ZH"):
        source = ROOT / f"docs/ADAPTERS_{language}.md"
        text = source.read_text()
        text = re.sub(r"`/(?:Users|Volumes)/[^`\n]+`", lambda match: "`" + match.group(0).strip("`").split("/")[-1] + "`", text)
        entries[f"docs/ADAPTERS_{language}.md"] = text.encode()
    for name in ("SOURCE_PROVENANCE.md", "CHANGES_FROM_SOURCE.md", "VALIDATION_STATUS.md", "OPERATING_MANUAL.md", "REPRODUCTION_EN.md", "REPRODUCTION_ZH.md"):
        source = ROOT / "docs" / name
        if source.exists():
            text = re.sub(r"`/(?:Users|Volumes)/[^`\n]+`", lambda match: "`" + match.group(0).strip("`").split("/")[-1] + "`", source.read_text())
            entries["docs/" + name] = text.encode()
    entries["START_HERE.md"] = (
        "# Portable EPICS simulator\n\n"
        "Install Python 3.12, create .venv and install requirements.lock. On macOS open Setup_Simulator.command, then Start_Simulator.command. "
        "The environment is not included. Read the EN or ZH handbook under docs/exports, or open site/index.html. "
        "Choose L001 and click Start simulation. This package has no physical backend.\n\n"
        "The owner runtime path mentioned in README is optional. The portable route uses .venv or EPICS_LAB_PYTHON. "
        "Fresh-user timing, Linux/Pi/Windows operation and hardware commissioning remain unverified. "
        "Original vendor notebooks and private laboratory configurations are excluded.\n"
    ).encode()
    status = ROOT / "evidence/RELEASE_STATUS.json"
    if status.exists():
        entries["evidence/RELEASE_STATUS.json"] = status.read_bytes()
        entries["evidence/SOURCE_DEVICE_PV_TEST_MANUAL.csv"] = (ROOT / "evidence/SOURCE_DEVICE_PV_TEST_MANUAL.csv").read_bytes()
        status_data = json.loads(status.read_text())
        receipt_names = {
            "evidence/model-tests.txt", "evidence/SYNTAX_VALIDATION.json",
            "evidence/BROWSER_VALIDATION.json", "evidence/DOCX_VISUAL_REVIEW.json",
            "evidence/DOCX_RENDER_MANIFEST.json",
        }
        receipt_names.update(status_data[key] for key in ("integration_receipt", "desktop_receipt") if status_data.get(key))
        for format_data in status_data["formats"].values():
            review = format_data.get("visual_review")
            if isinstance(review, dict):
                receipt_names.add(review["receipt"])
        for name in sorted(receipt_names):
            content = (ROOT / name).read_text().replace(str(ROOT), "RELEASE_DIR")
            if name.endswith(".json"):
                def portable_metadata(value):
                    if isinstance(value, dict):
                        return {key: portable_metadata(item) for key, item in value.items()}
                    if isinstance(value, list):
                        return [portable_metadata(item) for item in value]
                    if isinstance(value, str) and value.startswith(("/Users/", "/Volumes/")):
                        return "OWNER_REFERENCE/" + Path(value).name
                    return value
                content = json.dumps(portable_metadata(json.loads(content)), ensure_ascii=False, indent=2) + "\n"
            entries[name] = content.encode()
        entries["evidence/PORTABLE_EVIDENCE.md"] = (
            "# Portable evidence scope\n\n"
            "Selected model, IOC/client, desktop, browser and hash-bound export review receipts are included. "
            "Absolute owner runtime paths in review metadata are reduced to OWNER_REFERENCE/basename; "
            "the reviewed document hashes and declared review scope are preserved. "
            "Referenced run bundles, screenshots, contact sheets, renderer tools and earlier failures remain in the owner's project. "
            "Their absence from this ZIP does not change the receipt's stated scope. "
            "The archive's own SHA-256 and extracted-package validation are external delivery receipts, since they are produced after packaging. "
            "Use PACKAGE_MANIFEST.json to verify the files in this ZIP.\n"
        ).encode()
    for name in ("BUILD_MANIFEST.json", "STATIC_VALIDATION.json"):
        source = ROOT / "docs" / name
        if source.exists():
            content = source.read_text().replace(str(ROOT), "RELEASE_DIR")
            entries["docs/" + name] = content.encode()
    manifest = {"schema_version": 1, "release": "2026-10-23.1", "scope": "portable_synthetic_training", "files": {name: hashlib.sha256(content).hexdigest() for name, content in sorted(entries.items())}}
    entries["PACKAGE_MANIFEST.json"] = (json.dumps(manifest, indent=2) + "\n").encode()
    target = destination / "EPICS_Lab_Simulator_2026-10-23.1.zip"
    with zipfile.ZipFile(target, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for name, content in sorted(entries.items()):
            info = zipfile.ZipInfo("EPICS_Lab_Simulator/" + name, (2026, 10, 23, 0, 0, 0))
            info.external_attr = (0o100755 if name.endswith(".command") else 0o100644) << 16
            info.compress_type = zipfile.ZIP_DEFLATED
            archive.writestr(info, content)
    with zipfile.ZipFile(target) as archive:
        if archive.testzip() is not None:
            raise RuntimeError("Archive CRC verification failed")
        for name, expected in manifest["files"].items():
            if hashlib.sha256(archive.read("EPICS_Lab_Simulator/" + name)).hexdigest() != expected:
                raise RuntimeError("Package hash mismatch: " + name)
    receipt = {"status": "pass", "archive": str(target.relative_to(ROOT)), "bytes": target.stat().st_size, "sha256": hashlib.sha256(target.read_bytes()).hexdigest(), "file_count": len(entries), "excluded": ["runtime", "raw_vendor_sources", "private_endpoints", "rendered_qa_images", "owner_source_paths"], "acceptance": "archive contents verified; see separate extracted runtime check"}
    (destination / "PACKAGE_RECEIPT.json").write_text(json.dumps(receipt, indent=2) + "\n")
    print(json.dumps(receipt, indent=2))


if __name__ == "__main__":
    main()
