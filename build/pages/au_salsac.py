import sys,re; sys.path.insert(0,'/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
P='/au/salary-sacrifice-calculator.html'
CHK='2 December 2026'
BR=[(18200,0),(45000,.15),(135000,.30),(190000,.37),(1e18,.45)]
def bands(x):
    t=0;lo=0
    for hi,r in BR:
        if x>lo:t+=(min(x,hi)-lo)*r
        lo=hi
    return t
def lito(t):
    if t<=37500:return 700
    if t<=45000:return 700-(t-37500)*.05
    if t<=66667:return max(0,325-(t-45000)*.015)
    return 0
def med(t):
    if t<=28011:return 0
    if t<=35014:return (t-28011)*.1
    return t*.02
def itx(t):t=max(0,t);return max(0,bands(t)-lito(t))+med(t)
def ss(s,x):
    sg=min(s,270830)*.12;cc=sg+x;ex=max(0,s+sg-250000);d=.15*(min(cc,ex)-min(sg,ex))
    saved=itx(s)-itx(s-x);ct=.15*x+d;into=x-ct;cost=x-saved
    return dict(sg=sg,cc=cc,saved=saved,ct=ct,d293=d,into=into,cost=cost,gain=into-cost)
a=lambda v:'$'+format(round(v),',')
EX=[]
for s,x in [(60000,5000),(80000,5000),(100000,10000),(150000,10000)]:
    r=ss(s,x);EX.append([a(s),a(x),a(r['saved']),a(r['ct']),a(r['into']),a(r['cost']),'+'+a(r['gain'])])
for e in EX: print(e)
ROOM=[[a(s),a(min(s,270830)*.12),a(max(0,32500-min(s,270830)*.12))] for s in (60000,80000,100000,150000,200000,250000)]
print(ROOM)
form='''<form class="card" id="form" onsubmit="return false"><h2>Your numbers</h2><style>.money::before{content:"$"}</style><label class="f"><span>Salary (excluding super)</span><div class="money"><input id="s" inputmode="decimal" value="100,000"></div><small>Your yearly salary before tax, without the employer's 12% super.</small></label><label class="f"><span>Salary sacrifice per year</span><div class="money"><input id="x" inputmode="decimal" value="10,000"></div><small>$10,000 a year is about $385 a fortnight.</small></label></form>'''
calc='''function calc(){const s=num('s'),x=num('x'),sg=Math.min(s,270830)*.12,cc=sg+x,ex=Math.max(0,s+sg-250000),d293=.15*(Math.min(cc,ex)-Math.min(sg,ex));
 const saved=itx(s)-itx(s-x),cost=x-saved,ct=x*.15+d293,intoSuper=x-ct;
 const rows=[['Tax + Medicare saved',aud(saved,0),'pos'],['Contributions tax in super (15%)',aud(-x*.15,0),'neg']];
 if(d293>0.5)rows.push(['Extra Division 293 tax (15%)',aud(-d293,0),'neg']);
 rows.push(['Net gain vs taking it as pay',aud(intoSuper-cost,0),'t'],['Employer super (12%)',aud(sg,0)],['Concessional contributions',aud(cc,0)+(cc>32500?' ⚠ over the $32,500 cap':' ✓ under the $32,500 cap')],['Take-home per fortnight',aud((s-x-itx(s-x))/26,0)]);
 return big('Extra in super',aud(intoSuper,0),'costs you '+aud(cost,0)+' in take-home pay')+kv(rows)}'''
FAQ=[
("Is salary sacrifice worth it on $100,000?","Usually yes. In 2026–27, sacrificing $10,000 saves $3,200 in income tax and Medicare levy. Your take-home pay drops by $6,800, but $8,500 lands in super after the 15% contributions tax. That is $1,700 more for you overall."),
("How much can I salary sacrifice in 2026–27?","The concessional contributions cap is $32,500 for 2026–27. Your employer's 12% super counts toward it. On a $100,000 salary the employer pays $12,000, so you can add about $20,500."),
("Is salary sacrifice worth it on a low income?","Less so. Below $45,000 your tax rate is 15% (plus 2% Medicare), about the same as the 15% tax in super. On $40,000, a $5,000 sacrifice saves about $976 in tax and Medicare, and $4,250 reaches super, so you gain only about $226. On $60,000 the same sacrifice gains about $925, because the 30% rate applies above $45,000."),
("Does salary sacrifice reduce my employer's super?","No. The ATO says your employer must still pay the full super guarantee as if there were no salary sacrifice. Sacrificed amounts go on top."),
("What is Division 293 tax?","It is an extra 15% tax on concessional contributions when your income plus those contributions is more than $250,000. It applies only to the part above $250,000, not to everything. Salary sacrifice moves money from income to super, so the total stays the same."),
("What happens if I go over the cap?","The extra amount is added to your taxable income and taxed at your marginal rate, with a 15% offset for the tax your fund already paid. You may be able to use unused cap from the last five years instead (see below)."),
("Can I use unused cap from earlier years?","Yes, if your total super balance was under $500,000 on 30 June of the previous year. Unused cap from up to five earlier years can be carried forward. For example, the cap was $30,000 in 2024–25 and 2025–26."),
]
art='''<h2 id="examples-h">Examples for 2026–27</h2>
<div id="examples">'''+table(['Salary','Sacrifice a year','Tax + Medicare saved','15% tax in super','Extra in super','Less take-home','Net gain'],EX)+'''</div>
<p class="note">Calculated with this page's formula using ATO 2026–27 resident rates, the low income tax offset and the 2% Medicare levy. No HELP debt, no Medicare levy surcharge.</p>
<h2 id="rates">2026–27 figures used</h2>
'''+table(['Item','2026–27'],[
['Concessional contributions cap','$32,500 (was $30,000 in 2024–25 and 2025–26)'],
['Super guarantee (employer)','12% of ordinary pay'],
['Maximum contribution base','$270,830 of pay a year (12% of it is about $32,500)'],
['Tax on contributions in your fund','15%'],
['Division 293 threshold','$250,000 (extra 15% on the part above)'],
['Carry-forward of unused cap','Total super balance under $500,000 on 30 June of the previous year; up to 5 years'],
['Income tax rates','Nil to $18,200 · 15% to $45,000 · 30% to $135,000 · 37% to $190,000 · 45% above'],
['Medicare levy','2%'],
])+'''
<h3>How much room is left under the cap?</h3>
'''+table(['Salary','Employer super (12%)','Room left to sacrifice'],ROOM)+'''
<p class="note">Room left = $32,500 − employer super. Not counting any unused cap you carry forward.</p>
<h2 id="how">How salary sacrifice works</h2>
<p><b>Example first.</b> You earn $100,000 and sacrifice $10,000. Your taxable income becomes $90,000. You pay 30% tax + 2% Medicare less on that $10,000, so you save <b>$3,200</b>. The $10,000 goes to super, where the fund takes 15% ($1,500). <b>$8,500</b> stays in super. Your pay drops by only <b>$6,800</b>.</p>
<ul><li><b>Salary sacrifice</b>: you ask your employer to pay part of your salary into super instead of your bank account.</li>
<li><b>Concessional contributions</b>: before-tax money going into super. Employer super and salary sacrifice both count.</li>
<li><b>Tax saved</b> = income tax and Medicare on your salary − the same on (salary − sacrifice).</li>
<li><b>Extra in super</b> = sacrifice − 15% contributions tax (− Division 293 tax, if any).</li>
<li><b>Net gain</b> = extra in super − drop in take-home pay.</li></ul>
<p>The money is locked in super until you reach preservation age and retire, or meet another condition of release. That is the main cost.</p>
<h2 id="tips">Tips and common mistakes</h2>
<ul><li><b>Count your employer's 12%.</b> It uses up part of the $32,500 cap before you sacrifice anything.</li>
<li><b>Bonuses count too.</b> A big bonus can push employer super and sacrifice over the cap.</li>
<li><b>Division 293 is not 30% on everything.</b> It is an extra 15% only on the part of income + contributions above $250,000. This calculator works out that part.</li>
<li><b>Two jobs?</b> Add up the employer super from both when you check the cap.</li>
<li><b>Ask about the arrangement in writing</b> before the pay period starts. Sacrifice only applies to future pay.</li></ul>
<h2 id="faq" style="margin-top:22px">Salary sacrifice FAQ</h2>'''+''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in FAQ)+'''
<p class="note">Sources (checked '''+CHK+'''): <a href="https://www.ato.gov.au/rates/individual-income-tax-rates/" rel="nofollow">ATO – Individual income tax rates</a>; <a href="https://www.ato.gov.au/individuals-and-families/income-deductions-offsets-and-records/tax-offsets/low-income-tax-offset" rel="nofollow">ATO – Low income tax offset</a>; <a href="https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/medicare-levy/medicare-levy-reduction/medicare-levy-reduction-for-low-income-earners" rel="nofollow">ATO – Medicare levy reduction</a>; <a href="https://www.ato.gov.au/tax-rates-and-codes/key-superannuation-rates-and-thresholds/contributions-caps" rel="nofollow">ATO – Contributions caps</a>; <a href="https://www.ato.gov.au/businesses-and-organisations/super-for-employers/payday-super/paying-super-on-payday/what-payments-are-qualifying-earnings/maximum-contributions-base" rel="nofollow">ATO – Maximum contribution base</a>; <a href="https://www.ato.gov.au/tax-rates-and-codes/key-superannuation-rates-and-thresholds/division-293-tax" rel="nofollow">ATO – Division 293 tax</a>; <a href="https://www.ato.gov.au/individuals-and-families/super-for-individuals-and-families/super/growing-and-keeping-track-of-your-super/how-to-save-more-in-your-super/salary-sacrificing-super" rel="nofollow">ATO – Salary sacrificing super</a>. Examples use this calculator's formula.</p>'''
out=build(P,'Salary Sacrifice Calculator 2026-27 – Tax Saved, Super Added, Cap',
 'Work out the tax you save, what lands in super and the take-home cost of salary sacrifice in 2026–27, with the $32,500 cap, 12% SG and Division 293.',
 art,FAQ,form=form,calc=calc)
add_top(out,[('By','Hong Life Calculators'),('Checked',CHK),('Sources','Australian Taxation Office')],
 [('form','Calculator'),('examples-h','Examples'),('rates','2026–27 figures'),('how','How it works'),('tips','Tips'),('faq','FAQ')],'On this page',('#examples','en'))
print(out)
