"""Argentina – sueldo bruto a neto (diciembre 2026), enriquecida el 12/12/2026.
Ejemplos calculados con la fórmula de la propia calculadora (reimplementada en Python: neto()).

Calculadora corregida (ids b, t, s conservados):
- El tope (base imponible máxima) venía en 0 = sin tope, así que un sueldo de $8.000.000 mostraba 17 % de aportes sobre todo
  el bruto. Ahora el valor por defecto es la base máxima vigente desde el devengado diciembre 2026 ($4.967.183,95,
  Res. ANSES 327/2026) y los tres aportes (SIPA, INSSJP y obra social) se calculan sobre min(bruto, tope).
- Cuota sindical: nuevo campo #sp con el porcentaje (antes fijo 2 %), se aplica sobre el bruto sin tope.
- Resultado: total de aportes, descuento efectivo en %, aviso cuando se aplica el tope, aguinaldo neto con tope del 50 %.
- Patch para otra página: build/patch_arg_sac_tope.py (/arg/calculadora-aguinaldo.html calculaba 17 % sobre todo el SAC,
  sin el tope del 50 % de la base máxima mensual).

Fuentes oficiales, revisadas el 12 de diciembre de 2026:
- Boletín Oficial, Resolución ANSES 327/2026 (publicada 01/12/2026): movilidad 2,17 % (IPC octubre 2026), haber mínimo
  $453.796,70, haber máximo $3.053.622,04, bases imponibles mínima $152.838,61 y máxima $4.967.183,95 desde el período
  devengado diciembre 2026 (art. 3, art. 9 Ley 24.241).
- Ley 24.241 (texto actualizado, argentina.gob.ar/normativa): art. 11 aporte personal 11 %; art. 9 límites mínimo/máximo,
  pluriempleo separado sólo para el límite inferior.
- Ley 19.032 art. 8 inc. d): aporte de activos al INSSJP 3 %.
- Ley 23.660 art. 16 inc. b): aporte del trabajador 3 % + 1,5 % por cada beneficiario adicional a cargo del art. 9 (otros
  ascendientes o descendientes por consanguinidad autorizados).
- ARCA, Libro de Sueldos Digital Guía 18 (bases imponibles) y Guía 31 (topes): bases 1 (SIPA), 4 (obra social/FSR) y
  5 (INSSJP) con tope máximo; contribuciones patronales sin tope. Guía 28 (SAC): tope del SAC = 50 % del tope mensual; SAC
  proporcional con tope proporcional a los días.
- Ley 23.041 art. 1: SAC = 50 % de la mayor remuneración mensual del semestre.
- argentina.gob.ar Trabajo „Salario“: aguinaldo 30 de junio y 18 de diciembre; tabla 11 % jubilación, 3 % PAMI, 3 % obra social.
Dejado afuera (no verificado hoy): escalas y deducciones de Ganancias 4ª categoría 2026 de ARCA (por eso no hay ningún
número de Ganancias), porcentajes de cuota sindical por convenio (el 2 % es sólo un valor de ejemplo editable), aporte
solidario de no afiliados, alícuotas de contribuciones patronales, valor del Fondo Solidario de Redistribución, regla del
tope con dos empleadores, salario mínimo vital y móvil, base máxima de enero 2027.
"""
import sys; sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/arg/sueldo-neto.html'
CHK = '12 de diciembre de 2026'
TOPE = 4967183.95
PISO = 152838.61


def neto(b, t=TOPE, sp=0.0):
    base = min(b, t) if t > 0 else b
    j, p, o = base * .11, base * .03, base * .03
    s = b * sp
    ap = j + p + o
    return dict(b=b, base=base, j=j, p=p, o=o, ap=ap, s=s, net=b - ap - s, ef=(ap + s) / b, sac=(b - ap - s) / 2)


def ars(x, d=0):
    s = f"{x:,.{d}f}".replace(',', 'X').replace('.', ',').replace('X', '.')
    return '$' + s


def pct(x, d=1):
    return f"{x * 100:.{d}f}".replace('.', ',') + ' %'


AMTS = [700000, 1000000, 1500000, 2000000, 2500000, 3000000, 4000000, 5000000, 6000000, 8000000, 10000000]
R = {a: neto(a) for a in AMTS}
R2 = R[2000000]
assert round(R2['net']) == 1660000
R15 = R[1500000]
R8 = R[8000000]
R8sin = neto(8000000, t=0)
MAXAP = TOPE * .17
S2 = neto(2000000, sp=.02)
S2b = neto(2000000, sp=.025)
# aguinaldo: SAC = 50 % del mejor sueldo; tope del SAC = 50 % del tope mensual
def sac_net(best, t=TOPE):
    sac = best / 2
    ap = min(sac, t / 2) * .17
    return sac, ap, sac - ap
SAC2 = sac_net(2000000)
SAC8 = sac_net(8000000)
assert abs(SAC8[2] - R8['net'] / 2) < 0.01
SAC_prop = (2000000 / 2) * 92 / 184  # medio semestre
SACp_ap = min(SAC_prop, TOPE / 2 * 92 / 184) * .17
# familiar adicional en la obra social (+1,5 % sobre la misma base)
FAM = R2['base'] * .015
# suba de sueldo que cruza el tope
UP_A, UP_B = neto(4800000), neto(5300000)

rows = []
for a in AMTS:
    r = R[a]
    rows.append([ars(a), ars(r['j']), ars(r['p']), ars(r['o']), ars(r['ap']), '<b>' + ars(r['net']) + '</b>', pct(r['ef'])])

form = ('<form class="card" id="form" onsubmit="return false"><h2>Tus datos</h2>'
        '<label class="f"><span>Sueldo bruto mensual ($)</span><input id="b" inputmode="decimal" value="2.000.000">'
        '<small>Lo que figura como total remunerativo en tu recibo, antes de descuentos.</small></label>'
        '<label class="f"><span>Base imponible máxima del mes ($)</span><input id="t" inputmode="decimal" value="4.967.183,95">'
        '<small>Diciembre 2026: $4.967.183,95 (Res. ANSES 327/2026). Cambia todos los meses; poné 0 para calcular sin tope.</small></label>'
        '<label class="chk"><input type="checkbox" id="s"> Afiliado a un sindicato</label>'
        '<label class="f"><span>Cuota sindical (% del bruto)</span><input id="sp" inputmode="decimal" value="2">'
        '<small>Depende de tu gremio y convenio; mirá el renglón en tu recibo.</small></label></form>')

calc = r'''function calc(){const b=num('b'),t=num('t'),base=t>0?Math.min(b,t):b,j=base*.11,p=base*.03,o=base*.03,sp=$('sp')?num('sp')/100:.02,s=$('s').checked?b*sp:0,ap=j+p+o,net=b-ap-s,sac=b/2,sap=(t>0?Math.min(sac,t/2):sac)*.17,sn=sac-sap-(s?sac*sp:0);
 if(b<=0)return big('Sueldo neto mensual','—','Ingresá tu sueldo bruto');
 return big('Sueldo neto mensual',mf(net),'descuento '+pc((ap+s)/b)+' · antes de Ganancias')+kv([['Jubilación – SIPA (11%)',mf(-j),'neg'],['PAMI – Ley 19.032 (3%)',mf(-p),'neg'],['Obra social (3%)',mf(-o),'neg']].concat(s?[['Cuota sindical',mf(-s),'neg']]:[]).concat([['Total aportes de ley',mf(ap)],['Sueldo neto',mf(net),'t'],['Aguinaldo (SAC) neto, mismo sueldo todo el semestre',mf(sn)]]))+(t>0&&b>t?'<p class="note">Tu bruto supera la base máxima: los aportes se calculan sobre '+mf(t)+' y no suben más.</p>':'')+'<p class="note">No incluye la retención del impuesto a las Ganancias.</p>'}'''

FAQ = [
    ("¿Cuánto me queda de $2.000.000 brutos en diciembre de 2026?",
     f"<b>{ars(R2['net'])}</b>. Se descuentan {ars(R2['ap'])} de aportes: {ars(R2['j'])} de jubilación, {ars(R2['p'])} de PAMI y {ars(R2['o'])} de obra social. Si estás afiliado a un sindicato con cuota del 2 %, quedan {ars(S2['net'])}. Ganancias, si te corresponde, se resta aparte."),
    ("¿Qué porcentaje se descuenta del sueldo bruto en Argentina?",
     "Un 17 % en aportes de ley para un empleado en relación de dependencia: 11 % para la jubilación (SIPA), 3 % para el PAMI y 3 % para la obra social. Encima puede haber cuota sindical, un 1,5 % extra por familiar adicional en la obra social y la retención de Ganancias."),
    ("¿Cuál es el tope de aportes en diciembre de 2026?",
     f"La base imponible máxima es {ars(TOPE, 2)} desde el período devengado diciembre 2026 (Resolución ANSES 327/2026). Por encima de ese bruto los aportes no suben: el máximo que te pueden descontar por los tres aportes es {ars(MAXAP, 2)} por mes."),
    ("¿Y la base imponible mínima?",
     f"{ars(PISO, 2)} en diciembre de 2026. Es el piso legal sobre el que se calculan los aportes. Con un sueldo de jornada completa no la vas a tocar: no llega ni a la mitad del haber mínimo jubilatorio del mismo mes ({ars(453796.70, 2)})."),
    ("¿Los aportes se descuentan también del aguinaldo?",
     f"Sí, el aguinaldo tiene los mismos 17 %. Pero el tope del SAC es la mitad de la base máxima mensual, o sea {ars(TOPE / 2, 2)}. Con un mejor sueldo de $2.000.000, el medio aguinaldo de diciembre es $1.000.000 bruto y {ars(SAC2[2])} neto."),
    ("¿Por qué la calculadora no descuenta Ganancias?",
     "Porque la retención depende de tus deducciones personales (cónyuge, hijos, alquiler, prepaga, intereses de hipoteca, entre otras) y de las escalas que ARCA actualiza durante el año. Con datos incompletos el número saldría mal. Tu empleador la calcula con lo que cargás en SiRADIG."),
    ("¿El tope cambia todos los meses?",
     "Sí. ANSES lo fija en la misma resolución mensual de movilidad que sube las jubilaciones. Para diciembre de 2026 la movilidad fue de 2,17 %, la inflación de octubre medida por el INDEC. Revisá el valor nuevo a principios de cada mes."),
    ("¿Los descuentos son sobre los conceptos no remunerativos?",
     "Esta calculadora toma un único bruto con aportes. Las sumas no remunerativas de algunos convenios no llevan jubilación, pero según el acuerdo pueden llevar aporte a la obra social. Si tu recibo tiene esos renglones, calculá sólo con el total remunerativo y sumá lo otro a mano."),
    ("¿Quién paga el 17 %, yo o mi empleador?",
     "Sale de tu sueldo, pero lo retiene y deposita tu empleador. Además el empleador paga contribuciones propias sobre tu remuneración, que no aparecen como descuento en tu recibo. Podés verificar que tus aportes se depositen en Mi ANSES o en ARCA con clave fiscal."),
]

summary = (f'<p><b>En corto:</b> en diciembre de 2026 a un empleado en relación de dependencia le descuentan el <b>17 %</b> del bruto: '
           f'11 % de jubilación, 3 % de PAMI (Ley 19.032) y 3 % de obra social. De $2.000.000 brutos te quedan <b>{ars(R2["net"])}</b>, antes de Ganancias. '
           f'Los aportes tienen tope: se calculan como mucho sobre {ars(TOPE, 2)}, así que nadie aporta más de {ars(MAXAP)} por mes por estos tres conceptos.</p>')

art = summary + f'''
<h2 id="tabla">Sueldo neto para los brutos más comunes</h2>
<p>Los números salen de la calculadora de arriba con la base máxima de diciembre de 2026, sin sindicato y sin Ganancias. Mirá la última columna: hasta {ars(TOPE)} el descuento es siempre 17 %. Después baja, porque los aportes quedan fijos.</p>
<div id="ex-table">{table(['Bruto mensual', 'Jubilación 11 %', 'PAMI 3 %', 'Obra social 3 %', 'Total aportes', 'Neto', 'Descuento'], rows)}</div>
<p>Si te ofrecen un trabajo con un sueldo en bruto, la cuenta rápida es multiplicar por 0,83. Sirve mientras tu bruto no pase el tope. Para sueldos gerenciales que lo pasan ya no sirve, y ahí lo que más pesa en el recibo suele ser Ganancias, no los aportes.</p>

<h2 id="como">Cómo se calcula, renglón por renglón</h2>
<p>Tomemos un bruto de $1.500.000. Es el número que figura en tu recibo como total de haberes remunerativos: básico de convenio, antigüedad, presentismo y horas extra, si las hubo.</p>
<ol>
<li>Jubilación: 11 % de $1.500.000 = <b>{ars(R15['j'])}</b>. Va al SIPA, el sistema de jubilaciones que administra ANSES.</li>
<li>Ley 19.032: 3 % = {ars(R15['p'])}. Es el aporte al INSSJP, el instituto que todos conocemos como PAMI. Lo pagás hoy para la cobertura de salud de los jubilados, y es la que vas a tener vos cuando te jubiles.</li>
<li>Obra social: 3 % = {ars(R15['o'])}. Va a tu obra social sindical o a la que elegiste. Una parte se desvía a un fondo solidario que reparte la Superintendencia de Servicios de Salud.</li>
<li>Neto: $1.500.000 − {ars(R15['ap'])} = <b>{ars(R15['net'])}</b>.</li>
</ol>
<p>Fijate que los tres aportes se calculan sobre la misma base. Por eso en el recibo casi siempre ves el mismo número repetido en PAMI y obra social.</p>

<h2 id="tope">El tope: base imponible máxima de diciembre 2026</h2>
<p>La ley de jubilaciones (Ley 24.241, art. 9) pone un techo a la base sobre la que se calculan los aportes del trabajador. Se llama base imponible máxima y ANSES la actualiza todos los meses junto con la movilidad. Según ARCA, el techo vale para los tres aportes: jubilación, PAMI y obra social. Las contribuciones que paga el empleador no tienen tope.</p>
{table(['Valor (Res. ANSES 327/2026)', 'Diciembre 2026'], [
    ['Base imponible máxima', ars(TOPE, 2)],
    ['Base imponible mínima', ars(PISO, 2)],
    ['Aporte máximo por mes (17 % del tope)', ars(MAXAP, 2)],
    ['Tope para el medio aguinaldo (50 %)', ars(TOPE / 2, 2)],
    ['Movilidad aplicada (IPC de octubre)', '2,17 %'],
])}
<p>Un ejemplo de por qué importa. Con un bruto de $8.000.000 y sin tope, el 17 % serían {ars(R8sin['ap'])}. Con el tope, el descuento es {ars(R8['ap'])} y el neto sube a {ars(R8['net'])}. Son {ars(R8sin['ap'] - R8['ap'])} de diferencia por mes. La versión anterior de esta calculadora traía el tope en cero y no lo aplicaba; ya está corregido con el valor de diciembre.</p>
<p>¿Qué pasa con un aumento que te deja justo arriba del tope? Si pasás de $4.800.000 a $5.300.000, el bruto sube $500.000 y el neto sube {ars(UP_B['net'] - UP_A['net'])}. De los primeros {ars(TOPE - 4800000)} del aumento se descuenta el 17 %; del resto, nada. Un aumento nunca te hace cobrar menos por los aportes.</p>
<p>La base mínima ({ars(PISO, 2)}) es lo contrario: un piso para el cálculo. En la práctica sólo aparece con jornadas muy cortas. La calculadora no la aplica.</p>

<h2 id="aguinaldo">El aguinaldo de diciembre</h2>
<p>El sueldo anual complementario se paga en dos cuotas: hasta el 30 de junio y hasta el 18 de diciembre. Cada cuota es el 50 % del mejor sueldo mensual del semestre (Ley 23.041). Lleva los mismos aportes del 17 %, pero con su propio tope: la mitad de la base máxima mensual.</p>
<ul>
<li>Mejor sueldo $2.000.000: aguinaldo bruto $1.000.000, aportes {ars(SAC2[1])}, neto <b>{ars(SAC2[2])}</b>.</li>
<li>Mejor sueldo $8.000.000: aguinaldo bruto $4.000.000, pero los aportes se calculan sobre {ars(TOPE / 2, 2)}: {ars(SAC8[1])}. Neto {ars(SAC8[2])}.</li>
<li>Si entraste a mitad del semestre (92 de 184 días) con $2.000.000, cobrás un aguinaldo proporcional de {ars(SAC_prop)} y te descuentan {ars(SACp_ap)}.</li>
</ul>
<p>Para el aguinaldo con días trabajados y semestre podés usar la <a href="/arg/calculadora-aguinaldo.html">calculadora de aguinaldo</a>. Un detalle que confunde: en diciembre la retención de Ganancias puede ser más alta, porque el aguinaldo se suma a lo que cobraste en el año.</p>

<h2 id="otros">Otros descuentos que podés ver en el recibo</h2>
<h3>Cuota sindical</h3>
<p>Si estás afiliado, el gremio cobra un porcentaje del bruto, sin tope. No hay un número único para todo el país: lo fija cada sindicato. La calculadora trae 2 % como ejemplo y lo podés cambiar. Con $2.000.000, un 2 % son {ars(S2['s'])} y un 2,5 % son {ars(S2b['s'])}.</p>
<h3>Familiares adicionales en la obra social</h3>
<p>Tu cónyuge y tus hijos entran en la obra social sin costo extra. Si sumás a otro familiar a cargo, por ejemplo uno de tus padres, la Ley 23.660 fija un aporte adicional del 1,5 % por persona. Con $2.000.000 son {ars(FAM)} más por mes. No está en la calculadora porque pocos lo usan.</p>
<h3>Ganancias</h3>
<p>El impuesto a las Ganancias de cuarta categoría lo retiene tu empleador sólo si tu sueldo pasa el mínimo no imponible después de tus deducciones. Esas deducciones las cargás en SiRADIG, en la web de ARCA: cónyuge, hijos, alquiler, prepaga y otras. No pusimos escalas ni montos en esta página porque no pudimos confirmar hoy las tablas vigentes de ARCA, y un número viejo es peor que ninguno. Si tu bruto está bastante arriba del tope, contá con que va a haber retención.</p>

<h2 id="casos">Qué cambia si…</h2>
<h3>…tenés dos empleos</h3>
<p>Cada empleador descuenta aportes sobre lo que te paga. Para la base mínima la ley mira cada sueldo por separado. Cómo se reparte el tope máximo entre dos empleadores depende de reglas de ARCA que esta calculadora no cubre: calculá cada sueldo por separado y preguntá en Recursos Humanos si entre los dos pasás el tope.</p>
<h3>…trabajás part-time</h3>
<p>Los porcentajes son los mismos: 11 %, 3 % y 3 % sobre lo que cobrás. Con un bruto de $700.000 te quedan {ars(R[700000]['net'])}.</p>
<h3>…sos monotributista o autónomo</h3>
<p>Esta página no es para vos. En el monotributo pagás una cuota fija por categoría que incluye jubilación y obra social, y no hay sueldo bruto ni neto.</p>
<h3>…tu recibo no coincide con la calculadora</h3>
<p>Lo más común: sumas no remunerativas, cuota sindical, un adicional por familiar en la obra social o Ganancias. También puede ser un mes con vacaciones, porque el plus vacacional y el adelanto tienen su propia forma de liquidarse. Si después de restar todo te sigue faltando plata, pedí la explicación por escrito y revisá en Mi ANSES que tus aportes figuren depositados.</p>

<h2 id="faq" style="margin-top:22px">Preguntas frecuentes</h2>
''' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + f'''
<p class="note">Fuentes (revisadas el {CHK}): <a href="https://www.boletinoficial.gob.ar/detalleAviso/primera/351086/20261201" rel="nofollow">Boletín Oficial – Resolución ANSES 327/2026 (movilidad y bases imponibles de diciembre 2026)</a>; <a href="https://www.argentina.gob.ar/normativa/nacional/639/actualizacion" rel="nofollow">Ley 24.241, arts. 9 y 11</a>; <a href="https://www.argentina.gob.ar/normativa/nacional/ley-19032-16081/actualizacion" rel="nofollow">Ley 19.032, art. 8</a>; <a href="https://www.argentina.gob.ar/normativa/nacional/ley-23660-1988-62/texto" rel="nofollow">Ley 23.660, arts. 9 y 16</a>; <a href="https://www.argentina.gob.ar/normativa/nacional/ley-23041-28165/texto" rel="nofollow">Ley 23.041 (aguinaldo)</a>; <a href="https://www.afip.gob.ar/LibrodeSueldosDigital/documentos/nuevos/G31-Topes-LSD.pdf" rel="nofollow">ARCA – Libro de Sueldos Digital, Guía 31: topes</a>; <a href="https://www.arca.gob.ar/LibrodeSueldosDigital/documentos/nuevos/G28-Sac.pdf" rel="nofollow">ARCA – Guía 28: SAC</a>; <a href="https://www.argentina.gob.ar/trabajo/buscastrabajo/conocetusderechos/salario" rel="nofollow">argentina.gob.ar – Trabajo: salario y aguinaldo</a>. Los ejemplos están calculados con la fórmula de esta calculadora. Es una estimación; lo que vale es tu recibo de sueldo.</p>'''

out = build(P, 'Sueldo bruto a neto Argentina diciembre 2026 – aportes y tope',
            'Calculá tu sueldo neto en Argentina: 11 % jubilación, 3 % PAMI y 3 % obra social, con la base máxima de diciembre 2026 ($4.967.183,95). Ejemplos y aguinaldo.',
            art, FAQ, form=form, calc=calc)
add_top(out, [('Por', 'Equipo de Calculadoras Hong Life'), ('Revisado', CHK), ('Fuentes', 'ANSES, ARCA, Boletín Oficial, leyes nacionales')],
        [('form', 'Calculadora'), ('tabla', 'Neto para sueldos comunes'), ('como', 'Cómo se calcula'),
         ('tope', 'Base imponible máxima 2026'), ('aguinaldo', 'Aguinaldo de diciembre'), ('otros', 'Otros descuentos'),
         ('casos', 'Qué cambia si…'), ('faq', 'Preguntas frecuentes')],
        'En esta página', views=('#ex-table', 'es'))
print(out)
for a in AMTS: print(a, round(R[a]['net'], 2), round(R[a]['ap'], 2), pct(R[a]['ef']))
print('MAXAP', MAXAP, 'SAC2', SAC2, 'SAC8', SAC8, 'prop', SAC_prop, SACp_ap, 'UP', UP_B['net'] - UP_A['net'], 'FAM', FAM)
