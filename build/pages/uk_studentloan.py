import sys, math; sys.path.insert(0,'/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
P='/uk/student-loan-repayment-calculator.html'

form='''<form class="card" id="form" onsubmit="return false"><h2>Your numbers</h2><style>.money::before{content:"£"}</style><label class="f"><span>Plan</span><select id="p"><option value="26900">Plan 1</option><option value="29385" selected>Plan 2</option><option value="33795">Plan 4 (Scotland)</option><option value="25000">Plan 5</option><option value="0">No undergraduate loan</option></select><small>Not sure? See “Which plan am I on?” below.</small></label><label class="f"><span>Annual salary (before tax)</span><div class="money"><input id="s" inputmode="decimal" value="38,000"></div></label><label class="chk"><input type="checkbox" id="pg"> I also have a Postgraduate Loan (Master’s or Doctoral)</label></form>'''

calc='''function calc(){const s=num('s'),th=+$('p').value,hasPg=$('pg').checked;
 const mt=t=>Math.floor(t/12*100+1e-6)/100,per=(t,r)=>Math.floor(Math.max(0,s/12-mt(t))*r+1e-6);
 const P={26900:['Plan 1','4.1%','After 25 years*'],29385:['Plan 2',s<=29385?'4.1%':s>=52885?'6%':'4.1%–6%','After 30 years*'],33795:['Plan 4','4.1%','After 30 years*'],25000:['Plan 5','4.1%','After 40 years*']};
 const nt='<p class="note">2026/27 thresholds (6 April 2026 – 5 April 2027). Assumes the same pay every month. Your employer works it out each payday: 9% (6% for a Postgraduate Loan) of pay above the monthly threshold, rounded down to the whole pound. Interest rates apply from 1 September 2026 to 31 August 2027'+(th==29385&&s>29385&&s<52885?'; Plan 2 interest after your course rises with income from 4.1% to 6%':'')+'. *Counted from the April you were first due to repay; older Plan 1 and Plan 4 loans can end at age 65 (see the table below).</p>';
 if(!th&&!hasPg)return big('Monthly repayment','£0','Choose a plan or tick Postgraduate Loan')+nt;
 const ug=th?per(th,.09):0,pg=hasPg?per(21000,.06):0,mo=ug+pg,yr=(th?Math.max(0,s-th)*.09:0)+(hasPg?Math.max(0,s-21000)*.06:0),pl=P[th];
 const rows=[];
 if(th)rows.push([pl[0]+' (9% of monthly pay above '+gbp2(mt(th))+')',gbp(ug,0)]);
 if(hasPg)rows.push(['Postgraduate Loan (6% of monthly pay above £1,750.00)',gbp(pg,0)]);
 rows.push(['Total per month',gbp(mo,0),'t'],['Total per year (12 payslips)',gbp(mo*12,0)],['Yearly by the annual formula (Self Assessment)',gbp(yr,0)]);
 if(th)rows.push([pl[0]+' interest rate',pl[1]],[pl[0]+' written off',pl[2]]);
 if(hasPg)rows.push(['Postgraduate Loan interest rate','6%'],['Postgraduate Loan written off','After 30 years*']);
 return big('Monthly repayment',gbp(mo,0),mo?'About '+gbp(mo*12,0)+' a year':'Your pay is below the threshold')+kv(rows)+nt}'''

# ---- examples with the calculator's own formula ----
def mth(t): return math.floor(t/12*100+1e-6)/100
def per(s,t,r): return math.floor(max(0,s/12-mth(t))*r+1e-6)
TH=[26900,29385,33795,25000]
p=lambda x:f"£{x:,.0f}"
rows=[]
for s in [25000,30000,38000,50000]:
    rows.append([p(s)]+[p(per(s,t,.09)) for t in TH]+[p(per(s,21000,.06))])
assert per(38000,29385,.09)==64 and per(30000,29385,.09)==4 and per(30000,26900,.09)==23 and per(30000,25000,.09)==37
assert per(33000,26900,.09)==45 and per(36000,33795,.09)==16   # GOV.UK examples: £2,750/month Plan 1 = £45; £3,000/month Plan 4 = £16
print(rows)

fig=[['Plan 1','£26,900','£2,241','£517','9%'],
     ['Plan 2','£29,385','£2,448','£565','9%'],
     ['Plan 4 (Scotland)','£33,795','£2,816','£649','9%'],
     ['Plan 5','£25,000','£2,083','£480','9%'],
     ['Postgraduate Loan','£21,000','£1,750','£403','6%']]
plans=[['Plan 1','England or Wales, course started before 1 September 2012; anyone from Northern Ireland','4.1%','25 years after the April you were first due to repay (age 65 if first paid before 1 September 2006)'],
       ['Plan 2','England or Wales, course started 1 September 2012 to 31 July 2023 (Wales: 1 September 2012 or later)','6% while studying; after: 4.1% up to £29,385 of income, rising to 6% at £52,885','30 years'],
       ['Plan 4','Scotland (undergraduate or postgraduate)','4.1%','30 years (age 65 if earlier, for loans first paid before 1 August 2007)'],
       ['Plan 5','England, course started on or after 1 August 2023','4.1%','40 years'],
       ['Postgraduate Loan','England or Wales Master’s or Doctoral loan','6% (RPI + 3% = 7.1%, capped at 6%)','30 years']]

FAQ=[
("How much student loan do I pay on £30,000?","It depends on your plan. On £30,000 (£2,500 a month) you pay about <b>£4 a month on Plan 2</b>, £23 on Plan 1, £37 on Plan 5 and nothing on Plan 4. With a Postgraduate Loan you also pay £45 a month."),
("How much do I repay on £38,000 with Plan 2?","£64 a month. Your monthly pay is about £3,166.67. That is £717.92 above the Plan 2 monthly threshold of £2,448.75. 9% of that is £64.61, rounded down to £64. Over a year that is £768."),
("Which student loan plan am I on?","It depends on where you lived and when your course started. England: Plan 5 if it started on or after 1 August 2023, Plan 2 from 1 September 2012 to 31 July 2023, Plan 1 before that. Wales: Plan 2 from 1 September 2012, Plan 1 before. Scotland: Plan 4. Northern Ireland: Plan 1. Master’s and Doctoral loans from England or Wales are Postgraduate Loans. Your online student loan account shows your plan."),
("When is my student loan written off?","Plan 1: 25 years after the April you were first due to repay (or age 65 for older loans). Plan 2 and Plan 4: 30 years. Plan 5: 40 years. Postgraduate Loan: 30 years. Anything left is cancelled, and you don’t have to pay it back."),
("What are the student loan thresholds for 2027/28?","Announced so far for 6 April 2027 to 5 April 2028: Plan 1 rises to £28,005, Plan 5 rises to £26,025, Plan 2 stays at £29,385 and the Postgraduate Loan stays at £21,000. We have not found an official 2027/28 figure for Plan 4 yet."),
("Do I pay student loan if I earn under the threshold?","No. If your pay in a pay period is at or below the threshold, nothing is taken. But interest is still added to your balance."),
("Why is my yearly total different from 9% of my salary over the threshold?","Your employer works it out every payday and rounds each payment down to the whole pound. So 12 monthly payments can be a few pounds less than the yearly formula. On £38,000 with Plan 2 it is £768 by payslip against £775 by the yearly formula. If you are self-employed you use the yearly formula in Self Assessment."),
]

art='''<h2 id="figures">Student loan thresholds and rates 2026/27</h2>
<p>A <b>threshold</b> is the pay level where repayments start. You only repay a share of the pay <b>above</b> it. These apply from 6 April 2026 to 5 April 2027.</p>
'''+table(['Plan','Yearly threshold','Monthly','Weekly','You repay'],fig)+'''
<p class="note">Monthly and weekly figures are as shown on GOV.UK. Payroll uses the exact figure in pence (for example £2,448.75 a month for Plan 2).</p>
<h3 id="plan">Which plan am I on? Interest and write-off</h3>
'''+table(['Plan','Who is on it','Interest (1 Sep 2026 – 31 Aug 2027)','Written off after'],plans)+'''
<p><b>Written off</b> means any balance left is cancelled. The years count from the April you were first due to repay. <b>RPI</b> (a measure of price rises) is 4.1% for this academic year. Plan 1 interest is the lower of RPI or Bank Rate + 1%, so it is 4.1% while Bank Rate is 4%.</p>
<h3>Changes coming in April 2027</h3>
<ul><li>Plan 1 threshold rises to <b>£28,005</b>.</li><li>Plan 5 threshold rises to <b>£26,025</b>.</li><li>Plan 2 threshold stays at <b>£29,385</b>.</li><li>Postgraduate Loan threshold stays at <b>£21,000</b>.</li></ul>
<p class="note">These apply from 6 April 2027 to 5 April 2028. No official Plan 4 figure for 2027/28 was published when we checked.</p>
<h2 id="ex">How much student loan do I pay? Examples</h2>
<div id="examples">'''+table(['Salary a year','Plan 1 a month','Plan 2 a month','Plan 4 a month','Plan 5 a month','Postgraduate a month'],rows)+'''</div>
<ul><li>On <b>£30,000</b> a Plan 2 graduate pays just <b>£4 a month</b>. The pay is only £51.25 a month over the threshold.</li>
<li>On <b>£38,000</b> Plan 2 takes <b>£64 a month</b>. Plan 5 takes £97, because its threshold is lower.</li>
<li>On <b>£50,000</b> with Plan 2 <i>and</i> a Postgraduate Loan you pay £154 + £145 = <b>£299 a month</b>.</li></ul>
<p class="note">2026/27 thresholds, same pay every month, each loan rounded down to the whole pound. Worked out with this calculator’s own formula.</p>
<h2 id="how">How student loan repayments work</h2>
<p>Example first. You are on Plan 2 and earn £38,000 a year. That is £3,166.67 a month. The Plan 2 monthly threshold is £2,448.75. You are £717.92 over it. 9% of £717.92 is £64.61. Your employer rounds down, so <b>£64</b> comes off your payslip.</p>
<ul><li><b>Monthly repayment</b> = 9% × (monthly pay − monthly threshold), rounded down to the whole pound.</li>
<li>For a <b>Postgraduate Loan</b> it is 6% of pay above £1,750 a month.</li>
<li>Have a Postgraduate Loan <i>and</i> an undergraduate loan? You pay both at the same time, worked out separately.</li>
<li>Have Plan 1 <i>and</i> Plan 2? You still pay 9% only once, on pay above the <b>lowest</b> threshold.</li>
<li>Repayments are taken <b>per pay period</b>. A big bonus month can mean a bigger repayment that month. If your pay for the whole tax year ended up under your threshold, you can ask for that money back after the tax year ends.</li>
<li>Self-employed? You pay through Self Assessment using the yearly figures: 9% of income above the yearly threshold.</li></ul>
<p>The amount you repay depends on your <b>pay</b>, not on how much you owe. Interest is added to the balance, but it does not change your monthly repayment.</p>
<h2 id="tips">Tips and common mistakes</h2>
<ul><li><b>Tell your employer your plan.</b> If they don’t know it, they must use the lowest threshold (Plan 5). You may then pay too much.</li>
<li><b>Two jobs?</b> Each employer looks only at its own pay. If neither job is over the threshold, nothing is taken.</li>
<li><b>Check for refunds.</b> If you paid but your income for the tax year was under the threshold, or deductions carried on after the balance hit £0, you can claim the money back. Extra repayments you chose to make can’t be refunded.</li>
<li><b>Think before overpaying.</b> If your balance is likely to be written off before you clear it, extra payments are money you would never have had to pay. They can’t be refunded.</li>
<li><b>Moving abroad for more than 3 months?</b> Tell the Student Loans Company. Each country has its own threshold, and you pay the Student Loans Company directly.</li>
<li><b>Interest doesn’t change your payment.</b> It only changes how long you pay and whether anything is left to write off.</li></ul>
<h2 id="faq" style="margin-top:22px">Student loan repayment FAQ</h2>'''+''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in FAQ)+'''
<p class="note">Sources (checked 3 December 2026): <a href="https://www.gov.uk/repaying-your-student-loan/what-you-pay" rel="nofollow">GOV.UK – How much you repay</a>; <a href="https://www.gov.uk/repaying-your-student-loan/which-repayment-plan-you-are-on" rel="nofollow">GOV.UK – Which repayment plan you’re on</a>; <a href="https://www.gov.uk/repaying-your-student-loan/when-your-student-loan-gets-written-off-or-cancelled" rel="nofollow">GOV.UK – When your student loan gets written off</a>; <a href="https://www.gov.uk/government/publications/payroll-technical-specifications-student-loans/collection-of-student-loans-from-6-april-2026" rel="nofollow">HMRC – Collection of student loans from 6 April 2026</a>; <a href="https://www.gov.uk/government/news/student-loans-interest-rates-and-repayment-threshold-announcement--7" rel="nofollow">Student Loans Company – interest rates from 1 September 2026</a>; <a href="https://www.gov.uk/government/news/interest-rate-cap-introduced-to-protect-plan-2-borrowers" rel="nofollow">DfE – 6% interest cap</a>; <a href="https://www.gov.uk/government/news/student-loans-repayment-threshold-announcement" rel="nofollow">Student Loans Company – 2027/28 thresholds</a>. Examples use this calculator’s own formula. General information, not financial advice.</p>'''

out=build(P,'Student Loan Repayment Calculator 2026/27 – Plans 1, 2, 4, 5 & PG',
 'Student loan repayments 2026/27: 9% above £26,900 (Plan 1), £29,385 (Plan 2), £33,795 (Plan 4), £25,000 (Plan 5); 6% above £21,000 (Postgraduate).',
 art,FAQ,form=form,calc=calc)
add_top(out,[('By','Hong Life Calculators'),('Checked','3 December 2026'),('Sources','GOV.UK, HMRC, Student Loans Company')],
 [('form','Calculator'),('figures','Thresholds 2026/27'),('plan','Which plan, interest, write-off'),('ex','Examples'),('how','How it works'),('tips','Tips and mistakes'),('faq','FAQ')],'On this page',('#examples','en'))
print(out)
