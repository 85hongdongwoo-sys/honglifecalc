import sys; sys.path.insert(0,'/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
P='/de/scientific-calculator.html'
CHK='5. Dezember 2026'
R=lambda *a:list(a)
# Alle Ergebnisse am 5.12.2026 in diesem Rechner eingetippt (mit build/patch_sci_calc.py), Modus DEG, wenn nicht anders angegeben.
EX=[R('2^10 + sin(30)','2¹⁰ + sin 30°','1.024,5','Zuerst 2^10 = 1.024 und sin(30) = 0,5'),
    R('sqrt(16)+3^2','√16 + 3²','13','4 + 9'),
    R('2^3^2','2^(3²)','512','Potenzen von rechts nach links: 3² = 9, 2⁹ = 512'),
    R('-2^2','−(2²)','-4','Die Potenz kommt vor dem Minuszeichen'),
    R('(-2)^2','(−2)²','4','Mit Klammern wird −2 quadriert'),
    R('10/4','10 : 4','2,5','Komma als Dezimalzeichen'),
    R('1,5*4','1,5 · 4','6','Sie dürfen ein Komma tippen'),
    R('2pi','2π','6,2831853072','Ohne Malzeichen wird multipliziert')]
FN=[R('sin(30)','Sinus von 30°','0,5'),R('cos(60)','Kosinus von 60°','0,5'),R('tan(45)','Tangens von 45°','1'),
    R('cos(90)','Kosinus von 90°','0'),R('asin(0,5)','Welcher Winkel hat den Sinus 0,5?','30 (Grad)'),
    R('log(1000)','Logarithmus zur Basis 10','3'),R('ln(e)','natürlicher Logarithmus','1'),R('logb(2;8)','Logarithmus zur Basis 2','3'),
    R('sqrt(2)','Quadratwurzel','1,4142135624'),R('root(3;27)','dritte Wurzel (Kubikwurzel)','3'),
    R('5!','Fakultät: 5 · 4 · 3 · 2 · 1','120'),R('nCr(5;2)','Kombinationen: 2 aus 5 ohne Reihenfolge','10'),R('nPr(5;2)','Variationen: 2 aus 5 mit Reihenfolge','20'),
    R('200*15%','15 Prozent von 200','30')]
FAQ=[
("Warum ergibt sin(30) nicht 0,5?","Dann steht der Rechner auf <b>RAD</b> (Bogenmaß). Im Bogenmaß bedeutet 30 dreißig Radiant, und sin(30) = −0,988. Wählen Sie <b>DEG</b> für Grad: sin(30) = 0,5. In der Schule rechnet man fast immer in Grad."),
("Was ist der Unterschied zwischen DEG und RAD?","Es sind zwei Arten, einen Winkel zu messen. <b>DEG</b> = Grad: Ein voller Kreis hat 360°. <b>RAD</b> = Bogenmaß: Ein voller Kreis ist 2π ≈ 6,28. 180° sind genau π. Im RAD-Modus gilt sin(pi/2) = 1, so wie sin(90) im DEG-Modus."),
("Wie berechnet man eine Wurzel?","Quadratwurzel: sqrt(2) oder die Taste √, Ergebnis 1,4142135624. Andere Wurzeln: root(n;x), also root(3;27) = 3 (dritte Wurzel). Es geht auch als Potenz: 27^(1/3) = 3."),
("Was ist der Unterschied zwischen log und ln?","log ist der Logarithmus zur Basis 10 (Zehnerlogarithmus, lg): log(1000) = 3, denn 10³ = 1000. ln nutzt die Basis e (≈ 2,718): ln(e) = 1. Für eine andere Basis tippen Sie logb(Basis;Zahl): logb(2;8) = 3, denn 2³ = 8."),
("Warum ist −2^2 gleich −4?","Die Potenz wird vor dem Minuszeichen berechnet, wie in der Mathematik üblich: −2² = −(2 · 2) = −4. Für „minus zwei zum Quadrat“ setzen Sie Klammern: (−2)^2 = 4."),
("Warum zeigt tan(90) kein Ergebnis?","Den Tangens von 90° gibt es nicht: tan = sin : cos, und cos(90°) = 0. Durch 0 kann man nicht teilen. Der Rechner zeigt dann einen Strich (—)."),
("Tippe ich ein Komma oder einen Punkt?","Beides geht: 1,5 und 1.5 sind dasselbe. Bei Funktionen mit zwei Zahlen trennen Sie die Zahlen mit einem Semikolon, zum Beispiel root(3;27) oder nCr(5;2)."),
("Wie rechnet man eine Fakultät aus?","Zahl eingeben, dann ! : 5! = 5 · 4 · 3 · 2 · 1 = 120. Das geht nur mit ganzen Zahlen ab 0 (0! = 1)."),
]
art='''<h2 id="ex">Beispiele</h2>
<div id="examples">'''+table(['Eingabe','Bedeutet','Ergebnis','Warum'],EX)+'''</div>
<p class="note">Alle Ergebnisse wurden am '''+CHK+''' in diesen Rechner eingetippt (Modus DEG).</p>
<h2 id="funktionen">Funktionen und was sie tun</h2>
'''+table(['Eingabe','Was es ist','Ergebnis'],FN)+'''
<h2 id="reihenfolge">In welcher Reihenfolge rechnet der Rechner?</h2>
<p><b>Zuerst ein Beispiel:</b> 2^10 + sin(30). Der Rechner rechnet erst 2^10 = 1.024 und sin(30) = 0,5. Danach addiert er: <b>1.024,5</b>.</p>
<ol><li><b>Klammern</b> zuerst.</li>
<li><b>Funktionen</b> (sin, log, sqrt …), <b>Fakultät</b> (!) und <b>Prozent</b> (%).</li>
<li><b>Potenzen</b> (^), von rechts nach links: 2^3^2 = 2^9 = 512.</li>
<li><b>Punktrechnung</b> (· und :), von links nach rechts.</li>
<li><b>Strichrechnung</b> (+ und −), von links nach rechts.</li></ol>
<p>Merksatz aus dem Unterricht: <b>Klammer vor Potenz vor Punkt vor Strich.</b></p>
<h2 id="wissen">Gut zu wissen</h2>
<ul><li><b>Trigonometrie</b> = Rechnen mit Winkeln (sin, cos, tan). Wählen Sie vorher <b>DEG</b> (Grad) oder <b>RAD</b> (Bogenmaß).</li>
<li><b>asin, acos, atan</b> rechnen rückwärts: vom Verhältnis zum Winkel. Auf vielen Schulrechnern heißen sie sin⁻¹, cos⁻¹, tan⁻¹. asin(0,5) = 30°.</li>
<li><b>π und e</b> haben eigene Tasten. Tippen Sie 2pi für 2 · π; vor Klammern, π, e und Funktionen darf das Malzeichen fehlen.</li>
<li><b>%</b> teilt durch 100: 15% = 0,15. Also 200*15% = 30.</li>
<li><b>Große Zahlen</b> schreiben Sie mit e: 1e3 = 1.000. Sehr große oder kleine Ergebnisse erscheinen ebenso, zum Beispiel 1e+15.</li>
<li><b>Verlauf.</b> Mit = oder Enter wird eine Rechnung gespeichert. Ein Klick auf eine Zeile holt sie zurück. Die Liste bleibt nur in Ihrem eigenen Browser.</li></ul>
<h3>Typische Fehler</h3>
<ul><li><b>Falscher Winkelmodus.</b> sin(30) = −0,988 heißt: Sie sind im RAD-Modus.</li>
<li><b>Klammer vergessen.</b> sqrt(16)+9 = 13, aber sqrt(16+9) = 5.</li>
<li><b>Minus und Potenz.</b> −2^2 = −4; für 4 schreiben Sie (−2)^2.</li>
<li><b>Teilen durch 0</b> und die Wurzel aus einer negativen Zahl ergeben einen Strich (—).</li></ul>
<h2 id="faq" style="margin-top:22px">Häufige Fragen</h2>'''+''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in FAQ)+'''
<p class="note">Geprüft am '''+CHK+'''. Rechenregeln und Definitionen aus der Schulmathematik; alle Beispiele in diesen Rechner eingetippt.</p>'''
out=build(P,'Wissenschaftlicher Taschenrechner online – sin, cos, tan, log, Wurzel',
 'Kostenloser wissenschaftlicher Taschenrechner: sin, cos, tan in Grad oder Bogenmaß, log und ln, Wurzeln, Potenzen und Fakultät. Mit Beispielen und Rechenregeln.',
 art,FAQ)
add_top(out,[('Von','Hong Life Rechner'),('Geprüft',CHK),('Methode','in diesen Rechner eingetippt')],
 [('form','Rechner'),('ex','Beispiele'),('funktionen','Funktionen'),('reihenfolge','Rechenreihenfolge'),('wissen','Gut zu wissen'),('faq','Häufige Fragen')],'Auf dieser Seite')
print(out)
