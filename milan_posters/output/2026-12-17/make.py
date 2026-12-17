import sys; sys.path.insert(0,'/home/user/OpenMontage/milan_posters')
from pathlib import Path
from master_template2 import page
D=Path(__file__).resolve().parent
COL=[('लाल','#e02424'),('पीला','#facc15'),('नीला','#2563eb'),('हरा','#16a34a'),('सफ़ेद','#ffffff'),('ग्रे','#9ca3af')]
(D/'p1/poster.html').write_text(page(
 [('img3_clean.png','left:515px;top:625px;width:545px')],
 'मिलन पावर','क्राउन','','हाउस वायर','0.75 – 6 वर्ग मिमी','','','',
 [('cu','99.98% शुद्ध<br>कॉपर','इलेक्ट्रोलिटिक ग्रेड, 60% एक्स्ट्रा एनीलिंग।'),('bolt','100% कॉपर<br>कंडक्टिविटी','हाई इंसुलेशन रेज़िस्टेंस।'),('tool','ज़्यादा<br>फ्लेक्सिबल','स्ट्रैंड्स की एक-समान बंचिंग।'),('shield','FR, चूहा और<br>दीमक रोधी','IS 694:1990 के अनुसार।')],
 'उपलब्ध रंग',colours=COL,code='CODE CRN010489',qr=True))
(D/'p2/poster.html').write_text(page(
 [('img1_cut.png','left:530px;top:595px;width:520px')],
 'मिलन पावर','मेगा','लाइन','हाउस वायर','0.75 – 4 वर्ग मिमी','','','',
 [('layers','ट्रिपल लेयर<br>इंसुलेशन','ज़्यादा मज़बूती, हाई इंसुलेशन रेज़िस्टेंस।'),('cu','99.98% शुद्ध<br>कॉपर','100% कॉपर कंडक्टिविटी, 60% एक्स्ट्रा एनीलिंग।'),('tool','ज़्यादा<br>फ्लेक्सिबल','स्ट्रैंड्स की एक-समान बंचिंग।'),('shield','FR, चूहा और<br>दीमक रोधी','IS 694:1990 के अनुसार।')],
 'उपलब्ध रंग',colours=COL,code='MEGA LINE',qr=True))
