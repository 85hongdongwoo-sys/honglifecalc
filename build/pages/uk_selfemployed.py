import sys; sys.path.insert(0,'/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
P='/uk/self-employed-tax-calculator.html'
CHK='3 December 2026'

# Same formula as the page's calc() below (2026/27, England, Wales and Northern Ireland)
def pa(a): return max(0,12570-max(0,a-100000)/2)
def itax(x):
    p=pa(x);t=max(0,x-p);b=min(t,37700);h=min(max(0,t-37700),125140-37700);a=max(0,t-b-h);return b*.2+h*.4+a*.45
def c4(p): return max(0,min(p,50270)-12570)*.06+max(0,p-50270)*.02
def se(T,e,o):
    d=max(e,min(1000,T)); p=max(0,T-d); it=itax(o+p)-itax(o); n=c4(p); tot=it+n
    poa=tot>=1000 and tot>=0.2*(itax(o+p)+n)
    return d,p,it,n,tot,poa
assert itax(125140)==42516 and itax(200000)==76203
g=lambda x:f"£{x:,.0f}"
R=[]
for T,e,o,lab in [(25000,5000,0,''),(40000,10000,0,''),(48000,6000,0,''),(70000,10000,0,''),(130000,20000,0,''),
                  (8000,0,30000,' + £30,000 job'),(3000,0,45000,' + £45,000 job')]:
    d,p,it,n,tot,poa=se(T,e,o)
    R.append([g(T)+lab,g(d)+(' (trading allowance)' if e<d else ''),g(p),g(it),g(n),g(tot),g(tot/12),'Yes' if poa else 'No'])
print(R)

form='''<form class="card" id="form" onsubmit="return false"><h2>Your numbers</h2><style>.money::before{content:"£"}</style><label class="f"><span>Turnover (all money your business took in, 6 April 2026 – 5 April 2027)</span><div class="money"><input id="t" inputmode="decimal" value="48,000"></div></label><label class="f"><span>Allowable expenses</span><div class="money"><input id="e" inputmode="decimal" value="6,000"></div><small>Business running costs. Leave blank to use the £1,000 trading allowance instead – the calculator uses whichever is bigger.</small></label><label class="f"><span>Other income (employment, pension) – before tax</span><div class="money"><input id="o" inputmode="decimal" value="0"></div><small>We assume tax on this is already taken through PAYE.</small></label></form>'''

calc='''function calc(){const T=num('t'),ex=num('e'),al=Math.min(1000,T),useA=al>ex,d=useA?al:ex,p=Math.max(0,T-d),o=num('o'),t0=itax(o).tax,it=itax(o+p).tax-t0,c4=Math.max(0,Math.min(p,50270)-12570)*.06+Math.max(0,p-50270)*.02,tot=it+c4;
 const poa=tot>=1000&&tot>=.2*(t0+tot);
 const rows=[['Turnover',gbp(T,0)],[useA?'£1,000 trading allowance (instead of expenses)':'Allowable expenses',gbp(-d,0),'neg'],['Profit',gbp(p,0),'t'],['Income tax on profit',gbp(it,0)],['Class 4 NI',gbp(c4,0)],['Class 2 NI',p>=7105?'£0 – treated as paid':'£0 – optional £3.65 a week'],['Total to pay',gbp(tot,0),'t'],['Effective rate on profit',pc(tot/Math.max(p,1),1)],
  ['Payments on account',poa?'Yes – 2 × '+gbp(tot/2,0)+' towards next year (31 Jan and 31 Jul)':(tot<1000?'No – bill under £1,000':'No – over 80% of your tax is paid through PAYE')]];
 let nt='<p class="note">2026/27 rates for England, Wales and Northern Ireland (Scottish income tax bands differ). No student loan, savings or dividends included.';
 if(T<=1000)nt+=' Turnover of £1,000 or less is covered by the trading allowance – you usually do not need to tell HMRC.';
 else if(useA&&ex>0)nt+=' Your expenses are less than £1,000, so the £1,000 trading allowance gives a lower bill. You cannot claim both.';
 if(poa)nt+=' In your first year, the 31 January payment is this bill plus the first advance payment: '+gbp(tot*1.5,0)+'.';
 return big('Tax and NI to pay',gbp(tot,0),'Set aside '+gbp(tot/12,0)+' a month')+kv(rows)+nt+'</p>'}'''

fig=[['Personal allowance','£12,570','Income you pay no tax on. It falls by £1 for every £2 of income over £100,000, and is £0 from £125,140.'],
['Basic rate 20%','Income £12,571 – £50,270','The first £37,700 of taxable income.'],
['Higher rate 40%','Income £50,271 – £125,140',''],
['Additional rate 45%','Income over £125,140',''],
['Class 4 NI','6% on profit £12,570 – £50,270 · 2% above','Paid with your income tax through Self Assessment.'],
['Class 2 NI','£0 if profit is £7,105 or more (treated as paid)','Below £7,105 you can pay £3.65 a week by choice to protect your State Pension.'],
['Trading allowance','£1,000 a year','Use it instead of real expenses. Under £1,000 turnover you usually don’t need to tell HMRC.'],
['Payments on account','Due if your bill is £1,000 or more and less than 80% of your tax is paid at source (e.g. PAYE)','Two advance payments, each usually half of last year’s bill, on 31 January and 31 July.'],
['Making Tax Digital for Income Tax','Qualifying income over £50,000: from 6 April 2026 · over £30,000: from 6 April 2027 · over £20,000: from 6 April 2028','Qualifying income is turnover from self-employment and property, before expenses.'],
['2027/28 (confirmed at Budget 2026)','Personal allowance £12,570, bands, 20%/40%/45% and Class 4 6%/2% all unchanged; small profits threshold £7,355; Class 2 £3.80 a week','From 6 April 2027.']]

FAQ=[
("How much tax do I pay if I'm self-employed?","You pay income tax and Class 4 NI on your profit, not on your turnover. On £30,000 profit in 2026/27 that is £3,486 income tax plus £1,046 Class 4 NI: £4,532 in total, or about 15% of the profit."),
("How much tax on £42,000 self-employed profit?","£5,886 income tax (20% of £29,430) plus £1,766 Class 4 NI (6% of £29,430). Total £7,652. Set aside about £638 a month."),
("How much should I set aside for tax when self-employed?","Use this calculator for your own number. As a rough guide in 2026/27: about 10% of profit at £20,000, 15% at £30,000, 23% at £60,000 and 34% at £110,000. If payments on account apply, keep extra for the advance payments too."),
("Do I need to tell HMRC if I earn under £1,000?","Usually not. The £1,000 trading allowance covers it, but keep records. If you take in more than £1,000 in a tax year you must register for Self Assessment."),
("Can I claim the £1,000 trading allowance and expenses?","No, it is one or the other for the same income. Real expenses are better if they are over £1,000. You also can't use the allowance on income from your employer, or from a company or partnership you or a connected person own or are part of."),
("What are payments on account?","Advance payments towards next year's tax bill. You pay two, on 31 January and 31 July, each usually half of last year's bill. They are due if your bill is £1,000 or more and less than 80% of your tax was taken at source. On a £7,652 bill that is 2 × £3,826."),
("Do I need Making Tax Digital?","If your turnover from self-employment and property is over £30,000 in 2025/26, you must use it from 6 April 2027. Over £20,000 in 2026/27 means from 6 April 2028. Over £50,000 (2024/25) means it already applies from April 2026."),
]

art='''<h2 id="figures">2026/27 rates for the self-employed</h2>
'''+table(['Item','2026/27 figure','What it means'],fig)+'''
<p class="note">Tax year 2026/27 runs from 6 April 2026 to 5 April 2027. Income tax bands are for England, Wales and Northern Ireland. NI is the same across the UK.</p>
<h2 id="ex">Examples: how much tax self-employed (2026/27)</h2>
<div id="examples">'''+table(['Turnover','Expenses used','Profit','Income tax','Class 4 NI','Total bill','Set aside a month','Payments on account?'],R)+'''</div>
<ul><li><b>£20,000 profit:</b> income tax £1,486 and Class 4 £446. Total <b>£1,932</b>, about £161 a month.</li>
<li><b>£60,000 profit:</b> part is taxed at 40%. Total bill <b>£13,889</b>, about 23% of profit.</li>
<li><b>£110,000 profit:</b> you lose £5,000 of personal allowance, so tax jumps. Total bill <b>£36,889</b>.</li>
<li><b>Side hustle with a £30,000 job:</b> £8,000 turnover and no expenses. The trading allowance leaves £7,000 profit. Tax is 20% = <b>£1,400</b>. There is no Class 4, because the profit is under £12,570.</li></ul>
<p class="note">Worked out with this calculator’s formula. Jobs are assumed to be taxed correctly through PAYE.</p>
<h2 id="how">How self-employed tax works</h2>
<p>Example first. You take in £48,000 and spend £6,000 on business costs. Your profit is <b>£42,000</b>. The first £12,570 is tax-free. You pay 20% income tax on the other £29,430 = £5,886. You also pay 6% Class 4 NI on £29,430 = £1,766. Total: <b>£7,652</b>.</p>
<ul><li><b>Turnover</b> is all the money your business takes in.</li>
<li><b>Allowable expenses</b> are costs you have only to run the business, like stock, fuel for work trips, phone bills for work, insurance and advertising.</li>
<li><b>Profit</b> = turnover − allowable expenses (or − £1,000 trading allowance).</li>
<li><b>Income tax</b> = tax on (other income + profit) − tax on other income alone.</li>
<li><b>Class 4 NI</b> = 6% × (profit up to £50,270 − £12,570) + 2% × (profit above £50,270).</li>
<li><b>Payments on account</b> are advance payments towards next year's bill. Each is half of this year's bill.</li></ul>
<h3>When you pay</h3>
<p>For 2026/27 you file your Self Assessment tax return online and pay by <b>31 January 2028</b>. If payments on account apply, the first one for 2027/28 is due on the same day, and the second on 31 July 2028. If you are new, register for Self Assessment by 5 October 2027.</p>
<h2 id="tips">Tips and common mistakes</h2>
<ul><li><b>Forgetting payments on account.</b> In your first year the January payment is about 1.5 times your bill. On a £7,652 bill that is £11,478.</li>
<li><b>Claiming personal costs.</b> Only the business part counts. If half your phone calls are for work, claim half the bill.</li>
<li><b>Using the trading allowance when expenses are bigger.</b> The calculator picks whichever is bigger, but on your return you must choose.</li>
<li><b>Not keeping records.</b> Keep receipts and invoices. From 6 April 2027, people with qualifying income over £30,000 must keep digital records under Making Tax Digital.</li>
<li><b>Scotland.</b> Scottish taxpayers have different income tax bands. Class 4 NI is the same.</li>
<li><b>Pension payments lower your tax.</b> A personal pension gets 20% added, and higher-rate taxpayers claim more back.</li></ul>
<h2 id="faq" style="margin-top:22px">Self-employed tax FAQ</h2>'''+''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in FAQ)+'''
<p class="note">Sources (checked '''+CHK+'''): <a href="https://www.gov.uk/income-tax-rates" rel="nofollow">GOV.UK – Income Tax rates and Personal Allowances</a>; <a href="https://www.gov.uk/self-employed-national-insurance-rates/class-2-contributions" rel="nofollow">GOV.UK – Self-employed National Insurance rates</a>; <a href="https://www.gov.uk/government/publications/rates-and-allowances-national-insurance-contributions/rates-and-allowances-national-insurance-contributions" rel="nofollow">HMRC – Rates and allowances: National Insurance contributions</a>; <a href="https://www.gov.uk/guidance/tax-free-allowances-on-property-and-trading-income" rel="nofollow">GOV.UK – Tax-free allowances on property and trading income</a>; <a href="https://www.gov.uk/expenses-if-youre-self-employed" rel="nofollow">GOV.UK – Expenses if you're self-employed</a>; <a href="https://www.gov.uk/hmrc-internal-manuals/self-assessment-legal-framework/salf303" rel="nofollow">HMRC – SALF303 Payments on account</a>; <a href="https://www.gov.uk/government/publications/fiscal-events-2026-factsheets/timely-payments-in-income-tax-self-assessment-factsheet--2" rel="nofollow">HMRC – Timely payments factsheet (Budget 2026)</a>; <a href="https://www.gov.uk/become-sole-trader/register-sole-trader" rel="nofollow">GOV.UK – Register as a sole trader</a>; <a href="https://www.gov.uk/guidance/find-out-if-and-when-you-need-to-use-making-tax-digital-for-income-tax" rel="nofollow">GOV.UK – When you need Making Tax Digital for Income Tax</a>; <a href="https://www.gov.uk/government/publications/budget-2026-overview-of-tax-legislation-and-rates-ootlar/annex-a-rates-and-allowances" rel="nofollow">HM Treasury – Budget 2026, Annex A</a>. Examples use this calculator's formula. General information, not tax advice.</p>'''

out=build(P,'Self-Employed Tax Calculator 2026/27 – Income Tax &amp; Class 4 NI',
 'How much tax self-employed in 2026/27: income tax, Class 4 NI (6%/2%), £1,000 trading allowance, payments on account and how much to set aside each month.',
 art,FAQ,form=form,calc=calc)
s=open(out,encoding='utf-8').read()
old='h=Math.min(Math.max(0,t-37700),125140-37700-(12570-p))'
assert old in s
s=s.replace(old,'h=Math.min(Math.max(0,t-37700),125140-37700)')
open(out,'w',encoding='utf-8').write(s)
add_top(out,[('By','Hong Life Calculators'),('Checked',CHK),('Sources','HMRC, GOV.UK, HM Treasury')],
 [('form','Calculator'),('figures','2026/27 rates'),('ex','Examples'),('how','How it works'),('tips','Tips and mistakes'),('faq','FAQ')],'On this page',('#examples','en'))
print(out)
