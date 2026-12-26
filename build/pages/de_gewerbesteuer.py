import sys,re,math; sys.path.insert(0,'/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
P='/de/gewerbesteuer-rechner.html'
CHK='2. Dezember 2026'
form='''<form class="card" id="form" onsubmit="return false"><h2>Ihre Angaben</h2><label class="f"><span>Gewerbeertrag (Gewinn + Hinzurechnungen − Kürzungen)</span><input id="g" inputmode="decimal" value="80.000"><small>Ohne Hinzurechnungen: einfach den Gewinn aus Gewerbebetrieb eintragen.</small></label><label class="f"><span>Hebesatz der Gemeinde (%)</span><input id="h" inputmode="decimal" value="400"><small>Steht im Gewerbesteuerbescheid oder auf der Website Ihrer Gemeinde. Durchschnitt 2025: 410 %.</small></label><label class="f"><span>Rechtsform</span><select id="r"><option value="p" selected>Einzelunternehmen / Personengesellschaft (Freibetrag 24.500 €)</option><option value="k">Kapitalgesellschaft (GmbH, UG, AG – kein Freibetrag)</option><option value="v">Verein / sonstige nach § 11 Abs. 1 Nr. 2 GewStG (Freibetrag 5.000 €)</option></select></label></form>'''
calc='''function calc(){const r=$('r').value,p=r=='p',fb=p?24500:(r=='v'?5000:0),g0=Math.max(0,Math.floor(num('g')/100)*100),b=Math.max(0,g0-fb),m=b*.035,h=num('h'),g=m*h/100,an=p?Math.min(g,m*4):0;
 const warn=h>0&&h<200?'<p class="note">⚠ Unter 200 % ist kein Hebesatz zulässig. Ab 2027 liegt die Untergrenze bei 280 %.</p>':(h>=200&&h<280?'<p class="note">Hinweis: Ab dem Erhebungszeitraum 2027 beträgt der Mindesthebesatz 280 %.</p>':'');
 return big('Gewerbesteuer',eur(g),'Messbetrag '+eur2(m)+' × Hebesatz '+h.toLocaleString('de-DE')+' %')+kv([['Gewerbeertrag (abgerundet auf volle 100 €)',eur(g0)],['Freibetrag',fb?eur(fb):'–'],['Steuermessbetrag (3,5 %)',eur2(m)],['Anrechnung auf ESt (max. 4,0 × Messbetrag)',p?eur(an):'– (keine Einkommensteuer)','pos'],[p?'Verbleibende Belastung nach Anrechnung':'Belastung',eur(g-an),'t'],['Anteil am Gewerbeertrag',g0?pc((g-an)/g0):'–']])+warn+(p?'<p class="note">Die Anrechnung ist zusätzlich auf die anteilige Einkommensteuer begrenzt (§ 35 EStG). Bei kleinem Einkommen kann sie geringer ausfallen.</p>':'')}'''
FB={'p':24500,'k':0,'v':5000}
def gst(gew,h,r):
    g0=max(0,math.floor(gew/100)*100); b=max(0,g0-FB[r]); m=b*0.035; g=m*h/100; an=min(g,4*m) if r=='p' else 0
    return g0,m,g,an,g-an
def e(x,d=0):
    s=f"{x:,.{d}f}".replace(',','X').replace('.',',').replace('X','.'); return s+' €'
CASES=[('Einzelunternehmen',30000,410,'p'),('Einzelunternehmen',80000,400,'p'),('Einzelunternehmen',80000,490,'p'),('Personengesellschaft',150000,410,'p'),('GmbH',80000,410,'k'),('GmbH',150000,410,'k')]
EX=[]
for n,gw,h,r in CASES:
    g0,m,g,an,rest=gst(gw,h,r)
    EX.append([n,e(gw),f'{h} %',e(m,2),e(g),e(an) if r=='p' else '–',e(rest,2 if 0<rest<100 and rest%1 else 0)])
for x in EX: print(x)
print(gst(80000,400,'p'))
TAB=[['Steuermesszahl','3,5 % des Gewerbeertrags','§ 11 Abs. 2 GewStG'],
['Freibetrag Einzelunternehmen / Personengesellschaft','24.500 €','§ 11 Abs. 1 GewStG'],
['Freibetrag Vereine, öffentliche Betriebe u. a.','5.000 €','§ 11 Abs. 1 GewStG'],
['Freibetrag GmbH, UG, AG','keiner','§ 11 Abs. 1 GewStG'],
['Rundung','Gewerbeertrag auf volle 100 € abrunden','§ 11 Abs. 1 GewStG'],
['Mindesthebesatz 2026','200 %','§ 16 Abs. 4 GewStG (bisherige Fassung)'],
['Mindesthebesatz ab 2027','280 %','§ 16 Abs. 4, § 36 Abs. 5b GewStG'],
['Durchschnittlicher Hebesatz 2025','410 %','Statistisches Bundesamt'],
['Anrechnung auf die Einkommensteuer','4,0 × Messbetrag, höchstens die gezahlte Gewerbesteuer','§ 35 EStG'],
['Freibetrag für Hinzurechnungen (Zinsen, Mieten, Lizenzen)','200.000 €','§ 8 Nr. 1 GewStG'],
['Vorauszahlungen','15.2., 15.5., 15.8., 15.11.','§ 19 Abs. 1 GewStG']]
FAQ=[
("Wie viel Gewerbesteuer zahle ich bei 80.000 € Gewinn?","Als Einzelunternehmer bei 400 % Hebesatz: 7.770 €. Rechnung: 80.000 € − 24.500 € = 55.500 €. Davon 3,5 % = 1.942,50 € Messbetrag. Mal 400 % = 7.770 €. Bis zu 7.770 € (4,0 × 1.942,50 €) werden auf die Einkommensteuer angerechnet."),
("Ab welchem Gewinn muss man Gewerbesteuer zahlen?","Einzelunternehmer und Personengesellschaften zahlen erst ab einem Gewerbeertrag über 24.500 € im Jahr. Bis dahin ist der Messbetrag 0 €. Eine GmbH hat keinen Freibetrag und zahlt ab dem ersten Euro."),
("Was ist der Hebesatz?","Der Hebesatz ist ein Prozentsatz, den jede Gemeinde selbst festlegt. Er wird mit dem Messbetrag multipliziert. Im Jahr 2025 lag er im Durchschnitt aller Gemeinden bei 410 %. Den genauen Wert finden Sie bei Ihrer Gemeinde."),
("Wie hoch ist der Mindesthebesatz?","2026 sind es 200 %. Ab dem Erhebungszeitraum 2027 steigt die Untergrenze auf 280 %. Gemeinden mit niedrigerem Satz müssen dann mindestens 280 % verlangen."),
("Bekomme ich die Gewerbesteuer bei der Einkommensteuer zurück?","Teilweise oder ganz. Die Einkommensteuer sinkt um das 4,0-Fache des Messbetrags, aber höchstens um die gezahlte Gewerbesteuer. Bis etwa 400 % Hebesatz wird sie daher meist voll angerechnet. Bei kleiner Einkommensteuer kann die Anrechnung niedriger sein."),
("Zahlt eine GmbH mehr Gewerbesteuer?","Ja, meist. Die GmbH hat keinen Freibetrag und keine Anrechnung, weil sie keine Einkommensteuer zahlt. Bei 80.000 € Gewerbeertrag und 410 % sind es 11.480 €."),
("Wann wird die Gewerbesteuer fällig?","Die Gemeinde verlangt Vorauszahlungen am 15. Februar, 15. Mai, 15. August und 15. November. Die Abrechnung folgt mit dem Gewerbesteuerbescheid.")]
assert '11.480 €' in [x[4] for x in EX if x[0]=='GmbH' and x[1]=='80.000 €'][0]
art='''<h2 id="werte">Die wichtigsten Werte 2026</h2>
'''+table(['Regel','Wert','Rechtsgrundlage'],TAB)+'''
<p class="note">Der Messbetrag heißt amtlich Steuermessbetrag. Er ist die Zwischengröße zwischen Gewinn und Steuer.</p>
<h2 id="beispiele">Beispiele mit Zahlen</h2>
<div id="examples">'''+table(['Rechtsform','Gewerbeertrag','Hebesatz','Messbetrag','Gewerbesteuer','Anrechnung ESt','Belastung'],EX)+'''</div>
<p class="note">Mit der Formel dieses Rechners berechnet. Anrechnung ohne die Begrenzung auf die anteilige Einkommensteuer.</p>
<h2 id="so">So wird gerechnet</h2>
<p><b>Erst das Beispiel:</b> Eine Einzelunternehmerin hat 80.000 € Gewinn. Ihre Gemeinde hat 400 % Hebesatz.</p>
<ol><li>Freibetrag abziehen: 80.000 € − 24.500 € = <b>55.500 €</b>.</li>
<li>Mal 3,5 %: 55.500 € × 0,035 = <b>1.942,50 €</b> (Messbetrag).</li>
<li>Mal Hebesatz: 1.942,50 € × 4,00 = <b>7.770 €</b> Gewerbesteuer.</li>
<li>Anrechnung: 4,0 × 1.942,50 € = 7.770 € weniger Einkommensteuer. Unterm Strich bleibt fast nichts übrig.</li></ol>
<p><b>Als Formel:</b> Gewerbesteuer = (Gewerbeertrag − Freibetrag) × 3,5 % × Hebesatz.</p>
<ul><li><b>Gewerbeertrag</b>: der Gewinn nach Einkommen- oder Körperschaftsteuerrecht, plus Hinzurechnungen, minus Kürzungen (§ 7 GewStG). Er wird auf volle 100 € abgerundet.</li>
<li><b>Hinzurechnungen</b>: Teile von Zinsen, Mieten, Pachten und Lizenzen werden wieder dazugezählt. Das gilt nur, soweit sie zusammen 200.000 € übersteigen. Kleine Betriebe sind daher selten betroffen.</li>
<li><b>Anrechnung</b>: Einzelunternehmer und Gesellschafter einer Personengesellschaft ziehen das 4,0-Fache des Messbetrags von ihrer Einkommensteuer ab. Höchstens aber die tatsächlich gezahlte Gewerbesteuer.</li></ul>
<h3>Warum 400 % die Grenze ist</h3>
<p>Bei 400 % Hebesatz ist die Gewerbesteuer genau 4,0 × Messbetrag. Die Anrechnung gleicht sie dann ganz aus. Bei 490 % bleiben 0,9 × Messbetrag als echte Mehrbelastung. Bei 80.000 € Gewinn sind das 1.748 €.</p>
<h3>Häufige Fehler</h3>
<ul><li><b>Freibetrag bei der GmbH abziehen.</b> Den gibt es nur für natürliche Personen und Personengesellschaften.</li>
<li><b>Anrechnung bei der GmbH.</b> Eine GmbH zahlt Körperschaftsteuer, keine Einkommensteuer. Es gibt keine Anrechnung.</li>
<li><b>Mit dem Hebesatz vom Vorjahr rechnen.</b> Gemeinden können ihn jedes Jahr ändern. Ab 2027 gilt mindestens 280 %.</li>
<li><b>Volle Anrechnung erwarten.</b> Sie ist auf die Einkommensteuer begrenzt, die auf die gewerblichen Einkünfte entfällt. Bei Verlusten in anderen Einkunftsarten kann sie kleiner sein.</li></ul>
<h2 id="faq" style="margin-top:22px">Häufige Fragen zur Gewerbesteuer</h2>'''+''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in FAQ)+'''
<p class="note">Quellen (geprüft am '''+CHK+'''): <a href="https://www.gesetze-im-internet.de/gewstg/__11.html" rel="nofollow">§ 11 GewStG</a>; <a href="https://www.gesetze-im-internet.de/gewstg/__16.html" rel="nofollow">§ 16 GewStG</a> und <a href="https://www.gesetze-im-internet.de/gewstg/__36.html" rel="nofollow">§ 36 GewStG</a>; <a href="https://www.gesetze-im-internet.de/gewstg/__8.html" rel="nofollow">§ 8 GewStG</a>; <a href="https://www.gesetze-im-internet.de/gewstg/BJNR009790936.html" rel="nofollow">§§ 7, 19 GewStG</a>; <a href="https://www.gesetze-im-internet.de/estg/__35.html" rel="nofollow">§ 35 EStG</a>; <a href="https://www.destatis.de/DE/Presse/Pressemitteilungen/2026/10/PD26_369_712.html" rel="nofollow">Statistisches Bundesamt – Gewerbesteuereinnahmen 2025, durchschnittlicher Hebesatz</a>. Keine Steuerberatung.</p>'''
out=build(P,'Gewerbesteuer-Rechner 2026 – Hebesatz, Freibetrag, Anrechnung',
 'Gewerbesteuer 2026 berechnen: Freibetrag 24.500 €, Messzahl 3,5 %, Hebesatz Ihrer Gemeinde, Anrechnung auf die Einkommensteuer. Mit Beispielen und Mindesthebesatz ab 2027.',
 art,FAQ,form=form,calc=calc)
add_top(out,[('Von','Hong Life Rechner'),('Geprüft','2.12.2026'),('Quellen','GewStG, EStG, Destatis')],
 [('form','Rechner'),('werte','Werte 2026'),('beispiele','Beispiele'),('so','So wird gerechnet'),('faq','Häufige Fragen')],'Auf dieser Seite',('#examples','de'))
print(out)
