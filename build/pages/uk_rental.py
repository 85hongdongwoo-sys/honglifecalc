import sys,math; sys.path.insert(0,'/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
P='/uk/rental-income-tax-calculator.html'
CHK='3 December 2026'
def pa(ani): return max(0,12570-max(0,ani-100000)/2)
def itax(x):
    p=pa(x);t=max(0,x-p);b=min(t,37700);h=min(max(0,t-37700),125140-37700-(12570-p));a=max(0,t-b-h);return b*.2+h*.4+a*.45
def calc(o,r,e,m):
    t1=itax(o)
    pA=max(0,r-e); gA=itax(o+pA)-t1; base=min(m,pA,max(0,o+pA-pa(o+pA))); red=min(.2*base,gA); tA=max(0,gA-red); cf=max(0,m-base)
    pB=max(0,r-1000); tB=itax(o+pB)-t1
    useB = tB<tA
    return dict(pA=pA,gA=gA,red=red,tA=tA,cf=cf,pB=pB,tB=tB,best=min(tA,tB),useB=useB)
g=lambda x:f"£{x:,.0f}"
cases=[(45000,15000,2500,6000),(30000,12000,2000,4000),(60000,18000,3000,9000),(20000,3000,200,0),(95000,20000,3000,8000)]
R=[]
for c in cases:
    d=calc(*c); print(c,d)
    R.append([g(c[0]),g(c[1]),g(c[2]),g(c[3]),g(d['pA']),g(d['gA']),g(d['red']),g(d['best'])+(' (£1,000 allowance)' if d['useB'] else '')])
form='''<form class="card" id="form" onsubmit="return false"><h2>Your numbers</h2><style>.money::before{content:"£"}</style><label class="f"><span>Other income (salary, pension)</span><div class="money"><input id="o" inputmode="decimal" value="45,000"></div></label><label class="f"><span>Rent received in the year</span><div class="money"><input id="r" inputmode="decimal" value="15,000"></div></label><label class="f"><span>Allowable expenses (agent, repairs, insurance)</span><div class="money"><input id="e" inputmode="decimal" value="2,500"></div><small>Do not include mortgage interest here – enter it below.</small></label><label class="f"><span>Mortgage interest (finance costs)</span><div class="money"><input id="m" inputmode="decimal" value="6,000"></div><small>Interest only, not the capital you repay.</small></label></form>'''
calcjs='''function calc(){const o=num('o'),r=num('r'),e=num('e'),m=num('m'),t1=itax(o).tax;
 const pA=Math.max(0,r-e),gA=itax(o+pA).tax-t1,base=Math.min(m,pA,Math.max(0,o+pA-pa(o+pA))),red=Math.min(base*.2,gA),tA=Math.max(0,gA-red),cf=Math.max(0,m-base);
 const pB=Math.max(0,r-1000),tB=itax(o+pB).tax-t1,useB=tB<tA,tax=useB?tB:tA;
 const rows=useB?[['Rent',gbp(r,0)],['£1,000 property allowance (instead of expenses)',gbp(-Math.min(r,1000),0),'neg'],['Taxable profit',gbp(pB,0),'t'],['Tax due',gbp(tB,0),'t'],['Compare: claiming expenses + 20% credit',gbp(tA,0)]]
 :[['Rent',gbp(r,0)],['Allowable expenses',gbp(-e,0),'neg'],['Taxable profit (interest not deducted)',gbp(pA,0),'t'],['Tax at your rates',gbp(gA,0)],['20% finance-cost credit',gbp(-red,0),'pos'],['Tax due',gbp(tA,0),'t'],['Compare: £1,000 property allowance',gbp(tB,0)]];
 if(!useB&&cf>0)rows.push(['Interest carried forward to next year',gbp(cf,0)]);
 return big('Tax on rental income',gbp(tax,0),useB?'Cheaper option: £1,000 property allowance':'Profit '+gbp(pA,0))+kv(rows)+'<p class="note">2026/27 rates for England, Wales and Northern Ireland. From 6 April 2027 property income is taxed at 24%, 44% and 49% (Budget 2026), and the finance-cost credit is given at the property basic rate (24%).</p>'}'''
FAQ=[
("How much tax do I pay on rental income in the UK?","It depends on your other income. Rental profit is added to your salary and taxed at 20%, 40% or 45% in 2026/27. Example: with a £45,000 salary, £15,000 rent, £2,500 expenses and £6,000 mortgage interest, you pay £2,746 (£3,946 minus a £1,200 interest credit)."),
("Can I deduct mortgage interest from rental income?","Not directly. Since Section 24, individual landlords get a tax credit of 20% of the interest instead. £6,000 of interest gives a £1,200 credit. A higher-rate taxpayer still pays 40% tax on the profit before interest."),
("What is the £1,000 property allowance?","You can take £1,000 off your rent instead of claiming real expenses. If you use it, you cannot deduct any expenses and you cannot claim the 20% mortgage interest credit. The calculator works out both and shows the cheaper option."),
("Do I need to tell HMRC about rental income?","Usually yes if your rent is more than £1,000 a year. Tell HMRC by 5 October after the tax year if you do not already file a Self Assessment return. Online returns are due by 31 January."),
("What changes for landlords in April 2027?","From 6 April 2027 property income has its own rates: 24% basic, 44% higher and 49% additional in England, Wales and Northern Ireland (raised by 2 points at Budget 2026 from the 22%/42%/47% first set in Finance Act 2026). The mortgage interest credit is given at the property basic rate, so 24%."),
("When does Making Tax Digital start for landlords?","From 6 April 2026 if your qualifying income (rent plus self-employment) was over £50,000, from 6 April 2027 if over £30,000, and from 6 April 2028 if over £20,000."),
]
art='''<h2 id="ex2">Worked examples (2026/27)</h2>
<div id="examples">'''+table(['Other income','Rent','Expenses','Mortgage interest','Profit','Tax before credit','20% credit','Tax due'],R)+'''</div>
<ul><li><b>Basic-rate landlord:</b> £30,000 salary, £12,000 rent, £2,000 expenses, £4,000 interest. Profit £10,000 × 20% = £2,000. Minus £800 credit = <b>£1,200</b>.</li>
<li><b>Higher-rate landlord:</b> £60,000 salary, £18,000 rent, £3,000 expenses, £9,000 interest. Profit £15,000 × 40% = £6,000. Minus £1,800 credit = <b>£4,200</b>. Section 24 is why this is higher than tax on £6,000 of real profit.</li>
<li><b>Small rent, no mortgage:</b> £3,000 rent with £200 of costs. The £1,000 allowance beats real expenses, so tax is on £2,000.</li>
<li><b>Near £100,000:</b> profit can push you over £100,000, where you lose £1 of personal allowance for every £2. Tax then rises fast.</li></ul>
<p class="note">Calculated with this page's formula: 2026/27 rates, England, Wales and Northern Ireland, no other savings or dividend income.</p>
<h2 id="figures">2026/27 figures for landlords</h2>
'''+table(['Item','Figure','Notes'],[
['Personal allowance','£12,570','Reduced by £1 for every £2 of income over £100,000.'],
['Basic rate 20%','First £37,700 of taxable income','Taxable income is income after the personal allowance.'],
['Higher rate 40%','£37,701 to £125,140',''],
['Additional rate 45%','Over £125,140',''],
['Property allowance','£1,000 a year','Instead of expenses. No finance-cost credit if you use it.'],
['Finance-cost credit (Section 24)','20% of the lowest of: interest, property profit, income above the personal allowance','Unused interest is carried forward.'],
['From 6 April 2027','24% / 44% / 49% on property income; credit at the property basic rate (24%)','Budget 2026 (29 October 2026). England, Wales and Northern Ireland.'],
['Making Tax Digital','Over £50,000 from April 2026; over £30,000 from April 2027; over £20,000 from April 2028','Based on qualifying income.'],
])+'''
<h2 id="how">How the calculator works</h2>
<p>Example first. Salary £45,000. Rent £15,000. Expenses £2,500. Profit = 15,000 − 2,500 = <b>£12,500</b>. Your salary already uses £32,430 of the £37,700 basic-rate band. So £5,270 of the profit is taxed at 20% (£1,054) and £7,230 at 40% (£2,892): £3,946. The credit is 20% × £6,000 interest = £1,200. Tax due: <b>£2,746</b>.</p>
<ul><li><b>Profit</b> = rent − allowable expenses. Mortgage interest is not taken off.</li>
<li><b>Tax at your rates</b> = tax on (salary + profit) − tax on salary alone.</li>
<li><b>Finance-cost credit</b> = 20% × the lowest of interest, profit and income above the personal allowance.</li>
<li><b>Property allowance</b>: the calculator also tries £1,000 instead of expenses (with no credit) and uses whichever gives less tax.</li></ul>
<h2 id="tips">Common mistakes</h2>
<ul><li><b>Deducting the whole mortgage payment.</b> Only interest counts, and only through the 20% credit. Capital repayments never reduce tax.</li>
<li><b>Using the allowance with a mortgage.</b> The £1,000 allowance removes the interest credit, so it rarely helps a mortgaged landlord.</li>
<li><b>Claiming improvements as repairs.</b> Repairs that restore the property are allowable. An extension or upgrade is a capital cost.</li>
<li><b>Forgetting Scotland.</b> Scottish taxpayers have different bands. This calculator uses rest-of-UK rates.</li></ul>
<h2 id="faq" style="margin-top:22px">Rental income tax FAQ</h2>'''+''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in FAQ)+'''
<p class="note">Sources (checked '''+CHK+'''): <a href="https://www.gov.uk/government/publications/rates-and-allowances-income-tax/income-tax-rates-and-allowances-current-and-past" rel="nofollow">GOV.UK – Income Tax rates and allowances</a>; <a href="https://www.gov.uk/government/publications/income-tax-changes-to-tax-rates-for-property-and-savings-income/income-tax-changes-to-tax-rates-for-property-and-savings-income" rel="nofollow">HMRC – Changes to tax rates for property and savings income (29 Oct 2026)</a>; <a href="https://www.gov.uk/hmrc-internal-manuals/property-income-manual/pim4460" rel="nofollow">HMRC – PIM4460 property allowance and finance costs</a>; <a href="https://www.gov.uk/guidance/changes-to-tax-relief-for-residential-landlords-how-its-worked-out-including-case-studies" rel="nofollow">HMRC – Tax relief for residential landlords: how it's worked out</a>; <a href="https://www.gov.uk/guidance/income-tax-when-you-rent-out-a-property-working-out-your-rental-income" rel="nofollow">GOV.UK – Working out your rental income</a>; <a href="https://www.legislation.gov.uk/ukpga/2026/11/section/7/enacted" rel="nofollow">Finance Act 2026, section 7</a>; <a href="https://www.gov.uk/guidance/use-making-tax-digital-for-income-tax/using-making-tax-digital-for-income-tax-for-the-first-time" rel="nofollow">GOV.UK – Making Tax Digital for Income Tax</a>. Examples use this calculator's formula. Not tax advice.</p>'''
out=build(P,'Rental Income Tax Calculator UK 2026/27 – Landlord Tax & Section 24',
 'Work out tax on UK rental income for 2026/27: profit, 20% mortgage interest credit (Section 24), £1,000 property allowance and the 24%/44%/49% rates from April 2027.',
 art,FAQ,form=form,calc=calcjs)
add_top(out,[('By','Hong Life Calculators'),('Checked',CHK),('Sources','HMRC, GOV.UK, legislation.gov.uk')],
 [('form','Calculator'),('ex2','Examples'),('figures','2026/27 figures'),('how','How it works'),('tips','Common mistakes'),('faq','FAQ')],'On this page',('#examples','en'))
print(out)
