"""/co/calculadora-licencia-maternidad.html (18/12/2026) — español de Colombia, COP $1.234.567.

Fórmula original: valor = IBC ÷ 30 × días; días = 126 (18 semanas) o 140 con parto múltiple. Correcta (la EPS liquida por
días sobre el IBC del día uno de la licencia, Decreto 1427 de 2022).
Calculadora ampliada (se conservan los ids s y mu):
  - #mu ahora dice "parto múltiple o hijo con discapacidad" (+2 semanas, art. 236 num. 5 CST tras Ley 2114 de 2021).
  - nuevo #pr días extra por parto prematuro (los que certifica el médico: diferencia entre edad gestacional y término).
  - nuevo #dc días cotizados durante la gestación y #dg días de gestación: si cotizó menos, pago proporcional
    días cotizados ÷ período real de gestación (art. 2.2.3.2.1 Decreto 780 de 2016, modificado por Decreto 1427 de 2022).
  - nuevo #sp IBC del padre (opcional) → licencia de paternidad de 2 semanas (14 días).
  - aviso si el IBC es menor que el salario mínimo 2026 ($1.750.905).
  Valores por defecto 2.400.000 / sin extras → $10.080.000 (igual que antes; verificado en Playwright).
Cálculo propio de la página (inline), no compartido: no hace falta script de parche.

Fuentes oficiales revisadas el 18/12/2026:
- Función Pública, Ley 2114 de 2021 (norma.php?i=167967): art. 236 CST num. 1 (18 semanas, salario devengado al iniciar),
  num. 2 (salario variable: promedio del último año), num. 4 (padre si la madre fallece, abandona o enferma; adopción),
  num. 5 (prematuro: diferencia gestacional; múltiple o hijo con discapacidad +2 semanas), num. 6 (1 semana antes + 17,
  o 2 + 16, o 18 después por razón médica), par. 1 (semana preparto obligatoria), par. 2 (paternidad 2 semanas, EPS,
  proporcional a semanas cotizadas, registro civil 30 días, +1 semana por punto de baja del desempleo estructural, máx. 5),
  par. 4 (compartida: últimas 6 semanas, la madre toma las primeras 12, acuerdo y autorización médica), par. 5 (parental
  flexible de tiempo parcial: doble de tiempo a media jornada; padre antes de la semana 2, madre no antes de la 13; respuesta en 5 días hábiles).
- Función Pública, Ley 1822 de 2017 (i=78833): art. 239 CST — despido solo con autorización del Ministerio del Trabajo,
  presunción durante embarazo y 3 meses posparto, indemnización de 60 días + semanas de licencia no tomadas.
- Función Pública, Decreto 1427 de 2022 (i=191146): arts. 2.2.3.2.1 (requisitos, proporcional), 2.2.3.2.3 (independiente
  con IBC de 1 SMMLV: hasta 2 períodos sin cotizar → completa; IBC nunca menor a 1 SMMLV), 2.2.3.2.4 (certificado 3 días),
  2.2.3.2.7 (paternidad: disfrutar en 30 días, IBC del mes del nacimiento), 2.2.3.2.8 (incapacidad concomitante),
  2.2.3.2.9 (IBC del día uno; varios aportantes), 2.2.3.4.1 y 2.2.3.4.3 (documentos; EPS 15 días hábiles + 5 para pagar,
  pago al aportante), 2.2.3.4.5 (variación de IBC > 40 % sobre promedio de 12 meses no se tiene en cuenta).
- Función Pública, Conceptos 114881 de 2022 y 032281 de 2023 (ampliación de la licencia de paternidad).
- DNP Resolución 0348 de 16/02/2026 (D.O. 53.401): tasa de desempleo estructural 2025 = 10,54 %; DNP Res. 0185 de 2024:
  2023 = 11,21 %; documento DNP dic. 2024: 11,07 %.
- Decreto 0159 de 19/02/2026 (normograma MinTIC): salario mínimo 2026 $1.750.905 (Decreto 1469 de 2025, +23 %, +$327.405).
No se pudo abrir hoy: secretariasenado.gov.co (permiso no concedido) – se usó el texto de Función Pública.
Dejado fuera (no verificado): número de semanas de paternidad vigente en 2026 tras la ampliación (falta el nivel de
referencia de 2021 en una fuente oficial; se usa la base de 2 semanas y se dice que hay que confirmarlo con la EPS),
salario mínimo 2027 (sin decreto oficial a la fecha), IBC de independientes por contrato (40 %), reglas para muerte del
bebé, trámites propios de cada EPS (Nueva EPS, Sanitas, Sura, Salud Total).
"""
import sys
sys.path.insert(0, '/home/claude/honglifecalc/build')
from decimal import Decimal, ROUND_HALF_UP
from enrich_lib import build, table, add_top

P = '/co/calculadora-licencia-maternidad.html'
CHK = '18 de diciembre de 2026'
SMMLV = 1750905

SUMMARY = ('En Colombia la licencia de maternidad en 2026 es de <b>18 semanas (126 días)</b>, unos 4,2 meses, pagada por la EPS '
           'con el 100 % del IBC: IBC ÷ 30 × 126. Con un salario mínimo de $1.750.905 son $7.353.801; con parto múltiple '
           'o hijo con discapacidad se suman 2 semanas (140 días), y el padre tiene 2 semanas de licencia de paternidad.')


def rnd(x):
    return int(Decimal(repr(x)).quantize(Decimal('1'), ROUND_HALF_UP))


def m(x):
    return '$' + f'{rnd(x):,}'.replace(',', '.')


def lic(s, mu=False, pr=0, dc=0, dg=273):
    days = 126 + (14 if mu else 0) + pr
    f = min(1, dc / dg) if (dc > 0 and dg > 0) else 1
    return dict(d=s / 30, days=days, f=f, v=s / 30 * days * f)


D = lic(2400000)
IBCS = [SMMLV, 2000000, 2400000, 3000000, 4500000, 6000000]
T_IBC = table(['IBC mensual', 'Valor por día', '18 semanas (126 días)', '20 semanas (140 días)', 'Paternidad (14 días)'],
              [[m(s) + (' (mínimo 2026)' if s == SMMLV else ''), m(s / 30), m(lic(s)['v']), m(lic(s, True)['v']), m(s / 30 * 14)] for s in IBCS])

E1 = lic(SMMLV)
E2 = lic(2400000, True)
E3 = lic(3000000, pr=35)
E4 = lic(2000000, dc=182, dg=273)
E5 = lic(4500000)
T_EX = table(['Caso', 'Datos', 'Días', 'Pago de la EPS'],
             [['Salario mínimo', m(SMMLV) + ', embarazo cotizado completo', '126', m(E1['v'])],
              ['Gemelos', m(2400000) + ', parto múltiple', '140', m(E2['v'])],
              ['Bebé prematuro', m(3000000) + ', nace en la semana 35 (5 semanas antes)', str(E3['days']), m(E3['v'])],
              ['Cotizó solo una parte', m(2000000) + ', 182 de 273 días cotizados', '126 × 2/3', m(E4['v'])],
              ['Salario alto', m(4500000) + ', caso normal', '126', m(E5['v'])]])

form = ('<form class="card" id="form" onsubmit="return false"><h2>Tus datos</h2>'
        '<label class="f"><span>Salario o IBC mensual ($)</span><input id="s" inputmode="decimal" value="2.400.000"><small>El IBC es el ingreso base de cotización que aparece en tu planilla PILA. Si tu salario es variable, usa el promedio del último año.</small></label>'
        '<label class="chk"><input type="checkbox" id="mu"> Parto múltiple o hijo con discapacidad (+2 semanas)</label>'
        '<label class="f"><span>Días extra por parto prematuro</span><input id="pr" inputmode="numeric" value="0"><small>La diferencia entre la edad gestacional al nacer y el nacimiento a término, según el certificado del médico.</small></label>'
        '<label class="f"><span>Días cotizados durante el embarazo (opcional)</span><input id="dc" inputmode="numeric" value="" placeholder="vacío = cotizaste todo el embarazo"></label>'
        '<label class="f"><span>Duración del embarazo (días)</span><input id="dg" inputmode="numeric" value="273"><small>273 días = 39 semanas. Solo se usa si cotizaste menos días.</small></label>'
        '<label class="f"><span>IBC del padre para la licencia de paternidad ($, opcional)</span><input id="sp" inputmode="decimal" value=""></label>'
        '</form>')

calc = r'''function calc(){const s=num('s'),pr=Math.max(0,Math.round(num('pr'))),dc=num('dc'),dg=num('dg')||273,sp=num('sp'),w=$('mu').checked?20:18,dd=w*7+pr,f=(dc>0&&dc<dg)?dc/dg:1,v=s/30*dd*f,SM=1750905;
 const r=[['Valor diario (IBC ÷ 30)',mf(s/30)],['Días de licencia',String(dd)+(pr?' (incluye '+pr+' por prematuro)':'')],['Equivalente en meses',nf(dd/30,1)]];
 if(f<1)r.push(['Pago proporcional (días cotizados ÷ días de embarazo)',nf(f*100,1)+' %']);
 r.push(['Total licencia de maternidad',mf(v),'t']);
 if(sp>0)r.push(['Licencia de paternidad (2 semanas, 14 días)',mf(sp/30*14)]);
 return big('Pago total de la licencia',mf(v),w+' semanas'+(pr?' + '+pr+' días':'')+' ('+dd+' días)')+kv(r)+(s>0&&s<SM?'<p class="note">Ojo: si trabajas tiempo completo, el IBC no puede ser menor que el salario mínimo de 2026 ($1.750.905).</p>':'')+'<p class="note">La EPS paga el 100 % del IBC del día en que empieza la licencia.</p>'}'''

ART = f'''<h2 id="cuanto">¿Cuánto dura la licencia de maternidad en Colombia en 2026?</h2>
<p>Dura <b>18 semanas</b>, es decir 126 días calendario. En meses son unos 4,2 meses (126 ÷ 30). Esa duración la fija el artículo 236 del Código Sustantivo del Trabajo (CST), tal como quedó con la Ley 1822 de 2017 y la Ley 2114 de 2021. En 2026 las semanas no cambiaron, y a la fecha de esta revisión ninguna norma las cambia para 2027: siguen siendo 18.</p>
<p>Hay tres casos en que se alarga. Si nacen gemelos o más bebés, o si el bebé nace con una discapacidad, se suman <b>2 semanas</b> y quedan 20 (140 días). Si el bebé es prematuro, se suma la diferencia entre la edad gestacional al nacer y el nacimiento a término. Esa diferencia la certifica el médico tratante, no la calcula la EPS a ojo. Y si la mamá muere, abandona al bebé o está enferma, el papá recibe la licencia por el tiempo que faltaba.</p>
''' + table(['Situación', 'Semanas', 'Días', 'Base legal'], [
    ['Parto normal', '18', '126', 'Art. 236 num. 1 CST'],
    ['Parto múltiple o hijo con discapacidad', '20', '140', 'Art. 236 num. 5 CST'],
    ['Parto prematuro', '18 + diferencia certificada', '126 + días', 'Art. 236 num. 5 CST'],
    ['Adopción', '18', '126', 'Art. 236 num. 4 CST (desde la entrega oficial del menor)'],
    ['Licencia de paternidad', '2', '14', 'Art. 236 par. 2 CST (Ley 2114 de 2021)']]) + f'''

<h2 id="pago">¿Cuánto pagan por la licencia de maternidad?</h2>
<p>La EPS paga el <b>100 %</b> de tu IBC. El IBC (ingreso base de cotización) es el valor sobre el que tú o tu empleador pagan salud cada mes; aparece en la planilla PILA. Si eres empleada con salario fijo, casi siempre coincide con tu salario. La cuenta es por días: IBC ÷ 30 da el valor de un día, y eso se multiplica por 126.</p>
<p>Un ejemplo antes de la fórmula. Con un IBC de $2.400.000, un día vale {m(D['d'])}. Por 126 días son <b>{m(D['v'])}</b>. Ese es el valor que trae la calculadora por defecto.</p>
<p>¿Qué IBC se usa? El que se reporta el día uno de la licencia, según el Decreto 1427 de 2022. Si ganas por destajo, comisiones u otro salario variable, el artículo 236 manda tomar el promedio de lo devengado en el último año, o en todo el tiempo trabajado si llevas menos de un año. Hay un freno contra subidas de última hora: si el IBC sube más del 40 % frente al promedio de los 12 meses anteriores, esa parte de más no se tiene en cuenta.</p>
<div id="ex-table">{T_IBC}</div>
<p class="note">Calculado con la fórmula de esta página: IBC ÷ 30 × días. El salario mínimo de 2026 es $1.750.905 (Decreto 1469 de 2025, mantenido por el Decreto 0159 de 2026).</p>
<p>Para una trabajadora de tiempo completo el IBC no baja del salario mínimo, así que la licencia más baja en 2026 es {m(E1['v'])}. En 2025, con el mínimo de $1.423.500, la misma licencia daba {m(1423500 / 30 * 126)}. La diferencia sale del aumento del 23 % del salario mínimo.</p>

<h2 id="ejemplos">Cinco casos con números</h2>
{T_EX}
<p class="note">Todos los valores salen de esta calculadora. En el caso prematuro se usaron 35 días extra como ejemplo; tu certificado médico dice el número exacto.</p>
<h3>Mamá con salario mínimo</h3>
<p>Laura trabaja en un almacén en Barranquilla y gana el mínimo, $1.750.905. Su día vale {m(SMMLV / 30)}. Por las 18 semanas recibe {m(E1['v'])}.</p>
<h3>Gemelos con IBC de $2.400.000</h3>
<p>Con parto múltiple la licencia pasa a 140 días: {m(E2['v'])}. Son {m(E2['v'] - D['v'])} más que en un parto de un solo bebé.</p>
<h3>Bebé que nace antes de tiempo</h3>
<p>Diana gana $3.000.000 y su bebé nace en la semana 35. Si el médico certifica 5 semanas de diferencia (35 días), la licencia sube a {E3['days']} días y el pago a {m(E3['v'])}. Sin el certificado la EPS solo reconoce las 18 semanas normales, así que pídelo antes de salir de la clínica.</p>
<h3>Empezó a cotizar con el embarazo avanzado</h3>
<p>Valentina consiguió trabajo cuando ya tenía tres meses de embarazo. De 273 días de gestación, cotizó 182. La EPS le reconoce la licencia en proporción: 182 ÷ 273 = dos tercios. Con IBC de $2.000.000 recibe {m(E4['v'])} en lugar de {m(lic(2000000)['v'])}. Ojo: los días de descanso siguen siendo 126; lo que baja es la plata.</p>

<h2 id="semanas">Cómo se reparten las 18 semanas antes y después del parto</h2>
<p>La regla general es 1 semana antes de la fecha probable de parto y 17 después. Esa semana previa es obligatoria, salvo que el médico tratante diga otra cosa. Si por razón médica necesitas descansar antes, puedes tomar 2 semanas antes y 16 después. Si el médico considera que no debes tomar la semana previa, puedes disfrutar las 18 semanas completas después del parto.</p>
''' + table(['Opción', 'Antes del parto', 'Después del parto'], [
    ['Regla general', '1 semana', '17 semanas'], ['Por indicación médica', '2 semanas', '16 semanas'],
    ['Sin semana previa (por razón médica)', '0', '18 semanas']]) + f'''
<p>Para empezar la licencia le entregas a tu empleador un certificado médico con el estado de embarazo, la fecha probable del parto y la fecha desde la que debes descansar. Lo expide un médico de la red de tu EPS o uno que la EPS valide. Después del nacimiento el certificado de licencia debe salir en un plazo máximo de 3 días calendario.</p>

<h2 id="requisitos">Requisitos para que la EPS pague</h2>
<p>El Decreto 780 de 2016, en la versión del Decreto 1427 de 2022 (artículo 2.2.3.2.1), pide tres cosas: estar afiliada como cotizante y en estado activo, haber cotizado durante los meses de gestación y tener el certificado de la licencia. Si debías aportes, los puedes pagar con intereses de mora hasta la fecha límite de pago del período en que empieza la licencia.</p>
<ul>
<li><b>Cotizaste todo el embarazo:</b> pago completo.</li>
<li><b>Cotizaste menos tiempo:</b> pago proporcional, días cotizados frente al período real de gestación. Es la opción "días cotizados" de la calculadora.</li>
<li><b>Independiente con IBC de un salario mínimo:</b> si dejaste de cotizar hasta dos períodos, igual te pagan la licencia completa. Si fueron más de dos, se paga en proporción.</li>
</ul>
<p>¿Quién te paga? Si eres empleada, tu empleador sigue pagándote en nómina como si trabajaras y luego le cobra a la EPS. Si eres independiente (por ejemplo, con contrato de prestación de servicios y cotizando por tu cuenta), la solicitud la haces tú ante la EPS. El decreto le da a la EPS 15 días hábiles para revisar y liquidar, y 5 días hábiles más para pagar por transferencia. Si se demora, debe intereses y puedes quejarte ante la Superintendencia Nacional de Salud.</p>
<p>Para cobrar se presenta la solicitud de pago, una certificación bancaria de no más de 30 días y el certificado de la licencia. El trámite es el mismo en Nueva EPS, Sanitas, Sura, Salud Total o cualquier otra EPS; lo que cambia es el canal (oficina virtual, correo o punto de atención). Si tienes varios empleadores, cada uno recibe la parte que corresponde a lo que aportó.</p>

<h2 id="paternidad">Licencia de paternidad y licencia compartida</h2>
<p>El papá tiene <b>2 semanas</b> (14 días) de licencia remunerada, pagada por la EPS. Con un IBC de $2.400.000 son {m(2400000 / 30 * 14)}. La debe disfrutar dentro de los 30 días siguientes al nacimiento, y el registro civil del bebé se presenta a la EPS dentro de esos mismos 30 días. Si el papá cotizó menos que el tiempo de gestación, también recibe un pago proporcional. Se liquida con el IBC que él declaró en el mes del nacimiento.</p>
<p>La Ley 2114 de 2021 dejó abierta una ampliación: una semana más por cada punto porcentual que baje la tasa de desempleo estructural frente a su nivel de 2021, hasta un máximo de 5 semanas. El Departamento Nacional de Planeación publica esa tasa cada año; para 2025 la fijó en 10,54 % (Resolución 0348 de 2026), frente a 11,07 % en 2024 y 11,21 % en 2023. La calculadora usa las 2 semanas de la ley. Si tu EPS te reconoce más, multiplica el valor diario por esos días.</p>
<p>La licencia compartida sirve para que la pareja se reparta el final de la licencia. La mamá toma sí o sí las primeras 12 semanas después del parto, y las últimas 6 se pueden dividir entre los dos. Se necesita un acuerdo firmado, presentado a los empleadores dentro de los 30 días siguientes al parto, y autorización escrita del médico. No cambia el total: lo que el papá toma, la mamá lo deja de tomar.</p>
<p>Existe además la licencia parental flexible de tiempo parcial: se cambian semanas de licencia por el doble de tiempo trabajando media jornada. Por ejemplo, 2 semanas de licencia se vuelven 4 semanas a medio tiempo. El papá puede usarla antes de la semana 2 de su licencia de paternidad; la mamá, no antes de la semana 13 de la suya. El empleador tiene 5 días hábiles para responder. Para muchas familias esta opción es la que más sirve, porque alarga el tiempo en casa sin perder ingresos.</p>

<h2 id="despido">¿Me pueden despedir durante la licencia?</h2>
<p>No sin permiso. El artículo 239 del CST, reformado por la Ley 1822 de 2017, prohíbe despedir a una trabajadora embarazada o lactante sin autorización previa del Ministerio del Trabajo, y esa autorización solo procede por una justa causa. Si el despido ocurre durante el embarazo o en los 3 meses siguientes al parto, la ley presume que fue por el embarazo.</p>
<p>Si igual te despiden sin autorización, el empleador debe pagarte una indemnización de <b>60 días</b> de salario, además de lo que ya te deba por el contrato. Y si por el despido no alcanzaste a disfrutar la licencia, también te paga las semanas que te faltaron. Con un salario de $2.400.000, solo los 60 días serían {m(2400000 / 30 * 60)}.</p>

<h2 id="cambios">Qué cambia si…</h2>
<p><b>…tengo una incapacidad al mismo tiempo?</b> Si una incapacidad por enfermedad general coincide con la licencia, solo se paga la licencia. Si la incapacidad sigue cuando la licencia termina, se reconoce desde ese día.</p>
<p><b>…me suben el sueldo justo antes?</b> Se usa el IBC del día uno, pero la parte de un aumento de más del 40 % sobre el promedio de los 12 meses anteriores no cuenta.</p>
<p><b>…la licencia empieza en enero de 2027?</b> Se liquida con el IBC que tengas ese día. Si ganas el mínimo, tu IBC subirá con el decreto del salario mínimo de 2027, y la licencia saldrá con ese valor. Las 18 semanas no cambian.</p>
<p><b>…adopto un bebé?</b> La madre adoptante tiene la misma licencia, contada desde la entrega oficial del menor. El padre adoptante sin cónyuge o compañera permanente también tiene derecho.</p>
'''

FAQ = [
    ('¿Cuánto es la licencia de maternidad en Colombia en 2026?',
     f'18 semanas (126 días) pagadas al 100 % del IBC. Con el salario mínimo de $1.750.905 son {m(E1["v"])}; con un IBC de $2.400.000, {m(D["v"])}.'),
    ('¿Cuánto dura la licencia de maternidad en meses?',
     'Unos 4,2 meses: 126 días ÷ 30. Con parto múltiple o hijo con discapacidad son 140 días, unos 4,7 meses.'),
    ('¿Cómo calcular la licencia de maternidad?',
     'Divide tu IBC entre 30 y multiplica por los días de licencia (126 normalmente). Si cotizaste menos tiempo que el embarazo, multiplica además por días cotizados ÷ días de gestación.'),
    ('¿Qué porcentaje paga la EPS por licencia de maternidad?',
     'El 100 % del IBC reportado el día en que empieza la licencia. La EPS le paga al aportante (tu empleador o tú, si eres independiente).'),
    ('¿Cuándo empieza la licencia de maternidad en Colombia?',
     'Por regla general una semana antes de la fecha probable de parto. Por razón médica pueden ser dos semanas antes, o ninguna si el médico indica tomar las 18 después del parto.'),
    ('¿Cuánto es la licencia de maternidad para gemelos?',
     f'20 semanas (140 días). Con un IBC de $2.400.000 son {m(E2["v"])}.'),
    ('¿Qué pasa si el bebé es prematuro?',
     'Se suma a las 18 semanas la diferencia entre la edad gestacional al nacer y el nacimiento a término. El médico tratante la certifica.'),
    ('¿Cuánto dura la licencia de paternidad en Colombia en 2026?',
     'La ley fija 2 semanas (14 días) pagadas por la EPS, ampliables hasta 5 según la baja del desempleo estructural. Se disfrutan dentro de los 30 días siguientes al nacimiento.'),
    ('¿Las independientes y contratistas tienen licencia de maternidad?',
     'Sí, si cotizan a salud como independientes. Ellas mismas hacen la solicitud a la EPS. Con IBC de un salario mínimo, dejar de pagar hasta dos períodos no les quita la licencia completa.'),
    ('¿Qué es la licencia de maternidad compartida?',
     'La mamá puede ceder al papá parte de las últimas 6 semanas. Ella toma siempre las primeras 12 semanas después del parto, y se necesita acuerdo firmado y autorización médica.'),
]

SRC = (f'<p class="note">Fuentes oficiales (revisadas el {CHK}): '
       '<a href="https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=167967" rel="nofollow">Ley 2114 de 2021 (art. 236 CST)</a>; '
       '<a href="https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=78833" rel="nofollow">Ley 1822 de 2017 (arts. 236 y 239 CST)</a>; '
       '<a href="https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=191146" rel="nofollow">Decreto 1427 de 2022 (Decreto 780 de 2016, licencias)</a>; '
       '<a href="https://www.funcionpublica.gov.co/eva/gestornormativo/norma_pdf.php?i=210677" rel="nofollow">Función Pública, Concepto 032281 de 2023</a>; '
       '<a href="https://normograma.com/keralty/compilacion/docs/resolucion_dnp_0348_2026.htm" rel="nofollow">DNP, Resolución 0348 de 2026 (desempleo estructural)</a>; '
       '<a href="https://normograma.mintic.gov.co/mintic/compilacion/docs/decreto_0159_2026.htm" rel="nofollow">Decreto 0159 de 2026 (salario mínimo 2026)</a>; '
       '<a href="http://www.secretariasenado.gov.co/senado/basedoc/codigo_sustantivo_trabajo.html" rel="nofollow">Código Sustantivo del Trabajo (Secretaría del Senado)</a>. '
       'Ejemplos calculados con esta calculadora. Cálculo orientativo; confirma tu caso con tu EPS o el Ministerio del Trabajo.</p>')

ART += '<h2 id="faq" style="margin-top:22px">Preguntas frecuentes</h2>' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + SRC

TITLE = 'Licencia de maternidad Colombia 2026: 18 semanas, cuánto pagan'
DESC = 'Calcula tu licencia de maternidad 2026: 18 semanas (126 días) al 100 % del IBC, gemelos, prematuro, pago proporcional y licencia de paternidad de 2 semanas.'

if __name__ == '__main__':
    out = build(P, TITLE, DESC, ART, FAQ, form=form, calc=calc)
    add_top(out, [('Por', 'Hong Life Calculators'), ('Revisado el', CHK), ('Fuentes', 'CST, Ley 2114, Decreto 1427, DNP')],
            [('form', 'Calculadora'), ('cuanto', 'Cuánto dura'), ('pago', 'Cuánto pagan'), ('ejemplos', 'Cinco casos'),
             ('semanas', 'Antes y después del parto'), ('requisitos', 'Requisitos y cobro'), ('paternidad', 'Paternidad y compartida'),
             ('despido', 'Fuero de maternidad'), ('cambios', 'Qué cambia si…'), ('faq', 'Preguntas frecuentes')],
            'En esta página', views=('#ex-table', 'es'))
    print(out)
    for k, v in [('D', D), ('E1', E1), ('E2', E2), ('E3', E3), ('E4', E4), ('E5', E5)]:
        print(k, {a: round(b, 2) for a, b in v.items()})
