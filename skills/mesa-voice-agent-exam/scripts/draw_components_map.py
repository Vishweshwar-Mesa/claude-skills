#!/usr/bin/env python3
"""Draw a Mesa-style components map (swim-lane PNG) from a small JSON file.

Usage:
  python3 draw_components_map.py map.json out.png

map.json:
{
  "programme": "MESA PGP - AI and its Applications",
  "title": "Case 1 - Components Map",
  "caption": "Meera and the Content Backlog",
  "actors": [
    {"name": "Meera", "role": "Creator", "stage": "Trigger",
     "lines": ["Drops a voice note", "or idea"]},
    {"name": "Review gate", "role": "Human", "stage": "Output",
     "lines": ["Reviews, edits,", "publishes"], "gate": true}
  ],
  "arrows": [[0, 1], [1, 2]]        # optional: indexes into actors; default = each lane to the next
}

Stages are fixed: Trigger, Input, Context, Processing, AI, Output.
One box per actor lane, placed in its stage column. A lane with "gate": true is
wrapped in the orange dashed human-review boundary. Colours follow the Case 01
answer key (see SKILL.md, A3).
"""
import json
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle

STAGES = ["Trigger", "Input", "Context", "Processing", "AI", "Output"]
# lane tint / box fill / box border
PALETTE = [
    ("#ECF0FF", "#E0E5FF", "#5B4BDB"),
    ("#EEF7FF", "#DCEBFF", "#2F6FDB"),
    ("#FEFBE8", "#FFF4B8", "#D49A10"),
    ("#EDFAF1", "#DDF7E6", "#1FA45A"),
    ("#FCF0F7", "#FCE4F0", "#D6247A"),
    ("#FFF9E8", "#FFF3E6", "#EA6A12"),
    ("#F1EEFB", "#E6E0F8", "#7A52C7"),
    ("#EEF8F8", "#D9F1F1", "#16898A"),
]
NAVY, NAVY_LINE, GREY_TXT, TITLE_TXT = "#1E293B", "#0F172A", "#94A3B8", "#64748B"
GRID, BOX_TXT, ARROW, DOT, GATE = "#E5E7EB", "#111827", "#64748B", "#22C55E", "#F59E0B"


def main(src, out):
    spec = json.load(open(src))
    actors = spec["actors"]
    n = len(actors)
    label_w, col_w, lane_h, head_h = 2.0, 2.15, 1.25, 0.5
    top = 1.15
    W = label_w + col_w * len(STAGES)
    H = top + head_h + lane_h * n + 0.3

    fig, ax = plt.subplots(figsize=(W * 0.95, H * 0.95), dpi=160)
    ax.set_xlim(0, W)
    ax.set_ylim(H, 0)
    ax.axis("off")

    ax.text(0.15, 0.22, spec.get("programme", ""), fontsize=8, color=TITLE_TXT, va="center")
    ax.text(0.15, 0.52, spec.get("title", "Components Map"), fontsize=14, weight="bold",
            color=BOX_TXT, va="center")
    if spec.get("caption"):
        ax.text(0.15, 0.85, spec["caption"], fontsize=9, weight="bold", color=BOX_TXT, va="center")

    # header row
    ax.add_patch(Rectangle((0, top), W, head_h, color=NAVY, lw=0))
    ax.text(label_w / 2, top + head_h / 2, "Actor", color="white", fontsize=9, weight="bold",
            ha="center", va="center")
    for i, s in enumerate(STAGES):
        cx = label_w + col_w * (i + 0.5)
        ax.text(cx, top + head_h / 2, s, color="white", fontsize=9, weight="bold",
                ha="center", va="center")

    boxes = []
    for r, a in enumerate(actors):
        tint, fill, edge = PALETTE[r % len(PALETTE)]
        y0 = top + head_h + lane_h * r
        ax.add_patch(Rectangle((label_w, y0), W - label_w, lane_h, color=tint, lw=0))
        ax.add_patch(Rectangle((0, y0), label_w, lane_h, fc=NAVY, ec=NAVY_LINE, lw=0.8))
        ax.text(label_w / 2, y0 + lane_h * 0.42, a["name"], color="white", fontsize=9,
                weight="bold", ha="center", va="center", wrap=True)
        ax.text(label_w / 2, y0 + lane_h * 0.68, a.get("role", ""), color=GREY_TXT, fontsize=7,
                ha="center", va="center")
        c = STAGES.index(a["stage"])
        bw, bh = col_w - 0.3, lane_h - 0.34
        bx, by = label_w + col_w * c + 0.15, y0 + 0.17
        ax.add_patch(FancyBboxPatch((bx, by), bw, bh, boxstyle="round,pad=0,rounding_size=0.08",
                                    fc=fill, ec=edge, lw=1.4))
        ax.text(bx + bw / 2, by + bh / 2, "\n".join(__import__("textwrap").fill(l, 22) for l in a["lines"]), color=BOX_TXT, fontsize=7.5,
                ha="center", va="center")
        boxes.append((bx, by, bw, bh))
        if a.get("gate"):
            # inset the boundary so the incoming arrow visibly crosses into the gate
            ax.add_patch(Rectangle((0.03, y0 + 0.11), W - 0.06, lane_h - 0.14, fill=False,
                                   ec=GATE, lw=2, ls=(0, (5, 4))))
            ax.text(label_w + 0.15, y0 + 0.3, "REVIEW GATE: a human decides here", color=GATE,
                    fontsize=7, weight="bold", ha="left", va="center")

    # vertical grid lines
    for i in range(len(STAGES) + 1):
        x = label_w + col_w * i
        ax.plot([x, x], [top + head_h, top + head_h + lane_h * n], color=GRID, lw=0.8, zorder=0)

    # arrows: dashed, orthogonal, green start dot, arrowhead at target
    pairs = spec.get("arrows") or [[i, i + 1] for i in range(n - 1)]
    for k, (i, j) in enumerate(pairs):
        ax1, ay1, aw1, ah1 = boxes[i]
        ax2, ay2, aw2, ah2 = boxes[j]
        sx, sy = ax1 + aw1 / 2, ay1 + ah1  # leave from bottom-centre of source
        tx = ax2 + aw2 * (0.3 + 0.4 * ((k % 3) / 2))  # spread arrivals on top edge
        ty = ay2
        midy = (sy + ty) / 2
        ax.plot([sx, sx, tx, tx], [sy, midy, midy, ty - 0.05], color=ARROW, lw=1.1, ls=(0, (4, 3)),
                zorder=3)
        ax.plot([sx], [sy], "o", color=DOT, ms=4, zorder=4)
        ax.annotate("", xy=(tx, ty), xytext=(tx, ty - 0.18),
                    arrowprops=dict(arrowstyle="-|>", color=ARROW, lw=1.1), zorder=4)

    fig.savefig(out, bbox_inches="tight", facecolor="white")
    print("wrote", out)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
