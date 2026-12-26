"""/no/salary-after-tax-calculator.html (2026-12-14) - English twin (lang="en-NO") for foreign workers / expats in Norway.
Written fresh in English; not a translation of /no/lonn-etter-skatt-kalkulator.html.
Worked examples use the page's own formula (Python re-implementation net() below, identical to the new JS calc).

Calculator bug fixed (input ids g, f kept):
- Finnmark/Nord-Troms box applied 2.0% instead of 4.0% on bracket-tax step 2 (NOK 318,300-725,050): code
  `[725050,fm?.02:.04]`. Skatteetaten (Forskuddsutskrivingen 2026) says bracket tax in the action zone is the same as the rest
  of the country (the last reduced step, step 3, was equalised from income year 2024). Now 4.0% for everyone.
- The Finnmark/Nord-Troms special income deduction of NOK 45,000 (class 1, skatteloven 15-5; reduces general income only,
  not trygdeavgift or bracket tax) was missing. Now deducted before the 18.5% rate.
- New select #age: 17-69 (trygdeavgift 7.6%, PAYE 25%) / under 17 or over 69 (trygdeavgift 5.1%, PAYE 22.5%).
- New select #paye: ordinary tax vs PAYE scheme (kildeskatt pa lonn, flat 25% / 22.5%; not allowed above NOK 725,050).
- Output now in "NOK 37,985" format (the en-NO Intl locale printed "37 985 kr" on an English page), plus net per year,
  monthly net over 12 months, marginal tax on the next NOK 1,000, and the PAYE-vs-ordinary difference.
- SHARED: the same wrong code `[725050,fm?.02:.04]` is in /no/lonn-etter-skatt-kalkulator.html (only other page; grep).

Official sources, checked 14 December 2026:
- skatteetaten.no/en/rates/bracket-tax/ (2026): 0 to 226,100 none; 1.7% to 318,300; 4.0% to 725,050; 13.7% to 980,100;
  16.8% to 1,467,200; 17.8% above.
- skatteetaten.no/en/rates/general-income/ (2026): 22.0%; Troms and Finnmark action zone 18.5%.
- skatteetaten.no/en/rates/national-insurance-contributions/ (2026): wages 7.6%; under 17 / over 69 5.1%; self-employed 10.8%;
  pensions 5.1%; lower limit NOK 99,650; never more than 25% of income above it.
- Skatteetaten "Forskuddsutskrivingen 2026" (uttalelse): personfradrag class 1 NOK 114,540; minstefradrag wages 46% max 95,700
  (pension 40% max 75,400); bracket table as above; action zone: trinn 3 same as rest of country from 2024; fellesskatt 8.25%
  (4.75% in action zone); special deduction NOK 45,000 class 1, no effect on trygdeavgift/bracket tax; action zone = Finnmark
  plus Karlsoy, Kvaenangen, Kafjord, Lyngen, Nordreisa, Skjervoy and Storfjord; table deduction spread over 10.5 months,
  full table-free month in June only if paid by the employer the whole earning year, half deduction in December;
  PAYE 25% (17-69), 22.5% (under 17 / over 69), 17.4% if not a member of the National Insurance Scheme; PAYE income cap
  2026 = trinn 3 limit NOK 725,050; PAYE uses 12 months' deduction without holiday/December relief.
  (The skatteetaten.no/en/rates/personal-allowance/ and /minimum-standard-deduction/ pages, as fetched, showed 108,550 and
  92,000 without a year label: these are 2025 figures; the 2026 uttalelse above is used.)
- skatteetaten.no/en/business-and-organisation/employer/.../paye-scheme/: PAYE for foreign workers with short work stays and the
  first year as tax resident; fixed 25%; same deduction all 12 months; holiday pay taxed; pension contributions and union fees do
  not reduce the basis; can opt out for an ordinary tax deduction card at any time, also for previous years.
- skatteetaten.no/en/person/taxes/work-allowance/: pilot for about 100,000 randomly selected people born 1991-2006 from income
  year 2026; income NOK 210,000-657,500; max reduction NOK 27,500 at 345,000; no effect under PAYE.
- arbeidstilsynet.no/en/.../holiday-pay/: min 10.2% (12.5% over 60); collective agreements with five weeks normally 12%
  (14.3% over 60); based on previous year's earnings; no holiday pay in first year if you did not work the year before; taxed like
  normal income, extra tax withheld over the rest of the year.
Left out (not verifiable on an official page today): 2027 rates (regjeringen.no blocked for our tools), municipal-level details,
OTP pension contribution levels, union fee deduction cap, commuter/travel deduction amounts, standard deduction for foreign
workers (abolished; no current official text read).
"""
import sys
sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/no/salary-after-tax-calculator.html'
CHK = '14 December 2026'
B = [(226100, 0), (318300, .017), (725050, .04), (980100, .137), (1467200, .168), (float('inf'), .178)]


def prog(x):
    t, lo = 0, 0
    for hi, r in B:
        if x > lo:
            t += (min(x, hi) - lo) * r
        lo = hi
    return max(0, t)


def net(g, fm=False, old=False, paye=False):
    if paye:
        tax = g * (.225 if old else .25)
        return dict(g=g, tax=tax, net=g - tax, nm=(g - tax) / 12, alm=0, tr=0, tk=0, md=0)
    md = min(g * .46, 95700)
    ai = max(0, g - md - 114540 - (45000 if fm else 0))
    alm = ai * (.185 if fm else .22)
    tr = min(g * (.051 if old else .076), max(0, (g - 99650) * .25))
    tk = prog(g)
    tax = alm + tr + tk
    return dict(g=g, md=md, ai=ai, alm=alm, tr=tr, tk=tk, tax=tax, net=g - tax, nm=(g - tax) / 12)


def marg(g, **k):
    return (net(g + 1000, **k)['tax'] - net(g, **k)['tax']) / 1000


def n(x):
    return f'NOK {x:,.0f}'


def p(x, d=1):
    return f'{x * 100:.{d}f}%'


form = '''<form class="card" id="form" onsubmit="return false"><h2>Your details</h2><label class="f"><span>Gross salary per year (NOK)</span><input id="g" inputmode="decimal" value="600,000"><small>Everything you are paid in the year, including holiday pay. Monthly pay × 12 is a fair first guess.</small></label><label class="f"><span>Age in 2026</span><select id="age"><option value="0" selected>17 to 69</option><option value="1">Under 17 or over 69</option></select></label><label class="f"><span>Tax method</span><select id="paye"><option value="0" selected>Ordinary tax deduction card</option><option value="1">PAYE scheme (flat 25%)</option></select><small>PAYE is only for foreign workers on short stays or in their first year as tax resident, with pay up to NOK 725,050.</small></label><label class="chk"><input type="checkbox" id="f"> Tax address in Finnmark or Nord-Troms (action zone)</label></form>'''

calc = '''function calc(){const g=Math.max(0,num('g')),fm=$('f').checked,old=$('age')&&$('age').value==='1',pay=$('paye')&&$('paye').value==='1';
 const nk=x=>'NOK '+Math.round(x).toLocaleString('en-GB'),pp=x=>(x*100).toFixed(1)+'%';
 const T=(G,F)=>{const md=Math.min(G*.46,95700),ai=Math.max(0,G-md-114540-(F?45000:0)),alm=ai*(F?.185:.22),tr=Math.min(G*(old?.051:.076),Math.max(0,(G-99650)*.25)),tk=prog(G,[[226100,0],[318300,.017],[725050,.04],[980100,.137],[1467200,.168],[Infinity,.178]]);return {md,alm,tr,tk,tax:alm+tr+tk}};
 const o=T(g,fm),mr=(T(g+1000,fm).tax-o.tax)/1000;
 if(pay&&g<=725050){const r=old?.225:.25,t=g*r,nt=g-t;const rows=[['PAYE tax ('+pp(r)+' of gross)',nk(t),'neg'],['Net per year',nk(nt)],['Ordinary tax would be',nk(o.tax)+' ('+pp(o.tax/Math.max(1,g))+')'],[t>o.tax?'PAYE costs you':'PAYE saves you',nk(Math.abs(t-o.tax))+' a year',t>o.tax?'neg':'pos']];
  return big('Net salary per month (PAYE)',nk(nt/12),'flat '+pp(r)+', no deductions')+kv(rows)}
 const net=g-o.tax,nt=pay?[['PAYE not allowed','Above NOK 725,050 PAYE cannot be used in 2026, so this is ordinary tax.','neg']]:[];
 return big('Net salary per month',nk(net/12),'total tax '+pp(o.tax/Math.max(1,g))+' of gross')+kv(nt.concat([['Tax on general income ('+(fm?'18.5%':'22%')+')',nk(o.alm),'neg'],['National insurance ('+(old?'5.1%':'7.6%')+')',nk(o.tr),'neg'],['Bracket tax (trinnskatt)',nk(o.tk),'neg'],['Total tax',nk(o.tax),'neg'],['Net per year',nk(net),'pos'],['Minimum standard deduction',nk(o.md)],['Personal allowance',fm?'NOK 114,540 + NOK 45,000 action-zone deduction':'NOK 114,540'],['Tax on your next NOK 1,000',nk(mr*1000)+' ('+pp(mr)+')']]))}
'''

# ---------------- numbers ----------------
SAL = [300000, 400000, 450000, 500000, 600000, 700000, 800000, 1000000, 1200000, 1500000]
R = {s: net(s) for s in SAL}
TBL = table(['Gross per year', 'Gross per month', 'Total tax', 'Tax share', 'Net per year', 'Net per month', 'Tax on next NOK 1,000'],
            [[n(s), n(s / 12), n(R[s]['tax']), p(R[s]['tax'] / s), n(R[s]['net']), n(R[s]['nm']), n(marg(s) * 1000)] for s in SAL])

E6 = net(600000)
step1 = (318300 - 226100) * .017
step2_6 = (600000 - 318300) * .04
E45 = net(450000)
P45 = net(450000, paye=True)
E70 = net(700000)
P70 = net(700000, paye=True)
BE = None  # break-even PAYE vs ordinary
for s in range(200000, 725051, 50):
    if net(s, paye=True)['tax'] <= net(s)['tax']:
        BE = s
        break
F55 = net(550000, fm=True)
O55 = net(550000)
RA = net(700000)
RB = net(760000)
O66 = net(600000, old=True)
LOW = net(120000)
PTAB = table(['Gross per year', 'Ordinary card: tax', 'PAYE 25%: tax', 'Difference'],
             [[n(s), n(net(s)['tax']), n(net(s, paye=True)['tax']),
               ('PAYE costs ' if net(s, paye=True)['tax'] > net(s)['tax'] else 'PAYE saves ') + n(abs(net(s, paye=True)['tax'] - net(s)['tax']))]
              for s in [300000, 400000, 500000, 600000, 700000]])
FTAB = table(['Gross per year', 'Rest of Norway: net', 'Action zone: net', 'Extra per year'],
             [[n(s), n(net(s)['net']), n(net(s, fm=True)['net']), n(net(s, fm=True)['net'] - net(s)['net'])] for s in [400000, 550000, 700000, 900000]])
# rough monthly withholding on a table card: annual tax / 10.5
W60 = E6['tax'] / 10.5

BOX = ('<p class="hl-ans" style="background:#F3F8FF;border:1px solid #D6E6FD;border-radius:12px;padding:12px 14px;margin:0 0 14px;line-height:1.6">'
       f'On a salary of NOK 600,000 in 2026 you keep about <b>{n(E6["net"])}</b> a year, or {n(E6["nm"])} a month spread over twelve months. '
       'Tax is 22% on general income after a 46% minimum deduction (max NOK 95,700) and a NOK 114,540 personal allowance, plus 7.6% national insurance '
       'and the bracket tax from NOK 226,100. Foreign workers on short stays can choose a flat 25% (PAYE) up to NOK 725,050.</p>')

ART = BOX + f'''<h2 id="table">Take-home pay at common salaries (2026)</h2>
<p>These are full-year figures for someone aged 17 to 69 with an ordinary tax deduction card, no extra deductions, living outside Finnmark and Nord-Troms. "Net per month" divides the year by twelve. Your real payslips will not look that even, and the section on June and December explains why.</p>
<div id="ex-table">{TBL}</div>
<p>The last column is your marginal tax: what the state takes from one more NOK 1,000 of pay. It jumps at NOK 725,050, where the 13.7% bracket step starts. Even so, a raise always leaves you with more money. Nobody in Norway loses net pay by earning more.</p>

<h2 id="how">How Norway taxes a salary</h2>
<p>Norway splits income tax into three pieces, and you pay all three on a normal job. The calculator adds them up for you.</p>
<p><b>Tax on general income (alminnelig inntekt).</b> General income is your salary minus deductions. On a normal job the two big ones are automatic. The minimum standard deduction (minstefradrag) is 46% of your pay, capped at <b>NOK 95,700</b>, and it replaces your real job expenses. Then the personal allowance (personfradrag) of NOK 114,540 comes off. What is left is taxed at 22%.</p>
<p><b>National insurance contribution (trygdeavgift).</b> This is 7.6% of gross pay. It pays for your rights in the National Insurance Scheme (folketrygden), such as sick pay, parental benefit and pension. Nothing is due on income up to NOK 99,650, and just above that it is phased in: it can never be more than 25% of what you earn above NOK 99,650.</p>
<p><b>Bracket tax (trinnskatt).</b> A step tax on gross pay, with no deductions. The first NOK 226,100 is free. After that each step has its own rate, and only the part of your pay inside a step is taxed at that step's rate.</p>
<h3>The 2026 figures in one table</h3>
{table(['Item', '2026', 'Applies to'], [
    ['Tax on general income', '22% (18.5% in the action zone)', 'Gross pay minus deductions'],
    ['Minimum standard deduction, wages', '46%, max NOK 95,700', 'Reached at about NOK 208,000 of pay'],
    ['Personal allowance, class 1', 'NOK 114,540', 'General income'],
    ['National insurance, wages (age 17–69)', '7.6%', 'Gross pay above NOK 99,650, phased in'],
    ['National insurance, under 17 / over 69', '5.1%', 'Gross pay'],
    ['National insurance, self-employed', '10.8%', 'Business income'],
    ['Bracket tax step 1', '1.7%', 'NOK 226,100 – 318,300'],
    ['Bracket tax step 2', '4.0%', 'NOK 318,300 – 725,050'],
    ['Bracket tax step 3', '13.7%', 'NOK 725,050 – 980,100'],
    ['Bracket tax step 4', '16.8%', 'NOK 980,100 – 1,467,200'],
    ['Bracket tax step 5', '17.8%', 'Above NOK 1,467,200'],
    ['PAYE scheme', '25% flat (22.5% under 17 / over 69)', 'Gross pay up to NOK 725,050'],
    ['Action-zone special deduction', 'NOK 45,000', 'General income only'],
])}
<p>The bracket tax is the same in the whole country. An older version of this calculator gave Finnmark and Nord-Troms a lower 2.0% rate on step 2. That was wrong: Skatteetaten confirms the action zone has had the same bracket rates as everyone else since the 2024 income year. The 18.5% rate and the NOK 45,000 deduction are the only income-tax breaks there.</p>

<h2 id="examples">Worked examples</h2>
<h3>NOK 600,000 a year, step by step</h3>
<p>Start with the deduction. 46% of 600,000 is 276,000, far above the cap, so you get NOK 95,700. Take that and the personal allowance off: 600,000 − 95,700 − 114,540 = {n(E6['ai'])} of general income. At 22% that is <b>{n(E6['alm'])}</b>.</p>
<p>National insurance is 7.6% of 600,000 = {n(E6['tr'])}. The bracket tax has two parts: 1.7% on the NOK 92,200 between 226,100 and 318,300 gives {n(step1)}, and 4.0% on the NOK 281,700 above 318,300 gives {n(step2_6)}. Together {n(E6['tk'])}.</p>
<p>Total tax: {n(E6['tax'])}, or {p(E6['tax'] / 600000)} of your pay. You keep {n(E6['net'])}, which is {n(E6['nm'])} a month if spread evenly.</p>
<h3>NOK 450,000 on PAYE versus an ordinary card</h3>
<p>A welder from Poland comes for a six-month contract paid at a rate of NOK 450,000 a year. On an ordinary card the full-year tax is {n(E45['tax'])}, about {p(E45['tax'] / 450000)}. On PAYE it is a flat 25%, {n(P45['tax'])}. At this pay PAYE costs him {n(P45['tax'] - E45['tax'])} more, but he gets it simple: no tax return in Norway, the same deduction every month.</p>
<p>At NOK 700,000 it turns round. Ordinary tax is {n(E70['tax'])} ({p(E70['tax'] / 700000)}), PAYE is {n(P70['tax'])}. Here PAYE saves {n(E70['tax'] - P70['tax'])}. Using this calculator's formula, the two cost the same at about {n(BE)} a year. Below that the ordinary card is cheaper, above it PAYE is, until the NOK 725,050 ceiling.</p>
{PTAB}
<p>Two cautions. The comparison assumes you would get only the standard deductions anyway. Every extra deduction you are entitled to on an ordinary card widens the gap in its favour. And if you are paid for only part of the year, your real yearly income is lower, which makes the ordinary card even better.</p>
<h3>NOK 550,000 in Tromsø versus Alta</h3>
<p>Tromsø is not in the action zone. Alta is, because all of Finnmark is. On NOK 550,000 a nurse in Tromsø keeps {n(O55['net'])} a year. In Alta, with the 18.5% rate and the extra NOK 45,000 deduction, she keeps {n(F55['net'])}. The difference is {n(F55['net'] - O55['net'])} a year, about {n((F55['net'] - O55['net']) / 12)} a month.</p>
{FTAB}
<p>The action zone (tiltakssonen) is all of Finnmark plus seven municipalities in Nord-Troms: Karlsøy, Kvænangen, Kåfjord, Lyngen, Nordreisa, Skjervøy and Storfjord. What counts is where you are registered as living (your tax address), not where your employer is.</p>
<h3>A raise from NOK 700,000 to 760,000</h3>
<p>This raise crosses the NOK 725,050 line. Net pay goes from {n(RA['net'])} to {n(RB['net'])}, so you keep {n(RB['net'] - RA['net'])} of the extra NOK 60,000. That is {p((RB['net'] - RA['net']) / 60000)}. On the part above the line the state takes {p(marg(740000))} of each krone, against {p(marg(700000))} just below it.</p>
<h3>Age 70, still working, NOK 600,000</h3>
<p>Over 69 the national insurance rate drops to 5.1%. On NOK 600,000 that is {n(O66['tr'])} instead of {n(E6['tr'])}, and net pay rises to {n(O66['net'])}. Pick "Under 17 or over 69" in the calculator to see it.</p>
<h3>A low income, NOK 120,000</h3>
<p>Students with a side job often land here. The deduction is 46% = NOK 55,200 and the personal allowance covers the rest, so general income tax is zero. Bracket tax is zero too, because 120,000 is below 226,100. Only national insurance remains, and the phase-in rule caps it at 25% × (120,000 − 99,650) = {n(LOW['tr'])}, well under the full 7.6% ({n(120000 * .076)}). The cap stops mattering at about NOK 143,000; above that you pay the full 7.6%.</p>

<h2 id="payescheme">PAYE: the flat 25% for foreign workers</h2>
<p>PAYE (Pay As You Earn, in Norwegian kildeskatt på lønn) is a simple option for foreign workers. Your employer withholds a fixed 25% of gross pay, and that is your final Norwegian tax. You do not file a tax return for that income.</p>
<p>Who can use it in 2026:</p>
<ul>
<li>foreign workers on a short work stay in Norway, or in their first year as tax resident here;</li>
<li>with pay of no more than <b>NOK 725,050</b> in the year (the bracket step 3 line). Above that you must switch to ordinary tax;</li>
<li>age 17 to 69 for the 25% rate. Under 17 or over 69 the rate is 22.5%, and 17.4% if you are not a member of the National Insurance Scheme.</li>
</ul>
<p>PAYE has no deductions at all. Pension contributions and union fees do not lower the tax. It also has no tax-free June and no half tax in December: the same 25% comes off all twelve months, holiday pay included.</p>
<p>You can opt out at any time and ask for an ordinary tax deduction card instead, even for earlier years. My plain view: below roughly NOK 670,000 an ordinary card costs less, often by thousands, so PAYE is mainly worth it for its simplicity or close to the ceiling.</p>

<h2 id="june">Why June and December payslips look different</h2>
<p>With an ordinary card your employer uses a tax table (tabelltrekk). The year's tax is spread over 10.5 months, not 12. In June you usually get your holiday pay (feriepenger) and no tax is taken that month. In December only half the usual tax is taken.</p>
<p>On NOK 600,000 the full-year tax of {n(E6['tax'])} spread over 10.5 months is roughly {n(W60)} withheld in a normal month. Your real table deduction can differ a little, but the pattern is the same: bigger deductions from January to May and July to November, a light June and December.</p>
<p>The catch for newcomers: a tax-free June only works in full if you were paid by the same employer through the whole earning year. And holiday pay is based on what you earned last year. The legal minimum is 10.2% of last year's pay (12.5% if you are over 60), and many collective agreements give 12% with five weeks of holiday. If you did not work in Norway last year, you get holiday time but no holiday pay. In your first June here, your employer may simply pay a normal salary with normal tax, or cut pay for the holiday weeks, so plan for a thin June.</p>
<p>None of this changes the yearly total. It only moves the tax around within the year. The tax assessment (skatteoppgjøret) in spring settles the difference.</p>

<h2 id="start">Getting started: tax card, ID number and the tax return</h2>
<p>You need a tax deduction card (skattekort) before your first pay. Without one, your employer must withhold <b>50%</b>. Most foreign workers first have to attend an ID check: you book an appointment at one of the tax offices that do ID control, and no card is issued until you have been there. After that the card links to your Norwegian ID number, either a national identity number (fødselsnummer) or a D number. Your employer can also apply for the card on your behalf.</p>
<p>Once you have the card, check the numbers on it in "My tax deduction card" on skatteetaten.no. If you expect a mortgage, a long commute or no income for part of the year, change the estimate there. That fixes the monthly deduction now instead of a bill or a refund next year.</p>
<p>Each spring you get a pre-filled tax return (skattemelding). Check it, add what is missing, and you get the settlement later in the year. If you used PAYE only, you do not need to file for that income.</p>

<h2 id="whatif">What changes if…</h2>
<h3>…I have deductions beyond the standard ones?</h3>
<p>On an ordinary card any extra deduction lowers general income, never the bracket tax or national insurance. So each NOK 1,000 of deduction saves you NOK 220, or NOK 185 in the action zone. On PAYE nothing changes: Skatteetaten says pension contributions and union fees do not reduce the PAYE basis.</p>
<h3>…I was picked for the young workers' trial?</h3>
<p>From 2026 Norway is testing a work allowance on about 100,000 people born 1991 to 2006, chosen at random. It cuts tax by up to NOK 27,500 for incomes of NOK 210,000 to 657,500, with the most at NOK 345,000. Only selected people get it, and it is already on their tax card. The calculator leaves it out.</p>
<h3>…I am self-employed?</h3>
<p>Then national insurance on business income is 10.8%, not 7.6%, and the rules for deductions are different. This calculator is built for wages only, so treat its result as a rough floor for a freelancer.</p>
<h3>…I move to Finnmark halfway through the year?</h3>
<p>The action-zone rules follow your registered address. Skatteetaten builds the NOK 45,000 deduction into the tax card for people whose tax address is inside the zone when the yearly cards are made. If you move in or out later in the year, your card may not match. Check it in "My tax deduction card"; the tax assessment the next year settles what you actually owe.</p>

<h2 id="faq" style="margin-top:22px">Frequently asked questions</h2>
'''

FAQ = [
    ('How much is NOK 600,000 after tax in Norway in 2026?',
     f'About {n(E6["net"])} a year, or {n(E6["nm"])} a month over twelve months. Total tax is {n(E6["tax"])}, which is {p(E6["tax"] / 600000)} of gross pay.'),
    ('How much is NOK 500,000 after tax in Norway?',
     f'About {n(R[500000]["net"])} a year, or {n(R[500000]["nm"])} a month, with an ordinary tax card outside the action zone.'),
    ('What is the income tax rate in Norway in 2026?',
     'General income is taxed at 22% (18.5% in Finnmark and Nord-Troms). On top come 7.6% national insurance and the bracket tax from 1.7% to 17.8%. The highest combined rate on wages is 47.4%.'),
    ('What are the bracket tax limits for 2026?',
     '1.7% from NOK 226,100, 4.0% from 318,300, 13.7% from 725,050, 16.8% from 980,100 and 17.8% from 1,467,200.'),
    ('Is PAYE 25% better than an ordinary tax card?',
     f'Only at higher pay. With this calculator’s formula the ordinary card is cheaper below about {n(BE)} a year, and PAYE is cheaper from there up to the NOK 725,050 ceiling. PAYE also means no Norwegian tax return for that income.'),
    ('Who can use the PAYE scheme in Norway?',
     'Foreign workers on a short work stay or in their first year as tax resident, earning no more than NOK 725,050 in 2026. You can opt out for an ordinary card at any time.'),
    ('Why is there no tax in June in Norway?',
     'With a table card the year’s tax is spread over 10.5 months: none in June, half in December. You only get a fully tax-free June if the same employer paid you the whole earning year.'),
    ('How much holiday pay do I get in Norway?',
     'At least 10.2% of last year’s pay (12.5% over 60). Collective agreements with five weeks usually give 12%. In your first year with no Norwegian earnings the year before, you get no holiday pay.'),
    ('Do I pay less tax in Finnmark and Nord-Troms?',
     f'Yes, on general income: 18.5% instead of 22% and an extra NOK 45,000 deduction. On NOK 550,000 that leaves about {n(F55["net"] - O55["net"])} more per year. Bracket tax and national insurance are the same as elsewhere.'),
    ('What is the personal allowance in Norway for 2026?',
     'NOK 114,540 (class 1). It is deducted from general income only, so it saves 22% of that amount: about NOK 25,200 of tax.'),
]
assert all('<' not in a for _, a in FAQ)

SRC = (f'<p class="note">Sources (checked {CHK}): '
       '<a href="https://www.skatteetaten.no/en/rettskilder/type/uttalelser/uttalelser/forskuddsutskrivingen-2026/" rel="nofollow">Skatteetaten – Forskuddsutskrivingen 2026 (rates, action zone, PAYE, June/December)</a>; '
       '<a href="https://www.skatteetaten.no/en/rates/bracket-tax/" rel="nofollow">Skatteetaten – Bracket tax</a>; '
       '<a href="https://www.skatteetaten.no/en/rates/general-income/" rel="nofollow">Skatteetaten – General income</a>; '
       '<a href="https://www.skatteetaten.no/en/rates/national-insurance-contributions/" rel="nofollow">Skatteetaten – National Insurance contributions</a>; '
       '<a href="https://www.skatteetaten.no/en/business-and-organisation/employer/the-a-melding/the-a-melding-guide/special-groups/paye-scheme/" rel="nofollow">Skatteetaten – The PAYE scheme</a>; '
       '<a href="https://www.skatteetaten.no/en/person/taxes/work-allowance/" rel="nofollow">Skatteetaten – Work allowance for young people</a>; '
       '<a href="https://www.arbeidstilsynet.no/en/working-hours-and-organisation-of-work/holiday/holiday-pay/" rel="nofollow">Arbeidstilsynet – Holiday pay</a>. '
       'Examples use this calculator’s formula. For guidance only; your tax deduction card and tax assessment decide.</p>')

ART += ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + SRC

TITLE = 'Norway Salary After Tax Calculator 2026 – Net Pay, PAYE 25%'
DESC = ('Net salary in Norway 2026: 22% tax, 7.6% national insurance, bracket tax from NOK 226,100, NOK 114,540 allowance. '
        'PAYE 25% for foreign workers compared.')

if __name__ == '__main__':
    print(len(TITLE), len(DESC), 'BE', BE)
    for s in SAL:
        print(s, round(R[s]['tax']), round(R[s]['net']), round(R[s]['nm']), round(marg(s), 3))
    print('E45', round(E45['tax']), round(P45['tax']), 'E70', round(E70['tax']), round(P70['tax']))
    print('F55', round(F55['net']), round(O55['net']), 'raise', round(RA['net']), round(RB['net']), 'old', round(O66['net']), 'low', round(LOW['tr']), round(W60))
    out = build(P, TITLE, DESC, ART, FAQ, form=form, calc=calc)
    add_top(out, [('By', 'Hong Life Calculators'), ('Checked', CHK), ('Sources', 'Skatteetaten, Arbeidstilsynet')],
            [('form', 'Calculator'), ('table', 'Net pay at common salaries'), ('how', 'How the tax works'),
             ('examples', 'Worked examples'), ('payescheme', 'PAYE 25%'), ('june', 'June and December'),
             ('start', 'Tax card and ID number'), ('whatif', 'What changes if…'), ('faq', 'FAQ')],
            'On this page', views=('#ex-table', 'en'))
    print(out)
