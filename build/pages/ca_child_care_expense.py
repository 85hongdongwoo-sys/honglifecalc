"""Canada – Child care expense deduction calculator (line 21400), enriched 2026-12-12.
Examples computed with this page's formula (Python port of the inline calc() + /ca/salary/calc.js 2026 engine).

Calculator fixes (input ids k1 k2 k3 e ei pv kept):
- Quebec: the line 21400 deduction only lowers FEDERAL tax for Quebec residents; Quebec gives its own refundable
  credit (Revenu Québec line 455) instead. The old calc() also cut Quebec provincial tax, overstating the saving.
  Now QC shows the federal saving only, with a note.
- Tax saved now passes the CPP/QPP base and EI (and QPIP) credits on the claimant's employment income to itax(),
  as /ca/salary/calc.js does; before, low incomes looked taxable when they are not, overstating the saving.
- The hero text asked for "taxable income" but there was no field: new optional #ti (blank = earned income).
- Output now says which of the three limits applies and how much of the spending is left unclaimed.
This calc() is only on this page (checked: no other page uses the k1*8000 formula), so no deploy patch.

Official sources checked 2026-12-12:
- Income Tax Act s. 63 (laws-lois.justice.gc.ca, current to 2026-11-12): annual amounts $8,000 / $5,000 / $11,000,
  periodic amount = 1/40 of annual (so $200 / $125 / $275 a week), 2/3 of earned income, higher-income claimant only
  for weeks/months the supporting person is a student, incapable, in prison (2+ weeks) or separated (90+ days),
  equal incomes need a joint election, receipts with SIN for individual payees, excluded payees (parent, supporting
  person, related person under 18, person claiming s.118 for the child), boarding school/camp capped per week,
  excluded costs (medical, clothing, transportation, education, board and lodging), services in Canada.
- CRA Form T778 page (modified 2026-01-23): T778 computes the line 21400 claim.
- CRA "Tax rates and income brackets for individuals – current year" (modified 2026-06-25): federal 14 / 20.5 / 26 /
  29 / 33 % at $58,523 / $117,045 / $181,440 / $258,482; Ontario, BC, Alberta 2026 brackets (match /ca/salary/calc.js).
- Revenu Québec: tax credit for childcare expenses (line 455) is a separate refundable credit; from the 2026
  taxation year the maximum age of an eligible child for that credit drops from 16 to 14 (tax news 2025-09-23).
Left out (not verified today): Ontario CARE credit amounts and income thresholds (ontario.ca would not load),
Quebec 2026 credit rates and per-child limits (Revenu Québec page only showed 2025), CRA's own line 21400 page wording
on day camps / sports schools (page not reachable; the Act's wording is used instead), CCB dollar effects.
"""
import sys, math, re, os
sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/ca/child-care-expense-deduction-calculator.html'
CHK = 'December 12, 2026'

# ---- Python port of the page formula (2026 engine from /ca/salary/calc.js) ----
F = dict(br=[[58523, .14], [117045, .205], [181440, .26], [258482, .29], [math.inf, .33]], cr=.14, bpaMax=16452,
         bpaMin=14829, bpaLo=181440, bpaHi=258482, abateQC=.165)
C = dict(ympe=74600, ybe=3500, cppBase=.0495, qppBase=.053, ei=.0163, eiQC=.013, eiMax=68900, qpip=.0043, qpipMax=103000)
PR = {'AB': dict(br=[[61200, .08], [154259, .10], [185111, .12], [246813, .13], [370220, .14], [math.inf, .15]], bpa=22769),
      'BC': dict(br=[[50363, .056], [100728, .077], [115648, .105], [140430, .1229], [190405, .147], [265545, .168], [math.inf, .205]], bpa=13216),
      'ON': dict(br=[[53891, .0505], [107785, .0915], [150000, .1116], [220000, .1216], [math.inf, .1316]], bpa=12989),
      'QC': dict(br=[[54345, .14], [108680, .19], [132245, .24], [math.inf, .2575]], bpa=18952)}


def bands(x, b):
    t = lo = 0
    for hi, r in b:
        if x > lo: t += (min(x, hi) - lo) * r
        lo = hi
    return t


def fed_bpa(ni):
    if ni <= F['bpaLo']: return F['bpaMax']
    if ni >= F['bpaHi']: return F['bpaMin']
    return F['bpaMax'] - (F['bpaMax'] - F['bpaMin']) * (ni - F['bpaLo']) / (F['bpaHi'] - F['bpaLo'])


def ohp(t):
    if t <= 20000: return 0
    if t <= 36000: return min(300, (t - 20000) * .06)
    if t <= 48000: return min(450, 300 + (t - 36000) * .06)
    if t <= 72000: return min(600, 450 + (t - 48000) * .25)
    if t <= 200000: return min(750, 600 + (t - 72000) * .25)
    return min(900, 750 + (t - 200000) * .25)


def itax(ni, code, cr=0):
    ni = max(0, ni); p = PR[code]
    fed = max(0, bands(ni, F['br']) - F['cr'] * (fed_bpa(ni) + cr))
    if code == 'QC': fed *= 1 - F['abateQC']
    pv = max(0, bands(ni, p['br']) - p['br'][0][1] * (p['bpa'] + cr)); x = 0
    if code == 'ON':
        pv += max(0, pv - 5818) * .20 + max(0, pv - 7446) * .36; pv = max(0, pv - max(0, 600 - pv)); x = ohp(ni)
    if code == 'BC': pv = max(0, pv - max(0, 690 - max(0, ni - 25570) * .0356))
    return dict(fed=fed, prov=pv + x)


def credits(ei, qc):
    base = max(0, min(ei, C['ympe']) - C['ybe']) * (C['qppBase'] if qc else C['cppBase'])
    e = min(ei, C['eiMax']) * (C['eiQC'] if qc else C['ei'])
    return base + e + (min(ei, C['qpipMax']) * C['qpip'] if qc else 0)


def cc(k1, k2, k3, e, ei, pv='ON', ti=None):
    lim = k1 * 8000 + k2 * 5000 + k3 * 11000; ti = ei if ti is None else ti
    d = max(0, min(e, lim, ei * 2 / 3)); qc = pv == 'QC'; cr = credits(ei, qc)
    a = itax(ti, pv, cr); b = itax(ti - d, pv, cr)
    f = a['fed'] - b['fed']; p = 0 if qc else a['prov'] - b['prov']
    return dict(lim=lim, two=ei * 2 / 3, d=d, fed=f, prov=p, s=f + p, unused=max(0, e - d))


def m(x): return '$' + format(round(x), ',')


EX = [  # label, k1,k2,k3, paid, earned
    ('One toddler in daycare', 1, 0, 0, 9600, 45000),
    ('Two kids, 4 and 9 (calculator default)', 1, 1, 0, 14000, 60000),
    ('School-age pair, camps and after-school', 0, 2, 0, 4200, 80000),
    ('Two under 7, full-time daycare', 2, 0, 0, 20000, 95000),
    ('Child with the disability tax credit', 0, 0, 1, 15000, 70000),
    ('Part-time parent, $9,000 earned', 1, 0, 0, 10000, 9000),
]
R = [cc(*x[1:]) for x in EX]
rows = [[x[0], m(x[4]), m(x[5]), m(r['d']), m(r['fed']), m(r['prov']), m(r['s'])] for x, r in zip(EX, R)]
PV = {c: cc(1, 1, 0, 14000, 60000, c) for c in ('ON', 'BC', 'AB', 'QC')}
LOW = cc(1, 0, 0, 12000, 30000)
HI = cc(1, 0, 0, 8000, 120000)
for r in R + list(PV.values()): print({k: round(v, 2) for k, v in r.items()})

FAQ = [
    ("How much child care can I claim in 2026?",
     "Up to $8,000 for each child under 7 at the end of the year, $5,000 for each child aged 7 to 16, and $11,000 for a child who qualifies for the disability tax credit. The total also can't be more than two-thirds of the claiming parent's earned income, or more than what you actually paid."),
    ("Which parent claims child care expenses?",
     "Normally the parent with the lower net income, even if the other parent paid the bills. The higher-income parent can claim only for the weeks or months the other parent was in school full time or part time, unable to care for children, in prison for at least two weeks, or living apart for at least 90 days because the relationship broke down."),
    ("Is the child care deduction a credit or a deduction?",
     "It's a deduction. It comes off your income before tax is worked out, so the money you save depends on your tax bracket. For a parent earning $60,000 in Ontario, a $13,000 claim saves about " + m(R[1]['s']) + "."),
    ("Can I claim day camp and summer camp?",
     "Day camps count as child care. Overnight camps and boarding schools count only up to a weekly limit: $200 a week for a child under 7, $125 for a child 7 to 16, and $275 for a child with the disability tax credit. Lessons that are really education, like tutoring, don't count."),
    ("Can I pay my mother or a teenage relative and claim it?",
     "Paying a grandparent works, as long as they aren't someone who claims an amount for the child, and they give you a receipt with their Social Insurance Number. You can't claim payments to the child's other parent, or to a relative under 18."),
    ("What if both parents have the same income?",
     "If your net incomes are exactly equal, neither of you can claim unless you both agree in writing which one will. That's rare, but it happens with two salaried parents on the same pay scale."),
    ("Do I need receipts for line 21400?",
     "Yes. Keep them in case the CRA asks. A receipt from a person should show their name, address and SIN; a daycare centre or camp should give its name and, ideally, its business number. Cash paid to a babysitter with no receipt is the claim that most often gets refused."),
    ("Does the child care deduction raise my Canada Child Benefit?",
     "It can. The CCB is based on your family's net income, and line 21400 is subtracted before net income. A lower family net income can mean a bigger CCB in the payment year that uses that tax return."),
    ("I live in Quebec. Does this work the same way?",
     "Only on your federal return. Quebec doesn't use this deduction on its provincial return; Revenu Québec has its own refundable tax credit for childcare expenses (line 455) with different limits. From 2026, that Quebec credit covers children up to age 14 instead of 16."),
    ("Can I claim child care if I'm on maternity or parental leave?",
     "Usually not for the weeks you're at home. The expense has to let you, or the other parent, go to work, run a business, do funded research or attend school. Care you pay for while you are on leave and not working generally doesn't qualify."),
]

ex_tbl = table(['Family (Ontario)', 'Child care paid', 'Earned income', 'Deduction', 'Federal saving', 'Ontario saving', 'Tax saved'], rows)
pv_tbl = table(['Province', 'Deduction', 'Federal saving', 'Provincial saving', 'Total'],
               [[n, m(PV[c]['d']), m(PV[c]['fed']), m(PV[c]['prov']) if c != 'QC' else 'Not on the Quebec return', m(PV[c]['s'])]
                for c, n in (('ON', 'Ontario'), ('BC', 'British Columbia'), ('AB', 'Alberta'), ('QC', 'Quebec'))])
lim_tbl = table(['Child', 'Yearly limit', 'Weekly limit*'],
                [['Under 7 on December 31, 2026', '$8,000', '$200'],
                 ['7 to 16 (under 16 at some point in 2026), or older with an infirmity', '$5,000', '$125'],
                 ['Eligible for the disability tax credit, any age', '$11,000', '$275']])

art = f'''<p>For 2026 you can deduct up to <b>$8,000</b> per child under 7, <b>$5,000</b> per child aged 7 to 16 and <b>$11,000</b> per child with the disability tax credit, but never more than two-thirds of the claiming parent's earned income. The lower-income parent usually makes the claim on line 21400. With one preschooler and one school-age child and $14,000 of daycare and camp, a parent earning $60,000 in Ontario deducts $13,000 and keeps about <b>{m(R[1]['s'])}</b> more.</p>

<h2 id="limits">The three limits, and why the smallest one wins</h2>
<p>Every claim is the lowest of three numbers. The first is what you actually paid in 2026. The second is the total of the per-child limits below. The third is two-thirds of the claiming parent's earned income, which means wages, tips, self-employment profit and CPP or QPP disability pension. Interest, rent and investment income don't count toward it.</p>
{lim_tbl}
<p class="note">*Weekly limits are 1/40 of the yearly amount. They apply to overnight camps and boarding schools, and to a higher-income parent who claims for weeks the other parent was a student, ill, in prison or separated.</p>
<p>The limits are a pool for the family, not a cap per child. Say you have a 3-year-old and an 11-year-old: your limit is $13,000, and you can use it all on the 3-year-old's daycare if the older one cost nothing. A child counts in only one row. If your 5-year-old qualifies for the disability tax credit, count them in the $11,000 row and not in the under-7 row too.</p>
<p>Age is checked at the end of the year for the $8,000 group. A child who turns 7 on December 30 drops to $5,000 for the whole year. On the other end, a child who turns 16 during 2026 still counts for 2026, because they were under 16 for part of it.</p>

<h2 id="examples">What families actually save</h2>
<p>These numbers come straight from the calculator above, using Ontario's 2026 rates and treating earned income as the claimant's whole taxable income. Your saving is the deduction times your top tax rate, roughly, so the same claim is worth more to someone in a higher bracket.</p>
<div id="ex-table">{ex_tbl}</div>
<p>Look at the last row. The parent earned only $9,000, so the two-thirds rule caps the claim at $6,000, and at that income there's no tax to save anyway. That doesn't make the claim pointless. It still lowers the parent's net income, which feeds into the Canada Child Benefit and some provincial benefits. File it.</p>
<p>The school-age row is a reminder that the limit is rarely the problem for older kids. Two children aged 9 and 12 give a $10,000 limit, and most families with that pair spend less: a few weeks of day camp in July, an after-school program at the community centre, maybe a sitter for PD days. All of it adds up on the same line.</p>
<p>A parent earning $30,000 in Ontario with one preschooler and $12,000 of daycare deducts $8,000 and saves about {m(LOW['s'])}. Move the same $8,000 claim to a parent earning $120,000 and it saves about {m(HI['s'])}. That gap is why couples sometimes wish the higher earner could claim. In most cases the law doesn't allow it.</p>

<h2 id="who">Which parent puts it on their return</h2>
<p>The rule is simple and strict: the parent (or spouse, or common-law partner) with the lower net income claims. It doesn't matter who paid the daycare or whose name is on the receipt. If one parent earned $95,000 and the other earned $38,000, the $38,000 parent claims, and the deduction is capped at two-thirds of their earned income, about $25,300.</p>
<p>The higher-income parent can claim only for periods when the lower-income one couldn't look after the kids. The Income Tax Act lists four situations:</p>
<ul>
<li>the other parent was attending school (a qualifying program, full time or part time);</li>
<li>a doctor certified they couldn't care for children because of a physical or mental condition;</li>
<li>they were in prison for at least two weeks;</li>
<li>you lived apart because the relationship broke down, for at least 90 days starting in the year.</li>
</ul>
<p>Even then, the higher earner gets a weekly amount, not the full year's limit. If the lower-income parent was a full-time student for 32 weeks and the family has one child under 7, the higher earner can claim up to $200 × 32 = <b>$6,400</b>. The lower-income parent can claim the rest of the year's limit against their own income, if they had any. Form T778 walks through this in Parts C and D.</p>
<p>Single parents and separated parents living apart for the whole year just claim their own expenses; there's no "supporting person" to compare with.</p>

<h2 id="what">What counts as child care, and what doesn't</h2>
<p>The Act's test is purpose. The care has to be provided in Canada, by a Canadian resident, so that you or the other parent can work, run a business, do funded research or go to school. Inside that test, most of what Canadian families pay for qualifies:</p>
<ul>
<li>licensed daycare centres, home daycares, and the before- and after-school programs run at many schools;</li>
<li>day camps during summer, March break and winter break;</li>
<li>a nanny or babysitter, including a grandparent or an adult relative, as long as they give you a receipt with their SIN;</li>
<li>overnight camps and boarding schools, but only up to the weekly limit for each week the child was there.</li>
</ul>
<p>Some things look like child care but aren't. Medical or hospital care, clothing, transportation and tuition-type education are excluded by law, and so is room and board. A piano lesson or a tutoring session is education, not care. Payments to the child's other parent don't count, and neither do payments to anyone under 18 who's related to you.</p>
<p>If your daycare fee dropped under the Canada-wide early learning and child care agreements, your claim drops too. You can only deduct what you actually paid, after any subsidy or reimbursement.</p>

<h2 id="province">Does your province change the answer?</h2>
<p>Outside Quebec, the same line 21400 amount is deducted on the federal return and on the provincial or territorial one, so you save at both rates. Here's the calculator's default family (one child under 7, one aged 7 to 16, $14,000 paid, $60,000 earned) in four provinces:</p>
{pv_tbl}
<p>Quebec is the exception. A Quebec parent still claims line 21400 on the federal return, but the federal saving is smaller because of the Quebec abatement, a 16.5% reduction of federal tax that Quebec residents get. On the Quebec return there's no deduction at all. Instead, Revenu Québec pays a refundable tax credit for childcare expenses on line 455, worked out on Schedule C with its own limits and rates that depend on family income. Starting with 2026, that Quebec credit covers children up to 14 rather than 16. This calculator shows only the federal part for Quebec.</p>
<p>Some provinces add their own help on top. Ontario, for example, has a separate refundable child care tax credit for lower- and middle-income families. Those programs aren't included here.</p>

<h2 id="mistakes">Small mistakes that cost a claim</h2>
<p>The most common one is the wrong parent claiming. Tax software usually catches it once both returns are linked, but if you file separately, check who has the lower net income before you submit.</p>
<p>Next comes missing paperwork. Paying a sitter in cash is legal, and so is claiming it, but without a receipt that shows their name, address and SIN, the CRA can deny it in a review. Ask for one receipt at the end of the year rather than chasing it in April.</p>
<p>Another is double counting. Children's fitness and arts programs used to have their own credits, and some parents still try to put a hockey league on line 21400. A sports program counts only if it's really supervision while you work, like a full-day camp, not a weekly practice.</p>
<p>And don't forget the year. Fees paid in 2026 for care in 2026 go on the 2026 return. A January 2027 payment for December care goes on the 2027 return, because the year of payment is what counts.</p>

<h2 id="faq" style="margin-top:22px">Frequently asked questions</h2>
''' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + f'''
<p class="note">Sources (checked {CHK}): <a href="https://laws-lois.justice.gc.ca/eng/acts/i-3.3/section-63.html" rel="nofollow">Income Tax Act, section 63 – Child care expenses</a>; <a href="https://www.canada.ca/en/revenue-agency/services/forms-publications/forms/t778.html" rel="nofollow">CRA Form T778, Child Care Expenses Deduction</a>; <a href="https://www.canada.ca/en/revenue-agency/services/tax/individuals/tax-rates-brackets/current-year.html" rel="nofollow">CRA – 2026 federal and provincial tax rates</a>; <a href="https://www.revenuquebec.ca/en/citizens/income-tax-return/completing-your-income-tax-return/line-by-line-help/451-to-480-refund-or-balance-due/line-455/" rel="nofollow">Revenu Québec – line 455, tax credit for childcare expenses</a>; <a href="https://www.revenuquebec.ca/en/press-room/tax-news/details/2025-09-23/new-age-limit-for-the-refundable-tax-credit-for-childcare-expenses/" rel="nofollow">Revenu Québec – new age limit from 2026</a>. Tax saved is an estimate from this site's 2026 federal and provincial engine, with CPP/QPP and EI credits on the claimant's earnings. Not tax advice.</p>'''

# ---- form + calc ----
orig = open(os.path.join(os.environ.get('HL_ORIG', '/tmp/hl_orig'), P.lstrip('/')), encoding='utf-8').read()
form = re.search(r'<form class="card" id="form".*?</form>', orig, re.S).group(0)
form = form.replace('<span>Children eligible for the disability tax credit</span>',
                    '<span>Children eligible for the disability tax credit (count each child once)</span>')
form = form.replace('<label class="f"><span>Province or territory</span>',
                    '<label class="f"><span>Claimant\'s taxable income (blank = same as earned income)</span><div class="money"><input id="ti" inputmode="decimal" value="" placeholder="optional"></div></label><label class="f"><span>Province or territory</span>', 1)
assert 'id="ti"' in form

calc = r"""function calc(){const lim=num('k1')*8000+num('k2')*5000+num('k3')*11000,ei=num('ei'),paid=num('e'),two=ei*2/3,d=Math.max(0,Math.min(paid,lim,two)),c=$('pv').value,qc=c==='QC',
 ti=String($('ti').value).trim()?num('ti'):ei,
 cr=Math.max(0,Math.min(ei,C.ympe)-C.ybe)*(qc?C.qppBase:C.cppBase)+Math.min(ei,C.eiMax)*(qc?C.eiQC:C.ei)+(qc?Math.min(ei,C.qpipMax)*C.qpip:0),
 a=itax(ti,c,cr),b=itax(ti-d,c,cr),fs=a.fed-b.fed,ps=qc?0:a.prov-b.prov,s=fs+ps,
 why=d===paid?'what you paid':d===lim?'the limit for your children':'2/3 of earned income';
 return big('Deduction (line 21400)',cad(d,0),'saves about '+cad(s,0)+' in tax')+kv([['Limit for your children',cad(lim,0)],['2/3 of earned income',cad(two,0)],['Expenses paid',cad(paid,0)],['Claim is capped by',why],['Not deductible this year',cad(Math.max(0,paid-d),0)],['Federal tax saved',cad(fs,0),'pos'],[qc?'Quebec return':pname(c)+' tax saved',qc?'no deduction – see Revenu Québec line 455 credit':cad(ps,0),'pos']])}"""

out = build(P, 'Child Care Expense Deduction Canada 2026 – How Much Can I Claim? (Line 21400)',
            'Line 21400 for 2026: $8,000 per child under 7, $5,000 aged 7–16, $11,000 with the DTC, capped at 2/3 of earned income. Tax saved by province, examples, who claims.',
            art, FAQ, form=form, calc=calc)
add_top(out, [('By', 'Hong Life Calculators'), ('Checked', 'Dec 12, 2026'), ('Sources', 'Income Tax Act s. 63, CRA, Revenu Québec')],
        [('form', 'Calculator'), ('limits', 'The three limits'), ('examples', 'What families save'), ('who', 'Which parent claims'),
         ('what', 'What counts as child care'), ('province', 'Province by province'), ('mistakes', 'Small mistakes'), ('faq', 'FAQ')],
        'On this page', views=('#ex-table', 'en'))
print(out)
