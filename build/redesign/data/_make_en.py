"""영어 공용(/en/, 나라가 아니라 '전 세계') 데이터 만들기 (2026-12-27) — 미국 파일(us.json)의 화면 글자를 읽어 나라 색 없는 영어로 바꾸고 en.json 을 씀.
고칠 때 이 파일을 고쳐 다시 돌리면 됨:  python3 build/redesign/data/_make_en.py
- /ph/ 등 나라 쪽과 다른 점: 국기 대신 지구본(🌐) + 'Worldwide', 돈 단위 없는 예시, '한국 생활'·'사주·테스트' 분야, 시험은 공개 회차가 없어 보통 분야(성적·점수 도구)로 둠(pe 와 같은 방식).
- 분야·짧은 이름은 검색 목록(/assets/search/en.json, 새 디자인 전 빌드)에서 읽음.
- 엔진을 고치지 않고 첫 화면을 맞추는 방법: src_sub 로 원본 첫 화면에
   (1) 많이 찾는 순서 묶음(hlu-p — 엔진이 순위로만 쓰고 화면에는 안 나옴) (2) 전체 목록(#all-calculators, 예전 분야 주소 #hlu-p-… 자리 포함) (3) 다른 나라 목록(#countries) 을 넣음.
- 카드 그림: 새 그림 15장(build/cards/scenes_en.py) + 있는 그림 다시 쓰기. 영어 설명이 맞으면 그 파일 그대로, 아니면 en-*.webp 로 복사해 영어 설명을 붙임.
  짝 목록은 /home/claude/hs_work/uni/cards_en.json · cards_alt_en.json 으로 따로 씀(card_images.json·card_alt.json 에 합쳐야 함)."""
import copy, html, json, os, re, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
SITE = os.environ.get('HL_SITE', '/home/claude/_site')
OUTC = os.environ.get('HL_CARDS_OUT', '/home/claude/hs_work/uni')
sys.path.insert(0, os.path.dirname(HERE))
sys.dont_write_bytecode = True
import rdlib as R  # noqa

US = json.load(open(os.path.join(HERE, 'us.json'), encoding='utf-8'))
P = lambda f: '/en/%s' % f  # noqa
Cx = lambda f: '/en/%s-calculator.html' % f  # noqa

# ------------------------------------------------------------------ 원본 쪽 읽기
SRCH = json.load(open(os.path.join(SITE, 'assets/search/en.json'), encoding='utf-8'))
NAME = {r[1]: r[0] for r in SRCH['i']}
SCAT = {r[1]: SRCH['c'][r[2]] for r in SRCH['i']}
PG = {}
for d_, _, fs_ in os.walk(os.path.join(SITE, 'en')):
    for f_ in sorted(fs_):
        if f_.endswith('.html'):
            rel = '/' + os.path.relpath(os.path.join(d_, f_), SITE)
            url = rel[:-10] if f_ == 'index.html' else rel
            h_ = open(os.path.join(d_, f_), encoding='utf-8').read()
            i_ = R.page_info(url, h_)
            if not i_['stub'] and url != '/en/' and '/en/category/' not in url:
                PG[url] = i_

D = {
    'cc': 'en', 'lang': 'en', 'country': 'Worldwide', 'flag': '🌐', 'site_name': 'Hong Life Calculators',
    'year': 2026, 'next_year': 2027, 'num_locale': 'en',
    '_note': '영어 공용(/en/, 전 세계). 만드는 스크립트: data/_make_en.py',
    'cat_dir': 'category', 'exam_dir': 'exams', 'notices_slug': 'updates.html', 'faq_slug': 'faq.html',
    'thousands_sep': ',', 'date_fmt': '{mon} {d}', 'months': 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split(),  # 월/일·일/월 이 나라마다 달라 'Dec 27' 꼴
    'bar': ['money', 'biz', 'tools', 'gw', 'exam', 'korea', 'fortune'],
    'g12': ['health', 'baby', 'math', 'sci', 'tech', 'conv', 'games', 'stock', 'ai'],
    'en_hubs': {'health': '/en/health/', 'math': '/en/math/', 'sci': '/en/science/', 'tech': '/en/tech/', 'conv': '/en/convert/',
                'games': '/en/sports/', 'ai': '/en/ai/', 'stock': '/en/money/'},
    'share': ['whatsapp', 'facebook', 'x', 'email', 'telegram', 'fav', 'copy'],
    'visitors_api': None, 'news': [], 'cards': {}, 'exclude': [],
    'step_label_fix': True,
    'medical_cats': ['health', 'baby'],
    'medical_note': 'For information only — not medical advice. Please talk to your doctor or another health professional.',
    'legal_cats': ['money', 'stock', 'biz', 'gw', 'korea'],
    'legal_note': 'Estimates for planning only — not tax, legal or financial advice. Rates and rules differ by country and change over time, so check with the official agency or a licensed professional.',
}

# ------------------------------------------------------------------ 분야 넣기
BYNAME = {'Work & salary': 'gw', 'Tax': 'money', 'Property & mortgage': 'money', 'Savings & pension': 'money', 'Car': 'money',
          'Government benefits': 'korea', 'Loans, investing & retirement': 'money', 'Stocks & ETFs': 'stock', 'Business & side income': 'biz',
          'Everyday tools': 'tools', 'Health & fortune': 'health', 'Pregnancy & parenting': 'baby', 'Math & statistics': 'math',
          'Science & engineering': 'sci', 'IT & development': 'tech', 'Units & sizes': 'conv', 'Games': 'games', 'Exams & admissions': 'exam', 'AI & business': 'ai'}
D['rules'] = [['/en/money/', 'money'], ['/en/biz/', 'biz'], ['/en/home/', 'tools'], ['/en/health/', 'health'], ['/en/math/', 'math'], ['/en/science/', 'sci'],
              ['/en/tech/', 'tech'], ['/en/download/', 'tech'], ['/en/convert/', 'conv'], ['/en/sports/', 'games'], ['/en/ai/', 'ai'],
              ['/en/iq/', 'fortune'], ['/en/mbti/', 'fortune'], ['/en/saju/', 'fortune'], ['/en/zodiac/', 'fortune'], ['/en/', 'tools']]
D['example_prefixes'] = ['/en/iq/']
MOVE = {
    'korea': ['korea-salary-calculator.html', 'korea-severance-pay-calculator.html', 'korea-pension-refund-calculator.html', 'korea-f-2-7-visa-points-calculator.html',
              'money/samsung-electronics-bonus-calculator.html', 'money/sk-hynix-bonus-calculator.html', 'money/samsung-electronics-dividend-calculator.html',
              'money/civil-servant-vs-company-lifetime-pay-calculator.html', 'money/us-stock-dividend-won-calculator.html', 'money/quarterly-dividend-calculator.html',
              'money/deposit-vs-installment-savings-calculator.html', 'home/korea-phone-deal-calculator.html', 'home/coupang-wow-membership-calculator.html',
              'home/naver-plus-membership-calculator.html', 'home/galaxy-s26-installment-calculator.html', 'home/ev-subsidy-price-calculator.html',
              'convert/korean-japanese-length-converter.html', 'convert/korean-weight-converter.html', 'convert/korean-book-size-chart.html',
              'biz/korean-marketplace-seller-margin-calculator.html', 'ai/ai-subscription-krw-cost-calculator.html'],
    'fortune': ['iq-test.html', 'personality-test.html', 'mbti-compatibility.html', 'kpop-mbti-zodiac-compatibility.html', 'korean-saju-calculator.html',
                'korean-name-generator.html', '2027-korean-horoscope.html', 'chinese-zodiac-calculator.html', 'home/lunar-age-calculator.html',
                'home/drake-equation-love-calculator.html', 'home/yes-or-no-generator.html'],
    'baby': ['ovulation-calculator.html', 'pregnancy-due-date-calculator.html', 'money/cost-of-having-a-baby-calculator.html', 'home/nappy-diaper-cost-calculator.html',
             'home/school-age-calculator.html'] + ['health/%s-calculator.html' % x for x in
             'baby-formula baby-percentile babys-milk-intake breastfeeding-calorie conception implantation hcg-levels period luteal-phase fertility-by-age pregnancy-test '
             'pregnancy-vte-risk pregnancy-weight-gain birth-weight-percentile bishop-score crown-rump-length fetal-weight-percentile fundal-height head-circumference-percentile '
             'height-percentile weight-percentile kids-bmi adjusted-age mean-sac-diameter apgar-score epds birth-control'.split()] + ['health/child-adult-height-predictor.html'],
    'exam': ['home/graduation-year-calculator.html', 'home/acceptance-rate-calculator.html', 'home/english-learning-time-calculator.html'],
    'money': ['currency-converter.html'], 'health': ['bmi-calculator.html', 'life-expectancy-calculator.html'],
    'math': ['calculator.html', 'fraction-calculator.html', 'percentage-calculator.html', 'root-exponent-calculator.html', 'scientific-calculator.html'],
    'stock': ['stock-valuation-calculator.html'],
}
CAT = {}
for u in PG:
    CAT[u] = BYNAME.get(SCAT.get(u)) or R.classify({'rules': D['rules']}, u, {})
for cid, fs in MOVE.items():
    for f in fs:
        assert P(f) in PG, ('missing page', f)
        CAT[P(f)] = cid
D['overrides'] = {u: c for u, c in sorted(CAT.items()) if R.classify({'rules': D['rules']}, u, {}) != c}

# ------------------------------------------------------------------ 짧은 이름
LAB = {
    P('money/'): 'Money tools: full list', P('biz/'): 'Business tools: full list', P('home/'): 'Home & living: full list', P('health/'): 'Health & fitness: full list',
    P('math/'): 'Math & statistics: full list', P('science/'): 'Science & engineering: full list', P('tech/'): 'IT & development: full list',
    P('convert/'): 'Unit converters: full list', P('sports/'): 'Games & sports: full list', P('ai/'): 'AI tools: full list', P('iq/'): 'IQ score guides',
    P('download/'): 'Free programs to download', P('convert/fishing-line-size-chart.html'): 'Fishing line size chart (Gou)', P('convert/fishing-sinker-calculator.html'): 'Fishing sinker sizes in grams',
    P('christmas-countdown.html'): 'Days until Christmas', P('2027-korean-horoscope.html'): 'Korean horoscope 2027', P('korean-saju-calculator.html'): 'Korean saju (Four Pillars)',
    P('korean-name-generator.html'): 'What’s my Korean name?', P('iq-test.html'): 'IQ test (120 questions)', P('chinese-zodiac-calculator.html'): 'Chinese zodiac by birth year',
    P('kpop-mbti-zodiac-compatibility.html'): 'K-pop compatibility', P('mbti-compatibility.html'): 'MBTI compatibility', P('personality-test.html'): '16 personality types test',
    P('korea-salary-calculator.html'): 'Korea take-home salary', P('korea-severance-pay-calculator.html'): 'Korea severance pay', P('korea-pension-refund-calculator.html'): 'Korea pension refund',
    P('korea-f-2-7-visa-points-calculator.html'): 'F-2-7 visa points', P('loan-calculator.html'): 'Loan payment', P('compound-interest-calculator.html'): 'Compound interest',
    P('percentage-calculator.html'): 'Percentage', P('age-calculator.html'): 'How old am I?', P('bmi-calculator.html'): 'BMI', P('date-calculator.html'): 'Days between dates',
    P('hours-calculator.html'): 'Hours worked & time card', P('travel-budget-calculator.html'): 'Travel budget', P('health/sleep-calculator.html'): 'Sleep cycle: when to go to bed',
    P('math/slope-calculator.html'): 'Slope from two points', P('math/exponential-growth-calculator.html'): 'Exponential growth', P('math/dice-probability-calculator.html'): 'Dice probability',
    P('home/reading-challenge-calculator.html'): 'Reading challenge: books per year', P('home/tv-series-duration-calculator.html'): 'How long to binge a TV series', P('health/meld-score-calculator.html'): 'MELD & MELD-Na score',
    P('home/reading-speed-calculator.html'): 'Reading speed', P('money/budget-calculator.html'): 'Monthly budget', P('scientific-calculator.html'): 'Scientific calculator', P('calculator.html'): 'Online calculator',
    P('currency-converter.html'): 'Currency converter', P('earthquake-map.html'): 'Earthquakes near me', P('aurora-forecast.html'): 'Northern Lights forecast', P('stopwatch.html'): 'Stopwatch & timer',
    P('money/stock-calculator.html'): 'Stock profit', P('money/stock-what-if-calculator.html'): 'What if I had bought that stock?', P('health/bmr-calculator-all-formulas.html'): 'BMR (daily calories at rest)',
    P('health/mca-psv-mom-calculator.html'): 'MCA PSV in MoM', P('science/delta-wye-conversion-calculator.html'): 'Delta–wye conversion', P('science/boost-converter-calculator.html'): 'Boost converter',
    P('science/buck-converter-calculator.html'): 'Buck converter', P('math/pie-chart-calculator.html'): 'Pie chart', P('money/samsung-electronics-bonus-calculator.html'): 'Samsung Electronics bonus',
    P('home/ev-subsidy-price-calculator.html'): 'Korea EV subsidy price', P('home/nappy-diaper-cost-calculator.html'): 'Diaper & formula cost', P('math/trigonometry-calculator.html'): 'Trigonometry',
}


def short(u):
    if u in LAB:
        return LAB[u]
    h1 = PG[u]['h1']
    n = NAME.get(u) or ''
    base = re.sub(r'\s*\((?:[^()]|\([^()]*\))*\)\s*$', '', h1).strip()  # 끝의 긴 괄호 설명
    base2 = re.sub(r'\s+Calculator$', '', base)
    if not n or re.search(r'[\uac00-\ud7a3]', n) or re.match(r'^40\d$', n):
        n = base2
    if len(n) <= 7 and ' ' not in n:  # 'Area'·'APR' 처럼 한 낱말이면 뜻이 통하게 'Area calculator'
        w = re.search(r'\b(Calculator|Converter|Chart|Lookup|Decoder)\b', base)
        n = '%s %s' % (n, w.group(1).lower() if w else 'calculator')
    return n.replace('\u201d', '').strip()


LABEL = {u: short(u) for u in sorted(PG)}
for u, n in LABEL.items():
    assert n and not re.search(r'[\uac00-\ud7a3]', n), (u, n)


def engine_label(u):
    return R.short_name(PG[u]['h1'] or PG[u]['title'])


D['label_names'] = {u: n for u, n in LABEL.items() if n != engine_label(u)}

# ------------------------------------------------------------------ 카드 그림 (주소, 그림 파일, 영어 설명 — 설명이 None 이면 그 파일의 기존 영어 설명을 그대로 씀)
W = None
PIC = [
    # 돈
    ('loan-calculator', 'za-loan-amortization', 'Loan payment: a calendar with the months marked off, a chart with falling bars and a calculator'),
    ('compound-interest-calculator', 'us-compound-interest', W),
    ('money/biweekly-mortgage-calculator', 'us-mortgage', 'Biweekly mortgage payment: a house, a house key and a calculator'),
    ('money/budget-calculator', 'uk-50-30-20-budget', 'Monthly budget: a pie chart in three parts and three jars filled to different levels'),
    ('money/emergency-fund-calculator', 'us-emergency-fund', W),
    ('money/fire-number-calculator', 'us-fire', 'FIRE number: a rocket, a curve of growing coins reaching the sun and a beach chair'),
    ('money/debt-consolidation-calculator', 'dk-samlelaan', 'Debt consolidation: three credit cards, an arrow and one envelope'),
    ('money/net-worth-calculator', 'in-net-worth', 'Net worth: a balance scale with a house and a wallet, beside a rising chart'),
    ('money/down-payment-calculator', 'it-anticipo', 'Down payment: a house, a piggy bank with a coin and a pie chart with a small slice'),
    ('money/rent-split-calculator', 'dk-fordeling-husleje', 'Rent split: three townhouses, a pie chart in three equal parts and three coins'),
    ('money/52-week-savings-challenge-calculator', 'in-savings-goal', '52-week savings challenge: a target with a dart in the centre, a piggy bank and a coin'),
    ('currency-converter', 'uk-currency', 'Currency converter: a coin, two arrows pointing opposite ways, banknotes and a globe'),
    # 주식
    ('stock-valuation-calculator', 'in-cagr', 'Stock valuation: a rising line chart, a magnifying glass and a stack of coins'),
    ('money/stock-calculator', 'us-capital-gains', 'Stock profit: a rising line chart with an up arrow, a receipt and coins'),
    ('money/cagr-calculator', 'sg-compound-interest', 'CAGR: a curve of gold coins growing larger as it rises'),
    ('money/dividend-yield-payout-calculator', 'us-dividend-tax', 'Dividend yield: a tree with coins on its branches, a receipt and two coins'),
    ('money/dca-vs-lump-sum-calculator', 'in-sip', 'Dollar-cost averaging: a calendar, coins dropping into a jar and a rising line chart'),
    ('money/what-if-i-had-invested-calculator', 'it-se-avessi-investito', 'What if I had invested: a rising chart, an hourglass and two coins'),
    ('money/bond-ytm-calculator', 'in-epf', 'Bond yield to maturity: a bank building, a bag and three growing stacks of coins'),
    ('money/portfolio-rebalancing-calculator', 'us-debt-to-income', 'Portfolio rebalancing: a balance scale beside a pie chart'),
    # 일·급여
    ('money/annual-income-calculator', 'us-hourly-to-salary', 'Annual income: a wall clock with an arrow pointing to a calendar'),
    ('money/net-to-gross-calculator', 'us-paycheck', 'Net to gross salary: an envelope with paper money, a pay stub and a calendar'),
    ('money/job-offer-comparison-calculator', 'au-casual-vs-permanent', 'Job offer comparison: a briefcase and a cup of coffee on either side of a balance scale'),
    ('money/future-salary-calculator', 'au-pay-rise', 'Future salary: rising steps, an arrow pointing up, a banknote and a coin'),
    ('money/price-in-work-hours-calculator', 'uk-salary-to-hourly', 'Price in work hours: a banknote, two arrows pointing opposite ways and a stopwatch'),
    ('money/salary-inflation-calculator', 'ie-inflation', 'Salary and inflation: a shopping trolley, balloons floating up and a chart with a rising line'),
    ('money/unpaid-work-calculator', 'uk-washing-line', 'Unpaid work at home: clothes pegged on a washing line, with the sun and a cloud'),
    ('money/lifetime-earnings-calculator', 'in-salary-hike', 'Lifetime earnings: an office bag, an up arrow, a banknote and a stack of coins'),
    # 한국 생활
    ('korea-salary-calculator', 'in-salary-in-hand', 'Korea take-home salary: a mobile phone with a banknote and coins, a wallet and a payslip'),
    ('korea-severance-pay-calculator', 'au-redundancy-pay', 'Korea severance pay: a cardboard box with a letter, an envelope and a stack of coins'),
    ('korea-pension-refund-calculator', 'id-gaji-korea', 'Korea pension refund: an airplane, a suitcase, a hard hat and a stack of coins'),
    ('korea-f-2-7-visa-points-calculator', 'uk-tax-code', 'F-2-7 visa points: a letter under a magnifying glass, an envelope and a key'),
    ('money/samsung-electronics-bonus-calculator', 'us-bonus-tax', 'Company bonus: a gift box with a ribbon, a receipt, paper money and a star'),
    ('convert/korean-weight-converter', 'in-unit-price', 'Traditional weights: a balance scale comparing two jars, beside a tag'),
    ('convert/korean-japanese-length-converter', 'tw-ping', 'Traditional lengths: a map, a set square and a pencil'),
    ('biz/korean-marketplace-seller-margin-calculator', 'ph-discount', 'Marketplace seller margin: a store with an awning, a price tag and a shopping cart'),
    # 사주·테스트
    ('iq-test', 'no-iq', 'IQ test: a stack of books, a glowing light bulb, an atom and a die'),
    ('chinese-zodiac-calculator', 'en-zodiac', 'Chinese zodiac: a wheel in twelve parts, a crescent moon, stars and a cloud'),
    ('2027-korean-horoscope', 'br-horoscopo-chines-2027', 'Korean horoscope 2027: a zodiac wheel between two paper lanterns and clouds'),
    ('korean-saju-calculator', 'en-saju', 'Korean saju: four pillars marked with the sun, the moon, water and fire'),
    ('mbti-compatibility', 'uk-carers-allowance', 'MBTI compatibility: a large heart, a person, a cup of tea and a calendar'),
    ('korean-name-generator', 'en-korean-name', 'Korean name: a paper scroll with a red seal, a writing brush and an ink pot'),
    ('personality-test', 'se-iq', 'Personality test: a light bulb, a sheet of answers, an atom and a die'),
    ('kpop-mbti-zodiac-compatibility', 'br-compatibilidade-kpop', 'K-pop compatibility: two hearts, a microphone and musical notes'),
    # 생활
    ('travel-budget-calculator', 'br-orcamento-viagem', 'Travel budget: a route map with a pin, an airplane and a wallet'),
    ('home/reading-challenge-calculator', 'en-reading', 'Reading challenge: an open book under three stars and a stack of books'),
    ('home/tv-series-duration-calculator', 'en-tv-series', 'TV series length: a television, a box of popcorn and a clock'),
    ('home/reading-speed-calculator', 'dk-ordtaeller', 'Reading speed: lines of text, a magnifying glass and a stack of books'),
    ('age-calculator', 'it-eta', 'Age: balloons, a gift and a calendar'),
    ('date-calculator', 'uk-days-between-dates', W),
    ('hours-calculator', 'dk-arbejdstimer', 'Hours worked: a clipboard with a list, a clock, a pencil and a cup of coffee'),
    ('christmas-countdown', 'br-dias-natal', 'Days until Christmas: a decorated tree, wrapped gifts and an hourglass'),
    ('electricity-cost-calculator', 'uk-electricity-cost', W),
    ('stopwatch', 'br-cronometro', 'Stopwatch: a large stopwatch, two arrows and a checkered flag'),
    ('word-counter', 'br-contador-palavras', 'Word counter: a page of text, a magnifying glass, a pencil and tally marks'),
    ('home/perfect-pizza-calculator', 'it-pizza', 'Pizza: a large and a small pizza beside a price tag'),
    ('home/coffee-ratio-calculator', 'it-caffe', 'Coffee ratio: a coffee pot, a steaming cup and two drops of water'),
    ('home/fuel-distance-calculator', 'uk-mileage-allowance', 'Fuel and distance: a car on the road, a route map and a stack of coins'),
    ('home/flooring-calculator', 'it-piastrelle', 'Flooring: square tiles, a set square and a ruler'),
    ('home/square-footage-calculator', 'in-land-area', 'Square footage: a map with a route and a location pin, beside a set square'),
    ('earthquake-map', 'ph-earthquake-map', W),
    ('aurora-forecast', 'ie-aurora', 'Northern Lights: ribbons of light in a starry night sky over dark hills'),
    # 건강
    ('health/meld-score-calculator', 'us-medicaid', 'MELD score: a stethoscope, a medical clipboard with a red cross and a shield'),
    ('bmi-calculator', 'tw-bmi', 'BMI: a person, a gauge, a heart and a pulse line'),
    ('health/sleep-calculator', 'en-sleep-cycle', 'Sleep cycles: a bed, an alarm clock, a crescent moon and a wave showing light and deep sleep'),
    ('life-expectancy-calculator', 'br-expectativa-vida', 'Life expectancy: a heart on a line and an hourglass'),
    ('health/bmr-calculator-all-formulas', 'it-bmi', 'BMR: a balance scale, a person and a drop of water'),
    ('health/ideal-weight-calculator', 'pl-bmi', 'Ideal weight: a balance scale and a person in front of mountains'),
    ('health/blood-pressure-category-calculator', 'mx-incapacidad-enfermedad', 'Blood pressure: a clipboard with a red cross, a capsule and a calendar'),
    ('health/cycling-ftp-calculator', 'dk-stopur', 'Cycling FTP: a large stopwatch and a cargo bike'),
    # 임신·아이
    ('pregnancy-due-date-calculator', 'dk-termin', 'Due date: a stroller, a calendar, a star and a crescent moon'),
    ('ovulation-calculator', 'br-ovulacao', 'Ovulation: a cycle ring with a flower and a calendar'),
    ('health/period-calculator', 'dk-aegloesning', 'Period: a calendar, two flowers and a heart'),
    ('health/height-percentile-calculator', 'no-vekstkurve', 'Height percentile: a growth chart, a ruler and a baby bottle'),
    ('health/baby-formula-calculator', 'it-percentili-neonato', 'Baby formula: a growth chart, a baby bottle and a ladder'),
    ('money/cost-of-having-a-baby-calculator', 'us-trump-account', 'Cost of having a baby: a stroller, a piggy bank and a curve of growing coins'),
    ('health/pregnancy-weight-gain-calculator', 'tr-dogum-tarihi', 'Pregnancy weight gain: a stroller, a calendar and a heart'),
    ('home/school-age-calculator', 'uk-free-childcare-hours', 'School age: a stroller, a clock, a pile of books and a star'),
    # 수학
    ('math/slope-calculator', 'en-slope', 'Slope: a line through two points on graph paper, a set square and a pencil'),
    ('math/exponential-growth-calculator', 'en-exponential-growth', 'Exponential growth: a curve that climbs faster and faster and rows of dots that double'),
    ('math/dice-probability-calculator', 'en-dice-probability', 'Dice probability: two dice and a bar chart'),
    ('percentage-calculator', 'dk-procent', 'Percentage: a calculator, a pie chart and a price tag'),
    ('fraction-calculator', 'it-frazioni', 'Fractions: a pizza, a pie chart and a pencil'),
    ('scientific-calculator', 'nz-exam-ncea-calculus', 'Scientific calculator: a page of written working, a set square, a graph and a calculator'),
    ('calculator', 'tw-calculator', 'Online calculator: a calculator, a mobile phone and a drink with a straw'),
    ('math/percentile-calculator', 'in-nta-percentile', 'Percentile: a bar chart, a target with a dart in the centre and a star'),
    ('math/area-calculator', 'in-jee-main-score', 'Area: a question sheet, a drawing compass and an atom symbol'),
    # 과학
    ('science/ohms-law-calculator', 'en-circuit', 'Ohm’s law: a circuit with a battery, a resistor and a glowing light bulb'),
    ('science/dilution-calculator', 'en-lab', 'Dilution: a flask of purple liquid and a rack of four test tubes'),
    ('science/sunrise-sunset-calculator', 'in-rahu-kaal', 'Sunrise and sunset: a large clock with the sun, a crescent moon and a star'),
    ('science/battery-life-calculator', 'uk-ev-charging', 'Battery life: an electric car, a charging plug, a clock and a lightning bolt'),
    ('science/earthquake-magnitude-energy-calculator', 'ca-earthquakes', 'Earthquake energy: a map with a pin, a seismograph line and mountains'),
    ('science/space-travel-time-calculator', 'in-nps', 'Space travel time: a rocket taking off from a cloud, a coin and an hourglass'),
    ('science/road-stopping-sight-distance-calculator', 'us-mileage', 'Stopping distance: a car on the road, a location pin and a sheet of notes'),
    ('science/atom-calculator', 'uk-exam-a-level-physics', 'Atom: an atom symbol, a lightning bolt, a magnifying glass and an answer sheet'),
    # IT
    ('tech/binary-calculator', 'en-code', 'Binary: a laptop, a window with lines of code and a pair of braces'),
    ('tech/random-password-generator', 'uk-national-insurance', 'Random password: a shield with a tick, a card and a person'),
    ('tech/cell-phone-plan-calculator', 'in-upi-qr', 'Cell phone plan: a square code, a mobile phone with a lightning bolt and a coin'),
    ('tech/unix-timestamp-converter', 'us-paycheck-2027', 'Unix timestamp: an open laptop, an envelope and a calendar with marked dates'),
    ('tech/battery-charge-time-calculator', 'no-strom', 'Battery charge time: a light bulb, a plug, a meter and a lightning bolt'),
    ('tech/storage-cost-calculator', 'us-self-employment-tax', 'Cloud storage cost: a laptop, a steaming mug, a receipt and a coin'),
    ('tech/bold-text-generator', 'it-conta-parole', 'Bold text: blocks of text, a magnifying glass and a stack of books'),
    ('tech/blink-free-photo-calculator', 'id-pas-foto', 'Group photo without blinks: two portrait photos, scissors and a card'),
    # 단위
    ('convert/all-in-one-unit-converter', 'en-units', 'Unit converter: a kitchen scale, a thermometer, a ruler and a drop of water'),
    ('convert/weight-converter', 'in-unit-price', 'Weight: a balance scale comparing two jars, beside a tag'),
    ('convert/land-area-converter', 'in-land-area', 'Land area: a map with a route and a location pin, beside a set square'),
    ('convert/carry-on-size-checker', 'nl-reisbudget', 'Carry-on size: a suitcase, an airplane, a route map and a coin'),
    ('convert/ring-size-converter', 'in-gold-jewellery', 'Ring size: a gold crown, a gold ring, a tag and a coin'),
    ('convert/mens-clothing-size-converter', 'uk-washing-line', 'Clothing sizes: clothes pegged on a washing line, with the sun and a cloud'),
    ('convert/mpg-to-l-100km-converter', 'nl-brandstofverbruik', 'MPG to L/100 km: a car on the road, a drop of fuel and a gauge'),
    ('convert/kwh-converter', 'dk-elforbrug', 'Kilowatt-hours: a washing machine, a plug, a meter and a lightning bolt'),
    # 게임·스포츠
    ('sports/win-percentage-calculator', 'en-sports', 'Win percentage: a trophy, a basketball and a stopwatch'),
    ('sports/dice-advantage-calculator', 'en-dice-probability', 'Dice advantage: two dice and a bar chart'),
    ('sports/average-triathlon-finishing-time-calculator', 'br-cronometro', 'Triathlon finishing time: a large stopwatch, two arrows and a checkered flag'),
    ('sports/bike-cadence-speed-calculator', 'dk-stopur', 'Bike cadence and speed: a large stopwatch and a cargo bike'),
    ('sports/moa-calculator', 'in-nta-percentile', 'Minute of angle: a target with a dart in the centre, a bar chart and a star'),
    ('sports/fantasy-points-calculator', 'ph-merit-scholarship-score', 'Fantasy football points: a ladder, a star, a plus sign and a rolled-up certificate'),
    ('sports/e-bike-range-calculator', 'uk-ev-charging', 'E-bike range: a charging plug, a clock, a lightning bolt and an electric car'),
    ('sports/round-robin-tournament-calculator', 'tr-final-notu', 'Tournament games: a mountain with a flag on top, a list and a pencil'),
    # 사업
    ('biz/margin-markup-calculator', 'in-discount', 'Margin and markup: a shopping trolley with goods, a price tag and a gift box'),
    ('biz/freelance-hourly-rate-calculator', 'uk-self-employed-tax', 'Freelance hourly rate: a laptop, a steaming mug, a receipt and a form'),
    ('biz/net-profit-margin-calculator', 'in-presumptive-tax', 'Net profit margin: a small shop with an awning, a calculator and a bill'),
    ('biz/dropshipping-margin-calculator', 'in-gst', 'Dropshipping margin: a delivery truck, a price tag, a bill and a coin'),
    ('biz/margin-and-vat-calculator', 'uk-vat', 'Margin and VAT: a till, a price tag, plus and minus signs and a receipt'),
    ('biz/business-valuation-calculator', 'uk-corporation-tax', 'Business valuation: office blocks, a pie chart and a stack of coins'),
    ('biz/marketing-roi-calculator', 'in-nta-percentile', 'Marketing ROI: a bar chart, a target with a dart in the centre and a star'),
    ('biz/meeting-cost-calculator', 'no-timeliste', 'Meeting cost: a time clock, a punch card and a cup of coffee'),
    # AI
    ('ai/ai-api-cost-comparison-calculator', 'en-ai-chip', 'AI API cost: a computer chip, a document and a stack of coins'),
    ('ai/chatgpt-vs-claude-plan-cost-calculator', 'ph-freelancer-tax', 'AI plan comparison: a laptop, a cup of coffee and a balance scale weighing two options'),
    ('ai/ai-text-to-tokens-estimator', 'dk-ordtaeller', 'Text to tokens: lines of text, a magnifying glass and a stack of books'),
    ('ai/ai-time-saved-value-calculator', 'se-timmar-decimal', 'Time saved by AI: an hourglass, an arrow and a calculator'),
    ('ai/ai-image-generation-cost-calculator', 'id-pas-foto', 'AI image cost: two portrait photos, scissors and a card'),
    ('ai/hire-vs-ai-tool-calculator', 'au-casual-vs-permanent', 'Hire or use an AI tool: a briefcase and a cup of coffee on either side of a balance scale'),
    ('ai/ai-subscription-break-even-calculator', 'us-hourly-to-salary', 'AI subscription break-even: a wall clock with an arrow pointing to a calendar'),
    ('ai/llm-api-cost-calculator', 'us-self-employment-tax', 'LLM API cost: a laptop, a steaming mug, a receipt and a coin'),
    # 성적
    ('home/grade-calculator', 'dk-karakter', 'Grade: a stack of books with a graduation cap, a bar chart and a star'),
    ('home/final-grade-calculator', 'tr-final-notu', 'Final grade: a mountain with a flag on top, a test paper and a pencil'),
    ('home/test-grade-calculator', 'se-provresultat', 'Test grade: a filled-in answer sheet, a pie chart and a pencil'),
    ('home/act-score-calculator', 'in-cuet-score', 'ACT score: a stack of books with a graduation cap and a filled-in answer sheet'),
    ('home/ielts-score-calculator', 'uk-exam-gcse-english', 'IELTS score: a lined page of writing with a pen, a pile of books and an ink pot'),
    ('home/pte-score-calculator', 'se-hogskoleprovet', 'PTE score: an answer sheet, a stopwatch and a graduation cap'),
    ('home/grade-curve-calculator', 'no-karakter', 'Grade curve: a stack of books, a bar chart and a graduation cap'),
    ('home/graduation-year-calculator', 'us-gpa', 'Graduation year: a stack of books with a graduation cap, three stars and a pencil'),
]
U = {}
for slug, img, alt in PIC:
    u = P(slug + '.html')
    assert u in PG, ('missing page for picture', u)
    U[u] = (img, alt)

# 엔진은 그림마다 설명 글을 하나만 가짐 → 설명이 다른 재사용 그림은 en-<이름>.webp 로 복사 (다른 나라 화면의 설명은 그대로)
CARDD = os.path.join(REPO, 'overlay', 'assets', 'cards')
cimg, calt, used = {}, {}, {}
for u, (img, alt) in U.items():
    if alt is None:
        cimg[u] = '/assets/cards/%s.webp' % img
        continue
    k = (img, alt)
    name = img if img.startswith('en-') and img not in used.values() else 'en-' + re.sub(r'(-calculator)?\.html$', '', u.split('/')[-1])
    used[k] = name
    if name != img:
        if name.startswith('en-') and name in ('en-volcano-map',):
            raise SystemExit('name clash ' + name)
        shutil.copyfile(os.path.join(CARDD, img + '.webp'), os.path.join(CARDD, name + '.webp'))
    cimg[u] = '/assets/cards/%s.webp' % name
    calt[u] = alt
assert len(set(cimg[u] for u in calt)) == len(calt), 'one picture file = one description'
os.makedirs(OUTC, exist_ok=True)
json.dump(cimg, open(os.path.join(OUTC, 'cards_en.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump(calt, open(os.path.join(OUTC, 'cards_alt_en.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

# ------------------------------------------------------------------ 많이 찾는 순서 (첫 화면·분야 앞쪽 카드 순서 — popular.json 다음)
FIRST = [P(x) for x in ('math/exponential-growth-calculator.html', 'math/dice-probability-calculator.html', 'loan-calculator.html', 'compound-interest-calculator.html',
                        'percentage-calculator.html', 'age-calculator.html', 'bmi-calculator.html', 'iq-test.html', 'chinese-zodiac-calculator.html')]
ORDER = FIRST + [u for u in U if u not in FIRST]


# ------------------------------------------------------------------ 바로가기 (공식 기관 첫 화면만)
WHO = ['World Health Organization', 'https://www.who.int/']
NIST = ['NIST — units & standards', 'https://www.nist.gov/']
BIPM = ['BIPM — SI units', 'https://www.bipm.org/']
WB = ['World Bank', 'https://www.worldbank.org/']
IMF = ['International Monetary Fund', 'https://www.imf.org/']
OECD = ['OECD', 'https://www.oecd.org/']
ILO = ['International Labour Organization', 'https://www.ilo.org/']
UNESCO = ['UNESCO', 'https://www.unesco.org/']
NASA = ['NASA', 'https://www.nasa.gov/']
IETF = ['IETF — internet standards', 'https://www.ietf.org/']
NPS = ['National Pension Service (NPS)', 'https://www.nps.or.kr/']
MOEL = ['Ministry of Employment and Labor', 'https://www.moel.go.kr/']
NTS = ['National Tax Service', 'https://www.nts.go.kr/']
HIK = ['HiKorea — visas & stay', 'https://www.hikorea.go.kr/']
ALLOWED = {x[1] for x in (WHO, NIST, BIPM, WB, IMF, OECD, ILO, UNESCO, NASA, IETF, NPS, MOEL, NTS, HIK)}
FMONEY = [['Economy & rates', [IMF, WB]], ['Taxes by country', [OECD]], ['Living in Korea', [NTS, NPS]]]
FSCI = [['Units & constants', [NIST, BIPM]], ['Space & Earth', [NASA]], ['Internet standards', [IETF]]]
D['folds_default'] = [['Health', [WHO]], ['Economy & rates', [IMF, WB]], ['Units & standards', [NIST, BIPM]]]


def cat(cid, slug, name, scope, desc, about, ex, subcats=(), folds=None, icon=None):
    return {'id': cid, 'slug': slug, 'name': name, 'icon': icon or 'ic-%s.svg' % cid, 'scope': scope, 'desc': desc, 'about': about, 'ex': ex,
            'subcats': [list(x) for x in subcats], 'examples': [], 'folds': folds or D['folds_default']}


D['categories'] = [
    cat('money', 'loans-investing-and-retirement', 'Loans, investing & retirement', 'local',
        'Loan payments, compound interest, mortgages, budgets, retirement and economics formulas.',
        'Money calculators that work in any currency: loan and mortgage payments, compound interest, budgets and emergency funds, paying off debt, retirement and FIRE, plus the formulas from economics class. Pages built on one country’s rules, such as the 401(k) or VA loans in the US, say so on the page.',
        'loan, budget',
        [['Loans & debt', 'loan|debt|apr|credit|payday|interest-(?:only|rate|cost)|overdraft'], ['Mortgage & rent', 'mortgage|rent|house|home-value|down-payment|escrow|ltv|real-estate|piti|28-36'],
         ['Savings & budget', 'saving|budget|emergency|sinking|compound|cd-ladder|net-worth'], ['Retirement & FIRE', 'retire|fire|401k|403b|annuity|roth|ira|longevity|coast'],
         ['Tax', 'tax|income-calculator|amt'], ['Economics', 'gdp|gini|unemployment|multiplier|okun|phillips|taylor|money-supply|reserve|mpc|mps|fisher'], ['Lottery', 'lottery|powerball|millions'], ['Cars', 'car-|lease']], FMONEY),
    cat('biz', 'business-and-side-income', 'Business & side income', 'local',
        'Margins, pricing, marketing ROI, freelancing rates, inventory and company finance.',
        'Calculators for running a business or a side hustle: margins and markups, what to charge as a freelancer, advertising costs and returns, online shop fees and shipping, inventory, and the ratios used to judge a company.',
        'margin, freelance rate',
        [['Margin & pricing', 'margin|markup|price|pricing|discount|break-even'], ['Freelance & services', 'freelance|rate-calculator|quote|fee|retainer|day-rate|billable'], ['Ads & marketing', 'cp[acmlv]|roas|roi|ctr|ad-|email|conversion|engagement|instagram|youtube|influencer|seo'],
         ['Online shops', 'shipping|cart|return|marketplace|dropship|coupon|order|3pl|packag'], ['Startups & SaaS', 'mrr|churn|cac|ltv|saas|burn-rate|dau|funnel|cohort|dilution|money'], ['Company finance', 'ebit|wacc|npv|irr|ratio|turnover|asset|earnings|goodwill|capital'],
         ['People & time', 'meeting|absence|attrition|recruit|labor|man-hours|time|on-call|bradford']], [['Economy & rates', [WB, IMF]], ['Work & pay', [ILO]], ['Taxes by country', [OECD]]]),
    cat('tools', 'everyday-tools', 'Everyday tools', 'local',
        'Age, dates, hours, travel, cooking, pets, home projects and household costs.',
        'Handy tools for daily life: your exact age, days between dates, hours worked, a travel budget, how long a book or TV series takes, recipes and portions, pet ages, materials for home projects and what your appliances cost to run.',
        'age, days, travel',
        [['Age & dates', 'age-calc|date|hours|time|christmas|easter|days|stopwatch'], ['Cooking & drinks', 'cake|bread|dough|coffee|rice|pizza|turkey|brine|steak|cocktail|oven|recipe|meat|yeast|egg|tea|wine|beer|butter|popcorn|roast'],
         ['Pets & animals', 'dog|cat-|horse|rabbit|goat|cow|pig|guinea|gestation|pet-'], ['Building & DIY', 'concrete|brick|roof|deck|fence|paint|floor|tile|wall|stair|lumber|gravel|rafter|drywall|plywood|mortar|siding|insulation'],
         ['Sewing & crafts', 'quilt|cross-stitch|curtain|skirt|clay|resin|picture-frame|hexagon'], ['Energy & running costs', 'cost|energy|solar|led-|power|heat|boiler'], ['Cars & trips', 'fuel|mpg|tire|drive|travel|car-|commute|carpool|flight'],
         ['Music', 'chord|bpm|music|guitar|semitone|key-sig|vocal|podcast'], ['Reading & media', 'read|word|tv-|series|speaking|netflix|youtube|social'], ['Garden', 'plant|seed|lawn|tree|pond|vegetable|mulch|grain']],
        [['Health', [WHO]], ['Units & standards', [NIST]], ['Earth & sky', [NASA]]]),
    cat('gw', 'work-and-salary', 'Work & salary', 'local',
        'Annual income, net to gross, comparing job offers and what a purchase costs in work hours.',
        'Work and pay calculators that work in any currency: turn an hourly wage into a yearly income, go from net to gross, compare two job offers, see whether your pay kept up with inflation and how many hours you work to buy something. For take-home pay after tax, open your own country from the list on the main page.',
        'annual income, raise',
        [['Income', 'income|net-to-gross|salary'], ['Compare offers', 'offer|average|gap|percentile'], ['Time & pay', 'hours|second|paycheck|unpaid|break|sabbatical']],
        [['Work & pay', [ILO]], ['Taxes by country', [OECD]], ['Economy & rates', [IMF]]]),
    cat('exam', 'exams-and-grades', 'Exams & grades', 'local',
        'Weighted grades, the score you need on the final, test percentages, and ACT, IELTS and PTE scores.',
        'Grade and score tools for students: your weighted grade, what you need on the final exam, the percentage and letter grade for a test, curving a class, and overall scores for the ACT, IELTS and PTE. These tools follow the scoring rules explained on each page and are not official results.',
        'final grade, IELTS',
        [['Class grades', 'grade'], ['Admission & language tests', 'act-|ielts|pte|acceptance'], ['Planning', 'graduation|learning']],
        [['Education', [UNESCO, OECD]], ['Living in Korea', [HIK]], ['Units & standards', [NIST]]]),
    cat('korea', 'living-in-korea', 'Living in Korea', 'local',
        'Take-home salary, severance pay, pension refund and visa points for people living and working in Korea.',
        'Tools in English for people living and working in South Korea: your take-home salary after the four social insurances and income tax, severance pay, the National Pension lump-sum refund when you leave, F-2-7 visa points, traditional units and everyday costs. Always confirm the result with the Korean agency in charge.',
        'salary, severance',
        [['Pay & severance', 'salary|severance|bonus|lifetime'], ['Visa & pension', 'visa|pension'], ['Money & stocks', 'dividend|deposit'], ['Shopping & phones', 'coupang|naver|phone|galaxy|ev-subsidy|marketplace'], ['Korean units & sizes', 'convert']],
        [['Work & pension', [MOEL, NPS]], ['Visas & stay', [HIK]], ['Tax', [NTS]]], icon='ic-korea.svg'),
    cat('fortune', 'korean-fortune-and-tests', 'Korean fortune & tests', 'local',
        'Saju, the Korean horoscope, the Chinese zodiac, Korean names, an IQ test and MBTI matches.',
        'Just for fun: your saju (the Four Pillars of Destiny), the 2027 Korean horoscope, your Chinese zodiac sign, a Korean name of your own, an IQ test with 120 questions, a personality test and MBTI or K-pop compatibility. Fortune readings are a cultural tradition, not a prediction, and the tests are not a diagnosis.',
        'saju, IQ, zodiac',
        [['Saju & zodiac', 'saju|zodiac|horoscope|lunar'], ['Tests', 'iq|personality'], ['Love & names', 'mbti|kpop|name|love']],
        [['Living in Korea', [HIK]], ['Health', [WHO]], ['Education', [UNESCO]]], icon='ic-fortune.svg'),
    cat('health', 'health-and-fitness', 'Health & fitness', 'common',
        'BMI, sleep cycles, calories, running, strength training and clinical scores.',
        'Health and fitness calculators: BMI, BMR and daily calories, when to go to bed, running pace, heart rate zones and strength training, plus clinical scores for health professionals with the formula shown. Results are for information only and don’t replace advice from your doctor.',
        'BMI, sleep, calories',
        [['Weight & body', 'bmi|weight|body|waist|bmr|tdee|fat|lean'], ['Food & drink', 'calorie|protein|water|caffeine|sugar|sodium|vitamin|macro|carb|alcohol|omega'], ['Sleep & habits', 'sleep|smok|sobriety|desk|noise|coffee'],
         ['Running & cycling', 'run|pace|race|vo2|cycling|heart-rate|steps|triath'], ['Strength', 'rep|wilks|dots|barbell|training|531|rpe|ffmi'], ['Clinical scores', 'score|index|risk|scale|criteria|rule'], ['Lab values', 'ratio|gap|gfr|creatin|serum|sodium|calcium|a1c|cholest|lipid']],
        [['Health', [WHO]], ['Food & nutrition', [WHO]], ['Units & standards', [NIST]]]),
    cat('baby', 'pregnancy-and-parenting', 'Pregnancy & parenting', 'common',
        'Due date, ovulation, growth percentiles, feeding and what a baby costs.',
        'Calculators for trying to conceive, pregnancy and the first years: due date, ovulation and period dates, growth percentiles, formula and milk amounts, and the cost of diapers and a new baby. Every pregnancy and child is different, so talk to your doctor or midwife about anything that worries you.',
        'due date, ovulation',
        [['Getting pregnant', 'ovulation|conception|fertility|period|luteal|implantation|pregnancy-test|birth-control'], ['During pregnancy', 'pregnan|due-date|fetal|fundal|crown|hcg|sac|bishop'], ['Baby & child growth', 'percentile|height|kids|adjusted|apgar|school'], ['Feeding & costs', 'formula|milk|breast|diaper|cost']],
        [['Health', [WHO]], ['Units & standards', [NIST]], ['Education', [UNESCO]]]),
    cat('math', 'math-and-statistics', 'Math & statistics', 'common',
        'Slope, percentages, fractions, exponential growth, probability, algebra, geometry and statistics.',
        'Math and statistics calculators that show the steps: slope and line equations, percentages and fractions, exponential growth and logarithms, probability with dice and cards, matrices, geometry, and tests and distributions for statistics class.',
        'slope, percentage',
        [['Everyday math', 'percent|fraction|average|ratio|rounding|proportion|long-'], ['Algebra', 'equation|polynomial|quadratic|factor|exponent|logarithm|radical|binomial|foil|inequal'], ['Lines & geometry', 'slope|line|triangle|circle|area|volume|angle|rectangle|cone|sphere|cylinder|polygon'],
         ['Probability & games', 'probab|dice|coin|lottery|odds|paradox|roulette'], ['Statistics', 'deviation|regression|test|distribution|confidence|sample|percentile|variance|mean|median|quartile|correlation'], ['Matrices & vectors', 'matrix|vector|eigen|determinant|decomposition|space'], ['Numbers', 'prime|gcd|lcm|roman|number|divis|fibonacci|modulo']], FSCI),
    cat('sci', 'science-and-engineering', 'Science & engineering', 'common',
        'Physics, chemistry, biology, electronics, weather, astronomy and engineering formulas.',
        'Science and engineering calculators with the formula and units shown: electricity and circuits, motion and forces, solutions and reactions, DNA and lab work, weather and climate, stars and planets, and mechanical, civil and chemical engineering.',
        'Ohm’s law, dilution',
        [['Electricity & electronics', 'volt|ohm|resist|capacit|current|circuit|led|transformer|rms|impedance|inductor|battery|wire|op-amp'], ['Motion & forces', 'force|motion|velocity|momentum|friction|torque|gravity|fall|projectile|accelerat|kinematics|spring'],
         ['Chemistry', 'molar|ph-|pka|buffer|dilution|acid|titration|mole|reaction|gas|equilibrium|chemical|bond'], ['Biology & lab', 'dna|cell|protein|allele|gene|punnett|mutation|enzyme|serial|bacterial'], ['Weather & Earth', 'wind|heat-index|rain|temperature|earthquake|dew|hurricane|humid|sunrise|lightning|aqi'],
         ['Space', 'planet|star|orbit|light-|moon|black-hole|space|hubble|rocket|solar|exoplanet'], ['Heat & energy', 'heat|thermal|energy|entropy|combustion|boiling'], ['Civil & fluids', 'flow|pipe|concrete|beam|pump|soil|water|manning|pressure|slope'], ['Machines & quality', 'gear|bolt|bearing|speed|piston|engine|chart|process|reliab|weibull']], FSCI),
    cat('tech', 'it-and-development', 'IT & development', 'common',
        'Binary, IP and subnets, passwords, hashes, text tools, storage, bandwidth and machine learning.',
        'Tools for developers, students and anyone who works with computers: binary and other number systems, subnets and bandwidth, passwords and hashes, text and font converters, photo and video sizes, algorithms and machine learning metrics. Nothing you type is sent to a server.',
        'binary, password',
        [['Text & fonts', 'text|case|font|letters|morse|wingdings|script|small-caps'], ['Encoding & numbers', 'binary|hex|base64|url-|ascii|unicode|bcd|gray|integer|float|parity|hamming'], ['Security', 'password|passphrase|hash|sha|hmac|cipher|rsa|jwt|cvss|bcrypt|certificate'],
         ['Networks', 'subnet|ip-|ipv6|bandwidth|latency|tcp|wifi|cidr|mtu|port|network|dhcp'], ['Storage & servers', 'raid|storage|ssd|server|iops|cache|backup|uptime|database'], ['Photo, video & sound', 'video|image|photo|frame|audio|time-lapse|headphone|render|drone'],
         ['Data & AI models', 'roc|score|entropy|loss|regression|matrix|neural|llm|learning|cosine'], ['Algorithms', 'big-o|graph|tree|search|sort|queue|theorem|knapsack|distance|tower'], ['Programs to install', 'download/']], FSCI),
    cat('conv', 'unit-converters-and-sizes', 'Unit converters & sizes', 'common',
        'Length, weight, area, energy, pressure, time zones, clothing and shoe sizes, paper and screens.',
        'Convert between metric and imperial units and look up size charts: weight, area, volume, pressure, energy and speed, clothing, shoe and ring sizes, paper and mattresses, luggage limits, screens, tools and materials.',
        'lb to kg, ring size',
        [['Everyday units', 'length|weight|area|volume|gallon|speed|cooking|feet|pound|inches'], ['Clothing & body', 'cloth|shoe|ring|bra|hat|glove|waist|belt'], ['Time & numbers', 'time|day|year|billion|million|crore|quantity'], ['Paper, photo & screens', 'paper|photo|screen|ppi|dpi|tv|aspect|camera|field|crop|book'],
         ['Energy & electricity', 'energy|power|kwh|btu|horsepower|volt|current|battery|capacit|mah'], ['Science units', 'pressure|viscosity|density|magnet|radi|torque|force|concentration|dose|lumin'], ['Travel & shipping', 'carry-on|liquid|container|pallet|volumetric'], ['Home & tools', 'mattress|bedding|pipe|screw|drill|lumber|sand|kitchen|needle|rebar']],
        [['Units & standards', [BIPM, NIST]], ['Space & Earth', [NASA]], ['Health', [WHO]]]),
    cat('games', 'games-and-sports', 'Games & sports', 'common',
        'Win percentage, batting and shooting stats, dice and card odds, race times and video games.',
        'Calculators for players and fans: win percentage and league math, baseball, basketball, cricket, golf and tennis stats, cycling and triathlon times, odds with dice and cards, and settings and drop rates for video games. Odds are math, not betting advice.',
        'win rate, odds',
        [['Ball sports', 'basket|batting|baseball|babip|woba|era-|football|soccer|volley|tennis|golf|bowling|cricket|run-rate|goal|dunk|stableford|fielding|stolen'], ['Racing & outdoors', 'bike|cycl|triath|race|split|boat|hull|fish|prop|wind|airspeed|altitude'], ['Dice, cards & odds', 'dice|dnd|card|poker|gacha|odds|drop-rate|streak|probab'],
         ['Video games', 'minecraft|kda|sensitiv|fov|among|cs-|crit|armor|exp-|rank|tick|cooldown|idle|enhance|nether'], ['Shooting & archery', 'bullet|recoil|arrow|draw-length|moa|twist|fpe'], ['Ratings & leagues', 'elo|glicko|win|magic|tournament|pythag|rating']], FSCI),
    cat('stock', 'stocks-and-etfs', 'Stocks & ETFs', 'common',
        'Stock profit, dividends, valuation, bonds, options, crypto and portfolio risk.',
        'Investing calculators for any market: profit on a trade, annual growth rate, dividends, valuation ratios and discounted cash flow, bond yields, options, crypto and the risk of a portfolio. These are formulas, not recommendations — investments can lose value.',
        'dividend, CAGR',
        [['Returns', 'cagr|return|profit|what-if|recovery|dca|holding|stock-calc'], ['Dividends', 'dividend|drip'], ['Valuation', 'valuation|cash-flow|ebitda|dupont|roic|earnings|market-cap|pvgo|nav'], ['Bonds', 'bond|coupon|yield|credit-spread'], ['Options & futures', 'option|black|futures|hedge|put-call|margin|forward|warrant'], ['Risk', 'beta|sharpe|sortino|risk|alpha|ratio|drawdown|kelly'], ['Crypto', 'crypto|bitcoin|impermanent|funding|grid']], FMONEY),
    cat('ai', 'ai-and-business', 'AI & business', 'common',
        'What AI tools and APIs cost, how much time they save and when they pay off.',
        'Calculators for using AI at work: API prices per token, subscription plans compared, image, video and voice costs, the hardware to run a model yourself, and how much time and money a tool saves. Prices change often, so check the date and the provider’s own price page.',
        'API cost, tokens',
        [['API prices', 'api|token|llm|caching|rag'], ['Plans & subscriptions', 'plan|subscription|license'], ['Content', 'image|video|content|speech|transcription|translation|ad-copy'], ['Savings & ROI', 'roi|time|savings|payback|break-even|revenue|hire|fte'], ['Hardware', 'gpu|vram|local|servers|energy']], FSCI),
]
SGI = json.load(open(os.path.join(HERE, 'sg.json'), encoding='utf-8'))
for c in D['categories']:
    if c['icon'] == 'ic-%s.svg' % c['id']:
        c['icon'] = next((x['icon'] for x in SGI['categories'] if x['id'] == c['id']), c['icon'])
CN = {c['id']: c for c in D['categories']}

# ------------------------------------------------------------------ 첫 화면 묶음 (검색에 열린 쪽만 — 사주·수면은 의뢰에 이름이 있어 주제 탭에만)
SD = 'What people are checking right now'
D['seasons'] = [
    {'months': [12], 'title': 'Christmas & New Year', 'sd': SD,
     'items': [P('christmas-countdown.html'), P('2027-korean-horoscope.html'), P('money/budget-calculator.html'), P('loan-calculator.html')]},
    {'months': [1, 2], 'title': 'New year, new budget', 'sd': SD,
     'items': [P('money/budget-calculator.html'), P('money/52-week-savings-challenge-calculator.html'), P('loan-calculator.html'), P('money/debt-consolidation-calculator.html')]},
    {'months': [3, 4, 5], 'title': 'Moving & home projects', 'sd': SD,
     'items': [P('money/down-payment-calculator.html'), P('money/rent-split-calculator.html'), P('home/square-footage-calculator.html'), P('home/flooring-calculator.html')]},
    {'months': [6, 7, 8], 'title': 'Vacation season', 'sd': SD,
     'items': [P('travel-budget-calculator.html'), P('convert/carry-on-size-checker.html'), P('home/fuel-distance-calculator.html'), P('date-calculator.html')]},
    {'months': [9, 10, 11], 'title': 'Back to school', 'sd': SD,
     'items': [P('home/final-grade-calculator.html'), P('home/test-grade-calculator.html'), P('math/slope-calculator.html'), P('home/reading-challenge-calculator.html')]},
]
D['pick'] = None  # 객관식 답안지 그림이 붙은 띠 — 공개 시험이 없어 안 씀
D['topics'] = [
    {'name': 'Math homework', 'icon': 'ic-math.svg', 'items': [P('math/slope-calculator.html'), P('math/exponential-growth-calculator.html'), P('math/dice-probability-calculator.html'), P('percentage-calculator.html')]},
    {'name': 'Borrow & save', 'icon': 'ic-money.svg', 'items': [P('loan-calculator.html'), P('compound-interest-calculator.html'), P('money/budget-calculator.html'), P('money/debt-consolidation-calculator.html')]},
    {'name': 'Your health', 'icon': 'ic-health.svg', 'items': [P('bmi-calculator.html'), P('health/sleep-calculator.html'), P('health/bmr-calculator-all-formulas.html'), P('life-expectancy-calculator.html')]},
    {'name': 'Dates & trips', 'icon': 'ic-tools.svg', 'items': [P('age-calculator.html'), P('date-calculator.html'), P('hours-calculator.html'), P('travel-budget-calculator.html')]},
    {'name': 'Fortune & tests', 'icon': 'ic-fortune.svg', 'items': [P('korean-saju-calculator.html'), P('chinese-zodiac-calculator.html'), P('iq-test.html'), P('mbti-compatibility.html')]},
    {'name': 'Living in Korea', 'icon': 'ic-korea.svg', 'items': [P('korea-salary-calculator.html'), P('korea-severance-pay-calculator.html'), P('korea-pension-refund-calculator.html'), P('korea-f-2-7-visa-points-calculator.html')]},
]
FL = lambda t, *xs: {'title': t, 'items': [P(x + '.html') for x in xs]}  # noqa
D['flows'] = [
    FL('Working in Korea', 'korea-salary-calculator', 'korea-severance-pay-calculator', 'korea-pension-refund-calculator', 'korea-f-2-7-visa-points-calculator'),
    FL('Korean fortune', 'korean-saju-calculator', '2027-korean-horoscope', 'chinese-zodiac-calculator'),
    FL('Tests for fun', 'iq-test', 'personality-test', 'mbti-compatibility', 'kpop-mbti-zodiac-compatibility', 'korean-name-generator'),
    FL('Borrowing', 'loan-calculator', 'money/apr-calculator', 'money/debt-consolidation-calculator'),
    FL('Buying a home', 'money/down-payment-calculator', 'money/biweekly-mortgage-calculator', 'money/mortgage-points-calculator'),
    FL('Growing your savings', 'compound-interest-calculator', 'money/emergency-fund-calculator', 'money/fire-number-calculator'),
    FL('Taking control of money', 'money/budget-calculator', 'money/net-worth-calculator', 'money/52-week-savings-challenge-calculator'),
    FL('Lines & graphs', 'math/slope-calculator', 'math/line-equation-calculator', 'math/distance-midpoint-calculator'),
    FL('Growth', 'math/exponential-growth-calculator', 'math/doubling-time-calculator', 'math/exponential-function-calculator'),
    FL('Probability', 'math/dice-probability-calculator', 'math/probability-calculator', 'math/expected-value-calculator'),
    FL('Everyday math', 'percentage-calculator', 'math/percent-difference-calculator', 'fraction-calculator'),
    FL('Healthy weight', 'bmi-calculator', 'health/bmr-calculator-all-formulas', 'health/tdee-calculator', 'health/ideal-weight-calculator'),
    FL('Better sleep', 'health/sleep-calculator', 'health/sleep-debt-calculator', 'health/caffeine-dose-calculator'),
    FL('Pregnancy', 'ovulation-calculator', 'pregnancy-due-date-calculator', 'health/pregnancy-weight-gain-calculator', 'money/cost-of-having-a-baby-calculator'),
    FL('Dates & hours', 'age-calculator', 'date-calculator', 'hours-calculator'),
    FL('Planning a trip', 'travel-budget-calculator', 'convert/carry-on-size-checker', 'home/fuel-distance-calculator'),
    FL('Books & series', 'home/reading-challenge-calculator', 'home/reading-speed-calculator', 'home/tv-series-duration-calculator'),
    FL('Grades', 'home/grade-calculator', 'home/final-grade-calculator', 'home/test-grade-calculator'),
    FL('Freelancing', 'biz/freelance-hourly-rate-calculator', 'biz/day-rate-calculator', 'biz/net-profit-margin-calculator'),
]

# ------------------------------------------------------------------ 화면 글자
S = copy.deepcopy(US['s'])
S.update({
    'search_main_ph': 'Try: loan, slope, BMI, saju',
    'main_h1_html': 'Free <em>Online Calculators</em>',
    'main_lead': 'Money, math, health, science and everyday life — in any currency, plus tools for living in Korea. Free, no sign-up, works on your phone.',
    'mo_f1a': 'Loan amount', 'mo_f1a_v': 25000, 'mo_f1b': 'Start year',
    'cnt_year': 'updated as new rules come out',
    'cat_year': 'updated as new rules come out',
    'about': 'Free calculators for anywhere in the world. General tools show the formula and work in any currency or unit; pages built on one country’s rules say which country and link to the official source. The math runs on your device, and there’s no sign-up. For pay and tax where you live, pick your country in the list below.',
    'sec_cat_sd': 'All 16 categories',
    'cat_n_forms': ['calculator', 'calculators'], 'cnt_calcs_forms': ['calculator', 'calculators'],
    'en_more': 'See the classic A–Z page for this topic →', 'en_only': 'Calculators for this topic:', 'en_lbl': 'see list',
    'news_tabs': {'news': 'News', 'dates': 'Dates', 'notices': 'Updates'},
    'faq': [
        ['Are the calculators free?', 'Yes. Every calculator is free and there’s no sign-up.'],
        ['Are my numbers sent anywhere?', 'No. The math runs in your own browser.'],
        ['Which currency do the money calculators use?', 'Most of them work in any currency — enter your amounts and read the result in the same one. Pages built on one country’s rules, such as the Korea salary calculator, say so.'],
        ['Where can I find calculators for my own country?', 'Open the main page and scroll to “Calculators by country”. There you’ll find pay, tax and benefit calculators in the local language.'],
        ['Can I use the result as an official figure?', 'No. Results are estimates for planning, not medical, tax, legal or financial advice. Check with the official agency or a qualified professional.'],
        ['How do I save a calculator?', 'Tap ☆ Save. It shows up under “My saved calculators” on this device.'],
        ['I found a mistake. How do I report it?', 'Use the “Report an error” page linked at the bottom of every page. We fix mistakes as fast as we can.'],
    ],
})
S['share_names'] = {'whatsapp': 'WhatsApp', 'facebook': 'Facebook', 'x': 'X', 'email': 'Email', 'telegram': 'Telegram', 'copy': 'Copy link', 'fav': '☆ Save', 'instagram': 'Instagram', 'sms': 'Text'}
D['s'] = S

# ------------------------------------------------------------------ 원본 첫 화면에 넣는 세 묶음 (src_sub)
esc = lambda x: html.escape(x, quote=True)  # noqa
OPEN = [u for u in PG if not PG[u]['noindex']]
a_ = lambda u, n=None: '<a href="%s">%s</a>' % (esc(u), esc(n or LABEL[u]))  # noqa
byc = {}
for u in ORDER:
    byc.setdefault(CAT[u], []).append(u)
# (1) 순위 — 분야 표시는 overrides·rules 가 정하므로 묶음 이름은 뜻이 없음
rank = ''.join('<section class="hlu-p" id="hlu-p-%s">%s</section>' % (CAT[u], a_(u)) for u in ORDER)
# (2) 전체 목록: 예전 첫 화면 탭(분야마다 40개)에 걸려 있던 링크를 잃지 않게 분야마다 앞의 40개 + 분야 쪽 링크
hub = open(os.path.join(SITE, 'en/index.html'), encoding='utf-8').read()
old = [u for s in re.findall(r'<section class="hlu-p" id="hlu-p-[a-z]+"(.*?)</section>', hub, re.S) for u in re.findall(r'<a href="(/[^"]*)"', s)]
OLDID = {'money': ['money', 'tax', 'estate', 'save', 'car'], 'korea': ['benefits']}
EXTRA = {'games': [['/games/', 'Daily games'], ['/games/moneyguessr/', 'MoneyGuessr: guess the price'], ['/games/timetap/', 'TimeTap: tap the year']]}
fam = []
for c in D['categories']:
    us = [u for u in byc.get(c['id'], []) if u in OPEN]
    us += [u for u in old if u in PG and CAT[u] == c['id'] and u not in us and u in OPEN]
    li = ''.join('<li>%s</li>' % a_(u) for u in us) + ''.join('<li>%s</li>' % a_(u, n) for u, n in EXTRA.get(c['id'], []))
    li += '<li><a href="/en/category/%s.html"><b>See all →</b></a></li>' % c['slug']
    ids = ''.join('<i id="hlu-p-%s"></i>' % i for i in OLDID.get(c['id'], [c['id']]))
    fam.append('<details class="hf-fam"><summary><img src="/assets/art/%s" alt="" width="24" height="24" loading="lazy"><b class="hf-n">%s%s</b><span>%d</span></summary><ul>%s</ul></details>' % (
        c['icon'], ids, esc(c['name']), sum(1 for u in PG if CAT[u] == c['id']), li))
# 다른 나라 정부 지원 안내 — 예전 '전체 목록'에 있던 링크
ben = [[u, NAME.get(u)] for u in old if u.endswith('/benefits/') and not u.startswith('/en/')]
fam.append('<details class="hf-fam"><summary><img src="/assets/art/ic-benefit.svg" alt="" width="24" height="24" loading="lazy"><b class="hf-n">Government benefits by country</b><span>%d</span></summary><ul>%s</ul></details>' % (
    len(ben), ''.join('<li>%s</li>' % a_(u, n) for u, n in ben)))
allsec = '<section class="hlu-all" id="all-calculators"><h2>All calculators</h2><div class="hf-wrap">%s</div></section>' % ''.join(fam)
# (3) 다른 나라: 폴더 → 영어 나라 이름 + 국기 (폴더가 있는 나라만)
CTY = [('Asia & Pacific', [('ko', '🇰🇷', 'South Korea'), ('jp', '🇯🇵', 'Japan'), ('zh', '🇨🇳', 'China'), ('tw', '🇹🇼', 'Taiwan'), ('hk', '🇭🇰', 'Hong Kong'), ('in', '🇮🇳', 'India'), ('hi', '🇮🇳', 'India (Hindi)'), ('id', '🇮🇩', 'Indonesia'),
                           ('ph', '🇵🇭', 'Philippines'), ('vn', '🇻🇳', 'Vietnam'), ('my', '🇲🇾', 'Malaysia'), ('sg', '🇸🇬', 'Singapore'), ('au', '🇦🇺', 'Australia'), ('nz', '🇳🇿', 'New Zealand')]),
       ('Americas', [('us', '🇺🇸', 'United States'), ('ca', '🇨🇦', 'Canada'), ('mx', '🇲🇽', 'Mexico'), ('br', '🇧🇷', 'Brazil'), ('arg', '🇦🇷', 'Argentina'), ('co', '🇨🇴', 'Colombia'), ('cl', '🇨🇱', 'Chile'), ('pe', '🇵🇪', 'Peru')]),
       ('Europe', [('uk', '🇬🇧', 'United Kingdom'), ('ie', '🇮🇪', 'Ireland'), ('de', '🇩🇪', 'Germany'), ('at', '🇦🇹', 'Austria'), ('ch', '🇨🇭', 'Switzerland'), ('fr', '🇫🇷', 'France'), ('be', '🇧🇪', 'Belgium'), ('es', '🇪🇸', 'Spain'), ('pt', '🇵🇹', 'Portugal'),
                   ('it', '🇮🇹', 'Italy'), ('nl', '🇳🇱', 'Netherlands'), ('pl', '🇵🇱', 'Poland'), ('se', '🇸🇪', 'Sweden'), ('no', '🇳🇴', 'Norway'), ('dk', '🇩🇰', 'Denmark'), ('ru', '🇷🇺', 'Russia'), ('tr', '🇹🇷', 'Turkey')]),
       ('Middle East & Africa', [('ar', '🇸🇦', 'Saudi Arabia'), ('ae', '🇦🇪', 'United Arab Emirates'), ('eg', '🇪🇬', 'Egypt'), ('ng', '🇳🇬', 'Nigeria'), ('za', '🇿🇦', 'South Africa')])]
cs = []
for reg, xs in CTY:
    for cc, _, _ in xs:
        assert os.path.exists(os.path.join(SITE, cc, 'index.html')), ('no country', cc)
    cs.append('<details class="hf-fam hf-cty"%s><summary><b class="hf-n">%s</b><span>%d</span></summary><ul>%s</ul></details>' % (
        ' open' if reg == 'Asia & Pacific' else '', esc(reg), len(xs), ''.join('<li><a href="%s">%s %s</a></li>' % ('/' if cc == 'us' else '/%s/' % cc, fl, esc(n)) for cc, fl, n in xs)))
ctysec = '<section class="card" id="countries"><h2>Calculators by country</h2><p>Pay, tax and benefits with local rules, in the local language.</p><div class="hf-wrap">%s</div></section>' % ''.join(cs)

A1 = '<main class="wrap hlu" id="hlu"'
A2 = '<section class="hlu-all" id="all-calculators"><h2>All calculators</h2>'
assert hub.count(A1) == 1 and hub.count(A2) == 1, 'hub anchors changed'
D['src_sub'] = {
    '/en/': [[A1, rank + A1], [A2, allsec + ctysec + '<section class="hlu-old">']],
    # 이 쪽만 머리글에 꾸밈 style 이 있어 엔진이 못 찾음
    P('christmas-countdown.html'): [['<div class="brandbar" style="position:relative;z-index:1">', '<div class="brandbar">']],
}

# 원본에 있던 흠: 크리스마스 쪽 'days until Christmas' 글자가 흰 바탕에 흰색, 프로그램 쪽 첫 줄에 한국어 링크 글자
DL = [u for u in PG if u.startswith('/en/download/')]
D['page_sub'] = {P('christmas-countdown.html'): [['</head>', '<style>#headline{color:#312e81!important}</style></head>']]}
for u in DL:
    D['page_sub'][u] = [['<p class="rd-tp">Free programs · Hong Life Calculators · 한국어</p>', '<p class="rd-tp">Free programs · Hong Life Calculators</p>']]
    D['cards'][u] = {'sub': 'Free program for your computer. No sign-up.'}

# ------------------------------------------------------------------ 검사
for c in D['categories']:
    for _, links in c['folds']:
        for _, u in links:
            assert u in ALLOWED, u
for u in [x for s in D['seasons'] for x in s['items']] + [x for t in D['topics'] for x in t['items']] + [x for f in D['flows'] for x in f['items']]:
    assert u in PG, ('missing page', u)
for u in [x for s in D['seasons'] for x in s['items']]:
    assert not PG[u]['noindex'] and u in cimg, ('season page closed to search or without picture', u)
for u in FIRST:
    assert not PG[u]['noindex'], u
for c in D['categories']:
    assert os.path.exists(os.path.join(REPO, 'overlay/assets/art', c['icon'])) or os.path.exists(os.path.join(SITE, 'assets/art', c['icon'])), c['icon']
    n8 = byc.get(c['id'], [])
    assert len(n8) >= 8, ('need 8 pictures', c['id'], len(n8))
assert set(D['bar'] + D['g12']) == set(CN) and len(CN) == 16
miss = [k for k in US['s'] if k not in S]
assert not miss, miss
chk = {k: v for k, v in D.items() if k not in ('src_sub', 'page_sub', '_note', 'overrides', 'label_names')}
blob = json.dumps(chk, ensure_ascii=False)
assert not re.search(r'[\uac00-\ud7a3]', blob), 'Korean text'
txt = re.sub(r'ic-[a-z]+\.svg|https?://[^\s"]+|/en/[^\s"]+', ' ', json.dumps([S, D['seasons'], D['topics'], D['flows'], [(c['name'], c['desc'], c['about']) for c in D['categories']]], ensure_ascii=False))
for w in ('IRS', 'paycheck,', 'Social Security', 'HMRC', 'calculadora', 'gabarito', '$', '₱', 'Philippine'):
    assert w not in txt, ('country word', w)
out = os.path.join(HERE, 'en.json')
json.dump(D, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, os.path.getsize(out), 'pages', len(PG), 'overrides', len(D['overrides']), 'labels', len(D['label_names']), 'pictures', len(cimg), 'copied', len(calt))
print('noindex among pictures:', [u for u in U if PG[u]['noindex']])
print({c: sum(1 for u in PG if CAT[u] == c) for c in CN})
