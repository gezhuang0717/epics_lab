"""Assemble the manual library from the maintained bilingual sources.

This module does not start an IOC, import vendor examples, or approve wiring.
"""
from __future__ import annotations

from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import sys
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

from build_docs import format_common, lesson_markdown, portable_adapter_text, table
from build_more_examples import kit_page, lab_documents
from build_studio_manuals import project_sections
from epics_lab.lab_models import FAMILIES, MODEL_INFO, SPECS
from epics_lab.projects import PROJECTS
from epics_lab.recipes import RECIPES

RELEASE = "2026-10-25.1"
LANGUAGES = ("en", "zh")
SOURCE = ROOT / "manuals/source"


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def sections(text):
    """Return the ordered level-two sections without changing fenced code."""
    matches = list(re.finditer(r"^## ([^\n]+)\n", text, re.M))
    return [text[match.start():matches[index + 1].start() if index + 1 < len(matches) else len(text)].strip()
            for index, match in enumerate(matches)]


def body(text):
    return re.sub(r"\A# [^\n]*\n\s*", "", text, count=1).strip()


def headings(text, shift=1):
    in_code = False
    lines = []
    for line in text.splitlines():
        if line.startswith("```"):
            in_code = not in_code
        if not in_code:
            line = re.sub(r"^(#{1,5}) ", lambda match: "#" * min(6, len(match[1]) + shift) + " ", line)
        lines.append(line)
    return "\n".join(lines)


def normalize(text, origin):
    """Rebase local links to manual sources and keep them within this release."""
    origin = Path(origin)
    # U+2103 is absent in the Latin PDF font; retain the unit as degree + C.
    text = text.replace("℃", "°C")
    text = text.replace("/Volumes/PSSD/codex/epics/releases/2026-10-23.3", str(ROOT))
    text = text.replace("Release 2026-10-23.3.", f"Manual edition {RELEASE}.")
    text = text.replace("Use this release, `2026-10-23.3`", f"Use this release, `{RELEASE}`")
    text = text.replace("2026-10-23.3", RELEASE)
    text = re.sub(r"<!-- PROJECTS (?:BEGIN|END) -->", "", text)
    text = re.sub(r"\{#pv-reference\}", "", text)

    def link(match):
        target = match[1]
        if target.startswith(("#", "https://", "http://", "mailto:")):
            return match[0]
        parsed = urlsplit(target)
        if parsed.scheme or not parsed.path:
            raise ValueError(f"Unsupported local manual link: {target}")
        path = (origin / parsed.path).resolve()
        if not path.is_relative_to(ROOT):
            raise ValueError(f"Manual link escapes release: {target}")
        relative = os.path.relpath(path, SOURCE).replace(os.sep, "/")
        suffix = ("?" + parsed.query if parsed.query else "") + ("#" + parsed.fragment if parsed.fragment else "")
        return "](" + relative + suffix + ")"

    return re.sub(r"\]\(([^\s)]+)\)", link, text).strip()


def read(relative):
    return (ROOT / relative).read_text(encoding="utf-8")


def source_hold_note(language):
    return ("A phase must satisfy both its wall-clock hold and the elapsed timestamps of observed source samples. Cached data cannot complete the source hold. "
            "In `project-points.csv`, `hold_s` records wall time and `source_hold_s` records source exposure; the corresponding JSON field is `source_hold_duration_s`. "
            "Nominal holds are minimum observation windows; acknowledgements, settling and communication add to the actual run duration."
            if language == "en" else
            "每个阶段必须同时满足墙钟保持时间和已观察来源样本时间戳的跨度；缓存旧数据不能完成来源保持。"
            "`project-points.csv` 中 `hold_s` 是墙钟时间，`source_hold_s` 是来源观察时长，对应 JSON 字段为 `source_hold_duration_s`。"
            "标称保持是最短观察窗口；确认、稳定与通信会增加实际总运行时间。")


def wire_record(case, language):
    en = language == "en"
    observed = case.get("source_observations", {})
    gpio = observed.get("gpio_bcm_in_source", [])
    addresses = observed.get("i2c_addresses_explicit_in_source", [])
    adc = observed.get("adc_channels_in_source", [])
    unknown = "UNVERIFIED — record exact equipment" if en else "未核实——填写准确设备"
    rows = []
    for pin in gpio:
        rows.append([f"BCM {pin}", unknown, "BCM; physical pin unverified" if en else "BCM；物理针脚未核实", unknown, unknown])
    for channel in adc:
        rows.append([f"ADC channel {channel}", unknown, "Source channel only" if en else "仅源码通道", unknown, unknown])
    for address in addresses:
        rows.append([f"I2C {address}", unknown, "Source address only" if en else "仅源码地址", unknown, unknown])
    if not rows:
        rows.append([unknown, unknown, unknown, unknown, unknown])
    text = ("## Editable physical connection record — draft\n\n"
            "The rows below transcribe source observations only. No wire is approved by this table. "
            "Complete the destination terminal, physical-pin number, direction, voltage domain, supply/ground, driver stage, bus ownership, "
            "reference drawing and reviewer before physical use. Power and ground are deliberately not inferred.\n\n") if en else (
            "## 可编辑实物接线记录——草案\n\n"
            "下表仅转录源码观察，不能批准任何接线。实物使用前逐项填写目标端子、物理针脚、方向、电压域、供电/地、驱动级、总线所有权、"
            "参考图与核实人员。这里不推断电源与接地。\n\n")
    text += table(["Observed source" if en else "源码观察", "Exact destination" if en else "准确目标端子", "Numbering" if en else "编号体系", "Direction / voltage" if en else "方向/电平", "Verification evidence" if en else "核实证据"], rows)
    return text


def lab_reference(language):
    en = language == "en"
    chunks = []
    for family in FAMILIES:
        chunks.append("## " + MODEL_INFO[family][f"title_{language}"] + "\n\n" + f"`TRAIN:SIM:LAB:{family}:`\n\n")
        rows = []
        for suffix, spec in SPECS[family].items():
            limits = " … ".join(map(str, spec.get("limits", [])))
            unit = spec.get("unit", "") or "1"
            wire = spec.get("ca_unit", unit)
            if wire != unit:
                unit += f"; CA {wire} (scale 1)"
            rows.append([f"`{suffix}`", spec["type"], spec["access"], unit, limits])
        chunks.append(table(["Suffix" if en else "后缀", "Type" if en else "类型", "Access" if en else "访问", "Unit" if en else "单位", "Limits" if en else "限值"], rows))
    return "\n\n".join(chunks)


def core_content(language, catalogue):
    en = language == "en"
    upper = language.upper()
    handbook = sections(read(f"docs/content/HANDBOOK_{upper}.md"))
    studio = sections(read(f"docs/content/STUDIO_SETUP_{upper}.md"))
    if len(handbook) != 9 or len(studio) != 13:
        raise ValueError("Manual source sections changed; recheck the explicit chapter mapping")
    doc_origin = ROOT / "docs/content"
    common_sources = [f"docs/content/HANDBOOK_{upper}.md", f"docs/content/STUDIO_SETUP_{upper}.md"]
    combine = lambda items: "\n\n".join(items)
    start = combine([studio[0], "## " + ("LED and button foundation" if en else "LED 与按钮基础课") + "\n\n" + headings(body(read(f"docs/content/FIRST_STEPS_{upper}.md"))),
                     "## " + ("Choose the next manual" if en else "选择下一本手册") + "\n\n" + (
                         "After saving one result, read Installation for another computer, Fundamentals for concepts, and the selected kit, laboratory or project manual for the next experiment. "
                         "The complete compilation contains every topic, but it is a reference book rather than a prerequisite for your first run."
                         if en else "保存一个结果后，换电脑时阅读安装手册，理解概念时阅读基础手册，下一次实验阅读对应套件、设备族或项目手册。完整合订本包含全部主题，是参考书，不是第一次运行前的必读材料。")])
    installation = combine(studio[1:4] + [handbook[1]])
    fundamentals = combine([handbook[2], studio[5]])
    operation = combine([studio[4], studio[9], handbook[3], handbook[5]])
    operation += "\n\n" + source_hold_note(language)
    operation += "\n\n" + ("On a laptop display, scroll the experiment body vertically to reach results and the saved path. Start, Enable, Run and STOP remain visible above the scroll area." if en else "在笔记本屏幕上，垂直滚动实验内容区域即可查看结果与保存路径；启动、使能、运行与 STOP 控件保留在滚动区域上方。")
    reference = combine([handbook[4], "## " + ("Shared kit PV contracts" if en else "套件公共 PV 契约"), format_common(catalogue, language), lab_reference(language)])
    reference += "\n\n" + ("The individual kit manuals contain every case-specific PV table, named request, range, formula and source observation. The three laboratory manuals contain all nine presets; the three Studio manuals contain complete phase definitions. Hardware prefixes remain reserved."
                                  if en else "各套件手册包含每个案例的专用 PV 表、有名称的请求、范围、公式和源码观察。三个实验室设备族手册包含全部九个预设，三个 Studio 项目手册包含完整阶段定义。硬件前缀仍为预留。")
    developer = combine([studio[11], handbook[6], body(read(f"docs/UPDATE_{upper}.md")), body(read(f"docs/REPRODUCTION_{upper}.md"))])
    developer += "\n\n## " + ("Manual library sources and rebuild" if en else "手册库来源与重建") + "\n\n"
    developer += ("`tools/manual_content.py` reads maintained bilingual content and code metadata; `manuals/CATALOGUE.json` lists 55 topic manuals and one complete compilation. "
                  "The catalogue binds source hashes; export and rendered-page review records are separate. The 41 kit manuals combine the current clickable-control recipe with principles, PVs, source observations and an unapproved wire record. "
                  "Rebuild the complete compilation using `python tools/build_manual_library.py --ids all --languages en,zh --formats md,html,tex,pdf,docx`. "
                  "Use `--ids '*'` to export every individual manual as well. Add `--render --dpi 110 --batch review` for the PDF/Word rendering batch. Inspect the final exported bytes before reusing any visual acceptance.\n"
                  if en else "`tools/manual_content.py` 读取已维护的双语内容与代码元数据，`manuals/CATALOGUE.json` 列出 55 本主题手册与一本完整合订本。目录绑定来源哈希，导出和页面检查记录另行保存。"
                  "41 本套件手册把当前可点击控件步骤与原理、PV、源码观察、未批准线表合并。运行 `python tools/build_manual_library.py --ids all --languages en,zh --formats md,html,tex,pdf,docx` 重建合订本，"
                  "用 `--ids '*'` 额外导出全部独立手册，用 `--render --dpi 110 --batch review` 渲染 PDF/Word 页面。复用视觉验收前必须检查最终导出字节。\n")
    troubleshooting = studio[10] + "\n\n" + ("## Source freshness, ownership and restart\n\n"
        "Inspect mode, connection, quality, source timestamp and output enable together. A connected transport may still contain an old sample. After STOP, restart, a fault or a device-family switch, enable explicitly; no automatic output replay is expected. "
        "Keep the exact error and save a partial run before recovery. For kit case 38, acquisition intentionally stops and its last sample becomes STALE: use its documented explicit acquisition restart. "
        "For case 9-1, a short pulse can be missed visually under scheduling load; its individual manual describes a three-second manual variation without changing the default recipe. "
        "Read each case's own expected quality and timeout before interpreting a retained value as a failure. An unexpected IOC sampling pause longer than 3 s latches STOP and stale/disconnected status: Reset or stop/start the owned simulation, then explicitly Enable outputs before another run.\n\n"
        "## Recording and export failures\n\n"
        "Keep an unsuccessful save distinct from a complete bundle. Do not edit existing run folders or replace original acquisition files with a derived CSV. Check free space, permissions and the displayed path, then save to a new folder. "
        "If a PDF or Word edition has missing glyphs, broken tables or clipped commands, retain its editable Markdown/TeX and rebuild with the configured fonts; generation alone is not visual acceptance."
        if en else "## 来源新鲜度、所有权与重启\n\n"
        "同时检查模式、连接、质量、来源时间戳与输出使能。传输连接正常仍可能保留旧样本。STOP、重启、故障或切换设备族后必须明确重新使能，不应自动重放输出。"
        "恢复前保存准确错误和部分运行。案例 38 会按设计停止采集，最后样本变为 STALE，应按专用手册明确重启采集。案例 9-1 的短脉冲可能在调度繁忙时无法直接看到，专用手册说明不改变默认步骤的三秒手动变体。"
        "把保留值判为失败前，先核对本案例规定的质量与超时。IOC 意外暂停采样超过 3 s 时，会锁存 STOP 与陈旧/失联状态：先 Reset 或停止再启动本实例模拟，再明确使能输出后重试。\n\n"
        "## 保存与导出失败\n\n"
        "保存失败不能当作完整运行包。不要修改已有结果目录，不能用派生 CSV 替代原始采集格式。核对空间、权限和显示路径，再保存到新目录。PDF 或 Word 若缺字、表格断裂或命令被裁切，保留可编辑 Markdown/TeX，使用配置好的字体重建；生成成功不代表视觉验收通过。")
    commissioning = combine([studio[12], handbook[7]])
    commissioning += "\n\n## " + ("Commissioning worksheet" if en else "实物调试记录表") + "\n\n" + table(
        ["Field" if en else "字段", "Record to complete" if en else "待填写记录"],
        [[key, "UNVERIFIED / 未核实"] for key in (
            ["Device model, revision, serial and firmware", "Exact circuit/wire-table revision and reviewer", "Supply, logic levels and measured reference", "Bus/controller ownership, addresses and conflicts", "Inactive startup and explicit-enable observation", "Request, echo and independently measured feedback", "STOP deadline and measured inactive state", "Disconnect/reconnect and restart without replay", "Calibration, uncertainty, tolerance and pass/fail", "Operator, date, evidence file and change history"]
            if en else ["设备型号、版本、序号与固件", "准确电路/线表版本与审核人", "供电、逻辑电平和实测参考", "总线/控制器所有权、地址与冲突", "禁用启动与明确使能观察", "请求、回显与独立实测反馈", "STOP 期限与实测禁用状态", "断连/重连、重启不重放", "校准、不确定度、容差与判据", "操作者、日期、证据文件与修改记录"])])
    contents = [start, installation, fundamentals, operation, reference, developer, troubleshooting, commissioning]
    titles = [
        ("Start Here: first saved experiment", "从这里开始：第一次实验与保存"),
        ("Installation and environment setup", "安装与环境搭建"),
        ("Electronics, interfaces and EPICS fundamentals", "电子学、接口与 EPICS 基础"),
        ("Controls, operation, recording and analysis", "控制、操作、记录与分析"),
        ("Device, protocol and PV reference", "设备、协议与 PV 参考"),
        ("Developer, reproduction and release guide", "开发、复现与发布指南"),
        ("Troubleshooting and recovery", "故障排查与恢复"),
        ("Physical commissioning and maintenance", "实物调试与维护"),
    ]
    identities = ["start-here", "installation", "fundamentals", "operation-recording", "reference", "developer", "troubleshooting", "commissioning"]
    extra_sources = {
        "start-here": [f"docs/content/FIRST_STEPS_{upper}.md"],
        "reference": ["epics_lab/data/cases.json", "epics_lab/lab_models.py", "epics_lab/catalogue.py"],
        "developer": [f"docs/UPDATE_{upper}.md", f"docs/REPRODUCTION_{upper}.md"],
    }
    return [(identity, titles[index], normalize(content, doc_origin), common_sources + extra_sources.get(identity, []))
            for index, (identity, content) in enumerate(zip(identities, contents))]


def document(title, identity, content, language, source_names):
    en = language == "en"
    status = ("Manual edition " + RELEASE + ". This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. "
              "Synthetic model observations and ACK values are not independent physical measurements." if en else
              f"手册版本 {RELEASE}。本手册用于模拟学习与参考。实际 IOC/客户端检查、文档页面检查与实物调试各自保留独立证据，请查阅当前交接和验证记录。合成模型观察与 ACK 不是独立实物测量。")
    result = f"# {title}\n\n{status}\n\n" + content.strip()
    heading = "Source and update record" if en else "来源与更新记录"
    result += f"\n\n## {heading}\n\n"
    result += (f"Manual ID: `{identity}`. Source hashes are recorded with this ID in [the catalogue](../CATALOGUE.json). "
               "Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.\n\n" if en else
               f"手册 ID：`{identity}`。来源哈希随本 ID 保存在[目录](../CATALOGUE.json)。修改下列已维护来源或代码元数据后重建；不能通过修改生成手册来改变设备行为。\n\n")
    result += "\n".join("- `" + path + "`" for path in source_names)
    return result.rstrip() + "\n"


def build_sources():
    if shutil.disk_usage(ROOT).free < 4 * 2**30:
        raise RuntimeError("Preserve 4 GiB project-volume reserve before generating manuals")
    SOURCE.mkdir(parents=True, exist_ok=True)
    catalogue = json.loads(read("epics_lab/data/cases.json"))
    cases = catalogue["cases"]
    principles = json.loads(read("docs/principles.json"))
    if len(cases) != 41 or len(RECIPES) != 41 or {case["case_id"] for case in cases} != set(RECIPES):
        raise ValueError("Expected the 41 canonical cases, each exactly once")
    records = {}
    texts = {}

    def add(identity, kind, titles, language, content, sources):
        names = sorted(set(["tools/manual_content.py", *sources]))
        if identity not in records:
            records[identity] = {"id": identity, "kind": kind, "title_en": titles[0], "title_zh": titles[1], "sources": []}
        record = records[identity]
        record["sources"] = sorted(set(record["sources"]) | set(names))
        target = SOURCE / f"{identity}_{language.upper()}.md"
        text = document(titles[0 if language == "en" else 1], identity, content, language, names)
        target.write_text(text, encoding="utf-8")
        record[f"source_{language}"] = target.relative_to(ROOT).as_posix()
        texts[identity, language] = text

    for language in LANGUAGES:
        upper = language.upper()
        for identity, titles, content, sources in core_content(language, catalogue):
            add(identity, "operation", titles, language, content, sources)
        for case in cases:
            case_id = case["case_id"]
            recipe = RECIPES[case_id]
            practice = normalize(body(kit_page(case_id, recipe, language)), ROOT / "site")
            reference = normalize(body(lesson_markdown(case, language, principles)), ROOT / "docs/lessons")
            content = practice + "\n\n" + reference + "\n\n" + wire_record(case, language)
            titles = (f"Kit case {case_id}: {recipe['title_en']}", f"套件案例 {case_id}：{recipe['title_zh']}")
            add(f"kit-{case_id}", "kit", titles, language, content,
                ["tools/build_more_examples.py", "tools/build_docs.py", "epics_lab/recipes.py", "epics_lab/model.py", "epics_lab/catalogue.py", "epics_lab/data/cases.json", "docs/principles.json"])
        _, laboratory_pages = lab_documents(language)
        if len(laboratory_pages) != 3:
            raise ValueError("Expected exactly three laboratory family manuals")
        for family, (page_id, _, text) in zip(FAMILIES, laboratory_pages):
            info = MODEL_INFO[family]
            titles = (info["title_en"], info["title_zh"])
            content = normalize(body(text), ROOT / "site")
            add("lab-" + family.lower(), "laboratory", titles, language, content,
                ["tools/build_more_examples.py", "epics_lab/lab_models.py", "epics_lab/lab_ui.py", "epics_lab/lab_ioc.py", "examples/lab_sim.json"])
        project_text = sections(project_sections(language))
        if len(project_text) != len(PROJECTS) or len(PROJECTS) != 3:
            raise ValueError("Expected exactly three Studio project manuals")
        studio = sections(read(f"docs/content/STUDIO_SETUP_{upper}.md"))
        for (identity, project), text in zip(PROJECTS.items(), project_text):
            start = ("## Set up and start this project\n\nOpen **Start_Lab_Studio.command** in the release folder. Select this project's sidebar card and QUICK or FULL profile. "
                     "Click **Start simulation**, wait for connected fresh SIM data, then **Enable outputs → Run experiment**. Do not change Manual controls during a guided sequence. "
                     "Use the Installation manual if the environment is missing. The program never automatically selects hardware.\n\n" if language == "en" else
                     "## 搭建并启动本项目\n\n在版本目录打开 **Start_Lab_Studio.command**，在侧栏选择本项目与 QUICK 或 FULL 档。点击 **Start simulation**，等待 SIM 已连接且来源新鲜，再点 **Enable outputs → Run experiment**。"
                     "引导步骤运行时不要修改 Manual controls。环境未安装时先读安装手册；程序不会自动选择实物。\n\n")
            content = normalize(start + text + "\n\n" + source_hold_note(language) + "\n\n" + studio[9] + "\n\n" + studio[10] + "\n\n" + studio[12], ROOT / "docs/content")
            add("project-" + identity, "project", (project["title_en"], project["title_zh"]), language, content,
                ["tools/build_studio_manuals.py", "epics_lab/projects.py", "epics_lab/lab_models.py", "epics_lab/studio.py", f"docs/content/STUDIO_SETUP_{upper}.md", "Start_Lab_Studio.command"])

    if len(records) != 55:
        raise ValueError(f"Expected 55 topic manuals, got {len(records)}")
    topic_ids = list(records)
    for language in LANGUAGES:
        en = language == "en"
        title = "Complete EPICS Laboratory Manual" if en else "EPICS 实验室完整手册"
        intro = ("This compilation contains all 55 topic manuals: eight operating references, 41 canonical kit cases, three laboratory families containing nine presets, and three complete Studio projects. "
                 "Start with the first saved experiment; use the contents to jump directly to one experiment. Missing source case 3 is an inventory gap, not a fabricated lesson.\n\n" if en else
                 "本合订本包含全部 55 个主题：八本操作参考、41 个原始套件案例、包含九个预设的三个实验室设备族，以及三个完整 Studio 项目。从第一次保存实验开始，用目录直接查找对应实验。缺少的源码案例 3 属于清单缺口，不虚构课程。\n\n")
        intro += "## " + ("Contents" if en else "目录") + "\n\n"
        for index, identity in enumerate(topic_ids, 1):
            entry = records[identity]
            intro += f"{index}. [{entry['title_en' if en else 'title_zh']}](#manual-{identity})\n"
        content = intro
        for index, identity in enumerate(topic_ids, 1):
            entry = records[identity]
            chapter_title = entry["title_en" if en else "title_zh"]
            chapter = body(texts[identity, language])
            content += f"\n\n## {index}. {chapter_title} {{#manual-{identity}}}\n\n" + headings(chapter)
        sources = sorted({path for entry in records.values() for path in entry["sources"]})
        add("all", "compilation", ("Complete EPICS Laboratory Manual", "EPICS 实验室完整手册"), language, content, sources)
    for record in records.values():
        record["sources_sha256"] = {path: digest(ROOT / path) for path in record["sources"]}
        record["source_hashes"] = {language: digest(ROOT / record[f"source_{language}"]) for language in LANGUAGES}
        record["evidence_scope"] = "Maintained simulator documentation; export/render and physical evidence recorded separately"
    result = list(records.values())
    (ROOT / "manuals/CATALOGUE.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return result


if __name__ == "__main__":
    records = build_sources()
    print(json.dumps({"records": len(records), "topic_manuals": len(records) - 1, "languages": 2, "source_editions": len(records) * 2,
                      "catalogue": "manuals/CATALOGUE.json", "utc": datetime.now(timezone.utc).isoformat()}))
