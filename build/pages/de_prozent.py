import sys,re; sys.path.insert(0,'/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
P='/de/percentage-calculator.html'
CHK='5. Dezember 2026'
S='/tmp/hl_orig'+P
orig=open(S,encoding='utf-8').read()
form0=re.search(r'<form class="card" id="form".*?</form>',orig,re.S).group(0)
form=(form0.replace('value="59.90"','value="59,90"')
      .replace('</form>','<div class="pr"><h3>Mehrwertsteuer: netto ↔ brutto</h3><div class="row2"><span>Betrag</span><input id="a5" inputmode="decimal" value="100"><span>MwSt %</span><input id="b5" inputmode="decimal" value="19" style="max-width:90px"></div><small class="f">Steuersätze in Deutschland: 19 % (Regelsatz) oder 7 % (ermäßigt).</small></div></form>'))
calc='''function calc(){const r=[],M=x=>F(Math.round(+(x*100).toPrecision(12))/100);
  const a1=P($('a1').value),b1=P($('b1').value);if(isFinite(a1)&&isFinite(b1))r.push([F(a1)+'% '+L.of+' '+F(b1),F(b1*a1/100),'t']);
  const a2=P($('a2').value),b2=P($('b2').value);if(isFinite(a2)&&isFinite(b2)&&b2)r.push([F(a2)+' / '+F(b2),F(a2/b2*100)+'%','t']);
  const a3=P($('a3').value),b3=P($('b3').value);if(isFinite(a3)&&isFinite(b3)&&a3){const c=(b3-a3)/Math.abs(a3)*100;r.push([F(a3)+' → '+F(b3),(c>0?'+':'')+F(c)+'% ('+(c>=0?L.up:L.down)+')','t'])}
  const a4=P($('a4').value),b4=P($('b4').value);if(isFinite(a4)&&isFinite(b4)){r.push([L.final,M(a4*(1-b4/100)),'t']);r.push([L.saved,M(a4*b4/100)])}
  const a5=P(($('a5')||{}).value),b5=P(($('b5')||{}).value);if(isFinite(a5)&&isFinite(b5)&&b5>-100){r.push(['Netto '+F(a5)+' + '+F(b5)+' % MwSt = brutto',M(a5*(1+b5/100)),'t']);r.push(['Darauf entfallende MwSt',M(a5*b5/100)]);r.push(['Brutto '+F(a5)+' → netto',M(a5/(1+b5/100))]);r.push(['Im Bruttobetrag enthaltene MwSt',M(a5-a5/(1+b5/100))])}
  return big(L.res,r.length?r[0][1]:'—',r.length?r[0][0]:'')+kv(r)}'''
def f(x,d=2):
    x=round(x+1e-9,d); s=f"{x:,.{d}f}".replace(',','X').replace('.',',').replace('X','.')
    return s[:-3] if s.endswith(',00') else s
EX=[('Wie viel sind 20 % von 150?','150 × 20 : 100',f(150*20/100)),
('Wie viel Prozent sind 45 von 180?','45 : 180 × 100',f(45/180*100)+' %'),
('Gehalt steigt von 3.500 € auf 3.800 € – um wie viel Prozent?','(3.800 − 3.500) : 3.500 × 100','+'+f((3800-3500)/3500*100)+' %'),
('59,90 € mit 25 % Rabatt','59,90 × (1 − 0,25)',f(59.9*0.75)+' €'),
('1.000 € netto + 19 % MwSt','1.000 × 1,19',f(1000*1.19)+' € brutto'),
('249 € brutto (19 %) – wie viel netto?','249 : 1,19',f(249/1.19)+' € netto'),
('2,14 € brutto (7 %) – wie viel MwSt steckt darin?','2,14 − 2,14 : 1,07',f(2.14-2.14/1.07)+' €')]
for e in EX: print(e)
FAQ=[
("Wie rechnet man Prozent von einer Zahl aus?","Zahl mal Prozentsatz, geteilt durch 100. Beispiel: 20 % von 150 = 150 × 20 : 100 = 30. Schneller: 20 % ist 0,2, also 150 × 0,2 = 30."),
("Wie rechne ich aus, wie viel Prozent eine Zahl von einer anderen ist?","Teilen Sie den Teil durch das Ganze und nehmen Sie mal 100. 45 von 180 = 45 : 180 × 100 = 25 %."),
("Wie berechne ich eine prozentuale Steigerung?","Ziehen Sie den alten Wert vom neuen ab, teilen Sie durch den alten Wert und nehmen Sie mal 100. Gehalt von 3.500 € auf 3.800 €: 300 : 3.500 × 100 = 8,57 % mehr."),
("Wie rechne ich von netto auf brutto?","Netto mal 1,19 beim Regelsatz von 19 % (mal 1,07 beim ermäßigten Satz von 7 %). 1.000 € netto sind 1.190 € brutto."),
("Wie rechne ich von brutto auf netto?","Brutto geteilt durch 1,19 (bei 7 %: geteilt durch 1,07). 249 € brutto sind 209,24 € netto, die Mehrwertsteuer ist 39,76 €. Ziehen Sie nicht einfach 19 % ab: 249 − 19 % = 201,69 € wäre falsch."),
("Welche Mehrwertsteuersätze gibt es in Deutschland?","Der Regelsatz ist 19 %. Ermäßigt sind 7 %, zum Beispiel für viele Lebensmittel, Bücher und Zeitungen, Hotelübernachtungen, den Nahverkehr bis 50 km und Speisen im Restaurant (Getränke dort 19 %). Für bestimmte Solaranlagen gilt 0 %."),
("Sind +20 % und danach −20 % wieder der Ausgangswert?","Nein: 100 → 120 → 96. Die zweite Änderung bezieht sich auf den größeren Wert 120, darum bleiben 4 % weniger übrig."),
("Was ist ein Prozentpunkt?","Der Abstand zwischen zwei Prozentwerten. Steigt ein Zins von 2 % auf 3 %, ist er um 1 Prozentpunkt gestiegen – aber um 50 % im Verhältnis.")]
art='''<h2 id="beispiele">Beispiele mit Ergebnis</h2>
<div id="examples">'''+table(['Frage','Rechnung','Ergebnis'],[list(e) for e in EX])+'''</div>
<p class="note">Mit den Formeln dieses Rechners berechnet, auf 2 Nachkommastellen gerundet.</p>
<h2 id="mwst">Mehrwertsteuer in Deutschland</h2>
<p>Die <b>Mehrwertsteuer</b> (offiziell Umsatzsteuer) ist die Steuer, die im Kaufpreis steckt. <b>Netto</b> ist der Preis ohne Steuer, <b>brutto</b> der Preis mit Steuer – den zahlen Sie an der Kasse.</p>
'''+table(['Satz','Wofür (Auswahl)','Netto → brutto','Brutto → netto'],[
['19 %','Regelsatz – die meisten Waren und Dienstleistungen, auch Getränke im Restaurant','× 1,19',': 1,19'],
['7 %','Ermäßigt – Waren aus Anlage 2 zum UStG (z. B. Milch, Backwaren, Bücher und Zeitungen), Restaurant- und Verpflegungsdienstleistungen ohne Getränke, Hotelübernachtungen, Nahverkehr innerhalb einer Gemeinde oder bis 50 km','× 1,07',': 1,07'],
['0 %','Lieferung bestimmter Solarmodule an Betreiber von Photovoltaikanlagen','× 1',': 1']])+'''
<p class="note">Genaue Abgrenzung: § 12 Umsatzsteuergesetz und Anlage 2. Im Zweifel entscheidet das Finanzamt.</p>
<h2 id="formeln">Prozentrechnung – Schritt für Schritt</h2>
<p><b>Zuerst ein Beispiel:</b> Wie viel sind 20 % von 150? 20 % ist 20 von 100, also 0,2. Dann 150 × 0,2 = <b>30</b>.</p>
<p>In der Schule heißen die drei Größen so: <b>Grundwert</b> (das Ganze, hier 150), <b>Prozentsatz</b> (20 %) und <b>Prozentwert</b> (der Anteil, hier 30).</p>
<ul><li><b>Prozentwert</b> = Grundwert × Prozentsatz : 100.</li>
<li><b>Prozentsatz</b> = Prozentwert : Grundwert × 100.</li>
<li><b>Grundwert</b> = Prozentwert : Prozentsatz × 100. Beispiel: 30 sind 20 % von 30 : 20 × 100 = 150.</li>
<li><b>Veränderung in %</b> = (neu − alt) : alt × 100. Ein Minus bedeutet Rückgang.</li>
<li><b>Preis nach Rabatt</b> = Preis × (1 − Rabatt : 100).</li>
<li><b>Brutto</b> = netto × (1 + MwSt : 100). <b>Netto</b> = brutto : (1 + MwSt : 100).</li></ul>
<h3>Häufige Fehler</h3>
<ul><li><b>MwSt vom Bruttopreis abziehen.</b> Die Steuer wird auf den Nettopreis gerechnet. Vom Bruttopreis kommen Sie nur mit „: 1,19“ zurück, nicht mit „− 19 %“.</li>
<li><b>Rabatte addieren.</b> 20 % und dann noch 10 % sind nicht 30 %, sondern 28 %: 0,8 × 0,9 = 0,72.</li>
<li><b>Prozent und Prozentpunkte verwechseln.</b> Von 2 % auf 3 % sind +1 Prozentpunkt, aber +50 %.</li>
<li><b>Komma und Punkt.</b> Tippen Sie Dezimalstellen mit Komma (59,90) und große Zahlen ohne Tausenderpunkt: 3500 statt 3.500.</li></ul>
<h2 id="faq" style="margin-top:22px">Häufige Fragen</h2>'''+''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in FAQ)+'''
<p class="note">Quellen (geprüft am '''+CHK+'''): <a href="https://www.gesetze-im-internet.de/ustg_1980/__12.html" rel="nofollow">§ 12 UStG – Steuersätze (gesetze-im-internet.de)</a>; <a href="https://www.gesetze-im-internet.de/ustg_1980/anlage_2.html" rel="nofollow">Anlage 2 zum UStG</a>. Beispiele mit diesem Rechner berechnet.</p>'''
out=build(P,'Prozentrechner – Prozent von, Prozentsatz, Rabatt und MwSt (19 %, 7 %)',
 'Prozent ausrechnen: Prozentwert, Prozentsatz, prozentuale Veränderung, Preis nach Rabatt und Mehrwertsteuer netto/brutto mit 19 % und 7 %. Mit Beispielen.',
 art,FAQ,form=form,calc=calc)
add_top(out,[('Von','Hong Life Rechner'),('Geprüft',CHK),('Quelle','§ 12 UStG')],
 [('form','Rechner'),('beispiele','Beispiele'),('mwst','Mehrwertsteuer'),('formeln','Schritt für Schritt'),('faq','Häufige Fragen')],'Auf dieser Seite')
print(out)
