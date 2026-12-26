import sys,re,json,os; sys.path.insert(0,'/home/claude/honglifecalc/build')
from enrich_lib import table, add_top, ORIG, OUT, TBL_CSS
P='/ar/loan-calculator.html'
s=open(os.path.join(ORIG,P.lstrip('/')),encoding='utf-8').read()
DT='29 نوفمبر 2026'
TITLE='حاسبة القرض الشخصي 2026 — القسط الشهري والفائدة والمعدل السنوي الفعلي'
DESC='احسب القسط الشهري لقرضك وإجمالي الفائدة بطريقة الرصيد المتناقص أو الفائدة الثابتة (Flat)، مع المعدل السنوي الفعلي المكافئ وأمثلة بالريال والدرهم.'
old_run=s[s.index('  run(v){'):s.index('function build(id){')]
new_run='''  run(v){
    const n=Math.round(v.yrs*12),r=v.rate/100/12;if(!(v.amt>0&&n>0))return{k:'القسط الشهري',big:'—',sub:'أدخل المبلغ والمدة',rows:[]};
    let pay,total;
    if(v.type==='flat'){pay=v.amt/n+v.amt*v.rate/100/12;total=pay*n}
    else{pay=r?v.amt*r/(1-Math.pow(1+r,-n)):v.amt/n;total=pay*n}
    const int=total-v.amt,rows=[];
    let lo=0,hi=1;for(let k=0;k<100;k++){const m=(lo+hi)/2,p=m?v.amt*m/(1-Math.pow(1+m,-n)):v.amt/n;if(p>pay)hi=m;else lo=m}const apr=lo*12*100;
    let bal=v.amt;const ys=[1,2,3,5,10,15,20,25,30].filter(y=>y<v.yrs);
    for(let m=1;m<=n;m++){bal-=pay-bal*lo;if(ys.includes(m/12))rows.push(['الرصيد المتبقي بعد السنة '+(m/12),'',money(Math.max(bal,0))])}
    return{k:'القسط الشهري',big:money(pay),sub:'إجمالي الفائدة '+money(int)+' · إجمالي المدفوع '+money(total),
      rows:[['أصل القرض','',money(v.amt)],['إجمالي الفائدة','',money(int)],['__t','مجموع الأقساط',money(total)],['المعدل السنوي على الرصيد المتناقص',v.type==='flat'?'المعدل الحقيقي المكافئ للفائدة الثابتة':'',pct(apr)],...rows],
      note:v.type==='flat'?'في الفائدة الثابتة (Flat) تُحسب الفائدة على المبلغ الأصلي كاملًا طوال المدة، مع أنك تسدّد جزءًا منه كل شهر. لذلك فإن المعدل الحقيقي ('+pct(apr)+') أعلى من المعلن ('+pct(v.rate)+').':'الرصيد المتبقي هو ما تبقّى من أصل القرض بعد سداد أقساط تلك السنوات. لا يشمل الرسوم أو التأمين.'};
  }
};

'''
s=s.replace(old_run,new_run,1)
import math
def calc(amt,rate,yrs,t):
    n=round(yrs*12);r=rate/100/12
    pay=amt/n+amt*rate/100/12 if t=='flat' else (amt*r/(1-(1+r)**-n) if r else amt/n)
    lo,hi=0,1
    for _ in range(100):
        m=(lo+hi)/2;p=amt*m/(1-(1+m)**-n) if m else amt/n
        if p>pay: hi=m
        else: lo=m
    return pay,pay*n-amt,lo*12*100
f=lambda x,d=2:f"{x:,.{d}f}"
cases=[('100,000 ر.س · 5.5% · 5 سنوات · متناقص',100000,5.5,5,'ann','ر.س'),('100,000 ر.س · 5.5% · 5 سنوات · ثابتة (Flat)',100000,5.5,5,'flat','ر.س'),
 ('50,000 ر.س · 7% · 3 سنوات · متناقص',50000,7,3,'ann','ر.س'),('300,000 ر.س · 6% · 20 سنة · متناقص',300000,6,20,'ann','ر.س'),
 ('200,000 د.إ · 4% · 4 سنوات · ثابتة (Flat)',200000,4,4,'flat','د.إ'),('200,000 د.إ · 4% · 4 سنوات · متناقص',200000,4,4,'ann','د.إ')]
R=[calc(*c[1:5]) for c in cases]
for c,x in zip(cases,R): print(c[0],x)
ex='<div id="ar-ex">'+table(['المثال','القسط الشهري','إجمالي الفائدة','المعدل السنوي الحقيقي'],[[c[0],f(x[0])+' '+c[5],f(x[1])+' '+c[5],f(x[2])+'%'] for c,x in zip(cases,R)])+'</div>'
a,b=R[0],R[1]
fig=table(['البند','القيمة','ماذا يعني'],[
 ['سعر اتفاقية إعادة الشراء (الريبو) — البنك المركزي السعودي','4.50%','السعر الذي تقترض به البنوك من البنك المركزي. ارتفاعه يرفع عادةً تكلفة القروض. (قرار 16 سبتمبر 2026)'],
 ['سعر إعادة الشراء المعاكس — البنك المركزي السعودي','4.00%','السعر الذي تودع به البنوك أموالها لدى البنك المركزي.'],
 ['سعر الأساس — مصرف الإمارات المركزي','3.9%','أبقاه المصرف دون تغيير في 28 أكتوبر 2026.'],
 ['الحد الأقصى للقرض الشخصي في الإمارات','20 ضعف الراتب الشهري','لا يجوز أن يتجاوز القرض الاستهلاكي الشخصي 20 مرة من الراتب أو الدخل.'],
 ['أقصى مدة للقرض الشخصي في الإمارات','48 شهرًا','أي 4 سنوات.'],
 ['نسبة الاستقطاع في الإمارات','50% من إجمالي الراتب','مجموع أقساط الديون كلها لا يتجاوز نصف الراتب.'],
 ['رسوم السداد المبكر عند نقل القرض في الإمارات','1% من الرصيد أو 10,000 د.إ (الأقل)','الحد الأقصى لما يأخذه البنك عند تحويل القرض إلى بنك آخر.']])
FAQ=[
("كم قسط قرض 100 ألف ريال لمدة 5 سنوات؟",f"بمعدل 5.5% سنويًا على الرصيد المتناقص يكون القسط نحو {f(a[0])} ر.س شهريًا، وإجمالي الفائدة {f(a[1])} ر.س. أما بفائدة ثابتة (Flat) 5.5% فيصبح القسط {f(b[0])} ر.س والفائدة {f(b[1])} ر.س."),
("ما الفرق بين الفائدة الثابتة (Flat) والرصيد المتناقص؟",f"في الرصيد المتناقص تُحسب الفائدة على ما تبقّى من القرض فقط، فتقلّ كل شهر. في الفائدة الثابتة تُحسب على المبلغ الأصلي كاملًا طوال المدة. لذلك فإن 5.5% Flat لمدة 5 سنوات تعادل نحو {f(b[2])}% على الرصيد المتناقص."),
("كيف يُحسب القسط الشهري؟","اقسم المعدل السنوي على 12 لتحصل على المعدل الشهري r، ثم القسط = المبلغ × r ÷ (1 − (1 + r)^−n)، حيث n عدد الأشهر. الحاسبة تفعل ذلك تلقائيًا."),
("كم أقصى قرض شخصي في الإمارات؟","حسب مصرف الإمارات المركزي: لا يتجاوز 20 ضعف الراتب الشهري، ولا تزيد مدته على 48 شهرًا، ولا يزيد مجموع أقساط ديونك على 50% من إجمالي راتبك."),
("هل يشمل الحساب الرسوم والتأمين؟","لا. رسوم الإدارة والتأمين وضريبة القيمة المضافة على الرسوم تُضاف بشكل منفصل، فاطلب من البنك المعدل السنوي الذي يشمل كل التكاليف لتقارن بين العروض."),
("كيف أدفع فائدة أقل؟","اختر مدة أقصر، وقارن المعدل السنوي الحقيقي لا المعدل المعلن، وسدّد مبالغ إضافية من أصل القرض إن سمح العقد بذلك. مثال: 300,000 ر.س بـ6% لمدة 20 سنة فائدتها "+f(R[3][1])+" ر.س — أكثر من نصف المبلغ.")]
art='''<h2 id="figures">أرقام مهمة (نوفمبر 2026)</h2>
'''+fig+'''
<h2 id="ex">أمثلة محسوبة</h2>
'''+ex+'''
<p class="note">محسوبة بمعادلة هذه الحاسبة. المعدلات أمثلة وليست عروضًا من بنوك.</p>
<h2 id="how">طريقة الحساب</h2>
<p><b>مثال أولًا:</b> قرض 100,000 ر.س بمعدل 5.5% لمدة 5 سنوات (60 شهرًا). المعدل الشهري = 5.5% ÷ 12 ≈ 0.458%. القسط = <b>'''+f(a[0])+''' ر.س</b> شهريًا. في الشهر الأول تذهب نحو 458 ر.س للفائدة والباقي لأصل القرض، ومع الوقت يقلّ جزء الفائدة.</p>
<ul><li><b>الرصيد المتناقص:</b> الفائدة على المبلغ المتبقي فقط. هذه الطريقة المعتادة في القروض العقارية ومعظم التمويل.</li>
<li><b>الفائدة الثابتة (Flat):</b> الفائدة الشهرية = المبلغ الأصلي × المعدل ÷ 12، طوال المدة. القسط = المبلغ ÷ عدد الأشهر + هذه الفائدة.</li>
<li><b>المعدل السنوي الحقيقي:</b> هو المعدل على الرصيد المتناقص الذي يعطي القسط نفسه. يساعدك على مقارنة عرضين مختلفين.</li>
<li><b>التمويل الإسلامي (المرابحة):</b> يمكنك إدخال هامش الربح السنوي في خانة سعر الفائدة واختيار الطريقة المذكورة في عقدك.</li></ul>
<h2 id="tips">نصائح وأخطاء شائعة</h2>
<ul><li><b>لا تقارن المعدل المعلن فقط.</b> 4% Flat ليست أرخص من 6% متناقص: الأولى تعادل نحو '''+f(R[4][2])+'''%.</li>
<li><b>انتبه للمدة الطويلة.</b> القسط الأقل يعني غالبًا فائدة إجمالية أعلى بكثير.</li>
<li><b>احسب نسبة القسط من راتبك.</b> اجمع أقساط كل ديونك وقارنها بدخلك قبل التوقيع.</li>
<li><b>اقرأ شروط السداد المبكر.</b> اعرف الرسوم قبل أن تقرر سداد القرض أو نقله إلى بنك آخر.</li></ul>
<h2 id="faq" style="margin-top:22px">أسئلة شائعة</h2>'''+''.join(f'<h3>{q}</h3><p>{a_}</p>' for q,a_ in FAQ)+f'''
<p class="note">المصادر (تم التحقق في {DT}): <a href="https://www.sama.gov.sa/en-us/MediaCenter/News/Pages/news-1169.aspx" rel="nofollow">البنك المركزي السعودي — قرار أسعار إعادة الشراء</a>؛ <a href="https://rulebook.centralbank.ae/en/entiresection/1793" rel="nofollow">مصرف الإمارات المركزي — نظام القروض الشخصية (التعميم 29/2011)</a>؛ <a href="https://centralbank.ae/en/" rel="nofollow">مصرف الإمارات المركزي — سعر الأساس</a>. الأمثلة محسوبة بهذه الحاسبة. النتائج تقديرية وليست نصيحة مالية.</p>'''
SUM=f'<b>الجواب المختصر:</b> قرض 100,000 ر.س بمعدل 5.5% لمدة 5 سنوات قسطه نحو <b>{f(a[0])} ر.س</b> شهريًا على الرصيد المتناقص، وإجمالي فائدته {f(a[1])} ر.س. بالفائدة الثابتة (Flat) يرتفع القسط إلى {f(b[0])} ر.س، أي ما يعادل نحو {f(b[2],1)}% سنويًا حقيقيًا.'
box=f'<p class="hl-ans" style="background:#F3F8FF;border:1px solid #D6E6FD;border-radius:12px;padding:12px 14px;margin:0 0 14px;line-height:1.6">{SUM}</p>'
s=re.sub(r'<section class="card help">.*?</section>',lambda m:'<section class="card help">'+TBL_CSS.replace('nav.tabs{flex-wrap:wrap;overflow:visible;white-space:normal}','')+box+art+'</section>',s,count=1,flags=re.S)
s=re.sub(r'<title>.*?</title>',f'<title>{TITLE}</title>',s,count=1,flags=re.S)
s=re.sub(r'<meta name="description" content="[^"]*">',f'<meta name="description" content="{DESC}">',s,count=1)
s=re.sub(r'(<meta property="og:title" content=")[^"]*',lambda m:m.group(1)+TITLE,s,count=1)
s=re.sub(r'(<meta property="og:description" content=")[^"]*',lambda m:m.group(1)+DESC,s,count=1)
ld={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":re.sub('<[^>]+>','',a_)}} for q,a_ in FAQ]}
tag='<script type="application/ld+json">'+json.dumps(ld,ensure_ascii=False)+'</script>'
if re.search(r'"@type": "FAQPage"',s): s=re.sub(r'<script type="application/ld\+json">\{"@context": "https://schema.org", "@type": "FAQPage".*?</script>',lambda m:tag,s,count=1,flags=re.S)
else: s=s.replace('</head>',tag+'</head>',1)
s=s.replace('<section class="panel" data-calc="loan">','<section class="app"></section><section class="panel" data-calc="loan" id="form-wrap">',1)
out=os.path.join(OUT,P.lstrip('/'));os.makedirs(os.path.dirname(out),exist_ok=True);open(out,'w',encoding='utf-8').write(s)
add_top(out,[('إعداد','Hong Life Calculators'),('آخر تحقق',DT),('المصادر','البنك المركزي السعودي، مصرف الإمارات المركزي')],
 [('form-wrap','الحاسبة'),('figures','أرقام مهمة'),('ex','أمثلة محسوبة'),('how','طريقة الحساب'),('tips','نصائح'),('faq','أسئلة شائعة')],'محتويات الصفحة',('#ar-ex','ar'))
t=open(out,encoding='utf-8').read()
t=t.replace('<section class="app"></section>','',1)
if 'html[dir=rtl] .hl-toc ol' not in t: t=t.replace('</head>','<style>html[dir=rtl] .hl-toc ol{padding-left:0;padding-right:20px}</style></head>',1)
open(out,'w',encoding='utf-8').write(t)
print(out, t.count('FAQPage'))
