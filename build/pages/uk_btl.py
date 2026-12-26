import sys; sys.path.insert(0,'/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
P='/uk/buy-to-let-mortgage-calculator.html'

form='''<form class="card" id="form" onsubmit="return false"><h2>Your numbers</h2><style>.money::before{content:"£"}</style><label class="f"><span>Monthly rent</span><div class="money"><input id="r" inputmode="decimal" value="1,300"></div></label><label class="f"><span>Purchase price</span><div class="money"><input id="p" inputmode="decimal" value="220,000"></div></label><label class="f"><span>Interest cover ratio (%)</span><input id="icr" inputmode="decimal" value="125"><small>Each lender sets its own. 125% is what the Bank of England’s regulator calls the current industry standard; some lenders ask for more.</small></label><label class="f"><span>Stress rate (%)</span><input id="s" inputmode="decimal" value="5.5"><small>Lenders test at least 5.5%, or your rate + 2 points if higher. A fix of 5 years or more can be tested at the pay rate.</small></label><label class="f"><span>Maximum loan-to-value (%)</span><input id="ltv" inputmode="decimal" value="75"></label><label class="f"><span>Stamp Duty (England & NI)</span><select id="sd"><option value="a" selected>Additional property (+5% surcharge)</option><option value="n">Only property I will own</option></select></label></form>'''

calc='''function calc(){const r=num('r'),p=num('p'),icr=num('icr')/100,st=num('s')/100,lc=(num('ltv')||75)/100,max=icr&&st?r*12/(icr*st):0,loan=Math.min(max,p*lc),dep=Math.max(0,p-loan);
 const B=[[125000,0],[250000,.02],[925000,.05],[1500000,.10],[Infinity,.12]],add=$('sd')&&$('sd').value==='a'?.05:0;let sd=0,lo=0;for(const [hi,t] of B){if(p>lo)sd+=(Math.min(p,hi)-lo)*(t+add);lo=hi}
 return big('Max loan from rent',gbp(max,0),'LTV '+pc(p?max/p:0,0)+' of the price')+kv([['Loan after '+pc(lc,0)+' LTV cap',gbp(loan,0)],['Deposit needed',gbp(dep,0)],['Stamp Duty',gbp(Math.floor(sd),0)],['Cash needed (deposit + Stamp Duty)',gbp(dep+Math.floor(sd),0),'t'],['Gross yield',pc(p?r*12/p:0,2)],['Rent needed for a '+pc(lc,0)+' loan',gbp(p*lc*icr*st/12,0)+' a month']])}'''

BANDS=[(125000,0),(250000,.02),(925000,.05),(1500000,.10),(float('inf'),.12)]
def sdlt(p,add=.05):
    sd=0;lo=0
    for hi,t in BANDS:
        if p>lo: sd+=(min(p,hi)-lo)*(t+add)
        lo=hi
    return int(sd)
g=lambda x:f"£{x:,.0f}"
ex=[]
for r,p,icr in [(1000,180000,125),(1300,220000,125),(1300,220000,145),(1500,250000,125),(2000,350000,145)]:
    mx=r*12/(icr/100*.055); loan=min(mx,.75*p); dep=p-loan; sd=sdlt(p)
    ex.append([g(r),g(p),f"{icr}%",g(mx),g(loan),g(dep),g(sd),g(dep+sd)])
print(ex)
sdt=[[g(p),g(sdlt(p,0)),g(sdlt(p))] for p in (150000,200000,250000,300000,400000)]
print(sdt)

fig=[['Stress rate (PRA SS13/16)','At least 5.5%','or the loan rate + 2 percentage points; covers at least the first 5 years'],
     ['Fixed for 5 years or more','Can be tested at the pay rate','no stress add-on needed'],
     ['Interest cover ratio','Set by each lender','125% is the “current industry standard” per the PRA'],
     ['Portfolio landlord','4 or more mortgaged buy-to-lets','lenders must look at the whole portfolio'],
     ['Stamp Duty surcharge','+5 percentage points','on additional homes, since 31 October 2024'],
     ['Mortgage interest tax relief','20% tax credit','not a deduction from rental profit'],
     ['Property income tax (from 6 April 2027)','24% / 44% / 49%','basic / higher / additional property rates, Budget 2026'],
     ['Bank Rate','4%','raised from 3.75% on 5 November 2026']]
sdb=[['Up to £125,000','0%','5%'],['£125,001 to £250,000','2%','7%'],['£250,001 to £925,000','5%','10%'],['£925,001 to £1.5 million','10%','15%'],['Over £1.5 million','12%','17%']]

FAQ=[
("How much can I borrow on £1,300 rent for a buy-to-let?","About <b>£226,900</b> at a 125% interest cover ratio and a 5.5% stress rate: £15,600 a year ÷ (1.25 × 0.055). At 145% it falls to about £195,600. Most lenders also cap the loan at 75% of the price."),
("How is a buy-to-let mortgage calculated?","Lenders check the rent first. The yearly rent must cover the yearly interest, worked out at a stress rate, by the interest cover ratio. Maximum loan = yearly rent ÷ (ICR × stress rate). Your salary matters less than the rent."),
("What rent do I need for a £200,000 buy-to-let mortgage?","At 125% and 5.5%: £200,000 × 1.25 × 0.055 = £13,750 a year, or about <b>£1,146 a month</b>. At 145% you need about £1,329 a month."),
("What is the stamp duty on a buy-to-let in 2026?","Normal rates plus 5 percentage points. On a £220,000 buy-to-let in England that is <b>£12,900</b>: 5% of the first £125,000 (£6,250) plus 7% of the next £95,000 (£6,650). Someone buying it as their only home would pay £1,900."),
("What deposit do I need for a buy-to-let?","Usually at least 25% of the price, because most loans stop at 75% loan-to-value. If the rent is low, the rent test may allow less, so you need a bigger deposit."),
("Can I deduct mortgage interest from rental income?","Not as an expense. Individual landlords get a tax credit of 20% of the mortgage interest instead. A higher-rate taxpayer with £8,000 of interest gets £1,600 off the tax bill, not £3,200."),
("Is tax on rental income going up in 2027?","Yes. From 6 April 2027, property income in England, Wales and Northern Ireland will have its own rates: 24% basic, 44% higher and 49% additional (Budget 2026). In 2026/27 the normal 20%, 40% and 45% rates still apply."),
]

art='''<h2 id="rules">Buy-to-let rules and rates (November 2026)</h2>
'''+table(['Rule','Figure','What it means'],fig)+'''
<h2 id="examples-h">How much can I borrow? Examples</h2>
<p>Stress rate 5.5%, 75% loan-to-value cap, Stamp Duty with the 5% surcharge (England & NI).</p>
<div id="examples">'''+table(['Monthly rent','Price','ICR','Max loan from rent','Loan (75% cap)','Deposit','Stamp Duty','Cash needed'],ex)+'''</div>
<ul><li><b>£1,000 rent, £180,000 flat</b>: the rent supports £174,545, but the 75% cap allows only £135,000. Deposit £45,000.</li>
<li><b>£1,300 rent at 145% ICR</b>: the rent test gives £195,611, still above the 75% cap of £165,000.</li>
<li><b>£2,000 rent, £350,000 house at 145%</b>: the rent supports £300,940, so the 75% cap (£262,500) decides. You need £87,500 deposit plus £25,000 Stamp Duty.</li></ul>
<h3>Stamp Duty on an additional property (England & NI)</h3>
'''+table(['Price band','Normal rate','Buy-to-let / second home'],sdb)+table(['Price','Stamp Duty – only home','Stamp Duty – additional property'],sdt)+'''
<p class="note">Non-UK residents pay 2 percentage points more. Scotland (LBTT) and Wales (LTT) have their own rates.</p>

<h2 id="how">How the rent test works, in plain words</h2>
<p>Example first: rent £1,300 a month = £15,600 a year. The lender pretends your interest rate is 5.5% (the <b>stress rate</b>) and wants the rent to be 125% of the interest (the <b>interest cover ratio</b>, or ICR). So the interest can be at most £15,600 ÷ 1.25 = £12,480 a year. At 5.5%, that interest pays for a loan of £12,480 ÷ 0.055 = <b>£226,909</b>.</p>
<ul><li><b>Stress rate</b>: a higher “what if” rate, so you can still pay if rates rise. The regulator says at least 5.5%, or your rate plus 2 points.</li>
<li><b>ICR</b>: how much bigger the rent must be than the interest. 125% means £125 of rent for every £100 of interest.</li>
<li><b>LTV (loan-to-value)</b>: the loan as a share of the price. 75% LTV = 25% deposit.</li></ul>
<p>The real loan is the smaller of the rent test and the LTV cap.</p>

<h2 id="tips">Tips and common mistakes</h2>
<ul><li><b>Fix for 5 years</b>: lenders can test a 5-year fix at the real rate, so you may borrow more than with a 2-year fix.</li>
<li><b>Budget for Stamp Duty</b>: on a £220,000 buy-to-let it is £12,900, against £1,900 for someone buying their only home.</li>
<li><b>Higher-rate taxpayers</b>: only 20% relief on interest, and from April 2027 property income rates rise to 24% / 44% / 49%. Check the profit after tax, not just the gross yield.</li>
<li><b>Four or more mortgaged buy-to-lets</b> make you a portfolio landlord: expect the lender to ask about all your properties.</li></ul>
<h2 id="faq" style="margin-top:22px">Buy-to-let mortgage FAQ</h2>'''+''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in FAQ)+'''
<p class="note">Sources (checked 30 November 2026): <a href="https://www.bankofengland.co.uk/-/media/boe/files/prudential-regulation/supervisory-statement/2026/ss1316-january-2026-update.pdf" rel="nofollow">PRA SS13/16 – underwriting standards for buy-to-let mortgage contracts (January 2026 update)</a>; <a href="https://www.gov.uk/government/publications/budget-2026-overview-of-tax-legislation-and-rates-ootlar/annex-a-rates-and-allowances" rel="nofollow">HM Treasury – Budget 2026, Annex A rates</a>; <a href="https://www.gov.uk/government/publications/stamp-duty-land-tax-increase-to-the-higher-rates-of-stamp-duty-land-tax-and-to-the-single-rate-payable-by-non-natural-persons/380cf2b3-cc05-4457-9624-224485c29fb5" rel="nofollow">HMRC – higher rates of SDLT from 31 October 2024</a>; <a href="https://www.gov.uk/guidance/changes-to-tax-relief-for-residential-landlords-how-its-worked-out-including-case-studies" rel="nofollow">HMRC – tax relief for residential landlords</a>; <a href="https://www.bankofengland.co.uk/monetary-policy/the-interest-rate-bank-rate" rel="nofollow">Bank of England – Bank Rate</a>. Examples use this calculator's formula. Not mortgage advice.</p>'''

out=build(P,'Buy-to-Let Mortgage Calculator 2026 – Rent Test, Deposit & Stamp Duty',
 'How much can you borrow for a buy-to-let? Rent ÷ (ICR × 5.5% stress rate), 75% LTV cap, deposit and 2026 Stamp Duty with the 5% surcharge, with examples.',art,FAQ,form=form,calc=calc)
add_top(out,[('By','Hong Life Calculators'),('Checked','30 November 2026'),('Sources','PRA, HM Treasury, HMRC, Bank of England')],
 [('form','Calculator'),('rules','Rules and rates'),('examples-h','Examples'),('how','How the rent test works'),('tips','Tips'),('faq','FAQ')],'On this page',('#examples','en'))
print(out)
