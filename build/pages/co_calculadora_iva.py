"""Colombia – Calculadora de IVA (19 % / 5 %), enriquecida el 17 de diciembre de 2026. es-CO, COP.

Fórmula de la página (re-implementada abajo en calc()): r = tarifa elegida (19 o 5) / 100; si el valor es antes de IVA ->
IVA = base x r, total = base + IVA; si trae IVA incluido -> base = valor / (1 + r), IVA = base x r. Cada valor se muestra
redondeado con Math.round a pesos. Calculadora revisada: tarifas 19 % y 5 % vigentes en 2026 (arts. 468, 468-1, 468-3 E.T.),
lectura de montos con punto de miles correcta, sin errores -> no se cambió formulario ni cálculo (ids a, t, r).
El mismo código (const net=f?a/(1+r):a ...) está también en /arg/calculadora-iva.html (alícuotas 21 / 10,5 / 27 %), sin
error; /cl/ usa una variante fija al 19 %, también sin error. No hace falta script de parche.

Fuentes oficiales revisadas el 17/12/2026:
- Estatuto Tributario, compilación DIAN (normograma.dian.gov.co/dian/compilacion/docs/estatuto_tributario.htm):
  art. 468 tarifa general 19 %; art. 468-1 (5 %): café (09.01), azúcar (17.01), chocolate de mesa, pastas con huevo, bicicletas
  y bicicletas eléctricas y motocicletas eléctricas cuyo valor exceda 50 UVT, vehículos eléctricos/híbridos para 10 o más
  personas; art. 468-3 (5 %): almacenamiento de productos agrícolas, seguro agropecuario, medicina prepagada y complementarios,
  vigilancia/aseo/temporales prestados por personas jurídicas (con condiciones), tiquetes aéreos de pasajeros; art. 476
  (excluidos): servicios médicos/odontológicos/hospitalarios, educación, transporte público de personas, arrendamiento de
  inmuebles para vivienda; art. 477 (exentos): carne bovina/porcina/ovina, leche sin azúcar, huevos frescos de gallina,
  toallas higiénicas; art. 437 par. 3: no responsables (ingresos < 3.500 UVT, un solo establecimiento, sin franquicia,
  no usuarios aduaneros, contratos < 3.500 UVT, consignaciones <= 3.500 UVT); art. 512-1 / 512-9: restaurantes, impuesto
  nacional al consumo 8 %; art. 600: IVA bimestral (grandes contribuyentes o ingresos >= 92.000 UVT, y responsables de
  arts. 477 y 481), cuatrimestral (< 92.000 UVT); art. 915: SIMPLE -> declaración anual consolidada de IVA + transferencia
  mensual por recibo electrónico SIMPLE; restaurantes en SIMPLE pagan el impoconsumo dentro del SIMPLE.
- DIAN Resolución 000238 del 15/12/2025 (normograma.dian.gov.co/dian/compilacion/docs/resolucion_dian_0238_2025.htm):
  UVT 2026 = $52.374.
- DIAN Resolución 165 de 2023 (considerandos, art. 616-1 par. 2 E.T. modificado por Ley 2155 de 2021): el adquirente puede
  exigir la factura de venta y el vendedor debe expedirla.
- DIAN, Abecé documento equivalente POS electrónico: el nuevo documento POS con el comprador identificado permite soportar
  IVA descontable.
- DIAN Comunicado de prensa 092 (02/07/2026): IVA bimestral julio 2026 del 9 al 24 de julio según último dígito del NIT;
  prestadores de servicios desde el exterior declaran IVA (15 de julio).
- Corte Constitucional, Sentencia C-079 de 2026 (15/04/2026): Decreto Legislativo 1474 de 2025 (medidas tributarias de la
  emergencia, incluida una ampliación temporal del IVA) inexequible por consecuencia; devolución de impuestos indirectos
  pagados a quien lo acredite.
No se pudo abrir hoy: secretariasenado.gov.co (permiso no concedido); se usó la compilación del E.T. de la DIAN.
Dejado fuera (no verificado hoy): días sin IVA en 2026 (no se halló fuente oficial), tope de 5 UVT del tiquete POS tras el
POS electrónico, umbral de compras desde el exterior (USD 200), calendario cuatrimestral 2026 completo, IVA de vivienda
nueva, bienes excluidos del art. 424 en detalle, tratamiento de bicicletas de 50 UVT o menos.
"""
import sys
sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
import math

P = '/co/calculadora-iva.html'
CHK = '17 de diciembre de 2026'
UVT = 52374


def jr(x):  # Math.round de JS (positivos)
    return math.floor(x + 0.5)


def calc(a, incl, r=.19):
    net = a / (1 + r) if incl else a
    iva = net * r
    tot = net + iva
    return jr(net), jr(iva), jr(tot)


def p(x):
    return '$' + f"{jr(x):,}".replace(',', '.')


# FAQ original y valores por defecto
assert calc(100000, False) == (100000, 19000, 119000)
assert calc(100000, False, .05)[2] == 105000
assert calc(119000, True) == (100000, 19000, 119000)

U3500, U92000, U50 = 3500 * UVT, 92000 * UVT, 50 * UVT
assert (U3500, U92000, U50) == (183309000, 4818408000, 2618700)

# Tabla: precios con IVA a 19 % y 5 %
AM = [10000, 50000, 100000, 119000, 500000, 1000000, 2500000]
t_inc = [[p(a), f"{p(calc(a, True)[0])} + {p(calc(a, True)[1])}", f"{p(calc(a, True, .05)[0])} + {p(calc(a, True, .05)[1])}"] for a in AM]
BASES = [50000, 200000, 1000000, 2000000, 5000000]
t_base = [[p(b), p(calc(b, False)[2]), p(calc(b, False, .05)[2])] for b in BASES]

# Ejemplos
E1 = calc(2000000, False)            # desarrollador independiente responsable de IVA
E2 = calc(1299000, True)             # celular
E3 = calc(18900, True, .05)          # café 500 g
E4 = calc(420000, False, .05)        # medicina prepagada
E5 = calc(3150000, True, .05)        # bicicleta eléctrica
E6 = calc(315000, True, .05)         # tiquete aéreo
assert E1 == (2000000, 380000, 2380000)
assert E2 == (1091597, 207403, 1299000)
assert E3 == (18000, 900, 18900) and E5[0] > U50
# restaurante: impuesto al consumo 8 % (no es IVA; la calculadora no trae 8 %)
R8 = calc(86400, True, .08)
assert R8 == (80000, 6400, 86400)

# Declaración cuatrimestral de una pyme
VB, CB = 30000000, 18000000
GEN, DES = jr(VB * .19), jr(CB * .19)
assert (GEN, DES, GEN - DES) == (5700000, 3420000, 2280000)
# misma pyme, pero vende con 5 %
GEN5 = jr(VB * .05)

ex_rows = [
    ['Desarrollador independiente factura a una empresa', '19 %', 'Base $2.000.000', p(E1[0]), p(E1[1]), p(E1[2])],
    ['Celular en un almacén de cadena', '19 %', 'Con IVA $1.299.000', p(E2[0]), p(E2[1]), p(E2[2])],
    ['Café molido de 500 g', '5 %', 'Con IVA $18.900', p(E3[0]), p(E3[1]), p(E3[2])],
    ['Plan de medicina prepagada (mes)', '5 %', 'Base $420.000', p(E4[0]), p(E4[1]), p(E4[2])],
    ['Bicicleta eléctrica', '5 %', 'Con IVA $3.150.000', p(E5[0]), p(E5[1]), p(E5[2])],
    ['Tiquete aéreo nacional (tarifa)', '5 %', 'Con IVA $315.000', p(E6[0]), p(E6[1]), p(E6[2])],
]

FAQ = [
    ('¿Cuál es el IVA en Colombia en 2026?',
     'La tarifa general es 19 % (art. 468 del Estatuto Tributario). Algunos bienes y servicios pagan 5 %, como el café, el azúcar, la medicina prepagada o los tiquetes aéreos. Otros son exentos o excluidos y no llevan IVA en el precio.'),
    ('¿Cómo quito el IVA de un precio?',
     f'Divide el precio entre 1,19 si la tarifa es 19 %, o entre 1,05 si es 5 %. Un celular de $1.299.000 tiene una base de {p(E2[0])} y un IVA de {p(E2[1])}.'),
    ('¿Cuánto es $1.000.000 más IVA?',
     '$1.190.000 con la tarifa general (IVA de $190.000) y $1.050.000 con la de 5 % (IVA de $50.000).'),
    ('¿Cuánto IVA hay en $100.000 con IVA incluido?',
     f'Con 19 %: {p(calc(100000, True)[1])} de IVA y {p(calc(100000, True)[0])} de base. Con 5 %: {p(calc(100000, True, .05)[1])} de IVA.'),
    ('¿Cuánto vale la UVT en 2026?',
     '$52.374, según la Resolución 000238 del 15 de diciembre de 2025 de la DIAN. Con ella se calculan los topes del IVA, como los 3.500 UVT ($183.309.000) para ser no responsable.'),
    ('¿Quién no tiene que cobrar IVA?',
     'Las personas naturales que cumplen todas las condiciones del parágrafo 3 del art. 437: ingresos del año anterior o del año en curso inferiores a 3.500 UVT ($183.309.000 en 2026), un solo local, sin franquicias, sin ser usuarios aduaneros y con contratos y consignaciones por debajo de 3.500 UVT.'),
    ('¿Qué diferencia hay entre exento y excluido?',
     'Los dos llegan al consumidor sin IVA. Un bien exento, como la leche o los huevos, está gravado a tarifa cero y quien lo produce puede pedir devolución del IVA que pagó en sus compras. Un bien o servicio excluido, como la educación o el arriendo de vivienda, queda por fuera del impuesto.'),
    ('¿Los restaurantes cobran IVA?',
     'Normalmente no: cobran el impuesto nacional al consumo de 8 %, que es otro impuesto. En una cuenta de $86.400 hay $6.400 de impoconsumo. Esta calculadora no trae la opción de 8 %.'),
    ('¿Cada cuánto se declara el IVA?',
     'Cada dos meses (bimestral) si eres gran contribuyente o tus ingresos brutos del año anterior llegaron a 92.000 UVT; cada cuatro meses (cuatrimestral) si fueron menores. Las fechas dependen del último dígito del NIT.'),
    ('¿Puedo pedir factura electrónica en vez de tiquete POS?',
     'Sí. El Estatuto Tributario dice que el comprador puede exigir la factura de venta y el vendedor debe expedirla. Si tienes negocio, pídela con tu NIT para poder descontar ese IVA.'),
    ('¿Hay días sin IVA en 2026?',
     'No encontramos una norma oficial vigente que fije días sin IVA para 2026. Si el Gobierno o el Congreso los establecen, la DIAN publica las fechas y los productos cubiertos.'),
]

art = f'''
<h2 id="tabla">Cuánto IVA trae un precio</h2>
<p>Esta tabla sirve cuando ya tienes el precio final, el de la góndola o el de la factura. En cada casilla, el primer valor es la base sin IVA y el segundo el impuesto que va adentro.</p>
<div id="ex-table">{table(['Precio con IVA', 'Si la tarifa es 19 %', 'Si la tarifa es 5 %'], t_inc)}</div>
<p>Un detalle que confunde: en un precio con IVA del 19 %, el impuesto es cerca del 15,97 % del total, no el 19 %. Por eso no se resta el 19 % del precio final. Se divide entre 1,19.</p>

<h2 id="sumar">Sumar el IVA a una base</h2>
<p>Al revés, cuando cotizas o facturas, partes de la base y le sumas la tarifa.</p>
{table(['Base sin IVA', 'Total con 19 %', 'Total con 5 %'], t_base)}

<h2 id="ejemplos">Seis compras y facturas de verdad</h2>
{table(['Caso', 'Tarifa', 'Valor de partida', 'Base', 'IVA', 'Total'], ex_rows)}
<h3>El freelancer que sí es responsable de IVA</h3>
<p>Andrés programa apps en Medellín. El año pasado facturó más de 3.500 UVT, así que ya es responsable de IVA. Cobra $2.000.000 por un desarrollo y su factura electrónica suma el 19 %: {p(E1[1])} de IVA y <b>{p(E1[2])}</b> en total. Ese IVA no es suyo: lo declara a la DIAN en su formulario de IVA, restando el IVA que pagó en sus propias compras del negocio.</p>
<h3>El celular del almacén</h3>
<p>Un celular de $1.299.000 tiene una base de {p(E2[0])} y <b>{p(E2[1])}</b> de IVA. Si lo compras como persona, ese IVA es costo para ti. Si lo compra una empresa responsable con factura a su nombre, lo puede tomar como IVA descontable.</p>
<h3>El café del mercado</h3>
<p>El café está en la lista de 5 % del art. 468-1. Una bolsa de 500 g a $18.900 trae <b>{p(E3[1])}</b> de IVA y una base de {p(E3[0])}. Con la tarifa general habría pagado bastante más. En el mismo mercado, la leche y los huevos frescos no traen IVA: son exentos.</p>
<h3>La medicina prepagada</h3>
<p>Los planes de medicina prepagada y complementarios van al 5 % (art. 468-3). Un plan de $420.000 al mes suma {p(E4[1])} de IVA: <b>{p(E4[2])}</b>. Los servicios médicos, odontológicos y hospitalarios como tales, en cambio, son excluidos.</p>
<h3>La bicicleta eléctrica y el tiquete de avión</h3>
<p>Las bicicletas, incluidas las eléctricas, pagan 5 % cuando su valor supera 50 UVT, o sea {p(U50)} en 2026. Una de $3.150.000 con IVA tiene una base de {p(E5[0])} y {p(E5[1])} de IVA. Los tiquetes aéreos de pasajeros también van al 5 %: en una tarifa de $315.000 con IVA, el impuesto es {p(E6[1])}. El 5 % se aplica a la tarifa del pasaje y a los servicios conexos.</p>

<h2 id="tarifas">Tarifas en 2026: 19 %, 5 %, exentos y excluidos</h2>
<p><b>19 %</b> es la regla. Si un bien o servicio no aparece en ninguna lista especial, paga la tarifa general del art. 468: ropa, electrodomésticos, celulares, gaseosas, servicios profesionales, publicidad, reparaciones.</p>
<p><b>5 %</b> aplica a lo que enumeran los arts. 468-1 y 468-3. Entre los bienes: café, azúcar, chocolate de mesa, pastas con huevo, bicicletas y motos eléctricas de más de 50 UVT, buses eléctricos o híbridos. Entre los servicios: medicina prepagada, seguro agropecuario, almacenamiento de productos agrícolas, tiquetes aéreos y algunos servicios de vigilancia, aseo y temporales de empleo prestados por empresas.</p>
<p><b>Exentos</b> (art. 477): están gravados a tarifa cero. El precio no lleva IVA, pero quien los produce puede pedir que le devuelvan el IVA de sus insumos. Ahí están la carne de res y de cerdo, la leche sin azúcar, los huevos frescos y las toallas higiénicas.</p>
<p><b>Excluidos</b>: no causan el impuesto. Por ejemplo, los servicios médicos y odontológicos, la educación, el transporte público de pasajeros y el arriendo de vivienda (art. 476). El precio tampoco lleva IVA, pero el IVA que pagó el proveedor en sus compras termina como un costo más.</p>
<p>Para exentos y excluidos no necesitas la calculadora: el precio que ves es el total, sin IVA.</p>

<h2 id="restaurante">Restaurantes: impoconsumo, no IVA</h2>
<p>En la cuenta de un restaurante casi nunca verás IVA. Lo que se cobra es el impuesto nacional al consumo, del <b>8 %</b> (art. 512-9). Funciona parecido: una cuenta de $86.400 tiene una base de {p(R8[0])} y {p(R8[1])} de impuesto. Es un impuesto distinto, con su propia tarifa y su propia declaración. Esta calculadora solo trae 19 % y 5 %, así que para el 8 % divide entre 1,08.</p>

<h2 id="responsable">¿Tengo que cobrar IVA? Responsables y no responsables</h2>
<p>Muchos independientes y tenderos no cobran IVA porque son <b>no responsables</b>. Para eso hay que cumplir todas las condiciones del parágrafo 3 del art. 437 a la vez: ingresos brutos de la actividad por debajo de 3.500 UVT en el año anterior y en el año en curso, que en 2026 son <b>{p(U3500)}</b>; un solo local u oficina; nada de franquicias ni concesiones; no ser usuario aduanero; ningún contrato de venta o de servicios por 3.500 UVT o más; y consignaciones e inversiones del año anterior que no pasen de 3.500 UVT.</p>
<p>Si fallas en una sola, pasas a ser responsable de IVA. Ejemplo: una tienda de barrio en Bucaramanga vende $150 millones al año, tiene un solo local y no importa nada. No cobra IVA. Si el dueño abre un segundo local, deja de cumplir aunque las ventas sigan igual.</p>
<p>La UVT cambia cada año. Para 2026 la DIAN la fijó en <b>$52.374</b>. Todos los topes en UVT de esta página se convierten a pesos con ese valor.</p>

<h2 id="declarar">Cómo se declara: generado, descontable y periodos</h2>
<p>El IVA que cobras en tus ventas es el <b>IVA generado</b>. El que pagas en las compras de tu negocio, con factura a tu nombre, es el <b>IVA descontable</b>. En la declaración restas uno del otro y pagas la diferencia.</p>
<p>Una pyme de muebles en Cali vende {p(VB)} de base en un cuatrimestre: genera {p(GEN)} de IVA. Compró madera, herrajes y servicios por {p(CB)} de base, con {p(DES)} de IVA descontable. Paga <b>{p(GEN - DES)}</b>. Si vendiera algo gravado al 5 %, su IVA generado sobre la misma base sería solo {p(GEN5)}, y podría quedarle un saldo a favor.</p>
<p>El periodo depende del tamaño. Se declara <b>bimestral</b> si eres gran contribuyente o si tus ingresos brutos a 31 de diciembre del año anterior fueron de 92.000 UVT o más; con la UVT de 2026 eso son {p(U92000)}. Por debajo, la declaración es <b>cuatrimestral</b>. Las fechas exactas salen del calendario tributario de la DIAN según el último dígito del NIT. En julio de 2026, por ejemplo, el IVA bimestral se pagó entre el 9 y el 24 de julio.</p>
<p>Quien está en el <b>Régimen SIMPLE</b> y es responsable de IVA hace una sola declaración anual consolidada, pero cada mes transfiere el IVA a pagar con el recibo electrónico SIMPLE. Los restaurantes del SIMPLE pagan el impoconsumo dentro del mismo SIMPLE.</p>

<h2 id="factura">Factura electrónica y tiquete POS</h2>
<p>Las ventas se soportan con factura electrónica de venta o con un documento equivalente, como el tiquete POS electrónico. Como comprador, tienes derecho a pedir factura: el Estatuto dice que, si el adquirente la exige, el vendedor debe expedirla.</p>
<p>Esto importa si tienes empresa o eres responsable de IVA. El IVA de un tiquete sin tus datos no lo puedes descontar. El nuevo POS electrónico con el comprador identificado (nombre y documento) sí sirve para soportar IVA descontable, según la DIAN. Mi consejo: en compras del negocio, da tu NIT en la caja siempre.</p>

<h2 id="cambios">¿Cambió el IVA en 2026?</h2>
<p>Las tarifas de 19 % y 5 % siguen iguales. A finales de 2025 el Gobierno dictó el Decreto Legislativo 1474, con medidas tributarias de la emergencia económica, entre ellas una ampliación temporal del IVA. La Corte Constitucional lo declaró inexequible el 15 de abril de 2026 (Sentencia C-079) y ordenó a la DIAN devolver los impuestos indirectos que se hubieran pagado con ese decreto a quien demuestre el pago.</p>
<p>Las plataformas extranjeras de servicios digitales siguen declarando IVA ante la DIAN, así que una suscripción de streaming o de música trae IVA del 19 % en su precio.</p>

<h2 id="calculo">El cálculo paso a paso</h2>
<p>Para agregar IVA: base × 1,19. Una reparación de $350.000 queda en $416.500, con $66.500 de IVA. Con 5 %: base × 1,05.</p>
<p>Para quitar IVA: precio ÷ 1,19 (o ÷ 1,05). $416.500 ÷ 1,19 = $350.000. Si solo quieres el impuesto, multiplica el precio por 19 y divide entre 119; con 5 %, multiplica por 5 y divide entre 105.</p>
<p>La calculadora redondea cada valor al peso. Una factura con muchas líneas puede diferir en uno o dos pesos, según cómo redondee el software de facturación.</p>

<h2 id="faq" style="margin-top:22px">Preguntas frecuentes</h2>
''' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + f'''
<p class="note">Fuentes (revisadas el {CHK}): <a href="https://normograma.dian.gov.co/dian/compilacion/docs/estatuto_tributario.htm" rel="nofollow">Estatuto Tributario, compilación DIAN – arts. 437, 468, 468-1, 468-3, 476, 477, 512-9, 600, 616-1 y 915</a>; <a href="https://normograma.dian.gov.co/dian/compilacion/docs/resolucion_dian_0238_2025.htm" rel="nofollow">DIAN – Resolución 000238 de 2025 (UVT 2026: $52.374)</a>; <a href="https://normograma.dian.gov.co/dian/compilacion/docs/resolucion_dian_0165_2023.htm" rel="nofollow">DIAN – Resolución 165 de 2023 (documento equivalente electrónico)</a>; <a href="https://www.dian.gov.co/impuestos/factura-electronica/Documents/Abece-POS-Electronico-documento-equivalente.pdf" rel="nofollow">DIAN – Abecé POS electrónico</a>; <a href="https://www.dian.gov.co/Prensa/Paginas/NG-Comunicado-de-Prensa-092-2026.aspx" rel="nofollow">DIAN – Comunicado 092 de 2026 (vencimientos de julio)</a>; <a href="https://www.corteconstitucional.gov.co/relatoria/2026/C-079-26.htm" rel="nofollow">Corte Constitucional – Sentencia C-079 de 2026</a>. Los ejemplos se calcularon con la fórmula de esta calculadora. Información general, no asesoría tributaria: confirma la tarifa de tu producto con la DIAN o con tu contador.</p>'''

TITLE = 'Calculadora de IVA Colombia 2026 – Agregar o quitar 19% y 5%'
DESC = 'IVA Colombia 2026: tarifa general 19% y 5%. Quita o suma el IVA, exentos y excluidos, UVT $52.374, tope de 3.500 UVT para no responsables. Ejemplos.'

out = build(P, TITLE, DESC, art, FAQ)
add_top(out, [('Por', 'Hong Life Calculators'), ('Revisado el', CHK), ('Fuentes', 'DIAN, Estatuto Tributario')],
        [('form', 'Calculadora'), ('tabla', 'Cuánto IVA trae un precio'), ('sumar', 'Sumar el IVA'), ('ejemplos', 'Seis casos'),
         ('tarifas', 'Tarifas 2026'), ('restaurante', 'Restaurantes'), ('responsable', 'Responsables y no responsables'),
         ('declarar', 'Cómo se declara'), ('factura', 'Factura electrónica y POS'), ('cambios', '¿Cambió en 2026?'),
         ('calculo', 'Paso a paso'), ('faq', 'Preguntas frecuentes')],
        'En esta página', views=('#ex-table', 'es'))
print(out)
print(E1, E2, E3, E4, E5, E6, R8, GEN, DES, GEN5, U3500, U92000, U50)
