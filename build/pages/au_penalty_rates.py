"""Australia penalty rates calculator (enriched 2026-12-11). Australian English, AUD.

Page formula (re-implemented below as pay()): pay = sum over rows of hours x base rate x percent / 100, plus a flat
dollar amount per evening hour (Hospitality Award style). Rows: ordinary weekday (op %), weekday evening/night (evp % +
eva $/h), Saturday (sap), Sunday (sup), public holiday (php), overtime tier 1 (ot1p), overtime tier 2 (ot2p).
Rates are not rounded to cents per hour (Fair Work pay guides round each dollar rate, so payslips can differ by cents).

Calc changes vs original (ids b, o, sa, sap, su, sup, ph, php, ot1, ot2 kept): overtime percentages were fixed at 150/200
(wrong for casuals, Sunday and public holiday overtime) -> now editable (ot1p, ot2p); added ordinary weekday % (op, needed
for casuals at 125%), weekday evening/night hours (ev, evp, eva) and an award preset select (aw) that fills the
percentages for Retail / Hospitality / Fast Food, full-time-part-time or casual. Default base rate 28 -> 27.81 (Retail
Level 1 from 1 July 2026).

Official sources checked 11 December 2026:
- Fair Work Commission, Annual Wage Review 2025-26 decision announcement
  https://www.fwc.gov.au/documents/resources/annual-wage-review-2026-decision-announcement.pdf : award rates +4.75% from
  1 July 2026; NMW $1,004.90 a week / $26.44 an hour from 1 July 2026.
- General Retail Industry Award 2020 MA000004 (FWC consolidated, amendments to 1 Dec 2026, PR813655)
  https://library.fairwork.gov.au/award/?krn=MA000004 : cl 11.1 casual loading 25%; cl 11.2 casual min engagement 3 h;
  cl 10.9 part-time 3 consecutive h; cl 15.4-15.5 ordinary hours max 9 a day / 11 on one day; cl 16 breaks table and 12 h
  between shifts else 200%; cl 17.1 Level 1 $1,056.80/wk, $27.81/h; cl 21.2 Table 11 overtime FT/PT 150/200/200(Sun)/250(PH),
  casual 175/225/225/275; cl 22.1 Table 12 penalties FT/PT Mon-Fri after 6pm 125, Sat 125, Sun 150, PH 225; casual 150,
  150, 175, 250 (casual % include loading, % of minimum hourly rate); cl 25.1(a) shiftwork 130%.
- Hospitality Industry (General) Award 2020 MA000009 (consolidated to 1 Jul 2026)
  https://library.fairwork.gov.au/award/?krn=MA000009 : cl 11.1 casual loading 25%; Level 1 (F&B grade 1) $1,004.90/wk
  $26.44/h; Level 2 (F&B grade 2) $1,029.10 / $27.08; Introductory $978.10 / $25.74; cl 28.4 Table 13 overtime Mon-Fri
  first 2 h 150%, after 200%, midnight Fri-midnight Sun 200%, RDO 200%; cl 29.2 Table 14 Mon-Fri 7pm-midnight +$2.95/h,
  midnight-7am +$4.42/h, Sat 125/150 (casual), Sun 150/175, PH 225/250; casual column inclusive of loading.
  Schedule B casual overtime tables show 150/200/200/250% (casual loading not added on overtime).
- Fast Food Industry Award 2010 MA000003 (consolidated to 1 Dec 2026, PR813654)
  https://library.fairwork.gov.au/award/?krn=MA000003 : cl 15.1 Level 1 $1,056.80/$27.81, Level 2 $1,119.10/$29.45,
  Level 3 $1,136.40/$29.91 and $1,150.40/$30.27; cl 20.6 Table 5 overtime FT/PT 150 (first 2 h Mon-Sat)/200/200 Sun/250 PH,
  casual 175/225/225/275; cl 21 Table 6 Mon-Fri 10pm-midnight 110/135, midnight-6am 115/140, Sat 125/150,
  Sun L1 125/150, Sun L2-3 150/175, PH 225/250; casual loading 25% included.
Not reachable today: fairwork.gov.au minimum wages fact sheet (permission timeout).
Left out (not verified today): super guarantee treatment of overtime, tax withholding on penalty pay, state public holiday
lists/dates, Retail levels 2-8 rates, junior rates, enterprise agreement rules, hospitality public holiday overtime %.
"""
import sys
sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
from decimal import Decimal, ROUND_HALF_UP

P = '/au/penalty-rates-calculator.html'
CHK = '11 December 2026'


def r2(x):
    return float((Decimal(repr(x)) + Decimal('1e-9')).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP))


def aud(x):
    return ('−' if x < 0 else '') + '${:,.2f}'.format(abs(r2(x)))


# presets: op, evp, eva, sap, sup, php, ot1p, ot2p
PRE = {
    'rft': (100, 125, 0, 125, 150, 225, 150, 200),
    'rc': (125, 150, 0, 150, 175, 250, 175, 225),
    'hft': (100, 100, 2.95, 125, 150, 225, 150, 200),
    'hc': (125, 125, 2.95, 150, 175, 250, 150, 200),
    'fft': (100, 110, 0, 125, 125, 225, 150, 200),
    'fc': (125, 135, 0, 150, 150, 250, 175, 225),
}


def rt(b, p, fl=0):
    return r2(b * p / 100 + fl)


def pay(b, aw='rft', o=0, ev=0, sa=0, su=0, ph=0, ot1=0, ot2=0, **kw):
    op, evp, eva, sap, sup, php, ot1p, ot2p = PRE[aw]
    sup = kw.get('sup', sup)
    rows = [('Ordinary weekday', o, op, 0), ('Weekday evening/night', ev, evp, eva), ('Saturday', sa, sap, 0),
            ('Sunday', su, sup, 0), ('Public holiday', ph, php, 0), ('Overtime tier 1', ot1, ot1p, 0), ('Overtime tier 2', ot2, ot2p, 0)]
    t = h = 0
    out = []
    for n, hr, p, fl in rows:
        if hr > 0:
            v = rt(b, p, fl) * hr
            t += v; h += hr
            out.append((n, hr, p, v))
    return dict(t=t, h=h, rows=out, extra=t - b * h)


D = pay(27.81, 'rft', o=30, sa=8, ot1=2)
E2 = pay(27.81, 'rc', sa=8, su=6)
E3 = pay(27.08, 'hc', ev=5, sa=8, su=6)
E4a = pay(27.81, 'fc', su=6); E4b = pay(29.45, 'fc', su=6, sup=175)
E5a = pay(27.81, 'rft', ph=8); E5b = pay(27.81, 'rc', ph=8)
E6 = pay(27.81, 'rft', o=38, ot1=3, ot2=1)
E7a = pay(27.81, 'rft', o=38); E7b = pay(27.81, 'rft', o=22, sa=8, su=8)

# per-hour dollar rates table
def hr(b, p, fl=0):
    return aud(rt(b, p, fl))

rate_rows = [
    ['Weekday (ordinary)', hr(27.81, 100), hr(27.81, 125), hr(26.44, 100), hr(26.44, 125), hr(27.81, 100), hr(27.81, 125)],
    ['Weekday evening', hr(27.81, 125) + ' (after 6pm)', hr(27.81, 150), hr(26.44, 100, 2.95) + ' (7pm–midnight)', hr(26.44, 125, 2.95), hr(27.81, 110) + ' (10pm–midnight)', hr(27.81, 135)],
    ['Saturday', hr(27.81, 125), hr(27.81, 150), hr(26.44, 125), hr(26.44, 150), hr(27.81, 125), hr(27.81, 150)],
    ['Sunday', hr(27.81, 150), hr(27.81, 175), hr(26.44, 150), hr(26.44, 175), hr(27.81, 125), hr(27.81, 150)],
    ['Public holiday', hr(27.81, 225), hr(27.81, 250), hr(26.44, 225), hr(26.44, 250), hr(27.81, 225), hr(27.81, 250)],
]

pct_rows = [
    ['Weekday evening', '125% after 6pm', '150%', '100% + $2.95/h (7pm–midnight), + $4.42/h (midnight–7am)', 'same % as day (125%) + the same $ amounts', '110% (10pm–midnight), 115% (midnight–6am)', '135%, 140%'],
    ['Saturday', '125%', '150%', '125%', '150%', '125%', '150%'],
    ['Sunday', '150%', '175%', '150%', '175%', '125% Level 1, 150% Levels 2–3', '150% Level 1, 175% Levels 2–3'],
    ['Public holiday', '225%', '250%', '225%', '250%', '225%', '250%'],
    ['Overtime, first hours', '150% (first 3 h, Mon–Sat)', '175%', '150% (first 2 h, Mon–Fri)', '150% (cl. 11.4 → 28.4)', '150% (first 2 h, Mon–Sat)', '175%'],
    ['Overtime, after that', '200%', '225%', '200%', '200%', '200%', '225%'],
    ['Overtime on Sunday', '200%', '225%', '200% (Fri midnight–Sun midnight)', '200%', '200%', '225%'],
    ['Overtime on a public holiday', '250%', '275%', '–', '–', '250%', '275%'],
]

ex_rows = [
    ['Retail full-time, Level 1: 30 h weekdays, 8 h Saturday, 2 h overtime', '40', aud(D['t']), aud(D['extra'])],
    ['Retail casual, Level 1: 8 h Saturday, 6 h Sunday', '14', aud(E2['t']), aud(E2['extra'])],
    ['Hospitality casual, Level 2: 5 h Friday night, 8 h Saturday, 6 h Sunday', '19', aud(E3['t']), aud(E3['extra'])],
    ['Retail full-time, Level 1: 8 h on a public holiday', '8', aud(E5a['t']), aud(E5a['extra'])],
    ['Retail casual, Level 1: 8 h on a public holiday', '8', aud(E5b['t']), aud(E5b['extra'])],
    ['Retail full-time, Level 1: 38 h plus 4 h overtime', '42', aud(E6['t']), aud(E6['extra'])],
]

form = '''<form class="card" id="form" onsubmit="return false"><h2>Your numbers</h2><style>.money::before{content:"$"}</style><label class="f"><span>Award and type of job</span><select id="aw"><option value="rft" selected>General Retail – full-time or part-time</option><option value="rc">General Retail – casual</option><option value="hft">Hospitality – full-time or part-time</option><option value="hc">Hospitality – casual</option><option value="fft">Fast Food – full-time or part-time</option><option value="fc">Fast Food – casual (Level 1)</option><option value="cu">My own percentages</option></select><small>Picking one fills in the percentages below from the award. You can still change any of them.</small></label><label class="f"><span>Base hourly rate (award minimum, before loadings)</span><div class="money"><input id="b" inputmode="decimal" value="27.81"></div><small>Retail Level 1 and Fast Food Level 1 from 1 July 2026: $27.81. Casuals: enter the permanent rate, not the casual rate.</small></label><div class="two"><label class="f"><span>Ordinary weekday hours</span><input id="o" inputmode="decimal" value="30"></label><label class="f"><span>Weekday rate (%)</span><input id="op" inputmode="decimal" value="100"></label></div><div class="two"><label class="f"><span>Weekday evening / night hours</span><input id="ev" inputmode="decimal" value="0"></label><label class="f"><span>Evening rate (%)</span><input id="evp" inputmode="decimal" value="125"></label></div><label class="f"><span>Flat extra per evening hour ($, Hospitality only)</span><div class="money"><input id="eva" inputmode="decimal" value="0"></div></label><div class="two"><label class="f"><span>Saturday hours</span><input id="sa" inputmode="decimal" value="8"></label><label class="f"><span>Saturday rate (%)</span><input id="sap" inputmode="decimal" value="125"></label></div><div class="two"><label class="f"><span>Sunday hours</span><input id="su" inputmode="decimal" value="0"></label><label class="f"><span>Sunday rate (%)</span><input id="sup" inputmode="decimal" value="150"></label></div><div class="two"><label class="f"><span>Public holiday hours</span><input id="ph" inputmode="decimal" value="0"></label><label class="f"><span>Public holiday rate (%)</span><input id="php" inputmode="decimal" value="225"></label></div><div class="two"><label class="f"><span>Overtime hours, first tier</span><input id="ot1" inputmode="decimal" value="2"></label><label class="f"><span>First-tier overtime rate (%)</span><input id="ot1p" inputmode="decimal" value="150"></label></div><div class="two"><label class="f"><span>Overtime hours, after that</span><input id="ot2" inputmode="decimal" value="0"></label><label class="f"><span>Later overtime rate (%)</span><input id="ot2p" inputmode="decimal" value="200"></label></div></form>'''

calc = '''function calc(){const b=num('b'),pv=id=>{const e=$(id);return e&&String(e.value).trim()!==''?num(id):null},op=pv('op')==null?100:pv('op'),o1=pv('ot1p')==null?150:pv('ot1p'),o2=pv('ot2p')==null?200:pv('ot2p'),eva=num('eva');
 const r=[['Weekday',num('o'),op,0],['Weekday evening',num('ev'),num('evp'),eva],['Saturday',num('sa'),num('sap'),0],['Sunday',num('su'),num('sup'),0],['Public holiday',num('ph'),num('php'),0],['Overtime '+o1+'%',num('ot1'),o1,0],['Overtime '+o2+'%',num('ot2'),o2,0]];
 let t=0,h=0;const rows=r.filter(x=>x[1]>0).map(x=>{const rate=Math.round((b*x[2]/100+x[3])*100+1e-7)/100,v=rate*x[1];t+=v;h+=x[1];return [x[0]+' ('+x[1]+' h × '+aud2(rate)+')',aud2(v)]});
 return big('Gross pay this week',aud2(t),h+' hours · average '+aud2(h?t/h:0)+'/h')+kv(rows.concat([['Extra above the base rate (penalties, loadings, overtime)',aud2(t-b*h),'pos']]))}
const PRE={rft:[100,125,0,125,150,225,150,200],rc:[125,150,0,150,175,250,175,225],hft:[100,100,2.95,125,150,225,150,200],hc:[125,125,2.95,150,175,250,150,200],fft:[100,110,0,125,125,225,150,200],fc:[125,135,0,150,150,250,175,225]};
if($('aw'))$('aw').addEventListener('change',()=>{const p=PRE[$('aw').value];if(!p)return;['op','evp','eva','sap','sup','php','ot1p','ot2p'].forEach((k,i)=>{$(k).value=p[i]})});
'''

TB = lambda i, h, r: f'<div id="{i}">{table(h, r)}</div>'
H = lambda r: aud(r)

art = f'''
<p>From 1 July 2026 the General Retail Award pays full-time and part-time staff <b>125%</b> of the base rate on Saturdays, 150% on Sundays and 225% on public holidays; casuals get 150%, 175% and 250%. For a Level 1 retail worker on $27.81 an hour, that is {hr(27.81,125)} on a Saturday, {hr(27.81,150)} on a Sunday and {hr(27.81,225)} on a public holiday. Hospitality and Fast Food use similar weekend rates, with a few differences explained below.</p>

<h2 id="what">What a penalty rate actually is</h2>
<p>A penalty rate is a higher hourly rate for working at times most people don't: evenings, weekends and public holidays. It is written as a percentage of your base rate. 150% means one and a half times the normal rate, so $27.81 becomes {hr(27.81,150)}.</p>
<p>Penalty rates come from your <i>modern award</i> – the legal document that sets minimum pay and conditions for an industry or job. Each industry has its own award, and each one sets its own rates. The three below cover a large share of shop, café, restaurant and takeaway workers, which is why the calculator has presets for them. If you are on an enterprise agreement (a deal negotiated at your workplace), the agreement's rates apply instead.</p>
<p>Overtime is a different thing. It is paid when you work more than your ordinary hours, or outside the times your award allows for ordinary work. Overtime usually starts at 150% and climbs to 200% after two or three hours.</p>

<h2 id="rates">Penalty and overtime rates in the three big awards</h2>
<p>These are the percentages printed in the award text on the Fair Work Commission's award library, checked on {CHK}. “FT/PT” means full-time or part-time. The casual percentages already include the 25% casual loading, so never add 25% on top of them.</p>
{table(['Time worked', 'Retail FT/PT', 'Retail casual', 'Hospitality FT/PT', 'Hospitality casual', 'Fast Food FT/PT', 'Fast Food casual'], pct_rows)}
<p>Weekday ordinary hours are paid at 100% for permanent staff and 125% for casuals in all three awards. That 25% casual loading is paid in place of annual leave, sick leave and the other things permanent staff get.</p>

<h2 id="dollars">What that means in dollars per hour</h2>
<p>Here are the rates turned into dollars, using the lowest adult classification in each award from 1 July 2026: Retail Level 1 and Fast Food Level 1 at $27.81 an hour, Hospitality Level 1 (food and beverage attendant grade 1) at $26.44. Your own classification may be higher – check your payslip or the award's classification list.</p>
{TB('ex-table', ['Shift', 'Retail FT/PT', 'Retail casual', 'Hospitality FT/PT', 'Hospitality casual', 'Fast Food FT/PT', 'Fast Food casual'], rate_rows)}
<p class="note">Calculated from the award percentages. Like the Fair Work Ombudsman's pay guides, this page rounds each hourly rate to the cent before multiplying by hours.</p>

<h2 id="examples">Worked examples</h2>
<p>Each total below comes from this calculator with the award preset picked. The last column is how much more you earn than the same hours at the plain base rate.</p>
{table(['Week', 'Hours', 'Gross pay', 'Extra above base'], ex_rows)}

<h3>A full-time week in a shop</h3>
<p>Jess works full-time at a supermarket on Retail Level 1. Her roster has 30 hours across the week and 8 hours on Saturday, which makes her 38 ordinary hours. One night she stays 2 hours late, and that time is overtime. Weekdays pay 30 × $27.81 = {aud(30*27.81)}. Saturday pays 8 × {hr(27.81,125)} = {aud(8*rt(27.81,125))}. Overtime pays 2 × {hr(27.81,150)} = {aud(2*rt(27.81,150))}. Her gross pay is <b>{aud(D['t'])}</b> for the week – {aud(D['extra'])} more than if every hour were paid at base.</p>

<h3>A casual uni student who only works weekends</h3>
<p>Liam is a casual at a clothing store, Level 1. He does 8 hours on Saturday and 6 on Sunday. Saturday is 8 × {hr(27.81,150)} = {aud(8*rt(27.81,150))}, and Sunday is 6 × {hr(27.81,175)} = {aud(6*rt(27.81,175))}. Total: <b>{aud(E2['t'])}</b> for 14 hours, which averages {aud(E2['t']/14)} an hour. If he swapped the Sunday shift for a weekday one, the 6 hours would pay {aud(6*rt(27.81,125))} instead – {aud(6*rt(27.81,175)-6*rt(27.81,125))} less.</p>

<h3>A hospitality casual with a Friday night shift</h3>
<p>Mia is a casual waiter on Hospitality Level 2, base $27.08. On Friday she works 7pm to midnight. In the Hospitality Award, weekday evenings don't get a percentage – they get a flat extra amount on top: $2.95 for each hour (or part of an hour) between 7pm and midnight, and $4.42 between midnight and 7am. All 5 hours are evening hours, so they pay 5 × ({hr(27.08,125)} + $2.95) = {aud(5*rt(27.08,125,2.95))}. Saturday is 8 × {hr(27.08,150)} = {aud(8*rt(27.08,150))}. Sunday is 6 × {hr(27.08,175)} = {aud(6*rt(27.08,175))}. Total: <b>{aud(E3['t'])}</b>. If a shift starts before 7pm, enter only the hours after 7pm as evening hours and the rest as ordinary weekday hours.</p>

<h3>Fast Food: why your level matters on Sundays</h3>
<p>Fast Food is the one award here where Sunday depends on your level. A Level 1 casual on $27.81 gets 150% on a Sunday, so a 6-hour shift pays {aud(E4a['t'])}. A Level 2 casual on $29.45 gets 175%, so the same shift pays {aud(E4b['t'])} – {aud(E4b['t']-E4a['t'])} more. Which level you are depends on your duties, and the award's classification schedule spells them out – it's worth a read if you've been given extra responsibility.</p>

<h3>Working on a public holiday</h3>
<p>A full-time retail worker who does 8 hours on Christmas Day earns 8 × {hr(27.81,225)} = <b>{aud(E5a['t'])}</b>. A casual doing the same shift earns 8 × {hr(27.81,250)} = {aud(E5b['t'])}. If you are full-time and the public holiday falls on a day you would normally work, you are paid for it even if you stay home – the penalty rate is only for hours you actually work.</p>

<h3>When overtime kicks in</h3>
<p>Under the Retail Award, the first 3 hours of overtime from Monday to Saturday are at 150% and anything after that is 200%. Jess works her 38 hours and then 4 more over the week. Those 4 hours pay 3 × {hr(27.81,150)} + 1 × {hr(27.81,200)} = {aud(3*rt(27.81,150)+rt(27.81,200))}. Her week comes to <b>{aud(E6['t'])}</b>. Overtime is worked out day by day in the Retail Award, so 4 extra hours spread over four days would be 4 hours at 150%, not 3 + 1.</p>

<h2 id="compare">Same hours, different days</h2>
<p>Two full-time retail workers on $27.81 each work 38 hours. One works Monday to Friday: {aud(E7a['t'])}. The other works 22 weekday hours plus 8 on Saturday and 8 on Sunday: {aud(E7b['t'])}. That is {aud(E7b['t']-E7a['t'])} more a week for the weekend roster, or about {aud((E7b['t']-E7a['t'])*52)} over a year of 52 such weeks.</p>
<p>A small detail in that first figure: 38 × $27.81 is {aud(38*27.81)}, while the award's weekly rate is $1,056.80. The hourly rate is the weekly rate divided by 38 and rounded, so a full-time weekly wage can sit a couple of cents above the hourly sum.</p>\n<p>Swap the Saturday and Sunday for a public holiday and the gap grows fast. Eight hours on a public holiday instead of a weekday adds {aud(8*rt(27.81,225)-8*27.81)} for a permanent retail worker on Level 1.</p>

<h2 id="casual-or-not">Casual loading vs penalty rates: do they stack?</h2>
<p>Not in the way many people think. In all three awards, the casual column already includes the loading. A Retail casual on Saturday gets 150% of the base rate – that is the 125% Saturday rate plus the 25% loading, worked out on the same base. It is not 125% of the casual rate (which would be {hr(rt(27.81,125),125)}) and not 125% + 150%.</p>
<p>Overtime is where Hospitality looks different. The Retail and Fast Food awards list separate casual overtime rates that already include the loading (175% and 225%). The Hospitality Award has no separate casual column: clause 11.4 sends casuals to the same overtime table as everyone else (clause 28.4: 150% for the first 2 hours Monday to Friday, then 200%), and the calculator's Hospitality casual preset uses those figures. The award text doesn't spell out how the 25% loading interacts with that table, so if your casual overtime is a big part of your pay, ask the Fair Work Ombudsman to confirm it for your situation.</p>
<p>So when you use the calculator as a casual, enter the permanent base rate ($27.81, not $34.76) and pick the casual preset. The weekday rate then shows 125%.</p>

<h2 id="rules">Rules that change your pay</h2>
<ul>
<li><b>Evening work in Retail.</b> Ordinary hours after 6pm Monday to Friday pay 125% (casuals 150%). If you are employed specifically as a shiftworker, a separate shift rate of 130% applies instead.</li>
<li><b>Minimum shift.</b> Retail casuals must be paid for at least 3 hours each time they are called in. Part-timers get at least 3 consecutive hours. A full-time secondary school student can be engaged for 1.5 hours in some situations.</li>
<li><b>Break between shifts.</b> Retail staff must get 12 hours off between shifts. Hours worked before that 12-hour break ends are paid at 200%.</li>
<li><b>Daily limits.</b> In Retail, ordinary hours are capped at 9 a day, or 11 hours on one day a week. Time beyond that counts as overtime.</li>
<li><b>Breaks.</b> A Retail shift of 4 to 5 hours gets one paid 10-minute rest break. More than 5 hours adds an unpaid meal break of 30 to 60 minutes, and you can't be made to work more than 5 hours without one.</li>
</ul>
<p>Each award has its own version of these rules, so treat this list as Retail-specific unless your award says the same.</p>

<h2 id="check">How to check your payslip</h2>
<p>Your payslip should show the hours paid at each rate. Look for a separate line for Saturday, Sunday or public holiday hours. If everything is lumped together at one rate, ask your employer which rate was used and why.</p>
<p>Some employers pay a flat higher rate “to cover penalties”. That is allowed only if, over a normal roster, you end up no worse off than under the award. The easy test: put a typical week into this calculator and compare it with what the flat rate pays. If the calculator is higher week after week, you may be underpaid. The Fair Work Ombudsman's Pay and Conditions Tool gives the exact dollar rates for your award and level, and the Ombudsman can help if you think you've been underpaid.</p>
<p>One honest tip: keep your own record of start and finish times, for example in your phone calendar. Disputes about underpayment are much easier when you have dates and hours written down.</p>

<h2 id="wage-review">How the 2026 wage rise changed these rates</h2>
<p>The Fair Work Commission's Annual Wage Review 2025-26 raised modern award rates by <b>4.75%</b> from 1 July 2026. The national minimum wage became $1,004.90 a week, or $26.44 an hour. Penalty percentages did not change – but because they are percentages of the base rate, every weekend and public holiday dollar rate went up by the same amount. Retail Level 1 is now $1,056.80 a week ($27.81 an hour), so its Sunday rate is {hr(27.81,150)}.</p>
<p>The next review normally takes effect on 1 July each year. When it does, put the new base rate into the calculator; the percentages stay the same unless the award itself is changed.</p>
'''

FAQ = [
    ('What is the Sunday penalty rate in retail in 2026?', f'150% for full-time and part-time staff and 175% for casuals under the General Retail Award. On the Level 1 rate of $27.81 that is {hr(27.81,150)} and {hr(27.81,175)} an hour.'),
    ('How much do you get paid on a public holiday in Australia?', f'Under the Retail, Hospitality and Fast Food awards: 225% for full-time and part-time staff and 250% for casuals. For Retail Level 1 that is {hr(27.81,225)} or {hr(27.81,250)} an hour. Other awards and enterprise agreements can differ.'),
    ('Is Saturday time and a half?', 'Not for permanent staff in these awards. Retail, Hospitality and Fast Food pay 125% on Saturdays for full-time and part-time workers. Casuals get 150%, which is time and a half of the base rate.'),
    ('Do casuals get the 25% loading on top of penalty rates?', 'No. The casual percentages in these awards already include the loading. A retail casual gets 150% of the base rate on Saturday, not 125% of the casual rate.'),
    ('When do I get overtime instead of penalty rates?', 'Overtime applies to hours beyond your ordinary hours or outside the span your award allows. Penalty rates apply to ordinary hours worked at certain times. You get one or the other for an hour, not both.'),
    ('What are the overtime rates in the Retail Award?', 'Full-time and part-time: 150% for the first 3 hours Monday to Saturday, then 200%; 200% on Sundays; 250% on public holidays. Casuals: 175%, 225%, 225% and 275%.'),
    ('What is the evening penalty in hospitality?', 'Hospitality uses flat amounts instead of a percentage: an extra $2.95 an hour from 7pm to midnight and $4.42 an hour from midnight to 7am, Monday to Friday, on top of the normal rate.'),
    ('Why does my Fast Food Sunday rate differ from my co-worker’s?', 'The Fast Food Award pays Level 1 staff 125% on Sundays (casuals 150%) but Levels 2 and 3 get 150% (casuals 175%).'),
    ('What is the minimum wage in Australia from 1 July 2026?', '$26.44 an hour, or $1,004.90 for a 38-hour week, set by the Fair Work Commission’s Annual Wage Review 2025-26. Award rates rose by 4.75% on the same date.'),
    ('Can my employer pay a flat rate instead of penalty rates?', 'Only if the arrangement leaves you no worse off than the award over your usual roster. Compare a normal week in this calculator with your flat rate to check.'),
]

art += '<h2 id="faq" style="margin-top:22px">Frequently asked questions</h2>' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + f'''
<p class="note">Sources (checked {CHK}): <a href="https://library.fairwork.gov.au/award/?krn=MA000004" rel="nofollow">Fair Work Commission – General Retail Industry Award 2020 (clauses 10, 11, 15–17, 21, 22, 25)</a>; <a href="https://library.fairwork.gov.au/award/?krn=MA000009" rel="nofollow">Fair Work Commission – Hospitality Industry (General) Award 2020 (clauses 11, 18, 28, 29, Schedule B)</a>; <a href="https://library.fairwork.gov.au/award/?krn=MA000003" rel="nofollow">Fair Work Commission – Fast Food Industry Award 2010 (clauses 11, 15, 20, 21)</a>; <a href="https://www.fwc.gov.au/documents/resources/annual-wage-review-2026-decision-announcement.pdf" rel="nofollow">Fair Work Commission – Annual Wage Review 2025-26 decision announcement</a>; <a href="https://www.fairwork.gov.au/pay-and-wages/minimum-wages/pay-guides" rel="nofollow">Fair Work Ombudsman – Pay guides</a>. Examples calculated with this page’s formula. General information only; your award level, enterprise agreement or contract may give different rates.</p>'''

TITLE = 'Penalty Rates Calculator Australia 2026 – Weekend & Public Holiday'
DESC = 'Work out weekend, public holiday, evening and overtime pay under the Retail, Hospitality and Fast Food awards. Rates from 1 July 2026, casual and permanent.'

out = build(P, TITLE, DESC, art, FAQ, form=form)
_h = open(out, encoding='utf-8').read()
_i = _h.index('function calc(){'); _j = _h.index('\nconst run=', _i)
_h = _h[:_i] + calc + _h[_j:]
open(out, 'w', encoding='utf-8').write(_h)
add_top(out, [('By', 'Hong Life Calculators'), ('Checked', CHK), ('Sources', 'Fair Work Commission, Fair Work Ombudsman')],
        [('what', 'What a penalty rate is'), ('rates', 'Rates in three awards'), ('dollars', 'Dollars per hour'), ('examples', 'Worked examples'),
         ('compare', 'Same hours, different days'), ('casual-or-not', 'Casual loading'), ('rules', 'Rules that change pay'),
         ('check', 'Checking your payslip'), ('wage-review', '2026 wage rise'), ('faq', 'FAQ')], views=('#ex-table', 'en'))
print(out)
for k, v in [('D', D), ('E2', E2), ('E3', E3), ('E4a', E4a), ('E4b', E4b), ('E5a', E5a), ('E5b', E5b), ('E6', E6), ('E7a', E7a), ('E7b', E7b)]:
    print(k, aud(v['t']), aud(v['extra']))
