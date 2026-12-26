"""/ca/car-loan-calculator.html — Canada car loan with GST/HST/PST, enriched 2026-12-17. Canadian English, CAD.

Page formula (inline calc(), Python port below): taxable = price − trade-in; sales tax = taxable × (HST, or 5 % GST + PST/QST/RST);
B.C. PST tier chosen on the price before the trade-in; amount financed L = price + tax − trade-in − down payment;
payment = L·i / (1 − (1+i)^−n), i = annual rate / 12; total interest = payment × n − L; biweekly ≈ monthly × 12 / 26.

Calculator changes (input ids p, t, d, r, m, pv kept):
- Added a checkbox id "ev" (electric / plug-in hybrid). In B.C. it switches the PST to the ZEV tiers from PST Bulletin 308
  (7 % below $75,000, 8 %, 9 %, 10 % to $124,999.99, 15 %, 20 %); before, an EV between $55,000 and $77,000 was charged
  1–3 points too much PST. Other provinces are unaffected (no EV-specific sales-tax rate there).
- Added output rows: "Tax saved by your trade-in" and a note when the price is over $100,000 (federal luxury tax not included).
- Rates checked: GST/HST/PST/QST all match CRA's table (NS 14 % since April 1, 2025); B.C. gas-vehicle tiers match Bulletin 308.
  No change needed. The calc is inline on this page only (grep of /ca found no other page with this calc), so no patch script.

Official sources checked 17 December 2026:
- CRA, GST/HST calculator (and rates), https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/gst-hst-businesses/charge-collect-which-rate/calculator.html :
  from April 1, 2025: AB 5 %, BC 5 % + 7 % PST, MB 5 % + 7 % PST, NB 15 %, NL 15 %, NT 5 %, NS 14 % (15 % to March 31, 2025),
  NU 5 %, ON 13 %, PE 15 %, QC 5 % + 9.975 % QST, SK 5 % + 6 % PST, YT 5 %.
- CRA, GST/HST in special cases (trade-ins), https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/gst-hst-businesses/charge-collect-special-cases.html :
  when the person trading in is not a registrant, GST/HST is charged on the net amount (price − trade-in allowance);
  example: Manitoba dealer, $25,000 car, $10,000 trade-in, GST on $15,000.
- B.C. Ministry of Finance, Bulletin PST 308 PST on Vehicles (revised August 2026),
  https://www2.gov.bc.ca/assets/gov/taxes/sales-taxes/publications/pst-308-vehicles.pdf :
  from a registrant: <$55,000 7 %, $55,000–55,999.99 8 %, $56,000–56,999.99 9 %, $57,000–124,999.99 10 %, $125,000–149,999.99 15 %,
  $150,000+ 20 %; private sale 12 % up to $124,999.99 (then 15 %/20 %) on the greater of price or average wholesale value;
  ZEV (after Feb 22, 2022, until Feb 22, 2027): 7 % below $75,000, 8 %, 9 %, 10 % from $77,000, 15 %, 20 %; used ZEV exemption ended
  April 30, 2025; purchase price = price before trade-in or down payment; trade-in reduces the taxable purchase price (if tax-paid).
- Saskatchewan Ministry of Finance, PST-18 (revised February 2025) and PST-78 Private Vehicle Sales (revised August 2026):
  dealer sales taxed on the selling price less a Saskatchewan tax-paid trade-in; examples at 6 %; private used vehicles $5,000 or
  less (and Red Book value not over $5,000) exempt, otherwise tax on the whole price (greater of bill of sale or Red Book).
- Ontario, Buy or sell a used vehicle in Ontario, https://www.ontario.ca/page/buy-or-sell-used-vehicle-ontario :
  private buyer pays 13 % RST at ServiceOntario on the greater of price or wholesale value; family gift exemption; register within 6 days.
- FCAC, Financial risks when buying a car (modified 2025-10-14), https://www.canada.ca/en/financial-consumer-agency/services/loans/financing-car/risks.html :
  new car may be worth ~25 % less after 1 year; long loans = 72 months or more; $25,000 at 5 %: $1,974 interest over 36 months vs
  $4,681 over 84 (our formula gives $1,973.81 and $4,681.21).
- Finance Canada, Nov 12, 2026 release on the luxury tax, https://www.canada.ca/en/department-finance/news/2026/11/government-of-canada-adjusts-the-taxable-value-threshold-for-zero-emission-vehicles.html :
  vehicles over $100,000: lesser of 10 % of value or 20 % of the amount over $100,000; proposed $150,000 threshold for fully
  electric/hydrogen vehicles (proposal, needs Parliament).
Left out (could not verify today): Manitoba RST vehicle rules (gov.mb.ca blocked; only the 7 % rate from CRA's table is used),
Revenu Québec trade-in / private-sale QST rules (site blocked), dealer fees and their taxation, typical car-loan interest
rates and the Bank of Canada policy rate (not needed for the page), provincial private-sale rules in other provinces.
"""
import sys
sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/ca/car-loan-calculator.html'
CHK = 'December 17, 2026'

HST = {'ON': .13, 'NS': .14, 'NB': .15, 'NL': .15, 'PE': .15}
PST = {'BC': 0, 'MB': .07, 'SK': .06, 'QC': .09975}
NAMES = {'AB': 'Alberta', 'BC': 'British Columbia', 'MB': 'Manitoba', 'NB': 'New Brunswick', 'NL': 'Newfoundland and Labrador',
         'NT': 'Northwest Territories', 'NS': 'Nova Scotia', 'NU': 'Nunavut', 'ON': 'Ontario', 'PE': 'Prince Edward Island',
         'QC': 'Quebec', 'SK': 'Saskatchewan', 'YT': 'Yukon'}


def bcpst(v, ev=False):
    if ev:
        return .07 if v < 75000 else .08 if v < 76000 else .09 if v < 77000 else .10 if v < 125000 else .15 if v < 150000 else .20
    return .07 if v < 55000 else .08 if v < 56000 else .09 if v < 57000 else .10 if v < 125000 else .15 if v < 150000 else .20


def rate(c, p, ev=False):
    return HST.get(c) or (.05 + (bcpst(p, ev) if c == 'BC' else PST.get(c, 0)))


def loan(p, c='ON', tr=0, d=5000, r=6.99, n=60, ev=False):
    rt = rate(c, p, ev)
    tx = max(0, p - tr) * rt
    L = max(0, p + tx - tr - d)
    i = r / 1200
    pm = L * i / (1 - (1 + i) ** -n) if i else L / n
    return dict(rate=rt, tax=tx, L=L, pm=pm, int=pm * n - L, total=pm * n + d + tr, bw=pm * 12 / 26, saved=tr * rt)


def m(x, dp=0):
    return ('−' if round(x, dp) < 0 else '') + '$' + f'{abs(x):,.{dp}f}'


def pc(x, dp=2):
    s = f'{x * 100:.{dp}f}'.rstrip('0').rstrip('.')
    return s + '%'


D = loan(40000)                       # calculator default
PROV = []
for c in ['ON', 'NS', 'NB', 'NL', 'PE', 'QC', 'MB', 'SK', 'BC', 'AB', 'NT', 'NU', 'YT']:
    x = loan(40000, c)
    PROV.append([NAMES[c], pc(x['rate'], 3), m(x['tax']), m(x['L']), m(x['pm'], 2), m(x['int'])])
TERMS = []
for n in (36, 48, 60, 72, 84):
    x = loan(40000, n=n)
    TERMS.append([f'{n} months ({n // 12} years)', m(x['pm'], 2), m(x['int']), m(x['total'])])
RATES = []
for r in (0, 3.99, 5.99, 6.99, 8.99, 11.99):
    x = loan(40000, r=r)
    RATES.append([pc(r / 100), m(x['pm'], 2), m(x['int'])])
TR = loan(40000, tr=10000)            # Ontario $10,000 trade-in
BCG = loan(60000, 'BC', d=10000, n=72, r=6.49)
BCE = loan(60000, 'BC', d=10000, n=72, r=6.49, ev=True)
QC = loan(30000, 'QC', d=2000, n=72, r=7.99)
AB = loan(35000, 'AB', d=3000, n=60, r=6.99)
USED = loan(18000, 'NS', d=2000, n=48, r=9.99)
SK = loan(45000, 'SK', tr=8000, d=0, n=72, r=6.99)
BC55 = loan(54999, 'BC', d=0); BC56 = loan(55000, 'BC', d=0)
F36 = loan(25000, 'AB', d=25000 * 1.05 - 25000, r=5, n=36)  # financed exactly $25,000
F84 = loan(25000, 'AB', d=25000 * 1.05 - 25000, r=5, n=84)
assert abs(F36['int'] - 1973.81) < .02 and abs(F84['int'] - 4681.21) < .02
print('default', {k: round(v, 2) for k, v in D.items()})

EX = [
    ['$40,000 car, Ontario, $5,000 down, 6.99%, 60 months (the default)', m(D['tax']), m(D['L']), m(D['pm'], 2), m(D['int'])],
    ['Same car with a $10,000 trade-in', m(TR['tax']), m(TR['L']), m(TR['pm'], 2), m(TR['int'])],
    ['$60,000 gas SUV, B.C., $10,000 down, 6.49%, 72 months', m(BCG['tax']), m(BCG['L']), m(BCG['pm'], 2), m(BCG['int'])],
    ['Same price, electric, B.C.', m(BCE['tax']), m(BCE['L']), m(BCE['pm'], 2), m(BCE['int'])],
    ['$30,000 car, Quebec, $2,000 down, 7.99%, 72 months', m(QC['tax']), m(QC['L']), m(QC['pm'], 2), m(QC['int'])],
    ['$35,000 truck, Alberta, $3,000 down, 6.99%, 60 months', m(AB['tax']), m(AB['L']), m(AB['pm'], 2), m(AB['int'])],
    ['$45,000 pickup, Saskatchewan, $8,000 trade-in, 6.99%, 72 months', m(SK['tax']), m(SK['L']), m(SK['pm'], 2), m(SK['int'])],
    ['$18,000 used car from a dealer, Nova Scotia, $2,000 down, 9.99%, 48 months', m(USED['tax']), m(USED['L']), m(USED['pm'], 2), m(USED['int'])],
]

calc = r'''function calc(){const p=num('p'),tr=num('t'),c=$('pv').value,ev=!!($('ev')&&$('ev').checked),tx=Math.max(0,p-tr);
 const bcz=v=>v<75000?.07:v<76000?.08:v<77000?.09:v<125000?.10:v<150000?.15:.20;
 let rate=HST[c]||.05+(c==='BC'?(ev?bcz(p):bcpst(p)):(PST[c]||0));
 const tax=tx*rate,L=Math.max(0,p+tax-tr-num('d')),i=num('r')/1200,n=+$('m').value,pm=i?L*i/(1-Math.pow(1+i,-n)):L/n;
 const rows=[['Sales tax ('+pc(rate,2)+')',cad(tax,0),'neg'],['Amount financed',cad(L,0)],['Total interest',cad(pm*n-L,0),'neg'],['Total cost of the car',cad(pm*n+num('d')+tr,0),'t'],['Biweekly payment (approx.)',cad2(pm*12/26)]];
 if(tr>0)rows.splice(1,0,['Tax saved by your trade-in',cad(Math.min(tr,p)*rate,0),'pos']);
 if(p>100000)rows.push(['Federal luxury tax (over $100,000)','not included','neg']);
 return big('Monthly payment',cad2(pm),n+' months at '+num('r')+'%')+kv(rows)}'''

ORIG_SEL_END = '<option value="YT">Yukon</option></select></label>'
form_src = open('/tmp/hl_orig/ca/car-loan-calculator.html' if len(sys.argv) < 2 else sys.argv[1], encoding='utf-8').read()
import re
form = re.search(r'<form class="card" id="form".*?</form>', form_src, re.S).group(0)
assert ORIG_SEL_END in form
form = form.replace(ORIG_SEL_END, ORIG_SEL_END + '<label class="chk"><input type="checkbox" id="ev"> Electric or plug-in hybrid (changes the B.C. PST rate only)</label>', 1)

FAQ = [
    ('What is the monthly payment on a $40,000 car in Ontario?',
     f'With $5,000 down, 6.99% interest and a 60-month term, about <b>{m(D["pm"], 2)}</b> a month. That includes 13% HST of {m(D["tax"])} rolled into the loan. You would pay about {m(D["int"])} in interest over five years.'),
    ('Do you pay sales tax on the full price of a car if you trade one in?',
     f'No, when you buy from a dealer the GST/HST is charged on the price minus the trade-in allowance, and B.C. and Saskatchewan do the same for their PST when the trade-in was tax-paid. On a $40,000 car in Ontario, a $10,000 trade-in saves {m(TR["saved"])} of HST.'),
    ('How much is tax on a car in Ontario?',
     '13% HST on the price after any trade-in when you buy from a dealer. If you buy a used car from a private seller, you pay 13% retail sales tax at ServiceOntario on the purchase price or the wholesale value, whichever is higher.'),
    ('What is the PST on a car in B.C.?',
     'From a dealer, 7% under $55,000, then 8%, 9% and 10% as the price passes $55,000, $56,000 and $57,000, 15% from $125,000 and 20% from $150,000. Plus 5% GST. Electric and plug-in hybrid cars keep the 7% rate up to $75,000 until February 22, 2027. A private sale is taxed at 12%.'),
    ('Which province has the lowest tax on a car?',
     'Alberta and the three territories: only the 5% GST. On a $40,000 car that is $2,000, against $6,000 in New Brunswick, Newfoundland and Labrador or P.E.I., where the HST is 15%.'),
    ('Is a 72- or 84-month car loan a bad idea?',
     f'It lowers the payment but costs more. On the default $40,000 Ontario car, going from 60 to 84 months drops the payment to {TERMS[4][1]} but raises the interest to {TERMS[4][2]}. The Financial Consumer Agency of Canada calls 72 months or more a long-term loan and suggests the shortest term you can afford.'),
    ('Do I pay GST on a used car bought privately?',
     'No. A private seller who is not a GST/HST registrant does not charge GST or HST. Your province may still charge its own tax when you register the car, as Ontario (13% RST), B.C. (12% PST) and Saskatchewan do.'),
    ('Is the luxury tax included?',
     'No. Cars priced over $100,000 also carry the federal luxury tax, the lesser of 10% of the value or 20% of the amount above $100,000. The calculator flags it but does not add it.'),
    ('Is the biweekly payment the same as paying half the monthly amount?',
     f'Not exactly. The calculator shows the monthly payment spread over 26 payments a year, {m(D["bw"], 2)} on the default loan. Paying exactly half the monthly amount every two weeks adds up to 13 monthly payments a year and pays the loan off sooner.'),
    ('Should I put the sales tax in the loan or pay it up front?',
     f'Paying it up front is cheaper. In the default Ontario example the {m(D["tax"])} of HST is part of the loan, and at 6.99% over five years it carries about {m(D["tax"] * D["int"] / D["L"])} of interest by itself.'),
]

art = f'''
<p>A car loan in Canada is mostly about two numbers you can't see on the window sticker: the sales tax for your province and the interest. On a $40,000 car in Ontario with $5,000 down, the tax adds {m(D["tax"])}, and at 6.99% over 60 months the payment comes to <b>{m(D["pm"], 2)}</b> a month. Change the province, the trade-in or the term above and the result updates as you type.</p>

<h2 id="how">How the payment is worked out</h2>
<p>Take the default numbers. The car costs $40,000. Ontario charges 13% HST, so the tax is $5,200. You put $5,000 down, which leaves {m(D["L"])} to borrow. That figure is the amount financed, meaning the part of the price, tax included, that the lender pays for you.</p>
<p>The lender then spreads that amount over 60 equal monthly payments. Each payment covers that month's interest first (6.99% ÷ 12, about 0.58% of what you still owe) and the rest pays down the balance. Early payments are mostly interest. Later ones are mostly principal, which is the money you actually borrowed.</p>
<p>Written out, the payment is L × i ÷ (1 − (1 + i)<sup>−n</sup>), where L is the amount financed, i the monthly rate and n the number of months. It is the same formula a bank or dealer uses for a fixed-rate loan. A quick check: the Financial Consumer Agency of Canada gives the example of $25,000 at 5%, which costs $1,974 of interest over 36 months and $4,681 over 84 months. This calculator gets {m(F36["int"], 2)} and {m(F84["int"], 2)}.</p>

<h2 id="tax">Sales tax on a car in each province (2026)</h2>
<p>When you buy from a dealer, the dealer charges the sales tax and it goes on the bill of sale. In five provinces that is one harmonized tax (HST). Elsewhere it is the 5% federal GST plus a provincial tax, or GST alone.</p>
{table(['Province or territory', 'Tax on a dealer purchase', 'Notes'], [
    ['Ontario', '13% HST', 'Private used sale: 13% RST at ServiceOntario'],
    ['Nova Scotia', '14% HST', 'Down from 15% on April 1, 2025'],
    ['New Brunswick, Newfoundland and Labrador, P.E.I.', '15% HST', ''],
    ['Quebec', '5% GST + 9.975% QST', 'Total 14.975%'],
    ['Manitoba', '5% GST + 7% RST', 'Total 12%'],
    ['Saskatchewan', '5% GST + 6% PST', 'Private used sale over $5,000 taxed at registration'],
    ['British Columbia', '5% GST + 7% to 20% PST', 'PST rate depends on the price; private sale 12%'],
    ['Alberta, Yukon, N.W.T., Nunavut', '5% GST', 'No provincial sales tax'],
])}
<p>The gap is bigger than it looks. On the same $40,000 car, a buyer in Alberta pays $2,000 of tax and a buyer in New Brunswick pays $6,000. Since most people finance the tax too, the difference also earns interest for the lender.</p>

<h3>B.C.'s price tiers</h3>
<p>B.C. is the only province where the PST rate climbs with the price. Under the province's PST Bulletin 308, a vehicle bought from a dealer is taxed at 7% under $55,000, 8% from $55,000, 9% from $56,000, 10% from $57,000 to $124,999.99, 15% from $125,000 and 20% from $150,000. The tier is set by the purchase price before any trade-in or down payment, and the rate is then applied to the price after the trade-in. The step is sharp: a $54,999 car pays {m(BC55["tax"] - 54999 * .05)} of PST, a $55,000 car pays {m(BC56["tax"] - 55000 * .05)}. If you are near a line, a small discount from the dealer can save more than it looks.</p>
<p>Electric cars, plug-in hybrids and hydrogen vehicles get their own scale: 7% under $75,000, then 8%, 9% and 10% from $77,000, with the same 15% and 20% rates at the top. The bulletin says these ZEV rates run until February 22, 2027 and then go back to the regular tiers. Tick the electric box in the calculator to use them. Regular hybrids that don't plug in don't qualify.</p>

<h3>Your trade-in cuts the tax</h3>
<p>The CRA's rule is simple: when an individual trades in a car to a dealer, GST/HST is charged on the net amount, the price minus the trade-in allowance. Its own example is a $25,000 car with a $10,000 trade-in, taxed on $15,000. B.C. and Saskatchewan follow the same idea for their PST, as long as the car you trade in was tax-paid. On the default Ontario car, a $10,000 trade-in saves <b>{m(TR["saved"])}</b> of HST. That is a real reason to trade in at the dealer instead of selling privately, unless a private buyer pays you clearly more than that.</p>

<h2 id="examples">Worked examples</h2>
<p>Each row uses the calculator as it is. "Tax" is the sales tax charged by the dealer; "Financed" is the loan after the down payment and trade-in.</p>
<div id="ex-table">{table(['Situation', 'Tax', 'Financed', 'Monthly', 'Total interest'], EX)}</div>
<h3>The same SUV, gas or electric, in B.C.</h3>
<p>A $60,000 gas SUV in Vancouver sits in the 10% PST tier, so the tax is 15% in total: {m(BCG["tax"])}. The electric version at the same price stays at 7% PST because it is under $75,000, so the tax is {m(BCE["tax"])}. That {m(BCG["tax"] - BCE["tax"])} difference also shows up in the payment, {m(BCG["pm"] - BCE["pm"], 2)} a month less over six years.</p>
<h3>Saskatchewan pickup with a trade-in</h3>
<p>A farmer near Saskatoon trades a tax-paid truck worth $8,000 toward a $45,000 pickup and puts nothing else down. GST and PST together are 11% of $37,000, or {m(SK["tax"])}. Over 72 months at 6.99% the payment is {m(SK["pm"], 2)}.</p>
<h3>Used car from a dealer in Nova Scotia</h3>
<p>Used cars sold by a dealer are taxed like new ones. An $18,000 used sedan in Halifax with $2,000 down pays 14% HST, {m(USED["tax"])}. Used-car loans often carry higher rates; at 9.99% over four years the interest is {m(USED["int"])}.</p>

<h2 id="province">Same car, every province</h2>
<p>Here is the default loan ($40,000 car, $5,000 down, 6.99%, 60 months, no trade-in) in each province and territory. Only the tax changes.</p>
{table(['Province', 'Tax rate', 'Tax', 'Financed', 'Monthly', 'Interest'], PROV)}

<h2 id="term">How long should a car loan be?</h2>
<p>Dealers like to quote the payment, and stretching the term is the easiest way to make it smaller. Here is the default Ontario loan at different terms.</p>
{table(['Term', 'Monthly', 'Total interest', 'Total cost'], TERMS)}
<p>Going from 60 to 84 months lowers the payment by about {m(loan(40000)["pm"] - loan(40000, n=84)["pm"], 0)} but adds about {m(loan(40000, n=84)["int"] - D["int"])} of interest. The bigger risk is negative equity, which means owing more than the car is worth. The FCAC says a new car may lose about 25% of its value in the first year. On a seven-year loan you pay the balance down slowly, so for years the car can be worth less than the loan. If you need to sell or the car is written off, you still owe the difference. My view: pick the shortest term whose payment you can live with, and treat 84 months as a warning sign that the car is too expensive.</p>

<h2 id="rate">What the interest rate does</h2>
<p>Same $40,000 Ontario car, $5,000 down, 60 months, different rates. A 0% rate usually comes from the manufacturer's finance arm on new models; it can come with a higher price or no cash rebate, so compare both offers.</p>
{table(['Rate', 'Monthly', 'Total interest'], RATES)}
<p>Every 2 points of rate on this loan is worth roughly {m(loan(40000, r=8.99)["int"] - D["int"])} over five years. Getting a pre-approval from your bank or credit union before you go to the dealer gives you a number to beat.</p>

<h2 id="private">Buying privately instead of from a dealer</h2>
<p>A private seller who is not registered for GST/HST does not charge GST or HST. Your province may still collect its own tax when you register the car:</p>
<ul>
<li><b>Ontario:</b> 13% retail sales tax, paid at ServiceOntario, on the purchase price or the wholesale value, whichever is higher. A gift from close family is exempt with a sworn statement. You have 6 days to register.</li>
<li><b>British Columbia:</b> 12% PST up to $124,999.99, on the greater of the price or the average wholesale value, collected at ICBC registration.</li>
<li><b>Saskatchewan:</b> no PST if the price is $5,000 or less and the Red Book value is not over $5,000. Above that, PST applies to the whole price, collected by SGI or the licence issuer.</li>
</ul>
<p>The calculator assumes you buy from a dealer, so its tax line will be wrong for a private sale. Work out the provincial tax from the rules above, and keep in mind it is usually paid in cash at registration, not rolled into a dealer loan.</p>

<h2 id="luxury">Cars over $100,000</h2>
<p>The federal luxury tax applies to passenger vehicles priced over $100,000. It is the lesser of 10% of the full value or 20% of the amount above $100,000, so a $120,000 car pays $4,000. In November 2026 Ottawa proposed raising the threshold to $150,000 for fully electric and hydrogen vehicles; that still needs Parliament. The calculator does not add the luxury tax. Use the <a href="/ca/luxury-tax-calculator.html">luxury tax calculator</a> and add the result to the price.</p>

<h2 id="tips">Before you sign</h2>
<p>Ask the dealer for the amount financed and the total cost of borrowing in writing, and compare them with the result above. If the numbers differ, something has been added: extended warranty, rust protection, gap insurance, fees. Each of those is taxed and financed too. Put the tax in your down payment if you can. And never roll negative equity from your old car into a new loan just to keep the payment the same; you end up paying interest on a car you no longer own.</p>

<h2 id="faq" style="margin-top:22px">Frequently asked questions</h2>
''' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + f'''
<p class="note">Sources (checked {CHK}): <a href="https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/gst-hst-businesses/charge-collect-which-rate/calculator.html" rel="nofollow">CRA – GST/HST rates by province</a>; <a href="https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/gst-hst-businesses/charge-collect-special-cases.html" rel="nofollow">CRA – GST/HST on trade-ins</a>; <a href="https://www2.gov.bc.ca/assets/gov/taxes/sales-taxes/publications/pst-308-vehicles.pdf" rel="nofollow">B.C. Ministry of Finance – Bulletin PST 308, PST on Vehicles</a>; <a href="https://publications.saskatchewan.ca//api/v1/products/7949/formats/11447/download" rel="nofollow">Saskatchewan – PST-18 Motor Vehicle Dealers</a>; <a href="https://sets.saskatchewan.ca/rptp/wcm/connect/19e7f5f8-b500-449a-9ca7-61150f6b0de2/PST.078+Private+Vehicle+Sales+&amp;+Other+Vehicle+Transactions.pdf?MOD=AJPERES" rel="nofollow">Saskatchewan – PST-78 Private Vehicle Sales</a>; <a href="https://www.ontario.ca/page/buy-or-sell-used-vehicle-ontario" rel="nofollow">Ontario – Buy or sell a used vehicle</a>; <a href="https://www.canada.ca/en/financial-consumer-agency/services/loans/financing-car/risks.html" rel="nofollow">FCAC – Financial risks when buying a car</a>; <a href="https://www.canada.ca/en/department-finance/news/2026/11/government-of-canada-adjusts-the-taxable-value-threshold-for-zero-emission-vehicles.html" rel="nofollow">Finance Canada – luxury tax threshold for zero-emission vehicles</a>. Examples calculated with this page's formula. Interest rates in the examples are illustrations, not offers. General information, not financial advice.</p>'''

TITLE = 'Car Loan Calculator Canada 2026 – Payment with GST/HST/PST by Province'
DESC = 'Car loan payment in Canada with 2026 GST/HST/PST for your province, B.C. PST tiers (incl. EVs), trade-in tax savings, term and rate examples.'

out = build(P, TITLE, DESC, art, FAQ, form=form, calc=calc)
add_top(out, [('By', 'Hong Life Calculators'), ('Checked', CHK), ('Sources', 'CRA, B.C. and Saskatchewan Finance, Ontario, FCAC')],
        [('form', 'Calculator'), ('how', 'How the payment works'), ('tax', 'Sales tax by province'), ('examples', 'Worked examples'),
         ('province', 'Same car, every province'), ('term', 'Loan length'), ('rate', 'Interest rate'), ('private', 'Private sales'),
         ('luxury', 'Cars over $100,000'), ('tips', 'Before you sign'), ('faq', 'FAQ')],
        views=('#ex-table', 'en'))
print(out)
for r in EX: print(r)
for r in PROV: print(r)
for r in TERMS: print(r)
for r in RATES: print(r)
