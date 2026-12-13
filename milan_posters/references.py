#!/usr/bin/env python3
"""Pick 3 trending product-promotion posters from Pinterest as daily design references.

Usage: python3 references.py output/<date>     (daily.py calls this automatically)
Writes output/<date>/refs/ref1.jpg … ref3.jpg and refs/refs.json (pin link, title, saves).
A pin is never reused (data/ref_history.json). Search topics rotate every day.
"""
import json, random, sys, time, urllib.parse, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent
HIST = ROOT / "data" / "ref_history.json"
TOPICS = [
    "product promotional poster design", "creative product advertising poster",
    "electrical product poster design", "led light advertisement poster",
    "minimal product poster social media", "home appliance ad poster design",
    "lighting product ad creative", "product launch poster design",
    "premium product poster layout", "brand product social media post design",
    "fan advertisement poster", "switch board product poster",
    "cable wire advertisement poster", "3d product advertising poster",
]
UA = {"User-Agent": "Mozilla/5.0", "Accept": "application/json", "X-Requested-With": "XMLHttpRequest"}


def search(query: str, n: int = 50) -> list[dict]:
    data = json.dumps({"options": {"query": query, "scope": "pins", "page_size": n}, "context": {}})
    url = ("https://www.pinterest.com/resource/BaseSearchResource/get/?source_url="
           + urllib.parse.quote(f"/search/pins/?q={query}") + "&data=" + urllib.parse.quote(data))
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40) as r:
        res = json.load(r)["resource_response"]["data"]["results"]
    pins = []
    for p in res:
        img = (p.get("images") or {}).get("orig") or {}
        if not img.get("url") or p.get("videos") or p.get("is_promoted"):
            continue
        if img.get("height", 0) < img.get("width", 1) * 0.9:  # posters are portrait/square
            continue
        stats = (p.get("aggregated_pin_data") or {}).get("aggregated_stats") or {}
        pins.append({"id": str(p["id"]), "url": f"https://www.pinterest.com/pin/{p['id']}/",
                     "title": (p.get("grid_title") or p.get("title") or "").strip(),
                     "image": img["url"], "saves": stats.get("saves") or p.get("repin_count") or 0,
                     "topic": query})
    return pins


def main(day: Path, k: int = 3, seed=None) -> list[dict]:
    rng = random.Random(seed or time.time())
    used = set(json.loads(HIST.read_text())) if HIST.exists() else set()
    topics = rng.sample(TOPICS, 4)
    pool = []
    for t in topics:
        try:
            pool += [p for p in search(t) if p["id"] not in used]
        except Exception as e:
            print("pinterest search failed:", t, e)
    if not pool:
        raise RuntimeError("no Pinterest references found")
    pool.sort(key=lambda p: -p["saves"])  # trending = most saved
    top = pool[:24]
    rng.shuffle(top)
    chosen, seen_topics = [], set()
    for p in top:  # different search topics when possible
        if p["topic"] not in seen_topics or len(top) < 6:
            chosen.append(p); seen_topics.add(p["topic"])
        if len(chosen) == k:
            break
    out = day / "refs"
    out.mkdir(parents=True, exist_ok=True)
    for i, p in enumerate(chosen, 1):
        req = urllib.request.Request(p["image"], headers={"User-Agent": "Mozilla/5.0"})
        (out / f"ref{i}.jpg").write_bytes(urllib.request.urlopen(req, timeout=60).read())
        p["file"] = f"refs/ref{i}.jpg"
    (out / "refs.json").write_text(json.dumps(chosen, ensure_ascii=False, indent=1))
    HIST.write_text(json.dumps(sorted(used | {p["id"] for p in chosen})))
    for p in chosen:
        print(f"{p['file']}: {p['title'][:60]!r} ({p['saves']} saves) {p['url']}")
    return chosen


if __name__ == "__main__":
    main(Path(sys.argv[1]).resolve())
