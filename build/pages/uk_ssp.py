"""UK Statutory Sick Pay calculator (2026-12-08). Formula = page's own calc: weekly rate = lower of £123.25 and 80% of
average weekly earnings (SSCBA 1992 s.157(1) as amended from 6 April 2026); daily rate = weekly rate / qualifying days
in the week (s.157(3)); days capped at 28 weeks' worth.
Calc fix: the old page rounded the daily rate UP to the penny and then multiplied, which overpays on multi-day claims
(6 qualifying days, 4 days sick: £82.20 instead of £82.17). SSP (General) Regulations 1982 reg. 11 rounds the
payment up to the next whole penny, so the total is now weekly/q x days rounded up once. Also: qualifying days limited
to whole numbers 1-7, negative inputs ignored, 80% rule flagged, 28-week maximum shown.
Figures checked 8 Dec 2026 on GOV.UK, legislation.gov.uk and nibusinessinfo.co.uk."""
import sys, json, math; sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
P = '/uk/statutory-sick-pay-calculator.html'
CHK = '8 December 2026'
RATE = 123.25

calc = '''function calc(){const w=Math.max(0,num('w')),q=Math.max(1,Math.min(7,Math.round(num('q'))||5)),d0=Math.max(0,Math.round(num('d'))),d=Math.min(d0,28*q),
 pct=w*.8,wk=Math.min(123.25,pct),day=wk/q,tot=Math.ceil(wk*d/q*100-1e-7)/100,n=[];
 if(pct<123.25)n.push('80% of £'+w.toFixed(2)+' is £'+pct.toFixed(2)+', which is below £123.25, so the 80% figure is your weekly rate.');
 if(d0>d)n.push('SSP stops after 28 weeks, which is '+(28*q)+' qualifying days for you, so the days were capped.');
 return big('SSP due',gbp2(tot),gbp2(wk)+' a week')+kv([['Weekly rate (lower of £123.25 or 80%)',gbp2(wk)],['Daily rate (unrounded)','£'+day.toFixed(4)],['Qualifying days paid',String(d)],['Total, rounded up to the next penny',gbp2(tot),'t'],['Most you can get in 28 weeks',gbp2(wk*28)]])+n.map(x=>'<p class="note">'+x+'</p>').join('')}'''


def wkrate(w): return min(RATE, w * .8)


def ssp(w, q, d):
    wk = wkrate(w); d = min(d, 28 * q)
    return wk, wk / q, math.ceil(round(wk * d / q * 100, 7) - 1e-7) / 100


def m(x): return f'£{x:,.2f}'


EX = [('Full-time, off one working week', 300, 5, 5), ('Off for 3 days with a bad back', 300, 5, 3),
      ('Two weeks off after an operation', 450, 5, 10), ('Part-time on £120 a week, off a full week', 120, 5, 5),
      ('Same part-timer, off 2 days', 120, 5, 2), ('Four-day week, £200 a week, off 4 days', 200, 4, 4),
      ('Three shifts a week, £150, off 2 shifts', 150, 3, 2), ('Six-day week, off 4 days', 600, 6, 4),
      ('Long illness: the full 28 weeks', 520, 5, 140)]
rows = []
for lab, w, q, d in EX:
    wk, day, tot = ssp(w, q, d)
    rows.append([lab, m(w), str(q), str(d), m(wk), f'£{day:.4f}', m(tot)])
EXT = '<div id="examples">' + table(['Situation', 'Average weekly earnings', 'Qualifying days a week', 'Days off sick', 'Weekly SSP', 'Daily rate', 'SSP due'], rows) + '</div>'

LOW = table(['Average weekly earnings', '80% of earnings', 'Weekly SSP', 'Which rule wins'], [
    [m(w), m(w * .8), m(wkrate(w)), '80% of earnings' if w * .8 < RATE else 'Flat rate £123.25'] for w in (50, 80, 100, 125, 140, 154, 155, 200, 400)])

# sanity checks against GOV.UK's own examples
assert abs(ssp(300, 5, 3)[2] - 73.95) < 1e-9
assert ssp(145, 4, 2)[2] == 58.0 and wkrate(145) == 116.0
assert ssp(600, 6, 4)[2] == 82.17 and ssp(520, 5, 140)[2] == 3451.0

art = '''<h2 id="rules">How SSP works since April 2026</h2>
<p>Statutory Sick Pay is the legal minimum your employer has to pay when you’re too ill to work. Since <b>6 April 2026</b> the weekly amount is the lower of two figures: <b>£123.25</b>, or 80% of your average weekly earnings. That rule sits in section 157 of the Social Security Contributions and Benefits Act 1992, as changed by the Employment Rights Act 2025.</p>
<p>Two old rules went at the same time. The three unpaid “waiting days” are gone, so SSP now starts on the first full day you’re off sick. And the lower earnings limit has been scrapped, which means people on small part-time wages, who used to get nothing at all, now qualify. Acas puts that group at about 1.3 million employees.</p>
<p>SSP is paid for up to <b>28 weeks</b>. It’s paid only for “qualifying days”, which in practice means the days you would normally have worked. It comes through payroll on your usual payday, and tax and National Insurance are taken off it like any other pay.</p>
<p>The calculator above takes three numbers. Put in your average weekly earnings before tax, the number of days you normally work each week, and how many of those working days you were off. It works out the weekly rate, splits it across your working days and rounds the total up to the next penny, which is what the regulations say to do.</p>

<h2 id="ex">Worked examples</h2>
<p>Every row below comes from this page’s own formula. The first two match the examples HMRC gives in its guidance for employers. If your payslip is a penny different, that’s rounding, not a mistake worth arguing about.</p>
''' + EXT + '''
<p>Look at the part-timer on £120 a week. Before April 2026 they earned under the lower earnings limit and got no SSP whatsoever. Now they get 80% of their pay, £96 for a full week off. That is the single biggest change in the 2026 reforms.</p>
<p>The last row is the most anyone can receive from one employer for one stretch of illness: 28 weeks at £123.25, which is <b>£3,451</b>.</p>

<h2 id="low">If you earn less than about £154 a week</h2>
<p>The flat £123.25 is 80% of £154.0625. So if your average weekly earnings are below roughly £154.06, the 80% figure is lower and that’s what you get. Above it, everyone gets the same £123.25 a week no matter how much they earn. A banker and a barista on SSP are paid the same amount.</p>
''' + LOW + '''
<p>GOV.UK’s own examples make the same point: average earnings of £185 give 80% of £148, so the flat £123.25 applies; earnings of £145 give 80% of £116, so £116 is paid.</p>

<h2 id="awe">Working out your average weekly earnings</h2>
<p>This is the figure most people get wrong. It isn’t your hourly rate times your hours. It’s what you were actually paid, before deductions, over a set “relevant period” of roughly eight weeks before you went off sick.</p>
<p>The period ends on the last normal payday before your first full day of sickness. It starts the day after the payday that falls at least eight weeks before that. HMRC’s example: someone paid every Friday who goes off sick on 11 June 2026. Their last payday was 5 June and the payday eight weeks earlier was 10 April, so the period runs from 11 April to 5 June. Add up the pay in that window and divide by 8.</p>
<p>Monthly paid? Add up the pay in the period, divide by the number of months, multiply by 12 and divide by 52. If you earn £1,300 a month, that’s £1,300 × 12 ÷ 52 = <b>£300 a week</b>. Put £300 into the calculator, not £1,300.</p>
<p>A few details catch people out:</p>
<ul><li>Salary sacrifice (for a pension or a cycle-to-work scheme) comes off first, so the average is lower.</li>
<li>If you’ve been in the job less than eight weeks, the employer uses whatever you’ve been paid so far. If you haven’t had a payday yet, they use what your contract says you’ll earn.</li>
<li>Don’t round your average to whole pounds; HMRC says not to round it to whole pence either.</li></ul>

<h2 id="days">Qualifying days and the daily rate</h2>
<p>SSP is a weekly amount, but you’re paid for the days you were actually off. Your employer divides the weekly rate by the number of qualifying days in that week. On a normal Monday-to-Friday job that’s five, so each day is worth £123.25 ÷ 5 = <b>£24.65</b>.</p>
<p>Work six days and each day is worth less, £20.5417. Work three and each day is worth more, £41.0833. It all evens out over a full week off: you still get £123.25.</p>
<p>Qualifying days are normally your contracted working days. If you and your employer can’t agree, the law falls back on a set order: any working days you do agree; Wednesday, if you agree there are no working days that week; otherwise every day except the ones you both agree nobody works.</p>
<p>On rounding: the regulations (SSP General Regulations 1982, regulation 11) say a payment with a fraction of a penny is rounded up to the next whole penny. This calculator applies that to the total. Some payroll systems round each day first, so four days on a six-day week can show as £82.16 or £82.17. The difference is a penny.</p>
<p>A part day doesn’t count. If you work even one minute and then go home ill, that day isn’t a sick day for SSP. Night workers whose shift crosses midnight should check with payroll how their days are recorded.</p>

<h2 id="linked">Going off sick again: linked periods</h2>
<p>Each run of sickness lasting at least one full working day is a “period of incapacity for work”. If two of those periods are <b>8 weeks (56 days)</b> or less apart, they’re treated as one. That matters in two ways.</p>
<p>First, the weeks add together towards the 28-week maximum. Two months off in spring and another stretch in early summer can use up most of your entitlement. Second, the weekly rate is fixed at the start of the first period and stays the same through the linked chain, even if your pay has gone up or down in between.</p>
<p>There’s an outer limit too. If linked periods run on for more than three years in a row, SSP stops even if you haven’t used 28 weeks.</p>

<h2 id="notice">Telling your employer and fit notes</h2>
<p>Tell your employer you’re sick before the deadline in your contract or staff handbook. If there isn’t one, you have <b>7 days</b>. They can’t insist that you tell them in person or fill in a special form. If you’re late without a good reason, they don’t have to pay SSP for the days before you told them.</p>
<p>For the first seven days, including weekends and other non-working days, you can self-certify. If you’re off for more than seven days in a row, your employer can ask for a fit note. It can come from a GP, a hospital doctor, a registered nurse, an occupational therapist, a pharmacist or a physiotherapist, on paper or digital. A fit note that turns up late isn’t a reason to hold back SSP.</p>

<h2 id="end">When SSP ends or you don’t qualify</h2>
<p>You can’t get SSP if you’re not an employee, if you’ve already had 28 weeks, or if you’re getting Statutory Maternity Pay or Maternity Allowance. Other exclusions include being on strike or in custody on the first day of sickness, and having had Employment and Support Allowance within 12 weeks before starting or going back to the job.</p>
<p>If you don’t qualify, your employer must give you form <b>SSP1</b> within 7 days of your first day off. If SSP is going to run out while you’re still ill, they must send it on or before the start of the 23rd week. SSP1 is what you use to claim Universal Credit or Employment and Support Allowance, so ask for it if it doesn’t arrive.</p>
<p>If you think your employer has worked SSP out wrongly, talk to payroll first. If that goes nowhere, HMRC’s Statutory Payment Disputes Team can make a formal decision; their number on GOV.UK is 0300 322 9422.</p>

<h2 id="company">Company sick pay</h2>
<p>Lots of employers pay more than SSP: full pay for a few weeks, then half pay, for example. That’s called contractual or occupational sick pay and it has to be written into your contract. An employer can pay more than SSP, never less.</p>
<p>Holiday keeps building up while you’re off sick, and your employer can’t force you to use annual leave instead of taking sick leave. Some people choose to take paid holiday during a long absence because holiday pay is higher than SSP; that’s your call.</p>

<h2 id="ni">Northern Ireland</h2>
<p>Northern Ireland has its own social security law, but the numbers line up. NI Business Info confirms the same £123.25 weekly rate from 6 April 2026, payment from the first full day of sickness and the removal of the lower earnings limit there as well. Scotland and Wales use the GB rules.</p>

<h2 id="mistakes">Common mistakes</h2>
<p>Entering monthly pay as if it were weekly. Counting weekends as sick days when you don’t normally work them. Expecting SSP for the afternoon you went home early. And forgetting that a second illness within eight weeks carries on the old claim rather than starting a fresh 28 weeks. Any of these will throw the answer off by more than rounding ever will.</p>
'''

FAQ = [
    ('How much is Statutory Sick Pay in 2026/27?', 'The lower of £123.25 a week or 80% of your average weekly earnings, from 6 April 2026 to 5 April 2027.'),
    ('Do I get paid for the first 3 days off sick?', 'Yes. Waiting days were abolished on 6 April 2026, so SSP is paid from the first full day of sickness.'),
    ('How much SSP do I get for 1 day off?', 'On a five-day week at the full rate, £123.25 ÷ 5 = £24.65. On a four-day week it’s £30.82 (rounded up from £30.8125).'),
    ('What if I earn under £125 a week?', 'Since April 2026 you still qualify. You get 80% of your average weekly earnings, so £100 a week gives £80 of SSP.'),
    ('How long can I get SSP for?', 'Up to 28 weeks. At the full rate that totals £3,451. Linked periods of sickness count towards the same 28 weeks.'),
    ('When do I need a fit note?', 'Only if you’re off for more than 7 days in a row, counting non-working days. Before that you can self-certify.'),
    ('Is SSP taxed?', 'Yes. It’s paid through payroll like wages, with Income Tax and National Insurance deducted.'),
    ('What happens after 28 weeks of SSP?', 'Your employer sends form SSP1 so you can claim Universal Credit or Employment and Support Allowance.'),
    ('Does going home sick halfway through a shift count?', 'No. A day only counts if you were too ill to work for the whole of it; working a minute or more means that day isn’t covered.'),
    ('Is SSP the same in Northern Ireland?', 'Yes for 2026/27: £123.25 a week or 80% of earnings, paid from day one, with no lower earnings limit.'),
]

art += '<h2 id="faq" style="margin-top:22px">Common questions</h2>' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + f'''
<p class="note">Sources (checked {CHK}): <a href="https://www.gov.uk/statutory-sick-pay-manually-calculate-your-employees-payments" rel="nofollow">GOV.UK – Work out SSP manually</a>; <a href="https://www.gov.uk/employers-sick-pay/entitlement" rel="nofollow">GOV.UK – SSP employer guide: entitlement</a>; <a href="https://www.gov.uk/employers-sick-pay/eligibility-and-form-ssp1" rel="nofollow">GOV.UK – Eligibility and form SSP1</a>; <a href="https://www.gov.uk/employers-sick-pay/notice-and-fit-notes" rel="nofollow">GOV.UK – Notice and fit notes</a>; <a href="https://www.gov.uk/statutory-sick-pay/eligibility" rel="nofollow">GOV.UK – SSP eligibility</a>; <a href="https://www.gov.uk/guidance/sickness-absences-that-start-before-and-end-on-or-after-6-april-2026" rel="nofollow">GOV.UK – Absences spanning 6 April 2026</a>; <a href="https://legislation.gov.uk/ukpga/1992/4/part/XI/crossheading/rates-of-payment-etc" rel="nofollow">SSCBA 1992 s.157</a>; <a href="https://legislation.gov.uk/uksi/1982/894/regulation/11" rel="nofollow">SSP (General) Regulations 1982, reg. 11</a>; <a href="https://www.acas.org.uk/statutory-sick-pay-changes-2026" rel="nofollow">Acas – SSP changes 2026</a>; <a href="https://www.nibusinessinfo.co.uk/content/new-statutory-payment-rates-2026-27" rel="nofollow">NI Business Info – Statutory payment rates 2026-27</a>. Examples computed with this calculator’s formula. General information, not legal advice.</p>'''

TITLE = 'Statutory Sick Pay Calculator 2026/27 – £123.25 or 80%, Paid From Day One'
DESC = 'Work out SSP for 2026/27: the lower of £123.25 a week or 80% of earnings, from the first day off, daily rates, 28-week limit and worked examples.'
SUM = '<b>Quick answer:</b> From 6 April 2026, Statutory Sick Pay is the lower of <b>£123.25 a week</b> or <b>80%</b> of your average weekly earnings, paid from the <b>first full day</b> off sick for up to 28 weeks. On a five-day week each sick day is worth £24.65. There’s no longer a minimum earnings level to qualify.'

if __name__ == '__main__':
    sp = '/home/claude/honglifecalc/build/summaries.json'
    sm = json.load(open(sp, encoding='utf-8')); sm[P] = SUM
    json.dump(sm, open(sp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    out = build(P, TITLE, DESC, art, FAQ, calc=calc)
    add_top(out, [('By', 'Hong Life Calculators'), ('Checked', CHK), ('Sources', 'GOV.UK, HMRC, legislation.gov.uk')],
            [('form', 'Calculator'), ('rules', 'How SSP works'), ('ex', 'Worked examples'), ('low', 'Earning under £154 a week'),
             ('awe', 'Average weekly earnings'), ('days', 'Qualifying days and daily rate'), ('linked', 'Linked periods'),
             ('notice', 'Notice and fit notes'), ('end', 'When SSP ends'), ('company', 'Company sick pay'), ('ni', 'Northern Ireland'),
             ('mistakes', 'Common mistakes'), ('faq', 'Common questions')],
            'On this page', ('#examples', 'en'))
    print(out)
