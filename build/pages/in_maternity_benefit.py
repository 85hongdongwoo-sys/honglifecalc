"""India maternity benefit calculator (enriched 2026-12-11). Indian English, Rs with lakh grouping.

Page formula (re-implemented below as mb()): average daily wage = monthly wages x 12 / 365 (calendar-day basis), or, if
the user enters the days actually worked in the last three calendar months, 3 x monthly wages / those days (the method in
the Explanation to s.60 of the Code); raised to the minimum daily wage if the user enters one. Weeks: 26 (birth, fewer than
two surviving children), 12 (two or more surviving children), 12 (adopting / commissioning mother), 6 (miscarriage or
medical termination, s.65(1)), 2 (tubectomy, s.65(2)). Benefit = daily wage x weeks x 7. Medical bonus Rs 3,500 added for a
birth when the employer gives no free pre-natal and post-natal care. Eligibility warning if fewer than 80 days worked in the
12 months before expected delivery (birth and adoption).

Calc changes vs original (input ids w, k kept): added type of leave (ty), days actually worked in last 3 months (dw),
minimum daily wage floor (mw), days worked in last 12 months (d80) with the 80-day check, free-care checkbox (care) with the
Rs 3,500 medical bonus, the 8/6-week pre-delivery limit and the benefit expressed in months of salary. Original formula
(monthly x 12/365 x weeks x 7, 12 weeks if 2+ children) was right for the calendar-day basis and is kept as the default.

Official sources checked 11 December 2026:
- Ministry of Labour & Employment notification S.O. 5319(E), 21 Nov 2025, https://labour.gov.in/sites/default/files/e-_noti-ss_0.pdf :
  Code on Social Security, 2020 ss.1-14, 17-141, 144-163 and items 1, 2, 4-9 of s.164(1) in force from 21 Nov 2025
  (Chapter VI = ss.59-68 is inside 17-141; item 5 of s.164(1) = Maternity Benefit Act, 1961, so that Act is repealed;
  item 3 = EPF Act is not yet repealed).
- PIB / MoLE release 21 Nov 2025, https://labour.gov.in/sites/default/files/pib2192463.pdf : four Labour Codes in force from
  21 Nov 2025; during transition relevant provisions of existing Acts' rules continue.
- Code on Social Security, 2020 (Act 36 of 2020), India Code, https://www.indiacode.nic.in/bitstream/123456789/16823/1/aA2020-36.pdf :
  s.2(13) commissioning mother; s.2(43) maternity benefit; s.2(88) wages (basic + DA + retaining allowance; 50% rule);
  s.59 no work for six weeks after delivery/miscarriage/MTP, may refuse arduous work in the month before that;
  s.60(1) average daily wage for actual absence; Explanation: average of wages for days actually worked in the three calendar
  months before absence, subject to minimum wage under Code on Wages; s.60(2) 80 days in 12 months before expected delivery,
  laid-off days and paid holidays count; s.60(3) 26 weeks, max 8 before delivery; proviso two or more surviving children 12
  weeks, max 6 before; s.60(4) adopting mother of child under 3 months / commissioning mother 12 weeks from handover;
  s.60(5) work from home after the benefit if nature of work allows, on mutually agreed terms; s.61 continues until ESI
  maternity benefit qualifies under s.32; s.62 notice, advance payment for pre-delivery period, rest within 48 hours of proof;
  s.63 death -> nominee/legal representative; s.64 medical bonus Rs 3,500 or amount notified by Centre if no free pre-natal
  and post-natal care; s.65 miscarriage/MTP 6 weeks, tubectomy 2 weeks, illness up to one month extra; s.66 two nursing breaks
  until child is 15 months; s.67 creche for 50+ employees, four visits a day, inform women at appointment; s.68 no dismissal
  during absence; First Schedule: Chapter VI applies to factories, mines, plantations (incl. Government) and every shop or
  establishment with ten or more employees.
- Social Security (Central) Rules, 2026, G.S.R. 344(E), 8 May 2026 (gazette copy:
  https://prsindia.org/files/bills_acts/bills_parliament/2026/Social_Security_(Central)_Rules_2026.pdf ; egazette
  https://egazette.gov.in/WriteReadData/2026/272366.pdf could not be opened from here): r.19(1) ESI contributions 3.25%
  employer / 0.75% employee; r.22(3) ESI maternity benefit: 70 days' contributions in two preceding contribution periods,
  26 weeks (max 8 before), 12 weeks for 2+ surviving children (max 6 before), 12 weeks adoption/commissioning, 6 weeks
  miscarriage/MTP, up to one month sickness, daily rate = standard benefit rate (wages / days paid in contribution period);
  r.22(4) confinement expenses Rs 15,000 per case where ESI facilities are not available, two confinements only;
  r.35 Form X certificate (doctor, ASHA or ANM), Form XI notice and nominee, s.65 wages within 48 hours of Form X, medical
  bonus paid with the maternity benefit; r.36 two 15-minute nursing breaks + up to 15 minutes travel; r.37 creche for 50+
  employees, children under six, within one kilometre, 10 sq ft per child, creche allowance not less than Rs 500 per month
  per child for two children if no creche; r.38-39 Form XII, XIII-A, XIII-B; Inspector-cum-Facilitator order within 45 days.
Left out (could not verify on an official site today): ESI wage ceiling for coverage (esic.gov.in unreachable), state minimum
wages, income-tax treatment of the benefit, any state-level rules, Maternity Benefit Act immigrant-woman exception.
"""
import sys
sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/in/maternity-benefit-calculator.html'
CHK = '11 December 2026'


def jsround(x):
    import math
    return math.floor(x + 0.5)


def ind(x):
    s = str(int(jsround(abs(x))))
    if len(s) > 3:
        h, t = s[:-3], s[-3:]
        parts = []
        while len(h) > 2:
            parts.insert(0, h[-2:]); h = h[:-2]
        if h: parts.insert(0, h)
        s = ','.join(parts) + ',' + t
    return ('−' if x < 0 else '') + '₹' + s


def mb(w, k=0, ty='b', dw=0, mw=0, care=False):
    d = w * 3 / dw if dw > 0 else w * 12 / 365
    if mw > 0 and d < mw:
        d = mw
    if ty == 'a': wk, pre = 12, 0
    elif ty == 'm': wk, pre = 6, 0
    elif ty == 't': wk, pre = 2, 0
    else: wk, pre = (12, 6) if k >= 2 else (26, 8)
    days = wk * 7; ben = d * days
    bonus = 3500 if ty == 'b' and not care else 0
    return dict(d=d, wk=wk, pre=pre, days=days, ben=ben, bonus=bonus, tot=ben + bonus, months=ben / w if w else 0)


D = mb(40000)

amt_rows = []
for w in [15000, 25000, 40000, 60000, 100000, 150000]:
    a = mb(w); b = mb(w, k=2)
    amt_rows.append([ind(w), ind(a['d']), ind(a['ben']), ind(a['tot']), ind(b['ben']), ind(b['tot'])])

case_rows = []
for lab, kw in [('First or second child', dict()), ('Third child onward (2+ surviving)', dict(k=2)),
                ('Adopting mother, baby under 3 months', dict(ty='a')), ('Commissioning mother (surrogacy)', dict(ty='a')),
                ('Miscarriage or medical termination', dict(ty='m')), ('Tubectomy operation', dict(ty='t'))]:
    r = mb(40000, **kw)
    case_rows.append([lab, f"{r['wk']} weeks ({r['days']} days)", (f"{r['pre']} weeks" if r['pre'] else '–'), ind(r['ben']),
                      ind(r['bonus']) if r['bonus'] else '–', ind(r['tot'])])

# days-worked method vs calendar-day method
DW1 = mb(40000, dw=78); DW2 = mb(40000, dw=92)
# low wage with a minimum-wage floor entered by the user (illustration with a figure the reader types in)
LOW = mb(12000); LOWF = mb(12000, mw=500)
ILL = mb(40000)['d'] * 30

form = '''<form class="card" id="form" onsubmit="return false"><h2>Your numbers</h2><p style="margin:0 0 8px"><a href="/hi/maternity-benefit-calculator.html" hreflang="hi">हिन्दी में देखें</a></p><style>.money::before{content:"₹"}</style><label class="f"><span>Monthly wages (basic + DA)</span><div class="money"><input id="w" inputmode="decimal" value="40,000"></div><small>“Wages” under the Code: basic pay, dearness allowance and retaining allowance. HRA, overtime and bonus are left out.</small></label><label class="f"><span>What is the leave for?</span><select id="ty"><option value="b" selected>Childbirth</option><option value="a">Adoption (baby under 3 months) or commissioning mother</option><option value="m">Miscarriage or medical termination of pregnancy</option><option value="t">Tubectomy operation</option></select></label><label class="f"><span>Surviving children before this birth</span><input id="k" inputmode="decimal" value="0"><small>Two or more means 12 weeks instead of 26.</small></label><label class="f"><span>Days actually worked in the last 12 months</span><input id="d80" inputmode="decimal" value="200"><small>You need at least 80 days before the expected delivery date. Lay-off days and paid holidays count.</small></label><label class="f"><span>Days actually worked in the last 3 calendar months (optional)</span><input id="dw" inputmode="decimal" value="" placeholder="leave blank = monthly wage × 12 ÷ 365"><small>Fill this to use the law’s method: wages of those 3 months ÷ days worked.</small></label><label class="f"><span>Minimum daily wage that applies to you (optional)</span><div class="money"><input id="mw" inputmode="decimal" value="" placeholder="0"></div><small>The daily rate can’t be lower than the minimum wage under the Code on Wages.</small></label><label class="chk"><input type="checkbox" id="care"> My employer gives free pre-natal and post-natal care</label></form>'''

calc = '''function calc(){const m=num('w'),k=num('k'),ty=$('ty')?$('ty').value:'b',dw=num('dw'),mw=num('mw'),d80e=$('d80'),d80=d80e&&String(d80e.value).trim()!==''?num('d80'):80,care=$('care')&&$('care').checked;
 let d=dw>0?m*3/dw:m*12/365,fl=false;if(mw>0&&d<mw){d=mw;fl=true}
 let wk,pre;if(ty=='a'){wk=12;pre=0}else if(ty=='m'){wk=6;pre=0}else if(ty=='t'){wk=2;pre=0}else{wk=k>=2?12:26;pre=k>=2?6:8}
 const days=wk*7,ben=d*days,bonus=(ty=='b'&&!care)?3500:0,tot=ben+bonus;
 const elig=(ty=='b'||ty=='a')?d80>=80:true;
 const rows=[[L.d+(dw>0?' (3-month wages ÷ '+dw+' days)':' (monthly × 12 ÷ 365)')+(fl?' – raised to minimum wage':''),R(d)],['Paid days',days+' days ('+wk+' weeks)'],['Benefit for the leave',R(ben),'pos'],['Medical bonus',bonus?R(bonus):(ty=='b'?'none – free care given':'not for this type of leave')]];
 if(pre)rows.push(['Most you can take before delivery',pre+' weeks']);
 if(m>0)rows.push(['Same as about',(ben/m).toFixed(1)+' months of wages']);
 return big(L.b,R(tot),wk+' '+L.w+(ty=='m'?' · miscarriage leave':ty=='t'?' · tubectomy leave':ty=='a'?' · from the day the baby is handed over':''))+kv(rows)+(elig?'':'<p class="note">Fewer than 80 days worked in the 12 months before the expected delivery: the Code does not give maternity benefit in that case (unless you are covered by ESI, which has its own 70-day test).</p>')}'''

TB = lambda i, h, r: f'<div id="{i}">{table(h, r)}</div>'

art = f'''
<p>Under the Code on Social Security, 2020 – in force since 21 November 2025 and replacing the Maternity Benefit Act, 1961 – a woman gets <b>26 weeks</b> of maternity benefit at her average daily wage, with up to 8 weeks before delivery. From the third child (two or more surviving children) it is 12 weeks, and adopting or commissioning mothers also get 12 weeks. On ₹40,000 a month that is about {ind(D['ben'])}, plus a ₹3,500 medical bonus if the employer gives no free pre- and post-natal care.</p>

<h2 id="rules">The 2026 rules in one table</h2>
<p>All of these come from Chapter VI of the Code (sections 59 to 68) and the Social Security (Central) Rules, 2026, notified on 8 May 2026. The 1961 Act is gone, but most of its numbers carried over, so a lot of older advice online is still roughly right.</p>
{table(['Rule', 'What the law says (checked {})'.format(CHK)], [
    ['Paid leave, first and second child', '26 weeks, of which at most 8 weeks before the expected delivery'],
    ['Paid leave with two or more surviving children', '12 weeks, at most 6 weeks before delivery'],
    ['Adopting mother (baby under 3 months) or commissioning mother', '12 weeks from the day the baby is handed over'],
    ['Who qualifies', 'at least 80 days actually worked in the 12 months before the expected delivery'],
    ['Daily rate', 'average daily wage of the 3 calendar months before the leave, never below the minimum wage'],
    ['Medical bonus', '₹3,500 if the employer does not give free pre-natal and post-natal care'],
    ['Miscarriage or medical termination', '6 weeks’ leave with wages'],
    ['Tubectomy', '2 weeks’ leave with wages'],
    ['Illness from pregnancy, delivery or miscarriage', 'up to 1 extra month with wages'],
    ['Nursing breaks', 'two a day, 15 minutes each, until the child is 15 months old'],
    ['Creche', 'required where there are 50 or more employees; four visits a day'],
    ['Who must pay', 'factories, mines, plantations, and shops or establishments with 10 or more employees'],
])}

<h2 id="how">How the amount is worked out</h2>
<p>Start with a number. Priya earns ₹40,000 a month in basic pay plus DA. Spread over a year, that is ₹4,80,000 ÷ 365 = {ind(D['d'])} a day. Twenty-six weeks are 182 days. So her maternity benefit is {ind(D['d'])} × 182 = <b>{ind(D['ben'])}</b>. Her company gives no free check-ups, so the ₹3,500 medical bonus brings it to {ind(D['tot'])}.</p>
<p>That is the whole formula: <i>average daily wage × number of days on leave</i>, plus the bonus when it applies. The benefit is paid for every calendar day of the leave, Sundays included, which is why 26 weeks means 182 days and not 156 working days.</p>
<p>The one tricky part is the <b>average daily wage</b>. The Code defines it as the average of what you earned for the days you actually worked in the three calendar months just before your leave starts. Many employers simply keep paying the monthly salary for six months. That comes to about the same as the 12 ÷ 365 method above (182 days is almost exactly half a year). If your employer counts only the days you worked, the daily figure is higher – see the next section.</p>
<p>“Wages” here has a narrow meaning. Under section 2(88) of the Code it is basic pay, dearness allowance and retaining allowance. HRA, overtime, commission and bonus are left out, and if those excluded parts are more than half of your pay, the extra is added back to wages. So enter your basic + DA, not your CTC.</p>

<h3 id="days-method">Calendar days or days worked?</h3>
<p>Say Priya was paid ₹1,20,000 for the three months before her leave and worked 78 days in them (the rest were Sundays and holidays). The law’s method gives ₹1,20,000 ÷ 78 = {ind(DW1['d'])} a day, and 182 days at that rate is {ind(DW1['ben'])}. That is {ind(DW1['ben'] - D['ben'])} more than the calendar-day figure. If she had worked 92 days, it would be {ind(DW2['d'])} a day and {ind(DW2['ben'])} in all, slightly less.</p>
<p>The calculator uses the calendar-day method unless you type the days you worked into the optional box. If your HR pays less than the calendar-day figure, ask how they worked out the daily rate – it is a fair question, and the answer should be on paper.</p>

<h2 id="amounts">Maternity benefit at common salaries</h2>
<p>Basic + DA per month, calendar-day method, with and without the ₹3,500 medical bonus. The last two columns are for a woman who already has two or more surviving children.</p>
{TB('ex-table', ['Monthly wages', 'Daily wage', '26 weeks', '26 weeks + bonus', '12 weeks', '12 weeks + bonus'], amt_rows)}
<p>A quick check: 26 weeks is about 6 months of wages and 12 weeks is about 2.8 months. If your total is far off that, one of the inputs is wrong.</p>

<h2 id="cases">Worked examples for different situations</h2>
<p>All for a woman earning ₹40,000 a month, with no free care from the employer.</p>
{table(['Situation', 'Paid leave', 'Max before delivery', 'Benefit', 'Medical bonus', 'Total'], case_rows)}

<h3>Third baby, 12 weeks</h3>
<p>Meena works in a garment factory in Tiruppur and has two children at home. For her third delivery she gets 12 weeks, so 84 days. On ₹15,000 a month her daily wage is {ind(mb(15000)['d'])} and her benefit {ind(mb(15000, k=2)['ben'])}. She can start at most 6 weeks before the due date. Note the rule counts <i>surviving</i> children: if one of her earlier children had died, she would still get 26 weeks.</p>

<h3>Adoption and surrogacy</h3>
<p>Anjali adopts a two-month-old baby. Her 12 weeks start on the day the child is handed to her, not on any delivery date. The same 12 weeks go to a commissioning mother – the Code’s term for a biological mother whose embryo is carried by another woman (surrogacy). If the adopted child is three months or older, the Code gives no maternity benefit; ask whether your company policy adds anything.</p>

<h3>After a miscarriage</h3>
<p>A woman who has a miscarriage or a medical termination of pregnancy gets 6 weeks’ leave with wages at the maternity benefit rate, starting the day after. At ₹40,000 a month that is {ind(mb(40000, ty='m')['ben'])}. The employer also may not knowingly let her work during those six weeks. She needs a certificate in Form X, which a registered doctor, an ASHA worker or a qualified ANM can sign.</p>

<h3>When pregnancy illness adds a month</h3>
<p>If she falls ill because of the pregnancy, the delivery, a premature birth or a miscarriage, she gets up to one more month with wages on top of everything else. For Priya that is roughly {ind(ILL)} for 30 days. This is not in the calculator because how long the illness lasts is for the doctor to certify.</p>

<h3>Low wages and the minimum wage floor</h3>
<p>The daily rate can never be below the minimum wage that applies to the job under the Code on Wages, 2019. On ₹12,000 a month the calendar-day rate is {ind(LOW['d'])}. If the minimum wage for your work were, say, ₹500 a day, the benefit would be worked out at ₹500, giving {ind(LOWF['ben'])} instead of {ind(LOW['ben'])}. Minimum wages differ by state, skill level and area, so type yours into the optional box; the calculator will use whichever is higher.</p>

<h2 id="eligibility">Who qualifies and who pays</h2>
<p>You need to have actually worked for at least <b>80 days</b> in the 12 months just before your expected delivery date. Days when you were laid off and holidays with wages count towards the 80.</p>
<p>The employer pays. Chapter VI covers every factory, mine and plantation (Government ones too) and every shop or establishment with ten or more employees. A state can extend it to smaller shops by notification.</p>
<h3>If you are covered by ESI</h3>
<p>Women covered by the Employees’ State Insurance scheme get their maternity benefit from ESIC instead of the employer. The Social Security (Central) Rules, 2026 set the test at contributions paid for at least 70 days in the two previous contribution periods. The weeks are the same as above (26, or 12 with two or more surviving children, 12 for adoption or a commissioning mother, 6 for miscarriage, up to one month for illness). The daily rate is the “standard benefit rate” – your total wages in the contribution period divided by the days you were paid – so it works out to your full average daily wage. If you deliver where no ESI medical facilities are available, ESIC pays ₹15,000 confinement expenses per case, for two confinements only. Until an ESI-covered woman meets the ESI test, her employer must keep paying under the Code (section 61).</p>

<h2 id="claim">How to claim, and when it is paid</h2>
<ol>
<li>Give your employer written notice in Form XI with the date you will stop work and the name of your nominee. Plain paper or email can be accepted if the employer agrees.</li>
<li>Attach a certificate of pregnancy in Form X from a registered medical practitioner, an ASHA or a qualified ANM.</li>
<li>The benefit for the weeks before delivery is paid in advance. The rest is due within 48 hours of proof that you delivered – a birth certificate from the municipality or gram panchayat works.</li>
<li>Leave for miscarriage or tubectomy is paid within 48 hours of the Form X certificate.</li>
</ol>
<p>If you die before it is paid, the money goes to your nominee, or to your legal heir if there is none. If the employer refuses or delays, complain to the Inspector-cum-Facilitator in Form XIII-A; the order is due within 45 days.</p>

<h2 id="back-to-work">Back at work: WFH, nursing breaks and the creche</h2>
<p>After the paid leave ends, the Code lets the employer allow work from home if the job can be done that way, on terms you both agree. It is not an automatic right, so put the request in writing with a clear plan.</p>
<p>Until your child turns 15 months you get two nursing breaks a day of 15 minutes each, on top of normal rest. If the creche is away from your desk, up to 15 more minutes of travel time is allowed.</p>
<p>Any establishment with 50 or more employees must run a creche for children under six, either alone or shared with other employers, within one kilometre. You can visit four times a day. If the employer has no creche, the 2026 Central Rules require a creche allowance of at least ₹500 a month per child, for up to two children. Employers also have to tell every woman about these benefits in writing when she joins.</p>

<h2 id="protect">Your job is protected</h2>
<p>Section 68 of the Code makes it unlawful to dismiss or discharge a woman because of, or during, her absence on maternity leave. The only exception is gross misconduct, and a woman who loses her benefit that way can appeal within 60 days. In the month before the six weeks after delivery you can also ask not to be given heavy work or work with long hours of standing.</p>
<p>A plain opinion: plan the 8 weeks before the due date with your doctor, not your manager. Many women work until the last week to keep more time with the baby, and that is allowed, but if the job is physical, use the right to lighter work in that month.</p>

<h2 id="what-if">What changes if…</h2>
<h3>…the baby comes early</h3>
<p>The 26 weeks are a total, and only the part before delivery has a cap (8 weeks). So if you had planned 8 weeks before and the baby came after 3, the unused time is not lost – the benefit runs for your actual absence up to the 26-week total.</p>
<h3>…you get a raise during the leave</h3>
<p>The daily rate is fixed on the three months before the leave starts, so a raise that begins later does not change the benefit. A raise in those three months does.</p>
<h3>…your company pays more than the law</h3>
<p>Many companies offer full salary including HRA, or extra weeks. The law sets the minimum. If your policy is better, the policy applies; this calculator shows only the legal floor.</p>
'''

FAQ = [
    ('How many weeks of paid maternity leave do women get in India in 2026?', '26 weeks for the first and second child, of which at most 8 can be before delivery. With two or more surviving children it is 12 weeks (at most 6 before delivery). Adopting mothers of a baby under 3 months and commissioning mothers get 12 weeks.'),
    ('How is maternity benefit calculated?', f'Average daily wage × days of leave. On ₹40,000 a month (basic + DA) the daily wage is ₹40,000 × 12 ÷ 365 = {ind(D["d"])}, and 26 weeks (182 days) comes to {ind(D["ben"])}, plus ₹3,500 medical bonus if no free care is given.'),
    ('Is the Maternity Benefit Act, 1961 still in force?', 'No. The Code on Social Security, 2020 came into force on 21 November 2025 and repealed it. The maternity chapter of the Code (sections 59 to 68) kept the same main periods: 26 weeks, 12 weeks from the third child, 12 weeks for adoption.'),
    ('What is the medical bonus under maternity benefit?', '₹3,500, payable if the employer does not provide free pre-natal and post-natal care. The Code lets the Central Government notify a higher amount. It is paid along with the maternity benefit.'),
    ('How many days must I work to get maternity benefit?', 'At least 80 days actually worked for that employer in the 12 months before the expected delivery date. Lay-off days and paid holidays count. Under ESI the test is contributions for 70 days in the two previous contribution periods.'),
    ('Is HRA included in maternity benefit?', 'Not under the law. The average daily wage is based on “wages”, which means basic pay, DA and retaining allowance. HRA, overtime and bonus are excluded, unless excluded parts are more than half your pay. Your company policy may pay full salary anyway.'),
    ('How much leave do I get after a miscarriage?', '6 weeks with wages at the maternity benefit rate, from the day after the miscarriage or medical termination. Up to one more month is allowed for illness arising from it.'),
    ('Is work from home allowed after maternity leave?', 'The Code allows the employer to let you work from home after the leave if the nature of the work allows it, on terms you agree together. It is an option, not an automatic right.'),
    ('How long are nursing breaks?', 'Two breaks a day of 15 minutes each until the child is 15 months old, plus up to 15 minutes to reach the creche.'),
    ('Which companies must have a creche?', 'Establishments with 50 or more employees. The creche must be within one kilometre, and mothers may visit four times a day. If there is no creche, the 2026 Central Rules require a creche allowance of at least ₹500 a month per child for two children.'),
    ('Who pays maternity benefit if I am covered by ESI?', 'ESIC pays it from the ESI fund at your standard benefit rate (your full average daily wage), not the employer. If you deliver where ESI medical facilities are not available, ESIC also pays ₹15,000 confinement expenses, for two confinements.'),
]

art += '<h2 id="faq" style="margin-top:22px">Frequently asked questions</h2>' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + f'''
<p class="note">Sources (checked {CHK}): <a href="https://www.indiacode.nic.in/bitstream/123456789/16823/1/aA2020-36.pdf" rel="nofollow">India Code – Code on Social Security, 2020 (sections 2, 59–68, 164, First Schedule)</a>; <a href="https://labour.gov.in/sites/default/files/e-_noti-ss_0.pdf" rel="nofollow">Ministry of Labour &amp; Employment – notification S.O. 5319(E), 21 Nov 2025 (commencement)</a>; <a href="https://labour.gov.in/sites/default/files/pib2192463.pdf" rel="nofollow">Ministry of Labour &amp; Employment – Labour Codes in force from 21 Nov 2025</a>; <a href="https://prsindia.org/files/bills_acts/bills_parliament/2026/Social_Security_(Central)_Rules_2026.pdf" rel="nofollow">Social Security (Central) Rules, 2026, G.S.R. 344(E), 8 May 2026 (gazette text, rules 19, 22, 35–40)</a>. Examples calculated with this page’s formula. Estimates only, not legal advice; your company policy may give more.</p>'''

TITLE = 'Maternity Benefit Calculator India 2026 – 26 Weeks Pay'
DESC = 'Work out maternity benefit under the Code on Social Security: 26 weeks at average daily wage, 12 weeks from 3rd child, ₹3,500 medical bonus. Rules 2026.'

out = build(P, TITLE, DESC, art, FAQ, form=form)
_h = open(out, encoding='utf-8').read()
_i = _h.index('function calc(){'); _j = _h.index('\nconst run=', _i)
_h = _h[:_i] + calc + _h[_j:]
open(out, 'w', encoding='utf-8').write(_h)
add_top(out, [('By', 'Hong Life Calculators'), ('Checked', CHK), ('Sources', 'India Code, Ministry of Labour &amp; Employment, Social Security (Central) Rules 2026')],
        [('rules', '2026 rules in one table'), ('how', 'How it is worked out'), ('amounts', 'Common salaries'), ('cases', 'Worked examples'),
         ('eligibility', 'Who qualifies, ESI'), ('claim', 'How to claim'), ('back-to-work', 'WFH, nursing, creche'),
         ('protect', 'Job protection'), ('what-if', 'What changes if…'), ('faq', 'FAQ')], views=('#ex-table', 'en'))
print(out)
print('default', D)
