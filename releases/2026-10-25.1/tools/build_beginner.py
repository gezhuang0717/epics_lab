"""Build the concise entry path; keep reference material on a separate page."""
import html
import json
from pathlib import Path
import shutil


def build(root, page, markdown_html, pandoc, logs):
    site = root / "site"
    workspace = str(root)
    style = """
.beginner-hero{padding:25px;background:#eaf5f0;border-radius:10px;margin:0 0 24px}.beginner-hero h1{margin-bottom:12px}.primary-link{display:inline-block;padding:12px 19px;background:#15566b;color:white!important;border-radius:6px;text-decoration:none;font-weight:700}.beginner-steps{counter-reset:steps;padding:0;list-style:none}.beginner-steps li{padding:15px 18px;margin:12px 0;background:#f1f6f8;border-left:4px solid #267567}.beginner-steps strong{display:block}.learning-shot{border:1px solid #c9d8df;border-radius:8px}.simple-nav{display:flex;flex-direction:column;gap:9px}.simple-nav a{padding:8px}.reference-links{margin-top:22px}.reference-links a{display:inline-block;margin:5px 12px 5px 0}
"""
    css = site / "assets/site.css"
    existing = css.read_text()
    if ".beginner-hero" not in existing:
        css.write_text(existing + style)
    example = None
    for receipt_path in sorted((root / "evidence").glob("beginner-*/receipt.json")):
        receipt = json.loads(receipt_path.read_text())
        if receipt.get("status") == "pass" and receipt.get("bundles"):
            candidate = root / receipt["bundles"][0] / "report.html"
            if candidate.resolve().is_relative_to(root) and candidate.is_file():
                example = candidate.relative_to(root).as_posix()
    for language in ("en", "zh"):
        english = language == "en"
        heading = "Your first virtual experiment" if english else "你的第一个虚拟实验"
        goal = "Make a red light show 25%, a green light show 75%, count one button press, and save the result." if english else "让红灯显示 25%、绿灯显示 75%，按一下按钮，保存这次实验。"
        action = "Begin the 10-minute lesson →" if english else "开始约 10 分钟的第一课 →"
        intro = "No board or wires are needed. Use the desktop to do the experiment; this website is the reading guide." if english else "无需板卡和接线。桌面程序用于做实验；这个网页用于读操作说明。"
        steps = (("Open the first lesson", "In Finder press Command–Shift–G, paste the folder below, then double-click Start_First_Lesson.command."), ("Follow the yellow next-step box", "Start simulation → Enable outputs → Red 25% → Green 75% → Press + release once."), ("Save one result", "Click Save my first run, then Open my result. The full saved folder path appears at the bottom.")) if english else (("打开第一课", "在访达按 Command–Shift–G，粘贴下面的目录，然后双击 Start_First_Lesson.command。"), ("按黄色提示一步一步做", "启动模拟 → 使能 → 红灯 25% → 绿灯 75% → 按一下并松开。"), ("保存一次结果", "点击“保存我的第一次运行”，然后“打开我的结果”。窗口底部显示完整保存路径。"))
        body = f'<section class="beginner-hero"><span class="tag">SIM · {"No hardware" if english else "无需实物"}</span><h1>{heading}</h1><p class="lead">{goal}</p><p>{intro}</p><a class="primary-link" href="first-steps_{language}.html">{action}</a></section>'
        body += '<ol class="beginner-steps">' + ''.join(f'<li><strong>{index}. {title}</strong>{text}</li>' for index, (title, text) in enumerate(steps, 1)) + '</ol>'
        body += f'<p>{"Folder on this Mac:" if english else "这台 Mac 上的目录："}</p><pre><code>{html.escape(workspace)}</code></pre>'
        body += f'<p>{"Already have the folder open? Double-click Start_First_Lesson.command. A browser link cannot start the desktop for you." if english else "已经打开该文件夹？直接双击 Start_First_Lesson.command。网页链接不能替你启动桌面程序。"}</p>'
        if example:
            body += f'<p><a href="../{html.escape(example, quote=True)}">{"See a completed example result" if english else "先看一个已完成的结果示例"}</a> — {"from the programmatic lesson check; your run saves separately." if english else "来自程序化课程检查；你的运行会另行保存。"}</p>'
        if (site / "assets/first-lesson.png").exists():
            body += f'<h2>{"This is what you will see" if english else "你将看到这样的界面"}</h2><img class="learning-shot" src="assets/first-lesson.png" alt="{heading}">'
        body += f'<h2>{"Continue with more experiments" if english else "继续做更多实验"}</h2><p><a class="primary-link" href="more-examples_{language}.html">{"Choose your next experiment →" if english else "选择下一个实验 →"}</a></p>'
        body += ("<p>Double-click <code>Start_Kit_Examples.command</code> for named kit controls. Try potentiometer case 15: raw 64 → 192, fraction about 0.25 → 0.75. Double-click <code>Start_Lab_Controls.command</code> for vacuum/gas, a DC supply or temperature control. Stop the current simulation before starting the other panel.</p>" if english else "<p>双击 <code>Start_Kit_Examples.command</code> 打开有名称的套件控件。试做电位器案例 15：原始值 64 → 192，比例约 0.25 → 0.75。双击 <code>Start_Lab_Controls.command</code> 学习真空/气路、直流电源或温控。启动另一个面板前，先停止当前模拟。</p>")
        body += f'<h2>{"What to read, and when" if english else "应该读什么、什么时候读"}</h2><ol><li><a href="first-steps_{language}.html">{"First: do this one lesson" if english else "首先：做完这一课"}</a></li><li><a href="first-steps_{language}.html#after-first-result">{"Then: learn what PV, IOC and ACK mean" if english else "然后：了解 PV、IOC 和 ACK"}</a></li><li><a href="more-examples_{language}.html">{"Next: named controls and worked examples" if english else "下一步：有名称的控件与完整示例"}</a></li></ol>'
        body += f'<details><summary>{"Reference material for later" if english else "之后再查的参考资料"}</summary><div class="reference-links"><a href="handbook_{language}.html">{"Full handbook" if english else "完整参考手册"}</a><a href="pv_{language}.html">PV</a><a href="connections_{language}.html">{"Connections" if english else "连接接线"}</a><a href="downloads_{language}.html">{"Downloads" if english else "下载"}</a></div><p>{"The inherited long handbook/export edition is 2026-10-23.1. The first-lesson and more-experiments guides describe the current .3 controls." if english else "沿用的长篇手册与导出文件属于 2026-10-23.1；入门和更多实验指南对应当前 .3 操作界面。"}</p></details>'
        if (site / f"studio-setup_{language}.html").exists():
            studio_heading = "Run a complete laboratory experiment" if english else "运行一个完整实验室实验"
            studio_body = f'<section class="beginner-hero"><span class="tag">EPICS LABORATORY STUDIO · SIM</span><h1>{studio_heading}</h1><p class="lead">{"Sweep voltage and current, study a vacuum cycle, or measure a temperature response in the simulator." if english else "在模拟器中扫描电压与电流、研究真空循环，或观察温度响应。"}</p><p>{"Open this folder in Finder and double-click Start_Lab_Studio.command. Then Start simulation → Enable outputs → Run experiment → Open report." if english else "在访达打开下面目录，双击 Start_Lab_Studio.command。然后启动模拟 → 使能输出 → 运行实验 → 打开报告。"}</p><pre><code>{html.escape(workspace)}</code></pre><a class="primary-link" href="studio-setup_{language}.html">{"Build, set up and run step by step →" if english else "逐步搭建、安装并运行 →"}</a></section>'
            if (site / "assets/studio-current.png").exists():
                studio_body += f'<img class="learning-shot" src="assets/studio-current.png" alt="EPICS Laboratory Studio">'
            body = studio_body + f'<details><summary>{"LED and button foundations" if english else "从 LED 与按钮基础课开始"}</summary>' + body + '</details>'
            heading = studio_heading
        (site / f"home_{language}.html").write_text(page("home", language, heading, body))
        markdown_path = root / f"docs/content/FIRST_STEPS_{language.upper()}.md"
        markdown = markdown_path.read_text()
        marker = "## Only now:" if english else "## 做完以后，再理解"
        if marker in markdown:
            markdown = markdown.replace(marker, '<span id="after-first-result"></span>\n\n' + marker, 1)
        else:
            markdown += '\n<span id="after-first-result"></span>\n'
        content = markdown_html(markdown, pandoc, f"first_steps_{language}", logs)
        title = "L001 · First lesson, step by step" if english else "L001 · 第一步到第一次结果"
        content += f'<p><a href="../docs/content/FIRST_STEPS_{language.upper()}.md">{"Editable guide" if english else "可编辑指南"}</a></p>'
        (site / f"first-steps_{language}.html").write_text(page("first-steps", language, title, content))
        core = (root / f"docs/content/HANDBOOK_{language.upper()}.md").read_text()
        reference = f'<p><a href="first-steps_{language}.html">{action}</a></p>' + markdown_html(core, pandoc, f"reference_{language}", logs)
        (site / f"handbook_{language}.html").write_text(page("handbook", language, "Reference / 参考", reference))
    (site / "index.html").write_text('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Start one EPICS experiment</title><link rel="stylesheet" href="assets/site.css"></head><body><main><h1>Start one virtual experiment / 开始一个虚拟实验</h1><p>LED → button → saved result / 灯光 → 按键 → 保存结果</p><p><a class="primary-link" href="home_en.html">Start in English →</a></p><p><a class="primary-link" href="home_zh.html">中文从这里开始 →</a></p></main></body></html>')
    outputs = [site / name for language in ("en", "zh") for name in (f"home_{language}.html", f"first-steps_{language}.html", f"handbook_{language}.html")]
    import hashlib
    manifest = {"release": "2026-10-25.1", "scope": "beginner_entry_and_combined_L001", "generator": "tools/build_beginner.py", "outputs": {str(path.relative_to(root)): hashlib.sha256(path.read_bytes()).hexdigest() for path in outputs}}
    (root / "evidence/BEGINNER_BUILD.json").write_text(json.dumps(manifest, indent=2) + "\n")
    parent_manifest = root / "docs/BUILD_MANIFEST.json"
    if parent_manifest.exists():
        parent = json.loads(parent_manifest.read_text())
        inputs = {item["path"] for item in parent["inputs"]}
        inputs.update({"tools/build_beginner.py", "epics_lab/ui.py", "docs/content/FIRST_STEPS_EN.md", "docs/content/FIRST_STEPS_ZH.md"})
        parent["inputs"] = [{"path": name, "sha256": hashlib.sha256((root / name).read_bytes()).hexdigest()} for name in sorted(inputs)]
        output_paths = {item["path"] for item in parent["outputs"]}
        output_paths.update(str(path.relative_to(root)) for path in site.rglob("*") if path.is_file() and not path.name.startswith("._"))
        parent["outputs"] = [{"path": name, "bytes": (root / name).stat().st_size, "sha256": hashlib.sha256((root / name).read_bytes()).hexdigest()} for name in sorted(output_paths)]
        parent["beginner_update"] = "Short entry/combined L001 rebuilt; inherited .1 long export bytes retained as reference editions."
        parent_manifest.write_text(json.dumps(parent, indent=2) + "\n")


if __name__ == "__main__":
    import build_docs
    root = Path(__file__).resolve().parents[1]
    (root / "docs/build_logs").mkdir(exist_ok=True)
    logs = []
    pandoc = shutil.which("pandoc") or "/opt/homebrew/bin/pandoc"
    build(root, build_docs.page, build_docs.markdown_html, pandoc, logs)
    print("Built beginner home, combined L001 and separate reference pages in EN/ZH")
