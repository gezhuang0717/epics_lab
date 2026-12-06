"""Export the bilingual manual catalogue with installed document tools.

Each edition owns its outputs and receipt, so disjoint --ids batches may run
concurrently. Rendering produces evidence; visual acceptance is recorded only
after a reviewer has inspected the latest page images.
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
from urllib.parse import unquote, urlsplit
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
BUNDLE = Path("/Users/zhuang/.cache/codex-runtimes/codex-primary-runtime/dependencies")
PYTHON = BUNDLE / "python/bin/python3"
NODE = BUNDLE / "node/bin/node"
OVERRIDE = BUNDLE / "bin/override"
PANDOC = Path(shutil.which("pandoc") or "/usr/local/bin/pandoc")
LATEX_HELPER = Path("/Users/zhuang/.codex/plugins/cache/openai-bundled/latex/0.2.8/scripts/compile_latex.py")
PREVIOUS = ROOT.parent / "2026-10-23.1"
QA = ROOT / "evidence/manual-library"
EXPORTS = ROOT / "manuals/exports"
FORMATS = ("md", "html", "tex", "pdf", "docx")
CSS = """body{max-width:950px;margin:2rem auto;padding:1rem;color:#182931;background:white;font:17px/1.65 'Times New Roman','Songti SC',serif}h1,h2,h3,h4{color:black;line-height:1.3}h1{font-size:2rem}a{color:#15566b}img,svg{max-width:100%;height:auto}pre{white-space:pre-wrap;overflow-wrap:anywhere;padding:1rem;background:#f4f6f7}code{overflow-wrap:anywhere;font-size:.88em}table{border-collapse:collapse;width:100%;display:block;overflow:auto;font-size:.9em}th,td{border:1px solid #ccd5d9;padding:.45rem;text-align:left;vertical-align:top}th{background:#edf2f4}nav{padding:1rem;background:#f7f9fa}@media print{body{max-width:none;margin:0;font-size:11pt}nav{break-after:page}table{display:table}a{color:inherit}pre{white-space:pre-wrap}}"""
PAPER_FILTER = r"""local function widths(t)
  local scores = {}
  for i=1,#t.colspecs do scores[i]=1 end
  local function rows(rs)
    for _,row in ipairs(rs) do
      for i,cell in ipairs(row.cells) do
        scores[i]=math.max(scores[i],math.min(400,utf8.len(pandoc.utils.stringify(cell.contents))))
      end
    end
  end
  rows(t.head.rows); rows(t.foot.rows)
  for _,body in ipairs(t.bodies) do rows(body.head); rows(body.body) end
  local total=0
  for i,n in ipairs(scores) do scores[i]=n^0.6; total=total+scores[i] end
  local minimum=math.min(0.08,0.5/#scores)
  for i,n in ipairs(scores) do t.colspecs[i][2]=minimum+(1-minimum*#scores)*n/total end
  return t
end
local escapes={['\\']='\\textbackslash{}',['{']='\\{',['}']='\\}',['$']='\\$',['&']='\\&',['#']='\\#',['_']='\\_',['%']='\\%',['~']='\\textasciitilde{}',['^']='\\textasciicircum{}'}
local function wrap(el)
  if not FORMAT:match('latex') or utf8.len(el.text)<15 then return nil end
  for _,code in utf8.codes(el.text) do if code>=0x3400 and code<=0x9fff then return nil end end
  local safe=el.text:gsub('.',function(c) return escapes[c] or c end)
  return pandoc.RawInline('latex','\\seqsplit{'..safe..'}')
end
local function paragraph(el) return el:walk({Str=wrap}) end
return {{Table=widths},{Para=paragraph,Plain=paragraph}}
"""


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def require_space():
    free = shutil.disk_usage(ROOT).free
    if free < 4 * 2**30:
        raise RuntimeError("Preserve the 4 GiB project free-space reserve")
    return free


def local_path(path):
    resolved = Path(path).resolve()
    if not resolved.is_relative_to(ROOT.resolve()):
        raise ValueError(f"Manual dependency is outside this release: {path}")
    return resolved


def run(command, log, env, cwd=ROOT):
    require_space()
    log.parent.mkdir(parents=True, exist_ok=True)
    result = subprocess.run(list(map(str, command)), cwd=cwd, env=env, text=True, capture_output=True)
    log.write_text("$ " + " ".join(map(str, command)) + "\n\n" + result.stdout + result.stderr)
    if result.returncode:
        raise RuntimeError(f"Command failed; see {log.relative_to(ROOT)}")
    return result.stdout


def environment(folder):
    folder.mkdir(parents=True, exist_ok=True)
    tools = folder / "tools"
    tools.mkdir(exist_ok=True)
    renderer = tools / "render_docx_project.py"
    shutil.copyfile(PREVIOUS / "evidence/tools/render_docx_project.py", renderer)
    fontconfig = (PREVIOUS / "evidence/tools/fonts.conf").read_text()
    fontconfig = re.sub(r"<cachedir>.*?</cachedir>", f"<cachedir>{QA / 'cache/fontconfig'}</cachedir>", fontconfig)
    (tools / "fonts.conf").write_text(fontconfig)
    for name in ("tmp", "cache/fontconfig", "config"):
        (folder / name).mkdir(parents=True, exist_ok=True)
    (QA / "cache/fontconfig").mkdir(parents=True, exist_ok=True)
    env = dict(os.environ)
    env.update(FONTCONFIG_FILE=str(tools / "fonts.conf"), TMPDIR=str(folder / "tmp"), TMP=str(folder / "tmp"), TEMP=str(folder / "tmp"), XDG_CONFIG_HOME=str(folder / "config"), XDG_CACHE_HOME=str(folder / "cache"), PYTHONDONTWRITEBYTECODE="1")
    env["PATH"] = str(OVERRIDE) + os.pathsep + env.get("PATH", "")
    if not (OVERRIDE / "soffice").is_file():
        raise RuntimeError("Bundled LibreOffice is unavailable; do not use desktop LibreOffice")
    return renderer, env


def prepare(source, text, target_format, records, folder, env):
    """Rebase local links while preserving the exact visible protocol tokens."""
    manual_sources = {local_path(ROOT / row[f"source_{lang}"]): f"{row['id']}_{lang.upper()}" for row in records for lang in ("en", "zh")}
    linked_inputs = {}

    def replace(match):
        image, label, destination = match.groups()
        if destination.startswith("<") and destination.endswith(">"):
            destination = destination[1:-1]
        parsed = urlsplit(destination)
        if parsed.scheme or parsed.netloc or not parsed.path:
            return match.group(0)
        dependency = local_path(source.parent / unquote(parsed.path))
        suffix = ("?" + parsed.query if parsed.query else "") + ("#" + parsed.fragment if parsed.fragment else "")
        if dependency in manual_sources and not image:
            extension = "pdf" if target_format in ("tex", "pdf") else target_format
            destination = manual_sources[dependency] + "." + extension + suffix
        else:
            if not dependency.is_file():
                raise ValueError(f"Broken source link in {source.relative_to(ROOT)}: {destination}")
            linked_inputs[str(dependency.relative_to(ROOT))] = digest(dependency)
            if image and dependency.suffix.lower() == ".svg" and target_format in ("tex", "pdf", "docx"):
                png = folder / (dependency.stem + "-" + digest(dependency)[:12] + ".png")
                if not png.exists():
                    javascript = "const sharp=require(process.argv[1]);sharp(process.argv[2],{density:180}).png().toFile(process.argv[3]).catch(e=>{process.stderr.write(String(e));process.exit(1)});"
                    run([NODE, "-e", javascript, BUNDLE / "node/node_modules/sharp", dependency, png], folder / "logs" / (png.stem + ".log"), env)
                dependency = png
            destination = os.path.relpath(dependency, EXPORTS).replace(os.sep, "/") + suffix
        return f"{image}[{label}](<{destination}>)"

    # Source generators use inline Markdown links, including image captions.
    prepared = re.sub(r"(!?)\[([^\]]*)\]\((<?[^)]+>?)\)", replace, text)
    path = folder / f"prepared-{target_format}.md"
    path.write_text(prepared)
    return path, linked_inputs


def style_docx(path):
    from docx import Document
    from docx.shared import Inches, Pt, RGBColor
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    document = Document(path)
    if document.paragraphs:
        document.paragraphs[0].style = document.styles["Title"]
    document.core_properties.author = "EPICS Laboratory Platform"
    document.core_properties.last_modified_by = "EPICS Laboratory Platform"
    for section in document.sections:
        section.page_width, section.page_height = Inches(8.5), Inches(11)
        section.top_margin = section.bottom_margin = Inches(.72)
        section.left_margin = section.right_margin = Inches(.72)
    for style in document.styles:
        if style.type not in (1, 2):
            continue
        style.font.name = "Times New Roman"
        style.font.color.rgb = RGBColor(0, 0, 0)
        fonts = style.element.get_or_add_rPr().get_or_add_rFonts()
        fonts.set(qn("w:eastAsia"), "Songti SC")
        for attribute in ("asciiTheme", "hAnsiTheme", "eastAsiaTheme", "cstheme"):
            fonts.attrib.pop(qn("w:" + attribute), None)
        for color in style.element.xpath(".//w:color"):
            for attribute in ("themeColor", "themeTint", "themeShade"):
                color.attrib.pop(qn("w:" + attribute), None)
        for border in style.element.xpath(".//w:pBdr"):
            border.getparent().remove(border)
    document.styles["Normal"].font.size = Pt(11)
    document.styles["Normal"].paragraph_format.space_after = Pt(6)
    document.styles["Normal"].paragraph_format.line_spacing = 1.06
    document.styles["Title"].font.size = Pt(23)
    for level, size in ((1, 17), (2, 13), (3, 11)):
        heading = next(style for style in document.styles if style.style_id == f"Heading{level}")
        heading.font.size = Pt(size)
        heading.paragraph_format.keep_with_next = True
    for name in ("Source Code", "Verbatim Char"):
        if name in document.styles:
            document.styles[name].font.name = "Courier New"
            document.styles[name].font.size = Pt(8.5)
    for style in document.styles:
        if style.style_id.endswith("Tok"):
            style.font.name = "Courier New"
            style.font.size = Pt(8.5)
    for section in document.sections:
        paragraph = section.footer.paragraphs[0]
        paragraph.alignment = 1
        field = OxmlElement("w:fldSimple")
        field.set(qn("w:instr"), "PAGE")
        paragraph._p.append(field)
    for table in document.tables:
        table.autofit = True
        borders = OxmlElement("w:tblBorders")
        for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
            item = OxmlElement("w:" + edge)
            for key, value in (("val", "single"), ("sz", "4"), ("color", "CCD5D9")):
                item.set(qn("w:" + key), value)
            borders.append(item)
        table._tbl.tblPr.append(borders)
        for index, row in enumerate(table.rows):
            properties = row._tr.get_or_add_trPr()
            properties.append(OxmlElement("w:cantSplit"))
            if index == 0:
                properties.append(OxmlElement("w:tblHeader"))
            for cell in row.cells:
                shading = OxmlElement("w:shd")
                shading.set(qn("w:fill"), "EDF2F4" if index == 0 else "FFFFFF")
                cell._tc.get_or_add_tcPr().append(shading)
                for paragraph in cell.paragraphs:
                    paragraph.paragraph_format.space_after = Pt(3)
                    for span in paragraph.runs:
                        span.font.size = Pt(9)
    document.save(path)


def render_export(base, kind, folder, renderer, env, dpi):
    destination = folder / kind
    if destination.exists():
        archive = folder / "previous-renders" / (kind + "-" + datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S-%f"))
        archive.parent.mkdir(exist_ok=True)
        destination.rename(archive)
    destination.mkdir(exist_ok=True)
    if kind == "docx":
        run([PYTHON, "-B", renderer, base.with_suffix(".docx"), "--output_dir", destination, "--dpi", dpi, "--emit_pdf"], folder / "logs/render-docx.log", env)
    else:
        run([OVERRIDE / "pdftoppm", "-png", "-r", dpi, base.with_suffix(".pdf"), destination / "page"], folder / "logs/render-pdf.log", env)
    pages = sorted(destination.glob("page-*.png"), key=lambda p: int(re.search(r"(\d+)\.png$", p.name).group(1)))
    if not pages:
        raise RuntimeError(f"No {kind.upper()} page images generated for {base.name}")
    from pypdf import PdfReader
    rendered_pdf = destination / (base.name + ".pdf") if kind == "docx" else base.with_suffix(".pdf")
    if len(pages) != len(PdfReader(rendered_pdf).pages):
        raise RuntimeError(f"Render page count differs from the current PDF for {base.name} {kind}")
    from PIL import Image, ImageDraw
    for start in range(0, len(pages), 6):
        sheet = Image.new("RGB", (1260, 1710), "#dce2e5")
        draw = ImageDraw.Draw(sheet)
        for index, page in enumerate(pages[start:start + 6]):
            with Image.open(page) as picture:
                picture.thumbnail((400, 795))
                x, y = 10 + index % 3 * 420, 32 + index // 3 * 850
                sheet.paste(picture, (x, y))
                draw.text((x, y - 22), f"{base.name} {kind} {page.stem}", fill="black")
        sheet.save(destination / f"contact-{start // 6 + 1:03d}.jpg", quality=88)
    return {"pages": len(pages), "dpi": dpi, "images": {str(path.relative_to(ROOT)): digest(path) for path in pages}, "visual_acceptance": "PENDING review of every latest page image"}


def export(record, language, formats=FORMATS, render=False, dpi=110, records=None):
    require_space()
    if language not in ("en", "zh") or not re.fullmatch(r"[a-z0-9_-]+", record["id"]):
        raise ValueError("Invalid edition identity")
    formats = tuple(formats)
    if set(formats) - set(FORMATS):
        raise ValueError("Unsupported export format")
    records = records or [record]
    source = local_path(ROOT / record[f"source_{language}"])
    text = source.read_text()
    expected = record.get("source_hashes", {}).get(language)
    if expected and digest(source) != expected:
        raise ValueError("Manual source changed after catalogue generation; refresh the catalogue")
    if not text.strip().startswith("# "):
        raise ValueError(f"Manual requires a clear opening title: {source}")
    base = EXPORTS / f"{record['id']}_{language.upper()}"
    folder = QA / "editions" / base.name
    renderer, env = environment(folder)
    paper_filter = folder / "paper-layout.lua"
    paper_filter.write_text(PAPER_FILTER)
    EXPORTS.mkdir(parents=True, exist_ok=True)
    inputs = {str(source.relative_to(ROOT)): digest(source), "tools/build_manual_library.py": digest(__file__)}
    for path in record.get("sources", []):
        dependency = local_path(ROOT / path)
        inputs[path] = digest(dependency)
        if record.get("sources_sha256", {}).get(path, inputs[path]) != inputs[path]:
            raise ValueError(f"Catalogue input changed; refresh before export: {path}")
    outputs, rendered = {}, {}
    for kind in FORMATS:
        if kind not in formats and not (kind == "tex" and "pdf" in formats):
            continue
        prepared, links = prepare(source, text, kind, records, folder, env)
        inputs.update(links)
        target = base.with_suffix("." + kind)
        if kind != "md":
            prepared.write_text(re.sub(r"\A# [^\n]*\n\s*", "", prepared.read_text(), count=1))
        title = re.sub(r"[,;:：，；·]", " ", record[f"title_{language}"])
        common = [PANDOC, prepared, "--from=markdown", "--standalone", "--resource-path=" + str(EXPORTS), "--shift-heading-level-by=-1", "--metadata=title:" + title, "--metadata=lang:" + ("en-US" if language == "en" else "zh-CN")]
        if kind in ("tex", "docx"):
            common += ["--lua-filter", paper_filter]
        if kind == "md":
            shutil.copyfile(prepared, target)
        elif kind == "html":
            run(common + ["--to=html5", "--embed-resources", "--mathml", "--toc", "--toc-depth=" + ("1" if record["id"] == "all" else "2"), "-o", target], folder / "logs/html.log", env)
            other = "ZH" if language == "en" else "EN"
            navigation = f'<nav aria-label="Manual navigation"><a id="language-switch" href="{record["id"]}_{other}.html">{"中文" if language == "en" else "English"}</a> · <a href="../../site/manuals_{language}.html">{"Manual library" if language == "en" else "手册目录"}</a></nav>'
            page = target.read_text().replace("</head>", f'<meta name="viewport" content="width=device-width,initial-scale=1"><style>{CSS}</style></head>')
            target.write_text(page.replace("<body>", "<body>" + navigation))
        elif kind == "docx":
            run(common + ["--to=docx", "-o", target], folder / "logs/docx.log", env)
            style_docx(target)
            with ZipFile(target) as archive:
                assert "word/document.xml" in archive.namelist(), "Invalid DOCX package"
        elif kind == "tex":
            run(common + ["--to=latex", "-V", "documentclass=article", "-V", "fontsize=11pt", "-V", "papersize=letter", "-V", "geometry:margin=0.72in", "-V", "mainfont=Times New Roman", "-V", "monofont=Courier New", "-V", "CJKmainfont=Songti SC", "-V", "colorlinks=false", "-o", target], folder / "logs/tex.log", env)
            tex = target.read_text()
            wrapping = r"\usepackage{fvextra}\usepackage{seqsplit}\usepackage{float}\usepackage{etoolbox}\AtBeginDocument{\raggedright}\AtBeginEnvironment{longtable}{\small}\fvset{breaklines=true,breakanywhere=true,fontsize=\small}\ifcsname Highlighting\endcsname\RecustomVerbatimEnvironment{Highlighting}{Verbatim}{commandchars=\\\{\},breaklines=true,breakanywhere=true,fontsize=\small}\fi\setlength{\emergencystretch}{3em}"
            tex = tex.replace(r"\begin{document}", wrapping + "\n" + r"\begin{document}")
            tex = tex.replace(r"\begin{figure}", r"\begin{figure}[H]")
            tex = re.sub(r"\\texttt\{([^{}]{18,})\}", lambda match: r"\texttt{\seqsplit{" + match.group(1) + "}}", tex)
            target.write_text(tex)
        elif kind == "pdf":
            run([PYTHON, "-B", LATEX_HELPER, base.with_suffix(".tex"), "--compiler", "texlive", "--engine", "xelatex", "--output-directory", EXPORTS, "--json"], folder / "logs/pdf.log", env)
            from pypdf import PdfReader
            assert len(PdfReader(target).pages) > 0, "Empty PDF"
        if not target.is_file() or target.stat().st_size == 0:
            raise RuntimeError(f"Missing export: {target}")
        outputs[str(target.relative_to(ROOT))] = {"sha256": digest(target), "bytes": target.stat().st_size}
    if render:
        for kind in ("pdf", "docx"):
            if kind in formats:
                rendered[kind] = render_export(base, kind, folder, renderer, env, dpi)
    receipt = {"created_utc": datetime.now(timezone.utc).isoformat(), "id": record["id"], "kind": record["kind"], "language": language, "formats": list(formats), "generator": "tools/build_manual_library.py", "inputs": inputs, "outputs": outputs, "rendered": rendered, "physical_acceptance": "UNVERIFIED", "visual_acceptance": "PENDING review of every latest page image" if render else "NOT RENDERED"}
    (folder / "BUILD.json").write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n")
    return receipt


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ids", default="all", help="Comma-separated catalogue IDs; '*' selects every manual")
    parser.add_argument("--languages", default="en,zh")
    parser.add_argument("--formats", default=",".join(FORMATS))
    parser.add_argument("--render", action="store_true")
    parser.add_argument("--dpi", type=int, default=110)
    parser.add_argument("--generate-sources", action="store_true")
    parser.add_argument("--batch", default=None, help="Optional unique receipt label")
    args = parser.parse_args()
    if not 72 <= args.dpi <= 180:
        parser.error("Use a render DPI from 72 to 180")
    sys.path.insert(0, str(ROOT / "tools"))
    catalogue = ROOT / "manuals/CATALOGUE.json"
    if args.generate_sources or not catalogue.is_file():
        from manual_content import build_sources
        records = build_sources()
    else:
        value = json.loads(catalogue.read_text())
        records = value if isinstance(value, list) else value["manuals"]
    ids = args.ids.split(",")
    selected = records if ids == ["*"] else [row for row in records if row["id"] in ids]
    if ids != ["*"] and set(ids) != {row["id"] for row in selected}:
        parser.error("Unknown catalogue ID")
    languages, formats = args.languages.split(","), args.formats.split(",")
    label = args.batch or datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S-%f")
    if not re.fullmatch(r"[A-Za-z0-9_-]+", label):
        parser.error("Use letters, digits, hyphens and underscores in --batch")
    receipts, failures = [], []
    for row in selected:
        for language in languages:
            try:
                receipt = export(row, language, formats, args.render, args.dpi, records)
                receipts.append({"id": row["id"], "language": language, "receipt": f"evidence/manual-library/editions/{row['id']}_{language.upper()}/BUILD.json", "outputs": len(receipt["outputs"]), "pages": {kind: result["pages"] for kind, result in receipt["rendered"].items()}})
                print(json.dumps(receipts[-1], ensure_ascii=False), flush=True)
            except Exception as error:
                failures.append({"id": row["id"], "language": language, "error": str(error)})
                print(json.dumps(failures[-1], ensure_ascii=False), file=sys.stderr, flush=True)
    batch = {"created_utc": datetime.now(timezone.utc).isoformat(), "status": "PASS" if not failures else "FAIL", "languages": languages, "formats": formats, "render": args.render, "receipts": receipts, "failures": failures}
    destination = QA / "batches" / f"{label}.json"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps(batch, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"status": batch["status"], "editions": len(receipts), "failures": len(failures), "batch": str(destination.relative_to(ROOT))}))
    return bool(failures)


if __name__ == "__main__":
    if Path(sys.executable).absolute() != PYTHON.absolute():
        if not PYTHON.is_file():
            raise RuntimeError("Configured document runtime unavailable; preserve Markdown sources")
        os.execv(str(PYTHON), [str(PYTHON), "-B", str(Path(__file__).resolve()), *sys.argv[1:]])
    raise SystemExit(main())
