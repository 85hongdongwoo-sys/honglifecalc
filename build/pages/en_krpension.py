import sys, json, subprocess, re; sys.path.insert(0,'/home/claude/honglifecalc/build')
from enrich_lib import build, table, faq_html, TOP_CSS
D='/home/claude/honglifecalc/build/pages/'
P='/en/korea-pension-refund-calculator.html'
CHK='3 December 2026'
REN=open(D+'hl_render_local.js').read()

# Page-local engine (replaces the shared g.js "krpen" spec).
# Floor/ceiling of the standard monthly income by period: NPS 연금보험료 page (history table), checked 2026-12-03.
ENG=r'''/* page-local engine for /en/korea-pension-refund-calculator.html (replaces the shared g.js krpen spec) */
(function(){
const LOC='en-US';
const fmt=(n,d=0)=>(isFinite(n)?n:0).toLocaleString(LOC,{minimumFractionDigits:d,maximumFractionDigits:d});
const krw=n=>'₩'+fmt(Math.round(n));
const $=id=>document.getElementById(id);
const T=o=>(o&&typeof o==='object'&&!Array.isArray(o))?o.en:o;
/* [start year, start month, floor, ceiling] of the standard monthly income (NPS) */
const LIM=[[1995,4,220000,3600000],[2010,7,230000,3680000],[2011,7,230000,3750000],[2012,7,240000,3890000],[2013,7,250000,3980000],
 [2014,7,260000,4080000],[2015,7,270000,4210000],[2016,7,280000,4340000],[2017,7,290000,4490000],[2018,7,300000,4680000],
 [2019,7,310000,4860000],[2020,7,320000,5030000],[2021,7,330000,5240000],[2022,7,350000,5530000],[2023,7,370000,5900000],
 [2024,7,390000,6170000],[2025,7,400000,6370000],[2026,7,410000,6590000]];
const lim=(y,m)=>{let r=LIM[0];for(const L of LIM)if(y*12+m>=L[0]*12+L[1])r=L;return r;};
/* total rate (you + employer): 9% until 2025, 9.5% in 2026, 10% in 2027 */
const rate=y=>y>=2027?0.10:y===2026?0.095:0.09;
function run(v){
  const [ey,em]=String(v.end||'2026-12').split('-').map(Number);
  const n=Math.min(300,Math.max(1,Math.round((v.y||0)*12))), r=Math.max(0,v.int||0)/100/12;
  let total=0,contrib=0,last=null;
  for(let k=n-1;k>=0;k--){ const t=ey*12+(em-1)-k, y=Math.floor(t/12), m=t%12+1, L=lim(y,m);
    const base=Math.min(Math.max(v.m,L[2]),L[3]), c=base*rate(y); contrib+=c; total=total*(1+r)+c; last={base,y,c,L}; }
  const yrs=n%12?(n/12).toFixed(1):String(n/12);
  return {k:'Estimated lump-sum refund', big:krw(total), sub:`${n} months (${yrs} years) of contributions, your half + your employer's half, plus interest`,
    rows:[['Standard monthly income used',`floor ₩${fmt(last.L[2])} · ceiling ₩${fmt(last.L[3])} in ${last.y}`,krw(last.base)],
      ['Last monthly contribution (you + employer)',`${(rate(last.y)*100).toFixed(1).replace('.0','')}% in ${last.y} (half each)`,krw(last.c)],
      ['Total contributions',`9% until 2025 · 9.5% in 2026 · 10% in 2027`,krw(contrib)],
      ['You paid (half)','',krw(contrib/2)],
      ['Interest (approx.)',`${fmt(v.int,1)}% a year, added monthly`,krw(total-contrib)],
      ['__t','Refund estimate',krw(total)]],
    note:'Estimate only. NPS adds interest at the 3-year time-deposit rate set for each year (2.2% for 2026), and part of the refund can be taxed as retirement income. You can claim it if your country is on the NPS list (agreement or reciprocity), or for any period you held an E-8, E-9 or H-2 visa.',
    _n:{total,contrib,n,lastBase:last.base}};
}
const spec={f:[ ['m',{en:'Average monthly salary in Korea (KRW, before tax)'},'money',{en:3500000}],
      ['y',{en:'Years you paid into the National Pension'},'num',{en:5}],
      ['end',{en:'Last month you pay (when you leave)'},'select',[['2026-12',{en:'December 2026'}],['2027-06',{en:'June 2027'}],['2027-12',{en:'December 2027'}]],{en:'2026-12'}],
      ['int',{en:'Interest rate (% a year) – 2.2% is the 2026 rate NPS uses'},'num',{en:2.2}] ], run};
if(typeof module!=='undefined'){ module.exports={run}; return; }
'''

def run(**v):
    js=("const m={exports:{}};new Function('module',"+json.dumps(ENG+'})();')+")(m);"
        "process.stdout.write(JSON.stringify(m.exports.run("+json.dumps(v)+")._n))")
    return json.loads(subprocess.check_output(['node','-e',js]))
W=lambda n:'₩'+f'{round(n):,}'

ex=[]
for m,y,lab in [(2500000,3,'₩2.5M'),(2500000,5,'₩2.5M'),(3500000,5,'₩3.5M'),(5000000,10,'₩5M'),(8000000,5,'₩8M (above the ceiling)')]:
    r=run(m=m,y=y,end='2026-12',int=2.2)
    ex.append([lab,f'{y} years',W(r['contrib']),W(r['contrib']/2),W(r['total']-r['contrib']),'<b>'+W(r['total'])+'</b>'])
d=run(m=3500000,y=5,end='2026-12',int=2.2)
d27=run(m=3500000,y=5,end='2027-12',int=2.2)
e9=run(m=2500000,y=3,end='2026-12',int=2.2)
one=run(m=3000000,y=1,end='2026-12',int=0)
print(ex, d, d27, one)

fig=[['Contribution rate 2026','9.5% of standard monthly income','Employees pay 4.75% and the employer pays 4.75%. It was 9% (4.5% each) until 2025.'],
     ['Contribution rate 2027','10% (5% each)','The rate goes up 0.5 percentage points every year until it reaches 13% in 2033.'],
     ['Standard monthly income, July 2026 – June 2027','Floor ₩410,000 · ceiling ₩6,590,000','Your salary is counted between these limits. Pay above the ceiling is not charged.'],
     ['Standard monthly income, July 2025 – June 2026','Floor ₩400,000 · ceiling ₩6,370,000','Earlier periods have lower ceilings (for example ₩6,170,000 from July 2024).'],
     ['Interest added to the refund','3-year time-deposit rate: 2.2% for 2026','The rate for each year is the average rate banks pay on 1 January. Interest runs from the month after each payment.'],
     ['Deadline to claim','5 years','Counted from the day you become entitled (for example the day you leave Korea).'],
     ['Same-day airport payment','Incheon Airport, weekdays','Cash in foreign currency (no Korean won) after immigration. Your employer must report that you quit by the day before.']]

AGREE='Germany, USA, Canada, Czech Republic, Hungary, Australia, France, Belgium, Bulgaria, Poland, Slovakia, Romania, Austria, India, Türkiye, Switzerland, Brazil, Peru, Luxembourg, Slovenia, Croatia, Uruguay, Philippines, Argentina'
RECI0='Ghana, Sri Lanka, Bermuda, Malaysia, El Salvador, Indonesia, Kenya, Kazakhstan, Hong Kong, Trinidad and Tobago, Sudan, Colombia, Vanuatu, Tunisia, Uganda, Cambodia, Solomon Islands'
RECI1='Grenada, Jordan, St. Vincent and the Grenadines, Zimbabwe, Cameroon, Thailand, Bhutan, Laos'

FAQ=[
("How much national pension refund will I get?",f"Roughly 9–10% of your monthly salary for every month you worked, plus a little interest. For example, ₩3.5 million a month for 5 years (ending December 2026) gives about {W(d['contrib'])} in contributions and about <b>{W(d['total'])}</b> with interest at 2.2%. Half of it is the part you paid, half is your employer's part."),
("Which countries are eligible for the Korea pension refund?",f"Nationals of 24 social security agreement countries ({AGREE}) and of 26 reciprocity countries: {RECI0} (any insured period); {RECI1} (at least 1 year); Belize (at least 6 months). Workers on an E-8, E-9 or H-2 visa can claim for those periods whatever their nationality (NPS list as of 15 June 2026)."),
("How do I claim the national pension refund in Korea?","Before you leave, go to any NPS local office with the application form, your passport, your Alien Registration Card, proof of your bank account and proof that you leave within one month (such as a plane ticket). After you leave, you can apply by mail or through an agent, with your documents attested by a Korean consulate or an apostille. In Mongolia, Uzbekistan, Thailand, Sri Lanka, Kyrgyzstan and Indonesia you can also apply through the home-country social insurance office."),
("Can I get my pension refund at Incheon Airport?","Yes, on weekdays, if you applied in advance and your employer reported that you quit by the day before you fly. It is paid in cash in a foreign currency (not Korean won) after immigration. It is not available on weekends, public holidays or the last business day of December, so give NPS a Korean or overseas bank account as a backup."),
("Do I get my employer's share back too?","Yes. For employees the contribution is split half and half (4.75% each in 2026), and the refund is worked out on the whole amount paid for you, plus interest. That is why the refund is about twice what you see deducted on your payslip."),
("Is there a deadline, and is the refund taxed?","You must claim within 5 years of becoming entitled, or the right ends. Part of the refund (from contributions paid since 2002) can be taxed as retirement income, so the amount paid can be a little lower than the estimate."),
]

art=f'''<h2 id="figures">Official figures for 2026 and 2027</h2>
'''+table(['Item','Figure','What it means'],fig)+f'''
<h2 id="who">Who can get the refund?</h2>
<p>The <b>lump-sum refund</b> (반환일시금) is the National Pension money you paid, given back in one payment, with interest. A foreigner can get it in three cases:</p>
<ul><li><b>Social security agreement</b> with Korea that includes the refund (24 countries): {AGREE}.</li>
<li><b>Reciprocity</b> – your country pays Koreans a similar refund (26 countries): {RECI0} (any insured period); {RECI1} (at least 1 year insured); Belize (at least 6 months).</li>
<li><b>Visa</b> – for any period you held an <b>E-8</b> (seasonal work), <b>E-9</b> (non-professional employment) or <b>H-2</b> (working visit) visa, whatever your nationality.</li></ul>
<p class="note">List from the National Pension Service, as of 15 June 2026. If your country is not listed and your visa was not E-8, E-9 or H-2, ask NPS before you leave: you may get a pension later instead.</p>
<h2 id="ex">Refund examples</h2>
<div id="examples">'''+table(['Monthly salary','Years paid','Total contributions','You paid (half)','Interest at 2.2%','Refund estimate'],ex)+f'''</div>
<ul><li>An <b>E-9 worker earning ₩2.5 million</b> for 3 years gets back about <b>{W(e9['total'])}</b>.</li>
<li>At <b>₩8 million</b> a month, only the ceiling counts (₩6,590,000 from July 2026), so the refund is lower than 9% of the real salary.</li>
<li>If you stay one more year and leave in December 2027, the ₩3.5 million example becomes about {W(d27['total'])}, because the 2027 rate is 10%.</li></ul>
<p class="note">All examples: contributions end in December 2026, interest 2.2% a year added monthly. Made with this page's calculator.</p>
<h2 id="how">How the refund is worked out</h2>
<p>Example first. You earn ₩3,000,000 a month in 2026. Each month 9.5% is paid for you: ₩142,500 from you and ₩142,500 from your employer, so ₩285,000 a month. After 12 months that is ₩3,420,000. NPS then adds interest and pays it all back.</p>
<ul><li><b>Standard monthly income</b> = your monthly salary, but never below the floor or above the ceiling.</li>
<li><b>Monthly contribution</b> = standard monthly income × 9% (until 2025), 9.5% (2026) or 10% (2027).</li>
<li><b>Interest</b> = the 3-year time-deposit rate for each year, counted from the month after each payment to the month you lose coverage.</li>
<li><b>Refund</b> = all contributions + interest.</li></ul>
<p>The calculator uses one interest rate for every year. NPS uses the real rate of each year, so your actual refund can be a bit different.</p>
<h2 id="tips">Tips before you leave Korea</h2>
<ul><li><b>Ask your employer to report that you quit.</b> NPS can only pay after your coverage ends. For airport payment it must be done by the day before you fly.</li>
<li><b>Apply in the last month.</b> You can apply before you leave if you can prove you leave within one month.</li>
<li><b>Give a bank account as a backup.</b> A Korean or overseas account helps if airport payment is not possible.</li>
<li><b>Keep copies.</b> Your passport, Alien Registration Card and bank details make a later claim from abroad much easier.</li>
<li><b>Do not wait too long.</b> After 5 years the right to the refund ends.</li></ul>
'''+faq_html(FAQ,'Frequently asked questions').replace('<h2 style="margin-top:22px">','<h2 id="faq" style="margin-top:22px">',1)+f'''
<p class="note">Sources (checked {CHK}): <a href="https://www.nps.or.kr/eng/ntnlpnsplan/frgnrlpsmrfnd/getOHAI0015M0.do" rel="nofollow">National Pension Service – Foreigners and lump-sum refund</a>; <a href="https://www.nps.or.kr/pnsinfo/ntpsklg/getOHAF0084M0.do" rel="nofollow">NPS – Benefits for foreigners (Korean)</a>; <a href="https://nps.or.kr/pnsinfo/ntpsklg/getOHAF0079M0.do?menuId=MN24001123" rel="nofollow">NPS – Lump-sum refund and interest rate (Korean)</a>; <a href="https://www.nps.or.kr/pnsinfo/ntpsklg/getOHAF0038M0.do" rel="nofollow">NPS – Contributions, floor and ceiling (Korean)</a>; <a href="https://mohw.go.kr/menu.es?mid=a10714060000" rel="nofollow">Ministry of Health and Welfare – pension reform: 9.5% in 2026, 10% in 2027, 13% in 2033 (Korean)</a>; <a href="https://www.nps.or.kr/pnsinfo/ntpsklg/getOHAF0088M0.do" rel="nofollow">NPS – Tax on pension benefits (Korean)</a>. Estimates only; NPS decides the final amount.</p>'''

out=build(P,'Korea Pension Refund Calculator 2026 – Lump-Sum for Foreigners',
 'How much National Pension refund will you get when you leave Korea? 2026 rate 9.5%, 10% in 2027, 2.2% interest, eligible countries, E-9 visa and how to claim.',art,FAQ)
s=open(out,encoding='utf-8').read()
# remove the old short help section; page-local engine instead of the shared g.js spec
s=re.sub(r'<section class="card help">.*?</section>\n','',s,count=1,flags=re.S)
s=s.replace('data-calc="krpen"','data-calc-local="krpen"',1)
s=s.replace('<script src="../g.js"></script>','<script src="../g.js"></script><script>\n'+ENG+REN+'build(spec);\n})();\n</script>',1)
# byline + table of contents (same markup as enrich_lib.add_top; this page has no <section class="app">)
by=[('By','Hong Life Calculators'),('Checked',CHK),('Sources','National Pension Service, Ministry of Health and Welfare')]
toc=[('form','Calculator'),('figures','Official figures'),('who','Who can claim'),('ex','Examples'),('how','How it works'),('tips','Tips'),('faq','FAQ')]
top=('<!--hl:deep--><div class="hl-by">'+''.join(f'<span>{a} <b>{b}</b></span>' for a,b in by)+'</div>'
     '<details class="card hl-toc" open><summary>On this page</summary><ol>'+''.join(f'<li><a href="#{i}">{t}</a></li>' for i,t in toc)+'</ol></details>')
s=s.replace('<section class="panel" data-calc-local="krpen">',top+'<section class="panel" data-calc-local="krpen">',1)
if 'id="hl-deep-css"' not in s: s=s.replace('</head>',TOP_CSS+'</head>',1)
s=s.replace('</body>','<script src="/assets/hl-views.js?v=4" defer data-target="#examples" data-lang="en"></script></body>',1)
assert 'data-calc-local' in s and s.count('"FAQPage"')==1 and '<section class="card help">' not in s and '<!--hl:deep-->' in s
open(out,'w',encoding='utf-8').write(s); print(out)
