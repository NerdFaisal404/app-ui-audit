#!/usr/bin/env python3
"""Build report.html from findings.json. Python 3 standard library only.

Usage: build_report.py path/to/findings.json
Image paths in the JSON are relative to the JSON file.
"""
import json
import sys
from html import escape
from pathlib import Path
from urllib.parse import quote

LEVELS = ["P0", "P1", "P2"]
REQUIRED = ["id", "level", "area", "title", "problem", "why", "fix", "evidence"]
TEXT = {
    "en": {
        "title": "UI audit", "levels": {"P0": "Broken", "P1": "Looks unprofessional", "P2": "Polish"},
        "why": "Why it matters", "fix": "Fix", "where": "Where", "screens": "Screens", "effort": "Effort",
        "effort_v": {"S": "minutes", "M": "about an hour", "L": "longer"},
        "evidence_v": {"seen": "seen on screen", "measured": "measured", "code": "read in code"},
        "status": {"good": "Good", "weak": "Needs work", "broken": "Broken"},
        "areas": "By area", "good": "Keep as it is", "not_checked": "Not checked",
        "before": "Before", "after": "After", "fixed": "Fixed", "pick": "Choose",
        "bar": "Tick what you want fixed", "copy": "Copy", "copied": "Copied", "none": "No findings.",
    },
    "bn": {
        "title": "UI অডিট", "levels": {"P0": "ভাঙা", "P1": "আনপ্রফেশনাল লাগে", "P2": "ফিনিশিং"},
        "why": "কেন সমস্যা", "fix": "যেভাবে ঠিক হবে", "where": "কোথায়", "screens": "স্ক্রিন", "effort": "সময়",
        "effort_v": {"S": "কয়েক মিনিট", "M": "ঘণ্টাখানেক", "L": "আরও বেশি"},
        "evidence_v": {"seen": "স্ক্রিনে দেখা", "measured": "মেপে দেখা", "code": "কোড পড়ে পাওয়া"},
        "status": {"good": "ভালো", "weak": "কাজ লাগবে", "broken": "ভাঙা"},
        "areas": "কোন দিকের কী অবস্থা", "good": "যা বদলাবেন না", "not_checked": "যা চেক করা যায়নি",
        "before": "আগে", "after": "পরে", "fixed": "ঠিক হয়েছে", "pick": "বেছে নিন",
        "bar": "যেগুলো ঠিক করতে চান, টিক দিন", "copy": "কপি", "copied": "কপি হয়েছে", "none": "কোনো সমস্যা পাওয়া যায়নি।",
    },
}

CSS = """
:root{--bg:#f6f5f2;--panel:#fff;--ink:#1c1b19;--soft:#5f5c56;--line:#dedbd4;--p0:#b3261e;--p1:#8a5200;--p2:#4a5560;--ok:#1e6b41;--act:#1c1b19;--act-ink:#fff}
@media(prefers-color-scheme:dark){:root{--bg:#171614;--panel:#201f1c;--ink:#efede8;--soft:#aca79e;--line:#38352f;--p0:#ff9a90;--p1:#f0b45e;--p2:#aab6c2;--ok:#7fd0a0;--act:#efede8;--act-ink:#171614}}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.6 system-ui,-apple-system,"Noto Sans Bengali","Bangla Sangam MN",sans-serif;padding-bottom:104px}
main{max-width:1040px;margin:0 auto;padding:40px 20px}
h1{font-size:30px;line-height:1.25;margin:0 0 4px}
h2{font-size:20px;line-height:1.35;margin:48px 0 12px}
h3{font-size:18px;line-height:1.4;margin:0 0 8px}
p{margin:0 0 12px;max-width:66ch}
.meta{color:var(--soft);font-size:14px}
.verdict{font-size:19px;line-height:1.55;margin-top:20px}
.areas{list-style:none;padding:0;margin:0;border-top:1px solid var(--line)}
.areas li{display:grid;grid-template-columns:minmax(110px,180px) 110px 1fr;gap:4px 16px;padding:10px 0;border-bottom:1px solid var(--line)}
.areas .good{color:var(--ok)}.areas .weak{color:var(--p1)}.areas .broken{color:var(--p0)}
.areas b{font-weight:600}
.finding{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:24px;background:var(--panel);border:1px solid var(--line);border-radius:10px;padding:20px;margin:0 0 16px}
.finding.wide{grid-template-columns:minmax(0,1fr)}
.P0{color:var(--p0)}.P1{color:var(--p1)}.P2{color:var(--p2)}
.pick{display:flex;gap:10px;align-items:center;font-size:14px;color:var(--soft);min-height:44px;cursor:pointer;width:fit-content}
.pick input{width:20px;height:20px;margin:0;accent-color:var(--act)}
.done{color:var(--ok);font-size:14px;font-weight:600;min-height:32px}
dl{margin:12px 0 0;display:grid;gap:10px}
dt{font-size:14px;color:var(--soft)}
dd{margin:0;max-width:64ch;overflow-wrap:anywhere}
.fix dd{font-weight:600}
code{font:14px/1.5 ui-monospace,Menlo,monospace;overflow-wrap:anywhere}
.shots{display:flex;gap:14px;align-items:flex-start}
figure{margin:0}
figcaption{font-size:14px;color:var(--soft);margin-bottom:6px}
.shot{position:relative;display:block;border:1px solid var(--line);border-radius:8px;overflow:hidden}
.shot img{display:block;width:220px;height:auto}
.pair .shot img{width:190px}
.wide .shot img{width:100%}
.wide .shots{flex-direction:column}
.wide figure,.wide .shot{width:100%}
.box{position:absolute;border:3px solid #ff2d20;border-radius:6px;box-shadow:0 0 0 2px #fff}
ul.plain{margin:0;padding-left:20px}
ul.plain li{margin:0 0 6px;max-width:66ch}
.bar{position:fixed;left:0;right:0;bottom:0;background:var(--panel);border-top:1px solid var(--line);padding:12px 20px calc(12px + env(safe-area-inset-bottom,0px));display:flex;gap:16px;align-items:center;justify-content:center}
.bar output{min-width:0;overflow-wrap:anywhere}
.bar button{font:inherit;font-weight:600;min-height:44px;padding:0 20px;border:0;border-radius:8px;background:var(--act);color:var(--act-ink);cursor:pointer;flex:none}
.bar button:disabled{opacity:.45;cursor:default}
:focus-visible{outline:3px solid #3b82f6;outline-offset:2px}
@media(max-width:720px){.finding{grid-template-columns:minmax(0,1fr)}.areas li{grid-template-columns:1fr auto}.areas .note{grid-column:1/-1;color:var(--soft)}figure{min-width:0;width:100%}.shot{width:min(260px,100%)}.wide .shot{width:100%}.shot img{width:100%}.pair .shots{display:grid;grid-template-columns:1fr 1fr}.pair .shot img{width:100%}}
"""

JS = """
const out=document.querySelector('output'),btn=document.querySelector('.bar button');
const picks=[...document.querySelectorAll('.pick input')];
function cmd(){const on=picks.filter(p=>p.checked).map(p=>p.value);
return !on.length?'':on.length===picks.length?'fix all':'fix '+on.join(', ')}
function draw(){const c=cmd();out.textContent=c||out.dataset.empty;btn.disabled=!c;btn.textContent=btn.dataset.copy}
picks.forEach(p=>p.addEventListener('change',draw));
btn.addEventListener('click',async()=>{const c=cmd();
try{await navigator.clipboard.writeText(c)}catch(e){const t=document.createElement('textarea');
t.value=c;document.body.append(t);t.select();document.execCommand('copy');t.remove()}
btn.textContent=btn.dataset.done});
draw();
"""


def check(data, root):
    problems, seen = [], set()
    for n, f in enumerate(data.get("findings", []), 1):
        name = f"finding {f.get('id', f'#{n}')}"
        for key in REQUIRED:
            if not str(f.get(key, "")).strip():
                problems.append(f"{name}: '{key}' is missing")
        if f.get("id") in seen:
            problems.append(f"{name}: id is used twice")
        seen.add(f.get("id"))
        if f.get("level") not in LEVELS:
            problems.append(f"{name}: level must be P0, P1 or P2")
        if f.get("evidence") not in ("seen", "measured", "code"):
            problems.append(f"{name}: evidence must be seen, measured or code")
        if f.get("evidence") == "code":
            if not f.get("where"):
                problems.append(f"{name}: evidence is code, so 'where' needs file:line")
        elif not f.get("image"):
            problems.append(f"{name}: needs an image, or evidence 'code'")
        if f.get("status") == "fixed" and f.get("image") and not f.get("after"):
            problems.append(f"{name}: marked fixed without an 'after' screenshot")
        for key in ("image", "after"):
            if f.get(key) and not (root / f[key]).is_file():
                problems.append(f"{name}: file not found: {f[key]}")
        box = f.get("box")
        if box is not None and not (
            isinstance(box, list) and len(box) == 4
            and all(isinstance(v, (int, float)) and 0 <= v <= 1 for v in box)
            and box[0] + box[2] <= 1.001 and box[1] + box[3] <= 1.001
        ):
            problems.append(f"{name}: box must be [left, top, width, height], fractions inside the image")
    return problems


def shot(src, alt, box=None, caption=""):
    mark = ""
    if box:
        l, t, w, h = (v * 100 for v in box)
        mark = f'<span class="box" style="left:{l:.2f}%;top:{t:.2f}%;width:{w:.2f}%;height:{h:.2f}%"></span>'
    cap = f"<figcaption>{escape(caption)}</figcaption>" if caption else ""
    url = escape(quote(src))
    return (f'<figure>{cap}<a class="shot" href="{url}">'
            f'<img src="{url}" alt="{escape(alt)}">{mark}</a></figure>')


def is_wide(path):
    """True for a landscape PNG: a browser window or a sheet of animation frames."""
    head = path.read_bytes()[:24]
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        return False
    return int.from_bytes(head[16:20], "big") > int.from_bytes(head[20:24], "big")


def finding(f, t, root):
    e = lambda key: escape(str(f.get(key, "")))
    fixed = f.get("status") == "fixed"
    wide = bool(f.get("image")) and (f["image"].startswith("motion/") or is_wide(root / f["image"]))
    kind = "wide" if wide else "pair" if f.get("after") else ""
    head = (f'<div class="done">{t["fixed"]}</div>' if fixed else
            f'<label class="pick"><input type="checkbox" value="{e("id")}">{t["pick"]}</label>')
    rows = [f'<div><dt>{t["why"]}</dt><dd>{e("why")}</dd></div>',
            f'<div class="fix"><dt>{t["fix"]}</dt><dd>{e("fix")}</dd></div>']
    if f.get("where"):
        rows.append(f'<div><dt>{t["where"]}</dt><dd><code>{e("where")}</code></dd></div>')
    if f.get("screens"):
        rows.append(f'<div><dt>{t["screens"]}</dt><dd>{escape(", ".join(f["screens"]))}</dd></div>')
    facts = [escape(f["area"]), t["evidence_v"][f["evidence"]]]
    if f.get("effort") in t["effort_v"]:
        facts.append(f'{t["effort"]}: {t["effort_v"][f["effort"]]}')
    shots = ""
    if f.get("image"):
        after = f.get("after")
        shots = shot(f["image"], f["title"], f.get("box"), t["before"] if after else "")
        if after:
            shots += shot(after, f["title"], None, t["after"])
        shots = f'<div class="shots">{shots}</div>'
    return (f'<article class="finding {kind}" id="f{e("id")}"><div>{head}'
            f'<h3><span class="{f["level"]}">{e("id")}.</span> {e("title")}</h3>'
            f'<p class="meta">{" · ".join(facts)}</p><p>{e("problem")}</p>'
            f'<dl>{"".join(rows)}</dl></div>{shots}</article>')


def plain_list(title, items):
    if not items:
        return ""
    return f'<h2>{title}</h2><ul class="plain">{"".join(f"<li>{escape(i)}</li>" for i in items)}</ul>'


def build(data, root):
    lang = data.get("lang") if data.get("lang") in TEXT else "en"
    t = TEXT[lang]
    parts = []
    for level in LEVELS:
        group = [f for f in data.get("findings", []) if f["level"] == level]
        if group:
            parts.append(f'<h2><span class="{level}">{level}</span> {t["levels"][level]} ({len(group)})</h2>')
            parts += [finding(f, t, root) for f in group]
    areas = "".join(
        f'<li><b>{escape(a["name"])}</b><span class="{escape(a["status"])}">'
        f'{t["status"].get(a["status"], escape(a["status"]))}</span>'
        f'<span class="note">{escape(a.get("note", ""))}</span></li>' for a in data.get("areas", []))
    areas = f'<h2>{t["areas"]}</h2><ul class="areas">{areas}</ul>' if areas else ""
    is_open = any(f.get("status") != "fixed" for f in data.get("findings", []))
    bar = (f'<div class="bar"><output data-empty="{t["bar"]}"></output>'
           f'<button type="button" data-copy="{t["copy"]}" data-done="{t["copied"]}"></button></div>'
           f"<script>{JS}</script>") if is_open else ""
    app = escape(data.get("app", ""))
    meta = " · ".join(escape(str(data[k])) for k in ("device", "date") if data.get(k))
    return (f'<!DOCTYPE html><html lang="{lang}"><head><meta charset="utf-8">'
            f'<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">'
            f'<title>{app} {t["title"]}</title><style>{CSS}</style></head><body><main>'
            f'<h1>{app} {t["title"]}</h1><p class="meta">{meta}</p>'
            f'<p class="verdict">{escape(data.get("verdict", ""))}</p>{areas}'
            f'{"".join(parts) or "<p>" + t["none"] + "</p>"}'
            f'{plain_list(t["good"], data.get("good"))}{plain_list(t["not_checked"], data.get("not_checked"))}'
            f'</main>{bar}</body></html>')


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    source = Path(sys.argv[1])
    try:
        report = json.loads(source.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        sys.exit(f"error: cannot read {source}: {error}")
    issues = check(report, source.parent)
    if issues:
        sys.exit("Report not built. Fix these first:\n- " + "\n- ".join(issues))
    target = source.parent / "report.html"
    target.write_text(build(report, source.parent), encoding="utf-8")
    print(target)
