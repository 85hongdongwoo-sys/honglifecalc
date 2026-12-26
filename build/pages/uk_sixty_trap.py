"""UK 60% tax trap calculator (2026-12-08). Formula = page's own calc, fixed and extended:
allowance lost = min(income, 125,140) - 100,000, halved; extra tax = lost x band rate (40% rUK, 45% Scottish advanced);
gross contribution to get back to £100,000 = income - 100,000 (old calc capped it at £25,140 for incomes above £125,140);
tax saved = slice in the trap x 60% (67.5% Scotland) + anything above £125,140 x 45% (48% Scotland).
Added: Scotland option (new select id 'rg'; input id 'i' kept), relief-at-source split (you pay 80%, provider adds 20%,
rest via Self Assessment), salary-sacrifice NI saving (2% above UEL), and no '60%' label when income is outside the band.
Figures checked 8 Dec 2026 on GOV.UK, gov.scot / mygov.scot and HMRC rates pages."""
import sys, json; sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
P = '/uk/sixty-percent-tax-trap-calculator.html'
CHK = '8 December 2026'

form = '''<form class="card" id="form" onsubmit="return false"><h2>Your numbers</h2><label class="f"><span>Adjusted net income (2026/27)</span><div class="money"><input id="i" inputmode="decimal" value="115,000"></div><small>Total taxable income minus gross pension contributions and grossed-up Gift Aid.</small></label><label class="f"><span>Where you pay income tax</span><select id="rg"><option value="e" selected>England, Wales or Northern Ireland</option><option value="s">Scotland</option></select></label></form>'''

calc = '''function calc(){const i=Math.max(0,num('i')),sc=$('rg')&&$('rg').value==='s',hr=sc?.45:.4,top=sc?.48:.45,trap=hr*1.5,
 over=Math.max(0,Math.min(i,125140)-100000),lost=over/2,extra=lost*hr,need=Math.max(0,i-100000),above=Math.max(0,i-125140),
 save=over*trap+above*top,ras=need*.8,claim=save-need*.2,cost=need-save,pa=Math.max(0,12570-lost),n=[];
 if(i<=100000)return big('Allowance lost','£0','Below £100,000 – no trap')+kv([['Personal Allowance kept',gbp(12570,0),'t'],['Room before the trap starts',gbp(100000-i,0)]])+'<p class="note">Your adjusted net income is £100,000 or less, so you keep the full £12,570 Personal Allowance.</p>';
 const eff=i>=125140?'Allowance fully gone; top slice now taxed at '+pc(top,0):pc(trap,1).replace('.0%','%')+' ('+pc(trap+.02,1).replace('.0%','%')+' with 2% NI on salary)';
 if(i>125140)n.push('Above £125,140 the allowance is already zero. Contributions bring your income down through the '+pc(top,0)+' band first, then through the '+pc(trap,1).replace('.0%','%')+' trap.');
 n.push(sc?'Scotland: Scottish advanced rate 45% on £75,001–£125,140 and top rate 48% above (2026/27). Relief-at-source providers add 20%; the rest is claimed from HMRC.':'Uses UK rates for 2026/27: higher rate 40% up to £125,140, additional rate 45% above.');
 return big('Allowance lost',gbp(lost,0),'Extra income tax '+gbp(extra,0))+kv([['Income over £100,000',gbp(i-100000,0)],['Personal Allowance left',gbp(pa,0)],['Marginal tax rate on this slice',eff],
 ['Gross pension contribution to get back to £100,000',gbp(need,0),'t'],['Total tax it saves',gbp(save,0),'pos'],['Relief at source: you pay in',gbp(ras,0)],['…provider adds 20% basic-rate relief',gbp(need*.2,0)],['…you claim back from HMRC',gbp(claim,0)],['Real cost to you after all relief',gbp(cost,0),'t'],['Extra saving via salary sacrifice (2% NI)',gbp(need*.02,0),'pos']])+n.map(x=>'<p class="note">'+x+'</p>').join('')}'''


def paleft(i): return max(0, 12570 - max(0, min(i, 125140) - 100000) / 2)


def tax_ruk(i):
    t = max(0, i - paleft(i)); b = min(t, 37700); h = min(max(0, t - 37700), 125140 - 37700); a = max(0, t - 37700 - h)
    return b * .2 + h * .4 + a * .45


SC = [(16537 - 12570, .19), (29526 - 12570, .20), (43662 - 12570, .21), (75000 - 12570, .42), (125140, .45), (10 ** 9, .48)]


def tax_sc(i):
    t = max(0, i - paleft(i)); tax = 0; lo = 0
    for hi, r in SC:
        if t > lo: tax += (min(t, hi) - lo) * r
        lo = hi
    return tax


def ni(e): return max(0, min(e, 50270) - 12570) * .08 + max(0, e - 50270) * .02


def trapcalc(i, sc=False):
    hr = .45 if sc else .4; top = .48 if sc else .45; trap = hr * 1.5
    over = max(0, min(i, 125140) - 100000); lost = over / 2; need = max(0, i - 100000); above = max(0, i - 125140)
    save = over * trap + above * top
    return dict(lost=lost, extra=lost * hr, need=need, save=save, ras=need * .8, claim=save - need * .2, cost=need - save, pa=12570 - lost)


def g(x): return ('−' if x < 0 else '') + f'£{abs(x):,.0f}'


# sanity: the saving equals the real tax difference
for inc in (105000, 115000, 125140, 140000):
    assert abs((tax_ruk(inc) - tax_ruk(100000)) - trapcalc(inc)['save']) < 0.6, inc
    assert abs((tax_sc(inc) - tax_sc(100000)) - trapcalc(inc, True)['save']) < 0.6, inc

INC = [100000, 105000, 110000, 115000, 120000, 125140, 130000, 150000]
rows = []
for inc in INC:
    r = trapcalc(inc)
    rows.append([g(inc), g(r['pa']), g(r['extra']), g(r['need']), g(r['save']), g(r['cost'])])
EXT = table(['Adjusted net income', 'Allowance left', 'Extra tax from lost allowance', 'Gross contribution to reach £100k', 'Tax saved', 'Real cost after relief'], rows)

TK = []
for inc in (99000, 100000, 105000, 110000, 115000, 120000, 125140):
    t = tax_ruk(inc); n_ = ni(inc)
    TK.append([g(inc), g(t), g(n_), g(inc - t - n_)])
TKT = table(['Salary', 'Income tax', 'Employee NI', 'Take-home'], TK)

SCR = []
for inc in (105000, 115000, 125140, 140000):
    a = trapcalc(inc); b = trapcalc(inc, True)
    SCR.append([g(inc), g(a['extra']), g(b['extra']), g(a['save']), g(b['save'])])
SCT = table(['Income', 'Extra tax (rUK)', 'Extra tax (Scotland)', 'Saving to £100k (rUK)', 'Saving to £100k (Scotland)'], SCR)

e115 = trapcalc(115000); e110 = trapcalc(110000); e140 = trapcalc(140000); s115 = trapcalc(115000, True)
t100, t110 = tax_ruk(100000), tax_ruk(110000); n100, n110 = ni(100000), ni(110000)
kept = (110000 - t110 - n110) - (100000 - t100 - n100)
CB1 = round(27.05 * 52, 2); CB2 = round(17.90 * 52, 2)
SUM = ('<b>Quick answer:</b> in 2026/27 you lose £1 of the £12,570 Personal Allowance for every £2 of adjusted net income over '
       '<b>£100,000</b>, so it is gone at <b>£125,140</b>. That makes the tax on income in that gap <b>60%</b> (62% with National Insurance), '
       'or 67.5% in Scotland. On £115,000, paying £15,000 gross into a pension saves £9,000 of tax and costs you £6,000.')

art = f'''<h2 id="how">How the trap works, in pounds</h2>
<p>Take someone on a salary of £110,000. Their boss offers another £1,000. Most people assume the higher-rate 40% applies and they’ll keep £600 of it before National Insurance. They won’t. They’ll keep about £380.</p>
<p>The reason is the Personal Allowance, the slice of income you get tax-free. For 2026/27 it is <b>£12,570</b>. Once your adjusted net income goes over £100,000, HMRC takes £1 of that allowance away for every £2 you earn above the line. The £1,000 pay rise therefore costs you £500 of allowance, and that £500 now gets taxed at 40% too.</p>
<p>So on the extra £1,000 you pay £400 in ordinary higher-rate tax, plus £200 because £500 of allowance vanished. That’s £600, a <b>60%</b> rate. Add the 2% employee National Insurance that applies above £50,270 and it is 62%. None of this is a separate tax with its own name; it is simply the allowance being tapered away.</p>
<p>The taper finishes when the allowance hits zero. £12,570 × 2 = £25,140, so it runs out at <b>£125,140</b>. Above that point the 45% additional rate starts, which is actually lower than the 60% you paid on the way up. Odd, but that’s how the rules fit together.</p>

<h2 id="ex">What the calculator shows at common incomes</h2>
<p>The table uses the same formula as the calculator above, for someone in England, Wales or Northern Ireland. “Gross contribution” is what you would need to pay into a pension (including the basic-rate top-up) to bring adjusted net income back to £100,000. “Real cost” is that contribution minus all the income tax it saves.</p>
<div id="examples">{EXT}</div>
<p>Two things jump out. Between £100,000 and £125,140, every pound you put in a pension only costs you 40p. And at £150,000 it still makes sense to fill the gap: the first £24,860 of contribution comes off at 45%, the next £25,140 at 60%, so the whole £50,000 costs {g(trapcalc(150000)['cost'])}.</p>

<h2 id="takehome">Take-home pay either side of £100,000</h2>
<p>Here is plain salary, with nothing paid into a pension, taxed at 2026/27 rates. Watch how little the take-home column moves between £100,000 and £125,140.</p>
{TKT}
<p>Going from £100,000 to £110,000 adds {g(10000)} to your payslip on paper and about <b>{g(kept)}</b> to your bank account. Before you push for a promotion or a bonus that lands in this band, it is worth knowing that number.</p>

<h2 id="ani">Adjusted net income: the figure that actually counts</h2>
<p>The trap is not measured on your salary. It is measured on “adjusted net income”, and getting this right is half the battle. GOV.UK sets out the steps like this:</p>
<ol><li>Add up all your taxable income: salary and benefits in kind, self-employed profits, rental profit, savings interest, dividends, taxable pensions.</li>
<li>Take off pension contributions paid gross, the kind where no tax relief was given at source, and any trading losses.</li>
<li>Take off Gift Aid donations grossed up: £1.25 for every £1 you gave.</li>
<li>Take off relief-at-source pension contributions grossed up the same way: £1.25 for every £1 you paid.</li></ol>
<p>Contributions taken from your pay before tax (a “net pay” workplace scheme) or through salary sacrifice don’t appear in step 2 at all, because they never show up as taxable pay on your P60 in the first place.</p>
<p>A quick illustration. Salary £108,000, bank interest £2,000, and you paid £4,000 of your own money into a SIPP. The provider adds £1,000 of basic-rate relief, so your gross contribution is £5,000. Adjusted net income is £110,000 − £5,000 = £105,000. You have lost £2,500 of allowance rather than £5,000.</p>
<p>People often forget savings interest and dividends. With rates where they are, a decent cash pot can push someone on £99,000 of salary over the line without them noticing.</p>

<h2 id="pension">Getting out with a pension contribution</h2>
<p>The standard way out is to make your income smaller in HMRC’s eyes. A pension contribution does that, and in this band it gets the full 60% relief. How you get that relief depends on the type of scheme.</p>
<h3>Relief at source (most SIPPs and many workplace schemes)</h3>
<p>You pay in 80% and the provider claims 20% basic-rate relief from HMRC and adds it to your pot. The rest you claim yourself. Take <b>£115,000</b>. To get back to £100,000 you need a gross contribution of £15,000. You pay in {g(e115['ras'])}, the provider tops it up by £3,000, and you claim the remaining {g(e115['claim'])} through your Self Assessment return or HMRC’s online claim. End result: £15,000 in your pension for {g(e115['cost'])} of your money.</p>
<p>That last step is the one people miss. If you don’t file a return or claim, the higher-rate relief and the restored allowance just sit there unclaimed. HMRC says that if you already do Self Assessment you must claim through the return.</p>
<h3>Salary sacrifice</h3>
<p>You agree to a lower salary and your employer pays the difference into your pension. Your pay never reaches £100,000 in the first place, so there is nothing to claim back. You also skip the 2% employee National Insurance on the sacrificed amount, which is another {g(15000 * .02)} on a £15,000 sacrifice. Some employers also pass on part of their own National Insurance saving, but that is up to them.</p>
<p>A change is coming. From April 2029 only £2,000 a year of salary-sacrificed pension contributions will be free of National Insurance. Income tax relief is not affected by that change, so salary sacrifice still gets you out of the trap; it just won’t save as much NI on big sacrifices.</p>
<h3>Limits to watch</h3>
<p>The annual allowance for 2026/27 is <b>£60,000</b> of total contributions (yours plus your employer’s), and you can carry forward unused allowance from the previous three tax years if you were in a registered scheme. Relief is also capped at 100% of your earnings. Very high earners face a tapered annual allowance once threshold income is over £200,000 and adjusted income over £260,000, but that won’t bite for most people reading this page.</p>

<h2 id="giftaid">Gift Aid does the same job</h2>
<p>Charity donations with Gift Aid cut adjusted net income by the grossed-up amount. Give £800 and the charity claims £200, so £1,000 comes off your income. If that £1,000 sits inside the trap, you save £600 of tax in total: the charity gets £200 of it, and you reclaim £400 on your tax return. Net cost of putting £1,000 into a charity’s hands: £600.</p>
<p>It only makes sense if you were going to give anyway. Donations that only exist to dodge the trap are just money leaving your account.</p>

<h2 id="scotland">Scotland is harsher</h2>
<p>Scottish taxpayers lose the allowance on exactly the same £100,000 to £125,140 range, because the allowance itself is set UK-wide. But the band that covers this income in Scotland is the advanced rate of <b>45%</b> (on £75,001 to £125,140 for 2026/27), not 40%. So the trap rate is 45% + half of 45% = <b>67.5%</b>, or 69.5% once you add 2% NI. Above £125,140 the Scottish top rate is 48%.</p>
{SCT}
<p>The upside is that pension relief in this band is worth more too. A Scottish taxpayer on £115,000 who pays £15,000 gross into a pension saves {g(s115['save'])} of income tax, so the contribution costs {g(s115['cost'])}. Relief-at-source providers still add only 20%; the rest is claimed from HMRC. Pick “Scotland” in the calculator to see your own figures.</p>

<h2 id="childcare">The bigger cliff for parents: childcare and Child Benefit</h2>
<p>For parents the 60% rate is often the smaller problem. Two childcare schemes have a hard cut-off at £100,000 adjusted net income, and £1 over means you lose the lot.</p>
<p>Tax-Free Childcare tops up £2 for every £8 you pay into a childcare account, up to <b>£2,000</b> a year per child (£4,000 for a disabled child). You can’t claim if you or your partner expect adjusted net income over £100,000 this tax year. In England, the working-parent free childcare of 30 hours a week, 38 weeks a year, for children aged 9 months to 4 years has the same £100,000 test. Each parent also needs to expect to earn at least £2,643.68 over the next three months if they are 21 or over.</p>
<p>Put the two together and a family with two young children in nursery can lose well into five figures a year for crossing the line by a few pounds. A pension contribution that keeps adjusted net income at £100,000 keeps both schemes.</p>
<p>Child Benefit is clawed back much earlier. The High Income Child Benefit Charge starts at <b>£60,000</b> and takes 1% of the benefit for every £200 above that, so at £80,000 it is all repaid. For 2026/27 Child Benefit is £27.05 a week for the eldest child and £17.90 for each other child, about {g(CB1)} and {g(CB2)} a year. Anyone in the 60% band is already past £80,000, so they keep nothing of it unless they opt out or bring income down a long way.</p>

<h2 id="bonus">Bonuses, pay rises and one-off income</h2>
<p>The trap works on the whole tax year, 6 April to 5 April. A bonus in March counts the same as one in May. That gives you a little room: if you know a bonus will tip you over £100,000, you can ask to sacrifice it into your pension (many employers offer “bonus sacrifice”) or make a personal contribution before 5 April.</p>
<p>PAYE doesn’t always handle this well. Your tax code assumes a full allowance until HMRC knows otherwise, so a big bonus can leave you with a tax bill later, often collected through next year’s tax code or your Self Assessment. If your income is close to £100,000, check your tax code on the HMRC app after a pay change.</p>
<p>Selling a buy-to-let or shares is different. Capital gains are not part of adjusted net income, so a large gain doesn’t on its own cost you the allowance. Dividends and interest do count.</p>

<h2 id="rates">2026/27 figures used on this page</h2>
{table(['Item', '2026/27'], [
    ['Personal Allowance', '£12,570, reduced by £1 for every £2 of adjusted net income over £100,000'],
    ['Allowance fully gone at', '£125,140'],
    ['rUK bands', 'Basic 20% to £50,270, higher 40% to £125,140, additional 45% above'],
    ['Scottish bands', '19% / 20% / 21% / 42% (from £43,663) / 45% advanced (£75,001–£125,140) / 48% top'],
    ['Employee NI (Class 1)', '8% between £242 and £967 a week, 2% above £967 a week'],
    ['Pension annual allowance', '£60,000; carry forward from 3 previous years'],
    ['Tax-Free Childcare / 30 hours limit', 'Adjusted net income over £100,000 (you or your partner)'],
    ['High Income Child Benefit Charge', 'From £60,000; all of it repaid at £80,000'],
    ['Threshold freeze', 'Personal Allowance and basic rate limit held until 5 April 2031']])}

<h2 id="mistakes">Mistakes we see a lot</h2>
<p>Using gross salary instead of adjusted net income. If you already pay 5% into a salary-sacrifice pension, your £105,000 job may already be under the line.</p>
<p>Forgetting to claim. Relief-at-source contributions only fix the trap once HMRC knows about them, which means a tax return or a claim.</p>
<p>Adding the pension contribution twice. Gross it up once (£1.25 per £1 paid), then take it off income. Don’t also take off the £3,000 top-up separately.</p>
<p>Going beyond £100,000 of reduction. Once you are back at £100,000, the next pound of contribution only gets 40% relief. That can still be a good deal, but the 60% bonus is over.</p>
<p>Ignoring cash flow. Money in a pension is locked away until you reach the minimum pension age, which suits some people better than others. If you need that money for a house deposit in two years, the maths on this page is only half the picture.</p>
'''

FAQ = [
    ('What is the 60% tax trap?', 'On adjusted net income between £100,000 and £125,140 you lose £1 of the £12,570 Personal Allowance for every £2 earned. Each extra £1 costs 40p of higher-rate tax plus 20p on the lost allowance, so 60p.'),
    ('At what income do you lose your Personal Allowance completely?', f'At £125,140 of adjusted net income in 2026/27. £25,140 over £100,000 halves to £12,570, which is the whole allowance.'),
    ('How much do I take home from a £10,000 pay rise above £100,000?', f'As salary in England, about {g(kept)}. You pay £6,000 of income tax and £200 of employee National Insurance on it.'),
    ('How much should I pay into my pension to avoid the 60% tax trap?', f'A gross amount equal to your adjusted net income over £100,000. On £115,000 that is £15,000 gross: you pay {g(e115["ras"])} into a relief-at-source pension, the provider adds £3,000 and you claim {g(e115["claim"])} back from HMRC.'),
    ('Does salary sacrifice avoid the 60% tax trap?', 'Yes. Sacrificed pay never becomes taxable income, so it lowers adjusted net income directly and also saves 2% employee NI. From April 2029 only £2,000 a year of sacrifice will be NI-free.'),
    ('Is the 60% tax trap different in Scotland?', 'Yes. The allowance is lost over the same range, but Scottish income in that range is taxed at the 45% advanced rate, so the effective rate is 67.5% (69.5% with NI).'),
    ('Do I lose Tax-Free Childcare and 30 free hours at £100,000?', 'Yes. You can’t get either if you or your partner expect adjusted net income over £100,000 in the tax year. Tax-Free Childcare is worth up to £2,000 a year per child.'),
    ('Does Gift Aid reduce adjusted net income?', 'Yes, by the grossed-up amount. An £800 donation counts as £1,000. You claim the higher-rate part back on your tax return.'),
    ('Is the £100,000 threshold based on salary or total income?', 'Total taxable income, including bonuses, rental profit, interest and dividends, minus gross pension contributions and grossed-up Gift Aid. Capital gains don’t count.'),
    ('Is the 60% tax trap going away?', 'Not soon. The Personal Allowance and basic rate limit are frozen until 5 April 2031, so more people drift into the band as pay rises.'),
]

art += '<h2 id="faq" style="margin-top:22px">Common questions</h2>' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + f'''
<p class="note">Sources (checked {CHK}): <a href="https://www.gov.uk/income-tax-rates" rel="nofollow">GOV.UK – Income Tax rates and Personal Allowances</a>; <a href="https://www.gov.uk/adjusted-net-income" rel="nofollow">GOV.UK – Adjusted net income</a>; <a href="https://www.mygov.scot/scottish-income-tax/current-income-tax-rates" rel="nofollow">mygov.scot – Scottish Income Tax 2026 to 2027</a>; <a href="https://www.gov.scot/publications/scottish-income-tax-rates-and-bands/pages/2026-to-2027/" rel="nofollow">gov.scot – Scottish Income Tax rates and bands</a>; <a href="https://www.gov.uk/government/publications/budget-2025-overview-of-tax-legislation-and-rates-ootlar/annex-a-rates-and-allowances" rel="nofollow">HM Treasury – Budget 2025 rates and allowances (NI)</a>; <a href="https://www.gov.uk/government/publications/maintaining-income-tax-and-equivalent-national-insurance-contributions-thresholds-until-5-april-2031" rel="nofollow">HMRC – Thresholds held until 5 April 2031</a>; <a href="https://gov.uk/tax-on-your-private-pension/pension-tax-relief" rel="nofollow">GOV.UK – Pension tax relief</a>; <a href="https://www.gov.uk/guidance/claim-tax-relief-on-your-private-pension-payments" rel="nofollow">GOV.UK – Claim pension tax relief</a>; <a href="https://www.gov.uk/government/publications/rates-and-allowances-pension-schemes/pension-schemes-rates" rel="nofollow">HMRC – Pension schemes rates</a>; <a href="https://gov.uk/guidance/check-if-you-have-unused-annual-allowances-on-your-pension-savings" rel="nofollow">GOV.UK – Carry forward</a>; <a href="https://www.gov.uk/government/publications/changes-to-salary-sacrifice-for-pensions-from-april-2029" rel="nofollow">HMRC – Salary sacrifice from April 2029</a>; <a href="https://www.gov.uk/donating-to-charity/gift-aid" rel="nofollow">GOV.UK – Gift Aid</a>; <a href="https://www.gov.uk/tax-free-childcare/check-if-youre-eligible" rel="nofollow">GOV.UK – Tax-Free Childcare eligibility</a>; <a href="https://www.gov.uk/check-eligible-free-childcare-if-youre-working" rel="nofollow">GOV.UK – Free childcare if you’re working</a>; <a href="https://www.gov.uk/child-benefit-tax-charge/what-it-is" rel="nofollow">GOV.UK – High Income Child Benefit Charge</a>; <a href="https://www.gov.uk/government/publications/rates-and-allowances-tax-credits-child-benefit-and-guardians-allowance/tax-credits-child-benefit-and-guardians-allowance" rel="nofollow">HMRC – Child Benefit rates</a>. Examples computed with this calculator’s formula and 2026/27 rates; all income treated as salary unless stated. General information, not tax advice.</p>'''

TITLE = '60% Tax Trap Calculator 2026/27 – £100,000 to £125,140 & Pension Fix'
DESC = 'See how much Personal Allowance you lose over £100,000, the 60% (67.5% Scotland) rate, and the pension contribution that gets you back under, with 2026/27 figures.'

if __name__ == '__main__':
    sp = '/home/claude/honglifecalc/build/summaries.json'
    sm = json.load(open(sp, encoding='utf-8')); sm[P] = SUM
    json.dump(sm, open(sp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    out = build(P, TITLE, DESC, art, FAQ, form=form, calc=calc)
    add_top(out, [('By', 'Hong Life Calculators'), ('Checked', CHK), ('Sources', 'GOV.UK, HMRC, gov.scot')],
            [('form', 'Calculator'), ('how', 'How the trap works'), ('ex', 'Examples at common incomes'), ('takehome', 'Take-home either side of £100k'),
             ('ani', 'Adjusted net income'), ('pension', 'Pension contributions'), ('giftaid', 'Gift Aid'), ('scotland', 'Scotland (67.5%)'),
             ('childcare', 'Childcare and Child Benefit'), ('bonus', 'Bonuses and one-off income'), ('rates', '2026/27 figures'),
             ('mistakes', 'Common mistakes'), ('faq', 'Common questions')],
            'On this page', ('#examples', 'en'))
    print(out)
