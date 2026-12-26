"""싱가포르(/sg/) 나라 데이터 만들기 (2026-12-23) — 뉴질랜드 파일(nz.json, 영연방 영어 틀)을 틀로 읽고 싱가포르 영어(영국식 철자)로 바꿔 sg.json 을 씀.
고칠 때 이 파일을 고쳐 다시 돌리면 됨:  python3 build/redesign/data/_make_sg.py
싱가포르 폴더 /sg/ 의 계산기 22개 + 정부 지원 안내 1개만 분야에 넣음(엔진이 /sg/ 만 읽음).
시험(PSLE·O-Level)은 SEAB 기출이 무료·정답과 함께 공개되지 않아 ready.json 에 없음 → '준비 중'.
끝에서 검사: 한글·미국식 철자(color, program, center…)·뉴질랜드/남아공 낱말(KiwiSaver, PAYE, NCEA…)·포르투갈어 틀 글자가 남으면 멈춤."""
import copy, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
B = json.load(open(os.path.join(HERE, 'nz.json'), encoding='utf-8'))
D = {}

D.update({
    'cc': 'sg', 'lang': 'en-SG', 'country': 'Singapore', 'flag': '🇸🇬', 'site_name': 'Hong Life Calculators',
    'year': 2026, 'next_year': 2027, 'num_locale': 'en-SG',
    '_note': '싱가포르 영어(/sg/, 영국식 철자). 만드는 스크립트: data/_make_sg.py',
    'cat_dir': 'category', 'exam_dir': 'exams', 'notices_slug': 'updates.html', 'faq_slug': 'faq.html',
    'thousands_sep': ',',  # S$60,000
    'bar': ['gw', 'tax', 'save', 'benefits', 'estate', 'money', 'car', 'tools', 'exam'],
    'g12': ['stock', 'health', 'baby', 'math', 'sci', 'tech', 'conv', 'games', 'ai'],
    'en_hubs': {'stock': '/en/money/', 'health': '/en/health/', 'baby': '/en/health/', 'math': '/en/math/', 'sci': '/en/science/',
                'tech': '/en/tech/', 'conv': '/en/convert/', 'games': '/en/sports/', 'ai': '/en/ai/', 'biz': '/en/biz/', 'tools': '/en/home/'},
    # 싱가포르에서 많이 쓰는 순서: 왓츠앱 → 텔레그램 → 페이스북 → 링크 복사 (지시대로)
    'share': ['whatsapp', 'telegram', 'facebook', 'copy'],
    'visitors_api': None,
    'news': [],
    'cards': {'/sg/loan-amortization-calculator.html': {'desc': 'Work out the monthly payment on any loan and see a year-by-year repayment schedule with the interest paid and the balance left.'}},  # 원래 설명의 미국 철자 대신 (최종 검토 8)
    'medical_cats': ['health', 'baby'],
    'medical_note': 'For information only — not medical advice. Please speak to your doctor, polyclinic or another healthcare professional.',
    'legal_cats': ['gw', 'tax', 'save', 'benefits', 'estate', 'stock', 'money', 'car'],
    'legal_note': 'Estimates for planning only — not tax, legal or financial advice. Rules and rates change, so check with IRAS, the CPF Board, MOM or HDB, or speak to a tax agent or financial adviser.',
})

# ------------------------------------------------------------------ 분야 넣기 (/sg/ 페이지 23개 전부 직접 지정)
D['rules'] = [['/sg/benefits/', 'benefits'], ['/sg/exams/', 'exam']]
D['example_prefixes'] = []
OV = {
    'gw': ['overtime-pay-calculator', 'incomplete-month-salary-calculator'],
    'tax': ['income-tax-calculator', 'gst-calculator'],
    'save': ['cpf-contribution-calculator', 'retirement-savings-calculator', 'savings-goal-calculator', 'emergency-fund-calculator'],
    'stock': ['compound-interest-calculator'],
    'estate': ['stamp-duty-calculator', 'sellers-stamp-duty-calculator', 'rent-vs-buy-calculator', 'loan-amortization-calculator'],
    'money': ['debt-payoff-calculator', '50-30-20-budget-calculator', 'inflation-calculator', 'currency-converter'],
    'car': ['fuel-cost-calculator', 'road-tax-calculator', 'jb-trip-cost-causeway-cameras'],
    'tools': ['public-holidays-2027'],
}
D['overrides'] = {'/sg/%s.html' % f: cid for cid, fs in OV.items() for f in fs}
D['overrides']['/sg/benefits/'] = 'benefits'

# 카드·목록에 보일 짧은 이름 ('Calculator' 낱말 없이, 사람들이 실제로 찾는 짧은 말)
D['label_names'] = {
    '/sg/income-tax-calculator.html': 'Income tax & CPF (YA2027)',
    '/sg/gst-calculator.html': 'GST: add or remove 9%',
    '/sg/cpf-contribution-calculator.html': 'CPF contributions by age',
    '/sg/overtime-pay-calculator.html': 'Overtime pay (MOM 1.5×)',
    '/sg/incomplete-month-salary-calculator.html': 'Incomplete-month salary',
    '/sg/retirement-savings-calculator.html': 'Retirement savings with CPF LIFE',
    '/sg/savings-goal-calculator.html': 'Savings goal',
    '/sg/emergency-fund-calculator.html': 'Emergency fund',
    '/sg/compound-interest-calculator.html': 'Compound interest',
    '/sg/stamp-duty-calculator.html': 'Stamp duty: BSD & ABSD',
    '/sg/sellers-stamp-duty-calculator.html': 'Seller’s stamp duty (SSD)',
    '/sg/rent-vs-buy-calculator.html': 'Rent or buy?',
    '/sg/loan-amortization-calculator.html': 'Loan repayment schedule',
    '/sg/debt-payoff-calculator.html': 'Debt payoff',
    '/sg/50-30-20-budget-calculator.html': '50/30/20 budget',
    '/sg/inflation-calculator.html': 'Inflation',
    '/sg/currency-converter.html': 'SGD exchange rates',
    '/sg/fuel-cost-calculator.html': 'Petrol cost per trip',
    '/sg/road-tax-calculator.html': 'Road tax by cc or EV power',
    '/sg/jb-trip-cost-causeway-cameras.html': 'Drive to JB: cost & tolls',
    '/sg/public-holidays-2027.html': 'Public holidays 2027',
    '/sg/benefits/': 'Government schemes & support',
}
# 정부 지원 안내 쪽: 원래 페이지의 거르기 칸 글자 하나가 미국식 철자("All programs") → 싱가포르식 (화면 글자만, 검색 노출 값 아님)
D['page_sub'] = {'/sg/benefits/': [['<option value="all">All programs</option>', '<option value="all">All schemes</option>'],
                                   ['{"n": "Programs", "amt"', '{"n": "Schemes", "amt"']]}  # 결과 칸 제목(스크립트 안 글자)

# 공식 기관 바로가기 — 첫 화면 주소만 (지시대로)
IRAS = ['IRAS — Inland Revenue Authority of Singapore', 'https://www.iras.gov.sg/']
CPF = ['CPF Board', 'https://www.cpf.gov.sg/']
MOM = ['Ministry of Manpower (MOM)', 'https://www.mom.gov.sg/']
HDB = ['Housing & Development Board (HDB)', 'https://www.hdb.gov.sg/']
MAS = ['Monetary Authority of Singapore (MAS)', 'https://www.mas.gov.sg/']
SEAB = ['SEAB — national examinations', 'https://www.seab.gov.sg/']
MOH = ['Ministry of Health (MOH)', 'https://www.moh.gov.sg/']
MOE = ['Ministry of Education (MOE)', 'https://www.moe.gov.sg/']
LTA = ['Land Transport Authority (LTA)', 'https://www.lta.gov.sg/']

D['folds_default'] = [['Tax', [IRAS]], ['CPF & work', [CPF, MOM]], ['Housing & money', [HDB, MAS]]]


def cat(cid, slug, name, scope, desc, about, ex, subcats=(), examples=(), folds=None, exam=False):
    c = {'id': cid, 'slug': slug, 'name': name, 'icon': 'ic-%s.svg' % cid, 'scope': scope, 'desc': desc, 'about': about, 'ex': ex,
         'subcats': [list(x) for x in subcats], 'examples': [list(x) for x in examples]}
    if exam:
        c['exam'] = True
    if folds:
        c['folds'] = folds
    return c


ic = {c['id']: c['icon'] for c in B['categories']}
D['categories'] = [
    cat('gw', 'pay-and-work', 'Pay & work', 'local',
        'Overtime pay under the Employment Act and salary for an incomplete month, using the MOM formulas.',
        'Pay calculators for Singapore: work out overtime pay at 1.5 times your hourly basic rate, and the salary you are owed for an incomplete month when you join, leave or take no-pay leave — both using the formulas published by the Ministry of Manpower.',
        'overtime, incomplete month',
        [['Overtime', 'overtime'], ['Incomplete month', 'incomplete']], [],
        [['Employment rules', [MOM]], ['CPF on your pay', [CPF]], ['Tax on your pay', [IRAS]]]),
    cat('tax', 'tax-and-gst', 'Tax & GST', 'local',
        'Personal income tax for YA2027 with your CPF contribution, and 9% GST added to or taken out of a price.',
        'Tax calculators built on IRAS rules: estimate your personal income tax and take-home pay after CPF for the Year of Assessment 2027, and add 9% GST to a price or work out how much GST is inside a GST-inclusive amount. Stamp duty on property is under Property & stamp duty.',
        'income tax, GST',
        [['Income tax', 'income-tax'], ['GST', 'gst']], [],
        [['Income tax & GST', [IRAS]], ['CPF relief', [CPF]], ['Money & rates', [MAS]]]),
    cat('save', 'cpf-and-savings', 'CPF & savings', 'local',
        'CPF contributions by age, retirement savings with CPF LIFE, a savings goal and an emergency fund.',
        'Savings calculators: the CPF contributions you and your employer pay at your age, how much you may need for retirement alongside CPF LIFE payouts, how much to put away each month to reach a goal and how much cash to keep aside for emergencies.',
        'CPF, retirement',
        [['CPF', 'cpf'], ['Retirement', 'retire'], ['Goals', 'goal'], ['Emergency fund', 'emergency']], [],
        [['CPF', [CPF]], ['Interest rates', [MAS]], ['Tax relief', [IRAS]]]),
    cat('benefits', 'schemes-and-support', 'Schemes & support', 'local',
        'Baby Bonus, CPF Housing Grants, Workfare, CHAS and other government schemes in one place.',
        'A guide to the main government schemes in Singapore — Baby Bonus, the Child Development Account, Workfare, CPF Housing Grants, the Matched Retirement Savings Scheme and CHAS — with who can get them and where to apply. Always check eligibility on the official website.',
        'Baby Bonus, housing grant',
        [['Schemes', 'benefits']], [],
        [['CPF & Workfare', [CPF, MOM]], ['Housing grants', [HDB]], ['Healthcare', [MOH]]]),
    cat('estate', 'property-and-stamp-duty', 'Property & stamp duty', 'local',
        'Buyer’s and additional buyer’s stamp duty, seller’s stamp duty, rent or buy and a loan repayment schedule.',
        'Property calculators for Singapore: Buyer’s Stamp Duty (BSD) and Additional Buyer’s Stamp Duty (ABSD) on a residential purchase, Seller’s Stamp Duty (SSD) if you sell within the holding period, whether renting or buying leaves you better off and a repayment schedule for a home loan.',
        'stamp duty, home loan',
        [['Stamp duty', 'stamp'], ['Rent or buy', 'rent'], ['Repayments', 'amortization|loan']], [],
        [['HDB flats', [HDB]], ['Stamp duty', [IRAS]], ['Home loans', [MAS]]]),
    cat('money', 'debt-and-budget', 'Debt & budget', 'local',
        'Pay off a credit card or loan, a 50/30/20 budget, inflation and today’s SGD exchange rates.',
        'Budget and money calculators: how many months it takes to clear a credit card or personal loan, a simple 50/30/20 split of your take-home pay, what inflation does to prices over time and a converter for the Singapore dollar.',
        'debt payoff, budget, SGD',
        [['Debt', 'debt'], ['Budget', 'budget'], ['Inflation', 'inflation'], ['Currency', 'currency']], [],
        [['Money & rates', [MAS]], ['CPF', [CPF]], ['Tax', [IRAS]]]),
    cat('biz', 'business', 'Business', 'local',
        'Calculators for small businesses and sole proprietors.',
        'Calculators for small businesses and sole proprietors. Our Singapore business calculators are on the way — for now, see the full library.',
        'business'),
    cat('car', 'cars-and-transport', 'Cars & transport', 'local',
        'Petrol cost for any trip, road tax by engine capacity or EV power, and the cost of driving to JB.',
        'Car calculators for Singapore: the petrol cost of a trip from the distance, your car’s consumption in litres per 100 km and the pump price, what each person pays if you share the ride, road tax by engine capacity or electric motor power, and the cost of a drive across the Causeway to Johor Bahru.',
        'road tax, petrol, JB',
        [['Petrol', 'fuel'], ['Road tax', 'road-tax'], ['Johor Bahru', 'jb-']], [],
        [['Road tax & vehicles', [LTA]], ['Money & rates', [MAS]], ['Tax', [IRAS]]]),
    cat('tools', 'everyday-tools', 'Everyday tools', 'local',
        'Public holidays and long weekends, and other handy tools for everyday life.',
        'Handy tools for everyday life in Singapore, starting with the public holidays and long weekends of 2027. More tools are on the way — for now, see the full library.',
        'public holidays',
        [['Holidays', 'holiday']], [],
        [['Work & leave', [MOM]], ['Schools', [MOE]], ['Money & rates', [MAS]]]),
    cat('exam', 'psle-and-exams', 'PSLE & exams', 'local',
        'PSLE and GCE O-Level (SEAB) — how they are graded, with past papers checked against official answer keys when they are released. In preparation.',
        'Singapore national examinations — the PSLE (Primary School Leaving Examination) and the GCE O-Level (Singapore-Cambridge O-Level), run by MOE and SEAB. Past papers open here only when an official paper and its official answer key can be checked; until then they are marked “in preparation”.',
        'PSLE, O-Level', [], [],
        [['National examinations', [SEAB]], ['Schools & scoring', [MOE]], ['Health', [MOH]]], exam=True),
    cat('stock', 'investing', 'Investing', 'common',
        'Compound interest on a lump sum with monthly deposits.',
        'Investing calculators: see how a starting amount and regular deposits grow with compound interest. Past returns don’t guarantee future returns.',
        'compound interest', [], [],
        [['Money & rates', [MAS]], ['CPF', [CPF]], ['Tax', [IRAS]]]),
    cat('health', 'health-and-fitness', 'Health & fitness', 'common', 'BMI, calories, fitness and wellbeing calculators.',
        'Health, fitness and wellbeing calculators. Results are for information only and don’t replace advice from your doctor.', 'BMI, calories',
        folds=[['Healthcare', [MOH]]]),
    cat('baby', 'pregnancy-and-kids', 'Pregnancy & kids', 'common', 'Due dates, ovulation and the cost of raising children.',
        'Calculators for pregnancy and raising children.', 'due date, ovulation',
        folds=[['Healthcare', [MOH]]]),
    cat('math', 'maths-and-statistics', 'Maths & statistics', 'common', 'Percentages, fractions, geometry, statistics and more.',
        'Maths and statistics calculators that show each step.', 'percentage, fractions'),
    cat('sci', 'science-and-engineering', 'Science & engineering', 'common', 'Physics, chemistry and engineering formulae.',
        'Physics and chemistry calculators with the formulae shown.', 'Ohm’s law, density'),
    cat('tech', 'it-and-development', 'IT & development', 'common', 'Data sizes, passwords and tools for developers.',
        'Tools for tech work: data sizes, passwords, encoders and more.', 'bytes, password'),
    cat('conv', 'unit-converters', 'Unit converters', 'common', 'Convert length, weight, temperature and more.',
        'Everyday unit converters for metric measures.', 'km to miles, kg'),
    cat('games', 'games-and-sports', 'Games & sports', 'common', 'Football and badminton stats, game odds and quick browser games.',
        'Sports and game calculators that run right in your browser.', 'football, odds'),
    cat('ai', 'ai-and-business', 'AI & business', 'common', 'AI tool costs and numbers for businesses.',
        'Calculators for the cost of AI tools and other business maths.', 'AI cost'),
]
for c in D['categories']:
    c['icon'] = ic.get(c['id'], c['icon'])

# ------------------------------------------------------------------ 첫 화면 묶음
Z = lambda f: '/sg/%s.html' % f  # noqa
D['seasons'] = [
    {'months': [11, 12, 1], 'title': 'Year-end holidays & the new year', 'sd': 'What people are checking right now',
     'items': [Z('public-holidays-2027'), Z('jb-trip-cost-causeway-cameras'), Z('50-30-20-budget-calculator'), Z('income-tax-calculator')]},
    {'months': [2, 3, 4], 'title': 'Tax filing season', 'sd': 'What people are checking right now',
     'items': [Z('income-tax-calculator'), Z('cpf-contribution-calculator'), Z('gst-calculator'), Z('savings-goal-calculator')]},
    {'months': [5, 6, 7, 8, 9, 10], 'title': 'Mid-year money check', 'sd': 'What people are checking right now',
     'items': [Z('cpf-contribution-calculator'), Z('emergency-fund-calculator'), Z('road-tax-calculator'), Z('stamp-duty-calculator')]},
]
D['pick'] = None
D['topics'] = [
    {'name': 'Pay, tax & CPF', 'icon': 'ic-gw.svg', 'items': [Z('income-tax-calculator'), Z('cpf-contribution-calculator'), Z('overtime-pay-calculator'), Z('incomplete-month-salary-calculator')]},
    {'name': 'Buying property', 'icon': 'ic-estate.svg', 'items': [Z('stamp-duty-calculator'), Z('sellers-stamp-duty-calculator'), Z('rent-vs-buy-calculator'), Z('loan-amortization-calculator')]},
    {'name': 'Saving & retiring', 'icon': 'ic-save.svg', 'items': [Z('retirement-savings-calculator'), Z('savings-goal-calculator'), Z('emergency-fund-calculator'), Z('compound-interest-calculator')]},
    {'name': 'On the road', 'icon': 'ic-car.svg', 'items': [Z('road-tax-calculator'), Z('fuel-cost-calculator'), Z('jb-trip-cost-causeway-cameras')]},
]
D['flows'] = [
    {'title': 'Your pay', 'items': [Z('income-tax-calculator'), Z('cpf-contribution-calculator'), Z('overtime-pay-calculator')]},
    {'title': 'Joining or leaving a job', 'items': [Z('incomplete-month-salary-calculator'), Z('cpf-contribution-calculator'), Z('emergency-fund-calculator')]},
    {'title': 'Buying a home', 'items': [Z('stamp-duty-calculator'), Z('loan-amortization-calculator'), Z('sellers-stamp-duty-calculator')]},
    {'title': 'Rent or buy', 'items': [Z('savings-goal-calculator'), Z('rent-vs-buy-calculator'), Z('loan-amortization-calculator')]},
    {'title': 'Building your savings', 'items': [Z('emergency-fund-calculator'), Z('compound-interest-calculator'), Z('retirement-savings-calculator')]},
    {'title': 'Getting out of debt', 'items': [Z('50-30-20-budget-calculator'), Z('debt-payoff-calculator'), Z('inflation-calculator')]},
    {'title': 'Running a car', 'items': [Z('road-tax-calculator'), Z('fuel-cost-calculator'), Z('jb-trip-cost-causeway-cameras')]},
    {'title': 'Spending and prices', 'items': [Z('gst-calculator'), Z('currency-converter'), Z('inflation-calculator')]},
]

# ------------------------------------------------------------------ 화면 글자 (뉴질랜드 틀 → 싱가포르 영어)
S = copy.deepcopy(B['s'])
S.update({
    'search_main_ph': 'Try: income tax, CPF, GST',
    'main_h1_html': 'Singapore <em>Calculators</em> 2026',
    'main_lead': 'Income tax and CPF, GST, stamp duty, road tax and overtime pay — free, no sign-up, works on your phone.',
    'cnt_exams': 'exam papers',
    'mo_f2': 'Every line of the maths shown',
    'mo_f1a': 'Annual income (S$)', 'mo_f1a_v': 60000, 'mo_f1b': 'Year of Assessment 2027',
    'about': 'Calculators built on official Singapore rules and rates — IRAS for income tax, GST and stamp duty, the CPF Board for contribution rates, the Ministry of Manpower for overtime and salary rules, and LTA for road tax. The maths runs on your device, and there’s no sign-up.',
    'sec_cat_sd': 'Every category for Singapore',
    'insta_tip': 'Link copied — paste it into Instagram (Stories or bio).',
    'uses_default': ['Quick maths on your phone', 'Save it and compare later'],
    'tab_ex': 'Tables & guides',
    'cat_n_forms': ['calculator', 'calculators'],  # "1 calculator" (최종 검토 8, 아일랜드와 같음)
    'cnt_calcs_forms': ['calculator', 'calculators'],
    'faq': [
        ['Are the calculators free?', 'Yes. Every calculator is free and there’s no sign-up.'],
        ['Are my numbers sent anywhere?', 'No. The maths runs in your own browser.'],
        ['Where do the rules and rates come from?', 'From the official sources listed on each page — for example IRAS for income tax, GST and stamp duty, the CPF Board for CPF contribution rates, the Ministry of Manpower for overtime and incomplete-month salary, LTA for road tax and HDB for housing grants.'],
        ['Can I use the result as an official figure?', 'No. Results are estimates for planning, not tax, legal or financial advice. Always check with IRAS, the CPF Board, your employer, the agency in charge or a tax agent.'],
        ['How do I save a calculator?', 'Tap ☆ Save. It shows up under “My saved calculators” on this device.'],
        ['I found a mistake. How do I report it?', 'Use the “Report an error” page linked at the bottom of every page. We fix mistakes as fast as we can.'],
    ],
    'share_text': 'Check out this calculator:',
})
S['share_names'] = {'whatsapp': 'WhatsApp', 'facebook': 'Facebook', 'x': 'X', 'copy': 'Copy link', 'fav': '☆ Save',
                    'telegram': 'Telegram', 'instagram': 'Instagram', 'sms': 'SMS', 'email': 'Email'}
S['news_tabs'] = {'news': 'News', 'dates': 'Exam dates', 'notices': 'Updates'}
D['s'] = S

# ------------------------------------------------------------------ 시험 글자 (PSLE·O-Level — 지금은 '준비 중')
E = copy.deepcopy(B['exam'])


def _sub(v):
    if isinstance(v, str):
        for a, b in (('assessment schedules', 'answer keys'), ('assessment schedule', 'answer key'), ('Assessment schedule', 'Answer key'),
                     ('against the schedule', 'against the answer key'), ('NZQA', 'SEAB')):
            v = v.replace(a, b)
        return v
    if isinstance(v, list):
        return [_sub(x) for x in v]
    if isinstance(v, dict):
        return {k: _sub(x) for k, x in v.items()}
    return v


E = {k: _sub(v) for k, v in E.items()}
E.update({
    'home_h1_html': 'PSLE & GCE O-Level <b>past papers and official answer keys</b>',
    'home_lead': 'Singapore national examinations set by SEAB — the PSLE (Primary School Leaving Examination) and the GCE O-Level (Singapore-Cambridge O-Level). A paper opens here only once we can check it against an official answer key; until then it is marked “in preparation”.',
    'search_ph': 'Search: PSLE, O-Level…',
    'rows': [['National exams', 'group:outro,vestibular,servidor,policia,militar,professor,licenca']],
    'subjects': [],
    'links': [],
    'result_link': '',
    'groups': {'outro': 'National exams', 'vestibular': 'National exams', 'licenca': 'National exams', 'servidor': 'National exams',
               'policia': 'National exams', 'militar': 'National exams', 'professor': 'National exams'},
    'tabs': ['National exams', 'All exams'],
    'tabs_all': 'All exams',
    'names': {'psle': 'PSLE (Primary School Leaving Examination)', 'o-level': 'GCE O-Level (Singapore-Cambridge)'},
    'orgs': {'psle': 'MOE · SEAB', 'o-level': 'SEAB'},
    'ban_new': 'New: {exam} {year} answer keys',
    'ban_sub': 'Official answer keys for {n} papers',
    'about': 'We only link to past papers that come with an official answer key and check every answer against that key before a paper opens here. SEAB does not publish PSLE and O-Level papers with answer keys for free, so these exams are marked “in preparation” for now.',
    'chips_days': '',
    'e_self_note': 'Give yourself marks for each question by comparing your working with the official answer key and mark scheme.',
    'list_desc': 'Official {exam} past papers and answer keys ({org}). Sit the paper and check your answers against the answer key.',
    'faq': [['Where do the answers come from?', 'Only from official answer keys published by {org}. Withdrawn questions count as correct for everyone.'],
            ['Can I do just one question?', 'Yes. Each question has its own ▶ button, with the clock cut to match.'],
            ['Is the exam paper on this site?', 'No. We link to the official papers and answer keys ({org}). Keep the exam paper open next to you and mark your answers.']],
    't_home_title': 'PSLE & GCE O-Level past papers, SEAB | {site}',
    'files_col': 'Papers & answer keys',
    'gab': 'answer key',
    't_cad_h': ' — paper & answer key',
    'upcoming': [],
})
D['exam'] = E

# ------------------------------------------------------------------ 말 검사 (틀린 말이 남으면 멈춤)
_chk = copy.deepcopy(D)
_chk.pop('page_sub', None)  # 바꾸기 전 원래 글자(미국식 철자)가 들어 있음 — 검사에서 뺌
for _c in _chk['categories']:  # 세부 분류 맞추기 정규식(주소 낱말)은 화면에 안 보임
    _c['subcats'] = [x[0] for x in _c['subcats']]
blob = json.dumps(_chk, ensure_ascii=False)
txt = ' '.join(re.findall(r'"((?:[^"\\]|\\.)*)"', blob))
txt_noicon = re.sub(r'ic-[a-z]+\.svg|https?://\S+|/sg/[^\s"]+|/en/[^\s"]+', ' ', txt)
bad = []
if re.search(r'[\uac00-\ud7a3]', re.sub(r'"_note": "[^"]*"', '', blob)):
    bad.append('Korean')
US = r'\b(colors?|colored|programs?\b(?!me)|centers?|favorites?|favorited|organiz\w+|analyz\w+|amortiz\w+|licens(?:e|ed)\b|behaviors?|labors?|neighbors?|traveling|traveled|enroll\b|enrollment|catalog\b|fulfill\b|gray|percent\b|optimiz\w+|realiz\w+|recogniz\w+|customiz\w+|personaliz\w+|apologiz\w+|meters?\b|liters?\b|kilometers?)\b'
for m in re.finditer(US, txt_noicon, re.I):
    bad.append('US spelling: ' + m.group(0))
for w in ('KiwiSaver', 'PAYE', 'NCEA', 'Inland Revenue', 'Work and Income', 'NZTA', 'New Zealand', 'Kiwi', 'SARS', 'matric', 'Rand',
          'Holidays Act', 'rank score', 'Merit', 'Excellence', 'ACC', 'Medicare', '401', 'IRS', 'Social Security',
          'calculadora', 'Calculadora', 'gabarito', 'Gabarito', 'prova', 'vestibular ', 'Enem', 'ENEM', 'Dúvidas'):
    if re.search(r'(?<![\w/-])%s(?![\w-])' % re.escape(w).replace('Inland\\ Revenue', 'Inland\\ Revenue(?!\\ Authority\\ of\\ Singapore)'), txt_noicon):
        bad.append('wrong-country word: ' + w)
if bad:
    print('STOP — language check failed:', sorted(set(bad)))
    sys.exit(1)

out = os.path.join(HERE, 'sg.json')
json.dump(D, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, len(json.dumps(D)), '— language check OK')
