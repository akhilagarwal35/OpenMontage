# Daily run: 2 Milan Power promotional posters

These are the steps the scheduled Claude session follows every day. Work from this folder (`milan_posters/`).

## 1. Pick products and write prompts
```bash
pip install pillow >/dev/null 2>&1 || true
python3 daily.py            # today's date in India (Asia/Kolkata)
```
This picks 2 random products from different categories. A product isn't repeated until all ~262 have been used. It also picks styles from `styles.json`, never the same as yesterday's, and writes:
- `output/<date>/prompts.md`: the poster prompts (also `pN/prompt.txt`)
- `output/<date>/brief.json`: product data, style and headline angle per poster
- `output/<date>/pN/img1.jpg …`: the real catalog photos
- `output/<date>/refs/ref1.jpg, ref2.jpg` + `refs.json`: copies of the owner's fixed layout `reference_master.jpg`. **Never fetch references from Pinterest or anywhere else** (owner's rule).

## 1a. References (OWNER'S RULE, 16 Dec 2026)
- **Only 2 posters a day**, 2 different products (`daily.py` does this).
- **Every poster follows ONE fixed layout: `reference_master.jpg`** (the owner's Milan Power "M.S. Modular Box Grey" poster). Build each `poster.html` with `master_template2.py` (`page(...)`; see `output/2026-12-16-c/make.py` for a working example), then tune the product size/position after looking at the render.
  - Logo `assets/logo_purple.png` top-left, since-1987 badge `assets/badge_1987.png` top-centre (both are the owner's official files, use as-is), purple hexagon top-right with one key catalog fact.
  - Big purple headline left with a pill word, a black spec line, 4 feature rows (only catalog facts), product on the purple podium at the right, bottom bar: PERFECT FOR (from catalog "suitable for") or AVAILABLE COLOURS (if the catalog lists colours).
  - Milan Power brand colours (purple + white).
- The older layout `reference_master_nova.jpg` / `master_template.py` and the 15 posters in `reference_library/` are not used now.
- **ORDER (owner's rule, 16 Dec):** products are NOT random any more. `daily.py` goes through the catalog in website order (category 1 item 1, item 2, ...), using `data/catalog_order.json` (refresh with `python3 catalog_order.py`) and the pointer in `data/sequence.json`. Discontinued items are skipped.
- **AUDIENCE: electricians.** Feature rows should tell an electrician about the product's QUALITY and EFFICIENCY (pure copper, insulation, conductivity, lumen/watt, strength...), only from catalog facts.
- **LANGUAGE: the whole poster in HINDI** (owner's rule, 16 Dec): headline, pill, spec, feature rows, bar title and colour names in Devanagari (fonts Teko/Mukta are loaded by master_template2). Keep only the website, codes, numbers and units like IS 694 / FR in English. Logo stays the official PURPLE logo.
- **QR REWARD:** for HOUSE WIRE, MODULAR PLATE and LED LIGHTS, pass `qr=True` to `page()`: the hexagon then shows "QR कोड स्कैन करें / और पाएँ / ₹30/- ₹50/- या ₹100/-" (`brief.json` `qr_reward` tells which products). Other products: hexagon shows one key catalog fact in Hindi.
- **PRODUCT PLACEMENT:** product big, standing ON the purple podium (its bottom at about y=1050), never covering the headline pill, the spec line or the feature text. Check the render.
- Cut-outs: `enhance.py` now removes only the white background around white-background catalog photos (`white_bg_cutout`), so boxes stay whole. Always zoom into the product on the render: no missing box edges, no white patches.
- Don't put a warranty on posters unless the owner asks.
- `data/discontinued.json`: products the owner discontinued. `daily.py` never picks them. When the owner says a product is discontinued, add it there.

## 1b. Upscale photos (AI, free, on this machine)
```bash
pip install -q torch torchvision --index-url https://download.pytorch.org/whl/cpu 2>/dev/null
pip install -q spandrel rembg onnxruntime 2>/dev/null
python3 enhance.py output/<date>      # ~3 min on CPU
```
For every `pN/imgK.jpg` this makes `imgK_hd.jpg` (Real-ESRGAN 2x upscale) and `imgK_cut.png` (background removed). **Always use the `_hd` / `_cut` files in posters, never the raw `imgK.jpg`.** If `import torchvision` fails, run `pip install --force-reinstall --no-deps torchvision --index-url https://download.pytorch.org/whl/cpu`.

## 2. Design each poster (you, Claude)
For each `pN`, read `pN/prompt.txt` and **look at every `pN/img*.jpg`** before designing. Then write `pN/poster.html`:
- Canvas is exactly **1080×1350**. Set `html,body{width:1080px;height:1350px;overflow:hidden}` and use absolute positioning or a fixed grid. Nothing may overflow.
- Logo: `../../../assets/logo_purple.png` on light backgrounds, `../../../assets/logo_white.png` on dark or purple ones. Never stretch it.
- **Badge:** always the owner's official badge `../../../assets/badge_1987.png` ("since 1987 / सालों का अटूट विश्वास"). Use it as-is (width 150–200 px). Never draw your own 1987 seal.
- **Design reference (owner's rule):** before designing poster N, LOOK at `refs/refN.jpg`. Recreate its layout, composition, background treatment, graphic effects, typography mood and energy for the Milan Power product. Never copy its brand, logo, text, people or photos: only the design idea. **Take the colour combination from the reference** (background, accent, text colours); only the Milan Power logo and the official badge keep their own colours. Product photos and details come ONLY from the catalog. If there are no refs today, use the style from `styles.json`.
- **Aarohi is optional** (owner's rule): use her like a model in a brand ad **only when the reference poster has a person or model**; otherwise make the poster without her. When used: full-body standing cut-out `../../../assets/aarohi_model_full.png` or head-and-shoulders `../../../assets/aarohi_model_half.png`, about 25–40% of poster height, at the side, soft floor shadow, small speech-bubble opinion quote + "— AAROHI, MILAN POWER". Never covering the product or bigger than it; face and feet never cut off.
- **NO phone or mobile number anywhere.** Footer: `milancables.com` only.
- Must include the product name and 3–5 real specs.
- **Product = hero, strongly highlighted** (owner's rule): the biggest, brightest thing on the poster, at least ~45% of the poster width. Use the `_cut.png` on a bright halo/spotlight (radial gradient), plus light rays (`repeating-conic-gradient` with a radial mask) or a pedestal, a soft floor shadow, and `filter: drop-shadow(0 30px 28px rgba(0,0,0,.35)) drop-shadow(0 0 30px <light glow>)`. Make sure the product is never cut off by a container edge (check its full size: cut-outs are cropped tight). If a `_cut.png` is bad (white product on white, lifestyle photo, half-transparent), use the `_hd.jpg` inside a white card with the same glow.
- Fonts: Google Fonts `<link>`, at most 2 families, the ones the style names.
- Skip any photo that is already a poster or advertisement (has its own text or graphics). Prefer clean product shots as the hero, and use lifestyle shots only as small insets.
- **Only use facts that appear in that product's catalog details.** No invented specs, prices, certifications, discounts or "Made in India", unless the details say so. Fix obvious spelling mistakes from the catalog (e.g. "Vergin" → "Virgin").
- Each poster must look clearly different: follow its own style. Don't reuse yesterday's layouts; vary the composition (hero left/right/top, split, grid, diagonal).

## 3. Render and check
```bash
node render.mjs output/<date>
```
This writes `pN/poster.jpg` (2160×2700, sharp enough for print and WhatsApp). **Open each poster.jpg (resize to ~540 px wide to view) and check it**: no overlapping text, product not cut off or floating oddly, product clearly the hero, logo + official badge visible, layout clearly follows its reference, Aarohi only where the reference suits a model (face and feet not cut), product bigger and brighter than everything else, no phone number, no empty areas, all text readable. Fix the HTML and re-render until both are clean.

## 4. Save
Add the day to the gallery and commit (product photos are git-ignored):
```bash
python3 gallery.py
git add -A . && git commit -m "Milan Power posters <date>" && git push origin HEAD
```
