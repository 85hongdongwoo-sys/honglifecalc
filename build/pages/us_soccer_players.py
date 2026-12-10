"""/us/age/soccer-players.html – enriched 2026-12-10.
This page is generated at deploy by build/people/gen_people.py (data-people branch, Wikidata), so it cannot live in
overlay/: gen_people runs after the overlay copy and would overwrite it. gen_people imports this module and calls
make() for the page; ages, counts and the age-band table are computed from the list on each build day.
Run this file directly to build a local preview into /tmp/claude-0/pp_site (needs the data-people files).

Checked 2026-12-10 (official sources only):
- US Youth Soccer, 2025-06-10 update (usyouthsoccer.org/news/2025/03/05/...): US Youth Soccer, AYSO and US Club Soccer
  move to an age group formation cycle from August 1 to July 31, starting with the 2026-27 season/registration year,
  "to better align players with their school-grade peers".
- 2026/27 birth year matrix (US Youth Soccer / US Club Soccer co-brand PDF, state association copy, iowasoccer.org):
  e.g. 2015 Jan-Jul = U12, Aug-Dec = U11; 2014 Jan-Jul = U13, Aug-Dec = U12; 2008 Jan-Jul = U19, Aug-Dec = U18;
  2007 Aug-Dec = U19. Rule reproduced: U = 2027 - birth year, minus 1 if born Aug-Dec (= age on July 31, 2027).
- ayso.org/age-group-revision-2026-2027: Aug. 1-July 31 (school year) timeframe replaces the planned September cutoff.
- ussoccer.com (Nov 2026): FIFA U-17 World Cup Qatar 2026, Nov 19 - Dec 13, 2026, 48 teams; players born on or after
  Jan. 1, 2009 are age-eligible; 21-player roster; Qatar hosts the second of five straight annual editions.
- ussoccer.com (Aug 2026): FIFA U-20 Women's World Cup Poland 2026: players born on or after Jan. 1, 2006 eligible;
  final Sept. 26.
- FIFA, Regulations for the Preliminary Competition of the Olympic Football Tournaments Los Angeles 2028 (quoted
  verbatim by NBC Sports, 7 July 2026; FIFA PDF itself not reachable from here): men's final competition players born
  on or after 1 January 2005, maximum of three players exempt.
- la28.org: 16 women's teams, 12 men's teams; men's gold medal match July 28, 2028, women's July 29, 2028; Rose Bowl.
Not used (could not be opened on an official page today): FIFA RSTP article 19 (minors' international transfers).
"""
import datetime as dt, html, os, statistics

CAT_URL = '/us/age/soccer-players.html'
CHK = 'Dec 10, 2026'
E = lambda s: html.escape(str(s), quote=True)

TOP_CSS = ('<style id="hl-deep-css">.hl-by{display:flex;flex-wrap:wrap;gap:4px 14px;font-size:13px;color:#6e6e73;margin:6px 2px 12px}'
           '.hl-by b{color:#1d1d1f;font-weight:600}.hl-toc{padding:14px 18px}.hl-toc summary{font-weight:600;cursor:pointer;font-size:15px}'
           '.hl-toc ol{margin:10px 0 2px;padding-left:20px;columns:2;column-gap:28px}.hl-toc li{margin:3px 0;break-inside:avoid;font-size:14px}'
           '.hl-toc a{text-decoration:none}@media (max-width:560px){.hl-toc ol{columns:1}}</style>')
# same table CSS as enrich_lib (mobile stacking)
TBL_CSS = ('<style>.help .tbl th,.help .tbl td{text-align:left;font-family:inherit;vertical-align:top}'
           '.help h3{margin-top:20px}.help ul{padding-left:20px}.help li{margin:4px 0}'
           '@media(max-width:640px){.help .tbl thead{display:none}.help .tbl,.help .tbl tbody,.help .tbl tr{display:block;width:100%}'
           '.help .tbl tr{border-bottom:1px solid var(--line,#E3E7EE);padding:6px 0}'
           '.help .tbl td{display:flex;justify-content:space-between;gap:12px;border:0;padding:3px 2px;text-align:right}'
           '.help .tbl td::before{content:attr(data-l);font-weight:700;color:var(--muted,#5B6B82);text-align:left;flex:0 0 44%}}</style>')


def table(head, rows, tid=''):
    h = ''.join(f'<th>{x}</th>' for x in head)
    b = ''.join('<tr>' + ''.join(f'<td data-l="{head[i]}">{c}</td>' for i, c in enumerate(r)) + '</tr>' for r in rows)
    return f'<div class="tw"{f" id={chr(34)}{tid}{chr(34)}" if tid else ""} style="overflow-x:auto"><table class="tbl"><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>'


def age_at(b, x):  # same rule as gen_people.age_at (Feb 29 birthday counts on Feb 28 in other years)
    try: bd = b.replace(year=x.year)
    except ValueError: bd = dt.date(x.year, 2, 28)
    return x.year - b.year - (x < bd)


def u_group(b):  # US youth soccer 2026-27 (Aug 1 - Jul 31 cycle)
    return 2027 - b.year - (1 if b.month >= 8 else 0)


D = dt.date
EX = [  # (label, birth, on, note)
    ('Birthday already passed this year', D(2004, 3, 15), D(2026, 12, 10)),
    ('Birthday is tomorrow', D(2004, 12, 11), D(2026, 12, 10)),
    ('Born on leap day, checked Feb 28, 2027', D(2004, 2, 29), D(2027, 2, 28)),
    ('Born Jan 1, 2005, on the LA28 men’s final', D(2005, 1, 1), D(2028, 7, 28)),
    ('Born Dec 31, 2004, on the LA28 men’s final', D(2004, 12, 31), D(2028, 7, 28)),
]
assert age_at(D(2004, 2, 29), D(2027, 2, 28)) == 23 and age_at(D(2004, 12, 11), D(2026, 12, 10)) == 21
assert u_group(D(2015, 3, 1)) == 12 and u_group(D(2015, 9, 1)) == 11 and u_group(D(2014, 7, 31)) == 13 and u_group(D(2014, 8, 1)) == 12
assert u_group(D(2008, 5, 1)) == 19 and u_group(D(2007, 9, 1)) == 19 and u_group(D(2008, 9, 1)) == 18

CALC = '''<form class="card" id="form" onsubmit="return false"><h2>Soccer age checker</h2>
<div class="two"><label class="f"><span>Date of birth</span><input id="b" type="date" value="2009-08-14"></label>
<label class="f"><span>Age on this date</span><input id="on" type="date" value=""></label></div>
<p class="note" style="margin:6px 0 0">Leave the second date empty to use today. Try the day of a tournament final.</p></form>
<section class="card" id="out" aria-live="polite"></section>
<script>(function(){var $=function(i){return document.getElementById(i)},AGES=__AGES__;
function P(s){var m=/^(\\d{4})-(\\d{2})-(\\d{2})$/.exec(s||'');return m?new Date(+m[1],+m[2]-1,+m[3]):null}
function bd(b,y){var d=new Date(y,b.getMonth(),b.getDate());if(d.getMonth()!==b.getMonth())d=new Date(y,1,28);return d}
function age(b,x){return x.getFullYear()-b.getFullYear()-(x<bd(b,x.getFullYear())?1:0)}
function F(d){return d.toLocaleDateString('en-US',{month:'short',day:'numeric',year:'numeric'})}
function run(){var b=P($('b').value),t=new Date(),x=P($('on').value)||new Date(t.getFullYear(),t.getMonth(),t.getDate()),o=$('out');
if(!b||b>x){o.innerHTML='<div class="big"><span>Age</span><b>—</b><em>Enter a date of birth before the second date</em></div>';return}
var a=age(b,x),last=bd(b,b.getFullYear()+a),mo=(x.getFullYear()-last.getFullYear())*12+x.getMonth()-last.getMonth(),dd=x.getDate()-last.getDate();
if(dd<0){mo--;dd+=new Date(x.getFullYear(),x.getMonth(),0).getDate()}
var nb=bd(b,x.getFullYear());if(nb<=x)nb=bd(b,x.getFullYear()+1);var dl=Math.round((nb-x)/864e5),days=Math.round((x-b)/864e5);
var u=2027-b.getFullYear()-(b.getMonth()>=7?1:0),ug=u>19?'Adult (older than U19)':u<3?'Too young for the matrix':'U'+u;
var y=b.getFullYear(),E=function(c){return y>=c?'Yes (born '+c+' or later)':'No (needs '+c+' or later)'};
var older=AGES.filter(function(v){return v<a}).length;
var r=[['Exact age',a+' years, '+mo+' months, '+dd+' days'],['Days since birth',days.toLocaleString('en-US')],['Next birthday',F(nb)+' ('+dl+' days)'],
['Youth group 2026–27',ug],['U-17 World Cup 2026',E(2009)],['U-20 Women’s WC 2026',E(2006)],
['LA28 Olympics, men',y>=2005?'Yes (born 2005 or later)':'Only as 1 of 3 over-age players'],
['Older than',older+' of '+AGES.length+' on this list (their ages today)','t']];
o.innerHTML='<div class="big"><span>Age on '+F(x)+'</span><b>'+a+'</b><em>years old</em></div><div class="kv">'+r.map(function(q){return '<div class="'+(q[2]||'')+'">'+q[0]+'</div><div class="'+(q[2]||'')+'">'+q[1]+'</div>'}).join('')+'</div>'}
['b','on'].forEach(function(i){$(i).addEventListener('input',run);$(i).addEventListener('change',run)});run()})();</script>'''


def make(cp, rows, today):
    """cp = category page dict from gen_people (url, title, desc, body, art, css...); rows = page dicts (name, url, age)."""
    ages = sorted(r['age'] for r in rows)
    n = len(ages)
    young = min(rows, key=lambda r: r['age']); old = max(rows, key=lambda r: r['age'])
    med = statistics.median(ages); mean = sum(ages) / n
    bands = [('Under 20', 0, 19), ('20–22', 20, 22), ('23–25', 23, 25), ('26–29', 26, 29), ('30–34', 30, 34), ('35–39', 35, 39), ('40–49', 40, 49), ('50 and over', 50, 200)]
    brow = [[lab, str(sum(lo <= a <= hi for a in ages))] for lab, lo, hi in bands]
    under23 = sum(a <= 22 for a in ages)
    medt = (f'{med:.0f}' if med == int(med) else f'{med:.1f}')
    tday = f'{today:%b} {today.day}, {today.year}'
    ex_rows = [[lab, f'{b:%b} {b.day}, {b.year}', f'{o:%b} {o.day}, {o.year}', str(age_at(b, o))] for lab, b, o in EX]
    ug_rows = [[f'Jan 1 – Jul 31, {y}', f'U{2027 - y}', f'Aug 1 – Dec 31, {y}', f'U{2026 - y}'] for y in (2008, 2010, 2012, 2014, 2015, 2017, 2019)]

    top = ('<!--hl:deep--><div class="hl-by"><span>By <b>Hong Life Calculators</b></span><span>Checked <b>' + CHK + '</b></span>'
           '<span>Sources <b>US Youth Soccer, U.S. Soccer, FIFA, LA28; ages from Wikidata</b></span></div>'
           '<details class="card hl-toc" open><summary>On this page</summary><ol>'
           + ''.join(f'<li><a href="#{i}">{t}</a></li>' for i, t in [
               ('form', 'Soccer age checker'), ('calc', 'Ages, youngest to oldest'), ('spread', 'How old are they?'), ('rule', 'How we count age'),
               ('examples', 'Examples'), ('youth', 'US youth age groups 2026–27'), ('fifa', 'FIFA youth World Cups'),
               ('olympics', 'Olympics: the U-23 rule'), ('why', 'Why some ages look off'), ('faq', 'FAQ')]) + '</ol></details>')
    body = cp['body'].replace('<section class="app pp" id="calc">', top + '<section class="app">' + CALC.replace('__AGES__', str(ages)) + '</section>'
                              + f'<h2 id="calc-h" style="margin:20px 2px 8px">All {n} people on the list, youngest first</h2><section class="app pp" id="calc">', 1)

    art = TBL_CSS + f'''<p class="hl-ans" style="background:#F3F8FF;border:1px solid #D6E6FD;border-radius:12px;padding:12px 14px;margin:0 0 14px;line-height:1.6">As of {tday}, the {n} soccer names on this list range from <b>{young['age']}</b> ({E(young['name'])}) to <b>{old['age']}</b> ({E(old['name'])}) years old. The median age is {medt}. Ages update every day, and the checker above shows your own age group for the 2026–27 US youth season and the FIFA and Olympic age limits.</p>
<h2 id="spread">How old are they?</h2>
<p>This list mixes current players, retired stars, coaches and a few officials who are famous in the game, so the spread is wide. Half of them are {medt} or younger. The average is {mean:.1f} years. {under23} of the {n} are 22 or younger today.</p>
{table(['Age today', 'People on the list'], brow, 'bands')}
<p>The two ends of the table are different worlds. The youngest names are players in their first few pro seasons. The older ones are mostly coaches and retired stars, people you are more likely to see on a touchline or a TV panel than on the field.</p>

<h2 id="rule">How we count age</h2>
<p>Age here is the number of full years since the date of birth. If the birthday has not happened yet this year, the person is still one year younger. Nothing is rounded up. Someone born on December 11, 2004 is 21 on December 10, 2026, and turns 22 the next day.</p>
<p>Leap-day birthdays need a rule. A person born on February 29 only has a real birthday every four years, so this page counts their birthday on February 28 in other years. Others count it on March 1. The difference is one day, but it is the day that decides whether someone is, say, still 22.</p>
<p>The ages on this page are worked out each time the site is rebuilt, so around a birthday the number can change a few hours early or late. If you want an age on a specific date, such as a tournament final, use the checker at the top.</p>

<h2 id="examples">Examples</h2>
{table(['Case', 'Born', 'Checked on', 'Age'], ex_rows)}
<p>The last two rows are the interesting ones. Both players are 23 on the day of the men’s Olympic final in Los Angeles, but only the one born on January 1, 2005 meets the age limit. The other misses it by a single day and could only go as one of the three over-age players. Soccer age limits almost always work on the birth year, not on how old you are on game day.</p>

<h2 id="youth">US youth soccer age groups for 2026–27</h2>
<p>For the last decade, American youth soccer grouped kids by calendar birth year. That changes this season. US Youth Soccer, US Club Soccer and AYSO announced that, starting with the 2026–27 season or registration year, age groups run on an <b>August 1 to July 31</b> cycle. Their stated reason is to put players back with their school-grade classmates. The first plan used September 1; it was later changed to August 1.</p>
<p>The easy way to read it: your U-number for 2026–27 is the age you will be on July 31, 2027. A child born in March 2015 is U12. A child born in September 2015 is U11, even though both were born in the same year.</p>
{table(['Born', '2026–27 group', 'Born', '2026–27 group'], ug_rows)}
<p class="note">From the 2026/27 birth year and season matrix published by US Youth Soccer and US Club Soccer. In US Youth Soccer competition U18 and U19 are combined into U19. Leagues outside these organizations, and high school soccer, can use other rules.</p>
<p>What does this mean at home? If your child was born between August and December, they keep last season’s U-number for one more year instead of moving up, and now play with kids from their own school grade. A child born on July 31 is the oldest in their group; one born on August 1 is the youngest. Coaches call the gap between the oldest and youngest kids in a group the relative age effect. Ask your club how it handles players who want to play up with older friends, because the rule set by each club and league decides that.</p>

<h2 id="fifa">FIFA youth World Cups: born on or after January 1</h2>
<p>FIFA’s youth tournaments use a cutoff date instead of an age on game day. For the FIFA U-17 World Cup in Qatar, played from November 19 to December 13, 2026 with 48 teams, players born on or after <b>January 1, 2009</b> are eligible. The U.S. roster has 21 players: 18 born in 2009 and three in 2010. This is the second of five straight yearly editions in Qatar.</p>
<p>For the FIFA U-20 Women’s World Cup in Poland, with the final on September 26, 2026, players born on or after <b>January 1, 2006</b> were eligible. Notice the pattern: tournament year minus the age in the name gives the earliest birth year allowed. That is why a 2009-born player could be 17 at the U-17 World Cup and still qualify, while a player born on December 31, 2008 could not, even if they were only 17 for most of the event.</p>
<p>The cutoff also explains why national youth teams look so different in age. A U-17 squad can have players who are just 15 next to players who have turned 17, all legal. If you play in a youth national program, the year on your birth certificate matters more than the date on the calendar.</p>

<h2 id="olympics">Olympic soccer: the under-23 rule</h2>
<p>Men’s Olympic soccer is mainly an under-23 tournament. For Los Angeles 2028, FIFA’s regulations say every player in the men’s final competition must be born on or after <b>January 1, 2005</b>, with a maximum of three players exempt from that limit.</p>
<p>LA28 will have 16 women’s teams and 12 men’s teams, the first time the women’s field is bigger. The men’s gold medal match is on July 28, 2028 and the women’s on July 29, 2028, with the finals at the Rose Bowl. Some group games are played before the opening ceremony.</p>
<p>So when people ask whether a young American star can play at the 2028 Games, the question is really his birth year. Born in 2005 or later: yes, if picked. Born earlier: only as one of the three over-age spots, which coaches usually save for experienced players.</p>

<h2 id="why">Why some ages look off</h2>
<p>The names and birth dates on this list come from Wikidata, a free public database anyone can edit. It is usually right for well-known players, but mistakes happen, and some people have only a birth year on record. When only the year is known, the age can be off by one for part of the year.</p>
<p>You may also see a name you would not call a soccer player. People are placed in this list by what the database says they did, and some famous people played the game at some point before becoming known for something else. We now move anyone whose main description is acting, TV, journalism or another sport into the matching list, but if you spot a wrong date or name, the Wikidata link on each person’s page is the place to fix it, and our report form works too.</p>
<p>One more thing to keep in mind: a club or federation profile sometimes shows a different age because it was written before the player’s last birthday. The date of birth is what matters; the age is just arithmetic on top of it.</p>
'''
    faq = [
        ('Who is the youngest soccer player on this list?', f'{young["name"]}, who is {young["age"]} as of {tday}. The list changes as names are added, and ages update every day.'),
        ('Who is the oldest person on the soccer list?', f'{old["name"]}, at {old["age"]} as of {tday}. The older names are mostly coaches and former players.'),
        ('What is the average age of the soccer players here?', f'{mean:.1f} years on {tday}, with a median of {medt}. The list includes retired players and coaches, so it is older than a typical playing squad.'),
        ('What age group is my child in for the 2026–27 soccer season?', 'Use the age they will be on July 31, 2027. Born March 2015 means U12; born September 2015 means U11. US Youth Soccer, US Club Soccer and AYSO use an August 1 to July 31 cycle from 2026–27.'),
        ('Why did US youth soccer change age groups?', 'US Youth Soccer, US Club Soccer and AYSO said the August 1 to July 31 cycle is meant to put players back with their school-grade peers. It replaces grouping by calendar birth year.'),
        ('Who can play in the FIFA U-17 World Cup 2026?', 'Players born on or after January 1, 2009. The 2026 tournament in Qatar runs from November 19 to December 13, 2026 with 48 teams.'),
        ('How old do you have to be for Olympic soccer in 2028?', 'For the men’s tournament, players must be born on or after January 1, 2005, plus up to three over-age players per team.'),
        ('How is a soccer player’s age calculated?', 'Count full years from the date of birth to today. If the birthday has not come yet this year, subtract one. A February 29 birthday is counted on February 28 in other years on this page.'),
        ('Can a 23-year-old play in the men’s Olympic tournament?', 'Yes, if born in 2005 or later. A player born on December 31, 2004 is also 23 at the LA28 final, but would need one of the three over-age spots.'),
        ('Where do the birth dates on this page come from?', 'From Wikidata, a public database. The age rules come from US Youth Soccer, U.S. Soccer, FIFA and LA28, checked on ' + CHK + '.'),
    ]
    art += '<h2 id="faq" style="margin-top:22px">FAQ</h2>' + ''.join(f'<h3>{E(q)}</h3><p>{E(a)}</p>' for q, a in faq) + f'''
<p class="note">Sources (checked {CHK}): <a href="https://www.usyouthsoccer.org/news/2025/03/05/us-youth-soccer-us-club-soccer-and-ayso-returning-to-seasonal-year-age-group-formation-in-2026/" rel="nofollow">US Youth Soccer – age group formation from 2026–27</a>; <a href="https://www.iowasoccer.org/wp-content/uploads/sites/169/2025/12/CoBrand-Birth-Year-and-Season-Matrix-and-FAQs-25-26_IOWASOCCER.pdf" rel="nofollow">US Youth Soccer / US Club Soccer 2026/27 birth year matrix</a>; <a href="https://ayso.org/age-group-revision-2026-2027" rel="nofollow">AYSO – age group cut-off revision</a>; <a href="https://www.ussoccer.com/stories/2026/11/ynt-u17-mnt/us-under-17-mens-national-team-roster-fifa-world-cup-qatar" rel="nofollow">U.S. Soccer – U-17 World Cup Qatar 2026 roster</a>; <a href="https://ussoccer.com/stories/2026/08/ynt-u20-wnt/vicky-jepson-names-21-player-roster-u20-fifa-world-cup-poland" rel="nofollow">U.S. Soccer – U-20 Women’s World Cup Poland 2026 roster</a>; <a href="https://digitalhub.fifa.com/m/9a2de6cb2035d5c/original/Regulations-for-the-Preliminary-Competition-of-the-Olympic-Football-Tournaments-Los-Angeles-2028.pdf" rel="nofollow">FIFA – Olympic Football Tournaments Los Angeles 2028 regulations</a>; <a href="https://la28.org/en/newsroom/la28-unveils-seven-venues-for-olympic-football-soccer.html" rel="nofollow">LA28 – Olympic football venues</a>. Names and birth dates: Wikidata (CC0), updated {today.isoformat()}. No photos and no private life.</p>'''

    title = f'Soccer Players’ Ages {today.year}: Youngest to Oldest, Age Groups'
    desc = f'How old famous soccer players are today, youngest to oldest, plus a checker for 2026–27 US youth age groups and the FIFA U-17 and Olympic 2028 age limits.'
    views = '<script src="/assets/hl-views.js?v=4" defer data-target="#bands" data-lang="en"></script>'
    return dict(title=title, desc=desc, body=body + views, art=art, faq=faq, css=cp['css'] + TOP_CSS,
                lead='Ages update every day. Check your own soccer age group and tournament eligibility below.')


if __name__ == '__main__':
    import shutil, subprocess, sys
    site = '/tmp/claude-0/pp_site'
    orig = os.environ.get('HL_ORIG', '/tmp/hl_orig')
    shutil.rmtree(site, ignore_errors=True); os.makedirs(site + '/us'); os.makedirs(site + '/arg'); os.makedirs(site + '/br')
    for f in ('us/electricity-cost-calculator.html', 'arg/calculadora-vacaciones.html', 'br/calculadora-ferias.html'):
        shutil.copy(os.path.join(orig, f), os.path.join(site, f))
    shutil.copytree('/tmp/claude-0/pp/people-data', site + '/people-data')
    here = os.path.dirname(os.path.abspath(__file__))
    subprocess.run([sys.executable, os.path.join(here, '..', 'people', 'gen_people.py'), site], check=True, stdout=subprocess.DEVNULL)
    print(os.path.join(site, CAT_URL.lstrip('/')))
