"""/cl/calculadora-horas-extra.html (19/12/2026) — español de Chile, CLP $1.234.567.

Fórmula original: hora extra = sueldo ÷ 30 × 28 ÷ (4 × jornada) × 1,5; select #j 42 (por defecto) / 44.
Es correcta y está al día: la jornada máxima es 42 horas desde el 26/04/2026 (Ley 21.561; la de 40 horas rige desde el
26/04/2028). Factor 42 h = 0,0083333 (igual al de la DT). No es "44 h desde 26/04/2026": 44 h rigió del 26/04/2024 al
25/04/2026. Fórmula propia de esta página (grep "28/(30*4*j)" en /tmp/hl_orig: solo este archivo). /cl/calculadora-sueldo-minimo.html
usa 42 h como base de la jornada parcial, también correcto → nada que parchar en otras páginas.
Calculadora ampliada (ids s, j, q conservados; por defecto 800.000 / 42 / 10 → $66.667, igual que antes):
  - #j con más opciones: 42 (vigente), 44 (hasta 25/04/2026), 45 (hasta 25/04/2024), 40 (desde 26/04/2028 o pactada),
    30 y 20 (jornada pactada menor / parcial).
  - #r recargo % (mínimo legal 50; el contrato puede pactar más, p. ej. 100).
  - Si la jornada es 42 h o más y el sueldo es menor que el ingreso mínimo ($553.553), se usa el ingreso mínimo como base
    (DT w3-article-60174) y se avisa.

Fuentes oficiales revisadas el 19/12/2026:
- DT w3-article-95182 (fórmula 42 h: sueldo/30×28/168×1,5, factor 0,0083333, ejemplo $800.000 → $4.444,4 y $6.666,6).
- DT w3-article-60191 (sueldo semanal ÷ horas de la semana × 1,5; ejemplo $200.000 / 42 → $7.143; act. 29/04/2026).
- DT w3-article-60151 (jornada extraordinaria: lo que excede la pactada o el máximo de 42 h; pacto escrito, máx. 3 meses
  renovable; máx. 2 horas por día; horas en exceso con conocimiento del empleador son extraordinarias aunque no haya pacto;
  act. 28/04/2026).
- DT w3-article-60174 (recargo 50 % sobre el sueldo convenido; se liquidan y pagan con las remuneraciones del período; si
  no hay sueldo o es menor al IMM, la base es el IMM).
- DT w3-article-60173 (mismo 50 % en domingo, festivo o noche; contrato puede fijar más).
- DT articles-127100 "Jornada de trabajo" (42 h desde 26/04/2026, 40 h desde 26/04/2028; recargo mínimo 50 %; pacto
  escrito, máx. 3 meses, 2 h por día; compensar con hasta 5 días hábiles adicionales de feriado, usar dentro de 6 meses).
- DT w3-article-127094 (cartilla compensación: hasta 5 días hábiles por año, dentro de los 6 meses siguientes).
- DT Ord. legislación articles-129189 (16/04/2026): 44 h desde 26/04/2024, 42 h desde 26/04/2026, 40 h desde
  26/04/2028; sin acuerdo, el empleador rebaja 2 horas al final de la jornada diaria (1 h en dos días con 5 días; 50 min
  en dos días y 20 min en un tercero con 6 días), Ley 21.755 art. 24.
- DT w3-article-99279 "Las Remuneraciones" (sobresueldo = remuneración de horas extra, art. 42; descuentos previsionales art. 58).
- DT w3-article-60141 (IMM $553.553 desde 1/05/2026, Ley 21.830; $412.938 menores de 18 y mayores de 65).
No se pudo abrir hoy: bcn.cl (Código del Trabajo), spensiones.cl.
Dejado fuera (no verificado hoy): recargo especial del comercio en domingo, reglas de jornadas excepcionales (7x7),
Estatuto Administrativo (sector público), tramos del impuesto único, IMM 2027.
"""
import sys
sys.path.insert(0, '/home/claude/honglifecalc/build')
from decimal import Decimal, ROUND_HALF_UP
from enrich_lib import build, table, add_top

P = '/cl/calculadora-horas-extra.html'
CHK = '19 de diciembre de 2026'
IMM = 553553

SUMMARY = ('En Chile la hora extra se paga con un recargo mínimo del 50 %. Con la jornada de 42 horas vigente desde el '
           '26 de abril de 2026, el valor de una hora extra es el sueldo mensual × <b>0,0083333</b>: con $800.000 son $6.667 '
           'por hora y con el sueldo mínimo de $553.553, $4.613. Se pueden hacer como máximo 2 horas extra al día.')


def rnd(x):
    return int(Decimal(repr(x)).quantize(Decimal('1'), ROUND_HALF_UP))


def m(x):
    v = rnd(x)
    return ('−' if v < 0 else '') + '$' + f'{abs(v):,}'.replace(',', '.')


def dec(x, d=7):
    return f'{x:.{d}f}'.replace('.', ',')


def fac(j, r=50):
    return 28 / (30 * 4 * j) * (1 + r / 100)


def hx(s, j=42, q=0, r=50):
    base = max(s, IMM) if j >= 42 else s
    ho = base * 28 / (30 * 4 * j)
    he = ho * (1 + r / 100)
    return dict(base=base, ho=ho, he=he, tot=he * q, f=fac(j, r))


D = hx(800000, 42, 10)
assert rnd(D['tot']) == 66667

SUELDOS = [IMM, 650000, 800000, 1000000, 1200000, 1500000, 2000000]
T_S = table(['Sueldo mensual', 'Hora ordinaria', 'Hora extra (+50 %)', '5 horas extra', '10 horas extra', '20 horas extra'],
            [[m(s) + (' (mínimo)' if s == IMM else ''), m(hx(s)['ho']), m(hx(s)['he']), m(hx(s, q=5)['tot']), m(hx(s, q=10)['tot']), m(hx(s, q=20)['tot'])] for s in SUELDOS])

T_F = table(['Jornada semanal', 'Vigencia', 'Factor hora extra (×1,5)', 'Hora extra con $800.000'], [
    ['45 horas', 'hasta el 25/04/2024', dec(fac(45)), m(800000 * fac(45))],
    ['44 horas', '26/04/2024 al 25/04/2026', dec(fac(44)), m(800000 * fac(44))],
    ['42 horas', 'desde el 26/04/2026 (hoy)', dec(fac(42)), m(800000 * fac(42))],
    ['40 horas', 'desde el 26/04/2028', dec(fac(40)), m(800000 * fac(40))]])

# casos
E1 = hx(IMM, q=12)
E2 = hx(950000, q=16)
E3 = hx(1300000, q=8, r=100)
E4 = hx(420000, j=30, q=6)
SEM = 200000 / 42 * 1.5
E5a = hx(900000, q=10)          # con 42 h
E5b = 900000 * fac(44) * 10      # misma cosa calculada con 44 h

form = ('<form class="card" id="form" onsubmit="return false"><h2>Tus datos</h2>'
        '<label class="f"><span>Sueldo base mensual ($)</span><input id="s" inputmode="decimal" value="800.000"><small>El sueldo convenido para la jornada ordinaria. Sin gratificación, bonos ni colación.</small></label>'
        '<label class="f"><span>Jornada semanal</span><select id="j">'
        '<option value="42" selected>42 horas (vigente desde 26/04/2026)</option>'
        '<option value="44">44 horas (26/04/2024 al 25/04/2026)</option>'
        '<option value="45">45 horas (hasta 25/04/2024)</option>'
        '<option value="40">40 horas (desde 26/04/2028 o pactada)</option>'
        '<option value="30">30 horas (jornada pactada menor)</option>'
        '<option value="20">20 horas (jornada parcial)</option>'
        '</select><small>Usa la jornada de tu contrato si es menor que 42 horas.</small></label>'
        '<label class="f"><span>Horas extra en el mes</span><input id="q" inputmode="decimal" value="10"><small>Máximo legal: 2 horas por día.</small></label>'
        '<label class="f"><span>Recargo (%)</span><input id="r" inputmode="decimal" value="50"><small>La ley exige al menos 50 %. Si tu contrato dice más (por ejemplo 100 %), escríbelo aquí.</small></label>'
        '</form>')

calc = r'''function calc(){const s=num('s'),j=parseInt($('j').value,10)||42,q=num('q'),rv=$('r')?String($('r').value).trim():'',r=rv===''?50:num('r'),IMM=553553,b=j>=42?Math.max(s,IMM):s,ho=b*28/(30*4*j),f=28/(30*4*j)*(1+r/100),hx=b*f;
 let n='<p class="note">Fórmula de la Dirección del Trabajo: sueldo ÷ 30 × 28 ÷ ('+j+' × 4) × '+nf(1+r/100,2)+'. Las horas extra se pagan junto con el sueldo del mes y son imponibles.</p>';
 if(j>=42&&s>0&&s<IMM)n+='<p class="note">Tu sueldo es menor que el ingreso mínimo ($553.553): la ley manda calcular las horas extra sobre el ingreso mínimo.</p>';
 if(r<50)n+='<p class="note">Ojo: el recargo legal mínimo es 50 %. Un pacto por menos no vale.</p>';
 return big('Pago por horas extra',mf(hx*q),nf(q,1)+' h × '+mf(hx))+kv([['Valor hora ordinaria',mf(ho)],['Factor hora extra',nf(f,7)],['Valor hora extra (+'+nf(r,0)+'%)',mf(hx)],['Total del mes',mf(hx*q),'t']])+n}'''

ART = f'''<h2 id="cuanto">¿Cuánto vale una hora extra en Chile en 2026?</h2>
<p>Una hora extra vale lo mismo que una hora normal de tu sueldo, más la mitad. Eso es el recargo del 50 %, el mínimo que fija el artículo 32 del Código del Trabajo. Si ganas $800.000 al mes con jornada de 42 horas, tu hora normal vale {m(D['ho'])} y tu hora extra, {m(D['he'])}. Diez horas extra en el mes suman {m(D['tot'])}.</p>
<p>La Dirección del Trabajo (DT) da un atajo: multiplica tu sueldo mensual por <b>0,0083333</b> y tienes el valor de una hora extra. Ese número se llama "factor". Sirve para la jornada de 42 horas, que rige desde el 26 de abril de 2026. Si tu liquidación todavía usa 0,0079545, está calculando con 44 horas, y eso quedó atrás.</p>
<p>Con el sueldo mínimo de $553.553 la hora extra vale {m(hx(IMM)['he'])}. Para quienes buscan "horas extras con sueldo mínimo": 10 horas son {m(hx(IMM, q=10)['tot'])} y 20 horas, {m(hx(IMM, q=20)['tot'])}.</p>
<div id="ex-table">{T_S}</div>
<p class="note">Calculado con esta calculadora: jornada de 42 horas, recargo 50 %. Montos brutos, antes de AFP, salud y seguro de cesantía.</p>

<h2 id="formula">La fórmula, sin enredos</h2>
<p>Piensa en tu sueldo como el pago de un mes de 30 días. La fórmula hace tres cosas: pasa el sueldo a días, junta 28 días (4 semanas) y reparte ese monto entre las horas que trabajas en esas 4 semanas.</p>
<ol>
<li>Sueldo ÷ 30 = valor de un día. Con $800.000: $26.667.</li>
<li>× 28 = valor de 4 semanas. Da $746.667.</li>
<li>÷ (42 × 4) = ÷ 168 horas. Da {m(D['ho'])}: tu hora ordinaria.</li>
<li>× 1,5 = {m(D['he'])}: tu hora extra.</li>
</ol>
<p>Escrito en una línea: <i>hora extra = sueldo ÷ 30 × 28 ÷ (jornada semanal × 4) × 1,5</i>. Si haces la cuenta, 28 ÷ (30 × 168) × 1,5 da justo 0,0083333. Por eso el factor funciona.</p>
<p>¿Qué sueldo se usa? El sueldo convenido para la jornada ordinaria, o sea tu sueldo base. La gratificación, los bonos, las comisiones y la colación no entran. Y hay un piso: si el sueldo es menor que el ingreso mínimo, la DT dice que las horas extra se calculan sobre el ingreso mínimo. Con jornada de 42 horas, esta calculadora lo aplica sola.</p>
<p>Si te pagan por semana, la cuenta es más corta: sueldo semanal ÷ horas de la semana × 1,5. El ejemplo de la DT: $200.000 a la semana con 42 horas da $4.762 la hora normal y {m(SEM)} la hora extra.</p>

<h2 id="factor">Tabla de factores: 45, 44, 42 y 40 horas</h2>
<p>La Ley 21.561, que la gente conoce como "ley de 40 horas", baja la jornada máxima por etapas. Cada vez que baja, tu hora vale un poco más, porque el mismo sueldo se reparte en menos horas. El factor cambia así:</p>
<div id="factores">{T_F}</div>
<p class="note">Factores calculados con la fórmula de la DT (sueldo ÷ 30 × 28 ÷ (jornada × 4) × 1,5). Fechas: Dirección del Trabajo.</p>
<p>Un ejemplo para ver la diferencia. Andrea gana $900.000 y hace 10 horas extra al mes. Con 44 horas recibía {m(E5b)}. Con 42 horas recibe {m(E5a['tot'])}. Son {m(E5a['tot'] - E5b)} más al mes por las mismas horas, sin que nadie le subiera el sueldo. La rebaja de jornada no puede bajarte el sueldo, así que la cuenta solo puede subir.</p>
<p>La próxima baja es a 40 horas, el 26 de abril de 2028. Ahí el factor sube a {dec(fac(40))}. Con $800.000 la hora extra pasará de {m(D['he'])} a {m(800000 * fac(40))}.</p>
<p>¿Cómo se aplicó la baja de 44 a 42? Si empresa y trabajador no se pusieron de acuerdo, la DT indicó que el empleador debía restar 2 horas a la semana al final de la jornada diaria: una hora en dos días, si trabajas 5 días, o 50 minutos en dos días y 20 en un tercero, si trabajas 6.</p>

<h2 id="reglas">Las reglas del artículo 32: cuándo una hora es extra</h2>
<p>Es hora extra todo lo que trabajas por sobre tu jornada pactada, o por sobre las 42 horas si tu contrato dice más. Si tu contrato es de 30 horas y un día trabajas 2 horas más, esas 2 horas también son extra, aunque no llegues a 42.</p>
<p>Para hacerlas, la ley pide un pacto por escrito, firmado antes. Ese pacto solo sirve para necesidades temporales de la empresa y dura como máximo 3 meses; se puede renovar si la necesidad sigue. No se pueden hacer más de <b>2 horas extra por día</b>. Con 5 días de trabajo, eso da como máximo 10 horas a la semana; con 6 días, 12.</p>
<p>¿Y si no firmaste nada? Si trabajaste más de tu jornada y tu jefe lo sabía, la DT dice que igual son horas extra y se pagan con recargo. La falta de pacto es problema del empleador, no tuyo.</p>
<p>Las horas extra son voluntarias. Se pagan junto con el sueldo del mes en que las hiciste, no al final del año ni "cuando haya plata".</p>

<h2 id="domingo">Horas extra al 100 %, en domingo, feriado o de noche</h2>
<p>Mucha gente busca "cuándo se pagan las horas extra al 100 en Chile". La respuesta corta: la ley no lo exige. El recargo legal es 50 % para todas las horas extra, sean en día hábil, domingo, festivo o de noche. Lo que sí puede pasar es que tu contrato individual o el contrato colectivo de tu sindicato pacte un recargo mayor, por ejemplo 100 % para domingos y feriados. En ese caso manda lo pactado.</p>
<p>Así cambia la cuenta con $1.300.000 de sueldo y 8 horas en un feriado:</p>
''' + table(['Recargo', 'Hora extra', '8 horas'], [
    ['50 % (legal)', m(hx(1300000)['he']), m(hx(1300000, q=8)['tot'])],
    ['75 % (pactado)', m(hx(1300000, r=75)['he']), m(hx(1300000, q=8, r=75)['tot'])],
    ['100 % (pactado)', m(E3['he']), m(E3['tot'])]]) + f'''
<p class="note">Calculado con esta calculadora (jornada 42 horas). En el campo "Recargo" puedes escribir el porcentaje de tu contrato.</p>

<h2 id="ejemplos">Cuatro casos con números</h2>
<h3>Sueldo mínimo y 12 horas extra</h3>
<p>Diego gana el mínimo, $553.553, con 42 horas. Su hora extra vale {m(E1['he'])}. En noviembre hizo 12 horas: {m(E1['tot'])} brutos más en la liquidación.</p>
<h3>Bodega en temporada alta</h3>
<p>Valentina gana $950.000 en una bodega. En diciembre firma un pacto por 2 horas diarias durante 8 días hábiles: 16 horas. Cada una vale {m(E2['he'])}; en total, {m(E2['tot'])}. Si el peak sigue en enero, pueden renovar el pacto, pero nunca por más de 3 meses cada vez.</p>
<h3>Contrato con recargo del 100 %</h3>
<p>Marcelo gana $1.300.000 y su contrato colectivo paga 100 % las horas en feriado. Un feriado hizo 8 horas extra, por sobre su jornada: hora extra de {m(E3['he'])}, total {m(E3['tot'])}. Con el recargo legal de 50 % habrían sido {m(hx(1300000, q=8)['tot'])}.</p>
<h3>Jornada de 30 horas (part time)</h3>
<p>Fernanda trabaja 30 horas a la semana por $420.000. Para ella, la fórmula usa 30 horas: {m(E4['base'])} ÷ 30 × 28 ÷ 120 = {m(E4['ho'])} la hora normal y {m(E4['he'])} la extra. Seis horas por sobre su jornada pactada son {m(E4['tot'])}, aunque en esas semanas no haya llegado a 42 horas.</p>

<h2 id="liquidacion">En tu liquidación: descuentos, días libres y errores comunes</h2>
<p>En la liquidación las horas extra aparecen como "horas extraordinarias" o "sobresueldo". La ley las considera remuneración, así que pagan cotizaciones: AFP, salud y seguro de cesantía. Lo que ves en esta calculadora es el monto bruto; a tu cuenta llega menos. También suben la base de la <a href="/cl/calculadora-gratificacion-legal.html">gratificación legal</a> de ese mes, si estás bajo el tope.</p>
<p>Desde la ley de 40 horas existe otra opción: cambiar horas extra por días libres. Si lo pactan por escrito, puedes compensarlas con hasta 5 días hábiles adicionales de vacaciones al año, que debes usar dentro de los 6 meses siguientes. Es voluntario para ambos. Nuestra opinión: si estás juntando días para un viaje, conviene; si necesitas la plata, pide el pago.</p>
<p>Errores que conviene revisar:</p>
<ul>
<li>Factor viejo. Si tu empresa sigue usando 0,0079545 (44 horas) después del 26 de abril de 2026, te está pagando de menos cada hora extra.</li>
<li>Base equivocada. El recargo va sobre el sueldo base. No sobre el sueldo base más gratificación, pero tampoco sobre un sueldo base "rebajado" bajo el mínimo.</li>
<li>Horas que no aparecen. Si marcaste salida tarde con conocimiento de tu jefatura, esas horas son extra aunque no exista pacto.</li>
<li>Más de 2 horas al día. La ley no lo permite, pero si igual las trabajaste, se pagan como horas extra.</li>
</ul>
<p>Si algo no cuadra, primero pide a Recursos Humanos el detalle del cálculo. Si no se arregla, puedes hacer una denuncia en la Dirección del Trabajo, en línea o en la inspección de tu comuna. Quienes trabajan en el sector público no se rigen por el Código del Trabajo sino por el Estatuto Administrativo, que tiene reglas propias; esta calculadora no sirve para ese caso.</p>
'''

FAQ = [
    ('¿Cómo se calculan las horas extra en Chile en 2026?',
     f'Sueldo base ÷ 30 × 28 ÷ (42 × 4) × 1,5. Es lo mismo que multiplicar el sueldo por 0,0083333. Con $800.000, una hora extra vale {m(D["he"])}.'),
    ('¿Cuál es el factor de horas extra con 42 horas?',
     '0,0083333. Con 44 horas era 0,0079545 y con 45 horas, 0,0077778. Desde el 26 de abril de 2028, con 40 horas, será 0,0087500.'),
    ('¿Cuánto vale la hora extra con el sueldo mínimo?',
     f'Con $553.553 y 42 horas, {m(hx(IMM)["he"])} por hora. Diez horas extra son {m(hx(IMM, q=10)["tot"])} brutos.'),
    ('¿Cuántas horas extra se pueden hacer en Chile?',
     'Como máximo 2 por día, con pacto escrito por necesidades temporales que dura hasta 3 meses y se puede renovar. Con 5 días de trabajo son hasta 10 a la semana.'),
    ('¿Cuándo se pagan las horas extra al 100 % en Chile?',
     'Solo si lo dice tu contrato o el contrato colectivo. La ley fija un recargo mínimo de 50 % para todas las horas extra, también en domingo, feriado o de noche.'),
    ('¿Las horas extra son imponibles?',
     'Sí. Son remuneración (sobresueldo) y se les descuenta AFP, salud y seguro de cesantía, igual que al sueldo.'),
    ('¿Son obligatorias las horas extra en Chile?',
     'No. Se hacen por pacto escrito y para necesidades temporales. Pero si trabajaste más de tu jornada con conocimiento del empleador, se pagan como extra aunque no haya pacto.'),
    ('¿Cómo se calculan las horas extra en jornada parcial?',
     f'Con la misma fórmula, usando tu jornada pactada. Con $420.000 y 30 horas, la hora extra vale {m(E4["he"])}. Cuenta como extra lo que pasa de tu jornada, aunque no llegues a 42 horas.'),
    ('¿Cuándo se pagan las horas extra?',
     'Junto con el sueldo del mes en que las hiciste. También puedes pactar cambiarlas por hasta 5 días hábiles adicionales de vacaciones al año, a usar dentro de 6 meses.'),
    ('¿Cuánto más pagan las horas extra desde que la jornada bajó a 42 horas?',
     f'Con $900.000 y 10 horas extra al mes, de {m(E5b)} a {m(E5a["tot"])}: {m(E5a["tot"] - E5b)} más, porque el sueldo se reparte en menos horas.'),
]

SRC = (f'<p class="note" style="overflow-wrap:anywhere">Fuentes oficiales (revisadas el {CHK}): '
       '<a href="https://www.dt.gob.cl/portal/1628/w3-article-95182.html" rel="nofollow">DT – valor de la hora extra con sueldo mensual</a>; '
       '<a href="https://www.dt.gob.cl/portal/1628/w3-article-60191.html" rel="nofollow">DT – hora extra con sueldo semanal</a>; '
       '<a href="https://www.dt.gob.cl/portal/1628/w3-article-60151.html" rel="nofollow">DT – qué es la jornada extraordinaria</a>; '
       '<a href="https://www.dt.gob.cl/portal/1628/w3-article-60174.html" rel="nofollow">DT – sobre qué se calculan las horas extra</a>; '
       '<a href="https://dt.gob.cl/portal/1628/w3-article-60173.html" rel="nofollow">DT – recargo en domingo, festivo o noche</a>; '
       '<a href="https://dt.gob.cl/portal/1626/articles-127100_archivo_01.pdf" rel="nofollow">DT – Jornada de trabajo (42 y 40 horas)</a>; '
       '<a href="https://www.dt.gob.cl/legislacion/1624/articles-129189_recurso_pdf.pdf" rel="nofollow">DT – dictamen sobre la rebaja a 42 horas</a>; '
       '<a href="https://www.dt.gob.cl/portal/1626/w3-article-127094.html" rel="nofollow">DT – compensar horas extra con días de feriado</a>; '
       '<a href="https://www.dt.gob.cl/portal/1626/w3-article-99279.html" rel="nofollow">DT – Las remuneraciones</a>; '
       '<a href="https://dt.gob.cl/portal/1628/w3-article-60141.html" rel="nofollow">DT – ingreso mínimo mensual</a>. '
       'Ejemplos calculados con esta calculadora. Cálculo referencial; confirma tu caso con la Dirección del Trabajo.</p>')

ART += '<h2 id="faq" style="margin-top:22px">Preguntas frecuentes</h2>' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + SRC

TITLE = 'Calculadora horas extra Chile 2026: factor 0,0083333 (42 horas)'
DESC = 'Calcula tus horas extras en Chile con la jornada de 42 horas: recargo 50 %, factor 0,0083333, máximo 2 horas al día. Sueldo mínimo: $4.613 por hora extra.'

if __name__ == '__main__':
    out = build(P, TITLE, DESC, ART, FAQ, form=form, calc=calc)
    add_top(out, [('Por', 'Equipo editorial de Hong Life Calculators'), ('Revisado el', CHK), ('Fuentes', 'Dirección del Trabajo')],
            [('form', 'Calculadora'), ('cuanto', 'Cuánto vale en 2026'), ('formula', 'La fórmula'), ('factor', 'Factores 45, 44, 42, 40 h'),
             ('reglas', 'Reglas del artículo 32'), ('domingo', 'Al 100 %, domingo y feriado'), ('ejemplos', 'Cuatro casos'),
             ('liquidacion', 'Liquidación y errores'), ('faq', 'Preguntas frecuentes')],
            'En esta página', views=('#ex-table', 'es'))
    print(out)
    for k, v in [('D', D), ('E1', E1), ('E2', E2), ('E3', E3), ('E4', E4), ('E5a', E5a)]:
        print(k, {a: round(b, 4) for a, b in v.items()})
    print('E5b', E5b, 'SEM', SEM, 'IMM10', hx(IMM, q=10)['tot'])
