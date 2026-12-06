import sys,re; sys.path.insert(0,'/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
P='/de/kreditrechner.html'
CHK='6. Dezember 2026'
form='''<form class="card" id="form" onsubmit="return false"><h2>Ihre Angaben</h2><label class="f"><span>Kreditbetrag (€)</span><input id="k" inputmode="decimal" value="15.000"></label><label class="f"><span>Effektiver Jahreszins (%)</span><input id="r" inputmode="decimal" value="6,9"><small>Steht im Angebot der Bank. Er enthält Zinsen und Pflichtkosten.</small></label><label class="f"><span>Laufzeit (Monate)</span><input id="n" inputmode="decimal" value="60"><small>12 = 1 Jahr, 60 = 5 Jahre, 84 = 7 Jahre.</small></label></form>'''
calc='''function calc(){const k=num('k'),R=num('r'),n=Math.round(num('n'));
 if(!(k>0)||!(n>0))return big('Monatsrate','–','Bitte Kreditbetrag und Laufzeit eingeben');
 const i=Math.pow(1+R/100,1/12)-1,p=i?k*i/(1-Math.pow(1+i,-n)):k/n;
 const rows=[['Kreditbetrag',eur2(k)],['Zinsen insgesamt',eur2(p*n-k)],['Gesamtbetrag (alle Raten)',eur2(p*n),'t'],['Entspricht Sollzins pro Jahr (ohne Kosten)',pc(i*12,2)]];
 let b=k;for(let m=1;m<=n;m++){b=b*(1+i)-p;if(m%12==0&&m<n)rows.push(['Restschuld nach '+(m/12)+(m==12?' Jahr':' Jahren'),eur2(Math.max(0,b))])}
 return big('Monatsrate',eur2(p),'Zinsen '+eur2(p*n-k))+kv(rows)}'''

def rate(k,r,n):
    i=(1+r/100)**(1/12)-1;p=k*i/(1-(1+i)**-n) if i else k/n
    return p,p*n-k,p*n
def rest(k,r,n,m):
    i=(1+r/100)**(1/12)-1;p=rate(k,r,n)[0];b=k
    for _ in range(m): b=b*(1+i)-p
    return b
def e(x,d=2):
    s=f"{round(x+1e-9,d):,.{d}f}".replace(',','X').replace('.',',').replace('X','.')
    return s+' €'
C=[('15.000 € · 6,9 % · 60 Monate (Standardwerte)',15000,6.9,60),
   ('15.000 € · 6,9 % · 36 Monate',15000,6.9,36),
   ('15.000 € · 6,9 % · 84 Monate',15000,6.9,84),
   ('15.000 € · 9,17 % · 60 Monate (Durchschnitt Okt. 2026)',15000,9.17,60),
   ('10.000 € · 9,17 % · 48 Monate',10000,9.17,48),
   ('5.000 € · 9,17 % · 24 Monate',5000,9.17,24)]
EX=[[c[0],e(rate(*c[1:])[0]),e(rate(*c[1:])[1]),e(rate(*c[1:])[2])] for c in C]
for x in EX: print(x)
d=rate(15000,6.9,60); d36=rate(15000,6.9,36); d84=rate(15000,6.9,84); h=rate(15000,9.17,60)
r1=rest(15000,6.9,60,12); r3=rest(15000,6.9,60,36)
print('rest',r1,r3)
FAQ=[
("Was kostet ein Kredit über 15.000 € auf 5 Jahre?",f"Bei 6,9 % effektivem Jahreszins zahlen Sie <b>{e(d[0])}</b> im Monat, zusammen {e(d[2])}. Davon sind <b>{e(d[1])}</b> Zinsen. Beim deutschen Durchschnitt von 9,17 % (Oktober 2026) wären es {e(h[0])} im Monat und {e(h[1])} Zinsen."),
("Wie hoch sind die Zinsen für Ratenkredite gerade?","Laut Deutscher Bundesbank lag der effektive Jahreszins für neue Konsumentenkredite an private Haushalte im <b>Oktober 2026 bei 9,17 %</b> (September: 8,91 %). Das ist ein Durchschnitt aller Banken und Laufzeiten. Ihr Angebot kann je nach Bonität höher oder niedriger sein."),
("Was ist der Unterschied zwischen Sollzins und effektivem Jahreszins?","Der <b>Sollzins</b> ist nur der Zins auf den geliehenen Betrag. Der <b>effektive Jahreszins</b> rechnet alle Pflichtkosten des Kredits mit ein und ist deshalb meist etwas höher. Zum Vergleichen von Angeboten nehmen Sie immer den effektiven Jahreszins."),
("Kürzere oder längere Laufzeit – was ist günstiger?",f"Kürzer ist günstiger, aber die Rate ist höher. 15.000 € bei 6,9 %: 36 Monate kosten {e(d36[1])} Zinsen ({e(d36[0])} im Monat), 84 Monate kosten {e(d84[1])} Zinsen ({e(d84[0])} im Monat)."),
("Darf ich einen Ratenkredit früher zurückzahlen?","Ja. Nach § 500 Abs. 2 BGB dürfen Sie einen Verbraucherkredit jederzeit ganz oder teilweise vorzeitig zurückzahlen. Die Bank darf dafür eine Vorfälligkeitsentschädigung verlangen, aber höchstens <b>1 %</b> des vorzeitig gezahlten Betrags, oder <b>0,5 %</b>, wenn die Restlaufzeit höchstens ein Jahr beträgt (§ 502 BGB). Außerdem nie mehr als die Zinsen, die Sie bis zum Laufzeitende noch gezahlt hätten."),
("Kann ich einen Kreditvertrag widerrufen?","Ja. Bei Verbraucherkrediten haben Sie ein Widerrufsrecht (§ 495 BGB). Die Frist beträgt <b>14 Tage</b> (§ 355 BGB). Sie beginnt erst, wenn Sie den Vertrag oder eine Abschrift mit allen Pflichtangaben bekommen haben."),
("Ist eine Restschuldversicherung Pflicht?","Nein, sie ist freiwillig. Sie kann die Gesamtkosten deutlich erhöhen. Fragen Sie nach einem Angebot ohne Versicherung und vergleichen Sie beide Gesamtbeträge."),
]
art='''<h2 id="beispiele">Beispiele: Rate und Zinsen</h2>
<div id="examples">'''+table(['Kredit','Monatsrate','Zinsen gesamt','Gesamtbetrag'],EX)+'''</div>
<p class="note">Mit der Formel dieses Rechners berechnet (monatliche Raten, gleich hoch über die ganze Laufzeit). Gebühren außerhalb des effektiven Jahreszinses sind nicht enthalten.</p>
<ul><li><b>Laufzeit macht viel aus:</b> Dieselben 15.000 € kosten bei 36 Monaten '''+e(d36[1])+''' Zinsen, bei 84 Monaten '''+e(d84[1])+'''.</li>
<li><b>Der Zins auch:</b> 6,9 % statt 9,17 % spart bei 15.000 € auf 5 Jahre '''+e(h[1]-d[1])+'''.</li>
<li><b>Restschuld:</b> Beim Standardbeispiel schulden Sie nach 1 Jahr noch '''+e(r1)+''', nach 3 Jahren '''+e(r3)+'''. Am Anfang ist der Zinsanteil der Rate am größten.</li></ul>
<h2 id="zinsen">Aktuelle Zinsen und Regeln</h2>
'''+table(['Was','Wert','Was das bedeutet'],[
['Effektiver Jahreszins, neue Konsumentenkredite (Okt. 2026)','9,17 %','Durchschnitt der Banken in Deutschland laut Bundesbank, einschließlich Kosten.'],
['Dasselbe im September 2026','8,91 %','Im Oktober also etwas teurer geworden.'],
['Zinsbindung bis 1 Jahr / 1–5 Jahre / über 5 Jahre (Okt. 2026)','6,59 % / 7,67 % / 9,56 %','Effektivzinssätze nach Dauer der Zinsbindung, ohne sonstige Kosten.'],
['Widerrufsfrist','14 Tage','Beginnt erst mit dem Vertrag samt Pflichtangaben (§§ 495, 355 BGB).'],
['Vorzeitige Rückzahlung','jederzeit','Ganz oder teilweise (§ 500 Abs. 2 BGB).'],
['Vorfälligkeitsentschädigung, höchstens','1 % (0,5 % bei ≤ 1 Jahr Restlaufzeit)','Vom vorzeitig gezahlten Betrag und nie mehr als die gesparten Zinsen (§ 502 BGB).']])+'''
<p class="note">Die Bundesbank veröffentlicht den Wert für November 2026 am 6. Januar 2027.</p>
<h2 id="so">So rechnet der Kreditrechner</h2>
<p><b>Zuerst das Beispiel:</b> Sie leihen 15.000 € für 60 Monate zu 6,9 % effektiv. Jeden Monat zahlen Sie '''+e(d[0])+'''. Nach 60 Raten haben Sie '''+e(d[2])+''' gezahlt – also '''+e(d[1])+''' mehr, als Sie bekommen haben. Das sind die Zinsen.</p>
<ul><li><b>Ratenkredit</b> (auch Annuitätendarlehen): Sie zahlen jeden Monat dieselbe Rate. Ein Teil sind Zinsen, der Rest ist <b>Tilgung</b> – damit zahlen Sie die Schuld ab.</li>
<li><b>Effektiver Jahreszins</b>: die Jahreskosten des Kredits in Prozent, mit Pflichtkosten. Der Rechner macht daraus einen Monatszins: (1 + Jahreszins)<sup>1/12</sup> − 1.</li>
<li><b>Monatsrate</b> = Kredit × i ÷ (1 − (1 + i)<sup>−n</sup>). i ist der Monatszins, n die Zahl der Monate.</li>
<li><b>Zinsen gesamt</b> = Monatsrate × Monate − Kreditbetrag.</li></ul>
<h2 id="tipps">Tipps und häufige Fehler</h2>
<ul><li><b>Effektiv vergleichen.</b> Ein niedriger Sollzins nützt wenig, wenn hohe Kosten dazukommen. Der effektive Jahreszins zeigt beides.</li>
<li><b>„Ab“-Zinsen.</b> Werbung nennt oft den besten möglichen Zins. Den echten Zins sehen Sie erst im persönlichen Angebot.</li>
<li><b>Rate passend wählen.</b> Planen Sie die Rate so, dass nach Miete und festen Kosten noch ein Puffer bleibt.</li>
<li><b>Sondertilgung nutzen.</b> Jede Extrazahlung senkt die Restschuld und damit die Zinsen. Mehr als 1 % Gebühr darf die Bank dafür nicht nehmen.</li>
<li><b>Zusatzprodukte prüfen.</b> Versicherungen zum Kredit sind freiwillig und kosten extra.</li></ul>
<h2 id="faq" style="margin-top:22px">Häufige Fragen</h2>'''+''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in FAQ)+'''
<p class="note">Quellen (geprüft am '''+CHK+'''): <a href="https://www.bundesbank.de/de/statistiken/geld-und-kapitalmaerkte/zinssaetze-und-renditen/konsumentenkredite-an-private-haushalte-ratenkredite-615046" rel="nofollow">Deutsche Bundesbank – Konsumentenkredite an private Haushalte (Zinsstatistik, Stand 2.12.2026)</a>; <a href="https://www.gesetze-im-internet.de/bgb/__502.html" rel="nofollow">§ 502 BGB</a>, <a href="https://www.gesetze-im-internet.de/bgb/__500.html" rel="nofollow">§ 500 BGB</a>, <a href="https://www.gesetze-im-internet.de/bgb/__495.html" rel="nofollow">§ 495 BGB</a>, <a href="https://www.gesetze-im-internet.de/bgb/__355.html" rel="nofollow">§ 355 BGB</a>. Beispiele mit diesem Rechner berechnet. Allgemeine Information, keine Finanzberatung.</p>'''
out=build(P,'Kreditrechner 2026 – Monatsrate, Zinsen und Restschuld berechnen',
 'Ratenkredit berechnen: Monatsrate, Zinsen und Gesamtbetrag aus effektivem Jahreszins und Laufzeit. Mit aktuellem Durchschnittszins der Bundesbank und Beispielen.',
 art,FAQ,form=form,calc=calc)
add_top(out,[('Von','Hong Life Rechner'),('Geprüft',CHK),('Quellen','Deutsche Bundesbank, BGB')],
 [('form','Rechner'),('beispiele','Beispiele'),('zinsen','Aktuelle Zinsen und Regeln'),('so','So wird gerechnet'),('tipps','Tipps'),('faq','Häufige Fragen')],'Auf dieser Seite',('#examples','de'))
print(out)
