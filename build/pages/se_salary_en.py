import sys,math; sys.path.insert(0,'/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
P='/se/salary-after-tax-calculator.html'
PBB=59200
calc='''function calc(){const f=num('m')*12,K=num('k')/100,G=ga(f),ti=Math.max(0,Math.floor((f-G)/100)*100),kom=ti*K,stat=Math.max(0,ti-643000)*.2,p=PBB;
 let j=f<=.91*p?(f-G)*K:f<=3.24*p?(.91*p+.3874*(f-.91*p)-G)*K:f<=8.08*p?(1.813*p+.251*(f-3.24*p)-G)*K:(3.027*p-G)*K;j=Math.max(0,Math.min(j,kom));
 const fr=ti<40000?0:Math.min(1500,(ti-40000)*.0075),ps=Math.min(1184,Math.round(ti*.01)),tax=Math.max(0,kom+stat-j-fr)+ps,net=f-tax;
 return big('Salary after tax per month',mf(net/12),'tax '+mf(tax/12)+' a month · '+pc(tax/Math.max(1,f)))+kv([['Basic allowance (grundavdrag)',mf(G)],['Taxable income',mf(ti)],['Municipal tax',mf(kom),'neg'],['State income tax (20%)',mf(stat),'neg'],['Job tax credit (jobbskatteavdrag)',mf(j),'pos'],['Earned income reduction',mf(fr),'pos'],['Public service fee (1%)',mf(ps),'neg'],['Net per year',mf(net)]])}'''
def ga(f):
    p=PBB
    g=.423*p if f<=.99*p else .423*p+(f-.99*p)*.2 if f<=2.72*p else .77*p if f<=3.11*p else .77*p-(f-3.11*p)*.1 if f<=7.88*p else .293*p
    return min(f,math.ceil(g/100-1e-9)*100)
def net(m,K):
    f=m*12;G=ga(f);ti=max(0,math.floor((f-G)/100)*100);kom=ti*K;stat=max(0,ti-643000)*.2;p=PBB
    j=(f-G)*K if f<=.91*p else (.91*p+.3874*(f-.91*p)-G)*K if f<=3.24*p else (1.813*p+.251*(f-3.24*p)-G)*K if f<=8.08*p else (3.027*p-G)*K
    j=max(0,min(j,kom));fr=0 if ti<40000 else min(1500,(ti-40000)*.0075);ps=min(1184,round(ti*.01))
    tax=max(0,kom+stat-j-fr)+ps
    return dict(G=G,ti=ti,j=j,stat=stat,tax=tax,net=f-tax,f=f)
k=lambda x:f"SEK {x:,.0f}"
K=.3238
EX=[]
for m in [25000,35000,40000,50000,60000,80000]:
    r=net(m,K); EX.append([k(m),k(r['G']),k(r['stat']/12),k(r['j']/12),k(r['tax']/12),f"{r['tax']/r['f']*100:.1f}%",'<b>'+k(r['net']/12)+'</b>'])
n40=net(40000,K); n60=net(60000,K); n25=net(25000,K)
assert round(n40['net']/12)==31910
TAB=[['Price base amount (prisbasbelopp)','SEK 59,200'],['Income base amount (inkomstbasbelopp)','SEK 83,400'],
['State income tax','20% of taxable income above SEK 643,000'],['Break-even gross salary for state tax (under 66)','SEK 660,400 a year (about SEK 55,033 a month)'],
['Average municipal + regional tax','32.38% (20.69% municipal + 11.69% regional)'],['Lowest / highest municipality','Österåker 28.93% · Dorotea 35.65%'],
['Basic allowance (under 66)','SEK 17,400 – 45,600 depending on income'],['Job tax credit (under 66)','max 3.027 × price base amount minus basic allowance, times your tax rate'],
['Earned income reduction','0.75% of taxable income between SEK 40,000 and 240,000 (max SEK 1,500)'],
['Public pension contribution','7% of salary, fully offset by a tax reduction'],['Public service fee','1% of taxable income, max SEK 1,184'],
['Average burial fee (begravningsavgift)','0.292% (not included above)']]
FAQ=[
("What is SEK 40,000 a month after tax in Sweden in 2026?",f"About <b>SEK 31,910</b> a month at the average tax rate of 32.38%. You pay about SEK {n40['tax']/12:,.0f} a month in tax, or {n40['tax']/n40['f']*100:.1f}% of your salary. Burial fee and church fee are not included."),
("At what salary do you pay state income tax in Sweden in 2026?","When your taxable income is above SEK 643,000 a year. For people under 66 that is a gross salary of about <b>SEK 660,400 a year</b>, or SEK 55,033 a month. Only the part above the limit is taxed at 20%."),
("What is the average municipal tax in Sweden in 2026?","32.38% according to Statistics Sweden (SCB). It is 20.69% for the municipality and 11.69% for the region. The lowest is Österåker (28.93%) and the highest is Dorotea (35.65%)."),
("How much is the job tax credit (jobbskatteavdrag) in 2026?",f"It depends on your salary and tax rate. At SEK 40,000 a month and 32.38% it is about SEK {n40['j']:,.0f} a year, or SEK {n40['j']/12:,.0f} a month. It stops growing at a yearly salary of about SEK 478,300 (8.08 price base amounts)."),
("Is the 7% pension contribution taken from my net pay?","No. You pay 7% of your salary as a public pension contribution, but you get a tax reduction of the same size. So it does not change your net pay."),
("What is the public service fee?","It is the fee that pays for public radio and TV. It is 1% of your taxable income, with a maximum of SEK 1,184 a year in 2026. It is collected together with your tax."),
("Why is my payslip a little different?","Employers use Skatteverket's tax tables, which round in steps. Church fee (if you are a member) and burial fee are also taken. Your yearly final tax is what counts.")]
art=f'''<h2 id="figures">Key figures for 2026</h2>
'''+table(['Rule','2026 value'],TAB)+f'''
<h2 id="examples-h">Examples: monthly salary after tax</h2>
<div id="examples">'''+table(['Gross / month','Basic allowance (year)','State tax / month','Job tax credit / month','Total tax / month','Tax rate','Net / month'],EX)+f'''</div>
<p class="note">Calculated with this calculator at 32.38% municipal tax, for a person under 66, with no church or burial fee.</p>
<h2 id="how">How the tax is worked out</h2>
<p><b>Example first:</b> Anna earns SEK 40,000 a month (SEK 480,000 a year). Her kommun has the average rate of 32.38%.</p>
<ol><li><b>Basic allowance:</b> at her income it is SEK 17,400. Taxable income = 480,000 − 17,400 = <b>SEK 462,600</b>.</li>
<li><b>Municipal tax:</b> 462,600 × 32.38% = SEK 149,790.</li>
<li><b>State tax:</b> SEK 0, because 462,600 is below 643,000.</li>
<li><b>Job tax credit:</b> − SEK 52,390. <b>Earned income reduction:</b> − SEK 1,500.</li>
<li><b>Public service fee:</b> + SEK 1,184.</li>
<li>Total tax: <b>SEK 97,084</b> a year. Net: SEK 382,916 a year, or <b>SEK 31,910</b> a month.</li></ol>
<p>Some words explained:</p>
<ul><li><b>Basic allowance (grundavdrag)</b>: a part of your income that is not taxed. It is largest for middle incomes and falls to SEK 17,400 for high incomes.</li>
<li><b>Municipal tax (kommunalskatt)</b>: a flat rate set by your municipality and region. Most of your tax is this.</li>
<li><b>Job tax credit (jobbskatteavdrag)</b>: a discount on tax that only people who work get. It is the main reason a salary is taxed less than a pension of the same size.</li>
<li><b>State income tax (statlig inkomstskatt)</b>: an extra 20% on the part of taxable income above SEK 643,000.</li></ul>
<h3>Tips and common mistakes</h3>
<ul><li><b>Use your own kommun's rate.</b> The gap between the lowest and highest rate is over 6 points. At SEK 40,000 a month, net pay is SEK 32,775 in Österåker and SEK 31,090 in Dorotea – about SEK 1,680 a month apart.</li>
<li><b>Church fee is extra.</b> If you are a member of the Church of Sweden, about 1% more is taken. Enter it by adding it to the rate if you want an estimate.</li>
<li><b>Over 66?</b> You get a larger basic allowance and a different job tax credit. This calculator uses the rules for people under 66.</li>
<li><b>A raise above SEK 55,033 a month</b> is taxed at about 52% at the margin (32% + 20%).</li></ul>
<h2 id="faq" style="margin-top:22px">Frequently asked questions</h2>'''+''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in FAQ)+'''
<p class="note">Sources (checked 2 December 2026): <a href="https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html" rel="nofollow">Skatteverket – Belopp och procent, inkomstår 2026</a>; <a href="https://www.skatteverket.se/download/18.1522bf3f19aea8075ba55c/1766385913260/teknisk-beskrivning-skv-433-2026-utgava-36.pdf" rel="nofollow">Skatteverket – SKV 433, Teknisk beskrivning för skatteberäkning 2026</a>; <a href="https://www.scb.se/hitta-statistik/statistik-efter-amne/offentlig-ekonomi/finanser-for-den-kommunala-sektorn/kommunalskatterna/pong/statistiknyhet/kommunalskatterna-2026/" rel="nofollow">SCB – Kommunalskatterna 2026</a>; <a href="https://www.scb.se/hitta-statistik/statistik-efter-amne/offentlig-ekonomi/finanser-for-den-kommunala-sektorn/kommunalskatterna/pong/tabell-och-diagram/hogsta-och-lagsta-kommunalskatten-2026/" rel="nofollow">SCB – Highest and lowest municipal tax 2026</a>. Not tax advice.</p>'''
form='''<form class="card" id="form" onsubmit="return false"><h2>Your details</h2><label class="f"><span>Monthly salary (SEK)</span><input id="m" inputmode="decimal" value="40,000"></label><label class="f"><span>Municipal + regional tax rate (%)</span><input id="k" inputmode="decimal" value="32.38"><small>2026 average 32.38% (SCB). Lowest 28.93%, highest 35.65%. Check your kommun.</small></label></form>'''
out=build(P,'Sweden Salary After Tax 2026 – Net Pay Calculator (lön efter skatt)',
 'Swedish salary after tax 2026: SEK 40,000 a month gives about SEK 31,910 net at the 32.38% average rate. State tax above SEK 643,000, job tax credit, examples.',
 art,FAQ,form=form,calc=calc)
add_top(out,[('By','Hong Life Calculators'),('Checked','2 Dec 2026'),('Sources','Skatteverket, SCB')],
 [('form','Calculator'),('figures','Key figures 2026'),('examples-h','Examples'),('how','How it works'),('faq','FAQ')],'On this page',('#examples','en'))
print(out)
