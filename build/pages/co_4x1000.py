"""/co/calculadora-4x1000.html (19/12/2026) — español de Colombia, COP $1.234.567.

Fórmula original: GMF = máx(0, retiros − (cuenta exenta ? 350 × UVT : 0)) × 0,004, con UVT=52374 fijo. Correcta para 2026
(UVT $52.374, Resolución DIAN 000238 del 15/12/2025; 350 UVT = $18.330.900). Calculadora ampliada (ids a y e conservados;
por defecto 25.000.000 / exenta → $26.676 como antes):
  - nuevo #u valor de la UVT (por defecto 52.374) para poder usar la UVT 2027 cuando la DIAN la fije.
  - salida adicional: cuánto puedes retirar en el mes sin pagar (350 UVT) y GMF de la misma suma desde una cuenta no exenta.
Otras páginas con la misma constante: /co/salario-neto.html (const UVT=52374) — correcto para 2026; habrá que cambiarlo
el 1/01/2027 cuando la DIAN expida la resolución definitiva (proyecto: $55.673). No es un bug hoy.

Fuentes oficiales revisadas el 19/12/2026:
- DIAN Comunicado de Prensa 128 de 2025: UVT 2026 $52.374, Resolución 000238 del 15/12/2025.
- DIAN Proyecto de resolución del 25/11/2026: UVT 2027 propuesta $55.673 (variación IPC 6,30 %, certificado DANE 217633
  del 8/10/2026); comentarios del 25/11 al 4/12/2026. Al 19/12/2026 no se encontró la resolución definitiva.
- DIAN Concepto General Unificado 1466 de 2017 (GMF): tarifa 4 por mil; art. 879 num. 1: retiros de cuentas de ahorro,
  depósitos electrónicos o tarjetas prepago que no excedan mensualmente 350 UVT, una sola por titular, el titular indica
  a la entidad cuál será la única beneficiada; num. 14: traslados entre cuentas del mismo y único titular en la misma
  entidad están exentos; base gravable art. 874 = valor total de la transacción; agentes de retención art. 876.
- DIAN página GMF (personas, consultada pero NO citada por estar desactualizada): hecho generador art. 871 (disposición de recursos de cuentas corrientes, de ahorro, de
  depósito en el Banco de la República, cheques de gerencia), causación instantánea art. 873. (La misma página muestra un
  desmonte 2019–2022 que no ocurrió; no se usa para la tarifa.)
- Ley 2277 de 2022 (13/12/2022): art. 19 (art. 115 ET: deducible el 50 % del GMF efectivamente pagado, certificado por
  el agente retenedor); art. 65 (nuevo art. 881-1 ET: exención de 350 UVT mensuales sin marcar una única cuenta mediante
  un sistema de información de las entidades; mientras no opere, sigue el num. 1 del art. 879).
No se pudo abrir hoy: normograma.dian.gov.co (robots), secretariasenado.gov.co (bloqueado por proxy).
Dejado fuera (no verificado): exenciones de pensionados (41 UVT) y depósitos de bajo monto (65 UVT) — solo en doctrina de
2017, sin confirmar su texto vigente; reglas concretas de Nequi, Bancolombia, Nu; "GMF provisional"; proyecto de "Ley de
Rescate Económico" (dic. 2026, arts. sobre retención del GMF y traslados entre cuentas del mismo titular) — aún en trámite.
"""
import sys
sys.path.insert(0, '/home/claude/honglifecalc/build')
from decimal import Decimal, ROUND_HALF_UP
from enrich_lib import build, table, add_top

P = '/co/calculadora-4x1000.html'
CHK = '19 de diciembre de 2026'
UVT = 52374
UVT27 = 55673
EX = 350 * UVT
EX27 = 350 * UVT27

SUMMARY = ('El 4x1000 (GMF) es el 0,4 % de cada retiro, pago o transferencia: por cada $1.000 pagas $4, o sea <b>$4.000 por '
           'cada millón</b>. Si tu cuenta de ahorros está marcada como exenta, en 2026 no pagas nada sobre los primeros '
           '$18.330.900 que retires en el mes (350 UVT de $52.374).')


def rnd(x):
    return int(Decimal(repr(x)).quantize(Decimal('1'), ROUND_HALF_UP))


def m(x):
    return '$' + f'{rnd(x):,}'.replace(',', '.')


def gmf(a, exenta=True, uvt=UVT):
    ex = 350 * uvt if exenta else 0
    base = max(0, a - ex)
    return dict(a=a, ex=min(a, ex), base=base, g=base * .004)


D = gmf(25000000)
assert rnd(D['g']) == 26676

MONTOS = [100000, 200000, 300000, 400000, 500000, 1000000, 2000000, 3000000, 4000000, 5000000, 10000000, 20000000, 30000000]
T_M = table(['Monto', '4x1000 (cuenta no exenta)', 'Cuenta exenta, si es todo lo que retiras en el mes'],
            [[m(a), m(gmf(a, False)['g']), m(gmf(a)['g'])] for a in MONTOS])

E1 = gmf(2500000)
E2 = gmf(2500000, False)
E3 = gmf(22000000)
E4 = gmf(40000000)
E5 = gmf(1800000, False)

form = ('<form class="card" id="form" onsubmit="return false"><h2>Tus datos</h2>'
        '<label class="f"><span>Retiros y transferencias del mes ($)</span><input id="a" inputmode="decimal" value="25.000.000"><small>Suma de retiros en cajero, pagos con débito, transferencias a otras personas y pagos de facturas desde la cuenta.</small></label>'
        '<label class="chk"><input type="checkbox" id="e" checked> Es mi cuenta marcada como exenta de GMF</label>'
        '<label class="f"><span>Valor de la UVT ($)</span><input id="u" inputmode="decimal" value="52.374"><small>$52.374 en 2026 (Resolución DIAN 000238 de 2025). Cámbialo cuando la DIAN fije la UVT 2027.</small></label>'
        '</form>')

calc = r'''function calc(){const a=num('a'),e=$('e').checked,uv=$('u')?num('u'):0,U=uv>0?uv:52374,X=350*U,base=Math.max(0,a-(e?X:0)),g=base*.004;
 return big('GMF (4x1000)',mf(g),e?'con exención de 350 UVT':'sin exención')+kv([['Retiros del mes',mf(a)],['Tope exento (350 UVT)',mf(X)],['Monto exento',e?mf(Math.min(a,X)):mf(0)],['Base gravada',mf(base)],['GMF 0,4%',mf(g),'t'],['Mismo monto desde una cuenta no exenta',mf(a*.004)]])+'<p class="note">Por cada $1.000 se cobran $4. El banco descuenta el GMF en el momento de cada retiro; el tope exento se cuenta por mes calendario.</p>'}'''

ART = f'''<h2 id="cuanto">¿Cuánto es el 4x1000?</h2>
<p>El 4x1000 se llama oficialmente gravamen a los movimientos financieros, o GMF. Es un impuesto de 4 pesos por cada 1.000 que sacas de una cuenta. En porcentaje, 0,4 %. Para sacarlo a mano, multiplica el monto por 0,004, o divide entre 1.000 y multiplica por 4.</p>
<p>Unos ejemplos rápidos: el 4x1000 de $100.000 son $400. De $500.000, $2.000. De un millón, <b>$4.000</b>. De 3 millones, $12.000. De 10 millones, $40.000. Si tu cuenta está marcada como exenta, esos montos quedan en cero mientras no pases de {m(EX)} en el mes.</p>
<div id="ex-table">{T_M}</div>
<p class="note">Calculado con esta calculadora (tarifa 4 por mil, UVT 2026 $52.374). La última columna supone que ese es todo lo que sale de la cuenta exenta en el mes.</p>

<h2 id="como">Cómo funciona y cuándo se cobra</h2>
<p>El GMF se cobra cuando "dispones" de plata que está en una cuenta corriente, una cuenta de ahorros o un depósito, y también al girar cheques de gerencia. En la práctica: retiros en cajero, pagos con tarjeta débito, transferencias a otra persona, pagos de servicios desde la cuenta y débitos automáticos. Consignar plata no paga; sacarla, sí.</p>
<p>Es un impuesto instantáneo. No esperas a fin de año: el banco lo descuenta en el mismo momento del movimiento y se lo entrega a la DIAN. Por eso en el extracto ves una línea de "GMF" o "4x1000" al lado de cada retiro. La base es el valor total del movimiento, sin restar comisiones ni retenciones.</p>
<p>¿Por qué cobran el 4x1000 si yo ya pagué impuestos? Porque es un impuesto distinto, que grava el movimiento de la plata, no lo que ganas. Lo cobran todos los bancos y entidades vigiladas que manejan cuentas, incluidas las cooperativas que captan ahorro, así que cambiar de banco no lo elimina. Lo que sí lo reduce es la exención.</p>

<h2 id="exencion">La cuenta exenta: 350 UVT al mes</h2>
<p>La ley deja que cada persona tenga una cuenta libre de 4x1000 hasta cierto monto. Según el artículo 879 del Estatuto Tributario, los retiros de una cuenta de ahorros, depósito electrónico o tarjeta prepago no pagan GMF mientras no pasen de <b>350 UVT al mes</b>. La UVT es una unidad que la DIAN actualiza cada año con la inflación; todos los topes tributarios se expresan en UVT.</p>
''' + table(['Año', 'Valor de la UVT', '350 UVT (tope exento al mes)', 'Estado'], [
    ['2026', '$52.374', m(EX), 'Resolución DIAN 000238 del 15/12/2025'],
    ['2027', '$55.673', m(EX27), 'Proyecto de la DIAN del 25/11/2026; falta la resolución definitiva']]) + f'''
<p class="note">Valor 2027: propuesta de la DIAN, sube 6,30 % según la inflación de clase media certificada por el DANE. Si cambia en la resolución final, escribe el nuevo valor en el campo "Valor de la UVT".</p>
<p>Las reglas de la cuenta exenta, en corto:</p>
<ul>
<li>Una sola por persona, y debe estar solo a tu nombre (un único titular).</li>
<li>Tú eliges cuál y se lo dices al banco: le pides que la "marque" como exenta de GMF. Si tienes varias, solo una puede tenerla.</li>
<li>El tope es mensual. Lo que no usas en un mes no se acumula para el siguiente.</li>
<li>Si te pasas del tope, pagas 4x1000 solo sobre el exceso, no sobre todo.</li>
</ul>
<p>La reforma tributaria de 2022 (Ley 2277) previó un sistema para que la exención de 350 UVT funcione sin marcar una única cuenta, con información compartida entre entidades. Mientras ese sistema no opere, sigue la regla de marcar una. Pregunta en tu banco cómo lo maneja.</p>
<p>¿Sirve para Nequi o para una billetera digital? La ley incluye los depósitos electrónicos y las tarjetas prepago, no solo las cuentas de ahorro. Si tu billetera es uno de esos productos, puedes marcarla; pero recuerda que es una sola exención por persona. Si ya marcaste tu cuenta de nómina en otro banco, tendrías que desmarcarla.</p>

<h2 id="ejemplos">Casos con números</h2>
<h3>Sueldo de 2,5 millones que se gasta todo</h3>
<p>Laura recibe $2.500.000 de sueldo y en el mes los saca todos: arriendo, mercado, transferencias. Si su cuenta de nómina está marcada, paga {m(E1['g'])}. Si no lo está, paga {m(E2['g'])} al mes, o sea {m(E2['g'] * 12)} al año. Ese es el caso más común en que la gente paga 4x1000 sin necesidad: tener la exención marcada en una cuenta que casi no usa.</p>
<h3>Un mes con un pago grande</h3>
<p>Andrés tiene la cuenta exenta y en marzo paga $22.000.000: la cuota inicial de un carro más sus gastos. Los primeros {m(EX)} no pagan. El exceso, {m(E3['base'])}, paga 0,4 %: {m(E3['g'])}. Desde una cuenta no marcada habría pagado {m(22000000 * .004)}.</p>
<h3>El arriendo desde una cuenta no marcada</h3>
<p>Camilo transfiere $1.800.000 de arriendo cada mes desde una cuenta que no está marcada: {m(E5['g'])} al mes, {m(E5['g'] * 12)} al año. Si mueve el pago a su cuenta exenta y no pasa del tope, deja de pagarlos. Pasar plata entre dos cuentas suyas del mismo banco no paga GMF, porque los traslados entre cuentas de un mismo y único titular en la misma entidad están exentos.</p>
<h3>Venta de una moto o un lote: 40 millones</h3>
<p>Si en un mes sacas $40.000.000 de la cuenta exenta, pagas sobre {m(E4['base'])}: {m(E4['g'])}. Si puedes partir el pago en dos meses, por ejemplo 20 y 20 millones, cada mes pagas sobre {m(20000000 - EX)}, o sea {m(gmf(20000000)['g'])} por mes, {m(gmf(20000000)['g'] * 2)} en total. Partirlo ahorra {m(E4['g'] - gmf(20000000)['g'] * 2)}.</p>

<h2 id="renta">El 4x1000 en la declaración de renta</h2>
<p>El GMF que pagaste no se pierde del todo. El artículo 115 del Estatuto Tributario, tal como lo dejó la Ley 2277 de 2022, permite deducir en renta el 50 % del GMF efectivamente pagado en el año, siempre que esté certificado por el banco que lo retuvo. Por eso los bancos entregan el "certificado de GMF" o certificado tributario a comienzos de año.</p>
<p>Si en 2026 pagaste {m(E2['g'] * 12)} como Laura, podrías restar {m(E2['g'] * 6)} de tus ingresos en la declaración. Ojo: deducir no es recuperar esa plata; es bajar la base sobre la que calculas el impuesto. A quien no declara renta esto no le aplica.</p>

<h2 id="errores">Errores comunes y cómo pagar menos</h2>
<p>La forma más simple de pagar menos 4x1000 es tener marcada como exenta la cuenta por la que más plata sale, que casi siempre es la de nómina. Muchas personas abren la cuenta, el banco les pregunta y la marcan en otro producto que luego no usan.</p>
<p>Otros errores:</p>
<ul>
<li>Pensar que el tope es por retiro. Es la suma del mes. Diez retiros de $2.000.000 suman $20.000.000 y pasan el tope de {m(EX)}.</li>
<li>Creer que la exención es para siempre igual. El tope en pesos cambia cada año con la UVT. En 2027 sería {m(EX27)} si la DIAN confirma la UVT propuesta.</li>
<li>Marcar una cuenta conjunta. La exención exige un único titular.</li>
<li>Calcular sobre lo consignado. El GMF va sobre lo que sale, no sobre lo que entra.</li>
</ul>
<p>Nuestra opinión: si mueves menos de {m(EX)} al mes, revisa hoy que tu cuenta principal esté marcada. Es un trámite que haces con tu banco, y por un sueldo de $2.500.000 son {m(E2['g'] * 12)} al año que dejas de pagar.</p>
'''

FAQ = [
    ('¿Cuánto es el 4x1000 de un millón?',
     '$4.000. Se multiplica el monto por 0,004. Desde una cuenta exenta que no pase del tope mensual, $0.'),
    ('¿Cuánto es el 4x1000 de 3, 5 y 10 millones?',
     '$12.000, $20.000 y $40.000 desde una cuenta no exenta. Desde la cuenta exenta, $0 mientras el total del mes no pase de $18.330.900.'),
    ('¿Cuánto es el 4x1000 de 500.000?',
     '$2.000. El de $100.000 es $400 y el de $200.000, $800.'),
    ('¿Cuál es el tope exento del 4x1000 en 2026?',
     f'350 UVT al mes. Con la UVT de $52.374, son {m(EX)} mensuales en una cuenta marcada como exenta.'),
    ('¿Cuál será el tope del 4x1000 en 2027?',
     f'La DIAN propuso una UVT 2027 de $55.673. Si se confirma, el tope será {m(EX27)} al mes. Falta la resolución definitiva.'),
    ('¿Cómo se calcula el 4x1000 de una transferencia?',
     'Valor de la transferencia × 0,004. Si sale de tu cuenta exenta, solo pagas sobre lo que pase del tope mensual de 350 UVT.'),
    ('¿Cuándo se cobra el 4x1000?',
     'En el momento de cada retiro, pago con débito, transferencia o débito automático. Consignar no paga. Los traslados entre cuentas tuyas en el mismo banco, con un único titular, están exentos.'),
    ('¿Cuántas cuentas pueden estar exentas del 4x1000?',
     'Una por persona: una cuenta de ahorros, depósito electrónico o tarjeta prepago a tu nombre como único titular, que tú le indicas al banco.'),
    ('¿Cómo quitar el 4x1000?',
     'Pide a tu banco o app que marque la cuenta como exenta de GMF. Así no pagas hasta 350 UVT al mes. Si ya tienes otra cuenta marcada, primero desmárcala.'),
    ('¿El 4x1000 se puede descontar en la declaración de renta?',
     'Sí, el 50 % del GMF efectivamente pagado en el año es deducible, con el certificado del banco.'),
]

SRC = (f'<p class="note" style="overflow-wrap:anywhere">Fuentes oficiales (revisadas el {CHK}): '
       '<a href="https://www.dian.gov.co/Prensa/Paginas/NG-Comunicado-de-Prensa-128-2025.aspx" rel="nofollow">DIAN – UVT 2026 ($52.374, Resolución 000238 de 2025)</a>; '
       '<a href="https://www.dian.gov.co/normatividad/Proyectosnormas/Proyecto-Resolucion-000000-de-25-11-2026.pdf" rel="nofollow">DIAN – Proyecto de resolución UVT 2027</a>; '
       '<a href="https://www.dian.gov.co/Prensa/Paginas/NN-Proyecto-de-Resolucion-25-11-2026.aspx" rel="nofollow">DIAN – Publicación del proyecto UVT 2027</a>; '
       '<a href="https://www.dian.gov.co/normatividad/Documents/Concepto%20General%20Unificado%20-%20No1466%20-%2029122017.pdf" rel="nofollow">DIAN – Concepto General Unificado del GMF</a>; '
       '<a href="https://www.unidadvictimas.gov.co/wp-content/uploads/documentos-DD/ley/Ley_2277_2022.pdf" rel="nofollow">Ley 2277 de 2022, arts. 19 y 65</a>. '
       'Ejemplos calculados con esta calculadora. Cálculo orientativo; confirma tu caso con tu banco o la DIAN.</p>')

ART += '<h2 id="faq" style="margin-top:22px">Preguntas frecuentes</h2>' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + SRC

TITLE = 'Calculadora 4x1000 Colombia 2026: cuánto es el GMF y el tope exento'
DESC = 'Calcula el 4x1000 (GMF) de retiros y transferencias: $4.000 por millón. Cuenta exenta: 350 UVT al mes, $18.330.900 en 2026. Tope 2027 propuesto.'

if __name__ == '__main__':
    out = build(P, TITLE, DESC, ART, FAQ, form=form, calc=calc)
    add_top(out, [('Por', 'Equipo editorial de Hong Life Calculators'), ('Revisado el', CHK), ('Fuentes', 'DIAN, Ley 2277 de 2022')],
            [('form', 'Calculadora'), ('cuanto', 'Cuánto es el 4x1000'), ('como', 'Cómo funciona'), ('exencion', 'Cuenta exenta 350 UVT'),
             ('ejemplos', 'Casos con números'), ('renta', 'En la declaración de renta'), ('errores', 'Errores y cómo pagar menos'),
             ('faq', 'Preguntas frecuentes')],
            'En esta página', views=('#ex-table', 'es'))
    print(out)
    for k, v in [('D', D), ('E1', E1), ('E2', E2), ('E3', E3), ('E4', E4), ('E5', E5)]:
        print(k, v)
    print('EX', EX, 'EX27', EX27)
