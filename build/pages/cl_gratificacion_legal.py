"""/cl/calculadora-gratificacion-legal.html (18/12/2026) — español de Chile, CLP $1.234.567.

Fórmula original: gratificación mensual = mín(25 % × remuneración, 4,75 × IMM ÷ 12); anual = mensual × 12. Correcta
para el sistema del art. 50 del Código del Trabajo con IMM $553.553 (vigente al 31/12/2026, Ley 21.830).
Calculadora ampliada (se conservan los ids s e imm):
  - nuevo #m meses trabajados en el año (1–12): anual = mín(25 % × remuneración × meses, 4,75 IMM × meses ÷ 12)
    (art. 52: proporción a los meses trabajados; la DT cuenta solo meses completos, Ord. 5623 de 2017).
  - salida adicional: sueldo desde el que se llega al tope (4,75 IMM ÷ 12 ÷ 0,25) y total anual.
  Valores por defecto 600.000 / 553.553 / 12 → $150.000 al mes, $1.800.000 al año (como antes; Playwright #out igual).
El cálculo está dentro de esta página; /cl/calculadora-sueldo-minimo.html y /cl/calculadora-horas-extra.html usan
553.553 como sueldo mínimo, que es correcto → no hace falta script de parche.

Fuentes oficiales revisadas el 18/12/2026:
- Diario Oficial 22/06/2026, Ley 21.830: IMM $553.553 (18–65 años), $412.938 (menores de 18 y mayores de 65),
  $356.815 (fines no remuneracionales) desde el 1/05/2026; desde el 1/01/2027 reajuste por IPC mayo–diciembre 2026,
  decreto de Hacienda a más tardar el 15/01/2027; nuevo proyecto con vigencia 1/07/2027.
- Diario Oficial 28/06/2025, Ley 21.751: IMM $529.000 desde el 1/05/2025 y $539.000 desde el 1/01/2026.
  mintrab.gob.cl "Reajuste al ingreso mínimo mensual": $539.000 desde el 1/01/2026.
- Dirección del Trabajo (dt.gob.cl/portal/1628/):
  w3-article-60162 (art. 50: 25 % de lo devengado en el año, tope 4,75 IMM según el IMM vigente al 31 de diciembre;
  anticipos reajustados por IPC y descontados); w3-article-60150 (4 requisitos: establecimiento, fines de lucro,
  contabilidad, utilidades líquidas; 30 %; utilidad tributaria menos 10 % del capital propio; sin pérdidas anteriores);
  w3-article-60160 (art. 47: 30 % repartido en proporción a las remuneraciones anuales); w3-article-60164 (beneficio
  anual, se paga normalmente en abril; anticipos por acuerdo, se liquidan en abril); w3-article-60158 (art. 52:
  proporcional a meses trabajados, mes = fecha a fecha, fracciones no cuentan; Ord. 5623 de 2017);
  w3-article-60169 (licencia médica, maternal o accidente: derecho a gratificación por ese período, considerar el subsidio);
  w3-article-60166 (anticipo mensual no se paga por días de licencia; el subsidio lo incluye; Dict. 4930/60 de 2013);
  w3-article-60172 (con pérdida no hay obligación; devolución de anticipos con autorización escrita, máx. 15 % de la
  remuneración, o en el finiquito); laborito w3-article-60134 (gratificación es remuneración art. 42; no se puede
  enterar el sueldo base con la gratificación mensual).
- Superintendencia de Pensiones (spensiones.cl w3-article-7043): gratificaciones son remuneración imponible, imponible
  en el mes en que se perciben; puede prorratearse en los meses a que corresponde para el tope imponible.
No se pudo abrir hoy: bcn.cl/leychile (texto del Código del Trabajo; permiso no concedido) – se usaron los dictámenes de la DT.
Dejado fuera (no verificado): tope imponible 2026 en UF, tramos del impuesto único sobre la gratificación, monto del IMM
2027, gratificación de trabajadoras de casa particular, normas especiales del sector público y Fuerzas Armadas.
"""
import sys
sys.path.insert(0, '/home/claude/honglifecalc/build')
from decimal import Decimal, ROUND_HALF_UP
from enrich_lib import build, table, add_top

P = '/cl/calculadora-gratificacion-legal.html'
CHK = '18 de diciembre de 2026'
IMM = 553553

SUMMARY = ('La gratificación legal del artículo 50 en Chile es el <b>25 %</b> de la remuneración mensual, con un tope de 4,75 '
           'ingresos mínimos al año. Con el ingreso mínimo de $553.553 vigente al 31 de diciembre de 2026, el tope es '
           '$2.629.377 al año, o <b>$219.115 al mes</b>; con sueldo mínimo la gratificación mensual es $138.388.')


def rnd(x):
    return int(Decimal(repr(x)).quantize(Decimal('1'), ROUND_HALF_UP))


def m(x):
    return '$' + f'{rnd(x):,}'.replace(',', '.')


def grat(s, imm=IMM, meses=12):
    tm = 4.75 * imm / 12
    g = min(.25 * s, tm)
    an = min(.25 * s * meses, 4.75 * imm * meses / 12)
    return dict(p=.25 * s, tm=tm, g=g, an=an, tope=g < .25 * s)


D = grat(600000)
TOPE_SUELDO = 4.75 * IMM / 12 / .25
SUELDOS = [IMM, 700000, TOPE_SUELDO, 1000000, 1500000, 2500000]
T_S = table(['Remuneración mensual', '25 %', 'Gratificación mensual', 'Al año (12 meses)'],
            [[m(s) + (' (sueldo mínimo)' if s == IMM else ' (justo el tope)' if s == TOPE_SUELDO else ''), m(.25 * s), m(grat(s)['g']), m(grat(s)['an'])] for s in SUELDOS])

TM539 = 4.75 * 539000 / 12
TM553 = 4.75 * IMM / 12
ANT26 = 4 * TM539 + 8 * TM553
TOPE26 = 4.75 * IMM
TOPE25 = 4.75 * 529000

E1 = grat(IMM)
E2 = grat(750000 + 90000)
E3 = grat(1200000)
E4 = grat(900000, meses=5)
E5 = grat(650000, meses=7)

form = ('<form class="card" id="form" onsubmit="return false"><h2>Tus datos</h2>'
        '<label class="f"><span>Remuneración mensual ($)</span><input id="s" inputmode="decimal" value="600.000"><small>Sueldo base más horas extra, comisiones y bonos del mes. No incluye colación ni movilización.</small></label>'
        '<label class="f"><span>Ingreso mínimo mensual vigente ($)</span><input id="imm" inputmode="decimal" value="553.553"><small>$553.553 desde el 1 de mayo de 2026 (Ley 21.830). Para el tope anual cuenta el vigente al 31 de diciembre.</small></label>'
        '<label class="f"><span>Meses completos trabajados en el año</span><input id="m" inputmode="numeric" value="12"><small>Si entraste o saliste durante el año, la gratificación es proporcional a los meses completos.</small></label>'
        '</form>')

calc = r'''function calc(){const s=num('s'),imm=num('imm')||553553,mv=$('m')?String($('m').value).trim():'',mm=mv===''?12:Math.min(12,Math.max(0,Math.round(num('m')))),tm=4.75*imm/12,g=Math.min(.25*s,tm),an=Math.min(.25*s*mm,4.75*imm*mm/12);
 return big('Gratificación mensual',mf(g),g<.25*s?'se aplica el tope':'25% de la remuneración')+kv([['25% de la remuneración',mf(.25*s)],['Tope mensual (4,75 IMM ÷ 12)',mf(tm)],['Desde este sueldo se llega al tope',mf(tm/.25)],['Meses considerados',String(mm)],['Gratificación anual',mf(an),'t']])+'<p class="note">Sistema del artículo 50 del Código del Trabajo. Es imponible: se le descuentan AFP, salud y seguro de cesantía.</p>'}'''

ART = f'''<h2 id="cuanto">¿Cuánto es la gratificación legal en Chile en 2026?</h2>
<p>Si tu empleador usa el sistema del artículo 50 del Código del Trabajo, que es el que aparece en casi todas las liquidaciones de sueldo, te corresponde el <b>25 %</b> de lo que ganas, con un tope. El tope es 4,75 ingresos mínimos mensuales (IMM) al año. Con el IMM de $553.553 eso da {m(TOPE26)} al año, o <b>{m(TM553)}</b> al mes si se paga mensualmente.</p>
<p>Con sueldo mínimo la cuenta es fácil: 25 % de $553.553 = {m(E1['g'])}. Queda bajo el tope, así que se paga entera. Sumando sueldo y gratificación, el bruto mensual es {m(IMM + E1['g'])}.</p>
<p>¿Desde qué sueldo se llega al tope? Desde <b>{m(TOPE_SUELDO)}</b> de remuneración mensual. Ahí el 25 % ya es igual a {m(TM553)}, y si ganas más, la gratificación no sube. Por eso alguien que gana $1.000.000 y alguien que gana $3.000.000 reciben la misma gratificación mensual.</p>
<div id="ex-table">{T_S}</div>
<p class="note">Calculado con esta calculadora (IMM $553.553, 12 meses). La gratificación mensual nunca pasa de {m(TM553)}.</p>

<h2 id="calcular">Cómo se calcula la gratificación legal, paso a paso</h2>
<p>La Dirección del Trabajo (DT) lo explica así: se suman las remuneraciones mensuales que devengaste en el año, se saca el 25 % y se compara con 4,75 IMM. Si el 25 % es menor, se paga el 25 %. Si es mayor, el empleador puede pagar solo el tope. "Devengado" quiere decir lo que ganaste por tu trabajo en ese año, aunque te lo hayan pagado después.</p>
<ol>
<li>Suma tu remuneración del año: sueldo base, horas extra, comisiones y bonos. Las asignaciones de colación, movilización y pérdida de caja, los viáticos razonables y la asignación familiar no son remuneración (artículo 41).</li>
<li>Calcula el 25 %.</li>
<li>Calcula el tope: 4,75 × el IMM vigente al 31 de diciembre. En 2026 son {m(TOPE26)}.</li>
<li>Te pagan el menor de los dos.</li>
</ol>
<p>En la práctica casi nadie espera a fin de año. Lo común es que en el contrato se pacte un anticipo mensual: 25 % del sueldo del mes con tope de 4,75 IMM ÷ 12. Es lo que ves en la liquidación como "gratificación legal" o "gratificación art. 50". La ley no obliga a pagarla así; es un acuerdo. Cuando se paga por anticipos, el empleador revisa el año completo (normalmente en abril) y paga la diferencia si quedó algo pendiente. Los anticipos se reajustan por IPC antes de restarlos.</p>

<h2 id="tope2026">El tope cambió durante 2026</h2>
<p>Este año hubo dos ingresos mínimos. De enero a abril rigió $539.000 (Ley 21.751) y desde el 1 de mayo rige $553.553 (Ley 21.830, publicada el 22 de junio con efecto retroactivo). El tope mensual de los anticipos cambió con ellos:</p>
''' + table(['Período', 'Ingreso mínimo', 'Tope mensual (4,75 IMM ÷ 12)', 'Tope anual (4,75 IMM)'], [
    ['2025 (cierre al 31/12/2025)', '$529.000', m(4.75 * 529000 / 12), m(TOPE25)],
    ['Enero–abril 2026', '$539.000', m(TM539), m(4.75 * 539000)],
    ['Mayo–diciembre 2026', '$553.553', m(TM553), m(TOPE26)],
    ['Enero 2027', 'se reajusta por IPC', 'pendiente', 'decreto a más tardar el 15/01/2027']]) + f'''
<p>Para el tope anual cuenta el IMM vigente al 31 de diciembre, o sea $553.553. Quien estuvo en el tope todo 2026 y cobró anticipos recibió 4 meses de {m(TM539)} y 8 de {m(TM553)}, en total {m(ANT26)}. El tope anual es {m(TOPE26)}. La diferencia es de unos {m(TOPE26 - ANT26)} antes de reajustar los anticipos por IPC; con el reajuste queda algo menos. Revisa tu liquidación de abril de 2027.</p>
<p>¿Y en 2027? La Ley 21.830 dice que el ingreso mínimo de 18 a 65 años sube el 1 de enero de 2027 según el IPC de mayo a diciembre de 2026. El monto exacto lo fija un decreto del Ministerio de Hacienda a más tardar el 15 de enero de 2027. Cuando salga, cambia el número del campo "ingreso mínimo" en la calculadora y verás el tope nuevo. Además, la ley obliga al Gobierno a enviar al Congreso, a más tardar en junio de 2027, un proyecto con un nuevo reajuste que regiría desde el 1 de julio de 2027.</p>

<h2 id="ejemplos">Cinco casos con números</h2>
''' + table(['Caso', 'Datos', 'Mensual', 'Año'], [
    ['Sueldo mínimo', m(IMM) + ', 12 meses', m(E1['g']), m(E1['an'])],
    ['Con horas extra', '$750.000 + $90.000 de horas extra', m(E2['g']), m(E2['an'])],
    ['Sueldo sobre el tope', '$1.200.000, 12 meses', m(E3['g']), m(E3['an'])],
    ['Entró en agosto', '$900.000, 5 meses completos', m(E4['g']), m(E4['an'])],
    ['Renunció en julio', '$650.000, 7 meses completos', m(E5['g']), m(E5['an'])]]) + f'''
<p class="note">Todos los valores salen de esta calculadora con IMM $553.553.</p>
<h3>Horas extra suben la gratificación</h3>
<p>Camila gana $750.000 de sueldo base y un mes hizo horas extra por $90.000. Su remuneración de ese mes es $840.000, y el 25 % es {m(E2['g'])}. Todavía está bajo el tope de {m(TM553)}. Si el mes siguiente no hace horas extra, la gratificación vuelve a {m(750000 * .25)}.</p>
<h3>Sueldo sobre el tope</h3>
<p>Con $1.200.000 el 25 % serían $300.000, pero se paga el tope: {m(E3['g'])} al mes y {m(E3['an'])} al año. Si te ofrecen un aumento de $1.200.000 a $1.400.000, la gratificación no cambia; el aumento se nota solo en el sueldo base.</p>
<h3>Entró a trabajar a mitad de año</h3>
<p>Matías entró el 1 de agosto con $900.000. Al 31 de diciembre lleva 5 meses completos. El 25 % sería $225.000 al mes, sobre el tope. Con anticipos recibe {m(E4['g'])} al mes; en el año, {m(E4['an'])}, que es el tope anual por 5/12. Un mes cuenta de fecha a fecha (del 15 de agosto al 15 de septiembre también vale), y los días sueltos que no completan un mes no se pagan.</p>

<h2 id="art47">Artículo 47 o artículo 50: ¿cuál me toca?</h2>
<p>La ley obliga a gratificar a las empresas que cumplen cuatro condiciones a la vez: tienen un establecimiento minero, industrial, comercial o agrícola (u otro), persiguen fines de lucro (las cooperativas son la excepción), deben llevar libros de contabilidad y tuvieron utilidades líquidas en el año. Si falta una, no hay gratificación legal obligatoria. Una fundación sin fines de lucro, por ejemplo, no está obligada.</p>
<p>La empresa que cumple elige el sistema. Con el artículo 47 reparte al menos el <b>30 %</b> de la utilidad líquida entre todos los trabajadores, en proporción a lo que ganó cada uno en el año. La utilidad líquida es la utilidad tributaria menos el 10 % del capital propio; las pérdidas de años anteriores no se descuentan. Con el artículo 50 paga el 25 % de las remuneraciones con tope de 4,75 IMM, sin importar cuánto ganó la empresa.</p>
<p>Un ejemplo del artículo 47 con números inventados: una pyme tiene utilidad líquida de $40.000.000 y paga $200.000.000 en remuneraciones al año. El 30 % de la utilidad son $12.000.000. El factor es 12.000.000 ÷ 200.000.000 = 0,06. Una trabajadora que ganó $9.600.000 en el año recibe $576.000. Con el artículo 50 recibiría $2.400.000, porque el 25 % de $9.600.000 está bajo el tope. Por eso a la mayoría de los trabajadores con sueldos medios les conviene el artículo 50, y por eso casi todas las empresas lo usan: es predecible.</p>

<h2 id="casos">Licencia médica, pérdidas y otros casos</h2>
<p><b>Licencia médica o prenatal.</b> Si estuviste con licencia por enfermedad, maternidad o accidente, igual tienes derecho a gratificación por ese tiempo. Cuando se paga en anticipos mensuales, el empleador no paga la gratificación de los días de licencia: el subsidio por incapacidad laboral que recibes en esos días debe incluirla.</p>
<p><b>La empresa tuvo pérdidas.</b> Si al cerrar el año no hubo utilidades, la empresa no estaba obligada a pagar. Si ya pagó anticipos, puede pedir la devolución, pero con límites: descontar del sueldo líquido necesita tu autorización por escrito y no más del 15 % de la remuneración mensual; también puede descontarlo en el finiquito si estás de acuerdo. Además, la pérdida tiene que estar ya revisada por el SII.</p>
<p><b>Sueldo base bajo el mínimo.</b> La gratificación no sirve para completar el sueldo mínimo. Tu sueldo base tiene que ser al menos el IMM ($553.553 en jornada completa) y la gratificación va aparte. Si en tu liquidación el sueldo base es menor y "se completa" con gratificación, eso no corresponde.</p>
<p><b>Descuentos.</b> La gratificación es remuneración, así que es imponible: se le descuentan cotizaciones de AFP, salud y seguro de cesantía. La Superintendencia de Pensiones aclara que se impone en el mes en que se recibe.</p>
<p><b>Gratificación de julio y diciembre.</b> Esa es una figura de Perú. En Chile la ley no manda pagar gratificaciones en fiestas; un aguinaldo de Fiestas Patrias o de Navidad depende de tu contrato o del convenio colectivo.</p>
'''

FAQ = [
    ('¿Cuánto es la gratificación legal en 2026?',
     f'El 25 % de tu remuneración mensual, con un tope de {m(TM553)} al mes ({m(TOPE26)} al año), calculado con el ingreso mínimo de $553.553.'),
    ('¿Cuánto es la gratificación legal del sueldo mínimo?',
     f'{m(E1["g"])} al mes: el 25 % de $553.553. Con sueldo mínimo nunca se llega al tope.'),
    ('¿Cuál es el tope de la gratificación legal 2026?',
     f'4,75 ingresos mínimos al año: {m(TOPE26)}. Pagado mes a mes, {m(TM553)}. De enero a abril, con el mínimo de $539.000, el tope mensual era {m(TM539)}.'),
    ('¿Cómo se calcula la gratificación legal mensual?',
     'Multiplica tu remuneración del mes por 0,25. Si el resultado pasa de 4,75 × ingreso mínimo ÷ 12, se paga solo ese tope.'),
    ('¿Desde qué sueldo se paga el tope de gratificación?',
     f'Desde {m(TOPE_SUELDO)} de remuneración mensual. Sobre ese monto la gratificación queda fija en {m(TM553)}.'),
    ('¿La gratificación legal es imponible?',
     'Sí. Es remuneración, así que se le descuentan AFP, salud y seguro de cesantía, igual que al sueldo.'),
    ('¿Cuándo se paga la gratificación legal?',
     'Es un beneficio anual que se liquida normalmente en abril del año siguiente. La mayoría de las empresas la anticipa cada mes por acuerdo en el contrato y en abril ajusta la diferencia.'),
    ('¿Me corresponde gratificación si tengo 3 meses trabajando?',
     f'Sí, en proporción a los meses completos. Con 3 meses y un sueldo sobre el tope son {m(grat(1200000, meses=3)["an"])}; con sueldo mínimo, {m(grat(IMM, meses=3)["an"])}.'),
    ('¿Cuánto sube la gratificación con el nuevo sueldo mínimo?',
     f'Con sueldo mínimo, de {m(539000 * .25)} a {m(E1["g"])} al mes desde mayo de 2026. El tope mensual subió de {m(TM539)} a {m(TM553)}.'),
    ('¿Qué empresas no pagan gratificación legal?',
     'Las que no persiguen fines de lucro (salvo cooperativas), las que no llevan contabilidad o las que no tuvieron utilidades líquidas en el año.'),
]

SRC = (f'<p class="note">Fuentes oficiales (revisadas el {CHK}): '
       '<a href="https://www.diariooficial.interior.gob.cl/publicaciones/2026/06/22/44481-B/01/2829298.pdf" rel="nofollow">Diario Oficial – Ley 21.830</a>; '
       '<a href="https://www.diariooficial.interior.gob.cl/publicaciones/2025/06/28/44185/01/2665516.pdf" rel="nofollow">Diario Oficial – Ley 21.751</a>; '
       '<a href="https://www.mintrab.gob.cl/reajuste-al-ingreso-minimo-mensual/" rel="nofollow">Ministerio del Trabajo – Ingreso mínimo</a>; '
       '<a href="https://dt.gob.cl/portal/1628/w3-article-60162.html" rel="nofollow">DT – gratificación del 25 %</a>; '
       '<a href="https://dt.gob.cl/portal/1628/w3-article-60150.html" rel="nofollow">DT – cuándo se debe pagar</a>; '
       '<a href="https://dt.gob.cl/portal/1628/w3-article-60160.html" rel="nofollow">DT – reparto del 30 %</a>; '
       '<a href="https://dt.gob.cl/portal/1628/w3-article-60164.html" rel="nofollow">DT – pago mensual</a>; '
       '<a href="https://dt.gob.cl/portal/1628/w3-article-60158.html" rel="nofollow">DT – meses trabajados</a>; '
       '<a href="https://dt.gob.cl/portal/1628/w3-article-60169.html" rel="nofollow">DT – licencia médica</a>; '
       '<a href="https://dt.gob.cl/portal/1628/w3-article-60172.html" rel="nofollow">DT – pérdidas y anticipos</a>; '
       '<a href="https://www.dt.gob.cl/laborito/1614/w3-article-60134.html" rel="nofollow">DT – sueldo base y gratificación</a>; '
       '<a href="https://dt.gob.cl/portal/1628/w3-article-60238.html" rel="nofollow">DT – lo que no es remuneración</a>; '
       '<a href="https://www.spensiones.cl/portal/institucional/594/w3-article-7043.html" rel="nofollow">Superintendencia de Pensiones – remuneración imponible</a>; '
       '<a href="https://www.bcn.cl/leychile/navegar?idNorma=207436" rel="nofollow">Código del Trabajo, arts. 46–52 (BCN)</a>. '
       'Ejemplos calculados con esta calculadora. Cálculo referencial; confirma tu caso con la Dirección del Trabajo.</p>')

ART += '<h2 id="faq" style="margin-top:22px">Preguntas frecuentes</h2>' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + SRC

TITLE = 'Gratificación legal Chile 2026: 25% con tope de $219.115 al mes'
DESC = 'Calcula tu gratificación legal mensual y anual 2026 (art. 50): 25 % del sueldo con tope de 4,75 ingresos mínimos, $219.115 al mes. Sueldo mínimo: $138.388.'

if __name__ == '__main__':
    out = build(P, TITLE, DESC, ART, FAQ, form=form, calc=calc)
    add_top(out, [('Por', 'Hong Life Calculators'), ('Revisado el', CHK), ('Fuentes', 'Dirección del Trabajo, Diario Oficial')],
            [('form', 'Calculadora'), ('cuanto', 'Cuánto es en 2026'), ('calcular', 'Paso a paso'), ('tope2026', 'El tope en 2026'),
             ('ejemplos', 'Cinco casos'), ('art47', 'Artículo 47 o 50'), ('casos', 'Licencias, pérdidas y descuentos'),
             ('faq', 'Preguntas frecuentes')],
            'En esta página', views=('#ex-table', 'es'))
    print(out)
    print({k: round(v, 2) for k, v in dict(TM539=TM539, TM553=TM553, ANT26=ANT26, TOPE26=TOPE26, TOPE25=TOPE25, TS=TOPE_SUELDO).items()})
    for k, v in [('D', D), ('E1', E1), ('E2', E2), ('E3', E3), ('E4', E4), ('E5', E5)]:
        print(k, v)
