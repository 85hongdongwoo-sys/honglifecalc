"""/ch/saeule-3a-rechner.html (2026-12-17) — Deutsch (Schweiz, «ss», CHF mit ’).

Rechnerformel (Original): max = mit PK 7’258, ohne PK min(20 % × Erwerbseinkommen, 36’288);
abziehbar = min(Einzahlung, max); Steuerersparnis ≈ abziehbar × Grenzsteuersatz. Formel korrekt, Beträge 2026 korrekt.
Rechner erweitert (Input-IDs p, e, a, s bleiben):
  - neu #y Jahr 2026 / 2027 (2027: 7’373 / 36’864, Bundesrat 2.10.2026).
  - neu #k Nachzahlung (Einkauf) für Lücken ab 2025: abziehbar nur, wenn der ordentliche Beitrag des Jahres voll
    einbezahlt ist, höchstens der «kleine» Betrag des Einkaufsjahres (7’258 bzw. 7’373).
  - Ausgabe zusätzlich: Total abziehbar, Nettokosten (Einzahlung minus Ersparnis).
  Voreinstellung 1 / 90’000 / 7’258 / 25 % → CHF 1’814.50 (Playwright #out identisch).
Kein Fehler im Original; kein Patch-Skript.

Geprüft am 17.12.2026:
- BSV «Die dritte Säule» (10.2.2026): 7’258 bis 2026, 7’373 ab 2027; ohne PK 20 % bis 36’288 bzw. 36’864;
  Einkauf ab Steuerjahr 2026 für 2025, höchstens kleiner Beitrag pro Jahr, nur wenn ordentlicher Beitrag voll bezahlt;
  einzahlen dürfen Personen mit AHV-pflichtigem Erwerbseinkommen (auch ALV-Taggeldbezüger); Bezug frühestens 5 Jahre vor,
  spätestens 5 Jahre nach dem Referenzalter (Einzahlung bis dahin nur bei Erwerbstätigkeit); Vorbezug: ganze IV-Rente,
  Selbständigkeit, Auswanderung, Wohneigentum/Hypothek, Einkauf PK; Leistungen wie 2. Säule besteuert;
  nur Bankstiftung oder Versicherung.
- BSV «Beitrag 3. Säule» (27.11.2025): Einkauf rückwirkend bis 10 Jahre, im Einkaufsjahr abziehbar, erstmals 2026 für 2025.
- BSV/EDI Erläuterungen Änderung BVV 3 (Nov. 2024) und Mitteilungen BV Nr. 165 (5.12.2024): Einkauf max. 8 % des oberen
  Grenzbetrags (= kleiner Abzug) pro Jahr, AHV-pflichtiges Erwerbseinkommen im Beitragsjahr und im Einkaufsjahr,
  jede Lücke nur mit einem Einkauf, ein Einkauf kann mehrere Lücken schliessen, einmal pro Jahr, keine Einkäufe nach Bezug
  der Altersleistung, Lücken vor 2025 nicht einkaufbar, Antrag schriftlich vor Zahlung.
- Bundesrat Medienmitteilung 6.11.2024: Änderung BVV 3 per 1.1.2025.
- Bundesrat/BSV Medienmitteilung 2.10.2026: 3a ab 1.1.2027 7’373 / 36’864.
- BSV «Renten und Beiträge ab 1.1.2026»: 7’258 / 36’288.
- ESTV Wegleitung 2026 Formular 2a (dBSt): Ziffer 13 Höchstabzug 7’258 / 20 % höchstens 36’288; Bescheinigung nötig;
  Kapitalleistungen aus Vorsorge getrennt besteuert, zu einem Fünftel der Tarife, ohne Sozialabzüge.
Weggelassen (nicht amtlich bestätigt): konkrete Grenzsteuersätze nach Kanton, kantonale Kapitalleistungssteuern,
Zinssätze der Anbieter, Höchstzahl 3a-Konten, Einzahlungsstichtag der Anbieter.
"""
import sys
sys.path.insert(0, '/home/claude/honglifecalc/build')
from decimal import Decimal, ROUND_HALF_UP
from enrich_lib import build, table, add_top

P = '/ch/saeule-3a-rechner.html'
CHK = '17. Dezember 2026'
MX = {2026: (7258, 36288), 2027: (7373, 36864)}


def s3a(p=1, e=90000, a=7258, s=25, k=0, y=2026):
    sm, bg = MX[y]
    mx = sm if p else min(.2 * e, bg)
    ded = min(a, mx)
    kd = min(k, sm) if a >= mx else 0
    sv = (ded + kd) * s / 100
    return dict(mx=mx, ded=ded, kd=kd, tot=ded + kd, sv=sv, over=max(0, a - mx), net=a + (k if a >= mx else 0) - sv)


def q(x, d=0): return Decimal(repr(x)).quantize(Decimal('1') if d == 0 else Decimal('0.01'), ROUND_HALF_UP)
def chf(x, d=0): return 'CHF ' + f'{q(x, d):,.{d}f}'.replace(',', '’')
def n0(x): return f'{q(x):,}'.replace(',', '’')


D = s3a()
RATES = [15, 20, 25, 30, 35, 40]
T_SV = table(['Grenzsteuersatz', 'Ersparnis 2026 (CHF 7’258)', 'Ersparnis 2027 (CHF 7’373)', 'Ihre Kosten 2026 nach Steuern'],
             [[f'{r} %', chf(s3a(s=r)['sv'], 2), chf(s3a(s=r, a=7373, y=2027)['sv'], 2), chf(s3a(s=r)['net'], 2)] for r in RATES])
INC = [30000, 50000, 80000, 120000, 181440, 250000]
T_SE = table(['Erwerbseinkommen', 'Grenze 2026', 'Grenze 2027', 'Ersparnis 2026 bei 30 %'],
             [[chf(e), chf(s3a(0, e, 10 ** 6, 30)['mx']), chf(s3a(0, e, 10 ** 6, 30, y=2027)['mx']), chf(s3a(0, e, 10 ** 6, 30)['sv'], 2)] for e in INC])

E_tz = s3a(1, 40000, 3000, 18)
E_se = s3a(0, 70000, 14000, 28)
E_k = s3a(1, 95000, 7258, 30, 7258)
E_k_no = s3a(1, 95000, 5000, 30, 7258)
E_hi = s3a(1, 150000, 7258, 38)
E27 = s3a(1, 90000, 7373, 25, y=2027)

form = '''<form class="card" id="form" onsubmit="return false"><h2>Ihre Angaben</h2><label class="f"><span>Steuerjahr</span><select id="y"><option value="2026" selected>2026</option><option value="2027">2027</option></select></label><label class="f"><span>Pensionskasse (2. Säule)</span><select id="p"><option value="1" selected>Ja, angeschlossen</option><option value="0">Nein (z. B. Selbständige)</option></select></label><label class="f"><span>Erwerbseinkommen pro Jahr (CHF)</span><input id="e" inputmode="decimal" value="90’000"><small>Nur ohne Pensionskasse relevant (20 %-Grenze). Bei Selbständigen: AHV-pflichtiges Einkommen aus der Tätigkeit.</small></label><label class="f"><span>Ordentliche Einzahlung (CHF)</span><input id="a" inputmode="decimal" value="7’258"></label><label class="f"><span>Nachzahlung für frühere Jahre (CHF)</span><input id="k" inputmode="decimal" value="0"><small>Einkauf für Lücken ab 2025. Nur möglich, wenn die ordentliche Einzahlung voll ist.</small></label><label class="f"><span>Grenzsteuersatz (%)</span><input id="s" inputmode="decimal" value="25"><small>Steuersatz auf den letzten verdienten Franken (Bund, Kanton, Gemeinde zusammen).</small></label></form>'''

calc = '''function calc(){const y=$('y')?$('y').value:'2026',M={2026:[7258,36288],2027:[7373,36864]}[y]||[7258,36288],p=+$('p').value,e=num('e'),max=p?M[0]:Math.min(.2*e,M[1]),a=num('a'),ded=Math.min(a,max),k=$('k')?num('k'):0,full=a>=max&&max>0,kd=full?Math.min(k,M[0]):0,s=num('s')/100,sv=(ded+kd)*s;
 const r=[['Maximalbetrag '+y,mf(max)],['Abziehbare Einzahlung',mf(ded)],['Über dem Maximum',mf(Math.max(0,a-max)),a>max?'neg':'']];
 if(k>0)r.push(['Nachzahlung abziehbar',full?mf(kd)+(k>M[0]?' (max. '+mf(M[0])+')':''):'0 – zuerst ordentlich '+mf(max)+' einzahlen',full?'':'neg']);
 r.push(['Abzug total',mf(ded+kd)],['Kosten nach Steuern',mf(a+(full?k:0)-sv)],['Grenzsteuersatz',pc(s,1)]);
 return big('Steuerersparnis (Schätzung)',mf(sv,2),'Abzug '+mf(ded+kd)+' · '+y)+kv(r)}
'''

ART = f'''<h2 id="betrag">Wie viel darf ich 2026 und 2027 einzahlen?</h2>
<p>Wer angestellt ist und eine Pensionskasse hat, darf 2026 höchstens <b>CHF 7’258</b> in die Säule 3a einzahlen. Ab 2027 sind es CHF 7’373. Das ist fast immer die Zahl, die man sucht. Säule 3a heisst die gebundene Selbstvorsorge: ein Konto oder eine Police, deren Geld bis kurz vor der Pensionierung blockiert ist und dafür Steuern spart.</p>
<p>Ohne Pensionskasse, also meistens als Selbständige, gilt eine andere Grenze: 20 % des Erwerbseinkommens, höchstens CHF 36’288 im Jahr 2026 und CHF 36’864 im Jahr 2027. Die Beträge legt der Bundesrat fest und passt sie an, wenn die AHV-Renten steigen. Das ist für 2027 der Fall.</p>
''' + table(['', '2026', '2027'], [
    ['Mit Pensionskasse («kleiner» Betrag)', 'CHF 7’258', 'CHF 7’373'],
    ['Ohne Pensionskasse', '20 % des Erwerbseinkommens, max. CHF 36’288', '20 % des Erwerbseinkommens, max. CHF 36’864'],
    ['Pro Monat verteilt (mit PK)', chf(7258 / 12, 2), chf(7373 / 12, 2)],
    ['Nachzahlung (Einkauf) pro Jahr, zusätzlich', 'bis CHF 7’258, nur für die Lücke 2025', 'bis CHF 7’373, für Lücken 2025 und 2026']]) + f'''
<p>Wer im Rechner oben «2027» wählt, bekommt die neuen Beträge. Wichtig für Dezember 2026: Was Sie jetzt noch einzahlen, zählt für 2026 und damit höchstens CHF 7’258. Die CHF 115 mehr gelten erst für Einzahlungen im neuen Jahr.</p>

<h2 id="ersparnis">So viel Steuern spart die Säule 3a</h2>
<p>Ein Beispiel vorweg: Sie zahlen CHF 7’258 ein und Ihr Grenzsteuersatz liegt bei 25 %. Dann sinkt Ihre Steuerrechnung um etwa <b>{chf(D['sv'], 2)}</b>. Der Grenzsteuersatz ist der Prozentsatz, den Sie auf den letzten verdienten Franken zahlen, Bund, Kanton und Gemeinde zusammen. Er ist höher als Ihr durchschnittlicher Steuersatz, weil die Steuer progressiv ist.</p>
<p>Die Rechnung ist simpel: Abzug mal Grenzsteuersatz. Mehr macht der Rechner nicht, und mehr braucht es für eine Schätzung auch nicht. Den eigenen Grenzsteuersatz finden Sie, indem Sie im Steuerrechner der ESTV einmal mit und einmal ohne den 3a-Abzug rechnen und die Differenz durch den Abzug teilen.</p>
<div id="ersparnis-tabelle">{T_SV}</div>
<p class="note">Berechnet mit der Formel dieses Rechners: Abzug × Grenzsteuersatz. Kosten nach Steuern = Einzahlung minus Ersparnis.</p>
<p>Bei 30 % Grenzsteuersatz kosten Sie CHF 7’258 auf dem 3a-Konto effektiv nur {chf(s3a(s=30)['net'], 2)}. Darum lohnt sich die Säule 3a fast immer, sobald man Steuern zahlt. Wer wenig verdient und kaum Steuern zahlt, spart dagegen wenig und bindet sein Geld trotzdem für Jahrzehnte. In diesem Fall würde ich zuerst eine Reserve von einigen Monatslöhnen auf einem normalen Konto aufbauen.</p>

<h2 id="faelle">Fünf Fälle aus dem Alltag</h2>
<h3>Teilzeit mit kleinem Budget</h3>
<p>Eine Pflegefachfrau mit 60 % Pensum, CHF 40’000 Lohn und Pensionskasse, schafft dieses Jahr CHF 3’000. Bei geschätzt 18 % Grenzsteuersatz spart sie {chf(E_tz['sv'], 2)}. Die Obergrenze bleibt für sie CHF 7’258, auch bei Teilzeit. Den Rest kann sie dieses Jahr nicht mehr nachholen, aber ab dem nächsten Jahr als Einkauf, wenn sie dann den vollen Betrag schafft.</p>
<h3>Selbständiger Grafiker ohne Pensionskasse</h3>
<p>Er verdient CHF 70’000. 20 % davon sind {chf(E_se['mx'])}, das ist seine Grenze. Zahlt er CHF 14’000 ein und liegt bei 28 % Grenzsteuersatz, spart er {chf(E_se['sv'], 2)}. Die CHF 7’258 gelten für ihn nicht. Erst ab CHF 181’440 Einkommen erreicht er den Höchstbetrag von CHF 36’288.</p>
<h3>Nachzahlung für 2025</h3>
<p>Ein Angestellter mit CHF 95’000 Lohn hat 2025 nichts in die Säule 3a einbezahlt. 2026 zahlt er zuerst die vollen CHF 7’258 für dieses Jahr und dann CHF 7’258 für die Lücke 2025. Abziehen kann er zusammen {chf(E_k['tot'])}. Bei 30 % Grenzsteuersatz spart er so {chf(E_k['sv'], 2)} statt {chf(s3a(1, 95000, 7258, 30)['sv'], 2)}.</p>
<p>Zahlt er dagegen nur CHF 5’000 ordentlich ein, ist keine Nachzahlung möglich. Der Rechner zeigt dann bei der Nachzahlung 0 und den Hinweis, zuerst den ordentlichen Beitrag zu füllen.</p>
<h3>Hoher Lohn, hoher Steuersatz</h3>
<p>Bei CHF 150’000 Lohn und 38 % Grenzsteuersatz bringt der volle Betrag {chf(E_hi['sv'], 2)} weniger Steuern. Mehr als CHF 7’258 geht trotzdem nicht, solange eine Pensionskasse besteht. Für mehr Abzüge kommt in diesem Fall ein freiwilliger Einkauf in die Pensionskasse in Frage, falls der Vorsorgeausweis eine Lücke zeigt.</p>
<h3>2027 mit neuem Maximum</h3>
<p>Zahlt jemand mit Pensionskasse 2027 die vollen CHF 7’373 und liegt bei 25 %, spart er {chf(E27['sv'], 2)}, also {chf(E27['sv'] - D['sv'], 2)} mehr als 2026. Ein Dauerauftrag von {chf(7373 / 12, 2)} pro Monat trifft das Maximum ziemlich genau.</p>

<h2 id="selbstaendig">Ohne Pensionskasse: die 20-%-Regel</h2>
<div id="se-tabelle">{T_SE}</div>
<p class="note">Grenze = 20 % des Erwerbseinkommens, höchstens der Höchstbetrag des Jahres. Ersparnis = Grenze × 30 % (Annahme).</p>
<p>Die 20 % beziehen sich auf das Erwerbseinkommen, also bei Selbständigen auf das Einkommen aus der Tätigkeit, nicht auf den Umsatz. Wer ein schlechtes Jahr hat, darf entsprechend weniger einzahlen. Zu viel Einbezahltes ist nicht abziehbar; klären Sie in diesem Fall mit dem Anbieter, wie das Geld zurückkommt.</p>
<p>Auch Angestellte können in diese Gruppe fallen: wer zum Beispiel unter der BVG-Eintrittsschwelle verdient und deshalb keiner Pensionskasse angehört.</p>

<h2 id="nachzahlung">Nachzahlen: die neue Regel seit 2025</h2>
<p>Seit 1. Januar 2025 darf man Jahre, in denen man nicht oder nicht voll eingezahlt hat, später nachholen. Das heisst offiziell Einkauf in die Säule 3a. Die Bedingungen sind eng:</p>
<ul>
<li>Nur Lücken ab dem Jahr 2025 zählen. Was 2024 oder früher fehlte, ist verloren.</li>
<li>Zurück geht es höchstens zehn Jahre.</li>
<li>Pro Jahr dürfen Sie höchstens den kleinen Betrag nachzahlen: 2026 CHF 7’258, 2027 CHF 7’373. Das gilt auch für Selbständige ohne Pensionskasse.</li>
<li>Zuerst muss der ordentliche Beitrag des laufenden Jahres voll einbezahlt sein.</li>
<li>Sie brauchen ein AHV-pflichtiges Erwerbseinkommen, sowohl im Jahr der Lücke als auch im Jahr der Nachzahlung.</li>
<li>Sobald Sie Altersleistungen aus der Säule 3a beziehen, sind keine Einkäufe mehr möglich.</li>
</ul>
<p>Die Nachzahlung ist im Jahr der Einzahlung voll vom steuerbaren Einkommen abziehbar. Eine Lücke lässt sich nur mit einer einzigen Zahlung schliessen, eine Zahlung kann aber mehrere Lücken auf einmal schliessen. Der Anbieter verlangt vorher einen schriftlichen Antrag und prüft die Angaben.</p>
<p>Für wen lohnt sich das? Vor allem für Leute, deren Einkommen schwankt: ein Jahr Elternzeit mit wenig Geld, danach wieder voll arbeiten. Wer in einem guten Jahr nachzahlt, spart zu einem höheren Grenzsteuersatz. Der Haken: 2025 war das erste Jahr. Grosse Summen nachzahlen kann man frühestens in einigen Jahren, und wer jedes Jahr voll einzahlt, braucht die Regel gar nicht.</p>

<h2 id="wer">Wer darf einzahlen?</h2>
<p>Voraussetzung ist ein AHV-pflichtiges Erwerbseinkommen. Das haben Angestellte und Selbständige, aber auch Personen, die Taggelder der Arbeitslosenversicherung beziehen. Wer gar nicht erwerbstätig ist, etwa Hausfrauen und Hausmänner ohne Lohn, darf nicht einzahlen. Bei Ehepaaren entscheidet jede Person für sich: Arbeiten beide, kann jede und jeder ein eigenes 3a-Konto haben und den Höchstbetrag ausschöpfen.</p>
<p>Anbieter sind nur Bankstiftungen und Versicherungen. Bei der Bank ist es ein 3a-Konto oder ein 3a-Depot mit Fonds, bei der Versicherung eine gebundene Police. Für den Abzug in der Steuererklärung braucht es die Bescheinigung des Anbieters, die Sie Anfang Jahr bekommen.</p>

<h2 id="bezug">Wann bekomme ich das Geld zurück?</h2>
<p>Normal ist der Bezug frühestens fünf Jahre vor dem AHV-Referenzalter, für Männer also ab 60. Wer weiterarbeitet, darf bis fünf Jahre nach dem Referenzalter einzahlen und das Geld so lange liegen lassen. Früher geht es nur in bestimmten Fällen:</p>
<ul>
<li>Kauf von selbst bewohntem Wohneigentum oder Rückzahlung der Hypothek</li>
<li>Aufnahme einer selbständigen Erwerbstätigkeit</li>
<li>endgültiges Verlassen der Schweiz</li>
<li>Bezug einer ganzen IV-Rente</li>
<li>Einkauf in die Pensionskasse</li>
</ul>
<p>Bei der Auszahlung wird eine Steuer fällig, getrennt vom übrigen Einkommen. Beim Bund wird diese Kapitalleistung zu einem Fünftel des normalen Tarifs besteuert, ohne Sozialabzüge. Kanton und Gemeinde haben eigene Regeln. Weil auch diese Steuer progressiv ist, verteilen viele den Bezug auf mehrere Konten und mehrere Jahre. Wie viel das bringt, hängt vom Wohnkanton ab.</p>

<h2 id="wenn">Was ändert sich, wenn…</h2>
<ul>
<li><b>…ich erst im Dezember einzahle?</b> Steuerlich nichts, solange das Geld noch im Steuerjahr auf dem 3a-Konto ankommt. Rechnen Sie ein paar Tage für die Überweisung ein; ich würde nicht bis zum letzten Arbeitstag warten.</li>
<li><b>…ich mitten im Jahr selbständig werde?</b> Ob der kleine oder der grosse Betrag gilt, hängt davon ab, ob Sie einer Pensionskasse angehören. Bei einem Wechsel im Lauf des Jahres fragen Sie am besten beim kantonalen Steueramt nach, bevor Sie mehr als CHF 7’258 einzahlen.</li>
<li><b>…ich 2026 arbeitslos werde?</b> Mit ALV-Taggeldern haben Sie weiterhin ein AHV-pflichtiges Einkommen und dürfen einzahlen. Die Steuerersparnis ist dann meist kleiner.</li>
<li><b>…mein Grenzsteuersatz 10 Prozentpunkte höher liegt?</b> Bei CHF 7’258 sind das CHF 725.80 mehr Ersparnis pro Jahr.</li>
</ul>
'''

FAQ = [
    ('Wie viel darf ich 2026 in die Säule 3a einzahlen?',
     'Mit Pensionskasse höchstens CHF 7’258. Ohne Pensionskasse 20 % des Erwerbseinkommens, maximal CHF 36’288.'),
    ('Wie hoch ist der Säule-3a-Maximalbetrag 2027?',
     'Ab 1. Januar 2027 CHF 7’373 mit Pensionskasse und höchstens CHF 36’864 ohne Pensionskasse. Der Bundesrat hat die Beträge am 2. Oktober 2026 festgelegt.'),
    ('Wie viel Steuern spare ich mit CHF 7’258?',
     f'Etwa Einzahlung mal Grenzsteuersatz: bei 20 % {chf(s3a(s=20)["sv"], 2)}, bei 25 % {chf(D["sv"], 2)}, bei 30 % {chf(s3a(s=30)["sv"], 2)}. Den genauen Wert zeigt die Steuerrechnung.'),
    ('Kann ich verpasste Jahre in der Säule 3a nachzahlen?',
     'Ja, aber nur Lücken ab 2025. Pro Jahr höchstens der kleine Betrag (2026: CHF 7’258), nur wenn der ordentliche Beitrag voll bezahlt ist und Sie in beiden Jahren AHV-pflichtiges Erwerbseinkommen haben. Zurück geht es maximal zehn Jahre.'),
    ('Ist die Nachzahlung in die Säule 3a steuerlich abziehbar?',
     'Ja, voll im Jahr, in dem Sie nachzahlen. Zusammen mit dem ordentlichen Beitrag sind 2026 so bis CHF 14’516 Abzug möglich, wenn Sie 2025 nichts einbezahlt haben.'),
    ('Was passiert, wenn ich zu viel einzahle?',
     'Der Betrag über dem Maximum ist nicht abziehbar. Klären Sie mit dem Anbieter, wie die Überzahlung zurückkommt.'),
    ('Darf ich ohne Erwerbseinkommen in die Säule 3a einzahlen?',
     'Nein. Es braucht ein AHV-pflichtiges Erwerbseinkommen. Wer Taggelder der Arbeitslosenversicherung bezieht, darf weiter einzahlen.'),
    ('Ab wann kann ich das Säule-3a-Geld beziehen?',
     'Frühestens fünf Jahre vor dem AHV-Referenzalter. Früher nur für Wohneigentum, Selbständigkeit, Auswanderung, eine ganze IV-Rente oder einen Einkauf in die Pensionskasse.'),
    ('Wie wird die Auszahlung besteuert?',
     'Getrennt vom übrigen Einkommen. Beim Bund zu einem Fünftel des normalen Tarifs, ohne Sozialabzüge. Kanton und Gemeinde haben eigene Tarife.'),
    ('Gilt für Teilzeitangestellte ein tieferer Höchstbetrag?',
     'Nein. Mit Pensionskasse gilt der volle Betrag von CHF 7’258, egal wie hoch das Pensum ist. Die 20-%-Grenze gilt nur ohne Pensionskasse.'),
]

SRC = (f'<p class="note">Quellen (geprüft am {CHK}): '
       '<a href="https://www.bsv.admin.ch/de/die-dritte-saeule" rel="nofollow">BSV – Die dritte Säule</a>; '
       '<a href="https://www.bsv.admin.ch/de/beitrag-3-sauele" rel="nofollow">BSV – Beitrag 3. Säule</a>; '
       '<a href="https://www.bsv.admin.ch/de/newnsb/BqB41FVYi5FB" rel="nofollow">Bundesrat/BSV – Anpassungen per 1.1.2027 (2.10.2026)</a>; '
       '<a href="https://www.admin.ch/gov/de/start/dokumentation/medienmitteilungen/bundesrat.msg-id-103044.html" rel="nofollow">Bundesrat – Einkäufe in die Säule 3a (6.11.2024)</a>; '
       '<a href="https://www.newsd.admin.ch/newsd/message/attachments/90369.pdf" rel="nofollow">EDI/BSV – Erläuterungen zur Änderung BVV 3</a>; '
       '<a href="https://sozialversicherungen.admin.ch/de/d/20606/download" rel="nofollow">BSV – Mitteilungen über die berufliche Vorsorge Nr. 165</a>; '
       '<a href="https://www.estv.admin.ch/dam/de/sd-web/oQ0wWcDmCJTS/2a-2026-de.pdf" rel="nofollow">ESTV – Wegleitung 2026 (Formular 2a)</a>. '
       'Beispiele mit der Formel dieses Rechners berechnet. Unverbindliche Schätzung; massgebend ist die Steuerveranlagung.</p>')

ART += '<h2 id="faq" style="margin-top:22px">Häufige Fragen</h2>' + ''.join(f'<h3>{q_}</h3><p>{a_}</p>' for q_, a_ in FAQ) + SRC

TITLE = 'Säule 3a Rechner 2026/2027 – Maximalbetrag CHF 7’258 / 7’373'
DESC = 'Säule 3a: 2026 max. CHF 7’258, ab 2027 CHF 7’373 (ohne Pensionskasse 20 % bis 36’288 / 36’864). Steuerersparnis und Nachzahlung für Lücken ab 2025.'

if __name__ == '__main__':
    out = build(P, TITLE, DESC, ART, FAQ, form=form, calc=calc)
    add_top(out, [('Von', 'Hong Life Rechner'), ('Geprüft', CHK), ('Quellen', 'BSV, Bundesrat, ESTV')],
            [('form', 'Rechner'), ('betrag', 'Maximalbetrag 2026/2027'), ('ersparnis', 'Steuerersparnis'), ('faelle', 'Fünf Fälle'),
             ('selbstaendig', '20-%-Regel'), ('nachzahlung', 'Nachzahlen seit 2025'), ('wer', 'Wer darf einzahlen?'),
             ('bezug', 'Bezug und Steuer'), ('wenn', 'Was ändert sich, wenn…'), ('faq', 'Häufige Fragen')],
            toc_title='Auf dieser Seite', views=('#ersparnis-tabelle', 'de'))
    print(out)
