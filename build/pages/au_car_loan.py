"""/au/car-loan-calculator.html (2026-12-15) — Australian English, car loan repayments.

Calculator (input ids l, r, t, bp, f kept):
- Balloon of 100 % or more gave a negative repayment; empty / zero loan gave $0.00 — both now show a prompt.
- Result adds "Without the balloon" repayment for comparison when a balloon is set, and the balloon as a dollar figure.
- Rate field keeps 7.5 % as a neutral starting value (no official average car-loan rate could be verified, so the page
  does not call it typical).

Official sources, checked 15 December 2026:
- RBA, Monetary Policy Decision 8 Dec 2026 (mr-26-33): cash rate target unchanged at 4.85 %.
  https://www.rba.gov.au/media-releases/2026/mr-26-33.html
- RBA cash rate table: 2026 changes 4 Feb 3.85 %, 18 Mar 4.10 %, 6 May 4.35 %, 30 Sep 4.60 %, 4 Nov 4.85 %.
  https://www.rba.gov.au/statistics/cash-rate/
- Moneysmart (ASIC), Car loans: lenders must give a comparison rate; secured vs unsecured; balloon = smaller repayments but
  generally higher total cost; guaranteed future value (km limit, condition); dealer finance fees (establishment, broker,
  dealership/introducer, monthly, default, missed-payment); ASIC review of 350,000+ car loans from eight providers found big fee
  differences; fixed vs variable (variable usually no early exit fee); terms usually 1–7 years. https://moneysmart.gov.au/loans/car-loans
- National Consumer Credit Protection Regulations 2010 (compilation 5 Sep 2026), Part 7-8: reg 97 comparison-rate amounts/terms
  ($250/2 wk, $1,000/6 mo, $2,500/2 yr, $10,000/3 yr, $30,000/5 yr, $150,000/25 yr); reg 99 warning ("true only for the examples
  given and may not include all fees and charges"; long form: redraw / early repayment fees and fee waivers not included).
  https://www.legislation.gov.au/F2010L00631/2026-09-05/2026-09-05/text/original/epub/OEBPS/document_1/document_1.html
- ATO, Luxury car tax rate and thresholds: 33 %; 2026-27 thresholds $91,661 fuel-efficient / $80,809 other; 2025-26 $91,387 / $80,567.
  https://www.ato.gov.au/tax-rates-and-codes/luxury-car-tax-rate-and-thresholds
- ATO, Working out the LCT on a sale: (LCT value − threshold) × 10/11 × 33 %; example $88,000 → $2,157.30, customer pays $90,157.30
  before stamp duty, CTP, rego. https://www.ato.gov.au/businesses-and-organisations/gst-excise-and-indirect-taxes/luxury-car-tax/working-out-the-lct-amount/working-out-the-lct-on-a-sale
Not used (not verified today): average car/personal loan interest rates (RBA lending-rate page covers housing and business only),
fuel-efficient vehicle definition figure, state stamp duty rates, hardship provisions section numbers.
"""
import sys; sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/au/car-loan-calculator.html'
CHK = '15 December 2026'

calc = r'''function calc(){const L=num('l'),f=+$('f').value,n=num('t')*f,i=num('r')/100/f,bp=num('bp'),bl=L*bp/100;
 if(L<=0)return big('Repayment','—','Enter the amount you want to borrow');
 if(bp<0||bp>=100)return big('Repayment','—','Balloon must be between 0% and 99% of the loan');
 const P=b=>i?(L-b/Math.pow(1+i,n))*i/(1-Math.pow(1+i,-n)):(L-b)/n,pm=P(bl),per={12:'per month',26:'per fortnight',52:'per week'}[f];
 return big('Repayment',aud2(pm),per)+kv([['Total repayments',aud(pm*n,0)],['Balloon at end',aud(bl,0)]].concat(bl>0?[['Without the balloon',aud2(P(0))+' '+per]]:[]).concat([['Total interest',aud(pm*n+bl-L,0),'neg']]))}'''


def pmt(L, r, t, bp=0, f=12):
    n = t * f; i = r / 100 / f; bl = L * bp / 100
    p = (L - bl / (1 + i) ** n) * i / (1 - (1 + i) ** -n) if i else (L - bl) / n
    return p, p * n, bl, p * n + bl - L


def a(x, d=0):
    return ('−' if x < 0 else '') + '$' + f'{abs(x):,.{d}f}'


EX = [
    ('Used hatchback', 15000, 12.5, 4, 0, 12),
    ('Small SUV', 20000, 9.5, 3, 0, 12),
    ('Default numbers', 35000, 7.5, 5, 0, 12),
    ('Same loan, 30% balloon', 35000, 7.5, 5, 30, 12),
    ('Family car over 7 years', 50000, 8.5, 7, 0, 12),
    ('Same $50,000, 5 years, 40% balloon', 50000, 8.5, 5, 40, 12),
]
rows = []
for lab, L, r, t, bp, f in EX:
    p, tot, bl, intr = pmt(L, r, t, bp, f)
    rows.append([lab, a(L), f'{r}%', f'{t} years', f'{bp}%', a(p, 2), a(bl), a(intr)])
    print(lab, round(p, 2), round(intr))

d = pmt(35000, 7.5, 5)
fn = pmt(35000, 7.5, 5, 0, 26); wk = pmt(35000, 7.5, 5, 0, 52)
t3 = pmt(35000, 7.5, 3); t7 = pmt(35000, 7.5, 7)
r65 = pmt(35000, 6.5, 5); r95 = pmt(35000, 9.5, 5)
b30 = pmt(35000, 7.5, 5, 30)
lct = (88000 - 80809) * 10 / 11 * .33
# comparison-rate illustration: $30,000, 5 years, 7.5%, $400 establishment fee, $10 monthly fee → effective nominal annual rate
L0, n0 = 30000, 60
p0 = L0 * (.075 / 12) / (1 - (1 + .075 / 12) ** -n0) + 10
lo, hi = 1e-6, .05
for _ in range(200):
    x = (lo + hi) / 2
    if p0 * (1 - (1 + x) ** -n0) / x > L0 - 400: lo = x
    else: hi = x
cmp_rate = x * 12 * 100
print(d, fn, wk, t3, t7, r65, r95, b30, lct, p0, cmp_rate)

BOX = ('<p class="hl-ans" style="background:#F3F8FF;border:1px solid #D6E6FD;border-radius:12px;padding:12px 14px;margin:0 0 14px;line-height:1.6">'
       f'A $35,000 car loan at 7.5% over 5 years costs <b>{a(d[0], 2)} a month</b>, {a(d[3])} in interest all up. '
       f'A 30% balloon cuts the repayment to {a(b30[0], 2)} but leaves {a(b30[2])} to pay at the end and lifts total interest to {a(b30[3])}. '
       'The RBA held the cash rate at 4.85% on 8 December 2026.</p>')

FAQ = [
    ('What are the repayments on a $35,000 car loan?',
     f'At 7.5% over 5 years: {a(d[0], 2)} a month, {a(fn[0], 2)} a fortnight or {a(wk[0], 2)} a week. Over 3 years it is {a(t3[0], 2)} a month, over 7 years {a(t7[0], 2)}. '
     'Put your own quoted rate into the calculator, because rates vary a lot between lenders and borrowers.'),
    ('How much does a balloon payment save?',
     f'It lowers each repayment but costs more overall. On $35,000 at 7.5% for 5 years, a 30% balloon takes the monthly repayment from {a(d[0], 2)} to {a(b30[0], 2)}, '
     f'but you still owe {a(b30[2])} at the end and pay {a(b30[3] - d[3])} more interest.'),
    ('What is a comparison rate?',
     'One percentage that combines the interest rate with most fees and charges, so two loans can be compared on equal terms. Moneysmart says lenders must give you one. '
     'Advertised comparison rates are calculated on set example loans in the credit regulations, such as $30,000 over 5 years, and carry a warning that they are true only for those examples.'),
    ('Is weekly or fortnightly better than monthly?',
     f'Paying more often saves a little interest because the balance falls sooner. On $35,000 at 7.5% over 5 years the calculator shows {a(d[3])} interest monthly, {a(fn[3])} fortnightly and {a(wk[3])} weekly. '
     'The difference is small; pick the schedule that matches your pay day so you never miss one.'),
    ('Should I take a 7-year car loan?',
     f'Only if the lower repayment is the difference between affording the car and not. $35,000 at 7.5% costs {a(t7[3])} interest over 7 years against {a(t3[3])} over 3 years. '
     'Cars lose value quickly, and on a long loan you can owe more than the car is worth for several years.'),
    ('What is the RBA cash rate now?',
     '4.85%. The Reserve Bank left it unchanged at its 8 December 2026 meeting after five rises during 2026, in February, March, May, September and November. '
     'Fixed car loans you already have don\'t change; new loans and variable loans tend to follow the cash rate, though lenders set their own rates.'),
    ('What is a secured car loan?',
     'The car is security for the loan. If you stop paying, the lender can repossess and sell it. In return the interest rate is usually lower than an unsecured personal loan, which is not tied to the car.'),
    ('What is guaranteed future value (GFV) finance?',
     'A balloon-style loan where the dealer or lender guarantees what the car will be worth at the end, so you can hand it back instead of paying the lump sum. '
     'Moneysmart warns that conditions apply, usually a kilometre limit and the car\'s condition. Exceed them and the guarantee shrinks.'),
    ('Does luxury car tax affect my loan?',
     'Only on expensive cars. For 2026-27 LCT applies above $80,809, or $91,661 for fuel-efficient vehicles, at 33% of the amount over the threshold (after taking GST out). '
     f'The ATO\'s own example: an $88,000 car carries {a(lct, 2)} of LCT. The dealer adds it to the price, so it ends up in the amount you borrow.'),
    ('Can I pay my car loan off early?',
     'Usually yes, but check the contract. Moneysmart notes that variable-rate car loans usually have no early exit fee, while fixed-rate loans may charge break costs or early repayment fees.'),
]

SRC = (f'<p class="note">Sources (checked {CHK}): '
       '<a href="https://www.rba.gov.au/media-releases/2026/mr-26-33.html" rel="nofollow">RBA – Monetary Policy Decision, 8 December 2026</a>; '
       '<a href="https://www.rba.gov.au/statistics/cash-rate/" rel="nofollow">RBA – Cash rate target</a>; '
       '<a href="https://moneysmart.gov.au/loans/car-loans" rel="nofollow">Moneysmart – Car loans</a>; '
       '<a href="https://www.legislation.gov.au/F2010L00631/2026-09-05/2026-09-05/text/original/epub/OEBPS/document_1/document_1.html" rel="nofollow">National Consumer Credit Protection Regulations 2010, Part 7-8</a>; '
       '<a href="https://www.ato.gov.au/tax-rates-and-codes/luxury-car-tax-rate-and-thresholds" rel="nofollow">ATO – Luxury car tax rate and thresholds</a>; '
       '<a href="https://www.ato.gov.au/businesses-and-organisations/gst-excise-and-indirect-taxes/luxury-car-tax/working-out-the-lct-amount/working-out-the-lct-on-a-sale" rel="nofollow">ATO – Working out the LCT on a sale</a>. '
       'Interest rates in the examples are illustrations, not quotes. Every repayment is calculated with this calculator\'s formula. General information only, not credit advice.</p>')

ART = BOX + f'''<h2 id="how">How the repayment is worked out</h2>
<p>The calculator uses the standard formula for a loan with equal repayments. It splits the yearly interest rate into the number of repayments per year, works out how many repayments there are over the term, and finds the one fixed amount that pays the loan off exactly.</p>
<p>With the starting numbers: $35,000 borrowed at 7.5% for 5 years, paid monthly. That is 60 repayments at 0.625% interest a month. Each repayment is <b>{a(d[0], 2)}</b>. Over the five years you hand over {a(d[1])}, so {a(d[3])} of that is interest.</p>
<p>Early repayments are mostly interest, later ones mostly principal. That is why paying extra in the first year or two saves more than paying the same extra near the end.</p>
<p>If you set a balloon, the calculator leaves that part of the loan unpaid until the last day. You pay interest on it the whole time, but none of it off. That is the trade: lower regular repayments, a lump sum at the end.</p>
<p>A small note on fortnightly and weekly: the calculator divides the yearly rate by 26 or 52. Many Australian lenders calculate interest daily on the balance, so their figure can differ by a few cents or dollars. It is close enough for budgeting.</p>

<h2 id="examples">Car loan repayments at common amounts</h2>
<p>The rates below are examples to show the range, not quotes from any lender. Your rate depends on your credit history, the car's age, whether the loan is secured, and the lender.</p>
<div id="ex-table">{table(['Loan', 'Amount', 'Rate', 'Term', 'Balloon', 'Monthly repayment', 'Balloon at end', 'Total interest'], rows)}</div>
<p>The two $50,000 rows show the choice dealers often put in front of buyers. Seven years with no balloon costs {a(pmt(50000, 8.5, 7)[0], 2)} a month. Five years with a 40% balloon costs about the same, {a(pmt(50000, 8.5, 5, 40)[0], 2)}, but at the end you still owe $20,000. One loan finishes with a car you own. The other finishes with a decision: pay $20,000, refinance it, or sell or trade the car.</p>

<h2 id="term">3, 5 or 7 years: what the term really costs</h2>
<p>Here is $35,000 at 7.5% across the terms in the calculator:</p>
{table(['Term', 'Monthly repayment', 'Total repaid', 'Total interest'], [[f'{t} years', a(pmt(35000, 7.5, t)[0], 2), a(pmt(35000, 7.5, t)[1]), a(pmt(35000, 7.5, t)[3])] for t in (3, 4, 5, 7)])}
<p>Going from 5 years to 7 cuts the repayment by {a(d[0] - t7[0], 2)} a month and adds {a(t7[3] - d[3])} of interest. Going from 5 down to 3 does the opposite. If the 3- or 4-year repayment fits your budget without strain, take it. You'll own the car outright sooner, and you're less likely to owe more than it's worth when you want to sell.</p>

<h2 id="rate">How much the rate matters</h2>
<p>On $35,000 over 5 years, each percentage point changes the monthly repayment by roughly $16 to $18:</p>
{table(['Rate', 'Monthly repayment', 'Total interest'], [[f'{r}%', a(pmt(35000, r, 5)[0], 2), a(pmt(35000, r, 5)[3])] for r in (6.5, 7.5, 8.5, 9.5, 12.5)])}
<p>Between 6.5% and 9.5% that is {a(r95[3] - r65[3])} over the life of the loan. Worth an afternoon of phone calls and comparison sites before you sign anything at the dealership.</p>
<p>The Reserve Bank of Australia lifted the cash rate five times during 2026, from 3.60% to 4.85% (the last rise took effect on 4 November), and left it there at its 8 December meeting. Lenders don't move car loan rates in lockstep with the cash rate, but the direction usually carries through to new loans and variable-rate loans.</p>

<h2 id="comparison">The comparison rate, and why the headline rate isn't enough</h2>
<p>A car loan advertised at 7.5% may cost more than 7.5%. Establishment fees, monthly account-keeping fees and dealer or broker fees all add to what you pay. The comparison rate folds most of those into one percentage.</p>
<p>A worked illustration with this page's formula: $30,000 over 5 years at 7.5% with a $400 establishment fee and a $10 monthly fee. The repayment becomes {a(p0, 2)} a month, and you effectively only received $29,600. Solve for the rate that matches those cash flows and you get about <b>{cmp_rate:.1f}%</b>. The official method in the National Credit Code rules is more detailed, but the idea is the same.</p>
<p>Two things to know about advertised comparison rates. They are worked out on set example loans in the credit regulations: $10,000 over 3 years, $30,000 over 5 years, and so on. And they have to come with a warning that the rate is true only for those examples and may not include all fees and charges. If your loan is a different size or term, ask the lender for the comparison rate on your loan.</p>

<h2 id="balloon">Balloon payments and GFV, in plain terms</h2>
<p>Moneysmart's description is blunt: a balloon makes repayments smaller, but the loan generally costs more in total, and you should only choose one if you are confident you can pay the lump sum at the end.</p>
<p>In the table above, a 30% balloon on $35,000 saves {a(d[0] - b30[0], 2)} a month. Over five years that is {a((d[0] - b30[0]) * 60)} less paid in repayments, but {a(b30[2])} is still owing, and the total interest is {a(b30[3] - d[3])} higher. The balloon isn't free money; it's borrowing for longer.</p>
<p>Guaranteed future value (GFV) loans, common with car-maker finance, add a promise: at the end you can hand the car back instead of paying the balloon. The conditions matter. Moneysmart mentions kilometre limits and the car being in good condition. Go over the limit and the value you get credited drops.</p>
<p>Business buyers and novated leases also use balloons (often called residuals), and the rules there are set by tax law. That's a separate topic; this calculator treats every balloon as a plain lump sum.</p>

<h2 id="dealer">Dealer finance, fees and the total cost of the car</h2>
<p>Finance arranged at the dealership is convenient and sometimes cheap, especially with a manufacturer's promotion. It can also include several parties who each take a fee. Moneysmart lists the usual ones: establishment fees, broker fees, dealership or introducer fees, monthly fees, and default or missed-payment fees. ASIC reviewed more than 350,000 car loans from eight providers and found big differences in fees. Ask who is involved and what each fee is before you sign.</p>
<p>The loan isn't the whole cost of owning the car. Stamp duty, registration, CTP insurance, comprehensive insurance, servicing and fuel all come on top. Stamp duty is set by each state and territory and is usually part of the drive-away price.</p>
<p>On expensive cars, luxury car tax (LCT) applies too. For 2026-27 the ATO thresholds are <b>$80,809</b>, or $91,661 for fuel-efficient vehicles, and the tax is 33% of the amount above the threshold after GST is taken out. In the ATO's example an $88,000 car attracts {a(lct, 2)} of LCT, making the price $90,157.30 before stamp duty, CTP and rego. Financing that over 5 years at 7.5% with nothing down would be {a(pmt(90157.30, 7.5, 5)[0], 2)} a month.</p>

<h2 id="secured">Secured, unsecured, fixed or variable</h2>
<p>Most car loans are secured: the car itself is the security, so the lender can repossess it if repayments stop. That lower risk for the lender usually means a lower rate. An unsecured personal loan isn't tied to the car, which can suit an older or private-sale vehicle, but the rate is often higher.</p>
<p>Fixed rates keep your repayment the same for the whole term. Variable rates can go up or down, and Moneysmart notes that variable car loans usually have no early exit fee, which helps if you plan to make extra repayments or pay the loan off when you sell the car. Fixed loans can charge break costs if you finish early, so read that part of the contract.</p>
<p>If repayments become hard, contact the lender early. Lenders have hardship processes, and it is much easier to agree on a change before payments are missed than after.</p>

<h2 id="faq" style="margin-top:22px">Car loan questions</h2>''' + ''.join(f'<h3>{q}</h3><p>{a_}</p>' for q, a_ in FAQ) + SRC

TITLE = 'Car Loan Calculator Australia 2026 – Repayments, Balloon & Interest'
DESC = ('Weekly, fortnightly or monthly car loan repayments with balloon and total interest, plus comparison rates, '
        'the 4.85% RBA cash rate and 2026-27 LCT.')

if __name__ == '__main__':
    print(len(TITLE), len(DESC))
    out = build(P, TITLE, DESC, ART, FAQ, calc=calc)
    add_top(out, [('By', 'Hong Life Calculators'), ('Checked', CHK), ('Sources', 'RBA, Moneysmart (ASIC), Federal Register of Legislation, ATO')],
            [('form', 'Calculator'), ('how', 'How it works'), ('examples', 'Repayments at common amounts'), ('term', '3, 5 or 7 years'),
             ('rate', 'How much the rate matters'), ('comparison', 'Comparison rate'), ('balloon', 'Balloon and GFV'),
             ('dealer', 'Fees, LCT and total cost'), ('secured', 'Secured, fixed or variable'), ('faq', 'FAQ')],
            'On this page', views=None)
    print(out)
