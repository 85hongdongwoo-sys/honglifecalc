"""/ph/gwa-calculator.html (2026-12-13) — English (Philippines).

Calculator formula (original, kept): GWA = Σ(grade × units) ÷ Σ(units), rows with grade > 0 and units > 0 only.
Changes (input ids g0–g5 / u0–u5 kept, g6/u6 and g7/u7 added so a full 8-subject semester fits):
- Original labels "Excellent ≤1.2 / Very good ≤1.5 / Good ≤2 / Passing ≤3 / Failing" were not tied to any official
  rule. Now the label names the UP cut-offs it actually meets (summa 1.20, magna 1.45, cum laude 1.75; University
  Scholar 1.45, College Scholar 1.75; passing 3.00) and says other schools differ.
- Original silently mixed scales (e.g. 1.25 and 92 in one list gave a meaningless number). Now it refuses and says so.
- Percentage averages (75–100) also show the UP admissions conversion (lowest passing grade 75):
  1.00 for 97–100, otherwise 1 + (97 − grade) × 2 ÷ 22 (checked against the guide's own examples 96 → 1.0910,
  90 → 1.6364, 80 → 2.5454).
- Shows total units and total grade points (needed for the "what do I need next semester" example).
No other page uses this calc (grep "v<=1.2?'Excellent'" in /tmp/hl_orig: only this page).

Checked 13 Dec 2026:
- UP Diliman OUR, Graduation with Honors (our.upd.edu.ph/files/acadinfo/GRADUATION WITH HONORS.pdf): summa 1.20, magna 1.45,
  cum laude 1.75; ≥75% of units at UP; 2 years residence; only resident credit; ≥15 units or normal load per term;
  barred if found guilty of cheating/dishonesty or suspended ≥1 year. All prescribed + elective grades count; excess
  electives chosen chronologically.
- UP Diliman General Catalogue, Academic Information (our.upd.edu.ph/files/catalogue/ACADEMIC INFORMATION.pdf):
  scale 1.00/1.25 Excellent, 1.50/1.75 Very Good, 2.00/2.25 Good, 2.50/2.75 Satisfactory, 3.00 Pass, 4.00 Conditional,
  Inc, 5.00 Fail; P/F and S/U not used in GWA; Inc excluded from scholastic standing; 4.00 counts until removed;
  University Scholar 1.45, College Scholar 1.75; standing bands (below 3.00 in 25–49% of units warning, 50–75% probation,
  ≥76% dismissal, 100% permanent disqualification); graduate students CWAG 2.00.
- UPOU Registrar, Graduation with Honors (registrar.upou.edu.ph/?p=600): same 1.20 / 1.45 / 1.75.
- UP Diliman Admissions, Grade Conversion Guide (ac.upd.edu.ph ... Grade_Conversion_Guide.pdf): 97–100 → 1.0, lowest
  passing grade → 3.0, examples with 75: 96 → 1.0910, 90 → 1.6364, 80 → 2.5454.
- DepEd DM 74 s. 2025 (deped.gov.ph): final grade of at least 75 needed in each subject (SHS pilot); final grades are
  averages of quarterly grades; transmutation under DO 8 s. 2015 still used for SY 2025-2026.

Left out (not confirmed on an official page today): DepEd descriptor bands (Outstanding 90–100 etc.) and DO 15 s. 2026
details (deped.gov.ph PDF could not be opened; only news reports), PUP percentage table (handbook text garbled),
Dean's/President's List cut-offs for other schools, DOST/CHED scholarship GWA requirements.
"""
import sys
sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/ph/gwa-calculator.html'
CHK = '13 December 2026'


def gwa(rows):
    s = sum(g * u for g, u in rows)
    u = sum(u for g, u in rows)
    return s / u, s, u


def f4(x):
    return f'{x:.4f}'


def up_conv(p):
    return 1.0 if p >= 97 else 1 + (97 - p) * 2 / 22


ROWS = ''
DEF = [('1.25', '3'), ('1.50', '3'), ('1.75', '3'), ('2.00', '3'), ('1.25', '1'), ('', ''), ('', ''), ('', '')]
for i, (g, u) in enumerate(DEF):
    ROWS += (f'<div class="two"><label class="f"><span>Subject {i + 1} grade</span><input id="g{i}" inputmode="decimal" value="{g}"></label>'
             f'<label class="f"><span>Units</span><input id="u{i}" inputmode="decimal" value="{u}"></label></div>')
form = ('<form class="card" id="form" onsubmit="return false"><h2>Your subjects</h2>' + ROWS +
        '<small style="display:block;color:var(--muted,#5B6B82);margin-top:6px">Use one scale only: 1.00–5.00 (college) or a percentage like 88 (senior high school). '
        'Leave INC, DRP and Pass/Fail subjects blank. For a plain average, enter 1 as the units of every subject.</small></form>')

calc = '''function calc(){let s=0,u=0,lo=0,hi=0,n=0;for(let i=0;i<8;i++){const g=num('g'+i),w=num('u'+i);if(g>0&&w>0){s+=g*w;u+=w;n++;if(g<=5)lo++;else hi++}}
 if(!u)return big('GWA','—','Enter grades and units');
 if(lo&&hi)return big('GWA','—','Mixed scales: use either 1.00–5.00 grades or percentages, not both');
 const v=s/u,rows=[['Subjects counted',N(n,0)],['Total units',N(u,2)],['Total grade points (grade × units)',N(s,4)]];let lab;
 if(lo){lab=v<=1.2?'Within UP summa cum laude cut-off (1.20)':v<=1.45?'Within UP magna cum laude / University Scholar cut-off (1.45)':v<=1.75?'Within UP cum laude / College Scholar cut-off (1.75)':v<=3?'Passing average (3.00 or better)':'Average is below passing (worse than 3.00)';
  rows.push(['Note','Honors cut-offs shown are UP’s; your school’s may differ'])}
 else{lab=v>=75?'At or above 75, the DepEd passing grade':'Below 75, the DepEd passing grade';
  if(v>=75&&v<=100)rows.push(['UP admissions conversion (lowest passing 75)',N(v>=97?1:1+(97-v)*2/22,4)])}
 return big('GWA',N(v,4),N(u,1)+' units · '+lab)+kv(rows)}
'''

# ---------- examples (same formula as the calculator) ----------
EX1 = [(1.25, 3), (1.50, 3), (1.75, 3), (2.00, 3), (1.25, 1)]
g1, s1, u1 = gwa(EX1)
EX2 = [(1.00, 5), (2.50, 3), (2.00, 3), (1.75, 3)]
g2, s2, u2 = gwa(EX2)
EX2b = [(2.50, 5), (1.00, 3), (2.00, 3), (1.75, 3)]
g2b, *_ = gwa(EX2b)
EX3 = [(1.50, 3), (1.50, 3), (1.75, 3), (1.50, 3), (1.25, 3), (1.75, 3)]
g3, s3, u3 = gwa(EX3)
EX3f = EX3[:-1] + [(5.00, 3)]
g3f, *_ = gwa(EX3f)
EX3i = EX3[:-1]
g3i, *_ = gwa(EX3i)
EX4 = [(92, 1), (88, 1), (85, 1), (90, 1), (94, 1), (87, 1), (89, 1), (91, 1)]
g4, s4, u4 = gwa(EX4)
EX1b = [(1.25, 3), (1.50, 3), (1.75, 3), (2.00, 3), (1.25, 3)]
g1b, *_ = gwa(EX1b)

T_EX = table(['Case', 'Grades × units', 'Grade points ÷ units', 'GWA'], [
    ['Typical semester', '1.25×3, 1.50×3, 1.75×3, 2.00×3, 1.25×1', f'{s1:.2f} ÷ {u1}', f4(g1)],
    ['Heavy 5-unit subject is your best', '1.00×5, 2.50×3, 2.00×3, 1.75×3', f'{s2:.2f} ÷ {u2}', f4(g2)],
    ['Heavy 5-unit subject is your worst', '2.50×5, 1.00×3, 2.00×3, 1.75×3', f'{gwa(EX2b)[1]:.2f} ÷ {gwa(EX2b)[2]}', f4(g2b)],
    ['Six 3-unit subjects', '1.50, 1.50, 1.75, 1.50, 1.25, 1.75 (3 units each)', f'{s3:.2f} ÷ {u3}', f4(g3)],
    ['Same, but one 5.00', '1.50, 1.50, 1.75, 1.50, 1.25, 5.00', f'{gwa(EX3f)[1]:.2f} ÷ {gwa(EX3f)[2]}', f4(g3f)],
    ['Senior high, 8 subjects (percent)', '92, 88, 85, 90, 94, 87, 89, 91 (1 each)', f'{s4:.0f} ÷ {u4}', f'{g4:.4f}'],
])

# what do I need next semester (cumulative)
prev_u, prev_g = 63, 1.82
nxt_u, target = 21, 1.75
need = (target * (prev_u + nxt_u) - prev_g * prev_u) / nxt_u
prev_u2, prev_g2, nxt_u2 = 120, 1.80, 18
need2 = (target * (prev_u2 + nxt_u2) - prev_g2 * prev_u2) / nxt_u2

# one grade step on different units
step3 = 0.25 * 3 / 21
step5 = 0.25 * 5 / 23

CONV = [97, 96, 93, 90, 88, 85, 80, 75]
T_CONV = table(['Percentage average', 'UP admissions equivalent (lowest passing 75)'],
               [[str(p), f4(up_conv(p))] for p in CONV])

T_SCALE = table(['UP grade', 'Meaning', 'Counts in GWA?'], [
    ['1.00, 1.25', 'Excellent', 'Yes'],
    ['1.50, 1.75', 'Very Good', 'Yes'],
    ['2.00, 2.25', 'Good', 'Yes'],
    ['2.50, 2.75', 'Satisfactory', 'Yes'],
    ['3.00', 'Pass (lowest passing grade)', 'Yes'],
    ['4.00', 'Conditional', 'Yes, until removed'],
    ['5.00', 'Fail', 'Yes'],
    ['INC', 'Incomplete', 'No (left out of scholastic standing)'],
    ['P / F, S / U', 'Pass–fail type subjects', 'No'],
])

T_HON = table(['Recognition at UP', 'GWA needed (or better)', 'When it is checked'], [
    ['Summa cum laude', '1.20', 'At graduation'],
    ['Magna cum laude', '1.45', 'At graduation'],
    ['Cum laude', '1.75', 'At graduation'],
    ['University Scholar', '1.45', 'Each semester'],
    ['College Scholar', '1.75', 'Each semester'],
])

BOX = ('<p class="hl-ans" style="background:#F3F8FF;border:1px solid #D6E6FD;border-radius:12px;padding:12px 14px;margin:0 0 14px;line-height:1.6">'
       '<b>Quick answer:</b> GWA = (each grade × its units, added up) ÷ total units. Grades of 1.25, 1.50, 1.75 and 2.00 in four 3-unit subjects '
       f'plus 1.25 in a 1-unit subject give <b>{f4(g1)}</b>. On UP’s scale, lower is better: 1.75 or better is cum laude range, '
       '1.45 magna, 1.20 summa (UP rules checked December 2026). Other schools set their own cut-offs.</p>')

ART = BOX + f'''<h2 id="compute">How to compute your GWA by hand</h2>
<p>Take the grades from your class card or portal. Next to each one, write the number of units. Multiply each grade by its units. Add those products. Then divide by the total units.</p>
<p>A real example. You got 1.25 in a 3-unit math class, 1.50 in 3-unit English, 1.75 in 3-unit Filipino, 2.00 in 3-unit history and 1.25 in a 1-unit lab. The products are 3.75, 4.50, 5.25, 6.00 and 1.25. They add up to <b>{s1:.2f}</b>. Divide by 13 units and you get <b>{f4(g1)}</b>.</p>
<p>That is all the calculator above does. It just saves you from a calculator app and a scratch paper, and it won’t forget a subject. The default numbers are this exact example, so you can check it against your own math.</p>
<p>“Units” are the credit weight of a subject. Most lecture subjects carry 3 units; a lab may carry fewer. You will find the units on your registration form or study load. A subject with more units pulls the average harder.</p>

<h2 id="examples">Worked examples</h2>
<p>All six rows below were run through the same formula the calculator uses. Try any of them to see the same answer.</p>
<div id="ex-table">{T_EX}</div>
<p>Rows two and three use the same grades, just switched around. When your 1.00 is the 5-unit subject, you land at {f4(g2)}. When the 2.50 is the 5-unit one, you drop to {f4(g2b)}. Same grades, different GWA. That is why students worry most about their heavy major subjects.</p>
<p>Rows four and five show what one failing grade does. Six subjects averaging {f4(g3)} become {f4(g3f)} when the last 1.75 turns into a 5.00. One subject out of six moved the average by more than half a grade.</p>
<p>The senior high row uses percentages and 1 unit for each subject, so it is a plain average: {s4:.0f} ÷ 8 = {g4:.4f}.</p>

<h2 id="scale">The 1.00–5.00 scale, explained</h2>
<p>Most state universities and many private colleges in the Philippines grade from 1.00 to 5.00, where 1.00 is the top grade. It feels backwards if you came from senior high, where a 98 beats an 85. Here, the smaller number wins.</p>
<p>The University of the Philippines lists its scale in the General Catalogue like this:</p>
{T_SCALE}
<p>A 4.00 is the odd one. It is a conditional grade: not yet a pass, not yet a fail. Until it is removed, UP counts it in your average as 4.00, so it hurts. INC is left out of the computation until you complete the subject, and then the final grade goes in.</p>
<p>Other schools use the same numbers but different words or extra steps such as 1.10 or 2.40. Some colleges use percentages or a 4.0 scale instead. The math does not change: grade times units, divided by units. Only the cut-offs differ.</p>

<h2 id="honors">GWA for Latin honors and scholar lists</h2>
<p>At UP, honors are based on the GWA at graduation. The Office of the University Registrar sets these minimums:</p>
{T_HON}
<p>Hitting the number is not enough. UP also requires that you completed at least 75% of your units at the university, stayed in residence at least two years right before graduating, and carried at least 15 units or the normal load each term, unless an underload was approved for reasons like health or work. Only resident credit counts. A student found guilty of cheating or suspended for a year or more cannot graduate with honors.</p>
<p>Students at other universities should look up their own student handbook. Cut-offs for Dean’s List, President’s List and Latin honors vary a lot between schools, and some add rules like “no grade lower than 2.50”. We do not list those here because we could not confirm them from each school today.</p>
<p>Honestly, if you are aiming for cum laude, the semester-by-semester GWA matters less than avoiding a single 5.00 or 4.00 in a heavy subject. One bad grade can take two good semesters to undo.</p>

<h2 id="target">What do I need next semester?</h2>
<p>This is the question people ask most after seeing their GWA. You need your current GWA, the units it covers, and the units you will take next.</p>
<p>Say your GWA is {prev_g:.2f} after {prev_u} units, and you want 1.75 after the next {nxt_u} units. You need ({target:.2f} × {prev_u + nxt_u} − {prev_g:.2f} × {prev_u}) ÷ {nxt_u} = <b>{need:.4f}</b> next semester. Doable.</p>
<p>Now say you are a fourth-year student at {prev_g2:.2f} after {prev_u2} units with {nxt_u2} units left. You would need {need2:.4f}. That is possible, but it means mostly 1.25s and 1.50s, with no slip-ups. The more units you already have, the less one semester can move your average. Plan early.</p>
<p>The calculator can check this for you: enter your current GWA as one “subject” with your completed units, then add next semester’s expected grades.</p>

<h2 id="units">Why units matter so much</h2>
<p>A quarter-step change, from 1.50 to 1.75, in a 3-unit subject moves a 21-unit semester by {step3:.4f}. The same change in a 5-unit subject inside a 23-unit semester moves it by {step5:.4f}. Small numbers, but cum laude is decided at the second decimal.</p>
<p>So if you have to choose where to spend extra study hours, the heavy subjects give you the most GWA per hour. Not a pleasant truth when the heavy subject is also the hard one.</p>

<h2 id="percent">Percentages and senior high school</h2>
<p>In basic education, DepEd grades in percentages. A final grade of at least <b>75</b> is needed to pass a subject; DepEd’s memo on the senior high school pilot curriculum repeats this. Final grades are averages of the quarterly grades.</p>
<p>For senior high, you usually want a simple average of your final grades, not a unit-weighted one. Put 1 in every units box and the calculator gives exactly that.</p>
<p>Report-card grades are transmuted grades under DepEd’s grading rules, so they can differ from your raw test scores. Use the grades printed on your card.</p>
<h3>Converting a percentage to the 1.00–5.00 scale</h3>
<p>Many students applying to college ask how their percentage average looks on the 1–5 scale. There is no single national table. UP Diliman’s admissions office publishes one approach in its Grade Conversion Guide: 97 to 100 becomes 1.0, the school’s lowest passing grade becomes 3.0, and the grades in between are spread evenly. With a lowest passing grade of 75:</p>
{T_CONV}
<p>The calculator shows this conversion when you enter percentages. Treat it as UP’s method only. Your target school may convert differently, or not convert at all.</p>

<h2 id="mistakes">Common mistakes</h2>
<p>Forgetting units is the big one. If you just average 1.25, 1.50, 1.75, 2.00 and 1.25, you get 1.55. With units, the 1-unit lab counts less and the answer is {f4(g1)}.</p>
<p>Mixing scales is the second. A 1.25 and a 92 in the same list make no sense together, so the calculator now stops and tells you.</p>
<p>Third: counting INC as 0 or as 5.00. At UP it is left out until completed. A DRP or dropped subject is usually not graded at all, so leave it blank too. If unsure, your registrar’s computation on your True Copy of Grades or Transcript of Records is the one that counts.</p>
<p>Fourth: assuming PE and NSTP count. Schools treat them differently. Check your handbook before you panic about a PE grade.</p>
'''

FAQ = [
    ('How do I compute my GWA?',
     f'Multiply each grade by its units, add the results, and divide by the total units. Example: 1.25, 1.50, 1.75 and 2.00 in 3-unit subjects plus 1.25 in a 1-unit subject = {s1:.2f} ÷ 13 = {f4(g1)}.'),
    ('Is 1.75 a good GWA?',
     'Yes. On the 1.00–5.00 scale it sits in the “Very Good” band at UP, and it is exactly the UP cut-off for cum laude and College Scholar. Other schools may set different cut-offs.'),
    ('What GWA do I need for Latin honors?',
     'At UP: 1.20 or better for summa cum laude, 1.45 for magna cum laude and 1.75 for cum laude, plus residence, load and conduct rules. Check your own school’s handbook for its cut-offs.'),
    ('What is a passing GWA?',
     'On the UP scale, 3.00 is the lowest passing grade for a subject. In DepEd basic education, 75 is the passing final grade.'),
    ('Is 1.0 or 5.0 the highest grade?',
     '1.00 is the highest. 5.00 is a failing grade. The scale runs the opposite way from percentages.'),
    ('Do INC and dropped subjects count in GWA?',
     'At UP, INC is left out of scholastic standing until it is completed. Leave INC, DRP and pass–fail subjects blank in this calculator. Your registrar has the final say.'),
    ('Does a 4.00 count in my GWA?',
     'At UP, yes. A 4.00 is a conditional grade and is counted as 4.00 in your average until it is removed. Ask your college how removal works for that subject.'),
    ('How do I convert my percentage grade to the 1.0–5.0 scale?',
     'There is no national table. UP Diliman admissions uses 97–100 = 1.0 and the lowest passing grade = 3.0, spread evenly between. With 75 as lowest passing, 90 becomes 1.6364 and 85 becomes 2.0909.'),
    ('How do I get a simple average instead of a weighted one?',
     'Enter 1 as the units of every subject. The calculator then adds the grades and divides by how many subjects you entered.'),
    ('What GWA do I need next semester to reach my target?',
     f'Use (target × all units after next term − current GWA × current units) ÷ next term’s units. From {prev_g:.2f} after {prev_u} units, reaching 1.75 after {nxt_u} more units needs {need:.4f}.'),
]

SRC = (f'Sources (checked {CHK}): '
       '<a href="https://www.our.upd.edu.ph/files/acadinfo/GRADUATION%20WITH%20HONORS.pdf" rel="nofollow">UP Diliman Office of the University Registrar – Graduation with Honors</a>; '
       '<a href="https://our.upd.edu.ph/files/catalogue/ACADEMIC%20INFORMATION.pdf" rel="nofollow">UP Diliman General Catalogue – Academic Information (grading system, scholars, scholastic standing)</a>; '
       '<a href="https://registrar.upou.edu.ph/?p=600" rel="nofollow">UP Open University Registrar – Graduation with Honors</a>; '
       '<a href="https://www.ac.upd.edu.ph/acmedia/images/academics/admissions/Grade_Conversion_Guide.pdf" rel="nofollow">UP Diliman Admissions – Grade Conversion Guide</a>; '
       '<a href="https://www.deped.gov.ph/wp-content/uploads/DM-74-s.-2025_Interim-Guidelines-for-the-Assessment-and-Grading-System-for-the-Pilot-Implementation-of-the-Strengthened-Senior-High-School-Curriculum.pdf" rel="nofollow">DepEd DM 74, s. 2025 – Interim assessment and grading guidelines (SHS)</a>. '
       'Examples computed with this calculator’s formula. Your registrar’s computation is final.</p>')

ART += ('<h2 id="faq" style="margin-top:22px">Frequently asked questions</h2>' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ)
        + '<p class="note">' + SRC)

TITLE = 'GWA Calculator Philippines 2026 – Weighted Average & Latin Honors'
DESC = (f'Compute your general weighted average (grade × units ÷ units). Example: {f4(g1)}. UP cut-offs: 1.20 summa, 1.45 magna, '
        '1.75 cum laude. Percent and 1–5 scales.')

if __name__ == '__main__':
    print(g1, g2, g2b, g3, g3f, g4, need, need2, step3, step5, len(TITLE), len(DESC))
    out = build(P, TITLE, DESC, ART, FAQ, form=form, calc=calc)
    add_top(out, [('By', 'Hong Life Calculator'), ('Checked', CHK), ('Sources', 'UP Registrar, UP Catalogue, DepEd')],
            [('form', 'Calculator'), ('compute', 'Compute by hand'), ('examples', 'Worked examples'), ('scale', 'The 1–5 scale'),
             ('honors', 'Latin honors'), ('target', 'GWA needed next sem'), ('units', 'Why units matter'),
             ('percent', 'Percentages & SHS'), ('mistakes', 'Common mistakes'), ('faq', 'FAQ')],
            'On this page', views=('#ex-table', 'en'))
    print(out)
