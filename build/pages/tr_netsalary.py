import sys; sys.path.insert(0,'/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
T=[(190000,.15),(400000,.20),(1500000,.27),(5300000,.35),(float('inf'),.40)];MW=33030
def prog(x):
    t=0;lo=0
    for hi,r in T:
        if x>lo:t+=(min(x,hi)-lo)*r
        lo=hi
    return max(0,t)
def net(b):
    sg=min(b,297270)*.15;mt=b-sg;mmt=MW*.85;cm=cw=0;rows=[];tot=0
    for m in range(12):
        t=prog(cm+mt)-prog(cm);e=prog(cw+mmt)-prog(cw);cm+=mt;cw+=mmt
        it=max(0,t-e);st=max(0,(b-MW)*.00759);n=b-sg-it-st;tot+=n;rows.append((round(it,2),round(n,2)))
    return sg,max(0,(b-MW)*.00759),rows,tot
P='/tr/net-salary-calculator.html'
t=lambda x:f"TL {x:,.0f}"
t2=lambda x:f"TL {x:,.2f}"
ex=[]
for b in [33030,50000,80000,150000,350000]:
    sg,st,rows,tot=net(b); ex.append([t(b),t(sg),t2(st),t(rows[0][1]),t(rows[11][1]),t(tot/12)])
print(ex)
assert round(net(80000)[3]/12)==57232
br=[['Up to TL 190,000','15%','—'],['TL 190,000 – 400,000','20%','TL 28,500 on the first 190,000'],['TL 400,000 – 1,500,000','27%','TL 70,500 on the first 400,000'],['TL 1,500,000 – 5,300,000','35%','TL 367,500 on the first 1,500,000'],['Above TL 5,300,000','40%','TL 1,697,500 on the first 5,300,000']]
fig=[['Gross minimum wage','TL 33,030 a month','TL 1,101 a day. Income tax and stamp tax on this amount are exempt for every employee.'],
     ['Net minimum wage','TL 28,075.50 a month','33,030 minus 15% employee SGK and unemployment insurance'],
     ['Employee SGK (social security)','14%','Pension, health and other insurance'],
     ['Employee unemployment insurance','1%','Paid together with SGK'],
     ['SGK ceiling (maximum base)','TL 297,270 a month','9 × minimum wage. Pay above this has no SGK deduction.'],
     ['Stamp tax','0.759%','Only on the part of gross pay above the minimum wage']]
FAQ=[
("What is TL 80,000 gross in net salary in 2026?","On average about <b>TL 57,232</b> a month. In January you get about TL 61,655; by December about TL 54,899, because income tax rises as your yearly total moves into higher brackets. TL 12,000 a month goes to SGK and unemployment insurance."),
("What is the net minimum wage in 2026?","<b>TL 28,075.50</b> a month. The gross minimum wage is TL 33,030; only the 15% employee SGK and unemployment share is deducted, because income tax and stamp tax on the minimum wage are exempt."),
("Why does my net salary go down later in the year?","Turkish income tax on wages is cumulative. Your taxable pay is added up from January, and when the total passes TL 190,000, TL 400,000 and so on, the extra pay is taxed at 20%, 27% and higher. So the same gross salary gives less net pay in later months."),
("What are the 2026 income tax brackets for wages?","15% up to TL 190,000, 20% up to TL 400,000, 27% up to TL 1,500,000, 35% up to TL 5,300,000 and 40% above that, on the yearly cumulative taxable income."),
("How is the minimum wage exemption applied above the minimum wage?","Everyone gets it. Each month the calculator works out the income tax that would be due on the minimum wage (after SGK) and subtracts it from your income tax. Stamp tax is charged only on the part of gross pay above TL 33,030."),
("Is there an SGK ceiling?","Yes. In 2026 the monthly SGK base is capped at TL 297,270. On a TL 350,000 salary, the 15% deduction is TL 44,590.50, not TL 52,500."),
]
art='''<h2 id="figures">2026 payroll figures in Türkiye</h2>
'''+table(['Item','2026 figure','What it means'],fig)+'''
<h2 id="brackets">2026 income tax brackets for wages</h2>
'''+table(['Cumulative taxable income in the year','Rate','Tax on lower brackets'],br)+'''
<h2 id="ex">Gross to net examples (2026)</h2>
<div id="examples">'''+table(['Gross a month','SGK + unemployment','Stamp tax','Net in January','Net in December','Average net a month'],ex)+'''</div>
<ul><li><b>Minimum wage (TL 33,030).</b> Only the 15% SGK share is deducted, so net pay is TL 28,075.50 all year.</li>
<li><b>TL 80,000 gross.</b> SGK and unemployment take TL 12,000. Stamp tax is (80,000 − 33,030) × 0.759% = TL 356.50. January income tax is about TL 5,989 after the exemption, so net pay is about TL 61,655.</li>
<li><b>TL 350,000 gross.</b> SGK is capped: 15% × 297,270 = TL 44,590.50. Net falls from about TL 255,633 in January to TL 201,725 in December.</li></ul>
<p class="note">Calculated with this calculator’s formula on 4 December 2026 for a single employee with no other income or special deductions.</p>
<h2 id="how">How gross to net is calculated</h2>
<ul><li><b>Gross salary</b> (brüt) is your pay before deductions. <b>Net salary</b> (net) is what reaches your bank account.</li>
<li><b>Step 1 – SGK.</b> 14% social security + 1% unemployment insurance = 15% of gross, up to the TL 297,270 ceiling.</li>
<li><b>Step 2 – Income tax base.</b> Gross minus SGK. This is added to the total for the year so far.</li>
<li><b>Step 3 – Income tax.</b> Tax on the new yearly total minus tax on last month’s total, using the brackets. Then the tax on the minimum wage is subtracted (minimum wage exemption).</li>
<li><b>Step 4 – Stamp tax.</b> 0.759% of gross above TL 33,030.</li>
<li><b>Net</b> = gross − SGK − income tax − stamp tax.</li></ul>
<h2 id="tips">Tips and common mistakes</h2>
<ul><li><b>Compare offers on yearly net, not January net.</b> January is always the highest month.</li>
<li><b>Gross or net?</b> Many job offers in Türkiye are given as net pay. Ask which one is meant.</li>
<li><b>Not included:</b> private pension (BES) contributions, union fees, disability allowance and other special cases.</li>
<li><b>Bonuses</b> add to your cumulative income, so they can push later months into a higher bracket.</li></ul>
<h2 id="faq" style="margin-top:22px">Net salary FAQ</h2>'''+''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in FAQ)+'''
<p class="note">Sources (checked 4 December 2026): <a href="https://www.turmob.org.tr/ekutuphane/Read/c1bb99dd-0b47-4072-b2a3-f62c992cb53c" rel="nofollow">Gelir Vergisi Genel Tebliği (Seri No: 332), Official Gazette 31 December 2025 – 2026 wage tariff (via TÜRMOB)</a>; <a href="https://csgb.gov.tr/poco-pages/asgari-ucret/" rel="nofollow">Ministry of Labour (ÇSGB) – 2026 minimum wage: gross TL 33,030, employee SGK 14%, unemployment 1%, net TL 28,075.50</a>; <a href="https://www.ismmmo.org.tr/dosya/5846/Mevzuat-Dosya/09012026-2026-2-prime-esas-kazanclar.pdf" rel="nofollow">SGK Genelgesi 2026/2 – minimum wage TL 33,030, SGK ceiling TL 297,270 (via İSMMMO)</a>. <a href="https://www.turmob.org.tr/ekutuphane/Read/2f3bf7b2-2f58-43ee-992b-cb8119fece30" rel="nofollow">Damga Vergisi Genel Tebliği (Seri No: 71) – stamp tax on wages 0.759% in 2026 (via TÜRMOB)</a>. Examples use this calculator’s own formula. Not tax advice.</p>'''
out=build(P,'Türkiye Net Salary Calculator 2026 – Gross to Net (Brüt Net Maaş)',
 'Turn a 2026 gross salary in Türkiye into monthly net pay: SGK 15%, income tax brackets 15–40%, minimum wage exemption and stamp tax, with examples.',
 art,FAQ)
add_top(out,[('By','Hong Life Calculators'),('Checked','4 December 2026'),('Sources','Tebliğ 332, ÇSGB, SGK Circular 2026/2')],
 [('form','Calculator'),('figures','2026 figures'),('brackets','Tax brackets'),('ex','Examples'),('how','How it works'),('tips','Tips'),('faq','FAQ')],'On this page',('#examples','en'))
print(out)
