"""US HSA calculator (2026-12-10). Examples use the page's own formula:
limit = (base[year][coverage] + $1,000 if age >= 55) x months/12; counted = min(contribution, limit);
federal = counted x fed rate; state = counted x state rate; payroll only: Social Security 6.2% on the part of the
contribution that is under the wage base (min(w, base) - min(w - c, base)), Medicare 1.45% on all of it;
growth: b = (b + counted) x (1 + r), each year.
Calc fixed: added 2027 limits (Rev. Proc. 2026-24); FICA was a flat 7.65% even for contributions made on your own
(no FICA saving) and even above the Social Security wage base -> now payroll vs. own + wages input; months-eligible
proration (Pub 969); shows amount over the limit (6% excise).
Official figures checked Dec 10, 2026:
- IRS Rev. Proc. 2025-19: 2026 HSA $4,400 self / $8,750 family; HDHP min deductible $1,700 / $3,400; max OOP $8,500 / $17,000.
- IRS Rev. Proc. 2026-24 (IRB 2026-25): 2027 HSA $4,500 / $9,000; HDHP min deductible $1,750 / $3,500; max OOP $8,700 / $17,400;
  DPCSA fee limit $150/month individual, $300 more than one.
- IRS Notice 2026-5 (OBBBA, P.L. 119-21): bronze & catastrophic plans available as individual coverage through an Exchange are
  HDHPs for months after Dec 31, 2025 (SHOP bronze not automatically; off-Exchange copy of an Exchange plan counts);
  DPCSA allowed from months after Dec 31, 2025, fee $150/$300 per month (e.g. $1,800/yr single), HSA can pay fees paid by the
  individual; telehealth safe harbor permanent, plan years after Dec 31, 2024; catastrophic plans: under 30 or hardship.
- IRS Pub 969 (2026 draft + 2025 final): $1,000 catch-up at 55+, each spouse in own HSA; Medicare month -> limit 0; proration by
  months (example $5,400 x 6 / 12); last-month rule, testing period to end of 12th following month, failure -> income + 10%;
  family limit split equally between spouses unless agreed otherwise; 2026 contributions through April 15, 2027; 20% additional
  tax on non-qualified distributions, none after disability, age 65, death; 6% excise on excess; employer contributions reduce
  limit; deduction even if you don't itemize; employer HSA contributions generally not subject to employment taxes;
  premiums: COBRA, while on unemployment, LTC, Medicare & other coverage at 65+ (not Medigap); unused balance carries over;
  one qualified HSA funding distribution from IRA per lifetime; spouse beneficiary -> spouse's HSA, others taxed.
- SSA 2027 COLA fact sheet: wage base $184,500 (2026), $192,300 (2027); employee 6.2% OASDI + 1.45% HI = 7.65%.
- Medicare.gov "Enrolling in Medicare Part A & Part B": can't contribute once enrolled; stop 6 months before applying;
  premium-free Part A goes back 6 months (not before first eligible month); auto-enrolled at 65 if getting Social Security.
- California FTB 2025 Schedule CA (540) instructions: CA does not conform to the HSA deduction; employer HSA contributions added
  to wages; HSA interest/earnings taxable in year earned.
- New Jersey Legislature A2634 (2026 session, introduced only): sponsor statement says the federal HSA tax advantages are not
  available under current NJ gross income tax. (NJ Division of Taxation 2025 NJ-1040 instructions don't mention HSAs.)
Left out (not verified on an official source today): other states' treatment; the 0.9% Additional Medicare Tax interaction.
"""
import sys; sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/us/hsa-calculator.html'
CHK = 'December 10, 2026'
BASE = {2026: {'s': 4400, 'f': 8750}, 2027: {'s': 4500, 'f': 9000}}
WB = {2026: 184500, 2027: 192300}


def hsa(yr, cv, age, c, fr, sr, how='p', w=80000, mo=12, yrs=20, r=6):
    lim = round((BASE[yr][cv] + (1000 if age >= 55 else 0)) * mo / 12, 2)
    k = min(c, lim)
    fed = k * fr / 100; st = k * sr / 100
    if how == 'p':
        b = WB[yr]; ss = .062 * (min(w, b) - min(max(0, w - k), b)); med = .0145 * k
    else:
        ss = med = 0
    bal = 0
    for _ in range(int(yrs)): bal = (bal + k) * (1 + r / 100)
    return dict(lim=lim, k=k, fed=fed, st=st, ss=ss, med=med, save=fed + st + ss + med, bal=bal, over=max(0, c - lim))


def d0(x): return f'${x:,.0f}'


# ---------- examples ----------
E = [
    ('Single, 40, self-only, payroll', 2026, 's', 40, 4400, 22, 5, 'p', 70000),
    ('Couple, 45, family, California', 2026, 'f', 45, 8750, 22, 0, 'p', 130000),
    ('Single, 58, self-only, catch-up', 2026, 's', 58, 5400, 12, 4, 'p', 48000),
    ('High earner, family, $230,000 pay', 2026, 'f', 50, 8750, 32, 5, 'p', 230000),
    ('Freelancer, self-only, own deposit', 2026, 's', 35, 4400, 22, 5, 'o', 70000),
    ('Family, 56, in 2027', 2027, 'f', 56, 10000, 22, 5, 'p', 120000),
]
ex_rows = []
R = {}
for lab, yr, cv, age, c, fr, sr, how, w in E:
    d = hsa(yr, cv, age, c, fr, sr, how, w); R[lab] = d
    ex_rows.append([lab, str(yr), d0(d['k']), f'{fr}% + {sr}%', d0(d['fed'] + d['st']), d0(d['ss'] + d['med']), d0(d['save'])])
e1, e2, e3, e4, e5, e6 = [R[x[0]] for x in E]
DEF = hsa(2026, 's', 40, 4400, 22, 5, 'p', 80000, 12, 20, 6)
# growth
g_rows = []
for yrs in [5, 10, 20, 30]:
    a = hsa(2027, 's', 40, 4500, 0, 0, 'o', 0, 12, yrs, 6)['bal']
    f = hsa(2027, 'f', 40, 9000, 0, 0, 'o', 0, 12, yrs, 6)['bal']
    g_rows.append([str(yrs), d0(4500 * yrs), d0(a), d0(9000 * yrs), d0(f)])
# partial year
JUL = hsa(2026, 's', 40, 4400, 22, 0, 'o', 0, 6)['lim']
MED = hsa(2027, 's', 66, 5500, 22, 0, 'o', 0, 3)['lim']
# withdrawals (not page formula; simple arithmetic on rates)
W = 2000

form = '''<form class="card" id="form" onsubmit="return false"><h2>Your numbers</h2><style>.money::before{content:"$"}</style><label class="f"><span>Tax year</span><select id="yr"><option value="2026" selected>2026 (deposit until April 15, 2027)</option><option value="2027">2027</option></select></label><label class="f"><span>HDHP coverage</span><select id="cv"><option value="s" selected>Self-only</option><option value="f">Family</option></select></label><label class="f"><span>Your age at the end of the year</span><input id="age" inputmode="decimal" value="40"><small>55 or older adds $1,000. Once you’re on Medicare, you can’t contribute.</small></label><label class="f"><span>Months you were HSA-eligible</span><select id="mo"><option value="12" selected>12 (full year, or last-month rule)</option><option value="11">11</option><option value="10">10</option><option value="9">9</option><option value="8">8</option><option value="7">7</option><option value="6">6</option><option value="5">5</option><option value="4">4</option><option value="3">3</option><option value="2">2</option><option value="1">1</option></select></label><label class="f"><span>Total contribution (you + employer)</span><div class="money"><input id="c" inputmode="decimal" value="4,400"></div></label><label class="f"><span>How it goes in</span><select id="how"><option value="p" selected>Payroll deduction at work (pre-tax)</option><option value="o">On my own, deducted on Form 1040</option></select><small>Only payroll (cafeteria plan) deposits also skip Social Security and Medicare tax.</small></label><label class="f"><span>Your yearly wages</span><div class="money"><input id="w" inputmode="decimal" value="80,000"></div></label><label class="f"><span>Federal marginal rate (%)</span><input id="fr" inputmode="decimal" value="22"></label><label class="f"><span>State rate (%)</span><input id="sr" inputmode="decimal" value="5"><small>California doesn’t allow the HSA deduction – enter 0. New Jersey doesn’t give the federal HSA tax break either.</small></label><label class="f"><span>Years to grow</span><input id="yrs" inputmode="decimal" value="20"></label><label class="f"><span>Return (%/yr)</span><input id="r" inputmode="decimal" value="6"></label></form>'''

calc = '''function calc(){const y=$('yr')?$('yr').value:'2026',B={'2026':{s:4400,f:8750,wb:184500},'2027':{s:4500,f:9000,wb:192300}}[y],cv=$('cv').value==='f'?'f':'s',age=num('age'),mo=$('mo')?Math.min(12,Math.max(1,+$('mo').value||12)):12;
 const lim=Math.round((B[cv]+(age>=55?1000:0))*mo/12*100)/100,raw=num('c'),c=Math.max(0,Math.min(raw,lim)),fr=num('fr')/100,sr=num('sr')/100,pay=!$('how')||$('how').value==='p',w=$('w')?num('w'):0;
 const ss=pay?.062*(Math.min(w,B.wb)-Math.min(Math.max(0,w-c),B.wb)):0,med=pay?.0145*c:0,fed=c*fr,st=c*sr,save=fed+st+ss+med;
 let b=0;const r=num('r')/100,n=Math.max(0,Math.round(num('yrs')));for(let i=0;i<n;i++)b=(b+c)*(1+r);
 const rows=[[y+' limit'+(age>=55?' (incl. $1,000 catch-up)':'')+(mo<12?', '+mo+' of 12 months':''),usd(lim,0)],['Contribution counted',usd(c,0)],['Federal income tax saved',usd(fed,0)],['State income tax saved',usd(st,0)],['Social Security 6.2% saved',pay?usd(ss,0):'$0 (not through payroll)'],['Medicare 1.45% saved',pay?usd(med,0):'$0 (not through payroll)'],['Total tax saved',usd(save,0),'t'],['Balance after '+n+' years at '+num('r')+'%',usd(b,0),'pos']];
 if(raw>lim)rows.splice(2,0,['Over the limit (6% excise each year until removed)',usd(raw-lim,0)]);
 return big('Tax saved this year',usd(save,0),'Limit '+usd(lim,0))+kv(rows)}'''

art = f'''
<h2 id="limits">HSA limits for 2026 and 2027</h2>
<p>For 2026 you can put <b>$4,400</b> into a health savings account with self-only coverage, or $8,750 with family coverage. For 2027 the IRS raised these to $4,500 and $9,000. If you are 55 or older by December 31, you get an extra $1,000 on top. That $1,000 is set in the law itself, so the yearly IRS update doesn’t change it.</p>
{table(['', '2026', '2027'], [
    ['HSA limit, self-only coverage', '$4,400', '$4,500'],
    ['HSA limit, family coverage', '$8,750', '$9,000'],
    ['Catch-up at age 55+', '+$1,000', '+$1,000'],
    ['HDHP minimum deductible, self-only', '$1,700', '$1,750'],
    ['HDHP minimum deductible, family', '$3,400', '$3,500'],
    ['HDHP out-of-pocket maximum, self-only', '$8,500', '$8,700'],
    ['HDHP out-of-pocket maximum, family', '$17,000', '$17,400'],
    ['Direct primary care fee that still allows an HSA', '$150 a month ($300 for more than one person)', '$150 a month ($300 for more than one person)'],
    ['Last day to contribute for the year', 'April 15, 2027', 'Your 2027 tax filing due date in 2028'],
])}
<p>The limit counts every dollar going in, not just yours. If your employer drops $1,000 into your account, a self-only worker under 55 has $3,400 of room left for 2026. Check box 12 of your W-2 with code W; that number already includes the employer money and anything you put in through payroll.</p>
<p>An HDHP is a high-deductible health plan, meaning you pay more yourself before the insurance starts paying. You need one to open and fund an HSA. The plan’s deductible has to be at least the minimum in the table, and your out-of-pocket costs for covered care (deductible, copays, coinsurance – not premiums) can’t go above the maximum.</p>

<h2 id="examples-h">How much tax an HSA saves: six examples</h2>
<p>Here is what the calculator gives for six common situations. Each one uses a full year of coverage and the contribution shown. “Income tax” is federal plus state. “FICA” is Social Security plus Medicare tax, which you only skip when the money goes in through payroll.</p>
<div id="examples">{table(['Situation', 'Year', 'Counted', 'Fed + state rate', 'Income tax saved', 'FICA saved', 'Total saved'], ex_rows)}</div>
<p>The first row is the calculator’s starting point: a 40-year-old with self-only coverage who puts in the full $4,400 from each paycheck, sits in the 22% federal bracket and pays 5% state tax. That person keeps about <b>{d0(e1['save'])}</b> that would otherwise go to taxes. Think of it as a 35% discount on medical bills you were going to pay anyway.</p>
<p>The California couple saves {d0(e2['save'])} on $8,750. Their state rate is set to zero because California taxes HSA money. Federal income tax and FICA still drop.</p>
<p>The fourth row is worth a closer look. With $230,000 in wages, this person is already past the 2026 Social Security wage base of $184,500, so the 6.2% part of FICA doesn’t apply to any of the HSA dollars. Only the 1.45% Medicare part is saved: {d0(e4['ss'] + e4['med'])}.</p>
<p>The freelancer has no employer payroll, so the deposit is deducted on Form 1040 instead. That still cuts federal and state income tax, but there’s no FICA saving at all.</p>

<h2 id="fica">Why payroll beats a direct deposit</h2>
<p>You can open an HSA at a bank or brokerage and send money yourself. You’ll still get the federal deduction, even if you don’t itemize. But if your employer offers HSA payroll deductions, use them. Money that goes in through a cafeteria plan – the IRS name for a pre-tax benefits plan at work – is treated as an employer contribution, and the IRS says those amounts aren’t generally subject to employment taxes.</p>
<p>On $4,400 that is 7.65%, or {d0(4400 * .0765)}, that you only get through payroll. Move the same $4,400 from your checking account to the HSA in April and you lose it. Some people do both: payroll during the year, then a last top-up before the April deadline if they fell short.</p>

<h2 id="hdhp">Which health plans qualify in 2026</h2>
<p>The usual test is the deductible and out-of-pocket numbers in the table. The One Big Beautiful Bill Act, signed in July 2025, added a few changes that the IRS explained in Notice 2026-5.</p>
<h3>Bronze and catastrophic plans from the Marketplace</h3>
<p>Starting with January 2026, bronze and catastrophic plans that you buy as individual coverage through an Exchange (HealthCare.gov or your state’s Marketplace) count as HDHPs, even if their deductible or out-of-pocket limit doesn’t match the HDHP numbers. A plan bought directly from an insurer also counts if the same plan is sold on the Exchange. Bronze plans bought by small employers through SHOP don’t get this automatic pass; they have to meet the normal HDHP test. Catastrophic plans are only open to people under 30 or those with a hardship exemption.</p>
<h3>Direct primary care</h3>
<p>Direct primary care is a doctor’s office that charges a flat monthly membership instead of billing insurance. From 2026, having one no longer blocks you from an HSA, as long as the fee is no more than $150 a month for one person or $300 for more than one. Paying yearly is fine if it works out the same, so $1,800 a year for one person. You can also pay that fee from the HSA itself. One catch: if your employer pays the fee, the HSA can’t reimburse it.</p>
<h3>Telehealth</h3>
<p>An HDHP may cover telehealth visits before you meet the deductible without breaking your HSA eligibility. This used to be a temporary rule. The 2025 law made it permanent for plan years starting after December 31, 2024.</p>

<h2 id="partial">Starting mid-year and the last-month rule</h2>
<p>If you were eligible for only part of the year, the limit is cut by months. Someone who joins a self-only HDHP on July 1, 2026, and is 40 gets 6/12 of $4,400, which is <b>{d0(JUL)}</b>. Choose the number of months in the calculator.</p>
<p>There’s a shortcut called the last-month rule. If you are eligible on December 1, you can treat yourself as eligible for the whole year and put in the full amount. The price is a testing period: you must stay HSA-eligible through December 31 of the following year. Start family coverage on December 1, 2026, and you can put in $8,750 for 2026 – but you need to keep an HDHP and no disqualifying coverage until December 31, 2027. If you drop out early (other than by death or disability), the extra amount you couldn’t otherwise have put in becomes taxable income, plus a 10% additional tax. If you might change jobs or plans next year, I’d skip the shortcut and use the monthly amount.</p>

<h2 id="medicare">HSA rules at 65 and on Medicare</h2>
<p>Turning 65 doesn’t end your HSA. Enrolling in Medicare ends new contributions. From the first month you are on any part of Medicare, your limit for that month is zero. If you already get Social Security when you turn 65, you’re signed up for Parts A and B automatically, so plan for that month.</p>
<p>People who keep working past 65 often trip over one detail. When you apply for Medicare later, premium-free Part A starts up to 6 months back from the date you apply (but not before you first qualified). Medicare.gov tells HSA owners to stop contributing 6 months before they apply. Example: a 66-year-old who applies in October 2027 gets Part A from April 2027. Only January to March count, so the 2027 limit for self-only coverage with the catch-up is 3/12 of $5,500, or {d0(MED)}.</p>
<p>After 65 the money becomes more flexible. You can pay Medicare premiums and other health coverage premiums from the HSA tax-free, but not premiums for a Medicare supplement (Medigap) policy. Spend it on anything else and you pay ordinary income tax, with no penalty – it works like a traditional IRA. Medical spending stays tax-free at every age.</p>

<h2 id="withdraw">Taking money out: qualified and non-qualified</h2>
<p>Money spent on qualified medical expenses comes out tax-free: most doctor, hospital and prescription costs (IRS Publication 502 has the full list), and a few insurance premiums (COBRA, coverage while you collect unemployment, long-term care insurance). There is no deadline to pay yourself back. A bill from 2026 can be reimbursed in 2040 as long as the HSA was already open when you got the care and you kept the receipt.</p>
<p>Use it for anything else before 65 and two things happen. The withdrawal is added to your taxable income, and you owe an extra 20% tax. Take out $2,000 for a vacation at a 22% federal rate and you owe about $440 of income tax plus $400 of additional tax: $840 gone before state tax. At 65 or older, or after becoming disabled, the 20% disappears and only the $440 is left.</p>
<p>Unspent money never expires. Unlike a flexible spending account (FSA), the HSA balance rolls over every year and stays yours when you leave your job.</p>

<h2 id="growth">What an HSA can grow to</h2>
<p>Many HSA providers let you invest the balance in funds once it passes a small cash cushion. If you can pay current bills from your paycheck and leave the HSA alone, it grows tax-free. At the 2027 limits, investing every year at 6% a year (deposit at the start of each year):</p>
{table(['Years', 'Self-only deposits', 'Self-only balance', 'Family deposits', 'Family balance'], g_rows)}
<p>The table holds the limit at today’s amount; real limits usually rise. And 6% is an assumption, not a promise. The calculator’s default case – $4,400 a year for 20 years at 6% – ends near {d0(DEF['bal'])}.</p>

<h2 id="states">States that tax HSA contributions</h2>
<p>Most states follow the federal rules, but not all. California doesn’t allow the HSA deduction. On Schedule CA (540) you add back the federal HSA deduction and any employer HSA money from W-2 box 12 code W, and the interest or investment gains inside the account are taxed by California every year. In New Jersey, a bill filed in the 2026 session (A2634) says plainly that the federal HSA tax advantages aren’t available under the current state income tax; that bill has only been introduced. If you live in either state, put 0 in the state box. Other states can have their own quirks, so check your state tax agency’s instructions for the line about HSAs.</p>

<h2 id="cases">What changes if…</h2>
<h3>…you and your spouse both have HSAs</h3>
<p>With family coverage, the family limit is shared between you – split equally unless you agree on a different split. The $1,000 catch-up is different: each spouse who is 55 or older adds it to their own HSA. A couple both over 55 with family coverage in 2027 can put in $11,000 in total, but only if each spouse has an account.</p>
<h3>…you put in too much</h3>
<p>The excess is hit with a 6% excise tax for every year it stays in. Ask your HSA provider for a “removal of excess contribution” with its earnings before your tax filing due date. The calculator shows the amount over the limit when that happens.</p>
<h3>…you have an IRA but no cash</h3>
<p>You can move money from a traditional IRA into an HSA once in your life, up to that year’s HSA limit. It’s called a qualified HSA funding distribution. It doesn’t save new tax, but it shifts money into an account where medical spending comes out tax-free.</p>
<h3>…you die with money in the HSA</h3>
<p>If your spouse is the beneficiary, it simply becomes their HSA. Anyone else has to count the whole balance as taxable income in the year of death. Name your spouse if you’re married.</p>
'''

FAQ = [
    ('What is the HSA contribution limit for 2026?', '$4,400 for self-only HDHP coverage and $8,750 for family coverage, plus $1,000 if you are 55 or older. Employer money counts toward the limit.'),
    ('What is the HSA contribution limit for 2027?', '$4,500 for self-only coverage and $9,000 for family coverage (IRS Rev. Proc. 2026-24). The 55+ catch-up stays at $1,000.'),
    ('What is the minimum deductible for an HDHP in 2026 and 2027?', '2026: $1,700 self-only, $3,400 family. 2027: $1,750 and $3,500. Out-of-pocket maximums are $8,500 / $17,000 for 2026 and $8,700 / $17,400 for 2027.'),
    ('How much tax does an HSA save?', f'Your federal rate plus your state rate, plus 7.65% FICA if you contribute through payroll. $4,400 at 22% federal and 5% state through payroll saves about {d0(e1["save"])}.'),
    ('Can I open an HSA with a bronze plan?', 'From 2026, yes, if it is a bronze or catastrophic plan available as individual coverage through a Marketplace (Exchange). SHOP small-group bronze plans still have to meet the normal HDHP test.'),
    ('Can I use an HSA with direct primary care?', 'From 2026, yes, if the membership fee is no more than $150 a month for one person or $300 for more than one. You can pay that fee from the HSA.'),
    ('When is the deadline to contribute to an HSA for 2026?', 'April 15, 2027. Tell your HSA provider the deposit is for 2026.'),
    ('Can I contribute to an HSA after 65?', 'Yes, if you are not enrolled in any part of Medicare and still have an HDHP. Stop 6 months before you apply for Medicare, because Part A can start up to 6 months back.'),
    ('What is the penalty for using HSA money for non-medical expenses?', 'Before 65 the withdrawal is taxable income plus a 20% additional tax. After 65, after becoming disabled, or at death there is no 20% tax, only regular income tax.'),
    ('What is the HSA last-month rule?', 'If you are HSA-eligible on December 1, you may put in the full year’s limit. You must stay eligible through December 31 of the next year, or the extra becomes taxable income plus a 10% additional tax.'),
    ('Does California tax HSA contributions?', 'Yes. California does not allow the HSA deduction, adds employer HSA contributions to wages and taxes the account’s earnings each year.'),
]

art += '<h2 id="faq" style="margin-top:22px">Frequently asked questions</h2>' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + f'''
<p class="note">Sources (checked {CHK}): <a href="https://www.irs.gov/pub/irs-drop/rp-25-19.pdf" rel="nofollow">IRS Rev. Proc. 2025-19 (2026 limits)</a>; <a href="https://www.irs.gov/irb/2026-25_irb" rel="nofollow">IRS Rev. Proc. 2026-24, IRB 2026-25 (2027 limits)</a>; <a href="https://www.irs.gov/pub/irs-drop/n-26-05.pdf" rel="nofollow">IRS Notice 2026-5, HSA changes under the One Big Beautiful Bill Act</a>; <a href="https://www.irs.gov/pub/irs-pdf/p969.pdf" rel="nofollow">IRS Publication 969</a>; <a href="https://www.ssa.gov/news/en/cola/factsheets/2027.html" rel="nofollow">SSA 2027 COLA fact sheet (wage base)</a>; <a href="https://www.medicare.gov/publications/11036-enrolling-medicare-part-a-part-b.pdf" rel="nofollow">Medicare.gov – Enrolling in Medicare Part A &amp; Part B</a>; <a href="https://www.ftb.ca.gov/forms/2025/2025-540-ca-instructions.html" rel="nofollow">California FTB – Schedule CA (540) instructions</a>; <a href="https://pub.njleg.gov/Bills/2026/A3000/2634_I1.HTM" rel="nofollow">New Jersey Legislature – A2634 (2026)</a>. Examples calculated with this page’s formula. General information, not tax advice.</p>'''

TITLE = 'HSA Calculator 2026 & 2027 – Limits, HDHP Rules, Tax Savings'
DESC = 'HSA limits: $4,400 / $8,750 for 2026, $4,500 / $9,000 for 2027, +$1,000 at 55. See your federal, state and FICA tax savings, Medicare and bronze-plan rules.'

if __name__ == '__main__':
    for r in ex_rows: print(r)
    print(JUL, MED, DEF, g_rows)
    out = build(P, TITLE, DESC, art, FAQ, form=form, calc=calc)
    add_top(out, [('By', 'Hong Life Calculators'), ('Checked', CHK), ('Sources', 'IRS, SSA, Medicare.gov, California FTB')],
            [('form', 'Calculator'), ('limits', '2026 & 2027 limits'), ('examples-h', 'Tax savings examples'), ('fica', 'Payroll vs. direct'),
             ('hdhp', 'Plans that qualify'), ('partial', 'Mid-year & last-month rule'), ('medicare', 'At 65 and Medicare'),
             ('withdraw', 'Withdrawals & 20% penalty'), ('growth', 'Growth'), ('states', 'CA and NJ'), ('cases', 'What changes if…'), ('faq', 'FAQ')],
            'On this page', ('#examples', 'en'))
    print(out)
