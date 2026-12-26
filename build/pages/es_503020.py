import sys,re; sys.path.insert(0,'/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
P='/es/calculadora-presupuesto-50-30-20.html'
CHK='2 de diciembre de 2026'
form='''<form class="card" id="form" onsubmit="return false"><h2>Tus datos</h2><label class="f"><span>Ingreso neto mensual (€)</span><input id="inc" inputmode="decimal" value="3.600"><small>Lo que te llega a la cuenta cada mes, después de IRPF y Seguridad Social.</small></label><label class="f"><span>Pagas al año</span><select id="pg"><option value="12" selected>12 pagas (extras prorrateadas)</option><option value="14">14 pagas (2 pagas extra)</option></select><small>Con 14 pagas, el presupuesto reparte también las pagas extra entre los 12 meses.</small></label></form>'''
calc='''function calc(){const m=num('inc'),pg=+(($('pg')||{}).value||12),y=m*pg,x=y/12;return big(O.s,mf(x*.2),'20% '+O.per)+kv([[O.n+' (50%)',mf(x*.5)],[O.w+' (30%)',mf(x*.3)],[O.s+' (20%)',mf(x*.2),'pos'],[O.yr,mf(x*.2*12)],['Ingreso neto al año',mf(y)],['Base mensual del presupuesto',mf(x)]])}'''
def e(x):
    s=f"{x:,.0f}".replace(',','.') if abs(x-round(x))<1e-9 else f"{x:,.2f}".replace(',','X').replace('.',',').replace('X','.')
    return s+' €'
CASES=[(1200,12),(1800,12),(2500,12),(3600,12),(1500,14)]
EX=[]
for m,pg in CASES:
    x=m*pg/12
    EX.append([e(m)+(' × 14 pagas' if pg==14 else ''),e(x*.5),e(x*.3),e(x*.2),e(x*.2*12)])
for r in EX: print(r)
FAQ=[
("¿Qué es la regla 50/30/20?","Es una forma sencilla de repartir el sueldo neto: 50% para necesidades, 30% para deseos y 20% para ahorro o deudas. Con 2.000 € al mes serían 1.000 €, 600 € y 400 €."),
("¿Cuánto debo ahorrar si cobro 1.500 € al mes?","Un 20%, es decir, 300 € al mes o 3.600 € al año. Si cobras 14 pagas de 1.500 €, tu ingreso anual es 21.000 €, y el 20% son 350 € al mes."),
("¿Cómo aplico el 50/30/20 si tengo 14 pagas?","Suma lo que cobras en el año (14 × tu nómina) y divídelo entre 12. Esa es tu base mensual. Elige «14 pagas» en la calculadora y lo hace por ti."),
("¿El alquiler entra en el 50%?","Sí. Alquiler o hipoteca, luz, agua, comida, transporte y seguros son necesidades. Si solo el alquiler ya se lleva más del 40%, quizá tengas que bajar el 30% de ocio."),
("¿Se calcula sobre el sueldo bruto o neto?","Sobre el neto, lo que de verdad llega a tu cuenta. El bruto incluye el IRPF y la Seguridad Social que no puedes gastar."),
("¿Y si no llego al 20% de ahorro?","Empieza con lo que puedas, aunque sea un 5%. Programa una transferencia el día que cobras y súbela poco a poco. Primero crea un fondo de emergencia de 3 a 6 meses de gastos."),
("¿Cuánto es el salario mínimo en 2026?","El SMI de 2026 es 1.221 € brutos al mes en 14 pagas, o 17.094 € brutos al año (Real Decreto 126/2026). Es bruto: el neto que se cobra es algo menor.")]
art='''<h2 id="examples-h">Ejemplos con distintos sueldos</h2>
<div id="examples">'''+table(['Sueldo neto al mes','Necesidades (50%)','Deseos (30%)','Ahorro (20%)','Ahorro en un año'],EX)+'''</div>
<p class="note">Calculado con esta calculadora. La última fila son 14 pagas de 1.500 € (21.000 € al año) repartidas en 12 meses.</p>
<h2 id="que">Qué va en cada parte</h2>
'''+table(['Parte','Porcentaje','Ejemplos'],[
['Necesidades','50%','Alquiler o hipoteca, comunidad, luz, agua, gas, internet, comida del súper, transporte, seguros, pago mínimo de deudas'],
['Deseos','30%','Restaurantes, viajes, ropa que no necesitas, suscripciones, ocio, regalos'],
['Ahorro y deudas','20%','Fondo de emergencia, plan de pensiones, inversión, amortizar deudas por encima del mínimo']])+'''
<h2 id="como">Cómo funciona</h2>
<p><b>Primero un ejemplo.</b> Cobras 2.500 € netos al mes. La mitad, <b>1.250 €</b>, cubre lo básico. El 30%, <b>750 €</b>, es para tus gustos. El 20%, <b>500 €</b>, va al ahorro: 6.000 € en un año.</p>
<ul><li><b>Sueldo neto</b>: lo que cobras después de impuestos (IRPF) y cotizaciones a la Seguridad Social.</li>
<li><b>Necesidades</b> = neto × 0,5. <b>Deseos</b> = neto × 0,3. <b>Ahorro</b> = neto × 0,2.</li>
<li><b>Con 14 pagas</b>: base mensual = nómina × 14 ÷ 12. Así las pagas de junio y diciembre también se reparten.</li></ul>
<h3>El salario mínimo en 2026</h3>
<p>El salario mínimo interprofesional (SMI) de 2026 es <b>1.221 € brutos al mes en 14 pagas</b>, es decir, 17.094 € al año. Si lo prorrateas en 12 meses, son 1.424,50 € brutos al mes. Recuerda que la regla 50/30/20 se aplica al neto, que es algo menor.</p>
<h3>Consejos y errores comunes</h3>
<ul><li><b>Usar el bruto.</b> Calcula siempre con el neto de la nómina.</li>
<li><b>Gastar las pagas extra.</b> Si las metes en el presupuesto, tus meses normales quedan más justos. Mejor repartirlas.</li>
<li><b>Ahorrar lo que sobra.</b> Al final de mes no suele sobrar. Ahorra al principio, con una transferencia automática.</li>
<li><b>Vivir en una ciudad cara.</b> Si la vivienda supera el 50%, prueba un 60/20/20 durante un tiempo.</li></ul>
<h2 id="faq" style="margin-top:22px">Preguntas frecuentes</h2>'''+''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in FAQ)+'''
<p class="note">Fuentes (consultadas el '''+CHK+'''): <a href="https://www.boe.es/eli/es/rd/2026/02/18/126/con" rel="nofollow">BOE – Real Decreto 126/2026, por el que se fija el salario mínimo interprofesional para 2026</a>. Ejemplos calculados con esta calculadora.</p>'''
out=build(P,'Regla 50/30/20 – Calculadora de presupuesto con 12 o 14 pagas (2026)',
 'Reparte tu sueldo neto con la regla 50/30/20: necesidades, deseos y ahorro. Con 12 o 14 pagas, ejemplos de 1.200 € a 3.600 € y el SMI de 2026.',
 art,FAQ,form=form,calc=calc)
add_top(out,[('Autor','Calculadoras Hong Life'),('Revisado',CHK),('Fuentes','BOE')],
 [('form','Calculadora'),('examples-h','Ejemplos'),('que','Qué va en cada parte'),('como','Cómo funciona'),('faq','Preguntas frecuentes')],'En esta página',('#examples','es'))
print(out)
