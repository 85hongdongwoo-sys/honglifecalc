"""Malaysia income tax calculator (English, for employees and expats in Malaysia), enriched 17 December 2026.
Examples are computed with the page's own formula (re-implemented below as tax_my()); one is cross-checked in Playwright.

Calculator fixes / additions (input ids m and o kept):
- SOCSO relief (RM350) now covers SOCSO + EIS together: min(SOCSO + EIS, 350). Was min(SOCSO, 350).
  Same as build/patch_my_socso_eis.py (deploy-time), which now finds nothing to replace on this page (overlay has the fix).
- Employee SOCSO / EIS capped at the official maximum RM29.75 / RM11.90 a month (was 0.5% / 0.2% x RM6,000 = RM30 / RM12).
- New #st: Malaysian citizen or PR (EPF 11%, SOCSO, EIS) / foreign employee who is tax resident (EPF 2% from Oct 2025
  wages, SOCSO 0.5%, no EIS) / non-resident (flat 30% of gross employment income, no reliefs or rebates).
- New #ya: YA 2026 (current schedule, RM9,000 individual relief) or YA 2027 as announced in Budget 2027
  (RM12,000 relief; 18% for 70,001-100,000; new 24% band 100,001-150,000; 28% up to RM1m; 30% above RM1m).
- New #sp (spouse with no income: RM4,000 relief, RM800 rebate), #k (children under 18: RM2,000 each), #z (zakat rebate).
- Rebate RM400 limited to the tax due (was max(0, tax-400), same result).
Shared code: the same inline calc exists only on /my/kalkulator-cukai-pendapatan.html (overlay already fixed by
build/pages/my_cukai_pendapatan.py). grep of /tmp/hl_orig for "Math.min(so,350)" -> only these two pages. The existing
deploy patch build/patch_my_socso_eis.py covers both; no new patch needed.

Official sources checked 17 December 2026:
- LHDN Tax rate https://www.hasil.gov.my/en/individu/kadar-cukai/ (updated 26/06/2026): YA 2023, 2024 & 2025 table
  0-5,000 0%; 5,001-20,000 1%; 20,001-35,000 3%; 35,001-50,000 6%; 50,001-70,000 11%; 70,001-100,000 19%;
  100,001-400,000 25%; 400,001-600,000 26%; 600,001-2,000,000 28%; >2,000,000 30%.
- MOF Budget 2026 Tax Measures https://belanjawan.mof.gov.my/pdf/belanjawan2026/ucapan/tax-measures.pdf : no change to
  resident rates for YA 2026; YA 2026 reliefs: vaccination all NPRA vaccines (RM1,000), childcare RM3,000 permanent and
  extended to day care/transit centres (children up to 12), learning disability early intervention RM6,000 -> RM10,000,
  life insurance RM3,000 extended to children, RM2,500 relief adds food waste grinder + home CCTV (YA 2026-2027), tourist
  attractions / cultural programmes up to RM1,000.
- MOF Budget 2027 Tax Measures https://belanjawan.mof.gov.my/pdf/belanjawan2027/ucapan/tax-measures.pdf :
  "From the year of assessment 2027": individual relief RM9,000 -> RM12,000; schedule above; SOCSO RM350 continues,
  extra RM150 for voluntary LINDUNG contributions; tourism relief extended one year. Rebate threshold not mentioned.
- LHDN Tax reliefs https://www.hasil.gov.my/en/individual/individual-life-cycle/income-declaration/tax-reliefs/ (YA 2025):
  individual 9,000; EPF 4,000 + life insurance 3,000 = 7,000; SOCSO 350; lifestyle 2,500; sports 1,000; spouse 4,000;
  child under 18 2,000; child 18+ diploma/degree 8,000; disabled child 8,000; parents medical 8,000; SSPN 8,000; PRS 3,000;
  education & medical insurance 4,000; childcare 3,000; self education 7,000; serious disease etc 10,000; disabled 7,000;
  EV charging/composting 2,500; first-home loan interest 7,000 / 5,000.
- LHDN Explanatory notes Form B YA 2025 https://www.hasil.gov.my/wp-content/uploads/explanatorynotes_b2025_1.pdf :
  H20 SOCSO relief up to RM350 covers contributions under the Employment Insurance System Act 2017 (EIS) too;
  rebate RM400 if chargeable income <= RM35,000 (6A(2)(a)); spouse rebate when RM4,000 spouse relief is claimed.
- LHDN Introduction to individual income tax https://www.hasil.gov.my/en/individu/pengenalan-cukai-pendapatan-individu/
  (updated 16/12/2026): register if employment income > RM37,333 a year (RM3,111 a month); non-residents flat 30%, no
  reliefs; MTD as final tax conditions (one employer for 12 months, no joint assessment, MTD deducted under the rules).
- LHDN residence rules https://www.hasil.gov.my/en/individual/ : ITA s 7(1)(a)-(d): 182 days; linked 182 consecutive days
  across years (absences: work conferences/seminars/study, illness, social visits up to 14 days); 90 days + 3 of 4 years;
  resident next year and the 3 previous years.
- LHDN ITRF deadlines https://www.hasil.gov.my/en/individual/individual-life-cycle/income-declaration/itrf-deadlines/ and
  Programme 2026 https://www.hasil.gov.my/wp-content/uploads/program-memfail-bn-bagi-tahun-2026.pdf : BE 30 April,
  e-BE 15 May (2026 for YA 2025); B 30 June, e-B 15 July.
- KWSP https://www.kwsp.gov.my/en/member/overview/contribution and
  https://www.kwsp.gov.my/en/employer/responsibilities/non-malaysian-citizen-employees : employee 11%, employer 13% (wages
  <= RM5,000) / 12%; 60+ Malaysians 0% / 4%; non-Malaysians (registered from 1 Aug 1998) 2% + 2% from October 2025 wages,
  first payment by 15 Nov 2025, rounded up to the next ringgit; PRs same as citizens; domestic workers excluded; under 75.
- PERKESO booklet 2025 https://perkeso.gov.my/images/dokumen/risalah/2025-BOOKLET_PERKESO_BI.pdf : Act 4 first category
  employee 0.5% / employer 1.75%, top band (> RM6,000) employee RM29.75; EIS 0.2% + 0.2%, max RM11.90; foreign workers
  covered by Act 4 (0.5% employee), not by EIS; 60+ second category employer only.
Not reachable today: hasil.gov.my rebate page (permission not granted), LHDN non-resident page (site error).
Left out (not verified today): Form M due date for non-residents, the 60-day short-employment exemption, MTD rate for
non-residents, exact PCB schedule, whether the Budget 2027 measures are already enacted in a Finance Act, rebate threshold
for YA 2027, Knowledge worker / returning expert rates.
"""
import sys; sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/my/income-tax-calculator.html'
CHK = '17 December 2026'

T = [(5000, 0), (20000, .01), (35000, .03), (50000, .06), (70000, .11), (100000, .19), (400000, .25), (600000, .26),
     (2000000, .28), (float('inf'), .30)]
T27 = [(5000, 0), (20000, .01), (35000, .03), (50000, .06), (70000, .11), (100000, .18), (150000, .24), (400000, .25),
       (600000, .26), (1000000, .28), (float('inf'), .30)]


def prog(x, B):
    t, lo = 0.0, 0.0
    for hi, r in B:
        if x > lo: t += (min(x, hi) - lo) * r
        lo = hi
    return max(0.0, t)


def tax_my(m, o=0, st='res', ya=2026, sp=0, k=0, z=0):
    g = 12 * m
    fw = st != 'res'
    epf = g * (.02 if fw else .11)
    so = 12 * min(m * .005, 29.75)
    eis = 0 if fw else 12 * min(m * .002, 11.90)
    if st == 'nr':
        tax = g * .30
        return dict(g=g, epf=epf, so=so, eis=0, rel=0, ch=g, t0=tax, reb=0, tax=tax, net=(g - epf - so - tax) / 12, eff=.30)
    B, pr = (T27, 12000) if ya == 2027 else (T, 9000)
    rel = pr + min(epf, 4000) + min(so + eis, 350) + (4000 if sp else 0) + 2000 * k + o
    ch = max(0, g - rel)
    t0 = prog(ch, B)
    reb = min(t0, 800 if sp else 400) if ch <= 35000 else 0
    t1 = t0 - reb
    zr = min(t1, z)
    tax = t1 - zr
    return dict(g=g, epf=epf, so=so, eis=eis, rel=rel, ch=ch, t0=t0, reb=reb, tax=tax,
                net=(g - epf - so - eis - tax - z) / 12, eff=tax / g if g else 0)


def rm(x, d=0):
    return f'RM{x:,.{d}f}'


def pct(x):
    return f'{x * 100:.2f}%' if x < .01 else f'{x * 100:.1f}%'


AM = [3000, 4500, 5500, 6500, 8500, 10000, 12000, 18000, 30000]
R = {a: tax_my(a) for a in AM}
R27 = {a: tax_my(a, ya=2027) for a in AM}
A = R[8500]
assert abs(A['ch'] - 88650) < .01 and abs(A['tax'] - 7243.5) < .01 and abs(A['net'] - 6919.7225) < .01, A
assert abs(tax_my(7000)['tax'] - 3823.5) < .01            # original FAQ figure ~RM3,824 still holds
assert R[3000]['tax'] == 0
F9 = tax_my(9000, sp=1, k=2); S9 = tax_my(9000)
FW = tax_my(15000, st='fw'); NR = tax_my(15000, st='nr'); CZ = tax_my(15000)
assert abs(FW['ch'] - 167050) < .01 and abs(NR['tax'] - 54000) < .01
L = tax_my(5500, o=2500 + 1000)
C1, C2 = tax_my(4025), tax_my(4035)
assert C1['ch'] <= 35000 < C2['ch']
Z = tax_my(10000, z=1500)
FW27 = tax_my(15000, st='fw', ya=2027)

ex_rows = [[rm(a), rm(r['epf'] / 12, 2), rm((r['so'] + r['eis']) / 12, 2), rm(r['ch']), rm(r['tax'], 2), pct(r['eff']),
            '<b>' + rm(r['net'], 2) + '</b>'] for a, r in R.items()]
y27_rows = [[rm(a), rm(R[a]['tax'], 2), rm(R27[a]['tax'], 2), rm(R[a]['tax'] - R27[a]['tax'], 2),
             rm((R[a]['tax'] - R27[a]['tax']) / 12, 2)] for a in [4500, 6500, 8500, 12000, 18000, 30000]]
st_rows = [[lab, rm(r['epf'] / 12, 2), rm((r['so'] + r['eis']) / 12, 2), rm(r['ch']), rm(r['tax'], 2), '<b>' + rm(r['net'], 2) + '</b>']
           for lab, r in [('Malaysian citizen or PR', CZ), ('Foreign employee, tax resident', FW), ('Non-resident (under 182 days)', NR)]]

form = '''<form class="card" id="form" onsubmit="return false"><h2>Your details</h2><label class="f"><span>Monthly gross salary (RM)</span><input id="m" inputmode="decimal" value="7,000"><small>Basic pay plus fixed allowances, before EPF and PCB.</small></label><label class="f"><span>Who are you for tax?</span><select id="st"><option value="res" selected>Malaysian citizen or PR</option><option value="fw">Foreign employee, in Malaysia 182+ days (tax resident)</option><option value="nr">Non-resident (under 182 days)</option></select><small>Foreign employees pay EPF at 2% and no EIS. Non-residents pay a flat 30%.</small></label><label class="f"><span>Year of assessment</span><select id="ya"><option value="2026" selected>2026 (income earned in 2026)</option><option value="2027">2027 (Budget 2027 rates and RM12,000 relief)</option></select></label><label class="f"><span>Other tax reliefs per year (RM), e.g. lifestyle, insurance</span><input id="o" inputmode="decimal" value="0"><small>Leave out individual, EPF, SOCSO, spouse and child relief. Those are added for you.</small></label><label class="f"><span>Spouse with no income</span><select id="sp"><option value="0" selected>No / separate assessment</option><option value="1">Yes (RM4,000 spouse relief)</option></select></label><label class="f"><span>Children under 18</span><input id="k" inputmode="decimal" value="0"><small>RM2,000 relief each (unmarried).</small></label><label class="f"><span>Zakat or fitrah paid per year (RM)</span><input id="z" inputmode="decimal" value="0"><small>Comes off the tax itself, not off income.</small></label></form>'''

calc = '''const T27=[[5000,0],[20000,.01],[35000,.03],[50000,.06],[70000,.11],[100000,.18],[150000,.24],[400000,.25],[600000,.26],[1000000,.28],[Infinity,.30]];
function calc(){const m=num('m'),g=m*12,st=$('st')?$('st').value:'res',y27=$('ya')&&$('ya').value==='2027',sp=$('sp')&&$('sp').value==='1',k=Math.max(0,Math.round(num('k'))),z=Math.max(0,num('z'));
 if(m<=0)return big('Take-home pay per month','—','Enter your monthly gross salary');
 const fw=st!=='res',epf=g*(fw?.02:.11),so=Math.min(m*.005,29.75)*12,eis=fw?0:Math.min(m*.002,11.9)*12;
 const ded=[['EPF ('+(fw?'2%':'11%')+')',mf(-epf/12,2)+' / month','neg'],['SOCSO (0.5%)',mf(-so/12,2)+' / month','neg']];
 if(!fw)ded.push(['EIS (0.2%)',mf(-eis/12,2)+' / month','neg']);
 if(st==='nr'){const tax=g*.3,net=g-epf-so-tax;
  return big('Take-home pay per month',mf(net/12,2),'yearly tax '+mf(tax,2))+kv(ded.concat([['Reliefs and rebates','None for non-residents'],['Income tax per year (30% flat)',mf(tax,2),'neg'],['Tax per month',mf(tax/12,2)],['Take-home pay per year',mf(net,2),'t']]))+'<p class="note">Non-resident: 30% of gross employment income, no reliefs, no RM400 rebate. EPF at 2% assumes a non-Malaysian employee.</p>'}
 const B=y27?T27:T,pr=y27?12000:9000,rso=Math.min(so+eis,350);
 const rel=pr+Math.min(epf,4000)+rso+(sp?4000:0)+2000*k+Math.max(0,num('o')),ch=Math.max(0,g-rel);
 const t0=prog(ch,B),reb=ch<=35000?Math.min(t0,sp?800:400):0,t1=t0-reb,zr=Math.min(t1,z),tax=t1-zr,net=g-epf-so-eis-tax-z;
 const rows=ded.concat([['Total reliefs',mf(rel)],['Chargeable income',mf(ch)],['Tax at YA '+(y27?'2027':'2026')+' rates',mf(t0,2)]]);
 if(reb>0)rows.push(['Rebate '+(sp?'RM800 (spouse)':'RM400'),mf(-reb,2),'neg']);
 if(z>0)rows.push(['Zakat rebate',mf(-zr,2),'neg'],['Zakat paid',mf(-z/12,2)+' / month','neg']);
 rows.push(['Income tax per year',mf(tax,2),'neg'],['Effective tax rate',g?pc(tax/g,1):'0%'],['PCB estimate per month',mf(tax/12,2)],['Take-home pay per year',mf(net,2),'t']);
 return big('Take-home pay per month',mf(net/12,2),'yearly tax '+mf(tax,2))+kv(rows)+'<p class="note">'+(y27?'YA 2027 uses the Budget 2027 schedule and RM12,000 individual relief. ':'YA 2026 uses the same rates as YA 2025. ')+'Under 60, tax resident. SOCSO and EIS follow official percentage caps; the real tables use wage bands, so a few sen of difference is normal.</p>'}'''

FAQ = [
    ("How much income tax do I pay on RM8,500 a month in Malaysia?",
     f"As a single Malaysian employee with no extra reliefs, about <b>{rm(A['tax'], 2)}</b> a year for YA 2026, or roughly {rm(A['tax'] / 12, 2)} a month in PCB. Your chargeable income is {rm(A['ch'])} and take-home pay after EPF, SOCSO, EIS and tax is about {rm(A['net'], 2)} a month."),
    ("At what salary do you start paying income tax in Malaysia?",
     "With only the automatic reliefs, a single employee starts owing tax at about RM3,470 a month. Below that the RM400 rebate wipes the tax out. You still have to register a tax file once employment income goes above RM37,333 a year (RM3,111 a month), even if the final tax is zero."),
    ("Do expats pay the same tax as Malaysians?",
     f"Yes, if they are tax residents. Residence depends on days in Malaysia, not passport. A foreign employee here 182 days or more in the year uses the same 0% to 30% schedule and reliefs. A non-resident pays a flat 30% with no reliefs: on RM15,000 a month that is {rm(NR['tax'])} a year, against {rm(FW['tax'], 2)} as a resident."),
    ("Do foreign workers pay EPF in Malaysia?",
     "Since October 2025 wages, yes. Non-Malaysian employees on a valid work pass pay 2% of wages to EPF and the employer adds 2%. Permanent residents pay the normal 11%. Domestic workers are excluded."),
    ("Are foreigners covered by SOCSO and EIS?",
     "Foreign workers contribute to SOCSO under the Employees' Social Security Act (0.5% employee share, capped at RM29.75 a month). They are not covered by the Employment Insurance System, so there is no 0.2% EIS deduction on their payslip."),
    ("Is the tax rate different for 2026 and 2027?",
     "YA 2026 keeps the same rates as YA 2025. Budget 2027 announced new rates from YA 2027: 18% instead of 19% for RM70,001 to RM100,000, a new 24% band up to RM150,000, and 30% starting above RM1 million instead of RM2 million. The individual relief rises from RM9,000 to RM12,000."),
    ("Does EIS count for the RM350 SOCSO relief?",
     "Yes. LHDN's explanatory notes say the RM350 deduction covers contributions under both the SOCSO Act and the Employment Insurance System Act 2017. At the maximum, SOCSO plus EIS comes to about RM499 a year, so anyone earning above roughly RM4,200 a month hits the RM350 limit."),
    ("Is PCB my final tax?",
     "It can be. If you worked for one employer for the whole year, your spouse did not choose joint assessment, and PCB was deducted under the rules, LHDN accepts PCB as final tax. If you have reliefs your employer did not know about, file Form BE anyway and claim the refund."),
    ("When is the deadline to file Form BE?",
     "Form BE is due by 30 April and e-Filing gets until 15 May. For YA 2025 that was 30 April and 15 May 2026. Expect the same dates in 2027 for income earned in 2026, once LHDN publishes its filing programme."),
    ("Does zakat reduce my income tax?",
     f"Yes, ringgit for ringgit, up to the tax you owe. On RM10,000 a month, paying RM1,500 zakat in the year cuts tax from {rm(R[10000]['tax'], 2)} to {rm(Z['tax'], 2)}. Any zakat above your tax is not refunded."),
]

summary = (f'<b>Short answer:</b> for YA 2026, Malaysian resident tax rates stay at <b>0% to 30%</b>, with a RM9,000 individual relief and a RM400 rebate '
           f'if chargeable income is RM35,000 or less. A single employee on <b>RM8,500</b> a month pays about <b>{rm(A["tax"], 2)}</b> a year. '
           f'Non-residents (under 182 days) pay a flat 30%, and from YA 2027 Budget 2027 lowers several bands and raises the relief to RM12,000.')
open('/tmp/claude-0/-home-claude/419fd231-1bdd-529d-baa3-e037737afc81/scratchpad/sum_my_income_tax_en.txt', 'w').write(summary + '\n')

art = f'''
<h2 id="examples">How much tax on a normal Malaysian salary?</h2>
<p>These numbers come straight from the calculator above. Each row is a single Malaysian employee under 60, with no children and no reliefs beyond the automatic ones (individual, EPF and SOCSO). "Effective rate" is the tax divided by your gross yearly pay. It is much lower than your top band, because most of your income is taxed at the lower rates first.</p>
<div id="ex-table">{table(['Gross pay / month', 'EPF 11%', 'SOCSO + EIS', 'Chargeable income', 'Tax for the year', 'Effective rate', 'Take-home / month'], ex_rows)}</div>
<p>Two things jump out. A fresh graduate on RM3,000 pays no income tax at all. And at RM18,000 and RM30,000 the take-home rises by exactly the same RM3,840 per extra RM6,000: once you are well inside the 25% band, every extra ringgit is taxed at 25% and the EPF 11% keeps going (EPF has no wage ceiling).</p>

<h2 id="how">Working it out by hand: RM8,500 a month</h2>
<p>Your yearly gross pay is RM102,000. From there:</p>
<ol>
<li>EPF takes 11%, which is {rm(A['epf'])} for the year. Only <b>RM4,000</b> of that counts as tax relief.</li>
<li>SOCSO is capped at RM29.75 a month and EIS at RM11.90, so {rm(A['so'], 2)} + {rm(A['eis'], 2)} for the year. The relief for both together stops at RM350.</li>
<li>Every resident gets RM9,000 individual relief without claiming anything.</li>
<li>Chargeable income: 102,000 − 9,000 − 4,000 − 350 = <b>{rm(A['ch'])}</b>.</li>
<li>Tax: the first RM70,000 costs RM3,700. The remaining RM18,650 is in the 19% band, which adds RM3,543.50. Total {rm(A['tax'], 2)}.</li>
<li>No RM400 rebate, because chargeable income is far above RM35,000.</li>
</ol>
<p><i>Chargeable income</i> just means income after reliefs. LHDN applies the rate table to this figure, never to your gross salary. That is why reliefs matter: on RM8,500 a month, every RM1,000 of extra relief saves you RM190.</p>

<h2 id="rates">Malaysian income tax rates for YA 2026, and what Budget 2027 changes</h2>
<p>Malaysia taxes residents in bands. Each rate only applies to the slice of income inside that band. The YA 2026 column is the table LHDN publishes for YA 2023 to 2025, which Budget 2026 left alone. The YA 2027 column is the new schedule in the Budget 2027 tax measures, stated to apply from the year of assessment 2027.</p>
{table(['Chargeable income', 'YA 2026', 'YA 2027 (Budget 2027)'], [
    ['RM0 – RM5,000', '0%', '0%'],
    ['RM5,001 – RM20,000', '1%', '1%'],
    ['RM20,001 – RM35,000', '3%', '3%'],
    ['RM35,001 – RM50,000', '6%', '6%'],
    ['RM50,001 – RM70,000', '11%', '11%'],
    ['RM70,001 – RM100,000', '19%', '18%'],
    ['RM100,001 – RM150,000', '25%', '24%'],
    ['RM150,001 – RM400,000', '25%', '25%'],
    ['RM400,001 – RM600,000', '26%', '26%'],
    ['RM600,001 – RM1,000,000', '28%', '28%'],
    ['RM1,000,001 – RM2,000,000', '28%', '30%'],
    ['Above RM2,000,000', '30%', '30%'],
])}
<p>Tax at the top of each YA 2026 band, before rebates: RM150 at RM20,000, RM600 at RM35,000, RM1,500 at RM50,000, RM3,700 at RM70,000, RM9,400 at RM100,000 and RM84,400 at RM400,000. Those running totals are handy for checking your own sum.</p>
<p>"Year of assessment" trips up a lot of newcomers. YA 2026 is the tax on income you earn from January to December 2026, and you file it in 2027. Pick the year in the calculator to switch tables.</p>

<h2 id="expat">Expats and foreign employees: residence decides everything</h2>
<p>Malaysia does not tax you by nationality. It taxes you by residence, and residence is a count of days. Under section 7 of the Income Tax Act you are resident for a year if any of these is true:</p>
<ul>
<li>you were in Malaysia <b>182 days</b> or more in that calendar year;</li>
<li>you were here less than 182 days, but that stay links up with an unbroken run of 182 days that spills into the year before or after (short trips for work seminars, illness or social visits of up to 14 days don't break the run);</li>
<li>you were here 90 days or more, and in three of the four previous years you were either resident or here 90 days or more;</li>
<li>you are resident next year and were resident in each of the three years before.</li>
</ul>
<p>The second rule matters for anyone who arrives late in the year. Start work in Kuala Lumpur on 1 September 2026 and stay on into 2027, and you will pass 182 days in a row early in 2027. Those days link back, so 2026 can count as a resident year too, even though you were only here four months of it.</p>
<p>Being non-resident is expensive. There are no reliefs, no rebate, and every ringgit of employment income is taxed at a flat 30%. Here is the same RM15,000 monthly salary three ways, for YA 2026:</p>
{table(['Status', 'EPF / month', 'SOCSO + EIS', 'Chargeable income', 'Tax for the year', 'Take-home / month'], st_rows)}
<p>The resident foreign employee pays a little more tax than the Malaysian because EPF at 2% only gives {rm(FW['epf'])} of relief instead of RM4,000. But the take-home is higher, since only RM300 a month goes to EPF instead of RM1,650. The non-resident pays {rm(NR['tax'] - FW['tax'], 2)} more tax than the resident. If your days are close to the line, it is worth planning trips around it.</p>
<p>About EPF: since October 2025 wages, non-Malaysian employees on a valid work pass contribute <b>2%</b>, matched by 2% from the employer, with amounts rounded up to the next ringgit. Permanent residents pay the same 11% as citizens. Foreign domestic helpers are excluded. Foreign workers also pay SOCSO (0.5%, the same cap as locals) but are outside the Employment Insurance System, so the calculator drops EIS when you choose a foreign status.</p>

<h2 id="reliefs">Reliefs employees actually claim</h2>
<p>LHDN lists more than twenty reliefs. These are the ones salaried people use most, with the YA 2025 limits that carry into YA 2026. Each is a yearly maximum. Put the total of the optional ones into "Other tax reliefs".</p>
{table(['Relief', 'Limit (RM)', 'Good to know'], [
    ['Individual and dependent relatives', '9,000', 'Automatic. RM12,000 from YA 2027'],
    ['EPF (mandatory or voluntary)', '4,000', 'Shares a RM7,000 cap with life insurance'],
    ['Life insurance or family takaful', '3,000', 'From YA 2026 also policies on your children'],
    ['SOCSO and EIS', '350', 'Your own contributions only'],
    ['Lifestyle: books, phone, computer, internet, skills courses', '2,500', ''],
    ['Sports equipment, gym, competition fees', '1,000', 'On top of lifestyle'],
    ['Education and medical insurance', '4,000', ''],
    ['Private Retirement Scheme / deferred annuity', '3,000', ''],
    ['SSPN savings (net deposit)', '8,000', ''],
    ['Spouse with no income, or alimony', '4,000', 'Also unlocks the RM800 rebate'],
    ['Unmarried child under 18', '2,000 each', ''],
    ['Child 18+ at diploma level or higher (degree abroad)', '8,000 each', ''],
    ['Childcare / kindergarten fees', '3,000', 'YA 2026: day care and transit centres, children up to 12'],
    ['Parents: medical, dental, carer', '8,000', ''],
    ['Your own course fees', '7,000', 'Upskilling within this capped at 2,000'],
    ['Serious disease, fertility, vaccination, dental', '10,000', 'YA 2026: any NPRA-registered vaccine, up to 1,000'],
    ['EV charging, composting machine', '2,500', 'YA 2026–2027: also food waste grinder and home CCTV'],
    ['First-home loan interest', '7,000 / 5,000', 'Sale agreement 2025–2027, home up to RM500,000 / RM750,000'],
])}
<p>Budget 2026 also added a relief of up to RM1,000 for entrance fees to tourist attractions such as museums, zoos and national parks, and for cultural programmes. Expats can claim any relief a resident can, as long as they are resident for the year. Keep the receipts; LHDN can ask for them later.</p>
<p>A quick test of what reliefs are worth: on RM5,500 a month, claiming the full lifestyle (RM2,500) and sports (RM1,000) reliefs cuts tax from {rm(R[5500]['tax'], 2)} to {rm(L['tax'], 2)}. That is {rm(R[5500]['tax'] - L['tax'], 2)} back for things many people buy anyway: a new phone, home internet, running shoes, a gym membership.</p>

<h2 id="family">Married with children: how much less?</h2>
<p>Take RM9,000 a month, a spouse who doesn't work and two children under 18. Spouse relief adds RM4,000 and the children RM2,000 each, so chargeable income drops from {rm(S9['ch'])} to {rm(F9['ch'])}. Tax goes from {rm(S9['tax'], 2)} to <b>{rm(F9['tax'], 2)}</b>, which is {rm(S9['tax'] - F9['tax'], 2)} less in the year. Nearly all of the saving comes from the 19% band, so a family relief is worth more the higher your income.</p>
<p>Tick "spouse with no income" only if your husband or wife really had no income in the year. If both of you work, each files separately and claims your own reliefs, and the RM800 rebate does not apply.</p>

<h2 id="rebate">The RM400 rebate and the RM35,000 line</h2>
<p>A rebate comes off the tax bill itself, not off income. Residents with chargeable income of RM35,000 or less get <b>RM400</b> off, and RM800 if they claim spouse relief. Below the line, most of the tax disappears: RM35,000 of chargeable income means RM600 of tax, minus RM400, so RM200.</p>
<p>The catch is that the rebate switches off all at once. For a single employee the line falls at about RM4,030 a month:</p>
{table(['Gross pay / month', 'Chargeable income', 'Tax for the year', 'Take-home / month'], [
    [rm(4025), rm(C1['ch']), rm(C1['tax'], 2), rm(C1['net'], 2)],
    [rm(4035), rm(C2['ch']), rm(C2['tax'], 2), rm(C2['net'], 2)],
])}
<p>A RM10 raise costs about {rm(C1['net'] - C2['net'], 2)} a month in take-home. If you are near this line, claim any small relief you have (home internet under lifestyle is the usual one) and you are back under RM35,000.</p>
<p>Zakat and fitrah work like a rebate too, ringgit for ringgit up to your tax. On RM10,000 a month, RM1,500 of zakat in the year takes tax from {rm(R[10000]['tax'], 2)} to {rm(Z['tax'], 2)}. Your money still leaves your account; it just goes to the state zakat centre instead of LHDN.</p>

<h2 id="y2027">Budget 2027: what your pay looks like from YA 2027</h2>
<p>Budget 2027, tabled in October 2026, raises the individual relief from RM9,000 to <b>RM12,000</b> and trims the middle bands. Run through this calculator for a single Malaysian employee, the change looks like this:</p>
{table(['Gross pay / month', 'Tax YA 2026', 'Tax YA 2027', 'Saving per year', 'Saving per month'], y27_rows)}
<p>The saving grows with income until RM150,000 of chargeable income, then stays flat at {rm(R[18000]['tax'] - R27[18000]['tax'], 2)} a year, because the bands above that are unchanged up to RM1 million. Above RM1 million chargeable income the 30% rate now starts earlier, so very high earners can end up paying more. A resident expat on RM15,000 a month saves {rm(FW['tax'] - FW27['tax'], 2)}.</p>
<p>Budget measures become law through a Finance Act, and the RM400 rebate threshold was not part of the announcement; the calculator keeps it at RM35,000. YA 2027 is income earned in 2027, filed in 2028.</p>

<h2 id="pcb">PCB, Form BE and registering a tax file</h2>
<p>PCB (Potongan Cukai Bulanan), also called MTD or monthly tax deduction, is the tax your employer takes from each payslip and sends to LHDN. The calculator's "PCB estimate" is simply the yearly tax divided by 12. LHDN's real PCB formula works month by month, so your payslip may be a little off from this, especially in months with a bonus.</p>
<p>You must register for a tax number once your employment income is over RM37,333 a year, which is about RM3,111 a month. Registration is online through MyTax. After that, residents with only employment income file <b>Form BE</b> each year: the paper deadline is 30 April and e-Filing runs to 15 May. If you also run a business, it's Form B, due 30 June (e-Filing 15 July). Non-residents file Form M.</p>
<p>PCB counts as your final tax if you had one employer for all twelve months, your spouse didn't choose joint assessment, and PCB was deducted under the rules. Many people stop there. My advice is to file anyway if you paid for anything on the relief list that your employer never heard about, like SSPN, a laptop, parents' medical bills or a PRS top-up. That is the only way to get the overpaid PCB back.</p>

<h2 id="faq" style="margin-top:22px">Frequently asked questions</h2>
''' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + f'''
<p class="note">Sources (checked {CHK}): <a href="https://www.hasil.gov.my/en/individu/kadar-cukai/" rel="nofollow">LHDN – Tax rates</a>; <a href="https://www.hasil.gov.my/en/individual/individual-life-cycle/income-declaration/tax-reliefs/" rel="nofollow">LHDN – Tax reliefs</a>; <a href="https://www.hasil.gov.my/wp-content/uploads/explanatorynotes_b2025_1.pdf" rel="nofollow">LHDN – Explanatory notes YA 2025 (SOCSO/EIS relief, rebates)</a>; <a href="https://www.hasil.gov.my/en/individu/pengenalan-cukai-pendapatan-individu/" rel="nofollow">LHDN – Introduction to individual income tax</a>; <a href="https://www.hasil.gov.my/en/individual/" rel="nofollow">LHDN – Residence status (ITA s 7)</a>; <a href="https://www.hasil.gov.my/en/individual/individual-life-cycle/income-declaration/itrf-deadlines/" rel="nofollow">LHDN – Return form deadlines</a>; <a href="https://www.hasil.gov.my/wp-content/uploads/program-memfail-bn-bagi-tahun-2026.pdf" rel="nofollow">LHDN – Return Form Programme 2026</a>; <a href="https://belanjawan.mof.gov.my/pdf/belanjawan2026/ucapan/tax-measures.pdf" rel="nofollow">MOF – Budget 2026 tax measures</a>; <a href="https://belanjawan.mof.gov.my/pdf/belanjawan2027/ucapan/tax-measures.pdf" rel="nofollow">MOF – Budget 2027 tax measures</a>; <a href="https://www.kwsp.gov.my/en/member/overview/contribution" rel="nofollow">KWSP – Contribution rates</a>; <a href="https://www.kwsp.gov.my/en/employer/responsibilities/non-malaysian-citizen-employees" rel="nofollow">KWSP – Non-Malaysian citizen employees</a>; <a href="https://perkeso.gov.my/images/dokumen/risalah/2025-BOOKLET_PERKESO_BI.pdf" rel="nofollow">PERKESO – Booklet 2025</a>. Examples calculated with this page's formula. An estimate, not tax advice.</p>'''

TITLE = 'Malaysia Income Tax Calculator 2026 – PCB, EPF, Expat Rates'
DESC = 'Estimate YA 2026 Malaysian income tax and take-home pay: 0–30% rates, reliefs, RM400 rebate, EPF 11% or 2% for foreigners, 30% non-resident, Budget 2027.'

out = build(P, TITLE, DESC, art, FAQ, form=form, calc=calc)
add_top(out, [('By', 'Hong Life Calculators'), ('Checked', CHK), ('Sources', 'LHDN, MOF, KWSP, PERKESO')],
        [('form', 'Calculator'), ('examples', 'Tax at common salaries'), ('how', 'Worked example'), ('rates', 'Tax rates 2026 / 2027'),
         ('expat', 'Expats and residence'), ('reliefs', 'Reliefs'), ('family', 'Spouse and children'), ('rebate', 'RM400 rebate'),
         ('y2027', 'Budget 2027'), ('pcb', 'PCB and Form BE'), ('faq', 'FAQ')], views=('#ex-table', 'en'))
print(out)
for a in AM: print(a, round(R[a]['tax'], 2), round(R[a]['net'], 2), '27:', round(R27[a]['tax'], 2))
print('FW', FW['tax'], FW['net'], 'NR', NR['tax'], NR['net'], 'CZ', CZ['tax'], CZ['net'], 'F9', F9['tax'], 'L', L['tax'], 'Z', Z['tax'], 'FW27', FW27['tax'])
