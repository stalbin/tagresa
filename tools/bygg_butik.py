"""Bygger butikspaketet för Google Play ur butik/play_texter.py.

Kör:  python3 -I tools/bygg_butik.py
Skriver butik/play/<språkkod>/{title,short_description,full_description}.txt (fastlane-format),
butik/play/oversikt.html (kopiera-knappar per språk), butik/locomotion-play-texter.zip,
butik/locomotion-play-texter.csv (import i Play Console: Butiksinformation → Hantera översättningar → Importera)
och butik/locomotion-play-texter-alla.txt (alla språk i en textfil).
"""
import csv, html, os, runpy, sys, zipfile
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
T = runpy.run_path(os.path.join(root, "butik", "play_texter.py"))["T"]
out = os.path.join(root, "butik", "play")
LIM = {"title": 30, "short_description": 80, "full_description": 4000}
bad = []
for loc, (ti, sh, fu) in T.items():
    for k, v in zip(LIM, (ti, sh, fu)):
        if len(v) > LIM[k]: bad.append(f"{loc} {k}: {len(v)} > {LIM[k]}")
        if v != v.strip() or ", och " in v: bad.append(f"{loc} {k}: blanksteg/komma")
if bad: sys.exit("\n".join(bad))
rows = []
for loc, vals in T.items():
    d = os.path.join(out, loc); os.makedirs(d, exist_ok=True)
    for k, v in zip(LIM, vals):
        open(os.path.join(d, k + ".txt"), "w", encoding="utf-8").write(v + "\n")
    rtl = ' dir="rtl"' if loc == "ar" else ""
    cells = "".join(f'<div class="f"><div class="h">{k} <span>{len(v)}/{LIM[k]}</span><button data-c>Kopiera</button></div><pre{rtl}>{html.escape(v)}</pre></div>' for k, v in zip(LIM, vals))
    rows.append(f'<details><summary>{loc} – {html.escape(vals[0])}</summary>{cells}</details>')
page = f"""<!doctype html><html lang="sv"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Locomotion – butikstexter</title><style>
:root{{--bg:#fff;--t:#1d1d1f;--m:#666;--l:#ddd;--a:#1f5fbf}}@media(prefers-color-scheme:dark){{:root{{--bg:#151517;--t:#eee;--m:#aaa;--l:#333;--a:#8ab4f8}}}}
body{{background:var(--bg);color:var(--t);font:15px/1.5 system-ui,sans-serif;max-width:860px;margin:0 auto;padding:16px}}
details{{border:1px solid var(--l);border-radius:10px;margin:8px 0;padding:8px 12px}}summary{{cursor:pointer;font-weight:600}}
.h{{display:flex;gap:8px;align-items:center;margin-top:10px;color:var(--m);font-size:13px}}.h span{{flex:1}}
pre{{white-space:pre-wrap;margin:4px 0;padding:8px;border:1px solid var(--l);border-radius:8px;font:inherit}}
button{{border:1px solid var(--a);color:var(--a);background:none;border-radius:6px;padding:2px 10px;cursor:pointer}}</style>
<h1>Locomotion – butikstexter för Google Play</h1><p>{len(T)} språk. Bosniska och maltesiska finns inte bland Play Consoles butiksspråk. Översättningarna är gjorda med AI.</p>
{''.join(rows)}
<script>document.querySelectorAll('[data-c]').forEach(b=>b.onclick=()=>{{navigator.clipboard.writeText(b.closest('.f').querySelector('pre').textContent);b.textContent='Kopierat';setTimeout(()=>b.textContent='Kopiera',1200)}})</script>"""
open(os.path.join(out, "oversikt.html"), "w", encoding="utf-8").write(page)
z = os.path.join(root, "butik", "locomotion-play-texter.zip")
with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as zf:
    for dp, _, fs in os.walk(out):
        for f in fs: p = os.path.join(dp, f); zf.write(p, os.path.relpath(p, os.path.join(root, "butik")))
# Samma CSV-format som Arena Concerts (UTF-8 med BOM, en rad per språk); standardspråket sv-SE först.
order = ["sv-SE"] + [l for l in T if l != "sv-SE"]
with open(os.path.join(root, "butik", "locomotion-play-texter.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["Language", "Title", "Short description", "Full description"])
    for l in order: w.writerow([l, *T[l]])
with open(os.path.join(root, "butik", "locomotion-play-texter-alla.txt"), "w", encoding="utf-8") as f:
    for l in order:
        ti, sh, fu = T[l]
        f.write(f"==================== {l} ====================\n\nTITEL:\n{ti}\n\nKORT BESKRIVNING:\n{sh}\n\nLÅNG BESKRIVNING:\n{fu}\n\n\n")
print(len(T), "språk ok")
