"""US auto loan calculator (2026-12-08). Formula = page's own calc: taxable price = price - trade-in credit, out-the-door = price +
tax + fees, amount financed = out-the-door - trade-in - down payment, payment = standard amortization (L*i*(1+i)^n/((1+i)^n-1)).
Calc fixes: a negative trade-in (owing more than the car is worth) used to RAISE the sales tax (price - (-x)); now the trade-in credit
is 0..price and negative equity is only added to the loan. New select "tc" for states without a trade-in tax credit (California, checked
on CDTFA) replaces the unverified "CA, MI partly" note. Negative APR clamped, empty term message, first-12-months interest row
(useful for the 2025-2028 car loan interest deduction). Default APR 6.9 -> 7.5 (Fed G.19, 60-month new car at banks, Q3 2026 7.54%).
Figures checked 8 Dec 2026: Federal Reserve G.19 (released 7 Dec 2026), IRS newsroom + IRB 2026-39 (sec. 163(h)(4)), CDTFA, CFPB."""
import sys, json; sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
P = '/us/auto-loan-calculator.html'
CHK = 'December 8, 2026'

form = '''<form class="card" id="form" onsubmit="return false"><h2>Your numbers</h2><style>.money::before{content:"$"}</style><label class="f"><span>Vehicle price</span><div class="money"><input id="p" inputmode="decimal" value="35,000"></div></label><label class="f"><span>Sales tax (%)</span><input id="tx" inputmode="decimal" value="7"></label><label class="f"><span>Does your state tax the price after the trade-in?</span><select id="tc"><option value="credit" selected>Yes – tax the price minus the trade-in (most states)</option><option value="full">No – tax the full price (e.g. California)</option></select></label><label class="f"><span>Fees (title, registration, doc)</span><div class="money"><input id="fee" inputmode="decimal" value="800"></div></label><label class="f"><span>Trade-in value (minus any loan you still owe on it)</span><div class="money"><input id="tr" inputmode="decimal" value="5,000"></div></label><label class="f"><span>Down payment</span><div class="money"><input id="dn" inputmode="decimal" value="3,000"></div></label><label class="f"><span>APR (%)</span><input id="r" inputmode="decimal" value="7.5"></label><label class="f"><span>Term (months)</span><input id="n" inputmode="decimal" value="60"></label></form>'''

calc = r'''function calc(){const p=Math.max(0,num('p')),tx=Math.max(0,num('tx'))/100,fee=Math.max(0,num('fee')),tr=num('tr'),dn=Math.max(0,num('dn')),full=$('tc')&&$('tc').value==='full';
 const credit=full?0:Math.max(0,Math.min(tr,p)),taxb=p-credit,otd=p+taxb*tx+fee,L=Math.max(0,otd-tr-dn),i=Math.max(0,num('r'))/1200,n=Math.round(num('n'));
 if(n<=0)return big('Monthly payment',usd(0),'Enter a loan term in months');
 if(L<=0)return big('Monthly payment',usd(0),'Nothing left to finance')+kv([['Out-the-door price',usd(otd,0)]]);
 const pay=i?L*i*Math.pow(1+i,n)/(Math.pow(1+i,n)-1):L/n;let b=L,y1=0;for(let k=0;k<Math.min(12,n);k++){const it=b*i;y1+=it;b=b+it-pay}
 const nt=[];if(tr<0)nt.push('You owe more on your trade-in than it is worth. The extra '+usd(-tr,0)+' is added to the new loan and is not taken off the taxable price.');
 if(full&&tr>0)nt.push('No trade-in credit: sales tax is charged on the full '+usd(p,0)+'.');
 if(n>72)nt.push('Terms over 72 months keep the payment low but you pay interest for longer and can owe more than the car is worth for years.');
 return big('Monthly payment',usd2(pay),'Total interest '+usd(pay*n-L,0))+kv([['Sales tax'+(full?'':' (after trade-in credit)'),usd(taxb*tx,0)],['Out-the-door price',usd(otd,0)],['Loan amount',usd(L,0),'t'],['Total of payments',usd(pay*n,0)],['Total interest',usd(pay*n-L,0)],['Interest in the first 12 months',usd(y1,0)]])+nt.map(x=>'<p class="note">'+x+'</p>').join('')}'''


def pay(L, apr, n):
    i = apr / 1200
    return L * i * (1 + i) ** n / ((1 + i) ** n - 1) if i else L / n


def y1(L, apr, n):
    i = apr / 1200; p = pay(L, apr, n); b = L; t = 0
    for _ in range(min(12, n)):
        it = b * i; t += it; b = b + it - p
    return t


def full(p, tx, fee, tr, dn, r, n, nocredit=False):
    credit = 0 if nocredit else max(0, min(tr, p)); taxb = p - credit
    otd = p + taxb * tx / 100 + fee; L = max(0, otd - tr - dn); P = pay(L, r, n)
    return dict(tax=taxb * tx / 100, otd=otd, L=L, pay=P, tot=P * n, int=P * n - L, y1=y1(L, r, n))


def d0(x): return f'${x:,.0f}'
def d2(x): return f'${x:,.2f}'


D = full(35000, 7, 800, 5000, 3000, 7.5, 60)
DC = full(35000, 7, 800, 5000, 3000, 7.5, 60, True)
DN = full(35000, 7, 800, -4000, 3000, 7.5, 60)

TERM = table(['Amount financed', 'Term', 'Monthly payment', 'Total interest'],
             [[d0(L), f'{n} months', d2(pay(L, 7.5, n)), d0(pay(L, 7.5, n) * n - L)] for L in (20000, 30000, 40000) for n in (36, 48, 60, 72, 84)])

APR = table(['APR', 'Monthly payment', 'Total interest over 60 months'],
            [[f'{r:g}%', d2(pay(30000, r, 60)), d0(pay(30000, r, 60) * 60 - 30000)] for r in (0, 3.9, 5.9, 7.5, 9.9, 12.9, 15.9)])

FED = table(['Measure (Federal Reserve G.19)', '2024', '2025', 'Q1 2026', 'Q2 2026', 'Q3 2026'], [
    ['New car loan, 60 months, commercial banks', '8.16%', '7.65%', '7.53%', '7.14%', '7.54%'],
    ['New car loan, 72 months, commercial banks', '8.29%', '7.80%', '7.53%', '6.97%', '7.17%'],
    ['New car loan, finance companies', '6.2%', '6.4%', '6.2%', '6.2%', '6.4%'],
    ['Average term at finance companies', '66 months', '66 months', '67 months', '67 months', '67 months'],
    ['Average amount financed at finance companies', '$39,386', '$40,582', '$41,727', '$41,814', '$42,734']])


def ded(magi, joint=False):
    thr = 200000 if joint else 100000
    over = max(0, magi - thr); steps = -(-over // 1000)
    return max(0, 10000 - 200 * steps)


PH = table(['Modified AGI (single)', 'Modified AGI (married filing jointly)', 'Most interest you can deduct'],
           [[d0(a), d0(a + 100000), d0(ded(a))] for a in (100000, 110000, 120000, 130000, 140000, 145000, 150000)])

save22 = D['y1'] * 0.22
save12 = D['y1'] * 0.12

art = f'''<h2 id="how">How the payment is worked out</h2>
<p>A car loan payment depends on four things: how much you borrow, the APR, the number of months, and nothing else. Everything the dealer adds or subtracts before that — tax, fees, your trade-in, cash down — only changes the first number, the amount financed.</p>
<p>Take the numbers already in the calculator. The car costs $35,000. You trade in a car worth $5,000, so in most states sales tax is charged on $30,000, not $35,000. At 7% that’s <b>{d0(D['tax'])}</b>. Add $800 of title, registration and doc fees and the out-the-door price is {d0(D['otd'])}. Take off the $5,000 trade-in and $3,000 down and you’re borrowing <b>{d0(D['L'])}</b>.</p>
<p>Spread over 60 months at 7.5% APR, that comes to <b>{d2(D['pay'])} a month</b>. You pay {d0(D['tot'])} in total, so the loan costs you {d0(D['int'])} in interest. About a third of that, {d0(D['y1'])}, is paid in the first year, because interest is charged on the balance and the balance is biggest at the start.</p>
<p>The maths behind it is the standard amortization formula every lender uses:</p>
<p style="text-align:center"><b>Payment = L × i × (1 + i)<sup>n</sup> ÷ [(1 + i)<sup>n</sup> − 1]</b></p>
<p>L is the amount financed, i is the APR divided by 12 (as a decimal, so 7.5% becomes 0.00625), and n is the number of months. At 0% APR the formula breaks down, so the calculator simply divides the loan by the months.</p>

<h2 id="rates">What car loan rates look like right now</h2>
<p>The Federal Reserve publishes average new-car loan rates every month in its G.19 consumer credit release. The latest one came out on December 7, 2026. These are averages across all borrowers, so someone with a 780 credit score will usually do better, and someone rebuilding credit will often pay far more.</p>
{FED}
<p>Two things stand out. Bank rates on a 60-month new-car loan have hovered around 7% to 7.5% all through 2026. And the typical loan keeps getting bigger: finance companies lent an average of $42,734 per new car in the third quarter, over a term of 67 months. That’s more than five and a half years of payments.</p>
<p>Finance companies here mostly means the lending arms of carmakers. Their average looks lower partly because of promotional rates (the 0% or 1.9% deals on certain models), which usually require top-tier credit and are often offered instead of a cash rebate, not on top of it. If a dealer offers you “0% or $3,000 off”, run both through the calculator: the rebate with a bank loan sometimes wins.</p>

<h2 id="ex">Monthly payments by loan amount and term</h2>
<p>This table uses 7.5% APR, close to the Fed’s latest 60-month bank average. Every line comes from the formula above, so it will match what the calculator shows if you enter the same loan amount with zero tax, fees, trade-in and down payment.</p>
<div id="examples">{TERM}</div>
<p>Look at the $30,000 rows. Going from 60 to 84 months drops the payment by about $141 a month. That feels like a lot. But you pay roughly {d0(pay(30000, 7.5, 84) * 84 - pay(30000, 7.5, 60) * 60)} more in interest, and you’re still making payments two years after the 60-month borrower has finished. The longest terms are also where people end up “upside down”, owing more than the car is worth, because cars lose value fastest in the first few years.</p>

<h2 id="apr">What a few points of APR cost you</h2>
<p>Credit score matters more than almost anything else you can control. Here’s the same $30,000 borrowed for 60 months at different rates. These are what-if rates for comparison, not quotes.</p>
{APR}
<p>The gap between 5.9% and 12.9% is about $102 a month, or over $6,100 across the loan. If your score is close to a cut-off, a few months of paying cards down before you shop can be worth real money. So can a credit union: they often price car loans below banks, and getting a pre-approval before you walk into the dealership gives you a number to beat.</p>

<h2 id="tax">Sales tax, trade-ins and the out-the-door price</h2>
<p>Sales tax on a car is set by your state and often your county or city too, so use the combined rate where you’ll register the car. The calculator asks one extra question because states treat trade-ins differently.</p>
<p>In most states the trade-in is subtracted before tax is worked out. With the default numbers that saves {d0(DC['tax'] - D['tax'])} of tax compared with paying tax on the full price. California is the best-known exception: the California Department of Tax and Fee Administration tells dealers they “cannot deduct the allowance for the trade-in”, so tax is due on the full selling price. Switch the calculator to “tax the full price” and the payment on the default car rises from {d2(D['pay'])} to {d2(DC['pay'])}. Rules in other states vary, and some cap the credit, so check your state’s revenue or motor vehicle department before you rely on it.</p>
<p>Fees are the other surprise. Title and registration fees are set by the state and aren’t negotiable. Documentation fees are set by the dealer, vary hugely, and in some states (California is one) are themselves subject to sales tax. The calculator adds fees without tax, so if your state taxes the doc fee, add that small amount to the fee box.</p>
<h3>If you owe more than your trade-in is worth</h3>
<p>This is called negative equity, and it’s common when the old loan was long. Enter the trade-in as its value minus what you still owe. If the car is worth $11,000 and you owe $15,000, enter −4,000. The calculator then adds the $4,000 to the new loan but still charges tax on the full $35,000, since there’s no trade-in value left to credit. With the default numbers you’d borrow <b>{d0(DN['L'])}</b> and pay {d2(DN['pay'])} a month instead of {d2(D['pay'])}. (Earlier versions of this page wrongly added tax on the negative amount; that is fixed.)</p>
<p>Rolling old debt into a new loan is how people end up upside down twice in a row. If you can, wait until the old loan is paid down, or put extra cash down to cover the gap.</p>

<h2 id="deduction">The car loan interest deduction (2025–2028)</h2>
<p>For tax years 2025 through 2028 you may be able to deduct up to <b>$10,000</b> a year of interest on a car loan, whether or not you itemize. The IRS calls it the deduction for qualified passenger vehicle loan interest, and it goes on the new Schedule 1-A (Part IV) of Form 1040.</p>
<p>The conditions are strict, and the most important one catches a lot of people out: the car must be new to you and must have had its final assembly in the United States. Specifically, the IRS says the loan must have been taken out after December 31, 2024, be secured by a lien on the vehicle, and be for a car, minivan, van, SUV, pickup or motorcycle under 14,000 pounds that you use for personal driving. Used cars don’t qualify, leases don’t qualify, and you have to put the vehicle identification number (VIN) on your return. The window sticker or the VIN’s plant code tells you where the car was assembled. Interest on a qualifying loan that you later refinance can still count.</p>
<p>The deduction shrinks once modified adjusted gross income passes <b>$100,000</b> ($200,000 for a joint return). For every $1,000, or part of $1,000, above that line, the $10,000 cap drops by $200.</p>
{PH}
<p>For most buyers the cap doesn’t bite, because a typical loan doesn’t generate $10,000 of interest in a year. The default loan here charges about {d0(D['y1'])} of interest in its first 12 months; the calculator shows that figure on the last line. In the 22% bracket, deducting it would cut your federal tax by roughly {d0(save22)}; in the 12% bracket, about {d0(save12)}. That’s a nice bonus but not a reason to choose a longer, more expensive loan. Your lender is required to send you a statement of interest paid.</p>

<h2 id="term">60, 72 or 84 months?</h2>
<p>If you can afford the 48- or 60-month payment, take it. The Consumer Financial Protection Bureau puts it plainly: many people think about a loan in terms of the monthly payment, but the total cost is what matters, and a longer loan usually means more interest.</p>
<p>A rough rule a lot of people use is to keep the term no longer than you plan to keep the car, and to put enough down that you’re not upside down on day one. A 72-month loan on a car you’ll trade in after four years almost guarantees negative equity at trade-in time.</p>
<p>There are cases where a longer term is reasonable: a promotional 0% rate that only comes with 72 months, or a loan with no prepayment penalty that you plan to pay off early. Paying an extra $100 a month on the default loan finishes it in 50 months instead of 60. Just ask the lender whether extra payments go straight to principal.</p>

<h2 id="tips">What you can negotiate, and what you can’t</h2>
<p>The CFPB lists several things you can push on: the interest rate (bring a pre-approval from a bank or credit union), the loan term, any prepayment penalty, the value of your trade-in, and add-ons such as extended warranties, GAP insurance and credit insurance, which are optional and whose price is negotiable. What you can’t negotiate are taxes, title and registration fees set by your state and local government.</p>
<p>The trap to watch for is negotiating the monthly payment instead of the price. A dealer can hit almost any payment you name by stretching the term or packing add-ons into the loan. Settle the car’s price first, then the trade-in, then the financing, and look at the APR and total of payments on the contract — the federal Truth in Lending disclosure on your paperwork shows both.</p>
<h3>Quick checklist before you sign</h3>
<ul><li>The amount financed on the contract matches price + tax + fees − trade-in − down payment (use the calculator to check).</li>
<li>The APR is the one you agreed to, not a higher “buy rate” the dealer marked up.</li>
<li>No add-on you didn’t ask for has slipped into the amount financed.</li>
<li>You know whether there’s a prepayment penalty.</li></ul>
'''

FAQ = [
    ('What is the payment on a $30,000 car loan?', f'At 7.5% APR it’s {d2(pay(30000, 7.5, 60))} a month over 60 months, {d2(pay(30000, 7.5, 72))} over 72 months and {d2(pay(30000, 7.5, 48))} over 48 months. At 7% for 60 months it’s {d2(pay(30000, 7, 60))}, with about {d0(pay(30000, 7, 60) * 60 - 30000)} of interest.'),
    ('What is a good APR for a car loan right now?', 'The Federal Reserve’s latest figures put the average 60-month new-car loan at commercial banks at 7.54% in the third quarter of 2026, and finance companies at 6.4%. With excellent credit you can often beat the average; used-car and lower-score loans usually cost more.'),
    ('How much car can I afford on $500 a month?', f'At 7.5% APR, $500 a month repays about {d0(500 / pay(1, 7.5, 60))} over 60 months or {d0(500 / pay(1, 7.5, 72))} over 72 months. Add your down payment and trade-in, then remember tax and fees come out of that budget too.'),
    ('Do I pay sales tax on the trade-in value?', 'In most states, no: tax is charged on the price minus the trade-in. California is an exception where tax is due on the full selling price. Pick the right option in the calculator.'),
    ('Is car loan interest tax deductible?', 'For 2025 to 2028, up to $10,000 a year, if the loan was taken out after 2024 for a new, personal-use vehicle assembled in the US. It phases out above $100,000 of modified AGI ($200,000 joint). Used cars and leases don’t qualify.'),
    ('Is 72 or 84 months too long for a car loan?', f'It costs more. $30,000 at 7.5% costs {d0(pay(30000, 7.5, 60) * 60 - 30000)} in interest over 60 months but {d0(pay(30000, 7.5, 84) * 84 - 30000)} over 84. Long terms also make it likely you owe more than the car is worth for years.'),
    ('How much should I put down on a car?', 'Enough that the loan isn’t bigger than the car’s value once you drive away. Covering at least the tax and fees in cash is a sensible minimum; more down means a smaller loan and less interest.'),
    ('What happens if I owe more on my trade-in than it’s worth?', 'The difference (negative equity) is usually added to the new loan. Enter the trade-in as a negative number in the calculator to see the effect: on the default car, owing $4,000 more than the trade is worth raises the payment from about $599 to $786.'),
    ('Does a 0% APR deal beat a cash rebate?', 'Not always. Work out the payment at 0% on the full price, then at your bank’s rate on the price minus the rebate. Choose whichever has the lower total of payments.'),
    ('Why is my dealer’s payment higher than this calculator?', 'Usually because of things added to the amount financed: doc fees, tax on fees, extended warranties, GAP coverage or a higher APR. Ask for the itemized amount financed and enter it here.'),
]

art += '<h2 id="faq" style="margin-top:22px">Common questions</h2>' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + f'''
<p class="note">Sources (checked {CHK}): <a href="https://www.federalreserve.gov/releases/g19/current/" rel="nofollow">Federal Reserve – Consumer Credit G.19 (released Dec 7, 2026)</a>; <a href="https://www.irs.gov/newsroom/working-families-tax-cuts-tax-deductions-for-working-americans-and-seniors" rel="nofollow">IRS – Tax deductions for working Americans (car loan interest)</a>; <a href="https://www.irs.gov/irb/2026-39_irb" rel="nofollow">IRS – Internal Revenue Bulletin 2026-39 (qualified passenger vehicle loan interest)</a>; <a href="https://www.irs.gov/newsroom/schedule-1-a-additional-deductions-what-to-know-about-the-new-form" rel="nofollow">IRS – Schedule 1-A</a>; <a href="https://cdtfa.ca.gov/industry/motor-vehicle-dealers/industry-topics.htm" rel="nofollow">CDTFA – Tax guide for motor vehicle dealers</a>; <a href="https://www.consumerfinance.gov/ask-cfpb/what-things-can-i-negotiate-when-shopping-for-a-car-or-auto-loan-en-2132/" rel="nofollow">CFPB – What can I negotiate</a>; <a href="https://www.consumerfinance.gov/ask-cfpb/how-do-i-compare-auto-loan-offers-what-should-i-look-at-besides-the-monthly-payment-en-753/" rel="nofollow">CFPB – Comparing auto loan offers</a>. Examples computed with this calculator’s formula. General information, not financial or tax advice.</p>'''

TITLE = 'Auto Loan Calculator 2026 – Car Payment with Tax, Trade-In & APR'
DESC = 'Monthly car payment with sales tax, trade-in, fees and down payment. Payment tables by term, Fed average rates (7.54%) and the $10,000 car loan interest deduction.'
SUM = (f'<b>Quick answer:</b> $30,000 borrowed at 7.5% APR costs <b>{d2(pay(30000, 7.5, 60))} a month</b> over 60 months, or {d2(pay(30000, 7.5, 72))} over 72 months. '
       'The Federal Reserve’s latest average for a 60-month new-car loan at banks is <b>7.54%</b> (Q3 2026). In most states sales tax is charged on the price minus your trade-in, and for 2025–2028 up to <b>$10,000</b> a year of interest on a new US-assembled car may be tax deductible.')

if __name__ == '__main__':
    sp = '/home/claude/honglifecalc/build/summaries.json'
    sm = json.load(open(sp, encoding='utf-8')); sm[P] = SUM
    json.dump(sm, open(sp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    out = build(P, TITLE, DESC, art, FAQ, form=form, calc=calc)
    add_top(out, [('By', 'Hong Life Calculators'), ('Checked', CHK), ('Sources', 'Federal Reserve, IRS, CFPB, CDTFA')],
            [('form', 'Calculator'), ('how', 'How the payment works'), ('rates', 'Current car loan rates'), ('ex', 'Payments by term'),
             ('apr', 'What APR costs you'), ('tax', 'Sales tax and trade-ins'), ('deduction', 'Interest deduction 2025–2028'),
             ('term', '60, 72 or 84 months?'), ('tips', 'What you can negotiate'), ('faq', 'Common questions')],
            'On this page', ('#examples', 'en'))
    print(out)
