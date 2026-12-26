import sys,re; sys.path.insert(0,'/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
P='/ca/donation-tax-credit-calculator.html'
CHK='December 2, 2026'
TOP=258482
def cr(d0,i):
    d=min(d0,i*.75);a=min(d,200);rest=max(0,d-200);hi=min(rest,max(0,i-TOP))
    return d,a*.14,(rest-hi)*.29,hi*.33
c=lambda v:'$'+format(round(v),',')
EX=[]
for d0,i in [(100,60000),(500,60000),(1500,90000),(5000,120000),(10000,300000)]:
    d,x,y,z=cr(d0,i);t=x+y+z;EX.append([c(d0),c(i),c(x),c(y),c(z),c(t),f"{t/d*100:.1f}%"])
for e in EX:print(e)
calc='''function calc(){const d0=num('d'),i=num('i'),d=Math.min(d0,i*.75),a=Math.min(d,200),rest=Math.max(0,d-200),hi=Math.min(rest,Math.max(0,i-258482)),cr=a*.14+hi*.33+(rest-hi)*.29;
 const rows=[['First $200 at 14%',cad(a*.14,0)],['Above $200 at 29%',cad((rest-hi)*.29,0)],['Above $200 at 33%',cad(hi*.33,0)],['Effective federal return',pc(d?cr/d:0)]];
 if(d0>d)rows.push(['Over the 75% limit – carry forward up to 5 years',cad(d0-d,0),'neg']);
 return big('Federal tax credit',cad(cr,0),'plus a provincial or territorial credit')+kv(rows)}'''
FAQ=[
("What is the tax credit on $1,500 of donations?","In 2026 it is $405 federal if your taxable income is under $258,482: $28 on the first $200 (14%) and $377 on the other $1,300 (29%). Your province or territory adds its own credit."),
("How much do I get back for donating $100?","$14 federal in 2026. The first $200 of donations each year gets only the lowest rate, 14%. Your provincial credit comes on top."),
("Why is donating more than $200 better?","Every dollar above $200 gets 29% federal (or 33% for high incomes) instead of 14%. Spouses can put both sets of receipts on one return, so only one person pays the low rate on the first $200."),
("When do I get 33% on donations?","When your taxable income is above $258,482 in 2026. The 33% applies to the part of your donations above $200 that is not more than your income above $258,482."),
("How much can I claim in donations in one year?","Up to 75% of your net income (line 23600). In the year of death it is 100%. Unused donations can be carried forward up to 5 years."),
("What if I got something back for my gift?","Subtract it. CRA's example: you give $1,000 and get three $50 tickets. The eligible amount is $1,000 − $150 = $850."),
]
art='''<h2 id="examples-h">Examples for 2026</h2>
<div id="examples">'''+table(['Donations','Taxable income','First $200 at 14%','Above $200 at 29%','Above $200 at 33%','Federal credit','Return'],EX)+'''</div>
<p class="note">Federal credit only, calculated with this page's formula. Your provincial or territorial credit is extra.</p>
<h2 id="rates">2026 federal rules</h2>
'''+table(['Rule','2026'],[
['Rate on the first $200','14% (the lowest federal tax rate; it was 14.5% in 2025)'],
['Rate on donations above $200','29%'],
['Rate for high incomes','33% on the part above $200 that matches taxable income over $258,482'],
['Yearly limit','75% of net income (100% in the year of death)'],
['Carry forward','Up to 5 years (10 years for ecologically sensitive land)'],
['Type','Non-refundable: it lowers tax you owe but is not paid out on its own'],
])+'''
<h2 id="how">How the donation credit works</h2>
<p><b>Example first.</b> You give $1,500 and earn $90,000. The first $200 × 14% = <b>$28</b>. The other $1,300 × 29% = <b>$377</b>. Your federal credit is <b>$405</b>, or 27% of what you gave.</p>
<ul><li><b>Tax credit</b>: an amount taken off the tax you owe. It is not a deduction from income.</li>
<li><b>Non-refundable</b>: if you owe no tax, it cannot give you money back. You can save the donation for a later year.</li>
<li><b>Federal credit</b> = first $200 × 14% + rest × 29% (or 33% for the high-income part).</li></ul>
<h2 id="tips">Tips and common mistakes</h2>
<ul><li><b>Pool receipts with your spouse.</b> The $200 low-rate band applies once per return, so one claim saves money.</li>
<li><b>Save small years up.</b> If you gave $150 this year, you can carry it forward and claim it with next year's gifts to get past $200.</li>
<li><b>Use official receipts.</b> Only gifts to registered charities and other qualified donees count.</li>
<li><b>Don't forget the province.</b> Every province and territory adds a credit. Rates differ, so check your provincial form.</li>
<li><b>Calendar year.</b> Gifts made by December 31, 2026 count for 2026.</li></ul>
<h2 id="faq" style="margin-top:22px">Donation tax credit FAQ</h2>'''+''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in FAQ)+'''
<p class="note">Sources (checked '''+CHK+'''): <a href="https://www.canada.ca/en/revenue-agency/services/tax/individuals/tax-rates-brackets/current-year.html" rel="nofollow">CRA – Tax rates and income brackets (2026)</a>; <a href="https://www.canada.ca/en/department-finance/services/publications/report-impact-reducing-lowest-marginal-personal-income-tax-rate-non-refundable-tax-credits.html" rel="nofollow">Finance Canada – Reducing the lowest tax rate and non-refundable credits</a>; <a href="https://www.canada.ca/en/department-finance/services/publications/federal-tax-expenditures/2026/part-4.html" rel="nofollow">Finance Canada – Report on Federal Tax Expenditures 2026</a>; <a href="https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/about-your-tax-return/tax-return/completing-a-tax-return/deductions-credits-expenses/line-34900-donations-gifts/how-much-claim.html" rel="nofollow">CRA – Line 34900, how much you can claim</a>; Income Tax Act s. 118.1. Examples use this calculator's formula.</p>'''
out=build(P,'Donation Tax Credit Calculator Canada 2026 – 14%, 29% and 33%',
 'Work out your 2026 federal charitable donation tax credit: 14% on the first $200, 29% above, 33% for high incomes. Examples, 75% limit and carry-forward.',
 art,FAQ,calc=calc)
add_top(out,[('By','Hong Life Calculators'),('Checked',CHK),('Sources','CRA, Finance Canada')],
 [('form','Calculator'),('examples-h','Examples'),('rates','2026 rules'),('how','How it works'),('tips','Tips'),('faq','FAQ')],'On this page',('#examples','en'))
print(out)
