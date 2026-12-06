"""Build the separate Studio setup manuals without changing earlier handbooks.

Authoring uses installed Pandoc/XeLaTeX and the resolved Codex workspace runtime.
Rendering is optional and writes only under evidence/studio-manuals.
"""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import hashlib
import html
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
BUNDLE = Path("/Users/zhuang/.cache/codex-runtimes/codex-primary-runtime/dependencies")
PYTHON = BUNDLE / "python/bin/python3"
NODE = BUNDLE / "node/bin/node"
PANDOC = Path(shutil.which("pandoc") or "/usr/local/bin/pandoc")
LATEX_HELPER = Path("/Users/zhuang/.codex/plugins/cache/openai-bundled/latex/0.2.8/scripts/compile_latex.py")
PREVIOUS = ROOT.parent / "2026-10-23.1"
QA = ROOT / "evidence/studio-manuals"
EXPORTS = ROOT / "docs/exports"


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def require_space():
    free = shutil.disk_usage(ROOT).free
    if free < 4 * 2**30:
        raise RuntimeError("Preserve the project reserve of 4 GiB before building or rendering")
    return free


def run(command, name, cwd=ROOT, env=None):
    require_space()
    (QA / "logs").mkdir(parents=True, exist_ok=True)
    result = subprocess.run(list(map(str, command)), cwd=cwd, env=env, text=True, capture_output=True)
    log = QA / "logs" / (name + ".log")
    log.write_text("$ " + " ".join(map(str, command)) + "\n\n" + result.stdout + result.stderr)
    if result.returncode:
        raise RuntimeError(f"{name} failed; see {log.relative_to(ROOT)}")
    return result.stdout


def table(headers, rows):
    clean = lambda item: str(item).replace("|", "\\|").replace("\n", " ")
    return "\n".join(["| " + " | ".join(map(clean, headers)) + " |", "| " + " | ".join("---" for _ in headers) + " |", *("| " + " | ".join(map(clean, row)) + " |" for row in rows)])


def renderer_environment():
    tools = QA / "tools"
    tools.mkdir(parents=True, exist_ok=True)
    renderer = tools / "render_docx_project.py"
    shutil.copyfile(PREVIOUS / "evidence/tools/render_docx_project.py", renderer)
    fontconfig = (PREVIOUS / "evidence/tools/fonts.conf").read_text()
    fontconfig = fontconfig.replace(str(PREVIOUS / "evidence/xdg-cache/fontconfig"), str(QA / "cache/fontconfig"))
    (tools / "fonts.conf").write_text(fontconfig)
    for name in ("tmp", "cache/fontconfig", "xdg-config"):
        (QA / name).mkdir(parents=True, exist_ok=True)
    env = dict(os.environ)
    env.update(FONTCONFIG_FILE=str(tools / "fonts.conf"), TMPDIR=str(QA / "tmp"), TMP=str(QA / "tmp"), TEMP=str(QA / "tmp"), XDG_CONFIG_HOME=str(QA / "xdg-config"), XDG_CACHE_HOME=str(QA / "cache"), PYTHONDONTWRITEBYTECODE="1")
    env["PATH"] = str(BUNDLE / "bin/override") + os.pathsep + env.get("PATH", "")
    return renderer, env


def diagrams(language, env):
    en = language == "en"
    folder = ROOT / "docs/diagrams"
    folder.mkdir(exist_ok=True)
    diagrams = []
    for kind in ("software", "flow"):
        if kind == "software":
            labels = (["Studio desktop", "Bounded command queue", "Local CA IOC", "Synthetic process models", "Saved experiment folder"] if en else ["Studio 桌面", "有界命令队列", "本机 CA IOC", "合成过程模型", "实验保存目录"])
            sublabels = (["Projects and manual controls", "Explicit enable and priority STOP", "127.0.0.1 ports 6074 and 6075", "Vacuum  Supply  Thermal", "JSONL  CSV  SVG  HTML  hashes"] if en else ["项目与手动控制", "明确使能与优先 STOP", "127.0.0.1 端口 6074 和 6075", "真空  电源  温控", "JSONL  CSV  SVG  HTML  哈希"])
        else:
            labels = (["Select project and profile", "Start and inspect SIM state", "Enable and run experiment", "Observe phases and checks", "Save report and STOP all"] if en else ["选择项目与运行档", "启动并检查 SIM 状态", "使能并运行实验", "观察阶段与判据", "保存报告并全部停止"])
            sublabels = (["Quick preview or full experiment", "Connected and fresh source values", "No automatic hardware selection", "PVs  units  expected model behavior", "Reopen as a read only record"] if en else ["快速预览或完整实验", "已连接且来源值新鲜", "不会自动选择实物", "PV  单位  预期模型行为", "以只读记录重开"])
        boxes = []
        for i, (label, sublabel) in enumerate(zip(labels, sublabels)):
            y = 20 + i * 102
            boxes.append(f'<rect x="40" y="{y}" width="700" height="78" rx="8" fill="#f7f9fa" stroke="#9daeb5"/><text x="62" y="{y+31}" font-size="23" font-weight="600">{html.escape(label)}</text><text x="62" y="{y+58}" font-size="17">{html.escape(sublabel)}</text>')
            if i < 4:
                boxes.append(f'<path d="M390 {y+78}v24" stroke="#476b78" stroke-width="2" marker-end="url(#arrow)"/>')
        svg = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 780 535"><defs><marker id="arrow" markerWidth="8" markerHeight="8" refX="5" refY="3" orient="auto"><path d="M0 0L6 3L0 6" fill="none" stroke="#476b78"/></marker></defs><rect width="780" height="535" fill="white"/><g font-family="Arial,Songti SC,sans-serif" fill="#132b36">' + "".join(boxes) + "</g></svg>"
        path = folder / f"studio-{kind}_{language}.svg"
        path.write_text(svg)
        png = path.with_suffix(".png")
        sharp = BUNDLE / "node/node_modules/sharp"
        js = "const sharp=require(process.argv[1]);sharp(process.argv[2],{density:180}).png().toFile(process.argv[3]).catch(e=>{process.stderr.write(String(e));process.exit(1)});"
        run([NODE, "-e", js, sharp, path, png], f"diagram-{kind}-{language}", env=env)
        diagrams += [path, png]
    return diagrams


def project_sections(language):
    from epics_lab.projects import PROJECTS
    from epics_lab.lab_models import SPECS
    en = language == "en"
    sections = []
    for identity, project in PROJECTS.items():
        family = project["family"]
        spec = SPECS[family]
        title = re.sub(r"[,:：，]", " ", project[f"title_{language}"])
        content = f"## {title}\n\n{project[f'purpose_{language}']}\n\n"
        quick = project["profiles"]["QUICK"]["nominal_hold_s"]
        full = project["profiles"]["FULL"]["nominal_hold_s"]
        if en:
            content += f"Select project **{project['title_en']}** and the required profile. Project ID is `{identity}`; family is `{family}`. Nominal holds total **QUICK {quick:g} s / FULL {full:g} s**, plus acknowledgements, settling and final STOP confirmation.\n\n**Initial state.** {project['initial_conditions_en']}\n\n1. Start the simulation and select this project/profile. Confirm connected, fresh SIM data and its initial condition.\n2. Click **Enable outputs → Run experiment**. The project never enables outputs on your behalf. It sends each phase's settings, waits for acknowledgement and records unique source samples.\n3. Observe the phases below without changing manual controls. Compare the curve, units, phase state and numerical observations.\n4. A terminal **COMPLETED** state requires disabled outputs and a new STOP acknowledgement. A fault/cancel enters **STOPPING**, then **FAILED** or **CANCELLED** after confirmation. Save the actual terminal or partial state.\n5. Click **Save experiment → Open report** and find this project's phase table, CSV, SVG and integrity manifest.\n\n"
        else:
            content += f"选择项目 **{project['title_zh']}** 与所需运行档。项目 ID 为 `{identity}`，设备族为 `{family}`。标称保持时间总计 **QUICK {quick:g} s / FULL {full:g} s**，另加确认、稳定与最终 STOP 确认时间。\n\n**初始状态。** {project['initial_conditions_zh']}\n\n1. 启动模拟并选择此项目和运行档，确认 SIM 已连接、数据新鲜且满足初始条件。\n2. 点击 **Enable outputs 使能输出 → Run experiment 运行实验**。项目不会代替你使能，而是逐阶段发送参数、等待确认并记录独立来源样本。\n3. 不改手动控制，观察下列阶段，比较曲线、单位、阶段状态和数值。\n4. 终态 **COMPLETED** 要求输出禁用且有新的 STOP 确认。故障或取消先进入 **STOPPING**，确认后变为 **FAILED** 或 **CANCELLED**，保存实际终态或部分状态。\n5. 点击 **Save experiment 保存实验 → Open report 打开报告**，查找本项目阶段表、CSV、SVG 与完整性清单。\n\n"
        rows = []
        for index, phase in enumerate(project["phases"], 1):
            settings = "; ".join(f"`{suffix}`={value:g} {spec[suffix]['unit']}" for suffix, value in phase["commands"].items())
            rows.append([f"{index} {phase[f'title_{language}']}", settings, f"{phase['hold_s']['QUICK']:g} / {phase['hold_s']['FULL']:g}"])
        content += table(["Phase" if en else "阶段", "Named PV suffix and request" if en else "PV 后缀与请求值", "Hold QUICK FULL in s" if en else "QUICK FULL 保持秒数"], rows) + "\n\n"
        content += project[f"expected_{language}"] + "\n\n"
        content += ("PV prefix is " if en else "PV 前缀为 ") + f"`TRAIN:SIM:LAB:{family}:`. "
        content += ("The following suffixes are the recorded observables.\n\n" if en else "以下后缀是记录的观察量。\n\n")
        content += table(["Observation" if en else "观察量", "PV suffix" if en else "PV 后缀", "Unit" if en else "单位"], [[o[f"label_{language}"], f"`{o['suffix']}`", o["unit"] or "1"] for o in project["observables"]]) + "\n\n"
        if identity == "vacuum_cycle":
            content += ("The pressure model has a 1 s time constant. With pump on, the base equilibrium is $10^{-6}$ mbar. Valve state $v$ is 0 or 1; $F$ is flow in sccm and $L$ is the added leak pressure in mbar.\n\n" if en else "压强模型时间常数为 1 s。泵开启时基础平衡值为 $10^{-6}$ mbar；阀状态 $v$ 为 0 或 1，$F$ 为 sccm 流量，$L$ 为 mbar 附加漏气压强。\n\n")
            content += "$$P(t)=P_{\\infty}+[P(0)-P_{\\infty}]e^{-t/\\tau},\\qquad P_{\\infty}=P_{\\mathrm{base}}+10^{-3}Fv+L.$ $\n\n".replace("$ $", "$$")
        elif identity == "supply_sweep":
            content += ("Supply plateaus use actual samples after the ramp settles within 0.03 V and 0.003 A of the calculated target for 0.4 s. Then the phase holds for QUICK 1 s or FULL 3 s and collects at least three unique source samples. Thus nine one-second QUICK holds do not imply a nine-second total run.\n\n" if en else "电源平台使用实际采样：斜坡后电压、电流分别在目标 0.03 V、0.003 A 范围内保持 0.4 s，然后 QUICK 保持 1 s 或 FULL 保持 3 s，并记录至少三个独立来源样本。因此九个一秒保持不表示总运行只有九秒。\n\n")
            content += "$$V_{\\mathrm{target}}=\\min(V_{\\mathrm{set}},I_{\\mathrm{limit}}R),\\qquad I=V/R,\\qquad P=VI,\\qquad |\\Delta V|\\le r\\Delta t.$$\n\n"
            content += ("For 10 ohm at 0.4 A, the clamp is 4 V and 1.6 W. At 0.8 A it becomes 8 V and 6.4 W. These are calculated model expectations; the report's plateau means are obtained from samples. CV/CC indicate model regulation, not verification of a physical supply.\n\n" if en else "10 ohm、0.4 A 时钳位为 4 V、1.6 W，升至 0.8 A 后为 8 V、6.4 W。这是计算模型预期；报告平台均值来自样本。CV/CC 是模型调节状态，不是实物电源验证。\n\n")
        else:
            content += ("Start a new model near 22 degC. The plant only heats; a lower setpoint uses passive cooling. With heater effort $u$ in percent and disturbance $d$ in degC/s, the continuous model represented by the exact discrete update is\n\n" if en else "从约 22 degC 的新模型开始。该过程只加热，降低设定值依赖被动冷却。加热量 $u$ 以百分比计，扰动 $d$ 以 degC/s 计，其精确离散更新所代表的连续模型为\n\n")
            content += "$$\\frac{dT}{dt}=-\\frac{T-22}{25}+2\\frac{u}{100}+d,\\qquad u=\\operatorname{clip}(K_p(SP-T)+J,0,100).$$\n\n"
            content += ("PI integral $J$ updates only when unsaturated or when the error drives inward, with bounds 0 to 100 percent. At equilibrium $u=2(T-22)-50d$ percent: 40 degC needs 36%; adding $d=-0.3$ needs 51%, a 15 percentage-point increase; 30 degC needs 16%. QUICK's transient trace is not an equilibrium test.\n\n" if en else "PI 积分 $J$ 仅在未饱和或误差指向内部时更新，并限制为 0 到 100%。平衡时 $u=2(T-22)-50d$ 百分比：40 degC 需要 36%，加入 $d=-0.3$ 后需要 51%，增加 15 个百分点；30 degC 需要 16%。QUICK 的瞬态曲线不构成平衡测试。\n\n")
        content += project["model"][f"assumptions_{language}"] + "\n\n" + project[f"evidence_boundary_{language}"] + "\n"
        sections.append(content)
    return "\n\n".join(sections)


def source_markdown(language):
    path = ROOT / f"docs/content/STUDIO_SETUP_{language.upper()}.md"
    text = path.read_text()
    generated = project_sections(language)
    text = re.sub(r"<!-- PROJECTS BEGIN -->.*?<!-- PROJECTS END -->", lambda _: "<!-- PROJECTS BEGIN -->\n\n" + generated + "\n\n<!-- PROJECTS END -->", text, flags=re.S)
    path.write_text(text)
    return path, text


def style_docx(path):
    from docx import Document
    from docx.shared import Inches, Pt, RGBColor
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    document = Document(path)
    if document.paragraphs:
        document.paragraphs[0].style = document.styles["Title"]
    for section in document.sections:
        section.page_width, section.page_height = Inches(8.5), Inches(11)
        section.top_margin = section.bottom_margin = Inches(.78)
        section.left_margin = section.right_margin = Inches(.82)
    for style in document.styles:
        if style.type != 1 and style.type != 2:
            continue
        style.font.name = "Arial"
        style.font.color.rgb = RGBColor(0, 0, 0)
        style.element.get_or_add_rPr().get_or_add_rFonts().set(qn("w:eastAsia"), "Songti SC")
        for color in style.element.xpath('.//w:color'):
            for attr in ("themeColor", "themeTint", "themeShade"):
                color.attrib.pop(qn("w:" + attr), None)
        for border in style.element.xpath('.//w:pBdr'):
            border.getparent().remove(border)
    document.styles["Normal"].font.size = Pt(11)
    document.styles["Normal"].paragraph_format.space_after = Pt(6)
    document.styles["Normal"].paragraph_format.line_spacing = 1.08
    document.styles["Title"].font.size = Pt(24)
    for level, size in ((1, 17), (2, 13), (3, 11)):
        heading = next(style for style in document.styles if style.style_id == f"Heading{level}")
        heading.font.size = Pt(size)
        heading.paragraph_format.keep_with_next = True
    for style_name in ("Source Code", "Verbatim Char"):
        if style_name in document.styles:
            document.styles[style_name].font.name = "Courier New"
            document.styles[style_name].font.size = Pt(9)
    for grid in document.tables:
        grid.autofit = True
        pr = grid._tbl.tblPr
        borders = OxmlElement("w:tblBorders")
        for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
            item = OxmlElement("w:" + edge)
            for attr, value in (("val", "single"), ("sz", "4"), ("color", "D9D9D9")):
                item.set(qn("w:" + attr), value)
            borders.append(item)
        pr.append(borders)
        for ri, row in enumerate(grid.rows):
            trpr = row._tr.get_or_add_trPr()
            trpr.append(OxmlElement("w:cantSplit"))
            if ri == 0:
                trpr.append(OxmlElement("w:tblHeader"))
            for cell in row.cells:
                cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
                props = cell._tc.get_or_add_tcPr()
                shading = OxmlElement("w:shd"); shading.set(qn("w:fill"), "EAF0F3" if ri == 0 else "FFFFFF")
                props.append(shading)
                margins = OxmlElement("w:tcMar")
                for side in ("top", "bottom", "left", "right"):
                    m = OxmlElement("w:" + side); m.set(qn("w:w"), "90"); m.set(qn("w:type"), "dxa"); margins.append(m)
                props.append(margins)
                for paragraph in cell.paragraphs:
                    paragraph.paragraph_format.space_after = Pt(3)
                    for run_ in paragraph.runs:
                        run_.font.size = Pt(9.5)
    document.save(path)


def render_exports(language, env, renderer, dpi):
    from PIL import Image, ImageDraw
    outputs = []
    for kind in ("pdf", "docx"):
        base = EXPORTS / f"STUDIO_SETUP_{language.upper()}"
        folder = QA / f"{kind}-{language}"
        folder.mkdir(exist_ok=True)
        if kind == "docx":
            run([PYTHON, "-B", renderer, base.with_suffix(".docx"), "--output_dir", folder, "--dpi", dpi, "--emit_pdf"], f"render-docx-{language}", env=env)
        else:
            run([BUNDLE / "bin/override/pdftoppm", "-png", "-r", dpi, base.with_suffix(".pdf"), folder / "page"], f"render-pdf-{language}", env=env)
        pages = sorted(folder.glob("page-*.png"), key=lambda p: int(re.search(r"(\d+)\.png$", p.name).group(1)))
        if not pages:
            raise RuntimeError("No page images generated")
        for start in range(0, len(pages), 6):
            sheet = Image.new("RGB", (1260, 1700), "#d9dfe3")
            draw = ImageDraw.Draw(sheet)
            for index, page in enumerate(pages[start:start+6]):
                with Image.open(page) as picture:
                    picture.thumbnail((400, 795))
                    x, y = 10 + (index % 3) * 420, 35 + (index // 3) * 835
                    sheet.paste(picture, (x, y))
                    draw.text((x, y - 22), f"{kind.upper()} {language.upper()} {page.name}", fill="black")
            target = folder / f"contact-{start//6+1:02d}.jpg"
            sheet.save(target, quality=88)
            outputs.append(target)
        outputs += pages
    return outputs


def build(languages=("en", "zh"), formats=("md", "html", "tex", "pdf", "docx"), render=False, dpi=96):
    require_space()
    QA.mkdir(parents=True, exist_ok=True)
    EXPORTS.mkdir(exist_ok=True)
    renderer, env = renderer_environment()
    outputs = []
    for language in languages:
        outputs += diagrams(language, env)
        source, text = source_markdown(language)
        base = EXPORTS / f"STUDIO_SETUP_{language.upper()}"
        shutil.copyfile(source, base.with_suffix(".md"))
        outputs += [source, base.with_suffix(".md")]
        common = [PANDOC, source, "--from=markdown", "--standalone", "--resource-path=" + str(source.parent), "--metadata=lang:" + ("en-US" if language == "en" else "zh-CN")]
        if "html" in formats:
            run(common + ["--to=html5", "--mathml", "--toc", "--toc-depth=2", "-o", base.with_suffix(".html")], f"html-{language}", env=env)
            html_text = base.with_suffix(".html").read_text()
            html_text = html_text.replace("</head>", '<style>body{max-width:950px;margin:2rem auto;padding:1rem;font:17px/1.65 Arial,"Songti SC",sans-serif;color:#142c36}img{max-width:100%;height:auto}pre{white-space:pre-wrap;overflow-wrap:anywhere;background:#f5f7f8;padding:1rem}table{border-collapse:collapse;width:100%;display:block;overflow:auto}th,td{border:1px solid #d9d9d9;padding:8px;text-align:left;vertical-align:top}h1,h2,h3{color:black}a{color:#15566b}</style></head>')
            base.with_suffix(".html").write_text(html_text)
            site = ROOT / f"site/studio-setup_{language}.html"
            site.write_text(html_text.replace("../diagrams/", "../docs/diagrams/").replace("../../site/", ""))
            outputs += [base.with_suffix(".html"), site]
        if "docx" in formats:
            run(common + ["--to=docx", "-o", base.with_suffix(".docx")], f"docx-{language}", env=env)
            style_docx(base.with_suffix(".docx"))
            outputs.append(base.with_suffix(".docx"))
        if "tex" in formats or "pdf" in formats:
            run(common + ["--to=latex", "-V", "documentclass=article", "-V", "fontsize=11pt", "-V", "papersize=letter", "-V", "geometry:margin=0.82in", "-V", "mainfont=Arial", "-V", "monofont=Courier New", "-V", "CJKmainfont=Songti SC", "-V", "colorlinks=false", "-o", base.with_suffix(".tex")], f"tex-{language}", env=env)
            tex = base.with_suffix(".tex").read_text()
            wrapping = r"\usepackage{fvextra}\usepackage{seqsplit}\usepackage{float}\AtBeginDocument{\raggedright}\fvset{breaklines=true,breakanywhere=true,fontsize=\small}\RecustomVerbatimEnvironment{Highlighting}{Verbatim}{commandchars=\\\{\},breaklines=true,breakanywhere=true,fontsize=\small}"
            tex = tex.replace(r"\begin{document}", wrapping + "\n" + r"\begin{document}")
            tex = tex.replace(r"\begin{figure}", r"\begin{figure}[H]")
            tex = re.sub(r"\\texttt\{([^{}]{18,})\}", lambda m: r"\texttt{\seqsplit{" + m.group(1) + "}}", tex)
            base.with_suffix(".tex").write_text(tex)
            outputs.append(base.with_suffix(".tex"))
        if "pdf" in formats:
            run([PYTHON, "-B", LATEX_HELPER, base.with_suffix(".tex"), "--compiler", "texlive", "--engine", "xelatex", "--output-directory", EXPORTS, "--json"], f"pdf-{language}", env=env)
            outputs.append(base.with_suffix(".pdf"))
        if render:
            outputs += render_exports(language, env, renderer, dpi)
    inputs = [ROOT / "tools/build_studio_manuals.py", ROOT / "epics_lab/projects.py", ROOT / "epics_lab/lab_models.py", ROOT / "requirements.lock"]
    inputs += [ROOT / f"docs/content/STUDIO_SETUP_{language.upper()}.md" for language in languages]
    inputs += [ROOT / name for name in ("epics_lab/studio.py", "Start_Lab_Studio.command") if (ROOT / name).exists()]
    receipt = {"created_utc": datetime.now(timezone.utc).isoformat(), "release": "2026-10-23.3", "generator": "tools/build_studio_manuals.py", "languages": list(languages), "formats": list(formats), "rendered": render, "dpi": dpi if render else None, "visual_acceptance": "PENDING explicit review of the latest rendered page bytes", "physical_acceptance": "UNVERIFIED", "inputs": {str(path.relative_to(ROOT)): digest(path) for path in inputs}, "outputs": {str(path.relative_to(ROOT)): {"sha256": digest(path), "bytes": path.stat().st_size} for path in outputs}}
    (QA / "BUILD.json").write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"outputs": len(outputs), "rendered": render, "receipt": "evidence/studio-manuals/BUILD.json"}))
    return receipt


if __name__ == "__main__":
    # Distinct venv paths can resolve to the same base binary while exposing
    # different packages; compare the selected runtime path, not that symlink.
    if Path(sys.executable).absolute() != PYTHON.absolute():
        if not PYTHON.is_file():
            raise RuntimeError("Configured Codex document runtime is unavailable; preserve the Markdown source")
        os.execv(str(PYTHON), [str(PYTHON), "-B", str(Path(__file__).resolve()), *sys.argv[1:]])
    parser = argparse.ArgumentParser()
    parser.add_argument("--languages", default="en,zh")
    parser.add_argument("--formats", default="md,html,tex,pdf,docx")
    parser.add_argument("--render", action="store_true")
    parser.add_argument("--dpi", type=int, default=96)
    args = parser.parse_args()
    build(tuple(args.languages.split(",")), tuple(args.formats.split(",")), args.render, args.dpi)
