#!/usr/bin/env python3
"""Build the chapter "evidence" (/evidence/ and /de/, /fr/, /it/ + evidence/).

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
LANGS = {"en": ("", "English"), "de": ("/de", "Deutsch"), "fr": ("/fr", "Français"), "it": ("/it", "Italiano")}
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
@media(max-width:860px){.gv .ev{grid-template-columns:minmax(0,1fr);padding-top:40px}}
</style>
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


def main_block(t):
    e = {k: html.escape(v) for k, v in t.items()}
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
</div></main>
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
    head = head.replace("</head>", alternates + CSS + "</head>")

    top = one(r"</head>(.*?)<main>", home)
    menu = "".join(f'<a href="{p}/evidence/" lang="{l}" hreflang="{l}"{" aria-current=" + chr(34) + "true" + chr(34) if l == lang else ""}>{n}</a>'
                   for l, (p, n) in LANGS.items())
    top = re.sub(r"(</summary><div>).*?(</div></details>)", lambda m: m[1] + menu + m[2], top, flags=re.S)
    foot = one(r"(<footer>.*?</footer>)", home)
    page = (head + top + main_block(t) + foot + "\n</div>\n" + SCRIPT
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
