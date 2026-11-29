import sys; sys.path.insert(0,'/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
P='/ca/overtime-pay-calculator.html'
D='November 29, 2026'
opts=[('AB','Alberta'),('BC','British Columbia'),('MB','Manitoba'),('NB','New Brunswick'),('NL','Newfoundland and Labrador'),('NT','Northwest Territories'),('NS','Nova Scotia'),('NU','Nunavut'),('ON','Ontario'),('PE','Prince Edward Island'),('QC','Quebec'),('SK','Saskatchewan'),('YT','Yukon'),('FED','Federal workplace (banks, airlines, telecom, etc.)')]
form='<form class="card" id="form" onsubmit="return false"><h2>Your numbers</h2><label class="f"><span>Regular hourly wage</span><div class="money"><input id="h" inputmode="decimal" value="24"></div></label><label class="f"><span>Hours worked this week</span><input id="w" inputmode="decimal" value="50"></label><label class="f"><span>Days worked this week</span><input id="dy" inputmode="decimal" value="5"><small>Used for daily overtime (hours over 8 a day). The calculator assumes the same hours each day.</small></label><label class="f"><span>Province or territory</span><select id="pv">'+''.join(f'<option value="{v}"{" selected" if v=="ON" else ""}>{n}</option>' for v,n in opts)+'</select></label></form>'
# W: weekly threshold, Dd: daily threshold (0 = none), FIX: minimum overtime rate fixed by law (NB 1.5 x $15.90; NL $24.53)
calc='''function calc(){const h=num('h'),w=Math.max(0,num('w')),dy=Math.min(7,Math.max(1,Math.round(num('dy'))||5)),c=$('pv').value;
 const R={AB:[44,8],BC:[40,8],MB:[40,8],NB:[44,0],NL:[40,0],NT:[40,8],NS:[48,0],NU:[40,8],ON:[44,0],PE:[44,0],QC:[40,0],SK:[40,8],YT:[40,8],FED:[40,8]}[c],W=R[0],Dd=R[1];
 const NM={AB:'Alberta',BC:'British Columbia',MB:'Manitoba',NB:'New Brunswick',NL:'Newfoundland and Labrador',NT:'Northwest Territories',NS:'Nova Scotia',NU:'Nunavut',ON:'Ontario',PE:'Prince Edward Island',QC:'Quebec',SK:'Saskatchewan',YT:'Yukon',FED:'federal workplaces'}[c];
 const per=w/dy,daily=Dd?dy*Math.max(0,per-Dd):0,dbl=c==='BC'?dy*Math.max(0,per-12):0;
 let ot=c==='AB'?Math.max(daily,Math.max(0,w-W)):daily+Math.max(0,(w-daily)-W);ot=Math.min(ot,w);
 const ot15=ot-dbl,reg=w-ot,fix=c==='NB'?1.5*15.9:c==='NL'?24.53:0,rate=fix?Math.max(h,fix):1.5*h;
 const pay=reg*h+ot15*rate+dbl*2*h,r1=v=>Math.round(v*100)/100;
 return big('Gross pay this week',cad2(pay),r1(ot)+' overtime hours'+(ot?' at '+cad2(rate):''))+kv([['Regular pay ('+r1(reg)+' h × '+cad2(h)+')',cad2(reg*h)],['Overtime pay ('+r1(ot15)+' h × '+cad2(rate)+')',cad2(ot15*rate),'pos']].concat(dbl?[['Double time ('+r1(dbl)+' h over 12 a day × '+cad2(2*h)+')',cad2(dbl*2*h),'pos']]:[]).concat([['Overtime starts in '+NM,(Dd?Dd+' h a day or ':'')+W+' h a week'],['Extra compared with no overtime premium',cad2(pay-w*h)]]))
 +(c==='NB'?'<p class="note">New Brunswick: overtime must be at least 1.5 × the minimum wage ($15.90 × 1.5 = $23.85), not 1.5 × your own wage. Many employers pay more by contract.</p>':'')
 +(c==='NL'?'<p class="note">Newfoundland and Labrador: the law sets a minimum overtime rate of $24.53 an hour, not 1.5 × your own wage. Many employers pay more by contract.</p>':'')
 +(c==='NS'?'<p class="note">Nova Scotia: 48 hours today; this drops to 44 hours on April 1, 2027. Workers covered by the general Minimum Wage Order get 1.5 × the minimum wage.</p>':'')
 +(c==='AB'?'<p class="note">Alberta uses the greater of daily (over 8 h) or weekly (over 44 h) overtime.</p>':'')
 +'<p class="note">Assumes the same hours every day. Managers, some professions and some industries have different rules; averaging agreements change the thresholds.</p>'}'''
T={'AB':(44,8),'BC':(40,8),'MB':(40,8),'NB':(44,0),'NL':(40,0),'NT':(40,8),'NS':(48,0),'NU':(40,8),'ON':(44,0),'PE':(44,0),'QC':(40,0),'SK':(40,8),'YT':(40,8),'FED':(40,8)}
def run(h,w,dy,c):
    W,Dd=T[c];per=w/dy;daily=dy*max(0,per-Dd) if Dd else 0;dbl=dy*max(0,per-12) if c=='BC' else 0
    ot=max(daily,max(0,w-W)) if c=='AB' else daily+max(0,(w-daily)-W); ot=min(ot,w)
    fix=1.5*15.9 if c=='NB' else 24.53 if c=='NL' else 0; rate=max(h,fix) if fix else 1.5*h
    return round(ot,2),round(rate,2),round((w-ot)*h+(ot-dbl)*rate+dbl*2*h,2)
C=lambda x:f"${x:,.2f}"
cases=[('Ontario, 50 h in 5 days',24,50,5,'ON'),('Alberta, 50 h in 5 days',24,50,5,'AB'),('Alberta, 4 × 10 h',24,40,4,'AB'),('British Columbia, 3 × 13 h',30,39,3,'BC'),('Quebec, 45 h',22,45,5,'QC'),('New Brunswick, 50 h at $20',20,50,5,'NB'),('Nova Scotia, 50 h',20,50,5,'NS'),('Prince Edward Island, 48 h',18,48,6,'PE')]
rows=[]
for lab,h,w,dy,c in cases:
    ot,rate,pay=run(h,w,dy,c);print(lab,ot,rate,pay)
    rows.append([lab,C(h),f"{ot:g} h",C(rate),C(pay)])
ex='<div id="examples">'+table(['Example','Hourly wage','Overtime hours','Overtime rate','Gross pay for the week'],rows)+'</div>'
rules=table(['Jurisdiction','Overtime after','Overtime rate'],[
 ['Alberta','8 h a day or 44 h a week (whichever gives more)','1.5 × regular wage'],
 ['British Columbia','8 h a day or 40 h a week','1.5 ×; double time after 12 h in a day'],
 ['Manitoba','8 h a day or 40 h a week','1.5 × regular wage'],
 ['New Brunswick','44 h a week','1.5 × minimum wage ($23.85)'],
 ['Newfoundland and Labrador','40 h a week','At least $24.53 an hour'],
 ['Northwest Territories','8 h a day or 40 h a week','1.5 × regular wage'],
 ['Nova Scotia','48 h a week (44 h from April 1, 2027)','1.5 × regular wage'],
 ['Nunavut','8 h a day or 40 h a week','1.5 × regular wage'],
 ['Ontario','44 h a week','1.5 × regular wage'],
 ['Prince Edward Island','44 h a week (since June 30, 2026)','1.5 × regular wage'],
 ['Quebec','40 h a week','Regular wage + 50%'],
 ['Saskatchewan','8 h a day (10 on a 4×10 schedule) or 40 h a week','1.5 × hourly wage'],
 ['Yukon','8 h a day or 40 h a week','1.5 × regular wage'],
 ['Federal (Canada Labour Code)','8 h a day or 40 h a week','1.5 × regular wage']])
o=dict((c[0],run(*c[1:])) for c in cases)
FAQ=[
("How is overtime calculated in Ontario?",f"Hours over 44 in a work week are paid at 1.5 times your regular rate. Example: 50 hours at $24 = 44 × $24 + 6 × $36 = {C(o['Ontario, 50 h in 5 days'][2])}."),
("Is overtime after 8 hours a day?","In Alberta, British Columbia, Manitoba, Saskatchewan, the three territories and federal workplaces, yes. In Ontario, Quebec, New Brunswick, Nova Scotia, Newfoundland and Labrador and Prince Edward Island there is no daily rule in the law – only the weekly threshold."),
("What is time and a half for $20 an hour?","$30 an hour (1.5 × $20). Double time is $40 an hour. In New Brunswick the legal minimum overtime rate is 1.5 × the minimum wage ($23.85), and in Newfoundland and Labrador it is $24.53."),
("When do I get double time in BC?","After 12 hours in one day. Hours 8 to 12 are paid at 1.5 times, and every hour over 12 at 2 times your regular wage."),
("Can I take time off instead of overtime pay?","Often, if you agree in writing. Ontario: 1.5 hours of paid time off for each overtime hour. Federal: also 1.5 hours. Quebec: paid leave equal to the overtime plus 50%, if you ask or your agreement allows it. Alberta: banked at 1 hour per overtime hour and used within 6 months, otherwise paid at 1.5 times."),
("Did overtime rules change in 2026?","Yes. Prince Edward Island lowered its threshold from 48 to 44 hours a week on June 30, 2026. Nova Scotia will lower its threshold from 48 to 44 hours on April 1, 2027.")]
art='''<h2 id="rules">Overtime rules by province and territory (2026)</h2>
'''+rules+'''
<p class="note">General rules from each employment standards law. Some jobs (for example managers, farm workers or certain professions) are exempt or have different rules, and averaging agreements can change the thresholds.</p>
<h2 id="ex">Worked examples (calculator results)</h2>
'''+ex+'''
<p class="note">Same hours every day. Calculated with this page’s formula.</p>
<h2 id="how">How overtime pay is worked out</h2>
<p><b>Example first:</b> you earn $24 an hour in Ontario and work 50 hours this week. Overtime starts after 44 hours, so 6 hours are overtime. Regular pay: 44 × $24 = $1,056. Overtime rate: 1.5 × $24 = $36. Overtime pay: 6 × $36 = $216. <b>Total: $1,272.</b></p>
<ul><li><b>Time and a half</b> means 1.5 × your regular hourly wage.</li>
<li><b>Daily overtime</b> (where it applies): hours over 8 in a day are overtime, even if your week is under 40 or 44 hours.</li>
<li>Hours already paid as daily overtime are not counted twice for weekly overtime. Alberta pays whichever total is greater.</li></ul>
<h2 id="tips">Tips</h2>
<ul><li><b>Keep your own record</b> of start and end times every day. It helps if your pay stub looks wrong.</li>
<li><b>Check your contract.</b> Many employers pay more than the legal minimum, for example double time on Sundays.</li>
<li><b>Banked time</b> must normally be agreed in writing. Ask how and when it is paid out if you leave your job.</li>
<li><b>Federal workplace?</b> Banks, airlines, telecom, interprovincial trucking and similar employers follow the Canada Labour Code, not provincial law.</li></ul>
<h2 id="faq" style="margin-top:22px">FAQ</h2>'''+''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in FAQ)+f'''
<p class="note">Sources (checked {D}): <a href="https://www.alberta.ca/overtime-hours-overtime-pay" rel="nofollow">Alberta</a>; <a href="https://www2.gov.bc.ca/gov/content/employment-business/employment-standards-advice/employment-standards/hours/overtime-pay" rel="nofollow">British Columbia</a>; <a href="https://www.gov.mb.ca/labour/standards/doc,overtime,factsheet.html" rel="nofollow">Manitoba</a>; <a href="https://www.gnb.ca/en/topic/jobs-workplaces/labour-market-workforce/employment-standards/wage-pay.html" rel="nofollow">New Brunswick</a>; <a href="https://www.gov.nl.ca/gs/files/Your-Rights-At-Work.pdf" rel="nofollow">Newfoundland and Labrador</a>; <a href="https://www.ece.gov.nt.ca/en/services/employment-standards/frequently-asked-questions" rel="nofollow">Northwest Territories</a>; <a href="https://novascotia.ca/lae/employmentrights/overtime.asp" rel="nofollow">Nova Scotia</a> and <a href="https://news.novascotia.ca/en/2026/09/08/changes-labour-standards-code-will-strengthen-protections-workers" rel="nofollow">2027 change</a>; <a href="https://www.gov.nu.ca/en/employment-training-and-career-development/labour-and-employment-standards-nunavut" rel="nofollow">Nunavut</a>; <a href="https://www.ontario.ca/document/your-guide-employment-standards-act-0/overtime-pay" rel="nofollow">Ontario</a>; <a href="https://www.princeedwardisland.ca/en/information/workforce-and-advanced-learning/changes-to-the-employment-standards-act" rel="nofollow">Prince Edward Island</a>; <a href="https://www.cnesst.gouv.qc.ca/en/node/1147646/interpretation-guide/act-respecting-labour-standards/chapter-iv-larbour-standards-section-391-97/division-ii-hours-work-section-52-5901/section-55" rel="nofollow">Quebec (CNESST)</a>; <a href="https://www.saskatchewan.ca/business/employment-standards/overtime/general-overtime-information" rel="nofollow">Saskatchewan</a>; <a href="https://yukon.ca/sites/yukon.ca/files/cs/cs-general-fact-sheet-employment-standards.pdf" rel="nofollow">Yukon</a>; <a href="https://www.canada.ca/en/services/jobs/workplace/federal-labour-standards/work-hours.html" rel="nofollow">Canada Labour Code</a>. Estimates only — not legal advice.</p>'''
out=build(P,'Overtime Pay Calculator Canada 2026 – Rules by Province',
 'Work out overtime pay in any province or territory for 2026: daily and weekly thresholds, time and a half, BC double time, NB and NL fixed rates, with examples.',art,FAQ,form=form,calc=calc)
s=open(out,encoding='utf-8').read()
old='const OT={AB:44,BC:40,MB:40,NB:44,NL:40,NT:40,NS:48,NU:40,ON:44,PE:48,QC:40,SK:40,YT:40};'
assert old in s; s=s.replace(old,old.replace('PE:48','PE:44')); open(out,'w',encoding='utf-8').write(s)
add_top(out,[('By','Hong Life Calculators'),('Checked',D),('Sources','Provincial and territorial employment standards, Canada Labour Code')],
 [('form','Calculator'),('rules','Rules by province'),('ex','Examples'),('how','How it works'),('tips','Tips'),('faq','FAQ')],'On this page',('#examples','en'))
print(out)
