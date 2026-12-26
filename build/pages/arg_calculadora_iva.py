"""Argentina – Calculadora de IVA (21 %, 10,5 %, 27 %), enriquecida el 12/12/2026.
Ejemplos calculados con la fórmula de la propia calculadora (neto = final / (1 + alícuota), IVA = neto × alícuota),
reimplementada abajo en iva(). Ids a, t, r conservados.

Calculadora mejorada (no había error de fórmula):
- Muestra centavos (una factura se liquida con centavos; antes redondeaba a pesos).
- Agrega el "IVA contenido" como % del precio final (21 % → 17,36 %; 10,5 % → 9,50 %; 27 % → 21,26 %),
  que es lo que hoy figura en los tickets por el Régimen de Transparencia Fiscal al Consumidor.

Fuentes oficiales, revisadas el 12 de diciembre de 2026:
- Ley de IVA (t.o. Decreto 280/1997), texto actualizado en argentina.gob.ar/normativa/nacional/42701/actualizacion:
  art. 28 (21 %; 27 % para gas, energía eléctrica y aguas reguladas por medidor y servicios del art. 3 e) puntos 4, 5 y 6,
  fuera de viviendas, cuando el comprador es responsable inscripto o monotributista; 50 % de la alícuota = 10,5 % para los
  incisos a) a m): animales vivos, carnes y frutas/hortalizas frescas, miel a granel, granos y legumbres secas, harina de trigo,
  pan y facturas sin envasar, labores agrícolas, obras de vivienda, intereses de préstamos de bancos a inscriptos,
  bienes de capital de las planillas, taxis/remises y transporte de pasajeros no exento, asistencia sanitaria de
  cooperativas/mutuales/prepagas no exenta, gas licuado, fertilizantes, energía para riego – inc. m) Ley 27.802 B.O. 6/3/2026);
  art. 7 (exentos: libros, diarios; agua ordinaria natural, pan común, leche sin aditivos a consumidor final;
  taxis/remises hasta 100 km); art. 39 (sustituido por Ley 27.743, B.O. 8/7/2024: a consumidor final se discrimina el IVA);
  art. 10, 11, 12 (precio neto, débito y crédito fiscal).
- Resolución General ARCA 5614/2024 (B.O. 13/12/2024): leyenda "Régimen de Transparencia Fiscal al Consumidor (Ley 27.743)",
  "IVA Contenido" y "Otros Impuestos Nacionales Indirectos"; grandes empresas desde 1/1/2025, resto obligatorio desde 1/4/2025.
- ARCA, Clases de comprobantes (régimen general): A entre inscriptos y de inscripto a monotributista; B de inscripto a
  consumidor final/exento; C de monotributistas y exentos.
- ARCA, ¿Qué es el monotributo?: unifica el pago de IVA y Ganancias con aportes y obra social.
- Resolución General ARCA 5866/2026 (B.O. 29/6/2026): leyenda "A CONSUMIDOR FINAL" e identificación del comprador desde
  $10.000.000.
Dejado afuera (no verificado hoy): lista completa de bienes de capital (planillas anexas), alícuotas de impuestos internos,
percepciones de IVA (aduana, compras con tarjeta en el exterior), regímenes de retención, IVA a servicios digitales del
exterior, escalas y categorías del Monotributo, vencimientos de la DDJJ mensual, reducción del Poder Ejecutivo (25 %).
"""
import sys; sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/arg/calculadora-iva.html'
CHK = '12 de diciembre de 2026'


def iva(a, r, final=False):
    net = a / (1 + r) if final else a
    i = net * r
    return dict(net=net, iva=i, tot=net + i)


def ars(x, d=2):
    s = f"{x:,.{d}f}".replace(',', 'X').replace('.', ',').replace('X', '.')
    return '$' + s


def pc(x, d=2):
    return f"{x * 100:.{d}f}".replace('.', ',') + ' %'


R = [.21, .105, .27]
AMTS = [1000, 10000, 50000, 100000, 250000, 500000, 1000000, 5000000]
rows = [[ars(a, 0), ars(iva(a, .21)['tot']), ars(iva(a, .105)['tot']), ars(iva(a, .27)['tot'])] for a in AMTS]
FIN = [1000, 10000, 50000, 121000, 100000, 500000, 1000000]
rows_q = []
for a in FIN:
    x = iva(a, .21, True); y = iva(a, .105, True)
    rows_q.append([ars(a, 0), ars(x['net']), ars(x['iva']), ars(y['net']), ars(y['iva'])])
CONT = {r: r / (1 + r) for r in R}

T45 = iva(45000, .21, True)          # ticket de súper
C30 = iva(30000, .105, True)         # carnicería
L250 = iva(250000, .27)              # luz de un comercio
H = iva(4200000, .105)               # obra de vivienda
MIX_A = iva(38000, .21, True); MIX_B = iva(22000, .105, True)
MIX_I = MIX_A['iva'] + MIX_B['iva']
WRONG = 121000 * (1 - .21)
DEB = 2000000 * .21; CRED = 1200000 * .21
TAXI = iva(18000, .105, True)

calc = r'''function calc(){const a=num('a'),r=parseFloat($('r').value)/100,f=$('t').value==='f';
 const net=f?a/(1+r):a,iva=net*r,tot=net+iva,m2=x=>new Intl.NumberFormat(LOC,{style:'currency',currency:CUR,minimumFractionDigits:2,maximumFractionDigits:2}).format(x);
 if(a<=0)return big(f?'IVA incluido':'Total con IVA','—','Ingresá un importe');
 return big(f?'IVA incluido':'Total con IVA',m2(f?iva:tot),'alícuota '+nf(r*100,1)+'%')+kv([['Neto (sin IVA)',m2(net)],['IVA '+nf(r*100,1)+'%',m2(iva)],['Total con IVA',m2(tot),'t'],['IVA contenido en el precio final',nf(r/(1+r)*100,2)+'%']])+'<p class="note">'+(f?'Neto = '+m2(a)+' ÷ '+nf(1+r,3):'Total = '+m2(a)+' × '+nf(1+r,3))+'</p>'}'''

FAQ = [
    ("¿Cuánto es $100.000 más IVA?",
     f"Con la alícuota general del 21 % son <b>$121.000</b>: $100.000 de neto y $21.000 de IVA. Si el producto va al 10,5 % (carne, verdura, pan, una obra de vivienda) el total es $110.500. Con el 27 % de la luz o el gas de un comercio, $127.000."),
    ("¿Cómo saco el IVA de un precio final?",
     f"Dividí el precio por 1,21 y tenés el neto; la diferencia es el IVA. De $121.000 quedan $100.000 de neto y $21.000 de IVA. No restes el 21 % del total: {ars(121000, 0)} × 0,79 da {ars(WRONG)}, que está mal por $4.410."),
    ("¿Qué porcentaje del ticket es IVA?",
     f"Al 21 %, el IVA es el <b>{pc(CONT[.21])}</b> del precio final. Al 10,5 % es el {pc(CONT[.105])} y al 27 % el {pc(CONT[.27])}. Ese es el número que aparece como “IVA contenido” al pie de los tickets desde 2025."),
    ("¿Qué productos pagan 10,5 % de IVA en Argentina?",
     "Según el artículo 28 de la Ley de IVA: carnes y animales vivos, frutas, legumbres y hortalizas frescas, miel a granel, granos y legumbres secas, harina de trigo, pan y facturas sin envasar, obras de construcción de vivienda, labores agrícolas, intereses de préstamos bancarios a inscriptos, ciertos bienes de capital, taxis y transporte de pasajeros no exento, asistencia médica de prepagas, cooperativas y mutuales cuando no está exenta, gas licuado, fertilizantes y, desde 2026, la energía para riego."),
    ("¿Cuándo se cobra el 27 %?",
     "Para gas, energía eléctrica y agua con medidor, y algunos servicios como telecomunicaciones, cuando se prestan fuera de una vivienda y el que compra es responsable inscripto o monotributista. En tu casa, la boleta de luz va al 21 %."),
    ("¿Un monotributista cobra IVA?",
     "No lo discrimina. El monotributista emite factura C, sin IVA aparte, porque su cuota mensual ya unifica IVA y Ganancias. Si le facturás a alguien como monotributista, el precio que ponés es el total."),
    ("¿Qué es el “IVA contenido” que aparece en el ticket?",
     "Es el IVA que ya está dentro del precio que pagaste. Lo exige el Régimen de Transparencia Fiscal al Consumidor (Ley 27.743, reglamentado por la RG ARCA 5614/2024): obligatorio para grandes empresas desde el 1/1/2025 y para el resto desde el 1/4/2025. Debajo figuran también los “otros impuestos nacionales indirectos”, como los internos."),
    ("Si el ticket muestra el IVA, ¿lo puedo descontar como crédito fiscal?",
     "La RG 5614/2024 sólo obliga a mostrar el monto; no dice que ese ticket sirva para computar crédito fiscal. Si sos responsable inscripto y la compra es para tu actividad, pedí factura A a tu nombre con tu CUIT."),
    ("¿Qué productos no pagan IVA?",
     "La ley exime, entre otros, libros y diarios; el agua ordinaria natural, el pan común y la leche fluida o en polvo sin aditivos cuando se venden a consumidor final; y los viajes de taxi o remís de hasta 100 km. En esos casos la calculadora no hace falta: el IVA es cero."),
    ("¿Cómo calculo el IVA de una compra con productos al 21 % y al 10,5 %?",
     f"Separá el ticket en dos montos y calculá cada uno con su alícuota. Con $38.000 al 21 % y $22.000 al 10,5 %, el IVA total es {ars(MIX_I)}, no lo que saldría aplicando un solo porcentaje a los $60.000."),
]

summary = (f'<p><b>En corto:</b> en Argentina la alícuota general de IVA es <b>21 %</b>; la reducida es 10,5 % (carnes, frutas y verduras frescas, pan, '
           f'obras de vivienda, entre otros) y la diferencial es 27 % (luz, gas y agua de comercios inscriptos). Para sumar el IVA multiplicá por 1,21; '
           f'para sacarlo de un precio final dividí por 1,21. En un ticket al 21 %, el IVA contenido es el <b>{pc(CONT[.21])}</b> de lo que pagaste.</p>')

art = summary + f'''
<h2 id="tabla">Precio más IVA: los montos más buscados</h2>
<p>La tabla sale de la misma cuenta que hace la calculadora. A la izquierda, el precio neto que te pasan “más IVA”; a la derecha, lo que pagás en total según la alícuota.</p>
<div id="ex-table">{table(['Neto (sin IVA)', 'Total al 21 %', 'Total al 10,5 %', 'Total al 27 %'], rows)}</div>
<p>Cuando un proveedor te cotiza “$250.000 + IVA” y vos sos consumidor final, el número que te importa es {ars(iva(250000, .21)['tot'], 0)}. Parece obvio, pero es la causa número uno de presupuestos que después “no cierran”.</p>

<h2 id="quitar">Cómo sacar el IVA de un precio final</h2>
<p>Pasa lo contrario cuando tenés el precio con todo incluido y querés saber cuánto es impuesto. Acá hay que dividir, no restar.</p>
{table(['Precio final', 'Neto al 21 %', 'IVA al 21 %', 'Neto al 10,5 %', 'IVA al 10,5 %'], rows_q)}
<p>El error clásico es restar el 21 % del total. Si al precio final de $121.000 le sacás el 21 %, te da {ars(WRONG)}. Pero el neto real es $100.000. La razón: el 21 % se calculó sobre el neto, no sobre el total. Por eso el IVA dentro de un precio final es siempre una porción más chica, {pc(CONT[.21])}.</p>
<p>Una forma fácil de recordarlo: precio ÷ 1,21 = neto. Precio ÷ 1,105 = neto si el producto va al 10,5 %. Y precio ÷ 1,27 para la alícuota diferencial.</p>

<h2 id="ejemplos">Cuatro cuentas de todos los días</h2>
<h3>El ticket del súper</h3>
<p>Pagaste $45.000 en productos de almacén y limpieza, todo al 21 %. El neto es {ars(T45['net'])} y el IVA, <b>{ars(T45['iva'])}</b>. Ese número tendría que coincidir, centavo más centavo menos, con el renglón “IVA contenido” del ticket.</p>
<h3>La carnicería y la verdulería</h3>
<p>En la carnicería gastaste $30.000. La carne fresca va al 10,5 %, así que el IVA adentro es {ars(C30['iva'])} y el neto {ars(C30['net'])}. Si el mismo monto lo hubieras gastado en galletitas envasadas, el IVA sería {ars(iva(30000, .21, True)['iva'])}.</p>
<p>Ojo con los tickets mezclados. Si en un súper compraste $38.000 al 21 % y $22.000 al 10,5 %, el IVA es {ars(MIX_A['iva'])} + {ars(MIX_B['iva'])} = <b>{ars(MIX_I)}</b>. Si aplicaras un solo 21 % a los $60.000, te daría {ars(iva(60000, .21, True)['iva'])}, bastante más.</p>
<h3>La factura de luz de un local</h3>
<p>Un comercio responsable inscripto recibe una factura de energía con un neto de $250.000. Como el consumo es fuera de una vivienda, se aplica el 27 %: {ars(L250['iva'])} de IVA y {ars(L250['tot'])} en total. Ese IVA después lo descuenta como crédito fiscal en su declaración. La misma luz en un departamento particular va al 21 %.</p>
<h3>Una obra de vivienda</h3>
<p>Un constructor presupuesta $4.200.000 más IVA para ampliar una casa que está en obra. La construcción de vivienda va al 10,5 %, así que el total es {ars(H['tot'])}. Si fuera la reforma de un local comercial, el IVA sería el 21 %: {ars(iva(4200000, .21)['tot'])}. La ley deja afuera del 10,5 % las refacciones de inmuebles ya terminados que no son obras en curso, así que conviene preguntar qué alícuota va a usar antes de firmar.</p>

<h2 id="alicuotas">Las tres alícuotas, según la ley</h2>
<p>Todo sale del artículo 28 de la Ley de IVA (texto ordenado por el Decreto 280/1997, con sus reformas). La ley no habla de “10,5 %”: dice que ciertas operaciones pagan el 50 % de la alícuota general. La mitad de 21 es 10,5.</p>
{table(['Alícuota', 'Para qué', 'Contenido en el precio final'], [
    ['21 %', 'Alícuota general: la mayoría de los bienes y servicios, incluida la luz y el gas de tu casa', pc(CONT[.21])],
    ['10,5 %', 'Carnes y animales vivos; frutas, legumbres y hortalizas frescas; miel a granel; granos; harina de trigo; pan y facturas sin envasar; obras de vivienda; labores agrícolas; intereses de préstamos bancarios a inscriptos; bienes de capital de las planillas de la ley; taxis y transporte de pasajeros no exento; medicina prepaga, cooperativas y mutuales no exentas; gas licuado; fertilizantes; energía para riego', pc(CONT[.105])],
    ['27 %', 'Gas, energía eléctrica, agua con medidor y algunos servicios (como telecomunicaciones) prestados fuera de una vivienda, cuando el comprador es responsable inscripto o monotributista', pc(CONT[.27])],
    ['0 % (exento)', 'Libros y diarios; agua ordinaria natural, pan común y leche sin aditivos a consumidor final; taxi o remís hasta 100 km, entre otros', '—'],
])}
<p>La energía para sistemas de riego del sector agroindustrial se sumó a la lista del 10,5 % en marzo de 2026, con la Ley 27.802. Es un buen recordatorio de que la lista cambia: si tu actividad está en el borde, mirá el texto actualizado en el sitio de normativa del Estado o preguntale a tu contador.</p>

<h2 id="ticket">Qué cambió en los tickets: el “IVA contenido”</h2>
<p>Hasta 2024, en un ticket de consumidor final no se veía el IVA. La Ley 27.743 cambió el artículo 39 de la Ley de IVA y creó el Régimen de Transparencia Fiscal al Consumidor. ARCA lo reglamentó con la Resolución General 5614/2024.</p>
<p>Desde el 1 de enero de 2025 las grandes empresas tienen que mostrarlo. Para el resto es obligatorio desde el 1 de abril de 2025. Al pie del comprobante aparece la leyenda “Régimen de Transparencia Fiscal al Consumidor (Ley 27.743)”, con dos renglones: <i>IVA Contenido</i> y <i>Otros Impuestos Nacionales Indirectos</i>, que son por ejemplo los impuestos internos.</p>
<p>Esto no cambió el precio de nada. Sólo te deja ver cuánto de lo que pagaste es impuesto. Si querés controlarlo, poné el total del ticket en la calculadora con la opción “Final, con IVA incluido”. Si todo va al 21 %, el resultado tiene que coincidir.</p>
<p>Un detalle más de 2026: con la RG 5866/2026, en las facturas a consumidor final desde $10.000.000 hay que identificar al comprador con DNI, CUIL o CDI. Para compras chicas no te van a pedir nada.</p>

<h2 id="monotributo">Responsable inscripto, monotributista y consumidor final</h2>
<p>Quién cobra IVA, y cómo, depende de quién vende y quién compra. ARCA lo ordena por tipo de factura:</p>
{table(['Quién factura', 'A quién', 'Comprobante', 'Qué pasa con el IVA'], [
    ['Responsable inscripto', 'Otro inscripto o monotributista', 'Factura A', 'IVA discriminado; el inscripto lo usa como crédito fiscal'],
    ['Responsable inscripto', 'Consumidor final o exento', 'Factura B', 'IVA incluido en el precio, informado como IVA contenido'],
    ['Monotributista o exento', 'Cualquier comprador local', 'Factura C', 'Sin IVA aparte'],
])}
<p>El monotributo unifica en una sola cuota el IVA, Ganancias, la jubilación y la obra social. Por eso un monotributista no suma IVA a sus precios ni presenta declaración de IVA. Si sos monotributista y le cotizás a una empresa, no le agregues 21 %: el precio que ponés en la factura C es el total.</p>
<p>Del otro lado, el IVA que te cobran a vos como monotributista en tus compras no lo recuperás por ninguna declaración. Es parte de tu costo, igual que para un consumidor final. Tenelo en cuenta cuando calcules el margen.</p>

<h2 id="inscripto">Si sos responsable inscripto: débito menos crédito</h2>
<p>El inscripto sí suma IVA a sus ventas y lo declara todos los meses. La ley lo llama débito fiscal: el IVA de lo que vendiste (art. 11). Contra eso resta el crédito fiscal, el IVA de lo que compraste para tu actividad (art. 12).</p>
<p>Un ejemplo redondo. En un mes vendés $2.000.000 netos al 21 %: el débito es {ars(DEB, 0)}. Compraste insumos por $1.200.000 netos con factura A: el crédito es {ars(CRED, 0)}. A ARCA le pagás la diferencia, <b>{ars(DEB - CRED, 0)}</b>, sin contar percepciones o retenciones que ya te hayan hecho.</p>
<p>Por eso a un inscripto le conviene pedir siempre factura A en sus compras de trabajo. Con un ticket B de consumidor final, aunque muestre el IVA contenido, la RG 5614/2024 no le da ese crédito.</p>
<p>Un consejo práctico: si tus ventas van al 10,5 % y tus compras al 21 % (un frigorífico, una verdulería mayorista, un constructor de viviendas), es normal que el crédito supere al débito y te quede saldo a favor que se arrastra de un mes a otro.</p>

<h2 id="errores">Errores comunes</h2>
<p>Restar el 21 % del total en vez de dividir por 1,21. Ya lo vimos: el error en $121.000 es de $4.410, y crece con el monto.</p>
<p>Usar 21 % para todo el ticket del súper. Si llevás mucha carne, fruta o pan, la mitad de la compra puede estar al 10,5 %.</p>
<p>Pensar que la luz siempre va al 27 %. Sólo cuando el consumo es fuera de una vivienda y el comprador es inscripto o monotributista. En tu casa es 21 %.</p>
<p>Agregar IVA siendo monotributista. La factura C no lleva IVA aparte.</p>
<p>Redondear cada renglón a pesos. En una factura el IVA se calcula con centavos; la calculadora ahora los muestra para que puedas compararla con tu comprobante.</p>

<h2 id="faq" style="margin-top:22px">Preguntas frecuentes</h2>
''' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + f'''
<p class="note">Fuentes (revisadas el {CHK}): <a href="https://www.argentina.gob.ar/normativa/nacional/42701/actualizacion" rel="nofollow">Ley de Impuesto al Valor Agregado, texto actualizado (arts. 7, 10, 11, 12, 28 y 39)</a>; <a href="https://www.argentina.gob.ar/normativa/nacional/norma-407183/texto" rel="nofollow">Resolución General ARCA 5614/2024 – Régimen de Transparencia Fiscal al Consumidor</a>; <a href="https://servicioscf.afip.gob.ar/publico/sitio/contenido/novedad/ver.aspx?id=4709" rel="nofollow">ARCA – Transparencia fiscal al consumidor: todas las facturas deben detallar el IVA</a>; <a href="https://www.arca.gob.ar/facturacion/regimen-general/comprobantes.asp" rel="nofollow">ARCA – Clases de comprobantes a emitir</a>; <a href="https://arca.gob.ar/monotributo/ayuda/que-es.asp" rel="nofollow">ARCA – ¿Qué es el monotributo?</a>; <a href="https://www.boletinoficial.gob.ar/detalleAviso/primera/343656/20260629" rel="nofollow">Boletín Oficial – Resolución General ARCA 5866/2026</a>. Los ejemplos están calculados con la fórmula de esta calculadora. Cálculo orientativo, no es asesoramiento impositivo.</p>'''

form = ('<form class="card" id="form" onsubmit="return false"><h2>Tus datos</h2><label class="f"><span>Importe ($)</span><input id="a" inputmode="decimal" value="100.000"></label>'
        '<label class="f"><span>El importe es</span><select id="t"><option value="n" selected>Neto, sin IVA (agregar IVA)</option><option value="f">Final, con IVA incluido (quitar IVA)</option></select></label>'
        '<label class="f"><span>Alícuota</span><select id="r"><option value="21" selected>21% – general</option><option value="10.5">10,5% – reducida</option><option value="27">27% – diferencial</option></select></label></form>')

out = build(P, 'Calculadora de IVA Argentina 2026 – sumar o quitar 21 %, 10,5 % y 27 %',
            'Sumá o sacá el IVA: $100.000 + IVA = $121.000; para quitarlo dividí por 1,21. IVA contenido en tickets (17,36 %), 10,5 %, 27 % y monotributo, 2026.',
            art, FAQ, form=form, calc=calc)
add_top(out, [('Por', 'Equipo de Calculadoras Hong Life'), ('Revisado', CHK), ('Fuentes', 'Ley de IVA, ARCA, Boletín Oficial')],
        [('form', 'Calculadora'), ('tabla', 'Precio más IVA'), ('quitar', 'Sacar el IVA de un precio final'),
         ('ejemplos', 'Cuatro cuentas de todos los días'), ('alicuotas', 'Las tres alícuotas'), ('ticket', 'El IVA contenido en el ticket'),
         ('monotributo', 'Inscripto, monotributista y consumidor final'), ('inscripto', 'Débito menos crédito'),
         ('errores', 'Errores comunes'), ('faq', 'Preguntas frecuentes')],
        'En esta página', views=('#ex-table', 'es'))
print(out)
print('T45', T45, 'C30', C30, 'MIX', MIX_I, 'L250', L250, 'WRONG', WRONG)
