"""Australia casual vs permanent pay calculator (enriched 2026-12-13). Australian English (en-AU), AUD.

Page formula (re-implemented below as cmp()):
  casual    = base x 1.25 x hours a week x (52 - unpaid weeks)
  permanent = base x hours a week x 52 + leave loading (base x hours x 4 weeks x 17.5%, or 0)
  break-even unpaid weeks = 52 - permanent / (base x 1.25 x hours)
New rows: permanent pay per hour actually worked (52 paid weeks spread over the weeks really worked, after 4 weeks annual
leave and the paid days off entered in #pd), the casual taking the same time off as the permanent job, and both
packages with 12% super on top.

Calc check: the original compares cash pay only. That is right for public holidays and personal leave that are taken:
the permanent employee is paid for 52 weeks, so the value of paid days off is already in b*hw*52 (it is not missing).
What the original did NOT show: (1) the permanent worker works fewer weeks for that pay, so the fair comparison is the
casual taking the same time off; (2) leave loading is not universal (award/agreement-dependent), but was always added;
(3) divide-by-zero when base or hours = 0 gave NaN. Changes (ids b, hw, uw kept): added select #ll (17.5% / none),
input #pd (paid days off besides annual leave the permanent would take: public holidays falling on work days + sick days,
default 10, user's own estimate), like-for-like row, per-hour-worked rows, super rows, guard for zero input. Unused
personal leave is not paid out, so it is not counted as cash (stated on the page). Calc is inline in this page only
(grep of /tmp/hl_orig for "b*1.25*hw*(52-uw)" -> only this page).

Official sources checked 13 December 2026:
- FWO, Casual employees https://www.fairwork.gov.au/starting-employment/types-of-employees/casual-employees : definition
  (no firm advance commitment to ongoing work, paid casual loading or casual rate); casuals get unpaid carer's 2 days and
  compassionate 2 days per occasion, 10 days paid FDV leave, unpaid community service leave, parental leave/flexible
  work if regular and systematic 12 months, LSL in some states; not most paid leave, notice or redundancy.
- FWO, Your guide to casual employment (PDF) https://www.fairwork.gov.au/sites/default/files/2025-03/fg-your-guide-to-casual-employment.pdf :
  "Generally, casual loading is an extra 25% of the minimum hourly rate"; no paid annual or sick leave, no notice, no
  redundancy; unpaid day off on a public holiday they'd normally work; super generally paid to casuals.
- FWO, Becoming a permanent employee https://www.fairwork.gov.au/starting-employment/types-of-employees/casual-employees/becoming-a-permanent-employee :
  notify after 6 months (12 months small business); not if refused / dispute resolved in last 6 months; employer must
  consult and reply in writing within 21 days; refusal grounds (still casual, fair and reasonable operational grounds,
  breach of recruitment process); change starts first full pay period after response; FWC disputes.
- FWO, Casual conversion (closing loopholes) https://www.fairwork.gov.au/about-us/workplace-laws/legislation-changes/closing-loopholes/casual-employment-changes/casual-conversion :
  employee choice pathway from 26 Aug 2024; employer offers ended 26 Feb 2025 (not small business).
- FWO, Introduction to the NES https://www.fairwork.gov.au/tools-and-resources/fact-sheets/minimum-workplace-entitlements/introduction-to-the-national-employment-standards :
  38 h, 4 weeks annual leave (+1 some shiftworkers), 10 days paid sick and carer's leave (pro rata part-time), paid
  public holiday day off, notice up to 5 weeks, redundancy up to 16 weeks.
- FWO, Paid sick and carer's leave https://www.fairwork.gov.au/leave/sick-and-carers-leave/paid-sick-and-carers-leave :
  10 days FT, part-time 1/26 of ordinary hours, accumulates and carries over, casuals excluded.
- FWO, Public holidays fact sheet https://www.fairwork.gov.au/tools-and-resources/fact-sheets/minimum-workplace-entitlements/public-holidays :
  NES list (1 Jan, 26 Jan, Good Friday, Easter Monday, 25 Apr, King's birthday, 25 Dec, 26 Dec + state-declared days);
  base rate for ordinary hours if absent; no pay if no ordinary hours that day.
- FWO, Payment for annual leave https://www.fairwork.gov.au/leave/annual-leave/payment-for-annual-leave : loading only
  if award or agreement provides; base rate; unused leave paid out with loading on termination.
- FWO, Notice of termination and redundancy pay fact sheet (PDF) https://www.fairwork.gov.au/sites/default/files/migration/723/Notice-of-termination-and-redundancy-pay.pdf :
  notice 1/2/3/4 weeks (<=1, 1-3, 3-5, >5 years), +1 week over 45 with 2 years; casuals no notice; small business
  = fewer than 15 employees.
- FWO, Who doesn't get redundancy pay https://www.fairwork.gov.au/ending-employment/redundancy/who-doesnt-get-redundancy-pay :
  casuals, most small businesses (<15), under 12 months' service.
- FWC, Annual Wage Review 2026 decision announcement https://www.fwc.gov.au/documents/resources/annual-wage-review-2026-decision-announcement.pdf :
  NMW $1,004.90/week, $26.44/hour from 1 July 2026; award rates +4.75%.
- FWO media release 1 July 2026 https://www.fairwork.gov.au/newsroom/media-releases/2026-media-releases/july-2026/20260701-minimum-wage-increase-media-release :
  casuals on the NMW at least $33.05 an hour incl. 25% casual loading.
- FWO, Minimum wages fact sheet https://www.fairwork.gov.au/tools-and-resources/fact-sheets/minimum-workplace-entitlements/minimum-wages :
  award/agreement-free casuals get 25% casual loading on the NMW.
- ATO, Work out if you have to pay super https://www.ato.gov.au/businesses-and-organisations/super-for-employers/work-out-if-you-have-to-pay-super :
  12% SG; full-time, part-time or casual; no minimum earnings; under 18 only weeks over 30 hours.
- ATO, What payments are qualifying earnings https://www.ato.gov.au/businesses-and-organisations/super-for-employers/paying-super-on-payday/what-payments-are-qualifying-earnings :
  casual loading yes; annual leave loading yes unless clearly linked to lost overtime; annual, sick and public holiday pay yes.
- FWO library K600162 Casual penalty rates in the Retail Award https://library.fairwork.gov.au/viewer/?krn=K600162 :
  casual public holiday 250% incl. loading.
Not reachable today: FWO casual employees topic page under /employment-conditions/ (permission timeout), FWC NMW order
page (client error), FWO AWR 2026 page (client error), legislation.gov.au (not attempted after timeouts).
Left out (not verified today): exact NES redundancy-pay scale per year of service (PDF table garbled), number of public
holidays per state, state LSL rules for casuals in detail (page links to the LSL calculator), award-specific casual
rates other than NMW, maximum super contribution base, tax.
"""
import sys
sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
from decimal import Decimal, ROUND_HALF_UP

P = '/au/casual-vs-permanent-calculator.html'
CHK = '13 December 2026'


def rnd(x, d=0):
    q = Decimal('1') if d == 0 else Decimal('0.01')
    return float(Decimal(repr(x)).quantize(q, rounding=ROUND_HALF_UP))


def A(x, d=0):
    v = rnd(abs(x), d)
    return ('−' if x < 0 else '') + ('${:,.0f}'.format(v) if d == 0 else '${:,.2f}'.format(v))


def cmp(b, hw, uw, ll=0.175, pd=10):
    cas = b * 1.25 * hw * (52 - uw)
    perm = b * hw * 52 + b * hw * 4 * ll
    be = 52 - perm / (b * 1.25 * hw)
    off = 4 + pd / 5                       # weeks a permanent is paid but not working
    phw = perm / (hw * (52 - off))         # permanent pay per hour worked
    same = b * 1.25 * hw * (52 - off)      # casual taking the same time off
    return dict(cas=cas, perm=perm, diff=cas - perm, be=be, off=off, phw=phw, same=same, cr=b * 1.25)


D = cmp(30, 38, 6)

form = '''<form class="card" id="form" onsubmit="return false"><h2>Your numbers</h2><style>.money::before{content:"$"}</style><label class="f"><span>Base (permanent) hourly rate</span><div class="money"><input id="b" inputmode="decimal" value="30"></div><small>The ordinary rate for the job without casual loading. National minimum wage from 1 July 2026: $26.44.</small></label><label class="f"><span>Hours per week</span><input id="hw" inputmode="decimal" value="38"></label><label class="f"><span>Weeks a year you would not work as a casual</span><input id="uw" inputmode="decimal" value="6"><small>Holidays, sick days and public holidays are unpaid for casuals. Include quiet weeks with no shifts.</small></label><label class="f"><span>Annual leave loading in the permanent job</span><select id="ll"><option value="0.175" selected>17.5% (award or agreement gives it)</option><option value="0">None</option></select><small>Not every job has it. Check your award or agreement.</small></label><label class="f"><span>Other paid days off you would take as permanent</span><input id="pd" inputmode="decimal" value="10"><small>Public holidays that fall on your work days plus sick days you expect to use. Used for the like-for-like rows.</small></label></form>'''

calc = r'''function calc(){const b=num('b'),hw=num('hw'),uw=Math.min(52,Math.max(0,num('uw'))),ll=$('ll')?+$('ll').value:.175,pd=Math.max(0,num('pd'));
 if(b<=0||hw<=0)return big('Casual or permanent','—','Enter an hourly rate and hours per week');
 const cas=b*1.25*hw*(52-uw),perm=b*hw*52+b*hw*4*ll,off=Math.min(52,4+pd/5),same=b*1.25*hw*(52-off),be=52-perm/(b*1.25*hw);
 const w=cas>perm?'Casual':'Permanent',wk=x=>(Math.round(x*10)/10).toFixed(1)+' weeks';
 return big(w+' pays more',aud(Math.abs(cas-perm),0)+' a year','before tax, with your '+wk(uw)+' off as a casual')+kv([['Casual rate (+25%)',aud2(b*1.25)+'/h'],['Casual yearly pay ('+(Math.round((52-uw)*10)/10)+' weeks worked)',aud(cas,0)],['Permanent yearly pay (52 paid weeks'+(ll>0?' + '+(ll*100).toFixed(1)+'% leave loading':'')+')',aud(perm,0)],['Casual still wins if unpaid weeks are under',wk(be),'t'],
 ['Like for like: casual taking the same '+wk(off)+' off as the permanent job',aud(same,0)+' ('+(same>=perm?'+':'−')+aud(Math.abs(same-perm),0)+')'],
 ['Permanent pay per hour actually worked',off<52?aud2(perm/(hw*(52-off)))+'/h':'—'],
 ['With 12% super on top: casual / permanent',aud(cas*1.12,0)+' / '+aud(perm*1.12,0)]])
 +'<p class="note">Permanent pay already includes paid annual leave, public holidays and sick days you take. Unused sick leave is not paid out, so it is not counted as cash. Notice, redundancy pay and job security are not in these numbers.</p>'}'''

# ---------- examples ----------
EXS = [
    ('Default: $30/h, 38 h, 6 weeks off', 30, 38, 6, .175),
    ('Minimum wage $26.44, 38 h, 8 weeks off', 26.44, 38, 8, .175),
    ('$35/h, 30 h, 4 weeks off, no leave loading', 35, 30, 4, 0),
    ('$30/h, 20 h, 12 weeks off (student)', 30, 20, 12, .175),
    ('$40/h, 38 h, 10 weeks off', 40, 38, 10, .175),
    ('$28/h, 25 h, 2 weeks off', 28, 25, 2, 0),
]
ex_rows = []
for name, b, hw, uw, ll in EXS:
    r = cmp(b, hw, uw, ll)
    win = 'Casual' if r['cas'] > r['perm'] else 'Permanent'
    ex_rows.append([name, A(r['cr'], 2), A(r['cas']), A(r['perm']), f"<b>{win} +{A(abs(r['diff']))}</b>", f"{r['be']:.1f}"])
EXT = table(['Situation', 'Casual rate', 'Casual a year', 'Permanent a year', 'Who pays more', 'Break-even weeks off'], ex_rows)

MW = cmp(26.44, 38, 8)
P35 = cmp(35, 30, 4, 0)
ST = cmp(30, 20, 12)
B40 = cmp(40, 38, 10)
B28 = cmp(28, 25, 2, 0)
NOLL = cmp(30, 38, 6, 0)

# like-for-like at the default, with different paid days off
lf_rows = []
for pd in (0, 5, 10, 15, 20):
    r = cmp(30, 38, 6, .175, pd)
    lf_rows.append([str(pd), f"{r['off']:.0f} weeks" if r['off'] == int(r['off']) else f"{r['off']:.1f} weeks", A(r['phw'], 2), A(r['same']), A(r['same'] - r['perm'])])
LFT = table(['Other paid days off as permanent', 'Total paid time off', 'Permanent pay per hour worked', 'Casual pay with the same time off', 'Casual minus permanent'], lf_rows)

# break-even by loading
be_rows = []
for ll, lab in ((.175, '17.5% leave loading'), (0, 'No leave loading')):
    be_rows.append([lab, f"{52 - (52 + 4 * ll) / 1.25:.2f} weeks"])
BET = table(['Permanent job has', 'Casual wins if unpaid weeks are under'], be_rows)

# super
SUP = (A(D['cas'] * .12), A(D['perm'] * .12))
# hourly check numbers
LL_DEF = 30 * 38 * 4 * .175

SUM = (f'<b>Short answer:</b> a casual gets at least <b>25%</b> more per hour instead of paid annual leave, sick leave and paid public holidays. '
       f'At the same hours, the casual job pays more over a year only if you take fewer than about <b>{D["be"]:.1f} unpaid weeks</b> off '
       f'(about {52 - 52 / 1.25:.1f} weeks if the permanent job has no leave loading). At $30 an hour, 38 hours and 6 weeks off, casual is '
       f'<b>{A(D["diff"])}</b> a year ahead before tax.')
BOX = '<p class="hl-ans" style="background:#F3F8FF;border:1px solid #D6E6FD;border-radius:12px;padding:12px 14px;margin:0 0 14px;line-height:1.6">' + SUM + '</p>'

art = f'''<h2 id="numbers">The numbers for 2026-27</h2>
<p>Casual loading is an extra amount added to the hourly rate. It pays a casual for the things a permanent worker gets and a casual does not. The Fair Work Ombudsman puts it simply: generally it is an extra 25% of the minimum hourly rate. Most modern awards use 25%, and casuals who are not covered by any award or enterprise agreement get 25% on top of the national minimum wage.</p>
''' + table(['Item', 'Figure (checked ' + CHK + ')'], [
    ['Casual loading', 'Generally 25% of the minimum hourly rate'],
    ['National minimum wage from 1 July 2026', '$26.44 an hour · $1,004.90 for a 38-hour week'],
    ['Minimum casual rate on the national minimum wage', '$33.05 an hour (includes the 25% loading)'],
    ['Award wage rise from 1 July 2026', '4.75%'],
    ['Paid annual leave (permanent)', '4 weeks a year of ordinary hours (5 for some shiftworkers)'],
    ['Paid sick and carer\'s leave (permanent)', '10 days a year full-time, pro rata part-time'],
    ['Public holiday not worked (permanent)', 'Paid at base rate for the ordinary hours you would have worked'],
    ['Annual leave loading', 'Only if your award or agreement gives it (17.5% is common)'],
    ['Super guarantee', '12% for full-time, part-time and casual staff'],
    ['Notice of termination (permanent)', '1 to 4 weeks by length of service, +1 week if over 45 with 2+ years'],
]) + f'''
<p>A <b>base rate</b> is the plain hourly rate for your normal hours, without loadings, penalties or allowances. A <b>loading</b> is a percentage added on top of that rate.</p>

<h2 id="ex">Worked examples at common rates</h2>
<p>Each row below uses the same formula as the calculator: the casual is paid base × 1.25 for every week they work, and the permanent worker is paid base × 52 weeks, plus leave loading on 4 weeks where the job has it. Amounts are yearly and before tax.</p>
<div id="examples">{EXT}</div>
<p>Take the first row step by step. The casual rate is $30 × 1.25 = $37.50. Working 46 weeks of 38 hours gives $37.50 × 38 × 46 = {A(D["cas"])}. The permanent job pays $30 × 38 × 52 = $59,280, plus leave loading of $30 × 38 × 4 × 17.5% = {A(LL_DEF)}, so {A(D["perm"])}. Casual comes out {A(D["diff"])} ahead.</p>
<p>On the minimum wage the casual rate is exactly $33.05, the figure the Fair Work Ombudsman quotes. With 8 weeks off, the casual year is {A(MW["cas"])} against {A(MW["perm"])} permanent, a gap of {A(MW["diff"])}. The student in the fourth row works 20 hours and takes 12 weeks off over summer and exam time. That is past the break-even point, so the permanent part-time job would pay {A(-ST["diff"])} more.</p>
<p>The last row is a casual who barely stops: 2 weeks off a year at 25 hours a week. If the permanent job has no leave loading, the casual earns {A(B28["diff"])} more. That is the classic case where the loading is clearly worth it, as long as the shifts keep coming.</p>

<h2 id="breakeven">Where the break-even point comes from</h2>
<p>Ask the question the other way round: how many weeks does a casual need to work to match 52 paid weeks? The answer does not depend on the hourly rate or the hours, as long as both jobs have the same rate and hours.</p>
{BET}
<p>The maths is short. Without leave loading, 52 ÷ 1.25 = 41.6 weeks of casual work equals a permanent year, so you can have 10.4 weeks off. With 17.5% loading on 4 weeks, the permanent year is worth 52.7 weeks of base pay, and 52.7 ÷ 1.25 = 42.16 weeks, which leaves {D["be"]:.2f} weeks.</p>
<p>Now count what a permanent full-timer actually gets off with pay: 4 weeks of annual leave, the public holidays that land on work days, and any sick days. Say that is 4 weeks of leave plus 10 other paid days (public holidays such as New Year's Day, Australia Day, Good Friday, Easter Monday, Anzac Day, the King's Birthday, Christmas and Boxing Day count when they fall on your work days; states add others, and your roster decides the count). Ten days is 2 weeks, so 6 weeks in all, which is under the break-even point. A casual who takes the same breaks still comes out a bit ahead. The loading only loses when you take a lot of extra unpaid time, or when shifts dry up.</p>

<h2 id="likeforlike">A fairer comparison: the same time off</h2>
<p>The headline number in the calculator uses your own guess at the weeks you would not work. People often enter fewer weeks than they would really take. The like-for-like row fixes this: it gives the casual exactly the same time off as the permanent job (4 weeks of annual leave plus the other paid days you enter, five days to a week).</p>
{LFT}
<p class="note">$30 an hour, 38 hours, 17.5% leave loading. "Permanent pay per hour worked" spreads 52 paid weeks over the weeks you are really at work.</p>
<p>With 10 other paid days off, the permanent worker earns {A(D["phw"], 2)} for every hour actually worked, against $37.50 for the casual. Even with 20 paid days off on top of annual leave, the casual rate is still higher per hour worked. This is why the plain rate comparison favours the casual: the 25% loading is a little more than what the paid leave is worth in cash.</p>
<p>Public holidays and sick days are not missing from the permanent number. They are inside the 52 paid weeks. If you take a sick day as a permanent, you are paid; as a casual you are not. Sick leave you never use is not paid out when you leave, so it adds nothing in cash, only cover for when you need it.</p>

<h2 id="loading">Does the permanent job pay leave loading?</h2>
<p>Annual leave loading is not part of the National Employment Standards. It is paid only when your award or enterprise agreement says so. Many awards set it at 17.5%, and some pay the higher of 17.5% or the weekend penalties you would have earned. An award-free job on a contract usually has none unless the contract adds it.</p>
<p>At the default numbers, leave loading is worth {A(LL_DEF)} a year. Turn it off in the calculator and the casual lead grows from {A(D["diff"])} to {A(NOLL["diff"])}. If you do not know, read the "Annual leave" clause in your award on the Fair Work website, or ask your employer.</p>

<h2 id="give">What a casual gives up besides pay</h2>
<p>The loading pays for more than leave. A casual generally has no right to:</p>
<ul>
<li>paid annual leave (4 weeks a year for permanents);</li>
<li>paid sick and carer's leave (10 days a year full-time, pro rata part-time, which builds up year to year);</li>
<li>a paid day off on a public holiday (a casual just isn't rostered, and isn't paid);</li>
<li>notice of termination, which is 1 to 4 weeks for permanents depending on service, plus a week if you are over 45 with at least 2 years;</li>
<li>redundancy pay, which for permanents can reach up to 16 weeks under the NES, except at most small businesses (fewer than 15 employees).</li>
</ul>
<p>Casuals still get some things: 2 days of unpaid carer's leave and 2 days of unpaid compassionate leave each time they are needed, 10 days of paid family and domestic violence leave a year, unpaid community service leave, the 38-hour limit, and super. Casuals who have worked regularly and systematically for at least 12 months and expect to keep working can also take unpaid parental leave and ask for flexible work. Long service leave covers long-serving casuals in some states and territories; see the <a href="/au/long-service-leave-calculator.html">long service leave calculator</a> for your state.</p>
<p>Job security has no dollar figure, but it matters. A permanent roster is a firm commitment. A casual can get fewer shifts next month with no notice. If you need a steady amount for rent or a home loan, take that into account before chasing the extra 25%.</p>

<h2 id="super">Super is 12% on both</h2>
<p>Employers must pay the super guarantee of 12% for casual staff as well as for full-time and part-time staff, and there is no minimum amount you must earn first. Casual loading counts toward the pay super is worked out on. So does paid annual leave, sick leave, public holiday pay and most leave loading. At the default numbers super adds {SUP[0]} to the casual year and {SUP[1]} to the permanent year.</p>
<p>One exception: workers under 18 only get super for weeks in which they work more than 30 hours. A teenager doing short casual shifts may get none.</p>

<h2 id="penalty">Weekend and public holiday work</h2>
<p>The calculator compares ordinary hours. If you work evenings, weekends or public holidays, awards pay penalty rates, and casual penalty rates usually already include the 25% loading rather than adding it on top. In the General Retail Award, for example, a casual working a public holiday gets 250% of the minimum hourly rate, loading included. For those shifts use the <a href="/au/penalty-rates-calculator.html">penalty rates calculator</a>.</p>

<h2 id="convert">Switching from casual to permanent</h2>
<p>Since 26 August 2024 casual conversion works through the "employee choice" pathway. If you have worked for the employer for at least 6 months (12 months at a small business) and believe you no longer fit the casual definition, because in practice there is now a firm commitment to ongoing work, you can give written notice that you want to become full-time or part-time.</p>
<p>The employer must talk with you and answer in writing within 21 days. They can only say no for set reasons: you still fit the casual definition, fair and reasonable operational grounds, or a legally required recruitment process. If you are refused, you have to wait 6 months before trying again. Disputes can go to the Fair Work Commission. If the answer is yes, the change starts from your first full pay period after the reply, and you move onto permanent pay and conditions. Ask in writing what your new hourly rate will be, since the casual loading is there to replace the paid leave you now get.</p>
<p>Before asking, run your own numbers. If you take long unpaid breaks, the permanent job is likely to pay more over the year. If you hardly ever stop, staying casual may suit you better, at least while the shifts are steady.</p>

<h2 id="tips">Mistakes people make</h2>
<p>The biggest one is comparing a casual hourly rate with a permanent salary divided by 52 × 38 without thinking about time off. The second is forgetting quiet weeks: Christmas closures, school holidays, a slow season. Put them in the "weeks you would not work" box. The third is assuming every permanent job has 17.5% leave loading. And the fourth is mixing award rates: a casual rate under one award is not always the base rate × 1.25 of a different job, so use the base rate for the same classification.</p>
'''

FAQ = [
    ('Is 25% casual loading worth it?',
     f'At the same hourly base and hours, casual pays more over a year if you take fewer than about {D["be"]:.1f} unpaid weeks off ({52 - 52 / 1.25:.1f} if the permanent job has no leave loading). A permanent full-timer with 4 weeks of leave and 10 other paid days off has 6 paid weeks off, so the loading is slightly ahead in cash, but you lose notice, redundancy pay and steady hours.'),
    ('What is the casual loading in Australia in 2026?',
     'Generally 25% of the minimum hourly rate. Award- and agreement-free casuals get 25% on top of the national minimum wage, which gives at least $33.05 an hour from 1 July 2026.'),
    ('How much is $30 an hour casual compared with permanent?',
     f'$30 base becomes $37.50 casual. At 38 hours with 6 weeks off, the casual earns {A(D["cas"])} a year; a permanent job pays {A(D["perm"])} including 17.5% leave loading.'),
    ('Do casuals get paid public holidays?',
     'No. A casual who would normally work that day gets an unpaid day off. If they work the public holiday, award penalty rates apply, for example 250% in the General Retail Award, including the loading.'),
    ('Do casuals get super?',
     'Yes. The 12% super guarantee applies to casual employees, with no minimum earnings. Casual loading counts toward the pay super is calculated on. Under-18s only get it for weeks with more than 30 hours.'),
    ('When can a casual become permanent?',
     'After 6 months with the employer (12 months for a small business), if you believe you no longer fit the casual definition. You give written notice and the employer must reply in writing within 21 days.'),
    ('Does a casual get sick leave?',
     'Not paid sick leave. Casuals get 2 days of unpaid carer\'s leave per occasion and 10 days of paid family and domestic violence leave a year. Permanent full-timers get 10 paid days of sick and carer\'s leave a year.'),
    ('Is annual leave loading paid to everyone?',
     'No. It is paid only if your award or enterprise agreement provides it. 17.5% is common. At $30 an hour and 38 hours it is worth $798 a year.'),
    ('Does the permanent pay in the calculator include public holidays and sick days?',
     'Yes. A permanent worker is paid for 52 weeks, and paid annual leave, public holidays and sick days taken are inside that. Unused sick leave is not paid out, so it is not counted as cash.'),
    ('Do casuals get long service leave?',
     'In some states and territories, yes, if their work with one employer is continuous. Rules differ by state.'),
]

art += '<h2 id="faq" style="margin-top:22px">Casual vs permanent FAQ</h2>' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + f'''
<p class="note">Sources (checked {CHK}): <a href="https://www.fairwork.gov.au/starting-employment/types-of-employees/casual-employees" rel="nofollow">Fair Work Ombudsman – Casual employees</a>; <a href="https://www.fairwork.gov.au/sites/default/files/2025-03/fg-your-guide-to-casual-employment.pdf" rel="nofollow">FWO – Your guide to casual employment</a>; <a href="https://www.fairwork.gov.au/starting-employment/types-of-employees/casual-employees/becoming-a-permanent-employee" rel="nofollow">FWO – Becoming a permanent employee</a>; <a href="https://www.fairwork.gov.au/about-us/workplace-laws/legislation-changes/closing-loopholes/casual-employment-changes/casual-conversion" rel="nofollow">FWO – Changing from casual to permanent</a>; <a href="https://www.fairwork.gov.au/tools-and-resources/fact-sheets/minimum-workplace-entitlements/introduction-to-the-national-employment-standards" rel="nofollow">FWO – National Employment Standards</a>; <a href="https://www.fairwork.gov.au/leave/sick-and-carers-leave/paid-sick-and-carers-leave" rel="nofollow">FWO – Paid sick and carer's leave</a>; <a href="https://www.fairwork.gov.au/tools-and-resources/fact-sheets/minimum-workplace-entitlements/public-holidays" rel="nofollow">FWO – Public holidays</a>; <a href="https://www.fairwork.gov.au/leave/annual-leave/payment-for-annual-leave" rel="nofollow">FWO – Payment for annual leave</a>; <a href="https://www.fairwork.gov.au/sites/default/files/migration/723/Notice-of-termination-and-redundancy-pay.pdf" rel="nofollow">FWO – Notice of termination and redundancy pay</a>; <a href="https://www.fairwork.gov.au/ending-employment/redundancy/who-doesnt-get-redundancy-pay" rel="nofollow">FWO – Who doesn't get redundancy pay</a>; <a href="https://www.fwc.gov.au/documents/resources/annual-wage-review-2026-decision-announcement.pdf" rel="nofollow">Fair Work Commission – Annual Wage Review 2026 decision</a>; <a href="https://www.fairwork.gov.au/newsroom/media-releases/2026-media-releases/july-2026/20260701-minimum-wage-increase-media-release" rel="nofollow">FWO – Minimum wage increase starts today (1 July 2026)</a>; <a href="https://www.ato.gov.au/businesses-and-organisations/super-for-employers/work-out-if-you-have-to-pay-super" rel="nofollow">ATO – Work out if you have to pay super</a>; <a href="https://www.ato.gov.au/businesses-and-organisations/super-for-employers/paying-super-on-payday/what-payments-are-qualifying-earnings" rel="nofollow">ATO – What payments are qualifying earnings</a>; <a href="https://library.fairwork.gov.au/viewer/?krn=K600162" rel="nofollow">FWO – Casual penalty rates in the Retail Award</a>. Examples use this calculator's formula. General information only, not legal or financial advice.</p>'''

TITLE = 'Casual vs Permanent Pay Calculator Australia 2026 – Is 25% Loading Worth It?'
DESC = (f'Casual (25% loading) vs permanent pay in 2026-27: casual wins if you take fewer than about '
        f'{D["be"]:.1f} unpaid weeks off. Leave loading, super, conversion.')

if __name__ == '__main__':
    print(D)
    for r in ex_rows: print(r)
    for r in lf_rows: print(r)
    out = build(P, TITLE, DESC, BOX + art, FAQ, form=form, calc=calc)
    add_top(out, [('By', 'Hong Life Calculators'), ('Checked', CHK), ('Sources', 'Fair Work Ombudsman, Fair Work Commission, ATO')],
            [('form', 'Calculator'), ('numbers', '2026-27 figures'), ('ex', 'Worked examples'), ('breakeven', 'Break-even weeks'),
             ('likeforlike', 'Same time off'), ('loading', 'Leave loading'), ('give', 'What casuals give up'), ('super', 'Super'),
             ('penalty', 'Weekends and holidays'), ('convert', 'Becoming permanent'), ('tips', 'Mistakes'), ('faq', 'FAQ')],
            'On this page', views=('#examples', 'en'))
    print(out, len(DESC), len(TITLE))
