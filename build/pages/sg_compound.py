import sys; sys.path.insert(0,'/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
P='/sg/compound-interest-calculator.html'
def fv(P0,m,r,y):
    i=r/1200;n=y*12;g=(1+i)**n;return P0*g+(m*(g-1)/i if i else m*n), P0+m*n
d=lambda x:f"${x:,.0f}"
cases=[('Default: $13,000 + $260 a month',13000,260,2.5,10),('$10,000 lump sum at OA rate',10000,0,2.5,20),('$10,000 lump sum at SA/MA/RA rate',10000,0,4,20),
       ('$500 a month at 2.5%',0,500,2.5,30),('$500 a month at 4%',0,500,4,30),('$1,000 a month at 6%',0,1000,6,10)]
ex=[]
for lab,P0,m,r,y in cases:
    f,dep=fv(P0,m,r,y); ex.append([lab,f"{r}%",f"{y} years",d(dep),d(f-dep),d(f)])
print(ex)
assert round(fv(13000,260,2.5,10)[0])==52093
fig=[['Ordinary Account (OA)','2.5% a year','Used for housing, insurance, investment and education. 2.5% is the legal minimum.'],
     ['Special, MediSave and Retirement Accounts','4% a year','The 4% floor now applies until 31 December 2027.'],
     ['Extra interest, below age 55','+1% on the first $60,000','Of combined balances; at most $20,000 of it from the OA.'],
     ['Extra interest, age 55 and above','+2% on the first $30,000, +1% on the next $30,000','At most $20,000 of the first $30,000 from the OA.'],
     ['HDB concessionary loan rate','2.6% a year','0.1% above the OA rate.']]
FAQ=[
("How much will $500 a month grow with compound interest?","At 2.5% a year for 30 years, $500 a month ($180,000 in total) grows to about <b>$267,684</b>. At 4% it grows to about <b>$347,025</b>. The extra 1.5% a year adds almost $80,000."),
("What is the CPF interest rate now?","From 1 October to 31 December 2026: <b>2.5%</b> for the Ordinary Account and <b>4%</b> for the Special, MediSave and Retirement Accounts. Members get up to 1% extra (2% from age 55) on the first part of their balances. The government has extended the 4% floor to the end of 2027."),
("What is compound interest, simply?","You earn interest on your money and also on interest you already earned. $10,000 at 4% earns $400 in year one; in year two you earn 4% on $10,400. With this calculator (interest added monthly), $10,000 at 4% becomes about $22,226 after 20 years, instead of $18,000 with simple interest."),
("How long does it take to double my money?","Divide 72 by the interest rate (the “rule of 72”). At 6% it takes about 12 years: $10,000 grows to about $20,508 in 12 years with monthly compounding. At 2.5% it takes about 28 years."),
("Monthly or yearly compounding – does it matter?","A little. This calculator adds interest every month, which gives slightly more than once a year at the same rate. The interest rate matters much more than how often it is added."),
("Is the result after inflation?","No. The numbers are in today’s dollars plus interest. Prices also rise over time, so the real buying power of the final balance is lower."),
]
art='''<h2 id="cpf">CPF interest rates (1 October – 31 December 2026)</h2>
'''+table(['Account','Rate','What it means'],fig)+'''
<p class="note">CPF rates are reviewed every quarter. The OA rate follows the 3-month average of major local banks’ interest rates (minimum 2.5%). The SA/MA/RA rate follows the 12-month average yield of 10-year Singapore Government Securities plus 1% (minimum 4%).</p>
<h2 id="ex">Compound interest examples</h2>
<div id="examples">'''+table(['Case','Rate','Time','You put in','Interest earned','Final balance'],ex)+'''</div>
<ul><li><b>$10,000 for 20 years.</b> At the OA rate (2.5%) it grows to about $16,479. At 4% it grows to about $22,226 – almost twice as much interest.</li>
<li><b>Regular saving wins.</b> $260 a month adds $31,200 of your own money over 10 years. With $13,000 to start and 2.5% interest, you end with about $52,093.</li>
<li><b>Time is the strongest lever.</b> In the $500-a-month example at 4%, interest ($167,025) is almost as big as everything you paid in ($180,000).</li></ul>
<p class="note">Calculated with this calculator’s formula (monthly compounding, deposits at the end of each month) on 4 December 2026. These are examples, not CPF statements.</p>
<h2 id="how">How it works</h2>
<ul><li><b>Interest rate</b> is the % you earn per year. The calculator divides it by 12 and adds interest every month.</li>
<li><b>Compound</b> means interest is added to your balance, so next month you earn interest on it too.</li>
<li>Formula: <b>final balance = P × (1 + i)<sup>n</sup> + m × ((1 + i)<sup>n</sup> − 1) ÷ i</b>, where P is the starting amount, m the monthly deposit, i the yearly rate ÷ 12 and n the number of months.</li>
<li><b>Total deposited</b> = starting amount + monthly deposit × months. <b>Interest earned</b> = final balance − total deposited.</li></ul>
<h2 id="tips">Tips and common mistakes</h2>
<ul><li><b>Use the right rate.</b> A bank’s “up to” rate often needs salary crediting or card spending. Use the rate you will really get.</li>
<li><b>Start early.</b> Ten extra years can matter more than a higher deposit.</li>
<li><b>CPF extra interest</b> is not in this calculator. If your balances are below the limits, your real CPF return is higher than 2.5% or 4%.</li>
<li><b>Investments are not savings.</b> A 6% return is possible over long periods but not guaranteed, and values can fall.</li></ul>
<h2 id="faq" style="margin-top:22px">Compound interest FAQ</h2>'''+''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in FAQ)+'''
<p class="note">Sources (checked 4 December 2026): <a href="https://www.cpf.gov.sg/service/article/what-are-the-cpf-interest-rates" rel="nofollow">CPF Board – What are the CPF interest rates?</a>; <a href="https://www.cpf.gov.sg/member/infohub/news/news-releases/government-extends-4-per-cent-interest-rate-floor-on-special-medisave-and-retirement-account-monies-until-31-december-2027" rel="nofollow">CPF Board – 4% floor extended until 31 December 2027 (22 September 2026)</a>; <a href="https://www.cpf.gov.sg/service/article/how-are-cpf-interest-rates-determined" rel="nofollow">CPF Board – How are CPF interest rates determined?</a>. Examples use this calculator’s own formula. General information, not financial advice.</p>'''
out=build(P,'Compound Interest Calculator Singapore 2026 – Savings & CPF Rates',
 'See how savings grow with monthly deposits and compound interest in Singapore. With current CPF rates (OA 2.5%, SA/MA/RA 4%, Oct–Dec 2026) and worked examples.',
 art,FAQ)
add_top(out,[('By','Hong Life Calculators'),('Checked','4 December 2026'),('Source','CPF Board')],
 [('form','Calculator'),('cpf','CPF interest rates'),('ex','Examples'),('how','How it works'),('tips','Tips and mistakes'),('faq','FAQ')],'On this page',('#out','en'))
print(out)
