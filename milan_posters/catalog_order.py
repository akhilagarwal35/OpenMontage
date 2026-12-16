#!/usr/bin/env python3
"""Website order of the catalog: category (home page order) -> sub-category -> products.

Owner's rule (16 Dec 2026): posters go through the catalog in this order, starting with the
1st item of the 1st category. Writes data/catalog_order.json (list of {id, slug, title, category, sub}).
"""
import base64, json, re, urllib.parse
from catalog import BASE, ROOT, get, clean

def uniq(xs):
    out = []
    for x in xs:
        if x not in out:
            out.append(x)
    return out

def links(page, kind):
    return uniq(re.findall(rf'href="{re.escape(BASE)}/{kind}/([^"]+)"', page))

def main():
    home = get(BASE + "/")
    names = dict((s, clean(n)) for s, n in re.findall(rf'href="{re.escape(BASE)}/subcategory/([^"]+)">\s*([^<]*\w[^<]*)<', home))
    order = []
    for cat in links(home, "subcategory"):
        cp = get(f"{BASE}/subcategory/{cat}")
        subs = links(cp, "catproduct")
        for sub in subs:
            seen_pages, page_no = set(), 1
            while True:
                url = f"{BASE}/catproduct/{sub}" + (f"?page={page_no}" if page_no > 1 else "")
                pg = get(url)
                prods = links(pg, "productdetails")
                new = [p for p in prods if p not in seen_pages]
                if not new:
                    break
                for s in new:
                    seen_pages.add(s)
                    try:
                        pid = int(base64.b64decode(urllib.parse.unquote(s)).decode())
                    except Exception:
                        pid = None
                    if pid not in [o["id"] for o in order]:
                        order.append({"id": pid, "slug": s, "category": names.get(cat, cat), "sub": sub})
                if f"page={page_no + 1}" not in pg:
                    break
                page_no += 1
    (ROOT / "data" / "catalog_order.json").write_text(json.dumps(order, indent=1, ensure_ascii=False))
    print(len(order), "products in website order")

if __name__ == "__main__":
    main()
