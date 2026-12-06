"""Build one offline entrance to the complete and individual manual editions."""
import hashlib
import html
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from build_docs import page

FORMATS = ("html", "pdf", "docx", "tex", "md")


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main(require_exports=True):
    records = json.loads((ROOT / "manuals/CATALOGUE.json").read_text())
    assert len(records) >= 56 and len({row["id"] for row in records}) == len(records)
    assert sum(row["kind"] == "kit" for row in records) == 41
    generated = []
    for language in ("en", "zh"):
        en = language == "en"
        title = "Complete manual library" if en else "完整手册库"
        description = ("Begin with one saved experiment. Then choose the complete handbook or the individual manual for your topic. Every topic has separate English and Chinese HTML, PDF, Word, TeX and Markdown editions." if en else "先完成一次实验并保存，再选择完整总手册或相应主题的独立手册。每个主题都提供独立中英文 HTML、PDF、Word、TeX 和 Markdown。")
        body = f'<h1>{title}</h1><p class="lead">{description}</p>'
        body += f'<section class="card"><h2>{"Your first saved result" if en else "你的第一个保存结果"}</h2><p>{"Open Start_First_Lesson.command → Start simulation → Enable outputs → Red25% → Green75% → Press + release once → Save my first run → Open my result." if en else "打开 Start_First_Lesson.command → 启动模拟 → 使能 → 红灯25% → 绿灯75% → 按一下并松开 → 保存 → 打开结果。"}</p><p><a href="../manuals/exports/start-here_{language.upper()}.html">{"Follow the first lesson" if en else "第一课逐步操作"}</a> · <a href="../manuals/exports/installation_{language.upper()}.html">{"Install and set up" if en else "安装与搭建"}</a> · <a href="../manuals/exports/project-supply_sweep_{language.upper()}.html">{"Then try a voltage/current sweep" if en else "再做电压电流扫描"}</a></p></section>'
        if any(row['id'] == 'system-build' for row in records):
            body += '<section class="card"><h2>'+('Build a laboratory from zero' if en else '从零搭建实验室')+'</h2><p>'
            for identity in ('system-build','future-installation','device-wago','device-iseg','device-valves','device-gauges','device-mass-flow','purchasing'):
                row = next(item for item in records if item['id']==identity)
                body += f'<a href="../manuals/exports/{identity}_{language.upper()}.html">{html.escape(row["title_"+language])}</a> · '
            body += '</p></section>'
        body += f'<label for="manual-search">{"Find a case, instrument or topic" if en else "搜索案例、仪器或主题"}</label><input id="manual-search" class="search" type="search" placeholder="15 · supply · temperature · 温度">'
        body += '<div class="cards">'
        ordered = sorted(records, key=lambda row: row["id"] != "all")
        for row in ordered:
            links = []
            for extension in FORMATS:
                filename = f'{row["id"]}_{language.upper()}.{extension}'
                path = ROOT / "manuals/exports" / filename
                if require_exports:
                    assert path.is_file() and path.stat().st_size, str(path)
                label = {"html": "Read / 阅读", "docx": "Word"}.get(extension, extension.upper())
                links.append(f'<a href="../manuals/exports/{filename}">{label}</a>')
            query = html.escape(" ".join((row["id"], row["title_en"], row["title_zh"])).lower(), quote=True)
            body += f'<article class="card" data-manual data-search="{query}"><span class="tag">{html.escape(row["kind"])}</span><h2>{html.escape(row["title_"+language])}</h2><p>{" · ".join(links)}</p></article>'
        body += '</div><p id="empty" hidden>' + ("No matching manual" if en else "未找到对应手册") + '</p>'
        body += f'<p>{"All controls are synthetic training. Physical model identity, electrical levels, wiring and device commissioning require independent verification." if en else "所有控制用于合成模拟训练。实物型号、电平、接线与设备调试需要独立核实。"}</p>'
        body += '<script>document.getElementById("manual-search").addEventListener("input",function(){let n=0;const q=this.value.toLowerCase().trim();document.querySelectorAll("[data-manual]").forEach(c=>{c.hidden=!c.dataset.search.includes(q);if(!c.hidden)n++});document.getElementById("empty").hidden=n>0})</script>'
        target = ROOT / f"site/manuals_{language}.html"
        target.write_text(page("manuals", language, title, body))
        generated.append(target)
        studio_title = "Studio setup and experiments" if en else "Studio 搭建与实验"
        studio_body = f'<h1>{studio_title}</h1><p>{"Open Start_Lab_Studio.command, then Start simulation → Enable outputs → Run experiment. Use the setup guide first, then one project manual." if en else "打开 Start_Lab_Studio.command，再启动模拟 → 使能输出 → 运行实验。先按安装手册搭建，再选一个项目手册。"}</p>'
        for identity in ("installation", "operation-recording", "project-supply_sweep", "project-vacuum_cycle", "project-thermal_response", "troubleshooting"):
            row = next(item for item in records if item["id"] == identity)
            studio_body += f'<p><a href="../manuals/exports/{identity}_{language.upper()}.html">{html.escape(row["title_"+language])}</a></p>'
        landing = ROOT / f"site/studio-setup_{language}.html"
        landing.write_text(page("studio-setup", language, studio_title, studio_body))
        generated.append(landing)
        downloads = ROOT / f"site/downloads_{language}.html"
        downloads.write_text(page("downloads", language, "Downloads" if en else "下载", body))
        generated.append(downloads)
        # A stable file-system entry also works without running a local server.
        entry = ROOT / f"manuals/index_{language}.html"
        entry.write_text(f'<!doctype html><html lang="{language}"><meta charset="utf-8"><meta http-equiv="refresh" content="0;url=../site/manuals_{language}.html"><title>{title}</title><a href="../site/manuals_{language}.html">{title}</a></html>')
        generated.append(entry)
    entry = ROOT / 'manuals/index.html'
    entry.write_text('<!doctype html><html><meta charset="utf-8"><title>EPICS manuals / 手册</title><style>body{font:20px/1.6 system-ui;max-width:750px;margin:5rem auto;padding:1rem;color:#142d39;background:#f7fafb}a{display:inline-block;padding:1rem;background:white;border:1px solid #abd;margin:.5rem}</style><h1>EPICS laboratory manuals<br>EPICS实验室手册</h1><p>Begin with one saved experiment, then build your system.<br>先保存一次实验，再逐步搭建系统。</p><a href="../site/manuals_en.html">English</a><a href="../site/manuals_zh.html">中文</a></html>')
    generated.append(entry)
    result = {"release": ROOT.name, "topics": len(records)-1, "complete_handbooks": 2, "language_editions": 2*len(records),
              "formats": list(FORMATS), "outputs": {str(path.relative_to(ROOT)): digest(path) for path in generated},
              "catalogue_sha256": digest(ROOT / "manuals/CATALOGUE.json")}
    (ROOT / "evidence/MANUAL_INDEX_BUILD.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"status": "built", "language_editions": 2*len(records), "format_files": 10*len(records)}))


if __name__ == "__main__":
    main()
