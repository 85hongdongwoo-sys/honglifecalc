"""/uk/ucas-points-calculator.html (2026-12-15) — British English, UCAS Tariff points.

Calculator (select ids q0–q5 kept; option values = points):
- Added Music Grade 8 practical (D 30 / M 27 / P 24) and theory (D 10 / M 9 / P 8) from the UCAS Tariff guide.
- Result now lists each qualification, says which three-A-level profile the total equals (if any), and warns when
  an AS and an A level are both chosen (universities usually count only the higher level in the same subject).

Official sources, checked 15 December 2026:
- UCAS Tariff tables (A level 56/48/40/32/24/16; AS 20/16/12/10/6; EPQ 28/24/20/16/12/8; Higher 33/27/21/15;
  Advanced Higher 56/48/40/32; BTEC Extended Diploma D*D*D* 168 … PPP 48):
  https://www.ucas.com/sites/default/files/new-tariff-tables.pdf
- UCAS Tariff guide (size band × grade band, size bands by GLH, star grades band 14, music grades, T Level D* 168 / D 144 / M 120 /
  P 96 or 72, Access to HE only 45 Level 3 credits, apprenticeships count once): https://www.ucas.com/media/205216/download
- UCAS "Tariff points – what are they": providers set own requirements; 2026 and 2027 Tariff tables published:
  https://www.ucas.com/applying/before-you-apply/what-and-where-to-study/entry-requirements/ucas-tariff-points
- UCAS advisers guide: highest level in the same subject usually counted (AS vs A level); new tables each May; new-style Tariff
  May 2022, calculation unchanged: https://www.ucas.com/advisers/help-and-training/guides-resources-and-training/information-new-ucas-tariff-advisers
Not used: the 2027 Tariff tables PDF (ucas.com/media/229086/download) could not be opened today, so BTEC RQF Nationals,
Core Maths, Welsh Advanced Skills Baccalaureate and Access to HE grade values are not given on this page.
"""
import sys; sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
from itertools import combinations_with_replacement

P = '/uk/ucas-points-calculator.html'
CHK = '15 December 2026'

AL = [('A*', 56), ('A', 48), ('B', 40), ('C', 32), ('D', 24), ('E', 16)]
AS = [('A', 20), ('B', 16), ('C', 12), ('D', 10), ('E', 6)]
EPQ = [('A*', 28), ('A', 24), ('B', 20), ('C', 16), ('D', 12), ('E', 8)]
HI = [('A', 33), ('B', 27), ('C', 21), ('D', 15)]
AH = [('A', 56), ('B', 48), ('C', 40), ('D', 32)]
M8P = [('Distinction', 30), ('Merit', 27), ('Pass', 24)]
M8T = [('Distinction', 10), ('Merit', 9), ('Pass', 8)]
GROUPS = [('A level', 'A level', AL), ('AS level', 'AS level', AS), ('EPQ', 'EPQ', EPQ), ('Scottish Higher', 'Higher', HI),
          ('Scottish Advanced Higher', 'Advanced Higher', AH), ('Music Grade 8 practical', 'Grade 8 practical', M8P),
          ('Music Grade 8 theory', 'Grade 8 theory', M8T)]
DEF = {0: ('A level', 'A'), 1: ('A level', 'B'), 2: ('A level', 'B')}


def sel(i):
    o = f'<label class="f"><span>Qualification {i + 1}</span><select id="q{i}"><option value="0">— none —</option>'
    for g, short, tb in GROUPS:
        o += f'<optgroup label="{g}">'
        for gr, pt in tb:
            s = ' selected' if DEF.get(i) == (g, gr) else ''
            o += f'<option value="{pt}" data-k="{short}"{s}>{short} {gr} ({pt})</option>'
        o += '</optgroup>'
    return o + '</select></label>'


form = '<form class="card" id="form" onsubmit="return false"><h2>Your grades</h2>' + ''.join(sel(i) for i in range(6)) + '</form>'

# three-A-level profiles, highest first
PROF = {}
for c in combinations_with_replacement(AL, 3):
    t = sum(p for _, p in c)
    name = ''.join(g for g, _ in c)
    rng = max(p for _, p in c) - min(p for _, p in c)
    if t not in PROF or rng < PROF[t][1]:
        PROF[t] = (name, rng)
PROF = {k: v[0] for k, v in PROF.items()}
profjs = '{' + ','.join(f'{k}:"{v}"' for k, v in sorted(PROF.items())) + '}'

calc = r'''function calc(){let t=0,n=0,al=0,as=0;const L=[];for(let i=0;i<6;i++){const s=$('q'+i),v=+s.value;if(v){const o=s.options[s.selectedIndex];t+=v;n++;L.push([o.text.replace(/ \(\d+\)$/,''),String(v)]);if(o.dataset.k==='A level')al++;if(o.dataset.k==='AS level')as++}}
 const PR=''' + profjs + r''';
 if(!n)return big('UCAS Tariff points','0','Choose at least one grade');
 return big('UCAS Tariff points',String(t),n+' qualification'+(n==1?'':'s')+(PR[t]?' · same as '+PR[t]+' at A level':''))+kv(L.concat([['Total',String(t),'t']]))+(al&&as?'<p class="note">An AS level in the same subject as one of your A levels is usually not counted — universities take the higher level only.</p>':'')+'<p class="note">Universities may ask for specific grades instead of, or as well as, points.</p>'}'''


def ptotal(s):
    m = dict(AL)
    out, i = 0, 0
    while i < len(s):
        g = s[i:i + 2] if s[i:i + 2] == 'A*' else s[i]
        out += m[g]; i += len(g)
    return out


offers = ['A*A*A*', 'A*AA', 'AAA', 'AAB', 'ABB', 'BBB', 'BBC', 'BCC', 'CCC', 'CCD', 'CDD', 'DDD', 'DDE', 'EEE']
offer_rows = [[o, str(ptotal(o))] for o in offers]
for r in offer_rows:
    print(r)

EX = [
    ('Three A levels, ABB', 'A 48 + B 40 + B 40', 128),
    ('ABB plus an EPQ at A', '128 + 24', 152),
    ('A levels BBC plus AS level B in a fourth subject', '40 + 40 + 32 + 16', 128),
    ('Five Highers, AAABB', '33 × 3 + 27 × 2', 153),
    ('Four Highers AABB, then Advanced Highers A and B', 'Highers 33+33+27+27 = 120; Advanced 56+48 = 104', 224),
    ('A levels CCC plus Grade 8 piano (Merit)', '96 + 27', 123),
    ('BTEC Extended Diploma DDM', 'one qualification', 128),
]
assert 48 + 40 + 40 == 128 and 33 * 3 + 27 * 2 == 153 and 33 + 33 + 27 + 27 + 56 + 48 == 224 and 96 + 27 == 123
ex_rows = [[a, b, f'<b>{c}</b>'] for a, b, c in EX]

def gtab(tb, unit='Points'):
    return table(['Grade', unit], [[g, str(p)] for g, p in tb])

BOX = ('<p class="hl-ans" style="background:#F3F8FF;border:1px solid #D6E6FD;border-radius:12px;padding:12px 14px;margin:0 0 14px;line-height:1.6">'
       'An A level is worth 56 UCAS points at A*, 48 at A, 40 at B, 32 at C, 24 at D and 16 at E. '
       'So <b>ABB = 128 points</b>, AAB = 136 and BBB = 120. An EPQ adds up to 28, and a Scottish Higher at A is worth 33. '
       'The values come from the UCAS Tariff, which uses the same model for 2026 and 2027 entry.</p>')

FAQ = [
    ('How many UCAS points is ABB?', 'A (48) + B (40) + B (40) = 128 points. If you add an EPQ at grade A, that becomes 152.'),
    ('How many UCAS points is AAB?', 'A (48) + A (48) + B (40) = 136 points. BBB is 120 and AAA is 144.'),
    ('How many UCAS points is A*AA?', 'A* (56) + A (48) + A (48) = 152 points. Three A* grades give the maximum for three A levels, 168.'),
    ('How many UCAS points is an EPQ worth?', 'The Extended Project is half the size of an A level: A* 28, A 24, B 20, C 16, D 12, E 8 points.'),
    ('Do AS levels count for UCAS points?',
     'Yes, if they are certificated: A 20, B 16, C 12, D 10, E 6. But UCAS says universities usually count only your highest level in a subject, '
     'so an AS level does not add points if you also have the full A level in the same subject.'),
    ('How many UCAS points is a Scottish Higher?',
     'A 33, B 27, C 21, D 15. An Advanced Higher is worth A 56, B 48, C 40, D 32. If you take a Higher and an Advanced Higher in the same subject, '
     'universities normally count just the Advanced Higher.'),
    ('How many UCAS points is a BTEC Extended Diploma?',
     'From PPP 48 to D*D*D* 168 – the same range as three A levels. DDM is 128, the same as ABB. '
     'Our <a href="/uk/btec-t-level-ucas-points-calculator.html">BTEC and T Level calculator</a> covers the other sizes.'),
    ('Does Grade 8 music count for UCAS points?',
     'Yes. A Grade 8 practical exam is worth 30 points with Distinction, 27 with Merit and 24 with a Pass. Grade 8 theory is worth 10, 9 or 8.'),
    ('Do all universities use UCAS points?',
     'No. Many offers – especially at more selective universities – ask for grades, such as AAB with an A in Chemistry. '
     'UCAS says universities set their own entry requirements and are not obliged to accept a qualification just because it carries points.'),
    ('Do GCSEs count towards UCAS points?',
     'No. The Tariff covers post-16 qualifications such as A levels, BTEC Nationals and Highers. GCSEs can still be part of an offer, for example grade 4 or 5 in English and Maths.'),
]

SRC = (f'<p class="note">Sources (checked {CHK}): '
       '<a href="https://www.ucas.com/sites/default/files/new-tariff-tables.pdf" rel="nofollow">UCAS – Tariff tables</a>; '
       '<a href="https://www.ucas.com/media/205216/download" rel="nofollow">UCAS – The UCAS Tariff guide</a>; '
       '<a href="https://www.ucas.com/applying/before-you-apply/what-and-where-to-study/entry-requirements/ucas-tariff-points" rel="nofollow">UCAS – Tariff points: what are they and how do they work?</a>; '
       '<a href="https://www.ucas.com/advisers/help-and-training/guides-resources-and-training/information-new-ucas-tariff-advisers" rel="nofollow">UCAS – Tariff information for advisers</a>. '
       'All totals are worked out with the calculator above. Always check the entry requirements on the course page.</p>')

ART = BOX + f'''<h2 id="how">How the points add up</h2>
<p>You pick a grade for each qualification and the calculator adds the numbers together. That is really all the Tariff is: a list of point values, one per grade, and a sum.</p>
<p>Take a typical offer of ABB. The A is worth 48, each B is worth 40, so you have 48 + 40 + 40 = <b>128 points</b>. Add an Extended Project at grade A and you are on 152.</p>
<p>Where do the numbers come from? UCAS gives each qualification a size band, based on its guided learning hours, and each grade a grade band. Multiply the two and you get the points. An A level sits in size band 4. An A is grade band 12, so 4 × 12 = 48. An A* is band 14, giving 56. The EPQ and the AS level are in size band 2, which is why they are worth about half as much.</p>
<p>That model has not changed since the new-style Tariff arrived for 2017 entry. UCAS publishes fresh tables every May; the 2022 update kept the same way of calculating points, and the A level values in UCAS's current Tariff guide are the ones shown here.</p>

<h2 id="alevel">A level, AS level and EPQ points</h2>
<p>The three you will meet most often in England, Wales and Northern Ireland:</p>
<h3>A level</h3>{gtab(AL)}
<h3>AS level</h3>{gtab(AS)}
<h3>Extended Project Qualification (EPQ)</h3>{gtab(EPQ)}
<p>Two quirks catch people out. First, there is no A* at AS level, so the top AS grade is worth 20. Second, the gap between grades is not always the same – an AS D is 10 but an AS E is 6.</p>

<h2 id="offers">Grade offers and what they are worth</h2>
<p>Course pages often show both a grade offer and a points offer. This table turns the common A level combinations into points:</p>
<div id="offers-table">{table(['Three A levels', 'UCAS points'], offer_rows)}</div>
<p>One thing the table hides: different grade mixes can reach the same total. A*BC and ABB are both 128, for example. If an offer says “128 points”, either works. If it says “ABB”, the A*BC student has not met it, even with the same number of points. Read the wording on the course page carefully.</p>

<h2 id="scotland">Scottish Highers and Advanced Highers</h2>
<p>Scottish qualifications use their own grade scale, and the points reflect the size of each course.</p>
<h3>Higher</h3>{gtab(HI)}
<h3>Advanced Higher</h3>{gtab(AH)}
<p>Five Highers at AAABB come to 33 × 3 + 27 × 2 = 153 points. That is more than most English students get from three A levels, simply because Scottish pupils usually sit more subjects. Many Scottish universities therefore set their offers in grades (such as AAAB at Higher) rather than points, and English universities that use points sometimes ask Scottish applicants for a particular mix of Highers and Advanced Highers.</p>
<p>If you take a Higher and then an Advanced Higher in the same subject, universities normally count only the Advanced Higher. The calculator does not know your subjects, so leave the Higher out in that case.</p>

<h2 id="examples">Worked examples</h2>
<p>A few real-life mixes, all added with the same values as the calculator:</p>
<div id="ex-table">{table(['Mix', 'Sum', 'Points'], ex_rows)}</div>
<p>The AS example is worth a second look. The AS level only counts because it is in a fourth subject. Had it been an AS in one of the three A level subjects, most universities would ignore it and the total would stay at 112.</p>

<h2 id="other">BTECs, T Levels, IB and music grades</h2>
<p>A lot more than A levels carries points. A BTEC Extended Diploma, the size of three A levels, runs from PPP (48) to D*D*D* (168); DDM is 128, the same as ABB. T Levels are worth 168 at Distinction*, 144 at Distinction, 120 at Merit, and 96 or 72 for a Pass depending on the grade of the core component. These and the smaller BTEC sizes are in our <a href="/uk/btec-t-level-ucas-points-calculator.html">BTEC and T Level points calculator</a>.</p>
<p>The International Baccalaureate is scored component by component – each Higher Level and Standard Level subject, plus the Extended Essay and Theory of Knowledge – and the parts are added up. The <a href="/uk/ib-ucas-points-calculator.html">IB to UCAS points calculator</a> does that for you.</p>
<p>Music exams count too, from Grade 6 up. For Grade 8, the one most sixth-formers have, UCAS lists:</p>
{table(['Grade 8', 'Distinction', 'Merit', 'Pass'], [['Practical', '30', '27', '24'], ['Theory', '10', '9', '8']])}
<p>The calculator includes both. Do check whether the course counts them: some universities list music grades as acceptable, others leave them out of their points total.</p>
<p>Two smaller rules from the UCAS guide. An Access to HE Diploma only scores on its 45 graded Level 3 credits. And if an apprenticeship contains a qualification that also has points, you count one or the other, never both.</p>

<h2 id="using">How universities actually use the points</h2>
<p>Points are a yardstick, not a right of entry. UCAS is clear that each university sets its own entry requirements. A course can ask for 120 points but insist that 80 of them come from two A levels, or that one subject is Maths. It can also decide a qualification only partly fits the course and count it at a lower value.</p>
<p>So treat your total as a first filter. If you are well below the number on the course page, that course is a stretch. If you are on it or above, read the small print: required subjects, minimum grades, and whether the EPQ or music grades are counted. When in doubt, email the admissions team – they answer this question every day.</p>
<p>A practical tip for predicted grades: work out your total twice, once with your predictions and once a grade lower in each subject. If both totals clear the offers on your shortlist, your choices are safe. If only the optimistic one does, add an insurance option with a lower requirement.</p>
<h2 id="faq" style="margin-top:22px">UCAS points: common questions</h2>''' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + SRC

TITLE = 'UCAS Points Calculator 2027 – A level, AS, EPQ, Highers Tariff'
DESC = ('Add up your UCAS Tariff points for 2026 and 2027 entry: A levels, AS, EPQ, Scottish Highers, Advanced Highers and Grade 8 music. '
        'ABB = 128 points.')

if __name__ == '__main__':
    print(len(TITLE), len(DESC))
    out = build(P, TITLE, DESC, ART, FAQ, form=form, calc=calc)
    add_top(out, [('By', 'Hong Life Calculators'), ('Checked', CHK), ('Sources', 'UCAS Tariff tables and Tariff guide')],
            [('form', 'Calculator'), ('how', 'How points add up'), ('alevel', 'A level, AS, EPQ'), ('offers', 'Grade offers in points'),
             ('scotland', 'Highers and Advanced Highers'), ('examples', 'Worked examples'), ('other', 'BTEC, T Level, IB, music'),
             ('using', 'How universities use points'), ('faq', 'FAQ')],
            'On this page', views=('#offers-table', 'en'))
    print(out)
