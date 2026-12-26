"""/us/benefits/child-tax-credit-guide.html (2026-12-18) — US English, $1,234.

Original calculator (2026 only): credit = $2,200 x children - $50 per $1,000 (or part) of MAGI over $200,000/$400,000,
"refundable" shown as min(credit, $1,700 x children) — it ignored the 15%-of-earnings-over-$2,500 limit and the income
tax the credit first wipes out, so a parent earning $18,000 with 2 kids saw "$3,400 refundable" (correct: $2,325).
Calculator extended (input ids k, i, m kept; m option values 200000/400000 kept, status read from data-s):
  - new #y tax year 2026 / 2027, #o other dependents ($500), #e earned income (blank = MAGI),
    #t income tax before credits (blank = estimate from the year's standard deduction and brackets).
  - Follows 2025/2026 Schedule 8812 lines 4-20, 27: line 12 credit after phase-out, line 14 = smaller of line 12 and
    tax (Credit Limit Worksheet A, simplified), line 16a = 12 - 14, 16b = children x refundable cap, line 27 =
    smaller of 16a/16b and 15% x (earned income - $2,500). Part II-B (3+ children, Social Security taxes) not modelled.
  Defaults 2 kids / head of household / $90,000 / 2026 -> credit $4,400, all used against $7,548 estimated tax.
Shared code: none. /us/us.js (paycheck) uses ctc:2200 and 2026 phase-outs; /us/child-tax-credit-calculator.html
(build/pages/us_ctc.py) uses 2200/1700/500 + 2026 brackets. No /us/ page or JS found with $2,000, $3,600 or $1,600
CTC values (grep of /tmp/hl_orig/us and overlay/us), so no patch script.

Checked 2026-12-18 (WebFetch/WebSearch on official sources):
- IRS Rev. Proc. 2025-32 (IRB 2025-45) sec. 4.05: 2026 CTC max $2,200, refundable amount $1,700; sec. 4.01 2026
  brackets (single 12,400/50,400/105,700/201,775/256,225/640,600; HOH 17,700/67,450/105,700/201,750/256,200/640,600;
  MFJ 24,800/100,800/211,400/403,550/512,450/768,700); standard deduction $16,100 / $32,200 / $24,150.
- IRS IR-2026-133 (Nov. 5, 2026) and Rev. Proc. 2026-35 sec. 3.05: 2027 CTC $2,300, refundable $1,800 (both +$100);
  2027 brackets (single 12,800/52,025/109,125/208,325/264,550/661,375; HOH 18,250/69,650/109,100/208,300/264,550/
  661,350; MFJ 25,600/104,050/218,250/416,650/529,100/793,650; MFS top 396,825); std deduction $16,600/$33,200/$24,925.
- 26 U.S.C. 24 (uscode.house.gov, as amended by P.L. 119-21, July 4, 2025, effective tax years after Dec. 31, 2024):
  (h)(2) $2,200, (h)(3) $400,000 joint / $200,000 other, (h)(4) $500 other dependents, (h)(5) $1,400 refundable
  indexed, (h)(6) $2,500 earned income floor, (h)(7) SSN of child and taxpayer (one spouse on joint return),
  (i) indexing, rounded down to $100; (b) $50 per $1,000 or fraction; (c) under 17.
- IRS Instructions for Schedule 8812 (2025): $2,200, ACTC $1,700, taxpayer SSN from tax year 2025, joint: one spouse
  SSN, other SSN or ITIN; child SSN valid for employment issued before due date incl. extensions; under 17 at end of
  2025; Puerto Rico residents may claim ACTC with one child; ITIN/ATIN dependents for ODC.
- 2025 Schedule 8812 form lines 1-27 (rounding up to next $1,000, x 5%; 16a/16b/17; 18a-20; 21-27).
- 2026 Schedule 8812 (created 8/18/26) and 2026 draft instructions (Aug 18, 2026): $2,200, $1,700, $2,500, 15%,
  under 17 at end of 2026, $400,000 / $200,000.
- 2026 Form W-4 Step 3: children under 17 x $2,200, other dependents x $500, income $200,000 / $400,000;
  2027 Form W-4 draft (created 12/9/26): x $2,300.
- IRS Pub. 501: child born or died during the year treated as lived with you more than half the year; custodial
  parent / Form 8332 release lets noncustodial parent claim the CTC; tie-breaker longer residence, then higher AGI.
- IRS IR (Jan. 8, 2026): 2026 filing season opened Jan. 26, 2026, deadline April 15, 2026 (2025 returns).
  IRS newsroom (families and education tools): early EITC/ACTC filers could expect refunds by March 2, 2026;
  check Where's My Refund by Feb. 21, 2026. IRS IR-2026-149 (Dec. 7, 2026): 2027 filing season start not yet stated.
- IRS Pub. 509 (2027): April 15, 2027 deadline for 2026 Form 1040.
- IRS Pub. 5534: 2021 credit $3,600 (age 5 or under) / $3,000 (6-17), advance payments July 15 - Dec. 15, 2021 only.
Not reachable today (permission timeout): irs.gov/credits-deductions/individuals/child-tax-credit and the IRS
"When to expect your refund (EITC/ACTC)" page; facts taken from the other sources above instead.
Left out: state child credits (not verified), 2027 filing-season opening date and 2027 PATH refund date (not yet
announced), Part II-B 3+ children formula details beyond what the form shows.
"""
import sys, math
sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/us/benefits/child-tax-credit-guide.html'
CHK = 'December 18, 2026'
SUMMARY = ('For tax year 2026 (the return you file in early 2027) the child tax credit is $2,200 per child under 17, and up to '
           '$1,700 of it per child can come back as a refund if you earned more than $2,500. It shrinks by $50 for every $1,000 '
           'of income over $200,000 ($400,000 married filing jointly). For 2027 the IRS has raised it to $2,300, with $1,800 refundable.')

Y = {2026: dict(c=2200, r=1700, std={'s': 16100, 'h': 24150, 'j': 32200, 'f': 16100},
                br={'s': [12400, 50400, 105700, 201775, 256225, 640600], 'h': [17700, 67450, 105700, 201750, 256200, 640600],
                    'j': [24800, 100800, 211400, 403550, 512450, 768700], 'f': [12400, 50400, 105700, 201775, 256225, 384350]}),
     2027: dict(c=2300, r=1800, std={'s': 16600, 'h': 24925, 'j': 33200, 'f': 16600},
                br={'s': [12800, 52025, 109125, 208325, 264550, 661375], 'h': [18250, 69650, 109100, 208300, 264550, 661350],
                    'j': [25600, 104050, 218250, 416650, 529100, 793650], 'f': [12800, 52025, 109125, 208325, 264550, 396825]})}
RT = [.10, .12, .22, .24, .32, .35, .37]


def tax(ti, b):
    t = 0; lo = 0
    for i in range(7):
        hi = b[i] if i < 6 else 1e18
        if ti > lo: t += (min(ti, hi) - lo) * RT[i]
        lo = hi
    return t


def ctc(st, k, o, agi, e=None, yr=2026, tx=None):
    y = Y[yr]; e = agi if e is None else e
    full = y['c'] * k + 500 * o
    th = 400000 if st == 'j' else 200000
    red = math.ceil(max(0, agi - th) / 1000) * 50
    cr = max(0, full - red)
    if tx is None: tx = tax(max(0, agi - y['std'][st]), y['br'][st])
    used = min(cr, tx)
    l17 = min(cr - used, y['r'] * k)
    l20 = .15 * max(0, e - 2500)
    ref = min(l17, l20)
    return dict(full=full, red=red, cr=cr, tax=tx, used=used, ref=ref, tot=used + ref, l20=l20)


u = lambda x: f"${x:,.0f}"
LAB = {'s': 'Single', 'h': 'Head of household', 'j': 'Married filing jointly', 'f': 'Married filing separately'}

# worked examples (2026 unless noted)
EX = [('h', 1, 0, 30000, 2026), ('h', 2, 0, 18000, 2026), ('j', 2, 0, 85000, 2026), ('j', 3, 0, 45000, 2026),
      ('h', 1, 1, 60000, 2026), ('j', 2, 0, 430000, 2026), ('h', 2, 0, 0, 2026), ('j', 2, 0, 85000, 2027)]
R = {}
rows = []
for st, k, o, a, yr in EX:
    d = ctc(st, k, o, a, yr=yr); R[(st, k, o, a, yr)] = d
    rows.append([str(yr), LAB[st], f'{k}' + (f' + {o} other' if o else ''), u(a), u(d['tax']), u(d['cr']), u(d['used']), u(d['ref']), u(d['tot'])])
D = ctc('h', 2, 0, 90000)  # calculator defaults
A = R[('h', 1, 0, 30000, 2026)]; B = R[('h', 2, 0, 18000, 2026)]; C = R[('j', 2, 0, 85000, 2026)]
Dd = R[('j', 3, 0, 45000, 2026)]; E = R[('h', 1, 1, 60000, 2026)]; F = R[('j', 2, 0, 430000, 2026)]; H = R[('j', 2, 0, 85000, 2027)]

# earnings needed for the full refundable part, by number of children
need = [[str(n), u(2200 * n), u(1700 * n), u(math.ceil(2500 + 1700 * n / .15)), u(2300 * n), u(1800 * n)] for n in range(1, 6)]
# where the credit reaches zero
zero = [[str(n), u(200000 + (2200 * n // 50 - 1) * 1000), u(400000 + (2200 * n // 50 - 1) * 1000)] for n in range(1, 5)]

form = ('<form class="card" id="form" onsubmit="return false"><h2>Check your numbers</h2><style>.money::before{content:"$"}</style>'
        '<label class="f"><span>Tax year</span><select id="y"><option value="2026" selected>2026 (filed in 2027)</option><option value="2027">2027 (filed in 2028)</option></select></label>'
        '<label class="f"><span>Filing status</span><select id="m"><option value="200000" data-s="h" selected>Head of household</option><option value="200000" data-s="s">Single</option><option value="400000" data-s="j">Married filing jointly</option><option value="200000" data-s="f">Married filing separately</option></select></label>'
        '<label class="f"><span>Children under 17 with SSNs</span><input id="k" inputmode="decimal" value="2"><small>Age on December 31. A baby born that year counts.</small></label>'
        '<label class="f"><span>Other dependents</span><input id="o" inputmode="decimal" value="0"><small>For example a 17- or 18-year-old, a college student or a parent you support ($500 each).</small></label>'
        '<label class="f"><span>Modified AGI</span><div class="money"><input id="i" inputmode="decimal" value="90,000"></div><small>Usually Form 1040 line 11 (adjusted gross income).</small></label>'
        '<label class="f"><span>Earned income (leave blank = same as AGI)</span><div class="money"><input id="e" inputmode="decimal" value="" placeholder="same as AGI"></div><small>Wages and self-employment profit. Not unemployment, Social Security or child support.</small></label>'
        '<label class="f"><span>Income tax before credits (optional)</span><div class="money"><input id="t" inputmode="decimal" value="" placeholder="estimate for me"></div><small>Form 1040 line 18. Blank: estimated with the standard deduction and that year&rsquo;s brackets.</small></label>'
        '</form>')

calc = r'''function calc(){const Y={'2026':{c:2200,r:1700,std:{s:16100,h:24150,j:32200,f:16100},br:{s:[12400,50400,105700,201775,256225,640600],h:[17700,67450,105700,201750,256200,640600],j:[24800,100800,211400,403550,512450,768700],f:[12400,50400,105700,201775,256225,384350]}},
 '2027':{c:2300,r:1800,std:{s:16600,h:24925,j:33200,f:16600},br:{s:[12800,52025,109125,208325,264550,661375],h:[18250,69650,109100,208300,264550,661350],j:[25600,104050,218250,416650,529100,793650],f:[12800,52025,109125,208325,264550,396825]}}};
 const RT=[.10,.12,.22,.24,.32,.35,.37],yr=$('y')?$('y').value:'2026',y=Y[yr]||Y['2026'],sel=$('m'),op=sel.options[sel.selectedIndex],st=(op&&op.dataset.s)||(sel.value==='400000'?'j':'s');
 const k=Math.max(0,Math.round(num('k'))),o=Math.max(0,Math.round(num('o'))),agi=Math.max(0,num('i')),blank=id=>!$(id)||String($(id).value).trim()==='';
 const e=blank('e')?agi:Math.max(0,num('e'));
 const tx=b=>{let t=0,lo=0;for(let j=0;j<7;j++){const hi=j<6?b[j]:Infinity;if(ti>lo)t+=(Math.min(ti,hi)-lo)*RT[j];lo=hi}return t},ti=Math.max(0,agi-y.std[st]);
 const est=blank('t'),tax=est?tx(y.br[st]):Math.max(0,num('t'));
 const full=y.c*k+500*o,th=st==='j'?400000:200000,red=Math.ceil(Math.max(0,agi-th)/1000)*50,cr=Math.max(0,full-red);
 const used=Math.min(cr,tax),l17=Math.min(cr-used,y.r*k),l20=.15*Math.max(0,e-2500),ref=Math.min(l17,l20),tot=used+ref;
 let lim='';if(k&&cr>used){lim=ref<l17?'Your refund is held to 15% of earned income over $2,500 ('+usd(l20)+').':(l17<cr-used?'Your refund is held to '+usd(y.r)+' per child; the rest of the credit is lost.':'')}
 return big('Child tax credit '+yr,usd(tot),usd(used)+' cuts your tax · '+usd(ref)+' refundable')+kv([
 ['Credit before income limit',usd(full)+' ('+k+' × '+usd(y.c)+(o?' + '+o+' × $500':'')+')'],
 ['Phase-out ('+usd(th)+' limit)',red?'−'+usd(Math.min(red,full)):'none'],
 ['Credit after phase-out',usd(cr)],
 ['Income tax before credits',usd(tax)+(est?' (estimated)':'')],
 ['Used against your tax (1040 line 19)',usd(used)],
 ['Refundable ACTC (1040 line 28)',usd(ref)],
 ['Total benefit',usd(tot),'t']])+(lim?'<p class="note">'+lim+(k>=3?' With 3 or more children, Part II-B of Schedule 8812 may allow more if you paid a lot of Social Security tax.':'')+'</p>':'')}
'''

FIG = table(['Item', 'Tax year 2025', 'Tax year 2026', 'Tax year 2027'], [
    ['Credit per child under 17', '$2,200', '$2,200', '$2,300'],
    ['Refundable part (ACTC) per child', 'up to $1,700', 'up to $1,700', 'up to $1,800'],
    ['Refund formula', '15% of earned income over $2,500', '15% of earned income over $2,500', '15% of earned income over $2,500'],
    ['Credit for other dependents', '$500', '$500', '$500'],
    ['Phase-out starts (MAGI)', '$200,000 / $400,000 joint', '$200,000 / $400,000 joint', '$200,000 / $400,000 joint'],
    ['Phase-out speed', '$50 per $1,000 or part', '$50 per $1,000 or part', '$50 per $1,000 or part'],
    ['Child&rsquo;s age', 'under 17 on Dec 31, 2025', 'under 17 on Dec 31, 2026', 'under 17 on Dec 31, 2027'],
    ['Return due', 'April 15, 2026', 'April 15, 2027', 'April 2028'],
])

FAQ = [
    ("How much is the child tax credit for 2026?",
     "$2,200 per qualifying child under 17. Up to $1,700 of that per child is refundable, so you can get it back even when you owe no income tax, as long as you earned more than $2,500. Each other dependent adds $500, which is not refundable."),
    ("Is the child tax credit going up in 2027?",
     "Yes, by $100. The IRS set the 2027 credit at $2,300 per child and the refundable part at $1,800 (Rev. Proc. 2026-35). The income limits stay at $200,000 and $400,000 because they are not indexed."),
    ("How much child tax credit for 3 kids in 2026?",
     "Up to $6,600 ($2,200 × 3). If your tax is low, at most $5,100 of it can be refunded ($1,700 × 3), and to reach that through the 15% rule you need about $36,500 of earned income. Parents of 3 or more can also use the Social Security tax method in Part II-B of Schedule 8812."),
    ("Can I get the child tax credit with no income?",
     "Not the refundable part. It is 15% of earned income above $2,500, so with zero earnings it is $0, and with no income there is no tax for the rest of the credit to reduce. Wages or self-employment profit of a few thousand dollars already changes that: $10,000 of earnings gives up to $1,125."),
    ("Do I get the child tax credit for a 17-year-old?",
     "No. The child must be under 17 on December 31. A 17- or 18-year-old, or a college student who is still your dependent, can bring the $500 credit for other dependents instead."),
    ("Why is my child tax credit only $500?",
     "Usually because the child turned 17 during the year, or the child’s Social Security number was missing or not valid for work. In both cases the child moves to the $500 credit for other dependents, if they qualify as your dependent."),
    ("Can I claim the child tax credit if I have an ITIN?",
     "Since tax year 2025 the person claiming needs a valid SSN. On a joint return one spouse with an SSN is enough; the other may have an ITIN. The child must have an SSN valid for work. A child with an ITIN or ATIN can count only for the $500 credit."),
    ("Can I get the child tax credit if married filing separately?",
     "Yes. The phase-out starts at $200,000 for a separate return, the same as for single filers. Only one parent can claim each child, and you need your own valid SSN."),
    ("Do I get the full credit if my baby is born in December?",
     "Yes. A child born during the year counts as having lived with you for more than half the year, so a baby born on December 31, 2026 brings the full $2,200 on your 2026 return, once the baby has an SSN issued before your return’s due date."),
    ("Is there a monthly child tax credit payment in 2026?",
     "No. Monthly advance payments existed only for 2021 (July 15 to December 15, 2021). Today the whole credit comes with your tax return: as lower tax, and as a refund for the refundable part."),
]

ART = f'''<h2 id="glance">Child tax credit 2025, 2026 and 2027 at a glance</h2>
<p>The One Big Beautiful Bill Act (Public Law 119-21, signed July 4, 2025) raised the credit from $2,000 to <b>$2,200</b> starting with tax year 2025 and made it permanent. It also ties the amount to inflation from 2026 on, rounded down to a multiple of $100. For 2026 the rounding left it at $2,200. For 2027 inflation was enough for the next step: <b>$2,300</b>. The IRS published both amounts in its yearly inflation notices.</p>
{FIG}
<p>A <b>tax credit</b> is subtracted from the tax you owe, dollar for dollar. That makes it worth more than a deduction, which only lowers the income your tax is figured on. The part that can be paid out to you even when your tax is zero is called the <b>additional child tax credit</b> (ACTC). The IRS calls the part that only lowers tax &ldquo;nonrefundable.&rdquo;</p>

<h2 id="kids">How much per child: 1, 2, 3, 4 or 5 kids</h2>
<p>The full amount is simple multiplication. The refundable part is where people get surprised. It is capped per child, and it also grows only with your paycheck: 15 cents for every dollar you earn above $2,500. The third column shows how much you must earn before the 15% rule stops holding you back.</p>
<div id="kidtable">{table(['Children', 'Max credit 2026', 'Max refundable 2026', 'Earnings needed for full 2026 refund', 'Max credit 2027', 'Max refundable 2027'], need)}</div>
<p>Families earning more than those amounts are usually fine: either the refund cap or their own tax bill decides. Families earning less get part of the credit, and that part rises every time income goes up. That is why a second job or extra hours late in the year can raise the refund.</p>

<h2 id="calc">How the IRS figures it (Schedule 8812)</h2>
<p>Take a head-of-household parent with one child and <b>$30,000</b> in wages for 2026. After the $24,150 standard deduction, taxable income is $5,850, and 10% of that is {u(A['tax'])} of income tax. The $2,200 credit wipes that out. That leaves {u(A['cr'] - A['used'])} unused. The refund cap is $1,700, and 15% of ($30,000 &minus; $2,500) is $4,125, so neither cap gets in the way: {u(A['ref'])} is refunded. Total help: <b>{u(A['tot'])}</b>.</p>
<p>The form follows the same order:</p>
<ol>
<li>Count children under 17 with an SSN (line 4) and multiply by $2,200. Add $500 per other dependent (lines 6&ndash;8).</li>
<li>Subtract the income limit: $400,000 if married filing jointly, $200,000 for everyone else. Round what is left up to the next $1,000 and take 5% of it (lines 9&ndash;11). That is the same as $50 per $1,000.</li>
<li>The credit after that cut (line 12) first reduces your income tax (line 14, which goes to Form 1040 line 19).</li>
<li>What is left can be refunded, but only up to $1,700 per child (line 16b) and only up to 15% of earned income over $2,500 (line 20). The smaller number is your ACTC (line 27, Form 1040 line 28).</li>
</ol>
<p><b>MAGI</b> (modified adjusted gross income) is your AGI from Form 1040 plus a few rare additions, such as income excluded because you live in Puerto Rico or abroad. For most families it is simply line 11 of Form 1040. Money you put into a traditional 401(k) never shows up in AGI, so it pulls MAGI down.</p>

<h2 id="examples">Worked examples for 2026</h2>
<div id="ex-table">{table(['Year', 'Filing status', 'Children', 'Income (all earned)', 'Tax before credits', 'Credit after phase-out', 'Used against tax', 'Refundable ACTC', 'Total'], rows)}</div>
<p class="note">Figured with this page&rsquo;s calculator: standard deduction, that year&rsquo;s brackets, no other credits, all income from work.</p>
<p><b>Two kids, $18,000, head of household.</b> There is no income tax to cut, so everything depends on the refund rules. The cap would be $3,400, but 15% of $15,500 is only <b>{u(B['ref'])}</b>. Each extra $1,000 earned adds $150 until the cap is reached at about $25,167.</p>
<p><b>Married, two kids, $85,000.</b> Tax before credits is {u(C['tax'])}, more than the {u(C['cr'])} credit, so the whole credit goes to lower tax and nothing is &ldquo;refunded&rdquo; as ACTC. Your refund may still be bigger because of it, since your employer withheld tax as if you would owe more (unless you claimed the children on your W-4).</p>
<p><b>Married, three kids, $45,000.</b> Tax is only {u(Dd['tax'])}. The rest, {u(Dd['cr'] - Dd['used'])}, runs into the refund cap of $5,100 and the 15% rule ($6,375), so the refund is {u(Dd['ref'])} and {u(Dd['cr'] - Dd['used'] - Dd['ref'])} of the credit is lost.</p>
<p><b>One child plus a 17-year-old, $60,000.</b> The credit is $2,200 + $500 = $2,700, and tax of {u(E['tax'])} absorbs all of it.</p>
<p><b>Married, two kids, $430,000.</b> That is $30,000 over the line, so the credit drops by $1,500 to <b>{u(F['cr'])}</b>. At this income the tax is far higher, so all of it is used.</p>
<p><b>The same married family with $85,000 in 2027:</b> two times $2,300 is <b>{u(H['cr'])}</b>, $200 more than for 2026.</p>

<h2 id="limits">Income limit and phase-out</h2>
<p>There is no lower income limit for the nonrefundable part, and the upper limit is high. Above $200,000 of MAGI (single, head of household, married filing separately) or $400,000 (married filing jointly) the credit shrinks by $50 for every $1,000, and any part of $1,000 counts as a full one. So $200,001 already costs $50. The table shows the MAGI above which the 2026 credit is gone (other dependents not counted).</p>
{table(['Children', 'Credit is $0 above (single / HoH / separate)', 'Credit is $0 above (married jointly)'], zero)}
<p>These limits are written into the law as fixed dollar amounts and were not raised for inflation, unlike the $2,200. If you are close to the line, a 401(k) or HSA contribution lowers MAGI and can bring part of the credit back.</p>

<h2 id="who">Who counts as a qualifying child</h2>
<p>The child must be your dependent and pass the usual tests for a qualifying child: son, daughter, stepchild, foster child, brother, sister, or a descendant of one of them (a grandchild, niece or nephew); lived with you for more than half the year; did not pay more than half of their own support; and does not file a joint return. On top of that, the child tax credit adds two rules: <b>under 17</b> on December 31, and a Social Security number valid for work, issued before your return is due (extensions included).</p>
<p>A baby born at any time during the year counts as having lived with you more than half the year. A child of divorced or separated parents belongs to the parent the child lived with longer. That custodial parent can sign Form 8332 to let the other parent claim the child tax credit. If both parents claim the same child, the IRS gives the child to the parent with whom the child lived longer, and if time was equal, to the parent with the higher AGI.</p>
<p>The child&rsquo;s age is the rule people trip over most. A child born in November 2009 turns 17 in November 2026 and no longer counts for 2026, even though they were 16 for most of the year. They are not lost entirely: a 17-year-old dependent still brings $500.</p>

<h2 id="ssn">SSN and ITIN rules since 2025</h2>
<p>From tax year 2025 the law also asks for the parent&rsquo;s number. You must have a valid SSN to claim the child tax credit or the ACTC. On a joint return, one spouse with an SSN is enough, and the other spouse can have an SSN or an ITIN (individual taxpayer identification number, issued by the IRS to people who cannot get an SSN). The child must always have an SSN valid for employment. A child who has an ITIN or ATIN (adoption taxpayer identification number) can only count for the $500 credit for other dependents.</p>
<p>Bona fide residents of Puerto Rico can claim the refundable ACTC even with one child.</p>

<h2 id="when">When you get the money</h2>
<p>There are no checks in the mail and no monthly deposits for 2026. The credit comes with your Form 1040, and the deadline for tax year 2026 is <b>April 15, 2027</b>. If you claim the ACTC or the earned income tax credit, the PATH Act of 2015 bars the IRS from paying any of your refund before mid-February, not just the credit part. In the 2026 season the IRS said most early filers with these credits could expect their money by March 2, 2026, if they e-filed with direct deposit and nothing needed review. As of December 18, 2026, the IRS has not yet announced the opening day or the refund date for the 2027 season.</p>
<p>If you would rather get the credit through your paycheck, claim your children on Form W-4, Step 3: the 2026 form multiplies children under 17 by $2,200, and the 2027 draft by $2,300. Your employer then withholds less tax each payday instead of you getting it back in spring.</p>

<h2 id="history">Why it is smaller than in 2021</h2>
<p>For 2021 only, the American Rescue Plan raised the credit to $3,600 for children 5 and under and $3,000 for ages 6 to 17, and paid half of it in monthly advance payments from July to December 2021. That expansion ended after 2021. The credit went back to $2,000 for 2022 through 2024, and since 2025 it is $2,200. If someone tells you about $300 monthly checks, that is the 2021 program.</p>
<p>The credit is federal, so the $2,200 is the same whether you live in California, Texas, Florida or Tennessee. Some states run their own child credits on the state return; check your state tax agency for those.</p>

<h2 id="mistakes">Mistakes that shrink the credit</h2>
<ul>
<li>Typing a child&rsquo;s name or SSN differently from the Social Security card. The IRS matches both.</li>
<li>Counting gross pay as MAGI. Pre-tax 401(k), health insurance and HSA money is already out of AGI.</li>
<li>Expecting $2,200 per child in cash when you owe little tax. At most $1,700 per child can be refunded for 2026.</li>
<li>Both separated parents claiming the same child. The IRS then applies the tie-breaker, and one parent ends up repaying.</li>
<li>Forgetting Schedule 8812. Tax software fills it in, but on paper you must attach it to Form 1040.</li>
</ul>

<h2 id="faq" style="margin-top:22px">Child tax credit FAQ</h2>''' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + '''
<p class="note">Sources (checked December 18, 2026): <a href="https://www.irs.gov/irb/2025-45_IRB" rel="nofollow">IRS Rev. Proc. 2025-32 (2026 amounts)</a>; <a href="https://www.irs.gov/pub/irs-drop/rp-26-35.pdf" rel="nofollow">IRS Rev. Proc. 2026-35 (2027 amounts)</a>; <a href="https://www.irs.gov/newsroom/irs-releases-tax-inflation-adjustments-for-tax-year-2027-taxpayers-continue-to-benefit-from-the-working-families-tax-cuts" rel="nofollow">IRS IR-2026-133</a>; <a href="https://uscode.house.gov/us/usc/t26/s24/" rel="nofollow">26 U.S.C. §24 as amended by P.L. 119-21</a>; <a href="https://www.irs.gov/instructions/i1040s8" rel="nofollow">IRS Instructions for Schedule 8812 (2025)</a>; <a href="https://www.irs.gov/pub/irs-pdf/f1040s8.pdf" rel="nofollow">2026 Schedule 8812</a>; <a href="https://www.irs.gov/pub/irs-pdf/fw4.pdf" rel="nofollow">2026 Form W-4</a>; <a href="https://www.irs.gov/pub/irs-dft/fw4--dft.pdf" rel="nofollow">2027 Form W-4 (draft)</a>; <a href="https://www.irs.gov/publications/p501" rel="nofollow">IRS Publication 501</a>; <a href="https://www.irs.gov/pub/irs-pdf/p509.pdf" rel="nofollow">IRS Publication 509 (2027)</a>; <a href="https://www.irs.gov/newsroom/use-online-tools-when-claiming-one-big-beautiful-bill-tax-advantages-for-families-and-education" rel="nofollow">IRS – refund timing for ACTC filers</a>; <a href="https://www.irs.gov/pub/irs-pdf/p5534.pdf" rel="nofollow">IRS Publication 5534 (2021 credit)</a>; <a href="https://www.taxpayeradvocate.irs.gov/get-help/filing-returns/filing-season-resources/" rel="nofollow">Taxpayer Advocate Service – PATH Act refund hold</a>. Examples use this page&rsquo;s formula. Not tax advice.</p>'''

TITLE = 'Child Tax Credit 2026 and 2027: $2,200 per Child, $1,700 Refundable'
DESC = '2026 child tax credit: $2,200 per child under 17, $1,700 refundable, phase-out over $200,000 ($400,000 joint). 2027: $2,300. Examples for 1–5 kids.'

if __name__ == '__main__':
    out = build(P, TITLE, DESC, ART, FAQ, form=form, calc=calc)
    add_top(out, [('By', 'Hong Life Calculators'), ('Checked', CHK), ('Sources', 'IRS, U.S. Code')],
            [('form', 'Calculator'), ('glance', '2025–2027 amounts'), ('kids', 'Per child: 1–5 kids'), ('calc', 'How it is calculated'),
             ('examples', 'Worked examples'), ('limits', 'Income limit'), ('who', 'Who qualifies'), ('ssn', 'SSN and ITIN'),
             ('when', 'When you get it'), ('history', '2021 vs now'), ('mistakes', 'Mistakes'), ('faq', 'FAQ')], 'On this page',
            views=('#ex-table', 'en'))
    print(out)
    print('default', {a: round(b, 2) for a, b in D.items()})
    for k_, v in R.items():
        print(k_, {a: round(b, 2) for a, b in v.items()})
