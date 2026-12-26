"""Makes the books in five formats:

    python3 manual/build.py              all of them
    python3 manual/build.py basics       only those whose name contains this word

Sources: manual/manual_*.md, books/basics_*.md. Output next to them in out/:
.md .tex .pdf .docx .html. The line "cover:" at the top of a source names its cover picture.
Needs pandoc, xelatex with ctex, LibreOffice only for checking, and Noto CJK fonts.
"""
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

HERE = Path(__file__).parent
BOOKS = [("manual", HERE, "manual", "EPICS_lab_manual"),                  # word for the command line, folder, source, output name
         ("basics", HERE.parent / "books", "basics", "Lab_basics_0_to_1")]

TEX = r"""
\usepackage{fontspec}
\setmonofont{DejaVu Sans Mono}[Scale=0.82]
\usepackage[a4paper,margin=22mm,headheight=15pt]{geometry}
\usepackage{fancyhdr}\pagestyle{fancy}\fancyhf{}\fancyhead[L]{\small\sffamily\nouppercase{\leftmark}}\fancyhead[R]{\small\sffamily\thepage}
\usepackage{titlesec}
\definecolor{deep}{HTML}{1B4F72}
\titleformat{\section}{\sffamily\bfseries\LARGE\color{deep}}{\thesection}{0.6em}{}
\titleformat{\subsection}{\sffamily\bfseries\large\color{deep}}{\thesubsection}{0.6em}{}
\titleformat{\subsubsection}{\sffamily\bfseries\normalsize}{\thesubsubsection}{0.6em}{}
\usepackage{fvextra}
\DefineVerbatimEnvironment{Highlighting}{Verbatim}{breaklines,breakanywhere,commandchars=\\\{\},fontsize=\small}
\usepackage{caption}\captionsetup{font={small,sf},labelfont=bf,skip=5pt}
\usepackage{float}\floatplacement{figure}{H}
\setlength{\parindent}{0pt}\setlength{\parskip}{6pt plus 2pt}
\renewcommand{\arraystretch}{1.25}
\setlength{\emergencystretch}{3em}
\usepackage{etoolbox}\AtBeginEnvironment{longtable}{\small\sffamily\raggedright}
\usepackage{needspace}\AtBeginDocument{\pretocmd{\section}{\clearpage}{}{}\pretocmd{\subsection}{\Needspace{10\baselineskip}}{}{}}
\renewcommand{\labelitemi}{$\bullet$}
\usepackage{graphicx}
\AtBeginDocument{\renewcommand{\maketitle}{\begin{titlepage}\sffamily\raggedright\vspace*{20mm}
{\fontsize{32}{40}\selectfont\bfseries\color{deep}\booktitle\par}\vspace{6mm}{\Large\booksub\par}\vspace{14mm}
\includegraphics[width=\linewidth]{\bookcover}\par\vfill{\large\bookby\par}\vspace{2mm}{\large\bookdate\par}\end{titlepage}}}
"""

# Only the Chinese book loads xeCJK: it would give English quotes and dashes Chinese spacing.
TEX_EN = r"""
\setmainfont{TeX Gyre Pagella}
\setsansfont{TeX Gyre Heros}
"""
TEX_ZH = r"""
\setmainfont{Noto Serif CJK SC}[BoldFont=Noto Sans CJK SC Bold,ItalicFont=Noto Serif CJK SC,BoldItalicFont=Noto Sans CJK SC Bold]
\setsansfont{Noto Sans CJK SC}
\usepackage{xeCJK}
\setCJKmainfont{Noto Serif CJK SC}[BoldFont=Noto Sans CJK SC Bold,ItalicFont=Noto Serif CJK SC]
\setCJKsansfont{Noto Sans CJK SC}
\setCJKmonofont{Noto Sans CJK SC}
"""

CSS = """
:root{--ink:#1b2730;--soft:#5a6975;--line:#d3dade;--paper:#fff;--panel:#f3f6f8;--blue:#1b6fa3}
@media(prefers-color-scheme:dark){:root{--ink:#e4ebf0;--soft:#9aabb8;--line:#2e3c48;--paper:#131b22;--panel:#1b2630;--blue:#6bb8e6}}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;font:17px/1.65 system-ui,"Noto Sans","Noto Sans CJK SC","Microsoft YaHei","PingFang SC",sans-serif;color:var(--ink);background:var(--paper)}
#TOC{position:fixed;inset:0 auto 0 0;width:310px;overflow:auto;padding:20px 18px 40px;border-right:1px solid var(--line);background:var(--panel);font-size:14.5px;line-height:1.45}
#TOC ul{list-style:none;margin:0;padding:0}#TOC ul ul{padding-left:16px}#TOC li{margin:5px 0}#TOC a{color:var(--ink);text-decoration:none}#TOC a:hover{color:var(--blue)}
#TOC>ul>li>a{font-weight:600}
header,main{max-width:900px;margin-left:350px;padding:0 24px}header{padding-top:46px}h1.title{font-size:36px;line-height:1.2;margin:0}
.subtitle{font-size:19px;color:var(--soft)}.author,.date{color:var(--soft);margin:2px 0;font-size:15px}
h1,h2,h3{line-height:1.3;scroll-margin-top:16px}main h1{font-size:29px;margin:64px 0 14px;padding-top:18px;border-top:2px solid var(--blue)}h2{font-size:22px;margin:38px 0 10px}h3{font-size:18px}
a{color:var(--blue)}img{max-width:100%;height:auto;background:#fff;border:1px solid var(--line);border-radius:6px}
figure{margin:24px 0}figcaption{color:var(--soft);font-size:15px;margin-top:6px}
table{border-collapse:collapse;width:100%;font-size:15.5px;display:block;overflow-x:auto;margin:16px 0}th,td{border-bottom:1px solid var(--line);padding:7px 10px;text-align:left;vertical-align:top}th{background:var(--panel)}
pre{background:var(--panel);border:1px solid var(--line);border-radius:6px;padding:12px 14px;overflow-x:auto;font-size:14px;line-height:1.5}code{font-family:"DejaVu Sans Mono",Menlo,Consolas,monospace;font-size:.88em}pre code{font-size:1em}
@media(max-width:1000px){#TOC{position:static;width:auto;max-height:46vh;border-right:0;border-bottom:1px solid var(--line)}header,main{margin-left:0}}
code{overflow-wrap:anywhere}math[display=block]{overflow-x:auto;max-width:100%}pre code{overflow-wrap:normal}
@media print{#TOC{display:none}header,main{margin:0;max-width:none}}
"""

# Table columns by header row length are left to pandoc; this filter gives wide tables sensible widths.
WIDTHS = """
local function len(blocks) return utf8.len(pandoc.utils.stringify(blocks)) or 0 end
function Table(t)
  local n = #t.colspecs
  local most, sum = {}, 0
  for i = 1, n do most[i] = 4 end
  local function look(rows) for _, r in ipairs(rows) do for i, c in ipairs(r.cells) do
    most[i] = math.max(most[i], math.min(len(c.contents), 46)) end end end
  look(t.head.rows) for _, b in ipairs(t.bodies) do look(b.body) end
  for i = 1, n do most[i] = most[i] ^ 0.75 + 1.5; sum = sum + most[i] end
  for i = 1, n do t.colspecs[i] = {t.colspecs[i][1], most[i] / sum} end
  return t
end
"""


def pandoc(folder, *args):
    subprocess.run(["pandoc", *map(str, args)], check=True, cwd=folder)


def reference_docx(folder):
    """Pandoc's own Word template with our fonts, margins and table lines."""
    path = folder / "ref.docx"
    path.write_bytes(subprocess.run(["pandoc", "--print-default-data-file", "reference.docx"], check=True, capture_output=True).stdout)
    from docx import Document
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    from docx.shared import Mm, Pt, RGBColor
    d = Document(path)
    for s in d.sections:
        s.page_width, s.page_height = Mm(210), Mm(297)
        s.left_margin = s.right_margin = s.top_margin = s.bottom_margin = Mm(22)
        s.gutter, s.header_distance, s.footer_distance = Mm(0), Mm(12), Mm(12)
        p = s.footer.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for kind, text in (("begin", None), (None, "PAGE"), ("end", None)):
            r = p.add_run()._r
            e = OxmlElement("w:fldChar" if kind else "w:instrText")
            if kind:
                e.set(qn("w:fldCharType"), kind)
            else:
                e.text = text
            r.append(e)
    sizes = {"Normal": 11, "Body Text": 11, "First Paragraph": 11, "Compact": 10, "Title": 28, "Subtitle": 15, "Heading 1": 20,
             "Heading 2": 15, "Heading 3": 12, "Image Caption": 9.5, "Author": 11, "Date": 11}
    for name, size in sizes.items():
        st = next((x for x in d.styles if x.style_id == name.replace(" ", "")), None)
        if st is None:
            continue
        st.font.size, st.font.name = Pt(size), "Calibri"
        fonts = st.element.get_or_add_rPr().get_or_add_rFonts()
        for a in list(fonts.attrib):
            if "Theme" in a or "theme" in a:
                del fonts.attrib[a]
        for a in ("w:ascii", "w:hAnsi", "w:cs"):
            fonts.set(qn(a), "Calibri")
        fonts.set(qn("w:eastAsia"), "Microsoft YaHei")
        if name.startswith("Heading") or name == "Title":
            st.font.color.rgb, st.font.bold = RGBColor(0x1B, 0x4F, 0x72), True
            st.paragraph_format.keep_with_next = True
        if name == "Heading 1":
            st.paragraph_format.page_break_before = True
    d.save(path)
    return path


def fill_contents(d):
    """Pandoc leaves the table of contents empty until Word updates it. Put clickable entries inside the field."""
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    field = next(p for p in d.element.body.iter(qn("w:p")) if any("TOC" in (i.text or "") for i in p.iter(qn("w:instrText"))))
    runs = list(field.iter(qn("w:fldChar")))
    end = next(c for c in runs if c.get(qn("w:fldCharType")) == "end").getparent()
    last, here = field, [0, 0]
    body = list(d.element.body)
    for n, h in enumerate(body):
        style = h.find(qn("w:pPr") + "/" + qn("w:pStyle")) if h.tag == qn("w:p") else None
        level = {"Heading1": 1, "Heading2": 2}.get(style.get(qn("w:val"))) if style is not None else None
        if not level:
            continue
        mark = h.find(qn("w:bookmarkStart"))
        k = n
        while mark is None and k > 0:                          # pandoc puts the bookmark before the heading
            k -= 1
            mark = body[k] if body[k].tag == qn("w:bookmarkStart") else None
        p, pr, ind = OxmlElement("w:p"), OxmlElement("w:pPr"), OxmlElement("w:ind")
        sp = OxmlElement("w:spacing")
        sp.set(qn("w:before"), "100" if level == 1 else "0"), sp.set(qn("w:after"), "0")
        ind.set(qn("w:left"), str(400 * (level - 1)))
        pr.append(sp), pr.append(ind), p.append(pr)
        a, r, t = OxmlElement("w:hyperlink"), OxmlElement("w:r"), OxmlElement("w:t")
        a.set(qn("w:anchor"), mark.get(qn("w:name")))
        if level == 1:
            rp = OxmlElement("w:rPr")
            rp.append(OxmlElement("w:b")), r.append(rp)
        words = []
        for e in h.iter(qn("w:t"), qn("w:tab")):
            words.append("  " if e.tag == qn("w:tab") else e.text or "")
        t.text = "".join(words)
        t.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
        r.append(t), a.append(r), p.append(a)
        last.addnext(p)
        last = p
    closing = OxmlElement("w:p")                               # the field ends in a paragraph of its own
    closing.append(end)
    last.addnext(closing)


def finish_docx(path):
    """Lines and a repeated, shaded header row for every table; caption kept with its figure."""
    from docx import Document
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    d = Document(path)
    fill_contents(d)
    for t in d.tables:
        borders = OxmlElement("w:tblBorders")
        for side in ("top", "left", "bottom", "right", "insideH", "insideV"):
            e = OxmlElement(f"w:{side}")
            for k, v in (("val", "single"), ("sz", "4"), ("space", "0"), ("color", "C5D0D8")):
                e.set(qn(f"w:{k}"), v)
            borders.append(e)
        pr = t._tbl.tblPr
        for old in pr.findall(qn("w:tblBorders")):
            pr.remove(old)
        # position matters in the schema: before tblLayout, tblCellMar and tblLook
        after = [pr.find(qn(f"w:{n}")) for n in ("shd", "tblLayout", "tblCellMar", "tblLook", "tblCaption")]
        after = [a for a in after if a is not None]
        after[0].addprevious(borders) if after else pr.append(borders)
        jc = pr.find(qn("w:jc"))
        if jc is not None:
            borders.addprevious(jc)
        for i, row in enumerate(t.rows):
            trpr = row._tr.get_or_add_trPr()
            if trpr.find(qn("w:cantSplit")) is None:
                trpr.insert(0, OxmlElement("w:cantSplit"))
            if i == 0:
                for c in row.cells:
                    shd = OxmlElement("w:shd")
                    for k, v in (("val", "clear"), ("color", "auto"), ("fill", "E6EEF4")):
                        shd.set(qn(f"w:{k}"), v)
                    c._tc.get_or_add_tcPr().append(shd)
    d.save(path)


ORDER = {                                                       # the order the Word format prescribes for child elements
    "w:pPr": "pStyle keepNext keepLines pageBreakBefore framePr widowControl numPr suppressLineNumbers pBdr shd tabs suppressAutoHyphens kinsoku "
             "wordWrap overflowPunct topLinePunct autoSpaceDE autoSpaceDN bidi adjustRightInd snapToGrid spacing ind contextualSpacing mirrorIndents "
             "suppressOverlap jc textDirection textAlignment textboxTightWrap outlineLvl divId cnfStyle rPr sectPr pPrChange",
    "w:style": "name aliases basedOn next link autoRedefine hidden uiPriority semiHidden unhideWhenUsed qFormat locked personal personalCompose "
               "personalReply rsid pPr rPr tblPr trPr tcPr tblStylePr",
    "w:tcPr": "cnfStyle tcW gridSpan hMerge vMerge tcBorders shd noWrap tcMar textDirection tcFitText vAlign hideMark",
    "m:rPr": "lit nor scr sty brk aln", "m:dPr": "begChr sepChr endChr grow shp ctrlPr"}


def tidy_docx(path):
    """Pandoc writes some elements in an order Word accepts but the format forbids. Put them right."""
    from lxml import etree
    ns = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main", "m": "http://schemas.openxmlformats.org/officeDocument/2006/math"}
    with zipfile.ZipFile(path) as z:
        parts = [(i, z.read(i.filename)) for i in z.infolist() if not i.is_dir()]
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        for info, data in parts:
            if info.filename.startswith("word/") and info.filename.endswith(".xml"):
                root = etree.fromstring(data)
                for tag, order in ORDER.items():
                    prefix, names = tag.split(":")[0], order.split()
                    for e in root.iter(f"{{{ns[prefix]}}}{tag.split(':')[1]}"):
                        e[:] = sorted(e, key=lambda c: names.index(etree.QName(c).localname) if etree.QName(c).localname in names else 99)
                        if e.text and e.text.strip():
                            e.text = None
                for e in root.iter(f"{{{ns['w']}}}rPr"):
                    for x in (e, *e):
                        if x is e and x.text and x.text.strip():
                            x.text = None
                        if x is not e and x.tail and x.tail.strip():
                            x.tail = None
                for e in list(root.iter(f"{{{ns['m']}}}nor")):             # "normal text" and a style exclude each other
                    for x in e.getparent().findall(f"{{{ns['m']}}}sty"):
                        e.getparent().remove(x)
                for e in root.iter(f"{{{ns['w']}}}nsid"):
                    key = f"{{{ns['w']}}}val"
                    e.set(key, e.get(key).zfill(8))
                if info.filename == "word/settings.xml":                    # keep only what the document needs, in order
                    keep = "zoom footnotePr endnotePr compat rsids mathPr themeFontLang clrSchemeMapping decimalSymbol listSeparator".split()
                    root[:] = sorted((e for e in root if etree.QName(e).localname in keep), key=lambda e: keep.index(etree.QName(e).localname))
                data = etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)
            z.writestr(info.filename, data)


def build(folder, source, name, lang):
    src, name, out = folder / f"{source}_{lang}.md", f"{name}_{lang.upper()}", folder / "out"
    text = src.read_text(encoding="utf-8")
    words = {"en": ("Contents", "Figure"), "zh": ("目录", "图")}[lang]
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        cover = "".join("\\newcommand{\\%s}{%s}\n" % (cmd, re.search(rf'^{key}: "(.*)"$', text, re.M)[1])
                        for cmd, key in (("booktitle", "title"), ("booksub", "subtitle"), ("bookby", "author"), ("bookdate", "date"), ("bookcover", "cover")))
        (tmp / "pre.tex").write_text(cover + TEX + (TEX_ZH if lang == "zh" else TEX_EN) + f"\\renewcommand{{\\contentsname}}{{{words[0]}}}\n\\AtBeginDocument{{\\renewcommand{{\\contentsname}}{{{words[0]}}}\\renewcommand{{\\figurename}}{{{words[1]}}}}}\n", encoding="utf-8")
        (tmp / "w.lua").write_text(WIDTHS)
        (tmp / "s.css").write_text(CSS)
        shutil.copy(src, out / f"{name}.md")
        common = [src, "--from", "markdown", "--toc", "--toc-depth=2", "--number-sections", "--lua-filter", tmp / "w.lua"]
        # The language is set by hand above; without "lang:" pandoc does not load babel.
        (tmp / "t.md").write_text(re.sub(r"^lang:.*\n", "", text, count=1, flags=re.M), encoding="utf-8")
        pandoc(folder, tmp / "t.md", *common[1:], "-s", "-H", tmp / "pre.tex", "-V", "documentclass=article", "-V", "fontsize=11pt", "-V", "colorlinks",
               "-V", "linkcolor=deep", "-V", "urlcolor=deep", "-V", "toccolor=black", "-o", out / f"{name}.tex")
        for _ in range(3):
            r = subprocess.run(["xelatex", "-interaction=nonstopmode", f"{name}.tex"], cwd=out, capture_output=True, text=True, errors="replace")
        problems = [x for x in r.stdout.splitlines() if x.startswith("!") or "Missing character" in x]
        if problems or r.returncode:
            print(lang, "LaTeX:", *sorted(set(problems))[:12], sep="\n  ")
        big = [x for x in re.findall(r"Overfull \\hbox \(([\d.]+)pt", r.stdout) if float(x) > 15]
        print(f"{name}.pdf: {re.findall(r'Output written.*?(\d+) pages', r.stdout.replace(chr(10), ''))} pages, lines too wide: {len(big)}")
        for ext in ("aux", "log", "out", "toc"):
            (out / f"{name}.{ext}").unlink(missing_ok=True)
        numbered = re.sub(r"^(\s*)!\[(.*?)\]\(", _Counter(words[1]), text, flags=re.M)
        (tmp / "n.md").write_text(numbered, encoding="utf-8")
        rest = [tmp / "n.md", *common[1:], "--resource-path", folder]
        pandoc(folder, *rest, "--reference-doc", reference_docx(tmp), "-M", f"toc-title={words[0]}", "-o", out / f"{name}.docx")
        finish_docx(out / f"{name}.docx")
        tidy_docx(out / f"{name}.docx")
        svg = re.sub(r"\((figures/\w+)\.png\)", lambda m: f"({m[1]}.svg)" if (folder / f"{m[1]}.svg").exists() else m[0], numbered)
        (tmp / "h.md").write_text(svg, encoding="utf-8")
        template = tmp / "t.html"
        template.write_text("""<!DOCTYPE html><html lang="$lang$"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>$title$</title><style>$highlighting-css$</style><style>""" + CSS.replace("$", "$$") + """</style></head><body>
<nav id="TOC">$toc$</nav><header><h1 class="title">$title$</h1><p class="subtitle">$subtitle$</p><p class="author">$for(author)$$author$$endfor$</p><p class="date">$date$</p></header>
<main>$body$</main></body></html>""", encoding="utf-8")
        pandoc(folder, tmp / "h.md", *common[1:], "--resource-path", folder, "-s", "--embed-resources", "--template", template, "--mathml",
               "--highlight-style", "monochrome", "-o", out / f"{name}.html")


class _Counter:
    """Writes 'Figure 3.' in front of each caption for Word and HTML; LaTeX numbers by itself."""

    def __init__(self, word):
        self.word, self.n = word, 0

    def __call__(self, m):
        self.n += 1
        return f"{m[1]}![{self.word} {self.n}. {m[2]}]("


if __name__ == "__main__":
    for word, where, stem, title in BOOKS:
        if len(sys.argv) > 1 and word not in sys.argv[1:]:
            continue
        (where / "out").mkdir(exist_ok=True)
        for pictures in ("figures", "screens", "pictures"):        # so that .md and .tex find their pictures
            if (where / pictures).is_dir():
                shutil.rmtree(where / "out" / pictures, ignore_errors=True)
                shutil.copytree(where / pictures, where / "out" / pictures)
        for language in ("en", "zh"):
            build(where, stem, title, language)
