"""캐나다(/ca/) 나라 데이터 만들기 (2026-12-24) — 영국 파일(uk.json)을 틀로 읽어 캐나다 영어(en-CA)로 바꿔 ca.json 을 씀.
고칠 때 이 파일을 고쳐 다시 돌리면 됨:  python3 build/redesign/data/_make_ca.py
캐나다 영어: colour·centre·favourite·labour·cheque·licence(명사)·travelled 처럼 영국식 철자, 그러나 -ize(organize) · math · program · phone · gas · vacation · apartment.
/ca/ 249쪽은 모두 영어(en-CA, 상위 6과목 평균 1쪽만 en) — 프랑스어(fr-CA) 쪽 없음 → 빼는 쪽 0.
금액별 표(salary/·hourly/·mortgage/ 금액 쪽, ei/ei-on-*) 는 '예시'로.
시험: 앨버타 졸업 시험 Math 30-1(2017·2019)·Math 30-2(2019 1월·4월·2021) 공개 문항 — 공식 정답표 대조(ready.json 'link').
마지막에 한글·영국 낱말·미국식 철자·다른 나라 주소가 남으면 멈춤."""
import copy, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
B = json.load(open(os.path.join(HERE, 'uk.json'), encoding='utf-8'))
D = {}

D.update({
    'cc': 'ca', 'lang': 'en-CA', 'country': 'Canada', 'flag': '🇨🇦', 'site_name': 'Hong Life Calculators',
    'year': 2026, 'next_year': 2027, 'num_locale': 'en-CA',
    '_note': '캐나다 영어(/ca/). 만드는 스크립트: data/_make_ca.py',
    'cat_dir': 'category', 'exam_dir': 'exams', 'notices_slug': 'updates.html', 'faq_slug': 'faq.html',
    'thousands_sep': ',',
    # 짧은 날짜: 기존 캐나다 쪽처럼 "Dec 24" (rdlib.fmt_d 의 {mon})
    'date_fmt': '{mon} {d}', 'months': ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'],
    'bar': ['gw', 'tax', 'benefits', 'save', 'estate', 'money', 'car', 'tools', 'exam'],
    'g12': ['stock', 'health', 'baby', 'math', 'sci', 'tech', 'conv', 'games', 'ai'],
    'en_hubs': {'stock': '/en/money/', 'health': '/en/health/', 'baby': '/en/health/', 'math': '/en/math/', 'sci': '/en/science/',
                'tech': '/en/tech/', 'conv': '/en/convert/', 'games': '/en/sports/', 'ai': '/en/ai/', 'biz': '/en/biz/', 'tools': '/en/home/'},
    # 지시: 왓츠앱 → 페이스북 → X → 링크 복사
    'share': ['whatsapp', 'facebook', 'x', 'copy'],
    'visitors_api': None,
    'news': [],
    'cards': {},
    'medical_cats': ['health', 'baby'],
    'medical_note': 'For information only — not medical advice. Please talk to your family doctor, nurse practitioner, midwife or pharmacist, or call your provincial health line (811 in most provinces).',
    'legal_cats': ['gw', 'tax', 'benefits', 'estate', 'save', 'stock', 'money', 'car', 'biz'],
    'legal_note': 'Estimates for planning only — not tax, legal or financial advice. Rules and rates change, so check Canada.ca, the CRA or your provincial government, or talk to an accountant or a licensed financial advisor.',
})

# ------------------------------------------------------------------ 분야 넣기
U = lambda f: '/ca/%s.html' % f  # noqa
D['rules'] = [
    ['/ca/salary/', 'gw'], ['/ca/hourly/', 'gw'], ['/ca/ontario-severance-pay/', 'gw'],
    ['/ca/sales-tax/', 'tax'],
    ['/ca/ei/', 'benefits'], ['/ca/canada-child-benefit/', 'benefits'], ['/ca/benefits/', 'benefits'],
    ['/ca/cpp-oas/', 'save'], ['/ca/rrsp-tax-refund/', 'save'], ['/ca/tfsa/', 'save'],
    ['/ca/mortgage/', 'estate'], ['/ca/land-transfer-tax/', 'estate'],
    ['/ca/cra-mileage-rate/', 'car'],
    ['/ca/exams/', 'exam'],
]
D['example_prefixes'] = ['/ca/salary/', '/ca/hourly/', '/ca/mortgage/', '/ca/ei/ei-on-']
OV = {
    'gw': ['ontario-take-home-pay-calculator', 'salary-after-tax-calculator', 'hourly-to-salary-calculator', 'overtime-pay-calculator',
           'vacation-pay-calculator', 'ontario-severance-pay-calculator', 'cpp-ei-contribution-calculator'],
    'tax': ['2027-tax-brackets', 'marginal-tax-rate-calculator', 'tax-refund-calculator', 'capital-gains-tax-calculator', 'dividend-tax-calculator',
            'donation-tax-credit-calculator', 'medical-expense-tax-credit-calculator', 'child-care-expense-deduction-calculator',
            'home-accessibility-tax-credit-calculator', 'multigenerational-home-renovation-tax-credit-calculator', 'sales-tax-calculator',
            'self-employed-tax-calculator'],
    'benefits': ['canada-child-benefit-calculator', 'canada-groceries-essentials-benefit-calculator'],
    'save': ['rrsp-tax-refund-calculator', 'rrsp-vs-tfsa-calculator', 'tfsa-contribution-room-calculator', 'fhsa-calculator', 'resp-calculator',
             'gic-calculator', 'savings-goal-calculator', 'emergency-fund-calculator', 'net-worth-calculator', 'retirement-savings-calculator',
             'rrif-minimum-withdrawal-calculator', 'cpp-oas-calculator', 'oas-clawback-calculator'],
    'estate': ['mortgage-calculator', 'mortgage-affordability-calculator', 'cmhc-insurance-calculator', 'land-transfer-tax-calculator',
               'bc-property-transfer-tax-calculator', 'home-buyers-plan-calculator', 'rent-vs-buy-calculator'],
    'stock': ['compound-interest-calculator'],
    'money': ['debt-payoff-calculator', '50-30-20-budget-calculator', 'inflation-calculator'],
    'car': ['car-loan-calculator', 'cra-mileage-rate-calculator', 'luxury-tax-calculator', 'bc-mountain-pass-trip-cameras'],
    'tools': ['currency-converter', 'public-holidays-2027', 'electricity-cost-calculator', 'aurora-forecast', 'earthquake-map'],
    'exam': ['alberta-diploma-exam-calculator', 'ontario-top-6-average-calculator', 'omsas-gpa-calculator', 'r-score-calculator'],
}
D['overrides'] = {U(f): cid for cid, fs in OV.items() for f in fs}
D['overrides'].update({'/ca/benefits/': 'benefits', '/ca/salary/': 'gw', '/ca/hourly/': 'gw', '/ca/mortgage/': 'estate', '/ca/ei/': 'benefits'})
D['exclude'] = []  # 프랑스어(fr-CA) 쪽 없음 — 249쪽 모두 영어(캐나다 내용)
# 옛 쪽의 영국 낱말 'maths' → 캐나다 'math' (설명·관련 목록 글, 빌드 때 바꿈 — REPORT_ABBR_WORDS.md 의 src_sub)
D['src_sub'] = {U(f): [['Step-by-step maths', 'Step-by-step math']] for f in (
    'canada-child-benefit/ccb-income-cutoff', 'canada-child-benefit/ccb-one-child-under-6-on-60000', 'canada-child-benefit/ccb-shared-custody',
    'canada-child-benefit/ccb-two-children-on-100000', 'land-transfer-tax/first-time-buyer-land-transfer-tax-refund',
    'land-transfer-tax/land-transfer-tax-on-600000-ontario', 'land-transfer-tax/land-transfer-tax-on-800000-toronto',
    'land-transfer-tax/toronto-luxury-land-transfer-tax-2026')}
D['src_sub'][U('canada-child-benefit/ccb-two-children-on-100000')].append(['Here is the exact maths.', 'Here is the exact math.'])
D['src_sub'][U('mortgage/how-canadian-mortgage-payments-are-calculated')] = [['GUIDE · THE MATHS', 'GUIDE · THE MATH']]

# 카드·목록에 보일 짧은 이름 ('Calculator' 낱말 없이, 사람들이 실제로 치는 짧은 말)
LN = {
    'ontario-take-home-pay-calculator': 'Ontario take-home pay 2026', 'salary-after-tax-calculator': 'Salary after tax by province',
    'hourly-to-salary-calculator': 'Hourly to salary after tax', 'overtime-pay-calculator': 'Overtime pay by province',
    'vacation-pay-calculator': 'Vacation pay: what am I owed?', 'ontario-severance-pay-calculator': 'Ontario severance & termination pay',
    'cpp-ei-contribution-calculator': 'CPP & EI deductions',
    '2027-tax-brackets': '2027 federal tax brackets', 'marginal-tax-rate-calculator': 'Marginal tax rate by province',
    'tax-refund-calculator': 'Tax refund or balance owing?', 'capital-gains-tax-calculator': 'Capital gains tax',
    'dividend-tax-calculator': 'Dividend tax (eligible vs non-eligible)', 'donation-tax-credit-calculator': 'Donation tax credit',
    'medical-expense-tax-credit-calculator': 'Medical expense tax credit', 'child-care-expense-deduction-calculator': 'Child care expense deduction',
    'home-accessibility-tax-credit-calculator': 'Home Accessibility Tax Credit (HATC)',
    'multigenerational-home-renovation-tax-credit-calculator': 'Multigenerational home renovation credit',
    'sales-tax-calculator': 'GST/HST: add or remove', 'self-employed-tax-calculator': 'Self-employed tax & CPP',
    'canada-child-benefit-calculator': 'Canada Child Benefit (CCB)', 'canada-groceries-essentials-benefit-calculator': 'Groceries and Essentials Benefit',
    'rrsp-tax-refund-calculator': 'RRSP tax refund', 'rrsp-vs-tfsa-calculator': 'RRSP or TFSA?', 'tfsa-contribution-room-calculator': 'TFSA contribution room',
    'fhsa-calculator': 'FHSA refund & growth', 'resp-calculator': 'RESP & CESG grant', 'gic-calculator': 'GIC interest',
    'savings-goal-calculator': 'Savings goal', 'emergency-fund-calculator': 'Emergency fund', 'net-worth-calculator': 'Net worth by age',
    'retirement-savings-calculator': 'Retirement savings', 'rrif-minimum-withdrawal-calculator': 'RRIF minimum withdrawal',
    'cpp-oas-calculator': 'CPP & OAS at 60, 65 or 70', 'oas-clawback-calculator': 'OAS clawback',
    'mortgage-calculator': 'Mortgage payment', 'mortgage-affordability-calculator': 'How much mortgage can I get?',
    'cmhc-insurance-calculator': 'CMHC insurance premium', 'land-transfer-tax-calculator': 'Ontario land transfer tax',
    'bc-property-transfer-tax-calculator': 'B.C. property transfer tax', 'home-buyers-plan-calculator': 'Home Buyers’ Plan (HBP)',
    'rent-vs-buy-calculator': 'Rent or buy?', 'compound-interest-calculator': 'Compound interest',
    'debt-payoff-calculator': 'Credit card payoff', '50-30-20-budget-calculator': '50/30/20 budget', 'inflation-calculator': 'Inflation',
    'car-loan-calculator': 'Car loan payment with tax', 'cra-mileage-rate-calculator': 'CRA mileage rate (per km)',
    'luxury-tax-calculator': 'Luxury tax on cars', 'bc-mountain-pass-trip-cameras': 'B.C. mountain passes & highway cameras',
    'currency-converter': 'Canadian dollar exchange rates', 'public-holidays-2027': 'Stat holidays 2027', 'electricity-cost-calculator': 'Electricity cost',
    'aurora-forecast': 'Northern Lights tonight', 'earthquake-map': 'Earthquakes near me',
    'alberta-diploma-exam-calculator': 'Alberta diploma exam: final mark', 'ontario-top-6-average-calculator': 'Ontario top 6 average',
    'omsas-gpa-calculator': 'OMSAS GPA', 'r-score-calculator': 'R score (cote R)',
}
D['label_names'] = {U(k): v for k, v in LN.items()}
D['label_names'].update({'/ca/benefits/': 'Government benefits: what can I get?', '/ca/salary/': 'Salary after tax by amount', '/ca/hourly/': 'Hourly pay after tax',
                         '/ca/mortgage/': 'Mortgage payments by amount', '/ca/ei/': 'EI: how much will I get?'})

# 공식 기관 바로가기 — 첫 화면 주소만 (지시: canada.ca, CRA(canada.ca 안), statcan.gc.ca, bankofcanada.ca, 주 정부)
CAN = ['Canada.ca', 'https://www.canada.ca/en.html']
CRA = ['Canada Revenue Agency (CRA)', 'https://www.canada.ca/en/revenue-agency.html']
ESDC = ['Employment and Social Development Canada', 'https://www.canada.ca/en/employment-social-development.html']
STC = ['Statistics Canada', 'https://www.statcan.gc.ca/en/start']
BOC = ['Bank of Canada', 'https://www.bankofcanada.ca/']
FCAC = ['Financial Consumer Agency of Canada', 'https://www.canada.ca/en/financial-consumer-agency.html']
HC = ['Health Canada', 'https://www.canada.ca/en/health-canada.html']
ON = ['Ontario', 'https://www.ontario.ca/']
AB = ['Alberta', 'https://www.alberta.ca/']
BC = ['British Columbia', 'https://www2.gov.bc.ca/']
TC = ['Transport Canada', 'https://tc.canada.ca/en']

D['folds_default'] = [['Taxes', [CRA]], ['Government services', [CAN]], ['Statistics', [STC]]]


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
        'Take-home pay after tax, CPP and EI, hourly to salary, overtime, vacation pay and Ontario severance — 2026 rules.',
        'Pay calculators for Canada: work out your take-home pay after federal and provincial income tax, CPP and EI for 2026, turn an hourly wage into a yearly salary, and check overtime and vacation pay under your province’s employment standards, plus termination and severance pay in Ontario.',
        'take-home pay, overtime',
        [['Take-home pay', 'take-home|salary-after|salary/|hourly'], ['CPP & EI deductions', 'cpp-ei'], ['Overtime & vacation pay', 'overtime|vacation'],
         ['Severance & termination', 'severance|termination']],
        [['By salary', '/salary/\\d'], ['By province', '/salary/province/'], ['By hourly wage', '/hourly/\\d']],
        [['Taxes on your pay', [CRA]], ['Employment standards', [ON, AB, BC]], ['Wages data', [STC]]]),
    cat('tax', 'tax-and-cra', 'Tax & CRA', 'local',
        'Tax brackets, marginal tax rate, tax refund, capital gains, dividends, credits and GST/HST by province.',
        'Tax calculators built on CRA rules for the 2026 tax year: the federal and provincial brackets (and the 2027 federal brackets), your combined marginal rate, whether you can expect a refund or a balance owing, tax on capital gains and on eligible and non-eligible dividends, the donation, medical expense, home accessibility and multigenerational renovation credits, the child care expense deduction, self-employed tax and CPP, and GST, HST and PST by province.',
        'tax refund, GST/HST',
        [['Income tax', 'tax-brackets|marginal|tax-refund'], ['Investments', 'capital-gains|dividend'],
         ['Credits & deductions', 'donation|medical|child-care|accessibility|multigenerational'], ['GST/HST', 'sales-tax'], ['Self-employed', 'self-employed']], [],
        [['Income tax', [CRA]], ['GST/HST', [CRA]], ['Statistics', [STC]]]),
    cat('benefits', 'benefits-and-ei', 'Benefits & EI', 'local',
        'Employment Insurance (EI), the Canada Child Benefit, the Groceries and Essentials Benefit and other government benefits.',
        'Benefit calculators and guides for Canada: how much Employment Insurance you could get each week and for how many weeks, maternity, parental and sickness benefits, the Canada Child Benefit for your family, the Groceries and Essentials Benefit, and a guide to the main federal benefits with links to Canada.ca. Service Canada and the CRA decide what you actually get.',
        'EI, CCB',
        [['Employment Insurance', 'ca/ei/'], ['Families', 'child-benefit'], ['Other benefits', 'groceries|benefits/']],
        [['EI by salary', 'ei-on-\\d']],
        [['EI & benefits', [ESDC]], ['Child benefits', [CRA]], ['Government services', [CAN]]]),
    cat('save', 'rrsp-tfsa-and-retirement', 'RRSP, TFSA & retirement', 'local',
        'RRSP refund, TFSA room, FHSA, RESP grants, GICs, CPP and OAS, RRIF withdrawals and savings goals.',
        'Savings and retirement calculators for Canada: the tax refund from an RRSP contribution, your TFSA contribution room, whether an RRSP or a TFSA leaves you more, the FHSA for your first home, RESP growth with the Canada Education Savings Grant, GIC interest, CPP and OAS at 60, 65 or 70 and the OAS clawback, RRIF minimum withdrawals, a savings goal, an emergency fund and your net worth by age.',
        'RRSP, TFSA',
        [['RRSP', 'rrsp'], ['TFSA', 'tfsa'], ['FHSA & RESP', 'fhsa|resp'], ['CPP & OAS', 'cpp|oas'], ['RRIF & retirement', 'rrif|retire'],
         ['Goals & net worth', 'goal|emergency|net-worth|gic']], [],
        [['RRSP, TFSA & FHSA', [CRA]], ['CPP & OAS', [ESDC]], ['Interest rates', [BOC]]]),
    cat('estate', 'home-and-mortgage', 'Home & mortgage', 'local',
        'Mortgage payments, how much you can borrow, CMHC insurance, land transfer tax, the Home Buyers’ Plan and rent vs buy.',
        'Home-buying calculators for Canada: your mortgage payment with semi-annual compounding, how much mortgage you can get under the stress test, the CMHC insurance premium on a small down payment, Ontario and Toronto land transfer tax, B.C. property transfer tax, first-time buyer rebates, the RRSP Home Buyers’ Plan, and whether renting or buying works out better.',
        'mortgage, land transfer tax',
        [['Mortgages', 'mortgage|cmhc'], ['Land transfer tax', 'transfer-tax'], ['First-time buyers', 'home-buyers|first-time'], ['Renting', 'rent']],
        [['By home price', '/mortgage/\\d']],
        [['Buying a home', [FCAC]], ['Interest rates', [BOC]], ['Land transfer tax', [ON, BC]]]),
    cat('money', 'debt-and-budget', 'Debt & budget', 'local',
        'Paying off a credit card, a 50/30/20 budget and what inflation does to prices.',
        'Budget and debt calculators: how long a credit card or a loan takes to pay off and how much interest you pay, a simple 50/30/20 split of your take-home pay, and what inflation does to prices and savings over time.',
        'credit card, budget',
        [['Debt', 'debt'], ['Budget', 'budget'], ['Inflation', 'inflation']], [],
        [['Money & debt', [FCAC]], ['Inflation', [BOC]], ['Consumer prices', [STC]]]),
    cat('car', 'cars-and-driving', 'Cars & driving', 'local',
        'Car loan payments with GST/HST, the CRA mileage rate, the luxury tax on cars and B.C. mountain pass conditions.',
        'Car calculators for Canada: the monthly payment on a car loan with the sales tax of your province, the CRA per-kilometre allowance and the taxable benefit of a company car, the federal luxury tax on cars over $100,000, and highway cameras and conditions for B.C. mountain passes.',
        'car loan, mileage',
        [['Car loans', 'car-loan'], ['Mileage & company cars', 'mileage'], ['Luxury tax', 'luxury'], ['Driving conditions', 'mountain-pass']], [],
        [['Mileage & car benefits', [CRA]], ['Vehicles & roads', [TC]], ['Statistics', [STC]]]),
    cat('biz', 'self-employed-and-business', 'Self-employed & business', 'local',
        'Business math in our full library. Self-employed tax and CPP is under Tax & CRA.',
        'Calculators for small businesses are in our full library. For income tax and both halves of CPP on self-employed income, see Tax & CRA.',
        'business', [], [],
        [['Business taxes', [CRA]], ['Government services', [CAN]], ['Statistics', [STC]]]),
    cat('tools', 'everyday-tools', 'Everyday tools', 'local',
        'Canadian dollar exchange rates, stat holidays 2027, electricity costs, the Northern Lights and earthquakes near you.',
        'Handy tools for everyday life in Canada: convert Canadian dollars to US dollars, euros and more, plan your long weekends with the 2027 statutory holidays, see what an appliance costs to run, check the chance of seeing the Northern Lights tonight and see recent earthquakes on a live map.',
        'exchange rate, holidays',
        [['Currency', 'currency'], ['Dates & holidays', 'holiday'], ['Energy', 'electricity'], ['Sky & earth', 'aurora|earthquake']], [],
        [['Government services', [CAN]], ['Exchange rates', [BOC]], ['Statistics', [STC]]]),
    cat('exam', 'diploma-exams-and-admissions', 'Diploma exams & admissions', 'local',
        'Alberta diploma exam released items with the official answer keys, and admission averages: Ontario top 6, OMSAS GPA and the Quebec R score.',
        'Alberta diploma exam (Math 30-1, Math 30-2) released items with the official answer keys from Alberta Education, plus admission tools: your final mark with the diploma exam, the Ontario top 6 average, the OMSAS GPA for Ontario medical schools and the Quebec CEGEP R score (cote R). Each set of items is checked against the official key before it opens here, and only questions with one exact answer are marked automatically.',
        'Math 30-1, OSSLT, top 6', [], [],
        [['Diploma exams', [AB]], ['Ontario schools', [ON]], ['Education statistics', [STC]]], exam=True),
    cat('stock', 'investing', 'Investing', 'common',
        'Compound interest on a lump sum with monthly contributions.',
        'Investing calculators: see how a starting amount and regular contributions grow with compound interest. Past returns don’t guarantee future returns, and investments can go down as well as up.',
        'compound interest', [], [],
        [['Interest rates', [BOC]], ['Tax on investments', [CRA]], ['Investing basics', [FCAC]]]),
    cat('health', 'health-and-fitness', 'Health & fitness', 'common', 'BMI, calories, fitness and medicine dose guides.',
        'Health, fitness and wellness calculators. Results are for information only and don’t replace advice from your family doctor or pharmacist.', 'BMI, calories',
        folds=[['Health', [HC]], ['Government', [CAN]], ['Statistics', [STC]]]),
    cat('baby', 'pregnancy-and-kids', 'Pregnancy & kids', 'common', 'Due dates, ovulation and growing up.',
        'Calculators for pregnancy and raising children. For family benefits such as the Canada Child Benefit, see Benefits & EI.', 'due date, ovulation',
        folds=[['Pregnancy & children', [HC]], ['Family benefits', [CRA]], ['Statistics', [STC]]]),
    cat('math', 'math-and-statistics', 'Math & statistics', 'common', 'Percentages, fractions, geometry, statistics and more.',
        'Math and statistics calculators that show each step.', 'percentage, fractions'),
    cat('sci', 'science-and-engineering', 'Science & engineering', 'common', 'Physics, chemistry and engineering formulas.',
        'Physics and chemistry calculators with the formulas shown.', 'Ohm’s law, density'),
    cat('tech', 'it-and-development', 'IT & development', 'common', 'Data sizes, passwords and tools for developers.',
        'Tools for tech work: data sizes, passwords, encoders and more.', 'bytes, password'),
    cat('conv', 'unit-converters', 'Unit converters', 'common', 'Convert length, weight, temperature and more.',
        'Everyday unit converters for metric and imperial measures — kilometres and miles, kilograms and pounds, Celsius and Fahrenheit.', 'km to miles, lb to kg'),
    cat('games', 'games-and-sports', 'Games & sports', 'common', 'Sports stats, game odds and quick browser games.',
        'Sports and game calculators that run right in your browser.', 'odds, scores'),
    cat('ai', 'ai-and-business', 'AI & business', 'common', 'AI tool costs and numbers for businesses.',
        'Calculators for the cost of AI tools and other business math.', 'AI cost'),
]
for c in D['categories']:
    c['icon'] = ic.get(c['id'], c['icon'])

# ------------------------------------------------------------------ 첫 화면 묶음 (캐나다 세금 연도 = 1월~12월, 신고 기한 4월 30일 — 기존 쪽에 적힌 날짜만)
D['seasons'] = [
    {'months': [12, 1, 2], 'title': 'RRSP season & new tax year', 'sd': 'What people are checking right now',
     'items': [U('rrsp-tax-refund-calculator'), U('tfsa-contribution-room-calculator'), U('ontario-take-home-pay-calculator'), U('2027-tax-brackets')]},
    {'months': [3, 4, 5], 'title': 'Tax filing season', 'sd': 'What people are checking right now',
     'items': [U('tax-refund-calculator'), U('marginal-tax-rate-calculator'), U('medical-expense-tax-credit-calculator'), U('canada-child-benefit-calculator')]},
    {'months': [6, 7, 8], 'title': 'Summer: vacations & road trips', 'sd': 'What people are checking right now',
     'items': [U('vacation-pay-calculator'), U('currency-converter'), U('public-holidays-2027'), U('car-loan-calculator')]},
    {'months': [9, 10, 11], 'title': 'Fall money check', 'sd': 'What people are checking right now',
     'items': [U('mortgage-calculator'), U('fhsa-calculator'), U('debt-payoff-calculator'), U('savings-goal-calculator')]},
]
D['pick'] = None
D['topics'] = [
    {'name': 'Pay & tax', 'icon': 'ic-gw.svg', 'items': [U('ontario-take-home-pay-calculator'), U('salary-after-tax-calculator'), U('marginal-tax-rate-calculator'), U('hourly-to-salary-calculator')]},
    {'name': 'Buying a home', 'icon': 'ic-estate.svg', 'items': [U('mortgage-affordability-calculator'), U('mortgage-calculator'), U('land-transfer-tax-calculator'), U('fhsa-calculator')]},
    {'name': 'RRSP & TFSA', 'icon': 'ic-save.svg', 'items': [U('rrsp-tax-refund-calculator'), U('tfsa-contribution-room-calculator'), U('rrsp-vs-tfsa-calculator'), U('gic-calculator')]},
    {'name': 'Family', 'icon': 'ic-baby.svg', 'items': [U('canada-child-benefit-calculator'), U('resp-calculator'), U('child-care-expense-deduction-calculator'), U('canada-groceries-essentials-benefit-calculator')]},
    {'name': 'Retirement', 'icon': 'ic-benefit.svg', 'items': [U('cpp-oas-calculator'), U('oas-clawback-calculator'), U('rrif-minimum-withdrawal-calculator'), U('retirement-savings-calculator')]},
    {'name': 'Everyday', 'icon': 'ic-tools.svg', 'items': [U('currency-converter'), U('public-holidays-2027'), U('aurora-forecast'), U('electricity-cost-calculator')]},
]
D['flows'] = [
    {'title': 'Your pay', 'items': [U('ontario-take-home-pay-calculator'), U('cpp-ei-contribution-calculator'), U('hourly-to-salary-calculator'), U('50-30-20-budget-calculator')]},
    {'title': 'Tax on your income', 'items': [U('marginal-tax-rate-calculator'), U('rrsp-tax-refund-calculator'), U('tax-refund-calculator'), U('2027-tax-brackets')]},
    {'title': 'Leaving or losing a job', 'items': [U('ontario-severance-pay-calculator'), U('vacation-pay-calculator'), U('emergency-fund-calculator')]},
    {'title': 'Buying your first home', 'items': [U('fhsa-calculator'), U('home-buyers-plan-calculator'), U('mortgage-affordability-calculator'), U('cmhc-insurance-calculator'),
                                                   U('land-transfer-tax-calculator'), U('mortgage-calculator')]},
    {'title': 'Saving & investing', 'items': [U('tfsa-contribution-room-calculator'), U('rrsp-vs-tfsa-calculator'), U('gic-calculator'), U('compound-interest-calculator')]},
    {'title': 'Investment income', 'items': [U('capital-gains-tax-calculator'), U('dividend-tax-calculator'), U('marginal-tax-rate-calculator')]},
    {'title': 'Family', 'items': [U('canada-child-benefit-calculator'), U('child-care-expense-deduction-calculator'), U('resp-calculator')]},
    {'title': 'Retirement', 'items': [U('cpp-oas-calculator'), U('oas-clawback-calculator'), U('rrif-minimum-withdrawal-calculator'), U('retirement-savings-calculator')]},
    {'title': 'Tax credits', 'items': [U('medical-expense-tax-credit-calculator'), U('donation-tax-credit-calculator'), U('home-accessibility-tax-credit-calculator'),
                                       U('multigenerational-home-renovation-tax-credit-calculator')]},
    {'title': 'Running a car', 'items': [U('car-loan-calculator'), U('cra-mileage-rate-calculator'), U('luxury-tax-calculator')]},
    {'title': 'University admission', 'items': [U('ontario-top-6-average-calculator'), U('alberta-diploma-exam-calculator'), U('omsas-gpa-calculator'), U('r-score-calculator')]},
]

# ------------------------------------------------------------------ 화면 글자 (영국 틀 → 캐나다 영어)
S = copy.deepcopy(B['s'])
S.update({
    'search_main_ph': 'Try: RRSP, TFSA, EI',
    'main_h1_html': '<em>Calculators</em> for Canada 2026',
    'main_lead': 'Take-home pay by province, RRSP and TFSA, EI, the CCB, mortgages and land transfer tax — free, no sign-up, works on your phone.',
    'cnt_exams': 'released exams',
    'mo_f2': 'Every line of the math shown',
    'mo_f1a': 'Annual salary ($)', 'mo_f1a_v': 60000, 'mo_f1b': 'Province: Ontario',
    'uses_default': ['Quick math on your phone', 'Save it and compare later'],
    'about': 'Calculators built on official Canadian rules and rates — CRA tax brackets and credits, CPP and EI contribution rates, Service Canada benefit amounts and provincial rules, with the source named on each page. The math runs on your device, and there’s no sign-up.',
    'sec_cat_sd': 'Every category for Canada',
    'share_text': 'Take a look at this calculator:',
    'faq': [
        ['Are the calculators free?', 'Yes. Every calculator is free and there’s no sign-up.'],
        ['Are my numbers sent anywhere?', 'No. The math runs in your own browser.'],
        ['Where do the rules and rates come from?', 'From the official sources listed on each page — for example the CRA for income tax brackets, credits, RRSP and TFSA limits and GST/HST, Service Canada for EI and CPP/OAS, provincial governments for employment standards and land transfer tax, and the Bank of Canada and Statistics Canada for interest rates and inflation.'],
        ['Do the calculators cover every province and territory?', 'Where the rules differ, yes — income tax, sales tax, overtime and vacation pay depend on your province or territory, and each page says which ones it covers. Some tools, like land transfer tax or severance pay, are for one province.'],
        ['Can I use the result as an official figure?', 'No. Results are estimates for planning, not tax, legal or financial advice. Always check with the CRA, Service Canada, your employer or a licensed advisor.'],
        ['How do I save a calculator?', 'Tap ☆ Save. It shows up under “My saved calculators” on this device.'],
        ['I found a mistake. How do I report it?', 'Use the “Report an error” page linked at the bottom of every page. We fix mistakes as fast as we can.'],
    ],
})
S['news_tabs'] = dict(S['news_tabs'], dates='Exam dates')
D['s'] = S

# ------------------------------------------------------------------ 시험 글자 (앨버타 졸업 시험 — 캐나다는 'answer key', 시험은 'write')
E = copy.deepcopy(B['exam'])
for k in ('names', 'orgs', 'notes', 'abbr', 'full', 't_title_s'):
    E.pop(k, None)


def ak(v):  # 영국 'mark scheme' · 'sit' → 캐나다 'answer key' · 'write'
    if isinstance(v, str):
        for a, b in (('mark schemes', 'answer keys'), ('Mark schemes', 'Answer keys'), ('mark scheme', 'answer key'), ('Mark scheme', 'Answer key'),
                     ('Past papers', 'Released exams'), ('past papers', 'released exams'), ('Papers', 'Exams'), ('papers', 'exams'),
                     ('paper', 'exam'), ('Paper', 'Exam'), ('sat on', 'written'), ('sit ', 'write ')):
            v = v.replace(a, b)
        return v
    if isinstance(v, list):
        return [ak(x) for x in v]
    if isinstance(v, dict):
        return {k: ak(x) for k, x in v.items()}
    return v


E = {k: ak(v) for k, v in E.items()}
E.update({
    'part_from_label': True, 'part_first': True,  # 한 해에 여러 번(1월·4월) 공개 → 회차마다 따로 ('April 2019')
    'home_h1_html': 'Alberta diploma exams: <b>Math 30-1 & Math 30-2 answer keys</b>',
    'home_lead': 'Alberta diploma exam (Alberta Education Diploma Examinations) released items for Math 30-1 and Math 30-2 with the official answer keys — fill in the multiple-choice and numerical-response answers and get them marked instantly — plus admission tools: your final mark with the diploma exam, the Ontario top 6 average, the OMSAS GPA and the Quebec R score. The OSSLT (EQAO literacy test), ELA 30-2 and MCCQE1 (MCCQE Part I) are in preparation and open here once they’ve been checked against the official source.',
    'search_ph': 'Search: Math 30-1, OSSLT, MCCQE1…',
    'rows': [['By year', 'years'], ['Diploma exams & OSSLT', 'group:vestibular,outro'], ['Medical licensing', 'group:licenca'], ['Admission tools', 'links']],
    'subjects': [],
    'links': [['Alberta diploma exam: final mark', U('alberta-diploma-exam-calculator')], ['Ontario top 6 average', U('ontario-top-6-average-calculator')],
              ['OMSAS GPA', U('omsas-gpa-calculator')], ['R score (cote R)', U('r-score-calculator')]],
    'result_link': U('alberta-diploma-exam-calculator'),
    'groups': {'vestibular': 'Diploma exams & OSSLT', 'outro': 'Diploma exams & OSSLT', 'licenca': 'Medical licensing', 'servidor': 'Other exams',
               'policia': 'Other exams', 'militar': 'Other exams', 'professor': 'Other exams'},
    'tabs': ['Diploma exams & OSSLT', 'Medical licensing', 'All exams'],
    'tabs_all': 'All exams',
    # 사람들이 실제로 치는 짧은 이름: Math 30-1, Alberta diploma exam, OSSLT, EQAO, MCCQE1
    'names': {'alberta-diploma-math-30-1': 'Math 30-1 Alberta diploma exam', 'alberta-diploma-math-30-2': 'Math 30-2 Alberta diploma exam',
              'alberta-diploma-english-30-2': 'ELA 30-2 Alberta diploma exam', 'mccqe-part-1': 'MCCQE1 (MCCQE Part I)',
              'osslt': 'OSSLT (EQAO literacy test)'},
    'orgs': {'alberta-diploma-math-30-1': 'Alberta Education', 'alberta-diploma-math-30-2': 'Alberta Education', 'alberta-diploma-english-30-2': 'Alberta Education',
             'mccqe-part-1': 'Medical Council of Canada (MCC)', 'osslt': 'EQAO'},
    'full': {'alberta-diploma-math-30-1': 'Mathematics 30–1 Diploma Examination', 'alberta-diploma-math-30-2': 'Mathematics 30–2 Diploma Examination',
             'alberta-diploma-english-30-2': 'English Language Arts 30–2 Diploma Examination',
             'mccqe-part-1': 'Medical Council of Canada Qualifying Examination Part I', 'osslt': 'Ontario Secondary School Literacy Test'},
    'ban_new': 'New: {exam} {year} answer key',
    'about': 'We link to the diploma exam items released by Alberta Education, with their official answer keys, and check every answer against the official key before a set opens here. Multiple-choice and numerical-response questions with one exact answer are marked automatically; written-response questions and numerical responses with more than one correct answer are not marked. No sign-up.',
    'files_col': 'Released items & answer keys',
    'list_h1': '{exam} <b>released items & answer keys</b> {y0}–{y1}',
    'list_title': '{exam} released items & answer keys {y0}–{y1}',
    'list_desc': 'Official {exam} released items with the {org} answer key. Fill in your answers on an online answer sheet and see what you got right instantly.',
    'chips_days': 'January–August',
    'round_title': '{exam} {year}: answer key and released items',
    'round_desc': 'Official {exam} {year} released items with the {org} answer key.',
    'round_h1': '{exam} {year} <b>answer key & practice</b>',
    'round_lead': '{exam} {year}: official released items and answer key ({org}). ▶ opens an answer sheet next to the official booklet and marks it the moment you finish.',
    'applied': 'written {d}',
    'pick_part': 'Find your exam below. ▶ opens the answer sheet; once you’ve filled it in, it’s marked right away.',
    'file_prova': 'Released items & key', 'file_gab': 'Answer key', 'file_essay': 'Written response — see the booklet',
    'whole': '▶ All released items · {n} questions{t}',
    'gab': 'answer', 'open_item': 'not marked',
    'src': 'Source: {org} — official released diploma exam items and answer keys. The files open from the official website.',
    'faq': [['Where do the answers come from?', 'From the official answer keys published by {org} with the released items. Only questions with one exact answer are marked automatically.'],
            ['Is this the whole exam?', 'No. Released items are the part of a real diploma exam that {org} makes public, so your result covers those questions only — it isn’t a diploma exam mark.'],
            ['Is the booklet on this site?', 'No. The booklet is copyright, so we link to the official file. Keep it open next to you and fill in your answers on the answer sheet.']],
    'how_resolver': 'Tap ▶ next to a set of items. A new window opens with the official booklet and the answer sheet. Fill in your answers; when you finish, they’re checked against the official answer key.',
    'e_open_rubric': 'Official scoring guide',
    'e_self_h': 'Mark it yourself with the official scoring guide',
    'e_self_note': 'Give yourself marks for each part by comparing your answer with the official scoring guide.',
    'e_total': 'Estimated marks',
    'r_nopdf': 'The booklet isn’t posted here. Keep it open next to you and fill in your answers on the answer sheet.',
    'r_annulled_note': 'Questions shown as “not marked” don’t count toward your result.',
    'r_card_hint': 'Fill in the answers you chose. For numerical response, type the number. Tap again to clear.',
    't_home_title': 'Alberta diploma exam answer keys: Math 30-1, Math 30-2 | {site}',
    'upcoming': [],  # 공식 날짜 자료 없음 → 숨김
    'abbr_fmt': '{name}',
})
E['t_title_s'] = ['{ex} {y} answer key & practice', '{ex} {y} answer key']
E.update({
    't_title_0': '{ex} {y} answer key & practice{secs}', 't_title_1': '{ex} {y} answer key & practice ({a})',
    't_title_n': '{ex} {y} answer keys & practice ({a}, {b})',
    't_desc': '{ex} {y} — {what}. Official released items and answer key ({org}): fill in your answers on an online answer sheet and see what you got right instantly.',
    't_desc_cads': '', 't_cad_h': ' — answer key & answer sheet', 't_ncad': 'Answer sheets: {n}',
    'ban_sub': 'Released sets: {n} · official answer key · instant marking',
    't_years_a': 'Exams with released items and an answer key we’ve checked against the official source have a ▶ button. The others show “{prep}” until we’ve checked them.',
    't_card_only_note': 'The booklet isn’t posted here — keep it open next to you and fill in your answers.',
})
D['exam'] = E

# ------------------------------------------------------------------ 검사: 한글·영국 낱말·미국식 철자·다른 나라 주소가 남으면 멈춤
txt = json.dumps({k: v for k, v in D.items() if k != '_note'}, ensure_ascii=False)
assert not re.search(r'[\uac00-\ud7a3]', txt), 'Korean in data'
SKIP = {'id', 'icon', 'slug', 'bar', 'g12', 'rules', 'overrides', 'en_hubs', 'example_prefixes', 'cc', 'lang', 'num_locale', 'cat_dir', 'exam_dir',
        'notices_slug', 'faq_slug', 'solve_slug', 'essay_slug', 'groups_keys', 'groups'}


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


vtxt = ' | '.join(vis({k: v for k, v in D.items() if k not in ('_note', 'label_names', 'src_sub')}) + [b for l in D['src_sub'].values() for _, b in l] + list(D['label_names'].values()) + list(E['groups'].values()))
uk = re.findall(r'\b(maths|mark schemes?|HMRC|GOV\.UK|National Insurance|NI\b|ISA|Lifetime ISA|bank holidays?|petrol|trolley|pram|mobile|whilst|'
                r'tax year 20\d\d/\d\d|Highers|A-level|GCSE|AQA|UCAS|Ofqual|NHS|GP\b|stamp duty|council tax|holiday entitlement|redundancy|'
                r'pounds sterling|£|€|PRSI|USC|Leaving Cert|sat on|programme|cheque book|postcode|fortnight)', vtxt, re.I)
assert not uk, uk
assert not re.search(r'(?<!Canada )Revenue\b', vtxt), 'Irish Revenue'
us = re.findall(r'\b(color\w*|favorite\w*|center\w*|labor\b|neighbor\w*|behavior\w*|honor\w*|defense|offense|catalog\b|traveled|traveling|'
                r'license\b|check out|checking account|zip code|gas station|401\(?k|IRA\b|Social Security|IRS\b|SAT\b|ACT\b|GPA calculator|'
                r'state tax|paycheck\w*|realtor|sophomore|freshman|grade school|tire\b|meter\b|liter\b|kilometer\w*)', vtxt, re.I)
assert not us, us
for u in re.findall(r'"(/[a-z]{2,3}/[^"]*)"', txt):
    assert u.startswith('/ca/') or u.startswith('/en/') or u.startswith('/report-error'), u
for u in re.findall(r'"(https?://[^"]+)"', txt):  # 공식 기관 첫 화면만
    assert re.match(r'https://(www\.canada\.ca/en(\.html|/[a-z-]+\.html)|www\.statcan\.gc\.ca/en/start|www\.bankofcanada\.ca/|www\.ontario\.ca/|www\.alberta\.ca/|'
                    r'www2\.gov\.bc\.ca/|tc\.canada\.ca/en)$', u), u
ART = '/home/claude/_site/assets/art'
if os.path.isdir(ART):
    for ic_ in [c['icon'] for c in D['categories']] + [t['icon'] for t in D['topics']]:
        assert os.path.exists(os.path.join(ART, ic_)), ic_
SITE = '/home/claude/_site/ca'
if os.path.isdir(SITE):  # 지정한 주소가 실제로 있는지 + 프랑스어 쪽이 없는지
    for u in list(D['overrides']) + list(D['label_names']) + [x for s in D['seasons'] for x in s['items']] + \
            [x for t in D['topics'] for x in t['items']] + [x for f in D['flows'] for x in f['items']] + [l[1] for l in E['links']]:
        p = os.path.join('/home/claude/_site', u.strip('/'))
        assert os.path.exists(p if u.endswith('.html') else os.path.join(p, 'index.html')), u
    for u_, subs_ in D['src_sub'].items():
        h_ = open(os.path.join('/home/claude/_site', u_.strip('/')), encoding='utf-8').read()
        assert all(a in h_ for a, _ in subs_), u_
    for root, _, fs in os.walk(SITE):
        for f in fs:
            if f.endswith('.html'):
                h = open(os.path.join(root, f), encoding='utf-8', errors='ignore').read(3000)
                m = re.search(r'<html[^>]*\blang="([^"]+)"', h)
                assert m and m.group(1) in ('en-CA', 'en'), (f, m and m.group(1))  # fr-CA 쪽이 생기면 exclude 에 넣을 것
D['lang_fix'] = {'/ca/ontario-top-6-average-calculator.html': 'en-CA'}  # 원래 lang="en" 인 한 쪽 (최종 검토 11)
out = os.path.join(HERE, 'ca.json')
json.dump(D, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, len(txt))
