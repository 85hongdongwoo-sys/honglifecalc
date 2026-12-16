"""México – Calculadora ISR mensual (sueldos y salarios), enriquecida el 16/12/2026.
Ejemplos calculados con la fórmula de la propia calculadora (mxISR en /assets/w2.js, reimplementada aquí: isr()).
La calculadora ya usaba la tarifa 2026 correcta y el subsidio de $535.65 con límite de $11,492.66: no se cambió la fórmula.
Sólo se cambió la nota del resultado (C.s.n6): quitamos el "2.5–3 % de IMSS" (no verificado hoy) y agregamos que en enero
de 2026 el subsidio fue distinto (15.59 %, $536.22) y que el subsidio no se entrega en efectivo si es mayor que el ISR.

Fuentes oficiales, revisadas el 16 de diciembre de 2026:
- SAT, Anexo 8 de la RMF 2026 (DOF 28/12/2025), B.V tarifa mensual art. 96 LISR (11 renglones, 1.92 % a 35 %),
  B.IV tarifa quincenal, C.II tarifa anual 2026:
  https://www.sat.gob.mx/minisitio/NormatividadRMFyRGCE/documentos2026/rmf/anexos/Anexo-8-RMF-2026_DOF-28122025.pdf
- DOF 31/12/2025, Decreto por el que se modifica el diverso que otorga el subsidio para el empleo: 15.02 % del valor
  mensual de la UMA, límite de ingresos $11,492.66, enero 2026 con 15.59 % ($536.22 en considerandos), periodos menores a
  un mes = monto mensual / 30.4 × días, se excluyen pagos por separación: https://sidof.segob.gob.mx/notas/docFuente/5777649
- DOF 01/05/2024, Decreto que otorga el subsidio para el empleo, art. Segundo: la diferencia no se aplica después ni se
  entrega cantidad alguna: https://sidof.segob.gob.mx/notas/docFuente/5725287
- INEGI, comunicado UMA 2026: diaria $117.31, mensual $3,566.22, anual $42,794.64, vigente desde 1/02/2026:
  https://www.inegi.org.mx/contenidos/saladeprensa/boletines/2026/uma/uma2026.pdf
- DOF 09/12/2025, Resolución CONASAMI: salario mínimo general 2026 $315.04 diarios, ZLFN $440.87, desde 1/01/2026:
  https://sidof.segob.gob.mx/notas/docFuente/5775534
- SAT, LISR art. 96 (retenciones = pagos provisionales; no retención a quien sólo gana un salario mínimo general; entero a
  más tardar el día 17): https://wwwmat.sat.gob.mx/articulo/36534/articulo-96
- SAT, LISR art. 93 fr. XIV (gratificación anual exenta 30 días, prima vacacional y PTU 15 días, prima dominical 1 por
  domingo) y fr. I (horas extra): https://wwwmat.sat.gob.mx/articulo/15199/articulo-93
Dejado fuera (no verificado hoy): porcentajes de cuotas obreras IMSS 2026 (por eso el neto es "antes de IMSS"), valor de
la UMA 2025 usado en enero, monto de ingresos que obliga a presentar declaración anual, reglas del art. 174 del
Reglamento para aguinaldo, tarifa semanal, tarifas del art. 106 (honorarios/arrendamiento).
"""
import sys; sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/mx/calculadora-isr.html'
CHK = '16 de diciembre de 2026'

MX = [(0.01, 844.59, 0, .0192), (844.60, 7168.51, 16.22, .064), (7168.52, 12598.02, 420.95, .1088),
      (12598.03, 14644.64, 1011.68, .16), (14644.65, 17533.64, 1339.14, .1792), (17533.65, 35362.83, 1856.84, .2136),
      (35362.84, 55736.68, 5665.16, .2352), (55736.69, 106410.50, 10457.09, .30), (106410.51, 141880.66, 25659.23, .32),
      (141880.67, 425641.99, 37009.69, .34), (425642.00, float('inf'), 133488.54, .35)]
QU = [(0.01, 416.70, 0, .0192), (416.71, 3537.15, 7.95, .064), (3537.16, 6216.15, 207.75, .1088),
      (6216.16, 7225.95, 499.20, .16), (7225.96, 8651.40, 660.75, .1792), (8651.41, 17448.75, 916.20, .2136),
      (17448.76, 27501.60, 2795.25, .2352), (27501.61, 52505.25, 5159.70, .30), (52505.26, 70006.95, 12660.75, .32),
      (70006.96, 210020.70, 18261.30, .34), (210020.71, float('inf'), 65866.05, .35)]
SUB, LIM = 535.65, 11492.66
UMA_D, UMA_M = 117.31, 3566.22
SM, SMF = 315.04, 440.87


def row_of(s, T=MX):
    return next((r for r in T if s <= r[1]), T[-1])


def isr(s, sub=True, T=MX, subamt=SUB, lim=LIM):
    r = row_of(s, T)
    det = r[2] + (s - r[0]) * r[3] if s > 0 else 0
    sb = min(det, subamt) if (sub and s <= lim) else 0
    return dict(s=s, r=r, det=det, sub=sb, ret=det - sb, net=s - det + sb, ef=(det - sb) / s if s else 0)


def mxn(x, d=2):
    return f'${x:,.{d}f}'


def pct(x, d=2):
    return f'{x * 100:.{d}f} %'


assert abs(UMA_M * .1502 - SUB) < 0.005  # 3,566.22 × 15.02 % = 535.646 → $535.65
SMM = round(SM * 30.4, 2)       # 9,577.22
SMFM = round(SMF * 30.4, 2)     # 13,402.45
AMTS = [SMM, 10000, 11000, 12000, 15000, 18000, 20000, 25000, 30000, 40000, 50000, 70000, 100000, 150000]
R = {a: isr(a) for a in AMTS}
assert abs(R[18000]['ret'] - 1956.45) < 0.01

rows = []
for a in AMTS:
    r = R[a]
    rows.append([mxn(a) + (' (salario mínimo × 30.4)' if a == SMM else ''), mxn(r['det']), mxn(r['sub']),
                 '<b>' + mxn(r['ret']) + '</b>', mxn(r['net']), pct(r['ef'])])
EXT = table(['Sueldo mensual', 'ISR según tarifa', 'Subsidio', 'ISR a retener', 'Sueldo neto (antes de IMSS)', 'Tasa efectiva'], rows)

TAR = table(['Límite inferior', 'Límite superior', 'Cuota fija', '% sobre el excedente'],
            [[mxn(r[0]), 'En adelante' if r[1] == float('inf') else mxn(r[1]), mxn(r[2]), pct(r[3])] for r in MX])
TARQ = table(['Límite inferior', 'Límite superior', 'Cuota fija', '% sobre el excedente'],
             [[mxn(r[0]), 'En adelante' if r[1] == float('inf') else mxn(r[1]), mxn(r[2]), pct(r[3])] for r in QU])

E18, E11, E45 = isr(18000), isr(11000), isr(45000)
E11n = isr(11000, sub=False)
# salto del subsidio
A1, A2 = isr(11492.66), isr(11500)
A3 = isr(12000)
# sueldo con el que recuperas el neto de quien gana justo el límite (renglón de 10.88 %)
_r = row_of(12000)
BE = (A1['net'] + _r[2] - _r[0] * _r[3]) / (1 - _r[3])
assert _r[0] <= BE <= _r[1]
# frontera: salario mínimo ZLFN
F = isr(SMFM)
# quincena
Q9 = isr(9000, sub=False, T=QU)
M18 = isr(18000)
SUBQ = SUB / 30.4 * 15
SUBW = SUB / 30.4 * 7
# aguinaldo exento, prima vacacional, PTU
AGU = 30 * UMA_D
PV = 15 * UMA_D
# aumento de 20,000 a 22,000
U1, U2 = isr(20000), isr(22000)
# cambio de tramo 35,362.83 → 35,400
B1, B2 = isr(35362.83), isr(35400)

FAQ = [
    ('¿Cuánto ISR me quitan si gano 18,000 pesos al mes?',
     f'Con la tarifa mensual 2026 te retienen {mxn(E18["ret"])}. Tu sueldo queda en {mxn(E18["net"])} antes de las cuotas del IMSS. No te toca subsidio porque ganas más de {mxn(LIM)}.'),
    ('¿Cuánto ISR pago con 10,000 pesos al mes?',
     f'El ISR según la tarifa es {mxn(R[10000]["det"])}. Como ganas menos de {mxn(LIM)}, se resta el subsidio para el empleo de {mxn(SUB)} y la retención queda en {mxn(R[10000]["ret"])} al mes.'),
    ('¿Si gano el salario mínimo me retienen ISR?',
     f'No. El artículo 96 de la Ley del ISR dice que no se hace retención a quien en el mes sólo gana un salario mínimo general. En 2026 son {mxn(SM)} diarios ({mxn(SMF)} en la Zona Libre de la Frontera Norte).'),
    ('¿Cuánto es el subsidio para el empleo en diciembre de 2026?',
     f'{mxn(SUB)} al mes: el 15.02 % de la UMA mensual de {mxn(UMA_M)}. Sólo aplica si tus ingresos del mes no pasan de {mxn(LIM)}. En enero de 2026 fue de {mxn(536.22)} porque el decreto usó 15.59 %.'),
    ('¿Qué pasa si el subsidio es mayor que mi ISR?',
     'Tu retención queda en cero, pero la diferencia no te la pagan ni la puedes usar en otro mes. Así lo dice el decreto del subsidio para el empleo de 2024, que sigue vigente con los cambios de 2025 y 2026.'),
    ('¿Qué porcentaje de ISR me toca?',
     f'Depende del renglón de la tarifa: va de 1.92 % a 35 % sobre el excedente. Pero tu tasa real es menor. Con 30,000 pagas {pct(R[30000]["ef"])} de tu sueldo; con 100,000, {pct(R[100000]["ef"])}.'),
    ('¿El aguinaldo paga ISR?',
     f'Sólo la parte que pasa de 30 UMA diarias, que en 2026 son {mxn(AGU)}. Si tu aguinaldo es de 15 días con un sueldo de 18,000, son unos {mxn(18000 / 30 * 15)}; la parte gravada es {mxn(18000 / 30 * 15 - AGU)}.'),
    ('¿Por qué mi recibo de nómina no coincide con la calculadora?',
     'Lo más común: te pagan por quincena o por semana y la empresa usa otra tarifa, tu sueldo gravable incluye horas extra o bonos, o lo que ves de menos son las cuotas del IMSS, el Infonavit o un préstamo. Esta calculadora sólo calcula el ISR mensual.'),
    ('¿Me conviene un aumento si pierdo el subsidio?',
     f'Casi siempre sí, salvo justo en el límite. Si pasas de {mxn(11492.66)} a {mxn(11500)}, tu neto baja de {mxn(A1["net"])} a {mxn(A2["net"])}. Necesitas llegar a unos {mxn(BE, 0)} al mes para recuperar ese neto.'),
    ('¿La retención de ISR es el impuesto final del año?',
     'No. Lo que te retienen cada mes es un pago provisional a cuenta del impuesto anual. Al cierre del año tu patrón hace el cálculo anual o tú presentas tu declaración, y ahí sale si te falta pagar o si tienes saldo a favor.'),
]

N6_OLD = 'No incluye cuotas obreras del IMSS (aprox. 2.5–3 % del salario).'
N6_NEW = ('En enero de 2026 el subsidio fue de $536.22 (15.59 % de la UMA). Si el subsidio es mayor que el ISR, la retención queda en cero y la diferencia no se paga. '
          'No incluye cuotas obreras del IMSS.')

art = f'''
<h2 id="tabla">Tabla ISR mensual 2026 del SAT (artículo 96)</h2>
<p>Esta es la tarifa que usa tu patrón para calcular la retención de un pago mensual. Viene en el Anexo 8 de la Resolución Miscelánea Fiscal 2026, publicada en el Diario Oficial el 28 de diciembre de 2025. Es la misma todo el año: de enero a diciembre no cambia.</p>
{TAR}
<p>Cómo leerla: buscas el renglón donde cae tu sueldo gravable. "Excedente" es lo que tu sueldo pasa del límite inferior de ese renglón. A ese excedente le aplicas el porcentaje y le sumas la cuota fija. El porcentaje nunca se aplica a todo tu sueldo, sólo a lo que sobra arriba del límite.</p>

<h2 id="ejemplos">ISR y sueldo neto en los sueldos más comunes</h2>
<p>Estos números salen de la calculadora de arriba, con subsidio cuando aplica. El neto es antes de las cuotas obreras del IMSS, del Infonavit y de cualquier otro descuento.</p>
<div id="ex-table">{EXT}</div>
<p>Fíjate en la última columna. Con 10,000 al mes pagas {pct(R[10000]["ef"])} de tu sueldo; con 50,000, {pct(R[50000]["ef"])}. La tarifa sube por escalones, pero tu tasa efectiva (el ISR dividido entre tu sueldo) sube despacio, porque cada porcentaje sólo pega en el pedazo de sueldo de ese escalón.</p>
<p>El primer renglón merece una aclaración. Un salario mínimo de {mxn(SM)} diarios por 30.4 días da {mxn(SMM)} al mes, y la tarifa le asigna {mxn(R[SMM]["det"])} de ISR, que el subsidio deja en {mxn(R[SMM]["ret"])}. Aun así, si sólo ganas el mínimo, la ley dice que no te deben retener nada (más abajo está el detalle).</p>

<h2 id="paso">Cómo se calcula, paso a paso</h2>
<h3>Sueldo de 18,000 al mes</h3>
<p>Es el ejemplo que trae la calculadora. 18,000 cae en el renglón que empieza en {mxn(E18["r"][0])}.</p>
<ol>
<li>Excedente: 18,000 − {mxn(E18["r"][0])} = {mxn(18000 - E18["r"][0])}.</li>
<li>Impuesto marginal: {mxn(18000 - E18["r"][0])} × {pct(E18["r"][3])} = {mxn((18000 - E18["r"][0]) * E18["r"][3])}.</li>
<li>Más la cuota fija de {mxn(E18["r"][2])}: ISR de <b>{mxn(E18["det"])}</b>.</li>
<li>Subsidio: no aplica, porque 18,000 pasa de {mxn(LIM)}.</li>
<li>Sueldo después de ISR: {mxn(E18["net"])}.</li>
</ol>
<h3>Sueldo de 11,000 al mes, con subsidio</h3>
<p>Aquí el renglón empieza en {mxn(E11["r"][0])}, con 10.88 % y cuota fija de {mxn(E11["r"][2])}. El excedente es {mxn(11000 - E11["r"][0])} y el ISR según la tarifa sale en {mxn(E11["det"])}. Como 11,000 está por debajo del límite del decreto, se restan {mxn(SUB)} de subsidio. La retención final es <b>{mxn(E11["ret"])}</b> y te quedan {mxn(E11["net"])}. Sin el subsidio te quitarían {mxn(E11n["ret"])}.</p>
<h3>Sueldo de 45,000 al mes</h3>
<p>Renglón de {mxn(E45["r"][0])} a {mxn(E45["r"][1])}: 23.52 % sobre el excedente de {mxn(45000 - E45["r"][0])}, más {mxn(E45["r"][2])} de cuota fija. Total: {mxn(E45["det"])} de ISR al mes y {mxn(E45["net"])} de neto. La tasa efectiva es {pct(E45["ef"])}, no 23.52 %.</p>
<p>La fórmula, ya con los números vistos: <b>ISR = cuota fija + (sueldo − límite inferior) × porcentaje − subsidio</b>.</p>

<h2 id="subsidio">Subsidio para el empleo 2026: cuánto es y quién lo recibe</h2>
<p>El subsidio para el empleo es una rebaja que se descuenta directo del ISR de los sueldos bajos. Desde 2024 ya no es una tabla con varios montos: es una sola cantidad que se calcula con la UMA (Unidad de Medida y Actualización, el valor que publica el INEGI y que sirve de referencia para multas, topes y exenciones).</p>
{table(['Concepto', 'Valor 2026'], [
    ['UMA diaria (desde el 1 de febrero de 2026)', mxn(UMA_D)],
    ['UMA mensual', mxn(UMA_M)],
    ['Porcentaje del subsidio (febrero a diciembre)', '15.02 % de la UMA mensual'],
    ['Subsidio mensual máximo', mxn(SUB)],
    ['Subsidio de enero de 2026 (15.59 %)', mxn(536.22)],
    ['Límite de ingresos del mes para recibirlo', mxn(LIM)],
    ['Subsidio por quincena (15 días)', mxn(SUBQ)],
    ['Subsidio por semana (7 días)', mxn(SUBW)],
])}
<p>Los montos por quincena y semana salen de la regla del decreto: el subsidio mensual se divide entre 30.4 y se multiplica por los días del periodo. Para saber si tienes derecho, se cuentan tus ingresos por salarios del mes. No cuentan la prima de antigüedad, las indemnizaciones ni otros pagos por separación.</p>
<p>Dos cosas que la gente pregunta mucho. Primero, si el subsidio es más grande que tu ISR, tu retención queda en cero y ya: la diferencia no te la depositan ni se guarda para otro mes. Segundo, el subsidio tiene un corte brusco. Quien gana {mxn(11492.66)} paga {mxn(A1["ret"])} de ISR; quien gana {mxn(11500)} paga {mxn(A2["ret"])}. Ganar 7 pesos más le cuesta {mxn(A1["net"] - A2["net"])} de neto. Incluso con 12,000 el neto ({mxn(A3["net"])}) sigue abajo. Hay que llegar a unos {mxn(BE, 0)} al mes para recuperar el mismo neto. Si estás negociando un aumento que te saca del subsidio, pide que te deje arriba de esa cifra.</p>

<h2 id="minimo">Salario mínimo 2026 y la Zona Libre de la Frontera Norte</h2>
<p>La CONASAMI fijó para 2026 un salario mínimo general de {mxn(SM)} diarios y de {mxn(SMF)} en los municipios de la Zona Libre de la Frontera Norte, vigentes desde el 1 de enero. El artículo 96 de la Ley del ISR dice que no se hace retención a quien en el mes sólo percibe un salario mínimo general de su zona.</p>
<p>Esto importa más en la frontera. {mxn(SMF)} por 30.4 días son {mxn(SMFM)} al mes: ya pasa el límite del subsidio, y si se aplicara la tabla, el ISR sería de {mxn(F["det"])}. Por la regla del salario mínimo, a quien gana exactamente el mínimo fronterizo no se le retiene. En cuanto cobras algo arriba del mínimo (por ejemplo, horas extra o un bono gravable), esa protección ya no aplica y la calculadora te da la retención normal.</p>

<h2 id="quincena">Si te pagan por quincena o por semana</h2>
<p>La calculadora trabaja con el sueldo del mes. Muchas empresas pagan por quincena y usan la tarifa quincenal del mismo Anexo 8:</p>
{TARQ}
<p>Con 9,000 por quincena (18,000 al mes), la tarifa quincenal da {mxn(Q9["det"])} por quincena, o sea {mxn(Q9["det"] * 2)} en el mes. La tarifa mensual da {mxn(M18["det"])}. Son {mxn(Q9["det"] * 2 - M18["det"])} más al mes con la tarifa quincenal, porque sus límites no son exactamente la mitad de los mensuales. Esa diferencia se ajusta en el cálculo anual. Si tu recibo quincenal trae un ISR parecido a la mitad del resultado de la calculadora, todo está en orden.</p>

<h2 id="prestaciones">Aguinaldo, prima vacacional, PTU y horas extra</h2>
<p>No todo lo que cobras paga ISR completo. El artículo 93 de la ley deja una parte exenta. La ley habla de "salario mínimo", pero desde la reforma de desindexación de 2016 esos topes se calculan con la UMA.</p>
{table(['Prestación', 'Parte exenta al año', 'Monto 2026 (UMA de $117.31)'], [
    ['Aguinaldo (gratificación anual)', '30 UMA diarias', mxn(AGU)],
    ['Prima vacacional', '15 UMA diarias', mxn(PV)],
    ['Reparto de utilidades (PTU)', '15 UMA diarias', mxn(PV)],
    ['Prima dominical', '1 UMA por cada domingo trabajado', mxn(UMA_D) + ' por domingo'],
])}
<p>Un ejemplo con aguinaldo. Si ganas 18,000 y te dan 15 días de aguinaldo, el aguinaldo es de {mxn(18000 / 30 * 15)}. Exentos: {mxn(AGU)}. Gravados: {mxn(18000 / 30 * 15 - AGU)}. Esa parte gravada se suma al sueldo de diciembre y paga ISR con la misma tarifa. Para ver el neto de tu aguinaldo usa la <a href="/mx/aguinaldo/">calculadora de aguinaldo 2026</a>.</p>
<p>Horas extra: si ganas más del mínimo, la mitad de lo que te pagan por tiempo extra está exenta, con un tope de cinco veces el salario mínimo por cada semana. La otra mitad se suma a tu sueldo gravable. La <a href="/mx/calculadora-horas-extra.html">calculadora de horas extra</a> te ayuda con el monto.</p>

<h2 id="casos">Qué cambia si…</h2>
<h3>…te suben el sueldo de 20,000 a 22,000</h3>
<p>El bruto sube 2,000. El ISR pasa de {mxn(U1["ret"])} a {mxn(U2["ret"])}, así que tu neto sube {mxn(U2["net"] - U1["net"])}. De cada peso del aumento te quedas con unos {(U2["net"] - U1["net"]) / 2000 * 100:.0f} centavos antes de IMSS. Un aumento nunca te hace perder dinero por cambiar de renglón: eso sólo pasa con el corte del subsidio que vimos arriba.</p>
<h3>…pasas a otro renglón de la tabla</h3>
<p>Con {mxn(35362.83)} pagas {mxn(B1["det"])}; con {mxn(35400)} pagas {mxn(B2["det"])}. Los renglones están armados para que no haya saltos: la cuota fija de cada uno es justo lo que se paga al llegar a su límite inferior.</p>
<h3>…tienes dos trabajos al mismo tiempo</h3>
<p>Cada patrón te retiene como si su sueldo fuera tu único ingreso. Al juntar todo en el año, la suma suele quedar en un renglón más alto y te sale ISR a pagar. Con dos patrones en el mismo año normalmente debes presentar tu declaración anual; usa la <a href="/mx/declaracion-anual-isr.html">calculadora de declaración anual</a>.</p>
<h3>…cobras por honorarios o estás en RESICO</h3>
<p>Esta tarifa no es para ti. Los honorarios tienen pagos provisionales con otras reglas, y en el Régimen Simplificado de Confianza se paga una tasa sobre lo cobrado. Revisa la <a href="/mx/calculadora-resico.html">calculadora RESICO</a>.</p>
<h3>…tu recibo trae un ISR distinto</h3>
<p>Revisa primero el periodo (quincena, semana, catorcena), luego si se sumaron horas extra, bonos o vales gravados, y al final si en diciembre se hizo el ajuste anual. Tu patrón debe enterar lo que te retuvo al SAT a más tardar el día 17 del mes siguiente, y tu recibo de nómina (CFDI) es la prueba de cuánto te retuvieron. Puedes descargar tus recibos desde el portal del SAT.</p>

<h2 id="faq" style="margin-top:22px">Preguntas frecuentes</h2>
''' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + f'''
<p class="note">Fuentes (revisadas el {CHK}): <a href="https://www.sat.gob.mx/minisitio/NormatividadRMFyRGCE/documentos2026/rmf/anexos/Anexo-8-RMF-2026_DOF-28122025.pdf" rel="nofollow">SAT – Anexo 8 de la RMF 2026 (tarifas mensual, quincenal y anual)</a>; <a href="https://sidof.segob.gob.mx/notas/docFuente/5777649" rel="nofollow">DOF 31/12/2025 – Decreto que modifica el subsidio para el empleo</a>; <a href="https://sidof.segob.gob.mx/notas/docFuente/5725287" rel="nofollow">DOF 01/05/2024 – Decreto que otorga el subsidio para el empleo</a>; <a href="https://www.inegi.org.mx/contenidos/saladeprensa/boletines/2026/uma/uma2026.pdf" rel="nofollow">INEGI – UMA 2026</a>; <a href="https://sidof.segob.gob.mx/notas/docFuente/5775534" rel="nofollow">DOF 09/12/2025 – Resolución de la CONASAMI, salarios mínimos 2026</a>; <a href="https://wwwmat.sat.gob.mx/articulo/36534/articulo-96" rel="nofollow">SAT – LISR artículo 96</a>; <a href="https://wwwmat.sat.gob.mx/articulo/15199/articulo-93" rel="nofollow">SAT – LISR artículo 93</a>. Los ejemplos están calculados con la fórmula de esta calculadora. Es una estimación, no asesoría fiscal: lo que cuenta es tu recibo de nómina.</p>'''

TITLE = 'Calculadora ISR 2026: tabla mensual del SAT y subsidio al empleo'
DESC = 'Calcula el ISR mensual de tu sueldo con la tabla 2026 del SAT (art. 96) y el subsidio de $535.65. Ejemplos de 10,000 a 150,000 y sueldo neto.'

if __name__ == '__main__':
    out = build(P, TITLE, DESC, art, FAQ)
    s = open(out, encoding='utf-8').read()
    if N6_OLD in s:
        s = s.replace(N6_OLD, N6_NEW, 1)
    open(out, 'w', encoding='utf-8').write(s)
    add_top(out, [('Por', 'Hong Life Calculators'), ('Revisado', CHK), ('Fuentes', 'SAT, DOF, INEGI, CONASAMI')],
            [('form', 'Calculadora'), ('tabla', 'Tabla ISR mensual 2026'), ('ejemplos', 'ISR en sueldos comunes'),
             ('paso', 'Cálculo paso a paso'), ('subsidio', 'Subsidio para el empleo'), ('minimo', 'Salario mínimo y frontera'),
             ('quincena', 'Pago por quincena'), ('prestaciones', 'Aguinaldo, PTU y horas extra'), ('casos', 'Qué cambia si…'),
             ('faq', 'Preguntas frecuentes')], 'En esta página', views=('#ex-table', 'es'))
    print(out)
    for a in AMTS:
        r = R[a]; print(a, round(r['det'], 2), round(r['sub'], 2), round(r['ret'], 2), round(r['net'], 2))
    print('A1', A1['net'], 'A2', A2['net'], 'A3', A3['net'], 'F', F['det'], 'Q9', Q9['det'], 'U', U1['ret'], U2['ret'], 'B', B1['det'], B2['det'])
