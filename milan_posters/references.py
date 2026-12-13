#!/usr/bin/env python3
"""Pick 3 design-reference posters per day.

First choice: the owner's own library, reference_library/ (poster images saved from Pinterest).
Otherwise: open public Pinterest idea pages in a browser, save ~30 trending posters as
candidates + a numbered sheet; Claude looks at the sheet and picks 3 with --pick A B C.

Usage: python3 references.py output/<date>     (daily.py calls this automatically)
Writes output/<date>/refs/ref1.jpg … ref3.jpg and refs/refs.json (pin link, title, saves).
A pin is never reused (data/ref_history.json). Search topics rotate every day.
"""
import json, random, sys, time, urllib.parse, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent
HIST = ROOT / "data" / "ref_history.json"


LIB = ROOT / "reference_library"


def from_library(used: set, rng) -> list[dict]:
    """Owner-curated references: poster images saved from Pinterest into reference_library/."""
    files = sorted(f for f in LIB.glob("*") if f.suffix.lower() in (".jpg", ".jpeg", ".png", ".webp"))
    fresh = [f for f in files if f"lib:{f.name}" not in used]
    if len(fresh) < 3:  # whole library used once -> start a new round
        fresh = files
    rng.shuffle(fresh)
    return [{"id": f"lib:{f.name}", "url": f"reference_library/{f.name}", "title": f.stem,
             "image": str(f), "saves": 0, "topic": "library"} for f in fresh]


def main(day: Path, k: int = 3, seed=None) -> list[dict]:
    rng = random.Random(seed or time.time())
    used = set(json.loads(HIST.read_text())) if HIST.exists() else set()
    lib = from_library(used, rng)
    if len(lib) >= k:
        return save(day, lib[:k], used)
    return candidates(day, used, rng)


IDEA_PAGES = [
    "https://www.pinterest.com/ideas/led-lights-advertisement/931619598475/",
    "https://www.pinterest.com/ideas/led-bulb-advertisement/911257203444/",
    "https://www.pinterest.com/ideas/lamp-poster-design/935173004246/",
    "https://www.pinterest.com/ideas/fan-advertisement-poster/933381511142/",
    "https://www.pinterest.com/ideas/electric-wires-and-cables-advertisement/949605239243/",
    "https://www.pinterest.com/ideas/modern-electrician-ad-design/951544894200/",
    "https://www.pinterest.com/ideas/electricity-design-poster/953753648361/",
]


def candidates(day: Path, used: set, rng, n_pages=3, max_c=30) -> list[dict]:
    """Open public Pinterest idea pages in a browser; save up to 30 trending posters as candidates
    plus a numbered contact sheet. Claude then picks the 3 that fit the day's products
    (python3 references.py output/<date> --pick A B C)."""
    import subprocess
    from io import BytesIO
    from PIL import Image, ImageDraw
    pages = rng.sample(IDEA_PAGES, n_pages)
    tmp = day / "refs" / "pins.json"
    tmp.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["node", str(ROOT / "pinterest_grab.mjs"), str(tmp), *pages], check=True, timeout=300)
    pins, seen = [], set()
    for x in json.loads(tmp.read_text()):
        if x["src"] in seen or x["src"] in used:
            continue
        seen.add(x["src"])
        pins.append(x)
    pins.sort(key=lambda x: x["rank"])  # top of the page = trending
    cdir = day / "refs" / "candidates"
    cdir.mkdir(parents=True, exist_ok=True)
    keep = []
    for x in pins:
        if len(keep) >= max_c:
            break
        try:
            req = urllib.request.Request(x["src"], headers={"User-Agent": "Mozilla/5.0"})
            im = Image.open(BytesIO(urllib.request.urlopen(req, timeout=40).read())).convert("RGB")
        except Exception:
            continue
        im.save(cdir / f"c{len(keep):02d}.jpg", quality=90)
        keep.append({"id": x["src"], "url": x["page"], "image": x["src"], "title": "", "topic": "pinterest-ideas",
                     "candidate": f"refs/candidates/c{len(keep):02d}.jpg"})
    (day / "refs" / "candidates.json").write_text(json.dumps(keep, indent=1))
    cols, tw, th = 6, 220, 300
    sheet = Image.new("RGB", (cols * tw, ((len(keep) + cols - 1) // cols) * th), "white")
    d = ImageDraw.Draw(sheet)
    for i in range(len(keep)):
        im = Image.open(cdir / f"c{i:02d}.jpg"); im.thumbnail((tw - 6, th - 6))
        x0, y0 = (i % cols) * tw, (i // cols) * th
        sheet.paste(im, (x0 + 3, y0 + 3)); d.rectangle((x0, y0, x0 + 34, y0 + 22), fill="red"); d.text((x0 + 6, y0 + 5), str(i), fill="white")
    sheet.save(day / "refs" / "candidates_sheet.jpg", quality=85)
    print(f"{len(keep)} candidates -> refs/candidates_sheet.jpg ; now pick 3: python3 references.py {day} --pick A B C")
    return []


def pick(day: Path, nums: list[int]) -> list[dict]:
    cands = json.loads((day / "refs" / "candidates.json").read_text())
    used = set(json.loads(HIST.read_text())) if HIST.exists() else set()
    chosen = [dict(cands[n], image=str(day / cands[n]["candidate"]), topic="library") for n in nums]
    for c in chosen:
        c["topic"] = "pinterest-ideas"
    return save(day, chosen, used, local=True)


def save(day: Path, chosen: list[dict], used: set, local=False) -> list[dict]:
    from PIL import Image
    out = day / "refs"
    out.mkdir(parents=True, exist_ok=True)
    for i, p in enumerate(chosen, 1):
        dest = out / f"ref{i}.jpg"
        if local or p["topic"] == "library":
            Image.open(p["image"]).convert("RGB").save(dest, quality=92)
        else:
            req = urllib.request.Request(p["image"], headers={"User-Agent": "Mozilla/5.0"})
            dest.write_bytes(urllib.request.urlopen(req, timeout=60).read())
        p["file"] = f"refs/ref{i}.jpg"
    (out / "refs.json").write_text(json.dumps(chosen, ensure_ascii=False, indent=1))
    HIST.write_text(json.dumps(sorted(used | {p["id"] for p in chosen})))
    for p in chosen:
        print(f"{p['file']}: {p['title'][:60]!r} ({p['saves']} saves) {p['url']}")
    return chosen


if __name__ == "__main__":
    day = Path(sys.argv[1]).resolve()
    if "--pick" in sys.argv:
        pick(day, [int(n) for n in sys.argv[sys.argv.index("--pick") + 1:]])
    else:
        main(day)
