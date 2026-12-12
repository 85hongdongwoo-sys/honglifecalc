"""Australia annual leave calculator (enriched 2026-12-12). Australian English (en-AU), AUD.

Page formula (re-implemented below as leave()): accrued hours = ordinary hours a week x weeks a year (4, or 5 for an NES
shiftworker, 0 for a casual) x years worked; balance = accrued - hours already taken; value = balance x hourly base rate;
loading = value x 17.5% (or 0); total = value + loading. New: accrual per week (hours x weeks / 52), a negative balance is
shown as leave taken in advance instead of being hidden as 0, and an optional "reason the job ends" row that shows the
ATO Schedule 7 32% withholding for genuine redundancy / invalidity / early retirement (32% of the total with cents
disregarded) and a note for normal termination (marginal rates).

Calc changes vs original (ids hw, y, tk, r, sh, ll kept): added casual option (sh=0) and select #why; guarded the divide
by zero when hours = 0; money shown to the cent; negative balance (leave in advance) shown. The calc lives inline in the
page (not in /au/au.js), so no shared-JS patch was needed.

Official sources checked 12 December 2026:
- Fair Work Ombudsman, Annual leave https://www.fairwork.gov.au/leave/annual-leave : all employees except casuals; FT/PT
  4 weeks based on ordinary hours (part-time 20 h/week accrues 80 h a year); accrues from day one incl. probation,
  progressively, rolls over; accrues during paid annual/sick/carer's/FDV leave, community service leave, LSL; not during
  unpaid leave or unpaid parental leave; no accrual for cashed-out leave.
- FWO library, Extra week of annual leave for shiftworkers
  https://www.fairwork.gov.au/tools-and-resources/library/K600359_Extra-week-of-annual-leave-for-shiftworkers : 5 weeks
  for NES shiftworkers (award/agreement definition; award-free: continuous 24/7 roster, regularly rostered, regularly work
  Sundays and public holidays); part year pro rata (6 months shifts -> 4.5 weeks).
- FWO, Payment for annual leave https://www.fairwork.gov.au/leave/annual-leave/payment-for-annual-leave : base pay rate
  for all hours taken, no overtime/penalties/allowances/bonuses; loading only if award/agreement says; unused leave paid
  on termination as if taken, including loadings, even if award/agreement/contract says otherwise.
- FWO library, Calculating annual leave loading
  https://www.fairwork.gov.au/tools-and-resources/library/K600323_Calculating-annual-leave-loading : higher of 17.5% or
  weekend penalties compared over the whole leave period, not day by day.
- FWO, Cashing out annual leave https://www.fairwork.gov.au/leave/annual-leave/cashing-out-annual-leave : award-covered:
  signed written agreement each time, at least 4 weeks left, max 2 weeks per 12 months, paid as if taken, no pressure;
  under-18 parent/guardian signs; agreement-free: written agreement, 4 weeks left; EA: only if agreement allows.
- FWO, Final pay https://www.fairwork.gov.au/ending-employment/notice-and-final-pay/final-pay : final pay includes
  accumulated annual leave and loading if applicable; sick/carer's leave not paid out.
- FWO library, Sick leave during annual leave https://www.fairwork.gov.au/library/k600459_sick-leave-during-annual-leave
- FWO news, Rules and entitlements during the end-of-year holiday season (7 Oct 2026)
  https://www.fairwork.gov.au/newsroom/news/rules-and-entitlements-during-the-end-of-year-holiday-season : shutdown
  direction only if award/agreement allows, reasonable, written, notice; public holiday not worked paid at base rate even on
  paid annual leave.
- General Retail Industry Award 2020 MA000004 https://library.fairwork.gov.au/award/?krn=MA000004 (amendments to 1 Jul
  2026): cl 17.1 Level 1 $1,056.80/wk $27.81/h from 1 Jul 2026; cl 22.1 Table 12 Sat 125%, Sun 150%; cl 28.1 casuals
  excluded; 28.2 shiftworker extra week; 28.3(c) loading = greater of 17.5% of minimum hourly rate or rate incl. cl 22
  penalties; 28.4 close-down 28 days' written notice; 28.5-28.7 excessive = more than 8 weeks (10 shiftworkers), direction
  can't leave less than 6 weeks, 8 weeks to 12 months' notice, employee request after 6 months, max 4 weeks (5) in 12
  months; 28.8 leave in advance written agreement, deduct on termination; 28.9 cash out max 2 weeks / 12 months, 4 weeks
  left, separate agreement each time.
- ATO, PAYG withholding Schedule 7 (published 17 June 2026, payments from 1 July 2026)
  https://www.ato.gov.au/tax-rates-and-codes/payg-withholding-schedule-7-tax-table-for-unused-leave-payments-on-termination-of-employment :
  32% for annual leave and loading after genuine redundancy, invalidity or early retirement scheme; normal termination:
  pre-18 Aug 1993 leave 32%, later leave at marginal rates with salary and wages; post-1993 lump sum under $300 lesser of
  table amount or 32%; no TFN 47% (45% foreign resident).
- ATO, Unused annual leave (instructions)
  https://www.ato.gov.au/forms-and-instructions/employment-termination-payments-withholding-from-unused-leave-payments/unused-annual-leave :
  32% of the total amount, disregarding any cents ($2,680 -> $857).
Not reachable today: legislation.gov.au Fair Work Act text (permission timeout); FWO annual leave fact sheet (client error).
Left out (not verified today): whether a public holiday during annual leave is deducted from the balance (s 89 not
reachable), exact marginal-rate withholding on resignation payouts (needs the seven-step method and the person's normal
pay), loading rules of awards other than General Retail, state public-sector leave, high income employee cash-out rules.
"""
import sys
sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
from decimal import Decimal, ROUND_HALF_UP
import math

P = '/au/annual-leave-calculator.html'
CHK = '12 December 2026'


def r2(x):
    return float((Decimal(repr(x)) + Decimal('1e-9')).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP))


def aud(x, d=2):
    if d == 0:
        return ('−' if x < 0 else '') + '${:,.0f}'.format(abs(float(Decimal(repr(x)).quantize(Decimal('1'), rounding=ROUND_HALF_UP))))
    return ('−' if x < 0 else '') + '${:,.2f}'.format(abs(r2(x)))


def h1(x):
    return f'{x:.1f}'.rstrip('0').rstrip('.') if abs(x - round(x, 1)) < 1e-9 else f'{x:.1f}'


def leave(hw, y, tk, r, wk=4, ll=0.175, why='stay'):
    acc = hw * wk * y
    bal = acc - tk
    pos = max(0, bal)
    v = pos * r
    l = v * ll
    tot = v + l
    tax = math.floor(math.floor(tot) * 0.32) if why == 'red' else None
    return dict(acc=acc, bal=bal, v=v, l=l, tot=tot, tax=tax, perwk=hw * wk / 52, weeks=(pos / hw if hw else 0))


A = leave(38, 1.5, 40, 35)                 # default
B = leave(20, 1, 0, 32)                    # part-time
C = leave(38, 2, 152, 40, wk=5)            # shiftworker
D = leave(22.8, 0.5, 10, 30)               # 3 days a week, half a year
E = leave(38, 3, 200, 45, why='red')       # redundancy
F = leave(38, 0.25, 76, 27.81, ll=0)       # leave in advance

form = '''<form class="card" id="form" onsubmit="return false"><h2>Your numbers</h2><style>.money::before{content:"$"}</style><label class="f"><span>Ordinary hours per week</span><input id="hw" inputmode="decimal" value="38"><small>Your normal rostered hours, without overtime. Full-time is usually 38.</small></label><label class="f"><span>Years worked (e.g. 1.5)</span><input id="y" inputmode="decimal" value="1.5"><small>Time with this employer. 6 months = 0.5, 3 months = 0.25. Leave out long periods of unpaid leave.</small></label><label class="f"><span>Hours of leave already taken</span><input id="tk" inputmode="decimal" value="40"></label><label class="f"><span>Hourly base rate</span><div class="money"><input id="r" inputmode="decimal" value="35"></div><small>Your ordinary rate before penalties and allowances. Retail Level 1 from 1 July 2026: $27.81.</small></label><label class="f"><span>Type of employee</span><select id="sh"><option value="4" selected>Full-time or part-time – 4 weeks</option><option value="5">Shiftworker with the extra week – 5 weeks</option><option value="0">Casual – no paid annual leave</option></select></label><label class="f"><span>Leave loading</span><select id="ll"><option value="0.175" selected>17.5%</option><option value="0">None</option></select><small>Only if your award, agreement or contract gives it.</small></label><label class="f"><span>Is your job ending?</span><select id="why"><option value="stay" selected>No – I'm taking the leave</option><option value="norm">Yes – resigning, dismissed or retiring</option><option value="red">Yes – genuine redundancy, invalidity or early retirement scheme</option></select></label></form>'''

calc = r'''function calc(){const hw=num('hw'),wk=+$('sh').value,yr=num('y'),tk=num('tk'),r=num('r'),lr=+$('ll').value,why=$('why')?$('why').value:'stay';
 if(wk===0)return big('Paid annual leave','0 hours','Casual employees don’t get paid annual leave')+kv([['Instead','A casual loading is built into your hourly rate.'],['Time off','You can still ask for unpaid time off.']]);
 const acc=hw*wk*yr,bal=acc-tk,pos=Math.max(0,bal),v=pos*r,ll=v*lr,tot=v+ll,h=x=>(Math.round(x*10)/10).toFixed(1)+' h';
 const rows=[['Builds up per week worked',(hw*wk/52).toFixed(2)+' h'],['Accrued so far',h(acc)],['Already taken',h(tk)]];
 if(bal<0)rows.push(['Taken in advance (more than you have accrued)',h(-bal),'neg']);
 rows.push(['Value at base rate',aud2(v)],['Leave loading',aud2(ll),'pos'],[why==='stay'?'Total paid when you take it':'Total paid out in final pay',aud2(tot),'t']);
 if(why==='red')rows.push(['Tax withheld at 32% (ATO Schedule 7)',aud(Math.floor(Math.floor(tot)*0.32),0)],['You receive about',aud(tot-Math.floor(Math.floor(tot)*0.32),0)]);
 if(why==='norm')rows.push(['Tax','Withheld at your marginal rate, added to your normal pay (ATO Schedule 7)']);
 return big('Leave balance',h(pos),(hw>0?(pos/hw).toFixed(2):'0')+' weeks of your normal hours')+kv(rows)}'''

per_rows = []
for hw, who in [(7.6, 'One day a week'), (15.2, 'Two days'), (20, 'Four hours a day, five days'), (22.8, 'Three days'), (30.4, 'Four days'), (38, 'Full-time')]:
    per_rows.append([who, h1(hw), f'{hw*4/52:.2f} h', f'{hw*4:g} h', f'{hw*5:g} h'])

ex_rows = [
    ['Full-time, 38 h, 1.5 years, 40 h taken, $35/h', f"{h1(A['bal'])} h", aud(A['v']), aud(A['l']), aud(A['tot'])],
    ['Part-time, 20 h, 1 year, none taken, $32/h', f"{h1(B['bal'])} h", aud(B['v']), aud(B['l']), aud(B['tot'])],
    ['Shiftworker (5 weeks), 38 h, 2 years, 152 h taken, $40/h', f"{h1(C['bal'])} h", aud(C['v']), aud(C['l']), aud(C['tot'])],
    ['Three days a week (22.8 h), 6 months, 10 h taken, $30/h', f"{h1(D['bal'])} h", aud(D['v']), aud(D['l']), aud(D['tot'])],
    ['Full-time, 38 h, 3 years, 200 h taken, $45/h', f"{h1(E['bal'])} h", aud(E['v']), aud(E['l']), aud(E['tot'])],
]

# loading vs penalties (General Retail cl 28.3(c)), Level 1 $27.81, one week of leave
R1 = 27.81
L1 = r2(20 * R1 * 1.175)
P1 = r2(12 * R1 + 8 * r2(R1 * 1.25))
L2 = r2(20 * R1 * 1.175)
P2 = r2(4 * R1 + 8 * r2(R1 * 1.25) + 8 * r2(R1 * 1.5))

TB = lambda i, h, r: f'<div id="{i}">{table(h, r)}</div>'

art = f'''
<p>Full-time and part-time employees in Australia get <b>4 weeks</b> of paid annual leave a year under the National Employment Standards – 152 hours if you work 38 hours a week. Some shiftworkers get 5 weeks, casuals get none. In 2026 many awards also add a 17.5% leave loading, and any leave you haven't used must be paid out when you leave the job.</p>

<h2 id="how">How annual leave builds up</h2>
<p>Annual leave isn't handed over in one lump on your work anniversary. It builds up a little with every hour you work, starting on your first day – probation included. Over a full year it adds up to 4 weeks of your ordinary hours. Whatever you don't use carries over to the next year.</p>
<p>The maths is simple. A year has 52 weeks, and you get 4 of them as leave, so every week you work earns 4 ÷ 52 of a week. For a 38-hour week that is {38*4/52:.2f} hours of leave each week, or roughly 7.7% of every hour you work.</p>
<p>"Ordinary hours" means your normal rostered hours – not overtime. If you work 38 hours plus 6 hours of overtime, leave still builds on 38. Leave also keeps building while you're on paid leave (annual leave, sick and carer's leave, long service leave, community service leave such as jury duty). It stops building during unpaid leave and unpaid parental leave.</p>

<h2 id="table">How many hours a year for your hours a week</h2>
<p>Part-timers get the same 4 weeks, just measured in their own hours. Someone on 20 hours a week builds up 80 hours a year – the same example the Fair Work Ombudsman uses.</p>
{TB('ex-table', ['Roster', 'Hours a week', 'Leave per week worked', 'Leave per year (4 weeks)', 'Shiftworker (5 weeks)'], per_rows)}
<p class="note">Hours a week × 4 (or 5) = hours of leave a year. Days are 7.6 hours, the usual day in a 38-hour week.</p>

<h2 id="examples">Worked examples</h2>
<p>All five rows come from the calculator above, with 17.5% loading switched on. "Balance" is accrued leave minus what has been taken.</p>
{table(['Situation', 'Balance', 'Value at base rate', 'Loading 17.5%', 'Total'], ex_rows)}

<h3>Priya, full-time in an office</h3>
<p>Priya has worked 38 hours a week for a year and a half. She has earned 38 × 4 × 1.5 = {h1(A['acc'])} hours and taken a 40-hour week off at Easter, so {h1(A['bal'])} hours are left. That's {A['weeks']:.2f} weeks. On $35 an hour the leave is worth {aud(A['v'])}, and if her award gives loading, another {aud(A['l'])} on top – <b>{aud(A['tot'])}</b> in all. These are the numbers the calculator opens with.</p>

<h3>Tom, part-time at 20 hours</h3>
<p>Tom works four hours a day, Monday to Friday, at $32 an hour. After one year he has 80 hours of leave. A week off for him is 20 hours, so 80 hours is exactly 4 weeks of his normal roster. The leave is worth {aud(B['v'])} at his base rate, or {aud(B['tot'])} with loading.</p>

<h3>Sam, a 24/7 shiftworker</h3>
<p>Sam works rotating shifts at a plant that runs around the clock, including Sundays and public holidays, and his agreement says he's a shiftworker for the extra week. He earns 5 weeks a year: 38 × 5 = 190 hours. After two years that's {h1(C['acc'])} hours. He's taken one 4-week block (152 hours), leaving {h1(C['bal'])} hours – {aud(C['tot'])} with loading at $40 an hour.</p>

<h3>Mei, three days a week, six months in</h3>
<p>Mei works three 7.6-hour days (22.8 hours) on $30 an hour. Half a year gives her 22.8 × 4 × 0.5 = {h1(D['acc'])} hours. She took 10 hours off for a wedding, so {h1(D['bal'])} hours remain, worth {aud(D['v'])} at base rate. In her own working days that's {D['bal']/7.6:.1f} days off.</p>

<h3>Daniel, made redundant after three years</h3>
<p>Daniel's role is abolished after three years full-time on $45 an hour. He earned 456 hours of leave and used 200, so {h1(E['bal'])} hours are paid out in his final pay: {aud(E['v'])} plus {aud(E['l'])} loading, <b>{aud(E['tot'])}</b>. Because it's a genuine redundancy, the ATO's Schedule 7 says his employer withholds a flat 32% from the leave and the loading: {aud(E['tax'], 0)}. He gets about {aud(E['tot'] - E['tax'], 0)} in hand. Pick "genuine redundancy" in the last box to see the same split.</p>

<h2 id="pay">What you're paid while on leave</h2>
<p>When you take annual leave, you're paid your base rate for the ordinary hours you would have worked. Penalty rates, overtime, allowances and bonuses aren't part of it. So a weekend worker whose shifts usually pay 125% or 150% only gets the plain rate for a week off – unless their award has a leave loading.</p>
<p>Leave loading is extra money on top of leave pay. It is not in the National Employment Standards. It comes from your award, enterprise agreement or contract, and most often it's 17.5%. If none of those mention it, you don't get it, and the calculator lets you turn it off.</p>

<h2 id="loading">17.5% or penalty rates: which one you get</h2>
<p>Some awards don't just pay 17.5%. They pay whichever is higher: 17.5% on top of the base rate, or the penalty rates you would have earned if you'd worked the week. The General Retail Industry Award works this way (clause 28.3). The Fair Work Ombudsman says the comparison is made over the whole period of leave, not day by day.</p>
<p>Take two part-time retail workers on Level 1, $27.81 an hour from 1 July 2026, both rostered 20 hours a week. Saturdays pay 125% and Sundays 150% under clause 22.</p>
<p>Ana works 12 weekday hours and 8 on Saturday. A week of leave with 17.5% loading is 20 × $27.81 × 1.175 = {aud(L1)}. Her normal pay with penalties would be 12 × $27.81 + 8 × {aud(r2(R1*1.25))} = {aud(P1)}. The loading is higher, so she gets <b>{aud(L1)}</b>.</p>
<p>Ben works 4 weekday hours, 8 on Saturday and 8 on Sunday. The loading option is the same {aud(L2)}, but his penalties come to 4 × $27.81 + 8 × {aud(r2(R1*1.25))} + 8 × {aud(r2(R1*1.5))} = {aud(P2)}. He gets <b>{aud(P2)}</b> for the week. Heavy weekend workers in retail usually fall into Ben's group, which this calculator's flat 17.5% won't show – work out both and take the bigger number.</p>

<h2 id="end">When the job ends: payout and tax</h2>
<p>Unused annual leave is always paid out when you leave, whether you resign, are dismissed or are made redundant. The amount must be what you'd have got if you had taken the leave. That means loading is included when your award or agreement would have paid it during leave – the Fair Work Ombudsman says this applies even if the award, agreement or contract says something else. Sick and carer's leave, by contrast, is never paid out.</p>
<p>Tax depends on why the job ended. For a normal resignation, dismissal or retirement, leave earned after 17 August 1993 is added to your pay and taxed at your normal marginal rates. A payment under $300 can be taxed at 32% at most. For a genuine redundancy, invalidity or an approved early retirement scheme, a flat 32% is withheld from annual leave and loading. Leave earned before 18 August 1993 – rare now – also has 32% withheld. If you never gave your employer a tax file number, 47% is withheld.</p>
<p>A large payout can look like it was taxed heavily because it's all in one pay. Withholding is only an estimate; your real tax is worked out in your tax return for the year.</p>

<h2 id="cash">Cashing out leave while you still work there</h2>
<p>You can't just ask for money instead of a holiday any time you like. Under most awards you can cash out leave only if:</p>
<ul>
<li>you and your employer sign a written agreement each time, saying how much leave, how much pay and when it's paid (a parent or guardian also signs if you're under 18);</li>
<li>at least 4 weeks of leave is still left in your balance afterwards;</li>
<li>you cash out no more than 2 weeks in any 12 months;</li>
<li>you're paid the full amount you'd get if you took the leave.</li>
</ul>
<p>Under an enterprise agreement, cashing out is allowed only if the agreement says so. Award-free employees still need a written agreement and 4 weeks left. Nobody can pressure you into cashing out. And the leave you cash out doesn't build any new leave, because you're not actually on leave. Honestly, unless you need the money, taking the break is usually the better deal.</p>
<p>For a full-timer on 38 hours, 2 weeks is 76 hours. At $35 an hour that's $2,660 before loading. To cash it out, the balance has to be at least 228 hours first, so that 152 hours (4 weeks) remain.</p>

<h2 id="rules">Other rules worth knowing</h2>
<p><b>Too much leave saved up.</b> The Retail Award treats more than 8 weeks (10 for shiftworkers) as excessive. Your employer can then direct you to take some, but not so much that less than 6 weeks remains, and with between 8 weeks' and 12 months' notice. If your excess has lasted more than 6 months, you can also ask to take leave yourself, up to 4 weeks (5 for shiftworkers) in 12 months. Other awards have similar but not identical clauses.</p>
<p><b>Christmas shutdowns.</b> An employer can make you take annual leave during a close-down only if your award or agreement allows it. The direction must be reasonable and in writing; the Retail Award asks for 28 days' notice. A public holiday in the shutdown that you don't work is paid at your base rate.</p>
<p><b>Getting sick on holiday.</b> If you fall ill during annual leave, you can switch those days to paid sick leave and get the annual leave back, as long as you tell your employer and give evidence if asked.</p>
<p><b>Leave in advance.</b> Some awards let you take leave before you've earned it, by written agreement. If you leave before you've earned it back, the employer can deduct the difference from final pay. Three months into a 38-hour job, for example, you've earned {h1(F['acc'])} hours; take a 76-hour fortnight and you're {h1(-F['bal'])} hours in advance. The calculator shows this as a separate line.</p>
<p><b>Casuals.</b> No paid annual leave at all. The casual loading in your hourly rate is meant to make up for it. You can ask for unpaid time off.</p>
'''

FAQ = [
    ('How much annual leave do I get per year in Australia?', '4 weeks for full-time and part-time employees under the National Employment Standards: 152 hours on a 38-hour week, or 80 hours on 20 hours a week. Some shiftworkers get 5 weeks. Casuals get no paid annual leave.'),
    ('How many hours of annual leave do I accrue per week?', f'Your weekly ordinary hours × 4 ÷ 52. On 38 hours that is {38*4/52:.2f} hours a week; on 20 hours it is {20*4/52:.2f} hours.'),
    ('Is leave loading always 17.5%?', 'No. Leave loading only applies if your award, enterprise agreement or contract includes it. 17.5% is the most common figure, and some awards (like General Retail) pay the higher of 17.5% or the penalty rates you would have earned.'),
    ('Is unused annual leave paid out when I resign?', 'Yes. Unused annual leave must be paid out whatever the reason you leave, at the amount you would have got if you had taken it, including loading where it would have applied.'),
    ('How is an annual leave payout taxed?', 'For resignation, dismissal or retirement, leave earned after 17 August 1993 is taxed at your marginal rate with your normal pay. After a genuine redundancy, invalidity or early retirement scheme, 32% is withheld from the leave and loading (ATO Schedule 7 from 1 July 2026).'),
    ('Can I cash out my annual leave?', 'Under most awards, yes: a signed written agreement each time, at least 4 weeks left afterwards, no more than 2 weeks in 12 months, and full pay for the leave cashed out.'),
    ('Do I accrue annual leave during probation?', 'Yes. Annual leave builds up from your first day, including any probation period.'),
    ('Does annual leave accrue while I am on leave?', 'It keeps building during paid annual leave, paid sick and carer\'s leave, long service leave and community service leave. It does not build during unpaid leave or unpaid parental leave.'),
    ('Who counts as a shiftworker for 5 weeks of leave?', 'Whoever your award or agreement defines as a shiftworker for the NES. Without an award or agreement, you need to work on a continuous 24/7 roster and regularly work Sundays and public holidays.'),
    ('Can my employer make me take annual leave?', 'Only if your award or agreement allows it, for example during a shutdown or when you have an excessive balance, and the direction must be reasonable. Award-free employees can be directed only if it is reasonable.'),
]

art += '<h2 id="faq" style="margin-top:22px">Frequently asked questions</h2>' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + f'''
<p class="note">Sources (checked {CHK}): <a href="https://www.fairwork.gov.au/leave/annual-leave" rel="nofollow">Fair Work Ombudsman – Annual leave</a>; <a href="https://www.fairwork.gov.au/leave/annual-leave/payment-for-annual-leave" rel="nofollow">Fair Work Ombudsman – Payment for annual leave</a>; <a href="https://www.fairwork.gov.au/leave/annual-leave/cashing-out-annual-leave" rel="nofollow">Fair Work Ombudsman – Cashing out annual leave</a>; <a href="https://www.fairwork.gov.au/tools-and-resources/library/K600359_Extra-week-of-annual-leave-for-shiftworkers" rel="nofollow">Fair Work Ombudsman – Extra week of annual leave for shiftworkers</a>; <a href="https://www.fairwork.gov.au/tools-and-resources/library/K600323_Calculating-annual-leave-loading" rel="nofollow">Fair Work Ombudsman – Calculating annual leave loading</a>; <a href="https://www.fairwork.gov.au/library/k600459_sick-leave-during-annual-leave" rel="nofollow">Fair Work Ombudsman – Sick leave during annual leave</a>; <a href="https://www.fairwork.gov.au/ending-employment/notice-and-final-pay/final-pay" rel="nofollow">Fair Work Ombudsman – Final pay</a>; <a href="https://www.fairwork.gov.au/newsroom/news/rules-and-entitlements-during-the-end-of-year-holiday-season" rel="nofollow">Fair Work Ombudsman – End-of-year holiday season</a>; <a href="https://library.fairwork.gov.au/award/?krn=MA000004" rel="nofollow">Fair Work Commission – General Retail Industry Award 2020 (clauses 17, 22, 28)</a>; <a href="https://www.ato.gov.au/tax-rates-and-codes/payg-withholding-schedule-7-tax-table-for-unused-leave-payments-on-termination-of-employment" rel="nofollow">ATO – Schedule 7, unused leave payments on termination (from 1 July 2026)</a>. Fair Work Act 2009, Part 2-2 Division 6 (annual leave). Examples calculated with this page's formula. General information only; your award, agreement or contract may give more.</p>'''

TITLE = 'Annual Leave Calculator Australia 2026 – Accrual, Loading & Payout'
DESC = 'Work out annual leave accrued (4 weeks a year, 5 for shiftworkers), its value with 17.5% loading, payout and tax when your job ends. Rules checked Dec 2026.'

out = build(P, TITLE, DESC, art, FAQ, form=form, calc=calc)
add_top(out, [('By', 'Hong Life Calculators'), ('Checked', CHK), ('Sources', 'Fair Work Ombudsman, Fair Work Commission, ATO')],
        [('how', 'How leave builds up'), ('table', 'Hours a year'), ('examples', 'Worked examples'), ('pay', 'Pay while on leave'),
         ('loading', '17.5% or penalties'), ('end', 'Payout and tax'), ('cash', 'Cashing out'), ('rules', 'Other rules'), ('faq', 'FAQ')],
        views=('#ex-table', 'en'))
print(out)
for k, v in [('A', A), ('B', B), ('C', C), ('D', D), ('E', E), ('F', F)]:
    print(k, {a: (round(b, 2) if isinstance(b, float) else b) for a, b in v.items()})
print('L1', L1, 'P1', P1, 'P2', P2)
