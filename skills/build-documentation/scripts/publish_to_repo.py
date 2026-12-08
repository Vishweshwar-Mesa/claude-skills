#!/usr/bin/env python3
"""File one documented skill, bot or agent into a local clone of the shared repo and refresh the index.

Usage:
  python3 publish_to_repo.py REPO_DIR SOURCE_FOLDER DOC_SPEC.json [--kind skill|bot|agent]
  python3 publish_to_repo.py REPO_DIR --new bot|agent NAME

Layout (one folder per thing, so the repo scales by adding folders, never by editing old ones):
  skills/<name>/   source (SKILL.md, references, scripts)      dist/<name>.skill  install zip
  docs/<name>/     doc.spec.json, index.html, README.md        (skills only)
  bots/<name>/     source/templates + doc/ (spec, page, README)
  agents/<name>/   source/templates + doc/ (spec, page, README)
  README.md        index with three tables, rebuilt from every folder every time

Nothing is committed or pushed; the caller does that. Run scrub_pii.py first and pass scrubbed input:
this script publishes whatever it is given. Skips __pycache__, .git, .env*, config.json, *.local.*.
--new copies bots/_template or agents/_template (or a built-in starter) to a new folder.
"""
import json
import os
import re
import shutil
import subprocess
import sys

here = os.path.dirname(os.path.abspath(__file__))
assets = os.path.join(os.path.dirname(here), "assets")
IGN = shutil.ignore_patterns("__pycache__", ".git", ".env*", "*.pyc", "config.json", "*.local.*")
KINDS = {"skill": "skills", "bot": "bots", "agent": "agents", "project": "projects"}

STARTER_README = """# {name} ({kind})

One paragraph: what it does and who it is for.

- Doc page: [doc/index.html](doc/index.html)
- Config: copy [config.example.json](config.example.json) to config.json (git-ignored) and fill it in. Never commit real values.
- Created by <creator>. Feedback and issues: <feedback link>
"""
STARTER_CONFIG = {"_note": "Copy to config.json (git-ignored). Use {{PLACEHOLDER}} names for every account detail.",
                  "OWNER_NAME": "Your Name", "ALERT_EMAIL": "you@example.com", "TIMEZONE": "Asia/Kolkata"}


def headline(folder):
    """One-line description for the index: doc spec headline, else first prose line of README.md."""
    for sp in (os.path.join(folder, "doc", "doc.spec.json"), os.path.join(folder, "doc.spec.json")):
        if os.path.exists(sp):
            return json.load(open(sp)).get("headline", ""), json.load(open(sp))
    rd = os.path.join(folder, "README.md")
    if os.path.exists(rd):
        for line in open(rd, encoding="utf-8"):
            line = line.strip()
            if line and not line.startswith(("#", "-", "|", ">", "`")):
                return line, {}
    return "", {}


def links(repo, kind, n):
    base = {"skill": f"docs/{n}", "bot": f"bots/{n}/doc", "agent": f"agents/{n}/doc", "project": f"projects/{n}/doc"}[kind]
    out = []
    if os.path.exists(os.path.join(repo, base, "README.md")):
        out.append(f"[doc]({base}/README.md) · [page]({base}/index.html)")
    elif kind != "skill":
        out.append(f"[doc]({KINDS[kind]}/{n}/README.md)")
        if os.path.exists(os.path.join(repo, KINDS[kind], n, "index.html")):
            out[-1] += f" · [page]({KINDS[kind]}/{n}/index.html)"
    if kind != "skill" and os.path.isdir(os.path.join(repo, KINDS[kind], n, "tasks")):
        out.append(f"[templates]({KINDS[kind]}/{n}/tasks/README.md)")
    return " · ".join(out)


def rebuild_index(repo):
    creator, feedback = "", ""
    sections = []
    for kind, folder in KINDS.items():
        root = os.path.join(repo, folder)
        rows = []
        if os.path.isdir(root):
            for n in sorted(os.listdir(root)):
                p = os.path.join(root, n)
                if not os.path.isdir(p) or n.startswith("_"):
                    continue
                if kind == "skill" and not os.path.exists(os.path.join(p, "SKILL.md")):
                    continue
                text, spec = headline(p if kind != "skill" else os.path.join(repo, "docs", n))
                creator = creator or spec.get("creator", "")
                feedback = feedback or spec.get("feedback_url", "")
                z = f"[zip](dist/{n}.skill)" if kind == "skill" and os.path.exists(os.path.join(repo, "dist", n + ".skill")) else ""
                upd = spec.get("updated", "")
                if kind == "skill":
                    rows.append(f"| `{n}` | {text} | {links(repo, kind, n)} | {z} | {upd} |")
                else:
                    rows.append(f"| `{n}` | {text} | {links(repo, kind, n)} |")
        sections.append((kind, rows))
    out = ["# Skills, bots and agents\n"]
    site = pages_url(feedback)
    if site:
        out.append(f"**Open the docs: {site}** (one page per skill, bot and agent, no file browsing).\n")
    if creator:
        out.append(f"Created by {creator}." + (f" Feedback and issues: {feedback}" if feedback else "") + "\n")
    out.append("Each thing lives in its own folder with a Mondae-style doc (why, how, component map, stack, tests, replicate). "
               "Add one by running the build-documentation skill, never by hand-editing generated docs.\n")
    names = {"skill": "Skills", "bot": "Bots", "agent": "Agents", "project": "Projects"}
    for kind, rows in sections:
        out.append(f"## {names[kind]}")
        if not rows:
            out.append(f"None filed here yet. Each gets its own `{KINDS[kind]}/<name>/` folder.\n")
            continue
        if kind == "skill":
            out.append("| Skill | What it does | Docs | Install | Updated |\n|---|---|---|---|---|")
        else:
            out.append(f"| {names[kind][:-1]} | What it does | Docs |\n|---|---|---|")
        out.append("\n".join(rows) + "\n")
    out.append("## Install a skill\nDownload `dist/<name>.skill`, then add it in your Claude app under Settings, Skills. "
               "Each doc has a Replicate section with the exact steps and the files.\n")
    out.append("## Reuse a bot or agent\nCopy its folder, copy `config.example.json` to `config.json` (git-ignored), fill the `{{PLACEHOLDER}}` values, and follow its README. "
               "Real accounts, ids and keys never go in this repo.\n")
    out.append("## Update rules\nSee `AGENTS.md`. Every change updates `CHANGELOG.md` and `docs/PROJECT_CONTEXT.md` first, then commits and pushes.\n")
    open(os.path.join(repo, "README.md"), "w", encoding="utf-8").write("\n".join(out))
    site_index(repo)
    return sum(len(r) for _, r in sections)


def pages_url(feedback):
    m = re.match(r"https://github\.com/([^/]+)/([^/]+)", feedback or "")
    return f"https://{m.group(1).lower()}.github.io/{m.group(2)}/" if m else ""


def collect(repo):
    """Every filed thing: kind, name, headline, page path, zip path, source folder."""
    items, creator, feedback = [], "", ""
    for kind, folder in KINDS.items():
        root = os.path.join(repo, folder)
        if not os.path.isdir(root):
            continue
        for n in sorted(os.listdir(root)):
            p = os.path.join(root, n)
            if not os.path.isdir(p) or n.startswith("_"):
                continue
            if kind == "skill" and not os.path.exists(os.path.join(p, "SKILL.md")):
                continue
            text, spec = headline(p if kind != "skill" else os.path.join(repo, "docs", n))
            creator = creator or spec.get("creator", "")
            feedback = feedback or spec.get("feedback_url", "")
            cands = [f"docs/{n}/index.html"] if kind == "skill" else [f"{folder}/{n}/doc/index.html", f"{folder}/{n}/index.html"]
            if kind == "project":
                text, spec = headline(p)
            page = next((c for c in cands if os.path.exists(os.path.join(repo, c))), "")
            z = f"dist/{n}.skill" if kind == "skill" and os.path.exists(os.path.join(repo, "dist", n + ".skill")) else ""
            items.append(dict(kind=kind, name=n, text=text, page=page, zip=z, src=f"{folder}/{n}", ext=spec.get("repo_url", ""), updated=spec.get("updated", "")))
    return items, creator, feedback


def site_index(repo):
    """Root index.html: a landing page so people open the docs instead of browsing files (GitHub Pages serves it)."""
    items, creator, feedback = collect(repo)
    esc = lambda t: (t or "").replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")
    names = {"skill": "Skills", "bot": "Bots", "agent": "Agents", "project": "Projects"}
    base = pages_url(feedback)  # absolute links, so the page also works when opened from a download, an email or a chat preview
    repo_url = re.sub(r"/issues/?$", "", feedback or "")  # folders have no page on GitHub Pages, so Source goes to github.com
    blocks = []
    for kind in KINDS:
        cards = []
        for it in [i for i in items if i["kind"] == kind]:
            acts = []
            if it["page"]:
                acts.append(f'<a class="btn" href="{esc(base + it["page"])}">Open the doc</a>')
            if it["zip"]:
                acts.append(f'<a class="btn ghost" href="{esc(base + it["zip"])}" download>Download .skill</a>')
            if it.get("ext"):
                acts.append(f'<a class="btn ghost" href="{esc(it["ext"])}">GitHub repo</a>')
            elif repo_url:
                acts.append(f'<a class="btn ghost" href="{esc(repo_url)}/tree/main/{esc(it["src"])}">Source</a>')
            cards.append(f'<div class="card" data-kind="{kind}" data-text="{esc((it["name"] + " " + it["text"]).lower())}"><h3>{esc(it["name"])}</h3><p>{esc(it["text"])}</p><div class="acts">{"".join(acts)}</div></div>')
        body = "".join(cards) or f'<p class="none">None filed yet.</p>'
        blocks.append(f'<section><h2>{names[kind]}</h2><div class="grid">{body}</div></section>')
    credit = f'<p class="credit">Created by <strong>{esc(creator)}</strong>' + (f' &middot; <a href="{esc(feedback)}">Feedback and issues</a>' if feedback else "") + "</p>" if creator else ""
    html = ("<!DOCTYPE html><html lang=\"en\"><head><meta charset=\"utf-8\"><meta name=\"viewport\" content=\"width=device-width,initial-scale=1\">"
            "<title>Skills, bots and agents</title>"
            "<style>:root{--bg:#11161D;--s:#182029;--fg:#E8E3D8;--dim:#9AA3AD;--rule:#2A3440;--ac:#D9A14D;color-scheme:dark}"
            "@media(prefers-color-scheme:light){:root{--bg:#F0EEE8;--s:#fff;--fg:#1C2127;--dim:#5B6670;--rule:#D8D3C6;--ac:#B4793A;color-scheme:light}}"
            "*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--fg);font:16px/1.55 system-ui,sans-serif;padding:0 20px}"
            ".w{max-width:980px;margin:0 auto;padding:48px 0 60px}h1{font:600 clamp(1.8rem,5vw,2.6rem)/1.15 Georgia,serif;margin:0 0 10px}"
            "h2{font:600 1.3rem Georgia,serif;margin:34px 0 12px;border-top:1px solid var(--rule);padding-top:22px}"
            ".lead{color:var(--dim);max-width:62ch}.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:14px}"
            ".card{background:var(--s);border:1px solid var(--rule);border-radius:12px;padding:16px;display:flex;flex-direction:column;gap:8px}"
            ".card h3{margin:0;font:600 1rem ui-monospace,monospace}.card p{margin:0;color:var(--dim);font-size:.88rem;flex:1}"
            ".acts{display:flex;gap:8px;flex-wrap:wrap}.btn{background:var(--ac);color:#11161D;text-decoration:none;font-size:.82rem;font-weight:600;padding:6px 12px;border-radius:8px}"
            ".btn.ghost{background:transparent;color:var(--ac);border:1px solid var(--rule)}.none,.credit{color:var(--dim);font-size:.88rem}.ctl{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin:18px 0 4px}#q{flex:1 1 240px;background:var(--s);color:var(--fg);border:1px solid var(--rule);border-radius:10px;padding:10px 14px;font:inherit}.chip{background:var(--s);color:var(--fg);border:1px solid var(--rule);border-radius:999px;padding:6px 14px;font:inherit;font-size:.85rem;cursor:pointer;margin-right:6px}.chip.on{background:var(--ac);color:#11161D;border-color:var(--ac);font-weight:600}.card.hide,section.hide{display:none}a{color:var(--ac)}</style></head><body><div class=\"w\">"
            "<h1>Skills, bots, agents and projects</h1><p class=\"lead\">Each one has a doc that explains why it exists, how it works, how it was tested and how to copy it. Open the doc; the source and install files are one click away.</p>"
            "<div class=\"ctl\"><input id=\"q\" type=\"search\" placeholder=\"Search skills, bots, agents and projects\" aria-label=\"Search\"><div id=\"chips\"><button class=\"chip on\" data-k=\"all\">All</button><button class=\"chip\" data-k=\"skill\">Skills</button><button class=\"chip\" data-k=\"bot\">Bots</button><button class=\"chip\" data-k=\"agent\">Agents</button><button class=\"chip\" data-k=\"project\">Projects</button></div><span id=\"n\" class=\"none\"></span></div>"
            + "".join(blocks) + credit + "</div><script>(function(){var q=document.getElementById('q'),k='all',n=document.getElementById('n');function f(){var v=q.value.trim().toLowerCase(),c=0;document.querySelectorAll('.card').forEach(function(d){var ok=(k=='all'||d.dataset.kind==k)&&(!v||d.dataset.text.indexOf(v)>-1);d.classList.toggle('hide',!ok);if(ok)c++});document.querySelectorAll('section').forEach(function(s){s.classList.toggle('hide',!s.querySelector('.card:not(.hide)')&&(v||k!='all'))});n.textContent=c+' shown'}q.addEventListener('input',f);document.getElementById('chips').addEventListener('click',function(e){var b=e.target.closest('.chip');if(!b)return;k=b.dataset.k;document.querySelectorAll('.chip').forEach(function(x){x.classList.toggle('on',x===b)});f()});f()})()</script></body></html>")
    open(os.path.join(repo, "index.html"), "w", encoding="utf-8").write(html)
    open(os.path.join(repo, ".nojekyll"), "w").write("")
    return len(items)


def new_entry(repo, kind, name):
    if kind not in ("bot", "agent"):
        sys.exit("--new takes bot or agent")
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", name):
        sys.exit("name: lowercase letters, digits and hyphens only")
    dst = os.path.join(repo, KINDS[kind], name)
    if os.path.exists(dst):
        sys.exit(dst + " already exists")
    tpl = os.path.join(repo, KINDS[kind], "_template")
    if os.path.isdir(tpl):
        shutil.copytree(tpl, dst, ignore=IGN)
    else:
        os.makedirs(dst)
        open(os.path.join(dst, "README.md"), "w").write(STARTER_README.format(name=name, kind=kind))
        json.dump(STARTER_CONFIG, open(os.path.join(dst, "config.example.json"), "w"), indent=2)
    for r, _, fs in os.walk(dst):
        for f in fs:
            p = os.path.join(r, f)
            if f.endswith((".md", ".json")):
                s = open(p, encoding="utf-8").read().replace("{name}", name).replace("<name>", name)
                open(p, "w", encoding="utf-8").write(s)
    with open(os.path.join(repo, ".gitignore"), "a+") as g:
        g.seek(0)
        if "config.json" not in g.read():
            g.write("config.json\n.env\n*.local.*\n")
    print(f"created {kind} folder {dst}; fill it in, then publish with --kind {kind}")


def publish(repo, source, spec_path, kind):
    repo, source = os.path.abspath(repo), os.path.abspath(source)
    name = os.path.basename(source.rstrip("/"))
    spec = json.load(open(spec_path))
    sys.path.insert(0, assets)
    import render_doc as R
    if kind == "skill":
        if not os.path.exists(os.path.join(source, "SKILL.md")):
            sys.exit("SKILL.md missing in " + source)
        dst = os.path.join(repo, "skills", name)
        if os.path.abspath(dst) != source:  # re-publishing in place must never delete its own source
            if os.path.exists(dst):
                shutil.rmtree(dst)
            shutil.copytree(source, dst, ignore=IGN)
        os.makedirs(os.path.join(repo, "dist"), exist_ok=True)
        subprocess.run([sys.executable, os.path.join(here, "package_bundle.py"), dst,
                        os.path.join(repo, "dist", name + ".skill")], check=True, stdout=subprocess.DEVNULL)
        d = os.path.join(repo, "docs", name)
    else:
        dst = os.path.join(repo, KINDS[kind], name)
        os.makedirs(dst, exist_ok=True)
        if os.path.abspath(dst) != source:
            shutil.copytree(source, dst, ignore=IGN, dirs_exist_ok=True)
        d = os.path.join(dst, "doc")
    os.makedirs(d, exist_ok=True)
    json.dump(spec, open(os.path.join(d, "doc.spec.json"), "w"), indent=1)
    open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(R.render(spec))
    open(os.path.join(d, "README.md"), "w", encoding="utf-8").write(R.render_md(spec))
    n = rebuild_index(repo)
    print(f"published {kind} {name}: {os.path.relpath(dst, repo)}, docs in {os.path.relpath(d, repo)}, index ({n} rows)")


if __name__ == "__main__":
    a = sys.argv[1:]
    if "--new" in a:
        i = a.index("--new")
        if len(a) < i + 3 or i != 1:
            sys.exit(__doc__)
        new_entry(a[0], a[i + 1], a[i + 2])
        sys.exit(0)
    kind = "skill"
    if "--kind" in a:
        i = a.index("--kind")
        kind = a[i + 1]
        a = a[:i] + a[i + 2:]
        if kind not in KINDS:
            sys.exit("kind: skill, bot, agent or project")
    if len(a) < 3:
        sys.exit(__doc__)
    publish(a[0], a[1], a[2], kind)
