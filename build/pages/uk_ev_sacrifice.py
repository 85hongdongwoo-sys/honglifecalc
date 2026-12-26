"""/uk/ev-salary-sacrifice-calculator.html — UK, enriched 2026-12-10.
Official figures checked 10 Dec 2026 (GOV.UK / HMRC only):
- Budget 2026 OOTLAR Annex A (gov.uk/government/publications/budget-2026-overview-of-tax-legislation-and-rates-ootlar/annex-a-rates-and-allowances):
  PA £12,570; basic £1–37,700; higher £37,701–125,140; additional over £125,140; 20/40/45% (2026-27 and 2027-28 identical);
  employee NI 8% PT–UEL, 2% above; employer 15%; ZEV appropriate percentage 4% (2026-27), 5% (2027-28).
- Taxation of company cars 2028-29 and 2029-30 (published 30 Oct 2024): ZEV +2 points a year (7% / 9%), 1–50g/km hybrids 18% / 19%,
  maximum 38% / 39%.
- Taxation of company cars 2030-31 and 2031-32 (published 28 Oct 2026): ZEV 9% -> 10% for 2030-31.
- Rates and thresholds for employers 2026 to 2027: PT £12,570 (£1,048 a month), UEL £50,270, ST £5,000, Class 1A 15%,
  Scottish bands 19% to £3,967 / 20% to £16,956 / 21% to £31,092 / 42% to £62,430 / 45% to £125,140 / 48% above;
  NMW from 1 April 2026: £12.71 (21+), £10.85 (18–20), £8.00 (under 18, apprentices); advisory electricity rates 7p home / 15p public.
- LPC news 26 Nov 2025: NLW £12.71 from 1 April 2026.
- EIM44060: OpRA rules do not apply to cars with CO2 of 75g/km or less.
- Changes to salary sacrifice for pensions from April 2029: NI relief capped at £2,000 a year for pension contributions only.
Left out: April 2027 NMW rates (not found on an official page today); tax bands for 2028-29 onwards.
Examples computed with the page's own formula (re-implemented below)."""
import sys; sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
P = '/uk/ev-salary-sacrifice-calculator.html'
CHK = '10 December 2026'


def pa(ani): return max(0, 12570 - max(0, ani - 100000) / 2)


def itax(inc, sco=False):
    p = pa(inc); t = max(0, inc - p)
    B = [(3967, .19), (16956, .20), (31092, .21), (62430, .42), (125140, .45), (1e18, .48)] if sco else [(37700, .2), (125140, .4), (1e18, .45)]
    tax = 0; lo = 0
    for hi, r in B:
        if t > lo: tax += (min(t, hi) - lo) * r
        lo = hi
    return tax


def ni(e): return max(0, min(e, 50270) - 12570) * .08 + max(0, e - 50270) * .02


def ev(sal, l, lp, pct=.04, sco=False):
    s1 = sal - 12 * l; bik = lp * pct
    cost = ((sal - itax(sal, sco) - ni(sal)) - (s1 - itax(s1 + bik, sco) - ni(s1))) / 12
    biktax = (itax(s1 + bik, sco) - itax(s1, sco)) / 12
    saved = (itax(sal, sco) + ni(sal) - itax(s1, sco) - ni(s1)) / 12
    return cost, biktax, saved, s1


def g(x, d=0):
    return f'£{x:,.{d}f}'


form = '''<form class="card" id="form" onsubmit="return false"><h2>Your numbers</h2><style>.money::before{content:"£"}</style><label class="f"><span>Annual gross salary before the sacrifice</span><div class="money"><input id="sal" inputmode="decimal" value="60,000"></div><small>Basic pay plus regular overtime and bonus for the tax year.</small></label><label class="f"><span>Monthly gross salary sacrifice</span><div class="money"><input id="l" inputmode="decimal" value="550"></div><small>The figure on your scheme quote, usually including insurance and maintenance.</small></label><label class="f"><span>Car list price (P11D value)</span><div class="money"><input id="lp" inputmode="decimal" value="42,000"></div></label><label class="f"><span>Tax year</span><select id="y"><option value="0.04" selected>2026/27 – 4% BIK</option><option value="0.05">2027/28 – 5% BIK</option><option value="0.07">2028/29 – 7% BIK</option><option value="0.09">2029/30 – 9% BIK</option></select><small>Later years use 2026/27 tax bands.</small></label><label class="f"><span>Where you pay income tax</span><select id="b"><option value="ruk" selected>England, Wales or Northern Ireland</option><option value="sco">Scotland</option></select></label><label class="f"><span>Hours you work a week</span><input id="h" inputmode="decimal" value="37.5"><small>Used for the minimum wage check (£12.71 an hour, age 21+).</small></label></form>'''

calc = '''function calc(){const sal=Math.max(0,num('sal')),l=Math.max(0,num('l')),lp=Math.max(0,num('lp')),pct=+$('y').value,sco=$('b').value=='sco',h=Math.max(0,num('h'));
 const PA=a=>Math.max(0,12570-Math.max(0,a-100000)/2),
 TX=inc=>{const t=Math.max(0,inc-PA(inc)),B=sco?[[3967,.19],[16956,.2],[31092,.21],[62430,.42],[125140,.45],[1e18,.48]]:[[37700,.2],[125140,.4],[1e18,.45]];let x=0,lo=0;for(const [hi,r] of B){if(t>lo)x+=(Math.min(t,hi)-lo)*r;lo=hi}return x},
 NI=e=>Math.max(0,Math.min(e,50270)-12570)*.08+Math.max(0,e-50270)*.02;
 const s1=sal-12*l,bik=lp*pct,net0=sal-TX(sal)-NI(sal),net1=s1-TX(s1+bik)-NI(s1),cost=(net0-net1)/12,
 saved=(TX(sal)+NI(sal)-TX(s1)-NI(s1))/12,bt=(TX(s1+bik)-TX(s1))/12,nmw=12.71*h*52;
 let warn='';if(s1<0)warn='<p class="note">The sacrifice is bigger than your salary.</p>';else if(h>0&&s1<nmw)warn='<p class="note"><b>Below the minimum wage:</b> '+gbp(s1,0)+' a year after the sacrifice is less than '+gbp(nmw,0)+' ('+h+' hours × £12.71 × 52 weeks). An employer cannot let salary sacrifice take your pay under the National Living Wage, so this amount would not be allowed.</p>';
 if(sal>100000&&s1+bik<=100000)warn+='<p class="note">Your adjusted net income falls to '+gbp(s1+bik,0)+', so you keep the full £12,570 personal allowance.</p>';
 return big('Real monthly cost',gbp2(cost),'for '+gbp2(l)+' a month gross')+kv([['Income tax and NI saved',gbp2(saved),'pos'],['Benefit-in-kind tax ('+Math.round(pct*100)+'% of '+gbp(lp,0)+')',gbp2(bt),'neg'],['Drop in take-home pay',gbp2(cost),'t'],['Saving vs paying '+gbp(l,0)+' from take-home pay',gbp2(l-cost),'pos'],['Salary after the sacrifice',gbp(s1,0)+' a year'],['Effective discount',sal&&l?pc((l-cost)/l,0):'–']])+warn+'<p class="note">'+(sco?'Scottish':'England, Wales and NI')+' income tax bands for 2026/27, employee Class 1 NI. Pension, student loan and other deductions are not included.</p>'}'''

# ---- examples (same formula as calc) ----
EX = [
    ('£35,000', 35000, 400, 32000, .04, False),
    ('£60,000', 60000, 550, 42000, .04, False),
    ('£60,000 (Scotland)', 60000, 550, 42000, .04, True),
    ('£90,000', 90000, 650, 48000, .04, False),
    ('£110,000', 110000, 800, 55000, .04, False),
    ('£150,000', 150000, 900, 70000, .04, False),
]
rows = []
R = {}
for lab, s, l, lp, p, sc in EX:
    c, bt, sv, s1 = ev(s, l, lp, p, sc)
    R[lab] = (c, bt, sv, s1)
    rows.append([lab, g(l) + ' / ' + g(lp), g(sv, 2), g(bt, 2), g(c, 2), f'{(l - c) / l * 100:.0f}%'])
yr = []
for lab, p in [('2026/27', .04), ('2027/28', .05), ('2028/29', .07), ('2029/30', .09)]:
    c, bt, sv, s1 = ev(60000, 550, 42000, p)
    yr.append([lab, f'{p*100:.0f}%', g(42000 * p), g(bt, 2), g(c, 2), g(550 - c, 2)])
c28 = ev(28000, 450, 30000)
nmw = 12.71 * 37.5 * 52
c110 = R['£110,000']; c60 = R['£60,000']; c60s = R['£60,000 (Scotland)']; c35 = R['£35,000']; c90 = R['£90,000']; c150 = R['£150,000']
pa_back = 12570 - pa(100400 + 2200)

art = f'''<h2 id="how">What the scheme actually costs you</h2>
<p>A lease quote of {g(550)} a month is not what leaves your bank account. The {g(550)} comes off your salary before income tax and National Insurance, so your take-home pay drops by less. Then HMRC adds a small taxable benefit for having the car, because it counts as a company car. The calculator puts both sides together.</p>
<p>Take someone on {g(60000)} with a {g(42000)} electric car. The sacrifice saves {g(c60[2], 2)} a month in tax and NI. The car adds {g(c60[1], 2)} a month of benefit-in-kind (BIK) tax. BIK is the tax on a perk from your employer that isn't paid in cash. Net result: take-home pay falls by <b>{g(c60[0], 2)}</b> a month, not {g(550)}.</p>
<p>The only thing you need from your employer's scheme quote is the gross monthly amount and the car's P11D value. P11D value means the list price of the car including VAT and factory options, but not the first registration fee or road tax. Most scheme quotes show it on the same page.</p>

<h3>The sum behind it</h3>
<p>Monthly cost = sacrifice − (income tax + NI saved on the sacrifice) + income tax on the benefit. The BIK is list price × the appropriate percentage for the tax year, taxed at your top rate. Employees don't pay National Insurance on a company car. Your employer pays Class 1A NI on it at 15%, which is one reason schemes set prices the way they do.</p>

<h2 id="bik">Electric car BIK rates by tax year</h2>
<p>The appropriate percentage for zero-emission cars is set in law years ahead. It rises a little each April, so a four-year lease signed now will cost slightly more in the later years.</p>
''' + table(['Tax year', 'Zero-emission cars (0 g/km)', 'Plug-in hybrids (1–50 g/km)'],
            [['2025/26', '3%', 'depends on electric range'], ['2026/27', '4%', 'depends on electric range'], ['2027/28', '5%', 'depends on electric range'],
             ['2028/29', '7%', '18%'], ['2029/30', '9%', '19%'], ['2030/31', '10%', '–']]) + f'''
<p>From April 2028 hybrids no longer get a lower rate for a longer electric range: every car from 1 to 50 g/km pays 18%, then 19%. That is why most salary sacrifice schemes now push fully electric cars.</p>
<p>Here is how the rising rate changes the same deal ({g(60000)} salary, {g(550)} a month, {g(42000)} list price). Tax bands are held at 2026/27 levels so you see only the BIK effect.</p>
''' + table(['Tax year', 'BIK rate', 'Taxable benefit a year', 'BIK tax a month', 'Real monthly cost', 'Saving vs paying from take-home'], yr) + f'''
<p>Over the life of a typical lease the cost creeps up by about {g(ev(60000,550,42000,.07)[0]-ev(60000,550,42000,.04)[0])} a month between the first and third year. Worth knowing before you pick a longer term.</p>

<h2 id="bands">Tax and NI rates used (2026/27)</h2>
<p>Your saving depends on your top rate. In England, Wales and Northern Ireland:</p>
''' + table(['Taxable income band', 'Income tax', 'Employee NI on that pay', 'Saved per £100 sacrificed'],
            [['£12,571 – £50,270 total pay', '20%', '8%', '£28'], ['£50,271 – £100,000', '40%', '2%', '£42'],
             ['£100,000 – £125,140 (allowance taper)', '60% effective', '2%', '£62'], ['Over £125,140', '45%', '2%', '£47']]) + f'''
<p>Scotland has six bands for income tax on earnings: 19% on the first £3,967 of taxable income, then 20% to £16,956, 21% to £31,092, 42% to £62,430, 45% to £125,140 and 48% above. National Insurance is the same across the UK. So a Scottish worker on {g(60000)} saves 42% + 2% on each pound sacrificed, a bit more than the 40% + 2% in England. The calculator has a switch for this.</p>
<p>The personal allowance is {g(12570)}. It shrinks by £1 for every £2 of adjusted net income above {g(100000)} and is gone at {g(125140)}. Income tax bands for 2027/28 are the same as 2026/27.</p>

<h2 id="examples">Worked examples at common salaries</h2>
<p>All for the 2026/27 tax year, a full year in the scheme, and no pension or student loan deductions. Each row comes straight out of the calculator above.</p>
''' + table(['Salary', 'Sacrifice a month / list price', 'Tax and NI saved a month', 'BIK tax a month', 'Real monthly cost', 'Discount'], rows) + f'''
<p>A basic-rate taxpayer on {g(35000)} gets roughly a {(400 - c35[0]) / 400 * 100:.0f}% discount. That's real money, but it's not the half-price car some adverts imply. At {g(90000)} the discount is about {(650 - c90[0]) / 650 * 100:.0f}%. The jump at {g(110000)} is not a typo, as the next section explains.</p>

<h2 id="100k">The £100,000 trap and why EVs are popular above it</h2>
<p>Between {g(100000)} and {g(125140)} you lose part of your personal allowance. Each extra £100 of pay costs you £40 of tax plus another £20 from the lost allowance, plus 2% NI. Salary sacrifice pulls pay out of that band.</p>
<p>On {g(110000)} with an {g(800)} sacrifice on a {g(55000)} car, salary drops to {g(c110[3])}. Add the {g(2200)} benefit and adjusted net income is {g(c110[3] + 2200)}, so you lose only {g(pa_back)} of allowance instead of {g(5000)}. Tax and NI saved: {g(c110[2], 2)} a month. After the BIK tax of {g(c110[1], 2)}, the car costs <b>{g(c110[0], 2)}</b> a month — about half the quoted price.</p>
<p>The same move can matter for families. You can't use Tax-Free Childcare if either parent's expected adjusted net income for the tax year is over {g(100000)}. Check your exact figure with the calculator: the benefit still counts as income, so salary after sacrifice plus BIK must end up under the line.</p>
<p>Above {g(125140)} the effect fades. At {g(150000)} with a {g(900)} sacrifice the real cost is {g(c150[0], 2)} a month, a {(900 - c150[0]) / 900 * 100:.0f}% discount, because only the 45% rate and 2% NI are being saved.</p>

<h2 id="nmw">Minimum wage: the limit on how much you can sacrifice</h2>
<p>Salary sacrifice cannot take your pay below the National Minimum Wage. From 1 April 2026 that is £12.71 an hour if you are 21 or over (the National Living Wage), £10.85 at 18 to 20, and £8.00 under 18 or as an apprentice in the first year.</p>
<p>Full time at 37.5 hours a week, £12.71 an hour comes to {g(nmw)} a year. Someone on {g(28000)} who wants a {g(450)} a month car would be left with {g(c28[3])}. That's below the floor, so the scheme provider or payroll will refuse it, even though the maths says the car would cost {g(c28[0], 2)} a month. The calculator flags this when you enter your hours.</p>
<p>Part-time workers hit the limit sooner. If you work 25 hours a week, the floor is about {g(12.71 * 25 * 52)} a year.</p>

<h2 id="compare">What changes if…</h2>
<h3>…the car is a petrol, diesel or most hybrids</h3>
<p>Different rules apply. For cars above 75 g/km of CO2, HMRC taxes you on whichever is higher: the BIK or the salary you gave up. In practice the tax and NI saving mostly disappears. Cars at 75 g/km or less, including every electric car, are outside these "optional remuneration arrangement" rules and are taxed on the normal BIK only.</p>
<h3>…you live in Scotland</h3>
<p>Mostly a slightly bigger saving at higher incomes, because the Scottish higher rate is 42% and starts lower, at about {g(43663)} of total pay with the full allowance. On {g(60000)} the real cost of the example car is {g(c60s[0], 2)} a month in Scotland against {g(c60[0], 2)} in England.</p>
<h3>…you leave the job or go on long leave</h3>
<p>This is where people get caught. If you resign, are made redundant or stop being paid, the lease usually has to be ended or bought out, and early termination charges can be several months of payments. Read the scheme's leaver terms and ask whether it includes early termination insurance. Maternity leave is often protected, but check the scheme's policy, not a forum post.</p>
<h3>…your pension is also by salary sacrifice</h3>
<p>From April 2029 the National Insurance saving on pension salary sacrifice will be capped at {g(2000)} a year per employee. The announcement covers pension contributions only. Car schemes are not part of that change, and the income tax side of pension sacrifice stays the same.</p>
<h3>…you charge at home</h3>
<p>Your electricity at home is your cost, not the scheme's. If your employer reimburses business miles in an electric car, the HMRC advisory rate from 1 December 2026 is 7p a mile charged at home and 15p at a public charger.</p>

<h2 id="mistakes">Mistakes we see people make</h2>
<p>Comparing the gross figure with a personal lease. The fair comparison is the real monthly cost here against a personal lease plus insurance, servicing and tyres, because most schemes bundle those.</p>
<p>Forgetting that lower salary can shrink other things. Life cover, some pension contributions, mortgage affordability checks and statutory pay such as maternity pay can be based on your post-sacrifice salary. Ask HR which of yours are.</p>
<p>Assuming the price stays fixed. The scheme payment is fixed, but your BIK tax goes up each April and your tax band can change with a pay rise. Run the calculator again for each tax year of the lease.</p>
<p>And one honest bit of advice: if you are a basic-rate taxpayer and the car is more than you'd otherwise spend, a {(400 - c35[0]) / 400 * 100:.0f}% discount doesn't make an expensive car cheap. The biggest wins are for higher-rate taxpayers and anyone in the £100,000 to £125,140 band.</p>
'''

FAQ = [
    ('How much does an electric car salary sacrifice really cost?',
     f'Usually about 65–80% of the gross figure for a basic or higher-rate taxpayer. On £60,000 a £550 a month car with a £42,000 list price costs {g(c60[0], 2)} a month in lost take-home pay in 2026/27.'),
    ('What is the BIK rate on electric cars in 2026/27?',
     '4% of the list price. It goes to 5% in 2027/28, 7% in 2028/29, 9% in 2029/30 and 10% in 2030/31.'),
    ('How much BIK tax will I pay on a £40,000 electric car?',
     'The taxable benefit in 2026/27 is £1,600 (4%). That is £320 a year (£26.67 a month) for a basic-rate taxpayer and £640 a year (£53.33 a month) at 40%.'),
    ('Is EV salary sacrifice worth it for a basic-rate taxpayer?',
     f'It saves 28p in every £1 sacrificed (20% tax + 8% NI) before BIK tax. On £35,000 a £400 a month car costs about {g(c35[0], 2)}. Worth it if you wanted that car anyway; less so if it tempts you into a pricier one.'),
    ('Can salary sacrifice get me under £100,000?',
     f'Yes. The sacrifice lowers your adjusted net income, but the car benefit is added back. On £110,000 an £800 a month sacrifice with a £55,000 car leaves adjusted net income of {g(c110[3] + 2200)}.'),
    ('Can salary sacrifice take me below the minimum wage?',
     'No. Pay after the sacrifice must stay at or above the minimum wage for your hours: £12.71 an hour at 21 and over from April 2026.'),
    ('Do I pay National Insurance on a company electric car?',
     'Not as an employee. Your employer pays Class 1A NI at 15% on the benefit value.'),
    ('Does EV salary sacrifice affect my pension?',
     'It can if your employer calculates pension contributions on post-sacrifice pay. Many schemes use a "reference salary" so contributions are unchanged. Ask HR.'),
    ('Is car salary sacrifice affected by the 2029 pension change?',
     'No. The £2,000 cap on National Insurance relief from April 2029 applies to pension contributions made through salary sacrifice.'),
    ('Why does my plug-in hybrid cost more through salary sacrifice from 2028?',
     'From April 2028 every car between 1 and 50 g/km has an appropriate percentage of 18% (19% from April 2029), regardless of electric range.'),
]

src = f'''<h2 id="faq" style="margin-top:22px">Questions people ask</h2>''' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + f'''
<p class="note">Sources (checked {CHK}): <a href="https://www.gov.uk/government/publications/budget-2026-overview-of-tax-legislation-and-rates-ootlar/annex-a-rates-and-allowances" rel="nofollow">GOV.UK – Budget 2026 rates and allowances</a>; <a href="https://www.gov.uk/guidance/rates-and-thresholds-for-employers-2026-to-2027" rel="nofollow">HMRC – Rates and thresholds for employers 2026 to 2027</a>; <a href="https://www.gov.uk/government/publications/income-tax-company-car-tax-rates-2028-to-2030/taxation-of-company-cars-the-appropriate-percentage-for-tax-years-2028-to-2029-and-2029-to-2030" rel="nofollow">HMRC – company car appropriate percentages 2028 to 2030</a>; <a href="https://www.gov.uk/government/publications/income-tax-company-car-tax-rates-for-2030-to-2032/taxation-of-company-cars-the-appropriate-percentage-for-tax-years-2030-to-2031-and-2031-to-2032" rel="nofollow">2030 to 2032</a>; <a href="https://www.gov.uk/hmrc-internal-manuals/employment-income-manual/eim44060" rel="nofollow">HMRC EIM44060 – cars of 75g/km or less</a>; <a href="https://www.gov.uk/tax-free-childcare/check-if-youre-eligible" rel="nofollow">GOV.UK – Tax-Free Childcare eligibility</a>; <a href="https://www.gov.uk/government/news/lpc-recommendations-take-the-national-living-wage-to-1271" rel="nofollow">GOV.UK – National Living Wage £12.71</a>; <a href="https://www.gov.uk/government/publications/changes-to-salary-sacrifice-for-pensions-from-april-2029/changes-to-salary-sacrifice-for-pensions-from-april-2029" rel="nofollow">HM Treasury – pension salary sacrifice from April 2029</a>. Examples use this calculator's formula. Not financial advice: your payslip and scheme quote are the final word.</p>'''

art += src
TITLE = 'EV Salary Sacrifice Calculator 2026/27 – Real Cost After 4% BIK'
DESC = 'Work out what an electric car on salary sacrifice really costs each month in 2026/27: tax and NI saved, 4% BIK, £100k trap, Scotland and minimum wage check.'

if __name__ == '__main__':
    for k, v in R.items(): print(k, [round(x, 2) for x in v])
    print(yr, c28, nmw, pa_back)
    out = build(P, TITLE, DESC, art, FAQ, form=form, calc=calc)
    _s = open(out, encoding='utf-8').read().replace('Enter the lease cost, list price and your tax rate.', "Enter your salary, the monthly sacrifice and the car's list price.")
    open(out, 'w', encoding='utf-8').write(_s)
    add_top(out, [('By', 'Hong Life Calculators'), ('Checked', CHK), ('Sources', 'HMRC, GOV.UK')],
            [('form', 'Calculator'), ('how', 'What it costs you'), ('bik', 'BIK rates by year'), ('bands', 'Tax and NI rates'),
             ('examples', 'Worked examples'), ('100k', 'The £100,000 trap'), ('nmw', 'Minimum wage limit'), ('compare', 'What changes if…'),
             ('mistakes', 'Common mistakes'), ('faq', 'Questions')])
    print(out)
