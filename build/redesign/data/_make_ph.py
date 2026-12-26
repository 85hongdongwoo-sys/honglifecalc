"""필리핀(/ph/) 나라 데이터 만들기 (2026-12-24) — 미국 파일(us.json, 미국식 철자 영어 틀)의 화면 글자와 싱가포르 파일(sg.json)의 키 구조를 읽고
필리핀 영어(en-PH, 미국식 철자 + 필리핀 낱말: 13th month pay, SSS, PhilHealth, Pag-IBIG, BIR, TRAIN law, withholding tax)로 바꿔 ph.json 을 씀.
고칠 때 이 파일을 고쳐 다시 돌리면 됨:  python3 build/redesign/data/_make_ph.py
- /ph/ 폴더 88쪽(첫 화면 제외)은 모두 영어(en-PH 87, en 1 = GWA 쪽 → lang_fix). 필리핀어(fil/tl) 쪽은 사이트에 없음 → 섞을 것 없음.
- 시험: 변호사 시험(Bar)은 대법원이 문제지를 공개(모범답안 없음) → 글쓰기 창으로 공개(ready.json link). CSE(CSC)·LET(PRC)는 문제·정답 비공개 → '준비 중'.
끝에서 검사: 한글·영국식 철자(colour, centre, programme, maths, licence…)·다른 나라 낱말(IRS, 401(k), CPF, IRAS, HMRC, KiwiSaver…)·포르투갈어 틀 글자·
공식 기관 주소가 지정 목록 밖이거나 첫 화면이 아닌 것이 남으면 멈춤."""
import copy, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
US = json.load(open(os.path.join(HERE, 'us.json'), encoding='utf-8'))
SG = json.load(open(os.path.join(HERE, 'sg.json'), encoding='utf-8'))
D = {}

D.update({
    'cc': 'ph', 'lang': 'en-PH', 'country': 'Philippines', 'flag': '🇵🇭', 'site_name': 'Hong Life Calculators',
    'year': 2026, 'next_year': 2027, 'num_locale': 'en-PH',
    '_note': '필리핀 영어(/ph/, 미국식 철자). 만드는 스크립트: data/_make_ph.py',
    'cat_dir': 'category', 'exam_dir': 'exams', 'notices_slug': 'updates.html', 'faq_slug': 'faq.html',
    'thousands_sep': ',',  # ₱25,000
    'date_order': 'md',    # 필리핀은 월/일 (12/24/2026)
    'bar': ['gw', 'tax', 'benefits', 'estate', 'save', 'money', 'car', 'tools', 'exam'],
    'g12': ['stock', 'health', 'baby', 'math', 'sci', 'tech', 'conv', 'games', 'ai'],
    'en_hubs': {'stock': '/en/money/', 'health': '/en/health/', 'baby': '/en/health/', 'math': '/en/math/', 'sci': '/en/science/',
                'tech': '/en/tech/', 'conv': '/en/convert/', 'games': '/en/sports/', 'ai': '/en/ai/', 'biz': '/en/biz/', 'tools': '/en/home/'},
    # 필리핀에서 많이 쓰는 순서: 페이스북·메신저 먼저, 그다음 바이버·왓츠앱·X·링크 복사 (지시대로)
    'share': ['facebook', 'messenger', 'viber', 'whatsapp', 'x', 'copy'],
    'visitors_api': None,
    'news': [],
    'medical_cats': ['health', 'baby'],
    'medical_note': 'For information only — not medical advice. Please talk to your doctor or another health professional.',
    'legal_cats': ['gw', 'tax', 'benefits', 'estate', 'save', 'stock', 'money', 'car', 'biz'],
    'legal_note': 'Estimates for planning only — not tax, legal or financial advice. Rates and rules change, so check with the BIR, SSS, PhilHealth or Pag-IBIG Fund, or ask a licensed accountant or lawyer.',
    'lang_fix': {'/ph/gwa-calculator.html': 'en-PH'},  # 본문은 필리핀(GWA) 내용인데 원래 언어 표시가 en
})

# ------------------------------------------------------------------ 분야 넣기 (/ph/ 88쪽 전부 직접 — 첫 화면 탭이 출산 수당을 '임신·아이', 프리랜서 세금을 '사업'에 두어서 덮어씀)
P = lambda f: '/ph/%s' % f  # noqa
D['rules'] = [['/ph/13th-month-pay/', 'gw'], ['/ph/take-home-pay/', 'gw'], ['/ph/final-pay/', 'gw'], ['/ph/overtime-holiday-pay/', 'gw'],
              ['/ph/vat/', 'tax'], ['/ph/freelancer-income-tax/', 'tax'], ['/ph/benefits/', 'benefits'], ['/ph/sss-maternity-benefit/', 'benefits'],
              ['/ph/pag-ibig-housing-loan/', 'estate'], ['/ph/exams/', 'exam']]
# '예시'(금액별 표·풀이 안내) — 분야 'Tables & guides' 탭. 끝이 / 인 13th month pay 첫 쪽은 엔진이 예시로 안 봄
D['example_prefixes'] = ['/ph/13th-month-pay/', '/ph/take-home-pay/', '/ph/final-pay/', '/ph/overtime-holiday-pay/', '/ph/vat/',
                         '/ph/freelancer-income-tax/', '/ph/sss-maternity-benefit/', '/ph/pag-ibig-housing-loan/']
OV = {
    'gw': ['13th-month-pay/', 'salary-take-home-pay-calculator.html', 'final-pay-calculator.html', 'overtime-holiday-pay-calculator.html',
           'take-home-pay/sss-philhealth-pagibig-contribution-table-2026.html'],
    'tax': ['vat-calculator.html', 'freelancer-income-tax-calculator.html', 'estate-tax-calculator.html', 'donors-tax-calculator.html',
            'freelancer-income-tax/8-percent-tax-on-500000-gross-receipts.html', 'freelancer-income-tax/8-percent-vs-osd-vs-itemized-deductions.html',
            'freelancer-income-tax/how-to-avail-8-percent-income-tax-rate.html', 'freelancer-income-tax/mixed-income-earner-8-percent-tax.html'],
    'benefits': ['benefits/', 'sss-retirement-pension-calculator.html', 'sss-maternity-benefit-calculator.html', 'sss-unemployment-benefit-calculator.html',
                 'sss-maternity-benefit/maternity-leave-salary-differential.html', 'sss-maternity-benefit/sss-maternity-benefit-15000-salary.html',
                 'sss-maternity-benefit/sss-maternity-benefit-maximum-70000.html', 'sss-maternity-benefit/sss-maternity-benefit-miscarriage-60-days.html'],
    'estate': ['pag-ibig-housing-loan-calculator.html'],
    'save': ['savings-goal-calculator.html', 'emergency-fund-calculator.html'],
    'stock': ['compound-interest-calculator.html'],
    'money': ['loan-amortization-calculator.html', 'debt-payoff-calculator.html', '50-30-20-budget-calculator.html', 'inflation-calculator.html',
              'currency-converter.html', 'discount-calculator.html'],
    'car': ['car-excise-tax-calculator.html', 'fuel-cost-calculator.html'],
    'tools': ['public-holidays-2027.html', 'electricity-cost-calculator.html', 'earthquake-map.html'],
    'exam': ['gwa-calculator.html', 'shs-general-average-calculator.html', 'merit-scholarship-score-calculator.html', 'merit-scholarship-benefits-calculator.html'],
}
D['overrides'] = {P(f): cid for cid, fs in OV.items() for f in fs}
D['exclude'] = []  # /ph/ 안에 다른 언어·다른 나라 쪽 없음 (88쪽 모두 훑음: 페소 금액, 필리핀 기관)

# 카드·목록에 보일 짧은 이름 ('Calculator' 낱말 없이, 필리핀에서 실제로 찾는 짧은 말)
D['label_names'] = {
    P('13th-month-pay/'): '13th month pay (tax-free up to ₱90,000)',
    P('salary-take-home-pay-calculator.html'): 'Take-home pay & withholding tax',
    P('final-pay-calculator.html'): 'Final pay & separation pay',
    P('overtime-holiday-pay-calculator.html'): 'Overtime, holiday & night diff pay',
    P('take-home-pay/sss-philhealth-pagibig-contribution-table-2026.html'): 'SSS, PhilHealth & Pag-IBIG table 2026',
    P('vat-calculator.html'): 'VAT 12% & senior/PWD discount',
    P('freelancer-income-tax-calculator.html'): 'Freelancer tax: 8% or graduated?',
    P('estate-tax-calculator.html'): 'Estate tax',
    P('donors-tax-calculator.html'): 'Donor’s tax',
    P('benefits/'): 'Government benefits & programs',
    P('sss-retirement-pension-calculator.html'): 'SSS retirement pension',
    P('sss-maternity-benefit-calculator.html'): 'SSS maternity benefit',
    P('sss-unemployment-benefit-calculator.html'): 'SSS unemployment benefit',
    P('pag-ibig-housing-loan-calculator.html'): 'Pag-IBIG housing loan',
    P('savings-goal-calculator.html'): 'Savings goal',
    P('emergency-fund-calculator.html'): 'Emergency fund',
    P('compound-interest-calculator.html'): 'Compound interest',
    P('loan-amortization-calculator.html'): 'Loan amortization schedule',
    P('debt-payoff-calculator.html'): 'Debt payoff',
    P('50-30-20-budget-calculator.html'): '50/30/20 budget',
    P('inflation-calculator.html'): 'Inflation',
    P('currency-converter.html'): 'Peso exchange rates',
    P('discount-calculator.html'): 'Sale price & discounts',
    P('car-excise-tax-calculator.html'): 'Car excise tax',
    P('fuel-cost-calculator.html'): 'Fuel cost per trip',
    P('public-holidays-2027.html'): 'Public holidays 2027',
    P('electricity-cost-calculator.html'): 'Electricity cost per appliance',
    P('earthquake-map.html'): 'Earthquakes near me (live map)',
    P('gwa-calculator.html'): 'GWA (general weighted average)',
    P('shs-general-average-calculator.html'): 'SHS general average',
    P('merit-scholarship-score-calculator.html'): 'Merit scholarship score (BPMSP)',
    P('merit-scholarship-benefits-calculator.html'): 'Merit scholarship benefits',
}
# 옛 쪽의 영국식 철자 몇 곳 → 필리핀(미국식) 철자 (보이는 글자만, 원본 파일은 빌드 때 바뀜)
D['src_sub'] = {
    # 첫 화면 꼬리말의 상대 주소 → 새 분야·시험 쪽(/ph/category/…)에 같은 꼬리말이 붙으면 깨지므로 절대 주소로 (같은 곳)
    '/ph/': [['<footer><a href="13th-month-pay/">', '<footer><a href="/ph/13th-month-pay/">']],
    P('13th-month-pay/13th-month-pay-for-90000-salary.html'): [['shared-services centre', 'shared-services center']],
    P('13th-month-pay/what-counts-as-basic-salary.html'): [['call centre in Davao', 'call center in Davao']],
    P('shs-general-average-calculator.html'): [['programme’s call', 'program’s call'], ['<th>Programme</th>', '<th>Program</th>']],
    P('sss-maternity-benefit-calculator.html'): [['normal or caesarean', 'normal or cesarean']],
    P('sss-maternity-benefit/maternity-leave-salary-differential.html'): [['normal or caesarean', 'normal or cesarean']],
    P('sss-maternity-benefit/sss-maternity-benefit-15000-salary.html'): [['normal or caesarean', 'normal or cesarean']],
    P('sss-maternity-benefit/sss-maternity-benefit-maximum-70000.html'): [['normal or caesarean', 'normal or cesarean']],
    P('sss-maternity-benefit/sss-maternity-benefit-miscarriage-60-days.html'): [['normal or caesarean', 'normal or cesarean']],
}
D['cards'] = {}

# ------------------------------------------------------------------ 공식 기관 바로가기 — 지정된 9곳의 첫 화면 주소만
BIR = ['BIR — Bureau of Internal Revenue', 'https://www.bir.gov.ph/']
SSS = ['SSS — Social Security System', 'https://www.sss.gov.ph/']
PHIC = ['PhilHealth', 'https://www.philhealth.gov.ph/']
HDMF = ['Pag-IBIG Fund', 'https://www.pagibigfund.gov.ph/']
BSP = ['BSP — Bangko Sentral ng Pilipinas', 'https://www.bsp.gov.ph/']
PSA = ['PSA — Philippine Statistics Authority', 'https://psa.gov.ph/']
CSC = ['CSC — Civil Service Commission', 'https://csc.gov.ph/']
PRC = ['PRC — Professional Regulation Commission', 'https://www.prc.gov.ph/']
SC = ['Supreme Court of the Philippines', 'https://sc.judiciary.gov.ph/']
ALLOWED = {x[1] for x in (BIR, SSS, PHIC, HDMF, BSP, PSA, CSC, PRC, SC)}

D['folds_default'] = [['Tax', [BIR]], ['Contributions', [SSS, PHIC, HDMF]], ['Money & prices', [BSP, PSA]]]


def cat(cid, slug, name, scope, desc, about, ex, subcats=(), examples=(), folds=None, exam=False):
    c = {'id': cid, 'slug': slug, 'name': name, 'icon': 'ic-%s.svg' % cid, 'scope': scope, 'desc': desc, 'about': about, 'ex': ex,
         'subcats': [list(x) for x in subcats], 'examples': [list(x) for x in examples]}
    if exam:
        c['exam'] = True
    if folds:
        c['folds'] = folds
    return c


ic = {c['id']: c['icon'] for c in SG['categories']}
D['categories'] = [
    cat('gw', 'pay-and-work', 'Pay & work', 'local',
        'Take-home pay after SSS, PhilHealth, Pag-IBIG and withholding tax, 13th month pay, overtime and holiday pay, and final pay.',
        'Pay calculators for the Philippines: your take-home pay after SSS, PhilHealth and Pag-IBIG contributions and BIR withholding tax under the TRAIN law, your 13th month pay pro-rated by months worked, overtime, holiday, rest day and night differential pay, and the final pay and separation pay you get when you resign or are let go.',
        '13th month pay, take-home',
        [['13th month pay', '13th-month|14th-month|year-end'], ['Take-home pay', 'take-home|contribution'],
         ['Overtime & holidays', 'overtime|holiday|night|rest-day'], ['Final pay', 'final-pay|separation|retrenchment|redundancy']],
        [['By salary', r'-\d{5,6}-salary|minimum-wage']],
        [['Withholding tax', [BIR]], ['Contributions', [SSS, PHIC, HDMF]], ['Wages & prices', [PSA]]]),
    cat('tax', 'tax-and-bir', 'Tax & BIR', 'local',
        'VAT at 12% with the senior citizen and PWD discount, the 8% income tax option for freelancers, estate tax and donor’s tax.',
        'Tax calculators built on BIR rules: add or remove 12% VAT and work out the 20% senior citizen and PWD discount, compare the 8% income tax option with the graduated rates for freelancers and the self-employed, and estimate estate tax and donor’s tax under the TRAIN law. Withholding tax on salaries is under Pay & work.',
        'VAT, 8% tax',
        [['VAT & discounts', 'vat|senior|pwd'], ['Freelancers (8%)', '8-percent|freelancer|mixed-income'], ['Estate & donor’s tax', 'estate|donor']], [],
        [['Income tax & VAT', [BIR]], ['Prices', [PSA]], ['Money & rates', [BSP]]]),
    cat('benefits', 'sss-and-benefits', 'SSS & benefits', 'local',
        'SSS retirement pension, maternity benefit and unemployment benefit, plus a guide to government programs.',
        'Benefit calculators for SSS members: your monthly retirement pension, the maternity benefit for 105 or 60 days and what your employer still owes as salary differential, and the unemployment benefit if you lose your job — plus a guide to the main government programs. Always confirm your eligibility with SSS.',
        'SSS pension, maternity',
        [['Maternity', 'maternity'], ['Retirement', 'retirement'], ['Unemployment', 'unemployment'], ['Programs', 'benefits']], [],
        [['SSS', [SSS]], ['Health insurance', [PHIC]], ['Housing & savings', [HDMF]]]),
    cat('estate', 'pag-ibig-and-housing', 'Pag-IBIG & housing', 'local',
        'Pag-IBIG housing loan amortization, how much you can borrow and what happens when the promo rate ends.',
        'Housing calculators for the Philippines: the monthly amortization on a Pag-IBIG housing loan, how much you can borrow on your income, worked examples for ₱2 million and ₱5 million loans, and what happens to your payment when the fixed promo rate is repriced.',
        'Pag-IBIG loan',
        [['Pag-IBIG loan', 'pag-ibig']], [['By loan amount', r'loan-\d-million']],
        [['Pag-IBIG Fund', [HDMF]], ['Interest rates', [BSP]], ['Tax on property', [BIR]]]),
    cat('save', 'savings', 'Savings', 'local',
        'How much to save each month for a goal and how big your emergency fund should be.',
        'Savings calculators: how much to set aside each month to reach a goal by a certain date, and how many months of expenses to keep in an emergency fund. For growth over time, see Investing.',
        'savings goal, emergency fund',
        [['Goals', 'goal'], ['Emergency fund', 'emergency']], [],
        [['Pag-IBIG savings', [HDMF]], ['Interest rates', [BSP]], ['Prices', [PSA]]]),
    cat('money', 'loans-and-budget', 'Loans & budget', 'local',
        'Loan amortization, paying off a credit card, a 50/30/20 budget, inflation, discounts and peso exchange rates.',
        'Money calculators: a year-by-year amortization schedule for any loan, how many months it takes to clear a credit card or personal loan, a 50/30/20 split of your take-home pay, what inflation does to prices, the final price after stacked discounts and a converter for the Philippine peso.',
        'loan, budget, peso',
        [['Loans', 'loan|debt'], ['Budget', 'budget'], ['Inflation', 'inflation'], ['Currency', 'currency'], ['Discounts', 'discount']], [],
        [['Money & rates', [BSP]], ['Prices', [PSA]], ['Tax', [BIR]]]),
    cat('biz', 'business', 'Business', 'local',
        'Calculators for small businesses and the self-employed.',
        'Calculators for small businesses and the self-employed. The 8% income tax option for freelancers is under Tax & BIR — for everything else, see the full library.',
        'business'),
    cat('car', 'cars-and-fuel', 'Cars & fuel', 'local',
        'Excise tax on a new car and the fuel cost of any trip.',
        'Car calculators for the Philippines: the excise tax on a new car under the TRAIN law, and the fuel cost of a trip from the distance, your car’s consumption and the pump price, split between the people riding along.',
        'car excise tax, fuel',
        [['Excise tax', 'excise'], ['Fuel', 'fuel']], [],
        [['Excise tax', [BIR]], ['Prices', [PSA]], ['Money & rates', [BSP]]]),
    cat('tools', 'everyday-tools', 'Everyday tools', 'local',
        'Public holidays and long weekends, the electricity cost of your appliances and a live earthquake map.',
        'Handy tools for everyday life in the Philippines: the public holidays and long weekends of 2027, what each appliance adds to your electric bill, and a live map of recent earthquakes near you.',
        'holidays, electricity',
        [['Holidays', 'holiday'], ['Electricity', 'electricity'], ['Earthquakes', 'earthquake']], [],
        [['Statistics', [PSA]], ['Money & rates', [BSP]], ['Tax', [BIR]]]),
    cat('exam', 'school-and-exams', 'School & exams', 'local',
        'GWA and SHS general average, the merit scholarship score, and Bar exam questions from the Supreme Court. CSE and LET in preparation.',
        'School and exam tools for the Philippines: your GWA (general weighted average) and SHS general average, the score and benefits of the Bagong Pilipinas Merit Scholarship, and past Bar exam questions published by the Supreme Court with a timed writing window. The Civil Service Exam (CSE, CSC) and the LET (board exam for teachers, PRC) stay “in preparation” because no official questions and answer keys are published.',
        'GWA, Bar exam',
        [], [],
        [['Bar exam', [SC]], ['Civil service exam (CSE)', [CSC]], ['Board exams (LET)', [PRC]]], exam=True),
    cat('stock', 'investing', 'Investing', 'common',
        'Compound interest on a lump sum with monthly deposits.',
        'Investing calculators: see how a starting amount and regular deposits grow with compound interest. Past returns don’t guarantee future returns.',
        'compound interest', [], [],
        [['Money & rates', [BSP]], ['Pag-IBIG MP2 & savings', [HDMF]], ['Tax', [BIR]]]),
    cat('health', 'health-and-fitness', 'Health & fitness', 'common', 'BMI, calories, fitness and wellness calculators.',
        'Health, fitness and wellness calculators. Results are for information only and don’t replace advice from your doctor.', 'BMI, calories',
        folds=[['Health insurance', [PHIC]]]),
    cat('baby', 'pregnancy-and-kids', 'Pregnancy & kids', 'common', 'Due dates, ovulation and the cost of raising children.',
        'Calculators for pregnancy and raising children. The SSS maternity benefit is under SSS & benefits.', 'due date, ovulation',
        folds=[['Maternity benefit', [SSS]], ['Health insurance', [PHIC]]]),
    cat('math', 'math-and-statistics', 'Math & statistics', 'common', 'Percentages, fractions, geometry, statistics and more.',
        'Math and statistics calculators that show each step.', 'percentage, fractions'),
    cat('sci', 'science-and-engineering', 'Science & engineering', 'common', 'Physics, chemistry and engineering formulas.',
        'Physics and chemistry calculators with the formulas shown.', 'Ohm’s law, density'),
    cat('tech', 'it-and-development', 'IT & development', 'common', 'Data sizes, passwords and tools for developers.',
        'Tools for tech work: data sizes, passwords, encoders and more.', 'bytes, password'),
    cat('conv', 'unit-converters', 'Unit converters', 'common', 'Convert length, weight, temperature and more.',
        'Everyday unit converters for metric and imperial measures.', 'km to miles, kg'),
    cat('games', 'games-and-sports', 'Games & sports', 'common', 'Basketball stats, game odds and quick browser games.',
        'Sports and game calculators that run right in your browser.', 'basketball, odds'),
    cat('ai', 'ai-and-business', 'AI & business', 'common', 'AI tool costs and numbers for businesses.',
        'Calculators for the cost of AI tools and other business math.', 'AI cost'),
]
for c in D['categories']:
    c['icon'] = ic.get(c['id'], c['icon'])

# ------------------------------------------------------------------ 첫 화면 묶음
D['seasons'] = [
    {'months': [11, 12, 1], 'title': '13th month pay & the holidays', 'sd': 'What people are checking right now',
     'items': [P('13th-month-pay/'), P('overtime-holiday-pay-calculator.html'), P('public-holidays-2027.html'), P('50-30-20-budget-calculator.html')]},
    {'months': [2, 3, 4], 'title': 'Income tax season', 'sd': 'What people are checking right now',
     'items': [P('freelancer-income-tax-calculator.html'), P('salary-take-home-pay-calculator.html'), P('vat-calculator.html'), P('take-home-pay/sss-philhealth-pagibig-contribution-table-2026.html')]},
    {'months': [5, 6, 7, 8], 'title': 'Back to school', 'sd': 'What people are checking right now',
     'items': [P('gwa-calculator.html'), P('shs-general-average-calculator.html'), P('merit-scholarship-score-calculator.html'), P('merit-scholarship-benefits-calculator.html')]},
    {'months': [9, 10], 'title': 'Saving up before December', 'sd': 'What people are checking right now',
     'items': [P('savings-goal-calculator.html'), P('emergency-fund-calculator.html'), P('pag-ibig-housing-loan-calculator.html'), P('sss-retirement-pension-calculator.html')]},
]
D['pick'] = None  # 엔진의 '이번 주 소개' 띠는 객관식 답안지 그림이 붙어 있어 13th month pay·글쓰기 시험(Bar)에 맞지 않음 → 넣지 않음 (13th month pay 는 시즌 모음 첫 칸)
D['topics'] = [
    {'name': 'Pay & contributions', 'icon': 'ic-gw.svg', 'items': [P('salary-take-home-pay-calculator.html'), P('13th-month-pay/'), P('take-home-pay/sss-philhealth-pagibig-contribution-table-2026.html'), P('overtime-holiday-pay-calculator.html')]},
    {'name': 'Leaving a job', 'icon': 'ic-labor.svg', 'items': [P('final-pay-calculator.html'), P('sss-unemployment-benefit-calculator.html'), P('emergency-fund-calculator.html'), P('debt-payoff-calculator.html')]},
    {'name': 'SSS benefits', 'icon': 'ic-benefit.svg', 'items': [P('sss-retirement-pension-calculator.html'), P('sss-maternity-benefit-calculator.html'), P('sss-unemployment-benefit-calculator.html'), P('benefits/')]},
    {'name': 'Buying a home', 'icon': 'ic-estate.svg', 'items': [P('pag-ibig-housing-loan-calculator.html'), P('loan-amortization-calculator.html'), P('savings-goal-calculator.html'), P('estate-tax-calculator.html')]},
    {'name': 'Freelancers & tax', 'icon': 'ic-tax.svg', 'items': [P('freelancer-income-tax-calculator.html'), P('vat-calculator.html'), P('donors-tax-calculator.html'), P('estate-tax-calculator.html')]},
    {'name': 'School', 'icon': 'ic-exam.svg', 'items': [P('gwa-calculator.html'), P('shs-general-average-calculator.html'), P('merit-scholarship-score-calculator.html'), P('merit-scholarship-benefits-calculator.html')]},
]
D['flows'] = [
    {'title': 'Your pay', 'items': [P('salary-take-home-pay-calculator.html'), P('take-home-pay/sss-philhealth-pagibig-contribution-table-2026.html'), P('overtime-holiday-pay-calculator.html')]},
    {'title': 'Year-end pay', 'items': [P('13th-month-pay/'), P('overtime-holiday-pay-calculator.html'), P('50-30-20-budget-calculator.html')]},
    {'title': 'Leaving a job', 'items': [P('final-pay-calculator.html'), P('sss-unemployment-benefit-calculator.html'), P('emergency-fund-calculator.html')]},
    {'title': 'Having a baby', 'items': [P('sss-maternity-benefit-calculator.html'), P('benefits/'), P('savings-goal-calculator.html')]},
    {'title': 'Retiring', 'items': [P('sss-retirement-pension-calculator.html'), P('compound-interest-calculator.html'), P('inflation-calculator.html')]},
    {'title': 'Buying a home', 'items': [P('savings-goal-calculator.html'), P('pag-ibig-housing-loan-calculator.html'), P('loan-amortization-calculator.html')]},
    {'title': 'Freelancing', 'items': [P('freelancer-income-tax-calculator.html'), P('vat-calculator.html'), P('emergency-fund-calculator.html')]},
    {'title': 'Getting out of debt', 'items': [P('50-30-20-budget-calculator.html'), P('debt-payoff-calculator.html'), P('loan-amortization-calculator.html')]},
    {'title': 'Buying a car', 'items': [P('car-excise-tax-calculator.html'), P('fuel-cost-calculator.html'), P('loan-amortization-calculator.html')]},
    {'title': 'Scholarships', 'items': [P('gwa-calculator.html'), P('merit-scholarship-score-calculator.html'), P('merit-scholarship-benefits-calculator.html')]},
]

# ------------------------------------------------------------------ 화면 글자 (미국 틀 → 필리핀 영어)
S = copy.deepcopy(US['s'])
S.update({
    'search_main_ph': 'Try: 13th month, SSS, BIR tax',
    'main_h1_html': 'Philippines <em>calculators</em> 2026',
    'main_lead': '13th month pay, take-home pay after SSS, PhilHealth and Pag-IBIG, BIR tax and Pag-IBIG loans — free, no sign-up, works on your phone.',
    'cnt_exams': 'exam papers',
    'mo_f1a': 'Monthly salary (₱)', 'mo_f1a_v': 25000, 'mo_f1b': 'Tax year',
    'about': 'Calculators built on official Philippine rules and rates — the BIR for withholding tax, VAT and the TRAIN law, SSS, PhilHealth and Pag-IBIG Fund for contributions and benefits, and the Labor Code for 13th month, overtime and final pay. The math runs on your device, and there’s no sign-up.',
    'sec_cat_sd': 'Every category for the Philippines',
    'cat_n_forms': ['calculator', 'calculators'],
    'cnt_calcs_forms': ['calculator', 'calculators'],
    'faq': [
        ['Are the calculators free?', 'Yes. Every calculator is free and there’s no sign-up.'],
        ['Are my numbers sent anywhere?', 'No. The math runs in your own browser.'],
        ['Where do the rules and rates come from?', 'From the official sources listed on each page — for example the BIR for withholding tax, VAT and the TRAIN law, SSS, PhilHealth and Pag-IBIG Fund for contribution tables and benefits, and the Labor Code for 13th month, overtime, holiday and final pay.'],
        ['Can I use the result as an official figure?', 'No. Results are estimates for planning, not tax, legal or financial advice. Always check with the BIR, SSS, PhilHealth, Pag-IBIG Fund, your employer or HR, or a licensed accountant.'],
        ['How do I save a calculator?', 'Tap ☆ Save. It shows up under “My saved calculators” on this device.'],
        ['I found a mistake. How do I report it?', 'Use the “Report an error” page linked at the bottom of every page. We fix mistakes as fast as we can.'],
    ],
    'share_text': 'Check out this calculator:',
    'news_tabs': {'news': 'News', 'dates': 'Exam dates', 'notices': 'Updates'},
})
S['share_names'] = {'facebook': 'Facebook', 'messenger': 'Messenger', 'viber': 'Viber', 'whatsapp': 'WhatsApp', 'x': 'X', 'copy': 'Copy link',
                    'fav': '☆ Save', 'telegram': 'Telegram', 'instagram': 'Instagram', 'sms': 'Text', 'email': 'Email'}
D['s'] = S

# ------------------------------------------------------------------ 시험 글자 (미국 틀 + 싱가포르 추가 키 → Bar 글쓰기 창 + CSE·LET 준비 중)
E = copy.deepcopy(US['exam'])
for k in ('part_from_label', 'part_first', 'abbr', 't_no_cad_faq'):
    E.pop(k, None)
for k in ('k_nof', 'map_video_q', 'r_attempt_note', 'r_nopdf', 'r_score', 't_cad_faq_ann'):
    E[k] = SG['exam'][k]
E.update({
    'solve_slug': 'solve.html', 'essay_slug': 'write.html',
    'e_part_time': True,            # 글쓰기 시계 = 시험 파일 time_min (4시간·3시간)
    'cad_lower': False,             # 과목 이름 대문자 그대로 (Civil Law)
    'home_h1_html': 'Bar exam questions, <b>CSE & LET</b>',
    'home_lead': 'Past Bar exam questions (Philippine Bar Examinations) published by the Supreme Court, 2022–2024 — open the official paper and write your answers in a timed window. The Civil Service Exam (CSE, Civil Service Commission — CSC) and the LET (Licensure Examination for Teachers, the board exam for teachers given by the Professional Regulation Commission — PRC) stay “in preparation”: neither agency publishes its questions and answer keys. Plus GWA and SHS general average calculators.',
    'search_ph': 'Search: Bar exam, CSE, LET…',
    'rows': [['By year', 'years'], ['Bar & board exams', 'group:licenca,professor'], ['Civil service', 'group:servidor,policia,militar'], ['Grade tools', 'links']],
    'subjects': [],
    'links': [['GWA', P('gwa-calculator.html')], ['SHS general average', P('shs-general-average-calculator.html')],
              ['Merit scholarship score', P('merit-scholarship-score-calculator.html')]],
    'result_link': P('gwa-calculator.html'),
    'groups': {'licenca': 'Bar & board exams', 'professor': 'Bar & board exams', 'vestibular': 'Bar & board exams', 'outro': 'Bar & board exams',
               'servidor': 'Civil service', 'policia': 'Civil service', 'militar': 'Civil service'},
    'tabs': ['Bar & board exams', 'Civil service', 'All exams'],
    'tabs_all': 'All exams',
    'names': {'bar-exam': 'Bar exam', 'civil-service-exam': 'Civil Service Exam (CSE)', 'let': 'LET (board exam for teachers)'},
    'orgs': {'bar-exam': 'Supreme Court of the Philippines', 'civil-service-exam': 'Civil Service Commission (CSC)',
             'let': 'Professional Regulation Commission (PRC)'},
    'full': {'bar-exam': 'Philippine Bar Examinations', 'civil-service-exam': 'Career Service Examination',
             'let': 'Licensure Examination for Professional Teachers'},
    'full_fmt': ' ({full})',
    'notes': {'bar-exam': 'The Bar is an essay exam: each subject is a 3- or 4-hour paper of essay questions, answered in writing. The Supreme Court publishes the questions after the exam, but not official answers or a grading guide — answers are graded by the examiners. For the 2026 Bar, Bar Bulletin No. 1 says each answer is graded from 0 to 100% in 5% steps and a general average of 75% is needed to pass. “Suggested answers” you may find online are unofficial.'},
    'ban_new': 'New: {exam} {year} questions',
    'ban_sub': 'Official papers for {n} subjects · timed writing window',
    'solve_h': 'Exams to practice',
    'solve_sd': 'Pick by type or year',
    'most_empty': 'Once people start practicing here, the most popular exams show up.',
    'about': 'We only post exams whose official materials we can check against the agency that runs them. The Supreme Court publishes the Bar exam questions, so each subject opens in a writing window with the real time limit — there are no official answers, so nothing is graded automatically. The CSC and PRC don’t publish CSE and LET questions or answer keys, so those exams stay “in preparation”.',
    'prep': 'in preparation',
    'resolve': '▶ Open',
    'write': '✎ Write answers',
    'files_col': 'Papers',
    'essay_tab': 'Essay',
    'list_h1': '{exam} <b>questions</b> {y0}–{y1}',
    'list_title': '{exam} questions {y0}–{y1}: official papers',
    'list_desc': '{exam}: official questions published by the {org}, by subject — open the paper and write your answers with the real time limit.',
    'chips_essay': 'essay',
    'round_title': '{exam} {year} questions: official papers',
    'round_desc': '{exam} {year} questions published by the {org}.',
    'round_h1': '{exam} {year} <b>questions</b>',
    'round_lead': '{exam} {year}: the questions, subject by subject, as published by the {org}. ✎ Write answers opens a writing window next to the official paper, with the real time limit.',
    'pick_part': 'Pick a subject. Open the official paper and write your answers as you would in the exam.',
    'file_prova': 'Official paper',
    'file_gab': 'Official answer key',
    'file_essay': 'Essay — questions in the official paper',
    'official': 'opens on the official site',
    'how_h': 'About the {exam} {year}',
    'how_resolver_h': 'How the writing window works',
    'how_resolver': 'Tap ✎ Write answers next to a subject. A sheet with lines and a clock set to the real time limit opens, and the official paper opens next to it from the Supreme Court website. Type or write with a pen; lines and words are counted and your draft stays saved on this device.',
    'tri_h': 'Why there’s no automatic score',
    'tri': 'The Supreme Court publishes the questions but no official answers or grading guide, and Bar answers are graded by the examiners. That’s why we don’t give an automatic score.',
    'faq': [['Where do the questions come from?', 'From the official papers published by the {org}. Years without an official paper we could check are not posted.'],
            ['Can I write my answers online?', 'Yes. The writing window has a clock set to the real time limit, counts lines and words, and saves your draft on this device.'],
            ['Is there an official answer key?', 'No. The {org} doesn’t publish official answers or a grading guide. “Suggested answers” found online are unofficial, so we don’t post them.']],
    'other_years': '{exam} — other years',
    'src': 'Source: {org} — official exam papers. The papers open on the official site.',
    'r_other_years': 'Same exam, other years',
    'e_title': '{exam} {year} · Essay',
    'e_theme': 'Questions',
    'e_theme_note': 'The questions are in the official paper from the Supreme Court. Open it to read them, then write your answers here.',
    'e_open_pdf': 'Open the official paper',
    'e_open_rubric': 'Official grading guide',
    'e_ph': 'Type your answers here, numbering each one…',
    'e_send': 'I’m done',
    'e_self_h': 'Check your answers',
    'e_self_note': 'There are no official answers or grading guide for the Bar. Re-read each question in the official paper and check that you answered every part of it.',
    'e_tips_h': 'Before you finish',
    'e_video': '▶ Lectures on this subject',
    'e_video_q': '{exam} {year} lecture',
    'side_solve': '⭐ Practice one now',
    'upcoming': [],
    't_title_0': '{ex} {y} questions: official papers',
    't_title_s': ['{ex} {y} questions: official papers', '{ex} {y} questions'],
    't_title_1': '{ex} {y} {a} questions',
    't_title_n': '{ex} {y} questions: {a} and {b}',
    't_desc': '{ex} {y} questions published by the {org}: {cads}. Open the official paper and write your answers with the real time limit.',
    't_desc_cads': '{c}',
    't_cad_h': ' — questions',
    't_ncad': '{n} subjects',
    't_ncad_1': '1 subject',
    't_card_only': 'Writing window',
    't_card_only_note': 'The paper isn’t posted here — open it from the official site and write your answers in the window.',
    't_cad_faq_q': 'How do I practice the {ex} {y} {cad} paper?',
    't_cad_faq_a': 'Open “{cad}” on this page and tap ✎ Write answers. The window opens with the official paper next to it{ann}.',
    't_faq_tri_q': 'Is there an answer key for the {ex} {y}?',
    't_faq_tri_a': 'No: {tri}',
    't_faq_score_q': 'How is the {ex} graded?',
    't_years_q': 'Which years of the {ex} are available?',
    't_years_a': 'Years with an official paper we’ve checked on the official site have a ✎ button. The others show “{prep}” until we can check them.',
    't_about_ex': 'About the {ex}',
    't_ncad_word': 'subjects',
    't_ncad_one': 'subject',
    't_home_title': 'Bar exam questions 2022–2024, CSE & LET | {site}',
    't_h': '{h} hours',
    't_hm': '{h} h {m} min',
    't_m': '{m} min',
})
for k in ('t_ncad_word', 't_ncad_one'):
    E.pop(k, None)
D['exam'] = E

# ------------------------------------------------------------------ 검사 (틀린 말·주소가 남으면 멈춤)
for c in D['categories']:
    for _, links in c.get('folds', []):
        for name, u in links:
            assert u in ALLOWED, ('fold url not allowed', u)
for _, links in D['folds_default']:
    for name, u in links:
        assert u in ALLOWED, ('fold url not allowed', u)
for u in list(D['overrides']) + list(D['label_names']) + [x for s in D['seasons'] for x in s['items']] + [x for t in D['topics'] for x in t['items']] + [x for f in D['flows'] for x in f['items']]:
    fp = '/home/claude/_site' + (u + 'index.html' if u.endswith('/') else u)
    if os.path.isdir('/home/claude/_site/ph'):
        assert os.path.exists(fp), ('missing page', u)

for t in D['topics']:  # 주제 탭 그림 파일이 실제로 있어야 함 (없으면 404)
    if os.path.isdir('/home/claude/_site/assets/art'):
        assert os.path.exists('/home/claude/_site/assets/art/' + t['icon']), ('missing icon', t['icon'])

_chk = copy.deepcopy(D)
_chk.pop('src_sub', None)  # 바꾸기 전 원래 글자(영국식 철자)가 들어 있음 — 검사에서 뺌
for _c in _chk['categories']:
    _c['subcats'] = [x[0] for x in _c['subcats']]
    _c['examples'] = [x[0] for x in _c['examples']]
blob = json.dumps(_chk, ensure_ascii=False)
txt = ' '.join(re.findall(r'"((?:[^"\\]|\\.)*)"', blob))
txt_noicon = re.sub(r'ic-[a-z]+\.svg|https?://\S+|/ph/[^\s"]+|/en/[^\s"]+', ' ', txt)
bad = []
if re.search(r'[\uac00-\ud7a3]', re.sub(r'"_note": "[^"]*"', '', blob)):
    bad.append('Korean')
UK = r'\b(colours?|centres?|programmes?|maths|licences?|favourites?|organis\w+|analys(?:e|ed|ing)\b|behaviours?|labour|neighbours?|travell\w+|enrol\b|enrolment|catalogue|fulfil\b|grey|per cent|optimis\w+|realis\w+|recognis\w+|customis\w+|personalis\w+|apologis\w+|metres?|litres?|kilometres?|cheque|tyres?|petrol|caesarean|paediatric|mum)\b'
for m in re.finditer(UK, txt_noicon, re.I):
    bad.append('UK spelling: ' + m.group(0))
for w in ('IRS', '401(k)', 'Social Security', 'Medicare', 'Medicaid', 'paycheck', 'CPF', 'IRAS', 'HDB', 'MOM', 'SEAB', 'HMRC', 'KiwiSaver', 'PAYE', 'NCEA',
          'ATO', 'superannuation', 'Centrelink', 'CRA', 'RRSP', 'GST', 'Regents', 'STAAR', 'CBLE', 'CBP', 'Customs Broker', 'bubble sheet',
          'calculadora', 'Calculadora', 'gabarito', 'Gabarito', 'prova', 'vestibular ', 'Enem', 'ENEM', 'Dúvidas', 'caderno', 'cadernos',
          'State of Texas', 'New York', 'US ', 'U.S.', 'dollar', '$'):
    if re.search(r'(?<![\w/-])%s(?![\w-])' % re.escape(w) + (r'(?! System)' if w == 'Social Security' else ''), txt_noicon):
        bad.append('wrong-country word: ' + w)
if bad:
    print('STOP — language check failed:', sorted(set(bad)))
    sys.exit(1)
# 키 구조: 미국 파일의 화면 글자 키가 모두 있어야 함 (빠진 키 = 엔진 기본 포르투갈어가 나옴)
miss = [k for k in US['s'] if k not in D['s']] + ['exam.' + k for k in US['exam'] if k not in D['exam'] and k not in ('part_from_label', 'part_first', 'abbr', 't_no_cad_faq')]
if miss:
    print('STOP — missing keys:', miss)
    sys.exit(1)

out = os.path.join(HERE, 'ph.json')
json.dump(D, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, len(json.dumps(D)), '— language check OK')
