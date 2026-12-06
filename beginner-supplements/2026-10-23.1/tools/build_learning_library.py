#!/usr/bin/env python3
"""Render local catalogue data to separate EN/ZH guides and offline HTML."""
import hashlib
import json
import subprocess
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROJECT = ROOT.parents[1]
TOPICS = {
    "software": ("Python, Linux, Git and services", "Python、Linux、Git与服务"),
    "module-lessons": ("Chinese resources and module lessons", "中文资源与模块课程"),
    "arduino-mcu": ("Arduino, ESP32 and firmware simulators", "Arduino、ESP32与固件模拟器"),
    "raspberry-pi": ("Raspberry Pi and Pico", "Raspberry Pi与Pico"),
    "beaglebone": ("BeagleBone and PRU", "BeagleBone与PRU"),
    "camera": ("Camera and image processing", "相机与图像处理"),
    "epics": ("EPICS, IOCs and displays", "EPICS、IOC与显示"),
    "instruments": ("Serial, instruments and protocols", "串口、仪器与协议"),
    "workflows": ("Automation, acquisition and plots", "自动化、采集与绘图"),
    "design": ("Schematics, PCB, wiring and mechanics", "原理图、PCB、接线与机械"),
    "circuits-rf": ("Circuit, RF and measurement tools", "电路、RF与测量工具"),
    "discovery": ("Project and repository discovery", "项目与代码仓库发现"),
}
PREREQ = {
    "F": ("Foundations manual; calculations and drawings first.", "先读基础手册，先计算与绘图。"),
    "A": ("Identify the exact UNO/board and USB cable; onboard lesson before external wiring.", "确认精确UNO/板卡与USB线，先做板载课程再外部接线。"),
    "P": ("Exact board, image and electrical limits; optional routes, no board assumed present.", "确认板卡、镜像与电气限制；这些为可选路线，不假定已拥有板卡。"),
    "C": ("Read foundations camera chapters; identify camera, Pi and both cable ends.", "读基础手册相机章节，确认相机、Pi与排线两端。"),
    "E": ("Use the existing SIM profile; no physical IOC is created by these cards.", "使用已有SIM配置，这些卡片不创建实物IOC。"),
    "I": ("Model first; physical commands need exact manufacturer/model/protocol verification.", "先模型，实物命令需要精确厂商/型号/协议验证。"),
    "W": ("Use saved synthetic data; publishing and service installation are separate actions.", "使用已保存合成数据；发布与服务安装另行执行。"),
    "D": ("Draw/simulate first; component, electrical and mechanical review precedes fabrication.", "先绘图/模拟，制造前审查元件、电气与机械。"),
}
FAULT = {
    "F": ("wrong unit, mirrored connector or missing reference", "单位错误、连接器镜像或缺少参考点"),
    "A": ("bouncing input, invalid argument or incomplete serial frame", "输入抖动、非法参数或串口半帧"),
    "P": ("wrong board variant, pin scheme or resource owner", "板卡版本、编号体系或资源所有者错误"),
    "C": ("missing camera, failed save or stale frame", "相机缺失、保存失败或帧过期"),
    "E": ("stale source, disconnect, late reply or duplicate instance", "源数据过期、断线、迟到回复或重复实例"),
    "I": ("unsupported command, timeout or out-of-range request", "不支持命令、超时或越界请求"),
    "W": ("missing unit, type conversion or inaccessible result path", "缺少单位、类型转换或结果路径不可访问"),
    "D": ("wrong footprint, connector orientation or invalid model assumption", "封装、连接器方向或模型假设错误"),
}

def text_choice(pair, lang):
    return pair[0 if lang == "en" else 1]

def nav(lang, base):
    other = "ZH" if lang == "en" else "EN"
    names = [("BASICS", "Foundations", "基础"), ("LEARNING_PATH", "Learning route", "学习路线"),
             ("EXAMPLES", "Exercises", "练习"), ("RESOURCES", "Resources", "资源")]
    return " · ".join(f"[{en if lang == 'en' else zh}]({name}_{lang.upper()}.html)" for name, en, zh in names) + f" · [{'中文' if lang == 'en' else 'English'}]({base}_{other}.html)\n\n"

def resource_page(data, lang):
    en = lang == "en"
    rows = data["resources"]
    visible = [r for r in rows if r["publish_link"]]
    title = "Learning resource directory" if en else "学习资源目录"
    out = [f"# {title}\n\n", nav(lang, "RESOURCES")]
    out += [(f"All three supplied lists are represented by {len(rows)} distinct URLs. This page displays {len(visible)}; two institution-specific links remain only in the local provenance catalogue. **17 official pages were read; reference-only entries were not individually verified.** No external tutorial/repository was executed or bulk-downloaded.\n\n" if en else
             f"三个资料表整理为{len(rows)}个不同网址，本页显示{len(visible)}个；两个机构专用链接仅保留在本地来源目录。**17个官方页面已阅读，其余仅参考条目未逐一核实。** 没有执行或批量下载外部教程/仓库。\n\n")]
    out += [("Choose one resource for the current task. Match the exact board/module and version. Resource names can remain in their original language; descriptions and review status are provided separately in both editions. Licence, price, account and maintenance status must be rechecked before reuse.\n\n" if en else
             "按当前任务选择一份资源，核对精确板卡/模块与版本。资源名称保留原文，两种版本分别解释类别与审阅状态。复用前重新确认许可证、价格、账号与维护状态。\n\n")]
    for topic, heading in TOPICS.items():
        selected = [r for r in visible if r["topic"] == topic]
        if not selected:
            continue
        out += [f"## {text_choice(heading, lang)}\n\n",
                "| ID | Resource | Source list | Review |\n|---|---|---|---|\n" if en else "| 编号 | 资源 | 来源资料 | 审阅状态 |\n|---|---|---|---|\n"]
        for r in selected:
            status = ("official page read, 2026-10-23" if en else "官方页面已读，2026-10-23") if r["review"] == "official-page-read" else ("reference only; not individually checked" if en else "仅参考，未逐项核对")
            label = r["title"].replace("|", " / ")
            aliases = ", ".join(a.split("-")[0] for a in r["source_aliases"])
            out += [f"| {r['id']} | [{label}]({r['url']}) | {aliases} | {status} |\n"]
        out += ["\n"]
    out += ["## Source meaning / 来源含义\n\nA = Chinese–English directory / 中英学习目录; B = tools and repositories / 工具与仓库; C = project sequence / 项目次序. `official` = an additional official reference / 本次补充官方来源.\n"]
    return "".join(out)

def exercise_page(curriculum, resources, cases, lang):
    en = lang == "en"
    out = ["# " + ("Practice cookbook" if en else "实践练习手册") + "\n\n", nav(lang, "EXAMPLES")]
    out += [("96 guided cards in eight groups; 12 have executable local offline models. The other 84 are **unexecuted guided exercises**. Existing kit lessons are indexed separately below; overlapping skills are not counted as new independent experiments. Physical wiring is not approved by a practice card.\n\n" if en else
             "八组共96张练习卡，其中12张有可执行本地离线模型，其他84张为 **未执行的指导练习**。下面另列已有套件课程，相同技能不计为新的独立实验。练习卡不代表实物接线已获验证。\n\n")]
    out += ["![Synthetic trace produced by the local debounce example / 本地去抖例程生成的合成曲线](evidence/offline-20261023-r2/debounce.svg)\n\n"]
    out += [("This plot is generated from the saved [CSV](evidence/offline-20261023-r2/debounce.csv) by [the example source](examples/offline_practice.py). Orange is raw logic, blue is the accepted state. Sample index is not a measured time axis; no physical button was measured. [Open all saved model results](evidence/offline-20261023-r2/report.html).\n\n" if en else
             "该图由[例程源程序](examples/offline_practice.py)根据已保存[CSV](evidence/offline-20261023-r2/debounce.csv)生成。橙色为原始逻辑、蓝色为接受状态。横轴是采样序号，不是实测时间，未测量实物按钮。[打开所有模型结果](evidence/offline-20261023-r2/report.html)。\n\n")]
    out += [("## Use every card in the same order\n\n1. Read its prerequisites and linked source; identify the actual version/model.\n2. Perform the stated action in simulation first, or prepare the verified physical procedure.\n3. Compare the expected observation; record a normal and an invalid/fault case.\n4. Save configuration, source version, logs/data, an actual screenshot or setup photo, and output path. Close and reopen the result.\n5. Record the evidence class. Stop/release the owned resources; do not replay a saved output on reopening.\n\n" if en else
             "## 每张卡都按相同顺序完成\n\n1. 阅读前提与来源，确认实际版本/型号。\n2. 先在模拟中完成指定动作，或准备已核对的实物操作程序。\n3. 对比预期观察，记录正常与非法/故障情况。\n4. 保存配置、源版本、日志/数据、实际截图或安装照片与输出路径，关闭后重新打开结果。\n5. 标明证据类别，停止并释放本程序拥有的资源，重开结果不重放已保存输出。\n\n")]
    for group in curriculum["groups"]:
        gid = group["id"]
        out += [f"## {gid} — {group['title'][lang]}\n\n", text_choice(PREREQ[gid], lang) + "\n\n"]
        related = [r for r in resources["resources"] if r["topic"] == group["resource_topic"] and r["publish_link"]]
        related.sort(key=lambda r: r["review"] != "official-page-read")
        links = " · ".join(f"[{r['title']}]({r['url']})" for r in related[:3])
        out += [("Reading (see directory for individual review status): " if en else "参考阅读（逐项审阅状态见资源目录）：") + links + "\n\n"]
        for card in [c for c in curriculum["cards"] if c["group"] == gid]:
            out += [f"### {card['id']} {card['title'][lang]}\n\n", card["action"][lang] + "\n\n",
                    ("**Expected:** " if en else "**预期：** ") + card["expected"][lang] + "\n\n",
                    ("**Fault/inspection focus:** " if en else "**故障/检查重点：** ") + text_choice(FAULT[gid], lang) + ".\n\n"]
            if card["local_example"]:
                name = card["local_example"]
                out += [("**Evidence:** local offline model executed; see " if en else "**证据：** 已执行本地离线模型，见") + f"[receipt](evidence/offline-20261023-r2/receipt.json), [CSV](evidence/offline-20261023-r2/{name}.csv), [JSON](evidence/offline-20261023-r2/{name}.json).\n\n",
                        f"```sh\npython3 -B examples/offline_practice.py --case {name} --output my-{name}-run\n```\n\n"]
            else:
                out += [("**Evidence:** guide authored; exercise not executed in this supplement. Collect actual results before marking complete.\n\n" if en else
                         "**证据：** 已编写指导，本补充包未执行此练习；取得实际结果后再标为完成。\n\n")]
    out += [("## Existing 41 kit lessons\n\nThese links reuse the current release. They do not add hardware evidence. Case 3 remains an inventory gap; 9-1 and 9-2 are separate supplied cases. L001 combines 1 and 6. The source catalogue remains authoritative for names and PVs.\n\n" if en else
             "## 已有41个套件课程\n\n以下链接复用当前发布版，不增加实物证据。案例3仍是资料缺口，9-1与9-2是分别提供的案例，L001组合1与6。名称与PV仍以原目录为准。\n\n")]
    out += ["| Case / 案例 | Lesson / 课程 | Connection verification / 接线核对 |\n|---|---|---|\n"]
    for c in cases["cases"]:
        cid = c["case_id"]
        link = f"../../releases/2026-10-23.1/site/lesson-{cid}_{lang}.html"
        gate = c["wiring_verification_dependencies"][lang].replace("|", " / ")
        out += [f"| {cid} | [{c['title'][lang]}]({link}) | {gate} |\n"]
    return "".join(out)

def main():
    refs = json.loads((ROOT / "REFERENCE_CATALOGUE.json").read_text())
    curriculum = json.loads((ROOT / "CURRICULUM.json").read_text())
    source = PROJECT / "releases/2026-10-23.1/epics_lab/data/cases.json"
    cases = json.loads(source.read_text())
    (ROOT / "KIT_INDEX_SOURCE.json").write_text(json.dumps({"source_relative_to_project": str(source.relative_to(PROJECT)),
        "sha256": hashlib.sha256(source.read_bytes()).hexdigest(), "case_ids": [c["case_id"] for c in cases["cases"]]}, indent=2) + "\n")
    for lang in ("en", "zh"):
        (ROOT / f"RESOURCES_{lang.upper()}.md").write_text(resource_page(refs, lang), encoding="utf-8")
        (ROOT / f"EXAMPLES_{lang.upper()}.md").write_text(exercise_page(curriculum, refs, cases, lang), encoding="utf-8")
    # Generated HTML remains independent of the main release's reviewed exports.
    for name in ("BASICS", "LEARNING_PATH", "EXAMPLES", "RESOURCES"):
        for lang in ("EN", "ZH"):
            src = ROOT / f"{name}_{lang}.md"
            out = src.with_suffix(".html")
            result = subprocess.run(["pandoc", str(src.name), "--standalone", "--toc", "--metadata",
                "lang=" + ("en" if lang == "EN" else "zh-CN"), "--css", "assets/manual.css", "-o", out.name],
                cwd=ROOT, text=True, capture_output=True)
            log = ROOT / "evidence" / "build" / f"{name}_{lang}.log"
            log.parent.mkdir(parents=True, exist_ok=True)
            log.write_text(result.stdout + result.stderr, encoding="utf-8")
            result.check_returncode()
    print(json.dumps({"html_editions": 8, "guided_cards": len(curriculum["cards"]),
                      "linked_kit_cases": len(cases["cases"]), "resource_topics": dict(Counter(r["topic"] for r in refs["resources"]))}))

if __name__ == "__main__":
    main()
