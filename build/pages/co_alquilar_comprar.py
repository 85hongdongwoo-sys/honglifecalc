"""Colombia: ¿arrendar o comprar vivienda? (2026-12-08). Fórmula = la de la propia página (cartera del arrendatario vs.
patrimonio del comprador, capitalización mensual), con estos cambios:
- tasa del crédito leída como E.A. (efectiva anual), igual que build/patch_co_ea.py: i = (1+E.A.)^(1/12) − 1;
- nuevo campo 'term' (plazo del crédito en años; antes fijo en 25) y 'rg' (alza anual del arriendo, antes igual a la valorización);
- la cuota se detiene al terminar el plazo (igual que build/patch_rvb_term.py); años y cuota inicial acotados (sin negativos);
- textos colombianos: cuota inicial, arriendo, predial/administración (antes 'entrada', 'IBI, comunidad', de España).
Cifras verificadas el 8 de diciembre de 2026: BanRep (tasa de política 12,25 % desde el 3 nov 2026), DANE (IPC dic 2025 5,10 %,
oct 2026 6,30 %, arriendo efectivo), Ley 820 de 2003 arts. 18 y 20 (vía concepto MinVivienda), Ley 546 de 1999 art. 17,
Decreto 1077 de 2015 art. 2.1.11.1 modificado por Decreto 0583 de 2025 (70 % / 80 % VIS, primera cuota ≤ 40 % de ingresos)."""
import sys, json, re; sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
P = '/co/calculadora-alquilar-o-comprar.html'
CHK = '8 de diciembre de 2026'


def rvb(pr, dp, mr, rent, yrs, app, own, inv, term, rg):
    L = pr * (1 - dp / 100); i = (1 + mr / 100) ** (1 / 12) - 1; n = term * 12
    pay = 0 if L <= 0 else (L * i / (1 - (1 + i) ** -n) if i else L / n)
    bal = L; port = pr * dp / 100; home = pr; ri = (1 + inv / 100) ** (1 / 12) - 1; ag = (1 + app / 100) ** (1 / 12)
    for k in range(round(yrs * 12)):
        pk = pay if k < n else 0
        bal = bal * (1 + i) - pay if k < n else 0
        o = home * own / 1200; port = port * (1 + ri) + (pk + o - rent); home *= ag
        if k % 12 == 11: rent *= 1 + rg / 100
    return home - max(0, bal), port, pay


def cuota(L, mr, term):
    i = (1 + mr / 100) ** (1 / 12) - 1; n = term * 12
    return L * i / (1 - (1 + i) ** -n)


def g(x): return '$' + f'{x:,.0f}'.replace(',', '.')


B = dict(pr=1.6e9, dp=30, mr=12, rent=7e6, yrs=10, app=3, own=1.5, inv=6, term=20, rg=5.1)


def run(**k):
    a = dict(B); a.update(k); return rvb(**a)


form = '''<form class="card" id="form" onsubmit="return false"><h2>Tus datos</h2><label class="f"><span>Precio de la vivienda ($)</span><input id="pr" inputmode="decimal" value="1.600.000.000"></label><label class="f"><span>Cuota inicial (%)</span><input id="dp" inputmode="decimal" value="30"></label><label class="f"><span>Tasa del crédito hipotecario E.A. (%)</span><input id="mr" inputmode="decimal" value="12"></label><label class="f"><span>Plazo del crédito (años)</span><input id="term" inputmode="decimal" value="20"></label><label class="f"><span>Arriendo mensual de una vivienda parecida ($)</span><input id="rent" inputmode="decimal" value="7.000.000"></label><label class="f"><span>Años que piensas vivir ahí</span><input id="yrs" inputmode="decimal" value="10"></label><label class="f"><span>Valorización de la vivienda (% anual)</span><input id="app" inputmode="decimal" value="3"></label><label class="f"><span>Alza anual del arriendo (%)</span><input id="rg" inputmode="decimal" value="5,1"></label><label class="f"><span>Predial, administración, seguros y mantenimiento (% anual del valor)</span><input id="own" inputmode="decimal" value="1,5"></label><label class="f"><span>Rentabilidad si arriendas e inviertes (% anual)</span><input id="inv" inputmode="decimal" value="6"></label></form>'''

calc = '''function calc(){const pr=Math.max(0,num('pr')),dp=Math.min(100,Math.max(0,num('dp'))),L=pr*(1-dp/100),i=Math.pow(1+num('mr')/100,1/12)-1,T=Math.max(1,Math.round(num('term')||20)),n=T*12,pay=L<=0?0:(i?L*i/(1-Math.pow(1+i,-n)):L/n),Y=Math.max(0,num('yrs')),M=Math.round(Y*12);
 let bal=L,port=pr*dp/100,rent=Math.max(0,num('rent')),home=pr;const ri=Math.pow(1+num('inv')/100,1/12)-1,ag=Math.pow(1+num('app')/100,1/12),rg=num('rg')/100,r0=rent,own0=pr*num('own')/1200;
 for(let k=0;k<M;k++){const pk=k<n?pay:0;bal=k<n?bal*(1+i)-pay:0;const own=home*num('own')/1200;port=port*(1+ri)+(pk+own-rent);home*=ag;if(k%12===11)rent*=1+rg}
 const buy=home-Math.max(0,bal),w=buy>=port,nt=[];
 if(dp<30)nt.push('Por norma, el crédito de vivienda no VIS financia hasta el 70 % del valor (80 % en VIS): con '+dp+' % de cuota inicial quizá necesites otra fuente.');
 if(pr>0&&r0>pr*.01)nt.push('Ese arriendo supera el 1 % mensual del valor del inmueble, el tope del artículo 18 de la Ley 820 de 2003.');
 return big(w?'Comprar sale mejor por':'Arrendar sale mejor por',mf(Math.abs(buy-port)),'tras '+nn(Y)+' años')+kv([['Patrimonio si compras (vivienda − deuda)',mf(buy),w?'pos':''],['Inversiones si arriendas',mf(port),w?'':'pos'],['Cuota mensual del crédito ('+T+' años)',mf(pay)],['Costo de ser dueño el primer mes (cuota + gastos)',mf(pay+own0)],['Arriendo el primer mes',mf(r0)],['Saldo del crédito al final',mf(Math.max(0,bal)),'t']])+nt.map(x=>'<p class="note">'+x+'</p>').join('')+'<p class="note">No incluye gastos de escrituración, registro ni comisión de venta.</p>'}'''

b0, p0, pay0 = run()
cases = [('Valores de arriba: 10 años', {}), ('Te quedas solo 5 años', dict(yrs=5)), ('Te quedas 20 años', dict(yrs=20)),
         ('Te quedas 30 años', dict(yrs=30)), ('Arriendo de $5.000.000', dict(rent=5e6)), ('Crédito al 14 % E.A.', dict(mr=14)),
         ('La inversión rinde 9 % al año', dict(inv=9)), ('La vivienda se valoriza 6 % al año', dict(app=6)),
         ('Cuota inicial del 50 %', dict(dp=50))]
ex = []
R = {}
for lab, k in cases:
    b, p, pay = run(**k); d = b - p; R[lab] = (b, p, pay, d)
    ex.append([lab, g(pay), g(b), g(p), ('Comprar por ' if d >= 0 else 'Arrendar por ') + g(abs(d))])
EXT = table(['Caso', 'Cuota mensual', 'Patrimonio si compras', 'Inversiones si arriendas', 'Sale mejor'], ex)
d5 = R['Te quedas solo 5 años'][3]; d20 = R['Te quedas 20 años'][3]; d30 = R['Te quedas 30 años'][3]
d6 = R['La vivienda se valoriza 6 % al año'][3]; d14 = R['Crédito al 14 % E.A.'][3]; dr5 = R['Arriendo de $5.000.000'][3]

# cuotas por monto del crédito (12 % E.A.) y el ingreso familiar mínimo para que la primera cuota no pase del 40 %
CU = []
for L in (100e6, 200e6, 350e6, 500e6, 800e6, 1120e6):
    c15, c20, c30 = cuota(L, 12, 15), cuota(L, 12, 20), cuota(L, 12, 30)
    CU.append([g(L), g(c15), g(c20), g(c30), g(c20 / 0.4)])
CUT = table(['Crédito', '15 años', '20 años', '30 años', 'Ingreso familiar mínimo (20 años, cuota ≤ 40 %)'], CU)
mth = ((1.12) ** (1 / 12) - 1) * 100

# reajuste del arriendo con el IPC 2025 (5,10 %) y tope del 1 %
RJ = table(['Canon actual', 'Alza máxima en 2026 (IPC 2025: 5,10 %)', 'Nuevo canon máximo'],
           [[g(c), g(c * .051), g(c * 1.051)] for c in (1200000, 2000000, 3500000, 7000000)])

art = f'''<h2 id="corto">La respuesta corta</h2>
<p>Con los valores que trae la calculadora (vivienda de {g(1.6e9)}, 30 % de cuota inicial, crédito al 12 % E.A. a 20 años y un arriendo de {g(7e6)}), quien arrienda e invierte la diferencia termina <b>{g(abs(R['Valores de arriba: 10 años'][3]))}</b> por delante después de 10 años. Pero si se queda 30 años en la misma casa, la balanza se voltea y comprar gana por {g(d30)}.</p>
<p>Esa es casi siempre la historia: el tiempo que piensas quedarte, la tasa del banco y lo que te cobran de arriendo pesan más que cualquier otra cosa. Por eso vale la pena mover los números con calma antes de firmar una promesa de compraventa.</p>

<h2 id="como">Qué compara exactamente</h2>
<p>La calculadora pone a dos personas a vivir en la misma vivienda durante los mismos años. Una compra; la otra arrienda.</p>
<p>La que compra paga la cuota inicial, la cuota mensual del crédito y los gastos de ser dueño: impuesto predial, cuota de administración si es propiedad horizontal, seguros y arreglos. Esos gastos se meten como un porcentaje anual del valor de la casa (1,5 % por defecto). Al final le queda la casa, valorizada, menos lo que todavía deba al banco.</p>
<p>La que arrienda no gasta la cuota inicial: la invierte. Y cada mes invierte también la diferencia entre lo que le costaría ser dueña (cuota + gastos) y el canon que paga. Si el arriendo es más caro que ser dueño, saca plata de esa inversión. Al final se comparan los dos patrimonios.</p>
<p>Es un juego limpio solo si la persona que arrienda de verdad ahorra la diferencia todos los meses. Si esa plata se va en otras cosas, el resultado del arrendatario se queda en el papel.</p>

<h2 id="tasa">La tasa E.A. y cómo se vuelve mensual</h2>
<p>En Colombia los bancos anuncian la tasa del crédito de vivienda como efectiva anual (E.A.). La calculadora la convierte a tasa mensual con la fórmula (1 + E.A.)<sup>1/12</sup> − 1. Un 12 % E.A. equivale a {mth:.3f} % mensual, no a 1 % (12 ÷ 12), que es el error más común en las hojas de cálculo caseras.</p>
<p>Con esa tasa, un crédito de {g(1.12e9)} a 20 años da una cuota de <b>{g(pay0)}</b> al mes, sin seguros. Los seguros de vida e incendio y terremoto que exige el banco van aparte y se suman a la cuota real.</p>
<p>Como referencia, el Banco de la República tiene su tasa de política monetaria en <b>12,25 %</b> desde el 3 de noviembre de 2026; la próxima decisión está prevista para el 18 de diciembre. Los créditos hipotecarios no siguen esa tasa uno a uno, así que usa la tasa E.A. de tu simulación o carta de aprobación.</p>

<h2 id="ej">Ejemplos con distintos supuestos</h2>
<p>Todos parten de los valores de arriba y cambian una sola cosa. Calculado con la fórmula de esta página.</p>
<div id="examples">{EXT}</div>
<p>Tres cosas saltan a la vista. Primero, a 5 años el arriendo gana por {g(abs(d5))}, y eso antes de contar los gastos de escrituración, que hacen todavía peor una compra corta. Segundo, a 20 años el arriendo aún va adelante por {g(abs(d20))}, pero a 30 años, cuando el crédito ya está pagado y el dueño solo paga predial y administración, comprar gana. Tercero, la valorización manda: si la vivienda sube 6 % al año en vez de 3 %, comprar queda {g(abs(d6))} por delante a los 10 años.</p>
<p>Al revés, una tasa de 14 % E.A. amplía la ventaja del arriendo a {g(abs(d14))}, y un arriendo más barato ({g(5e6)}) la lleva a {g(abs(dr5))}.</p>

<h2 id="cuotas">Cuánto pagarías de cuota y cuánto debes ganar</h2>
<p>Esta tabla usa 12 % E.A. La última columna es el ingreso familiar mínimo para un crédito a 20 años, porque la primera cuota no puede pasar del 40 % de los ingresos familiares (antes era 30 %; lo cambió el Decreto 0583 de 2025).</p>
{CUT}
<p>Alargar el plazo baja la cuota, pero encarece el total. Pasar de 20 a 30 años en un crédito de {g(500e6)} baja la cuota de {g(cuota(500e6, 12, 20))} a {g(cuota(500e6, 12, 30))}, unos {g(cuota(500e6, 12, 20) - cuota(500e6, 12, 30))} menos al mes, a cambio de pagar diez años más de intereses.</p>

<h2 id="reglas">Reglas que cambian la cuenta en Colombia</h2>
<h3>Cuánto presta el banco</h3>
<p>Para vivienda que no es de interés social, el crédito puede financiar hasta el <b>70 %</b> del valor del inmueble; para vivienda de interés social (VIS), hasta el 80 %. Por eso la calculadora trae 30 % de cuota inicial. Si pones menos, te avisa.</p>
<p>La Ley 546 de 1999 fija además un plazo mínimo de 5 años y permite prepagar el crédito, total o parcialmente, en cualquier momento y sin penalidad. Abonar a capital cuando te llegue una prima o una cesantía es de las decisiones más rentables que hay con una tasa de dos dígitos.</p>
<h3>Cuánto puede subir el arriendo</h3>
<p>El artículo 20 de la Ley 820 de 2003 permite reajustar el canon cada 12 meses, y el alza no puede superar el 100 % del IPC del año calendario anterior. El IPC de 2025 cerró en <b>5,10 %</b> según el DANE, así que ese es el tope para los reajustes de 2026. Por eso el campo de alza del arriendo trae 5,1 %.</p>
{RJ}
<p>Hay otro tope que pocos conocen: el artículo 18 de la misma ley dice que el canon mensual no puede pasar del 1 % del valor comercial del inmueble, y ese valor no puede estimarse en más de dos veces el avalúo catastral. Una casa de {g(300e6)} no puede arrendarse legalmente por más de {g(3e6)} al mes.</p>
<h3>Cuánto sube la vida</h3>
<p>La inflación anual a octubre de 2026 fue de 6,30 % (DANE). Dentro de ella, el arriendo efectivo, que es lo que pagan los hogares que arriendan, subió 5,12 % en el último año. Si en tu ciudad los arriendos nuevos suben más rápido que eso, súbele al campo de alza del arriendo.</p>

<h2 id="gastos">Lo que la calculadora no cobra</h2>
<p>Comprar en Colombia tiene gastos que se pagan una sola vez y que no están en el resultado: los derechos notariales de la escritura, el impuesto de registro (la llamada beneficencia, que es departamental) y los derechos de registro en la oficina de instrumentos públicos, además del estudio de títulos y el avalúo que pide el banco. Al vender, el vendedor paga retención en la fuente y muchas veces la comisión de la inmobiliaria.</p>
<p>La forma honesta de usarlos: suma esos gastos a la columna de comprar en tu cabeza, o réstalos de la ventaja que te dé la calculadora. En estancias cortas, de 2 a 5 años, suelen ser la diferencia entre una buena y una mala compra.</p>
<p>Tampoco entran los subsidios. Si tienes acceso a un subsidio de vivienda de tu caja de compensación o de un programa del Gobierno para VIS, tu cuota inicial real es menor; pon el precio menos el subsidio en el campo de precio.</p>

<h2 id="cuando">Cuándo suele convenir cada opción</h2>
<p>Arrendar suele salir mejor si piensas mudarte en pocos años, si el arriendo de una vivienda igual es bajo comparado con su precio (en el ejemplo, {g(7e6)} sobre {g(1.6e9)} es 0,44 % al mes), si la tasa del crédito está alta y si de verdad vas a invertir lo que te ahorras.</p>
<p>Comprar suele ganar si te vas a quedar mucho tiempo, si consigues buena tasa o tienes una cuota inicial grande, y si la zona se valoriza. También pesa lo que no sale en la cuenta: no tener que negociar el reajuste cada año, poder remodelar, la tranquilidad de una vivienda propia. Eso vale, y solo tú sabes cuánto.</p>
<p>Un consejo práctico: antes de decidir, prueba la calculadora con una valorización más baja y una tasa un punto más alta que la de tu simulación. Si comprar todavía gana, la decisión aguanta un escenario malo.</p>
'''

FAQ = [
    ('¿Es mejor arrendar o comprar vivienda en Colombia?', f'Depende sobre todo de cuántos años te quedes. Con una vivienda de {g(1.6e9)}, 30 % de cuota inicial, crédito al 12 % E.A. a 20 años y arriendo de {g(7e6)}, arrendar e invertir gana por {g(abs(R["Valores de arriba: 10 años"][3]))} a 10 años, pero comprar gana por {g(d30)} a 30 años.'),
    ('¿Cuánto es la cuota de un crédito hipotecario de 200 millones?', f'A 12 % E.A. son unos {g(cuota(200e6, 12, 20))} al mes a 20 años y {g(cuota(200e6, 12, 15))} a 15 años, sin seguros. Los seguros obligatorios se suman a esa cuota.'),
    ('¿Cuánto debo ganar para un crédito de vivienda?', f'La primera cuota no puede superar el 40 % de los ingresos familiares (Decreto 0583 de 2025). Para un crédito de {g(200e6)} a 20 años al 12 % E.A. necesitas ingresos familiares de al menos {g(cuota(200e6, 12, 20) / 0.4)}.'),
    ('¿Cuánta cuota inicial necesito?', 'El banco puede financiar hasta el 70 % del valor en vivienda no VIS y hasta el 80 % en VIS. Necesitas al menos 30 % o 20 % de cuota inicial, más los gastos de escrituración y registro.'),
    ('¿Cuánto puede subir el arriendo en 2026?', 'Hasta el IPC del año anterior. El IPC de 2025 fue 5,10 % (DANE), así que un canon de $2.000.000 puede subir como máximo a $2.102.000, y solo después de 12 meses al mismo precio.'),
    ('¿Hay un límite al valor del arriendo?', 'Sí. El canon mensual no puede pasar del 1 % del valor comercial del inmueble, y ese valor no puede estimarse en más del doble del avalúo catastral (Ley 820 de 2003, art. 18).'),
    ('¿Por qué la tasa se pone en E.A.?', f'Porque así la anuncian los bancos en Colombia. La calculadora la pasa a mensual con (1 + E.A.)^(1/12) − 1: 12 % E.A. es {mth:.3f} % al mes, no 1 %.'),
    ('¿Puedo abonar a capital sin penalidad?', 'Sí. La Ley 546 de 1999 permite prepagar los créditos de vivienda, total o parcialmente, en cualquier momento sin penalidad. Al abonar puedes pedir que baje la cuota o el plazo.'),
    ('¿Qué pasa cuando termino de pagar el crédito?', 'La cuota desaparece y solo quedan predial, administración, seguros y mantenimiento. Por eso, en estancias de más de 20 o 25 años, comprar suele terminar ganando en esta calculadora.'),
    ('¿La calculadora incluye notaría y registro?', 'No. Los derechos notariales, el impuesto de registro (beneficencia) y los derechos de registro, igual que la comisión de venta, se pagan aparte. Réstalos de la ventaja de comprar.'),
]

art += '<h2 id="faq" style="margin-top:22px">Preguntas frecuentes</h2>' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + f'''
<p class="note">Fuentes (consultadas el {CHK}): <a href="https://www.banrep.gov.co/es/noticias/junta-directiva/junta-directiva-octubre-2026" rel="nofollow">Banco de la República – decisión de octubre de 2026</a>; <a href="https://www.banrep.gov.co/es/noticias/calendario-actividades-junta-directiva/reunion-diciembre-2026" rel="nofollow">BanRep – reunión de diciembre de 2026</a>; <a href="https://www.dane.gov.co/files/operaciones/IPC/dic2025/bol-IPC-dic2025.pdf" rel="nofollow">DANE – IPC diciembre 2025</a>; <a href="https://www.dane.gov.co/files/operaciones/IPC/oct2026/bol-IPC-oct2026.pdf" rel="nofollow">DANE – IPC octubre 2026</a>; <a href="https://www.minvivienda.gov.co/sites/default/files/conceptos_juridicos/Concepto%20119493%20del%2023%20de%20octubre%20de%202009.%20Aumento%20can%C3%B3n%20de%20arrendamiento.pdf" rel="nofollow">MinVivienda – Ley 820 de 2003, arts. 18 y 20</a>; <a href="https://normograma.dian.gov.co/dian/compilacion/docs/ley_0546_1999.htm" rel="nofollow">Ley 546 de 1999, art. 17</a>; <a href="https://sidn.ramajudicial.gov.co/SIDN/NORMATIVA/TEXTOS_COMPLETOS/5_DECRETOS/DECRETOS%202025/DECRETO%200583%20DE%202025.PDF" rel="nofollow">Decreto 0583 de 2025</a>. Ejemplos calculados con la fórmula de esta calculadora. Información general, no es asesoría financiera.</p>'''

TITLE = '¿Arrendar o comprar vivienda? Calculadora Colombia 2026 (tasa E.A.)'
DESC = 'Compara arrendar e invertir con comprar a crédito: tasa E.A., plazo, alza del arriendo por IPC (5,10 % en 2026), cuota inicial del 30 % y ejemplos.'
SUM = f'<b>Respuesta rápida:</b> con una vivienda de {g(1.6e9)}, 30 % de cuota inicial, crédito al 12 % E.A. a 20 años y arriendo de {g(7e6)}, arrendar e invertir la diferencia sale mejor a 10 años; comprar gana si te quedas unos 30 años. En 2026 el arriendo puede subir como máximo el IPC de 2025, <b>5,10 %</b>, y el banco financia hasta el 70 % (80 % en VIS).'

if __name__ == '__main__':
    print(R)
    sp = '/home/claude/honglifecalc/build/summaries.json'
    sm = json.load(open(sp, encoding='utf-8')); sm[P] = SUM
    json.dump(sm, open(sp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    out = build(P, TITLE, DESC, art, FAQ, form=form, calc=calc)
    s = open(out, encoding='utf-8').read()
    s = s.replace('<h1>¿Alquilar o comprar vivienda?</h1><p>Introduce el precio, la entrada, el tipo de la hipoteca, el alquiler equivalente y los años.</p>',
                  '<h1>¿Arrendar o comprar vivienda?</h1><p>Pon el precio, la cuota inicial, la tasa E.A. del crédito, el arriendo de una vivienda parecida y los años que piensas quedarte.</p>')
    open(out, 'w', encoding='utf-8').write(s)
    add_top(out, [('Autor', 'Calculadoras Hong Life'), ('Revisado', CHK), ('Fuentes', 'BanRep, DANE, MinVivienda, Ley 546 y 820')],
            [('form', 'Calculadora'), ('corto', 'La respuesta corta'), ('como', 'Qué compara'), ('tasa', 'Tasa E.A.'),
             ('ej', 'Ejemplos'), ('cuotas', 'Cuotas e ingresos'), ('reglas', 'Reglas en Colombia'), ('gastos', 'Lo que no incluye'),
             ('cuando', 'Cuándo conviene'), ('faq', 'Preguntas frecuentes')], 'En esta página', ('#examples', 'es'))
    print(out)
