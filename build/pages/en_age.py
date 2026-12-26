"""/en/age-calculator.html — enriched 2026-12-06 (structure from hi_age.py). Examples use the page's own method
(g.js C.age with the day-borrow fix from build/patch_age_borrow.py), re-implemented below and cross-checked in Playwright.
Only outside fact: Korea's 'international age' law in force 28 June 2023 (korea.kr / moleg.go.kr)."""
import sys, re, json, calendar; sys.path.insert(0, '/home/claude/honglifecalc/build')
from datetime import date
from enrich_lib import build, table, add_top
P = '/en/age-calculator.html'
CHK = '6 December 2026'
T = date(2026, 12, 6)


def age(b, d):
    y = d.year - b.year; m = d.month - b.month; dd = d.day - b.day
    if dd < 0:
        m -= 1; pmy, pm = (d.year, d.month - 1) if d.month > 1 else (d.year - 1, 12)
        last = calendar.monthrange(pmy, pm)[1]; dd = (d - date(pmy, pm, min(b.day, last))).days
    if m < 0: y -= 1; m += 12
    days = (d - b).days
    # next birthday as in g.js: new Date(year, month, day) rolls 29 Feb to 1 Mar
    def bd(yr):
        try: return date(yr, b.month, b.day)
        except ValueError: return date(yr, 3, 1)
    nb = bd(d.year)
    if nb < d: nb = bd(d.year + 1)
    return y, m, dd, days, (nb - d).days, y * 12 + m, days // 7


MN = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
fd = lambda x: f"{x.day} {MN[x.month-1]} {x.year}"
pl = lambda n, w: f"{n} {w}{'' if n == 1 else 's'}"
cases = [(date(1990, 5, 15), T), (date(2000, 1, 1), T), (date(2008, 12, 6), T), (date(2004, 2, 29), T),
         (date(1985, 12, 25), T), (date(2008, 1, 31), date(2026, 3, 1))]
R = []; A = {}
for b, d in cases:
    y, m, dd, days, nxt, tm, wk = age(b, d); A[b] = (y, m, dd, days, nxt, tm, wk); print(b, d, y, m, dd, days, nxt, tm, wk)
    R.append([fd(b), fd(d), f"{pl(y,'year')} {pl(m,'month')} {pl(dd,'day')}", f"{days:,}", f"{wk:,}", pl(nxt, 'day')])
assert A[date(1990, 5, 15)][:3] == (36, 6, 21) and A[date(2008, 1, 31)][:3] == (18, 1, 1)
by = [[str(yr), str(2026 - yr - 1), str(2026 - yr)] for yr in (1960, 1970, 1975, 1980, 1985, 1990, 1995, 2000, 2005, 2010)]
y90 = A[date(1990, 5, 15)]

FAQ = [
    ('How old am I if I was born in 1990?',
     f'In 2026 you are 35 until your birthday and 36 after it. Someone born on 15 May 1990 is {y90[0]} years, {y90[1]} months and {y90[2]} days old on {CHK}.'),
    ('How do I calculate my exact age?',
     'Count the birthdays you have had (full years). Then count the full months since your last birthday. Then count the days since the same date last month. Example: 15 May 1990 to 6 December 2026 = 36 years, 6 months, 21 days.'),
    ('How many days old am I?',
     f'Enter your date of birth and read “Total days”. A person born on 15 May 1990 is {y90[3]:,} days old on {CHK}. Leap years (366 days) are counted.'),
    ('How is age counted for someone born on 29 February?',
     f'In a leap year the birthday is 29 February. In other years this calculator counts the next birthday as 1 March. On {CHK}, someone born on 29 February 2004 is {A[date(2004,2,29)][0]} years, {A[date(2004,2,29)][1]} months and {A[date(2004,2,29)][2]} days old.'),
    ('What if a month is shorter than my birth date?',
     'If you were born on the 31st and the last month had only 30 or 28 days, the calculator counts from that month’s last day. Born 31 January 2008, on 1 March 2026 you are 18 years, 1 month, 1 day.'),
    ('Can I work out my age on a past or future date?',
     'Yes. Change “Age on date” to any date, for example the closing date of a job or exam application. The calculator then shows your age on that day.'),
    ('What is Korean age?',
     'Korea counted everyone as 1 at birth and added a year every 1 January. Since 28 June 2023 the law uses international age (the same as this calculator) for official purposes.'),
]

art = f'''<h2 id="examples-h">Age examples</h2>
<div id="examples">{table(['Born', 'Age on', 'Exact age', 'Total days', 'Total weeks', 'Next birthday in'], R)}</div>
<p class="note">Worked out with this calculator. The last row shows a short-month case.</p>
<h2 id="year">How old am I in 2026? Quick table by birth year</h2>
{table(['Born in', 'Age before your 2026 birthday', 'Age after your 2026 birthday'], by)}
<p class="note">Simple rule: 2026 − birth year, minus 1 if your birthday hasn’t come yet this year.</p>
<h2 id="how">How the age calculator works</h2>
<p><b>Example first.</b> Born 15 May 1990, today is 6 December 2026. Years: your 36th birthday was 15 May 2026, so <b>36 years</b>. Months: from 15 May to 15 November is <b>6 months</b>. Days: from 15 November to 6 December is <b>21 days</b>. Age = <b>36 years, 6 months, 21 days</b>.</p>
<ul><li><b>Full years</b> = the number of birthdays you have had.</li>
<li><b>Months</b> = full months since your last birthday.</li>
<li><b>Days</b> = days since your last “monthly birthday” (the same date last month).</li>
<li><b>Total days</b> = every day from your birth date to the chosen date, leap days included.</li>
<li><b>Leap year</b> = a year with 29 February (366 days): every 4 years, except century years not divisible by 400. So 2000 was a leap year and 2100 will not be.</li></ul>
<h3>Common mistakes</h3>
<ul><li><b>Only subtracting years.</b> 2026 − 2000 = 26, but if your birthday hasn’t come yet you are still 25.</li>
<li><b>Using the wrong date.</b> Forms often ask for your age on a set date (a cut-off date). Put that date in “Age on date”.</li>
<li><b>Mixing time zones.</b> The calculator uses whole calendar days, not the hour you were born.</li></ul>
<h2 id="faq" style="margin-top:22px">Frequently asked questions</h2>''' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + f'''
<p class="note">Sources (checked {CHK}): age rules from the Gregorian calendar; examples worked out with this calculator. Korean age: <a href="https://www.korea.kr/news/policyNewsView.do?newsId=148916838" rel="nofollow">Korea.kr – international age law in force from 28 June 2023</a>.</p>'''

SUM = (f'<b>Quick answer:</b> your age is the number of birthdays you have had, then the months and days since the last one. '
       f'Born 15 May 1990, you are <b>36 years, 6 months and 21 days</b> old on {CHK} ({y90[3]:,} days). '
       'If you were born in 2000 you are 25 before your 2026 birthday and 26 after it.')
sp = '/home/claude/honglifecalc/build/summaries.json'
sm = json.load(open(sp, encoding='utf-8')); sm[P] = SUM
json.dump(sm, open(sp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

out = build(P, 'Age Calculator – How Old Am I? Exact Age in Years, Months and Days',
            'Find your exact age in years, months and days from your date of birth, plus total days, weeks and days to your next birthday. With a 2026 birth-year table.',
            art, FAQ)
s = open(out, encoding='utf-8').read()
s = re.sub(r'<section class="card help">.*?</section>\n', '', s, count=1, flags=re.S)
s = s.replace('<section class="panel" data-calc="age">', '<section class="app"></section><section class="panel" data-calc="age" id="calc">', 1)
assert s.count('card help') == 1
open(out, 'w', encoding='utf-8').write(s)
add_top(out, [('By', 'Hong Life Calculators'), ('Checked', CHK), ('Method', 'the calculator’s own formula')],
        [('calc', 'Calculator'), ('examples-h', 'Examples'), ('year', 'Age by birth year'), ('how', 'How it works'), ('faq', 'FAQ')], 'On this page')
t = open(out, encoding='utf-8').read(); t = t.replace('<section class="app"></section>', '', 1)
open(out, 'w', encoding='utf-8').write(t)
print(out)
