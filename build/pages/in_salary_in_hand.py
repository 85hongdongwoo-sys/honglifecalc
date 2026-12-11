"""India salary in-hand calculator (2026-12-11). Indian English, Rs/lakh.

Page formula (re-implemented below as calc()):
  basic = CTC x basic% ; PF wage per month = basic/12 (full), min(basic/12, 25,000) (cap, from 17 Sep 2026),
  min(basic/12, 15,000) (cap15, old ceiling) or 0 ; employee EPF = employer EPF = 12% of PF wage x 12.
  gross salary = CTC - employer EPF - other CTC parts not paid as salary (gratuity, insurance);
  taxable = gross - standard deduction (Rs 75,000, or salary if lower). Professional tax is NOT deducted
  (s.202(2) disallows s.19(1) Table Sl. No. 1 under the new regime).
  tax = slab tax (s.202(1)); rebate s.156(2): nil up to Rs 12 lakh, above that tax capped at income - 12 lakh
  (marginal relief); surcharge 10% > 50 lakh, 15% > 1 crore, 25% > 2 crore with marginal relief at each step;
  cess 4% on tax + surcharge. in-hand = gross - employee EPF - professional tax - tax.

Calc fixes vs original: (1) no surcharge above Rs 50 lakh taxable income (a Rs 80 lakh CTC was short by ~Rs 1.9 lakh tax);
(2) EPF always on full basic - added a choice: full basic / capped at the new Rs 25,000 wage ceiling (Rs 3,000 a month) /
old Rs 15,000 ceiling / no EPF; (3) standard deduction could exceed a tiny salary; (4) added "other CTC parts" input
and a full breakdown (gross, taxable income, slab tax, rebate/marginal relief, surcharge, cess). ids ctc, bp, pt kept;
added pf, oth.
Cross-page: build/patch_in_salary_hi.py fixes /hi/salary-in-hand-calculator.html (deducted professional tax from
taxable income under the new regime; EPF cap still Rs 15,000; surcharge without marginal relief).

Official figures checked 11 December 2026:
- Income Tax Department, Income-tax Act 2025 s.202 https://www.incometaxindia.gov.in/w/section-202-78 :
  new-regime rates nil to 4 lakh, 5% 4-8, 10% 8-12, 15% 12-16, 20% 16-20, 25% 20-24, 30% above 24 lakh;
  s.202(2) total income computed without s.19(1) Table Sl. No. 1 and Chapter VIII deductions (except 124, 125(2), 146).
- s.19 https://www.incometaxindia.gov.in/w/section-19-206 : Sl.1 tax on employment under Art. 276(2) (entire amount);
  Sl.2 standard deduction Rs 75,000 or salary, whichever is less, where tax is under s.202(1) (else Rs 50,000).
- s.156 https://www.incometaxindia.gov.in/w/section-156-88 : resident individual under s.202(1): rebate 100% of tax up to
  Rs 60,000 if total income <= Rs 12 lakh; above 12 lakh, relief = tax minus (income - 12 lakh) where tax exceeds that.
- PIB New India Samachar 16-28 Feb 2026, p.25 https://newindiasamachar.pib.gov.in/WriteReadData/flipbook/2026/Feb/2nd/English/files/basic-html/page25.html :
  Budget 2026 - no changes to income tax slabs or exemptions; Income Tax Act 2025 takes effect 1 April 2026.
- Finance Bill 2026 (Bill No. 3 of 2026) clause 3, e-Gazette https://egazette.gov.in/WriteReadData/2026/269757.pdf and
  https://incometaxindia.gov.in/Budgets%20and%20Bills/2026/Finance_Bill-2026.pdf : tax year 2026-27, s.202 individuals:
  surcharge 10% (>50 lakh to 1 crore), 15% (>1 to 2 crore), 25% (>2 crore, income other than dividend/capital gains),
  marginal relief; Health and Education Cess 4% of tax + surcharge. Enacted as Finance Act, 2026 (4 of 2026), Gazette
  30 March 2026 per corrigendum https://egazette.gov.in/WriteReadData/2026/271980.pdf .
- Ministry of Labour & Employment / PIB 16 Sep 2026 https://www.labour.gov.in/static/uploads/2026/09/4f607a88c5342aeb980c6b999997caab.pdf :
  EPFO mandatory-coverage wage ceiling raised from Rs 15,000 to Rs 25,000 a month, effective 17 September 2026; EPF, EPS, EDLI.
- EPFO FAQ https://www.epfindia.gov.in/site_en/FAQ.php : employee and employer contribution 12% of wages (basic + DA).
- PIB factsheet on labour codes https://pib.gov.in/FactsheetDetails.aspx?Id=150473 : if excluded parts (bonus, HRA, conveyance,
  overtime, commission) exceed 50% of total remuneration, the excess is added back to wages.
- Ministry of Labour (PIB) 21 Nov 2025 https://labour.gov.in/sites/default/files/pib2192463.pdf : four labour codes in force
  from 21 November 2025; fixed-term employees get gratuity after one year.
- Constitution Art. 276(2) cap Rs 2,500 a year: Supreme Court, Cantonment Board Mathura v. Krishna Bricks (12 Sep 1996)
  https://api.sci.gov.in/jonew/judis/15111.pdf (raised from Rs 250 by the 60th Amendment, 1988); text also at
  https://legislative.gov.in/constitution-of-india .
Left out (not verified on an official site today): state-wise professional tax slabs (Maharashtra/Karnataka etc.), EPS 8.33%
split under the new ceiling, EPF interest rate, old-regime slabs for tax year 2026-27, the Rs 7.5 lakh employer-contribution
perquisite limit, gratuity % of basic, TDS section numbers under the 2025 Act.
"""
import sys
sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/in/salary-in-hand-calculator.html'
CHK = '11 December 2026'

NS = [(400000, 0), (800000, .05), (1200000, .10), (1600000, .15), (2000000, .20), (2400000, .25), (float('inf'), .30)]


def slab(t):
    x = 0; lo = 0
    for hi, r in NS:
        if t > lo: x += (min(t, hi) - lo) * r
        lo = hi
    return x


def base(t):
    s = slab(t)
    return 0 if t <= 1200000 else min(s, t - 1200000)


def sr(t):
    return .25 if t > 2e7 else .15 if t > 1e7 else .10 if t > 5e6 else 0


def itax(t):
    if t <= 0: return dict(slab=0, reb=0, tax=0, sur=0, cess=0, total=0)
    b = base(t); tot = b * (1 + sr(t))
    for th in (2e7, 1e7, 5e6):
        if t > th:
            a = base(th); tot = min(tot, a * (1 + sr(th)) + t - th); break
    return dict(slab=slab(t), reb=slab(t) - b, tax=b, sur=tot - b, cess=tot * .04, total=tot * 1.04)


def calc(c, bp=40, pt=2500, pf='full', oth=0):
    b = c * bp / 100; mb = b / 12
    w = 0 if pf == 'no' else min(mb, 25000) if pf == 'cap' else min(mb, 15000) if pf == 'cap15' else mb
    pfy = w * .12 * 12
    gross = max(0, c - pfy - oth); sd = min(75000, gross); ti = gross - sd; t = itax(ti)
    net = gross - pfy - pt - t['total']
    return dict(pf=pfy, gross=gross, ti=ti, tax=t['total'], t=t, net=net, m=net / 12)


def ind(x):
    s = str(int(round(abs(x))))
    if len(s) > 3:
        h, t = s[:-3], s[-3:]; parts = []
        while len(h) > 2:
            parts.insert(0, h[-2:]); h = h[:-2]
        if h: parts.insert(0, h)
        s = ','.join(parts) + ',' + t
    return ('−' if round(x) < 0 else '') + '₹' + s


def lk(x):
    return f'₹{x/1e7:.2f} crore' if x >= 1e7 else (f'₹{x/1e5:g} lakh')


def bis(f, lo, hi):
    for _ in range(100):
        m = (lo + hi) / 2
        if f(m) > 0: hi = m
        else: lo = m
    return hi


# ---------- worked numbers ----------
D12 = calc(1200000)
D13 = calc(1300000)
D15 = calc(1500000)
D20 = calc(2000000)
D20c = calc(2000000, pf='cap')
D25 = calc(2500000)
# CTC where tax starts (40% basic, full EPF)
START = bis(lambda c: calc(c)['tax'] - 0.5, 1e6, 2e6)
# taxable income where marginal relief ends
MR_END = bis(lambda t: ((t - 1200000) - slab(t)), 1200001, 1400000)
MR_CTC = bis(lambda c: calc(c)['ti'] - MR_END, 1e6, 2e6)

ctc_rows = []
for c in [300000, 500000, 600000, 800000, 1000000, 1200000, 1350000, 1500000, 1800000, 2000000, 2500000, 3000000, 4000000, 5000000, 7500000]:
    r = calc(c)
    ctc_rows.append([lk(c), ind(c * .4 / 12 * .12), ind(r['tax']), ind(r['m']), f'{r["net"]/c*100:.1f}%'])

pf_rows = []
for c in [600000, 1200000, 2000000, 3000000]:
    row = [lk(c)]
    for m in ['full', 'cap', 'cap15', 'no']:
        row.append(ind(calc(c, pf=m)['m']))
    pf_rows.append(row)

bp_rows = []
for b_ in [30, 40, 50, 60]:
    r = calc(1500000, bp=b_)
    bp_rows.append([f'{b_}%', ind(1500000 * b_ / 100 / 12), ind(r['pf'] / 12), ind(r['tax']), ind(r['m']), ind(r['pf'] * 2 / 12)])

mr_rows = []
for t in [1200000, 1210000, 1250000, 1270000, 1300000, 1400000]:
    x = itax(t)
    mr_rows.append([ind(t), ind(x['slab']), ind(x['reb']), ind(x['tax']), ind(x['total'])])

sur_rows = []
for t in [5000000, 5050000, 5200000, 6000000, 10100000, 20500000]:
    x = itax(t); plain = base(t) * (1 + sr(t)) * 1.04
    sur_rows.append([lk(t) if t % 100000 == 0 else ind(t), f'{int(sr(t)*100)}%', ind(x['sur']), ind(x['total']), ind(plain - x['total'])])

# Rs 1 lakh more CTC around the rebate edge
H1 = calc(1340000); H2 = calc(1440000)
# Rs 12 lakh with gratuity 57,720 and insurance in CTC
O12 = calc(1200000, oth=60000)
# check-figure for Playwright: 18 lakh default
D18 = calc(1800000)
# 80 lakh CTC: old page (no surcharge) vs now
D80 = calc(8000000)
OLD80 = D80['gross'] - 75000; OLD80 = base(OLD80) * 1.04

# ---------- form + calc ----------
form = '''<form class="card" id="form" onsubmit="return false"><h2>Your numbers</h2><style>.money::before{content:"₹"}</style><label class="f"><span>Annual CTC</span><div class="money"><input id="ctc" inputmode="decimal" value="12,00,000"></div></label><label class="f"><span>Basic pay (% of CTC)</span><input id="bp" inputmode="decimal" value="40"><small>Look at your offer letter. 40% to 50% is common.</small></label><label class="f"><span>EPF deduction</span><select id="pf"><option value="full" selected>12% of full basic</option><option value="cap">12% of basic up to ₹25,000 (₹3,000 a month)</option><option value="cap15">12% of basic up to ₹15,000 (₹1,800, old ceiling)</option><option value="no">No EPF</option></select><small>The ₹25,000 wage ceiling applies from 17 September 2026.</small></label><label class="f"><span>Professional tax (₹/year)</span><input id="pt" inputmode="decimal" value="2,500"><small>Set by your state; never above ₹2,500. Enter 0 if your payslip has none.</small></label><label class="f"><span>Other CTC parts not paid as salary (₹/year)</span><div class="money"><input id="oth" inputmode="decimal" value="0"></div><small>Gratuity, group insurance and similar items shown inside your CTC.</small></label></form>'''

calc_js = '''function calc(){const c=Math.max(0,num('ctc'));if(!c)return big(L.r,R(0),'Enter your annual CTC');
 const b=c*Math.min(100,Math.max(0,num('bp')))/100,mb=b/12,m=$('pf')?$('pf').value:'full';
 const w=m=='no'?0:m=='cap'?Math.min(mb,25000):m=='cap15'?Math.min(mb,15000):mb;
 const pf=w*.12*12,oth=Math.max(0,num('oth')),gross=Math.max(0,c-pf-oth),sd=Math.min(75000,gross),ti=gross-sd,t=itax(ti),pt=Math.max(0,num('pt')),net=gross-pf-pt-t.total;
 return big(L.r,R(net/12),L.y+' '+R(net)+' · '+pc(c?net/c:0)+' of CTC')+kv([['Annual CTC',R(c)],['Employer EPF (part of CTC)',R(-pf),'neg'],['Other CTC parts',R(-oth),'neg'],['Gross salary',R(gross),'t'],['Standard deduction',R(-sd)],['Taxable income',R(ti),'t'],['Tax on slabs',R(t.slab)],['Rebate / marginal relief (s.156)',R(-t.reb)],['Surcharge',R(t.sur)],['Health & education cess 4%',R(t.cess)],[L.tax,R(-t.total),'neg'],['Employee EPF 12%',R(-pf),'neg'],['Professional tax',R(-pt),'neg'],[L.y,R(net),'t'],[L.r,R(net/12),'t'],['Going into your PF each month (you + employer)',R(pf*2/12),'pos']])}
function itax(t){if(t<=0)return {slab:0,reb:0,sur:0,cess:0,total:0};
 const bs=x=>x<=1200000?0:Math.min(slab(x),x-1200000),sr=x=>x>2e7?.25:x>1e7?.15:x>5e6?.10:0;
 const b=bs(t);let tot=b*(1+sr(t));for(const th of [2e7,1e7,5e6]){if(t>th){tot=Math.min(tot,bs(th)*(1+sr(th))+t-th);break}}
 return {slab:slab(t),reb:slab(t)-b,sur:tot-b,cess:tot*.04,total:tot*1.04}}'''

TW = lambda i, h, r: f'<div id="{i}">{table(h, r)}</div>'

art = f'''
<p>On a <b>₹12 lakh CTC</b> in FY 2026-27, with 40% basic pay, EPF on full basic and ₹2,500 professional tax, you take home about <b>{ind(D12['m'])} a month</b> and pay no income tax under the new regime. Salary income stays tax-free up to ₹12.75 lakh a year (₹12 lakh after the ₹75,000 standard deduction). Above that, tax is phased in through marginal relief, and the EPF wage ceiling went up to ₹25,000 a month on 17 September 2026.</p>

<h2 id="figures">The numbers for FY 2026-27</h2>
<p>From 1 April 2026 salary is taxed under the Income-tax Act, 2025. The 1961 Act no longer applies to new income, and the section numbers changed: the old 87A rebate is now section 156, the new-regime slabs sit in section 202, and the standard deduction is in section 19. The Budget on 1 February 2026 left the slabs alone. The government said plainly that there were no changes to the income tax slabs or exemptions.</p>
{table(['Rule', 'FY 2026-27 (tax year 2026-27)'], [
    ['New-regime slabs', 'nil up to ₹4 lakh; 5% ₹4–8 lakh; 10% ₹8–12 lakh; 15% ₹12–16 lakh; 20% ₹16–20 lakh; 25% ₹20–24 lakh; 30% above ₹24 lakh'],
    ['Standard deduction (new regime)', '₹75,000, or your salary if lower'],
    ['Rebate, section 156 (old 87A)', 'full tax up to ₹60,000 if taxable income is ₹12 lakh or less (residents only)'],
    ['Marginal relief', 'just above ₹12 lakh, tax cannot be more than the income above ₹12 lakh'],
    ['Surcharge', '10% above ₹50 lakh, 15% above ₹1 crore, 25% above ₹2 crore (with marginal relief)'],
    ['Health & education cess', '4% of tax plus surcharge'],
    ['Professional tax', 'deducted by your employer; not deductible from taxable income under the new regime'],
    ['EPF, employee share', '12% of basic + DA'],
    ['EPF wage ceiling', '₹25,000 a month from 17 Sep 2026 (₹15,000 before)'],
    ['Professional tax limit (Constitution, Art. 276)', '₹2,500 a year per person'],
])}

<h2 id="how">How CTC turns into take-home pay</h2>
<p>CTC (cost to company) is everything your employer spends on you in a year. Part of it never reaches your bank account. Take the default ₹12 lakh offer and follow the money:</p>
<ul>
<li>Basic pay is 40% of CTC: ₹4,80,000 a year, or ₹40,000 a month.</li>
<li>The employer’s EPF share is 12% of basic: ₹4,800 a month, ₹57,600 a year. It sits inside the CTC but goes to your PF account, not your salary.</li>
<li>That leaves a gross salary of ₹11,42,400.</li>
<li>You also pay 12% of basic into EPF: another ₹57,600 a year.</li>
<li>Professional tax: ₹2,500 a year, the most any state may charge.</li>
<li>Income tax: gross salary minus ₹75,000 standard deduction is ₹10,67,400. That is below ₹12 lakh, so the rebate wipes the tax out.</li>
</ul>
<p>₹11,42,400 − ₹57,600 − ₹2,500 − ₹0 = ₹10,82,300 a year. Divide by 12 and you get about <b>{ind(D12['m'])}</b> a month. As a formula:</p>
<p><b>In-hand = CTC − employer EPF − other non-cash CTC parts − employee EPF − professional tax − income tax (with cess)</b></p>
<p>Your actual credit can differ by a few hundred rupees. Employers spread TDS (tax deducted at source) over the months, and professional tax is not always the same amount every month.</p>

<h2 id="examples">In-hand salary at common CTCs</h2>
<p>All rows assume 40% basic, EPF on full basic, ₹2,500 professional tax and nothing else hidden in the CTC. Switch the view to bars to compare the monthly amounts.</p>
{TW('ex-table', ['CTC', 'Your EPF / month', 'Income tax / year', 'In-hand / month', 'In-hand as % of CTC'], ctc_rows)}
<p>Two things stand out. Up to about {lk(round(START, -3))} CTC there is no income tax at all with this salary split, so the only cuts are PF and professional tax and you keep a steady 90% or so. Past that point tax starts, and by ₹30 lakh the take-home share falls to about {calc(3000000)['net']/3000000*100:.0f}%.</p>
<p>At ₹3 lakh the employee PF is only ₹1,200 a month. Many small employers don’t run PF at all for such pay, so pick “No EPF” if your payslip has none.</p>

<h3>Example: ₹15 lakh CTC</h3>
<p>Basic ₹6 lakh, so each side’s EPF is ₹72,000. Gross salary ₹14,28,000; taxable income ₹13,53,000. Slab tax: 5% of ₹4 lakh (₹20,000) + 10% of ₹4 lakh (₹40,000) + 15% of ₹1,53,000 (₹22,950) = ₹82,950. Too far above ₹12 lakh for marginal relief to help. With 4% cess that is {ind(D15['tax'])}. In-hand: about <b>{ind(D15['m'])}</b> a month.</p>

<h3>Example: ₹20 lakh CTC, two PF choices</h3>
<p>Basic is ₹66,667 a month. With PF on full basic you put in ₹8,000 a month and take home about {ind(D20['m'])}. If your employer only deducts on the ₹25,000 ceiling, PF is ₹3,000 and take-home rises to about <b>{ind(D20c['m'])}</b>, because the employer’s unused PF money is paid as salary instead (and taxed).</p>

<h3>Example: ₹25 lakh CTC</h3>
<p>Taxable income is {ind(D25['ti'])}, which reaches the 30% slab. Tax with cess is {ind(D25['tax'])} a year, about {ind(D25['tax']/12)} a month in TDS. Monthly in-hand: <b>{ind(D25['m'])}</b>.</p>

<h2 id="pf">EPF: full basic or capped?</h2>
<p>EPF law sets a wage ceiling: the level up to which contributions are compulsory. It was ₹15,000 a month since September 2014. The Union Cabinet raised it to <b>₹25,000</b> with effect from 17 September 2026, for EPF, EPS (pension) and EDLI (insurance). So the minimum PF for someone whose basic is at or above the ceiling is now ₹3,000 a month from you and ₹3,000 from the employer, up from ₹1,800.</p>
<p>Many companies still deduct 12% of the full basic. Others stop at the ceiling. Your offer letter or first payslip tells you which. Monthly in-hand by choice (40% basic, ₹2,500 professional tax):</p>
{table(['CTC', 'Full basic', 'Capped at ₹25,000', 'Capped at ₹15,000', 'No EPF'], pf_rows)}
<p>At ₹6 lakh CTC the basic is ₹20,000 a month. That is under ₹25,000, so “full” and “capped at ₹25,000” give the same answer. The ₹15,000 column is how a capped payslip looked before the change; payroll for September 2026 itself may be split between the two.</p>
<p>A higher PF cut is not lost money. It is forced saving with tax-free interest within limits, and it builds your EPS pension. If you are trying to compare two offers, compare CTC minus non-cash items, not in-hand alone.</p>

<h2 id="basic">Why basic pay % matters</h2>
<p>Same ₹15 lakh CTC, different splits:</p>
{table(['Basic % of CTC', 'Basic / month', 'Your EPF / month', 'Tax / year', 'In-hand / month', 'Total PF / month (you + employer)'], bp_rows)}
<p>A higher basic means more PF and less cash now. The labour codes, in force since 21 November 2025, push in that direction: if the allowances left out of “wages” (HRA, conveyance, bonus, overtime, commission) are more than half of your total pay, the extra is added back to wages. So a 30% basic structure is getting rarer, and when HR “restructures” your pay to meet the rule, your in-hand can drop even though CTC stays the same.</p>

<h2 id="relief">The ₹12 lakh line and marginal relief</h2>
<p>A ₹12 lakh limit with a hard cliff would be unfair: earn ₹1 more and pay ₹60,000 tax. Section 156 avoids that. If your taxable income is a little above ₹12 lakh, your tax cannot be more than the amount by which you crossed ₹12 lakh.</p>
{table(['Taxable income', 'Tax on slabs', 'Relief', 'Tax before cess', 'Tax with 4% cess'], mr_rows)}
<p>At ₹12.1 lakh the slab tax is ₹61,500 but you pay only ₹10,000 plus cess. Relief runs out at about {ind(MR_END)} of taxable income; from there the normal slab tax is lower than the excess and applies in full. In CTC terms (40% basic, full PF) the zone runs from about {lk(round(START, -3))} to {lk(round(MR_CTC, -3))}.</p>
<p>One trap: inside this zone nearly every extra rupee of salary goes to tax. A hike from ₹13.4 lakh to ₹14.4 lakh CTC adds ₹1 lakh but only about {ind(H2['net'] - H1['net'])} a year in hand. It still leaves you better off, just by less than you expect.</p>
<p>The rebate is only for residents. If you are a non-resident for the year, the slabs apply from the first rupee above ₹4 lakh, and this calculator will understate your tax.</p>

<h2 id="high">High salaries: surcharge</h2>
<p>Above ₹50 lakh of taxable income a surcharge is added to the tax. The rate is 10% above ₹50 lakh, 15% above ₹1 crore and 25% above ₹2 crore for salary income under the new regime. There is marginal relief at each step too, so crossing ₹50 lakh by ₹50,000 doesn’t cost lakhs.</p>
{table(['Taxable income', 'Surcharge rate', 'Surcharge', 'Total tax with cess', 'Saved by marginal relief'], sur_rows)}
<p>The original version of this calculator skipped the surcharge, so it overstated in-hand pay for very high CTCs. On an ₹80 lakh CTC the difference was about {ind(D80['tax'] - OLD80)} a year.</p>

<h2 id="pt">Professional tax by state</h2>
<p>Professional tax is a state tax on employment, deducted by your employer. The Constitution (Article 276) caps it at <b>₹2,500</b> a year per person, which is why ₹2,500 is a common annual total where the state levies it. Each state that levies it sets its own salary slabs, so we don’t list them here. Check your payslip or your state’s commercial tax department, and enter ₹0 if there is no deduction.</p>
<p>Under the old income tax rules professional tax reduced taxable salary. Under the new regime it does not: section 202(2) switches that deduction off. You still pay it; you just don’t get tax relief for it. On salary income below ₹12.75 lakh it makes no difference anyway.</p>

<h2 id="what-if">What changes if…</h2>
<h3>…your CTC includes gratuity and insurance</h3>
<p>Some offer letters fold gratuity provision and group health premium into CTC. Neither is paid monthly. Enter them in “Other CTC parts”. With ₹60,000 of such items in a ₹12 lakh CTC, monthly in-hand drops from {ind(D12['m'])} to {ind(O12['m'])}.</p>
<h3>…you get a variable bonus</h3>
<p>A performance bonus is paid once and taxed when paid. If it is part of your CTC, leave it out of the CTC box to see the steady monthly pay, then add it separately. Be aware it can push you past ₹12 lakh of taxable income for that year.</p>
<h3>…you choose the old regime</h3>
<p>This calculator uses the new regime, which is the default. The old regime has different slabs, a ₹50,000 standard deduction, and keeps many deductions that the new regime switches off. Use our <a href="/in/income-tax-calculator.html">income tax calculator</a> to compare both before you tell HR your choice.</p>

<h2 id="view">Our take</h2>
<p>Ask HR for the monthly salary breakup before you accept an offer. Two jobs with the same CTC can differ by ₹3,000 to ₹6,000 a month in hand because of the basic %, the PF choice and what else is stuffed into CTC. Compare the breakup, not the headline number.</p>
'''

FAQ = [
    ('What is the in-hand salary for ₹12 lakh CTC in 2026-27?', f'About {ind(D12["m"])} a month with 40% basic, EPF on full basic and ₹2,500 professional tax. Income tax is zero under the new regime because taxable income (₹10.67 lakh) is below ₹12 lakh.'),
    ('Is salary up to ₹12.75 lakh tax-free in FY 2026-27?', 'Yes, under the new regime for a resident. ₹12.75 lakh minus the ₹75,000 standard deduction is ₹12 lakh, and the section 156 rebate cancels tax up to ₹60,000 on income up to ₹12 lakh.'),
    ('Did the tax slabs change in Budget 2026?', 'No. The Budget on 1 February 2026 made no change to slabs or exemptions. What changed is the law: from 1 April 2026 salary is taxed under the Income-tax Act, 2025.'),
    ('What is the in-hand for ₹15 lakh CTC?', f'About {ind(D15["m"])} a month with 40% basic and full EPF. Tax with cess is about {ind(D15["tax"])} a year.'),
    ('What is the in-hand for ₹20 lakh CTC?', f'About {ind(D20["m"])} a month if PF is on full basic (40%), or {ind(D20c["m"])} if your employer deducts PF only on ₹25,000.'),
    ('What is the new EPF wage ceiling?', '₹25,000 a month, effective 17 September 2026. Before that it was ₹15,000. Contributions are 12% from you and 12% from your employer, so the capped minimum is now ₹3,000 a month each.'),
    ('Is professional tax deductible under the new regime?', 'No. Section 202(2) of the Income-tax Act, 2025 removes the deduction for tax on employment. It is still deducted from your pay.'),
    ('How much professional tax will I pay?', 'It depends on your state. The Constitution caps it at ₹2,500 a year per person. Enter ₹0 if your payslip shows none.'),
    ('What is marginal relief in the new regime?', 'If your taxable income is just over ₹12 lakh, the tax cannot exceed the amount above ₹12 lakh. At ₹12.1 lakh you pay ₹10,000 plus cess instead of ₹61,500.'),
    ('Why is my actual in-hand different from the calculator?', 'Common reasons: gratuity, insurance or a bonus inside CTC, PF on a capped basic, TDS spread unevenly across months, or a state that collects professional tax differently in February.'),
]

art += '<h2 id="faq" style="margin-top:22px">Frequently asked questions</h2>' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + f'''
<p class="note">Sources (checked {CHK}): Income Tax Department – Income-tax Act, 2025 <a href="https://www.incometaxindia.gov.in/w/section-202-78" rel="nofollow">s.202 (new regime)</a>, <a href="https://www.incometaxindia.gov.in/w/section-19-206" rel="nofollow">s.19 (standard deduction, tax on employment)</a>, <a href="https://www.incometaxindia.gov.in/w/section-156-88" rel="nofollow">s.156 (rebate)</a>; <a href="https://egazette.gov.in/WriteReadData/2026/269757.pdf" rel="nofollow">Finance Bill 2026, clause 3 (surcharge, cess)</a> and <a href="https://egazette.gov.in/WriteReadData/2026/271980.pdf" rel="nofollow">Finance Act 2026 corrigendum</a> (e-Gazette); <a href="https://newindiasamachar.pib.gov.in/WriteReadData/flipbook/2026/Feb/2nd/English/files/basic-html/page25.html" rel="nofollow">PIB New India Samachar – Budget 2026</a>; <a href="https://www.labour.gov.in/static/uploads/2026/09/4f607a88c5342aeb980c6b999997caab.pdf" rel="nofollow">Ministry of Labour – EPFO wage ceiling ₹25,000</a>; <a href="https://www.epfindia.gov.in/site_en/FAQ.php" rel="nofollow">EPFO FAQ</a>; <a href="https://pib.gov.in/FactsheetDetails.aspx?Id=150473" rel="nofollow">PIB – labour codes factsheet</a>; <a href="https://labour.gov.in/sites/default/files/pib2192463.pdf" rel="nofollow">Ministry of Labour – labour codes in force</a>; <a href="https://legislative.gov.in/constitution-of-india" rel="nofollow">Constitution of India, Art. 276</a> and <a href="https://api.sci.gov.in/jonew/judis/15111.pdf" rel="nofollow">Supreme Court judgment quoting Art. 276(2)</a>. Examples calculated with this page’s formula. Estimates only, not tax advice.</p>'''

TITLE = 'Salary In-Hand Calculator FY 2026-27 – CTC to Take-Home India'
DESC = 'CTC to monthly in-hand salary for FY 2026-27: new-regime tax, ₹75,000 standard deduction, ₹12 lakh rebate, EPF 12% with the new ₹25,000 ceiling.'

if __name__ == '__main__':
    out = build(P, TITLE, DESC, art, FAQ, form=form)
    _h = open(out, encoding='utf-8').read()
    _i = _h.index('function calc(){'); _j = _h.index('\nconst run=', _i)
    _h = _h[:_i] + calc_js + _h[_j:]
    _h = _h.replace('"tax": "Income tax (new regime)"', '"tax": "Income tax (new regime, with cess)"')
    open(out, 'w', encoding='utf-8').write(_h)
    add_top(out, [('By', 'Hong Life Calculators'), ('Checked', CHK), ('Sources', 'Income Tax Department, Ministry of Labour, EPFO, PIB')],
            [('figures', 'FY 2026-27 numbers'), ('how', 'CTC to take-home'), ('examples', 'In-hand at common CTCs'), ('pf', 'EPF: full or capped'),
             ('basic', 'Basic pay %'), ('relief', '₹12 lakh and marginal relief'), ('high', 'Surcharge'), ('pt', 'Professional tax'),
             ('what-if', 'What changes if…'), ('view', 'Our take'), ('faq', 'FAQ')], views=('#ex-table', 'en'))
    print(out)
    print('hike', H1['net'], H2['net'], H2['net']-H1['net'], 'mrctc', MR_CTC);print('12L', D12['m'], '18L', D18['m'], D18['tax'], 'start', START, 'mr_end', MR_END, '80L diff', D80['tax'] - OLD80)
    for r in ctc_rows: print(r)
    for r in pf_rows: print(r)
    for r in mr_rows: print(r)
    for r in sur_rows: print(r)
