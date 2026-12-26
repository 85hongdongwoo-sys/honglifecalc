"""영국(/uk/) 나라 데이터 만들기 (2026-12-23) — 아일랜드 파일(ie.json, 영국식 철자 영어 틀)을 틀로 읽어 영국 영어로 바꿔 uk.json 을 씀.
고칠 때 이 파일을 고쳐 다시 돌리면 됨:  python3 build/redesign/data/_make_uk.py
영국 폴더 /uk/ 의 쪽만 분야에 넣음(엔진이 /uk/ 만 읽음). /uk/ 안 283쪽은 모두 영국 내용(en-GB, UCAS 1쪽만 en)이라 빼는 쪽 없음.
금액별 표(salary/·hourly/·mortgage/ 금액 쪽, 학자금 대출 연봉별 쪽)는 '예시'로.
시험: AQA A-level 물리(7408) Paper 1·2 객관식(Section B) 2022·2023 — 공식 mark scheme 대조(ready.json 'link').
마지막에 한글·아일랜드 낱말·미국식 철자·다른 나라 주소가 남으면 멈춤."""
import copy, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
B = json.load(open(os.path.join(HERE, 'ie.json'), encoding='utf-8'))
US = json.load(open(os.path.join(HERE, 'us.json'), encoding='utf-8'))
D = {}

D.update({
    'cc': 'uk', 'lang': 'en-GB', 'country': 'United Kingdom', 'flag': '🇬🇧', 'site_name': 'Hong Life Calculators',
    'year': 2026, 'next_year': 2027, 'num_locale': 'en-GB',
    '_note': '영국 영어(/uk/). 만드는 스크립트: data/_make_uk.py',
    'cat_dir': 'category', 'exam_dir': 'exams', 'notices_slug': 'updates.html', 'faq_slug': 'faq.html',
    'thousands_sep': ',',
    'bar': ['gw', 'tax', 'benefits', 'estate', 'save', 'money', 'car', 'biz', 'tools', 'exam'],
    'g12': ['stock', 'health', 'baby', 'math', 'sci', 'tech', 'conv', 'games', 'ai'],
    'en_hubs': {'stock': '/en/money/', 'health': '/en/health/', 'baby': '/en/health/', 'math': '/en/math/', 'sci': '/en/science/',
                'tech': '/en/tech/', 'conv': '/en/convert/', 'games': '/en/sports/', 'ai': '/en/ai/', 'biz': '/en/biz/', 'tools': '/en/home/'},
    # 영국: 왓츠앱 먼저 → 페이스북 → X → 링크 복사 (지시대로)
    'share': ['whatsapp', 'facebook', 'x', 'copy'],
    'visitors_api': None,
    'news': [],
    'cards': {},
    'medical_cats': ['health', 'baby'],
    'medical_note': 'For information only — not medical advice. Please talk to your GP, midwife, pharmacist or NHS 111.',
    'legal_cats': ['gw', 'tax', 'benefits', 'estate', 'save', 'stock', 'money', 'car', 'biz'],
    'legal_note': 'Estimates for planning only — not tax, legal or financial advice. Rules and rates change, so check GOV.UK or HMRC, or talk to a tax adviser or a regulated financial adviser.',
})

# ------------------------------------------------------------------ 분야 넣기
U = lambda f: '/uk/%s.html' % f  # noqa
D['rules'] = [
    ['/uk/salary/', 'gw'], ['/uk/hourly/', 'gw'],
    ['/uk/inheritance-tax/', 'tax'], ['/uk/payments-on-account/', 'tax'], ['/uk/self-assessment-penalty/', 'tax'],
    ['/uk/benefits/', 'benefits'],
    ['/uk/mortgage/', 'estate'],
    ['/uk/student-loan/', 'money'],
    ['/uk/car-tax/', 'car'], ['/uk/company-car-tax/', 'car'], ['/uk/mileage-allowance/', 'car'],
    ['/uk/exams/', 'exam'],
]
# 금액별 표 = '예시' (hub 쪽 '/uk/salary/' 등은 예시 아님 — 엔진이 '/' 로 끝나는 주소는 빼고 셈)
D['example_prefixes'] = ['/uk/salary/', '/uk/hourly/', '/uk/mortgage/', '/uk/student-loan/student-loan-repayments-']
OV = {
    'gw': ['take-home-pay-calculator', 'holiday-entitlement-calculator', 'overtime-calculator', 'pay-rise-calculator', 'pro-rata-salary-calculator',
           'redundancy-pay-calculator', 'salary-to-hourly-calculator', 'bonus-tax-calculator', 'notice-period-calculator',
           'minimum-wage-2027', 'minimum-wage-april-2027'],
    'tax': ['income-tax-calculator', 'national-insurance-calculator', 'scottish-income-tax-calculator', 'tax-code-calculator', 'marriage-allowance-calculator',
            'sixty-percent-tax-trap-calculator', 'inheritance-tax-calculator', 'capital-gains-tax-calculator', 'dividend-tax-calculator',
            'savings-interest-tax-calculator', 'savings-property-income-tax-2027', 'payments-on-account-calculator', 'self-assessment-penalty-calculator',
            'vat-calculator'],
    'benefits': ['child-benefit-calculator', 'statutory-sick-pay-calculator', 'maternity-pay-calculator', 'paternity-pay-calculator',
                 'attendance-allowance-calculator', 'carers-allowance-calculator', 'pip-calculator', 'new-style-jsa-calculator'],
    'estate': ['stamp-duty-calculator', 'lbtt-calculator', 'ltt-calculator', 'mortgage-calculator', 'mortgage-affordability-calculator',
               'buy-to-let-mortgage-calculator', 'shared-ownership-calculator', 'your-first-home-scheme-calculator', 'rent-affordability-calculator',
               'rent-vs-buy-calculator', 'rental-income-tax-calculator', 'rent-a-room-relief-calculator'],
    'save': ['isa-calculator', 'lifetime-isa-calculator', 'savings-goal-calculator', 'emergency-fund-calculator', 'net-worth-calculator',
             'retirement-savings-calculator', 'state-pension-calculator', 'pension-tax-relief-calculator'],
    'stock': ['compound-interest-calculator'],
    'money': ['student-loan-repayment-calculator', 'student-maintenance-loan-calculator', 'credit-card-repayment-calculator', 'loan-calculator',
              '50-30-20-budget-calculator', 'inflation-calculator'],
    'car': ['car-tax-calculator', 'company-car-tax-calculator', 'ev-salary-sacrifice-calculator', 'mileage-allowance-calculator', 'pcp-car-finance-calculator',
            'fuel-cost-calculator', 'london-driving-cost-traffic-cameras'],
    'biz': ['self-employed-tax-calculator', 'corporation-tax-calculator', 'stocks-dividend-salary-director-calculator'],
    'tools': ['currency-converter', 'public-holidays-2027', 'days-between-dates-calculator', 'electricity-cost-calculator', 'ev-charging-carbon-calculator',
              'washing-drying-forecast', 'crime-rate-by-postcode', 'aurora-forecast'],
    'baby': ['free-childcare-hours-calculator', 'tax-free-childcare-calculator'],
    'health': ['mounjaro-dose-calculator'],
    'exam': ['ucas-points-calculator', 'ib-ucas-points-calculator', 'btec-t-level-ucas-points-calculator'],
}
D['overrides'] = {U(f): cid for cid, fs in OV.items() for f in fs}
D['overrides'].update({'/uk/benefits/': 'benefits', '/uk/salary/': 'gw', '/uk/hourly/': 'gw', '/uk/mortgage/': 'estate', '/uk/student-loan/': 'money'})
D['exclude'] = []

# 카드·목록에 보일 짧은 이름 ('Calculator' 낱말 없이, 사람들이 실제로 치는 짧은 말)
LN = {
    'take-home-pay-calculator': 'Take-home pay 2026/27', 'holiday-entitlement-calculator': 'Holiday entitlement',
    'overtime-calculator': 'Overtime pay', 'pay-rise-calculator': 'Pay rise: what you keep', 'pro-rata-salary-calculator': 'Pro rata salary',
    'redundancy-pay-calculator': 'Redundancy pay', 'salary-to-hourly-calculator': 'Salary to hourly rate', 'bonus-tax-calculator': 'Tax on a bonus',
    'notice-period-calculator': 'Statutory notice period', 'minimum-wage-2027': 'Minimum wage 2027: weekly & yearly',
    'minimum-wage-april-2027': 'National Living Wage April 2027',
    'income-tax-calculator': 'Income tax 2026/27', 'national-insurance-calculator': 'National Insurance', 'scottish-income-tax-calculator': 'Scottish income tax',
    'tax-code-calculator': 'Tax code check', 'marriage-allowance-calculator': 'Marriage Allowance', 'sixty-percent-tax-trap-calculator': '60% tax trap',
    'inheritance-tax-calculator': 'Inheritance Tax', 'capital-gains-tax-calculator': 'Capital Gains Tax', 'dividend-tax-calculator': 'Dividend tax',
    'savings-interest-tax-calculator': 'Tax on savings interest', 'savings-property-income-tax-2027': 'Savings & rental income tax 2027/28',
    'payments-on-account-calculator': 'Payments on account', 'self-assessment-penalty-calculator': 'Self Assessment penalties', 'vat-calculator': 'VAT: add or remove',
    'child-benefit-calculator': 'Child Benefit', 'statutory-sick-pay-calculator': 'Statutory Sick Pay', 'maternity-pay-calculator': 'Maternity pay',
    'paternity-pay-calculator': 'Paternity pay', 'attendance-allowance-calculator': 'Attendance Allowance', 'carers-allowance-calculator': 'Carer’s Allowance',
    'pip-calculator': 'PIP payments', 'new-style-jsa-calculator': 'New Style JSA',
    'stamp-duty-calculator': 'Stamp duty (SDLT)', 'lbtt-calculator': 'LBTT (Scotland)', 'ltt-calculator': 'LTT (Wales)', 'mortgage-calculator': 'Mortgage repayments',
    'mortgage-affordability-calculator': 'How much can I borrow?', 'buy-to-let-mortgage-calculator': 'Buy-to-let mortgage', 'shared-ownership-calculator': 'Shared ownership',
    'your-first-home-scheme-calculator': 'Your First Home scheme', 'rent-affordability-calculator': 'How much rent can I afford?', 'rent-vs-buy-calculator': 'Rent or buy?',
    'rental-income-tax-calculator': 'Tax on rental income', 'rent-a-room-relief-calculator': 'Rent a Room relief',
    'isa-calculator': 'ISA growth', 'lifetime-isa-calculator': 'Lifetime ISA', 'savings-goal-calculator': 'Savings goal', 'emergency-fund-calculator': 'Emergency fund',
    'net-worth-calculator': 'Net worth', 'retirement-savings-calculator': 'Retirement savings', 'state-pension-calculator': 'State Pension',
    'pension-tax-relief-calculator': 'Pension tax relief', 'compound-interest-calculator': 'Compound interest',
    'student-loan-repayment-calculator': 'Student loan repayments', 'student-maintenance-loan-calculator': 'Maintenance Loan',
    'credit-card-repayment-calculator': 'Credit card repayment', 'loan-calculator': 'Personal loan repayments', '50-30-20-budget-calculator': '50/30/20 budget',
    'inflation-calculator': 'Inflation',
    'car-tax-calculator': 'Car tax (VED) 2026/27', 'company-car-tax-calculator': 'Company car tax (BIK)', 'ev-salary-sacrifice-calculator': 'EV salary sacrifice',
    'mileage-allowance-calculator': 'Mileage allowance (45p)', 'pcp-car-finance-calculator': 'PCP car finance', 'fuel-cost-calculator': 'Fuel cost per journey',
    'london-driving-cost-traffic-cameras': 'London driving cost & traffic cameras',
    'self-employed-tax-calculator': 'Self-employed tax & NI', 'corporation-tax-calculator': 'Corporation Tax', 'stocks-dividend-salary-director-calculator': 'Salary vs dividends',
    'currency-converter': 'Pound exchange rates', 'public-holidays-2027': 'Bank holidays 2027', 'days-between-dates-calculator': 'Days between dates',
    'electricity-cost-calculator': 'Electricity cost', 'ev-charging-carbon-calculator': 'Best time to charge an EV', 'washing-drying-forecast': 'Will my washing dry?',
    'crime-rate-by-postcode': 'Crime near me (by postcode)', 'aurora-forecast': 'Northern Lights tonight',
    'free-childcare-hours-calculator': '30 hours free childcare', 'tax-free-childcare-calculator': 'Tax-Free Childcare', 'mounjaro-dose-calculator': 'Mounjaro dose',
    'ucas-points-calculator': 'UCAS points (A-level, Highers)', 'ib-ucas-points-calculator': 'IB to UCAS points', 'btec-t-level-ucas-points-calculator': 'BTEC & T Level UCAS points',
}
D['label_names'] = {U(k): v for k, v in LN.items()}
D['label_names'].update({'/uk/benefits/': 'Benefits & government support', '/uk/salary/': 'Salary after tax by amount', '/uk/hourly/': 'Hourly pay after tax',
                         '/uk/mortgage/': 'Mortgage repayments by amount', '/uk/student-loan/': 'Student loan guides'})

# 공식 기관 바로가기 — 첫 화면 주소만 (지시: gov.uk, HMRC(gov.uk 안), Ofqual, nhs.uk, bankofengland.co.uk, ons.gov.uk)
GOV = ['GOV.UK', 'https://www.gov.uk/']
HMRC = ['HMRC', 'https://www.gov.uk/government/organisations/hm-revenue-customs']
OFQ = ['Ofqual', 'https://www.gov.uk/government/organisations/ofqual']
NHS = ['NHS', 'https://www.nhs.uk/']
BOE = ['Bank of England', 'https://www.bankofengland.co.uk/']
ONS = ['Office for National Statistics (ONS)', 'https://www.ons.gov.uk/']
AQA = ['AQA', 'https://www.aqa.org.uk/']

D['folds_default'] = [['Tax', [HMRC]], ['Government services', [GOV]], ['Statistics', [ONS]]]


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
        'Take-home pay after tax and NI, holiday entitlement, overtime, redundancy pay and the minimum wage — 2026/27 rules.',
        'Pay calculators for the UK: work out your take-home pay after income tax, National Insurance, student loan and pension for the 2026/27 tax year, turn a salary into an hourly rate, see what a pay rise or bonus leaves you with, and check your holiday entitlement, notice period, redundancy pay and the National Living Wage.',
        'take-home pay, holiday',
        [['Take-home pay', 'take-home|salary/|hourly/'], ['Hourly & pro rata', 'hourly|pro-rata'], ['Pay rise & bonus', 'pay-rise|bonus|overtime'],
         ['Leaving a job', 'redundancy|notice'], ['Holiday', 'holiday'], ['Minimum wage', 'minimum-wage']],
        [['By salary', '/salary/\\d'], ['By hourly rate', '/hourly/\\d']],
        [['Tax on your pay', [HMRC]], ['Pay & work rights', [GOV]], ['Earnings data', [ONS]]]),
    cat('tax', 'tax-and-hmrc', 'Tax & HMRC', 'local',
        'Income tax, National Insurance, tax codes, Capital Gains Tax, dividend tax, Inheritance Tax and Self Assessment.',
        'Tax calculators built on HMRC rules for 2026/27: income tax band by band (with the Scottish rates), National Insurance, your tax code, the 60% trap between £100,000 and £125,140, Marriage Allowance, tax on savings interest, dividends and capital gains, Inheritance Tax on an estate, VAT, and Self Assessment payments on account and late-filing penalties. Stamp duty is under Property & mortgages.',
        'income tax, NI',
        [['Income tax & NI', 'income-tax|national-insurance|tax-code|sixty|marriage'], ['Savings & investments', 'savings|dividend|capital-gains'],
         ['Inheritance Tax', 'inheritance'], ['Self Assessment', 'payments-on-account|self-assessment'], ['VAT', 'vat']], [],
        [['Tax rates & allowances', [HMRC]], ['Government services', [GOV]], ['Statistics', [ONS]]]),
    cat('benefits', 'benefits-and-support', 'Benefits & support', 'local',
        'Child Benefit, Statutory Sick Pay, maternity and paternity pay, PIP, Carer’s Allowance and New Style JSA.',
        'Benefit calculators for the UK: what you could get in Child Benefit (and the High Income Child Benefit Charge), Statutory Sick Pay, Statutory Maternity and Paternity Pay, PIP, Attendance Allowance, Carer’s Allowance and New Style Jobseeker’s Allowance, plus a guide to the main government support with links to GOV.UK. Always check what you can get on GOV.UK.',
        'Child Benefit, SSP',
        [['Family', 'child-benefit|maternity|paternity'], ['Sick & disabled', 'sick|pip|attendance|carers'], ['Out of work', 'jsa'], ['Guide', 'benefits/']], [],
        [['Benefits', [GOV]], ['Child Benefit & tax', [HMRC]], ['Statistics', [ONS]]]),
    cat('estate', 'property-and-mortgages', 'Property & mortgages', 'local',
        'Stamp duty (SDLT, LBTT, LTT), mortgage repayments, how much you can borrow, buy-to-let, shared ownership and rent.',
        'Property calculators for the UK: Stamp Duty Land Tax in England and Northern Ireland, LBTT in Scotland and LTT in Wales, monthly mortgage repayments and overpayments, how much you can borrow, buy-to-let and shared ownership, the Your First Home scheme, how much rent you can afford, whether renting or buying works out better, and tax on rental income.',
        'stamp duty, mortgage',
        [['Stamp duty', 'stamp|lbtt|ltt'], ['Mortgages', 'mortgage'], ['First-time buyers', 'shared|first-home'], ['Renting & landlords', 'rent']],
        [['By loan amount', '/mortgage/\\d']],
        [['Stamp duty', [HMRC]], ['Interest rates', [BOE]], ['House prices', [ONS]]]),
    cat('save', 'savings-isas-and-pensions', 'Savings, ISAs & pensions', 'local',
        'ISA and Lifetime ISA growth, a savings goal, an emergency fund, the State Pension and pension tax relief.',
        'Savings and pension calculators: how an ISA or Lifetime ISA grows with the government bonus, how much to put away each month for a goal, how big an emergency fund to keep, your net worth, a retirement pot, the full new State Pension and the tax relief on your pension contributions.',
        'ISA, pension',
        [['ISAs', 'isa'], ['Goals & emergency fund', 'goal|emergency|net-worth'], ['Pensions', 'pension|retire']], [],
        [['Pensions & ISAs', [GOV]], ['Interest rates', [BOE]], ['Inflation', [ONS]]]),
    cat('money', 'loans-and-budget', 'Loans & budget', 'local',
        'Student loan repayments (Plan 1, 2, 4, 5), the Maintenance Loan, credit cards, personal loans and a 50/30/20 budget.',
        'Borrowing and budget calculators: what you repay on a Plan 1, 2, 4, 5 or Postgraduate student loan, the Maintenance Loan you could get, how long a credit card takes to clear, the monthly cost of a personal loan, a simple 50/30/20 split of your take-home pay and what inflation does to prices over time.',
        'student loan, budget',
        [['Student loans', 'student'], ['Credit cards & loans', 'credit-card|loan-calculator'], ['Budget', 'budget|inflation']],
        [['By salary', 'student-loan-repayments-\\d']],
        [['Student finance', [GOV]], ['Interest rates', [BOE]], ['Inflation', [ONS]]]),
    cat('car', 'motoring', 'Motoring', 'local',
        'Car tax (VED), company car tax, mileage allowance, EV salary sacrifice, PCP finance and fuel costs.',
        'Motoring calculators for the UK: Vehicle Excise Duty (car tax) by CO2 band and first registration, the expensive car supplement, company car tax (benefit in kind) and the fuel benefit charge, the 45p mileage allowance, EV salary sacrifice, a PCP finance deal, the fuel cost of a journey and the cost of driving in London.',
        'car tax, mileage',
        [['Car tax (VED)', 'car-tax'], ['Company cars & EVs', 'company-car|salary-sacrifice'], ['Mileage', 'mileage'], ['Running costs', 'fuel|pcp|london']], [],
        [['Car tax', [GOV]], ['Company cars & mileage', [HMRC]], ['Statistics', [ONS]]]),
    cat('biz', 'self-employed-and-business', 'Self-employed & business', 'local',
        'Self-employed tax and Class 4 NI, Corporation Tax and salary versus dividends for company directors.',
        'Calculators for sole traders and limited company directors: income tax and National Insurance on self-employed profits, Corporation Tax with marginal relief, and the most tax-efficient mix of salary and dividends.',
        'self-employed, Corporation Tax',
        [['Self-employed', 'self-employed'], ['Limited companies', 'corporation|dividend']], [],
        [['Business tax', [HMRC]], ['Running a business', [GOV]], ['Statistics', [ONS]]]),
    cat('tools', 'everyday-tools', 'Everyday tools', 'local',
        'Pound exchange rates, bank holidays 2027, electricity costs, washing-line weather, crime near you and the Northern Lights.',
        'Handy tools for everyday life in the UK: convert pounds to euros, dollars and more, plan your long weekends with the 2027 bank holidays, count the days between dates, see what an appliance costs to run, find the greenest time to charge an EV, check whether your washing will dry, see recent crime near a postcode and the chance of seeing the Northern Lights tonight.',
        'currency, bank holidays',
        [['Currency', 'currency'], ['Dates & holidays', 'holiday|days-between'], ['Energy', 'electricity|charging'], ['Weather & sky', 'washing|aurora'], ['Local', 'crime']], [],
        [['Government services', [GOV]], ['Exchange rates', [BOE]], ['Statistics', [ONS]]]),
    cat('exam', 'gcse-a-level-and-exams', 'GCSE, A-level & exams', 'local',
        'AQA A-level and GCSE past papers with the official mark schemes, and UCAS points for A-levels, Highers, IB, BTEC and T Levels.',
        'GCSE (General Certificate of Secondary Education) and A-level (GCE Advanced Level) past papers and mark schemes from AQA, the exam board, plus UCAS tariff points for A-levels, Scottish Highers, the IB, BTECs and T Levels. Each paper is checked against the official AQA mark scheme before it opens here, and only questions with exact answers are marked automatically.',
        'A-level, GCSE, UCAS', [], [],
        [['Past papers', [AQA]], ['Qualifications & grades', [OFQ]], ['Education', [GOV]]], exam=True),
    cat('stock', 'investing', 'Investing', 'common',
        'Compound interest on a lump sum with monthly deposits.',
        'Investing calculators: see how a starting amount and regular deposits grow with compound interest. Past returns don’t guarantee future returns, and investments can fall as well as rise.',
        'compound interest', [], [],
        [['Interest rates', [BOE]], ['Tax on investments', [HMRC]], ['Inflation', [ONS]]]),
    cat('health', 'health-and-fitness', 'Health & fitness', 'common', 'BMI, calories, fitness and medicine dose guides.',
        'Health, fitness and wellbeing calculators. Results are for information only and don’t replace advice from your GP, pharmacist or NHS 111.', 'BMI, calories',
        folds=[['Health A–Z', [NHS]], ['Government', [GOV]], ['Statistics', [ONS]]]),
    cat('baby', 'pregnancy-kids-and-childcare', 'Pregnancy, kids & childcare', 'common', 'Free childcare hours, Tax-Free Childcare, due dates and ovulation.',
        'Calculators for pregnancy, raising children and paying for childcare — including the 30 hours of free childcare and Tax-Free Childcare in England.', 'childcare, due date',
        folds=[['Pregnancy & baby', [NHS]], ['Childcare support', [GOV]], ['Statistics', [ONS]]]),
    cat('math', 'maths-and-statistics', 'Maths & statistics', 'common', 'Percentages, fractions, geometry, statistics and more.',
        'Maths and statistics calculators that show each step.', 'percentage, fractions'),
    cat('sci', 'science-and-engineering', 'Science & engineering', 'common', 'Physics, chemistry and engineering formulae.',
        'Physics and chemistry calculators with the formulae shown.', 'Ohm’s law, density'),
    cat('tech', 'it-and-development', 'IT & development', 'common', 'Data sizes, passwords and tools for developers.',
        'Tools for tech work: data sizes, passwords, encoders and more.', 'bytes, password'),
    cat('conv', 'unit-converters', 'Unit converters', 'common', 'Convert length, weight, temperature and more.',
        'Everyday unit converters for metric and imperial measures — stones and pounds, miles and kilometres, pints and litres.', 'stone to kg, miles'),
    cat('games', 'games-and-sports', 'Games & sports', 'common', 'Sports stats, game odds and quick browser games.',
        'Sports and game calculators that run right in your browser.', 'odds, scores'),
    cat('ai', 'ai-and-business', 'AI & business', 'common', 'AI tool costs and numbers for businesses.',
        'Calculators for the cost of AI tools and other business maths.', 'AI cost'),
]
for c in D['categories']:
    c['icon'] = ic.get(c['id'], c['icon'])

# ------------------------------------------------------------------ 첫 화면 묶음 (영국 세금 연도 = 4월 6일 시작)
D['seasons'] = [
    {'months': [12, 1, 2], 'title': 'Self Assessment season', 'sd': 'What people are checking right now',
     'items': [U('self-assessment-penalty-calculator'), U('payments-on-account-calculator'), U('self-employed-tax-calculator'), U('take-home-pay-calculator')]},
    {'months': [3, 4, 5], 'title': 'New tax year from 6 April', 'sd': 'What people are checking right now',
     'items': [U('take-home-pay-calculator'), U('minimum-wage-april-2027'), U('isa-calculator'), U('car-tax-calculator')]},
    {'months': [6, 7, 8], 'title': 'Summer: results days & holidays', 'sd': 'What people are checking right now',
     'items': [U('ucas-points-calculator'), U('currency-converter'), U('holiday-entitlement-calculator'), U('fuel-cost-calculator')]},
    {'months': [9, 10, 11], 'title': 'Autumn money check', 'sd': 'What people are checking right now',
     'items': [U('student-loan-repayment-calculator'), U('mortgage-calculator'), U('electricity-cost-calculator'), U('savings-goal-calculator')]},
]
D['pick'] = None
D['topics'] = [
    {'name': 'Pay & tax', 'icon': 'ic-gw.svg', 'items': [U('take-home-pay-calculator'), U('income-tax-calculator'), U('national-insurance-calculator'), U('salary-to-hourly-calculator')]},
    {'name': 'Buying a home', 'icon': 'ic-estate.svg', 'items': [U('stamp-duty-calculator'), U('mortgage-calculator'), U('mortgage-affordability-calculator'), U('lifetime-isa-calculator')]},
    {'name': 'Family', 'icon': 'ic-baby.svg', 'items': [U('child-benefit-calculator'), U('maternity-pay-calculator'), U('free-childcare-hours-calculator'), U('tax-free-childcare-calculator')]},
    {'name': 'Saving', 'icon': 'ic-save.svg', 'items': [U('isa-calculator'), U('savings-goal-calculator'), U('emergency-fund-calculator'), U('compound-interest-calculator')]},
    {'name': 'Motoring', 'icon': 'ic-car.svg', 'items': [U('car-tax-calculator'), U('company-car-tax-calculator'), U('mileage-allowance-calculator'), U('fuel-cost-calculator')]},
    {'name': 'Everyday', 'icon': 'ic-tools.svg', 'items': [U('currency-converter'), U('public-holidays-2027'), U('washing-drying-forecast'), U('electricity-cost-calculator')]},
]
D['flows'] = [
    {'title': 'Your pay', 'items': [U('take-home-pay-calculator'), U('salary-to-hourly-calculator'), U('pay-rise-calculator'), U('50-30-20-budget-calculator')]},
    {'title': 'Tax on your income', 'items': [U('income-tax-calculator'), U('national-insurance-calculator'), U('tax-code-calculator'), U('sixty-percent-tax-trap-calculator')]},
    {'title': 'Leaving or losing a job', 'items': [U('notice-period-calculator'), U('redundancy-pay-calculator'), U('new-style-jsa-calculator'), U('emergency-fund-calculator')]},
    {'title': 'Having a baby', 'items': [U('maternity-pay-calculator'), U('paternity-pay-calculator'), U('child-benefit-calculator'), U('free-childcare-hours-calculator')]},
    {'title': 'Buying a home', 'items': [U('lifetime-isa-calculator'), U('mortgage-affordability-calculator'), U('stamp-duty-calculator'), U('mortgage-calculator')]},
    {'title': 'Self-employed', 'items': [U('self-employed-tax-calculator'), U('payments-on-account-calculator'), U('self-assessment-penalty-calculator')]},
    {'title': 'Company directors', 'items': [U('corporation-tax-calculator'), U('stocks-dividend-salary-director-calculator'), U('dividend-tax-calculator')]},
    {'title': 'Saving & investing', 'items': [U('emergency-fund-calculator'), U('isa-calculator'), U('compound-interest-calculator'), U('savings-interest-tax-calculator')]},
    {'title': 'Retirement', 'items': [U('state-pension-calculator'), U('pension-tax-relief-calculator'), U('retirement-savings-calculator')]},
    {'title': 'Running a car', 'items': [U('car-tax-calculator'), U('fuel-cost-calculator'), U('pcp-car-finance-calculator'), U('mileage-allowance-calculator')]},
    {'title': 'University', 'items': [U('ucas-points-calculator'), U('student-maintenance-loan-calculator'), U('student-loan-repayment-calculator')]},
]

# ------------------------------------------------------------------ 화면 글자 (아일랜드 틀 → 영국 영어)
S = copy.deepcopy(B['s'])
S.update({
    'search_main_ph': 'Try: tax code, stamp duty, ISA',
    'main_h1_html': '<em>Calculators</em> for the UK 2026/27',
    'main_lead': 'Take-home pay after tax and NI, stamp duty, student loans, ISAs, car tax and benefits — free, no sign-up, works on your mobile.',
    'cnt_exams': 'exam papers',
    'mo_f2': 'Every line of the maths shown',
    'mo_f1a': 'Annual salary (£)', 'mo_f1a_v': 35000, 'mo_f1b': 'Tax year from April',
    'about': 'Calculators built on official UK rules and rates — HMRC tax bands and allowances, National Insurance thresholds, the National Living Wage and the benefit rates published on GOV.UK, with the source named on each page. The maths runs on your device, and there’s no sign-up.',
    'sec_cat_sd': 'Every category for the UK',
    'faq': [
        ['Are the calculators free?', 'Yes. Every calculator is free and there’s no sign-up.'],
        ['Are my numbers sent anywhere?', 'No. The maths runs in your own browser.'],
        ['Where do the rules and rates come from?', 'From the official sources listed on each page — for example HMRC for income tax, National Insurance, stamp duty and VAT, GOV.UK for benefits, student loans and the minimum wage, and the Bank of England and the ONS for interest rates and inflation.'],
        ['Do the calculators cover Scotland, Wales and Northern Ireland?', 'Where the rules differ, yes — for example Scottish income tax, LBTT in Scotland and LTT in Wales each have their own calculator. Each page says which parts of the UK it covers.'],
        ['Can I use the result as an official figure?', 'No. Results are estimates for planning, not tax, legal or financial advice. Always check with HMRC, GOV.UK, your employer or a regulated adviser.'],
        ['How do I save a calculator?', 'Tap ☆ Save. It shows up under “My saved calculators” on this device.'],
        ['I found a mistake. How do I report it?', 'Use the “Report an error” page linked at the bottom of every page. We fix mistakes as fast as we can.'],
    ],
})
S['news_tabs'] = dict(S['news_tabs'], dates='Paper dates')  # 지난 회차 시험 날짜(공식 문제지 표지)라 'Exam dates' 대신
D['s'] = S

# ------------------------------------------------------------------ 시험 글자 (AQA GCSE·A-level — 영국은 'mark scheme')
E = copy.deepcopy(B['exam'])
for k in ('names', 'orgs', 'notes', 'abbr', 'full'):
    E.pop(k, None)


def ms(v):  # 아일랜드 'marking scheme' → 영국 'mark scheme'
    if isinstance(v, str):
        return v.replace('Marking scheme', 'Mark scheme').replace('marking scheme', 'mark scheme')
    if isinstance(v, list):
        return [ms(x) for x in v]
    if isinstance(v, dict):
        return {k: ms(x) for k, x in v.items()}
    return v


E = {k: ms(v) for k, v in E.items()}
E.update({
    'home_h1_html': 'GCSE & A-level <b>past papers and mark schemes</b>',
    'home_lead': 'GCSE (General Certificate of Secondary Education) and A-level (GCE Advanced Level) past papers with the official AQA mark schemes — sit the multiple-choice section against the real clock and get it marked instantly — plus UCAS points for A-levels, Highers, the IB, BTECs and T Levels. Papers marked “in preparation” open here once they’ve been checked against the official source.',
    'search_ph': 'Search: A-level, GCSE, AQA…',
    'rows': [['By year', 'years'], ['GCSE & A-level', 'group:vestibular,outro'], ['UCAS points', 'links']],
    'subjects': [],
    'links': [['UCAS points (A-level, Highers)', U('ucas-points-calculator')], ['IB to UCAS points', U('ib-ucas-points-calculator')],
              ['BTEC & T Level UCAS points', U('btec-t-level-ucas-points-calculator')]],
    'result_link': U('ucas-points-calculator'),
    'groups': {'vestibular': 'GCSE & A-level', 'outro': 'GCSE & A-level', 'licenca': 'Other exams', 'servidor': 'Other exams',
               'policia': 'Other exams', 'militar': 'Other exams', 'professor': 'Other exams'},
    'tabs': ['GCSE & A-level', 'All exams'],
    'tabs_all': 'All exams',
    # 사람들이 실제로 치는 짧은 이름: GCSE, A-level, AQA (11+ 는 공식 공개 자료가 없어 넣지 않음)
    'names': {'a-level-physics-aqa-7408': 'A-level Physics (AQA 7408)', 'gcse-grade-boundaries-aqa': 'GCSE grade boundaries (AQA)',
              'a-level-grade-boundaries-aqa': 'A-level grade boundaries (AQA)', 'gcse-english-language-aqa-8700': 'GCSE English Language (AQA 8700)'},
    'orgs': {'a-level-physics-aqa-7408': 'AQA', 'gcse-grade-boundaries-aqa': 'AQA', 'a-level-grade-boundaries-aqa': 'AQA', 'gcse-english-language-aqa-8700': 'AQA'},
    'full': {'a-level-physics-aqa-7408': 'GCE Advanced Level Physics', 'gcse-english-language-aqa-8700': 'General Certificate of Secondary Education'},
    'ban_new': 'New: {exam} {year} mark schemes',
    'ban_sub': 'Official mark schemes for {n} papers',
    'about': 'We link to the past papers and mark schemes published by AQA and check every answer against the official mark scheme before a paper opens here. Most GCSE and A-level questions are written answers, so only the multiple-choice questions are marked automatically; the written questions open in the writing window with the official mark scheme. You can sit a paper with the real time limit — no sign-up.',
    'files_col': 'Papers & mark schemes',
    'list_h1': '{exam} <b>past papers & mark schemes</b> {y0}–{y1}',
    'list_title': '{exam} past papers & mark schemes {y0}–{y1}',
    'list_desc': 'Official {exam} past papers and mark schemes from {org}. Sit the multiple-choice section on an answer sheet with the real time limit and check it against the mark scheme instantly.',
    'chips_days': 'May–June',
    'round_title': '{exam} {year}: mark scheme and answers',
    'round_desc': 'Official {exam} {year} paper with the {org} mark scheme.',
    'round_h1': '{exam} {year} <b>mark scheme & answers</b>',
    'round_lead': '{exam} {year}: official question paper and mark scheme ({org}). ▶ opens an answer sheet with the clock set to the real time limit.',
    'file_gab': 'Mark scheme',
    'file_essay': 'Written answers — see the question paper',
    'gab': 'mark scheme',
    'src': 'Source: {org} — official past papers and mark schemes. The files open from the official website.',
    'faq': [['Where do the answers come from?', 'From the official mark schemes published by {org}. Only the multiple-choice questions, which have one exact answer, are marked automatically.'],
            ['Can I do just one question?', 'Yes. Each question has its own ▶ button, with the clock cut to match.'],
            ['Is the question paper on this site?', 'No. {org} papers are copyright, so we link to the official papers and mark schemes. Keep the question paper open next to you and mark your answers.']],
    'e_open_rubric': 'Official mark scheme',
    'e_self_h': 'Mark it yourself with the official mark scheme',
    'e_self_note': 'Give yourself marks for each part by comparing your answer with the official mark scheme.',
    'e_total': 'Estimated marks',
    't_home_title': 'GCSE & A-level past papers and mark schemes (AQA) | {site}',
    'upcoming': [],  # 공식 날짜 자료 없음 → 숨김
})
# 회차 제목 줄이기 꼬리말 (미국 틀 → 영국 낱말)
E['t_title_s'] = ['{ex} {y} mark scheme & answers', '{ex} {y} mark scheme']
E.update({
    'applied': 'sat on {d}', 'gab': 'answer', 'file_prova': 'Question paper',
    't_title_0': '{ex} {y} mark scheme & answers{secs}', 't_title_1': '{ex} {y} mark scheme & answers ({a})',
    't_title_n': '{ex} {y} mark schemes & answers ({a}, {b})',
    't_desc': '{ex} {y} — {what}. Official question paper and mark scheme ({org}): sit the multiple-choice section on an answer sheet with the real time limit and check it against the mark scheme.',
    't_desc_cads': '', 't_cad_h': ' — mark scheme & answer sheet', 't_ncad': 'Answer sheets: {n}',
    'ban_sub': 'Papers: {n} · official mark scheme · instant marking',
})
D['exam'] = E

# ------------------------------------------------------------------ 검사: 한글·아일랜드 낱말·미국식 철자·다른 나라 주소가 남으면 멈춤
txt = json.dumps({k: v for k, v in D.items() if k != '_note'}, ensure_ascii=False)
assert not re.search(r'[\uac00-\ud7a3]', txt), 'Korean in data'
bad = [w for w in ('Irish', 'Revenue', 'USC', 'PRSI', 'DIRT', 'Citizens Information', 'Leaving Cert', 'Junior Cert', 'Junior Cycle', 'CAO', 'SEC)',
                   'State Examinations', 'marking scheme', 'motor tax', 'Help to Buy', 'Department of Social Protection', '€', 'euro ', 'Euro ',
                   'New Zealand', 'Kiwi', 'NZQA', 'NCEA', 'Inland Revenue', 'GST', 'Calculadora', 'Gabarito', 'provas', 'Mais ▾', 'Todas', '$', 'USD', 'zip code')
       if w in txt]
assert not bad, bad
assert not re.search(r'(?<!Northern )Ireland', txt), 'Ireland (not Northern Ireland)'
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
us = re.findall(r'\b(color\w*|favorite\w*|center\w*|organiz\w+|analyz\w+|amortiz\w+|license\b|program\b|labor\b|apartment\w*|cell ?phone|vacation\w*|zip code|gas station|'
                r'gasoline|math\b|realtor|check out|checking account|license|enroll\w*|catalog\b|traveled|traveling|defense|offense|fulfill\b|install(ment)s?\b|'
                r'paycheck\w*|savings account|401|IRA\b|realty|downtown|sophomore|freshman|senior year|grade school|tire\b|trunk\b)', vtxt, re.I)
assert not us, us
assert not re.search(r'\b(SAT|GPA)\b', vtxt), 'US exam words'
for u in re.findall(r'"(/[a-z]{2,3}/[^"]*)"', txt):
    assert u.startswith('/uk/') or u.startswith('/en/') or u.startswith('/report-error'), u
ART = '/home/claude/_site/assets/art'
if os.path.isdir(ART):
    for ic_ in [c['icon'] for c in D['categories']] + [t['icon'] for t in D['topics']]:
        assert os.path.exists(os.path.join(ART, ic_)), ic_
SITE = '/home/claude/_site/uk'
if os.path.isdir(SITE):  # 지정한 주소가 실제로 있는지
    for u in list(D['overrides']) + list(D['label_names']) + [x for s in D['seasons'] for x in s['items']] + \
            [x for t in D['topics'] for x in t['items']] + [x for f in D['flows'] for x in f['items']] + [l[1] for l in E['links']]:
        p = os.path.join('/home/claude/_site', u.strip('/'))
        assert os.path.exists(p if u.endswith('.html') else os.path.join(p, 'index.html')), u
out = os.path.join(HERE, 'uk.json')
json.dump(D, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, len(txt))
