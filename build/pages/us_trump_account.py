"""US – Trump account calculator (enriched 2026-12-17). US English, USD.

Page formula (re-implemented below as proj()):
  seed = $1,000 if birth year 2025–2028, else 0; employer e' = min(e, 2,500); yearly total = min(5,000, family + e');
  family part = total − e'. For each year of the child's life i = 0..n−1 (calendar year by+i):
  the seed is added at the start of the first year that is 2026 or later; balance grows by (1 + r);
  a contribution is added at the end of the year only if the year is 2026 or later AND i <= 17
  (growth period ends Dec 31 of the year before the child turns 18). Contribution limits kept flat at $5,000/$2,500
  (indexing starts after 2027 and no indexed figure has been published yet).

Bugs fixed vs original (ids by, c, e, r, age kept):
- Employer money was added ON TOP of the $5,000 family limit (c capped at 5,000 and e at 2,500 separately, so up to
  $7,500/yr). Law and IRS: section 128 employer contributions count inside the one $5,000 limit. Now capped together.
- Contributions were added every year up to the "value at age", even for years before July 4, 2026 (child born 2025)
  and years after the growth period (age 18+, when it becomes a traditional IRA). Now only 2026+ and before age 18.
- Older children (born before 2025) were projected as if contributions started at birth. Now they start in 2026.
- Seed for a 2025 baby was assumed to grow from 2025; it now goes in from 2026 (deposits not before July 4, 2026).
The calc is inline in this page only (grep of /tmp/hl_orig for "federal seed"/"trump account": no other page has a
Trump account calc; /us/index.html only links here). No patch script needed.

Official sources checked 17 December 2026:
- IRS, Instructions for Form 4547 (Rev. Dec 2025) https://www.irs.gov/instructions/i4547 : pilot eligibility (born after
  Dec 31, 2024 and before Jan 1, 2029, US citizen, valid SSN, qualifying child); account eligibility (under 18 at end of
  election year, SSN); no contributions before July 4, 2026; $5,000 limit incl. section 128, COLA after 2027; employer
  $2,500, COLA after 2027; pilot/qualified general/rollover not counted; no basis for pilot, qualified general and s.128
  contributions; eligible investments = mutual funds/ETFs tracking index of primarily US companies; growth period ends
  Dec 31 of year before 18 (born Oct 1, 2025 -> Dec 31, 2042); distributions during growth period limited to rollovers,
  ABLE rollover at 17, excess contributions, death; from Jan 1 of year child turns 18, traditional IRA rules incl.
  10% additional tax (s.72(t)); contributions not deductible.
- IRS, Notice 2025-68 in IRB 2025-52 https://www.irs.gov/irb/2025-52_IRB : s.128 contributions excluded from employee
  income and inside the aggregate $5,000; leverage; money market/cash not eligible except briefly; default investment;
  Treasury picks initial trustee.
- 26 U.S.C. 530A (uscode.house.gov) https://uscode.house.gov/us/usc/t26/s530A/ : $5,000, COLA after 2027 with 2026 base,
  rounded down to $100; fees not more than 0.1%; no leverage; S&P 500 or primarily US equity index, no sector indexes;
  no contribution before 12 months after enactment (July 4, 2025).
- IRS, Trump Accounts page (updated Oct 21, 2026) https://www.irs.gov/trumpaccounts : auto-enrolment from Oct 1, 2026;
  pilot must still be elected; Form 4547 via app, website or IRS Individual Account; phone 866-USA-4547.
- IRS IR-2026-42 (Mar 31, 2026): 4 million children signed up, 1 million pilot elections.
- IRS IR-2026-80 (Jun 29, 2026): Rev. Proc. 2026-25 gift tax reporting safe harbor for individual donors.
- Treasury press release sb0602 (Aug 11, 2026) https://home.treasury.gov/news/press-releases/sb0602 : employers up to
  $2,500 tax-free for employees' dependents; over 50 companies committed.
- trumpaccounts.gov (Nov 24, 2026): friends-and-family contributions passed $1 billion from 3 million contributors.
- Federal Register 2026-17123 (Aug 21, 2026) proposed regs 1.530A-3 on eligible investments: 0.1% covers fund fees
  incl. sales loads; ESG and actively managed funds excluded; trustee fees separate.
- IRS Topic 557 (updated Nov 19, 2026) https://www.irs.gov/taxtopics/tc557 : 10% additional tax before 59½; first home
  up to $10,000, birth/adoption up to $5,000, higher education exception.
Left out (not on an official page today): Dell pledge and other philanthropic per-child amounts, FICA/payroll treatment
of employer contributions, the indexed limit for 2028, the default fund chosen by the initial trustee, trustee fees,
exact pilot deposit dates.
"""
import sys
sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
import math

P = '/us/trump-account-calculator.html'
CHK = 'December 17, 2026'


def usd(x):
    return ('−' if x < 0 else '') + '${:,.0f}'.format(abs(math.floor(x + 0.5)))


def proj(by, c, e, r_pct, n):
    seed = 1000 if 2025 <= by <= 2028 else 0
    e = min(2500, max(0, e))
    c = max(0, c)
    tot = min(5000, c + e)
    fam = tot - e
    r = r_pct / 100
    n = int(max(0, min(80, n)))
    b, added, yrs = 0.0, False, 0
    for i in range(n):
        y = by + i
        if seed and not added and y >= 2026:
            b += seed
            added = True
        b *= 1 + r
        if y >= 2026 and i <= 17:
            b += tot
            yrs += 1
    if seed and not added:
        b += seed
    return dict(b=b, seed=seed, fam=fam * yrs, emp=e * yrs, yrs=yrs, g=b - seed - tot * yrs, cut=c + e > 5000)


A = proj(2026, 1000, 0, 7, 18)      # default
S4 = proj(2026, 0, 0, 4, 18)        # seed only
S7 = proj(2026, 0, 0, 7, 18)
S10 = proj(2026, 0, 0, 10, 18)
MX = proj(2026, 5000, 0, 7, 18)     # maximum
EM = proj(2026, 2500, 2500, 7, 18)  # employer + family
OV = proj(2026, 5000, 2500, 7, 18)  # over the cap -> same as MX
B25 = proj(2025, 1000, 0, 7, 18)    # born 2025: 17 contributions
OLD = proj(2019, 2000, 0, 7, 18)    # born 2019: no seed, 2026-2036
M50 = proj(2026, 600, 0, 7, 18)     # $50 a month
A30 = proj(2026, 1000, 0, 7, 30)    # left alone to 30
A4 = proj(2026, 1000, 0, 4, 18)
A10 = proj(2026, 1000, 0, 10, 18)
assert A['yrs'] == 18 and B25['yrs'] == 17 and OLD['yrs'] == 11 and OLD['seed'] == 0
assert abs(OV['b'] - MX['b']) < 1e-6 and OV['fam'] == 2500 * 18 and OV['emp'] == 2500 * 18
assert round(S7['b']) == round(1000 * 1.07 ** 18)

form = '''<form class="card" id="form" onsubmit="return false"><h2>Your numbers</h2><style>.money::before{content:"$"}</style><label class="f"><span>Child’s birth year</span><input id="by" inputmode="decimal" value="2026"><small>Born 2025–2028 (US citizen with an SSN) gets the $1,000 federal deposit. Older children can have an account too, without it.</small></label><label class="f"><span>Family contributions per year</span><div class="money"><input id="c" inputmode="decimal" value="1,000"></div><small>Parents, grandparents, friends. Counted from 2026 until the year before the child turns 18.</small></label><label class="f"><span>Employer contribution per year (max $2,500)</span><div class="money"><input id="e" inputmode="decimal" value="0"></div><small>Family + employer together can’t go over $5,000 a year.</small></label><label class="f"><span>Assumed yearly return (%)</span><input id="r" inputmode="decimal" value="7"><small>An assumption, not a promise. Stock index funds can fall in some years.</small></label><label class="f"><span>Show value at age</span><input id="age" inputmode="decimal" value="18"></label></form>'''

calc = r'''function calc(){const by=Math.round(num('by')),seed=by>=2025&&by<=2028?1000:0,e=Math.min(2500,Math.max(0,num('e'))),c0=Math.max(0,num('c')),tot=Math.min(5000,c0+e),c=tot-e,r=num('r')/100,n=Math.floor(Math.max(0,Math.min(80,num('age'))));
 let b=0,added=false,yrs=0;for(let i=0;i<n;i++){const y=by+i;if(seed&&!added&&y>=2026){b+=seed;added=true}b=b*(1+r);if(y>=2026&&i<=17){b+=tot;yrs++}}if(seed&&!added)b+=seed;
 const rows=[['Federal $1,000 deposit',usd(seed,0)],['Family contributions ('+yrs+(yrs===1?' year':' years')+' × '+usd(c,0)+')',usd(c*yrs,0)],['Employer ('+yrs+' × '+usd(e,0)+')',usd(e*yrs,0)],['Money put in',usd(seed+tot*yrs,0)],['Growth (assumed '+pc(r,1)+' a year)',usd(b-seed-tot*yrs,0),'pos']];
 const notes=[];if(c0+e>5000)notes.push('Family money was cut to '+usd(c,0)+' a year: family + employer can’t pass $5,000.');if(n>18)notes.push('From the year the child turns 18 it is treated like a traditional IRA; the calculator adds no new money after that.');if(by<2025&&yrs>0)notes.push('No $1,000 deposit for children born before 2025. Contributions start in 2026.');if(by+17<2026)notes.push('This child turns 18 before 2027, so no Trump account contributions are possible.');
 return big('Balance at age '+n,usd(b,0),seed?'Includes the $1,000 federal deposit':'No $1,000 federal deposit (born outside 2025–2028)')+kv(rows)+(notes.length?'<p class="note">'+notes.join(' ')+'</p>':'')}'''

ret_rows = [[f'{r}%', usd(proj(2026, 0, 0, r, 18)['b']), usd(proj(2026, 1000, 0, r, 18)['b']), usd(proj(2026, 2500, 0, r, 18)['b']), usd(proj(2026, 5000, 0, r, 18)['b'])] for r in (4, 6, 7, 8, 10)]

ex_rows = [
    ['Seed only, nobody adds money', '2026', '$0', usd(S7['seed']), usd(S7['b'])],
    ['$50 a month from family', '2026', '$600 × 18', usd(M50['seed'] + 600 * 18), usd(M50['b'])],
    ['$1,000 a year (calculator default)', '2026', '$1,000 × 18', usd(A['seed'] + 1000 * 18), usd(A['b'])],
    ['Born in 2025, $1,000 a year', '2025', '$1,000 × 17', usd(B25['seed'] + 1000 * 17), usd(B25['b'])],
    ['$2,500 family + $2,500 employer', '2026', '$5,000 × 18', usd(EM['seed'] + 5000 * 18), usd(EM['b'])],
    ['Family maxes out at $5,000', '2026', '$5,000 × 18', usd(MX['seed'] + 5000 * 18), usd(MX['b'])],
    ['Born 2019, $2,000 a year from 2026', '2019', '$2,000 × 11', usd(2000 * 11), usd(OLD['b'])],
]

art = f'''
<h2 id="basics">What a Trump account is</h2>
<p>A Trump account is a savings account for a child, created by the 2025 tax law Congress passed on July 4, 2025 (Public Law 119-21, the "One Big Beautiful Bill Act", which the IRS now calls the Working Families Tax Cuts). The rules sit in section 530A of the tax code. Think of it as an IRA, an individual retirement account, opened in the child’s name while they are still a kid.</p>
<p>Three kinds of money can go in. The federal government puts in <b>$1,000</b> once, for babies born from January 1, 2025 through December 31, 2028. Family and friends can add up to $5,000 a year. And a parent’s employer can chip in up to $2,500 a year, but that sits inside the same $5,000, not on top of it.</p>
<p>The money can only be invested in low-cost stock index funds that follow the US market, such as an S&P 500 fund. An index fund is a fund that just copies a list of companies instead of a manager picking stocks. Nobody can take money out before the child turns 18, apart from a few narrow cases. From then on, the account works like a traditional IRA.</p>

<h2 id="numbers">The 2026 rules in one table</h2>
{table(['Rule', '2026 figure', 'What it means'], [
    ['Federal pilot deposit', '$1,000, one time', 'Born Jan 1, 2025 – Dec 31, 2028, US citizen, valid SSN. Parent must elect it on Form 4547.'],
    ['Who can have an account', 'Under 18 at the end of the year it’s set up', 'Needs a Social Security number. No income test.'],
    ['First day money can go in', 'July 4, 2026', 'Nothing could be deposited before that date, the $1,000 included.'],
    ['Yearly limit (family, friends, employer)', '$5,000', 'Indexed for inflation after 2027, rounded down to the nearest $100.'],
    ['Employer part', 'Up to $2,500', 'Not taxed to the parent. Counts inside the $5,000.'],
    ['Not counted in the $5,000', 'Federal $1,000, state/charity money, rollovers', 'These come on top of the yearly limit.'],
    ['Investments', 'US stock index funds', 'Fees and expenses no more than 0.1% a year, no leverage, no sector funds.'],
    ['Last year for contributions', 'Year before the child turns 18', 'Born 2026: the last year is 2043.'],
    ['After that', 'Traditional IRA rules', 'Withdrawals taxed as income; 10% extra tax before 59½ unless an exception applies.'],
])}
<p>The $1,000 deposit doesn’t come by itself. Since October 1, 2026, Treasury has opened accounts automatically for eligible children, but a parent still has to elect the pilot money. You do that with IRS Form 4547, either filed with your tax return, through the Trump Accounts app, on trumpaccounts.gov or in your IRS online account. The IRS help line for the program is 866-USA-4547.</p>

<h2 id="returns">What $1,000 can grow into by 18</h2>
<p>Everything below is calculated with this page’s formula. The return is an assumption. A US stock index fund has had good and bad decades, and nobody knows the next 18 years. That’s why the table shows five rates side by side, instead of one hopeful number.</p>
<div id="ex-table">{table(['Assumed return', 'Seed only', 'Seed + $1,000/yr', 'Seed + $2,500/yr', 'Seed + $5,000/yr'], ret_rows)}</div>
<p class="note">Child born in 2026. The $1,000 goes in during 2026, contributions are added at the end of each year from 2026 to 2043 (18 years), value at age 18. The $5,000 limit is kept flat; once it rises with inflation after 2027, the maximum column would end a little higher.</p>
<p>Look at the first column. Left alone, the federal $1,000 turns into about {usd(S4['b'])} at 4% and {usd(S10['b'])} at 10%. Nice, but not life-changing. The money that families add matters far more than the seed. At 7%, putting in $1,000 a year takes the balance to {usd(A['b'])}, about {round(A['b'] / S7['b'])} times the seed-only result.</p>

<h2 id="examples">Seven families, worked out</h2>
{table(['Situation', 'Born', 'Yearly money', 'Total put in', 'Balance at 18 (7%)'], ex_rows)}

<h3>The baby who only gets the $1,000</h3>
<p>Plenty of parents will claim the deposit and forget the account. That’s fine. At an assumed 7% a year, {usd(1000)} becomes about <b>{usd(S7['b'])}</b> by age 18. If the market only manages 4%, it’s {usd(S4['b'])}. Either way, it costs the family nothing except filling in Form 4547.</p>

<h3>$50 a month</h3>
<p>Grandparents setting up a $50 monthly transfer put in $600 a year, or $10,800 over 18 years. With the seed and a 7% return, the account reaches about <b>{usd(M50['b'])}</b>. Of that, about {usd(M50['g'])} is growth. Monthly money actually grows a bit more than the calculator shows, because it goes in earlier in the year; the calculator adds each year’s money at the end of the year, which keeps it on the cautious side.</p>

<h3>A baby born in 2025 loses a year</h3>
<p>No contributions could go in before July 4, 2026. So a child born in 2025 has only 17 years of contributions, 2026 through 2042, not 18. With $1,000 a year at 7%, that gives about {usd(B25['b'])} at 18, against {usd(A['b'])} for a 2026 baby with the same plan. The calculator handles this for you when you type 2025 as the birth year.</p>

<h3>When the employer helps</h3>
<p>Say a parent’s employer offers $2,500 a year and the family adds another $2,500. That’s $5,000 in total, the full limit. After 18 years at 7%, the balance is about <b>{usd(EM['b'])}</b>. Of the {usd(5000 * 18)} put in, half came from the employer. If the family tries to add a full $5,000 on top of the employer’s $2,500, the extra $2,500 isn’t allowed. Type both in and the calculator trims the family amount for you, ending at the same {usd(OV['b'])}.</p>

<h3>An older child with no seed</h3>
<p>A child born in 2019 can still get an account, just without the $1,000. Contributions run from 2026 until the end of 2036, the year before they turn 18. That’s 11 years. With $2,000 a year at 7%, the account holds about {usd(OLD['b'])} at 18. Older kids have fewer years, so the same yearly amount buys much less growth. If you have two children, money in the younger one’s account works for longer.</p>

<h3>What if nobody touches it until 30?</h3>
<p>Contributions stop at 17, but the money keeps growing. A 2026 baby with $1,000 a year, left invested at 7% until age 30, ends with about <b>{usd(A30['b'])}</b>. Set the "value at age" box to 30 to see it. That’s dollars of 2056, though, and prices will have risen a lot by then. After 18 the account follows traditional IRA rules, and the calculator adds no new money past that point.</p>

<h2 id="employer">Employer contributions and tax</h2>
<p>An employer can pay up to <b>$2,500</b> a year into the Trump account of an employee or the employee’s dependent child. This comes under section 128 of the tax code, and the amount isn’t included in the employee’s income. It works a lot like a dependent care benefit: the employer needs a written program that treats employees fairly and tells them about it.</p>
<p>Treasury said in August 2026 that over 50 companies had committed to make contributions. If yours is one of them, ask HR how to sign up and how much they put in. The $2,500 counts toward the child’s $5,000 limit, so if both parents’ employers contribute, the family has less room left.</p>
<p>When the child withdraws later, employer money has no "basis". Basis is the part of an account that was already taxed, so it comes out tax-free. Family money creates basis, because parents put it in from after-tax pay. The $1,000 federal deposit, employer money and money from states or charities don’t, so they are taxed when they come out, along with all the growth.</p>

<h2 id="invest">How the money is invested</h2>
<p>Until the year the child turns 18, the account can only hold "eligible investments". These are mutual funds or exchange-traded funds that track the S&P 500 or another index of mostly US companies. The fund can’t use leverage (borrowing to bet more than it has), can’t be an industry or sector fund, and can’t charge more than 0.1% a year in fees and expenses. On a $10,000 balance, that’s at most $10 a year.</p>
<p>Proposed regulations published in August 2026 also rule out actively managed funds and funds that follow ESG indexes. Cash and money market funds are only allowed for a short time while new money waits to be invested. Each trustee picks a default fund, so if you never choose, the money still goes into an eligible index fund.</p>
<p>My plain view: with only US stock index funds allowed, this is a high-risk, low-cost account. Over 18 years that has usually worked out, but a crash a year before the child turns 18 would hurt. That’s one more reason to use the 4% column, not 10%, when you make plans.</p>

<h2 id="withdraw">Getting the money out</h2>
<p>Before the year the child turns 18, almost nothing can be taken out. The exceptions are a rollover to another Trump account, a rollover into an ABLE account (an account for people with disabilities) in the year the child turns 17, removing an excess contribution, and payment after the child’s death.</p>
<p>From January 1 of the year the child turns 18, traditional IRA rules apply. Withdrawals are taxed as ordinary income, except the basis from family contributions. Taking money out before age 59½ usually adds a 10% extra tax. The IRS lists exceptions to that extra tax, including qualified higher education costs, up to $10,000 for a first home, and up to $5,000 after a birth or adoption. Leaving the money alone longer avoids all of that.</p>

<h2 id="vs529">Trump account or 529 plan?</h2>
<p>If the goal is college, a 529 plan is usually the better fit. Money in a 529 comes out tax-free when it pays for school, many states give a state tax break on contributions, and you can choose bond or age-based funds as the child gets close to college. A Trump account’s growth is taxed when it comes out, and it can only hold stock index funds while the child is young.</p>
<p>The Trump account wins on free money. The $1,000 seed and any employer contribution only go into a Trump account. A simple plan for many families: claim the seed, take any employer money, and put extra college savings into a 529.</p>

<h2 id="gifts">Gifts from grandparents and friends</h2>
<p>Anyone can contribute, not just parents. Treasury said friends-and-family contributions had passed $1 billion by late November 2026. In June 2026 the IRS published Revenue Procedure 2026-25, a safe harbor so individual donors who meet its conditions don’t need to report their Trump account contributions for gift tax. All gifts still count toward the child’s single $5,000 limit, so if three relatives each give $2,000, one of them will be turned away for part of it.</p>
'''

FAQ = [
    ('Who gets the $1,000 Trump account deposit?', 'Children born from January 1, 2025 through December 31, 2028 who are US citizens with a valid Social Security number. A parent or other authorized adult must elect it on IRS Form 4547.'),
    ('How do I claim the $1,000?', 'File Form 4547 and tick the pilot program option. You can send it with your tax return, through the Trump Accounts app, on trumpaccounts.gov or in your IRS online account. Treasury has opened accounts automatically since October 1, 2026, but you still need to make the election.'),
    ('How much can I put into a Trump account each year?', 'Up to $5,000 a year in total from family, friends and employers. The federal $1,000, money from states or charities and rollovers don’t count toward it. The limit rises with inflation after 2027.'),
    ('How much can an employer contribute?', 'Up to $2,500 a year, tax-free for the employee. It is part of the $5,000 limit, not extra.'),
    ('When could people start contributing?', 'On July 4, 2026. No money, including the $1,000 deposit, could go in before then.'),
    ('How much will a Trump account be worth at 18?', f'It depends on what goes in and how the market does. With $1,000 a year and an assumed 7% return, a child born in 2026 would have about {usd(A["b"])}. With just the $1,000 seed, about {usd(S7["b"])}. These are estimates, not promises.'),
    ('Can my child have an account if they were born before 2025?', 'Yes, if they are under 18 at the end of the year the account is set up and have a Social Security number. They just don’t get the $1,000 deposit.'),
    ('Can you take money out before 18?', 'No, except for rollovers, a rollover to an ABLE account at 17, removing excess contributions, or after the child’s death.'),
    ('Is a Trump account taxed?', 'Growth isn’t taxed while it stays in the account. From the year the child turns 18, it follows traditional IRA rules: withdrawals are taxed as income, except the family’s own after-tax contributions, and a 10% extra tax usually applies before 59½.'),
    ('What can a Trump account invest in?', 'Only mutual funds or ETFs that track the S&P 500 or another index of mostly US companies, with no leverage and fees and expenses of no more than 0.1% a year.'),
    ('Are Trump account contributions tax-deductible?', 'No. Family contributions aren’t deductible on your federal return. Employer contributions are excluded from the employee’s income instead.'),
]

art += '<h2 id="faq" style="margin-top:22px">Frequently asked questions</h2>' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + f'''
<p class="note">Sources (checked {CHK}): <a href="https://www.irs.gov/instructions/i4547" rel="nofollow">IRS – Instructions for Form 4547, Trump Account Election(s)</a>; <a href="https://www.irs.gov/trumpaccounts" rel="nofollow">IRS – Trump Accounts</a>; <a href="https://www.irs.gov/irb/2025-52_IRB" rel="nofollow">IRS – Notice 2025-68 (Internal Revenue Bulletin 2025-52)</a>; <a href="https://uscode.house.gov/us/usc/t26/s530A/" rel="nofollow">26 U.S.C. § 530A, Trump accounts</a>; <a href="https://www.congress.gov/119/plaws/publ21/PLAW-119publ21.pdf" rel="nofollow">Public Law 119-21</a>; <a href="https://www.govinfo.gov/content/pkg/FR-2026-08-21/pdf/2026-17123.pdf" rel="nofollow">Proposed regulations on eligible investments (Federal Register, Aug 21, 2026)</a>; <a href="https://www.irs.gov/newsroom/4-million-children-have-been-signed-up-for-trump-accounts-with-1-million-claiming-the-1000-pilot-program-contribution" rel="nofollow">IRS IR-2026-42</a>; <a href="https://www.irs.gov/newsroom/treasury-irs-provide-safe-harbor-for-certain-contributions-to-trump-accounts-under-the-working-families-tax-cuts" rel="nofollow">IRS IR-2026-80 (Rev. Proc. 2026-25)</a>; <a href="https://home.treasury.gov/news/press-releases/sb0602" rel="nofollow">Treasury – employer contributions to Trump Accounts</a>; <a href="https://trumpaccounts.gov/news/friends-and-family-contributions-cross-one-billion/" rel="nofollow">trumpaccounts.gov – friends and family contributions</a>; <a href="https://www.irs.gov/taxtopics/tc557" rel="nofollow">IRS Topic 557 – additional tax on early IRA distributions</a>. Growth figures use this page’s formula and assumed returns; they are not forecasts. General information, not tax or investment advice.</p>'''

TITLE = 'Trump Account Calculator 2026 – $1,000 Seed, $5,000 Limit, Growth'
DESC = 'Project a Trump account to age 18: $1,000 federal deposit for 2025–2028 births, $5,000 yearly limit incl. $2,500 employer, from July 4, 2026.'

out = build(P, TITLE, DESC, art, FAQ, form=form, calc=calc)
add_top(out, [('By', 'Hong Life Calculators'), ('Checked', CHK), ('Sources', 'IRS, Treasury, 26 U.S.C. § 530A')],
        [('form', 'Calculator'), ('basics', 'What it is'), ('numbers', '2026 rules'), ('returns', 'Growth by return'),
         ('examples', 'Seven families'), ('employer', 'Employer money'), ('invest', 'Investments'), ('withdraw', 'Withdrawals'),
         ('vs529', 'Trump account vs 529'), ('gifts', 'Gifts'), ('faq', 'FAQ')],
        views=('#ex-table', 'en'))
print(out)
for k, v in [('A', A), ('S4', S4), ('S7', S7), ('S10', S10), ('MX', MX), ('EM', EM), ('OV', OV), ('B25', B25), ('OLD', OLD), ('M50', M50), ('A30', A30), ('A4', A4), ('A10', A10)]:
    print(k, {kk: round(vv, 2) if isinstance(vv, float) else vv for kk, vv in v.items()})
