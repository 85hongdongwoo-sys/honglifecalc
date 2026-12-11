"""US federal estate tax calculator (2026-12-11). Examples use the page's own formula:
base = max(0, gross estate - deductions) + adjusted taxable gifts;
exclusion = basic exclusion amount (year of death) + min(DSUE, that year's basic exclusion amount);
tax = max(0, tentative(base) - tentative(exclusion) - gift tax already paid), tentative() = IRC 2001(c) table.
Calc fixed: added year of death (2025 / 2026 / 2027) instead of a fixed $15,000,000; DSUE input was uncapped (DSUE can never
exceed the basic exclusion amount, so it is now capped at the selected year's amount); added optional "gift tax already paid"
(IRC 2001(b)(2)); output now shows unified credit, effective rate and whether Form 706 must be filed.
Official figures checked December 11, 2026:
- IRS "What's new - Estate and gift tax" (irs.gov/businesses/small-businesses-self-employed/whats-new-estate-and-gift-tax):
  basic exclusion 2025 $13,990,000, 2026 $15,000,000, 2027 $15,480,000; annual gift exclusion 2025 $19,000, 2026 $19,000,
  2027 $20,000; Working Families Tax Cuts law (the "One Big Beautiful Bill"), P.L. 119-21, signed July 4, 2025, raised the basic
  exclusion amount to $15,000,000 for 2026; portability elected on a timely filed estate tax return.
- IRS news release IR-2025 (irs.gov/node/151941), Rev. Proc. 2025-32: 2026 BEA $15,000,000 (up from $13,990,000), annual gift
  exclusion stays $19,000, gifts to a non-citizen spouse $194,000 for 2026.
- IRS Rev. Proc. 2026-35 (irs.gov/pub/irs-drop/rp-26-35.pdf), sec. 3.44 and 3.46: 2027 BEA $15,480,000; annual exclusion $20,000;
  non-citizen spouse $201,000.
- IRC 2001(b), (c) (govinfo.gov U.S. Code): tax = tentative tax on taxable estate + adjusted taxable gifts minus gift tax payable
  on post-1976 gifts; rate table 18% up to $10,000 ... $345,800 + 40% over $1,000,000.
- IRS Instructions for Form 706 (rev. 07/2026, decedents dying in 2026): due 9 months after death, Form 4768 automatic 6-month
  extension of time to file; tax due within 9 months; Table A bases; filing required if gross estate + adjusted taxable gifts
  > $15,000,000; return required to elect portability regardless of size; DSUE = lesser of basic exclusion amount and unused
  amount; last deceased spouse rule; late election under Rev. Proc. 2022-32 by the 5th anniversary of death, with the header
  "Filed Pursuant to Rev. Proc. 2022-32 to Elect Portability under section 2010(c)(5)(A)"; basic credit 2026 $5,945,800;
  marital deduction generally not allowed if surviving spouse is not a U.S. citizen, except property passing in a QDOT;
  charitable deduction (sec. 2055); life insurance included if payable to the estate or if decedent held incidents of ownership;
  Form 712 from insurers; administration expenses deductible.
- IRS "Update to the extension of time to elect portability" (irs.gov/node/112316): Rev. Proc. 2022-32, 5 years, only estates
  not otherwise required to file.
- IRS "Frequently asked questions on estate taxes": all property included in the gross estate that passes to the surviving spouse
  is eligible for the marital deduction; charity deductible; 9 months + up to 6-month extension, tax still due on the due date;
  IRC 1014 basis = fair market value at date of death.
- IRS "Estate tax" page: gross estate definition; deductions: mortgages and other debts, administration expenses, property
  passing to surviving spouses, qualified charities.
Left out (could not verify on an official source today): each state's estate/inheritance tax threshold and the list of states;
GST exemption figure; Form 709 filing threshold; funeral expenses wording; 2025 non-citizen-spouse figure.
"""
import sys; sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/us/estate-tax-calculator.html'
CHK = 'December 11, 2026'
BEA = {2025: 13990000, 2026: 15000000, 2027: 15480000}
RT = [(10000, .18), (20000, .20), (40000, .22), (60000, .24), (80000, .26), (100000, .28), (150000, .30), (250000, .32),
      (500000, .34), (750000, .37), (1000000, .39), (float('inf'), .40)]


def tent(x):
    t, lo = 0.0, 0
    for hi, r in RT:
        if x > lo:
            t += (min(x, hi) - lo) * r
        lo = hi
    return t


def est(yr, e, d, lg=0, dsue=0, gtp=0):
    tx = max(0, e - d) + lg
    ds = min(dsue, BEA[yr])
    ex = BEA[yr] + ds
    owe = max(0, tent(tx) - tent(ex) - gtp)
    return dict(tx=tx, ex=ex, cr=tent(ex), owe=owe, over=max(0, tx - ex), eff=(owe / e if e else 0))


def d0(x): return f'${x:,.0f}'
def m(x): return f'${x / 1e6:,.2f} million'.replace('.00 million', ' million')


# ---------- examples ----------
E = [
    ('Calculator default: widow(er), 2026', 2026, 18e6, 1e6, 0, 0),
    ('Died in 2025, small business owner', 2025, 14.5e6, .3e6, 0, 0),
    ('Same estate, death in 2026', 2026, 14.5e6, .3e6, 0, 0),
    ('Gave $8 million away earlier, 2026', 2026, 10e6, 0, 8e6, 0),
    ('$25 million, $10 million to charity, 2026', 2026, 25e6, 10e6, 0, 0),
    ('$20 million estate, death in 2027', 2027, 20e6, .5e6, 0, 0),
    ('Survivor with $15M DSUE, 2027', 2027, 28e6, .5e6, 0, 15e6),
    ('Survivor without DSUE, 2027', 2027, 28e6, .5e6, 0, 0),
]
R = {}
ex_rows = []
for lab, yr, e, d, lg, ds in E:
    r = est(yr, e, d, lg, ds); R[lab] = r
    ex_rows.append([lab, str(yr), d0(e), d0(d), d0(lg), d0(r['ex']), d0(r['owe'])])
r1, r2, r3, r4, r5, r6, r7, r8 = [R[x[0]] for x in E]
CR = {y: tent(BEA[y]) for y in BEA}
# rate table rows
rt_rows, lo = [], 0
for hi, r in RT:
    base = tent(lo)
    rt_rows.append([d0(lo) + (' – ' + d0(hi) if hi != float('inf') else ' and up'), d0(base), f'{int(r * 100)}%'])
    lo = hi
# by-size table for 2026, single person, no deductions
size_rows = []
for v in [5e6, 10e6, 15e6, 16e6, 20e6, 25e6, 30e6, 50e6, 100e6]:
    a = est(2026, v, 0); b = est(2026, v, 0, 0, 15e6)
    size_rows.append([d0(v), d0(a['owe']), f"{a['eff'] * 100:.1f}%", d0(b['owe'])])

form = '''<form class="card" id="form" onsubmit="return false"><h2>Your numbers</h2><style>.money::before{content:"$"}</style><label class="f"><span>Year of death</span><select id="yr"><option value="2025">2025 (exclusion $13,990,000)</option><option value="2026" selected>2026 (exclusion $15,000,000)</option><option value="2027">2027 (exclusion $15,480,000)</option></select></label><label class="f"><span>Gross estate (all assets, incl. life insurance)</span><div class="money"><input id="e" inputmode="decimal" value="18,000,000"></div><small>Fair market value on the date of death: home, investments, retirement accounts, business, and life insurance you owned.</small></label><label class="f"><span>Debts, expenses, charity, marital deduction</span><div class="money"><input id="d" inputmode="decimal" value="1,000,000"></div><small>Everything left to a U.S.-citizen spouse or a qualified charity counts here.</small></label><label class="f"><span>Lifetime taxable gifts made</span><div class="money"><input id="lg" inputmode="decimal" value="0"></div><small>Only the part of each gift above the annual exclusion ($19,000 per person in 2026).</small></label><label class="f"><span>Unused exemption from late spouse (DSUE)</span><div class="money"><input id="dsue" inputmode="decimal" value="0"></div><small>Only if a Form 706 was filed for your spouse to elect portability. Can’t be more than the basic exclusion amount.</small></label><label class="f"><span>Gift tax already paid on those gifts</span><div class="money"><input id="gtp" inputmode="decimal" value="0"></div><small>Usually $0. Gift tax is only paid once lifetime gifts pass the exclusion.</small></label></form>'''

calc = '''function calc(){const Y={'2025':13990000,'2026':15000000,'2027':15480000},y=$('yr')?$('yr').value:'2026',bea=Y[y]||15e6,gross=num('e');
 const tx=Math.max(0,gross-num('d'))+num('lg'),rawDs=num('dsue'),ds=Math.min(rawDs,bea),ex=bea+ds,cr=tent(ex),gtp=$('gtp')?num('gtp'):0,owe=Math.max(0,tent(tx)-cr-gtp),file=gross+num('lg')>bea;
 const rows=[['Tax base (taxable estate + lifetime gifts)',usd(tx,0)],['Basic exclusion amount '+y,usd(bea,0)],['Unused exemption from spouse (DSUE)',usd(ds,0)+(rawDs>bea?' (capped)':'')],['Total exclusion',usd(ex,0)],['Tentative tax on tax base',usd(tent(tx),0)],['Unified credit (tax on the exclusion)','−'+usd(cr,0)]];
 if(gtp>0)rows.push(['Gift tax already paid','−'+usd(gtp,0)]);
 rows.push(['Amount over the exclusion',usd(Math.max(0,tx-ex),0),'t'],['Federal estate tax due',usd(owe,0),'neg'],['Share of gross estate',gross>0?pc(owe/gross):'0%']);
 return big('Federal estate tax',usd(owe,0),'Due 9 months after death')+kv(rows)+'<p class="note">'+(file?'Form 706 is required: gross estate plus taxable gifts is over '+usd(bea,0)+'.':'No Form 706 required by size. File one anyway if a spouse survives and you want to keep the unused exclusion (portability).')+' Some states have their own estate or inheritance tax with lower thresholds.</p>'}'''

art = f'''
<p>For deaths in 2026, the federal estate tax only applies to the part of an estate above <b>$15,000,000</b> per person, and that part is taxed at 40%. A married couple can shelter up to $30 million if the first spouse’s unused exclusion is kept with a Form 706 (portability). For 2027 the IRS has set the amount at $15,480,000.</p>

<h2 id="figures">Estate and gift tax numbers for 2025, 2026 and 2027</h2>
<p>The key number is the <i>basic exclusion amount</i>. That is how much a person can leave (or give away during life) before any federal estate or gift tax is owed. The 2025 tax law – officially Public Law 119-21, signed July 4, 2025, and known as the One Big Beautiful Bill Act (the IRS now calls it the Working Families Tax Cuts law) – set it at $15 million for 2026. The IRS then adjusts it for inflation each year.</p>
{table(['', '2025', '2026', '2027'], [
    ['Basic exclusion amount (per person)', '$13,990,000', '$15,000,000', '$15,480,000'],
    ['Couple with portability (two exclusions)', '$27,980,000', '$30,000,000', '$30,960,000'],
    ['Unified credit (tax on the exclusion)', d0(CR[2025]), d0(CR[2026]), d0(CR[2027])],
    ['Top rate', '40%', '40%', '40%'],
    ['Annual gift exclusion, per person you give to', '$19,000', '$19,000', '$20,000'],
    ['Annual gifts to a spouse who isn’t a U.S. citizen', '–', '$194,000', '$201,000'],
    ['Form 706 due', '9 months after death', '9 months after death', '9 months after death'],
])}
<p>The year that matters is the year of death, not the year the return is filed. Someone who died in November 2025 uses $13,990,000 even though the return is due in August 2026. Pick the year in the calculator.</p>

<h2 id="examples-h">Estate tax examples at common amounts</h2>
<p>All rows below come from this page’s calculator. “Deductions” means debts, costs of settling the estate, gifts to charity and anything left to a U.S.-citizen spouse.</p>
<div id="ex-table">{table(['Situation', 'Year', 'Gross estate', 'Deductions', 'Lifetime gifts', 'Exclusion', 'Estate tax'], ex_rows)}</div>
<p>The default case is a widow with an $18 million estate and $1 million of debts and costs. The tax base is $17 million, which is $2 million over the 2026 exclusion. Tax: <b>{d0(r1['owe'])}</b>. That is {r1['eff'] * 100:.1f}% of the whole estate, even though the rate on the top slice is 40%.</p>
<p>Rows two and three show how much the year of death matters. The same $14.5 million estate with $300,000 of debts owes {d0(r2['owe'])} for a 2025 death and nothing for a 2026 death, because $14.2 million sits under the new $15 million line.</p>
<p>Row four surprises people. Giving money away while alive doesn’t dodge the tax once you’re over the annual exclusion: the $8 million of taxable gifts is added back at death. A $10 million estate plus $8 million of gifts is taxed like an $18 million estate with no gifts, so the bill is {d0(r4['owe'])}.</p>
<p>The last two rows are the same surviving spouse dying in 2027 with $28 million. With her late husband’s full $15 million DSUE, her exclusion is $30.48 million and she owes {d0(r7['owe'])}. If nobody filed his Form 706, she owes <b>{d0(r8['owe'])}</b>. A single tax return for the first spouse was worth almost five million dollars to the children.</p>

<h2 id="how">How the calculation works</h2>
<p>The IRS doesn’t just subtract $15 million and multiply by 40%. The law uses a few steps, and the calculator follows them:</p>
<ol>
<li>Add up the gross estate: everything owned at death, at market value on that day.</li>
<li>Subtract deductions to get the taxable estate.</li>
<li>Add adjusted taxable gifts – gifts made since 1976 above the annual exclusion.</li>
<li>Run that total through the rate table to get the “tentative tax”.</li>
<li>Subtract the unified credit, which is the tentative tax on the exclusion amount. For 2026 that credit is {d0(CR[2026])}.</li>
<li>Subtract any gift tax actually paid on those lifetime gifts.</li>
</ol>
<p>For the default case: tentative tax on $17,000,000 is {d0(tent(17e6))}. Minus the {d0(CR[2026])} credit leaves {d0(r1['owe'])}. Same answer as 40% × $2,000,000, and that is no accident.</p>
<h3>The rate schedule in IRC section 2001(c)</h3>
<p>The table starts at 18% and climbs to 40%. Every rate below 40% stops at $1 million, and the exclusion is far above $1 million. So all the lower brackets are used up by the credit, and every dollar above the exclusion is taxed at 40%. In practice the federal estate tax is a flat 40% on the excess.</p>
<div class="scroll">{table(['Tax base', 'Tax on the amount below', 'Rate on the next dollar'], rt_rows)}</div>

<h2 id="sizes">How much tax at each estate size (2026)</h2>
<p>Single person, no deductions or lifetime gifts, death in 2026. The last column is a surviving spouse who received a full $15 million DSUE.</p>
{table(['Estate', 'Tax, no DSUE', 'Share of estate', 'Tax with $15M DSUE'], size_rows)}
<p>If your family’s assets are well under $15 million, the federal estate tax isn’t your problem. Probate, income tax on inherited retirement accounts and state taxes matter more.</p>

<h2 id="deductions">What lowers the taxable estate</h2>
<h3>Leaving it to your spouse</h3>
<p>All property in the gross estate that passes to the surviving spouse is eligible for the marital deduction. There is no dollar cap. A $40 million estate left entirely to a U.S.-citizen husband or wife owes no federal estate tax at the first death. The tax is only pushed back: whatever the survivor still owns is counted at the second death.</p>
<h3>A spouse who isn’t a U.S. citizen</h3>
<p>Here the marital deduction is generally not allowed. The exception is property that passes into a qualified domestic trust (QDOT), a trust with a U.S. trustee that holds the assets for the spouse. During life you can give a non-citizen spouse up to $194,000 a year in 2026 ($201,000 in 2027) without using any of your exclusion. If your spouse is not a citizen, talk to an estate lawyer before you rely on the calculator’s zero.</p>
<h3>Charity, debts and costs</h3>
<p>Bequests to qualified charities are fully deductible. So are mortgages and other debts the person owed at death, and the costs of settling the estate, such as attorney fees and other expenses of preserving and handing out the assets. Put the total in the second box.</p>
<h3>Life insurance is often forgotten</h3>
<p>A life insurance payout counts if it’s paid to the estate, or if the person who died owned the policy – for example, could change the beneficiary or borrow against it. A $3 million policy can push a $13 million estate over the line. Insurers fill in Form 712 for the executor, showing the amount.</p>

<h2 id="portability">Portability: keeping a late spouse’s unused exclusion</h2>
<p>When the first spouse dies, the part of the exclusion they didn’t use is called the DSUE – the deceased spousal unused exclusion amount. The survivor can add it to their own exclusion, but only if the executor files Form 706 and elects it. No return, no DSUE, even when the first estate owed nothing.</p>
<ul>
<li>The DSUE is the lesser of the basic exclusion amount and what the first spouse didn’t use. That’s why the calculator caps it.</li>
<li>Only the last deceased spouse counts. If the survivor remarries and the new spouse also dies first, the newer DSUE replaces the older one.</li>
<li>The normal deadline is the Form 706 due date: 9 months after death, or 15 months with the automatic 6-month extension on Form 4768.</li>
<li>Missed it? Under Rev. Proc. 2022-32, an estate that wasn’t required to file anyway can still elect portability up to the fifth anniversary of the death. Write “Filed Pursuant to Rev. Proc. 2022-32 to Elect Portability under section 2010(c)(5)(A)” at the top of the return.</li>
</ul>
<p>My view: if a spouse survives and the family has any real chance of growing past one exclusion – a business, a paid-off home in an expensive city, a big 401(k) – file the return. The cost of an appraisal and a preparer is small next to a 40% tax on millions.</p>

<h2 id="deadlines">Deadlines and who pays</h2>
<p>The executor files Form 706 and pays the tax from estate assets, both within 9 months of the date of death. The 6-month extension only gives more time to file; the tax is still due at 9 months, and interest runs on any unpaid amount. Heirs don’t pay federal estate tax out of their own pockets – it comes out of the estate before they receive their share.</p>
<p>Heirs also get a tax break of their own. Under IRC section 1014, the cost basis of inherited property becomes its fair market value at the date of death. Stock bought for $200,000 that is worth $2 million at death can be sold soon after with little or no capital gain tax.</p>

<h2 id="cases">What changes if…</h2>
<h3>…you give money away every year</h3>
<p>Gifts up to the annual exclusion per person – $19,000 in 2026 and $20,000 in 2027 – don’t count at all. A couple with three children and six grandchildren can move 9 × $38,000 = $342,000 a year in 2026 without touching their exclusions. Gifts above that just use up part of the $15 million, which is why the calculator adds them back.</p>
<h3>…the estate is just over the line</h3>
<p>Because the rate is 40% from the first dollar over the exclusion, a $15.2 million estate in 2026 owes $80,000. A $200,000 gift to charity in the will would wipe it out entirely.</p>
<h3>…you live in a state with its own estate tax</h3>
<p>Some states charge their own estate tax, and a few charge an inheritance tax paid by the heirs. State thresholds are often far lower than $15 million and don’t follow the federal number. This calculator only shows the federal tax, so check your state’s department of revenue as well.</p>
'''

FAQ = [
    ('What is the federal estate tax exemption for 2026?', '$15,000,000 per person for deaths in 2026, up from $13,990,000 in 2025. A married couple can use up to $30,000,000 with portability.'),
    ('What is the estate tax exemption for 2027?', '$15,480,000 per person (IRS Rev. Proc. 2026-35), or $30,960,000 for a couple using portability.'),
    ('What is the estate tax rate?', 'The rate table runs from 18% to 40%, but because the exclusion is far above $1 million, every dollar over the exclusion is taxed at 40%.'),
    ('How much estate tax is due on a $20 million estate?', f'For a 2026 death with no deductions or gifts: 40% of $5 million, or {d0(est(2026, 20e6, 0)["owe"])}. For a 2027 death: {d0(est(2027, 20e6, 0)["owe"])}.'),
    ('Do I have to file Form 706 if no tax is owed?', 'Only if the gross estate plus adjusted taxable gifts is over the exclusion ($15,000,000 for 2026), or if you want to elect portability for a surviving spouse.'),
    ('When is Form 706 due?', '9 months after the date of death. Form 4768 gives an automatic 6-month extension to file, but the tax is still due at 9 months.'),
    ('Can I still elect portability if we missed the deadline?', 'Yes, if the estate wasn’t required to file anyway: Rev. Proc. 2022-32 allows filing Form 706 up to the fifth anniversary of the death to elect portability.'),
    ('Is money left to my spouse taxed?', 'Not if your spouse is a U.S. citizen: all property passing to the surviving spouse qualifies for the marital deduction. For a non-citizen spouse the deduction is generally only allowed through a qualified domestic trust (QDOT).'),
    ('What is the annual gift tax exclusion for 2026 and 2027?', '$19,000 per recipient in 2026 and $20,000 in 2027. Gifts to a non-citizen spouse: $194,000 (2026) and $201,000 (2027).'),
    ('Do lifetime gifts reduce the estate tax exemption?', 'Yes. Taxable gifts above the annual exclusion are added to the estate at death, so they use up part of the same exclusion.'),
    ('Do heirs pay estate tax?', 'No, the estate pays it before assets are handed out. Some states have an inheritance tax that heirs do pay.'),
]

art += '<h2 id="faq" style="margin-top:22px">Frequently asked questions</h2>' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + f'''
<p class="note">Sources (checked {CHK}): <a href="https://www.irs.gov/businesses/small-businesses-self-employed/whats-new-estate-and-gift-tax" rel="nofollow">IRS – What’s new, estate and gift tax</a>; <a href="https://www.irs.gov/node/151941" rel="nofollow">IRS news release on Rev. Proc. 2025-32 (2026 amounts)</a>; <a href="https://www.irs.gov/pub/irs-drop/rp-26-35.pdf" rel="nofollow">IRS Rev. Proc. 2026-35 (2027 amounts)</a>; <a href="https://www.govinfo.gov/link/uscode/26/2001" rel="nofollow">26 U.S.C. § 2001 (rate schedule)</a>; <a href="https://www.irs.gov/instructions/i706" rel="nofollow">IRS Instructions for Form 706</a>; <a href="https://www.irs.gov/businesses/small-businesses-self-employed/frequently-asked-questions-on-estate-taxes" rel="nofollow">IRS – FAQ on estate taxes</a>; <a href="https://www.irs.gov/businesses/small-businesses-self-employed/estate-tax" rel="nofollow">IRS – Estate tax</a>; <a href="https://www.irs.gov/node/112316" rel="nofollow">IRS – Rev. Proc. 2022-32 portability relief</a>. Examples calculated with this page’s formula. General information, not tax or legal advice.</p>'''

TITLE = 'Estate Tax Calculator 2026 & 2027 – $15M Exemption, 40% Rate'
DESC = 'Federal estate tax for 2026 deaths: $15,000,000 exemption ($15,480,000 in 2027), 40% rate, portability, marital deduction and Form 706 deadline, with examples.'

if __name__ == '__main__':
    for r in ex_rows: print(r)
    for r in size_rows: print(r)
    print(CR)
    out = build(P, TITLE, DESC, art, FAQ, form=form, calc=calc)
    add_top(out, [('By', 'Hong Life Calculators'), ('Checked', CHK), ('Sources', 'IRS, U.S. Code')],
            [('form', 'Calculator'), ('figures', '2025–2027 figures'), ('examples-h', 'Examples'), ('how', 'How it’s calculated'),
             ('sizes', 'Tax by estate size'), ('deductions', 'Deductions'), ('portability', 'Portability (DSUE)'),
             ('deadlines', 'Deadlines & who pays'), ('cases', 'What changes if…'), ('faq', 'FAQ')],
            'On this page', ('#ex-table', 'en'))
    print(out)
