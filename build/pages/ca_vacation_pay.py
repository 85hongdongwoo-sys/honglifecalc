"""/ca/vacation-pay-calculator.html (2026-12-14) — Canadian English.

Calculator changes (page-only; calc code not shared — grep "r=num('r')/100;return big('Vacation pay'" → this page only):
- Original: rate picked by hand, and "Weeks of paid vacation" = rate × 52 (4% → "2.1 weeks"), which mixed up the pay
  percentage with the legal vacation time. Now: new province/years inputs (p, y) and a "Minimum for my province" option
  (value "auto", default) on the existing rate select r; the result shows the legal minimum rate and weeks of time off
  for that jurisdiction and service, the pay, the pay per cheque (new select n) and the pay equal to how many weeks of
  average pay. Input ids g and r kept; manual rates 4 / 5.77 / 6 / 7.69 / 8 still available.
- Original table errors fixed: PEI 3 weeks now after 5 years (new ESA in force June 30, 2026, was 8);
  Nova Scotia 6% starts at the start of the 8th year (after 7 years), 3 weeks in the 9th year.

Checked 14 Dec 2026 (official pages):
- Federal, canada.ca "Annual vacations and general holidays..." (modified 2025-12-12): 2 weeks after 1 year, 3 weeks after
  5 consecutive years, 4 weeks after 10; pay 4% / 6% / 8% of gross wages earned in the year of employment; wages = every
  form of payment for work, tips excluded; vacation must begin within 10 months after the year; 2 weeks' notice; pay up to
  14 days before; on termination paid within 30 days, incl. partial year.
- Ontario, ontario.ca Your guide to the ESA – Vacation: 2 weeks (<5 years), 3 weeks (5+); pay 4% / 6% of gross wages
  excluding vacation pay; includes commissions, overtime, public holiday pay, termination pay, non-discretionary bonuses;
  excludes tips, expenses/travel allowances, severance pay, EI; lump sum before vacation unless exception (e.g. each pay
  cheque by written agreement); termination: within 7 days or next regular pay day; examples $16,000 → $640 / $960.
- BC, gov.bc.ca Vacation (updated Jan 31, 2024): 2 weeks after 12 months, 3 weeks after 5 years; 4% / 6%; wages include
  regular wages, salary, commissions, statutory holiday pay, ES paid sick days, previously paid vacation pay; paid at least
  7 days before vacation or every cheque by written agreement; taken within 12 months; 5 calendar days or less → none.
- Alberta, alberta.ca Vacations and vacation pay: <1 yr not entitled to time; 1–5 yrs 2 weeks; >5 yrs 3 weeks; pay 4% (<5
  years) / 6% (5+) for employees not paid monthly; excludes overtime pay, general holiday pay, termination pay, unearned
  bonus, tips, expenses; termination before 12 months → 4%.
- Quebec, CNESST Annual vacation: <1 yr 1 day per full month (max 2 weeks) 4%; 1–3 yrs 2 weeks 4%; 3 yrs 3 weeks 6%;
  reference year usually May 1–April 30; lump sum before vacation.
- Saskatchewan, saskatchewan.ca: 3 weeks after each year; 4 weeks after 10 years; pay 3/52 (5.77%) first nine years,
  4/52 (7.69%) after 10; includes overtime, public holiday pay, vacation pay, pay in lieu of notice; example $28,000 →
  $1,615.39 / $2,153.85; unpaid vacation pay within 14 days of termination.
- Manitoba, gov.mb.ca fact sheet (published Sept 16, 2026): 2 weeks first four years, 3 weeks after fifth consecutive
  year; 4% / 6%; gross wages include regular wages and general holiday pay, exclude overtime, pay in lieu of notice,
  previous vacation wages; termination: within 10 working days.
- New Brunswick, gnb.ca: under 8 years 4%, 2 weeks (or 1 day per month); more than 8 years 6%, 3 weeks (or 1.25 days per
  month); paid at least one day before vacation.
- Nova Scotia, novascotia.ca: 2 weeks after each 12 months; 6% at start of 8th year (after 7); 3 weeks in 9th year
  (after 8); wages include most compensation except vacation pay; termination: within 10 days.
- PEI, princeedwardisland.ca Vacation and Vacation Pay (published June 30, 2026): up to 5 years 2 weeks 4%; over 5 years
  3 weeks 6%; paid at least 1 day before; termination by end of next regular pay period. "Changes to the ESA": new Act in
  force June 30, 2026, 3 weeks after 5 years (was 8).
- Newfoundland and Labrador, gov.nl.ca "Your Rights at Work" (April 2026): 2 weeks, 3 weeks at 15+ years; 4% incl.
  commissions and overtime, 6% at 15+; vacation pay after 5 work days; 90% of hours rule for vacation time.
- NWT, ece.gov.nt.ca fact sheet (2025-09): 2 weeks each year, 3 weeks from sixth year; 4% of total earnings incl.
  overtime for first five years, 6% after five.
Left out (could not verify today): Yukon long-service tier (yukon.ca page only shows 4% / 2 weeks; fact sheet fetch
blocked), Nunavut (page fetch blocked). Both are omitted from the selector and table.
"""
import sys
sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/ca/vacation-pay-calculator.html'
CHK = 'December 14, 2026'

# code: (name, [(min completed years, rate %, weeks)], note)
J = {
    'ON': ('Ontario', [(0, 4, 2), (5, 6, 3)]),
    'BC': ('British Columbia', [(0, 4, 2), (5, 6, 3)]),
    'AB': ('Alberta', [(0, 4, 2), (5, 6, 3)]),
    'QC': ('Quebec', [(0, 4, 2), (3, 6, 3)]),
    'MB': ('Manitoba', [(0, 4, 2), (5, 6, 3)]),
    'SK': ('Saskatchewan', [(0, 300 / 52, 3), (10, 400 / 52, 4)]),
    'NB': ('New Brunswick', [(0, 4, 2), (8, 6, 3)]),
    'NS': ('Nova Scotia', [(0, 4, 2), (7, 6, 2), (8, 6, 3)]),
    'PE': ('Prince Edward Island', [(0, 4, 2), (5, 6, 3)]),
    'NL': ('Newfoundland and Labrador', [(0, 4, 2), (15, 6, 3)]),
    'NT': ('Northwest Territories', [(0, 4, 2), (5, 6, 3)]),
    'FED': ('Federal workplace', [(0, 4, 2), (5, 6, 3), (10, 8, 4)]),
}


def rule(c, y):
    r = J[c][1][0]
    for t in J[c][1]:
        if y >= t[0]:
            r = t
    return r


def vac(g, c='ON', y=2, rate=None, n=26):
    t = rule(c, y)
    r = t[1] if rate is None else rate
    v = g * r / 100
    return dict(r=r, wk=t[2], v=v, per=v / n, eq=v / (g / 52) if g else 0)


def m(x, d=2):
    return '$' + f'{x:,.{d}f}'


def pc(r):
    return f'{r:.2f}%'


opts = ''.join(f'<option value="{k}"{" selected" if k == "ON" else ""}>{v[0]}</option>' for k, v in J.items())
form = ('<form class="card" id="form" onsubmit="return false"><h2>Your numbers</h2><style>.money::before{content:"$"}</style>'
        '<label class="f"><span>Gross wages earned (period or year)</span><div class="money"><input id="g" inputmode="decimal" value="52,000"></div>'
        '<small>Before tax. What counts as wages differs by province: see the table below.</small></label>'
        f'<label class="f"><span>Province or territory</span><select id="p">{opts}</select>'
        '<small>Pick "Federal workplace" for banks, airlines, telecom, interprovincial trucking and other federally regulated jobs.</small></label>'
        '<label class="f"><span>Completed years with this employer</span><input id="y" inputmode="decimal" value="2"></label>'
        '<label class="f"><span>Vacation pay rate</span><select id="r"><option value="auto" selected>Legal minimum for my province and years</option>'
        '<option value="4">4% – 2 weeks</option><option value="5.77">5.77% – 3 weeks (3/52)</option><option value="6">6% – 3 weeks</option>'
        '<option value="7.69">7.69% – 4 weeks (4/52)</option><option value="8">8% – 4 weeks</option></select>'
        '<small>Choose a fixed rate if your contract gives you more than the minimum.</small></label>'
        '<label class="f"><span>If paid on every cheque: pay frequency</span><select id="n"><option value="52">Weekly (52)</option>'
        '<option value="26" selected>Every two weeks (26)</option><option value="24">Twice a month (24)</option><option value="12">Monthly (12)</option></select></label>'
        '</form>')

js_rules = ','.join(f"{k}:['{v[0]}',[{','.join('[%d,%s,%d]' % (a, ('3/52*100' if abs(b - 300 / 52) < 1e-9 else '4/52*100' if abs(b - 400 / 52) < 1e-9 else str(b)), w) for a, b, w in v[1])}]]" for k, v in J.items())
calc = ('function calc(){const J={' + js_rules + '};'
        "const g=Math.max(0,num('g')),c=$('p').value,y=Math.max(0,Math.floor(num('y'))),n=+$('n').value,J1=J[c];"
        "let t=J1[1][0];J1[1].forEach(x=>{if(y>=x[0])t=x});const auto=$('r').value==='auto',r=(auto?t[1]:num('r'))/100,v=g*r;"
        "const lr=t[1]/100,rows=[['Legal minimum in '+J1[0]+' after '+y+' year'+(y===1?'':'s'),pc(lr,2)+' and '+t[2]+' weeks off'],"
        "['Vacation pay on each cheque ('+n+' a year)',cad2(v/n)],['Average weekly pay',cad2(g/52)],['Your vacation pay equals',(g?(v/(g/52)).toFixed(2):'0')+' weeks of average pay']];"
        "if(!auto&&r<lr-1e-9)rows.push(['Check this','The rate you chose is below the legal minimum','neg']);"
        "const nx=J1[1].find(x=>x[0]>y);if(nx)rows.push(['Next step up',pc(nx[1]/100,2)+' after '+nx[0]+' completed years']);"
        "return big('Vacation pay',cad2(v),pc(r,2)+' of '+cad(g,0))+kv(rows)+'<p class=\"note\">Minimums only. Alberta excludes overtime and general holiday pay from the base; Manitoba excludes overtime. Quebec under 1 year: 1 day per full month of service.</p>'}\n")

# ---------- examples ----------
E1 = vac(52000, 'ON', 2)
E2 = vac(52000, 'ON', 6)
E3 = vac(60000, 'FED', 10)
E4 = vac(45000, 'SK', 3)
E5g = 18 * 20 * 52
E5 = vac(E5g, 'BC', 1, n=26)
E6 = vac(48000, 'QC', 3)
AB_base = 50000
AB = AB_base * .04
ON_ot = (50000 + 3000) * .04
E8 = vac(15000, 'ON', 0)
PE_old, PE_new = 40000 * .04, 40000 * .06

EX = [
    ('Ontario, 2 years, $52,000', E1), ('Ontario, 6 years, $52,000', E2), ('Federal job, 10 years, $60,000', E3),
    ('Saskatchewan, 3 years, $45,000', E4), (f'BC part-time, $18 × 20 h × 52 = {m(E5g, 0)}', E5),
    ('Quebec, 3 years, $48,000', E6), ('Ontario, quit after 4 months, $15,000', E8),
]
TEX = '<div id="ex-table">' + table(['Situation', 'Minimum rate', 'Vacation pay', 'Per cheque (26 a year)', 'Weeks off by law'],
                                     [[s, pc(e['r']), m(e['v']), m(e['v'] / 26), f"{e['wk']} weeks"] for s, e in EX]) + '</div>'

AM = [20000, 30000, 40000, 52000, 65000, 80000, 100000]
TA = table(['Yearly gross wages', '4%', '5.77% (3/52)', '6%', '7.69% (4/52)', '8%'],
           [[m(a, 0)] + [m(a * r / 100) for r in (4, 300 / 52, 6, 400 / 52, 8)] for a in AM])

TJ = table(['Jurisdiction', 'Starting minimum', 'Higher minimum', 'Base: notable rules'], [
    ['Ontario', '4%, 2 weeks', '6%, 3 weeks after 5 years', 'Includes overtime, public holiday pay, commissions; excludes tips, expenses, severance'],
    ['British Columbia', '4% (after 5 calendar days), 2 weeks after 12 months', '6%, 3 weeks after 5 years', 'Includes stat holiday pay, paid sick days, past vacation pay'],
    ['Alberta', '4%, 2 weeks after 1 year', '6%, 3 weeks after 5 years', 'Excludes overtime, general holiday pay, termination pay, tips'],
    ['Quebec (CNESST)', '4%, 1 day per month in year 1, then 2 weeks', '6%, 3 weeks after 3 years', 'Reference year usually May 1 to April 30'],
    ['Manitoba', '4%, 2 weeks', '6%, 3 weeks after the 5th year', 'Includes general holiday pay; excludes overtime'],
    ['Saskatchewan', '3/52 (5.77%), 3 weeks', '4/52 (7.69%), 4 weeks after 10 years', 'Includes overtime, public holiday pay, vacation pay'],
    ['New Brunswick', '4%, 2 weeks', '6%, 3 weeks after 8 years', 'Gross wages before deductions'],
    ['Nova Scotia', '4%, 2 weeks', '6% from the 8th year; 3 weeks from the 9th year', 'Most pay except vacation pay itself'],
    ['Prince Edward Island', '4%, 2 weeks', '6%, 3 weeks after 5 years (new Act, June 30, 2026)', 'Earnings from the past 12 months'],
    ['Newfoundland and Labrador', '4%, 2 weeks', '6%, 3 weeks after 15 years', 'Includes commissions and overtime'],
    ['Northwest Territories', '4%, 2 weeks', '6%, 3 weeks from the 6th year', 'Total earnings including overtime'],
    ['Federal (Canada Labour Code)', '4%, 2 weeks after 1 year', '6% after 5 years, 8% after 10 years', 'Every form of pay for work; tips excluded'],
])

BOX = ('<p class="hl-ans" style="background:#F3F8FF;border:1px solid #D6E6FD;border-radius:12px;padding:12px 14px;margin:0 0 14px;line-height:1.6">'
       'In 2026 most Canadian workers get at least <b>4% of gross wages</b> as vacation pay, which rises to 6% after a set number of years: '
       '5 in Ontario, BC, Alberta, Manitoba and PEI, 3 in Quebec. On $52,000 that is <b>$2,080</b> at 4% or $3,120 at 6%. '
       'Saskatchewan starts at 3/52 (5.77%), and federal workplaces reach 8% after 10 years.</p>')

ART = BOX + f'''<h2 id="rules">Vacation pay rules by province (2026)</h2>
<p>Vacation pay is money your employer must pay you on top of your wages so that you are not out of pocket when you take time off. Each province sets its own minimum in its employment standards law. If you work for a bank, an airline, a telecom company or another federally regulated business, the Canada Labour Code applies instead, no matter which province you live in.</p>
<p>Two numbers matter: the <b>percentage</b> (how much money) and the <b>weeks</b> (how much time off). They go together. 4% is roughly two weeks of pay, because two weeks out of 52 is 3.85%, and 4% is a little more than that.</p>
{TJ}
<p>"Gross wages" means pay before tax and other deductions. Each province decides what goes into it. That is why the same $50,000 job can give slightly different vacation pay in Alberta and in Ontario (see the examples below).</p>
<p>Prince Edward Island changed its rule this year. Its new Employment Standards Act came into force on June 30, 2026, and the step up to 3 weeks now comes after 5 years instead of 8. The old table on this page still said 8, so if you read it before, check again.</p>

<h2 id="examples">Worked examples</h2>
<p>Every row below uses this calculator's formula: gross wages × the minimum rate for your province and completed years. The per-cheque column is for people paid every two weeks who get vacation pay added to each pay.</p>
{TEX}
<h3>Ontario, before and after year five</h3>
<p>Priya earns $52,000 a year at a store in Mississauga and has worked there 2 years. Her minimum is 4%: $52,000 × 0.04 = <b>{m(E1['v'])}</b>. That is the same as two weeks of her normal pay ($1,000 a week).</p>
<p>Once she completes 5 years, the rate goes to 6% and her vacation time to 3 weeks. On the same salary she would get {m(E2['v'])}, which is $1,040 more each year.</p>
<h3>A federal job after 10 years</h3>
<p>A bank employee in Halifax earning $60,000 with 10 completed years falls under the Canada Labour Code, not Nova Scotia law. The minimum is 8% and 4 weeks off: <b>{m(E3['v'])}</b>.</p>
<h3>Saskatchewan's 3/52</h3>
<p>Saskatchewan writes its rates as fractions. Three weeks out of 52 is 3/52, or 5.77%. On $45,000: $45,000 × 3 ÷ 52 = <b>{m(E4['v'])}</b>. The province's own example is $28,000 × 3/52 = $1,615.39. After 10 years it becomes 4/52 (7.69%).</p>
<h3>Part-time in BC, paid on every cheque</h3>
<p>Jordan works 20 hours a week at $18 an hour in Kelowna. That is {m(E5g, 0)} a year. At 4% the vacation pay is {m(E5['v'])}. If Jordan and the employer agree in writing to add it to each pay, it shows up as about <b>{m(E5['per'])}</b> on every two-week cheque. Part-time work earns vacation pay the same way full-time work does. It is a percentage, so fewer hours simply means a smaller amount.</p>
<h3>Quebec at three years</h3>
<p>Quebec moves to 3 weeks sooner than any other province: after 3 years of uninterrupted service. A worker in Laval earning $48,000 with 3 years gets 6%, or <b>{m(E6['v'])}</b>. The CNESST counts wages over a reference year that usually runs from May 1 to April 30.</p>
<h3>Leaving after four months</h3>
<p>You quit an Ontario job after 4 months, having earned $15,000. You have not earned any vacation time yet, but you have earned vacation pay: 4% × $15,000 = <b>{m(E8['v'])}</b>. In Ontario it must be paid within 7 days of the job ending or on the next regular pay day, whichever is later.</p>

<h2 id="amounts">Vacation pay at common salaries</h2>
<p>Find your yearly gross wages in the left column. The columns show every rate used somewhere in Canada.</p>
{TA}
<p>One way to sanity-check your pay stub: 4% of a year's wages is a little more than two weeks of pay, and 6% is a little more than three. If your "vacation pay" line is much lower, ask payroll how they worked it out.</p>

<h2 id="base">What counts as wages: overtime, bonuses, holiday pay</h2>
<p>This is where most mistakes happen. Take someone with $50,000 of regular pay and $3,000 of overtime in the year.</p>
<p>In <b>Alberta</b>, overtime pay, general holiday pay and termination pay are left out of the vacation pay base. So 4% applies to $50,000 only: {m(AB)}.</p>
<p>In <b>Ontario</b>, overtime pay, public holiday pay, commissions and non-discretionary bonuses all count. 4% of $53,000 is {m(ON_ot)}, which is $120 more for the same work.</p>
<p>Manitoba also excludes overtime but includes general holiday pay. Saskatchewan, Newfoundland and Labrador and the Northwest Territories include overtime. The federal rule is the broadest: every form of payment for work performed, except tips and gratuities.</p>
<p>A bonus that depends only on your boss's mood (discretionary) usually stays out in Ontario. A bonus tied to targets you hit (non-discretionary) goes in. Expense money, such as a car or travel allowance, does not count anywhere on the list above.</p>

<h2 id="when">When you get paid, and when you take the time</h2>
<p>The default in most places is a lump sum before your vacation starts. BC says at least 7 days before. Quebec, PEI, New Brunswick and Newfoundland and Labrador say before the vacation begins (at least one day before in several of them). Federal employers may pay it up to 14 days ahead.</p>
<p>Many employers instead add 4% to every cheque. Ontario and BC allow that with the employee's written agreement. Alberta allows it each pay period. The catch: if the money arrives with every cheque, you get nothing extra when you actually take the week off. Put it aside, or your "paid" vacation turns into an unpaid one in practice.</p>
<p>Time off must be taken, not just paid out, in most provinces. BC wants it used within 12 months of being earned, the federal rule within 10 months after the year, and PEI within four months after the 12-month work period. Paying cash instead of time off is limited and depends on the province.</p>

<h2 id="leaving">If you quit or are let go</h2>
<p>Any vacation pay you have earned and not been paid is owed when the job ends, even if you were there only a few months. The deadlines differ:</p>
<ul>
<li>Ontario: within 7 days of the end, or the next regular pay day if later.</li>
<li>BC: on the last pay cheque. Five calendar days or less of work earns no vacation pay.</li>
<li>Alberta: within 10 days after the end of the pay period in which the job ended, or 31 days after the last day of work; the employer may choose. 4% if you leave before 12 months.</li>
<li>Manitoba: within 10 working days.</li>
<li>Nova Scotia: within 10 days. Saskatchewan: within 14 days. Federal: within 30 days.</li>
</ul>
<p>If the amount never comes, the place to complain is your province's employment standards office, for example the Ontario Ministry of Labour, the BC Employment Standards Branch, or the CNESST in Quebec. Federal workers go to the Labour Program at Employment and Social Development Canada.</p>

<h2 id="tax">Is vacation pay taxed?</h2>
<p>Yes. It is employment income like any other pay. Your employer deducts income tax, CPP (QPP in Quebec) and EI from it, and it appears on your T4 (and RL-1 in Quebec). Newfoundland and Labrador's guide says this directly. The amount in this calculator is before those deductions.</p>

<h2 id="contract">When your contract beats the minimum</h2>
<p>All figures here are floors. Plenty of employers give 3 weeks from day one, and union agreements often go further. If your contract says 6% from the start, choose 6% in the rate box and the calculator will use it. If you pick a rate below your legal minimum, the result flags it.</p>
<p>A salary employer who gives you paid time off at your normal salary is usually treating that as your vacation pay. What matters is that the total over the year is at least the percentage the law sets. Alberta has its own way of handling monthly-paid employees, so check alberta.ca if that is you.</p>
'''

FAQ = [
    ('How much is 4% vacation pay on $52,000?',
     f'{m(52000 * .04, 0)}. That is about two weeks of pay at $1,000 a week. At 6% it would be {m(52000 * .06, 0)}.'),
    ('When does vacation pay go from 4% to 6%?',
     'After 5 years in Ontario, BC, Alberta, Manitoba, PEI and the Northwest Territories, after 3 years in Quebec, from the 8th year in Nova Scotia, after 8 years in New Brunswick and after 15 years in Newfoundland and Labrador. Federal workplaces go to 6% after 5 years and 8% after 10.'),
    ('Why is Saskatchewan vacation pay 5.77%?',
     'Saskatchewan gives 3 weeks of vacation from the start, so the pay is 3/52 of yearly wages, which is 5.77%. After 10 years it becomes 4/52, or 7.69%.'),
    ('Do part-time workers get vacation pay?',
     'Yes. Vacation pay is a percentage of what you earn, so part-time, casual and seasonal workers get it too. In BC it starts after 5 calendar days; in Newfoundland and Labrador after 5 work days.'),
    ('Is overtime included in vacation pay?',
     'It depends on the province. Ontario, Saskatchewan, Newfoundland and Labrador and the Northwest Territories include overtime. Alberta and Manitoba leave it out.'),
    ('Do I get vacation pay if I quit?',
     'Yes. All earned and unpaid vacation pay is owed when the job ends. In Ontario it is due within 7 days or by the next regular pay day; federally within 30 days.'),
    ('Can my employer add vacation pay to every cheque?',
     'In many provinces, yes. Ontario and BC require your written agreement; Alberta allows it each pay period. You then get no extra money when you take the time off.'),
    ('Did PEI change its vacation rules in 2026?',
     'Yes. The new Employment Standards Act came into force on June 30, 2026. Employees now qualify for 3 weeks of vacation, at 6%, after 5 years instead of 8.'),
    ('Is vacation pay taxable in Canada?',
     'Yes. It is employment income, so income tax, CPP or QPP and EI are deducted, and it is reported on your T4.'),
    ('How many vacation days do I get in Quebec in my first year?',
     'One day for each full month of uninterrupted service, up to two weeks, with vacation pay of 4% of gross wages.'),
]

SRC = (f'<p class="note">Sources (checked {CHK}): '
       '<a href="https://www.canada.ca/en/services/jobs/workplace/federal-labour-standards/vacations-holidays.html" rel="nofollow">Canada Labour Code – annual vacations</a>; '
       '<a href="https://www.ontario.ca/document/your-guide-employment-standards-act-0/vacation" rel="nofollow">Ontario ESA guide – Vacation</a>; '
       '<a href="https://www2.gov.bc.ca/gov/content/employment-business/employment-standards-advice/employment-standards/time-off/vacation" rel="nofollow">BC Employment Standards – Vacation</a>; '
       '<a href="https://www.alberta.ca/vacation-pay" rel="nofollow">Alberta – Vacations and vacation pay</a>; '
       '<a href="https://cnesst.gouv.qc.ca/en/working-conditions/leave/annual-vacation" rel="nofollow">CNESST – Annual vacation</a>; '
       '<a href="https://gov.mb.ca/labour/standards/doc,vacations,factsheet.html" rel="nofollow">Manitoba – Vacations</a>; '
       '<a href="https://www.saskatchewan.ca/business/employment-standards/vacations-and-vacation-pay/annual-vacation-and-vacation-pay/calculating-and-paying-vacation-pay" rel="nofollow">Saskatchewan – Calculating vacation pay</a>; '
       '<a href="https://www.gnb.ca/en/topic/jobs-workplaces/labour-market-workforce/employment-standards/holiday-vacation.html" rel="nofollow">New Brunswick – Holidays and vacation</a>; '
       '<a href="https://novascotia.ca/lae/employmentrights/vacationleavepay.asp" rel="nofollow">Nova Scotia – Vacation time and pay</a>; '
       '<a href="https://www.princeedwardisland.ca/en/information/justice-and-public-safety/vacation-and-vacation-pay" rel="nofollow">PEI – Vacation and vacation pay</a> and '
       '<a href="https://www.princeedwardisland.ca/en/information/workforce-and-advanced-learning/changes-to-the-employment-standards-act" rel="nofollow">2026 changes</a>; '
       '<a href="https://www.gov.nl.ca/gs/files/Your-Rights-At-Work.pdf" rel="nofollow">Newfoundland and Labrador – Your Rights at Work</a>; '
       '<a href="https://www.ece.gov.nt.ca/sites/ece/files/resources/2025-09_-employment_standards_fact_sheet.pdf" rel="nofollow">NWT – Employment standards fact sheet</a>. '
       'Yukon and Nunavut are not covered here. Examples use this calculator’s formula. Minimums only; not legal advice.</p>')

ART += '<h2 id="faq" style="margin-top:22px">Frequently asked questions</h2>' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + SRC

TITLE = 'Vacation Pay Calculator Canada 2026 – 4%, 6% or 8% by Province'
DESC = ('Work out vacation pay in Canada for 2026: 4% for 2 weeks, 6% after 3–15 years depending on province, '
        'Saskatchewan 3/52, federal 8% after 10 years.')

if __name__ == '__main__':
    for s, e in EX:
        print(s, e)
    print(AB, ON_ot, PE_old, PE_new, len(TITLE), len(DESC))
    out = build(P, TITLE, DESC, ART, FAQ, form=form, calc=calc)
    add_top(out, [('By', 'Hong Life Calculators'), ('Checked', CHK), ('Sources', 'Provincial employment standards, Canada Labour Code')],
            [('form', 'Calculator'), ('rules', 'Rules by province'), ('examples', 'Worked examples'), ('amounts', 'Common salaries'),
             ('base', 'What counts as wages'), ('when', 'When it is paid'), ('leaving', 'Quitting or let go'), ('tax', 'Tax'),
             ('contract', 'Above the minimum'), ('faq', 'FAQ')],
            'On this page', views=('#ex-table', 'en'))
    print(out)
