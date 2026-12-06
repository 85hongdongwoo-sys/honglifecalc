"""Arabic percentage calculator (2026-12-06): article + VAT add/extract modes; '—' instead of 0% when dividing by zero.
VAT rates checked on official sources: KSA 15% (ZATCA), UAE 5% (UAE MoF), Egypt 14% (Law 67/2016 art. 3)."""
import sys,re,json,os; sys.path.insert(0,'/home/claude/honglifecalc/build')
from enrich_lib import table, add_top, ORIG, OUT, TBL_CSS
P='/ar/percentage-calculator.html'
s=open(os.path.join(ORIG,P.lstrip('/')),encoding='utf-8').read()
DT='6 ديسمبر 2026'
TITLE='حاسبة النسبة المئوية — نسبة من عدد، التغير، الخصم وضريبة القيمة المضافة'
DESC='احسب X% من أي عدد، وكم تمثل نسبة عدد من آخر، ونسبة الزيادة أو النقصان، والسعر بعد الخصم، وإضافة أو استخراج ضريبة القيمة المضافة 15% أو 5% أو 14%، مع أمثلة.'

old_run=s[s.index('C.percent={'):s.index('function build(id){')]
new_run='''C.percent={
  f:[['mode','ماذا تريد أن تحسب؟','select',[['of','كم يساوي X% من Y؟'],['is','X تمثل كم بالمئة من Y؟'],['chg','نسبة التغير من X إلى Y'],['disc','السعر بعد خصم X% من Y'],['vadd','إضافة ضريبة X% إلى مبلغ Y (بدون ضريبة)'],['vinc','استخراج ضريبة X% من مبلغ Y (شامل الضريبة)']]],
     ['x','X','num',15],
     ['y','Y','num',240]],
  run(v){
    let big,sub,rows=[];const L=t=>'<span class="ltr">'+t+'</span>';
    if(v.mode==='of'){big=fmt(v.x/100*v.y,2);sub=`${fmt(v.x,2)}% × ${fmt(v.y,2)}`}
    else if(v.mode==='is'){big=v.y?pct(v.x/v.y*100):'—';sub=v.y?`${fmt(v.x,2)} ÷ ${fmt(v.y,2)} × 100`:'لا يمكن القسمة على صفر'}
    else if(v.mode==='chg'){if(!v.x){big='—';sub='القيمة القديمة لا يمكن أن تكون صفرًا'}else{const c=(v.y-v.x)/Math.abs(v.x)*100;big=(c>0?'+':'')+pct(c);sub=`(${fmt(v.y,2)} − ${fmt(v.x,2)}) ÷ ${fmt(Math.abs(v.x),2)} × 100`}}
    else if(v.mode==='disc'){const p=v.y*(1-v.x/100);big=fmt(p,2);sub='توفّر '+fmt(v.y-p,2)}
    else if(v.mode==='vadd'){const t=v.y*v.x/100;big=fmt(v.y+t,2);sub=`${fmt(v.y,2)} × ${fmt(1+v.x/100,4)}`;rows=[['المبلغ بدون ضريبة','',L(fmt(v.y,2))],['الضريبة '+fmt(v.x,2)+'%','',L(fmt(t,2))],['__t','المبلغ شامل الضريبة',L(fmt(v.y+t,2))]]}
    else{const n=v.y/(1+v.x/100),t=v.y-n;big=fmt(n,2);sub=`${fmt(v.y,2)} ÷ ${fmt(1+v.x/100,4)}`;rows=[['المبلغ شامل الضريبة','',L(fmt(v.y,2))],['الضريبة المضمّنة '+fmt(v.x,2)+'%','',L(fmt(t,2))],['__t','المبلغ بدون ضريبة',L(fmt(n,2))]]}
    return{k:v.mode==='vinc'?'المبلغ بدون ضريبة':v.mode==='vadd'?'المبلغ شامل الضريبة':'النتيجة',big:'<span class="ltr">'+big+'</span>',sub:'<span class="ltr">'+sub+'</span>',rows,note:''};
  }
};
'''
s=s.replace(old_run,new_run,1)


def W(t):
    def r(m):
        x=m.group(0); return '<bdi dir="ltr">'+x+'</bdi>' if re.search('[×÷=−+]',x) and re.search(r'\d.*[×÷=−+].*\d',x) else x
    return re.sub(r'[(XY\d][\dXY.,%\s×÷=+−()]*[\d%)XY]',r,t)
f=lambda x:(f"{x:,.2f}"[:-3] if f"{x:,.2f}".endswith('.00') else f"{x:,.2f}")
EX=[['كم يساوي 15% من 240؟','240 × 15 ÷ 100',f(240*15/100)],
 ['45 تمثل كم بالمئة من 180؟','45 ÷ 180 × 100',f(45/180*100)+'%'],
 ['زاد الراتب من 8,000 إلى 8,800 — بكم بالمئة؟','(8,800 − 8,000) ÷ 8,000 × 100','+'+f((8800-8000)/8000*100)+'%'],
 ['انخفض السعر من 250 إلى 200 — بكم بالمئة؟','(200 − 250) ÷ 250 × 100','−'+f(abs((200-250)/250*100))+'%'],
 ['سعر 299 مع خصم 30%','299 × (1 − 0.30)',f(299*0.7)],
 ['1,000 ر.س + ضريبة 15% (السعودية)','1,000 × 1.15',f(1000*1.15)+' ر.س'],
 ['115 ر.س شامل ضريبة 15% — كم بدون ضريبة؟','115 ÷ 1.15',f(115/1.15)+' ر.س (الضريبة '+f(115-115/1.15)+')'],
 ['1,050 د.إ شامل ضريبة 5% (الإمارات)','1,050 ÷ 1.05',f(1050/1.05)+' د.إ (الضريبة '+f(1050-1050/1.05)+')'],
 ['500 ج.م + ضريبة 14% (مصر)','500 × 1.14',f(500*1.14)+' ج.م']]
for e in EX: print(e)
VAT=table(['البلد','السعر العام للضريبة','إضافة الضريبة','استخراج الضريبة من المبلغ الشامل'],[
 ['السعودية','15%','× 1.15','÷ 1.15'],['الإمارات','5%','× 1.05','÷ 1.05'],['مصر','14%','× 1.14','÷ 1.14']])
FAQ=[
("كيف أحسب النسبة المئوية من عدد؟","اضرب العدد في النسبة ثم اقسم على 100. مثال: 15% من 240 = 240 × 15 ÷ 100 = 36. طريقة أسرع: 15% تساوي 0.15، إذن 240 × 0.15 = 36."),
("كيف أعرف كم بالمئة يمثل عدد من عدد آخر؟","اقسم الجزء على الكل واضرب في 100. مثال: 45 من 180 = 45 ÷ 180 × 100 = 25%."),
("كيف أحسب نسبة الزيادة أو النقصان؟","اطرح القيمة القديمة من الجديدة، ثم اقسم على القديمة واضرب في 100. راتب من 8,000 إلى 8,800: 800 ÷ 8,000 × 100 = 10% زيادة. وإذا خرج الناتج بالسالب فهو نقصان: من 250 إلى 200 = −20%."),
("كيف أحسب السعر بعد الخصم؟","السعر × (1 − نسبة الخصم ÷ 100). خصم 30% على 299 يعني 299 × 0.7 = 209.30، أي أنك توفّر 89.70."),
("كيف أحسب ضريبة القيمة المضافة 15% في السعودية؟","لإضافة الضريبة اضرب المبلغ في 1.15: 1,000 ر.س تصبح 1,150 ر.س. ولمعرفة السعر بدون ضريبة من مبلغ شامل اقسم على 1.15: 115 ر.س = 100 ر.س + 15 ر.س ضريبة."),
("لماذا لا أطرح 15% من السعر الشامل للضريبة؟","لأن الضريبة محسوبة على السعر قبل الضريبة، لا بعده. 115 − 15% = 97.75، وهذا خطأ. الصحيح 115 ÷ 1.15 = 100. الضريبة داخل المبلغ الشامل تساوي 15 ÷ 115 ≈ 13.04% منه فقط."),
("كم ضريبة القيمة المضافة في الإمارات ومصر؟","السعر العام في الإمارات 5%، وفي مصر 14%. 1,050 د.إ شاملة الضريبة = 1,000 د.إ + 50 د.إ ضريبة. و500 ج.م + 14% = 570 ج.م. بعض السلع والخدمات معفاة أو بنسبة صفر، فراجع الجهة الضريبية في بلدك."),
("هل خصم 20% ثم 10% يساوي خصم 30%؟","لا. 100 بعد خصم 20% = 80، ثم بعد خصم 10% = 72. الخصم الكلي 28% وليس 30%، لأن الخصم الثاني يُحسب على السعر الجديد.")]
EX=[[a,'<bdi dir="ltr">'+b+'</bdi>','<bdi dir="ltr">'+c.split(' ')[0]+'</bdi>'+(' '+' '.join(c.split(' ')[1:]) if ' ' in c else '')] for a,b,c in EX]
FAQ=[(q,W(a)) for q,a in FAQ]
art='''<h2 id="ex">أمثلة محسوبة</h2>
<div id="ar-ex">'''+table(['السؤال','طريقة الحساب','النتيجة'],EX)+'''</div>
<p class="note">كل النتائج محسوبة بمعادلات هذه الحاسبة، ومقرّبة إلى منزلتين عشريتين.</p>
<h2 id="vat">ضريبة القيمة المضافة: إضافتها واستخراجها</h2>
<p><b>ضريبة القيمة المضافة</b> هي ضريبة تدخل في سعر ما تشتريه. السعر <b>بدون ضريبة</b> هو سعر البائع، والسعر <b>شامل الضريبة</b> هو ما تدفعه أنت. اختر في الحاسبة «إضافة ضريبة» أو «استخراج ضريبة» واكتب النسبة في X والمبلغ في Y.</p>
'''+VAT+'''
<p class="note">هذه هي النسب العامة. بعض السلع والخدمات معفاة أو خاضعة لنسبة صفر حسب نظام كل بلد.</p>
'''+W('''<h2 id="how">طريقة الحساب خطوة بخطوة</h2>
<p><b>مثال أولًا:</b> كم يساوي 15% من 240؟ النسبة 15% تعني 15 من كل 100، أي 0.15. إذن 240 × 0.15 = <b>36</b>.</p>
<ul><li><b>X% من Y</b> = Y × X ÷ 100.</li>
<li><b>نسبة X من Y</b> = X ÷ Y × 100.</li>
<li><b>نسبة التغير</b> = (الجديد − القديم) ÷ القديم × 100. الناتج السالب يعني نقصانًا.</li>
<li><b>السعر بعد الخصم</b> = السعر × (1 − الخصم ÷ 100).</li>
<li><b>إضافة الضريبة</b> = المبلغ × (1 + النسبة ÷ 100). <b>استخراجها</b>: المبلغ الشامل ÷ (1 + النسبة ÷ 100).</li>
<li><b>إيجاد الكل من الجزء:</b> إذا كان 36 هو 15% من عدد، فالعدد = 36 ÷ 15 × 100 = 240.</li></ul>
<h2 id="tips">أخطاء شائعة</h2>
<ul><li><b>طرح الضريبة كنسبة من المبلغ الشامل.</b> استخدم القسمة على 1.15 (أو 1.05 أو 1.14) وليس «− 15%».</li>
<li><b>جمع الخصومات.</b> خصم 20% ثم 10% = 28% وليس 30%: 0.8 × 0.9 = 0.72.</li>
<li><b>الزيادة ثم النقصان بالنسبة نفسها.</b> 100 + 20% = 120، ثم 120 − 20% = 96، وليس 100.</li>
<li><b>النسبة المئوية والنقطة المئوية.</b> ارتفاع الفائدة من 4% إلى 5% هو نقطة مئوية واحدة، لكنه زيادة بنسبة 25%.</li>
<li><b>الفاصلة.</b> اكتب الكسور العشرية بنقطة (12.5) أو بالفاصلة العربية (١٢٫٥). الفاصلة العادية تُقرأ فاصلًا للآلاف: 8,000 = ثمانية آلاف.</li></ul>
''')+'''<h2 id="faq" style="margin-top:22px">أسئلة شائعة</h2>'''+''.join(f'<h3>{q}</h3><p>{a_}</p>' for q,a_ in FAQ)+f'''
<p class="note">المصادر (تم التحقق في {DT}): <a href="https://zatca.gov.sa/en/HelpCenter/guidelines/Documents/Guideline-For-Retail-Sector-under-VAT-Provisions.pdf" rel="nofollow">هيئة الزكاة والضريبة والجمارك — دليل قطاع التجزئة (النسبة الأساسية 15%)</a>؛ <a href="https://mof.gov.ae/en/public-finance/tax/value-added-tax-vat/" rel="nofollow">وزارة المالية الإماراتية — ضريبة القيمة المضافة 5%</a>؛ <a href="https://fra.gov.eg/wp-content/uploads/2025/01/قانون-رقم-67-لسنة-2016-وفقا-لاخر-تعديل.pdf" rel="nofollow">قانون الضريبة على القيمة المضافة المصري رقم 67 لسنة 2016، المادة 3 (14%)</a>. الأمثلة محسوبة بهذه الحاسبة.</p>'''
SUM='<b>الجواب المختصر:</b> X% من Y = Y × X ÷ 100، فمثلًا 15% من 240 = <b>36</b>. لإضافة ضريبة القيمة المضافة اضرب في 1.15 في السعودية (<b>15%</b>)، أو 1.05 في الإمارات (<b>5%</b>)، أو 1.14 في مصر (<b>14%</b>)؛ ولاستخراجها من مبلغ شامل اقسم على الرقم نفسه: 115 ر.س = 100 ر.س + 15 ر.س ضريبة.'
SUM=W(SUM)
box=f'<p class="hl-ans" style="background:#F3F8FF;border:1px solid #D6E6FD;border-radius:12px;padding:12px 14px;margin:0 0 14px;line-height:1.6">{SUM}</p>'
s=re.sub(r'<section class="card help">.*?</section>',lambda m:'<section class="card help">'+TBL_CSS.replace('nav.tabs{flex-wrap:wrap;overflow:visible;white-space:normal}','')+box+art+'</section>',s,count=1,flags=re.S)
s=re.sub(r'<title>.*?</title>',f'<title>{TITLE}</title>',s,count=1,flags=re.S)
s=re.sub(r'<meta name="description" content="[^"]*">',f'<meta name="description" content="{DESC}">',s,count=1)
s=re.sub(r'(<meta property="og:title" content=")[^"]*',lambda m:m.group(1)+TITLE,s,count=1)
s=re.sub(r'(<meta property="og:description" content=")[^"]*',lambda m:m.group(1)+DESC,s,count=1)
ld={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":re.sub('<[^>]+>','',a_)}} for q,a_ in FAQ]}
tag='<script type="application/ld+json">'+json.dumps(ld,ensure_ascii=False)+'</script>'
n0=s.count('"@type": "FAQPage"')
s=re.sub(r'<script type="application/ld\+json">\{"@context": "https://schema.org", "@type": "FAQPage".*?</script>',lambda m:tag,s,count=1,flags=re.S)
if n0==0: s=s.replace('</head>',tag+'</head>',1)
s=s.replace('<section class="panel" data-calc="percent">','<section class="app"></section><section class="panel" data-calc="percent" id="form-wrap">',1)
out=os.path.join(OUT,P.lstrip('/'));os.makedirs(os.path.dirname(out),exist_ok=True);open(out,'w',encoding='utf-8').write(s)
add_top(out,[('إعداد','Hong Life Calculators'),('آخر تحقق',DT),('المصادر','هيئة الزكاة والضريبة والجمارك، وزارة المالية الإماراتية، القانون المصري 67/2016')],
 [('form-wrap','الحاسبة'),('ex','أمثلة محسوبة'),('vat','ضريبة القيمة المضافة'),('how','طريقة الحساب'),('tips','أخطاء شائعة'),('faq','أسئلة شائعة')],'محتويات الصفحة',('#ar-ex','ar'))
t=open(out,encoding='utf-8').read()
t=t.replace('<section class="app"></section>','',1)
if 'html[dir=rtl] .hl-toc ol' not in t: t=t.replace('</head>','<style>html[dir=rtl] .hl-toc ol{padding-left:0;padding-right:20px}</style></head>',1)
open(out,'w',encoding='utf-8').write(t)
print(out, t.count('FAQPage'), t.count('hl:deep'))
