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
- **Aarohi** (brand ambassador) appears on **every** poster but **small** (max ~12% of the area): a round portrait 80–120 px with a short one-line quote and "— AAROHI, MILAN POWER". Use `../../../assets/aarohi.jpg` in a circle with `object-fit:cover;object-position:50% 22%`. `aarohi_cutout.png` only on light backgrounds (its hair edge shows a light outline on dark ones). Never let her cover or compete with the product. Vary the position and the quote each day. Quotes must be opinions ("My pick for…"), not new facts.
- **NO phone or mobile number anywhere.** Footer: `milancables.com` only.
- Must include the product name and 3–5 real specs.
- **Product = hero, highlighted:** big, using the `_cut.png` with a glow, spotlight, pedestal or soft floor shadow (`filter: drop-shadow(...)`). Check each `_cut.png` first: if the cut-out is bad (white product on white, lifestyle photo, half-transparent), use the `_hd.jpg` inside a white card instead.
- Fonts: Google Fonts `<link>`, at most 2 families, the ones the style names.
- Skip any photo that is already a poster or advertisement (has its own text or graphics). Prefer clean product shots as the hero, and use lifestyle shots only as small insets.
- **Only use facts that appear in that product's catalog details.** No invented specs, prices, certifications, discounts or "Made in India", unless the details say so. Fix obvious spelling mistakes from the catalog (e.g. "Vergin" → "Virgin").
- Each poster must look clearly different: follow its own style. Don't reuse yesterday's layouts; vary the composition (hero left/right/top, split, grid, diagonal).

## 3. Render and check
```bash
node render.mjs output/<date>
```
This writes `pN/poster.jpg` (2160×2700, sharp enough for print and WhatsApp). **Open each poster.jpg (resize to ~540 px wide to view) and check it**: no overlapping text, product not cut off or floating oddly, product clearly the hero, logo + official badge + small Aarohi visible, no phone number, no empty areas, all text readable. Fix the HTML and re-render until all 3 are clean.

## 4. Save
Add the day to the gallery and commit (product photos are git-ignored):
```bash
python3 gallery.py
git add -A . && git commit -m "Milan Power posters <date>" && git push origin HEAD
```
