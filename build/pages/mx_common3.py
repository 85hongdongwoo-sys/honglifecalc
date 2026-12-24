"""México (/mx/) — 공용 분야 현지 도구 셋째(마지막) 묶음 4개 (2026-12-25). 시안: /tmp/mx_common/PLAN.md 7~10번 (사용자 확인함).
첫·둘째 묶음과 같은 틀·같은 방식(build/pages/mx_common1.py 의 build(), mx_common2.py 의 입력 읽기 COMMON2 를 그대로 씀).
7)  /mx/unidades/fahrenheit-a-celsius.html     — 화씨↔섭씨, 체온(열) 판단, 오븐, 미국 날씨 (분야 conv)
8)  /mx/embarazo/esquema-de-vacunacion.html    — 아기 생일 → 국가 예방접종 일정 날짜·다음 접종 (분야 baby)
9)  /mx/matematicas/probabilidad-melate.html   — 멜라테·레반차·레반치따 확률(조합) + 당첨금 세금 식 (분야 math)
10) /mx/embarazo/peso-y-talla-bebe.html        — 세계보건기구 성장 기준 백분위·Z 점수 (분야 baby)

공식 숫자 (2026-12-25 에 원문을 직접 열어 확인 — 주소는 각 쪽 '출처' 칸):
- NIST Handbook 44 (2024) 부록 C: °C = (°F − 32) ÷ 1.8, °F = °C × 1.8 + 32, K = °C + 273.15 ('Exact').
- NOM-008-SE-2021 표 5 (5.2.2): 'temperatura Celsius · grado Celsius · °C' 특별 이름 유도 단위. 화씨는 문서에 없음.
- IMSS GPC IMSS-350-13 (발열, 3개월~5세, 2013-06-27): 직장 > 38 °C, 겨드랑이 > 37.5 °C, 고막 > 38.2 °C = 열. 입안 값 없음.
  고위험(빨강): 3개월 미만 > 38 °C, 3~6개월 > 39 °C. 5일 이상 열 = 중간 위험. 표 1 나이별 정상 체온(3개월 37.5 … 13세 36.6).
- IMSS 보도 606/2026 (28/11/2026): '열 38도 넘으면' 가정의 진료소(UMF)로, 자가 투약 말 것.
- PRONAM 'Vacunación a lo largo de la vida' 2판 (보건 총회 CSG 2026-07-30 승인, dof.gob.mx/2026/CSG/…): 표 1~11.
  BCG 출생(2,000 g 이상), 첫해에 못 맞으면 5세 전까지(표 1 '5세 미만 미접종') / 6가 3차·추가 사이 6개월 간격·폐렴구균 따라잡기 횟수는 지침에 없어 쓰지 않음(검토 18)
  / / B형 간염 출생 24시간 안, 늦어도 7일, 7일 뒤 안 함 / 6가 2·4·6개월 + 18개월(최대 59개월 29일) /
  로타 2·4개월(최대 7개월 29일) / 폐렴구균 20가 2·4·12개월(0~59개월) / MMR(SRP) 12개월 + 18개월 / DPT 4세(최대 6세 11개월 29일) /
  A형 간염 18개월 / 수두 1세 — 어린이집, 주 재고에 따라, 기본 일정 아님 / 독감 6~59개월(처음이면 4주 간격 2번, 그 뒤 매년) /
  코로나 6~59개월(처음이면 4주 간격 2번, 그 뒤 매년) / 사람유두종 초등 5학년 또는 학교 안 다니는 11세 1번.
- CSG 인포그래픽(pronamsalud.csg.gob.mx, '접종 일반 지침 2026'): 같은 나이 + SRP 6세는 2017~2021년에 첫 접종한 아이만, 2026년까지 마무리.
- 복권 규정 Reglamento Melate-Revancha-Revanchita (국가 복권청 Lotería Nacional, DOF 4/08/2023, 최종 개정 19/02/2025):
  제5조 1~56 중 6~10개(7→7, 8→28, 9→84, 10→210 조합), 제10조 6개 + 보너스 1개, 레반차·레반치따 따로 6개 추첨,
  제13조 멜라테 9등급, 제16조 레반차 5등급(6·5·4·3·2), 제18조 레반치따 1등급(6), 제23조 지급 때 세금 원천징수, 제26조 60일.
- 소득세법(LISR) 제138조: 상금 1%(주 세금 없거나 6% 이하), 주 세금 6% 넘으면 21%, '공제 없이', 원천징수, 제90조 둘째 단락대로 신고하면 확정 납부.
  제90조 둘째 단락: 빌린 돈·기부·상금 합계 $600,000 넘으면 연간 신고서에 알림. (diputados.gob.mx LISR.pdf, 최종 개정 DOF 13/11/2026)
- 생명의 전화(Línea de la Vida) 800 911 2000 — 국립유전체의학연구소(inmegen.gob.mx) 안내 그림, 정신건강·중독 위원회 쪽으로 연결.
- WHO 아동 성장 기준 표(tab_wfa_*_p_0_5, tab_lhfa_*_p_0_2 / 2_5, L·M·S + 백분위) — 파일: build/pages/data_who_growth_0_5.json (쪽의 월별 표·검사용)
  계산용 날짜별 L·M·S: build/pages/data_who_growth_days.json (npm who-growth-standards 1.0.1 의 WHO 날짜별 표, 0~91일 매일 + 7일마다, 길이 ≤730일·키 ≥731일)
  (npm 'who-growth' 1.7.0 에 들어 있는 WHO 원본 엑셀에서 뽑음, npm 'who-growth-standards' 1.0.1 의 날짜별 표와 대조해 반올림 범위 안에서 같음,
  cdn.who.int 간이 표 PDF 의 3·15·50·85·97 백분위와 대조 → 테스트 /tmp/mxc3/test_calc.js).
- NOM-031-SSA2-1999 (DOF 9/02/2001, 시행 10/02/2001, 경제부 PLATIICA '현행'): 9.4.2 체중/나이·키/나이·체중/키, 9.5.2 '세계보건기구가 제안한 표',
  3.18 체중/나이 −1~−1.99 가벼운, −2~−2.99 중간, −3 이하 심한 영양실조. 9.2.5 수첩에 출생·2·4·6개월·1·2·4세 체중·키 기록.
- 국가 건강 수첩 0~9세(2022 인쇄, issemym.gob.mx): 체중·키 표 아래 'Fuente: Organización Mundial de la Salud, 2006'.
- IMSS GPC IMSS-029-08 (5세 미만 건강 관리, 2015-12-02): Z 점수 이름표(체중/나이 +1~+1.99 과체중, +2~+3 비만 … 키/나이 −1~−1.99 약간 작음, −2 이하 작음).
python3 build/pages/mx_common3.py"""
import datetime as DT
import json, math, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import mx_common1 as m1  # 틀·build()·표·출처 칸
import mx_common2 as m2  # 입력 읽기(COMMON2)·EXTRA_CSS·G()·M()

REPO, SITE = m1.REPO, m1.SITE
REV = '25/12/2026'
table, faq_block, src_block = m1.table, m1.faq_block, m1.src_block
G, M = m2.G, m2.M
COMMON3 = m2.COMMON2
m1.COMMON_JS = COMMON3
TMP = '/tmp/mxc3'
TODAY = DT.date(2026, 12, 25)

CSS3 = m2.EXTRA_CSS + ('<style>.mxc-st{font-size:12.5px;font-weight:600;padding:2px 8px;border-radius:999px;white-space:nowrap}'
                       '.mxc-st.ok{background:#E0E7FF;color:#3730A3}.mxc-st.nx{background:#EDE9FE;color:#5B21B6}.mxc-st.late{background:#FCE7F3;color:#9D174D}.mxc-st.no{background:#F1F2FA;color:#5B6B82}.mxc-st.pd{background:#F5F6FE;color:#4338CA}'
                       '.mxc-vl{list-style:none;padding:0;margin:10px 0;display:grid;gap:6px}.mxc-vl li{display:grid;grid-template-columns:auto minmax(0,1fr) auto;gap:4px 10px;align-items:center;padding:8px 10px;border-radius:10px;background:#F7F8FE;font-size:14px}'
                       '.mxc-vl li.on{background:#EDEBFE}.mxc-vl li input{width:18px;height:18px;margin:0}.mxc-vl li div{min-width:0;overflow-wrap:anywhere}.mxc-vl li small{display:block;color:#5B6B82;font-size:12.5px;font-weight:400}'
                       '.mxc-vl li .d{text-align:right;font-weight:500}.mxc-vl h4{margin:12px 0 2px;font-size:14px;font-weight:600;color:#3F3D9E}'
                       '.mxc-gb{position:relative;height:16px;border-radius:8px;margin:14px 0 4px;background:linear-gradient(90deg,#F4C6DA 0 3%,#DDD6FE 3% 15%,#C7D2FE 15% 85%,#DDD6FE 85% 97%,#F4C6DA 97%)}'
                       '.mxc-gb i{position:absolute;top:-5px;width:4px;height:26px;border-radius:2px;background:#312E81;transform:translateX(-2px)}'
                       '.mxc-gl{position:relative;height:16px;font-size:11.5px;color:#5B6B82}.mxc-gl span{position:absolute;top:0;transform:translateX(-50%);white-space:nowrap}.mxc-gl span:first-child{transform:none;left:0!important}.mxc-gl span:last-child{transform:none;left:auto!important;right:0}'
                       '@media(max-width:420px){.mxc-vl li{grid-template-columns:auto minmax(0,1fr)}.mxc-vl li .d{grid-column:2;text-align:left}}</style>')


def add_months(d, n):
    y, m = divmod(d.month - 1 + n, 12)
    y += d.year
    m += 1
    last = [31, 29 if (y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)) else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31][m - 1]
    return DT.date(y, m, min(d.day, last))


def dmy(d):
    return d.strftime('%d/%m/%Y')


assert add_months(DT.date(2025, 12, 31), 2) == DT.date(2026, 2, 28) and add_months(DT.date(2024, 1, 31), 1) == DT.date(2024, 2, 29)
assert add_months(DT.date(2026, 3, 15), 18) == DT.date(2027, 9, 15)

PAGES = []

# ══════════════════════════════════════════════ 7) Fahrenheit a Celsius ══════════════════════════════════════════════
f2c = lambda f: (f - 32) / 1.8
c2f = lambda c: c * 1.8 + 32
assert f2c(212) == 100 and f2c(32) == 0 and abs(f2c(-40) + 40) < 1e-12 and abs(c2f(37) - 98.6) < 1e-9 and abs(f2c(350) - 176.6667) < 1e-4
FEV = {'rect': 38.0, 'axi': 37.5, 'oido': 38.2, 'boca': 38.0}
oven_rows = []
for f in (250, 300, 325, 350, 375, 400, 425, 450, 475, 500):
    c = f2c(f)
    oven_rows.append([f'{f} °F', f'{G(c, 1)} °C', f'{int(round(c / 10) * 10)} °C'])
clima_rows = [[f'{f} °F', f'{G(f2c(f), 1)} °C'] for f in (0, 20, 32, 41, 50, 59, 68, 77, 86, 95, 100, 104, 110, 115, 120)]
temp_rows = [[f'{G(f, 1)} °F', f'{G(f2c(f), 1)} °C'] for f in (96.8, 97.7, 98.6, 99.5, 100.4, 101.3, 102.2, 103.1, 104)]
assert abs(f2c(100.4) - 38) < 1e-9 and abs(f2c(99.5) - 37.5) < 1e-9 and abs(f2c(102.2) - 39) < 1e-9

R7_FAQ = [
    ("¿Cuánto es 100 °F en grados centígrados?",
     f"{G(f2c(100), 2)} °C. Restas 32 a los 100 grados Fahrenheit (quedan 68) y divides entre 1.8. Si el pronóstico de Laredo, Texas, dice 100 °F, allá van a estar casi a 38 °C."),
    ("¿A cuántos grados Fahrenheit ya es fiebre?",
     f"Depende de dónde midas. La guía del IMSS para niños de 3 meses a 5 años marca fiebre arriba de 37.5 °C en la axila ({G(c2f(37.5), 1)} °F), arriba de 38 °C en el recto ({G(c2f(38), 1)} °F) y arriba de 38.2 °C en el oído ({G(c2f(38.2), 2)} °F). Para un adulto, el IMSS pide ir a la Unidad de Medicina Familiar con fiebre mayor a 38 grados."),
    ("¿Qué temperatura es 350 °F en el horno?",
     f"{G(f2c(350), 1)} °C. Si tu estufa tiene perilla de 10 en 10, usa 180 °C, que es la marca más cercana. Es la temperatura que más piden las recetas de pasteles y galletas de Estados Unidos."),
    ("¿Hay una forma rápida de convertir de cabeza?",
     "Para el clima, resta 30 y divide entre 2: 86 °F dan unos 28 °C (el valor exacto es 30 °C). Sirve para darte idea; para la temperatura de un bebé o de una receta usa la fórmula exacta, porque el atajo se equivoca más entre más te alejas de 50 °F."),
    ("¿Qué hago si el termómetro que compré marca en Fahrenheit?",
     "Algunos termómetros digitales permiten cambiar la escala; revisa el instructivo. Si no se puede, escribe aquí lo que marca y elige dónde mediste (axila, boca, oído o recto) para ver los grados Celsius y si ya cuenta como fiebre."),
    ("¿En qué temperatura coinciden las dos escalas?",
     "En −40: −40 °F son exactamente −40 °C. Fuera de ahí nunca coinciden, y entre más calor hace, más grande es el número en Fahrenheit."),
    ("¿Por qué en México se usan grados Celsius?",
     "Porque la NOM-008-SE-2021, la norma del sistema general de unidades de medida, incluye el grado Celsius entre las unidades oficiales; el Fahrenheit no aparece en ella. Por eso en México la temperatura oficial se expresa en °C."),
]

R7_FORM = CSS3 + '''<form class="card" id="form" onsubmit="return false"><h2>Tus datos</h2>
<label class="f"><span>Para qué la necesitas</span><select id="ctx"><option value="clima">Clima de Estados Unidos</option><option value="fiebre">Temperatura del cuerpo (fiebre)</option><option value="horno">Horno y recetas</option><option value="libre">Solo convertir</option></select></label>
<label class="f"><span>Convertir</span><select id="dir"><option value="fc">Fahrenheit a Celsius (°F → °C)</option><option value="cf">Celsius a Fahrenheit (°C → °F)</option></select></label>
<label class="f"><span id="lv">Grados Fahrenheit</span><input id="v" inputmode="decimal" value="100"></label>
<div id="b_fev" class="mxc-hide"><div><label class="f"><span>Dónde se midió</span><select id="site"><option value="axi">Axila</option><option value="boca">Boca</option><option value="oido">Oído</option><option value="rect">Recto</option></select></label>
<label class="f"><span>Edad</span><select id="age"><option value="m3">Menos de 3 meses</option><option value="m6">De 3 a 6 meses</option><option value="n5" selected>De 6 meses a 5 años</option><option value="ad">Más de 5 años o adulto</option></select></label></div></div>
<div class="mxc-q" id="qx"><button type="button" data-c="clima" data-v="100">Pronóstico 100 °F</button><button type="button" data-c="fiebre" data-v="101.3">Termómetro 101.3 °F</button><button type="button" data-c="horno" data-v="350">Horno 350 °F</button><button type="button" data-c="clima" data-v="32">32 °F</button><button type="button" data-c="libre" data-v="-40">−40</button></div>
<small style="display:block;color:var(--muted);font-size:12.5px">Decimales con punto o con coma (98.6 o 98,6). Fórmula exacta: °C = (°F − 32) ÷ 1.8.</small></form>'''

R7_JS = r"""
const FEV={rect:38,axi:37.5,oido:38.2,boca:38},SITE={rect:'en el recto',axi:'en la axila',oido:'en el oído',boca:'en la boca'};
function conv(v,dir){return dir==='fc'?(v-32)/1.8:v*1.8+32}
function fever(c,site,age){const thr=FEV[site]??38,isF=c>thr;let alert=null;
 if(age==='m3'&&c>38)alert='alto';else if(age==='m6'&&c>39)alert='alto';
 return {thr,isF,alert,gpc:age!=='ad'&&site!=='boca'}}
function model(o){if(!Number.isFinite(o.v))return {err:'falta'};const r=conv(o.v,o.dir),c=o.dir==='fc'?r:o.v,f=o.dir==='fc'?o.v:r;
 if(c<-273.15)return {err:'cero'};const out={r,c,f,k:c+273.15};
 if(o.ctx==='fiebre'){if(c<30||c>45)return Object.assign(out,{err:'cuerpo'});out.fev=fever(c,o.site,o.age)}
 if(o.ctx==='horno'){out.perilla=Math.round(c/10)*10}
 return out}
if(typeof window==='undefined'){module.exports={model,conv,fever,pnum};return}
function calc(){const ctx=$('ctx').value,dir=$('dir').value;$('b_fev').classList.toggle('mxc-hide',ctx!=='fiebre');$('lv').textContent=dir==='fc'?'Grados Fahrenheit':'Grados Celsius';
 const o={v:num('v'),dir,ctx,site:$('site').value,age:$('age').value},r=model(o);
 if(r.err==='falta')return note('Escribe la temperatura. Puedes usar punto o coma decimal.');
 if(r.err==='cero')return note('Esa temperatura está por debajo del cero absoluto (−273.15 °C), así que no existe. Revisa el signo.');
 const fu=dir==='fc'?'°F':'°C',tu=dir==='fc'?'°C':'°F';
 let h=big(G(o.v,2)+' '+fu+' son',G(r.r,2)+' '+tu,dir==='fc'?'('+G(o.v,2)+' − 32) ÷ 1.8':G(o.v,2)+' × 1.8 + 32');
 h+='<p class="mxc-op">'+(dir==='fc'?'('+G(o.v,4)+' − 32) ÷ 1.8 = '+G(o.v-32,4)+' ÷ 1.8 = <b>'+G(r.r,4)+' °C</b>':G(o.v,4)+' × 1.8 + 32 = '+G(o.v*1.8,4)+' + 32 = <b>'+G(r.r,4)+' °F</b>')+'</p>';
 if(r.err==='cuerpo')return h+note('Para el cuerpo humano ese valor no es posible: revisa si el termómetro está en °F o °C, o vuelve a medir.');
 if(ctx==='fiebre'){const fv=r.fev;
  h+=kv([['Temperatura',G(r.c,1)+' °C · '+G(r.f,1)+' °F','t'],['Fiebre '+SITE[o.site]+' a partir de','más de '+G(fv.thr,1)+' °C ('+G(fv.thr*1.8+32,1)+' °F)'],['Resultado',fv.isF?'Es fiebre':'No llega al límite de fiebre','t']]);
  if(fv.alert)h+=note('<b>Atención:</b> en un bebé '+(o.age==='m3'?'de menos de 3 meses una temperatura mayor de 38 °C':'de 3 a 6 meses una temperatura mayor de 39 °C')+' es un dato de riesgo alto en la guía del IMSS. Llévalo a valorar con un médico de inmediato.');
  else if(fv.isF)h+=note(o.age==='ad'?'El IMSS recomienda acudir a tu Unidad de Medicina Familiar con fiebre mayor a 38 grados y no automedicarte.':'En la guía del IMSS, la fiebre de 5 días o más es riesgo intermedio. Si además no responde, se ve muy enfermo, tiene la mollera abombada, rigidez de cuello o respira muy rápido, son datos de riesgo alto: llévalo a valorar con un médico de inmediato.');
  if(o.age==='ad')h+=note('Los límites por sitio de medición son de la guía del IMSS para niñas y niños de 3 meses a 5 años; para adultos el IMSS menciona fiebre mayor a 38 grados.');
  if(o.site==='boca')h+=note('La guía del IMSS no da un límite para la boca; usamos 38 °C, la cifra que el IMSS menciona para acudir a consulta.');
  return h+note('<b>Información general, no es un diagnóstico.</b> No sustituye la valoración de tu médico; ante cualquier duda acude a tu Unidad de Medicina Familiar o a tu centro de salud.')}
 if(ctx==='horno'){h+=kv([['En la perilla de tu estufa','≈ '+r.perilla+' °C','t'],['Exacto',G(r.c,1)+' °C · '+G(r.f,0)+' °F']]);
  h+='<table class="mxc-tb">'+[325,350,375,400,425].map(x=>'<tr><td>'+x+' °F</td><td>'+G((x-32)/1.8,1)+' °C</td></tr>').join('')+'</table>';return h}
 h+=kv([['Kelvin',G(r.k,2)+' K'],['Celsius',G(r.c,2)+' °C'],['Fahrenheit',G(r.f,2)+' °F']]);
 if(ctx==='clima')h+='<table class="mxc-tb">'+[32,50,68,77,86,95,104,113].map(x=>'<tr><td>'+x+' °F</td><td>'+G((x-32)/1.8,1)+' °C</td></tr>').join('')+'</table>';
 return h}
const run=()=>{try{$('out').innerHTML=calc()}catch(err){console.error(err)}};
$('qx').addEventListener('click',e=>{const t=e.target.closest('button');if(!t)return;$('ctx').value=t.dataset.c;$('dir').value='fc';$('v').value=t.dataset.v;run()});
$('form').addEventListener('input',run);$('form').addEventListener('change',run);run();"""

R7_ART = f'''<p><b>En corto:</b> para pasar de Fahrenheit a Celsius resta 32 y divide entre 1.8: °C = (°F − 32) ÷ 1.8. Para el camino contrario multiplica por 1.8 y suma 32. Así, 100 °F son {G(f2c(100), 1)} °C, 350 °F del horno son {G(f2c(350), 1)} °C y los 98.6 °F de un termómetro estadounidense son 37 °C.</p>
<h2 id="formula">La fórmula exacta y de dónde sale</h2>
<p>En la escala Fahrenheit el agua se congela a 32 grados y hierve a 212; en la Celsius, a 0 y a 100. Entre esos dos puntos hay 180 divisiones en una y 100 en la otra, así que cada grado Celsius equivale a 1.8 grados Fahrenheit. El instituto de metrología de Estados Unidos (NIST) publica estas ecuaciones como exactas en el apéndice C de su Handbook 44:</p>
<ul><li><b>°F a °C:</b> (°F − 32) ÷ 1.8</li><li><b>°C a °F:</b> °C × 1.8 + 32</li><li><b>°C a kelvin:</b> °C + 273.15</li></ul>
<p>Dividir entre 1.8 es lo mismo que multiplicar por 5/9. Si haces la cuenta en el celular, resta primero los 32: si divides antes, el resultado sale mal.</p>
<h2 id="clima">Clima de Estados Unidos en grados centígrados</h2>
<p>Los pronósticos de Texas, Arizona, California o Chicago vienen en Fahrenheit. Antes de cruzar la frontera o de llamar a la familia, conviene traducirlos:</p>
{table(['Pronóstico', 'En °C'], clima_rows)}
<p>32 °F es el punto de congelación del agua: si el pronóstico de Chicago dice 20 °F, allá estarán bajo cero. Y 104 °F ya son 40 °C. El atajo «resta 30 y divide entre 2» da una idea, pero a 104 °F te diría 37 °C en lugar de 40.</p>
<h2 id="fiebre">Temperatura del cuerpo y fiebre</h2>
<p>Los termómetros que llegan de Estados Unidos o las apps de allá marcan Fahrenheit. La Guía de Práctica Clínica del IMSS sobre fiebre en niños de 3 meses a 5 años (IMSS-350-13) define la fiebre según dónde se mide:</p>
{table(['Dónde se mide', 'Fiebre si pasa de', 'En Fahrenheit'], [['Recto', '38 °C', f'{G(c2f(38), 1)} °F'], ['Axila', '37.5 °C', f'{G(c2f(37.5), 1)} °F'], ['Oído (timpánica)', '38.2 °C', f'{G(c2f(38.2), 2)} °F']])}
<p>La misma guía trae una tabla de temperatura normal que cambia con la edad: 37.5 °C a los 3 y 6 meses, 37.7 °C al año, 37.2 °C a los 3 años, 37 °C a los 5, 36.8 °C a los 7, 36.7 °C a los 9 y 11, y 36.6 °C a los 13 años. Por eso un bebé puede estar un poco más caliente que un adulto sin tener fiebre.</p>
<h3>Cuándo buscar atención</h3>
<ul><li><b>Menos de 3 meses:</b> una temperatura mayor de 38 °C ({G(c2f(38), 1)} °F) es un dato de riesgo alto en la guía del IMSS.</li>
<li><b>De 3 a 6 meses:</b> mayor de 39 °C ({G(c2f(39), 1)} °F) también es riesgo alto.</li>
<li><b>Fiebre de 5 días o más</b> entra en riesgo intermedio y amerita revisión.</li>
<li><b>Adultos:</b> en su aviso de temporada de frío (boletín 606/2026), el IMSS pide acudir a la Unidad de Medicina Familiar con fiebre mayor a 38 grados, tos o dolor de garganta, y no automedicarse.</li></ul>
<p>Estos son los grados del termómetro de casa que más se buscan, ya convertidos:</p>
{table(['Termómetro', 'En °C'], temp_rows)}
<p>Si tu hijo además se ve muy enfermo, no responde, tiene la mollera abombada o rigidez de cuello, la guía del IMSS lo pone en riesgo alto sin importar el número: llévalo a valorar de inmediato. Para saber si su peso va de acuerdo con su edad está <a href="/mx/embarazo/peso-y-talla-bebe.html">peso y talla del bebé</a>.</p>
<h2 id="horno">Horno y recetas en °F</h2>
<p>Las recetas de Estados Unidos y los videos de cocina estadounidenses dan la temperatura del horno en Fahrenheit. Si la perilla de tu estufa marca Celsius de 10 en 10 grados, la columna de la derecha es la marca más cercana:</p>
{table(['La receta dice', 'Exacto', 'En la perilla'], oven_rows)}
<p>Si la receta trae tazas, onzas o libras, conviértelas con <a href="/mx/unidades/pies-a-metros.html">pies a metros, libras a kilos y tazas</a>. Para dividir una receta entre más o menos personas usa la <a href="/mx/matematicas/regla-de-tres.html">regla de tres</a>.</p>
<h2 id="kelvin">Kelvin y la norma mexicana</h2>
<p>La NOM-008-SE-2021, que fija el Sistema General de Unidades de Medida, pone a la temperatura Celsius en su tabla 5 de unidades derivadas con nombre especial: el grado Celsius, símbolo °C, que se expresa en kelvin. El Fahrenheit no aparece en la norma. Para convertir a kelvin suma 273.15: 25 °C son 298.15 K. Una diferencia de temperatura vale lo mismo en °C y en K, pero no en °F: subir 10 °C es subir 18 °F.</p>
{faq_block(R7_FAQ)}
{src_block([
    ('NIST Handbook 44 (2024), apéndice C: ecuaciones de temperatura', 'https://www.nist.gov/document/nist-hb-44-2024-appendix-c-general-tables-units-measurement', '(°F − 32) ÷ 1.8, °C × 1.8 + 32, °C + 273.15, marcadas como exactas. Consultado el ' + REV),
    ('IMSS — GPC IMSS-350-13, fiebre sin signos de focalización en niños de 3 meses a 5 años (27/06/2013)', 'https://imss.gob.mx/sites/all/statics/guiasclinicas/350GER.pdf', 'Fiebre: recto > 38 °C, axila > 37.5 °C, oído > 38.2 °C; riesgo alto en < 3 meses > 38 °C y de 3 a 6 meses > 39 °C; cuadro 1 de temperatura normal por edad. Consultado el ' + REV),
    ('IMSS — Boletín 606/2026 (28/11/2026), recomendaciones de temporada de frío', 'https://www.imss.gob.mx/node/113009', 'Acudir a la UMF con fiebre mayor a 38 grados; no automedicarse. Consultado el ' + REV),
    ('NOM-008-SE-2021, Sistema general de unidades de medida (DOF 29/12/2023)', 'https://sidof.segob.gob.mx/notas/docFuente/5713228', 'Tabla 5: temperatura Celsius, grado Celsius, °C, expresado en K. Consultado el ' + REV),
], f'Revisado el {REV}. La parte de fiebre es información general, no es un diagnóstico y no sustituye la valoración de un médico; consulta a tu Unidad de Medicina Familiar o a tu centro de salud.')}'''

PAGES.append(dict(
    path='/mx/unidades/fahrenheit-a-celsius.html', cat_name='Unidades y medidas', cat_url='/mx/categoria/unidades-y-medidas.html', appcat='UtilitiesApplication',
    title='Fahrenheit a Celsius: clima de EE. UU., fiebre y horno',
    desc='Convierte grados Fahrenheit a Celsius y al revés con la fórmula exacta: pronóstico de Estados Unidos, temperatura del termómetro y fiebre según la guía del IMSS, y temperaturas del horno de recetas.',
    h1='Fahrenheit a <b>Celsius</b>', h1_txt='Fahrenheit a Celsius', flag='°F → °C',
    badge='FÓRMULA EXACTA · FIEBRE SEGÚN EL IMSS · HORNO',
    sub='Escribe los grados que traes, elige si es el clima, un termómetro o una receta, y ve el resultado en °C con la operación.',
    form=R7_FORM, js=R7_JS, art=R7_ART, faq=R7_FAQ, must='id="site"',
    foot=f'Ecuaciones exactas del NIST; límites de fiebre de la guía IMSS-350-13. Revisado el {REV}.'))

# ══════════════════════════════════════════════ 8) Esquema de vacunación ══════════════════════════════════════════════
# (id, vacuna, dosis, meses desde el nacimiento, días extra, edad máxima (meses, días) o None, grupo)
VAC = [
    ('bcg', 'BCG (tuberculosis)', 'Dosis única', 0, 0, (60, -1), 'Al nacer'),
    ('hb0', 'Hepatitis B', 'Dosis al nacer', 0, 0, (0, 7), 'Al nacer'),
    ('hx1', 'Hexavalente', '1.ª dosis', 2, 0, (59, 29), '2 meses'),
    ('ro1', 'Rotavirus', '1.ª dosis', 2, 0, (7, 29), '2 meses'),
    ('ne1', 'Neumococo conjugada 20 valente', '1.ª dosis', 2, 0, (59, 29), '2 meses'),
    ('hx2', 'Hexavalente', '2.ª dosis', 4, 0, (59, 29), '4 meses'),
    ('ro2', 'Rotavirus', '2.ª dosis', 4, 0, (7, 29), '4 meses'),
    ('ne2', 'Neumococo conjugada 20 valente', '2.ª dosis', 4, 0, (59, 29), '4 meses'),
    ('hx3', 'Hexavalente', '3.ª dosis', 6, 0, (59, 29), '6 meses'),
    ('srp1', 'SRP (sarampión, rubéola y paperas)', '1.ª dosis', 12, 0, (119, 29), '12 meses'),
    ('ne3', 'Neumococo conjugada 20 valente', '3.ª dosis', 12, 0, (59, 29), '12 meses'),
    ('hx4', 'Hexavalente', 'Refuerzo', 18, 0, (59, 29), '18 meses'),
    ('srp2', 'SRP (sarampión, rubéola y paperas)', '2.ª dosis (refuerzo)', 18, 0, (119, 29), '18 meses'),
    ('hpa', 'Hepatitis A', 'Dosis única', 18, 0, None, '18 meses'),
    ('dpt', 'DPT (difteria, tosferina y tétanos)', 'Dosis a los 4 años', 48, 0, (83, 29), '4 años'),
    ('vph', 'VPH (virus del papiloma humano)', 'Dosis única', 132, 0, None, '5.º de primaria u 11 años'),
]


def vac_dates(b):
    rows = []
    for vid, n, d, mo, ex, mx, g in VAC:
        dt = add_months(b, mo) + DT.timedelta(ex)
        lim = None
        if mx:
            lim = add_months(b, mx[0]) + DT.timedelta(mx[1])
        rows.append((vid, n, d, dt, lim, g))
    return rows


B0 = DT.date(2026, 3, 15)
EX = {r[0]: r for r in vac_dates(B0)}
assert EX['hx1'][3] == DT.date(2026, 5, 15) and EX['hx3'][3] == DT.date(2026, 9, 15) and EX['srp1'][3] == DT.date(2027, 3, 15)
assert EX['hx4'][3] == DT.date(2027, 9, 15) and EX['dpt'][3] == DT.date(2030, 3, 15) and EX['ro2'][4] == DT.date(2026, 11, 13)
assert EX['hb0'][4] == DT.date(2026, 3, 22) and EX['bcg'][4] == DT.date(2031, 3, 14) and EX['vph'][3] == DT.date(2037, 3, 15)
ex_rows = [[r[5], f'{r[1]} — {r[2]}', dmy(r[3])] for r in vac_dates(B0) if r[0] != 'vph']
NEXT0 = next(r for r in vac_dates(B0) if r[3] >= TODAY)
assert NEXT0[0] == 'srp1'

R8_FAQ = [
    ("¿Qué vacunas le tocan a mi bebé a los 2 meses?",
     "Tres: la primera dosis de hexavalente (protege contra difteria, tosferina, tétanos, poliomielitis, hepatitis B y Haemophilus influenzae tipo b), la primera de rotavirus y la primera de neumococo conjugada 20 valente. La de rotavirus se da por la boca; las otras dos son inyectadas."),
    ("¿Qué pasa si se le atrasó una vacuna?",
     "En la mayoría se completa el esquema aunque haya pasado la fecha, respetando los intervalos mínimos: 4 semanas entre las tres primeras dosis de hexavalente (6 semanas si la tercera se aplica después del año) y, en el neumococo, 4 semanas antes del año y 8 semanas después. La excepción es el rotavirus, que ya no se pone después de los 7 meses 29 días, y la hepatitis B del nacimiento, que no se aplica después de los 7 días de vida. Lleva la cartilla a tu centro de salud para que te digan cómo ponerte al día."),
    ("¿Hasta qué edad se puede poner la hexavalente?",
     "Según el protocolo nacional, la edad máxima de aplicación es 59 meses 29 días, o sea antes de cumplir 5 años. A los 4 años se aplica además la DPT, que se puede poner hasta los 6 años 11 meses 29 días."),
    ("¿Ya se pone la vacuna de varicela en el esquema básico?",
     "No. El protocolo nacional la marca para niñas y niños de 1 año que van a guardería o a un centro de cuidado infantil, sujeta a la disponibilidad de cada estado, y aclara que no forma parte del esquema básico. La hepatitis A, en cambio, sí aparece a los 18 meses."),
    ("¿Le toca refuerzo de SRP a los 6 años?",
     "Con el esquema actual las dos dosis de SRP son a los 12 y a los 18 meses. El refuerzo a los 6 años se quedó para quienes recibieron su primera dosis entre 2017 y 2021, y la infografía de los Lineamientos Generales 2026 indica que esas generaciones concluyen en 2026. Si tu hijo recibió su primera SRP en esos años, revisa su cartilla y pregunta en tu centro de salud."),
    ("¿Cada cuándo se pone la vacuna de influenza a un bebé?",
     "Desde los 6 meses. Si nunca la ha recibido se ponen dos dosis con 4 semanas de diferencia y después una cada año, hasta los 59 meses. Se aplica en la campaña invernal, que el IMSS menciona cada año junto con la de COVID-19 y neumococo."),
    ("¿Dónde vacunan gratis a mi bebé?",
     "En las unidades del Sistema Público de Salud, como tu centro de salud o tu Unidad de Medicina Familiar del IMSS: el IMSS recuerda que las vacunas del Programa de Vacunación Universal son gratuitas ahí. Lleva la Cartilla Nacional de Salud para que anoten cada dosis."),
]

R8_FORM = CSS3 + '''<form class="card" id="form" onsubmit="return false"><h2>Datos del bebé</h2>
<label class="f"><span>Fecha de nacimiento</span><input id="nac" type="date"></label>
<label class="f"><span>Mostrar estado al día</span><input id="hoy" type="date"><small>Déjalo en hoy; cámbialo si quieres ver qué le tocará más adelante.</small></label>
<label class="mxc-ck"><input type="checkbox" id="guard"> Va a guardería o a un centro de cuidado infantil</label>
<small style="display:block;color:var(--muted);font-size:12.5px">En la lista de resultados marca las vacunas que ya tiene en su cartilla.</small></form>'''

R8_JS = r"""
const VAC=[['bcg','BCG (tuberculosis)','Dosis única',0,0,[60,-1],'Al nacer','Peso de 2,000 g o más. Si no la recibió en su primer año, se puede aplicar antes de cumplir 5 años.'],
 ['hb0','Hepatitis B','Dosis al nacer',0,0,[0,7],'Al nacer','En las primeras 24 horas; a más tardar a los 7 días de vida.'],
 ['hx1','Hexavalente','1.ª dosis',2,0,[59,29],'2 meses','Difteria, tosferina, tétanos, polio, hepatitis B y Hib.'],
 ['ro1','Rotavirus','1.ª dosis',2,0,[7,29],'2 meses','Por la boca. Desde las 6 semanas de vida.'],
 ['ne1','Neumococo 20 valente','1.ª dosis',2,0,[59,29],'2 meses',''],
 ['hx2','Hexavalente','2.ª dosis',4,0,[59,29],'4 meses','Mínimo 4 semanas después de la 1.ª.'],
 ['ro2','Rotavirus','2.ª dosis',4,0,[7,29],'4 meses','No se aplica después de los 7 meses 29 días.'],
 ['ne2','Neumococo 20 valente','2.ª dosis',4,0,[59,29],'4 meses',''],
 ['hx3','Hexavalente','3.ª dosis',6,0,[59,29],'6 meses','Mínimo 4 semanas después de la 2.ª (6 semanas si se aplica después del año).'],
 ['srp1','SRP (sarampión, rubéola y paperas)','1.ª dosis',12,0,[119,29],'12 meses',''],
 ['ne3','Neumococo 20 valente','3.ª dosis',12,0,[59,29],'12 meses','Después del año, mínimo 8 semanas entre dosis.'],
 ['var','Varicela','Dosis única',12,0,null,'12 meses','Solo para quien va a guardería, según disponibilidad del estado. No es parte del esquema básico.','g'],
 ['hx4','Hexavalente','Refuerzo',18,0,[59,29],'18 meses','Se puede aplicar hasta los 59 meses 29 días.'],
 ['srp2','SRP (sarampión, rubéola y paperas)','2.ª dosis (refuerzo)',18,0,[119,29],'18 meses',''],
 ['hpa','Hepatitis A','Dosis única',18,0,null,'18 meses',''],
 ['dpt','DPT (difteria, tosferina y tétanos)','Dosis a los 4 años',48,0,[83,29],'4 años','Se puede aplicar hasta los 6 años 11 meses 29 días.'],
 ['vph','VPH (virus del papiloma humano)','Dosis única',132,0,null,'5.º de primaria u 11 años','Se aplica en la escuela en 5.º de primaria; a los 11 años si no va a la escuela.']];
const DAY=864e5;
function addM(t,n){const d=new Date(t),y=d.getUTCFullYear(),m=d.getUTCMonth()+n,dd=d.getUTCDate();const last=new Date(Date.UTC(y,m+1,0)).getUTCDate();return Date.UTC(y,m,Math.min(dd,last))}
function model(o){const rows=[];let next=null;
 for(const v of VAC){if(v[8]==='g'&&!o.guard)continue;const date=addM(o.nac,v[3])+v[4]*DAY,lim=v[5]?addM(o.nac,v[5][0])+v[5][1]*DAY:null;
  let st;if(o.done&&o.done.has(v[0]))st='ok';else if(lim!==null&&o.hoy>lim)st='no';else if(date<=o.hoy)st='late';else st='pd';
  const r={id:v[0],n:v[1],d:v[2],g:v[6],tip:v[7],date,lim,st};rows.push(r)}
 const pend=rows.filter(r=>r.st==='pd').sort((a,b)=>a.date-b.date);if(pend.length){const t=pend[0].date;pend.filter(r=>r.date===t).forEach(r=>r.st='nx');next=t}
 return {rows,next,late:rows.filter(r=>r.st==='late'),ageD:Math.round((o.hoy-o.nac)/DAY)}}
if(typeof window==='undefined'){module.exports={model,addM};return}
const D=t=>{const d=new Date(t);return String(d.getUTCDate()).padStart(2,'0')+'/'+String(d.getUTCMonth()+1).padStart(2,'0')+'/'+d.getUTCFullYear()};
const P=s=>{const m=/^(\d{4})-(\d{2})-(\d{2})$/.exec(s||'');return m?Date.UTC(+m[1],m[2]-1,+m[3]):NaN};
const iso=t=>new Date(t).toISOString().slice(0,10);
function today(){const d=new Date();return Date.UTC(d.getFullYear(),d.getMonth(),d.getDate())}
if(!$('hoy').value)$('hoy').value=iso(today());if(!$('nac').value)$('nac').value=iso(addM(today(),-9));
const DONE=new Set();const ST={ok:'Aplicada',nx:'Siguiente',late:'Ya le toca',no:'Pasó la edad',pd:'Pendiente'};
function edad(d){if(d<31)return d+(d===1?' día':' días');const m=Math.floor(d/30.4375);if(m<24)return m+(m===1?' mes':' meses');const y=Math.floor(m/12),r=m%12;return y+' años'+(r?' y '+r+(r===1?' mes':' meses'):'')}
function calc(){const nac=P($('nac').value),hoy=P($('hoy').value);
 if(!isFinite(nac)||!isFinite(hoy))return note('Escribe la fecha de nacimiento.');
 if(nac>hoy)return note('La fecha de nacimiento es posterior al día que elegiste. Revísala.');
 if(hoy-nac>12*366*DAY)return note('Esta lista es para niñas y niños de hasta 11 años. Para adolescentes y adultos pregunta en tu unidad de salud.');
 const r=model({nac,hoy,guard:$('guard').checked,done:DONE});
 let h=big('Edad: '+edad(r.ageD),r.next?D(r.next):'Esquema infantil completo',r.next?'próxima cita de vacunación · '+r.rows.filter(x=>x.st==='nx').map(x=>x.n.split(' (')[0]).join(', '):'según las vacunas que marcaste');
 if(r.late.length)h+=note('<b>'+r.late.length+(r.late.length===1?' vacuna ya le toca':' vacunas ya le tocan')+'</b> y no están marcadas. Si ya las tiene en la cartilla, márcalas; si no, acude a tu centro de salud para ponerlo al día.')+'<div class="mxc-q"><button type="button" data-all="1">Ya tiene todas las de antes de hoy</button></div>';
 let g='';h+='<ul class="mxc-vl">';
 for(const x of r.rows){if(x.g!==g){g=x.g;h+='<h4>'+g+'</h4>'}
  h+='<li class="'+(x.st==='nx'?'on':'')+'"><input type="checkbox" data-id="'+x.id+'"'+(x.st==='ok'?' checked':'')+' aria-label="Ya tiene '+x.n+' '+x.d+'"><div><b>'+x.n+'</b> · '+x.d+(x.tip?'<small>'+x.tip+'</small>':'')+(x.st==='late'&&x.lim?'<small>Se puede aplicar hasta el '+D(x.lim)+'.</small>':'')+'</div><span class="d">'+D(x.date)+' <span class="mxc-st '+x.st+'">'+ST[x.st]+'</span></span></li>'}
 h+='</ul>';
 h+=note('<b>Cada año:</b> influenza desde los 6 meses (2 dosis con 4 semanas de diferencia la primera vez) y COVID-19 de 6 a 59 meses, en la campaña de temporada invernal. Desde el '+D(addM(nac,6))+' ya puede recibirlas.');
 h+=note('Fechas calculadas con el Protocolo Nacional de Vacunación a lo largo de la vida (actualización del 30/07/2026). <b>Esta herramienta no da indicaciones médicas:</b> consulta a tu centro de salud o a tu Unidad de Medicina Familiar y lleva la Cartilla Nacional de Salud de tu bebé; las fechas que valen son las que te den ahí.');
 return h}
const run=()=>{try{$('out').innerHTML=calc()}catch(err){console.error(err)}};
$('out').addEventListener('change',e=>{const t=e.target;if(!t.dataset||!t.dataset.id)return;t.checked?DONE.add(t.dataset.id):DONE.delete(t.dataset.id);run()});
$('out').addEventListener('click',e=>{const b=e.target.closest('button[data-all]');if(!b)return;const hoy=P($('hoy').value);$('out').querySelectorAll('input[data-id]').forEach(i=>{const v=VAC.find(x=>x[0]===i.dataset.id);if(v&&addM(P($('nac').value),v[3])+v[4]*DAY<=hoy)DONE.add(v[0])});run()});
$('form').addEventListener('input',run);$('form').addEventListener('change',run);run();"""

R8_ART = f'''<p><b>En corto:</b> en México el esquema básico del bebé empieza al nacer con BCG y hepatitis B; a los 2 y 4 meses tocan hexavalente, rotavirus y neumococo; a los 6 meses la tercera hexavalente; a los 12 meses SRP y neumococo; a los 18 meses refuerzo de hexavalente, segunda SRP y hepatitis A, y a los 4 años DPT. Pon la fecha de nacimiento y te damos el día de cada una y la que sigue.</p>
<h2 id="esquema">El esquema oficial por edad</h2>
<p>La tabla sale del Protocolo Nacional de Atención Médica «Vacunación a lo largo de la vida» (PRONAM), cuya actualización aprobó el Consejo de Salubridad General el 30 de julio de 2026, y coincide con la infografía de los Lineamientos Generales 2026 del Programa de Vacunación Universal:</p>
{table(['Edad', 'Vacunas', 'Edad máxima'], [
    ['Al nacer', 'BCG (si pesa 2,000 g o más) y hepatitis B', 'BCG: menores de 5 años no vacunados en su primer año; hepatitis B hasta los 7 días'],
    ['2 meses', 'Hexavalente 1.ª, rotavirus 1.ª, neumococo 20 valente 1.ª', 'Rotavirus: 7 meses 29 días'],
    ['4 meses', 'Hexavalente 2.ª, rotavirus 2.ª, neumococo 2.ª', 'Hexavalente: 59 meses 29 días'],
    ['6 meses', 'Hexavalente 3.ª; desde aquí, influenza y COVID-19 en temporada', '—'],
    ['12 meses', 'SRP 1.ª y neumococo 3.ª (varicela solo en guarderías)', 'Neumococo: hasta los 59 meses'],
    ['18 meses', 'Hexavalente refuerzo, SRP 2.ª, hepatitis A', '—'],
    ['4 años', 'DPT', '6 años 11 meses 29 días'],
    ['5.º de primaria u 11 años', 'VPH, una dosis', '—'],
])}
<p>La hexavalente junta en una sola inyección difteria, tosferina, tétanos, poliomielitis, hepatitis B y Haemophilus influenzae tipo b. El neumococo ahora es la vacuna conjugada 20 valente; quien empezó con la de 13 o la de 20 sigue su esquema según los lineamientos vigentes.</p>
<h2 id="ejemplo">Ejemplo: bebé nacido el 15 de marzo de 2026</h2>
<p>Cada edad se cuenta en meses cumplidos desde el día de nacimiento: «2 meses» es el 15 de mayo y «18 meses» el 15 de septiembre del año siguiente. Si el día no existe en ese mes (un bebé del 31 de diciembre a los 2 meses), tomamos el último día del mes.</p>
{table(['Edad', 'Vacuna', 'Fecha'], ex_rows)}
<p>Al {dmy(TODAY)} a ese bebé le toca lo siguiente el {dmy(NEXT0[3])}: SRP y la tercera de neumococo. Su segunda dosis de rotavirus tenía como fecha límite el {dmy(EX['ro2'][4])}.</p>
<h2 id="atraso">Si una vacuna se atrasó</h2>
<ul><li><b>Hexavalente:</b> mínimo 4 semanas entre la 1.ª, la 2.ª y la 3.ª (6 semanas si la 3.ª se aplica después del año); el refuerzo toca a los 18 meses y se puede completar hasta los 59 meses 29 días.</li>
<li><b>Rotavirus:</b> la primera puede ser desde las 6 semanas y la segunda desde las 10; ninguna se aplica después de los 7 meses 29 días.</li>
<li><b>Neumococo:</b> intervalo mínimo de 4 semanas entre dosis antes del año y de 8 semanas después del año; se aplica de 0 a 59 meses 29 días. Si empezó con la de 13 valente, el centro de salud te dice cómo seguir.</li>
<li><b>BCG:</b> si no la recibió en su primer año de vida, se puede aplicar a menores de 5 años.</li>
<li><b>SRP:</b> un niño menor de 10 años sin ninguna dosis recibe 2 con 4 semanas de diferencia; si ya tenía una, solo le falta la otra.</li>
<li><b>Hepatitis B del nacimiento:</b> no se aplica después de los 7 días; la protección sigue con la hexavalente.</li></ul>
<p>En la lista del resultado lo que ya pasó de fecha aparece como «Ya le toca» con su fecha límite, y lo que pasó la edad máxima como «Pasó la edad». En ese caso el personal de salud decide cómo completar la protección.</p>
<h2 id="cada-ano">Influenza y COVID-19 cada temporada</h2>
<p>De los 6 a los 59 meses el protocolo marca influenza y COVID-19: la primera vez, dos dosis separadas por 4 semanas, y después una al año. Se aplican en la campaña invernal, que el IMSS lista entre sus campañas anuales. Por eso no les ponemos una fecha fija en la lista.</p>
<h2 id="varicela">Varicela, hepatitis A y el refuerzo de SRP a los 6 años</h2>
<p>La hepatitis A aparece a los 18 meses. La varicela se aplica al año solo a quienes van a guardería o a un centro de cuidado infantil, según la disponibilidad de cada estado: el protocolo dice que no forma parte del esquema básico. Si marcas la casilla de guardería, la agregamos a la lista.</p>
<p>El refuerzo de SRP a los 6 años era del esquema anterior. La infografía de 2026 indica que solo aplica a quienes recibieron la primera dosis entre 2017 y 2021 y que esas generaciones concluyen en 2026; para un bebé de hoy las dos dosis son a los 12 y 18 meses.</p>
<h2 id="cartilla">La Cartilla Nacional de Salud</h2>
<p>Cada vacuna se anota en la Cartilla Nacional de Salud de niñas y niños de 0 a 9 años. La NOM-031-SSA2-1999 pide además registrar en ella el peso y la talla al nacer, a los 2, 4 y 6 meses, al año, a los 2 y a los 4 años. Puedes revisar esas medidas con <a href="/mx/embarazo/peso-y-talla-bebe.html">peso y talla del bebé</a>. Si todavía estás embarazada, cuenta tus semanas con <a href="/mx/embarazo/semanas-de-embarazo.html">semanas de embarazo</a>: el protocolo también marca Tdpa entre las semanas 27 y 36, influenza en cada embarazo y la vacuna contra virus sincitial respiratorio entre las semanas 32 y 36.</p>
<p>Para la incapacidad por maternidad y lo que te paga el Seguro Social está la <a href="/mx/calculadora-incapacidad-maternidad-imss.html">calculadora de incapacidad por maternidad del IMSS</a>.</p>
{faq_block(R8_FAQ)}
{src_block([
    ('Consejo de Salubridad General — PRONAM «Vacunación a lo largo de la vida», 2.ª edición (actualización aprobada el 30/07/2026), publicado en dof.gob.mx', 'https://dof.gob.mx/2026/CSG/PRONAM_Vacunacion_a_lo_largo_de_la_vida.pdf', 'Tablas 1 a 11: BCG, hepatitis B, hexavalente (2, 4, 6 y 18 meses; máximo 59 meses 29 días), rotavirus (2 y 4 meses; máximo 7 meses 29 días), neumococo 20 valente (2, 4 y 12 meses), SRP (12 y 18 meses), DPT (4 años), hepatitis A (18 meses), varicela (guarderías, no esquema básico), influenza y COVID-19 (6 a 59 meses), VPH. Consultado el ' + REV),
    ('Consejo de Salubridad General — Infografía «Vacunación a lo largo de la vida», Lineamientos Generales 2026 del PVU', 'https://pronamsalud.csg.gob.mx/infografia-vacunacion-a-lo-largo-de-la-vida.pdf', 'Esquema por edad; nota del refuerzo de SRP a los 6 años para quienes recibieron la primera dosis entre 2017 y 2021, con cohortes que concluyen en 2026; vacunas en el embarazo. Consultado el ' + REV),
    ('IMSS — Boletín 513/2026 (25/09/2026), vacunas del Programa de Vacunación Universal', 'https://www.imss.gob.mx/prensa/archivo/202609/513', 'Vacunas gratuitas en el sistema público de salud: BCG, hexavalente, hepatitis B, rotavirus, sarampión y rubéola, hepatitis A y neumococo. Consultado el ' + REV),
    ('NOM-031-SSA2-1999, para la atención a la salud del niño (DOF 9/02/2001)', 'https://sersalud.cdmx.gob.mx/portalut/archivo/Art121FI/Normatividad_SSPDF/NOM-031-SSA2-1999%20(2).pdf', 'Numeral 9.2.5: registro de peso y talla en la Cartilla. Consultado el ' + REV),
], f'Revisado el {REV}. Es una guía de fechas con el esquema nacional y no da indicaciones médicas. Consulta a tu centro de salud y revisa la Cartilla Nacional de Salud: lo que ahí te indiquen es lo que vale, y el personal de salud puede ajustar el esquema por indicación médica.')}'''

PAGES.append(dict(
    path='/mx/embarazo/esquema-de-vacunacion.html', cat_name='Embarazo e hijos', cat_url='/mx/categoria/embarazo-e-hijos.html', appcat='HealthApplication',
    title='Esquema de vacunación del bebé 2026: qué le toca y cuándo',
    desc='Pon la fecha de nacimiento de tu bebé y ve el día de cada vacuna del esquema nacional (BCG, hepatitis B, hexavalente, rotavirus, neumococo 20 valente, SRP, hepatitis A, DPT), la próxima cita y las que ya le tocan.',
    h1='Esquema de <b>vacunación</b>', h1_txt='Esquema de vacunación', flag='PRONAM 2026',
    badge='PRONAM · ACTUALIZACIÓN 30/07/2026 · CARTILLA NACIONAL',
    sub='Escribe cuándo nació tu bebé. Te damos la fecha de cada vacuna del esquema nacional, la próxima cita y lo que falta, y puedes marcar lo que ya tiene en la cartilla.',
    form=R8_FORM, js=R8_JS, art=R8_ART, faq=R8_FAQ, must='id="nac"',
    foot=f'Fechas con el PRONAM «Vacunación a lo largo de la vida» (CSG, 30/07/2026). Revisado el {REV}.'))

# ══════════════════════════════════════════════ 9) Probabilidad Melate ══════════════════════════════════════════════
Cb = math.comb
TOT = Cb(56, 6)
assert TOT == 32468436
MEL = [('6 aciertos', 'Primero', Cb(6, 6) * Cb(49, 0)), ('5 + adicional', 'Segundo', Cb(6, 5) * Cb(49, 0)), ('5 aciertos', 'Tercero', Cb(6, 5) * Cb(49, 1)),
       ('4 + adicional', 'Cuarto', Cb(6, 4) * Cb(49, 1)), ('4 aciertos', 'Quinto', Cb(6, 4) * Cb(49, 2)), ('3 + adicional', 'Sexto', Cb(6, 3) * Cb(49, 2)),
       ('3 aciertos', 'Séptimo', Cb(6, 3) * Cb(49, 3)), ('2 + adicional', 'Octavo', Cb(6, 2) * Cb(49, 3)), ('2 aciertos', 'Noveno', Cb(6, 2) * Cb(49, 4))]
# 모든 경우(맞힌 개수 0~6 × 보너스 맞음/안 맞음)의 합 = C(56,6)
assert sum(Cb(6, k) * Cb(49, 6 - k) for k in range(7)) + sum(Cb(6, k) * Cb(49, 5 - k) for k in range(6)) == TOT
assert [x[2] for x in MEL] == [1, 6, 294, 735, 17640, 23520, 368480, 276360, 3178140]
REV_C = [('6 aciertos', 'Primero', Cb(6, 6)), ('5 aciertos', 'Segundo', Cb(6, 5) * Cb(50, 1)), ('4 aciertos', 'Tercero', Cb(6, 4) * Cb(50, 2)),
         ('3 aciertos', 'Cuarto', Cb(6, 3) * Cb(50, 3)), ('2 aciertos', 'Quinto', Cb(6, 2) * Cb(50, 4))]
assert sum(Cb(6, k) * Cb(50, 6 - k) for k in range(7)) == TOT
MEL_ANY = sum(x[2] for x in MEL)
REV_ANY = sum(x[2] for x in REV_C)
odds = lambda c: f'1 en {G(TOT / c, 0) if TOT / c >= 100 else G(TOT / c, 1)}'
mel_rows = [[a, b, f'{c:,}', odds(c), f'{c / TOT * 100:.6f}%'] for a, b, c in MEL]
rev_rows = [[a, b, f'{c:,}', odds(c)] for a, b, c in REV_C]
mult_rows = [[f'{m} números', f'{Cb(m, 6)}', f'1 en {G(TOT / Cb(m, 6), 0)}'] for m in (6, 7, 8, 9, 10)]
assert [Cb(m, 6) for m in (7, 8, 9, 10)] == [7, 28, 84, 210]


def isr_premio(p, est):
    r = 0.21 if est > 6 else 0.01
    return r, p * r, p * est / 100, p - p * r - p * est / 100


assert isr_premio(30_000_000, 0)[1] == 300000 and isr_premio(30_000_000, 6)[0] == .01 and abs(isr_premio(30_000_000, 7)[3] - 30_000_000 * (1 - .21 - .07)) < 1e-6
P30 = 30_000_000
T0, T6, T7 = isr_premio(P30, 0), isr_premio(P30, 6), isr_premio(P30, 7)

R9_FAQ = [
    ("¿Cuál es la probabilidad de ganar el Melate?",
     f"Con una combinación sencilla de 6 números, 1 en {TOT:,}. Es el número de formas distintas de escoger 6 números de 56: C(56, 6) = {TOT:,}. Solo una de ellas coincide con los 6 naturales del sorteo."),
    ("¿Cuál es la probabilidad de ganar algo en el Melate?",
     f"Sumando las nueve categorías, de 2 aciertos en adelante, hay {MEL_ANY:,} combinaciones con premio: 1 en {G(TOT / MEL_ANY, 1)}. Casi todas son de 2 o 3 aciertos, que pagan montos chicos que cambian con las ventas."),
    ("¿Revancha y Revanchita usan los mismos números?",
     "Sí. El reglamento dice que juegas Revancha con los mismos números de tu Melate, pagando aparte, y Revanchita con los mismos números de Melate y Revancha. Cada una tiene su propio sorteo de 6 números de las 56 esferas, así que son oportunidades independientes."),
    ("¿Cuánto se queda el SAT si gano 30 millones?",
     f"El artículo 138 de la Ley del ISR marca 1% sobre el premio sin deducción alguna si tu estado no cobra impuesto local a los premios o cobra 6% o menos: {M(T0[1])}. Si el impuesto de tu estado pasa de 6%, el ISR federal sube a 21%: {M(T7[1])}, más lo del estado. Quien paga el premio te lo retiene."),
    ("¿Por qué a veces es 1% y a veces 21%?",
     "Porque la ley federal se combina con la local. Cuando la entidad federativa no grava los premios o los grava con 6% o menos, el ISR es 1%. Cuando la tasa local supera 6%, la federal es 21%. La suma depende de la ley de hacienda de tu estado."),
    ("¿Tengo que declarar el premio en mi declaración anual?",
     "La retención se considera pago definitivo si declaras el ingreso estando obligado a ello. El artículo 90 de la Ley del ISR pide informar en la declaración del año los préstamos, donativos y premios que, solos o juntos, pasen de $600,000. Revísalo con el SAT o con un contador antes de presentar."),
    ("¿Conviene jugar más números en una sola boleta?",
     f"Con más números tienes más combinaciones, pero también pagas por cada una: 7 números son 7 combinaciones, 8 son 28, 9 son 84 y 10 son 210. Con 10 números la probabilidad del primer lugar sube a 1 en {G(TOT / 210, 0)}, sigue siendo muy baja y pagas 210 combinaciones."),
    ("¿Cuánto tiempo tengo para cobrar un premio?",
     "Según el reglamento, 60 días naturales a partir del día siguiente al sorteo. Pasado ese plazo el premio caduca."),
]

R9_FORM = CSS3 + '''<form class="card" id="form" onsubmit="return false"><h2>Tus datos</h2>
<div class="mxc-row"><label class="f"><span>Números en tu boleta</span><select id="nn"><option value="6">6 (sencilla)</option><option value="7">7 (7 combinaciones)</option><option value="8">8 (28 combinaciones)</option><option value="9">9 (84 combinaciones)</option><option value="10">10 (210 combinaciones)</option></select></label>
<label class="f"><span>Sorteos que juegas</span><input id="sor" inputmode="numeric" value="1"></label></div>
<fieldset class="mxc-fs"><legend>Si ganaras: impuesto al premio</legend>
<label class="f"><span>Premio bruto ($)</span><input id="pr" inputmode="decimal" value="30,000,000"></label>
<label class="f"><span>Impuesto de tu estado a premios (%)</span><input id="est" inputmode="decimal" value="" placeholder="0"><small>Búscalo en la ley de hacienda de tu estado. Si lo dejas vacío usamos 0%.</small></label></fieldset>
<small style="display:block;color:var(--muted);font-size:12.5px">Probabilidades exactas con las reglas del reglamento de Melate, Revancha y Revanchita. No es una invitación a jugar.</small></form>'''

R9_JS = r"""
function C(n,k){if(k<0||k>n)return 0;let r=1;for(let i=1;i<=k;i++)r=r*(n-k+i)/i;return Math.round(r)}
const TOT=C(56,6);
const MEL=[['6 aciertos',C(6,6)],['5 + adicional',C(6,5)],['5 aciertos',C(6,5)*C(49,1)],['4 + adicional',C(6,4)*C(49,1)],['4 aciertos',C(6,4)*C(49,2)],['3 + adicional',C(6,3)*C(49,2)],['3 aciertos',C(6,3)*C(49,3)],['2 + adicional',C(6,2)*C(49,3)],['2 aciertos',C(6,2)*C(49,4)]];
const REV=[['6 aciertos',1],['5 aciertos',C(6,5)*C(50,1)],['4 aciertos',C(6,4)*C(50,2)],['3 aciertos',C(6,3)*C(50,3)],['2 aciertos',C(6,2)*C(50,4)]];
function model(o){const comb=C(o.nn,6),p1=comb/TOT,s=Math.max(1,Math.round(o.sor||1));
 const pAny=1-Math.pow(1-p1,s);const r={comb,p1,s,pAny,odds1:TOT/comb,mel:MEL.map(x=>[x[0],x[1],TOT/x[1]]),rev:REV.map(x=>[x[0],x[1],TOT/x[1]]),
  melAny:MEL.reduce((a,x)=>a+x[1],0),revAny:REV.reduce((a,x)=>a+x[1],0)};
 if(Number.isFinite(o.pr)&&o.pr>0){const e=Number.isFinite(o.est)?o.est:0;if(e<0||e>100)return Object.assign(r,{err:'est'});
  const rate=e>6?0.21:0.01;r.tax={rate,isr:o.pr*rate,est:o.pr*e/100,neto:o.pr*(1-rate-e/100),e}}
 return r}
if(typeof window==='undefined'){module.exports={model,C,pnum};return}
const pct=x=>{if(x>=0.01)return G(x*100,2)+'%';const d=Math.max(2,Math.ceil(-Math.log10(x*100))+2);return Number(x*100).toLocaleString('es-MX',{maximumFractionDigits:Math.min(d,12)})+'%'};
const uno=x=>'1 en '+(x>=100?G(x,0):G(x,1));
function calc(){const o={nn:+$('nn').value,sor:num('sor'),pr:num('pr'),est:num('est')},r=model(o);
 if(Number.isFinite(o.sor)&&o.sor<1)return note('Escribe al menos 1 sorteo.');
 let h=big('Primer lugar de Melate',uno(r.odds1),(o.nn===6?'combinación sencilla':o.nn+' números = '+r.comb+' combinaciones')+' · '+pct(r.p1)+' por sorteo');
 if(r.s>1)h+=kv([['Jugando '+G(r.s,0)+' sorteos','probabilidad de pegarle al menos una vez: '+pct(r.pAny)],['Combinaciones que pagarías en total',G(r.comb*r.s,0)]]);
 if(o.nn===6){h+='<table class="mxc-tb"><tr><td><b>Melate</b></td><td><b>Probabilidad</b></td></tr>'+r.mel.map(x=>'<tr><td>'+x[0]+'</td><td>'+uno(x[2])+'</td></tr>').join('')+'<tr><td>Cualquier premio</td><td>'+uno(TOT/r.melAny)+'</td></tr></table>';
  h+='<table class="mxc-tb"><tr><td><b>Revancha</b> (sorteo aparte)</td><td></td></tr>'+r.rev.map(x=>'<tr><td>'+x[0]+'</td><td>'+uno(x[2])+'</td></tr>').join('')+'<tr><td>Revanchita: 6 aciertos</td><td>'+uno(TOT)+'</td></tr></table>'}
 else h+=note('Con boleta múltiple calculamos solo el primer lugar: el reglamento la cuenta como '+r.comb+' combinaciones sencillas.');
 if(r.err==='est')h+=note('El impuesto estatal debe estar entre 0% y 100%.');
 else if(r.tax){const t=r.tax;h+=kv([['Premio bruto',M(o.pr)],['ISR federal (art. 138 LISR)',(t.rate===0.21?'21%':'1%')+' = −'+M(t.isr)],['Impuesto estatal',t.e?G(t.e,2)+'% = −'+M(t.est):'0% (no escribiste tasa)'],['Te quedaría',M(t.neto),'t']]);
  h+='<p class="mxc-op">'+M(o.pr)+' × (1 − '+(t.rate===0.21?'0.21':'0.01')+' − '+G(t.e/100,4)+') = <b>'+M(t.neto)+'</b></p>';
  h+=note(t.e>6?'Como tu estado cobra más de 6%, el ISR federal es de 21%.':'Con impuesto estatal de 6% o menos (o sin impuesto estatal), el ISR federal es de 1%.')}
 h+=note('<b>Juega con responsabilidad.</b> Es un juego de azar: ninguna combinación ni método sube tu probabilidad. Si sientes que no puedes parar de apostar, busca ayuda: la Línea de la Vida, 800 911 2000, es la línea de apoyo en salud mental que publica el gobierno.');
 return h}
const run=()=>{try{$('out').innerHTML=calc()}catch(err){console.error(err)}};
$('form').addEventListener('input',run);$('form').addEventListener('change',run);run();"""

R9_ART = f'''<p><b>En corto:</b> en Melate escoges 6 números del 1 al 56, así que hay {TOT:,} combinaciones posibles y la probabilidad de pegarle a los 6 es 1 en {TOT:,}. En Revancha y Revanchita, que se sortean aparte con tus mismos números, el primer lugar también es 1 en {TOT:,}. Si ganas, el premio paga ISR federal de 1% o de 21% según el impuesto de tu estado (art. 138 de la Ley del ISR).</p>
<h2 id="reglas">Las reglas que usa el cálculo</h2>
<p>El Reglamento de Melate, Revancha y Revanchita lo emite la Lotería Nacional (publicado en el Diario Oficial el 4 de agosto de 2023, última reforma del 19 de febrero de 2025). Lo que importa para las probabilidades:</p>
<ul><li>Escoges de 6 a 10 números del 1 al 56 (art. 5).</li>
<li>En Melate se extraen 6 esferas y después una más, el número adicional (art. 10).</li>
<li>Revancha y Revanchita tienen cada una su propio sorteo de 6 esferas de la misma máquina, y se juegan con los números de tu Melate pagando aparte.</li>
<li>Melate tiene 9 categorías de premio (art. 13), Revancha 5 (art. 16) y Revanchita solo una, la de 6 aciertos (art. 18).</li>
<li>Cada participación sencilla gana en una sola categoría.</li></ul>
<h2 id="melate">Probabilidad de cada categoría de Melate</h2>
<p>Para cada categoría contamos cuántas de las {TOT:,} combinaciones la cumplen. Ejemplo, 5 + adicional: eliges 5 de los 6 naturales ganadores (6 formas) y tu sexto número tiene que ser el adicional (1 forma): 6 combinaciones. Para 5 aciertos sin adicional, tu sexto número sale de los 49 que no se sortearon: 6 × 49 = 294.</p>
{table(['Aciertos', 'Lugar', 'Combinaciones', 'Probabilidad', 'En porcentaje'], mel_rows)}
<p>Si sumas las nueve, {MEL_ANY:,} combinaciones tienen algún premio: 1 en {G(TOT / MEL_ANY, 1)}. Comprobamos que las cuentas cuadran: las combinaciones con 0 a 6 aciertos, con y sin adicional, suman exactamente {TOT:,}.</p>
<h2 id="revancha">Revancha y Revanchita</h2>
<p>En Revancha no hay número adicional: se sacan 6 esferas y lo que no salió son 50 números. Por eso sus cuentas usan 50 en lugar de 49.</p>
{table(['Aciertos', 'Lugar', 'Combinaciones', 'Probabilidad'], rev_rows)}
<p>Revanchita solo paga 6 aciertos: 1 en {TOT:,}. Como cada sorteo es aparte, jugar Melate con Revancha y Revanchita te da tres oportunidades de primer lugar con la misma combinación, cada una de 1 en {TOT:,}, y cada una se paga aparte.</p>
<h2 id="multiple">Boleta múltiple: 7 a 10 números</h2>
<p>Al marcar más de 6 números juegas todas las combinaciones de 6 que se pueden armar con ellos (art. 5):</p>
{table(['Números marcados', 'Combinaciones', 'Primer lugar'], mult_rows)}
<p>La probabilidad crece en la misma proporción que el número de combinaciones que pagas. No hay forma de mejorarla sin comprar más combinaciones: los números que «salen más» o las fechas de cumpleaños tienen la misma probabilidad que cualquier otra combinación.</p>
<h2 id="impuestos">Impuestos si ganas: la fórmula</h2>
<p>El artículo 138 de la Ley del Impuesto sobre la Renta (texto vigente, última reforma del 13 de noviembre de 2026) fija el impuesto a los premios de loterías, rifas y sorteos sobre el valor del premio de cada boleto, sin deducción alguna:</p>
<ul><li><b>1%</b> si tu entidad federativa no cobra impuesto local a esos premios o lo cobra con una tasa de 6% o menos.</li>
<li><b>21%</b> si el impuesto local pasa de 6%.</li></ul>
<p class="mxc-op">Te queda = premio × (1 − tasa federal − tasa estatal)</p>
<p>Ejemplos con un premio de {M(P30)}, solo para ver cómo funciona la regla: sin impuesto estatal quedan {M(T0[3])}; con un impuesto estatal de 6% el federal sigue en 1% y quedan {M(T6[3])}; si fuera de 7%, el federal salta a 21% y quedarían {M(T7[3])}. La tasa de tu estado la fija su ley de hacienda; escríbela arriba.</p>
<p>Quien paga el premio retiene el ISR (el reglamento, art. 23, dice que al pagar se descuentan los impuestos que fijen las leyes). Esa retención es pago definitivo si declaras el ingreso cuando estás obligado. El artículo 90 pide informar en la declaración anual los premios, préstamos y donativos que pasen de $600,000. Para tu declaración del año está la <a href="/mx/declaracion-anual-isr.html">calculadora de declaración anual</a>; el ISR de tu sueldo se calcula aparte en la <a href="/mx/calculadora-isr.html">calculadora de ISR</a>.</p>
<h2 id="responsable">Juego responsable</h2>
<p>Los sorteos son entretenimiento, no una forma de ganar dinero: solo una parte de lo que se vende se reparte en premios (el reglamento marca un mínimo de 55% en Melate). Pon un tope a lo que gastas y no juegues dinero de la renta, la comida o las deudas. Si sientes que no puedes parar, busca ayuda: la infografía oficial del INMEGEN (gob.mx) da la Línea de la Vida, <b>800 911 2000</b>, como línea de apoyo en salud mental.</p>
<p>Si lo que te interesa son las probabilidades como tema de matemáticas, el mismo método de contar combinaciones sirve para cualquier problema; para porcentajes de todos los días está <a href="/mx/matematicas/sacar-porcentaje.html">sacar porcentaje</a>.</p>
{faq_block(R9_FAQ)}
{src_block([
    ('Lotería Nacional — Reglamento de Melate, Revancha y Revanchita (DOF 4/08/2023, última reforma DOF 19/02/2025)', 'https://www.loterianacional.gob.mx/Documentos/Legal/ReglamentoJuegos/DOF19022025ReglamentoMelateRR.pdf', 'Art. 5 (6 a 10 números del 1 al 56; 7, 28, 84 y 210 combinaciones), art. 10 (6 esferas más el adicional), arts. 13, 16 y 18 (categorías), art. 12 (mínimo 55% a premios en Melate), art. 23 (retención de impuestos), art. 26 (60 días para cobrar). Consultado el ' + REV),
    ('Ley del Impuesto sobre la Renta, arts. 90 y 138 (texto vigente, última reforma DOF 13/11/2026)', 'https://www.diputados.gob.mx/LeyesBiblio/pdf/LISR.pdf', 'Art. 138: 1% sobre el valor del premio sin deducción alguna si el impuesto local no excede 6%; 21% si lo excede; retención y pago definitivo. Art. 90, segundo párrafo: informar premios, préstamos y donativos que excedan $600,000. Consultado el ' + REV),
    ('SAT — Artículo 138 de la LISR', 'https://wwwmat.sat.gob.mx/articulo/38032/articulo-138', 'Texto del artículo en el portal del SAT. Consultado el ' + REV),
    ('INMEGEN — Infografía con la Línea de la Vida 800 911 2000', 'https://www.inmegen.gob.mx/media/filer_public/26/05/21/sns_infografia5.pdf', 'Número de la Línea de la Vida. Consultado el ' + REV),
], f'Revisado el {REV}. Las probabilidades son exactas con las reglas del reglamento; los montos de premio son ejemplos. No es asesoría fiscal ni una invitación a jugar.')}'''

PAGES.append(dict(
    path='/mx/matematicas/probabilidad-melate.html', cat_name='Matemáticas y estadística', cat_url='/mx/categoria/matematicas-y-estadistica.html', appcat='EducationalApplication',
    title='Probabilidad de ganar el Melate y Revancha (y su ISR)',
    desc='La probabilidad exacta de cada categoría de Melate, Revancha y Revanchita contando combinaciones (1 en 32,468,436 el primer lugar), boletas de 7 a 10 números y la fórmula del ISR de 1% o 21% del art. 138 de la LISR.',
    h1='Probabilidad del <b>Melate</b>', h1_txt='Probabilidad del Melate', flag='Probabilidad',
    badge='COMBINACIONES · REGLAMENTO 2025 · ART. 138 LISR',
    sub='Elige cuántos números juegas y cuántos sorteos. Te damos la probabilidad exacta de cada premio y, si ganaras, cuánto se lleva el ISR con la regla del 1% o 21%.',
    form=R9_FORM, js=R9_JS, art=R9_ART, faq=R9_FAQ, must='id="nn"',
    foot=f'Probabilidades con el reglamento de Lotería Nacional; ISR con el art. 138 de la LISR. Revisado el {REV}.'))

# ══════════════════════════════════════════════ 10) Peso y talla del bebé ══════════════════════════════════════════════
WHO = json.load(open(os.path.join(HERE, 'data_who_growth_0_5.json')))
LMS = {k: [[r[1], r[2], r[3]] for r in v['rows']] for k, v in WHO.items()}
assert len(LMS['wfa_b']) == 61 and len(LMS['lfa_g']) == 25 and len(LMS['hfa_b']) == 37
assert LMS['wfa_b'][0] == [0.3487, 3.3464, 0.14602] and LMS['lfa_g'][0] == [1, 49.1477, 0.0379] and LMS['hfa_b'][0] == [1, 87.1161, 0.03507]
assert abs(LMS['lfa_b'][24][1] - LMS['hfa_b'][0][1] - 0.7) < 1e-9  # 24개월 누워서 잰 키 − 서서 잰 키 = 0.7 cm (표에서)


def pcol(k, name):
    h = WHO[k]['hdr']
    i = h.index(name)
    return {r[0]: r[i] for r in WHO[k]['rows']}


def lms_val(L, Mv, S, z):
    return Mv * (1 + L * S * z) ** (1 / L) if L != 0 else Mv * math.exp(S * z)


Z = {'P3': -1.880793608, 'P15': -1.036433389, 'P50': 0, 'P85': 1.036433389, 'P97': 1.880793608}
# 표의 백분위 열 = L·M·S 에서 계산한 값(소수 한 자리 반올림)과 같은지 (61+25+37)×2 줄 전부
for k in LMS:
    for p, z in Z.items():
        col = pcol(k, p)
        m0 = WHO[k]['rows'][0][0]
        for i, (L, Mv, S) in enumerate(LMS[k]):
            assert abs(round(lms_val(L, Mv, S, z) + 1e-9, 1) - col[m0 + i]) < 0.051, (k, p, i)


def ref_rows(sx):
    out = []
    for mo in (0, 1, 2, 3, 4, 6, 9, 12, 18, 24, 36, 48, 60):
        wk = 'wfa_' + sx
        tk = ('lfa_' if mo < 24 else 'hfa_') + sx
        q = lambda k, c: f'{pcol(k, c)[mo]:.1f}'
        out.append([('1 mes' if mo == 1 else f'{mo} meses') if mo else 'Al nacer', f'{q(wk, "P3")} – {q(wk, "P97")} kg', f'{q(wk, "P50")} kg',
                    f'{q(tk, "P3")} – {q(tk, "P97")} cm', f'{q(tk, "P50")} cm'])
    return out


# 세계보건기구 간이 표 PDF(cdn.who.int) 에서 읽은 값과 같아야 함
assert ref_rows('b')[5][1] == '6.4 – 9.7 kg' and ref_rows('b')[5][2] == '7.9 kg' and ref_rows('g')[7][3] == '69.2 – 78.9 cm' and ref_rows('g')[7][4] == '74.0 cm'

DAYS = json.load(open(os.path.join(HERE, 'data_who_growth_days.json')))
assert DAYS['w_b'][0][1:] == LMS['wfa_b'][0] and DAYS['l_g'][0][1:] == LMS['lfa_g'][0] and DAYS['l_b'][-1][0] == 730 and DAYS['h_b'][0][0] == 731
# 날짜별 표(npm who-growth-standards)와 월별 표(WHO 엑셀)가 같은 달 나이에서 반올림 범위 안에서 같은지
for sx in 'bg':
    for mo in range(1, 61):
        d = mo * 30.4375
        for kd, km, base in (('w_', 'wfa_', 0), ('l_' if d < 731 else 'h_', 'lfa_' if d < 731 else 'hfa_', 0 if d < 731 else 24)):
            t = DAYS[kd + sx]
            i = max(j for j in range(len(t)) if t[j][0] <= d)
            if i + 1 >= len(t):
                continue
            f = (d - t[i][0]) / (t[i + 1][0] - t[i][0])
            Mi = t[i][2] + (t[i + 1][2] - t[i][2]) * f
            assert abs(Mi - LMS[km + sx][mo - base][1]) / LMS[km + sx][mo - base][1] < 1.5e-3, (sx, mo, kd, Mi)
R10_JSDATA = json.dumps({k: [[r[0]] + [round(x, 5) for x in r[1:]] for r in DAYS[k]] for k in ('w_b', 'w_g', 'l_b', 'l_g', 'h_b', 'h_g')}, separators=(',', ':'))

R10_FAQ = [
    ("¿Cuánto debe pesar un bebé de 6 meses?",
     f"En las tablas de la OMS la mediana a los 6 meses es {pcol('wfa_b', 'P50')[6]} kg para niños y {pcol('wfa_g', 'P50')[6]} kg para niñas. Entre el percentil 3 y el 97 caben {pcol('wfa_b', 'P3')[6]} a {pcol('wfa_b', 'P97')[6]} kg en niños y {pcol('wfa_g', 'P3')[6]} a {pcol('wfa_g', 'P97')[6]} kg en niñas. No hay un peso único correcto: lo que importa es que siga su curva."),
    ("¿Qué significa que mi bebé esté en el percentil 15?",
     "Que de cada 100 bebés sanos de su edad y sexo, unos 15 pesan menos que él y 85 más. Es un valor dentro de lo normal: la guía del IMSS clasifica por puntuación Z y el percentil 15 corresponde a una Z cercana a −1."),
    ("¿Cuándo se considera que un bebé está bajo de peso?",
     "La NOM-031-SSA2-1999 habla de desnutrición leve cuando el peso para la edad está entre −1 y −1.99 desviaciones estándar, moderada entre −2 y −2.99 y grave en −3 o menos. Un solo valor no basta: el pediatra mira la tendencia en varias consultas y también el peso para la talla."),
    ("¿Cómo leo la gráfica de la Cartilla Nacional de Salud?",
     "La cartilla de 0 a 9 años trae las tablas de peso y talla con la fuente «Organización Mundial de la Salud, 2006», en colores verde, amarillo y rojo. Busca la edad abajo, sube hasta el peso o la talla que le anotaron y mira en qué franja cae. Esta herramienta te da el número exacto: percentil y puntuación Z."),
    ("¿Las niñas y los niños crecen igual?",
     f"No. Por eso hay tablas separadas: al nacer la mediana es {pcol('wfa_b', 'P50')[0]} kg en niños y {pcol('wfa_g', 'P50')[0]} kg en niñas, y al año {pcol('wfa_b', 'P50')[12]} y {pcol('wfa_g', 'P50')[12]} kg. Elige bien el sexo para que el percentil sea el correcto."),
    ("¿Cada cuánto deben pesar y medir a mi bebé?",
     "La NOM-031 marca para el menor de un año seis consultas al año, una cada dos meses, y de uno a cuatro años al menos una cada seis meses. Pide registrar peso y talla en la cartilla al nacer, a los 2, 4 y 6 meses, al año, a los 2 y a los 4 años."),
    ("¿Por qué cambia la talla a los 2 años?",
     "Hasta los 2 años se mide acostado (longitud) y después de pie (estatura). De pie se mide un poco menos: en las tablas de la OMS la diferencia a los 24 meses es de 0.7 cm. Si a tu bebé lo midieron de la otra forma, elige cómo lo midieron y la herramienta ajusta esos 0.7 cm."),
]

R10_FORM = CSS3 + '''<form class="card" id="form" onsubmit="return false"><h2>Datos del bebé</h2>
<div class="mxc-row"><label class="f"><span>Sexo</span><select id="sx"><option value="g">Niña</option><option value="b">Niño</option></select></label>
<label class="f"><span>Edad</span><select id="mo"><option value="f">Por fechas</option><option value="m">En meses</option></select></label></div>
<div id="b_f" class="mxc-row"><label class="f"><span>Nació el</span><input id="nac" type="date"></label><label class="f"><span>Lo midieron el</span><input id="med" type="date"></label></div>
<div id="b_m" class="mxc-hide"><label class="f"><span>Edad (meses, de 0 a 60)</span><input id="mes" inputmode="decimal" value="6"></label></div>
<div class="mxc-row"><label class="f"><span>Peso (kg)</span><input id="kg" inputmode="decimal" value="7.3"></label>
<label class="f"><span>Talla (cm)</span><input id="cm" inputmode="decimal" value="65.7"></label></div>
<label class="f"><span>¿Cómo lo midieron?</span><select id="pos"><option value="auto">Como se acostumbra para su edad</option><option value="ac">Acostado</option><option value="pie">De pie</option></select></label>
<small style="display:block;color:var(--muted);font-size:12.5px">Decimales con punto o coma (7.3 o 7,3). Deja vacío el peso o la talla si solo tienes uno.</small></form>'''

R10_JS = r"""
const T=__DATA__,KEY={wfa:'w',lfa:'l',hfa:'h'};
function lmsAt(k,mo){const t=T[KEY[k.slice(0,3)]+k.slice(3)],d=mo*30.4375;let lo=0,hi=t.length-1;
 if(d<=t[0][0])return t[0].slice(1);if(d>=t[hi][0]){const a=t[hi-1],z=t[hi],e=Math.min(1,d-z[0])/(z[0]-a[0]);return [1,2,3].map(n=>z[n]+(z[n]-a[n])*e)}
 while(hi-lo>1){const m=(lo+hi)>>1;if(t[m][0]<=d)lo=m;else hi=m}const f=(d-t[lo][0])/(t[hi][0]-t[lo][0]);
 return [1,2,3].map(n=>t[lo][n]+(t[hi][n]-t[lo][n])*f)}
const val=(L,M,S,z)=>L===0?M*Math.exp(S*z):M*Math.pow(1+L*S*z,1/L);
function zraw(y,L,M,S){return L===0?Math.log(y/M)/S:(Math.pow(y/M,L)-1)/(L*S)}
function zw(y,L,M,S){let z=zraw(y,L,M,S);if(z>3){const s3=val(L,M,S,3),s2=val(L,M,S,2);z=3+(y-s3)/(s3-s2)}else if(z<-3){const s3=val(L,M,S,-3),s2=val(L,M,S,-2);z=-3+(y-s3)/(s2-s3)}return z}
function phi(z){const s=z<0?-1:1,x=Math.abs(z)/Math.SQRT2,t=1/(1+0.3275911*x),y=1-(((((1.061405429*t-1.453152027)*t)+1.421413741)*t-0.284496736)*t+0.254829592)*t*Math.exp(-x*x);return 0.5*(1+s*y)}
function model(o){const days=o.days,mo=days/30.4375;if(!(mo>=0&&mo<=60.0001))return {err:'edad'};
 const r={mo,days};const lie=days<731;
 if(Number.isFinite(o.kg)){if(!(o.kg>0.5&&o.kg<40))return {err:'kg'};const [L,M,S]=lmsAt('wfa_'+o.sx,mo),z=zw(o.kg,L,M,S);
  r.w={z,p:phi(z)*100,M,p3:val(L,M,S,-1.880793608),p15:val(L,M,S,-1.036433389),p85:val(L,M,S,1.036433389),p97:val(L,M,S,1.880793608)}}
 if(Number.isFinite(o.cm)){if(!(o.cm>30&&o.cm<130))return {err:'cm'};let cm=o.cm,adj=0;const pos=o.pos==='auto'?(lie?'ac':'pie'):o.pos;
  if(lie&&pos==='pie')adj=0.7;else if(!lie&&pos==='ac')adj=-0.7;cm+=adj;
  const [L,M,S]=lmsAt((lie?'lfa_':'hfa_')+o.sx,mo),z=zraw(cm,L,M,S);
  r.t={z,p:phi(z)*100,M,cm,adj,lie,p3:val(L,M,S,-1.880793608),p97:val(L,M,S,1.880793608)}}
 if(!r.w&&!r.t)return {err:'falta'};return r}
function clsW(z){return z<=-3?'Desnutrición grave (−3 DE o menos)':z<=-2?'Desnutrición moderada (−2 a −2.99 DE)':z<=-1?'Desnutrición leve (−1 a −1.99 DE)':z<1?'Peso normal (−1 a +1 DE)':z<2?'Sobrepeso (+1 a +1.99 DE)':'Obesidad (+2 DE o más)'}
function clsT(z){return z<=-2?'Talla baja (−2 DE o menos)':z<=-1?'Ligeramente baja (−1 a −1.99 DE)':z<1?'Estatura normal (−1 a +1 DE)':z<2?'Ligeramente alta (+1 a +1.99 DE)':'Alta (+2 DE o más)'}
if(typeof window==='undefined'){module.exports={model,lmsAt,zw,zraw,phi,val,clsW,clsT,pnum};return}
const DAY=864e5;const P=s=>{const m=/^(\d{4})-(\d{2})-(\d{2})$/.exec(s||'');return m?Date.UTC(+m[1],m[2]-1,+m[3]):NaN};
const iso=t=>new Date(t).toISOString().slice(0,10);function today(){const d=new Date();return Date.UTC(d.getFullYear(),d.getMonth(),d.getDate())}
if(!$('med').value)$('med').value=iso(today());if(!$('nac').value)$('nac').value=iso(today()-183*DAY);
const pc=p=>p<0.1?'menos de 0.1':p>99.9?'más de 99.9':G(p,1);
const zf=z=>{let r=Math.round(z*100)/100;if(r===0)r=0;return (r>0?'+':r<0?'−':'')+F(Math.abs(r),2)};
const band=p=>'<div class="mxc-gb" aria-hidden="true"><i style="left:'+Math.max(0.5,Math.min(99.5,p)).toFixed(1)+'%"></i></div><div class="mxc-gl"><span style="left:3%">P3</span><span style="left:15%">P15</span><span style="left:50%">P50</span><span style="left:85%">P85</span><span style="left:97%">P97</span></div>';
function edad(mo){const m=Math.floor(mo+1e-9),d=Math.round((mo-m)*30.4375);return m+(m===1?' mes':' meses')+(d?' y '+d+(d===1?' día':' días'):'')}
function calc(){const byM=$('mo').value==='m';$('b_f').classList.toggle('mxc-hide',byM);$('b_m').classList.toggle('mxc-hide',!byM);
 let days;if(byM){const m=num('mes');days=Number.isFinite(m)?m*30.4375:NaN}else{const a=P($('nac').value),b=P($('med').value);days=Math.round((b-a)/DAY)}
 if(!Number.isFinite(days))return note('Escribe la fecha de nacimiento o la edad en meses.');
 const r=model({days,sx:$('sx').value,kg:num('kg'),cm:num('cm'),pos:$('pos').value});
 if(r.err==='edad')return note(days<0?'La fecha de la medición es anterior al nacimiento. Revísala.':'Las tablas de la OMS de esta herramienta van del nacimiento a los 5 años (60 meses).');
 if(r.err==='kg')return note('Revisa el peso: escríbelo en kilos, por ejemplo 7.3.');if(r.err==='cm')return note('Revisa la talla: escríbela en centímetros, por ejemplo 65.7.');
 if(r.err==='falta')return note('Escribe el peso, la talla o los dos.');
 let h=big('Edad: '+edad(r.mo),r.w?'Peso en el percentil '+pc(r.w.p):'Talla en el percentil '+pc(r.t.p),(r.w?'Z = '+zf(r.w.z):'Z = '+zf(r.t.z))+' · tablas de la OMS para '+($('sx').value==='g'?'niñas':'niños'));
 if(r.w){h+='<h3 style="font-size:15px;margin:14px 0 0">Peso para la edad</h3>'+band(r.w.p);
  h+=kv([['Percentil',pc(r.w.p)],['Puntuación Z',zf(r.w.z)],['Clasificación',clsW(r.w.z),'t'],['Mediana para su edad',G(r.w.M,2)+' kg'],['Entre P3 y P97',G(r.w.p3,1)+' a '+G(r.w.p97,1)+' kg'],['Entre P15 y P85',G(r.w.p15,1)+' a '+G(r.w.p85,1)+' kg']])}
 if(r.t){h+='<h3 style="font-size:15px;margin:14px 0 0">'+(r.t.lie?'Longitud (acostado)':'Estatura (de pie)')+' para la edad</h3>'+band(r.t.p);
  h+=kv([['Percentil',pc(r.t.p)],['Puntuación Z',zf(r.t.z)],['Clasificación',clsT(r.t.z),'t'],['Mediana para su edad',G(r.t.M,1)+' cm'],['Entre P3 y P97',G(r.t.p3,1)+' a '+G(r.t.p97,1)+' cm']]);
  if(r.t.adj)h+=note('Como lo midieron '+(r.t.adj>0?'de pie antes de los 2 años, sumamos 0.7 cm':'acostado después de los 2 años, restamos 0.7 cm')+' para compararlo con la tabla que corresponde ('+G(r.t.cm,1)+' cm).')}
 h+=note('Clasificación con la NOM-031-SSA2-1999 (desnutrición por peso para la edad) y la guía IMSS-029-08. Un solo valor no hace un diagnóstico: el pediatra revisa la curva de varias consultas. <b>Información general, no es un diagnóstico:</b> no sustituye la consulta con el pediatra ni la valoración en tu centro de salud.');
 return h}
const run=()=>{try{$('out').innerHTML=calc()}catch(err){console.error(err)}};
$('form').addEventListener('input',run);$('form').addEventListener('change',run);run();""".replace('__DATA__', R10_JSDATA)

R10_ART = f'''<p><b>En corto:</b> el peso y la talla de tu bebé se comparan con los Patrones de Crecimiento Infantil de la Organización Mundial de la Salud, los mismos de la Cartilla Nacional de Salud. Escribe su edad, su peso y su talla y te damos el percentil, la puntuación Z y la clasificación que usan la NOM-031-SSA2-1999 y la guía del IMSS. Entre el percentil 15 y el 85 (Z de −1 a +1) está la franja normal.</p>
<h2 id="norma">Qué tablas usa México</h2>
<p>La NOM-031-SSA2-1999, para la atención a la salud del niño (publicada en el DOF el 9 de febrero de 2001 y vigente según la Secretaría de Economía), pide valorar el crecimiento con tres indicadores: peso para la edad, talla para la edad y peso para la talla, y dice que se usan las tablas propuestas por la Organización Mundial de la Salud. La Cartilla Nacional de Salud de niñas y niños de 0 a 9 años (impresión 2022) trae las tablas de peso y talla con la fuente «Organización Mundial de la Salud, 2006», que son los Patrones de Crecimiento Infantil de la OMS.</p>
<p>Esta herramienta usa los valores L, M y S de las tablas por día de la OMS: día por día en las primeras 13 semanas, cuando el bebé cambia más rápido, y cada semana hasta los 5 años. Así el percentil corresponde a la edad exacta y no solo al mes cumplido.</p>
<h2 id="percentil">Percentil y puntuación Z</h2>
<p>El percentil dice cuántos de cada 100 bebés sanos de la misma edad y sexo quedan por debajo. La puntuación Z dice a cuántas desviaciones estándar está tu bebé de la mediana: Z = 0 es el percentil 50, Z = −1 es el 15.9, Z = +1 el 84.1, y Z = ±2 los percentiles 2.3 y 97.7. La OMS la calcula con el método LMS:</p>
<p class="mxc-op">Z = ((medida ÷ M)<sup>L</sup> − 1) ÷ (L × S)</p>
<p>En el peso, cuando Z pasa de +3 o de −3, la OMS usa la distancia entre las curvas de 2 y 3 desviaciones para que los valores extremos no se exageren; la herramienta lo hace igual.</p>
<h2 id="clasificacion">Cómo se clasifica</h2>
{table(['Puntuación Z', 'Peso para la edad', 'Talla para la edad'], [
    ['+2 o más', 'Obesidad', 'Alta'], ['+1 a +1.99', 'Sobrepeso', 'Ligeramente alta'], ['−1 a +1', 'Peso normal', 'Estatura normal'],
    ['−1 a −1.99', 'Desnutrición leve', 'Ligeramente baja'], ['−2 a −2.99', 'Desnutrición moderada', 'Talla baja'], ['−3 o menos', 'Desnutrición grave', 'Talla baja']])}
<p>Los cortes de desnutrición por peso para la edad vienen de la NOM-031 (numerales 3.18.3 a 3.18.5). Las etiquetas de sobrepeso, obesidad y talla son las de la Guía de Práctica Clínica del IMSS para el control de la niña y el niño menores de 5 años (IMSS-029-08). La guía también pide ver el peso para la talla, porque un bebé alto puede pesar más sin tener sobrepeso.</p>
<h2 id="tabla-ninas">Peso y talla de niñas por edad (OMS)</h2>
<p>Valores de las tablas de percentiles de la OMS. Talla acostada hasta los 24 meses; de 24 meses en adelante, de pie.</p>
{table(['Edad', 'Peso P3 a P97', 'Peso mediana', 'Talla P3 a P97', 'Talla mediana'], ref_rows('g'))}
<h2 id="tabla-ninos">Peso y talla de niños por edad (OMS)</h2>
{table(['Edad', 'Peso P3 a P97', 'Peso mediana', 'Talla P3 a P97', 'Talla mediana'], ref_rows('b'))}
<p>La fila de 24 meses ya usa la tabla de estatura de pie; acostado, la mediana a esa edad es {G(LMS['lfa_g'][24][1], 1)} cm en niñas y {G(LMS['lfa_b'][24][1], 1)} cm en niños, 0.7 cm más.</p>
<h2 id="cartilla">Cada cuánto se pesa y se mide</h2>
<p>La NOM-031 marca dos consultas en el primer mes (a los 7 y a los 28 días), seis consultas al año en el menor de un año (una cada dos meses) y, de uno a cuatro años, al menos una cada seis meses. Pide registrar el peso y la talla en la Cartilla al nacer, a los 2, 4 y 6 meses, al año, a los 2 y a los 4 años. Esas mismas visitas suelen coincidir con las vacunas: revisa las fechas en el <a href="/mx/embarazo/esquema-de-vacunacion.html">esquema de vacunación</a>.</p>
<h2 id="medir">Cómo se mide en casa sin errores</h2>
<ul><li><b>Peso:</b> con la misma báscula y a la misma hora, sin ropa o con pañal limpio. Si te pesas cargándolo, resta tu peso; el resultado es menos preciso.</li>
<li><b>Talla antes de los 2 años:</b> acostado boca arriba, cabeza contra una superficie fija y piernas estiradas. De pie se mide menos.</li>
<li><b>Si nació prematuro:</b> pregunta al pediatra si debe usarse la edad corregida; esta herramienta usa la edad real.</li></ul>
<p>Si la medida viene en libras o en pulgadas, conviértela primero con <a href="/mx/unidades/pies-a-metros.html">libras a kilos y pulgadas a cm</a>. Para la fiebre del bebé y los grados del termómetro está <a href="/mx/unidades/fahrenheit-a-celsius.html">Fahrenheit a Celsius</a>. De los 5 años en adelante y en adultos se usa el <a href="/mx/salud/imc.html">IMC</a>.</p>
{faq_block(R10_FAQ)}
{src_block([
    ('Organización Mundial de la Salud — Patrones de Crecimiento Infantil: peso para la edad', 'https://who.int/tools/child-growth-standards/standards/weight-for-age', 'Tablas de percentiles y puntuación Z (L, M, S) de 0 a 5 años para niñas y niños; tablas simplificadas con P3, P15, P50, P85 y P97. Consultado el ' + REV),
    ('Organización Mundial de la Salud — Longitud/estatura para la edad', 'https://www.who.int/toolkits/child-growth-standards/standards/length-height-for-age', 'Tablas de longitud (0 a 2 años) y estatura (2 a 5 años). Consultado el ' + REV),
    ('NOM-031-SSA2-1999, para la atención a la salud del niño (DOF 9/02/2001)', 'https://sersalud.cdmx.gob.mx/portalut/archivo/Art121FI/Normatividad_SSPDF/NOM-031-SSA2-1999%20(2).pdf', 'Numerales 3.18 (desnutrición leve, moderada y grave por DE), 9.2 (consultas y registro de peso y talla), 9.4.2 y 9.5.2 (indicadores y tablas de la OMS). Consultado el ' + REV),
    ('Secretaría de Economía, PLATIICA — ficha de la NOM-031-SSA2-1999', 'https://platiica.economia.gob.mx/normalizacion/nom-031-ssa2-1999/', 'Estado: vigente; publicada el 9/02/2001; en vigor el 10/02/2001. Consultado el ' + REV),
    ('IMSS — GPC IMSS-029-08, control y seguimiento de la salud de la niña y el niño menores de 5 años (2/12/2015)', 'https://www.imss.gob.mx/sites/all/statics/guiasclinicas/029GER.pdf', 'Clasificación por puntuación Z de peso para la edad, peso para la talla y talla para la edad. Consultado el ' + REV),
    ('Cartilla Nacional de Salud, niñas y niños de 0 a 9 años (impresión 2022, ISSEMYM)', 'https://www.issemym.gob.mx/sites/www.issemym.gob.mx/files/61%20CNS%20Nin%CC%83as%20y%20nin%CC%83os%20de%200%20a%209%20an%CC%83os.pdf', 'Tablas de peso y talla con la fuente «Organización Mundial de la Salud, 2006». Consultado el ' + REV),
], f'Revisado el {REV}. Es información general para ubicar una medida en las tablas de la OMS; no sustituye la valoración del pediatra.')}'''

PAGES.append(dict(
    path='/mx/embarazo/peso-y-talla-bebe.html', cat_name='Embarazo e hijos', cat_url='/mx/categoria/embarazo-e-hijos.html', appcat='HealthApplication',
    title='Peso y talla del bebé por edad: percentil OMS y si va bien',
    desc='Escribe la edad, el peso y la talla de tu bebé (0 a 5 años) y ve su percentil y puntuación Z con las tablas de la OMS de la Cartilla Nacional de Salud, y la clasificación de la NOM-031-SSA2-1999.',
    h1='Peso y talla del <b>bebé</b>', h1_txt='Peso y talla del bebé', flag='Tablas OMS',
    badge='PATRONES DE CRECIMIENTO OMS · NOM-031-SSA2-1999 · 0 A 5 AÑOS',
    sub='Pon la fecha de nacimiento o los meses, el peso y la talla. Te damos el percentil y la puntuación Z con las tablas de la OMS, como en la Cartilla.',
    form=R10_FORM, js=R10_JS, art=R10_ART, faq=R10_FAQ, must='id="kg"',
    foot=f'Tablas de la OMS (Patrones de Crecimiento Infantil) y NOM-031-SSA2-1999. Revisado el {REV}.'))

# 새 쪽 → 사이트맵·허브·기존 인기 쪽 안내 띠 (build/patch_newpages.py)
NEW = [
    {"url": PAGES[0]['path'], "hub": "/mx/index.html", "after": "/mx/calculadora-consumo-electrico.html", "label": "Fahrenheit a Celsius",
     "from": ["/mx/conversor-divisas.html", "/mx/unidades/pies-a-metros.html", "/mx/calculadora-consumo-electrico.html"],
     "callout": "<b>Fahrenheit a Celsius:</b> el clima de Estados Unidos, la fiebre en el termómetro y la temperatura del horno en °C →"},
    {"url": PAGES[1]['path'], "hub": "/mx/index.html", "after": "/mx/calculadora-incapacidad-maternidad-imss.html", "label": "Esquema de vacunación",
     "from": ["/mx/calculadora-incapacidad-maternidad-imss.html", "/mx/embarazo/semanas-de-embarazo.html"],
     "callout": "<b>Esquema de vacunación del bebé:</b> con su fecha de nacimiento, el día de cada vacuna y la próxima cita →"},
    {"url": PAGES[2]['path'], "hub": "/mx/index.html", "after": "/mx/calculadora-isr.html", "label": "Probabilidad del Melate",
     "from": ["/mx/calculadora-isr.html", "/mx/declaracion-anual-isr.html", "/mx/matematicas/sacar-porcentaje.html"],
     "callout": "<b>Premios y probabilidad:</b> cuánto ISR se paga si ganas el Melate (1% o 21%) y la probabilidad exacta de cada premio →"},
    {"url": PAGES[3]['path'], "hub": "/mx/index.html", "after": "/mx/calculadora-incapacidad-maternidad-imss.html", "label": "Peso y talla del bebé",
     "from": ["/mx/embarazo/semanas-de-embarazo.html", "/mx/calculadora-incapacidad-maternidad-imss.html", "/mx/salud/imc.html"],
     "callout": "<b>Peso y talla del bebé:</b> su percentil y puntuación Z con las tablas de la OMS de la Cartilla →"},
]

ENGLISH = re.compile(r'\b(the|and|with|your|calculator|fever|oven|weather|vaccines?|schedule|weight|height|length|lottery|odds|prize|growth|chart|boys|girls|free|online)\b', re.I)


def node_files():
    os.makedirs(TMP, exist_ok=True)
    out = []
    for c in PAGES:
        js = "(function(){'use strict';\n" + COMMON3 + c['js'] + "\n})();"
        jp = os.path.join(TMP, 'js_' + c['path'].split('/')[-1].replace('.html', '.js'))
        open(jp, 'w').write("const module={exports:{}};\n" + js + "\nglobalThis.M=module.exports;")
        subprocess.run(['node', '--check', jp], check=True)
        out.append(jp)
    return out


if __name__ == '__main__':
    for c in PAGES:
        out = m1.build(c)
        s = open(out, encoding='utf-8').read().replace('"dateModified": "2026-12-24"', '"dateModified": "2026-12-25"')
        open(out, 'w', encoding='utf-8').write(s)
        body = re.sub(r'<script.*?</script>|<style.*?</style>', ' ', s.split('<body', 1)[1], flags=re.S)
        vis = re.sub(r'<[^>]+>', ' ', body)
        bad = [w for w in ENGLISH.findall(vis)]
        assert not bad, (c['path'], bad[:10])
        assert 'Coste' not in vis and 'coste' not in vis, c['path']
        assert not re.search(r'[\uac00-\ud7a3]', s.split('<body', 1)[1]), c['path']
    node_files()
    npj = os.path.join(REPO, 'build', 'new_pages.json')
    cur = json.load(open(npj, encoding='utf-8'))
    have = {p['url'] for p in cur}
    add = [p for p in NEW if p['url'] not in have]
    if add:
        cur += add
        json.dump(cur, open(npj, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('new_pages +', len(add))
