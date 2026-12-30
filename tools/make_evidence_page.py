#!/usr/bin/env python3
"""Build the chapter "evidence" (/evidence/ and /<lang>/evidence/ for all 22 languages).

The shell (header, background, footer, styles) is taken from the start page of each language, so
the chapter always looks like the site. The start pages are only read, never written.
Texts: tools/evidence_texts.json. Run again after a change of the start page or of the texts:

    python3 tools/make_evidence_page.py
"""
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HOST = "https://gravitverifier.space"
LANGS = {"de": ("/de", "Deutsch"), "fr": ("/fr", "Français"), "it": ("/it", "Italiano"), "en": ("", "English"), "es": ("/es", "Español"), "pt": ("/pt", "Português"), "pl": ("/pl", "Polski"), "cs": ("/cs", "Čeština"), "sk": ("/sk", "Slovenčina"), "sl": ("/sl", "Slovenščina"), "sr": ("/sr", "Српски"), "hu": ("/hu", "Magyar"), "lt": ("/lt", "Lietuvių"), "lv": ("/lv", "Latviešu"), "et": ("/et", "Eesti"), "sv": ("/sv", "Svenska"), "no": ("/no", "Norsk"), "uk": ("/uk", "Українська"), "be": ("/be", "Беларуская"), "ru": ("/ru", "Русский"), "ja": ("/ja", "日本語"), "ko": ("/ko", "한국어")}
TEXTS = json.loads((ROOT / "tools/evidence_texts.json").read_text(encoding="utf-8"))

CSS = """<style>
/* chapter "evidence" */
.gv .ev{padding:56px 0 72px;display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:clamp(32px,5vw,64px);align-items:center}
.gv .ev h1{font-size:clamp(32px,4.4vw,52px);line-height:1.1;text-wrap:balance}
.gv .ev-status{font-size:14px;color:var(--muted);margin:26px 0 0;max-width:600px}
.gv .ev-box{background:var(--card);border:1px solid var(--line);border-radius:22px;padding:clamp(18px,2.4vw,28px);box-shadow:0 0 60px var(--glow-soft);min-width:0}
.gv .ev-box fieldset{border:0;margin:0 0 22px;display:grid;gap:8px;min-width:0}
.gv .ev-box legend{font-weight:650;margin-bottom:10px}
.gv .ev-box label{display:flex;align-items:center;gap:10px;min-height:44px;padding:8px 14px;border:1px solid var(--line);border-radius:12px;cursor:pointer;font-size:16px}
.gv .ev-box label:has(:checked){border-color:var(--glow)}
.gv .ev-box input{accent-color:var(--glow);width:18px;height:18px;flex:none}
.gv .ev-row{margin-bottom:14px;font-size:15px}
.gv .ev-row>div:first-child{display:flex;flex-wrap:wrap;justify-content:space-between;gap:0 12px}
.gv .ev-row span:first-child{color:var(--muted)}
.gv .ev-seg{display:grid;grid-template-columns:repeat(3,1fr);gap:4px;margin-top:6px}
.gv .ev-seg i{height:12px;border-radius:3px;background:var(--glow)}
.gv .ev-seg i.gap{background:repeating-linear-gradient(135deg,var(--warn) 0 4px,transparent 4px 9px);outline:1px solid var(--warn);outline-offset:-1px}
.gv .ev-out{min-height:3.2em;margin:18px 0 12px;font-weight:650;color:var(--warn)}
.gv .ev-out.ok{color:var(--ok)}
.gv .ev-note{font-size:13.5px;color:var(--muted);margin:0}
.gv .ev :focus-visible{outline:3px solid var(--glow);outline-offset:3px}
.gv .ev2{padding:56px 0;border-top:1px solid var(--line)}
.gv .ev2 h2{max-width:22em;text-wrap:balance}
.gv .ev2>p{max-width:62ch}
.gv .ev-q{list-style:none;padding:0;margin:26px 0 0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px}
.gv .ev-q li{border:1px solid var(--line);border-radius:16px;padding:18px;display:flex;flex-direction:column;justify-content:space-between;gap:18px}
.gv .ev-q b{font-size:18px;line-height:1.3}
.gv .ev-q span{color:var(--muted);font-size:15px}
.gv .ev-q .us{background:var(--card);border:2px solid var(--glow);box-shadow:0 0 40px var(--glow-soft)}
.gv .ev-q .us span{color:var(--glow);font-weight:650}
.gv .ev-m{margin:26px 0 30px;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px 48px}
.gv .ev-m dt{display:flex;flex-wrap:wrap;align-items:baseline;gap:2px 12px;font-size:20px;font-weight:700}
.gv .ev-m code{font:500 14.5px var(--mono);color:var(--glow)}
.gv .ev-m dd{margin:6px 0 0;color:var(--muted);max-width:52ch}
.gv .ev-t th:not(:first-child),.gv .ev-t td:not(:first-child){width:19%}
.gv .ev-t td:last-child{color:var(--warn);font-weight:650}
.gv .ev-l{margin:22px 0 0;padding-left:22px;max-width:74ch}
.gv .ev-l li{margin:0 0 12px;padding-left:4px}
@media(max-width:860px){.gv .ev-q{grid-template-columns:repeat(2,minmax(0,1fr))}.gv .ev-m{grid-template-columns:minmax(0,1fr)}}
@media(max-width:560px){.gv .ev-q{grid-template-columns:minmax(0,1fr)}.gv .ev-q li{gap:4px;padding:14px 16px}.gv .ev-t{font-size:14px}.gv .ev-t th,.gv .ev-t td{padding:10px 6px;overflow-wrap:break-word}}
@media(max-width:860px){.gv .ev{grid-template-columns:minmax(0,1fr);padding-top:40px}}
</style>
"""

PLAN_CSS = """<style>
.gv .plan-grid{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin:22px 0 40px}
.gv .plan-grid .tag{display:inline-block;margin:0 0 12px;white-space:normal}
.gv .plan-grid .card p{margin:0 0 10px}
.gv .plan-grid .card p:last-child{margin-bottom:0}
.gv .plan-grid .card b{color:var(--text)}
@media(max-width:860px){.gv .plan-grid{grid-template-columns:1fr}}
.gv #plan .btns{margin-top:22px}
</style>
<style>.gv .path{list-style:none;padding:0;margin:18px 0 26px;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}.gv .path li{border:1px solid var(--glow);border-radius:14px;padding:12px 16px}.gv .path b{display:block;font-size:15px}.gv .path span{color:var(--muted);font-size:14.5px}@media(max-width:860px){.gv .path{grid-template-columns:minmax(0,1fr)}}</style>
"""

SCRIPT = """<script>
(function(){var box=document.querySelector('.ev-box'),out=box.querySelector('.ev-out'),
level=box.querySelector('.ev-level'),gap=box.querySelector('[data-gap]');
function draw(){var ok=box.querySelector('input:checked').value==='3';
level.textContent=ok?box.dataset.l3:box.dataset.l2;gap.className=ok?'':'gap';
out.textContent=ok?box.dataset.yes:box.dataset.no;out.classList.toggle('ok',ok);}
box.addEventListener('change',draw);draw();})();
</script>
"""


def one(pattern, text, flags=re.S):
    found = re.findall(pattern, text, flags)
    if len(found) != 1:
        raise SystemExit(f"expected one match, found {len(found)}: {pattern}")
    return found[0]


def main_block(t, prefix):
    e = {k: html.escape(v) for k, v in t.items() if isinstance(v, str)}
    row = lambda name, level, gap="": (
        f'    <div class="ev-row"><div><span>{e[name]}</span>{level}</div>'
        f'<div class="ev-seg" aria-hidden="true"><i></i><i></i><i{gap}></i></div></div>\n')
    fact = f"<span>{e['l3']}</span>"
    return f"""<main><div class="gv">
<div class="ev">
  <div>
    <h1>{e['h1']}</h1>
    <p class="lead">{e['sub']}</p>
    <div class="btns"><a class="btn btn1" href="/sandbox/">{e['cta']}</a><a class="btn btn2" href="https://gravitopennetwork.org/check-us/">{e['cta2']}</a></div>
    <p class="ev-status">{e['status']}</p>
  </div>
  <div class="ev-box" data-l2="{e['l2']}" data-l3="{e['l3']}" data-yes="{e['yes']}" data-no="{e['no']}">
    <fieldset><legend>{e['pick']}</legend>
      <label><input type="radio" name="ev" value="2" checked>{e['c1']}</label>
      <label><input type="radio" name="ev" value="2">{e['c2']}</label>
      <label><input type="radio" name="ev" value="3">{e['c3']}</label>
    </fieldset>
{row('claimed', fact)}{row('supported', f'<span class="ev-level">{e["l2"]}</span>', ' class="gap" data-gap')}{row('required', fact)}    <p class="ev-out" aria-live="polite">{e['no']}</p>
    <p class="ev-note">{e['note']}</p>
  </div>
</div>
<div class="ev2">
  <h2>{e['q_h']}</h2>
  <p class="muted">{e['q_p']}</p>
  <ol class="ev-q">
    <li><b>{e['q1']}</b><span>{e['a1']}</span></li>
    <li><b>{e['q2']}</b><span>{e['a2']}</span></li>
    <li class="us"><b>{e['q3']}</b><span>{e['a3']}</span></li>
    <li><b>{e['q4']}</b><span>{e['a4']}</span></li>
  </ol>
</div>
<div class="ev2">
  <h2>{e['m_h']}</h2>
  <dl class="ev-m">
    <div><dt>{e['m1']} <code>{e['m1f']}</code></dt><dd>{e['m1p']}</dd></div>
    <div><dt>{e['m2']} <code>{e['m2f']}</code></dt><dd>{e['m2p']}</dd></div>
  </dl>
  <table class="ev-t">
    <thead><tr><th scope="col">{e['th']}</th><th scope="col">{e['m1']}</th><th scope="col">{e['m2']}</th><th scope="col">{e['res']}</th></tr></thead>
    <tbody><tr><td>{e['r1']}</td><td>1</td><td>1</td><td>{e['stop']}</td></tr>
    <tr><td>{e['r2']}</td><td>0</td><td>1</td><td>{e['stop']}</td></tr></tbody>
  </table>
  <p class="ev-status">{e['steps']}</p>
</div>
{plan_block(t, prefix)}</div></main>
"""


def plan_block(t, prefix):
    """What Gravit cannot do yet, and when it will (30 Dec 2026). Texts in t["plan"] are HTML-ready."""
    p = t["plan"]
    path = "".join(f"<li><b>{a}</b><span>{b}</span></li>" for a, b in p["path"])
    cards = "".join(f"""    <div class="card">
      <h3>{h}</h3>
      <span class="tag t-plan">{tag}</span>
      <p>{lim}</p>
      <p><b>{p['how']}</b> {how}</p>
      <p><b>{p['done']}</b> {done}</p>
      <p><b>{p['rem']}</b> {rem}</p>
    </div>
""" for h, tag, lim, how, done, rem in p["cards"])
    work = "".join(f"    <li><b>{a}</b> {b}</li>\n" for a, b in p["w"])
    return f"""<div class="ev2" id="plan">
  <h2>{p['h']}</h2>
  <p class="muted">{p['intro']}</p>
  <p class="kicker">{p['path_h']}</p><ol class="path">{path}</ol>
  <div class="plan-grid">
{cards}  </div>
  <h2>{p['w_h']}</h2>
  <p class="muted">{p['w_p']}</p>
  <ul class="ev-l">
{work}  </ul>
  <div class="btns">
    <a class="btn btn1" href="{prefix}/contact/">{p['btn1']}</a>
    <a class="btn btn2" href="https://github.com/gon-foundation">{p['btn2']}</a>
  </div>
</div>
"""


def build(lang):
    prefix, _ = LANGS[lang]
    t = TEXTS[lang]
    home = (ROOT / prefix.strip("/") / "index.html").read_text(encoding="utf-8")
    url = f"{HOST}{prefix}/evidence/"
    title, desc = html.escape(t["title"]), html.escape(t["description"])

    head = one(r"^(.*?</head>)", home)
    head = re.sub(r"<title>.*?</title>", lambda m: f"<title>{title}</title>", head, flags=re.S)
    head = re.sub(r'(<meta (?:name="description"|property="og:description") content=")[^"]*', lambda m: m[1] + desc, head)
    head = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m[1] + title, head)
    head = re.sub(r'(<meta property="og:url" content=")[^"]*', lambda m: m[1] + url, head)
    head = re.sub(r'(<link rel="canonical" href=")[^"]*', lambda m: m[1] + url, head)
    head = re.sub(r'<link rel="alternate" hreflang=[^>]*>\n?', "", head)
    head = re.sub(r'<style id="l1-tiles[^>]*>.*?</style>', "", head, flags=re.S)
    alternates = "".join(f'<link rel="alternate" hreflang="{l}" href="{HOST}{p}/evidence/">\n' for l, (p, _) in LANGS.items())
    head = head.replace("</head>", alternates + CSS + PLAN_CSS + "</head>")

    top = one(r"</head>(.*?)<main>", home)
    menu = "".join(f'<a href="{p}/evidence/" lang="{l}" hreflang="{l}"{" aria-current=" + chr(34) + "true" + chr(34) if l == lang else ""}>{n}</a>'
                   for l, (p, n) in LANGS.items())
    top = re.sub(r"(</summary><div>).*?(</div></details>)", lambda m: m[1] + menu + m[2], top, flags=re.S)
    foot = one(r"(<footer>.*?</footer>)", home)
    page = (head + top + main_block(t, prefix) + foot + "\n</div>\n" + SCRIPT
            + '<script src="/share/gravit-family.js" defer></script>\n</body>\n</html>\n')
    page = re.sub(r'((?:href|src)=")#', lambda m: f"{m[1]}{prefix}/#", page)
    page = re.sub(r'((?:href|src|srcset)=")(?!/|https?:|#|mailto:)', r"\1/", page)
    page = page.replace(", img/", ", /img/")

    target = ROOT / prefix.strip("/") / "evidence" / "index.html"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(page, encoding="utf-8")
    print(target.relative_to(ROOT), len(page))


if __name__ == "__main__":
    assert all(set(t) == set(TEXTS["en"]) for t in TEXTS.values()), "a language lacks a text"
    for lang in LANGS:
        build(lang)
