"""인도(/in/) 나라 데이터 만들기 (2026-12-23) — 미국 파일(us.json)을 틀로 쓰고 인도 영어로 바꿔 in.json 을 씀.
고칠 때 이 파일을 고쳐 다시 돌리면 됨:  python3 build/redesign/data/_make_in.py
(/hi/ 힌디어 폴더는 건드리지 않음 — 이 데이터는 /in/ 만)"""
import copy, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
U = json.load(open(os.path.join(HERE, 'us.json'), encoding='utf-8'))
D = {}

D.update({
    'cc': 'in', 'lang': 'en-IN', 'country': 'India', 'flag': '🇮🇳', 'site_name': 'Hong Life Calculators',
    'year': 2026, 'next_year': 2027, 'num_locale': 'en-IN',
    '_note': '인도 영어(/in/). 힌디어는 /hi/ 따로 — 여기서 건드리지 않음. 만드는 스크립트: data/_make_in.py',
    'cat_dir': 'category', 'exam_dir': 'exams', 'notices_slug': 'updates.html', 'faq_slug': 'faq.html',
    'thousands_sep': ',',
    # 나라 첫 화면 /in/ 이 검색 제외(유사도 보류)라 새 페이지 머리(분석·광고)는 검색에 열린 이 계산기에서 가져옴 (patch_redesign.py)
    'tpl_from': '/in/salary-in-hand-calculator.html',
    'bar': ['gw', 'tax', 'benefits', 'estate', 'save', 'money', 'biz', 'car', 'tools', 'exam'],
    'g12': ['stock', 'health', 'baby', 'math', 'sci', 'tech', 'conv', 'games', 'ai'],
    'en_hubs': {'stock': '/en/money/', 'health': '/en/health/', 'baby': '/en/health/', 'math': '/en/math/', 'sci': '/en/science/',
                'tech': '/en/tech/', 'conv': '/en/convert/', 'games': '/en/sports/', 'ai': '/en/ai/', 'biz': '/en/biz/', 'tools': '/en/home/'},
    # 인도에서 많이 쓰는 순서: 왓츠앱이 압도적, 그다음 페이스북·텔레그램·X·인스타
    'share': ['whatsapp', 'facebook', 'telegram', 'x', 'instagram', 'fav', 'copy'],
    'visitors_api': None,
    'news': [],
    # 시험 목록 카드: 두 번째 줄이 설명과 똑같이 나오지 않게
    'cards': {'/in/exams/neet-ug/': {'sub': 'Check your answers by test booklet code — Physics, Chemistry and Biology.'},
              '/in/exams/clat/': {'sub': 'Check your answers for Set A, B, C or D against the final key.'}},
    'medical_cats': ['health'],
    'medical_note': 'For information only — not medical advice. Please talk to your doctor.',
    'legal_cats': ['gw', 'tax', 'benefits', 'save', 'stock', 'baby'],
    'legal_note': 'Estimates for planning only — not tax, legal or investment advice. Rules and rates change, so check the official source or a qualified professional (CA or SEBI-registered adviser).',
})

# ------------------------------------------------------------------ 분야 넣기
D['rules'] = [
    ['/in/lpa/', 'gw'], ['/in/salary/', 'gw'], ['/in/gratuity/', 'gw'], ['/in/hra/', 'gw'],
    ['/in/gst/', 'tax'], ['/in/emi/', 'estate'],
    ['/in/epf/', 'save'], ['/in/nps/', 'save'], ['/in/rd/', 'save'], ['/in/sukanya-samriddhi/', 'save'],
    ['/in/benefits/', 'benefits'], ['/in/exams/', 'exam'],
]
D['example_prefixes'] = ['/in/lpa/', '/in/salary/', '/in/emi/', '/in/gratuity/', '/in/hra/', '/in/gst/', '/in/epf/', '/in/nps/', '/in/rd/', '/in/sukanya-samriddhi/']
OV = {
    'gw': ['salary-in-hand-calculator', 'salary-hike-calculator', 'gratuity-calculator', 'hra-exemption-calculator', 'leave-encashment-calculator', 'esic-contribution-calculator'],
    'tax': ['income-tax-calculator', 'advance-tax-calculator', 'capital-gains-tax-calculator', 'section-80c-calculator', 'tds-on-property-calculator', 'gst-calculator'],
    'benefits': ['atal-pension-yojana-calculator'],
    'estate': ['home-loan-eligibility-calculator', 'home-loan-prepayment-calculator', 'rent-vs-buy-calculator', 'land-area-converter'],
    'save': ['ppf-calculator', 'fd-calculator', 'rd-calculator', 'nsc-calculator', 'kvp-calculator', 'scss-calculator', 'post-office-mis-calculator',
             'post-office-time-deposit-calculator', 'sukanya-samriddhi-calculator', 'epf-calculator', 'nps-calculator', 'retirement-corpus-calculator',
             'savings-goal-calculator', 'emergency-fund-calculator', 'net-worth-calculator'],
    'money': ['emi-calculator', 'personal-loan-calculator', 'education-loan-calculator', 'gold-loan-calculator', 'credit-card-interest-calculator',
              '50-30-20-budget-calculator', 'inflation-calculator'],
    'biz': ['presumptive-tax-calculator', 'upi-qr-code-generator'],
    'car': ['car-on-road-price-calculator', 'car-loan-calculator', 'fuel-cost-calculator'],
    'tools': ['rahu-kaal-today', 'discount-calculator', 'split-bill-calculator', 'unit-price-calculator', 'days-between-dates-calculator',
              'electricity-cost-calculator', 'gold-jewellery-price-calculator'],
    'stock': ['sip-calculator', 'step-up-sip-calculator', 'lumpsum-calculator', 'swp-calculator', 'cagr-calculator'],
    'math': ['percentage-change-calculator'],
    'baby': ['maternity-benefit-calculator'],
    'exam': ['board-percentage-jee-rank-calculator', 'cbse-cgpa-to-percentage-calculator', 'cuet-score-calculator', 'jee-main-score-calculator',
             'neet-score-calculator', 'nta-percentile-calculator'],
}
D['overrides'] = {'/in/%s.html' % f: cid for cid, fs in OV.items() for f in fs}
for f in ('car-loan-emi-5-lakh', 'car-loan-emi-8-lakh', 'car-loan-emi-10-lakh', 'car-loan-emi-15-lakh'):
    D['overrides']['/in/emi/%s.html' % f] = 'car'
for f in ('personal-loan-emi-1-lakh', 'personal-loan-emi-2-lakh', 'personal-loan-emi-5-lakh', 'personal-loan-emi-10-lakh'):
    D['overrides']['/in/emi/%s.html' % f] = 'money'

# 공식 기관 바로가기 (홈 주소 위주 — 이 작업 환경에서는 열어 보지 못함, 검토 때 확인)
ITD = ['Income Tax Department', 'https://www.incometaxindia.gov.in/']
EFIL = ['Income tax e-filing portal', 'https://www.incometax.gov.in/']
GST = ['GST portal', 'https://www.gst.gov.in/']
EPFO = ['EPFO', 'https://www.epfindia.gov.in/']
ESIC = ['ESIC', 'https://www.esic.gov.in/']
LAB = ['Ministry of Labour & Employment', 'https://labour.gov.in/']
POST = ['India Post — savings schemes', 'https://www.indiapost.gov.in/']
NSI = ['National Savings Institute', 'https://www.nsiindia.gov.in/']
RBI = ['Reserve Bank of India', 'https://www.rbi.org.in/']
PFRDA = ['PFRDA (NPS & Atal Pension)', 'https://www.pfrda.org.in/']
MYS = ['myScheme', 'https://www.myscheme.gov.in/']
NPCI = ['NPCI — UPI', 'https://www.npci.org.in/']
PARI = ['Parivahan Sewa', 'https://parivahan.gov.in/']
AMFI = ['AMFI', 'https://www.amfiindia.com/']
SEBI = ['SEBI', 'https://www.sebi.gov.in/']
NTA = ['National Testing Agency', 'https://nta.ac.in/']
NEET = ['NEET (UG) — NTA', 'https://neet.nta.nic.in/']
CLAT = ['Consortium of NLUs (CLAT)', 'https://consortiumofnlus.ac.in/']
CBSE = ['CBSE', 'https://www.cbse.gov.in/']

D['folds_default'] = [['Official sources', [ITD, EPFO]], ['Savings & banking', [RBI, POST]], ['Government schemes', [MYS, PFRDA]]]


def cat(cid, slug, name, scope, desc, about, ex, subcats=(), examples=(), folds=None, icon=None, exam=False):
    c = {'id': cid, 'slug': slug, 'name': name, 'icon': icon or 'ic-%s.svg' % cid, 'scope': scope, 'desc': desc, 'about': about, 'ex': ex,
         'subcats': [list(x) for x in subcats], 'examples': [list(x) for x in examples]}
    if exam:
        c['exam'] = True
    if folds:
        c['folds'] = folds
    return c


ic = {c['id']: c['icon'] for c in U['categories']}
D['categories'] = [
    cat('gw', 'salary-and-jobs', 'Salary & jobs', 'local',
        'In-hand salary from CTC, salary hike, gratuity, HRA, leave encashment and ESIC — FY 2026-27 rules.',
        'Salary calculators for India: turn your CTC into monthly in-hand pay, see what a hike really adds, and work out gratuity, HRA exemption, leave encashment and ESIC contributions. LPA and lakh salary tables are listed as examples.',
        'in-hand salary, gratuity, HRA',
        [['In-hand salary', 'in-hand|salary-in-hand|lpa'], ['Salary hike', 'hike'], ['Gratuity', 'gratuity'], ['HRA', 'hra'], ['Leave & ESIC', 'leave|esic']],
        [['By LPA', 'lpa/\\d'], ['By lakh salary', 'salary/\\d']],
        [['Pay rules', [LAB, EPFO]], ['Tax on salary', [ITD, EFIL]], ['Insurance', [ESIC]]], icon=ic['gw']),
    cat('tax', 'income-tax-and-gst', 'Income tax & GST', 'local',
        'Income tax under the new and old regime for FY 2026-27, capital gains on shares and mutual funds, advance tax, Section 80C, TDS on property and GST.',
        'Tax calculators built on the Income-tax Act 2025 and the Finance Act 2026: compare the new and old regime, work out capital gains on shares and mutual funds, advance tax instalments, Section 80C savings and TDS when you buy property, and add or remove GST from any price.',
        'income tax, GST, capital gains',
        [['Income tax', 'income-tax|advance-tax|80c'], ['Capital gains', 'capital-gains'], ['TDS', 'tds'], ['GST', 'gst']],
        [['GST guides', 'gst/']],
        [['Income tax', [ITD, EFIL]], ['GST', [GST]], ['Banking', [RBI]]], icon=ic['tax']),
    cat('benefits', 'government-schemes', 'Government schemes', 'local',
        'Atal Pension Yojana and a guide to central government schemes — who qualifies and what you get.',
        'Calculators and guides for central government schemes: the guaranteed pension under Atal Pension Yojana and an overview of schemes for families, farmers and senior citizens. Always confirm eligibility on the official scheme portal.',
        'Atal Pension, schemes',
        [['Pension', 'pension|atal'], ['All schemes', 'benefits/']], [],
        [['Find a scheme', [MYS]], ['Pension', [PFRDA]], ['Savings schemes', [POST]]], icon=ic['benefits']),
    cat('estate', 'home-loan-and-property', 'Home loan & property', 'local',
        'Home loan eligibility, prepayment, rent vs buy and a land area converter for bigha, acre, guntha and marla.',
        'Calculators for buying a home in India: how much home loan you can get on your salary, how much interest a prepayment saves, whether renting or buying works out better, and a land area converter for state units like bigha, biswa, katha, guntha and marla. EMI tables by loan amount are listed as examples.',
        'home loan, EMI, bigha',
        [['Home loan', 'home-loan|emi'], ['Rent or buy', 'rent'], ['Land area', 'land|bigha|acre']],
        [['EMI by loan amount', 'emi/emi-for']],
        [['Home loans', [RBI]], ['Tax on property', [ITD]], ['Schemes', [MYS]]], icon=ic['estate']),
    cat('save', 'savings-and-retirement', 'Savings & retirement', 'local',
        'PPF, FD, RD, Sukanya Samriddhi, post office schemes, EPF and NPS — with the current small savings rates.',
        'Savings calculators for India: PPF, fixed and recurring deposits, NSC, Kisan Vikas Patra, SCSS, Post Office MIS and Time Deposit, Sukanya Samriddhi, EPF and NPS, plus a retirement corpus planner, savings goals, an emergency fund and your net worth. Small savings rates follow the Ministry of Finance notification for the current quarter.',
        'PPF, FD, EPF, NPS',
        [['PPF & post office', 'ppf|post-office|nsc|kvp|scss'], ['FD & RD', 'fd-|rd-|rd/'], ['Sukanya Samriddhi', 'sukanya|ssy'],
         ['EPF & NPS', 'epf|nps'], ['Retirement', 'retire'], ['Goals & net worth', 'goal|emergency|net-worth']],
        [['EPF examples', 'epf/'], ['NPS examples', 'nps/'], ['RD examples', 'rd/'], ['SSY examples', 'sukanya-samriddhi/']],
        [['Small savings', [POST, NSI]], ['Provident fund & pension', [EPFO, PFRDA]], ['Deposits', [RBI]]], icon=ic['save']),
    cat('money', 'loans-and-budget', 'Loans, EMI & budget', 'local',
        'Loan EMI, personal, education and gold loans, credit card interest, inflation and the 50/30/20 budget.',
        'Loan and budgeting calculators: monthly EMI for any loan, personal, education and gold loans, how fast credit card interest adds up, what inflation does to your money and a simple 50/30/20 budget for your take-home pay.',
        'EMI, personal loan, gold loan',
        [['EMI & loans', 'emi|loan'], ['Credit card', 'credit-card'], ['Budget & inflation', 'budget|inflation']],
        [['Personal loan EMI', 'personal-loan-emi']],
        [['Loans & cards', [RBI]], ['Consumer help', [['RBI — complaints (CMS)', 'https://cms.rbi.org.in/']]], ['Schemes', [MYS]]], icon=ic['money']),
    cat('biz', 'business-and-self-employed', 'Business & self-employed', 'local',
        'Presumptive tax for small businesses and professionals, and a UPI QR code generator for your shop.',
        'Tools for shop owners, freelancers and professionals: presumptive tax on turnover or gross receipts, and a free UPI QR code you can print for your counter.',
        'presumptive tax, UPI QR',
        [['Tax', 'tax'], ['UPI payments', 'upi']], [],
        [['Tax', [ITD, GST]], ['Payments', [NPCI]], ['Banking', [RBI]]], icon=ic['biz']),
    cat('car', 'cars-and-fuel', 'Cars & fuel', 'local',
        'Car on-road price with GST and road tax, car loan EMI and fuel cost for any trip.',
        'Car calculators for India: the on-road price from the ex-showroom price with GST, road tax and insurance, your car loan EMI and the fuel cost of a trip from your car’s mileage. Car loan EMI tables are listed as examples.',
        'on-road price, car loan, fuel',
        [['On-road price', 'on-road'], ['Car loan', 'car-loan'], ['Fuel', 'fuel']],
        [['Car loan EMI tables', 'car-loan-emi']],
        [['Vehicles', [PARI]], ['Loans', [RBI]], ['Tax', [GST]]], icon=ic['car']),
    cat('tools', 'everyday-tools', 'Everyday tools', 'local',
        'Rahu Kaal today, gold jewellery price, discounts, split the bill, unit price, days between dates and electricity cost.',
        'Handy tools for everyday life in India: today’s Rahu Kaal for your city, the price of gold jewellery with making charges and GST, discounts, splitting a bill, comparing unit prices, counting days between dates and the running cost of your appliances.',
        'Rahu Kaal, gold price, discount',
        [['Rahu Kaal', 'rahu'], ['Gold', 'gold'], ['Shopping', 'discount|unit-price|split'], ['Dates', 'days|date'], ['Electricity', 'electricity']], [],
        None, icon=ic['tools']),
    cat('exam', 'exams-and-results', 'Exams & results', 'local',
        'NEET (UG) and CLAT official answer keys to check online, plus NEET, JEE Main, CUET, NTA percentile and CBSE calculators.',
        'Official final answer keys for NEET (UG) and CLAT — mark the answers you gave on an online OMR sheet and see how many you got right, subject by subject — and calculators for NEET and JEE Main marks, NTA percentile, CUET scores, board percentage and CBSE CGPA.',
        'NEET, JEE Main, CUET',
        [['NEET & JEE', 'neet|jee'], ['CUET & percentile', 'cuet|percentile'], ['Board exams', 'cbse|board']], [],
        [['Testing agency', [NTA, NEET]], ['Law entrance', [CLAT]], ['School boards', [CBSE]]], icon=ic['exam'], exam=True),
    cat('stock', 'mutual-funds-and-sip', 'Mutual funds & SIP', 'common',
        'SIP, step-up SIP, lumpsum, SWP and CAGR calculators for mutual funds and stocks.',
        'Investing calculators for mutual funds and shares: monthly SIP and step-up SIP, one-time lumpsum, systematic withdrawal (SWP) and CAGR. Mutual fund investments are subject to market risks; past returns don’t guarantee future returns.',
        'SIP, lumpsum, SWP',
        [['SIP', 'sip'], ['Lumpsum', 'lumpsum'], ['SWP', 'swp'], ['CAGR', 'cagr']], [],
        [['Mutual funds', [AMFI]], ['Markets', [SEBI]], ['Tax on gains', [ITD]]], icon=ic['stock']),
    cat('health', 'health-and-fitness', 'Health & fitness', 'common', 'BMI, calories, fitness and wellness calculators.',
        'Health, fitness and wellness calculators. Results are for information only and don’t replace advice from a doctor.', 'BMI, calories', icon=ic['health']),
    cat('baby', 'pregnancy-and-kids', 'Pregnancy & kids', 'common', 'Maternity benefit, due dates, ovulation and the cost of raising children.',
        'Calculators for pregnancy and raising children, including your maternity benefit under the labour codes.', 'maternity, due date', icon=ic['baby']),
    cat('math', 'math-and-statistics', 'Maths & statistics', 'common', 'Percentage change, fractions, geometry, statistics and more.',
        'Maths and statistics calculators that show each step.', 'percentage, fractions', icon=ic['math']),
    cat('sci', 'science-and-engineering', 'Science & engineering', 'common', 'Physics, chemistry and engineering formulas.',
        'Physics and chemistry calculators with the formulas shown.', 'Ohm’s law, density', icon=ic['sci']),
    cat('tech', 'it-and-development', 'IT & development', 'common', 'Bytes, passwords and tools for developers.',
        'Tools for tech work: data sizes, passwords, encoders and more.', 'bytes, password', icon=ic['tech']),
    cat('conv', 'unit-converters', 'Unit converters', 'common', 'Convert length, weight, temperature, lakh and crore, and more.',
        'Everyday unit converters for metric measures and Indian number units like lakh and crore.', 'lakh to million, cm', icon=ic['conv']),
    cat('games', 'games-and-sports', 'Games & sports', 'common', 'Cricket and sports stats, game odds and quick browser games.',
        'Sports and game calculators that run right in your browser.', 'cricket, odds', icon=ic['games']),
    cat('ai', 'ai-and-business', 'AI & business', 'common', 'AI API costs and numbers for businesses.',
        'Calculators for the cost of AI tools and other business maths.', 'AI cost', icon=ic['ai']),
]

# ------------------------------------------------------------------ 첫 화면 묶음
I = lambda f: '/in/%s.html' % f  # noqa
D['seasons'] = [
    {'months': [12, 1, 2, 3], 'title': 'Tax-saving season · before 31 March', 'sd': 'What people are checking right now',
     'items': [I('section-80c-calculator'), I('income-tax-calculator'), I('ppf-calculator'), I('nps-calculator')]},
    {'months': [4, 5, 6, 7], 'title': 'New financial year · ITR time', 'sd': 'What people are checking right now',
     'items': [I('income-tax-calculator'), I('salary-in-hand-calculator'), I('hra-exemption-calculator'), I('advance-tax-calculator')]},
    {'months': [8, 9, 10, 11], 'title': 'Festive season', 'sd': 'What people are checking right now',
     'items': [I('gold-jewellery-price-calculator'), I('car-on-road-price-calculator'), I('discount-calculator'), I('personal-loan-calculator')]},
]
D['pick'] = {'title': 'NEET (UG) with the official NTA final answer key',
             'text': 'Pick your test booklet code, mark the answers you gave on the online OMR sheet and see how many you got right in Physics, Chemistry and Biology straight away.',
             'href': '/in/exams/neet-ug/', 'sec': 'Featured this week', 'sd': 'New on the site', 'omr_title': 'OMR sheet'}
D['topics'] = [
    {'name': 'Salary & tax', 'icon': 'ic-gw.svg', 'items': [I('salary-in-hand-calculator'), I('income-tax-calculator'), I('hra-exemption-calculator'), I('section-80c-calculator')]},
    {'name': 'Home loan', 'icon': 'ic-estate.svg', 'items': [I('emi-calculator'), I('home-loan-eligibility-calculator'), I('home-loan-prepayment-calculator'), I('rent-vs-buy-calculator')]},
    {'name': 'SIP & mutual funds', 'icon': 'ic-stock.svg', 'items': [I('sip-calculator'), I('step-up-sip-calculator'), I('lumpsum-calculator'), I('swp-calculator')]},
    {'name': 'Small savings', 'icon': 'ic-save.svg', 'items': [I('ppf-calculator'), I('fd-calculator'), I('sukanya-samriddhi-calculator'), I('post-office-mis-calculator')]},
    {'name': 'Exams', 'icon': 'ic-exam.svg', 'items': ['/in/exams/neet-ug/', I('neet-score-calculator'), I('jee-main-score-calculator'), I('nta-percentile-calculator')]},
]
D['flows'] = [
    {'title': 'Your in-hand salary', 'items': [I('salary-in-hand-calculator'), I('income-tax-calculator'), I('hra-exemption-calculator'), I('section-80c-calculator')]},
    {'title': 'Buying a home', 'items': [I('home-loan-eligibility-calculator'), I('emi-calculator'), I('home-loan-prepayment-calculator'), I('tds-on-property-calculator')]},
    {'title': 'Investing', 'items': [I('sip-calculator'), I('step-up-sip-calculator'), I('lumpsum-calculator'), I('swp-calculator')]},
    {'title': 'Planning retirement', 'items': [I('epf-calculator'), I('nps-calculator'), I('retirement-corpus-calculator'), I('scss-calculator')]},
    {'title': 'Buying a car', 'items': [I('car-on-road-price-calculator'), I('car-loan-calculator'), I('fuel-cost-calculator')]},
    {'title': 'Leaving a job', 'items': [I('gratuity-calculator'), I('leave-encashment-calculator'), I('epf-calculator')]},
    {'title': 'NEET & JEE results', 'items': [I('neet-score-calculator'), I('jee-main-score-calculator'), I('nta-percentile-calculator'), I('board-percentage-jee-rank-calculator')]},
    {'title': 'Tax for your business', 'items': [I('presumptive-tax-calculator'), I('advance-tax-calculator'), I('gst-calculator')]},
    {'title': 'Saving for your daughter', 'items': [I('sukanya-samriddhi-calculator'), I('ppf-calculator'), I('fd-calculator')]},
]

# ------------------------------------------------------------------ 화면 글자 (미국 틀 → 인도 영어)
S = copy.deepcopy(U['s'])
S.update({
    'search_main_ph': 'Try: income tax, SIP, EMI',
    'main_h1_html': 'India <em>Calculators</em> FY 2026-27',
    'main_lead': 'Income tax, in-hand salary, SIP, EMI and PPF — free, no sign-up, works on your phone.',
    'cnt_exams': 'answer keys',
    'mo_f2': 'Every line of the maths shown',
    'mo_f1a': 'Monthly salary (₹)', 'mo_f1a_v': 75000, 'mo_f1b': 'Financial year from April',
    'about': 'Calculators built on official Indian rules and rates — the Income-tax Act and Finance Act, EPFO, the Ministry of Finance small savings notifications and the agency behind each scheme. The maths runs on your device, and there’s no sign-up.',
    'sec_cat_sd': 'Every category for India',
    'insta_tip': 'Link copied — paste it into Instagram (Stories or bio).',
    'uses_default': ['Quick maths on your phone', 'Save it and compare later'],
    'tab_ex': 'Tables & guides',
    'en_more': 'More calculators on this topic in our full library →',
    'meta_where_v': 'web · Android · iPhone · PC',
    'faq': [
        ['Are the calculators free?', 'Yes. Every calculator is free and there’s no sign-up.'],
        ['Are my numbers sent anywhere?', 'No. The maths runs in your own browser.'],
        ['Where do the rules and rates come from?', 'From the official sources listed on each page — for example the Income Tax Department, EPFO, India Post and the Ministry of Finance notifications for small savings rates.'],
        ['Can I use the result as an official figure?', 'No. Results are estimates for planning, not tax, legal or investment advice. Always check with the department in charge, your employer or a chartered accountant.'],
        ['How do I save a calculator?', 'Tap ☆ Save. It shows up under “My saved calculators” on this device.'],
        ['I found a mistake. How do I report it?', 'Use the “Report an error” page linked at the bottom of every page. We fix mistakes as fast as we can.'],
    ],
    'share_text': 'Check out this calculator:',
})
S['share_names'] = {'whatsapp': 'WhatsApp', 'facebook': 'Facebook', 'telegram': 'Telegram', 'x': 'X', 'instagram': 'Instagram', 'fav': '☆ Save', 'copy': 'Copy link',
                    'sms': 'SMS', 'email': 'Email'}
S['news_tabs'] = {'news': 'News', 'dates': 'Exam dates', 'notices': 'Updates'}
D['s'] = S

# ------------------------------------------------------------------ 시험 글자
E = copy.deepcopy(U['exam'])
for k in ('part_from_label', 'part_first'):
    E.pop(k, None)
E.update({
    'home_h1_html': 'NEET (UG) & CLAT <b>official answer keys</b>',
    'home_lead': 'Official final answer keys for NEET (UG) — the National Eligibility cum Entrance Test — and CLAT (Common Law Admission Test): mark the answers you gave on an online OMR sheet and see how many you got right, subject by subject.',
    'search_ph': 'Search exams: NEET, CLAT, JEE…',
    'rows': [['By year', 'years'], ['Entrance exams', 'group:vestibular'], ['Board exams', 'group:outro'],
             ['Government jobs & teaching', 'group:servidor,policia,militar,professor'], ['By subject', 'subjects'], ['Score tools', 'links']],
    'subjects': [['Physics', 'Physics'], ['Chemistry', 'Chemistry'], ['Biology', 'Biology|Botany|Zoology']],
    'links': [['NEET score', '/in/neet-score-calculator.html'], ['JEE Main marks', '/in/jee-main-score-calculator.html'],
              ['NTA percentile', '/in/nta-percentile-calculator.html'], ['CUET score', '/in/cuet-score-calculator.html'],
              ['CBSE CGPA to %', '/in/cbse-cgpa-to-percentage-calculator.html']],
    'result_link': '/in/category/exams-and-results.html',
    'groups': {'vestibular': 'Entrance exams', 'outro': 'Board exams', 'licenca': 'Government jobs', 'servidor': 'Government jobs',
               'policia': 'Government jobs', 'militar': 'Government jobs', 'professor': 'Government jobs'},
    'tabs': ['Entrance exams', 'Board exams', 'Government jobs', 'All exams'],
    # 화면용 짧은 이름 (원본 시험 파일의 힌디어·긴 공식 이름 대신)
    'names': {'neet-ug': 'NEET (UG)', 'clat': 'CLAT (UG)', 'cbse-class-10': 'CBSE Class 10 board exam', 'cbse-class-12': 'CBSE Class 12 board exam',
              'ctet': 'CTET', 'cuet-ug': 'CUET (UG)', 'gate': 'GATE', 'jee-main': 'JEE Main', 'up-police-constable': 'UP Police Constable',
              'uppsc-pcs-prelims': 'UPPSC PCS (Prelims)', 'upsc-cse-mains': 'UPSC CSE (Civil Services) Mains', 'upsc-cse-prelims': 'UPSC CSE (Civil Services) Prelims'},
    # 줄임말·정식 이름 (2026-12-23): 정식 이름은 목록 h1·설명에만 ' — {full}' 형식으로 (회차 첫 줄은 연도가 뒤에 붙어 어색해 뺌)
    'abbr': {},
    'full_fmt': ' — {full}',
    'full_round': False,
    'full': {'neet-ug': 'National Eligibility cum Entrance Test', 'clat': 'Common Law Admission Test', 'cuet-ug': 'Common University Entrance Test',
             'jee-main': 'Joint Entrance Examination', 'gate': 'Graduate Aptitude Test in Engineering', 'ctet': 'Central Teacher Eligibility Test'},
    'orgs': {'neet-ug': 'NTA', 'clat': 'Consortium of NLUs'},
    # 공개 회차(2024·2025)에 맞춘 설명 (원본 설명은 공개하지 않은 2026 회차 이야기)
    'notes': {'neet-ug': '+4 for a correct answer, −1 for a wrong one and 0 if left blank (NTA Information Bulletin 2026). A dropped question gives +4 to everyone; where more than one option is correct, any of them counts. 2025–2026: 180 questions for 720 marks. 2023–2024: 200 questions with a Section B in each subject — attempt any 10 of 15, so 180 are counted: if you answer more than 10 in Section B, only the first 10 you answered are evaluated. The OMR sheet here shows your marks the same way (+4 / −1, out of 720).',
              'clat': '120 multiple-choice questions with options A–D. Withdrawn questions are left out of scoring: CLAT 2025 (UG) was evaluated out of 113 and CLAT 2024 (UG) out of 118, as stated in the Consortium’s final answer keys.'},
    # 회차 이름 'NEET (UG) 2025 · Test Booklet Code 45' 의 앞부분은 시험 이름·연도라 '부' 이름에서 뺌 (재시험만 'Re-exam' 남김)
    'part_sub': [['^NEET \\(UG\\)\\s*\\d{4}\\s*', ''], ['^CLAT\\s*\\d{4}\\s*\\(UG\\)\\s*', '']],
    'cad_rx': '^Test Booklet Code\\s+|^Set\\s+|\\s*\\(.*\\)\\s*$',
    'cad_lower': False,
    'ban_new': 'New: {exam} {year} final answer key',
    'ban_sub': 'Official key for {n} booklet versions',
    'solve_h': 'Answer keys to check',
    'solve_sd': 'Pick by type, exam or subject',
    'about': 'We collect the final answer keys published by the bodies that run each exam. Mark the answers you gave on an online OMR sheet with the real time limit — no sign-up — and see how many you got right in each subject. Exams marked “in preparation” appear once we’ve checked their keys against the official source.',
    'resolve': 'Check answers',
    'files_col': 'Answer keys',
    'list_h1': '{exam} <b>answer keys</b> {y0}–{y1}',
    'list_title': '{exam} answer key {y0}–{y1}: check your answers online',
    'list_desc': 'Official {exam} final answer keys ({org}). Mark your answers on an online OMR sheet and see how many you got right.',
    'chips_opt': '{n} options',
    'chips_days': 'regular & re-exam',
    'round_h1': '{exam} {year} <b>answer key & OMR check</b>',
    'round_lead': '{exam} {year} final answer key ({org}). ▶ opens an OMR sheet loaded with the key for your booklet and scores it the moment you finish.',
    'pick_part': 'Find your test booklet code or set below. Next to each subject, ▶ opens the OMR sheet; once you’ve filled it in, it’s scored right away.',
    'file_gab': 'Official answer key',
    'whole': '▶ Full paper · {n} questions{t}',
    'annulled': 'dropped',
    'open_item': 'withdrawn',
    'map_video_q': '{exam} {year} question {q} solution',
    'how_resolver_h': 'How “Check answers” works',
    'how_resolver': 'Tap ▶ next to a subject. A new window opens with the OMR sheet and a clock set to the real time limit. Mark the answers you gave in your test booklet; when you finish or time runs out, it’s scored against the official key.',
    'faq': [['Where does the answer key come from?', 'From the official final answer key ({org}). Dropped questions count as correct for everyone; withdrawn questions are left out of scoring.'],
            ['Can I check just one subject?', 'Yes. Each subject has its own ▶ button, with the clock cut to match the number of questions.'],
            ['Is the question paper on this site?', 'No. We link to the official answer key files ({org}). Keep your own test booklet next to you and mark the answers you gave.']],
    'other_years': '{exam} — other years',
    'src': 'Source: {org} — official final answer keys. The files open from the official website.',
    'r_title': '{exam} {year} · {part}',
    'r_card': 'OMR sheet',
    'r_card_hint': 'Mark the answers you gave in your test booklet. Tap again to clear. When time runs out, it’s scored automatically.',
    'r_by_area': 'By subject',
    'r_video_q': '{exam} {year} question {q} solution',
    'r_sisu': 'More score tools',
    'r_whole': 'Full paper',
    'r_score': 'Marks',
    'r_attempt_note': 'Section B: only the first {n} questions you answered in each subject are counted.',
    'r_annulled_note': 'Dropped questions count as correct for everyone.',
    'r_iframe_note': 'The answer key opens from the official website. If it doesn’t show up here, use “Open in a new tab” or “Side by side”. The pen tools draw on a scratch layer on top.',
    'r_newtab': 'Open in a new tab',
    'r_nopdf': 'The question paper isn’t posted here. Keep your own test booklet next to you and mark the answers you gave on the OMR sheet.',
    'side_solve': '⭐ Check one now',
    't_and': ', ',
    't_title_0': '{ex} {y} answer key{secs}: check your answers online',
    't_title_1': '{ex} {y} answer key ({a}): check your answers online',
    't_title_n': '{ex} {y} answer key ({a}, {b}): check your answers online',
    't_desc': '{ex} {y} — {what}. Official final answer key ({org}){cads}: mark your answers on an online OMR sheet and see how many you got right in each subject.',
    't_desc_cads': ' for {c}',
    't_cad_h': ' — answer key & OMR check',
    't_card_only': 'OMR sheet',
    't_card_only_note': 'The question paper isn’t posted here — keep your own test booklet next to you and mark the answers you gave.',
    't_nopt': '{n} options ({a}–{b})',
    't_faq_score_q': 'How is the {ex} marked?',
    't_years_a': 'Years with a final answer key we’ve checked against the official source have a ▶ button. The others show “{prep}” until we’ve checked the official key.',
    't_ncad': '{n} booklet versions',
    't_home_title': 'NEET (UG) & CLAT answer keys: check online | {site}',
    't_cad_faq_q': 'How do I check my {ex} {y} answers for {cad}?',
    't_cad_faq_a': 'Open the “{cad}” section on this page and tap ▶ next to a subject. The OMR sheet is already loaded with the official key for {cad}{ann}.',
    't_cad_faq_ann': ' — dropped questions ({q}) count as correct for everyone',
    'upcoming': [],
})
E.pop('t_no_cad_faq', None)
D['exam'] = E

out = os.path.join(HERE, 'in.json')
json.dump(D, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, len(json.dumps(D)))
