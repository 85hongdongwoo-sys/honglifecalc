"""/sg/income-tax-calculator.html (2026-12-13) — Singapore English.

Calculator (input ids g, a, c, r kept; new: b = annual bonus):
- Original CPF bug: age '60 and above' used 12.5 % for everybody 60+, but from 1 Jan 2026 the employee share is 18 % up to 60,
  12.5 % above 60 to 65, 7.5 % above 65 to 70 and 5 % above 70. Age select now has 6 bands (EIR follows IRAS age bands).
- Wages ≤ S$500 a month: no employee CPF; S$500–750: phased formula (CPF Table 1). Employee share rounded down per month.
- Bonus = Additional Wage, CPF only up to AW ceiling = S$102,000 − OW subject to CPF.
- Reliefs total capped at S$80,000. EIR = min(age amount, earned income).
Code not shared: grep of "age==='a'?.2:age==='b'?.18:.125" in /tmp/hl_orig → only this page.

Checked 13 Dec 2026:
- IRAS news Tax Season 2026: file by 18 Apr 2026, D-NOA bills from mid-March, GIRO up to 12 interest-free instalments from May.
- IRAS tax residency: foreigner resident if stayed/worked ≥183 days in previous calendar year.
- IRAS Individual income tax rates: resident bands YA2024 onwards 0/2/3.5/7/11.5/15/18/19/19.5/20/22/23/24 %, cumulative 200, 550,
  3,350, 7,950, 13,950, 21,150, 28,750, 36,550, 44,550, 84,150, 199,150. Non-resident employment 15 % or resident rates, higher;
  other non-resident income 24 %. Rebates: YA2024 50 % cap $200; YA2025 60 % cap $200; none listed for YA2026/YA2027.
- singaporebudget.gov.sg Support for Singaporeans (Budget 2026): no personal income tax rebate listed.
- IRAS Earned Income Relief: $1,000 below 55, $6,000 55–59, $8,000 60+ (age at 31 Dec of previous year); handicapped 4,000/10,000/12,000;
  capped at earned income.
- IRAS Tax reliefs: relief cap $80,000 since YA2018; Course Fees Relief lapsed from YA2026; FDWL relief lapsed from YA2025.
- IRAS CPF relief for employees: SC/SPR, compulsory contributions; annual salary ceiling $102,000; auto-inclusion.
- CPF Board news "CPF-related changes taking place in 2026" + CPF Table 1 from 1 Jan 2026 (pdf): rates 37/20, 34/18, 25/12.5,
  16.5/7.5, 12.5/5; OW ceiling $8,000 (last of four increases since Sep 2023); annual ceiling $102,000; $50–500 no employee share;
  $500–750: 0.6/0.54/0.375/0.225/0.15 × (TW − 500); employee share rounded down; new rates from month after 55th/60th/65th/70th birthday.
- CPF Table 1 from 1 Jan 2027 (pdf): above 55–60 35.5/19, above 60–65 26/13, others unchanged, OW ceiling $8,000.
- CPF employer page: SPR 1st/2nd year graduated tables exist (rates not used here).
Left out: SPR graduated rate numbers, self-employed MediSave, SRS cap, parent/child relief amounts (not re-checked today),
any YA2026/2027 rebate (none found).
"""
import sys, math
sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/sg/income-tax-calculator.html'
CHK = '13 December 2026'
T = [(20000, 0), (30000, .02), (40000, .035), (80000, .07), (120000, .115), (160000, .15), (200000, .18), (240000, .19),
     (280000, .195), (320000, .20), (500000, .22), (1000000, .23), (float('inf'), .24)]
AGE = {'a': (.2, .6, 1000), 'b': (.18, .54, 6000), 'd': (.18, .54, 8000), 'c': (.125, .375, 8000), 'e': (.075, .225, 8000), 'f': (.05, .15, 8000)}


def prog(x):
    t = lo = 0
    for hi, r in T:
        if x > lo:
            t += (min(x, hi) - lo) * r
        lo = hi
    return max(0, t)


def fl(x): return math.floor(x + 1e-9)


def sg(g, b=0, age='a', cit=True, r=0):
    rate, f, e = AGE[age]
    m = g / 12
    ow = min(m, 8000)
    co = ca = 0
    if cit:
        if m > 750: co = fl(ow * rate) * 12
        elif m > 500: co = fl(f * (m - 500)) * 12
        aw = min(b, max(0, 102000 - ow * 12))
        ca = fl(aw * rate) if m > 500 else 0
    cpf = co + ca
    eir = min(e, g + b)
    rel = min(80000, cpf + eir + r)
    ch = max(0, g + b - rel)
    tax = prog(ch)
    return dict(cpf=cpf, co=co, ca=ca, eir=eir, ch=ch, tax=tax, net=g + b - cpf - tax, eff=tax / max(1, g + b))


def m(x, d=0):
    s = f'{abs(x):,.{d}f}'
    return ('−' if x < 0 else '') + 'S$' + s


def pct(x): return f'{x*100:.1f}%'


form = '''<form class="card" id="form" onsubmit="return false"><h2>Your details</h2><label class="f"><span>Annual salary, before bonus (S$)</span><input id="g" inputmode="decimal" value="72,000"><small>Monthly salary × 12. Put the AWS (13th month) and bonuses in the next box.</small></label><label class="f"><span>Bonus and AWS for the year (S$)</span><input id="b" inputmode="decimal" value="0"></label><label class="f"><span>Your age</span><select id="a"><option value="a" selected>55 and below</option><option value="b">56–59</option><option value="d">60</option><option value="c">61–65</option><option value="e">66–70</option><option value="f">71 and above</option></select></label><label class="chk"><input type="checkbox" id="c" checked> Singapore citizen or PR from 3rd year (CPF applies)</label><label class="f"><span>Other personal reliefs (S$)</span><input id="r" inputmode="decimal" value="0"><small>For example child relief, parent relief or CPF cash top-up relief. All reliefs together are capped at S$80,000.</small></label></form>'''

calc = '''function calc(){const g=Math.max(0,num('g')),b=$('b')?Math.max(0,num('b')):0,age=$('a').value,A={a:[.2,.6,1000],b:[.18,.54,6000],d:[.18,.54,8000],c:[.125,.375,8000],e:[.075,.225,8000],f:[.05,.15,8000]}[age]||[.2,.6,1000],cit=$('c').checked,mo=g/12,ow=Math.min(mo,8000),fl=x=>Math.floor(x+1e-9);
 let co=0,ca=0;if(cit){co=mo>750?fl(ow*A[0])*12:mo>500?fl(A[1]*(mo-500))*12:0;const aw=Math.min(b,Math.max(0,102000-ow*12));ca=mo>500?fl(aw*A[0]):0}
 const cpf=co+ca,inc=g+b,eir=Math.min(A[2],inc),rel=Math.min(80000,cpf+eir+Math.max(0,num('r'))),ch=Math.max(0,inc-rel),tax=prog(ch,T),net=inc-cpf-tax;
 const rows=[['CPF on monthly salary',mf(co),'neg']];if(b>0)rows.push(['CPF on bonus',mf(ca),'neg']);
 rows.push(['Earned income relief',mf(eir)],['Total reliefs (cap S$80,000)',mf(rel)],['Chargeable income',mf(ch)],['Income tax (YA2027)',mf(tax),'neg'],['Effective tax rate',pc(tax/Math.max(1,inc))],['Take-home for the year',mf(net),'t']);
 if(!cit)rows.push(['CPF','None for foreigners (Employment Pass, S Pass)']);else if(mo<=750&&mo>500)rows.push(['Note','Phased CPF rate for wages S$500–750']);
 return big('Take-home pay per month',mf((g-co)/12-tax/12),'salary after CPF and 1/12 of the year’s tax'+(b>0?' (bonus not included)':''))+kv(rows)}
'''

# ---------- examples ----------
SAL = [30000, 42000, 48000, 60000, 72000, 84000, 96000, 120000, 150000, 200000, 300000]
R1 = []
for g in SAL:
    r = sg(g)
    R1.append([m(g), m(g / 12), m(r['cpf']), m(r['ch']), m(r['tax']), pct(r['eff']), m(r['net'] / 12)])
T1 = table(['Annual salary', 'Per month', 'Employee CPF', 'Chargeable income', 'Income tax', 'Effective rate', 'Take-home / month'], R1)

E72 = sg(72000)
E72f = sg(72000, cit=False)
E60 = sg(60000)
E120 = sg(120000)
E120b = sg(96000, 24000)  # 8,000/month + 3 months bonus
E8k = sg(96000)
E8kb = sg(96000, 16000)
E50s = {k: sg(60000, age=k) for k in AGE}
L = sg(7200)  # 600/month
L2 = sg(8400)  # 700/month

TB = table(['Band of chargeable income', 'Rate', 'Tax on this band', 'Total tax at top of band'], [
    ['First S$20,000', '0%', 'S$0', 'S$0'],
    ['Next S$10,000 (to S$30,000)', '2%', 'S$200', 'S$200'],
    ['Next S$10,000 (to S$40,000)', '3.5%', 'S$350', 'S$550'],
    ['Next S$40,000 (to S$80,000)', '7%', 'S$2,800', 'S$3,350'],
    ['Next S$40,000 (to S$120,000)', '11.5%', 'S$4,600', 'S$7,950'],
    ['Next S$40,000 (to S$160,000)', '15%', 'S$6,000', 'S$13,950'],
    ['Next S$40,000 (to S$200,000)', '18%', 'S$7,200', 'S$21,150'],
    ['Next S$40,000 (to S$240,000)', '19%', 'S$7,600', 'S$28,750'],
    ['Next S$40,000 (to S$280,000)', '19.5%', 'S$7,800', 'S$36,550'],
    ['Next S$40,000 (to S$320,000)', '20%', 'S$8,000', 'S$44,550'],
    ['Next S$180,000 (to S$500,000)', '22%', 'S$39,600', 'S$84,150'],
    ['Next S$500,000 (to S$1 million)', '23%', 'S$115,000', 'S$199,150'],
    ['Above S$1 million', '24%', '', ''],
])

AGEN = {'a': '55 and below', 'b': '56–59', 'd': '60', 'c': '61–65', 'e': '66–70', 'f': '71 and above'}
TC = table(['Age', 'Employee CPF 2026', 'Employer CPF 2026', 'Earned income relief', 'Employee CPF on S$60,000', 'Tax on S$60,000', 'Take-home / month'], [
    [AGEN[k], f'{AGE[k][0]*100:g}%', e, m(AGE[k][2]), m(E50s[k]['cpf']), m(E50s[k]['tax']), m(E50s[k]['net'] / 12)]
    for k, e in zip(['a', 'b', 'd', 'c', 'e', 'f'], ['17%', '16%', '16%', '12.5%', '9%', '7.5%'])])

EIR_FOR = sg(72000, cit=False)

BOX = ('<p class="hl-ans" style="background:#F3F8FF;border:1px solid #D6E6FD;border-radius:12px;padding:12px 14px;margin:0 0 14px;line-height:1.6">'
       'For income earned in 2026 (assessed in YA2027), Singapore residents pay 0% on the first S$20,000 of chargeable income and up to 24% above S$1 million. '
       f'A citizen aged 55 or below on <b>S$72,000</b> a year pays {m(E72["cpf"])} CPF and about <b>{m(E72["tax"])}</b> income tax, '
       f'keeping roughly {m(E72["net"]/12)} a month. CPF stops at the S$8,000 monthly wage ceiling.</p>')

ART = BOX + f'''<h2 id="quick">What you pay on a typical salary</h2>
<p>Take a Singapore citizen, age 30, earning S$6,000 a month with no bonus. That is S$72,000 a year. Each month the employer deducts 20% for CPF, so S$1,200 goes to her CPF accounts and S$4,800 reaches her bank. Over the year that is {m(E72["cpf"])} of CPF.</p>
<p>IRAS then works out her tax. Her CPF contributions count as a relief, and so does the earned income relief of S$1,000 that every working person under 55 gets without asking. Her chargeable income is 72,000 − 14,400 − 1,000 = {m(E72["ch"])}. Tax on that is S$550 on the first S$40,000 plus 7% on the next S$16,600, which gives <b>{m(E72["tax"])}</b>. Her effective rate is {pct(E72["eff"])}.</p>
<p>Put another way: of every S$100 she earns, about S$20 goes to CPF, which is still her money, and under S$2.50 goes to tax. Singapore's income tax is light at this level. CPF is the bigger deduction by far.</p>
<p>The same S$72,000 earned by a foreigner on an Employment Pass looks different. No CPF is deducted, so chargeable income is S$71,000 and tax is {m(E72f["tax"])}. The monthly take-home is {m(E72f["net"]/12)}, higher in cash, but with nothing building up in CPF.</p>

<h2 id="table">Take-home pay at common salaries</h2>
<p>These rows come from the calculator's own formula: a citizen or PR (third year onwards), aged 55 or below, salary spread evenly over 12 months, no bonus and no reliefs beyond CPF and the S$1,000 earned income relief.</p>
<div id="ex-table">{T1}</div>
<p>Notice how the CPF column stops growing at S$96,000. That is the 2026 ordinary wage ceiling of S$8,000 a month times 12. Someone on S$200,000 pays the same {m(E8k["cpf"])} of employee CPF as someone on S$96,000. Above that point every extra dollar is taxed, but not CPF'd, so take-home climbs faster.</p>
<p>At S$30,000 the tax is tiny, {m(sg(30000)["tax"])}, because CPF and earned income relief pull chargeable income down to {m(sg(30000)["ch"])}. Even at S$120,000 the effective rate is only {pct(E120["eff"])}.</p>

<h2 id="rates">Resident tax rates for YA2027</h2>
<p>Singapore taxes a year's income in the following year. Income you earn from January to December 2026 is reported in the 2027 filing season and is called <b>Year of Assessment 2027</b>, or YA2027. The rates below have applied since YA2024 and are unchanged for YA2027.</p>
{TB}
<p>Only the part of your income inside each band is taxed at that band's rate. Moving from S$79,000 to S$81,000 chargeable income does not make your whole income taxed at 11.5%. Only the last S$1,000 is.</p>
<p>The right-hand column is handy for checking by hand. Chargeable income of S$100,000 means S$3,350 plus 11.5% of the S$20,000 above S$80,000, so S$5,650.</p>

<h2 id="cpf">CPF in 2026: rates and the wage ceiling</h2>
<p>CPF, the Central Provident Fund, is compulsory savings for citizens and permanent residents. The employee share comes out of your pay. The employer adds its own share on top, which does not show on your payslip as a deduction.</p>
{TC}
<p>The S$60,000 columns are worked out with this calculator. Two things moved on 1 January 2026. Senior workers above 55 and up to 65 got higher rates (employee share +1 point), and the ordinary wage ceiling rose to <b>S$8,000</b> a month. The CPF Board says this was the last of four steps that started in September 2023.</p>
<p>A new rate kicks in from the first day of the month after your 55th, 60th, 65th or 70th birthday. So if you turn 60 in March, April's pay uses the 60–65 rates. The calculator uses one age band for the whole year; if you cross a birthday line during the year, the real figure sits between two bands.</p>
<p>Looking ahead: the CPF Board has already published the table from 1 January 2027. The employee share rises to 19% for those above 55 to 60 and to 13% for those above 60 to 65. Other bands and the S$8,000 ceiling stay the same.</p>
<h3>Low wages</h3>
<p>If you earn S$500 or less a month, no employee CPF is taken. Between S$500 and S$750 the employee share is phased in: for those 55 and below it is 0.6 × (wage − S$500). On S$600 a month that is S$60, so {m(L["cpf"])} over a year. On S$700 it is S$120 a month. Above S$750 the full rate applies.</p>
<h3>Bonus and the S$102,000 annual limit</h3>
<p>Bonuses and the AWS, the 13th-month payment, are "additional wages". CPF on them is capped so that ordinary and additional wages together do not exceed <b>S$102,000</b> a year. Someone earning S$8,000 a month already uses S$96,000, so only S$6,000 of bonus attracts CPF. On a S$16,000 bonus that person pays {m(E8kb["ca"])} of CPF on the bonus, not S$3,200.</p>
<p>The bonus is fully taxable, though. With S$96,000 salary and S$16,000 bonus, tax is {m(E8kb["tax"])} instead of {m(E8k["tax"])} without the bonus.</p>

<h2 id="reliefs">Reliefs that lower your tax</h2>
<p>A relief is an amount IRAS subtracts from your income before applying the tax rates. Most people only ever get two: CPF relief and earned income relief. Both are given automatically if your employer is in the Auto-Inclusion Scheme, which almost every large employer is.</p>
<p><b>CPF relief</b> equals your compulsory employee contributions. Only citizens and PRs get it, since only they pay CPF.</p>
<p><b>Earned income relief</b> depends on your age at 31 December of the year before the YA:</p>
<ul><li>below 55: S$1,000</li><li>55 to 59: S$6,000</li><li>60 and above: S$8,000</li></ul>
<p>It can never be more than what you earned. A 57-year-old who earned only S$5,000 gets S$5,000 of relief, not S$6,000. People with a disability get S$4,000, S$10,000 or S$12,000 instead.</p>
<p>The many other reliefs, such as qualifying child relief, working mother's child relief, parent relief, CPF cash top-up relief and SRS relief, go in the "Other personal reliefs" box. One limit catches high earners: all reliefs together cannot exceed <b>S$80,000</b> in a YA. The calculator applies that cap.</p>
<p>Two reliefs are gone. Foreign domestic worker levy relief ended from YA2025, and course fees relief ended from YA2026. If an old guide tells you to claim them, it is out of date.</p>
<p>A practical tip. If you plan to top up your own CPF or a parent's for tax relief, do it by 31 December. A top-up on 2 January counts for the next YA. And from 2026, top-ups that receive a government matching grant (such as the Matched Retirement Savings Scheme) do not get tax relief.</p>

<h2 id="age">Does age change the tax?</h2>
<p>Yes, through two routes. CPF rates fall as you get older, so less is deducted from pay but CPF relief also shrinks. And earned income relief rises at 55 and again at 60. For a S$60,000 salary the table above shows the net effect: a 61–65-year-old pays {m(E50s['c']['tax'])} tax against {m(E50s['a']['tax'])} at 55 and below, but takes home more each month because the CPF deduction is smaller.</p>

<h2 id="foreigners">Foreigners and non-residents</h2>
<p>A foreigner who is a tax resident pays exactly the same rates as a citizen. You are generally resident if you were in Singapore, or worked here, for 183 days or more in the year. Foreigners pay no CPF, so they also get no CPF relief. To see your figure, untick the citizen or PR box.</p>
<p>Non-residents are taxed differently. Employment income is taxed at a flat 15% or at the resident rates, whichever gives more tax. Director's fees, rent and most other income are taxed at 24%. The calculator does not handle non-resident cases.</p>
<p>PRs in their first two years of PR status pay CPF at lower graduated rates unless they and their employer opt for full rates. The calculator assumes full rates, so a new PR's real CPF will be lower.</p>

<h2 id="rebate">Is there a tax rebate this year?</h2>
<p>Singapore has given one-off rebates in some years. For YA2024 it was 50% of tax payable, capped at S$200. For YA2025 it was 60%, capped at S$200. As of 13 December 2026, IRAS lists no personal income tax rebate for YA2026 or YA2027, and the Budget 2026 support package for households did not include one. The calculator therefore shows tax with no rebate.</p>

<h2 id="examples">Four situations worked through</h2>
<h3>Fresh graduate on S$4,000 a month</h3>
<p>Salary S$48,000. CPF {m(sg(48000)["cpf"])}, chargeable income {m(sg(48000)["ch"])}, tax {m(sg(48000)["tax"])}. That is about S$13 a month of tax. Monthly take-home after CPF and tax: {m(sg(48000)["net"]/12)}.</p>
<h3>S$8,000 a month plus a 3-month bonus</h3>
<p>Salary S$96,000, bonus S$24,000, total S$120,000. CPF on the salary is {m(E120b["co"])}; on the bonus only S$6,000 counts, so {m(E120b["ca"])}. Chargeable income is {m(E120b["ch"])} and tax is {m(E120b["tax"])}. Now compare S$120,000 paid as 12 equal months of S$10,000. The S$8,000 ceiling caps CPF at {m(E120["cpf"])}, so there is less CPF and less CPF relief, and tax comes to {m(E120["tax"])}. The bonus version puts S$1,200 more into CPF and cuts tax by {m(E120["tax"]-E120b["tax"])}.</p>
<h3>Teacher, age 58, S$5,000 a month</h3>
<p>Salary S$60,000. CPF at 18% is {m(E50s['b']['cpf'])}. Earned income relief is S$6,000. Chargeable income {m(E50s['b']['ch'])}, tax {m(E50s['b']['tax'])}. Monthly take-home about {m(E50s['b']['net']/12)}.</p>
<h3>Employment Pass holder on S$10,000 a month</h3>
<p>Salary S$120,000, no CPF. Chargeable income {m(sg(120000, cit=False)["ch"])}, tax {m(sg(120000, cit=False)["tax"])}, effective rate {pct(sg(120000, cit=False)["eff"])}. Take-home about {m(sg(120000, cit=False)["net"]/12)} a month, before any rent or insurance.</p>

<h2 id="mistakes">Where people go wrong</h2>
<p>Counting CPF as tax is the most common one. Your CPF money sits in your Ordinary, Special and MediSave accounts and can be used for housing, healthcare and retirement. It is a deduction from take-home, not a cost to you in the way tax is.</p>
<p>The second is forgetting that tax is paid a year later. Your 2026 income is assessed in 2027. In the 2026 season IRAS sent automatic tax bills from mid-March, the filing deadline was 18 April, and GIRO spread the bill over up to 12 interest-free instalments starting in May. Expect a similar rhythm in 2027. Set some cash aside each month if your tax is more than a few hundred dollars. Better a surprise in your savings than in your inbox.</p>
<p>Third: typing a monthly figure into an annual box. The calculator expects your yearly salary. S$6,000 a month is S$72,000.</p>
'''

FAQ = [
    ('How much income tax do I pay on S$72,000 in Singapore?',
     f'A citizen or PR aged 55 or below pays {m(E72["cpf"])} CPF and about {m(E72["tax"])} income tax on S$72,000 (YA2027 rates), leaving roughly {m(E72["net"]/12)} a month. A foreigner with no CPF pays {m(E72f["tax"])}.'),
    ('What are the income tax rates for YA2027?',
     'The resident rates are unchanged since YA2024: 0% on the first S$20,000, then 2%, 3.5%, 7%, 11.5%, 15%, 18%, 19%, 19.5%, 20%, 22%, 23%, and 24% above S$1 million.'),
    ('How much CPF is deducted from my salary in 2026?',
     '20% of your monthly wage if you are 55 or below, 18% above 55 to 60, 12.5% above 60 to 65, 7.5% above 65 to 70 and 5% above 70. Only the first S$8,000 of monthly wages counts.'),
    ('What is the CPF ordinary wage ceiling in 2026?',
     'S$8,000 a month from 1 January 2026. The annual limit for ordinary plus additional wages stays at S$102,000.'),
    ('Is there a personal income tax rebate for YA2026 or YA2027?',
     'IRAS lists none as of 13 December 2026. The last ones were 50% capped at S$200 for YA2024 and 60% capped at S$200 for YA2025.'),
    ('At what income do I start paying tax?',
     f'When chargeable income passes S$20,000. For a citizen under 55 with CPF, that is a salary of roughly S$26,250 a year, because CPF and the S$1,000 earned income relief come off first.'),
    ('Do foreigners pay CPF or get CPF relief?',
     'No. Employment Pass and S Pass holders pay no CPF and get no CPF relief. If they are tax residents (183 days or more), they pay the same tax rates as citizens.'),
    ('Is CPF charged on my bonus?',
     f'Yes, until your ordinary and additional wages reach S$102,000 for the year. On S$8,000 a month only S$6,000 of bonus attracts CPF, {m(E8kb["ca"])} for an employee aged 55 or below.'),
    ('What is the maximum total of reliefs I can claim?',
     'S$80,000 per Year of Assessment, for all personal reliefs combined, including CPF relief.'),
    ('When do I pay tax on my 2026 income?',
     'Your 2026 income is assessed in 2027 (YA2027). In the 2026 season the filing deadline was 18 April and many people got an automatic bill from mid-March. GIRO lets you pay in up to 12 interest-free monthly instalments.'),
]
# check the 26,250 claim: salary where chargeable = 20,000
assert abs(sg(26250)['ch'] - 20000) <= 10, sg(26250)

SRC = (f'Sources (checked {CHK}): '
       '<a href="https://www.iras.gov.sg/taxes/individual-income-tax/basics-of-individual-income-tax/tax-residency-and-tax-rates/individual-income-tax-rates" rel="nofollow">IRAS – Individual income tax rates</a>; '
       '<a href="https://www.iras.gov.sg/taxes/individual-income-tax/basics-of-individual-income-tax/tax-reliefs-rebates-and-deductions/tax-reliefs" rel="nofollow">IRAS – Tax reliefs</a>; '
       '<a href="https://www.iras.gov.sg/taxes/individual-income-tax/basics-of-individual-income-tax/tax-reliefs-rebates-and-deductions/tax-reliefs/earned-income-relief" rel="nofollow">IRAS – Earned income relief</a>; '
       '<a href="https://www.iras.gov.sg/taxes/individual-income-tax/basics-of-individual-income-tax/tax-reliefs-rebates-and-deductions/tax-reliefs/central-provident-fund(cpf)-relief-for-employees" rel="nofollow">IRAS – CPF relief for employees</a>; '
       '<a href="https://www.cpf.gov.sg/member/infohub/news/news-releases/cpf-related-changes-taking-place-in-2026-what-you-need-to-know" rel="nofollow">CPF Board – Changes in 2026</a>; '
       '<a href="https://www.cpf.gov.sg/content/dam/web/employer/employer-obligations/documents/CPFcontributionratesfrom1Jan2026.pdf" rel="nofollow">CPF Board – Contribution rate table from 1 Jan 2026</a>; '
       '<a href="https://www.cpf.gov.sg/content/dam/web/employer/employer-obligations/documents/jan2027cpfcontributionrates.pdf" rel="nofollow">CPF Board – Contribution rate table from 1 Jan 2027</a>; '
       '<a href="https://www.iras.gov.sg/news-events/newsroom/individual-income-tax-season-2026--about-1-million-taxpayers-to-receive-their-tax-bill-directly-from-mid-march" rel="nofollow">IRAS – Tax Season 2026</a>; '
       '<a href="https://www.singaporebudget.gov.sg/highlights/support-for-singaporeans" rel="nofollow">Budget 2026 – Support for Singaporeans</a>. '
       'Examples use this calculator\'s formula. An estimate only; your notice of assessment from IRAS is final.</p>')

ART += ('<h2 id="faq" style="margin-top:22px">Frequently asked questions</h2>' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ)
        + '<p class="note">' + SRC)

TITLE = 'Singapore Income Tax & CPF Calculator 2026 (YA2027) – Take-Home Pay'
DESC = (f'YA2027 resident tax rates and 2026 CPF (S$8,000 wage ceiling). S$72,000 salary: {m(E72["cpf"])} CPF, '
        f'{m(E72["tax"])} tax, {m(E72["net"]/12)}/month take-home. Bonus, age, foreigners.')

if __name__ == '__main__':
    for r in R1: print(r)
    print(E72, E72f, E120b, E8kb, L, len(TITLE), len(DESC))
    out = build(P, TITLE, DESC, ART, FAQ, form=form, calc=calc)
    add_top(out, [('By', 'Hong Life Calculators'), ('Checked', CHK), ('Sources', 'IRAS, CPF Board')],
            [('form', 'Calculator'), ('quick', 'Typical salary'), ('table', 'Take-home table'), ('rates', 'YA2027 tax rates'),
             ('cpf', 'CPF 2026'), ('reliefs', 'Reliefs'), ('age', 'Age effect'), ('foreigners', 'Foreigners'),
             ('rebate', 'Tax rebate'), ('examples', 'Worked examples'), ('mistakes', 'Common mistakes'), ('faq', 'FAQ')],
            'On this page', views=('#ex-table', 'en'))
    print(out)
