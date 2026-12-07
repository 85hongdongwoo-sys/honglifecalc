"""UK Lifetime ISA calculator (2026-12-07). Formula = page's own calc (each year: if age+i < 50 add payment x 1.25,
then grow by return). Calc fixes: age 40-49 was blocked ('Too old to open') although existing holders can keep paying
in until 50; under-18s and 50+ gave nonsense; new optional starting balance (b0); withdrawal rows now show the 20%
charge for first homes over £450,000 (from 29 Oct 2026) next to the 25% charge. Figures checked 7 Dec 2026 on GOV.UK."""
import sys, json; sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
P = '/uk/lifetime-isa-calculator.html'
CHK = '7 December 2026'

form = '''<form class="card" id="form" onsubmit="return false"><h2>Your numbers</h2><style>.money::before{content:"£"}</style><label class="f"><span>Your age now</span><input id="a" inputmode="decimal" value="25"></label><label class="f"><span>Yearly saving (max £4,000)</span><div class="money"><input id="c" inputmode="decimal" value="4,000"></div></label><label class="f"><span>Years until you buy / withdraw</span><input id="y" inputmode="decimal" value="6"></label><label class="f"><span>Return (%/yr)</span><input id="r" inputmode="decimal" value="3.5"></label><label class="f"><span>Already in your Lifetime ISA (optional)</span><div class="money"><input id="b0" inputmode="decimal" value="0"></div></label></form>'''

calc = '''function calc(){const a=num('a'),c0=num('c'),c=Math.max(0,Math.min(4000,c0)),r=num('r')/100,y=num('y'),b0=Math.max(0,num('b0'));
 if(a<18)return big('LISA balance','Not yet','You can open a Lifetime ISA from age 18');
 let b=b0,bon=0,paid=0;for(let i=0;i<y;i++){if(a+i<50){b+=c*1.25;bon+=c*.25;paid+=c}b*=1+r}
 const g=b-b0-paid-bon,end=a+y,n=[];
 if(a>=40&&a<50)n.push('From age 40 you can only keep paying into a Lifetime ISA you opened before your 40th birthday. You can’t open a new one.');
 if(a>=50)n.push('From age 50 you can’t pay in or get the bonus. The account stays open and keeps earning interest or growth.');
 if(c0>4000)n.push('Capped at £4,000 a year, the Lifetime ISA limit.');
 if(y<1)n.push('For a first home, the first payment must be at least 12 months before you withdraw.');
 const rows=[['Your payments',gbp(paid,0)],['Government bonus (25%)',gbp(bon,0),'pos'],['Interest or growth',gbp(g,0)]];
 if(b0>0)rows.unshift(['Starting balance',gbp(b0,0)]);
 rows.push(['First home up to £450,000'+(end>=60?' or age 60+':'')+' – no charge',gbp(b,0),'t'],['First home over £450,000 (20% charge)',gbp(b*.8,0),'neg'],[(end>=60?'Other withdrawal before 60':'Any other withdrawal')+' (25% charge)',gbp(b*.75,0),'neg']);
 return big('LISA balance',gbp(b,0),'Government bonus '+gbp(bon,0)+(end>=60?' · age '+end+': free to withdraw':''))+kv(rows)+n.map(x=>'<p class="note">'+x+'</p>').join('')+'<p class="note">Simple model: each year’s payment and bonus go in at the start of the year, then grow at the return you enter. Providers actually pay the bonus monthly.</p>'}'''


def lisa(a, c, y, r, b0=0):
    c = max(0, min(4000, c)); r = r / 100; b = b0; bon = paid = 0
    i = 0
    while i < y:
        if a + i < 50: b += c * 1.25; bon += c * .25; paid += c
        b *= 1 + r; i += 1
    return b, bon, paid


g = lambda x: f"£{x:,.0f}"
EX = [('First flat, saving the maximum (this page’s defaults)', 25, 4000, 6, 3.5),
      ('Half the limit, five years', 30, 2000, 5, 3.5),
      ('£100 a month while renting', 22, 1200, 8, 3.5),
      ('Retirement pot, payments stop at 50', 35, 4000, 25, 5),
      ('Opened at 39, kept to 60', 39, 4000, 21, 4)]
ROWS = []; RES = {}
for lab, a, c, y, r in EX:
    b, bon, paid = lisa(a, c, y, r)
    RES[lab] = (b, bon, paid)
    ROWS.append([lab, str(a), g(c), str(y), f'{r:g}%', g(paid), g(bon), g(b)])
print(ROWS)
dB, dBon, dPaid = lisa(25, 4000, 6, 3.5)
# withdrawal comparisons
W = [[g(dB), g(dB), g(dB * .8), g(dB * .75)]]
print(dB, dB * .8, dB * .75, dB - dB * .75 - dBon)
r35 = RES['Retirement pot, payments stop at 50']; r39 = RES['Opened at 39, kept to 60']
r22 = RES['£100 a month while renting']; r30 = RES['Half the limit, five years']

FAQ = [
 ("How much is the Lifetime ISA bonus?",
  "The government adds <b>25%</b> to what you pay in, up to £1,000 a year. Pay in the full £4,000 and you get £1,000. Pay in £1,200 (£100 a month) and you get £300."),
 ("Can I still open a Lifetime ISA in 2026?",
  "Yes, if you are 18 or over but under 40 and live in the UK. The government plans to replace the Lifetime ISA with a First Time Buyer ISA from April 2029, but accounts opened before then can carry on under the existing rules."),
 ("What is the Lifetime ISA house price limit?",
  "The home must cost <b>£450,000 or less</b> for a charge-free withdrawal, anywhere in the UK. Budget 2026 kept the cap at £450,000. From 29 October 2026, if you buy a first home above the cap, the withdrawal charge is 20% instead of 25%."),
 ("How much do I lose if I take money out early?",
  "A withdrawal that is not for a first home, age 60 or terminal illness costs 25% of the amount taken out. Because the bonus was only 25% of your own money, the charge takes back more than the bonus: on £1,000 of savings plus a £250 bonus you get back £937.50."),
 ("Can I pay into a Lifetime ISA after 40?",
  "Yes. You must open the account before your 40th birthday, but once it is open you can keep paying in up to £4,000 a year, with the bonus, until you turn 50."),
 ("Does the Lifetime ISA count towards my £20,000 ISA allowance?",
  "Yes. The £4,000 is part of the £20,000 overall ISA allowance for 2026/27. If you put £4,000 in a Lifetime ISA you can put up to £16,000 into other ISAs that tax year."),
 ("Is the cash ISA limit being cut to £12,000?",
  "No longer. A cut to £12,000 for under-65s had been planned for April 2027, but HMRC confirmed in October 2026 that the £20,000 cash ISA limit will be kept from 6 April 2027 and the planned cut will not take effect."),
 ("Can my partner and I both use a Lifetime ISA for the same home?",
  "Yes. If you are both first-time buyers and both have a Lifetime ISA, you can each use your savings and bonus towards the same purchase, so a couple can collect up to £2,000 of bonus a year between them."),
 ("Can I use a Lifetime ISA and a Help to Buy ISA together?",
  "You can hold both, but you can only use the government bonus from one of them to buy your first home. Moving money from a Lifetime ISA into a Help to Buy ISA counts as a withdrawal and the 25% charge applies."),
 ("What happens to my Lifetime ISA when the First Time Buyer ISA starts?",
  "Nothing changes for you. The government says existing Lifetime ISAs will continue under the existing terms. You won’t be able to transfer a Lifetime ISA into the new First Time Buyer ISA, but you can use both towards the same purchase."),
]

art = '''<h2 id="examples-h">Five savers, worked through</h2>
<div id="examples">''' + table(['Saver', 'Age now', 'Pays in / year', 'Years', 'Return', 'Your payments', 'Bonus', 'Balance'], ROWS) + '''</div>
<p class="note">Computed with this calculator’s formula. Payments and bonus stop at age 50; the balance keeps growing after that.</p>
<p><b>The full-limit first-time buyer.</b> At 25, putting in £4,000 a year for six years means £24,000 of your own money and <b>£6,000</b> of bonus. With 3.5% a year the pot reaches about ''' + g(dB) + '''. That is more than a 10% deposit on a £300,000 flat before you have added anything else.</p>
<p><b>Half the limit.</b> £2,000 a year (about £167 a month) for five years gives £2,500 of bonus and about ''' + g(r30[0]) + '''. Plenty of people start here and raise the payment after a pay rise.</p>
<p><b>Small and steady.</b> £100 a month is £1,200 a year, which earns £300 of bonus each year. After eight years at 3.5% you have about ''' + g(r22[0]) + ''', of which ''' + g(r22[1]) + ''' came from the government. It also counts: you only need the account open for 12 months before buying.</p>
<p><b>The retirement saver.</b> Someone who opens at 35 can pay in for 15 years, until 50. Payments then stop, but the money stays invested. At 5% a year, by 60 the pot is about ''' + g(r35[0]) + ''', with £15,000 of it bonus. After 60, withdrawals are free of charge and, like any ISA, tax-free.</p>
<p><b>The last-minute opener.</b> Opening just before turning 40 still gives 11 years of payments. With £4,000 a year and 4% growth, the account is worth about ''' + g(r39[0]) + ''' at 60, including £11,000 of bonus.</p>

<h2 id="rules">Lifetime ISA rules for 2026/27</h2>
''' + table(['Rule', 'Figure', 'What it means for you'], [
    ['Who can open one', '18 or over but under 40', 'You must also be resident in the UK (with exceptions for the armed forces and Crown servants posted abroad, and their spouses or civil partners).'],
    ['Yearly limit', '£4,000', 'Per tax year (6 April to 5 April). Cash, stocks and shares, or a mix.'],
    ['Government bonus', '25%, up to £1,000 a year', 'Added to your account by your provider.'],
    ['Paying in', 'until age 50', 'After 50 you can’t pay in or get the bonus, but the account stays open and keeps growing.'],
    ['Overall ISA allowance', '£20,000 (2026/27)', 'Your Lifetime ISA payments count towards it.'],
    ['First home price limit', '£450,000', 'Same limit everywhere in the UK, including London.'],
    ['First home timing', '12 months after your first payment', 'You need a conveyancer or solicitor and a mortgage; the provider pays them, not you.'],
    ['Withdraw without a charge', 'first home, age 60+, terminal illness (less than 12 months to live), death', 'For any of these you keep the bonus.'],
    ['First home above £450,000', '20% charge', 'For withdrawals on or after 29 October 2026. Before that it was 25%.'],
    ['Any other withdrawal', '25% charge', 'Also applies if you move the money to another type of ISA before 60.']]) + '''

<h2 id="charge">The withdrawal charge, in pounds</h2>
<p>People often call it a “25% penalty” and assume they just lose the bonus. They lose a bit more. Take £1,000 of your own money: the bonus makes it £1,250. A 25% charge on £1,250 is £312.50, so you get back <b>£937.50</b> — £62.50 less than you paid in. GOV.UK uses the same kind of example: an £800 saving plus £200 bonus is a £1,000 pot, and withdrawing all of it leaves £750.</p>
<p>The new 20% charge for homes above £450,000 works out differently. 20% of £1,250 is £250, exactly the bonus. So if your first home ends up costing more than the cap, you now get your own money back (plus any growth, less 20% of it) instead of losing part of it.</p>
''' + table(['Using the default pot', 'First home up to £450,000', 'First home over £450,000', 'Any other reason before 60'], [
    [g(dB) + ' after 6 years', g(dB), g(dB * .8), g(dB * .75)]]) + '''
<p>One thing that trips people up: if you only need a set amount, say £120 for a bill, you must take out more to cover the charge. GOV.UK’s example is withdrawing £160, paying £40, and ending up with the £120 you needed.</p>

<h2 id="budget">What changed in Budget 2026</h2>
<p>Budget 2026, published on 28 October 2026, made three decisions that matter here.</p>
<ul><li><b>A First Time Buyer ISA replaces the Lifetime ISA for new savers from April 2029.</b> It keeps the £4,000 yearly limit and the 25% bonus, but the bonus is worked out on the final balance and paid when you buy, capped at £20,000 in total. There is no upper age limit to open one, no withdrawal charge and no retirement option. The £450,000 price cap stays.</li>
<li><b>Existing Lifetime ISAs carry on under the current rules</b>, including saving for retirement. Until the new account arrives, eligible people can still open a Lifetime ISA. You won’t be able to transfer a Lifetime ISA into a First Time Buyer ISA, although both can go towards the same purchase.</li>
<li><b>The Lifetime ISA charge for first homes above £450,000 fell from 25% to 20%</b> from 29 October 2026. It is not backdated: a withdrawal made before that date stays charged at 25%.</li></ul>
<p>The same Budget also kept the cash ISA limit at £20,000 for everyone from April 2027, dropping the planned cut to £12,000 for under-65s.</p>
<p>Should you still open one now? If you are under 40, think you will buy a first home under £450,000, and can leave the money alone for at least a year, the bonus is hard to beat. If you are in your late thirties, opening before 40 also keeps the door open to using the account as a pension top-up, which the new product won’t offer.</p>

<h2 id="how">How the calculator works</h2>
<p>For each year until you buy or withdraw:</p>
<ol><li>If you are still under 50, your yearly payment (up to £4,000) goes in, plus a 25% bonus on it.</li>
<li>The whole balance then grows by the return you enter.</li></ol>
<p>So with the defaults, year one is £4,000 + £1,000 = £5,000, which grows by 3.5% to £5,175. In year two another £5,000 goes in, and so on. The results box then shows what you would get in three cases: a first home within the cap (or after 60), a first home above the cap (20% charge), and any other withdrawal (25% charge). Add an existing balance in the last box if you already have a Lifetime ISA.</p>
<p>The model is deliberately simple. Real providers pay the bonus monthly, cash rates move, and stocks and shares can fall as well as rise. Use a lower return for a cash Lifetime ISA and a higher, less certain one for stocks and shares.</p>

<h2 id="tips">Before you buy: things that catch people out</h2>
<p>The 12-month clock starts with your first payment, not when you open the account. Opening one with a small payment now, even if you can’t save much yet, starts that clock.</p>
<p>You need a mortgage. The money goes to your conveyancer or solicitor, who must ask your provider for it in time for completion, so tell them early that you are using a Lifetime ISA. If the purchase falls through, the money (including any charge taken) must be returned to your Lifetime ISA.</p>
<p>Not every mortgage counts. GOV.UK says you can’t use the savings if the mortgage is a private one from a close relative, such as a parent or sibling.</p>
<p>Check your price range. With London prices, £450,000 rules out a lot of homes. If you are likely to buy above it, the 20% charge now means you mostly get back what you put in, but you lose the whole point of the account.</p>

<h2 id="faq" style="margin-top:22px">Common questions</h2>''' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + f'''
<p class="note">Sources (checked {CHK}): <a href="https://www.gov.uk/lifetime-isa" rel="nofollow">GOV.UK – Lifetime ISA</a>; <a href="https://www.gov.uk/lifetime-isa/who-can-open-a-lifetime-isa" rel="nofollow">GOV.UK – Who can open a Lifetime ISA</a>; <a href="https://www.gov.uk/lifetime-isa/withdrawing-money-from-your-lifetime-isa" rel="nofollow">GOV.UK – Withdrawing money</a>; <a href="https://www.gov.uk/guidance/lifetime-isa-withdrawal-charges-and-charge-free-withdrawals" rel="nofollow">HMRC – Withdrawal charges (updated 28 October 2026)</a>; <a href="https://www.gov.uk/government/publications/budget-2026-overview-of-tax-legislation-and-rates-ootlar/budget-2026-overview-of-tax-legislation-and-rates-ootlar" rel="nofollow">Budget 2026 – Overview of tax legislation and rates</a>; <a href="https://www.gov.uk/government/consultations/first-time-buyer-isa-consultation/outcome/first-time-buyer-isa-consultation-government-response" rel="nofollow">HM Treasury – First Time Buyer ISA: government response</a>; <a href="https://www.gov.uk/government/publications/tax-free-savings-newsletter-24/tax-free-savings-newsletter-24-october-2026" rel="nofollow">HMRC – Tax-free savings newsletter 24, October 2026</a>. Examples computed with this calculator’s formula. General information, not financial advice.</p>'''

TITLE = 'Lifetime ISA Calculator 2026/27 – 25% Bonus, £450,000 Limit and Charges'
DESC = 'Work out your Lifetime ISA bonus (25% on up to £4,000 a year) and balance for a first home or age 60, the new 20% charge above £450,000, and Budget 2026 changes.'
SUM = '<b>Quick answer:</b> pay in up to <b>£4,000 a year</b> and the government adds <b>25%</b> (up to £1,000). Open at 18–39, pay in until 50, and withdraw charge-free for a first home up to <b>£450,000</b> or from age 60; other withdrawals cost 25%, and from 29 October 2026 a first home above £450,000 costs 20%. A First Time Buyer ISA replaces it for new savers from April 2029.'

sp = '/home/claude/honglifecalc/build/summaries.json'
sm = json.load(open(sp, encoding='utf-8')); sm[P] = SUM
json.dump(sm, open(sp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
out = build(P, TITLE, DESC, art, FAQ, form=form, calc=calc)
add_top(out, [('By', 'Hong Life Calculators'), ('Checked', CHK), ('Sources', 'GOV.UK, HMRC, HM Treasury')],
        [('form', 'Calculator'), ('examples-h', 'Worked examples'), ('rules', 'Rules for 2026/27'), ('charge', 'The withdrawal charge'),
         ('budget', 'Budget 2026 changes'), ('how', 'How it works'), ('tips', 'Before you buy'), ('faq', 'Common questions')],
        'On this page', ('#examples', 'en'))
print(out)
