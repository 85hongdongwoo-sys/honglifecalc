"""아일랜드(/ie/) 나라 데이터 만들기 (2026-12-23) — 뉴질랜드 파일(nz.json, 영연방 영어 틀)을 틀로 읽어 아일랜드 영어로 바꿔 ie.json 을 씀.
고칠 때 이 파일을 고쳐 다시 돌리면 됨:  python3 build/redesign/data/_make_ie.py
아일랜드 폴더 /ie/ 의 22쪽(계산기·도구 21 + 정부 지원 안내 1)만 분야에 넣음(엔진이 /ie/ 만 읽음).
/ie/ 의 페이지는 모두 영어(en-IE, 안내 1쪽 en)라 빼는 페이지 없음.
시험(SEC 졸업·중등 시험, CAO 점수)은 ready.json 에 없어 '준비 중'.
마지막에 한글·뉴질랜드 낱말·미국식 철자가 남으면 멈춤."""
import copy, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
B = json.load(open(os.path.join(HERE, 'nz.json'), encoding='utf-8'))
D = {}

D.update({
    'cc': 'ie', 'lang': 'en-IE', 'country': 'Ireland', 'flag': '🇮🇪', 'site_name': 'Hong Life Calculators',
    'year': 2026, 'next_year': 2027, 'num_locale': 'en-IE',
    '_note': '아일랜드 영어(/ie/). 만드는 스크립트: data/_make_ie.py',
    'cat_dir': 'category', 'exam_dir': 'exams', 'notices_slug': 'updates.html', 'faq_slug': 'faq.html',
    # 첫 화면 예시 숫자: 아일랜드 표기(€45,000) — 쉼표
    'thousands_sep': ',',
    'bar': ['gw', 'tax', 'benefits', 'save', 'estate', 'money', 'car', 'tools', 'exam'],
    'g12': ['stock', 'health', 'baby', 'math', 'sci', 'tech', 'conv', 'games', 'ai'],
    'en_hubs': {'stock': '/en/money/', 'health': '/en/health/', 'baby': '/en/health/', 'math': '/en/math/', 'sci': '/en/science/',
                'tech': '/en/tech/', 'conv': '/en/convert/', 'games': '/en/sports/', 'ai': '/en/ai/', 'biz': '/en/biz/', 'tools': '/en/home/'},
    # 아일랜드: 왓츠앱 먼저 → 페이스북 → X → 링크 복사 (지시대로)
    'share': ['whatsapp', 'facebook', 'x', 'copy'],
    'visitors_api': None,
    'news': [],
    # 카드 설명이 원래 페이지 설명(미국식 철자 'amortization')을 그대로 쓰는 1쪽만 아일랜드 영어로
    'cards': {'/ie/loan-amortization-calculator.html': {'desc': 'Work out the monthly payment on any loan and see a year-by-year repayment schedule with the interest paid and the balance left.'}},
    'medical_cats': ['health', 'baby'],
    'medical_note': 'For information only — not medical advice. Please talk to your GP, midwife or pharmacist.',
    'legal_cats': ['gw', 'tax', 'benefits', 'estate', 'save', 'stock', 'money'],
    'legal_note': 'Estimates for planning only — not tax, legal or financial advice. Rules and rates change, so check with Revenue, the Department of Social Protection or Citizens Information, or talk to a tax adviser or financial adviser.',
})

# ------------------------------------------------------------------ 분야 넣기 (/ie/ 22쪽 전부 직접 지정)
D['rules'] = [['/ie/benefits/', 'benefits'], ['/ie/exams/', 'exam']]
D['example_prefixes'] = []
OV = {
    'gw': ['take-home-pay-calculator', 'minimum-wage-calculator', 'redundancy-calculator'],
    'tax': ['vat-calculator'],
    'benefits': ['maternity-benefit-calculator'],
    'save': ['savings-goal-calculator', 'retirement-savings-calculator', 'emergency-fund-calculator'],
    'stock': ['compound-interest-calculator'],
    'estate': ['stamp-duty-calculator', 'help-to-buy-calculator', 'rent-vs-buy-calculator'],
    'money': ['debt-payoff-calculator', 'loan-amortization-calculator', '50-30-20-budget-calculator', 'inflation-calculator'],
    'car': ['motor-tax-calculator', 'fuel-cost-calculator'],
    'tools': ['currency-converter', 'public-holidays-2027', 'aurora-forecast'],
}
D['overrides'] = {'/ie/%s.html' % f: cid for cid, fs in OV.items() for f in fs}
D['overrides']['/ie/benefits/'] = 'benefits'

# 카드·목록에 보일 짧은 이름 ('Calculator' 낱말 없이, 사람들이 실제로 찾는 짧은 말)
D['label_names'] = {
    '/ie/take-home-pay-calculator.html': 'Take-home pay 2026 (tax, USC, PRSI)',
    '/ie/minimum-wage-calculator.html': 'Minimum wage 2026',
    '/ie/redundancy-calculator.html': 'Statutory redundancy',
    '/ie/vat-calculator.html': 'VAT: add or remove',
    '/ie/maternity-benefit-calculator.html': 'Maternity Benefit 2026',
    '/ie/savings-goal-calculator.html': 'Savings goal',
    '/ie/retirement-savings-calculator.html': 'Retirement savings',
    '/ie/emergency-fund-calculator.html': 'Emergency fund',
    '/ie/compound-interest-calculator.html': 'Compound interest',
    '/ie/stamp-duty-calculator.html': 'Stamp duty 2026',
    '/ie/help-to-buy-calculator.html': 'Help to Buy',
    '/ie/rent-vs-buy-calculator.html': 'Rent or buy?',
    '/ie/debt-payoff-calculator.html': 'Debt payoff',
    '/ie/loan-amortization-calculator.html': 'Loan repayment schedule',
    '/ie/50-30-20-budget-calculator.html': '50/30/20 budget',
    '/ie/inflation-calculator.html': 'Inflation',
    '/ie/motor-tax-calculator.html': 'Motor tax 2026',
    '/ie/fuel-cost-calculator.html': 'Fuel cost per trip',
    '/ie/currency-converter.html': 'Euro exchange rates',
    '/ie/public-holidays-2027.html': 'Public holidays 2027',
    '/ie/aurora-forecast.html': 'Northern Lights tonight',
    '/ie/benefits/': 'Social welfare & benefits',
}

# 공식 기관 바로가기 — 첫 화면 주소만 (지시: revenue.ie, gov.ie, citizensinformation.ie, centralbank.ie, cso.ie, examinations.ie, hse.ie)
REV = ['Revenue', 'https://www.revenue.ie/']
GOV = ['gov.ie', 'https://www.gov.ie/']
CIT = ['Citizens Information', 'https://www.citizensinformation.ie/']
CBI = ['Central Bank of Ireland', 'https://www.centralbank.ie/']
CSO = ['Central Statistics Office (CSO)', 'https://www.cso.ie/']
SEC = ['State Examinations Commission', 'https://www.examinations.ie/']
HSE = ['HSE', 'https://www.hse.ie/']

D['folds_default'] = [['Tax', [REV]], ['Your rights', [CIT]], ['Government', [GOV]]]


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
        'Take-home pay after income tax, USC and PRSI, the national minimum wage and statutory redundancy — 2026 rules.',
        'Pay calculators for Ireland: work out your take-home pay after income tax, the Universal Social Charge (USC) and PRSI for 2026, turn the national minimum wage into weekly, monthly and yearly pay, and see what statutory redundancy comes to for your years of service.',
        'take-home pay, USC',
        [['Take-home pay', 'take-home'], ['Minimum wage', 'minimum-wage'], ['Redundancy', 'redundancy']], [],
        [['Tax on your pay', [REV]], ['Your rights at work', [CIT]], ['Government', [GOV]]]),
    cat('tax', 'tax-and-vat', 'Tax & VAT', 'local',
        'Add VAT to a price or take it out, at every Irish VAT rate.',
        'Tax calculators built on Revenue rules: add VAT to a price or work out how much VAT is inside a VAT-inclusive amount, at the standard, reduced and second reduced rates. Income tax, USC and PRSI on your pay are under Pay & work; stamp duty is under Home & property.',
        'VAT',
        [['VAT', 'vat']], [],
        [['VAT rates', [REV]], ['Your rights', [CIT]], ['Statistics', [CSO]]]),
    cat('benefits', 'social-welfare-and-benefits', 'Social welfare & benefits', 'local',
        'Maternity, Paternity and Parent’s Benefit, Child Benefit and the other main State supports.',
        'A guide to the main State supports in Ireland — from Child Benefit to Help to Buy, with links to the official pages — plus an estimate of Maternity, Paternity and Parent’s Benefit. Always check what you can get with the Department of Social Protection or Citizens Information.',
        'Maternity Benefit, Child Benefit',
        [['Maternity & parents', 'maternity'], ['Benefits', 'benefits']], [],
        [['Your entitlements', [CIT]], ['Government services', [GOV]], ['Tax credits', [REV]]]),
    cat('save', 'savings-and-pensions', 'Savings & pensions', 'local',
        'A savings goal with DIRT, retirement savings and an emergency fund.',
        'Savings calculators: how much to put away each month to reach a goal, with interest before or after DIRT, how big a pension pot you need to retire and how much to keep in an emergency fund.',
        'savings goal, DIRT',
        [['Goals', 'goal'], ['Retirement', 'retire'], ['Emergency fund', 'emergency']], [],
        [['Savings & deposits', [CBI]], ['Tax on savings (DIRT)', [REV]], ['Prices', [CSO]]]),
    cat('estate', 'home-and-property', 'Home & property', 'local',
        'Stamp duty on a home, the Help to Buy refund and whether renting or buying leaves you better off.',
        'Calculators for buying a home in Ireland: stamp duty at the residential and non-residential rates, the Help to Buy refund for first-time buyers of a new home, and whether renting or buying leaves you better off over the years.',
        'stamp duty, Help to Buy',
        [['Stamp duty', 'stamp'], ['Help to Buy', 'help-to-buy'], ['Rent or buy', 'rent']], [],
        [['Stamp duty & Help to Buy', [REV]], ['Mortgages', [CBI]], ['House prices', [CSO]]]),
    cat('money', 'debt-and-budget', 'Debt & budget', 'local',
        'Pay off a credit card or loan, a loan repayment schedule, a 50/30/20 budget and what inflation does to your money.',
        'Budget and debt calculators: how many months it takes to clear a credit card or personal loan, a year-by-year repayment schedule for any loan, a simple 50/30/20 split of your take-home pay and what inflation does to prices and your savings over time.',
        'debt payoff, budget',
        [['Debt', 'debt'], ['Loans', 'loan'], ['Budget', 'budget'], ['Inflation', 'inflation']], [],
        [['Borrowing & credit', [CBI]], ['Your money', [CIT]], ['Inflation', [CSO]]]),
    cat('biz', 'business', 'Business', 'local',
        'Calculators for small businesses and sole traders.',
        'Calculators for small businesses and sole traders. Our Irish business calculators are on the way — for now, see the full library.',
        'business'),
    cat('car', 'motoring-and-fuel', 'Motoring & fuel', 'local',
        'Annual motor tax by CO2 band and the fuel cost of any trip.',
        'Motoring calculators for Ireland: the annual motor tax for a private car registered from 2021 by its CO2 band, and the fuel cost of a trip from the distance, your car’s consumption in litres per 100 km and the price per litre — split between passengers if you share the drive.',
        'motor tax, fuel cost',
        [['Motor tax', 'motor-tax'], ['Fuel', 'fuel']], [],
        [['Government services', [GOV]], ['Your car', [CIT]], ['Fuel prices', [CSO]]]),
    cat('tools', 'everyday-tools', 'Everyday tools', 'local',
        'Euro exchange rates, the 2027 public holidays and tonight’s Northern Lights forecast.',
        'Handy tools for everyday life in Ireland: convert euros to sterling and other currencies at reference rates, plan your long weekends with the 2027 public holidays, and check the chance of seeing the Northern Lights tonight.',
        'currency, public holidays',
        [['Currency', 'currency'], ['Public holidays', 'holiday'], ['Northern Lights', 'aurora']], [],
        [['Exchange rates', [CBI]], ['Public holidays', [CIT]], ['Government', [GOV]]]),
    cat('exam', 'leaving-cert-and-exams', 'Leaving Cert & exams', 'local',
        'Leaving Cert (LC) and Junior Cycle (Junior Cert, JC) past papers and marking schemes from the SEC, and CAO points — in preparation.',
        'Leaving Certificate (Leaving Cert, LC) and Junior Cycle (Junior Cert, JC) past papers and marking schemes — Higher Level (HL), Ordinary Level (OL) and Common Level — are published by the State Examinations Commission (SEC), and CAO points are worked out from your Leaving Cert grades. Each paper is checked against the official source before it opens here.',
        'Leaving Cert, CAO points', [], [],
        [['Past papers', [SEC]], ['Education', [GOV]], ['Students', [CIT]]], exam=True),
    cat('stock', 'investing', 'Investing', 'common',
        'Compound interest on a lump sum with monthly deposits.',
        'Investing calculators: see how a starting amount and regular deposits grow with compound interest. Past returns don’t guarantee future returns.',
        'compound interest', [], [],
        [['Investor protection', [CBI]], ['Tax on investments', [REV]], ['Inflation', [CSO]]]),
    cat('health', 'health-and-fitness', 'Health & fitness', 'common', 'BMI, calories, fitness and wellbeing calculators.',
        'Health, fitness and wellbeing calculators. Results are for information only and don’t replace advice from your GP.', 'BMI, calories',
        folds=[['Health services', [HSE]], ['Your rights', [CIT]], ['Government', [GOV]]]),
    cat('baby', 'pregnancy-and-kids', 'Pregnancy & kids', 'common', 'Due dates, ovulation and the cost of raising children.',
        'Calculators for pregnancy and raising children.', 'due date, ovulation',
        folds=[['Pregnancy & baby', [HSE]], ['Family supports', [CIT]], ['Government', [GOV]]]),
    cat('math', 'maths-and-statistics', 'Maths & statistics', 'common', 'Percentages, fractions, geometry, statistics and more.',
        'Maths and statistics calculators that show each step.', 'percentage, fractions'),
    cat('sci', 'science-and-engineering', 'Science & engineering', 'common', 'Physics, chemistry and engineering formulas.',
        'Physics and chemistry calculators with the formulas shown.', 'Ohm’s law, density'),
    cat('tech', 'it-and-development', 'IT & development', 'common', 'Data sizes, passwords and tools for developers.',
        'Tools for tech work: data sizes, passwords, encoders and more.', 'bytes, password'),
    cat('conv', 'unit-converters', 'Unit converters', 'common', 'Convert length, weight, temperature and more.',
        'Everyday unit converters for metric and imperial measures.', 'km to miles, kg'),
    cat('games', 'games-and-sports', 'Games & sports', 'common', 'Sports stats, game odds and quick browser games.',
        'Sports and game calculators that run right in your browser.', 'odds, scores'),
    cat('ai', 'ai-and-business', 'AI & business', 'common', 'AI tool costs and numbers for businesses.',
        'Calculators for the cost of AI tools and other business maths.', 'AI cost'),
]
for c in D['categories']:
    c['icon'] = ic.get(c['id'], c['icon'])

# ------------------------------------------------------------------ 첫 화면 묶음 (아일랜드 세금 연도 = 달력 연도)
Z = lambda f: '/ie/%s.html' % f  # noqa
D['seasons'] = [
    {'months': [12, 1, 2], 'title': 'New tax year from 1 January', 'sd': 'What people are checking right now',
     'items': [Z('take-home-pay-calculator'), Z('minimum-wage-calculator'), Z('motor-tax-calculator'), Z('public-holidays-2027')]},
    {'months': [3, 4, 5], 'title': 'Buying a home this year', 'sd': 'What people are checking right now',
     'items': [Z('help-to-buy-calculator'), Z('stamp-duty-calculator'), Z('rent-vs-buy-calculator'), Z('savings-goal-calculator')]},
    {'months': [6, 7, 8], 'title': 'Summer holidays & travel', 'sd': 'What people are checking right now',
     'items': [Z('currency-converter'), Z('fuel-cost-calculator'), Z('50-30-20-budget-calculator'), Z('emergency-fund-calculator')]},
    {'months': [9, 10, 11], 'title': 'Autumn money check', 'sd': 'What people are checking right now',
     'items': [Z('take-home-pay-calculator'), Z('debt-payoff-calculator'), Z('retirement-savings-calculator'), Z('aurora-forecast')]},
]
D['pick'] = None
D['topics'] = [
    {'name': 'Pay & work', 'icon': 'ic-gw.svg', 'items': [Z('take-home-pay-calculator'), Z('minimum-wage-calculator'), Z('redundancy-calculator'), Z('maternity-benefit-calculator')]},
    {'name': 'Buying a home', 'icon': 'ic-estate.svg', 'items': [Z('help-to-buy-calculator'), Z('stamp-duty-calculator'), Z('rent-vs-buy-calculator'), Z('loan-amortization-calculator')]},
    {'name': 'Saving', 'icon': 'ic-save.svg', 'items': [Z('savings-goal-calculator'), Z('emergency-fund-calculator'), Z('compound-interest-calculator'), Z('retirement-savings-calculator')]},
    {'name': 'Motoring', 'icon': 'ic-car.svg', 'items': [Z('motor-tax-calculator'), Z('fuel-cost-calculator')]},
    {'name': 'Everyday', 'icon': 'ic-tools.svg', 'items': [Z('currency-converter'), Z('public-holidays-2027'), Z('aurora-forecast'), Z('vat-calculator')]},
]
D['flows'] = [
    {'title': 'Your pay', 'items': [Z('take-home-pay-calculator'), Z('minimum-wage-calculator'), Z('50-30-20-budget-calculator')]},
    {'title': 'Leaving or losing a job', 'items': [Z('redundancy-calculator'), Z('emergency-fund-calculator'), Z('take-home-pay-calculator')]},
    {'title': 'Having a baby', 'items': [Z('maternity-benefit-calculator'), '/ie/benefits/', Z('savings-goal-calculator')]},
    {'title': 'Buying a home', 'items': [Z('savings-goal-calculator'), Z('help-to-buy-calculator'), Z('stamp-duty-calculator'), Z('rent-vs-buy-calculator')]},
    {'title': 'Building your savings', 'items': [Z('emergency-fund-calculator'), Z('compound-interest-calculator'), Z('retirement-savings-calculator')]},
    {'title': 'Getting out of debt', 'items': [Z('debt-payoff-calculator'), Z('loan-amortization-calculator'), Z('inflation-calculator')]},
    {'title': 'Running a car', 'items': [Z('motor-tax-calculator'), Z('fuel-cost-calculator')]},
    {'title': 'Days off & trips', 'items': [Z('public-holidays-2027'), Z('currency-converter'), Z('aurora-forecast')]},
]

# ------------------------------------------------------------------ 화면 글자 (뉴질랜드 틀 → 아일랜드 영어)
S = copy.deepcopy(B['s'])
S.update({
    'search_main_ph': 'Try: USC, stamp duty, VAT',
    'main_h1_html': '<em>Calculators</em> for Ireland 2026',
    'main_lead': 'Take-home pay after tax, USC and PRSI, VAT, stamp duty, Help to Buy and motor tax — free, no sign-up, works on your mobile.',
    'cnt_exams': 'exam papers',
    'mo_f2': 'Every line of the maths shown',
    'mo_f1a': 'Annual salary (€)', 'mo_f1a_v': 45000, 'mo_f1b': 'Tax year 2026',
    'about': 'Calculators built on official Irish rules and rates — Revenue tax rates and credits, the national minimum wage, the Department of Social Protection’s weekly rates and the body behind each payment. The maths runs on your device, and there’s no sign-up.',
    'sec_cat_sd': 'Every category for Ireland',
    'insta_tip': 'Link copied — paste it into Instagram (Stories or bio).',
    'uses_default': ['Quick maths on your mobile', 'Save it and compare later'],
    'tab_ex': 'Tables & guides',
    'cat_n_forms': ['calculator', 'calculators'],
    'cnt_calcs_forms': ['calculator', 'calculators'],
    'faq': [
        ['Are the calculators free?', 'Yes. Every calculator is free and there’s no sign-up.'],
        ['Are my numbers sent anywhere?', 'No. The maths runs in your own browser.'],
        ['Where do the rules and rates come from?', 'From the official sources listed on each page — for example Revenue for income tax, USC, VAT, stamp duty and Help to Buy, the Department of Social Protection for benefits and PRSI, and Citizens Information for your rights at work.'],
        ['Can I use the result as an official figure?', 'No. Results are estimates for planning, not tax, legal or financial advice. Always check with Revenue, your employer, the Department of Social Protection or a tax adviser.'],
        ['How do I save a calculator?', 'Tap ☆ Save. It shows up under “My saved calculators” on this device.'],
        ['I found a mistake. How do I report it?', 'Use the “Report an error” page linked at the bottom of every page. We fix mistakes as fast as we can.'],
    ],
    'share_text': 'Have a look at this calculator:',
})
S['share_names'] = {'whatsapp': 'WhatsApp', 'facebook': 'Facebook', 'x': 'X', 'copy': 'Copy link', 'fav': '☆ Save',
                    'telegram': 'Telegram', 'instagram': 'Instagram', 'sms': 'Text', 'email': 'Email'}
S['news_tabs'] = {'news': 'News', 'dates': 'Exam dates', 'notices': 'Updates'}
D['s'] = S

# ------------------------------------------------------------------ 시험 글자 (SEC 졸업·중등 시험, CAO — 지금은 '준비 중')
E = copy.deepcopy(B['exam'])
for k in ('part_sub', 'notes', 'cad_rx', 'cad_lower', 'names', 'orgs'):
    E.pop(k, None)


def sch(v):  # 뉴질랜드 'assessment schedule' → 아일랜드 'marking scheme'
    if isinstance(v, str):
        v = v.replace('assessment schedules', 'marking schemes').replace('assessment schedule', 'marking scheme')
        v = v.replace('Assessment schedules', 'Marking schemes').replace('Assessment schedule', 'Marking scheme')
        v = re.sub(r'\bschedule\b', 'marking scheme', v)
        v = v.replace('papers & schedules', 'papers & marking schemes')
        return v
    if isinstance(v, list):
        return [sch(x) for x in v]
    if isinstance(v, dict):
        return {k: sch(x) for k, x in v.items()}
    return v


E = {k: sch(v) for k, v in E.items()}
E.update({
    'home_h1_html': 'Leaving Cert (LC) & Junior Cert (JC) <b>past papers and marking schemes</b>',
    'home_lead': 'Leaving Certificate (Leaving Cert, LC) and Junior Cycle (Junior Cert, JC) past papers and marking schemes from the State Examinations Commission (SEC) — Higher Level (HL), Ordinary Level (OL) and Common Level papers — plus CAO points. We check each paper against the official source first — papers marked “in preparation” open here once they’ve been checked.',
    'search_ph': 'Search: LC, JC, CAO…',
    'rows': [['State exams', 'group:outro'], ['College entry', 'group:vestibular']],
    'subjects': [],
    'links': [],
    'result_link': '',
    'groups': {'outro': 'State exams', 'vestibular': 'College entry (CAO)', 'licenca': 'Other exams', 'servidor': 'Other exams',
               'policia': 'Other exams', 'militar': 'Other exams', 'professor': 'Other exams'},
    'tabs': ['State exams', 'College entry (CAO)', 'All exams'],
    'tabs_all': 'All exams',
    # 사람들이 실제로 찾는 짧은 이름·약칭을 같이 (Leaving Cert / LC, Junior Cert / JC, SEC, CAO) — 제목이 길어지지 않게
    'names': {'leaving-certificate-sec': 'Leaving Cert (LC)', 'junior-cycle-sec': 'Junior Cycle (Junior Cert, JC)',
              'leaving-cert-cao-points': 'CAO points (Leaving Cert)'},
    'orgs': {'leaving-certificate-sec': 'State Examinations Commission (SEC)', 'junior-cycle-sec': 'State Examinations Commission (SEC)',
             'leaving-cert-cao-points': 'CAO · SEC'},
    'ban_new': 'New: {exam} {year} marking schemes',
    'ban_sub': 'Official marking schemes for {n} papers',
    'about': 'We link to the past papers and marking schemes published by the State Examinations Commission and check them against the official source before they open here. Most Leaving Cert and Junior Cycle questions are written answers, so a paper only opens for instant marking where the official marking scheme gives exact answers; written parts open in the writing window with the official marking scheme. You can sit a paper with the real time limit — no sign-up.',
    'files_col': 'Papers & marking schemes',
    'list_h1': '{exam} <b>past papers & marking schemes</b> {y0}–{y1}',
    'list_title': '{exam} past papers and marking schemes {y0}–{y1}',
    'list_desc': 'Official {exam} past papers and marking schemes from the {org} — Higher Level (HL) and Ordinary Level (OL) where the subject has them. Sit the paper and check your answers against the marking scheme.',
    'chips_days': 'June',
    'round_title': '{exam} {year}: official paper and marking scheme',
    'round_desc': 'Official {exam} {year} paper with the {org} marking scheme.',
    'round_h1': '{exam} {year} <b>paper & marking scheme</b>',
    'round_lead': '{exam} {year} paper and marking scheme ({org}). ▶ opens an answer sheet with the clock set to the real time limit.',
    'file_gab': 'Marking scheme',
    'file_essay': 'Written answers — see the exam paper',
    'annulled': 'withdrawn',
    'open_item': 'not marked',
    'gab': 'marking scheme',
    'src': 'Source: {org} — official past papers and marking schemes. The files open from the official website.',
    'faq': [['Where do the answers come from?', 'From the official marking schemes published by {org}. Withdrawn questions count as correct for everyone.'],
            ['Can I do just one question?', 'Yes. Each question has its own ▶ button, with the clock cut to match.'],
            ['Is the exam paper on this site?', 'No. We link to the official papers and marking schemes ({org}). Keep the exam paper open next to you and mark your answers.']],
    'e_open_rubric': 'Official marking scheme',
    'e_self_h': 'Mark it yourself with the official marking scheme',
    'e_self_note': 'Give yourself marks for each part by comparing your answer with the official marking scheme.',
    'e_total': 'Estimated marks',
    't_home_title': 'Leaving Cert (LC) & Junior Cert (JC) past papers, marking schemes | {site}',
    'upcoming': [],  # 공식 날짜 자료 없음 → 숨김
})
D['exam'] = E

# ------------------------------------------------------------------ 검사: 한글·뉴질랜드 낱말·미국식 철자·다른 나라 주소가 남으면 멈춤
txt = json.dumps({k: v for k, v in D.items() if k != '_note'}, ensure_ascii=False)
assert not re.search(r'[\uac00-\ud7a3]', txt), 'Korean in data'
bad = [w for w in ('New Zealand', 'Kiwi', 'NZQA', 'NCEA', 'Inland Revenue', 'IRD', 'GST', 'Work and Income', 'Holidays Act', 'NZTA',
                   'RUC', 'Auckland', 'rank score', 'Achieved', 'Merit', 'Excellence', 'assessment schedule', 'StudyLink', 'Sorted',
                   'Calculadora', 'Gabarito', 'provas', 'Mais ▾', 'Todas', 'kilojoule', 'rugby, netball', '$', 'USD')
       if w in txt]
assert not bad, bad
# 미국식 철자 (아일랜드·영국식만)
SKIP = {'id', 'icon', 'slug', 'bar', 'g12', 'rules', 'overrides', 'en_hubs', 'example_prefixes', 'cc', 'lang', 'num_locale', 'cat_dir', 'exam_dir',
        'notices_slug', 'faq_slug', 'solve_slug', 'essay_slug', 'groups_keys'}


def vis(o, k=None):  # 화면에 보이는 글자만 (주소·열쇠 이름 빼고)
    if k in SKIP:
        return []
    if isinstance(o, str):
        return [] if re.match(r'^(/|https?://)', o) else [o]
    if isinstance(o, list):
        return [x for v in o for x in vis(v)]
    if isinstance(o, dict):
        return [x for kk, v in o.items() for x in vis(v, kk)]
    return []


vtxt = ' | '.join(vis({k: v for k, v in D.items() if k not in ('_note', 'label_names')}) + list(D['label_names'].values()))
us = re.findall(r'\b(color\w*|favorite\w*|center\w*|organiz\w+|analyz\w+|amortiz\w+|license\b|program\b|labor\b|apartment\w*|cell ?phone|vacation\w*|zip code|gas station|math\b|realtor|check out)', vtxt, re.I)
assert not us, us
for u in re.findall(r'"(/[a-z]{2,3}/[^"]*)"', txt):
    assert u.startswith('/ie/') or u.startswith('/en/') or u.startswith('/report-error'), u
ART = '/home/claude/_site/assets/art'
if os.path.isdir(ART):
    for ic_ in [c['icon'] for c in D['categories']] + [t['icon'] for t in D['topics']]:
        assert os.path.exists(os.path.join(ART, ic_)), ic_
SITE = '/home/claude/_site/ie'
if os.path.isdir(SITE):  # 지정한 주소가 실제로 있는지
    for u in list(D['overrides']) + list(D['label_names']):
        p = os.path.join('/home/claude/_site', u.strip('/'))
        assert os.path.exists(p if u.endswith('.html') else os.path.join(p, 'index.html')), u
out = os.path.join(HERE, 'ie.json')
json.dump(D, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, len(txt))
