#!/usr/bin/env python3
"""Owner's fixed poster layout (reference_master.jpg) in Milan Power colours.

Every daily poster uses this layout: logo top-left, since-1987 badge top-right, big 2-line
headline (one word highlighted), tagline, product cut-out centred on a light floor with
diagonal panels, 5 feature icons with dividers, ENQUIRE NOW button, website.

Usage (from a script or python -c), e.g.:
  from master_template import page
  Path("output/<date>/p1/poster.html").write_text(page("img2_cut.png", "left:240px;top:470px;width:600px",
      "50W SLIM", "<em>FLOOD</em> LIGHT", "IP65 WATERPROOF. 105 LUMENS PER WATT.",
      [("drop","IP65","WATERPROOF"), ...5 items...], "CODE SFL00054"))
Icons available: see ICON keys. Only catalog facts. Tune heroCss after looking at the render.
"""
from pathlib import Path
ICON={
'plug':'<path d="M18 6v10M30 6v10"/><path d="M12 16h24v8a12 12 0 0 1-24 0z"/><path d="M24 36v7"/>',
'speaker':'<path d="M8 19h8l10-8v26l-10-8H8z"/><path d="M32 17a9 9 0 0 1 0 14M36 12a15 15 0 0 1 0 24"/>',
'chat':'<path d="M7 10h34v22H22l-9 8v-8H7z"/><path d="M15 21h18"/>',
'tool':'<path d="M30 8a9 9 0 0 0-9 12L8 33l7 7 13-13a9 9 0 0 0 12-9l-6 6-6-2-2-6z"/>',
'pin':'<rect x="14" y="8" width="20" height="16" rx="3"/><path d="M19 24v16M29 24v16"/>',
'drop':'<path d="M24 6c6 9 12 15 12 22a12 12 0 0 1-24 0c0-7 6-13 12-22z"/>',
'sun':'<circle cx="24" cy="24" r="8"/><path d="M24 6v6M24 36v6M6 24h6M36 24h6M11 11l4 4M33 33l4 4M37 11l-4 4M15 33l-4 4"/>',
'bolt':'<path d="M26 5L12 27h11l-3 16 16-23H25z"/>',
'shield':'<path d="M24 5l15 6v11c0 10-7 17-15 21C16 39 9 32 9 22V11z"/><path d="M18 24l5 5 8-10"/>',
'eye':'<path d="M5 24s7-12 19-12 19 12 19 12-7 12-19 12S5 24 5 24z"/><circle cx="24" cy="24" r="6"/>',
'cu':'<circle cx="24" cy="24" r="17"/><text x="24" y="30" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-family="Montserrat" font-weight="800">Cu</text>',
'layers':'<path d="M24 8l18 9-18 9-18-9z"/><path d="M6 25l18 9 18-9"/><path d="M6 32l18 9 18-9"/>',
'gauge':'<path d="M8 32a16 16 0 1 1 32 0"/><path d="M24 32l8-10"/><circle cx="24" cy="32" r="2.5"/>',
'box':'<path d="M8 15l16-8 16 8v18l-16 8-16-8z"/><path d="M8 15l16 8 16-8M24 23v18"/>',
'palette':'<circle cx="16" cy="18" r="4"/><circle cx="30" cy="16" r="4"/><circle cx="34" cy="29" r="4"/><circle cx="20" cy="31" r="4"/>',
}
def page(hero,heroCss,l1,l2,tag,icons,code):
    ic=''.join(f'<div class="ic"><div class="ci"><svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round">{ICON[i]}</svg></div><b>{a}</b><span>{b}</span></div>' for i,a,b in icons)
    return f'''<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@500;600;700;800;900&display=swap" rel="stylesheet">
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1350px;overflow:hidden}}
body{{font-family:Montserrat,sans-serif;position:relative;background:linear-gradient(180deg,#1a0529 0%,#3a0f57 26%,#7d4ea3 44%,#d9cbe8 60%,#f4f0f8 74%,#ffffff 100%)}}
.pan{{position:absolute;inset:0}}
.logo{{position:absolute;top:40px;left:50px;height:96px;filter:brightness(0) invert(1)}}
.badge{{position:absolute;top:34px;right:48px;width:140px}}
.h{{position:absolute;top:170px;left:0;right:0;text-align:center;color:#fff;font-weight:900;font-size:110px;line-height:1.02;letter-spacing:-1px}}
.h em{{font-style:normal;color:#b77cf0}}
.tag{{position:absolute;top:410px;left:0;right:0;text-align:center;color:#ece2f7;font-size:22px;font-weight:600;letter-spacing:4px}}
.floor{{position:absolute;left:140px;right:140px;top:1000px;height:70px;border-radius:50%;background:radial-gradient(ellipse,rgba(40,10,60,.45),rgba(40,10,60,0) 70%)}}
.hero{{position:absolute;{heroCss};filter:drop-shadow(0 30px 30px rgba(30,5,50,.45))}}
.icons{{position:absolute;top:1080px;left:40px;right:40px;display:flex}}
.ic{{flex:1;text-align:center;border-left:1.5px solid #cbbbdc;padding:0 6px}}
.ic:first-child{{border-left:0}}
.ci{{width:64px;height:64px;margin:0 auto 12px;border:2px solid #3a0f57;border-radius:50%;color:#6B2391;display:flex;align-items:center;justify-content:center}}
.ci svg{{width:36px;height:36px}}
.ic b{{display:block;font-size:17px;font-weight:800;color:#1d0630;line-height:1.2}}
.ic span{{display:block;font-size:15px;font-weight:600;color:#3d2a4f;line-height:1.25}}
.btn{{position:absolute;top:1235px;left:50%;transform:translateX(-50%);background:linear-gradient(90deg,#4a1470,#6B2391);color:#fff;font-weight:800;font-size:24px;letter-spacing:2px;padding:14px 64px;border-radius:10px}}
.web{{position:absolute;bottom:20px;left:0;right:0;text-align:center;font-size:17px;font-weight:600;letter-spacing:5px;color:#2a0b3d}}
.code{{position:absolute;bottom:20px;right:40px;font-size:12px;color:#8a7a9a;letter-spacing:1px}}
</style></head><body>
<svg class="pan" width="1080" height="1350"><polygon points="0,560 0,820 470,1000" fill="rgba(255,255,255,.35)"/><polygon points="1080,520 1080,800 600,1000" fill="rgba(255,255,255,.35)"/><polygon points="0,1000 1080,1000 1080,1350 0,1350" fill="rgba(255,255,255,.25)"/><line x1="0" y1="600" x2="470" y2="1000" stroke="rgba(255,255,255,.7)" stroke-width="2"/><line x1="1080" y1="560" x2="600" y2="1000" stroke="rgba(255,255,255,.7)" stroke-width="2"/></svg>
<img class="logo" src="../../../assets/logo_white.png">
<img class="badge" src="../../../assets/badge_1987.png">
<div class="h">{l1}<br>{l2}</div>
<div class="tag">{tag}</div>
<div class="floor"></div>
<img class="hero" src="{hero}">
<div class="icons">{ic}</div>
<div class="btn">ENQUIRE NOW</div>
<div class="web">WWW.MILANCABLES.COM</div>
<div class="code">{code}</div>
</body></html>'''
