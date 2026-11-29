import sys; sys.path.insert(0,'/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
P='/ca/rrif-minimum-withdrawal-calculator.html'
D='November 29, 2026'
form='''<form class="card" id="form" onsubmit="return false"><h2>Your numbers</h2><label class="f"><span>RRIF value on January 1, 2026</span><div class="money"><input id="b" inputmode="decimal" value="400,000"></div></label><label class="f"><span>Age on January 1, 2026</span><input id="a" inputmode="decimal" value="72"><small>If you chose your spouse’s or common-law partner’s age when you opened the RRIF, enter their age.</small></label><label class="f"><span>Planned withdrawal for 2026 (optional)</span><div class="money"><input id="x" inputmode="decimal" value="0"></div></label><label class="f"><span>Where you live</span><select id="q"><option value="n" selected>Outside Quebec</option><option value="q">Quebec</option></select></label></form>'''
calc='''function calc(){const b=num('b'),a=Math.round(num('a')),qc=$('q').value==='q';if(b<=0)return big('2026 minimum withdrawal','—','Enter your RRIF value');
 if(a<1||a>120)return big('2026 minimum withdrawal','—','Enter your age');
 const f=a>=95?20:a>=71?FX[a]:100/(90-a),m=b*f/100,W=num('x'),x=Math.max(0,W-m);
 const fr=x<=5000?.1:x<=15000?.2:.3,fq=fr/2,wh=qc?x*(fq+.14):x*fr;
 return big('2026 minimum withdrawal',cad(m,0),pc(f/100,2)+' of '+cad(b,0)+(a<71?' (1 ÷ (90 − '+a+'))':''))+kv([['Per month',cad(m/12,0)],['Withholding tax on the minimum','None'],['Planned withdrawal',W?cad(W,0):'—'],['Amount above the minimum',cad(x,0)],[qc?'Withholding on the excess (federal '+pc(fq,0)+' + Quebec 14%)':'Withholding on the excess ('+pc(fr,0)+')',x?cad(wh,0):'—','neg']].concat(W&&W<m?[['Below the minimum by',cad(m-W,0),'neg']]:[]))+'<p class="note">No minimum is required in the year you open the RRIF; the first minimum is for the following year. Withholding is only a prepayment: the whole withdrawal is taxable income on your return.</p>'}'''
FX={71:5.28,72:5.4,73:5.53,74:5.67,75:5.82,76:5.98,77:6.17,78:6.36,79:6.58,80:6.82,81:7.08,82:7.38,83:7.71,84:8.08,85:8.51,86:8.99,87:9.55,88:10.21,89:10.99,90:11.92,91:13.06,92:14.49,93:16.34,94:18.79}
def mn(b,a): f=20 if a>=95 else FX[a] if a>=71 else 100/(90-a); return f,b*f/100
C=lambda x:f"${x:,.0f}"
cases=[(300000,65),(500000,71),(400000,72),(350000,75),(250000,80),(150000,85),(100000,95)]
rows=[]
for b,a in cases:
    f,m=mn(b,a);print(b,a,f,m);rows.append([str(a),C(b),f"{f:.2f}%",C(m),C(m/12)])
ex='<div id="examples">'+table(['Age on Jan 1','RRIF value','Factor','2026 minimum','Per month'],rows)+'</div>'
f72,m72=mn(400000,72)
wrows=[['Up to $5,000','10%','5% federal + 14% Quebec = 19%'],['$5,000.01 to $15,000','20%','10% federal + 14% Quebec = 24%'],['Over $15,000','30%','15% federal + 14% Quebec = 29%']]
fac=table(['Age','Factor','Age','Factor'],[[str(a),f"{FX[a]:.2f}%",str(a+12),f"{FX[a+12]:.2f}%"] for a in range(71,83)]+[['95 and over','20.00%','Under 71','1 ÷ (90 − age)']])
FAQ=[
("What is the RRIF minimum withdrawal at 72?",f"5.40% of the RRIF’s value on January 1. On $400,000 that is {C(m72)} for the year, or {C(m72/12)} a month."),
("How is the RRIF minimum calculated under 71?","Divide 1 by (90 minus your age on January 1). At 65 that is 1 ÷ 25 = 4.00%, so $300,000 gives a $12,000 minimum."),
("Is tax withheld on the RRIF minimum?","No. Your financial institution does not withhold tax on the minimum amount. It withholds only on the part you take above the minimum. You still pay income tax on the whole amount when you file your return."),
("How much tax is withheld if I take more than the minimum?","Outside Quebec: 10% on an excess up to $5,000, 20% from $5,000.01 to $15,000 and 30% above $15,000. In Quebec the federal rates are 5%, 10% and 15%, plus 14% Quebec tax. Example: $10,000 over the minimum → $2,000 withheld outside Quebec, $2,400 in Quebec."),
("Can I use my spouse’s age for the RRIF minimum?","Yes, if your spouse or common-law partner is younger and you choose it on the original RRIF application. The minimum is then lower. Once made, the choice can’t be changed."),
("When do I have to convert my RRSP to a RRIF?","By December 31 of the year you turn 71. The first minimum withdrawal is due in the year after the RRIF is set up.")]
art='''<h2 id="factors">CRA minimum factors</h2>
'''+fac+'''
<p class="note">Factors from the Income Tax Regulations, s. 7308, for RRIFs set up after 1992. For “qualifying RRIFs” (pre-1993) the age-71 factor is 5.26%.</p>
<h2 id="ex">2026 minimums at common ages (calculator results)</h2>
'''+ex+'''
<h2 id="tax">Withholding tax on amounts above the minimum</h2>
'''+table(['Amount above the minimum','Outside Quebec','Quebec'],wrows)+'''
<p class="note">Withholding is a prepayment of tax, not the final tax. Your real tax depends on your total income for the year.</p>
<h2 id="how">How it works</h2>
<p><b>Example first:</b> your RRIF is worth $400,000 on January 1, 2026 and you are 72 that day. The factor for 72 is 5.40%. $400,000 × 5.40% = <b>$21,600</b>. You must take at least this during 2026 – in one payment or spread over the year (about $1,800 a month).</p>
<ul><li><b>RRIF</b> (registered retirement income fund) is what an RRSP turns into when you start drawing an income from it.</li>
<li>The minimum uses the <b>value on January 1</b> and your <b>age on January 1</b>.</li>
<li>The factor rises with age, reaching 20% from age 95.</li>
<li>There is no maximum: you can take more, but tax is withheld on the extra.</li></ul>
<h2 id="tips">Tips</h2>
<ul><li><b>Younger spouse?</b> Using their age lowers the minimum – but you must choose it when you open the RRIF.</li>
<li><b>Pension credit and splitting.</b> From age 65, RRIF payments count for the pension income amount (up to $2,000 on line 31400) and can be split with your spouse or common-law partner.</li>
<li><b>Watch the timing.</b> Taking the minimum late in the year keeps more money growing tax-sheltered for longer.</li>
<li><b>Large withdrawal?</b> Splitting it into several smaller payments does not reduce your final tax; it only changes what is withheld up front.</li></ul>
<h2 id="faq" style="margin-top:22px">FAQ</h2>'''+''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in FAQ)+f'''
<p class="note">Sources (checked {D}): <a href="https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/completing-slips-summaries/t4rsp-t4rif-information-returns/payments/chart-prescribed-factors.html" rel="nofollow">CRA – Chart, prescribed factors</a>; <a href="https://laws-lois.justice.gc.ca/eng/regulations/C.R.C.,_c._945/section-7308.html" rel="nofollow">Income Tax Regulations s. 7308</a>; <a href="https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/completing-slips-summaries/t4rsp-t4rif-information-returns/payments/minimum-amount-a-rrif.html" rel="nofollow">CRA – Minimum amount from a RRIF</a>; <a href="https://www.canada.ca/en/revenue-agency/services/forms-publications/publications/t4040/rrsps-other-registered-plans-retirement.html" rel="nofollow">CRA – RRSPs and other registered plans for retirement (T4040)</a>; <a href="https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/rrsps-related-plans/making-withdrawals/tax-rates-on-withdrawals.html" rel="nofollow">CRA – Tax rates on withdrawals</a>; <a href="https://www.revenuquebec.ca/en/businesses/source-deductions-and-employer-contributions/special-cases-source-deductions-and-employer-contributions/payments-from-an-rrsp-a-vrsp-a-prpp-or-a-rrif/" rel="nofollow">Revenu Québec – Payments from a RRIF</a>; <a href="https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/about-your-tax-return/tax-return/completing-a-tax-return/deductions-credits-expenses/line-31400-pension-income-amount.html" rel="nofollow">CRA – Line 31400</a>; <a href="https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/pension-income-splitting.html" rel="nofollow">CRA – Pension income splitting</a>. Estimates only — not tax advice.</p>'''
out=build(P,'RRIF Minimum Withdrawal Calculator 2026 – CRA Factors by Age',
 'Your 2026 RRIF minimum withdrawal from the CRA factor for your age (5.40% at 72, 1/(90 − age) under 71), monthly amount and withholding tax above the minimum.',art,FAQ,form=form,calc=calc)
add_top(out,[('By','Hong Life Calculators'),('Checked',D),('Sources','CRA, Income Tax Regulations, Revenu Québec')],
 [('form','Calculator'),('factors','CRA factors'),('ex','Minimums by age'),('tax','Withholding tax'),('how','How it works'),('tips','Tips'),('faq','FAQ')],'On this page',('#examples','en'))
print(out)
