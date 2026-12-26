"""/uk/income-tax-calculator.html (2026-12-16) — UK income tax 2026/27, band by band.

Calculator (input ids i, p kept; new select r for Scotland):
- Scottish taxpayer option (19/20/21/42/45/48%).
- Relief-at-source pension contributions / Gift Aid (gross) now extend the higher-rate limit too (the 45% / 48%
  threshold), not only the basic-rate band; before, someone on £140,000 paying £10,000 gross was charged 45% on income
  that should have been at 40%. calc() no longer uses the shared itax() helper (build/patch_uk_itax.py still patches that
  helper at deploy; harmless here).
- Shows marginal rate (incl. the 60% / 67.5% personal-allowance taper zone) and employee NI if the income is all salary.

Official sources, checked 16 Dec 2026:
- GOV.UK Income Tax rates and allowances 2026 to 2027: PA £12,570; income limit £100,000 (£1 per £2); basic 20% up to
  £37,700; higher 40% £37,701–£125,140; additional 45% above; dividend allowance £500; dividend rates 10.75% / 35.75% / 39.35%;
  starting rate for savings 0% up to £5,000; Blind Person's Allowance £3,250; MCA max £11,700 / min £4,530.
  https://www.gov.uk/government/publications/rates-and-allowances-income-tax/income-tax-rates-and-allowances-current-and-past
- GOV.UK Income Tax in Scotland 2026/27: starter 19% £12,571–£16,537; basic 20% to £29,526; intermediate 21% to £43,662;
  higher 42% to £75,000; advanced 45% to £125,140; top 48% above; dividends/savings use UK rates. https://www.gov.uk/scottish-income-tax
- mygov.scot allowances and reliefs: extra relief 1% / 22% / 25% / 28% above the 20% given at source.
  https://mygov.scot/scottish-income-tax/allowances-and-reliefs
- GOV.UK NICs rates 2026/27: Class 1 PT £242/wk (£1,048/m), UEL £967/wk (£4,189/m), 8% / 2%; Class 4 £12,570–£50,270 6% / 2%;
  Class 2 SPT £7,105, £3.65/wk. https://www.gov.uk/government/publications/rates-and-allowances-national-insurance-contributions/rates-and-allowances-national-insurance-contributions
- GOV.UK Adjusted net income (pension contributions and Gift Aid grossed up × 1.25 reduce it). https://www.gov.uk/adjusted-net-income
- HMRC HS342 Charitable giving (2026): Gift Aid extends basic and higher rate bands by the grossed-up gift.
  https://www.gov.uk/government/publications/charitable-giving-hs342-self-assessment-helpsheet/hs342-charitable-giving-2026
- GOV.UK policy paper: PA and basic rate limit maintained until 5 April 2031.
  https://www.gov.uk/government/publications/maintaining-income-tax-and-equivalent-national-insurance-contributions-thresholds-until-5-april-2031
Not used: Personal Savings Allowance and Marriage Allowance amounts (not on the rates page fetched today).
"""
import sys; sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/uk/income-tax-calculator.html'
CHK = '16 December 2026'

form = ('<form class="card" id="form" onsubmit="return false"><h2>Your numbers</h2>'
        '<label class="f"><span>Where you live</span><select id="r"><option value="e" selected>England, Wales or Northern Ireland</option>'
        '<option value="s">Scotland (Scottish taxpayer)</option></select></label>'
        '<label class="f"><span>Total taxable income for the year (salary, pension, rental profit)</span><div class="money"><input id="i" inputmode="decimal" value="55,000"></div></label>'
        '<label class="f"><span>Pension contributions under relief at source and Gift Aid (gross amount)</span><div class="money"><input id="p" inputmode="decimal" value="0"></div>'
        '<small>Gross = what you paid × 1.25. Leave at 0 if your pension comes off your pay before tax (net pay or salary sacrifice).</small></label></form>')

calc = r'''function calc(){const i=Math.max(0,num('i')),g=Math.max(0,num('p')),sc=$('r')&&$('r').value==='s';
 const T=x=>{const ani=Math.max(0,x-g),P=Math.max(0,12570-Math.max(0,ani-100000)/2),t=Math.max(0,x-P);
  const B=sc?[[3967,.19,'Starter 19%'],[16956+g,.2,'Basic 20%'],[31092+g,.21,'Intermediate 21%'],[62430+g,.42,'Higher 42%'],[125140+g,.45,'Advanced 45%'],[Infinity,.48,'Top 48%']]
   :[[37700+g,.2,'Basic 20%'],[125140+g,.4,'Higher 40%'],[Infinity,.45,'Additional 45%']];
  let lo=0,tax=0;const rows=[];for(const [hi,r,l] of B){const a=Math.max(0,Math.min(t,hi)-lo);if(a>0||!rows.length)rows.push([l,gbp(a,0)+' → '+gbp(a*r,0)]);tax+=a*r;lo=hi}
  return {P,t,tax,rows}};
 const R=T(i),m=(T(i+100).tax-R.tax)/100,ni=Math.max(0,Math.min(i,50270)-12570)*.08+Math.max(0,i-50270)*.02;
 return big('Income tax '+(sc?'(Scotland)':'(rUK)'),gbp(R.tax,0),'Effective rate '+pc(R.tax/Math.max(i,1),1))+kv([['Personal allowance',gbp(R.P,0)],['Taxable income',gbp(R.t,0)]].concat(R.rows).concat([['Total income tax',gbp(R.tax,0),'t'],['Per month',gbp(R.tax/12,0)],['Tax on the next £100',pc(m,1)+(R.P<12570&&R.P>0?' (allowance taper)':'')],['Employee NI if all of it is salary',gbp(ni,0)],['Left after tax and NI',gbp(i-R.tax-ni,0)]]))}'''


def tax(x, g=0, sc=False):
    ani = max(0, x - g)
    P = max(0, 12570 - max(0, ani - 100000) / 2)
    t = max(0, x - P)
    B = ([(3967, .19), (16956 + g, .2), (31092 + g, .21), (62430 + g, .42), (125140 + g, .45), (float('inf'), .48)] if sc
         else [(37700 + g, .2), (125140 + g, .4), (float('inf'), .45)])
    lo = 0; tot = 0; parts = []
    for hi, r in B:
        a = max(0, min(t, hi) - lo); tot += a * r; parts.append(a); lo = hi
    return P, t, tot, parts


def ni(x):
    return max(0, min(x, 50270) - 12570) * .08 + max(0, x - 50270) * .02


def g0(x):
    return ('−' if x < 0 else '') + '£' + f'{abs(x):,.0f}'


def g2(x):
    return '£' + f'{x:,.2f}'


INC = [15000, 25000, 35000, 45000, 55000, 75000, 110000, 150000]
for x in INC:
    print(x, [round(v, 2) for v in tax(x)[:3]], round(tax(x, sc=True)[2], 2), round(ni(x), 2))

ex_rows = []
for x in INC:
    e = tax(x); s = tax(x, sc=True)
    ex_rows.append([g0(x), g0(e[0]), g0(e[2]), f'{e[2] / x * 100:.1f}%', g0(s[2]), g0(s[2] - e[2]), g0(ni(x))])

# 60% trap
T100 = tax(100000)[2]; T110 = tax(110000)[2]; T125 = tax(125140)[2]
trap = (T110 - T100) / 10000
S100 = tax(100000, sc=True)[2]; S110 = tax(110000, sc=True)[2]
strap = (S110 - S100) / 10000
# pension at 110k: £8,000 net -> £10,000 gross
p110 = tax(110000, 10000)
save110 = T110 - p110[2]
# Gift Aid £100 -> £125 gross, higher-rate payer on 60k
ga = tax(60000)[2] - tax(60000, 125)[2]
# 140k with 10k gross (bug fixed)
b140 = tax(140000, 10000)[2]
old140 = None
# old page logic: basic band extended only; additional from taxable 125140
P_, t_, _, _ = tax(140000)  # ani 130000 -> PA 0
b_old = min(t_, 37700 + 10000); a_old = max(0, t_ - 125140); h_old = t_ - b_old - a_old
old140 = b_old * .2 + h_old * .4 + a_old * .45
print('trap', trap, strap, 'p110', p110[2], save110, 'ga', ga, '140k new', b140, 'old', old140)
# monthly 1257L style
m30 = tax(30000)[2] / 12
# Scotland 45k vs England
s45 = tax(45000, sc=True); e45 = tax(45000)
print(s45, e45)

BOX = ('<p class="hl-ans" style="background:#F3F8FF;border:1px solid #D6E6FD;border-radius:12px;padding:12px 14px;margin:0 0 14px;line-height:1.6">'
       'For 2026/27 (6 April 2026 to 5 April 2027) the first £12,570 is tax-free, the next £37,700 is taxed at 20%, income up to £125,140 at 40% and anything above at 45%. '
       f'On a £55,000 income that comes to <b>{g0(tax(55000)[2])}</b> a year in England, Wales and Northern Ireland, or {g0(tax(55000, sc=True)[2])} in Scotland. '
       'The personal allowance shrinks by £1 for every £2 earned over £100,000.</p>')

FAQ = [
    ('How much income tax do I pay on £30,000?',
     f'In England, Wales or Northern Ireland: £30,000 − £12,570 = £17,430 taxed at 20%, which is <b>{g0(tax(30000)[2])}</b> a year or {g2(m30)} a month. '
     f'A Scottish taxpayer pays {g0(tax(30000, sc=True)[2])}. Employee National Insurance on the same salary is another {g0(ni(30000))}.'),
    ('How much tax on £50,000 a year?',
     f'{g0(tax(50000)[2])}. All of the £37,430 above the allowance falls in the 20% band, because the 40% rate only starts above £50,270. In Scotland it is {g0(tax(50000, sc=True)[2])}.'),
    ('How much tax on £55,000?',
     f'{g0(tax(55000)[2])}: £7,540 at 20% on the first £37,700 of taxable income and £1,892 at 40% on the next £4,730. In Scotland the same income costs {g0(tax(55000, sc=True)[2])}.'),
    ('At what salary do I start paying 40% tax?',
     'Above £50,270 in England, Wales and Northern Ireland, as long as you have the standard £12,570 allowance. Scottish taxpayers hit 42% sooner, above £43,662.'),
    ('What is the 60% tax trap?',
     f'Between £100,000 and £125,140 you lose £1 of personal allowance for every £2 of income. Each extra £100 costs £40 of tax plus £20 from the lost allowance, so the rate is effectively {trap * 100:.0f}%. '
     f'In Scotland the same zone costs {strap * 100:.1f}%. Pension contributions and Gift Aid reduce adjusted net income and can win the allowance back.'),
    ('When is the personal allowance lost completely?',
     'At £125,140 of adjusted net income. From there on the whole income is taxable and the 45% rate (48% in Scotland) applies above £125,140.'),
    ('Are the tax bands going up in April 2027?',
     'No. The government has said the personal allowance and the basic rate limit stay where they are until 5 April 2031, so £12,570 and £50,270 stay put for several more years.'),
    ('Do Scottish taxpayers pay more?',
     f'Only above about £33,500 of income. On £25,000 a Scottish taxpayer pays {g0(tax(25000, sc=True)[2])} against {g0(tax(25000)[2])} elsewhere, thanks to the 19% starter band. '
     f'On £45,000 the gap is {g0(s45[2] - e45[2])} the other way, and on £75,000 it is {g0(tax(75000, sc=True)[2] - tax(75000)[2])}.'),
    ('Does a pension contribution reduce my income tax?',
     f'Yes. With relief at source your provider adds the 20% and the bands move up by the gross amount, so higher-rate taxpayers save more. On £110,000, paying £8,000 net (£10,000 gross) cuts the income tax bill by {g0(save110)}.'),
    ('Is National Insurance included in this calculator?',
     'The main figure is income tax only. The results also show employee Class 1 National Insurance in case the whole amount is salary: 8% between £12,570 and £50,270 and 2% above that. Pensions and rent do not pay NI.'),
]

SRC = (f'<p class="note">Sources (checked {CHK}): '
       '<a href="https://www.gov.uk/government/publications/rates-and-allowances-income-tax/income-tax-rates-and-allowances-current-and-past" rel="nofollow">GOV.UK – Income Tax rates and allowances 2026 to 2027</a>; '
       '<a href="https://www.gov.uk/scottish-income-tax" rel="nofollow">GOV.UK – Income Tax in Scotland</a>; '
       '<a href="https://mygov.scot/scottish-income-tax/allowances-and-reliefs" rel="nofollow">mygov.scot – Scottish Income Tax allowances and reliefs</a>; '
       '<a href="https://www.gov.uk/government/publications/rates-and-allowances-national-insurance-contributions/rates-and-allowances-national-insurance-contributions" rel="nofollow">GOV.UK – National Insurance rates 2026 to 2027</a>; '
       '<a href="https://www.gov.uk/adjusted-net-income" rel="nofollow">GOV.UK – Adjusted net income</a>; '
       '<a href="https://www.gov.uk/government/publications/charitable-giving-hs342-self-assessment-helpsheet/hs342-charitable-giving-2026" rel="nofollow">HMRC – HS342 Charitable giving</a>; '
       '<a href="https://www.gov.uk/government/publications/maintaining-income-tax-and-equivalent-national-insurance-contributions-thresholds-until-5-april-2031" rel="nofollow">GOV.UK – Thresholds maintained until 5 April 2031</a>. '
       'Every example is worked out with the calculator\'s own formula. Estimates only, not tax advice.</p>')

ART = BOX + f'''<h2 id="bands">Tax bands for 2026/27</h2>
<p>Income tax in the UK is charged in slices. You do not pay 40% on everything once you earn over £50,270; you pay 40% only on the part above that line. The table shows the bands for England, Wales and Northern Ireland, which share one set of rates.</p>
{table(['Band', 'Income', 'Rate'], [
    ['Personal allowance', 'up to £12,570', '0%'],
    ['Basic rate', '£12,571 to £50,270', '20%'],
    ['Higher rate', '£50,271 to £125,140', '40%'],
    ['Additional rate', 'over £125,140', '45%'],
])}
<p>Those income figures assume the standard allowance. HMRC actually sets the bands on taxable income, meaning income after the allowance: 20% on the first £37,700, 40% up to £125,140, and 45% after that. That is why the 40% line moves for people who get a bigger allowance (for example with Blind Person's Allowance, £3,250 in 2026/27) or a smaller one.</p>

<h3>Scotland</h3>
<p>If you live in Scotland, your wages, pension and rental profit are taxed at Scottish rates. Savings interest and dividends still use the UK rates.</p>
{table(['Band', 'Income', 'Rate'], [
    ['Personal allowance', 'up to £12,570', '0%'],
    ['Starter rate', '£12,571 to £16,537', '19%'],
    ['Basic rate', '£16,538 to £29,526', '20%'],
    ['Intermediate rate', '£29,527 to £43,662', '21%'],
    ['Higher rate', '£43,663 to £75,000', '42%'],
    ['Advanced rate', '£75,001 to £125,140', '45%'],
    ['Top rate', 'over £125,140', '48%'],
])}
<p>Pick Scotland in the first box of the calculator and it switches to these bands.</p>

<h2 id="examples">What people pay at common incomes</h2>
<p>Income tax for the whole 2026/27 year, calculated with the formula above. The NI column is employee Class 1 National Insurance, which only applies if the income is salary.</p>
<div id="ex-table">{table(['Income', 'Personal allowance', 'Tax (rUK)', 'Effective rate', 'Tax (Scotland)', 'Scotland vs rUK', 'Employee NI'], ex_rows)}</div>
<p>The effective rate column is worth a look. Someone on £55,000 is a higher-rate taxpayer, yet only {tax(55000)[2] / 55000 * 100:.1f}% of their income goes in income tax, because most of it is taxed at 0% or 20%. Being "in the 40% bracket" says what happens to your next pound, not to all of them.</p>

<h2 id="worked">Three worked examples, step by step</h2>
<h3>£35,000 salary in Leeds</h3>
<p>Take off the allowance: £35,000 − £12,570 = £22,430. All of it is in the basic band, so the tax is £22,430 × 20% = <b>{g0(tax(35000)[2])}</b>. That is about {g0(tax(35000)[2] / 12)} a month through PAYE. National Insurance adds {g0(ni(35000))} for the year.</p>
<h3>£75,000 in Glasgow versus Manchester</h3>
<p>In Manchester: £37,700 at 20% is £7,540, and the remaining £24,730 of taxable income at 40% is £9,892. Total {g0(tax(75000)[2])}.</p>
<p>In Glasgow the same income goes through six slices: £3,967 at 19%, £12,989 at 20%, £14,136 at 21% and £31,338 at 42%. Total {g0(tax(75000, sc=True)[2])}, which is {g0(tax(75000, sc=True)[2] - tax(75000)[2])} more a year.</p>
<h3>£110,000 and the lost allowance</h3>
<p>Income is £10,000 over £100,000, so the allowance falls by half of that: £12,570 − £5,000 = £7,570. Taxable income is £102,430. The first £37,700 costs £7,540 and the other £64,730 at 40% is £25,892, giving <b>{g0(T110)}</b>. At £100,000 the bill was {g0(T100)}, so the extra £10,000 of income cost {g0(T110 - T100)} in tax.</p>

<h2 id="sixty">The 60% band between £100,000 and £125,140</h2>
<p>This catches a lot of people who get a pay rise or a bonus. For every £2 of adjusted net income above £100,000 you lose £1 of personal allowance. So an extra £100 is taxed at 40%, which is £40, and it also pulls £50 of allowance into the 40% band, which is another £20. You keep £40 of the £100.</p>
<p>The calculator shows this in the line "Tax on the next £100". Put in £110,000 and it reads {trap * 100:.1f}%. For a Scottish taxpayer, where the band is 45% at that level, it reads {strap * 100:.1f}%. Add employee NI at 2% and the real loss on salary is even higher.</p>
<p>The usual way out is a pension contribution. Paying in £8,000 from your bank account to a relief-at-source pension becomes £10,000 in the pot. That £10,000 comes off your adjusted net income, so on £110,000 your allowance is fully restored and the bands are extended. Income tax drops from {g0(T110)} to {g0(p110[2])}, a saving of {g0(save110)}. Your pension got £10,000 for £8,000 of cash, and you then get {g0(save110)} back through Self Assessment or your tax code. Salary sacrifice, where your employer offers it, gets you to the same place without the reclaim.</p>
<p>If you claim Child Benefit, adjusted net income also drives the High Income Child Benefit Charge, so the same contribution can help twice.</p>

<h2 id="gross">Pension contributions and Gift Aid in the calculator</h2>
<p>The second box is for money that gets tax relief by extending your bands: personal pensions and SIPPs under relief at source, and Gift Aid donations. Enter the gross figure. If you paid £80, the gross amount is £100; if you gave £100 to charity with Gift Aid, enter £125.</p>
<p>Two things happen with that number. First, it is taken off your income when working out adjusted net income, which matters for the allowance taper. Second, the basic-rate band and the higher-rate limit both get longer by the same amount, so some income that would have been taxed at 40% or 45% falls into a lower band.</p>
<p>A small example. A £100 Gift Aid gift is worth £125 to the charity. A taxpayer on £60,000 then pays {g2(ga)} less tax, which is 20% of £125. That is what HMRC lets you claim back on your tax return.</p>
<p>Leave the box at zero for workplace pensions taken from your pay before tax (net pay arrangement) or salary sacrifice. Those already reduce the taxable income on your payslip, so put your income after the contribution in the first box instead.</p>
<p>We changed how this box works in December 2026. Before, it only stretched the 20% band. For incomes over £125,140 the 45% line also moves up, so a person on £140,000 who pays £10,000 gross into a pension was being shown {g0(old140)} instead of the correct {g0(b140)}.</p>

<h2 id="paye">How the tax actually leaves your pay</h2>
<p>For most employees none of this needs a tax return. PAYE spreads the annual bill over the year using your tax code. The usual code is 1257L, which simply means £12,570 of allowance. If your code ends in a different number, HMRC has given you a different allowance, often because of a company car, medical insurance or tax owed from a previous year.</p>
<p>A quick check on a payslip: take your monthly gross pay, subtract £1,047.50 (one twelfth of £12,570), and multiply what is left by 20% as long as it is under £3,141.67. On £2,500 a month that is £1,452.50 × 20% = £290.50. If your payslip shows far more, the code may be an emergency code or include a deduction worth asking HMRC about.</p>
<p>Self-employed people pay the year's tax through Self Assessment. The return for 2026/27 is due by 31 January 2028 if you file online, and payments on account may also apply. Self-employed profits pay Class 4 NI at 6% between £12,570 and £50,270 and 2% above, not the 8% employees pay.</p>

<h2 id="other">What this calculator leaves out</h2>
<p>Savings interest and dividends follow their own rules. Dividends have a £500 allowance in 2026/27 and are taxed at 10.75%, 35.75% or 39.35% depending on your band, so if a large part of your income is dividends, use a dividend calculator. The 0% starting rate for savings (up to £5,000) only helps people whose other income is low.</p>
<p>Married Couple's Allowance (for couples where one was born before 6 April 1935), Blind Person's Allowance, and tax relief for work expenses are also not included. If one of those applies, the result here will be a little too high.</p>
<p>An honest tip: if your income is close to £100,000 or £50,270, run the numbers both with and without a pension contribution. Those two lines are where a small change in income makes the biggest difference to your tax.</p>
<h2 id="faq" style="margin-top:22px">Frequently asked questions</h2>''' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + SRC

TITLE = 'Income Tax Calculator UK 2026/27 – Bands, Scotland & the 60% Trap'
DESC = 'Work out 2026/27 UK income tax band by band: £12,570 allowance, 20%, 40%, 45%, Scottish rates, the £100,000 taper and pension or Gift Aid relief.'

if __name__ == '__main__':
    print(len(TITLE), len(DESC))
    out = build(P, TITLE, DESC, ART, FAQ, form=form, calc=calc)
    add_top(out, [('Made by', 'Hong Life Calculators'), ('Checked', CHK), ('Sources', 'GOV.UK, HMRC, mygov.scot')],
            [('form', 'Calculator'), ('bands', 'Tax bands 2026/27'), ('examples', 'Tax at common incomes'), ('worked', 'Worked examples'),
             ('sixty', 'The 60% band'), ('gross', 'Pensions and Gift Aid'), ('paye', 'PAYE and tax codes'), ('other', 'What is left out'),
             ('faq', 'Questions')], 'On this page', views=('#ex-table', 'en'))
    print(out)
