"""/ca/resp-calculator.html (2026-12-18) — Canadian English.

Original calculator (inline calc(), not shared with other pages):
  for a = age..17: g = min(20% x c, 500) + add x min(c, 500); g capped at 7,200 lifetime; b = (b + c + g) x (1 + r)
  add = 20% if income <= 58,523, 10% if <= 117,045 (2026 brackets — correct).
Bugs / gaps fixed in the page's calc (input ids age, c, fi, r kept; new ids pg, m15, bc):
  - No carry-forward: a child who starts late has $500/yr of unused basic room since birth, so the basic CESG can be up
    to $1,000 a year (20% of $5,000). Original capped it at $500, understating late starters.
  - Ages 16 and 17 got grants unconditionally. Now only if $2,000 was in by the end of the year the child turns 15, or
    at least $100 a year in any 4 years before then (from the simulation, or the new #m15 answer).
  - $50,000 lifetime contribution limit was not applied (contributions now stop at $50,000).
  - Canada Learning Bond was not counted: added automatically when income <= $58,523 (1–3 children, July 2026–June 2027),
    $500 + $100 a year to age 15, $2,000 max, retroactive lump when requested late.
  - Optional B.C. BCTESG $1,200 (#bc) paid the year the child is 6 (or now if 6–8).
  - Optional grants already received (#pg) reduce lifetime CESG room and unused basic room.
  Defaults (0 / 2,500 / 90,000 / 5 %) give the same result as the original (no carry-forward or CLB involved).
No shared code involved, no patch script.

Checked 18 December 2026:
- ESDC/Canada.ca "How much money can be added to RESPs" (modified 2026-08-10): basic CESG 20% on first $2,500 = $500;
  additional 20% on first $500 if income <= $58,523, 10% if $58,523–$117,045; carry-forward, up to $1,000 CESG a year;
  lifetime $7,200; CESG to end of year child turns 17; 16/17 rule; CLB $500 + $100/yr to age 15, $2,000; CLB income
  July 2026–June 2027: 1–3 children <= $58,523, 4 < $66,036, 5 < $73,577; CLB for children born 2004 or later, request
  until day before 18, beneficiary 18–20 can apply; BCTESG $1,200 age 6–8; QESI lifetime $3,600.
- ESDC Notice #1114 (8 Dec 2025): 2026 additional CESG brackets $58,523 / $117,045.
- ESDC Notice #1138 (2 Jul 2026): CLB brackets July 2026–June 2027 (6 children < $81,117).
- CRA CESG page (modified 2026-10-29): room $500 a year from 2007, $1,000 with unused room, 16/17 conditions, CESG
  returned if no post-secondary.
- ESDC InfoCapsule 11 (CESG): additional CESG cannot be carried forward.
- CRA RC4092 (modified 2026-10-23): $50,000 lifetime contribution limit, 1%/month on excess, contributions not deductible,
  contributions to end of year of 31st anniversary, plan closes by 35th, EAP taxed to student, $8,000 first 13 weeks
  ($4,000 per 13 weeks part-time), AIP conditions (after 9th anniversary + beneficiaries 21 and not eligible, or 35th
  anniversary, or all deceased; resident subscriber), AIP regular tax + 20% (12% Quebec) on T1172, RRSP reduction up to
  $50,000 lifetime with room.
- Canada.ca "Managing the RESP" (2025-10-16): EAP taxed to student, contributions back tax-free, CESG shared with a sibling
  with room, CLB returned if unused.
- Revenu Québec "Determining the QESI amount": 10% up to $250, carried-forward up to $500 a year basic, additional up to
  $50, lifetime $3,600.
- Gov. of B.C. BCTESG page: $1,200, apply between 6th birthday and day before 9th, no contribution needed, B.C. residents.
Left out (not verified today): QESI additional-amount income brackets and age limit, Saskatchewan SAGES, OSAP treatment of
RESP money, promoter fees, group-plan rules, typical returns.
"""
import sys
sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/ca/resp-calculator.html'
CHK = '18 December 2026'


def resp(age=0, c=2500, fi=90000, r=5, pg=0, m15=False, bc=False):
    age = min(17, max(0, round(age)))
    c = max(0, c); pg = max(0, pg); r = r / 100
    add = .2 if fi <= 58523 else .1 if fi <= 117045 else 0
    clb_on = fi <= 58523
    b = gb = ga = paid = clb = bcg = cum = 0
    y100 = 0
    room = max(0, 500 * age - pg)
    life = max(0, 7200 - pg)
    ok15 = m15
    capped = lost = False
    for a in range(age, 18):
        cc = max(0, min(c, 50000 - paid))
        if cc < c: capped = True
        room += 500
        gB = gA = 0
        if a <= 15 or ok15:
            gB = min(.2 * cc, room, 1000)
            gA = add * min(cc, 500)
            left = life - gb - ga
            if gB + gA > left:
                gB = min(gB, left); gA = max(0, min(gA, left - gB))
            room -= gB
        elif cc > 0:
            lost = True
        if a <= 15:
            cum += cc
            if cc >= 100: y100 += 1
            if a == 15: ok15 = ok15 or cum >= 2000 or y100 >= 4
        k = 0
        if clb_on:
            k = min(2000, 500 + 100 * min(age, 15)) if a == age else (100 if a <= 15 else 0)
        bb = 1200 if bc and age <= 8 and a == max(age, 6) else 0
        gb += gB; ga += gA; paid += cc; clb += k; bcg += bb
        b = (b + cc + gB + gA + k + bb) * (1 + r)
    return dict(b=b, paid=paid, gb=gb, ga=ga, cesg=gb + ga, clb=clb, bcg=bcg, grow=b - paid - gb - ga - clb - bcg,
                capped=capped, lost=lost, add=add, left=max(0, 7200 - pg - gb - ga))


def d(x): return f'${round(x):,}'


D = resp()
calc = '''function calc(){const age=Math.min(17,Math.max(0,Math.round(num('age')))),c=Math.max(0,num('c')),fi=num('fi'),r=num('r')/100,pg=$('pg')?Math.max(0,num('pg')):0,m15=$('m15')?$('m15').value==='1':false,bc=$('bc')?$('bc').value==='1':false;
 const add=fi<=58523?.2:fi<=117045?.1:0,clbOn=fi<=58523;let b=0,gb=0,ga=0,paid=0,clb=0,bcg=0,cum=0,y100=0,room=Math.max(0,500*age-pg),life=Math.max(0,7200-pg),ok15=m15,capped=false,lost=false;
 for(let a=age;a<=17;a++){let cc=Math.max(0,Math.min(c,50000-paid));if(cc<c)capped=true;room+=500;let gB=0,gA=0;
  if(a<=15||ok15){gB=Math.min(.2*cc,room,1000);gA=add*Math.min(cc,500);const left=life-gb-ga;if(gB+gA>left){gB=Math.min(gB,left);gA=Math.max(0,Math.min(gA,left-gB))}room-=gB}else if(cc>0)lost=true;
  if(a<=15){cum+=cc;if(cc>=100)y100++;if(a===15)ok15=ok15||cum>=2000||y100>=4}
  const k=clbOn?(a===age?Math.min(2000,500+100*Math.min(age,15)):(a<=15?100:0)):0,bb=(bc&&age<=8&&a===Math.max(age,6))?1200:0;
  gb+=gB;ga+=gA;paid+=cc;clb+=k;bcg+=bb;b=(b+cc+gB+gA+k+bb)*(1+r)}
 const rows=[['Your contributions',cad(paid,0)],['Basic CESG (20%)',cad(gb,0),'pos'],['Additional CESG',add?cad(ga,0)+' ('+pc(add,0)+' on first $500)':'$0 – income over $117,045',add?'pos':''],['Canada Learning Bond',clbOn?cad(clb,0):'$0 – income over $58,523',clbOn?'pos':'']];
 if(bc)rows.push(['B.C. BCTESG',bcg?cad(bcg,0):'$0 – child must be 6 to 8 to apply',bcg?'pos':'']);
 rows.push(['Investment growth',cad(b-paid-gb-ga-clb-bcg,0),'pos'],['CESG room left of $7,200',cad(Math.max(0,7200-pg-gb-ga),0)]);
 if(capped)rows.push(['Contributions stopped at','$50,000 lifetime limit','neg']);
 if(lost)rows.push(['No CESG at 16–17','age-15 rule not met','neg']);
 return big('RESP value at 18',cad(b,0),'Grants and bonds '+cad(gb+ga+clb+bcg,0)+' · contributions '+cad(paid,0))+kv(rows)+'<p class="note">Assumes the same contribution and family income every year, money added at the start of each year, and the Canada Learning Bond not yet received. 2026 income limits.</p>'}'''

form = '''<form class="card" id="form" onsubmit="return false"><h2>Your numbers</h2><label class="f"><span>Child’s age this year</span><input id="age" inputmode="decimal" value="0"><small>Age the child is, or turns, in 2026. 0 for a baby born this year.</small></label><label class="f"><span>Contribution per year</span><div class="money"><input id="c" inputmode="decimal" value="2,500"></div><small>$2,500 a year captures the full $500 basic grant. Up to $5,000 a year earns $1,000 if the child has unused room from past years.</small></label><label class="f"><span>Adjusted family net income</span><div class="money"><input id="fi" inputmode="decimal" value="90,000"></div><small>$58,523 or less: Additional CESG at 20% and the Canada Learning Bond (1–3 children). Up to $117,045: Additional CESG at 10%.</small></label><label class="f"><span>Annual return (%)</span><input id="r" inputmode="decimal" value="5"><small>An example rate, not a forecast. Use 0 for cash.</small></label><label class="f"><span>CESG already received</span><div class="money"><input id="pg" inputmode="decimal" value="0"></div><small>From the RESP statement. Leave 0 for a new plan.</small></label><label class="f"><span>Age-15 rule already met?</span><select id="m15"><option value="0" selected>No / not sure</option><option value="1">Yes – $2,000 in, or $100+ in 4 years, by the year they turned 15</option></select><small>Only matters for a child who is 16 or 17 this year.</small></label><label class="f"><span>British Columbia BCTESG</span><select id="bc"><option value="0" selected>Not in B.C.</option><option value="1">B.C. resident – add $1,200</option></select></label></form>'''

# ---------- tables from the formula ----------
MONTHLY = [(50, 600), (100, 1200), (150, 1800), (208.34, 2500), (300, 3600), (416.67, 5000)]


def ann(c, fi):
    add = .2 if fi <= 58523 else .1 if fi <= 117045 else 0
    return min(.2 * c, 500) + add * min(c, 500)


T_YEAR = table(['Monthly deposit', 'Per year', 'Grant: income over $117,045', 'Grant: $58,524–$117,045', 'Grant: $58,523 or less'],
               [[f'${m:,.2f}' if m % 1 else f'${m:,.0f}', f'${y:,}', d(ann(y, 150000)), d(ann(y, 90000)), d(ann(y, 50000))] for m, y in MONTHLY])

SC = [('Starts at birth, $2,500 a year, income $90,000', resp()),
      ('Starts at birth, $2,500 a year, income $50,000', resp(fi=50000)),
      ('Starts at birth, $2,500 a year, income $150,000', resp(fi=150000)),
      ('Starts at birth, $1,200 a year ($100/month), income $90,000', resp(c=1200)),
      ('Starts at age 8, $5,000 a year, income $90,000', resp(8, 5000)),
      ('No contributions, income $40,000', resp(c=0, fi=40000))]
T_PROJ = table(['Situation (5% a year)', 'You put in', 'CESG', 'CLB', 'Value at 18'],
               [[n, d(x['paid']), d(x['cesg']), d(x['clb']), d(x['b'])] for n, x in SC])

RATES = [0, 3, 5, 7]
T_R = table(['Return', 'Value at 18 ($2,500/yr from birth, $90,000 income)', 'of which growth'],
            [[f'{q}%', d(resp(r=q)['b']), d(resp(r=q)['grow'])] for q in RATES])

E_low = resp(fi=50000)
E_hi = resp(fi=150000)
E_100 = resp(c=1200)
E_late = resp(8, 5000)
E_late25 = resp(8, 2500)
E_clb = resp(c=0, fi=40000)
E_16 = resp(16, 2500)
E_16ok = resp(16, 2500, m15=True)
E_bc = resp(3, 2500, bc=True)
E_bcno = resp(3, 2500)
E_10 = resp(10, 2500, pg=5000)

# years to reach $7,200 at $2,500 and $90,000: 550/yr
YRS = 7200 / 550

ART = f'''<h2 id="grants">How much RESP grant you get per year</h2>
<p>Put <b>$2,500</b> into a child’s RESP in a year and the federal government adds $500. That is the Canada Education Savings Grant, or CESG: 20 cents for every dollar on the first $2,500 a year. An RESP (Registered Education Savings Plan) is an account you open with a bank or other provider to save for a child’s education after high school, such as university, college, an apprenticeship or a trade school.</p>
<p>Families with lower income get a little more on top, called the Additional CESG. It is paid on the first $500 you put in each year: 20% (so $100) if your adjusted family net income for 2026 is $58,523 or less, and 10% ($50) if it is above that but not more than $117,045. So the most CESG in a normal year is $600, $550 or $500, depending on income. Over a child’s whole life, the CESG stops at $7,200.</p>
''' + table(['Rule', '2026 figure', 'What it means'], [
    ['Basic CESG', '20% of the first $2,500 a year', '$500 a year'],
    ['Additional CESG, income $58,523 or less', '20% of the first $500', '+$100 a year'],
    ['Additional CESG, income $58,523.01 to $117,045', '10% of the first $500', '+$50 a year'],
    ['Catch-up (carry-forward)', 'Unused basic room builds up by $500 a year', 'Up to $1,000 of CESG in one year, on $5,000 of contributions'],
    ['Lifetime CESG per child', '$7,200', 'Basic and Additional together'],
    ['Last year for CESG', 'The year the child turns 17', 'At 16 and 17 only if the age-15 rule is met'],
    ['Canada Learning Bond (CLB)', '$500 first year, then $100 a year to age 15', '$2,000 in total, no contribution needed'],
    ['Lifetime contribution limit', '$50,000 per child', 'All RESPs for that child together']]) + f'''
<p>The extra Additional CESG cannot be caught up later. If your income qualifies this year, the only way to get the $100 or $50 is to put at least $500 in before 31 December. The basic $500 is different: room you don’t use rolls forward.</p>

<h2 id="monthly">RESP contribution per month: what each amount earns</h2>
<p>Most people set up an automatic deposit rather than one cheque. $208.34 a month comes to just over $2,500 a year, which is the simplest way to max out the grant. Here is what common monthly amounts earn in grants in one year, using 2026 income brackets.</p>
<div id="per-year">{T_YEAR}</div>
<p class="note">Grant = 20% of the year’s contributions up to $2,500, plus the Additional CESG on the first $500. No carry-forward room assumed.</p>
<p>Look at the first row. Even $50 a month earns $120 a year in basic grant, and $220 a year for a lower-income family. If $2,500 is out of reach, a small regular deposit still gets the full 20% on every dollar.</p>

<h2 id="projection">What an RESP can grow to by 18</h2>
<p>The calculator above runs year by year from the child’s age today to the year they turn 17. Each year it adds your contribution and the grants, then grows the total at the return you enter. At $2,500 a year with income of $90,000, the grant is $550 a year, so the $7,200 limit is reached after about {YRS:.1f} years. After that you keep saving and growing, but no more CESG comes in.</p>
<div id="examples">{T_PROJ}</div>
<p class="note">Computed with this page’s calculator at 5% a year, money added at the start of each year. CLB assumes the same income every year and 1–3 children.</p>
<p>The return makes a big difference over 18 years. Same family, same $2,500 a year:</p>
{T_R}
<p>A 5% return is an example, not a promise. Many families hold a mix of GICs and funds, and move toward safer investments as the child gets closer to 17. I would use 3% to 5% for planning and treat anything above that as a bonus.</p>

<h2 id="cases">Seven families, worked through</h2>
<h3>Newborn, lower income</h3>
<p>A family in Winnipeg earns $50,000. They open an RESP for their baby and put in $2,500 a year. They get the basic $500 plus $100 Additional CESG, so $600 a year, and the Canada Learning Bond adds $500 now and $100 a year to 15. By 18, at 5%, the plan holds about <b>{d(E_low['b'])}</b>: {d(E_low['paid'])} of their own money, {d(E_low['cesg'])} CESG, {d(E_low['clb'])} CLB and {d(E_low['grow'])} growth.</p>
<h3>Higher income</h3>
<p>Two parents in Calgary with $150,000 adjusted family net income get no Additional CESG and no CLB. At $2,500 a year from birth the plan ends at about {d(E_hi['b'])} with {d(E_hi['cesg'])} of CESG. It takes them about 14.4 years to collect the $7,200, because they only get $500 a year.</p>
<h3>$100 a month</h3>
<p>$1,200 a year earns $240 basic plus $50 Additional at $90,000 income, so $290 a year. From birth that is {d(E_100['cesg'])} CESG and roughly {d(E_100['b'])} at 18. They leave about {d(E_100['left'])} of grant on the table. A raise later on could fix that with catch-up.</p>
<h3>Starting late at age 8</h3>
<p>A child turning 8 this year has never had an RESP. Eight past years of room ($4,000) plus this year’s $500 are waiting. Putting in $5,000 a year earns the maximum $1,000 basic CESG plus $50 Additional, so $1,050 a year. By 18 the plan has {d(E_late['cesg'])} of CESG and is worth about {d(E_late['b'])}. At only $2,500 a year the same child would get {d(E_late25['cesg'])} CESG, because $2,500 a year never touches the catch-up room.</p>
<h3>No money to put in</h3>
<p>A single parent earning $40,000 opens an RESP but cannot contribute. The Canada Learning Bond still pays $500 plus $100 a year, $2,000 in all, and at 5% that grows to about {d(E_clb['b'])} by 18. You don’t need to deposit anything to get the bond; you only need the RESP and a Social Insurance Number for the child.</p>
<h3>First RESP at 16</h3>
<p>A teenager turns 16 this year and the family opens a first RESP with $2,500. They get <b>$0</b> of CESG for this year and next, because nothing was saved by the end of the year the child turned 15. The calculator shows {d(E_16['cesg'])} CESG. If the age-15 rule was met in an older plan, the same $2,500 a year would earn {d(E_16ok['cesg'])}.</p>
<h3>B.C. child aged 3</h3>
<p>In British Columbia the province adds a one-time $1,200 (the BCTESG) once the child is between 6 and 8, with no deposit needed. For a 3-year-old saving $2,500 a year at $90,000 income, choosing the B.C. option raises the value at 18 from {d(E_bcno['b'])} to {d(E_bc['b'])}.</p>
<p>One more check: a 10-year-old who already received $5,000 of CESG has only $2,200 of lifetime grant left. Enter $5,000 in “CESG already received” and the calculator stops the grant at {d(E_10['cesg'])} more.</p>

<h2 id="catchup">Catch-up: can you get the RESP grant for previous years?</h2>
<p>Yes, for the basic CESG. Every child who lives in Canada builds $500 of grant room each year from birth, whether or not an RESP exists. When you start contributing, you can use that old room, but only $500 of it per year on top of the current year. That gives a ceiling of <b>$1,000</b> of CESG in one calendar year, which needs $5,000 of contributions.</p>
<p>In practice: a child born in 2018 turns 8 in 2026 and has $4,500 of room counting this year. At $5,000 a year the family collects $1,000 a year, and with the $50 Additional CESG it reaches the $7,200 limit in about seven years, before the old room is even used up. A lump of $20,000 in one year would only earn $1,000; the rest of the grant is not paid early. Spreading deposits over years is what gets the grant.</p>
<p>The Additional CESG has no catch-up. The CLB does: if the child was eligible in past years, requesting it later pays the missed amounts, as long as the child was born in 2004 or later and the request is made before the day they turn 18. After that, the young person can apply themselves until the day before they turn 21.</p>

<h2 id="age">RESP grant age limit and the rule at 16 and 17</h2>
<p>The CESG is paid until the end of the calendar year the child turns 17. For contributions in the years they turn 16 and 17, one of these must be true by the end of the year they turned 15:</p>
<ul>
<li>at least $2,000 was contributed to RESPs for the child and not withdrawn, or</li>
<li>at least $100 a year was contributed, and not withdrawn, in any four years before then.</li>
</ul>
<p>A family that starts at 14 can still pass the first test by putting in $2,000 before the year the child turns 15 ends. If you are close to that cut-off, I would make the deposit in early December rather than the last week, so it is clearly in the right year.</p>

<h2 id="limits">RESP contribution limit and how long the plan lasts</h2>
<p>There is no yearly RESP contribution limit, but there is a lifetime limit of <b>$50,000</b> per child, counting every RESP for that child. Going over costs each subscriber a tax of 1% a month on their share of the excess until it is taken out. The calculator stops your contributions at $50,000.</p>
<p>Contributions are not tax deductible, so an RESP does not reduce your taxable income the way an RRSP does. The benefit is the grant and the tax-free growth inside the plan. Contributions can go in until the end of the year that includes the 31st anniversary of opening the plan, and the plan must close by the end of the year of its 35th anniversary. Family plans and individual plans for people with a disability have longer periods, called specified plans in CRA’s guide.</p>

<h2 id="withdraw">How an RESP is paid out and taxed</h2>
<p>When the student enrols in a qualifying program, the money comes out in two parts:</p>
<ul>
<li><b>Your contributions</b> come back tax-free, to you or to the student.</li>
<li><b>Educational Assistance Payments (EAPs)</b> are the grants, the bond and the investment growth. They are taxed as the student’s income in the year they are paid.</li>
</ul>
<p>Because most students earn little, an EAP often ends up taxed at or near zero. There is a cap at the start: no more than $8,000 of EAPs in the first 13 consecutive weeks of a full-time program, or $4,000 per 13 weeks for part-time studies. After that, there is no set limit for a qualifying program.</p>
<p>The RESP provider asks the school to confirm enrolment before paying. Ask for an EAP early in the fall term so the money arrives when tuition is due.</p>

<h2 id="notused">What happens to an RESP if it is not used for education</h2>
<p>If the child doesn’t go on to post-secondary studies, you have a few choices. You can name a different beneficiary, or move the money to a sibling’s RESP; between siblings there is no tax, and the CESG can stay if the sibling has CESG room left. Otherwise the CESG and the CLB go back to the Government of Canada.</p>
<p>Your contributions always come back to you tax-free. The investment growth is the tricky part. It can be paid to you as an Accumulated Income Payment (AIP) if the plan has existed past the year of its 9th anniversary and every beneficiary is at least 21 and not eligible for an EAP (or the plan reaches its 35th anniversary year). An AIP is taxed at your regular rate plus an extra 20%, or 12% in Quebec, using Form T1172. You can avoid that by moving up to $50,000 of AIP into your RRSP if you have the room.</p>
<p>My view: don’t let fear of this outcome stop you from opening an RESP. Even in the worst case you get your money back, and many “not going to school” teenagers end up in an apprenticeship or college program a few years later, which qualifies.</p>

<h2 id="provinces">Provincial RESP grants: B.C., Quebec, Ontario</h2>
<p><b>British Columbia</b> pays the B.C. Training and Education Savings Grant (BCTESG): a one-time $1,200 for a child who is a B.C. resident with an RESP at a participating provider. You apply between the child’s 6th birthday and the day before they turn 9, and no contribution is required. If you live in B.C., this is free money; set a reminder for age 6.</p>
<p><b>Quebec</b> has the Québec Education Savings Incentive (QESI), run by Revenu Québec. It pays 10% of the year’s net contributions up to $250, can rise to $500 a year with unused past rights, adds up to $50 a year based on family income, and stops at $3,600 per child. This calculator does not add the QESI, so Quebec families will see a slightly higher real result.</p>
<p><b>Ontario</b> and the other provinces: the federal Canada.ca page on RESP amounts lists provincial grants only for British Columbia and Quebec. Families in Ontario get the federal CESG and CLB shown above.</p>

<h2 id="tips">Is an RESP worth it?</h2>
<p>For most families, yes. A guaranteed 20% on the first $2,500 a year is hard to beat with any investment. The main reasons to hesitate are high-interest debt, no emergency fund, or fees. Some group scholarship plans charge enrolment fees that take years to earn back; a self-directed or bank RESP usually has none. Ask about fees before you sign.</p>
<ul>
<li>Get a Social Insurance Number for the baby early. The grant application needs it.</li>
<li>Contribute before 31 December. Grants go by calendar year.</li>
<li>Above $2,500 a year, extra money only helps if you have catch-up room. Otherwise a TFSA may be a more flexible place for it.</li>
<li>Check the RESP statement each year for the CESG received, so you know how much of the $7,200 is left.</li>
</ul>
'''

FAQ = [
    ('How much RESP grant per year can I get?',
     'Normally $500 basic CESG on $2,500 of contributions, plus $100 (income $58,523 or less) or $50 (up to $117,045) Additional CESG in 2026. With unused room from past years the basic grant can reach $1,000 a year on $5,000.'),
    ('What is the maximum RESP grant per child?',
     'The CESG stops at $7,200 per child for life. A lower-income child can also get the Canada Learning Bond, up to $2,000, which does not count toward the $7,200.'),
    ('How much does the government match on an RESP?',
     '20% of what you put in, on up to $2,500 a year, so $500. Lower and middle-income families get an extra 20% or 10% on the first $500.'),
    ('What is the RESP contribution limit?',
     '$50,000 per child for life across all RESPs. There is no yearly limit, but only $2,500 a year (or $5,000 with catch-up room) earns the grant. Over-contributing costs 1% a month on the excess.'),
    ('Does RESP grant room carry forward?',
     'Yes for the basic CESG: $500 of room is added every year from birth. You can use up to $500 of past room per year, for at most $1,000 of CESG in a year. The Additional CESG does not carry forward.'),
    ('Can you get the RESP grant for previous years?',
     'Only through carry-forward, one extra $500 a year. A large lump sum does not bring back several years of grant at once.'),
    ('When do RESP grants stop?',
     'At the end of the calendar year the child turns 17. Grants at 16 and 17 need $2,000 in, or $100+ in four years, by the end of the year the child turned 15.'),
    ('Is RESP contribution tax deductible?',
     'No. RESP contributions do not reduce your income tax. The benefit is the grant and tax-free growth inside the plan.'),
    ('Is an RESP withdrawal taxable?',
     'Your own contributions come back tax-free. The grants, CLB and growth are paid as Educational Assistance Payments and taxed as the student’s income, which is often low.'),
    ('What happens to an RESP if not used for education?',
     'Contributions come back to you tax-free. The CESG and CLB are returned to the government unless moved to a sibling with room. Growth can be paid to you as an AIP, taxed at your rate plus 20% (12% in Quebec), or moved to your RRSP, up to $50,000.'),
    ('Who qualifies for the Canada Learning Bond?',
     'Children born in 2004 or later whose family has adjusted income of $58,523 or less with 1–3 children (July 2026 to June 2027). The limit is higher for larger families, for example under $66,036 with four children.'),
    ('How much is the B.C. RESP grant?',
     'The BCTESG is a one-time $1,200 for B.C. children, applied for between the 6th birthday and the day before the 9th. No contribution is needed.'),
]

SRC = (f'<p class="note">Sources (checked {CHK}): '
       '<a href="https://www.canada.ca/en/services/benefits/education/education-savings/estimating-amounts.html" rel="nofollow">Canada.ca – How much money can be added to RESPs</a>; '
       '<a href="https://www.canada.ca/en/employment-social-development/services/student-financial-aid/education-savings/resp/resp-promoters/bulletin/notice-2025-1114.html" rel="nofollow">ESDC – Notice #1114, Additional CESG brackets 2026</a>; '
       '<a href="https://www.canada.ca/en/employment-social-development/services/student-financial-aid/education-savings/resp/resp-promoters/bulletin/notice-2026-1138.html" rel="nofollow">ESDC – Notice #1138, CLB brackets 2026–27</a>; '
       '<a href="https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/registered-education-savings-plans-resps/canada-education-savings-programs-cesp/canada-education-savings-grant-cesg.html" rel="nofollow">CRA – Canada Education Savings Grant</a>; '
       '<a href="https://www.canada.ca/content/dam/canada/employment-social-development/migration/documents/assets/portfolio/docs/en/reports/resp_promoters/infocapsules/ic-11-cesg.pdf" rel="nofollow">ESDC – InfoCapsule 11, The CESG</a>; '
       '<a href="https://www.canada.ca/en/revenue-agency/services/forms-publications/publications/rc4092/registered-education-savings-plans-resps.html" rel="nofollow">CRA – RC4092 Registered Education Savings Plans</a>; '
       '<a href="https://www.canada.ca/en/services/benefits/education/education-savings/managing-plan.html" rel="nofollow">Canada.ca – Managing the RESP</a>; '
       '<a href="https://www2.gov.bc.ca/gov/content/education-training/k-12/support/scholarships/bc-training-and-education-savings-grant" rel="nofollow">Government of B.C. – BCTESG</a>; '
       '<a href="https://www.revenuquebec.ca/en/citizens/tax-credits/quebec-education-savings-incentive/determining-the-qesi-amount/" rel="nofollow">Revenu Québec – Determining the QESI amount</a>. '
       'Examples computed with this page’s calculator. Estimates only; your RESP provider and ESDC decide the actual grant.</p>')

ART += '<h2 id="faq" style="margin-top:22px">RESP questions</h2>' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + SRC

TITLE = 'RESP Calculator 2026 – CESG Grant per Year, $7,200 Max, CLB'
DESC = 'RESP grant 2026: 20% CESG on $2,500 ($500/yr), Additional CESG to $117,045 income, $7,200 lifetime, catch-up to $1,000, CLB $2,000, $50,000 limit.'

if __name__ == '__main__':
    for n, x in SC: print(n, {k: round(v) if isinstance(v, float) else v for k, v in x.items()})
    print('16', E_16['cesg'], E_16ok['cesg'], 'bc', E_bc['b'], E_bcno['b'], 'pg', E_10['cesg'], 'late25', E_late25['cesg'])
    out = build(P, TITLE, DESC, ART, FAQ, form=form, calc=calc)
    add_top(out, [('By', 'Hong Life Calculators'), ('Checked', CHK), ('Sources', 'ESDC, CRA, Gov. of B.C., Revenu Québec')],
            [('form', 'Calculator'), ('grants', 'Grant per year'), ('monthly', 'Per month'), ('projection', 'Value at 18'),
             ('cases', 'Seven families'), ('catchup', 'Catch-up'), ('age', 'Age limit'), ('limits', 'Contribution limit'),
             ('withdraw', 'Payout and tax'), ('notused', 'If not used'), ('provinces', 'Provincial grants'), ('tips', 'Is it worth it?'),
             ('faq', 'FAQ')], 'On this page', ('#examples', 'en'))
    print(out)
