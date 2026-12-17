"""Canada – Dividend tax calculator (Ontario, 2026), enriched 2026-12-17. Canadian English, CAD.

Page formula (Python port below, same as the inline calc() + itax() of the page, 2026 engine values that the page
reads from /ca/salary/calc.js): grossed-up g = d x 1.38 (eligible) or 1.15 (non-eligible); federal DTC = g x 15.0198 %
or 9.0301 %; Ontario DTC = g x 10 % or 2.9863 %. Tax on dividends = itax(other + g, credits) - itax(other).
itax: federal brackets less 14 % x federal BPA (16,452 phased to 14,829 between 181,440 and 258,482) less federal DTC;
Ontario brackets less 5.05 % x 12,989 less Ontario DTC, then surtax 20 % over 5,818 + 36 % over 7,446, then Ontario
tax reduction (2 x 300 - tax), then Ontario Health Premium on taxable income. No CPP/EI credits, no age/pension credits.

Calculator check: every rate and threshold the calc uses was verified for 2026 (below); all correct, so the tax
formula is unchanged (ids o, d, t kept). Added to calc() only: two output rows, "Net income after the gross-up" and,
when that is over the 2026 OAS recovery threshold ($95,323), the extra OAS repayment caused by the dividends
(15 % x the added excess). The same itax() code is inline on ~24 other /ca/ pages, but no bug was found in it, so no
deploy patch script is needed.

Official sources checked 17 December 2026:
- CRA, Tax rates and income brackets for individuals – current year (2026), modified 2026-06-25
  https://www.canada.ca/en/revenue-agency/services/tax/individuals/tax-rates-brackets/current-year.html :
  federal 14 % to 58,523 / 20.5 % to 117,045 / 26 % to 181,440 / 29 % to 258,482 / 33 % above; Ontario 5.05 % to
  53,891 / 9.15 % to 107,785 / 11.16 % to 150,000 / 12.16 % to 220,000 / 13.16 % above.
- CRA, T4032-ON Payroll Deductions Tables, January 2026, general information
  https://www.canada.ca/en/revenue-agency/services/forms-publications/payroll/t4032-payroll-deductions-tables/t4032on-jan/t4032on-january-general-information.html :
  federal BPA max 16,452, min 14,829; Ontario BPA 12,989; Ontario surtax 20 % over 5,818 and 36 % over 7,446;
  Ontario tax reduction basic amount 300; Ontario Health Premium bands (0 to 900).
- CRA, T4127 Payroll Deductions Formulas, 123rd ed. (July 2026), Table 8.1/8.2 (same Ontario figures).
- Finance Canada, "Delivering a middle-class tax cut" (May 2025)
  https://www.canada.ca/en/department-finance/news/2025/05/delivering-a-middle-class-tax-cut.html :
  lowest rate 15 % -> 14 % effective 1 July 2025, 14.5 % for the 2025 year.
- CRA, T4015 T5 Guide (Rev. 26, modified 2026-10-22)
  https://www.canada.ca/en/revenue-agency/services/forms-publications/publications/t4015/t5-guide-return-investment-income.html :
  eligible dividends 38 % gross-up, DTC 15.0198 % of the taxable amount; other than eligible (paid 2019+) 15 % gross-up,
  DTC 9.0301 %.
- CRA, Lines 12000 and 12010 (modified 2026-06-12) https://www.canada.ca/line-12000 : 138 % / 115 % if no slip;
  T5 box 25 and box 11.
- CRA, Line 40425 Federal dividend tax credit (modified 2026-08-14)
  https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/about-your-tax-return/tax-return/completing-a-tax-return/deductions-credits-expenses/line-40425-federal-dividend-tax-credit.html :
  foreign dividends do not qualify.
- CRA, T5 slip information for individuals (modified 2026-12-02): box 11/12 (other than eligible: taxable amount, DTC),
  box 25/26 (eligible: taxable amount, DTC), DTC claimed at line 40425.
- Ontario, Ontario dividend tax credit https://www.ontario.ca/page/ontario-dividend-tax-credit : eligible 10.0 %,
  other 2.9863 % (row 2020–2025, latest row on the page).
- Ontario, Plan to Protect Ontario Act (Budget Measures), 2026, S.O. 2026 c. 2, Sched. 15 (assent 24 April 2026)
  https://www.ontario.ca/laws/statute/s26002 : Taxation Act 2007 cl. 19.1(a.3) 22.895 % of the federal gross-up for
  years ending after 31 Dec 2019 and before 1 Jan 2027 (= 2.9863 % of the grossed-up dividend, so 2026 unchanged);
  cl. 19.1(a.4) 15.2283 % for years ending after 31 Dec 2026 (= 1.9863 %).
- 2026 Ontario Budget annex https://budget.ontario.ca/2026/annex.html : non-eligible DTC 2.9863 % -> 1.9863 % from
  1 Jan 2027; small business CIT 3.2 % -> 2.2 % from 1 July 2026 (also 2026 Fall Statement). No eligible-DTC change.
- Service Canada, OAS pension recovery tax (modified 2026-09-29)
  https://www.canada.ca/en/services/benefits/publicpensions/old-age-security/recovery-tax.html :
  2026 income year minimum threshold $95,323 (2025: $93,454), repay 15 % of the excess; recovery period July 2027 to
  June 2028.
- CRA, MP/DB/RRSP/DPSP/ALDA/TFSA limits (modified 2026-12-01)
  https://www.canada.ca/en/revenue-agency/services/tax/registered-plans-administrators/pspa/mp-rrsp-dpsp-tfsa-limits-ympe.html :
  TFSA $7,000 (2026), $7,500 (2027).
Left out (not verified today): other provinces' dividend tax credit rates (no 2026 provincial forms yet; only Ontario
is calculated), OAS maximum thresholds for 2026 (CRA marks them estimates), AMT figures, US withholding rates,
Income Tax Act s. 121 text (justice.gc.ca permission timed out; the T4015 2026 guide gives the same rates).
"""
import sys, math
sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/ca/dividend-tax-calculator.html'
CHK = 'December 17, 2026'
OAS_T = 95323
INF = math.inf
FBR = [[58523, .14], [117045, .205], [181440, .26], [258482, .29], [INF, .33]]
OBR = [[53891, .0505], [107785, .0915], [150000, .1116], [220000, .1216], [INF, .1316]]


def bands(x, b):
    t = lo = 0
    for hi, r in b:
        if x > lo:
            t += (min(x, hi) - lo) * r
        lo = hi
    return t


def fbpa(ni):
    if ni <= 181440: return 16452
    if ni >= 258482: return 14829
    return 16452 - (16452 - 14829) * (ni - 181440) / (258482 - 181440)


def ohp(t):
    if t <= 20000: return 0
    if t <= 36000: return min(300, (t - 20000) * .06)
    if t <= 48000: return min(450, 300 + (t - 36000) * .06)
    if t <= 72000: return min(600, 450 + (t - 48000) * .25)
    if t <= 200000: return min(750, 600 + (t - 72000) * .25)
    return min(900, 750 + (t - 200000) * .25)


def itax(ni, xf=0, xp=0, on_dtc_rate=None):
    ni = max(0, ni)
    fed = max(0, bands(ni, FBR) - .14 * fbpa(ni) - xf)
    pv = max(0, bands(ni, OBR) - .0505 * 12989 - xp)
    pv += max(0, pv - 5818) * .2 + max(0, pv - 7446) * .36
    pv = max(0, pv - max(0, 600 - pv))
    return fed + pv + ohp(ni)


def div(o, d, e=True, on_ne=.029863):
    g = d * (1.38 if e else 1.15)
    fd = g * (.150198 if e else .090301)
    od = g * (.10 if e else on_ne)
    t = itax(o + g, fd, od) - itax(o)
    oas = .15 * (max(0, o + g - OAS_T) - max(0, o - OAS_T))
    return dict(g=g, fd=fd, od=od, t=t, keep=d - t, oas=oas)


def m(x, dp=0):
    s = f'{abs(x):,.{dp}f}'
    return ('−' if round(x, dp) < 0 else '') + '$' + s


def pc(x, dp=1):
    return f'{x * 100:.{dp}f}%'


# ---- examples (all with the page formula) ----
A = div(50000, 1000)            # small eligible, middle income -> negative
B = div(60000, 10000)           # default of the calculator
C = div(60000, 10000, False)
D = div(0, 50000)               # dividends only
E = div(0, 50000, False)
F = div(100000, 50000)
G = div(250000, 10000)
H = div(30000, 1000, False)
I = div(150000, 10000)
assert round(B['t']) == 789 and round(A['t']) == -82 and round(D['t']) == 600
assert round(C['t']) == 2028 and round(E['t']) == 1833

# walk-through $1,000 eligible at $60,000 (combined 29.65 %)
W_tax = 1380 * (.205 + .0915)
W = div(60000, 1000)
assert round(W['t']) == 64 and abs(W_tax - 207.2732 - 138 - W['t']) < 0.01
WN = div(60000, 1000, False)

# 2027 Ontario non-eligible change on example C
C27 = div(60000, 10000, False, .019863)

# tax-free amounts with no other income
def first_taxed(e, inc_only=False, step=100):
    d = 0
    while True:
        r = div(0, d + step, e)
        t = r['t'] - (ohp(r['g']) if inc_only else 0)
        if t > 0.5: return d
        d += step
TF_E = first_taxed(True); TF_N = first_taxed(False)
TI_E = first_taxed(True, True, 500); TI_N = first_taxed(False, True, 500)
assert TF_E == 14400 and TI_E == 80500 and TI_N == 40000

# OAS example: pension 85,000 + 15,000 eligible dividends vs 15,000 interest
O1 = div(85000, 15000)
INT15 = itax(100000) - itax(85000)
OAS_INT = .15 * (100000 - OAS_T)
assert round(O1['oas'], 2) == 1556.55 and round(OAS_INT, 2) == 701.55

# comparison per $1,000 of income
CMP = []
for o in (30000, 60000, 100000, 150000, 250000):
    CMP.append([m(o), m(div(o, 1000)['t']), m(div(o, 1000, False)['t']), m(itax(o + 1000) - itax(o)), m(itax(o + 500) - itax(o))])

EX = [
    ['$1,000 eligible, $50,000 other income', m(A['g']), m(A['fd'] + A['od']), m(A['t']), pc(A['t'] / 1000)],
    ['$1,000 non-eligible, $30,000 other income', m(H['g']), m(H['fd'] + H['od']), m(H['t']), pc(H['t'] / 1000)],
    ['$10,000 eligible, $60,000 other income', m(B['g']), m(B['fd'] + B['od']), m(B['t']), pc(B['t'] / 10000)],
    ['$10,000 non-eligible, $60,000 other income', m(C['g']), m(C['fd'] + C['od']), m(C['t']), pc(C['t'] / 10000)],
    ['$10,000 eligible, $150,000 other income', m(I['g']), m(I['fd'] + I['od']), m(I['t']), pc(I['t'] / 10000)],
    ['$10,000 eligible, $250,000 other income', m(G['g']), m(G['fd'] + G['od']), m(G['t']), pc(G['t'] / 10000)],
    ['$50,000 eligible, no other income', m(D['g']), m(D['fd'] + D['od']), m(D['t']), pc(D['t'] / 50000)],
    ['$50,000 non-eligible, no other income', m(E['g']), m(E['fd'] + E['od']), m(E['t']), pc(E['t'] / 50000)],
    ['$50,000 eligible, $100,000 other income', m(F['g']), m(F['fd'] + F['od']), m(F['t']), pc(F['t'] / 50000)],
]

calc = r'''function calc(){const o=num('o'),d=num('d'),e=$('t').value==='e',g=d*(e?1.38:1.15),fd=g*(e?.150198:.090301),od=g*(e?.10:.029863);
 const base=itax(o,'ON').tot,withD=itax(o+g,'ON',0,fd,od).tot,t=withD-base,ni=o+g,T=95323,oas=.15*(Math.max(0,ni-T)-Math.max(0,o-T));
 const rows=[['Grossed-up (taxable) amount',cad(g,0)],['Federal dividend tax credit',cad(fd,0),'pos'],['Ontario dividend tax credit',cad(od,0),'pos'],['You keep',cad(d-t,0),'t'],['Net income after the gross-up',cad(ni,0)]];
 if(oas>0)rows.push(['Extra OAS repayment if you get OAS (15% over $95,323)',cad(oas,0),'neg']);
 return big('Tax on your dividends',cad(t,0),'effective rate '+pc(d?t/d:0)+' of the cash dividend')+kv(rows)}'''

FAQ = [
    ('How much tax do I pay on $10,000 of eligible dividends in Ontario?',
     f'With $60,000 of other income in 2026, about {m(B["t"])}, or {pc(B["t"] / 10000)} of the dividend. With $150,000 of other income it is about {m(I["t"])}. With no other income it is $0.'),
    ('What is the dividend gross-up for 2026?',
     '38% for eligible dividends and 15% for non-eligible (other than eligible) dividends. $1,000 of eligible dividends is reported as $1,380 of taxable income; $1,000 of non-eligible dividends as $1,150.'),
    ('What is the federal dividend tax credit rate?',
     '15.0198% of the grossed-up amount for eligible dividends and 9.0301% for non-eligible dividends. On $1,000 of eligible dividends that is $207.27; on $1,000 of non-eligible dividends, $103.85.'),
    ('What is the Ontario dividend tax credit in 2026?',
     '10% of the grossed-up amount for eligible dividends and 2.9863% for non-eligible dividends. Ontario has passed a cut of the non-eligible rate to 1.9863% for taxation years ending after December 31, 2026, so 2027 dividends from small private companies will be taxed a bit more.'),
    ('How much in dividends can I get tax-free in Canada?',
     f'In Ontario, with no other income, roughly {m(TI_E)} of eligible dividends before any federal or Ontario income tax is due in 2026. The Ontario Health Premium still starts once taxable income passes $20,000, which is about {m(TF_E)} of eligible dividends after the gross-up. Inside a TFSA, dividends are tax-free at any amount.'),
    ('Why is my dividend tax negative?',
     f'Because the credits are larger than the tax on the grossed-up dividend, and the extra credit lowers the tax on your other income. $1,000 of eligible dividends on top of $50,000 of other income cuts your total tax by about {m(-A["t"])}.'),
    ('Do dividends affect the OAS clawback?',
     f'Yes. The grossed-up amount, not the cash, counts in net income. In 2026 the clawback starts at $95,323 of net income and takes 15% of the excess, so $15,000 of eligible dividends adds $20,700 to that test.'),
    ('Are US or other foreign dividends eligible for the dividend tax credit?',
     'No. Foreign dividends get no gross-up and no dividend tax credit. They are taxed like interest, at your full marginal rate, in Canadian dollars.'),
    ('Do I pay tax on dividends in my TFSA or RRSP?',
     'Not while they stay inside. A TFSA withdrawal is tax-free. An RRSP or RRIF withdrawal is taxed in full as ordinary income, with no dividend tax credit, whatever the money earned inside.'),
    ('Where do I find the grossed-up amount on my tax slip?',
     'On a T5 slip, box 25 is the taxable amount of eligible dividends and box 26 its federal credit; box 11 and box 12 do the same for other than eligible dividends. Box 25 and box 11 go on line 12000 of your return.'),
]

art = f'''
<p>Canadian dividends are taxed in a strange two-step way. First the dividend is made bigger on paper (the gross-up), then a credit takes most of that tax back. The result is that a $10,000 eligible dividend costs an Ontario resident with a $60,000 salary only about <b>{m(B["t"])}</b> in 2026, far less than the same $10,000 earned as interest. The calculator above does both steps for you, using the 2026 federal and Ontario rates.</p>

<h2 id="how">The gross-up and the credit, with $1,000</h2>
<p>Say you earn $60,000 at work and a bank stock pays you $1,000 of eligible dividends. Here is what happens on your return.</p>
<p>The gross-up comes first. Eligible dividends are multiplied by 1.38, so you report <b>$1,380</b> as income, not $1,000. That $380 is money you never received. It stands for the tax the company already paid on its profit before paying you.</p>
<p>Next you pay normal tax on the $1,380. At $60,000 you are in the 20.5% federal bracket and the 9.15% Ontario bracket, so 29.65% of $1,380 is {m(W_tax, 2)}.</p>
<p>Then the dividend tax credit comes off. A tax credit is subtracted from your tax bill directly, dollar for dollar. Federal: 15.0198% of $1,380 = $207.27. Ontario: 10% of $1,380 = $138.00. That leaves about <b>{m(W["t"])}</b> of tax on $1,000, roughly 6.4%. The same $1,000 as interest would cost $296.</p>
<p>The idea behind all this has a name, integration. A company pays corporate tax, then you pay personal tax on what is left, and the credit is sized so the two together come out close to what you would have paid on the profit yourself. It is never exact, and it is different in every province.</p>

<h2 id="rates">2026 rates the calculator uses</h2>
{table(['', 'Eligible', 'Non-eligible'], [
    ['Gross-up (added to income)', '38%', '15%'],
    ['Federal dividend tax credit, % of grossed-up amount', '15.0198%', '9.0301%'],
    ['Same credit as % of the cash dividend', '20.73%', '10.38%'],
    ['Ontario dividend tax credit, % of grossed-up amount', '10%', '2.9863%'],
    ['Same credit as % of the cash dividend', '13.80%', '3.43%'],
    ['Taxable amount on a $1,000 dividend', '$1,380', '$1,150'],
    ['T5 boxes (taxable amount / federal credit)', 'Box 25 / Box 26', 'Box 11 / Box 12'],
])}
<p>The tax brackets come from the CRA's 2026 table. Federal: 14% on the first $58,523 of taxable income, 20.5% to $117,045, 26% to $181,440, 29% to $258,482 and 33% above. The 14% rate is new: Ottawa cut the lowest rate from 15% on July 1, 2025, which made 2025 a 14.5% year. Ontario: 5.05% to $53,891, 9.15% to $107,785, 11.16% to $150,000, 12.16% to $220,000 and 13.16% above, plus the Ontario surtax once your Ontario tax passes $5,818, and the Ontario Health Premium (up to $900).</p>
<p>One detail matters for dividends. The Ontario dividend credit is taken off before the surtax is worked out, so in the higher brackets it also shrinks the surtax. That is part of why eligible dividends stay cheap in Ontario even at $150,000.</p>

<h2 id="types">Eligible or non-eligible: which do you have?</h2>
<p>Look at your T5 slip. If the numbers sit in boxes 24, 25 and 26, they are eligible dividends. Boxes 10, 11 and 12 hold the other kind, which the CRA calls "other than eligible dividends".</p>
<p><b>Eligible</b> dividends usually come from big public companies: the banks, Canadian telecoms, pipelines, utilities, and the Canadian-dividend ETFs that hold them. These companies paid the general corporate rate, so you get the larger credit.</p>
<p><b>Non-eligible</b> dividends usually come from a small Canadian-controlled private corporation, often your own. If you run an incorporated business in Ontario and pay yourself dividends out of profit taxed at the small business rate, this is you. The company paid less tax, so the gross-up and credit are smaller.</p>
<p>On a $10,000 dividend with $60,000 of other income, the gap is plain: {m(B["t"])} of tax on eligible and {m(C["t"])} on non-eligible.</p>
<h3>Ontario's non-eligible credit drops in 2027</h3>
<p>Ontario cut its small business corporate rate from 3.2% to 2.2% on July 1, 2026. To keep things balanced, the province is lowering the non-eligible dividend credit from 2.9863% to <b>1.9863%</b> of the grossed-up amount. The law (Schedule 15 of the 2026 budget act) applies the new rate to taxation years ending after December 31, 2026, so 2026 dividends still get 2.9863%. For the $10,000 example above, the lower rate would add about {m(C27["t"] - C["t"])} of Ontario tax if the same dividend were paid in 2027. Owner-managers deciding when to pay a dividend may want to look at this with their accountant before year-end.</p>

<h2 id="examples">Worked examples for 2026 (Ontario)</h2>
<p>Every row is what the calculator shows for those inputs. "Other income" means salary, pension or interest. "Credits" is federal plus Ontario dividend tax credit.</p>
<div id="ex-table">{table(['Situation', 'Taxable amount', 'Credits', 'Tax on the dividend', 'Effective rate'], EX)}</div>
<h3>A small dividend that lowers your tax</h3>
<p>Priya earns $50,000 and holds a few bank shares that paid $1,000 last year. Her taxable amount is $1,380 and her credits are {m(A["fd"] + A["od"], 2)}. At her income the tax on $1,380 is only 19.05%, about $263, so the credits are bigger than the tax. The calculator shows <b>{m(A["t"])}</b>: the dividend actually trims about $82 off the tax on her salary. This is normal and fully allowed. The credits just can't push your total tax below zero.</p>
<h3>The default: $10,000 on a $60,000 income</h3>
<p>Mark gets $10,000 of eligible dividends from a dividend ETF in a non-registered account. He reports {m(B["g"])}. The federal credit is {m(B["fd"])} and Ontario's is {m(B["od"])}. His extra tax is about {m(B["t"])}, and he keeps about {m(B["keep"])}. If the same $10,000 came from a small private company, he would pay about {m(C["t"])}.</p>
<h3>High income</h3>
<p>At $150,000 of salary, $10,000 of eligible dividends costs about {m(I["t"])} ({pc(I["t"] / 10000)}). At $250,000 it is about {m(G["t"])}, because part of the grossed-up amount falls in the 33% federal bracket and the full Ontario surtax applies. Even there, the rate is well under the roughly half that the same income as salary would cost.</p>
<h3>Living on dividends</h3>
<p>A retired couple's portfolio pays one spouse $50,000 of eligible dividends and nothing else. The grossed-up amount is $69,000, which sounds like a real income. Yet federal and Ontario income tax are both zero: the credits wipe them out. The calculator still shows <b>{m(D["t"])}</b>, and that is the Ontario Health Premium, which is based on taxable income and is not reduced by any credit. Add $100,000 of other income and the same $50,000 of dividends costs about {m(F["t"])}.</p>
<h3>Paying yourself from your corporation</h3>
<p>An owner with no salary pays herself $50,000 of non-eligible dividends. Taxable amount {m(E["g"])}, credits {m(E["fd"] + E["od"])}, tax about {m(E["t"])}. Low, but remember the company already paid small business tax on the profit. Dividends also don't create RRSP room or CPP contributions, which is the usual trade-off against a salary.</p>

<h2 id="compare">Dividends vs interest vs capital gains</h2>
<p>Here is the extra tax on $1,000 of each kind of income at different salary levels, all with this page's 2026 Ontario engine. Capital gains are taxed on half the gain.</p>
{table(['Other income', 'Eligible dividend', 'Non-eligible dividend', 'Interest', 'Capital gain'], CMP)}
<p>At low and middle incomes, eligible dividends beat everything, even capital gains. Higher up, capital gains catch up and pass them. Interest from a GIC or a savings account is the most heavily taxed of the four at every level. If you hold both GICs and dividend stocks and only part of it fits in your TFSA, the GICs usually belong in the TFSA first.</p>

<h2 id="taxfree">How much in dividends can you get tax-free?</h2>
<p>If eligible dividends are your only income in Ontario, federal and Ontario income tax stay at zero up to roughly <b>{m(TI_E)}</b> of cash dividends in 2026. For non-eligible dividends, the point is about {m(TI_N)}. These figures come from the calculator, with only the basic personal amounts and no other credits.</p>
<p>There is a catch. The Ontario Health Premium starts when taxable income goes over $20,000, and dividends count at their grossed-up value. That happens at about {m(TF_E)} of eligible dividends, or {m(TF_N)} of non-eligible. Past that point you pay a few hundred dollars, up to $600 between $48,600 and $72,000 of taxable income. So "tax-free" in Ontario means free of income tax, not quite free of everything.</p>
<p>Very large dividend incomes with almost nothing else can trigger the alternative minimum tax. The calculator does not check for it.</p>

<h2 id="oas">Dividends and the OAS clawback</h2>
<p>This is where the gross-up costs seniors money. The Old Age Security recovery tax (the clawback) looks at your net income, and dividends sit in net income at their grossed-up value. For 2026 income, the clawback starts at <b>$95,323</b> and takes back 15% of every dollar above that, through deductions from OAS paid from July 2027 to June 2028.</p>
<p>Take Helen, 70, with $85,000 of pension income. She also gets $15,000 of eligible dividends. Her net income becomes $85,000 + $20,700 = $105,700, which is {m(105700 - OAS_T)} over the threshold. She repays 15% of that: {m(O1["oas"], 2)}. Her income tax on the dividends is about {m(O1["t"])}.</p>
<p>If the same $15,000 had come as interest, her net income would be $100,000 and the clawback {m(OAS_INT, 2)}. But the income tax on the interest would be about {m(INT15)}. Add both together and the dividends still come out ahead: about {m(O1["t"] + O1["oas"])} against {m(INT15 + OAS_INT)}. So the gross-up hurts, but it rarely makes dividends worse than interest. What it can do is push you over the line when interest or capital gains would have kept you under it. The calculator now shows this extra repayment when your grossed-up income passes $95,323. The repayment itself is deducted on your return (line 23500), which trims your tax a little; that last step is not modelled.</p>
<p>The same grossed-up net income is used for the Canada Child Benefit, the GST/HST credit and the age amount, so dividends can reduce those too.</p>

<h2 id="accounts">TFSA, RRSP and foreign dividends</h2>
<p><b>TFSA.</b> Dividends paid inside a TFSA are never taxed and never grossed up, so they don't touch your OAS or benefits. The 2026 TFSA limit is $7,000, and it rises to $7,500 for 2027.</p>
<p><b>RRSP and RRIF.</b> No tax while the dividends stay inside. When you take money out, every dollar is taxed as ordinary income, and the dividend tax credit is lost for good. That is why many people keep Canadian dividend stocks in a regular account or a TFSA and put interest-paying investments in the RRSP.</p>
<p><b>Foreign dividends.</b> Dividends from US or other foreign companies get no gross-up and no credit. The CRA is clear that they do not qualify. You report them in Canadian dollars and pay your full marginal rate, like interest. Foreign tax withheld at the source can usually be claimed back through the foreign tax credit.</p>

<h2 id="limits">What this calculator leaves out</h2>
<p>It is built for Ontario residents only. Every province has its own dividend credit, and the 2026 provincial forms for other provinces were not out when this page was checked, so their rates are not shown here. It uses the basic personal amounts and nothing else: no age amount, pension credit, CPP or EI credits, medical expenses or donations. It does not include the Ontario Trillium Benefit or other refundable credits. Treat the result as a close estimate of the extra tax the dividend adds, not your final bill.</p>

<h2 id="faq" style="margin-top:22px">Frequently asked questions</h2>
''' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + f'''
<p class="note">Sources (checked {CHK}): <a href="https://www.canada.ca/en/revenue-agency/services/tax/individuals/tax-rates-brackets/current-year.html" rel="nofollow">CRA – 2026 tax rates and income brackets</a>; <a href="https://www.canada.ca/en/revenue-agency/services/forms-publications/payroll/t4032-payroll-deductions-tables/t4032on-jan/t4032on-january-general-information.html" rel="nofollow">CRA – T4032-ON 2026 (basic personal amounts, Ontario surtax, tax reduction, Health Premium)</a>; <a href="https://www.canada.ca/en/department-finance/news/2025/05/delivering-a-middle-class-tax-cut.html" rel="nofollow">Finance Canada – lowest rate cut to 14%</a>; <a href="https://www.canada.ca/en/revenue-agency/services/forms-publications/publications/t4015/t5-guide-return-investment-income.html" rel="nofollow">CRA – T5 Guide 2026 (gross-up and federal dividend tax credit rates)</a>; <a href="https://www.canada.ca/line-12000" rel="nofollow">CRA – Lines 12000 and 12010</a>; <a href="https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/about-your-tax-return/tax-return/completing-a-tax-return/deductions-credits-expenses/line-40425-federal-dividend-tax-credit.html" rel="nofollow">CRA – Line 40425 federal dividend tax credit</a>; <a href="https://www.ontario.ca/page/ontario-dividend-tax-credit" rel="nofollow">Ontario – dividend tax credit rates</a>; <a href="https://www.ontario.ca/laws/statute/s26002" rel="nofollow">Plan to Protect Ontario Act (Budget Measures), 2026, Schedule 15</a>; <a href="https://budget.ontario.ca/2026/annex.html" rel="nofollow">2026 Ontario Budget – annex</a>; <a href="https://www.canada.ca/en/services/benefits/publicpensions/old-age-security/recovery-tax.html" rel="nofollow">Service Canada – OAS recovery tax thresholds</a>; <a href="https://www.canada.ca/en/revenue-agency/services/tax/registered-plans-administrators/pspa/mp-rrsp-dpsp-tfsa-limits-ympe.html" rel="nofollow">CRA – TFSA and RRSP limits</a>. Examples calculated with this page's formula. General information, not tax advice.</p>'''

TITLE = 'Dividend Tax Calculator Canada 2026 – Ontario Eligible & Non-Eligible'
DESC = 'Tax on Canadian dividends in Ontario for 2026: 38% / 15% gross-up, federal and Ontario credits, OAS clawback at $95,323, worked examples.'

out = build(P, TITLE, DESC, art, FAQ, calc=calc)
add_top(out, [('By', 'Hong Life Calculators'), ('Checked', CHK), ('Sources', 'CRA, Finance Canada, Ontario Ministry of Finance')],
        [('form', 'Calculator'), ('how', 'Gross-up and credit with $1,000'), ('rates', '2026 rates'), ('types', 'Eligible or non-eligible'),
         ('examples', 'Worked examples'), ('compare', 'Dividends vs interest vs gains'), ('taxfree', 'Tax-free dividends'),
         ('oas', 'OAS clawback'), ('accounts', 'TFSA, RRSP, foreign'), ('limits', 'What is left out'), ('faq', 'FAQ')],
        views=('#ex-table', 'en'))
print(out)
for k, v in [('A', A), ('B', B), ('C', C), ('D', D), ('E', E), ('F', F), ('G', G), ('H', H), ('I', I), ('O1', O1), ('C27', C27)]:
    print(k, {a: round(b, 2) for a, b in v.items()})
print('TF', TF_E, TF_N, TI_E, TI_N, 'INT15', INT15, 'W', W_tax, W['t'], CMP)
