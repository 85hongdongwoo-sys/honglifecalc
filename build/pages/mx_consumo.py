import sys; sys.path.insert(0,'/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
P='/mx/calculadora-consumo-electrico.html'
PR=1.5
A=[('Foco LED',9,6),('Televisión',100,5),('Refrigerador (promedio con ciclos de motor)',150,24),('Ventilador',60,8),('Plancha',1000,0.5),('Horno de microondas',1200,0.25),('Aire acondicionado',1500,6),('Secadora de pelo',1800,0.25)]
def m(): pass
mx=lambda x,d=2:'$'+f"{x:,.{d}f}"
EX=[]
for n,w,h in A:
    k=w/1000*h*30; EX.append([n,f'{w:,} W',f'{h:g} h'.replace('.',','),f'{k:,.1f} kWh','<b>'+mx(k*PR)+'</b>'])
assert abs(1500/1000*6*30-270)<1e-9
FAQ=[
("¿Cuánto cuesta usar un aparato de 1,000 W 3 horas al día?","Consume 1,000 ÷ 1,000 × 3 = 3 kWh al día, o <b>90 kWh en 30 días</b>. Con un precio de ejemplo de $1.50 por kWh son $135 al mes. Multiplica los 90 kWh por el precio de tu propio recibo."),
("¿Cómo sé cuánto pago por kWh?","Toma tu recibo de luz. Divide el total a pagar entre los kWh consumidos del periodo. El resultado es tu precio promedio por kWh, con todo incluido. Escríbelo en la calculadora."),
("¿Por qué no da igual que mi recibo de CFE?","El precio por kWh depende de tu tarifa y de cuánto consumes en el periodo, así que no es igual para todos los kWh. Además tu recibo puede cubrir más de 30 días: revisa las fechas del periodo y escribe ese número en el campo Días."),
("¿Cuánto gasta un aire acondicionado al mes?","Un equipo de 1,500 W usado 6 horas al día consume 1.5 × 6 × 30 = <b>270 kWh al mes</b>. Es de los aparatos que más suben el recibo en temporada de calor."),
("¿Qué es un kWh?","Es la unidad con la que CFE te cobra la electricidad: un kilowatt-hora. Es la energía que usa un aparato de 1,000 W encendido durante 1 hora, o uno de 100 W durante 10 horas."),
("¿Dónde veo la potencia de un aparato?","En la etiqueta o placa del aparato, en watts (W). Si solo dice amperes (A), multiplica por el voltaje: 127 V × 5 A ≈ 635 W.")]
art='''<h2 id="ex">Ejemplos: cuánto consume cada aparato al mes</h2>
<div id="examples">'''+table(['Aparato','Potencia','Uso al día','Consumo en 30 días','Costo con $1.50/kWh'],EX)+'''</div>
<p class="note">Calculado con la fórmula de esta calculadora. Las potencias son ejemplos: revisa la etiqueta de tu aparato. $1.50 por kWh es solo un precio de ejemplo; usa el de tu recibo.</p>
<h2 id="como">Cómo se calcula</h2>
<p><b>Primero el ejemplo:</b> Tienes una plancha de 1,000 W y la usas 3 horas al día durante 30 días.</p>
<ol><li>Pasa los watts a kilowatts: 1,000 W ÷ 1,000 = <b>1 kW</b>.</li>
<li>Multiplica por las horas: 1 kW × 3 h = <b>3 kWh al día</b>.</li>
<li>Multiplica por los días: 3 × 30 = <b>90 kWh</b>.</li>
<li>Multiplica por el precio: 90 kWh × $1.50 = <b>$135</b>.</li></ol>
<p><b>Fórmula:</b> costo = watts ÷ 1,000 × horas al día × días × precio por kWh.</p>
<ul><li><b>Watt (W)</b>: la potencia, o sea qué tan rápido usa energía el aparato.</li>
<li><b>Kilowatt-hora (kWh)</b>: la energía total usada. Es lo que mide tu medidor.</li>
<li><b>Precio por kWh</b>: lo que pagas por cada kWh. Cambia con tu tarifa y con cuánto consumes.</li></ul>
<h3>Consejos para pagar menos</h3>
<ul><li><b>Busca los aparatos que calientan o enfrían.</b> Plancha, secadora, horno y aire acondicionado tienen muchos watts.</li>
<li><b>Cuenta las horas reales.</b> Un aparato pequeño encendido todo el día puede gastar más que uno grande usado unos minutos.</li>
<li><b>Mira el refrigerador.</b> Funciona las 24 horas. Un modelo viejo puede consumir bastante más que uno nuevo.</li>
<li><b>Cambia a LED.</b> Un foco LED de 9 W encendido 6 horas usa 1.6 kWh al mes.</li></ul>
<h2 id="faq" style="margin-top:22px">Preguntas frecuentes</h2>'''+''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in FAQ)+'''
<p class="note">Revisado el 2 de diciembre de 2026. La fórmula es la definición de energía (potencia × tiempo). Las tarifas oficiales de suministro básico las publica la Comisión Nacional de Energía en el <a href="https://sidof.segob.gob.mx/notas/docFuente/5802191" rel="nofollow">Diario Oficial de la Federación</a>, y el precio que pagas aparece en tu recibo de CFE.</p>'''
form='''<form class="card" id="form" onsubmit="return false"><h2>Tus datos</h2><label class="f"><span>Potencia (W)</span><input id="w" inputmode="decimal" value="1,000"><small>Está en la etiqueta del aparato.</small></label><label class="f"><span>Horas de uso al día</span><input id="h" inputmode="decimal" value="3"></label><label class="f"><span>Precio del kWh ($)</span><input id="kp" inputmode="decimal" value="1.5"><small>Ejemplo. Tu precio real: total del recibo ÷ kWh consumidos.</small></label><label class="f"><span>Días</span><input id="d" inputmode="decimal" value="30"><small>Para comparar con tu recibo, usa los días del periodo que aparece en él.</small></label></form>'''
out=build(P,'Calculadora de consumo eléctrico – Cuánto gasta un aparato en kWh y pesos',
 'Calcula cuántos kWh gasta un aparato y cuánto cuesta al día, al mes y al año. Ejemplo: 1,000 W por 3 horas = 90 kWh al mes. Tabla de aparatos y consejos.',
 art,FAQ,form=form)
add_top(out,[('Por','Calculadoras Hong Life'),('Revisado','2/12/2026'),('Fórmula','potencia × tiempo')],
 [('form','Calculadora'),('ex','Ejemplos por aparato'),('como','Cómo se calcula'),('faq','Preguntas frecuentes')],'En esta página',('#examples','es'))
print(out)
