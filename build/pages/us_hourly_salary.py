"""US hourly to salary calculator (2026-12-10).
Page formula: weekly pay = wage x (min(hours,40) + overtime hours x multiplier); annual = weekly x paid weeks;
monthly = annual/12, semi-monthly = /24, biweekly = /26, weekly average = /52.
Calc changes: added overtime option (hours over 40 at 1.5x, FLSA) - before, 50 hours a week was paid at straight time;
added optional salary -> hourly check (the old description promised it but the form had no input); weekly/daily now
show the pay for a week actually worked (old: annual/52/5 mixed in unpaid weeks); hours per year + effective hourly rows.
Official figures checked Dec 10, 2026:
- DOL WHD Minimum Wage page: federal minimum wage $7.25 an hour effective July 24, 2009.
- DOL WHD State Minimum Wage Laws (updated Nov 5, 2026): CA $16.90, WA $17.13, DC $18.40 (adjusted July 1), NY $17.00
  (NYC, Nassau, Suffolk, Westchester) / $16.00 rest, CT $16.94, CO $15.16, AZ $15.15, IL $15.00, FL $15.00, MI $13.73
  (scheduled $15.00 on Jan 1, 2027), TX $7.25; AL, LA, MS, SC, TN have no state law -> federal $7.25. No other 2027 rate shown.
- DOL WHD Overtime page: non-exempt covered employees get at least 1.5x regular rate for hours over 40 in a workweek;
  workweek = fixed 168 hours (7 consecutive 24-hour periods); averaging over two or more weeks not permitted.
- DOL news release 26-716-NAT (May 14, 2026): technical amendment restores 2019 rule; standard salary level $684/week;
  HCE total annual compensation $107,432 (2024 rule vacated). $684 x 52 = $35,568 computed.
- DOL WHD tipped page (revised July 1, 2026): federal minimum cash wage $2.13, max tip credit $5.12, tipped = > $30/month in tips.
- OPM fact sheet 2,087-hour divisor (5 U.S.C. 5504(b)): 28-year cycle has 4 years of 262 workdays (2,096 h), 17 of 261
  (2,088 h), 7 of 260 (2,080 h). Weekday counts 2026/2027 = 261, 2028 = 260 computed from the calendar.
Left out (not verified on dol.gov today): 2027 rates for states other than Michigan, youth minimum wage, state daily-overtime rules.
"""
import sys; sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/us/hourly-to-salary-calculator.html'
CHK = 'December 10, 2026'


def pay(h, hw=40, wk=52, m=1.5):
    weekly = h * (min(hw, 40) + max(0, hw - 40) * m)
    return weekly * wk, weekly


def d0(x): return f'${x:,.0f}'
def d2(x): return f'${x:,.2f}'


WAGES = [15, 17, 20, 22, 25, 30, 35, 40, 50]
rows = []
for h in WAGES:
    y, w = pay(h)
    rows.append([f'<a href="/us/hourly/{h}.html">${h}</a>', d0(y), d0(y / 12), d0(y / 26), d0(w)])

Y25 = pay(25)[0]
PT = pay(18, 25)[0]; PT2 = pay(16, 20)[0]
V50 = pay(25, 40, 50)[0]; V48 = pay(25, 40, 48)[0]
OT, OTw = pay(20, 50); ST, _ = pay(20, 50, 52, 1); OT45 = pay(28, 45)[0]
MINF = pay(7.25)[0]
STATES = [('Federal (and states with no higher rate, e.g. Texas)', 7.25), ('Michigan, 2026', 13.73), ('Michigan, from Jan 1, 2027', 15.00),
          ('Florida / Illinois', 15.00), ('Colorado', 15.16), ('New York outside NYC area', 16.00), ('California', 16.90),
          ('Connecticut', 16.94), ('New York City, Nassau, Suffolk, Westchester', 17.00), ('Washington', 17.13), ('District of Columbia', 18.40)]
srows = [[n, d2(r), d0(r * 2080), d0(r * 2080 / 12)] for n, r in STATES]
EX_W = 684; EX_Y = 684 * 52
EX_H40 = EX_Y / 2080; EX_H50 = EX_Y / 2600
HRS = [['2,080', '260 weekdays × 8', d0(25 * 2080), 'The usual rule of thumb; also 2028'],
       ['2,087', 'Federal government average (OPM)', d0(25 * 2087), 'Used to turn federal salaries into hourly rates'],
       ['2,088', '261 weekdays × 8', d0(25 * 2088), '2026 and 2027 both have 261 weekdays'],
       ['2,096', '262 weekdays × 8', d0(25 * 2096), 'Happens about 4 years in every 28']]
assert round(Y25) == 52000 and round(OT) == 57200

form = '''<form class="card" id="form" onsubmit="return false"><h2>Your numbers</h2><label class="f"><span>Hourly wage</span><div class="money"><input id="h" inputmode="decimal" value="25"></div></label><label class="f"><span>Hours per week</span><input id="hw" inputmode="decimal" value="40"></label><label class="f"><span>Paid weeks per year</span><input id="wk" inputmode="decimal" value="52"><small>52 if you get paid vacation and holidays; fewer if time off is unpaid.</small></label><label class="f"><span>Hours over 40 a week</span><select id="ot"><option value="1.5" selected>Paid at 1.5× (overtime, non-exempt)</option><option value="1">Paid at the normal rate</option></select></label><label class="f"><span>Compare a salary offer (optional)</span><div class="money"><input id="sal" inputmode="decimal" value="" placeholder="e.g. 60,000"></div><small>Shows what that salary works out to per hour at the hours and weeks above.</small></label></form>'''

calc = '''function calc(){const h=num('h'),hw=num('hw'),wk=num('wk'),m=$('ot')?parseFloat($('ot').value)||1:1,sal=$('sal')?num('sal'):0;
 const reg=Math.min(hw,40),ot=Math.max(0,hw-40),w=h*(reg+ot*m),y=w*wk,hy=hw*wk;
 const sh=sal>0&&hy>0?big('That salary per hour',usd2(sal/hy),usd(sal,0)+' ÷ '+hy.toLocaleString('en-US')+' hours'):'';
 if(y<=0)return sh+big('Annual salary',usd(0),'Enter your wage');
 const rows=[['Monthly',usd(y/12,0)],['Semi-monthly (24 paychecks)',usd(y/24,0)],['Biweekly (26 paychecks)',usd(y/26,0)],['Pay in a week you work',usd(w,0)]];
 if(wk<52)rows.push(['Weekly average over 52 weeks',usd(y/52,0)]);
 rows.push(['Per day (5-day week)',usd(w/5,0)],['Hours paid per year',hy.toLocaleString('en-US')]);
 if(ot>0)rows.push(['Overtime hours a week',ot+' h at '+(m>1?usd2(h*m)+' (1.5×)':'normal rate')],['Average per hour worked',usd2(y/hy)]);
 rows.push(['Federal minimum wage check',h>=7.25?'At or above $7.25':'Below $7.25','t']);
 return big('Annual salary',usd(y,0),usd2(h)+'/hour × '+hw+' h × '+wk+' weeks'+(ot>0&&m>1?' with overtime':''))+kv(rows)+sh}'''

art = f'''
<h2 id="short">$X an hour is how much a year?</h2>
<p>Multiply the hourly wage by <b>2,080</b>. That's 40 hours a week for 52 weeks, the number most US employers, job boards and HR departments use. So $20 an hour is $41,600 a year, and $25 an hour is $52,000.</p>
<p>A faster mental shortcut: double the hourly rate and add three zeros. $25 becomes "50,000," which is close enough when you're reading a job ad. It runs about 4% low, because it uses 2,000 hours instead of 2,080.</p>
<h3 id="examples-h">Common hourly wages, full time (40 hours, 52 paid weeks)</h3>
<div id="examples">{table(['Hourly', 'Per year', 'Per month', 'Biweekly check', 'Per week'], rows)}</div>
<p>These are gross numbers, before federal and state income tax, Social Security, Medicare and any 401(k) or health premiums come out. To see what lands in your bank account, run the result through the <a href="/us/paycheck-calculator.html">paycheck calculator</a>. Each hourly amount above links to its own page with take-home pay by state.</p>

<h2 id="paychecks">Monthly, biweekly or weekly: why the checks look different</h2>
<p>The yearly total is the same. Only the slicing changes. A $52,000 job pays:</p>
{table(['How often you get paid', 'Paychecks a year', 'Each check (gross)'], [
    ['Weekly', '52', d0(Y25 / 52)], ['Biweekly (every other Friday, say)', '26', d0(Y25 / 26)],
    ['Semi-monthly (15th and last day)', '24', d0(Y25 / 24)], ['Monthly', '12', d0(Y25 / 12)]])}
<p>People mix up biweekly and semi-monthly all the time. Biweekly means every two weeks, so 26 checks. Semi-monthly means twice a month, so 24 checks, each one a bit bigger. If you budget by the month and you're paid biweekly, plan on two checks a month. Twice a year a third one shows up, and that's a nice cushion rather than money you already spent.</p>
<p>Monthly pay is not "weekly pay × 4." A month averages about 4.33 weeks. $1,000 a week is $52,000 a year, which is $4,333 a month, not $4,000. That missing $333 is where a lot of tight budgets go wrong.</p>

<h2 id="parttime">Part-time and unpaid time off</h2>
<p>Hourly pay follows the hours. Someone earning $18 an hour for 25 hours a week makes {d0(PT)} a year. At $16 an hour and 20 hours a week it's {d0(PT2)}. Put your real weekly hours in the calculator. If your schedule changes from week to week, use an average from your last two or three months of pay stubs.</p>
<p>Paid weeks matter just as much. Many hourly jobs don't pay for vacation or for the plant shutting down over the holidays. At $25 an hour and 40 hours:</p>
{table(['Paid weeks', 'What it means', 'Per year'], [
    ['52', 'Vacation and holidays are paid', d0(Y25)], ['50', 'Two weeks off without pay', d0(V50)], ['48', 'Four weeks unpaid (seasonal gaps, school breaks)', d0(V48)]])}
<p>Two unpaid weeks cost {d0(Y25 - V50)}. Keep that in mind when you compare an hourly job with a salaried one that includes paid time off. Federal law doesn't require private employers to give paid vacation or paid holidays, so it really does vary job to job.</p>

<h2 id="overtime">Overtime: hours over 40 at 1.5×</h2>
<p>Under the Fair Labor Standards Act (FLSA), the main federal wage law, a covered worker who isn't exempt has to get at least <b>1.5 times</b> the regular rate for every hour over 40 in a workweek. That's "time and a half."</p>
<p>Take $20 an hour and 50 hours a week. The first 40 hours pay $800. The other 10 pay $30 each, so $300. That's {d0(OTw)} a week and {d0(OT)} a year. Paid at straight time, the same hours would come to only {d0(ST)}, so overtime adds {d0(OT - ST)}. Another one: $28 an hour for 45 hours a week is {d0(OT45)} a year.</p>
<p>The calculator applies 1.5× to hours over 40 by default. Switch it to "normal rate" if you're exempt or if your extra hours aren't regular. A few details catch people out:</p>
<ul><li>The workweek is a fixed block of 168 hours (seven 24-hour days). It can start on any day, but it can't move around.</li>
<li>Weeks can't be averaged. 30 hours one week and 50 the next means 10 hours of overtime, even though it averages 40.</li>
<li>Federal law doesn't require extra pay for weekends, holidays or long single days. Some states have their own daily overtime rules, so check your state labor department if you often work 10-hour shifts.</li></ul>
<p>Want to price a single week with overtime, double time or a different rate? The <a href="/us/overtime-pay-calculator.html">overtime pay calculator</a> does that.</p>

<h2 id="minimum">Minimum wage in 2026: federal and state</h2>
<p>The federal minimum wage is <b>$7.25</b> an hour and hasn't changed since July 24, 2009. Full time, that's {d0(MINF)} a year. Most workers earn more because their state sets a higher floor, and when both apply, the employer has to pay the higher one.</p>
<p>Rates below are from the Department of Labor's state table, last updated November 5, 2026, turned into yearly pay at 2,080 hours.</p>
{table(['Where', 'Hourly minimum', 'Full-time year', 'Per month'], srows)}
<p>Alabama, Louisiana, Mississippi, South Carolina and Tennessee have no state minimum wage law, so the federal $7.25 applies to covered jobs there. Michigan is the one state on the DOL page with a scheduled change: it goes to $15.00 on January 1, 2027. Other states usually announce their January raises late in the year, and we only list them once the DOL table shows them. Some cities and counties also set their own, higher minimums.</p>
<p>Tipped jobs work differently. Federally, an employer can pay a tipped worker (someone who gets more than $30 a month in tips) a cash wage of $2.13 and count tips toward the rest, as long as the total reaches at least $7.25 an hour. Many states don't allow that, or allow less of it.</p>

<h2 id="exempt">Salaried and exempt: when overtime doesn't apply</h2>
<p>"Exempt" means the overtime rule doesn't cover you. For most office, manager and professional jobs, an employer can only treat you as exempt if you're paid a salary of at least <b>$684 a week</b>, which is {d0(EX_Y)} a year, and your actual duties fit the exemption. Highly paid employees making $107,432 or more in total have a simpler test.</p>
<p>These are the current numbers. The Department of Labor raised the threshold in 2024, a court threw that rule out, and in May 2026 the department formally put the 2019 figures back in the regulations.</p>
<p>Here's why the hourly view helps. {d0(EX_Y)} for 40 hours a week is {d2(EX_H40)} an hour. The same salary for 50 hours a week is {d2(EX_H50)} an hour. If a salaried offer expects long weeks, type the salary into the "compare a salary offer" box with your real hours and see what you'd really be paid per hour.</p>
<p>A job title alone doesn't make someone exempt. An "assistant manager" who mostly runs a register may still be owed overtime. If you're unsure, the Wage and Hour Division handles these questions for free.</p>

<h2 id="hours">2,080 hours, or 2,088? How many work hours are in a year</h2>
<p>2,080 assumes the year is exactly 52 weeks. It isn't. A normal year has 365 days, which is 52 weeks plus one day, and leap years have two extra days. So a year can have 260, 261 or 262 weekdays.</p>
{table(['Hours', 'Where it comes from', '$25 an hour × hours', 'Note'], HRS)}
<p>For an hourly worker who's paid for every weekday, including paid holidays, a 261-weekday year like 2026 or 2027 is 2,088 hours. At $25 that's $200 more than the 2,080 estimate. Salaried pay doesn't change, because the yearly amount is fixed and simply split into paychecks.</p>
<p>The federal government sidesteps this by using 2,087 hours, the average over the 28-year cycle after which the calendar repeats. For an everyday estimate, 2,080 is fine. Just know that it's slightly low.</p>

<h2 id="tips">Comparing jobs: what we'd actually check</h2>
<p>Hourly pay is easy to compare and easy to get wrong. When we compare an hourly offer with a salaried one, we look at three things besides the rate.</p>
<p>First, paid time off. A $25 hourly job with no paid vacation at 50 weeks pays {d0(V50)}. A $52,000 salary with three paid weeks off is worth more than it first looks.</p>
<p>Second, guaranteed hours. "Up to 40 hours" can mean 28 in a slow month. Ask what a typical week was for the last few months.</p>
<p>Third, benefits. Employer health coverage and a 401(k) match can be worth thousands a year. They don't show up in this calculator, but they should show up in your decision.</p>
'''

FAQ = [
    ('How much is $25 an hour a year?', f'$52,000 before taxes at 40 hours a week and 52 paid weeks. That is $4,333 a month, $2,000 every two weeks or $1,000 a week.'),
    ('How much is $20 an hour a year?', '$41,600 full time (2,080 hours). Per month that is $3,467, and each biweekly check is $1,600 before taxes.'),
    ('How much is $15 an hour a year?', '$31,200 for 40 hours a week all year. At 30 hours a week it is $23,400.'),
    ('How much is $30 an hour annually?', '$62,400 a year, about $5,200 a month or $2,400 every two weeks, before taxes.'),
    ('How much is $50 an hour a year?', '$104,000 full time. With two unpaid weeks off it drops to $100,000.'),
    ('How many work hours are in a year?', '2,080 is the standard number (40 × 52). Counting real weekdays, 2026 and 2027 have 261 each, or 2,088 hours. Some years have 262 weekdays (2,096 hours).'),
    ('How do I convert a salary to an hourly rate?', 'Divide the salary by the hours you work in a year. $60,000 ÷ 2,080 = $28.85 an hour. If the job really takes 45 hours a week, divide by 2,340 instead: $25.64.'),
    ('How is overtime calculated?', 'Non-exempt workers covered by the FLSA get at least 1.5 times their regular rate for hours over 40 in a workweek. At $20 an hour, 50 hours a week pays $1,100, or $57,200 a year.'),
    ('What is the federal minimum wage in 2026?', '$7.25 an hour, unchanged since July 24, 2009. Full time it is $15,080 a year. Most states set a higher minimum, and the higher rate applies.'),
    ('What is the salary threshold for exempt employees?', f'$684 a week ({d0(EX_Y)} a year) for the executive, administrative and professional exemptions, plus a duties test. The highly compensated employee level is $107,432.'),
]

art += '<h2 id="faq" style="margin-top:22px">Frequently asked questions</h2>' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + f'''
<p class="note">Sources (checked {CHK}): <a href="https://www.dol.gov/agencies/whd/minimum-wage" rel="nofollow">US Department of Labor – Minimum wage</a>; <a href="https://www.dol.gov/agencies/whd/minimum-wage/state" rel="nofollow">DOL – State minimum wage laws (updated November 5, 2026)</a>; <a href="https://www.dol.gov/agencies/whd/state/minimum-wage/tipped" rel="nofollow">DOL – Minimum wages for tipped employees</a>; <a href="https://www.dol.gov/agencies/whd/overtime" rel="nofollow">DOL – Overtime pay</a>; <a href="https://www.dol.gov/newsroom/releases/whd/whd20260514" rel="nofollow">DOL news release, May 14, 2026 – exemption salary levels</a>; <a href="https://www.opm.gov/policy-data-oversight/pay-leave/pay-administration/fact-sheets/computing-hourly-rates-of-pay-using-the-2087-hour-divisor/" rel="nofollow">OPM – 2,087-hour divisor</a>. Examples calculated with this page’s formula. Gross pay before taxes; not legal or tax advice.</p>'''

TITLE = 'Hourly to Salary Calculator 2026 – $X an Hour Is How Much a Year?'
DESC = '$25 an hour is $52,000 a year (2,080 hours). Convert any wage to monthly, biweekly and weekly pay, with overtime, part-time hours and 2026 minimum wages.'

if __name__ == '__main__':
    print(rows, PT, PT2, V50, V48, OT, ST, OT45, MINF, EX_Y, EX_H40, EX_H50, srows, sep='\n')
    out = build(P, TITLE, DESC, art, FAQ, form=form, calc=calc)
    add_top(out, [('By', 'Hong Life Calculators'), ('Checked', CHK), ('Sources', 'US Department of Labor, OPM')],
            [('form', 'Calculator'), ('short', 'Common wages per year'), ('paychecks', 'Monthly vs biweekly'),
             ('parttime', 'Part-time & unpaid time off'), ('overtime', 'Overtime'), ('minimum', '2026 minimum wages'),
             ('exempt', 'Salaried & exempt'), ('hours', 'Hours in a year'), ('tips', 'Comparing jobs'), ('faq', 'FAQ')],
            'On this page', ('#examples', 'en'))
    print(out)
