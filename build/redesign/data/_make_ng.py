"""나이지리아(/ng/) 나라 데이터 만들기 (2026-12-23) — 인도 파일(in.json, 영어)의 키 구조를 틀로 쓰고 나이지리아 영어로 바꿔 ng.json 을 씀.
고칠 때 이 파일을 고쳐 다시 돌리면 됨:  python3 build/redesign/data/_make_ng.py
- /ng/ 계산기는 15개 + 정부 제도 안내 1개뿐이라 머리글 분야 줄에는 계산기가 있는 분야만 둠(세금·사업 분야는 나이지리아 계산기가 없어 뺌, PAYE 는 '급여·PAYE' 분야).
- 'tools'(생활 도구)는 엔진의 기본 분야(분류 못 한 새 페이지가 들어가는 곳)라 목록에는 남겨 둠(분야 줄에는 없음).
- 시험: build/exams/ng/ 의 JAMB UTME·WAEC WASSCE 는 build/exams/ready.json 에 없어 '준비 중'으로만 보임."""
import copy, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
B = json.load(open(os.path.join(HERE, 'in.json'), encoding='utf-8'))
D = {}

D.update({
    'cc': 'ng', 'lang': 'en-NG', 'country': 'Nigeria', 'flag': '🇳🇬', 'site_name': 'Hong Life Calculators',
    'year': 2026, 'next_year': 2027, 'num_locale': 'en-NG',
    '_note': '나이지리아 영어(/ng/). 만드는 스크립트: data/_make_ng.py',
    'cat_dir': 'category', 'exam_dir': 'exams', 'notices_slug': 'updates.html', 'faq_slug': 'faq.html',
    'thousands_sep': ',',
    'bar': ['gw', 'benefits', 'save', 'money', 'estate', 'car', 'exam'],
    'g12': ['stock', 'health', 'baby', 'math', 'sci', 'tech', 'conv', 'games', 'ai'],
    'en_hubs': {'stock': '/en/money/', 'health': '/en/health/', 'baby': '/en/health/', 'math': '/en/math/', 'sci': '/en/science/',
                'tech': '/en/tech/', 'conv': '/en/convert/', 'games': '/en/sports/', 'ai': '/en/ai/', 'tools': '/en/home/'},
    # 나이지리아에서 많이 쓰는 순서 (지시대로): 왓츠앱 → 페이스북 → X → 텔레그램 → 링크 복사
    'share': ['whatsapp', 'facebook', 'x', 'telegram', 'copy'],
    'visitors_api': None,
    'news': [],
    # PAYE 페이지의 '…I work for a company…' 같은 소제목(말줄임표로 시작)이 카드 ✓ 줄에 나오지 않게 실제 질문 2개를 고름
    'cards': {'/ng/paye-tax-calculator.html': {'uses': ['Is the first ₦800,000 tax-free in 2026?', 'Do minimum wage earners pay PAYE in 2026?']}},
    'medical_cats': ['health'],
    'medical_note': 'For information only — not medical advice. Please speak to your doctor.',
    'legal_cats': ['gw', 'benefits', 'save', 'money', 'estate', 'stock', 'baby'],
    'legal_note': 'Estimates for planning only — not tax, legal or financial advice. Rules and rates change, so check the official source or speak to a chartered accountant or tax adviser.',
})

# ------------------------------------------------------------------ 분야 넣기
N = lambda f: '/ng/%s.html' % f  # noqa
D['rules'] = [['/ng/benefits/', 'benefits'], ['/ng/exams/', 'exam']]
D['example_prefixes'] = []
OV = {
    'gw': ['paye-tax-calculator', 'pension-contribution-calculator', 'nhf-contribution-calculator'],
    'save': ['compound-interest-calculator', 'savings-goal-calculator', 'emergency-fund-calculator', 'retirement-savings-calculator'],
    'money': ['loan-amortization-calculator', 'debt-payoff-calculator', '50-30-20-budget-calculator', 'inflation-calculator'],
    'estate': ['rent-vs-buy-calculator'],
    'car': ['fuel-cost-calculator'],
    'baby': ['maternity-leave-pay-calculator'],
}
D['overrides'] = {N(f): cid for cid, fs in OV.items() for f in fs}
D['overrides']['/ng/benefits/'] = 'benefits'

# 공식 기관 바로가기 (우리 나이지리아 페이지 출처 줄에 이미 쓰인 주소 위주 — 이 작업 환경에서는 열어 보지 못함, 검토 때 확인)
NRS = ['Nigeria Revenue Service (NRS)', 'https://www.nrs.gov.ng/']
NTA = ['Nigeria Tax Act 2025', 'https://www.nrs.gov.ng/tax-laws/nigeria-tax-act-2025']
PENCOM = ['National Pension Commission (PenCom)', 'https://www.pencom.gov.ng/']
FMBN = ['Federal Mortgage Bank of Nigeria (NHF)', 'https://www.fmbn.gov.ng/']
LABOUR = ['Labour Act (Laws of Nigeria)', 'https://lawsofnigeria.placng.org/laws/L1.pdf']
NHIA = ['National Health Insurance Authority (NHIA)', 'https://www.nhia.gov.ng/']
NELF = ['NELFUND student loans', 'https://www.nelf.gov.ng/']
NASSP = ['National Social Safety Nets (NASSP)', 'https://nassp.gov.ng/']
CBN = ['Central Bank of Nigeria', 'https://www.cbn.gov.ng/']
NBS = ['National Bureau of Statistics', 'https://nigerianstat.gov.ng/']
JAMB = ['JAMB', 'https://www.jamb.gov.ng/']
WAEC = ['WAEC Nigeria', 'https://www.waecnigeria.org/']

D['folds_default'] = [['Tax & pay', [NRS, PENCOM]], ['Banking & prices', [CBN, NBS]], ['Government programmes', [NASSP, NHIA]]]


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
    cat('gw', 'salary-and-paye', 'Salary & PAYE', 'local',
        'PAYE under the Nigeria Tax Act 2025, your take-home pay, pension (RSA) and National Housing Fund deductions.',
        'Salary calculators for Nigeria: work out your PAYE under the Nigeria Tax Act 2025 with the tax-free band, pension and rent relief, see your monthly take-home pay, and check your Retirement Savings Account contributions (8% from you, 10% from your employer) and your 2.5% National Housing Fund deduction.',
        'PAYE, take-home pay, pension',
        [['PAYE & take-home', 'paye'], ['Pension (RSA)', 'pension'], ['NHF', 'nhf']], [],
        [['Tax', [NRS, NTA]], ['Pension', [PENCOM]], ['Housing fund', [FMBN]]]),
    cat('benefits', 'government-programmes', 'Government programmes', 'local',
        'NASSP cash transfers, NELFUND student loans, NHIA health insurance, NHF mortgages and rent relief — who qualifies and where to apply.',
        'A guide to the main national support programmes in Nigeria: cash transfers for households on the National Social Register, NELFUND student loans, health insurance through the NHIA, National Housing Fund mortgages, the Contributory Pension Scheme and the new rent relief. Always confirm eligibility and apply on the official website — official programmes never ask for a fee.',
        'NELFUND, NHIA, cash transfer',
        [['All programmes', 'benefits/']], [],
        [['Social support', [NASSP]], ['Students & health', [NELF, NHIA]], ['Housing & pension', [FMBN, PENCOM]]]),
    cat('save', 'savings-and-retirement', 'Savings & retirement', 'local',
        'Compound interest, savings goals, an emergency fund and how much you need to retire.',
        'Savings calculators in naira: how your money grows with compound interest and monthly deposits, how much to put aside each month for a goal, how big your emergency fund should be and the nest egg you need for retirement.',
        'compound interest, savings goal',
        [['Interest', 'compound'], ['Goals', 'goal'], ['Emergency fund', 'emergency'], ['Retirement', 'retire']], [],
        [['Pension', [PENCOM]], ['Banking', [CBN]], ['Prices', [NBS]]]),
    cat('money', 'loans-and-budget', 'Loans & budget', 'local',
        'Loan repayments, paying off debt, the 50/30/20 budget and what inflation does to your naira.',
        'Loan and budgeting calculators: the monthly repayment and schedule for any loan, how long it takes to clear a credit card or loan, a simple 50/30/20 budget for your take-home pay and what inflation does to your money over time.',
        'loan, debt, budget',
        [['Loans', 'loan'], ['Debt', 'debt'], ['Budget', 'budget'], ['Inflation', 'inflation']], [],
        [['Banking & loans', [CBN]], ['Inflation figures', [NBS]], ['Tax', [NRS]]]),
    cat('estate', 'rent-and-housing', 'Rent & housing', 'local',
        'Rent or buy your home — and the National Housing Fund that backs low-interest mortgages.',
        'Housing calculators for Nigeria: compare buying a home with renting and investing the difference. The National Housing Fund calculator (under Salary & PAYE) shows what you pay in towards an NHF mortgage.',
        'rent or buy',
        [['Rent or buy', 'rent']], [],
        [['Mortgages', [FMBN]], ['Rent relief', [NTA]], ['Banking', [CBN]]]),
    cat('car', 'cars-and-fuel', 'Cars & fuel', 'local',
        'Fuel cost for any trip in naira, from distance, fuel consumption and the pump price.',
        'Car calculators for Nigeria: the fuel cost of a trip from the distance, your car’s fuel consumption and the pump price per litre, split between everyone in the car.',
        'fuel cost, trip',
        [['Fuel', 'fuel']], [],
        [['Prices', [NBS]], ['Banking', [CBN]], ['Tax', [NRS]]]),
    cat('tools', 'everyday-tools', 'Everyday tools', 'local',
        'Handy everyday tools.',
        'Handy tools for everyday life. Calculators for this topic are in our full library for now.',
        'tools'),
    cat('exam', 'exams-and-results', 'Exams & results', 'local',
        'JAMB UTME and WAEC WASSCE — past papers with an online answer sheet, in preparation.',
        'Past papers for JAMB UTME and WAEC WASSCE with an online answer sheet and the real time limit are in preparation. An exam opens here only after its answer key has been checked against the official source.',
        'JAMB, WAEC',
        [['JAMB', 'jamb|utme'], ['WAEC', 'waec|wassce']], [],
        [['University entrance', [JAMB]], ['School certificate', [WAEC]], ['Student loans', [NELF]]], exam=True),
    cat('stock', 'shares-and-investing', 'Shares & investing', 'common',
        'Calculators for shares, funds and investment returns.',
        'Investing calculators for shares, mutual funds and returns. The value of investments can go down as well as up.',
        'returns, shares'),
    cat('health', 'health-and-fitness', 'Health & fitness', 'common', 'BMI, calories, fitness and wellness calculators.',
        'Health, fitness and wellness calculators. Results are for information only and don’t replace advice from a doctor.', 'BMI, calories'),
    cat('baby', 'pregnancy-and-children', 'Pregnancy & children', 'common', 'Maternity leave pay under the Labour Act, due dates and raising children.',
        'Calculators for pregnancy and raising children, including your maternity leave pay under the Labour Act.', 'maternity leave',
        [['Maternity leave', 'maternity']], [],
        [['Labour law', [LABOUR]], ['Health insurance', [NHIA]], ['Support', [NASSP]]]),
    cat('math', 'maths-and-statistics', 'Maths & statistics', 'common', 'Percentages, fractions, geometry, statistics and more.',
        'Maths and statistics calculators that show each step.', 'percentage, fractions'),
    cat('sci', 'science-and-engineering', 'Science & engineering', 'common', 'Physics, chemistry and engineering formulas.',
        'Physics and chemistry calculators with the formulas shown.', 'Ohm’s law, density'),
    cat('tech', 'it-and-development', 'IT & development', 'common', 'Bytes, passwords and tools for developers.',
        'Tools for tech work: data sizes, passwords, encoders and more.', 'bytes, password'),
    cat('conv', 'unit-converters', 'Unit converters', 'common', 'Convert length, weight, temperature and more.',
        'Everyday unit converters for metric and imperial measures.', 'cm to inches, kg'),
    cat('games', 'games-and-sports', 'Games & sports', 'common', 'Football and sports stats, game odds and quick browser games.',
        'Sports and game calculators that run right in your browser.', 'football, odds'),
    cat('ai', 'ai-and-business', 'AI & business', 'common', 'AI tool costs and numbers for businesses.',
        'Calculators for the cost of AI tools and other business maths.', 'AI cost'),
]
for c in D['categories']:
    c['icon'] = ic.get(c['id'], c['icon'])

# ------------------------------------------------------------------ 첫 화면 묶음
D['seasons'] = [
    {'months': [12, 1, 2], 'title': 'New year · plan your money', 'sd': 'What people are checking right now',
     'items': [N('paye-tax-calculator'), N('50-30-20-budget-calculator'), N('savings-goal-calculator'), N('emergency-fund-calculator')]},
    {'months': [3, 4, 5, 6, 7, 8], 'title': 'Mid-year money check', 'sd': 'What people are checking right now',
     'items': [N('inflation-calculator'), N('debt-payoff-calculator'), N('loan-amortization-calculator'), N('compound-interest-calculator')]},
    {'months': [9, 10, 11], 'title': 'Before the year ends · pension & savings', 'sd': 'What people are checking right now',
     'items': [N('pension-contribution-calculator'), N('retirement-savings-calculator'), N('savings-goal-calculator'), N('50-30-20-budget-calculator')]},
]
D['topics'] = [
    {'name': 'Salary & PAYE', 'icon': 'ic-gw.svg', 'items': [N('paye-tax-calculator'), N('pension-contribution-calculator'), N('nhf-contribution-calculator'), N('maternity-leave-pay-calculator')]},
    {'name': 'Savings', 'icon': 'ic-save.svg', 'items': [N('compound-interest-calculator'), N('savings-goal-calculator'), N('emergency-fund-calculator'), N('retirement-savings-calculator')]},
    {'name': 'Loans & budget', 'icon': 'ic-money.svg', 'items': [N('loan-amortization-calculator'), N('debt-payoff-calculator'), N('50-30-20-budget-calculator'), N('inflation-calculator')]},
    {'name': 'Home & car', 'icon': 'ic-estate.svg', 'items': [N('rent-vs-buy-calculator'), N('nhf-contribution-calculator'), N('fuel-cost-calculator')]},
    {'name': 'Government programmes', 'icon': 'ic-benefit.svg', 'items': ['/ng/benefits/', N('nhf-contribution-calculator'), N('pension-contribution-calculator'), N('paye-tax-calculator')]},
]
D['flows'] = [
    {'title': 'Your take-home pay', 'items': [N('paye-tax-calculator'), N('pension-contribution-calculator'), N('nhf-contribution-calculator')]},
    {'title': 'Having a baby', 'items': [N('maternity-leave-pay-calculator'), N('50-30-20-budget-calculator'), N('emergency-fund-calculator')]},
    {'title': 'Planning retirement', 'items': [N('retirement-savings-calculator'), N('compound-interest-calculator'), N('pension-contribution-calculator')]},
    {'title': 'Saving money', 'items': [N('50-30-20-budget-calculator'), N('emergency-fund-calculator'), N('savings-goal-calculator'), N('compound-interest-calculator')]},
    {'title': 'Getting out of debt', 'items': [N('debt-payoff-calculator'), N('loan-amortization-calculator'), N('50-30-20-budget-calculator')]},
    {'title': 'Renting or buying a home', 'items': [N('rent-vs-buy-calculator'), N('loan-amortization-calculator'), N('savings-goal-calculator')]},
    {'title': 'Rising prices', 'items': [N('inflation-calculator'), N('fuel-cost-calculator'), N('50-30-20-budget-calculator')]},
]

# ------------------------------------------------------------------ 화면 글자 (인도 영어 틀 → 나이지리아 영어)
S = copy.deepcopy(B['s'])
S.update({
    'search_main_ph': 'Try: PAYE, pension, loan',
    'main_h1_html': '<em>Calculators</em> for Nigeria',
    'main_lead': 'PAYE under the Nigeria Tax Act 2025, pension, NHF, savings and loans — free, no sign-up, works on your phone.',
    'cnt_exams': 'answer keys',
    'mo_f2': 'Every line of the working shown',
    'mo_f1a': 'Monthly gross pay (₦)', 'mo_f1a_v': 500000, 'mo_f1b': 'Tax year from January',
    'about': 'Calculators built on official Nigerian rules and rates — the Nigeria Tax Act 2025, the Pension Reform Act 2014, the National Housing Fund Act and the Labour Act, with the agency behind each one. The maths runs on your device, and there’s no sign-up.',
    'sec_cat_sd': 'Every category for Nigeria',
    'insta_tip': 'Link copied — paste it into Instagram (Stories or bio).',
    'uses_default': ['Quick maths on your phone', 'Save it and compare later'],
    'tab_ex': 'Tables & guides',
    'en_more': 'More calculators on this topic in our full library →',
    'meta_where_v': 'web · Android · iPhone · PC',
    'faq': [
        ['Are the calculators free?', 'Yes. Every calculator is free and there’s no sign-up.'],
        ['Are my numbers sent anywhere?', 'No. The maths runs in your own browser.'],
        ['Where do the rules and rates come from?', 'From the official sources listed on each page — for example the Nigeria Tax Act 2025 published by the Nigeria Revenue Service, PenCom for pensions and the Federal Mortgage Bank of Nigeria for the National Housing Fund.'],
        ['Can I use the result as an official figure?', 'No. Results are estimates for planning, not tax, legal or financial advice. Always check with the agency in charge, your employer or a chartered accountant.'],
        ['How do I save a calculator?', 'Tap ☆ Save. It shows up under “My saved calculators” on this device.'],
        ['I found a mistake. How do I report it?', 'Use the “Report an error” page linked at the bottom of every page. We fix mistakes as fast as we can.'],
    ],
    'share_text': 'Check out this calculator:',
})
S['share_names'] = {'whatsapp': 'WhatsApp', 'facebook': 'Facebook', 'x': 'X', 'telegram': 'Telegram', 'copy': 'Copy link',
                    'instagram': 'Instagram', 'fav': '☆ Save', 'sms': 'SMS', 'email': 'Email'}
S['news_tabs'] = {'news': 'News', 'dates': 'Exam dates', 'notices': 'Updates'}
D['s'] = S

# ------------------------------------------------------------------ 시험 글자 (공개 회차 없음 → '준비 중' 화면 + 풀기·글쓰기 창은 나이지리아 영어로 준비)
E = copy.deepcopy(B['exam'])
for k_ in ('abbr', 'full', 'abbr_fmt', 'full_fmt', 'full_round'):  # 인도 시험의 줄임말·정식 이름은 물려받지 않음 (2026-12-23)
    E.pop(k_, None)
for k in ('part_sub', 'cad_rx', 'cad_lower', 'notes', 'r_attempt_note', 'part_from_label', 'part_first', 't_no_cad_faq'):
    E.pop(k, None)


def ng_words(v):
    """인도 시험 문장의 낱말을 나이지리아 시험 낱말로 (OMR sheet → answer sheet, test booklet → question paper 등)"""
    if isinstance(v, str):
        for a, b in (('OMR sheet', 'answer sheet'), ('test booklet code or set', 'paper type'), ('test booklet', 'question paper'),
                     ('booklet versions', 'paper types'), ('your booklet', 'your paper'), ('Test booklet', 'Question paper')):
            v = v.replace(a, b)
        return v
    if isinstance(v, list):
        return [ng_words(x) for x in v]
    if isinstance(v, dict):
        return {k: ng_words(x) for k, x in v.items()}
    return v


E = {k: ng_words(v) for k, v in E.items()}
E.update({
    'home_h1_html': 'Exams & results <b>JAMB · WAEC</b>',
    'home_lead': 'JAMB UTME and WAEC WASSCE past papers with an online answer sheet are in preparation. We only open an exam once its answer key has been checked against the official source.',
    'search_ph': 'Search exams: JAMB, WAEC…',
    'rows': [['University entrance', 'group:vestibular'], ['School certificate', 'group:outro']],
    'subjects': [['English', 'English'], ['Mathematics', 'Mathematics']],
    'links': [],
    'result_link': '/ng/category/exams-and-results.html',
    'groups': {'vestibular': 'University entrance', 'outro': 'School certificate'},
    'tabs': ['University entrance', 'School certificate', 'All exams'],
    'tabs_all': 'All exams',
    'names': {'jamb-utme': 'JAMB UTME', 'waec-wassce': 'WAEC WASSCE'},
    'orgs': {'jamb-utme': 'JAMB', 'waec-wassce': 'WAEC'},
    'ban_new': 'New: {exam} {year} answer key',
    'ban_sub': 'Official key for {n} paper types',
    'solve_h': 'Exams on this site',
    'solve_sd': 'Pick by type of exam',
    'about': 'We collect past papers and answer keys from the bodies that run each exam — JAMB for the UTME and WAEC for the WASSCE. An exam opens here, with an online answer sheet and the real time limit, only after its answer key has been checked against the official source. Until then it shows “in preparation”.',
    'resolve': 'Mark it',
    'files_col': 'Papers',
    'list_h1': '{exam} <b>past papers</b> {y0}–{y1}',
    'list_title': '{exam} past questions {y0}–{y1}: mark your answers online',
    'list_desc': '{exam} past papers with the official answer key ({org}). Mark your answers on an online answer sheet and see how many you got right.',
    'chips_days': 'all sittings',
    'round_title': '{exam} {year}: past paper and answer key',
    'round_desc': '{exam} {year} past paper with the {org} answer key.',
    'round_h1': '{exam} {year} <b>past paper & answer key</b>',
    'round_lead': '{exam} {year} answer key ({org}). ▶ opens an answer sheet loaded with the key and marks it the moment you finish.',
    'pick_part': 'Find your paper below. Next to each subject, ▶ opens the answer sheet; once you’ve filled it in, it’s marked right away.',
    'whole': '▶ Whole paper · {n} questions{t}',
    'annulled': 'cancelled',
    'open_item': 'not marked',
    'map_video_q': '{exam} {year} question {q} solution',
    'how_resolver_h': 'How “Mark it” works',
    'how_resolver': 'Tap ▶ next to a subject. A new window opens with the answer sheet and a clock set to the real time limit. Shade the answers you chose; when you finish or time runs out, it’s marked against the official key.',
    'faq': [['Where does the answer key come from?', 'From the official answer key ({org}). Cancelled questions count as correct for everyone; questions that are not marked are left out of the score.'],
            ['Can I mark just one subject?', 'Yes. Each subject has its own ▶ button, with the clock cut to match the number of questions.'],
            ['Is the question paper on this site?', 'Only where the exam body allows it. Otherwise we link to the official files ({org}) — keep the paper next to you and shade the answers you chose.']],
    'src': 'Source: {org} — official answer keys. The files open from the official website.',
    'r_card': 'Answer sheet',
    'r_card_hint': 'Shade the answers you chose. Tap again to clear. When time runs out, it’s marked automatically.',
    'r_score': 'Score',
    'r_sisu': 'More exam tools',
    'r_whole': 'Whole paper',
    'r_annulled_note': 'Cancelled questions count as correct for everyone.',
    'r_iframe_note': 'The paper opens from the official website. If it doesn’t show up here, use “Open in a new tab” or “Side by side”. The pen tools draw on a scratch layer on top.',
    'r_nopdf': 'The question paper isn’t posted here. Keep the paper next to you and shade the answers you chose on the answer sheet.',
    'r_done_go': 'Mark it now', 'r_done_s': 'Mark it now or go back and check.', 'r_timeup': 'Time’s up. Your paper has been marked.',
    'r_hist_empty': 'Your marked attempts show up here.',
    'r_autosave': ['Your answers and the time left are saved — come back and you’ll see Resume.', 'Pen marks and highlights are kept for each paper.',
                   'Every marked attempt goes to History, with “Retry the ones I missed”.'],
    'r_continue': 'You have a paper in progress. Pick up where you left off?',
    'e_title': '{exam} {year} · Essay',
    'file_essay': 'Essay — question in the official paper',
    'file_prova': 'Question paper',
    'e_theme_note': 'The question and any passages are in the official question paper. Open the paper to read them.',
    'e_open_pdf': 'Open the official paper',
    'e_open_rubric': 'Chief Examiner’s report',
    'e_self_h': 'Mark it yourself with the official guide',
    'e_self_note': 'Pick a level for each part by comparing your answer with the official marking guide and the Chief Examiner’s comments.',
    'e_send': 'Hand it in and mark it',
    'e_total': 'Estimated mark',
    'side_solve': '⭐ Mark one now',
    'tri_h': 'Why your score isn’t just the number right',
    'tri': 'When an exam uses scaled scores, each question’s difficulty counts. That’s why we show the number right by subject.',
    't_title_0': '{ex} {y} past questions and answers{secs}: mark your answers online',
    't_title_1': '{ex} {y} past questions and answers ({a}): mark your answers online',
    't_title_n': '{ex} {y} past questions and answers ({a}, {b}): mark your answers online',
    't_desc': '{ex} {y} — {what}. Official answer key ({org}){cads}: mark your answers on an online answer sheet and see how many you got right in each subject.',
    't_cad_h': ' — answer key & marking',
    't_card_only': 'Answer sheet',
    't_card_only_note': 'The question paper isn’t posted here — keep the paper next to you and shade the answers you chose.',
    't_faq_score_q': 'How is the {ex} marked?',
    't_years_a': 'Years with an answer key we’ve checked against the official source have a ▶ button. The others show “{prep}” until we’ve checked the official key.',
    't_ncad': '{n} paper types',
    't_home_title': '{cat}: JAMB and WAEC past papers with answer keys | {site}',
    't_cad_faq_q': 'How do I mark my {ex} {y} answers for {cad}?',
    't_cad_faq_a': 'Open the “{cad}” section on this page and tap ▶ next to a subject. The answer sheet is already loaded with the official key for {cad}{ann}.',
    't_cad_faq_ann': ' — cancelled questions ({q}) count as correct for everyone',
    'upcoming': [],
})
D['exam'] = E

# ------------------------------------------------------------------ 검사: 인도·한국어 낱말이 남으면 멈춤
txt = json.dumps(D, ensure_ascii=False)
bad = [w for w in ('India', 'Indian', '₹', 'lakh', 'crore', 'NEET', 'CLAT', 'NTA', 'CBSE', 'SEBI', 'EPFO', ' FY ', 'OMR', '/in/', 'booklet', 'dropped', 'withdrawn')
       if w in txt]
assert not bad, bad
assert not re.search(r'[\uac00-\ud7a3]', json.dumps({k: v for k, v in D.items() if k != '_note'}, ensure_ascii=False)), 'Korean in data'
ART = '/home/claude/_site/assets/art'  # 빌드된 사이트가 있을 때만 그림 파일 이름 확인 (없으면 건너뜀)
if os.path.isdir(ART):
    for ic_ in [c['icon'] for c in D['categories']] + [t['icon'] for t in D['topics']]:
        assert os.path.exists(os.path.join(ART, ic_)), ic_
out = os.path.join(HERE, 'ng.json')
json.dump(D, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, len(txt))
