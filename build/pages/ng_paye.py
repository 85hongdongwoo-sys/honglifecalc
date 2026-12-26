"""/ng/paye-tax-calculator.html (2026-12-14) - Nigeria PAYE 2026 under the Nigeria Tax Act 2025, English for Nigeria.

Formula (Python ptax() below = new JS calc):
  pension = 8% x pensionable pay (basic + housing + transport); NHF = 2.5% x basic (if ticked);
  rent relief = min(20% x annual rent, N500,000); other = NHIS / life insurance / mortgage-interest figure typed in;
  chargeable income = gross - pension - NHF - other - rent relief (not below 0);
  PAYE = Fourth Schedule bands on chargeable income; PAYE = 0 if gross <= N840,000 (N70,000 national minimum wage x 12,
  NTA s.163 exemption); take-home = gross - pension - NHF - PAYE.

Calculator bugs fixed (calc not shared: grep "[800000,0],[3000000,.15]" -> only this page; no patch script needed):
- Minimum wage exemption (NTA 2025 s.163(1)(s)) was missing: gross N840,000 with no pension/rent gave N6,000 PAYE.
  Now PAYE = 0 when annual gross <= N840,000.
- No way to enter the other deductions the Act allows (NHIS, life insurance/annuity premium, interest on a loan for an
  owner-occupied house). New input #o (ids g, pb, r, h, b kept). It lowers tax only; it is not taken from take-home.
- Output now also shows monthly gross, monthly PAYE, the tax on the next N10,000 (marginal rate), and the minimum-wage line.

Official sources, checked 14 December 2026:
- Nigeria Tax Act 2025 (Act text as gazetted; copy read at africacheck.org/.../NIGERIA-TAX-ACT-2025.pdf, NRS listing at
  nrs.gov.ng/tax-laws/nigeria-tax-act-2025): s.30(2)(a) eligible deductions = NHF, NHIS, Pension Reform Act contributions,
  interest on loans for an owner-occupied residential house, life insurance / deferred annuity premiums, rent relief 20% of
  annual rent paid subject to max N500,000; s.58 + Fourth Schedule: first N800,000 0%, next 2.2m 15%, next 9m 18%,
  next 13m 21%, next 25m 23%, above 50m 25%; s.163(1)(s) exempt: income from an employment where the person earns gross
  income of National Minimum Wage or less.
- fiscalreforms.ng (Presidential Fiscal Policy and Tax Reforms Committee), "Fifty (50) tax exemptions and reliefs ...
  effective from 1 January 2026" (3 Nov 2025): effective 1 Jan 2026; minimum-wage earners exempt; deductions list as above;
  rent relief 20% up to N500,000; compensation for loss of employment up to N50 million exempt; gifts exempt; PRA pensions,
  gratuities exempt.
- statehouse.gov.ng (18 July 2024): national minimum wage N70,000 a month, review after three years.
- PenCom FAQ 2023 (pencom.gov.ng): employee 8%, employer 10% of monthly emoluments; emoluments not less than basic + housing
  + transport; private employers with 3 or more employees; voluntary extra contributions allowed (total deductions not
  above one third of emoluments).
- NHF Act Cap N45 s.4 (fmbn.gov.ng): workers earning N3,000+ a year contribute 2.5% of basic monthly salary; 4% interest;
  s.17 refund at 60 or on retirement if no NHF loan taken.
Left out (not verified on an official page today): NHIS/NHIA employee contribution rate, filing deadlines under the Tax
Administration Act, old PITA CRA/rates comparison, state IRS-specific rules, 2027 changes. nrs.gov.ng PIT guide page
returned no text (navigation only); nrs.gov.ng home page fetch was blocked.
"""
import sys
sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/ng/paye-tax-calculator.html'
CHK = '14 December 2026'
B = [(800000, 0), (3000000, .15), (12000000, .18), (25000000, .21), (50000000, .23), (float('inf'), .25)]
MW = 840000


def prog(x):
    t, lo = 0, 0
    for hi, r in B:
        if x > lo:
            t += (min(x, hi) - lo) * r
        lo = hi
    return max(0, t)


def ptax(g, pb=None, rent=0, nhf_basic=0, other=0):
    pb = g if pb is None else pb
    pen = pb * .08
    nhf = nhf_basic * .025
    rr = min(rent * .2, 500000)
    ti = max(0, g - pen - nhf - other - rr)
    tax = 0 if g <= MW else prog(ti)
    net = g - pen - nhf - tax
    return dict(g=g, pen=pen, nhf=nhf, rr=rr, ti=ti, tax=tax, net=net, nm=net / 12, tm=tax / 12)


def marg(g, **k):
    return (ptax(g + 10000, **k)['tax'] - ptax(g, **k)['tax']) / 10000


def n(x):
    return '₦' + f'{x:,.0f}'


def p(x, d=1):
    return f'{x * 100:.{d}f}%'


form = '''<form class="card" id="form" onsubmit="return false"><h2>Your details</h2><label class="f"><span>Annual gross pay (₦)</span><input id="g" inputmode="decimal" value="6,000,000"><small>Everything your employer pays you in a year: basic, housing, transport and other allowances. Monthly pay × 12.</small></label><label class="f"><span>Pensionable pay – basic + housing + transport (₦)</span><input id="pb" inputmode="decimal" value="6,000,000"><small>Your 8% pension is worked out on this. Check the pension line on your payslip.</small></label><label class="f"><span>Annual rent paid (₦)</span><input id="r" inputmode="decimal" value="1,200,000"><small>Rent relief is 20% of this, capped at ₦500,000. Enter 0 if you own your home or pay no rent.</small></label><label class="chk"><input type="checkbox" id="h"> Deduct National Housing Fund (2.5% of basic)</label><label class="f"><span>Basic salary per year (₦, for NHF)</span><input id="b" inputmode="decimal" value="3,000,000"></label><label class="f"><span>Other allowable deductions per year (₦)</span><input id="o" inputmode="decimal" value="0"><small>NHIS contributions, life insurance or annuity premiums, interest on a loan for the house you live in.</small></label></form>'''

calc = '''function calc(){const g=Math.max(0,num('g')),pen=Math.max(0,num('pb'))*.08,nhf=$('h').checked?Math.max(0,num('b'))*.025:0,oth=$('o')?Math.max(0,num('o')):0,rr=Math.min(Math.max(0,num('r'))*.2,500000);
 const BB=[[800000,0],[3000000,.15],[12000000,.18],[25000000,.21],[50000000,.23],[Infinity,.25]];
 const T=G=>{const ti=Math.max(0,G-pen-nhf-oth-rr);return {ti,tax:G<=840000?0:prog(ti,BB)}};
 const o=T(g),tax=o.tax,net=g-pen-nhf-tax,mr=(T(g+10000).tax-tax)/10000;
 const mw=g<=840000?[['Minimum wage exemption','Gross pay is ₦840,000 a year or less (₦70,000 a month), so no PAYE is due.','pos']]:[];
 return big('Take-home pay per month',mf(net/12),'PAYE '+mf(tax/12)+' a month · gross '+mf(g/12)+' a month')+kv(mw.concat([['Pension (8%)',mf(pen),'neg'],['NHF (2.5% of basic)',mf(nhf),'neg'],['Other allowable deductions',mf(oth)],['Rent relief',mf(rr),'pos'],['Chargeable income',mf(o.ti)],['Annual PAYE',mf(tax),'neg'],['Take-home per year',mf(net),'pos'],['Effective tax rate',pc(tax/Math.max(1,g))],['Tax on your next ₦10,000',mf(mr*10000)+' ('+pc(mr)+')']]))}
'''

# ---------------- numbers ----------------
MON = [70000, 100000, 150000, 250000, 400000, 500000, 750000, 1000000, 2000000, 5000000]
R0 = {m: ptax(m * 12) for m in MON}
TBL = table(['Gross per month', 'Gross per year', 'Pension 8%', 'Annual PAYE', 'PAYE per month', 'Take-home per month', 'Tax share'],
            [[n(m), n(m * 12), n(R0[m]['pen']), n(R0[m]['tax']), n(R0[m]['tm']), n(R0[m]['nm']), p(R0[m]['tax'] / (m * 12))] for m in MON])

# rent relief effect table
RENT = [0, 600000, 1200000, 2500000, 4000000]
RT = table(['Annual rent', 'Rent relief', 'Annual PAYE', 'PAYE saved vs no rent'],
           [[n(r), n(min(r * .2, 500000)), n(ptax(6000000, rent=r)['tax']), n(ptax(6000000)['tax'] - ptax(6000000, rent=r)['tax'])] for r in RENT])

E6 = ptax(6000000, rent=1200000)
E6n = ptax(6000000)
# step by step 6m
s15 = (3000000 - 800000) * .15
s18_6 = (E6['ti'] - 3000000) * .18
# minimum wage edge
MWa = ptax(840000, pb=0)
MWb = ptax(900000)
# 250k/month, split basic
E250 = ptax(3000000, pb=2400000, rent=600000)
E250h = ptax(3000000, pb=2400000, rent=600000, nhf_basic=1500000)
# 1m/month, mortgage interest instead of rent
E1m = ptax(12000000, rent=0)
E1mo = ptax(12000000, rent=0, other=900000)
# big earner 5m/month
E5 = ptax(60000000, rent=6000000)
RAa = ptax(4800000)
RAb = ptax(6000000)
# couple-free: two jobs? skip
ITAB = table(['Item', 'Rule from 1 January 2026', 'Where it comes from'], [
    ['Tax-free first slice', '₦800,000 of chargeable income at 0%', 'Fourth Schedule'],
    ['Minimum wage earners', 'Exempt if gross pay is the national minimum wage or less (₦70,000 a month = ₦840,000 a year)', 'Section 163'],
    ['Pension (Contributory Pension Scheme)', 'Employee 8% of basic + housing + transport, deductible', 'Section 30, Pension Reform Act'],
    ['National Housing Fund', '2.5% of basic salary, deductible', 'Section 30, NHF Act'],
    ['NHIS (health insurance)', 'Your contributions are deductible', 'Section 30'],
    ['Life insurance or deferred annuity', 'Premiums you pay are deductible', 'Section 30'],
    ['Mortgage interest', 'Interest on a loan for the house you live in is deductible', 'Section 30'],
    ['Rent relief', '20% of annual rent, maximum ₦500,000', 'Section 30'],
    ['Compensation for loss of job', 'Exempt up to ₦50 million', 'Tax reform reliefs list'],
])
BTAB = table(['Chargeable income band', 'Rate', 'Tax in this band', 'Total tax at top of band'], [
    ['First ₦800,000', '0%', '₦0', '₦0'],
    ['Next ₦2,200,000 (to ₦3m)', '15%', n(2200000 * .15), n(prog(3000000))],
    ['Next ₦9,000,000 (to ₦12m)', '18%', n(9000000 * .18), n(prog(12000000))],
    ['Next ₦13,000,000 (to ₦25m)', '21%', n(13000000 * .21), n(prog(25000000))],
    ['Next ₦25,000,000 (to ₦50m)', '23%', n(25000000 * .23), n(prog(50000000))],
    ['Above ₦50,000,000', '25%', '25% of the excess', '—'],
])

BOX = ('<p class="hl-ans" style="background:#F3F8FF;border:1px solid #D6E6FD;border-radius:12px;padding:12px 14px;margin:0 0 14px;line-height:1.6">'
       'From 1 January 2026 the Nigeria Tax Act 2025 taxes the first ₦800,000 of chargeable income at 0%, then 15%, 18%, 21%, 23% and 25%. '
       f'On ₦500,000 a month with 8% pension and ₦1.2 million rent, PAYE is about <b>{n(E6["tm"])}</b> a month and you take home {n(E6["nm"])}. '
       'If you earn the ₦70,000 minimum wage or less, you pay no PAYE at all.</p>')

ART = BOX + f'''<h2 id="table">PAYE and take-home pay at common salaries (2026)</h2>
<p>This table assumes your whole pay is pensionable (basic, housing and transport make up all of it), you pay no rent, and you do not contribute to NHF. That is the plain case. Rent relief, NHF and the other deductions below all push PAYE down from here.</p>
<div id="ex-table">{TBL}</div>
<p>Look at the first row. At ₦70,000 a month you are on the national minimum wage, so the Act says no PAYE. At ₦100,000 a month, after 8% pension, your chargeable income is {n(R0[100000]['ti'])}. Only the part above ₦800,000 is taxed, at 15%, so PAYE is just {n(R0[100000]['tm'])} a month. Most workers earning under about ₦150,000 a month pay very little.</p>

<h2 id="bands">The 2026 tax bands</h2>
<p>Your employer does not tax your gross pay directly. First it takes off the deductions the law allows. What is left is your chargeable income, and that is what goes into the bands.</p>
{BTAB}
<p>Each rate only touches the naira inside its own band. Someone with ₦3.5 million of chargeable income does not pay 18% on everything. They pay 0% on the first ₦800,000, 15% on the next ₦2.2 million (₦330,000) and 18% only on the last ₦500,000 (₦90,000). Total: ₦420,000.</p>

<h2 id="deductions">What you can deduct before tax</h2>
<p>The old consolidated relief allowance (CRA) is not in the new Act. In its place, Section 30 gives a short list of deductions. Most of them are already on your payslip.</p>
{ITAB}
<p>Pension is the big one for most people. Under the Contributory Pension Scheme you put in at least 8% of your monthly emoluments and your employer adds at least 10%. PenCom says emoluments cannot be less than basic plus housing plus transport. That is why the calculator asks for "pensionable pay" separately: if your allowances include things like a meal or utility allowance, your pension may be based on less than your full gross.</p>
<p>NHF is 2.5% of your basic salary, paid into the National Housing Fund run by the Federal Mortgage Bank of Nigeria. Not every employer deducts it, so the box is off by default. Tick it if you see "NHF" on your payslip.</p>

<h2 id="rent">Rent relief: how it works</h2>
<p>If you rent the place you live in, you can claim 20% of your yearly rent as a deduction, up to ₦500,000. So the full ₦500,000 relief needs rent of ₦2.5 million a year or more. Pay ₦1.2 million and you get ₦240,000.</p>
<p>The relief lowers your chargeable income, not your tax directly. On ₦6 million gross it saves you money at your top rate, which is 18% here:</p>
{RT}
<p>Notice the cap. Going from ₦2.5 million to ₦4 million rent changes nothing, because the relief stops at ₦500,000. The most rent relief can save anyone is ₦500,000 × 25% = ₦125,000 a year, and that only for people with chargeable income above ₦50 million.</p>
<p>To get it, you have to declare your rent. Tell your employer's HR or payroll team and keep the tenancy agreement and rent receipts. Your state tax office can ask for them. Rent paid by your employer, or a company flat, is not rent you paid.</p>

<h2 id="examples">Worked examples</h2>
<h3>₦500,000 a month in Lagos, renting a two-bedroom flat</h3>
<p>Ngozi earns ₦6 million a year. All of it is pensionable. Her rent is ₦1.2 million a year.</p>
<p>Pension is 8% of ₦6 million = {n(E6['pen'])}. Rent relief is 20% of ₦1.2 million = {n(E6['rr'])}. Chargeable income: 6,000,000 − 480,000 − 240,000 = {n(E6['ti'])}.</p>
<p>Tax: 0% on the first ₦800,000. 15% on the next ₦2.2 million = {n(s15)}. 18% on the remaining {n(E6['ti'] - 3000000)} = {n(s18_6)}. PAYE for the year: <b>{n(E6['tax'])}</b>, or {n(E6['tm'])} a month.</p>
<p>Her take-home is 6,000,000 − 480,000 pension − {n(E6['tax'])} PAYE = {n(E6['net'])} a year, about {n(E6['nm'])} a month. Without declaring her rent she would pay {n(E6n['tax'])}, so the relief is worth {n(E6n['tax'] - E6['tax'])} to her.</p>
<h3>₦250,000 a month with NHF</h3>
<p>Emeka earns ₦3 million a year. His basic is ₦1.5 million and basic + housing + transport comes to ₦2.4 million. He pays ₦600,000 rent in Ibadan.</p>
<p>Without NHF: pension {n(E250['pen'])}, rent relief {n(E250['rr'])}, chargeable income {n(E250['ti'])}, PAYE {n(E250['tax'])} a year ({n(E250['tm'])} a month). Take-home {n(E250['nm'])} a month.</p>
<p>With NHF at 2.5% of ₦1.5 million (₦37,500): PAYE drops to {n(E250h['tax'])}, but take-home also drops, to {n(E250h['nm'])} a month, because the NHF money leaves his pay. NHF is savings you can get back later, not a tax cut.</p>
<h3>Right on the minimum wage line</h3>
<p>A security guard paid exactly ₦70,000 a month earns ₦840,000 a year. Even if no pension is deducted, he pays no PAYE: Section 163 exempts anyone whose gross pay from the job is the minimum wage or less.</p>
<p>At ₦75,000 a month (₦900,000 a year), the exemption no longer applies. With 8% pension, chargeable income is {n(MWb['ti'])}, only {n(MWb['ti']-800000)} above the 0% band. PAYE is {n(MWb['tax'])} a year, about {n(MWb['tm'])} a month. The 0% band keeps the tax tiny for people just above the minimum wage.</p>
<p>One trap: if no pension is deducted at all, going from ₦840,000 to ₦840,001 a year ends the exemption, and the whole ₦40,001 above ₦800,000 is taxed at 15%, about ₦6,000. In that narrow zone a small raise can leave you slightly worse off. With the 8% pension deducted, the trap disappears.</p>
<h3>₦1 million a month, paying a mortgage</h3>
<p>Tunde earns ₦12 million a year and owns his home with a mortgage. He pays no rent, so no rent relief. With 8% pension his PAYE is {n(E1m['tax'])} a year ({n(E1m['tm'])} a month).</p>
<p>His mortgage interest for the year is ₦900,000. Interest on a loan for the house you live in is deductible, so he enters it in "Other allowable deductions". PAYE falls to {n(E1mo['tax'])}, a saving of {n(E1m['tax'] - E1mo['tax'])}. That is exactly 18% of ₦900,000, because his chargeable income sits in the 18% band. A deduction always saves you your top rate times the amount.</p>
<h3>A senior manager on ₦5 million a month</h3>
<p>₦60 million a year, full pension, ₦6 million rent (relief capped at ₦500,000). Chargeable income is {n(E5['ti'])}. PAYE is {n(E5['tax'])} a year, or {n(E5['tm'])} a month. The effective rate is {p(E5['tax'] / 60000000)} of gross, well below the 25% top rate, because the lower bands still apply to the first ₦50 million.</p>

<h2 id="raise">Does a raise push me into a higher bracket?</h2>
<p>Yes, but only the extra naira. Say your pay goes from ₦400,000 to ₦500,000 a month (₦4.8 million to ₦6 million a year), with no rent. PAYE goes from {n(RAa['tax'])} to {n(RAb['tax'])}. Of the extra ₦1.2 million, you keep {n(RAb['net'] - RAa['net'])} after pension and tax. Apart from the minimum wage edge case above, you never lose money by earning more.</p>
<p>The calculator's last line, "Tax on your next ₦10,000", shows your marginal rate in naira. Use it before you agree a raise or a bonus.</p>

<h2 id="payslip">Reading your payslip</h2>
<p>PAYE stands for Pay As You Earn. Your employer works out the year's tax, takes one twelfth from each month's pay, and sends it to the tax authority. You do not pay it yourself.</p>
<p>If your payslip shows a different PAYE from this calculator, check these first:</p>
<ul>
<li>Your employer may base pension on basic + housing + transport only, not full gross.</li>
<li>You may not have declared your rent yet, so no rent relief is applied.</li>
<li>Your employer may still be using last year's (pre-2026) tax table in its payroll software. Ask HR.</li>
<li>Bonuses, 13th month pay and leave allowance are added to your income in the month they are paid.</li>
<li>NHIS or life insurance may not have been reported to payroll.</li>
</ul>
<p>My honest view: if you rent and have not told HR, do it this week. It is easy to miss, and on a ₦500,000 salary with ₦1.2 million rent it is worth ₦43,200 a year.</p>

<h2 id="whatif">What changes if…</h2>
<h3>…I work for a company with fewer than three staff?</h3>
<p>PenCom only requires the pension scheme for private employers with three or more employees. If no pension is deducted, enter 0 in "Pensionable pay". Your PAYE will be higher, because the 8% deduction is gone. You can still join voluntarily through the Micro Pension Plan.</p>
<h3>…I put more than 8% into my pension?</h3>
<p>Pension contributions under the Pension Reform Act are deductible, and PenCom allows voluntary contributions above 8%. To see the effect, raise "Pensionable pay" so that 8% of it equals what you really pay. PenCom caps your total deductions at one third of your monthly emoluments.</p>
<h3>…I lose my job and get a severance payment?</h3>
<p>Compensation for loss of employment is exempt up to ₦50 million under the new laws. Don't add it to your gross pay in this calculator.</p>
<h3>…I also run a side business?</h3>
<p>Then you have income outside PAYE and you need to file a return with your state tax office. This calculator covers employment income only.</p>

<h2 id="faq" style="margin-top:22px">Frequently asked questions</h2>
'''

FAQ = [
    ('How much PAYE on ₦6 million a year in 2026?',
     f'{n(E6["tax"])} for the year ({n(E6["tm"])} a month) with 8% pension on the full ₦6 million and ₦1.2 million rent. Take-home is about {n(E6["nm"])} a month. With no rent relief, PAYE is {n(E6n["tax"])}.'),
    ('How much tax will I pay on ₦100,000 a month under the new tax law?',
     f'About {n(R0[100000]["tm"])} a month, with 8% pension and no rent. Chargeable income is {n(R0[100000]["ti"])} a year, and only the part above ₦800,000 is taxed at 15%.'),
    ('Is the first ₦800,000 tax-free in 2026?',
     'Yes. The Fourth Schedule of the Nigeria Tax Act 2025 taxes the first ₦800,000 of chargeable income at 0%. Chargeable income is your pay after pension, NHF, NHIS, insurance, mortgage interest and rent relief.'),
    ('Do minimum wage earners pay PAYE in 2026?',
     'No. Section 163 of the Nigeria Tax Act exempts income from a job where you earn the national minimum wage or less. The minimum wage is ₦70,000 a month, so ₦840,000 a year.'),
    ('How do I claim rent relief?',
     'Declare your annual rent to your employer’s payroll and keep the tenancy agreement and receipts. The relief is 20% of the rent you pay, capped at ₦500,000 a year.'),
    ('What is the maximum rent relief?',
     '₦500,000 a year, which you reach at ₦2.5 million rent. At most it saves ₦125,000 of tax (25% of ₦500,000); on typical salaries it saves 15% to 18% of the relief.'),
    ('Is the consolidated relief allowance (CRA) still used?',
     'No. The Nigeria Tax Act 2025 does not have the CRA. It uses the ₦800,000 0% band, the listed deductions and rent relief instead, from 1 January 2026.'),
    ('Is pension deducted before tax?',
     'Yes. Your 8% contribution under the Pension Reform Act is deducted before PAYE is worked out. It is based on at least your basic, housing and transport allowances.'),
    ('Is NHF compulsory and is it tax deductible?',
     'The NHF Act says workers earning ₦3,000 or more a year contribute 2.5% of basic salary. It is deductible for PAYE. You can get it back at 60 or on retirement if you never took an NHF loan.'),
    ('What is the highest PAYE rate in Nigeria?',
     '25%, on chargeable income above ₦50 million a year. Below that the rates are 0%, 15%, 18%, 21% and 23%.'),
]
assert all('<' not in a for _, a in FAQ)

SRC = (f'<p class="note">Sources (checked {CHK}): '
       '<a href="https://www.nrs.gov.ng/tax-laws/nigeria-tax-act-2025" rel="nofollow">Nigeria Revenue Service – Nigeria Tax Act, 2025</a> (Section 30 deductions, Section 58 and Fourth Schedule rates, Section 163 exemptions); '
       '<a href="https://www.fiscalreforms.ng/news/fifty-50-tax-exemptions-and-reliefs-that-will-benefit-the-masses-under-the-new-tax-reform-laws-effective-from-1-january-2026" rel="nofollow">Presidential Fiscal Policy and Tax Reforms Committee – 50 tax exemptions and reliefs from 1 January 2026</a>; '
       '<a href="https://www.pencom.gov.ng/wp-content/uploads/2023/09/FREQUENTLY-ASK-QUESTION-2023-Final.pdf" rel="nofollow">PenCom – Contributory Pension Scheme FAQ</a>; '
       '<a href="https://www.fmbn.gov.ng/documents/NHF_ACT._CAP_N45.pdf" rel="nofollow">FMBN – National Housing Fund Act</a>; '
       '<a href="https://statehouse.gov.ng/labour-leaders-praise-president-tinubu-over-approval-of-n70000-minimum-wage-and-promise-review-after-three-years/" rel="nofollow">State House – ₦70,000 minimum wage</a>. '
       'Examples use this calculator’s formula. For guidance only; your employer’s payroll and your state tax office decide.</p>')

ART += ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + SRC

TITLE = 'Nigeria PAYE Tax Calculator 2026 – New Tax Act Bands, Rent Relief'
DESC = ('Nigeria PAYE 2026 under the Nigeria Tax Act 2025: first ₦800,000 at 0%, rates 15%–25%, 8% pension, rent relief up to ₦500,000, '
        'minimum wage exempt.')

if __name__ == '__main__':
    print(len(TITLE), len(DESC))
    for m in MON:
        r = R0[m]; print(m, round(r['ti']), round(r['tax']), round(r['tm']), round(r['nm']))
    print('E6', E6['ti'], E6['tax'], E6['nm'], E6n['tax'])
    print('MW', MWa['tax'], MWb['ti'], MWb['tax'], 'E250', E250['ti'], E250['tax'], E250h['tax'], E250h['nm'])
    print('E1m', E1m['tax'], E1mo['tax'], 'E5', E5['ti'], E5['tax'], 'raise', RAa['tax'], RAb['tax'], RAb['net'] - RAa['net'])
    out = build(P, TITLE, DESC, ART, FAQ, form=form, calc=calc)
    add_top(out, [('By', 'Hong Life Calculators'), ('Checked', CHK), ('Sources', 'Nigeria Tax Act 2025, NRS, PenCom, FMBN')],
            [('form', 'Calculator'), ('table', 'PAYE at common salaries'), ('bands', '2026 tax bands'),
             ('deductions', 'Deductions'), ('rent', 'Rent relief'), ('examples', 'Worked examples'),
             ('raise', 'Raises and brackets'), ('payslip', 'Reading your payslip'), ('whatif', 'What changes if…'), ('faq', 'FAQ')],
            'On this page', views=('#ex-table', 'en'))
    print(out)
