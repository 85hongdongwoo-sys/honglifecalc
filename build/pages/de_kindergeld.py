import sys,math; sys.path.insert(0,'/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
P='/de/kindergeld-rechner.html'

form='''<form class="card" id="form" onsubmit="return false"><h2>Ihre Angaben</h2><label class="f"><span>Anzahl Kinder</span><input id="k" inputmode="decimal" value="2"></label><label class="f"><span>Zu versteuerndes Einkommen der Eltern (vor Kinderfreibeträgen)</span><input id="z" inputmode="decimal" value="95.000"><small>Bei Zusammenveranlagung das gemeinsame Einkommen, bei Einzelveranlagung Ihr eigenes. Steht im Steuerbescheid.</small></label><label class="f"><span>Veranlagung</span><select id="v"><option value="j" selected>Zusammenveranlagung (Ehe/Lebenspartnerschaft)</option><option value="e">Einzelveranlagung (ein Elternteil, halbe Freibeträge)</option></select></label></form>'''

calc='''function calc(){const k=Math.max(0,Math.round(num('k'))),z=num('z'),j=$('v').value=='j',f=j?TX.estSplit:TX.est,fb=(j?9756:4878)*k,kg=259*12*k,kgv=j?kg:kg/2,save=f(z)-f(Math.max(0,z-fb)),fbBetter=save>kgv;
 return big('Kindergeld im Jahr',eur(kg),eur(259*k)+' pro Monat · '+k+(k==1?' Kind':' Kinder'))+kv([['Kinderfreibeträge'+(j?'':' (Ihr Anteil)'),eur(fb)],['Steuerersparnis durch die Freibeträge',eur(save)],[j?'Kindergeld zum Vergleich':'Ihr halbes Kindergeld zum Vergleich',eur(kgv)],['Günstiger ist',fbBetter?'Kinderfreibetrag':'Kindergeld','t'],['Zusätzlicher Vorteil durch die Freibeträge',fbBetter?eur(save-kgv):'0 €']])+'<p class="note">Das Finanzamt prüft das automatisch (Günstigerprüfung). Sie bekommen immer das Kindergeld; nur wenn der Freibetrag mehr bringt, gibt es die Differenz über die Steuer zurück. Einkommensteuer 2026 nach § 32a EStG, ohne Soli und Kirchensteuer.</p>'}'''

def est(z):
    z=math.floor(max(0,z))
    if z<=12348:t=0
    elif z<=17799:y=(z-12348)/1e4;t=(914.51*y+1400)*y
    elif z<=69878:q=(z-17799)/1e4;t=(173.10*q+2397)*q+1034.87
    elif z<=277825:t=.42*z-11135.63
    else:t=.45*z-19470.38
    return math.floor(t)
sp=lambda z:2*est(z/2)
e=lambda x:f"{x:,.0f}".replace(',','.')+' €'
ex=[]
for k,z in [(1,60000),(1,95000),(2,80000),(2,95000),(2,120000),(3,150000)]:
    s=sp(z)-sp(z-9756*k); kg=3108*k; ex.append([str(k),e(z),e(kg),e(s),'Kinderfreibetrag' if s>kg else 'Kindergeld',e(max(0,s-kg))])
print(ex)
kgt=[[str(k),e(259*k),e(259*12*k)] for k in (1,2,3,4)]

FAQ=[
("Wie viel Kindergeld gibt es 2026?","<b>259 € pro Kind und Monat</b>, seit dem 1. Januar 2026. Das sind 4 € mehr als 2025. Der Betrag ist für jedes Kind gleich, egal ob erstes oder viertes Kind. Im Jahr sind das 3.108 € pro Kind."),
("Wie viel Kindergeld bekomme ich für 2 Kinder?","518 € im Monat (2 × 259 €), also 6.216 € im Jahr. Für 3 Kinder sind es 777 € im Monat."),
("Ab welchem Einkommen lohnt sich der Kinderfreibetrag?",f"Bei Zusammenveranlagung und einem Kind ab etwa <b>86.100 €</b> zu versteuerndem Einkommen, bei zwei Kindern ab etwa 91.000 € (Tarif 2026, ohne Soli und Kirchensteuer). Darunter ist das Kindergeld mehr wert. Beispiel: 2 Kinder, 120.000 €: Die Freibeträge sparen 7.198 € Steuer, das sind 982 € mehr als das Kindergeld."),
("Wie hoch ist der Kinderfreibetrag 2026?","3.414 € pro Elternteil (6.828 € für beide) plus 1.464 € pro Elternteil (2.928 € für beide) für Betreuung, Erziehung oder Ausbildung. Zusammen <b>9.756 € je Kind</b> bei Zusammenveranlagung."),
("Steigt das Kindergeld 2027?","Geplant ist es. Die Bundesregierung hat am 2. September 2026 einen Gesetzentwurf beschlossen: 267 € ab 2027 und 272 € ab 2028, die Freibeträge sollen 2027 auf 10.056 € je Kind steigen. Beschlossen ist das noch nicht (Stand 30.11.2026). Der Rechner nutzt deshalb die Werte für 2026."),
("Bis wann bekommt man Kindergeld?","Für jedes Kind bis zum 18. Geburtstag. Bis 21, wenn das Kind keine Arbeit hat und bei der Agentur für Arbeit arbeitsuchend gemeldet ist. Bis 25, solange es zur Schule geht, studiert, eine Ausbildung macht, auf einen Ausbildungsplatz wartet oder einen Freiwilligendienst leistet. Für Kinder mit einer Behinderung, die vor dem 25. Geburtstag eingetreten ist, gibt es keine Altersgrenze."),
("Wie lange kann man Kindergeld rückwirkend beantragen?","Nur für die letzten <b>6 Monate</b> vor dem Monat, in dem der Antrag bei der Familienkasse eingeht. Stellen Sie den Antrag deshalb gleich nach der Geburt."),
]

fig=[['Kindergeld','259 € pro Kind und Monat','seit 1.1.2026 (2025: 255 €)'],
     ['Kinderfreibetrag','3.414 € je Elternteil','6.828 € bei Zusammenveranlagung'],
     ['Freibetrag Betreuung, Erziehung, Ausbildung','1.464 € je Elternteil','2.928 € bei Zusammenveranlagung'],
     ['Freibeträge zusammen','4.878 € je Elternteil','<b>9.756 € je Kind</b> für beide Eltern'],
     ['Grundfreibetrag (Einkommensteuer)','12.348 €','24.696 € bei Zusammenveranlagung'],
     ['Kinderzuschlag (bei kleinem Einkommen)','bis 297 € pro Kind und Monat','inklusive 25 € Sofortzuschlag'],
     ['Rückwirkende Zahlung','höchstens 6 Monate','ab Eingang des Antrags gerechnet']]

art='''<h2 id="werte">Kindergeld 2026: alle Werte auf einen Blick</h2>
'''+table(['Leistung','Betrag 2026','Hinweis'],fig)+'''
<h3>Kindergeld nach Zahl der Kinder</h3>
'''+table(['Kinder','pro Monat','pro Jahr'],kgt)+'''
<h2 id="beispiele">Beispiele: Kindergeld oder Kinderfreibetrag?</h2>
<p>Alle Beispiele mit Zusammenveranlagung, Einkommensteuertarif 2026, ohne Solidaritätszuschlag und Kirchensteuer.</p>
<div id="examples">'''+table(['Kinder','zu versteuerndes Einkommen','Kindergeld im Jahr','Steuerersparnis durch Freibeträge','Günstiger','Vorteil zusätzlich'],ex)+'''</div>
<ul><li><b>1 Kind, 60.000 €:</b> Die Freibeträge sparen nur 2.668 € Steuer. Das Kindergeld (3.108 €) ist mehr wert.</li>
<li><b>2 Kinder, 95.000 €:</b> Fast gleich. Die Freibeträge bringen 6.354 €, also 138 € mehr als das Kindergeld.</li>
<li><b>2 Kinder, 120.000 €:</b> Die Freibeträge sparen 7.198 €. Sie bekommen 982 € extra über die Steuererklärung.</li></ul>

<h2 id="erklaerung">So funktioniert es – einfach erklärt</h2>
<p>Der Staat unterstützt Eltern auf zwei Wegen. Sie bekommen aber nie beides voll:</p>
<ul><li><b>Kindergeld</b>: Geld, das die Familienkasse jeden Monat überweist. 259 € pro Kind.</li>
<li><b>Kinderfreibetrag</b>: ein Betrag, der vom Einkommen abgezogen wird, bevor die Steuer berechnet wird. Weniger Einkommen heißt weniger Steuer.</li></ul>
<p>Bei der Steuererklärung rechnet das Finanzamt beides aus. Das nennt man <b>Günstigerprüfung</b>. Ist die Steuerersparnis durch den Freibetrag größer als das Kindergeld, bekommen Sie die Differenz. Ist sie kleiner, bleibt es beim Kindergeld. Sie müssen nichts wählen.</p>
<p><b>Rechenweg am Beispiel</b> (2 Kinder, 120.000 €): Freibeträge 2 × 9.756 € = 19.512 €. Steuer auf 120.000 € minus Steuer auf 100.488 € = 7.198 €. Kindergeld im Jahr: 6.216 €. Vorteil: 7.198 − 6.216 = <b>982 €</b>.</p>
<p><b>Einzelveranlagung:</b> Jeder Elternteil bekommt nur den halben Freibetrag (4.878 € je Kind). Verglichen wird er deshalb auch nur mit dem halben Kindergeld (1.554 € je Kind im Jahr).</p>

<h2 id="tipps">Tipps und häufige Fehler</h2>
<ul><li><b>Antrag früh stellen.</b> Rückwirkend zahlt die Familienkasse nur 6 Monate.</li>
<li><b>Steuer-ID des Kindes</b> brauchen Sie für den Antrag. Sie kommt nach der Geburt automatisch per Post.</li>
<li><b>Änderungen melden</b>: Ende der Ausbildung, Umzug ins Ausland oder Abbruch des Studiums müssen Sie der Familienkasse mitteilen.</li>
<li><b>Kleines Einkommen?</b> Prüfen Sie den Kinderzuschlag (bis 297 € pro Kind). Er wird zusätzlich zum Kindergeld gezahlt.</li></ul>
<h2 id="faq" style="margin-top:22px">Häufige Fragen zum Kindergeld</h2>'''+''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in FAQ)+'''
<p class="note">Quellen (geprüft am 30.11.2026): <a href="https://www.arbeitsagentur.de/news/kindergeld-steigt-2026" rel="nofollow">Bundesagentur für Arbeit – Kindergeld steigt 2026</a>; <a href="https://www.arbeitsagentur.de/datei/merkblatt-kindergeld-kg2-fuer-2026_ba057307.pdf" rel="nofollow">Merkblatt Kindergeld 2026</a>; <a href="https://www.gesetze-im-internet.de/estg/__32.html" rel="nofollow">§ 32 EStG</a>; <a href="https://www.gesetze-im-internet.de/estg/__32a.html" rel="nofollow">§ 32a EStG</a>; <a href="https://www.bundesfinanzministerium.de/Content/DE/Standardartikel/Themen/Steuern/das-aendert-sich-2026.html" rel="nofollow">BMF – Das ändert sich 2026</a>; <a href="https://www.bundesfinanzministerium.de/Content/DE/Pressemitteilungen/Finanzpolitik/2026/09/2026-09-02-einkommensteuerreform.html" rel="nofollow">BMF – Entwurf Einkommensteuerreform 2027</a>. Beispiele mit der Formel dieses Rechners. Keine Steuerberatung.</p>'''

out=build(P,'Kindergeld-Rechner 2026: 259 € pro Kind – oder lohnt der Kinderfreibetrag?',
 'Kindergeld 2026: 259 € pro Kind und Monat. Rechner für die Günstigerprüfung mit Kinderfreibetrag 9.756 €, Beispiele und Pläne für 2027.',art,FAQ,form=form,calc=calc)
add_top(out,[('Von','Hong Life Rechner'),('Geprüft am','30. November 2026'),('Quellen','Familienkasse, EStG, BMF')],
 [('form','Rechner'),('werte','Werte 2026'),('beispiele','Beispiele'),('erklaerung','Einfach erklärt'),('tipps','Tipps'),('faq','Häufige Fragen')],'Auf dieser Seite',('#examples','de'))
print(out)
