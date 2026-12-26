"""Ontario top 6 average calculator (/ca/ontario-top-6-average-calculator.html), enriched 2026-12-10.
Checked 2026-12-10 on official pages only:
- ontario.ca/page/earning-your-high-school-diploma: OSSD 30 credits (18 compulsory if Grade 9 in 2023 or earlier,
  17 if 2024 or later), 40 hours community involvement, OSSLT, 2 online credits (Grade 9 in 2020-21 or later),
  financial literacy: 70 % or higher in compulsory Grade 10 math (from Sept 2025).
- ouinfo.ca/help/faqs/: most universities use Grade 12 U/M grades, "often ... your best six 4U/M courses or equivalent";
  prerequisites in the average vary by university; repeated-course policy differs; Grade 11 U/M for early offers.
- uwaterloo.ca admission-average: top six Grade 12 U/M incl. program-required courses; C, O, co-op not used; mid-term
  or predicted grades if no final; worked example 82, 84, 80, 78 + 86, 83 = 82.2 %.
- uwaterloo.ca offer-timing: offers Dec-May, most in May; accept until 11:59 p.m. ET June 1, 2027.
- torontomu.ca Ontario requirements: best six Grade 12 U/M; may include repeated/upgraded marks; average may or may not
  include prerequisites; minimum overall average 70 %; ENG4U required for all programs; averages to two decimals, not rounded.
- utm.utoronto.ca requirements: minimum average (ENG4U + best five grade 12 U/M) at least 75 %, ENG4U min 70 %.
- uottawa.ca Ontario admission requirements: top six 4U/4M/DU incl. prerequisites; highest level of math attempted.
- ouinfo.ca/universities/mcmaster: up to 2 repeated courses → highest mark; co-op excluded; courses after June 30 excluded;
  rolling offers from Feb 2027 with 6 midterm or 3 final 4U/M grades.
- ouinfo.ca/universities/western: six 12U/M (excluding co-op) incl. ENG4U; 2 repeats → highest, 3+ → average of attempts.
- queensu.ca admission procedures: most recent grade used for repeated courses.
- nipissingu.ca average calculations: best six 4U/M incl. prerequisites; higher grade if repeated; scholarship average:
  best six without prerequisite rule, finals as of June 30.
- brocku.ca Ontario secondary schools: minimum 70 %; early offers in December on Grade 11 (expected averages in the 90s);
  co-op not counted; acceptance deadline June 1.
- ouac.on.ca/guide/undergrad-fees (last updated Oct 1, 2026): base fee $159 for 3 choices, $51 per extra choice.
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from enrich_lib import build, table, add_top

P = '/ca/ontario-top-6-average-calculator.html'
CHK = 'Dec 10, 2026'


def top6(marks):
    """marks = list of (mark, required). Same rule as the page: required first (max 6), then best others."""
    req = sorted([m for m, r in marks if r], reverse=True)[:6]
    used = list(req)
    rest = sorted([m for m, r in marks if not r], reverse=True)[:6 - len(req)]
    used += rest
    return sum(used) / 6, used


def f2(x):
    return f'{int(x * 100 + 1e-7) / 100:.2f}%'  # two decimals, cut not rounded (TMU style)


def f1(x):
    return f'{x:.1f}%'


# worked examples (same formula as calc below)
E1 = [(92, 1), (88, 1), (85, 0), (90, 0), (81, 0), (79, 0)]
E2 = [(84, 1), (91, 1), (88, 1), (86, 1), (89, 1), (95, 0), (93, 0), (78, 0)]
E2b = [(m, 0) for m, _ in E2]
E3 = [(72, 1), (90, 0), (88, 0), (87, 0), (86, 0), (85, 0)]
E3b = [(80, 1), (90, 0), (88, 0), (87, 0), (86, 0), (85, 0)]
E4 = [(82, 1), (84, 1), (80, 1), (78, 1), (86, 0), (83, 0)]  # Waterloo's own published example
a1, u1 = top6(E1); a2, u2 = top6(E2); a2b, _ = top6(E2b); a3, _ = top6(E3); a3b, _ = top6(E3b); a4, _ = top6(E4)
# repeat example: ENG4U 74 first try, 82 on retake (or 71 on retake)
base = [(88, 0), (86, 0), (85, 0), (84, 0), (83, 0)]
r_hi, _ = top6(base + [(82, 1)]); r_lo, _ = top6(base + [(74, 1)]); r_q, _ = top6(base + [(71, 1)])
# 7th course does not help unless it beats the lowest counted one
E5 = [(90, 1), (85, 1), (80, 0), (79, 0), (78, 0), (77, 0)]
a5, _ = top6(E5); a5b, _ = top6(E5 + [(76, 0)]); a5c, _ = top6(E5 + [(89, 0)])
assert abs(a1 - 515 / 6) < 1e-9 and abs(a4 - 493 / 6) < 1e-9

form = '''<form class="card" id="form" onsubmit="return false"><h2>Your marks</h2><p class="note" style="margin:0 0 10px">Grade 12 U or M courses only (codes ending in 4U or 4M). Tick the courses your program requires, such as ENG4U or MHF4U.</p>''' + ''.join(
    f'<div class="two"><label class="f"><span>Course {i + 1} mark (%)</span><input id="m{i}" inputmode="decimal" value="{v}"></label><label class="chk"><input type="checkbox" id="r{i}"{" checked" if c else ""}> Required for my program</label></div>'
    for i, (v, c) in enumerate([(92, 1), (88, 1), (85, 0), (90, 0), (81, 0), (79, 0), ('', 0), ('', 0)])) + '''<label class="f"><span>Program average you are aiming for (%) – optional</span><input id="tg" inputmode="decimal" value="88"><small>For example the competitive range the university publishes for your program.</small></label></form>'''

calc = r'''function calc(){const a=[];let clip=0;for(let i=0;i<8;i++){let v=num('m'+i);if($('m'+i).value.trim()!==''&&v>0){if(v>100){v=100;clip=1}a.push({i:i+1,v,r:$('r'+i).checked})}}
 if(a.length<6)return big('Top 6 average','—','Enter at least 6 Grade 12 U/M marks ('+a.length+' so far)');
 const nr=a.filter(x=>x.r).length,req=a.filter(x=>x.r).sort((x,y)=>y.v-x.v).slice(0,6),rest=a.filter(x=>!req.includes(x)).sort((x,y)=>y.v-x.v).slice(0,6-req.length),top=req.concat(rest);
 const avg=top.reduce((s,x)=>s+x.v,0)/6,best=a.slice().sort((x,y)=>y.v-x.v).slice(0,6).reduce((s,x)=>s+x.v,0)/6,
 T=x=>(Math.floor(x*100+1e-7)/100).toFixed(2)+'%',low=top.slice().sort((x,y)=>x.v-y.v)[0],tg=num('tg'),
 out=a.filter(x=>!top.includes(x));
 const rows=[['Courses counted',top.map(x=>x.v+(x.r?' (req.)':'')).join(' · ')],['Total of the six marks',N(top.reduce((s,x)=>s+x.v,0),1)+' ÷ 6'],['Best six with no required courses',T(best)+(best>avg+1e-9?' (required courses cost you '+N(best-avg,2)+' points)':'')]];
 if(out.length)rows.push(['Not counted',out.map(x=>x.v).join(' · ')]);
 rows.push(['Lowest counted mark',low.v+'% – raising it by 6 points lifts the average by 1']);
 if(tg>0){const need=tg*6-(top.reduce((s,x)=>s+x.v,0)-low.v);rows.push(['To reach '+N(tg,1)+'%',avg>=tg-1e-9?'You are already there':(need<=100?N(Math.ceil(need*10)/10,1)+'% needed in your lowest counted course':'not possible by changing one course – raise several marks'),'t'])}
 let note='<p class="note">Same rule most Ontario universities describe: required courses first, then your best other U/M courses, divided by 6. Each university decides how it treats repeated courses, co-op credits and missing final marks.</p>';
 if(nr>6)note+='<p class="note">You ticked '+nr+' required courses. Only six can count, so the highest six were used.</p>';
 if(clip)note+='<p class="note">A mark above 100 was counted as 100.</p>';
 return big('Top 6 average',T(avg),N(avg,1)+'% rounded to one decimal')+kv(rows)+note}'''

ex_rows = [
    ['Two required courses, six marks', '92, 88 (req.) + 90, 85, 81, 79', '515 ÷ 6', f2(a1)],
    ['Waterloo’s own example', '82, 84, 80, 78 (req.) + 86, 83', '493 ÷ 6', f2(a4)],
    ['Engineering, 5 required, 8 marks', '84, 91, 88, 86, 89 (req.) + 95', f'{round(a2 * 6)} ÷ 6', f2(a2)],
    ['Same marks, no required courses', 'best six of all eight', f'{int(round(a2b * 6))} ÷ 6', f2(a2b)],
    ['Weak English (ENG4U 72)', '72 (req.) + 90, 88, 87, 86, 85', '508 ÷ 6', f2(a3)],
    ['English raised to 80', '80 (req.) + 90, 88, 87, 86, 85', '516 ÷ 6', f2(a3b)],
]

art = f'''
<h2 id="quick">The short version</h2>
<p>Your Ontario admission average is usually the mean of <b>six Grade 12 U or M marks</b>. Courses your program requires go in first, even if they are not your best ones. The remaining spots are filled with your highest other U/M marks, and the total is divided by six.</p>
<p>Marks of 92, 88, 90, 85, 81 and 79 add up to 515. Divide by six and you get <b>{f2(a1)}</b>. That is the whole calculation. The tricky part is knowing which six courses a university will pick, and that is where schools differ.</p>

<h2 id="table">What counts, at a glance</h2>
{table(['Question', 'Common answer in Ontario', 'Where it differs'], [
    ['How many courses?', 'Six Grade 12 U or M courses', 'UTM sets its minimum on ENG4U plus your best five'],
    ['Are required courses included?', 'Usually yes (Waterloo, uOttawa, Nipissing)', 'TMU says the average “may or may not” include prerequisites'],
    ['Can U and M be mixed?', 'Yes', 'Programs may insist that prerequisites are U courses'],
    ['Do co-op credits count?', 'No', 'Waterloo, McMaster, Western, Brock and Nipissing all leave co-op out'],
    ['College (C) or open (O) courses?', 'No', 'Waterloo states C and O courses are not used'],
    ['Repeated course', 'Highest mark (McMaster, Western, Nipissing)', 'Queen’s uses your most recent attempt'],
    ['No final mark yet?', 'Mid-term or interim marks are used', 'Some offers use Grade 11 U/M marks instead'],
    ['Rounding', 'Varies', 'TMU works to two decimals and does not round'],
])}
<p class="note">Each row comes from the university’s own admissions page or its Ontario Universities’ Info (OUInfo) page, checked {CHK}.</p>

<h2 id="examples">Worked examples</h2>
<p>All of these use the same rule as the calculator above. The averages are shown to two decimals, cut rather than rounded, which is how Toronto Metropolitan University says it reports them.</p>
{table(['Situation', 'Marks used', 'Sum', 'Top 6 average'], ex_rows)}
<p>The engineering case is worth a second look. With eight marks and five required courses, the student gets {f2(a2)}. If no courses were required, the best six would give {f2(a2b)}. The 93 does not count because only one free spot is left after the five prerequisites, and the 95 takes it. So a high mark in an elective helps less than a high mark in a prerequisite when most of your six spots are already spoken for.</p>
<p>The English example shows the simplest rule of thumb on this page. Every course counts for one sixth of the average. Raising one mark by 6 points lifts the whole average by 1 point. Going from 72 to 80 in ENG4U moves the average from {f2(a3)} to {f2(a3b)}.</p>

<h3>Does a seventh or eighth course help?</h3>
<p>Only if it beats the lowest mark you are already counting. Take a student with 90 and 85 in required courses and 80, 79, 78 and 77 elsewhere: {f2(a5)}. Adding a seventh course with 76 changes nothing, because 76 is lower than every counted mark. Adding one with 89 pushes out the 77 and lifts the average to {f2(a5c)}. Extra courses are insurance, not a guaranteed boost.</p>

<h3>A repeated course</h3>
<p>Say you got 74 in ENG4U, retook it and got 82, and your other five counted marks are 88, 86, 85, 84 and 83. McMaster (for up to two repeats) and Western (for two attempts) use the higher mark, so your average is {f2(r_hi)}. If the retake had gone worse, say 71, Queen’s would use the most recent attempt and your average there would drop to {f2(r_q)}, while McMaster would still use the 74 and give {f2(r_lo)}. Western averages your attempts once you have three or more tries at the same course, and McMaster may ask for a letter explaining repeats in that case.</p>

<h2 id="required">Required courses come first</h2>
<p>Every program lists prerequisites. ENG4U is required for every program at TMU, Western and McMaster, and UTM wants at least 70 in it. A science or engineering program may add courses such as MHF4U (Advanced Functions), MCV4U (Calculus and Vectors), SCH4U (Chemistry) or SPH4U (Physics). The exact list for each program is on its OUInfo page, and it is worth printing out before you choose your Grade 12 timetable.</p>
<p>Why does this matter for the math? Because a required course is counted even when it is your weakest mark. If you have 95 in a Grade 12 elective and 78 in MCV4U, and your program needs MCV4U, the 78 is in and the 95 might be out. Use the checkbox in the calculator to mark which courses are required, and look at the “best six with no required courses” line to see how much the prerequisites cost you.</p>
<p>The University of Ottawa adds one more twist for math: when a program requires math, it uses the highest level of math you attempted. If you took both MHF4U and MCV4U, the calculus mark is the one that matters there.</p>

<h2 id="timing">Which marks, and when</h2>
<p>Offers go out in rounds. Early offers in late fall and winter are based on whatever universities have: Grade 11 U/M finals, first-semester Grade 12 finals, or mid-terms. Brock, for example, gives early offers in December to students with six Grade 11 U/M credits who are registered in six Grade 12 U/M courses, and notes that the averages it expects for these are in the 90s. Western reviews a combination of Grade 11 and Grade 12 marks available at each round.</p>
<p>McMaster considers students on a rolling basis from February 2027 once it has six mid-term 4U/M marks or three final ones. Waterloo sends most offers in May after second-semester mid-terms arrive; its Engineering and Mathematics faculties start in January. If a final mark is missing, Waterloo uses a mid-term or predicted grade.</p>
<p>Your offer is conditional. It usually says you must finish the OSSD with six 4U/M courses and keep a final average above a stated number. McMaster leaves out courses completed after June 30, and Nipissing measures the final average as of June 30 too. A strong mid-term average that slides in June can cost you the offer, so the last semester still matters.</p>

<h2 id="minimums">Minimums are not cut-offs</h2>
<p>Universities publish a minimum average, and it is easy to read it as the bar you need to clear. It is not. TMU and Brock set their university minimum at 70%. UTM sets 75% on ENG4U plus your best five. These are the floor for being considered at all.</p>
<p>Competitive programs ask for far more, and the number moves every year with the applicant pool. Waterloo says its published averages are based on the students it admitted the previous year. Treat any program average as a rough target and put it into the “aiming for” box. The calculator tells you what your lowest counted course would need to reach it, which is a more useful question than whether you are above the minimum.</p>

<h2 id="ossd">The diploma side: what you need to graduate</h2>
<p>The top six average only gets you into university if you also earn your Ontario Secondary School Diploma. The Ministry of Education sets these rules:</p>
<ul><li>30 credits in total. Students who started Grade 9 in 2023 or earlier need 18 compulsory credits; those who started in 2024 or later need 17, including one technological education credit in Grade 9 or 10.</li>
<li>At least 40 hours of community involvement.</li>
<li>The literacy requirement, usually by passing the Ontario Secondary School Literacy Test (OSSLT).</li>
<li>Two online learning credits if you started Grade 9 in 2020–21 or later, unless you have an exemption.</li></ul>
<p>Since September 2025, students who started Grade 9 in 2024 or later also need 70% or higher in their compulsory Grade 10 math course to meet the new financial literacy requirement. None of these feed into your top six, but a missing credit or unfinished hours can hold up graduation, and with it, your offer.</p>

<h2 id="apply">Applying through OUAC</h2>
<p>Current Ontario high school students apply through the Ontario Universities’ Application Centre (OUAC) with what is called the “105” application. The base fee is <b>$159</b> and covers three program choices; each extra choice costs $51. Some programs charge their own fee on top. There is no single deadline for every program. Check each university, and leave OUAC time to process your choices before that date.</p>
<p>You also get time to decide. Waterloo, for instance, gives you until 11:59 p.m. ET on June 1, 2027 to accept. If you accept one offer earlier and change your mind, you can switch through OUAC before that date.</p>

<h2 id="mistakes">Mistakes that skew the number</h2>
<p>The most common one is counting Grade 11 marks or a Grade 12 college or open course in the six. Neither belongs in a Grade 12 U/M average. Co-op credits also stay out, even if your co-op mark is the best on your transcript.</p>
<p>The second is leaving out a weak prerequisite because it “looks bad.” The university will include it anyway. Better to see the real number now than in May.</p>
<p>The third is rounding up. 89.96% is not 90% at every school. If a scholarship tier or a program range starts at 90, ask how that university rounds before you count on it.</p>
<p>And one honest bit of advice: if a prerequisite is dragging you down, spend your energy there. Because it is locked into the six, every point you gain in it counts in full, while a seventh elective may not count at all.</p>

<h2 id="scholarship">Admission average vs scholarship average</h2>
<p>Many Ontario universities give automatic entrance scholarships based on your average, and the scholarship average is not always calculated the same way. Nipissing, for example, uses the best six 4U/M final grades with no prerequisite rule for scholarships, counting only courses finished by June 30. In that case the line “best six with no required courses” in the calculator is the closer estimate. Check the scholarship page of each university you apply to.</p>
'''

FAQ = [
    ('How do I calculate my top 6 average in Ontario?', f'Take your six Grade 12 U or M marks, making sure the courses your program requires are included, add them and divide by 6. For example, 92 + 88 + 90 + 85 + 81 + 79 = 515, and 515 ÷ 6 = {f2(a1)}.'),
    ('Do prerequisites have to be in my top 6?', 'At most Ontario universities, yes. Waterloo, uOttawa and Nipissing include the courses your program requires. TMU says its overall average may or may not include the prerequisite courses, so check the program page.'),
    ('Do Grade 11 marks count toward my admission average?', 'Not in the final Grade 12 average, but some universities use Grade 11 U/M marks for early offers when Grade 12 marks are not ready yet.'),
    ('Can I use 4M and 4U courses together?', 'Yes. Most universities accept a mix of U and M courses in the six. A program may still require that its prerequisites be U courses.'),
    ('Does a co-op credit count in the top 6?', 'No. Waterloo, McMaster, Western, Brock and Nipissing all exclude co-op courses from the admission average.'),
    ('What happens if I retake a course?', 'It depends on the university. McMaster uses the highest mark for up to two repeats; Western uses the higher of two attempts and averages three or more; Queen’s uses your most recent grade.'),
    ('What is the minimum average for Ontario universities?', 'Many set a floor of 70%, such as TMU and Brock. UTM requires at least 75% on ENG4U plus your best five Grade 12 U/M courses. Competitive programs need much more.'),
    ('How much does the OUAC application cost?', 'The base fee is $159 for three program choices, plus $51 for each extra choice. Some programs add their own fee.'),
    ('Does a seventh Grade 12 course raise my average?', 'Only if its mark is higher than the lowest mark already counted. Otherwise the top six stay the same.'),
    ('When do I have to accept a university offer?', 'Check each offer. Waterloo, for example, lets you accept until 11:59 p.m. ET on June 1, 2027.'),
]

art += '<h2 id="faq" style="margin-top:22px">Questions students ask</h2>' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + f'''
<p class="note">Sources (checked {CHK}): <a href="https://www.ontario.ca/page/earning-your-high-school-diploma" rel="nofollow">Ontario.ca – Earning your high school diploma</a>; <a href="https://ouinfo.ca/help/faqs/" rel="nofollow">OUInfo – FAQs</a>; <a href="https://uwaterloo.ca/future-students/admissions/admission-average" rel="nofollow">University of Waterloo – What is an admission average?</a>; <a href="https://uwaterloo.ca/future-students/applicants/offer-timing" rel="nofollow">Waterloo – Offer timing</a>; <a href="https://www.torontomu.ca/admissions/undergraduate/requirements/ontario/" rel="nofollow">TMU – Ontario secondary school students</a>; <a href="https://www.utm.utoronto.ca/future-students/admissions/requirements" rel="nofollow">U of T Mississauga – Admission requirements</a>; <a href="https://uottawa.ca/study/undergraduate-studies/program-prerequisites/ontario-admission-requirements" rel="nofollow">uOttawa – Ontario admission requirements</a>; <a href="https://ouinfo.ca/universities/mcmaster/" rel="nofollow">OUInfo – McMaster</a>; <a href="https://ouinfo.ca/universities/western/" rel="nofollow">OUInfo – Western</a>; <a href="https://www.queensu.ca/admission/admission-procedures-and-exceptions" rel="nofollow">Queen’s – Admission procedures</a>; <a href="https://acquiastg.nipissingu.ca/departments/office-registrar/admission-requirements/average-calculations" rel="nofollow">Nipissing – Average calculations</a>; <a href="https://brocku.ca/admissions/ontario-secondary-schools" rel="nofollow">Brock – Ontario secondary schools</a>; <a href="https://ouac.on.ca/guide/undergrad-fees" rel="nofollow">OUAC – Fees</a>. Examples calculated with this page’s formula. Each university makes its own admission decisions.</p>'''

TITLE = 'Ontario Top 6 Average Calculator 2027 – Grade 12 U/M Admission'
DESC = 'Work out your top six Grade 12 U/M average with required courses counted first. How Ontario universities treat repeats, co-op and Grade 11 marks, with examples.'

if __name__ == '__main__':
    print(a1, a2, a2b, a3, a3b, a4, r_hi, r_lo, r_q, a5, a5b, a5c)
    out = build(P, TITLE, DESC, art, FAQ, form=form, calc=calc)
    add_top(out, [('By', 'Hong Life Calculators'), ('Checked', CHK), ('Sources', 'Ontario.ca, OUAC, university admissions pages')],
            [('form', 'Calculator'), ('quick', 'The short version'), ('table', 'What counts'), ('examples', 'Worked examples'),
             ('required', 'Required courses'), ('timing', 'Which marks, and when'), ('minimums', 'Minimums vs cut-offs'),
             ('ossd', 'OSSD requirements'), ('apply', 'Applying through OUAC'), ('mistakes', 'Common mistakes'),
             ('scholarship', 'Scholarship average'), ('faq', 'Questions')], 'On this page')
    print(out)
