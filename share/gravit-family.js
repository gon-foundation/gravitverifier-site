/* Gravit family overview card (9 Dec 2026; 22 Dec 2026: gravit.space as the first tile,
   and a small "Gravit family" line on pages without a footer label). The label opens
   a card with all Gravit sites and a link to gravit.space. */
(function () {
  var T = [
    ["https://gravit.space/", "Gravit", "All our projects in one place. Start here, come back here.", "gravit.space"],
    ["https://gon.foundation", "Foundation", "Who we are, our principles and our news.", "gon.foundation"],
    ["https://gravitopennetwork.org/", "Network", "The technical site: products, mainnet, trust and releases.", "gravitopennetwork.org"],
    ["https://gravitverifier.space", "Verifier", "The hosted verifier: free key, sandbox in the browser, plans.", "gravitverifier.space"],
    ["https://gravitpath.world", "Path", "A verified route from who you are to what you may do.", "gravitpath.world"],
    ["https://gravit.world/manifest/", "Education", "The manifesto and the first four lessons.", "gravit.world"],
    ["https://docs.gravitopennetwork.org", "Docs and SDK", "Your first check in five minutes, in Python or TypeScript.", "docs.gravitopennetwork.org"],
    ["https://github.com/gon-foundation", "Code", "Open source under Apache-2.0, with published test vectors.", "github.com/gon-foundation"],
    ["https://datatracker.ietf.org/doc/draft-gravit-gevp/", "Standard", "The protocol as an Internet-Draft at the IETF.", "datatracker.ietf.org"]
  ];
  var CSS =
    ".family .gf-btn{all:unset;cursor:pointer;color:#4fc3f7;font:inherit;letter-spacing:inherit;text-transform:inherit;border-bottom:1px dotted rgba(79,195,247,.6)}" +
    ".family .gf-btn:hover,.family .gf-btn:focus-visible{color:#fff;border-bottom-color:#fff}" +
    "dialog.gf{box-sizing:border-box;margin:auto;border:1px solid rgba(100,180,255,.25);border-radius:20px;padding:0;max-width:min(1000px,calc(100vw - 32px));width:100%;max-height:calc(100vh - 32px);" +
    "background:#020a1a;color:#e8f1ff;box-shadow:0 30px 80px rgba(0,0,0,.6);font:16px/1.5 -apple-system,BlinkMacSystemFont,'Segoe UI',Inter,Roboto,Helvetica,Arial,sans-serif;text-transform:none;letter-spacing:normal;text-align:left}" +
    "dialog.gf::backdrop{background:rgba(1,6,18,.72);backdrop-filter:blur(4px)}" +
    ".gf-in{padding:28px clamp(16px,3vw,32px) 26px;overflow:auto;max-height:calc(100vh - 34px);box-sizing:border-box}" +
    ".gf-head{display:flex;align-items:flex-start;justify-content:space-between;gap:16px;margin:0 0 6px}" +
    ".gf-kick{text-transform:uppercase;letter-spacing:.14em;font-size:12px;color:#4fc3f7;margin:0 0 6px}" +
    ".gf h2{font-size:24px;margin:0;font-weight:700;color:#fff}" +
    ".gf-lead{color:rgba(200,220,255,.72);font-size:15px;margin:6px 0 20px}" +
    ".gf-x{all:unset;cursor:pointer;width:36px;height:36px;border-radius:50%;display:grid;place-items:center;color:rgba(200,220,255,.8);border:1px solid rgba(100,180,255,.25);flex:none;font-size:20px;line-height:1}" +
    ".gf-x:hover,.gf-x:focus-visible{color:#fff;border-color:rgba(120,190,255,.6)}" +
    ".gf-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(210px,100%),1fr));gap:14px}" +
    ".gf-grid a{display:block;text-decoration:none;color:inherit;background:rgba(4,16,38,.72);border:1px solid rgba(100,180,255,.18);border-radius:14px;padding:18px 18px 16px;transition:transform .18s ease,border-color .18s ease,box-shadow .18s ease}" +
    ".gf-grid a:hover,.gf-grid a:focus-visible{transform:translateY(-4px);border-color:rgba(120,190,255,.55);box-shadow:0 10px 30px rgba(20,90,200,.28);outline:none}" +
    ".gf-grid a[aria-current]{border-color:rgba(79,195,247,.6)}" +
    ".gf-grid b{display:block;font-size:17px;color:#fff;margin:0 0 4px}" +
    ".gf-grid span{display:block;color:rgba(200,220,255,.72);font-size:14px;margin:0 0 10px}" +
    ".gf-grid i{font-style:normal;color:#4fc3f7;font-size:12.5px;letter-spacing:.04em;word-break:break-all}" +
    ".gf-foot{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:12px;margin:22px 0 0}" +
    ".gf-foot small{color:rgba(200,220,255,.6);font-size:13px}" +
    ".gf-open{display:inline-block;text-decoration:none;color:#020a1a;background:#4fc3f7;border-radius:999px;padding:10px 20px;font-weight:600;font-size:15px;transition:transform .18s ease,background .18s ease}" +
    ".gf-open:hover,.gf-open:focus-visible{transform:translateY(-2px);background:#8fdcff;outline:none}" +
    ".gf-fb{text-align:center;padding:26px 16px 30px;font:14px/1.5 -apple-system,BlinkMacSystemFont,'Segoe UI',Inter,Roboto,Helvetica,Arial,sans-serif;opacity:.8}" +
    ".gf-fb .gf-btn{all:unset;cursor:pointer;color:inherit;border-bottom:1px dotted currentColor}" +
    ".gf-fb a{color:inherit}" +
    ".gf-fb .gf-btn:hover,.gf-fb .gf-btn:focus-visible,.gf-fb a:hover{opacity:1;border-bottom-style:solid}" +
    "@media (prefers-reduced-motion:reduce){.gf-grid a,.gf-open{transition:none}.gf-grid a:hover,.gf-open:hover{transform:none}}";

  function esc(s) { return s.replace(/&/g, "&amp;").replace(/</g, "&lt;"); }
  var dlg = null;
  function build() {
        dlg = document.createElement("dialog"); dlg.className = "gf"; dlg.setAttribute("aria-labelledby", "gf-title");
    var host = location.hostname.replace(/^www\./, "");
    var tiles = T.map(function (t) {
      var cur = t[3] === host ? ' aria-current="page"' : "";
      return '<a href="' + t[0] + '"' + cur + "><b>" + esc(t[1]) + "</b><span>" + esc(t[2]) + "</span><i>" + esc(t[3]) + "</i></a>";
    }).join("");
    dlg.innerHTML =
      '<div class="gf-in"><div class="gf-head"><div><p class="gf-kick">Gravit family</p>' +
      '<h2 id="gf-title">Gravit</h2></div><button class="gf-x" type="button" aria-label="Close">×</button></div>' +
      '<p class="gf-lead">Decisions about AI evidence that anyone can recheck.</p>' +
      '<nav class="gf-grid" aria-label="Gravit family">' + tiles + "</nav>" +
      '<div class="gf-foot"><small>Gravit Open Network Foundation Zurich</small>' +
      '<a class="gf-open" href="https://gravit.space/">Open gravit.space →</a></div></div>';
    document.body.appendChild(dlg);
    dlg.querySelector(".gf-x").addEventListener("click", function () { dlg.close(); });
    dlg.addEventListener("click", function (e) { if (e.target === dlg) dlg.close(); });
  }
  function open(e) {
    if (e) e.preventDefault();
    if (!dlg) build();
    if (typeof dlg.showModal === "function") dlg.showModal(); else location.href = "https://gravit.space/";
  }
  function init() {
    var st = document.createElement("style"); st.textContent = CSS; document.head.appendChild(st);
    var labels = document.querySelectorAll(".family-label");
    if (!labels.length) {
      var fb = document.createElement("div"); fb.className = "gf-fb";
      fb.innerHTML = '<span class="family-label">Gravit family</span> · <a href="https://gravit.space/">gravit.space</a>';
      document.body.appendChild(fb);
      labels = fb.querySelectorAll(".family-label");
    }
    for (var i = 0; i < labels.length; i++) {
      var l = labels[i], b = document.createElement("button");
      var row = l.parentNode;
      if (row && !row.querySelector('a[href^="https://gravit.space"]') && !row.classList.contains("gf-fb")) {
        var gs = document.createElement("a"); gs.href = "https://gravit.space/"; gs.textContent = "gravit.space";
        if (location.hostname.replace(/^www\./, "") === "gravit.space") gs.setAttribute("aria-current", "true");
        row.insertBefore(gs, l.nextSibling);
        row.insertBefore(document.createTextNode(" "), gs);
      }
      b.type = "button"; b.className = "family-label gf-btn"; b.textContent = l.textContent;
      b.setAttribute("aria-haspopup", "dialog"); b.title = "All Gravit sites";
      b.addEventListener("click", open);
      l.parentNode.replaceChild(b, l);
    }
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init); else init();
})();
