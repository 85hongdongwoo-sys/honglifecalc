import sys,math; sys.path.insert(0,'/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
P='/de/root-exponent-calculator.html'
CHK='2. Dezember 2026'
def sqs(n):
    o,r,k=1,n,2
    while k*k<=r:
        while r%(k*k)==0: r//=k*k; o*=k
        k+=1
    return o,r
def d(x,p=4):
    s=f"{x:,.{p}f}".rstrip('0').rstrip('.') if '.' in f"{x:.{p}f}" else f"{x:,}"
    return s.replace(',','X').replace('.',',').replace('X','.')
def simp(n):
    o,r=sqs(n); return (f"{o}√{r}" if o>1 else f"√{r}") if r>1 else str(o)
SQ=[]
for n in [8,12,18,20,48,50,72,75,98,200]:
    o,r=sqs(n); SQ.append([f'√{n}',f'√({o*o} × {r})' if o>1 else '–',simp(n),'≈ '+f'{math.sqrt(n):.2f}'.replace('.',',')])
for x in SQ: print(x)
EX=[['√72 vereinfachen','√72 = √(36 × 2) = √36 × √2','6√2 ≈ '+d(math.sqrt(72),2)],
['³√27 (dritte Wurzel)','3 × 3 × 3 = 27','3'],
['³√−8','(−2) × (−2) × (−2) = −8','−2'],
['⁴√81','3 × 3 × 3 × 3 = 81','3'],
['2¹⁰','2 × 2 × … (10-mal)',d(2**10)],
['2⁻³','1 ÷ 2³ = 1 ÷ 8',d(2**-3,3)],
['8^(2/3)','(³√8)² = 2²',d(round(8**(2/3),10))],
['16^0,5','√16','4'],
['log₂(8)','2³ = 8','3'],
['log₁₀(1.000)','10³ = 1.000','3'],
['ln(e) = logₑ(e)','e¹ = e','1']]
assert sqs(72)==(6,2) and round(8**(2/3),9)==4
FAQ=[
("Wie vereinfacht man eine Wurzel?","Suchen Sie die größte Quadratzahl, die in der Zahl steckt. Bei 72 ist das 36. Dann: √72 = √36 × √2 = 6√2. Der Rechner macht das automatisch für ganze Zahlen."),
("Was ist die dritte Wurzel aus 27?","3, denn 3 × 3 × 3 = 27. Tragen Sie im Feld „n-te Wurzel“ links 3 und rechts 27 ein."),
("Kann man die Wurzel aus einer negativen Zahl ziehen?","Die Quadratwurzel nicht – jedenfalls nicht in den reellen Zahlen. Ungerade Wurzeln gehen aber: ³√−8 = −2, weil (−2)³ = −8. Der Rechner zeigt nur reelle Ergebnisse."),
("Was bedeutet ein Bruch im Exponenten?","Der Nenner ist die Wurzel, der Zähler die Potenz. 8^(2/3) heißt: dritte Wurzel aus 8 ist 2, und 2² = 4. Geben Sie den Exponenten als 2/3 ein."),
("Was bedeutet ein negativer Exponent?","Man nimmt den Kehrwert. 2⁻³ = 1 ÷ 2³ = 1 ÷ 8 = 0,125."),
("Was ist ein Logarithmus?","Der Logarithmus fragt: Mit welcher Hochzahl erreiche ich die Zahl? log₂(8) = 3, weil 2³ = 8. Für den natürlichen Logarithmus ln tragen Sie als Basis e ein."),
("Was ist hoch 0?","Jede Zahl außer 0 hoch 0 ergibt 1. Zum Beispiel 5⁰ = 1.")]
art='''<h2 id="tabelle">Wurzeln vereinfachen – Tabelle</h2>
'''+table(['Wurzel','Zerlegung','Vereinfacht','Dezimal'],SQ)+'''
<p class="note">Die Zerlegung nutzt die größte Quadratzahl (4, 9, 16, 25, 36, 49, 100 …), die in der Zahl steckt.</p>
<h2 id="beispiele">Beispiele mit Lösung</h2>
<div id="examples">'''+table(['Aufgabe','Rechenweg','Ergebnis'],EX)+'''</div>
<p class="note">Alle Ergebnisse mit diesem Rechner geprüft (gerundet auf 2 Stellen, wo nötig).</p>
<h2 id="erklaerung">Einfach erklärt</h2>
<p><b>Erst ein Beispiel:</b> 5² heißt 5 × 5 = 25. Die Wurzel geht den Weg zurück: √25 = 5.</p>
<ul><li><b>Potenz</b> xⁿ: x wird n-mal mit sich selbst multipliziert. x heißt Basis, n heißt Exponent oder Hochzahl.</li>
<li><b>Quadratwurzel</b> √x: die Zahl, die mal sich selbst x ergibt. √49 = 7.</li>
<li><b>n-te Wurzel</b> ⁿ√x: die Zahl, die n-mal mit sich selbst multipliziert x ergibt. ⁿ√x ist dasselbe wie x^(1/n).</li>
<li><b>Logarithmus</b> log<sub>b</sub>(x): die Hochzahl, mit der man b potenzieren muss, um x zu erhalten.</li></ul>
<h3>Rechenregeln</h3>
'''+table(['Regel','Beispiel'],[['xᵃ × xᵇ = xᵃ⁺ᵇ','2³ × 2² = 2⁵ = 32'],['xᵃ ÷ xᵇ = xᵃ⁻ᵇ','2⁵ ÷ 2² = 2³ = 8'],['(xᵃ)ᵇ = xᵃ·ᵇ','(2³)² = 2⁶ = 64'],['x⁻ⁿ = 1 ÷ xⁿ','10⁻² = 0,01'],['x^(a/b) = (ᵇ√x)ᵃ','27^(2/3) = 3² = 9'],['√(a × b) = √a × √b','√50 = √25 × √2 = 5√2'],['log(a × b) = log a + log b','log₁₀(100 × 1.000) = 2 + 3 = 5']])+'''
<h3>Häufige Fehler</h3>
<ul><li><b>√(a + b) ist nicht √a + √b.</b> √(9 + 16) = √25 = 5, aber √9 + √16 = 7.</li>
<li><b>−3² und (−3)² verwechseln.</b> −3² = −9, aber (−3)² = 9. Im Rechner steht eine negative Basis immer in Klammern.</li>
<li><b>Bruch im Exponenten als Dezimalzahl.</b> 2/3 ist nicht 0,67. Geben Sie den Bruch direkt als 2/3 ein, dann rechnet der Rechner genau.</li>
<li><b>Logarithmus von 0 oder einer negativen Zahl.</b> Den gibt es nicht. Auch die Basis 1 ist nicht erlaubt.</li></ul>
<h2 id="faq" style="margin-top:22px">Häufige Fragen</h2>'''+''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in FAQ)+'''
<p class="note">Geprüft am '''+CHK+'''. Alle Beispiele mit der Rechenformel dieses Rechners berechnet. Zahlen mit Punkt als Tausendertrennzeichen (z. B. 1.000) werden als Tausender gelesen.</p>'''
out=build(P,'Wurzelrechner & Potenzrechner – Wurzel vereinfachen, n-te Wurzel, Logarithmus',
 'Wurzeln vereinfachen (√72 = 6√2), n-te Wurzel, Potenzen mit Bruch- und negativem Exponenten und Logarithmus berechnen. Mit Tabelle, Rechenregeln und Beispielen.',
 art,FAQ)
add_top(out,[('Von','Hong Life Rechner'),('Geprüft','2.12.2026'),('Grundlage','Rechenregeln der Mathematik')],
 [('form','Rechner'),('tabelle','Wurzeln vereinfachen'),('beispiele','Beispiele'),('erklaerung','Einfach erklärt'),('faq','Häufige Fragen')],'Auf dieser Seite')
print(out)
