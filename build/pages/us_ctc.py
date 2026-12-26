import sys,math; sys.path.insert(0,'/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
P='/us/child-tax-credit-calculator.html'
CHK='December 1, 2026'
STD={'single':16100,'mfj':32200,'mfs':16100,'hoh':24150}
BR={'single':[12400,50400,105700,201775,256225,640600],'mfj':[24800,100800,211400,403550,512450,768700],'mfs':[12400,50400,105700,201775,256225,384350],'hoh':[17700,67450,105700,201750,256200,640600]}
RT=[.10,.12,.22,.24,.32,.35,.37]
def fed(ti,st):
    t=0;lo=0;b=BR[st]
    for i in range(7):
        hi=b[i] if i<6 else 1e18
        if ti>lo: t+=(min(ti,hi)-lo)*RT[i]
        lo=hi
    return t
def ctc(st,k,o,agi,e):
    full=2200*k+500*o;th=400000 if st=='mfj' else 200000;red=math.ceil(max(0,agi-th)/1000)*50;cr=max(0,full-red)
    tax=fed(max(0,agi-STD[st]),st);nonref=min(cr,tax);kid=max(0,min(cr,2200*k));ref=min(1700*k,.15*max(0,e-2500),max(0,kid-nonref))
    return dict(full=full,red=red,cr=cr,tax=tax,nonref=nonref,ref=ref,tot=nonref+ref)
u=lambda x:f"${x:,.0f}"
lab={'single':'Single','mfj':'Married filing jointly','hoh':'Head of household'}
cases=[('mfj',2,0,85000),('hoh',1,0,30000),('hoh',2,0,18000),('single',1,0,12000),('mfj',3,0,150000),('mfj',2,0,430000)]
R=[]
for st,k,o,a in cases:
    d=ctc(st,k,o,a,a); print(st,k,a,d)
    R.append([lab[st],str(k),u(a),u(d['tax']),u(d['cr']),u(d['nonref']),u(d['ref']),u(d['tot'])])
FAQ=[
("How much is the child tax credit for 2026?","$2,200 for each qualifying child under 17. Up to $1,700 of it per child can be paid to you as a refund even if you owe no tax. Other dependents get $500, which is not refundable."),
("What income do you need to get the full child tax credit?","Two things matter. The refundable part is 15% of earned income above $2,500, so you need about $13,834 of earnings to get the full $1,700 for one child. The credit starts to shrink above $200,000 of modified AGI ($400,000 married filing jointly)."),
("At what income does the child tax credit phase out?","It drops by $50 for every $1,000 (or part of $1,000) of modified AGI over $200,000, or $400,000 for married couples filing jointly. A couple with 2 children and $430,000 MAGI loses $1,500 and gets $2,900."),
("How much refund do I get for the child tax credit?","The refundable part (additional child tax credit) is the smallest of: $1,700 per child, 15% of earned income over $2,500, and the part of the credit your tax did not use. A single parent earning $18,000 with 2 children gets $2,325."),
("Does my child need a Social Security number?","Yes. The child needs an SSN valid for employment, issued before the return's due date. From 2025, you (or at least one spouse on a joint return) also need a valid SSN. A child without one may still count for the $500 credit for other dependents."),
("Does a 17-year-old qualify?","No. The child must be under 17 at the end of the year. A 17- or 18-year-old dependent can count for the $500 credit for other dependents instead."),
]
art='''<h2 id="ex2">2026 examples</h2>
<div id="examples">'''+table(['Filing status','Children','Income (MAGI = earned)','Income tax before credit','Credit after phase-out','Used against tax','Refundable (ACTC)','Total benefit'],R)+'''</div>
<ul><li><b>Married, 2 kids, $85,000:</b> tax before credits is $5,840. The full <b>$4,400</b> is used against it.</li>
<li><b>Head of household, 1 kid, $30,000:</b> tax is $585. That is wiped out and $1,615 more is refunded: <b>$2,200</b> in total.</li>
<li><b>Head of household, 2 kids, $18,000:</b> no income tax. The refund is 15% × ($18,000 − $2,500) = <b>$2,325</b>.</li>
<li><b>Married, 2 kids, $430,000:</b> $30,000 over the $400,000 limit cuts the credit by $1,500, to <b>$2,900</b>.</li></ul>
<p class="note">Calculated with this page's formula: 2026 standard deduction and tax brackets, no other credits or income adjustments, earned income equal to MAGI.</p>
<h2 id="figures">2026 official figures</h2>
'''+table(['Item','2026 figure','Notes'],[
['Child tax credit','$2,200 per qualifying child','Child must be under 17 at the end of the year.'],
['Refundable part (ACTC)','Up to $1,700 per child','Paid even if you owe no tax.'],
['Earned income rule','15% of earned income over $2,500','Limits the refundable part.'],
['Credit for other dependents','$500 each','For example a 17-year-old or a dependent parent. Not refundable.'],
['Phase-out','$50 per $1,000 of MAGI over $200,000','$400,000 for married filing jointly.'],
['Standard deduction','$16,100 single / MFS · $32,200 joint · $24,150 head of household','Used to estimate your tax before credits.'],
['SSN rule','Child: SSN valid for employment. You: valid SSN (one spouse if joint).','Required since tax year 2025.'],
])+'''
<h2 id="how">How the calculator works</h2>
<p>Example first. A head of household with one child earns $30,000. Taxable income is $30,000 − $24,150 standard deduction = $5,850. Tax at 10% is <b>$585</b>. The $2,200 credit wipes out that $585. Of the $1,615 left, up to $1,700 can be refunded, and 15% × ($30,000 − $2,500) = $4,125 is more than enough. So <b>$1,615</b> comes back as a refund: $2,200 in total.</p>
<ul><li><b>Credit</b> = $2,200 × children + $500 × other dependents.</li>
<li><b>Phase-out</b> = $50 for each $1,000 (or part) of MAGI over the limit.</li>
<li><b>Used against tax</b> = the credit, up to your income tax.</li>
<li><b>Refundable part</b> = the smallest of $1,700 per child, 15% × (earned income − $2,500), and the unused child credit.</li>
<li><b>MAGI</b> (modified adjusted gross income): for most people this is the same as AGI on Form 1040.</li></ul>
<h2 id="tips">Common mistakes</h2>
<ul><li><b>Counting a child who turned 17.</b> Age is checked on December 31.</li>
<li><b>Expecting the full $2,200 as a refund.</b> Only up to $1,700 per child is refundable. The rest only reduces tax you owe.</li>
<li><b>Forgetting Schedule 8812.</b> You claim the credit on Schedule 8812 with Form 1040.</li>
<li><b>Using gross pay for MAGI.</b> 401(k) contributions and other pre-tax deductions lower it.</li></ul>
<h2 id="faq" style="margin-top:22px">Child tax credit FAQ</h2>'''+''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in FAQ)+'''
<p class="note">Sources (checked '''+CHK+'''): <a href="https://www.irs.gov/irb/2025-45_IRB" rel="nofollow">IRS – Rev. Proc. 2025-32 (2026 amounts, brackets and standard deduction)</a>; <a href="https://uscode.house.gov/view.xhtml?req=granuleid:USC-prelim-title26-section24&num=0&edition=prelim" rel="nofollow">26 U.S.C. §24 (as amended by P.L. 119-21)</a>; <a href="https://www.irs.gov/instructions/i1040s8" rel="nofollow">IRS – Instructions for Schedule 8812</a>. Examples use this calculator's formula. Not tax advice.</p>'''
out=build(P,'Child Tax Credit Calculator 2026 – $2,200 per Child, $1,700 Refundable',
 'Estimate your 2026 child tax credit: $2,200 per child under 17, up to $1,700 refundable, $500 for other dependents, phase-out over $200,000 ($400,000 joint).',
 art,FAQ)
add_top(out,[('By','Hong Life Calculators'),('Checked',CHK),('Sources','IRS, U.S. Code')],
 [('form','Calculator'),('ex2','Examples'),('figures','2026 figures'),('how','How it works'),('tips','Common mistakes'),('faq','FAQ')],'On this page',('#examples','en'))
print(out)
