import sys,re; sys.path.insert(0,'/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
P='/co/calculadora-pago-de-deudas.html'
CHK='2 de diciembre de 2026'
S='/tmp/hl_orig'+P
orig=open(S,encoding='utf-8').read()
form0=re.search(r'<form class="card" id="form".*?</form>',orig,re.S).group(0)
form=(form0.replace('<span>Tasa de interés anual (%)</span><input id="a" inputmode="decimal" value="32">',
 '<span>Tasa de interés efectiva anual – E.A. (%)</span><input id="a" inputmode="decimal" value="28"><small>Es la tasa que aparece en el extracto o en el contrato (por ejemplo 28% E.A.).</small>'))
assert 'value="28"' in form
calc='''function calc(){const B=num('B'),i=Math.pow(1+num('a')/100,1/12)-1,p=num('p'),p24=i?B*i/(1-Math.pow(1+i,-24)):B/24;if(p<=B*i)return big(O.mo,O.never,O.min+': '+mf(B*i+1))+kv([['Interés del primer mes',mf(B*i),'neg'],[O.p24,mf(p24)],['Tasa mensual equivalente (M.V.)',nn(i*100,2)+'%']]);
 let b=B,k=0,ti=0;while(b>0.005&&k<1200){const x=b*i;ti+=x;b=b+x-p;k++}
 return big(O.mo,nn(k,0),O.tint+': '+mf(ti))+kv([[O.tint,mf(ti),'neg'],[O.tot,mf(B+ti)],[O.p24,mf(p24)],['Tasa mensual equivalente (M.V.)',nn(i*100,2)+'%'],['Interés del primer mes',mf(B*i)]])}'''

def mi(x): return '$'+f"{round(x):,}".replace(',','.')
def pc(x,d=2): return f"{x:.{d}f}".replace('.',',')+'%'
def run(B,ea,p):
    i=(1+ea/100)**(1/12)-1;b=B;k=0;ti=0
    while b>0.005 and k<1200:
        x=b*i;ti+=x;b=b+x-p;k+=1
    return k,ti
CASES=[('Tarjeta de crédito',5e6,28,200e3),('Misma tarjeta, pagando el doble',5e6,28,400e3),('Crédito de libre inversión',10e6,20,400e3),('Varias deudas sumadas (valores por defecto)',20e6,28,780e3)]
EX=[]
for n,B,ea,p in CASES:
    k,ti=run(B,ea,p); EX.append([n,mi(B),pc(ea,0)+' E.A.',mi(p),f"{k} meses",mi(ti),mi(B+ti)])
for e in EX: print(e)
CONV=[]
for lab,ea in [('IBC consumo y ordinario, nov. 2026',18.89),('Ejemplo',24),('Ejemplo',28),('Tasa de usura, nov. 2026',28.34)]:
    i=(1+ea/100)**(1/12)-1; CONV.append([lab,pc(ea)+' E.A.',pc(i*100)+' al mes',pc(i*1200)+' N.M.V.'])
print(CONV)
FAQ=[
("¿En cuánto tiempo pago una deuda de 5 millones?","Depende de la cuota. Con una tarjeta al 28% E.A. y pagos de $200.000 al mes tardas 36 meses y pagas $2.128.470 de intereses. Si pagas $400.000 al mes, terminas en 15 meses y pagas $850.701 de intereses."),
("¿Qué significa E.A.?","E.A. es <b>efectiva anual</b>: el costo real del crédito en un año, contando que los intereses se suman cada mes. En Colombia los bancos y la Superintendencia Financiera expresan las tasas así."),
("¿Cómo paso una tasa E.A. a mensual?","Usa (1 + E.A.)^(1/12) − 1. Para 28% E.A.: 1,28^(1/12) − 1 = 2,08% al mes. No dividas 28 entre 12 (2,33%), porque así cobrarías de más."),
("¿Cuál es la tasa de usura?","Es el interés máximo que se puede cobrar. Equivale a 1,5 veces el interés bancario corriente que certifica la Superintendencia Financiera cada mes. Para noviembre de 2026 fue 28,34% E.A. en crédito de consumo y ordinario (interés bancario corriente 18,89% E.A., Resolución 1707 de 2026). Revisa la del mes actual en superfinanciera.gov.co."),
("¿Por qué la calculadora dice que nunca termino de pagar?","Porque tu cuota no alcanza ni para los intereses del mes. Con 20 millones al 28% E.A. el interés del primer mes es $415.695. Si pagas $400.000, la deuda crece."),
("¿Qué deuda pago primero?","Paga el mínimo en todas y pon el dinero extra en la deuda con la tasa más alta (método avalancha). Así pagas menos intereses. Si necesitas motivación, puedes saldar primero la más pequeña (bola de nieve), aunque cuesta un poco más."),
("¿Sirve pagar más de la cuota?","Sí. El dinero extra baja el saldo, y sobre un saldo menor se cobran menos intereses. En el ejemplo de 5 millones, duplicar la cuota ahorra $1.277.770 de intereses.")]
art='''<h2 id="examples-h">Ejemplos con números reales</h2>
<div id="examples">'''+table(['Caso','Deuda','Tasa','Cuota mensual','Tiempo','Intereses totales','Total pagado'],EX)+'''</div>
<p class="note">Calculado con la fórmula de esta calculadora (interés mensual sobre el saldo, cuota fija, sin seguros ni cuota de manejo).</p>
<h2 id="tasas">Tasas oficiales y su equivalente mensual</h2>
'''+table(['Tasa','Efectiva anual','Mensual equivalente','Nominal mes vencido'],CONV)+'''
<p class="note">La Superintendencia Financiera certifica el interés bancario corriente cada mes; la tasa de usura es 1,5 veces esa tasa. Cifras de noviembre de 2026 (Resolución 1707 de 2026). Consulta la tasa vigente antes de firmar un crédito.</p>
<h2 id="como">Cómo funciona, paso a paso</h2>
<p><b>Primero un ejemplo.</b> Debes $5.000.000 al 28% E.A. Esa tasa equivale a 2,08% al mes. El primer mes te cobran $5.000.000 × 2,08% = <b>$103.924</b> de intereses. Si pagas $200.000, solo $96.076 bajan la deuda. El mes siguiente el interés es un poco menor, y así hasta llegar a cero.</p>
<ul><li><b>Tasa mensual</b> = (1 + E.A.)^(1/12) − 1.</li>
<li><b>Interés del mes</b> = saldo × tasa mensual.</li>
<li><b>Nuevo saldo</b> = saldo + interés − cuota.</li>
<li><b>Cuota para pagar en 24 meses</b> = deuda × i ÷ (1 − (1 + i)^−24), donde i es la tasa mensual.</li></ul>
<h3>Errores comunes</h3>
<ul><li><b>Dividir la E.A. entre 12.</b> 28% ÷ 12 = 2,33% es más alto que el 2,08% real. Esta calculadora hace la conversión correcta.</li>
<li><b>Pagar solo el mínimo.</b> Una gran parte se va en intereses y la deuda dura años.</li>
<li><b>Olvidar los cobros extra.</b> Cuota de manejo y seguros suben el costo. Súmalos a la cuota para ver lo que de verdad abonas al saldo.</li>
<li><b>Diferir compras a muchas cuotas.</b> Más cuotas = más meses pagando intereses.</li></ul>
<h2 id="faq" style="margin-top:22px">Preguntas frecuentes</h2>'''+''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in FAQ)+'''
<p class="note">Fuentes (consultadas el '''+CHK+'''): <a href="https://www.superfinanciera.gov.co/publicaciones/10116308/superfinanciera-certifica-el-interes-bancario-corriente/" rel="nofollow">Superintendencia Financiera – Interés bancario corriente, noviembre de 2026</a>; <a href="https://www.superfinanciera.gov.co/publicaciones/10829/sala-de-prensacomunicados-de-prensa-interes-bancario-corriente-10829/" rel="nofollow">Superintendencia Financiera – Interés bancario corriente (certificaciones mensuales)</a>. Ejemplos calculados con esta calculadora.</p>'''
out=build(P,'Calculadora de pago de deudas Colombia – Tarjeta y crédito con tasa E.A.',
 'Calcula en cuántos meses pagas tu tarjeta o crédito y cuántos intereses pagas, con la tasa efectiva anual (E.A.) bien convertida a mensual. Ejemplos y tasa de usura.',
 art,FAQ,form=form,calc=calc)
add_top(out,[('Autor','Calculadoras Hong Life'),('Revisado',CHK),('Fuentes','Superintendencia Financiera de Colombia')],
 [('form','Calculadora'),('examples-h','Ejemplos'),('tasas','Tasas oficiales'),('como','Cómo funciona'),('faq','Preguntas frecuentes')],'En esta página',('#examples','es'))
print(out)
