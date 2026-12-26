"""아랍에미리트(/ae/) 나라 데이터 만들기 (2026-12-24) — 남아공 파일(za.json, 영국식 영어 틀)을 틀로 쓰고 아랍에미리트 영어(en-AE)로 바꿔 ae.json 을 씀.
고칠 때 이 파일을 고쳐 다시 돌리면 됨:  python3 build/redesign/data/_make_ae.py
/ae/ 폴더의 페이지는 모두 영어(en-AE 18쪽 + en 1쪽)이고 아랍어(ar-AE) 페이지는 없음 → 화면 글자는 모두 영어, 왼쪽→오른쪽(dir 없음).
/ae/ 의 계산기 18개 + 정부 지원 안내 1개만 분야에 넣음(엔진이 /ae/ 만 읽음). 시험(EmSAT)은 ready.json 에 없어 '준비 중'.
끝에서 멈추는 검사: 한글, 아랍 글자(영어 화면에 섞이면 안 됨), 남아공·다른 나라 낱말, 미국식 철자, 다른 나라 주소, 공식 기관 주소가 첫 화면이 아닌 것, 없는 쪽 주소."""
import copy, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
B = json.load(open(os.path.join(HERE, 'za.json'), encoding='utf-8'))
SITE = os.environ.get('HL_SITE', '/home/claude/_site')
D = {}

D.update({
    'cc': 'ae', 'lang': 'en-AE', 'country': 'United Arab Emirates', 'flag': '🇦🇪', 'site_name': 'Hong Life Calculators',
    'year': 2026, 'next_year': 2027, 'num_locale': 'en-AE',
    '_note': '아랍에미리트 영어(/ae/, en-AE). 만드는 스크립트: data/_make_ae.py',
    'cat_dir': 'category', 'exam_dir': 'exams', 'notices_slug': 'updates.html', 'faq_slug': 'faq.html',
    'thousands_sep': ',',  # 첫 화면 예시 숫자 "10,000" (기존 /ae/ 쪽 AED 10,000 꼴)
    'bar': ['gw', 'tax', 'benefits', 'estate', 'save', 'money', 'car', 'exam'],
    'g12': ['stock', 'health', 'baby', 'math', 'sci', 'tech', 'conv', 'games', 'ai'],
    'en_hubs': {'stock': '/en/money/', 'health': '/en/health/', 'baby': '/en/health/', 'math': '/en/math/', 'sci': '/en/science/',
                'tech': '/en/tech/', 'conv': '/en/convert/', 'games': '/en/sports/', 'ai': '/en/ai/', 'biz': '/en/biz/', 'tools': '/en/home/'},
    # 지시대로: 왓츠앱 → 텔레그램 → 페이스북 → X → 링크 복사
    'share': ['whatsapp', 'telegram', 'facebook', 'x', 'copy'],
    'visitors_api': None,
    'news': [],
    'cards': {},
    'exclude': [],
    # /ae/benefits/ 만 lang="en" (본문은 아랍에미리트 내용, 금액 AED) → en-AE 로 (호주 lang_fix 와 같은 처리)
    'lang_fix': {'/ae/benefits/': 'en-AE'},
    'medical_cats': ['health', 'baby'],
    'medical_note': 'For information only — not medical advice. Please speak to your doctor.',
    'legal_cats': ['gw', 'tax', 'benefits', 'estate', 'save', 'stock', 'money', 'car'],
    'legal_note': 'Estimates for planning only — not tax, legal or financial advice. Rules and amounts change, so check with MOHRE, the Federal Tax Authority, your employer or a licensed adviser.',
})

# ------------------------------------------------------------------ 분야 넣기 (/ae/ 페이지 19개 전부 직접 지정)
D['rules'] = [['/ae/benefits/', 'benefits'], ['/ae/exams/', 'exam']]
D['example_prefixes'] = []
OV = {
    'gw': ['gratuity-calculator', 'annual-leave-calculator', 'overtime-calculator', 'maternity-leave-pay-calculator'],
    'tax': ['vat-calculator'],
    'benefits': ['unemployment-insurance-calculator'],
    'estate': ['property-transfer-fee-calculator', 'rent-vs-buy-calculator', 'loan-amortization-calculator'],
    'save': ['retirement-savings-calculator', 'savings-goal-calculator', 'emergency-fund-calculator'],
    'stock': ['compound-interest-calculator'],
    'money': ['debt-payoff-calculator', '50-30-20-budget-calculator', 'inflation-calculator'],
    'car': ['fuel-cost-calculator'],
}
D['overrides'] = {'/ae/%s.html' % f: cid for cid, fs in OV.items() for f in fs}
D['overrides']['/ae/benefits/'] = 'benefits'

# 카드·목록에 보일 짧은 이름 ('Calculator' 낱말 없이, 사람들이 실제로 찾는 짧은 말)
D['label_names'] = {
    '/ae/gratuity-calculator.html': 'End of service gratuity 2026',
    '/ae/annual-leave-calculator.html': 'Annual leave & leave pay',
    '/ae/overtime-calculator.html': 'Overtime pay',
    '/ae/maternity-leave-pay-calculator.html': 'Maternity leave pay',
    '/ae/vat-calculator.html': 'VAT: add or remove 5%',
    '/ae/unemployment-insurance-calculator.html': 'ILOE unemployment pay',
    '/ae/property-transfer-fee-calculator.html': 'Dubai DLD transfer fee',
    '/ae/rent-vs-buy-calculator.html': 'Rent or buy?',
    '/ae/loan-amortization-calculator.html': 'Loan repayment schedule',
    '/ae/retirement-savings-calculator.html': 'Retirement savings',
    '/ae/savings-goal-calculator.html': 'Savings goal',
    '/ae/emergency-fund-calculator.html': 'Emergency fund',
    '/ae/compound-interest-calculator.html': 'Compound interest',
    '/ae/debt-payoff-calculator.html': 'Debt payoff',
    '/ae/50-30-20-budget-calculator.html': '50/30/20 budget',
    '/ae/inflation-calculator.html': 'Inflation',
    '/ae/fuel-cost-calculator.html': 'Fuel cost per trip',
    '/ae/benefits/': 'Government benefits in the UAE',
}

# 공식 기관 바로가기 — 지시대로 첫 화면 주소만 (이 작업 환경에서는 열어 보지 못함, 검토 때 확인)
UAE = ['UAE government portal (u.ae)', 'https://u.ae/']
MOHRE = ['MOHRE — Ministry of Human Resources and Emiratisation', 'https://www.mohre.gov.ae/']
FTA = ['Federal Tax Authority', 'https://tax.gov.ae/']
CBUAE = ['Central Bank of the UAE', 'https://www.centralbank.ae/']
FCSC = ['FCSC — Federal Competitiveness and Statistics Centre', 'https://fcsc.gov.ae/']
MOE = ['Ministry of Education', 'https://www.moe.gov.ae/']

D['folds_default'] = [['Work & pay', [MOHRE, UAE]], ['Tax', [FTA]], ['Money', [CBUAE, FCSC]]]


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
    cat('gw', 'salary-and-gratuity', 'Salary & gratuity', 'local',
        'End of service gratuity, annual leave, overtime and maternity leave pay under the UAE Labour Law.',
        'Pay and leave calculators for private-sector jobs in the UAE, based on Federal Decree-Law No. 33 of 2021: your end of service gratuity (21 days’ basic pay for each of the first five years, 30 days for each year after), annual leave and pay for unused days, overtime at +25% or +50% at night, and maternity leave pay (45 days on full pay, 15 on half pay). Salaries in the private sector are paid through the Wage Protection System (WPS), and MOHRE handles labour contracts and complaints.',
        'gratuity, overtime, annual leave',
        [['Gratuity', 'gratuity'], ['Annual leave', 'annual-leave'], ['Overtime', 'overtime'], ['Maternity leave', 'maternity']], [],
        [['Labour law', [MOHRE, UAE]], ['Money matters', [CBUAE]], ['Statistics', [FCSC]]]),
    cat('tax', 'vat-and-tax', 'VAT & tax', 'local',
        'Add or remove 5% VAT in AED, find the VAT in a price and estimate a tourist refund.',
        'Tax calculators built on Federal Tax Authority rules: add 5% VAT to a price or take it out of a VAT-inclusive amount, and see roughly what a tourist gets back. The UAE has no personal income tax on salaries.',
        'VAT, tourist refund',
        [['VAT', 'vat']], [],
        [['VAT', [FTA]], ['Government services', [UAE]], ['Money matters', [CBUAE]]]),
    cat('benefits', 'iloe-and-benefits', 'ILOE & benefits', 'local',
        'The ILOE unemployment insurance payout and a guide to UAE government benefits.',
        'Your monthly payout from the Involuntary Loss of Employment (ILOE) scheme — 60% of your average basic salary, for up to three months — and a guide to the main support schemes in the UAE, with official links. Always confirm amounts and eligibility with the agency in charge.',
        'ILOE, benefits', [], [],
        [['Work & ILOE', [MOHRE]], ['Government services', [UAE]], ['Statistics', [FCSC]]]),
    cat('estate', 'property-and-home-loans', 'Property & home loans', 'local',
        'Dubai Land Department fees, rent or buy, and a repayment schedule for a home loan.',
        'Calculators for buying a home in the UAE: the Dubai Land Department (DLD) transfer fee of 4% with registration and mortgage fees, whether renting or buying leaves you better off, and a repayment schedule that shows how much of each instalment goes to interest. Other emirates have their own fee schedules.',
        'DLD fee, rent or buy, mortgage',
        [['Transfer fee', 'transfer-fee'], ['Rent or buy', 'rent'], ['Repayments', 'amortization|loan']], [],
        [['Interest rates', [CBUAE]], ['Government services', [UAE]], ['Statistics', [FCSC]]]),
    cat('save', 'savings-and-retirement', 'Savings & retirement', 'local',
        'Retirement savings, a savings goal and an emergency fund in AED.',
        'Savings calculators: how big a nest egg you need to retire, how much to put away each month to reach a goal and how many months of expenses to keep in an emergency fund.',
        'retirement, savings goal',
        [['Retirement', 'retire'], ['Goals', 'goal'], ['Emergency fund', 'emergency']], [],
        [['Money matters', [CBUAE]], ['Prices & inflation', [FCSC]], ['Government services', [UAE]]]),
    cat('money', 'debt-and-budget', 'Debt & budget', 'local',
        'Pay off a credit card or loan, a 50/30/20 budget and what inflation does to your money.',
        'Budget and debt calculators: how many months it takes to pay off a credit card or personal loan, a simple 50/30/20 split of your monthly pay and what inflation does to prices and your savings over time.',
        'debt payoff, budget, inflation',
        [['Debt', 'debt'], ['Budget', 'budget'], ['Inflation', 'inflation']], [],
        [['Banks & credit', [CBUAE]], ['Prices & inflation', [FCSC]], ['Government services', [UAE]]]),
    cat('biz', 'business', 'Business', 'local',
        'Calculators for small businesses and freelancers.',
        'Calculators for small businesses and freelancers. Our UAE business calculators are on the way — for now, see the full library.',
        'business'),
    cat('car', 'cars-and-fuel', 'Cars & fuel', 'local',
        'Fuel cost for any trip, split between the people in the car.',
        'Car calculators for the UAE: the fuel cost of a trip from the distance, your car’s fuel economy and the price per litre in AED, and what each person pays if you share the ride.',
        'fuel cost', [], [],
        [['Prices', [FCSC]], ['Government services', [UAE]], ['Money matters', [CBUAE]]]),
    cat('tools', 'everyday-tools', 'Everyday tools', 'local',
        'Handy tools for everyday life.',
        'Handy tools for everyday life. More UAE tools are on the way — for now, see the full library.',
        'tools'),
    cat('exam', 'emsat-and-exams', 'EmSAT & exams', 'local',
        'EmSAT and EmSAT Achieve from the Ministry of Education — official sample tests in preparation.',
        'EmSAT (Emirates Standardised Test) and EmSAT Achieve from the Ministry of Education. EmSAT was cancelled as a Grade 12 university admission requirement in November 2024. Past test items and answer keys are not public, so we only open an official sample test once every answer has been checked against the official key.',
        'EmSAT, EmSAT Achieve', [], [],
        [['Ministry of Education', [MOE]], ['Government services', [UAE]], ['Statistics', [FCSC]]], exam=True),
    cat('stock', 'investing', 'Investing', 'common',
        'Compound interest on a lump sum with monthly deposits.',
        'Investing calculators: see how a starting amount and monthly deposits grow with compound interest. Past returns don’t guarantee future returns.',
        'compound interest', [], [],
        [['Money matters', [CBUAE]], ['Statistics', [FCSC]], ['Government services', [UAE]]]),
    cat('health', 'health-and-fitness', 'Health & fitness', 'common', 'BMI, calories, fitness and wellness calculators.',
        'Health, fitness and wellness calculators. Results are for information only and don’t replace advice from a doctor.', 'BMI, calories'),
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
    cat('games', 'games-and-sports', 'Games & sports', 'common', 'Cricket and football stats, game odds and quick browser games.',
        'Sports and game calculators that run right in your browser.', 'cricket, odds'),
    cat('ai', 'ai-and-business', 'AI & business', 'common', 'AI tool costs and numbers for businesses.',
        'Calculators for the cost of AI tools and other business maths.', 'AI cost'),
]
for c in D['categories']:
    c['icon'] = ic.get(c['id'], c['icon'])
for c in D['categories']:  # 무슬림이 많은 나라: 저축 분야 아이콘은 돼지 저금통 대신 오르는 그래프 (사우디·이집트와 같음)
    if c['id'] == 'save':
        c['icon'] = 'ic-biz.svg'

# ------------------------------------------------------------------ 첫 화면 묶음
A = lambda f: '/ae/%s.html' % f  # noqa
D['seasons'] = [
    {'months': [12, 1, 2], 'title': 'New year money check', 'sd': 'What people are checking right now',
     'items': [A('50-30-20-budget-calculator'), A('savings-goal-calculator'), A('debt-payoff-calculator'), A('emergency-fund-calculator')]},
    {'months': [3, 4, 5], 'title': 'Pay, leave and gratuity', 'sd': 'What people are checking right now',
     'items': [A('gratuity-calculator'), A('annual-leave-calculator'), A('overtime-calculator'), A('vat-calculator')]},
    {'months': [6, 7, 8], 'title': 'Summer leave & travel', 'sd': 'What people are checking right now',
     'items': [A('annual-leave-calculator'), A('fuel-cost-calculator'), A('savings-goal-calculator'), A('50-30-20-budget-calculator')]},
    {'months': [9, 10, 11], 'title': 'Back to school & budgets', 'sd': 'What people are checking right now',
     'items': [A('50-30-20-budget-calculator'), A('inflation-calculator'), A('debt-payoff-calculator'), A('emergency-fund-calculator')]},
]
D['pick'] = None
D['topics'] = [
    {'name': 'Pay & leave', 'icon': 'ic-gw.svg', 'items': [A('gratuity-calculator'), A('annual-leave-calculator'), A('overtime-calculator'), A('maternity-leave-pay-calculator')]},
    {'name': 'Losing a job', 'icon': 'ic-benefit.svg', 'items': [A('unemployment-insurance-calculator'), A('gratuity-calculator'), A('emergency-fund-calculator')]},
    {'name': 'Buying a home', 'icon': 'ic-estate.svg', 'items': [A('property-transfer-fee-calculator'), A('rent-vs-buy-calculator'), A('loan-amortization-calculator')]},
    {'name': 'Saving', 'icon': 'ic-biz.svg', 'items': [A('emergency-fund-calculator'), A('savings-goal-calculator'), A('retirement-savings-calculator'), A('compound-interest-calculator')]},
    {'name': 'Debt & budget', 'icon': 'ic-money.svg', 'items': [A('debt-payoff-calculator'), A('50-30-20-budget-calculator'), A('inflation-calculator'), A('vat-calculator')]},
]
D['flows'] = [
    {'title': 'Your pay', 'items': [A('overtime-calculator'), A('annual-leave-calculator'), A('maternity-leave-pay-calculator')]},
    {'title': 'Leaving a job', 'items': [A('gratuity-calculator'), A('unemployment-insurance-calculator'), A('emergency-fund-calculator')]},
    {'title': 'Buying a home', 'items': [A('rent-vs-buy-calculator'), A('property-transfer-fee-calculator'), A('loan-amortization-calculator')]},
    {'title': 'Building your savings', 'items': [A('savings-goal-calculator'), A('compound-interest-calculator'), A('retirement-savings-calculator')]},
    {'title': 'Getting out of debt', 'items': [A('50-30-20-budget-calculator'), A('debt-payoff-calculator'), A('inflation-calculator')]},
]

# ------------------------------------------------------------------ 화면 글자 (남아공 틀 → 아랍에미리트 영어)
S = copy.deepcopy(B['s'])
S.update({
    'search_main_ph': 'Try: gratuity, VAT, ILOE',
    'main_h1_html': 'Calculators for the <em>UAE</em> 2026',
    'main_lead': 'End of service gratuity, annual leave, overtime, VAT, ILOE and Dubai property fees — free, no sign-up, works on your phone.',
    'cnt_exams': 'sample tests',
    'cat_n_forms': ['calculator', 'calculators'],
    'cnt_calcs_forms': ['calculator', 'calculators'],
    'cat_title_n': 'tools',
    'mo_f2': 'Every line of the maths shown',
    'mo_f1a': 'Basic salary per month (AED)', 'mo_f1a_v': 10000, 'mo_f1b': 'Under the UAE Labour Law',
    'about': 'Calculators built on official UAE rules and amounts — the UAE Labour Law (Federal Decree-Law No. 33 of 2021), Federal Tax Authority VAT rules, the ILOE scheme and Dubai Land Department fees, with the source named on each page. The maths runs on your device, and there’s no sign-up.',
    'sec_cat_sd': 'Every category for the UAE',
    'insta_tip': 'Link copied — paste it into Instagram (Stories or bio).',
    'uses_default': ['Quick maths on your phone', 'Save it and compare later'],
    'tab_ex': 'Tables & guides',
    'faq': [
        ['Are the calculators free?', 'Yes. Every calculator is free and there’s no sign-up.'],
        ['Are my numbers sent anywhere?', 'No. The maths runs in your own browser.'],
        ['Where do the rules and amounts come from?', 'From the official sources listed on each page — for example the UAE Labour Law on the government portal u.ae, MOHRE, the Federal Tax Authority, the ILOE scheme and the Dubai Land Department.'],
        ['Can I use the result as an official figure?', 'No. Results are estimates for planning, not tax, legal or financial advice. Always check with MOHRE, the Federal Tax Authority, your employer or the agency in charge.'],
        ['How do I save a calculator?', 'Tap ☆ Save. It shows up under “My saved calculators” on this device.'],
        ['I found a mistake. How do I report it?', 'Use the “Report an error” page linked at the bottom of every page. We fix mistakes as fast as we can.'],
    ],
    'share_text': 'Have a look at this calculator:',
})
S['share_names'] = {'whatsapp': 'WhatsApp', 'facebook': 'Facebook', 'x': 'X', 'copy': 'Copy link', 'fav': '☆ Save',
                    'telegram': 'Telegram', 'instagram': 'Instagram', 'sms': 'SMS', 'email': 'Email'}
S['news_tabs'] = {'news': 'News', 'dates': 'Exam dates', 'notices': 'Updates'}
D['s'] = S

# ------------------------------------------------------------------ 시험 글자 (EmSAT — 지금은 '준비 중')
E = copy.deepcopy(B['exam'])
for k_ in ('abbr', 'full', 'abbr_fmt', 'full_fmt', 'full_round', 'part_sub', 'notes', 'cad_rx', 'cad_lower', 'names', 'orgs'):
    E.pop(k_, None)
E.update({
    'home_h1_html': 'EmSAT & exams: <b>EmSAT and EmSAT Achieve</b>',
    'home_lead': 'EmSAT (Emirates Standardised Test) and EmSAT Achieve from the Ministry of Education. EmSAT was cancelled as a Grade 12 university admission requirement in November 2024. Past test items and answer keys are not public — we only open an official sample test here once every answer has been checked against the official key, so this section is in preparation.',
    'search_ph': 'Search: EmSAT',
    'rows': [['University admission', 'group:vestibular']],
    'subjects': [],
    'links': [],
    'result_link': '',
    'groups': {'vestibular': 'University admission', 'outro': 'Other exams', 'licenca': 'Other exams', 'servidor': 'Other exams',
               'policia': 'Other exams', 'militar': 'Other exams', 'professor': 'Other exams'},
    'tabs': ['University admission', 'All exams'],
    'tabs_all': 'All exams',
    'names': {'emsat': 'EmSAT (Emirates Standardised Test)'},
    'orgs': {'emsat': 'Ministry of Education'},
    'abbr': {'emsat': 'EmSAT'},
    'full': {'emsat': 'Emirates Standardised Test, including EmSAT Achieve'},
    'full_fmt': ' — {full}',
    'ban_new': 'New: {exam} {year} sample test',
    'ban_sub': 'Official answers for {n} sample tests',
    'solve_h': 'Exams on this site',
    'solve_sd': 'Pick by type or search by name',
    'about': 'We link to the sample tests published by the Ministry of Education and check every answer against the official key before a test opens here. Once a test is ready, you can mark your answers on the answer sheet — no sign-up — and see your result straight away.',
    'prep': 'in preparation',
    'resolve': 'Check answers',
    'files_col': 'Tests & answers',
    'list_h1': '{exam} <b>sample tests & answers</b> {y0}–{y1}',
    'list_title': '{exam} sample tests and answers {y0}–{y1}',
    'list_desc': 'Official {exam} sample tests ({org}). Mark your answers and check them against the official key.',
    'chips_days': 'Sample tests',
    'round_title': '{exam} {year}: official sample test and answers',
    'round_desc': 'Official {exam} {year} sample test with the {org} answers.',
    'round_h1': '{exam} {year} <b>sample test & answers</b>',
    'round_lead': '{exam} {year} sample test and answers ({org}). ▶ opens an answer sheet that is marked as soon as you finish.',
    'pick_part': 'Find your subject below. ▶ opens the answer sheet; once you’ve filled it in, it’s marked right away.',
    'file_prova': 'Sample test',
    'file_gab': 'Official answers',
    'file_essay': 'Written answers — see the sample test',
    'annulled': 'cancelled',
    'open_item': 'not marked',
    'gab': 'answers',
    'map_video_q': '{exam} {year} question {q} explained',
    'how_resolver_h': 'How “Check answers” works',
    'how_resolver': 'Tap ▶ next to a test. A new window opens with the answer sheet. Mark your answers; when you finish, they’re checked against the official key.',
    'faq': [['Where do the answers come from?', 'From the official sample tests and answers published by the {org}. Cancelled questions count as correct for everyone.'],
            ['Can I do just one section?', 'Yes. Each section has its own ▶ button.'],
            ['Is the test itself on this site?', 'No. We link to the official sample tests ({org}). Keep the test open next to you and mark your answers.']],
    'src': 'Source: {org} — official EmSAT sample tests. The files open from the official website.',
    'r_card': 'Answer sheet',
    'r_card_hint': 'Mark the answers you chose. Tap again to clear.',
    'r_by_area': 'By section',
    'r_video_q': '{exam} {year} question {q} explained',
    'r_sisu': 'More tools',
    'r_whole': 'Whole test',
    'r_score': 'Score',
    'r_res_h': 'Your score',
    'r_attempt_note': 'Only the first {n} questions you answered are marked.',
    'r_annulled_note': 'Cancelled questions count as correct for everyone.',
    'r_iframe_note': 'The test opens from the official website. If it doesn’t show up here, use “Open in a new tab” or “Side by side”. The pen tools draw on a scratch layer on top.',
    'r_nopdf': 'The test isn’t posted here. Keep it open next to you and mark your answers on the answer sheet.',
    'r_timeup': 'Time’s up. Your answers have been marked.',
    'r_done_go': 'Mark it now',
    'r_done_s': 'Mark it now or go back and check.',
    'r_hist_empty': 'Your marked attempts show up here.',
    'r_autosave': ['Your answers are saved — come back and you’ll see Resume.', 'Pen marks and highlights are kept for each test.', 'Every marked attempt goes to History, with “Retry the ones I missed”.'],
    'r_continue': 'You have a test in progress. Pick up where you left off?',
    'r_other_years': 'Same exam, other years',
    'e_title': '{exam} {year} · Written answer',
    'e_theme': 'Topic',
    'e_theme_note': 'The topic and any source texts are in the official test. Open the test to read them.',
    'e_open_pdf': 'Open the official test',
    'e_open_rubric': 'Official marking criteria',
    'e_send': 'Hand it in and mark it',
    'e_self_h': 'Mark it yourself with the official criteria',
    'e_self_note': 'Pick a level for each criterion by comparing your writing with the official marking criteria.',
    'e_total': 'Estimated score',
    'e_tips_h': 'Before you hand it in',
    'e_video_q': '{exam} {year} writing task explained',
    'side_solve': '⭐ Try one now',
    'saved_empty': 'Tap ☆ on an exam to keep it here. It stays on this device only.',
    't_title_0': '{ex} {y} sample test and answers{secs}',
    't_title_1': '{ex} {y} sample test and answers ({a})',
    't_title_n': '{ex} {y} sample test and answers ({a}, {b})',
    't_desc': '{ex} {y} — {what}. Official sample test and answers ({org}){cads}: mark your answers against the official key.',
    't_cad_h': ' — sample test & answers',
    't_card_only': 'Answer sheet',
    't_card_only_note': 'The test isn’t posted here — keep it open next to you and mark your answers.',
    't_faq_score_q': 'How is the {ex} scored?',
    't_years_a': 'Years with sample tests and answers we’ve checked against the official key have a ▶ button. The others show “{prep}” until we’ve checked them.',
    't_ncad': '{n} sections',
    't_home_title': 'EmSAT & EmSAT Achieve sample tests (in preparation) | {site}',
    't_cad_faq_q': 'How do I check my {ex} {y} answers for {cad}?',
    't_cad_faq_a': 'Open the “{cad}” section on this page and tap ▶. The answer sheet is already loaded with the official answers for {cad}{ann}.',
    't_cad_faq_ann': ' — cancelled questions ({q}) count as correct for everyone',
    'k_nof': '{n} of {o}',
    'upcoming': [],  # EmSAT 은 2024-11 학년말 대학 입학용 폐지 — 다가오는 날짜 없음
})
D['exam'] = E

# ------------------------------------------------------------------ 검사 (하나라도 걸리면 멈춤)
blob = json.dumps(D, ensure_ascii=False)
SKIP = {'id', 'slug', 'icon', 'scope', 'cc', 'lang', 'num_locale', 'cat_dir', 'exam_dir', 'notices_slug', 'faq_slug', 'bar', 'g12',
        'en_hubs', 'share', 'rules', 'overrides', 'example_prefixes', 'req_url', 'thousands_sep', 'lang_fix', 'exclude', 'share_names'}


def strings(o, out):  # 화면에 보일 수 있는 글자만 (열쇠·주소·내부 값 제외)
    if isinstance(o, dict):
        for k, v in o.items():
            if k.startswith('_') or k in SKIP:
                continue
            strings(v, out)
    elif isinstance(o, list):
        for v in o:
            strings(v, out)
    elif isinstance(o, str) and not o.startswith('/'):
        out.append(o)
    return out


vis = '\n'.join(strings(D, []))
errs = []
if re.search(r'[\uac00-\ud7a3\u3130-\u318f]', vis):
    errs.append('한글: ' + ', '.join(sorted(set(re.findall(r'[\uac00-\ud7a3]+', vis)))[:10]))
if re.search(r'[\u0600-\u06ff]', vis):  # 영어 화면에 아랍 글자(د.إ 포함)가 섞이면 안 됨
    errs.append('아랍 글자: ' + ', '.join(sorted(set(re.findall(r'[\u0600-\u06ff.]+', vis)))[:10]))
BAD = [  # 남아공 틀에서 남으면 안 되는 낱말, 다른 나라 기관·통화, 시험 이름
    r'South Africa', r'SARS\b', r'SASSA', r'\bSRD\b', r'NSFAS', r'\bUIF\b', r'\bPAYE\b', r'\bBCEA\b', r'Basic Conditions', r'Matric', r'\bNSC\b',
    r'\bmemo', r'\bDBE\b', r'Basic Education', r'\bbond\b', r'transfer duty', r'Reserve Bank', r'\bNCR\b', r'\bFSCA\b', r'Stats SA', r'kilojoule',
    r'\brugby\b', r'\bR\d', r'\(R\)', r'\brand\b', r'Rands?\b', r'Saudi', r'\bSAR\b', r'riyal', r'Egypt', r'\bEGP\b', r'\bpounds?\b', r'€', r'£', r'₹', r'\$',
    r'\bATO\b', r'Centrelink', r'\bsuper\b', r'HMRC', r'\bIRS\b', r'Medicare', r'\bNHS\b', r'gov\.za', r'org\.za', r'co\.za', r'gov\.sa', r'gov\.eg', r'gov\.uk', r'gov\.au',
    r'ADCB', r'Emirates NBD', r'\bENBD\b', r'\bpaise\b', r'\blakh', r'\bcrore',
    r'tax year from March', r'2026/27', r'2026-27',
]
for b in BAD:
    m = re.search(b, vis)
    if m:
        errs.append('다른 나라 낱말: %r → %r' % (b, vis[max(0, m.start() - 40):m.end() + 40]))
US = [r'\bcolor', r'\bcenter\b', r'\bfavorite', r'\bmath\b', r'\bvacation', r'\bapartment', r'\bcheck(ing)? account', r'\b\w+iz(e|ed|es|ing|ation)\b(?<!size)(?<!prize)(?<!seize)']
for b in US:
    for m in re.finditer(b, vis):
        w = m.group(0)
        if w.lower() in ('size', 'sizes', 'prize', 'seize', 'amortization'):
            continue
        errs.append('미국식 낱말: %r → %r' % (w, vis[max(0, m.start() - 40):m.end() + 40]))
        break
# 공식 기관 주소는 첫 화면만, 지시받은 여섯 곳만
OK_HOSTS = {'u.ae', 'www.mohre.gov.ae', 'tax.gov.ae', 'www.centralbank.ae', 'fcsc.gov.ae', 'www.moe.gov.ae'}
for u_ in set(re.findall(r'https?://[^"\s]+', vis)):
    m = re.match(r'https://([^/]+)/$', u_)
    if not m or m.group(1) not in OK_HOSTS:
        errs.append('공식 주소가 첫 화면·허용 목록이 아님: ' + u_)
# 첫 화면 묶음·분야 지정 주소가 실제로 있고 모두 /ae/
urls = set(D['overrides']) | set(D['label_names'])
for grp in (D['seasons'], D['topics'], D['flows']):
    for g in grp:
        urls |= set(g['items'])
for u_ in sorted(urls):
    if not u_.startswith('/ae/'):
        errs.append('다른 나라 주소: ' + u_)
    f_ = os.path.join(SITE, u_.lstrip('/') + ('index.html' if u_.endswith('/') else ''))
    if os.path.isdir(SITE) and not os.path.exists(f_):
        errs.append('없는 쪽: ' + u_)
# 주제 탭·분야 아이콘 그림이 실제로 있는지
ART = os.path.join(SITE, 'assets', 'art')
if os.path.isdir(ART):
    for ic_ in set([t['icon'] for t in D['topics']] + [c['icon'] for c in D['categories']]):
        if not os.path.exists(os.path.join(ART, ic_)):
            errs.append('없는 아이콘: ' + ic_)
# /ae/ 의 모든 계산기가 분야에 들어갔는지 (빠진 쪽 0)
if os.path.isdir(os.path.join(SITE, 'ae')):
    for fn in sorted(os.listdir(os.path.join(SITE, 'ae'))):
        if fn.endswith('.html') and fn != 'index.html' and '/ae/' + fn not in D['overrides']:
            errs.append('분야 지정 없음: /ae/' + fn)
        if fn.endswith('.html'):
            h = open(os.path.join(SITE, 'ae', fn), encoding='utf-8').read(3000)
            m = re.search(r'<html[^>]*lang="([^"]+)"', h)
            if m and not m.group(1).startswith('en'):
                errs.append('영어가 아닌 쪽(따로 처리 필요): /ae/%s %s' % (fn, m.group(1)))
if errs:
    print('\n'.join(errs))
    sys.exit('ae.json 을 쓰지 않음 — 위 문제를 고칠 것')

out = os.path.join(HERE, 'ae.json')
json.dump(D, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, len(blob))
