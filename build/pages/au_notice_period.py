"""Australia notice period calculator (enriched 2026-12-16). Australian English (en-AU), AUD.

Page formula (re-implemented below as notice()): NES minimum notice from s 117(3) of the Fair Work Act 2009 by
continuous service at the end of the day notice is given: not more than 1 year -> 1 week; more than 1 up to 3 years -> 2;
more than 3 up to 5 -> 3; more than 5 -> 4; plus 1 week if over 45 with at least 2 years' continuous service. Pay in lieu
= weeks x weekly pay at the full rate. New: reason the job ends (#why: dismissed / genuine redundancy / serious misconduct
/ casual / fixed-term end), employer size (#sb) and base weekly rate (#bw) for NES redundancy pay (FWO table), the ATO
genuine redundancy tax-free limit for 2026-27 ($13,598 + $6,801 per completed year; pay in lieu of notice may be part of a
genuine redundancy payment) and ETP withholding on the taxable part (32% under preservation age 60, 17% at 60+, Schedule 11
from 1 July 2026), and an optional date the notice is given (#nd) -> last day = notice date + weeks x 7 (notice runs
from the day after it is given).

Bugs fixed vs original (ids y, a, w kept):
- Boundaries were wrong: y<1?1:y<3?2:y<5?3:4 gave 2 weeks at exactly 1 year (law: 1), 3 weeks at exactly 3 years (law: 2)
  and 4 weeks at exactly 5 years (law: 3). Now y<=1?1:y<=3?2:y<=5?3:4.
- "Base notice" row said "1 weeks" for one week.
- Excluded employees (casuals, serious misconduct, fixed-term/task/season) got notice anyway; now 0 with the reason.
The calc is inline in this page only (no shared JS); grep of the original site found no other page with the same bug
(the redundancy-pay calculator already uses <=). Note: /au/redundancy-pay-calculator.html uses age>45 for the extra week,
this page uses age>=45 (an employee who has turned 45 is past 45, i.e. "over 45 years old" in s 117(3)(b)).

Official sources checked 16 December 2026:
- Fair Work Ombudsman, Notice of termination and redundancy pay fact sheet
  https://www.fairwork.gov.au/tools-and-resources/fact-sheets/minimum-workplace-entitlements/notice-of-termination-and-redundancy-pay :
  notice table and over-45 week; delivery (in person, last known address, pre-paid post, email/text if agreed); pay in
  lieu at full rate incl. incentive payments/bonuses, loadings, allowances, overtime, penalty rates; exclusions (casuals,
  set term/season, serious misconduct, trainees for set period, daily hire building/construction and meat, weekly hire
  meat seasonal); redundancy table 4/6/7/8/10/11/13/14/16/12 weeks at base rate; redundancy exclusions incl. small
  business < 15 employees (counting rules); FWC can reduce redundancy pay; FEG: up to 13 weeks unpaid wages, up to 5
  weeks pay in lieu of notice, up to 4 weeks redundancy per full year.
- FWO, Notice and final pay https://www.fairwork.gov.au/ending-employment/notice-and-final-pay : written notice stating
  last day and notice period; starts day after; employer chooses work / pay / combination; full amount incl. loadings
  etc.; probation still needs notice; continuous service counts unpaid leave (Joan example: 5 yrs 3 months incl. 12 months
  unpaid parental leave, 35 -> 4 weeks), not unauthorised absence; Gunter example (5 months, 1 week, notice Tue).
- FWO, Resignation https://www.fairwork.gov.au/ending-employment/resignation : notice runs from the day after; award/
  agreement/contract sets employee notice; casuals don't give notice; award-free: contract, else maybe reasonable notice;
  most awards: up to one week's wages deducted if 18+; verbal or written; employer can't refuse resignation; public
  holidays don't extend notice.
- FWO library K600464 Minimum employee notice & withholding final pay
  https://www.fairwork.gov.au/tools-and-resources/library/K600464_Minimum-employee-notice-withholding-final-pay :
  model term one week of award wages, over 18, no agreement to shorter notice, not unreasonable; no leave or over-award
  amounts; Teachers Award two weeks; Air Pilots none; under 18 needs parent/guardian written agreement.
- Fair Work Act 2009 (as made, legislation.gov.au) s 117(1)-(3), s 123(1)-(2): "over 45 years old", service measured at
  the end of the day the notice is given, "full rate of pay", exclusions.
- ATO, Schedule 11 (last updated 17 June 2026, payments from 1 July 2026)
  https://www.ato.gov.au/tax-rates-and-codes/payg-withholding-schedule-11-tax-table-for-employment-termination-payments :
  ETP cap $270,000; whole-of-income cap $180,000; 32% under preservation age, 17% at or over; 47% above cap; no TFN 47%;
  genuine redundancy tax-free $13,598 + $6,801 per completed year; payment in lieu of notice is a life benefit ETP.
- ATO, How ETP components are taxed (updated 5 June 2026)
  https://www.ato.gov.au/individuals-and-families/jobs-and-employment-types/working-as-an-employee/leaving-your-job/how-etp-components-are-taxed :
  payment in lieu of notice is a non-excluded ETP; 17% / 32% up to the smaller cap, 47% above.
- ATO, Leaving your job (print section) https://www.ato.gov.au/api/public/content/0-cf313bca-075b-488d-add7-de18930c23c7 :
  genuine redundancy payment may include payment in lieu of notice; concession only under age pension age.
- ATO, When you can withdraw your super
  https://www.ato.gov.au/individuals-and-families/super-for-individuals-and-families/super/withdrawing-and-using-your-super/super-withdrawal-options :
  preservation age 60 for anyone born from 1 July 1964 (so 60 for everyone under 60 today).
Not reachable today: FWO Final pay page and FWO Notice period sub-page (permission not granted), legislation.gov.au
current compilation (proxy 403; the as-made text was read via WebFetch).
Left out (not verified today): when final pay must be paid (award 7-day rule), the age pension age figure, award
resignation notice tables, current-compilation wording of s 117 if amended, exact Schedule 11 rounding.
"""
import sys
sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
import math
from datetime import date, timedelta

P = '/au/notice-period-calculator.html'
CHK = '16 December 2026'
RED = {1: 4, 2: 6, 3: 7, 4: 8, 5: 10, 6: 11, 7: 13, 8: 14, 9: 16}
TF0, TF1 = 13598, 6801


def aud(x):
    return ('−' if x < 0 else '') + '${:,.0f}'.format(abs(math.floor(x + 0.5)))


def base_weeks(y):
    return 1 if y <= 1 else 2 if y <= 3 else 3 if y <= 5 else 4


def notice(y, a, w, bw=None, why='dis', sb='big'):
    bw = w if bw is None else bw
    if why in ('cas', 'mis', 'fix'):
        return dict(n=0, piln=0, red=0)
    b = base_weeks(y)
    o = a >= 45 and y >= 2
    n = b + (1 if o else 0)
    piln = n * w
    r = dict(n=n, b=b, o=o, piln=piln, rate=0.17 if a >= 60 else 0.32)
    if why == 'red':
        fy = math.floor(y)
        rw = 0 if (sb == 'small' or fy < 1) else (12 if fy >= 10 else RED[fy])
        red = rw * bw
        lim = TF0 + TF1 * fy
        gr = piln + red
        tf = min(gr, lim)
        etp = gr - tf
        r.update(rw=rw, red=red, lim=lim, gr=gr, tf=tf, etp=etp, tax=round(etp * r['rate']))
    else:
        r.update(red=0, etp=piln, tax=round(piln * r['rate']))
    return r


A = notice(4, 47, 1600, 1500)                       # default
B = notice(1, 30, 1200)                             # exactly 1 year
C = notice(5, 50, 2000)                             # exactly 5 years
D = notice(8, 58, 2200, 2000, 'red')                # redundancy, 8 years
E = notice(3, 40, 5000, 5000, 'red')                # high earner, limit exceeded
F = notice(12, 62, 2500, 2500, 'red')               # 12 years, 62
G = notice(0.4, 22, 1100)                           # probation
H = notice(6, 52, 1800, 1700, 'red', 'small')       # small business
nd = date(2026, 12, 16)
LAST_A = nd + timedelta(days=7 * A['n'])

form = '''<form class="card" id="form" onsubmit="return false"><h2>Your numbers</h2><style>.money::before{content:"$"}</style><label class="f"><span>Years of continuous service</span><input id="y" inputmode="decimal" value="4"><small>With this employer, as at the day notice is given. 4 years 6 months = 4.5. Unpaid leave such as parental leave still counts.</small></label><label class="f"><span>Your age</span><input id="a" inputmode="decimal" value="47"></label><label class="f"><span>Weekly pay at your full rate</span><div class="money"><input id="w" inputmode="decimal" value="1,600"></div><small>What you would normally earn in a week, including regular overtime, penalties, loadings and allowances. Used for pay in lieu of notice.</small></label><label class="f"><span>How is the job ending?</span><select id="why"><option value="dis" selected>Employer is ending it (not redundancy)</option><option value="red">Genuine redundancy</option><option value="mis">Dismissed for serious misconduct</option><option value="cas">I'm a casual</option><option value="fix">Fixed-term, task or season contract has ended</option></select></label><label class="f"><span>Base weekly rate (for redundancy pay)</span><div class="money"><input id="bw" inputmode="decimal" value="1,500"></div><small>Ordinary hours at your base rate, without overtime, penalties or allowances.</small></label><label class="f"><span>Employer size</span><select id="sb"><option value="big" selected>15 or more employees</option><option value="small">Small business – fewer than 15</option></select></label><label class="f"><span>Date notice is given (optional)</span><input id="nd" type="date" value=""></label></form>'''

calc = r'''function calc(){const y=Math.max(0,num('y')),a=num('a'),w=num('w'),bw=num('bw'),why=$('why').value,sb=$('sb').value;
 if(why==='cas')return big('Minimum notice','None','Casual employees aren’t covered by NES notice')+kv([['Pay in lieu','$0'],['Check','Your award, agreement or contract may still set notice']]);
 if(why==='mis')return big('Minimum notice','None','No notice is needed for serious misconduct')+kv([['Pay in lieu','$0'],['Still owed','Wages for hours worked and unused annual leave']]);
 if(why==='fix')return big('Minimum notice','None','The contract simply ends on its set date')+kv([['Pay in lieu','$0'],['But','Ending it early, or a set term used to avoid notice, can be different']]);
 const b=y<=1?1:y<=3?2:y<=5?3:4,o=a>=45&&y>=2,n=b+(o?1:0),pl=n*w,rate=a>=60?.17:.32,wks=k=>k+(k===1?' week':' weeks');
 const rows=[['Base notice ('+(y<=1?'1 year or less':y<=3?'more than 1, up to 3 years':y<=5?'more than 3, up to 5 years':'more than 5 years')+')',wks(b)],['Over 45 with 2+ years: extra week',o?'Yes, +1 week':'No'],['Pay in lieu of all notice',aud(pl,0)]];
 const d=$('nd').value;if(d){const t=new Date(d+'T12:00:00');if(!isNaN(t)){t.setDate(t.getDate()+7*n);rows.push(['Last day if you work it out',t.toLocaleDateString('en-AU',{weekday:'short',day:'numeric',month:'short',year:'numeric'})])}}
 if(why==='red'){const fy=Math.floor(y),R=[0,4,6,7,8,10,11,13,14,16],rw=sb==='small'||fy<1?0:(fy>=10?12:R[fy]),rp=rw*bw,lim=13598+6801*fy,gr=pl+rp,tf=Math.min(gr,lim),etp=gr-tf;
  rows.push(['NES redundancy pay ('+wks(rw)+(sb==='small'?', small business':'')+')',aud(rp,0)],['Notice + redundancy',aud(gr,0)],['Tax-free limit 2026-27 ($13,598 + $6,801 × '+fy+')',aud(lim,0)],['Tax-free part',aud(tf,0),'pos'],['Taxable part (ETP)',aud(etp,0)],['Tax withheld on it ('+Math.round(rate*100)+'%)',aud(Math.round(etp*rate),0)],['About in hand',aud(gr-Math.round(etp*rate),0),'t']);
  return big('Minimum notice',wks(n),'or pay in lieu: '+aud(pl,0))+kv(rows)+'<p class="note">Tax-free treatment needs a genuine redundancy before age pension age. Unused annual leave is paid on top.</p>'}
 rows.push(['Tax withheld on pay in lieu ('+Math.round(rate*100)+'%, ETP)',aud(Math.round(pl*rate),0)],['About in hand',aud(pl-Math.round(pl*rate),0),'t']);
 return big('Minimum notice',wks(n),'or pay in lieu: '+aud(pl,0))+kv(rows)}'''

notice_rows = [
    ['Up to 1 year', '1 week', '1 week'],
    ['More than 1 year, up to 2 years', '2 weeks', '2 weeks'],
    ['2 years, up to 3 years', '2 weeks', '3 weeks'],
    ['More than 3 years, up to 5 years', '3 weeks', '4 weeks'],
    ['More than 5 years', '4 weeks', '5 weeks'],
]
red_rows = [[f'{k} year{"s" if k > 1 else ""}, less than {k+1}', f'{v} weeks', aud(v * 1500)] for k, v in RED.items()] + [['10 years or more', '12 weeks', aud(12 * 1500)]]

ex_rows = [
    ['4 years, age 47, $1,600 a week, dismissed', f"{A['n']} weeks", aud(A['piln']), '–', aud(A['tax'])],
    ['Exactly 1 year, age 30, $1,200', f"{B['n']} week", aud(B['piln']), '–', aud(B['tax'])],
    ['Exactly 5 years, age 50, $2,000', f"{C['n']} weeks", aud(C['piln']), '–', aud(C['tax'])],
    ['5 months on probation, age 22, $1,100', f"{G['n']} week", aud(G['piln']), '–', aud(G['tax'])],
    ['8 years, age 58, redundancy, $2,200 full / $2,000 base', f"{D['n']} weeks", aud(D['piln']), aud(D['red']), aud(D['tax'])],
    ['3 years, age 40, redundancy, $5,000 a week', f"{E['n']} weeks", aud(E['piln']), aud(E['red']), aud(E['tax'])],
    ['12 years, age 62, redundancy, $2,500', f"{F['n']} weeks", aud(F['piln']), aud(F['red']), aud(F['tax'])],
    ['6 years, age 52, redundancy at a small business, $1,800 / $1,700', f"{H['n']} weeks", aud(H['piln']), aud(H['red']), aud(H['tax'])],
]
assert G['n'] == 1 and B['n'] == 1 and C['n'] == 4 and A['n'] == 4

art = f'''
<h2 id="rules">How much notice the law gives you</h2>
<p>The National Employment Standards (NES) are the minimum rules that cover almost every employee in Australia. Section 117 of the Fair Work Act 2009 sets how much notice your employer must give before ending your job. It depends on two things: how long you've worked there without a break ("continuous service"), and whether you're over 45.</p>
{table(['Continuous service', 'Notice', 'If you are over 45'], notice_rows)}
<p class="note">The extra week for being over 45 only applies once you've completed 2 years. So a 50-year-old with 18 months' service still gets 2 weeks, not 3.</p>
<p>Watch the edges of each band. The law says "not more than 1 year" for the first band, so someone with exactly 12 months' service gets 1 week, not 2. Exactly 3 years is still 2 weeks, and exactly 5 years is still 3. Service is counted to the end of the day the notice is handed over, so one extra day can move you up a band. This page's calculator had these edges wrong before December 2026; it now follows the wording of the Act.</p>
<p>The calculator treats you as "over 45" once you've turned 45. The Act's words are "over 45 years old".</p>

<h2 id="examples">Worked examples</h2>
<p>Each row is what the calculator shows for those inputs. Tax is the amount withheld from the taxable part only, at 32% under 60 and 17% from 60.</p>
{table(['Situation', 'Notice', 'Pay in lieu', 'NES redundancy pay', 'Tax withheld'], ex_rows)}

<h3>Mark, 47, four years in a warehouse office</h3>
<p>Four years sits in the "more than 3, up to 5" band, so the base is 3 weeks. Mark is over 45 and has more than 2 years, which adds 1 week: <b>4 weeks</b>. If his manager tells him on Wednesday 16 December 2026, the notice starts on Thursday and his last day is Wednesday {LAST_A.day} January 2027. If they'd rather he left that day, they pay him 4 × $1,600 = {aud(A['piln'])}. These are the numbers the calculator opens with.</p>

<h3>Exactly one year, and exactly five</h3>
<p>Two people who land right on a boundary. Lily has been at a café for exactly 12 months when she's let go: 1 week, {aud(B['piln'])} if paid out. Raj, 50, has exactly 5 years: 3 weeks for service plus 1 for age, so 4 weeks, or {aud(C['piln'])}. One more day for Raj and the base would be 4 weeks, taking him to 5.</p>

<h3>Still on probation</h3>
<p>Probation doesn't switch off the NES. A 22-year-old five months into a new job who is told it isn't working out still gets 1 week's notice, or {aud(G['piln'])} instead. Unfair dismissal claims are a different matter, with their own qualifying periods – notice is owed either way.</p>

<h3>Redundancy after eight years</h3>
<p>Helen, 58, loses her role in a restructure. Her notice is 4 weeks plus the over-45 week: 5 weeks, paid out at her full weekly pay of $2,200, so {aud(D['piln'])}. Redundancy pay for 8 years is 14 weeks at her base rate of $2,000: {aud(D['red'])}. Together that's {aud(D['gr'])}. The 2026-27 tax-free limit for a genuine redundancy is $13,598 plus $6,801 for each completed year – {aud(D['lim'])} for her – so none of it is taxed. Her unused annual leave is paid on top of this.</p>

<h3>A high earner with three years</h3>
<p>Owen, 40, earns $5,000 a week. Notice is 2 weeks ({aud(E['piln'])}) and redundancy pay is 7 weeks ({aud(E['red'])}): {aud(E['gr'])} in total. His tax-free limit is $13,598 + 3 × $6,801 = {aud(E['lim'])}. The remaining {aud(E['etp'])} is taxed as an employment termination payment, with 32% withheld: about <b>{aud(E['tax'])}</b>.</p>

<h3>Over 60</h3>
<p>Graham, 62, after 12 years. Notice is 5 weeks; redundancy pay drops to 12 weeks once service reaches 10 years. On $2,500 a week that's {aud(F['piln'])} plus {aud(F['red'])}. His limit of {aud(F['lim'])} covers all of it. Had any part been over the limit, only 17% would be withheld, because he's past preservation age (60).</p>

<h3>Small business</h3>
<p>Nadia, 52, has 6 years at a family business with 9 staff. Notice still applies – 4 weeks plus 1, so {aud(H['piln'])} at $1,800 a week. NES redundancy pay doesn't, because the employer has fewer than 15 employees. Pick "Small business" in the calculator to see this.</p>

<h2 id="lieu">Working the notice or being paid out</h2>
<p>Your employer decides. They can have you work the whole notice period, pay you for it instead ("pay in lieu"), or mix the two – say, two weeks worked and two paid out. You can't insist on working it, and they can't pay you less than the full notice.</p>
<p>Pay in lieu isn't just your base rate. The Act says the "full rate of pay" for the hours you would have worked. The Fair Work Ombudsman lists what that includes: bonuses and incentive payments, loadings, allowances, overtime and penalty rates. If you normally earn $1,350 base plus $250 a week in regular weekend penalties, your notice is worked out on $1,600. That's why the calculator asks for two weekly figures.</p>
<p>One difference: if you work the notice, you keep building annual leave and other entitlements until the last day. If you're paid out, those stop on your last working day.</p>

<h2 id="writing">How notice must be given</h2>
<p>Notice from your employer has to be in writing. It should say what your last day is and how long the notice period is. It can be handed to you, left at your last known address, or sent there by pre-paid post. Email or text only counts if you've agreed to that and can easily read it.</p>
<p>The period starts the day after you're told. Get the letter on a Tuesday with one week's notice, and the week runs from Wednesday.</p>

<h2 id="who">Who doesn't get notice</h2>
<p>The NES notice rules don't apply to:</p>
<ul>
<li>casual employees;</li>
<li>people employed for a set period, a set task or a season, when that period ends – unless the fixed term was used mainly to dodge notice;</li>
<li>anyone dismissed for serious misconduct;</li>
<li>trainees employed only for a set period or the length of a training arrangement (apprentices still get notice);</li>
<li>daily hire workers in building and construction or meat slaughtering, and some weekly hire meat workers whose work depends on the season.</li>
</ul>
<p>Even with no notice, you're still owed wages for hours already worked and any unused annual leave.</p>

<h2 id="resign">If you're the one resigning</h2>
<p>The NES table is about notice from the employer. How much notice you have to give comes from your award, enterprise agreement or contract. Many awards use a service-based scale, but check yours – the Fair Work Ombudsman's pay and award tools show the exact clause. Casuals don't have to give notice. Award-free employees only have to give what their contract says, and if it says nothing, "reasonable notice" may apply.</p>
<p>What happens if you walk out early? Under most awards, your employer can hold back up to <b>one week's wages</b> from your final pay, but only if you're 18 or over, they didn't agree to a shorter notice, and it isn't unreasonable. They can only take award wages – not your annual leave payout, and not over-award pay. The Teachers Award allows up to two weeks; the Air Pilots Award allows nothing. If your employer tells you not to work the notice, nothing can be deducted.</p>
<p>Your resignation runs from the day after you give it. Your employer can't "reject" it. Public holidays during the period don't make it longer. Written notice with your last day on it saves arguments later.</p>

<h2 id="redundancy">Notice and redundancy pay together</h2>
<p>When your job goes because the employer no longer needs anyone to do it, you get notice and redundancy pay. Redundancy pay is based on your base rate only (no overtime or penalties), and needs at least 1 year of continuous service.</p>
{table(['Continuous service', 'Redundancy pay', 'Example at $1,500 base a week'], red_rows)}
<p>Redundancy pay drops from 16 weeks to 12 at 10 years. That's how the table in the Act reads. Small businesses with fewer than 15 employees (counting regular casuals and related companies) don't have to pay it, and the Fair Work Commission can reduce it if the employer finds you other acceptable work or truly can't pay.</p>
<p>If your employer goes broke, the government's Fair Entitlements Guarantee can cover up to 5 weeks of notice, up to 4 weeks of redundancy pay per full year of service and up to 13 weeks of unpaid wages.</p>

<h2 id="tax">How pay in lieu of notice is taxed</h2>
<p>The ATO treats pay in lieu of notice as an employment termination payment (ETP). It isn't added to your normal pay run. For 2026-27 your employer withholds 32% if you're under your preservation age, which is now 60 for anyone under 60, and 17% if you're 60 or older. Those rates include Medicare.</p>
<p>The concessional rate only applies up to a cap: the smaller of the ETP cap ($270,000 for 2026-27) and the whole-of-income cap ($180,000, less your other taxable income for the year). Above that, 47% is withheld. If you never gave your tax file number, 47% applies too.</p>
<p>With a genuine redundancy it's better. Notice pay can count as part of the genuine redundancy payment, which is tax-free up to $13,598 plus $6,801 per completed year of service in 2026-27. Only the amount over that is taxed as an ETP. The concession needs you to be under age pension age when the job ends.</p>
<p>Withholding isn't your final tax. It's settled in your tax return, and the ETP shows on your income statement.</p>

<h2 id="tips">Things that change the answer</h2>
<p><b>Unpaid leave.</b> Unpaid leave you were allowed to take, like parental leave, doesn't break your service. The Ombudsman's own example: 5 years and 3 months including 12 months of unpaid parental leave, age 35 – that's more than 5 years, so 4 weeks. Unauthorised absence doesn't count.</p>
<p><b>A better deal in writing.</b> Your contract, award or agreement can give more notice than the NES, never less. A senior contract with three months' notice beats the 4 or 5 weeks here.</p>
<p><b>Casual time first.</b> Years as a casual usually don't count toward notice service, even if you later went permanent with the same employer.</p>
<p>Honest advice: if you're offered pay in lieu, check that it's based on your full weekly earnings, not just base pay. That's the most common shortfall.</p>
'''

FAQ = [
    ('How much notice does my employer have to give in Australia?', 'Under the NES: 1 week for 1 year or less of service, 2 weeks for more than 1 up to 3 years, 3 weeks for more than 3 up to 5 years, and 4 weeks for more than 5 years. Add 1 week if you are over 45 with at least 2 years of service.'),
    ('How much notice after 5 years?', 'Exactly 5 years is 3 weeks (4 if you are over 45). Once you are past 5 years it is 4 weeks, or 5 weeks if you are over 45.'),
    ('Do I get an extra week of notice if I am over 45?', 'Yes, if you have at least 2 years of continuous service with the employer. With 18 months you get no extra week, whatever your age.'),
    ('How is pay in lieu of notice calculated?', 'Weeks of notice × what you would have earned in those weeks at your full rate, including overtime, penalties, loadings, allowances and bonuses you would have received. 4 weeks at $1,600 a week is $6,400.'),
    ('Is pay in lieu of notice taxed?', 'Yes. It is an employment termination payment. For 2026-27, 32% is withheld if you are under 60 and 17% if you are 60 or over, up to the cap. In a genuine redundancy it can be tax-free up to $13,598 plus $6,801 per completed year of service.'),
    ('How much notice do I need to give when I resign?', 'It is set by your award, enterprise agreement or contract, not the NES table. Casuals do not have to give notice. Check your award clause on the Fair Work Ombudsman website.'),
    ('Can my employer keep my pay if I don\'t give enough notice?', 'Under most awards, up to one week of award wages, if you are 18 or over, they did not agree to shorter notice and it is not unreasonable. They cannot keep your annual leave payout.'),
    ('Do I get notice during probation?', 'Yes. The NES notice applies from day one, so someone on probation with under a year of service gets 1 week or pay instead.'),
    ('Do casual employees get notice?', 'No, casuals are excluded from NES notice and do not have to give it either, unless their award, agreement or contract says otherwise.'),
    ('Does notice have to be in writing?', 'Notice from the employer does. It must state the last day and the notice period. A resignation can be verbal, but writing it down is safer.'),
]

art += '<h2 id="faq" style="margin-top:22px">Frequently asked questions</h2>' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + f'''
<p class="note">Sources (checked {CHK}): <a href="https://www.fairwork.gov.au/tools-and-resources/fact-sheets/minimum-workplace-entitlements/notice-of-termination-and-redundancy-pay" rel="nofollow">Fair Work Ombudsman – Notice of termination and redundancy pay fact sheet</a>; <a href="https://www.fairwork.gov.au/ending-employment/notice-and-final-pay" rel="nofollow">Fair Work Ombudsman – Notice and final pay</a>; <a href="https://www.fairwork.gov.au/ending-employment/resignation" rel="nofollow">Fair Work Ombudsman – Resignation</a>; <a href="https://www.fairwork.gov.au/tools-and-resources/library/K600464_Minimum-employee-notice-withholding-final-pay" rel="nofollow">Fair Work Ombudsman – Minimum employee notice and withholding final pay</a>; Fair Work Act 2009 ss 117, 119, 121 and 123 (<a href="https://www.legislation.gov.au/C2009A00028" rel="nofollow">Federal Register of Legislation</a>); <a href="https://www.ato.gov.au/tax-rates-and-codes/payg-withholding-schedule-11-tax-table-for-employment-termination-payments" rel="nofollow">ATO – Schedule 11, employment termination payments (from 1 July 2026)</a>; <a href="https://www.ato.gov.au/individuals-and-families/jobs-and-employment-types/working-as-an-employee/leaving-your-job/how-etp-components-are-taxed" rel="nofollow">ATO – How ETP components are taxed</a>; <a href="https://www.ato.gov.au/individuals-and-families/super-for-individuals-and-families/super/withdrawing-and-using-your-super/super-withdrawal-options" rel="nofollow">ATO – Preservation age</a>. Examples calculated with this page's formula. General information only; your award, agreement or contract may give more.</p>'''

TITLE = 'Notice Period Calculator Australia 2026 – NES Notice & Pay in Lieu'
DESC = 'Minimum notice under the NES (1–5 weeks), pay in lieu at your full rate, redundancy pay and 2026-27 tax on termination payments. Checked Dec 2026.'

out = build(P, TITLE, DESC, art, FAQ, form=form, calc=calc)
add_top(out, [('By', 'Hong Life Calculators'), ('Checked', CHK), ('Sources', 'Fair Work Ombudsman, Fair Work Act 2009, ATO')],
        [('rules', 'Notice table'), ('examples', 'Worked examples'), ('lieu', 'Pay in lieu'), ('writing', 'How notice is given'),
         ('who', 'Who gets no notice'), ('resign', 'Resigning'), ('redundancy', 'Redundancy pay'), ('tax', 'Tax'),
         ('tips', 'What changes the answer'), ('faq', 'FAQ')])
print(out, LAST_A)
for k, v in [('A', A), ('B', B), ('C', C), ('D', D), ('E', E), ('F', F), ('G', G), ('H', H)]:
    print(k, v)
