import sys; sys.path.insert(0,'/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
P='/au/electricity-cost-calculator.html'
CHK='1 December 2026'
PR=0.33
form='''<form class="card" id="form" onsubmit="return false"><h2>Your appliance</h2><label class="f"><span>Power (watts)</span><input id="w" inputmode="decimal" value="1,000"><small>On the label or in the manual. 1 kW = 1,000 W.</small></label><label class="f"><span>Hours of use per day</span><input id="h" inputmode="decimal" value="3"></label><label class="f"><span>Plus minutes per day</span><input id="mn" inputmode="decimal" value="0"><small>Handy for kettles and hair dryers (10 minutes = 0.17 hours).</small></label><label class="f"><span>Electricity price per kWh ($)</span><input id="kp" inputmode="decimal" value="0.33"><small>Use the usage rate on your bill in dollars (33 c/kWh = 0.33). Default is an example close to the 2026–27 DMO rate for Ausgrid.</small></label><label class="f"><span>Days</span><input id="d" inputmode="decimal" value="30"></label></form>'''
calc='''function calc(){const kw=num('w')/1000,hd=num('h')+num('mn')/60,d=Math.max(1,num('d')),p=num('kp'),k=kw*hd*d,m=k*p;
 if(kw<=0||hd<=0)return big('Running cost','–','Enter the watts and hours of use');
 return big('Cost for '+nn(d,0)+' days',mf2(m),nn(k,1)+' kWh')+kv([['Per day',mf2(m/d)+' ('+nn(kw*hd,2)+' kWh)'],['Per hour of use',nn(kw*p*100,1)+' c'],['Per year at this use',mf(m*365/d)],['Hours a day used',nn(hd,2)]])+'<p class="note">Usage cost only. The daily supply charge is paid whether or not the appliance is on.</p>'}'''
AP=[('Kettle (2,200 W)',2200,10/60),('Reverse-cycle air con (2,000 W)',2000,4),('Portable heater (2,400 W)',2400,3),('Clothes dryer (2,500 W)',2500,1),('Pool pump (1,100 W)',1100,6),('Electric oven (2,400 W)',2400,1),('TV (100 W)',100,5),('Gaming PC (400 W)',400,3)]
def ul(h): return f"{round(h*60)} min" if h<1 else f"{h:g} h"
R=[]
for n,w,h in AP:
    k=w/1000*h; R.append([n,ul(h)+' a day',f"{k:.2f}",f"${k*PR:.2f}",f"${k*PR*30:.2f}",f"${k*PR*365:,.0f}"])
for r in R: print(r)
DMO=[('Ausgrid (NSW)','33.14 c','166.23 c','3,900 kWh','$1,899','−3.4%'),('Endeavour Energy (NSW)','33.73 c','185.14 c','4,900 kWh','$2,328','−3.4%'),('Essential Energy (NSW)','35.01 c','272.22 c','4,600 kWh','$2,604','−5.0%'),('Energex (South East QLD)','27.97 c','192.02 c','4,600 kWh','$1,988','−7.2%'),('SA Power Networks (SA)','41.91 c','180.05 c','4,000 kWh','$2,334','+1.4%')]
H2=[[d[0],f"{2*float(d[1].split()[0]):.1f} c",f"${2*3*30*float(d[1].split()[0])/100:.2f}"] for d in DMO]
print(H2)
FAQ=[
("How do I work out what an appliance costs to run?","Watts ÷ 1,000 × hours = kWh. Then kWh × your price per kWh. A 2,000 W heater for 3 hours uses 6 kWh. At 33 c per kWh that is $1.98."),
("How much does a 1,000 W appliance cost per hour in Australia?","1,000 W for one hour is 1 kWh, so it costs your usage rate. Under the 2026–27 Default Market Offer that is about 28 c in South East Queensland, 33 c in Ausgrid's area and 42 c in South Australia."),
("How much does it cost to run air conditioning?","A 2,000 W reverse-cycle air con running 4 hours a day uses 8 kWh. At 33 c per kWh that is $2.64 a day or about $79 a month. Real use is often lower once the room reaches temperature."),
("What is the Default Market Offer?","It is the maximum price a retailer can charge on a standing offer in NSW, South East Queensland and South Australia, set each year by the Australian Energy Regulator. Victoria has its own Victorian Default Offer."),
("Does this include the supply charge?","No. The supply charge is a fixed daily fee for being connected. Under the 2026–27 DMO it is about $1.66 to $2.72 a day depending on the network. It does not change when you switch an appliance on."),
("Why does my fridge cost less than its watts suggest?","Fridges cycle on and off. Use the yearly kWh on the energy rating label instead: 300 kWh a year at 33 c is $99 a year."),
]
art='''<h2 id="ex2">Running costs of common appliances (at 33 c/kWh)</h2>
<div id="examples">'''+table(['Appliance','Use','kWh a day','Cost a day','30 days','A year'],R)+'''</div>
<p class="note">Wattages are typical examples; check your own appliance. 33 c/kWh is an example rate, not your tariff. Calculated with this page's formula.</p>
<h2 id="dmo">2026–27 official default prices</h2>
'''+table(['Network area','Usage rate (per kWh)','Supply charge (per day)','Usage assumed','Yearly bill','Change vs 2025–26'],[list(d) for d in DMO])+'''
<p class="note">AER Default Market Offer for residential customers on a flat-rate tariff, including GST, 1 July 2026 to 30 June 2027. Victoria: the Victorian Default Offer for 2026–27 is $1,591 a year for a typical home using 4,000 kWh, down 5%.</p>
<h3>What a 2,000 W heater costs, by area (3 hours a day)</h3>
'''+table(['Network area','Per hour','30 days'],H2)+'''
<h2 id="how">How the calculator works</h2>
<p>Example first. A 2,400 W heater runs 3 hours. 2,400 ÷ 1,000 × 3 = <b>7.2 kWh</b>. At 33 c per kWh, 7.2 × 0.33 = <b>$2.38</b> a day.</p>
<ul><li><b>kWh (kilowatt-hour)</b>: 1,000 watts used for one hour. Your bill counts these.</li>
<li><b>kWh used</b> = watts ÷ 1,000 × hours a day × days.</li>
<li><b>Cost</b> = kWh × price per kWh.</li>
<li><b>Cost per hour</b> = kW × price. A 2 kW heater at 33 c costs 66 c an hour.</li></ul>
<h2 id="tips">Tips and common mistakes</h2>
<ul><li><b>Type the price in dollars.</b> 33 cents is 0.33, not 33.</li>
<li><b>Use your real rate.</b> It is on your bill. Time-of-use plans have cheaper off-peak rates – try those in the box.</li>
<li><b>Thermostats cycle.</b> Heaters, air con and fridges rarely run at full power all the time.</li>
<li><b>Big items first.</b> Heating, cooling, dryers and pool pumps cost the most. LED lights barely register.</li>
<li><b>Compare plans</b> on Energy Made Easy (or Victorian Energy Compare in Victoria).</li></ul>
<h2 id="faq" style="margin-top:22px">Electricity cost FAQ</h2>'''+''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in FAQ)+'''
<p class="note">Sources (checked '''+CHK+'''): <a href="https://www.aer.gov.au/system/files/2026-05/AER%20-%20Final%20determination%20-%20Default%20market%20offer%202026%E2%80%9327.pdf" rel="nofollow">AER – Final determination, Default Market Offer 2026–27</a>; <a href="https://www.esc.vic.gov.au/media-centre/regulator-reduces-victorian-default-electricity-prices" rel="nofollow">Essential Services Commission – Victorian Default Offer 2026–27</a>. Appliance examples use this calculator's formula.</p>'''
out=build(P,'Electricity Cost Calculator Australia 2026 – Appliance Running Cost',
 'Work out what an appliance costs to run per hour, day and year from its watts and your c/kWh rate, with 2026–27 DMO and VDO prices for NSW, QLD, SA and Victoria.',
 art,FAQ,form=form,calc=calc)
add_top(out,[('By','Hong Life Calculators'),('Checked',CHK),('Sources','AER, Essential Services Commission')],
 [('form','Calculator'),('ex2','Appliance examples'),('dmo','2026–27 default prices'),('how','How it works'),('tips','Tips'),('faq','FAQ')],'On this page',('#examples','en'))
print(out)
