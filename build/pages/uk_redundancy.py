import sys; sys.path.insert(0,'/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
P='/uk/redundancy-pay-calculator.html'

calc='''function calc(){const age=Math.floor(num('age')),y0=Math.floor(num('y')),y=Math.min(20,y0),cap=+$('r').value,wp=Math.min(num('w'),cap);if(y0<2)return big('Redundancy pay',gbp(0),'You need at least 2 full years’ service');
 if(age-y0<14)return big('Redundancy pay','–','Check your age and years of service');
 let wk=0,a1=0,a2=0,a3=0;for(let i=0;i<y;i++){const a=age-1-i;if(a>=41){wk+=1.5;a3++}else if(a>=22){wk+=1;a2++}else{wk+=.5;a1++}}
 const rows=[['Weeks of pay',String(wk)]];if(a3)rows.push(['Years aged 41+ (× 1.5 weeks)',String(a3)]);if(a2)rows.push(['Years aged 22–40 (× 1 week)',String(a2)]);if(a1)rows.push(['Years under 22 (× 0.5 week)',String(a1)]);
 rows.push(['Weekly pay used'+(num('w')>cap?' (capped at '+gbp(cap)+')':''),gbp2(wp)]);if(y0>20)rows.push(['Years counted (max 20)','20 of '+y0]);
 rows.push(['Total (statutory pay is tax-free – under £30,000)',gbp2(wk*wp),'t']);
 return big('Statutory redundancy pay',gbp2(wk*wp),wk+' weeks × '+gbp2(wp))+kv(rows)}'''

def red(age,y,w,cap=751):
    y=min(20,y);wp=min(w,cap);wk=0
    for i in range(y):
        a=age-1-i; wk+=1.5 if a>=41 else 1 if a>=22 else .5
    return wk,wp,wk*wp
g=lambda x:f"£{x:,.2f}".replace('.00','')
ex=[]
for lab,age,y,w,cap in [('Mid-career, GB',45,12,820,751),('Younger worker, GB',30,5,600,751),('Started at 18, GB',24,6,450,751),('Long service, GB',62,25,1000,751),('Long service, Northern Ireland',62,20,1000,783)]:
    wk,wp,t=red(age,y,w,cap); ex.append([lab,str(age),str(y),g(w),str(wk).rstrip('0').rstrip('.'),g(wp),g(t)])
print(ex)
assert red(45,12,820)[2]==10514 and red(62,25,1000)[2]==22530 and red(62,20,1000,783)[2]==23490

fig=[['Weekly pay cap (England, Scotland, Wales)','£751','For redundancies on or after 6 April 2026 (was £719)'],
     ['Maximum statutory redundancy pay (GB)','£22,530','30 weeks × £751'],
     ['Weekly pay cap (Northern Ireland)','£783','Maximum £23,490 (30 × £783)'],
     ['Minimum service','2 full years','With the same employer'],
     ['Years counted','Up to 20','Counting back from the date you are made redundant'],
     ['Tax','Not taxable under £30,000','The statutory maximum is £22,530, so statutory pay is never taxed']]
FAQ=[
("How much statutory redundancy pay will I get?","Count your full years of service (up to 20). For each year you get ½ week’s pay if you were under 22, 1 week if you were 22–40, and 1½ weeks if you were 41 or older. Multiply the weeks by your weekly pay, capped at £751. Example: age 45 with 12 years on £820 a week = 14 weeks × £751 = <b>£10,514</b>."),
("What is the maximum statutory redundancy pay in 2026?","<b>£22,530</b> in England, Scotland and Wales for redundancies on or after 6 April 2026 (30 weeks × £751). In Northern Ireland the weekly cap is £783, so the maximum is £23,490."),
("Do I get redundancy pay with less than 2 years’ service?","Not statutory redundancy pay. You need at least 2 full years with your employer. Your contract may still give you more, so check it."),
("Is redundancy pay taxed?","No. Statutory redundancy pay under £30,000 is not taxable, and the statutory maximum is £22,530. Other money in your final pay (for example wages or holiday pay) can be taxed, depending on what is included."),
("What counts as a week’s pay?","Your normal gross weekly pay before tax, including contractual overtime, bonus or commission. If your pay changes from week to week, use the average of the last 12 weeks before notice was given."),
("Why does my age matter?","Older workers get more per year. A year counts at 1½ weeks only if you were 41 or older for that whole year. That is why the calculator counts each year back from your current age."),
("Can my employer pay me more than this?","Yes. This is the legal minimum. Many contracts pay “enhanced” redundancy pay, for example without the £751 cap. Check your contract or staff handbook."),
]
art='''<h2 id="figures">Redundancy pay rules 2026/27</h2>
'''+table(['Item','Figure','What it means'],fig)+'''
<h2 id="ex">Redundancy pay examples</h2>
<div id="examples">'''+table(['Case','Age','Years','Weekly pay','Weeks','Pay used','Redundancy pay'],ex)+'''</div>
<ul><li><b>Age 45, 12 years, £820 a week.</b> The last 4 years (ages 44 to 41) count 1½ weeks each = 6 weeks. The 8 years before that (ages 40 to 33) count 1 week each = 8 weeks. 14 weeks × £751 (pay is capped) = <b>£10,514</b>.</li>
<li><b>Age 24, 6 years, £450 a week.</b> Ages 23 and 22 count 1 week each. Ages 21 to 18 count ½ week each. 4 weeks × £450 = <b>£1,800</b>.</li>
<li><b>Age 62, 25 years.</b> Only the last 20 years count, all at 1½ weeks. 30 weeks × £751 = <b>£22,530</b>, the maximum.</li></ul>
<p class="note">Examples use this calculator’s formula for redundancies on or after 6 April 2026.</p>
<h2 id="how">How it works</h2>
<ul><li><b>Statutory redundancy pay</b> is the minimum amount the law says your employer must pay when your job ends because it is no longer needed.</li>
<li><b>Step 1.</b> Count your full years of service. Part years do not count. Stop at 20.</li>
<li><b>Step 2.</b> Go back one year at a time from your redundancy date. Give each year ½, 1 or 1½ weeks depending on your age in that year.</li>
<li><b>Step 3.</b> Add up the weeks and multiply by your weekly pay. If you earn more than £751 a week (£783 in Northern Ireland), use the cap.</li>
<li>Formula: <b>weeks × min(weekly pay, cap)</b>.</li></ul>
<h2 id="tips">Tips and common mistakes</h2>
<ul><li><b>Use gross pay</b>, before tax and National Insurance.</li>
<li><b>Check the date.</b> Redundancies before 6 April 2026 use the old cap of £719.</li>
<li><b>Notice pay is separate.</b> You still get your notice period (or pay instead of it) and any holiday you have not taken.</li>
<li><b>Look at your contract.</b> Enhanced redundancy pay can be much higher than the statutory amount.</li>
<li><b>Not paid?</b> Ask your employer in writing first. If that does not work, contact Acas for free advice.</li></ul>
<h2 id="faq" style="margin-top:22px">Redundancy pay FAQ</h2>'''+''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in FAQ)+'''
<p class="note">Sources (checked 4 December 2026): <a href="https://www.legislation.gov.uk/uksi/2026/310/made" rel="nofollow">Employment Rights (Increase of Limits) Order 2026 (SI 2026/310) – week’s pay limit £751 from 6 April 2026</a>; <a href="https://www.gov.uk/redundant-your-rights/redundancy-pay" rel="nofollow">GOV.UK – Statutory redundancy pay</a>; <a href="https://www.gov.uk/redundancy-your-rights/tax-and-national-insurance" rel="nofollow">GOV.UK – Redundancy tax and National Insurance</a>; <a href="https://www.acas.org.uk/manage-staff-redundancies/work-out-redundancy-pay" rel="nofollow">Acas – Work out redundancy pay</a>; <a href="https://www.nidirect.gov.uk/articles/redundancy-pay" rel="nofollow">nidirect – Redundancy pay (£783, £23,490)</a>. General information, not legal advice.</p>'''
out=build(P,'Statutory Redundancy Pay Calculator 2026/27 – £751 Cap, £22,530 Max',
 'Work out UK statutory redundancy pay from age, years of service and weekly pay. 2026/27 cap £751 a week (£783 NI), maximum £22,530, with worked examples.',
 art,FAQ,calc=calc)
add_top(out,[('By','Hong Life Calculators'),('Checked','4 December 2026'),('Sources','legislation.gov.uk, GOV.UK, Acas, nidirect')],
 [('form','Calculator'),('figures','Rules 2026/27'),('ex','Examples'),('how','How it works'),('tips','Tips'),('faq','FAQ')],'On this page',('#examples','en'))
print(out)
