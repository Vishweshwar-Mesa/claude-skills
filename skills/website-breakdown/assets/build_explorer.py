#!/usr/bin/env python3
"""Build the interactive explorer HTML from an inventory JSON plus screenshots.

Usage:
  python3 build_explorer.py INVENTORY.json SHOTS.json OUT.html [--title "..."]

SHOTS.json is a list: [{"label": "Home hero", "group": "Home", "file": "/abs/path/hero.jpg"}, ...]
`group` is the page name; the explorer shows one tab per group and a scrollable stack of that page's screens.
Items in the inventory refer to a screenshot by index with "shot": N and a
"box": [x%, y%, w%, h%] hotspot. Images are embedded as base64 JPEG (q72, max 1200px wide).
"""
import sys, json, base64, io, os

here = os.path.dirname(os.path.abspath(__file__))
inv_path, shots_path, out = sys.argv[1:4]
title = "Website breakdown"
if "--title" in sys.argv:
    title = sys.argv[sys.argv.index("--title") + 1]

inv = json.load(open(inv_path))
shots = json.load(open(shots_path))

try:
    from PIL import Image
except ImportError:
    Image = None

def enc(path):
    global LASTDIM
    if Image is not None:
        _im = Image.open(path); LASTDIM = (min(_im.width, 1200), round(_im.height * min(_im.width, 1200) / _im.width))
    else:
        LASTDIM = (0, 0)
    if Image is None:
        mime = "image/png" if path.lower().endswith("png") else "image/jpeg"
        return "data:%s;base64,%s" % (mime, base64.b64encode(open(path, "rb").read()).decode())
    im = Image.open(path).convert("RGB")
    if im.width > 1200:
        im = im.resize((1200, round(im.height * 1200 / im.width)))
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=72)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()

for s in shots:
    s["src"] = enc(s.pop("file"))
    s["w"], s["h"] = LASTDIM

tpl = open(os.path.join(here, "explorer-template.html")).read()
demojs = open(os.path.join(here, "demos.js")).read()
democss = open(os.path.join(here, "demos.css")).read()

html = (tpl.replace("__TITLE__", title)
           .replace("__DEMOCSS__", democss)
           .replace("__DEMOJS__", demojs)
           .replace("__INVENTORY__", json.dumps(inv).replace("</", "<\\/"))
           .replace("__SHOTS__", json.dumps(shots)))
open(out, "w").write(html)
print("wrote", out, len(html), "bytes")
