"""México – Simulador de crédito hipotecario, enriquecido el 12-12-2026.
Ejemplos calculados con la fórmula de esta calculadora (función loan() de /assets/w2.js, reimplementada en Python):
pago = P·r/(1−(1+r)^−n) + P·(seguros %/12), r = tasa/12, n = años·12; seguros sobre el monto original.

Cambios a la calculadora (ids loan, rate, years, ins sin cambio): tasa por defecto 10.5 % -> 10.0 % (promedio Banxico de
nuevos créditos a la vivienda, junio 2026) y textos de ayuda bajo cada campo. La fórmula no se tocó.

Fuentes oficiales revisadas el 12-12-2026:
- Banxico, Anuncio de Política Monetaria 5-nov-2026: tasa objetivo 6.25 % (desde 6.50 %), vigente desde el 6-nov-2026.
- Banxico, Informe Trimestral abril–junio 2026, tabla de tasa promedio ponderada de nuevos créditos a la vivienda:
  10.00 % (jun-26), 9.97 % (may-26), 10.11 % (abr-26); máximo 10.42 % (abr-24, dic-24); mínimo 8.81 % (nov-20).
- CONDUSEF, Quién es Quién en Crédito Hipotecario, actualización septiembre 2026: tasa fija, 20 años, 10 % de enganche,
  tasa máxima publicada por cada banco; tasas 10.50 %–14.00 %, CAT 12.31 %–16.92 % (sin IVA); montos $500,000, $670,000,
  $1,537,000; ingresos de referencia $9,391, $18,514, $40,587.
- SAT, Deducciones personales – Créditos hipotecarios: intereses reales, crédito ≤ 750 mil UDIS, CFDI uso D05, no seguros
  ni comisiones; tope general: menor entre 5 UMA anuales y 15 % de ingresos.
- LISR art. 151 fr. IV (gob.mx): intereses reales = exceso sobre el ajuste anual por inflación; 750,000 UDIS.
- INEGI, comunicado 1/26: UMA 2026 diaria $117.31, mensual $3,566.22, anual $42,794.64 (desde 1-feb-2026).
Omitido (no verificado hoy en fuente oficial): montos máximos y tasas de Infonavit/Fovissste 2026, valor de la UDI en pesos,
gastos notariales/ISAI por estado, aforos máximos por banco, CAT promedio de Banxico 2026.
"""
import sys; sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/mx/credito-hipotecario.html'


def loan(P, rate, years, ins):
    r = rate / 100 / 12; n = round(years * 12); i_ = ins / 100 / 12
    pmt = P * r / (1 - (1 + r) ** -n) if r else P / n
    bal = P; tot = 0; rows = []; yi = yp = 0
    for k in range(1, n + 1):
        i = bal * r; pr = pmt - i; bal -= pr; tot += i; yi += i; yp += pr
        if k % 12 == 0: rows.append((k // 12, yi, yp, max(0, bal))); yi = yp = 0
    insT = P * i_ * n
    return dict(pay=pmt + P * i_, pmt=pmt, int=tot, ins=insT, total=P + tot + insT, rows=rows)


def m(x, d=0): return '$' + f'{x:,.{d}f}'


def prepay(P, rate, years, extra=0, lump=0, at=0):
    r = rate / 100 / 12; d = loan(P, rate, years, 0); pmt = d['pmt']; bal = P; k = 0; I = 0
    while bal > 0.005:
        i = bal * r; pr = min(bal, pmt + extra - i); bal -= pr; I += i; k += 1
        if at and k == at: bal -= lump
    return k, I, d['int'] - I


# --- ejemplos ---
CASES = [(500000, 10, 20), (1000000, 10, 20), (1500000, 10, 15), (2000000, 10, 20), (2000000, 10, 30), (3000000, 10, 20)]
EX = []
for a in CASES:
    d = loan(*a, .4)
    EX.append([m(a[0]), f'{a[1]:g} %', f'{a[2]} años', '<b>' + m(d['pay'], 2) + '</b>', m(d['int']), m(d['ins']), m(d['total'])])
B = loan(2000000, 10, 20, .4)
B105 = loan(2000000, 10.5, 20, .4)
B12 = loan(2000000, 12, 20, .4); B14 = loan(2000000, 14, 20, .4)
B10y = loan(2000000, 10, 10, .4); B30 = loan(2000000, 10, 30, .4)
E10 = loan(2250000, 10, 20, .4); E20 = B
assert abs(B['pmt'] - 19300.43) < .01 and abs(B105['pmt'] - 19967.60) < .01
first_int = 2000000 * .10 / 12
PP1 = prepay(2000000, 10, 20, extra=2000)
PP2 = prepay(2000000, 10, 20, lump=200000, at=60)
R = B['rows']
UMA_A = 42794.64

RT = []
for rate, d in [(10, B), (10.5, B105), (12, B12), (14, B14)]:
    RT.append([f'{rate:g} %', '<b>' + m(d['pay'], 2) + '</b>', m(d['int']), m(d['total'])])
PT = []
for y, d in [(10, B10y), (20, B), (30, B30)]:
    PT.append([f'{y} años', '<b>' + m(d['pay'], 2) + '</b>', m(d['int']), m(d['total'])])
AM = [[str(y), m(i), m(p), m(s)] for (y, i, p, s) in [R[0], R[4], R[9], R[14], R[19]]]

FAQ = [
 ("¿Cuánto pago al mes por un crédito hipotecario de 1 millón de pesos?",
  f"Con tasa fija de 10 % a 20 años, la mensualidad de capital e intereses es de {m(loan(1e6,10,20,0)['pmt'],2)}. Si sumas 0.4 % anual de seguros sobre el monto, queda en <b>{m(loan(1e6,10,20,.4)['pay'],2)}</b>. A 15 años, con la misma tasa y seguros, sube a {m(loan(1e6,10,15,.4)['pay'],2)}."),
 ("¿Cuánto pago al mes por un crédito de 2 millones a 20 años?",
  f"Al 10 % anual son {m(B['pmt'],2)} de capital e intereses, más {m(2e6*.004/12,2)} de seguros si usas 0.4 %: <b>{m(B['pay'],2)}</b>. Al 10.5 % serían {m(B105['pmt'],2)} sin seguros. Cada medio punto de tasa mueve la mensualidad unos 650 pesos en este monto."),
 ("¿Qué tasa de interés tienen hoy los créditos hipotecarios en México?",
  "Según Banxico, la tasa promedio de los créditos nuevos para vivienda fue de <b>10.00 %</b> en junio de 2026 (9.97 % en mayo y 10.11 % en abril). En el comparativo de CONDUSEF de septiembre de 2026, que toma la tasa máxima publicada por cada banco, las tasas fijas iban de 10.50 % a 14.00 %. Tu tasa real depende de tu historial, ingreso y enganche."),
 ("¿Qué es el CAT y por qué es más alto que la tasa?",
  "CAT significa costo anual total. Junta en un solo porcentaje los intereses, la comisión por apertura, los seguros obligatorios y otros cobros del crédito. Por eso siempre es mayor que la tasa. En el comparativo de CONDUSEF de septiembre de 2026, los CAT (sin IVA) iban de 12.31 % a 16.92 %. Para comparar bancos, usa el CAT; para calcular la mensualidad, usa la tasa."),
 ("¿La tasa de Banxico hace que baje mi hipoteca?",
  "No de forma directa si tu crédito es a tasa fija, que es lo más común en México: tu tasa queda escrita en el contrato. Banxico bajó su tasa objetivo a 6.25 % el 5 de noviembre de 2026, pero las hipotecas se mueven más con las tasas de largo plazo. Si ya tienes crédito y las tasas bajan, la vía es pedir una mejor tasa a tu banco o cambiar la hipoteca a otro banco (sustitución de acreedor)."),
 ("¿Conviene pagar a capital o bajar el plazo?",
  f"Casi siempre sí conviene, si ya tienes tu fondo de emergencia. En un crédito de 2 millones al 10 % a 20 años, abonar 2,000 pesos extra al mes a capital lo termina en {PP1[0]} meses (unos {PP1[0]//12} años y {PP1[0]%12} meses) y te ahorra cerca de <b>{m(PP1[2])}</b> de intereses. Al hacer el abono, pide por escrito que se aplique a reducir plazo o mensualidad, según prefieras."),
 ("¿Puedo deducir los intereses de mi hipoteca en la declaración anual?",
  f"Sí. El SAT permite deducir los intereses reales de un crédito para tu casa habitación, si el crédito no pasa de 750 mil UDIS. Intereses reales son los que pagaste menos la parte que corresponde a la inflación; el banco te da la constancia y el dato aparece precargado. No se deducen seguros ni comisiones. Entra en el tope general de deducciones personales: el menor entre 5 UMA anuales ({m(5*UMA_A,2)} en 2026) y 15 % de tus ingresos."),
 ("¿Cuánto debo ganar para un crédito hipotecario?",
  "Cada banco usa su propia regla. Una guía prudente es que la mensualidad no pase de 30 % de tu ingreso neto. Como referencia, el comparativo de CONDUSEF de septiembre de 2026 usó ingresos de $18,514 al mes para un crédito de $670,000 y de $40,587 para uno de $1,537,000, a 20 años. Si tu ingreso no alcanza, puedes sumar el de tu pareja (crédito mancomunado) o combinar con Infonavit o Fovissste."),
 ("¿Qué pasa si elijo 30 años en vez de 20?",
  f"Pagas menos al mes pero mucho más en total. En 2 millones al 10 %: a 20 años, {m(B['pay'],2)} al mes y {m(B['int'])} de intereses; a 30 años, {m(B30['pay'],2)} al mes y {m(B30['int'])} de intereses. Bajas unos {m(B['pay']-B30['pay'])} al mes y pagas {m(B30['int']-B['int'])} más de intereses."),
 ("¿El simulador incluye seguros de vida y daños?",
  "Sí, de forma aproximada. Escribe en «Seguros y comisiones» un porcentaje anual; la calculadora lo cobra sobre el monto original durante todo el plazo. En la vida real el seguro de vida suele calcularse sobre el saldo y el de daños sobre el valor de la vivienda, así que revisa la tabla de amortización de tu banco para la cifra exacta."),
]

form = '''<form class="card" id="form" onsubmit="return false"><h2>Tus datos</h2><label class="f"><span>Monto del crédito</span><div class="money"><input id="loan" inputmode="decimal" value="2,000,000"></div><small>Precio de la vivienda menos tu enganche.</small></label><div class="two"><label class="f"><span>Tasa de interés anual</span><div class="pct"><input id="rate" type="number" step="0.05" value="10"></div><small>Promedio Banxico, junio 2026: 10.00 %.</small></label><label class="f"><span>Plazo (años)</span><input id="years" type="number" value="20"></label></div><label class="f"><span>Seguros y comisiones (% anual)</span><div class="pct"><input id="ins" type="number" step="0.05" value="0.4"></div><small>Se calcula sobre el monto original. Pon 0 para ver solo capital e intereses.</small></label></form>'''

art = f'''<p><b>Respuesta corta:</b> un crédito hipotecario de 2 millones de pesos a 20 años con tasa fija de 10 % se paga con unos <b>{m(B['pmt'],2)} al mes</b> de capital e intereses, más seguros. En total pagas cerca de {m(B['int'])} solo de intereses. La tasa promedio de los créditos nuevos para vivienda fue de 10.00 % en junio de 2026, según Banxico.</p>

<h2 id="tabla">Mensualidad por monto: tabla rápida 2026</h2>
<p>Todos los ejemplos usan una tasa fija de 10 % y 0.4 % anual de seguros y comisiones, como trae la calculadora. Cambia los datos arriba para ver tu caso.</p>
<div id="ex-table">''' + table(['Crédito', 'Tasa', 'Plazo', 'Pago mensual', 'Intereses totales', 'Seguros', 'Total a pagar'], EX) + f'''</div>
<p class="note">Calculado con la fórmula de este simulador. No incluye IVA de comisiones, gastos de escrituración ni avalúo.</p>
<p>Fíjate en la fila de 2 millones a 30 años. La mensualidad baja menos de lo que uno espera, y los intereses pasan de {m(B['int'])} a {m(B30['int'])}. Alargar el plazo es la forma más cara de “hacer que alcance”.</p>

<h2 id="tasas">Tasas y CAT en México hoy</h2>
<p>Hay tres números que se mezclan en las noticias y conviene separarlos.</p>
<p>La <b>tasa objetivo de Banxico</b> es la tasa a la que se prestan los bancos entre sí de un día para otro. El 5 de noviembre de 2026 Banxico la bajó de 6.50 % a <b>6.25 %</b>. No es la tasa de tu hipoteca, pero marca el rumbo del dinero en el país.</p>
<p>La <b>tasa de interés de la hipoteca</b> es lo que el banco te cobra por prestarte. Banxico publica el promedio de los créditos nuevos para vivienda: <b>10.00 %</b> en junio de 2026, después de estar alrededor de 10.2 % a 10.4 % entre 2023 y 2025. El punto más alto de la serie fue 10.42 % (abril y diciembre de 2024).</p>
<p>El <b>CAT</b> (costo anual total) suma intereses, comisión por apertura y seguros obligatorios en un solo porcentaje. Es el número que la ley obliga a mostrar para que compares. En el “Quién es Quién en Crédito Hipotecario” de CONDUSEF de septiembre de 2026 (tasa fija, 20 años, 10 % de enganche, tasa máxima publicada por cada banco) las tasas iban de 10.50 % a 14.00 % y los CAT de <b>12.31 % a 16.92 %</b>, sin IVA.</p>
''' + table(['Dato', 'Valor', 'Fuente'], [
    ['Tasa objetivo Banxico', '6.25 % (desde el 6-nov-2026)', 'Banxico, anuncio del 5-nov-2026'],
    ['Tasa promedio de créditos nuevos para vivienda', '10.00 % (junio 2026)', 'Banxico, Informe Trimestral abr–jun 2026'],
    ['Rango de tasas fijas en el comparativo', '10.50 % – 14.00 %', 'CONDUSEF, septiembre 2026'],
    ['Rango de CAT en el comparativo', '12.31 % – 16.92 % (sin IVA)', 'CONDUSEF, septiembre 2026'],
    ['Límite del crédito para deducir intereses', '750 mil UDIS', 'SAT / LISR art. 151 fr. IV'],
    ['UMA anual 2026', m(UMA_A, 2), 'INEGI, vigente desde 1-feb-2026']]) + f'''
<p>Ojo con algo: el comparativo de CONDUSEF usa la tasa más alta que anuncia cada banco. Con buen historial en Buró de Crédito y más enganche, muchas personas consiguen menos. Pide tu oferta vinculante por escrito y compárala con esa tabla.</p>

<h2 id="tasa">Cuánto cambia la mensualidad con la tasa</h2>
<p>Medio punto parece poco. En un crédito de 2 millones a 20 años son unos 650 pesos al mes y más de 150 mil pesos en todo el plazo.</p>
''' + table(['Tasa', 'Pago mensual', 'Intereses totales', 'Total a pagar'], RT) + f'''
<p>Entre 10 % y 14 % la diferencia es de {m(B14['pay']-B['pay'])} al mes. Por eso vale la pena pedir cotización a tres o cuatro bancos antes de firmar, aunque el trámite sea pesado.</p>

<h2 id="plazo">10, 20 o 30 años</h2>
''' + table(['Plazo', 'Pago mensual', 'Intereses totales', 'Total a pagar'], PT) + f'''
<p>Con 2 millones al 10 %, pasar de 20 a 10 años sube la mensualidad {m(B10y['pay']-B['pay'])}, pero te ahorra {m(B['int']-B10y['int'])} de intereses. Un consejo práctico: si puedes pagar la mensualidad del plazo corto sin apretarte, elige ese. Si no, toma el plazo largo y haz abonos a capital cuando puedas; la mayoría de los bancos te deja hacerlo.</p>

<h2 id="enganche">El enganche: 10 % o 20 %</h2>
<p>El enganche es lo que pagas tú de contado. El aforo es la parte del valor de la casa que financia el banco; con 10 % de enganche el aforo es 90 %.</p>
<p>Supón una casa de 2.5 millones. Con 10 % de enganche ({m(250000)}) pides {m(2250000)} y pagas <b>{m(E10['pay'],2)}</b> al mes al 10 % a 20 años. Con 20 % ({m(500000)}) pides 2 millones y pagas <b>{m(E20['pay'],2)}</b>. Son {m(E10['pay']-E20['pay'])} menos cada mes y {m(E10['int']-E20['int'])} menos de intereses. Además, con más enganche algunos bancos ofrecen mejor tasa.</p>
<p>Al enganche súmale los gastos de compra: avalúo, comisión por apertura, gastos notariales y el impuesto sobre adquisición de inmuebles (ISAI) de tu estado o municipio. Cambian mucho según el estado y el precio, así que pide al notario un presupuesto antes de apartar la casa.</p>

<h2 id="amortizacion">Por qué al principio casi todo es interés</h2>
<p>En el primer mes de un crédito de 2 millones al 10 %, el interés es 2,000,000 × 10 % ÷ 12 = <b>{m(first_int,2)}</b>. De tu pago de {m(B['pmt'],2)}, solo {m(B['pmt']-first_int,2)} bajan la deuda. Cada mes el saldo baja un poco, el interés baja y la parte que va a capital sube.</p>
''' + table(['Año', 'Intereses del año', 'Capital pagado', 'Saldo al final'], AM) + f'''
<p>Después de 5 años de pagos todavía debes {m(R[4][3])}. Es normal y no es un truco del banco: es la forma en que se calcula el pago fijo (sistema francés). La fórmula es pago = P × r ÷ (1 − (1 + r)<sup>−n</sup>), donde P es el monto, r la tasa mensual (tasa anual ÷ 12) y n el número de meses.</p>

<h2 id="abonos">Abonos a capital: lo que ahorras</h2>
<p>Un abono a capital es dinero extra que va directo a bajar el saldo, sin pagar intereses. Dos ejemplos con 2 millones al 10 % a 20 años:</p>
<p>Si abonas 2,000 pesos extra cada mes, terminas en {PP1[0]} meses en lugar de 240 y te ahorras unos <b>{m(PP1[2])}</b> de intereses. Si en el año 5 recibes un aguinaldo, herencia o venta de un auto y abonas 200 mil pesos de una vez, manteniendo la misma mensualidad, terminas en {PP2[0]} meses y ahorras unos <b>{m(PP2[2])}</b>.</p>
<p>Cuando abones, el banco te pregunta si quieres reducir el plazo o la mensualidad. Reducir plazo ahorra más intereses; reducir mensualidad te da aire si tus ingresos cambian. Pide el comprobante con el saldo nuevo.</p>

<h2 id="infonavit">Banco, Infonavit o Fovissste</h2>
<p>Si trabajas con IMSS, tienes subcuenta de vivienda en el Infonavit; si trabajas para el gobierno federal, en el Fovissste. Ese ahorro puede servir de enganche y puedes combinar un crédito del instituto con uno bancario (por ejemplo Cofinavit). Los montos y tasas de los institutos dependen de tu salario, edad y puntos, y cambian durante el año; consúltalos en Mi Cuenta Infonavit o en el portal del Fovissste con tu propio número de seguridad social o CURP. Este simulador sirve para la parte bancaria.</p>

<h2 id="errores">Errores comunes al usar un simulador</h2>
<p>Poner el precio de la casa en lugar del monto del crédito. Resta primero tu enganche.</p>
<p>Comparar mensualidades con distinto seguro. Un banco puede anunciar un pago menor porque no incluye el seguro de daños; compara siempre la tabla completa o el CAT.</p>
<p>Escribir el CAT en el campo de tasa. Esa cifra ya incluye seguros y comisiones, así que contarías dos veces. Usa la tasa de interés.</p>
<p>Olvidar que la tasa del anuncio es “desde”. Lo que vale es la que aparece en tu oferta vinculante.</p>

<h2 id="faq" style="margin-top:22px">Preguntas frecuentes</h2>
''' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + '''
<p class="note">Fuentes (revisadas el 12 de diciembre de 2026): <a href="https://www.banxico.org.mx/publicaciones-y-prensa/anuncios-de-las-decisiones-de-politica-monetaria/%7B43236252-D06E-5231-27E8-058810A86A52%7D.pdf" rel="nofollow">Banxico – Anuncio de Política Monetaria, 5 de noviembre de 2026</a>; <a href="https://www.banxico.org.mx/TablasWeb/informes-trimestrales/abril-junio-2026/99C60865-3502-4289-85F2-D4777984FFA8.html" rel="nofollow">Banxico – Informe Trimestral abril–junio 2026, tasa de nuevos créditos a la vivienda</a>; <a href="https://www.condusef.gob.mx/documentos/rcd/quien_es_quien/qq-crd-hip-sep-2026.pdf" rel="nofollow">CONDUSEF – Quién es Quién en Crédito Hipotecario, septiembre 2026</a>; <a href="https://sat.gob.mx/minisitio/DeduccionesPersonales/creditos_hipotecarios.html" rel="nofollow">SAT – Deducciones personales: créditos hipotecarios</a>; <a href="https://www.gob.mx/cms/uploads/attachment/file/710876/Ley_del_Impuesto_sobre_la_Renta_ART_151_FRACC_IV.pdf" rel="nofollow">LISR art. 151 fr. IV</a>; <a href="https://www.inegi.org.mx/contenidos/saladeprensa/boletines/2026/uma/uma2026.pdf" rel="nofollow">INEGI – UMA 2026</a>. Los ejemplos se calcularon con la fórmula de este simulador. Es una estimación; la cifra que vale es la de la oferta vinculante de tu banco. No es asesoría financiera.</p>'''

art = art.replace(' %', '&nbsp;%')
out = build(P, 'Simulador de crédito hipotecario 2026 – cuánto pago al mes',
            'Calcula tu mensualidad hipotecaria 2026: 2 millones al 10 % a 20 años = $19,300 al mes más seguros. Tasas Banxico y CAT CONDUSEF, plazos, enganche y abonos a capital.',
            art, FAQ, form=form)
add_top(out, [('Por', 'Calculadoras Hong Life'), ('Revisado', '12/12/2026'), ('Fuentes', 'Banxico, CONDUSEF, SAT, INEGI')],
        [('form', 'Simulador'), ('tabla', 'Mensualidad por monto'), ('tasas', 'Tasas y CAT hoy'), ('tasa', 'Efecto de la tasa'),
         ('plazo', '10, 20 o 30 años'), ('enganche', 'El enganche'), ('amortizacion', 'Por qué al principio es interés'),
         ('abonos', 'Abonos a capital'), ('infonavit', 'Banco, Infonavit o Fovissste'), ('errores', 'Errores comunes'), ('faq', 'Preguntas frecuentes')],
        'En esta página', views=('#ex-table', 'es'))
print(out, B['pay'], PP1, PP2)
