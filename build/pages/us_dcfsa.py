import sys,math; sys.path.insert(0,'/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
P='/us/dependent-care-fsa-calculator.html'
CHK='December 1, 2026'
SSB=184500
def rate(agi,joint):
    r1=max(35,50-math.ceil(max(0,agi-15000)/2000))
    thr,step=(150000,4000) if joint else (75000,2000)
    return max(20,r1-math.ceil(max(0,agi-thr)/step))
def fsa(st,c,fr,sr,w,agi,kids):
    lim=3750 if st=='mfs' else 7500; f=min(c,lim)
    ss=.062*(min(w,SSB)-min(max(0,w-f),SSB)); med=.0145*f
    save=f*(fr+sr)/100+ss+med
    cap=0 if kids<=0 else (3000 if kids==1 else 6000)
    rt=rate(agi,st=='mfj'); cr=0 if st=='mfs' else rt/100*min(c,cap)
    return dict(f=f,save=save,ss=ss,med=med,rt=rt,cr=cr)
u=lambda x:f"${x:,.0f}"
lab={'single':'Single','mfj':'Married filing jointly','hoh':'Head of household'}
cases=[('mfj',12000,22,5,85000,85000,1),('mfj',15000,12,0,60000,60000,2),('hoh',7500,12,4,45000,45000,1),('mfj',20000,24,6,220000,220000,2),('single',9000,22,5,190000,190000,1)]
R=[]
for st,c,fr,sr,w,a,k in cases:
    d=fsa(st,c,fr,sr,w,a,k); print(st,c,d)
    R.append([lab[st],u(c),f"{fr}% + {sr}%",u(w),u(d['f']),u(d['save']),f"{d['rt']}% → {u(d['cr'])}",'FSA' if d['save']>=d['cr'] else 'Credit'])
form='''<form class="card" id="form" onsubmit="return false"><h2>Your numbers</h2><style>.money::before{content:"$"}</style><label class="f"><span>Filing status</span><select id="st"><option value="single" selected>Single</option><option value="mfj">Married filing jointly</option><option value="hoh">Head of household</option><option value="mfs">Married filing separately</option></select></label><label class="f"><span>Daycare / after-school costs for the year</span><div class="money"><input id="c" inputmode="decimal" value="12,000"></div></label><label class="f"><span>Children under 13 (or other qualifying persons)</span><input id="k" inputmode="decimal" value="1"></label><label class="f"><span>Federal marginal rate (%)</span><input id="fr" inputmode="decimal" value="22"></label><label class="f"><span>State rate (%)</span><input id="sr" inputmode="decimal" value="5"></label><label class="f"><span>Your yearly wages</span><div class="money"><input id="w" inputmode="decimal" value="85,000"></div><small>Social Security tax (6.2%) only applies up to $184,500 of wages in 2026.</small></label><label class="f"><span>Adjusted gross income (AGI)</span><div class="money"><input id="agi" inputmode="decimal" value="85,000"></div><small>Used to compare with the child and dependent care credit.</small></label></form>'''
calc='''function calc(){const st=$('st').value,c=num('c'),k=Math.max(0,Math.floor(num('k'))),fr=num('fr'),sr=num('sr'),w=num('w'),agi=num('agi'),SSB=184500;
 const lim=st=='mfs'?3750:7500,f=Math.min(c,lim),ss=.062*(Math.min(w,SSB)-Math.min(Math.max(0,w-f),SSB)),med=.0145*f,save=f*(fr+sr)/100+ss+med;
 const r1=Math.max(35,50-Math.ceil(Math.max(0,agi-15000)/2000)),j=st=='mfj',rt=Math.max(20,r1-Math.ceil(Math.max(0,agi-(j?150000:75000))/(j?4000:2000)));
 const cap=k<=0?0:(k==1?3000:6000),cr=st=='mfs'?0:rt/100*Math.min(c,cap),best=save>=cr?'FSA':'credit';
 return big('Tax saved with the FSA',usd(save,0),'Pre-tax set-aside '+usd(f,0))+kv([['2026 FSA limit',usd(lim,0)],['Federal income tax',usd(f*fr/100,0)],['State income tax',usd(f*sr/100,0)],['Social Security 6.2%',usd(ss,0)],['Medicare 1.45%',usd(med,0)],['Total FSA saving',usd(save,0),'t'],['Instead: care credit ('+rt+'% of up to '+usd(cap,0)+')',st=='mfs'?'Usually not allowed (MFS)':usd(cr,0)],['Bigger saving',best=='FSA'?'Use the FSA':'Use the credit','t']])+'<p class="note">You cannot use the same dollars for both. FSA money reduces the costs you can claim for the credit, so a full $7,500 FSA leaves no room for the credit ($6,000 cap).</p>'}'''
FAQ=[
("What is the dependent care FSA limit for 2026?","$7,500 per household, or $3,750 if married filing separately. It was $5,000 until 2025. The new limit comes from the 2025 tax law (P.L. 119-21)."),
("How much does a dependent care FSA save?","Your tax rate times the amount. At 22% federal, 5% state and 7.65% payroll tax, a full $7,500 saves about $2,599 a year."),
("Is the FSA or the child care credit better in 2026?","For most middle and higher earners the FSA wins. From 2026 the credit is 50% of up to $3,000 (one child) or $6,000 (two or more) at low incomes, but falls to 35% above $43,000 AGI and to 20% above $103,000 ($206,000 joint). At AGI $60,000 with 2 kids, a 35% credit on $6,000 is $2,100."),
("Can I use both the FSA and the credit?","Yes, but not for the same costs. FSA money is subtracted from the $3,000 or $6,000 credit limit. With $7,500 in the FSA there is nothing left for the credit."),
("Who counts as a qualifying person?","A child under 13 you claim as a dependent, or a spouse or dependent who cannot care for themselves and lives with you for more than half the year."),
("What happens to money I do not spend?","FSA money is generally use-it-or-lose-it. Some employers give a grace period of up to 2½ months. Estimate your care costs carefully."),
]
art='''<h2 id="ex2">2026 examples: FSA or credit?</h2>
<div id="examples">'''+table(['Filing status','Care costs','Fed + state rate','Wages (= AGI)','Put in FSA','FSA saving','Credit instead','Better'],R)+'''</div>
<ul><li><b>Married, $85,000, 1 child, $12,000 of care:</b> $7,500 in the FSA saves <b>$2,599</b>. The credit would be 35% of $3,000 = $1,050.</li>
<li><b>Married, $60,000, 2 children, 12% bracket, no state tax:</b> the FSA saves $1,474. The credit is 35% × $6,000 = <b>$2,100</b>, so the credit wins here.</li>
<li><b>Married, one earner on $220,000:</b> the credit falls to 20% ($1,200). Wages are above the $184,500 Social Security limit, so the FSA saves only income tax and Medicare: <b>$2,359</b>.</li>
<li><b>Single, $190,000 wages:</b> only $2,000 of the FSA money falls below the $184,500 Social Security limit, so Social Security saving is $124. The FSA saves <b>$2,258</b>.</li></ul>
<p class="note">Calculated with this page's formula. Credit rates from IRC §21 as amended for 2026. The FSA saving here ignores the 0.9% additional Medicare tax.</p>
<h2 id="figures">2026 official figures</h2>
'''+table(['Item','2026 figure','Notes'],[
['Dependent care FSA limit','$7,500 a household ($3,750 married filing separately)','Was $5,000 until 2025.'],
['Credit: cost limit','$3,000 for one person, $6,000 for two or more','Reduced by FSA money you used.'],
['Credit: rate at low income','50%','Falls 1 point for each $2,000 of AGI over $15,000, down to 35%.'],
['Credit: 35% band','AGI over $43,000 up to $75,000 ($150,000 joint)',''],
['Credit: lowest rate','20% above $103,000 AGI ($206,000 joint)','Falls 1 point per $2,000 ($4,000 joint) over $75,000 ($150,000).'],
['Social Security tax','6.2% on wages up to $184,500','FSA money avoids it.'],
['Medicare tax','1.45% on all wages',''],
['Qualifying child','Under age 13',''],
])+'''
<h2 id="how">How the calculator works</h2>
<p>Example first. You put $7,500 into the FSA. You do not pay income tax or payroll tax on it. At 22% federal + 5% state + 7.65% payroll tax, you save 7,500 × 34.65% = <b>$2,599</b>.</p>
<ul><li><b>FSA (flexible spending account)</b>: money taken from your pay before tax and used for daycare.</li>
<li><b>Marginal rate</b>: the tax rate on your last dollar of income.</li>
<li><b>FSA saving</b> = amount × (federal + state rate) + Social Security 6.2% (only up to the wage base) + Medicare 1.45%.</li>
<li><b>Credit</b> = credit rate × the smaller of your costs and $3,000 / $6,000.</li></ul>
<h2 id="tips">Tips</h2>
<ul><li><b>Check both.</b> Low and moderate earners with 2 or more children may do better with the credit.</li>
<li><b>Keep receipts.</b> You need the provider's name and taxpayer ID for Form 2441.</li>
<li><b>Summer day camp counts.</b> Overnight camp does not.</li>
<li><b>Married filing separately</b> usually cannot claim the credit and has a $3,750 FSA limit.</li></ul>
<h2 id="faq" style="margin-top:22px">Dependent care FSA FAQ</h2>'''+''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in FAQ)+'''
<p class="note">Sources (checked '''+CHK+'''): <a href="https://www.irs.gov/pub/irs-pdf/p15b.pdf" rel="nofollow">IRS Publication 15-B (2026)</a>; <a href="https://www.irs.gov/forms-pubs/correction-to-the-dependent-care-benefits-exclusion-amount-in-the-2026-general-instructions-for-forms-w-2-and-w-3" rel="nofollow">IRS – dependent care exclusion $7,500 from 2026</a>; <a href="https://www.govinfo.gov/content/pkg/BILLS-119hr1enr/xhtml/BILLS-119hr1enr.html" rel="nofollow">P.L. 119-21, sections 70404 and 70405</a>; <a href="https://www.irs.gov/publications/p15" rel="nofollow">IRS Publication 15 (2026) – wage base and FICA rates</a>. Examples use this calculator's formula. Not tax advice.</p>'''
out=build(P,'Dependent Care FSA Calculator 2026 – $7,500 Limit vs Child Care Credit',
 'See how much a dependent care FSA saves in 2026 under the new $7,500 limit, including payroll tax, and compare it with the bigger 2026 child and dependent care credit.',
 art,FAQ,form=form,calc=calc)
add_top(out,[('By','Hong Life Calculators'),('Checked',CHK),('Sources','IRS, P.L. 119-21')],
 [('form','Calculator'),('ex2','Examples'),('figures','2026 figures'),('how','How it works'),('tips','Tips'),('faq','FAQ')],'On this page',('#examples','en'))
print(out)
