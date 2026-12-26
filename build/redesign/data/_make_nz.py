"""뉴질랜드(/nz/) 나라 데이터 만들기 (2026-12-23) — 남아공 파일(za.json, 영연방 영어 틀)을 틀로 쓰고 뉴질랜드 영어로 바꿔 nz.json 을 씀.
고칠 때 이 파일을 고쳐 다시 돌리면 됨:  python3 build/redesign/data/_make_nz.py
뉴질랜드 폴더 /nz/ 의 계산기 18개 + 정부 지원 안내 1개만 분야에 넣음(엔진이 /nz/ 만 읽음). 시험(NCEA)은 ready.json 에 없어 '준비 중'."""
import copy, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
B = json.load(open(os.path.join(HERE, 'za.json'), encoding='utf-8'))
D = {}

D.update({
    'cc': 'nz', 'lang': 'en-NZ', 'country': 'New Zealand', 'flag': '🇳🇿', 'site_name': 'Hong Life Calculators',
    'year': 2026, 'next_year': 2027, 'num_locale': 'en-NZ',
    '_note': '뉴질랜드 영어(/nz/). 만드는 스크립트: data/_make_nz.py',
    'cat_dir': 'category', 'exam_dir': 'exams', 'notices_slug': 'updates.html', 'faq_slug': 'faq.html',
    # 첫 화면 예시 숫자: 뉴질랜드 표기($65,000) — 쉼표
    'thousands_sep': ',',
    'bar': ['gw', 'tax', 'benefits', 'save', 'estate', 'money', 'car', 'exam'],
    'g12': ['stock', 'health', 'baby', 'math', 'sci', 'tech', 'conv', 'games', 'ai'],
    'en_hubs': {'stock': '/en/money/', 'health': '/en/health/', 'baby': '/en/health/', 'math': '/en/math/', 'sci': '/en/science/',
                'tech': '/en/tech/', 'conv': '/en/convert/', 'games': '/en/sports/', 'ai': '/en/ai/', 'biz': '/en/biz/', 'tools': '/en/home/'},
    # 뉴질랜드에서 많이 쓰는 순서: 페이스북 → 왓츠앱 → X → 링크 복사 (지시대로)
    'share': ['facebook', 'whatsapp', 'x', 'copy'],
    'visitors_api': None,
    'news': [],
    'cards': {},
    'medical_cats': ['health', 'baby'],
    'medical_note': 'For information only — not medical advice. Please talk to your GP, midwife or other health professional.',
    'legal_cats': ['gw', 'tax', 'benefits', 'estate', 'save', 'stock', 'money'],
    'legal_note': 'Estimates for planning only — not tax, legal or financial advice. Rules and rates change, so check with Inland Revenue, Employment New Zealand or Work and Income, or talk to a tax agent or financial adviser.',
})

# ------------------------------------------------------------------ 분야 넣기 (/nz/ 페이지 19개 전부 직접 지정)
D['rules'] = [['/nz/benefits/', 'benefits'], ['/nz/exams/', 'exam']]
D['example_prefixes'] = []
OV = {
    'gw': ['take-home-pay-calculator', 'minimum-wage-calculator', 'holiday-pay-calculator', 'public-holiday-pay-calculator'],
    'tax': ['gst-calculator'],
    'benefits': ['paid-parental-leave-calculator'],
    'save': ['kiwisaver-calculator', 'retirement-savings-calculator', 'savings-goal-calculator', 'emergency-fund-calculator'],
    'stock': ['compound-interest-calculator'],
    'estate': ['rent-vs-buy-calculator', 'loan-amortization-calculator'],
    'money': ['debt-payoff-calculator', '50-30-20-budget-calculator', 'inflation-calculator'],
    'car': ['fuel-cost-calculator', 'road-user-charges-calculator'],
}
D['overrides'] = {'/nz/%s.html' % f: cid for cid, fs in OV.items() for f in fs}
D['overrides']['/nz/benefits/'] = 'benefits'

# 카드·목록에 보일 짧은 이름 ('Calculator' 낱말 없이, 사람들이 실제로 찾는 말)
D['label_names'] = {
    '/nz/take-home-pay-calculator.html': 'Take-home pay (PAYE) 2026/27',
    '/nz/minimum-wage-calculator.html': 'Minimum wage 2026',
    '/nz/holiday-pay-calculator.html': '8% holiday pay',
    '/nz/public-holiday-pay-calculator.html': 'Public holiday pay',
    '/nz/gst-calculator.html': 'GST: add or remove 15%',
    '/nz/paid-parental-leave-calculator.html': 'Paid parental leave 2026',
    '/nz/kiwisaver-calculator.html': 'KiwiSaver contributions',
    '/nz/retirement-savings-calculator.html': 'Retirement savings',
    '/nz/savings-goal-calculator.html': 'Savings goal',
    '/nz/emergency-fund-calculator.html': 'Emergency fund',
    '/nz/compound-interest-calculator.html': 'Compound interest',
    '/nz/rent-vs-buy-calculator.html': 'Rent or buy?',
    '/nz/loan-amortization-calculator.html': 'Loan repayment schedule',
    '/nz/debt-payoff-calculator.html': 'Debt payoff',
    '/nz/50-30-20-budget-calculator.html': '50/30/20 budget',
    '/nz/inflation-calculator.html': 'Inflation',
    '/nz/fuel-cost-calculator.html': 'Fuel cost per trip',
    '/nz/road-user-charges-calculator.html': 'Road user charges (RUC)',
    '/nz/benefits/': 'Government support & benefits',
}

# 공식 기관 바로가기 — 뉴질랜드 페이지 본문에 이미 걸려 있는 공식 주소 위주 (이 작업 환경에서는 열어 보지 못함, 검토 때 확인)
IRD = ['Inland Revenue (IRD)', 'https://www.ird.govt.nz']
IRD_GST = ['IRD — GST', 'https://www.ird.govt.nz/gst']
IRD_KS = ['IRD — KiwiSaver', 'https://www.ird.govt.nz/kiwisaver']
IRD_PPL = ['IRD — paid parental leave', 'https://ird.govt.nz/paid-parental-leave/working-out-your-entitlement/employees']
IRD_RWT = ['IRD — tax on interest (RWT)', 'https://www.ird.govt.nz/income-tax/withholding-taxes/resident-withholding-tax-rwt/using-the-right-rwt-tax-rate']
ENZ_HOL = ['Employment NZ — annual holidays', 'https://www.employment.govt.nz/leave-and-holidays/annual-holidays/']
ENZ_PH = ['Employment NZ — public holidays', 'https://www.employment.govt.nz/leave-and-holidays/public-holidays/']
ENZ_MW = ['Employment NZ — minimum wage', 'https://www.employment.govt.nz/news-and-updates/minimum-wage-is-increasing-on-1-april-2026']
HOLACT = ['Holidays Act 2003', 'https://www.legislation.govt.nz/act/public/2003/0129/latest/whole.html']
WINZ = ['Work and Income', 'https://www.workandincome.govt.nz']
RBNZ = ['Reserve Bank of New Zealand', 'https://www.rbnz.govt.nz/']
SORTED = ['Sorted — money guides', 'https://sorted.org.nz/']
STATS = ['Stats NZ — consumers price index', 'https://www.stats.govt.nz/']
NZTA_RUC = ['NZTA — RUC rates', 'https://www.nzta.govt.nz/vehicles/road-user-charges/ruc-rates-and-transaction-fees']
NZTA_EV = ['NZTA — RUC for electric vehicles', 'https://nzta.govt.nz/vehicles/road-user-charges/ruc-for-electric-vehicles']
NZQA = ['NZQA — NCEA', 'https://www.nzqa.govt.nz/']
NZQA_91262 = ['NZQA — Calculus 91262 papers', 'https://www.nzqa.govt.nz/ncea/assessment/view-detailed.do?standardNumber=91262']
UOA_RANK = ['University of Auckland — rank scores', 'https://www.auckland.ac.nz/en/study/applications-and-admissions/entry-requirements/rank-scores.html']
STUDYLINK = ['StudyLink — student loans and allowances', 'https://www.studylink.govt.nz/']

D['folds_default'] = [['Tax', [IRD, IRD_GST]], ['Work & pay', [ENZ_HOL, ENZ_MW]], ['Support', [WINZ, IRD_PPL]]]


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
        'Take-home pay after PAYE, ACC and KiwiSaver, the minimum wage, 8% holiday pay and public holiday pay — 2026/27 rules.',
        'Pay calculators for New Zealand: work out your take-home pay after PAYE, the ACC earners’ levy and KiwiSaver for the 2026/27 tax year, turn the minimum wage into weekly and yearly pay, and see what 8% holiday pay and working on a public holiday come to under the Holidays Act 2003.',
        'take-home pay, holiday pay',
        [['Take-home pay', 'take-home|paye'], ['Minimum wage', 'minimum-wage'], ['Holiday pay', 'holiday']], [],
        [['Tax on your pay', [IRD, IRD_KS]], ['Holidays & leave', [ENZ_HOL, ENZ_PH]], ['Law & minimum wage', [HOLACT, ENZ_MW]]]),
    cat('tax', 'tax-and-gst', 'Tax & GST', 'local',
        'Add 15% GST to a price or take it out of a GST-inclusive price.',
        'Tax calculators built on Inland Revenue rules: add 15% GST to a price, or work out how much GST is inside a GST-inclusive amount (price × 3 ÷ 23). PAYE on your pay is under Pay & work.',
        'GST',
        [['GST', 'gst']], [],
        [['GST', [IRD_GST]], ['Inland Revenue', [IRD]], ['Tax on interest', [IRD_RWT]]]),
    cat('benefits', 'support-and-benefits', 'Support & benefits', 'local',
        'Paid parental leave, Working for Families, Jobseeker Support and other government payments.',
        'A guide to the main government support in New Zealand — Working for Families, Jobseeker Support and other Work and Income payments — plus a paid parental leave estimate. Always check what you can get with Work and Income or Inland Revenue.',
        'parental leave, Working for Families',
        [['Parental leave', 'parental'], ['Benefits', 'benefits']], [],
        [['Benefits', [WINZ]], ['Paid parental leave', [IRD_PPL]], ['Students', [STUDYLINK]]]),
    cat('save', 'kiwisaver-and-savings', 'KiwiSaver & savings', 'local',
        'KiwiSaver contributions, retirement savings, a savings goal and an emergency fund.',
        'Savings calculators: your KiwiSaver contributions from you, your employer and the government, how big a nest egg you need to retire, how much to put away each month to reach a goal and how much to keep in an emergency fund.',
        'KiwiSaver, savings goal',
        [['KiwiSaver', 'kiwisaver'], ['Retirement', 'retire'], ['Goals', 'goal'], ['Emergency fund', 'emergency']], [],
        [['KiwiSaver', [IRD_KS]], ['Money guides', [SORTED]], ['Interest rates', [RBNZ]]]),
    cat('estate', 'home-and-mortgage', 'Home & mortgage', 'local',
        'Rent or buy, and a repayment schedule for a mortgage or any other loan.',
        'Calculators for buying a home: whether renting or buying leaves you better off over the years, and a repayment schedule that shows how much of each payment goes on interest and how much pays down your mortgage or loan.',
        'rent or buy, mortgage repayments',
        [['Rent or buy', 'rent'], ['Repayments', 'amortization|loan']], [],
        [['Interest rates', [RBNZ]], ['Money guides', [SORTED]], ['Inflation', [STATS]]]),
    cat('money', 'debt-and-budget', 'Debt & budget', 'local',
        'Pay off a credit card or loan, a 50/30/20 budget and what inflation does to your money.',
        'Budget and debt calculators: how many months it takes to pay off a credit card or personal loan, a simple 50/30/20 split of your take-home pay and what inflation does to prices and your savings over time.',
        'debt payoff, budget, inflation',
        [['Debt', 'debt'], ['Budget', 'budget'], ['Inflation', 'inflation']], [],
        [['Money guides', [SORTED]], ['Inflation', [STATS]], ['Interest rates', [RBNZ]]]),
    cat('biz', 'business', 'Business', 'local',
        'Calculators for small businesses and sole traders.',
        'Calculators for small businesses and sole traders. Our New Zealand business calculators are on the way — for now, see the full library.',
        'business'),
    cat('car', 'cars-and-fuel', 'Cars & fuel', 'local',
        'Fuel cost for any trip and road user charges (RUC) for EVs, plug-in hybrids and diesel vehicles.',
        'Car calculators for New Zealand: the fuel cost of a trip from the distance, your car’s consumption in litres per 100 km and the price per litre, what each person pays if you share the ride, and road user charges (RUC) for electric, plug-in hybrid and diesel vehicles.',
        'fuel cost, RUC',
        [['Fuel', 'fuel'], ['Road user charges', 'road-user']], [],
        [['RUC rates', [NZTA_RUC]], ['EVs', [NZTA_EV]], ['Inflation', [STATS]]]),
    cat('tools', 'everyday-tools', 'Everyday tools', 'local',
        'Handy tools for everyday life.',
        'Handy tools for everyday life. More New Zealand tools are on the way — for now, see the full library.',
        'tools'),
    cat('exam', 'ncea-and-exams', 'NCEA & exams', 'local',
        'NCEA past exam papers and assessment schedules from NZQA, and the rank score for university entry — in preparation.',
        'NCEA past exam papers and assessment schedules published by NZQA, plus how universities work out a rank score from your NCEA results. Each paper is checked against the official source before it opens here.',
        'NCEA, rank score', [], [],
        [['Past exams', [NZQA_91262, NZQA]], ['University entry', [UOA_RANK]], ['Student support', [STUDYLINK]]], exam=True),
    cat('stock', 'investing', 'Investing', 'common',
        'Compound interest on a lump sum with monthly deposits.',
        'Investing calculators: see how a starting amount and regular deposits grow with compound interest. Past returns don’t guarantee future returns.',
        'compound interest', [], [],
        [['Money guides', [SORTED]], ['Interest rates', [RBNZ]], ['Tax on interest', [IRD_RWT]]]),
    cat('health', 'health-and-fitness', 'Health & fitness', 'common', 'BMI, kilojoules, fitness and wellbeing calculators.',
        'Health, fitness and wellbeing calculators. Results are for information only and don’t replace advice from your GP.', 'BMI, kilojoules'),
    cat('baby', 'pregnancy-and-kids', 'Pregnancy & kids', 'common', 'Due dates, ovulation and the cost of raising children.',
        'Calculators for pregnancy and raising children.', 'due date, ovulation'),
    cat('math', 'maths-and-statistics', 'Maths & statistics', 'common', 'Percentages, fractions, geometry, statistics and more.',
        'Maths and statistics calculators that show each step.', 'percentage, fractions'),
    cat('sci', 'science-and-engineering', 'Science & engineering', 'common', 'Physics, chemistry and engineering formulas.',
        'Physics and chemistry calculators with the formulas shown.', 'Ohm’s law, density'),
    cat('tech', 'it-and-development', 'IT & development', 'common', 'Data sizes, passwords and tools for developers.',
        'Tools for tech work: data sizes, passwords, encoders and more.', 'bytes, password'),
    cat('conv', 'unit-converters', 'Unit converters', 'common', 'Convert length, weight, temperature and more.',
        'Everyday unit converters for metric measures.', 'km to miles, kg'),
    cat('games', 'games-and-sports', 'Games & sports', 'common', 'Rugby, netball and cricket stats, game odds and quick browser games.',
        'Sports and game calculators that run right in your browser.', 'rugby, odds'),
    cat('ai', 'ai-and-business', 'AI & business', 'common', 'AI tool costs and numbers for businesses.',
        'Calculators for the cost of AI tools and other business maths.', 'AI cost'),
]
for c in D['categories']:
    c['icon'] = ic.get(c['id'], c['icon'])

# ------------------------------------------------------------------ 첫 화면 묶음
Z = lambda f: '/nz/%s.html' % f  # noqa
D['seasons'] = [
    {'months': [11, 12, 1], 'title': 'Summer holidays & Christmas', 'sd': 'What people are checking right now',
     'items': [Z('public-holiday-pay-calculator'), Z('holiday-pay-calculator'), Z('50-30-20-budget-calculator'), Z('fuel-cost-calculator')]},
    {'months': [2, 3, 4], 'title': 'New tax year from 1 April', 'sd': 'What people are checking right now',
     'items': [Z('take-home-pay-calculator'), Z('minimum-wage-calculator'), Z('kiwisaver-calculator'), Z('gst-calculator')]},
    {'months': [5, 6, 7, 8, 9, 10], 'title': 'Mid-year money check', 'sd': 'What people are checking right now',
     'items': [Z('take-home-pay-calculator'), Z('paid-parental-leave-calculator'), Z('emergency-fund-calculator'), Z('road-user-charges-calculator')]},
]
D['pick'] = None
D['topics'] = [
    {'name': 'Pay & work', 'icon': 'ic-gw.svg', 'items': [Z('take-home-pay-calculator'), Z('minimum-wage-calculator'), Z('holiday-pay-calculator'), Z('public-holiday-pay-calculator')]},
    {'name': 'KiwiSaver & saving', 'icon': 'ic-save.svg', 'items': [Z('kiwisaver-calculator'), Z('savings-goal-calculator'), Z('emergency-fund-calculator'), Z('compound-interest-calculator')]},
    {'name': 'Buying a home', 'icon': 'ic-estate.svg', 'items': [Z('rent-vs-buy-calculator'), Z('loan-amortization-calculator'), Z('retirement-savings-calculator')]},
    {'name': 'On the road', 'icon': 'ic-car.svg', 'items': [Z('fuel-cost-calculator'), Z('road-user-charges-calculator')]},
]
D['flows'] = [
    {'title': 'Your pay', 'items': [Z('take-home-pay-calculator'), Z('kiwisaver-calculator'), Z('minimum-wage-calculator')]},
    {'title': 'Time off work', 'items': [Z('holiday-pay-calculator'), Z('public-holiday-pay-calculator'), Z('paid-parental-leave-calculator')]},
    {'title': 'Buying a home', 'items': [Z('savings-goal-calculator'), Z('rent-vs-buy-calculator'), Z('loan-amortization-calculator')]},
    {'title': 'Building your savings', 'items': [Z('emergency-fund-calculator'), Z('compound-interest-calculator'), Z('retirement-savings-calculator')]},
    {'title': 'Getting out of debt', 'items': [Z('50-30-20-budget-calculator'), Z('debt-payoff-calculator'), Z('inflation-calculator')]},
    {'title': 'Running a car', 'items': [Z('fuel-cost-calculator'), Z('road-user-charges-calculator')]},
]

# ------------------------------------------------------------------ 화면 글자 (남아공 틀 → 뉴질랜드 영어)
S = copy.deepcopy(B['s'])
S.update({
    'search_main_ph': 'Try: PAYE, GST, KiwiSaver',
    'main_h1_html': 'New Zealand <em>Calculators</em> 2026/27',
    'main_lead': 'Take-home pay after PAYE, KiwiSaver, GST, holiday pay and road user charges — free, no sign-up, works on your phone.',
    'cnt_exams': 'exam papers',
    'mo_f2': 'Every line of the maths shown',
    'mo_f1a': 'Annual salary ($)', 'mo_f1a_v': 65000, 'mo_f1b': 'Tax year from 1 April',
    'about': 'Calculators built on official New Zealand rules and rates — Inland Revenue tax rates, the Holidays Act 2003, the minimum wage set each year and the agency behind each payment. The maths runs on your device, and there’s no sign-up.',
    'sec_cat_sd': 'Every category for New Zealand',
    'insta_tip': 'Link copied — paste it into Instagram (Stories or bio).',
    'uses_default': ['Quick maths on your phone', 'Save it and compare later'],
    'tab_ex': 'Tables & guides',
    'faq': [
        ['Are the calculators free?', 'Yes. Every calculator is free and there’s no sign-up.'],
        ['Are my numbers sent anywhere?', 'No. The maths runs in your own browser.'],
        ['Where do the rules and rates come from?', 'From the official sources listed on each page — for example Inland Revenue for PAYE, GST and KiwiSaver, Employment New Zealand and the Holidays Act 2003 for holiday pay, NZTA for road user charges and Work and Income for benefits.'],
        ['Can I use the result as an official figure?', 'No. Results are estimates for planning, not tax, legal or financial advice. Always check with Inland Revenue, your employer, the agency in charge or a tax agent.'],
        ['How do I save a calculator?', 'Tap ☆ Save. It shows up under “My saved calculators” on this device.'],
        ['I found a mistake. How do I report it?', 'Use the “Report an error” page linked at the bottom of every page. We fix mistakes as fast as we can.'],
    ],
    'share_text': 'Check out this calculator:',
})
S['share_names'] = {'whatsapp': 'WhatsApp', 'facebook': 'Facebook', 'x': 'X', 'copy': 'Copy link', 'fav': '☆ Save',
                    'telegram': 'Telegram', 'instagram': 'Instagram', 'sms': 'Text', 'email': 'Email'}
S['news_tabs'] = {'news': 'News', 'dates': 'Exam dates', 'notices': 'Updates'}
D['s'] = S

# ------------------------------------------------------------------ 시험 글자 (NCEA — 지금은 '준비 중')
E = copy.deepcopy(B['exam'])
for k in ('part_sub', 'notes', 'cad_rx', 'cad_lower', 'names', 'orgs'):
    E.pop(k, None)
E.update({
    'home_h1_html': 'NCEA & exams <b>past papers and assessment schedules</b>',
    'home_lead': 'NCEA past exam papers and assessment schedules from NZQA. We check each paper against the official source first — papers marked “in preparation” open here once they’ve been checked.',
    'search_ph': 'Search exams: NCEA, rank score…',
    'rows': [['NCEA', 'group:outro'], ['University entry', 'group:vestibular']],
    'subjects': [],
    'links': [],
    'result_link': '',
    'groups': {'outro': 'NCEA', 'vestibular': 'University entry', 'licenca': 'Other exams', 'servidor': 'Other exams',
               'policia': 'Other exams', 'militar': 'Other exams', 'professor': 'Other exams'},
    'tabs': ['NCEA', 'University entry', 'All exams'],
    'tabs_all': 'All exams',
    'names': {'ncea-l2-calculus-91262': 'NCEA Level 2 Calculus (91262)', 'ncea-rank-score': 'NCEA rank score for university'},
    'orgs': {'ncea-l2-calculus-91262': 'NZQA', 'ncea-rank-score': 'University of Auckland · NZQA'},
    'ban_new': 'New: {exam} {year} assessment schedules',
    'ban_sub': 'Official assessment schedules for {n} papers',
    'solve_h': 'Exams on this site',
    'solve_sd': 'Pick by type or search by name',
    'about': 'We link to the past exam papers and assessment schedules published by NZQA and check them against the official source before they open here. Once a paper is ready, you can sit it with the real time limit — no sign-up — and check your answers against the official assessment schedule.',
    'prep': 'in preparation',
    'resolve': 'Check answers',
    'files_col': 'Papers & schedules',
    'list_h1': '{exam} <b>past papers & assessment schedules</b> {y0}–{y1}',
    'list_title': '{exam} past papers and assessment schedules {y0}–{y1}',
    'list_desc': 'Official {exam} past papers and assessment schedules ({org}). Sit the paper and check your answers against the schedule.',
    'chips_days': 'November',
    'round_title': '{exam} {year}: official paper and assessment schedule',
    'round_desc': 'Official {exam} {year} paper with the {org} assessment schedule.',
    'round_h1': '{exam} {year} <b>paper & assessment schedule</b>',
    'round_lead': '{exam} {year} paper and assessment schedule ({org}). ▶ opens an answer sheet with the clock set to the real time limit.',
    'pick_part': 'Find your paper below. ▶ opens the answer sheet; once you’ve filled it in, it’s marked straight away.',
    'file_prova': 'Exam paper',
    'file_gab': 'Assessment schedule',
    'file_essay': 'Written answers — see the exam paper',
    'whole': '▶ Whole paper · {n} questions{t}',
    'annulled': 'withdrawn',
    'open_item': 'not marked',
    'gab': 'schedule',
    'map_video_q': '{exam} {year} question {q} explained',
    'how_resolver_h': 'How “Check answers” works',
    'how_resolver': 'Tap ▶ next to a paper. A new window opens with the answer sheet and a clock set to the real time limit. Mark your answers; when you finish or time runs out, they’re checked against the official assessment schedule.',
    'faq': [['Where do the answers come from?', 'From the official assessment schedules published by {org}. Withdrawn questions count as correct for everyone.'],
            ['Can I do just one question?', 'Yes. Each question has its own ▶ button, with the clock cut to match.'],
            ['Is the exam paper on this site?', 'No. We link to the official papers and assessment schedules ({org}). Keep the exam paper open next to you and mark your answers.']],
    'src': 'Source: {org} — official past exam papers and assessment schedules. The files open from the official website.',
    'r_card': 'Answer sheet',
    'r_card_hint': 'Mark the answers you chose. Tap again to clear. When time runs out, it’s marked automatically.',
    'r_by_area': 'By question',
    'r_video_q': '{exam} {year} question {q} explained',
    'r_sisu': 'More tools',
    'r_whole': 'Whole paper',
    'r_score': 'Marks',
    'r_res_h': 'Your result',
    'r_attempt_note': 'Only the first {n} questions you answered are marked.',
    'r_annulled_note': 'Withdrawn questions count as correct for everyone.',
    'r_iframe_note': 'The paper opens from the official website. If it doesn’t show up here, use “Open in a new tab” or “Side by side”. The pen tools draw on a scratch layer on top.',
    'r_nopdf': 'The exam paper isn’t posted here. Keep it open next to you and mark your answers on the answer sheet.',
    'r_timeup': 'Time’s up. Your paper has been marked.',
    'r_done_go': 'Mark it now',
    'r_done_s': 'Mark it now or go back and check.',
    'r_hist_empty': 'Your marked attempts show up here.',
    'r_autosave': ['Your answers and the time left are saved — come back and you’ll see Resume.', 'Pen marks and highlights are kept for each paper.', 'Every marked attempt goes to History, with “Retry the ones I missed”.'],
    'r_continue': 'You have a paper in progress. Pick up where you left off?',
    'r_other_years': 'Same exam, other years',
    'e_title': '{exam} {year} · Written answers',
    'e_theme': 'Question',
    'e_theme_note': 'The question and any resource material are in the official exam paper. Open the paper to read them.',
    'e_open_pdf': 'Open the official paper',
    'e_open_rubric': 'Official assessment schedule',
    'e_send': 'Hand it in and mark it',
    'e_self_h': 'Mark it yourself with the official assessment schedule',
    'e_self_note': 'Pick a grade for each question (Not Achieved, Achieved, Merit or Excellence) by comparing your working with the official assessment schedule.',
    'e_total': 'Estimated result',
    'e_tips_h': 'Before you hand it in',
    'e_video_q': '{exam} {year} answers explained',
    'side_solve': '⭐ Try one now',
    'saved_empty': 'Tap ☆ on an exam to keep it here. It stays on this device only.',
    't_title_0': '{ex} {y} paper and assessment schedule{secs}',
    't_title_1': '{ex} {y} paper and assessment schedule ({a})',
    't_title_n': '{ex} {y} papers and assessment schedules ({a}, {b})',
    't_desc': '{ex} {y} — {what}. Official paper and assessment schedule ({org}){cads}: sit the paper and check your answers against the schedule.',
    't_cad_h': ' — paper & schedule',
    't_card_only': 'Answer sheet',
    't_card_only_note': 'The exam paper isn’t posted here — keep it open next to you and mark your answers.',
    't_faq_score_q': 'How is the {ex} marked?',
    't_years_a': 'Years with papers and assessment schedules we’ve checked against the official source have a ▶ button. The others show “{prep}” until we’ve checked them.',
    't_ncad': '{n} papers',
    't_home_title': '{cat}: NCEA past papers and assessment schedules | {site}',
    't_cad_faq_q': 'How do I check my {ex} {y} answers for {cad}?',
    't_cad_faq_a': 'Open the “{cad}” section on this page and tap ▶. The answer sheet is already loaded with the official assessment schedule for {cad}{ann}.',
    't_cad_faq_ann': ' — withdrawn questions ({q}) count as correct for everyone',
    'k_nof': '{n} of {o}',
    'upcoming': [],
})
D['exam'] = E

out = os.path.join(HERE, 'nz.json')
json.dump(D, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, len(json.dumps(D)))
