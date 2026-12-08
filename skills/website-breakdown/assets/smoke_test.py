#!/usr/bin/env python3
"""Smoke test: build the bundled example explorer with placeholder screenshots.
Usage: python3 assets/smoke_test.py   (run from the skill folder)
Exit code 0 = explorer built and contains the inventory; non-zero = broken."""
import json, os, subprocess, sys, tempfile
from PIL import Image, ImageDraw

here = os.path.dirname(os.path.abspath(__file__))
root = os.path.dirname(here)
tmp = tempfile.mkdtemp()
shots = json.load(open(os.path.join(root, "examples", "tysha.shots.example.json")))
for i, s in enumerate(shots):
    p = os.path.join(tmp, s["file"])
    os.makedirs(os.path.dirname(p), exist_ok=True)
    im = Image.new("RGB", (1200, 700), (30 + (i * 3) % 200, 40, 60))
    ImageDraw.Draw(im).text((20, 20), s["label"], fill=(255, 255, 255))
    im.save(p)
    s["file"] = p
sp = os.path.join(tmp, "shots.json")
json.dump(shots, open(sp, "w"))
out = os.path.join(tmp, "explorer.html")
r = subprocess.run([sys.executable, os.path.join(here, "build_explorer.py"),
                    os.path.join(root, "examples", "tysha.inventory.json"), sp, out,
                    "--title", "Smoke test"], capture_output=True, text=True)
print(r.stdout.strip(), r.stderr.strip())
html = open(out).read() if os.path.exists(out) else ""
ok = r.returncode == 0 and "website-breakdown/1" in html and "__INVENTORY__" not in html
print("PASS" if ok else "FAIL", out)
sys.exit(0 if ok else 1)
