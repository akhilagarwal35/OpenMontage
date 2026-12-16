import sys; sys.path.insert(0,'/home/user/OpenMontage/milan_posters')
from pathlib import Path
from master_template2 import page
D=Path(__file__).resolve().parent
COL=[('RED','#e02424'),('YELLOW','#facc15'),('BLUE','#2563eb'),('GREEN','#16a34a'),('WHITE','#ffffff'),('GREY','#9ca3af')]
(D/'p1/poster.html').write_text(page(
 [('img1_solid.png','left:545px;top:660px;width:490px')],
 'MILAN POWER','TRIPLE','LAYER','HOUSE WIRE','0.75 – 35 SQ MM',
 'CONFORMS TO','IS 694',': 1990',
 [('layers','TRIPLE LAYER<br>INSULATION','Better strength &amp; high insulation resistance.'),('cu','99.98% PURE<br>COPPER','Electrolytic grade, 60% extra annealing.'),('bolt','100% COPPER<br>CONDUCTIVITY','High flexibility due to uniform bunching.'),('shield','FR, ANTI RODENT<br>&amp; ANTI TERMITE','India\'s advance FR insulated wire.')],
 'AVAILABLE COLOURS',colours=COL,code='CODE 000001',qr=30))
(D/'p2/poster.html').write_text(page(
 [('img1_solid.png','left:545px;top:650px;width:500px')],
 'MILAN POWER','MARK','LINE','HOUSE WIRE','0.75 – 6 SQ MM',
 'PURE','99.98%','COPPER',
 [('layers','TRIPLE LAYER<br>INSULATION','Better strength &amp; high insulation resistance.'),('bolt','100% COPPER<br>CONDUCTIVITY','60% extra annealing, electrolytic grade.'),('tool','HIGH<br>FLEXIBILITY','Uniform bunching of strands.'),('shield','FR, ANTI RODENT<br>&amp; ANTI TERMITE','Conforms to IS 694:1990.')],
 'AVAILABLE COLOURS',colours=COL,code='CODE BUIT010486',qr=30))
