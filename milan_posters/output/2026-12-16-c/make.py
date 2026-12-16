import sys; sys.path.insert(0,'/home/user/OpenMontage/milan_posters')
from pathlib import Path
from master_template2 import page
D=Path('/home/user/OpenMontage/milan_posters/output/2026-12-16-c')
(D/'p1/poster.html').write_text(page(
 [('img2_cut.png','left:520px;top:600px;width:470px'),('img1_cut.png','left:790px;top:740px;width:290px')],
 '10W RUBY','RIMLESS','PANEL','ADJUSTABLE','10 WATT',
 'UP TO','110','LUMENS / WATT',
 [('circle','RIMLESS<br>DESIGN','Latest rimless design.'),('sun','110 LUMENS<br>PER WATT','Bright light output.'),('swatch','6 COLOUR<br>OPTIONS','Red, pink, green, blue, white, warm white.'),('deep','ADJUSTABLE<br>PANEL','Fits fall ceiling, concealed &amp; deep box.')],
 'PERFECT FOR',bar_items=[('ceiling','FALL CEILING<br>PANEL'),('box','CONCEALED<br>BOX'),('deep','DEEP<br>BOX')],code='CODE AGP00045'))
(D/'p2/poster.html').write_text(page(
 [('img1_cut.png','left:510px;top:590px;width:570px')],
 '9W CONCEALED','ZOOM','LED','PC','9 WATT',
 'AVAILABLE IN','6','COLOURS',
 [('sun','110 LUMENS<br>PER WATT','Bright light output.'),('swatch','6 COLOURS<br>AVAILABLE','Cool white, warm white, red, blue, green &amp; pink.'),('shield','PC<br>BODY','Polycarbonate (PC) model.'),('ceiling','CONCEALED<br>LED LIGHT','9 watt concealed LED light.')],
 'AVAILABLE COLOURS',colours=[('COOL WHITE','#f4f8ff'),('WARM WHITE','#ffd98a'),('RED','#e02424'),('BLUE','#2563eb'),('GREEN','#16a34a'),('PINK','#ec4899')],code='CODE CLZ00013'))
