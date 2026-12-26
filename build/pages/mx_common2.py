"""México (/mx/) — 공용 분야 현지 도구 둘째 묶음 3개 (2026-12-24). 시안: /tmp/mx_common/PLAN.md 4~6번 (사용자 확인함). 첫 묶음과 같은 틀·같은 방식(build/pages/mx_common1.py 의 build() 를 그대로 씀).
4) /mx/matematicas/regla-de-tres.html     — 비례식(정비례·반비례), 공책 식 풀이 (분야 math)
5) /mx/matematicas/sacar-porcentaje.html  — 퍼센트 7가지(몇 %·X% 는 얼마·증감률·더하기 빼기·되돌리기·팁·이중 할인) (분야 math)
6) /mx/unidades/pies-a-metros.html        — 미국 단위 → 미터법(피트·인치·키·파운드·온스·갤런·컵·마일·제곱피트) (분야 conv). 화씨는 다음 묶음(7번).

공식 숫자 (2026-12-24 에 원문을 직접 열어 확인 — 주소는 각 쪽 '출처' 칸):
- NIST Handbook 44 (2024) 부록 C 5절·4절: 1 in = 2.54 cm, 1 ft = 0.3048 m, 1 yd = 0.9144 m, 1 mi = 1.609344 km, 1 lb = 453.59237 g, 1 ft² = 929.0304 cm² (모두 '정확히'),
  1 gal = 231 in³ (정확히) = 3.785411784 L, 1 oz = 28.349523125 g, 1 컵 = 8 액량 온스(정확히). 1959년 7월 1일 연방 관보(국제 피트 = 0.3048 m). 측량 피트는 2022-12-31 로 폐지.
  액량 온스 = 231/128 in³ = 29.5735295625 mL, 컵 = 236.5882365 mL (231 in³ × 16.387064 cm³ 에서 계산 — 위 정확값에서 나옴).
- NOM-008-SE-2021 (DOF 29/12/2023, 시행 26/06/2024, NOM-008-SCFI-2002 폐지 — platiica.economia.gob.mx): 고려 사항 = 일반 단위 체계가 유일한 공식·의무 단위,
  그 밖의 단위 사용 허용 안 함 / 5.2.4 표 7 = 같이 써도 되는 단위(리터 1 L = 1 dm³, 헥타르, 톤 등) / 6.2 = 소수점은 쉼표 또는 마침표, 세 자리씩 띄어 쓸 수 있음.
- SEP 새 멕시코 학교(nuevaescuelamexicana.sep.gob.mx) 중학 2학년 '정비례·반비례' 수업 쪽: 정비례 = 몫 일정, 반비례 = 곱 일정, 여러 양 비례; SEP 집에서 배우기(aprendeencasa) 중학 2학년: 비례 상수와 세 수 규칙.
- CONASAMI 결의 (DOF, sidof 5808309, 7/12/2026): 2027 최저임금 일반 지역 $348.12 (+10.5%), 북부 국경 $462.91 (+5.0%). sidof 5775534 (3/12/2025): 2026 일반 $315.04 (+13%), 국경 $440.87.
- PROFECO (mundialsocial.profeco.gob.mx, 4/07/2026): 팁은 자발적 사례, 의무 근거 없음, 업소가 요구하거나 계산서에 넣을 수 없음. 비율은 말하지 않음 → 쪽에서도 비율을 권하지 않음.
- 노동법(LFT) 제87조: 연말 상여 최소 15일치 임금.
예시 가격(또르띠야 1 kg $25, 휘발유 1 L $24.50, 집 1.8백만 페소 등)은 연습용이라고 쪽에 적음 — 실제 시세로 쓰지 않음.
python3 build/pages/mx_common2.py"""
import json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import mx_common1 as m1  # 같은 틀·build()·표·출처 칸

REPO, SITE, REV = m1.REPO, m1.SITE, m1.REV
table, faq_block, src_block = m1.table, m1.faq_block, m1.src_block
TMP = '/tmp/mxc2'

# 입력 읽기: 멕시코식(1,500.75)·쉼표 소수(0,75 / 1.500,75) 모두. 빈칸·글자는 NaN.
COMMON2 = r"""const $=id=>document.getElementById(id);
function pnum(v){let s=String(v==null?'':v).trim().replace(/[\s$%\u00a0]/g,'').replace(/[\u2212\u2013]/g,'-');if(!s)return NaN;
 const c=s.lastIndexOf(','),d=s.lastIndexOf('.');
 if(c>=0&&d>=0){s=c>d?s.replace(/\./g,'').replace(',','.'):s.replace(/,/g,'')}
 else if(c>=0){if(/^-?[1-9]\d{0,2}(,\d{3})+$/.test(s))s=s.replace(/,/g,'');else if(s.split(',').length===2)s=s.replace(',','.');else return NaN}
 else if((s.match(/\./g)||[]).length>1){if(/^-?\d{1,3}(\.\d{3})+$/.test(s))s=s.replace(/\./g,'');else return NaN}
 return /^-?(\d+\.?\d*|\.\d+)$/.test(s)?parseFloat(s):NaN}
const num=id=>{const e=typeof document==='undefined'?null:$(id);return e?pnum(e.value):NaN};
const fix0=x=>Object.is(x,-0)||Math.abs(x)<1e-12?0:x;
const F=(x,d=2)=>Number(fix0(x)).toLocaleString('es-MX',{minimumFractionDigits:d,maximumFractionDigits:d});
const G=(x,d=4)=>Number(fix0(Math.round(x*1e10)/1e10)).toLocaleString('es-MX',{maximumFractionDigits:d});
const M=x=>(x<0?'−':'')+'$'+F(Math.abs(x),2);
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const kv=rows=>'<div class="kv">'+rows.map(r=>'<div class="'+(r[2]||'')+'">'+r[0]+'</div><div class="'+(r[2]||'')+'">'+r[1]+'</div>').join('')+'</div>';
const big=(l,v,s)=>'<div class="big"><span>'+l+'</span><b>'+v+'</b>'+(s?'<em>'+s+'</em>':'')+'</div>';
const note=t=>'<p class="note">'+t+'</p>';
"""
m1.COMMON_JS = COMMON2

EXTRA_CSS = ('<style>.mxc-nb{display:grid;grid-template-columns:minmax(0,1fr) auto minmax(0,1fr);gap:6px 10px;align-items:center;margin:12px 0;padding:12px 14px;border-radius:12px;'
             'background:#F5F6FE;border:1px dashed #C9CDF3;font-size:15px}.mxc-nb div{min-width:0;overflow-wrap:anywhere}.mxc-nb b{font-weight:600}.mxc-nb .ar{color:#6D5BD0;font-weight:600}'
             '.mxc-nb .x{color:#4338CA}.mxc-op{font-size:14.5px;line-height:1.55;margin:8px 0;padding:8px 12px;border-left:3px solid #8B5CF6;background:#FAFAFF;overflow-wrap:anywhere}'
             '.mxc-tb{width:100%;border-collapse:collapse;font-size:14px;margin:10px 0}.mxc-tb td{padding:5px 8px;border-bottom:1px solid #E6E8FB}.mxc-tb td:last-child{text-align:right;font-weight:500}'
             '.mxc-xb{display:block;font-size:22px;font-weight:600;color:#4338CA;padding:6px 0}</style>')

F2 = lambda x: f'{x:,.2f}'
M = lambda x: '$' + F2(round(x + 1e-9, 2))  # 반올림을 JS(toLocaleString)와 같게 (244.375 → 244.38)


def G(x, d=4):
    """JS 의 G() 와 같게: 소수 d 자리까지, 끝의 0 없앰, 천 단위 쉼표"""
    s = f'{round(x + (1e-9 if x >= 0 else -1e-9), d):,.{d}f}'
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s


PAGES = []

# ══════════════════════════════════════════════ 4) Regla de tres ══════════════════════════════════════════════
def r3(a, b, c, mo):
    if mo == 'i':
        return None if c == 0 else a * b / c
    return None if a == 0 else b * c / a


assert r3(1, 25, .75, 'd') == 18.75 and r3(4, 15, 6, 'i') == 10 and r3(60, 1800000, 75, 'd') == 2250000
assert abs(r3(24.5, 1, 500, 'd') - 20.408163) < 1e-6
COMP = 8 * (5 / 2) * (3 / 6)  # 3 albañiles, 2 bardas, 8 días → 6 albañiles, 5 bardas
assert COMP == 10

R4_FAQ = [
    ("¿Cómo sé si una regla de tres es directa o inversa?",
     "Imagina que duplicas el primer dato. Si el segundo también se duplica (el doble de kilos cuesta el doble), es directa. Si el segundo se reduce a la mitad (el doble de albañiles tarda la mitad de días), es inversa. Si no pasa ninguna de las dos cosas, no hay proporción y la regla de tres no aplica."),
    ("¿Cuánto cuestan 750 gramos de tortilla si el kilo está en 25 pesos?",
     "Es directa: 750 g son 0.75 kg, y 25 × 0.75 ÷ 1 = 18.75 pesos. El precio de 25 pesos es solo para el ejemplo; pon el de tu tortillería y la cuenta se ajusta sola."),
    ("¿Cuántos litros me da la bomba con 500 pesos?",
     f"Divide lo que pagas entre el precio por litro. Si el litro está en 24.50 pesos, con 500 pesos te tocan 500 × 1 ÷ 24.50 = {G(500 / 24.5, 2)} litros. En la calculadora escribe A = 24.50 (pesos), B = 1 (litro) y C = 500."),
    ("¿Cómo se hace la regla de tres inversa paso a paso?",
     "Acomoda los datos en dos columnas igual que en la directa. Luego multiplica los dos datos del mismo renglón que ya conoces (4 albañiles × 15 días = 60) y divide ese producto entre el dato nuevo (60 ÷ 6 = 10 días). El producto de cada renglón siempre debe dar lo mismo."),
    ("¿Qué es la regla de tres compuesta?",
     f"Es cuando hay más de dos magnitudes, por ejemplo albañiles, bardas y días. Se resuelve como varias reglas de tres simples seguidas: si 3 albañiles levantan 2 bardas en 8 días, para 5 bardas harían falta 20 días (directa) y, con 6 albañiles, {G(COMP)} días (inversa)."),
    ("¿Qué pasa si uno de los datos es cero?",
     "En la directa el dato A no puede ser cero, porque tendrías que dividir entre cero; en la inversa el que no puede ser cero es el dato nuevo C. Si C vale cero en una directa, el resultado es cero: cero kilos de tortilla cuestan cero pesos."),
    ("¿Puedo escribir los decimales con coma?",
     "Sí. La norma mexicana de unidades acepta coma o punto como signo decimal, así que 0,75 y 0.75 se leen igual. Lo único que tomamos como miles es una coma seguida de tres cifras, como en 1,500, que es la forma en que se escriben los precios en México."),
]

R4_FORM = EXTRA_CSS + '''<form class="card" id="form" onsubmit="return false"><h2>Tus datos</h2>
<label class="f"><span>Tipo de relación</span><select id="mo"><option value="d">Directa: más da más</option><option value="i">Inversa: más da menos</option></select></label>
<div class="mxc-q" id="qx"><button type="button" data-k="tor">Tortillas por kilo</button><button type="button" data-k="gas">Gasolina por litro</button><button type="button" data-k="rec">Receta</button><button type="button" data-k="m2">Precio por m²</button><button type="button" data-k="alb">Albañiles y días</button></div>
<fieldset class="mxc-fs"><legend>Lo que ya sabes</legend><div class="mxc-row">
<label class="f"><span>Cantidad A</span><input id="a" inputmode="decimal" value="1"></label>
<label class="f"><span>Le corresponde B</span><input id="b" inputmode="decimal" value="25"></label></div></fieldset>
<fieldset class="mxc-fs"><legend>Lo que buscas</legend><div class="mxc-row">
<label class="f"><span>Nueva cantidad C</span><input id="c" inputmode="decimal" value="0.75"></label>
<div class="f"><span>Le corresponde</span><b class="mxc-xb">x</b></div></div></fieldset>
<div class="mxc-row"><label class="f"><span>Unidad de A y C</span><input id="ua" value="kg" maxlength="24"></label>
<label class="f"><span>Unidad de B</span><input id="ub" value="pesos" maxlength="24"></label></div>
<small style="display:block;color:var(--muted);font-size:12.5px">Decimales con punto (0.75) o con coma (0,75). Una coma seguida de tres cifras, como 1,500, se lee como miles.</small></form>'''

R4_JS = r"""
const EX={tor:['d','1','25','0.75','kg','pesos'],gas:['d','1','24.50','40','litros','pesos'],rec:['d','4','300','10','porciones','g de harina'],m2:['d','60','1,800,000','75','m²','pesos'],alb:['i','4','15','6','albañiles','días']};
function model(a,b,c,mo){if(![a,b,c].every(Number.isFinite))return {err:'falta'};
 if(mo==='i'){if(c===0)return {err:'c0'};const k=a*b;return {x:k/c,k,mo}}
 if(a===0)return {err:'a0'};const k=b/a;return {x:k*c,k,mo}}
if(typeof window==='undefined'){module.exports={model,pnum};return}
function calc(){const mo=$('mo').value,a=num('a'),b=num('b'),c=num('c'),ua=esc($('ua').value.trim()||'unidades'),ub=esc($('ub').value.trim()||'unidades');
 const r=model(a,b,c,mo);
 if(r.err==='falta')return note('Escribe los tres datos: A, B y C. Puedes usar punto o coma decimal.');
 if(r.err==='a0')return note('Con A = 0 la regla de tres directa no se puede hacer: tendrías que dividir entre cero. Revisa el dato A.');
 if(r.err==='c0')return note('En la inversa la nueva cantidad C no puede ser 0: tendrías que dividir entre cero (cero albañiles nunca terminan la obra).');
 let h=big('x =',G(r.x)+' '+ub,'lo que corresponde a '+G(c)+' '+ua+' · regla de tres '+(mo==='d'?'directa':'inversa'));
 h+='<div class="mxc-nb"><div><b>'+G(a)+'</b> '+ua+'</div><div class="ar">→</div><div><b>'+G(b)+'</b> '+ub+'</div><div><b>'+G(c)+'</b> '+ua+'</div><div class="ar">→</div><div><b class="x">x</b> = <b>'+G(r.x)+'</b> '+ub+'</div></div>';
 if(mo==='d'){h+='<p class="mxc-op">x = ('+G(b)+' × '+G(c)+') ÷ '+G(a)+' = '+G(b*c)+' ÷ '+G(a)+' = <b>'+G(r.x)+'</b></p>';
  h+=kv([['Valor unitario (B ÷ A)',G(r.k,6)+' '+ub+' / '+ua],['Comprobación',c!==0?G(r.x)+' ÷ '+G(c)+' = '+G(r.x/c,6)+', igual que el valor unitario':'con C = 0 el resultado es 0'],['Regla','Multiplica en cruz y divide entre A','t']])}
 else{h+='<p class="mxc-op">x = ('+G(a)+' × '+G(b)+') ÷ '+G(c)+' = '+G(r.k)+' ÷ '+G(c)+' = <b>'+G(r.x)+'</b></p>';
  h+=kv([['Constante (A × B)',G(r.k,6)],['Comprobación',G(c)+' × '+G(r.x)+' = '+G(c*r.x,6)+', el mismo producto'],['Regla','Multiplica en línea y divide entre C','t']])}
 if(a<0||b<0||c<0)h+=note('Hay un número negativo. La cuenta se puede hacer, pero en compras, recetas o distancias las cantidades son positivas: revisa el signo.');
 if(mo==='i'&&r.k===0)h+=note('Con un producto A × B igual a 0 la relación inversa no tiene sentido práctico. Revisa los datos.');
 const o=model(a,b,c,mo==='d'?'i':'d');if(!o.err)h+=note('Si la relación fuera '+(mo==='d'?'inversa':'directa')+', saldría '+G(o.x)+' '+ub+'. Quédate con la que tenga sentido: más '+ua+' ¿dan más o menos '+ub+'?');
 return h}
const run=()=>{try{$('out').innerHTML=calc()}catch(err){console.error(err)}};
$('qx').addEventListener('click',e=>{const t=e.target.closest('button');if(!t)return;const v=EX[t.dataset.k];$('mo').value=v[0];['a','b','c','ua','ub'].forEach((k,i)=>{$(k).value=v[i+1]});run()});
$('form').addEventListener('input',run);$('form').addEventListener('change',run);run();"""

tbl_cual = table(['Situación', 'Al duplicar el primero…', 'Tipo'], [
    ['Kilos de tortilla y lo que pagas', 'pagas el doble', 'Directa'],
    ['Litros de gasolina y pesos en la bomba', 'pagas el doble', 'Directa'],
    ['Porciones de una receta y gramos de harina', 'usas el doble de harina', 'Directa'],
    ['Metros cuadrados y precio, con el mismo precio por metro', 'el precio se duplica', 'Directa'],
    ['Albañiles y días para terminar una barda', 'tardan la mitad', 'Inversa'],
    ['Velocidad en carretera y horas de viaje', 'llegas en la mitad del tiempo', 'Inversa'],
    ['Llaves abiertas y tiempo para llenar el tinaco', 'se llena en la mitad', 'Inversa'],
    ['Kilómetros en taxi con banderazo y lo que cobra', 'no llega al doble (el banderazo no cambia)', 'No es proporcional'],
    ['Lado de un cuadrado y su área', 'el área se multiplica por cuatro', 'No es proporcional'],
])
rec_rows = [[f'{p} porciones', f'{G(r3(4, 300, p, "d"))} g', (lambda e: f'{G(e)} pieza' + ('' if e == 1 else 's'))(r3(4, 2, p, "d")), f'{G(r3(4, 250, p, "d"))} ml'] for p in (2, 4, 6, 10, 12)]

R4_ART = f'''<p><b>En corto:</b> en la regla de tres directa multiplicas en cruz y divides entre el dato que queda: x = B × C ÷ A. En la inversa multiplicas los dos datos del mismo renglón y divides entre el dato nuevo: x = A × B ÷ C. Antes de hacer la cuenta, decide cuál de las dos es: si al duplicar una cantidad la otra también se duplica, es directa; si baja a la mitad, es inversa.</p>
<h2 id="cual">¿Directa o inversa? La prueba del doble</h2>
<p>El error más común en la tarea no es la multiplicación, sino elegir el tipo de regla. Pregúntate qué pasaría con el segundo dato si el primero fuera el doble:</p>
{tbl_cual}
<p>En las dos últimas filas no hay proporción: el taxi cobra un banderazo fijo más los kilómetros, y el área crece con el cuadrado del lado. Ahí la regla de tres da un resultado equivocado aunque la cuenta esté bien hecha.</p>
<h2 id="cuaderno">Cómo se escribe en el cuaderno</h2>
<p>En secundaria el tema aparece como proporcionalidad directa e inversa. Las fichas de 2.º grado de la Nueva Escuela Mexicana lo explican así: en la directa el cociente entre los valores que se corresponden se mantiene igual (la constante de proporcionalidad), y en la inversa lo que se mantiene igual es el producto. La regla de tres es la forma corta de usar esa constante.</p>
<ol><li>Escribe dos columnas, cada una con una sola unidad: a la izquierda kilos, a la derecha pesos (o albañiles y días).</li>
<li>En el primer renglón pon los dos datos que ya conoces; en el segundo, el dato nuevo y una <b>x</b> donde va lo que buscas.</li>
<li><b>Directa:</b> multiplica el dato de la derecha de arriba por el de la izquierda de abajo (en diagonal) y divide entre el que sobra.</li>
<li><b>Inversa:</b> multiplica los dos datos de arriba (en línea) y divide entre el dato de abajo.</li>
<li>Comprueba: en la directa, x entre C debe dar el mismo valor unitario que B entre A; en la inversa, C por x debe dar el mismo producto que A por B.</li></ol>
<p>La calculadora de arriba muestra justo eso: el acomodo en dos renglones, la operación con tus números y la comprobación.</p>
<h2 id="ejemplos">Ejemplos con cosas de todos los días</h2>
<p>Los precios de estos ejemplos son para practicar; cambia cada uno por el que veas en la tortillería, la gasolinera o el anuncio.</p>
<h3>Tortillas por kilo</h3>
<p>Si el kilo de tortilla está en 25 pesos y te piden tres cuartos, 1 kg → 25 pesos y 0.75 kg → x. Directa: x = 25 × 0.75 ÷ 1 = 18.75 pesos. Si pagas con un billete de 50, con la misma regla sabes cuánto alcanza: 50 × 1 ÷ 25 = 2 kilos.</p>
<h3>Gasolina por litro</h3>
<p>Con el litro a 24.50 pesos, 40 litros cuestan 24.50 × 40 ÷ 1 = 980 pesos. Al revés, si le dices al despachador «póngame 500», te tocan 500 × 1 ÷ 24.50 = {G(500 / 24.5, 2)} litros. Para saber cuánto gastas en todo un viaje, con el rendimiento de tu carro, usa la <a href="/mx/calculadora-gasto-gasolina.html">calculadora de gasto de gasolina</a>.</p>
<h3>Recetas para más o menos personas</h3>
<p>Una receta de hot cakes para 4 porciones que pide 300 g de harina, 2 huevos y 250 ml de leche se escala con una directa por ingrediente:</p>
{table(['Porciones', 'Harina', 'Huevos', 'Leche'], rec_rows)}
<p>Si un resultado sale con decimales, como 1.5 huevos, redondea a lo que se pueda medir en tu cocina.</p>
<h3>Precio por metro cuadrado</h3>
<p>Si un departamento de 60 m² se anuncia en 1,800,000 pesos, el metro cuadrado sale en 1,800,000 ÷ 60 = 30,000 pesos. Uno de 75 m² en el mismo edificio, al mismo precio por metro, costaría 1,800,000 × 75 ÷ 60 = 2,250,000 pesos. Sirve para comparar anuncios; el precio real depende del piso, la vista y el estacionamiento. Para la mensualidad de un crédito ve a <a href="/mx/credito-hipotecario.html">crédito hipotecario</a>.</p>
<h3>Albañiles y días (inversa)</h3>
<p>Si 4 albañiles terminan una barda en 15 días, 6 albañiles trabajando al mismo ritmo la terminan en 4 × 15 ÷ 6 = 10 días. El producto 4 × 15 = 60 «días de trabajo» se reparte entre más gente. Lo mismo pasa en carretera: un tramo que haces en 3 horas a 80 km/h lo haces en 80 × 3 ÷ 120 = 2 horas a 120 km/h.</p>
<h2 id="compuesta">Regla de tres compuesta</h2>
<p>Cuando intervienen tres o más magnitudes, se encadenan reglas simples cambiando un dato a la vez. Ejemplo: 3 albañiles levantan 2 bardas en 8 días. ¿Cuántos días tardan 6 albañiles en levantar 5 bardas?</p>
<ul><li>Primero cambia las bardas (directa, más bardas, más días): 8 × 5 ÷ 2 = 20 días con 3 albañiles.</li>
<li>Después cambia los albañiles (inversa, más gente, menos días): 3 × 20 ÷ 6 = {G(COMP)} días.</li></ul>
<p>En una sola línea: x = 8 × (5 ÷ 2) × (3 ÷ 6) = {G(COMP)}. Cada fracción se pone «derecha» si la relación es directa y «volteada» si es inversa.</p>
<h2 id="porcentaje">Regla de tres con porcentajes</h2>
<p>Un porcentaje es una regla de tres directa donde el total vale 100. Si una cuenta de 850 pesos es el 100%, el 15% es 850 × 15 ÷ 100 = 127.50 pesos. Para porcentajes de aumento, descuentos dobles o la propina entre varios, usa la página de <a href="/mx/matematicas/sacar-porcentaje.html">sacar porcentaje</a>, que ya trae esas fórmulas armadas.</p>
<h2 id="escuela">Calificaciones y exámenes</h2>
<p>Pasar aciertos a calificación también es una directa: si el examen tiene 120 reactivos y sacaste 90, sobre 10 es 90 × 10 ÷ 120 = 7.5. La <a href="/mx/calculadora-aciertos-examen-admision.html">calculadora de aciertos</a> lo hace con tu examen de admisión, y la de <a href="/mx/calculadora-promedio-bachillerato.html">promedio de bachillerato</a> junta todas tus materias.</p>
<h2 id="decimal">¿Punto o coma decimal?</h2>
<p>En México los precios se escriben con punto decimal y coma de miles (1,800,000.50), pero en la escuela y en otros países se ve 0,75. La NOM-008-SE-2021 acepta los dos signos decimales. Aquí puedes escribir de las dos formas: 0,75 se lee como tres cuartos y 1,500 como mil quinientos.</p>
{faq_block(R4_FAQ)}
{src_block([
    ('SEP, Nueva Escuela Mexicana — Proporcionalidad directa e inversa (ficha de clase, secundaria 2.º grado)', 'https://nuevaescuelamexicana.sep.gob.mx/contenido/coleccion/proporcionalidad-directa-e-inversa-4/', 'Constante de proporcionalidad: cociente constante en la directa, producto constante en la inversa; proporcionalidad múltiple. Consultado el ' + REV),
    ('SEP, Aprende en Casa — Matemáticas, segundo de secundaria (proporcionalidad)', 'https://aprendeencasa.sep.gob.mx/multimedia/RSC/Documento/202009/202009-RSC-hoowk7d4Uj-SEGUNDODESECUNDARIAMARTES08DESEPTIEMBREMATEMATICAS.pdf', 'Valores faltantes en proporcionalidad directa con constante natural, fraccionaria o decimal; regla de tres. Consultado el ' + REV),
    ('NOM-008-SE-2021, Sistema general de unidades de medida (DOF 29/12/2023)', 'https://sidof.segob.gob.mx/notas/docFuente/5713228', 'Numeral 6.2: el signo decimal puede ser coma o punto. Consultado el ' + REV),
], f'Revisado el {REV}. Los precios de los ejemplos son ilustrativos y no son precios oficiales.')}'''

PAGES.append(dict(
    path='/mx/matematicas/regla-de-tres.html', cat_name='Matemáticas y estadística', cat_url='/mx/categoria/matematicas-y-estadistica.html', appcat='EducationalApplication',
    title='Regla de tres: directa e inversa, con el procedimiento paso a paso',
    desc='Escribe tres datos y obtén el cuarto con la regla de tres directa o inversa, con la operación como en el cuaderno: tortillas por kilo, gasolina por litro, recetas, precio por m² y albañiles.',
    h1='Regla de <b>tres</b>', h1_txt='Regla de tres', flag='Secundaria',
    badge='DIRECTA · INVERSA · PASO A PASO',
    sub='Pon los tres datos que conoces, elige si la relación es directa o inversa y te damos el que falta, con la operación escrita como en el cuaderno.',
    form=R4_FORM, js=R4_JS, art=R4_ART, faq=R4_FAQ, must='id="ua"',
    foot=f'Procedimiento de proporcionalidad directa e inversa (SEP). Revisado el {REV}.'))

# ══════════════════════════════════════════════ 5) Sacar porcentaje ══════════════════════════════════════════════
SM26, SM27, SMF26, SMF27 = 315.04, 348.12, 440.87, 462.91
up27 = (SM27 - SM26) / SM26 * 100
upF = (SMF27 - SMF26) / SMF26 * 100
assert abs(up27 - 10.50) < 0.01 and abs(upF - 5.0) < 0.01
SUELDO = 12000
dd = lambda d1, d2: (1 - (1 - d1 / 100) * (1 - d2 / 100)) * 100
assert abs(dd(30, 20) - 44) < 1e-9 and 2000 * .7 * .8 == 1120
AGU = 15 / 365 * 100
tip_rows = [[f'{p}%', M(850 * p / 100), M(850 * (1 + p / 100)), M(850 * (1 + p / 100) / 4)] for p in (10, 15, 20)]
dd_rows = [[f'{a}% + {b}%', f'{a + b}%', f'{G(dd(a, b), 2)}%', M(1000 * (1 - a / 100) * (1 - b / 100))] for a, b in ((20, 10), (30, 20), (40, 10), (50, 20), (50, 50))]

R5_FAQ = [
    ("¿Cuánto es el 15% de 500 pesos?",
     "75 pesos: 500 × 15 ÷ 100 = 75. Para sacarlo de cabeza, el 10% de 500 es 50 (recorres el punto un lugar) y la mitad de eso, 25, es el 5%; juntos dan 75."),
    ("¿Cómo saco un porcentaje con la calculadora del celular?",
     "Multiplica la cantidad por el porcentaje escrito como decimal: el 15% es 0.15, así que 500 × 0.15 = 75. Muchas calculadoras también aceptan 500 × 15 %. Para saber qué porcentaje es una cantidad de otra, divide la parte entre el total y multiplica por 100."),
    ("¿Cuánto subió el salario mínimo para 2027?",
     f"Según la resolución de la Conasami del 7 de diciembre de 2026, en la zona general pasa de {M(SM26)} a {M(SM27)} diarios: ({M(SM27)} − {M(SM26)}) ÷ {M(SM26)} × 100 = {G(up27, 2)}%. En la Zona Libre de la Frontera Norte sube de {M(SMF26)} a {M(SMF27)}, un {G(upF, 1)}%. Rige desde el 1 de enero de 2027."),
    ("¿Cuánto dejar de propina en un restaurante en México?",
     "La Profeco recuerda que la propina es una gratificación voluntaria: ninguna ley fija un porcentaje y el negocio no puede exigirla ni sumarla a la cuenta sin que tú lo aceptes. Si decides dejarla, aquí sacas el monto y cuánto pone cada quien: el 10% de una cuenta de 850 pesos son 85 y el 15%, 127.50."),
    ("¿Un 30% más 20% adicional es un 50% de descuento?",
     "No. El segundo descuento se aplica sobre el precio ya rebajado: 2,000 pesos con 30% quedan en 1,400, y el 20% de 1,400 deja 1,120. En total ahorraste 880 pesos, que es el 44%, no el 50%."),
    ("¿Cómo saco el porcentaje de aumento de mi sueldo?",
     "Resta tu sueldo anterior al nuevo y divide la diferencia entre el sueldo anterior; luego multiplica por 100. Si ganabas 12,000 al mes y ahora 13,260, la diferencia es 1,260 y 1,260 ÷ 12,000 × 100 = 10.5%."),
    ("¿Cómo calculo un porcentaje en Excel o en Google Sheets?",
     "Para el 15% de lo que hay en A2 escribe =A2*15%. Para saber qué porcentaje es A2 de B2 usa =A2/B2 y dale formato de porcentaje. Para el cambio entre un valor viejo en A2 y uno nuevo en B2, =(B2-A2)/A2."),
    ("¿Qué porcentaje de mi sueldo del año es el aguinaldo mínimo?",
     f"La Ley Federal del Trabajo (art. 87) marca al menos 15 días de salario. Quince días de un año de 365 son {G(AGU, 2)}% de lo que ganas en el año. Para el monto exacto con tu sueldo y tus días trabajados está la <a href=\"/mx/aguinaldo/\">calculadora de aguinaldo</a>."),
]

R5_FORM = EXTRA_CSS + '''<form class="card" id="form" onsubmit="return false"><h2>Tus datos</h2>
<label class="f"><span>¿Qué quieres saber?</span><select id="mo">
<option value="de">¿Cuánto es el X% de una cantidad?</option><option value="que">¿Qué porcentaje es una cantidad de otra?</option>
<option value="cam">¿Cuánto subió o bajó, en porcentaje?</option><option value="apl">Sumar o restar un porcentaje</option>
<option value="ori">¿Cuánto era antes del aumento o del descuento?</option><option value="pro">Propina y cuenta entre varios</option>
<option value="dd">Descuento sobre descuento</option></select></label>
<div id="b_de" class="mxc-row"><label class="f"><span>Porcentaje (%)</span><input id="p1" inputmode="decimal" value="15"></label><label class="f"><span>Cantidad</span><input id="q1" inputmode="decimal" value="500"></label></div>
<div id="b_que" class="mxc-row mxc-hide"><label class="f"><span>Parte</span><input id="x2" inputmode="decimal" value="45"></label><label class="f"><span>Total</span><input id="y2" inputmode="decimal" value="60"></label></div>
<div id="b_cam" class="mxc-row mxc-hide"><label class="f"><span>Valor de antes</span><input id="a3" inputmode="decimal" value="315.04"></label><label class="f"><span>Valor de ahora</span><input id="b3" inputmode="decimal" value="348.12"></label></div>
<div id="b_apl" class="mxc-hide"><div class="mxc-row"><label class="f"><span>Cantidad</span><input id="y4" inputmode="decimal" value="12,000"></label><label class="f"><span>Porcentaje (%)</span><input id="p4" inputmode="decimal" value="10.5"></label></div>
<label class="f"><span>Operación</span><select id="s4"><option value="1">Sumar (aumento)</option><option value="-1">Restar (descuento)</option></select></label></div>
<div id="b_ori" class="mxc-hide"><div class="mxc-row"><label class="f"><span>Cantidad final</span><input id="f5" inputmode="decimal" value="348.12"></label><label class="f"><span>Porcentaje (%)</span><input id="p5" inputmode="decimal" value="10.5"></label></div>
<label class="f"><span>Lo que se aplicó</span><select id="s5"><option value="1">Un aumento</option><option value="-1">Un descuento</option></select></label></div>
<div id="b_pro" class="mxc-hide"><div class="mxc-row"><label class="f"><span>Total de la cuenta ($)</span><input id="c6" inputmode="decimal" value="850"></label><label class="f"><span>Propina (%)</span><input id="p6" inputmode="decimal" value="10"></label><label class="f"><span>Personas</span><input id="n6" inputmode="numeric" value="4"></label></div>
<div class="mxc-q" id="qp"><button type="button" data-v="10">10%</button><button type="button" data-v="15">15%</button><button type="button" data-v="20">20%</button></div></div>
<div id="b_dd" class="mxc-hide"><div class="mxc-row"><label class="f"><span>Precio de etiqueta ($)</span><input id="pr7" inputmode="decimal" value="2,000"></label><label class="f"><span>Primer descuento (%)</span><input id="d7" inputmode="decimal" value="30"></label><label class="f"><span>Descuento adicional (%)</span><input id="e7" inputmode="decimal" value="20"></label></div></div>
<small style="display:block;color:var(--muted);font-size:12.5px">Decimales con punto o con coma (10.5 o 10,5). Una coma seguida de tres cifras, como 12,000, se lee como miles.</small></form>'''

R5_JS = r"""
const MODES=['de','que','cam','apl','ori','pro','dd'];
function model(mo,v){const f=Number.isFinite;
 switch(mo){
 case 'de':if(!f(v.p)||!f(v.q))return {err:'falta'};return {r:v.q*v.p/100};
 case 'que':if(!f(v.x)||!f(v.y))return {err:'falta'};if(v.y===0)return {err:'y0'};return {r:v.x/v.y*100};
 case 'cam':if(!f(v.a)||!f(v.b))return {err:'falta'};if(v.a===0)return {err:'a0'};return {r:(v.b-v.a)/Math.abs(v.a)*100,d:v.b-v.a};
 case 'apl':if(!f(v.y)||!f(v.p))return {err:'falta'};return {d:v.y*v.p/100,r:v.y*(1+v.s*v.p/100)};
 case 'ori':if(!f(v.f)||!f(v.p))return {err:'falta'};if(1+v.s*v.p/100===0)return {err:'p100'};{const o=v.f/(1+v.s*v.p/100);return {r:o,d:v.f-o,naive:v.f*(1-v.s*v.p/100)}}
 case 'pro':if(!f(v.c)||!f(v.p))return {err:'falta'};{const n=f(v.n)?Math.round(v.n):1;if(n<1)return {err:'n'};const t=v.c*v.p/100;return {t,tot:v.c+t,per:(v.c+t)/n,perT:t/n,n}}
 case 'dd':if(!f(v.pr)||!f(v.d1)||!f(v.d2))return {err:'falta'};if(v.d1<0||v.d1>100||v.d2<0||v.d2>100)return {err:'rango'};
  {const mid=v.pr*(1-v.d1/100),fin=mid*(1-v.d2/100);return {mid,fin,ahorro:v.pr-fin,eq:(1-(1-v.d1/100)*(1-v.d2/100))*100,suma:v.d1+v.d2}}}
 return {err:'modo'}}
if(typeof window==='undefined'){module.exports={model,pnum};return}
const P=x=>G(x,2)+'%';
const ERR={falta:'Escribe las dos cantidades. Puedes usar punto o coma decimal.',y0:'El total no puede ser 0: no se puede dividir entre cero.',a0:'El valor de antes no puede ser 0: un cambio desde cero no tiene porcentaje.',p100:'Un descuento del 100% deja todo en 0, así que no se puede saber el precio de antes.',n:'Las personas deben ser 1 o más.',rango:'Cada descuento debe estar entre 0% y 100%.'};
function calc(){const mo=$('mo').value;MODES.forEach(m=>$('b_'+m).classList.toggle('mxc-hide',m!==mo));
 const v={p:num(mo==='de'?'p1':mo==='apl'?'p4':mo==='ori'?'p5':'p6'),q:num('q1'),x:num('x2'),y:num(mo==='apl'?'y4':'y2'),a:num('a3'),b:num('b3'),s:+$(mo==='ori'?'s5':'s4').value,f:num('f5'),c:num('c6'),n:num('n6'),pr:num('pr7'),d1:num('d7'),d2:num('e7')};
 const r=model(mo,v);if(r.err)return note(ERR[r.err]||'Revisa los datos.');let h='';
 if(mo==='de'){h=big('El '+P(v.p)+' de '+G(v.q,2),G(r.r,2),'operación: '+G(v.q,2)+' × '+G(v.p,4)+' ÷ 100');
  h+='<table class="mxc-tb">'+[5,10,15,20,25,30,50].map(p=>'<tr><td>'+p+'% de '+G(v.q,2)+'</td><td>'+G(v.q*p/100,2)+'</td></tr>').join('')+'</table>';
  h+=note('Para el IVA del 16% con desglose y precio sin IVA usa la <a href="/mx/calculadora-iva.html">calculadora de IVA</a>.')}
 else if(mo==='que'){h=big(G(v.x,2)+' de '+G(v.y,2)+' es el',P(r.r),'operación: '+G(v.x,2)+' ÷ '+G(v.y,2)+' × 100');
  h+=kv([['Lo que falta para el 100%',G(v.y-v.x,2)+' ('+P(100-r.r)+')'],['Como fracción decimal',G(r.r/100,6)]]);if(r.r>100)h+=note('La parte es mayor que el total, por eso pasa de 100%.')}
 else if(mo==='cam'){h=big(r.d>=0?'Subió':'Bajó',P(Math.abs(r.r)),'de '+G(v.a,2)+' a '+G(v.b,2)+' · diferencia '+(r.d>=0?'+':'−')+G(Math.abs(r.d),2));
  h+='<p class="mxc-op">('+G(v.b,2)+' − '+G(v.a,2)+') ÷ '+G(Math.abs(v.a),2)+' × 100 = <b>'+(r.r<0?'−':'')+P(Math.abs(r.r))+'</b></p>';
  if(v.a<0)h+=note('El valor de antes es negativo: tomamos su valor absoluto para que una mejora salga como aumento.');
  if(r.r<0)h+=note('Ojo: si algo baja un '+P(-r.r)+', para regresar al valor de antes tendría que subir un '+(r.r>-100?P(-r.r/(1+r.r/100)):'—')+', no lo mismo.')}
 else if(mo==='apl'){const sg=v.s>0?'+':'−';h=big(G(v.y,2)+' '+sg+' '+P(v.p),G(r.r,2),(v.s>0?'aumento':'descuento')+' de '+G(r.d,2));
  h+='<p class="mxc-op">'+G(v.y,2)+' × (1 '+sg+' '+G(v.p/100,6)+') = '+G(v.y,2)+' × '+G(1+v.s*v.p/100,6)+' = <b>'+G(r.r,2)+'</b></p>'}
 else if(mo==='ori'){h=big('Antes era',G(r.r,2),(v.s>0?'antes del aumento':'antes del descuento')+' del '+P(v.p));
  h+='<p class="mxc-op">'+G(v.f,2)+' ÷ '+G(1+v.s*v.p/100,6)+' = <b>'+G(r.r,2)+'</b></p>';
  h+=note('Error común: '+(v.s>0?'restar':'sumar')+' el '+P(v.p)+' a '+G(v.f,2)+' da '+G(r.naive,2)+', que no es el valor de antes. Para quitar el IVA de un precio hay una guía aparte: <a href="/mx/iva/como-quitar-el-iva-a-un-precio.html">cómo quitar el IVA</a>.')}
 else if(mo==='pro'){h=big('Propina del '+P(v.p),M(r.t),'total con propina '+M(r.tot));
  h+=kv([['Cuenta',M(v.c)],['Propina',M(r.t)],['Total',M(r.tot),'t'],['Personas',String(r.n)],['Cada quien paga',M(r.per),'t'],['De eso, propina por persona',M(r.perT)]]);
  h+=note('La propina es voluntaria (Profeco): el restaurante no puede cobrarla sin que la aceptes.')}
 else if(mo==='dd'){h=big('Pagas',M(r.fin),'ahorras '+M(r.ahorro)+' · descuento real '+P(r.eq));
  h+=kv([['Precio de etiqueta',M(v.pr)],['Con el primer '+P(v.d1),M(r.mid)],['Con el '+P(v.d2)+' adicional',M(r.fin),'t'],['Descuento total real',P(r.eq)],['Si sumaras los porcentajes',P(r.suma)+' (no es correcto)']]);
  h+='<p class="mxc-op">1 − (1 − '+G(v.d1/100,4)+') × (1 − '+G(v.d2/100,4)+') = <b>'+P(r.eq)+'</b></p>'}
 return h}
const run=()=>{try{$('out').innerHTML=calc()}catch(err){console.error(err)}};
$('qp').addEventListener('click',e=>{const t=e.target.closest('button');if(!t)return;$('p6').value=t.dataset.v;run()});
$('form').addEventListener('input',run);$('form').addEventListener('change',run);run();"""

R5_ART = f'''<p><b>En corto:</b> el X% de una cantidad es cantidad × X ÷ 100 (el 15% de 500 es 75). Qué porcentaje es una parte de un total es parte ÷ total × 100 (45 de 60 es 75%). Cuánto subió algo, en porcentaje, es (valor nuevo − valor de antes) ÷ valor de antes × 100. Arriba eliges cuál necesitas y ves la operación con tus números.</p>
<h2 id="de">Cuánto es el X% de una cantidad</h2>
<p>Es la pregunta más buscada: «cuánto es el 20% de 1,500», «el 30% de 800». Se multiplica la cantidad por el porcentaje y se divide entre 100, o se multiplica por el porcentaje en decimal (20% = 0.20). El 20% de 1,500 es 300 y el 30% de 800 es 240.</p>
<p>Truco para hacerlo de memoria: el 10% se obtiene recorriendo el punto decimal un lugar a la izquierda (10% de 850 = 85). A partir de ahí, el 5% es la mitad, el 20% es el doble y el 15% es 10% + 5%.</p>
<h2 id="que">Qué porcentaje es una cantidad de otra</h2>
<p>Divide la parte entre el total y multiplica por 100. Si en un examen de 60 preguntas tuviste 45 buenas, sacaste 45 ÷ 60 × 100 = 75%. Si de una quincena de 6,000 pesos se van 1,800 en renta, la renta se lleva el 30%.</p>
<p>Otro caso que se busca en diciembre: el aguinaldo mínimo de la Ley Federal del Trabajo son 15 días de salario, que equivalen a {G(AGU, 2)}% de los 365 días del año. Tu monto exacto lo da la <a href="/mx/aguinaldo/">calculadora de aguinaldo</a>.</p>
<h2 id="cambio">Cuánto subió o bajó algo</h2>
<p>El cambio porcentual se mide siempre contra el valor de antes. El salario mínimo es el ejemplo de este mes: la resolución de la Conasami del 7 de diciembre de 2026 lo sube en la zona general de {M(SM26)} a {M(SM27)} diarios a partir del 1 de enero de 2027.</p>
<p class="mxc-op">({G(SM27, 2)} − {G(SM26, 2)}) ÷ {G(SM26, 2)} × 100 = {G(SM27 - SM26, 2)} ÷ {G(SM26, 2)} × 100 = {G(up27, 2)}%</p>
<p>En la Zona Libre de la Frontera Norte pasa de {M(SMF26)} a {M(SMF27)}, un {G(upF, 1)}%. Lo que se sabía antes del anuncio está en la página de <a href="/mx/salario-minimo-2027.html">salario mínimo 2027</a>.</p>
<h3>Bajar y volver a subir no da lo mismo</h3>
<p>Si un precio baja 20% y luego sube 20%, no regresa al original: 1,000 → 800 → 960. Para volver de 800 a 1,000 hace falta subir 25%, porque el aumento se calcula sobre 800. Por eso el resultado te avisa cuánto tendría que subir algo para recuperar lo que bajó.</p>
<h3>Puntos porcentuales</h3>
<p>Cuando una tasa pasa de 6% a 7%, subió un punto porcentual, pero en porcentaje subió 16.67% (1 ÷ 6 × 100). Las noticias de inflación y de tasas de interés usan «puntos» para no confundir. Para ver cuánto pierde tu dinero con la inflación está la <a href="/mx/calculadora-inflacion.html">calculadora de inflación</a>.</p>
<h2 id="sueldo">Aumento de sueldo</h2>
<p>Con un aumento de 10.5% sobre un sueldo de {G(SUELDO)} pesos al mes, sumas {G(SUELDO * .105, 2)} pesos y quedas en {G(SUELDO * 1.105, 2)}. Elige «Sumar o restar un porcentaje» para tu caso. Ten en cuenta que el porcentaje se aplica al sueldo bruto; lo que llega a tu cuenta cambia distinto por el ISR y las cuotas del IMSS, y eso lo calcula la <a href="/mx/sueldo/">calculadora de sueldo neto</a>.</p>
<h2 id="propina">Propina y cuenta entre varios</h2>
<p>La Profeco recuerda que la propina es una gratificación voluntaria: ninguna ley obliga a pagarla y el restaurante no puede exigirla ni incluirla en la cuenta como un cargo extra. Si decides dejarla, el porcentaje lo eliges tú. Para una cuenta de 850 pesos entre 4 personas:</p>
{table(['Propina', 'Monto', 'Total', 'Cada quien'], tip_rows)}
<p>Si alguien ya agregó la propina en la terminal, revisa el ticket antes de firmar para no pagarla dos veces.</p>
<h2 id="doble">Descuento sobre descuento (Buen Fin y temporada de ofertas)</h2>
<p>«30% de descuento más 20% adicional en caja» no es un 50%. El segundo porcentaje se aplica sobre el precio que ya bajó, así que el descuento real es 1 − (1 − 0.30) × (1 − 0.20) = 44%. Con una pantalla de 2,000 pesos pagas 1,120, no 1,000.</p>
{table(['Promoción', 'Si sumas', 'Descuento real', 'Pagas por cada $1,000'], dd_rows)}
<p>Antes de comprar compara el precio de antes de la promoción: Profeco publica en su micrositio de <a href="https://elbuenfin.profeco.gob.mx/results?cityId=32&amp;categoryId=6" rel="nofollow noopener" target="_blank">El Buen Fin</a> precios de distintas tiendas. Pagar a meses sin intereses no rebaja el precio, solo lo reparte. Para un solo descuento con precio final y ahorro, usa la <a href="/mx/calculadora-descuentos.html">calculadora de descuentos</a>.</p>
<h2 id="antes">Cuánto costaba antes</h2>
<p>Si ya conoces el resultado y el porcentaje, se divide: precio final ÷ (1 + porcentaje en decimal). Un salario de {M(SM27)} que viene de un aumento de 10.5% era {M(SM27 / 1.105)} antes. Restarle el 10.5% a {M(SM27)} daría {M(SM27 * (1 - .105))}, que no es el valor original. El caso más común es quitar el IVA de un precio, y para eso hay una guía con el 16% ya puesto: <a href="/mx/iva/como-quitar-el-iva-a-un-precio.html">cómo quitar el IVA a un precio</a>.</p>
<h2 id="excel">Porcentajes en Excel y Google Sheets</h2>
<ul><li>X% de una cantidad: <b>=A2*15%</b></li><li>Qué porcentaje es A2 de B2: <b>=A2/B2</b> y formato de porcentaje</li><li>Cambio porcentual: <b>=(B2-A2)/A2</b></li><li>Descuento doble: <b>=A2*(1-30%)*(1-20%)</b></li></ul>
<p>Si el cálculo es una proporción entre dos cantidades que no son porcentajes (kilos y pesos, litros y kilómetros), usa la <a href="/mx/matematicas/regla-de-tres.html">regla de tres</a>.</p>
{faq_block(R5_FAQ)}
{src_block([
    ('Conasami — Resolución que fija los salarios mínimos a partir del 1 de enero de 2027 (DOF)', 'https://sidof.segob.gob.mx/notas/docFuente/5808309', f'Zona general {M(SM27)} diarios (+10.5%); Zona Libre de la Frontera Norte {M(SMF27)} (+5.0%); fechada el 7/12/2026. Consultado el ' + REV),
    ('Conasami — Resolución de salarios mínimos a partir del 1 de enero de 2026 (DOF)', 'https://sidof.segob.gob.mx/notas/docFuente/5775534', f'Zona general {M(SM26)} diarios (+13%); frontera norte {M(SMF26)}. Consultado el ' + REV),
    ('Profeco — Consumo de alimentos y bebidas en establecimientos (4/07/2026)', 'https://mundialsocial.profeco.gob.mx/blog/alimentos-bebidas/', 'La propina es una gratificación voluntaria; no puede exigirse ni incluirse en la cuenta. Consultado el ' + REV),
    ('Ley Federal del Trabajo, art. 87 (última reforma DOF 14/05/2026)', 'https://www.diputados.gob.mx/LeyesBiblio/pdf/LFT.pdf', 'Aguinaldo anual de al menos 15 días de salario. Consultado el ' + REV),
], f'Revisado el {REV}. Los montos de los ejemplos (cuentas, precios y sueldos) son ilustrativos.')}'''

PAGES.append(dict(
    path='/mx/matematicas/sacar-porcentaje.html', cat_name='Matemáticas y estadística', cat_url='/mx/categoria/matematicas-y-estadistica.html', appcat='EducationalApplication',
    title='Sacar porcentaje: cuánto es el X% de una cantidad, aumentos y propina',
    desc='Saca porcentajes al instante: cuánto es el 15% de 500, qué porcentaje es una cantidad de otra, cuánto subió tu sueldo o el salario mínimo 2027, la propina por persona y el descuento sobre descuento.',
    h1='Sacar <b>porcentaje</b>', h1_txt='Sacar porcentaje', flag='Porcentajes',
    badge='X% DE UNA CANTIDAD · AUMENTOS · PROPINA · DESCUENTO DOBLE',
    sub='Elige qué quieres saber, escribe tus cantidades y ve el resultado con la operación. Sirve para la tarea, la tienda, el restaurante y tu recibo de nómina.',
    form=R5_FORM, js=R5_JS, art=R5_ART, faq=R5_FAQ, must='id="p6"',
    foot=f'Fórmulas de porcentaje; salario mínimo según la Conasami. Revisado el {REV}.'))

# ══════════════════════════════════════════════ 6) Pies a metros ══════════════════════════════════════════════
FT, IN, YD, MI, LB = 0.3048, 2.54, 0.9144, 1.609344, 0.45359237
OZ = LB * 1000 / 16
GAL = 231 * IN ** 3 / 1000
FLOZ = GAL * 1000 / 128
CUP = FLOZ * 8
FT2 = FT ** 2
assert abs(OZ - 28.349523125) < 1e-12 and abs(GAL - 3.785411784) < 1e-12 and abs(FLOZ - 29.5735295625) < 1e-10 and abs(CUP - 236.5882365) < 1e-9 and abs(FT2 - 0.09290304) < 1e-15
est_rows = []
for t in range(58, 77, 2):
    est_rows.append([f'{t // 12}\' {t % 12}"', f'{t} pulgadas', f'{G(t * IN, 2)} cm'])
lb_rows = [[f'{x} lb', f'{G(x * LB, 2)} kg'] for x in (1, 5, 10, 20, 50, 100, 150, 200)]

R6_FAQ = [
    ("¿Cuánto es 5'7\" en metros?",
     f"5 pies 7 pulgadas son 67 pulgadas (5 × 12 + 7). Por 2.54 cm cada una dan {G(67 * IN, 2)} cm, o sea {G(67 * IN / 100, 4)} m. En la calculadora elige «Estatura: pies y pulgadas» y escribe 5 y 7."),
    ("¿Cuántos kilos son 150 libras?",
     f"{G(150 * LB, 2)} kg. Cada libra vale exactamente 0.45359237 kg, así que 150 × 0.45359237 = {G(150 * LB, 6)}. Como regla rápida, divide las libras entre 2.2."),
    ("¿Cuántos metros cuadrados son 1,200 pies cuadrados?",
     f"{G(1200 * FT2, 2)} m². Un pie cuadrado es 0.3048 × 0.3048 = 0.09290304 m², y 1,200 × 0.09290304 = {G(1200 * FT2, 4)}. Es el tamaño de una casa chica en un anuncio de Estados Unidos."),
    ("¿Cómo pongo mi estatura en pies para un trámite de Estados Unidos?",
     f"Divide tus centímetros entre 2.54 para tener pulgadas, y esas pulgadas entre 12: el entero son los pies y lo que sobra, las pulgadas. Con 160 cm salen {G(160 / IN, 2)} pulgadas, es decir 5 pies 3 pulgadas (5'3\"). La opción «Centímetros a pies y pulgadas» lo hace y redondea a la pulgada más cercana."),
    ("¿Una milla cuántos kilómetros son?",
     f"1.609344 km exactos, unos 1,609 metros. Por eso 65 millas por hora, un límite común en las carreteras de Estados Unidos, son {G(65 * MI, 1)} km/h."),
    ("¿Cuántos litros tiene un galón?",
     f"El galón de Estados Unidos tiene {G(GAL, 4)} litros (231 pulgadas cúbicas exactas). Un garrafón de 5 galones son {G(5 * GAL, 2)} litros. El galón inglés es otra medida, más grande, y casi no se ve en etiquetas que llegan a México."),
    ("¿Cuántos centímetros es una cintura de 32 pulgadas?",
     f"{G(32 * IN, 2)} cm. En una talla de pantalón W32 L30, la W es la cintura (32 × 2.54 = {G(32 * IN, 2)} cm) y la L el largo de la pierna (30 × 2.54 = {G(30 * IN, 1)} cm)."),
    ("¿Por qué en México no se usan pies ni libras?",
     "Porque la ley establece un sistema general de unidades basado en el sistema internacional. La NOM-008-SE-2021, vigente desde el 26 de junio de 2024, dice que ese sistema es el único oficial y de uso obligatorio, y no permite otras unidades en comercio, documentos ni anuncios. Pies y libras solo aparecen en productos y papeles que vienen de Estados Unidos."),
]

R6_FORM = EXTRA_CSS + '''<form class="card" id="form" onsubmit="return false"><h2>Tus datos</h2>
<label class="f"><span>¿Qué quieres convertir?</span><select id="cv">
<optgroup label="Longitud y estatura"><option value="ft_m">Pies a metros</option><option value="m_ft">Metros a pies</option><option value="est">Estatura: pies y pulgadas a cm</option><option value="cm_est">Centímetros a pies y pulgadas</option><option value="in_cm">Pulgadas a centímetros</option><option value="cm_in">Centímetros a pulgadas</option><option value="yd_m">Yardas a metros</option><option value="mi_km">Millas a kilómetros (o mph a km/h)</option><option value="km_mi">Kilómetros a millas</option></optgroup>
<optgroup label="Peso"><option value="lb_kg">Libras a kilos</option><option value="kg_lb">Kilos a libras</option><option value="oz_g">Onzas a gramos</option></optgroup>
<optgroup label="Volumen y cocina"><option value="gal_L">Galones a litros</option><option value="L_gal">Litros a galones</option><option value="floz_mL">Onzas líquidas a mililitros</option><option value="cup_mL">Tazas de receta a mililitros</option></optgroup>
<optgroup label="Superficie"><option value="ft2_m2">Pies cuadrados a metros cuadrados</option><option value="m2_ft2">Metros cuadrados a pies cuadrados</option></optgroup></select></label>
<div class="mxc-row"><label class="f"><span id="lv">Cantidad</span><input id="v" inputmode="decimal" value="10"></label>
<label class="f mxc-hide" id="b_in"><span>Pulgadas</span><input id="v2" inputmode="decimal" value="7"></label></div>
<div class="mxc-q" id="qx"><button type="button" data-c="est" data-v="5" data-w="7">Estatura 5'7"</button><button type="button" data-c="lb_kg" data-v="150">150 libras</button><button type="button" data-c="ft2_m2" data-v="1,200">Casa de 1,200 pies²</button><button type="button" data-c="in_cm" data-v="32">Cintura 32"</button><button type="button" data-c="gal_L" data-v="5">5 galones</button><button type="button" data-c="mi_km" data-v="65">65 mph</button></div>
<small style="display:block;color:var(--muted);font-size:12.5px">Decimales con punto o con coma (5.5 o 5,5). Factores exactos del NIST.</small></form>'''

R6_JS = r"""
const IN=2.54,LB=0.45359237,GAL=3.785411784;
const U={ft_m:['pies','m',0.3048,'*','1 pie = 0.3048 m'],m_ft:['m','pies',0.3048,'/','1 pie = 0.3048 m'],in_cm:['pulgadas','cm',IN,'*','1 pulgada = 2.54 cm'],cm_in:['cm','pulgadas',IN,'/','1 pulgada = 2.54 cm'],
 yd_m:['yardas','m',0.9144,'*','1 yarda = 0.9144 m'],mi_km:['millas','km',1.609344,'*','1 milla = 1.609344 km'],km_mi:['km','millas',1.609344,'/','1 milla = 1.609344 km'],
 lb_kg:['libras','kg',LB,'*','1 libra = 0.45359237 kg'],kg_lb:['kg','libras',LB,'/','1 libra = 0.45359237 kg'],oz_g:['onzas','g',28.349523125,'*','1 onza = 1/16 de libra = 28.349523125 g'],
 gal_L:['galones','L',GAL,'*','1 galón = 231 pulgadas³ = 3.785411784 L'],L_gal:['L','galones',GAL,'/','1 galón = 3.785411784 L'],floz_mL:['onzas líquidas','mL',29.5735295625,'*','1 onza líquida = 1/128 de galón = 29.5735295625 mL'],
 cup_mL:['tazas','mL',236.5882365,'*','1 taza = 8 onzas líquidas = 236.5882365 mL'],ft2_m2:['pies²','m²',0.09290304,'*','1 pie² = 0.3048 × 0.3048 = 0.09290304 m²'],m2_ft2:['m²','pies²',0.09290304,'/','1 pie² = 0.09290304 m²']};
const ONE={pies:'pie',pulgadas:'pulgada',yardas:'yarda',millas:'milla',libras:'libra',onzas:'onza',galones:'galón','onzas líquidas':'onza líquida',tazas:'taza'};
const un=(x,n)=>x===1&&ONE[n]?ONE[n]:n;
const LIST={ft_m:[1,2,3,5,6,8,10,20,50,100],m_ft:[1,1.5,2,2.5,3,5,10,20],in_cm:[1,5,10,24,32,40,50,55,65],cm_in:[1,10,30,50,100,150],yd_m:[1,5,10,50,100],mi_km:[1,5,10,25,50,55,65,70,75,100],km_mi:[1,5,10,21.0975,42.195,100],
 lb_kg:[1,5,10,20,50,100,150,200],kg_lb:[1,5,10,23,50,60,70,80,100],oz_g:[1,4,8,12,16,32],gal_L:[1,2,5,10,15,20],L_gal:[1,4,10,19,20,50],floz_mL:[1,8,12,16,20,32],cup_mL:[0.25,0.333333,0.5,0.75,1,2],ft2_m2:[100,500,800,1000,1200,1500,2000,2500],m2_ft2:[1,10,50,60,90,100,150]};
function model(cv,v,v2){const f=Number.isFinite;
 if(cv==='est'){if(!f(v))return {err:'falta'};const i=f(v2)?v2:0;if(v<0||i<0)return {err:'neg'};const t=v*12+i;return {r:t*IN,tin:t}}
 if(cv==='cm_est'){if(!f(v))return {err:'falta'};if(v<0)return {err:'neg'};const t=v/IN;let ft=Math.floor(t/12),inch=Math.round((t-ft*12)*100)/100;if(inch>=12){ft++;inch=0}const n=Math.round(t);return {r:t,ft,inch,nf:Math.floor(n/12),ni:n%12}}
 const u=U[cv];if(!u)return {err:'modo'};if(!f(v))return {err:'falta'};if(v<0)return {err:'neg'};return {r:u[3]==='*'?v*u[2]:v/u[2]}}
if(typeof window==='undefined'){module.exports={model,pnum};return}
function calc(){const cv=$('cv').value,est=cv==='est';$('b_in').classList.toggle('mxc-hide',!est);$('lv').textContent=est?'Pies':cv==='cm_est'?'Centímetros':'Cantidad ('+U[cv][0]+')';
 const v=num('v'),v2=num('v2'),r=model(cv,v,v2);
 if(r.err==='falta')return note('Escribe la cantidad. Puedes usar punto o coma decimal.');
 if(r.err==='neg')return note('Una medida no puede ser negativa. Escribe un número de 0 en adelante.');
 if(est){const i=Number.isFinite(v2)?v2:0;let h=big(G(v)+' pies '+G(i)+' pulgadas',G(r.r,2)+' cm','= '+G(r.r/100,4)+' m · '+G(r.tin,2)+' pulgadas en total');
  h+='<p class="mxc-op">('+G(v)+' × 12 + '+G(i)+') × 2.54 = '+G(r.tin,4)+' × 2.54 = <b>'+G(r.r,4)+' cm</b></p>';
  if(i>=12)h+=note('Las pulgadas pasan de 11: 12 pulgadas ya son un pie. Lo sumamos igual.');return h}
 if(cv==='cm_est'){let h=big(G(v,2)+' cm',r.ft+"' "+G(r.inch,2)+'"',r.ft+' pies '+G(r.inch,2)+' pulgadas · redondeado: '+r.nf+"'"+r.ni+'"');
  h+='<p class="mxc-op">'+G(v,2)+' ÷ 2.54 = '+G(r.r,4)+' pulgadas; ÷ 12 = '+r.ft+' pies y '+G(r.inch,2)+' pulgadas</p>';
  h+=note('En formularios de Estados Unidos suelen pedir pies y pulgadas enteras: escribe '+r.nf+' ft '+r.ni+' in.');return h}
 const u=U[cv];let h=big(G(v,4)+' '+un(v,u[0]),G(r.r,4)+' '+un(fix0(Math.round(r.r*1e4)/1e4),u[1]),u[4]+' (exacto)');
 h+='<p class="mxc-op">'+G(v,4)+' '+(u[3]==='*'?'×':'÷')+' '+G(u[2],10)+' = <b>'+G(r.r,6)+' '+un(fix0(Math.round(r.r*1e6)/1e6),u[1])+'</b></p>';
 if(cv==='mi_km')h+=note('La misma cuenta pasa millas por hora a km/h: '+G(v,2)+' mph = '+G(r.r,1)+' km/h.');
 if(cv==='lb_kg'&&v>0)h+=note('En libras y onzas: '+Math.floor(v)+' lb '+G((v-Math.floor(v))*16,2)+' oz.');
 h+='<table class="mxc-tb">'+LIST[cv].map(x=>'<tr><td>'+G(x,4)+' '+un(x,u[0])+'</td><td>'+G(u[3]==='*'?x*u[2]:x/u[2],u[1]==='km'||u[1]==='m'||u[1]==='kg'?3:2)+' '+u[1]+'</td></tr>').join('')+'</table>';
 return h}
const run=()=>{try{$('out').innerHTML=calc()}catch(err){console.error(err)}};
$('qx').addEventListener('click',e=>{const t=e.target.closest('button');if(!t)return;$('cv').value=t.dataset.c;$('v').value=t.dataset.v;if(t.dataset.w)$('v2').value=t.dataset.w;run()});
$('form').addEventListener('input',run);$('form').addEventListener('change',run);run();"""

tbl_fact = table(['De', 'A', 'Factor exacto', 'Regla rápida'], [
    ['1 pulgada', 'centímetros', '2.54', '× 2.5'],
    ['1 pie (12 pulgadas)', 'metros', '0.3048', '× 0.3'],
    ['1 yarda (3 pies)', 'metros', '0.9144', '× 0.9'],
    ['1 milla (5,280 pies)', 'kilómetros', '1.609344', '× 1.6'],
    ['1 libra', 'kilogramos', '0.45359237', '÷ 2.2'],
    ['1 onza', 'gramos', '28.349523125', '× 28'],
    ['1 galón de EE. UU.', 'litros', '3.785411784', '× 3.8'],
    ['1 onza líquida', 'mililitros', '29.5735295625', '× 30'],
    ['1 taza de receta', 'mililitros', '236.5882365', '× 240'],
    ['1 pie cuadrado', 'metros cuadrados', '0.09290304', '÷ 10.8'],
])

R6_ART = f'''<p><b>En corto:</b> un pie mide exactamente 0.3048 m, una pulgada 2.54 cm, una libra 0.45359237 kg, un galón de Estados Unidos 3.785411784 litros y una milla 1.609344 km. Son definiciones exactas desde 1959, no aproximaciones. Elige arriba la medida que traes y te damos su equivalente con la operación.</p>
<h2 id="factores">Los factores exactos</h2>
<p>El NIST, el instituto de metrología de Estados Unidos, publica en el apéndice C de su Handbook 44 las equivalencias legales. Desde el aviso del 1 de julio de 1959, el pie internacional vale 12 × 0.0254 m; de ahí salen la yarda y la milla. La libra quedó fija en 453.59237 gramos y el galón en 231 pulgadas cúbicas.</p>
{tbl_fact}
<p>La regla rápida sirve para darte idea en la tienda; para un trámite, un plano o una receta delicada usa el factor exacto, que es el que usa la calculadora.</p>
<h2 id="estatura">Estatura en pies y pulgadas</h2>
<p>En Estados Unidos la estatura se dice en pies y pulgadas: 5'7" significa 5 pies 7 pulgadas. Para pasarla a centímetros multiplica los pies por 12, suma las pulgadas y multiplica todo por 2.54. Así 5'7" son 67 pulgadas y {G(67 * IN, 2)} cm.</p>
{table(['Estatura', 'En pulgadas', 'En centímetros'], est_rows)}
<p>Al revés, para una solicitud de visa, una licencia de manejo o un formulario médico de allá, divide tus centímetros entre 2.54 y separa los pies. Si además necesitas tu índice de masa corporal con libras, la página de <a href="/mx/salud/imc.html">IMC con la norma mexicana</a> acepta pies, pulgadas y libras.</p>
<h2 id="libras">Libras a kilos: paquetería, gimnasio y básculas</h2>
<p>Las paqueterías que envían desde Estados Unidos y muchas tiendas en línea dan el peso en libras, y las pesas del gimnasio suelen venir en libras. Multiplica por 0.45359237 (o divide entre 2.2 para una idea rápida).</p>
{table(['Libras', 'Kilos'], lb_rows)}
<p>Las onzas son la dieciseisava parte de una libra: una bolsa de café de 12 oz trae {G(12 * OZ, 1)} g y un paquete de 8 oz, {G(8 * OZ, 1)} g. Ojo: la onza de peso no es la onza líquida de las bebidas.</p>
<h2 id="pulgadas">Pulgadas a centímetros: tallas, pantallas y rines</h2>
<ul><li><b>Pantalones:</b> la talla W32 L30 es cintura de {G(32 * IN, 2)} cm y largo de {G(30 * IN, 1)} cm.</li>
<li><b>Pantallas:</b> una tele de 55 pulgadas mide {G(55 * IN, 1)} cm en diagonal, de esquina a esquina, no de ancho.</li>
<li><b>Rines y herramientas:</b> un rin 15 son {G(15 * IN, 1)} cm de diámetro; una llave de 1/2 pulgada, {G(IN / 2, 2)} cm.</li></ul>
<h2 id="casas">Pies cuadrados a metros cuadrados: casas en Estados Unidos</h2>
<p>Los anuncios de casas y departamentos de Estados Unidos dan la superficie en pies cuadrados. Un pie cuadrado es 0.3048 × 0.3048 = 0.09290304 m², así que divides entre 10.764 para tener metros. Una casa de 1,500 pies² tiene {G(1500 * FT2, 2)} m²; un departamento de 800 pies², {G(800 * FT2, 2)} m².</p>
<p>Con los precios pasa al revés: un precio por pie cuadrado se multiplica por 10.764 para tenerlo por metro. A 200 dólares el pie² son {G(200 / FT2, 2)} dólares el m². Para pasarlo a pesos usa el <a href="/mx/conversor-divisas.html">conversor de divisas</a>.</p>
<h2 id="galones">Galones a litros: gasolina y recetas</h2>
<p>En las gasolineras de Estados Unidos el precio es por galón. Divide entre 3.785 para compararlo con el litro: 3.50 dólares el galón son {G(3.5 / GAL, 3)} dólares el litro. Para el costo de un viaje en México con precio por litro, está la <a href="/mx/calculadora-gasto-gasolina.html">calculadora de gasto de gasolina</a>.</p>
<p>En las recetas de allá, la taza es de 8 onzas líquidas: {G(CUP, 1)} mL. Media taza son {G(CUP / 2, 1)} mL y un cuarto, {G(CUP / 4, 1)} mL. Si la receta pide harina o azúcar en tazas, mide con taza, porque el peso cambia según el ingrediente; si pide una libra de mantequilla, son {G(LB * 1000, 1)} g.</p>
<h2 id="millas">Millas a kilómetros en carretera</h2>
<p>Los letreros de Estados Unidos marcan distancias en millas y velocidades en millas por hora (mph). Multiplica por 1.609344: 55 mph son {G(55 * MI, 1)} km/h, 65 mph son {G(65 * MI, 1)} km/h y 75 mph, {G(75 * MI, 1)} km/h. Una distancia de 100 millas son {G(100 * MI, 2)} km. La yarda, que se ve en telas y en el futbol americano, es 0.9144 m: el campo de 100 yardas mide {G(100 * YD, 2)} m.</p>
<h2 id="mexico">Por qué en México usamos el metro</h2>
<p>La NOM-008-SE-2021, publicada en el Diario Oficial el 29 de diciembre de 2023 y vigente desde el 26 de junio de 2024, sustituyó a la antigua NOM-008-SCFI-2002. Dice que el Sistema General de Unidades de Medida es el único oficial y de uso obligatorio, y que no se permiten otras unidades en transacciones comerciales, servicios, documentos y anuncios. Acepta junto al sistema internacional algunas de uso diario, como el litro, la hectárea y la tonelada.</p>
<p>La misma norma admite la coma o el punto como signo decimal. Por eso aquí puedes escribir 5,5 o 5.5; solo una coma seguida de tres cifras, como 1,200, se toma como miles.</p>
<h3>El pie de agrimensor ya no se usa</h3>
<p>Hasta 2022 Estados Unidos tenía otro pie para mapas y terrenos, un poco más largo (1200/3937 m). El NIST lo retiró a partir del 1 de enero de 2023 y dejó solo el pie internacional de 0.3048 m, el de esta calculadora. La diferencia es de unas dos millonésimas: no cambia una estatura ni una casa.</p>
{faq_block(R6_FAQ)}
{src_block([
    ('NIST Handbook 44 (2024), apéndice C: tablas generales de unidades de medida', 'https://www.nist.gov/document/nist-hb-44-2024-appendix-c-general-tables-units-measurement', 'Pulgada 2.54 cm, pie 0.3048 m, yarda 0.9144 m, milla 1.609344 km, libra 453.59237 g, pie² 929.0304 cm² (exactos); galón 231 pulgadas³ = 3.785411784 L; onza 28.349523125 g; taza 8 onzas líquidas; aviso del 1/07/1959; pie de agrimensor retirado al 31/12/2022. Consultado el ' + REV),
    ('NOM-008-SE-2021, Sistema general de unidades de medida (DOF 29/12/2023)', 'https://sidof.segob.gob.mx/notas/docFuente/5713228', 'Considerandos: sistema único oficial y obligatorio; 5.2.4 y tabla 7: unidades aceptadas fuera del SI (litro, hectárea, tonelada); 6.2: signo decimal coma o punto. Consultado el ' + REV),
    ('Secretaría de Economía, PLATIICA — ficha de la NOM-008-SE-2021', 'https://platiica.economia.gob.mx/normalizacion/nom-008-se-2021/', 'Vigente; entrada en vigor el 26/06/2024; cancela a la NOM-008-SCFI-2002. Consultado el ' + REV),
], f'Revisado el {REV}. Las conversiones usan los factores exactos; los resultados se muestran redondeados.')}'''

PAGES.append(dict(
    path='/mx/unidades/pies-a-metros.html', cat_name='Unidades y medidas', cat_url='/mx/categoria/unidades-y-medidas.html', appcat='UtilitiesApplication',
    title='Pies a metros, pulgadas a cm, libras a kilos y galones a litros',
    desc='Convierte pies a metros, tu estatura en pies y pulgadas a centímetros, libras a kilos, galones a litros, millas a km y pies cuadrados a m², con los factores exactos del NIST y la NOM-008-SE-2021.',
    h1='Pies a <b>metros</b>', h1_txt='Pies a metros', flag='NOM-008-SE-2021',
    badge='FACTORES EXACTOS · NIST · NOM-008-SE-2021',
    sub='Elige la medida que traes de Estados Unidos, escribe el número y obtén su equivalente en metros, centímetros, kilos o litros.',
    form=R6_FORM, js=R6_JS, art=R6_ART, faq=R6_FAQ, must='id="cv"',
    foot=f'Factores exactos del NIST Handbook 44. Revisado el {REV}.'))

# 새 쪽 → 사이트맵·허브·기존 인기 쪽 안내 띠 (build/patch_newpages.py)
NEW = [
    {"url": PAGES[0]['path'], "hub": "/mx/index.html", "after": "/mx/calculadora-promedio-bachillerato.html", "label": "Regla de tres",
     "from": ["/mx/calculadora-aciertos-examen-admision.html", "/mx/calculadora-promedio-bachillerato.html"],
     "callout": "<b>Regla de tres paso a paso:</b> directa o inversa, con la operación como en el cuaderno (tortillas, gasolina, recetas, albañiles) →"},
    {"url": PAGES[1]['path'], "hub": "/mx/index.html", "after": "/mx/calculadora-descuentos.html", "label": "Sacar porcentaje",
     "from": ["/mx/calculadora-descuentos.html", "/mx/calculadora-iva.html", "/mx/salario-minimo-2027.html", "/mx/aguinaldo/index.html"],
     "callout": "<b>Sacar porcentaje:</b> cuánto es el X% de algo, cuánto subió en %, propina entre varios y descuento sobre descuento →"},
    {"url": PAGES[2]['path'], "hub": "/mx/index.html", "after": "/mx/conversor-divisas.html", "label": "Pies a metros",
     "from": ["/mx/conversor-divisas.html", "/mx/calculadora-gasto-gasolina.html", "/mx/salud/imc.html"],
     "callout": "<b>Medidas de Estados Unidos:</b> pies a metros, estatura en pies y pulgadas, libras a kilos y galones a litros →"},
]

ENGLISH = re.compile(r'\b(the|and|with|your|calculator|feet|foot|pounds?|gallons?|inch(?:es)?|mile|cups?|survey|percent(?:age)?|rule|three|free|online)\b', re.I)


def node_files():
    os.makedirs(TMP, exist_ok=True)
    out = []
    for c in PAGES:
        js = "(function(){'use strict';\n" + COMMON2 + c['js'] + "\n})();"
        jp = os.path.join(TMP, 'js_' + c['path'].split('/')[-1].replace('.html', '.js'))
        open(jp, 'w').write("const module={exports:{}};\n" + js + "\nglobalThis.M=module.exports;")
        subprocess.run(['node', '--check', jp], check=True)
        out.append(jp)
    return out


if __name__ == '__main__':
    for c in PAGES:
        out = m1.build(c)
        body = re.sub(r'<script.*?</script>|<style.*?</style>', ' ', open(out, encoding='utf-8').read().split('<body', 1)[1], flags=re.S)
        vis = re.sub(r'<[^>]+>', ' ', body)
        bad = [w for w in ENGLISH.findall(vis)]
        assert not bad, (c['path'], bad[:10])
        assert 'Coste' not in vis and 'coste' not in vis, c['path']
    node_files()
    npj = os.path.join(REPO, 'build', 'new_pages.json')
    cur = json.load(open(npj, encoding='utf-8'))
    have = {p['url'] for p in cur}
    add = [p for p in NEW if p['url'] not in have]
    if add:
        cur += add
        json.dump(cur, open(npj, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('new_pages +', len(add))
