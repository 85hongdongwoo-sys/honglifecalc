import sys, json, subprocess, re; sys.path.insert(0,'/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top, TBL_CSS
D='/home/claude/honglifecalc/build/pages/'
P='/es/calculadora-porcentaje.html'
F='29 de noviembre de 2026'
REN=open(D+'hl_render_local.js').read()
ENG=r'''(function(){
const LOC='es-MX';
const fmt=(n,d=0)=>(isFinite(n)?n:0).toLocaleString(LOC,{minimumFractionDigits:d,maximumFractionDigits:d});
const f2=n=>{n=Math.round(n*100)/100;return fmt(n,Number.isInteger(n)?0:2)};
const $=id=>document.getElementById(id);
const T=o=>(o&&typeof o==='object'&&!Array.isArray(o))?o.es:o;
function run(v){const x=v.x,y=v.y;let k='Resultado',big,sub='',rows=[];
 if(v.mode==='of'){big=f2(x/100*y);sub=f2(x)+'% de '+f2(y);rows=[['Paso 1',f2(x)+' ÷ 100',f2(x/100)],['Paso 2',f2(x/100)+' × '+f2(y),big]]}
 else if(v.mode==='is'){const p=y?x/y*100:0;big=f2(p)+'%';sub=f2(x)+' de '+f2(y);rows=[['Paso 1',f2(x)+' ÷ '+f2(y),fmt(y?x/y:0,4)],['Paso 2','× 100',big]]}
 else if(v.mode==='chg'){const c=x?(y-x)/x*100:0;big=(c>0?'+':'')+f2(c)+'%';sub=c>=0?'Aumento':'Disminución';rows=[['Diferencia',f2(y)+' − '+f2(x),f2(y-x)],['Entre el valor anterior','÷ '+f2(x)+' × 100',big]]}
 else if(v.mode==='disc'){const p=y*(1-x/100);big='$'+f2(p);sub='Ahorras $'+f2(y-p);rows=[['Descuento',f2(x)+'% de $'+f2(y),'$'+f2(y-p)],['Precio final','$'+f2(y)+' − $'+f2(y-p),big]]}
 else if(v.mode==='add'){const p=y*(1+x/100);big=f2(p);sub=f2(y)+' + '+f2(x)+'%';rows=[[f2(x)+'% de '+f2(y),'',f2(y*x/100)],['Total',f2(y)+' × '+fmt(1+x/100,4),big]]}
 else {const b=y/(1+x/100);big=f2(b);sub='Sin el '+f2(x)+'% incluido';rows=[['Cantidad sin el porcentaje',f2(y)+' ÷ '+fmt(1+x/100,4),big],['El '+f2(x)+'% que estaba incluido',f2(y)+' − '+big,f2(y-b)]]}
 return {k,big,sub,rows,note:''}}
const spec={f:[['mode','¿Qué quieres calcular?','select',[['of','¿Cuánto es X% de Y?'],['is','¿X qué porcentaje es de Y?'],['chg','Variación % de X a Y (aumento o baja)'],['disc','Precio con X% de descuento sobre Y'],['add','Sumar X% a Y (por ejemplo, agregar IVA)'],['rem','Quitar el X% incluido en Y (precio sin IVA)']]],
 ['x','X','num',16],['y','Y','num',1250]],run};
if(typeof module!=='undefined')module.exports={run};
'''
def js(v):
    code=("const m={exports:{}};const document={};new Function('module','document',"+json.dumps(ENG+'})();')+")(m,document);"
          "process.stdout.write(JSON.stringify(m.exports.run("+json.dumps(v)+")))")
    return json.loads(subprocess.check_output(['node','-e',code]))
cases=[('¿Cuánto es el 16% de 1,250?','of',16,1250),('¿Cuánto es el 15% de 800?','of',15,800),('¿450 qué porcentaje es de 1,800?','is',450,1800),
 ('Sueldo de 12,000 a 13,500','chg',12000,13500),('30% de descuento sobre $1,499','disc',30,1499),('Agregar IVA 16% a $2,500','add',16,2500),
 ('Precio sin IVA de $1,160 (16%)','rem',16,1160),('Precio sin IVA de $1,080 (8%, frontera)','rem',8,1080)]
CU=['1,250 × 0.16','800 × 0.15','450 ÷ 1,800 × 100','(13,500 − 12,000) ÷ 12,000 × 100','1,499 × (1 − 0.30)','2,500 × 1.16','1,160 ÷ 1.16','1,080 ÷ 1.08']
R=[]
for lab,m,x,y in cases:
    r=js({'mode':m,'x':x,'y':y}); R.append(r); print(lab,r['big'],r['sub'])
ex='<div id="examples">'+table(['Pregunta','Cuenta','Resultado'],[[c[0],CU[i],R[i]['big']] for i,c in enumerate(cases)])+'</div>'
iva=table(['Tasa','Dónde se aplica','Para sacar el precio sin IVA'],[['16 %','Tasa general del IVA en México','Precio ÷ 1.16'],['8 %','Región fronteriza norte y sur, con el estímulo fiscal (vigente hasta el 31 de diciembre de 2026)','Precio ÷ 1.08']])
quick=table(['Porcentaje','Es lo mismo que','Multiplica por'],[['10%','una décima parte','0.10'],['16%','IVA general','0.16'],['25%','una cuarta parte','0.25'],['50%','la mitad','0.50'],['75%','tres cuartas partes','0.75'],['100%','el total','1']])
FAQ=[
("¿Cómo saco el porcentaje de una cantidad?","Multiplica la cantidad por el porcentaje y divide entre 100. Ejemplo: el 15% de 800 es 800 × 15 ÷ 100 = 120."),
("¿Cuánto es el 16% de 1,250?","200. Se calcula 1,250 × 0.16 = 200. Es el IVA de una compra de $1,250 antes de impuestos; el total con IVA sería $1,450."),
("¿Cómo quito el IVA a un precio?","Divide el precio entre 1.16 (tasa general). Ejemplo: $1,160 ÷ 1.16 = $1,000 sin IVA, y el IVA era $160. Ojo: restar el 16% directamente ($1,160 − 16% = $974.40) da un resultado equivocado."),
("¿Cómo calculo el porcentaje de aumento?","Resta el valor anterior al nuevo, divide entre el valor anterior y multiplica por 100. Ejemplo: de 12,000 a 13,500 es (13,500 − 12,000) ÷ 12,000 × 100 = 12.5% de aumento."),
("¿Cómo calculo un descuento?","Multiplica el precio por (1 − descuento ÷ 100). Ejemplo: 30% de descuento sobre $1,499 → $1,499 × 0.70 = $1,049.30; te ahorras $449.70."),
("¿Qué porcentaje es un número de otro?","Divide el primero entre el segundo y multiplica por 100. Ejemplo: 450 de 1,800 es 450 ÷ 1,800 × 100 = 25%.")]
art='''<h2 id="rapido">Porcentajes más usados</h2>
'''+quick+'''
<h2 id="ejemplos">Ejemplos resueltos</h2>
'''+ex+'''
<p class="note">Resultados de esta calculadora, redondeados a 2 decimales.</p>
<h2 id="iva">IVA en México: tasas</h2>
'''+iva+'''
<p class="note">El 8% solo aplica a contribuyentes inscritos en el estímulo de la región fronteriza. Revisa si se prorroga después de 2026.</p>
<h2 id="como">Cómo se calcula, paso a paso</h2>
<p><b>Ejemplo primero:</b> ¿cuánto es el 16% de 1,250? Pasa el porcentaje a decimal (16 ÷ 100 = 0.16) y multiplica: 1,250 × 0.16 = <b>200</b>.</p>
<ul><li><b>X% de Y</b> = Y × X ÷ 100.</li>
<li><b>¿Qué % es X de Y?</b> = X ÷ Y × 100.</li>
<li><b>Variación porcentual</b> = (nuevo − anterior) ÷ anterior × 100. Si sale negativo, es una baja.</li>
<li><b>Sumar un porcentaje</b> = Y × (1 + X ÷ 100). Con IVA: × 1.16.</li>
<li><b>Quitar un porcentaje incluido</b> = Y ÷ (1 + X ÷ 100). Sin IVA: ÷ 1.16.</li></ul>
<h3>Errores comunes</h3>
<ul><li><b>Quitar el IVA restando 16%.</b> El IVA se calculó sobre el precio sin IVA, no sobre el total. Por eso hay que dividir entre 1.16.</li>
<li><b>Sumar descuentos.</b> 20% y luego 10% más no es 30%: es 1 − 0.80 × 0.90 = 28% en total.</li>
<li><b>Subir y bajar lo mismo.</b> Si algo sube 50% y luego baja 50%, no vuelve al inicio: 100 → 150 → 75.</li>
<li><b>Puntos porcentuales.</b> Si una tasa pasa de 10% a 12%, subió 2 puntos porcentuales, pero 20% en términos relativos.</li></ul>
<h2 id="faq" style="margin-top:22px">Preguntas frecuentes</h2>'''+''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in FAQ)+f'''
<p class="note">Fuentes (consultadas el {F}): <a href="https://www.sat.gob.mx/minisitio/EstimulosFiscalesFronteraNorteSur/documentos/PreguntasFrecuentes.pdf" rel="nofollow">SAT – Preguntas frecuentes, estímulos fiscales región fronteriza</a>; <a href="https://www.sat.gob.mx/minisitio/EstimulosFiscalesFronteraNorteSur/documentos/Decreto_modifica_diversos_estimulos_fiscales_region_fronteriza_norte_sur.pdf" rel="nofollow">Decreto que modifica los estímulos fiscales de la región fronteriza norte y sur (DOF 31/12/2025)</a>; Ley del IVA, artículo 1 (tasa del 16%). Ejemplos calculados con esta calculadora.</p>'''
html_engine='<script>\n'+ENG+REN+'build(spec);\n})();\n</script>'
out=build(P,'Calculadora de Porcentaje – sacar %, descuentos, aumentos e IVA',
 'Calcula el porcentaje de una cantidad, qué % es un número de otro, aumentos, descuentos y cómo agregar o quitar el IVA (16% u 8%), con ejemplos paso a paso.',art,FAQ)
s=open(out,encoding='utf-8').read()
# replace the original help section by the new article (build() inserted an <article> after the first </section>)
s=re.sub(r'<section class="card help">.*?</section>\n','',s,count=1,flags=re.S)
s=s.replace('<section class="panel" data-calc="percent">','<section class="app"></section><section class="panel" data-calc-local="percent" id="form-wrap">',1)
s=s.replace('<script src="../g.js"></script>','<script src="../g.js"></script>'+html_engine,1)
assert 'data-calc-local' in s and s.count('card help')==1
open(out,'w',encoding='utf-8').write(s)
add_top(out,[('Por','Hong Life Calculators'),('Revisado',F),('Fuentes','SAT, Ley del IVA')],
 [('form-wrap','Calculadora'),('rapido','Porcentajes más usados'),('ejemplos','Ejemplos'),('iva','IVA en México'),('como','Cómo se calcula'),('faq','Preguntas frecuentes')],'En esta página')
t=open(out,encoding='utf-8').read(); t=t.replace('<section class="app"></section>','',1); open(out,'w',encoding='utf-8').write(t)
print(out)
