from __future__ import annotations

import argparse
import hashlib
import html
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
from datetime import datetime, timezone
import xml.etree.ElementTree as ET
import zipfile


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from epics_lab.catalogue import SIM_PVS, specs
from epics_lab.model import LIMITS
from epics_lab.lab_models import FAMILIES, MODEL_INFO, PREFIX as LAB_PREFIX, SPECS as LAB_SPECS
DOCS = ROOT / "docs"
SITE = ROOT / "site"
LOGS = DOCS / "build_logs"
NAMESPACES = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
BATCHES = {
    "B1": ["1", "6"],
    "B2": ["2", "7", "8", "10", "11", "23"],
    "B3": ["12", "13", "14", "15", "16", "17"],
    "B4": ["18", "19", "20", "21", "28", "33"],
    "B5": ["25", "27", "29", "30", "31", "32"],
    "B6": ["22", "24", "26", "34", "37", "39"],
    "B7": ["4", "5", "9-1", "9-2", "35", "36"],
    "B8": ["38", "40", "41"],
}
WORDS = {
    "en": {
        "brand": "EPICS Laboratory Learning", "home": "Start Here", "lessons": "Lessons",
        "devices": "Devices and protocols", "pv": "PV search", "connections": "Connections",
        "troubleshooting": "Troubleshooting", "developer": "Developer updates",
        "downloads": "Downloads", "evidence": "Evidence status", "language": "中文",
        "adapters": "Laboratory adapters",
        "search": "Search cases or PV suffixes", "scope": "Simulator documentation",
        "draft": "Physical wiring draft  Exact equipment not verified",
        "principle": "Principle and worked example", "goal": "Learning goal",
        "prerequisites": "Prerequisites and equipment", "provenance": "Source and inspection",
        "wiring": "Connections and resource allocation", "pvs": "PV reference",
        "steps": "Guided simulation", "faults": "Fault exercises and cleanup",
        "acceptance": "Acceptance records", "case": "Case", "all": "All lessons",
        "suffix": "Suffix", "type": "Type", "access": "Access", "unit": "Unit",
        "meaning": "Meaning and limits", "source": "Source reference", "interface": "Interface",
        "pins": "BCM GPIO observed in source", "address": "I2C addresses observed in source",
        "channels": "ADC channels observed in source", "unspecified": "Not explicitly recorded",
        "unreviewed": "Generated  Rendered page review recorded separately",
    },
    "zh": {
        "brand": "EPICS 实验室学习", "home": "从这里开始", "lessons": "全部课程",
        "devices": "设备与协议", "pv": "PV 搜索", "connections": "连接接线",
        "troubleshooting": "故障排查", "developer": "开发更新",
        "downloads": "下载", "evidence": "证据状态", "language": "English",
        "adapters": "实验室适配器",
        "search": "搜索案例或 PV 后缀", "scope": "模拟器文档",
        "draft": "实物接线草案  准确设备尚未核实",
        "principle": "原理与计算示例", "goal": "学习目标", "prerequisites": "前提与器材",
        "provenance": "来源与静态阅读", "wiring": "连接与资源分配", "pvs": "PV 参考",
        "steps": "模拟操作", "faults": "故障练习与结束清理", "acceptance": "验收记录",
        "case": "案例", "all": "全部课程", "suffix": "后缀", "type": "类型",
        "access": "访问", "unit": "单位", "meaning": "含义与限值",
        "source": "来源引用", "interface": "接口", "pins": "源码中的 BCM GPIO",
        "address": "源码明确的 I²C 地址", "channels": "源码中的 ADC 通道",
        "unspecified": "未明确记录", "unreviewed": "已生成  渲染逐页审查另行记录",
    },
}
CSS = """
:root{color-scheme:light;--ink:#172e3b;--muted:#526873;--line:#d9e3e7;--brand:#15566b;--soft:#f1f6f8;--warm:#fff7ed}
*{box-sizing:border-box}body{margin:0;color:var(--ink);background:#fff;font:16px/1.65 -apple-system,BlinkMacSystemFont,'Segoe UI','Songti SC',sans-serif}a{color:var(--brand);text-underline-offset:3px}a:hover{color:#913f1f}button,input{font:inherit}.skip{position:absolute;left:-9999px}.skip:focus{left:12px;top:12px;background:white;z-index:10;padding:8px}
header{border-bottom:1px solid var(--line);padding:18px 32px;display:flex;gap:20px;justify-content:space-between;align-items:center}header a{text-decoration:none}header strong{font-size:21px}header small{display:block;color:var(--muted);font-size:13px}.layout{display:grid;grid-template-columns:230px minmax(0,1fr);max-width:1450px;margin:auto}nav{padding:30px 22px;border-right:1px solid var(--line)}nav a{display:block;padding:7px 10px;margin:2px 0;text-decoration:none;border-radius:5px}nav a.current{background:var(--soft);font-weight:700}main{min-width:0;padding:32px 48px;max-width:1080px}h1{font-size:2.15rem;line-height:1.25;margin:0 0 22px}h2{font-size:1.45rem;margin:38px 0 14px;border-bottom:1px solid var(--line);padding-bottom:8px}h3{font-size:1.1rem;margin:27px 0 8px}p,ul,ol{margin:12px 0 20px}li{margin-bottom:7px}.lead{font-size:1.15rem;color:var(--muted)}.tag{display:inline-block;font-size:12px;font-weight:700;background:var(--soft);padding:4px 9px;border-radius:4px;margin:0 5px 8px 0}.draft{color:#794721;background:var(--warm)}.search{width:100%;padding:12px 15px;border:1px solid #8da6b2;border-radius:6px;background:white;margin:10px 0 18px}.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px}.card{padding:18px;border:1px solid var(--line);border-radius:7px}.card h2{margin:4px 0 10px;padding:0;border:0;font-size:1.15rem}.card p{font-size:14px;color:var(--muted);margin:5px 0}.card a{text-decoration:none}table{border-collapse:collapse;width:100%;font-size:14px;margin:20px 0 28px;display:block;overflow-x:auto}th,td{padding:10px 12px;text-align:left;border:1px solid var(--line);vertical-align:top}th{background:var(--soft)}tr:nth-child(even) td{background:#fbfcfd}code{font:0.88em/1.5 ui-monospace,SFMono-Regular,Menlo,monospace;overflow-wrap:anywhere;background:var(--soft);padding:2px 4px;border-radius:3px}pre{background:var(--soft);padding:18px;border-radius:6px;overflow:auto}pre code{padding:0;white-space:pre-wrap;word-break:break-word}img,svg{max-width:100%;height:auto}footer{border-top:1px solid var(--line);padding:20px 32px;font-size:13px;color:var(--muted)}.results a{display:block;padding:12px;border-bottom:1px solid var(--line)}.results small{display:block;color:var(--muted)}.status{color:var(--muted);font-size:14px}details{border:1px solid var(--line);padding:14px;margin:15px 0}summary{cursor:pointer;font-weight:600}[hidden]{display:none!important}:focus-visible{outline:3px solid #d87738;outline-offset:3px}
@media(max-width:850px){header{padding:15px 20px}.layout{display:block}nav{border-right:0;border-bottom:1px solid var(--line);padding:12px;display:flex;flex-wrap:wrap;gap:3px}nav a{font-size:14px;padding:5px 8px}main{padding:25px 20px}h1{font-size:1.75rem}footer{padding:20px}}
@media print{header,nav,footer,.search{display:none}.layout{display:block}main{padding:0;max-width:none}a{color:inherit}pre,table{break-inside:auto}h2,h3{break-after:avoid}}
"""
JAVASCRIPT = """
const searchInput=document.querySelector('[data-pv-search]');
if(searchInput){const output=document.querySelector('[data-results]');const language=document.documentElement.lang;const entries=window.EPICS_SEARCH||[];const update=()=>{const query=searchInput.value.trim().toLowerCase();output.replaceChildren();if(!query)return;const found=entries.filter(entry=>entry.search.includes(query)).slice(0,80);for(const entry of found){const link=document.createElement('a');link.href=entry.url[language];link.textContent=entry.name;const subtitle=document.createElement('small');subtitle.textContent=entry.title[language]+' · '+entry.unit;link.append(subtitle);output.append(link)}if(found.length===0)output.textContent=language==='zh'?'没有匹配的案例或 PV':'No matching case or PV';};searchInput.addEventListener('input',update);const fromURL=new URLSearchParams(location.search).get('q');if(fromURL){searchInput.value=fromURL;update()}}
const lessonFilter=document.querySelector('[data-lesson-filter]');
if(lessonFilter)lessonFilter.addEventListener('input',()=>{const query=lessonFilter.value.trim().toLowerCase();for(const card of document.querySelectorAll('[data-lesson-card]'))card.hidden=!card.dataset.search.includes(query)});
"""


def language_text(value, language):
    if isinstance(value, dict):
        return str(value.get(language, value.get("en", "")))
    return str(value or "")


def title(case, language):
    return language_text(case.get("title", case.get("titles", {})), language)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_text(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content.rstrip() + "\n", encoding="utf-8")


def table(headers, rows):
    clean = lambda cell: str(cell).replace("|", "\\|").replace("\n", " ")
    return "\n".join([
        "| " + " | ".join(map(clean, headers)) + " |",
        "| " + " | ".join("---" for _ in headers) + " |",
        *("| " + " | ".join(map(clean, row)) + " |" for row in rows),
    ])


def run_command(command, label, logs):
    result = subprocess.run(command, cwd=ROOT, capture_output=True, text=True)
    log_path = LOGS / (label + ".log")
    write_text(log_path, "$ " + " ".join(map(str, command)) + "\n\n" + result.stdout + result.stderr)
    logs.append({"label": label, "command": list(map(str, command)), "exit_code": result.returncode,
                 "log": str(log_path.relative_to(ROOT))})
    if result.returncode:
        raise RuntimeError(f"{label} failed; see {log_path.relative_to(ROOT)}")
    return result.stdout


def markdown_html(markdown, pandoc, label, logs):
    result = subprocess.run([pandoc, "--from=markdown", "--to=html5"], input=markdown,
                            cwd=ROOT, capture_output=True, text=True)
    if result.returncode:
        write_text(LOGS / (label + ".log"), result.stderr)
        raise RuntimeError(f"Markdown rendering failed: {label}")
    return result.stdout


def batch(case_id):
    return next(name for name, members in BATCHES.items() if case_id in members)


def source_name(case):
    source = case.get("source", {})
    reference = source.get("reference", source.get("canonical_path", source.get("basename", "source notebook")))
    return str(reference).replace("\\", "/").split("/")[-1]


def pv_table(case, language):
    words = WORDS[language]
    rows = []
    for source_pv in case["pvs"]:
        pv = specs(case["case_id"])[source_pv["suffix"]]
        meaning = pv.get("readback_kind", "").replace("_", " ")
        meaning += " " + limit_text(pv)
        rows.append(["`" + pv["suffix"] + "`", pv.get("type", ""), pv.get("access", ""),
                     pv.get("unit", ""), meaning.strip()])
    return table([words[name] for name in ("suffix", "type", "access", "unit", "meaning")], rows)


def limit_text(pv):
    if pv.get("access") == "ro":
        return ""
    if pv.get("type") == "string":
        return "ASCII ≤39 chars" + ("; row ≤16" if pv["suffix"].startswith("TEXT:ROW") else "")
    if pv.get("type", "").endswith("array"):
        return "32 bytes 0..255"
    limits = pv.get("proposed_limits")
    if not isinstance(limits, list):
        limits = LIMITS.get(pv["suffix"], (0, 1) if pv.get("type") == "enum" else (-1000000, 1000000))
    return str(limits[0]) + " .. " + str(limits[1])


def lesson_markdown(case, language, principles):
    words = WORDS[language]
    case_id = case["case_id"]
    observation = case.get("source_observations", {})
    simulation = case.get("simulation", {})
    settings = language_text(observation.get("settings", {}), language)
    dependencies = language_text(case.get("wiring_verification_dependencies", {}), language)
    goal = language_text(case.get("manual_case_contents", {}), language)
    name = title(case, language)
    source = case.get("source", {})
    reference = source_name(case)
    observed_rows = []
    for label, key in (("pins", "gpio_bcm_in_source"), ("address", "i2c_addresses_explicit_in_source"),
                       ("channels", "adc_channels_in_source")):
        values = observation.get(key, [])
        observed_rows.append([words[label], ", ".join(map(str, values)) or words["unspecified"]])
    test_rows = []
    for key in ("normal", "invalid", "stale", "disconnect", "limits", "stop"):
        value = language_text(simulation.get(key, {}), language)
        if value:
            test_rows.append([key, value])
    anomalies = "\n".join("- " + language_text(flag, language) for flag in case.get("source_anomaly_flags", []))
    if language == "en":
        prerequisite = ("For simulation, use this release and its compatible Python environment; no board or source notebook is required. "
                        f"The later physical equipment is an identified {name} module, a suitable controller/interface, "
                        "verified power and any required driver/level translation. Exact part numbers and ratings remain unverified.")
        workflow = ("1. Run `doctor`, validate `examples/sim.json`, then start `python -m epics_lab run --desktop`.\n"
                    f"2. Select case {case_id}. Confirm SIM mode, connection, quality and the age of the last valid sample.\n"
                    "3. Observe the baseline. Use the synthetic input or press control for input cases. For outputs, explicitly enable, "
                    "change a permitted request and compare the acknowledgement. Use the table for types and limits.\n"
                    "4. Exercise the normal scenario below. Save a run with `record` or the desktop action, reopen it with `report` "
                    "and verify configuration, quality, samples and output location.\n"
                    "5. Restore normal fault mode, request STOP for outputs, stop recording and close the owned simulator.")
        fault = ("Use `SIM:FAULT` with `freeze`, `disconnect` or `malformed`, and restore `normal` afterwards. "
                 "`freeze` retains the last successful timestamp and becomes stale after the configured threshold. "
                 "`disconnect` must be visible as disconnected quality. Reject invalid values without treating an old acknowledgement "
                 "as a fresh acceptance. `SIM:DELAY` demonstrates bounded latency. Reconnection requires explicit re-enable for outputs. "
                 "A scenario listed here is a procedure to verify, not a pre-existing pass certificate.")
        acceptance = ("Record separately: simulator input/expected value/observed value; IOC get-put-monitor result and timestamps; "
                      "desktop task/save/reopen result; EN/ZH content and each rendered format. Link the actual validation file and "
                      "mark unexecuted scenarios untested.\n\n"
                      "Physical record remains open. Record exact device and firmware, approved wire table, supply, operator/date, "
                      "reference instrument, tolerance, measured result and evidence path. " +
                      language_text(case.get("physical_acceptance", {}), language))
        physical_warning = ("These values were observed in the supplied source. They are not an approved wire table. "
                            "Verify both BCM and physical-pin numbering against the exact board. Do not connect simultaneous lessons "
                            "until shared pins, addresses, power and interface ownership have been allocated.")
        profile_note = ("Common device/output metadata and simulator controls are listed in the handbook and PV search. "
                        "The table below gives this case's catalogue channels. The hardware namespace is reserved for later verified backends.")
        hash_label = "Original source SHA256"
    else:
        prerequisite = (f"模拟只需要本版本和兼容 Python 环境，无需板卡或源笔记本。后续实物器材暂定为已识别的{name}模块、"
                        "合适控制器或接口、已核实供电，以及所需驱动或电平转换。准确元件型号与额定值尚未核实。")
        workflow = ("1. 运行 `doctor`，校验 `examples/sim.json`，再执行 `python -m epics_lab run --desktop`。\n"
                    f"2. 选择案例 {case_id}，确认 SIM 模式、连接、质量及最后有效样本的年龄。\n"
                    "3. 观察基线。输入课程使用合成输入或按键控制；输出课程先明确使能，再修改允许范围内请求并比较确认。类型与限值见表。\n"
                    "4. 按下表练习正常场景。通过 `record` 或桌面操作保存，使用 `report` 重新打开，检查配置、质量、样本与输出位置。\n"
                    "5. 恢复 normal 故障状态，输出课程请求 STOP，停止记录并关闭本实例拥有的模拟器。")
        fault = ("使用 `SIM:FAULT` 选择 `freeze`、`disconnect`、`malformed`，之后恢复 `normal`。冻结保留最后成功时间戳，"
                 "超过配置阈值后陈旧；失联必须显示失联质量。无效值应被拒绝，不能把旧确认当作新接受。`SIM:DELAY` 用于有界延迟。"
                 "输出在重连后需要明确重新使能。这里的场景是待执行程序，不是已有通过证书。")
        acceptance = ("分别记录模拟输入、预期值和观察值，IOC 读写监视与时间戳，界面任务、保存和重开，双语内容和每种格式渲染。"
                      "链接实际验证文件，未执行项目标为未测试。\n\n"
                      "实物记录仍未完成。填写准确设备和固件、已批准线表、供电、操作者和日期、参考仪器、容差、实测结果与证据路径。" +
                      language_text(case.get("physical_acceptance", {}), language))
        physical_warning = ("这些值来自提供的源码，不是批准线表。必须按准确板卡核对 BCM 与物理针脚编号。"
                            "在分配共享管脚、地址、功率和接口所有权之前，不能同时连接多个课程。")
        profile_note = ("公共设备、输出元数据和模拟控制见手册与 PV 搜索。下表为本案例目录中的通道。硬件命名空间为后续已核实后端预留。")
        hash_label = "原始来源 SHA256"
    return f"""# {words['case']} {case_id} {name}

{batch(case_id)} · {case.get('device_transport', observation.get('interface', ''))}

## {words['goal']}

{goal}

## {words['principle']}

{principles[case_id][language]}

## {words['prerequisites']}

{prerequisite}

## {words['provenance']}

{words['source']}: `{reference}`. {hash_label}:

`{source.get('sha256', 'unrecorded')}`

{settings}

{anomalies}

## {words['wiring']}

{words['draft']}. {physical_warning}

{table([words['interface'], words['source']], observed_rows)}

{dependencies}

## {words['pvs']} {{#pv-reference}}

SIM: `TRAIN:SIM:KIT:{case_id}:`  HW: `TRAIN:HW:KIT:{case_id}:`

{profile_note}

{pv_table(case, language)}

## {words['steps']}

{workflow}

## {words['faults']}

{fault}

{table(['Scenario' if language == 'en' else '场景', 'Procedure' if language == 'en' else '步骤'], test_rows)}

## {words['acceptance']}

{acceptance}
"""


def page(page_id, language, heading, body):
    words = WORDS[language]
    other = "zh" if language == "en" else "en"
    labels = dict(words, **{"first-steps": "First experiment" if language == "en" else "第一个实验", "manuals": "All manuals" if language == "en" else "全部手册", "studio-setup": "Studio setup" if language == "en" else "工作台搭建", "more-examples": "More experiments" if language == "en" else "更多实验", "handbook": "Reference handbook" if language == "en" else "参考手册"})
    keys = ("home", "manuals", "studio-setup", "more-examples", "handbook") if page_id in {"home", "first-steps", "more-examples", "studio-setup"} else ("home", "manuals", "studio-setup", "more-examples", "lessons", "devices", "pv", "connections", "adapters", "troubleshooting", "developer", "downloads", "evidence")
    navigation = "".join(
        f'<a class="{"current" if page_id == key else ""}" href="{key}_{language}.html">{html.escape(labels[key])}</a>'
        for key in keys)
    return f"""<!doctype html>
<html lang="{language}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(heading)} | {words['brand']}</title><link rel="stylesheet" href="assets/site.css">
<script defer src="assets/search-data.js"></script><script defer src="assets/site.js"></script></head>
<body><a class="skip" href="#main">{'Skip to content' if language == 'en' else '跳至正文'}</a>
<header><a href="home_{language}.html"><strong>{words['brand']}</strong><small>2026-10-25.1 · {words['scope']}</small></a>
<a id="language-switch" href="{page_id}_{other}.html" lang="{other}">{words['language']}</a></header>
<div class="layout"><nav aria-label="{'Main navigation' if language == 'en' else '主导航'}">{navigation}</nav>
<main id="main">{body}</main></div><footer>2026-10-25.1 · {'Source inspection, software evidence and physical acceptance are independent.' if language == 'en' else '来源阅读、软件证据与实物验收分别记录。'}</footer></body></html>"""


def format_common(catalogue, language):
    words = WORDS[language]
    sections = []
    profiles = dict(catalogue.get("common_pv_profiles", {}))
    profiles["SIMULATOR_CONTROLS"] = SIM_PVS
    for profile, values in profiles.items():
        pvs = values.get("pvs", []) if isinstance(values, dict) else values
        if not isinstance(pvs, list):
            continue
        rows = []
        for pv in pvs:
            if not isinstance(pv, dict):
                continue
            rows.append(["`" + str(pv.get("suffix", "")) + "`", pv.get("type", ""),
                         pv.get("access", ""), pv.get("unit", ""), (pv.get("readback_kind", "").replace("_", " ") + " " + limit_text(pv)).strip()])
        if rows:
            sections.append("## " + profile.replace("_", " ") + "\n\n" + table(
                [words[key] for key in ("suffix", "type", "access", "unit", "meaning")], rows))
    return "\n\n".join(sections)


def style_docx(path):
    namespace = NAMESPACES["w"]
    qualified = lambda name: "{" + namespace + "}" + name
    ET.register_namespace("w", namespace)
    with zipfile.ZipFile(path) as archive:
        members = {info.filename: archive.read(info.filename) for info in archive.infolist()}
    styles = ET.fromstring(members["word/styles.xml"])
    for style in styles.findall("w:style", NAMESPACES):
        run = style.find("w:rPr", NAMESPACES)
        if run is None:
            run = ET.SubElement(style, qualified("rPr"))
        fonts = run.find("w:rFonts", NAMESPACES)
        if fonts is None:
            fonts = ET.SubElement(run, qualified("rFonts"))
        fonts.set(qualified("ascii"), "Arial")
        fonts.set(qualified("hAnsi"), "Arial")
        fonts.set(qualified("eastAsia"), "Songti SC")
        color = run.find("w:color", NAMESPACES)
        if color is None:
            color = ET.SubElement(run, qualified("color"))
        color.attrib.clear()
        color.set(qualified("val"), "000000")
        for border in style.findall(".//w:pBdr", NAMESPACES):
            parent = next((element for element in style.iter() if border in list(element)), None)
            if parent is not None:
                parent.remove(border)
    members["word/styles.xml"] = ET.tostring(styles, encoding="utf-8", xml_declaration=True)
    document = ET.fromstring(members["word/document.xml"])
    first_paragraph = document.find("w:body/w:p", NAMESPACES)
    if first_paragraph is not None:
        properties = first_paragraph.find("w:pPr", NAMESPACES)
        if properties is None:
            properties = ET.SubElement(first_paragraph, qualified("pPr"))
        paragraph_style = properties.find("w:pStyle", NAMESPACES)
        if paragraph_style is None:
            paragraph_style = ET.SubElement(properties, qualified("pStyle"))
        paragraph_style.set(qualified("val"), "Title")
    for section in document.findall(".//w:sectPr", NAMESPACES):
        size = section.find("w:pgSz", NAMESPACES)
        if size is None:
            size = ET.SubElement(section, qualified("pgSz"))
        size.set(qualified("w"), "12240")
        size.set(qualified("h"), "15840")
    for grid in document.findall(".//w:tbl", NAMESPACES):
        properties = grid.find("w:tblPr", NAMESPACES)
        if properties is None:
            properties = ET.SubElement(grid, qualified("tblPr"))
        column_grid = grid.find("w:tblGrid", NAMESPACES)
        column_count = len(column_grid) if column_grid is not None else 0
        widths = [2620, 1217, 936, 842, 3745] if column_count == 5 else None
        if widths:
            layout = ET.SubElement(properties, qualified("tblLayout"))
            layout.set(qualified("type"), "fixed")
            for column, width in zip(column_grid, widths):
                column.set(qualified("w"), str(width))
        borders = properties.find("w:tblBorders", NAMESPACES)
        if borders is None:
            borders = ET.SubElement(properties, qualified("tblBorders"))
        for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
            border = ET.SubElement(borders, qualified(edge))
            for key, value in (("val", "single"), ("sz", "4"), ("color", "D9D9D9")):
                border.set(qualified(key), value)
        for row_index, row in enumerate(grid.findall("w:tr", NAMESPACES)):
            row_properties = row.find("w:trPr", NAMESPACES)
            if row_properties is None:
                row_properties = ET.SubElement(row, qualified("trPr"))
            ET.SubElement(row_properties, qualified("cantSplit"))
            if row_index == 0:
                row_properties = row.find("w:trPr", NAMESPACES)
                if row_properties is None:
                    row_properties = ET.SubElement(row, qualified("trPr"))
                ET.SubElement(row_properties, qualified("tblHeader"))
            for column_index, cell in enumerate(row.findall("w:tc", NAMESPACES)):
                properties = cell.find("w:tcPr", NAMESPACES)
                if properties is None:
                    properties = ET.SubElement(cell, qualified("tcPr"))
                if widths and column_index < len(widths):
                    cell_width = properties.find("w:tcW", NAMESPACES)
                    if cell_width is None:
                        cell_width = ET.SubElement(properties, qualified("tcW"))
                    cell_width.set(qualified("w"), str(widths[column_index]))
                    cell_width.set(qualified("type"), "dxa")
                shade = ET.SubElement(properties, qualified("shd"))
                shade.set(qualified("fill"), "E8F0F3" if row_index == 0 else ("F6F8FA" if row_index % 2 == 0 else "FFFFFF"))
                margin = ET.SubElement(properties, qualified("tcMar"))
                for side in ("top", "bottom", "left", "right"):
                    side_element = ET.SubElement(margin, qualified(side))
                    side_element.set(qualified("w"), "85")
                    side_element.set(qualified("type"), "dxa")
                align = ET.SubElement(properties, qualified("vAlign"))
                align.set(qualified("val"), "center")
    members["word/document.xml"] = ET.tostring(document, encoding="utf-8", xml_declaration=True)
    replacement = path.with_suffix(".tmp.docx")
    with zipfile.ZipFile(replacement, "w", zipfile.ZIP_DEFLATED) as archive:
        for name, data in members.items():
            archive.writestr(name, data)
    replacement.replace(path)


def build_exports(formats, language, markdown_path, pandoc, logs):
    exports = DOCS / "exports"
    exports.mkdir(parents=True, exist_ok=True)
    base = exports / ("HANDBOOK_" + language.upper())
    common = [pandoc, str(markdown_path), "--from=markdown", "--standalone", "--toc", "--toc-depth=2",
              "--metadata=lang:" + ("zh-CN" if language == "zh" else "en-US")]
    if "docx" in formats:
        output = base.with_suffix(".docx")
        run_command([argument for argument in common if argument not in ("--toc", "--toc-depth=2")] + ["--to=docx", "-o", str(output)], language + "_docx", logs)
        style_docx(output)
    if "tex" in formats or "pdf" in formats:
        output = base.with_suffix(".tex")
        command = common + ["--to=latex", "--pdf-engine=xelatex", "-V", "documentclass=article",
                            "-V", "fontsize=11pt", "-V", "papersize=letter", "-V", "geometry:margin=0.85in",
                            "-V", "mainfont=Arial", "-V", "monofont=Courier New", "-V", "CJKmainfont=Songti SC",
                            "-V", "colorlinks=false", "-o", str(output)]
        run_command(command, language + "_tex", logs)
        latex = output.read_text()
        latex = latex.replace(r"\\" + "\n" + r"\end{longtable}", r"\\*" + "\n" + r"\end{longtable}")
        latex = latex.replace("℃", "degC").replace("⁻¹", r"\textsuperscript{-1}")
        label_counts = {}
        def unique_label(match):
            label = match.group(1)
            label_counts[label] = label_counts.get(label, 0) + 1
            return r"\label{" + label + ("-" + str(label_counts[label]) if label_counts[label] > 1 else "") + "}"
        latex = re.sub(r"\\label\{([^{}]+)\}", unique_label, latex)
        def reserve_pv_table(match):
            block = match.group(0)
            body = block.split(r"\endlastfoot", 1)[-1]
            row_count = len(re.findall(r"\\\\\*?\s*\n", body))
            if row_count <= 8:
                return r"\Needspace{" + str(2 * row_count + 6) + r"\baselineskip}" + "\n" + block
            return block
        latex = re.sub(r"\\begin\{longtable\}\[\]\{@\{\}lllll@\{\}\}.*?\\end\{longtable\}", reserve_pv_table, latex, flags=re.S)
        wrapping = r"""\usepackage{fvextra}
\usepackage{seqsplit}
\usepackage{needspace}
\fvset{breaklines=true,breakanywhere=true,fontsize=\small}
\RecustomVerbatimEnvironment{Highlighting}{Verbatim}{commandchars=\\\{\},breaklines=true,breakanywhere=true,fontsize=\small}
"""
        latex = latex.replace(r"\begin{document}", wrapping + "\n" + r"\begin{document}")
        protected = False
        lines = []
        for line in latex.splitlines():
            if r"\begin{Highlighting}" in line or r"\begin{verbatim}" in line:
                protected = True
            if not protected:
                line = re.sub(r"(?<![a-f0-9])[a-f0-9]{64}(?![a-f0-9])", lambda match: r"\seqsplit{" + match.group(0) + "}", line)
                line = re.sub(r"\\texttt\{([^{}]{13,})\}", lambda match: r"\texttt{\seqsplit{" + match.group(1) + "}}", line)
            lines.append(line)
            if r"\end{Highlighting}" in line or r"\end{verbatim}" in line:
                protected = False
        output.write_text("\n".join(lines) + "\n")
    if "pdf" in formats:
        xelatex = shutil.which("xelatex") or "/Library/TeX/texbin/xelatex"
        if not Path(xelatex).is_file():
            raise RuntimeError("XeLaTeX is required for PDF; Markdown, HTML and TeX sources are preserved")
        for iteration in range(1, 4):
            run_command([xelatex, "-interaction=nonstopmode", "-halt-on-error", "-no-shell-escape",
                         "-output-directory=" + str(exports), str(base.with_suffix(".tex"))],
                        language + "_pdf_" + str(iteration), logs)


def portable_adapter_text(language):
    path = DOCS / ("ADAPTERS_" + language.upper() + ".md")
    if not path.exists():
        return ""
    content = path.read_text(encoding="utf-8")
    content = content.replace("`" + str(ROOT) + "`", "the release directory" if language == "en" else "本版本目录")
    return re.sub(r"`/(?:Users|Volumes)/[^`\n]+`", lambda match: "`" + match.group(0).strip("`").split("/")[-1] + "`", content)


def build_site(catalogue, lessons, cores, pandoc, logs, export_scope):
    cases = catalogue["cases"]
    write_text(SITE / "assets/site.css", CSS)
    write_text(SITE / "assets/site.js", JAVASCRIPT)
    shutil.copyfile(DOCS / "diagrams/connection_concept.svg", SITE / "assets/connection_concept.svg")
    search = []
    for case in cases:
        case_id = case["case_id"]
        for pv in specs(case_id).values():
            name = f"TRAIN:SIM:KIT:{case_id}:" + pv["suffix"]
            search.append({"name": name, "title": {language: title(case, language) for language in WORDS},
                           "unit": pv.get("unit", ""), "search": (name + " " + title(case, "en") + " " + title(case, "zh")).lower(),
                           "url": {language: f"lesson-{case_id}_{language}.html#pv-reference" for language in WORDS}})
    for profile, values in catalogue.get("common_pv_profiles", {}).items():
        pvs = values.get("pvs", []) if isinstance(values, dict) else values
        for pv in pvs if isinstance(pvs, list) else []:
            if isinstance(pv, dict) and "suffix" in pv:
                search.append({"name": "TRAIN:SIM:KIT:<case>:" + pv["suffix"], "title": {"en": profile, "zh": profile},
                               "unit": pv.get("unit", ""), "search": (pv["suffix"] + " " + profile).lower(),
                               "url": {language: f"pv_{language}.html#common" for language in WORDS}})
    for family in FAMILIES:
        for suffix, spec in LAB_SPECS[family].items():
            name = LAB_PREFIX + family + ":" + suffix
            titles = {language: MODEL_INFO[family]["title_" + language] for language in WORDS}
            search.append({"name": name, "title": titles, "unit": spec.get("unit", ""),
                           "search": (name + " " + " ".join(titles.values())).lower(),
                           "url": {language: f"pv_{language}.html#lab-{family.lower()}" for language in WORDS}})
    write_text(SITE / "assets/search-data.js", "window.EPICS_SEARCH=" + json.dumps(search, ensure_ascii=False) + ";")
    write_text(SITE / "index.html", '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>EPICS Laboratory Learning</title><link rel="stylesheet" href="assets/site.css"></head><body><main><h1>EPICS Laboratory Learning</h1><p class="lead">Offline simulator lessons and laboratory references</p><p><a href="home_en.html">Start Here in English</a></p><p><a href="home_zh.html" lang="zh">中文 从这里开始</a></p><p>Release 2026-10-23.1 · 41 cases · SIM</p></main></body></html>')
    for language in WORDS:
        words = WORDS[language]
        for case in cases:
            case_id = case["case_id"]
            body = markdown_html(lessons[(case_id, language)], pandoc, f"lesson_{case_id}_{language}", logs)
            write_text(SITE / f"lesson-{case_id}_{language}.html", page(f"lesson-{case_id}", language, title(case, language), body))
        cards = []
        for case in cases:
            case_id = case["case_id"]
            query = (case_id + " " + title(case, "en") + " " + title(case, "zh") + " " + case.get("device_transport", "")).lower()
            cards.append(f'<article class="card" data-lesson-card data-search="{html.escape(query, quote=True)}"><span class="tag">{batch(case_id)}</span><h2><a href="lesson-{case_id}_{language}.html">{words["case"]} {case_id} {html.escape(title(case, language))}</a></h2><p>{html.escape(case.get("device_transport", ""))}</p><p>{words["draft"]}</p></article>')
        catalog_body = f'<h1>{words["lessons"]}</h1><p>{"41 source cases including 9-1 and 9-2. Case 3 remains an inventory gap. L001 uses cases 1 and 6." if language == "en" else "共 41 个源案例，包含 9-1 和 9-2；案例 3 保持清点缺口。L001 使用案例 1 和 6。"}</p><label for="lesson-filter">{words["search"]}</label><input id="lesson-filter" class="search" data-lesson-filter type="search"><div class="cards">{"".join(cards)}</div>'
        write_text(SITE / f"lessons_{language}.html", page("lessons", language, words["lessons"], catalog_body))
        handbook_html = markdown_html(cores[language], pandoc, "handbook_" + language, logs)
        home_text = ("Begin with L001, observe a virtual input and output, then save and reopen a run. Use the handbook for installation and the lesson pages for individual signals." if language == "en" else "从 L001 开始，观察虚拟输入与输出，再保存和重开运行。安装见手册，各信号详解见课程页面。")
        body = f'<h1>{words["home"]}</h1><p class="lead">{home_text}</p><span class="tag">SIM</span><span class="tag">41 {words["lessons"]}</span><p><a href="lesson-1_{language}.html">L001 · {title(cases[0], language)}</a> · <a href="lesson-6_{language}.html">{words["case"]} 6</a></p>' + handbook_html
        write_text(SITE / f"home_{language}.html", page("home", language, words["home"], body))
        device_rows = [[case["case_id"], f'[{title(case, language)}](lesson-{case["case_id"]}_{language}.html)', case.get("device_transport", "")] for case in cases]
        body = markdown_html("# " + words["devices"] + "\n\n" + table([words["case"], words["lessons"], words["interface"]], device_rows), pandoc, "devices_" + language, logs)
        write_text(SITE / f"devices_{language}.html", page("devices", language, words["devices"], body))
        adapter_text = portable_adapter_text(language)
        write_text(SITE / f"adapters_{language}.html", page("adapters", language, words["adapters"], markdown_html(adapter_text, pandoc, "adapters_" + language, logs)))
        common = format_common(catalogue, language)
        body = f'<h1>{words["pv"]}</h1><p>{"Search by full PV, suffix, source case or lesson title. Results link to the lesson contract." if language == "en" else "按完整 PV、后缀、案例号或课程名称搜索，结果链接到课程接口。"}</p><label for="pv-search">{words["search"]}</label><input id="pv-search" class="search" type="search" data-pv-search><div class="results" data-results aria-live="polite"></div><section id="common">' + markdown_html(common, pandoc, "common_" + language, logs) + "</section>"
        for family in FAMILIES:
            lab_title = MODEL_INFO[family]["title_" + language]
            contract = table(["PV", "Access" if language == "en" else "读写", "Display unit" if language == "en" else "显示单位", "CA wire unit" if language == "en" else "CA 线路单位", "Limits" if language == "en" else "范围"],
                             [["`" + LAB_PREFIX + family + ":" + suffix + "`", spec["access"], spec.get("unit", ""), spec.get("ca_unit", spec.get("unit", "")), " … ".join(map(str, spec.get("limits", [])))] for suffix, spec in LAB_SPECS[family].items()])
            unit_note = "CA units have an 8-byte field. KI uses %/C/s; C denotes a degC temperature difference, with scale factor 1 to the displayed %/(degC*s)." if language == "en" else "CA 单位字段最多 8 字节。KI 使用 %/C/s，其中 C 指 degC 温差，换算到显示单位 %/(degC*s) 的比例为 1。"
            body += f'<section id="lab-{family.lower()}"><h2>{html.escape(lab_title)} · SIM</h2><p><a href="lab-practice_{family.lower()}_{language}.html">{"Worked controls and model assumptions" if language == "en" else "控制示例与模型假设"}</a></p>' + markdown_html(contract, pandoc, "lab_contract_" + family + "_" + language, logs) + (f'<p>{unit_note}</p>' if family == "THERMAL" else "") + "</section>"
        write_text(SITE / f"pv_{language}.html", page("pv", language, words["pv"], body))
        connections = ("# Connections\n\nThe diagram shows the software path and the questions for a later physical profile. It is not an approved physical schematic. Every lesson preserves its source observations and specific verification questions. Confirm exact model, supply, pin numbering, signal direction, driver and bus allocation before physical wiring.\n\n![Editable connection concept](assets/connection_concept.svg)\n\n[Download editable SVG](../docs/diagrams/connection_concept.svg)" if language == "en" else "# 连接接线\n\n图中表示软件路径与后续实物配置需回答的问题，不是批准的实物原理图。每课保留源码观察及专用核实问题。实物接线前应确定准确型号、供电、针脚编号、信号方向、驱动和总线分配。\n\n![可编辑连接概念图](assets/connection_concept.svg)\n\n[下载可编辑 SVG](../docs/diagrams/connection_concept.svg)")
        write_text(SITE / f"connections_{language}.html", page("connections", language, words["connections"], markdown_html(connections, pandoc, "connections_" + language, logs)))
        troubleshooting = ("# Troubleshooting\n\n## No PV is found\n\nRun doctor and validate-config. Confirm the simulator process, loopback discovery and ports 6064/6065. Close duplicate training instances. Read a known PV before assuming communication works.\n\n## Stale or disconnected data\n\nCheck SIM:FAULT, QUALITY, CONNECTED, AGE and TIMESTAMP. Restore normal fault mode. Re-enable outputs explicitly after reconnect; reopening data must not replay a command.\n\n## Cannot save\n\nChoose a new writable output directory and check storage. Preserve the failure. Open a completed bundle with report and check its evidence class.\n\n## Dependency mismatch\n\nUse the same Python 3.12 environment for install, doctor, IOC and desktop. Keep older PyQt applications in their own environments." if language == "en" else "# 故障排查\n\n## 找不到 PV\n\n运行 doctor 和 validate-config，确认模拟进程、回环发现地址和 6064/6065 端口，关闭重复教学实例。先读取已知 PV，再判断通信成功。\n\n## 数据陈旧或失联\n\n检查 SIM:FAULT、QUALITY、CONNECTED、AGE、TIMESTAMP，恢复 normal。重连后明确重新使能输出；重新打开记录不能回放命令。\n\n## 无法保存\n\n选择新的可写目录并检查空间，保留失败信息。用 report 打开完整运行包，确认其证据类别。\n\n## 依赖不匹配\n\n安装、doctor、IOC 与桌面都使用同一个 Python 3.12 环境，旧 PyQt 应用保留独立环境。")
        write_text(SITE / f"troubleshooting_{language}.html", page("troubleshooting", language, words["troubleshooting"], markdown_html(troubleshooting, pandoc, "troubleshooting_" + language, logs)))
        developer = ("# Developer updates\n\nEdit the portable catalogue and shared principles before regenerating lesson tables. Preserve original source hashes and record every behavior change with a regression scenario.\n\n```sh\npython tools/build_docs.py\npython tools/build_docs.py --formats md,html,tex,docx,pdf\n```\n\nThe second command generates complete handbooks including every lesson. Use --export-scope b1 only for a clearly labelled B1-only export. Check BUILD_MANIFEST.json and the build logs. Render PDF and DOCX and inspect every page before visual acceptance. The current validation record, not this generated page, establishes which runtime workflows passed.\n\nKeep existing scientific applications and environments; connect bounded adapters or bundles rather than replacing them." if language == "en" else "# 开发更新\n\n先修改可移植目录和共享原理，再重新生成课程表格。保留原始来源哈希，每次行为变更记录回归场景。\n\n```sh\npython tools/build_docs.py\npython tools/build_docs.py --formats md,html,tex,docx,pdf\n```\n\n第二条命令生成包含全部课程的完整手册。只有明确标注 B1 范围时才用 --export-scope b1。检查 BUILD_MANIFEST.json 和构建日志，渲染 PDF 与 DOCX 并逐页审查后再视觉验收。运行流程是否通过，以当前验证记录为准，不能由本生成页面证明。\n\n保留现有科学应用与环境，通过有界适配器或运行包连接。")
        developer += f'\n\n[{"Current named-control code update" if language == "en" else "当前命名控制代码更新"}](code-update_{language}.html)\n'
        write_text(SITE / f"developer_{language}.html", page("developer", language, words["developer"], markdown_html(developer, pandoc, "developer_" + language, logs)))
        update_source = (DOCS / f"UPDATE_{language.upper()}.md").read_text()
        write_text(SITE / f"code-update_{language}.html", page("code-update", language, "2026-10-25.1 · " + words["developer"], markdown_html(update_source, pandoc, "code_update_" + language, logs)))
        links = [f'- [Markdown](../docs/generated/HANDBOOK_{language.upper()}.md)']
        for extension in ("tex", "pdf", "docx"):
            file = DOCS / "exports" / ("HANDBOOK_" + language.upper() + "." + extension)
            if file.exists():
                links.append(f'- [{extension.upper()}](../docs/exports/{file.name})')
        downloads = "# " + words["downloads"] + "\n\n" + ("Handbook export scope: " if language == "en" else "手册导出范围：") + export_scope + "\n\n" + "\n".join(links) + "\n\n" + words["unreviewed"] + ".\n\n- [Build manifest](../docs/BUILD_MANIFEST.json)\n- [Editable SVG](../docs/diagrams/connection_concept.svg)"
        write_text(SITE / f"downloads_{language}.html", page("downloads", language, words["downloads"], markdown_html(downloads, pandoc, "downloads_" + language, logs)))
        evidence = ("# Evidence status\n\nThis documentation is generated from the portable source catalogue. Static source inspection, implementation, model tests, local IOC/client integration, desktop workflows, export generation, rendered-page review and operator-observed hardware acceptance remain separate records.\n\n- Source inventory: 41 distinct source cases, 52 notebooks and 11 duplicate copies. Missing case 3 is retained as an inventory gap.\n- Scenario text is a procedure, not a pass claim. Read release validation records for actual executed software tests.\n- Fresh-user timings have not been established by generating this site.\n- Exact physical models, wiring, measurements and hardware acceptance are unverified.\n- Each export is generated only when its file exists; page-review evidence is recorded separately.\n\nThe original sources are not bundled into this site. Source references are basenames and hashes; no private endpoints are required." if language == "en" else "# 证据状态\n\n文档由可移植来源目录生成。来源静态阅读、实现、模型测试、本机 IOC 与客户端、桌面流程、格式生成、逐页渲染审查和操作者实物验收分别记录。\n\n- 来源清点：41 个独立案例、52 个笔记本、11 个重复副本。案例 3 保持清点缺口。\n- 场景文字是操作程序，不能当作通过声明；实际执行的软件测试见版本验证记录。\n- 生成网站不能证明新用户完成时间。\n- 准确实物型号、接线、测量与验收尚未核实。\n- 只有文件存在时才列出格式下载，逐页审查证据另外记录。\n\n网站不打包原始资料，只保留来源文件名和哈希，不需要私有端点。")
        status_path = ROOT / "evidence/RELEASE_STATUS.json"
        evidence += f'\n\n[{"Current expansion status and exact test receipts" if language == "en" else "当前扩展状态与准确测试收据"}](../evidence/EXPANSION_STATUS.json)\n'
        if status_path.exists():
            release_status = json.loads(status_path.read_text())
            evidence += "\n\n## " + ("Executed release scope" if language == "en" else "已执行的发布范围") + "\n\n"
            evidence += (f"{release_status['source_cases']} baseline synthetic lessons, {release_status['runtime_pvs']} local PVs and {release_status['tests']['count']} regression tests. "
                         "Case rows below cover shared IOC normal/fault checks and native panel display; exhaustive device-specific and fresh-user acceptance remain open.\n\n" if language == "en" else
                         f"{release_status['source_cases']} 节基础合成课程、{release_status['runtime_pvs']} 个本机 PV 和 {release_status['tests']['count']} 项回归测试。下表对应公共 IOC 正常及故障检查、原生面板显示；逐设备穷尽测试和新用户验收仍未完成。\n\n")
            evidence += table(["Case" if language == "en" else "案例", "Batch" if language == "en" else "批次", "IOC", "Desktop" if language == "en" else "界面", "Hardware" if language == "en" else "实物"],
                              [[row["case_id"], row["batch"], "pass" if row["ioc_client"].get("normal") == "pass" else "untested", "pass" if row["desktop"] == "native_panel_sample_displayed" else "untested", "unverified"] for row in release_status["cases"]])
            evidence += "\n\n- [Release status](../evidence/RELEASE_STATUS.json)\n- [Source device PV test manual matrix](../evidence/SOURCE_DEVICE_PV_TEST_MANUAL.csv)\n"
        write_text(SITE / f"evidence_{language}.html", page("evidence", language, words["evidence"], markdown_html(evidence, pandoc, "evidence_" + language, logs)))
    from build_beginner import build
    build(ROOT, page, markdown_html, pandoc, logs)
    from build_more_examples import build as build_examples
    build_examples(ROOT, page, markdown_html, pandoc, logs)
    if (ROOT / "manuals/CATALOGUE.json").exists():
        from build_manual_index import main as build_manual_index
        build_manual_index(require_exports=os.environ.get('EPICS_DOCS_PENDING_EXPORTS') != '1')


def main():
    parser = argparse.ArgumentParser(description="Build portable bilingual lessons and offline documentation")
    parser.add_argument("--formats", default="md,html")
    parser.add_argument("--export-languages", default="en,zh")
    parser.add_argument("--export-scope", choices=("all", "b1"), default="all")
    args = parser.parse_args()
    export_languages = set(args.export_languages.split(","))
    if not export_languages or export_languages - set(WORDS):
        raise ValueError("export-languages must select en, zh or both")
    formats = set(args.formats.split(","))
    if not formats <= {"md", "html", "tex", "docx", "pdf"}:
        parser.error("formats must be comma-separated md,html,tex,docx,pdf")
    free = shutil.disk_usage(ROOT).free
    if free < 4 * 1024 * 1024 * 1024:
        raise RuntimeError("At least 4 GiB project-volume free space is required before documentation generation")
    catalogue_path = ROOT / "epics_lab/data/cases.json"
    catalogue = json.loads(catalogue_path.read_text(encoding="utf-8"))
    principles_path = DOCS / "principles.json"
    principles = json.loads(principles_path.read_text(encoding="utf-8"))
    cases = catalogue["cases"]
    case_ids = [str(case["case_id"]) for case in cases]
    assigned = [case_id for members in BATCHES.values() for case_id in members]
    if len(case_ids) != 41 or len(set(assigned)) != 41 or set(case_ids) != set(assigned):
        raise RuntimeError("Expected all 41 canonical cases assigned exactly once to B1–B8")
    if set(principles) != set(case_ids):
        raise RuntimeError("Bilingual principles must cover every canonical case")
    pandoc = shutil.which("pandoc")
    if formats - {"md"} and not pandoc:
        raise RuntimeError("Pandoc is required for HTML, TeX, DOCX or PDF exports")
    logs = []
    lessons = {}
    cores = {}
    for language in WORDS:
        cores[language] = (DOCS / "content" / ("HANDBOOK_" + language.upper() + ".md")).read_text(encoding="utf-8")
        for case in cases:
            case_id = case["case_id"]
            markdown = lesson_markdown(case, language, principles)
            lessons[(case_id, language)] = markdown
            write_text(DOCS / "lessons" / f"CASE_{case_id}_{language.upper()}.md", markdown)
        included = cases if args.export_scope == "all" else [case for case in cases if case["case_id"] in {"1", "6"}]
        heading = "Course lessons" if language == "en" else "课程详解"
        common = format_common(catalogue, language)
        full = cores[language] + "\n\n" + portable_adapter_text(language) + "\n\n# " + heading + "\n\n" + (
            "Export scope: " if language == "en" else "导出范围：") + args.export_scope + "\n\n" + common
        for case in included:
            full += "\n\n" + lessons[(case["case_id"], language)]
        target = DOCS / "generated" / ("HANDBOOK_" + language.upper() + ".md")
        write_text(target, full)
        if formats & {"tex", "docx", "pdf"} and language in export_languages:
            build_exports(formats, language, target, pandoc, logs)
    if "html" in formats:
        build_site(catalogue, lessons, cores, pandoc, logs, args.export_scope)
    inputs = [catalogue_path, ROOT / "epics_lab/catalogue.py", ROOT / "epics_lab/model.py", ROOT / "epics_lab/recipes.py", ROOT / "epics_lab/workbench.py", ROOT / "epics_lab/lab_models.py", ROOT / "epics_lab/lab_ui.py", principles_path, Path(__file__), ROOT / "tools/build_beginner.py", ROOT / "tools/build_more_examples.py", *sorted((DOCS / "content").glob("*.md")), *sorted(DOCS.glob("ADAPTERS_*.md")), *sorted(DOCS.glob("UPDATE_*.md"))]
    inputs += [ROOT / "epics_lab/projects.py", ROOT / "epics_lab/studio.py", ROOT / "tools/build_studio_manuals.py"]
    inputs += [ROOT / "tools" / name for name in ("manual_content.py", "build_manual_library.py", "build_manual_index.py")]
    inputs += [ROOT / "manuals/CATALOGUE.json", *sorted((ROOT / "manuals/source").glob("*.md"))]
    inputs = [path for path in inputs if not path.name.startswith("._")]
    outputs = [*sorted((DOCS / "generated").glob("*.md")), *sorted((DOCS / "lessons").glob("*.md"))]
    outputs = [path for path in outputs if not path.name.startswith("._")]
    if "html" in formats:
        outputs += [path for path in SITE.rglob("*") if path.is_file() and not path.name.startswith("._")]
    if (DOCS / "exports").exists():
        outputs += [path for path in (DOCS / "exports").iterdir() if path.suffix in {".tex", ".pdf", ".docx"} and not path.name.startswith("._")]
    outputs += [path for path in (ROOT / "manuals/exports").iterdir() if path.suffix in {".md", ".html", ".tex", ".pdf", ".docx"} and not path.name.startswith("._")]
    manifest = {
        "schema_version": "1.0", "release": "2026-10-25.1", "generated_utc": datetime.now(timezone.utc).isoformat(),
        "case_count": 41, "languages": ["en", "zh"], "formats_requested": sorted(formats),
        "export_scope": args.export_scope, "export_languages": sorted(export_languages), "free_bytes_before_build": free,
        "inputs": [{"path": str(path.relative_to(ROOT)), "sha256": digest(path)} for path in inputs],
        "outputs": [{"path": str(path.relative_to(ROOT)), "bytes": path.stat().st_size, "sha256": digest(path)} for path in outputs],
        "export_commands": logs, "rendered_page_review": "not established by generator; see separate visual QA record",
        "hardware_acceptance": "unverified", "fresh_user_acceptance": "unmeasured",
        "increment_scope": "2026-10-25.1 named kit examples and laboratory model controls, EN/ZH Markdown/HTML plus separate new Studio setup manuals; inherited .1 handbook TeX/PDF/DOCX bytes retained as reference editions. Studio export/render evidence is recorded separately.",
    }
    write_text(DOCS / "BUILD_MANIFEST.json", json.dumps(manifest, ensure_ascii=False, indent=2))
    print(json.dumps({"cases": 41, "languages": 2, "outputs": len(outputs), "export_scope": args.export_scope,
                      "manifest": "docs/BUILD_MANIFEST.json", "website": "site/index.html" if "html" in formats else None}))


if __name__ == "__main__":
    try:
        main()
    except (OSError, RuntimeError, ValueError, KeyError) as error:
        print("Documentation build failed: " + str(error), file=sys.stderr)
        raise SystemExit(1)
