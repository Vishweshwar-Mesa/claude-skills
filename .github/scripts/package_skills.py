#!/usr/bin/env python3
"""Validate every skill, package it to dist/<name>.skill, write skills/manifest.json.

Run from the repo root. Needs git (full history) and the zip command.
Fails (exit 1) before touching dist/ if any SKILL.md is invalid.
"""
import hashlib, json, os, re, shutil, subprocess, sys, tempfile

ROOT = os.getcwd()
SKILLS = os.path.join(ROOT, "skills")
DIST = os.path.join(ROOT, "dist")
FIXED_TIME = 946684800  # 2000-01-01 00:00:00 UTC, so zips only change when content changes
SKIP_NAMES = {".DS_Store", "__pycache__", ".git"}


def unquote(v):
    v = v.strip()
    if len(v) >= 2 and v[0] == '"' and v[-1] == '"':
        try:
            return json.loads(v)
        except ValueError:
            return v[1:-1]
    if len(v) >= 2 and v[0] == "'" and v[-1] == "'":
        return v[1:-1].replace("''", "'")
    return v


def frontmatter(path):
    lines = open(path, encoding="utf-8").read().split("\n")
    if not lines or lines[0].strip() != "---":
        return None
    end = next((i for i in range(1, len(lines)) if lines[i].strip() == "---"), None)
    if end is None:
        return None
    out, i = {}, 1
    while i < end:
        m = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", lines[i])
        if m:
            key, val = m.group(1), m.group(2)
            if val.strip() in (">", "|", ">-", "|-"):
                block = []
                while i + 1 < end and (lines[i + 1].startswith(" ") or not lines[i + 1].strip()):
                    i += 1
                    block.append(lines[i].strip())
                val = " ".join(b for b in block if b)
                out[key] = val
            else:
                out[key] = unquote(val)
        i += 1
    return out


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def commit_date(folder):
    r = subprocess.run(["git", "log", "-1", "--format=%cI", "--", folder],
                       capture_output=True, text=True, cwd=ROOT)
    return r.stdout.strip()


def collect(skill_dir):
    files = []
    for base, dirs, names in os.walk(skill_dir):
        dirs[:] = sorted(d for d in dirs if d not in SKIP_NAMES)
        for n in names:
            if n in SKIP_NAMES or n.endswith(".pyc"):
                continue
            files.append(os.path.join(base, n))
    return sorted(files)


def build_zip(name, out_path):
    src = os.path.join(SKILLS, name)
    tmp = tempfile.mkdtemp()
    try:
        stage = os.path.join(tmp, name)
        shutil.copytree(src, stage, ignore=shutil.ignore_patterns(*SKIP_NAMES, "*.pyc"), symlinks=False)
        rels = []
        for base, dirs, names in os.walk(stage):
            for n in names:
                rels.append(os.path.relpath(os.path.join(base, n), tmp))
            for d in dirs:
                os.utime(os.path.join(base, d), (FIXED_TIME, FIXED_TIME))
            for n in names:
                os.utime(os.path.join(base, n), (FIXED_TIME, FIXED_TIME))
        os.utime(stage, (FIXED_TIME, FIXED_TIME))
        rels.sort(key=lambda s: s.encode("utf-8"))
        zpath = os.path.join(tmp, "out.zip")
        subprocess.run(["zip", "-X", "-q", zpath, "-@"], input="\n".join(rels) + "\n",
                       text=True, cwd=tmp, check=True)
        os.makedirs(DIST, exist_ok=True)
        if os.path.exists(out_path) and sha256(out_path) == sha256(zpath):
            return False
        shutil.copyfile(zpath, out_path)
        return True
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def main():
    names = sorted(d for d in os.listdir(SKILLS)
                   if os.path.isfile(os.path.join(SKILLS, d, "SKILL.md")))
    errors, meta = [], {}
    for name in names:
        fm = frontmatter(os.path.join(SKILLS, name, "SKILL.md"))
        if fm is None:
            errors.append(f"skills/{name}/SKILL.md has no frontmatter (it must start with --- and end with ---)")
            continue
        if not fm.get("name"):
            errors.append(f"skills/{name}/SKILL.md frontmatter lacks name")
        if not fm.get("description"):
            errors.append(f"skills/{name}/SKILL.md frontmatter lacks description")
        if fm.get("name") and fm["name"] != name:
            errors.append(f"skills/{name}/SKILL.md name is '{fm['name']}' but the folder is '{name}'")
        meta[name] = fm
    if errors:
        for e in errors:
            print(f"::error::{e}")
        sys.exit(1)
    if not names:
        print("::error::no skills found")
        sys.exit(1)

    os.makedirs(DIST, exist_ok=True)
    for name in names:
        changed = build_zip(name, os.path.join(DIST, f"{name}.skill"))
        print(f"{'built' if changed else 'unchanged'}: dist/{name}.skill")

    for f in sorted(os.listdir(DIST)):
        if f.endswith(".skill") and f[:-len(".skill")] not in names:
            os.remove(os.path.join(DIST, f))
            print(f"removed stale: dist/{f}")

    manifest = {"skills": []}
    for name in names:
        manifest["skills"].append({
            "name": name,
            "description": meta[name]["description"],
            "file": f"dist/{name}.skill",
            "sha256": sha256(os.path.join(DIST, f"{name}.skill")),
            "updated": commit_date(f"skills/{name}"),
        })
    with open(os.path.join(SKILLS, "manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)
        f.write("\n")
    print(f"manifest: {len(names)} skills")


if __name__ == "__main__":
    main()
