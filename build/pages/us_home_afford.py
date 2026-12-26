"""US home affordability calculator (2026-12-10). Examples use the page's own formula:
max housing = min(front% x gross monthly, back% x gross monthly - other debts) - insurance/HOA;
price solves P&I(price - down) + PMI + price x tax% / 12 = max housing.
Calc fixed: default rate 6.3% -> 7.21% (Freddie Mac PMMS, week of Dec 3, 2026); front/back ratios now editable
(Fannie Mae allows up to 45% manual / 50% DU); optional PMI when down payment < 20%; a large down payment no
longer produces a negative loan / overstated price; loan above the 2026/2027 conforming limit is flagged.
Official figures checked Dec 10, 2026:
- Fannie Mae Selling Guide B3-6-02 (04/02/2025): manual max total DTI 36%, up to 45% with credit score/reserves; DU max 50%.
- FHFA news release 11/24/2026: 2027 baseline conforming limit $855,400 (+$22,650 from 2026 -> $832,750); ceiling $1,283,100.
- HUD No. 26-103: FHA 2027 floor $556,010, ceiling $1,283,100, case numbers assigned on/after Jan 1, 2027.
- OCC HelpWithMyBank: PMI cancel on request when balance < 80% of original value; automatic at 78%; midpoint rule.
- Freddie Mac PMMS (Dec 3, 2026): 30-yr 7.21%, 15-yr 6.50%.
"""
import sys, re; sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/us/home-affordability-calculator.html'
CHK = 'December 10, 2026'


def afford(inc, debt, dn, r, y, pt, ins, fr=28, bk=36, pmi=0.0):
    m = inc / 12
    maxH = min(fr / 100 * m, bk / 100 * m - debt) - ins
    if maxH <= 0:
        return None
    i = r / 1200; n = y * 12; t = pt / 1200; q = pmi / 1200
    f = i / (1 - (1 + i) ** -n) if i else 1 / n
    p = (maxH + dn * f) / (f + t); pm = 0
    if p < dn:
        p = min(dn, maxH / t) if t else dn
    elif q > 0 and p - dn > .8 * p:
        p1 = (maxH + dn * (f + q)) / (f + q + t)
        if p1 - dn > .8 * p1:
            p, pm = p1, (p1 - dn) * q
        else:
            p = dn / .2
    loan = max(0, p - dn)
    return dict(price=p, loan=loan, pi=loan * f, tax=p * t, pmi=pm, ins=ins, total=loan * f + p * t + pm + ins,
                front=fr / 100 * m, back=bk / 100 * m, dti=(loan * f + p * t + pm + ins + debt) / m, dp=dn / p if p else 0)


def d0(x): return f'${x:,.0f}'
def rd(x): return f'${round(x / 1000) * 1000:,.0f}'


# ---------- examples (page formula) ----------
BASE = dict(debt=500, r=7.21, y=30, pt=1.1, ins=200)
inc_rows = []
for inc, dn in [(50000, 15000), (75000, 30000), (100000, 50000), (110000, 60000), (150000, 80000), (200000, 120000)]:
    a = afford(inc, BASE['debt'], dn, BASE['r'], 30, 1.1, 200)
    inc_rows.append([d0(inc), d0(dn), rd(a['price']), d0(a['loan']), d0(a['total']) + '/mo', f"{a['dti'] * 100:.1f}%"])
EX = afford(110000, 500, 60000, 7.21, 30, 1.1, 200)
rate_rows = []
for r in [5.5, 6.0, 6.5, 7.0, 7.21, 7.5, 8.0]:
    a = afford(110000, 500, 60000, r, 30, 1.1, 200)
    rate_rows.append([f'{r:g}%', rd(a['price']), d0(a['pi']) + '/mo'])
debt_rows = []
for d in [0, 500, 1000, 1500, 2000]:
    a = afford(110000, d, 60000, 7.21, 30, 1.1, 200)
    b = afford(110000, d, 60000, 7.21, 30, 1.1, 200, 28, 43)
    debt_rows.append([d0(d), rd(a['price']), rd(b['price'])])
tax_rows = []
for t in [0.5, 1.1, 1.8, 2.2]:
    a = afford(110000, 500, 60000, 7.21, 30, t, 200)
    tax_rows.append([f'{t:g}%', rd(a['price']), d0(a['tax']) + '/mo'])
E15 = afford(110000, 500, 60000, 6.50, 15, 1.1, 200)
EPMI = afford(110000, 500, 60000, 7.21, 30, 1.1, 200, pmi=0.5)
E45 = afford(110000, 1500, 60000, 7.21, 30, 1.1, 200, 33, 45)
E50 = afford(150000, 0, 0, 7.21, 30, 1.1, 200)

form = '''<form class="card" id="form" onsubmit="return false"><h2>Your numbers</h2><style>.money::before{content:"$"}</style><label class="f"><span>Gross annual household income</span><div class="money"><input id="inc" inputmode="decimal" value="110,000"></div><small>Before tax, everyone on the loan. Use your W-2 box 1 plus pre-tax deductions, or ask your lender how they count bonus and self-employed income.</small></label><label class="f"><span>Monthly debt payments (car, student, cards)</span><div class="money"><input id="debt" inputmode="decimal" value="500"></div><small>Minimum payments on your credit report. Not rent, utilities or phone.</small></label><label class="f"><span>Down payment</span><div class="money"><input id="dn" inputmode="decimal" value="60,000"></div></label><label class="f"><span>Mortgage rate (%)</span><input id="r" inputmode="decimal" value="7.21"><small>Freddie Mac 30-year average, week of Dec 3, 2026. Use your own quote if you have one.</small></label><label class="f"><span>Term (years)</span><input id="y" inputmode="decimal" value="30"></label><label class="f"><span>Property tax (% of price / year)</span><input id="pt" inputmode="decimal" value="1.1"><small>Look up the rate for your county; it varies a lot by state.</small></label><label class="f"><span>Home insurance + HOA per month</span><div class="money"><input id="ins" inputmode="decimal" value="200"></div></label><label class="f"><span>Housing ratio limit (% of gross income)</span><input id="fr" inputmode="decimal" value="28"></label><label class="f"><span>Total debt ratio limit (% of gross income)</span><input id="bk" inputmode="decimal" value="36"><small>36% is the classic guideline. Fannie Mae allows up to 45% on manually underwritten loans and 50% through its automated system.</small></label><label class="f"><span>PMI rate (% of loan per year, if under 20% down)</span><input id="pmi" inputmode="decimal" value="0"><small>Leave 0 if you put 20% down or don’t know yet. Your lender quotes the real rate.</small></label></form>'''

calc = '''function calc(){const m=num('inc')/12,d=num('debt'),dn=Math.max(0,num('dn')),i=num('r')/1200,n=Math.max(1,num('y'))*12,t=num('pt')/1200,ins=num('ins'),fr=num('fr')/100,bk=num('bk')/100,q=num('pmi')/1200;
 const maxH=Math.min(fr*m,bk*m-d)-ins;if(m<=0||maxH<=0)return big('Affordable home price',usd(0),'Debts and fixed costs already use up the '+Math.round(bk*100)+'% limit');
 const f=i?i/(1-Math.pow(1+i,-n)):1/n;let p=(maxH+dn*f)/(f+t),pm=0;
 if(p<dn)p=t?Math.min(dn,maxH/t):dn;else if(q>0&&p-dn>.8*p){const p1=(maxH+dn*(f+q))/(f+q+t);if(p1-dn>.8*p1){p=p1;pm=(p1-dn)*q}else p=dn/.2}
 const loan=Math.max(0,p-dn),pi=loan*f,tot=pi+p*t+pm+ins,dti=(tot+d)/m,lim=loan>855400?'<p class="note">The loan is above the 2027 baseline conforming limit of $855,400 (2026: $832,750). Outside high-cost counties that makes it a jumbo loan with its own rules.</p>':'';
 return big('Affordable home price',usd(p,0),'Monthly housing '+usd(tot,0))+kv([['Housing limit ('+Math.round(fr*100)+'%)',usd(fr*m,0)],['Total debt limit ('+Math.round(bk*100)+'%)',usd(bk*m,0)],['Down payment share',p?(dn/p*100).toFixed(1)+'%':'—'],['Loan amount',usd(loan,0)],['Principal & interest',usd(pi,0)],['Property tax',usd(p*t,0)],['PMI',usd(pm,0)],['Insurance + HOA',usd(ins,0)],['Total debt-to-income',(dti*100).toFixed(1)+'%','t']])+lim}'''

art = f'''
<h2 id="short">The short answer for 2026</h2>
<p>On a <b>$110,000</b> household income with $500 a month of other debt, $60,000 down and the December 2026 average 30-year rate of 7.21%, the 28/36 guideline points to a home of about <b>{rd(EX['price'])}</b>. The monthly housing bill at that price is about {d0(EX['total'])}: {d0(EX['pi'])} principal and interest, {d0(EX['tax'])} property tax and $200 insurance and HOA.</p>
<p>That number is a ceiling, not a target. It assumes nothing else big changes in your budget, and it uses gross pay, so the bill will feel heavier than 28% once taxes and retirement savings come out of your paycheck.</p>

<h2 id="rule">How the 28/36 rule works</h2>
<p>Lenders look at two ratios. The front-end ratio is your housing payment divided by your gross monthly income. Housing here means PITI – principal, interest, property taxes and homeowners insurance – plus HOA dues and mortgage insurance if you have them. The back-end ratio, usually just called DTI (debt-to-income), adds every other monthly debt on your credit report: car loan, student loans, minimum card payments, personal loans, child support.</p>
<p>The old rule of thumb says keep housing at 28% or less and everything together at 36% or less. The calculator takes whichever limit is tighter. With $110,000 a year you earn $9,167 a month. 28% of that is $2,567. 36% is $3,300, minus your $500 of debts leaves $2,800. The tighter one, $2,567, wins, and the $200 of insurance and HOA comes off the top before the rest goes to the loan and taxes.</p>
<p>Then it works backwards. A higher price means a bigger loan and a bigger tax bill, so the calculator finds the price where principal, interest, tax and (if you entered it) PMI add up exactly to what is left.</p>

<h2 id="limits">What lenders actually allow</h2>
<p>28/36 is a comfort guideline, not a legal cap. Fannie Mae, which buys a large share of U.S. mortgages, sets these maximums in its Selling Guide:</p>
{table(['Loan type', 'Maximum total DTI', 'Notes'], [
    ['Fannie Mae, manually underwritten', '36%', 'Up to 45% if you meet the credit score and cash reserve rules in its eligibility matrix'],
    ['Fannie Mae, Desktop Underwriter (automated)', '50%', 'The automated system weighs your whole file'],
    ['2027 conforming loan limit (most counties)', '$855,400', '2026: $832,750. High-cost ceiling $1,283,100'],
    ['2027 FHA loan limit', '$556,010 to $1,283,100', 'Depends on the county; for case numbers from Jan 1, 2027'],
])}
<p>So a lender may approve you for more than this page shows. Try the calculator with 45% or 50% in the total debt box and you’ll see the jump. Whether you should borrow that much is a different question. At 50% DTI, half your gross pay goes to debt before taxes, food, childcare or a car repair.</p>

<h2 id="examples-h">Home price by income</h2>
<p>All rows use $500 of monthly debts, a 30-year loan at 7.21%, 1.1% property tax and $200 a month for insurance and HOA, with the 28/36 limits. Prices are rounded to the nearest $1,000.</p>
<div id="examples">{table(['Income', 'Down payment', 'Home price', 'Loan', 'Housing cost', 'Total DTI'], inc_rows)}</div>
<p>Notice the last column. Every row lands at or under 28% for housing, but total DTI creeps toward 36% on smaller incomes because the same $500 of debt is a bigger slice of a smaller paycheck. On $50,000 a year the debt limit, not the housing limit, is what holds the price down.</p>

<h2 id="rate">How much the rate changes your budget</h2>
<p>Same household: $110,000 income, $500 debts, $60,000 down, 30 years.</p>
{table(['Rate', 'Home price', 'Principal & interest'], rate_rows)}
<p>Each half point moves the price by roughly $13,000 to $17,000 here. The monthly payment barely changes because the budget is fixed – what changes is how much house that payment buys. That’s why a buyer who was approved in spring can come up short in the fall if rates rise before they lock.</p>
<p>A 15-year loan is the other lever. At the Freddie Mac 15-year average of 6.50%, the same budget buys about {rd(E15['price'])}. Less house, but the loan is gone in half the time and you pay far less interest. If the shorter term fits your budget, take it.</p>

<h2 id="debts">Your other debts cost more house than you think</h2>
<p>Here is the same $110,000 household with different car and student loan payments, first at 36% total DTI, then at 43%.</p>
{table(['Monthly debts', 'Price at 28/36', 'Price at 28/43'], debt_rows)}
<p>Up to about $730 a month of debt (the gap between 36% and 28% of income, $9,167 × 8%) the 28% housing limit is the one that binds, so extra debt changes nothing. Past that point every $100 of monthly payment cuts the price by around $13,000 at today’s rates. Paying off a $400-a-month car loan before you apply can be worth more than saving another $10,000 for the down payment.</p>

<h2 id="tax">Property tax: the number people forget</h2>
<p>Property tax is set by your county and town, and rates differ a lot between states. Use the rate on the county assessor’s or treasurer’s website, or the tax line in the home’s listing, divided by the price.</p>
{table(['Property tax rate', 'Home price', 'Monthly tax'], tax_rows)}
<p>Going from 1.1% to 2.2% costs this household around {d0(afford(110000, 500, 60000, 7.21, 30, 1.1, 200)['price'] - afford(110000, 500, 60000, 7.21, 30, 2.2, 200)['price'])} of buying power. New construction can also be reassessed after the sale, so the seller’s tax bill may be lower than yours will be.</p>

<h2 id="pmi">Under 20% down: PMI</h2>
<p>With a conventional loan and less than 20% down you usually pay private mortgage insurance. It protects the lender, not you, and it’s added to your monthly payment. Rates depend on your credit score and down payment, so the calculator leaves PMI at 0 until you enter the rate from a lender quote.</p>
<p>With 0.5% PMI the example household’s budget drops to about {rd(EPMI['price'])} because part of the payment goes to insurance. If you can reach exactly 20% down instead, the calculator caps the price at five times your down payment and leaves PMI out.</p>
<p>PMI doesn’t last forever. Under federal rules you can ask your servicer to cancel it once the balance falls below 80% of the home’s original value, provided your payments are current. It ends automatically at 78% on the original schedule, and in any case at the midpoint of the loan – year 15 on a 30-year mortgage. FHA loans have their own mortgage insurance with different rules; ask your servicer.</p>

<h2 id="cases">What changes if…</h2>
<h3>…your lender uses 33/45 instead of 28/36</h3>
<p>Take $110,000 income and $1,500 of monthly debts. At 28/36 the price is {rd(afford(110000, 1500, 60000, 7.21, 30, 1.1, 200)['price'])}. With a 33% housing limit and 45% total, it rises to about {rd(E45['price'])}. That is the kind of approval a strong credit score and cash reserves can unlock.</p>
<h3>…you have no down payment saved yet</h3>
<p>A $150,000 household with no other debts and nothing down can carry a loan of about {d0(E50['loan'])} at 28%. In practice most loan programs require some money down, plus closing costs, so the down payment box is the first thing to fill honestly.</p>
<h3>…you pay cash for part of it later</h3>
<p>The calculator spends the down payment you enter on the house. It doesn’t hold back closing costs, moving costs or an emergency fund. Take those out of the number before you type it in.</p>
<h3>…the loan is above the conforming limit</h3>
<p>If the loan comes out above $855,400 (2027) in a county without a higher limit, it’s a jumbo loan. Jumbo lenders often want more down, more reserves and a lower DTI, so lower the ratio boxes when you test that price.</p>

<h2 id="tips">Before you start touring homes</h2>
<p>Run the numbers with your take-home pay too. If housing would be more than about a third of what actually lands in your bank account, the payment will crowd out savings. Remember costs this page doesn’t include: maintenance, repairs, utilities that are higher than in an apartment, and commuting. A common habit is setting aside money every month for repairs from day one.</p>
<p>Get a preapproval from more than one lender and compare their Loan Estimates line by line. You can also check the payment for a specific house in the <a href="/us/mortgage-calculator.html">mortgage calculator</a>, see your ratio in the <a href="/us/debt-to-income-calculator.html">debt-to-income calculator</a> and price PMI in the <a href="/us/pmi-calculator.html">PMI calculator</a>.</p>
'''

FAQ = [
    ('How much house can I afford on $100,000 a year?',
     f'With $500 of monthly debts, $50,000 down, a 7.21% 30-year rate, 1.1% property tax and $200 for insurance and HOA, about {rd(afford(100000, 500, 50000, 7.21, 30, 1.1, 200)["price"])} using the 28/36 rule.'),
    ('How much house can I afford on $75,000 a year?',
     f'About {rd(afford(75000, 500, 30000, 7.21, 30, 1.1, 200)["price"])} with $30,000 down, $500 of debts and a 7.21% rate. With no other debts it rises to about {rd(afford(75000, 0, 30000, 7.21, 30, 1.1, 200)["price"])}.'),
    ('What income do I need for a $400,000 house?',
     'With 10% down ($40,000), a 7.21% 30-year rate, 1.1% property tax and $200 insurance and HOA, the housing bill is about $3,012 a month, so 28% needs roughly $129,000 a year. Lower debts and a bigger down payment bring that down.'),
    ('Is the 28/36 rule still used?',
     'As a guideline, yes. Lenders can go higher: Fannie Mae allows total DTI up to 36% on manually underwritten loans, up to 45% with strong credit and reserves, and up to 50% through its automated Desktop Underwriter.'),
    ('What is the maximum debt-to-income ratio for a mortgage?',
     'For Fannie Mae loans, 50% through Desktop Underwriter and 36% to 45% when underwritten manually. Other loan programs set their own limits.'),
    ('Does the 28% include property taxes and insurance?',
     'Yes. Housing means principal, interest, property taxes and homeowners insurance, plus HOA dues and mortgage insurance if you pay them.'),
    ('How much does a 1% higher mortgage rate cut my budget?',
     f'In the $110,000 example, going from 6.5% to 7.5% lowers the price from {rate_rows[2][1]} to {rate_rows[5][1]} for the same monthly payment.'),
    ('What is the conforming loan limit for 2027?',
     '$855,400 for a one-unit home in most of the U.S., up $22,650 from $832,750 in 2026. In high-cost areas the ceiling is $1,283,100.'),
    ('When does PMI go away?',
     'You can ask to cancel it once your balance is below 80% of the original home value and your payments are current. It ends automatically at 78% of the original value on schedule, or at the halfway point of the loan.'),
    ('Should I use gross or take-home pay?',
     'Lenders use gross (pre-tax) income, so this calculator does too. For your own budget, also check the payment against take-home pay.'),
]

art += '<h2 id="faq" style="margin-top:22px">Frequently asked questions</h2>' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + f'''
<p class="note">Sources (checked {CHK}): <a href="https://selling-guide.fanniemae.com/sel/b3-6-02/debt-income-ratios" rel="nofollow">Fannie Mae Selling Guide B3-6-02, Debt-to-Income Ratios</a>; <a href="https://www.fhfa.gov/news/news-release/fhfa-announces-conforming-loan-limit-for-2027" rel="nofollow">FHFA – Conforming loan limit for 2027 (Nov 24, 2026)</a>; <a href="https://hud.gov/news/hud-no-26-103" rel="nofollow">HUD – FHA 2027 loan limits</a>; <a href="https://www.freddiemac.com/pmms" rel="nofollow">Freddie Mac – Primary Mortgage Market Survey (Dec 3, 2026)</a>; <a href="https://helpwithmybank.gov/help-topics/mortgages-home-equity/private-mortgage-insurance/pmi-removal.html" rel="nofollow">OCC HelpWithMyBank – PMI removal</a>. Examples calculated with this page’s formula. General information, not financial advice; your lender’s numbers decide.</p>'''

TITLE = 'How Much House Can I Afford? 2026 Calculator (28/36 Rule)'
DESC = 'Find your home price from income, debts and down payment at Dec 2026 rates (7.21%). 28/36 rule, lender DTI limits up to 50%, PMI and examples.'

if __name__ == '__main__':
    print(EX, E15['price'], EPMI['price'], E45['price'], E50['loan'])
    out = build(P, TITLE, DESC, art, FAQ, form=form, calc=calc)
    add_top(out, [('By', 'Hong Life Calculators'), ('Checked', CHK), ('Sources', 'Fannie Mae, FHFA, HUD, Freddie Mac, OCC')],
            [('form', 'Calculator'), ('short', 'The short answer'), ('rule', 'The 28/36 rule'), ('limits', 'What lenders allow'),
             ('examples-h', 'Price by income'), ('rate', 'Rate changes'), ('debts', 'Other debts'), ('tax', 'Property tax'),
             ('pmi', 'PMI'), ('cases', 'What changes if…'), ('tips', 'Before you tour'), ('faq', 'FAQ')],
            'On this page', ('#examples', 'en'))
    print(out)
