"""Write a metadata-only project inventory and inherited 41-case coverage map."""
import argparse
from collections import Counter
import csv
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import shutil
import stat
import tempfile

PROJECT = Path(__file__).resolve().parents[3]
RELEASE = Path(__file__).resolve().parents[1]
OUTPUT = RELEASE / "file-lists"
APP = PROJECT / "releases/2026-10-23.3"
RESERVE = 4 * 1024 ** 3


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def inventory(root, excluded):
    """Use lstat throughout so directory symlinks remain one inventory entry."""
    rows, errors = [], []
    pending = [root]
    while pending:
        directory = pending.pop()
        try:
            with os.scandir(directory) as entries:
                for entry in entries:
                    path = Path(entry.path)
                    if path == excluded:
                        continue
                    try:
                        info = entry.stat(follow_symlinks=False)
                        if stat.S_ISDIR(info.st_mode):
                            pending.append(path)
                            continue
                        kind = "symlink" if stat.S_ISLNK(info.st_mode) else "file" if stat.S_ISREG(info.st_mode) else "other"
                        relative = path.relative_to(root)
                        group = relative.parts[0] if len(relative.parts) > 1 else "project-root"
                        rows.append({"relative_path": relative.as_posix(), "kind": kind,
                                     "bytes": info.st_size,
                                     "mtime_utc": datetime.fromtimestamp(info.st_mtime, timezone.utc).isoformat(),
                                     "group": group})
                    except OSError as error:
                        errors.append({"path": str(path.relative_to(root)), "error": str(error)})
        except OSError as error:
            errors.append({"path": str(directory.relative_to(root)), "error": str(error)})
    return sorted(rows, key=lambda row: row["relative_path"]), errors


def coverage():
    contract = json.loads((APP / "epics_lab/data/cases.json").read_text())
    manifest = json.loads((PROJECT / "planning/2026-10-21.1/SOURCE_MANIFEST.json").read_text())
    source_cases = {row["case_id"]: row for row in manifest["cases"]}
    receipt_path = APP / "evidence/KIT_CURRENT_RECEIPT.json"
    receipt = json.loads(receipt_path.read_text())
    assert receipt["status"] == "pass"
    for name, expected in receipt["source_hashes"].items():
        assert digest(APP / name) == expected, f"Inherited kit evidence is stale: {name}"
    rows = []
    app_relative = APP.relative_to(PROJECT).as_posix()
    profiles = contract["common_pv_profiles"]
    for case in contract["cases"]:
        case_id = case["case_id"]
        source = source_cases[case_id]
        assert source["sha256"] == case["source"]["sha256"]
        specs = profiles["DEVICE_COMMON"] + (profiles["OUTPUT_COMMON"] if case["has_output"] else []) + case["pvs"]
        suffixes = list(dict.fromkeys([item["suffix"] for item in specs] + ["SIM:INPUT", "SIM:FAULT", "SIM:DELAY", "SIM:PRESS"]))
        prefix = f"TRAIN:SIM:KIT:{case_id}:"
        native = receipt["case_receipts"][case_id]
        paths = [f"docs/lessons/CASE_{case_id}_EN.md", f"docs/lessons/CASE_{case_id}_ZH.md", native]
        assert all((APP / path).is_file() for path in paths)
        rows.append({"case_id": case_id, "device_en": case["title"]["en"], "device_zh": case["title"]["zh"],
                     "original_canonical_source": source["canonical_path"], "recorded_source_sha256": source["sha256"],
                     "source_currently_present": Path(source["canonical_path"]).is_file(),
                     "original_duplicate_aliases": " | ".join(source["duplicate_paths"]),
                     "device_interface": case["device_transport"],
                     "source_bcm_gpio_reference_only": " | ".join(map(str, case["source_observations"]["gpio_bcm_in_source"])),
                     "pv_prefix": prefix, "pv_count": len(suffixes),
                     "all_sim_pvs": " | ".join(prefix + suffix for suffix in suffixes),
                     "model": f"{app_relative}/epics_lab/model.py",
                     "ioc": f"{app_relative}/epics_lab/ioc.py",
                     "named_controls": f"{app_relative}/epics_lab/workbench.py",
                     "shared_tests": f"{app_relative}/tests/test_model.py | {app_relative}/tests/test_recipes.py",
                     "inherited_native_receipt": f"{app_relative}/{native}",
                     "evidence_status": "inherited .23.3 case scenario; current bound source hashes matched; not rerun",
                     "manual_en": f"{app_relative}/{paths[0]}", "manual_zh": f"{app_relative}/{paths[1]}",
                     "physical_wiring": "UNVERIFIED source reference; model identity and wiring require separate verification",
                     "operator_hardware_evidence": "UNVERIFIED"})
    assert len(rows) == 41 and len({row["case_id"] for row in rows}) == 41
    assert "3" not in {row["case_id"] for row in rows}
    assert sum(row["pv_count"] for row in rows) == 923
    return rows


def self_check():
    OUTPUT.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="inventory-check-", dir=OUTPUT) as temporary:
        root = Path(temporary)
        (root / ".hidden").write_text("h")
        (root / "._resource").write_text("a")
        (root / "nested").mkdir()
        (root / "nested/child").write_text("abc")
        excluded = root / "own-output"
        excluded.mkdir()
        (excluded / "ignored").write_text("x")
        (root / "directory-link").symlink_to(root / "nested", target_is_directory=True)
        (root / "broken-link").symlink_to(root / "missing")
        rows, errors = inventory(root, excluded)
        by_name = {row["relative_path"]: row for row in rows}
        expected = {".hidden", "._resource", "nested/child", "directory-link", "broken-link"}
        assert not errors and expected <= set(by_name)
        # PSSD may create AppleDouble companions; they belong in the full inventory.
        assert all(Path(name).name.startswith("._") for name in set(by_name) - expected)
        assert not any(name.startswith(("own-output/", "directory-link/")) for name in by_name)
        assert by_name["directory-link"]["kind"] == by_name["broken-link"]["kind"] == "symlink"
        assert by_name["nested/child"]["bytes"] == 3
        assert all(row["mtime_utc"].endswith("+00:00") for row in rows)
    return {"inventory_fixture": "PASS", "case_rows": len(coverage()), "pv_count": 923}


def write_csv(path, rows):
    with path.open("w", newline="", encoding="utf-8-sig") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def write_readmes(count, groups):
    table = "\n".join(f"| `{name}` | {total:,} |" for name, total in sorted(groups.items()))
    for language in ("EN", "ZH"):
        en = language == "EN"
        text = (f"# Project file map\n\nThis snapshot lists {count:,} files, symlinks and any other non-directory filesystem entries under `{PROJECT}`. It includes hidden files, AppleDouble metadata, runtime dependencies, earlier releases, outputs and evidence. It does not follow symlinks, list directory entries, or read file contents. Only this `file-lists/` output subtree is excluded to avoid inventorying its own changing output. Scan errors and the UTC scan interval are recorded in `INVENTORY_RECEIPT.json`; this is a filesystem snapshot, not an atomic backup.\n\n"
                if en else f"# 项目文件地图\n\n本次快照列出 `{PROJECT}` 下 {count:,} 个文件、符号链接及其他非目录条目，包括隐藏文件、AppleDouble 元数据、运行环境依赖、历史版本、实验输出与证据。不跟随符号链接，不列目录本身，也不读取文件内容。仅排除本 `file-lists/` 输出子树，避免清单递归包含自身变化的输出。扫描错误及 UTC 扫描起止时间见 `INVENTORY_RECEIPT.json`；这是文件系统快照，不是原子备份。\n\n")
        text += ("| File | Use |\n| --- | --- |\n| `ALL_PROJECT_FILES.csv` | Filterable full list: project-relative path, kind, bytes, UTC modification time, group |\n| `ALL_PROJECT_FILES.txt` | Same complete list as tab-separated readable text |\n| `CASE_SOURCE_DEVICE_PV_TEST_MANUAL.csv` | All 41 canonical cases: original notebook, device/interface, all 923 SIM PVs, code, inherited native test receipt and separate EN/ZH lessons |\n| `INVENTORY_RECEIPT.json` | Scope, counts, self-checks, source/output hashes, scan errors and storage reserve |\n\n"
                 if en else "| 文件 | 用途 |\n| --- | --- |\n| `ALL_PROJECT_FILES.csv` | 可筛选完整清单：项目相对路径、类型、字节数、UTC 修改时间、分组 |\n| `ALL_PROJECT_FILES.txt` | 相同完整清单，使用制表符分隔的可读文本 |\n| `CASE_SOURCE_DEVICE_PV_TEST_MANUAL.csv` | 全部 41 个标准案例：原笔记本、设备/接口、923 个 SIM PV、代码、继承的原生测试收据及独立中英文课程 |\n| `INVENTORY_RECEIPT.json` | 范围、计数、自检、来源/输出哈希、扫描错误与空间余量 |\n\n")
        text += ("Start with the .25.2 zero-to-one guide and the preserved .23.2 `Start_First_Lesson.command`. `.23.3/epics_lab/` is application code; `examples/` holds configurations; `tests/` and `evidence/` record different checks; `outputs/` contains saved runs; `docs/lessons/` contains the individual EN/ZH guides; `runtime/` is the owner Mac environment. Planning and older releases preserve history. The unfinished .25.1 manual library retains its own separate scope.\n\nThe case map rechecks the existing .23.3 receipt's bound code hashes; it does not rerun cases or rehash original vendor notebooks. Notebook paths and recorded hashes come from the source manifest. GPIO values are source references, not approved physical wiring. Physical hardware and clean installation on another machine remain unverified.\n\n"
                 if en else "先读 .25.2 从零到一指南，再运行保留的 .23.2 `Start_First_Lesson.command`。`.23.3/epics_lab/` 是程序代码；`examples/` 是配置；`tests/` 与 `evidence/` 记录不同范围检查；`outputs/` 是保存结果；`docs/lessons/` 是各案例独立中英文课程；`runtime/` 是所有者 Mac 的环境。规划与旧发布版保留历史。未完成的 .25.1 手册库保留其独立范围。\n\n案例矩阵重新核对已有 .23.3 收据绑定的代码哈希，不重新运行案例，也不重新计算原厂笔记本哈希。笔记本路径与已记录哈希来自来源清单。GPIO 数值仅作源码参考，不是已批准的实物接线。实物验收及其他电脑的全新安装仍未验证。\n\n")
        text += ("| Project group | Entries |\n| --- | ---: |\n" if en else "| 项目分组 | 条目数 |\n| --- | ---: |\n") + table
        text += ("\n\nRegenerate from the project root:\n\n" if en else "\n\n在项目根目录重新生成：\n\n")
        text += "```sh\nruntime/py312/bin/python -B releases/2026-10-25.2/tools/build_file_lists.py\n```\n"
        (OUTPUT / f"README_{language}.md").write_text(text, encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-check-only", action="store_true")
    args = parser.parse_args()
    free_before = shutil.disk_usage(PROJECT).free
    if free_before < RESERVE + 64 * 1024 ** 2:
        raise SystemExit("Need 4 GiB reserve plus 64 MiB inventory headroom; no files written.")
    checks = self_check()
    if args.self_check_only:
        print(json.dumps(checks))
        return
    started = datetime.now(timezone.utc).isoformat()
    rows, errors = inventory(PROJECT, OUTPUT)
    finished = datetime.now(timezone.utc).isoformat()
    assert len(rows) == len({row["relative_path"] for row in rows})
    case_rows = coverage()
    write_csv(OUTPUT / "ALL_PROJECT_FILES.csv", rows)
    with (OUTPUT / "ALL_PROJECT_FILES.txt").open("w", encoding="utf-8") as stream:
        stream.write("relative_path\tkind\tbytes\tmtime_utc\tgroup\n")
        for row in rows:
            stream.write("\t".join(str(value).replace("\t", "\\t").replace("\n", "\\n").replace("\r", "\\r") for value in row.values()) + "\n")
    write_csv(OUTPUT / "CASE_SOURCE_DEVICE_PV_TEST_MANUAL.csv", case_rows)
    groups = Counter(row["group"] for row in rows)
    write_readmes(len(rows), groups)
    inputs = [Path(__file__).resolve(), APP / "epics_lab/data/cases.json", APP / "evidence/KIT_CURRENT_RECEIPT.json", PROJECT / "planning/2026-10-21.1/SOURCE_MANIFEST.json"]
    output_names = ["ALL_PROJECT_FILES.csv", "ALL_PROJECT_FILES.txt", "CASE_SOURCE_DEVICE_PV_TEST_MANUAL.csv", "README_EN.md", "README_ZH.md"]
    receipt = {"scope": "metadata-only complete project files/symlinks; no symlink following; directories not listed",
               "project_root": str(PROJECT), "excluded_subtree": str(OUTPUT.relative_to(PROJECT)),
               "includes": ["hidden files", "AppleDouble", "runtime dependencies", "historical releases", "results", "evidence"],
               "scan_started_utc": started, "scan_finished_utc": finished, "atomic_snapshot": False,
               "entries": len(rows), "kinds": dict(Counter(row["kind"] for row in rows)), "groups": dict(groups),
               "total_entry_bytes": sum(row["bytes"] for row in rows), "scan_errors": errors,
               "checks": checks, "case_count": len(case_rows), "pv_count": sum(row["pv_count"] for row in case_rows),
               "case_evidence": "Inherited .23.3 native KIT scenarios; bound code hashes rechecked; no cases or hardware rerun",
               "source_hashes": {str(path.relative_to(PROJECT)): digest(path) for path in inputs},
               "output_hashes": {name: digest(OUTPUT / name) for name in output_names},
               "free_bytes_before": free_before, "free_bytes_after": shutil.disk_usage(PROJECT).free,
               "required_reserve_bytes": RESERVE, "status": "PASS" if not errors else "INCOMPLETE_SCAN"}
    (OUTPUT / "INVENTORY_RECEIPT.json").write_text(json.dumps(receipt, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({key: receipt[key] for key in ("status", "entries", "kinds", "case_count", "pv_count", "free_bytes_after")}))
    if errors:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
