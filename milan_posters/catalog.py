#!/usr/bin/env python3
"""Scrape the Milan Power digital catalog into data/catalog.json.

Usage: python3 catalog.py            # refresh catalog (all products)
"""
import base64, html, json, re, sys, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

BASE = "https://milanweb.softwaredukaan.in"
ROOT = Path(__file__).resolve().parent
OUT = ROOT / "data" / "catalog.json"
UA = {"User-Agent": "Mozilla/5.0 (catalog-poster-bot)"}


def get(url: str) -> str:
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=40) as r:
        return r.read().decode("utf-8", "replace")


def clean(s: str) -> str:
    s = re.sub(r"<[^>]+>", " ", s)
    s = html.unescape(s).replace("\xa0", " ")
    return re.sub(r"\s+", " ", s).strip()


def parse_product(slug: str) -> dict | None:
    url = f"{BASE}/productdetails/{slug}"
    page = get(url)
    m = re.search(r'class="epix-single-product-title">(.*?)</h4>', page, re.S)
    if not m:
        return None
    title = clean(m.group(1))
    cat = re.search(r'class="epix-breadcrumb-title">(.*?)</h4>', page, re.S)
    desc = re.search(r'epix-product-details-short-description">(.*?)<form', page, re.S)
    details = []
    if desc:
        details = [clean(li) for li in re.findall(r"<li[^>]*>(.*?)</li>", desc.group(1), re.S)]
        if not details:
            details = [clean(p) for p in re.findall(r"<p[^>]*>(.*?)</p>", desc.group(1), re.S)]
    details = [d for d in details if d and d.upper() != title.upper()]
    code = re.search(r'class="bg-primary text-light">\s*(.*?)\s*</a>', page, re.S)
    imgs = []
    for u in re.findall(r'data-zoom-image="([^"]+uploads/products/[^"]+)"', page):
        if u not in imgs:
            imgs.append(u)
    try:
        pid = int(base64.b64decode(urllib.parse.unquote(slug)).decode())
    except Exception:
        pid = None
    return {
        "id": pid,
        "slug": slug,
        "url": url,
        "title": title,
        "category": clean(cat.group(1)) if cat else "",
        "code": clean(code.group(1)) if code else "",
        "details": details,
        "images": imgs,
    }


def main() -> None:
    home = get(BASE + "/")
    slugs = sorted(set(re.findall(r"/productdetails/([^\"'#?]+)", home)))
    # Also crawl sub-category pages in case some products are not on the home page.
    for sc in sorted(set(re.findall(r"/subcategory/([^\"'#?]+)", home))):
        try:
            slugs = sorted(set(slugs) | set(re.findall(r"/productdetails/([^\"'#?]+)", get(f"{BASE}/subcategory/{sc}"))))
        except Exception as e:
            print("subcategory fail", sc, e, file=sys.stderr)
    print(f"found {len(slugs)} product links")

    def safe(s):
        try:
            return parse_product(s)
        except Exception as e:
            print("fail", s, e, file=sys.stderr)
            return None

    with ThreadPoolExecutor(8) as ex:
        products = [p for p in ex.map(safe, slugs) if p and p["images"]]
    products.sort(key=lambda p: (p["id"] is None, p["id"]))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps({"source": BASE, "count": len(products), "products": products}, ensure_ascii=False, indent=1))
    print(f"saved {len(products)} products with photos -> {OUT}")


if __name__ == "__main__":
    main()
