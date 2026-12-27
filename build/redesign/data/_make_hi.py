"""인도 힌디어(/hi/) 나라 데이터 만들기 (2026-12-27) — 인도 영어 파일(in.json)은 키 목록 틀로만 읽고 화면 글자는 모두 힌디어로 새로 씀.
고칠 때 이 파일을 고쳐 다시 돌리면 됨:  python3 build/redesign/data/_make_hi.py
(/in/ 인도 영어 폴더는 건드리지 않음. 분야 주소는 /in/ 과 같은 낱말)"""
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
TPL = json.load(open(os.path.join(HERE, 'in.json'), encoding='utf-8'))
D = {
    '_note': '_make_hi.py से बनी फ़ाइल — इसे नहीं, स्क्रिप्ट को बदलें',
    'cc': 'hi', 'lang': 'hi', 'country': 'भारत', 'flag': '🇮🇳', 'site_name': 'Hong Life कैलकुलेटर',
    'font_css': 'https://fonts.googleapis.com/css2?family=Noto+Sans+Devanagari:wght@400;500;600;700&display=swap',
    'year': 2026, 'next_year': 2027, 'num_locale': 'hi-IN', 'thousands_sep': ',',
    'cat_dir': 'category', 'exam_dir': 'exams', 'notices_slug': 'updates.html', 'faq_slug': 'faq.html',
    'step_label_fix': True, 'label_inline_fix': True,
    'bar': ['gw', 'tax', 'benefits', 'estate', 'save', 'money', 'biz', 'car', 'tools', 'exam'],
    'g12': ['stock', 'health', 'baby', 'math', 'sci', 'tech', 'conv', 'games', 'ai'],
    'en_hubs': {'ai': '/en/ai/'},
    'share': ['whatsapp', 'facebook', 'telegram', 'x', 'instagram', 'fav', 'copy'],
    'visitors_api': None, 'news': [],
    'medical_cats': ['health', 'baby'],
    'medical_note': 'यह सिर्फ़ जानकारी के लिए है, डॉक्टरी सलाह नहीं। सेहत से जुड़ा फ़ैसला डॉक्टर से पूछकर लें।',
    'legal_cats': ['gw', 'tax', 'benefits', 'estate', 'save', 'money', 'biz', 'stock'],
    'legal_note': 'ये आँकड़े अनुमान हैं — टैक्स, क़ानून या निवेश की सलाह नहीं। नियम और दरें बदलती रहती हैं, इसलिए आधिकारिक वेबसाइट, अपने बैंक या CA से पक्का कर लें।',
    'example_prefixes': [],
}

# ------------------------------------------------------------------ 분야 넣기 (적힌 차례 = 분야 목록 차례)
OPEN = ['gratuity-calculator', 'presumptive-tax-calculator', 'pregnancy-due-date-calculator', 'nit-75-percent-eligibility-calculator',
        'benefits/', 'scientific-calculator', 'currency-converter', 'personality-test']  # 검색에 열린 계산기 8개 (첫 화면 앞자리)
OV = {
    'gw': ['gratuity-calculator', 'salary-in-hand-calculator', 'salary-hike-calculator', 'hra-exemption-calculator', 'leave-encashment-calculator',
           'hours-calculator', 'money/annual-income-calculator', 'money/salary-per-second-calculator', 'home/hours-to-decimal-calculator'],
    'tax': ['income-tax-calculator', 'gst-calculator', 'section-80c-calculator', 'advance-tax-calculator', 'capital-gains-tax-calculator', 'tds-on-property-calculator'],
    'benefits': ['benefits/'],
    'estate': ['home-loan-eligibility-calculator', 'home-loan-prepayment-calculator', 'rent-vs-buy-calculator', 'convert/land-area-converter',
               'money/down-payment-calculator', 'money/price-per-square-foot-calculator', 'home/square-footage-calculator', 'home/tile-calculator',
               'money/prorated-rent-calculator', 'money/rent-split-calculator'],
    'save': ['ppf-calculator', 'fd-calculator', 'rd-calculator', 'sukanya-samriddhi-calculator', 'post-office-mis-calculator', 'post-office-time-deposit-calculator',
             'nsc-calculator', 'kvp-calculator', 'scss-calculator', 'compound-interest-calculator', 'retirement-corpus-calculator', 'retirement-savings-calculator',
             'savings-goal-calculator', 'emergency-fund-calculator', 'net-worth-calculator', 'money/daily-compound-interest-calculator', 'money/rule-of-72-calculator',
             'money/millionaire-calculator', 'money/savings-rate-calculator', 'money/retirement-fund-needed-calculator', 'money/apr-to-apy-converter'],
    'money': ['emi-calculator', 'personal-loan-calculator', 'gold-loan-calculator', 'education-loan-calculator', 'loan-calculator', 'credit-card-interest-calculator',
              'inflation-calculator', '50-30-20-budget-calculator', 'money/budget-calculator', 'money/simple-interest-loan-calculator', 'money/credit-utilization-calculator',
              'money/debt-consolidation-calculator', 'money/wedding-budget-calculator'],
    'biz': ['presumptive-tax-calculator', 'goods-carriage-presumptive-income-calculator'],
    'car': ['car-on-road-price-calculator', 'car-loan-calculator', 'fuel-cost-calculator', 'home/fuel-consumption-calculator', 'home/mpg-calculator', 'convert/mpg-to-l-100km-converter'],
    'tools': ['currency-converter', 'age-calculator', 'gold-jewellery-price-calculator', 'electricity-cost-calculator', 'discount-calculator', 'date-calculator',
              'days-between-dates-calculator', 'split-bill-calculator', 'travel-budget-calculator', 'word-counter', 'stopwatch', 'calculator', 'christmas-countdown'],
    'exam': ['nit-75-percent-eligibility-calculator', 'jee-main-marks-calculator', 'nta-percentile-calculator', 'board-percentage-jee-rank-calculator',
             'home/test-grade-calculator', 'home/grade-calculator', 'home/final-grade-calculator'],
    'stock': ['sip-calculator', 'step-up-sip-calculator', 'lumpsum-calculator', 'swp-calculator', 'cagr-calculator', 'money/roi-calculator', 'money/rate-of-return-calculator',
              'money/dividend-yield-payout-calculator', 'money/what-if-i-had-invested-calculator'],
    'health': ['bmi-calculator', 'life-expectancy-calculator'],
    'baby': ['pregnancy-due-date-calculator', 'ovulation-calculator', 'maternity-benefit-calculator', 'health/period-calculator', 'health/conception-calculator',
             'health/pregnancy-test-calculator', 'health/implantation-calculator', 'health/luteal-phase-calculator', 'health/pregnancy-weight-gain-calculator',
             'health/birth-control-calculator', 'health/blood-type-calculator', 'health/child-adult-height-predictor', 'health/baby-percentile-calculator',
             'health/babys-milk-intake-calculator', 'health/adjusted-age-calculator'],
    'math': ['scientific-calculator', 'percentage-calculator', 'percentage-change-calculator', 'fraction-calculator', 'root-exponent-calculator'],
    'games': ['personality-test', 'iq-test', 'mbti-compatibility', 'korean-name-generator', 'korean-saju-calculator', 'kpop-mbti-zodiac-compatibility',
              '2027-korean-horoscope', 'math/coin-flipper', 'math/dice-roller-calculator'],
}
U = lambda f: '/hi/%s' % f if f.endswith('/') else '/hi/%s.html' % f  # noqa
D['rules'] = [['/hi/health/', 'health'], ['/hi/math/', 'math'], ['/hi/science/', 'sci'], ['/hi/tech/', 'tech'], ['/hi/convert/', 'conv'],
              ['/hi/money/', 'money'], ['/hi/home/', 'tools'], ['/hi/exams/', 'exam']]
D['overrides'] = {U(f): cid for cid, fs in OV.items() for f in fs}

# 첫 화면 원본에만 넣는 차례표(<section class="hlu-p">): 엔진이 읽는 순서로만 쓰이고 화면에는 안 나옴. 글자를 비워 두면 이름은 각 쪽 제목에서 가져옴
WHERE = {f: cid for cid, fs in OV.items() for f in fs}
ORDER = ''.join('<section class="hlu-p" id="hlu-p-%s"><a href="%s"></a></section>' % (WHERE[f], U(f)) for f in OPEN)
ORDER += ''.join('<section class="hlu-p" id="hlu-p-%s">%s</section>' % (cid, ''.join('<a href="%s"></a>' % U(f) for f in fs)) for cid, fs in OV.items())

# 나라별 목록 — 옛 첫 화면 머리글의 언어 줄 대신 (엔진이 #countries 칸을 첫 화면 아래에 그대로 옮김)
CTY = [
    ('एशिया और प्रशांत', [('🇮🇳', 'भारत (English)', 'in'), ('🇯🇵', 'जापान', 'jp'), ('🇨🇳', 'चीन', 'zh'), ('🇹🇼', 'ताइवान', 'tw'), ('🇰🇷', 'दक्षिण कोरिया', 'ko'), ('🇮🇩', 'इंडोनेशिया', 'id'),
                       ('🇵🇭', 'फ़िलीपींस', 'ph'), ('🇻🇳', 'वियतनाम', 'vn'), ('🇲🇾', 'मलेशिया', 'my'), ('🇸🇬', 'सिंगापुर', 'sg'), ('🇦🇺', 'ऑस्ट्रेलिया', 'au'), ('🇳🇿', 'न्यूज़ीलैंड', 'nz')]),
    ('अमेरिका', [('🇺🇸', 'अमेरिका (USA)', ''), ('🇨🇦', 'कनाडा', 'ca'), ('🇲🇽', 'मेक्सिको', 'mx'), ('🇧🇷', 'ब्राज़ील', 'br'), ('🇦🇷', 'अर्जेंटीना', 'arg'), ('🇨🇴', 'कोलंबिया', 'co'),
                 ('🇨🇱', 'चिली', 'cl'), ('🇵🇪', 'पेरू', 'pe')]),
    ('यूरोप', [('🇬🇧', 'ब्रिटेन', 'uk'), ('🇮🇪', 'आयरलैंड', 'ie'), ('🇩🇪', 'जर्मनी', 'de'), ('🇦🇹', 'ऑस्ट्रिया', 'at'), ('🇨🇭', 'स्विट्ज़रलैंड', 'ch'), ('🇫🇷', 'फ़्रांस', 'fr'), ('🇧🇪', 'बेल्जियम', 'be'),
               ('🇪🇸', 'स्पेन', 'es'), ('🇵🇹', 'पुर्तगाल', 'pt'), ('🇮🇹', 'इटली', 'it'), ('🇳🇱', 'नीदरलैंड', 'nl'), ('🇵🇱', 'पोलैंड', 'pl'), ('🇸🇪', 'स्वीडन', 'se'), ('🇳🇴', 'नॉर्वे', 'no'),
               ('🇩🇰', 'डेनमार्क', 'dk'), ('🇷🇺', 'रूस', 'ru'), ('🇹🇷', 'तुर्किये', 'tr')]),
    ('मध्य पूर्व और अफ़्रीका', [('🇦🇪', 'यूएई (UAE)', 'ae'), ('🇸🇦', 'सऊदी अरब', 'ar'), ('🇪🇬', 'मिस्र', 'eg'), ('🇳🇬', 'नाइजीरिया', 'ng'), ('🇿🇦', 'दक्षिण अफ़्रीका', 'za')]),
    ('सभी देशों के लिए', [('🌐', 'अंग्रेज़ी में सभी कैलकुलेटर', 'en')]),
]
COUNTRIES = '<section class="card" id="countries"><h2>दूसरे देशों के कैलकुलेटर</h2><div class="hf-wrap">%s</div></section>' % ''.join(
    '<details class="hf-fam hf-cty"><summary><b class="hf-n">%s</b><span>%d</span></summary><ul>%s</ul></details>' % (
        n, len(l), ''.join('<li><a href="/%s">%s %s</a></li>' % (c + '/' if c else '', f, t) for f, t, c in l)) for n, l in CTY)

D['src_sub'] = {
    '/hi/': [['<main class="wrap hlu"', ORDER + '<main class="wrap hlu"'], ['</main>', COUNTRIES + '</main>']],
    # 머리글 모양이 달라 엔진이 못 꾸미던 쪽
    '/hi/christmas-countdown.html': [['<div class="brandbar" style="position:relative;z-index:1">', '<div class="brandbar">']],
}
# 제목의 그라데이션 글자는 줄 상자까지만 칠해져 데바나가리 아래 획(ु ू)이 잘림 → 칠하는 칸만 아래로 조금 넓힘 (줄 간격은 그대로)
H1CSS = ['</head>', '<style>html:not(#rd0) body.rd h1 b,html:not(#rd0) body.rd h1 em{padding-bottom:.25em}</style></head>']
SITE_HI = os.path.join(HERE, '_hi_pages.txt')
for u_ in ['/hi/'] + open(SITE_HI, encoding='utf-8').read().split():
    D['src_sub'].setdefault(u_, []).append(H1CSS)
D['footer_sub'] = [['<a href="./">सभी कैलकुलेटर</a>', '<a href="/hi/">सभी कैलकुलेटर</a> · <a href="/in/" hreflang="en-IN">भारत के कैलकुलेटर (English)</a>']]

# ------------------------------------------------------------------ 공식 기관 바로가기 (/in/ 과 같은 첫 화면 주소)
ITD = ['आयकर विभाग', 'https://www.incometaxindia.gov.in/']
EFIL = ['आयकर ई-फ़ाइलिंग', 'https://www.incometax.gov.in/']
GST = ['GST पोर्टल', 'https://www.gst.gov.in/']
EPFO = ['EPFO', 'https://www.epfindia.gov.in/']
LAB = ['श्रम एवं रोज़गार मंत्रालय', 'https://labour.gov.in/']
POST = ['इंडिया पोस्ट', 'https://www.indiapost.gov.in/']
NSI = ['राष्ट्रीय बचत संस्थान', 'https://www.nsiindia.gov.in/']
RBI = ['भारतीय रिज़र्व बैंक (RBI)', 'https://www.rbi.org.in/']
CMS = ['RBI — शिकायत दर्ज करें', 'https://cms.rbi.org.in/']
PFRDA = ['PFRDA (NPS, अटल पेंशन)', 'https://www.pfrda.org.in/']
MYS = ['myScheme — योजना खोजें', 'https://www.myscheme.gov.in/']
PARI = ['परिवहन सेवा', 'https://parivahan.gov.in/']
AMFI = ['AMFI', 'https://www.amfiindia.com/']
SEBI = ['SEBI', 'https://www.sebi.gov.in/']
NTA = ['NTA', 'https://nta.ac.in/']
CBSE = ['CBSE', 'https://www.cbse.gov.in/']
D['folds_default'] = [['आधिकारिक वेबसाइट', [ITD, EPFO]], ['बचत और बैंक', [RBI, POST]], ['सरकारी योजनाएँ', [MYS, PFRDA]]]

ic = {c['id']: c['icon'] for c in TPL['categories']}
sl = {c['id']: c['slug'] for c in TPL['categories']}


def cat(cid, name, scope, desc, about, ex, subcats=(), folds=None, slug=None):
    c = {'id': cid, 'slug': slug or sl[cid], 'name': name, 'icon': ic[cid], 'scope': scope, 'desc': desc, 'about': about, 'ex': ex,
         'subcats': [list(x) for x in subcats], 'examples': []}
    if cid == 'exam':
        c['exam'] = True
    if folds:
        c['folds'] = folds
    return c


D['categories'] = [
    cat('gw', 'सैलरी और नौकरी', 'local', 'CTC से इन-हैंड सैलरी, ग्रेच्युटी, HRA छूट, सैलरी हाइक और लीव इनकैशमेंट — अपने आँकड़े डालकर देखें।',
        'CTC में से हर महीने हाथ में कितना आएगा, सैलरी बढ़ने पर असल में कितना फ़र्क़ पड़ेगा, नौकरी छोड़ने पर ग्रेच्युटी और बची छुट्टियों का कितना पैसा बनेगा और HRA पर कितनी छूट मिलेगी — यहाँ सब एक जगह है।',
        'ग्रेच्युटी, HRA', [['इन-हैंड सैलरी', 'in-hand|annual-income|per-second'], ['सैलरी हाइक', 'hike'], ['ग्रेच्युटी और छुट्टी', 'gratuity|leave'], ['HRA', 'hra'], ['काम के घंटे', 'hours']],
        [['वेतन के नियम', [LAB, EPFO]], ['सैलरी पर टैक्स', [ITD, EFIL]], ['सरकारी योजनाएँ', [MYS]]]),
    cat('tax', 'इनकम टैक्स और GST', 'local', 'नई और पुरानी टैक्स व्यवस्था में इनकम टैक्स, धारा 80C, एडवांस टैक्स, कैपिटल गेन, प्रॉपर्टी पर TDS और GST।',
        'नई और पुरानी व्यवस्था में कितना टैक्स बनेगा, 80C से कितना बचेगा, एडवांस टैक्स की किस्त कब और कितनी, शेयर-म्यूचुअल फ़ंड बेचने पर कैपिटल गेन टैक्स, और किसी क़ीमत में GST जोड़ना या निकालना।',
        'इनकम टैक्स, GST, 80C', [['इनकम टैक्स', 'income-tax|advance|80c'], ['कैपिटल गेन', 'capital-gains'], ['TDS', 'tds'], ['GST', 'gst']],
        [['इनकम टैक्स', [ITD, EFIL]], ['GST', [GST]], ['बैंक', [RBI]]]),
    cat('benefits', 'सरकारी योजनाएँ', 'local', 'केंद्र सरकार की प्रमुख योजनाएँ — क्या मिलता है, कौन पात्र है और कहाँ आवेदन करें।',
        'परिवार, किसान, बेटी, बुज़ुर्ग और कामगारों के लिए केंद्र सरकार की प्रमुख योजनाओं की सूची। आवेदन हमेशा आधिकारिक पोर्टल पर ही करें।',
        'पीएम-किसान', [], [['योजना खोजें', [MYS]], ['पेंशन', [PFRDA]], ['बचत योजनाएँ', [POST]]]),
    cat('estate', 'होम लोन और प्रॉपर्टी', 'local', 'सैलरी पर कितना होम लोन मिलेगा, प्रीपेमेंट से कितना ब्याज बचेगा, किराया या ख़रीद, और ज़मीन का क्षेत्रफल।',
        'घर ख़रीदने से पहले के हिसाब: कितना होम लोन मिल सकता है, डाउन पेमेंट कितना चाहिए, बीच में पैसे चुकाने से कितना ब्याज बचता है, किराए पर रहना सस्ता है या घर लेना, और कमरे या ज़मीन का क्षेत्रफल।',
        'होम लोन, ज़मीन', [['होम लोन', 'home-loan|down-payment'], ['किराया', 'rent'], ['ज़मीन और क्षेत्रफल', 'land|square'], ['टाइल', 'tile']],
        [['होम लोन', [RBI]], ['प्रॉपर्टी पर टैक्स', [ITD]], ['योजनाएँ', [MYS]]]),
    cat('save', 'बचत और रिटायरमेंट', 'local', 'PPF, FD, RD, सुकन्या समृद्धि, पोस्ट ऑफ़िस की योजनाएँ, चक्रवृद्धि ब्याज और रिटायरमेंट फ़ंड।',
        'PPF, FD, RD, NSC, किसान विकास पत्र, वरिष्ठ नागरिक बचत योजना, पोस्ट ऑफ़िस मासिक आय योजना और सुकन्या समृद्धि में मैच्योरिटी पर कितना मिलेगा — साथ में रिटायरमेंट फ़ंड, बचत लक्ष्य और इमरजेंसी फ़ंड का हिसाब।',
        'PPF, FD, RD', [['PPF और पोस्ट ऑफ़िस', 'ppf|post-office|nsc|kvp|scss'], ['FD और RD', '/fd-|/rd-'], ['सुकन्या', 'sukanya'], ['ब्याज', 'interest|rule-of|apr'],
                                  ['रिटायरमेंट', 'retire'], ['लक्ष्य', 'goal|emergency|net-worth|millionaire|savings-rate']],
        [['छोटी बचत योजनाएँ', [POST, NSI]], ['PF और पेंशन', [EPFO, PFRDA]], ['बैंक जमा', [RBI]]]),
    cat('money', 'लोन, EMI और बजट', 'local', 'किसी भी लोन की EMI, पर्सनल, गोल्ड और एजुकेशन लोन, क्रेडिट कार्ड का ब्याज, महँगाई और महीने का बजट।',
        'लोन की मासिक किस्त और कुल ब्याज, गोल्ड लोन में कितना पैसा मिलेगा, क्रेडिट कार्ड का बिल पूरा न भरने पर कितना ब्याज लगेगा, महँगाई से पैसे की क़ीमत कितनी घटेगी, और सैलरी को ख़र्च-बचत में कैसे बाँटें।',
        'EMI, गोल्ड लोन', [['EMI और लोन', 'emi|loan'], ['क्रेडिट कार्ड', 'credit'], ['बजट और महँगाई', 'budget|inflation'], ['क़र्ज़', 'debt']],
        [['लोन और कार्ड', [RBI]], ['शिकायत', [CMS]], ['योजनाएँ', [MYS]]]),
    cat('biz', 'बिज़नेस और प्रोफ़ेशनल', 'local', 'छोटे कारोबार, प्रोफ़ेशनल और माल वाहन मालिकों के लिए प्रिज़म्प्टिव (अनुमानित) आय और टैक्स।',
        'दुकानदार, फ़्रीलांसर, डॉक्टर-वकील जैसे प्रोफ़ेशनल और ट्रक या माल वाहन चलाने वालों के लिए: प्रिज़म्प्टिव टैक्स योजना में आय कितनी मानी जाएगी।',
        'प्रिज़म्प्टिव टैक्स', [], [['टैक्स', [ITD, GST]], ['ई-फ़ाइलिंग', [EFIL]], ['बैंक', [RBI]]]),
    cat('car', 'कार और पेट्रोल', 'local', 'कार की ऑन-रोड क़ीमत, कार लोन की EMI, पेट्रोल-डीज़ल का ख़र्च और माइलेज।',
        'एक्स-शोरूम क़ीमत से ऑन-रोड क़ीमत, कार लोन की किस्त, सफ़र में पेट्रोल-डीज़ल का ख़र्च और गाड़ी का असली माइलेज निकालें।',
        'माइलेज, पेट्रोल', [['ऑन-रोड क़ीमत', 'on-road'], ['कार लोन', 'car-loan'], ['पेट्रोल और माइलेज', 'fuel|mpg']],
        [['गाड़ी', [PARI]], ['लोन', [RBI]], ['GST', [GST]]]),
    cat('tools', 'रोज़मर्रा के टूल', 'local', 'उम्र, सोने के गहनों की क़ीमत, बिजली का ख़र्च, डिस्काउंट, मुद्रा, तारीख़ और रसोई के हिसाब।',
        'रोज़ काम आने वाले टूल: जन्मतिथि से उम्र, मेकिंग चार्ज के साथ गहनों की क़ीमत, बिजली का ख़र्च, डिस्काउंट, डॉलर-रुपया, दो तारीख़ों के बीच के दिन, बिल बाँटना और रसोई की नाप।',
        'उम्र, सोना', [['तारीख़ और समय', 'age-calc|date|days|time|stopwatch|countdown|hours'], ['ख़रीदारी', 'discount|gold|split|price|subscription|currency'],
                                   ['बिजली', 'electricity'], ['रसोई', 'cook|recipe|rice|egg|cake|coffee|pizza|turkey'], ['पढ़ना-लिखना', 'word|speaking|reading'], ['पालतू जानवर', 'dog|cat-age']]),
    cat('exam', 'परीक्षा और एडमिशन', 'local', 'NIT की 75% शर्त, JEE Main के अंक, NTA पर्सेंटाइल, बोर्ड प्रतिशत और ग्रेड।',
        'NIT-IIIT एडमिशन के लिए 12वीं में 75% की शर्त पूरी होती है या नहीं, JEE Main में सही-ग़लत जवाबों से कितने अंक बनेंगे, NTA पर्सेंटाइल कैसे निकलता है और पास होने के लिए फ़ाइनल में कितने अंक चाहिए।',
        'JEE, NIT 75%', [['JEE और NIT', 'jee|nit-'], ['पर्सेंटाइल', 'percentile'], ['ग्रेड', 'grade']],
        [['परीक्षा एजेंसी', [NTA]], ['स्कूल बोर्ड', [CBSE]], ['योजनाएँ', [MYS]]]),
    cat('stock', 'म्यूचुअल फ़ंड और SIP', 'common', 'SIP, स्टेप-अप SIP, लम्पसम, SWP, CAGR और ROI — निवेश कितना बन सकता है, देखें।',
        'हर महीने की SIP, एकमुश्त निवेश, हर महीने पैसे निकालने (SWP) और सालाना रिटर्न (CAGR) का हिसाब। म्यूचुअल फ़ंड निवेश बाज़ार के जोखिम के अधीन है; पिछला रिटर्न आगे की गारंटी नहीं है।',
        'SIP, लम्पसम, SWP', [['SIP', 'sip'], ['लम्पसम', 'lumpsum|what-if'], ['SWP', 'swp'], ['रिटर्न', 'cagr|roi|return|dividend']],
        [['म्यूचुअल फ़ंड', [AMFI]], ['शेयर बाज़ार', [SEBI]], ['मुनाफ़े पर टैक्स', [ITD]]]),
    cat('health', 'सेहत और फ़िटनेस', 'common', 'BMI, कैलोरी, आदर्श वज़न, ब्लड प्रेशर, नींद, दौड़ और वज़न घटाने के टूल।',
        'BMI, रोज़ की कैलोरी, प्रोटीन, पानी, नींद, हार्ट रेट, दौड़ने की गति और वज़न घटाने का हिसाब। नतीजे सिर्फ़ जानकारी के लिए हैं और डॉक्टर की सलाह की जगह नहीं लेते।',
        'BMI, कैलोरी, नींद', [['वज़न और BMI', 'bmi|weight|body|waist|lean'], ['कैलोरी और खाना', 'calorie|macro|protein|carbs|tdee|bmr|water|caffeine'], ['दौड़ और जिम', 'run|pace|race|rep|heart|steps|treadmill|hiking'],
                              ['नींद', 'sleep'], ['धूम्रपान और शराब', 'smok|cigar|alcohol|bac-|sobriety']]),
    cat('baby', 'गर्भावस्था और बच्चे', 'common', 'ड्यू डेट, ओव्यूलेशन, पीरियड, मातृत्व लाभ और बच्चे की ग्रोथ।',
        'डिलीवरी की संभावित तारीख़, ओव्यूलेशन और अगला पीरियड, टेस्ट कब करें, मातृत्व अवकाश का पैसा, और बच्चे की लंबाई-वज़न व दूध की मात्रा।',
        'ड्यू डेट, पीरियड', [['गर्भावस्था', 'pregnan|due-date|conception|implant'], ['पीरियड और ओव्यूलेशन', 'period|ovulation|luteal|birth-control'], ['बच्चा', 'baby|child|adjusted|blood'], ['मातृत्व लाभ', 'maternity']]),
    cat('math', 'गणित और सांख्यिकी', 'common', 'प्रतिशत, भिन्न, औसत, क्षेत्रफल, आयतन, समीकरण और त्रिकोणमिति — स्टेप के साथ।',
        'स्कूल और रोज़ के काम का गणित: प्रतिशत, भिन्न, HCF-LCM, औसत, क्षेत्रफल, आयतन, समीकरण, त्रिकोणमिति, प्रायिकता और सांख्यिकी।',
        'प्रतिशत, भिन्न', [['प्रतिशत और अनुपात', 'percent|ratio|proportion'], ['ज्यामिति', 'area|circle|triangle|cone|cylinder|sphere|volume|perimeter|rectangle|trapezoid|surface'], ['बीजगणित', 'equation|matrix|logarithm|exponent|absolute|slope'],
                                   ['संख्याएँ', 'fraction|gcd|prime|factor|roman|round|number|modulo|decimal'], ['सांख्यिकी', 'average|deviation|statistic|z-score|regression|probab|permutation|odds']]),
    cat('sci', 'विज्ञान और इंजीनियरिंग', 'common', 'ओम का नियम, घनत्व, बल, गतिज ऊर्जा, मोलरता और आदर्श गैस समीकरण।',
        'भौतिकी और रसायन के सूत्र: अपने मान डालें और हल देखें।', 'ओम का नियम'),
    cat('tech', 'IT और डेवलपमेंट', 'common', 'KB-MB-GB बदलना और मज़बूत पासवर्ड बनाना।', 'डेटा साइज़ बदलने और सुरक्षित पासवर्ड बनाने के टूल। पासवर्ड आपके ब्राउज़र में ही बनता है।', 'MB से GB, पासवर्ड'),
    cat('conv', 'यूनिट कन्वर्टर', 'common', 'लंबाई, वज़न, तापमान, क्षेत्रफल, जूते-कपड़ों के साइज़ और टाइम ज़ोन बदलें।',
        'cm से फ़ीट-इंच, kg से पाउंड, लीटर से गैलन, जूते और कपड़ों के देश-विदेश के साइज़, और दुनिया के शहरों का समय।',
        'cm, फ़ीट, kg', [['लंबाई और क्षेत्रफल', 'length|height|inch|area'], ['वज़न और आयतन', 'weight|pound|volume|gallon|cooking|mg-to'], ['कपड़े-जूते', 'cloth|shoe|ring|hat|bra|waist'],
                                ['समय', 'time|day-of|leap'], ['स्क्रीन और काग़ज़', 'paper|screen|tv|aspect|photo'], ['ऊर्जा और दबाव', 'energy|power|pressure|horse|speed']]),
    cat('games', 'टेस्ट और मनोरंजन', 'common', '16 पर्सनैलिटी टेस्ट, IQ टेस्ट, आपका कोरियाई नाम, कोरियाई साजू और सिक्का-पासा।',
        'मनोरंजन के लिए टेस्ट और टूल: 16 पर्सनैलिटी टाइप, IQ के सवाल, MBTI कम्पैटिबिलिटी, कोरियाई नाम और साजू। नतीजे मनोरंजन के लिए हैं, किसी विशेषज्ञ की जाँच नहीं।',
        'पर्सनैलिटी, IQ', [['टेस्ट', 'personality|iq|mbti'], ['कोरियाई', 'korean|kpop'], ['सिक्का और पासा', 'coin|dice']], slug='tests-and-fun'),
    cat('ai', 'AI और कंपनी', 'common', 'AI के ख़र्च और कंपनियों के हिसाब से जुड़े टूल।', 'AI API के ख़र्च और कंपनियों के हिसाब के टूल अभी अंग्रेज़ी में हैं।', 'AI ख़र्च'),
]

# ------------------------------------------------------------------ 첫 화면 묶음 (검색에 열린 쪽 먼저)
D['seasons'] = [
    {'months': [12, 1, 2, 3], 'title': 'साल का आख़िरी टैक्स और JEE का समय', 'sd': '31 मार्च से पहले काम आने वाले हिसाब',
     'items': [U('presumptive-tax-calculator'), U('nit-75-percent-eligibility-calculator'), U('gratuity-calculator'), U('benefits/')]},
    {'months': [4, 5, 6, 7], 'title': 'नया वित्त वर्ष और कॉलेज एडमिशन', 'sd': 'अप्रैल से जुलाई के बीच काम आने वाले हिसाब',
     'items': [U('nit-75-percent-eligibility-calculator'), U('presumptive-tax-calculator'), U('benefits/'), U('scientific-calculator')]},
    {'months': [8, 9, 10, 11], 'title': 'त्योहार और छुट्टियों का समय', 'sd': 'त्योहार, सफ़र और बोनस के महीनों के हिसाब',
     'items': [U('currency-converter'), U('gratuity-calculator'), U('personality-test'), U('benefits/')]},
]
D['pick'] = {'title': 'क्या आप NIT की 75% शर्त पूरी करते हैं?',
             'text': 'अपने 12वीं के अंक डालें और तुरंत देखें कि NIT, IIIT में एडमिशन की 75% वाली शर्त पूरी होती है या नहीं।',
             'href': U('nit-75-percent-eligibility-calculator'), 'sec': 'इस हफ़्ते का टूल', 'sd': 'JEE की तैयारी करने वालों के लिए', 'omr_title': 'OMR शीट'}
D['topics'] = [
    {'name': 'सैलरी और टैक्स', 'icon': 'ic-gw.svg', 'items': [U('gratuity-calculator'), U('presumptive-tax-calculator'), U('salary-in-hand-calculator'), U('income-tax-calculator')]},
    {'name': 'बचत और योजनाएँ', 'icon': 'ic-save.svg', 'items': [U('benefits/'), U('ppf-calculator'), U('sip-calculator'), U('sukanya-samriddhi-calculator')]},
    {'name': 'लोन और EMI', 'icon': 'ic-money.svg', 'items': [U('emi-calculator'), U('home-loan-eligibility-calculator'), U('car-loan-calculator'), U('gold-loan-calculator')]},
    {'name': 'पढ़ाई', 'icon': 'ic-exam.svg', 'items': [U('nit-75-percent-eligibility-calculator'), U('scientific-calculator'), U('jee-main-marks-calculator'), U('percentage-calculator')]},
    {'name': 'माँ और बच्चा', 'icon': 'ic-baby.svg', 'items': [U('pregnancy-due-date-calculator'), U('ovulation-calculator'), U('maternity-benefit-calculator'), U('health/baby-percentile-calculator')]},
    {'name': 'टेस्ट', 'icon': 'ic-games.svg', 'items': [U('personality-test'), U('iq-test'), U('mbti-compatibility'), U('korean-name-generator')]},
]
D['flows'] = [
    {'title': 'नौकरी छोड़ने पर', 'items': [U('gratuity-calculator'), U('leave-encashment-calculator'), U('salary-hike-calculator')]},
    {'title': 'सैलरी और टैक्स', 'items': [U('salary-in-hand-calculator'), U('income-tax-calculator'), U('hra-exemption-calculator'), U('section-80c-calculator')]},
    {'title': 'कारोबार का टैक्स', 'items': [U('presumptive-tax-calculator'), U('goods-carriage-presumptive-income-calculator'), U('advance-tax-calculator'), U('gst-calculator')]},
    {'title': 'घर ख़रीदना', 'items': [U('home-loan-eligibility-calculator'), U('emi-calculator'), U('home-loan-prepayment-calculator'), U('tds-on-property-calculator')]},
    {'title': 'निवेश', 'items': [U('sip-calculator'), U('step-up-sip-calculator'), U('lumpsum-calculator'), U('swp-calculator')]},
    {'title': 'कार ख़रीदना', 'items': [U('car-on-road-price-calculator'), U('car-loan-calculator'), U('fuel-cost-calculator')]},
    {'title': 'JEE और NIT', 'items': [U('nit-75-percent-eligibility-calculator'), U('jee-main-marks-calculator'), U('nta-percentile-calculator'), U('board-percentage-jee-rank-calculator')]},
    {'title': 'माँ बनने की तैयारी', 'items': [U('ovulation-calculator'), U('pregnancy-due-date-calculator'), U('maternity-benefit-calculator')]},
    {'title': 'बेटी के लिए बचत', 'items': [U('sukanya-samriddhi-calculator'), U('ppf-calculator'), U('fd-calculator')]},
    {'title': 'रिटायरमेंट', 'items': [U('retirement-corpus-calculator'), U('scss-calculator'), U('post-office-mis-calculator')]},
]

# ------------------------------------------------------------------ 화면 글자
D['s'] = S = {
    'all': 'सभी', 'all_title': 'सभी श्रेणियाँ', 'more': 'और', 'close': 'बंद करें', 'home': 'होम',
    'search_ph': 'खोजें: EMI, SIP, GST', 'search_main_ph': 'जैसे: EMI, ग्रेच्युटी, SIP', 'search_cat_ph': 'खोजें: {ex}', 'search_btn': 'खोजें',
    'see_subcats': 'प्रकार देखें', 'no_result': 'अभी यहाँ कुछ नहीं मिला।',
    'main_h1_html': 'मुफ़्त <em>ऑनलाइन कैलकुलेटर</em>',
    'main_lead': 'सैलरी, टैक्स, EMI, SIP, PPF से लेकर सेहत और पढ़ाई तक — हिन्दी में, मुफ़्त और बिना साइन-अप के।',
    'cnt_calcs': 'कैलकुलेटर', 'cnt_exams': 'आंसर-की', 'cnt_year': 'नई दरें आते ही बदलेंगी',
    'mo_aria': 'कैसे इस्तेमाल करें', 'mo_steps': ['स्टेप 1', 'स्टेप 2', 'स्टेप 3'],
    'mo_t1': 'अपने आँकड़े डालें।', 'mo_f1a': 'महीने की सैलरी (₹)', 'mo_f1a_v': 75000, 'mo_f1b': 'साल',
    'mo_t2': 'नतीजा तुरंत देखें।', 'mo_f2': 'पूरा हिसाब लाइन-दर-लाइन',
    'mo_t3': 'सेव करें, तुलना करें, ऐप लगाएँ।', 'mo_f3a': '⤓ श्रेणी का ऐप', 'mo_f3a_v': 'बिना इंटरनेट भी', 'mo_f3b': '☆ सेव किए', 'mo_f3b_v': 'इसी फ़ोन में',
    'sec_new': 'हाल में अपडेट किए', 'sec_new_sd': 'जिन्हें हमने सबसे हाल में जाँचा',
    'sec_top': 'ज़्यादा काम आने वाले', 'sec_top_sd': 'मुफ़्त, बिना साइन-अप।',
    'sec_topic': 'विषय से चुनें', 'sec_topic_sd': 'आपको क्या पता करना है?',
    'sec_cat': 'श्रेणी से खोजें', 'sec_cat_sd': 'हिन्दी में उपलब्ध सभी श्रेणियाँ',
    'sec_about': 'Hong Life कैलकुलेटर के बारे में',
    'about': 'भारत के कैलकुलेटर आधिकारिक नियमों और दरों पर बने हैं — आयकर विभाग, EPFO, इंडिया पोस्ट और वित्त मंत्रालय की अधिसूचनाएँ। टैक्स, सैलरी और बचत वाले पेजों पर स्रोत लिखा है। सारा हिसाब आपके अपने फ़ोन या कंप्यूटर में होता है और साइन-अप की ज़रूरत नहीं।',
    'sec_share': 'सेव और शेयर करें', 'share_lead': 'अपनी सूची में सेव करें या किसी को भेजें, ताकि बाद में आसानी से मिल जाए।',
    'pick_tag': 'चुनिंदा', 'pick_btn': 'अभी देखें →', 'use_now': 'खोलें →', 'use_now_btn': 'अभी इस्तेमाल करें', 'app_btn': '⤓ ऐप लगाएँ',
    'fav_btn': '☆ सेव करें', 'fav_on': '★ सेव हो गया', 'share_btn': '↗ शेयर करें', 'copied': 'लिंक कॉपी हो गया',
    'insta_tip': 'लिंक कॉपी हो गया — Instagram की स्टोरी या बायो में पेस्ट करें।',
    'share_names': {'whatsapp': 'WhatsApp', 'facebook': 'Facebook', 'telegram': 'Telegram', 'x': 'X', 'instagram': 'Instagram', 'fav': '☆ सेव करें', 'copy': 'लिंक कॉपी करें',
                    'sms': 'SMS', 'email': 'ईमेल'},
    'chips_card': ['मुफ़्त', 'बिना साइन-अप'], 'chip_top': 'चुनिंदा', 'uses_default': ['फ़ोन पर झटपट हिसाब', 'सेव करके बाद में तुलना करें'],
    'sub_default': 'अपने आँकड़े डालें और नतीजा तुरंत देखें।', 'cat_n': 'कैलकुलेटर', 'cat_title_n': 'ऑनलाइन टूल', 'cat_year': 'नई दरें आते ही बदलेंगी', 'cat_zero': 'साइन-अप',
    'cat_steps': ['अपने आँकड़े डालें', 'नतीजा तुरंत देखें', 'श्रेणी का ऐप लगाएँ, बिना इंटरनेट भी चलेगा'],
    'sub_type': 'प्रकार', 'sub_ex': 'उदाहरण', 'tab_all': 'सभी', 'tab_calc': 'कैलकुलेटर', 'tab_ex': 'तालिका और गाइड',
    'sort_top': 'ज़रूरी पहले', 'sort_new': 'नए पहले', 'sort_az': 'नाम से (अ–ह)',
    'saved_h': '⭐ मेरे सेव किए कैलकुलेटर', 'saved_empty': 'किसी भी कैलकुलेटर पर ☆ सेव करें दबाएँ, वह यहाँ दिखेगा।', 'saved_note': 'सिर्फ़ इसी डिवाइस में रहता है।',
    'other_cats': 'दूसरी श्रेणियाँ', 'about_cat': 'इस श्रेणी के बारे में',
    'en_more': 'इस विषय के और टूल अंग्रेज़ी में देखें →', 'en_only': 'इस विषय के टूल अभी अंग्रेज़ी में हैं:',
    'crumb_cat': 'श्रेणी', 'meta_cat': 'श्रेणी', 'meta_where': 'कहाँ चलेगा', 'meta_where_v': 'वेब · Android · iPhone · PC', 'meta_price': 'क़ीमत', 'meta_price_v': 'मुफ़्त · बिना साइन-अप',
    'chip_updated': '{y} में अपडेट', 'chip_offline': 'बिना इंटरनेट भी',
    'how_h': 'कैसे इस्तेमाल करें · 3 स्टेप', 'step_lbl': 'स्टेप {n}', 'step1': 'ये भरें: {fields}', 'step1_default': 'अपने आँकड़े डालें',
    'step2': 'नतीजा तुरंत, लाइन-दर-लाइन देखें', 'step3': 'सेव करें या शेयर करें', 'step_sep': ', ',
    'flow_now': '(आप यहाँ हैं)', 'flow_h': 'आगे क्या देखें',
    'inst_h': 'ऐप की तरह लगाएँ', 'inst_tabs': ['Android', 'iPhone', 'PC'],
    'inst_android': ['⤓ ऐप लगाएँ दबाएँ (या Chrome के ⋮ मेन्यू में “ऐप इंस्टॉल करें”)', '“इंस्टॉल करें” दबाकर पक्का करें', 'होम स्क्रीन पर “{cat}” का आइकन आ जाएगा'],
    'inst_iphone': ['यह पेज Safari में खोलें', 'शेयर बटन (□↑) दबाएँ', '“होम स्क्रीन में जोड़ें” चुनें'],
    'inst_pc': ['Chrome या Edge में एड्रेस बार का इंस्टॉल आइकन दबाएँ', 'या मेन्यू में “ऐप इंस्टॉल करें” चुनें', 'इसे स्टार्ट मेन्यू या Dock से खोलें'],
    'app_note': 'इस ऐप में “{cat}” के सभी कैलकुलेटर एक साथ मिलते हैं और एक बार खोलने के बाद बिना इंटरनेट भी चलते हैं।',
    'similar_h': 'मिलते-जुलते कैलकुलेटर', 'vis': ['अभी', 'आज', 'कल'], 'pop_tab': 'काम के', 'new_tab': 'नए',
    'news_tabs': {'news': 'समाचार', 'dates': 'परीक्षा की तारीख़ें', 'notices': 'अपडेट'},
    'g12_notice': 'अपडेट', 'g12_notice_s': 'नया क्या है', 'g12_faq': 'सवाल-जवाब', 'g12_faq_s': 'मदद', 'g12_req': 'कैलकुलेटर माँगें', 'g12_req_s': 'सुझाव दें',
    'see_all': 'सभी देखें →', 'en_lbl': 'अंग्रेज़ी', 'page_n': 'पेज {n}',
    'notices_h1': 'अपडेट', 'notices_lead': 'इस साइट के वे पेज जिन्हें हमने सबसे हाल में जाँचा, तारीख़ के साथ।',
    'faq_h1': 'अक्सर पूछे जाने वाले सवाल', 'faq_lead': 'कैलकुलेटर कैसे काम करते हैं — छोटे जवाब।',
    'faq': [
        ['क्या ये कैलकुलेटर मुफ़्त हैं?', 'हाँ। सभी कैलकुलेटर मुफ़्त हैं और साइन-अप की ज़रूरत नहीं।'],
        ['क्या मेरे डाले हुए आँकड़े कहीं भेजे जाते हैं?', 'नहीं। हिसाब आपके अपने ब्राउज़र में होता है।'],
        ['नियम और दरें कहाँ से ली जाती हैं?', 'भारत के नियमों वाले पेजों पर लिखे आधिकारिक स्रोतों से — जैसे आयकर विभाग, EPFO, इंडिया पोस्ट और छोटी बचत योजनाओं की दरों पर वित्त मंत्रालय की अधिसूचनाएँ।'],
        ['क्या नतीजे को पक्का आँकड़ा माना जा सकता है?', 'नहीं। नतीजे अनुमान हैं, टैक्स, क़ानून या निवेश की सलाह नहीं। अंतिम रक़म संबंधित विभाग, बैंक, अपने नियोक्ता या CA से पक्की करें।'],
        ['कैलकुलेटर सेव कैसे करें?', '☆ सेव करें दबाएँ। वह इसी डिवाइस पर “मेरे सेव किए कैलकुलेटर” में दिखेगा।'],
        ['ग़लती दिखे तो क्या करें?', 'हर पेज के नीचे “त्रुटि की रिपोर्ट करें” लिंक है। वहाँ लिख दें, हम जाँचकर ठीक करेंगे।'],
    ],
    'req_url': '/report-error.html', 'share_text': 'यह कैलकुलेटर देखिए:',
}

# ------------------------------------------------------------------ 시험 분야 글자 (공개 힌디어 회차 없음 — 점수 계산기 + /in/ 정답 확인 연결)
D['exam'] = E = {
    'solve_slug': 'solve.html', 'essay_slug': 'write.html',
    'home_h1_html': 'परीक्षा और एडमिशन: <b>JEE, NIT, पर्सेंटाइल</b>',
    'home_lead': 'JEE Main के अंक, NTA पर्सेंटाइल, NIT की 75% शर्त और बोर्ड प्रतिशत — अपने अंक डालें और तुरंत देखें।',
    'search_ph': 'परीक्षा खोजें: JEE, NEET', 'rows': [['अंक और पात्रता', 'links']], 'subjects': [],
    'links': [['NIT 75% पात्रता', U('nit-75-percent-eligibility-calculator')], ['JEE Main के अंक', U('jee-main-marks-calculator')], ['NTA पर्सेंटाइल', U('nta-percentile-calculator')],
              ['बोर्ड % और JEE रैंक', U('board-percentage-jee-rank-calculator')], ['NEET (UG) आंसर-की (अंग्रेज़ी)', '/in/exams/neet-ug/'], ['CLAT आंसर-की (अंग्रेज़ी)', '/in/exams/clat/']],
    'result_link': '/hi/category/exams-and-results.html',
    'groups': {'vestibular': 'प्रवेश परीक्षा', 'outro': 'बोर्ड परीक्षा', 'licenca': 'सरकारी नौकरी', 'servidor': 'सरकारी नौकरी', 'policia': 'सरकारी नौकरी', 'militar': 'सरकारी नौकरी', 'professor': 'सरकारी नौकरी'},
    'tabs': [],
    'ban_new': 'नया: {exam} {year} की फ़ाइनल आंसर-की', 'ban_sub': '{n} बुकलेट की आधिकारिक आंसर-की', 'solve_h': 'हिन्दी में आंसर-की', 'solve_sd': 'NEET (UG) और CLAT की आंसर-की ऊपर दिए लिंक से अंग्रेज़ी में खुलती है।',
    'latest_h': 'हाल में जोड़ी गई परीक्षाएँ', 'most_h': 'ज़्यादा दी गई', 'most_empty': 'जब लोग यहाँ परीक्षा जाँचेंगे, सबसे ज़्यादा दी गई परीक्षाएँ दिखेंगी।',
    'about_h': 'इस हिस्से के बारे में',
    'about': 'यहाँ JEE Main, NTA पर्सेंटाइल और NIT की 75% शर्त का हिसाब हिन्दी में है। NEET (UG) और CLAT की आधिकारिक आंसर-की से जवाब जाँचने वाला पेज अभी अंग्रेज़ी में है।',
    'prep': 'तैयारी में', 'resolve': 'जवाब जाँचें', 'write': '✎ लिखें', 'year_col': 'साल', 'files_col': 'आंसर-की', 'tab_all': 'सभी', 'essay_tab': 'निबंध',
    'list_h1': '{exam} <b>आंसर-की</b> {y0}–{y1}', 'list_title': '{exam} आंसर-की {y0}–{y1}: अपने जवाब ऑनलाइन जाँचें',
    'list_desc': '{exam} की आधिकारिक फ़ाइनल आंसर-की ({org})। ऑनलाइन OMR शीट पर अपने जवाब भरें और देखें कितने सही हुए।',
    'chips_org': '{org} · आधिकारिक', 'chips_q': '{n} सवाल', 'chips_opt': '{n} विकल्प', 'chips_days': 'मुख्य और दोबारा परीक्षा', 'chips_essay': 'निबंध',
    'saved_h': '⭐ मेरी सेव की परीक्षाएँ', 'saved_empty': 'किसी परीक्षा पर ☆ दबाएँ, वह यहाँ रहेगी। सिर्फ़ इसी डिवाइस में।', 'save': '☆ परीक्षा सेव करें', 'saved': '★ परीक्षा सेव है',
    'round_title': '{exam} {year}: पेपर और आंसर-की', 'round_desc': '{exam} {year} — {org} की आधिकारिक आंसर-की के साथ।', 'round_h1': '{exam} {year} <b>आंसर-की और OMR जाँच</b>',
    'round_lead': '{exam} {year} की फ़ाइनल आंसर-की ({org})। ▶ दबाने पर आपकी बुकलेट की OMR शीट खुलती है और पूरा करते ही अंक दिखते हैं।',
    'applied': 'परीक्षा {d}', 'pick_part': 'नीचे अपनी बुकलेट का कोड या सेट चुनें। विषय के आगे ▶ दबाकर OMR शीट भरें; भरते ही जाँच हो जाएगी।',
    'file_prova': 'प्रश्न-पत्र', 'file_gab': 'आधिकारिक आंसर-की', 'file_essay': 'निबंध — विषय प्रश्न-पुस्तिका में', 'official': 'आधिकारिक फ़ाइल', 'whole': '▶ पूरा पेपर · {n} सवाल{t}',
    'map_h': 'जवाबों की सूची', 'map_hint': 'नंबर दबाएँ, जवाब दिखेगा', 'map_info': 'नंबर दबाकर आधिकारिक जवाब देखें और हल का वीडियो खोजें।', 'annulled': 'रद्द', 'open_item': 'हटाया गया', 'gab': 'जवाब',
    'vote_h': 'पेपर कितना कठिन था?', 'vote_note': 'आपका वोट इसी डिवाइस में रहता है।', 'votes': ['बहुत कठिन', 'कठिन', 'ठीक-ठाक', 'आसान', 'बहुत आसान'],
    'how_h': '{exam} {year} के बारे में', 'how_resolver_h': '“जवाब जाँचें” कैसे काम करता है',
    'how_resolver': 'विषय के आगे ▶ दबाएँ। नई विंडो में OMR शीट और असली समय वाली घड़ी खुलेगी। अपने जवाब भरें; पूरा होने या समय ख़त्म होने पर आधिकारिक आंसर-की से जाँच होगी।',
    'tri_h': 'सिर्फ़ सही जवाब गिनना काफ़ी क्यों नहीं', 'tri': 'जिन परीक्षाओं में स्कोर स्केल होता है, वहाँ हर सवाल की कठिनाई गिनी जाती है। इसलिए हम विषय के हिसाब से सही जवाब दिखाते हैं।',
    'faq': [['आंसर-की कहाँ से ली गई है?', 'आधिकारिक फ़ाइनल आंसर-की ({org}) से। रद्द सवाल सभी के लिए सही माने जाते हैं; हटाए गए सवाल नहीं गिने जाते।'],
            ['क्या सिर्फ़ एक विषय जाँच सकते हैं?', 'हाँ। हर विषय का अपना ▶ बटन है।'],
            ['क्या प्रश्न-पत्र यहाँ मिलेगा?', 'नहीं। हम आधिकारिक फ़ाइलों ({org}) का लिंक देते हैं। अपनी प्रश्न-पुस्तिका पास रखें।']],
    'other_years': '{exam} — दूसरे साल', 'see_also': 'यह भी देखें', 'src': 'स्रोत: {org} — आधिकारिक फ़ाइनल आंसर-की। फ़ाइलें आधिकारिक वेबसाइट से खुलती हैं।',
    'lang_choice': 'भाषा का हिस्सा', 'lang_opts': {},
    'r_title': '{exam} {year} · {part}', 'r_pause': 'रोकें', 'r_resume': 'जारी रखें', 'r_side': '⧉ साथ-साथ', 'r_newtab': 'नए टैब में खोलें', 'r_close': '✕ बंद करें', 'r_finish': 'पूरा करें',
    'r_card': 'OMR शीट', 'r_card_hint': 'अपनी पुस्तिका वाले जवाब भरें। हटाने के लिए दोबारा दबाएँ। समय ख़त्म होते ही जाँच हो जाएगी।',
    'r_done': 'सभी सवालों के जवाब हो गए!', 'r_done_s': 'अभी जाँचें या लौटकर देख लें।', 'r_done_go': 'अभी जाँचें', 'r_done_no': 'दोबारा देखें',
    'r_tools': {'view': 'देखें', 'tx': 'T लिखें', 'pen': '✎ पेन', 'pen2': 'लाल पेन', 'ul': 'रेखा', 'hl': 'हाइलाइटर', 'er': 'रबर', 'undo': '↶', 'redo': '↷', 'clear': 'साफ़ करें'},
    'r_page': 'पेज', 'r_iframe_note': 'आंसर-की आधिकारिक वेबसाइट से खुलती है। यहाँ न दिखे तो “नए टैब में खोलें” या “साथ-साथ” दबाएँ।',
    'r_res_h': 'आपका नतीजा', 'r_ok': 'सही', 'r_wrong': 'ग़लत', 'r_blank': 'ख़ाली', 'r_by_area': 'विषय के हिसाब से', 'r_wrong_list': 'ग़लत सवाल', 'r_redo': 'ग़लत वाले दोबारा करें', 'r_again': 'फिर से शुरू करें',
    'r_video': '▶ हल का वीडियो', 'r_video_q': '{exam} {year} प्रश्न {q} हल', 'r_sisu': 'अंक के और टूल', 'r_whole': 'पूरा पेपर',
    'r_hist_h': 'पिछले नतीजे', 'r_hist_empty': 'आपके जाँचे हुए पेपर यहाँ दिखेंगे।', 'r_autosave_h': 'अपने-आप सेव',
    'r_autosave': ['जवाब और बचा समय सेव रहता है — लौटने पर “जारी रखें” दिखेगा।', 'पेन और हाइलाइटर के निशान हर परीक्षा के लिए रहते हैं।', 'हर जाँच पिछले नतीजों में जाती है।'],
    'r_continue': 'एक पेपर अधूरा है। वहीं से जारी रखें?', 'r_continue_yes': 'जारी रखें', 'r_continue_no': 'फिर से शुरू करें', 'r_other_years': 'यही परीक्षा, दूसरे साल',
    'r_timeup': 'समय ख़त्म। आपका पेपर जाँच लिया गया।', 'r_annulled_note': 'रद्द सवाल सभी के लिए सही माने जाते हैं।',
    'r_score': 'अंक', 'r_attempt_note': 'सेक्शन B: हर विषय में सिर्फ़ पहले {n} किए गए सवाल गिने जाते हैं।', 'r_nopdf': 'प्रश्न-पत्र यहाँ नहीं है। अपनी पुस्तिका पास रखें और OMR शीट पर जवाब भरें।',
    'e_title': '{exam} {year} · निबंध', 'e_start': 'शुरू करें', 'e_theme': 'विषय', 'e_theme_note': 'विषय आधिकारिक प्रश्न-पुस्तिका में है। पढ़ने के लिए पुस्तिका खोलें।', 'e_open_pdf': 'आधिकारिक पुस्तिका खोलें',
    'e_open_rubric': 'आधिकारिक अंकन नियम', 'e_sheet': 'उत्तर-पुस्तिका', 'e_lines': '{n} पंक्तियाँ', 'e_modes': ['पंक्तियाँ', '✎ पेन', '⌨ कीबोर्ड'], 'e_ph': 'यहाँ लिखें…', 'e_count': '{l} पंक्तियाँ · {w} शब्द',
    'e_limit': '{lim}', 'e_send': 'जमा करें और जाँचें', 'e_self_h': 'आधिकारिक नियम से ख़ुद जाँचें', 'e_self_note': 'हर हिस्से के लिए वह स्तर चुनें जो आपके लेख से मिलता है।', 'e_total': 'अनुमानित अंक',
    'e_tips_h': 'जमा करने से पहले', 'e_video': '▶ निबंध के वीडियो', 'e_video_q': '{exam} {year} निबंध', 'e_clear': 'साफ़ करें', 'e_saved': 'ड्राफ़्ट इसी डिवाइस में सेव है',
    'side_upcoming': '📅 आने वाली परीक्षाएँ', 'side_upcoming_sm': '· आधिकारिक तारीख़ें', 'side_solve': '⭐ अभी जाँचें', 'side_saved': '⭐ मेरी सेव की परीक्षाएँ', 'upcoming': [],
    't_and': ', ', 't_title_0': '{ex} {y} आंसर-की{secs}: अपने जवाब ऑनलाइन जाँचें', 't_title_1': '{ex} {y} आंसर-की ({a}): अपने जवाब ऑनलाइन जाँचें', 't_title_n': '{ex} {y} आंसर-की ({a}, {b}): अपने जवाब ऑनलाइन जाँचें',
    't_desc': '{ex} {y} — {what}। आधिकारिक फ़ाइनल आंसर-की ({org}){cads}: OMR शीट पर जवाब भरें और विषय के हिसाब से नतीजा देखें।', 't_desc_cads': ' ({c})', 't_nq': '{n} सवाल', 't_q': 'सवाल',
    't_cad_h': ' — आंसर-की और OMR जाँच', 't_file_label_only': True, 't_card_only': 'OMR शीट', 't_card_only_note': 'प्रश्न-पत्र यहाँ नहीं है — अपनी पुस्तिका पास रखें और जवाब भरें।',
    't_nopt': '{n} विकल्प ({a}–{b})', 't_faq_tri_q': '{ex} {y} में कितने सही चाहिए?', 't_faq_tri_a': 'कोई तय संख्या नहीं है: {tri}', 't_faq_score_q': '{ex} में अंक कैसे मिलते हैं?', 't_secs': '{s}: सवाल {a}–{b}',
    't_years_q': '{ex} के कौन से साल उपलब्ध हैं?', 't_years_a': 'जिन सालों की आंसर-की हमने आधिकारिक स्रोत से मिला ली है, उनमें ▶ बटन है। बाक़ी में “{prep}” लिखा है।', 't_about_ex': '{ex} के बारे में', 't_ncad': '{n} बुकलेट',
    't_home_title': 'JEE Main अंक, NIT 75% और NTA पर्सेंटाइल | {site}',
    't_cad_faq_q': '{ex} {y} में {cad} के जवाब कैसे जाँचें?', 't_cad_faq_a': 'इस पेज पर “{cad}” वाला हिस्सा खोलें और विषय के आगे ▶ दबाएँ। OMR शीट में {cad} की आधिकारिक आंसर-की पहले से है{ann}।', 't_cad_faq_ann': ' — रद्द सवाल ({q}) सभी के लिए सही माने जाते हैं',
    'abbr': {}, 'names': {}, 'full': {}, 'full_fmt': ' — {full}', 'full_round': False, 'orgs': {}, 'notes': {}, 'part_sub': [], 'cad_rx': '^$', 'cad_lower': False,
    'map_video_q': '{exam} {year} प्रश्न {q} हल',
}

# ------------------------------------------------------------------ 카드 글자
KSAJU = 'जन्म की तारीख़ और समय से कोरियाई साजू — पाँच तत्व और भाग्य के चार स्तंभ देखें।'
D['cards'] = {U('korean-saju-calculator'): {'sub': KSAJU, 'desc': KSAJU}}
D['label_names'] = {}

# ------------------------------------------------------------------ 검사
miss = [k for k in TPL['s'] if k not in S] + [k for k in TPL['exam'] if k not in E]
assert not miss, miss
assert not re.search(r'[\uac00-\ud7a3]', json.dumps(D, ensure_ascii=False)), 'Korean left'
dup = [f for fs in OV.values() for f in fs]
assert len(dup) == len(set(dup)), [f for f in dup if dup.count(f) > 1]
out = os.path.join(HERE, 'hi.json')
json.dump(D, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, len(D['overrides']))
