"""US mortgage refinance calculator (2026-12-08). Examples use the page's own formula
(level payment P&I for the balance over the remaining / new term; savings = old - new payment;
break-even = ceil(closing costs / savings); lifetime difference = remaining interest - new interest - costs).
Calc fixed: 0-year terms gave $Infinity/NaN, $0 closing costs said "Break-even in 0 months",
and a term change gave no hint that the monthly figure hides the longer payoff.
Official figures checked 8 Dec 2026 (sources line at the bottom of the article)."""
import sys, json, math; sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/us/mortgage-refinance-calculator.html'
CHK = 'December 8, 2026'


def pmt(B, r, n):
    i = r / 1200
    return B * i / (1 - (1 + i) ** -n) if i else B / n


def refi(B, r1, y1, r2, y2, c):
    n1, n2 = y1 * 12, y2 * 12
    p1, p2 = pmt(B, r1, n1), pmt(B, r2, n2)
    s = p1 - p2
    be = math.ceil(c / s) if s > 0 else None
    i1, i2 = p1 * n1 - B, p2 * n2 - B
    return p1, p2, s, be, i1, i2, i1 - i2 - c


def d0(x): return ('−' if x < 0 else '') + f"${abs(x):,.0f}"
def d2(x): return ('−' if x < 0 else '') + f"${abs(x):,.2f}"
def be_txt(be): return '—' if be is None else (f'{be} months' if be < 24 else f'{be} months ({be // 12} yr {be % 12} mo)')
def pct(x): return f'{x:g}%'


calc = '''function calc(){const B=num('b'),y1=num('n1'),y2=num('n2'),n1=y1*12,n2=y2*12,c=num('c');
 if(B<=0||n1<=0||n2<=0)return big('Monthly savings','—','Enter the balance and both loan terms in years');
 const p1=pmt(B,num('r1'),n1),p2=pmt(B,num('r2'),n2),s=p1-p2,be=s>0?Math.ceil(c/s):Infinity,i1=p1*n1-B,i2=p2*n2-B,life=i1-i2-c;
 let msg=isFinite(be)?(be<1?'Pays off from the first month':'Break-even in '+be+' month'+(be===1?'':'s')+(be>=24?' ('+Math.floor(be/12)+' yr '+(be%12)+' mo)':'')):(s<0&&life>0?'Higher payment, but less interest overall':'No monthly savings');
 if(n2!==n1)msg+=' · new term '+(+y2.toFixed(2))+' yr vs '+(+y1.toFixed(2))+' yr left';
 return big('Monthly savings',usd2(s),msg)+kv([['Current payment (P&I)',usd2(p1)],['New payment (P&I)',usd2(p2)],['Remaining interest now',usd(i1,0)],['Interest on new loan',usd(i2,0)],['Lifetime difference incl. costs',usd(life,0),life>=0?'pos':'neg']])}
'''

# ---------- examples (page formula) ----------
EX = [('$250,000 left, 8.00% → 7.00%, same 28 years, 3% costs', 250000, 8.0, 28, 7.0, 28, 7500),
      ('$350,000 left, 8.00% → 7.00%, same 28 years, 3% costs', 350000, 8.0, 28, 7.0, 28, 10500),
      ('$500,000 left, 8.00% → 7.00%, same 28 years, 3% costs', 500000, 8.0, 28, 7.0, 28, 15000),
      ('$350,000 left, only a half-point drop (7.75% → 7.25%)', 350000, 7.75, 28, 7.25, 28, 10500),
      ('$350,000 left, 8.00% → 7.00% but restart at 30 years', 350000, 8.0, 28, 7.0, 30, 10500),
      ('$350,000 left, 8.00% → 6.50% on a 15-year loan', 350000, 8.0, 28, 6.5, 15, 10500)]
EXR = []
R = {}
for lab, *a in EX:
    p1, p2, s, be, i1, i2, life = refi(*a)
    R[lab] = (p1, p2, s, be, i1, i2, life)
    EXR.append([lab, d2(p1), d2(p2), d2(s), be_txt(be), d0(i1 - i2), d0(life)])
for r in EXR: print(r)

# closing-cost sensitivity on the $350,000, 8% -> 7% case
S350 = refi(350000, 8.0, 28, 7.0, 28, 0)[2]
CC = [[f'{p}% ({d0(350000 * p / 100)})', be_txt(math.ceil(350000 * p / 100 / S350))] for p in (2, 3, 4, 5, 6)]
print(CC)

# rate-drop table on $350,000, 28 years left at 8%, 3% costs
DROP = []
for r2 in (7.75, 7.5, 7.25, 7.0, 6.75, 6.5):
    p1, p2, s, be, i1, i2, life = refi(350000, 8.0, 28, r2, 28, 10500)
    DROP.append([f'{8 - r2:.2f} pt (to {r2:.2f}%)', d2(s), be_txt(be), d0(life)])
print(DROP)

# default numbers on the page (cross-check with #out)
DEF = refi(300000, 7.2, 27, 6.1, 30, 6000)
print('default', DEF)
# low-rate borrower who would refinance at today's PMMS average
LOW = refi(350000, 6.25, 29, 7.21, 30, 7000)
print('low', LOW)
# points: $2,000 over 360 payments (IRS example) -> per payment
print('pts', 2000 / 360)

e1, e2, e3, e4, e5, e6 = [R[x[0]] for x in EX]

TBL_EX = table(['Situation', 'Old payment', 'New payment', 'Saved per month', 'Break-even', 'Interest saved', 'Lifetime difference after costs'], EXR)

art = f'''<h2 id="now">Is refinancing worth it right now?</h2>
<p>For most people with a loan from the last year or two, not yet. Freddie Mac's weekly survey put the average 30-year fixed rate at <b>7.21%</b> on December 3, 2026, and the 15-year at 6.50%. A year earlier the 30-year average was 6.19%. So anyone who locked in near 6.2% would be trading a cheap loan for a more expensive one.</p>
<p>The people who can come out ahead today are those paying well above the current average: a loan taken at 8% or more, an adjustable-rate mortgage that just reset higher, or a loan with mortgage insurance you could drop now that the home is worth more. If that is you, the numbers below show how fast the costs come back.</p>
<p>The Federal Reserve does not set mortgage rates. At its October 28, 2026 meeting it kept the federal funds target range at 3¾% to 4%. Mortgage rates follow longer-term bond yields more than that number, which is why they can rise while the Fed holds still.</p>

<h2 id="examples-h">Break-even examples at common balances</h2>
<p>Each row is run through this calculator's own formula. "Break-even" is closing costs divided by the monthly saving, rounded up. "Lifetime difference" is the interest left on the old loan, minus the interest on the new loan, minus the closing costs.</p>
<div id="examples">{TBL_EX}</div>
<p class="note">P&amp;I only (principal and interest). Taxes, insurance and any mortgage insurance are not included. Closing costs set at 3% of the balance, the low end of Freddie Mac's 3%–6% range.</p>
<p>A full one-point drop pays back in about <b>45 months</b> at every balance in the table. That is not a coincidence: when costs are a fixed percentage of the loan, the saving and the cost grow together, so the break-even barely moves with loan size. What moves it is the size of the rate cut and the size of the closing costs.</p>
<p>The half-point row is the warning case. Saving {d2(e4[2])} a month against $10,500 of costs takes {be_txt(e4[3])} to break even. Plenty of people move or refinance again before that.</p>

<h3>How the closing costs change the answer</h3>
<p>Same $350,000 balance, 8.00% down to 7.00%, 28 years left, saving {d2(S350)} a month:</p>
{table(['Closing costs', 'Break-even'], CC)}
<p>At 6% costs you need {be_txt(math.ceil(21000 / S350))} to get your money back. So before you compare rates, ask each lender for the total on the Loan Estimate.</p>

<h3>How big a rate drop you need</h3>
<p>$350,000 left at 8.00%, 28 years remaining, new loan for the same 28 years, $10,500 in costs:</p>
{table(['Rate drop', 'Saved per month', 'Break-even', 'Lifetime difference after costs'], DROP)}
<p>The old rule of thumb says "refinance if you can drop a full point." These rows show why: below about three-quarters of a point, the break-even stretches past five years on a 3% cost loan.</p>

<h2 id="term">The trap: restarting the clock</h2>
<p>Look at the fifth example. Taking the same 1-point cut but stretching the remaining 28 years back to 30 makes the monthly saving look better ({d2(e5[2])} instead of {d2(e2[2])}) and the break-even shorter ({be_txt(e5[3])}). Yet the lifetime difference falls from {d0(e2[6])} to {d0(e5[6])}, because you pay interest for two extra years.</p>
<p>The calculator's default numbers show the same thing on a smaller scale. A $300,000 balance with 27 years left at 7.2%, refinanced into a new 30-year loan at 6.1% with $6,000 in costs, saves {d2(DEF[2])} a month and breaks even in {DEF[3]} months. The lifetime gain is {d0(DEF[6])}, much less than the monthly number suggests.</p>
<p>Freddie Mac makes the same point: the simple break-even test does not work well when the loan term changes. If you want the lower payment and the shorter payoff, there is an easy fix. Take the 30-year loan and keep paying the old amount. The extra goes to principal, and you finish roughly when you would have anyway.</p>

<h3>Going shorter: the 15-year refinance</h3>
<p>The last example goes the other way. Moving $350,000 from 8.00% with 28 years left to a 15-year loan at 6.50% raises the payment by {d2(-e6[2])} a month, so the calculator shows no monthly saving and no break-even. But the interest bill drops from {d0(e6[4])} to {d0(e6[5])}. If the bigger payment fits your budget with room to spare, this is the refinance that saves the most money. If it would squeeze you, skip it: missing payments costs far more than the interest you save.</p>

<h2 id="costs">What you pay to refinance</h2>
<p>Freddie Mac says to expect closing costs of about <b>3% to 6%</b> of the loan principal. On $350,000 that is $10,500 to $21,000. The usual items are the lender's origination or underwriting fee, appraisal, credit report, title search and lender's title insurance, government recording fees, and in some states an attorney. Discount points are extra and optional.</p>
<p>"No-closing-cost" refinances exist, but the costs do not disappear. The lender either adds them to your balance or gives you a higher rate and pays the fees with a lender credit. Rolling $10,500 into the loan means you pay interest on it too. To test that version, add the costs to the balance in the calculator and set closing costs to $0.</p>
<p>Escrow is a separate line on your Closing Disclosure. You often fund a new escrow account at closing, and the balance in the old one comes back to you after the old loan is paid off. It is your own money moving, not a cost, so leave it out of the closing-cost box.</p>

<h3>Discount points</h3>
<p>One point is 1% of the loan, paid upfront for a lower rate. Run the points as part of the closing costs and see whether the break-even still fits how long you will stay. Freddie Mac says its recent research found no significant financial benefit from buying discount points. One reason is easy to see: people often sell or refinance before the points pay back.</p>

<h2 id="steps">How the process works</h2>
<ol><li><b>Check your current loan.</b> Find the balance, rate and years left on your latest statement. Check the note or ask the servicer whether there is a prepayment penalty.</li>
<li><b>Get at least three Loan Estimates.</b> A lender must send one within three business days of your application. Credit checks for a mortgage within a 45-day window count as one inquiry, so shopping does not hurt your score more than applying once.</li>
<li><b>Compare page 2 and page 3.</b> Page 2 lists the closing costs line by line. Page 3 has the APR and the Total Interest Percentage, which make offers with different fees easier to compare.</li>
<li><b>Lock the rate</b> once you pick a lender, and note when the lock expires.</li>
<li><b>Review the Closing Disclosure.</b> You get three business days with it before closing. Check that the rate, payment and costs match the Loan Estimate.</li>
<li><b>Use the cooling-off period if you need it.</b> On a refinance of your main home, you usually have three business days after closing to cancel (the right of rescission). Saturdays count; Sundays and federal holidays do not. You must cancel in writing.</li></ol>

<h2 id="tax">Taxes: points and the interest deduction</h2>
<p>Points on a purchase loan can often be deducted in the year you pay them. Points on a refinance usually cannot. The IRS spreads them over the life of the loan: $2,000 of points on a 30-year loan works out to about $5.56 a payment, or $66.67 a year.</p>
<p>Two exceptions help. If part of the refinance money pays for substantial improvements to your main home, the points on that part can be deducted in the year paid. And if you later pay off or refinance the loan with a different lender, you deduct the points you had not deducted yet in that year. Refinance with the same lender and those leftover points get spread over the new loan instead.</p>
<p>The interest deduction itself only helps if you itemize. For loans taken out after December 15, 2017, interest counts on up to <b>$750,000</b> of acquisition debt ($375,000 married filing separately). A refinance keeps that status only up to the old balance; extra cash you take out and spend on something other than the home does not count.</p>

<h2 id="cashout">Cash-out and other cases</h2>
<p>A cash-out refinance borrows more than you owe and hands you the difference. Break-even math does not really apply, because the bigger balance is the point. Here the useful comparison is the total cost of the new loan versus a home equity loan or HELOC that leaves your first mortgage alone. With rates where they are today, keeping an old low-rate first mortgage and borrowing the extra separately is often cheaper.</p>
<p>Look at someone who bought with a 6.25% loan and now has $350,000 left over 29 years. Refinancing into a 30-year loan at today's 7.21% average would raise the payment by {d2(-LOW[2])} a month and cost {d0(-LOW[6])} more over the life of the loan, closing costs included. Only a large, specific need for cash would justify that.</p>
<p>For loans that are bigger than usual: in 2027 Fannie Mae and Freddie Mac can buy one-unit loans up to <b>$855,400</b> in most of the country (up to $1,283,100 in high-cost areas). Above that you need a jumbo loan, which often has stricter rules. FHA and VA loans have their own streamlined refinance programs (FHA Streamline and the VA IRRRL); ask your current servicer about them before shopping, since they can need less paperwork.</p>

<h2 id="tips">A few things people get wrong</h2>
<p>Comparing payments that include escrow on one side and not the other. This calculator uses principal and interest only, so pull those numbers from your statement and the Loan Estimate, not the total payment.</p>
<p>Forgetting how long they will actually stay. If there is a real chance of moving in three years, a 45-month break-even is a loss. Be honest with yourself here.</p>
<p>Chasing a quarter-point. Rates move every week. Waiting for the absolute bottom usually costs more than locking a good rate when the math already works.</p>
<p>Not asking the current servicer first. Some will try to keep your loan with a better offer, and you lose nothing by asking. It is one phone call.</p>
'''

FAQ = [
    ('Is it worth refinancing to save 1%?',
     f'Usually yes if you will stay past the break-even. On a $350,000 balance with 28 years left, going from 8% to 7% saves {d2(e2[2])} a month; with 3% closing costs ($10,500) you break even in {e2[3]} months, almost 4 years.'),
    ('How do I calculate my refinance break-even point?',
     f'Divide the total closing costs by the monthly saving on principal and interest. $10,500 ÷ {d2(e2[2])} = {10500 / e2[2]:.1f}, so {e2[3]} months. Freddie Mac notes this shortcut does not fit cash-out refinances or loans that change the term.'),
    ('What are mortgage rates today?',
     'Freddie Mac’s survey for the week of December 3, 2026 put the 30-year fixed average at 7.21% and the 15-year fixed at 6.50%. A year earlier the 30-year average was 6.19%. Your own quote depends on credit score, equity and points.'),
    ('How much are closing costs on a refinance?',
     'Freddie Mac says to expect about 3% to 6% of the loan principal. On a $250,000 loan that is $7,500 to $15,000; on $500,000 it is $15,000 to $30,000. Each lender’s Loan Estimate lists them line by line.'),
    ('Does refinancing restart my loan?',
     f'Only if you choose a new 30-year term. Stretching 28 remaining years back to 30 on $350,000 (8% to 7%) lowers the payment by {d2(e5[2])} instead of {d2(e2[2])}, but the lifetime gain drops from {d0(e2[6])} to {d0(e5[6])}. Ask for a term that matches your remaining years, or pay extra each month.'),
    ('Can I cancel a refinance after closing?',
     'Usually yes, for a refinance of your main home. The right of rescission gives you three business days after you sign, receive the Truth in Lending disclosure and receive two copies of the cancellation notice. Saturdays count, Sundays and federal holidays do not. Cancel in writing.'),
    ('Are refinance points tax deductible?',
     'Yes, but usually over the life of the loan, not all at once. $2,000 of points on a 360-payment loan is about $5.56 per payment. Points on money used to improve your main home can be deducted in the year paid, and leftover points are deducted when the loan is paid off, unless you refinance with the same lender.'),
    ('Should I refinance into a 15-year mortgage?',
     f'If the higher payment is comfortable. Moving $350,000 from 8% (28 years left) to 6.50% for 15 years raises the payment by {d2(-e6[2])} a month but cuts the remaining interest from {d0(e6[4])} to {d0(e6[5])}.'),
    ('Does shopping for a refinance hurt my credit?',
     'Not much. Mortgage credit checks from several lenders within a 45-day window count as one inquiry, according to the CFPB. Each lender must send a Loan Estimate within three business days of your application.'),
    ('What is the conforming loan limit for 2027?',
     '$855,400 for a one-unit home in most of the U.S., and up to $1,283,100 in high-cost areas, according to the FHFA. The 2026 baseline was $832,750. Loans above the limit are jumbo loans.'),
]

src = f'''<p class="note">Sources (checked {CHK}): <a href="https://www.freddiemac.com/pmms" rel="nofollow">Freddie Mac – Primary Mortgage Market Survey (week of Dec 3, 2026)</a>; <a href="https://www.federalreserve.gov/newsevents/pressreleases/monetary20261028a.htm" rel="nofollow">Federal Reserve – FOMC statement, Oct 28, 2026</a>; <a href="https://myhome.freddiemac.com/refinancing/costs-of-refinancing" rel="nofollow">Freddie Mac – Costs of refinancing</a>; <a href="https://myhome.freddiemac.com/refinancing/planning-to-refinance" rel="nofollow">Freddie Mac – Planning to refinance</a>; <a href="https://www.consumerfinance.gov/ask-cfpb/what-is-a-loan-estimate-en-1995/" rel="nofollow">CFPB – What is a Loan Estimate?</a>; <a href="https://www.consumerfinance.gov/owning-a-home/loan-estimate/" rel="nofollow">CFPB – Loan Estimate explainer</a>; <a href="https://www.consumerfinance.gov/owning-a-home/compare/request-and-review-multiple-loan-estimates/" rel="nofollow">CFPB – Request multiple Loan Estimates</a>; <a href="https://www.consumerfinance.gov/know-before-you-owe/" rel="nofollow">CFPB – Know Before You Owe</a>; <a href="https://www.consumerfinance.gov/ask-cfpb/what-is-the-three-day-right-to-rescind-en-186/" rel="nofollow">CFPB – Three-day right to rescind</a>; <a href="https://www.irs.gov/publications/p936" rel="nofollow">IRS – Publication 936</a>; <a href="https://www.irs.gov/taxtopics/tc504" rel="nofollow">IRS – Topic 504, Home mortgage points</a>; <a href="https://www.fhfa.gov/news/news-release/fhfa-announces-conforming-loan-limit-for-2027" rel="nofollow">FHFA – 2027 conforming loan limits</a>. Examples calculated with this page's formula. General information, not financial or tax advice.</p>'''

art = art + f'<h2 id="faq" style="margin-top:22px">Refinance questions</h2>' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + src

TITLE = 'Mortgage Refinance Calculator 2026 – Break-Even & Monthly Savings'
DESC = 'See your new payment, monthly savings and break-even month for a refinance. With Dec 2026 rates (7.21% 30-yr), 3%–6% closing costs, points and examples.'
SUM = (f'<b>Quick answer:</b> divide closing costs by the monthly saving. Dropping from 8% to 7% on <b>$350,000</b> saves '
       f'<b>{d2(e2[2])} a month</b>; with 3% costs ($10,500) that breaks even in <b>{e2[3]} months</b>. Freddie Mac’s 30-year average was 7.21% on Dec 3, 2026, so a refinance mainly helps loans well above that rate.')

if __name__ == '__main__':
    sp = '/home/claude/honglifecalc/build/summaries.json'
    sm = json.load(open(sp, encoding='utf-8')); sm[P] = SUM
    json.dump(sm, open(sp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    out = build(P, TITLE, DESC, art, FAQ, calc=calc)
    add_top(out, [('By', 'Hong Life Calculators'), ('Checked', CHK), ('Sources', 'Freddie Mac, CFPB, IRS, FHFA, Federal Reserve')],
            [('form', 'Calculator'), ('now', 'Worth it right now?'), ('examples-h', 'Break-even examples'), ('term', 'Restarting the clock'),
             ('costs', 'Closing costs and points'), ('steps', 'How the process works'), ('tax', 'Taxes'), ('cashout', 'Cash-out and loan limits'),
             ('tips', 'Common mistakes'), ('faq', 'FAQ')],
            'On this page', ('#examples', 'en'))
    print(out)
