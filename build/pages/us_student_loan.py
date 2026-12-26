"""/us/student-loan-calculator.html (2026-12-16) — US English, federal student loan payment / payoff.

Calculator (input ids b, r, y, x kept; agi, dep added):
- Default rate 6.39 % (2025-26) -> 6.52 % (undergraduate Direct Loans first disbursed 7/1/2026–6/30/2027).
- Result now also shows total paid, the Tiered Standard term that matches the balance (new loans from 7/1/2026),
  and an optional RAP (Repayment Assistance Plan) payment estimate from AGI and dependents.

Official sources, checked 16 Dec 2026:
- FSA Partner Connect, GENERAL-26-33 (June 4, 2026): Direct Loans first disbursed 7/1/2026–6/30/2027:
  undergraduate 6.52 %, graduate/professional unsubsidized 8.07 %, PLUS 9.07 %; 10-year Treasury 4.468 % (May 12, 2026 auction);
  add-ons 2.05 / 3.60 / 4.60; caps 8.25 / 9.50 / 10.50 %.
  https://fsapartners.ed.gov/knowledge-center/library/electronic-announcements/2026-06-04/interest-rates-federal-direct-loans-first-disbursed-between-july-1-2026-and-june-30-2027
- U.S. Department of Education fact sheet (last reviewed June 11, 2026): RAP 1–10 % of income, −$50 per dependent, unpaid interest
  waived for on-time payers, principal match up to $50, discharge after 360 qualifying payments; Tiered Standard 10/15/20/25 years;
  example $30,000: $341 (10-yr) -> $262 (15-yr); borrowers in phased-out plans have until July 1, 2028.
  https://www.ed.gov/about/news/press-release/fact-sheet-trump-administration-simplifying-student-loan-repayment
- Edfinancial (federal loan servicer, studentaid.gov): RAP table — AGI ≤ $10,000: $120/yr; $10,001–$100,000: 1 %…9 % by $10,000 band;
  > $100,000: 10 %; ÷12; −$50 per dependent; minimum $10/month; forgiveness after 30 years (may be taxable); Parent PLUS not eligible.
  Tiered Standard (Direct Loans first disbursed on/after 7/1/2026): < $25k 10 yrs; $25k–<$50k 15; $50k–<$100k 20; ≥ $100k 25;
  not PSLF-qualifying. https://edfinancial.studentaid.gov/income-driven-repaymentinformation-center/rap ,
  https://edfinancial.studentaid.gov/lower-payment-options
- MOHELA (federal servicer): daily interest = balance × rate ÷ 365.25; payments go to interest first, then principal; extra goes to
  accrued interest first, then principal. https://mohela.studentaid.gov/DL/resourceCenter/StudentLoanInterest.aspx
- CFPB (reviewed Mar 27, 2024): Direct Sub/Unsub six-month grace period; Parent PLUS no grace period; interest grows during grace for
  most loans. https://www.consumerfinance.gov/ask-cfpb/when-and-how-do-i-start-paying-my-student-loans-en-585/
- IRS Topic 456 (Sept 24, 2026): deduct lesser of $2,500 or interest paid; not MFS; not if claimed as dependent; 1098-E at $600+.
  IRS Pub 970 (2025): phase-out MAGI $85,000–$100,000 (single/HOH/QSS), $170,000–$200,000 (MFJ).
  https://www.irs.gov/taxtopics/tc456 , https://www.irs.gov/publications/p970
Left out (not verified today): 2026 phase-out amounts for the interest deduction; origination fee %; new annual/aggregate loan limits.
"""
import sys; sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/us/student-loan-calculator.html'
CHK = 'December 16, 2026'

form = ('<form class="card" id="form" onsubmit="return false"><h2>Your numbers</h2>'
        '<label class="f"><span>Loan balance</span><div class="money"><input id="b" inputmode="decimal" value="35,000"></div></label>'
        '<label class="f"><span>Interest rate (%)</span><input id="r" inputmode="decimal" value="6.52"></label>'
        '<label class="f"><span>Term (years)</span><input id="y" inputmode="decimal" value="10"></label>'
        '<label class="f"><span>Extra monthly payment</span><div class="money"><input id="x" inputmode="decimal" value="100"></div></label>'
        '<label class="f"><span>Adjusted gross income for RAP estimate (optional)</span><div class="money"><input id="agi" inputmode="decimal" value="" placeholder="e.g. 55,000"></div></label>'
        '<label class="f"><span>Dependents on your tax return</span><input id="dep" inputmode="decimal" value="0"></label></form>')

calc = r'''function calc(){const B=num('b'),i=num('r')/1200,n=Math.round(num('y')*12),x=Math.max(0,num('x'));if(B<=0||n<=0)return big('Monthly payment',usd(0),'Enter a balance and a term');
 const p=i?B*i/(1-Math.pow(1+i,-n)):B/n,[m1,i1]=sim(B,i,p),[m2,i2]=sim(B,i,p+x);
 const tier=B<25000?10:B<50000?15:B<100000?20:25;
 const rows=[['Total paid',usd(B+i1,0)],['Standard payoff',m1+' months']];
 if(x>0)rows.push(['With +'+usd(x,0)+'/month',m2+' months','t'],['Interest saved',usd(i1-i2,0),'pos'],['Time saved',(m1-m2)+' months','pos']);
 rows.push(['Tiered Standard term for this balance (new loans from July 1, 2026)',tier+' years']);
 const ae=$('agi'),ag=ae&&String(ae.value).trim()!==''?num('agi'):null;
 if(ag!==null){const d=Math.max(0,Math.floor(num('dep'))),pct=ag<=10000?0:ag>100000?.10:Math.ceil((ag-10000)/10000)/100,base=ag<=10000?120:ag*pct;
  const rap=Math.max(10,base/12-50*d);rows.push(['RAP estimate'+(ag>10000?' ('+(pct*100).toFixed(0)+'% of AGI'+(d?', −$50 × '+d:'')+')':''),usd2(rap)+'/month','t'])}
 return big('Monthly payment',usd2(p),'Total interest '+usd(i1,0))+kv(rows)}'''


def pay(B, r, y):
    i = r / 1200; n = round(y * 12)
    return B * i / (1 - (1 + i) ** -n) if i else B / n


def sim(B, i, p):
    b = B; m = 0; it = 0
    while b > 0.005 and m < 1200:
        ii = b * i; it += ii; b = b + ii - p; m += 1
    return m, it


def full(B, r, y, x=0):
    i = r / 1200; p = pay(B, r, y)
    m1, i1 = sim(B, i, p); m2, i2 = sim(B, i, p + x)
    return p, m1, i1, m2, i2


def rap(agi, d=0):
    if agi <= 10000:
        base = 120; pct = 0
    elif agi > 100000:
        pct = .10; base = agi * pct
    else:
        import math
        pct = math.ceil((agi - 10000) / 10000) / 100; base = agi * pct
    return max(10, base / 12 - 50 * d), pct


def tier(B):
    return 10 if B < 25000 else 15 if B < 50000 else 20 if B < 100000 else 25


u = lambda v: '${:,.0f}'.format(v)
u2 = lambda v: '${:,.2f}'.format(v)

D = full(35000, 6.52, 10, 100)
print('default', D)
print('ed example', pay(30000, 6.52, 10), pay(30000, 6.52, 15))

# payment table: balances at 6.52 for 10 years and the tiered term
bal_rows = []
for B in (10000, 20000, 30000, 40000, 60000, 80000, 120000):
    t = tier(B); p10 = pay(B, 6.52, 10); pt = pay(B, 6.52, t)
    _, i10 = sim(B, 6.52 / 1200, p10); _, it = sim(B, 6.52 / 1200, pt)
    bal_rows.append([u(B), u2(p10), u(i10), f'{t} years', u2(pt), u(it)])

# grad example
G10 = full(60000, 8.07, 10); G20 = full(60000, 8.07, 20)
# PLUS example
PL = full(25000, 9.07, 10)
# extra payment examples on 30k 6.52 10y
ex_rows = []
for x in (25, 50, 100, 200, 300):
    p, m1, i1, m2, i2 = full(30000, 6.52, 10, x)
    ex_rows.append([u(x), u2(p + x), f'{m2} months ({m2 // 12} yr {m2 % 12} mo)', u(i2), u(i1 - i2)])
X30 = full(30000, 6.52, 10)
print(ex_rows, X30)
# RAP examples
R = [(9000, 0), (30000, 0), (55000, 0), (55000, 1), (85000, 2), (120000, 0)]
rap_rows = []
for a, d in R:
    v, pct = rap(a, d)
    rap_rows.append([u(a), str(d), ('$120 a year' if a <= 10000 else f'{pct * 100:.0f}%'), u2(v)])
print(rap_rows)
# RAP interest example: 35k at 6.52, AGI 30k -> $50 payment; monthly interest
mi = 35000 * 0.0652 / 12
print('monthly interest 35k', mi)
r55 = rap(55000)[0]
# daily interest example
daily = 35000 * 0.0652 / 365.25
grace = 35000 * 0.0652 / 365.25 * 182.625  # 6 months approx
print(daily, grace)
# interest deduction: 1st year interest on 35k
yr1 = 0; b = 35000; p = D[0]
for k in range(12):
    ii = b * 0.0652 / 12; yr1 += ii; b = b + ii - p
print('yr1 interest', yr1)

rate_tbl = table(['Loan type (first disbursed 7/1/2026 – 6/30/2027)', 'Fixed rate', 'Formula', 'Cap'],
                 [['Direct Subsidized &amp; Unsubsidized, undergraduate', '6.52%', '10-yr Treasury 4.468% + 2.05', '8.25%'],
                  ['Direct Unsubsidized, graduate or professional', '8.07%', '4.468% + 3.60', '9.50%'],
                  ['Direct PLUS (parents and grad/professional students)', '9.07%', '4.468% + 4.60', '10.50%']])

rap_band = table(['Adjusted gross income (AGI)', 'Share of AGI per year'],
                 [['$10,000 or less', '$120 a year ($10 a month)'], ['$10,001 – $20,000', '1%'], ['$20,001 – $30,000', '2%'],
                  ['$30,001 – $40,000', '3%'], ['$40,001 – $50,000', '4%'], ['$50,001 – $60,000', '5%'], ['$60,001 – $70,000', '6%'],
                  ['$70,001 – $80,000', '7%'], ['$80,001 – $90,000', '8%'], ['$90,001 – $100,000', '9%'], ['Over $100,000', '10%']])

BOX = ('<p class="hl-ans" style="background:#F3F8FF;border:1px solid #D6E6FD;border-radius:12px;padding:12px 14px;margin:0 0 14px;line-height:1.6">'
       f'A $35,000 federal undergraduate loan at this year\'s <b>6.52%</b> rate costs <b>{u2(D[0])} a month</b> over 10 years, with {u(D[2])} of interest. '
       f'Adding $100 a month clears it in {D[3]} months and saves about {u(D[2] - D[4])}. New Direct Loans made since July 1, 2026 repay over 10 to 25 years '
       'depending on the balance, or under the income-based Repayment Assistance Plan (RAP).</p>')

FAQ = [
    ('What is the monthly payment on a $35,000 student loan?',
     f'At 6.52% over 10 years it is {u2(D[0])} a month, and you pay {u(D[2])} in interest on top of the $35,000. If the loan was made after July 1, 2026, the Tiered Standard plan sets 15 years for that balance, which lowers the payment to {u2(pay(35000, 6.52, 15))} but raises total interest.'),
    ('What are federal student loan interest rates for 2026-27?',
     'For loans first disbursed from July 1, 2026 to June 30, 2027: 6.52% for undergraduates, 8.07% for graduate and professional unsubsidized loans, and 9.07% for PLUS loans. They are fixed for the life of each loan.'),
    ('Is it better to pay extra on student loans or invest?',
     'Every extra dollar earns a guaranteed return equal to the loan rate. At 6.52% that is hard to beat without risk. If your employer matches retirement contributions, take the full match first, then send extra money to the highest-rate loan.'),
    ('How much do I save by paying $100 extra a month?',
     f'On $35,000 at 6.52%, an extra $100 cuts the payoff from {D[1]} to {D[3]} months and saves about {u(D[2] - D[4])} in interest. On $30,000 it saves {u(X30[2] - full(30000, 6.52, 10, 100)[4])}.'),
    ('How is the RAP payment calculated?',
     'Take your adjusted gross income, apply the percentage for your income band (1% for $10,001–$20,000, rising one point per $10,000, up to 10% above $100,000), divide by 12, and subtract $50 for each dependent. The payment never drops below $10 a month.'),
    ('What is the RAP payment on $55,000 income?',
     f'5% of $55,000 is $2,750 a year, or {u2(r55)} a month with no dependents. With one dependent it is {u2(rap(55000, 1)[0])}.'),
    ('How long is the new Tiered Standard plan?',
     'For Direct Loans first disbursed on or after July 1, 2026, the term depends on the amount: under $25,000 is 10 years, $25,000 to under $50,000 is 15 years, $50,000 to under $100,000 is 20 years, and $100,000 or more is 25 years.'),
    ('Can I deduct student loan interest?',
     'Yes, up to $2,500 a year, or the interest you actually paid if that is less. You cannot claim it if you file married filing separately or someone claims you as a dependent. For 2025 returns it phases out between $85,000 and $100,000 of modified AGI for single filers and $170,000 to $200,000 for joint filers.'),
    ('Does interest build up during the grace period?',
     f'For most loans, yes. Direct Subsidized and Unsubsidized loans have a six-month grace period, and on an unsubsidized $35,000 at 6.52% interest grows about {u2(daily)} a day. Parent PLUS loans have no grace period.'),
    ('When do I have to leave SAVE, PAYE or ICR?',
     'The Education Department says borrowers with loans made before July 1, 2026 in plans being phased out have until July 1, 2028 to choose RAP, the Tiered Standard plan, or IBR.'),
]

SRC = (f'<p class="note">Sources (checked {CHK}): '
       '<a href="https://fsapartners.ed.gov/knowledge-center/library/electronic-announcements/2026-06-04/interest-rates-federal-direct-loans-first-disbursed-between-july-1-2026-and-june-30-2027" rel="nofollow">Federal Student Aid – Interest rates for Direct Loans first disbursed July 1, 2026 – June 30, 2027</a>; '
       '<a href="https://www.ed.gov/about/news/press-release/fact-sheet-trump-administration-simplifying-student-loan-repayment" rel="nofollow">U.S. Department of Education – Fact sheet on RAP and the Tiered Standard plan</a>; '
       '<a href="https://edfinancial.studentaid.gov/income-driven-repaymentinformation-center/rap" rel="nofollow">Edfinancial (federal servicer) – Repayment Assistance Plan</a>; '
       '<a href="https://edfinancial.studentaid.gov/lower-payment-options" rel="nofollow">Edfinancial – Repayment plan options</a>; '
       '<a href="https://mohela.studentaid.gov/DL/resourceCenter/StudentLoanInterest.aspx" rel="nofollow">MOHELA (federal servicer) – How interest is calculated</a>; '
       '<a href="https://www.consumerfinance.gov/ask-cfpb/when-and-how-do-i-start-paying-my-student-loans-en-585/" rel="nofollow">CFPB – When do I start paying my student loans?</a>; '
       '<a href="https://www.irs.gov/taxtopics/tc456" rel="nofollow">IRS Topic 456</a>; '
       '<a href="https://www.irs.gov/publications/p970" rel="nofollow">IRS Publication 970</a>. '
       'Examples use this calculator\'s own formula. Estimates only, not financial advice.</p>')

ART = BOX + f'''<h2 id="how">How the payment is worked out</h2>
<p>Federal student loans use a normal fixed-rate amortization. Each month the servicer charges interest on what you still owe, takes that interest out of your payment first, and puts the rest toward the balance. Early on, a big slice of every payment is interest. By the final year almost all of it is principal.</p>
<p>The calculator does the same thing month by month. Take the numbers it opens with: $35,000 at 6.52% for 10 years. The first month's interest is 35,000 × 6.52% ÷ 12 = {u2(35000 * .0652 / 12)}. The fixed payment is {u2(D[0])}, so only about {u2(D[0] - 35000 * .0652 / 12)} of that first payment actually shrinks the loan. Over 120 payments you hand over {u(35000 + D[2])} in total.</p>
<p>The formula, if you want to check it on paper, is payment = B × i ÷ [1 − (1 + i)<sup>−n</sup>], where B is the balance, i is the yearly rate divided by 12, and n is the number of months. Servicers actually charge interest daily (balance × rate ÷ 365.25), so a statement can be off from this estimate by a few cents depending on how many days fall between payments.</p>

<h2 id="rates">Federal loan rates for 2026-27</h2>
<p>Rates for new federal loans are reset once a year. They are tied to the 10-year Treasury note auctioned in May, plus a fixed add-on set by law. The May 12, 2026 auction came in at 4.468%, which gives these rates for any loan first paid out between July 1, 2026 and June 30, 2027:</p>
{rate_tbl}
<p>Your rate is locked in for the life of each loan. Someone who borrowed every year of college will usually have four or five loans at four or five different rates. Look them up on your StudentAid.gov dashboard; if you plug in one blended number, use the balance-weighted average.</p>
<p>Private loans are a different world. They can be fixed or variable, and the rate depends on your credit and your co-signer. The calculator works for them too, just type the rate from your loan agreement.</p>

<h2 id="table">Payments at common balances</h2>
<p>Here is what the standard 10-year plan costs at 6.52%, next to the Tiered Standard term that applies to new loans made since July 1, 2026. A longer term lowers the monthly bill, but you pay interest for more years.</p>
<div id="ex-table">{table(['Balance', '10-year payment', '10-year interest', 'Tiered term', 'Tiered payment', 'Tiered interest'], bal_rows)}</div>
<p>The jump is easiest to see at $60,000. Ten years costs {bal_rows[4][1]} a month; the 20-year tiered term costs {bal_rows[4][4]}, but total interest more than doubles, from {bal_rows[4][2]} to {bal_rows[4][5]}. If the 10-year payment fits your budget, it is the cheaper road.</p>
<p>The Education Department's own example matches the math: a $30,000 balance drops from about $341 a month on a 10-year term to about $262 on a 15-year term.</p>

<h3>Grad school and PLUS loans</h3>
<p>Graduate unsubsidized loans cost more. $60,000 at 8.07% runs {u2(G10[0])} a month over 10 years with {u(G10[2])} of interest, or {u2(G20[0])} over 20 years with {u(G20[2])} of interest. A $25,000 PLUS loan at 9.07% costs {u2(PL[0])} a month for 10 years and {u(PL[2])} in interest, which is why parents with home equity or savings often compare it with other options before signing.</p>

<h2 id="extra">What extra payments do</h2>
<p>Extra money goes to any interest that has built up, then straight to principal. Every dollar of principal you knock out early stops costing you interest for the rest of the loan. On a $30,000 loan at 6.52% over 10 years (regular payment {u2(X30[0])}), this is what a fixed monthly add-on does:</p>
{table(['Extra per month', 'You pay each month', 'Paid off in', 'Total interest', 'Interest saved'], ex_rows)}
<p>Without extra payments you would pay {u(X30[2])} in interest. Even $25 a month takes almost a year off. $200 a month cuts the loan close to half its length.</p>
<p>One practical thing: when you send extra, check on the servicer's site how it was applied. You want it to reduce the balance, not just push your next due date forward. Most servicers let you set this once for all future payments.</p>
<p>And a judgment call. If you have several loans, put the extra on the one with the highest rate and keep paying the minimum on the rest. A 9.07% PLUS loan should go before a 6.52% undergraduate loan, every time.</p>

<h2 id="rap">The Repayment Assistance Plan (RAP)</h2>
<p>RAP is the income-driven plan created by the 2025 tax and spending law, open since July 1, 2026. The payment depends on your adjusted gross income (AGI), the number on your federal tax return before deductions like the standard deduction. It does not depend on how much you owe.</p>
{rap_band}
<p>The yearly amount is divided by 12, and $50 a month comes off for each dependent you claim. The floor is $10 a month. Some worked numbers:</p>
{table(['AGI', 'Dependents', 'Rate', 'RAP payment per month'], rap_rows)}
<p>Two extras make RAP different from older income-driven plans. If your payment is smaller than the month's interest, the unpaid interest is waived as long as you pay on time, so the balance does not grow. And if an on-time payment would cut principal by less than $50, the government adds a matching principal payment of up to $50. After 360 qualifying payments, 30 years, any balance left is discharged, though the forgiven amount may be taxed as income.</p>
<p>Here is how that plays out. Owe $35,000 at 6.52% and earn $30,000: RAP sets the payment at $50, while the month's interest is about {u2(mi)}. The unpaid interest is waived, and the principal match pushes the balance down anyway. Earn $55,000 and the payment is {u2(r55)}, which covers the interest and pays down a little principal each month.</p>
<p>Parent PLUS loans cannot go on RAP. If you are a parent borrower, your options are the standard plans, so call your servicer before consolidating or switching anything.</p>

<h2 id="choose">Standard, tiered or RAP: which one?</h2>
<p>If your income is solid and the 10-year payment fits, pay it on the standard schedule. It costs the least in interest and you are done in a decade.</p>
<p>If you borrowed after July 1, 2026, your servicer will put you on the Tiered Standard plan unless you choose otherwise. Under $25,000 that is still 10 years. Between $25,000 and $50,000 it is 15, then 20, then 25 years for $100,000 and up. Nothing stops you from paying more than the minimum and finishing early.</p>
<p>RAP makes sense when the standard payment would eat too much of your paycheck, or when you are working toward Public Service Loan Forgiveness, since the Tiered Standard plan does not count for PSLF. For someone earning $55,000 with $60,000 of grad debt, the difference is large: {u2(r55)} under RAP versus {u2(pay(60000, 8.07, 20))} on a 20-year term at 8.07%.</p>
<p>If you are still on SAVE, PAYE or ICR from an older loan, those plans are being phased out. The Department says you have until July 1, 2028 to pick RAP, the Tiered Standard plan or IBR. IBR remains for older borrowers at 10% or 15% of discretionary income, depending on when you first borrowed.</p>

<h2 id="before">Before the first bill: grace period and interest</h2>
<p>Direct Subsidized and Unsubsidized loans give you six months after you leave school, or drop below half-time, before payments start. For most loans interest keeps building during those months. On an unsubsidized loan, $35,000 at 6.52% adds about {u2(daily)} a day, roughly {u(grace)} over six months.</p>
<p>Paying that interest before it is added to your balance keeps the loan from growing. Interest is capitalized, meaning added to principal, after a deferment on an unsubsidized loan, and in some IBR situations. After that, you pay interest on the interest.</p>
<p>Parent PLUS loans have no grace period. Ask the servicer what your first due date is as soon as the money is paid out to the school.</p>

<h2 id="tax">The student loan interest deduction</h2>
<p>You can deduct up to $2,500 a year of student loan interest, or the interest you actually paid if that is less.</p>
<p>In the first year of a $35,000 loan at 6.52% you pay about {u(yr1)} in interest, which is under the $2,500 cap, so all of it counts if your income is below the phase-out. Your servicer sends Form 1098-E if you paid $600 or more in interest.</p>
<p>The deduction phases out with income. For 2025 returns, the phase-out runs from $85,000 to $100,000 of modified AGI for single and head-of-household filers, and from $170,000 to $200,000 for married couples filing jointly. You get nothing if you file married filing separately or if someone else can claim you as a dependent.</p>

<h2 id="mistakes">Common mistakes</h2>
<p>Using last year's rate. If you borrowed for the 2026-27 school year, your undergraduate rate is 6.52%, not 6.39%. A tenth of a point looks small, but on $35,000 over 10 years it is about {u(full(35000, 6.52, 10)[2] - full(35000, 6.39, 10)[2])} more interest.</p>
<p>Stretching the term without a plan. A 25-year term on $120,000 has a much smaller payment than 10 years, but the interest bill is huge. Use the longer term as a safety net and pay extra when you can.</p>
<p>Ignoring the income plan. People in their first jobs sometimes struggle with a standard payment for months before calling their servicer. RAP can drop the bill to a fraction of that, and the interest waiver means the loan does not balloon while you get on your feet.</p>
<h2 id="faq" style="margin-top:22px">Questions people ask</h2>''' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + SRC

TITLE = 'Student Loan Calculator 2026-27 – Payment, Payoff & RAP Estimate'
DESC = ('Monthly student loan payment at the 2026-27 federal rates (6.52% undergrad), total interest, payoff with extra payments, Tiered Standard term and RAP estimate.')

if __name__ == '__main__':
    print(len(TITLE), len(DESC))
    out = build(P, TITLE, DESC, ART, FAQ, form=form, calc=calc)
    add_top(out, [('By', 'Hong Life Calculators'), ('Checked', CHK), ('Sources', 'Federal Student Aid, U.S. Dept. of Education, IRS')],
            [('form', 'Calculator'), ('how', 'How the payment works'), ('rates', '2026-27 rates'), ('table', 'Payments by balance'),
             ('extra', 'Extra payments'), ('rap', 'RAP plan'), ('choose', 'Which plan?'), ('before', 'Grace period'),
             ('tax', 'Interest deduction'), ('mistakes', 'Common mistakes'), ('faq', 'FAQ')],
            'On this page', views=('#ex-table', 'en'))
    print(out)
