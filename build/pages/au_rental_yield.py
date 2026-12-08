"""AU rental yield calculator (2026-12-08). Formula = page's own calc:
gross = weekly rent x 52 / price; net = (weekly rent x (52 - vacancy weeks) - annual costs) / price.
Calc kept, plus guard for empty/zero price and an extra 'rent lost to vacancy' row (same input ids).
Official figures checked 8 Dec 2026: RBA (cash rate), ABS (CPI/rents Oct 2026), ATO (rental guide 2026,
negative gearing / CGT reform, 2026-27 tax rates)."""
import sys, json; sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
P = '/au/rental-yield-calculator.html'
CHK = '8 December 2026'

calc = '''function calc(){const p=num('p'),wk=num('w'),v=Math.min(52,Math.max(0,num('v'))),c=num('c');
 if(!(p>0)||!(wk>0))return big('Net yield','—','Enter the price and the weekly rent');
 const r=wk*(52-v),g=wk*52/p,n=(r-c)/p;
 return big('Net yield',pc(n,2),'gross yield '+pc(g,2))+kv([['Rent at full occupancy (52 weeks)',aud(wk*52,0)],['Rent lost to vacancy ('+v+' wk)',aud(-wk*v,0),'neg'],['Rent received per year',aud(r,0)],['Costs',aud(-c,0),'neg'],['Net income before interest and tax',aud(r-c,0),'t']])}'''


def d(x): return f"${x:,.0f}"
def pc(x): return f"{x*100:.2f}%"
def y(p, w, v, c): return w * 52 / p, (w * (52 - v) - c) / p


EX = [('House', 650000, 600, 2, 9000),
      ('Two-bed unit with strata', 500000, 550, 2, 8500),
      ('Higher-priced house', 900000, 700, 2, 10000),
      ('Regional house', 400000, 480, 3, 7000),
      ('$1.2m house', 1200000, 850, 2, 12000),
      ('Inner-city apartment, big strata bill', 750000, 650, 2, 13000)]
rows = []
for lab, p, w, v, c in EX:
    g, n = y(p, w, v, c)
    rows.append([lab, d(p), d(w) + ' pw', f'{v} wk', d(c), pc(g), pc(n), d(w * (52 - v) - c)])
EXT = table(['Example', 'Price', 'Rent', 'Vacancy', 'Yearly costs', 'Gross yield', 'Net yield', 'Net income before interest'], rows)

# rent needed for a 5% gross yield at common prices: price*0.05/52
need = [[d(p), d(p * 0.04 / 52) + ' pw', d(p * 0.05 / 52) + ' pw', d(p * 0.06 / 52) + ' pw'] for p in (400000, 500000, 650000, 800000, 1000000)]

# costs sensitivity on the $650k / $600 pw case
sens = []
for lab, v, c in [('2 weeks empty, $9,000 costs', 2, 9000), ('No vacancy, $9,000 costs', 0, 9000), ('4 weeks empty, $9,000 costs', 4, 9000),
                  ('2 weeks empty, $12,000 costs', 2, 12000), ('2 weeks empty, $6,000 costs', 2, 6000)]:
    sens.append([lab, pc(y(650000, 600, v, c)[1]), d(600 * (52 - v) - c)])

# negative gearing illustration (assumed loan rate, clearly labelled)
LOAN = 520000; RATE = 0.065; INT = LOAN * RATE
NET0 = 600 * 50 - 9000; LOSS = INT - NET0
def tax(t):
    if t <= 18200: x = 0
    elif t <= 45000: x = (t - 18200) * .15
    elif t <= 135000: x = 4020 + (t - 45000) * .30
    elif t <= 190000: x = 31020 + (t - 135000) * .37
    else: x = 51370 + (t - 190000) * .45
    return x + t * .02
SAVE = tax(100000) - tax(100000 - LOSS)

form_note = ''
ART = f'''<h2 id="examples-h">Yields at common Australian prices</h2>
<p>Rents here are quoted per week, so the calculator asks for weekly rent too. It multiplies by 52 for the gross figure, and by the weeks you actually expect a tenant for the net figure.</p>
<div id="examples">{EXT}</div>
<p class="note">Worked out with this page’s formula: gross yield = weekly rent × 52 ÷ price; net yield = (weekly rent × weeks let − yearly costs) ÷ price. Prices and rents are round example numbers, not market data for any suburb.</p>
<p>The pattern is the usual one in Australia. Houses in the big capitals often sit under 4% gross because the land is doing most of the work. Units and regional houses rent for more compared with what they cost, but strata levies and longer gaps between tenants eat into that. The inner-city apartment in the last row shows it: a 4.51% gross yield drops to 2.60% net once a $13,000 strata and running bill comes out.</p>

<h2 id="how">How the two numbers are worked out</h2>
<p>Take the default numbers: a <b>$650,000</b> property at <b>$600 a week</b>.</p>
<p>Gross yield is the quick headline. $600 × 52 = $31,200 a year, and $31,200 ÷ $650,000 = <b>4.80%</b>. That is the figure you see on most listings and in agent appraisals.</p>
<p>Net yield is closer to what lands in your account. With two weeks empty you collect $600 × 50 = $30,000. Take off $9,000 of council rates, water, insurance, strata, property manager fees and repairs, and you are left with $21,000. Divide by the price: $21,000 ÷ $650,000 = <b>3.23%</b>.</p>
<p>Two things are left out on purpose. Loan interest is not in the net yield, because it depends on how much you borrow, not on the property. Tax is left out because it depends on your income. That keeps the figure comparable between properties and between buyers.</p>

<h2 id="rent-needed">What weekly rent gives 4%, 5% or 6% gross?</h2>
<p>Flip the sum around when you are scrolling listings: price × target yield ÷ 52.</p>
{table(['Price', '4% gross', '5% gross', '6% gross'], need)}
<p>If the advertised rent is well under the 4% column for a unit, check the strata levies before going further. A low gross yield plus big levies can leave a net yield under 2.5%.</p>

<h2 id="costs">What goes into “annual costs”</h2>
<p>Put in everything you pay to own and let the place, except the loan. A typical list for a property managed by an agent:</p>
<ul><li>Council rates and water service charges (in most states the tenant can be charged for water usage, not the fixed charge).</li>
<li>Strata or body corporate levies, including any special levy you know is coming.</li>
<li>Landlord insurance and, for a house, building insurance. For a unit the building is usually covered by the strata policy.</li>
<li>Property manager fees: the management percentage of rent collected, plus letting fees, lease renewal fees and any admin charges. Ask for the full fee schedule, not just the headline percentage.</li>
<li>Repairs and maintenance, smoke alarm servicing, pest control, gardening if you pay for it.</li>
<li>Land tax, if the land value is over your state’s threshold.</li></ul>
<p>Land tax and stamp duty are state taxes and the thresholds differ a lot between NSW, Victoria, Queensland and the rest, so check your state revenue office rather than a national rule of thumb. Stamp duty is a one-off purchase cost, so it does not belong in yearly costs, but it does belong in your total outlay.</p>
<p>Here is how much the costs and vacancy move the result on the same $650,000 / $600 a week property:</p>
{table(['Scenario', 'Net yield', 'Net income before interest'], sens)}
<p>Two weeks of vacancy costs $1,200 here. A blown hot water system or a strata special levy can cost more than that in one hit, so keep a buffer.</p>

<h2 id="rates">Yield against interest rates right now</h2>
<p>The Reserve Bank left the cash rate at <b>4.85%</b> on 8 December 2026, after a rise to that level on 3 November. Investor home loan rates sit above the cash rate, so most borrowed properties with a net yield of 3% to 4% cost more in interest than they earn. That gap is what people mean by a negatively geared property.</p>
<p>Rents are still rising, but slowly. The ABS says rents rose 3.5% in the 12 months to October 2026, while overall CPI was up 4.9%. In other words, rents rose less than prices in general over that year. On the $600 a week example, a 3.5% rise is about $21 a week.</p>

<h2 id="gearing">Negative gearing: what changes from 1 July 2027</h2>
<p>Say you borrow ${LOAN:,} for the $650,000 property and, for the sake of the example, pay 6.5% interest. That is ${INT:,.0f} a year. The property earns ${NET0:,} before interest, so there is a rental loss of ${LOSS:,.0f}. Under the rules that apply in 2026-27, that loss comes off your other income. On a $100,000 salary, using the 2026-27 resident rates plus the 2% Medicare levy, it cuts your tax by about <b>{d(SAVE)}</b>. You are still ${LOSS - SAVE:,.0f} out of pocket for the year and relying on the property going up in value.</p>
<p>The 2026-27 Federal Budget changed this for established homes bought later. The ATO’s guidance says:</p>
<ul><li>Losses on established residential rentals acquired or contracted after 7:30 pm AEST on 12 May 2026 can still be deducted against other income only until 30 June 2027. From 2027-28 they are quarantined.</li>
<li>A quarantined loss can only be used against rental income and certain gains from residential rental properties. Unused amounts carry forward with no time limit.</li>
<li>Properties held or contracted before that time keep the old treatment until sold. New residential builds are also unaffected, but a place marketed as “new” does not automatically count.</li>
<li>Commercial property, complying super funds (including SMSFs) and widely held unit trusts are outside the change.</li></ul>
<p>The same package replaces the 50% CGT discount for individuals, trusts and partnerships with cost base indexation and a 30% minimum tax on capital gains, for gains that accrue after 1 July 2027. The ATO lists the measures as law, but some details, such as exactly what counts as a new build, are still being filled in. If you are buying an established property now, run the numbers as if the loss will be quarantined.</p>
<p>Plainly put: a property you buy from here on needs to stand up on its net yield, not on a tax refund.</p>

<h2 id="tax">The ATO rules that change your real return</h2>
<p>Most running costs can be claimed in the year you pay them: interest, council rates, land tax, body corporate fees, insurance, agent fees and repairs. You can only claim them if the tenant does not pay or reimburse them, and only while the place is rented or genuinely available for rent on commercial terms. Listing it at twice the going rent so it sits empty does not count.</p>
<p>Some costs are spread out instead:</p>
<ul><li>Capital works (the building itself, for construction started after 15 September 1987): 2.5% a year over 40 years. Eligible new build-to-rent developments get 4% over 25 years.</li>
<li>Borrowing expenses over $100, such as loan establishment fees and mortgage registration: spread over 5 years, or the loan term if shorter.</li>
<li>Repairs to damage that was already there when you bought are capital, not repairs. They go into the cost base.</li></ul>
<p>Two rules catch new investors. Travel to inspect or maintain a residential rental is generally not deductible for individuals. And second-hand depreciating assets that came with the property, like an existing oven or blinds, generally cannot be depreciated. If part of the loan was used for something private, only the share used for the rental gets an interest deduction.</p>
<p>Keep the records for five years from when you lodge. The agent’s end-of-financial-year statement covers rent and fees, but not the costs you paid yourself.</p>

<h2 id="mistakes">Common mistakes when comparing yields</h2>
<p>Using the agent’s gross figure against a bank account rate. A term deposit has almost no costs; a rental has $6,000 to $13,000 of them in the examples above. Compare net yield, after vacancy, with the after-cost return of the other option.</p>
<p>Forgetting vacancy. Even one week a year knocks about 0.1 of a percentage point off the net yield at these prices. Regional towns with one big employer can have much longer gaps.</p>
<p>Leaving out stamp duty. It is not a yearly cost, but it raises what you paid in. If you want a yield on your total outlay, add stamp duty and buying costs to the price field and see how far the number drops.</p>
<p>Taking the asking rent as the rent. Check what similar places actually leased for recently, not what is advertised.</p>
'''

FAQ = [
    ('What is a good rental yield in Australia?', 'There is no official benchmark. Big-city houses often sit around 3–4% gross, units and regional houses higher. More useful is the net figure: in our examples, 4.80% gross became 3.23% net on a $650,000 house at $600 a week after 2 weeks vacancy and $9,000 of costs.'),
    ('How do I calculate rental yield?', 'Gross yield = weekly rent × 52 ÷ price. Net yield = (weekly rent × weeks rented − yearly costs) ÷ price. $600 a week on $650,000: $31,200 ÷ $650,000 = 4.80% gross; ($30,000 − $9,000) ÷ $650,000 = 3.23% net.'),
    ('What rent do I need for a 5% yield?', 'Multiply the price by 0.05 and divide by 52. A $500,000 property needs about $481 a week, a $650,000 property about $625 a week and an $800,000 property about $769 a week for a 5% gross yield.'),
    ('Does net yield include mortgage interest?', 'No. On this page net yield takes off vacancy and running costs but not interest or tax, so you can compare properties fairly. Interest depends on how much you borrow. Look at the net income line and compare it with your yearly interest bill.'),
    ('Is negative gearing being removed?', 'Not entirely. From 1 July 2027 rental losses on established residential properties acquired or contracted after 7:30 pm AEST on 12 May 2026 are quarantined: they can only offset rental income and certain residential property gains, and carry forward. Properties held before then and new builds keep the old rules until sold.'),
    ('What happens to the 50% CGT discount?', 'For individuals, trusts and partnerships it is replaced by cost base indexation and a 30% minimum tax on capital gains, for gains that accrue after 1 July 2027, according to the ATO.'),
    ('What is the RBA cash rate now?', '4.85%. The Reserve Bank kept it unchanged on 8 December 2026 after raising it by 0.25 percentage points on 3 November 2026. Investor loan rates are higher than the cash rate.'),
    ('How fast are rents rising?', 'The ABS reports rents rose 3.5% in the 12 months to October 2026, and 0.1% in October itself. Overall inflation was 4.9% over the same 12 months.'),
    ('Can I claim travel to my rental property?', 'Generally no. Travel expenses relating to a residential rental property are not deductible for most individual investors. The exceptions are mainly excluded entities and people carrying on a business of letting properties.'),
    ('What capital works deduction can I claim?', 'For residential buildings whose construction started after 15 September 1987, 2.5% of the construction cost a year for 40 years. Eligible new build-to-rent developments get 4% a year over 25 years.'),
]

SRC = ('Sources (checked ' + CHK + '): '
       '<a href="https://www.rba.gov.au/media-releases/2026/mr-26-33.html" rel="nofollow">RBA – monetary policy decision, 8 December 2026</a>; '
       '<a href="https://rba.gov.au/media-releases/2026/mr-26-30.html" rel="nofollow">RBA – decision, 3 November 2026</a>; '
       '<a href="https://www.abs.gov.au/statistics/economy/price-indexes-and-inflation/consumer-price-index-australia/oct-2026" rel="nofollow">ABS – Consumer Price Index, October 2026</a>; '
       '<a href="https://www.ato.gov.au/individuals-and-families/investments-and-assets/property-and-land/residential-rental-properties/negative-gearing-changes-for-rental-properties" rel="nofollow">ATO – negative gearing changes for rental properties</a>; '
       '<a href="https://www.ato.gov.au/about-ato/new-legislation/in-detail/individuals/tax-reform-boosting-home-ownership-reforming-negative-gearing-and-capital-gains-tax" rel="nofollow">ATO – reforming negative gearing and CGT</a>; '
       '<a href="https://www.ato.gov.au/api/public/content/d1dd11d5fc1a460f9b4b6faf74e79b4a?v=c79af85b" rel="nofollow">ATO – Rental properties guide 2026</a>; '
       '<a href="https://www.ato.gov.au/tax-rates-and-codes/tax-rates-australian-residents" rel="nofollow">ATO – resident tax rates 2026-27</a>. '
       'Yields and the negative gearing example are worked out with this page’s formula; the 6.5% loan rate is an assumption, not a quoted rate. General information, not financial or tax advice.')

art = ART + '<h2 id="faq" style="margin-top:22px">FAQ</h2>' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + f'<p class="note">{SRC}</p>'
SUM = ('<b>Quick answer:</b> gross yield = weekly rent × 52 ÷ price. A <b>$650,000</b> property at <b>$600 a week</b> is <b>4.80% gross</b>, '
       'about 3.23% net after 2 weeks vacancy and $9,000 of costs. From 1 July 2027 losses on established homes bought after 12 May 2026 can no longer be negatively geared against your salary.')
sp = '/home/claude/honglifecalc/build/summaries.json'
sm = json.load(open(sp, encoding='utf-8')); sm[P] = SUM
json.dump(sm, open(sp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
out = build(P, 'Rental Yield Calculator Australia 2026 – Gross & Net Yield',
            'Work out gross and net rental yield from weekly rent. Examples at $400k–$1.2m, rent needed for 5%, RBA 4.85% and negative gearing changes from July 2027.',
            art, FAQ, calc=calc)
add_top(out, [('By', 'Hong Life Calculators'), ('Checked', CHK), ('Sources', 'ATO, RBA, ABS')],
        [('form', 'Calculator'), ('examples-h', 'Yields at common prices'), ('how', 'How it’s worked out'), ('rent-needed', 'Rent for 4–6%'),
         ('costs', 'What counts as costs'), ('rates', 'Yield vs interest rates'), ('gearing', 'Negative gearing from 2027'), ('tax', 'ATO rules'),
         ('mistakes', 'Common mistakes'), ('faq', 'FAQ')], 'On this page', ('#examples', 'en'))
print(out, round(SAVE), LOSS, rows)
