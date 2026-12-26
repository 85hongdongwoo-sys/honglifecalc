"""/us/senior-deduction-calculator.html (2026-12-16) — US English, the $6,000 enhanced deduction for seniors (65+).

Calculator (input ids st, n65, agi kept):
- The original formula was right (each person's $6,000 is cut by 6% of MAGI over $75,000 / $150,000 joint, as Schedule 1-A
  lines 37-43 do it). Added: "Qualifying surviving spouse" filing status (standard deduction $32,200, joint brackets,
  $75,000 threshold, $1,650 age add-on), rows for the phase-out cut, taxable income and top bracket, and a note.

Official sources, checked 16 Dec 2026:
- 26 U.S.C. 151(d)(5)(C) (uscode.house.gov, current through P.L. 119-154, Dec 2, 2026): $6,000 for each qualified individual,
  taxable years beginning before Jan 1, 2029; "the $6,000 amount in clause (i) shall be reduced (but not below zero)" by 6% of
  MAGI over $75,000 ($150,000 joint); MAGI = AGI + sec. 911/931/933 exclusions; SSN required; married must file jointly.
  https://uscode.house.gov/us/usc/t26/s151/
- 2026 Schedule 1-A (Form 1040), Part V lines 37-43: line 41 = $6,000 - 6% x (MAGI - $75,000/$150,000); 42a you, 42b spouse,
  each "born before January 2, 1962"; line 43 adds 42a + 42b. https://www.irs.gov/pub/irs-pdf/f1040s1a.pdf
- IRS FS-2025-03 (Jul 14, 2025): 2025-2028, $6,000 per eligible person, itemizers and non-itemizers, SSN, file jointly,
  phase-out over $75,000 / $150,000. https://www.irs.gov/newsroom/one-big-beautiful-bill-act-tax-deductions-for-working-americans-and-seniors
- IRS FS-2026-04 (Mar 2026), Schedule 1-A: Part V; total goes to Form 1040 line 13b; itemize or standard deduction.
  https://www.irs.gov/newsroom/schedule-1-a-additional-deductions-what-to-know-about-the-new-form
- IRS Tax Tip 2026-14 (Feb 19, 2026): $12,000 if MFJ and both eligible; 65 on or before last day of tax year.
  https://www.irs.gov/newsroom/2026-filing-season-updates-and-resources-for-seniors
- Rev. Proc. 2025-32 (IRB 2025-45): 2026 standard deduction $16,100 / $32,200 / $24,150 / $16,100 MFS; additional for aged or
  blind $1,650, $2,050 if unmarried and not a surviving spouse; 2026 brackets (match BR table). https://www.irs.gov/irb/2025-45_IRB
- IRS Pub 554 (2025): 2025 standard deduction $15,750 / $31,500 / $23,625; add $1,600 per box ($2,000 single/HOH); born before
  Jan 2, 1961 = 65 for 2025; SSN issued before return due date incl. extensions; certain nonresidents can't claim; Social
  Security base amounts $25,000 / $32,000, up to 85% taxable above $34,000 / $44,000. https://www.irs.gov/publications/p554
- Congress.gov, H.R. 1 (119th Congress) text. https://www.congress.gov/bill/119th-congress/house-bill/1/text
Left out (not verified today): any state's treatment; the date the law was signed; 2027 inflation-adjusted standard deduction;
how many seniors benefit (no official count checked).
"""
import sys; sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/us/senior-deduction-calculator.html'
CHK = 'December 16, 2026'
STD = {'single': 16100, 'mfj': 32200, 'mfs': 16100, 'hoh': 24150, 'qss': 32200}
BR = {'single': [12400, 50400, 105700, 201775, 256225, 640600], 'mfj': [24800, 100800, 211400, 403550, 512450, 768700],
      'mfs': [12400, 50400, 105700, 201775, 256225, 384350], 'hoh': [17700, 67450, 105700, 201750, 256200, 640600]}
BR['qss'] = BR['mfj']
RT = [.10, .12, .22, .24, .32, .35, .37]


def fed(ti, st):
    ti = max(0, ti); t = 0; lo = 0; b = BR[st]
    for i in range(7):
        hi = b[i] if i < 6 else 1e18
        if ti > lo: t += (min(ti, hi) - lo) * RT[i]
        lo = hi
    return t


def marg(ti, st):
    for i in range(6):
        if ti <= BR[st][i]: return RT[i]
    return .37


def sd(st, n, agi):
    n = max(0, min(2 if st == 'mfj' else 1, n))
    th = 150000 if st == 'mfj' else 75000
    each = max(0, 6000 - .06 * max(0, agi - th))
    sen = 0 if st == 'mfs' else each * n
    addl = (1650 if st in ('mfj', 'mfs', 'qss') else 2050) * n
    std = STD[st] + addl
    ti = max(0, agi - std)
    save = fed(ti, st) - fed(max(0, ti - sen), st)
    ti2 = max(0, ti - sen)
    return dict(sen=sen, addl=addl, std=std, total=std + sen, ti=ti2, save=save, cut=min(6000, .06 * max(0, agi - th)) * n if st != 'mfs' else 0,
                rate=marg(ti2, st), tax=fed(ti2, st))


form = ('<form class="card" id="form" onsubmit="return false"><h2>Your numbers</h2><style>.money::before{content:"$"}</style>'
        '<label class="f"><span>Filing status</span><select id="st"><option value="single" selected>Single</option>'
        '<option value="mfj">Married filing jointly</option><option value="hoh">Head of household</option>'
        '<option value="qss">Qualifying surviving spouse</option><option value="mfs">Married filing separately</option></select></label>'
        '<label class="f"><span>People age 65+ on this return</span><input id="n65" inputmode="decimal" value="1">'
        '<small>65 by December 31, 2026 (born before January 2, 1962). Joint return: 0, 1 or 2.</small></label>'
        '<label class="f"><span>Modified AGI</span><div class="money"><input id="agi" inputmode="decimal" value="68,000"></div>'
        '<small>Usually your adjusted gross income: wages, pension, IRA withdrawals and the taxable part of Social Security.</small></label></form>')

calc = r'''function calc(){const st=$('st').value,S=st=='qss'?'mfj':st,n=Math.max(0,Math.min(st=='mfj'?2:1,Math.floor(num('n65')))),agi=Math.max(0,num('agi'));
 const sd={single:16100,mfj:32200,mfs:16100,hoh:24150,qss:32200}[st];
 const th=st=='mfj'?150000:75000,cut=Math.min(6000,.06*Math.max(0,agi-th)),each=6000-cut,sen=st=='mfs'?0:each*n,addl=(st=='single'||st=='hoh'?2050:1650)*n,std=sd+addl;
 const ti=Math.max(0,agi-std),ti2=Math.max(0,ti-sen),save=fedTax(ti,S)-fedTax(ti2,S);
 const rows=[['Regular standard deduction',usd(sd,0)],['Additional 65+ standard deduction',usd(addl,0)]];
 if(st!='mfs'&&n>0)rows.push(['Phase-out cut ('+n+' × 6% of MAGI over '+usd(th,0)+')',cut?'−'+usd(cut*n,0):'$0',cut?'neg':'']);
 rows.push(['New senior deduction',usd(sen,0),'t'],['Total deductions',usd(std+sen,0),'t'],['Taxable income after all of it',usd(ti2,0)],['Federal income tax (2026 brackets)',usd(fedTax(ti2,S),0)],['Top bracket on your last dollar',pc(marg(ti2,S),0)],['Tax saved by the senior deduction',usd(save,0),'pos']);
 const note=st=='mfs'?'Married filing separately cannot claim the senior deduction. The regular 65+ add-on still applies.':'Standard deduction assumed, MAGI treated as AGI, no credits. If you itemize, you still get the senior deduction but not the 65+ add-on. Blind? Add another '+(st=='single'||st=='hoh'?'$2,050':'$1,650')+' per blind person.';
 return big('Senior deduction',usd(sen,0),'Federal tax saved '+usd(save,0))+kv(rows)+'<p class="note">'+note+'</p>'}'''

u = lambda v: '${:,.0f}'.format(v)

EX = [
    ('Single, 70, Social Security plus small pension', 'single', 1, 35000),
    ('Single, 67, the calculator default', 'single', 1, 68000),
    ('Married, both 66, pension and IRA', 'mfj', 2, 90000),
    ('Married, one spouse 65, one 62', 'mfj', 1, 120000),
    ('Single, 66, still working', 'single', 1, 110000),
    ('Married, both 68, large IRA withdrawals', 'mfj', 2, 200000),
    ('Head of household, 66, adult child at home', 'hoh', 1, 55000),
    ('Married, both 72, low income', 'mfj', 2, 34000),
    ('Married filing separately, 67', 'mfs', 1, 60000),
]
E = {}; ex_rows = []
for lab, st, n, agi in EX:
    r = sd(st, n, agi); E[lab] = r
    ex_rows.append([lab, u(agi), u(r['sen']), u(r['total']), u(r['ti']), u(r['save'])])
    print(lab, {k: round(v, 2) for k, v in r.items()})

ph_rows = []
for m in (75000, 90000, 100000, 125000, 150000, 175000, 200000, 225000, 250000):
    s1 = sd('single', 1, m)['sen']; c2 = sd('mfj', 2, m)['sen']; c1 = sd('mfj', 1, m)['sen']
    ph_rows.append([u(m), u(s1), u(c1), u(c2)])

L = {k: v for k, v in E.items()}
e_def = E['Single, 67, the calculator default']; e40 = E['Single, 70, Social Security plus small pension']
e90 = E['Married, both 66, pension and IRA']; e110 = E['Single, 66, still working']; e200 = E['Married, both 68, large IRA withdrawals']
e120 = E['Married, one spouse 65, one 62']; elow = E['Married, both 72, low income']; ehoh = E['Head of household, 66, adult child at home']
emfs = E['Married filing separately, 67']

# what a Roth conversion / extra IRA withdrawal does near the threshold
r_a = sd('single', 1, 75000); r_b = sd('single', 1, 85000)
extra_tax = (r_b['tax'] - r_a['tax'])

stack = table(['Layer (tax year 2026)', 'Single or head of household', 'Married filing jointly', 'Who gets it'], [
    ['Regular standard deduction', '$16,100 single / $24,150 head of household', '$32,200', 'Everyone who doesn\'t itemize'],
    ['Additional standard deduction for age 65 (or blind)', '$2,050', '$1,650 per spouse', 'Only if you take the standard deduction'],
    ['Enhanced deduction for seniors (new)', '$6,000', '$6,000 per spouse 65+', 'Standard deduction or itemizing; phases out with income'],
    ['Total for one person 65+, before phase-out', '$24,150 single / $32,200 head of household', '$39,850 one 65+ / $47,500 both 65+', ''],
])
yrs = table(['', 'Tax year 2025', 'Tax year 2026'], [
    ['Standard deduction, single', '$15,750', '$16,100'],
    ['Standard deduction, married filing jointly', '$31,500', '$32,200'],
    ['Standard deduction, head of household', '$23,625', '$24,150'],
    ['Age 65 add-on, single or head of household', '$2,000', '$2,050'],
    ['Age 65 add-on, married (per spouse)', '$1,600', '$1,650'],
    ['Senior deduction per person', '$6,000', '$6,000'],
    ['Phase-out starts (MAGI)', '$75,000 / $150,000 joint', '$75,000 / $150,000 joint'],
    ['Counts as 65 if born before', 'January 2, 1961', 'January 2, 1962'],
])

art = f'''<h2 id="what">What the $6,000 senior deduction is</h2>
<p>If you are 65 or older at the end of the year, federal law now lets you take an extra <b>$6,000</b> off your taxable income for each of the tax years 2025, 2026, 2027 and 2028. A married couple where both spouses are 65 or older can take $12,000. It came in with Public Law 119-21, the tax law most people call the One Big Beautiful Bill Act, and sits in section 151(d)(5)(C) of the tax code. The IRS calls it the "enhanced deduction for seniors". News stories often call it the "senior bonus".</p>
<p>A deduction is an amount you subtract from income before the tax is figured. So $6,000 doesn't put $6,000 in your pocket. It saves you your tax rate times $6,000: $600 in the 10% bracket, $720 in the 12% bracket, $1,320 in the 22% bracket. If your income is already low enough that you owe no federal income tax, it saves nothing.</p>
<p>The calculator above adds up all three deductions a person 65+ can get, applies the income phase-out, and shows how much federal income tax the new deduction saves with 2026 tax brackets.</p>

<h2 id="stack">Three deductions stacked on top of each other</h2>
<p>People mix these up, so here they are side by side. The first two are old rules with new inflation-adjusted amounts. The third is the new one.</p>
''' + stack + f'''
<p>The age-65 add-on has existed for decades and you only get it with the standard deduction. The new $6,000 is different: it is claimed on Schedule 1-A and you keep it even if you itemize (mortgage interest, big medical bills, charity). A widow or widower filing as a qualifying surviving spouse uses the $32,200 joint standard deduction, but the $75,000 phase-out line and a $1,650 age add-on, because that status is not counted as "unmarried" for the add-on.</p>

<h2 id="qualify">Who qualifies</h2>
<p>Four things have to be true. First, you're 65 by the last day of the tax year. The IRS treats you as 65 on the day before your birthday, so for 2026 that means born before January 2, 1962. Someone born on January 1, 1962 counts for 2026. Someone born January 2, 1962 waits until 2027.</p>
<p>Second, you put a valid Social Security number on the return, issued before the return's due date (with extensions). An ITIN isn't enough. Third, if you're married, you file a joint return. Married filing separately gets nothing, no matter the income. Fourth, certain nonresidents can't claim it; IRS Publication 554 lists them.</p>
<p>What you don't need: a minimum income, Social Security benefits, retirement or a job. A 66-year-old who still works full time qualifies the same way a retiree does, as long as the income is under the phase-out.</p>

<h2 id="phaseout">How the 6% phase-out works</h2>
<p>Above a certain income the deduction shrinks. The line is $75,000 of modified adjusted gross income (MAGI) for single, head of household and surviving spouse filers, and $150,000 for married filing jointly. MAGI is your adjusted gross income plus a few foreign income exclusions that most retirees don't have, so for almost everyone it is the AGI line of Form 1040.</p>
<p>For every dollar over the line, you lose 6 cents of deduction. Take a single filer at $110,000: that's $35,000 over, and 6% of $35,000 is $2,100. The deduction drops from $6,000 to {u(e110['sen'])}. At $175,000 it is gone, because $100,000 over times 6% is $6,000.</p>
<p>Married couples get a detail that many websites get wrong. The cut is applied to each spouse's $6,000 separately, not to the $12,000 together. Schedule 1-A works it out once on line 41 and then enters that same amount for you (line 42a) and for your spouse (line 42b). So at $200,000 joint MAGI each spouse loses $3,000 and the couple keeps {u(e200['sen'])}, and at <b>$250,000</b> both are at zero.</p>
<div id="phase-table">''' + table(['Modified AGI', 'Single, 65+', 'Married, one spouse 65+', 'Married, both 65+'], ph_rows) + f'''</div>
<p>For a single filer the full window runs from $75,000 to $175,000. For a joint return it runs from $150,000 to $250,000, whether one or both spouses qualify.</p>

<h2 id="examples">Worked examples for 2026</h2>
<p>All rows use the standard deduction, the 2026 brackets and no credits, which is how the calculator works. "Total deductions" is regular standard deduction plus the 65+ add-on plus the senior deduction.</p>
''' + table(['Who', 'MAGI', 'Senior deduction', 'Total deductions', 'Taxable income', 'Federal tax saved'], ex_rows) + f'''
<h3>Single at $35,000</h3>
<p>A 70-year-old with {u(35000)} of AGI (pension, IRA money and the taxable part of Social Security) has {u(16100)} + {u(2050)} + {u(6000)} = {u(e40['total'])} of deductions. Taxable income falls to {u(e40['ti'])}, and the new deduction alone saves {u(e40['save'])}. Part of the $6,000 is taxed at 12% and part at 10%, which is why it's not a round $720.</p>
<h3>Single at $68,000</h3>
<p>This is the number already in the calculator. Still under $75,000, so the full $6,000 applies. Taxable income is {u(e_def['ti'])} and the saving is <b>{u(e_def['save'])}</b>, because the whole $6,000 sits in the 12% bracket.</p>
<h3>Married, both 66, at $90,000</h3>
<p>Well under the $150,000 joint line, so they get $12,000. With the $32,200 standard deduction and two add-ons of $1,650, their deductions total {u(e90['total'])}. The senior deduction saves them {u(e90['save'])}.</p>
<h3>Married, only one spouse 65</h3>
<p>At $120,000 with one spouse 65 and the other 62, the couple gets $6,000 and one $1,650 add-on. The younger spouse qualifies later, in the year they turn 65, and the deduction runs only through 2028. Their taxable income stays in the 12% bracket, so the saving is {u(e120['save'])}.</p>
<h3>Married, both 72, at $34,000</h3>
<p>Their {u(47500)} of deductions is more than their income, so taxable income is already zero and the new deduction saves {u(elow['save'])}. This is the group the deduction helps least: people whose income is mostly Social Security often owed little or no federal income tax before the law changed.</p>
<p>The head of household example ({u(55000)}, saving {u(ehoh['save'])}) and the married-filing-separately one ({u(emfs['save'])}) are in the table for comparison. The second shows the price of filing separately: the add-on stays, the $6,000 goes.</p>

<h2 id="ss">Is Social Security tax-free now?</h2>
<p>No, though it can feel that way. The rules for how much of your benefit is taxable didn't change. Half your benefits plus your other income is compared with $25,000 ($32,000 married filing jointly); above that, up to 50% of benefits becomes taxable, and above $34,000 ($44,000 joint) up to 85%. The senior deduction comes later on the return, after AGI, so it doesn't change that test at all.</p>
<p>What it does is lower the tax on the income that ends up taxable. For many retirees living mostly on Social Security, the three deductions together now cover all of it, so the federal tax bill is zero. That is where the "no tax on Social Security" line comes from. It's true for some people and not for others, and it isn't a change in how benefits are taxed.</p>

<h2 id="change">What changes if…</h2>
<h3>…you itemize</h3>
<p>You lose the age-65 add-on, since it's part of the standard deduction, but you still get the $6,000 on Schedule 1-A. The calculator assumes the standard deduction, so with itemizing, take the "New senior deduction" line and ignore the standard deduction rows.</p>
<h3>…you take a bigger IRA withdrawal or do a Roth conversion</h3>
<p>Inside the phase-out window, each extra $1,000 of income also removes $60 of deduction. For a single filer at the 22% rate that adds about $13 of tax per $1,000 on top of the normal $220. Going from {u(75000)} to {u(85000)} raises a single filer's federal tax by {u(extra_tax)} instead of $2,200. Not a reason to skip a conversion, but worth knowing when you pick the amount.</p>
<h3>…you are blind as well</h3>
<p>Blindness gives another add-on of the same size, $2,050 unmarried or $1,650 married. Add it to the calculator's total yourself.</p>
<h3>…you turn 65 in 2027 or 2028</h3>
<p>You get the deduction only for the years you're 65 at year-end. Someone who turns 65 in 2028 gets one year. As the law stands, there is no senior deduction for 2029.</p>
<h3>…you live in a state with income tax</h3>
<p>This is a federal deduction. Whether your state copies it depends on that state's own law, so check your state tax agency.</p>

<h2 id="claim">Where you claim it and how to get it during the year</h2>
<p>On the return, the deduction goes on Schedule 1-A, Part V (lines 37 to 43 on the 2026 form). Line 37 is your MAGI, line 38 the $75,000 or $150,000 line, line 40 the 6% cut, line 41 what's left of $6,000, lines 42a and 42b one entry per qualifying spouse, and line 43 the total. Part VI adds it to any tips, overtime or car loan interest deduction, and that total goes on Form 1040 line 13b. Form 1040-SR uses the same schedule. Tax software asks for your birth dates and does it for you.</p>
<p>If tax is withheld from your pension or IRA, the payer doesn't know about the new deduction. You can file a new Form W-4P (pension and annuity payments) or W-4R (one-off IRA withdrawals) with the payer to have less withheld, or leave it and get the money back as a refund. If you pay estimated tax, lower the next payment instead. Our honest view: if you're 65+ with income under $75,000 and you never changed your withholding, expect a larger refund for 2026 and adjust for 2027.</p>

<h2 id="years">2025 and 2026 amounts side by side</h2>
<p>The $6,000 itself is not adjusted for inflation; the standard deduction around it is.</p>
''' + yrs + '\n'

FAQ = [
    ('How much is the senior deduction for 2026?', '$6,000 for each person 65 or older, so $12,000 for a married couple filing jointly when both are 65+. It comes on top of the regular standard deduction and the age-65 add-on.'),
    ('What is the income limit for the $6,000 senior deduction?', 'It shrinks by 6% of modified AGI over $75,000 ($150,000 married filing jointly). It is gone at $175,000 for a single filer and at $250,000 for a joint return, because the cut applies to each spouse\'s $6,000.'),
    ('What is the total standard deduction for seniors in 2026?', 'Single, 65+: $16,100 + $2,050 + $6,000 = $24,150 before the phase-out. Married, both 65+: $32,200 + $3,300 + $12,000 = $47,500.'),
    ('Who counts as 65 for the 2026 senior deduction?', 'Anyone born before January 2, 1962. The IRS treats you as 65 on the day before your 65th birthday.'),
    ('Do I need to be on Social Security to get the senior deduction?', 'No. It depends only on age, a valid Social Security number, filing jointly if married, and income. Working seniors qualify too.'),
    ('Can I get the senior deduction if I itemize?', 'Yes. It is claimed on Schedule 1-A and works with itemized deductions as well. Only the age-65 add-on requires the standard deduction.'),
    ('Can married filing separately claim the senior deduction?', 'No. Married taxpayers must file a joint return to claim it.'),
    ('Does the senior deduction make Social Security tax-free?', 'No. The rules for how much of your benefit is taxable are unchanged. The deduction lowers taxable income afterward, so many retirees with modest income end up owing no federal income tax.'),
    ('How much tax does the $6,000 senior deduction save?', f'Your tax rate times the deduction: $720 in the 12% bracket, $1,320 in the 22% bracket. A single 67-year-old with $68,000 of MAGI saves {u(e_def["save"])} in 2026.'),
    ('How long does the senior deduction last?', 'Tax years 2025 through 2028. The law allows it only for taxable years beginning before January 1, 2029.'),
    ('Where do I claim the senior deduction?', 'On Schedule 1-A (Form 1040), Part V. The total from Schedule 1-A goes on Form 1040 or 1040-SR line 13b.'),
]

art += '<h2 id="faq" style="margin-top:22px">Frequently asked questions</h2>' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + f'''
<p class="note">Sources (checked {CHK}): <a href="https://uscode.house.gov/us/usc/t26/s151/" rel="nofollow">26 U.S.C. § 151(d)(5)(C)</a>; <a href="https://www.irs.gov/pub/irs-pdf/f1040s1a.pdf" rel="nofollow">IRS – 2026 Schedule 1-A (Form 1040)</a>; <a href="https://www.irs.gov/newsroom/one-big-beautiful-bill-act-tax-deductions-for-working-americans-and-seniors" rel="nofollow">IRS FS-2025-03, tax deductions for working Americans and seniors</a>; <a href="https://www.irs.gov/newsroom/schedule-1-a-additional-deductions-what-to-know-about-the-new-form" rel="nofollow">IRS FS-2026-04, Schedule 1-A</a>; <a href="https://www.irs.gov/newsroom/2026-filing-season-updates-and-resources-for-seniors" rel="nofollow">IRS Tax Tip 2026-14 for seniors</a>; <a href="https://www.irs.gov/irb/2025-45_IRB" rel="nofollow">Rev. Proc. 2025-32 (2026 standard deduction and brackets)</a>; <a href="https://www.irs.gov/publications/p554" rel="nofollow">IRS Publication 554, Tax Guide for Seniors</a>; <a href="https://www.congress.gov/bill/119th-congress/house-bill/1/text" rel="nofollow">Congress.gov – H.R. 1 (P.L. 119-21) text</a>. Examples use this calculator's formula. Estimate only, not tax advice.</p>'''

TITLE = 'Senior Deduction Calculator 2026 – Extra $6,000 for Age 65+'
DESC = 'Work out the 2026 $6,000 senior deduction for 65+: 6% phase-out over $75,000 / $150,000 MAGI, total standard deduction and the federal tax it saves.'

if __name__ == '__main__':
    print(ph_rows, extra_tax)
    out = build(P, TITLE, DESC, art, FAQ, form=form, calc=calc)
    add_top(out, [('By', 'Hong Life Calculators'), ('Checked', CHK), ('Sources', 'IRS, U.S. Code, Congress.gov')],
            [('form', 'Calculator'), ('what', 'What it is'), ('stack', 'Three deductions'), ('qualify', 'Who qualifies'),
             ('phaseout', 'The 6% phase-out'), ('examples', 'Examples'), ('ss', 'Social Security'), ('change', 'What changes if…'),
             ('claim', 'Where to claim'), ('years', '2025 vs 2026'), ('faq', 'FAQ')], 'On this page', views=('#phase-table', 'en'))
    print(out)
