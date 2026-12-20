import sys; sys.path.insert(0,'/home/user/OpenMontage/milan_posters')
from pathlib import Path
from master_template2 import page
D=Path(__file__).resolve().parent
(D/'p1/poster.html').write_text(page(
 [('img2_fade.png','left:445px;top:650px;width:640px')],
 'मिलन पावर','मेगा लाइन','2 कोर','राउंड केबल','0.50 – 2.5 वर्ग मिमी',
 'शुद्ध','कॉपर','कंडक्टर',
 [('cu','शुद्ध कॉपर<br>कंडक्टर','अंदर शुद्ध कॉपर कंडक्टर।'),('layers','PVC<br>इंसुलेशन लेयर','हर कोर पर PVC इंसुलेशन।'),('shield','PVC<br>शीथ','बाहर PVC शीथ की परत।'),('circle','2 कोर<br>राउंड केबल','0.50 से 2.5 वर्ग मिमी तक।')],
 'उपलब्ध रंग',colours=[('सफ़ेद','#ffffff'),('काला','#111111')],code=''))
(D/'p2/poster.html').write_text(page(
 [('img2_fade.png','left:745px;top:575px;height:480px'),('img1_fade.png','left:470px;top:735px;width:430px')],
 'मिलन पावर','एल्युमिनियम','ट्विन','फ्लैट केबल','1.5 – 16 वर्ग मिमी',
 'शुद्ध बार','99.97%','एल्युमिनियम',
 [('gauge','99.97% शुद्ध<br>एल्युमिनियम','ब्राइट एनील्ड बार एल्युमिनियम कंडक्टर।'),('layers','PVC<br>इंसुलेशन लेयर','हर कोर पर PVC इंसुलेशन।'),('shield','PVC<br>शीथ','बाहर काले रंग की PVC शीथ।'),('box','2 कोर<br>ट्विन फ्लैट','1.5 से 16 वर्ग मिमी तक।')],
 'उपलब्ध साइज़ (वर्ग मिमी)',bar_items=[('circle','1.5<br>2.5'),('circle','4.0<br>6.0'),('circle','10.0'),('circle','12.0<br>16.0')],code='CODE MAF0046'))
