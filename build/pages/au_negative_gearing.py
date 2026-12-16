"""/au/negative-gearing-calculator.html (2026-12-16) — Australian English, negative gearing / rental loss calculator.

Calculator (input ids s, r, in, c, d kept; yr and q added):
- Old calc only used 2026-27 rates (AUTax). Added an income-year select: 2025-26 (the return people lodge now, 16% band)
  and 2026-27 (15% band). Brackets are in the page; LITO and Medicare levy still come from /au/au.js (X.lito, X.medicare).
- Old "Marginal rate used" showed the rate at income after the loss, which is wrong when the loss crosses a bracket
  (e.g. $200,000 salary, $18,800 loss). Replaced by "Tax saved per $1 of loss" (saving / loss) plus the marginal rate
  on the salary before the loss.
- Old label "After-tax cash cost per week" showed a positive number for a property that pays you; now "After-tax cash
  flow per week" (negative = you top it up), plus a pre-tax weekly line and the yearly after-tax figure.
- New checkbox: established home bought or contracted after 7:30 pm AEST 12 May 2026. When ticked, a row shows that
  from 2027-28 the same loss would be quarantined (no saving against salary, carried forward) and the yearly cash
  cost without the tax refund. 2026-27 and earlier are unchanged (ATO).

Official sources, checked 16 Dec 2026:
- ATO, Negative gearing changes for rental properties (published 26 Nov 2026), https://www.ato.gov.au/negativegearing :
  properties acquired or contracted after 7:30 pm AEST 12 May 2026; applies from 1 July 2027 (2027-28), not 2026-27;
  net rental losses from affected established residential properties can't reduce salary, wages or business income,
  become a quarantined amount usable against net residential rental income, revenue gains and capital gains from
  residential rental property; carried forward; new residential properties, pre-cut-off properties, widely held unit
  trusts, complying super funds/SMSFs, commercial property not affected; "new"/"near new" marketing not automatically
  exempt; caravans, tiny homes, hotels, boarding houses, student accommodation etc. not residential rental property;
  examples Rashid ($30,000 rent, $45,000 expenses, $15,000 quarantined; next year $6,000 net income used, $9,000 carried)
  and Monique (A bought 2000 +$5,000, B bought 5 Nov 2026 −$20,000 → $15,000 quarantined).
  The page said some details were still being considered by Parliament.
- ATO, Tax reform: boosting home ownership – reforming negative gearing and CGT (updated 4 Dec 2026), "These measures
  are now law"; from 1 July 2027 50% CGT discount replaced by cost base indexation and a 30% minimum tax on gains accruing
  after 1 July 2027.
  https://www.ato.gov.au/about-ato/new-legislation/in-detail/individuals/tax-reform-boosting-home-ownership-reforming-negative-gearing-and-capital-gains-tax
- ATO, Rental properties 2026 – Rental expenses: immediately deductible (advertising, council rates, insurance, interest,
  land tax, agent fees, repairs) if tenant doesn't pay; interest only while rented or available for rent; private use /
  refinancing for private purpose not deductible, mixed loans apportioned; borrowing expenses > $100 over 5 years or loan
  term; stamp duty on transfer not a borrowing expense; capital works 2.5% (40 years) or 4% (25 years); second-hand
  depreciating assets acquired after 7:30 pm 9 May 2017 generally not deductible; ≤ $300 immediate; low-value pool
  37.5% (18.75% first year); travel to residential rental generally not deductible.
  https://www.ato.gov.au/forms-and-instructions/rental-properties-2026/rental-expenses
- Moneysmart (ASIC), Income tax (last updated 12 Oct 2026): 2025-26 and 2026-27 resident rates, Medicare levy 2%,
  surcharge 1–1.5%. https://moneysmart.gov.au/work-and-tax/income-tax
- ATO, M1 Medicare levy reduction or exemption 2026: singles $28,011 / $35,013 (2025-26).
  https://www.ato.gov.au/forms-and-instructions/individual-tax-return-2026-instructions/medicare-levy-questions-m1-m2-individual-tax-return-2026/m1-medicare-levy-reduction-or-exemption-2026
- ATO, Low income tax offset (updated 1 Dec 2026): $700 to $37,500; −5c to $45,000; $325 −1.5c to $66,667.
  https://www.ato.gov.au/individuals-and-families/income-deductions-offsets-and-records/tax-offsets/tax-offsets-a-m/low-income-tax-offset
Left out (not verified today): 2026-27 Medicare low-income thresholds (calc keeps $28,011 from au.js); 2027-28 tax rates;
Medicare levy surcharge thresholds; exact capital works start-date table; how capital works deductions affect the cost
base; state land tax thresholds; any interest rate figures (loan rates in examples are stated assumptions).
"""
import sys; sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/au/negative-gearing-calculator.html'
CHK = '16 December 2026'

form = ('<form class="card" id="form" onsubmit="return false"><h2>Your numbers</h2><style>.money::before{content:"$"}</style>'
        '<label class="f"><span>Income year</span><select id="yr"><option value="2627" selected>2026-27 (1 July 2026 – 30 June 2027)</option>'
        '<option value="2526">2025-26 (the return you lodge now)</option></select></label>'
        '<label class="f"><span>Your taxable income before the property</span><div class="money"><input id="s" inputmode="decimal" value="120,000"></div></label>'
        '<label class="f"><span>Rent received per year</span><div class="money"><input id="r" inputmode="decimal" value="31,200"></div><small>$600 a week × 52 = $31,200</small></label>'
        '<label class="f"><span>Loan interest per year</span><div class="money"><input id="in" inputmode="decimal" value="36,000"></div><small>Interest only, not principal repayments</small></label>'
        '<label class="f"><span>Other costs (rates, strata, insurance, agent, repairs)</span><div class="money"><input id="c" inputmode="decimal" value="8,000"></div></label>'
        '<label class="f"><span>Depreciation (non-cash)</span><div class="money"><input id="d" inputmode="decimal" value="6,000"></div><small>Capital works plus decline in value of eligible assets</small></label>'
        '<label class="chk"><input type="checkbox" id="q"> Established home bought or contracted after 7:30 pm AEST 12 May 2026</label></form>')

calc = r'''function calc(){const y=(document.getElementById('yr')||{}).value||'2627',lo=y==='2526'?.16:.15,
 br=[[18200,0],[45000,lo],[135000,.30],[190000,.37],[Infinity,.45]],
 bt=ti=>{let t=0,a=0;for(const [hi,r] of br){if(ti>a)t+=(Math.min(ti,hi)-a)*r;a=hi}return t},
 tx=ti=>{ti=Math.max(0,ti);return Math.max(0,bt(ti)-X.lito(ti))+X.medicare(ti)};
 const s=num('s'),rent=num('r'),l=rent-num('in')-num('c')-num('d'),cash=rent-num('in')-num('c'),save=tx(s)-tx(s+l),af=cash+save,
 m=(tx(s+100)-tx(s))/100,yl=y==='2526'?'2025-26':'2026-27',qd=(document.getElementById('q')||{}).checked;
 const rows=[['Rental '+(l<0?'loss':'profit')+' for tax',aud(l,0),l<0?'neg':'pos'],['Cash flow before tax (no depreciation)',aud(cash,0)+' a year · '+aud(cash/52,0)+' a week'],
  ['After-tax cash flow per year',aud(af,0),af<0?'neg':'pos'],['After-tax cash flow per week',aud(af/52,0),af<0?'neg':'pos'],
  ['Tax saved per $1 of loss',l<0?pc(save/-l):'—'],['Marginal rate on your salary ('+yl+', incl. Medicare)',pc(m)]];
 if(qd&&l<0)rows.push(['From 2027-28: loss quarantined, carried forward',aud(-l,0)+' · no saving against salary · cash flow '+aud(cash/52,0)+' a week','t']);
 return big(l<0?'Tax saved':'Extra tax',aud(Math.abs(save),0),'rental '+(l<0?'loss ':'profit ')+aud(Math.abs(l),0)+' · '+yl+' rates')+kv(rows)}'''


def bt(ti, lo):
    t = 0; a = 0
    for hi, r in [(18200, 0), (45000, lo), (135000, .30), (190000, .37), (1e18, .45)]:
        if ti > a: t += (min(ti, hi) - a) * r
        a = hi
    return t


def lito(t):
    if t <= 37500: return 700
    if t <= 45000: return 700 - (t - 37500) * .05
    if t <= 66667: return max(0, 325 - (t - 45000) * .015)
    return 0


def med(t):
    if t <= 28011: return 0
    if t <= 35014: return (t - 28011) * .1
    return t * .02


def tx(t, y='2627'):
    t = max(0, t); return max(0, bt(t, .16 if y == '2526' else .15) - lito(t)) + med(t)


def ng(s, r, i, c, d, y='2627'):
    l = r - i - c - d; cash = r - i - c; save = tx(s, y) - tx(s + l, y)
    return dict(l=l, cash=cash, save=save, af=cash + save, wk=(cash + save) / 52, m=(tx(s + 100, y) - tx(s, y)) / 100)


a = lambda v: ('−' if v < 0 else '') + '${:,.0f}'.format(abs(round(v)))
pc = lambda v: f'{v*100:.1f}%'

D = ng(120000, 31200, 36000, 8000, 6000)
D5 = ng(120000, 31200, 36000, 8000, 6000, '2526')
print('default', D, D5)

# worked examples (inputs are examples, not market data)
EX = [
    ('Teacher, unit in Brisbane', 90000, 28600, 30000, 7500, 4500),
    ('Default: $120,000 salary', 120000, 31200, 36000, 8000, 6000),
    ('Nurse, $55,000, regional house', 55000, 23400, 24000, 6000, 3000),
    ('Surgeon, $200,000, Sydney house', 200000, 41600, 54000, 11000, 5000),
    ('Paid-down loan, rents above costs', 110000, 33800, 18000, 7500, 3000),
]
ex_rows = []
EXD = {}
for lab, s, r, i, c, d in EX:
    x = ng(s, r, i, c, d); EXD[lab] = x
    ex_rows.append([lab, a(s), a(r), a(i), a(c), a(d), a(x['l']), a(x['save'] if x['l'] < 0 else -x['save']) + (' saved' if x['l'] < 0 else ' extra tax'), a(x['wk'])])
for r_ in ex_rows: print(r_)

# same $18,800 loss at different incomes, both years
inc_rows = []
for s in (40000, 60000, 90000, 120000, 150000, 200000, 250000):
    a1 = tx(s, '2526') - tx(s - 18800, '2526'); a2 = tx(s, '2627') - tx(s - 18800, '2627')
    inc_rows.append([a(s), a(a1), a(a2), pc(a2 / 18800), a((-12800 + a2) / 52)])
for r_ in inc_rows: print(r_)

# interest rate sensitivity: $600,000 loan, interest-only, $120k salary, rent 31,200, costs 8,000, dep 6,000
rate_rows = []
for rt in (.05, .055, .06, .065, .07):
    i = 600000 * rt; x = ng(120000, 31200, i, 8000, 6000)
    rate_rows.append([f'{rt*100:.1f}%', a(i), a(x['l']), a(x['save']), a(x['af']), a(x['wk'])])
for r_ in rate_rows: print(r_)

# depreciation effect: default with and without depreciation
nd = ng(120000, 31200, 36000, 8000, 0)
print('no dep', nd)
# 2025-26 vs 2026-27 at 40,000 income
low5 = ng(40000, 31200, 36000, 8000, 6000, '2526'); low6 = ng(40000, 31200, 36000, 8000, 6000)
print('low', low5, low6)
S = EXD['Surgeon, $200,000, Sydney house']
T = EXD['Teacher, unit in Brisbane']
N = EXD['Nurse, $55,000, regional house']
PG = EXD['Paid-down loan, rents above costs']

FAQ = [
    ('How much tax do I get back from negative gearing?',
     f'Roughly the rental loss times your marginal rate plus the 2% Medicare levy. An $18,800 loss on a $120,000 salary saves about {a(D["save"])} in 2026-27, because every dollar of that loss sits in the 30% band. On a $55,000 salary the same kind of loss saves far less per dollar.'),
    ('Is negative gearing being abolished in Australia?',
     'Not for everyone. From 1 July 2027 losses on established homes bought or contracted after 7:30 pm AEST on 12 May 2026 can no longer be taken off salary or business income. They are quarantined and carried forward. Homes held before then, new builds, commercial property and complying super funds keep the current treatment.'),
    ('I bought an established unit in September 2026. Can I still claim the loss this year?',
     'Yes. The ATO says the changes don\'t apply to the 2026-27 income year, so a loss for 2026-27 still comes off your other income. From 2027-28 that property\'s losses are quarantined.'),
    ('What happens to a quarantined rental loss?',
     'It is carried forward and used against later net rental income from residential property, or against a capital gain or revenue gain from residential rental property. In the ATO example Rashid has a $15,000 quarantined loss in 2027-28, uses $6,000 of it the next year and carries $9,000 forward.'),
    ('Does depreciation cost me money?',
     f'Not in cash that year. It is a deduction for the wear on the building and eligible fittings. In the default example, $6,000 of depreciation lifts the tax saving from {a(nd["save"])} to {a(D["save"])} without any extra money leaving your account.'),
    ('Can I claim depreciation on the oven and carpets that came with the house?',
     'Generally not, if you bought the property after 7:30 pm on 9 May 2017 and those assets were already there. New assets you buy yourself can be depreciated. Capital works on the building itself are a separate deduction at 2.5% or 4% a year, depending on when and how it was built.'),
    ('Can I claim the principal part of my mortgage repayments?',
     'No. Only the interest is deductible, and only the part of the loan used for the rental. If you redraw for a car or a holiday, interest on that part is private.'),
    ('Is negative gearing worth it?',
     f'Only if the property grows in value by more than what it costs you after tax. In the default example you are {a(-D["af"])} a year out of pocket after the refund. On a $700,000 property that is about {(-D["af"]/700000)*100:.1f}% growth a year just to break even, before selling costs and capital gains tax.'),
    ('What tax year does the calculator use?',
     'Pick 2026-27 (the current year, 15% bottom rate) or 2025-26 (the return you lodge now, 16% bottom rate). The 30%, 37% and 45% bands are the same in both years. LITO and the 2% Medicare levy are included; the Medicare levy surcharge is not.'),
    ('Does the 2027 change affect commercial property or my SMSF?',
     'No. The ATO lists commercial and other non-residential property, complying super funds including SMSFs, and widely held unit trusts as outside the change. Caravans, tiny homes, hotels, boarding houses and student accommodation are not treated as residential rental property for this rule either.'),
    ('Can I get the tax saving in my pay instead of at tax time?',
     'Yes, by lodging a PAYG withholding variation application with the ATO. It lets your employer withhold less tax each pay. The ATO says it processes online applications within 28 days. A variation ends on the date in the ATO letter, so you reapply at least 6 weeks before it runs out, and you must tell the ATO if things change, for example if you sell the property.'),
]

SRC = (f'<p class="note">Sources (checked {CHK}): '
       '<a href="https://www.ato.gov.au/negativegearing" rel="nofollow">ATO – Negative gearing changes for rental properties (published 26 November 2026)</a>; '
       '<a href="https://www.ato.gov.au/about-ato/new-legislation/in-detail/individuals/tax-reform-boosting-home-ownership-reforming-negative-gearing-and-capital-gains-tax" rel="nofollow">ATO – Reforming negative gearing and capital gains tax (updated 4 December 2026)</a>; '
       '<a href="https://www.ato.gov.au/forms-and-instructions/rental-properties-2026/rental-expenses" rel="nofollow">ATO – Rental properties 2026: rental expenses</a>; '
       '<a href="https://moneysmart.gov.au/work-and-tax/income-tax" rel="nofollow">Moneysmart (ASIC) – Income tax rates 2025-26 and 2026-27</a>; '
       '<a href="https://www.ato.gov.au/forms-and-instructions/individual-tax-return-2026-instructions/medicare-levy-questions-m1-m2-individual-tax-return-2026/m1-medicare-levy-reduction-or-exemption-2026" rel="nofollow">ATO – Medicare levy reduction 2026</a>; '
       '<a href="https://www.ato.gov.au/individuals-and-families/income-deductions-offsets-and-records/tax-offsets/tax-offsets-a-m/low-income-tax-offset" rel="nofollow">ATO – Low income tax offset</a>. '
       'All examples use this calculator\'s own formula with resident tax rates, LITO and the 2% Medicare levy. Rents, loan sizes and interest rates in the examples are made-up round numbers, not market data. General information, not tax or financial advice.</p>')

ART = f'''<h2 id="how">What negative gearing actually does</h2>
<p>A property is negatively geared when the rent doesn't cover the interest and running costs. The gap is a rental loss, and right now an individual investor can take that loss off their salary or other income. Less taxable income means less tax.</p>
<p>Take the numbers the calculator opens with. Rent is $600 a week, or $31,200 a year. Interest is $36,000, other costs are $8,000 and depreciation is $6,000. $31,200 − $36,000 − $8,000 − $6,000 = <b>−$18,800</b>. On a $120,000 salary that loss falls entirely in the 30% band, and with the 2% Medicare levy each dollar of loss saves 32 cents. $18,800 × 32% = {a(D["save"])}.</p>
<p>That's the refund people talk about. What gets talked about less is the cash. Leave depreciation out, because you don't pay it to anyone, and the property costs you $31,200 − $36,000 − $8,000 = −$12,800 a year. Add back the {a(D["save"])} tax saving and you are still about <b>{a(-D["af"])}</b> a year, or {a(-D["wk"])} a week, out of pocket.</p>
<p>So negative gearing doesn't make a loss disappear. It shares part of it with the tax office. You carry the rest and hope the property's value rises by more.</p>

<h2 id="examples">Worked examples</h2>
<p>Five investors, all in 2026-27. The amounts are made-up round numbers, but each line is run through the same formula as the calculator above. "Weekly" is the after-tax cash flow: negative means you top it up from your pay.</p>
<div id="ex-table">{table(['Investor', 'Salary', 'Rent', 'Interest', 'Other costs', 'Depreciation', 'Rental result', 'Tax effect', 'Weekly after tax'], ex_rows)}</div>
<p>The surgeon on $200,000 has the biggest loss, {a(-S["l"])}, but only $10,000 of it comes off income taxed at 45%. The rest drops back into the 37% band. That's why the calculator shows the saving per dollar of loss, {pc(S["save"]/-S["l"])} here, rather than just the top rate.</p>
<p>The nurse on $55,000 is in the 30% band too, so her {a(-N["l"])} loss still saves {a(N["save"])}. Her weekly top-up of {a(-N["wk"])} is smaller only because her loss is smaller. Someone on $40,000 gets much less back per dollar: their income sits in the 15% band, and the low income tax offset and Medicare levy reduction start to kick in as taxable income falls.</p>
<p>The last row is positively geared. Rent beats every cost, so there is a {a(PG["l"])} profit, and you pay {a(-PG["save"])} of extra tax on it. You still come out {a(PG["af"])} a year ahead in cash.</p>

<h2 id="income">The same loss at different incomes</h2>
<p>Here an $18,800 rental loss (the default) is run through every common salary level. The cash cost before tax is −$12,800 in every row; only the tax saving changes.</p>
{table(['Salary before the property', 'Tax saved 2025-26', 'Tax saved 2026-27', 'Per $1 of loss (2026-27)', 'Weekly after tax (2026-27)'], inc_rows)}
<p>Two things stand out. Above about $45,000 the two years give almost the same answer, because only the bottom band changed (16% to 15%). And the saving climbs in steps, not smoothly: from 32 cents a dollar in the middle band to 39 and then 47 cents at the top. A loss that pulls your income from one band into the one below is saved partly at each rate.</p>

<h2 id="rates">What a rate rise does to the numbers</h2>
<p>Interest is the biggest line for most investors, so it moves the result most. Below is a $600,000 interest-only loan at different rates, with the default rent, costs and depreciation on a $120,000 salary. The rates are examples, not quotes from any lender.</p>
{table(['Interest rate', 'Interest a year', 'Rental result', 'Tax saved', 'After tax per year', 'Per week'], rate_rows)}
<p>Each half a percentage point on $600,000 is $3,000 more interest a year. The tax refund absorbs 32% of that, so the rest, about $2,040, comes out of your pocket. If your budget only works at today's rate, it doesn't really work.</p>

<h2 id="changes">The 2027 change: quarantined losses</h2>
<p>The 2026-27 Federal Budget changed negative gearing for established homes. The ATO's guidance for investors, published on 26 November 2026, says this:</p>
<ul><li>It covers established residential rental properties acquired, or contracted for, after <b>7:30 pm AEST on 12 May 2026</b>.</li>
<li>It starts on 1 July 2027, so the first affected year is 2027-28. It doesn't apply to 2026-27.</li>
<li>From then, a net rental loss on those properties can't reduce salary, wages or business income. It becomes a "quarantined amount".</li>
<li>A quarantined amount can only be used against net rental income from residential property, or against revenue and capital gains from residential rental property. Anything unused carries forward.</li></ul>
<p>Not affected: properties you held or had contracts on before the cut-off, new residential properties, commercial property, complying super funds including SMSFs, and widely held unit trusts. The ATO warns that a place marketed as "new" or "near new" isn't automatically exempt. Inherited interests and interests transferred after a relationship breakdown can keep the original owner's acquisition date.</p>
<p>The ATO's examples are easy to follow. Rashid earns $140,000. In 2027-28 his affected property has $30,000 of rent and $45,000 of expenses, a $15,000 loss. None of it comes off his salary. The next year the property makes $6,000, he uses $6,000 of the quarantined amount, and $9,000 carries on. Monique owns one property bought in 2000 that makes $5,000 and one bought on 5 November 2026 that loses $20,000. The old property's income is offset first, so $15,000 is quarantined.</p>
<p>Tick the box in the calculator if your property is caught. It still shows the 2026-27 or 2025-26 saving, because those years are unaffected, and adds a line with what the same loss would mean from 2027-28: no refund, and the full pre-tax cash cost, {a(D["cash"]/52)} a week in the default example instead of {a(D["wk"])}.</p>
<p>The ATO's new legislation page, updated 4 December 2026, lists the package as law. Its investor guidance from late November still said some details were with Parliament, such as exactly which activities and new builds are exempt. If you're buying now, check the ATO page again before you sign.</p>
<p>The same package replaces the 50% CGT discount for individuals, trusts and partnerships with cost base indexation and a 30% minimum tax on capital gains, for gains that build up after 1 July 2027. That matters here because negative gearing has always relied on a taxed-lightly gain at the end.</p>

<h2 id="deductions">What goes into the loss</h2>
<p>The ATO's rental guide splits expenses into three groups. Getting the group right is most of the work.</p>
<p>Claim in the year you pay: interest on the loan, council rates, land tax, insurance, agent fees, advertising for tenants, and repairs and maintenance. Only if the tenant doesn't pay or reimburse them.</p>
<p>Spread over several years: borrowing expenses (loan set-up fees, mortgage registration) over five years or the loan term if shorter, once they total more than $100. Capital works on the building at 2.5% a year over 40 years or 4% over 25 years, depending on the building and when construction started. And the decline in value of depreciating assets like a new hot water system or dishwasher. Assets costing $300 or less can be written off at once; cheaper assets under $1,000 can go into a low-value pool.</p>
<p>Not deductible at all: the purchase price, stamp duty on the transfer, principal repayments, and costs of a holiday home you mainly use yourself.</p>
<p>A few traps catch first-time investors:</p>
<ul><li>Second-hand fittings. If you bought after 7:30 pm on 9 May 2017, you generally can't depreciate the oven, carpets or blinds that came with the place. That's why depreciation on an older established home is often small.</li>
<li>Travel. Driving to inspect or fix a residential rental is generally not deductible for individuals.</li>
<li>Mixed loans. If you redraw part of the investment loan for a car, the interest on that part is private. Keep the investment loan separate.</li>
<li>Empty but "available". Interest and costs are only deductible while the place is rented or genuinely available for rent at market terms. A holiday house blocked out for family over summer isn't available then.</li></ul>

<h2 id="depr">Why depreciation is the odd one out</h2>
<p>Depreciation is the only input that costs you nothing in cash that year. It reflects wear on the building and fittings. In the default example, removing the $6,000 of depreciation cuts the loss to $12,800 and the tax saving to {a(nd["save"])}. Putting it back lifts the saving by {a(D["save"] - nd["save"])}, with no extra money spent.</p>
<p>That's also why some properties that make a small cash profit still show a loss for tax. On a new build with a large capital works deduction, the paper loss can be bigger than the cash loss. Many investors get a depreciation schedule from a quantity surveyor to work out the capital works and asset amounts.</p>

<h2 id="tips">Before you rely on the refund</h2>
<p>You don't have to wait for your tax return to get the money. An employee with a rental loss can lodge a PAYG withholding variation application with the ATO, and the employer then takes less tax out of each pay. Online applications are processed within 28 days, according to the ATO. The variation runs until the date in the ATO's letter, so put a reminder in for six weeks before it ends. If you sell the property or your income changes, tell the ATO, or a bill can turn up at tax time.</p>
<p>Plan for gaps. A month without a tenant on a $600-a-week property is about $2,600 of rent gone, and only part of that comes back through tax.</p>
<p>And be honest about the end point. A property you're topping up by {a(-D["wk"])} a week has to rise in value by {a(-D["af"])} a year to break even before selling costs and tax on the gain. Run the calculator with your real numbers and a rate one point higher, and see if you're still comfortable.</p>
<h2 id="faq" style="margin-top:22px">Common questions</h2>''' + ''.join(f'<h3>{q}</h3><p>{x}</p>' for q, x in FAQ) + SRC

TITLE = 'Negative Gearing Calculator Australia 2026-27 – Tax Saved on Rental Loss'
DESC = ('Work out your rental loss, the tax it saves in 2025-26 or 2026-27, the real weekly cost, and how the July 2027 rule hits homes bought after 12 May 2026.')

if __name__ == '__main__':
    print(len(TITLE), len(DESC))
    out = build(P, TITLE, DESC, ART, FAQ, form=form, calc=calc)
    add_top(out, [('By', 'Hong Life Calculators'), ('Checked', CHK), ('Sources', 'ATO, Moneysmart')],
            [('form', 'Calculator'), ('how', 'How it works'), ('examples', 'Worked examples'), ('income', 'Same loss, different incomes'),
             ('rates', 'If rates rise'), ('changes', '2027 quarantine rule'), ('deductions', 'What you can claim'),
             ('depr', 'Depreciation'), ('tips', 'Before you rely on it'), ('faq', 'Questions')],
            'On this page', views=('#ex-table', 'en'))
    print(out)
