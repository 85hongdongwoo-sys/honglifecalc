import sys; sys.path.insert(0,'/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
P='/uk/loan-calculator.html'

form='''<form class="card" id="form" onsubmit="return false"><h2>Your numbers</h2><style>.money::before{content:"£"}</style><label class="f"><span>Loan amount</span><div class="money"><input id="l" inputmode="decimal" value="10,000"></div></label><label class="f"><span>APR (%)</span><input id="r" inputmode="decimal" value="6.5"><small>Use the APR in your personal quote. The advertised “representative” APR may not be the one you get.</small></label><label class="f"><span>Term (months)</span><input id="n" inputmode="decimal" value="48"><small>3 years = 36, 4 years = 48, 5 years = 60.</small></label></form>'''

calc='''function calc(){const L=num('l'),a=num('r'),n=Math.round(num('n'));
 const nt='<p class="note">Fixed rate, equal monthly payments, first payment one month after you borrow. The APR is turned into a monthly rate as (1 + APR)<sup>1/12</sup> − 1. Fees already in the APR are not added again.</p>';
 if(L<=0)return big('Monthly repayment','–','Enter a loan amount above £0');
 if(n<1)return big('Monthly repayment','–','Enter a term of at least 1 month');
 if(a<0)return big('Monthly repayment','–','Enter an APR of 0 or more');
 const i=Math.pow(1+a/100,1/12)-1,p=i?L*i/(1-Math.pow(1+i,-n)):L/n,t=p*n;
 return big('Monthly repayment',gbp2(p),'Total '+gbp2(t))+kv([['Total interest',gbp2(t-L)],['Monthly interest rate from the APR',(i*100).toFixed(3)+'%'],['First payment: interest',gbp2(L*i)],['First payment: paying off the loan',gbp2(p-L*i),'pos'],['Number of payments',String(n)]])+nt}'''

def pay(L,apr,n):
    i=(1+apr/100)**(1/12)-1
    p=L*i/(1-(1+i)**-n) if i else L/n
    return p,p*n,p*n-L,i
def bal(L,apr,n,k):
    p,_,_,i=pay(L,apr,n); return L*(1+i)**k-p*((1+i)**k-1)/i
g=lambda x:f"£{x:,.2f}"
g0=lambda x:f"£{x:,.0f}"
rows=[]
for L,a,n in [(5000,9.9,36),(10000,6.5,36),(10000,6.5,60),(25000,8.5,84)]:
    p,t,ii,_=pay(L,a,n); rows.append([g0(L),f"{a}%",f"{n} months ({n//12} years)",g(p),g(t),g(ii)])
d=pay(10000,6.5,48); hi=pay(10000,12.9,48)
assert round(d[0],2)==236.29 and round(hi[0],2)==264.30
b24=bal(10000,6.5,48,24); saved=d[0]*24-b24
print(rows, round(d[0],2), round(d[1],2), round(hi[0],2), round(hi[2],2), round(b24,2), round(saved,2))

fig=[['Representative APR','At least 51% of people who take out the loan because of the advert must get this APR or lower','Up to 49% can be offered a higher rate. Always check your personal quote.'],
     ['Right to withdraw','14 days','You can cancel without a reason, starting the day after the agreement is made (or after you get your copy, if later). Pay back the money plus interest for the days you had it within 30 days.'],
     ['Paying off early','Allowed at any time, in full or in part','You get a rebate of interest you no longer need to pay. Your lender gives you a settlement figure.'],
     ['Early repayment charge','Up to 1% of the amount repaid early (0.5% if one year or less is left)','Only on fixed-rate loans, and only if you repay over £8,000 in any 12 months. Never more than the interest you would have paid.'],
     ['Bank of England Bank Rate','4% (raised from 3.75% on 5 November 2026)','The Bank’s main interest rate. It affects new loan rates; a fixed-rate loan you already have does not change. Next decision: 17 December 2026.']]

FAQ=[
("What is the monthly repayment on a £10,000 loan?","At 6.5% APR it is <b>£305.64</b> a month over 3 years, <b>£236.29</b> over 4 years and <b>£194.79</b> over 5 years. Total interest is £1,003, £1,342 and £1,688. A longer loan has smaller payments but costs more in total."),
("What does representative APR mean?","APR (Annual Percentage Rate) is the yearly cost of a loan, including interest and any fees you must pay. “Representative” means the lender expects at least 51% of people who take the loan from that advert to get this rate or lower. The rest can be offered more."),
("How much more would I pay if my APR is higher than advertised?","On £10,000 over 4 years, 6.5% APR costs £236.29 a month. If you are offered 12.9% instead, it is £264.30 a month, and total interest rises from £1,342 to £2,686."),
("Can I pay off a personal loan early?","Yes. You can repay all or part of it at any time. You get a rebate of future interest. Paying off our £10,000 example after 24 of 48 payments leaves about £5,314 to settle and saves about £357 of interest, before any charge. A fixed-rate lender can charge up to 1% (0.5% with a year or less left), but only if you repay more than £8,000 in 12 months."),
("Can I cancel a loan after signing?","Yes. You have 14 days to withdraw from most consumer credit agreements, without giving a reason. You must repay the money and the interest for the days you had it within 30 days of telling the lender."),
("Why isn’t the monthly rate just the APR divided by 12?","An APR already counts interest on interest over the year. So the calculator uses (1 + APR)<sup>1/12</sup> − 1. For 6.5% that is 0.526% a month, not 0.542%. Using APR ÷ 12 would overstate the payment a little (£237.15 instead of £236.29 on £10,000 over 4 years)."),
]

art='''<h2 id="figures">UK personal loan rules and figures (December 2026)</h2>
'''+table(['Item','Rule or figure','What it means'],fig)+'''
<p class="note">We don’t list lenders’ loan rates. They change often and depend on your credit record. Use the APR from your own quote.</p>
<h2 id="ex">Loan repayment examples</h2>
<div id="examples">'''+table(['Loan','APR','Term','Monthly payment','Total repaid','Total interest'],rows)+'''</div>
<ul><li>A <b>£10,000</b> loan at 6.5% APR costs <b>£305.64 a month</b> over 3 years but only £194.79 over 5 years. The 5-year loan costs £685 more in interest.</li>
<li>A <b>£5,000</b> loan at 9.9% over 3 years is <b>£160.11 a month</b>. You pay back £5,764.</li>
<li>A <b>£25,000</b> loan over 7 years at 8.5% costs almost <b>£7,926</b> in interest – nearly a third of the amount borrowed.</li></ul>
<p class="note">Worked out with this calculator’s own formula. The APRs are examples, not lender quotes.</p>
<h2 id="how">How the calculator works</h2>
<p>Example first. You borrow £10,000 at 6.5% APR over 48 months. Each month you pay <b>£236.29</b>. In the first month £52.62 of that is interest and £183.68 pays off the loan. Each month the interest part gets smaller. After 48 payments you have paid £11,342.05, so the loan cost £1,342.05.</p>
<ul><li><b>APR</b> = the yearly cost of borrowing, including interest and compulsory fees, shown as a percentage.</li>
<li><b>Monthly rate (i)</b> = (1 + APR)<sup>1/12</sup> − 1. For 6.5% APR that is about 0.526%.</li>
<li><b>Monthly payment</b> = loan × i ÷ (1 − (1 + i)<sup>−n</sup>). Here n is the number of months.</li>
<li><b>Total interest</b> = monthly payment × n − loan.</li></ul>
<p>At 0% APR the payment is simply the loan ÷ the number of months.</p>
<h2 id="tips">Tips and common mistakes</h2>
<ul><li><b>Don’t trust the headline rate.</b> The representative APR only has to go to 51% of borrowers. Get a personal quote, ideally with a soft search that doesn’t mark your credit file.</li>
<li><b>Compare total cost, not just the monthly payment.</b> A longer term lowers the payment but raises the interest.</li>
<li><b>Watch the “rate tiers”.</b> Some lenders give lower APRs for bigger loans. Check the price before you borrow more than you need.</li>
<li><b>Overpay if you can.</b> You have a legal right to repay early. If you repay £8,000 or less early in any 12 months, the lender can’t charge for it.</li>
<li><b>Changed your mind?</b> You have 14 days to withdraw. You only repay the money plus interest for those days.</li>
<li><b>Using a loan to clear credit cards?</b> Close or limit the cards, or the debt can build up again.</li></ul>
<h2 id="faq" style="margin-top:22px">Personal loan FAQ</h2>'''+''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in FAQ)+'''
<p class="note">Sources (checked 3 December 2026): <a href="https://www.fca.org.uk/publication/consultation/cp26-15.pdf" rel="nofollow">FCA CP26/15 – representative APR definition (51%)</a>; <a href="https://www.fca.org.uk/publication/policy/ps26-24.pdf" rel="nofollow">FCA PS26/24 – final CONC 3 rules, 51% test unchanged</a>; <a href="https://www.legislation.gov.uk/ukpga/1974/39/section/66A" rel="nofollow">Consumer Credit Act 1974, s.66A – right of withdrawal</a>; <a href="https://legislation.gov.uk/ukpga/1974/39/part/VII/crossheading/early-payment-by-debtor" rel="nofollow">Consumer Credit Act 1974, ss.94–95A – early repayment and compensation</a>; <a href="https://www.bankofengland.co.uk/-/media/boe/files/monetary-policy-summary-and-minutes/2026/monetary-policy-summary-and-minutes-november-2026.pdf" rel="nofollow">Bank of England – Monetary Policy Summary, November 2026</a>. Examples use this calculator’s own formula. General information, not financial advice.</p>'''

out=build(P,'Personal Loan Calculator UK 2026 – Monthly Repayments, APR & Total Cost',
 'UK personal loan monthly repayments and total interest from amount, APR and term, with £10,000 examples, representative APR and early repayment rules (2026).',
 art,FAQ,form=form,calc=calc)
add_top(out,[('By','Hong Life Calculators'),('Checked','3 December 2026'),('Sources','FCA, legislation.gov.uk, Bank of England')],
 [('form','Calculator'),('figures','Rules and figures'),('ex','Examples'),('how','How it works'),('tips','Tips and mistakes'),('faq','FAQ')],'On this page',('#examples','en'))
print(out)
