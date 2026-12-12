"""UK (England) free childcare hours checker (enriched 2026-12-12). British English, GBP.

Page formula (re-implemented below as check()): each parent passes the earnings test if expected earnings over the next
3 months >= 16 h x 13 weeks x the minimum wage for their age band (21+ / 18-20 / under 18 or apprentice), unless they are
newly self-employed (<12 months), on sick/annual/parental leave, or (in a couple, with the other parent working) on
Carer's Allowance or another listed benefit. Each parent's adjusted net income must be <= GBP 100,000. A single parent
must pass alone. Eligible + child 9 months to school age -> 30 h/week for 38 weeks (1,140 h a year); otherwise a 3-4 year
old still gets the universal 15 h (570 h a year); a 2-year-old may get 15 h only through the benefits-based Early Learning
offer. Hours a week when stretched = yearly hours / weeks used (38-52).

Calc changes vs original (ids a, b, ia, ib, sp kept): the minimum-earnings threshold was a single hard-coded GBP 2,644
for everyone (rounded, and wrong for parents under 21 / apprentices) -> now age band per parent (ag1, ag2) with the exact
gov.uk figures (GBP 2,643.68 / 2,256.80 / 1,664) and a period switch (yr) for rates from 1 April 2027 (computed from the
published April 2027 NMW/NLW rates); added situation per parent (st1, st2: working / new self-employed / on leave /
listed benefit), child age (ca) and weeks the hours are spread over (wk). Single parents now never fail on parent 2.

Official sources checked 12 December 2026:
- GOV.UK Free Childcare for Working Parents: Check if you're eligible https://www.gov.uk/30-hours-free-childcare :
  9 months to 4 years, 30 h a week for 38 weeks; adjusted net income over GBP 100,000 (incl. foreign income) -> not eligible;
  minimum income next 3 months GBP 2,643.68 (21+, GBP 203.36/wk), GBP 2,256.80 (18-20, GBP 173.60/wk), GBP 1,664 (under 18 or
  apprentice, GBP 128/wk), 16 h a week at NMW/NLW; averaging over tax year for irregular pay / self-employed; new business
  <12 months can earn less; dividends, interest, property income, pensions don't count; leave types and listed benefits
  for a non-working partner; NI number and immigration conditions; reconfirm every 3 months.
- GOV.UK When to apply https://www.gov.uk/free-childcare-if-working/when-to-apply : apply from 23 weeks old; 9-month
  birthday 1 Sep-31 Dec -> 1 Jan (deadline 31 Dec), 1 Jan-31 Mar -> 1 Apr (31 Mar), 1 Apr-31 Aug -> 1 Sep (31 Aug).
- GOV.UK What you'll get https://www.gov.uk/free-childcare-if-working/what-youll-get : stretching, extras (meals, nappies,
  extra hours, trips), 2-year-old 15 + 15 combination.
- GOV.UK After you've applied https://www.gov.uk/free-childcare-if-working/after-applying : 11-digit code, give to provider
  with NI number and child's date of birth; decision usually immediate or within 10 days; reconfirm every 3 months; apply
  >3 months ahead -> reconfirm to keep code valid.
- GOV.UK Free childcare for 3 to 4 year olds https://www.gov.uk/help-with-childcare-costs/free-childcare-and-education-for-3-to-4-year-olds :
  570 h a year, usually 15 h x 38 weeks, from the term after 3rd birthday (terms 1 Jan, 1 Apr, 1 Sep), stretching if offered.
- GOV.UK 15 hours for 2-year-olds https://www.gov.uk/help-with-childcare-costs/15-hours-free-childcare-early-learning-2-year-olds :
  UC with household take-home income <= GBP 15,400 (excl. benefits), legacy benefits, EHC plan, DLA, looked-after/left care.
- DfE statutory guidance Early education and childcare (valid from 1 April 2026)
  https://www.gov.uk/government/publications/early-education-and-childcare--2/early-education-and-childcare-valid-from-1-april-2026 :
  1,140 h working parent entitlement; 570 h universal; stretch up to 52 weeks; no more than 15/30 h a week; no session
  >10 h, not before 6am/after 8pm, max 2 sites a day; grace period table A (audit dates 11 Feb, 1 Apr, 27 May, 1 Sep,
  22 Oct, 1 Jan); no mandatory charges, no top-up fees/registration fees/deposits for free places; code valid on 31 Mar /
  31 Aug / 31 Dec.
- Best Start in Life (DfE) eligibility page https://beststartinlife.gov.uk/childcare-early-years-education/15-and-30-hours-support/working-families/eligibility/ :
  same earnings figures; 2-year-olds 15 h from each scheme up to 30 h total.
- GOV.UK NMW/NLW rates https://www.gov.uk/national-minimum-wage-rates : April 2026 21+ 12.71, 18-20 10.85, under 18 8.00,
  apprentice 8.00; April 2027 13.21, 11.27, 8.31, 8.31.
- GOV.UK Adjusted net income https://www.gov.uk/guidance/adjusted-net-income : steps; Gift Aid and relief-at-source pension
  grossed up (GBP 1.25 per GBP 1).
- GOV.UK Apply https://www.gov.uk/free-childcare-if-working/apply-for-free-childcare-if-youre-working : one application, one
  childcare account for both schemes, ~20 minutes, NI numbers, UTR, birth certificate ref. GOV.UK Tax-Free Childcare
  https://www.gov.uk/tax-free-childcare : GBP 2 per GBP 8, GBP 500/quarter, GBP 2,000/yr (4,000 disabled).
- mygov.scot funded ELC https://www.mygov.scot/childcare-costs-help/funded-early-learning-and-childcare : up to 1,140 h a year
  for 3-5 year olds. gov.wales https://www.gov.wales/get-30-hours-childcare-3-and-4-year-olds : up to 30 h a week for 3-4
  year olds, up to 48 weeks, at least 10 h nursery education + up to 20 h childcare.
Left out (not verified today): Wales/NI earnings and income limits, NI scheme details, Childcare Service helpline number,
provider funding rates, typical nursery fees (so no "value of the hours" figure), grace-period rules for 3-month
reconfirm misses other than Table A, exact 2027 eligibility figures as published by gov.uk (we show our own calculation
from the April 2027 NMW/NLW rates, labelled as such).
"""
import sys
sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/uk/free-childcare-hours-calculator.html'
CHK = '12 December 2026'
RATES = {'26': (12.71, 10.85, 8.00), '27': (13.21, 11.27, 8.31)}  # 21+, 18-20, under 18 / apprentice


def minimum(age, yr='26'):
    return round(RATES[yr][age] * 16 * 13 + 1e-9, 2)


def g(x, d=2):
    s = f'£{abs(x):,.{d}f}'
    return ('−' if x < 0 else '') + s


def g0(x):
    return g(x, 2) if round(x, 2) != round(x) else g(x, 0)


def passes(earn, ani, age=0, st='w', yr='26'):
    inc = ani <= 100000
    if st == 'w':
        return inc and earn >= minimum(age, yr)
    return inc


def check(a, ia, b=0, ib=0, sp=False, ag1=0, ag2=0, st1='w', st2='w', ca='3y', wk=38, yr='26'):
    ok1 = passes(a, ia, ag1, st1, yr)
    ok2 = True if sp else passes(b, ib, ag2, st2, yr)
    working = (st1 != 'bn') if sp else not (st1 == 'bn' and st2 == 'bn')
    elig = ok1 and ok2 and working
    if elig and ca != 'u9':
        hrs = 1140
    elif ca == '3y':
        hrs = 570
    else:
        hrs = 0
    return dict(elig=elig, ok1=ok1, ok2=ok2, hrs=hrs, wk_hours=(hrs / wk if hrs else 0))


# worked examples
E1 = check(6000, 45000, 3000, 20000, ca='2y')
E2a = 16 * 12.71 * 13; E2b = 15 * 12.71 * 13
E2 = check(E2b, 18000, 9000, 30000, ca='3y')
E3a = check(2300, 9000, 7000, 40000, ag1=1, ca='9m')
E3b = check(2300, 9000, 7000, 40000, ag1=0, ca='9m')
E4_ani = 104000 - 4000 * 1.25
E4 = check(26000, E4_ani, 5000, 30000, ca='9m')
E5 = check(2500, 15000, sp=True, st1='se', ca='9m')
E6 = check(0, 0, 6000, 32000, st1='bn', ca='3y')

ex_rows = [
    ['Couple, both 21+, expecting £6,000 and £3,000 over 3 months, incomes £45,000 and £20,000, child aged 2', 'Both pass', '30 hours a week'],
    [f'Parent works 15 hours a week at £12.71 ({g(E2b)} over 13 weeks), child aged 3', f'Fails by {g(minimum(0) - E2b)}', '15 universal hours only'],
    ['Same parent goes up to 16 hours a week', f'Passes ({g(E2a)})', '30 hours a week'],
    [f'Parent aged 19 expecting £2,300, partner £7,000', f'Passes (19-year-old test is {g(minimum(1))})', '30 hours a week'],
    [f'Same £2,300, but the parent is 21', f'Fails (test is {g(minimum(0))})', 'No working-parent hours'],
    [f'£104,000 salary, pays £4,000 into a relief-at-source pension', f'Adjusted net income {g0(E4_ani)}: passes', '30 hours a week'],
    ['Single parent, self-employed for 7 months, expecting £2,500', 'Passes (new business rule)', '30 hours a week'],
    ['One parent gets Carer’s Allowance, the other expects £6,000', 'Passes', '30 hours a week'],
]
assert E1['elig'] and not E2['elig'] and E2['hrs'] == 570 and E3a['elig'] and not E3b['elig'] and E4['elig'] and E5['elig'] and E6['elig']

stretch = [[str(w), f'{1140 / w:.2f}'.rstrip('0').rstrip('.'), f'{570 / w:.2f}'.rstrip('0').rstrip('.')] for w in (38, 44, 48, 50, 51, 52)]

min_rows = []
for i, lab in enumerate(['21 or over', '18 to 20', 'Under 18, or an apprentice']):
    r26, r27 = RATES['26'][i], RATES['27'][i]
    min_rows.append([lab, f'£{r26:.2f}', g(minimum(i, '26')), g(minimum(i, '26') / 13), f'£{r27:.2f}', g(minimum(i, '27'))])

form = '''<form class="card" id="form" onsubmit="return false"><h2>Your numbers</h2>
<label class="f"><span>Child’s age</span><select id="ca"><option value="u9">Under 9 months</option><option value="9m">9 months to 2 years</option><option value="2y">2 years old</option><option value="3y" selected>3 or 4 years old (not yet at school)</option></select></label>
<label class="f"><span>When you apply or reconfirm</span><select id="yr"><option value="26" selected>Now, until 31 March 2027</option><option value="27">From 1 April 2027 (new minimum wage)</option></select></label>
<label class="chk"><input type="checkbox" id="sp"> Single parent (no partner living with you)</label>
<label class="f"><span>Parent 1 earnings next 3 months (before tax)</span><div class="money"><input id="a" inputmode="decimal" value="6,000"></div></label>
<label class="f"><span>Parent 1 age</span><select id="ag1"><option value="0" selected>21 or over</option><option value="1">18 to 20</option><option value="2">Under 18, or an apprentice</option></select></label>
<label class="f"><span>Parent 1 situation</span><select id="st1"><option value="w" selected>Working or starting a job</option><option value="se">Self-employed, started under 12 months ago</option><option value="lv">On sick, annual, maternity, paternity, adoption or shared parental leave</option><option value="bn">Not working: Carer’s Allowance or another listed benefit</option></select></label>
<label class="f"><span>Parent 1 adjusted net income (this tax year)</span><div class="money"><input id="ia" inputmode="decimal" value="45,000"></div></label>
<label class="f"><span>Parent 2 earnings next 3 months (0 if single parent)</span><div class="money"><input id="b" inputmode="decimal" value="3,000"></div></label>
<label class="f"><span>Parent 2 age</span><select id="ag2"><option value="0" selected>21 or over</option><option value="1">18 to 20</option><option value="2">Under 18, or an apprentice</option></select></label>
<label class="f"><span>Parent 2 situation</span><select id="st2"><option value="w" selected>Working or starting a job</option><option value="se">Self-employed, started under 12 months ago</option><option value="lv">On sick, annual, maternity, paternity, adoption or shared parental leave</option><option value="bn">Not working: Carer’s Allowance or another listed benefit</option></select></label>
<label class="f"><span>Parent 2 adjusted net income (this tax year)</span><div class="money"><input id="ib" inputmode="decimal" value="20,000"></div></label>
<label class="f"><span>Weeks a year your nursery spreads the hours over</span><input id="wk" inputmode="decimal" value="38"><small>38 is term-time only. Many nurseries “stretch” the same yearly hours over up to 52 weeks.</small></label>
</form>'''

calc = '''function calc(){const R={'26':[12.71,10.85,8],'27':[13.21,11.27,8.31]},yr=$('yr')?$('yr').value:'26',mn=a=>Math.round(R[yr][a]*208*100)/100,
 sp=$('sp').checked,ca=$('ca')?$('ca').value:'3y',wk=Math.min(52,Math.max(38,num('wk')||38));
 const t=(e,i,a,s)=>{const m=mn(a),inc=i<=100000,earn=s!=='w'||e>=m;return {ok:inc&&earn,m,inc,earn,s}};
 const p1=t(num('a'),num('ia'),+$('ag1').value,$('st1').value),p2=sp?null:t(num('b'),num('ib'),+$('ag2').value,$('st2').value);
 const work=sp?p1.s!=='bn':!(p1.s==='bn'&&p2.s==='bn'),el=p1.ok&&(sp||p2.ok)&&work;
 const why=p=>!p.inc?'✗ adjusted net income over £100,000':p.s==='se'?'✓ new business: can earn less':p.s==='lv'?'✓ on leave counts as working':p.s==='bn'?'✓ listed benefit (partner must work)':p.earn?'✓ above '+gbp2(p.m):'✗ needs '+gbp2(p.m)+' (short by '+gbp2(p.m-num(p===p1?'a':'b'))+')';
 let hrs=0,head,val;
 if(el&&ca!=='u9'){hrs=1140;head='Likely eligible for working-parent hours';val='30 hours'}
 else if(el){head='Likely eligible once your child is 9 months';val='30 hours';hrs=1140}
 else if(ca==='3y'){hrs=570;head='Not eligible for 30 hours – universal hours only';val='15 hours'}
 else if(ca==='2y'){head='Not eligible for working-parent hours';val='—'}
 else{head='Not eligible for working-parent hours';val='—'}
 const rows=[['Parent 1',why(p1)],['Parent 2',sp?'n/a (single parent)':why(p2)]];
 if(!work)rows.push(['Work rule','✗ at least one parent must be working']);
 if(hrs){rows.push(['Free hours a year',hrs.toLocaleString('en-GB')]);rows.push(['Hours a week over '+wk+' weeks',(Math.round(hrs/wk*100)/100).toLocaleString('en-GB')])}
 let note='';
 if(ca==='u9')note=el?'You can apply from when your baby is 23 weeks old. Hours start the term after they turn 9 months (1 January, 1 April or 1 September).':'Under-9-month-olds get no funded hours in England.';
 else if(ca==='2y'&&!el)note='A 2-year-old can still get 15 hours through Early Learning for 2 year olds if you get certain benefits (for example Universal Credit with household take-home pay of £15,400 a year or less).';
 else if(ca==='3y'&&!el)note='Every 3 and 4 year old in England gets 15 hours a week for 38 weeks from the term after their 3rd birthday, whatever their parents earn.';
 return big(head,val,hrs?'a week for 38 weeks ('+hrs.toLocaleString('en-GB')+' hours a year)':'')+kv(rows)+(note?'<p class="note">'+note+'</p>':'')+'<p class="note">Minimum earnings = 16 hours a week × 13 weeks × the minimum wage for each parent’s age. England only.</p>'}
'''

art = f'''
<p>In England, working parents of children from 9 months old up to school age can get <b>30 hours</b> of funded childcare a week for 38 weeks a year (1,140 hours). To qualify in 2026/27, each parent must expect to earn at least {g(minimum(0))} over the next 3 months if they are 21 or over – that is 16 hours a week at the £12.71 National Living Wage – and neither parent can have adjusted net income over £100,000. All 3 and 4 year olds get 15 hours a week whatever their parents earn.</p>

<h2 id="who">Who gets what, by age</h2>
<p>England has three separate offers, and people mix them up all the time. One is for working families. One is for every 3 and 4 year old. One is for 2-year-olds in families on certain benefits. Here is how they fit together.</p>
{table(['Child’s age', 'Working parents who pass the test', 'Everyone else'], [
    ['Under 9 months', 'Nothing yet – apply from 23 weeks old', 'Nothing'],
    ['9 months to 2 years', '30 hours a week (Free Childcare for Working Parents)', 'Nothing'],
    ['2 years old', '30 hours a week; or 15 hours from Early Learning for 2 year olds + 15 from the working-parent offer if you qualify for both', '15 hours a week, only if you get certain benefits or your child has an EHC plan, gets DLA or has been in care'],
    ['3 and 4 years old', '30 hours a week (15 universal + 15 working-parent)', '15 hours a week (570 hours a year), for everyone'],
])}
<p>All of these run for 38 weeks a year – roughly school term time. The hours stop when your child starts reception class. The universal 15 hours for 3 and 4 year olds start the term after the third birthday, and terms start on 1 January, 1 April and 1 September.</p>

<h2 id="earnings">The minimum earnings test</h2>
<p>This is the rule most people fail by accident. Each parent has to expect to earn, before tax, at least what they would get for 16 hours a week at the minimum wage for their age, over the next 3 months. The government counts 3 months as 13 weeks. So for someone aged 21 or over it is 16 × 13 × £12.71 = <b>{g(minimum(0))}</b>.</p>
{table(['Parent’s age', 'Minimum wage from April 2026', 'Earnings needed, next 3 months', 'Per week', 'Rate from April 2027', 'Our figure from April 2027'], min_rows)}
<p>The April 2026 figures in the third column are the ones printed on GOV.UK. The last column is our own sum using the April 2027 rates the government has already announced (£13.21 for 21 and over). It applies to anyone who applies or reconfirms from 1 April 2027 – a parent working exactly 16 hours a week at the minimum wage gets a pay rise on the same day, so they keep passing.</p>
<p>What counts is total pay from all your jobs. Dividends, savings interest, rent from property you invest in and pension income do not count. If your pay goes up and down, or you are self-employed and the next 3 months look quiet, you can use an average of what you expect to earn over the whole tax year instead. If you started your business less than 12 months ago, the minimum doesn’t apply: GOV.UK simply says you can earn less.</p>

<h3>Who passes even without earning</h3>
<p>You are usually treated as working if you are on sick leave, annual leave, maternity, paternity, adoption or shared parental leave, getting Statutory Neonatal Care Pay, or on Bereaved Partner’s Paternity Leave. In a couple, one parent can be out of work and you can still qualify if the other parent works and the one at home is on carer’s leave or gets Carer’s Allowance, Incapacity Benefit, Severe Disablement Allowance, contribution-based ESA, the carer or limited-capability-for-work element of Universal Credit, or National Insurance credits. Both parents cannot be in that position at once – somebody has to be working.</p>

<h2 id="income">The £100,000 limit and adjusted net income</h2>
<p>If either parent expects adjusted net income over <b>£100,000</b> in the current tax year, the family can’t get the working-parent hours. It is a hard cliff: £100,001 and you lose all the working-parent hours, not just some of them. Foreign income counts too.</p>
<p>Adjusted net income is not your salary. HMRC starts with your taxable income, takes off pension payments made gross, without tax relief (for example through a workplace net pay scheme), then takes off £1.25 for every £1 you pay into a pension that claims basic-rate relief at source, and £1.25 for every £1 of Gift Aid. So someone on £104,000 who pays £4,000 into a personal pension gets an adjusted net income of 104,000 − 4,000 × 1.25 = <b>{g0(E4_ani)}</b>, and is back under the line.</p>
<p>If you are close to £100,000, it is worth sitting down with your payslips before you apply. A bonus paid in March can push you over for the whole year. Plenty of parents use an extra pension payment to stay eligible – it is legal and HMRC’s own guidance explains the sum.</p>

<h2 id="examples">Worked examples</h2>
<p>Each line below was run through this calculator. Incomes are adjusted net income for the tax year; earnings are what the parent expects over the next 3 months.</p>
<div id="ex-table">{table(['Family', 'Earnings test', 'Result'], ex_rows)}</div>
<h3>One hour a week makes the difference</h3>
<p>Sam works 15 hours a week at a café on £12.71 an hour. Over 13 weeks that is {g(E2b)}, which is {g(minimum(0) - E2b)} short of {g(minimum(0))}. Their partner earns well, but it doesn’t matter: both parents must pass. Their 3-year-old still gets the universal 15 hours. If Sam picks up one more hour a week, the 3 months come to {g(E2a)} and the child gets 30 hours. That single extra shift is worth 570 free hours a year.</p>
<h3>Younger parents have a lower bar</h3>
<p>Kai is 19 and expects £2,300 over the next 3 months. The test for 18 to 20 year olds is {g(minimum(1))}, so Kai passes. The day Kai turns 21 the bar goes up to {g(minimum(0))}, and the same £2,300 would fail. Because you reconfirm every 3 months, a birthday can quietly change your answer – check again after it.</p>
<h3>Single parent who has just gone self-employed</h3>
<p>Leah started cleaning houses for herself 7 months ago and expects about £2,500 this quarter. On the normal test she would fail, but the new business rule says someone who started less than 12 months ago can earn less. She qualifies. After her first year she will need to pass the {g(minimum(0))} test, or use the yearly average option if her work is seasonal.</p>

<h2 id="stretch">Term-time or stretched: hours a week</h2>
<p>The 30 hours are really a yearly total of 1,140 hours. Term-time only means 30 hours a week for 38 weeks, with nothing in the holidays. Many nurseries and childminders instead “stretch” the hours over more weeks, so you get fewer free hours each week but some help all year round. The yearly total stays the same, and you can never take more than 30 (or 15) hours in one week. Whether stretching is on offer is up to your provider.</p>
<div id="stretch-table">{table(['Weeks a year', '30-hour offer: hours a week', '15-hour offer: hours a week'], stretch)}</div>
<p>So at a nursery open 51 weeks a year, the 30 hours become about 22 hours a week. If your child is there 40 hours a week, you pay for the other 18 or so. Put your provider’s number of weeks into the calculator to see your own figure.</p>

<h2 id="dates">When to apply: the term deadlines</h2>
<p>You apply online on GOV.UK. It usually takes about 20 minutes, and you need both parents’ National Insurance numbers, a UTR if you are self-employed, and your child’s birth certificate reference number if you have one. The same application sets up a childcare account that also covers Tax-Free Childcare. You can apply once your baby is 23 weeks old. Most people hear straight away; extra checks can take up to 10 days. If you pass, you get an 11-digit code, which you give to your nursery or childminder with your National Insurance number and your child’s date of birth.</p>
{table(['Your child turns 9 months between', 'Hours can start from', 'Get your code by'], [
    ['1 September and 31 December', '1 January', '31 December'],
    ['1 January and 31 March', '1 April', '31 March'],
    ['1 April and 31 August', '1 September', '31 August'],
])}
<p>Don’t leave it to the last day. The code needs to be valid on the deadline date, and the nursery has to check it before the child starts. If you are going back to work after leave, or starting a new job, GOV.UK lets you apply a little later in the term cycle – for example, if you start work between 1 October and 31 January, apply between 1 September and 31 December for hours from 1 January.</p>

<h2 id="reconfirm">Reconfirming every 3 months, and the grace period</h2>
<p>Every 3 months you must sign in to your childcare account and confirm your details are still right. If you applied more than 3 months before the hours start, you have to reconfirm before then too, or the code lapses. Put a reminder in your phone the day you get the code – forgetting is the easiest way to lose a place you were entitled to.</p>
<p>If you stop qualifying – you lose a job, or your income rises over £100,000 – you don’t lose the hours overnight. Councils check codes on fixed dates and the Department for Education’s guidance gives a grace period:</p>
{table(['Code stops being valid between', 'Council check date', 'Funded hours continue until'], [
    ['1 January and 10 February', '11 February', '31 March'],
    ['11 February and 31 March', '1 April', '31 August'],
    ['1 April and 26 May', '27 May', '31 August'],
    ['27 May and 31 August', '1 September', '31 December'],
    ['1 September and 21 October', '22 October', '31 December'],
    ['22 October and 31 December', '1 January', '31 March'],
])}
<p>A child cannot start a new working-parent place while in a grace period. And if your child is 3 or 4, the universal 15 hours carry on regardless.</p>

<h2 id="costs">What the nursery can and can’t charge</h2>
<p>The free hours must be free. A provider cannot charge top-up fees, registration fees, deposits or retainers for a funded place, and no charge linked to the free hours can be compulsory. They can charge for meals, nappies, trips and other extras, and for any hours above your funded ones, but those extras must be optional. You can offer to bring your own food or nappies; if the nursery refuses, GOV.UK says to contact your local council. In practice many nurseries add a daily “consumables” charge, so ask for the full price list before you sign anything.</p>
<p>The free hours combine well with Tax-Free Childcare, which you get through the same childcare account: for every £8 you pay in for extra hours, the government adds £2, up to £2,000 a year per child (£4,000 if disabled). HMRC checks whether you qualify for both in the same application, so you don’t need to apply twice.</p>

<h2 id="nations">Scotland, Wales and Northern Ireland</h2>
<p>This checker is for England only. Scotland funds up to 1,140 hours a year of early learning and childcare for 3 to 5 year olds (about 30 hours a week in term time). Wales has the Childcare Offer: up to 30 hours a week of nursery education and childcare for 3 and 4 year olds, for up to 48 weeks a year, with its own eligibility rules. Northern Ireland has different schemes again – see nidirect. If you live outside England, check your own government’s pages rather than this calculator.</p>
'''

FAQ = [
    ('How much do I need to earn to get 30 hours free childcare in 2026?', f'Each parent must expect to earn at least {g(minimum(0))} before tax over the next 3 months if aged 21 or over ({g(minimum(0)/13)} a week), {g(minimum(1))} if aged 18 to 20, or {g(minimum(2))} if under 18 or an apprentice. That is 16 hours a week at the minimum wage for your age.'),
    ('Will the earnings threshold go up in April 2027?', f'The minimum wage rises on 1 April 2027 to £13.21 for workers aged 21 and over, so 16 hours a week for 13 weeks becomes {g(minimum(0, "27"))} by our calculation ({g(minimum(1, "27"))} at 18 to 20, {g(minimum(2, "27"))} under 18 or apprentice). GOV.UK will publish the official figures.'),
    ('Can I get 30 hours if I earn over £100,000?', 'Not if your adjusted net income is over £100,000 for the tax year. Pension contributions and Gift Aid lower adjusted net income, so a salary a little above £100,000 can still qualify.'),
    ('Does my partner’s income count?', 'Both parents in the household must pass separately: each needs the minimum earnings and each must be at or under £100,000. A high-earning partner does not make up for a low-earning one.'),
    ('Can I get free childcare for my 9-month-old?', 'Yes, if you are a working family who passes the test. Since September 2025, working parents in England get 30 hours a week from the term after the child turns 9 months old. You can apply from 23 weeks.'),
    ('Is 30 hours free childcare all year round?', 'It is 30 hours a week for 38 weeks, or 1,140 hours a year. Many providers stretch it over more weeks – for example about 22 hours a week over 51 weeks.'),
    ('Do I need to reconfirm my 30 hours code?', 'Yes, every 3 months through your childcare account. If you miss it, the code becomes invalid and the funding can stop after the grace period.'),
    ('Can I get 30 hours if I am self-employed?', f'Yes. If you started less than 12 months ago you can earn less than the usual minimum. Otherwise you need the same {g(minimum(0))} over 3 months (21+), but you can use an average over the tax year if your income is uneven.'),
    ('What if I am on maternity leave?', 'Parents on maternity, paternity, adoption, shared parental, sick or annual leave usually count as working. If you are returning to work, check the term deadlines for when you can apply.'),
    ('Can the nursery charge me for the free hours?', 'They cannot charge top-up, registration or deposit fees for a funded place. They can charge for meals, nappies, trips and extra hours, but those must be optional.'),
]

art += '<h2 id="faq" style="margin-top:22px">Frequently asked questions</h2>' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + f'''
<p class="note">Sources (checked {CHK}): <a href="https://www.gov.uk/30-hours-free-childcare" rel="nofollow">GOV.UK – Free Childcare for Working Parents: check if you’re eligible</a>; <a href="https://www.gov.uk/free-childcare-if-working/when-to-apply" rel="nofollow">GOV.UK – When to apply</a>; <a href="https://www.gov.uk/free-childcare-if-working/what-youll-get" rel="nofollow">GOV.UK – What you’ll get</a>; <a href="https://www.gov.uk/free-childcare-if-working/after-applying" rel="nofollow">GOV.UK – After you’ve applied</a>; <a href="https://www.gov.uk/help-with-childcare-costs/free-childcare-and-education-for-3-to-4-year-olds" rel="nofollow">GOV.UK – Free childcare for 3 to 4 year olds</a>; <a href="https://www.gov.uk/help-with-childcare-costs/15-hours-free-childcare-early-learning-2-year-olds" rel="nofollow">GOV.UK – Early Learning for 2 year olds</a>; <a href="https://www.gov.uk/government/publications/early-education-and-childcare--2/early-education-and-childcare-valid-from-1-april-2026" rel="nofollow">Department for Education – Early education and childcare statutory guidance (from 1 April 2026)</a>; <a href="https://beststartinlife.gov.uk/childcare-early-years-education/15-and-30-hours-support/working-families/eligibility/" rel="nofollow">Best Start in Life – Eligibility for 30 hours</a>; <a href="https://www.gov.uk/free-childcare-if-working/apply-for-free-childcare-if-youre-working" rel="nofollow">GOV.UK – Apply for Free Childcare for Working Parents</a>; <a href="https://www.gov.uk/tax-free-childcare" rel="nofollow">GOV.UK – Tax-Free Childcare</a>; <a href="https://www.gov.uk/national-minimum-wage-rates" rel="nofollow">GOV.UK – National Minimum Wage and National Living Wage rates</a>; <a href="https://www.gov.uk/guidance/adjusted-net-income" rel="nofollow">GOV.UK – Adjusted net income</a>; <a href="https://www.mygov.scot/childcare-costs-help/funded-early-learning-and-childcare" rel="nofollow">mygov.scot – Funded early learning and childcare</a>; <a href="https://www.gov.wales/get-30-hours-childcare-3-and-4-year-olds" rel="nofollow">Welsh Government – 30 hours childcare for 3 and 4 year olds</a>; <a href="https://www.nidirect.gov.uk/childcare" rel="nofollow">nidirect – Childcare</a>. Examples calculated with this page’s formula. The final decision is made by HMRC’s Childcare Service; this is general information only.</p>'''

TITLE = '30 Hours Free Childcare Eligibility Checker 2026 (England)'
DESC = 'Check 30 hours free childcare from 9 months: earnings test by age (£2,643.68 at 21+ in 2026/27), the £100,000 limit, stretched hours, term deadlines.'

out = build(P, TITLE, DESC, art, FAQ, form=form, calc=calc)
add_top(out, [('By', 'Hong Life Calculators'), ('Checked', CHK), ('Sources', 'GOV.UK, Department for Education')],
        [('who', 'Who gets what, by age'), ('earnings', 'Minimum earnings test'), ('income', 'The £100,000 limit'),
         ('examples', 'Worked examples'), ('stretch', 'Term-time or stretched'), ('dates', 'Term deadlines'),
         ('reconfirm', 'Reconfirming and grace period'), ('costs', 'What nurseries can charge'),
         ('nations', 'Scotland, Wales, NI'), ('faq', 'FAQ')], views=('#stretch-table', 'en'))
print(out)
print(minimum(0), minimum(1), minimum(2), minimum(0, '27'), minimum(1, '27'), minimum(2, '27'), E2b, E4_ani)
print(stretch)
