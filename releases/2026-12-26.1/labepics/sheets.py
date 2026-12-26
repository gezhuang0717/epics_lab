"""Printable sheets made from mylab.yaml: wiring list, network list and test record.

    ./lab sheets      writes build/<mode>/sheets/lab_sheets_EN.html and _ZH.html
Open them in a browser and print. They always agree with the file the IOCs use.
"""
import html
import time

W = {
    "en": dict(lang="en", title="Wiring and test sheets", made="Made from mylab.yaml on", net="1. Network", box="Box", type="Type",
               address="Address", server="EPICS server", fitted="Channels fitted", checked="Checked", wiring="2. Wiring of",
               no="No.", module="Module, channel", signal="Signal", channel="Lab channel", meaning="Meaning", cable="Cable label",
               spare="spare", ok="OK", ilk="3. Interlock test", ilk_text="Cause each condition for real and watch the output go to zero. A test on the screen alone does not count.",
               output="Output", cond="Must be true", off="Went off", again="Stays off until switched on", by="Date, name", none="NO INTERLOCK",
               out="4. Output test", out_text="High voltage disconnected from the electrodes. Compare with an independent instrument.",
               set="Set", meter="Own meter", screen="Screen shows", limit="Limit", commands="Command or setting", instrument="Instruments with text or bus commands",
               module_note="Module numbers assume 8-channel digital and 4-channel analog modules, counted within each kind from left to right. Check with the print on the module.",
               words=dict(ai="analog input", ao="analog output", di="digital input", do="digital output", opened="end switch: open", closed="end switch: closed")),
    "zh": dict(lang="zh-CN", title="接线表与测试记录", made="由 mylab.yaml 生成，日期", net="1. 网络", box="设备", type="类型",
               address="地址", server="EPICS 服务器", fitted="已装通道", checked="已核对", wiring="2. 接线：",
               no="编号", module="模块，通道", signal="信号", channel="实验室通道", meaning="含义", cable="电缆标签",
               spare="备用", ok="正常", ilk="3. 联锁测试", ilk_text="请真实地触发每个条件，并确认输出降到零。只在屏幕上看不算测试。",
               output="输出", cond="必须满足", off="已关断", again="须人工重新开启", by="日期、姓名", none="没有联锁",
               out="4. 输出测试", out_text="先断开电极上的高压。与独立仪表比较。",
               set="设定", meter="独立仪表", screen="屏幕显示", limit="上限", commands="命令或设置", instrument="使用文本或总线命令的仪器",
               module_note="模块编号按 8 通道数字模块、4 通道模拟模块计算，同类模块从左到右计数。请与模块上的印字核对。",
               words=dict(ai="模拟输入", ao="模拟输出", di="数字输入", do="数字输出", opened="限位：开", closed="限位：关")),
}
CSS = """body{font:13px/1.45 system-ui,"Noto Sans","Noto Sans CJK SC","Microsoft YaHei",sans-serif;color:#17212b;margin:24px auto;max-width:1000px;padding:0 16px}
h1{font-size:24px;margin:0}h2{font-size:17px;margin:28px 0 6px;color:#1b4f72}h3{font-size:14px;margin:14px 0 4px}p{margin:4px 0 8px}
table{border-collapse:collapse;width:100%;margin-bottom:10px}th,td{border:1px solid #b9c4cc;padding:4px 7px;text-align:left;vertical-align:top}
th{background:#e6eef4}tr{break-inside:avoid}.spare td{color:#7b8892}.bad{color:#b3261e;font-weight:700}.box{width:70px}
@media print{body{margin:0;max-width:none;font-size:11px}h2{break-after:avoid}.new{break-before:page}@page{size:A4;margin:14mm}}"""


def _table(head, rows):
    out = ["<table><tr>" + "".join(f"<th>{html.escape(h)}</th>" for h in head) + "</tr>"]
    for kind, cells in rows:
        out.append(f'<tr class="{kind}">' + "".join(c if c.startswith("<td") else f"<td>{html.escape(c)}</td>" for c in cells) + "</tr>")
    return "".join(out) + "</table>"


def page(lab, language):
    w, blank = W[language], '<td class="box"></td>'
    out = [f'<!DOCTYPE html><html lang="{w["lang"]}"><head><meta charset="utf-8"><title>{html.escape(lab.title)}: {w["title"]}</title>'
           f'<style>{CSS}</style></head><body><h1>{html.escape(lab.title)}: {w["title"]}</h1><p>{w["made"]} {time.strftime("%Y-%m-%d")}</p>']
    out.append(f"<h2>{w['net']}</h2>")
    out.append(_table([w["box"], w["type"], w["address"], w["server"], w["fitted"], w["checked"]],
                      [("", [d.name, d.type, d.address, d.ioc, ", ".join(f"{n} {k}" for k, n in d.count.items() if n), blank])
                       for d in lab.devices.values()]))
    for d in lab.devices.values():
        if d.type != "wago":
            continue
        out.append(f'<h2 class="new">{w["wiring"]} {d.name} ({html.escape(d.address)})</h2><p>{w["module_note"]}</p>')
        for io, size in (("di", 8), ("do", 8), ("ai", 4), ("ao", 4)):
            used = {}
            for c in lab.channels.values():
                if c.device == d.name:
                    for key in {"di": ("di", "opened", "closed"), "do": ("do",), "ai": ("ai",), "ao": ("ao",)}[io]:
                        if key in c.opt:
                            used[c.opt[key]] = (c, key)
            if not d.count[io]:
                continue
            rows = []
            for n in range(d.count[io]):
                where = f"{n // size + 1}, {n % size + 1}"
                if n in used:
                    c, key = used[n]
                    extra = "" if key in ("opened", "closed") else \
                        f" ({c.opt['labels'][0]} / {c.opt['labels'][1]})" if "labels" in c.opt else \
                        f" ({c.opt['gauge']})" if "gauge" in c.opt else \
                        f" (0-10 V = 0-{c.opt['range']:g} {c.unit})" if c.kind == "supply" else ""
                    rows.append(("", [f"{io} {n}", where, w["words"][key] + extra, c.name, f"{d.name}-{io.upper()}{n}", blank]))
                else:
                    rows.append(("spare", [f"{io} {n}", where, w["words"][io], w["spare"], "", ""]))
            out.append(f"<h3>{w['words'][io]}</h3>" + _table([w["no"], w["module"], w["signal"], w["channel"], w["cable"], w["ok"]], rows))
    rows = []
    for c in lab.channels.values():
        d = lab.devices[c.device]
        if d.type != "wago":
            text = ", ".join(f"{k} {c.opt[k]}" for k in ("channel", "set", "send", "read", "ask", "current", "output") if k in c.opt)
            rows.append(("", [d.name, c.name, text or d.type, blank]))
    if rows:
        out.append(f"<h2>{w['instrument']}</h2>" + _table([w["box"], w["channel"], w["commands"], w["ok"]], rows))
    outputs = [c for c in lab.channels.values() if c.kind in ("supply", "switch", "valve")]
    out.append(f'<h2 class="new">{w["ilk"]}</h2><p>{w["ilk_text"]}</p>')
    rows = []
    for c in outputs:
        rows += [("", [c.name, x.text, blank, blank, blank]) for x in c.conditions] or \
                [("", [c.name, f'<td class="bad">{w["none"]}</td>', blank, blank, blank])]
    out.append(_table([w["output"], w["cond"], w["off"], w["again"], w["by"]], rows))
    supplies = [c for c in outputs if c.kind == "supply"]
    if supplies:
        out.append(f'<h2 class="new">{w["out"]}</h2><p>{w["out_text"]}</p>')
        rows = [("", [c.name, f"{c.opt['max'] * part:g} {c.unit}", f"{c.opt['max']:g} {c.unit}", blank, blank, blank])
                for c in supplies for part in (0.01, 0.1, 0.5)]
        out.append(_table([w["output"], w["set"], w["limit"], w["meter"], w["screen"], w["by"]], rows))
    return "\n".join(out) + "</body></html>\n"


def write(lab, folder):
    folder.mkdir(parents=True, exist_ok=True)
    files = []
    for language in W:
        files.append(folder / f"lab_sheets_{language.upper()}.html")
        files[-1].write_text(page(lab, language), encoding="utf-8")
    return files
