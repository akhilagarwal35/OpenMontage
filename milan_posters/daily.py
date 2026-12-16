#!/usr/bin/env python3
"""Pick N (=2) random catalog products + poster styles and write poster prompts.

Usage: python3 daily.py [--date YYYY-MM-DD] [--seed N]
Creates output/<date>/ with prompts.md, brief.json and product photos (pN/img*.jpg).
Products are not repeated until the whole catalog has been used once.
"""
import argparse, datetime as dt, json, random, shutil, subprocess, sys, time, urllib.request
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent
CATALOG = ROOT / "data" / "catalog.json"
HISTORY = ROOT / "data" / "history.json"
STYLES = json.loads((ROOT / "styles.json").read_text())

BRAND = {
    "name": "MILAN POWER",
    "tagline": "Commitment For Safety",
    "since": "SINCE 1987",
    "website": "milancables.com",
    "email": "ashok.agr.milan@gmail.com",
}
ANGLES = [
    "Trust and safety for every home",
    "Built for professional electricians and contractors",
    "Dealer favourite: quality that sells itself",
    "Engineered in India, trusted since 1987",
    "Premium quality at the right price",
    "Long life, zero compromise",
    "Power your projects with confidence",
    "Smart choice for modern homes and offices",
]
FORMATS = ["4:5 portrait poster, 1080x1350 px"]


def load_catalog() -> list[dict]:
    stale = not CATALOG.exists() or time.time() - CATALOG.stat().st_mtime > 7 * 86400
    if stale:
        print("refreshing catalog from website ...")
        try:
            subprocess.run([sys.executable, str(ROOT / "catalog.py")], check=True)
        except Exception as e:
            if not CATALOG.exists():
                raise
            print("catalog refresh failed, using cached copy:", e)
    return json.loads(CATALOG.read_text())["products"]


def fetch(url: str, dest: Path) -> Path:
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=60) as r, open(dest, "wb") as f:
        shutil.copyfileobj(r, f)
    return dest


def shrink(path: Path, max_side: int = 1400) -> None:
    """Keep photos light: max 1400 px, JPEG q90."""
    from PIL import Image
    im = Image.open(path)
    im = im.convert("RGB")
    im.thumbnail((max_side, max_side))
    im.save(path, "JPEG", quality=90)


N = 2  # owner's rule: 2 posters a day, different products


def qr_reward(p):
    """Rs amount for the 'scan QR and get Rs X' offer, or None (data/qr_rewards.json)."""
    f = ROOT / "data" / "qr_rewards.json"
    if not f.exists():
        return None
    for r in json.loads(f.read_text())["rules"]:
        t, c = p["title"].upper(), p.get("category", "").upper()
        if any(k in t for k in r.get("match_title", [])) or any(k in c for k in r.get("match_category", [])):
            return r["amount"]
    return None


def pick_sequential(products, rng):
    """Owner's rule (16 Dec 2026): go through the catalog in website order (category 1, item 1, ...).
    data/catalog_order.json is the order (catalog_order.py); data/sequence.json keeps the next position."""
    order = json.loads((ROOT / "data" / "catalog_order.json").read_text())
    stop = ROOT / "data" / "discontinued.json"
    gone = {d["id"] for d in json.loads(stop.read_text())} if stop.exists() else set()
    by_id = {p["id"]: p for p in products}
    seq_f = ROOT / "data" / "sequence.json"
    pos = json.loads(seq_f.read_text())["next"] if seq_f.exists() else 0
    chosen, guard = [], 0
    while len(chosen) < N and guard < 2 * len(order):
        o = order[pos % len(order)]
        pos += 1; guard += 1
        if o["id"] in gone or o["id"] not in by_id:
            continue
        chosen.append(by_id[o["id"]])
    seq_f.write_text(json.dumps({"next": pos % len(order), "_note": "next index in catalog_order.json"}, indent=1))
    styles = rng.sample(STYLES, N)
    return chosen, styles


def pick(products, history, rng):
    if (ROOT / "data" / "catalog_order.json").exists():
        return pick_sequential(products, rng)
    stop = ROOT / "data" / "discontinued.json"  # owner said these are discontinued: never use
    if stop.exists():
        gone = {d["id"] for d in json.loads(stop.read_text())}
        products = [p for p in products if p["id"] not in gone]
    used = {pid for day in history for pid in day["products"]}
    pool = [p for p in products if p["id"] not in used]
    if len(pool) < N:  # whole catalog done -> start a new round
        pool = products[:]
    rng.shuffle(pool)
    chosen, cats = [], set()
    for p in pool:  # different categories when possible
        if p["category"] not in cats:
            chosen.append(p); cats.add(p["category"])
        if len(chosen) == N:
            break
    for p in pool:
        if len(chosen) == N:
            break
        if p not in chosen:
            chosen.append(p)
    recent = set(history[-1]["styles"]) if history else set()
    style_pool = [s for s in STYLES if s["id"] not in recent] or STYLES[:]
    styles = rng.sample(style_pool, N)
    return chosen, styles


def prompt_for(p, style, angle, n_imgs, ref=None):
    ref_block = ""
    if ref:
        ref_block = f"""DESIGN REFERENCE (owner-chosen poster from reference_library): {ref['file']}
- Study it closely and recreate its LAYOUT as close as possible: big 2-line headline at the top (one word highlighted), a short tagline under it, the product large in the centre on a soft light floor with light diagonal panels, a row of 4-5 feature icons with labels and thin dividers, an AVAILABLE NOW / ENQUIRE NOW button and the website at the bottom.
- COLOURS: use the Milan Power brand colours (deep purple #2a0b3d to #6B2391 at the top fading to white/lavender at the bottom, white text, a brighter purple #8e3fc8 highlight word), NOT the reference colours.
- Milan Power logo at the TOP-LEFT and the official since-1987 badge at the TOP (centre); see DAILY_RUN.md 1a and master_template2.py.
- Do NOT copy its brand, logo, text, people or photos; product photos and details come ONLY from the Milan Power catalog.
- Use Aarohi (model) ONLY if the reference uses a person/model; otherwise make the poster without a model.

"""
    specs = "\n".join(f"  - {d}" for d in p["details"]) or "  - (no extra specifications listed)"
    photos = ", ".join(f"img{i+1}.jpg" for i in range(n_imgs))
    return f"""Create a clean, premium promotional poster for MILAN POWER, an Indian electrical brand, in the visual standard of a big multinational company (Schneider Electric, Siemens, Philips, Havells).

FORMAT: {FORMATS[0]}, print-sharp, social-media ready.

{ref_block}STYLE (only if there is no reference): {style['name']}
- Look & feel: {style['look']}
- Colour palette: {style['palette']}
- Typography: {style['fonts']}
- Logo version: {style['logo']}

PRODUCT (use these real details exactly; do not invent specifications):
- Product name: {p['title']}
- Category: {p['category'].title()}
- Product code: {p['code']}
- Specifications:
{specs}

PRODUCT PHOTOS: {photos} (real catalog photos, AI-upscaled 2x as imgN_hd.jpg; background-free cut-outs as imgN_cut.png). The product is the HERO and must be strongly highlighted: big (at least ~45% of the poster width), placed on a bright halo/spotlight with light rays or a pedestal, a soft floor shadow and a glow drop-shadow around the cut-out, so the eye goes to the product first. Use the first clean shot as hero; use the variation photo(s) as a smaller secondary view if they add value. Do not redraw or alter the product.

MUST INCLUDE:
1. The official MILAN POWER logo (with "Commitment For Safety"), clearly visible, top area.
2. The official "since 1987 / सालों का अटूट विश्वास" badge (assets/badge_1987.png), used as-is, never redrawn.
3. AAROHI, the Milan Power brand ambassador, is OPTIONAL: use her like a model in a brand ad (assets/aarohi_model_full.png full-body standing, or assets/aarohi_model_half.png head-and-shoulders) only when the design reference uses a model or it clearly suits the poster; otherwise no model. When used: about 25-40% of the poster height, at the side, never covering the product and never bigger than it, with a small speech-bubble quote.
4. Headline: a short, powerful line about this product (theme: "{angle}"). Max 6 words.
5. The product name and 3-5 key specifications from the list above, as clean readable points.
6. Footer with website only: {BRAND['website']}. NO phone or mobile number anywhere.

RULES: Lots of white space, strong visual hierarchy, max 2 font families, perfect alignment, no clutter, no spelling mistakes, no fake certifications or prices, every text element readable on a phone screen."""


def reprompt(day: Path):
    b = json.loads((day / "brief.json").read_text())
    refs = json.loads((day / "refs" / "refs.json").read_text())
    md = [f"# Milan Power — daily poster prompts — {b['date']}\n"]
    for p, ref in zip(b["posters"], refs):
        p["reference"] = ref
        pr = prompt_for(p["product"], p["style"], p["angle"], len(p["photos"]), ref)
        (day / f"p{p['slot']}" / "prompt.txt").write_text(pr)
        md.append(f"## Poster {p['slot']}: {p['product']['title']}\nReference: {ref['file']} ({ref['url']}) · Catalog: {p['product']['url']}\n\n```\n{pr}\n```\n")
    (day / "brief.json").write_text(json.dumps(b, ensure_ascii=False, indent=1))
    (day / "prompts.md").write_text("\n".join(md))
    print("prompts rewritten with references")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--date", default=dt.datetime.now(ZoneInfo("Asia/Kolkata")).date().isoformat())
    ap.add_argument("--seed", type=int)
    ap.add_argument("--reprompt", action="store_true", help="rewrite today's prompts using refs/refs.json (after references.py --pick)")
    a = ap.parse_args()
    if a.reprompt:
        return reprompt(ROOT / "output" / a.date)
    products = load_catalog()
    history = json.loads(HISTORY.read_text()) if HISTORY.exists() else []
    history = [h for h in history if h["date"] != a.date]  # re-running a day replaces it
    rng = random.Random(a.seed if a.seed is not None else f"{a.date}-{time.time()}")
    chosen, styles = pick(products, history, rng)
    angles = rng.sample(ANGLES, N)

    day = ROOT / "output" / a.date
    if day.exists():
        shutil.rmtree(day)
    day.mkdir(parents=True)
    refs = []
    try:
        import references
        refs = references.main(day, N)
    except Exception as e:
        print("WARNING: no references today, using style library only:", e)
    brief, md = [], [f"# Milan Power — daily poster prompts — {a.date}\n"]
    for i, (p, s, ang) in enumerate(zip(chosen, styles, angles), 1):
        pdir = day / f"p{i}"
        pdir.mkdir()
        imgs = p["images"][:3]
        for k, u in enumerate(imgs, 1):
            shrink(fetch(u, pdir / f"img{k}.jpg"))
        ref = refs[i - 1] if len(refs) >= i else None
        prompt = prompt_for(p, s, ang, len(imgs), ref)
        (pdir / "prompt.txt").write_text(prompt)
        reward = qr_reward(p)
        if reward:
            prompt += f"\n\nQR OFFER (owner's rule): show clearly 'Scan the QR on the pack and get Rs {reward}/-' for electricians."
            (pdir / "prompt.txt").write_text(prompt)
        brief.append({"slot": i, "qr_reward": reward, "product": p, "style": s, "angle": ang, "reference": ref,
                      "photos": [f"p{i}/img{k}.jpg" for k in range(1, len(imgs) + 1)]})
        refline = f" · Reference: [{ref["title"]}]({ref['url']})" if ref else ""
        md.append(f"## Poster {i}: {p['title']}\nStyle: **{s['name']}**{refline} · Catalog: {p['url']}\n\n```\n{prompt}\n```\n")
    (day / "brief.json").write_text(json.dumps({"date": a.date, "brand": BRAND, "posters": brief}, ensure_ascii=False, indent=1))
    (day / "prompts.md").write_text("\n".join(md))
    history.append({"date": a.date, "products": [p["id"] for p in chosen], "styles": [s["id"] for s in styles]})
    HISTORY.write_text(json.dumps(history, indent=1))
    for b in brief:
        print(f"p{b['slot']}: {b['product']['title']}  [{b['style']['name']}]")
    print("output:", day)


if __name__ == "__main__":
    main()
