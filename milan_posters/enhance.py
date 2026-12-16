#!/usr/bin/env python3
"""AI-upscale product photos (Real-ESRGAN) and make background-free cut-outs.

Usage: python3 enhance.py output/<date>
For every pN/imgK.jpg writes:
  pN/imgK_hd.jpg   upscaled 2x (min 2000 px on the long side), sharp
  pN/imgK_cut.png  same image with the background removed (for glow/shadow highlight)
Runs on CPU, free, no API key. Models are cached in ~/.cache/milan_posters.
"""
import sys, urllib.request
from pathlib import Path

import numpy as np
import torch
from PIL import Image, ImageFilter

CACHE = Path.home() / ".cache" / "milan_posters"
MODEL_URL = "https://github.com/xinntao/Real-ESRGAN/releases/download/v0.2.5.0/realesr-general-x4v3.pth"
torch.set_num_threads(max(1, torch.get_num_threads()))


def model():
    from spandrel import ModelLoader
    CACHE.mkdir(parents=True, exist_ok=True)
    f = CACHE / "realesr-general-x4v3.pth"
    if not f.exists():
        print("downloading upscaler model ...")
        urllib.request.urlretrieve(MODEL_URL, f)
    m = ModelLoader().load_from_file(str(f)).eval()
    return m


@torch.inference_mode()
def upscale(m, im: Image.Image, tile=384, pad=16) -> Image.Image:
    """4x model run in tiles; result resized to 2x (cleaner than raw 4x)."""
    x = torch.from_numpy(np.asarray(im.convert("RGB"), dtype=np.float32) / 255).permute(2, 0, 1)[None]
    _, _, h, w = x.shape
    s = m.scale
    out = torch.zeros(1, 3, h * s, w * s)
    for y0 in range(0, h, tile):
        for x0 in range(0, w, tile):
            y1, x1 = min(y0 + tile, h), min(x0 + tile, w)
            ya, xa, yb, xb = max(y0 - pad, 0), max(x0 - pad, 0), min(y1 + pad, h), min(x1 + pad, w)
            o = m(x[:, :, ya:yb, xa:xb]).clamp(0, 1)
            out[:, :, y0 * s:y1 * s, x0 * s:x1 * s] = o[:, :, (y0 - ya) * s:(y0 - ya + y1 - y0) * s, (x0 - xa) * s:(x0 - xa + x1 - x0) * s]
    big = Image.fromarray((out[0].permute(1, 2, 0).numpy() * 255).round().astype(np.uint8))
    return big.resize((w * 2, h * 2), Image.LANCZOS)


def cutout(im: Image.Image, session) -> Image.Image:
    from rembg import remove
    small = im.copy(); small.thumbnail((1600, 1600))
    mask = remove(small, session=session, only_mask=True).resize(im.size, Image.LANCZOS)
    mask = mask.point(lambda v: 0 if v < 24 else v).filter(ImageFilter.GaussianBlur(0.8))
    rgba = im.convert("RGBA"); rgba.putalpha(mask)
    solid = mask.point(lambda v: 255 if v > 40 else 0)  # crop to the real product, ignore faint noise
    return rgba.crop(solid.getbbox() or (0, 0, *im.size))


def white_bg_cutout(im: Image.Image, thr=246):
    """For catalog photos on a plain white background: remove only the white area connected to the
    image border, so white/light parts of the product (boxes, panels) are kept whole."""
    import numpy as np
    from scipy import ndimage as nd
    from PIL import ImageFilter
    a = np.asarray(im.convert("RGB")).astype(int)
    white = (a.min(axis=2) >= thr) & ((a.max(axis=2) - a.min(axis=2)) < 10)
    lab, _ = nd.label(white)
    border = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    fg = nd.binary_opening(~np.isin(lab, list(border)), iterations=2)
    l2, n2 = nd.label(fg)
    if n2:
        sizes = nd.sum(fg, l2, range(1, n2 + 1))
        fg = np.isin(l2, [i + 1 for i, v in enumerate(sizes) if v > 0.002 * fg.size])
    fg = nd.binary_fill_holes(fg)
    m = Image.fromarray((fg * 255).astype("uint8"))
    out = im.convert("RGBA"); out.putalpha(m.filter(ImageFilter.GaussianBlur(1.2)))
    return out.crop(m.getbbox() or (0, 0, *im.size))


def has_white_bg(im: Image.Image) -> bool:
    import numpy as np
    a = np.asarray(im.convert("L"))
    edge = np.concatenate([a[:8].ravel(), a[-8:].ravel(), a[:, :8].ravel(), a[:, -8:].ravel()])
    return (edge >= 245).mean() > 0.9


def main(day: Path):
    from rembg import new_session
    m, sess = model(), new_session("isnet-general-use")
    for f in sorted(day.glob("p*/img[0-9].jpg")):
        im = Image.open(f).convert("RGB")
        if max(im.size) > 1200:  # keep CPU time sane; 1200 -> 2400 px
            im.thumbnail((1200, 1200), Image.LANCZOS)
        hd = upscale(m, im)
        hd.save(f.with_name(f.stem + "_hd.jpg"), quality=93)
        cut = white_bg_cutout(hd) if has_white_bg(hd) else cutout(hd, sess)
        cut.save(f.with_name(f.stem + "_cut.png"), optimize=True)
        print(f"{f.relative_to(day)}: {im.size} -> {hd.size} (+ cut-out)")


if __name__ == "__main__":
    main(Path(sys.argv[1]).resolve())
