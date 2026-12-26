"""/ca/home-buyers-plan-calculator.html (2026-12-13) — Canadian English.

Calculator bug fixed: original start year = y<=2025 ? y+5 : y+2, so a 2026 first withdrawal showed repayments from 2028.
CRA now applies the five-year grace period to first withdrawals from 1 Jan 2022 to 31 Dec 2028 (Spring Economic Update 2026
extension), so a 2026 withdrawal starts repaying in 2031. New rule in calc: y<2022 → y+2; 2022–2028 → y+5; 2029+ → y+2.
Year list extended to 2020–2029. Withdrawal limit $35,000 for years before 2024 (Budget 2024 raised it to $60,000 for
withdrawals after 16 Apr 2024). New optional input t (marginal tax rate %) shows the tax cost of skipping one year's repayment.
Input ids w, y, c kept. Code not shared (grep "y<=2025?y+5:y+2" → only this page).

Checked 13 Dec 2026 (canada.ca):
- The Home Buyers' Plan (modified 2026-02-17): limit $60,000; first withdrawals 1 Jan 2026–31 Dec 2028 → repayment starts
  fifth year after (2026 → 2031), extends Budget 2024 measure for 2022–2025; HBP + FHSA can be used for same home; Form T1036.
- How to repay: 15 years; pre-2022 → second year after; 2022–2028 → fifth year after (2022 → 2027); minimum = balance ÷ years left
  ($16,500 ÷ 15 = $1,100); repay in the year or first 60 days of next year; designate on Schedule 7 line 24600; shortfall on line
  12900; overpay lowers later minimums; death, age 71, non-resident rules.
- How to participate (modified 2026-01-20): resident; written agreement; acquire before 1 Oct of year after withdrawal; occupy
  within one year; first-time buyer 4 years + current year (except 30 days before); spouse's home counts; marriage breakdown;
  $60,000 per participation period from own RRSPs, no withholding; locked-in/group RRSP normally not allowed; withdrawals in year of
  first withdrawal and January of next year; balance must be 0 on 1 Jan to participate again; contributions in the 89 days before
  may not be deductible; T1036 for each withdrawal.
- Definitions page: first-time buyer example July 31, 2026 → 1 Jan 2022 to 30 Jun 2026; qualifying home in Canada incl. construction.
- Spring Economic Update 2026 tax measures (modified 2026-04-28): proposes extending 5-year grace to first withdrawals to end of 2028;
  joint buyers each up to $60,000.
- Budget 2024 tax measures: limit raised from $35,000 to $60,000 for withdrawals after Budget Day (16 Apr 2024).
- FHSA withdrawals page: lifetime $40,000, annual $8,000 (+carry-forward), qualifying withdrawals not repaid, HBP + FHSA same home.
Left out: provincial marginal tax rates (user enters own rate), Quebec specifics, disabled-person withdrawal details beyond
general mention, any interest/opportunity-cost figures from third parties.
"""
import sys
sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/ca/home-buyers-plan-calculator.html'
CHK = 'December 13, 2026'


def start(y):
    return y + 2 if y < 2022 or y > 2028 else y + 5


def lim(y): return 35000 if y < 2024 else 60000


def hbp(w, y=2026, n=1, t=30):
    w = min(lim(y), max(0, w))
    st = start(y)
    a = w / 15
    return dict(w=w, st=st, end=st + 14, a=a, hh=w * n, tax=a * t / 100)


def c(x, d=0):
    return ('−' if x < 0 else '') + '$' + f'{abs(x):,.{d}f}'


form = '''<form class="card" id="form" onsubmit="return false"><h2>Your numbers</h2><style>.money::before{content:"$"}</style><label class="f"><span>HBP withdrawal (max $60,000 per person)</span><div class="money"><input id="w" inputmode="decimal" value="60,000"></div><small>For withdrawals before April 16, 2024 the limit was $35,000.</small></label><label class="f"><span>Year of first withdrawal</span><select id="y"><option value="2020">2020</option><option value="2021">2021</option><option value="2022">2022</option><option value="2023">2023</option><option value="2024">2024</option><option value="2025">2025</option><option value="2026" selected>2026</option><option value="2027">2027</option><option value="2028">2028</option><option value="2029">2029</option></select></label><label class="f"><span>Buying with a spouse who also withdraws?</span><select id="c"><option value="1" selected>No</option><option value="2">Yes</option></select></label><label class="f"><span>Your marginal tax rate (%), optional</span><input id="t" inputmode="decimal" value="30"><small>Federal plus provincial rate on your last dollar of income. Used only to show what skipping a repayment costs.</small></label></form>'''

calc = '''function calc(){const y=+$('y').value,L=y<2024?35000:60000,w=Math.max(0,Math.min(L,num('w'))),n=+$('c').value,st=(y<2022||y>2028)?y+2:y+5,a=w/15,t=$('t')?Math.max(0,num('t')):0;
 const rows=[['Withdrawal'+(n>1?' (each)':''),cad(w,0)],['Household total',cad(w*n,0),'pos'],['Grace period',(st-y-1)+' year'+(st-y-1===1?'':'s')+' with nothing to repay'],['First repayment year',String(st)+' (or first 60 days of '+(st+1)+')'],['Last repayment year',String(st+14)]];
 if(n>1)rows.push(['Household repayment per year',cad(a*n,0)]);
 if(t>0)rows.push(['Tax if you skip one year’s repayment',cad(a*t/100,0)+' at '+t+'%','neg']);
 rows.push(['If you repay less','the shortfall is added to your income that year (line 12900)']);
 if(y<2024)rows.push(['Note','Before April 16, 2024 the limit was $35,000']);
 return big('Minimum annual repayment',cad(a,0)+' / year','for 15 years from '+st)+kv(rows)}
'''

# ---------- examples ----------
YR = [2020, 2021, 2022, 2023, 2024, 2025, 2026, 2027, 2028, 2029]
TY = table(['First withdrawal in', 'Years with nothing to repay', 'First repayment year', 'Last repayment year', 'Rule'],
           [[str(y), str(start(y) - y - 1), str(start(y)), str(start(y) + 14),
             'before 2022: second year after' if y < 2022 else ('temporary relief: fifth year after' if y <= 2028 else 'normal rule unless extended again')]
            for y in YR])

AM = [10000, 20000, 25000, 35000, 40000, 50000, 60000]
TA = table(['HBP withdrawal', 'Minimum per year', 'Per month, if you save for it', 'Tax if you skip a year at 30%', 'Tax if you skip a year at 43%'],
           [[c(a), c(a / 15, 2), c(a / 15 / 12, 2), c(a / 15 * .30, 0), c(a / 15 * .43, 0)] for a in AM])

E60 = hbp(60000)
E35 = hbp(35000, 2023)
# overpayment example
bal1 = 60000 - 10000
min2 = bal1 / 14
# skipping example
bal_skip = 60000 - 4000
min_skip = bal_skip / 14
# couple + FHSA
couple = 2 * 60000 + 2 * 40000

BOX = ('<p class="hl-ans" style="background:#F3F8FF;border:1px solid #D6E6FD;border-radius:12px;padding:12px 14px;margin:0 0 14px;line-height:1.6">'
       'You can take up to <b>$60,000</b> out of your RRSP tax-free under the Home Buyers’ Plan, or $120,000 as a couple. '
       'If your first withdrawal is in 2022 to 2028, repayments start in the fifth year after: a 2026 withdrawal is repaid from '
       '<b>2031</b>, at $4,000 a year for 15 years on $60,000.</p>')

ART = BOX + f'''<h2 id="howmuch">How much you pay back, and when</h2>
<p>Say you take the full $60,000 out of your RRSP in May 2026 to buy a condo. You pay no tax on it. In return you owe the money back to your RRSP over 15 years.</p>
<p>Divide $60,000 by 15 and you get <b>$4,000</b> a year. Because your first withdrawal falls in 2026, nothing is due in 2027, 2028, 2029 or 2030. The first repayment year is 2031 and the last is 2045. A 2031 repayment can be made any time in 2031 or in the first 60 days of 2032, so in practice the deadline is around March 1.</p>
<p>The old calculator on this page said 2028 for a 2026 withdrawal. That was the rule before the temporary relief was extended. The CRA now applies the five-year delay to every first withdrawal made from January 1, 2022 to December 31, 2028.</p>

<h2 id="years">Repayment start year by withdrawal year</h2>
<p>The grace period depends only on the year of your <i>first</i> withdrawal. A second withdrawal in January of the next year does not move it.</p>
{TY}
<p>For 2029 and later the table shows the normal rule, repayment from the second year after. The relief has been extended twice already, first in Budget 2024 for 2022–2025 withdrawals and then in the Spring Economic Update 2026 up to 2028. Whether it is extended again is unknown, so don't plan a 2029 purchase around a five-year break.</p>

<h2 id="amounts">Repayments at common withdrawal amounts</h2>
<p>Here is what the minimum looks like for different amounts. The two right-hand columns show the extra tax if you skip one year's repayment entirely, at a 30% and a 43% marginal rate. Those rates are only examples; use your own in the calculator.</p>
<div id="ex-table">{TA}</div>
<p>A useful habit: set up a monthly transfer to your RRSP for the "per month" figure from day one, even during the grace years. By 2031 you would have a cushion, and any amount you put in early can be designated as a repayment.</p>

<h2 id="rules">Who can use the HBP</h2>
<p>The rules are strict, and the CRA checks them. To make an eligible withdrawal you need all of these:</p>
<ul>
<li>You live in Canada when you withdraw, and stay a resident until you buy or build the home.</li>
<li>You have a <b>written agreement</b> to buy or build a qualifying home. A mortgage pre-approval is not enough.</li>
<li>You are a first-time home buyer (explained below), unless an exception for a person with a disability applies.</li>
<li>You plan to live in the home as your main residence within one year of buying or building it.</li>
<li>You buy or build the home before <b>October 1</b> of the year after your withdrawal. A written agreement signed before that date can stretch this to October 1 of the second year.</li>
</ul>
<p>The money must come from your own RRSPs. Locked-in and group RRSPs normally don't qualify. You fill out Form T1036 for each withdrawal and give it to your bank or broker. On $60,000 or less they withhold no tax.</p>
<p>You can make several withdrawals, but only in the calendar year of your first one and in January of the next year. Taking $40,000 in October 2026 and $20,000 in January 2027 works. Adding more in March 2027 does not.</p>
<h3>"First-time buyer" means four years plus</h3>
<p>You count as a first-time buyer if you did not live in a home owned by you or your spouse or common-law partner during the four previous calendar years, or earlier in the current year (the last 30 days before the withdrawal don't count). The CRA's own example: for a withdrawal on July 31, 2026, the period runs from January 1, 2022 to June 30, 2026.</p>
<p>So if you sold your last home in 2021 and have rented since, you qualify again in 2026. If your partner owns a home you live in, you don't, even if your name is not on the title.</p>
<p>After a separation there is some relief. If you separated in the withdrawal year or the four years before, you may qualify even though you lived in a home you owned. If you still own the old home, you must sell it within two years after the end of the withdrawal year, unless you buy out your former partner's share.</p>
<h3>The 89-day trap</h3>
<p>Money you put into your RRSP has to sit there for a while before it can come out under the HBP. If you contribute and withdraw within 89 days, you may lose the RRSP deduction on that contribution. People who top up their RRSP in March and close in April get caught by this. Plan your last contribution at least 90 days before the withdrawal.</p>

<h2 id="fhsa">HBP and FHSA together</h2>
<p>The First Home Savings Account is a separate program. You can use both for the same home, as long as you meet each program's conditions at the time of each withdrawal.</p>
<p>The difference matters. FHSA money for a qualifying home is never paid back: it comes out tax-free and stays out. HBP money is a loan from your own retirement savings and must go back in. The FHSA's lifetime limit is $40,000, at up to $8,000 a year of new room.</p>
<p>A couple who both max out could bring $60,000 + $60,000 from their RRSPs and $40,000 + $40,000 from their FHSAs, which is {c(couple)} before any investment growth. Only the $120,000 HBP part has to be repaid, at $8,000 a year for the household.</p>
<p>If you only have room for one, FHSA first is usually the better deal, because there is nothing to repay. The HBP is best seen as a top-up for the down payment.</p>

<h2 id="repaying">How repaying actually works</h2>
<p>You don't send money to the CRA. You contribute to your RRSP as usual and then tell the CRA that part of it is an HBP repayment. That happens on Schedule 7 of your tax return, line 24600. Each year's notice of assessment shows your remaining balance and the minimum for next year.</p>
<p>A repayment is not deductible and does not use your RRSP room. If you contribute $6,000 and designate $4,000 as a repayment, only the other $2,000 can be deducted.</p>
<h3>Paying more than the minimum</h3>
<p>Extra repayments lower future minimums. The minimum is always your balance divided by the years left. Repay $10,000 in the first year instead of $4,000, and your balance becomes {c(bal1)}. Next year's minimum is {c(bal1)} ÷ 14 = {c(min2, 2)}. You still have to keep paying every year until the balance reaches zero.</p>
<p>You can also repay everything at once whenever you like. It does not shorten the 15-year window, it just leaves nothing to pay.</p>
<h3>Paying less, or nothing</h3>
<p>Skip a repayment and the missing amount is added to your income that year on line 12900, and taxed at your top rate. On a $60,000 withdrawal that is $4,000 of extra income. At a 30% rate it costs $1,200 in tax.</p>
<p>Your balance still drops by the $4,000, as if you had repaid it. That is the trade-off: {c(bal_skip)} remains and next year's minimum is {c(min_skip)} again. Some people skip on purpose in a low-income year, such as during parental leave, when the tax hit is smaller. It is a legitimate choice, but the money never goes back into your RRSP.</p>

<h2 id="special">Moving, turning 71, or death</h2>
<p><b>Leaving Canada.</b> If you become a non-resident after buying the home, you must repay the whole balance before you file the return for that year, or within 60 days of becoming a non-resident, whichever comes first. Otherwise the balance is added to your income for that year. If you leave before buying, you either cancel your participation or include the withdrawal in income.</p>
<p><b>Turning 71.</b> RRSP contributions stop after the year you turn 71, so repayments must stop too. In that year you can repay the rest, or leave it and have the remaining annual amounts added to your income each year until the plan would have ended.</p>
<p><b>Death.</b> The unpaid balance is generally added to the person's income in the year of death. A surviving spouse or common-law partner living in Canada can choose with the legal representative to take over the repayments instead.</p>
<p><b>Not buying after all.</b> If the deal falls through, you can cancel and return the money to your RRSP. Payments are due by December 31 of the year after the first withdrawal, or the date you file that year's return if earlier and you were non-resident.</p>

<h2 id="again">Using the HBP a second time</h2>
<p>The HBP is not once in a lifetime. You can participate again if your HBP balance is zero on January 1 of the year you withdraw and you meet the first-time buyer test again. In practice that means repaying in full and not living in a home you owned for four calendar years.</p>

<h2 id="worth">Is it worth it?</h2>
<p>It depends on what the RRSP money would have earned. Taking $60,000 out of a growing portfolio means that money is not compounding for years, and you rebuild it slowly at $4,000 a year. On the other hand, a bigger down payment means a smaller mortgage and less interest, and it can lower or remove the cost of mortgage default insurance. Run both numbers before you decide. If you can reach the down payment with the FHSA and savings alone, that leaves your retirement money untouched.</p>
'''

FAQ = [
    ('When do I start repaying a 2026 HBP withdrawal?',
     'In 2031. For first withdrawals from 2022 to 2028 the 15-year repayment period starts in the fifth year after the withdrawal. On $60,000 that is $4,000 a year from 2031 to 2045.'),
    ('How much can I withdraw under the Home Buyers’ Plan in 2026?',
     'Up to $60,000 per person from your own RRSPs, so $120,000 for a couple who both qualify. The limit was $35,000 before April 16, 2024.'),
    ('What happens if I miss an HBP repayment?',
     'The amount you should have repaid is added to your income for that year (line 12900) and taxed. Your balance goes down as if you had repaid, but the money does not return to your RRSP.'),
    ('Can I use the FHSA and the HBP for the same home?',
     'Yes, if you meet the conditions of both at the time of each withdrawal. FHSA money is not repaid; HBP money is.'),
    ('Who is a first-time home buyer for the HBP?',
     'Someone who did not live in a home owned by them or their spouse or common-law partner in the four previous calendar years or earlier in the current year, ignoring the 30 days just before the withdrawal.'),
    ('How long must money be in my RRSP before an HBP withdrawal?',
     'Contributions made in the 89 days before the withdrawal may not be deductible. Leave new contributions in for at least 90 days to be safe.'),
    ('By when do I have to buy the home?',
     'Before October 1 of the year after the withdrawal. A written agreement signed before that date extends it to October 1 of the following year.'),
    ('Can I repay the HBP early?',
     'Yes. You can repay any amount at any time. Extra payments lower later minimums, which are always the balance divided by the years left.'),
    ('How do I report an HBP repayment?',
     'Contribute to your RRSP in the year or the first 60 days of the next year, then designate the amount on Schedule 7, line 24600, of your return. Repayments are not deductible.'),
    ('What if I move abroad with an HBP balance?',
     'If you have already bought the home, repay the balance before filing that year’s return or within 60 days of becoming a non-resident, whichever is earlier. Otherwise it is added to your income.'),
]

SRC = (f'Sources (checked {CHK}): '
       '<a href="https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/rrsps-related-plans/what-home-buyers-plan.html" rel="nofollow">CRA – The Home Buyers’ Plan</a>; '
       '<a href="https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/rrsps-related-plans/what-home-buyers-plan/participate-home-buyers-plan.html" rel="nofollow">CRA – How to participate</a>; '
       '<a href="https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/rrsps-related-plans/what-home-buyers-plan/repay-funds-withdrawn-rrsp-s-under-home-buyers-plan.html" rel="nofollow">CRA – How to repay</a>; '
       '<a href="https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/rrsps-related-plans/what-home-buyers-plan/definitions-home-buyer-s-plan.html" rel="nofollow">CRA – Definitions</a>; '
       '<a href="https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/first-home-savings-account/withdrawals-transfers-out-your-fhsas.html" rel="nofollow">CRA – FHSA withdrawals</a>; '
       '<a href="https://budget.canada.ca/update-miseajour/2026/report-rapport/tm-mf-en.html" rel="nofollow">Spring Economic Update 2026 – Tax measures</a>; '
       '<a href="https://budget.canada.ca/2024/report-rapport/tm-mf-en.html" rel="nofollow">Budget 2024 – Tax measures</a>. '
       'Examples use this calculator’s formula. Not tax advice; your notice of assessment shows your actual HBP balance.</p>')

ART += ('<h2 id="faq" style="margin-top:22px">Frequently asked questions</h2>' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ)
        + '<p class="note">' + SRC)

TITLE = 'Home Buyers’ Plan Calculator 2026 – $60,000 RRSP, Repay From 2031'
DESC = ('HBP 2026: withdraw up to $60,000 from your RRSP. First withdrawals in 2022–2028 repay from the fifth year after: '
        '2026 → 2031, $4,000/year for 15 years.')

if __name__ == '__main__':
    print(E60, E35, bal1, min2, min_skip, len(TITLE), len(DESC))
    out = build(P, TITLE, DESC, ART, FAQ, form=form, calc=calc)
    add_top(out, [('By', 'Hong Life Calculators'), ('Checked', CHK), ('Sources', 'CRA, Department of Finance')],
            [('form', 'Calculator'), ('howmuch', 'How much and when'), ('years', 'Start year table'), ('amounts', 'Repayments by amount'),
             ('rules', 'Who can use it'), ('fhsa', 'HBP and FHSA'), ('repaying', 'How repaying works'), ('special', 'Moving, 71, death'),
             ('again', 'Second time'), ('worth', 'Is it worth it?'), ('faq', 'FAQ')],
            'On this page', views=('#ex-table', 'en'))
    print(out)
