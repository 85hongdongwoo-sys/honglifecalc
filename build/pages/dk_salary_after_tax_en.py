"""Denmark – salary after tax 2026 (English, for people working in Denmark), enriched 12 Dec 2026.
Written fresh for expats/newcomers (tax card, forskudsopgørelse, MitID, researcher scheme) – not a translation of
/dk/loen-efter-skat-beregner.html. Worked examples are computed with the page's own formula (Python re-implementation net()).

Calculator fixed / extended (input ids g, k, c kept):
- ATP (employee share) was missing: same bug as the Danish page had. New select #atp (DKK 99 / 66 / 33 / 0 a month).
  ATP comes off before AM-bidrag and personal income; the employment deduction still uses the full AM base (info.skat.dk C.A.4.3.7),
  identical to build/pages/dk_loen_efter_skat.py.
- Middle-tax row label always said 7.5% even when the tax ceiling cut the rate; it now shows the real rate.
- Output formatted as "DKK 27,141" (the page's en-DK Intl locale printed "27.141 kr." with Danish separators, confusing on an
  English page). Result now also shows ATP, net per year and marginal tax.
- New checkboxes: single-parent extra employment deduction (#ef), senior deduction (#sen), and the tax scheme for researchers /
  highly paid employees (#fs): 8% AM-bidrag + 27% of the rest = 32.84% (skat.dk), no personal allowance or deductions, ATP still paid.
- Same inline calc is only on this page (Danish sister page already fixed in its own overlay) -> no patch script.

Official sources, checked 12 December 2026:
- svmn.dk (Skatteministeriet) "Personskatteloven" 2026/2027: bottom tax 12.01%, middle tax 7.5% over DKK 641,200 (2027: 659,900),
  top tax 7.5% over 777,900 (2027: 800,500), top-top tax 5% over 2,592,700 (2027: 2,668,200), personal allowance 54,100
  (2027: 55,700), tax ceiling 44.57%.
- skat.dk "Bundskat, mellemskat, topskat og toptopskat": thresholds measured after AM-bidrag.
- skat.dk (en) labour market contribution: 8% of salary after ATP and own pension contribution.
- info.skat.dk C.A.4.3.7: employment deduction 12.75%, max 63,300 (reached at 496,471); single parents 11.5%, max 50,600;
  senior deduction 1.4%, max 6,100 (2026-2028), two income years before state pension age.
- info.skat.dk C.A.4.3.8: job deduction 4.5% above 235,200, max 3,100.
- virk.dk ATP rates (updated 12.10.2026): monthly paid, 117+ h: 99 + 198; 78-116 h: 66 + 132; 39-77 h: 33 + 66; under 39 h: 0.
- skat.dk (en) Tax scheme for researchers: 32.84% ("labour market contributions + 27%"), min. guaranteed monthly salary
  DKK 65,400 (2026) / 67,300 (2027), max 7 years once in a lifetime, not liable to Danish tax in the past 10 years,
  no deductions from A-income.
- skat.dk (en) Get a tax card as a non-Danish employee: 55% withheld without a tax card; TastSelv with MitID (usually immediate,
  up to 5 days) or digital form 04.063 (about 2 weeks); can apply 1 month before the job starts.
- skat.dk (en) The Danish tax cards: primary / secondary / tax-exemption card; AM-bidrag 8% still paid with a tax-exemption card.
- skat.dk (en) Your guide to working in Denmark: CPR/tax number (3 months, EU/EEA/Swiss 6 months), NemKonto, MitID via bank or
  Citizen Service Centre, transport deduction above 24 km round trip (field 417), årsopgørelse available in March.
Left out (not verifiable today): national average municipal and church tax 2026 and named municipalities' rates (skm.dk not
reachable from our tool; dst.dk releases found only cover property tax), transport deduction per-km rates, whether the 65,400
researcher-scheme salary limit is measured before or after AM-bidrag (skat.dk page does not say), mellemskat phase-out details,
hourly ATP rates, pension contribution rates.
"""
import sys; sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/dk/salary-after-tax-calculator.html'
CHK = '12 Dec 2026'


def net(g, K=.25, C=0.0, atp=1188, ef=False, sen=False, fs=False):
    am = max(0, g - atp) * .08
    p = max(0, g - atp - am)
    if fs:
        ft = p * .27
        tax = am + ft
        n = g - atp - tax
        return dict(g=g, am=am, p=p, tax=tax, atp=atp, net=n, nm=n / 12, kom=0, bund=0, mel=0, top=0, tt=0, ft=ft)
    bf = min(g * .1275, 63300)
    jf = min(max(0, g - 235200) * .045, 3100)
    efr = min(g * .115, 50600) if ef else 0
    sr = min(g * .014, 6100) if sen else 0
    si = max(0, p - bf - jf - efr - sr)
    pf = 54100
    kom = max(0, si - pf) * (K + C)
    bund = max(0, p - pf) * .1201
    loft = max(0, K + .1201 + .075 - .4457)
    mel = max(0, p - 641200) * max(0, .075 - loft)
    top = max(0, p - 777900) * .075
    tt = max(0, p - 2592700) * .05
    tax = am + kom + bund + mel + top + tt
    n = g - atp - tax
    return dict(g=g, am=am, p=p, bf=bf, jf=jf, efr=efr, sr=sr, si=si, kom=kom, bund=bund, mel=mel, top=top, tt=tt,
                tax=tax, atp=atp, net=n, nm=n / 12, loft=loft)


def marg(g, **kw):
    return 1 - (net(g + 1000, **kw)['net'] - net(g, **kw)['net']) / 1000


def d(x):
    return f"DKK {x:,.0f}"


def pct(x, k=1):
    return f"{x * 100:.{k}f}%"


MONTHS = [30000, 40000, 50000, 60000, 70000, 85000, 100000]
R = {m: net(m * 12) for m in MONTHS}
R5 = net(500000)
assert abs(R5['nm'] - 27140.66) < 0.01, R5['nm']   # same as the fixed Danish page, cross-checked live there
OLD5 = net(500000, atp=0)
assert abs(OLD5['net'] - 326376) < 1              # the old FAQ figure (no ATP)
gm = 641200 / .92 + 1188
gt = 777900 / .92 + 1188
assert net(gm - 1)['mel'] == 0 and net(gm + 100)['mel'] > 0
K23 = net(500000, K=.23); K26 = net(500000, K=.26); CH = net(500000, C=.007)
FS654 = net(65400 * 12, fs=True); N654 = net(65400 * 12)
FS85 = net(85000 * 12, fs=True); N85 = net(85000 * 12)
FS120 = net(120000 * 12, fs=True); N120 = net(120000 * 12)
EF = net(420000, ef=True); E0 = net(420000)
PT = net(20000 * 12, atp=396)
RAISE_A = net(55000 * 12); RAISE_B = net(60000 * 12)

ex_rows = []
for m in MONTHS:
    r = R[m]
    ex_rows.append([d(m), d(m * 12), d(r['am'] / 12), d((r['kom'] + r['bund']) / 12), d((r['mel'] + r['top']) / 12),
                    '<b>' + d(r['nm']) + '</b>', pct(r['tax'] / (m * 12)), pct(marg(m * 12), 0)])

form = '''<form class="card" id="form" onsubmit="return false"><h2>Your details</h2><label class="f"><span>Gross salary per year (DKK)</span><input id="g" inputmode="decimal" value="500,000"><small>Monthly salary × 12. Do not include the employer's pension contribution.</small></label><label class="f"><span>Municipal tax rate – kommuneskat (%)</span><input id="k" inputmode="decimal" value="25.0"><small>Shown on your forskudsopgørelse at skat.dk. It depends on the kommune where you live.</small></label><label class="f"><span>Church tax – kirkeskat (%), 0 if you are not a member</span><input id="c" inputmode="decimal" value="0"></label><label class="f"><span>ATP (your share)</span><select id="atp"><option value="1188" selected>Full time, 117+ hours/month: DKK 99/month</option><option value="792">78–116 hours/month: DKK 66/month</option><option value="396">39–77 hours/month: DKK 33/month</option><option value="0">Under 39 hours/month or no ATP</option></select></label><label class="chk"><input type="checkbox" id="fs"> Tax scheme for researchers / highly paid (32.84%)</label><label class="chk"><input type="checkbox" id="ef"> Single parent (extra employment deduction)</label><label class="chk"><input type="checkbox" id="sen"> Senior deduction (two years before state pension age)</label></form>'''

calc = '''function calc(){const g=num('g'),K=num('k')/100,C=num('c')/100,atp=$('atp')?+$('atp').value:0,fs=$('fs')&&$('fs').checked,ef=$('ef')&&$('ef').checked,sen=$('sen')&&$('sen').checked;
 const F=x=>{const v=Math.round(x);return (v<0?'−':'')+'DKK '+new Intl.NumberFormat('en-GB',{maximumFractionDigits:0}).format(Math.abs(v))},P=(x,d)=>new Intl.NumberFormat('en-GB',{maximumFractionDigits:d==null?1:d}).format(x*100)+'%';
 if(g<=0)return big('Take-home pay per month','—','Enter your gross yearly salary');
 const T=(x)=>{const a=Math.max(0,x-atp)*.08,q=Math.max(0,x-atp-a);if(fs)return a+q*.27;const s=Math.max(0,q-Math.min(x*.1275,63300)-Math.min(Math.max(0,x-235200)*.045,3100)-(ef?Math.min(x*.115,50600):0)-(sen?Math.min(x*.014,6100):0)),l=Math.max(0,K+.1201+.075-.4457);return a+Math.max(0,s-54100)*(K+C)+Math.max(0,q-54100)*.1201+Math.max(0,q-641200)*Math.max(0,.075-l)+Math.max(0,q-777900)*.075+Math.max(0,q-2592700)*.05};
 const am=Math.max(0,g-atp)*.08,p=Math.max(0,g-atp-am),mg=(T(g+1000)-T(g))/1000;
 if(fs){const ft=p*.27,tax=am+ft,net=g-atp-tax;
  return big('Take-home pay per month',F(net/12),'researcher scheme · total tax '+P(tax/g))+kv([['ATP (your share)',F(-atp),'neg'],['AM-bidrag (8%)',F(-am),'neg'],['Scheme tax (27% after AM-bidrag)',F(-ft),'neg'],['Net per year',F(net),'t']])+'<p class="note">Scheme: 8% + 27% = 32.84% of salary, no personal allowance or deductions, no municipal, bottom, middle or top tax. Only if Skattestyrelsen has accepted you for the scheme.</p>'}
 const bf=Math.min(g*.1275,63300),jf=Math.min(Math.max(0,g-235200)*.045,3100),efr=ef?Math.min(g*.115,50600):0,sr=sen?Math.min(g*.014,6100):0,si=Math.max(0,p-bf-jf-efr-sr),pf=54100;
 const kom=Math.max(0,si-pf)*(K+C),bund=Math.max(0,p-pf)*.1201,loft=Math.max(0,K+.1201+.075-.4457),mel=Math.max(0,p-641200)*Math.max(0,.075-loft),top=Math.max(0,p-777900)*.075,tt=Math.max(0,p-2592700)*.05,tax=am+kom+bund+mel+top+tt,net=g-atp-tax;
 const rows=[['ATP (your share)',F(-atp),'neg'],['AM-bidrag (8%)',F(-am),'neg'],['Municipal tax'+(C?' + church tax':''),F(-kom),'neg'],['Bottom tax (12.01%)',F(-bund),'neg'],['Middle tax ('+P(Math.max(0,.075-loft),2)+')',F(-mel),'neg'],['Top + top-top tax',F(-(top+tt)),'neg'],['Deductions used against municipal tax',F(bf+jf+efr+sr),'pos'],['Net per year',F(net),'t']];
 return big('Take-home pay per month',F(net/12),'total tax '+P(tax/g)+' · marginal tax about '+P(mg))+kv(rows)+'<p class="note">2026 rules: personal allowance DKK 54,100, employment deduction 12.75% (max DKK 63,300), job deduction max DKK 3,100, tax ceiling 44.57%. Pension, capital income and other deductions not included.</p>'}'''

FAQ = [
    ("What is DKK 500,000 a year after tax in Denmark in 2026?",
     f"About <b>{d(R5['net'])}</b> a year, or {d(R5['nm'])} a month, with 25% municipal tax, no church tax and full-time ATP. Tax (AM-bidrag plus income taxes) is {d(R5['tax'])}, which is {pct(R5['tax'] / 500000)} of the gross salary."),
    ("How much is DKK 50,000 a month after tax?",
     f"Around {d(R[50000]['nm'])} a month at 25% municipal tax, no church tax and full ATP. If you pay into a company pension, your own share comes off before tax, so the payout is lower but so is the tax."),
    ("What happens if I start work without a tax card?",
     "Your employer must then withhold 55% of your salary. You get the extra back later through your tax assessment, but it can be a painful first month. Apply for the tax card as soon as you have a signed contract; skat.dk lets you apply from one month before the start date."),
    ("Do I need MitID to get a Danish tax card?",
     "Not always. If you already live in Denmark with a CPR number and a registered address, you can do it in TastSelv with MitID, usually at once. If you don't meet those conditions yet, use Skattestyrelsen's digital form 04.063 with your contract and passport or ID card. That takes about two weeks."),
    ("When do I pay middle tax (mellemskat) in 2026?",
     f"When your personal income after ATP and AM-bidrag passes DKK 641,200. For a full-time employee that is a gross salary of about {d(gm)} a year ({d(gm / 12)} a month). Only the part above the line costs the extra 7.5%."),
    ("Is the old Danish top tax gone?",
     f"It was renamed. From 2026 the tax that used to be called topskat is the middle tax, 7.5% above DKK 641,200. A new top tax adds another 7.5% above DKK 777,900 (about {d(gt)} gross), and a top-top tax of 5% starts above DKK 2,592,700."),
    ("Who can use the 32.84% researcher tax scheme?",
     "Researchers with at least a PhD-level qualification, or key employees with a guaranteed monthly salary of at least DKK 65,400 in 2026 (DKK 67,300 in 2027). You must not have been liable to Danish tax in the previous 10 years. It lasts at most 7 years, once in a lifetime, and you get no deductions while on it."),
    ("Why did this page show DKK 27,198 a month before and now DKK 27,141?",
     f"The old calculator skipped ATP. The employee share for a full-time job is DKK 99 a month, and it comes off your pay before AM-bidrag. With ATP included the result for DKK 500,000 is {d(R5['nm'])} a month. The money is not lost: it builds your ATP pension."),
    ("What is the personal allowance in Denmark in 2026?",
     "DKK 54,100 a year. You pay no municipal, church or bottom tax on that slice of income. It goes on your primary tax card, so only one employer should use it. For 2027 it rises to DKK 55,700."),
    ("Why is my payslip different from the calculator?",
     "Usually because of your own pension contribution, deductions you entered on the forskudsopgørelse (commuting over 24 km round trip, interest, union fees), how your employer spreads the allowance over the months, or a wrong municipality or income estimate on your tax card. Fix the forskudsopgørelse and the tax card follows."),
]

summary = (f'<p><b>Short answer:</b> On a gross salary of <b>DKK 500,000</b> a year you keep about <b>{d(R5["nm"])}</b> a month in 2026 '
           '(25% municipal tax, no church tax, full-time ATP). Everyone pays 8% AM-bidrag and 12.01% bottom tax; the 7.5% middle tax starts at '
           'DKK 641,200 after AM-bidrag and the new 7.5% top tax at DKK 777,900. Without a tax card your employer withholds 55%.</p>')

art = summary + f'''
<h2 id="table">Take-home pay at common monthly salaries</h2>
<p>Job offers in Denmark are almost always given as a monthly gross salary, so the table starts there. All rows use the calculator above with 25% municipal tax, no church tax, full-time ATP and no pension. "Total tax" is AM-bidrag plus all income taxes as a share of gross pay. ATP is taken off but not counted as tax.</p>
<div id="ex-table">{table(['Gross / month', 'Gross / year', 'AM-bidrag / month', 'Municipal + bottom tax / month', 'Middle + top tax / month', 'Take-home / month', 'Total tax', 'Tax on next DKK 100'], ex_rows)}</div>
<p>The last column is the marginal rate: how much of an extra DKK 100 goes to tax. It sits around {pct(marg(480000), 0)} up to about DKK 41,000 a month, rises to {pct(marg(600000), 0)} once the employment deduction is used up, then jumps to about {pct(marg(720000), 0)} once you cross the middle-tax line, and to about {pct(marg(1020000), 0)} above the new top-tax line. People moving from countries with a flat tax are often surprised by the first jump, not by the average rate.</p>

<h2 id="how">How Danish tax on a salary is built</h2>
<p>There is no single Danish "income tax rate". Your pay goes through a few layers, each worked out on a slightly different amount. Here is DKK 500,000 a year with 25% municipal tax, step by step.</p>
<ol>
<li>ATP first. Your share is DKK 99 a month, DKK 1,188 a year. ATP is the labour market supplementary pension; your employer pays DKK 198 a month on top.</li>
<li>AM-bidrag (labour market contribution): 8% of what is left = {d(R5['am'])}. Everyone with a salary pays it, even people with a tax-exemption card.</li>
<li>Personal income: {d(R5['p'])}. The middle and top tax lines are measured on this number, not on your gross pay.</li>
<li>Bottom tax (bundskat): 12.01% of personal income above the DKK 54,100 allowance = {d(R5['bund'])}.</li>
<li>Municipal tax (kommuneskat): first the employment deduction ({d(R5['bf'])}) and the job deduction ({d(R5['jf'])}) are subtracted, then the allowance. 25% of the rest = {d(R5['kom'])}.</li>
<li>Take-home: 500,000 − 1,188 − {R5['am']:,.0f} − {R5['bund']:,.0f} − {R5['kom']:,.0f} = <b>{d(R5['net'])}</b> a year, {d(R5['nm'])} a month.</li>
</ol>
<p>A deduction (fradrag) is an amount you don't pay tax on. It is not cash in your pocket. The full employment deduction of DKK 63,300 only lowers municipal tax, so at 25% it is worth about DKK 15,800 a year.</p>

<h2 id="rates">2026 rates and limits</h2>
{table(['Item', '2026', 'Worked out on'], [
    ['AM-bidrag', '8%', 'Salary after ATP and your own pension contribution'],
    ['Personal allowance (personfradrag)', 'DKK 54,100', 'Municipal, church and bottom tax'],
    ['Bottom tax (bundskat)', '12.01%', 'Personal income above the allowance'],
    ['Middle tax (mellemskat)', '7.5% above DKK 641,200', 'Personal income after AM-bidrag'],
    ['Top tax (topskat)', '7.5% above DKK 777,900', 'Personal income after AM-bidrag'],
    ['Top-top tax (toptopskat)', '5% above DKK 2,592,700', 'Personal income after AM-bidrag'],
    ['Tax ceiling (skatteloft)', '44.57%', 'Municipal + bottom + middle tax, church tax not counted'],
    ['Employment deduction', '12.75%, max DKK 63,300', 'Earned income; full from DKK 496,471'],
    ['Job deduction', '4.5% above DKK 235,200, max DKK 3,100', 'Earned income'],
    ['Single-parent extra deduction', '11.5%, max DKK 50,600', 'Earned income'],
    ['Senior deduction (new)', '1.4%, max DKK 6,100', 'Two income years before state pension age'],
    ['ATP, full time', 'DKK 99/month (employer DKK 198)', 'At least 117 hours a month'],
    ['Researcher scheme', '32.84% flat', 'Gross salary, no deductions'],
])}
<p>2026 is the first year of the new tax reform. The name "topskat" now belongs to a new, higher bracket, so older guides that talk about "top tax" for ordinary high earners usually mean what is now the middle tax. The employment deduction is also bigger than before: 12.75% of earned income, up to DKK 63,300. For 2027 the Ministry of Taxation has already published the indexed figures: allowance DKK 55,700, middle-tax line DKK 659,900, top-tax line DKK 800,500. This calculator uses 2026 only.</p>

<h2 id="start">Your first payslip: tax card, CPR and MitID</h2>
<p>The Danish system works well once it knows you, and badly before. Your employer does not decide how much tax to take. They read your tax card (skattekort) electronically from Skattestyrelsen, the Danish Tax Agency. If there is no tax card, they withhold <b>55%</b>. That is the classic first-month shock for new arrivals.</p>
<p>The order that usually works:</p>
<ul>
<li>Get a CPR number or a personal tax number. You need one if you stay 3 months or more (6 months for EU/EEA and Swiss citizens).</li>
<li>Apply for the tax card. With a CPR number, a Danish address and MitID you can do it in TastSelv on skat.dk, usually instantly and at most in about 5 days. Without them, use the digital form 04.063 with your contract and passport or ID card. Expect about two weeks. You can apply from one month before your start date.</li>
<li>Get MitID, the Danish digital ID, through your bank or a Citizen Service Centre (bring photo ID).</li>
<li>Register a NemKonto. This is the bank account where salary and tax refunds land. It can be a Danish or a foreign account.</li>
</ul>
<p>The tax card is built from your forskudsopgørelse, the preliminary income assessment. It is a forecast: your expected salary for the year, your municipality, church membership and deductions. If you arrive in, say, September, make sure the expected salary is what you will actually earn in Denmark this year, not twelve months of it. A forecast that is too high means too much tax taken now and a refund next spring. In March you get the årsopgørelse, the tax assessment notice that settles the year.</p>
<p>The card itself comes in three kinds. The primary card (hovedkort) carries your allowance and goes to your main employer. A secondary card (bikort) is for any second job and has no allowance, so every krone is taxed. A tax-exemption card (frikort) is for people who expect to earn less than the allowance. Even on a frikort you still pay the 8% AM-bidrag.</p>

<h2 id="scheme">The researcher scheme: 32.84% instead of the normal rates</h2>
<p>Denmark has a special scheme for researchers and highly paid people coming from abroad. Officially it is "the tax scheme for researchers" (forskerskatteordningen); in English it is often called the expat scheme. You pay 8% AM-bidrag and then 27% on the rest, <b>32.84%</b> of salary in total. No personal allowance, no deductions, no municipal, middle or top tax. It runs for at most 7 years and can only be used once in a lifetime.</p>
<p>The main conditions on skat.dk: you are a researcher with at least a PhD-level qualification, or a key employee with a guaranteed salary of at least DKK 65,400 a month in 2026 (DKK 67,300 in 2027), and you have not been liable to tax in Denmark in the previous 10 years. The conditions must be met the whole time, and there may be no more than a month between jobs. Your employer normally handles the registration.</p>
{table(['Gross / month', 'Normal rules / month', 'Researcher scheme / month', 'Difference / month'], [
    [d(65400), d(N654['nm']), d(FS654['nm']), d(FS654['nm'] - N654['nm'])],
    [d(85000), d(N85['nm']), d(FS85['nm']), d(FS85['nm'] - N85['nm'])],
    [d(120000), d(N120['nm']), d(FS120['nm']), d(FS120['nm'] - N120['nm'])],
])}
<p>Normal rules here mean 25% municipal tax and no church tax; both columns include full-time ATP. The gain starts at once, and it grows with salary because the middle and top tax never apply. Over seven years at DKK 85,000 a month the difference adds up to roughly {d((FS85['net'] - N85['net']) * 7)}, before any pay rises. If you think you qualify, raise it with your employer before you sign, since the salary has to be guaranteed in the contract. Tick the box in the calculator to see your own figure.</p>

<h2 id="kommune">Where you live changes your tax</h2>
<p>Municipal tax is the biggest single item for most people, and it is set by each kommune. You find your own rate in the forskudsopgørelse. If you move, update your address and the tax card follows. Here is the effect at DKK 500,000 a year:</p>
{table(['Municipal tax', 'Take-home / month', 'Take-home / year', 'vs 25%'], [
    ['23%', d(K23['nm']), d(K23['net']), '+' + d(K23['net'] - R5['net'])],
    ['25%', d(R5['nm']), d(R5['net']), '—'],
    ['26%', d(K26['nm']), d(K26['net']), '−' + d(R5['net'] - K26['net'])],
    ['25% + 0.7% church tax', d(CH['nm']), d(CH['net']), '−' + d(R5['net'] - CH['net'])],
])}
<p>Church tax applies only if you are a member of the Danish National Church (folkekirken). If you have never joined it, enter 0. Not sure? Your forskudsopgørelse shows whether church tax is being charged.</p>

<h2 id="whatif">What changes if…</h2>
<h3>…I work part time?</h3>
<p>ATP depends on your hours. At 39–77 hours a month you pay DKK 33 instead of 99. A part-time salary of DKK 20,000 a month with the lower ATP rate leaves about {d(PT['nm'])} a month. At low pay the job deduction gives less, because it only counts income above DKK 235,200.</p>
<h3>…I'm a single parent?</h3>
<p>If you receive the extra child benefit for single parents, you also get an extra employment deduction of 11.5% of earned income, up to DKK 50,600. At DKK 35,000 a month the payout rises from {d(E0['nm'])} to {d(EF['nm'])}.</p>
<h3>…a raise pushes me over the middle-tax line?</h3>
<p>You never lose money on a raise. Going from DKK 55,000 to 60,000 a month takes take-home pay from {d(RAISE_A['nm'])} to {d(RAISE_B['nm'])}. You keep {d(RAISE_B['nm'] - RAISE_A['nm'])} of the DKK 5,000, less than before the line, but still more than nothing.</p>
<h3>…I live in a high-tax kommune and earn a lot?</h3>
<p>The tax ceiling kicks in. If municipal tax plus 12.01% bottom tax plus 7.5% middle tax would be above 44.57%, the middle tax is cut by the difference. That only happens when municipal tax is above 25.06%. The calculator shows the reduced middle-tax rate in the result.</p>

<p>One honest tip: use this page to compare offers or to sanity-check a payslip. For the money actually withheld, your own forskudsopgørelse is what counts, and correcting it early saves you a large bill or a long wait for a refund.</p>

<h2 id="faq" style="margin-top:22px">Frequently asked questions</h2>
''' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + f'''
<p class="note">Sources (checked {CHK}): <a href="https://svmn.dk/tal-og-metode/satser/satser-og-beloebsgraenser-i-lovgivningen/personskatteloven" rel="nofollow">Ministry of Taxation – rates in the Personal Tax Act 2026 and 2027</a>; <a href="https://skat.dk/hjaelp/bundskat-mellemskat-topskat-og-toptopskat" rel="nofollow">Skattestyrelsen – bottom, middle, top and top-top tax</a>; <a href="https://skat.dk/en-us/individuals/labour-market-contribution" rel="nofollow">Skattestyrelsen – labour market contribution</a>; <a href="https://info.skat.dk/data.aspx?oid=2273718" rel="nofollow">Legal guide C.A.4.3.7 – employment, single-parent and senior deduction</a>; <a href="https://info.skat.dk/data.aspx?oid=2273725" rel="nofollow">C.A.4.3.8 – job deduction</a>; <a href="https://virk.dk/vejledning/atp/atp-arbejdsgiver/atp-satser/" rel="nofollow">Virk – ATP contribution rates</a>; <a href="https://skat.dk/en-us/businesses/employees-and-pay/non-danish-labour/tax-scheme-for-researchers" rel="nofollow">Skattestyrelsen – tax scheme for researchers</a>; <a href="https://skat.dk/en-us/businesses/employees-and-pay/non-danish-labour/get-a-tax-card-as-a-non-danish-employee" rel="nofollow">Get a tax card as a non-Danish employee</a>; <a href="https://skat.dk/en-us/individuals/income-preliminary-income-assessment-and-tax-assessment-notice/tax-card/the-danish-tax-cards" rel="nofollow">The Danish tax cards</a>; <a href="https://skat.dk/en-us/individuals/cross-border-tax-matters/your-guide-to-working-in-denmark" rel="nofollow">Your guide to working in Denmark</a>. Examples are calculated with the formula in this calculator. For guidance only; your forskudsopgørelse and payslip decide.</p>'''

out = build(P, 'Denmark Salary After Tax 2026 – Calculator with ATP and Expat Scheme',
            'Take-home pay in Denmark 2026: AM-bidrag 8%, bottom tax 12.01%, middle and new top tax, ATP and the 32.84% researcher scheme. Tax card tips for newcomers.',
            art, FAQ, form=form, calc=calc)
add_top(out, [('By', 'Hong Life Calculators'), ('Checked', CHK), ('Sources', 'Skattestyrelsen, Ministry of Taxation, Virk/ATP')],
        [('form', 'Calculator'), ('table', 'Take-home at common salaries'), ('how', 'How the tax is built'),
         ('rates', '2026 rates and limits'), ('start', 'Tax card, CPR and MitID'), ('scheme', 'Researcher scheme 32.84%'),
         ('kommune', 'Where you live'), ('whatif', 'What changes if…'), ('faq', 'FAQ')],
        'On this page', views=('#ex-table', 'en'))
print(out)
for m in MONTHS: print(m, round(R[m]['nm']), round(marg(m * 12), 3))
print('gm', round(gm), 'gt', round(gt), 'FS', round(FS654['nm']), round(N654['nm']), round(FS85['nm']), round(N85['nm']), round(FS120['nm']), round(N120['nm']))
print('K', round(K23['nm']), round(K26['nm']), round(CH['nm']), 'EF', round(E0['nm']), round(EF['nm']), 'PT', round(PT['nm']), 'raise', round(RAISE_A['nm']), round(RAISE_B['nm']))
print('marg', marg(480000), marg(720000), marg(1020000))
