#!/usr/bin/env python3
"""Copy one documented skill (or build) into a local clone of the skills repo and refresh the index.

Usage:
  python3 publish_to_repo.py REPO_DIR SKILL_FOLDER DOC_SPEC.json [--render PATH_TO_render_doc.py]

What it does (nothing is committed or pushed; the caller does that):
  1. skills/<name>/          <- copy of the skill folder (SKILL.md, references, scripts)
  2. dist/<name>.skill       <- installable zip (one top folder), via package_bundle.py
  3. docs/<name>/            <- doc.spec.json, index.html (Mondae-style page), README.md
  4. README.md (repo root)   <- index table rebuilt from every docs/*/doc.spec.json
Run scrub_pii.py first and pass the scrubbed folder and spec: this script publishes whatever it is given.
Skips __pycache__, .git and .env files. Fails if SKILL.md is missing.
"""
import json
import os
import shutil
import subprocess
import sys

here = os.path.dirname(os.path.abspath(__file__))
assets = os.path.join(os.path.dirname(here), "assets")


def main(repo, skill, spec_path, render=None):
    repo, skill = os.path.abspath(repo), os.path.abspath(skill)
    name = os.path.basename(skill)
    if not os.path.exists(os.path.join(skill, "SKILL.md")):
        sys.exit("SKILL.md missing in " + skill)
    dst = os.path.join(repo, "skills", name)
    if os.path.exists(dst):
        shutil.rmtree(dst)
    shutil.copytree(skill, dst, ignore=shutil.ignore_patterns("__pycache__", ".git", ".env*", "*.pyc"))
    os.makedirs(os.path.join(repo, "dist"), exist_ok=True)
    subprocess.run([sys.executable, os.path.join(here, "package_bundle.py"), dst,
                    os.path.join(repo, "dist", name + ".skill")], check=True, stdout=subprocess.DEVNULL)
    sys.path.insert(0, assets)
    import render_doc as R
    spec = json.load(open(spec_path))
    d = os.path.join(repo, "docs", name)
    os.makedirs(d, exist_ok=True)
    json.dump(spec, open(os.path.join(d, "doc.spec.json"), "w"), indent=1)
    open(os.path.join(d, "index.html"), "w").write(R.render(spec))
    open(os.path.join(d, "README.md"), "w").write(R.render_md(spec))
    # index
    rows = []
    docs_root = os.path.join(repo, "docs")
    for n in sorted(os.listdir(docs_root)):
        sp = os.path.join(docs_root, n, "doc.spec.json")
        if os.path.exists(sp):
            s = json.load(open(sp))
            z = f"[zip](dist/{n}.skill)" if os.path.exists(os.path.join(repo, "dist", n + ".skill")) else "n/a"
            rows.append(f"| `{n}` | {s.get('headline', '')} | [doc](docs/{n}/README.md) · [page](docs/{n}/index.html) | {z} | {s.get('updated', '')} |")
    head = ("# Skills\n\nMy Claude skills, with a Mondae-style doc for each (why, how, component map, stack, tests, replicate, open items).\n\n"
            "| Skill | What it does | Docs | Install | Updated |\n|---|---|---|---|---|\n")
    tail = ("\n\n## Install a skill\nDownload `dist/<name>.skill`, then add it in your Claude app under Settings, Skills. "
            "Each doc has a Replicate section with the exact steps and the files.\n\n"
            "## Update rules\nSee `AGENTS.md`. Every change updates `CHANGELOG.md` and `docs/PROJECT_CONTEXT.md` first, then commits and pushes.\n")
    open(os.path.join(repo, "README.md"), "w").write(head + "\n".join(rows) + tail)
    print(f"published {name}: skills/{name}, dist/{name}.skill, docs/{name}/, README index ({len(rows)} rows)")


if __name__ == "__main__":
    a = [x for x in sys.argv[1:]]
    if len(a) < 3:
        sys.exit(__doc__)
    main(a[0], a[1], a[2])
