"""남아공(/za/) 나라 데이터 만들기 (2026-12-23) — 인도 파일(in.json, 영국식 영어 틀)을 틀로 쓰고 남아공 영어로 바꿔 za.json 을 씀.
고칠 때 이 파일을 고쳐 다시 돌리면 됨:  python3 build/redesign/data/_make_za.py
남아공 폴더 /za/ 의 계산기 18개 + 정부 지원 안내 1개만 분야에 넣음(엔진이 /za/ 만 읽음). 시험(매트릭 NSC)은 ready.json 에 없어 '준비 중'."""
import copy, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
B = json.load(open(os.path.join(HERE, 'in.json'), encoding='utf-8'))
D = {}

D.update({
    'cc': 'za', 'lang': 'en-ZA', 'country': 'South Africa', 'flag': '🇿🇦', 'site_name': 'Hong Life Calculators',
    'year': 2026, 'next_year': 2027, 'num_locale': 'en-ZA',
    '_note': '남아공 영어(/za/). 만드는 스크립트: data/_make_za.py',
    'cat_dir': 'category', 'exam_dir': 'exams', 'notices_slug': 'updates.html', 'faq_slug': 'faq.html',
    # 첫 화면 예시 숫자: 남아공 표기(R25 000) — 화면 동작(en-ZA)의 숫자 모양과 같게 띄어쓰기(줄 안 바뀜 공백)
    'thousands_sep': '\u00a0',
    'bar': ['gw', 'tax', 'benefits', 'estate', 'save', 'money', 'car', 'exam'],
    'g12': ['stock', 'health', 'baby', 'math', 'sci', 'tech', 'conv', 'games', 'ai'],
    'en_hubs': {'stock': '/en/money/', 'health': '/en/health/', 'baby': '/en/health/', 'math': '/en/math/', 'sci': '/en/science/',
                'tech': '/en/tech/', 'conv': '/en/convert/', 'games': '/en/sports/', 'ai': '/en/ai/', 'biz': '/en/biz/', 'tools': '/en/home/'},
    # 남아공에서 많이 쓰는 순서: 왓츠앱 → 페이스북 → X → 링크 복사 (지시대로)
    'share': ['whatsapp', 'facebook', 'x', 'copy'],
    'visitors_api': None,
    'news': [],
    'cards': {},
    'medical_cats': ['health', 'baby'],
    'medical_note': 'For information only — not medical advice. Please speak to your doctor or clinic.',
    'legal_cats': ['gw', 'tax', 'benefits', 'estate', 'save', 'stock', 'money'],
    'legal_note': 'Estimates for planning only — not tax, legal or financial advice. Rules and rates change, so check SARS, the Department of Employment and Labour or a registered tax practitioner or financial adviser.',
})

# ------------------------------------------------------------------ 분야 넣기 (/za/ 페이지 19개 전부 직접 지정)
D['rules'] = [['/za/benefits/', 'benefits'], ['/za/exams/', 'exam']]
D['example_prefixes'] = []
OV = {
    'gw': ['take-home-pay-calculator', 'minimum-wage-calculator', 'overtime-calculator', 'leave-pay-calculator', 'severance-pay-calculator'],
    'tax': ['vat-calculator', 'transfer-duty-calculator'],
    'estate': ['rent-vs-buy-calculator', 'loan-amortization-calculator'],
    'save': ['retirement-savings-calculator', 'savings-goal-calculator', 'emergency-fund-calculator'],
    'stock': ['compound-interest-calculator'],
    'money': ['debt-payoff-calculator', '50-30-20-budget-calculator', 'inflation-calculator'],
    'car': ['fuel-cost-calculator'],
}
D['overrides'] = {'/za/%s.html' % f: cid for cid, fs in OV.items() for f in fs}
D['overrides']['/za/benefits/'] = 'benefits'

# 카드·목록에 보일 짧은 이름 ('Calculator' 낱말 없이, 사람들이 실제로 찾는 말)
D['label_names'] = {
    '/za/take-home-pay-calculator.html': 'Take-home pay (PAYE) 2026/27',
    '/za/minimum-wage-calculator.html': 'Minimum wage 2026',
    '/za/overtime-calculator.html': 'Overtime pay (BCEA)',
    '/za/leave-pay-calculator.html': 'Leave pay',
    '/za/severance-pay-calculator.html': 'Severance pay',
    '/za/vat-calculator.html': 'VAT: add or remove 15%',
    '/za/transfer-duty-calculator.html': 'Transfer duty 2026/27',
    '/za/rent-vs-buy-calculator.html': 'Rent or buy?',
    '/za/loan-amortization-calculator.html': 'Loan repayment schedule',
    '/za/retirement-savings-calculator.html': 'Retirement savings',
    '/za/savings-goal-calculator.html': 'Savings goal',
    '/za/emergency-fund-calculator.html': 'Emergency fund',
    '/za/compound-interest-calculator.html': 'Compound interest',
    '/za/debt-payoff-calculator.html': 'Debt payoff',
    '/za/50-30-20-budget-calculator.html': '50/30/20 budget',
    '/za/inflation-calculator.html': 'Inflation',
    '/za/fuel-cost-calculator.html': 'Fuel cost per trip',
    '/za/benefits/': 'Government grants & benefits',
}

# 공식 기관 바로가기 — 남아공 페이지 본문에 이미 걸려 있는 공식 주소 위주 (이 작업 환경에서는 열어 보지 못함, 검토 때 확인)
SARS = ['SARS — tax rates', 'https://www.sars.gov.za/tax-rates/']
SARS_PIT = ['SARS — income tax for individuals', 'https://www.sars.gov.za/tax-rates/income-tax/rates-of-tax-for-individuals/']
SARS_VAT = ['SARS — VAT', 'https://www.sars.gov.za/tax-rates/value-added-tax/']
SARS_TD = ['SARS — transfer duty', 'https://www.sars.gov.za/tax-rates/transfer-duty/']
SARS_UIF = ['SARS — UIF contributions', 'https://www.sars.gov.za/types-of-tax/unemployment-insurance-fund/']
DEL = ['Department of Employment and Labour', 'https://www.labour.gov.za']
BCEA = ['Basic Conditions of Employment Act', 'https://www.gov.za/documents/basic-conditions-employment-act']
SASSA = ['SASSA — social grants', 'https://www.sassa.gov.za']
SRD = ['SASSA — SRD grant', 'https://srd.sassa.gov.za']
NSFAS = ['NSFAS — student funding', 'https://www.nsfas.org.za']
SARB = ['South African Reserve Bank', 'https://www.resbank.co.za/']
NCR = ['National Credit Regulator', 'https://www.ncr.org.za/']
STATS = ['Stats SA — inflation (CPI)', 'https://www.statssa.gov.za/']
FSCA = ['FSCA — financial services regulator', 'https://www.fsca.co.za/']
DBE = ['DBE — NSC past papers', 'https://www.education.gov.za/2024NSCNovemberpastpapers.aspx']

D['folds_default'] = [['Tax', [SARS, SARS_PIT]], ['Work & pay', [DEL, BCEA]], ['Grants', [SASSA, NSFAS]]]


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
    cat('gw', 'salary-and-work', 'Salary & work', 'local',
        'Take-home pay after PAYE and UIF, the national minimum wage, overtime, leave pay and severance pay — 2026/27 rules.',
        'Pay calculators for South Africa: work out your take-home pay after PAYE and UIF for the 2026/27 tax year, check the national minimum wage, and see what overtime, Sunday and public holiday work, leave pay and severance pay come to under the Basic Conditions of Employment Act (BCEA).',
        'take-home pay, overtime, leave pay',
        [['Take-home pay', 'take-home|paye'], ['Minimum wage', 'minimum-wage'], ['Overtime', 'overtime'], ['Leave & severance', 'leave|severance']], [],
        [['Tax on your salary', [SARS_PIT, SARS_UIF]], ['Labour law', [DEL, BCEA]], ['Tax tables', [SARS]]]),
    cat('tax', 'tax-and-vat', 'Tax & VAT', 'local',
        'Add or remove 15% VAT and work out transfer duty on a property for 2026/27.',
        'Tax calculators built on SARS rates: add 15% VAT to a price or take it out of a VAT-inclusive amount, and see how much transfer duty you pay when you buy a property from a seller who isn’t VAT-registered.',
        'VAT, transfer duty',
        [['VAT', 'vat'], ['Transfer duty', 'transfer']], [],
        [['VAT', [SARS_VAT]], ['Transfer duty', [SARS_TD]], ['All tax rates', [SARS]]]),
    cat('benefits', 'grants-and-benefits', 'Grants & benefits', 'local',
        'SASSA social grants, the SRD grant and NSFAS student funding — what you get, who qualifies and where to apply.',
        'A guide to the main national support schemes in South Africa: SASSA social grants, the Social Relief of Distress (SRD) grant and NSFAS funding for students. Always confirm amounts and eligibility with the agency that pays the grant.',
        'SASSA, SRD, NSFAS', [], [],
        [['Social grants', [SASSA, SRD]], ['Student funding', [NSFAS]], ['Unemployment (UIF)', [SARS_UIF, DEL]]]),
    cat('estate', 'home-and-bond', 'Home & bond', 'local',
        'Rent or buy, and a repayment schedule for a home loan or any other loan.',
        'Calculators for buying a home: whether renting or buying leaves you better off over the years, and a repayment schedule that shows how much of each instalment goes to interest and how much pays off your bond or loan. Transfer duty is under Tax & VAT.',
        'rent or buy, bond repayments',
        [['Rent or buy', 'rent'], ['Repayments', 'amortization|loan']], [],
        [['Interest rates', [SARB]], ['Credit', [NCR]], ['Transfer duty', [SARS_TD]]]),
    cat('save', 'savings-and-retirement', 'Savings & retirement', 'local',
        'Retirement savings, a savings goal and an emergency fund.',
        'Savings calculators: how big a nest egg you need to retire, how much to put away each month to reach a goal and how many months of expenses to keep in an emergency fund.',
        'retirement, savings goal',
        [['Retirement', 'retire'], ['Goals', 'goal'], ['Emergency fund', 'emergency']], [],
        [['Interest rates', [SARB]], ['Financial advice', [FSCA]], ['Inflation', [STATS]]]),
    cat('money', 'debt-and-budget', 'Debt & budget', 'local',
        'Pay off a credit card or loan, a 50/30/20 budget and what inflation does to your money.',
        'Budget and debt calculators: how many months it takes to pay off a credit card or personal loan, a simple 50/30/20 split of your take-home pay and what inflation does to prices and your savings over time.',
        'debt payoff, budget, inflation',
        [['Debt', 'debt'], ['Budget', 'budget'], ['Inflation', 'inflation']], [],
        [['Credit & debt', [NCR]], ['Inflation', [STATS]], ['Interest rates', [SARB]]]),
    cat('biz', 'business', 'Business', 'local',
        'Calculators for small businesses and the self-employed.',
        'Calculators for small businesses and the self-employed. Our South African business calculators are on the way — for now, see the full library.',
        'business'),
    cat('car', 'cars-and-fuel', 'Cars & fuel', 'local',
        'Fuel cost for any trip, split between the people in the car.',
        'Car calculators for South Africa: the fuel cost of a trip from the distance, your car’s consumption in litres per 100 km and the price per litre, and what each person pays if you share the ride.',
        'fuel cost', [], [],
        [['Inflation & fuel prices', [STATS]], ['Tax', [SARS]], ['Credit', [NCR]]]),
    cat('tools', 'everyday-tools', 'Everyday tools', 'local',
        'Handy tools for everyday life.',
        'Handy tools for everyday life. More South African tools are on the way — for now, see the full library.',
        'tools'),
    cat('exam', 'matric-and-exams', 'Matric & exams', 'local',
        'Matric (NSC) past papers and memos from the Department of Basic Education — in preparation.',
        'Matric (National Senior Certificate) past papers and memos published by the Department of Basic Education. Each paper is checked against the official source before it opens here.',
        'Matric, NSC', [], [],
        [['Past papers', [DBE]], ['Student funding', [NSFAS]], ['Grants', [SASSA]]], exam=True),
    cat('stock', 'investing', 'Investing', 'common',
        'Compound interest on a lump sum with monthly contributions.',
        'Investing calculators: see how a starting amount and monthly contributions grow with compound interest. Past returns don’t guarantee future returns.',
        'compound interest', [], [],
        [['Financial services', [FSCA]], ['Interest rates', [SARB]], ['Tax on interest', [SARS_PIT]]]),
    cat('health', 'health-and-fitness', 'Health & fitness', 'common', 'BMI, kilojoules, fitness and wellness calculators.',
        'Health, fitness and wellness calculators. Results are for information only and don’t replace advice from a doctor.', 'BMI, kilojoules'),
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
    cat('games', 'games-and-sports', 'Games & sports', 'common', 'Rugby, cricket and sports stats, game odds and quick browser games.',
        'Sports and game calculators that run right in your browser.', 'cricket, odds'),
    cat('ai', 'ai-and-business', 'AI & business', 'common', 'AI tool costs and numbers for businesses.',
        'Calculators for the cost of AI tools and other business maths.', 'AI cost'),
]
for c in D['categories']:
    c['icon'] = ic.get(c['id'], c['icon'])

# ------------------------------------------------------------------ 첫 화면 묶음
Z = lambda f: '/za/%s.html' % f  # noqa
D['seasons'] = [
    {'months': [11, 12, 1], 'title': 'Festive season & bonus time', 'sd': 'What people are checking right now',
     'items': [Z('50-30-20-budget-calculator'), Z('debt-payoff-calculator'), Z('savings-goal-calculator'), Z('fuel-cost-calculator')]},
    {'months': [2, 3, 4], 'title': 'New tax year from 1 March', 'sd': 'What people are checking right now',
     'items': [Z('take-home-pay-calculator'), Z('minimum-wage-calculator'), Z('vat-calculator'), Z('transfer-duty-calculator')]},
    {'months': [5, 6, 7, 8, 9, 10], 'title': 'Mid-year money check', 'sd': 'What people are checking right now',
     'items': [Z('take-home-pay-calculator'), Z('emergency-fund-calculator'), Z('retirement-savings-calculator'), Z('inflation-calculator')]},
]
D['pick'] = None
D['topics'] = [
    {'name': 'Pay & work', 'icon': 'ic-gw.svg', 'items': [Z('take-home-pay-calculator'), Z('overtime-calculator'), Z('minimum-wage-calculator'), Z('leave-pay-calculator')]},
    {'name': 'Buying a home', 'icon': 'ic-estate.svg', 'items': [Z('transfer-duty-calculator'), Z('rent-vs-buy-calculator'), Z('loan-amortization-calculator')]},
    {'name': 'Saving', 'icon': 'ic-save.svg', 'items': [Z('emergency-fund-calculator'), Z('savings-goal-calculator'), Z('retirement-savings-calculator'), Z('compound-interest-calculator')]},
    {'name': 'Debt & budget', 'icon': 'ic-money.svg', 'items': [Z('debt-payoff-calculator'), Z('50-30-20-budget-calculator'), Z('inflation-calculator')]},
]
D['flows'] = [
    {'title': 'Your pay', 'items': [Z('take-home-pay-calculator'), Z('overtime-calculator'), Z('minimum-wage-calculator')]},
    {'title': 'Leaving a job', 'items': [Z('leave-pay-calculator'), Z('severance-pay-calculator'), Z('emergency-fund-calculator')]},
    {'title': 'Buying a home', 'items': [Z('rent-vs-buy-calculator'), Z('transfer-duty-calculator'), Z('loan-amortization-calculator')]},
    {'title': 'Building your savings', 'items': [Z('savings-goal-calculator'), Z('compound-interest-calculator'), Z('retirement-savings-calculator')]},
    {'title': 'Getting out of debt', 'items': [Z('50-30-20-budget-calculator'), Z('debt-payoff-calculator'), Z('inflation-calculator')]},
]

# ------------------------------------------------------------------ 화면 글자 (인도 틀 → 남아공 영어)
S = copy.deepcopy(B['s'])
S.update({
    'search_main_ph': 'Try: PAYE, VAT, overtime',
    'main_h1_html': 'South Africa <em>Calculators</em> 2026/27',
    'main_lead': 'Take-home pay after PAYE, VAT, overtime, leave pay and transfer duty — free, no sign-up, works on your phone.',
    'cnt_exams': 'exam papers',
    'mo_f2': 'Every line of the maths shown',
    'mo_f1a': 'Monthly salary (R)', 'mo_f1a_v': 25000, 'mo_f1b': 'Tax year from March',
    'about': 'Calculators built on official South African rules and rates — SARS tax tables, the Basic Conditions of Employment Act and the national minimum wage, and the agency behind each grant. The maths runs on your device, and there’s no sign-up.',
    'sec_cat_sd': 'Every category for South Africa',
    'insta_tip': 'Link copied — paste it into Instagram (Stories or bio).',
    'uses_default': ['Quick maths on your phone', 'Save it and compare later'],
    'tab_ex': 'Tables & guides',
    'faq': [
        ['Are the calculators free?', 'Yes. Every calculator is free and there’s no sign-up.'],
        ['Are my numbers sent anywhere?', 'No. The maths runs in your own browser.'],
        ['Where do the rules and rates come from?', 'From the official sources listed on each page — for example SARS tax tables, the Basic Conditions of Employment Act, the national minimum wage notice and SASSA for grants.'],
        ['Can I use the result as an official figure?', 'No. Results are estimates for planning, not tax, legal or financial advice. Always check with SARS, your employer, the agency in charge or a registered tax practitioner.'],
        ['How do I save a calculator?', 'Tap ☆ Save. It shows up under “My saved calculators” on this device.'],
        ['I found a mistake. How do I report it?', 'Use the “Report an error” page linked at the bottom of every page. We fix mistakes as fast as we can.'],
    ],
    'share_text': 'Check out this calculator:',
})
S['share_names'] = {'whatsapp': 'WhatsApp', 'facebook': 'Facebook', 'x': 'X', 'copy': 'Copy link', 'fav': '☆ Save',
                    'telegram': 'Telegram', 'instagram': 'Instagram', 'sms': 'SMS', 'email': 'Email'}
S['news_tabs'] = {'news': 'News', 'dates': 'Exam dates', 'notices': 'Updates'}
D['s'] = S

# ------------------------------------------------------------------ 시험 글자 (매트릭 NSC — 지금은 '준비 중')
E = copy.deepcopy(B['exam'])
for k_ in ('abbr', 'full', 'abbr_fmt', 'full_fmt', 'full_round'):  # 인도 시험의 줄임말·정식 이름은 물려받지 않음 (2026-12-23)
    E.pop(k_, None)
for k in ('part_sub', 'notes', 'cad_rx', 'cad_lower', 'names', 'orgs'):
    E.pop(k, None)
E.update({
    'home_h1_html': 'Matric & exams <b>past papers and memos</b>',
    'home_lead': 'Matric (NSC) past papers and memos from the Department of Basic Education. We check each paper against the official source first — papers marked “in preparation” open here once they’ve been checked.',
    'search_ph': 'Search exams: Matric, NSC…',
    'rows': [['Matric', 'group:outro']],
    'subjects': [],
    'links': [],
    'result_link': '',
    'groups': {'outro': 'Matric', 'vestibular': 'Other exams', 'licenca': 'Other exams', 'servidor': 'Other exams',
               'policia': 'Other exams', 'militar': 'Other exams', 'professor': 'Other exams'},
    'tabs': ['Matric', 'All exams'],
    'tabs_all': 'All exams',
    'names': {'nsc': 'Matric (NSC)'},
    'orgs': {'nsc': 'Department of Basic Education'},
    'ban_new': 'New: {exam} {year} memos',
    'ban_sub': 'Official memos for {n} papers',
    'solve_h': 'Exams on this site',
    'solve_sd': 'Pick by type or search by name',
    'about': 'We link to the past papers and memos published by the Department of Basic Education and check them against the official source before they open here. Once a paper is ready, you can write it with the real time limit — no sign-up — and check your answers against the official memo.',
    'prep': 'in preparation',
    'resolve': 'Check answers',
    'files_col': 'Papers & memos',
    'list_h1': '{exam} <b>past papers & memos</b> {y0}–{y1}',
    'list_title': '{exam} past papers and memos {y0}–{y1}',
    'list_desc': 'Official {exam} past papers and memos ({org}). Write the paper and check your answers against the memo.',
    'chips_days': 'November & May/June',
    'round_title': '{exam} {year}: official papers and memos',
    'round_desc': 'Official {exam} {year} papers with the {org} memos.',
    'round_h1': '{exam} {year} <b>papers & memos</b>',
    'round_lead': '{exam} {year} papers and memos ({org}). ▶ opens an answer sheet with the clock set to the real time limit.',
    'pick_part': 'Find your subject and paper below. ▶ opens the answer sheet; once you’ve filled it in, it’s marked right away.',
    'file_prova': 'Question paper',
    'file_gab': 'Official memo',
    'file_essay': 'Written answers — see the question paper',
    'whole': '▶ Whole paper · {n} questions{t}',
    'annulled': 'cancelled',
    'open_item': 'not marked',
    'gab': 'memo',
    'map_video_q': '{exam} {year} question {q} explained',
    'how_resolver_h': 'How “Check answers” works',
    'how_resolver': 'Tap ▶ next to a paper. A new window opens with the answer sheet and a clock set to the real time limit. Mark your answers; when you finish or time runs out, they’re checked against the official memo.',
    'faq': [['Where do the memos come from?', 'From the official memos and marking guidelines published by the {org}. Cancelled questions count as correct for everyone.'],
            ['Can I do just one section?', 'Yes. Each section has its own ▶ button, with the clock cut to match the number of questions.'],
            ['Is the question paper on this site?', 'No. We link to the official papers and memos ({org}). Keep the question paper open next to you and mark your answers.']],
    'src': 'Source: {org} — official past papers and memos. The files open from the official website.',
    'r_card': 'Answer sheet',
    'r_card_hint': 'Mark the answers you chose. Tap again to clear. When time runs out, it’s marked automatically.',
    'r_by_area': 'By section',
    'r_video_q': '{exam} {year} question {q} explained',
    'r_sisu': 'More tools',
    'r_whole': 'Whole paper',
    'r_score': 'Marks',
    'r_res_h': 'Your mark',
    'r_attempt_note': 'Only the first {n} questions you answered are marked.',
    'r_annulled_note': 'Cancelled questions count as correct for everyone.',
    'r_iframe_note': 'The paper opens from the official website. If it doesn’t show up here, use “Open in a new tab” or “Side by side”. The pen tools draw on a scratch layer on top.',
    'r_nopdf': 'The question paper isn’t posted here. Keep it open next to you and mark your answers on the answer sheet.',
    'r_timeup': 'Time’s up. Your paper has been marked.',
    'r_done_go': 'Mark it now',
    'r_done_s': 'Mark it now or go back and check.',
    'r_hist_empty': 'Your marked attempts show up here.',
    'r_autosave': ['Your answers and the time left are saved — come back and you’ll see Resume.', 'Pen marks and highlights are kept for each paper.', 'Every marked attempt goes to History, with “Retry the ones I missed”.'],
    'r_continue': 'You have a paper in progress. Pick up where you left off?',
    'r_other_years': 'Same exam, other years',
    'e_title': '{exam} {year} · Written answer',
    'e_theme': 'Topic',
    'e_theme_note': 'The topic and any source texts are in the official question paper. Open the paper to read them.',
    'e_open_pdf': 'Open the official paper',
    'e_open_rubric': 'Official marking guideline',
    'e_send': 'Hand it in and mark it',
    'e_self_h': 'Mark it yourself with the official memo',
    'e_self_note': 'Pick a level for each criterion by comparing your writing with the official marking guideline.',
    'e_total': 'Estimated mark',
    'e_tips_h': 'Before you hand it in',
    'e_video_q': '{exam} {year} essay explained',
    'side_solve': '⭐ Try one now',
    'saved_empty': 'Tap ☆ on an exam to keep it here. It stays on this device only.',
    't_title_0': '{ex} {y} papers and memos{secs}',
    't_title_1': '{ex} {y} papers and memos ({a})',
    't_title_n': '{ex} {y} papers and memos ({a}, {b})',
    't_desc': '{ex} {y} — {what}. Official papers and memos ({org}){cads}: write the paper and check your answers against the memo.',
    't_cad_h': ' — papers & memos',
    't_card_only': 'Answer sheet',
    't_card_only_note': 'The question paper isn’t posted here — keep it open next to you and mark your answers.',
    't_faq_score_q': 'How is the {ex} marked?',
    't_years_a': 'Years with papers and memos we’ve checked against the official source have a ▶ button. The others show “{prep}” until we’ve checked them.',
    't_ncad': '{n} papers',
    't_home_title': '{cat}: Matric past papers and memos | {site}',
    't_cad_faq_q': 'How do I check my {ex} {y} answers for {cad}?',
    't_cad_faq_a': 'Open the “{cad}” section on this page and tap ▶. The answer sheet is already loaded with the official memo for {cad}{ann}.',
    't_cad_faq_ann': ' — cancelled questions ({q}) count as correct for everyone',
    'k_nof': '{n} of {o}',
    'upcoming': [],
})
D['exam'] = E

out = os.path.join(HERE, 'za.json')
json.dump(D, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, len(json.dumps(D)))
