# Daily run: 3 Milan Power promotional posters

These are the steps the scheduled Claude session follows every day. Work from this folder (`milan_posters/`).

## 1. Pick products and write prompts
```bash
pip install pillow >/dev/null 2>&1 || true
python3 daily.py            # today's date in India (Asia/Kolkata)
```
This picks 3 random products from 3 different categories. A product isn't repeated until all ~262 have been used. It also picks 3 different styles from `styles.json`, never the same as yesterday's, and writes:
- `output/<date>/prompts.md`: the 3 poster prompts (also `pN/prompt.txt`)
- `output/<date>/brief.json`: product data, style and headline angle per poster
- `output/<date>/pN/img1.jpg …`: the real catalog photos

## 2. Design each poster (you, Claude)
For each `pN`, read `pN/prompt.txt` and **look at every `pN/img*.jpg`** before designing. Then write `pN/poster.html`:
- Canvas is exactly **1080×1350**. Set `html,body{width:1080px;height:1350px;overflow:hidden}` and use absolute positioning or a fixed grid. Nothing may overflow.
- Logo: `../../../assets/logo_purple.png` on light backgrounds, `../../../assets/logo_white.png` on dark or purple ones. Never stretch it.
- Must include the **SINCE 1987** badge/seal, the product name, 3–5 real specs, and the footer `+91-7851058589 | milancables.com`.
- Fonts: Google Fonts `<link>`, at most 2 families, the ones the style names.
- Photos are on white backgrounds. On light backgrounds use `mix-blend-mode:multiply`. On dark ones put the photo on a white or light card.
- Skip any photo that is already a poster or advertisement (has its own text or graphics). Prefer clean product shots as the hero, and use lifestyle shots only as small insets.
- **Only use facts that appear in that product's catalog details.** No invented specs, prices, certifications, discounts or "Made in India", unless the details say so. Fix obvious spelling mistakes from the catalog (e.g. "Vergin" → "Virgin").
- Each poster must look clearly different: follow its own style. Don't reuse yesterday's layouts; vary the composition (hero left/right/top, split, grid, diagonal).

## 3. Render and check
```bash
node render.mjs output/<date>
```
This writes `pN/poster.jpg` (2160×2700, sharp enough for print and WhatsApp). **Open each poster.jpg (resize to ~540 px wide to view) and check it**: no overlapping text, product not cut off or floating oddly, logo and badge visible, no empty areas, all text readable. Fix the HTML and re-render until all 3 are clean.

## 4. Save
Add the day to the gallery and commit (product photos are git-ignored):
```bash
python3 gallery.py
git add -A . && git commit -m "Milan Power posters <date>" && git push origin HEAD
```
