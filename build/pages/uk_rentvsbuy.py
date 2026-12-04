import sys; sys.path.insert(0,'/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
def rvb(pr,dp,mr,rent,yrs,app,own,inv,fix=True):
    L=pr*(1-dp/100);i=mr/1200;pay=L*i/(1-(1+i)**-300) if i else L/300
    bal=L;port=pr*dp/100;home=pr;ri=(1+inv/100)**(1/12)-1
    for k in range(int(yrs*12)):
        pk=pay if (k<300 or not fix) else 0
        bal=bal*(1+i)-pay if (k<300 or not fix) else 0
        o=home*own/1200;port=port*(1+ri)+(pk+o-rent);home*=(1+app/100)**(1/12)
        if k%12==11: rent*=1+app/100
    buy=home-max(0,bal);return buy,port,pay
def sdlt(p,ftb=False):
    if ftb and p<=500000: return max(0,p-300000)*.05
    t=0;lo=0
    for hi,r in [(125000,0),(250000,.02),(925000,.05),(1500000,.10),(1e18,.12)]:
        if p>lo: t+=(min(p,hi)-lo)*r
        lo=hi
    return t
P='/uk/rent-vs-buy-calculator.html'

calc='''function calc(){const pr=num('pr'),L=pr*(1-num('dp')/100),i=num('mr')/1200,pay=i?L*i/(1-Math.pow(1+i,-300)):L/300;let bal=L,port=pr*num('dp')/100,rent=num('rent'),home=pr;const ri=Math.pow(1+num('inv')/100,1/12)-1;
 for(let k=0;k<num('yrs')*12;k++){const pk=k<300?pay:0;bal=k<300?bal*(1+i)-pay:0;const own=home*num('own')/1200;port=port*(1+ri)+(pk+own-rent);home*=Math.pow(1+num('app')/100,1/12);if(k%12===11)rent*=1+num('app')/100}
 const sd=p=>{let t=0,lo=0;for(const [hi,r] of [[125000,0],[250000,.02],[925000,.05],[1500000,.1],[Infinity,.12]]){if(p>lo)t+=(Math.min(p,hi)-lo)*r;lo=hi}return t},ftb=pr<=500000?Math.max(0,pr-300000)*.05:sd(pr);
 const buy=home-Math.max(0,bal),w=buy>=port;return big(w?O.wbuy:O.wrent,mf(Math.abs(buy-port)),O.after.replace('{n}',num('yrs')))+kv([[O.buy,mf(buy),w?'pos':''],[O.rent,mf(port),w?'':'pos'],[O.pay,mf(pay)]])+'<p class="note">Stamp duty on this price in England and Northern Ireland: <b>'+mf(sd(pr))+'</b> for a home mover, <b>'+mf(ftb)+'</b> for a first-time buyer (no other home owned). Stamp duty and other buying and selling costs (legal fees, survey, estate agent) are not taken off above.</p>'}'''

g=lambda x:f"£{x:,.0f}"
cases=[('Default: £1,400 rent, stay 10 years',(320000,20,4.5,1400,10,3,1.5,6)),
       ('Stay only 2 years',(320000,20,4.5,1400,2,3,1.5,6)),
       ('Cheaper rent: £1,100',(320000,20,4.5,1100,10,3,1.5,6)),
       ('Mortgage rate 5.5% instead of 4.5%',(320000,20,5.5,1400,10,3,1.5,6)),
       ('House prices and rent grow only 1% a year',(320000,20,4.5,1400,10,1,1.5,6))]
ex=[]
for lab,a in cases:
    b,p,pay=rvb(*a); d=b-p
    ex.append([lab,g(pay),g(b),g(p),('Buying by ' if d>=0 else 'Renting by ')+g(abs(d))])
print(ex)
assert round(rvb(*cases[0][1])[0])==244048

sd=[['Up to £125,000','0%','0% up to £300,000'],['£125,001 – £250,000','2%','0% up to £300,000'],['£250,001 – £925,000','5%','5% on £300,001 – £500,000; no relief above £500,000'],['£925,001 – £1.5 million','10%','No relief'],['Above £1.5 million','12%','No relief']]
sdx=[[g(p),g(sdlt(p)),g(sdlt(p,True))] for p in (250000,320000,450000,500000)]
print(sdx)
FAQ=[
("Is it better to rent or buy in the UK?","It depends mostly on how long you stay. With a £320,000 home, 20% deposit, 4.5% mortgage and £1,400 rent, buying leaves you about <b>£80,900</b> better off after 10 years. After only 2 years the lead is about £12,700, and stamp duty plus moving costs can eat most of that."),
("How much stamp duty will I pay?","In England and Northern Ireland, a home mover pays 0% up to £125,000, 2% up to £250,000 and 5% up to £925,000. On £320,000 that is <b>£6,000</b>. A first-time buyer pays nothing up to £300,000 and 5% on the part up to £500,000, so <b>£1,000</b> on £320,000. Scotland and Wales have their own taxes."),
("How many years do I need to stay for buying to pay off?","There is no fixed number. Buying has big one-off costs (stamp duty, solicitor, survey, estate agent), so short stays rarely pay off. Try 2, 5 and 10 years in the calculator and compare the gap with those costs. With our default numbers buying is £12,700 ahead after 2 years and £34,700 ahead after 5 years."),
("What interest rate should I use?","The rate in your mortgage offer. The Bank of England’s Bank Rate is 4% (raised from 3.75% on 5 November 2026). Mortgage rates are set by lenders and are usually different, so use a real quote."),
("Why does the renter end up with investments?","To be fair, the renter keeps the deposit and invests it, and also invests any money saved each month because renting is cheaper than owning. If renting costs more, the renter takes money out instead."),
("What happens after the 25-year mortgage ends?","The mortgage payment stops after 300 months. From then on the owner only pays the ownership costs, while the renter still pays rent. Longer stays therefore usually favour buying."),
]
art='''<h2 id="ex">Rent vs buy examples</h2>
<p>All examples: £320,000 home, 20% deposit, 25-year repayment mortgage, ownership costs 1.5% a year, renter’s investments grow 6% a year, home prices and rent grow 3% a year (unless the row says otherwise).</p>
<div id="examples">'''+table(['Case','Mortgage payment','Home equity (buying)','Investments (renting)','Better off'],ex)+'''</div>
<ul><li><b>Time matters most.</b> After 10 years buying is ahead by about £80,900. After 2 years the gap is only about £12,700, before about £6,000 of stamp duty (home mover) and other moving costs.</li>
<li><b>Cheaper rent helps renters.</b> At £1,100 rent the gap shrinks to about £25,800.</li>
<li><b>Slow house prices can flip it.</b> If prices and rent grow only 1% a year, renting is ahead by about £9,500.</li></ul>
<p class="note">Calculated with this calculator’s formula on 4 December 2026.</p>
<h2 id="stamp">Stamp duty in England and Northern Ireland</h2>
'''+table(['Price band','Home mover','First-time buyer'],sd)+'''
'''+table(['Home price','Stamp duty – home mover','Stamp duty – first-time buyer'],sdx)+'''
<p class="note">For your only home. If you will own another home, you usually pay 5% more on top. Non-UK residents usually pay 2% more. Scotland uses LBTT and Wales uses LTT instead.</p>
<h2 id="how">How the calculator works</h2>
<ul><li><b>Buying:</b> you pay the deposit, then a 25-year repayment mortgage. Each month the home value grows. At the end you own the home value minus what you still owe. This is your <b>home equity</b>.</li>
<li><b>Renting:</b> you keep the deposit and invest it. Each month, if owning (mortgage + ownership costs) costs more than rent, the difference is invested. If rent costs more, the difference comes out.</li>
<li><b>Ownership costs</b> are things only owners pay: repairs, buildings insurance, service charges. Enter them as a % of the home value per year. Council tax is paid by renters too, so leave it out.</li>
<li><b>Compare</b> home equity with the renter’s investments. The bigger one wins.</li>
<li>Not included: stamp duty, legal fees, survey, estate agent fees, tax on investment gains. Investments in an ISA are usually tax-free.</li></ul>
<h2 id="tips">Tips and common mistakes</h2>
<ul><li><b>Forgetting one-off costs.</b> Stamp duty is shown in the results. Add solicitor, survey and moving costs yourself.</li>
<li><b>Too-high growth.</b> Try 1–2% house price growth as well as 3%, to see a cautious case.</li>
<li><b>Ignoring repairs.</b> A new boiler or roof costs thousands. Put a realistic figure in “Ownership costs” and try a higher one too.</li>
<li><b>Not investing the difference.</b> Renting only wins if you really invest the deposit and monthly savings.</li></ul>
<h2 id="faq" style="margin-top:22px">Rent or buy FAQ</h2>'''+''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in FAQ)+'''
<p class="note">Sources (checked 4 December 2026): <a href="https://www.gov.uk/stamp-duty-land-tax/residential-property-rates" rel="nofollow">GOV.UK – Stamp Duty Land Tax residential rates and first-time buyer relief</a>; <a href="https://www.bankofengland.co.uk/-/media/boe/files/monetary-policy-summary-and-minutes/2026/monetary-policy-summary-and-minutes-november-2026.pdf" rel="nofollow">Bank of England – Monetary Policy Summary, November 2026 (Bank Rate 4%)</a>. Examples use this calculator’s own formula. General information, not financial advice.</p>'''
out=build(P,'Rent vs Buy Calculator UK 2026 – Which Leaves You Better Off?',
 'Compare renting and buying a home in the UK: home equity vs invested savings over time, with stamp duty for home movers and first-time buyers (2026) and examples.',
 art,FAQ,calc=calc)
add_top(out,[('By','Hong Life Calculators'),('Checked','4 December 2026'),('Sources','GOV.UK, Bank of England')],
 [('form','Calculator'),('ex','Examples'),('stamp','Stamp duty'),('how','How it works'),('tips','Tips and mistakes'),('faq','FAQ')],'On this page',('#examples','en'))
print(out)
