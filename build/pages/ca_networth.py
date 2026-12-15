"""/ca/net-worth-calculator.html (2026-12-15) — Canadian English.

Calculator unchanged (net worth = assets − debts, debt-to-asset ratio = debts ÷ assets); checked: '14,000' parses as 14000,
negative net worth shows as −$…, ratio shows — when assets are 0. Old article line about "monthly compounding" removed.

Official sources, checked 15 December 2026:
- Statistics Canada, The Daily, Survey of Financial Security 2023 (2024-10-29):
  https://www150.statcan.gc.ca/n1/daily-quotidien/241029/dq241029a-eng.htm — median net worth $519,700 (2023);
  under-35 median up 179% from 2019 to $159,100; 55–64 with home + employer pension $1.4 million, renters without
  employer pension $11,900; home, no pension $914,000; pension, no home $359,000; young homeowners $457,100; young
  families with neither $27,000; 39% of families held a mortgage, median mortgage debt for holders $205,000 (2019: $219,500);
  survey sample too small to represent very high wealth.
- Table 1 (same release): https://www150.statcan.gc.ca/n1/daily-quotidien/241029/t001a-eng.htm — medians by age of main
  income earner and family type, 2019 and 2023 (constant 2023 dollars).
- Statistics Canada infographic 11-627-M2024047: https://www150.statcan.gc.ca/n1/pub/11-627-m/11-627-m2024047-eng.htm —
  provincial medians; median values of family homes $500,000, retirement assets $161,800, vehicles $20,000, deposits and other
  financial assets $26,000; vehicle loans $20,000, student loans $14,000, LOC/cards/instalment $9,000.
- Statistics Canada, The Daily, DHEA wealth Q4 2025 (2026-04-13, latest quarter in table 36-10-0661-01 on 2026-12-15):
  https://www150.statcan.gc.ca/n1/daily-quotidien/260413/dq260413a-eng.htm — top 20% held 65.7% of net worth, average $3.5 million;
  bottom 40% held 3.0%, average $81,650; gap 62.7 points; household net worth +5.3% y/y.
- CRA, RRSP withdrawal withholding rates: https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/rrsps-related-plans/making-withdrawals/tax-rates-on-withdrawals.html
  — 10% (5% QC) up to $5,000; 20% (10% QC) $5,000–$15,000; 30% (15% QC) over $15,000; withheld tax may not be enough.
- CRA, TFSA withdrawals: https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/tax-free-savings-account/withdraw.html
  — withdrawn amount added back to room on January 1 of the next year; over-contribution taxed 1% per month.
- CRA, FHSA withdrawals: https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/first-home-savings-account/withdrawals-transfers-out-your-fhsas.html
Not used (not verifiable today on an official page): a statcan figure for "average" (mean) net worth per household from SFS,
percentile thresholds (top 10% / top 1% cut-offs), asset-composition shares, 2026 TFSA/RRSP dollar limits (not needed).
"""
import sys; sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/ca/net-worth-calculator.html'
CHK = '15 December 2026'


def nw(c, i, h, o, mo, l, cc):
    a = c + i + h + o; d = mo + l + cc
    return a, d, a - d, (d / a * 100 if a else None)


def m(x):
    return ('−' if x < 0 else '') + '${:,.0f}'.format(abs(x))


def r(x):
    return '—' if x is None else (f'{x:.1f}'.removesuffix('.0')) + '%'


EX = [
    ('Default numbers above (homeowner with a mortgage)', (14000, 35000, 420000, 7000, 280000, 14000, 2800)),
    ('Renter, 28, saving in a TFSA, car and student loans', (6000, 18000, 0, 12000, 0, 25000, 1500)),
    ('New graduate, no savings yet', (2500, 1000, 0, 4000, 0, 28000, 3200)),
    ('Couple in their 40s, house and HELOC', (20000, 180000, 750000, 25000, 390000, 15000, 0)),
    ('Retired at 70, house paid off, RRIF and TFSA', (40000, 320000, 600000, 15000, 0, 0, 0)),
]
R = [nw(*v) for _, v in EX]
for (n, v), x in zip(EX, R):
    print(n, x)
assert R[0][2] == 179200 and r(R[0][3]) == "62.4%"

ex_rows = [[n, m(a), m(d), m(w), r(q)] for (n, _), (a, d, w, q) in zip(EX, R)]

BOX = ('<p class="hl-ans" style="background:#F3F8FF;border:1px solid #D6E6FD;border-radius:12px;padding:12px 14px;margin:0 0 14px;line-height:1.6">'
       'Your net worth is everything you own minus everything you owe. Statistics Canada\'s latest Survey of Financial Security puts the '
       '<b>median Canadian family at $519,700</b> (2023), ranging from $159,100 when the main earner is under 35 to $873,400 at ages 55 to 64. '
       'With the default numbers in the calculator, $476,000 of assets minus $296,800 of debts leaves $179,200.</p>')

age_tab = table(['Age of main income earner', 'Median net worth 2019', 'Median net worth 2023'], [
    ['Under 35', '$56,400', '$159,100'], ['35 to 44', '$270,800', '$409,300'], ['45 to 54', '$602,000', '$675,800'],
    ['55 to 64', '$797,000', '$873,400'], ['65 and older', '$627,500', '$738,900'], ['All families and unattached persons', '$381,100', '$519,700']])

fam_tab = table(['Family type', 'Median net worth 2023'], [
    ['Senior families (65+)', '$1,109,700'], ['Couples with children under 18', '$645,900'], ['Couples only (non-senior)', '$555,500'],
    ['Seniors living alone', '$475,900'], ['Persons under 65 living alone', '$183,200'], ['One-parent families', '$211,200']])

prov_tab = table(['Province', 'Median net worth 2023'], [
    ['British Columbia', '$773,500'], ['Ontario', '$665,600'], ['Alberta', '$457,100'], ['Prince Edward Island', '$399,800'],
    ['Saskatchewan', '$394,600'], ['Manitoba', '$386,300'], ['Quebec', '$371,000'], ['Nova Scotia', '$354,600'],
    ['Newfoundland and Labrador', '$333,500'], ['New Brunswick', '$286,200']])

w_tab = table(['What goes where', 'Assets (add)', 'Debts (subtract)'], [
    ['Bank and cash', 'Chequing, savings, GICs, HISA', 'Overdraft'],
    ['Registered accounts', 'RRSP, TFSA, FHSA, RESP, RRIF, LIRA', '—'],
    ['Workplace pension', 'Commuted value or DC balance from your statement', '—'],
    ['Home and property', 'What it would sell for today', 'Mortgage balance, HELOC'],
    ['Other', 'Car, cottage, business share', 'Car loan, student loan (OSAP, NSLSC), line of credit, credit cards, tax owing']])

FAQ = [
    ('What is the average net worth in Canada by age?',
     'Statistics Canada reports medians rather than averages for this. In 2023 the median net worth was $159,100 when the main earner was under 35, '
     '$409,300 at 35 to 44, $675,800 at 45 to 54, $873,400 at 55 to 64 and $738,900 at 65 and older. The median for all families was $519,700.'),
    ('What net worth puts you in the top 20% in Canada?',
     'Statistics Canada does not publish an exact cut-off. What it does publish: at the end of 2025 the wealthiest 20% of households held 65.7% of all '
     'household net worth and averaged $3.5 million each. The bottom 40% held 3.0% and averaged $81,650. Those are averages inside each group, not thresholds.'),
    ('Is a net worth of $1 million rich in Canada?',
     'It is well above the 2023 median of $519,700, but not unusual for older homeowners. Senior families had a median of $1,109,700, and families aged 55 to 64 '
     'who owned a home and had an employer pension had a median of $1.4 million. In Vancouver or Toronto a paid-off house alone can get you there.'),
    ('Should I include my house in my net worth?',
     'Yes. Put the price it would realistically sell for as an asset and the mortgage as a debt. Statistics Canada counts the principal residence in its net worth figures, '
     'so if you leave it out you cannot compare yourself with them. Just do not use the asking price of the nicest house on your street.'),
    ('Should I include my RRSP and pension?',
     'Include them, at the balance on your latest statement. Remember the RRSP money is pre-tax: withdrawals are taxed as income, with 10% to 30% held back at source '
     '(5% to 15% federal in Quebec, plus Quebec tax). A $100,000 RRSP is worth less to you than $100,000 in a TFSA.'),
    ('Can my net worth be negative?',
     'Yes, and it is common right after school. A graduate with $7,500 of things and $31,200 of student loans and card debt has a net worth of −$23,700. '
     'The number turns positive as the loans go down, even before savings grow much.'),
    ('What is a good debt-to-asset ratio?',
     'There is no official target. A ratio that falls every year is the good sign. Under 50% means you own more of your stuff than the lenders do. '
     'Above 100% means debts are bigger than assets, so net worth is negative.'),
    ('Do I count my car?',
     'Count it at what it would sell for today, not what you paid, and put the car loan on the debt side. Cars lose value every year, '
     'so a car bought on a loan often adds little or nothing to net worth.'),
    ('Is median net worth the same as average net worth?',
     'No. The median is the family in the middle of the line. The average (mean) is pulled up by a small number of very wealthy households, '
     'so it is much higher. Statistics Canada also notes its survey sample is too small to capture the very richest families well.'),
    ('How often should I calculate my net worth?',
     'Once or twice a year is enough. Many people do it in spring when the RRSP and TFSA statements and their notice of assessment arrive. '
     'Use the same method each time so the change means something.'),
]

SRC = (f'<p class="note">Sources (checked {CHK}): '
       '<a href="https://www150.statcan.gc.ca/n1/daily-quotidien/241029/dq241029a-eng.htm" rel="nofollow">Statistics Canada – The Daily, Survey of Financial Security, 2023</a>; '
       '<a href="https://www150.statcan.gc.ca/n1/daily-quotidien/241029/t001a-eng.htm" rel="nofollow">Table: Total and median net worth by age and family type</a>; '
       '<a href="https://www150.statcan.gc.ca/n1/pub/11-627-m/11-627-m2024047-eng.htm" rel="nofollow">Statistics Canada – The assets, debts and net worth of Canadian families, 2023</a>; '
       '<a href="https://www150.statcan.gc.ca/n1/daily-quotidien/260413/dq260413a-eng.htm" rel="nofollow">Statistics Canada – Distributions of household economic accounts, fourth quarter 2025</a>; '
       '<a href="https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/rrsps-related-plans/making-withdrawals/tax-rates-on-withdrawals.html" rel="nofollow">CRA – Tax rates on RRSP withdrawals</a>; '
       '<a href="https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/tax-free-savings-account/withdraw.html" rel="nofollow">CRA – Withdrawing from a TFSA</a>; '
       '<a href="https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/first-home-savings-account/withdrawals-transfers-out-your-fhsas.html" rel="nofollow">CRA – Withdrawals and transfers out of your FHSAs</a>. '
       'SFS medians are in constant 2023 dollars. All examples are computed with this calculator\'s formula.</p>')

a0, d0, w0, q0 = R[0]; a2, d2, w2, q2 = R[2]; a3, d3, w3, q3 = R[3]; a4, d4, w4, q4 = R[4]; a1, d1, w1, q1 = R[1]

ART = BOX + f'''<h2 id="how">How the calculator works it out</h2>
<p>Take the numbers already in the boxes. You have $14,000 in the bank, $35,000 in investments and pensions, a home worth $420,000 and a car worth $7,000. That is <b>{m(a0)}</b> of assets. Against that sit a $280,000 mortgage, a $14,000 loan and $2,800 on credit cards: {m(d0)} of debts. Subtract one from the other and you get {m(w0)}.</p>
<p>That is all net worth is. Assets are things you own that have a money value. Liabilities, the word banks use for debts, are what you would still have to pay back if you sold everything today.</p>
<p>The calculator also shows a <b>debt-to-asset ratio</b>. It divides debts by assets. Here that is {m(d0)} ÷ {m(a0)} = {r(q0)}, so lenders still have a claim on a bit under two-thirds of what you own, almost all of it the mortgage.</p>
{w_tab}
<p>Use today's values, not what you paid. For a house that means a realistic sale price; recent sales of similar homes in your area are a better guide than the assessment from your municipality or BC Assessment, which is set for property tax. For investments, the market value on your latest statement is fine.</p>

<h2 id="examples">Five Canadian households, worked out</h2>
<p>Every row below was run through the same formula as the calculator. Type the numbers in and you will get the same result.</p>
<div id="ex-table">{table(['Household', 'Assets', 'Debts', 'Net worth', 'Debt-to-asset'], ex_rows)}</div>
<p>The renter in row two has only {m(w1)} even though she saves every month into a TFSA. That is normal at 28. Her student loan and car loan are still large next to her savings. Her net worth will climb faster once the loans are gone, because every payment then goes to her instead of a lender.</p>
<p>Row three is negative: {m(w2)}. The ratio of {r(q2)} looks alarming, but a fresh graduate with OSAP or Canada Student Loans to repay is in exactly this spot. What matters is the direction over the next few years.</p>
<p>The couple in row four look wealthy on paper at {m(w3)}, yet most of that is the house. If prices in their area dropped 10%, their net worth would fall by $75,000 while the mortgage and HELOC stayed the same. The retired couple in row five have no debts at all, so their ratio is {r(q4)} and their net worth equals their assets, {m(w4)}.</p>

<h2 id="canada">How Canadian families compare</h2>
<p>Statistics Canada measures wealth with the Survey of Financial Security (SFS). The most recent one covers 2023. It reports the <b>median</b>: line up every family from poorest to richest and take the one in the middle. That is a fairer comparison than the average, which a few very rich households pull up.</p>
{age_tab}
<p>The jump for people under 35 stands out. Their median rose 179% between 2019 and 2023 to $159,100, helped by home values and savings during the pandemic years. Figures are in 2023 dollars, so inflation is already taken out.</p>
<p>Owning a home and having a workplace pension makes the biggest difference. In 2023, families aged 55 to 64 with both had a median net worth of $1.4 million. Those who rented and had no employer pension had $11,900. Among young families, homeowners had a median of $457,100, while those with neither a home nor a pension had $27,000.</p>
{fam_tab}
<p>Where you live matters too, mostly because of house prices:</p>
{prov_tab}
<p>For the spread between rich and poor, Statistics Canada's quarterly household accounts are more up to date. At the end of 2025 the wealthiest 20% of households held 65.7% of all household net worth, an average of $3.5 million each. The bottom 40% held 3.0%, or $81,650 on average. Overall household net worth was up 5.3% from a year earlier.</p>

<h2 id="home">Your home, the mortgage and a HELOC</h2>
<p>For most Canadian families the house is the biggest asset. The SFS put the median value of a family home at $500,000 in 2023, and 39% of families had a mortgage, with a median balance of $205,000 among those who did.</p>
<p>What you actually own of the house is your home equity: value minus mortgage minus any home equity line of credit (HELOC) secured on it. A HELOC is easy to forget because there is no fixed payment schedule. Put its full balance in "Other loans".</p>
<p>A house is not cash, though. Selling costs real money in realtor commission, legal fees and moving, and in many cities you would need somewhere else to live. Some people keep two numbers: net worth with the home, and net worth without it. The second one shows how much you could actually spend.</p>

<h2 id="registered">RRSP, TFSA, FHSA and pensions: what they are really worth</h2>
<p>The calculator treats every dollar the same. Your tax return does not.</p>
<p>Money in an RRSP or RRIF has never been taxed. When you take it out it is added to your income for the year, and the bank holds back tax at source: 10% on amounts up to $5,000, 20% up to $15,000 and 30% above that. In Quebec the federal rates are 5%, 10% and 15%, and Quebec tax is held back on top. The CRA warns that the amount held back may not cover the tax you owe at your bracket. So a $100,000 RRSP might put noticeably less than $100,000 in your hands.</p>
<p>A TFSA is different. Withdrawals are not taxed, and the amount you take out is added back to your contribution room on January 1 of the next year. Putting it back sooner without room is an over-contribution, which the CRA taxes at 1% a month.</p>
<p>An FHSA sits in between. A qualifying withdrawal to buy your first home is tax-free. A withdrawal that does not qualify is added to your income. A direct transfer to your RRSP keeps the money tax-sheltered.</p>
<p>A fair way to handle this: enter RRSP, RRIF and LIRA balances as shown, then knock a rough tax rate off in your head when you compare them with TFSA money. For a defined benefit pension, use the commuted value if your annual statement shows one. If it does not, leave it out rather than guess, and note it separately.</p>

<h2 id="tips">Mistakes that make the number wrong</h2>
<p>Using the price you paid for a car or furniture. A three-year-old SUV is worth what a dealer would give you, which is far less. Most furniture and electronics are worth so little resale that you can leave them out.</p>
<p>Forgetting small debts. Buy now, pay later plans, a balance on a store card, money owed to the CRA after your return: all of it belongs on the debt side.</p>
<p>Counting the same thing twice. If your house value already includes a basement suite, do not add the suite again as "other assets".</p>
<p>Mixing up couples. Do it for the household or for one person, not half and half. Statistics Canada's figures are per family, so compare a household number with them.</p>
<p>Comparing yourself with your friends instead of your own last year. The useful question is whether your net worth went up since last spring, and why.</p>

<h2 id="faq" style="margin-top:22px">Questions people ask about net worth in Canada</h2>''' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + SRC

TITLE = 'Net Worth Calculator Canada 2026 – Compare by Age (StatCan)'
DESC = ('Add up assets minus debts and see your net worth and debt-to-asset ratio. Compare with Statistics Canada medians by age, '
        'family type and province ($519,700 overall).')

if __name__ == '__main__':
    print(len(TITLE), len(DESC))
    out = build(P, TITLE, DESC, ART, FAQ)
    add_top(out, [('By', 'Hong Life Calculators'), ('Checked', CHK), ('Sources', 'Statistics Canada, Canada Revenue Agency')],
            [('form', 'Calculator'), ('how', 'How it works'), ('examples', 'Worked examples'), ('canada', 'Canada by age, family, province'),
             ('home', 'Home and HELOC'), ('registered', 'RRSP, TFSA, FHSA, pensions'), ('tips', 'Common mistakes'), ('faq', 'FAQ')],
            'On this page', views=('#ex-table', 'en'))
    print(out)
