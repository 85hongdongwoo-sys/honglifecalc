import sys; sys.path.insert(0,'/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
P='/ca/medical-expense-tax-credit-calculator.html'

form='''<form class="card" id="form" onsubmit="return false"><h2>Your numbers</h2><style>.money::before{content:"$"}</style><label class="f"><span>Eligible medical expenses (you, spouse or partner, children under 18)</span><div class="money"><input id="m" inputmode="decimal" value="4,000"></div><small>Paid in any 12-month period ending in 2026, minus anything insurance paid back.</small></label><label class="f"><span>Net income (line 23600) of the person claiming</span><div class="money"><input id="n" inputmode="decimal" value="55,000"></div></label></form>'''

calc='''function calc(){const m=num('m'),n=num('n'),th=Math.min(.03*n,2890),e=Math.max(0,m-th);
 return big('Federal credit (2026)',cad(e*.14,0),cad(e,0)+' of your expenses count')+kv([['Threshold: lower of 3% of net income or $2,890',cad(th,0)],['Expenses above the threshold',cad(e,0)],['Federal credit (14%)',cad(e*.14,0),'pos']])+'<p class="note">Your province or territory gives its own credit on top, with its own rate and threshold. This shows the federal part only.</p>'}'''

c=lambda x:f"${x:,.0f}"
ex=[]
for n,m in [(25000,1500),(40000,2000),(55000,4000),(96334,4000),(120000,6000),(150000,2500)]:
    th=min(.03*n,2890); e=max(0,m-th); ex.append([c(n),c(m),c(th),c(e),c(e*.14)])
print(ex)
fig=[['Threshold 2026','Lower of 3% of net income or $2,890','2025: $2,834'],
     ['Income where $2,890 applies','$96,334 and up','3% of $96,334 = $2,890'],
     ['Federal credit rate 2026','14%','lowest federal tax rate (2025: 14.5%)'],
     ['Period','Any 12 months ending in 2026','24 months for a person who died'],
     ['Medical travel 40 km+','Transportation','one way; public transit, or a vehicle if transit is not readily available'],
     ['Medical travel 80 km+','Also meals, lodging, parking','one way'],
     ['Other dependants (line 33199)','Each one: expenses − lower of 3% of their net income or $2,890','for example a parent or adult child you support'],
     ['Refundable medical expense supplement','Extra refundable amount for low-income workers','25% of allowable expenses, up to a yearly maximum']]

FAQ=[
("What is the medical expense threshold for 2026?","The lower of <b>3% of your net income</b> or <b>$2,890</b>. Only expenses above that amount give a credit. If your net income is $55,000, the threshold is $1,650."),
("How much tax do I get back for medical expenses in Canada?","Federally, 14% of the expenses above the threshold. With $4,000 of expenses and $55,000 net income: ($4,000 − $1,650) × 14% = <b>$329</b>. Your province adds its own credit."),
("Who should claim medical expenses, me or my spouse?","Usually the spouse or common-law partner with the <b>lower net income</b>, because 3% of a smaller income is a smaller threshold. You can combine the whole family's expenses on one return, but only one of you can claim each expense."),
("What medical expenses can I claim?","Examples are prescription drugs, dental work, glasses and contact lenses, premiums you paid for private health plans, and medical travel. Travel of 40 km or more one way can count for transportation; 80 km or more also for meals, lodging and parking."),
("Can I claim medical expenses from last year?","Yes, if they fall in a 12-month period that ends in the tax year and you have not claimed them before. For the 2026 return, you could use for example 1 March 2025 to 28 February 2026, or any other 12 months ending in 2026."),
("Why is the credit 14% in 2026?","The credit uses the lowest federal tax rate. It was cut to 14% for 2026 and later years (14.5% for 2025 as a whole year)."),
]

art='''<h2 id="figures">Medical expense tax credit: 2026 figures</h2>
'''+table(['Item','2026 figure','Note'],fig)+'''
<h2 id="ex">Examples</h2>
<p>Federal credit only, calculated with this calculator's formula.</p>
<div id="examples">'''+table(['Net income','Medical expenses','Threshold','Expenses that count','Federal credit (14%)'],ex)+'''</div>
<ul><li><b>$25,000 income, $1,500 expenses</b>: the threshold is only $750, so $750 counts and the credit is $105.</li>
<li><b>$55,000 income, $4,000 expenses</b>: threshold $1,650, credit $329.</li>
<li><b>$150,000 income, $2,500 expenses</b>: the threshold is capped at $2,890, which is more than the expenses. No credit – but a lower-income spouse might get one.</li></ul>

<h2 id="how">How it works, in plain words</h2>
<p>Example first. You earn $55,000 (net income) and paid $4,000 for dental work and glasses. 3% of $55,000 is $1,650. That is lower than $2,890, so $1,650 is your threshold. $4,000 − $1,650 = $2,350 counts. 14% of $2,350 = <b>$329</b> off your federal tax.</p>
<ul><li><b>Net income</b> is the amount on line 23600 of your return, after deductions like RRSP contributions.</li>
<li><b>Non-refundable credit</b> means it lowers the tax you owe, but cannot give you a refund on its own if you owe no tax.</li>
<li>Your claim goes on <b>line 33099</b> (you, spouse, children under 18). Other dependants go on <b>line 33199</b>.</li></ul>

<h2 id="tips">Tips and common mistakes</h2>
<ul><li><b>Pick the best 12 months.</b> Group large bills into one 12-month window ending in 2026.</li>
<li><b>Claim on the lower-income return.</b> A spouse with $30,000 net income has a $900 threshold instead of $2,890.</li>
<li><b>Keep receipts.</b> The CRA can ask for them.</li>
<li><b>Do not count reimbursed amounts.</b> Only the part you paid yourself counts.</li>
<li><b>Low income but working?</b> Check the refundable medical expense supplement (line 45200): it can pay money back even if you owe no tax.</li></ul>
<h2 id="faq" style="margin-top:22px">Medical expense tax credit FAQ</h2>'''+''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in FAQ)+'''
<p class="note">Sources (checked November 30, 2026): <a href="https://budget.canada.ca/2026/report-rapport/tm-mf-en.html" rel="nofollow">Budget 2026 – tax measures ($2,890 for 2026)</a>; <a href="https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/about-your-tax-return/tax-return/completing-a-tax-return/deductions-credits-expenses/lines-33099-33199-eligible-medical-expenses-you-claim-on-your-tax-return.html" rel="nofollow">CRA – lines 33099 and 33199</a>; <a href="https://www.canada.ca/en/revenue-agency/services/tax/technical-information/income-tax/income-tax-folios-index/series-1-individuals/folio-1-health-medical/income-tax-folio-s1-f1-c1-medical-expense-tax-credit.html" rel="nofollow">CRA – Income Tax Folio S1-F1-C1</a>; <a href="https://www.canada.ca/en/revenue-agency/services/forms-publications/publications/rc4065/medical-expenses.html" rel="nofollow">CRA – RC4065 Medical Expenses</a>; <a href="https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/payroll/payroll-deductions-contributions/income-tax/reducing-remuneration-subject-income-tax.html" rel="nofollow">CRA – lowest federal rate 14% for 2026</a>. Examples use this calculator's formula. Not tax advice.</p>'''

out=build(P,'Medical Expense Tax Credit Calculator 2026 – 3% or $2,890, 14% Credit',
 'Canada medical expense tax credit 2026: expenses above the lower of 3% of net income or $2,890 get a 14% federal credit. Examples, who should claim, travel rules.',art,FAQ,form=form,calc=calc)
add_top(out,[('By','Hong Life Calculators'),('Checked','November 30, 2026'),('Sources','CRA, Department of Finance Canada')],
 [('form','Calculator'),('figures','2026 figures'),('ex','Examples'),('how','How it works'),('tips','Tips'),('faq','FAQ')],'On this page',('#examples','en'))
print(out)
