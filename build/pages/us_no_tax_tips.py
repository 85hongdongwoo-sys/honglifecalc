"""/us/no-tax-on-tips-calculator.html — United States, enriched 2026-12-10.
Official figures checked 10 Dec 2026 (IRS / US Code / Federal Register only):
- 26 U.S.C. 224 (uscode.house.gov, current through P.L. 119-120): deduction for qualified tips, cap $25,000, reduced by $100 for
  each $1,000 of MAGI over $150,000 ($300,000 joint); MAGI = AGI + sec. 911/931/933 exclusions; self-employed limit (gross income
  over allocable deductions); voluntary, not negotiated, determined by payor; not an SSTB; cash or charged tips incl. tip sharing;
  SSN required; married must file jointly; no deduction for tax years beginning after Dec 31, 2028.
- TD 10044, Federal Register 2026-07104 (13 Apr 2026), final regs sec. 1.224-1: effective June 12, 2026, applies to tax years after
  2024; examples: $26,000 tips / $200,000 MAGI -> $20,000; $10,000 / $180,000 -> $7,000; automatic gratuities / service charges are
  not qualified tips; tip slider that can go to zero can be voluntary; TTOC codes (e.g. 102 wait staff, 802 taxi/rideshare,
  810 gas pump attendants); SSTB rules reserved, Notice 2025-69 transition relief.
- IRS "What the No Tax on Tips deduction means for you" (updated Sep 21, 2026) and FS-2026-04 Schedule 1-A: $25,000 per return,
  with or without itemizing, valid SSN for employment, file jointly, tips reported on W-2 / 1099 / other statement / Form 4137.
- 2026 Form 1040 instructions (draft) What's New: W-2 box 12 code "TP" and box 14b; standard deduction $16,100 / $32,200 / $24,150.
- Rev. Proc. 2025-32: 2026 brackets (match the calculator's BR table).
- Pub 15 (2026): social security 6.2% employee, wage base $184,500; Medicare 1.45%; tips still subject to FICA.
- Topic 761 (updated Nov 9, 2026): $20+ cash tips in a month reported to employer by the 10th of the next month;
  service charges are non-tip wages; 8% allocated tips rule; tips deduction 2025-2028.
Left out: how Schedule 1-A rounds a partial $1,000 in the phase-out (could not open the form today); state tax treatment by state.
Examples computed with the page's own formula (re-implemented below)."""
import sys, math; sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
P = '/us/no-tax-on-tips-calculator.html'
CHK = 'December 10, 2026'
STD = {'single': 16100, 'mfj': 32200, 'mfs': 16100, 'hoh': 24150}
BR = {'single': [12400, 50400, 105700, 201775, 256225, 640600], 'mfj': [24800, 100800, 211400, 403550, 512450, 768700],
      'mfs': [12400, 50400, 105700, 201775, 256225, 384350], 'hoh': [17700, 67450, 105700, 201750, 256200, 640600]}
RT = [.10, .12, .22, .24, .32, .35, .37]


def fed(ti, st):
    ti = max(0, ti); t = 0; lo = 0; b = BR[st]
    for i in range(7):
        hi = b[i] if i < 6 else 1e18
        if ti > lo: t += (min(ti, hi) - lo) * RT[i]
        lo = hi
    return t


def tips(st, tp, agi):
    th = 300000 if st == 'mfj' else 150000
    red = math.ceil(max(0, agi - th) / 1000) * 100
    ded = max(0, min(tp, 25000) - red)
    ti = max(0, agi - STD[st]); save = fed(ti, st) - fed(max(0, ti - ded), st)
    fica = max(0, min(tp, 184500 - max(0, agi - tp))) * .062 + tp * .0145
    return red, ded, save, fica


def u(x): return f'${x:,.0f}'


form = None
calc = '''function calc(){const st=$('st').value,tips=Math.max(0,num('tips')),agi=Math.max(0,num('agi'));if(st=='mfs')return big('Deduction',usd(0),'Married filing separately cannot claim this deduction')+'<p class="note">Married couples must file a joint return to deduct qualified tips.</p>';
 const th=st=='mfj'?300000:150000,red=Math.ceil(Math.max(0,agi-th)/1000)*100,ded=Math.max(0,Math.min(tips,25000)-red);
 const ti=Math.max(0,agi-STD[st]),save=fedTax(ti,st)-fedTax(Math.max(0,ti-ded),st),fica=Math.max(0,Math.min(tips,184500-Math.max(0,agi-tips)))*.062+tips*.0145;
 return big('Federal income tax saved',usd(save,0),'Deduction '+usd(ded,0))+kv([['Tips entered',usd(tips,0)],['Cap per return','$25,000'],['Phase-out reduction',usd(-red,0),red?'neg':''],['Deduction',usd(ded,0),'t'],['Your tax bracket on the last dollar',pc(marg(ti,st),0)],['Tax saved',usd(save,0),'pos'],['Social Security + Medicare still due on these tips (employee, approx.)',usd(fica,0),'neg']])+'<p class="note">2026 brackets and standard deduction. Tips stay subject to Social Security and Medicare. The phase-out counts any part of $1,000 over the threshold as a full $100 step, so near the line it may show up to $100 less than your Schedule 1-A. Self-employed: the deduction cannot exceed the net profit of the business where you earned the tips.</p>'}'''

EXS = [
    ('Server, single', 'single', 18000, 52000),
    ('Bartender, single', 'single', 30000, 65000),
    ('Hair stylist, head of household', 'hoh', 12000, 40000),
    ('Rideshare driver, single, part-time', 'single', 8000, 28000),
    ('Married couple, both tipped', 'mfj', 40000, 120000),
    ('Single, high income', 'single', 26000, 200000),
    ('Single, phase-out complete', 'single', 25000, 400000),
]
rows = []; E = {}
for lab, st, tp, agi in EXS:
    red, ded, sv, fi = tips(st, tp, agi)
    E[lab] = (red, ded, sv, fi)
    rows.append([lab, u(tp), u(agi), u(ded), u(sv)])
e1 = E['Server, single']; e2 = E['Bartender, single']; e5 = E['Married couple, both tipped']; e6 = E['Single, high income']
r180 = tips('single', 10000, 180000)

art = f'''<h2 id="what">What "no tax on tips" really means</h2>
<p>It isn't a full tax exemption. It's a deduction of up to <b>$25,000</b> a year that lowers the income your federal income tax is figured on. Your tips still show up on your W-2, and you still pay Social Security and Medicare on them.</p>
<p>A server who is single, makes {u(52000)} in total and got {u(18000)} of that in tips saves about <b>{u(e1[2])}</b> of federal income tax in 2026. Every tip dollar comes off the top of taxable income, and for this server the top bracket is 12%. That's the whole trick: the deduction is worth your tax rate times your tips.</p>
<p>The rule came in with Public Law 119-21 (the law people call the One Big Beautiful Bill Act) as new section 224 of the tax code. It covers tax years 2025 through 2028. Unless Congress extends it, there's no deduction for 2029.</p>

<h2 id="rules">The rules in one table (2026)</h2>
''' + table(['Rule', 'What it says'], [
    ['Maximum deduction', '$25,000 per tax return, not per person'],
    ['Phase-out starts', 'Modified AGI over $150,000 ($300,000 married filing jointly)'],
    ['Phase-out speed', '$100 less for each $1,000 over the threshold, so it hits zero at $400,000 ($550,000 joint) for a full $25,000'],
    ['Years', 'Tax years 2025, 2026, 2027 and 2028'],
    ['Married filing separately', 'Not allowed. Married couples must file jointly'],
    ['Social Security number', 'Required: a valid SSN for employment on the return'],
    ['Standard deduction or itemize', 'Either. You claim it on Schedule 1-A'],
    ['Payroll taxes', 'Not affected: Social Security 6.2% and Medicare 1.45% still apply'],
]) + f'''
<p>Modified AGI here is just your adjusted gross income plus a few foreign income exclusions most people don't have. For a typical worker it's the AGI line on Form 1040.</p>

<h2 id="qualify">Which tips count</h2>
<p>The IRS calls them "qualified tips". Three tests decide it.</p>
<p><b>The job.</b> You have to work in an occupation that customarily and regularly received tips on or before December 31, 2024. Treasury published the list in final regulations in April 2026, each with a Treasury Tipped Occupation Code (TTOC). It reaches well past restaurants: wait staff (102), fast food and counter workers (107), bartenders, casino dealers (201), musicians and entertainers, bellhops and concierges, barbers and hairstylists (603), personal trainers (608), home repair workers (401), taxi and rideshare drivers (802), delivery people (804) and, added in the final rules, gas pump attendants (810).</p>
<p><b>The payment.</b> The customer has to choose to pay it and choose how much. No negotiation, no penalty for leaving nothing. A card reader tip screen still counts as long as the customer can slide it down to zero. An automatic 18% "gratuity" on a large party does not; that's a service charge, and the IRS treats it as regular wages.</p>
<p><b>The paperwork.</b> The tips have to be reported to you on a W-2, a 1099 or another statement, or by you on Form 4137 if you're reporting tips you didn't give your employer. Cash and card tips both count, and so do tips you get through a tip pool.</p>
<p>There's one more exclusion that catches people off guard. Tips earned in what the tax code calls a specified service trade or business — health, law, accounting, consulting, performing arts and similar fields — don't qualify. The final regulations left the details for later, and IRS Notice 2025-69 gives transition relief until those rules come out.</p>

<h2 id="examples">How much you save at common incomes</h2>
<p>All examples use 2026 brackets and the standard deduction, with no other credits or deductions. "Total income" means modified AGI, including the tips.</p>
''' + table(['Who', 'Qualified tips', 'Total income (MAGI)', 'Deduction', 'Federal tax saved'], rows) + f'''
<p>A few things jump out. The bartender with {u(30000)} in tips only gets {u(25000)}, because the cap is hard. The married couple has {u(40000)} in tips between them but still gets one {u(25000)} deduction, since the cap applies per return. And the single filer at {u(400000)} gets nothing: {u(250000)} over the threshold means a {u(25000)} reduction.</p>
<p>The high-income example matches the one in the Treasury regulations. Tips of {u(26000)} are capped at {u(25000)}, then {u(50000)} of MAGI over {u(150000)} takes off {u(5000)}, leaving {u(e6[1])}. Because that filer is in the 24% bracket, it's worth {u(e6[2])} — more than the server in the 12% bracket saves on a similar tip total.</p>

<h3>Working out the phase-out yourself</h3>
<p>Subtract {u(150000)} (or {u(300000)} if married filing jointly) from your MAGI. Divide by {u(1000)}. Multiply by {u(100)}. Take that off your capped tips. Someone single with {u(10000)} of tips and {u(180000)} MAGI: {u(30000)} over, so {u(3000)} off, and the deduction is {u(r180[1])}.</p>
<p>If your MAGI isn't a round thousand, check the Schedule 1-A lines for how to treat the leftover part. This calculator rounds the step up, so it can be up to {u(100)} on the cautious side.</p>

<h2 id="fica">What you still pay on tips</h2>
<p>This is the part a lot of people miss. The deduction only touches federal income tax. Social Security (6.2% on wages up to {u(184500)} in 2026) and Medicare (1.45%) still come out of your tips. On {u(18000)} of tips that's about {u(e1[3])} a year.</p>
<p>State income tax is its own question. The federal deduction is taken after adjusted gross income, so it doesn't lower your AGI. Whether your state gives a matching break depends on that state's law, so check with your state's tax department before you count on it.</p>
<p>If you're self-employed, like many rideshare and delivery drivers, you pay self-employment tax on your profit instead of payroll tax, and the tips deduction can't be bigger than your net profit from that work.</p>

<h2 id="report">Reporting tips so they count</h2>
<p>The old rules didn't go away. If you get {u(20)} or more in cash tips in a calendar month at one job, you have to report them to your employer in writing by the 10th of the next month. Your employer withholds tax on them and puts them on your W-2.</p>
<p>For 2026, W-2s get a new spot for this: qualified tips go in box 12 with code TP, and your occupation code goes in box 14b. For 2025 the IRS gave employers transition relief on this reporting. Either way, keep your own daily tip log. If the IRS ever asks, a log written at the time beats a number reconstructed in April.</p>
<p>Tips you never reported to your employer can still be deducted, but you first report them on Form 4137 and pay the Social Security and Medicare you owe on them. Going that route is fine. Skipping it and claiming the deduction anyway is not.</p>

<h2 id="change">What changes if…</h2>
<h3>…you also get overtime</h3>
<p>Overtime premium pay has its own separate deduction on the same Schedule 1-A. One doesn't use up the other.</p>
<h3>…your employer adds a service charge</h3>
<p>Mandatory charges — large-party fees, room service charges, delivery fees the customer can't remove — are wages, not tips. They don't count toward the $25,000.</p>
<h3>…your employer allocates tips</h3>
<p>Big restaurants must allocate tips when reported tips are under 8% of sales. The allocated amount shows in a separate W-2 box and isn't the same as tips you reported. Only tips that meet the rules above, and are reported, can be deducted.</p>
<h3>…you file married filing separately</h3>
<p>No deduction at all. If you're married and tipped, the joint return is usually the way to go for this reason alone.</p>
<h3>…your income is low</h3>
<p>The deduction can't take taxable income below zero. The part-time rideshare driver above, with {u(28000)} of total income, saves {u(E["Rideshare driver, single, part-time"][2])} because most of the income is already covered by the {u(16100)} standard deduction. The benefit is real, but it's capped by what you'd owe in the first place.</p>

<h2 id="tips">A few practical tips</h2>
<p>Ask your employer to update your Form W-4 if you expect a big deduction. Payroll can then withhold less each check instead of you waiting for a refund. The IRS updated the W-4 and its withholding tables for exactly this.</p>
<p>Don't relabel wages as tips. The law tells Treasury to write rules against that, and a tip that's really part of your pay agreement isn't voluntary.</p>
<p>And keep 2028 in mind. If you're making plans that depend on this deduction, treat it as temporary unless the law changes.</p>
'''

FAQ = [
    ('How much is the no tax on tips deduction in 2026?', 'Up to $25,000 of qualified tips per return. It shrinks by $100 for every $1,000 of modified AGI over $150,000 ($300,000 married filing jointly).'),
    ('How much will I save with no tax on tips?', f'Your tax bracket times the deduction. A single server with $18,000 of tips and $52,000 of total income saves about {u(e1[2])} in federal income tax in 2026.'),
    ('Are tips completely tax-free now?', 'No. Only federal income tax is reduced. Social Security (6.2%) and Medicare (1.45%) still apply, and state income tax depends on your state.'),
    ('Is the $25,000 per person or per couple?', f'Per return. A married couple filing jointly with $40,000 of tips between them deducts $25,000, not $50,000.'),
    ('Can married filing separately claim the tips deduction?', 'No. Married taxpayers must file a joint return to claim it.'),
    ('Do I need to itemize to deduct tips?', 'No. It is available whether you take the standard deduction or itemize. You claim it on Schedule 1-A.'),
    ('Which jobs qualify for no tax on tips?', 'Jobs that customarily received tips on or before December 31, 2024, as listed in the Treasury regulations: wait staff, bartenders, fast food and counter workers, hairstylists and barbers, casino dealers, bellhops, rideshare and taxi drivers, delivery workers, gas pump attendants and more.'),
    ('Do automatic gratuities count as tips?', 'No. Automatic gratuities and other service charges the customer cannot refuse are not qualified tips.'),
    ('How long does no tax on tips last?', 'Tax years 2025 through 2028. The law allows no deduction for tax years beginning after December 31, 2028.'),
    ('Where do qualified tips show on my W-2?', 'For 2026, qualified tips are reported in box 12 with code TP and the occupation code in box 14b.'),
]

art += '<h2 id="faq" style="margin-top:22px">Frequently asked questions</h2>' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + f'''
<p class="note">Sources (checked {CHK}): <a href="https://uscode.house.gov/us/usc/119-118/t26/s224/" rel="nofollow">26 U.S.C. § 224</a>; <a href="https://www.govinfo.gov/content/pkg/FR-2026-04-13/html/2026-07104.htm" rel="nofollow">Treasury final regulations on qualified tips (Federal Register, April 13, 2026)</a>; <a href="https://www.irs.gov/node/157206" rel="nofollow">IRS – What the No Tax on Tips deduction means for you</a>; <a href="https://www.irs.gov/node/157821" rel="nofollow">IRS – Schedule 1-A, Additional Deductions</a>; <a href="https://www.irs.gov/taxtopics/tc761" rel="nofollow">IRS Topic 761, Tips</a>; <a href="https://www.irs.gov/publications/p15" rel="nofollow">IRS Publication 15 (2026)</a>; <a href="https://www.irs.gov/pub/irs-drop/rp-25-32.pdf" rel="nofollow">Rev. Proc. 2025-32 (2026 brackets)</a>; <a href="https://www.irs.gov/pub/irs-dft/i1040gi--dft.pdf" rel="nofollow">2026 Form 1040 instructions (draft)</a>. Examples use this calculator's formula. This is an estimate, not tax advice.</p>'''

TITLE = 'No Tax on Tips Calculator 2026 – Deduction & Tax Saved'
DESC = 'See how much the 2026 no tax on tips deduction saves you: $25,000 cap, phase-out over $150,000 / $300,000, which jobs qualify, and what you still pay.'

if __name__ == '__main__':
    for k, v in E.items(): print(k, [round(x) for x in v])
    out = build(P, TITLE, DESC, art, FAQ, form=form, calc=calc)
    add_top(out, [('By', 'Hong Life Calculators'), ('Checked', CHK), ('Sources', 'IRS, U.S. Code, Treasury')],
            [('form', 'Calculator'), ('what', 'What it means'), ('rules', 'The rules'), ('qualify', 'Which tips count'),
             ('examples', 'Examples'), ('fica', 'What you still pay'), ('report', 'Reporting tips'), ('change', 'What changes if…'),
             ('tips', 'Practical tips'), ('faq', 'FAQ')])
    print(out)
