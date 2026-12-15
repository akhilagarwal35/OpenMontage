# Milan Power: automatic daily poster system

Every day this system:
1. Reads the Milan Power digital catalog (https://milanweb.softwaredukaan.in/, 262 products).
2. Uses the owner's fixed layout `reference_master.jpg` for every poster (`references.py`, `master_template.py`), and **2 random products** from different categories. No product repeats until the whole catalog has been used.
3. Writes **3 separate poster prompts**, each in a different style from a library of 12 (Corporate White, Royal Purple, Dark Tech, Swiss Grid, Blueprint, Diagonal Energy, Copper Luxe, Editorial, Split Panel, Glass Gradient, Infographic, Monochrome).
4. Product photos are AI-upscaled (Real-ESRGAN) and cut out (`enhance.py`).
5. Claude designs and renders **2 promotional posters**: logo, the official since-1987 badge, Aarohi (brand ambassador) as a model where the reference suits one, strongly highlighted product photos, real catalog specs and the website (no phone number).
6. Saves them to `output/<date>/` and updates **[GALLERY.md](GALLERY.md)**.

| File | Purpose |
|---|---|
| `catalog.py` | Scrapes the catalog → `data/catalog.json` (auto-refreshes weekly) |
| `daily.py` | Picks products and styles, writes prompts, downloads photos |
| `styles.json` | The 12 poster styles (add more any time) |
| `references.py` | Picks 3 random reference posters from `reference_library/` (owner's 15) |
| `enhance.py` | AI upscale (2x) + background removal of product photos |
| `render.mjs` | Turns `poster.html` into a 2160×2700 `poster.jpg` |
| `gallery.py` | Rebuilds `GALLERY.md` |
| `DAILY_RUN.md` | Step-by-step instructions the daily Claude session follows |
| `data/history.json` | Which products and styles were used on which day |

Run manually: `python3 daily.py`, design the 3 `poster.html` files, `node render.mjs output/<date>`, `python3 gallery.py`.
