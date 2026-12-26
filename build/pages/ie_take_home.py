"""/ie/take-home-pay-calculator.html (2026-12-14) - Ireland take-home pay 2026, English for Ireland.

Formula (Python net() below = new JS calc), PAYE employee, PRSI Class A, full calendar year 2026:
  income tax = 20% up to the standard rate band (single 44,000 / single parent 48,000 / married one income 53,000),
               40% above, minus tax credits (single 2,000 + employee 2,000; + SPCCC 1,900; married 4,000 + employee 2,000;
               + extra credits typed in), not below 0;
  USC = 0 if income <= 13,000; else 0.5% to 12,012, 2% to 28,700, 3% to 70,044, 8% above; reduced (medical card / 70+ with
        income <= 60,000): 0.5% to 12,012, 2% above;
  PRSI per week (w = gross/52): 0 if w <= 352; else rate x w minus PRSI credit (max 12 - (w - 352.01)/6, only up to w = 424);
        39 weeks at 4.2% (to 30 Sept 2026) + 13 weeks at 4.35% (from 1 Oct 2026).

Calculator bugs fixed (calc not shared: grep "g/52>352" / "70044" in /tmp/hl_orig -> only this page; no patch script):
- PRSI credit missing: weekly pay 352.01-424 (about 18,305-22,048 a year) was charged full PRSI. Now tapered credit as in
  the DSP SW14 guide (official example: 377 a week -> credit 7.83, PRSI 15.83 - 7.83 = 8.00).
- "Marginal rate" was hard-coded (26.35% / 27.35% / 47.35% / 52.35%): wrong under ~20,000 (credits cover all income tax),
  under 13,000 (no USC), in the PRSI-credit range, for single parents between 44,000 and 48,000 and with reduced USC. Now
  computed from the formula (tax on the next 100 euro).
- New select #u: reduced USC for full medical card holders under 70 / people 70+ with income <= 60,000.
- New option "Married or civil partners, one income" on #s (band 53,000, credits 4,000 + 2,000). Ids g, s, x kept.
- Output adds the PRSI credit line, the 2026 PRSI blend note, and weekly/fortnightly net.

Official sources, checked 14 December 2026:
- revenue.ie Tax relief charts, year=2026: single 2,000; married 4,000; SPCCC 1,900; employee (PAYE) 2,000; earned income
  2,000; rent tax credit 1,000 single / 2,000 couple; bands single 44,000, SPCCC 48,000, married one income 53,000,
  two incomes 53,000 + up to 35,000.
- revenue.ie Calculating your USC (2026 examples): 0.5% on first 12,012; 2% on next 16,688 (to 28,700); 3% on next 41,344
  (to 70,044); 8% balance; exemption limit 13,000; reduced rates example (medical card, under 60,000): 0.5% then 2%;
  example 50,000 -> 1,032.82 (matches our formula).
- gov.ie Department of Finance press release "Budget 2026 tax changes to come into effect on 1 January 2026": 2% USC ceiling
  +1,318 to 28,700; reduced USC for medical card holders under 60,000 extended to end of 2027; rent tax credit extended
  2026-2028 at 1,000 / 2,000; mortgage interest relief tapered (2026 claim capped at 625).
- gov.ie DSP "PRSI Class A rates" (updated 20 Jan 2026) and "PRSI 2026 Contribution Rates and User Guide SW14" (Jan 2026):
  AX/AL/A1 4.20% to 30 Sept 2026, 4.35% from 1 Oct 2026; A0 nil up to 352; PRSI credit max 12 a week reduced by one-sixth
  of earnings over 352.01, none above 424.
- revenue.ie Ready Reckoner post-Budget 2027 (Oct 2026) and gov.ie "Budget 2027 Tax Policy Changes Summary": 2027 single
  band 46,500 (+2,500), married one income 55,500; personal, employee and earned income credits 2,125 (+125); 2% USC ceiling
  +1,600 (to 30,300); SPCCC stays 1,900.
Left out (not verified on an official page today): 2027 PRSI rate (4.5% from Oct 2027 seen only in KPMG tables), employer
PRSI 11.25%/11.40% (only partly on gov.ie), age credit, two-income married band calculation, emergency tax rates.
Blocked fetches: revenue.ie/en/jobs-and-pensions/usc/standard-rates-thresholds.aspx, citizensinformation.ie PRSI page.
"""
import sys
sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/ie/take-home-pay-calculator.html'
CHK = '14 December 2026'
BAND = {'s': 44000, 'p': 48000, 'm': 53000}
CRED = {'s': 4000, 'p': 5900, 'm': 6000}


def prog(x, B):
    t, lo = 0, 0
    for hi, r in B:
        if x > lo:
            t += (min(x, hi) - lo) * r
        lo = hi
    return max(0, t)


def usc(g, red=False):
    if g <= 13000:
        return 0
    if red and g <= 60000:
        return prog(g, [(12012, .005), (float('inf'), .02)])
    return prog(g, [(12012, .005), (28700, .02), (70044, .03), (float('inf'), .08)])


def prsi_wk(w, r):
    if w <= 352:
        return 0
    cr = max(0, 12 - (w - 352.01) / 6) if w <= 424 else 0
    return max(0, w * r - cr)


def prsi(g):
    w = g / 52
    return 39 * prsi_wk(w, .042) + 13 * prsi_wk(w, .0435)


def prsi_credit(g):
    w = g / 52
    if w <= 352 or w > 424:
        return 0
    return 52 * min(max(0, 12 - (w - 352.01) / 6), w * .042)


def net(g, st='s', x=0, red=False):
    it = max(0, prog(g, [(BAND[st], .2), (float('inf'), .4)]) - CRED[st] - x)
    u = usc(g, red)
    pr = prsi(g)
    nt = g - it - u - pr
    return dict(g=g, it=it, usc=u, prsi=pr, tax=it + u + pr, net=nt, nm=nt / 12, nw=nt / 52)


def marg(g, **k):
    return (net(g + 100, **k)['tax'] - net(g, **k)['tax']) / 100


def e(x, d=0):
    return '€' + f'{x:,.{d}f}'


def p(x, d=1):
    return f'{x * 100:.{d}f}%'


form = '''<form class="card" id="form" onsubmit="return false"><h2>Your details</h2><label class="f"><span>Gross salary per year (€)</span><input id="g" inputmode="decimal" value="50,000"><small>Before tax, pension and anything else. Weekly pay × 52 or monthly × 12.</small></label><label class="f"><span>Tax status</span><select id="s"><option value="s" selected>Single</option><option value="p">Single parent (band €48,000 + €1,900 credit)</option><option value="m">Married or civil partners, one income (band €53,000)</option></select></label><label class="f"><span>USC rate</span><select id="u"><option value="0" selected>Standard USC</option><option value="1">Reduced: full medical card or aged 70+, income up to €60,000</option></select></label><label class="f"><span>Extra tax credits per year (€), e.g. rent credit</span><input id="x" inputmode="decimal" value="0"><small>Rent Tax Credit is up to €1,000 for a single person in 2026. Your Tax Credit Certificate shows your total.</small></label></form>'''

calc = '''function calc(){const g=Math.max(0,num('g')),st=$('s').value,red=$('u')&&$('u').value==='1',band=st==='p'?48000:st==='m'?53000:44000,cr=(st==='p'?5900:st==='m'?6000:4000)+Math.max(0,num('x'));
 const U=G=>G<=13000?0:(red&&G<=60000?prog(G,[[12012,.005],[Infinity,.02]]):prog(G,[[12012,.005],[28700,.02],[70044,.03],[Infinity,.08]]));
 const W=(w,r)=>{if(w<=352)return 0;const c=w<=424?Math.max(0,12-(w-352.01)/6):0;return Math.max(0,w*r-c)};
 const T=G=>{const it=Math.max(0,prog(G,[[band,.2],[Infinity,.4]])-cr),u=U(G),w=G/52,pr=39*W(w,.042)+13*W(w,.0435);return {it,u,pr,t:it+u+pr}};
 const o=T(g),net=g-o.t,mr=(T(g+100).t-o.t)/100,w=g/52,pcr=(w>352&&w<=424)?52*Math.min(Math.max(0,12-(w-352.01)/6),w*.042):0;
 const rows=[['Income tax (after credits)',mf(o.it),'neg'],['USC'+(red&&g<=60000&&g>13000?' (reduced rates)':''),mf(o.u),'neg'],['PRSI (4.2% to 30 Sept, 4.35% from 1 Oct)',mf(o.pr),'neg']];
 if(pcr>0)rows.push(['PRSI credit included',mf(pcr),'pos']);
 return big('Take-home pay per month',mf(net/12),'per year '+mf(net)+' · effective rate '+pc(o.t/Math.max(1,g)))+kv(rows.concat([['Weekly net',mf(net/52)],['Fortnightly net',mf(net/26)],['Tax on your next €100',mf(mr*100,2)+' ('+pc(mr,2)+')']]))}
'''

# ---------------- numbers ----------------
SAL = [25000, 30000, 35000, 40000, 45000, 50000, 60000, 70000, 80000, 100000, 120000]
R = {s: net(s) for s in SAL}
TBL = table(['Gross per year', 'Income tax', 'USC', 'PRSI', 'Net per year', 'Net per month', 'Net per week', 'Tax on next €100'],
            [[e(s), e(R[s]['it']), e(R[s]['usc']), e(R[s]['prsi']), e(R[s]['net']), e(R[s]['nm']), e(R[s]['nw']), e(marg(s) * 100)] for s in SAL])

E50 = R[50000]
u50 = usc(50000)
pr50 = prsi(50000)
E35 = net(35000)
E35p = net(35000, 'p')
E35r = net(35000, x=1000)
E20 = net(20000)
w20 = 20000 / 52
cr20 = max(0, 12 - (w20 - 352.01) / 6)
E80 = net(80000)
E80m = net(80000, 'm')
E45 = net(45000)
E45m = net(45000, red=True)
E70 = net(70000)
E75 = net(75000)
E12 = net(12500)
E14 = net(14000)
# 2027 preview, income tax + USC only (official Budget 2027 figures)
def it27(g):
    return max(0, prog(g, [(46500, .2), (float('inf'), .4)]) - 4250)
def usc27(g):
    return 0 if g <= 13000 else prog(g, [(12012, .005), (30300, .02), (70044, .03), (float('inf'), .08)])
PV = table(['Gross per year', 'Income tax + USC 2026', 'Income tax + USC 2027', 'Saving in 2027'],
           [[e(s), e(net(s)['it'] + net(s)['usc']), e(it27(s) + usc27(s)), e(net(s)['it'] + net(s)['usc'] - it27(s) - usc27(s))]
            for s in [30000, 40000, 50000, 60000, 80000]])
PTAB = table(['Weekly pay', 'PRSI before credit', 'PRSI credit', 'PRSI you pay (4.2%)'],
             [[e(w, 2), e(w * .042, 2), e(max(0, 12 - (w - 352.01) / 6) if 352 < w <= 424 else 0, 2), e(prsi_wk(w, .042), 2)]
              for w in [350, 360, 377, 400, 424, 450]])

BOX = ('<p class="hl-ans" style="background:#F3F8FF;border:1px solid #D6E6FD;border-radius:12px;padding:12px 14px;margin:0 0 14px;line-height:1.6">'
       f'On a salary of €50,000 in 2026 a single PAYE worker takes home about <b>{e(E50["net"])}</b> a year, or {e(E50["nm"])} a month. '
       'That uses the €44,000 standard rate band, €4,000 of personal and employee tax credits, USC with the 2% band now ending at €28,700, '
       'and employee PRSI of 4.2% up to 30 September and 4.35% from 1 October 2026.</p>')

ART = BOX + f'''<h2 id="table">Take-home pay at common salaries in 2026</h2>
<p>Single person, PAYE employee, PRSI Class A, standard USC, no extra credits. These are full-year figures for 2026, so PRSI is the blend of 39 weeks at 4.2% and 13 weeks at 4.35%.</p>
<div id="ex-table">{TBL}</div>
<p>The last column is what Revenue and the Department of Social Protection take from your next €100 of pay. From €25,000 up to €44,000 it is around 26 to 27 cent. Once you cross the €44,000 band it jumps to roughly 47 cent, and above €70,044 to over 52 cent. That is the number to think about before you take on overtime or a bonus, not the average rate.</p>

<h2 id="how">The three deductions on an Irish payslip</h2>
<p>Every PAYE worker in Ireland pays three things out of gross pay. They work in different ways, which is why a simple "percentage" never gives the right answer.</p>
<h3>Income tax: rate bands, then tax credits</h3>
<p>Take €50,000. The first €44,000 is taxed at 20% (€8,800). The other €6,000 is taxed at 40% (€2,400). That is €11,200 of gross tax.</p>
<p>Then your tax credits come off. A single employee gets the personal tax credit (€2,000) and the employee tax credit (€2,000). €11,200 − €4,000 = <b>€7,200</b> income tax for the year.</p>
<p>A tax credit is money off your tax bill, not off your income. A €1,000 credit saves you exactly €1,000, if you pay at least that much tax. The €44,000 is called the standard rate cut-off point (SRCOP) on your Tax Credit Certificate.</p>
<h3>USC: Universal Social Charge</h3>
<p>USC is a separate tax on gross income, with no credits. If your total income is €13,000 or less, you pay none. Above that, you pay it on all of your income, in bands:</p>
{table(['USC band 2026', 'Rate', 'USC on a full band'], [
    ['First €12,012', '0.5%', e(12012 * .005, 2)],
    ['€12,012.01 – €28,700', '2%', e((28700 - 12012) * .02, 2)],
    ['€28,700.01 – €70,044', '3%', e((70044 - 28700) * .03, 2)],
    ['Above €70,044', '8%', 'on the balance'],
])}
<p>Budget 2026 raised the top of the 2% band by €1,318, from €27,382 to €28,700. On €50,000 that gives Revenue’s own example figure of {e(u50, 2)}.</p>
<h3>PRSI: Pay Related Social Insurance</h3>
<p>PRSI pays for your social welfare entitlements: the State Pension (Contributory), Jobseeker’s Benefit, Illness Benefit, maternity benefit and more. Most employees are in Class A.</p>
<p>If you earn €352 a week or less, you pay no employee PRSI. Above that, you pay the full rate on all your pay, not just the part over €352. The rate was 4.2% until 30 September 2026 and went to <b>4.35%</b> from 1 October 2026. On €50,000 for the whole of 2026, that works out at {e(pr50, 2)}.</p>

<h2 id="rates">All the 2026 figures used</h2>
{table(['Item', '2026', 'Notes'], [
    ['Standard rate band, single', '€44,000 at 20%', 'Balance at 40%'],
    ['Standard rate band, single parent (SPCCC)', '€48,000 at 20%', 'Balance at 40%'],
    ['Standard rate band, married one income', '€53,000 at 20%', 'Two incomes: up to €35,000 more'],
    ['Personal tax credit', '€2,000 single / €4,000 married', ''],
    ['Employee tax credit', '€2,000', 'Also called the PAYE credit'],
    ['Earned income credit', '€2,000', 'Self-employed; not on top of a full employee credit'],
    ['Single Person Child Carer Credit', '€1,900', 'Main carer of a child, living alone'],
    ['Rent Tax Credit', 'up to €1,000 single, €2,000 couple', 'Extended to 2028'],
    ['USC exemption', 'income €13,000 or less', ''],
    ['USC bands', '0.5% / 2% / 3% / 8%', 'Ceilings €12,012 / €28,700 / €70,044'],
    ['Reduced USC', '0.5% then 2%', 'Full medical card or 70+, income up to €60,000; extended to end of 2027'],
    ['Employee PRSI, Class A', '4.2% to 30 Sept, 4.35% from 1 Oct', 'Nil if €352 a week or less'],
    ['PRSI credit', 'up to €12 a week', 'Weekly pay €352.01 – €424'],
])}

<h2 id="examples">Worked examples</h2>
<h3>€35,000: single, or a single parent, or renting</h3>
<p>A single person on €35,000 stays inside the 20% band. Gross tax is €7,000, minus €4,000 of credits = {e(E35['it'])}. USC is {e(E35['usc'], 2)} and PRSI {e(E35['prsi'], 2)}. Take-home: {e(E35['net'])} a year, {e(E35['nm'])} a month.</p>
<p>The same pay as a single parent claiming the Single Person Child Carer Credit: the extra €1,900 credit cuts income tax to {e(E35p['it'])}. Take-home rises to {e(E35p['net'])}, or {e(E35p['nm'])} a month. That is worth claiming in myAccount if you are the main carer and living alone with your child.</p>
<p>If instead you rent privately and claim the full €1,000 Rent Tax Credit, enter 1,000 in "Extra tax credits". Take-home goes to {e(E35r['net'])}. You claim it yourself in myAccount; it is not added automatically.</p>
<h3>€20,000: where the PRSI credit kicks in</h3>
<p>€20,000 a year is about {e(w20, 2)} a week. That is just above the €352 line, so PRSI is due, but the PRSI credit softens it. The credit starts at €12 a week and shrinks by one sixth of every euro you earn over €352.01. At {e(w20, 2)} a week the credit is {e(cr20, 2)}.</p>
{PTAB}
<p>The €377 row matches the worked example in the Department of Social Protection’s 2026 PRSI guide: PRSI of €15.83 minus a credit of €7.83 = €8.00 a week. Above €424 a week (about €22,048 a year), the credit is gone. One side effect: while the credit is shrinking, a pay rise costs you an extra 16.7 cent per euro in lost credit, so at €20,000 the calculator shows about 43 cent of each extra euro going in deductions.</p>
<p>At €20,000 income tax is zero, because 20% of €20,000 is €4,000, exactly the two credits. Total for the year: USC {e(E20['usc'], 2)}, PRSI {e(E20['prsi'], 2)}. Take-home {e(E20['net'])}.</p>
<h3>€80,000 for one earner, single versus married</h3>
<p>Single on €80,000: income tax {e(E80['it'])}, USC {e(E80['usc'])}, PRSI {e(E80['prsi'])}. Net {e(E80['net'])}, which is {e(E80['nm'])} a month.</p>
<p>Married with only one income, assessed jointly: the band is €53,000 and the credits are €4,000 personal plus €2,000 employee. Income tax drops to {e(E80m['it'])}, and net rises to {e(E80m['net'])}. USC and PRSI don’t change, because they are charged on each person’s own income.</p>
<h3>€45,000 with a medical card</h3>
<p>A full medical card holder under 70 earning €45,000 pays reduced USC: 0.5% on the first €12,012 and 2% on the rest. USC is {e(E45m['usc'], 2)} instead of {e(E45['usc'], 2)}, a saving of {e(E45['usc'] - E45m['usc'])}. A GP visit card does not count. Above €60,000 of income the normal rates apply again, so pick "Standard USC" there.</p>
<h3>A €5,000 raise from €70,000 to €75,000</h3>
<p>Net pay goes from {e(E70['net'])} to {e(E75['net'])}. You keep {e(E75['net'] - E70['net'])} of the €5,000, about {p((E75['net'] - E70['net']) / 5000, 0)}. Each extra euro here meets 40% income tax, 8% USC and PRSI. Putting part of a raise into a pension (AVCs) gets income tax relief at 40%, though USC and PRSI still apply.</p>
<h3>Just over the USC line</h3>
<p>The €13,000 USC exemption is all-or-nothing. On €12,500 you pay no USC at all. On €14,000 you pay {e(E14['usc'], 2)}, because once you pass €13,000 USC is charged on every euro. It is a small cliff, but it is real for part-time workers.</p>

<h2 id="payslip">Why your payslip may not match</h2>
<p>Irish payroll works on a cumulative basis. Your employer gets a Revenue Payroll Notification (RPN) with your credits and band for the year, and each payday it compares tax due so far this year with tax already paid. So the numbers above are yearly averages. A few common reasons your real payslip is different:</p>
<ul>
<li>You started a new job and your employer has no RPN for you yet. You go on emergency tax until you register the job in myAccount.</li>
<li>Your credits are split between two jobs, or between you and your spouse.</li>
<li>Pension contributions through payroll reduce income tax, but not USC or PRSI.</li>
<li>Benefit-in-kind, such as a company car or health insurance, adds to taxable pay.</li>
<li>In Q4 2026 PRSI is 4.35%, so late-year payslips show slightly more PRSI than early ones.</li>
</ul>
<p>Check your Tax Credit Certificate in myAccount (under PAYE Services) at least once a year. If a credit is missing, that is money you are overpaying every week.</p>

<h2 id="whatif">What changes in 2027</h2>
<p>Budget 2027 (October 2026) set the figures for next year. The single standard rate band goes up by €2,500 to €46,500. The personal, employee and earned income credits each go up by €125, to €2,125. The top of the 2% USC band rises by €1,600, to €30,300. The Single Person Child Carer Credit stays at €1,900.</p>
<p>For a single PAYE worker, income tax and USC together fall like this (PRSI left out here):</p>
{PV}
<p>The calculator above stays on 2026 rules, so you can check this year’s payslips and your end-of-year statement against it.</p>

<h2 id="faq" style="margin-top:22px">Frequently asked questions</h2>
'''

FAQ = [
    ('What is the take-home pay on €50,000 in Ireland in 2026?',
     f'About {e(E50["net"])} a year ({e(E50["nm"])} a month) for a single PAYE worker: {e(E50["it"])} income tax, {e(E50["usc"])} USC and {e(E50["prsi"])} PRSI.'),
    ('How much is €40,000 after tax in Ireland?',
     f'About {e(R[40000]["net"])} a year, or {e(R[40000]["nm"])} a month, for a single person in 2026 with the standard credits.'),
    ('What is the 2026 standard rate cut-off point for a single person?',
     '€44,000. Income up to that is taxed at 20% and the rest at 40%. A single parent claiming the Single Person Child Carer Credit gets €48,000; a married couple with one income gets €53,000.'),
    ('What are the tax credits for 2026?',
     'Personal tax credit €2,000 (single) or €4,000 (married), employee tax credit €2,000, earned income credit €2,000, Single Person Child Carer Credit €1,900 and Rent Tax Credit up to €1,000 for a single person.'),
    ('What are the USC rates in 2026?',
     '0.5% on the first €12,012, 2% up to €28,700, 3% up to €70,044 and 8% above that. You pay no USC if your total income is €13,000 or less.'),
    ('When did PRSI go up to 4.35%?',
     'On 1 October 2026. Employee Class A PRSI was 4.2% from 1 October 2025 to 30 September 2026, and is 4.35% from 1 October 2026.'),
    ('What is the PRSI credit?',
     'A weekly credit of up to €12 for employees earning between €352.01 and €424 a week. It shrinks by one sixth of your earnings over €352.01. At €352 a week or less you pay no employee PRSI.'),
    ('Do I pay USC if I have a medical card?',
     'Yes, but at reduced rates if you hold a full medical card (or are 70 or over) and your income is €60,000 or less: 0.5% on the first €12,012 and 2% on the rest. A GP visit card does not qualify.'),
    ('How much do I keep from a pay rise in Ireland?',
     f'It depends on your band. Below €44,000 a single person keeps about 73 cent of each extra euro. Between €44,000 and €70,044 about 52 to 53 cent. Above €70,044 about {e(100 - marg(80000) * 100)} of each extra €100.'),
    ('What changes in 2027?',
     'The single standard rate band rises to €46,500, the personal, employee and earned income credits rise to €2,125 each, and the 2% USC band ends at €30,300 instead of €28,700.'),
]
assert all('<' not in a for _, a in FAQ)

SRC = (f'<p class="note">Sources (checked {CHK}): '
       '<a href="https://www.revenue.ie/en/personal-tax-credits-reliefs-and-exemptions/tax-relief-charts/index.aspx?year=2026" rel="nofollow">Revenue – Tax rates, bands and reliefs 2026</a>; '
       '<a href="https://www.revenue.ie/en/jobs-and-pensions/usc/calculating-usc.aspx" rel="nofollow">Revenue – Calculating your USC</a>; '
       '<a href="https://www.gov.ie/en/department-of-finance/press-releases/t%C3%A1naiste-announces-budget-2026-tax-changes-to-come-into-effect-on-1-january-2026" rel="nofollow">Department of Finance – Budget 2026 tax changes from 1 January 2026</a>; '
       '<a href="https://www.gov.ie/en/publication/ffa563-prsi-class-a-rates" rel="nofollow">Department of Social Protection – PRSI Class A rates</a>; '
       '<a href="https://assets.gov.ie/static/documents/cb168977/PRSI_C20260116_Contribution_Rates_and_User_Guide_-_SW_14_-_English_Version_-_January_2026_.pdf-web.pdf" rel="nofollow">DSP – PRSI 2026 Contribution Rates and User Guide (SW14)</a>; '
       '<a href="https://www.revenue.ie/en/corporate/documents/statistics/ready-reckoner.pdf" rel="nofollow">Revenue – Ready Reckoner, post-Budget 2027</a>; '
       '<a href="https://assets.gov.ie/static/documents/3aa2894e/Budget_2027_-_Tax_Policy_Changes_Summary_-_Eng.pdf" rel="nofollow">Department of Finance – Budget 2027 tax policy changes</a>. '
       'Examples use this calculator’s formula. For guidance only; your Tax Credit Certificate and Revenue decide.</p>')

ART += ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + SRC

TITLE = 'Ireland Take-Home Pay Calculator 2026 – Income Tax, USC and PRSI'
DESC = ('Net pay in Ireland 2026: 20%/40% income tax, €44,000 band, €4,000 credits, USC to €28,700 at 2%, PRSI 4.2% then 4.35% '
        'from 1 October, PRSI credit.')

if __name__ == '__main__':
    print(len(TITLE), len(DESC))
    for s in SAL:
        r = R[s]; print(s, round(r['it']), round(r['usc'], 2), round(r['prsi'], 2), round(r['net']), round(marg(s), 4))
    print('E35', E35['net'], E35p['net'], E35r['net'], 'E20', E20['usc'], E20['prsi'], E20['net'], cr20)
    print('E80', E80['net'], E80m['net'], E80m['it'], 'E45', E45['usc'], E45m['usc'], 'raise', E75['net'] - E70['net'], 'E14', E14['usc'])
    out = build(P, TITLE, DESC, ART, FAQ, form=form, calc=calc)
    add_top(out, [('By', 'Hong Life Calculators'), ('Checked', CHK), ('Sources', 'Revenue, Department of Finance, DSP')],
            [('form', 'Calculator'), ('table', 'Net pay at common salaries'), ('how', 'Tax, USC and PRSI'),
             ('rates', '2026 figures'), ('examples', 'Worked examples'), ('payslip', 'Why your payslip differs'),
             ('whatif', 'What changes in 2027'), ('faq', 'FAQ')],
            'On this page', views=('#ex-table', 'en'))
    print(out)
