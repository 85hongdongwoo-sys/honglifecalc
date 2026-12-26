import sys; sys.path.insert(0,'/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
P='/uk/national-insurance-calculator.html'
CHK='3 December 2026'

def ee(e): return max(0,min(e,50270)-12570)*.08+max(0,e-50270)*.02
def er(e): return max(0,e-5000)*.15
def c4(p): return max(0,min(p,50270)-12570)*.06+max(0,p-50270)*.02
g=lambda x:f"£{x:,.0f}"
R=[]
for e in (20000,30000,40000,60000,100000):
    R.append([g(e),g(ee(e)),g(ee(e)/12),g(er(e)),g(c4(e))])
assert round(ee(30000),2)==1394.4 and round(ee(40000),2)==2194.4 and round(c4(30000),2)==1045.8

form='''<form class="card" id="form" onsubmit="return false"><h2>Your numbers</h2><style>.money::before{content:"£"}</style><label class="f"><span>Annual earnings (salary before tax, or self-employed profit)</span><div class="money"><input id="e" inputmode="decimal" value="40,000"></div><small>Profit means money in minus allowable business costs.</small></label><label class="f"><span>You are</span><select id="t"><option value="e" selected>Employed</option><option value="s">Self-employed</option></select></label></form>'''

calc='''function calc(){const e=num('e'),s=$('t').value=='s',mid=Math.max(0,Math.min(e,50270)-12570),top=Math.max(0,e-50270);
 if(s){const a=mid*.06,b=top*.02,c4=a+b;
  const c2=e>=7105?'£0 – treated as paid (profit £7,105 or more), so the year still counts for your State Pension':'£0 – not required (profit under £7,105). You can choose to pay £3.65 a week (£189.80 a year) to fill the gap in your NI record';
  return big('Class 4 NI (self-employed)',gbp(c4,0),'About '+gbp(c4/12,0)+' a month to set aside')+kv([['6% on profit £12,570–£50,270',gbp(a,0)],['2% on profit above £50,270',gbp(b,0)],['Total Class 4 NI for the year',gbp(c4,0),'t'],['Class 2 NI',c2]])+'<p class="note">2026/27 rates, whole UK. You pay Class 4 through your Self Assessment tax return, together with your income tax.</p>'}
 const a=mid*.08,b=top*.02,n=a+b,er=Math.max(0,e-5000)*.15;
 return big('Your NI (employee)',gbp(n,0)+' a year','About '+gbp(n/12,0)+' a month · '+gbp(n/52,2)+' a week')+kv([['8% on pay £12,570–£50,270',gbp(a,0)],['2% on pay above £50,270',gbp(b,0)],['Your NI for the year',gbp(n,0),'t'],['Employer NI: 15% on pay above £5,000',gbp(er,0),'pos']])+'<p class="note">Category A (most employees), 2026/27, whole UK. NI is worked out each pay period, so a month with a bonus or overtime can be higher. You stop paying employee NI at State Pension age. The employer figure is before any Employment Allowance (up to £10,500 a year for eligible employers).</p>'}'''

fig=[['Primary threshold (PT)','£242 a week · £1,048 a month · £12,570 a year','Employees pay no NI on pay up to this.'],
['Upper earnings limit (UEL)','£967 a week · £4,189 a month · £50,270 a year','Employees pay 8% up to here and 2% above it.'],
['Employee rate (category A)','8% between PT and UEL · 2% above UEL','Taken from your pay by your employer.'],
['Lower earnings limit (LEL)','£129 a week · £559 a month · £6,708 a year','Pay above this counts for your State Pension, even though you pay nothing until the PT.'],
['Secondary threshold (ST)','£96 a week · £417 a month · £5,000 a year','Employers pay NI on pay above this.'],
['Employer rate','15% above the ST','Paid by the employer on top of your salary.'],
['Employment Allowance','£10,500 a year','Cuts the employer NI bill for eligible employers.'],
['Class 4 (self-employed)','6% on profit £12,570–£50,270 · 2% above £50,270','Paid through Self Assessment.'],
['Class 2 small profits threshold','£7,105 a year','At or above it, Class 2 is treated as paid. You pay £0.'],
['Voluntary Class 2','£3.65 a week','Optional, for self-employed people with profit under £7,105.'],
['Voluntary Class 3','£18.40 a week','Optional, to fill gaps in your NI record.'],
['2027/28 (confirmed at Budget 2026)','PT, UEL, ST, Class 4 limits and all rates unchanged. LEL £133 a week, small profits threshold £7,355, Class 2 £3.80 a week, Class 3 £19.05 a week','From 6 April 2027.']]

FAQ=[
("How much National Insurance do I pay on £30,000?","£1,394 a year as an employee in 2026/27. That is 8% of £17,430 (the part of £30,000 above £12,570). It is about £116 a month. If you are self-employed with £30,000 profit, Class 4 is £1,046 (6% of £17,430)."),
("How much NI on £40,000?","£2,194 a year for an employee: 8% of £27,430. That is about £183 a month. Your employer also pays £5,250 (15% of £35,000). Self-employed Class 4 on £40,000 profit is £1,646."),
("At what salary do you start paying National Insurance?","Employees start paying when they earn more than £242 a week, £1,048 a month or £12,570 a year (2026/27). Self-employed people start paying Class 4 when profit is over £12,570 a year."),
("How much NI does my employer pay?","15% of your pay above £5,000 a year (£96 a week). On a £30,000 salary that is £3,750. Many small employers can take up to £10,500 a year off their total bill with the Employment Allowance."),
("Do self-employed people still pay Class 2 NI?","No. Since April 2024 nobody has to pay Class 2. With profit of £7,105 or more it is treated as paid, so the year still counts for your State Pension. Below that you can choose to pay £3.65 a week (2026/27)."),
("Are National Insurance rates changing in April 2027?","Budget 2026 keeps the main rates and thresholds the same for 2027/28: 8% and 2% for employees, 15% for employers, 6% and 2% for Class 4, PT £12,570 and UEL £50,270. Voluntary Class 2 rises to £3.80 a week and Class 3 to £19.05 a week."),
]

art='''<h2 id="figures">2026/27 National Insurance rates and thresholds</h2>
'''+table(['Item','2026/27 figure','What it means'],fig)+'''
<p class="note">Tax year 2026/27 runs from 6 April 2026 to 5 April 2027. NI rates are the same in England, Scotland, Wales and Northern Ireland.</p>
<h2 id="ex">How much NI at common salaries (2026/27)</h2>
<div id="examples">'''+table(['Earnings a year','Employee NI a year','Employee NI a month (about)','Employer NI a year','Self-employed Class 4 NI'],R)+'''</div>
<ul><li><b>£20,000 salary:</b> you pay 8% of £7,430 = <b>£594</b> a year, about £50 a month.</li>
<li><b>£60,000 salary:</b> 8% of £37,700 = £3,016, plus 2% of £9,730 = £195. Total <b>£3,211</b>.</li>
<li><b>£100,000 salary:</b> you pay £4,011. Above £50,270 the rate drops to 2%, so NI grows slowly at high pay.</li></ul>
<p class="note">Worked out with this calculator's formula: category A employee, the same pay every month, no Employment Allowance. Employer NI is extra and does not come out of your pay.</p>
<h2 id="how">How National Insurance works</h2>
<p>Example first. You earn £40,000 a year. The first £12,570 has no NI. The rest is £40,000 − £12,570 = £27,430. You pay 8% of that: <b>£2,194</b> a year.</p>
<ul><li><b>National Insurance (NI)</b> is a tax on pay and profit. It builds your right to the State Pension and some benefits.</li>
<li><b>Primary threshold</b> is the pay level where employee NI starts: £12,570 a year.</li>
<li><b>Upper earnings limit</b> is where the main rate stops: £50,270 a year. Above it you pay 2%.</li>
<li><b>Employee NI</b> = 8% × (pay up to £50,270 − £12,570) + 2% × (pay above £50,270).</li>
<li><b>Employer NI</b> = 15% × (pay − £5,000). Your employer pays this on top of your salary.</li>
<li><b>Class 4 NI</b> (self-employed) = 6% × (profit up to £50,270 − £12,570) + 2% × (profit above £50,270).</li></ul>
<h3>Weekly and monthly pay</h3>
<p>Employers work out NI each pay day, using weekly or monthly thresholds. On £2,500 a month you pay 8% of (£2,500 − £1,048) = <b>£116.16</b>. NI is not added up over the year like income tax. So one big month, such as a bonus, can mean more NI that month.</p>
<h2 id="tips">Tips and common mistakes</h2>
<ul><li><b>NI is not the same as income tax.</b> Income tax also starts at £12,570, but the rates are 20%, 40% and 45%. Use our take-home pay calculator for both.</li>
<li><b>Salary sacrifice saves NI.</b> Pension paid by salary sacrifice is taken off before NI, so you save 8% (or 2%) of it.</li>
<li><b>Over State Pension age?</b> Employees stop paying NI. Self-employed people stop paying Class 4 from the next 6 April.</li>
<li><b>Low profit and self-employed?</b> If profit is under £7,105, think about voluntary Class 2. £189.80 a year (£3.65 × 52) keeps the year on your NI record.</li>
<li><b>Check your NI record</b> on GOV.UK to see gaps before paying voluntary NI.</li></ul>
<h2 id="faq" style="margin-top:22px">National Insurance FAQ</h2>'''+''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in FAQ)+'''
<p class="note">Sources (checked '''+CHK+'''): <a href="https://www.gov.uk/guidance/rates-and-thresholds-for-employers-2026-to-2027" rel="nofollow">HMRC – Rates and thresholds for employers 2026 to 2027</a>; <a href="https://www.gov.uk/government/publications/rates-and-allowances-national-insurance-contributions/rates-and-allowances-national-insurance-contributions" rel="nofollow">HMRC – Rates and allowances: National Insurance contributions</a>; <a href="https://www.gov.uk/self-employed-national-insurance-rates/class-2-contributions" rel="nofollow">GOV.UK – Self-employed National Insurance rates</a>; <a href="https://www.gov.uk/national-insurance" rel="nofollow">GOV.UK – National Insurance</a>; <a href="https://www.gov.uk/government/publications/budget-2026-overview-of-tax-legislation-and-rates-ootlar/annex-a-rates-and-allowances" rel="nofollow">HM Treasury – Budget 2026, Annex A: rates and allowances</a>. Examples use this calculator's formula. General information, not tax advice.</p>'''

out=build(P,'National Insurance Calculator 2026/27 – Employee, Employer &amp; Self-Employed',
 'Work out National Insurance for 2026/27: employees 8% and 2%, employers 15% above £5,000, self-employed Class 4 6% and 2%. Monthly figures and examples.',
 art,FAQ,form=form,calc=calc)
s=open(out,encoding='utf-8').read()
old='h=Math.min(Math.max(0,t-37700),125140-37700-(12570-p))'
if old in s: s=s.replace(old,'h=Math.min(Math.max(0,t-37700),125140-37700)')
open(out,'w',encoding='utf-8').write(s)
add_top(out,[('By','Hong Life Calculators'),('Checked',CHK),('Sources','HMRC, GOV.UK, HM Treasury')],
 [('form','Calculator'),('figures','2026/27 rates'),('ex','Examples'),('how','How it works'),('tips','Tips and mistakes'),('faq','FAQ')],'On this page',('#examples','en'))
print(R); print(out)
