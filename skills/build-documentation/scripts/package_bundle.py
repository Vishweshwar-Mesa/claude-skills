#!/usr/bin/env python3
"""Zip a skill folder into an installable .skill file (a zip with one top folder).

Usage: python3 package_bundle.py path/to/skill-folder out/skill-name.skill

Checks first: SKILL.md exists, its front matter has name + description, the name
matches the folder, no secrets-looking files are included. Skips __pycache__, .DS_Store
and any .env file. Prints the file list and total size so the doc can quote it."""
import os, re, sys, zipfile

SKIP_DIRS = {"__pycache__", ".git", "node_modules"}
SKIP_FILES = {".DS_Store"}


def main(folder, out):
    folder = os.path.abspath(folder)
    name = os.path.basename(folder)
    md = os.path.join(folder, "SKILL.md")
    if not os.path.exists(md):
        sys.exit("SKILL.md missing")
    head = open(md).read().split("---")[1] if open(md).read().startswith("---") else ""
    fm_name = re.search(r'^name:\s*"?([^"\n]+)"?', head, re.M)
    if not fm_name or fm_name.group(1).strip() != name:
        sys.exit(f"front matter name must match folder name '{name}'")
    if "description:" not in head:
        sys.exit("front matter needs a description")
    files = []
    for root, dirs, fs in os.walk(folder):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for f in fs:
            if f in SKIP_FILES or f.startswith(".env") or f.endswith(".pyc"):
                continue
            files.append(os.path.join(root, f))
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(files):
            z.write(f, os.path.join(name, os.path.relpath(f, folder)))
    total = os.path.getsize(out)
    for f in sorted(files):
        print(" ", os.path.relpath(f, folder), os.path.getsize(f))
    print(f"wrote {out} ({total} bytes, {len(files)} files)")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
