#!/usr/bin/env python3
"""Pick 3 design-reference posters per day, at random, from the owner's library.

The owner chose the reference posters (reference_library/). Claude does not fetch references
from Pinterest or anywhere else. Every poster is used once before any is repeated.

Usage: python3 references.py output/<date>     (daily.py calls this automatically)
Writes output/<date>/refs/ref1.jpg … ref3.jpg and refs/refs.json.
"""
import json, random, sys, time, urllib.parse, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent
HIST = ROOT / "data" / "ref_history.json"


LIB = ROOT / "reference_library"
MASTER = ROOT / "reference_master.jpg"  # owner's fixed layout reference for every poster


def from_library(used: set, rng) -> list[dict]:
    """Owner-curated references: the 15 posters the owner chose, in reference_library/."""
    files = sorted(f for f in LIB.glob("*") if f.suffix.lower() in (".jpg", ".jpeg", ".png", ".webp"))
    fresh = [f for f in files if f"lib:{f.name}" not in used]
    rng.shuffle(fresh)
    if len(fresh) < 3:  # whole library used once -> new round (finish the old one first)
        rest = [f for f in files if f not in fresh]
        rng.shuffle(rest)
        fresh += rest
    return [{"id": f"lib:{f.name}", "url": f"reference_library/{f.name}", "title": f.stem,
             "image": str(f), "saves": 0, "topic": "library"} for f in fresh]


def main(day: Path, k: int = 3, seed=None) -> list[dict]:
    if MASTER.exists():  # owner's rule: every poster follows this one reference
        used = set(json.loads(HIST.read_text())) if HIST.exists() else set()
        ref = {"id": "master", "url": "reference_master.jpg", "title": "reference_master (owner's fixed layout)",
               "image": str(MASTER), "saves": 0, "topic": "library"}
        return save(day, [dict(ref) for _ in range(k)], used)
    rng = random.Random(seed or time.time())
    used = set(json.loads(HIST.read_text())) if HIST.exists() else set()
    lib = from_library(used, rng)
    if len(lib) < k:
        raise RuntimeError("reference_library/ needs at least 3 poster images")
    return save(day, lib[:k], used)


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
    main(day)
