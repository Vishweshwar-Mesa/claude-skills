#!/usr/bin/env python3
"""Add a Download .skill link (dist/<name>.skill) and a last-updated date read from
skills/manifest.json to each skill's doc page and to its card on the landing page.
Idempotent: it replaces its own marked blocks, so it is safe to run on every build."""
import os, re

BASE = "https://vishweshwar-mesa.github.io/claude-skills"
ROOT = os.getcwd()
START, END = "<!--pkg-start-->", "<!--pkg-end-->"
BLOCK_RE = re.compile(re.escape(START) + r".*?" + re.escape(END), re.S)

DOC_JS = ("<script>fetch('%(b)s/skills/manifest.json',{cache:'no-cache'}).then(function(r){return r.json()})"
          ".then(function(m){var s=(m.skills||[]).filter(function(x){return x.name==='%(n)s'})[0];if(!s)return;"
          "var d=(s.updated||'').slice(0,10);document.getElementById('pkgdate').textContent="
          "'Last updated '+d+' \\u00b7 sha256 '+s.sha256.slice(0,12);"
          "document.querySelectorAll('footer span').forEach(function(e){"
          "if(/^Last updated/.test(e.textContent))e.textContent='Last updated '+d})}).catch(function(){})</script>")

LANDING_JS = ("<script>fetch('%(b)s/skills/manifest.json',{cache:'no-cache'}).then(function(r){return r.json()})"
              ".then(function(m){(m.skills||[]).forEach(function(s){document.querySelectorAll("
              "'.lu[data-skill=\"'+s.name+'\"]').forEach(function(e){e.textContent='Updated '+(s.updated||'').slice(0,10)})})})"
              ".catch(function(){})</script>")


def skills():
    d = os.path.join(ROOT, "skills")
    return sorted(n for n in os.listdir(d) if os.path.isfile(os.path.join(d, n, "SKILL.md")))


def patch_doc(name):
    p = os.path.join(ROOT, "docs", name, "index.html")
    if not os.path.isfile(p):
        return
    t = open(p, encoding="utf-8").read()
    t = BLOCK_RE.sub("", t)
    bar = (START + '<div id="pkgbar" style="display:flex;gap:14px;align-items:center;flex-wrap:wrap;'
           'margin:12px auto;max-width:960px;padding:10px 14px;border:1px solid var(--rule,#8886);'
           'border-radius:10px;font:13px/1.4 system-ui,sans-serif">'
           f'<a href="{BASE}/dist/{name}.skill" download style="font-weight:600">Download .skill</a>'
           '<span id="pkgdate" style="opacity:.75"></span></div>'
           + DOC_JS % {"b": BASE, "n": name} + END)
    i = t.find('<section class="hero"')
    if i < 0:
        i = t.find("<body>")
        i = i + len("<body>") if i >= 0 else 0
    t = t[:i] + bar + t[i:]
    open(p, "w", encoding="utf-8").write(t)


def patch_landing(names):
    p = os.path.join(ROOT, "index.html")
    if not os.path.isfile(p):
        return
    t = open(p, encoding="utf-8").read()
    t = BLOCK_RE.sub("", t)
    t = re.sub(r'<span class="lu"[^>]*></span>', "", t)
    for n in names:
        a = re.compile(r'(<a class="btn ghost" href="' + re.escape(f"{BASE}/dist/{n}.skill") + r'" download>Download \.skill</a>)')
        t = a.sub(r'\1<span class="lu" data-skill="' + n +
                  '" style="font-size:12px;opacity:.7;margin-left:8px"></span>', t)
    j = t.rfind("</body>")
    t = t[:j] + START + LANDING_JS % {"b": BASE} + END + t[j:]
    open(p, "w", encoding="utf-8").write(t)


if __name__ == "__main__":
    ns = skills()
    for n in ns:
        patch_doc(n)
    patch_landing(ns)
    print("pages patched for", ", ".join(ns))
