"""Read-only status page: http://this-pc:8080

It only answers GET and has no code that writes a PV, so nobody can change anything from
here. Values come from the running IOCs. /values.json gives the same as data.
"""
import html
import json
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

STATE = ["ok", "minor", "major", "invalid", "invalid"]
PAGE = """<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title><style>
:root{{color-scheme:light dark;--bg:#eef1f3;--card:#fff;--ink:#17212b;--soft:#5a6873;--line:#d3dade}}
@media(prefers-color-scheme:dark){{:root{{--bg:#10161c;--card:#18212a;--ink:#e6edf2;--soft:#93a3b0;--line:#2b3843}}}}
*{{box-sizing:border-box}}body{{margin:0;padding:16px;font:16px system-ui,sans-serif;background:var(--bg);color:var(--ink)}}
h1{{font-size:20px;margin:0}}#age{{color:var(--soft);margin:4px 0 16px;font-size:14px}}
main{{display:grid;gap:12px;grid-template-columns:repeat(auto-fit,minmax(290px,1fr))}}
section{{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:12px 14px}}
h2{{font-size:15px;margin:0 0 6px}}table{{width:100%;border-collapse:collapse}}td{{padding:5px 0;border-top:1px solid var(--line)}}
td+td{{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}}
.minor{{color:#b26a00;font-weight:600}}.major{{color:#d32f2f;font-weight:700}}.invalid{{color:#a33bbf;font-weight:600}}
</style></head><body><h1>{title}</h1><p id="age">Loading</p><main id="m"></main><script>
let last=0;const el=(t,c,x)=>{{const e=document.createElement(t);if(c)e.className=c;if(x!==undefined)e.textContent=x;return e}};
async function go(){{try{{const r=await fetch('values.json',{{cache:'no-store'}});const d=await r.json();last=Date.now();
const m=document.getElementById('m');m.replaceChildren(...d.groups.map(g=>{{const s=el('section');s.append(el('h2','',g.name));
const t=el('table');g.rows.forEach(r=>{{const tr=el('tr');tr.append(el('td','',r.name),el('td',r.state,r.text));t.append(tr)}});
s.append(t);return s}}))}}catch(e){{}}
const a=Math.round((Date.now()-last)/1000);document.getElementById('age').textContent=
last&&a<5?'Live. Read only.':'NO CONNECTION. These values are old.'}}go();setInterval(go,1000)</script></body></html>"""


def serve(lab, hub, port, host):
    """Block forever. hub: a gui-independent PV store (see hub.py)."""
    rows = {}
    for group, channels in lab.groups.items():
        rows[group] = []
        for c in channels:
            status = c.name + ":Status" if c.kind in ("supply", "switch", "valve") else None
            hub.watch(lab.main_pv(c))
            if status:
                hub.watch(status)
            rows[group].append((c, status))

    def value(c, status):
        pv, parts, worst = lab.main_pv(c), [], 0
        if c.kind not in ("switch", "valve", "digital"):
            worst = hub.severity(pv)
            parts.append("no valid data" if worst >= 3 else hub.number(pv, c.decimals, c.unit))
        if c.kind == "digital":
            worst = hub.severity(pv)
            parts.append(hub.text(pv) if worst < 4 else "no connection")
        if status:
            worst = max(worst, hub.severity(status))
            parts.append(hub.text(status) if hub.severity(status) < 4 else "no connection")
        return {"name": c.name.replace(":", " "), "text": ", ".join(parts), "state": STATE[worst]}

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            if self.path == "/":
                body, kind = PAGE.format(title=html.escape(lab.title)).encode(), "text/html; charset=utf-8"
            elif self.path == "/values.json":
                data = {"time": time.time(), "groups": [{"name": g, "rows": [value(*r) for r in rs]} for g, rs in rows.items()]}
                body, kind = json.dumps(data).encode(), "application/json"
            else:
                self.send_error(404)
                return
            self.send_response(200)
            self.send_header("Content-Type", kind)
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, *_):
            pass

    ThreadingHTTPServer((host, port), Handler).serve_forever()
