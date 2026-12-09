"""México: calculadora de promedio de bachillerato (2026-12-09).
Cambios a la calculadora (mismos ids s0–s5): valores fuera de 0–10 se ignoran y se avisa (antes 87 contaba como 87);
campo opcional 'mat' para calificaciones por materia; campo 'meta' → promedio que necesitas en los semestres que faltan;
muestra el promedio truncado y redondeado a un decimal.
Verificado 9-dic-2026: Reglamento General de Inscripciones UNAM (arts. 2, 8, 9, 10; reforma Gaceta UNAM 30-jul-2015),
DGAE – Pase reglamentado 2026 ENP (fechas, criterio promedio + años, tabla de referencia), Colegio de Bachilleres –
Reglamento general de los alumnos (art. 78 escala, 6 mínima aprobatoria; art. 85)."""
import sys, json; sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
P = '/mx/calculadora-promedio-bachillerato.html'
CHK = '9 de diciembre de 2026'

form = '''<form class="card" id="form" onsubmit="return false"><h2>Tus calificaciones</h2><label class="f"><span>Semestre 1</span><input id="s0" inputmode="decimal" value="8.7"></label><label class="f"><span>Semestre 2</span><input id="s1" inputmode="decimal" value="9.1"></label><label class="f"><span>Semestre 3</span><input id="s2" inputmode="decimal" value="8.4"></label><label class="f"><span>Semestre 4</span><input id="s3" inputmode="decimal" value="9.0"></label><label class="f"><span>Semestre 5</span><input id="s4" inputmode="decimal" value="8.8"></label><label class="f"><span>Semestre 6</span><input id="s5" inputmode="decimal" value=""></label><label class="f"><span>Opcional: calificaciones por materia (separadas por espacios; si llenas esto, se usa en lugar de los semestres)</span><input id="mat" inputmode="decimal" value="" placeholder="Ej. 9 8 10 7 9.5"></label><label class="f"><span>Promedio que quieres alcanzar</span><input id="meta" inputmode="decimal" value="9"></label></form>'''

calc = '''function calc(){const ok=v=>isFinite(v)&&v>0&&v<=10;let a=[],bad=0,usaMat=false;const mt=$('mat').value.trim();
 if(mt!==''){usaMat=true;mt.split(/[\\s;]+/).forEach(t=>{if(t==='')return;const v=parseFloat(t.replace(',','.'));if(ok(v))a.push(v);else bad++})}
 else{for(let i=0;i<6;i++){if($('s'+i).value.trim()!==''){const v=num('s'+i);if(ok(v))a.push(v);else bad++}}}
 const warn=bad?'<p class="note">'+bad+(bad==1?' valor no se tomó en cuenta':' valores no se tomaron en cuenta')+': la escala es de 0 a 10 (escribe 8.7, no 87).</p>':'';
 if(!a.length)return big('Promedio general','—','Escribe tus calificaciones en escala de 0 a 10')+warn;
 const s=a.reduce((x,y)=>x+y,0),m=s/a.length,tr=Math.floor(m*10+1e-9)/10,rd=Math.round(m*10+1e-9)/10,meta=num('meta'),rows=[['Promedio con dos decimales',m.toFixed(2),'t'],['Truncado a un decimal',tr.toFixed(1)],['Redondeado a un decimal',rd.toFixed(1)]];
 if(!usaMat&&!bad&&a.length<6&&meta>0&&meta<=10){const f=6-a.length,need=(meta*6-s)/f;rows.push(['Promedio que necesitas en '+(f==1?'el semestre que falta':'los '+f+' semestres que faltan')+' para llegar a '+N(meta,2),need>10?'No alcanza (harían falta '+need.toFixed(2)+')':(need<=0?'Ya lo tienes asegurado':need.toFixed(2)),'pos'])}
 return big('Promedio general',m.toFixed(2),a.length+(usaMat?(a.length==1?' materia':' materias'):(a.length==1?' calificación':' calificaciones')))+kv(rows)+warn+'<p class="note">UNAM: promedio mínimo de 7 para el pase reglamentado (ENP o CCH en máximo 4 años, art. 8) y de 9 en 3 años para elegir carrera y plantel (art. 9).</p>'}'''


def avg(a): return sum(a) / len(a)


def f2(x): return f'{x:.2f}'


def need(done, meta):
    return (meta * 6 - sum(done)) / (6 - len(done))


import math
EX = []
for lab, a in [('Seis semestres parejos', [8.0, 8.0, 8.0, 8.0, 8.0, 8.0]), ('Arrancaste bajo y subiste', [6.8, 7.2, 7.9, 8.5, 8.9, 9.3]),
               ('Casi en 9', [9.1, 8.8, 9.0, 9.0, 8.9, 8.9]), ('Justo en el límite del 7', [6.5, 7.0, 7.1, 6.9, 7.4, 7.1]),
               ('Ejemplo de la calculadora (5 semestres)', [8.7, 9.1, 8.4, 9.0, 8.8])]:
    m = avg(a)
    EX.append([lab, ' · '.join(f'{x:.1f}' for x in a), f2(m), f'{math.floor(m*10+1e-9)/10:.1f}', f'{round(m*10+1e-9)/10:.1f}'])
EXT = table(['Caso', 'Calificaciones', 'Promedio', 'Truncado', 'Redondeado'], EX)
D = {r[0]: r for r in EX}

NEED = []
for lab, done in [('Llevas 8.5 en 4 semestres', [8.5] * 4), ('Llevas 8.8 en 5 semestres', [8.7, 9.1, 8.4, 9.0, 8.8]),
                  ('Llevas 6.6 en 4 semestres', [6.6] * 4), ('Llevas 7.5 en 3 semestres', [7.5] * 3)]:
    r = []
    for meta in (7, 8, 9):
        n = need(done, meta)
        r.append('ya lo tienes' if n <= 0 else (f'no alcanza ({f2(n)})' if n > 10 else f2(n)))
    NEED.append([lab] + r)
NEEDT = table(['Situación', 'Para llegar a 7', 'Para llegar a 8', 'Para llegar a 9'], NEED)

# semestres vs materias
s1 = [9] * 10; s2 = [7] * 6
sem_avg = (avg(s1) + avg(s2)) / 2; mat_avg = avg(s1 + s2)

UNAM = table(['Situación (egresados de ENP o CCH)', 'Promedio mínimo', 'Qué pasa'], [
    ['Terminas en máximo 4 años', '7', 'Pase reglamentado: entras antes que los aspirantes por examen (art. 8)'],
    ['Terminas en 3 años', '9', 'Ingreso a la carrera y plantel de tu preferencia (art. 9)'],
    ['Terminas en más de 4 años', '7', 'Puedes entrar, pero por concurso de selección (art. 10)'],
    ['Bachillerato fuera de la UNAM', '7', 'Concurso de selección con examen escrito (arts. 2 y 8)']])

art = f'''<h2 id="respuesta">La respuesta corta</h2>
<p>El promedio general se saca sumando todas tus calificaciones y dividiendo entre cuántas son. Con 8.7, 9.1, 8.4, 9.0 y 8.8 en cinco semestres, la suma es 44.0 y el promedio <b>8.80</b>. Si quieres terminar con 9, en el sexto semestre necesitarías un 10 exacto. La calculadora hace esas dos cuentas por ti: tu promedio y lo que te falta.</p>
<p>Para la UNAM los números que importan son el 7 y el 9. Con 7 o más, si estudiaste en la Prepa (ENP) o en el CCH y terminaste a tiempo, tienes pase reglamentado. Con 9 o más en tres años, eliges carrera y plantel.</p>

<h2 id="ejemplos">Ejemplos con promedios reales</h2>
<p>Estos casos están calculados con la fórmula de la calculadora. La columna “truncado” corta el segundo decimal; la de “redondeado” lo redondea. Más abajo explico por qué conviene ver las dos.</p>
<div id="examples">{EXT}</div>
<p>Fíjate en el segundo caso. Quien empezó con 6.8 y terminó con 9.3 queda con {D['Arrancaste bajo y subiste'][2]}: los primeros semestres pesan exactamente lo mismo que los últimos. Por eso un mal primer año se arrastra hasta el final, aunque después te vaya muy bien.</p>
<p>El tercero es el que más duele: {D['Casi en 9'][2]}, a centésimas del 9. Si tu escuela reporta el promedio truncado, en el certificado aparece {D['Casi en 9'][3]}; si lo redondea, {D['Casi en 9'][4]}. No lo des por hecho y revisa qué número aparece en tu historial académico oficial.</p>

<h2 id="falta">¿Cuánto necesito sacar para llegar a 7, 8 o 9?</h2>
<p>La cuenta es sencilla. Multiplica la meta por 6 (los seis semestres), resta lo que ya sumaste y divide entre los semestres que te quedan. Si llevas 8.5 en cuatro semestres, ya sumaste 34. Para cerrar con 9 necesitas 54 en total, o sea 20 puntos en dos semestres: un 10 en cada uno.</p>
{NEEDT}
<p>Si el número que te pide es menor que 6, la meta ya está prácticamente asegurada: lo único que importa es no reprobar, porque una materia con 5 no te deja egresar. Cuando la calculadora dice “no alcanza”, es que harías falta más de 10 en promedio, y eso no existe. Duro, pero mejor saberlo en cuarto semestre que en sexto. En ese caso vale más enfocarte en el examen de admisión o en una carrera con menos demanda que en perseguir un número imposible.</p>
<p>Este cálculo funciona cuando escribes promedios por semestre. Si usas el campo de materias, la calculadora no sabe cuántas materias te faltan, así que solo te muestra el promedio.</p>

<h2 id="unam">El pase reglamentado de la UNAM, en claro</h2>
<p>Todo sale del Reglamento General de Inscripciones de la UNAM. El artículo 2 pide a cualquier aspirante a licenciatura un promedio mínimo de 7 en el ciclo anterior. Los artículos 8, 9 y 10 ordenan a los egresados de la propia UNAM:</p>
{UNAM}
<p>Los tres años del artículo 9 se cuentan desde el cuarto año de la ENP o desde el primer semestre del CCH. Ojo: “pase reglamentado” no significa que te toque la carrera que quieres. La DGAE asigna lugares según tu promedio final y los años que tardaste, y en carreras muy pedidas el promedio de corte sube bastante. En la tabla de referencia que acompaña la guía del Pase 2026 de la ENP, Medicina (Facultad de Medicina, sistema escolarizado) aparece con 9.00 en tres años. Es solo una referencia: cambia cada año según cuántos la piden.</p>
<p>Para la generación 2026 el registro fue del 6 al 15 de abril, los resultados del 21 al 31 de julio y las clases empezaron el 10 de agosto. Las fechas de 2027 salen en la guía que publica la DGAE cada primavera; antes de eso, revisa en el SIAE que tu historia académica tenga todas tus calificaciones correctas, porque de ahí sale el promedio que cuenta.</p>

<h2 id="escala">La escala de calificaciones en México</h2>
<p>En el bachillerato se califica del 0 al 10, pero en la boleta final casi siempre ves enteros del 5 al 10. El Colegio de Bachilleres, por ejemplo, lo dice así en su reglamento de alumnos (art. 78): la escala es de 0 a 10, las calificaciones finales se anotan del 5 al 10 y el <b>6</b> es la mínima aprobatoria. Una materia con 5 está reprobada y no cuenta como acreditada hasta que la pases en extraordinario o recursamiento.</p>
<p>Cada subsistema (Prepa UNAM, CCH, Colegio de Bachilleres, CECyT del IPN, CONALEP, prepas estatales y particulares con RVOE) tiene su propio reglamento de control escolar. Por eso las reglas de redondeo y de cómo entran los extraordinarios al promedio no son iguales en todos lados. Lo seguro es preguntar en servicios escolares de tu plantel y comparar con tu historial.</p>

<h2 id="materias">¿Promedio por semestres o por materias?</h2>
<p>No siempre da lo mismo. Imagina un semestre con 10 materias, todas con 9, y otro con 6 materias, todas con 7. Si promedias los semestres: (9 + 7) ÷ 2 = <b>{f2(sem_avg)}</b>. Si promedias todas las materias juntas: (90 + 42) ÷ 16 = <b>{f2(mat_avg)}</b>. La diferencia aparece porque el semestre con más materias pesa más.</p>
<p>Muchas escuelas calculan el promedio del certificado con todas las asignaturas. Si quieres el número más parecido al oficial, copia las calificaciones de tu kárdex o historial en el campo “por materia”, separadas por espacios. Por ejemplo: 9 8 10 7 9.5 da 8.70. Puedes escribir el decimal con punto o con coma.</p>

<h2 id="redondeo">Truncar o redondear: la centésima que cambia todo</h2>
<p>Truncar es cortar: 8.96 truncado a un decimal es 8.9. Redondear es ir al más cercano: 8.96 redondeado es 9.0. Con un corte en 9 (como el del artículo 9 de la UNAM), esa centésima decide si eliges carrera o no.</p>
<p>La calculadora te muestra las dos versiones para que no te lleves sorpresas. Mi consejo: planea con el número truncado. Si tu escuela redondea, mejor; si no, ya contabas con ello.</p>

<h2 id="errores">Errores comunes al sacar el promedio</h2>
<p>El más frecuente es escribir 87 en lugar de 8.7. Antes la calculadora lo sumaba tal cual y daba promedios imposibles; ahora ignora cualquier valor fuera de 0 a 10 y te avisa. Otro error es dejar fuera el semestre en el que te fue mal: el promedio oficial lo incluye. Y uno más: sumar la calificación del extraordinario y la del ordinario como si fueran dos materias. Normalmente solo cuenta la calificación final con la que acreditaste, pero eso depende del reglamento de tu escuela.</p>
<p>Si dejas un semestre vacío, la calculadora simplemente no lo cuenta. Así puedes ver tu promedio a medio camino, que es justo cuando todavía puedes hacer algo para subirlo.</p>

<h2 id="otros">Si no vas a la UNAM</h2>
<p>El IPN, la UAM y las universidades estatales piden en su convocatoria el certificado de bachillerato y un examen de admisión; algunas toman en cuenta el promedio para desempatar o para becas. Cada convocatoria sale en su sitio oficial y cambia cada año, así que léela completa. Lo que sí es común a casi todas: necesitas haber acreditado todas tus materias, sin adeudos, antes de la fecha de inscripción.</p>
'''

FAQ = [
    ('¿Cómo saco mi promedio general de bachillerato?', 'Suma todas tus calificaciones y divide entre cuántas son. Con 8.7, 9.1, 8.4, 9.0 y 8.8 la suma es 44.0 y el promedio 8.80.'),
    ('¿Con qué promedio tengo pase reglamentado a la UNAM?', 'Con 7 como mínimo, si eres egresado de la ENP o del CCH y terminaste en máximo 4 años (art. 8 del Reglamento General de Inscripciones). La carrera que te toque depende de tu promedio y de la demanda.'),
    ('¿Qué pasa si tengo 9 de promedio en la UNAM?', 'Si terminaste la ENP o el CCH en 3 años con promedio mínimo de 9, el artículo 9 te da ingreso a la carrera y plantel de tu preferencia.'),
    ('¿Cuánto necesito en el último semestre para tener 9?', 'Multiplica 9 por 6 (54), resta la suma de tus cinco semestres y el resultado es lo que necesitas. Con 8.7, 9.1, 8.4, 9.0 y 8.8 (suma 44.0) necesitas un 10.'),
    ('¿Cuál es la calificación mínima aprobatoria en prepa?', 'En general 6, en escala de 0 a 10. El Colegio de Bachilleres, por ejemplo, anota las calificaciones finales del 5 al 10 y fija el 6 como mínima aprobatoria (art. 78 de su reglamento de alumnos).'),
    ('¿El promedio se redondea?', 'Depende del reglamento de tu escuela. 8.96 truncado es 8.9 y redondeado es 9.0. Revisa el número que aparece en tu historial académico oficial y planea con el truncado.'),
    ('¿Es lo mismo promediar semestres que materias?', 'No siempre. Un semestre de 10 materias con 9 y otro de 6 materias con 7 dan 8.00 por semestres, pero 8.25 por materias. Usa el campo por materia para acercarte al promedio del certificado.'),
    ('¿Puedo entrar a la UNAM desde una prepa que no es de la UNAM?', 'Sí, por concurso de selección: necesitas promedio mínimo de 7 y aprobar el examen (arts. 2 y 8). El reglamento dice que siempre se mantiene una oferta para egresados de bachilleratos externos.'),
    ('¿Qué pasa si tardé más de 4 años en terminar la Prepa o el CCH?', 'Con promedio mínimo de 7 puedes ingresar a la licenciatura, pero mediante concurso de selección, no por pase reglamentado (art. 10).'),
    ('¿Por qué la calculadora no tomó una de mis calificaciones?', 'Porque estaba fuera de la escala de 0 a 10, por ejemplo 87 en lugar de 8.7. Corrígela y se suma al promedio.'),
]

art += '<h2 id="faq" style="margin-top:22px">Preguntas frecuentes</h2>' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + f'''
<p class="note">Fuentes (consultadas el {CHK}): <a href="https://web.siia.unam.mx/ods-unam/archivosLegislacion/10%20Reglamento%20General%20Inscripciones.pdf" rel="nofollow">UNAM – Reglamento General de Inscripciones (arts. 2, 8, 9 y 10; última reforma publicada en Gaceta UNAM el 30 de julio de 2015)</a>; <a href="https://repositorio.dgae.unam.mx/pdfs/Pase2026_ENP.pdf" rel="nofollow">DGAE UNAM – Pase reglamentado 2026, ENP</a>; <a href="https://www.gob.mx/cms/uploads/attachment/file/493918/Reglamento_general_de_los_alumnos_del_Colegio_de_Bachilleres.pdf" rel="nofollow">Colegio de Bachilleres – Reglamento general de los alumnos (arts. 78 y 85)</a>. Los ejemplos se calcularon con la fórmula de esta calculadora. Es una guía: el promedio oficial es el de tu historial académico.</p>'''

TITLE = 'Calculadora de promedio de bachillerato 2026 – UNAM pase con 7 y 9'
DESC = 'Saca tu promedio de prepa por semestres o materias (escala 0–10), cuánto te falta para 7, 8 o 9 y qué pide la UNAM: pase reglamentado con 7, preferencia con 9.'
SUM = '<b>Respuesta corta:</b> el promedio es la suma de tus calificaciones entre cuántas son; 8.7, 9.1, 8.4, 9.0 y 8.8 dan <b>8.80</b>, y para cerrar con 9 necesitarías un 10 en sexto. En la UNAM, egresados de ENP o CCH en máximo 4 años tienen pase reglamentado con <b>7</b>, y con <b>9</b> en 3 años eligen carrera y plantel (Reglamento General de Inscripciones, arts. 8 y 9).'

if __name__ == '__main__':
    print(EX, NEED, sem_avg, mat_avg)
    sp = '/home/claude/honglifecalc/build/summaries.json'
    sm = json.load(open(sp, encoding='utf-8')); sm[P] = SUM
    json.dump(sm, open(sp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    out = build(P, TITLE, DESC, art, FAQ, form=form, calc=calc)
    add_top(out, [('Por', 'Calculadoras Hong Life'), ('Revisado', CHK), ('Fuentes', 'UNAM, DGAE, Colegio de Bachilleres')],
            [('form', 'Calculadora'), ('respuesta', 'Respuesta corta'), ('ejemplos', 'Ejemplos'), ('falta', 'Cuánto te falta'),
             ('unam', 'Pase reglamentado UNAM'), ('escala', 'Escala de calificaciones'), ('materias', 'Semestres o materias'),
             ('redondeo', 'Truncar o redondear'), ('errores', 'Errores comunes'), ('otros', 'Si no vas a la UNAM'), ('faq', 'Preguntas frecuentes')],
            'En esta página', ('#examples', 'es'))
    print(out)
