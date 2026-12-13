#!/usr/bin/env python3
"""Prepare Aarohi (brand ambassador) model cut-outs and the official since-1987 badge.

Outputs in assets/:
  aarohi_model_full.png  full-body standing model (from the character sheet), AI-upscaled 4x, background removed
  aarohi_model_half.png  head-and-shoulders model (from aarohi.jpg), background removed
  aarohi_cutout.png      same as aarohi_model_half.png (kept for older posters)
  badge_1987.png         official badge with transparent outside
Edges are colour-decontaminated so no white halo shows on dark backgrounds.
"""
from collections import deque
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter
from rembg import new_session, remove

A = Path(__file__).resolve().parent / "assets"
SESSION = new_session("isnet-general-use")


def largest_component(mask: Image.Image) -> Image.Image:
    from scipy import ndimage
    m = np.asarray(mask) > 40
    lab, n = ndimage.label(m)
    if n <= 1:
        return mask
    sizes = ndimage.sum(m, lab, range(1, n + 1))
    keep = lab == (1 + int(np.argmax(sizes)))
    keep = ndimage.binary_dilation(keep, iterations=3)
    return Image.fromarray((np.asarray(mask) * keep).astype(np.uint8))


def decontaminate(rgb: Image.Image, alpha: Image.Image) -> Image.Image:
    """Replace edge colours (mixed with the old white background) by colours spread from the solid interior."""
    c = np.asarray(rgb, dtype=np.float32)
    a = np.asarray(alpha, dtype=np.float32) / 255
    solid = (a > 0.97).astype(np.float32)
    acc, wsum = c * solid[..., None], solid.copy()
    out = c.copy()
    from scipy.ndimage import uniform_filter
    for r in (5, 9, 17, 33, 65):
        num = np.stack([uniform_filter(acc[..., i], r) for i in range(3)], -1)
        den = uniform_filter(wsum, r)
        fill = num / np.maximum(den, 1e-4)[..., None]
        need = (a < 0.97) & (den > 1e-3)
        out[need] = fill[need]
    rgba = np.dstack([out.clip(0, 255), np.asarray(alpha, dtype=np.float32)]).astype(np.uint8)
    return Image.fromarray(rgba, "RGBA")


def cut(im: Image.Image, erode=3, keep_largest=False) -> Image.Image:
    im = im.convert("RGB")
    mask = remove(im, session=SESSION, only_mask=True)
    if keep_largest:
        mask = largest_component(mask)
    mask = mask.filter(ImageFilter.MinFilter(erode)).filter(ImageFilter.GaussianBlur(1.0))
    out = decontaminate(im, mask)
    return out.crop(out.getbbox())


def upscale4(im: Image.Image) -> Image.Image:
    import enhance
    m = enhance.model()
    import torch, numpy as np
    big2 = enhance.upscale(m, im)               # 2x
    return enhance.upscale(m, big2)             # 4x total


# Head-and-shoulders model
half = cut(Image.open(A / "aarohi.jpg"), erode=5)
half.save(A / "aarohi_model_half.png", optimize=True)
half.save(A / "aarohi_cutout.png", optimize=True)

# Full-body model from the character sheet (figure at x 620-842, y 8-728)
sheet = Image.open(A / "aarohi_character_sheet.png").convert("RGB")
body = sheet.crop((618, 8, 845, 728))
body = upscale4(body)
full = cut(body, erode=5, keep_largest=True)
full.save(A / "aarohi_model_full.png", optimize=True)

# Badge: make the white outside transparent (flood from corners only)
b = Image.open(A / "badge_1987_src.png").convert("RGBA")
w, h = b.size
px = b.load()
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
print("half", half.size, "full", full.size)
