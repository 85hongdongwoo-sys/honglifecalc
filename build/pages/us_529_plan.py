"""US 529 college savings calculator (2026-12-13).
Examples use the page's own formula (plan() below = calc() on the page):
  4-year cost = sum over k=0..3 of cost_today x (1+inflation)^(years+k)
  balance: monthly compounding, n = round(years x 12) months, b = b x (1 + r/12) + monthly (deposit at month end)
  extra monthly = gap x i / ((1+i)^n - 1), i = r/12 (future value of an ordinary annuity solved for the payment)
Calc fixes: return 0% gave "$NaN" for the extra monthly (0/0) -> now gap/n; years 0 gave "$Infinity" -> now shows the
lump sum still needed; fractional years used ceil(y*12) months in the loop but y*12 in the formula -> both round(y*12);
cost 0 no longer divides by zero. Result now also shows first-year cost, money you put in and growth. Input ids unchanged.
Same code exists in no other page (grep "need=gap>0?gap*i/(Math.pow(1+i,n)-1):0" in /tmp/hl_orig -> only this page).

Official figures checked Dec 13, 2026:
- IRS Topic no. 313 (irs.gov/taxtopics/tc313, reviewed 09-Nov-2026): K-12 limited to $20,000 a year per beneficiary across
  all QTPs ($10,000 limit before Dec 31, 2025); K-12 expenses incl. tuition, curriculum materials, books, outside tutoring,
  standardized/AP/admissions test fees, dual enrollment fees, therapies for students with disabilities; apprenticeship
  expenses; postsecondary credentialing; student loans $10,000 lifetime (beneficiary or sibling); Roth rollover: direct
  trustee-to-trustee, annual Roth limit, $35,000 lifetime, QTP open at least 15 years, not contributions of last 5 years.
- IRS Pub 970 (2025), ch. 7: no deduction for contributions; 10% additional tax on taxable part; exceptions death,
  disability, scholarship (only up to the scholarship amount); room and board only at least half-time, up to the greater
  of the school's cost-of-attendance allowance or actual on-campus charge; computer/internet used primarily by the
  beneficiary; education credit allowed in same year but not for the same expenses; beneficiary change to a family member
  has no income tax consequences; earnings part of a distribution taxed pro rata (box 2 of 1099-Q x fraction);
  QTP-to-QTP rollover within 60 days, one per 12 months for same beneficiary.
- IRS gift tax FAQ (reviewed 09-Dec-2026): annual exclusion 2025 $19,000, 2026 $19,000, 2027 $20,000.
- IRS Instructions for Form 709 (2025): election to spread a QTP contribution ratably over 5 years, max $95,000
  (5 x $19,000), line B of Schedule A; excess reported in the contribution year. 2026 uses the same $19,000 -> $95,000;
  $100,000 for 2027 is 5 x $20,000 (derived).
- IRS IR-2025-111 (Nov 13, 2025): IRA limit 2026 $7,500 (catch-up $1,100).
- NCES Digest table 330.10 (d24, IPEDS, current dollars): 2023-24 avg charges, full-time undergrads:
  public 4-year total $23,176 (tuition & fees $9,872 in-district, dorm $7,515, board $5,789); private nonprofit 4-year
  $54,618 (tuition $39,408, dorm $8,599, board $6,612); public 2-year $12,429 (tuition $3,670); all institutions $28,627.
  2013-14: public 4-year $18,100; private nonprofit 4-year $40,795; 2022-23 public 4-year $22,389.
- BLS CPI table 2, Nov 2026 release: college tuition and fees +3.7% Nov 2025-Nov 2026 (unadjusted); all items +3.7%.
Left out (not verified on an official source today): state income tax deductions/credits for 529 contributions
(vary by state), FAFSA/Student Aid Index treatment of 529s, 529-to-ABLE rollover after 2025, gift-splitting amounts,
average 529 returns, 2026-27 college prices (NCES latest is 2023-24), OBBBA section numbers.
"""
import sys
sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/us/529-plan-calculator.html'
CHK = 'December 13, 2026'


def plan(c, y, inf, b, m, r):
    inf /= 100; r /= 100
    n = round(y * 12)
    cost = sum(c * (1 + inf) ** (y + k) for k in range(4))
    first = c * (1 + inf) ** y
    for _ in range(n):
        b = b * (1 + r / 12) + m
    i = r / 12; gap = cost - b
    if gap <= 0: need = 0
    elif n <= 0: need = gap
    elif i == 0: need = gap / n
    else: need = gap * i / ((1 + i) ** n - 1)
    return dict(cost=cost, first=first, bal=b, cov=min(1, b / cost) if cost > 0 else 1, need=need)


def d0(x): return f'${x:,.0f}'
def pc(x): return f'{x * 100:.0f}%'


DEF = plan(30000, 12, 4, 5000, 300, 6)
PUT = 5000 + 300 * 144
# by child's age, cost $30,000, $0 saved, $300/month
AGE = []
for age in [0, 3, 6, 10, 14]:
    y = 18 - age
    p = plan(30000, y, 4, 0, 300, 6)
    AGE.append([str(age), str(y), d0(p['cost']), d0(p['bal']), pc(p['cov']), d0(p['need'])])
AGET = table(['Child\'s age now', 'Years to college', '4-year cost then', '$300/mo grows to', 'Covered', 'Extra per month'], AGE)
# full monthly from birth, 18 years, nothing saved
FULL = []
for lab, c in [('Public 2-year (NCES 2023-24 average)', 12429), ('Public 4-year (NCES 2023-24 average)', 23176),
               ('Middle option', 30000), ('Private nonprofit 4-year (NCES 2023-24 average)', 54618)]:
    p = plan(c, 18, 4, 0, 0, 6)
    half = plan(c, 18, 4, 0, 0, 6)['need'] / 2
    FULL.append([lab, d0(c), d0(p['cost']), d0(p['need']), d0(half)])
FULLT = table(['School type', 'Cost per year used', '4-year cost in 18 years', 'Monthly for 100%', 'Monthly for 50%'], FULL)
# inflation sensitivity, default case
INF = [[f'{x:g}%', d0(plan(30000, 12, x, 5000, 300, 6)['cost']), pc(plan(30000, 12, x, 5000, 300, 6)['cov']),
        d0(plan(30000, 12, x, 5000, 300, 6)['need'])] for x in [2.5, 3, 3.7, 4, 5]]
INFT = table(['Cost inflation', '4-year cost', 'Covered', 'Extra per month'], INF)
RET = [[f'{x:g}%', d0(plan(30000, 12, 4, 5000, 300, x)['bal']), pc(plan(30000, 12, 4, 5000, 300, x)['cov']),
        d0(plan(30000, 12, 4, 5000, 300, x)['need'])] for x in [0, 3, 5, 6, 8]]
RETT = table(['Yearly return', 'Balance at college', 'Covered', 'Extra per month'], RET)
# grandparent gifts, newborn, $30,000 school
G19 = plan(30000, 18, 4, 19000, 0, 6)
G95 = plan(30000, 18, 4, 95000, 0, 6)
# start early vs late: $200/mo from birth vs $400/mo from age 9 (both $0 saved)
E1 = plan(30000, 18, 4, 0, 200, 6); E2 = plan(30000, 9, 4, 0, 400, 6)
# zero return case
Z = plan(30000, 12, 4, 5000, 300, 0)
# non-qualified withdrawal example from default balance
EARN = DEF['bal'] - PUT
SH = EARN / DEF['bal']
NQ = 10000 * SH
# NCES growth
g_pub = (23176 / 18100) ** (1 / 10) - 1
g_prv = (54618 / 40795) ** (1 / 10) - 1
g_1y = 23176 / 22389 - 1
# K-12 + college: $20,000 limit
ROTH = 35000

NCEST = table(['School type (2023-24 average)', 'Tuition and fees', 'Dorm room', 'Board (meals)', 'Total per year'],
              [['Public 4-year (in-district tuition)', '$9,872', '$7,515', '$5,789', '<b>$23,176</b>'],
               ['Private nonprofit 4-year', '$39,408', '$8,599', '$6,612', '<b>$54,618</b>'],
               ['Public 2-year', '$3,670', '$4,757', '$4,003', '$12,429'],
               ['All degree-granting schools', '$14,966', '$7,709', '$5,951', '$28,627']])

RULES = table(['Rule', '2026 figure', 'Where it comes from'],
              [['K-12 tuition and school costs paid from a 529', '<b>$20,000</b> a year per student (was $10,000 through 2025)', 'IRS Topic 313'],
               ['Federal deduction for putting money in', 'None', 'IRS Pub 970'],
               ['Gift tax annual exclusion (per giver, per child)', '$19,000 in 2026, $20,000 in 2027', 'IRS gift tax FAQ'],
               ['5-year "superfunding" election', 'Up to 5 × $19,000 = $95,000 in one year', 'Form 709 instructions'],
               ['529 to Roth IRA rollover', '<b>$35,000</b> lifetime, within the yearly IRA limit ($7,500 in 2026)', 'IRS Topic 313, IR-2025-111'],
               ['Student loan payments', '$10,000 lifetime per person', 'IRS Topic 313'],
               ['Non-qualified withdrawal', 'Earnings part taxed as income + 10% extra tax', 'IRS Pub 970']])

SUM = (f'<b>Short answer:</b> to cover four years at a school that costs $30,000 a year today, with 4% yearly price growth and a 6% return, '
       f'a family that starts with $5,000 and saves $300 a month for 12 years reaches about <b>{d0(DEF["bal"])}</b> — {pc(DEF["cov"])} of the '
       f'{d0(DEF["cost"])} bill. Another {d0(DEF["need"])} a month would close the gap. In 2026 a 529 can also pay up to <b>$20,000</b> a year of K-12 costs, '
       f'and up to $35,000 can later move to the student\'s Roth IRA.')
BOX = '<p class="hl-ans" style="background:#F3F8FF;border:1px solid #D6E6FD;border-radius:12px;padding:12px 14px;margin:0 0 14px;line-height:1.6">' + SUM + '</p>'

form = '''<form class="card" id="form" onsubmit="return false"><h2>Your numbers</h2><style>.money::before{content:"$"}</style><label class="f"><span>Yearly college cost today (tuition, room, board)</span><div class="money"><input id="c" inputmode="decimal" value="30,000"></div><small>2023-24 averages (NCES): public 4-year $23,176, private nonprofit 4-year $54,618.</small></label><label class="f"><span>Years until college</span><input id="y" inputmode="decimal" value="12"></label><label class="f"><span>College cost inflation (%)</span><input id="inf" inputmode="decimal" value="4"><small>BLS: college tuition and fees rose 3.7% in the year to November 2026.</small></label><label class="f"><span>Current 529 balance</span><div class="money"><input id="b" inputmode="decimal" value="5,000"></div></label><label class="f"><span>Monthly contribution</span><div class="money"><input id="m" inputmode="decimal" value="300"></div></label><label class="f"><span>Return (%)</span><input id="r" inputmode="decimal" value="6"><small>Your guess for the yearly return after fees. Not guaranteed.</small></label></form>'''

calc = '''function calc(){const c=num('c'),y=Math.max(0,num('y')),inf=num('inf')/100,r=num('r')/100,m=num('m'),n=Math.round(y*12);let cost=0;for(let k=0;k<4;k++)cost+=c*Math.pow(1+inf,y+k);
 const b0=num('b');let b=b0;for(let j=0;j<n;j++)b=b*(1+r/12)+m;const gap=cost-b,i=r/12;
 let need=0;if(gap>0)need=n<=0?gap:(i===0?gap/n:gap*i/(Math.pow(1+i,n)-1));const cov=cost>0?Math.min(1,b/cost):1,put=b0+m*n;
 return big('Projected 529 balance',usd(b,0),'4-year cost '+usd(cost,0))+kv([['First-year cost at enrollment',usd(c*Math.pow(1+inf,y),0)],['4-year cost at enrollment',usd(cost,0)],['You put in',usd(put,0)],['Growth',usd(b-put,0)],['Projected savings',usd(b,0)],['Covered',pc(cov,0),'t'],[n<=0?'Still needed now':'Extra monthly to cover 100%',usd(need,0)]])}
'''

art = f'''<h2 id="short">The 2026 rules in one table</h2>
<p>A 529 plan is a state-run investment account for school costs. You put in money you already paid tax on. It grows, and if you take it out for qualified education costs, the growth is free of federal income tax. "Qualified" just means the IRS accepts it as a school cost — tuition, required fees, books and, for most college students, room and board.</p>
{RULES}
<p>The big change for 2026 is K-12. Before, a 529 could pay only K-12 tuition, up to $10,000 a year. A 2025 federal law raised the cap to $20,000 a year from 2026 and widened the list: books, curriculum materials, outside tutoring, test fees like the SAT, ACT and AP, dual enrollment fees and therapies for students with disabilities now count too. The $20,000 is per student, added up across every 529 that names that child.</p>

<h2 id="costs">What college costs right now</h2>
<p>The best official price data comes from the National Center for Education Statistics (NCES), which collects it from every college that takes federal aid. Its newest full table covers the 2023-24 school year. These are average charges for one full-time undergraduate for one year, before grants.</p>
{NCEST}
<p>Two notes before you type a number into the calculator. Public tuition here is the in-district price; out-of-state students pay more. And the room and board columns only count students who live on campus. A student living at home has a much smaller bill.</p>
<p>How fast do prices climb? From 2013-14 to 2023-24 the public 4-year total went from $18,100 to $23,176. That is about {g_pub * 100:.1f}% a year. Private nonprofit 4-year went from $40,795 to $54,618, about {g_prv * 100:.1f}% a year. The most recent year in the table rose {g_1y * 100:.1f}% for public 4-year schools. The Bureau of Labor Statistics price index for college tuition and fees was up <b>3.7%</b> in the twelve months to November 2026.</p>
<p>So the calculator's default of 4% is a little above the long-run pace. That is on purpose. If prices grow slower, you end up with money left over, which is a better problem than a shortfall. If you want a middle guess, 3% to 3.5% fits the official data.</p>

<h2 id="how">How the math works, with the default numbers</h2>
<p>The default family has a child 12 years from college, a school that costs $30,000 a year today, $5,000 already saved and $300 going in each month. The plan earns 6% a year.</p>
<p><b>Step 1: the bill.</b> The first year of college is 12 years away, so its price is $30,000 × 1.04<sup>12</sup> = {d0(DEF['first'])}. The second year is one more year out (1.04<sup>13</sup>), and so on. Add the four years and you get {d0(DEF['cost'])}.</p>
<p><b>Step 2: the savings.</b> Each month the balance earns 6% ÷ 12 = 0.5%, then the $300 is added. After 144 months the account holds {d0(DEF['bal'])}. You put in {d0(PUT)}; the other {d0(DEF['bal'] - PUT)} is growth.</p>
<p><b>Step 3: the gap.</b> {d0(DEF['cost'])} − {d0(DEF['bal'])} leaves {d0(DEF['cost'] - DEF['bal'])} uncovered. The calculator asks: what extra monthly amount, growing at the same 0.5% a month for 144 months, adds up to exactly that? The answer is {d0(DEF['need'])}.</p>
<p>In formula form: extra = gap × i ÷ ((1 + i)<sup>n</sup> − 1), where i is the monthly return and n the number of months. If you set the return to 0%, the formula would divide zero by zero, so the page then just splits the gap over the months: {d0(Z['need'])} a month in this case.</p>
<p>One simplification to know about. The calculator compares all four years of cost against the balance on the first day of college. In real life, the money for years two to four keeps earning while your child is in school, so the true gap is a bit smaller. Treat the result as a safe upper estimate.</p>

<h2 id="examples">Examples by child's age</h2>
<p>Same $30,000-a-year school, 4% price growth, 6% return, nothing saved yet and $300 a month from now on. College starts at 18.</p>
<div id="ex-table">{AGET}</div>
<p>The pattern is plain: $300 a month started at birth covers far more than the same $300 started at age 10, because the early money has more than twice as long to grow. Starting at 14 still helps, but at that point most of the bill has to come from income, aid or loans.</p>

<h3>What full coverage takes from birth</h3>
<p>Here nothing is saved yet, 18 years to go, 4% price growth and 6% return. "Monthly for 50%" is half the full amount, for parents who plan to cover the rest from income while the student is in school.</p>
{FULLT}
<p>Most families don't aim for 100%. Grants, scholarships, work and a modest federal student loan all play a part. Picking a target — say half of a public in-state school — and then raising it with each pay rise is more realistic than freezing at a number you can't keep up.</p>

<h2 id="whatif">What changes if…</h2>
<h3>…prices grow faster or slower?</h3>
<p>Default family, only the inflation input changed:</p>
{INFT}
<p>Each extra point of inflation pushes the 4-year bill up by tens of thousands of dollars over 12 years. That is why the inflation guess matters more than most people expect.</p>
<h3>…the return is different?</h3>
<p>Default family, only the return changed. A 0% row shows what happens if the money just sits in cash.</p>
{RETT}
<p>Many plans offer "age-based" portfolios that hold more stocks when the child is young and shift to bonds and cash near college. That lowers the return in the last few years, so a long-run 6% guess is reasonable for a young child but optimistic for a teenager.</p>
<h3>…a grandparent gives a lump sum?</h3>
<p>One giver can put up to $19,000 into a child's 529 in 2026 without using any of their lifetime gift tax exemption. A gift of {d0(19000)} at birth, with no monthly saving, grows to about {d0(G19['bal'])} by 18 at 6% — {pc(G19['cov'])} of the {d0(G19['cost'])} four-year bill for the $30,000 school.</p>
<p>A 529 also has a special rule often called "superfunding". The giver can put in up to five years of exclusions at once — $95,000 in 2026 — and elect on Form 709 to spread it evenly over five years. A $95,000 gift at birth grows to about {d0(G95['bal'])}, more than the whole {d0(G95['cost'])} projected bill. The catch: the exclusion for that child is used up for those five years, so any other gift from the same person to that child in that time counts on top and may need a gift tax return.</p>
<h3>…you start late but save more?</h3>
<p>$200 a month from birth reaches {d0(E1['bal'])}. Waiting until age 9 and then saving $400 a month reaches {d0(E2['bal'])}. Both cost you $43,200 in total deposits. The early saver ends with {d0(E1['bal'] - E2['bal'])} more, simply from time.</p>

<h2 id="qualified">What a 529 can pay for</h2>
<p>For college, trade school or any school that can take federal student aid:</p>
<ul>
<li>tuition and required fees, books, supplies and equipment;</li>
<li>a computer, software and internet service used mainly by the student while enrolled;</li>
<li>room and board, but only if the student is enrolled at least half-time, and only up to the school's own room and board allowance (or the actual charge for school-owned housing, if higher);</li>
<li>special-needs services, registered apprenticeship costs, and certain postsecondary credential programs;</li>
<li>up to $10,000 lifetime of student loan payments for the beneficiary, plus up to $10,000 for each sibling.</li>
</ul>
<p>For K-12, up to $20,000 a year in 2026: tuition at a private, public or religious school, curriculum materials, books, outside tutoring, test fees, dual enrollment and therapies for students with disabilities.</p>
<p>Off-campus rent and food count too, but only up to the school's allowance, so ask the financial aid office for that number before you sign a lease. Anything above it is a non-qualified withdrawal.</p>

<h2 id="withdraw">Taking money out the wrong way</h2>
<p>If you withdraw money and don't spend it on qualified costs, only the earnings part is taxed, not your own contributions. The earnings share is worked out in proportion, from box 2 of Form 1099-Q. On top of regular income tax, that earnings part gets a 10% additional tax.</p>
<p>Take the default family at the start of college: {d0(DEF['bal'])} in the account, {d0(PUT)} of it contributions. Earnings are {pc(SH)} of the balance. A $10,000 non-qualified withdrawal then has about {d0(NQ)} of earnings, so the 10% extra tax is about {d0(NQ * 0.1)}, plus income tax on {d0(NQ)} at your own rate.</p>
<p>The 10% part is waived if the student dies or becomes disabled, and for withdrawals up to the amount of a tax-free scholarship. Income tax on the earnings still applies in the scholarship case.</p>
<p>Two other moves avoid tax entirely. You can change the beneficiary to another family member — a sibling, cousin, parent or even yourself — with no income tax. And you can roll the money into another 529 within 60 days, once in any 12-month period for the same beneficiary.</p>

<h2 id="roth">Leftover money: the 529-to-Roth IRA rollover</h2>
<p>Since 2024, unused 529 money can move to the beneficiary's own Roth IRA. The rules are strict:</p>
<ul>
<li>the 529 must have been open for at least 15 years;</li>
<li>money put in during the last 5 years (and its earnings) can't move;</li>
<li>it must go directly from the plan to the Roth IRA, trustee to trustee;</li>
<li>each year's move counts toward the normal IRA limit — $7,500 in 2026 for someone under 50;</li>
<li>the lifetime total is <b>$35,000</b>.</li>
</ul>
<p>At $7,500 a year, moving the full $35,000 takes five years: four years of $7,500 and a fifth of $5,000. If the student also puts their own money into an IRA that year, the room for the rollover shrinks. A simple tip: open the 529 early, even with a small amount, so the 15-year clock starts.</p>

<h2 id="credits">529s and the education tax credits</h2>
<p>You can use a 529 and claim the American opportunity or lifetime learning credit in the same year, just not for the same dollars. A common plan is to pay part of the tuition from savings or income so it can be claimed for the credit, and use the 529 for the rest and for room and board. Keep receipts and the school's Form 1098-T with your tax papers.</p>
<p>There is no federal deduction for 529 contributions. Many states give a deduction or credit on the state return, usually only for their own state's plan, so check your state's plan site before choosing an out-of-state plan.</p>

<h2 id="tips">Plain tips</h2>
<p>Set the monthly amount as an automatic transfer on payday. Raise it a little each year. If grandparents want to help, a contribution to the 529 goes further at age 2 than at 16. And re-run this calculator every year with the real balance — it takes a minute and keeps the plan honest.</p>
'''

FAQ = [
    ('How much should I save monthly for college?',
     f'For a $30,000-a-year school 12 years away (4% price growth), $5,000 saved plus $300 a month at 6% reaches {d0(DEF["bal"])}, about {pc(DEF["cov"])} of the {d0(DEF["cost"])} four-year bill. About {d0(DEF["need"])} more per month would cover 100%.'),
    ('What is the 529 K-12 limit for 2026?',
     '$20,000 a year per student across all 529 accounts for that child. It was $10,000 through 2025. Besides tuition it now covers books, curriculum materials, outside tutoring, test fees, dual enrollment and therapies for students with disabilities.'),
    ('How much can I put in a 529 in 2026 without gift tax?',
     '$19,000 per giver per child in 2026 ($20,000 in 2027). With the 5-year election on Form 709 you can put in up to $95,000 at once in 2026 and spread it over five years.'),
    ('How much can I roll from a 529 into a Roth IRA?',
     'Up to $35,000 over the beneficiary\'s lifetime, no more than the yearly IRA limit ($7,500 in 2026), from a 529 open at least 15 years, and not from contributions made in the last 5 years.'),
    ('What does a year of college cost?',
     'NCES figures for 2023-24: public 4-year about $23,176 a year for tuition, fees, room and board (in-district tuition), private nonprofit 4-year about $54,618, public 2-year about $12,429.'),
    ('What inflation rate should I use for college costs?',
     f'Public 4-year prices grew about {g_pub * 100:.1f}% a year from 2013-14 to 2023-24 (NCES), and the BLS college tuition index rose 3.7% in the year to November 2026. 3% to 4% is a sensible range; 4% is the cautious default here.'),
    ('Can a 529 pay for off-campus housing?',
     'Yes, if the student is enrolled at least half-time, up to the room and board allowance in the school\'s cost of attendance. Ask the financial aid office for that figure.'),
    ('What happens if my child does not go to college?',
     'You can change the beneficiary to another family member with no tax, keep the money for later study or trade school, move up to $35,000 to the child\'s Roth IRA under the rollover rules, or withdraw it. A non-qualified withdrawal taxes only the earnings part, plus a 10% additional tax.'),
    ('Are 529 contributions tax deductible?',
     'Not on the federal return. Many states give a deduction or credit on the state return, usually for their own plan; rules differ by state.'),
    ('Does the calculator count growth during college?',
     'No. It compares the full four-year cost with the balance on the first day of college, so the extra monthly amount is a safe upper estimate. Money left in the plan during college keeps earning, which lowers the real gap a bit.'),
]

art += '<h2 id="faq" style="margin-top:22px">FAQ</h2>' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + f'''
<p class="note">Sources (checked {CHK}): <a href="https://www.irs.gov/taxtopics/tc313" rel="nofollow">IRS Topic no. 313, Qualified tuition programs</a>; <a href="https://www.irs.gov/pub/irs-pdf/p970.pdf" rel="nofollow">IRS Publication 970 (2025), chapter 7</a>; <a href="https://www.irs.gov/businesses/small-businesses-self-employed/frequently-asked-questions-on-gift-taxes" rel="nofollow">IRS gift tax FAQ (annual exclusion)</a>; <a href="https://www.irs.gov/instructions/i709" rel="nofollow">IRS Instructions for Form 709 (5-year election)</a>; <a href="https://www.irs.gov/newsroom/401k-limit-increases-to-24500-for-2026-ira-limit-increases-to-7500" rel="nofollow">IRS IR-2025-111 (2026 IRA limit)</a>; <a href="https://nces.ed.gov/programs/digest/d24/tables/dt24_330.10.asp" rel="nofollow">NCES Digest table 330.10</a>; <a href="https://www.bls.gov/news.release/cpi.t02.htm" rel="nofollow">BLS CPI table 2, November 2026</a>. Examples use this calculator's formula. Estimates only — not tax or investment advice.</p>'''

TITLE = '529 Plan Calculator 2026 – How Much to Save for College'
DESC = f'Project 4-year college costs with inflation and the monthly 529 saving needed. 2026 rules: $20,000 K-12 limit, $19,000 gift exclusion, $35,000 Roth rollover.'

if __name__ == '__main__':
    print(DEF, PUT, AGE, FULL, INF, RET, G19, G95, E1['bal'], E2['bal'], Z, SH, NQ, g_pub, g_prv, g_1y, sep='\n')
    out = build(P, TITLE, DESC, BOX + art, FAQ, form=form, calc=calc)
    add_top(out, [('By', 'Hong Life Calculators'), ('Checked', CHK), ('Sources', 'IRS, NCES, BLS')],
            [('form', 'Calculator'), ('short', '2026 rules'), ('costs', 'College costs now'), ('how', 'How the math works'),
             ('examples', 'Examples by age'), ('whatif', 'What changes if…'), ('qualified', 'What a 529 pays for'),
             ('withdraw', 'Non-qualified withdrawals'), ('roth', '529 to Roth IRA'), ('credits', 'Tax credits'), ('faq', 'FAQ')],
            'On this page', ('#ex-table', 'en'))
    print(out)
