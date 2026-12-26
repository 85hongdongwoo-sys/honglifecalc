"""/us/debt-to-income-calculator.html (2026-12-15) — US English, debt-to-income (DTI) ratio.

Calculator (input ids inc, h, d kept):
- Result now shows total-debt ceilings at 36 %, 43 % and 50 % and the housing payment at 31 % (FHA front-end),
  instead of only one "43 %" row (the CFPB removed the 43 % DTI cap from the General QM rule; 43 % stays as FHA's standard
  manual ratio). Verdict wording matched to the verified program limits. Empty income shows a prompt instead of a blank dash.

Official sources, checked 15 Dec 2026:
- CFPB, "What is a debt-to-income ratio?" (last reviewed Nov 9, 2026): DTI = all monthly debt payments ÷ gross monthly income;
  example $1,500 + $100 + $400 = $2,000 on $6,000 income = 33 %. "Different loan products and lenders will have different DTI limits."
  https://www.consumerfinance.gov/ask-cfpb/what-is-a-debt-to-income-ratio-why-is-the-43-debt-to-income-ratio-important-en-1791/
- CFPB, General QM Loan Definition final rule: removes the 43 % DTI limit and replaces it with price-based thresholds.
  https://www.consumerfinance.gov/rules-policy/final-rules/qualified-mortgage-definition-under-truth-lending-act-regulation-z-general-qm-loan-definition/
- Fannie Mae Selling Guide B3-6-02 (04/02/2025): manual underwriting max 36 % of stable monthly income, up to 45 % with
  credit score and reserve requirements of the Eligibility Matrix; DU max 50 %. Monthly obligations: housing payment (PITIA),
  installment debts > 10 months (shorter if significant), revolving debts, lease payments regardless of expiration,
  alimony/child support > 10 months, other recurring obligations, net rental loss.
  https://selling-guide.fanniemae.com/sel/b3-6-02/debt-income-ratios
- HUD Mortgagee Letter 2026-11 (Oct 8, 2026) reproducing HB 4000.1 manual underwriting matrix: 31/43 (none; MDCS 500–579 or no
  score capped at 31/43; Energy Efficient Homes 33/45), 37/47 (one comp. factor), 40/40 (no discretionary debt), 40/50 (two comp. factors);
  MDCS < 500 not eligible; 500–579 max LTV 90 %. https://www.hud.gov/sites/default/files/hudclips/documents/2026-11hsgml.pdf
- 38 CFR 36.4340 (VA; eCFR up to date as of 7/16/2026): DTI standard 41 % or less; rounded to nearest two digits (35.6 → 36);
  above 41 % with residual income ≥ 20 % over guideline → no second-level review/justification needed.
  https://www.ecfr.gov/current/title-38/chapter-I/part-36/subpart-B/section-36.4340
- 7 CFR 3555.151(h) (USDA guaranteed): PITI ≤ 29 %, total debt ≤ 41 % of repayment income; may exceed with compensating factors.
  https://www.law.cornell.edu/cfr/text/7/3555.151
Not used (not verified today): Freddie Mac limits, Fannie Eligibility Matrix credit-score/reserve figures for 45 %, student-loan
payment rules, VA residual income tables, QM APR-over-APOR thresholds (eCFR page could not be opened).
"""
import sys; sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/us/debt-to-income-calculator.html'
CHK = 'December 15, 2026'

calc = r'''function calc(){const m=num('inc'),h=num('h'),d=num('d');if(m<=0)return big('Back-end DTI','—','Enter your gross monthly income');const fe=h/m,be=(h+d)/m;
 const v=be<=.36?'Comfortable for most mortgage programs':be<=.43?'Workable for many loans – lenders look closer':be<=.50?'Upper end – needs automated approval or strong compensating factors':'Above the 50% ceiling of most programs';
 return big('Back-end DTI',pc(be),v)+kv([['Front-end (housing only)',pc(fe),'t'],['Back-end (all debts)',pc(be),'t'],['All debts allowed at 36%',usd(.36*m,0)],['All debts allowed at 43%',usd(.43*m,0)],['All debts allowed at 50%',usd(.50*m,0)],['Housing payment at 31% (FHA front-end)',usd(.31*m,0)],['Room left at 43%',usd(.43*m-h-d,0)]])}'''


def u(x, d=0):
    return ('−' if x < 0 else '') + '$' + f'{abs(x):,.{d}f}'


def p(x):
    return f'{x * 100:.1f}%'


def dti(m, h, d):
    return h / m, (h + d) / m


EX = [  # label, income, housing, other debts, note
    ('Default numbers above', 8000, 2100, 650),
    ('CFPB example', 6000, 1500, 500),
    ('Renter with a car payment', 5000, 1500, 450),
    ('New PITI + student loan + car', 10000, 3200, 1300),
    ('Tight budget', 4200, 1350, 900),
    ('Two incomes, low debt', 12500, 3400, 500),
]
rows = []
for lab, m, h, d in EX:
    fe, be = dti(m, h, d)
    rows.append([lab, u(m), u(h), u(d), p(fe), p(be), u(.43 * m - h - d)])
    print(lab, round(fe * 100, 2), round(be * 100, 2), .43 * m - h - d)

fA, bA = dti(8000, 2100, 650)
yr65 = 65000 / 12
hr25 = 25 * 40 * 52 / 12
# max housing at limits for $7,000 income with $500 other debts
mh = {k: k * 7000 - 500 for k in (.36, .41, .43, .50)}
# VA rounding example
va_m, va_h, va_d = 7400, 2280, 755
va = (va_h + va_d) / va_m
# paying off a $380 car loan
pay_before = dti(9000, 2700, 1180)[1]
pay_after = dti(9000, 2700, 800)[1]
print(fA, bA, yr65, hr25, mh, va, pay_before, pay_after)

lim = table(['Program', 'Housing ratio', 'Total DTI', 'Where it comes from'], [
    ['Fannie Mae conventional, manual underwriting', '—', '36%, up to 45% with credit score and reserves', 'Selling Guide B3-6-02'],
    ['Fannie Mae conventional, Desktop Underwriter (DU)', '—', '50% maximum', 'Selling Guide B3-6-02'],
    ['FHA, manual underwriting, no compensating factors', '31%', '43%', 'HUD Handbook 4000.1'],
    ['FHA, manual, one compensating factor', '37%', '47%', 'HUD Handbook 4000.1'],
    ['FHA, manual, no discretionary debt', '40%', '40%', 'HUD Handbook 4000.1'],
    ['FHA, manual, two compensating factors', '40%', '50%', 'HUD Handbook 4000.1'],
    ['VA', '—', '41% standard; higher allowed with justification', '38 CFR 36.4340'],
    ['USDA guaranteed', '29% (PITI)', '41%', '7 CFR 3555.151'],
])

BOX = ('<p class="hl-ans" style="background:#F3F8FF;border:1px solid #D6E6FD;border-radius:12px;padding:12px 14px;margin:0 0 14px;line-height:1.6">'
       'Debt-to-income ratio = all monthly debt payments ÷ gross monthly income. $2,100 housing plus $650 of other debts on $8,000 a month is '
       f'<b>{p(bA)}</b>. Common 2026 ceilings: Fannie Mae 36% manual (up to 45%) and 50% through DU, FHA 31/43 standard up to 40/50, '
       'VA 41%, USDA 29/41. The CFPB dropped the old 43% cap from its General QM rule.</p>')

FAQ = [
    ('How do I calculate my debt-to-income ratio?',
     f'Add up the monthly payments on your debts, including the new or current housing payment, and divide by your gross monthly income (before tax). '
     f'The CFPB\'s own example: $1,500 mortgage + $100 car + $400 other debts = $2,000, divided by $6,000 income = 33%.'),
    ('What is a good debt-to-income ratio for a mortgage?',
     'Under 36% leaves room in almost every program: it is Fannie Mae\'s base limit for manually underwritten loans. Between 36% and 43% many loans still work. '
     'Above 43% you are relying on automated approval, compensating factors or a program that allows more, and 50% is the top for most.'),
    ('Is 43% still the maximum DTI?',
     'Not as a federal rule. The CFPB removed the 43% DTI limit from the General Qualified Mortgage definition and replaced it with price-based thresholds. '
     '43% is still FHA\'s standard total ratio for manual underwriting, which is why the number keeps showing up.'),
    ('What DTI do I need for an FHA loan?',
     'For a manually underwritten FHA loan the standard is 31% housing and 43% total. With one compensating factor (cash reserves, a small payment increase, or residual income) it can be 37/47; '
     'with two it can be 40/50. A borrower with no discretionary debt can go to 40/40. With a credit score from 500 to 579, or no score, the limit stays at 31/43.'),
    ('What is the DTI limit for a VA loan?',
     'The VA rule in 38 CFR 36.4340 sets 41% as the standard. A higher ratio is possible: if residual income beats the VA guideline by at least 20%, the lender does not need a second-level review to justify it. '
     'VA rounds the ratio to whole percent, so 35.6% counts as 36%.'),
    ('Does rent count in debt-to-income?',
     'When you apply for a mortgage, the lender uses the new house payment, not your current rent, because the rent stops. For a car loan or credit card, '
     'lenders usually do look at your rent as your housing cost. Use whichever payment you will actually have.'),
    ('Do utilities, phone bills or groceries count as debt?',
     'No. DTI counts debts and debt-like obligations: housing (principal, interest, taxes, insurance, HOA), installment loans, credit-card minimums, leases, alimony and child support. '
     'Utilities, phone, streaming, groceries and car insurance are living costs, not debts, even though they matter for your budget.'),
    ('Should I use gross or net income?',
     'Gross: what you earn before taxes and payroll deductions. That is how the CFPB defines it and how lenders calculate it. Because taxes are not taken out, a 43% DTI feels tighter in real life than the number suggests.'),
    ('What if I pay off a car loan before applying?',
     f'The payment drops out of the calculation. On $9,000 of monthly income with $2,700 housing, removing a $380 car payment moves the back-end ratio from {p(pay_before)} to {p(pay_after)}. '
     'Fannie Mae also lets lenders leave out installment debts with ten or fewer payments left, unless the payment is large enough to strain your budget.'),
    ('Do student loans in deferment count?',
     'Usually yes, in some form. Each program has its own rule for what payment to use when the reported payment is zero. Ask your loan officer which payment they will count before you run the numbers here.'),
]

SRC = (f'<p class="note">Sources (checked {CHK}): '
       '<a href="https://www.consumerfinance.gov/ask-cfpb/what-is-a-debt-to-income-ratio-why-is-the-43-debt-to-income-ratio-important-en-1791/" rel="nofollow">CFPB – What is a debt-to-income ratio?</a>; '
       '<a href="https://www.consumerfinance.gov/rules-policy/final-rules/qualified-mortgage-definition-under-truth-lending-act-regulation-z-general-qm-loan-definition/" rel="nofollow">CFPB – General QM loan definition final rule</a>; '
       '<a href="https://selling-guide.fanniemae.com/sel/b3-6-02/debt-income-ratios" rel="nofollow">Fannie Mae Selling Guide B3-6-02</a>; '
       '<a href="https://www.hud.gov/sites/default/files/hudclips/documents/2026-11hsgml.pdf" rel="nofollow">HUD Mortgagee Letter 2026-11 (Handbook 4000.1 ratio matrix)</a>; '
       '<a href="https://www.ecfr.gov/current/title-38/chapter-I/part-36/subpart-B/section-36.4340" rel="nofollow">38 CFR 36.4340 (VA)</a>; '
       '<a href="https://www.law.cornell.edu/cfr/text/7/3555.151" rel="nofollow">7 CFR 3555.151 (USDA)</a>. '
       'Examples are calculated with the formula of this calculator. Lenders make the final call; this is not lending advice.</p>')

ART = BOX + f'''<h2 id="how">How the DTI calculator works</h2>
<p>Take the payments you owe every month and divide them by what you earn every month before tax. That's it. The result is your debt-to-income ratio, or DTI, and almost every mortgage lender in the country checks it.</p>
<p>With the starting numbers in the form: $8,000 gross monthly income, a $2,100 housing payment and $650 in other minimum payments. Housing alone is $2,100 ÷ $8,000 = {p(fA)}. Everything together is $2,750 ÷ $8,000 = <b>{p(bA)}</b>.</p>
<p>Those two numbers have names you will hear from loan officers. The <b>front-end ratio</b> is housing only. The <b>back-end ratio</b> is housing plus every other debt. When people just say "DTI", they mean the back-end one.</p>
<p>"Housing payment" for a mortgage means the full monthly bill: principal and interest, property tax, homeowners insurance, and HOA dues if you have them. Lenders call that PITI, or PITIA with the association dues. If you are still shopping, put in the payment on the house you want, not your current rent.</p>

<h2 id="limits">DTI limits by loan type in 2026</h2>
<p>There is no single legal maximum. Each program writes its own rule, and the lender can be stricter. These are the published limits we checked today:</p>
{lim}
<p>Two of these deserve a closer look. Fannie Mae's 50% applies to loans that go through its automated system, Desktop Underwriter. If the file is underwritten by hand, the limit is 36%, and it can stretch to 45% only when the credit score and cash reserves meet Fannie's eligibility matrix.</p>
<p>FHA works the other way around: the automated system usually decides, and the ratios in the table are what applies when a loan gets downgraded to manual underwriting. The steps up from 31/43 are tied to "compensating factors" such as verified cash reserves, a new payment that is not much higher than what you pay now, extra income that doesn't count as effective income, or healthy residual income. A credit score between 500 and 579, or no score at all, caps a manual FHA loan at 31/43.</p>

<h2 id="examples">Worked examples</h2>
<p>All six rows use the same math as the calculator. The last column shows how much more monthly debt would fit before you hit 43%; a minus sign means you are already over it.</p>
<div id="ex-table">{table(['Situation', 'Gross monthly income', 'Housing', 'Other debts', 'Front-end', 'Back-end', 'Room left at 43%'], rows)}</div>
<p>The renter in row three is a good example of how fast a car payment adds up. Rent alone is 30% of income, which looks fine. Add $450 for a car and a card minimum and the back-end ratio is 39%. Still workable, but there is not much space for a bigger house payment.</p>
<p>Row four is a typical first-time buyer story. $10,000 a month sounds like a lot, but a $3,200 house payment plus a student loan, a car note and a couple of cards lands at {p(dti(10000, 3200, 1300)[1])}. That is fine for a Fannie Mae loan approved through DU, and over FHA's 43% without compensating factors.</p>
<p>Row five is the one to take seriously. At {p(dti(4200, 1350, 900)[1])}, it is over the 50% ceiling of nearly every program. Lowering the house price helps less than you might think here; the $900 of other debt is the real problem.</p>

<h2 id="income">Which income to put in</h2>
<p>Use gross monthly income: your pay before federal and state tax, Social Security, Medicare and 401(k) contributions come out. The CFPB defines DTI that way, and that is the figure a lender will build from your pay stubs, W-2s and tax returns.</p>
<p>If you know your salary, divide by 12. $65,000 a year is {u(yr65, 2)} a month. If you are paid by the hour, multiply hourly pay by hours per week, by 52, and divide by 12: $25 × 40 × 52 ÷ 12 = {u(hr25, 2)}.</p>
<p>Lenders only count income they expect to continue. Overtime, bonuses and side income usually need a track record before they count fully. Self-employed borrowers are generally judged on the income after business expenses on their tax return, which is often lower than people expect. If in doubt, put in only your steady base pay. A ratio that works on base pay is a ratio you can trust.</p>

<h2 id="debts">What counts as debt and what doesn't</h2>
<p>Fannie Mae's Selling Guide spells out what goes into the monthly obligations. In plain words:</p>
<ul><li>the housing payment on the home you will live in, including taxes, insurance and HOA dues</li>
<li>car loans, student loans, personal loans and other installment debts with more than ten payments left</li>
<li>the minimum payment on each credit card and line of credit, even if you pay the balance in full</li>
<li>lease payments, such as a car lease, no matter how soon the lease ends</li>
<li>alimony, child support or separate maintenance that runs for more than ten more months</li>
<li>payments on other properties you own, and any net loss from a rental</li></ul>
<p>What doesn't count: utilities, cell phone, internet, groceries, car insurance, gym memberships, childcare, streaming. They are real costs, and a budget has to cover them, but they are not debts in the DTI sense.</p>
<p>A small trap with credit cards: lenders generally use the minimum payment on your credit report, not what you actually pay. A card you pay off every month can still add $35 or $50 to your DTI if it shows a balance on the statement date. Paying the card before the statement closes keeps that number low.</p>

<h2 id="reverse">How big a house payment fits?</h2>
<p>You can run the calculator backward. Take your income, multiply by the limit you are aiming for, and subtract the debts you already have. What remains is the largest housing payment that keeps you inside that limit.</p>
<p>For someone earning $7,000 a month with $500 of other debts:</p>
{table(['Target DTI', 'All debts allowed', 'Minus other debts', 'Max housing payment'], [[f'{int(k * 100)}%', u(k * 7000), u(500), u(v)] for k, v in mh.items()])}
<p>For a USDA loan, check the housing ratio too: 29% of $7,000 is {u(.29 * 7000)}. For a standard manual FHA loan it is 31%, or {u(.31 * 7000)}. Whichever is lower is the real cap.</p>
<p>A plain opinion: just because a lender will approve 45% or 50% doesn't mean your budget will like it. Gross income is before taxes, so at 50% of gross a large part of your take-home pay is gone before groceries. Many households feel comfortable somewhere in the low-to-mid 30s.</p>

<h2 id="va">VA, USDA and the "residual income" idea</h2>
<p>VA loans use 41% as the standard. The rule in 38 CFR 36.4340 also says to round the ratio to whole percent, so 35.6% counts as 36%. Example: {u(va_m)} a month, {u(va_h)} housing and {u(va_d)} other debts gives {va * 100:.1f}%, which VA treats as {round(va * 100)}%.</p>
<p>Going over 41% doesn't automatically end a VA application. VA also looks at residual income: what is left each month after taxes, housing, debts and an allowance for living costs, measured against VA's guideline amounts. If residual income beats that guideline by at least 20%, the lender can approve a higher ratio without a second-level review.</p>
<p>USDA guaranteed loans check two things: the PITI payment should not exceed 29% of repayment income, and all debts together should not exceed 41%. The regulation allows higher ratios when there are compensating factors.</p>

<h2 id="lower">Ways to bring your DTI down</h2>
<p>There are only two levers: smaller payments or more counted income. A few that actually move the number:</p>
<p>Pay off small balances completely. A $1,200 card balance with a $40 minimum is worth paying off before you apply. Spreading the same cash across several cards lowers no payment to zero.</p>
<p>Look at installment loans close to the end. Fannie Mae lets lenders leave out installment debts with ten or fewer payments remaining, unless the payment is big enough to matter. On a loan with eleven payments left, one extra payment can make a difference.</p>
<p>Don't open new credit before closing. A new car loan or furniture financing between pre-approval and closing raises your DTI and can sink an approval that was already done.</p>
<p>Add a co-borrower's income only if you also add their debts. A spouse with $4,000 income and a $600 car payment helps; a co-borrower with no income but a big student loan makes things worse.</p>

<h2 id="faq" style="margin-top:22px">Debt-to-income questions</h2>''' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + SRC

TITLE = 'Debt-to-Income Ratio Calculator 2026 – FHA, VA, USDA, Fannie Mae'
DESC = ('Work out your front-end and back-end DTI and see how it compares with 2026 limits: Fannie Mae 36–50%, FHA 31/43 to 40/50, '
        'VA 41%, USDA 29/41.')

if __name__ == '__main__':
    print(len(TITLE), len(DESC))
    out = build(P, TITLE, DESC, ART, FAQ, calc=calc)
    add_top(out, [('By', 'Hong Life Calculators'), ('Checked', CHK), ('Sources', 'CFPB, Fannie Mae, HUD, VA (eCFR), USDA (CFR)')],
            [('form', 'Calculator'), ('how', 'How it works'), ('limits', 'Limits by loan type'), ('examples', 'Worked examples'),
             ('income', 'Which income to use'), ('debts', 'What counts as debt'), ('reverse', 'Max house payment'),
             ('va', 'VA, USDA, residual income'), ('lower', 'Lowering your DTI'), ('faq', 'FAQ')],
            'On this page', views=None)
    print(out)
