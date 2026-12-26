"""US Roth IRA calculator (2026-12-10). Examples use the page's own formula:
allowed = limit if MAGI <= low; 0 if MAGI >= high; else limit x (high - MAGI)/(high - low) rounded UP to $10, min $200
(IRS Pub 590-A Worksheet 2-2), capped at taxable compensation; growth: b = b x (1+r) + contribution, each year.
Calc fixed: added tax year 2027 (IR-2026-136 ranges), married filing separately ($0-$10,000), taxable compensation cap,
floating-point safe rounding; result now shows total contributed vs growth.
Official figures checked Dec 10, 2026:
- IRS IR-2025-111 (Nov 13, 2025): 2026 IRA limit $7,500, catch-up $1,100; Roth phase-out single/HOH $153,000-$168,000,
  MFJ $242,000-$252,000, MFS $0-$10,000.
- IRS IR-2026-136 (Nov 12, 2026, Notice 2026-66): 2027 IRA limit $7,500, catch-up $1,100; Roth single/HOH $158,000-$173,000,
  MFJ $250,000-$260,000; MFS $0-$10,000; Saver's Credit MFJ $83,000 / HOH $62,250 / single $41,500 (2026: 80,500/60,375/40,250);
  traditional IRA deduction phase-out (covered) single $83,000-$93,000, MFJ $133,000-$153,000 (2026: 81-91k / 129-149k).
- IRS Pub 590-A (2025): Worksheet 2-2 round up to nearest $10, $200 minimum; MFS who didn't live with spouse uses single
  range; contribute by the return due date; 6% excise tax on excess; no age limit (Table I-2); withdrawn by due date
  with earnings = not contributed.
- 26 CFR 1.408A-6: qualified distribution = 5-taxable-year period (from Jan 1 of first contribution year) AND age 59 1/2,
  death, disability or first-time home purchase; ordering contributions -> conversions -> earnings; no lifetime RMDs.
- IRS Topic 557: 10% additional tax before 59 1/2 on the taxable part; exceptions incl. first-time home up to $10,000.
"""
import sys, math; sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/us/roth-ira-calculator.html'
CHK = 'December 10, 2026'
RNG = {2026: {'s': (153000, 168000), 'm': (242000, 252000), 'ms': (0, 10000)},
       2027: {'s': (158000, 173000), 'm': (250000, 260000), 'ms': (0, 10000)}}


def allowed(st, agi, age, yr=2026, comp=None):
    lim = 8600 if age >= 50 else 7500
    lo, hi = RNG[yr][st]
    if agi <= lo: a = lim
    elif agi >= hi: a = 0
    else:
        a = math.ceil(lim * (hi - agi) / (hi - lo) / 10 - 1e-9) * 10
        if a < 200: a = 200
    if comp is not None: a = min(a, comp)
    return a


def grow(bal, c, r, n):
    for _ in range(n): bal = bal * (1 + r) + c
    return bal


def d0(x): return f'${x:,.0f}'


# ---------- examples ----------
ph26 = [[d0(m), d0(allowed('s', m, 35)), d0(allowed('s', m, 55))] for m in [150000, 155000, 160000, 163000, 167000, 168000]]
ph27 = [[d0(m), d0(allowed('s', m, 35, 2027)), d0(allowed('m', m + 90000, 35, 2027))] for m in [160000, 163000, 165500, 168000, 170000, 172900]]
EX = grow(10000, 7500, .07, 30)
grow_rows = []
for age in [25, 30, 35, 40, 45, 50]:
    n = 65 - age
    c = 7500 if age < 50 else 8600
    b = grow(0, c, .07, n) if age < 50 else grow(0, 8600, .07, n)
    grow_rows.append([str(age), str(n), d0(c * n), d0(b), d0(b - c * n)])
ret_rows = [[f'{r:g}%', d0(grow(0, 7500, r / 100, 30))] for r in [4, 5, 6, 7, 8]]
MID = allowed('s', 160000, 35)       # 2026 single
MID27 = allowed('s', 160000, 35, 2027)
MFJ = allowed('m', 247000, 52)
MFS = allowed('ms', 4000, 35)
MFS2 = allowed('ms', 9990, 35)

form = '''<form class="card" id="form" onsubmit="return false"><h2>Your numbers</h2><style>.money::before{content:"$"}</style><label class="f"><span>Tax year</span><select id="yr"><option value="2026" selected>2026 (contribute until April 15, 2027)</option><option value="2027">2027</option></select></label><label class="f"><span>Filing status</span><select id="st"><option value="s" selected>Single / head of household</option><option value="m">Married filing jointly</option><option value="ms">Married filing separately, lived with spouse</option></select><small>Married filing separately and didn’t live with your spouse at any time in the year? Choose single.</small></label><label class="f"><span>Modified AGI</span><div class="money"><input id="agi" inputmode="decimal" value="120,000"></div></label><label class="f"><span>Taxable compensation (wages, self-employment)</span><div class="money"><input id="comp" inputmode="decimal" value="120,000"></div><small>You can’t put in more than you earned. Married filing jointly: both spouses’ pay together.</small></label><label class="f"><span>Your age at the end of the year</span><input id="age" inputmode="decimal" value="35"></label><label class="f"><span>Planned yearly contribution</span><div class="money"><input id="c" inputmode="decimal" value="7,500"></div></label><label class="f"><span>Current Roth balance</span><div class="money"><input id="bal" inputmode="decimal" value="10,000"></div></label><label class="f"><span>Expected return (%/yr)</span><input id="r" inputmode="decimal" value="7"></label><label class="f"><span>Retirement age</span><input id="ra" inputmode="decimal" value="65"></label></form>'''

calc = '''function calc(){const y=$('yr')?$('yr').value:'2026',st=$('st').value,agi=num('agi'),age=num('age'),lim=age>=50?8600:7500,
 R={'2026':{s:[153000,168000],m:[242000,252000],ms:[0,10000]},'2027':{s:[158000,173000],m:[250000,260000],ms:[0,10000]}},[lo,hi]=R[y][st]||R[y].s;
 let allow=agi<=lo?lim:agi>=hi?0:Math.ceil(lim*(hi-agi)/(hi-lo)/10-1e-9)*10;if(allow>0&&allow<200)allow=200;
 const cp=$('comp')?num('comp'):Infinity,cap=allow>cp;if(cap)allow=Math.max(0,cp);
 const c=Math.max(0,Math.min(num('c'),allow)),r=num('r')/100,n=Math.max(0,Math.round(num('ra')-age)),b0=Math.max(0,num('bal'));let b=b0;for(let i=0;i<n;i++)b=b*(1+r)+c;
 const why=agi>=hi?'Your MAGI is above the '+y+' phase-out, so no direct Roth contribution':agi>lo?'Reduced limit: your MAGI is inside the phase-out range':cap?'Limited to your taxable compensation':'Full limit';
 return big('You can contribute for '+y,usd(allow,0),why)+kv([[y+' IRA limit (all IRAs together)',usd(lim,0)],['Phase-out range',usd(lo,0)+' – '+usd(hi,0)],['Your allowed Roth contribution',usd(allow,0),'t'],['Contribution used in projection',usd(c,0)+' a year'],['Years to retirement',String(n)],['You put in',usd(b0+c*n,0)],['Growth',usd(b-b0-c*n,0)],['Tax-free balance at '+num('ra'),usd(b,0),'pos']])}'''

art = f'''
<h2 id="short">2026 and 2027 Roth IRA limits at a glance</h2>
<p>You can put up to <b>$7,500</b> into IRAs for 2026, or $8,600 if you are 50 or older by December 31. The IRS kept the same $7,500 and $8,600 for 2027, but the income limits moved up. For 2026 a single filer starts losing the Roth option at $153,000 of modified AGI and is fully out at $168,000. In 2027 that range is $158,000 to $173,000.</p>
{table(['', '2026', '2027'], [
    ['IRA contribution limit', '$7,500', '$7,500'],
    ['Age 50+ catch-up', '$1,100 (total $8,600)', '$1,100 (total $8,600)'],
    ['Roth phase-out, single / head of household', '$153,000 – $168,000', '$158,000 – $173,000'],
    ['Roth phase-out, married filing jointly', '$242,000 – $252,000', '$250,000 – $260,000'],
    ['Roth phase-out, married filing separately', '$0 – $10,000', '$0 – $10,000'],
    ['Deadline to contribute', 'April 15, 2027 (tax filing due date)', 'April 2028 filing due date'],
])}
<p>The $7,500 is one limit shared by all your IRAs. If you put $3,000 in a traditional IRA, only $4,500 is left for the Roth. Your 401(k) at work has its own, separate limit and doesn’t eat into this one.</p>

<h2 id="magi">What “modified AGI” means here</h2>
<p>MAGI – modified adjusted gross income – starts from the adjusted gross income on your Form 1040. For Roth purposes you leave out any income from converting a traditional IRA to a Roth and add back a few things, such as the traditional IRA deduction and foreign earned income you excluded. For most people with a paycheck, MAGI is close to AGI. Pre-tax 401(k) contributions already lower AGI, which is one quiet way to slip under the phase-out.</p>
<p>Two other rules sit next to the income test. You need taxable compensation – wages, salary, tips, self-employment earnings – at least equal to what you put in. Interest, dividends and rental income don’t count. And there is no age limit. You can keep contributing at 75 as long as you have earned income.</p>

<h2 id="phase">How the phase-out is calculated</h2>
<p>Inside the range you get a slice of the limit. The IRS worksheet in Publication 590-A does it in three steps: work out how far into the range you are, take that share off your limit, then round the result up to the next $10. If the answer is above zero but under $200, you may still put in $200.</p>
<p>Say you are single, 35, and your 2026 MAGI is $160,000. You are $7,000 into a $15,000-wide range, so you lose 7/15 of $7,500, which is $3,500. That leaves $4,000. In 2027 the same $160,000 is only $2,000 into the higher range, and the limit is {d0(MID27)}.</p>
<h3 id="examples-h">Your 2026 Roth limit by income (single)</h3>
<div id="examples">{table(['MAGI', 'Under 50', '50 or older'], ph26)}</div>
<h3>2027: single vs. married filing jointly</h3>
<p>Second column is a single filer, third is a married couple filing jointly with $90,000 more MAGI (each spouse under 50).</p>
{table(['Single MAGI', 'Single, 2027', 'Couple (MAGI + $90,000)'], ph27)}
<p>Watch the last single row. At $172,900 the formula gives only $50, so the $200 minimum kicks in. Above $173,000 the answer is zero.</p>
<p>Married couples each get their own IRA limit, even if only one of them works – this is the spousal IRA. A couple filing jointly with MAGI of $247,000 in 2026, both 52, can each put in {d0(MFJ)}.</p>

<h2 id="mfs">Married filing separately is the trap</h2>
<p>If you file separately and lived with your spouse at any point in the year, the range is $0 to $10,000 and it doesn’t rise with inflation. With $4,000 of MAGI you could put in {d0(MFS)}; at $9,990 you get the $200 floor; at $10,000 or more you get nothing. Almost everyone filing separately is shut out. If you lived apart for the whole year, you use the single range instead.</p>

<h2 id="growth">What a Roth can grow to</h2>
<p>The default numbers in the calculator – $10,000 already saved, $7,500 a year, 7% a year, age 35 to 65 – end at about <b>{d0(EX)}</b>. None of that is taxed when you take it out in retirement, as long as the withdrawal is qualified (see below).</p>
<p>Starting from zero and putting in the full limit every year until 65 at a 7% return:</p>
{table(['Start age', 'Years', 'You put in', 'Balance at 65', 'Growth'], grow_rows)}
<p>The table assumes the limit stays at today’s amount; when the IRS raises it for inflation, the numbers go up. The return assumption matters even more. The same 30 years of $7,500 deposits:</p>
{table(['Average return', 'Balance after 30 years'], ret_rows)}
<p>7% is a common long-run assumption for a stock-heavy portfolio before inflation, not a promise. Try 5% for a more careful plan.</p>

<h2 id="withdraw">Taking money out</h2>
<p>Your own contributions can come out at any time, for any reason, with no tax and no penalty. The IRS treats withdrawals as coming from contributions first, then from converted amounts, and only then from earnings.</p>
<p>The earnings are tax-free once the withdrawal is “qualified.” That needs two things. First, five tax years have passed since January 1 of the year you first funded any Roth IRA. Second, you are 59½ or older, disabled, using up to $10,000 for a first home, or the money goes to your heirs after death. If you make your first contribution for 2026 in March 2027, the clock still starts on January 1, 2026.</p>
<p>Take earnings out before both boxes are ticked and they’re taxable, usually with an extra 10% tax if you’re under 59½, unless an exception applies. There are many exceptions, including disability, certain medical bills, college costs, and a birth or adoption up to $5,000. And unlike a traditional IRA, a Roth has no required minimum distributions while you’re alive.</p>

<h2 id="cases">What changes if…</h2>
<h3>…your income lands above the limit after you contributed</h3>
<p>That’s an excess contribution, and the IRS charges 6% a year on it until it’s fixed. The easy fix: ask your IRA provider to withdraw the excess plus whatever it earned before your tax filing due date, including extensions. Many people with a bonus-heavy year simply wait until they know their AGI and contribute in early April.</p>
<h3>…you earn too much for any Roth</h3>
<p>People often contribute to a traditional IRA without taking a deduction and then convert it to a Roth – the so-called backdoor Roth. It’s legal, but if you already have pre-tax money in any traditional, SEP or SIMPLE IRA, part of the conversion becomes taxable. Talk to a tax professional before you try it.</p>
<h3>…you have a workplace plan too</h3>
<p>The Roth income limits apply either way. Having a 401(k) only affects whether a traditional IRA contribution is deductible. For 2027 that deduction phases out between $83,000 and $93,000 for single filers covered by a plan at work.</p>
<h3>…your income is modest</h3>
<p>Look at the Saver’s Credit. For 2027 it’s available up to $41,500 of AGI for single filers, $62,250 for heads of household and $83,000 for married couples filing jointly (2026: $40,250, $60,375 and $80,500). A Roth contribution counts.</p>

<h2 id="tips">Roth or traditional?</h2>
<p>A Roth makes sense when you expect your tax rate in retirement to be the same or higher than now – common early in a career. A deductible traditional IRA wins when your rate today is high and you expect it to drop. If you can’t tell, splitting between the two is a reasonable hedge. For workplace savings, compare with the <a href="/us/401k-calculator.html">401(k) calculator</a>.</p>
'''

FAQ = [
    ('What is the Roth IRA limit for 2026?', '$7,500, or $8,600 if you are 50 or older by the end of the year. It is one limit for all your traditional and Roth IRAs together, and you can’t put in more than your taxable compensation.'),
    ('What is the Roth IRA limit for 2027?', 'Still $7,500, plus the $1,100 catch-up at 50 or older. The income ranges rose to $158,000–$173,000 for single filers and $250,000–$260,000 for married couples filing jointly.'),
    ('What are the 2026 Roth IRA income limits?', 'Single and head of household: full contribution below $153,000 of MAGI, reduced up to $168,000, none above. Married filing jointly: $242,000 to $252,000. Married filing separately (lived together): $0 to $10,000.'),
    ('How much can I contribute to a Roth IRA if I make $160,000?', f'For 2026 as a single filer under 50, $4,000. For 2027, {d0(MID27)}, because the range moved up.'),
    ('When is the deadline to contribute to a Roth IRA for 2026?', 'The due date of your 2026 tax return, April 15, 2027. Tell your provider which year the deposit is for.'),
    ('Can I contribute to a Roth IRA and a 401(k) in the same year?', 'Yes. The 401(k) has its own limit. The Roth IRA income test still applies.'),
    ('Can my non-working spouse have a Roth IRA?', 'Yes, if you file jointly and your combined taxable compensation covers both contributions. Each spouse can put in up to the full limit.'),
    ('What happens if I contribute too much to a Roth IRA?', 'The excess is taxed 6% a year until it’s removed. Withdraw it with its earnings by your filing due date (with extensions) to avoid the tax.'),
    ('Can I withdraw Roth IRA contributions early?', 'Yes. Contributions come out first and are never taxed or penalized. Earnings are tax-free only after the 5-year period and age 59½ (or disability, death, or up to $10,000 for a first home).'),
    ('Is there an age limit for Roth IRA contributions?', 'No. You can contribute at any age if you have taxable compensation, and a Roth has no required minimum distributions during your lifetime.'),
]

art += '<h2 id="faq" style="margin-top:22px">Frequently asked questions</h2>' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + f'''
<p class="note">Sources (checked {CHK}): <a href="https://www.irs.gov/newsroom/401k-limit-increases-to-25500-for-2027-ira-limit-remains-7500" rel="nofollow">IRS – IR-2026-136, 2027 limits (Notice 2026-66)</a>; <a href="https://www.irs.gov/newsroom/401k-limit-increases-to-24500-for-2026-ira-limit-increases-to-7500" rel="nofollow">IRS – IR-2025-111, 2026 limits</a>; <a href="https://www.irs.gov/publications/p590a" rel="nofollow">IRS Publication 590-A</a>; <a href="https://www.irs.gov/taxtopics/tc557" rel="nofollow">IRS Topic 557, additional tax on early distributions</a>; <a href="https://www.law.cornell.edu/cfr/text/26/1.408A-6" rel="nofollow">26 CFR 1.408A-6, Roth IRA distributions</a>. Examples calculated with this page’s formula. General information, not tax advice.</p>'''

TITLE = 'Roth IRA Calculator 2026 & 2027 – Limits, Income Phase-Out'
DESC = 'Roth IRA limit $7,500 ($8,600 at 50+) for 2026 and 2027. See your reduced amount in the phase-out ($153k–$168k / $158k–$173k single) and tax-free growth.'

if __name__ == '__main__':
    print(ph26, ph27, EX, MID, MID27, MFJ, MFS, MFS2, grow_rows, ret_rows, sep='\n')
    out = build(P, TITLE, DESC, art, FAQ, form=form, calc=calc)
    add_top(out, [('By', 'Hong Life Calculators'), ('Checked', CHK), ('Sources', 'IRS, Code of Federal Regulations')],
            [('form', 'Calculator'), ('short', '2026 & 2027 limits'), ('magi', 'What MAGI means'), ('phase', 'Phase-out math'),
             ('mfs', 'Married filing separately'), ('growth', 'Growth examples'), ('withdraw', 'Taking money out'),
             ('cases', 'What changes if…'), ('tips', 'Roth or traditional?'), ('faq', 'FAQ')],
            'On this page', ('#examples', 'en'))
    print(out)
