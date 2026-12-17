"""/au/sole-trader-tax-calculator.html — Australia, sole trader tax 2026-27, enriched 2026-12-17. Australian English, AUD.

Page formula (inline calc() + /au/au.js AUTax, Python port below): taxable income ti = profit + other income − deductible personal
super; income tax = resident 2026-27 brackets − LITO − small business income tax offset (new, see below), not below 0;
Medicare levy 2 % with the low-income phase-in (10 % of income over $28,011). "Set aside" = tax on (profit + other) − tax on
other income alone. Quarterly PAYG ≈ that ÷ 4.

Shared code check (/au/au.js, used by every /au/ page): 2026-27 brackets (nil / 15 % / 30 % / 37 % / 45 % at 18,200 / 45,000 /
135,000 / 190,000), LITO ($700, −5c to 45,000, −1.5c to 66,667) and Medicare levy (2 %, lower threshold $28,011) all match the ATO.
Medicare upper threshold in au.js is 35,014 vs ATO 35,013 (2-cent effect, left). Stale text: the pay calculator's note said the
Medicare levy surcharge starts "above ~$101k" (that is 2025-26); 2026-27 single base tier is $105,000 -> fixed by deploy-time
patch build/patch_au_mls.py (touches /au/au.js only, 1 file; used by /au/pay-calculator.html).

Calculator changes on this page (ids p, o, sup kept; new select id "sb"):
- Added the small business income tax offset (SBITO): 16 % × basic income tax × (net small business income ÷ taxable income),
  max $1,000, aggregated turnover under $5m. The old calc left it out, overstating tax for most sole traders by up to $1,000
  (e.g. $80,000 profit: $16,120 -> $15,120). Personal super deductions are not taken off net small business income (ATO).
  Basic income tax liability = tax at the rates before offsets (ITAA 1997 s 4-10(3) steps 2–4); Medicare levy not included.
- Super deduction now also shows the 15 % contributions tax in the fund and the net saving, and warns above the $32,500 cap.

Official sources checked 17 December 2026:
- ATO, Tax rates – Australian residents (updated 13 Aug 2026) https://www.ato.gov.au/tax-rates-and-codes/tax-rates-australian-residents :
  2026-27 0–18,200 nil; 18,201–45,000 15c; 45,001–135,000 $4,020 + 30c; 135,001–190,000 $31,020 + 37c; 190,001+ $51,370 + 45c.
  2025-26: 16c, $4,288, $31,288, $51,638. Rates exclude the 2 % Medicare levy.
- ATO, Personal income tax – new tax cuts (updated 13 May 2026): 16 % -> 15 % from 1 July 2026, -> 14 % from 1 July 2027; law.
- ATO, Working Australians tax offset (23 Jul 2026): up to $250 from 2027-28, residents, net labour income over the tax-free
  threshold; law (Tax Reform No. 1, passed 25 June 2026).
- ATO, Low income tax offset (updated 8 Jun 2026): $700 to 37,500; −5c to 45,000; $325 −1.5c to 66,667.
- ATO, Medicare levy reduction for low-income earners (updated 30 Jun 2026): 2025-26 singles $28,011 / $35,013; SAPTO $44,268 /
  $55,335; worked example $29,000 -> $98.90 (= 10 % of excess, matches calc). No 2026-27 figures yet.
- ATO, Medicare levy surcharge thresholds (updated 22 Jun 2026): 2026-27 single $105,000 / $123,000 / $164,000 (1 %, 1.25 %, 1.5 %);
  family $210,000.
- ATO, Small business income tax offset (updated 7 May 2025): 16 %, max $1,000 from 2021-22 onward; turnover < $5m; formula;
  personal super contributions, tax-related expenses, gifts excluded from net small business income.
- Income Tax Assessment Act 1997 (compilation 1 Jul 2026) s 4-10(3): basic income tax liability = tax at the rates; offsets
  subtracted after. https://www.legislation.gov.au/C2004A05138/2026-07-01/2026-07-01/text/original/epub/OEBPS/document_1/document_1.html
- ATO, Starting PAYG instalments (17 Dec 2024): automatic entry if instalment income ≥ $4,000, tax on latest assessment ≥ $1,000,
  notional tax ≥ $500; voluntary entry via myGov, agent or 13 28 61.
- ATO, Registering for GST (14 Sep 2026): $75,000 ($150,000 non-profit); taxi/ride-sourcing any turnover; register within 21 days;
  current and projected turnover tests.
- ATO, Contributions caps (11 Sep 2026): concessional $30,000 (2025-26), $32,500 (2026-27); non-concessional $130,000 (2026-27).
- ATO, Personal super contributions (23 May 2024): notice of intent before the earlier of lodging or end of next income year;
  67–74 work test 40 hours in 30 consecutive days; taxed 15 % in the fund; counts to concessional cap.
- ATO, Super for sole traders and partnerships (26 Apr 2024): no SG for yourself; deduction until 75; deducted contributions not
  eligible for co-contribution.
Left out (not verified today): 2026-27 Medicare low-income thresholds (not published; calc uses 2025-26), PAYG instalment due
dates, Division 293 threshold, carry-forward concessional cap rules, whether WATO counts business income as labour income,
non-commercial loss rules detail, HELP repayment (not in this calculator).
"""
import sys, re, math
sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/au/sole-trader-tax-calculator.html'
CHK = '17 December 2026'
INF = math.inf
BR = [[18200, 0], [45000, .15], [135000, .30], [190000, .37], [INF, .45]]
BR25 = [[18200, 0], [45000, .16], [135000, .30], [190000, .37], [INF, .45]]


def bands(x, b=BR):
    t = lo = 0
    for hi, r in b:
        if x > lo: t += (min(x, hi) - lo) * r
        lo = hi
    return t


def lito(ti):
    if ti <= 37500: return 700
    if ti <= 45000: return 700 - (ti - 37500) * .05
    if ti <= 66667: return max(0, 325 - (ti - 45000) * .015)
    return 0


def med(ti):
    if ti <= 28011: return 0
    if ti <= 35014: return (ti - 28011) * .10
    return ti * .02


def sbito(ti, nb, on=True, b=BR):
    return min(1000, .16 * bands(ti, b) * min(1, nb / ti)) if on and ti > 0 and nb > 0 else 0


def parts(ti, nb=0, on=True, b=BR):
    ti = max(0, ti)
    basic = bands(ti, b); lo = lito(ti); sb = sbito(ti, nb, on, b)
    it = max(0, basic - lo - sb)
    return dict(basic=basic, lito=min(lo, basic), sb=min(sb, max(0, basic - lo)), it=it, med=med(ti), tot=it + med(ti))


def st(p, o=0, sp=0, on=True, b=BR):
    ti = max(0, p + o - sp)
    a = parts(ti, p, on, b); w = parts(o, 0, on, b)['tot']
    onb = a['tot'] - w
    nosup = parts(p + o, p, on, b)['tot']
    sv = nosup - a['tot']
    return dict(ti=ti, **a, onb=onb, pct=onb / p if p else 0, kept=p + o - a['tot'] - sp, sv=sv, ctax=.15 * sp,
                net=sv - .15 * sp, q=onb / 4)


def m(x, dp=0):
    return ('−' if round(x, dp) < 0 else '') + '$' + f'{abs(x):,.{dp}f}'


def pc(x, dp=1):
    return f'{x * 100:.{dp}f}%'


D = st(80000)
OLD = parts(80000, 0, False)['tot']
assert round(D['tot']) == 15120 and round(OLD) == 16120
ROWS = []
for p in (20000, 30000, 45000, 60000, 80000, 100000, 120000, 150000, 200000):
    r = st(p)
    ROWS.append([m(p), m(r['basic'] - r['lito']), m(-r['sb']) if r['sb'] else '$0',
                 m(r['med']), m(r['tot']), pc(r['pct']), m(r['q'])])
SIDE = st(20000, 70000)          # employee with a side business
SIDEW = parts(70000)['tot']
SUP = st(100000, 0, 15000)
SUPX = st(100000)
LOW = st(25000)
HI = st(150000)
P25 = st(80000, b=BR25)
P25b = st(45000, b=BR25); P26b = st(45000)
NSB = st(60000, on=False); YSB = st(60000)
CAPAT = 45000 + (1000 / .16 - 4020) / .30
CUT = bands(80000, BR25) - bands(80000)
assert round(CUT) == 268
print('CAPAT', CAPAT)
print('D', {k: round(v, 2) for k, v in D.items()})

calc = r'''function calc(){const p=num('p'),o=num('o'),sp=num('sup'),on=!$('sb')||$('sb').value!=='n',B=window.AU2627.br;
 const bands=x=>{let t=0,lo=0;for(const [hi,r] of B){if(x>lo)t+=(Math.min(x,hi)-lo)*r;lo=hi}return t};
 const sbo=(ti,nb)=>on&&ti>0&&nb>0?Math.min(1000,.16*bands(ti)*Math.min(1,nb/ti)):0;
 const P=(ti,nb)=>{ti=Math.max(0,ti);const it0=X.tax(ti),sb=Math.min(sbo(ti,nb),it0),md=X.medicare(ti);return {it0,sb,it:it0-sb,md,tot:it0-sb+md}};
 const ti=Math.max(0,p+o-sp),a=P(ti,p),w=P(o,0).tot,onb=a.tot-w,sv=P(p+o,p).tot-a.tot,ct=.15*sp;
 const rows=[['Taxable income',aud(ti,0)],['Income tax after low income offset',aud(a.it0,0)],['Small business income tax offset',aud(-a.sb,0),'pos'],['Medicare levy',aud(a.md,0)],['Total tax + Medicare',aud(a.tot,0)],['Kept after tax',aud(p+o-a.tot-sp,0),'t']];
 if(sp>0)rows.push(['Tax saved by super deduction',aud(sv,0),'pos'],['15% contributions tax in your fund',aud(-ct,0),'neg'],['Net saving',aud(sv-ct,0),sv-ct>=0?'pos':'neg']);
 if(sp>32500)rows.push(['Over the $32,500 concessional cap','check carry-forward or excess rules','neg']);
 rows.push(['Quarterly PAYG instalment (approx.)',aud(Math.max(0,onb)/4,0)]);
 return big('Set aside',pc(p?onb/p:0)+' of profit',aud(onb,0)+' tax + Medicare on your business income')+kv(rows)}'''

form_src = open('/tmp/hl_orig' + P, encoding='utf-8').read()
form = re.search(r'<form class="card" id="form".*?</form>', form_src, re.S).group(0)
form = form.replace('</form>', '<label class="f"><span>Aggregated turnover under $5 million?</span><select id="sb"><option value="y" selected>Yes – claim the small business offset</option><option value="n">No</option></select></label></form>', 1)

FAQ = [
    ('How much should a sole trader set aside for tax in Australia?',
     f'On $80,000 of profit and no other income in 2026-27, about <b>{pc(D["pct"])}</b>: {m(D["tot"])} of income tax and Medicare levy, after the $1,000 small business offset. At $45,000 it is about {pc(st(45000)["pct"])}; at $150,000 about {pc(HI["pct"])}. Putting 25% aside covers most people up to about $140,000 of profit.'),
    ('What are the tax rates for sole traders in 2026-27?',
     'The same as for any resident individual: nil to $18,200, 15% to $45,000, 30% to $135,000, 37% to $190,000 and 45% above, plus the 2% Medicare levy. There is no separate business tax rate for a sole trader.'),
    ('Did the 16% tax rate change on 1 July 2026?',
     f'Yes. The rate on income between $18,201 and $45,000 dropped from 16% to 15% on 1 July 2026, and it drops again to 14% on 1 July 2027. On $80,000 of profit the 2026-27 cut saves {m(P25["tot"] - D["tot"])}.'),
    ('What is the small business income tax offset?',
     'A tax offset for sole traders and others with business income whose aggregated turnover is under $5 million. It is 16% of the income tax on your business share of taxable income, capped at $1,000 a year. You don\'t apply for it: you fill in your net small business income on your return and the ATO works it out.'),
    ('Do sole traders pay the Medicare levy?',
     'Yes, 2% of taxable income once you are above the low-income threshold. For 2025-26 a single person pays nothing up to $28,011 and a reduced levy up to $35,013; the 2026-27 thresholds had not been published when this page was checked.'),
    ('When do I have to pay PAYG instalments?',
     'The ATO puts you into PAYG instalments automatically when your latest return shows instalment income of $4,000 or more, tax payable of $1,000 or more and notional tax of $500 or more. You can also join voluntarily through myGov, your tax agent or by phoning 13 28 61.'),
    ('Do I have to register for GST as a sole trader?',
     'Only once your GST turnover reaches $75,000, measured either over the last 12 months or as expected over the next 12. You then have 21 days to register. Taxi and ride-sourcing drivers must register from the first dollar.'),
    ('Do sole traders have to pay super?',
     'Not for yourself. The super guarantee is for employees. You can make personal contributions and claim them as a tax deduction, inside the $32,500 concessional cap for 2026-27, after giving your fund a notice of intent and getting its acknowledgement.'),
    ('How much tax does a super contribution save a sole trader?',
     f'On $100,000 of profit, a $15,000 deductible contribution cuts your tax and Medicare by {m(SUP["sv"])}. The fund then takes 15%, {m(SUP["ctax"])}, so the net gain is about {m(SUP["net"])}. The money is locked in super until you can access it.'),
    ('Is the set-aside figure the same as what the ATO will charge me?',
     'It is an estimate of your tax on the year\'s profit. Your instalments are based on your last return, so in a year when profit jumps they can fall short and you will owe the rest when you lodge. Keep the full set-aside amount in a separate account regardless.'),
]

art = f'''
<p>As a sole trader you pay the normal individual tax rates on your business profit, plus the 2% Medicare levy, and nobody takes it out of your invoices for you. For 2026-27, a profit of $80,000 with no other income means about {m(D["tot"])} of tax and Medicare, or <b>{pc(D["pct"])}</b> of profit, after the small business income tax offset. The calculator above works it out for your numbers, and tells you how much to keep aside from each dollar you earn.</p>

<h2 id="how">How a sole trader's tax is worked out</h2>
<p>Say you're a self-employed electrician who invoiced $130,000 this year and spent $50,000 on materials, the ute, insurance and your phone. Your profit (income minus business expenses) is $80,000. That is the number to enter, not your turnover.</p>
<p>The profit goes on your individual tax return, in the business and professional items schedule, together with any wages or interest. Your taxable income is the total minus other deductions, such as a personal super contribution you claim.</p>
<p>Then four things happen. The ATO applies the 2026-27 tax rates: on $80,000 that is $4,020 for the first $45,000 and 30c for each dollar above, {m(D["basic"])} in total. It takes off the low income tax offset if you earn under $66,667 (you don't, at $80,000). It takes off the small business income tax offset, which here hits its $1,000 cap. And it adds the Medicare levy, 2% of $80,000, which is $1,600. Tax: {m(D["it"])}. With Medicare: <b>{m(D["tot"])}</b>.</p>

<h2 id="rates">2026-27 tax rates and offsets</h2>
{table(['Taxable income', 'Tax on this income (2026-27)'], [
    ['$0 – $18,200', 'Nil'],
    ['$18,201 – $45,000', '15c for each $1 over $18,200'],
    ['$45,001 – $135,000', '$4,020 plus 30c for each $1 over $45,000'],
    ['$135,001 – $190,000', '$31,020 plus 37c for each $1 over $135,000'],
    ['$190,001 and over', '$51,370 plus 45c for each $1 over $190,000'],
])}
<p>These are the ATO's resident rates for 1 July 2026 to 30 June 2027. The bottom rate fell from 16% to 15% on 1 July 2026, under tax cuts that are already law, and it falls again to 14% on 1 July 2027. The rates don't include the 2% Medicare levy.</p>
<p>The <b>low income tax offset</b> is up to $700. It is the full $700 up to $37,500 of taxable income, shrinks by 5c a dollar to $325 at $45,000, then by 1.5c a dollar until it runs out at $66,667. An offset comes straight off your tax; it is not a deduction.</p>
<p>The <b>small business income tax offset</b> is 16% of the income tax on the part of your taxable income that comes from your business, up to $1,000 a year. You need an aggregated turnover under $5 million, which covers nearly every sole trader. If all your income is business profit, the cap is reached at about {m(round(CAPAT, -2))} of profit. Neither offset can reduce the Medicare levy, and neither can give you a refund on its own.</p>
<p>The <b>Medicare levy</b> is 2%. People on low incomes pay less or nothing: for 2025-26, a single person paid nothing up to $28,011 and a reduced levy up to $35,013. The ATO had not published the 2026-27 thresholds when this page was checked, so the calculator uses the 2025-26 ones. If your income for surcharge purposes is over $105,000 as a single in 2026-27 and have no private hospital cover, the Medicare levy surcharge of 1% to 1.5% can apply on top; the calculator does not add it.</p>

<h2 id="table">How much to set aside at common profit levels</h2>
<p>Profit only, no other income, no super contribution, turnover under $5 million. "Set aside" is total tax and Medicare as a share of profit.</p>
<div id="ex-table">{table(['Profit', 'Tax after LITO', 'Small business offset', 'Medicare levy', 'Total', 'Set aside', 'Per quarter'], ROWS)}</div>
<p>A simple rule that works: put 20% of every payment you receive into a separate account up to about $85,000 of profit, and 25% to 30% above that. If you are registered for GST, the GST you charge is not yours either, so it goes in the same account until you lodge your BAS.</p>

<h2 id="examples">Worked examples</h2>
<h3>A first year, part-time</h3>
<p>A dog groomer earns $25,000 of profit in her first year. Tax at the rates is $1,020, the low income offset takes $700, and the small business offset takes {m(LOW["sb"], 2)}. Her income is under the Medicare threshold. Total: about <b>{m(LOW["tot"])}</b>. At this level the tax-free threshold does most of the work.</p>
<h3>Wages plus a side business</h3>
<p>Tom earns $70,000 as an employee and makes $20,000 profit from wedding photography on weekends. His employer already withholds tax on the wages. The extra tax and Medicare from the business is about {m(SIDE["onb"])}, or <b>{pc(SIDE["pct"])}</b> of the side income, because all of it sits in the 30% bracket. The small business offset still applies to the business share ({m(SIDE["sb"])}). Enter $20,000 as profit and $70,000 as other income to see this. Side businesses are where most surprise tax bills come from, since nothing is withheld.</p>
<h3>A consultant on $150,000</h3>
<p>Profit of $150,000 lands in the 37% bracket. Tax and Medicare come to about {m(HI["tot"])}, or {pc(HI["pct"])} of profit. The $1,000 small business offset matters less here. Each extra $1,000 of profit costs $390 in tax and Medicare at this level.</p>
<h3>Without the small business offset</h3>
<p>If your aggregated turnover is $5 million or more, or the income doesn't come from carrying on a business, choose "No" in the calculator. On $60,000 of profit the bill goes from {m(YSB["tot"])} to {m(NSB["tot"])}.</p>

<h2 id="super">Super: your own, and the tax deduction</h2>
<p>Employees get 12% super from their boss. As a sole trader you don't, and you don't have to pay the super guarantee for yourself. Many sole traders end up with very little in super for that reason.</p>
<p>You can pay into your own fund and claim a deduction for it. The steps the ATO sets out: pay the money into the fund, send the fund a notice of intent to claim, and wait for its acknowledgement before you lodge your return. The notice must reach the fund before you lodge and no later than the end of the next income year. If you are 67 to 74, you need to meet the work test (40 hours of work in 30 consecutive days in the year) or a one-off exemption.</p>
<p>Example: $100,000 of profit and a $15,000 contribution. Your taxable income drops to $85,000 and your tax and Medicare fall by <b>{m(SUP["sv"])}</b>. The fund pays 15% contributions tax, {m(SUP["ctax"])}, so you are about {m(SUP["net"])} better off overall. Deductible contributions count towards the $32,500 concessional cap for 2026-27, and a deducted contribution can't also get the government co-contribution. Below about $45,000 of income the saving is small, because your own rate (15% plus Medicare) is close to the fund's 15%.</p>

<h2 id="payg">PAYG instalments: paying during the year</h2>
<p>In your first year there is usually no tax to pay until you lodge, which is how a big bill lands all at once. After that, the ATO puts you into pay as you go (PAYG) instalments once your latest return shows instalment income of $4,000 or more, tax payable of $1,000 or more and notional tax of $500 or more. Instalments are paid with your activity statement, usually each quarter, and are credited against your tax when you lodge.</p>
<p>The calculator's "per quarter" figure is a quarter of the year's tax on the business. The ATO's own figure comes from your last return, so it lags behind: in a growth year your instalments will be too low. You can vary them, or join voluntarily in your first year through myGov, a tax agent or 13 28 61, which spreads the hit.</p>

<h2 id="gst">GST: the $75,000 line</h2>
<p>You must register for GST once your GST turnover reaches $75,000. The test looks both back (this month plus the previous 11) and forward (this month plus the next 11), and you have 21 days once you cross it. Turnover is your gross business income, not profit, so a tradie with $60,000 of profit can easily be over the line. Taxi and ride-sourcing drivers must register whatever they earn. Under $75,000 registration is optional.</p>
<p>GST does not change your income tax. If you are registered, enter your profit without GST: the GST you collect belongs to the ATO, and the GST in your costs comes back as credits.</p>

<h2 id="changes">What changes next year</h2>
<p>From 1 July 2027 the 15% rate drops to 14%. A new working Australians tax offset of up to $250 also starts in 2027-28 for residents whose net labour income is over the tax-free threshold. The ATO's page does not yet say how sole trader profit is treated for it, so this page doesn't count it. The 2026-27 cut itself lowers tax at the rates by {m(CUT)} for anyone with $45,000 or more of taxable income (1% of $26,800). For a sole trader on $80,000 of profit the full bill falls by the same {m(P25["tot"] - D["tot"])}.</p>

<h2 id="faq" style="margin-top:22px">Frequently asked questions</h2>
''' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + f'''
<p class="note">Sources (checked {CHK}): <a href="https://www.ato.gov.au/tax-rates-and-codes/tax-rates-australian-residents" rel="nofollow">ATO – Tax rates for Australian residents</a>; <a href="https://www.ato.gov.au/about-ato/new-legislation/in-detail/individuals/personal-income-tax-new-tax-cuts-for-every-australian-taxpayer" rel="nofollow">ATO – New tax cuts (15% from 1 July 2026, 14% from 1 July 2027)</a>; <a href="https://www.ato.gov.au/about-ato/new-legislation/in-detail/individuals/working-australians-tax-offset" rel="nofollow">ATO – Working Australians tax offset</a>; <a href="https://www.ato.gov.au/individuals-and-families/income-deductions-offsets-and-records/tax-offsets/low-income-tax-offset" rel="nofollow">ATO – Low income tax offset</a>; <a href="https://www.ato.gov.au/businesses-and-organisations/income-deductions-and-concessions/income-and-deductions-for-business/concessions-offsets-and-rebates/small-business-income-tax-offset" rel="nofollow">ATO – Small business income tax offset</a>; <a href="https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/medicare-levy/medicare-levy-reduction/medicare-levy-reduction-for-low-income-earners" rel="nofollow">ATO – Medicare levy reduction for low-income earners</a>; <a href="https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/medicare-levy-surcharge/medicare-levy-surcharge-income-thresholds-and-rates" rel="nofollow">ATO – Medicare levy surcharge thresholds</a>; <a href="https://www.ato.gov.au/businesses-and-organisations/income-deductions-and-concessions/payg-instalments/starting-payg-instalments" rel="nofollow">ATO – Starting PAYG instalments</a>; <a href="https://www.ato.gov.au/businesses-and-organisations/gst-excise-and-indirect-taxes/gst/registering-for-gst" rel="nofollow">ATO – Registering for GST</a>; <a href="https://www.ato.gov.au/tax-rates-and-codes/key-superannuation-rates-and-thresholds/contributions-caps" rel="nofollow">ATO – Contributions caps</a>; <a href="https://www.ato.gov.au/individuals-and-families/super-for-individuals-and-families/super/growing-and-keeping-track-of-your-super/how-to-save-more-in-your-super/personal-super-contributions" rel="nofollow">ATO – Personal super contributions</a>; <a href="https://www.ato.gov.au/businesses-and-organisations/super-for-employers/work-out-if-you-have-to-pay-super/super-for-sole-traders-and-partnerships" rel="nofollow">ATO – Super for sole traders</a>; <a href="https://www.legislation.gov.au/C2004A05138/2026-07-01/2026-07-01/text/original/epub/OEBPS/document_1/document_1.html" rel="nofollow">Income Tax Assessment Act 1997, s 4-10</a>. Examples calculated with this page's formula, for Australian residents. General information, not tax advice.</p>'''

TITLE = 'Sole Trader Tax Calculator Australia 2026-27 – Tax, Medicare, Set-Aside'
DESC = 'Sole trader tax for 2026-27: 15% bottom rate, 2% Medicare, $1,000 small business offset, how much to set aside, PAYG, GST $75,000, super deduction.'

out = build(P, TITLE, DESC, art, FAQ, form=form, calc=calc)
add_top(out, [('By', 'Hong Life Calculators'), ('Checked', CHK), ('Sources', 'ATO, Income Tax Assessment Act 1997')],
        [('form', 'Calculator'), ('how', 'How the tax is worked out'), ('rates', '2026-27 rates and offsets'), ('table', 'Set-aside table'),
         ('examples', 'Worked examples'), ('super', 'Super deduction'), ('payg', 'PAYG instalments'), ('gst', 'GST'),
         ('changes', 'Next year'), ('faq', 'FAQ')],
        views=('#ex-table', 'en'))
print(out)
for r in ROWS: print(r)
for k, v in [('SIDE', SIDE), ('SUP', SUP), ('LOW', LOW), ('HI', HI), ('NSB', NSB), ('YSB', YSB)]:
    print(k, {a: round(b, 2) for a, b in v.items()})
print('P25', round(P25['tot']), 'cut45', round(P25b['tot'] - P26b['tot'], 2), 'SIDEW', SIDEW)
