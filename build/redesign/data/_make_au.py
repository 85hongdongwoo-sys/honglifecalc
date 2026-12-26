"""호주(/au/) 나라 데이터 만들기 (2026-12-24) — 영국 파일(uk.json)을 틀로 읽어 호주 영어(en-AU)로 바꿔 au.json 을 씀.
고칠 때 이 파일을 고쳐 다시 돌리면 됨:  python3 build/redesign/data/_make_au.py
호주 영어: colour·centre·favourite·labour·licence(명사)·kilometre 같은 영국식 철자 + -ise(organise), maths, mobile, program(programme 아님),
superannuation/super, payslip, fortnight, petrol, ute, GP, A$ 표시는 $ (기존 호주 쪽과 같게), 날짜 일/월(24/12, 24/12/2026).
/au/ 194쪽은 모두 호주 내용(en-AU 193쪽, ATAR 선발 순위 1쪽만 lang="en") — 다른 나라 금액·기관 쪽 없음 → 빼는 쪽 0.
금액별 표(salary/·hourly/·mortgage/home-loan-repayments-*) 는 '예시'로.
시험: QCE 외부 평가(QCAA) 객관식 — Biology·Chemistry·Physics·General Maths·Maths Methods·Specialist Maths (CC BY 4.0, ready.json 'rehost'),
HSC Maths Advanced(NESA)는 공식 채점 지침 PDF 를 읽을 수 없어 '준비 중'.
마지막에 한글·영국/캐나다/뉴질랜드/미국 낱말·다른 나라 주소가 남으면 멈춤."""
import copy, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
B = json.load(open(os.path.join(HERE, 'uk.json'), encoding='utf-8'))
D = {}

D.update({
    'cc': 'au', 'lang': 'en-AU', 'country': 'Australia', 'flag': '🇦🇺', 'site_name': 'Hong Life Calculators',
    'year': 2026, 'next_year': 2027, 'num_locale': 'en-AU',
    '_note': '호주 영어(/au/). 만드는 스크립트: data/_make_au.py',
    'cat_dir': 'category', 'exam_dir': 'exams', 'notices_slug': 'updates.html', 'faq_slug': 'faq.html',
    'thousands_sep': ',',
    'bar': ['gw', 'tax', 'save', 'estate', 'money', 'benefits', 'car', 'tools', 'exam'],
    'g12': ['stock', 'health', 'baby', 'math', 'sci', 'tech', 'conv', 'games', 'ai'],
    'en_hubs': {'stock': '/en/money/', 'health': '/en/health/', 'baby': '/en/health/', 'math': '/en/math/', 'sci': '/en/science/',
                'tech': '/en/tech/', 'conv': '/en/convert/', 'games': '/en/sports/', 'ai': '/en/ai/', 'biz': '/en/biz/', 'tools': '/en/home/'},
    # 지시: 왓츠앱 → 페이스북 → 메신저 → X → 링크 복사
    'share': ['whatsapp', 'facebook', 'messenger', 'x', 'copy'],
    'visitors_api': None,
    'news': [],
    'cards': {},
    'medical_cats': ['health', 'baby'],
    'medical_note': 'For information only — not medical advice. Please talk to your GP, pharmacist or midwife, or call healthdirect.',
    'legal_cats': ['gw', 'tax', 'benefits', 'estate', 'save', 'stock', 'money', 'car', 'biz'],
    'legal_note': 'Estimates for planning only — not tax, legal or financial advice. Rules and rates change, so check the ATO, Services Australia or Moneysmart, or talk to a registered tax agent or a licensed financial adviser.',
})

# ------------------------------------------------------------------ 분야 넣기
U = lambda f: '/au/%s.html' % f  # noqa
D['rules'] = [
    ['/au/salary/', 'gw'], ['/au/hourly/', 'gw'], ['/au/redundancy/', 'gw'],
    ['/au/gst/', 'tax'], ['/au/tax-refund/', 'tax'],
    ['/au/benefits/', 'benefits'], ['/au/paid-parental-leave/', 'benefits'],
    ['/au/mortgage/', 'estate'], ['/au/stamp-duty/', 'estate'],
    ['/au/hecs-help/', 'money'],
    ['/au/car-cents-per-km/', 'car'],
    ['/au/exams/', 'exam'],
]
D['example_prefixes'] = ['/au/salary/', '/au/hourly/', '/au/mortgage/home-loan-repayments-']
OV = {
    'gw': ['pay-calculator', 'hourly-to-salary-calculator', 'pay-rise-calculator', 'bonus-tax-calculator', 'annual-leave-calculator',
           'long-service-leave-calculator', 'notice-period-calculator', 'penalty-rates-calculator', 'casual-vs-permanent-calculator',
           'redundancy-pay-calculator'],
    'tax': ['income-tax-calculator', 'tax-refund-calculator', 'tax-cut-1-july-2027', 'capital-gains-tax-calculator',
            'medicare-levy-surcharge-calculator', 'work-from-home-deduction-calculator', 'gst-calculator', 'sole-trader-tax-calculator'],
    'save': ['super-calculator', 'super-guarantee-calculator', 'salary-sacrifice-calculator', 'super-co-contribution-calculator',
             'spouse-super-contribution-calculator', 'division-293-tax-calculator', 'fhss-calculator', 'term-deposit-calculator',
             'savings-goal-calculator', 'emergency-fund-calculator', 'net-worth-calculator'],
    'benefits': ['paid-parental-leave-calculator'],
    'estate': ['mortgage-calculator', 'borrowing-power-calculator', 'stamp-duty-calculator', 'rent-vs-buy-calculator',
               'rental-yield-calculator', 'negative-gearing-calculator', 'main-residence-exemption-calculator'],
    'money': ['hecs-help-repayment-calculator', 'debt-payoff-calculator', '50-30-20-budget-calculator', 'inflation-calculator'],
    'car': ['car-loan-calculator', 'car-cents-per-km-calculator', 'fbt-car-calculator', 'fuel-cost-calculator', 'luxury-car-tax-calculator'],
    'stock': ['compound-interest-calculator'],
    'tools': ['currency-converter', 'public-holidays-2027', 'electricity-cost-calculator', 'aurora-forecast'],
    'exam': ['atar-selection-rank-calculator', 'hsc-atar-aggregate-calculator', 'vce-atar-calculator', 'ib-atar-calculator',
             'university-fees-calculator'],
}
D['overrides'] = {U(f): cid for cid, fs in OV.items() for f in fs}
D['overrides'].update({'/au/benefits/': 'benefits', '/au/salary/': 'gw', '/au/hourly/': 'gw', '/au/mortgage/': 'estate'})
D['exclude'] = []  # 194쪽 모두 호주 내용 — 다른 나라 금액·기관·언어 쪽 없음 (아래 검사에서 다시 확인)

# 카드·목록에 보일 짧은 이름 ('Calculator' 낱말 없이, 사람들이 실제로 치는 짧은 말)
LN = {
    'pay-calculator': 'Take-home pay 2026-27', 'hourly-to-salary-calculator': 'Hourly rate to salary', 'pay-rise-calculator': 'Pay rise after tax',
    'bonus-tax-calculator': 'Tax on a bonus', 'annual-leave-calculator': 'Annual leave & leave loading',
    'long-service-leave-calculator': 'Long service leave by state', 'notice-period-calculator': 'Notice period',
    'penalty-rates-calculator': 'Penalty rates & overtime', 'casual-vs-permanent-calculator': 'Casual or permanent?',
    'redundancy-pay-calculator': 'Redundancy pay',
    'income-tax-calculator': 'Income tax & Medicare levy', 'tax-refund-calculator': 'Tax refund estimate',
    'tax-cut-1-july-2027': 'Tax cut from 1 July 2027', 'capital-gains-tax-calculator': 'Capital gains tax (CGT)',
    'medicare-levy-surcharge-calculator': 'Medicare levy surcharge', 'work-from-home-deduction-calculator': 'Work from home deduction',
    'gst-calculator': 'GST: add or remove 10%', 'sole-trader-tax-calculator': 'Sole trader tax',
    'super-calculator': 'Super balance at retirement', 'super-guarantee-calculator': 'Super guarantee',
    'salary-sacrifice-calculator': 'Salary sacrifice into super', 'super-co-contribution-calculator': 'Super co-contribution',
    'spouse-super-contribution-calculator': 'Spouse super contribution offset', 'division-293-tax-calculator': 'Division 293 tax',
    'fhss-calculator': 'First Home Super Saver (FHSS)', 'term-deposit-calculator': 'Term deposit interest',
    'savings-goal-calculator': 'Savings goal', 'emergency-fund-calculator': 'Emergency fund', 'net-worth-calculator': 'Net worth',
    'paid-parental-leave-calculator': 'Paid Parental Leave',
    'mortgage-calculator': 'Home loan repayments', 'borrowing-power-calculator': 'How much can I borrow?',
    'stamp-duty-calculator': 'Stamp duty by state', 'rent-vs-buy-calculator': 'Rent or buy?', 'rental-yield-calculator': 'Rental yield',
    'negative-gearing-calculator': 'Negative gearing', 'main-residence-exemption-calculator': 'Main residence exemption',
    'hecs-help-repayment-calculator': 'HECS-HELP repayments', 'debt-payoff-calculator': 'Credit card payoff',
    '50-30-20-budget-calculator': '50/30/20 budget', 'inflation-calculator': 'Inflation',
    'car-loan-calculator': 'Car loan repayments', 'car-cents-per-km-calculator': 'Cents per km car claim',
    'fbt-car-calculator': 'Car fringe benefits tax (FBT)', 'fuel-cost-calculator': 'Fuel cost of a trip', 'luxury-car-tax-calculator': 'Luxury car tax',
    'compound-interest-calculator': 'Compound interest',
    'currency-converter': 'Aussie dollar exchange rates', 'public-holidays-2027': 'Public holidays 2027',
    'electricity-cost-calculator': 'Electricity cost', 'aurora-forecast': 'Southern Lights tonight',
    'atar-selection-rank-calculator': 'ATAR selection rank', 'hsc-atar-aggregate-calculator': 'HSC ATAR aggregate',
    'vce-atar-calculator': 'VCE ATAR estimate', 'ib-atar-calculator': 'IB score to ATAR', 'university-fees-calculator': 'Uni fees & HECS-HELP',
}
D['label_names'] = {U(k): v for k, v in LN.items()}
D['label_names'].update({'/au/benefits/': 'Government payments: what can I get?', '/au/salary/': 'Take-home pay by salary',
                         '/au/hourly/': 'Hourly rate after tax', '/au/mortgage/': 'Home loan repayments by amount'})

# 공식 기관 바로가기 — 첫 화면 주소만 (지시: ato.gov.au, servicesaustralia.gov.au, rba.gov.au, abs.gov.au, moneysmart.gov.au, nesa.nsw.edu.au, qcaa.qld.edu.au)
ATO = ['Australian Taxation Office (ATO)', 'https://www.ato.gov.au/']
SA = ['Services Australia', 'https://www.servicesaustralia.gov.au/']
RBA = ['Reserve Bank of Australia (RBA)', 'https://www.rba.gov.au/']
ABS = ['Australian Bureau of Statistics (ABS)', 'https://www.abs.gov.au/']
MS = ['Moneysmart', 'https://moneysmart.gov.au/']
NESA = ['NSW Education Standards Authority (NESA)', 'https://www.nesa.nsw.edu.au/']
QCAA = ['Queensland Curriculum and Assessment Authority (QCAA)', 'https://www.qcaa.qld.edu.au/']

D['folds_default'] = [['Tax', [ATO]], ['Money help', [MS]], ['Statistics', [ABS]]]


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
        'Take-home pay after tax, hourly rate to salary, pay rises, bonuses, annual leave, penalty rates and redundancy pay — 2026-27 rules.',
        'Pay calculators for Australia: work out your take-home pay after income tax and the Medicare levy for 2026-27, turn an hourly rate into a yearly salary, see what a pay rise or a bonus leaves you with, and check annual leave and leave loading, long service leave by state, notice periods, penalty rates and overtime, casual loading and redundancy pay.',
        'take-home pay, leave',
        [['Take-home pay', 'pay-calculator|salary/|hourly'], ['Pay rise & bonus', 'pay-rise|bonus'], ['Leave', 'leave'],
         ['Penalty rates & casual', 'penalty|casual'], ['Leaving a job', 'redundancy|notice']],
        [['By salary', '/salary/\\d'], ['By hourly rate', '/hourly/\\d']],
        [['Tax on your pay', [ATO]], ['Wages data', [ABS]], ['Money help', [MS]]]),
    cat('tax', 'tax-and-ato', 'Tax & ATO', 'local',
        'Income tax and the Medicare levy, your tax refund, capital gains tax, the work from home deduction, GST and sole trader tax.',
        'Tax calculators built on ATO rules: income tax and the Medicare levy for 2026-27 and the tax cut from 1 July 2027, an estimate of your tax refund, capital gains tax with the 50% discount, the Medicare levy surcharge, the work from home fixed-rate deduction, adding or removing 10% GST and what to put aside as a sole trader.',
        'tax refund, GST',
        [['Income tax', 'income-tax|tax-cut|medicare'], ['Tax refund & deductions', 'refund|work-from-home'], ['Capital gains', 'capital-gains'],
         ['GST', 'gst'], ['Sole traders', 'sole-trader']], [],
        [['Income tax', [ATO]], ['GST & business', [ATO]], ['Statistics', [ABS]]]),
    cat('save', 'super-and-savings', 'Super & savings', 'local',
        'Superannuation at retirement, the super guarantee, salary sacrifice, co-contributions, FHSS, term deposits and savings goals.',
        'Super and savings calculators for Australia: project your superannuation balance at retirement, check the super guarantee your employer should pay, see the tax saved by salary sacrificing, the government super co-contribution, the spouse contribution tax offset, Division 293 tax, the First Home Super Saver scheme, term deposit interest, a savings goal, an emergency fund and your net worth.',
        'super, salary sacrifice',
        [['Super', 'super|division-293|salary-sacrifice'], ['First home', 'fhss'], ['Savings', 'term-deposit|savings|emergency'], ['Net worth', 'net-worth']], [],
        [['Super & tax', [ATO]], ['Super & retirement help', [MS]], ['Interest rates', [RBA]]]),
    cat('estate', 'home-loans-and-property', 'Home loans & property', 'local',
        'Home loan repayments, how much you can borrow, stamp duty by state, rent vs buy, rental yield and negative gearing.',
        'Property calculators for Australia: monthly or fortnightly home loan repayments, how much a bank might lend you with the serviceability buffer, stamp duty and first home buyer concessions in every state and territory, whether renting or buying leaves you better off, gross and net rental yield, the tax refund from negative gearing and the main residence exemption if you rented out your home.',
        'home loan, stamp duty',
        [['Home loans', 'mortgage|borrow|home-loan'], ['Stamp duty', 'stamp-duty'], ['Investing in property', 'rental|negative-gearing|main-residence'],
         ['Renting', 'rent-vs']],
        [['By loan amount', '/mortgage/home-loan-repayments-\\d']],
        [['Buying a home', [MS]], ['Interest rates', [RBA]], ['Property & tax', [ATO]]]),
    cat('money', 'debt-hecs-and-budget', 'Debt, HECS & budget', 'local',
        'HECS-HELP repayments, paying off a credit card, a 50/30/20 budget and what inflation does to prices.',
        'Debt and budget calculators: your compulsory HECS-HELP repayment and how long the debt takes to clear, how long a credit card or a loan takes to pay off and how much interest you pay, a simple 50/30/20 split of your take-home pay, and what inflation does to prices and savings over time.',
        'HECS, budget',
        [['HECS-HELP', 'hecs'], ['Debt', 'debt'], ['Budget', 'budget'], ['Inflation', 'inflation']], [],
        [['Money & debt', [MS]], ['HECS-HELP repayments', [ATO]], ['Inflation', [RBA]]]),
    cat('benefits', 'payments-and-parental-leave', 'Payments & parental leave', 'local',
        'Paid Parental Leave and a guide to the main Centrelink payments.',
        'Calculators and guides for government payments in Australia: how much Paid Parental Leave you could get and how to share it between parents, and a guide to the main Centrelink payments with links to Services Australia. Services Australia decides what you actually get.',
        'parental leave, Centrelink',
        [['Paid Parental Leave', 'parental-leave'], ['Centrelink payments', 'benefits/']], [],
        [['Centrelink & Medicare', [SA]], ['Money help', [MS]], ['Statistics', [ABS]]]),
    cat('car', 'cars-and-driving', 'Cars & driving', 'local',
        'Car loan repayments, the ATO cents per km rate, car FBT, the fuel cost of a trip and luxury car tax.',
        'Car calculators for Australia: the repayments on a car loan, a work car claim with the ATO cents per kilometre method or a logbook, the fringe benefits tax on a work car (and the electric car exemption), what petrol or diesel costs for a road trip, and whether luxury car tax applies to the car you’re buying.',
        'car loan, cents per km',
        [['Car loans', 'car-loan'], ['Work car claims & FBT', 'cents-per-km|fbt'], ['Fuel', 'fuel'], ['Luxury car tax', 'luxury']], [],
        [['Car expenses & FBT', [ATO]], ['Car loans', [MS]], ['Statistics', [ABS]]]),
    cat('biz', 'small-business', 'Small business', 'local',
        'Business maths in our full library. Sole trader tax and GST are under Tax & ATO.',
        'Calculators for small businesses are in our full library. For tax as a sole trader and adding or removing GST, see Tax & ATO.',
        'business', [], [],
        [['Business tax & GST', [ATO]], ['Money help', [MS]], ['Statistics', [ABS]]]),
    cat('tools', 'everyday-tools', 'Everyday tools', 'local',
        'Aussie dollar exchange rates, public holidays 2027, electricity costs and the Southern Lights tonight.',
        'Handy tools for everyday life in Australia: convert Australian dollars to US dollars, euros and more, plan your long weekends with the 2027 public holidays in every state, see what an appliance costs to run, and check the chance of seeing the aurora australis tonight.',
        'exchange rate, holidays',
        [['Currency', 'currency'], ['Dates & holidays', 'holiday'], ['Energy', 'electricity'], ['Sky', 'aurora']], [],
        [['Exchange rates', [RBA]], ['Statistics', [ABS]], ['Government services', [SA]]]),
    cat('exam', 'atar-hsc-and-qce', 'ATAR, HSC & QCE', 'local',
        'QCE past papers with the official QCAA marking guides, and ATAR tools: HSC aggregate, VCE, IB and selection rank.',
        'QCE (Queensland Certificate of Education) external assessment past papers with the official QCAA marking guides — General Maths, Maths Methods, Specialist Maths, Biology, Chemistry and Physics — plus ATAR tools: your HSC ATAR aggregate, a VCE ATAR estimate, IB score to ATAR, your selection rank with bonus points, and uni fees with HECS-HELP. Each paper is checked against the official marking guide before it opens here; only multiple-choice questions are marked automatically. HSC Maths Advanced (NESA) is in preparation.',
        'ATAR, QCE, Methods', [], [],
        [['QCE (Queensland)', [QCAA]], ['HSC (NSW)', [NESA]], ['Education statistics', [ABS]]], exam=True),
    cat('stock', 'investing', 'Investing', 'common',
        'Compound interest on a lump sum with monthly contributions.',
        'Investing calculators: see how a starting amount and regular contributions grow with compound interest. Past returns don’t guarantee future returns, and investments can go down as well as up.',
        'compound interest', [], [],
        [['Investing basics', [MS]], ['Interest rates', [RBA]], ['Tax on investments', [ATO]]]),
    cat('health', 'health-and-fitness', 'Health & fitness', 'common', 'BMI, kilojoules, fitness and medicine dose guides.',
        'Health, fitness and wellness calculators. Results are for information only and don’t replace advice from your GP or pharmacist.', 'BMI, kilojoules',
        folds=[['Medicare', [SA]], ['Health statistics', [ABS]], ['Money help', [MS]]]),
    cat('baby', 'pregnancy-and-kids', 'Pregnancy & kids', 'common', 'Due dates, ovulation and growing up.',
        'Calculators for pregnancy and raising children. For Paid Parental Leave and family payments, see Payments & parental leave.', 'due date, ovulation',
        folds=[['Family payments', [SA]], ['Statistics', [ABS]], ['Money help', [MS]]]),
    cat('math', 'maths-and-statistics', 'Maths & statistics', 'common', 'Percentages, fractions, geometry, statistics and more.',
        'Maths and statistics calculators that show each step.', 'percentage, fractions'),
    cat('sci', 'science-and-engineering', 'Science & engineering', 'common', 'Physics, chemistry and engineering formulas.',
        'Physics and chemistry calculators with the formulas shown.', 'Ohm’s law, density'),
    cat('tech', 'it-and-development', 'IT & development', 'common', 'Data sizes, passwords and tools for developers.',
        'Tools for tech work: data sizes, passwords, encoders and more.', 'bytes, password'),
    cat('conv', 'unit-converters', 'Unit converters', 'common', 'Convert length, weight, temperature and more.',
        'Everyday unit converters — kilometres and miles, kilograms and pounds, Celsius and Fahrenheit, kilojoules and calories.', 'km to miles, kJ to cal'),
    cat('games', 'games-and-sports', 'Games & sports', 'common', 'Sports stats, game odds and quick browser games.',
        'Sports and game calculators that run right in your browser.', 'odds, scores'),
    cat('ai', 'ai-and-business', 'AI & business', 'common', 'AI tool costs and numbers for businesses.',
        'Calculators for the cost of AI tools and other business maths.', 'AI cost'),
]
for c in D['categories']:
    c['icon'] = ic.get(c['id'], c['icon'])

# ------------------------------------------------------------------ 첫 화면 묶음 (호주 세금 연도 = 7월 1일~6월 30일)
D['seasons'] = [
    {'months': [12, 1, 2], 'title': 'ATAR results & summer', 'sd': 'What people are checking right now',
     'items': [U('atar-selection-rank-calculator'), U('university-fees-calculator'), U('public-holidays-2027'), U('annual-leave-calculator')]},
    {'months': [3, 4, 5], 'title': 'Before 30 June: super & tax planning', 'sd': 'What people are checking right now',
     'items': [U('salary-sacrifice-calculator'), U('super-co-contribution-calculator'), U('spouse-super-contribution-calculator'), U('tax-cut-1-july-2027')]},
    {'months': [6, 7, 8], 'title': 'Tax time', 'sd': 'What people are checking right now',
     'items': [U('tax-refund-calculator'), U('work-from-home-deduction-calculator'), U('car-cents-per-km-calculator'), U('pay-calculator')]},
    {'months': [9, 10, 11], 'title': 'Spring money check', 'sd': 'What people are checking right now',
     'items': [U('borrowing-power-calculator'), U('stamp-duty-calculator'), U('mortgage-calculator'), U('savings-goal-calculator')]},
]
D['pick'] = None
D['topics'] = [
    {'name': 'Pay & tax', 'icon': 'ic-gw.svg', 'items': [U('pay-calculator'), U('income-tax-calculator'), U('tax-refund-calculator'), U('hourly-to-salary-calculator')]},
    {'name': 'Buying a home', 'icon': 'ic-estate.svg', 'items': [U('borrowing-power-calculator'), U('mortgage-calculator'), U('stamp-duty-calculator'), U('fhss-calculator')]},
    {'name': 'Super', 'icon': 'ic-save.svg', 'items': [U('super-calculator'), U('super-guarantee-calculator'), U('salary-sacrifice-calculator'), U('super-co-contribution-calculator')]},
    {'name': 'Family', 'icon': 'ic-baby.svg', 'items': [U('paid-parental-leave-calculator'), U('spouse-super-contribution-calculator'), U('savings-goal-calculator'), U('50-30-20-budget-calculator')]},
    {'name': 'Uni & ATAR', 'icon': 'ic-exam.svg', 'items': [U('atar-selection-rank-calculator'), U('hsc-atar-aggregate-calculator'), U('university-fees-calculator'), U('hecs-help-repayment-calculator')]},
    {'name': 'Everyday', 'icon': 'ic-tools.svg', 'items': [U('currency-converter'), U('public-holidays-2027'), U('fuel-cost-calculator'), U('electricity-cost-calculator')]},
]
D['flows'] = [
    {'title': 'Your pay', 'items': [U('pay-calculator'), U('super-guarantee-calculator'), U('hourly-to-salary-calculator'), U('50-30-20-budget-calculator')]},
    {'title': 'Tax on your income', 'items': [U('income-tax-calculator'), U('medicare-levy-surcharge-calculator'), U('tax-refund-calculator'), U('tax-cut-1-july-2027')]},
    {'title': 'At work', 'items': [U('penalty-rates-calculator'), U('casual-vs-permanent-calculator'), U('annual-leave-calculator'), U('long-service-leave-calculator')]},
    {'title': 'Leaving a job', 'items': [U('notice-period-calculator'), U('redundancy-pay-calculator'), U('annual-leave-calculator'), U('emergency-fund-calculator')]},
    {'title': 'Buying your first home', 'items': [U('fhss-calculator'), U('borrowing-power-calculator'), U('stamp-duty-calculator'), U('mortgage-calculator')]},
    {'title': 'Investment property', 'items': [U('rental-yield-calculator'), U('negative-gearing-calculator'), U('capital-gains-tax-calculator'), U('main-residence-exemption-calculator')]},
    {'title': 'Growing your super', 'items': [U('super-calculator'), U('salary-sacrifice-calculator'), U('super-co-contribution-calculator'), U('spouse-super-contribution-calculator'), U('division-293-tax-calculator')]},
    {'title': 'Saving', 'items': [U('savings-goal-calculator'), U('term-deposit-calculator'), U('compound-interest-calculator'), U('net-worth-calculator')]},
    {'title': 'Running a car', 'items': [U('car-loan-calculator'), U('fuel-cost-calculator'), U('car-cents-per-km-calculator'), U('fbt-car-calculator')]},
    {'title': 'Uni & ATAR', 'items': [U('hsc-atar-aggregate-calculator'), U('vce-atar-calculator'), U('ib-atar-calculator'), U('atar-selection-rank-calculator'), U('university-fees-calculator'), U('hecs-help-repayment-calculator')]},
    {'title': 'Self-employed', 'items': [U('sole-trader-tax-calculator'), U('gst-calculator'), U('work-from-home-deduction-calculator')]},
]

# ------------------------------------------------------------------ 화면 글자 (영국 틀 → 호주 영어)
S = copy.deepcopy(B['s'])
S.update({
    'search_main_ph': 'Try: tax refund, super',
    'main_h1_html': '<em>Calculators</em> for Australia 2026-27',
    'main_lead': 'Take-home pay, tax refunds, super, home loans, stamp duty, HECS-HELP and ATAR — free, no sign-up, works on your phone.',
    'cnt_exams': 'past papers',
    'mo_f1a': 'Annual salary ($)', 'mo_f1a_v': 90000, 'mo_f1b': 'Tax year from 1 July',
    'mo_f2': 'Every line of the maths shown',
    'uses_default': ['Quick maths on your phone', 'Save it and compare later'],
    'about': 'Calculators built on official Australian rules and rates — ATO tax rates and thresholds, the Medicare levy, the super guarantee, HECS-HELP repayment rates and Services Australia payments, with the source named on each page. The maths runs on your device, and there’s no sign-up.',
    'sec_cat_sd': 'Every category for Australia',
    'share_text': 'Have a look at this calculator:',
    'faq': [
        ['Are the calculators free?', 'Yes. Every calculator is free and there’s no sign-up.'],
        ['Are my numbers sent anywhere?', 'No. The maths runs in your own browser.'],
        ['Where do the rules and rates come from?', 'From the official sources listed on each page — for example the ATO for income tax, the Medicare levy, super, HECS-HELP and GST, Services Australia for Centrelink payments and Paid Parental Leave, state revenue offices for stamp duty, and the RBA and the ABS for interest rates and inflation.'],
        ['Do the calculators cover every state and territory?', 'Where the rules differ, yes — stamp duty, long service leave and public holidays depend on your state or territory, and each page says which ones it covers. Income tax, super and the Medicare levy are the same across Australia.'],
        ['Can I use the result as an official figure?', 'No. Results are estimates for planning, not tax, legal or financial advice. Always check with the ATO, Services Australia, your employer or a licensed adviser.'],
        ['How do I save a calculator?', 'Tap ☆ Save. It shows up under “My saved calculators” on this device.'],
        ['I found a mistake. How do I report it?', 'Use the “Report an error” page linked at the bottom of every page. We fix mistakes as fast as we can.'],
    ],
})
S['share_names'] = dict(S['share_names'], messenger='Messenger')
S['news_tabs'] = dict(S['news_tabs'], dates='Exam dates')
D['s'] = S

# ------------------------------------------------------------------ 시험 글자 (QCE 외부 평가 — 호주는 'marking guide', 'sit')
E = copy.deepcopy(B['exam'])
for k in ('names', 'orgs', 'notes', 'abbr', 'full', 't_title_s'):
    E.pop(k, None)


def mg(v):  # 영국 'mark scheme' → 호주(QCAA) 'marking guide', 'question paper' → 'exam paper'
    if isinstance(v, str):
        for a, b in (('mark schemes', 'marking guides'), ('Mark schemes', 'Marking guides'), ('mark scheme', 'marking guide'),
                     ('Mark scheme', 'Marking guide'), ('question paper', 'exam paper'), ('Question paper', 'Exam paper')):
            v = v.replace(a, b)
        return v
    if isinstance(v, list):
        return [mg(x) for x in v]
    if isinstance(v, dict):
        return {k: mg(x) for k, x in v.items()}
    return v


E = {k: mg(v) for k, v in E.items()}
E.update({
    'home_h1_html': 'QCE past papers & HSC ATAR: <b>Maths Methods, Specialist, sciences</b>',
    'home_lead': 'QCE (Queensland Certificate of Education) external assessment past papers from the QCAA (Queensland Curriculum and Assessment Authority) — General Maths, Maths Methods (Mathematical Methods), Specialist Maths (Specialist Mathematics), Biology, Chemistry and Physics — with the official marking guides: sit the multiple-choice section and get it marked instantly. HSC Maths Advanced (HSC Mathematics Advanced, NESA) is in preparation and opens here once it has been checked against the official marking guidelines. Plus ATAR tools for the HSC, VCE and IB.',
    'search_ph': 'Search: Methods, Specialist, ATAR…',
    'rows': [['By year', 'years'], ['QCE & HSC', 'group:vestibular,outro'], ['ATAR tools', 'links']],
    'subjects': [],
    'links': [['ATAR selection rank', U('atar-selection-rank-calculator')], ['HSC ATAR aggregate', U('hsc-atar-aggregate-calculator')],
              ['VCE ATAR estimate', U('vce-atar-calculator')], ['IB score to ATAR', U('ib-atar-calculator')]],
    'result_link': U('atar-selection-rank-calculator'),
    'groups': {'vestibular': 'QCE & HSC', 'outro': 'QCE & HSC', 'licenca': 'Other exams', 'servidor': 'Other exams',
               'policia': 'Other exams', 'militar': 'Other exams', 'professor': 'Other exams'},
    'tabs': ['QCE & HSC', 'All exams'],
    'tabs_all': 'All exams',
    # 사람들이 실제로 치는 짧은 이름: QCE Methods, Specialist Maths, HSC Maths Advanced
    'names': {'qce-biology': 'QCE Biology', 'qce-chemistry': 'QCE Chemistry', 'qce-physics': 'QCE Physics',
              'qce-general-mathematics': 'QCE General Maths', 'qce-mathematical-methods': 'QCE Maths Methods',
              'qce-specialist-mathematics': 'QCE Specialist Maths', 'hsc-mathematics-advanced': 'HSC Maths Advanced'},
    'orgs': {'qce-biology': 'QCAA', 'qce-chemistry': 'QCAA', 'qce-physics': 'QCAA', 'qce-general-mathematics': 'QCAA',
             'qce-mathematical-methods': 'QCAA', 'qce-specialist-mathematics': 'QCAA', 'hsc-mathematics-advanced': 'NESA'},
    'full': {'qce-biology': 'Queensland Certificate of Education Biology', 'qce-chemistry': 'Queensland Certificate of Education Chemistry',
             'qce-physics': 'Queensland Certificate of Education Physics', 'qce-general-mathematics': 'Queensland Certificate of Education General Mathematics',
             'qce-mathematical-methods': 'Queensland Certificate of Education Mathematical Methods',
             'qce-specialist-mathematics': 'Queensland Certificate of Education Specialist Mathematics',
             'hsc-mathematics-advanced': 'Higher School Certificate Mathematics Advanced'},
    'full_fmt': ' — {full}',
    'ban_new': 'New: {exam} {year} marking guide',
    'about': 'We link to the past papers and marking guides published by the QCAA and check every multiple-choice answer against the official marking guide before a paper opens here. Only the multiple-choice questions, which have one exact answer, are marked automatically; short-response questions open in the writing window with the official marking guide for you to mark yourself. No sign-up.',
    'files_col': 'Papers & marking guides',
    'chips_days': 'October–November',
    'applied': 'sat on {d}',
    'r_annulled_note': 'Questions shown as “not marked” don’t count toward your result.',
    'faq': [['Where do the answers come from?', 'From the official marking guides published by {org}. Only the multiple-choice questions, which have one exact answer, are marked automatically.'],
            ['Can I do just one question?', 'Yes. Each question has its own ▶ button.'],
            ['Is the exam paper on this site?', 'No. The paper opens from the official {org} website. Keep it open next to you and mark your answers on the answer sheet.']],
    't_home_title': 'QCE past papers & marking guides: Maths Methods, Specialist | {site}',
    'upcoming': [],  # 공식 날짜 자료 없음 → 숨김
    'abbr_fmt': '{name}',
})
# '어떻게 채점하나' 글 — 시험 파일의 format.notes_local 이 한국어 메모라 나라 말로 바꿔 보여 줌 (gen_exams 의 exam.notes)
E['notes'] = {
    'qce-biology': 'Paper 1 starts with 20 multiple-choice questions (A–D). They are marked here exactly against the official QCAA marking guide. Short-response questions are marked by you with the official marking guide in the writing window.',
    'qce-chemistry': 'Paper 1 starts with 20 multiple-choice questions (A–D). They are marked here exactly against the official QCAA marking guide. Short-response questions are marked by you with the official marking guide in the writing window.',
    'qce-general-mathematics': 'Paper 1 starts with 15 multiple-choice questions (A–D). They are marked here exactly against the official QCAA marking guide. Short-response questions are marked by you with the official marking guide in the writing window.',
    'qce-mathematical-methods': 'Paper 1 (technology-free) and Paper 2 (technology-active) each start with 10 multiple-choice questions (A–D). They are marked here exactly against the official QCAA marking guide. Short-response questions are marked by you with the official marking guide in the writing window.',
    'qce-physics': 'Paper 1 starts with 20 multiple-choice questions (A–D). They are marked here exactly against the official QCAA marking guide. Short-response questions are marked by you with the official marking guide in the writing window.',
    'qce-specialist-mathematics': 'Paper 1 (technology-free) and Paper 2 (technology-active) each start with 10 multiple-choice questions (A–D). They are marked here exactly against the official QCAA marking guide. Short-response questions are marked by you with the official marking guide in the writing window.',
}
# 시험 시간이 자료에 없어(공식 시간 확인 안 함) 시계 이야기를 뺌, 'essay' → 서술형 'short response'
E.update({
    'essay_tab': 'Short response', 'chips_essay': 'short response', 'e_video': '▶ Videos about these questions',
    'list_desc': 'Official {exam} past papers and marking guides from {org}. Do the multiple-choice section on an online answer sheet and check it against the marking guide instantly.',
    'round_lead': '{exam} {year}: official marking guide ({org}). ▶ opens an answer sheet for the multiple-choice section and marks it the moment you finish.',
    'how_resolver': 'Tap ▶ next to a paper. A new window opens with the answer sheet. Mark your answers; when you finish, they’re checked against the official marking guide.',
    'r_card_hint': 'Mark the answers you chose. Tap again to clear.',
    't_desc': '{ex} {y} — {what}. Official marking guide ({org}): do the multiple-choice section on an online answer sheet and check it against the marking guide instantly.',
})
E['full'] = {k: v.replace('Queensland Certificate of Education ', '').replace('Higher School Certificate ', '') for k, v in E['full'].items()}
E['t_title_s'] = ['{ex} {y} marking guide & answers', '{ex} {y} marking guide']
E['t_title_1'] = '{ex} {y} {a} marking guide & answers'  # 'QCE Biology 2025 Paper 1 marking guide & answers' (영국 틀의 '(paper 1)' 꼴 대신)
E['cad_lower'] = False
D['exam'] = E

# ------------------------------------------------------------------ 검사: 한글·다른 나라 낱말·미국식 철자·다른 나라 주소가 남으면 멈춤
txt = json.dumps({k: v for k, v in D.items() if k != '_note'}, ensure_ascii=False)
assert not re.search(r'[\uac00-\ud7a3]', txt), 'Korean in data'
SKIP = {'id', 'icon', 'slug', 'bar', 'g12', 'rules', 'overrides', 'en_hubs', 'example_prefixes', 'cc', 'lang', 'num_locale', 'cat_dir', 'exam_dir',
        'notices_slug', 'faq_slug', 'solve_slug', 'essay_slug', 'groups_keys', 'groups', 'share'}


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


vtxt = ' | '.join(vis({k: v for k, v in D.items() if k not in ('_note', 'label_names')}) + list(D['label_names'].values()) + list(E['groups'].values()))
# 영국·아일랜드·캐나다·뉴질랜드 낱말
other = re.findall(r'\b(mark schemes?|HMRC|GOV\.UK|National Insurance|NI\b|ISA|bank holidays?|whilst|tax year 20\d\d/\d\d|Highers|A-level|GCSE|AQA|UCAS|'
                   r'Ofqual|NHS|council tax|holiday entitlement|pounds? sterling|£|€|PRSI|USC|Leaving Cert|CRA|RRSP|TFSA|CPP|EI\b|Canada|stat holidays?|'
                   r'answer keys?|KiwiSaver|IRD|NCEA|Inland Revenue|province|cheque book|postcode|question paper|programme)', vtxt, re.I)
assert not other, other
# 미국식 철자·낱말 (호주 영어는 영국식 철자 + -ise)
us = re.findall(r'\b(color\w*|favorite\w*|center\w*|labor\b|neighbor\w*|behavior\w*|honor\w*|defense|offense|catalog\b|traveled|traveling|'
                r'license\b|check out|checking account|zip code|gas station|401\(?k|Social Security|state tax|paycheck\w*|'
                r'realtor|sophomore|freshman|grade school|tire\b|meter\b|liter\b|kilometer\w*|math\b|vacation|apartment|cell ?phone|stroller|'
                r'organiz\w*|realiz\w*|recogniz\w*|analyz\w*|minimiz\w*|maximiz\w*|personaliz\w*|customiz\w*|categoriz\w*|summariz\w*|'
                r'advisor\b|enroll\w*|fulfill\b|gasoline|downtown|faucet|sidewalk|vacation)', vtxt, re.I)
assert not us, us
assert not re.findall(r'\b(IRA|IRS|SAT|GPA|ACT exam)\b', vtxt), 'US acronyms'
for u in re.findall(r'"(/[a-z]{2,3}/[^"]*)"', txt):
    assert u.startswith('/au/') or u.startswith('/en/') or u.startswith('/report-error'), u
for u in re.findall(r'"(https?://[^"]+)"', txt):  # 공식 기관 첫 화면만
    assert re.match(r'https://(www\.ato\.gov\.au|www\.servicesaustralia\.gov\.au|www\.rba\.gov\.au|www\.abs\.gov\.au|moneysmart\.gov\.au|'
                    r'www\.nesa\.nsw\.edu\.au|www\.qcaa\.qld\.edu\.au)/$', u), u
ART = '/home/claude/_site/assets/art'
if os.path.isdir(ART):
    for ic_ in [c['icon'] for c in D['categories']] + [t['icon'] for t in D['topics']]:
        assert os.path.exists(os.path.join(ART, ic_)), ic_
SITE = '/home/claude/_site/au'
if os.path.isdir(SITE):  # 지정한 주소가 실제로 있는지 + 호주 밖 쪽이 없는지
    for u in list(D['overrides']) + list(D['label_names']) + [x for s in D['seasons'] for x in s['items']] + \
            [x for t in D['topics'] for x in t['items']] + [x for f in D['flows'] for x in f['items']] + [l[1] for l in E['links']]:
        p = os.path.join('/home/claude/_site', u.strip('/'))
        assert os.path.exists(p if u.endswith('.html') else os.path.join(p, 'index.html')), u
    main = {os.path.join('/home/claude/_site', u.strip('/')) for u in D['overrides'] if u.endswith('.html')}
    for root, _, fs in os.walk(SITE):
        for f in fs:
            if f.endswith('.html'):
                fp = os.path.join(root, f)
                h = open(fp, encoding='utf-8', errors='ignore').read()
                m = re.search(r'<html[^>]*\blang="([^"]+)"', h[:3000])
                assert m and m.group(1) in ('en-AU', 'en'), (f, m and m.group(1))  # 다른 언어 쪽이 생기면 exclude 에 넣을 것
                body = re.sub(r'<script.*?</script>|<style.*?</style>|<footer.*?</footer>', ' ', h, flags=re.S)
                assert not re.search(r'£|€|₹|KiwiSaver|HMRC|undefined\d', body), fp  # 다른 나라 금액·기관 / 깨진 쪽
                if root == SITE and f != 'index.html':
                    assert fp in main, ('분야 지정 없는 쪽', f)
D['src_sub'] = {U('pay-calculator'): [['Your australian pay inputs', 'Your pay inputs']]}  # 원래 쪽의 소문자 'australian' (보이는 글만)
D['lang_fix'] = {'/au/atar-selection-rank-calculator.html': 'en-AU'}  # 원래 lang="en" 인 한 쪽 (본문 호주 내용)
out = os.path.join(HERE, 'au.json')
json.dump(D, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, len(txt))
