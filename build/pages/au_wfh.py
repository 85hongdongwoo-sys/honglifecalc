"""/au/work-from-home-deduction-calculator.html (2026-12-16) — Australian English, WFH fixed rate method.

Calculator (input ids h, w, s kept; yr, c, o added):
- Old page said "2026-27 – 70c". The ATO page (updated 8 June 2026) lists 70c only for 2024-25 and 2025-26 and has no rate yet
  for 2026-27, so the default year is now the 2025-26 return (lodged now) and the rate is an editable field (70c default).
- Tax saved now uses the right year's brackets: 2025-26 16 % band, 2026-27 15 % band (AUTax only had 2026-27).
- 2026-27: the new $1,000 standard deduction for work-related expenses is applied: the WFH claim only adds a deduction above
  max($1,000, other claims). Optional "other work-related expenses" input for that.
- Deduction shows cents and the claimable whole dollars (ATO examples disregard cents: 843 h × 70c = $590).

Official sources, checked 16 Dec 2026:
- ATO, Fixed rate method (last updated 8 June 2026): 70c per work hour for 2024-25 and 2025-26; 67c 2022-23/2023-24; 52c 2020-21/21-22;
  covers home and mobile internet/data, mobile and home phone, energy (heating, cooling, lighting), stationery and computer consumables;
  separate: depreciating assets (≤ $300 immediate if mainly for non-business income), repairs, low-value pool < $1,000, occupancy and
  cleaning with dedicated home office; records: actual hours for the whole year ("an estimate of your hours won't be acceptable"),
  at least one record for each running expense covered (e.g. quarterly electricity bill); keep 5 years from lodgment.
  Examples: Keisha 843 h → $590; Yang 567 h → $396.90 + $250 desk + $299 chair = $945; Wanda 136 h → $95 (estimated hours disallowed).
  https://www.ato.gov.au/individuals-and-families/income-deductions-offsets-and-records/deductions-you-can-claim/work-related-deductions/working-from-home-expenses/fixed-rate-method
- ATO, Standard deduction for work-related expenses (last updated 2 November 2026): from the 2026-27 tax return, not 2025-26; up to
  $1,000, automatic; Australian residents with assessable labour income; reduced dollar for dollar by work-related expenses claimed
  (WFH expenses listed); Yui $550 → $450; Marco $3,500 → nil; Simon $400 labour income → max $400; written evidence required from
  1 July 2026 for expenses claimed above the maximum standard deduction; refers to draft LCR 2026/D5.
  https://www.ato.gov.au/individuals-and-families/income-deductions-offsets-and-records/deductions-you-can-claim/work-related-deductions/standard-deduction-for-work-related-expenses
- Moneysmart (ASIC), Income tax (updated 12 Oct 2026): 2026-27 nil to $18,200; 15c to $45,000; $4,020 + 30c to $135,000;
  $31,020 + 37c to $190,000; $51,370 + 45c above. 2025-26 same but 16c, $4,288 / $31,288 / $51,638. Medicare levy 2 %.
  https://moneysmart.gov.au/work-and-tax/income-tax
- ATO, Medicare levy reduction for low-income earners (updated 30 June 2026): 2025-26 singles $28,011 / $35,013.
  https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/medicare-levy/medicare-levy-reduction/medicare-levy-reduction-for-low-income-earners
Left out (not verified today): the 2026-27 fixed rate (not yet published by the ATO); Medicare low-income thresholds for 2026-27;
the Act number of the standard deduction law.
"""
import sys; sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/au/work-from-home-deduction-calculator.html'
CHK = '16 December 2026'

form = ('<form class="card" id="form" onsubmit="return false"><h2>Your numbers</h2>'
        '<label class="f"><span>Income year</span><select id="yr"><option value="2526" selected>2025-26 (return you lodge now)</option>'
        '<option value="2627">2026-27 (current year, $1,000 standard deduction)</option></select></label>'
        '<label class="f"><span>Hours worked from home per week</span><input id="h" inputmode="decimal" value="16"></label>'
        '<label class="f"><span>Weeks</span><input id="w" inputmode="decimal" value="46"></label>'
        '<label class="f"><span>Fixed rate (cents per hour)</span><input id="c" inputmode="decimal" value="70"></label>'
        '<label class="f"><span>Taxable income (before this claim)</span><div class="money"><input id="s" inputmode="decimal" value="85,000"></div></label>'
        '<label class="f"><span>Other work-related expenses you claim</span><div class="money"><input id="o" inputmode="decimal" value="0"></div></label></form>')

calc = r'''function calc(){const y=(document.getElementById('yr')||{}).value||'2526',hr=num('h')*num('w'),c=num('c')||70,d=hr*c/100,cl=Math.floor(d+1e-9),o=Math.max(0,num('o')),s=num('s');
 const lo=y==='2526'?.16:.15,br=[[18200,0],[45000,lo],[135000,.30],[190000,.37],[Infinity,.45]];
 const bt=ti=>{let t=0,l=0;for(const [hi,r] of br){if(ti>l)t+=(Math.min(ti,hi)-l)*r;l=hi}return t};
 const tx=ti=>{ti=Math.max(0,ti);return Math.max(0,bt(ti)-X.lito(ti))+X.medicare(ti)};
 if(!hr)return big('Deduction',aud(0),'Enter your hours');
 const extra=y==='2627'?Math.max(1000,cl+o)-Math.max(1000,o):cl,sv=tx(s)-tx(s-extra);
 const rows=[['You can claim',aud(cl,0)+' (cents dropped)'],['Tax saved ('+(y==='2526'?'2025-26':'2026-27')+' rates, incl. 2% Medicare)',aud(sv,0),'pos']];
 if(y==='2627')rows.splice(1,0,['Extra deduction above the $1,000 standard deduction',aud(extra,0),extra>0?'t':'']);
 rows.push(['Records needed','A record of actual hours (timesheet, roster or diary) for the whole year, plus one bill for each running expense']);
 return big('Deduction',aud2(d),nn(hr)+' hours × '+c+'c')+kv(rows)}
const nn=x=>x.toLocaleString('en-AU',{maximumFractionDigits:1});'''


def bt(ti, lo):
    br = [(18200, 0), (45000, lo), (135000, .30), (190000, .37), (1e18, .45)]
    t = 0; l = 0
    for hi, r in br:
        if ti > l: t += (min(ti, hi) - l) * r
        l = hi
    return t


def lito(t):
    if t <= 37500: return 700
    if t <= 45000: return 700 - (t - 37500) * .05
    if t <= 66667: return max(0, 325 - (t - 45000) * .015)
    return 0


def med(t):
    if t <= 28011: return 0
    if t <= 35014: return (t - 28011) * .1
    return t * .02


def tx(t, y):
    t = max(0, t); return max(0, bt(t, .16 if y == '2526' else .15) - lito(t)) + med(t)


def wfh(h, w, s, y='2526', c=70, o=0):
    hr = h * w; d = hr * c / 100
    import math
    cl = math.floor(d + 1e-9)
    extra = max(1000, cl + o) - max(1000, o) if y == '2627' else cl
    return hr, d, cl, extra, tx(s, y) - tx(s - extra, y)


a = lambda v: '${:,.0f}'.format(v)
a2 = lambda v: '${:,.2f}'.format(v)
D = wfh(16, 46, 85000)
print('default', D)

cases = [('1 day a week (7.6 h)', 7.6, 46), ('2 days a week (15.2 h)', 15.2, 46), ('3 days a week (22.8 h)', 22.8, 46),
         ('Full-time at home (38 h)', 38, 46), ('Evenings only (5 h)', 5, 44)]
ex_rows = []
for name, h, w in cases:
    hr, d, cl, ex, _ = wfh(h, w, 85000)
    row = [name, f'{w}', f'{hr:,.1f}'.rstrip('0').rstrip('.'), a2(d), a(cl)]
    for s in (45000, 85000, 150000):
        row.append(a(wfh(h, w, s)[4]))
    ex_rows.append(row)
for r in ex_rows: print(r)

# 2026-27 comparisons at $85,000
c1 = wfh(16, 46, 85000, '2627')
c2 = wfh(38, 46, 85000, '2627')
c3 = wfh(22.8, 46, 85000, '2627', o=400)
c4 = wfh(38, 46, 85000, '2627', o=1500)
print(c1, c2, c3, c4)
std_save = tx(85000, '2627') - tx(84000, '2627')
print('std 1000 save', std_save)
# marginal rates
mr = {s: (tx(s, '2526') - tx(s - 100, '2526')) / 100 for s in (45000, 85000, 150000, 200000)}
print(mr)
# 67c vs 70c difference on 736 h
d67 = 736 * .67

cmp_rows = [
    ['16 h × 46 weeks, no other claims', a(c1[2]), a(c1[3]), a(c1[4])],
    ['38 h × 46 weeks, no other claims', a(c2[2]), a(c2[3]), a(c2[4])],
    ['22.8 h × 46 weeks + $400 other', a(c3[2] + 400), a(c3[3]), a(c3[4])],
    ['38 h × 46 weeks + $1,500 other', a(c4[2] + 1500), a(c4[3]), a(c4[4])],
]

BOX = ('<p class="hl-ans" style="background:#F3F8FF;border:1px solid #D6E6FD;border-radius:12px;padding:12px 14px;margin:0 0 14px;line-height:1.6">'
       'For your 2025-26 tax return the ATO fixed rate is <b>70 cents per hour</b> worked from home. '
       f'16 hours a week for 46 weeks is 736 hours, a {a(D[2])} deduction, which saves about {a(D[4])} on an $85,000 income. '
       'You need a record of your actual hours for the whole year. The ATO hasn\'t published the 2026-27 rate yet, and from 2026-27 a $1,000 standard deduction covers small work-related claims.</p>')

FAQ = [
    ('What is the ATO work from home rate for 2025-26?',
     '70 cents per hour worked from home. The same rate applied in 2024-25. It was 67 cents in 2022-23 and 2023-24, and 52 cents before that.'),
    ('What is the work from home rate for 2026-27?',
     'As of 16 December 2026 the ATO has not published a fixed rate for 2026-27; its page lists rates up to 2025-26. The calculator lets you change the cents per hour once the new rate is out.'),
    ('How much can I claim for working from home 2 days a week?',
     f'Two 7.6-hour days for 46 weeks is about 699 hours. At 70c that is {a(wfh(15.2, 46, 85000)[2])}, which saves around {a(wfh(15.2, 46, 85000)[4])} in tax on an $85,000 income.'),
    ('Do I need receipts for the 70c method?',
     'You need a record of every hour you worked from home for the whole income year, plus at least one document for each running expense the rate covers, such as a quarterly electricity bill or a phone bill. Keep them for 5 years from when you lodge.'),
    ('Can I estimate my hours?',
     'No. The ATO says an estimate won\'t be accepted. A timesheet, roster, logbook or a diary kept as you go works. In the ATO\'s own example, hours estimated for July 2025 to February 2026 were not allowed.'),
    ('Can I claim my internet and phone as well as 70c?',
     'Not separately. Internet, mobile and home phone use, electricity and gas for heating, cooling and lighting, stationery and computer consumables are all covered by the rate.'),
    ('Can I claim a desk or laptop on top of the fixed rate?',
     'Yes. Equipment and furniture are claimed separately. Items costing $300 or less used mainly for work can be claimed in full straight away; dearer items are depreciated. In the ATO example, 567 hours plus a $250 desk and a $299 chair made a $945 deduction.'),
    ('How does the $1,000 standard deduction affect working from home?',
     f'From the 2026-27 return, you automatically get up to $1,000 for work-related expenses, reduced dollar for dollar by what you claim. If your WFH claim and other work expenses add up to less than $1,000, claiming them gives you nothing extra. Full-time at home, 1,748 hours at 70c is {a(c2[2])}, only {a(c2[3])} more than the standard deduction.'),
    ('How much tax does a $500 work from home deduction save?',
     f'It depends on your marginal rate plus the 2% Medicare levy. In 2025-26 that is 18% on income between $18,201 and $45,000, 32% up to $135,000, 39% up to $190,000 and 47% above. $500 saves about $90, $160, $195 or $235.'),
    ('Do I round the deduction?',
     'The ATO examples drop the cents: 843 hours × 70c = $590.10, claimed as $590. The calculator shows both.'),
]

SRC = (f'<p class="note">Sources (checked {CHK}): '
       '<a href="https://www.ato.gov.au/individuals-and-families/income-deductions-offsets-and-records/deductions-you-can-claim/work-related-deductions/working-from-home-expenses/fixed-rate-method" rel="nofollow">ATO – Fixed rate method (updated 8 June 2026)</a>; '
       '<a href="https://www.ato.gov.au/individuals-and-families/income-deductions-offsets-and-records/deductions-you-can-claim/work-related-deductions/standard-deduction-for-work-related-expenses" rel="nofollow">ATO – Standard deduction for work-related expenses (updated 2 November 2026)</a>; '
       '<a href="https://moneysmart.gov.au/work-and-tax/income-tax" rel="nofollow">Moneysmart (ASIC) – Income tax rates 2025-26 and 2026-27</a>; '
       '<a href="https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/medicare-levy/medicare-levy-reduction/medicare-levy-reduction-for-low-income-earners" rel="nofollow">ATO – Medicare levy reduction for low-income earners</a>. '
       'Examples use this calculator\'s own formula, resident tax rates with LITO and the 2% Medicare levy. General information, not tax advice.</p>')

ART = BOX + f'''<h2 id="how">How the 70c claim works</h2>
<p>The fixed rate method is the simple way to claim working from home costs. You don't add up your power bill and work out the work share. You count the hours you worked at home during the income year and multiply by the rate. For the 2024-25 and 2025-26 years that rate is 70 cents an hour.</p>
<p>With the figures the calculator opens with: 16 hours a week for 46 weeks is 736 hours. 736 × $0.70 = {a2(D[1])}. The ATO's examples drop the cents, so you'd put {a(D[2])} in your return. On a taxable income of $85,000 in 2025-26, your marginal rate is 30% plus the 2% Medicare levy, so the claim cuts your tax by about {a(D[4])}.</p>
<p>That last number surprises people. A deduction isn't a refund of the whole amount. It only reduces the income you're taxed on, so you get back your marginal rate times the claim.</p>

<h2 id="covers">What 70 cents an hour covers</h2>
<p>The rate is meant to cover the extra running costs of working at home:</p>
<ul><li>home and mobile internet or data</li><li>mobile and home phone use</li><li>electricity and gas for heating, cooling and lighting</li><li>stationery and computer consumables, like printer ink and paper</li></ul>
<p>You can't claim any of those again separately. If you put your phone bill in as a separate work expense and also use 70c, that's double dipping, and it's one of the things the ATO checks.</p>
<p>What you can claim on top is equipment and furniture: a desk, an office chair, a monitor, a laptop. Items that cost $300 or less and are used mainly for work can be written off straight away. More expensive items are depreciated over their effective life, and items under $1,000 can go into a low-value pool. Repairs to those items are claimable too. Only if you have a dedicated home office, a room used only for work, can occupancy costs like rent or mortgage interest and cleaning come into it, and that's rare for employees.</p>

<h2 id="examples">How much people actually get back</h2>
<p>The table uses 70c an hour and the 2025-26 tax rates. "Tax saved" includes the Medicare levy. A standard working day is taken as 7.6 hours, which is the full-time 38-hour week split over five days.</p>
<div id="ex-table">{table(['Pattern', 'Weeks', 'Hours', 'Deduction', 'Claim', 'Saved at $45,000', 'Saved at $85,000', 'Saved at $150,000'], ex_rows)}</div>
<p>Even working from home full time, the deduction is a bit over $1,200. That's real money, but don't expect the fixed rate to transform your refund. The income you earn matters as much as the hours: the same 3 days a week saves {ex_rows[2][5]} on $45,000 and {ex_rows[2][7]} on $150,000.</p>
<p>The ATO's own examples line up with this. Keisha worked 843 hours at home: 843 × 70c = $590. Yang worked 567 hours, which is $396.90, and also bought a $250 desk and a $299 chair. Both items cost under $300 each, so the full prices go in, and Yang's total deduction is $945.</p>

<h2 id="records">Keeping the right records</h2>
<p>This is where most claims fall over. You need a record of the actual hours you worked from home for the whole year. Timesheets, rosters, a work calendar, or a simple diary filled in as you go all count. An estimate does not.</p>
<p>The ATO gives the example of Wanda, whose estimated hours for July 2025 to February 2026 were not allowed. Only the 136 hours she had actually recorded counted, a $95 deduction.</p>
<p>You also need at least one record for each type of running expense the rate covers. For most people that means keeping one electricity or gas bill, one phone bill and one internet bill. They show you actually pay those costs. The rate is for costs you actually pay, so if someone else covers the bills, talk to a tax agent before claiming.</p>
<p>Keep everything for five years from the date you lodge. For equipment you depreciate, it's five years from the last year you claim a decline in value.</p>
<p>A tip that saves trouble: many employers' HR or rostering systems already record where you worked each day. Export a copy at the end of June and keep it with your tax papers.</p>

<h2 id="tax">What the claim is worth at your tax rate</h2>
<p>Here are the 2025-26 resident marginal rates with the Medicare levy added. Multiply your deduction by the right line to get your rough saving.</p>
{table(['Taxable income 2025-26', 'Tax rate', 'With 2% Medicare', '$500 claim saves'], [
    ['$18,201 – $45,000', '16%', '18%', '$90'], ['$45,001 – $135,000', '30%', '32%', '$160'],
    ['$135,001 – $190,000', '37%', '39%', '$195'], ['$190,001 and over', '45%', '47%', '$235']])}
<p>For 2026-27 the bottom rate drops to 15%, so the saving in that band falls slightly. In parts of the lower and middle bands the low income tax offset shrinks as income rises, which nudges the real saving up a little; the calculator includes that. At low incomes the low income tax offset and the Medicare levy reduction can mean you pay little or no tax anyway, and then a deduction saves little or nothing. The calculator works this out for your own income.</p>

<h2 id="std">2026-27: the new $1,000 standard deduction</h2>
<p>From the 2026-27 tax return, Australian residents with salary, wages or other labour income get a standard deduction of up to $1,000 for work-related expenses. It's applied automatically. It doesn't apply to the 2025-26 return.</p>
<p>The catch is that it's reduced dollar for dollar by the work-related expenses you claim, and working from home expenses are one of those. So the total you get is whichever is bigger: $1,000, or your actual claims. In practice, a WFH claim of a few hundred dollars adds nothing once the standard deduction is in place.</p>
{table(['2026-27 situation (taxable income $85,000, 70c used for illustration)', 'Total actual claims', 'Extra deduction over $1,000', 'Extra tax saved'], cmp_rows)}
<p>Only when your total work-related expenses go over $1,000 does keeping records pay off. A full-time remote worker with $1,500 of other costs, say professional software and a work laptop, gets the full benefit of every hour logged. For someone working one or two days at home with no other expenses, the standard deduction is simpler and gives the same result.</p>
<p>If you do claim more than the standard amount, the ATO says written evidence such as receipts is required for the expenses you claim from 1 July 2026. So keep logging your hours this year anyway: you won't know until June whether you'll cross $1,000.</p>
<p>The 70c figure in the table is a placeholder. The ATO hadn't set the 2026-27 fixed rate when this page was checked; change the cents field when it does.</p>

<h2 id="actual">Fixed rate or actual cost?</h2>
<p>The other option is the actual cost method: you work out the real extra cost of each expense from bills and usage records. It takes much more work, like measuring the work share of your electricity, and you need records for every expense.</p>
<p>It can come out higher for someone with a big, power-hungry setup, or a dedicated office. For most employees working from home a few days a week, the fixed rate gives a reasonable claim with a fraction of the paperwork. Pick one method for the year and stick to its rules.</p>

<h2 id="mistakes">Mistakes that get claims adjusted</h2>
<p>Claiming the hours you were rostered rather than the hours you actually worked at home. Public holidays, leave and days in the office don't count.</p>
<p>Claiming phone or internet separately on top of the rate. That's already in the 70c.</p>
<p>Using the wrong year's rate. If you're doing an older return, 2022-23 and 2023-24 used 67 cents. On the same 736 hours that's {a2(d67)} instead of {a2(D[1])}.</p>
<p>Counting time that isn't work. Checking emails on your phone in front of the TV for ten minutes isn't the same as a working shift. Be honest in the diary; it's the record the ATO will ask for.</p>
<h2 id="faq" style="margin-top:22px">Common questions</h2>''' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + SRC

TITLE = 'Work From Home Deduction Calculator 2025-26 – ATO 70c Fixed Rate'
DESC = ('Work out your WFH deduction at the ATO fixed rate of 70c an hour, the tax it saves, the records you need and how the $1,000 standard deduction changes 2026-27.')

if __name__ == '__main__':
    print(len(TITLE), len(DESC))
    out = build(P, TITLE, DESC, ART, FAQ, form=form, calc=calc)
    add_top(out, [('By', 'Hong Life Calculators'), ('Checked', CHK), ('Sources', 'ATO, Moneysmart')],
            [('form', 'Calculator'), ('how', 'How 70c works'), ('covers', 'What it covers'), ('examples', 'Examples'),
             ('records', 'Records'), ('tax', 'Tax saved by bracket'), ('std', '2026-27 $1,000 deduction'),
             ('actual', 'Fixed rate or actual cost'), ('mistakes', 'Common mistakes'), ('faq', 'Questions')],
            'On this page', views=('#ex-table', 'en'))
    print(out)
