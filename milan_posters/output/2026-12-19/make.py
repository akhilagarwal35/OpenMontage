import sys; sys.path.insert(0,'/home/user/OpenMontage/milan_posters')
from pathlib import Path
from master_template2 import page
D=Path(__file__).resolve().parent
(D/'p1/poster.html').write_text(page(
 [('img3_cut.png','left:870px;top:560px;height:480px'),('img1_cut.png','left:520px;top:660px;width:390px')],
 'मिलन पावर','क्राउन','3 कोर','राउंड केबल','0.50 – 2.5 वर्ग मिमी',
 'तीन परत की','मज़बूत','बनावट',
 [('cu','शुद्ध कॉपर<br>कंडक्टर','अंदर शुद्ध कॉपर कंडक्टर।'),('layers','PVC<br>इंसुलेशन लेयर','हर कोर पर PVC इंसुलेशन।'),('shield','PVC<br>शीथ','बाहर PVC शीथ की परत।'),('circle','3 कोर<br>राउंड केबल','0.50 से 2.5 वर्ग मिमी तक।')],
 'उपलब्ध रंग',colours=[('सफ़ेद','#ffffff'),('काला','#111111')],code='CODE CR00037'))
(D/'p2/poster.html').write_text(page(
 [('img1_fade.png','left:545px;top:615px;width:490px')],
 'मिलन पावर','बिन्नी','फ्लैट','सुपर ट्विन केबल','0.75 – 2.5 वर्ग मिमी',
 'पूरी','82 मी.','लंबाई',
 [('cu','शुद्ध कॉपर<br>कंडक्टर','अंदर शुद्ध कॉपर कंडक्टर।'),('layers','PVC<br>इंसुलेशन लेयर','हर कोर पर PVC इंसुलेशन।'),('shield','PVC<br>शीथ','बाहर PVC शीथ, सफ़ेद या काला।'),('box','82 मीटर<br>लंबाई','2 कोर सुपर फ्लैट ट्विन केबल।')],
 'उपलब्ध साइज़',bar_items=[('circle','0.75<br>वर्ग मिमी'),('circle','1.0<br>वर्ग मिमी'),('circle','1.5<br>वर्ग मिमी'),('circle','2.5<br>वर्ग मिमी')],code='CODE BC00042'))
