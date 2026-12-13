#!/usr/bin/env python3
"""Prepare Aarohi (brand ambassador) cut-out and the official SINCE 1987 badge with transparent background."""
from pathlib import Path
from PIL import Image, ImageFilter
from rembg import new_session, remove

A = Path(__file__).resolve().parent / "assets"
# Aarohi: remove background
im = Image.open(A / "aarohi.jpg").convert("RGB")
mask = remove(im, session=new_session("isnet-general-use"), only_mask=True).filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(1.2))
cut = im.convert("RGBA"); cut.putalpha(mask)
cut.crop(cut.getbbox()).save(A / "aarohi_cutout.png", optimize=True)
# Badge: make the white outside of the seal transparent (flood from corners only)
b = Image.open(A / "badge_1987_src.png").convert("RGBA")
w, h = b.size
px = b.load()
from collections import deque
seen, q = set(), deque([(0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1)])
while q:
    x, y = q.popleft()
    if (x, y) in seen or not (0 <= x < w and 0 <= y < h):
        continue
    seen.add((x, y))
    r, g, bl, a = px[x, y]
    if a == 0 or min(r, g, bl) > 235:
        px[x, y] = (255, 255, 255, 0)
        q.extend([(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)])
b.crop(b.getbbox()).save(A / "badge_1987.png", optimize=True)
print("aarohi_cutout.png + badge_1987.png ready")
