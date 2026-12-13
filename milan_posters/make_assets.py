#!/usr/bin/env python3
"""Download the Milan Power logo and make transparent purple + white PNG versions."""
import urllib.request
from io import BytesIO
from pathlib import Path
from PIL import Image

LOGO_URL = "https://milanweb.softwaredukaan.in/uploads/settings//MyOIMIcgNfANuWtbPYlzCkXhsS7LLxLHEgiuweNe.jpg"
A = Path(__file__).resolve().parent / "assets"
A.mkdir(exist_ok=True)
req = urllib.request.Request(LOGO_URL, headers={"User-Agent": "Mozilla/5.0"})
img = Image.open(BytesIO(urllib.request.urlopen(req, timeout=40).read())).convert("RGB")
img.save(A / "logo_original.jpg", quality=95)
w, h = img.size
purple = Image.new("RGBA", (w, h))
white = Image.new("RGBA", (w, h))
pp, wp, src = purple.load(), white.load(), img.load()
for y in range(h):
    for x in range(w):
        r, g, b = src[x, y]
        # alpha = how far the pixel is from white
        a = max(0, min(255, int((255 - min(r, g, b)) * 1.6)))
        pp[x, y] = (107, 35, 145, a)   # brand purple #6B2391
        wp[x, y] = (255, 255, 255, a)
bbox = purple.getbbox()
purple.crop(bbox).save(A / "logo_purple.png")
white.crop(bbox).save(A / "logo_white.png")
print("assets ready:", sorted(p.name for p in A.iterdir()))
