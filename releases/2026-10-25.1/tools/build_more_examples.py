"""Build action-first EN/ZH practice pages from the desktop's model metadata.

This writes only the new .3 learning documents and its own build receipt. It does
not start an IOC, run a recipe, refresh inherited exports or prove hardware use.
"""
from __future__ import annotations

import hashlib
import html
import json
from pathlib import Path
import re
import shutil
import sys
from datetime import datetime, timezone
from html.parser import HTMLParser
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
KIT_ROUTE = ("15", "12", "14", "25", "27", "2", "29", "24", "34", "26", "36", "40")


def tr(item, key, lang, default=""):
    return item.get(f"{key}_{lang}", item.get(f"{key}_en", item.get(key, default)))


def show(value):
    if value == "":
        return '""'
    if isinstance(value, (list, dict)):
        return json.dumps(value, ensure_ascii=False, separators=(", ", ": "))
    return str(value)


def table(headers, rows):
    clean = lambda value: str(value).replace("|", "\\|").replace("\n", " ")
    return "\n".join(["| " + " | ".join(map(clean, headers)) + " |",
                       "| " + " | ".join("---" for _ in headers) + " |",
                       *("| " + " | ".join(map(clean, row)) + " |" for row in rows)])


def named(items, suffix, lang):
    item = next((row for row in items if row.get("suffix") == suffix), {})
    return f"{tr(item, 'label', lang, suffix)} (`{suffix}`)"


def expected_text(check, readbacks, lang):
    name = named(readbacks, check["suffix"], lang)
    op = {"eq": "=", "approx": "≈", "ge": "≥", "gte": "≥", "gt": ">", "le": "≤", "lte": "≤", "lt": "<", "ne": "≠"}.get(check.get("op", "eq"), check.get("op", "="))
    value = show(check.get("value"))
    tolerance = check.get("tolerance")
    return f"{name} {op} `{value}`" + (f" ± {tolerance}" if tolerance is not None else "")


def saved_report_link(root, prefix, lang):
    if root is None:
        return ""
    reports = sorted((Path(root) / "outputs").glob(f"{prefix}*/report.html"))
    if not reports:
        return ""
    target = "../" + reports[-1].relative_to(root).as_posix()
    label = "Open an existing saved simulation record" if lang == "en" else "打开已有的模拟保存记录"
    note = "Your run saves to a separate timestamped folder." if lang == "en" else "你的运行会保存到另一个带时间戳的目录。"
    return f"\n[{label}]({target}) — {note}\n"


def scenario_markdown(scenario, controls, readbacks, lang):
    en = lang == "en"
    lines = [f"### {tr(scenario, 'title', lang, scenario.get('id', 'Example'))}", ""]
    if tr(scenario, "goal", lang):
        lines += [str(tr(scenario, "goal", lang)), ""]
    rows = []
    for number, step in enumerate(scenario.get("steps", []), 1):
        writes = step.get("writes", [])
        actions = "; ".join(f"{named(controls, suffix, lang)} → `{show(value)}`" for suffix, value in writes)
        if not actions:
            actions = "Observe without a new request" if en else "不发送新请求，只观察"
        observation = "; ".join(expected_text(check, readbacks, lang) for check in step.get("expected", []))
        wait = step.get("settle", 0)
        observation = (f"After approximately {wait} s: " if en else f"约 {wait} s 后：") + observation
        description = tr(step, "text", lang)
        if description:
            observation += ". " + str(description)
        rows.append([number, actions, observation])
    lines += [table(["Step" if en else "步骤", "Requests sent by Apply example" if en else "Apply example 发出的请求", "Expected software observation" if en else "预期软件观察"], rows), ""]
    return "\n".join(lines)


def beginner_scenario(scenario, controls, readbacks, lang):
    """A rounded learner view; full precision checks remain on the practice page."""
    en = lang == "en"
    label = lambda items, suffix: str(tr(next((row for row in items if row["suffix"] == suffix), {}), "label", lang, suffix))
    rows = []
    for index, step in enumerate(scenario["steps"], 1):
        requests = "; ".join(f"{label(controls, suffix)} → `{show(value)}`" for suffix, value in step["writes"])
        expected = []
        for check in step["expected"]:
            value = check["value"]
            rendered = f"{value:.4g}" if isinstance(value, float) else show(value)
            sign = "≈" if check.get("op") == "approx" else "="
            unit = next((row.get("unit", "") for row in readbacks if row["suffix"] == check["suffix"]), "")
            unit_text = f" {unit}" if unit not in ("", "1") else ""
            expected.append(f"{label(readbacks, check['suffix'])} {sign} `{rendered}`{unit_text}")
        rows.append([index, requests, "; ".join(expected)])
    return table(["Step" if en else "步骤", "Named request" if en else "有名称的请求", "Displayed observation (rounded)" if en else "显示观察（已四舍五入）"], rows)


def kit_page(case_id, recipe, lang, root=None):
    en = lang == "en"
    controls, readbacks = recipe.get("controls", []), recipe.get("readbacks", [])
    title = tr(recipe, "title", lang, case_id)
    goal = tr(recipe, "goal", lang)
    output = f"outputs/example-{case_id}-YYYYMMDD-HHMMSS-microseconds/"
    if en:
        content = f"""# Case {case_id} · {title}

{goal}

## Do one complete experiment

1. Open **Start_Kit_Examples.command** in this release. Select **case {case_id}** in the lesson selector and click **Start simulation**. Wait for connected, fresh **SIM** data.
2. Choose a named example in the example selector. Click **Load example**: this fills the named controls and sends no device request.
3. If this page says the example requires output enable, click **Enable outputs**. Loading an example never enables outputs.
4. Click **Apply example** once. It sends the listed bounded sequence, waits for its observations and displays **PASS** or **FAIL** against model criteria. Watch the values while it runs; the panel may round them, while the automatic checks use the precise tolerances below. If the sequence lists STOP, it sends STOP automatically before finishing. Alternatively, edit one named field and click its adjacent **Apply**; those individual changes are your own experiment.
5. Click **Save selected lesson**, then **Open saved result**. The desktop displays the exact folder path under `{output}`. In `report.html`, find this case, its saved readbacks and quality. Cards show the final value and **Recorded range**; after a sequence ends with STOP, a final output ACK can be zero. Use the **Scalar CSV** link (`scalars.csv`) to locate the earlier step values, and `commands.jsonl` in the saved folder for requests. Record the folder path with your notes. A failed save is not a saved result.
6. Click **STOP** and wait for disabled outputs/stop acknowledgement where present; then click **Stop simulation**. Open the saved result again. Opening the HTML report sends no device requests.

The website is a reading guide. Its links do not start the desktop or send controls. Only the localhost simulator is used; no board or wire is required.

## Exact examples and observations

"""
    else:
        content = f"""# 案例 {case_id} · {title}

{goal}

## 做完一个完整实验

1. 在本版本目录打开 **Start_Kit_Examples.command**。在课程选择框选 **案例 {case_id}**，点击 **Start simulation**，等到 **SIM** 数据已连接且新鲜。
2. 在示例选择框选一个有名称的示例。点击 **Load example**：只填入有名称的控件，不发送设备请求。
3. 如果本页说明示例需要使能输出，点击 **Enable outputs**。载入示例不会自动使能。
4. 点击一次 **Apply example**。程序发送下面列出的有界步骤，等待预期观察，并按模型判据显示 **PASS** 或 **FAIL**。运行时观察数值；界面显示可能四舍五入，自动检查则使用下表的精确容差。如果步骤列出 STOP，程序会在结束前自动发送 STOP。也可改一个有名称的输入框，再点击相邻的 **Apply**，完成你自己的单项实验。
5. 点击 **Save selected lesson**，再点击 **Open saved result**。桌面在 `{output}` 下显示真实的完整结果目录。在 `report.html` 找到本案例、读回值与质量。卡片显示最后值和 **Recorded range（记录范围）**；步骤以 STOP 结束时，最后的输出 ACK 可能为零。通过 **Scalar CSV** 链接（`scalars.csv`）查找先前各步数值，通过目录中的 `commands.jsonl` 查看请求，并记下完整目录。保存报错不代表已有结果。
6. 点击 **STOP**，有相应状态时等到输出已禁用、停止已确认；再点击 **Stop simulation**。重新打开已保存结果。打开 HTML 报告不会发送设备请求。

网页用于阅读，链接不会启动桌面或发送控制。这里仅使用本机模拟器，无需板卡或接线。

## 精确示例与观察结果

"""
    if case_id == "38":
        if en:
            content = content.replace("Wait for connected, fresh **SIM** data.", "Wait for connected **SIM** data with **Synthetic sample fault = Normal**. Fresh **GOOD** data is valid; connected, fault-normal, paused **ACQ:ENABLE=0 / QUALITY=STALE** is also valid for this case's explicit restart example.")
            content += "**Case 38: planned STALE and retry.** A completed optical run stops acquisition, so its last sample eventually becomes **STALE**. With the connection healthy, fault mode **normal**, and acquisition paused, click **Load example → Apply example** again: its first step explicitly pauses, prepares the duration, and restarts acquisition. Output enable is not required. The final **STALE** observation listed below is expected and may be saved as a historical record; it is not a fresh measurement or a failed model check. Restore an actual disconnect or injected fault before retrying.\n\n"
        else:
            content = content.replace("等到 **SIM** 数据已连接且新鲜。", "等待 **SIM** 已连接、**合成样本故障 = 正常**。新鲜的 **GOOD** 数据可以开始；已连接、故障正常、采集暂停的 **ACQ:ENABLE=0 / QUALITY=STALE** 状态也可执行本案例的明确重启示例。")
            content += "**案例 38：预期的 STALE 与重试。** 光学运行结束会暂停采集，因此最后样本随后老化为 **STALE**。连接正常、故障为 **normal**、采集已暂停时，再点 **Load example → Apply example**：第一步会明确暂停、准备时长并重启采集，无需输出使能。下表最后的 **STALE** 是预期观察，可作为历史记录保存；它不是新鲜测量，也不代表模型判据失败。真正断连或注入故障时，须先恢复再重试。\n\n"
    if case_id == "9-1":
        if en:
            content += "**Seeing a short pulse.** One native check missed the one-second ON observation under scheduling delay; the retained failure and later passing trace are separate evidence. For a slower manual lesson, set `BEEP:DURATION` to **3 s** with its adjacent **Apply**, enable outputs, then set `STATE:SET` to **On** and click that field's **Apply**. Observe ACK 1, automatic ACK 0 and disabled outputs, then save. Do not click **Apply example** for this variation: it restores its fixed one-second recipe. This desktop observation does not measure physical pulse timing.\n\n"
        else:
            content += "**看清短脉冲。** 一次原生检查因调度延迟未看到一秒的开启状态；失败与后续成功轨迹分别保留。想慢一些做手动练习时，将 `BEEP:DURATION` 设为 **3 s**，点相邻 **Apply**，使能输出，再把 `STATE:SET` 设为 **On** 并点该字段的 **Apply**。观察 ACK 1、自动恢复 ACK 0 与输出禁用，然后保存。本变体不要点 **Apply example**，它会恢复固定的一秒示例。桌面观察不能测量实物脉冲时序。\n\n"
    content += saved_report_link(root, f"example-{case_id}-", lang) + "\n"
    for scenario in recipe.get("scenarios", []):
        requires = scenario.get("requires_enable", recipe.get("requires_enable", False))
        content += ("**Output enable: required before Apply example.**\n\n" if en else "**输出使能：点击 Apply example 前必须使能。**\n\n") if requires else ("**Output enable: not required by this example.**\n\n" if en else "**输出使能：本示例无需使能。**\n\n")
        content += scenario_markdown(scenario, controls, readbacks, lang) + "\n"
    content += "\n## " + ("Named controls for your next attempt" if en else "下次可自行修改的控件") + "\n\n"
    rows = []
    for control in controls:
        if control.get("options"):
            limits = "; ".join(f"{tr(option, 'label', lang, show(option.get('value')))} (`{show(option.get('value'))}`)" if isinstance(option, dict) else f"`{show(option)}`" for option in control["options"])
        else:
            limits = f"{control.get('min', '')} … {control.get('max', '')}" if "min" in control or "max" in control else ""
        rows.append([named(controls, control["suffix"], lang), limits, control.get("unit", ""), tr(control, "help", lang)])
    content += table(["Control" if en else "控件", "Accepted range/options" if en else "允许范围/选项", "Unit" if en else "单位", "Meaning" if en else "含义"], rows)
    content += "\n\n## " + ("What the numbers mean" if en else "这些数值表示什么") + "\n\n"
    rows = [[named(readbacks, row["suffix"], lang), row.get("unit", ""), tr(row, "formula", lang), tr(row, "meaning", lang), row.get("evidence_kind", "")] for row in readbacks]
    content += table(["Readback" if en else "读回值", "Unit" if en else "单位", "Model/equation" if en else "模型/公式", "Interpretation" if en else "解释", "Evidence kind" if en else "证据类别"], rows)
    if en:
        content += f"""

## If the expected result does not appear

Check connected/fresh data first. Confirm **Load example** was followed by **Apply example**, and enable outputs only when required. Read the displayed failure; a requested value is different from an ACK. After STOP or restart, output enable must be requested again. Save any failure evidence before changing the experiment. Do not reuse a PASS from another case or run.

The checks above are expected behavior of authored synthetic models. An ACK is a simulated driver acknowledgement; it is not independent physical measurement. This page supplies no verified physical wiring, pin allocation, module identity or WAGO register map. Those require separate verification before connecting actual equipment.

[Return to the learning route](more-examples_en.html) · [Earlier full case reference](lesson-{case_id}_en.html) · [Editable route source](../docs/content/MORE_EXAMPLES_EN.md)
"""
    else:
        content += f"""

## 看不到预期结果时

先检查已连接、数据新鲜。确认 **Load example** 之后又点了 **Apply example**，需要时已使能输出。阅读界面失败信息；请求值与 ACK 是两个概念。STOP 或重启后必须重新明确使能。改变实验前先保存失败证据，不要把其他案例或运行的 PASS 当成本次结果。

以上判据是自主编写的合成模型预期行为。ACK 是模拟驱动确认，不是独立实物测量。本页不提供已核实的实物接线、引脚分配、模块身份或 WAGO 寄存器表；连接真实设备前必须另行核实。

[返回学习路线](more-examples_zh.html) · [早期完整案例参考](lesson-{case_id}_zh.html) · [可编辑路线源码](../docs/content/MORE_EXAMPLES_ZH.md)
"""
    if case_id == "38":
        content = content.replace("Check connected/fresh data first.", "Check connection and fault mode first. The planned paused STALE state above is allowed for this case's explicit acquisition restart; do not wait indefinitely for a stopped acquisition to refresh itself.") if en else content.replace("先检查已连接、数据新鲜。", "先检查连接与故障模式。上面所述预期的暂停 STALE 状态可执行本案例的明确采集重启；不要一直等待已停止的采集自行刷新。")
    return content


def route_markdown(recipes, lab_sections, lang, root=None):
    en = lang == "en"
    folder = str(root) if root is not None else "the release directory / 本版本目录"
    if en:
        text = f"""# More experiments: change one thing, observe, save, stop

Begin with **case 15: potentiometer**. You will request a synthetic input, see its scaled value, save a report, and stop. No electronics or Python knowledge is needed. The desktop performs the experiment; this website gives the instructions.

## First do case 15

1. In Finder press **Command–Shift–G**, enter `{folder}`, and double-click **Start_Kit_Examples.command**. Keep its Terminal window open.
2. Select **case 15** and click **Start simulation**. Wait for connected, fresh **SIM** data.
3. Select its example and click **Load example**. Only the visible controls are filled. Click **Enable outputs** if its practice page requires it, then **Apply example**. Compare each readback with the [case 15 practice page](practice_15_en.html), including its exact values and formula.
4. Click **Save selected lesson → Open saved result**. In `report.html`, find case 15's cards and **Recorded range**. The sequence finishes with STOP, so the final LED ACK is zero; **Scalar CSV** retains the earlier input plateaus and their LED values. Your new folder is `outputs/example-15-<timestamp>/`; the desktop shows the full path.
5. Click **STOP**, wait for acknowledgement/disabled outputs, then **Stop simulation**. Open the saved report again and confirm the saved values remain available.

The example's **PASS** is a software model check. Write down your actual values and result path before moving on. If you have never saved a result, [L001: LEDs and one button](first-steps_en.html) remains available.

## Twelve kit experiments, in order

Complete one row at a time. Each practice page gives the exact named fields, requests, settling time, expected observations, equations, save route and cleanup. To send one custom value, change its named field and click the adjacent **Apply**. **Load example** alone sends nothing; **Apply example** sends the explicit sequence.

"""
    else:
        text = f"""# 更多实验：改一项、观察、保存、停止

从 **案例 15：电位器** 开始。你将设置合成输入，观察换算后的数值，保存报告并停止。无需电子学或 Python 基础。桌面程序执行实验，网页提供操作说明。

## 先完成案例 15

1. 在访达按 **Command–Shift–G**，输入 `{folder}`，双击 **Start_Kit_Examples.command**，保持其终端窗口打开。
2. 选择 **案例 15**，点击 **Start simulation**，等待 **SIM** 数据已连接且新鲜。
3. 选一个示例，点击 **Load example**，只填入可见控件。如果练习页说明需要使能，则点 **Enable outputs**；再点 **Apply example**。按照 [案例 15 练习页](practice_15_zh.html) 核对每个读回值，包括准确数值和公式。
4. 点击 **Save selected lesson → Open saved result**，在 `report.html` 找到案例 15 的卡片和 **Recorded range（记录范围）**。步骤最后发送 STOP，所以最后的 LED ACK 为零；**Scalar CSV** 保留之前输入平台及对应 LED 数值。新目录为 `outputs/example-15-<timestamp>/`，桌面显示完整路径。
5. 点击 **STOP**，等待停止确认、输出禁用，再点 **Stop simulation**。重新打开已保存报告，确认仍能读到保存值。

示例的 **PASS** 是软件模型判据。记下你实际看到的数值和结果目录后再继续。如果还没有保存过结果，可以先做 [L001：双色灯与一次按键](first-steps_zh.html)。

## 按顺序完成十二个套件实验

每次只完成一行。练习页提供精确控件、请求值、等待时间、预期观察、公式、保存方法与结束操作。自行发送一个值时，修改有名称的输入框，再点旁边的 **Apply**。单独点 **Load example** 不会发送；**Apply example** 才会执行明确步骤。

"""
    text = text.replace("## Twelve kit experiments, in order" if en else "## 按顺序完成十二个套件实验", saved_report_link(root, "example-15-", lang) + "\n" + ("## Twelve kit experiments, in order" if en else "## 按顺序完成十二个套件实验"))
    starter = recipes["15"]
    starter_details = ("## Case 15: the exact first check\n\n" if en else "## 案例 15：第一次准确核对\n\n")
    if starter["scenarios"][0].get("requires_enable"):
        text = text.replace("Click **Enable outputs** if its practice page requires it", "Click **Enable outputs** for this example") if en else text.replace("如果练习页说明需要使能，则点 **Enable outputs**", "这个示例需要输出使能，因此点击 **Enable outputs**")
    starter_details += ("Watch these values while the example runs. The table rounds numbers as the display does; the practice page retains exact automated tolerances. The sequence sends STOP itself at its last step, so save the recorded plateaus after it finishes.\n\n" if en else "示例运行时观察这些数值。表格按界面方式四舍五入；练习页保留自动判据的精确容差。最后一步由程序自动发送 STOP，结束后保存已记录的两个平台。\n\n")
    starter_details += beginner_scenario(starter["scenarios"][0], starter["controls"], starter["readbacks"], lang) + "\n\n"
    marker = "## Twelve kit experiments, in order" if en else "## 按顺序完成十二个套件实验"
    text = text.replace(marker, starter_details + marker)
    rows = [[index, f"[{'Case' if en else '案例'} {case_id} · {tr(recipes[case_id], 'title', lang)}](practice_{case_id}_{lang}.html)", tr(recipes[case_id], "goal", lang)] for index, case_id in enumerate(KIT_ROUTE, 1)]
    text += table(["Order" if en else "顺序", "Practice page" if en else "练习页", "What you will learn" if en else "你将学到什么"], rows)
    text += "\n\n## " + ("Nine laboratory process goals" if en else "九个实验室过程目标") + "\n\n" + lab_sections
    text += "\n\n## " + ("All 41 kit practice pages" if en else "全部 41 个套件练习页") + "\n\n"
    text += ("The route above is a starting order. Use the following index when you want another device behavior. Case 3 was absent from the supplied collection; 9-1 and 9-2 are distinct cases.\n\n" if en else "上面是建议的入门顺序。想学习其他设备行为时使用下表。原始资料中没有案例 3；9-1 与 9-2 是两个独立案例。\n\n")
    text += table(["Case" if en else "案例", "Practice" if en else "练习", "Goal" if en else "目标"], [[case_id, f"[{tr(recipe, 'title', lang)}](practice_{case_id}_{lang}.html)", tr(recipe, "goal", lang)] for case_id, recipe in recipes.items()])
    if en:
        text += f"""

## Only after doing: PV, IOC, model and evidence

A **PV** is one named value or request. An **IOC** serves PVs and handles commands. Here the desktop uses actual **Channel Access (CA)** communication with a simulator bound to localhost. A named widget is a readable way to set a PV; opening a guide is not a command. The advanced PV table is available when you want the technical names.

The model equations on each practice page describe this software, with stated units and assumptions. A simulation ACK reports a software acknowledgement. It does not prove physical brightness, flow, position, pressure, current or temperature. Physical board/module identity, supplies, logic levels, wiring, bus conflicts and exact WAGO register maps remain unverified. No safety or medical function is established by a teaching module.

All requested values, simulated acknowledgements, quality, timestamps and saved results need to be interpreted together. Case 38 deliberately finishes with acquisition paused and its last sample **STALE**; save that expected historical state and use its practice page's explicit restart route for another run. For an unexpected stale state, injected fault or disconnect, retain the failure text, click **STOP**, and stop the simulation. After restarting, outputs remain disabled until explicitly enabled. Saved reports are read-only records and send no requests when opened.

If the client reports **source sample is old despite IOC GOOD**, the server stopped publishing new samples. The panel retains its last observation as history; do not treat it as fresh feedback. Save the failure text and stop/restart the simulation. Example execution has a finite deadline even when no new snapshot arrives.

Changing the kit lesson cancels the sequence, discards queued requests and stops outputs. Wait for the new lesson's sample and enable explicitly again. STOP takes priority after any already-in-flight bounded CA operation. A reopened run is read-only: it replaces the view, clears the previous example's PASS and cannot be saved as a new experiment; start a new simulation first.

## Terminal fallback and reproducible guide build

If double-click does not open the kit workbench, open Terminal and run:

```sh
cd '{folder}'
./Start_Kit_Examples.command
```

For the three separate process models, use `./Start_Lab_Controls.command` from the same folder. The kit IOC owns localhost ports **6064/6065**; process models use **6074/6075**. Start only one instance per pair. An “address already in use” error means that pair is occupied. Close the instance you started before trying again.

To regenerate these new MD/HTML guides with the installed project runtime:

```sh
cd '{folder}'
../../runtime/py312/bin/python -B tools/build_more_examples.py
```

The generator reads `epics_lab/recipes.py` and `epics_lab/lab_models.py`; its receipt is `evidence/MORE_EXAMPLES_BUILD.json`. It builds documents and does not execute device actions. The separate .1 PDF/DOCX/TeX handbooks remain preserved reference editions; these new .3 guides are MD/HTML. A successful document build is separate from model tests, actual IOC/client checks, native UI observation and operator-observed hardware acceptance.
"""
    else:
        text += f"""

## 做完以后，再理解 PV、IOC、模型与证据

**PV** 是一个有名称的值或请求，**IOC** 提供 PV 并处理命令。本桌面通过真实的 **Channel Access（CA）** 与仅绑定本机的模拟器通信。有名称的控件方便你设置 PV，打开指南不是控制命令。需要技术名称时可查看高级 PV 表。

每个练习页的模型公式解释本软件的行为，并说明单位和假设。模拟 ACK 只是软件确认，不能证明实物亮度、流量、位置、压力、电流或温度。板卡/模块身份、供电、逻辑电平、接线、总线冲突与准确 WAGO 寄存器表仍待核实。教学模块不构成安全或医学功能验证。

请结合请求值、模拟确认值、质量、时间戳与保存结果判断实验。案例 38 特意以采集暂停、最后样本 **STALE** 结束；保存这个预期的历史状态，下一次运行按练习页的明确重启路线操作。非预期的数据陈旧、注入故障或断连时，保留失败信息，点击 **STOP** 并停止模拟。重启后输出保持禁用，直到你明确使能。已保存报告是只读记录，打开时不会发送请求。

## 终端备用方式与指南复现

双击无法打开套件工作台时，在终端运行：

```sh
cd '{folder}'
./Start_Kit_Examples.command
```

三个独立过程模型使用同一目录中的 `./Start_Lab_Controls.command`。套件 IOC 使用本机 **6064/6065** 端口，过程模型使用 **6074/6075**。每对端口只启动一个实例。出现“address already in use”表示端口被占用，先关闭你启动的那个实例，再重试。

使用项目已安装运行时重新生成本次 MD/HTML 指南：

```sh
cd '{folder}'
../../runtime/py312/bin/python -B tools/build_more_examples.py
```

若客户端提示 **source sample is old despite IOC GOOD**，表示服务器没有发布新采样。面板保留的上次观察属于历史，不能当作新鲜反馈。保存错误文字并停止、重启模拟；即使收不到新快照，示例执行也有有限截止时间。

切换套件课程会取消序列、丢弃排队请求并停止输出。等待新课程采样后，再明确使能。正在执行的有界 CA 操作结束后，STOP 优先处理。重开运行属于只读：替换观察内容、清除上一示例 PASS，不能把它另存为新实验；需要先启动新模拟。

生成器读取 `epics_lab/recipes.py` 与 `epics_lab/lab_models.py`，收据为 `evidence/MORE_EXAMPLES_BUILD.json`。它只生成文档，不执行设备动作。保留的 .1 PDF/DOCX/TeX 长篇手册仍是参考版本，本次 .3 新指南仅为 MD/HTML。文档生成成功与模型测试、真实 IOC/客户端检查、原生界面观察和操作员实物验收分别记录。
"""
    return text


def lab_documents(lang, root=None):
    from epics_lab.lab_models import MODEL_INFO, SPECS, EXAMPLES, FAMILIES
    en = lang == "en"
    if len(EXAMPLES) != 9 or set(MODEL_INFO) != set(FAMILIES):
        raise ValueError("Expected nine examples in the three laboratory families")
    if en:
        intro = """Open **Start_Lab_Controls.command** from the same release. This is a separate desktop with three synthetic laboratory processes. Click **Start simulation**, select a family, and wait for fresh **SIM** data. The family selector stops all outputs when changed, so click **Enable outputs** again before sending that family's settings.

Choose the example ID in the preset selector, click **Enable outputs**, then **Apply preset**. **Apply preset sends the preset settings immediately**; it does not only fill fields. To try your own values, edit named controls and click **Apply controls**. Observe for the listed interval, then click **Save my run → Open my result**. Each save creates `outputs/lab-YYYYmmdd-HHMMSS-ffffff/report.html` and companion recording files. Save one result per goal and write its path beside your observation.

"""
    else:
        intro = """在同一版本目录打开 **Start_Lab_Controls.command**。这是含三个合成实验室过程的独立桌面。点击 **Start simulation**，选择一个设备族，等待新鲜的 **SIM** 数据。改变设备族会停止全部输出，因此发送新设备族设置前要再次点击 **Enable outputs**。

在预设选择框按 ID 选示例，先点 **Enable outputs**，再点 **Apply preset**。**Apply preset 会立即发送预设参数**，并非只填输入框。自行尝试时修改有名称的控件，再点 **Apply controls**。按所列时间观察，然后点 **Save my run → Open my result**。每次保存会创建 `outputs/lab-YYYYmmdd-HHMMSS-ffffff/report.html` 及配套记录文件。每个目标保存一次，记录观察结果和对应路径。

"""
    prerequisites = {
        "V1": ("Use a fresh simulation for the quoted 5 s value.", "所引用的 5 s 数值要求从新模拟开始。"),
        "V2": ("Continue from V1 with the same family.", "保持同一设备族，接着 V1 做。"),
        "V3": ("Continue from V2; this preset also removes the leak disturbance.", "接着 V2 做；本预设也会清除漏气扰动。"),
        "S1": ("Select Supply; this stops all outputs. Explicitly enable before applying.", "选择电源族会停止全部输出；应用前重新明确使能。"),
        "S2": ("Continue from S1 without changing family.", "不切换设备族，接着 S1 做。"),
        "S3": ("Click STOP outputs, then Enable outputs before this preset so the voltage starts from zero.", "先点 STOP outputs，再点 Enable outputs，使本预设的起始电压为零。"),
        "T1": ("For a 22 degC start, stop/start the simulation; then select Thermal and enable explicitly.", "若需从 22 degC 开始，停止再启动模拟，然后选择温控族并明确使能。"),
        "T2": ("Do this after T1 in the same family without STOP, keeping the temperature and bounded PI integral.", "在同一设备族完成 T1 后做，不点 STOP；保留温度和有界 PI 积分状态。"),
        "T3": ("First reapply T1 and let it approach equilibrium; note heater percentage. Then apply T3 without STOP and compare after the listed interval.", "先重新应用 T1，等待接近平衡，记下加热百分比；不点 STOP，应用 T3，按所列时间后比较。"),
    }
    intro += saved_report_link(root, "lab-", lang) + "\n"
    rows = []
    pages = []
    for family in FAMILIES:
        info, specs = MODEL_INFO[family], SPECS[family]
        controls = [{"suffix": suffix, **specs[suffix]} for suffix in info["controls"]]
        entries = [item for item in EXAMPLES if item["family"] == family]
        title = tr(info, "title", lang)
        page_id = f"lab-practice_{family.lower()}"
        content = f"# {title}\n\n" + intro
        content += ("## Do these goals in order\n\n" if en else "## 按顺序完成这些目标\n\n")
        for example in entries:
            identity = example["id"]
            heading = f"{identity} · {tr(example, 'title', lang)}"
            precondition = prerequisites[identity][0 if en else 1]
            settings = "; ".join(f"{named(controls, suffix, lang)} → `{show(value)}` {specs[suffix].get('unit', '')}" for suffix, value in example["settings"].items())
            expected = tr(example, "expected", lang)
            rows.append([f"[{heading}]({page_id}_{lang}.html#{identity.lower()})", title, f"{example['observe_s']} s", f"{precondition} {expected}"])
            content += f'<span id="{identity.lower()}"></span>\n\n## {heading}\n\n'
            if en:
                content += f"**Before applying:** {precondition}\n\n**Do:** Select **{identity}** in the preset selector. With outputs enabled, click **Apply preset**. It sends these named settings:\n\n{settings}\n\n**Observe for {example['observe_s']} s:** {expected}\n\n**Save:** Click **Save my run → Open my result**. Find this family's readbacks and request log, note your values and the displayed directory. Save before changing the next preset.\n\n"
            else:
                content += f"**应用前：** {precondition}\n\n**操作：** 在预设选择框选 **{identity}**，输出已使能时点击 **Apply preset**，发送以下有名称的设置：\n\n{settings}\n\n**观察 {example['observe_s']} s：** {expected}\n\n**保存：** 点击 **Save my run → Open my result**，找到本设备族读回值及请求记录，记下观察数值和完整目录。改变下一个预设前先保存。\n\n"
        content += ("## Why this model behaves this way\n\n" if en else "## 模型为何这样变化\n\n")
        content += "```text\n" + info["equation"] + "\n```\n\n" + tr(info, "assumptions", lang) + "\n\n"
        rows_controls = [[named(controls, suffix, lang), " … ".join(map(str, specs[suffix].get("limits", []))), specs[suffix].get("unit", "")] for suffix in info["controls"]]
        content += table(["Named control" if en else "有名称的控件", "Allowed range" if en else "允许范围", "Unit" if en else "单位"], rows_controls)
        ro = [{"suffix": suffix, **spec} for suffix, spec in specs.items() if spec["access"] == "ro"]
        content += "\n\n" + table(["Readback/status PV" if en else "读回/状态 PV", "Unit" if en else "单位", "Type" if en else "类型"], [[f"`{row['suffix']}`", row.get("unit", ""), row["type"]] for row in ro])
        if en:
            content += f"""

## Finish and check the result

Complete/save the next goal first when it explicitly requires retained state (T1→T2, or the T1→T3 comparison). Otherwise, after saving, click **STOP outputs**. Wait for `OUTPUT:ENABLED=0` and a new `STOP:ACK`. Supply voltage/current and heater output go to zero. Vacuum pump/valve/flow acknowledgements go to zero; pressure relaxes according to the model. Thermal temperature is retained and passively cools; STOP is not an instant reset to ambient. Click **Stop simulation**. Reopening `report.html` does not start an IOC or replay commands. **Reopen saved run** opens a read-only recorded view.

For a fresh initial state, stop the simulation and start it again. Merely changing a preset does not reset the plant. Same-family changes retain model state; changing family sends STOP to all families. After any STOP/fault/restart, enable explicitly before applying settings.

## If the trend differs

Check **SIM**, connected/fresh quality and elapsed observation time. Confirm **Enable outputs** preceded **Apply preset**. A request/ACK is different from a calculated plant readback. Check the initial-state instruction above; e.g. a ramp from an existing voltage differs from a ramp from zero. Retain failure text and save evidence, then stop. The fault selector offers normal/freeze/disconnect exercises; clearing a fault leaves outputs disabled and does not replay old requests.

These are authored, bounded software models exposed by actual localhost CA. Their equations and numerical expectations do not validate a real chamber, supply, heater, sensor, protocol driver, wiring or interlock. The vacuum model uses virtual process addresses only; it supplies no physical WAGO register mapping.

[Return to all experiments](more-examples_en.html) · [Other language](lab-practice_{family.lower()}_zh.html)
"""
        else:
            content += f"""

## 结束并检查结果

如果下一个目标明确要求保留状态（T1→T2，或 T1→T3 比较），先完成并保存该目标。其他情况下，保存后点击 **STOP outputs**，等待 `OUTPUT:ENABLED=0` 与新的 `STOP:ACK`。电源电压/电流及加热输出归零；真空泵、阀和流量确认归零，压强继续按模型弛豫。温控模型保留温度并被动冷却；STOP 不会瞬间回到环境温度。点击 **Stop simulation**。重新打开 `report.html` 不会启动 IOC 或重放请求。**Reopen saved run** 打开只读记录视图。

需要新初始状态时，停止模拟后再启动。只换预设不会重置过程；同族预设保留模型状态，切换设备族则向全部族发送 STOP。STOP、故障或重启后，发送设置前必须再次明确使能。

## 趋势不同时

检查 **SIM**、已连接、质量新鲜及观察时间。确认先点 **Enable outputs** 再点 **Apply preset**。请求/ACK 与计算的过程读回值有区别。核对上面的初始状态要求，例如从已有电压开始的斜坡与从零开始不同。保留失败信息、保存证据，然后停止。故障选择器提供正常/冻结/断连练习；清除故障后输出仍禁用，不重放旧请求。

这里是通过真实本机 CA 提供的自主编写、有界软件模型。公式与数值预期不能验证真实真空腔、电源、加热器、传感器、协议驱动、接线或联锁。真空模型仅使用虚拟过程地址，不提供实物 WAGO 寄存器映射。

[返回全部实验](more-examples_zh.html) · [另一种语言](lab-practice_{family.lower()}_en.html)
"""
        pages.append((page_id, title, content))
    intro += table(["Goal" if en else "目标", "Family" if en else "设备族", "Observe" if en else "观察时长", "Initial state and expected observation" if en else "初始状态与预期观察"], rows)
    intro += ("\n\nAfter each saved goal, follow its page's stop instructions. T2/T3 deliberately retain thermal state: complete the specified comparison before stopping. At the end click **STOP outputs → Stop simulation**. For an initial state reset, stop/start the IOC; STOP alone retains the current thermal temperature.\n" if en else "\n\n每个目标保存后按练习页结束。T2/T3 特意保留温度状态：先完成所述比较，再停止。最终点击 **STOP outputs → Stop simulation**。重置初始状态需要停止再启动 IOC，单独 STOP 会保留当前温度。\n")
    return intro, pages


class _Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.hrefs, self.ids = [], set()

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if values.get("id"):
            self.ids.add(values["id"])
        if tag == "a" and values.get("href"):
            self.hrefs.append(values["href"])


def validate_links(outputs, root):
    """Check generated navigation/anchors without executing a browser or IOC."""
    parsed, count = {}, 0
    def read(path):
        if path not in parsed:
            parser = _Links()
            parser.feed(path.read_text())
            parsed[path] = parser
        return parsed[path]
    for source in outputs:
        if source.suffix != ".html":
            continue
        for href in read(source).hrefs:
            link = urlsplit(href)
            if link.scheme or link.netloc:
                continue
            target = (source.parent / unquote(link.path)).resolve() if link.path else source.resolve()
            if not target.is_relative_to(root.resolve()) or not target.exists():
                raise ValueError(f"Broken/outside local link: {source.name} -> {href}")
            if link.fragment and target.suffix == ".html" and unquote(link.fragment) not in read(target).ids:
                raise ValueError(f"Missing local anchor: {source.name} -> {href}")
            count += 1
    return count


def add_practice_links(root, recipes, lang):
    """Add a bounded, repeatable pointer from inherited .3 reading pages."""
    marker_start = "<!-- EPICS .3 PRACTICE LINK START -->"
    marker_end = "<!-- EPICS .3 PRACTICE LINK END -->"
    targets = [(f"lessons_{lang}.html", f"more-examples_{lang}.html", None)]
    targets += [(f"lesson-{case_id}_{lang}.html", f"practice_{case_id}_{lang}.html", case_id) for case_id in recipes]
    changed = []
    for source, target, case_id in targets:
        path = Path(root) / "site" / source
        if not path.exists():
            continue
        label = ("Do a named-control experiment" if lang == "en" else "用有名称的控件做实验") if case_id else ("Start the new practice route" if lang == "en" else "开始新的练习路线")
        note = "Current .3 controls, exact examples, saving and STOP." if lang == "en" else "当前 .3 控件、精确示例、保存与停止操作。"
        callout = f'{marker_start}<aside class="card"><a href="{html.escape(target, quote=True)}"><strong>{label}</strong></a><p>{note}</p></aside>{marker_end}'
        content = path.read_text()
        content = re.sub(re.escape(marker_start) + r".*?" + re.escape(marker_end), "", content, flags=re.S)
        if '<main id="main">' not in content:
            raise ValueError(f"Cannot add practice pointer to {source}: expected main element missing")
        content = content.replace('<main id="main">', '<main id="main">' + callout, 1)
        path.write_text(content)
        changed.append(path)
    return changed


def build(root, page, markdown_html, pandoc, logs):
    from epics_lab.recipes import RECIPES
    root = Path(root)
    if len(RECIPES) != 41 or not set(KIT_ROUTE) <= set(RECIPES):
        raise ValueError("Expected all 41 kit profiles and every recommended route case")
    outputs = []
    for lang in ("en", "zh"):
        lab_sections, lab_pages = lab_documents(lang, root)
        guide = route_markdown(RECIPES, lab_sections, lang, root)
        guide_path = root / f"docs/content/MORE_EXAMPLES_{lang.upper()}.md"
        source_guide = re.sub(r"\]\(([^():]+\.html(?:#[^)]*)?)\)", r"](../../site/\1)", guide)
        guide_path.write_text(source_guide.rstrip() + "\n", encoding="utf-8")
        outputs.append(guide_path)
        pages = [("more-examples", "More experiments" if lang == "en" else "更多实验", guide)]
        pages += [(f"practice_{case_id}", f"{case_id} · {tr(recipe, 'title', lang)}", kit_page(case_id, recipe, lang, root)) for case_id, recipe in RECIPES.items()]
        pages += lab_pages
        for page_id, heading, markdown in pages:
            body = markdown_html(markdown, pandoc, f"{page_id}_{lang}", logs)
            target = root / f"site/{page_id}_{lang}.html"
            target.write_text(page(page_id, lang, heading, body), encoding="utf-8")
            outputs.append(target)
    reference_pages = []
    for lang in ("en", "zh"):
        reference_pages += add_practice_links(root, RECIPES, lang)
    outputs += reference_pages
    links_checked = validate_links(outputs, root)
    digest = lambda path: hashlib.sha256(path.read_bytes()).hexdigest()
    inputs = [root / name for name in ("tools/build_more_examples.py", "tools/build_docs.py", "epics_lab/recipes.py", "epics_lab/lab_models.py", "epics_lab/catalogue.py", "epics_lab/data/cases.json", "epics_lab/model.py")]
    manifest = {"release": "2026-10-25.1", "built_utc": datetime.now(timezone.utc).isoformat(),
                "scope": "new EN/ZH MD/HTML learning route, 41 kit practice pages per language, laboratory process pages and pointers in inherited .3 lesson pages",
                "generator": "tools/build_more_examples.py", "kit_profiles": list(RECIPES), "recommended_route": list(KIT_ROUTE),
                "simulation_only": True, "behavioral_validation": "Not performed by this documentation build",
                "local_links_checked": links_checked, "static_link_validation": "PASS",
                "updated_reference_pages": [str(path.relative_to(root)) for path in reference_pages],
                "inherited_exports": "Preserved .1 PDF/DOCX/TeX reference editions; not regenerated",
                "inputs": {str(path.relative_to(root)): digest(path) for path in inputs},
                "outputs": {str(path.relative_to(root)): {"sha256": digest(path), "bytes": path.stat().st_size} for path in outputs}}
    (root / "evidence/MORE_EXAMPLES_BUILD.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")
    return manifest


if __name__ == "__main__":
    import build_docs
    manifest = build(ROOT, build_docs.page, build_docs.markdown_html, shutil.which("pandoc") or "/opt/homebrew/bin/pandoc", [])
    print(f"Built {len(manifest['outputs'])} new learning documents; receipt: evidence/MORE_EXAMPLES_BUILD.json")
