"""UK holiday entitlement calculator (2026-12-08). Formula = page's own calc: full-year days = min(28, 5.6 x days a week),
pro rata = full-year x months / 12; irregular hours accrue 12.07% of hours worked.
Calc fixes: months above 12 gave more than the yearly cap (now 0-12); negative inputs; result now also shows the figure rounded
up to the nearest half day (as in GOV.UK's starter example) and the 12.07% accrual rounded to the nearest whole hour
(0.5 rounds up, as GOV.UK says). Figures checked 8 Dec 2026 on GOV.UK, nidirect and legislation.gov.uk."""
import sys, json, math; sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
P = '/uk/holiday-entitlement-calculator.html'
CHK = '8 December 2026'

calc = '''function calc(){const d=Math.max(0,Math.min(7,num('d'))),m=Math.max(0,Math.min(12,num('m'))),h=Math.max(0,num('h')),full=Math.min(28,5.6*d),days=full*m/12,half=Math.ceil(days*2-1e-9)/2,n=[];
 if(5.6*d>28)n.push('5.6 × '+d+' = '+(5.6*d).toFixed(1)+' days, but the legal minimum stops at 28 days. Your contract can give you more.');
 if(num('m')>12)n.push('A holiday year has 12 months, so the months were capped at 12.');
 const rows=[['Full-year entitlement',full.toFixed(1)+' days'],['Pro rata for '+m+' month'+(m==1?'':'s'),days.toFixed(1)+' days','t'],['Rounded up to the nearest half day',half.toFixed(1)+' days']];
 if(h)rows.push(['Irregular hours: 12.07% of '+h+' hours',(h*.1207).toFixed(2)+' hours'],['Accrued this pay period (nearest hour)',Math.round(h*.1207)+' hours','t']);
 return big('Holiday entitlement',(Math.round(days*10)/10)+' days','Can include bank holidays')+kv(rows)+n.map(x=>'<p class="note">'+x+'</p>').join('')}'''


def ent(d, m=12):
    full = min(28, 5.6 * d); days = full * m / 12
    return full, days, math.ceil(days * 2 - 1e-9) / 2


def f1(x): return f'{x:.1f}'


EX = [('Full time, 5 days a week', 5, 12), ('4 days a week', 4, 12), ('3 days a week', 3, 12), ('2 days a week', 2, 12),
      ('6 days a week (cap applies)', 6, 12), ('5 days, started with 6 months left', 5, 6), ('3 days, started with 7 months left', 3, 7),
      ('4 days, left after 9 months', 4, 9), ('5 days, left after 4 months', 5, 4)]
rows = []
for lab, d, m in EX:
    full, days, half = ent(d, m)
    rows.append([lab, str(d), str(m), f1(full) + ' days', f1(days) + ' days', f1(half) + ' days'])
EXT = table(['Situation', 'Days a week', 'Months', 'Full year', 'Pro rata', 'Rounded up to ½ day'], rows)

IRR = table(['Hours worked in the pay period', '12.07% of the hours', 'Holiday accrued'], [
    [str(h), f'{h * .1207:.3f}'.rstrip('0').rstrip('.') + ' hours', f'{int(h * .1207 + .5)} hours'] for h in (10, 20, 30, 40, 80, 120, 160)])

BH = table(['Bank holiday', 'England and Wales', 'Scotland', 'Northern Ireland'], [
    ['New Year', 'Fri 1 Jan', 'Fri 1 Jan; Mon 4 Jan (2nd January, substitute)', 'Fri 1 Jan'],
    ['St Patrick’s Day', '—', '—', 'Wed 17 Mar'],
    ['Good Friday', 'Fri 26 Mar', 'Fri 26 Mar', 'Fri 26 Mar'],
    ['Easter Monday', 'Mon 29 Mar', '—', 'Mon 29 Mar'],
    ['Early May', 'Mon 3 May', 'Mon 3 May', 'Mon 3 May'],
    ['Spring', 'Mon 31 May', 'Mon 31 May', 'Mon 31 May'],
    ['Battle of the Boyne', '—', '—', 'Mon 12 Jul'],
    ['Summer', 'Mon 30 Aug', 'Mon 2 Aug', 'Mon 30 Aug'],
    ['St Andrew’s Day', '—', 'Tue 30 Nov', '—'],
    ['Christmas Day and Boxing Day', 'Mon 27 and Tue 28 Dec (substitutes)', 'Mon 27 and Tue 28 Dec (substitutes)', 'Mon 27 and Tue 28 Dec (substitutes)'],
    ['Total in 2027', '8 days', '9 days', '10 days'],
    ['Total in 2026, for comparison', '8 days', '10 days (incl. the World Cup bank holiday on 15 June)', '10 days']])

art = '''<h2 id="rules">The basic rule: 5.6 weeks</h2>
<p>Almost everyone who counts as a worker in the UK gets <b>5.6 weeks</b> of paid holiday a year. That isn’t a perk your employer chooses to give. It’s the legal floor, set by the Working Time Regulations 1998: four weeks under regulation 13 and another 1.6 weeks under regulation 13A.</p>
<p>Turning weeks into days is just multiplication. Take the days you normally work in a week and multiply by 5.6. Someone on Monday to Friday gets 5 × 5.6 = <b>28 days</b>. Work three days a week and it’s 3 × 5.6 = 16.8 days.</p>
<p>There is one ceiling. Regulation 13A says the total “is subject to a maximum of 28 days”. So a six-day worker doesn’t get 33.6 days by law; they get 28. Plenty of employers give more than the minimum, often 25 days plus bank holidays, but anything above 28 is down to your contract, not the law.</p>
<p>The calculator above does exactly this. It multiplies your days by 5.6, stops at 28, and then scales the answer by the number of months you’re employed in the holiday year if you join or leave part-way through.</p>

<h2 id="ex">Worked examples</h2>
<p>Here are the patterns people ask about most. Every figure comes from this page’s own formula. The last column shows the answer rounded up to the nearest half day, which is how GOV.UK rounds its own example for a new starter.</p>
<div id="examples">''' + EXT + '''</div>
<p>A few things jump out. Four days a week gives 22.4 days, not 22 or 23, and a decent employer will round that up rather than down. Six days a week gives the same 28 days as five, because of the cap. And a full-timer who leaves after four months has built up about 9.3 days; if they’ve only taken five, the other 4.3 or so must be paid in their final wages.</p>

<h2 id="parttime">Part-time staff: same weeks, fewer days</h2>
<p>Part-time workers get exactly the same 5.6 weeks off as full-timers. The days are fewer only because each of their weeks is shorter. Two days a week becomes 11.2 days, which still adds up to 5.6 of that person’s working weeks.</p>
<p>If your days are different lengths, it’s often cleaner to work in hours. Someone doing 7.5-hour days, five days a week, works 37.5 hours. Multiply by 5.6 and you get 210 hours of holiday a year. A colleague on 24 hours a week gets 24 × 5.6 = 134.4 hours. Booking leave in hours avoids arguments about whether a short Friday counts as a whole day.</p>
<h3>The Monday problem</h3>
<p>Most bank holidays in England and Wales fall on a Monday. In 2027, five of the eight do. A part-timer who works Monday to Wednesday loses a working day to almost every one of them; someone who works Wednesday to Friday hardly notices them. If your employer simply says “bank holidays are included”, the Monday worker can end up using far more of their allowance on days they didn’t choose. The fair fix, and the one most HR teams use, is to give part-timers their pro-rata entitlement in days or hours and deduct a bank holiday only when it lands on a day they would have worked.</p>

<h2 id="bank">Bank holidays in 2027</h2>
<p>There is no legal right to have bank holidays off, or to be paid extra for working them. Your employer can count them as part of your 5.6 weeks. Check your contract: “28 days including bank holidays” and “28 days plus bank holidays” are very different deals. The second is worth about eight extra days in England.</p>
''' + BH + '''
<p>Dates come from the official list on GOV.UK. Where Christmas Day and Boxing Day fall on a weekend, as they do in 2027, the bank holiday moves to the following Monday and Tuesday.</p>

<h2 id="irregular">Irregular hours and part-year workers: 12.07%</h2>
<p>Zero-hours staff, casual bar workers, supply teachers and anyone whose hours change week to week used to get a confusing calculation. For holiday years starting on or after 1 April 2024, it’s simpler. If you are an irregular-hours worker or a part-year worker in Great Britain, you build up holiday at <b>12.07%</b> of the hours you actually work in each pay period.</p>
<p>Why 12.07%? It’s 5.6 weeks divided by the 46.4 weeks a full-time worker is at work once that holiday is taken off: 5.6 ÷ 46.4 = 0.1207. The accrual is rounded to the nearest whole hour, with half an hour or more rounding up.</p>
''' + IRR + '''
<p>GOV.UK gives its own example: 30 hours in a weekly pay period earns 3.621 hours, which becomes 4 hours. Type your hours into the third box above and the calculator shows both the exact and the rounded figure.</p>
<p>Who counts? An <i>irregular-hours worker</i> is someone whose paid hours are wholly or mostly variable in each pay period. A <i>part-year worker</i> is contracted to work only part of the year, with unpaid gaps of at least a week, like many term-time staff. If your hours are fixed, even if they’re short, you are not on the 12.07% method; use the days-per-week figure instead.</p>
<h3>Rolled-up holiday pay</h3>
<p>For these two groups only, an employer may pay holiday as an extra 12.07% on top of each payslip instead of paying you when you take the time off. If you earn £500 in a pay period, that’s £60.35 of holiday pay added straight away. It must be shown as a separate line on the payslip. Regular-hours staff can’t have holiday pay rolled into their hourly rate. One honest warning: rolled-up pay is easy to spend, and you won’t be paid again when you actually take the week off, so put it aside.</p>

<h2 id="starters">Starting or leaving part-way through the year</h2>
<p>In your first year, the law works month by month. On the first day of each month you get one twelfth of your yearly entitlement. For a five-day worker that’s 28 ÷ 12 = 2.33 days a month. GOV.UK’s example is someone starting on 13 January, who gets 2.33 days for January, rounded up to 2.5. After three months they’re entitled to 7 days.</p>
<p>When you leave, your employer must pay you for statutory holiday you’ve built up and not taken. That applies even if you’re dismissed for gross misconduct. You may be able to use up the rest of your holiday during your notice period instead.</p>
<p>What if you’ve taken more than you earned? Your employer can’t simply take the money out of your last pay packet. They can only do that if it was agreed in writing beforehand, usually through a clause in your contract.</p>

<h2 id="booking">Booking holiday and notice</h2>
<p>The default notice rules are short and a bit odd. Unless your contract says otherwise, you have to give notice of at least twice the length of the holiday, plus a day: so one day off needs 3 days’ notice, and five days off needs 11 days’ notice. An employer who wants to refuse must give notice at least as long as the leave you asked for, plus one day. Asking for 10 days off means they need to say no at least 11 days before.</p>
<p>Your employer can also tell you when to take holiday, for example making everyone take leave between Christmas and New Year. They need to give notice of at least twice the length of the leave they want you to take. They cannot force a sick worker to take holiday instead of sick leave.</p>

<h2 id="carry">Carrying holiday over</h2>
<p>Most people lose untaken holiday at the end of the leave year unless the contract lets them carry it forward. If you get 28 days, up to 8 of them can be carried over with your employer’s agreement. The exceptions are bigger:</p>
<ul><li>Off sick and unable to take it: a regular-hours worker can carry over up to 20 of their 28 days, to be used within 18 months of the end of the leave year. Irregular-hours and part-year workers can carry up to 28 days.</li>
<li>Maternity or other family leave: up to the full 28 days.</li></ul>
<p>Since 6 April 2026, employers have also had to keep detailed records of annual leave and holiday pay for at least six years. If you ever dispute how much you were given, those records should exist.</p>

<h2 id="pay">How much you’re paid while you’re off</h2>
<p>Holiday is paid at a week’s pay for each week off. For the first four weeks, that must be your <i>normal</i> rate, which includes commission and regular overtime, not just basic salary. The other 1.6 weeks can be paid at basic rate. For people whose pay goes up and down, a week’s pay is the average over the last 52 weeks in which they were paid, looking back no more than 104 weeks to find them.</p>

<h2 id="ni">Northern Ireland and Scotland</h2>
<p>Northern Ireland has its own working time law. nidirect gives the same 5.6 weeks (5 × 5.6 = 28 days for a five-day week) and says bank and public holidays can count towards it. Its guidance doesn’t set out the 12.07% method, so if you work irregular hours in Northern Ireland, check with the Labour Relations Agency rather than relying on the GB rules. Scotland follows the GB rules on entitlement; only its bank holidays differ.</p>

<h2 id="mistakes">Common mistakes</h2>
<p>Using 28 days for a part-timer is the classic one. Another is forgetting that 5.6 × 4 is 22.4 and quietly rounding down to 22: the law doesn’t allow you to be given less than the minimum. People also enter calendar months worked instead of months in the <i>holiday year</i>. If your holiday year runs April to March and you started in October, that’s 6 months, whatever your start date in the calendar year. Finally, if you work irregular hours, ignore the days box and use the hours box; the days-per-week figure doesn’t fit your pattern.</p>
'''

FAQ = [
    ('How many days holiday do I get working 3 days a week?', '16.8 days a year: 3 × 5.6. If you work the whole holiday year that’s your legal minimum, and bank holidays can be counted within it.'),
    ('How much holiday is 4 days a week?', '4 × 5.6 = 22.4 days a year. Over half a year it’s 11.2 days. Many employers round up to 22.5 or 23.'),
    ('Is 28 days holiday including bank holidays legal?', 'Yes. The legal minimum for a five-day worker is 28 days and bank holidays can be counted within it. In England and Wales that leaves 20 days to choose yourself in 2027, because there are 8 bank holidays.'),
    ('How do I calculate holiday for irregular hours?', 'Multiply the hours you worked in each pay period by 12.07% and round to the nearest whole hour. 30 hours earns 4 hours of holiday; 80 hours earns 10. This applies to holiday years starting on or after 1 April 2024.'),
    ('Can I get more than 28 days if I work 6 days a week?', 'Not by law. 6 × 5.6 is 33.6, but the statutory entitlement is capped at 28 days. Your contract can give you more.'),
    ('How much holiday have I earned if I leave after 4 months?', 'A five-day worker builds up about 9.3 days in four months (28 × 4 ÷ 12). Anything you haven’t taken must be paid in your final pay.'),
    ('How much notice do I need to give to book a day off?', 'Unless your contract says otherwise, twice the length of the leave plus one day. One day off needs 3 days’ notice; ten days off needs 21.'),
    ('Can I carry over unused holiday to next year?', 'Up to 8 days of a 28-day entitlement, if your employer agrees. If sickness stopped you taking it, a regular-hours worker can carry up to 20 days for 18 months; after maternity or family leave you can carry the full 28.'),
    ('What is rolled-up holiday pay?', 'For irregular-hours and part-year workers only: an extra 12.07% added to each payslip instead of paying you when you take leave. On £500 of pay it’s £60.35. It must be a separate line on the payslip.'),
    ('How many bank holidays are there in 2027?', 'Eight in England and Wales, nine in Scotland and ten in Northern Ireland. Christmas Day and Boxing Day move to Monday 27 and Tuesday 28 December because they fall on a weekend.'),
]

art += '<h2 id="faq" style="margin-top:22px">Common questions</h2>' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + f'''
<p class="note">Sources (checked {CHK}): <a href="https://www.gov.uk/holiday-entitlement-rights" rel="nofollow">GOV.UK – Holiday entitlement</a>; <a href="https://www.gov.uk/holiday-entitlement-rights/calculate-leave-entitlement" rel="nofollow">GOV.UK – Calculate leave entitlement</a>; <a href="https://www.gov.uk/holiday-entitlement-rights/holiday-pay" rel="nofollow">GOV.UK – Holiday pay</a>; <a href="https://www.gov.uk/holiday-entitlement-rights/booking-time-off" rel="nofollow">GOV.UK – Booking time off</a>; <a href="https://www.gov.uk/holiday-entitlement-rights/taking-holiday-before-leaving-a-job" rel="nofollow">GOV.UK – Taking holiday before leaving a job</a>; <a href="https://www.gov.uk/government/publications/simplifying-holiday-entitlement-and-holiday-pay-calculations/holiday-pay-and-entitlement-reforms-from-1-january-2024" rel="nofollow">DBT – Holiday pay and entitlement reforms</a>; <a href="https://www.gov.uk/bank-holidays" rel="nofollow">GOV.UK – Bank holidays</a>; <a href="https://www.legislation.gov.uk/uksi/1998/1833/regulation/13A" rel="nofollow">Working Time Regulations 1998, reg. 13A</a>; <a href="https://www.nidirect.gov.uk/articles/holiday-entitlements" rel="nofollow">nidirect – Holiday entitlements</a>. Examples computed with this calculator’s formula. General information, not legal advice.</p>'''

TITLE = 'Holiday Entitlement Calculator UK 2026/27 – 5.6 Weeks, Part-Time & 12.07%'
DESC = 'Work out statutory holiday: 5.6 weeks capped at 28 days, pro rata for part-time and part-year, 12.07% for irregular hours, plus 2027 bank holidays.'
SUM = '<b>Quick answer:</b> UK workers get <b>5.6 weeks</b> of paid holiday a year: multiply your working days a week by 5.6, up to a maximum of <b>28 days</b>. Three days a week gives 16.8 days, four days 22.4. Irregular-hours and part-year workers build up <b>12.07%</b> of the hours they work. Bank holidays can be counted within the allowance.'

if __name__ == '__main__':
    sp = '/home/claude/honglifecalc/build/summaries.json'
    sm = json.load(open(sp, encoding='utf-8')); sm[P] = SUM
    json.dump(sm, open(sp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    out = build(P, TITLE, DESC, art, FAQ, calc=calc)
    add_top(out, [('By', 'Hong Life Calculators'), ('Checked', CHK), ('Sources', 'GOV.UK, legislation.gov.uk, nidirect')],
            [('form', 'Calculator'), ('rules', 'The 5.6-week rule'), ('ex', 'Worked examples'), ('parttime', 'Part-time staff'),
             ('bank', 'Bank holidays 2027'), ('irregular', 'Irregular hours (12.07%)'), ('starters', 'Starting or leaving'),
             ('booking', 'Booking and notice'), ('carry', 'Carrying over'), ('pay', 'Holiday pay'), ('ni', 'Northern Ireland and Scotland'),
             ('mistakes', 'Common mistakes'), ('faq', 'Common questions')],
            'On this page', ('#examples', 'en'))
    print(out)
