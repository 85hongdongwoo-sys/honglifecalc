"""Chile – Calculadora de IVA (neto <-> con IVA, 19 %), enriquecida el 17 de diciembre de 2026. es-CL, CLP.

Fórmula de la página (re-implementada abajo en calc()): si el monto es neto -> IVA = neto x 0,19, total = neto + IVA;
si trae IVA incluido -> neto = monto / 1,19, IVA = neto x 0,19. Cada valor se muestra redondeado con Math.round a pesos.
Calculadora revisada: tasa 19 % correcta en 2026, lectura de montos con punto de miles (100.000, 1.190.000) correcta,
sin errores. No se cambió el cálculo ni el formulario (ids a, t). El cálculo está escrito dentro de esta página; el mismo
patrón (net=f?a/1.19:a) no aparece en otras páginas del sitio (grep en el original: solo /cl/calculadora-iva.html).
/co/ y /arg/ usan otra variante con tarifa elegible, también sin error -> no hace falta script de parche.

Fuentes oficiales revisadas el 17/12/2026:
- SII, Transacciones internacionales – IVA (sii.cl/destacados/international_transactions/4562-4572-esp-4569.html):
  IVA 19 % del valor; exportaciones exentas; servicios digitales de prestadores extranjeros afectos desde el 01/07/2020 (Ley 21.210).
- SII, preguntas frecuentes 001_130_2364: débito fiscal mensual, crédito fiscal mensual, remanente (arts. 20-27 LIVS).
- SII, preguntas frecuentes 001_130_1060: F29 hasta el día 12 del mes siguiente; día 20 si se declara y paga por internet
  siendo facturador electrónico (o emisor de boletas de honorarios electrónicas); sin pago / sin movimiento hasta el 28;
  vencimiento en sábado, feriado o 31 de diciembre pasa al día hábil siguiente.
- SII, "Si vendes" (sii.cl/destacados/iva/iva_vende.html): siempre emitir documento tributario; boleta por pagos en efectivo
  y transferencia; desde 2021 boletas solo electrónicas; F29 obligatorio aunque no haya movimiento.
- SII, Boleta electrónica y voucher (sii.cl/destacados/boleta_electronica_voucher/, mod. 10/02/2026): voucher de pago con
  tarjeta vale como boleta electrónica; por efectivo y transferencias siempre boleta.
- SII, IVA a la prestación de servicios (sii.cl/destacados/iva_prestacion_servicios/): servicios afectos desde el
  01/01/2023 (Ley 21.420); siguen exentos transporte de pasajeros, educación, salud ambulatoria, arriendo de inmuebles sin
  amoblar, entradas a espectáculos autorizados, servicios culturales Ley 21.622; sociedades de profesionales inscritas pueden
  seguir exentas; personas naturales con boleta de honorarios: sin cambios.
- SII, IVA a bienes de bajo valor (sii.cl/destacados/iva_bienes/): desde el 25/10/2025, IVA 19 % a compras remotas de
  bienes hasta USD 500 en plataformas extranjeras (plataforma inscrita lo cobra; si no, se paga en la importación).
- SII noticia 26/12/2025 (sii.cl/noticias/2025/261225noti01smn.htm) y ejemplos BH (sii.cl/destacados/boletas_honorarios/
  ejemplos_bh.html): retención de boletas de honorarios 15,25 % desde el 01/01/2026 (14,5 % en 2025), 16 % en 2027,
  17 % en 2028. Ejemplo SII: bruto 555.555 -> retención 84.722, líquido 470.833.
No se pudo abrir hoy: texto del DL 825 en bcn.cl (permiso no concedido) – se cita el enlace oficial ya presente en la página.
Dejado fuera (no verificado hoy): lista detallada del art. 12 (bienes exentos), crédito especial empresas constructoras,
multas por no emitir boleta, montos de PPM, tipo de cambio para el umbral de USD 500, IVA en venta de viviendas.
"""
import sys
sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
import math

P = '/cl/calculadora-iva.html'
CHK = '17 de diciembre de 2026'
T = 0.19
RH = 0.1525   # retención boletas de honorarios 2026 (SII)


def jr(x):  # Math.round de JS (positivos)
    return math.floor(x + 0.5)


def calc(a, incl):
    net = a / 1.19 if incl else a
    iva = net * .19
    tot = net + iva
    return jr(net), jr(iva), jr(tot)


def p(x):
    return '$' + f"{jr(x):,}".replace(',', '.')


# chequeos con el FAQ original y con la calculadora
assert calc(100000, False) == (100000, 19000, 119000)
assert calc(119000, True) == (100000, 19000, 119000)

# Tabla 1: precios con IVA comunes (boleta)
INC = [1000, 2990, 5990, 10000, 19990, 49990, 119000, 299990, 1000000]
t_inc = [[p(a), p(calc(a, True)[0]), p(calc(a, True)[1]), f"{calc(a, True)[1] / a * 100:.1f}".replace('.', ',') + ' %'] for a in INC]
# Tabla 2: montos netos comunes (factura)
NET = [10000, 50000, 100000, 250000, 450000, 1000000, 2500000]
t_net = [[p(a), p(calc(a, False)[1]), p(calc(a, False)[2])] for a in NET]

# Ejemplos
EX1 = calc(450000, False)      # diseñadora factura a una pyme
EX2 = calc(23990, True)        # boleta de supermercado
EX3 = calc(299990, True)       # celular en el retail
EX4 = calc(35000, False)       # compra en plataforma extranjera (precio sin IVA)
EX5 = calc(850000, False)      # mantención de un taller mecánico (servicio)
assert EX1 == (450000, 85500, 535500)
assert EX2 == (20160, 3830, 23990)
assert EX3 == (252092, 47898, 299990)

# F29 de una pyme
VN, CN = 3200000, 1900000
DEB, CRE = jr(VN * T), jr(CN * T)
PAGO = DEB - CRE
assert (DEB, CRE, PAGO) == (608000, 361000, 247000)
# mes con más compras que ventas
VN2, CN2 = 1500000, 2300000
REM = jr(CN2 * T) - jr(VN2 * T)
assert REM == 152000

# Boletas de honorarios 2026
def bh(bruto):
    r = jr(bruto * RH)
    return r, bruto - r
assert bh(555555) == (84722, 470833)   # ejemplo publicado por el SII
BH1 = bh(800000)
BRUTO_500 = jr(500000 / (1 - RH))
BH2 = bh(BRUTO_500)
assert BH1 == (122000, 678000) and BH2[1] == 500000

ex_rows = [
    ['Diseñadora factura un logo a una pyme', 'Neto $450.000', p(EX1[0]), p(EX1[1]), p(EX1[2])],
    ['Boleta del supermercado', 'Con IVA $23.990', p(EX2[0]), p(EX2[1]), p(EX2[2])],
    ['Celular en una multitienda', 'Con IVA $299.990', p(EX3[0]), p(EX3[1]), p(EX3[2])],
    ['Zapatillas en una plataforma extranjera', 'Sin IVA $35.000', p(EX4[0]), p(EX4[1]), p(EX4[2])],
    ['Mantención en un taller mecánico', 'Neto $850.000', p(EX5[0]), p(EX5[1]), p(EX5[2])],
]

FAQ = [
    ('¿Cuánto es el IVA en Chile en 2026?',
     'El 19 % del valor neto. Un producto de $100.000 neto queda en $119.000 con IVA. La tasa es la misma para bienes y servicios afectos; no hay tasas reducidas como en otros países.'),
    ('¿Cómo saco el IVA de un precio que ya lo incluye?',
     f'Divide el precio por 1,19. Eso te da el neto. La resta entre el precio y el neto es el IVA. Ejemplo: $23.990 ÷ 1,19 = {p(EX2[0])} neto y {p(EX2[1])} de IVA.'),
    ('¿Por qué no puedo restar el 19 % al precio final?',
     'Porque el 19 % se calcula sobre el neto, no sobre el total. Si a $119.000 le restas 19 % te queda $96.390, cuando el neto real es $100.000. Dentro de un precio con IVA, el impuesto pesa cerca de 15,97 %.'),
    ('¿Cuánto es $1.000.000 más IVA?',
     '$1.190.000. El IVA es $190.000. Y si $1.000.000 es el precio con IVA incluido, el neto es $840.336 y el IVA $159.664.'),
    ('¿La boleta trae el IVA incluido?',
     'Sí. En la boleta el precio que pagas ya incluye el IVA. En la factura, en cambio, el neto, el IVA y el total aparecen por separado, porque la empresa compradora usa ese IVA como crédito fiscal.'),
    ('¿El voucher de la tarjeta sirve como boleta?',
     'Sí, el comprobante de pago con tarjeta de débito o crédito vale como boleta electrónica si el comercio eligió ese modelo en el SII. Si pagas en efectivo o por transferencia, el comercio siempre debe darte boleta.'),
    ('¿Hasta qué día se declara el IVA en el F29?',
     'Hasta el día 12 del mes siguiente. Si eres facturador electrónico y declaras y pagas por internet, tienes hasta el día 20. Si el día cae sábado, feriado o 31 de diciembre, pasa al siguiente día hábil.'),
    ('¿Las boletas de honorarios llevan IVA?',
     'No. Una persona natural que emite boleta de honorarios no cobra IVA; lo que hay es una retención de impuesto a la renta, que en 2026 es de 15,25 % del bruto.'),
    ('¿Cuánto me retienen en una boleta de honorarios de $800.000 en 2026?',
     f'{p(BH1[0])}. Recibes {p(BH1[1])} líquido. La retención sube a 16 % en 2027 y a 17 % en 2028.'),
    ('¿Las compras en Temu, Shein o AliExpress pagan IVA?',
     'Sí, desde el 25 de octubre de 2025 las compras de bienes de hasta USD 500 en plataformas extranjeras pagan 19 % de IVA. Si la plataforma está inscrita en el SII, lo cobra al pagar; si no, lo pagas al importar.'),
    ('¿Netflix y Spotify cobran IVA en Chile?',
     'Sí. Desde el 1 de julio de 2020 los servicios digitales que prestan empresas extranjeras a personas en Chile pagan IVA de 19 %.'),
]

art = f'''
<h2 id="tabla">Precios con IVA: cuánto es neto y cuánto impuesto</h2>
<p>Así se reparte un precio de boleta. Toma el valor que pagaste, búscalo en la primera columna y verás qué parte es para el comercio y qué parte va al Fisco.</p>
<div id="ex-table">{table(['Precio con IVA', 'Neto', 'IVA incluido', 'IVA sobre el precio'], t_inc)}</div>
<p>Fíjate en la última columna: siempre da cerca de 15,97 %, no 19 %. El 19 % se aplica al neto; visto desde el precio final, el IVA es una parte más chica. Es el error más común cuando alguien calcula a mano.</p>

<h2 id="neto">De neto a total: lo que ves en una factura</h2>
<p>En una factura el orden es el contrario. Primero va el neto, después el IVA y al final el total a pagar.</p>
{table(['Neto', 'IVA 19 %', 'Total'], t_net)}

<h2 id="ejemplos">Cinco casos con números</h2>
{table(['Caso', 'Monto de partida', 'Neto', 'IVA', 'Total'], ex_rows)}
<h3>La diseñadora que factura</h3>
<p>Camila tiene una EIRL de diseño en Valparaíso y le hace un logo a una pyme por $450.000 neto. En su factura electrónica suma el 19 %: {p(EX1[1])} de IVA y un total de <b>{p(EX1[2])}</b>. Ese IVA no es ganancia para ella. Lo declara en su F29 como débito fiscal. La pyme que le compró lo usa como crédito fiscal en su propio F29, así que para la empresa el costo real del logo sigue siendo $450.000.</p>
<h3>La boleta del supermercado</h3>
<p>Una compra de $23.990 en el supermercado ya trae el IVA adentro. Dividiendo por 1,19 sale un neto de {p(EX2[0])} y un IVA de <b>{p(EX2[1])}</b>. Tú como persona no recuperas nada de eso: el consumidor final es quien de verdad paga el impuesto.</p>
<h3>Un celular: para la casa o para el negocio</h3>
<p>Un teléfono de $299.990 en una multitienda tiene {p(EX3[1])} de IVA. Si lo compra una empresa con factura, puede usar esos {p(EX3[1])} como crédito fiscal; si lo compras tú con boleta, no. Por eso a veces conviene pedir factura cuando el gasto es del negocio.</p>
<h3>La compra en una plataforma extranjera</h3>
<p>Unas zapatillas que en la página aparecen a $35.000 sin impuesto terminan en <b>{p(EX4[2])}</b> cuando la plataforma suma el 19 %. Antes de octubre de 2025 esa compra llegaba sin IVA; ahora no. Si la plataforma no está inscrita en el SII y no cobra el IVA, lo pagas al retirar el paquete en el proceso de Aduanas.</p>
<h3>El taller mecánico</h3>
<p>Una mantención grande de $850.000 neto suma {p(EX5[1])} de IVA. Los servicios de un taller siempre llevaron IVA. Lo que cambió en 2023 es que muchos otros servicios, que antes estaban exentos, también empezaron a pagarlo.</p>

<h2 id="boleta">Boleta o factura: qué cambia para el IVA</h2>
<p>La regla del SII es simple: cada venta debe tener su documento tributario, sin importar cómo te paguen. Desde 2021 las boletas son solo electrónicas. Con efectivo o transferencia, el comercio tiene que emitir boleta. Con tarjeta, el voucher puede valer como boleta si el comercio eligió ese modelo en el portal del SII.</p>
<p>La boleta muestra un solo precio, con el IVA incluido. Sirve para el consumidor final. La factura separa neto, IVA y total, y está hecha para ventas entre empresas: quien recibe la factura puede descontar ese IVA del que tiene que pagar.</p>
<p>Un consejo práctico: si tienes negocio y compras algo para él, pide factura con el RUT de la empresa. Con boleta pierdes el crédito fiscal, que en una compra de $1.190.000 son $190.000.</p>

<h2 id="f29">Débito, crédito y el F29 de cada mes</h2>
<p>El IVA que una empresa cobra en sus ventas se llama <b>débito fiscal</b>. El IVA que pagó en las facturas de sus compras se llama <b>crédito fiscal</b>. Cada mes resta uno del otro en el Formulario 29 y paga la diferencia.</p>
<p>Ejemplo: una botillería de Temuco vende {p(VN)} neto en el mes. Su débito es {p(DEB)}. Compró mercadería por {p(CN)} neto con factura, así que tiene {p(CRE)} de crédito. Paga <b>{p(PAGO)}</b> en el F29.</p>
<p>¿Y si un mes compra más de lo que vende? Con ventas de {p(VN2)} y compras de {p(CN2)}, el crédito supera al débito por {p(REM)}. No paga IVA ese mes y esos {p(REM)} quedan como remanente de crédito fiscal para el mes siguiente.</p>
<p>Los plazos del F29: hasta el <b>día 12</b> del mes siguiente en general, o hasta el día 20 si eres facturador electrónico y declaras y pagas por internet en sii.cl. Si no hay nada que pagar o no tuviste movimiento, puedes presentarlo hasta el 28. El F29 se presenta todos los meses, aunque no hayas vendido nada.</p>

<h2 id="afecto">Qué paga IVA y qué no</h2>
<p>Paga IVA la venta habitual de bienes en Chile: comida del supermercado, ropa, electrónica, autos, materiales de construcción. Chile tiene una sola tasa, 19 %, para todo lo que está afecto. No existe una tasa rebajada para alimentos como la de 5 % de Colombia.</p>
<p>En servicios, el cambio grande llegó el <b>1 de enero de 2023</b> con la Ley 21.420. Desde esa fecha pagan IVA casi todos los servicios, por ejemplo los ligados a construcción, publicidad, periodismo, telecomunicaciones o corretaje. Siguen exentos el transporte de pasajeros, la educación, las prestaciones de salud ambulatorias, el arriendo de inmuebles sin amoblar y los servicios culturales que define la ley.</p>
<p>Las sociedades de profesionales pueden seguir exentas si cumplen requisitos: estar inscritas en el registro del SII y que todos sus socios trabajen en la sociedad con profesiones afines. Una persona natural que trabaja con boleta de honorarios no cambió nada: no cobra IVA.</p>
<p>Las exportaciones de bienes y servicios están exentas. Y hay dos casos que pagan IVA aunque el vendedor esté fuera de Chile: los servicios digitales (streaming, apps, almacenamiento en la nube) desde julio de 2020, y las compras de productos de hasta USD 500 en plataformas extranjeras desde el 25 de octubre de 2025.</p>

<h2 id="honorarios">Boleta de honorarios: retención de 15,25 % en 2026</h2>
<p>Mucha gente busca “calcular IVA” cuando en realidad emite boletas de honorarios. Ahí no hay IVA, hay una retención de impuesto a la renta. En 2026 es de <b>15,25 %</b> del monto bruto; en 2025 era 14,5 %. Sube a 16 % en 2027 y a 17 % en 2028.</p>
{table(['Bruto de la boleta', 'Retención 15,25 %', 'Líquido que recibes'], [[p(b), p(bh(b)[0]), p(bh(b)[1])] for b in (250000, 555555, 800000, 1500000)])}
<p>Si una empresa te paga $800.000 bruto, retiene {p(BH1[0])} y te deposita {p(BH1[1])}. Si quieres recibir $500.000 líquidos, la boleta tiene que ser de {p(BRUTO_500)} bruto: divide lo que quieres recibir por 0,8475. Esa retención no se pierde: es un pago a cuenta que se considera en tu declaración anual de renta (Formulario 22) en abril.</p>
<p>Esta calculadora no hace la retención; para eso usa los números de la tabla o multiplica el bruto por 0,1525.</p>

<h2 id="calculo">Cómo hacer el cálculo a mano</h2>
<p>Para pasar de neto a total, multiplica por 1,19. $84.000 neto × 1,19 = $99.960. El IVA es la diferencia, $15.960.</p>
<p>Para pasar de total a neto, divide por 1,19. $99.960 ÷ 1,19 = $84.000. Si solo quieres el IVA que viene adentro, multiplica el total por 19 y divide por 119.</p>
<p>Los pesos chilenos no usan decimales, así que la calculadora redondea cada valor al peso más cercano. En una factura con muchas líneas, el sistema de facturación puede llegar a un peso de diferencia, según cómo redondee.</p>
<p>Una prueba rápida para saber si hiciste bien la cuenta: el IVA de un precio con IVA incluido siempre es un poco menos que el 16 % de ese precio. Si te da 19 % del total, restaste en vez de dividir.</p>

<h2 id="faq" style="margin-top:22px">Preguntas frecuentes</h2>
''' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + f'''
<p class="note">Fuentes (revisadas el {CHK}): <a href="https://www.sii.cl/destacados/international_transactions/4562-4572-esp-4569.html" rel="nofollow">SII – Impuesto al Valor Agregado (19 %, exportaciones, servicios digitales)</a>; <a href="https://www.sii.cl/preguntas_frecuentes/impuestos_mensuales/001_130_2364.htm" rel="nofollow">SII – débito y crédito fiscal</a>; <a href="https://www.sii.cl/preguntas_frecuentes/impuestos_mensuales/001_130_1060.htm" rel="nofollow">SII – plazos del Formulario 29</a>; <a href="https://www.sii.cl/destacados/iva/iva_vende.html" rel="nofollow">SII – Si vendes: documentos y F29</a>; <a href="https://www.sii.cl/destacados/boleta_electronica_voucher/" rel="nofollow">SII – boleta electrónica y voucher</a>; <a href="https://www.sii.cl/destacados/iva_prestacion_servicios/" rel="nofollow">SII – IVA a los servicios (Ley 21.420)</a>; <a href="https://www.sii.cl/destacados/iva_bienes/" rel="nofollow">SII – IVA a compras de bienes de hasta USD 500</a>; <a href="https://www.sii.cl/noticias/2025/261225noti01smn.htm" rel="nofollow">SII – retención de honorarios 2026</a>; <a href="https://www.sii.cl/destacados/boletas_honorarios/ejemplos_bh.html" rel="nofollow">SII – ejemplos de boletas de honorarios</a>; <a href="https://www.bcn.cl/leychile/navegar?idNorma=6369" rel="nofollow">DL 825 – Ley sobre Impuesto a las Ventas y Servicios (BCN)</a>. Los ejemplos se calcularon con la fórmula de esta calculadora. Información general, no asesoría tributaria: ante dudas, consulta en el SII o con tu contador.</p>'''

TITLE = 'Calculadora de IVA Chile 2026 – Agregar o quitar el 19%'
DESC = 'IVA Chile 2026: $100.000 neto = $119.000 con IVA. Saca el neto de una boleta, F29, IVA a servicios y compras online, retención de honorarios 15,25%.'

out = build(P, TITLE, DESC, art, FAQ)
add_top(out, [('Por', 'Hong Life Calculators'), ('Revisado el', CHK), ('Fuentes', 'SII, DL 825')],
        [('form', 'Calculadora'), ('tabla', 'Precios con IVA'), ('neto', 'De neto a total'), ('ejemplos', 'Cinco casos con números'),
         ('boleta', 'Boleta o factura'), ('f29', 'Débito, crédito y F29'), ('afecto', 'Qué paga IVA'),
         ('honorarios', 'Boleta de honorarios 2026'), ('calculo', 'El cálculo a mano'), ('faq', 'Preguntas frecuentes')],
        'En esta página', views=('#ex-table', 'es'))
print(out)
print(EX1, EX2, EX3, EX4, EX5, DEB, CRE, PAGO, REM, BH1, BRUTO_500, BH2)
