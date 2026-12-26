"""/za/take-home-pay-calculator.html (2026-12-18) - South Africa PAYE / take-home pay 2026/27, South African English.

Original calc (inline, not shared: grep 245100 / 17712 / 17820 in /tmp/hl_orig -> only this page; no patch script):
  PAYE = max(0, bracket tax(g) - rebates), UIF = 1% of min(g/12, 17,712) x 12, net = g - PAYE - UIF.
  Tables, rebates and UIF cap were already the 2026/27 (2027 tax year) figures -> no bug in the original.
Calculator extended (ids g, a kept; defaults give the same result as before: R400,000, under 65 -> PAYE R67,417,
take-home R27,538.13 a month):
  - new #pd: amount entered is per year or per month;
  - new #r: retirement fund contributions per month (pension, provident, RA) -> deduction = min(contribution x 12,
    27.5% x gross, R430,000); taxable income = gross - deduction; contribution also comes off take-home pay;
  - new #m: number of people on medical aid -> medical scheme fees tax credit R376 + R376 + R254 each extra, per month,
    non-refundable (cannot push PAYE below 0);
  - output adds monthly lines, taxable income, medical credit, marginal rate and a below-threshold note.

Checked 18 December 2026 on official pages:
- SARS "Rates of Tax for Individuals" (last updated 28/10/2026): 2027 tax year (1 Mar 2026 - 28 Feb 2027) brackets
  18% to 245,100; 44,118 + 26% to 383,100; 79,998 + 31% to 530,200; 125,599 + 36% to 695,800; 185,215 + 39% to 887,000;
  259,783 + 41% to 1,878,600; 666,339 + 45% above. Rebates 17,820 / 9,765 / 3,249 (2026: 17,235 / 9,444 / 3,145).
  Thresholds 99,000 / 153,250 / 171,300 (2026: 95,750 / 148,217 / 165,689). 2024 table (also used 2025, 2026):
  237,100 / 370,500 / 512,800 / 673,000 / 857,900 / 1,817,000.
- SARS "Medical Tax Credit Rates" (updated 25/02/2026): 2027 R376 per month taxpayer, R752 with one dependant,
  R254 each additional dependant (2026: 364 / 728 / 246).
- SARS "Budget 2026 Frequently Asked Questions": brackets adjusted 3.4% for inflation; retirement cap raised from
  R350,000 to R430,000 (first change since 2016); TFSA annual R46,000 (from R36,000), lifetime R500,000 unchanged;
  two-pot savings withdrawals taxed at marginal rate.
- SARS Budget 2026 Tax Guide (pocket guide): retirement deduction 27.5% of the greater of remuneration or taxable income,
  capped at lower of R430,000; interest exemption R23,800 under 65 / R34,500 65+; donations 10% of taxable income.
- SARS "What is the UIF?" (updated 19/08/2026): 1% employee + 1% employer; ceiling R17,712 a month (R212,544 a year)
  from 1 June 2021; max employee deduction R177.12; excluded: under 24 hours a month, national/provincial government
  employees, senior political office bearers, municipal councillors and traditional leaders.
- SARS Guide for Employers iro Employees' Tax 2027 (PAYE-GEN-01-G21): bonus is an annual payment taxed with the annual
  formula; no PAYE at or below the thresholds for standard employees; IRP3(a) directive for two-pot savings withdrawals;
  private company directors are employees for PAYE.
Brief said retirement cap R350,000: that was 2025/26. 2026/27 is R430,000 (SARS Budget 2026 FAQ + employer guide).
Left out (not verified on an official page today): two-pot minimum withdrawal amount and once-a-year rule details,
additional medical expenses tax credit formula, fringe benefit values, SDL rate, payroll-software rounding rules,
fortnightly/weekly SARS deduction tables (only the annual formula is used).
"""
import sys
sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/za/take-home-pay-calculator.html'
CHK = '18 December 2026'
T = [(245100, .18), (383100, .26), (530200, .31), (695800, .36), (887000, .39), (1878600, .41), (float('inf'), .45)]
T24 = [(237100, .18), (370500, .26), (512800, .31), (673000, .36), (857900, .39), (1817000, .41), (float('inf'), .45)]
REB = {'a': 17820, 'b': 17820 + 9765, 'c': 17820 + 9765 + 3249}
REB26 = {'a': 17235, 'b': 17235 + 9444, 'c': 17235 + 9444 + 3145}


def prog(x, B):
    t, lo = 0, 0
    for hi, r in B:
        if x > lo:
            t += (min(x, hi) - lo) * r
        lo = hi
    return max(0, t)


def mcred(m):
    return 0 if m <= 0 else (376 if m == 1 else 752 + 254 * (m - 2))


def paye(g, a='a', r=0, m=0, tbl=T, reb=REB):
    ded = min(r * 12, .275 * g, 430000)
    ti = g - ded
    before = max(0, prog(ti, tbl) - reb[a])
    mc = mcred(m) * 12
    tax = max(0, before - mc)
    uif = min(g / 12, 17712) * .01 * 12
    net = g - tax - uif - r * 12
    return dict(g=g, ded=ded, ti=ti, tax=tax, uif=uif, net=net, mc=min(mc, before))


def R(x, d=0):
    v = round(x + 1e-9, d)
    s = f'{abs(v):,.{d}f}'
    return ('-' if v < 0 else '') + 'R' + s


def Rs(x, d=0):  # with comma thousands in prose-friendly form (same as calculator en-ZA uses spaces)
    return R(x, d)


D = paye(400000)
assert round(D['tax']) == 67417 and abs(D['net'] / 12 - 27538.13) < .01

MONTHS = [8000, 10000, 12000, 15000, 20000, 25000, 30000, 35000, 40000, 50000, 60000, 80000, 100000]
T_M = table(['Gross salary per month', 'PAYE per month', 'UIF per month', 'Take-home per month', 'Effective rate'],
            [[R(x), R(paye(x * 12)['tax'] / 12, 2), R(paye(x * 12)['uif'] / 12, 2), R(paye(x * 12)['net'] / 12, 2),
              f"{paye(x * 12)['tax'] / (x * 12) * 100:.1f}%"] for x in MONTHS])

YEARS = [100000, 200000, 300000, 400000, 500000, 600000, 750000, 1000000, 1500000, 2000000]
T_Y = table(['Annual salary', 'PAYE for the year', 'Take-home per year', 'Take-home per month'],
            [[R(x), R(paye(x)['tax']), R(paye(x)['net']), R(paye(x)['net'] / 12, 2)] for x in YEARS])

AGES = [120000, 160000, 180000, 250000, 400000]
T_A = table(['Annual taxable income', 'Under 65', '65 to 74', '75 and older'],
            [[R(x)] + [R(paye(x, k)['tax']) for k in 'abc'] for x in AGES])

CMP = [180000, 300000, 400000, 600000, 1000000]
T_C = table(['Annual taxable income', 'PAYE 2025/26 (old tables)', 'PAYE 2026/27', 'You keep extra per month'],
            [[R(x), R(paye(x, tbl=T24, reb=REB26)['tax']), R(paye(x)['tax']),
              R((paye(x, tbl=T24, reb=REB26)['tax'] - paye(x)['tax']) / 12, 2)] for x in CMP])

# worked examples
E1 = paye(20000 * 12)                       # R20k a month, no extras
E2 = paye(20000 * 12, m=2)                  # same with medical aid for 2
E3 = paye(35000 * 12, r=2625)               # 7.5% pension
E3b = paye(35000 * 12)
E4 = paye(250000, 'b')                      # pensioner 68
E4u = paye(250000)
E5 = paye(1200000, r=27500)                 # high earner maxing RA
E5b = paye(1200000)
E6 = paye(9000 * 12)                        # just above threshold
# 13th cheque on R25,000 a month
base = 25000 * 12
bon_tax = paye(base + 25000)['tax'] - paye(base)['tax']
E7 = paye(base)
# family medical aid 4 people on R45k
E8 = paye(45000 * 12, m=4)
E8b = paye(45000 * 12)


def marg(g, a='a'):
    return (paye(g + 100, a)['tax'] - paye(g, a)['tax'])  # per R100


form = '''<form class="card" id="form" onsubmit="return false"><h2>Your details</h2><label class="f"><span>Gross salary before tax (R)</span><input id="g" inputmode="decimal" value="400,000"><small>Basic salary plus taxable allowances and fringe benefits.</small></label><label class="f"><span>The amount above is</span><select id="pd"><option value="y" selected>per year</option><option value="m">per month</option></select></label><label class="f"><span>Age</span><select id="a"><option value="a" selected>Under 65</option><option value="b">65 to 74</option><option value="c">75 and older</option></select></label><label class="f"><span>Retirement fund contributions per month (R)</span><input id="r" inputmode="decimal" value="0"><small>Pension, provident or retirement annuity. Deductible up to 27.5% of pay, max R430,000 a year.</small></label><label class="f"><span>People on your medical aid</span><select id="m"><option value="0" selected>None / not a member</option><option value="1">1 (just you)</option><option value="2">2</option><option value="3">3</option><option value="4">4</option><option value="5">5</option><option value="6">6</option></select><small>Medical scheme fees tax credit: R376 each for the first two, R254 for each extra person, per month.</small></label></form>'''

calc = '''function calc(){const pd=$('pd')?$('pd').value:'y',g=num('g')*(pd==='m'?12:1),a=$('a').value,reb=17820+(a!=='a'?9765:0)+(a==='c'?3249:0),rm=$('r')?num('r'):0,m=$('m')?+$('m').value:0;
 const ded=Math.min(rm*12,.275*g,430000),ti=Math.max(0,g-ded),mcm=m<=0?0:(m===1?376:752+254*(m-2)),before=Math.max(0,prog(ti,T)-reb),mc=Math.min(before,mcm*12);
 const tax=Math.max(0,before-mcm*12),uif=Math.min(g/12,17712)*.01*12,net=g-tax-uif-rm*12;
 const tx=x=>Math.max(0,prog(x,T)-reb-mcm*12),mr=g>0?(tx(ti+100)-tx(ti))/100:0,thr={a:99000,b:153250,c:171300}[a];
 const rows=[['Gross per month',mf(g/12,2)],['PAYE per month',mf(tax/12,2),'neg'],['UIF per month (1%, max R177.12)',mf(uif/12,2),'neg']];
 if(rm>0)rows.push(['Retirement contribution per month',mf(rm,2),'neg'],['Deductible for tax (per year)',mf(ded)+(rm*12>ded?' (capped)':'')],['Taxable income',mf(ti)]);
 rows.push(['Annual PAYE',mf(tax),'neg'],['Rebates',mf(reb),'pos']);
 if(m>0)rows.push(['Medical scheme fees tax credit',mf(mc)+' a year','pos']);
 rows.push(['Effective tax rate',pc(tax/Math.max(1,g))],['Marginal rate on the next rand',pc(mr,0)]);
 const sub=ti<=thr?'Below the '+mf(thr)+' tax threshold: no PAYE':'PAYE '+mf(tax/12,2)+' a month · 2026/27';
 return big('Take-home pay per month',mf(net/12,2),sub)+kv(rows)}
'''

ART = f'''<h2 id="answer">How much tax do you pay in South Africa in 2026/27?</h2>
<p>On a salary of R400,000 a year (about R33,333 a month), PAYE for the 2026/27 tax year is <b>R67,417</b>, or R5,618 a month, if you are under 65. After UIF you take home about R27,538 a month. Under 65 you pay no income tax at all until your taxable income passes R99,000 a year, which is R8,250 a month.</p>
<p>PAYE means Pay-As-You-Earn: the income tax your employer takes off each payslip and sends to SARS with the monthly EMP201 return. UIF is the Unemployment Insurance Fund contribution, 1% from you and 1% from your employer. Together they are the two deductions almost every South African payslip has. Pension fund and medical aid come on top for many people, and the calculator above handles both.</p>
<p>The 2026/27 tax year is also called the 2027 year of assessment. It runs from 1 March 2026 to 28 February 2027. SARS names the year after the February it ends in, which is why the official tables say "2027".</p>

<h2 id="tables">PAYE tax tables 2026/27</h2>
<p>After two years with no change, the brackets moved. Budget 2026 adjusted them by 3.4% for inflation, so the first bracket now ends at R245,100 instead of R237,100. The rates themselves stayed the same, from 18% up to 45%.</p>
''' + table(['Taxable income per year', 'Tax'], [
    ['R0 – R245,100', '18% of taxable income'],
    ['R245,101 – R383,100', 'R44,118 + 26% of the amount above R245,100'],
    ['R383,101 – R530,200', 'R79,998 + 31% of the amount above R383,100'],
    ['R530,201 – R695,800', 'R125,599 + 36% of the amount above R530,200'],
    ['R695,801 – R887,000', 'R185,215 + 39% of the amount above R695,800'],
    ['R887,001 – R1,878,600', 'R259,783 + 41% of the amount above R887,000'],
    ['R1,878,601 and above', 'R666,339 + 45% of the amount above R1,878,600']]) + '''
<p>You then subtract a rebate. A rebate is a fixed amount every taxpayer gets off the tax bill, so it works like a discount, not like a deduction from income. The rebate is what creates the tax-free threshold: below that income, the rebate is bigger than the tax.</p>
''' + table(['', '2026/27', '2025/26'], [
    ['Primary rebate (everyone)', 'R17,820', 'R17,235'],
    ['Secondary rebate (65 and older)', 'R9,765', 'R9,444'],
    ['Tertiary rebate (75 and older)', 'R3,249', 'R3,145'],
    ['Tax threshold under 65', 'R99,000', 'R95,750'],
    ['Tax threshold 65 to 74', 'R153,250', 'R148,217'],
    ['Tax threshold 75 and older', 'R171,300', 'R165,689'],
    ['Medical credit, first two people (per person, per month)', 'R376', 'R364'],
    ['Medical credit, each extra dependant (per month)', 'R254', 'R246'],
    ['Retirement fund deduction cap', '27.5%, max R430,000', '27.5%, max R350,000'],
    ['UIF employee contribution', '1%, max R177.12 a month', '1%, max R177.12 a month']]) + f'''

<h2 id="how">How PAYE is calculated, step by step</h2>
<p>Take R400,000 a year. It falls in the third bracket, so the tax is R79,998 plus 31% of what sits above R383,100. That part is R16,900, and 31% of it is R5,239. Together that is R85,237. Take off the primary rebate of R17,820 and you are left with R67,417 for the year. Divide by 12 for the monthly PAYE: R5,618.08.</p>
<p>In one line: <em>PAYE = tax from the table on your taxable income − rebates − medical scheme fees tax credit</em>, never below zero. Your employer does the same sum each month by annualising your pay. That means multiplying the month's salary by 12, working out a year's tax, and taking one twelfth.</p>
<p>UIF is simpler. It is 1% of your gross pay, but only on the first R17,712 a month. Anyone earning more than that pays the maximum of R177.12. On R400,000 a year that is R2,125.44 for the year.</p>
<p>Taxable income is not always the same as your salary. Retirement fund contributions come off first, and taxable fringe benefits such as a company car are added. If you only know your basic salary, use that; the result will be close for most employees.</p>

<h2 id="monthly">PAYE and take-home on common monthly salaries</h2>
<p>Most people search "how much PAYE will I pay on R20,000" rather than an annual number, so here are the monthly figures. They assume you are under 65, with no pension fund or medical aid deducted through payroll.</p>
<div id="ex-table">{T_M}</div>
<p class="note">Calculated with the 2026/27 SARS tables, primary rebate R17,820 and UIF at 1% up to R17,712 a month. Rounded to the cent.</p>
<p>A few things stand out. At R8,000 a month you pay no PAYE at all, only R80 UIF. At R10,000 the tax is still only {R(paye(120000)['tax'] / 12, 2)} a month, because the rebate cancels most of it. Once you pass about R20,425 a month (R245,100 a year), every extra R1,000 of salary adds at least R260 of tax, because you are in the 26% bracket or higher.</p>

<h2 id="annual">Take-home pay on annual salaries</h2>
{T_Y}
<p class="note">Under 65, no retirement or medical aid deductions. Monthly take-home = (salary − PAYE − UIF) ÷ 12.</p>
<p>The jump from R750,000 to R1 million is a good example of how marginal rates work. The extra R250,000 is taxed at 39% and 41%, so you keep only about {R((paye(1000000)['net'] - paye(750000)['net']) / 12)} more a month, not R20,833. Your effective rate, the share of your whole salary that goes to PAYE, is much lower than your marginal rate, which is the rate on your last rand.</p>

<h2 id="examples">Worked examples</h2>
<h3>R20,000 a month, single, no medical aid</h3>
<p>Annual pay is R240,000, all in the 18% bracket: R43,200 tax, minus R17,820 rebate, leaves {R(E1['tax'])} a year. That is {R(E1['tax'] / 12, 2)} PAYE a month. UIF is R177.12, because R20,000 is above the R17,712 ceiling. Take-home: <b>{R(E1['net'] / 12, 2)}</b>.</p>
<h3>Same salary, medical aid for two</h3>
<p>Now add a medical aid that covers you and your partner. The medical scheme fees tax credit is R376 for each of the first two people, so R752 a month comes straight off your PAYE. Tax drops to {R(E2['tax'] / 12, 2)} a month. You still pay the medical aid premium, of course; the calculator only shows the tax effect, because premiums vary so much by scheme and plan.</p>
<h3>R35,000 a month with a 7.5% pension contribution</h3>
<p>Your employer deducts R2,625 a month for the pension fund. That is R31,500 a year, well under 27.5% of your pay, so all of it is deductible. Taxable income becomes {R(E3['ti'])}. PAYE falls from {R(E3b['tax'] / 12, 2)} to {R(E3['tax'] / 12, 2)} a month. So the pension costs you R2,625 but your take-home drops by only {R((E3b['net'] - E3['net']) / 12, 2)}. The rest is tax you no longer pay. Take-home: {R(E3['net'] / 12, 2)}.</p>
<h3>A pensioner aged 68 earning R250,000</h3>
<p>Someone aged 65 to 74 gets the primary and secondary rebate, R27,585 in total. On R250,000 the tax is {R(E4['tax'])} a year instead of {R(E4u['tax'])} for a younger person. That is {R((E4u['tax'] - E4['tax']) / 12, 2)} a month more in their pocket.</p>
<h3>Just above the threshold: R9,000 a month</h3>
<p>R108,000 a year is R9,000 above the R99,000 threshold. The tax is {R(E6['tax'])} for the year, or {R(E6['tax'] / 12, 2)} a month, plus R90 UIF. That is 18% of the amount above the threshold, which is a handy rule of thumb for low incomes.</p>
<h3>R1.2 million with a maxed retirement annuity</h3>
<p>27.5% of R1,200,000 is R330,000, below the R430,000 cap, so that is the most you can deduct. Putting R27,500 a month into pension and RA cuts PAYE from {R(E5b['tax'])} to {R(E5['tax'])} a year. The saving is {R(E5b['tax'] - E5['tax'])}, about {(E5b['tax'] - E5['tax'])/3300:.1f}% of R330,000. Most of the deduction comes off income taxed at 41%, and the last slice at 39%. For a high earner, every deductible rand saves tax at the marginal rate it would otherwise have been taxed at.</p>
<h3>A family of four on medical aid, R45,000 a month</h3>
<p>Credits for four people: R376 + R376 + R254 + R254 = R1,260 a month. PAYE drops from {R(E8b['tax'] / 12, 2)} to {R(E8['tax'] / 12, 2)}. Take-home before the premium: {R(E8['net'] / 12, 2)}.</p>

<h2 id="bonus">Bonus and 13th cheque: why the tax looks so high</h2>
<p>A bonus is an annual payment. SARS tells employers to tax it with the annual formula: work out the tax on your yearly salary plus the bonus, then subtract the tax on the salary alone. The difference is the tax on the bonus, and it is all charged in the month you get paid.</p>
<p>On a R25,000 monthly salary, a 13th cheque of R25,000 attracts about <b>{R(bon_tax)}</b> PAYE, roughly {bon_tax / 25000 * 100:.0f}%. That is your marginal rate, not an extra penalty. Your normal monthly PAYE is {R(E7['tax'] / 12, 2)}, which is about {E7['tax'] / base * 100:.0f}% of the salary, so the bonus month just looks worse. The calculator works with annual totals: add the bonus to your annual salary to see the effect on the year.</p>

<h2 id="age">Age, rebates and tax thresholds</h2>
<p>Older taxpayers get bigger rebates, which pushes the tax-free threshold up. Here is the annual PAYE at a few incomes for each age group in 2026/27:</p>
{T_A}
<p>Pensioners with more than one income often get a surprise in their assessment. Each payer, say a pension fund and a part-time employer, applies the rebate separately, so too little tax is withheld overall. If that is you, ask one payer to deduct more, or put money aside for the assessment.</p>

<h2 id="change">What changed from 2025/26</h2>
<p>For 2024/25 and 2025/26 the brackets were frozen, so pay increases pushed people into higher tax without them earning more in real terms. Budget 2026 adjusted brackets and rebates by 3.4%. Here is what that means at the same income:</p>
{T_C}
<p class="note">Same income in both years, under 65, no other deductions. 2025/26 uses the old tables (first bracket to R237,100, primary rebate R17,235).</p>
<p>Two other changes matter for take-home pay. The retirement fund deduction cap went from R350,000 to R430,000, its first increase since 2016, which helps only very high earners. And the medical credit rose from R364 to R376 for each of the first two people. The UIF ceiling of R17,712 has not changed since 1 June 2021.</p>

<h2 id="uif">UIF: who pays and who does not</h2>
<p>UIF is charged on remuneration at 1% for you and 1% for the employer, up to R17,712 a month. So the most an employee pays is R177.12 a month, or R2,125.44 a year. It does not reduce your taxable income.</p>
<p>Some workers are not covered: people who work for one employer less than 24 hours a month, officials and employees of national and provincial government, senior political office bearers like ministers and MPs, and municipal councillors and traditional leaders. If you fall into one of these groups, set the UIF line aside in your own budget; the calculator always deducts it.</p>

<h2 id="pension">Pension, provident fund and RA: the 27.5% rule</h2>
<p>Contributions to a pension fund, provident fund or retirement annuity (RA) are deductible up to 27.5% of the greater of your remuneration or taxable income, and never more than R430,000 a year. In plain words: for most salaried people every rand into the fund is tax-free, up to just over a quarter of their pay.</p>
<p>If the fund is run through your employer, the deduction already shows on your payslip and lowers PAYE each month. A private RA usually does not: you claim it on your ITR12 tax return and get the money back after assessment. Enter only the payroll part in the calculator if you want to match your payslip.</p>
<p>Since the two-pot system started, a withdrawal from the savings component of your retirement fund is taxed at your marginal rate, using a tax directive (form IRP3(a)). For someone whose income sits well inside the 31% bracket, a R20,000 withdrawal costs about R6,200 in tax. My view: treat the savings pot as an emergency fund of last resort, not as a bonus.</p>

<h2 id="tips">Checking your payslip</h2>
<p>If the calculator and your payslip disagree, the usual reasons are these. Taxable fringe benefits such as the use of a company car are added to your pay before PAYE. Your employer may deduct pension or medical aid you did not enter. Overtime and commission change the monthly figure, and in a month with a bonus the annual formula makes PAYE jump. Payroll systems also round slightly differently.</p>
<p>You can also get money back after the year ends. Medical expenses not covered by your scheme, an RA you paid yourself and donations to approved public benefit organisations (up to 10% of taxable income) are all claimed on the ITR12. SARS checks what PAYE was withheld against your IRP5 and either refunds the difference or asks for more.</p>
'''

FAQ = [
    ('How much PAYE will I pay on R20,000 a month?',
     f'About {R(E1["tax"] / 12, 2)} a month in 2026/27 if you are under 65 with no pension or medical aid deductions. With UIF of R177.12 you take home about {R(E1["net"] / 12, 2)}.'),
    ('How much PAYE on R30,000 per month?',
     f'About {R(paye(360000)["tax"] / 12, 2)} a month for someone under 65, leaving {R(paye(360000)["net"] / 12, 2)} after PAYE and UIF.'),
    ('How much PAYE will I pay on R10,000 or R15,000 a month?',
     f'On R10,000: {R(paye(120000)["tax"] / 12, 2)} a month. On R15,000: {R(paye(180000)["tax"] / 12, 2)} a month. Both under 65, 2026/27 tables.'),
    ('What are the PAYE tax tables for 2026/27?',
     '18% up to R245,100; 26% to R383,100; 31% to R530,200; 36% to R695,800; 39% to R887,000; 41% to R1,878,600; 45% above. Then subtract the primary rebate of R17,820.'),
    ('How is PAYE calculated in South Africa?',
     'Your employer annualises your monthly pay, works out the tax from the SARS table, subtracts the rebates and any medical scheme fees tax credit, and divides by 12.'),
    ('What is the tax-free threshold for 2026/27?',
     'R99,000 a year under 65 (R8,250 a month), R153,250 for ages 65 to 74 and R171,300 for 75 and older.'),
    ('What is the PAYE percentage in South Africa?',
     f'The marginal rate runs from 18% to 45%. The effective rate is lower: about {paye(400000)["tax"]/4000:.0f}% on R400,000 a year and about {paye(1000000)["tax"]/10000:.0f}% on R1 million.'),
    ('Is PAYE the same as UIF?',
     'No. PAYE is income tax withheld for SARS. UIF is a separate 1% contribution to the Unemployment Insurance Fund, capped at R177.12 a month. Both appear on your payslip.'),
    ('Is take-home pay net or gross?',
     'Take-home pay is net pay: what is paid into your bank account after PAYE, UIF and any other payroll deductions such as pension or medical aid.'),
    ('Does PAYE come off my bonus?',
     f'Yes. A bonus is taxed with the annual formula, so it is taxed at your marginal rate. On R25,000 a month, a R25,000 13th cheque carries about {R(bon_tax)} PAYE.'),
    ('Can I get PAYE back at the end of the tax year?',
     'Sometimes. If your employer withheld more than you owe, for example because you paid into a private RA or had medical expenses, SARS refunds the difference after your ITR12 assessment.'),
]

SRC = (f'<p class="note">Sources (checked {CHK}): '
       '<a href="https://www.sars.gov.za/tax-rates/income-tax/rates-of-tax-for-individuals/" rel="nofollow">SARS – Rates of tax for individuals</a>; '
       '<a href="https://www.sars.gov.za/tax-rates/medical-tax-credit-rates/" rel="nofollow">SARS – Medical tax credit rates</a>; '
       '<a href="https://www.sars.gov.za/about/sars-tax-and-customs-system/budget/budget-2026-frequently-asked-questions/" rel="nofollow">SARS – Budget 2026 FAQ</a>; '
       '<a href="https://www.sars.gov.za/wp-content/uploads/Docs/Budget/Budget2026/Budget-tax-guide-2026-web-version.pdf" rel="nofollow">SARS – Budget 2026 tax guide</a>; '
       '<a href="https://www.sars.gov.za/types-of-tax/unemployment-insurance-fund/" rel="nofollow">SARS – What is the UIF?</a>; '
       '<a href="https://www.sars.gov.za/wp-content/uploads/Ops/Guides/PAYE-GEN-01-G21-Guide-for-Employers-iro-Employees-Tax-for-2027-External-Guide.pdf" rel="nofollow">SARS – Guide for employers in respect of employees’ tax (2027)</a>. '
       'Examples calculated with this calculator’s formula. An estimate only; your assessment by SARS is final.</p>')

ART += '<h2 id="faq" style="margin-top:22px">Frequently asked questions</h2>' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + SRC

TITLE = 'Take-Home Pay Calculator South Africa 2026/27 – SARS PAYE & UIF'
DESC = 'PAYE and take-home pay for 2026/27 (1 Mar 2026–28 Feb 2027): new SARS tax tables, R17,820 rebate, UIF max R177.12, medical credits and pension.'

if __name__ == '__main__':
    out = build(P, TITLE, DESC, ART, FAQ, form=form, calc=calc)
    add_top(out, [('By', 'Hong Life Calculators'), ('Checked', CHK), ('Sources', 'SARS, Budget 2026')],
            [('form', 'Calculator'), ('answer', 'Tax in 2026/27'), ('tables', 'PAYE tax tables'), ('how', 'How PAYE is calculated'),
             ('monthly', 'Monthly salaries'), ('annual', 'Annual salaries'), ('examples', 'Worked examples'),
             ('bonus', 'Bonus and 13th cheque'), ('age', 'Age and rebates'), ('change', 'Changes from 2025/26'),
             ('uif', 'UIF'), ('pension', 'Pension and RA'), ('tips', 'Checking your payslip'), ('faq', 'FAQ')],
            views=('#ex-table', 'en'))
    print(out)
