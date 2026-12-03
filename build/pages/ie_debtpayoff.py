import sys; sys.path.insert(0,'/home/claude/honglifecalc/build')
from enrich_lib import build, table, faq_html, add_top
P='/ie/debt-payoff-calculator.html'
CHK='3 December 2026'

calc='''function calc(){const B=Math.max(0,num('B')),i=Math.max(0,num('a'))/1200,p=Math.max(0,num('p'));
 if(!B)return big(O.mo,'0','Enter your balance');
 const p24=i?B*i/(1-Math.pow(1+i,-24)):B/24;
 const sim=q=>{if(q<=B*i)return null;let b=B,k=0,ti=0;while(b>0.005&&k<1200){const x=b*i;ti+=x;b=b+x-q;k++}return [k,ti]};
 const r=sim(p);
 if(!r)return big(O.mo,O.never,O.min+': '+mf(B*i+1)+' a month')+kv([['Interest added each month now',mf(B*i),'neg'],[O.p24,mf(p24)]]);
 const opts=[p,p+25,p+50,p+100].map(q=>{const s=sim(q);return [mf(q),nn(s[0],0)+' months',mf(s[1])]});
 return big(O.mo,nn(r[0],0),nn(Math.floor(r[0]/12),0)+' yr '+nn(r[0]%12,0)+' mo · '+O.tint+': '+mf(r[1]))+kv([[O.tint,mf(r[1]),'neg'],[O.tot,mf(B+r[1])],['Interest in the first month',mf(B*i)],[O.p24,mf(p24)]])+tb(['Monthly payment','Time to clear','Total interest'],opts)+'<p class="note">Assumes a fixed rate, interest charged monthly and no new spending or fees.</p>'}'''

def sim(B,a,p):
    i=a/1200;b=B;k=0;ti=0
    if p<=B*i: return None
    while b>0.005 and k<1200:
        x=b*i;ti+=x;b=b+x-p;k+=1
    return k,ti
eur=lambda x:f"€{x:,.0f}" if abs(x)>=100 else f"€{x:,.2f}"
def ym(k): return f"{k//12} yr {k%12} mo" if k>=12 else f"{k} mo"
ex=[('Credit card (CCPC example)',1000,17,50),('Credit card (CCPC example)',1000,17,100),('Credit card',4500,16,180),('Credit card',4500,16,250),('Personal loan at the average new rate',10000,7.44,300),('Credit union loan at the 1%-a-month cap',5000,12.68,200)]
rows=[]
for lab,B,a,p in ex:
    k,ti=sim(B,a,p); rows.append([lab,eur(B),f'{a}%'.replace('.0%','%'),eur(p),f'{k} ({ym(k)})',eur(ti)])
print(rows)
d=sim(4500,16,180); d2=sim(4500,16,250)
cu=(1.01**12-1)*100
print(cu)

fig=[['Average rate on new consumer loans (Sept 2026)','7.44%','Central Bank of Ireland retail interest rate statistics. Floating-rate loans averaged 8.14%, fixed-rate 5.69%.'],
     ['Credit union loan interest cap','1% a month','The law caps credit union loan interest at 1% a month on the balance (about 12.68% a year when compounded monthly).'],
     ['Licensed moneylender cap','1% a week, 48% a year (simple interest)','Set by the Consumer Protection (Regulation of Credit Agreements) Act 2022. Running accounts: 2.83% a month.'],
     ['Loan statements','at least every 12 months','Under the Consumer Protection Code, lenders must show the interest charged and the balance.'],
     ['Free help','MABS – 0818 07 2000','The State’s free, confidential money advice service.']]

FAQ=[
("How long will it take to pay off my credit card?",f"It depends on the balance, rate and payment. €4,500 at 16% APR with €180 a month takes <b>{d[0]} months</b> ({ym(d[0])}) and costs {eur(d[1])} in interest. Paying €250 a month cuts it to {d2[0]} months and {eur(d2[1])} interest."),
("How long does it take to pay off €1,000 on a credit card?","The CCPC gives this example: €1,000 at 17% interest paying €50 a month takes about two years. Paying €100 a month clears it in 11 months. This calculator gives the same result: 24 months and 11 months."),
("What is the minimum payment to clear my debt?","You must pay more than the interest added each month, or the balance never goes down. On €4,500 at 16%, interest is €60 in the first month, so you need to pay more than that. To be debt-free in 24 months you need about €220 a month."),
("Should I pay the highest interest debt first?","Paying the highest rate first (the avalanche method) saves the most interest. Paying the smallest balance first (the snowball method) gives quick wins and can keep you motivated. Either way, keep paying at least the minimum on every debt."),
("What interest rate can a credit union charge?","A credit union loan can’t charge more than 1% a month on the balance. That is about 12.68% a year when it adds up monthly. Licensed moneylenders are capped at 1% a week and 48% a year simple interest."),
("Where can I get free help with debt in Ireland?","MABS, the State’s money advice service, is free and confidential. You can call 0818 07 2000 or contact your local MABS office."),
]

art=f'''<h2 id="figures">Irish rates and rules to know (2026)</h2>
'''+table(['Item','Figure','What it means'],fig)+f'''
<h2 id="ex">Payoff examples</h2>
<div id="examples">'''+table(['Debt','Balance','Rate (APR)','Monthly payment','Months to clear','Total interest'],rows)+f'''</div>
<ul><li><b>€4,500 at 16%, €180 a month</b>: {d[0]} months and {eur(d[1])} interest. Adding €70 a month saves {eur(d[1]-d2[1])} and {d[0]-d2[0]} months.</li>
<li><b>€1,000 at 17%</b>: €50 a month takes 2 years; €100 a month takes 11 months and costs less than half the interest.</li>
<li><b>€10,000 at 7.44%</b> (the average new consumer loan rate) at €300 a month: {sim(10000,7.44,300)[0]} months.</li></ul>
<p class="note">The 16% card rate is an example, not a quote from a lender. 12.68% is the 1%-a-month cap shown as a yearly rate. All results use this calculator’s formula.</p>
<h2 id="how">How the calculator works</h2>
<p>Take €4,500 at 16% a year and a €180 payment. The monthly rate is 16% ÷ 12 = 1.33%. In the first month, interest is €4,500 × 1.33% = <b>€60</b>. Your €180 payment covers that €60, and the other <b>€120</b> reduces the balance to €4,380. Next month the interest is a little smaller, so more of your payment goes to the debt. The calculator repeats this until the balance reaches zero.</p>
<ul><li><b>APR</b> (annual percentage rate): the yearly cost of the credit, shown as a percentage.</li>
<li><b>Interest each month</b> = balance × APR ÷ 12.</li>
<li><b>Payment for 24 months</b> uses the standard loan formula: balance × r ÷ (1 − (1 + r)<sup>−24</sup>), where r is the monthly rate.</li></ul>
<h2 id="tips">Tips and common mistakes</h2>
<ul><li><b>Only paying the minimum</b> keeps you in debt for years, because most of the payment goes on interest.</li>
<li><b>Stop adding new spending</b> to the card you are clearing, or the payoff date keeps moving.</li>
<li><b>Check for a cheaper loan.</b> A credit union loan (capped at 1% a month) can cost less than a high-rate card.</li>
<li><b>Talk to your lender early</b> if you can’t make a payment, and contact MABS for free help.</li></ul>
'''+faq_html(FAQ,'Frequently asked questions').replace('<h2 style="margin-top:22px">','<h2 id="faq" style="margin-top:22px">',1)+f'''
<p class="note">Sources (checked {CHK}): <a href="https://centralbank.ie/statistics/data-and-analysis/credit-and-banking-statistics/retail-interest-rates" rel="nofollow">Central Bank of Ireland – Retail interest rates</a>; <a href="https://www.irishstatutebook.ie/eli/2022/act/13/section/9/enacted/en/html" rel="nofollow">Consumer Protection (Regulation of Credit Agreements) Act 2022, s.9</a>; <a href="https://www.centralbank.ie/regulation/industry-market-sectors/high-cost-credit-providers" rel="nofollow">Central Bank – High cost credit providers</a>; <a href="https://www.citizensinformation.ie/en/money-and-tax/personal-finance/banking/credit-unions/" rel="nofollow">Citizens Information – Credit unions</a>; <a href="https://www.ccpc.ie/consumers/money/credit-cards/credit-card-debt/" rel="nofollow">CCPC – Credit card debt</a>; <a href="https://www.mabs.ie/en/" rel="nofollow">MABS</a>. Estimates only, not financial advice.</p>'''

out=build(P,'Debt Payoff Calculator Ireland 2026 – How Long to Clear a Credit Card',
 'How long will it take to pay off your credit card or loan in Ireland? Months to clear, total interest and the payment to be debt-free in 24 months, with 2026 examples.',
 art,FAQ,calc=calc)
add_top(out,[('By','Hong Life Calculators'),('Checked',CHK),('Sources','Central Bank of Ireland, CCPC, MABS')],
 [('form','Calculator'),('figures','Irish rates & rules'),('ex','Examples'),('how','How it works'),('tips','Tips'),('faq','FAQ')],'On this page',('#examples','en'))
print(out)
