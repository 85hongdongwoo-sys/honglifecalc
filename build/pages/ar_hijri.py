"""/ar/hijri-converter.html — NEW page (2026-12-18): Hijri <-> Gregorian converter on the Umm al-Qura calendar, today's
Hijri date (Riyadh time), age in Hijri and Gregorian years, weekday, and a month table for any Hijri year (copy to Excel).

Calendar data: month starts 1343-1500 AH (1 Aug 1924 - 16 Nov 2077) from the `hijridate` package (MONTH_STARTS, built from
archived Umm al-Qura newspapers and KACST comparison data). The browser's built-in 'islamic-umalqura' calendar (ICU) was
NOT used: tested day by day against hijridate it agrees only for 1420-1450 AH and is off by a day in about two thirds of
days before 1420 AH and after 1450 AH, so the page embeds the table itself (month lengths, 1,896 months).
Spot checks against official sources on 18 Dec 2026: uqn.gov.sa header "8 رجب 1448 | 17 ديسمبر 2026"; Council of Ministers
news dated 1445-4-16 = 31-10-2023; Supreme Court statement 29/9/1447 = 18-03-2026 (Eid 1/10/1447 = 20 Mar 2026); Dar al-Ifta
header 30 Nov 2026 = 20 Jumada II 1448. All match the table.
Template: /ar/days-between-dates-calculator.html (simple form + #out). Writes overlay/ar/hijri-converter.html."""
import json, os, re, sys
from datetime import date
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from enrich_lib import ORIG, OUT, TBL_CSS, TOP_CSS, table
from hijridate import Hijri, Gregorian
from hijridate import ummalqura as UQ
import calendar

PATH = '/ar/hijri-converter.html'
URL = 'https://honglifecalc.com' + PATH
TITLE = 'تحويل التاريخ من هجري الى ميلادي والعكس – أم القرى مع العمر'
H1 = 'تحويل التاريخ من هجري الى ميلادي'
DESC = ('حوّل التاريخ من هجري إلى ميلادي والعكس بتقويم أم القرى، واعرف التاريخ الهجري اليوم وعمرك بالهجري والميلادي. '
        'مثال: 1 محرم 1448 = 16 يونيو 2026.')
CHK = '18 ديسمبر 2026'
T = date(2026, 12, 18)

HM = ['محرم', 'صفر', 'ربيع الأول', 'ربيع الآخر', 'جمادى الأولى', 'جمادى الآخرة', 'رجب', 'شعبان', 'رمضان', 'شوال', 'ذو القعدة', 'ذو الحجة']
GM = ['يناير', 'فبراير', 'مارس', 'أبريل', 'مايو', 'يونيو', 'يوليو', 'أغسطس', 'سبتمبر', 'أكتوبر', 'نوفمبر', 'ديسمبر']
WD = ['الاثنين', 'الثلاثاء', 'الأربعاء', 'الخميس', 'الجمعة', 'السبت', 'الأحد']  # date.weekday() order

# ---- calendar data for the page (month lengths 28..31 stored as one digit each, minus 28) ----
MS = UQ.MONTH_STARTS
LENS = ''.join(str(b - a - 28) for a, b in zip(MS, MS[1:]))
assert len(LENS) == (1500 - 1343 + 1) * 12 and set(LENS) <= set('0123')
E0 = MS[0] + 2400000 - 2440588          # RJD -> days since 1970-01-01
assert date(1970, 1, 1).toordinal() + E0 == date(1924, 8, 1).toordinal()

# ---- Python re-implementation used for every number in the article ----
def g2h(g): h = Gregorian(g.year, g.month, g.day).to_hijri(); return (h.year, h.month, h.day)
def h2g(y, m, d): g = Hijri(y, m, d).to_gregorian(); return date(g.year, g.month, g.day)
def mlen(y, m): return Hijri(y, m, 1).month_length()


def gage(b, d):
    y = d.year - b.year; m = d.month - b.month; dd = d.day - b.day
    if dd < 0:
        m -= 1; pmy, pm = (d.year, d.month - 1) if d.month > 1 else (d.year - 1, 12)
        dd = (d - date(pmy, pm, min(b.day, calendar.monthrange(pmy, pm)[1]))).days
    if m < 0: y -= 1; m += 12
    return y, m, dd


def hage(b, d):
    hb, hd = g2h(b), g2h(d)
    y = hd[0] - hb[0]; m = hd[1] - hb[1]; dd = hd[2] - hb[2]
    if dd < 0:
        m -= 1; py, pm = (hd[0], hd[1] - 1) if hd[1] > 1 else (hd[0] - 1, 12)
        dd = (d - h2g(py, pm, min(hb[2], mlen(py, pm)))).days
    if m < 0: y -= 1; m += 12
    return y, m, dd


def pl(n, f):
    if n == 0: return '0 ' + f[4]
    if n == 1: return f[2]
    if n == 2: return f[3]
    return f'{n:,} ' + (f[4] if n % 100 == 0 else f[1] if 3 <= abs(n) % 100 <= 10 else f[0])


Y = ['سنة', 'سنوات', 'سنة واحدة', 'سنتان', 'سنة']
M = ['شهرًا', 'أشهر', 'شهر واحد', 'شهران', 'شهر']
D = ['يومًا', 'أيام', 'يوم واحد', 'يومان', 'يوم']
full = lambda a: ' و'.join([pl(a[0], Y)] * bool(a[0]) + [pl(a[1], M)] * bool(a[1]) + [pl(a[2], D)] * bool(a[2] or not (a[0] or a[1])))
fg = lambda g: f'{g.day} {GM[g.month-1]} {g.year}'
fh = lambda h: f'{h[2]} {HM[h[1]-1]} {h[0]}'

TH = g2h(T)
assert TH == (1448, 7, 9)                                   # uqn.gov.sa header: 8 Rajab 1448 = 17 Dec 2026
assert g2h(date(2026, 12, 17)) == (1448, 7, 8)
assert g2h(date(2023, 10, 31)) == (1445, 4, 16)             # Council of Ministers news dateline
assert g2h(date(2026, 3, 18)) == (1447, 9, 29) and g2h(date(2026, 3, 20)) == (1447, 10, 1)  # Supreme Court, Shawwal 1447
assert g2h(date(2026, 4, 19)) == (1447, 11, 2)              # Court made this day 1 Dhu al-Qa'da (one day after the calendar)
assert g2h(date(2026, 2, 18)) == (1447, 9, 1)               # Umm al-Qura 1 Ramadan 1447; Egypt began Thursday 19 Feb
assert g2h(date(2026, 11, 30)) == (1448, 6, 20)             # Dar al-Ifta header

# worked examples (birth dates), age on 18 Dec 2026
EXH = [(1410, 7, 15), (1420, 1, 1), (1405, 12, 10), (1438, 1, 1)]
EXG = [date(1990, 5, 15), date(2000, 1, 1)]
rows = []; EX = {}
for h in EXH:
    g = h2g(*h); a, b = gage(g, T), hage(g, T); EX[h] = (g, a, b, (T - g).days)
    rows.append([fh(h) + ' هـ', fg(g) + ' م', WD[g.weekday()], full(b), full(a), f'{(T - g).days:,}'])
for g in EXG:
    h = g2h(g); a, b = gage(g, T), hage(g, T); EX[g] = (h, a, b, (T - g).days)
    rows.append([fh(h) + ' هـ', fg(g) + ' م', WD[g.weekday()], full(b), full(a), f'{(T - g).days:,}'])
for k, v in EX.items(): print(k, v)
assert EX[(1410, 7, 15)][0] == date(1990, 2, 10) and EX[(1410, 7, 15)][2] == (37, 11, 23) and EX[(1410, 7, 15)][1] == (36, 10, 8)
assert EX[date(1990, 5, 15)][0] == (1410, 10, 20)
assert EX[(1438, 1, 1)][0] == date(2016, 10, 2)
e1 = EX[(1410, 7, 15)]; e2 = EX[date(1990, 5, 15)]; e3 = EX[(1405, 12, 10)]

# table: months of 1448
m48 = []
for m in range(1, 13):
    g = h2g(1448, m, 1); m48.append([str(m), HM[m-1], f'{WD[g.weekday()]} {fg(g)}', str(mlen(1448, m))])
# table: 1 Muharram 1435-1451
yrs = [[f'{y} هـ', f'{WD[h2g(y,1,1).weekday()]} {fg(h2g(y,1,1))}', str(sum(mlen(y, m) for m in range(1, 13)))] for y in range(1435, 1452)]
ylen = {y: sum(mlen(y, m) for m in range(1, 13)) for y in range(1343, 1501)}
assert set(ylen[y] for y in range(1420, 1501)) <= {354, 355}
r1448 = h2g(1448, 9, 1); f1448 = h2g(1448, 10, 1); a1448 = h2g(1448, 12, 10); n1449 = h2g(1449, 1, 1)
print('1448 Ramadan', r1448, 'Eid', f1448, 'Adha', a1448, '1449', n1449)
assert (n1449 - h2g(1448, 1, 1)).days == 355 and h2g(1448, 7, 1) == date(2026, 12, 10) and mlen(1448, 6) == 29
assert (r1448, f1448, a1448, n1449) == (date(2027, 2, 8), date(2027, 3, 9), date(2027, 5, 16), date(2027, 6, 6))
# rule-of-thumb formulas (mean Hijri year 354.367 d, Gregorian 365.2425 d)
k = 354.367 / 365.2425
gy_est = 1448 * k + 621.57
hy_est = (2026 - 621.57) / k
print('estimates', gy_est, hy_est, k)
assert int(gy_est) == 2026 and int(hy_est) == 1447

CSS = '''<style id="hj-css">
.app>#form,.app>#out{min-width:0;max-width:100%}@media(max-width:860px){section.app{grid-template-columns:minmax(0,1fr)!important}}#out{overflow:hidden}
.hj-today{background:#F3F8FF;border:1px solid #D6E6FD;border-radius:12px;padding:12px 14px;margin:0 0 14px}
.hj-today span{display:block;font-size:13px;color:var(--muted,#5B6B82);font-weight:700}
.hj-today b{display:block;font-size:24px;line-height:1.3;color:#12305C;margin-top:2px}
.hj-today em{display:block;font-style:normal;font-size:14px;color:#12305C;margin-top:2px}
.hj-tabs{display:grid;grid-template-columns:1fr 1fr;gap:6px;margin:0 0 12px}
.hj-tabs button{font:inherit;font-size:14px;font-weight:700;border:1px solid var(--line,#E3E7EE);background:#fff;color:#12305C;border-radius:10px;padding:9px 6px;cursor:pointer;min-height:42px}
.hj-tabs button[aria-pressed="true"]{background:#12305C;color:#fff;border-color:#12305C}
.hj-row{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1.4fr) minmax(0,1fr);gap:8px}
.hj-row .f{margin:0}
#out .big b{font-family:inherit;font-size:clamp(24px,5vw,34px)}
#out .kv div,#out .kv div:nth-child(even),#out .tbl td,#out .tbl th{font-family:inherit}
.hj-note{font-size:13px;color:var(--muted,#5B6B82);margin:10px 0 0}
.hj-err{background:#FFF4E5;border:1px solid #F5D39B;border-radius:10px;padding:10px 12px;color:#7A4B00;font-size:14px}
.hj-copy{font:inherit;font-size:13px;font-weight:700;border:1px solid #12305C;background:#fff;color:#12305C;border-radius:9px;padding:7px 12px;cursor:pointer;margin:8px 0 0}
#out h3{font-size:16px;margin:18px 0 8px}
#out .scroll{overflow-x:auto}#out .tbl{width:100%;font-size:13.5px}
@media(max-width:600px){.hj-row{grid-template-columns:minmax(0,.7fr) minmax(0,1.3fr) minmax(0,1fr)}}
</style>'''

MOPTS = ''.join(f'<option value="{i+1}"{" selected" if i == 6 else ""}>{i+1} – {n}</option>' for i, n in enumerate(HM))
DOPTS = ''.join(f'<option value="{d}"{" selected" if d == 15 else ""}>{d}</option>' for d in range(1, 31))
FORM = f'''<form class="card" id="form" onsubmit="return false"><div id="todaybox"></div><h2>اختر نوع التحويل</h2>
<div class="hj-tabs" role="group" aria-label="نوع التحويل"><button type="button" id="mh" aria-pressed="true">هجري ← ميلادي</button><button type="button" id="mg" aria-pressed="false">ميلادي ← هجري</button></div>
<div id="fh"><div class="hj-row"><label class="f"><span>اليوم</span><select id="hd">{DOPTS}</select></label>
<label class="f"><span>الشهر الهجري</span><select id="hm">{MOPTS}</select></label>
<label class="f"><span>السنة (هـ)</span><input id="hy" type="text" inputmode="numeric" maxlength="4" value="1410" dir="ltr"></label></div></div>
<div id="fg" hidden><label class="f"><span>التاريخ الميلادي</span><input id="gd" type="date" min="1924-08-01" max="2077-11-16" value="1990-05-15"></label></div>
<label class="f"><span>احسب العمر في تاريخ (ميلادي)</span><input id="at" type="date" min="1924-08-01" max="2077-11-16"></label>
<p class="hj-note">تقويم أم القرى من 1 محرم 1343 هـ (1 أغسطس 1924) إلى 30 ذو الحجة 1500 هـ (16 نوفمبر 2077). اليوم محسوب بتوقيت الرياض.</p>
</form><section class="card" id="out" aria-live="polite"><p>جارٍ الحساب …</p></section>'''

JS = r'''<script>
(function(){'use strict';
const $=id=>document.getElementById(id);
const H0=1343,E0=__E0__,L='__LENS__';
const ST=[E0];for(let i=0;i<L.length;i++)ST.push(ST[i]+28+(+L[i]));
const HM=__HM__,GM=__GM__,WD=['الأحد','الاثنين','الثلاثاء','الأربعاء','الخميس','الجمعة','السبت'];
const nf=new Intl.NumberFormat('ar-SA-u-nu-latn');const HG=HM.map(x=>x.replace(/^ذو /,'ذي '));
const mlen=(y,m)=>28+(+L[(y-H0)*12+m-1]);
const h2e=(y,m,d)=>ST[(y-H0)*12+m-1]+d-1;
function e2h(e){let lo=0,hi=ST.length-2;if(e<ST[0]||e>=ST[ST.length-1])return null;while(lo<hi){const mid=(lo+hi+1)>>1;if(ST[mid]<=e)lo=mid;else hi=mid-1}return[H0+Math.floor(lo/12),lo%12+1,e-ST[lo]+1]}
const g2e=(y,m,d)=>Math.round(Date.UTC(y,m-1,d)/864e5);
const e2g=e=>{const t=new Date(e*864e5);return[t.getUTCFullYear(),t.getUTCMonth()+1,t.getUTCDate()]};
const dim=(y,m)=>new Date(Date.UTC(y,m,0)).getUTCDate();
const wd=e=>WD[(new Date(e*864e5).getUTCDay())];
const toW=v=>String(v).replace(/[٠-٩]/g,c=>c.charCodeAt(0)-1632).replace(/[۰-۹]/g,c=>c.charCodeAt(0)-1776).replace(/[^0-9]/g,'');const p2=n=>String(n).padStart(2,'0');
const fh=h=>h[2]+' '+HM[h[1]-1]+' '+h[0]+' هـ',fg=g=>g[2]+' '+GM[g[1]-1]+' '+g[0]+' م';
const nh=h=>p2(h[2])+'/'+p2(h[1])+'/'+h[0],ng=g=>p2(g[2])+'/'+p2(g[1])+'/'+g[0];
const pl=(n,f)=>{if(n===0)return '0 '+f[4];if(n===1)return f[2];if(n===2)return f[3];const m=Math.abs(n)%100;return nf.format(n)+' '+(m===0?f[4]:m>=3&&m<=10?f[1]:f[0])};
const Y=['سنة','سنوات','سنة واحدة','سنتان','سنة'],M=['شهرًا','أشهر','شهر واحد','شهران','شهر'],D=['يومًا','أيام','يوم واحد','يومان','يوم'];
const full=a=>{const p=[];if(a[0])p.push(pl(a[0],Y));if(a[1])p.push(pl(a[1],M));if(a[2]||!p.length)p.push(pl(a[2],D));return p.join(' و')};
function gage(b,d){const B=e2g(b),T=e2g(d);let y=T[0]-B[0],m=T[1]-B[1],dd=T[2]-B[2];if(dd<0){m--;const py=T[1]>1?T[0]:T[0]-1,pm=T[1]>1?T[1]-1:12;dd=d-g2e(py,pm,Math.min(B[2],dim(py,pm)))}if(m<0){y--;m+=12}return[y,m,dd]}
function hage(b,d){const B=e2h(b),T=e2h(d);let y=T[0]-B[0],m=T[1]-B[1],dd=T[2]-B[2];if(dd<0){m--;const py=T[1]>1?T[0]:T[0]-1,pm=T[1]>1?T[1]-1:12;dd=d-h2e(py,pm,Math.min(B[2],mlen(py,pm)))}if(m<0){y--;m+=12}return[y,m,dd]}
function riyadhToday(){const p={};new Intl.DateTimeFormat('en-CA',{timeZone:'Asia/Riyadh',year:'numeric',month:'numeric',day:'numeric'}).formatToParts(new Date()).forEach(x=>p[x.type]=x.value);return g2e(+p.year,+p.month,+p.day)}
const TODAY=riyadhToday();let mode='h',tsv='';
const big=(l,v,s)=>'<div class="big"><span>'+l+'</span><b>'+v+'</b>'+(s?'<em>'+s+'</em>':'')+'</div>';
const kv=rows=>'<div class="kv">'+rows.map(r=>'<div>'+r[0]+'</div><div>'+r[1]+'</div>').join('')+'</div>';
function todayBox(){const h=e2h(TODAY),g=e2g(TODAY);return '<div class="hj-today" id="today"><span>التاريخ الهجري اليوم في السعودية (أم القرى)</span><b>'+wd(TODAY)+' '+fh(h)+'</b><em>'+nh(h)+' هـ · '+fg(g)+' ('+ng(g)+')</em></div>'}
function yearTable(y){let r=[],t=['الشهر\tاسم الشهر\tأول يوم (ميلادي)\tعدد الأيام'];for(let m=1;m<=12;m++){const e=h2e(y,m,1),g=e2g(e);r.push('<tr><td>'+m+'</td><td>'+HM[m-1]+'</td><td>'+wd(e)+' '+g[2]+' '+GM[g[1]-1]+' '+g[0]+'</td><td>'+mlen(y,m)+'</td></tr>');t.push(m+'\t'+HM[m-1]+'\t'+g[0]+'-'+p2(g[1])+'-'+p2(g[2])+'\t'+mlen(y,m))}
 tsv=t.join('\n');return '<h3>أشهر سنة '+y+' هـ بتقويم أم القرى</h3><div class="scroll"><table class="tbl"><thead><tr><th>#</th><th>الشهر</th><th>أول يوم</th><th>الأيام</th></tr></thead><tbody>'+r.join('')+'</tbody></table></div><button type="button" class="hj-copy" id="cp">نسخ الجدول للصقه في Excel</button>'}
function calc(){let e,h,g,err='';
 if(mode==='h'){const y=Math.round(+toW($('hy').value)),m=+$('hm').value,d=+$('hd').value;
  if(!(y>=H0&&y<=1500))return '<p class="hj-err">أدخل سنة هجرية بين 1343 و1500.</p>';
  const n=mlen(y,m);if(d>n)return '<p class="hj-err">شهر '+HG[m-1]+' '+y+' هـ فيه '+n+' يومًا فقط في تقويم أم القرى، فلا يوجد يوم '+d+'. اختر يومًا من 1 إلى '+n+'.</p>'+yearTable(y);
  e=h2e(y,m,d);h=[y,m,d];g=e2g(e)}
 else{const v=$('gd').value.split('-').map(Number);if(v.length<3||!v[0])return '<p class="hj-err">اختر تاريخًا ميلاديًا.</p>';e=g2e(v[0],v[1],v[2]);h=e2h(e);g=v;if(!h)return '<p class="hj-err">التاريخ خارج نطاق تقويم أم القرى (1 أغسطس 1924 – 16 نوفمبر 2077).</p>'}
 const av=$('at').value.split('-').map(Number),at=av.length===3&&av[0]?g2e(av[0],av[1],av[2]):TODAY,ath=e2h(at);
 let out=big(mode==='h'?'التاريخ الميلادي':'التاريخ الهجري',mode==='h'?fg(g):fh(h),wd(e)+' · '+(mode==='h'?ng(g):nh(h)+' هـ'));
 const rows=[['اليوم',wd(e)],['بالهجري',fh(h)+' ('+nh(h)+')'],['بالميلادي',fg(g)+' ('+ng(g)+')'],['أيام شهر '+HG[h[1]-1]+' '+h[0],nf.format(mlen(h[0],h[1]))+' يومًا']];
 const atl=at===TODAY?'اليوم':'في '+fg(e2g(at));
 if(ath&&at>=e){rows.push(['العمر بالميلادي '+atl,full(gage(e,at))],['العمر بالهجري '+atl,full(hage(e,at))],['عدد الأيام',pl(at-e,D)]);
  let ny=ath[0]+((ath[1]>h[1]||(ath[1]===h[1]&&(ath[2]>h[2]||(ath[2]===h[2]&&ath[0]===h[0]))))?1:0);if(ny<=1500){const ne=h2e(ny,h[1],Math.min(h[2],mlen(ny,h[1])));rows.push(['ذكرى الميلاد الهجرية القادمة',fh([ny,h[1],Math.min(h[2],mlen(ny,h[1]))])+' = '+fg(e2g(ne))+(ne-at===0?' (اليوم)':' (بعد '+pl(ne-at,D)+')')])}}
 else if(at<e)rows.push(['المدة',(at===TODAY?'بعد ':'بعد تاريخ الحساب بـ ')+pl(e-at,D)]);
 return out+kv(rows)+yearTable(h[0])+'<p class="hj-note">الأشهر المرتبطة بالعبادة (رمضان وشوال وذو الحجة) تبدأ رسميًا بقرار رؤية الهلال، وقد تختلف يومًا عن التقويم.</p>'}
function run(){try{if(!$('today'))$('todaybox').innerHTML=todayBox();$('out').innerHTML=calc();const b=$('cp');if(b)b.onclick=()=>{const ok=()=>{b.textContent='تم النسخ ✓'},fb=()=>{const t=document.createElement('textarea');t.value=tsv;t.style.position='fixed';t.style.opacity='0';document.body.appendChild(t);t.select();try{if(document.execCommand('copy'))ok()}catch(_){}t.remove()};if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(tsv).then(ok,fb);else fb()}}catch(err){console.error(err)}}
function setMode(m){mode=m;$('mh').setAttribute('aria-pressed',m==='h');$('mg').setAttribute('aria-pressed',m==='g');$('fh').hidden=m!=='h';$('fg').hidden=m!=='g';run()}
$('mh').addEventListener('click',()=>setMode('h'));$('mg').addEventListener('click',()=>setMode('g'));
const tg=e2g(TODAY);$('at').value=tg[0]+'-'+p2(tg[1])+'-'+p2(tg[2]);
$('form').addEventListener('input',run);$('form').addEventListener('change',run);run();
window.HJ={h2e,e2h,g2e,e2g,mlen,gage,hage};
})();
</script>'''
JS = (JS.replace('__E0__', str(E0)).replace('__LENS__', LENS)
      .replace('__HM__', json.dumps(HM, ensure_ascii=False)).replace('__GM__', json.dumps(GM, ensure_ascii=False)))

FAQ = [
 ('كيف أحوّل التاريخ من هجري إلى ميلادي؟',
  f'اختر «هجري ← ميلادي»، ثم اليوم والشهر والسنة الهجرية. تظهر النتيجة فورًا مع يوم الأسبوع. مثال: 15 رجب 1410 هـ = <b>{fg(e1[0])}</b>، وكان يوم {WD[e1[0].weekday()]}.'),
 ('ما هو التاريخ الهجري اليوم في السعودية؟',
  'يظهر في أعلى الحاسبة باسم «التاريخ الهجري اليوم»، محسوبًا بتقويم أم القرى وبتوقيت الرياض، مع الصيغة الرقمية (يوم/شهر/سنة). يتغيّر عند منتصف الليل بتوقيت السعودية.'),
 ('كيف أحوّل التاريخ من هجري إلى ميلادي مع العمر؟',
  f'أدخل تاريخ ميلادك الهجري، وستجد تحته عمرك بالميلادي وعمرك بالهجري وعدد الأيام. من وُلد في 15 رجب 1410 هـ عمره في {CHK}: {full(e1[1])} بالميلادي، و{full(e1[2])} بالهجري.'),
 ('لماذا عمري بالهجري أكبر من عمري بالميلادي؟',
  'لأن السنة الهجرية 354 أو 355 يومًا فقط، أي أقصر من الميلادية بنحو 11 يومًا. الفرق يتراكم: كل 33 سنة ميلادية تقريبًا تساوي 34 سنة هجرية.'),
 ('هل يختلف التاريخ الهجري في مصر عن السعودية؟',
  'أحيانًا بيوم. السعودية تستخدم تقويم أم القرى في المعاملات، وتعلن المحكمة العليا بداية الأشهر المرتبطة بالعبادة. مصر تعلن بداية الشهر عن طريق دار الإفتاء بعد استطلاع الهلال. في رمضان 1447 هـ بدأ الصيام في السعودية يوم الأربعاء 18 فبراير 2026، وفي مصر يوم الخميس 19 فبراير.'),
 ('كم يومًا في الشهر الهجري؟',
  '29 أو 30 يومًا. لا يوجد ترتيب ثابت، فقد يأتي شهران من 30 يومًا متتاليين. اختر أي سنة في الحاسبة وسيظهر جدول بعدد أيام كل شهر فيها.'),
 ('متى بدأت سنة 1438 هـ؟',
  'بدأت يوم الأحد 2 أكتوبر 2016 (1 محرم 1438 هـ) بتقويم أم القرى. وبدأت سنة 1444 هـ يوم السبت 30 يوليو 2022.'),
 ('متى يبدأ رمضان 1448 هـ؟',
  f'في تقويم أم القرى يوافق 1 رمضان 1448 هـ يوم الاثنين <b>{fg(r1448)}</b>. لكن بداية الصيام الفعلية تعلنها المحكمة العليا بعد تحرّي الهلال مساء 29 شعبان، وقد تتأخر يومًا.'),
 ('متى تحوّلت السعودية إلى التاريخ الميلادي؟',
  'وافق مجلس الوزراء في 16 ربيع الآخر 1445 هـ (31 أكتوبر 2023) على أن تُحسب المدد في جميع الإجراءات والتعاملات الرسمية بالتاريخ الميلادي، عدا ما ارتبط بأحكام الشريعة أو نصّ صراحة على الحساب الهجري. التقويم الهجري لم يُلغَ، وما زال يُكتب في كثير من الوثائق.'),
 ('كيف أحوّل التاريخ الهجري إلى ميلادي في Excel؟',
  'اختر السنة في الحاسبة، واضغط «نسخ الجدول للصقه في Excel» والصقه في ورقة. الجدول فيه أول يوم ميلادي لكل شهر. بعدها: التاريخ الميلادي = أول يوم في الشهر + (رقم اليوم − 1). الطريقة مشروحة بالتفصيل في قسم Excel.'),
 ('ما المدى الذي تغطيه الحاسبة؟',
  'من 1 محرم 1343 هـ (1 أغسطس 1924) إلى 30 ذو الحجة 1500 هـ (16 نوفمبر 2077). خارج هذا المدى لا توجد بيانات أم القرى معتمدة، لذلك لا تعرض الحاسبة نتيجة.'),
]

ANS = ('<b>باختصار:</b> اختر «هجري ← ميلادي» أو «ميلادي ← هجري» وأدخل التاريخ، فتظهر النتيجة بتقويم أم القرى مع يوم الأسبوع '
       'وعمرك بالسنتين. التاريخ الهجري اليوم معروض أعلى الحاسبة بتوقيت الرياض. مثال: <b>1 محرم 1448 هـ = 16 يونيو 2026</b>، '
       'والسنة الهجرية أقصر من الميلادية بنحو <b>11 يومًا</b>.')

ART = (f'''<p class="hl-ans" style="background:#F3F8FF;border:1px solid #D6E6FD;border-radius:12px;padding:12px 14px;margin:0 0 14px;line-height:1.6">{ANS}</p>
<h2 id="examples-h">أمثلة محسوبة: تحويل تاريخ الميلاد مع العمر</h2>
<p>هذه تواريخ ميلاد افتراضية للتوضيح، حوّلناها بالحاسبة نفسها، وحسبنا العمر في {CHK} (9 رجب 1448 هـ).</p>
<div id="examples">''' + table(['التاريخ الهجري', 'التاريخ الميلادي', 'اليوم', 'العمر بالهجري', 'العمر بالميلادي', 'الأيام'], rows) + f'''</div>
<p>لاحظ الصف الأول. صاحبه وُلد في 15 رجب 1410 هـ، أي {fg(e1[0])}. عمره بالميلادي {pl(e1[1][0], Y)}، لكنه بالهجري {pl(e1[2][0], Y)} وقارب الثامنة والثلاثين. ليس خطأ: عاش {e1[3]:,} يومًا، وهذه الأيام تكفي لعدد أكبر من السنوات القصيرة.</p>
<p>والصف الثالث مثال مألوف لمن وُلد يوم عيد الأضحى: 10 ذو الحجة 1405 هـ وافق يوم {WD[e3[0].weekday()]} {fg(e3[0])}.</p>

<h2 id="today-h">التاريخ الهجري اليوم: في السعودية وبالأرقام</h2>
<p>المربع الأزرق أعلى الحاسبة يعرض التاريخ الهجري لليوم بتقويم أم القرى، وهو التقويم الذي تكتبه الجهات الحكومية في السعودية بجانب التاريخ الميلادي. الحاسبة تأخذ اليوم بتوقيت الرياض، لا بتوقيت جهازك، فلا يتقدّم التاريخ أو يتأخر إن كنت مسافرًا.</p>
<p>كتابة التاريخ الهجري بالأرقام تكون عادة بالترتيب: اليوم/الشهر/السنة ثم «هـ». فمثلًا 9 رجب 1448 هـ تُكتب <b>09/07/1448 هـ</b>، لأن رجب هو الشهر السابع. وفي بعض الأنظمة الإلكترونية تُكتب بالعكس: 1448/07/09. الرقمان نفس التاريخ، فانتبه للترتيب قبل أن تنسخه في نموذج.</p>
<p>ولمن يسأل «الشهر الهجري كم؟» هذا ترتيب الأشهر ورقم كل منها، مع أول يوم في كل شهر من سنة 1448 هـ وعدد أيامه:</p>
<div id="months">''' + table(['رقم الشهر', 'اسم الشهر', 'أول يوم (ميلادي)', 'عدد الأيام'], m48) + f'''</div>
<p>رجب 1448 بدأ يوم الخميس 10 ديسمبر 2026 وفيه 30 يومًا، ثم يبدأ شعبان في 9 يناير 2027. وفي أم القرى يوافق 1 رمضان 1448 يوم الاثنين {fg(r1448)}، و1 شوال يوم الثلاثاء {fg(f1448)}، و10 ذو الحجة يوم الأحد {fg(a1448)}. تذكّر أن هذه مواعيد التقويم، أما الصيام والعيد فيُعلنان بالرؤية.</p>

<h2 id="years">بداية كل سنة هجرية بالميلادي (1435–1451 هـ)</h2>
<p>كثير من الوثائق القديمة تذكر السنة الهجرية فقط، مثل «مواليد 1438» أو «دفعة 1444». هذا الجدول يعطيك أول يوم من كل سنة، ومنه تعرف أن سنة 1438 هـ امتدت من أكتوبر 2016 إلى سبتمبر 2017 تقريبًا.</p>
''' + table(['السنة الهجرية', '1 محرم يوافق', 'أيام السنة'], yrs) + f'''
<p>السنة الهجرية تبدأ أبكر بنحو 11 يومًا كل عام. لذلك تمرّ بداية السنة على كل فصول السنة الميلادية في نحو 33 سنة. سنة 1449 هـ مثلًا تبدأ في {fg(n1449)}، بعد بداية 1448 بـ 355 يومًا.</p>

<h2 id="age">التحويل مع العمر: كيف تُحسب السنتان؟</h2>
<p>الحاسبة لا تقسم الأيام على 365 أو 354. هي تعدّ كما يعدّ الناس على التقويم: السنوات الكاملة، ثم الأشهر، ثم الأيام.</p>
<p><b>العمر بالميلادي</b>: من 10 فبراير 1990 إلى 18 ديسمبر 2026. آخر عيد ميلاد كان 10 فبراير 2026، فهي 36 سنة. ومن 10 فبراير إلى 10 ديسمبر عشرة أشهر. ومن 10 إلى 18 ديسمبر ثمانية أيام. النتيجة {full(e1[1])}.</p>
<p><b>العمر بالهجري</b>: من 15 رجب 1410 إلى 9 رجب 1448. يوم 9 أصغر من 15، فلم يكتمل الشهر بعد. نرجع إلى 15 جمادى الآخرة 1448، ونعدّ منه: جمادى الآخرة في أم القرى 29 يومًا، فتبقى 14 يومًا حتى نهايته، ثم 9 أيام من رجب = 23 يومًا. والنتيجة {full(e1[2])}.</p>
<p>هذا هو سبب أهمية التقويم الدقيق. لو حسبت بشهر ثابت من 30 يومًا لخرج لك 24 يومًا بدل 23.</p>
<p>وإن كنت تحتاج عمرك في تاريخ معيّن، مثل آخر يوم للتقديم على وظيفة أو بعثة، فغيّر خانة «احسب العمر في تاريخ». كثير من الشروط تُكتب اليوم بالسنوات الميلادية، لكن بعض الأنظمة القديمة ما زالت بالهجري، فاقرأ الشرط جيدًا قبل الحساب.</p>
<p>وتعرض الحاسبة أيضًا «ذكرى الميلاد الهجرية القادمة». من وُلد في 30 من شهر، ثم جاء الشهر في سنة ما 29 يومًا فقط، تُحسب ذكراه في آخر يوم من الشهر.</p>

<h2 id="ummalqura">ما هو تقويم أم القرى؟</h2>
<p>تقويم أم القرى هو التقويم الهجري الرسمي المعتمد في المملكة العربية السعودية. صدر أول عدد منه عام 1346 هـ (1927 م) من مطبعة الحكومة في مكة المكرمة. ومنذ عام 1400 هـ تشرف عليه لجنة يرأسها رئيس مدينة الملك عبدالعزيز للعلوم والتقنية.</p>
<p>هو تقويم محسوب فلكيًا مسبقًا، لا ينتظر رؤية الهلال كل شهر. القاعدة المعمول بها الآن، باختصار: إذا وُلد الهلال فلكيًا (الاقتران) قبل غروب الشمس في مكة المكرمة، وغرب القمر بعد الشمس في مكة، فاليوم التالي هو أول الشهر. وإلا يكتمل الشهر ثلاثين يومًا.</p>
<p>لأنه محسوب، يمكن معرفة تواريخه قبل سنوات. وهذا ما تفعله الحاسبة: فيها جدول بطول كل شهر من محرم 1343 إلى ذي الحجة 1500، أي 1,896 شهرًا. لا تعتمد على تقويم المتصفح، لأننا اختبرنا جدول أم القرى المضمّن في المتصفحات (مكتبة ICU) يومًا بيوم، فوجدناه يتفق مع بيانات أم القرى بين 1420 و1450 هـ فقط، ويختلف بيوم في كثير من الأيام قبل ذلك وبعده. ومواليد السبعينيات والثمانينيات هم أكثر من يحتاج هذا التحويل.</p>
<p>ملاحظة على التواريخ القديمة: قواعد أم القرى تغيّرت أكثر من مرة قبل 1420 هـ. الحاسبة تتبع التواريخ كما صدرت في التقويم وقتها، لا كما لو حُسبت اليوم بالقاعدة الجديدة. لذلك قد تجد موقعًا آخر يعطي يومًا مختلفًا لتاريخ من الستينيات، والفرق في طريقة الحساب لا في خطأ الإدخال.</p>

<h2 id="sighting">لماذا قد يختلف التاريخ يومًا عن رؤية الهلال؟</h2>
<p>في السعودية نظامان يعملان معًا. التقويم يُستخدم للمعاملات اليومية والوثائق. أما بداية الأشهر المرتبطة بالعبادة، مثل رمضان وشوال وذي الحجة، فتعلنها المحكمة العليا بعد تحرّي رؤية الهلال مساء التاسع والعشرين.</p>
<p>غالبًا يتفقان. في شوال 1447 هـ مثلًا قررت المحكمة العليا أن الخميس 30 رمضان (19 مارس 2026) مكمّل للشهر، وأن العيد يوم الجمعة 20 مارس، وهذا هو 1 شوال في أم القرى نفسه.</p>
<p>لكن ليس دائمًا. في ذي القعدة 1447 هـ لم يُرَ الهلال مساء الجمعة، فأكملت المحكمة شوال ثلاثين يومًا، وكان أول ذي القعدة يوم الأحد 19 أبريل 2026. في تقويم أم القرى كان ذلك اليوم 2 ذو القعدة. أي أن الفرق يوم واحد، ويستمر حتى نهاية الشهر.</p>
<p>القاعدة العملية: للمعاملات والعقود والوثائق اعتمد التقويم. ولمواعيد الصيام والعيد والحج انتظر بيان المحكمة العليا.</p>

<h2 id="egypt">التاريخ الهجري اليوم في مصر والدول الأخرى</h2>
<p>في مصر تعلن دار الإفتاء المصرية بداية الأشهر الهجرية بعد استطلاع الهلال بلجان شرعية وعلمية في أنحاء الجمهورية. لذلك قد يختلف التاريخ الهجري في مصر عن أم القرى بيوم.</p>
<p>مثال موثّق: في رمضان 1447 هـ لم تثبت الرؤية في مصر مساء الثلاثاء 17 فبراير 2026، فأعلنت دار الإفتاء أن الخميس 19 فبراير هو أول رمضان. وفي السعودية كان أول رمضان يوم الأربعاء 18 فبراير. وفي ذي القعدة 1447 جاء أول الشهر يوم الأحد 19 أبريل في البلدين.</p>
<p>ودول مثل الجزائر والمغرب والأردن وسوريا وسلطنة عُمان لها جهاتها التي تعلن بداية الشهر، فقد يختلف التاريخ الهجري فيها يومًا عن السعودية. هذه الحاسبة تعطي تاريخ أم القرى. إن كنت خارج السعودية وتحتاج التاريخ الديني لبلدك، فارجع إلى بيان الجهة الرسمية فيه.</p>

<h2 id="official">متى تم التحويل إلى التاريخ الميلادي في السعودية؟</h2>
<p>في 16 ربيع الآخر 1445 هـ (31 أكتوبر 2023) وافق مجلس الوزراء على أن تُحسب المدد في جميع الإجراءات والتعاملات الرسمية على أساس التاريخ الميلادي. استثنى القرار ما ارتبط بأحكام الشريعة الإسلامية، وما نصّ صراحة على الحساب بالهجري.</p>
<p>ماذا يعني ذلك لك؟ المهل والمدد في الأنظمة الرسمية تُحسب بالأيام والأشهر الميلادية، فشهر الإشعار أو مدة العقد تُعدّ بالتقويم الميلادي ما لم يُنصّ على غير ذلك. لكن التاريخ الهجري لم يُلغَ، وما زالت وثائق كثيرة قديمة وحديثة تحمله. ولهذا تبقى الحاجة إلى تحويل التاريخ من هجري إلى ميلادي، خصوصًا مع شهادات الميلاد والهويات القديمة.</p>

<h2 id="excel">تحويل التاريخ من هجري إلى ميلادي في Excel</h2>
<p>إن كان عندك عمود طويل من التواريخ الهجرية، فلا تحوّلها واحدًا واحدًا. الطريقة الأضمن:</p>
<ol><li>في الحاسبة اختر أي يوم من السنة الهجرية التي تحتاجها، ثم اضغط «نسخ الجدول للصقه في Excel». ينسخ 12 صفًا: رقم الشهر، اسمه، أول يوم ميلادي، عدد الأيام.</li>
<li>الصق الجدول في ورقة جديدة (كرّر ذلك لكل سنة تحتاجها، وأضف عمودًا للسنة).</li>
<li>في ورقتك: التاريخ الميلادي = أول يوم في ذلك الشهر + (اليوم الهجري − 1). مثلًا 15 رجب 1448: أول رجب هو 10 ديسمبر 2026، فالنتيجة 10 ديسمبر + 14 = 24 ديسمبر 2026.</li>
<li>تحقّق من صفّين أو ثلاثة بالحاسبة قبل الاعتماد على العمود كله.</li></ol>
<p>لماذا لا نكتفي بتنسيق التاريخ الهجري في Excel؟ لأن البرامج لا تحمل كلها نفس جدول أم القرى، كما رأينا مع المتصفحات. والفرق يوم واحد يكفي ليُفسد حساب عمر أو مهلة.</p>

<h2 id="manual">كيف تحوّل السنة يدويًا (تقريبًا)؟</h2>
<p>إن أردت تقديرًا سريعًا بلا حاسبة، فاستخدم هاتين المعادلتين. هما للسنة فقط، ولا تصلحان لليوم:</p>
<ul><li><b>من هجري إلى ميلادي</b>: السنة الميلادية ≈ السنة الهجرية × 0.97 + 621.6. مثال: 1448 × 0.97 + 621.6 ≈ 2026.</li>
<li><b>من ميلادي إلى هجري</b>: السنة الهجرية ≈ (السنة الميلادية − 621.6) ÷ 0.97. مثال: (2026 − 621.6) ÷ 0.97 ≈ 1447.8، أي أن 2026 تقع في 1447 و1448.</li></ul>
<p>الرقم 0.97 هو نسبة طول السنة الهجرية (نحو 354.37 يومًا) إلى الميلادية (365.24 يومًا). المعادلة تخطئ أحيانًا بسنة قرب بداية السنة، لأن السنة الهجرية تبدأ في منتصف السنة الميلادية تقريبًا. للتاريخ الكامل استخدم الحاسبة.</p>

<h2 id="faq" style="margin-top:22px">الأسئلة الشائعة</h2>''' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + f'''
<p class="note">المصادر (تم التحقق في {CHK}): <a href="https://saudipedia.com/article/16810/%D8%AD%D9%83%D9%88%D9%85%D8%A9-%D9%88%D8%B3%D9%8A%D8%A7%D8%B3%D8%A9/%D8%B4%D8%A4%D9%88%D9%86-%D8%AD%D9%83%D9%88%D9%85%D9%8A%D8%A9/%D8%AA%D9%82%D9%88%D9%8A%D9%85-%D8%A3%D9%85-%D8%A7%D9%84%D9%82%D8%B1%D9%89" rel="nofollow">الموسوعة السعودية – تقويم أم القرى (النشأة، اللجنة، قاعدة بداية الشهر)</a>؛
<a href="https://www.uqn.gov.sa/details?p=23982" rel="nofollow">جريدة أم القرى – مجلس الوزراء يوافق على احتساب المدد على أساس التاريخ الميلادي (31 أكتوبر 2023)</a>؛
<a href="https://www.uqn.gov.sa/news/official-statements/4000604" rel="nofollow">جريدة أم القرى – بيان المحكمة العليا: الخميس 30 رمضان 1447 مكمّل للشهر</a>؛
<a href="https://sabq.org/article/-W4iO2l" rel="nofollow">صحيفة سبق – المحكمة العليا: الأحد 19 أبريل 2026 غرة ذي القعدة 1447 (2/11/1447 حسب أم القرى)</a>؛
<a href="https://dar-alifta.org/ar/articles/details/11039/" rel="nofollow">دار الإفتاء المصرية – بيان رؤية هلال رمضان 1447</a>؛
<a href="https://dar-alifta.org/ar/articles/details/11112/" rel="nofollow">دار الإفتاء المصرية – بيان رؤية هلال ذي القعدة 1447</a>؛
<a href="https://pypi.org/project/hijridate/" rel="nofollow">بيانات أشهر أم القرى 1343–1500 هـ (حزمة hijridate، مبنية على أعداد جريدة أم القرى المؤرشفة وبيانات مدينة الملك عبدالعزيز للعلوم والتقنية)</a>. الأمثلة والجداول محسوبة بطريقة هذه الحاسبة، وتواريخ الأشهر الدينية القادمة تقويمية وقد تتغير بإعلان الرؤية.</p>''')

TOC = [('form', 'الحاسبة'), ('examples-h', 'أمثلة مع العمر'), ('today-h', 'التاريخ الهجري اليوم'), ('years', 'بداية كل سنة هجرية'),
       ('age', 'طريقة حساب العمر'), ('ummalqura', 'تقويم أم القرى'), ('sighting', 'رؤية الهلال'), ('egypt', 'مصر والدول الأخرى'),
       ('official', 'التحول إلى الميلادي'), ('excel', 'في Excel'), ('manual', 'التحويل اليدوي'), ('faq', 'أسئلة شائعة')]


def main():
    s = open(os.path.join(ORIG, 'ar/days-between-dates-calculator.html'), encoding='utf-8').read()
    old = 'https://honglifecalc.com/ar/days-between-dates-calculator.html'
    s = re.sub(r'<title>.*?</title>', f'<title>{TITLE}</title>', s, count=1, flags=re.S)
    s = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{DESC}">', s, count=1)
    s = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + TITLE, s, count=1)
    s = re.sub(r'(<meta property="og:description" content=")[^"]*', lambda m: m.group(1) + DESC, s, count=1)
    s = re.sub(r'(<meta property="og:image:alt" content=")[^"]*', lambda m: m.group(1) + H1, s, count=1)
    s = s.replace(old, URL)
    assert old not in s
    s = re.sub(r'<meta name="(robots|googlebot)"[^>]*>', '', s)
    s = re.sub(r'<link rel="alternate" hreflang[^>]*>', '', s)
    ld = [{"@context": "https://schema.org", "@type": "WebApplication", "name": H1, "url": URL, "description": DESC,
           "applicationCategory": "UtilitiesApplication", "operatingSystem": "All", "inLanguage": "ar", "isAccessibleForFree": True,
           "offers": {"@type": "Offer", "price": "0", "priceCurrency": "SAR"}},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "Hong Life", "item": "https://honglifecalc.com/"},
              {"@type": "ListItem", "position": 2, "name": "جميع الحاسبات", "item": "https://honglifecalc.com/ar/"},
              {"@type": "ListItem", "position": 3, "name": H1, "item": URL}]},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
              {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub('<[^>]+>', '', a)}} for q, a in FAQ]}]
    s = re.sub(r'<script type="application/ld\+json">.*?</script>\n?', '', s, flags=re.S)
    s = s.replace('</head>', ''.join('<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False) + '</script>' for x in ld)
                  + CSS + TOP_CSS + '</head>', 1)
    s = re.sub(r'<header class="hero">.*?</header>', '<header class="hero"><div class="in"><span class="year">🇸🇦 تقويم أم القرى · مجاني</span>'
               f'<h1>{H1}</h1><p>والعكس من ميلادي إلى هجري، مع التاريخ الهجري اليوم والعمر بالهجري والميلادي ويوم الأسبوع.</p></div></header>', s, count=1, flags=re.S)
    s = re.sub(r'<section class="app">.*?</section></section>', lambda m: '<section class="app">' + FORM + '</section>', s, count=1, flags=re.S)
    top = (f'<!--hl:deep--><div class="hl-by"><span>إعداد <b>حاسبات Hong Life</b></span><span>تاريخ التحقق <b>{CHK}</b></span>'
           '<span>المصادر <b>تقويم أم القرى، المحكمة العليا، دار الإفتاء المصرية</b></span></div><details class="card hl-toc" open><summary>في هذه الصفحة</summary><ol>'
           + ''.join(f'<li><a href="#{i}">{n}</a></li>' for i, n in TOC) + '</ol></details>')
    s = s.replace('<section class="app">', top + '<section class="app">', 1)
    s = re.sub(r'<article class="card help">.*?</article>', lambda m: '<article class="card help">' + TBL_CSS + ART + '</article>', s, count=1, flags=re.S)
    s = re.sub(r"<script>\n\(function\(\)\{'use strict';.*?</script>", lambda m: JS, s, count=1, flags=re.S)
    s = re.sub(r'<script src="/assets/hl-viz\.js[^"]*" defer></script>', '', s)
    s = s.replace('</body>', '<script src="/assets/hl-views.js?v=4" defer data-target="#examples" data-lang="ar"></script></body>', 1)
    assert 'const H0=1343' in s and 'id="hy"' in s and 'id="egypt"' in s and 'noindex' not in s and 'أيام العمل' not in s
    out = os.path.join(OUT, PATH.lstrip('/'))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w', encoding='utf-8').write(s)
    print(out, len(s))


main()
