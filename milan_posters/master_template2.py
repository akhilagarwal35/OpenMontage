#!/usr/bin/env python3
"""Owner's fixed layout #2 (reference_master.jpg = Milan Power M.S. Modular Box Grey poster).

White page with purple swooshes on the right, logo top-left, since-1987 badge top-centre,
purple hexagon highlight top-right, big purple headline on the left with a pill word,
a black spec line, 4 feature rows with round purple icons, the product on a purple podium
at the right, and a bottom bar (PERFECT FOR icons or AVAILABLE COLOURS chips).
Only catalog facts. Tune hero CSS after looking at the render.
"""
from master_template import ICON

ICON2 = dict(ICON)
ICON2.update({
 'home': '<path d="M8 22L24 8l16 14"/><path d="M12 19v21h24V19"/><path d="M20 40V28h8v12"/>',
 'ceiling': '<path d="M6 12h36"/><path d="M14 12v6h20v-6"/><path d="M18 26l-3 6M24 26v7M30 26l3 6"/>',
 'circle': '<circle cx="24" cy="24" r="15"/><circle cx="24" cy="24" r="8"/>',
 'swatch': '<circle cx="17" cy="19" r="7"/><circle cx="31" cy="19" r="7"/><circle cx="24" cy="31" r="7"/>',
 'deep': '<rect x="10" y="10" width="28" height="28" rx="3"/><rect x="16" y="16" width="16" height="16" rx="2"/>',
})

def svg(k, size=40):
    return f'<svg viewBox="0 0 48 48" width="{size}" height="{size}" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round">{ICON2[k]}</svg>'

def page(heroes, small, big1, big2, pill, spec, hex_top, hex_big, hex_bot, features, bar_title, bar_items=None, colours=None, code="", qr=None):
    """heroes: list of (src, css). features: 4 x (icon, title_html, desc). bar_items: list of (icon, label_html).
    colours: list of (name, css colour) for an AVAILABLE COLOURS bar instead of bar_items."""
    imgs = "".join(f'<img class="hero" src="{s}" style="{c}">' for s, c in heroes)
    feats = "".join(f'<div class="f"><div class="fi">{svg(i,34)}</div><div><b>{t}</b><small>{d}</small></div></div>' for i, t, d in features)
    if colours:
        bar = "".join(f'<div class="bi"><span class="dot" style="background:{c}"></span><span>{n}</span></div>' for n, c in colours)
    else:
        bar = "".join(f'<div class="bi"><div class="bic">{svg(i,46)}</div><span>{l}</span></div>' for i, l in bar_items)
    qrb = ""
    hex_html = f'<span>{hex_top}</span><b>{hex_big}</b><span>{hex_bot}</span><div class="st">★ ★ ★</div>'
    if qr:
        qri = '<svg viewBox="0 0 48 48" width="58" height="58" fill="#2a0b4a"><rect x="4" y="4" width="16" height="16"/><rect x="28" y="4" width="16" height="16"/><rect x="4" y="28" width="16" height="16"/><rect x="8" y="8" width="8" height="8" fill="#fff"/><rect x="32" y="8" width="8" height="8" fill="#fff"/><rect x="8" y="32" width="8" height="8" fill="#fff"/><rect x="28" y="28" width="6" height="6"/><rect x="38" y="28" width="6" height="6"/><rect x="33" y="33" width="6" height="6"/><rect x="28" y="38" width="6" height="6"/><rect x="38" y="38" width="6" height="6"/></svg>'
        hex_html = f'<div class="qh">{qri}<div class="q1">QR कोड स्कैन करें</div><div class="q2">और पाएँ</div><div class="q3">₹30/-  ₹50/-</div><div class="q4">या ₹100/-</div></div>'
    return f'''<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Oswald:wght@500;600;700&family=Teko:wght@500;600;700&family=Montserrat:wght@500;600;700;800&family=Mukta:wght@500;600;700;800&display=swap" rel="stylesheet">
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1350px;overflow:hidden}}
body{{font-family:Montserrat,Mukta,sans-serif;position:relative;background:linear-gradient(160deg,#ffffff 0%,#f3f2f5 60%,#ebe8ef 100%)}}
.sw{{position:absolute;border-radius:50%}}
.dots{{position:absolute;right:0;top:520px;width:420px;height:420px;background-image:radial-gradient(circle,rgba(255,255,255,.35) 2px,transparent 2.5px);background-size:14px 14px;-webkit-mask:radial-gradient(circle at 100% 50%,#000,transparent 70%);mask:radial-gradient(circle at 100% 50%,#000,transparent 70%)}}
.logo{{position:absolute;top:44px;left:50px;width:330px}}
.badge{{position:absolute;top:34px;left:440px;width:180px}}
.hex{{position:absolute;top:0;right:40px;width:270px;height:400px;background:#4a1688;clip-path:polygon(0 0,100% 0,100% 72%,50% 100%,0 72%)}}
.hex .in{{position:absolute;left:24px;right:24px;top:70px;height:290px;background:#fff;clip-path:polygon(50% 0,100% 20%,100% 70%,50% 100%,0 70%,0 20%);text-align:center;padding-top:62px;color:#2a0b4a}}
.hex .in b{{display:block;font-family:Oswald,Teko;font-weight:700;font-size:62px;line-height:1;color:#4a1688}}
.hex .in span{{display:block;font-family:Oswald,Teko;font-weight:600;font-size:22px;letter-spacing:1px;line-height:1.2}}
.hex .st{{color:#4a1688;font-size:20px;letter-spacing:6px;margin-top:8px}}
.small{{position:absolute;top:250px;left:56px;font-family:Oswald,Teko;font-weight:600;font-size:64px;color:#1c1530;line-height:1}}
.big{{position:absolute;top:318px;left:50px;font-family:Oswald,Teko;font-weight:700;font-size:150px;line-height:.95;color:#4a1688;letter-spacing:-1px}}
.pill{{display:inline-block;vertical-align:middle;margin-left:14px;font-size:70px;line-height:1;padding:12px 26px;color:#fff;background:linear-gradient(90deg,#4a1688,#7b3fd0 70%,rgba(123,63,208,0));letter-spacing:1px}}
.rule{{position:absolute;top:610px;left:56px;width:470px;height:2px;background:#5a2a9a;opacity:.6}}
.spec{{position:absolute;top:626px;left:56px;font-family:Montserrat;font-weight:800;font-size:56px;color:#111}}
.feats{{position:absolute;top:705px;left:50px;width:440px}}
.f{{display:flex;align-items:center;gap:18px;padding:8px 0;border-bottom:1.5px solid #e1dbe9}}
.f:last-child{{border-bottom:0}}
.fi{{flex:none;width:66px;height:66px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#7b3fd0,#3d1172);color:#fff;display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 5px #fff,0 0 0 7px #d6c6ee}}
.f b{{display:block;font-size:20px;font-weight:700;color:#1c1530;line-height:1.15;letter-spacing:.5px}}
.f small{{display:block;font-size:15px;font-weight:500;color:#555;margin-top:4px;line-height:1.3}}
.pod{{position:absolute;left:470px;top:1000px;width:580px;height:110px;border-radius:50%;background:radial-gradient(ellipse at 50% 30%,#8a52d8,#4a1688 70%);box-shadow:0 22px 0 -4px #e9e1f5,0 30px 40px rgba(60,20,110,.35)}}
.hero{{position:absolute;filter:drop-shadow(0 26px 26px rgba(40,10,80,.4))}}
.bt{{position:absolute;top:1078px;left:50%;transform:translateX(-50%);background:#4a1688;color:#fff;font-weight:700;font-size:22px;letter-spacing:1px;padding:9px 34px;border-radius:6px 6px 0 0;z-index:3}}
.bl{{position:absolute;top:1098px;left:160px;right:160px;height:1.5px;background:#bfb0d6}}
.bar{{position:absolute;top:1120px;left:170px;right:170px;height:150px;background:#fff;border-radius:16px;box-shadow:0 10px 30px rgba(60,20,110,.12);display:flex;align-items:center;justify-content:space-around;padding:0 20px}}
.bi{{flex:1;text-align:center;font-size:15px;font-weight:700;color:#1c1530;line-height:1.25;border-left:1.5px solid #e1dbe9;display:flex;flex-direction:column;align-items:center;gap:8px}}
.bi:first-child{{border-left:0}}
.bic{{color:#4a1688}}
.dot{{width:40px;height:40px;border-radius:50%;box-shadow:0 0 0 3px #fff,0 0 0 4.5px #cfc3e2}}
.qh{{margin-top:-34px;display:flex;flex-direction:column;align-items:center;font-family:Mukta,sans-serif;color:#2a0b4a}}
.q1{{font-size:23px;font-weight:800;line-height:1.1;margin-top:4px}}
.q2{{font-size:19px;font-weight:700;line-height:1.1;color:#4a1688}}
.q3{{font-family:Oswald;font-size:38px;font-weight:700;line-height:1.05;color:#4a1688;white-space:pre}}
.q4{{font-family:Mukta,sans-serif;font-size:30px;font-weight:800;line-height:1;color:#c8102e}}
.qr{{position:absolute;right:34px;top:415px;width:200px;height:200px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff07a,#ffd400 55%,#f2b600);box-shadow:0 0 0 6px #fff,0 0 0 9px #4a1688,0 18px 30px rgba(60,20,110,.35);text-align:center;font-family:Hind,Montserrat,sans-serif;color:#2a0b4a;display:flex;flex-direction:column;align-items:center;justify-content:center;transform:rotate(-8deg);z-index:4}}
.qt{{font-size:15px;font-weight:700;background:#4a1688;color:#fff;padding:2px 10px;border-radius:10px;margin-bottom:4px}}
.qs{{font-size:16px;font-weight:700;line-height:1.1}}
.qa{{font-family:Oswald,Teko;font-size:46px;font-weight:700;line-height:1;color:#4a1688}}
.web{{position:absolute;bottom:26px;left:0;right:0;text-align:center;font-size:18px;font-weight:700;letter-spacing:4px;color:#4a1688}}
.code{{position:absolute;bottom:28px;right:40px;font-size:12px;color:#9a8fb0;letter-spacing:1px}}
</style></head><body>
<div class="sw" style="right:-520px;top:300px;width:1100px;height:1100px;background:radial-gradient(circle at 30% 40%,#8a52d8,#4a1688 60%,#2e0b5e)"></div>
<div class="sw" style="right:-420px;top:380px;width:900px;height:900px;border:26px solid rgba(255,255,255,.18)"></div>
<div class="sw" style="right:-640px;top:180px;width:1300px;height:1300px;border:3px solid rgba(123,63,208,.25)"></div>
<div class="dots"></div>
<img class="logo" src="../../../assets/logo_purple.png">
<img class="badge" src="../../../assets/badge_1987.png">
<div class="hex"><div class="in">{hex_html}</div></div>
<div class="small">{small}</div>
<div class="big">{big1}<br>{big2}<span class="pill">{pill}</span></div>
<div class="rule"></div>
<div class="spec">{spec}</div>
<div class="feats">{feats}</div>
<div class="pod"></div>
{imgs}
{qrb}
<div class="bt">{bar_title}</div><div class="bl"></div>
<div class="bar">{bar}</div>
<div class="web">WWW.MILANCABLES.COM</div>
<div class="code">{code}</div>
</body></html>'''
