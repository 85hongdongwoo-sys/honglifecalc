import sys; sys.path.insert(0,'/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
P='/ca/debt-payoff-calculator.html'
D='November 29, 2026'
form='''<form class="card" id="form" onsubmit="return false"><h2>Your numbers</h2><label class="f"><span>Current balance ($)</span><input id="B" inputmode="decimal" value="7,000"></label><label class="f"><span>Interest rate / APR (%)</span><input id="a" inputmode="decimal" value="20.99"><small>The annual rate on your statement. Many credit cards charge about 20% on purchases.</small></label><label class="f"><span>Monthly payment ($)</span><input id="p" inputmode="decimal" value="280"></label><label class="f"><span>Extra payment to compare ($ per month)</span><input id="x" inputmode="decimal" value="50"></label></form>'''
calc='''function calc(){const B=num('B'),A=num('a'),i=A/1200,p=num('p'),X=Math.max(0,num('x'));
 if(B<=0)return big('Months to pay off','—','Enter your balance');
 const sim=pp=>{let b=B,k=0,ti=0;if(pp<=B*i)return null;while(b>0.005&&k<1200){const t=b*i;ti+=t;b=b+t-pp;k++}return {k,ti}};
 const ym=k=>{const y=Math.floor(k/12),m=k%12;return (y?y+(y>1?' years':' year'):'')+(y&&m?' ':'')+(m?m+(m>1?' months':' month'):'')};
 const p24=i?B*i/(1-Math.pow(1+i,-24)):B/24,p36=i?B*i/(1-Math.pow(1+i,-36)):B/36,r=sim(p);
 const warn=A>35?'<p class="note">An APR over 35% is above Canada’s criminal interest rate limit (Criminal Code s. 347).</p>':'';
 if(!r)return big('Months to pay off','Never','This payment does not cover the interest')+kv([['Interest in the first month',mf(B*i),'neg'],['Pay at least',mf(B*i+1)+' to start reducing the balance'],['Payment to be debt-free in 2 years',mf(p24)],['Payment to be debt-free in 3 years',mf(p36)]])+warn;
 const e=X>0?sim(p+X):null,d=new Date();d.setMonth(d.getMonth()+r.k);
 return big('Months to pay off',nn(r.k,0),ym(r.k)+' · debt-free around '+d.toLocaleDateString('en-CA',{month:'long',year:'numeric'}))+kv([['Total interest',mf(r.ti),'neg'],['Total you pay',mf(B+r.ti),'t'],['Interest in the first month',mf(B*i)]].concat(e?[['With '+mf(X)+' more per month',ym(e.k)+', interest '+mf(e.ti),'pos'],['Interest saved',mf(r.ti-e.ti),'pos']]:[]).concat([['Payment to be debt-free in 2 years',mf(p24)],['Payment to be debt-free in 3 years',mf(p36)]]))+warn+'<p class="note">Assumes the rate stays the same, no new purchases or fees, and interest charged monthly at APR ÷ 12. The last payment is smaller.</p>'}'''
def sim(B,a,p):
    i=a/1200;b=B;k=0;ti=0
    if p<=B*i: return None
    while b>0.005 and k<1200:
        t=b*i;ti+=t;b=b+t-p;k+=1
    return k,ti
M=lambda x:f"${x:,.2f}"
ym=lambda k:(f"{k//12} yr " if k//12 else '')+(f"{k%12} mo" if k%12 else '')
cases=[('Credit card (FCAC example)',2000,18,60),('Credit card',7000,20.99,210),('Credit card',7000,20.99,280),('Credit card, +$50/month',7000,20.99,330),('Store card',5000,29.99,200),('Line of credit',15000,9.99,400)]
rows=[]
for lab,B,a,p in cases:
    k,ti=sim(B,a,p); print(lab,B,a,p,k,ti)
    rows.append([lab,f"${B:,}",f"{a}%",f"${p:,}",f"{k} ({ym(k).strip()})",M(ti)])
ex='<div id="examples">'+table(['Debt','Balance','APR','Monthly payment','Months','Total interest'],rows)+'</div>'
k1,t1=sim(7000,20.99,280);k2,t2=sim(7000,20.99,330)
figs=table(['Rule or rate','Figure','What it means for you'],[
 ['Criminal interest rate limit','35% APR','Since January 1, 2025, lending at an annual rate above 35% is a criminal offence.'],
 ['Credit card grace period','At least 21 days','No interest on new purchases if you pay the full balance by the due date. There is no grace period on cash advances.'],
 ['Quebec minimum payment','5% of the balance','Cards issued in Quebec from August 1, 2019 must require at least 5% each month (older cards: 5% since August 1, 2025).'],
 ['Bank of Canada policy rate','2.50%','The Bank of Canada’s key interest rate, raised on October 28, 2026. It affects what banks charge, but your card’s rate is set in your card agreement.']])
FAQ=[
("How long will it take to pay off $7,000 on a credit card?",f"At 20.99% APR, paying $280 a month takes {k1} months ({ym(k1).strip()}) and costs {M(t1)} in interest. Paying $330 a month cuts it to {k2} months and {M(t2)} of interest."),
("Why does paying only the minimum take so long?","Most of a small payment goes to interest. FCAC’s example: a $2,000 balance at 18% with $60 payments takes 3 years and 11 months and costs $793 in interest. This calculator gives the same result: 47 months and $793.44."),
("How much do I need to pay to clear my debt in 2 years?","Use the “debt-free in 2 years” line in the calculator. For $7,000 at 20.99% it is about $360 a month; for 3 years about $264."),
("Should I pay off the highest interest rate or the smallest balance first?","Paying the highest rate first (the avalanche method) saves the most interest. Paying the smallest balance first (the snowball method) gives quick wins that help some people keep going. Either way, keep paying at least the minimum on every debt."),
("What is the maximum interest rate allowed in Canada?","35% APR. The criminal interest rate was lowered to 35% on January 1, 2025."),]
art='''<h2 id="rules">Key rules and rates in Canada</h2>
'''+figs+'''
<h2 id="ex">Worked examples (calculator results)</h2>
'''+ex+'''
<p class="note">Monthly interest = APR ÷ 12. Rates are examples, not offers.</p>
<h2 id="how">How the payoff time is worked out</h2>
<p><b>Example first:</b> you owe $7,000 at 20.99%. Each month the interest is 20.99% ÷ 12 ≈ 1.75% of what you owe. In month 1 that is about $122.44. If you pay $280, only about $157.56 reduces the balance. Next month the interest is a bit smaller, so a bit more goes to the debt. Repeat until the balance reaches zero: <b>'''+str(k1)+''' months</b>.</p>
<ul><li><b>APR</b> (annual percentage rate) is the yearly interest rate. Divide by 12 for the monthly rate.</li>
<li>If your payment is less than the monthly interest, the balance never goes down.</li>
<li>Your card may work out interest slightly differently (for example on a daily balance), so your statement can differ by a few dollars.</li></ul>
<h2 id="tips">Ways to get out of debt faster</h2>
<ul><li><b>Pay a fixed amount, not the minimum.</b> The minimum shrinks as the balance shrinks, which stretches the debt out for years.</li>
<li><b>Stop adding new purchases</b> to the card you are paying off.</li>
<li><b>Ask about a lower rate.</b> A low-rate card, balance transfer or line of credit can cut interest — check the fees and when the promotional rate ends.</li>
<li><b>Use windfalls.</b> A tax refund or bonus paid straight onto the highest-rate debt saves the most interest.</li>
<li><b>Get free help.</b> Non-profit credit counselling can set up a repayment plan if payments feel unmanageable.</li></ul>
<h2 id="faq" style="margin-top:22px">FAQ</h2>'''+''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in FAQ)+f'''
<p class="note">Sources (checked {D}): <a href="https://www.canada.ca/en/financial-consumer-agency/services/credit-cards/pay-off-credit-card.html" rel="nofollow">FCAC – Paying off your credit card</a>; <a href="https://www.canada.ca/en/financial-consumer-agency/services/credit-cards/credit-card-work.html" rel="nofollow">FCAC – How credit cards work</a>; <a href="https://laws-lois.justice.gc.ca/eng/acts/c-46/section-347.html" rel="nofollow">Criminal Code s. 347</a>; <a href="https://www.opc.gouv.qc.ca/en/consumer/good-service/credit-collection-of-debts-and-personal-finances/credit-card/payment/minimum-payment" rel="nofollow">Office de la protection du consommateur – Minimum payment</a>; <a href="https://www.bankofcanada.ca/2026/10/fad-press-release-2026-10-28/" rel="nofollow">Bank of Canada – October 28, 2026 rate announcement</a>. Estimates only — not financial advice.</p>'''
out=build(P,'Debt Payoff Calculator Canada 2026 – How Long to Pay Off a Credit Card',
 'How many months to pay off a credit card or loan in Canada, total interest, the payment to be debt-free in 2 or 3 years, and how much extra payments save.',art,FAQ,form=form,calc=calc)
add_top(out,[('By','Hong Life Calculators'),('Checked',D),('Sources','FCAC, Criminal Code, OPC Québec, Bank of Canada')],
 [('form','Calculator'),('rules','Rules and rates'),('ex','Examples'),('how','How it works'),('tips','Pay off faster'),('faq','FAQ')],'On this page',('#examples','en'))
print(out)
