#!/usr/bin/env python3
"""Render a Mondae-style documentation page from a JSON spec.

Usage:
  python3 render_doc.py spec.json out.html [--md out.md]

One spec = one page. The look (fonts, light/dark tokens, cards, tables, swim-lane
diagram, copy-prompt block) never changes; only the spec does. See
references/spec-schema.md for every field and block type.
"""
import html
import json
import re
import sys

CSS = r"""
:root{--bg:#11161D;--surface:#182029;--surface-2:#1F2833;--surface-3:#242F3B;--fg:#E8E3D8;--fg-dim:#9AA3AD;--rule:#2A3440;--accent:#D9A14D;--good:#5FB88A;--good-ink:#0E2119;--info:#6FA8D8;--info-ink:#0E1C27;--gap:#D97757;--gap-ink:#2A150C;--mono:#C7D0DA;color-scheme:dark}
@media (prefers-color-scheme:light){:root:not([data-theme=dark]){--bg:#F0EEE8;--surface:#FFFFFF;--surface-2:#E8E4DB;--surface-3:#DED8C9;--fg:#1C2127;--fg-dim:#5B6670;--rule:#D8D3C6;--accent:#B4793A;--good:#2F8F63;--good-ink:#E4F3EB;--info:#2E6DA4;--info-ink:#E6EFF6;--gap:#B85A36;--gap-ink:#F6E7DE;--mono:#3A4450;color-scheme:light}}
:root[data-theme=light]{--bg:#F0EEE8;--surface:#FFFFFF;--surface-2:#E8E4DB;--surface-3:#DED8C9;--fg:#1C2127;--fg-dim:#5B6670;--rule:#D8D3C6;--accent:#B4793A;--good:#2F8F63;--good-ink:#E4F3EB;--info:#2E6DA4;--info-ink:#E6EFF6;--gap:#B85A36;--gap-ink:#F6E7DE;--mono:#3A4450;color-scheme:light}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--fg);font:400 16px/1.55 "IBM Plex Sans",ui-sans-serif,system-ui,sans-serif;padding-inline:20px;overflow-x:hidden}
h1,h2,h3{font-family:"Fraunces",ui-serif,serif;font-weight:600;text-wrap:balance;margin:0}
code,.mono{font-family:"IBM Plex Mono",ui-monospace,monospace;color:var(--mono)}
a{color:var(--accent)}
.wrap{max-width:980px;margin:0 auto}
header.top{position:sticky;top:0;background:color-mix(in srgb,var(--bg) 88%,transparent);backdrop-filter:blur(6px);border-bottom:1px solid var(--rule);z-index:10;padding:12px 20px;margin-inline:-20px}
.topbar{max-width:980px;margin:0 auto;display:flex;align-items:baseline;gap:18px;flex-wrap:wrap}
.brand{font-family:"Fraunces";font-weight:700;font-size:1.2rem}
.back{color:var(--accent);text-decoration:none;font-size:.85rem;font-weight:600;white-space:nowrap}.back:hover{text-decoration:underline}
.topbar nav{display:flex;gap:14px;flex-wrap:wrap;font-size:.85rem;flex:1}
.topbar nav a{color:var(--fg-dim);text-decoration:none}.topbar nav a:hover{color:var(--accent)}
.theme-btn{background:var(--surface-3);border:1px solid var(--rule);color:var(--fg-dim);font-size:.75rem;padding:4px 12px;border-radius:8px;cursor:pointer}
.hero{padding-block:52px 34px}
.kicker{font-size:.78rem;letter-spacing:.09em;text-transform:uppercase;color:var(--accent);margin-bottom:10px}
.hero h1{font-size:clamp(2rem,5vw,2.9rem);line-height:1.15;margin-bottom:14px}
.lead{max-width:64ch;color:var(--fg-dim);font-size:1.08rem}
.meta-row{display:flex;gap:10px;flex-wrap:wrap;margin-top:26px}
.meta-pill{display:flex;flex-direction:column;gap:2px;background:var(--surface);border:1px solid var(--rule);border-radius:10px;padding:10px 16px;min-width:108px}
.meta-pill .n{font-family:"Fraunces";font-weight:700;font-size:1.5rem}
.meta-pill .l{font-size:.72rem;color:var(--fg-dim);letter-spacing:.04em;text-transform:uppercase}
section{padding-block:38px;border-top:1px solid var(--rule)}
section>h2{font-size:1.5rem;margin-bottom:6px}
.dek{color:var(--fg-dim);max-width:70ch;margin:0 0 22px}
.blk{margin-top:18px}.blk:first-of-type{margin-top:0}
figure{margin:0;background:var(--surface);border:1px solid var(--rule);border-radius:14px;padding:0;overflow:hidden}
figure svg{width:100%;height:auto;display:block}
figcaption{padding:12px 18px;font-size:.88rem;color:var(--fg-dim)}
.how-steps{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:12px}
.how-steps li{display:flex;gap:14px;align-items:flex-start;background:var(--surface);border:1px solid var(--rule);border-radius:10px;padding:14px 16px}
.num{font-family:"Fraunces";font-weight:700;color:var(--accent);font-size:1.15rem;min-width:22px;line-height:1.3}
.how-steps .t{font-weight:600;display:block;margin-bottom:3px}.how-steps .d{font-size:.88rem;color:var(--fg-dim);margin:0}
.task-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}
@media(max-width:760px){.task-grid{grid-template-columns:repeat(2,1fr)}}@media(max-width:520px){.task-grid{grid-template-columns:1fr}}
.task-card{background:var(--surface);border:1px solid var(--rule);border-radius:12px;padding:16px;display:flex;flex-direction:column;gap:10px;min-width:0}
.idx{font-family:"IBM Plex Mono";font-size:.75rem;color:var(--fg-dim)}
.task-card h3{font-size:1.02rem;line-height:1.3}
.cadence{font-family:"IBM Plex Mono";font-size:.78rem;background:var(--surface-2);border-radius:6px;padding:3px 8px;align-self:flex-start;color:var(--mono)}
.task-card p{font-size:.88rem;color:var(--fg-dim);margin:0}
.io{font-size:.76rem;color:var(--fg-dim);border-top:1px dashed var(--rule);padding-top:8px}
.badge{font-size:.68rem;padding:2px 7px;border-radius:5px;letter-spacing:.03em;text-transform:uppercase;background:var(--info-ink);color:var(--info);margin-left:6px;font-family:"IBM Plex Sans";font-weight:500}
.callout{background:var(--surface-2);border-left:3px solid var(--accent);border-radius:0 10px 10px 0;padding:16px 18px;font-size:.93rem}
.callout strong.lbl{color:var(--accent)}.callout.cut{border-left-color:var(--gap)}.callout.cut strong.lbl{color:var(--gap)}
.table-wrap{overflow-x:auto;border:1px solid var(--rule);border-radius:12px}
table{width:100%;border-collapse:collapse;font-size:.92rem}
th{text-align:left;font-size:.74rem;letter-spacing:.04em;text-transform:uppercase;color:var(--fg-dim);padding:10px 14px;border-bottom:1px solid var(--rule);white-space:nowrap}
td{padding:11px 14px;border-bottom:1px solid var(--rule);vertical-align:top}tr:last-child td{border-bottom:none}
.group-row td{background:var(--surface-2);font-size:.76rem;letter-spacing:.03em;text-transform:uppercase;font-weight:600}
.group-row.kill td{color:#C8687A}.group-row.sizing td{color:#C9A23D}.group-row.boundary td{color:#5C94C4}
.pill{display:inline-flex;align-items:center;gap:5px;font-size:.75rem;padding:3px 10px;border-radius:999px;white-space:nowrap}
.pill::before{content:"";width:6px;height:6px;border-radius:50%;background:currentColor}
.pill.built,.pill.yes,.pill.pass,.pill.done{background:var(--good-ink);color:var(--good)}
.pill.interactive,.pill.info,.pill.partial{background:var(--info-ink);color:var(--info)}
.pill.gap,.pill.no,.pill.fail,.pill.deleted,.pill.unverified{background:var(--gap-ink);color:var(--gap)}
.open-list{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:12px}
.open-list li{display:flex;gap:12px;background:var(--surface);border:1px solid var(--rule);border-radius:10px;padding:14px 16px}
.mark{color:var(--gap);font-size:1.1rem;line-height:1.3}.mark.done{color:var(--good)}
.limit-grid{display:grid;grid-template-columns:repeat(2,1fr);gap:14px}@media(max-width:640px){.limit-grid{grid-template-columns:1fr}}
.limit-card{background:var(--surface);border:1px solid var(--rule);border-radius:12px;padding:16px;min-width:0}
.limit-card h3{font-size:.95rem;margin-bottom:6px}.limit-card p{font-size:.86rem;color:var(--fg-dim);margin:0}
.replicate-block{background:var(--surface-2);border:1px solid var(--rule);border-radius:12px;padding:20px}
.replicate-block pre{white-space:pre-wrap;word-break:break-word;font:400 .78rem/1.6 "IBM Plex Mono",ui-monospace,monospace;margin:0;max-height:620px;overflow-y:auto}
.copy-btn{float:right;background:var(--surface-3);border:1px solid var(--rule);color:var(--fg-dim);font-size:.75rem;padding:6px 14px;border-radius:8px;cursor:pointer;margin-bottom:10px}
.sf-bar{display:flex;gap:14px;align-items:center;flex-wrap:wrap;margin-bottom:12px}.sf-note{font-size:.8rem;color:var(--fg-dim)}
.sf-file{border:1px solid var(--rule);border-radius:10px;margin:8px 0;background:var(--surface-2,transparent)}.sf-file summary{cursor:pointer;padding:10px 14px;display:flex;justify-content:space-between;gap:12px;font-size:.85rem}
.sf-path{font-family:'IBM Plex Mono',monospace}.sf-size{color:var(--fg-dim)}.sf-file .replicate-block{margin:0 10px 10px}.sf-file pre{max-height:420px;overflow:auto}
.copy-btn:hover{color:var(--accent);border-color:var(--accent)}.copy-btn.copied{color:var(--good);border-color:var(--good)}
p.credit{margin:22px 0 0;font-size:.85rem;color:var(--fg-dim)}p.credit strong{color:var(--fg)}
footer{padding-block:34px 60px;color:var(--fg-dim);font-size:.82rem;display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
"""

LANE = [("#8277FF", "#1A1F33"), ("#5AA0E6", "#141E29"), ("#E6B43C", "#231C0C"),
        ("#5AC88C", "#0F2419"), ("#DC6EB4", "#2A1120"), ("#E68C46", "#241507")]
DEFAULT_STAGES = ["Trigger", "Input", "Context", "Processing", "AI", "Output"]


def esc(s):
    return html.escape(str(s), quote=True)


def inline(s):
    """Escape, then allow `code`, **bold**, [text](https://url)."""
    s = esc(s)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)", r'<a href="\2">\1</a>', s)
    return s


def wrap(text, n=24):
    words, lines, cur = str(text).split(), [], ""
    for w in words:
        if len(cur) + len(w) + 1 > n and cur:
            lines.append(cur)
            cur = w
        else:
            cur = (cur + " " + w).strip()
    if cur:
        lines.append(cur)
    return lines


def swimlane(b):
    stages = b.get("stages") or DEFAULT_STAGES
    lanes = b["lanes"]
    ncol = len(stages)
    lw, cw, rh, hh = 150, 160, 97, 36
    W = lw + cw * ncol
    H = hh + rh * len(lanes)
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{esc(b.get("alt", "Components map"))}">',
         '<defs><marker id="sa" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#9AA3AD"/></marker></defs>',
         f'<rect width="{W}" height="{hh}" fill="#141B24"/>',
         f'<text x="{lw // 2}" y="22" text-anchor="middle" font-size="11" fill="#9AA3AD" font-family="IBM Plex Mono,monospace">ACTOR</text>']
    for i, s in enumerate(stages):
        o.append(f'<text x="{lw + cw * i + cw // 2}" y="22" text-anchor="middle" font-size="11" fill="#9AA3AD" font-family="IBM Plex Mono,monospace">{esc(s.upper())}</text>')
    pos = []
    for r, ln in enumerate(lanes):
        stroke, fill = LANE[r % len(LANE)]
        y0 = hh + rh * r
        o.append(f'<rect x="{lw}" y="{y0}" width="{W - lw}" height="{rh}" fill="{stroke}" opacity="0.10"/>')
        o.append(f'<rect x="0" y="{y0}" width="{lw}" height="{rh}" fill="#141B24"/>')
        for k, t in enumerate(wrap(ln["name"], 18)[:2]):
            o.append(f'<text x="{lw // 2}" y="{y0 + 40 + k * 15}" text-anchor="middle" font-size="12.5" fill="#ECE7DC">{esc(t)}</text>')
        o.append(f'<text x="{lw // 2}" y="{y0 + 72}" text-anchor="middle" font-size="10.5" font-style="italic" fill="#8A93A0">{esc(ln.get("role", ""))}</text>')
        c = stages.index(ln["stage"])
        bx, by, bw, bh = lw + cw * c + 10, y0 + 19, cw - 20, 58
        pos.append((bx, by, bw, bh))
        sw = "1.6" if ln.get("gate") else "1.4"
        o.append(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="8" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
        text = ln.get("lines") or wrap(ln.get("text", ""), 24)
        top = by + bh / 2 - (len(text[:3]) - 1) * 7.5 + 4
        for k, t in enumerate(text[:3]):
            o.append(f'<text x="{bx + bw / 2}" y="{top + k * 15}" text-anchor="middle" font-size="11" fill="#ECE7DC">{esc(t)}</text>')
        if ln.get("gate"):
            o.append(f'<line x1="0" y1="{y0 + 8}" x2="{W}" y2="{y0 + 8}" stroke="#D9A14D" stroke-width="2" stroke-dasharray="6 5"/>')
    pairs = b.get("arrows") or [[i, i + 1] for i in range(len(lanes) - 1)]
    for i, j in pairs:
        x1, y1, w1, h1 = pos[i]
        x2, y2, w2, h2 = pos[j]
        sx, sy, tx, ty = x1 + w1 / 2, y1 + h1, x2 + w2 / 2, y2
        my = (sy + ty) / 2
        stroke = LANE[i % len(LANE)][0]
        o.append(f'<path d="M{sx} {sy} L{sx} {my} L{tx} {my} L{tx} {ty - 2}" stroke="#9AA3AD" stroke-width="1.2" fill="none" stroke-dasharray="4 3" marker-end="url(#sa)"/>')
        o.append(f'<circle cx="{sx}" cy="{sy}" r="3.5" fill="{stroke}"/>')
    o.append("</svg>")
    return f'<figure>{"".join(o)}' + (f'<figcaption>{inline(b["caption"])}</figcaption>' if b.get("caption") else "") + "</figure>"


def table(b):
    head = b["head"]
    mono = set(b.get("mono_cols", []))
    o = ['<div class="table-wrap"><table><thead><tr>' + "".join(f"<th>{esc(h)}</th>" for h in head) + "</tr></thead><tbody>"]
    for row in b["rows"]:
        if isinstance(row, dict):
            o.append(f'<tr class="group-row {esc(row.get("kind", ""))}"><td colspan="{len(head)}">{esc(row["group"])}</td></tr>')
            continue
        cells = []
        for i, c in enumerate(row):
            if isinstance(c, dict) and "pill" in c:
                cells.append(f'<td><span class="pill {esc(c.get("kind", c["pill"]))}">{esc(c["pill"])}</span></td>')
            else:
                cells.append(f'<td{" class=mono" if i in mono else ""}>{inline(c)}</td>')
        o.append("<tr>" + "".join(cells) + "</tr>")
    o.append("</tbody></table></div>")
    return "".join(o)


def skillfiles(b, uid):
    """Every file of a skill embedded in the page: per-file copy/download, plus the whole zip as a download."""
    name = b["name"]
    o = [f'<div class="sf"><div class="sf-bar"><button class="copy-btn" style="float:none;margin:0" onclick="docZip(this,\'{uid}z\',\'{esc(name)}.skill\')">Download {esc(name)}.zip</button>'
         f'<span class="sf-note">The whole skill as one zip (upload it in Settings, Skills). It is built into this page. If the download is blocked here, copy the files below instead.</span></div>']
    if b.get("zip_b64"):
        o.append(f'<textarea id="{uid}z" hidden>{b["zip_b64"]}</textarea>')
    for i, f in enumerate(b["files"]):
        fid = f"{uid}f{i}"
        o.append(f'<details class="sf-file"><summary><span class="sf-path">{esc(f["path"])}</span><span class="sf-size">{len(f["text"].encode()):,} bytes</span></summary>'
                 f'<div class="replicate-block"><button class="copy-btn" onclick="docCopy(this,\'{fid}\')">Copy file</button>'
                 f'<button class="copy-btn" style="margin-right:8px" onclick="docSave(\'{fid}\',\'{esc(f["path"].split("/")[-1])}\')">Download</button>'
                 f'<pre id="{fid}">{esc(f["text"])}</pre></div></details>')
    o.append("</div>")
    return "".join(o)


def block(b, uid):
    t = b["type"]
    if t == "p":
        return f'<p style="margin:0">{inline(b["text"])}</p>'
    if t == "steps":
        li = "".join(f'<li><span class="num">{i + 1}</span><div><span class="t">{inline(s["t"])}</span><p class="d">{inline(s["d"])}</p></div></li>' for i, s in enumerate(b["items"]))
        return f'<ol class="how-steps">{li}</ol>'
    if t == "cards":
        cs = []
        for c in b["items"]:
            cs.append('<div class="task-card">' + (f'<span class="idx">{esc(c["idx"])}</span>' if c.get("idx") else "")
                      + f'<h3>{esc(c["title"])}' + (f'<span class="badge">{esc(c["tag"])}</span>' if c.get("tag") else "") + "</h3>"
                      + (f'<span class="cadence">{esc(c["cadence"])}</span>' if c.get("cadence") else "")
                      + f'<p>{inline(c["text"])}</p>' + (f'<div class="io">{inline(c["io"])}</div>' if c.get("io") else "") + "</div>")
        return f'<div class="task-grid">{"".join(cs)}</div>'
    if t == "limits":
        return '<div class="limit-grid">' + "".join(f'<div class="limit-card"><h3>{esc(c["title"])}</h3><p>{inline(c["text"])}</p></div>' for c in b["items"]) + "</div>"
    if t == "table":
        return table(b)
    if t == "callout":
        lbl = f'<strong class="lbl">{esc(b["label"])}</strong> ' if b.get("label") else ""
        return f'<div class="callout{" cut" if b.get("kind") == "cut" else ""}">{lbl}{inline(b["text"])}</div>'
    if t == "list":
        li = "".join(f'<li><span class="mark{" done" if i.get("mark") == "done" else ""}">{"&#10003;" if i.get("mark") == "done" else "&#9679;"}</span><span>{inline(i["text"])}</span></li>' for i in b["items"])
        return f'<ul class="open-list">{li}</ul>'
    if t == "swimlane":
        return swimlane(b)
    if t == "prompt":
        return (f'<div class="replicate-block"><button class="copy-btn" onclick="docCopy(this,\'{uid}\')">{esc(b.get("button", "Copy prompt"))}</button>'
                f'<pre id="{uid}">{esc(b["text"])}</pre></div>')
    if t == "skillfiles":
        return skillfiles(b, uid)
    raise SystemExit(f"unknown block type: {t}")


def credit_html(spec):
    parts = []
    if spec.get("creator"):
        parts.append(f'Created by <strong>{esc(spec["creator"])}</strong>')
    if spec.get("feedback_url"):
        parts.append(f'Feedback: <a href="{esc(spec["feedback_url"])}" rel="noopener">{esc(spec.get("feedback_label", "open an issue"))}</a>')
    if spec.get("feedback_email_rev"):
        parts.append('<a href="#" data-r="' + esc(spec["feedback_email_rev"]) + '" onclick="return docMail(this)">Email (click to reveal)</a>')
    return '<p class="credit">' + " &middot; ".join(parts) + "</p>" if parts else ""


def render(spec):
    secs = spec["sections"]
    _m = re.match(r"https://github\.com/([^/]+)/([^/]+)", spec.get("feedback_url", "") or "")
    _home = spec.get("home_url") or (f"https://{_m.group(1).lower()}.github.io/{_m.group(2)}/" if _m else "")
    back = f'<a class="back" href="{esc(_home)}">&larr; All docs</a>' if _home else ""
    nav = "".join(f'<a href="#{esc(s["id"])}">{esc(s.get("nav", s["title"]))}</a>' for s in secs)
    out = []
    for si, s in enumerate(secs):
        body = "".join(f'<div class="blk">{block(b, f"p{si}_{bi}")}</div>' for bi, b in enumerate(s.get("blocks", [])))
        out.append(f'<section id="{esc(s["id"])}"><h2>{esc(s["title"])}</h2>' + (f'<p class="dek">{inline(s["dek"])}</p>' if s.get("dek") else "") + body + "</section>")
    pills = "".join(f'<div class="meta-pill"><span class="n">{esc(p["n"])}</span><span class="l">{esc(p["l"])}</span></div>' for p in spec.get("pills", []))
    search = spec.get("search") or spec.get("lead", "")[:500]
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(spec["title"])}</title>
<meta name="claude:search" content="{esc(search)}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,500;9..144,600;9..144,700&family=IBM+Plex+Sans:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>
<header class="top"><div class="topbar">{back}<span class="brand">{esc(spec.get("brand", spec["title"]))}</span><nav>{nav}</nav><button class="theme-btn" onclick="docTheme()">Theme</button></div></header>
<div class="wrap">
<section class="hero" style="border-top:none"><div class="kicker">{esc(spec.get("kicker", ""))}</div><h1>{esc(spec["headline"])}</h1><p class="lead">{inline(spec.get("lead", ""))}</p><div class="meta-row">{pills}</div>{credit_html(spec)}</section>
{"".join(out)}
<footer><span>{esc(spec.get("footer", spec["title"]))}{(" &middot; by " + esc(spec["creator"])) if spec.get("creator") else ""}</span><span>Last updated {esc(spec.get("updated", ""))}</span></footer>
</div>
<script>
function docCopy(btn,id){{try{{var t=document.getElementById(id).innerText;navigator.clipboard.writeText(t).then(function(){{btn.textContent='Copied';btn.classList.add('copied');setTimeout(function(){{btn.textContent='Copy prompt';btn.classList.remove('copied')}},1800)}}).catch(function(){{btn.textContent='Select the text'}})}}catch(e){{btn.textContent='Select the text'}}}}
var DOCOK=/\\.(png|jpe?g|webp|gif|txt|json|md|csv|html|svg|pdf|zip)$/i;
function docAnchor(fn,data){{var a=document.createElement('a');a.href=URL.createObjectURL(new Blob([data]));a.download=fn;document.body.appendChild(a);a.click();a.remove()}}
function docDl(fn,data){{if(typeof claude==='undefined'||!claude.use){{return Promise.resolve().then(function(){{docAnchor(fn,data)}})}}return claude.use('downloads').then(function(d){{if(!d)throw 0;if(!DOCOK.test(fn))fn+='.txt';return d.save({{filename:fn,data:data}})}})}}
function docSave(id,fn){{try{{var t=document.getElementById(id).innerText;docDl(fn,t).catch(function(){{var a=document.createElement('a');a.href=URL.createObjectURL(new Blob([t]));a.download=fn;document.body.appendChild(a);a.click();a.remove()}})}}catch(e){{}}}}
function docZip(btn,id,fn){{try{{var r=atob(document.getElementById(id).value.trim()),u=new Uint8Array(r.length);for(var i=0;i<r.length;i++)u[i]=r.charCodeAt(i);docDl(fn.replace(/\\.skill$/,'.zip'),u).catch(function(e){{if(e&&e.code==='declined')return;btn.textContent='Download blocked: copy files below'}})}}catch(e){{btn.textContent='Download blocked: copy files below'}}}}
function docMail(a){{var m=a.getAttribute('data-r').split('').reverse().join('');a.textContent=m;a.href='mailto:'+m;a.removeAttribute('onclick');return false}}
function docTheme(){{var r=document.documentElement,c=r.getAttribute('data-theme');if(!c)c=matchMedia('(prefers-color-scheme:light)').matches?'light':'dark';var n=c==='dark'?'light':'dark';r.setAttribute('data-theme',n);try{{localStorage.setItem('doc-theme',n)}}catch(e){{}}}}
try{{var s=localStorage.getItem('doc-theme');if(s)document.documentElement.setAttribute('data-theme',s)}}catch(e){{}}
</script></body></html>"""


def md_inline(s):
    return str(s)


def render_md(spec):
    """Same spec -> README-style markdown (for GitHub or a repo docs folder)."""
    o = [f"# {spec['title']}", "", f"> {spec.get('kicker', '')}", "", f"**{spec['headline']}**", "", spec.get("lead", ""), ""]
    if spec.get("pills"):
        o += [" | ".join(f"**{p['n']}** {p['l']}" for p in spec["pills"]), ""]
    for s in spec["sections"]:
        o += [f"## {s['title']}", ""]
        if s.get("dek"):
            o += [s["dek"], ""]
        for b in s.get("blocks", []):
            t = b["type"]
            if t == "p":
                o += [b["text"], ""]
            elif t == "steps":
                o += [f"{i + 1}. **{x['t']}**: {x['d']}" for i, x in enumerate(b["items"])] + [""]
            elif t == "cards":
                for c in b["items"]:
                    o += [f"### {c.get('idx', '')} {c['title']}".replace("###  ", "### "), ""]
                    meta = " | ".join(x for x in (c.get("tag"), c.get("cadence")) if x)
                    if meta:
                        o += [f"_{meta}_", ""]
                    o += [c["text"], ""]
                    if c.get("io"):
                        o += [f"_{c['io']}_", ""]
            elif t == "limits":
                o += [f"- **{c['title']}**: {c['text']}" for c in b["items"]] + [""]
            elif t == "table":
                o += ["| " + " | ".join(b["head"]) + " |", "|" + "---|" * len(b["head"])]
                for r in b["rows"]:
                    if isinstance(r, dict):
                        o.append("| **" + r["group"] + "** |" + " |" * (len(b["head"]) - 1))
                    else:
                        o.append("| " + " | ".join((c["pill"] if isinstance(c, dict) else str(c)).replace("|", "/") for c in r) + " |")
                o.append("")
            elif t == "callout":
                o += [f"> **{b.get('label', 'Note')}** {b['text']}", ""]
            elif t == "list":
                o += [("- [x] " if i.get("mark") == "done" else "- [ ] ") + i["text"] for i in b["items"]] + [""]
            elif t == "swimlane":
                o += ["| Actor | Role | Stage | What it does |", "|---|---|---|---|"]
                for ln in b["lanes"]:
                    o.append(f"| {ln['name']} | {ln.get('role', '')} | {ln['stage']} | {' '.join(ln.get('lines') or [ln.get('text', '')])} |")
                o.append("")
            elif t == "skillfiles":
                o += [f"Files in `{b['name']}.skill` (full text is in the HTML page and in `skills/{b['name']}/` in the repo):", ""] + [f"- `{f['path']}`" for f in b["files"]] + [""]
            elif t == "prompt":
                fence = "````" if "```" in b["text"] else "```"
                o += [fence + (b.get("lang", "text")), b["text"], fence, ""]
    if spec.get("creator") or spec.get("feedback_url"):
        o += ["---", " | ".join(x for x in [f"Created by {spec['creator']}" if spec.get("creator") else "", f"Feedback: {spec['feedback_url']}" if spec.get("feedback_url") else ""] if x), ""]
    o += ["---", f"Last updated {spec.get('updated', '')}", ""]
    return "\n".join(o)


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--md")]
    if len(args) != 2:
        sys.exit(__doc__)
    spec = json.load(open(args[0]))
    open(args[1], "w").write(render(spec))
    print("wrote", args[1])
    if "--md" in sys.argv:
        mdp = sys.argv[sys.argv.index("--md") + 1]
        open(mdp, "w").write(render_md(spec))
        print("wrote", mdp)
