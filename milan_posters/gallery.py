#!/usr/bin/env python3
"""Build GALLERY.md (newest day first) so posters can be browsed on GitHub."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
lines = ["# Milan Power — daily promotional posters\n",
         "Tap a poster to open the full-size image (2160×2700). Prompts are in each day's `prompts.md`.\n"]
for day in sorted((ROOT / "output").glob("20*"), reverse=True):
    brief = day / "brief.json"
    if not brief.exists():
        continue
    b = json.loads(brief.read_text())
    lines.append(f"\n## {b['date']}\n")
    cells, caps = [], []
    for p in b["posters"]:
        img = f"output/{day.name}/p{p['slot']}/poster.jpg"
        if (ROOT / img).exists():
            cells.append(f'<a href="{img}"><img src="{img}" width="260"></a>')
            caps.append(f"**{p['product']['title'].title()}**<br>{p['style']['name']}")
    if cells:
        lines.append("| " + " | ".join(cells) + " |")
        lines.append("|" + "---|" * len(cells))
        lines.append("| " + " | ".join(caps) + " |")
    lines.append(f"\n[Prompts for this day](output/{day.name}/prompts.md)\n")
(ROOT / "GALLERY.md").write_text("\n".join(lines))
print("GALLERY.md updated")
