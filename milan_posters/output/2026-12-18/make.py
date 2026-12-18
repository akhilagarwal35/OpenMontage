import sys; sys.path.insert(0,'/home/user/OpenMontage/milan_posters')
from pathlib import Path
from master_template2 import page
D=Path(__file__).resolve().parent
(D/'p1/poster.html').write_text(page(
 [('img1_clean.png','left:500px;top:585px;width:560px')],
 'मिलन पावर','मल्टी-कोर','कॉपर','केबल','0.50 – 25 वर्ग मिमी',
 'कंडक्टिविटी','101%','',
 [('cu','99.97% शुद्ध<br>कॉपर','ब्राइट एनील्ड, 100% इलेक्ट्रोलिटिक ग्रेड।'),('bolt','1100 वोल्ट<br>वर्किंग वोल्टेज','भारत का एडवांस इंसुलेटेड वायर।'),('shield','30% हाई<br>ऑक्सीजन इंडेक्स','इंसुलेशन का ऑक्सीजन इंडेक्स 30%।'),('tool','100%<br>बंचिंग','सफ़ेद और काले रंग में उपलब्ध।')],
 'उपलब्ध विकल्प',bar_items=[('circle','2 कोर<br>राउंड'),('circle','3 कोर<br>राउंड'),('circle','4 कोर<br>राउंड'),('box','90 मीटर<br>कॉइल')],code='CODE MCC00022'))
(D/'p2/poster.html').write_text(page(
 [('img2_cut.png','left:850px;top:575px;height:470px'),('img1_cut.png','left:500px;top:668px;width:410px')],
 'मिलन पावर','क्राउन','2 कोर','राउंड केबल','0.50 – 2.5 वर्ग मिमी',
 'शुद्ध','कॉपर','कंडक्टर',
 [('cu','शुद्ध कॉपर<br>कंडक्टर','अंदर शुद्ध कॉपर कंडक्टर।'),('layers','PVC<br>इंसुलेशन लेयर','हर कोर पर PVC इंसुलेशन।'),('shield','PVC<br>शीथ','बाहर PVC शीथ की परत।'),('circle','2 कोर<br>राउंड केबल','0.50 से 2.5 वर्ग मिमी तक।')],
 'उपलब्ध रंग',colours=[('सफ़ेद','#ffffff'),('काला','#111111')],code='CODE CR00032'))
