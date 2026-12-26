import sys,math; sys.path.insert(0,'/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
P='/us/quarterly-estimated-tax-calculator.html'
D='November 29, 2026'
form='''<form class="card" id="form" onsubmit="return false"><h2>Your numbers</h2><label class="f"><span>Filing status for 2026</span><select id="st"><option value="single" selected>Single</option><option value="mfj">Married filing jointly</option><option value="hoh">Head of household</option><option value="mfs">Married filing separately</option></select></label><label class="f"><span>Expected 2026 total tax</span><div class="money"><input id="t" inputmode="decimal" value="18,000"></div><small>Income tax plus self-employment tax, after credits.</small></label><label class="f"><span>2025 total tax (Form 1040, line 24)</span><div class="money"><input id="l" inputmode="decimal" value="15,000"></div><small>Enter 0 if your 2025 tax was zero.</small></label><label class="f"><span>2025 AGI</span><div class="money"><input id="agi" inputmode="decimal" value="120,000"></div></label><label class="f"><span>Withholding expected in 2026</span><div class="money"><input id="wh" inputmode="decimal" value="4,000"></div><small>From paychecks, pensions, Social Security etc. Include refundable credits.</small></label></form>'''
calc='''function calc(){const t=num('t'),l=num('l'),agi=num('agi'),wh=num('wh'),mfs=$('st').value==='mfs',lim=mfs?75000:150000,hi=agi>lim;
 if(t-wh<1000)return big('Quarterly payment',usd(0),'You expect to owe under $1,000 after withholding – no estimated payments needed');
 if(l<=0)return big('Quarterly payment',usd(0),'Your 2025 tax was zero')+'<p class="note">If you were a U.S. citizen or resident alien for all of 2025 and your 2025 total tax was zero (or you didn’t have to file), you don’t have to pay estimated tax for 2026. You still owe the tax by April 15, 2027.</p>';
 const prior=l*(hi?1.1:1),req=Math.min(.9*t,prior),need=Math.max(0,req-wh),q=need/4;
 return big('Pay each quarter',usd(Math.ceil(q),0),'Total '+usd(need,0)+' for 2026 to avoid the penalty')+kv([['90% of 2026 tax',usd(.9*t,0)],[(hi?'110%':'100%')+' of 2025 tax'+(hi?' (AGI over '+usd(lim,0)+')':''),usd(prior,0)],['Safe-harbor amount (lower)',usd(req,0),'t'],['Less withholding',usd(-wh,0),'neg'],['Due Apr 15, 2026',usd(q,0)],['Due Jun 15, 2026',usd(q,0)],['Due Sep 15, 2026',usd(q,0)],['Due Jan 15, 2027',usd(q,0)],['Tax still due with your return',usd(Math.max(0,t-wh-need),0)]])+'<p class="note">Paying the safe-harbor amount on time avoids the underpayment penalty, not the tax. Whatever is left is paid by April 15, 2027.</p>'}'''
def run(t,l,agi,wh,mfs=False):
    if t-wh<1000: return 'none (<$1,000)',0,0
    if l<=0: return 'none (zero 2025 tax)',0,0
    prior=l*(1.1 if agi>(75000 if mfs else 150000) else 1); req=min(.9*t,prior); need=max(0,req-wh)
    return req,need,math.ceil(need/4)
U=lambda x:f"${x:,.0f}"
cases=[('Employee with side income',18000,15000,120000,4000,False),('Freelancer, no withholding',9000,6000,60000,0,False),
 ('High earner (2025 AGI $200,000)',40000,30000,200000,10000,False),('Married filing separately, AGI $90,000',12000,10000,90000,2000,True),
 ('Same, filing single',12000,10000,90000,2000,False),('Mostly withheld',5000,4500,70000,4200,False),('Zero tax in 2025',7000,0,30000,0,False)]
rows=[]
for lab,t,l,agi,wh,m in cases:
    r=run(t,l,agi,wh,m); print(lab,r)
    rows.append([lab,U(t),U(l),U(wh),(U(r[0]) if not isinstance(r[0],str) else '—'),(U(r[2]) if not isinstance(r[0],str) else '$0 ('+('owe under $1,000' if '1,000' in r[0] else '2025 tax was zero')+')')])
ex='<div id="examples">'+table(['Situation','2026 tax','2025 tax','Withholding','Safe-harbor amount','Each quarter'],rows)+'</div>'
dates=table(['Payment','Due date'],[['1st','April 15, 2026'],['2nd','June 15, 2026'],['3rd','September 15, 2026'],['4th','January 15, 2027']])
rules=table(['Rule','2026 figure'],[['Who must pay','You expect to owe at least $1,000 for 2026 after withholding and refundable credits'],
 ['Safe harbor (regular)','The smaller of 90% of 2026 tax or 100% of 2025 tax'],['Safe harbor (higher income)','110% of 2025 tax if 2025 AGI was over $150,000 ($75,000 married filing separately)'],
 ['Zero tax last year','No estimated tax needed if you were a U.S. citizen or resident all of 2025 and had no tax liability'],
 ['Farmers and fishermen','66⅔% instead of 90%; or one payment by January 15, 2027; or file and pay by March 1, 2027'],
 ['Skip the January payment','File your 2026 return by February 1, 2027 and pay all tax due'],
 ['Underpayment interest rate','7% (Oct–Dec 2026), 8% (Jan–Mar 2027)'],
 ['Self-employment tax','12.4% Social Security on the first $184,500 + 2.9% Medicare, on 92.35% of net profit']])
FAQ=[
("When are 2026 quarterly estimated taxes due?","April 15, June 15 and September 15, 2026, and January 15, 2027. If a date falls on a weekend or legal holiday, the payment is on time on the next business day."),
("How much should I pay each quarter?","Enough to reach the safe harbor: the smaller of 90% of your 2026 tax or 100% of your 2025 tax (110% if your 2025 AGI was over $150,000), minus withholding, split into four. Example: 2026 tax $18,000, 2025 tax $15,000, withholding $4,000 → ($15,000 − $4,000) ÷ 4 = $2,750 per quarter."),
("What happens if I miss a quarterly payment?","The IRS charges an underpayment penalty, which works like interest on the amount that was late, for the days it was late. The rate is 7% a year for October–December 2026 and 8% for January–March 2027. Example: paying $2,000 about 3 months late at 7% costs roughly $2,000 × 7% × 3/12 = $35."),
("Do I need to pay estimated tax if I have a W-2 job?","Only if withholding won’t cover your tax and you’d owe $1,000 or more. Instead of quarterly payments you can raise withholding with a new Form W-4. Withholding counts as paid evenly over the year, unless you show the actual dates."),
("Can I skip the January 15 payment?","Yes, if you file your 2026 return by February 1, 2027 and pay all the tax you owe with it."),
("I earn more in some months. Do I have to pay equal amounts?","Not necessarily. With the annualized income installment method (Form 2210, Schedule AI) you can match payments to when you earned the income, which may lower or remove some installments.")]
art='''<h2 id="dates">2026 due dates</h2>
'''+dates+'''
<h2 id="rules">2026 rules and figures</h2>
'''+rules+'''
<h2 id="ex">Worked examples (calculator results)</h2>
'''+ex+'''
<p class="note">“Each quarter” is rounded up to the next dollar. Calculated with this page’s formula.</p>
<h2 id="how">How it works, step by step</h2>
<p><b>Example first:</b> you expect $18,000 of tax for 2026. Last year it was $15,000 and your 2025 AGI was $120,000. Your job will withhold $4,000.</p>
<ol><li>90% of this year’s tax: $18,000 × 0.9 = $16,200.</li><li>100% of last year’s tax: $15,000 (AGI not over $150,000, so 100%).</li><li>Take the smaller: <b>$15,000</b>. This is the <b>safe harbor</b> – pay at least this much on time and there is no penalty.</li><li>Subtract withholding: $15,000 − $4,000 = $11,000.</li><li>Divide by 4: <b>$2,750</b> on each due date.</li></ol>
<p>The other $3,000 of tax ($18,000 − $4,000 − $11,000) is simply paid with your return by April 15, 2027, without penalty.</p>
<h3>Why “last year’s tax” is the easy choice</h3>
<p>You already know last year’s number (Form 1040, line 24), so you don’t need to guess this year’s income. If your income goes up a lot, paying 100% (or 110%) of last year’s tax still protects you from the penalty.</p>
<h2 id="tips">Tips and common mistakes</h2>
<ul><li><b>Include self-employment tax.</b> Freelancers owe 12.4% Social Security (on the first $184,500 of 2026 earnings) plus 2.9% Medicare on 92.35% of net profit, on top of income tax.</li>
<li><b>Use the right AGI line.</b> The 110% rule looks at <i>last year’s</i> AGI, not this year’s.</li>
<li><b>Married filing separately:</b> the 110% rule starts at $75,000 of AGI, not $150,000.</li>
<li><b>Pay online.</b> IRS Direct Pay (free, from a bank account), your IRS Online Account, or EFTPS.</li>
<li><b>Behind already?</b> Pay as soon as you can – the penalty grows with each day the payment is late.</li>
<li><b>State taxes</b> often have their own estimated payments; this calculator covers federal tax only.</li></ul>
<h2 id="faq" style="margin-top:22px">FAQ</h2>'''+''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in FAQ)+f'''
<p class="note">Sources (checked {D}): <a href="https://www.irs.gov/pub/irs-pdf/f1040es.pdf" rel="nofollow">IRS Form 1040-ES (2026)</a>; <a href="https://www.irs.gov/publications/p505" rel="nofollow">IRS Publication 505 (2026)</a>; <a href="https://www.irs.gov/instructions/i2210" rel="nofollow">Instructions for Form 2210</a>; <a href="https://www.irs.gov/payments/quarterly-interest-rates" rel="nofollow">IRS quarterly interest rates</a>; <a href="https://www.irs.gov/newsroom/interest-rates-increase-for-the-first-quarter-of-2027" rel="nofollow">IR-2026-144</a>; <a href="https://www.ssa.gov/oact/COLA/cbb.html" rel="nofollow">SSA contribution and benefit base</a>. Estimates only — not tax advice.</p>'''
out=build(P,'Quarterly Estimated Tax Calculator 2026 – Due Dates & Safe Harbor',
 'How much to pay each quarter in 2026 to avoid the IRS penalty: 90%/100%/110% safe harbor, due dates (Apr 15 – Jan 15, 2027), worked examples and FAQ.',art,FAQ,form=form,calc=calc)
add_top(out,[('By','Hong Life Calculators'),('Checked',D),('Sources','IRS Form 1040-ES, Pub. 505, SSA')],
 [('form','Calculator'),('dates','Due dates'),('rules','2026 rules'),('ex','Examples'),('how','How it works'),('tips','Tips'),('faq','FAQ')],'On this page',('#examples','en'))
print(out)
