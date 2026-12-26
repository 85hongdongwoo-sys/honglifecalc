import sys; sys.path.insert(0,'/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
P='/de/gehaltserhoehung-rechner.html'
def e(x,d=2):
    s=f"{x:,.{d}f}".replace(',','X').replace('.',',').replace('X','.'); return s+' €'
# Werte mit netto() dieser Seite (de.js 2026 + Steuerklasse-V-Korrektur) berechnet, node /tmp/t/de.js
R=[(3000,5,'I',2054.42,2138.79,84.38),(4000,3,'I',2605.50,2669.90,64.40),(4000,5,'I',2605.50,2712.58,107.08),(5000,5,'I',3130.08,3257.13,127.04),
   (6000,5,'I',3641.57,3806.52,164.95),(4000,5,'III',2928.17,3045.83,117.67),(4000,5,'V',2185.08,2274.50,89.42)]
EX=[[e(b,0),f'{p} %',k,e(b*p/100),e(a),e(n),'<b>'+e(d)+'</b>',f'{d/(b*p/100)*100:.0f} %'.replace('.',',')] for b,p,k,a,n,d in R]
TAB=[['Grundfreibetrag','12.348 €'],['Spitzensteuersatz 42 % ab zu versteuerndem Einkommen','69.879 €'],['Reichensteuer 45 % ab','277.826 €'],
['Soli-Freigrenze (Lohnsteuer pro Jahr)','20.350 € (Splitting 40.700 €)'],['Rentenversicherung','18,6 % (Arbeitnehmer 9,3 %)'],['Arbeitslosenversicherung','2,6 % (Arbeitnehmer 1,3 %)'],
['Krankenversicherung','14,6 % + Ø-Zusatzbeitrag 2,9 %, je zur Hälfte'],['Pflegeversicherung','3,6 % (+ 0,6 % ohne Kinder ab 23)'],
['Beitragsbemessungsgrenze Rente/Arbeitslosen','8.450 € im Monat'],['Beitragsbemessungsgrenze Kranken/Pflege','5.812,50 € im Monat']]
FAQ=[
("Wie viel netto bringen 5 % mehr bei 4.000 € brutto?","In Steuerklasse I ohne Kinder etwa <b>107 € mehr netto</b> im Monat. Von 200 € brutto mehr bleiben also rund 54 %. In Steuerklasse III sind es etwa 118 €, in Steuerklasse V etwa 89 €."),
("Warum kommt von der Gehaltserhöhung so wenig an?","Auf jeden zusätzlichen Euro zahlen Sie Ihren Grenzsteuersatz plus rund 21 % Sozialabgaben. Der Grenzsteuersatz ist der Steuersatz auf den letzten verdienten Euro. Bei 4.000 € brutto liegt er schon bei etwa 30 %."),
("Kann ich durch eine Gehaltserhöhung weniger netto haben?","Nein, nicht bei der Lohnsteuer. Der Steuertarif steigt stufenlos, es wird nie der ganze Lohn höher besteuert. Weniger kann es nur werden, wenn Sozialleistungen wie Wohngeld wegfallen."),
("Ab wann bleibt mehr von der Erhöhung übrig?","Über der Beitragsbemessungsgrenze. Ab 5.812,50 € brutto im Monat zahlen Sie auf den Teil darüber keine Kranken- und Pflegeversicherung mehr. Bei 6.000 € bleiben von 5 % mehr etwa 55 %."),
("Welche Gehaltserhöhung ist üblich?","Das hängt von Branche und Tarifvertrag ab. Rechnen Sie im Rechner mehrere Prozentsätze durch, z. B. 3 %, 5 % und 10 %. Wichtig für die Kaufkraft ist auch die Inflation."),
("Rechnet der Rechner mit Kirchensteuer?","Nein. Mit Kirchensteuer (8 % oder 9 % der Lohnsteuer) bleibt etwas weniger übrig. Bei 4.000 € und 5 % Erhöhung sind das nur wenige Euro im Monat.")]
art='''<h2 id="ex">Beispiele: so viel kommt netto an</h2>
<div id="examples">'''+table(['Brutto / Monat','Erhöhung','Steuerklasse','Mehr brutto','Netto vorher','Netto nachher','Mehr netto','Davon bleiben'],EX)+'''</div>
<p class="note">Mit der Formel dieses Rechners berechnet: Werte 2026, keine Kinder, keine Kirchensteuer, Ø-Zusatzbeitrag 2,9 %.</p>
<h2 id="werte">Werte 2026, mit denen gerechnet wird</h2>
'''+table(['Wert','2026'],TAB)+'''
<h2 id="so">So wird gerechnet</h2>
<p><b>Erst das Beispiel:</b> Lena verdient 4.000 € brutto im Monat, Steuerklasse I. Sie bekommt 5 % mehr, also 200 €.</p>
<ol><li>Neues Brutto: 4.200 € im Monat.</li>
<li>Der Rechner bestimmt das Netto zweimal: einmal für 4.000 €, einmal für 4.200 €.</li>
<li>Netto vorher 2.605,50 €, nachher 2.712,58 €.</li>
<li>Differenz: <b>107,08 € mehr netto</b>. Von den 200 € gehen rund 44 € an die Sozialversicherungen und rund 49 € an Lohnsteuer.</li></ol>
<ul><li><b>Lohnsteuer</b>: wird nach dem Steuertarif 2026 (§ 32a EStG) berechnet. Steuerklasse V nutzt das amtliche Verfahren nach § 39b EStG.</li>
<li><b>Sozialabgaben</b>: rund 21 % vom Brutto für Rente, Arbeitslosen-, Kranken- und Pflegeversicherung. Nur bis zu den Beitragsbemessungsgrenzen.</li>
<li><b>Steuerklasse</b>: I für Ledige, II für Alleinerziehende, III/V oder IV/IV für Verheiratete.</li></ul>
<h3>Tipps</h3>
<ul><li><b>Jahresbrutto vergleichen.</b> Eine Erhöhung von 200 € im Monat sind 2.400 € im Jahr – netto etwa 1.285 €.</li>
<li><b>Steuerfreie Extras prüfen.</b> Statt mehr Gehalt können Arbeitgeber manche Leistungen steuerfrei geben, z. B. ein Jobticket. Fragen Sie nach.</li>
<li><b>Steuerklasse V:</b> Hier wirkt die Erhöhung im Monat schwächer. Bei der Steuererklärung wird mit dem Partner gemeinsam abgerechnet.</li></ul>
<h2 id="faq" style="margin-top:22px">Häufige Fragen</h2>'''+''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in FAQ)+'''
<p class="note">Quellen (geprüft am 2. Dezember 2026): <a href="https://www.ihk-muenchen.de/ihk/documents/Recht-Steuern/Steuerrecht/Einkommensteuer/2025-11-12-PAP-2026-anlage-1.pdf" rel="nofollow">BMF – Programmablaufplan Lohnsteuer 2026 (Schreiben vom 12.11.2025)</a>; <a href="https://www.bmas.de/DE/Service/Presse/Pressemitteilungen/2025/sozialversicherungsrechengroessen-2026.html" rel="nofollow">BMAS – Sozialversicherungsrechengrößen 2026</a>; <a href="https://www.bundesgesundheitsministerium.de/beitraege" rel="nofollow">BMG – Beiträge, Ø-Zusatzbeitrag 2026</a>; <a href="https://www.bundesgesundheitsministerium.de/themen/pflege/online-ratgeber-pflege/die-pflegeversicherung/finanzierung" rel="nofollow">BMG – Pflegeversicherung, Beitragssatz</a>. Näherung, keine Steuerberatung.</p>'''
out=build(P,'Gehaltserhöhung-Rechner 2026 – wie viel mehr netto?',
 'Wie viel netto bringt eine Gehaltserhöhung 2026? 5 % mehr bei 4.000 € brutto sind in Steuerklasse I rund 107 € netto. Beispiele für Klasse I, III und V.',
 art,FAQ)
add_top(out,[('Von','Hong Life Rechner'),('Geprüft','2.12.2026'),('Quellen','BMF, BMAS, BMG')],
 [('form','Rechner'),('ex','Beispiele'),('werte','Werte 2026'),('so','So wird gerechnet'),('faq','Häufige Fragen')],'Auf dieser Seite',('#examples','de'))
print(out)
