"""India rent vs buy calculator (2026-12-10). Indian English, Rs/lakh/crore.

Page formula (re-implemented below as sim()): loan = price - down payment; EMI on the loan over the chosen tenure
(standard reducing-balance EMI). Each month: renter's portfolio grows at the monthly equivalent of the yearly return;
if the owner's outgo (EMI while the loan runs + maintenance) is above rent, the renter invests the gap; if rent is
higher, the owner invests the gap in a side pot. Renter starts with down payment + purchase costs (stamp duty,
registration, etc., % of price). Rent and maintenance rise once a year. Buy = price x (1+appreciation)^years
- loan balance + side pot; Rent = portfolio.

Calc fixes vs original: (1) the 20-year loan was hard-coded and the EMI kept being "paid" after the loan was
finished, so for 21+ years the renter kept investing EMI - rent that the owner no longer pays (e.g. 30 years with
defaults: renter Rs 6.58 cr vs owner Rs 3.46 cr before; Rs 7.19 cr vs Rs 5.14 cr after); (2) when rent > EMI the
renter's portfolio was drawn down instead of the owner investing the saving (now a side pot); (3) loan tenure,
purchase-cost % and maintenance are now inputs (ids p,dp,r,rent,ri,ap,inv,y kept; added t, sd, mt);
(4) result shows EMI, the gap, price-to-rent and the lowest down payment allowed by RBI LTV bands.

Official figures checked 10 December 2026:
- RBI press release 4 Dec 2026 (MPC meeting 2-4 Dec 2026), https://www.rbi.org.in/scripts/FS_PressRelease.aspx?prid=64116 :
  policy repo rate raised by 50 bps to 6.00%; SDF 5.75%; MSF and Bank Rate 6.25%.
- RBI Master Circular - Housing Finance, 1 Apr 2025 (RBI/2025-26/16),
  https://www.rbi.org.in/Scripts/BS_ViewMasCirculardetails.aspx?id=12824 : LTV up to Rs 30 lakh <=90%, above Rs 30 lakh
  to Rs 75 lakh <=80%, above Rs 75 lakh <=75%; stamp duty, registration and documentation charges not included in the
  cost of the property, except where the cost does not exceed Rs 10 lakh.
- RBI circular 4 Sep 2019 (RBI/2019-20/53), https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=11677 : all new floating
  rate personal/retail loans (housing etc.) from 1 Oct 2019 linked to an external benchmark (policy repo rate, 3/6-month
  T-bill yield, other FBIL benchmark); reset at least once in three months.
- RBI (Pre-payment Charges on Loans) Directions, 2025, 2 Jul 2025, https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=12878 :
  for loans sanctioned/renewed on or after 1 Jan 2026, no pre-payment charges on floating-rate loans to individuals for
  non-business purposes.
- Income-tax Act, 2025 (tax year 2026-27), incometaxindia.gov.in:
  s.21(6)/(7) https://www.incometaxindia.gov.in/w/section-21-203 : annual value nil for a house occupied for own residence,
  up to two houses; s.22(1)(b),(c),(2),(5) https://www.incometaxindia.gov.in/w/section-22-218 : interest on borrowed capital
  deductible; for s.21(6) properties max Rs 2,00,000 if acquisition/construction completed within five years from end of
  tax year of borrowing (else Rs 30,000); pre-construction interest in five equal instalments; aggregate cap Rs 2,00,000.
  s.202 https://www.incometaxindia.gov.in/w/section-202-78 : new regime (slabs 0/5/10/15/20/25/30% with Rs 4,8,12,16,20,24 lakh
  steps) disallows s.22(1)(b) for s.21(6) properties and Chapter VIII deductions (other than 124(1),(2), 125(2), 146).
  s.123 https://www.incometaxindia.gov.in/w/section-123-96 : Rs 1,50,000 limit for Schedule XV sums;
  Schedule XV https://www.incometaxindia.gov.in/w/schedule-xv-2 : repayment of amount borrowed for a residential house;
  stamp duty, registration fee and transfer expenses; deduction reversed if the house is transferred within five years
  from the end of the tax year in which possession was obtained.
- Maharashtra IGR registration fee table, https://igrmaharashtra.gov.in/pdf/eodb/3.1Registration%20fee%20table.pdf :
  conveyance Rs 100 + Rs 10 per Rs 1,000 above Rs 10,000 (i.e. ~1%), maximum Rs 30,000.
Left out (not verified on an official site today): Maharashtra/Mumbai stamp duty %, Karnataka stamp duty and 2025 registration
fee change, women-buyer concessions, current bank home-loan rates, RBI/NHB house price index growth, city rents/prices.
"""
import sys
sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/in/rent-vs-buy-calculator.html'
CHK = '10 December 2026'


def emi(L, r, n):
    i = r / 1200
    return L * i * (1 + i) ** n / ((1 + i) ** n - 1) if i else L / n


def sim(P, dp=20, r=8.5, rent=25000, ri=5, ap=5, inv=10, y=15, t=20, sd=7, mt=3000):
    d = P * dp / 100; Lo = P - d; n = t * 12; e = emi(Lo, r, n); i = r / 1200
    bal = Lo; port = d + P * sd / 100; side = 0; mi = (1 + inv / 100) ** (1 / 12) - 1; m_ = mt
    for m in range(int(y * 12)):
        pay = 0
        if m < n:
            bal = bal * (1 + i) - e; pay = e
        out = pay + m_
        port *= 1 + mi; side *= 1 + mi
        if out >= rent: port += out - rent
        else: side += rent - out
        if m % 12 == 11:
            rent *= 1 + ri / 100; m_ *= 1 + ri / 100
    bal = max(0, bal)
    home = P * (1 + ap / 100) ** y
    return dict(emi=e, home=home, bal=bal, buy=home - bal + side, rent=port, side=side)


def ind(x):
    s = str(int(round(abs(x))))
    if len(s) > 3:
        h, t = s[:-3], s[-3:]
        parts = []
        while len(h) > 2:
            parts.insert(0, h[-2:]); h = h[:-2]
        if h: parts.insert(0, h)
        s = ','.join(parts) + ',' + t
    return ('−' if x < 0 else '') + '₹' + s


def cr(x):
    a = abs(x)
    v = f'₹{a/1e7:.2f} crore' if a >= 1e7 else f'₹{a/1e5:.1f} lakh'
    return ('−' if x < 0 else '') + v


def maxloan(P):
    return max(min(3e6, .9 * P), min(7.5e6, .8 * P), .75 * P)


def bis(f, lo, hi):
    for _ in range(80):
        m = (lo + hi) / 2
        if f(lo) * f(m) <= 0: hi = m
        else: lo = m
    return m


# ---------- worked numbers (page formula) ----------
S0 = sim(8000000)
GAP0 = S0['rent'] - S0['buy']
BE_AP = bis(lambda a: sim(8000000, ap=a)['buy'] - sim(8000000, ap=a)['rent'], 0, 15)
BE_RENT = bis(lambda x: sim(8000000, rent=x)['buy'] - sim(8000000, rent=x)['rent'], 5000, 100000)

price_rows = []
for pr, rt in [(5000000, 15000), (8000000, 25000), (12000000, 35000), (20000000, 50000)]:
    s = sim(pr, rent=rt)
    w = 'Buy' if s['buy'] > s['rent'] else 'Rent'
    price_rows.append([cr(pr), ind(rt), f'{rt*12/pr*100:.1f}%', f'{pr/(rt*12):.0f}', ind(s['emi']), cr(s['buy']), cr(s['rent']), w])

yr_rows = []
for yy in [5, 10, 15, 20, 25, 30]:
    s = sim(8000000, y=yy)
    yr_rows.append([str(yy), cr(s['buy']), cr(s['rent']), cr(s['buy'] - s['rent'])])

sens_rows = []
for a in [3, 5, 7, 9]:
    row = [f'{a}%']
    for v in [8, 10, 12]:
        s = sim(8000000, ap=a, inv=v)
        g = s['buy'] - s['rent']
        row.append(('Buy ahead by ' if g > 0 else 'Rent ahead by ') + cr(abs(g)))
    sens_rows.append(row)

dp_rows = []
for d in [10, 20, 25, 40]:
    s = sim(8000000, dp=d)
    dp_rows.append([f'{d}%', ind(8000000 * d / 100), ind(s['emi']), cr(s['buy']), cr(s['rent'])])

emi_rows = [[f'{r}%'] + [ind(emi(1e6, r, t * 12)) for t in [15, 20, 25, 30]] for r in [7.5, 8.5, 9.5]]
rate_rows = []
for r in [7.5, 8.5, 9.5]:
    s = sim(8000000, r=r)
    rate_rows.append([f'{r}%', ind(s['emi']), cr(s['buy']), cr(s['rent'])])

ltv_rows = []
for pr in [2500000, 4000000, 6000000, 9000000, 12000000, 20000000]:
    ml = maxloan(pr)
    ltv_rows.append([cr(pr), cr(ml), f'{ml/pr*100:.0f}%', cr(pr - ml), f'{(1-ml/pr)*100:.0f}%'])

# year-1 interest on the default loan (Rs 64 lakh, 8.5%, 20 years)
L0 = 6400000; e0 = emi(L0, 8.5, 240); b = L0; I1 = 0
for _ in range(12):
    it = b * 8.5 / 1200; I1 += it; b = b + it - e0
P1 = L0 - b
S30 = sim(8000000, y=30)
S_T30 = sim(8000000, t=30)
S_NOMT = sim(8000000, mt=0)

# ---------- form + calc ----------
form = '''<form class="card" id="form" onsubmit="return false"><h2>Your numbers</h2><p style="margin:0 0 8px"><a href="/hi/rent-vs-buy-calculator.html" hreflang="hi">हिन्दी में देखें</a></p><style>.money::before{content:"₹"}</style><label class="f"><span>Property price (agreement value)</span><div class="money"><input id="p" inputmode="decimal" value="80,00,000"></div></label><label class="f"><span>Down payment (%)</span><input id="dp" inputmode="decimal" value="20"><small>RBI caps the loan at 90%, 80% or 75% of the price depending on loan size.</small></label><label class="f"><span>Home loan rate (% a year)</span><input id="r" inputmode="decimal" value="8.5"></label><label class="f"><span>Loan tenure (years)</span><input id="t" inputmode="decimal" value="20"></label><label class="f"><span>Stamp duty, registration and other buying costs (% of price)</span><input id="sd" inputmode="decimal" value="7"></label><label class="f"><span>Maintenance + property tax (₹ a month)</span><div class="money"><input id="mt" inputmode="decimal" value="3,000"></div></label><label class="f"><span>Monthly rent for a similar home</span><div class="money"><input id="rent" inputmode="decimal" value="25,000"></div></label><label class="f"><span>Rent increase (% a year)</span><input id="ri" inputmode="decimal" value="5"></label><label class="f"><span>Property price growth (% a year)</span><input id="ap" inputmode="decimal" value="5"></label><label class="f"><span>Return on invested savings (% a year)</span><input id="inv" inputmode="decimal" value="10"></label><label class="f"><span>Years to compare</span><input id="y" inputmode="decimal" value="15"></label></form>'''

calc = '''function calc(){const Lk=x=>(x<0?'−':'')+'₹'+(Math.abs(x)/1e5).toLocaleString('en-IN',{minimumFractionDigits:2,maximumFractionDigits:2})+' lakh';const P=num('p'),dp=P*num('dp')/100,Lo=Math.max(0,P-dp),t=Math.max(1,num('t')||20),n=Math.round(t*12),r=num('r'),e=Lo>0?emi(Lo,r,n):0,y=Math.max(0,num('y')),i=r/1200;
 let bal=Lo,inv=dp+P*(($('sd')?num('sd'):7)/100),side=0,rent=num('rent'),mt=$('mt')?num('mt'):0;const mi=Math.pow(1+num('inv')/100,1/12)-1;
 for(let m=0;m<Math.round(y*12);m++){let pay=0;if(m<n){bal=bal*(1+i)-e;pay=e}const out=pay+mt;inv*=1+mi;side*=1+mi;if(out>=rent)inv+=out-rent;else side+=rent-out;if(m%12==11){rent*=1+num('ri')/100;mt*=1+num('ri')/100}}
 const home=P*Math.pow(1+num('ap')/100,y),buy=home-Math.max(0,bal)+side,w=buy>inv,ml=Math.max(Math.min(3e6,.9*P),Math.min(7.5e6,.8*P),.75*P),pr=num('rent')>0?P/(num('rent')*12):0;
 return big(L.w+' after '+y+' years',w?L.buy:L.rentw,'ahead by '+Lk(Math.abs(buy-inv))+' · EMI '+R(e)+' a month')+kv([[L.b,Lk(buy),w?'pos':''],['  of which home value',Lk(home)],['  minus loan still unpaid',Lk(Math.max(0,bal))],[L.rt,Lk(inv),w?'':'pos'],['Price-to-rent (price ÷ yearly rent)',pr?pr.toFixed(0)+' years':'–'],['Lowest down payment under RBI LTV caps',Lk(P-ml)+' ('+(100-ml/P*100).toFixed(0)+'%)']])}'''

TBLW = lambda i, h, r: f'<div id="{i}">{table(h, r)}</div>'

art = f'''
<h2 id="quick">The short version for 2026</h2>
<p>With the calculator’s starting numbers – an ₹80 lakh flat, 20% down, an 8.5% loan over 20 years, ₹25,000 rent – renting and investing the difference ends about <b>{cr(GAP0)}</b> ahead after 15 years. That is not a rule for everyone. It flips to buying if the flat grows faster than about {BE_AP:.1f}% a year, or if a similar flat would rent for more than about {ind(BE_RENT)} a month.</p>
<p>The cost of borrowing went up this month. On 4 December 2026 the RBI’s Monetary Policy Committee raised the repo rate by 0.50 percentage point to <b>6.00%</b>. Most bank home loans taken since October 2019 at a floating rate are tied to an outside benchmark, such as this repo rate, so many borrowers will see their rate move at the next reset.</p>
{table(['Official figure', 'Value (checked {})'.format(CHK)], [
    ['RBI policy repo rate', '6.00% (from 4 Dec 2026; up 0.50 point)'],
    ['Highest loan as % of price, loan up to ₹30 lakh', '90%'],
    ['Loan above ₹30 lakh up to ₹75 lakh', '80%'],
    ['Loan above ₹75 lakh', '75%'],
    ['Home loan interest deduction, self-occupied house', 'up to ₹2,00,000 a year (old regime only)'],
    ['Principal repayment + stamp duty, with other Schedule XV items', 'up to ₹1,50,000 a year (old regime only)'],
    ['Pre-payment charge on floating-rate home loans (sanctioned from 1 Jan 2026)', 'not allowed'],
    ['Maharashtra registration fee on a sale deed', 'about 1% of value, capped at ₹30,000'],
])}

<h2 id="how">What the calculator compares</h2>
<p>Picture two people with the same savings and the same monthly budget. One buys. The other rents the same kind of flat next door.</p>
<p>The buyer pays the down payment plus stamp duty and registration on day one. Then the EMI and the society maintenance every month. The renter keeps that day-one money and invests it. Every month the renter also invests whatever the buyer is paying above the rent. If rent ever becomes larger than EMI plus maintenance – common once the loan is paid off – it works the other way round, and the buyer invests the saving.</p>
<p>At the end, the buyer owns a flat worth today’s price grown at your appreciation rate, minus any loan still left. The renter owns an investment pot. The bigger number wins.</p>
<p>Two words you’ll see. <b>EMI</b> (equated monthly instalment) is the fixed monthly loan payment that covers interest plus a slice of the loan. <b>Price-to-rent</b> is the price divided by one year’s rent. At ₹80 lakh and ₹25,000 a month it is 80,00,000 ÷ 3,00,000 = about 27 years of rent. The higher it is, the more renting tends to win on paper.</p>

<h2 id="tables">EMI and down payment numbers</h2>
<h3>EMI per ₹10 lakh of loan</h3>
<p>Multiply by your loan size in lakh ÷ 10. A ₹64 lakh loan at 8.5% for 20 years is 6.4 × {ind(emi(1e6,8.5,240))} = {ind(emi(6.4e6,8.5,240))}.</p>
{table(['Rate', '15 years', '20 years', '25 years', '30 years'], emi_rows)}
<p>Stretching the tenure lowers the EMI but not by as much as people hope, and you pay interest for longer. Going from 20 to 30 years at 8.5% cuts the EMI by about 11% while adding ten more years of payments.</p>

<h3 id="ltv">How much the bank can lend you (RBI LTV caps)</h3>
<p>LTV means loan-to-value: the loan as a share of the property’s cost. The RBI sets the ceiling, and banks may lend less. Stamp duty and registration are not counted in the property cost for this test, except for homes costing up to ₹10 lakh. So you must pay them from your own pocket on top of the down payment.</p>
{TBLW('ltvt', ['Property price', 'Highest loan', 'LTV', 'Lowest down payment', 'as %'], ltv_rows)}
<p>Look at the ₹40 lakh row. A 90% loan would be ₹36 lakh, which is above ₹30 lakh, so the 80% cap applies. The best you can get is ₹32 lakh, meaning ₹8 lakh down. Between ₹93.75 lakh and ₹1 crore the loan stays stuck at ₹75 lakh; above ₹1 crore it is 75% of the price.</p>

<h2 id="examples">Worked examples with this calculator</h2>
<h3>Four price levels, 15 years</h3>
<p>Same assumptions everywhere: 20% down, 8.5% for 20 years, 7% buying costs, ₹3,000 maintenance (rising 5% a year), rent up 5% a year, flat up 5% a year, savings earning 10%. Only the price and rent change. Rents here are examples, not survey data.</p>
{TBLW('ex', ['Price', 'Rent / month', 'Rental yield', 'Price-to-rent', 'EMI', 'Buy: net worth', 'Rent: net worth', 'Ahead'], price_rows)}
<p>The ₹2 crore flat at ₹50,000 rent shows the pattern clearly. The yield is only 3%, the EMI is almost three times the rent, and the renter invests that gap for 15 years. When yields are this low, renting where you work and investing is hard to beat on numbers alone.</p>

<h3>Does staying longer help the buyer?</h3>
<p>The ₹80 lakh flat with ₹25,000 rent, compared over different stays:</p>
{table(['Years', 'Buy: net worth', 'Rent: net worth', 'Buy minus rent'], yr_rows)}
<p>With these inputs, no. The gap grows because 10% a year on invested savings beats 5% a year on the flat, and the renter keeps investing. After the loan ends in year 20, the owner pays only maintenance while the renter pays a rent that has kept rising, so the owner starts saving too – you can see the buy column jump between 20 and 30 years. Still, the head start of the investment pot is hard to close.</p>

<h3>The two numbers that decide it</h3>
<p>Property growth and investment return matter more than anything else. Here is the gap after 15 years for the ₹80 lakh flat:</p>
{table(['Flat grows', 'Invest 8%', 'Invest 10%', 'Invest 12%'], sens_rows)}
<p>Buying wins when the flat grows about as fast as your investments would, or faster. A flat at 7% versus savings at 8% puts the buyer ahead. Be honest with yourself here: nobody knows the next 15 years of Pune or Hyderabad prices, and nobody knows equity returns either. Try a pessimistic and an optimistic set and see whether the answer changes.</p>

<h3>Bigger down payment, smaller EMI</h3>
{table(['Down payment', 'Amount', 'EMI', 'Buy: net worth', 'Rent: net worth'], dp_rows)}
<p>A bigger down payment lowers the EMI, so the renter has less to invest each month, but the renter also starts with more money invested. Both sides move up together, and the gap barely shifts. Put down what you can without emptying your emergency fund.</p>

<h3>What a rate change does</h3>
{table(['Loan rate', 'EMI', 'Buy: net worth', 'Rent: net worth'], rate_rows)}
<p>Each 1-point move in the loan rate changes the EMI on a ₹64 lakh loan by roughly ₹4,000 a month. For the buyer the net worth barely changes, because the extra money is spent on interest either way; the renter gains because the bigger EMI means more is invested. After a repo hike, the comparison tilts a little more towards renting.</p>

<h2 id="tax">Tax: what you can and can’t claim</h2>
<p>From tax year 2026-27, the Income-tax Act, 2025 replaced the 1961 Act, and the section numbers changed. The ideas did not. Under the old regime, the owner of a self-occupied house can deduct interest on the home loan up to <b>₹2,00,000</b> a year (the old Section 24(b), now Section 22 of the new Act). Principal repayment, plus the stamp duty and registration fee in the year you pay them, fall within the ₹1,50,000 limit that used to be called Section 80C – now Section 123 with Schedule XV. Sell the house within five years of the end of the tax year you got possession, and the principal and stamp duty deductions are taken back as income.</p>
<p>The new regime is the default, and it allows neither of these for a self-occupied house. If you are on the new regime, the tax benefit is zero, and this calculator, which leaves tax out, is already right for you.</p>
<p>How much does the old regime save? On the default ₹64 lakh loan at 8.5%, interest in the first year is about {ind(I1)} and principal only about {ind(P1)}. Interest is capped at ₹2 lakh, so you claim ₹2 lakh. If your top slab is 30%, that cuts ₹60,000 of tax before cess; at 20%, ₹40,000. Many people already fill the ₹1.5 lakh limit with EPF and PPF, so the principal adds nothing for them.</p>
<p>Two more conditions on the ₹2 lakh: the house must be completed within five years from the end of the tax year in which you borrowed, otherwise the cap is ₹30,000. And interest paid during construction is claimed in five equal parts starting from the year the house is ready.</p>

<h2 id="buying-costs">Buying costs people forget</h2>
<p>Stamp duty is a state tax, and every state sets its own rate, sometimes with a lower rate for women buyers or a cess in metro areas. Registration is a separate fee. In Maharashtra the registration fee on a sale deed works out to about 1% of the value with a cap of ₹30,000, per the Department of Registration and Stamps fee table. Check your state’s IGR website or ask the sub-registrar’s office for the current stamp duty; the calculator’s 7% is only a placeholder that also covers legal fees, brokerage and the loan processing fee.</p>
<p>Then come the running costs. Society maintenance, the municipal property tax, a sinking fund, home insurance and the odd repainting. A renter pays none of these. The calculator puts them in one monthly figure. Leaving it at ₹0 instead of ₹3,000 moves the renter’s result from {cr(S0['rent'])} to {cr(S_NOMT['rent'])} – a reminder that small monthly costs add up over 15 years.</p>
<p>Under-construction flats add more: GST on the price, pre-EMI interest while you also pay rent, and the risk of delay. Our comparison assumes a ready flat you move into on day one.</p>

<h2 id="what-if">What changes if…</h2>
<h3>…you take a 30-year loan instead of 20</h3>
<p>The EMI on ₹64 lakh drops from {ind(S0['emi'])} to {ind(S_T30['emi'])}. After 15 years the buyer still owes {cr(S_T30['bal'])} instead of {cr(S0['bal'])}, so the buyer’s net worth falls to {cr(S_T30['buy'])}. A longer tenure helps cash flow, not wealth.</p>
<h3>…you prepay the loan</h3>
<p>For floating-rate home loans sanctioned or renewed from 1 January 2026, the RBI does not allow banks to charge a pre-payment penalty to individual borrowers. So paying a bonus into the loan is free. It is a good idea when your loan rate is higher than what you can safely earn elsewhere after tax.</p>
<h3>…the renter doesn’t actually invest</h3>
<p>This is the weak spot in every rent-vs-buy calculator. The renting side only wins if the gap between EMI and rent goes into a SIP or PPF every single month. If it gets spent, buying wins by default, because an EMI is forced saving. Set the investment return to 0% to see that case.</p>
<h3>…you plan to move city in five years</h3>
<p>Short stays are where renting is strongest. After 5 years the default flat leaves the buyer with {cr(sim(8000000, y=5)['buy'])} against {cr(sim(8000000, y=5)['rent'])} for the renter, before the cost of selling. Stamp duty is gone the day you buy, and most of the early EMIs go to interest.</p>

<h2 id="view">A plain opinion</h2>
<p>Buy when you expect to stay put for a long time, the EMI is comfortable on one salary, and the flat is where you actually want to live – the security of not facing a landlord’s notice is worth something the calculator can’t price. Rent when you might move for work, when the price-to-rent ratio is above 30 or so, or when buying would wipe out your emergency fund. Neither choice is a mistake if you invest the difference.</p>
'''

FAQ = [
    ('Is it better to rent or buy a house in India in 2026?', f'It depends on price-to-rent, how long you stay and what you earn on savings. With an ₹80 lakh flat, ₹25,000 rent, an 8.5% loan and 10% returns, renting and investing ends about {cr(GAP0)} ahead after 15 years; if the flat grows by about {BE_AP:.1f}% a year or more, buying catches up.'),
    ('What is the RBI repo rate now?', '6.00%. The Monetary Policy Committee raised it by 0.50 percentage point on 4 December 2026. The standing deposit facility rate is 5.75% and the marginal standing facility rate is 6.25%.'),
    ('Will my home loan EMI go up after the repo rate hike?', 'If your floating-rate loan is linked to the repo rate, the rate is reset at least once every three months under RBI rules, so it usually rises at the next reset. Some banks lengthen the tenure instead of raising the EMI, so ask yours which it did.'),
    ('How much down payment do I need for a home loan in India?', 'Under RBI rules a bank can lend at most 90% of the property cost for loans up to ₹30 lakh, 80% for loans above ₹30 lakh up to ₹75 lakh, and 75% above ₹75 lakh. Stamp duty and registration are extra and not financed, except for homes costing up to ₹10 lakh.'),
    ('What is the EMI on a ₹50 lakh home loan?', f'At 8.5% for 20 years about {ind(emi(5e6,8.5,240))} a month; at 7.5% about {ind(emi(5e6,7.5,240))}; at 9.5% about {ind(emi(5e6,9.5,240))}.'),
    ('Can I claim home loan interest under the new tax regime?', 'Not for a self-occupied house. The ₹2 lakh interest deduction and the ₹1.5 lakh deduction for principal and stamp duty are available only if you opt for the old regime under the Income-tax Act, 2025.'),
    ('Is Section 24(b) still there under the new Income-tax Act?', 'The rule is the same but the number changed. From tax year 2026-27 the home loan interest deduction is in Section 22 of the Income-tax Act, 2025, and the old 80C is Section 123 with Schedule XV.'),
    ('What is a good price-to-rent ratio for buying?', 'There is no official cut-off. As a rough guide, the lower it is the better buying looks. In the examples on this page a ratio of about 27 to 33 years left renting ahead when savings earn 10%.'),
    ('Are there prepayment charges on a home loan?', 'For floating-rate loans to individuals for non-business purposes sanctioned or renewed from 1 January 2026, RBI rules do not allow pre-payment charges. Fixed-rate loans can still carry them, so read your sanction letter.'),
    ('Does the calculator include stamp duty and maintenance?', 'Yes. Enter buying costs as a % of the price (stamp duty, registration, legal and broker fees) and maintenance plus property tax as a monthly amount. Tax benefits and the cost of selling are not included.'),
]

art += '<h2 id="faq" style="margin-top:22px">Frequently asked questions</h2>' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + f'''
<p class="note">Sources (checked {CHK}): <a href="https://www.rbi.org.in/scripts/FS_PressRelease.aspx?prid=64116" rel="nofollow">RBI – Monetary Policy Statement, 4 Dec 2026</a>; <a href="https://www.rbi.org.in/Scripts/BS_ViewMasCirculardetails.aspx?id=12824" rel="nofollow">RBI – Master Circular, Housing Finance (LTV)</a>; <a href="https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=11677" rel="nofollow">RBI – External benchmark based lending</a>; <a href="https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=12878" rel="nofollow">RBI – Pre-payment Charges on Loans Directions, 2025</a>; Income Tax Department – Income-tax Act, 2025 <a href="https://www.incometaxindia.gov.in/w/section-21-203" rel="nofollow">s.21</a>, <a href="https://www.incometaxindia.gov.in/w/section-22-218" rel="nofollow">s.22</a>, <a href="https://www.incometaxindia.gov.in/w/section-123-96" rel="nofollow">s.123</a>, <a href="https://www.incometaxindia.gov.in/w/schedule-xv-2" rel="nofollow">Schedule XV</a>, <a href="https://www.incometaxindia.gov.in/w/section-202-78" rel="nofollow">s.202</a>; <a href="https://igrmaharashtra.gov.in/pdf/eodb/3.1Registration%20fee%20table.pdf" rel="nofollow">Maharashtra IGR – registration fee table</a>. Examples calculated with this page’s formula. Estimates only, not financial or tax advice.</p>'''

TITLE = 'Rent vs Buy Calculator India 2026 – EMI vs Rent, Repo 6%'
DESC = 'Rent or buy a home in India? Compare EMI vs rent, RBI LTV down payment, stamp duty and returns. Repo rate 6% (Dec 2026); ₹2 lakh tax rule explained.'

out = build(P, TITLE, DESC, art, FAQ, form=form)
# original calc() is followed directly by "const run=" (no blank line), so replace it here
_h = open(out, encoding='utf-8').read()
_i = _h.index('function calc(){'); _j = _h.index('\nconst run=', _i)
_h = _h[:_i] + calc + _h[_j:]
open(out, 'w', encoding='utf-8').write(_h)
add_top(out, [('By', 'Hong Life Calculators'), ('Checked', CHK), ('Sources', 'RBI, Income Tax Department, Maharashtra IGR')],
        [('quick', 'Short version for 2026'), ('how', 'What it compares'), ('tables', 'EMI and down payment'), ('ltv', 'RBI LTV caps'),
         ('examples', 'Worked examples'), ('tax', 'Tax rules'), ('buying-costs', 'Buying costs'), ('what-if', 'What changes if…'),
         ('view', 'A plain opinion'), ('faq', 'FAQ')], views=('#ex', 'en'))
print(out)
