import sys,math; sys.path.insert(0,'/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
P='/nz/emergency-fund-calculator.html'
CHK='1 December 2026'
form='''<form class="card" id="form" onsubmit="return false"><h2>Your numbers</h2><label class="f"><span>Essential monthly expenses ($)</span><input id="ex" inputmode="decimal" value="4,200"><small>Rent or mortgage, power, food, transport, insurance and minimum debt payments.</small></label><label class="f"><span>Months to cover</span><input id="mo" inputmode="decimal" value="6"><small>Sorted suggests 3 to 6 months of expenses.</small></label><label class="f"><span>Already saved ($)</span><input id="hv" inputmode="decimal" value="5,100"></label><label class="f"><span>You can save per month ($)</span><input id="sv" inputmode="decimal" value="680"></label></form>'''
calc='''function calc(){const e=num('ex'),mo=num('mo'),h=num('hv'),s=num('sv'),t=e*mo,g=Math.max(0,t-h),m=g?(s>0?Math.ceil(g/s):-1):0;
 if(e<=0||mo<=0)return big('Emergency fund target','–','Enter your monthly expenses and months to cover');
 const rows=[['Target ('+nn(mo,0)+' months × '+mf(e)+')',mf(t),'t'],['Already saved',mf(h)],['Still to save',mf(g)],['Months to reach the target',g?(m<0?'Never at $0 a month':nn(m,0)+' months'):'Done'],['Your savings cover now',nn(e>0?h/e:0,1)+' months of expenses']];
 if(h<1000)rows.push(['Starter goal first',mf(1000-h)+' to reach $1,000']);
 return big('Emergency fund target',mf(t),g?'Still to save: '+mf(g):'You have reached your target')+kv(rows)}'''
def ex(e,mo,h,s):
    t=e*mo;g=max(0,t-h);n=math.ceil(g/s) if g else 0
    return [f'${e:,}',str(mo),f'${h:,}',f'${s:,}',f'${t:,}',f'${g:,}',f'{n} months']
R=[ex(3000,3,1000,300),ex(4200,6,5100,680),ex(3500,3,0,500),ex(5000,6,10000,1000)]
for r in R: print(r)
FAQ=[
("How much should I have in an emergency fund in NZ?","Sorted suggests starting with $1,000, then building up to three to six months of expenses. If your essentials cost $4,200 a month, that is $12,600 for 3 months or $25,200 for 6 months."),
("How long will it take to save my emergency fund?","Divide what is still to save by what you save each month. Example: a $25,200 target with $5,100 already saved leaves $20,100. At $680 a month that takes 30 months."),
("Should I aim for 3 months or 6 months?","Sorted says to aim for the higher end if your income is irregular or you have people relying on you, and up to six months if you are self-employed. With a steady job and few costs, 3 months may be enough to start."),
("Is my money safe in a bank account?","The Depositor Compensation Scheme protects up to $100,000 per depositor at each licensed deposit taker if that institution fails."),
("Is interest on my savings taxed?","Yes. Banks take resident withholding tax (RWT) from interest. The rate depends on your income: 10.5% up to $15,600, 17.5% up to $53,500, 30% up to $78,100, 33% up to $180,000 and 39% above that."),
("Should I use income or expenses to set the target?","Use essential expenses. That is what you must keep paying if your income stops. It is usually less than your take-home pay."),
]
art='''<h2 id="ex2">Emergency fund examples</h2>
<div id="examples">'''+table(['Essentials a month','Months','Already saved','Save a month','Target','Still to save','Time to reach'],R)+'''</div>
<ul><li><b>Starting small:</b> $3,000 a month × 3 months = <b>$9,000</b>. With $1,000 saved and $300 a month, it takes 27 months.</li>
<li><b>The default numbers:</b> $4,200 × 6 = <b>$25,200</b>. $20,100 is still to save. At $680 a month that is 30 months.</li>
<li><b>From zero:</b> $3,500 × 3 = <b>$10,500</b>. At $500 a month it takes 21 months.</li>
<li><b>Self-employed:</b> $5,000 × 6 = <b>$30,000</b>. With $10,000 saved and $1,000 a month, it takes 20 months.</li></ul>
<p class="note">Calculated with this page's formula. Interest is not included, so real progress is a little faster.</p>
<h2 id="figures">Official guidance and figures</h2>
'''+table(['Item','Figure','What it means'],[
['Sorted guidance','$1,000 first, then 3–6 months of expenses','Sorted is the free money guide from Te Ara Ahunga Ora Retirement Commission.'],
['Depositor Compensation Scheme','Up to $100,000','Per depositor, per licensed deposit taker, if it fails.'],
['RWT on interest – income up to $15,600','10.5%','Tax your bank takes from interest.'],
['RWT – $15,601 to $53,500','17.5%',''],
['RWT – $53,501 to $78,100','30%',''],
['RWT – $78,101 to $180,000','33%','Also the default if you gave your IRD number but chose no rate.'],
['RWT – $180,001 and over','39%','45% if you have not given your IRD number.'],
])+'''
<h2 id="how">How the calculator works</h2>
<p>Example first. Your essentials cost $4,200 a month. You want 6 months. $4,200 × 6 = <b>$25,200</b>. You already have $5,100, so $20,100 is left. Saving $680 a month, you need 20,100 ÷ 680 = 29.6, rounded up to <b>30 months</b>.</p>
<ul><li><b>Target</b> = essential monthly expenses × months to cover.</li>
<li><b>Still to save</b> = target − already saved.</li>
<li><b>Months to reach it</b> = still to save ÷ monthly saving, rounded up.</li>
<li><b>Essential expenses</b>: costs you cannot skip, such as rent, power, food, petrol and insurance.</li></ul>
<h2 id="tips">Tips</h2>
<ul><li><b>Start with $1,000.</b> A small buffer stops a car repair from going on a credit card.</li>
<li><b>Keep it easy to reach.</b> Use a separate savings account you can access quickly, but not your everyday card.</li>
<li><b>Automate it.</b> Set up an automatic payment on payday.</li>
<li><b>Refill it.</b> After you use it, start saving again until you are back on target.</li>
<li><b>Check your RWT rate.</b> A rate that is too high or too low is sorted out in your end-of-year tax.</li></ul>
<h2 id="faq" style="margin-top:22px">Emergency fund FAQ</h2>'''+''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in FAQ)+'''
<p class="note">Sources (checked '''+CHK+'''): <a href="https://sorted.org.nz/guides/saving-and-investing/how-to-build-up-your-emergency-savings/" rel="nofollow">Sorted – How to build up your emergency savings</a>; <a href="https://www.rbnz.govt.nz/dcs" rel="nofollow">Reserve Bank of New Zealand – Depositor Compensation Scheme</a>; <a href="https://www.ird.govt.nz/income-tax/withholding-taxes/resident-withholding-tax-rwt/using-the-right-rwt-tax-rate" rel="nofollow">Inland Revenue – Using the right RWT rate</a>. Examples use this calculator's formula. General information, not financial advice.</p>'''
out=build(P,'Emergency Fund Calculator NZ 2026 – How Much to Save (3–6 Months)',
 'Work out your emergency fund target in New Zealand: 3–6 months of essential expenses as Sorted suggests, what is left to save and how many months it takes.',
 art,FAQ,form=form,calc=calc)
add_top(out,[('By','Hong Life Calculators'),('Checked',CHK),('Sources','Sorted, RBNZ, Inland Revenue')],
 [('form','Calculator'),('ex2','Examples'),('figures','Official figures'),('how','How it works'),('tips','Tips'),('faq','FAQ')],'On this page',('#examples','en'))
print(out)
