import sys; sys.path.insert(0,'/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
P='/de/festgeld-rechner.html'
D='29. November 2026'

form='''<form class="card" id="form" onsubmit="return false"><h2>Ihre Angaben</h2><label class="f"><span>Anlagebetrag</span><input id="b" inputmode="decimal" value="20.000"></label><label class="f"><span>Zins p. a. (%)</span><input id="r" inputmode="decimal" value="2,5"></label><label class="f"><span>Laufzeit (Jahre)</span><input id="j" inputmode="decimal" value="2"><small>Auch Teile eines Jahres, z. B. 0,5 für 6 Monate.</small></label><label class="f"><span>Zinsgutschrift</span><select id="z"><option value="y" selected>jedes Jahr (Zinsen werden mitverzinst)</option><option value="e">einmal am Ende der Laufzeit</option></select></label><label class="f"><span>Freier Sparerpauschbetrag pro Jahr</span><input id="f" inputmode="decimal" value="1.000"><small>Höchstens 1.000 €, für Ehepaare 2.000 €. Was schon für andere Zinsen oder Dividenden genutzt wird, ziehen Sie ab.</small></label></form>'''

calc='''function calc(){const B=num('b'),r=num('r')/100,J=Math.max(0,num('j')),F=Math.max(0,num('f')),Q=.25*1.055,end=$('z').value==='e';
 if(B<=0||J<=0)return big('Zinsen nach Steuer','—','Bitte Betrag und Laufzeit eingeben');
 const n=Math.floor(J+1e-9),rest=J-n;let rows=[],z=0,st=0;
 if(end){z=n?B*(Math.pow(1+r,n)*(1+r*rest)-1):B*r*J;st=Math.max(0,z-F)*Q}
 else{let bal=B;for(let k=1;k<=n+(rest>1e-9?1:0);k++){const zi=bal*r*(k<=n?1:rest),si=Math.max(0,zi-F)*Q;z+=zi;st+=si;bal+=zi-si;if(rows.length<10)rows.push(['Jahr '+k+': Zinsen / Steuer',eur2(zi)+' / '+eur2(-si)])}}
 return big('Zinsen nach Steuer',eur2(z-st),'vor Steuer '+eur2(z))+kv([['Abgeltungsteuer + Soli (26,375 %)',eur2(-st),'neg'],['Endbetrag nach Steuer',eur2(B+z-st),'t'],['Rendite nach Steuer pro Jahr',pc(Math.pow((B+z-st)/B,1/J)-1,2)]].concat(rows))+'<p class="note">Steuer: 25 % Abgeltungsteuer plus 5,5 % Solidaritätszuschlag darauf, ohne Kirchensteuer. '+(end?'Alle Zinsen werden auf einmal gutgeschrieben, deshalb zählt der Freibetrag nur einmal.':'Die Zinsen werden jedes Jahr gutgeschrieben und weiter verzinst; der Freibetrag zählt in jedem Jahr.')+'</p>'}'''

Q=.25*1.055
def run(B,r,J,F,end):
    r/=100;n=int(J+1e-9);rest=J-n;z=st=0
    if end:
        z=B*((1+r)**n*(1+r*rest)-1) if n else B*r*J; st=max(0,z-F)*Q
    else:
        bal=B
        for k in range(1,n+(1 if rest>1e-9 else 0)+1):
            zi=bal*r*(1 if k<=n else rest); si=max(0,zi-F)*Q; z+=zi; st+=si; bal+=zi-si
    return round(z,2),round(st,2),round(z-st,2)
e2=lambda x:f"{x:,.2f}".replace(',','X').replace('.',',').replace('X','.')+' €'
cases=[(10000,2.5,1,1000,False,'10.000 € · 2,5 % · 1 Jahr · Freibetrag 1.000 €'),
       (20000,2.5,2,1000,False,'20.000 € · 2,5 % · 2 Jahre · jährliche Zinsen · 1.000 €'),
       (20000,2.5,2,1000,True,'20.000 € · 2,5 % · 2 Jahre · Zinsen am Ende · 1.000 €'),
       (50000,3,3,1000,False,'50.000 € · 3 % · 3 Jahre · jährliche Zinsen · 1.000 €'),
       (50000,3,3,0,False,'50.000 € · 3 % · 3 Jahre · Freibetrag schon verbraucht'),
       (100000,2.75,0.5,0,False,'100.000 € · 2,75 % · 6 Monate · ohne Freibetrag')]
R=[run(*c[:5]) for c in cases]
for c,x in zip(cases,R): print(c[5],x)
ex='<div id="examples">'+table(['Beispiel','Zinsen vor Steuer','Steuer + Soli','Zinsen nach Steuer'],[[c[5],e2(x[0]),e2(x[1]),e2(x[2])] for c,x in zip(cases,R)])+'</div>'

fig=table(['Regel','Wert 2026','Was das heißt'],[
 ['Abgeltungsteuer','25 %','Steuer auf Zinsen. Die Bank zieht sie direkt ab und zahlt sie ans Finanzamt.'],
 ['Solidaritätszuschlag','5,5 % der Abgeltungsteuer','Zusammen 26,375 % der Zinsen über dem Freibetrag.'],
 ['Kirchensteuer','8 % oder 9 % der Abgeltungsteuer','Nur für Kirchenmitglieder; der Satz hängt vom Gebiet der Kirche ab. Nicht im Rechner enthalten.'],
 ['Sparerpauschbetrag','1.000 € (Ehepaare 2.000 €)','So viel Kapitalertrag bleibt im Jahr steuerfrei. Dafür stellen Sie bei der Bank einen Freistellungsauftrag.'],
 ['Einlagensicherung','100.000 € pro Kunde und Bank','Gesetzlicher Schutz, wenn die Bank pleitegeht – egal wie viele Konten Sie dort haben.'],
 ['Erhöhter Schutz','bis 500.000 € für 6 Monate','Zum Beispiel nach Heirat, Scheidung, Rente, Geburt, Tod oder dem Verkauf der selbst genutzten Wohnung.'],
 ['EZB-Einlagesatz','2,50 % (seit 16. September 2026)','Leitzins, zu dem Banken Geld bei der EZB parken. Er beeinflusst, welche Festgeldzinsen Banken bieten.']])

FAQ=[
("Wie viel bringen 20.000 € Festgeld für 2 Jahre zu 2,5 %?",f"Mit jährlicher Zinsgutschrift {e2(R[1][0])} Zinsen. Mit 1.000 € Freibetrag pro Jahr bleibt das steuerfrei, Sie bekommen also {e2(R[1][2])}. Werden alle Zinsen am Ende auf einmal gutgeschrieben, sind 12,50 € steuerpflichtig und Sie behalten {e2(R[2][2])}."),
("Wie viel Steuer zahle ich auf Festgeldzinsen?","26,375 % auf den Teil der Zinsen, der über Ihrem Sparerpauschbetrag liegt: 25 % Abgeltungsteuer plus 5,5 % Soli darauf. Wer Kirchensteuer zahlt, zahlt zusätzlich 8 % oder 9 % der Abgeltungsteuer."),
("Wie viele Zinsen sind steuerfrei?","Bis zu 1.000 € Kapitalerträge im Jahr, bei Ehepaaren und eingetragenen Lebenspartnern 2.000 €. Das gilt für alle Zinsen, Dividenden und Fondserträge zusammen, nicht pro Konto."),
("Was bringen 50.000 € Festgeld zu 3 % für 3 Jahre?",f"Mit jährlicher Zinsgutschrift und 1.000 € Freibetrag rund {e2(R[3][2])} nach Steuer ({e2(R[3][0])} vor Steuer). Ist der Freibetrag schon für andere Erträge verbraucht, bleiben {e2(R[4][2])}."),
("Ist mein Festgeld sicher?","Einlagen sind gesetzlich bis 100.000 € pro Kunde und Bank geschützt. Nach bestimmten Ereignissen wie Heirat, Rente oder Hausverkauf erhöht sich der Schutz für sechs Monate auf bis zu 500.000 €. Wer mehr anlegen will, verteilt das Geld auf mehrere Banken."),
("Kann ich Festgeld vorzeitig kündigen?","Meist nicht. Das Geld ist für die vereinbarte Laufzeit fest angelegt. Ob und zu welchen Kosten eine frühere Auszahlung möglich ist, steht in den Bedingungen Ihrer Bank. Legen Sie deshalb nur Geld an, das Sie in dieser Zeit sicher nicht brauchen.")]

art='''<h2 id="werte">Die wichtigsten Werte 2026</h2>
'''+fig+'''
<h2 id="vb">Beispiele (mit diesem Rechner gerechnet)</h2>
'''+ex+'''
<p class="note">Steuer ohne Kirchensteuer. Die Zinssätze sind Beispiele, keine aktuellen Angebote.</p>
<h2 id="rechnung">So wird gerechnet</h2>
<p><b>Beispiel zuerst:</b> Sie legen 10.000 € für 1 Jahr zu 2,5 % an. Dann bekommen Sie 10.000 € × 2,5 % = <b>250 €</b> Zinsen. Das liegt unter 1.000 € Freibetrag, also zahlen Sie keine Steuer.</p>
<ul><li><b>Zinsen für ein Jahr</b> = Betrag × Zinssatz.</li>
<li><b>Zinseszins</b> heißt: Zinsen werden gutgeschrieben und im nächsten Jahr mitverzinst. Nach 2 Jahren mit 2,5 % werden aus 20.000 € also 20.000 × 1,025 × 1,025 = 21.012,50 €.</li>
<li><b>Laufzeit unter einem Jahr:</b> Die Zinsen gibt es anteilig. 6 Monate zu 2,75 % auf 100.000 € sind 100.000 × 2,75 % × 0,5 = 1.375 €.</li>
<li><b>Steuer</b> = (Zinsen − freier Sparerpauschbetrag) × 26,375 %. Ist das Ergebnis negativ, ist die Steuer 0.</li></ul>
<h3>Jährliche Zinsen oder Zinsen am Ende?</h3>
<p>Der Freibetrag gilt pro Jahr. Bekommen Sie die Zinsen jedes Jahr, können Sie ihn jedes Jahr nutzen. Werden alle Zinsen erst am Ende gutgeschrieben, fallen sie in ein einziges Jahr – dann reicht der Freibetrag eher nicht. Bei kleinen Beträgen ist der Unterschied gering, bei großen Beträgen oder langen Laufzeiten deutlich. Wählen Sie im Rechner die Variante Ihres Angebots.</p>
<h2 id="tips">Tipps und häufige Fehler</h2>
<ul><li><b>Freistellungsauftrag stellen.</b> Ohne ihn zieht die Bank sofort Steuer ab, auch wenn Sie unter 1.000 € liegen. Zu viel gezahlte Steuer holen Sie dann erst mit der Steuererklärung zurück.</li>
<li><b>Freibetrag verteilen.</b> Haben Sie mehrere Banken, teilen Sie die 1.000 € so auf, wie die Erträge dort anfallen. Zusammen dürfen es nicht mehr als 1.000 € (Paare 2.000 €) sein.</li>
<li><b>Nicht über 100.000 € pro Bank.</b> Darüber greift die gesetzliche Einlagensicherung nicht mehr (außer im 6-Monats-Fall bis 500.000 €).</li>
<li><b>Laufzeit passend wählen.</b> Lange Laufzeiten binden das Geld. Eine „Festgeld-Treppe“ (mehrere kürzere Anlagen, die nacheinander enden) hält einen Teil verfügbar.</li>
<li><b>Inflation mitdenken.</b> Nur wenn der Zins nach Steuer über der Preissteigerung liegt, wächst Ihre Kaufkraft.</li></ul>
<h2 id="faq" style="margin-top:22px">Häufige Fragen</h2>'''+''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in FAQ)+f'''
<p class="note">Quellen (geprüft am {D}): <a href="https://www.bzst.de/DE/Privatpersonen/Kapitalertraege/KirchensteuerAbgeltungssteuer/kirchensteuerabgeltungssteuer.html" rel="nofollow">Bundeszentralamt für Steuern – Abgeltungsteuer, Kirchensteuer, Freistellungsauftrag</a>; <a href="https://fm.baden-wuerttemberg.de/fileadmin/redaktion/m-fm/intern/Publikationen/250721_MfF_Broeschuere_ST_fuer_Seniorinnen_und_Senioren_2025.pdf" rel="nofollow">Finanzministerium Baden-Württemberg – Sparer-Pauschbetrag</a>; <a href="https://www.bafin.de/DE/verbraucherinnen-verbraucher/themen-finanzprodukte/geldanlage/einlagensicherung-anlegerentschaedigung/einlagensicherung-anlegerentschaedigung_node.html" rel="nofollow">BaFin – Einlagensicherung</a>; <a href="https://www.bundesbank.de/en/tasks/financial-supervision/individual-aspects/deposit-protection-622748" rel="nofollow">Deutsche Bundesbank – Deposit protection</a>; <a href="https://www.ecb.europa.eu/stats/policy_and_exchange_rates/key_ecb_interest_rates/html/index.en.html" rel="nofollow">EZB – Leitzinsen</a>. Beispiele mit der Formel dieses Rechners. Keine Steuer- oder Anlageberatung.</p>'''

out=build(P,'Festgeld-Rechner 2026 – Zinsen nach Steuer und Freibetrag berechnen',
 'Festgeld-Rechner 2026: Zinsen und Endbetrag nach Abgeltungsteuer, Soli und 1.000 € Sparerpauschbetrag – jährliche Zinsen oder am Ende, mit Beispielen.',art,FAQ,form=form,calc=calc)
add_top(out,[('Von','Hong Life Calculators'),('Geprüft',D),('Quellen','BZSt, BaFin, Bundesbank, EZB')],
 [('form','Rechner'),('werte','Werte 2026'),('vb','Beispiele'),('rechnung','So wird gerechnet'),('tips','Tipps'),('faq','Häufige Fragen')],'Auf dieser Seite',('#examples','de'))
print(out)
