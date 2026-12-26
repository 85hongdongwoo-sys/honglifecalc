"""/de/arbeitslosengeld-rechner.html (2026-12-15) — Deutsch (de-DE), Arbeitslosengeld I.

Rechner (Input-IDs b, kl, k bleiben; neu: alt, mon für die Anspruchsdauer):
- Steuerklasse II zog den Entlastungsbetrag für Alleinerziehende (§ 24b EStG, 4.260 €) nicht ab → Lohnsteuer zu hoch,
  ALG zu niedrig (3.500 € brutto, Kind: 1.581 € statt 1.648 €). Nur diese Seite nutzt diesen Code (Unterseiten sind statisch).
- Steuerklasse V jetzt direkt mit st56() (gleiche Formel wie build/patch_de_stkl5.py), Label ohne „Näherung“.
- Ergebnis zeigt Bemessungsentgelt, Abzüge pro Tag, Anspruchsdauer (§ 147) und Summe über die ganze Bezugszeit.

Offizielle Quellen, geprüft am 15.12.2026:
- § 153 SGB III (Leistungsentgelt: 20 % SV-Pauschale, Lohnsteuer, Soli; Steuerklasse zu Jahresbeginn; Wechsel Abs. 3)
  https://www.gesetze-im-internet.de/sgb_3/__153.html
- § 147 SGB III (Anspruchsdauer 12→6, 16→8, 20→10, 24→12, 30/50→15, 36/55→18, 48/58→24; kurze Anwartschaft 6→3, 8→4, 10→5)
  https://www.gesetze-im-internet.de/sgb_3/__147.html
- BA Merkblatt 1 für Arbeitslose: 60 %/67 %, Kind nach § 32 EStG, Monat = 30 Tage, Anwartschaft 12 Monate in 30 Monaten,
  Bemessungsrahmen 1 Jahr (2 Jahre bei < 150 Tagen), Sperrzeiten 12 Wochen / 1 Woche / 2 Wochen, 21 Wochen → Anspruch erlischt,
  arbeitsuchend 3 Monate vorher bzw. binnen 3 Tagen; KV/PV/RV werden gezahlt.
  https://www.arbeitsagentur.de/datei/merkblatt-fuer-arbeitslose_ba036520.pdf
- BA Fachliche Weisung § 155 SGB III (gültig ab 01.01.2026): Freibetrag 165 €/Monat, unter 15 Std./Woche (§ 138 Abs. 3)
  https://www.arbeitsagentur.de/datei/fachliche-weisung-sgb-iii-155-anrechnung-von-nebeneinkommen_ba147782.pdf
- Bundesregierung, Beitragsbemessungsgrenzen: RV allgemein 2026 8.450 €/Monat (101.400 €/Jahr), 2027 8.850 €/Monat
  https://www.bundesregierung.de/breg-de/suche/beitragsbemessungsgrenzen-2027-2454638
- § 32b Abs. 1 Nr. 1 a EStG: Arbeitslosengeld unterliegt dem Progressionsvorbehalt. https://www.gesetze-im-internet.de/estg/__32b.html
- § 24b Abs. 2 EStG: Entlastungsbetrag 4.260 €, +240 € je weiteres Kind. https://www.gesetze-im-internet.de/estg/__24b.html
- BMAS PM 01.07.2026: Bürgergeld heißt seit 1.7.2026 Grundsicherungsgeld.
  https://www.bmas.de/DE/Service/Presse/Pressemitteilungen/2026/umgestaltung-der-grundsicherung-tritt-in-kraft.html
Nicht verwendet (nicht amtlich geprüft): Regelsatz Grundsicherungsgeld 2027, Verkürzung der Anspruchsdauer durch Sperrzeit (§ 148),
Grenze 1,5 × Bezugsgröße 2026 für die kurze Anwartschaft, Lohnsteuertabellen 2027.
"""
import sys, math; sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/de/arbeitslosengeld-rechner.html'
CHK = '15. Dezember 2026'
BBG = 101400


def est(z):
    z = math.floor(max(0, z))
    if z <= 12348: t = 0
    elif z <= 17799: y = (z - 12348) / 1e4; t = (914.51 * y + 1400) * y
    elif z <= 69878: q = (z - 17799) / 1e4; t = (173.10 * q + 2397) * q + 1034.87
    elif z <= 277825: t = .42 * z - 11135.63
    else: t = .45 * z - 19470.38
    return math.floor(t)


def soli(l, j):
    fg = 40700 if j else 20350
    return 0 if l <= fg else min(l * .055, (l - fg) * .119)


def st56(x):
    x = math.floor(max(0, x)); W1, W2, W3 = 14071, 34939, 222260
    up = lambda z: max(2 * (est(z * 1.25) - est(z * .75)), math.floor(z * .14))
    if x > W2:
        s = up(W2)
        return math.floor(s + (W3 - W2) * .42 + (x - W3) * .45) if x > W3 else math.floor(s + (x - W2) * .42)
    s = up(x)
    if x > W1:
        s = min(s, math.floor(up(W1) + (x - W1) * .42))
    return s


def alg(b, kl='1', kind=False):
    b = min(b, BBG / 12); y = b * 12; sv = y * .2
    zve = max(0, y - 1230 - 36 - sv - (4260 if kl == '2' else 0))
    l = 2 * est(zve / 2) if kl == '3' else st56(zve) if kl == '5' else est(zve)
    so = soli(l, kl == '3'); le = (y - sv - l - so) / 365; r = .67 if kind else .6
    return dict(be=y / 365, sv=sv / 365, lst=l / 365, so=so / 365, le=le, ts=le * r, mon=le * r * 30)


def dauer(mo, al):
    for m, a, d in ((48, 58, 24), (36, 55, 18), (30, 50, 15), (24, 0, 12), (20, 0, 10), (16, 0, 8), (12, 0, 6)):
        if mo >= m and al >= a:
            return d
    return 0


def e(x, d=2):
    return f'{x:,.{d}f}'.replace(',', 'X').replace('.', ',').replace('X', '.') + ' €'


form = ('<form class="card" id="form" onsubmit="return false"><h2>Ihre Angaben</h2>'
        '<label class="f"><span>Brutto pro Monat (letzte 12 Monate)</span><input id="b" inputmode="decimal" value="3.500"></label>'
        '<label class="f"><span>Steuerklasse zu Jahresbeginn</span><select id="kl"><option value="1" selected>I</option><option value="2">II (alleinerziehend)</option>'
        '<option value="3">III</option><option value="4">IV</option><option value="5">V</option></select></label>'
        '<label class="chk"><input type="checkbox" id="k"> Mindestens ein Kind (67 %)</label>'
        '<label class="f"><span>Alter bei Arbeitslosigkeit</span><input id="alt" inputmode="numeric" value="40"></label>'
        '<label class="f"><span>Versicherte Monate in den letzten 5 Jahren</span><input id="mon" inputmode="numeric" value="60"></label></form>')

calc = r'''function st56(x){x=Math.floor(Math.max(0,x));const W1=14071,W2=34939,W3=222260;const up=z=>Math.max(2*(TX.est(z*1.25)-TX.est(z*.75)),Math.floor(z*.14));if(x>W2){let s=up(W2);return x>W3?Math.floor(s+(W3-W2)*.42+(x-W3)*.45):Math.floor(s+(x-W2)*.42)}let s=up(x);if(x>W1){const h=Math.floor(up(W1)+(x-W1)*.42);if(h<s)s=h}return s}
function dauer(mo,al){const t=[[48,58,24],[36,55,18],[30,50,15],[24,0,12],[20,0,10],[16,0,8],[12,0,6]];for(const r of t)if(mo>=r[0]&&al>=r[1])return r[2];return 0}
function calc(){const bi=num('b'),b=Math.min(bi,T.bbgRV/12),y=b*12,kl=$('kl').value,sv=y*.2,zve=Math.max(0,y-T.wkp-T.sap-sv-(kl==='2'?T.alleinerz:0)),lst=kl==='3'?TX.estSplit(zve):kl==='5'?st56(zve):TX.est(zve),so=TX.soli(lst,kl==='3'),le=(y-sv-lst-so)/365,r=$('k').checked?.67:.6,ts=le*r,a=ts*30;
 if(!bi)return big('Arbeitslosengeld pro Monat (ca.)','—','Brutto eintragen');
 const d=dauer(num('mon'),num('alt'));
 return big('Arbeitslosengeld pro Monat (ca.)',eur(a),pc(r,0)+' des Leistungsentgelts · '+eur2(ts)+' pro Tag')+kv([['Bemessungsentgelt pro Tag',eur2(y/365)],['− SV-Pauschale 20 %',eur2(sv/365)],['− Lohnsteuer (Kl. '+['','I','II','III','IV','V'][+kl]+')',eur2(lst/365)],['− Solidaritätszuschlag',eur2(so/365)],['Leistungsentgelt pro Tag',eur2(le),'t'],['Tagessatz ('+pc(r,0)+')',eur2(ts)],['Anspruchsdauer',d?d+' Monate':'kein Anspruch (unter 12 Monaten)'],['Summe über die ganze Dauer',d?eur(a*d):'—','t']])+(bi>T.bbgRV/12?'<p class="note">Über der Beitragsbemessungsgrenze von 8.450 € im Monat zählt nur dieser Betrag.</p>':'')+'<p class="note">Näherung; die Agentur für Arbeit rechnet mit der amtlichen Lohnsteuer-Formel und Ihrem tatsächlichen Brutto im Bemessungszeitraum.</p>'}'''

ex = [(2000, '1', 0, 'Teilzeit oder Einstieg'), (2800, '1', 0, 'Verkäuferin, Vollzeit'), (3500, '1', 0, 'Facharbeiter, ledig'),
      (3500, '1', 1, 'wie oben, mit Kind'), (3500, '3', 1, 'verheiratet, Klasse III, Kind'), (3500, '5', 0, 'verheiratet, Klasse V'),
      (3500, '2', 1, 'alleinerziehend, Klasse II'), (4500, '1', 0, 'Ingenieurin, ledig'), (6000, '1', 0, 'Teamleiter, ledig'),
      (9000, '1', 0, 'über der Bemessungsgrenze')]
KL = {'1': 'I', '2': 'II', '3': 'III', '4': 'IV', '5': 'V'}
rows = []
R = {}
for b, kl, k, lab in ex:
    a = alg(b, kl, k); R[(b, kl, k)] = a
    rows.append([lab, e(b, 0), KL[kl], '67 %' if k else '60 %', e(a['le']), e(a['ts']), '<b>' + e(a['mon']) + '</b>'])
for kk, v in R.items():
    print(kk, round(v['mon'], 2), round(v['ts'], 2), round(v['le'], 2))
A = R[(3500, '1', 0)]; AK = R[(3500, '1', 1)]; A3 = R[(3500, '3', 1)]; A5 = R[(3500, '5', 0)]; A2 = R[(3500, '2', 1)]
H0 = alg(9000, '1', 0); H1 = alg(9000, '1', 1)
old2 = alg(3500, '1', 1)  # alte Berechnung Klasse II = wie I
print('hoechst', H0['mon'], H1['mon'], 'kl2 alt/neu', old2['mon'], A2['mon'])

dz = table(['Versicherte Monate (in 5 Jahren)', 'Alter', 'Anspruchsdauer'],
           [['12', '–', '6 Monate'], ['16', '–', '8 Monate'], ['20', '–', '10 Monate'], ['24', '–', '12 Monate'],
            ['30', 'ab 50', '15 Monate'], ['36', 'ab 55', '18 Monate'], ['48', 'ab 58', '24 Monate']])
kurz = table(['Versicherte Monate (in 30 Monaten)', 'Anspruchsdauer'], [['6', '3 Monate'], ['8', '4 Monate'], ['10', '5 Monate']])
sumrows = []
for mo, al in ((12, 30), (24, 40), (36, 52), (48, 56), (60, 59)):
    d = dauer(mo, al); sumrows.append([f'{mo} Monate', f'{al} Jahre', f'{d} Monate', e(A['mon'] * d, 0)])
sumt = table(['Versichert', 'Alter', 'Dauer', 'Summe bei 3.500 € (Kl. I, ohne Kind)'], sumrows)

BOX = ('<p class="hl-ans" style="background:#F3F8FF;border:1px solid #D6E6FD;border-radius:12px;padding:12px 14px;margin:0 0 14px;line-height:1.6">'
       'Arbeitslosengeld I beträgt 60 % des pauschal berechneten Nettolohns, mit Kind 67 %. '
       f'Bei 3.500 € brutto in Steuerklasse I sind das 2026 rund <b>{e(A["mon"], 0)}</b> im Monat, mit Kind rund {e(AK["mon"], 0)}. '
       'Gezahlt wird je nach Alter und Versicherungszeit 6 bis 24 Monate (§ 147 SGB III).</p>')

FAQ = [
    ('Wie viel Arbeitslosengeld bekomme ich bei 3.500 € brutto?',
     f'In Steuerklasse I ohne Kind rund {e(A["mon"], 0)} im Monat, mit Kind rund {e(AK["mon"], 0)}. In Steuerklasse III mit Kind sind es rund {e(A3["mon"], 0)}, '
     f'in Klasse V nur rund {e(A5["mon"], 0)}. Das sind Näherungen nach der Formel dieses Rechners.'),
    ('Wie wird das Arbeitslosengeld berechnet?',
     'Die Agentur für Arbeit teilt Ihr beitragspflichtiges Brutto der letzten 12 Monate durch die Kalendertage. Davon zieht sie 20 % Sozialversicherungspauschale, '
     'die Lohnsteuer nach Ihrer Steuerklasse und den Solidaritätszuschlag ab (§ 153 SGB III). Vom Ergebnis gibt es 60 % oder 67 % pro Tag, ein Monat zählt 30 Tage.'),
    ('Wie lange bekomme ich Arbeitslosengeld?',
     'Mindestens 12 versicherte Monate ergeben 6 Monate Anspruch, 24 Monate ergeben 12 Monate. Länger geht es nur mit Alter: ab 50 bis 15 Monate, ab 55 bis 18 Monate, '
     'ab 58 bis 24 Monate (§ 147 SGB III). Gezählt werden die versicherten Monate in den letzten fünf Jahren.'),
    ('Was ist der Höchstsatz beim Arbeitslosengeld 2026?',
     f'Berücksichtigt wird Brutto nur bis zur Beitragsbemessungsgrenze von 8.450 € im Monat. In Steuerklasse I ohne Kind ergibt das nach diesem Rechner rund {e(H0["mon"], 0)}, '
     f'mit Kind rund {e(H1["mon"], 0)} im Monat. Ab 2027 steigt die Grenze auf 8.850 €.'),
    ('Wird Kirchensteuer vom Arbeitslosengeld abgezogen?',
     'Nein. § 153 SGB III nennt nur die Sozialversicherungspauschale, die Lohnsteuer und den Solidaritätszuschlag. Kirchensteuer spielt für die Höhe keine Rolle.'),
    ('Muss ich Arbeitslosengeld versteuern?',
     'Das Arbeitslosengeld selbst ist steuerfrei, unterliegt aber dem Progressionsvorbehalt (§ 32b EStG). Es erhöht den Steuersatz auf Ihr übriges Einkommen im selben Jahr. '
     'Wer nur einen Teil des Jahres arbeitslos war, muss deshalb oft etwas nachzahlen.'),
    ('Lohnt sich ein Wechsel der Steuerklasse vor der Arbeitslosigkeit?',
     'Für Ehepaare kann Klasse III statt V mehr Arbeitslosengeld bringen. Maßgeblich ist aber die Steuerklasse zu Beginn des Jahres. Ein späterer Wechsel zählt nur, '
     'wenn er zum Verhältnis der Einkommen passt oder zu weniger Arbeitslosengeld führt (§ 153 Abs. 3 SGB III). Ein Wechsel nur wegen der Kündigung geht meist ins Leere.'),
    ('Wie viel darf ich zum Arbeitslosengeld dazuverdienen?',
     'Unter 15 Stunden pro Woche bleiben Sie arbeitslos. Vom Nebenverdienst bleiben nach Steuern, Sozialabgaben und Werbungskosten 165 € im Monat frei, '
     'der Rest wird vom Arbeitslosengeld abgezogen (§ 155 SGB III).'),
    ('Was passiert bei einer Eigenkündigung?',
     'Wer ohne wichtigen Grund selbst kündigt oder einen Aufhebungsvertrag unterschreibt, bekommt in der Regel eine Sperrzeit von 12 Wochen. In dieser Zeit wird kein Arbeitslosengeld gezahlt. '
     'Kommen insgesamt 21 Wochen Sperrzeit zusammen, erlischt der Anspruch ganz.'),
    ('Wann muss ich mich arbeitsuchend melden?',
     'Spätestens drei Monate vor dem Ende des Jobs. Erfahren Sie es kurzfristiger, innerhalb von drei Tagen. Wer zu spät dran ist, riskiert eine Sperrzeit von einer Woche. '
     'Die Meldung geht online bei der Bundesagentur für Arbeit, danach folgt die Arbeitslosmeldung.'),
]

SRC = (f'<p class="note">Quellen (geprüft am {CHK}): '
       '<a href="https://www.gesetze-im-internet.de/sgb_3/__153.html" rel="nofollow">§ 153 SGB III – Leistungsentgelt</a>; '
       '<a href="https://www.gesetze-im-internet.de/sgb_3/__147.html" rel="nofollow">§ 147 SGB III – Anspruchsdauer</a>; '
       '<a href="https://www.arbeitsagentur.de/datei/merkblatt-fuer-arbeitslose_ba036520.pdf" rel="nofollow">Bundesagentur für Arbeit – Merkblatt 1 für Arbeitslose</a>; '
       '<a href="https://www.arbeitsagentur.de/datei/fachliche-weisung-sgb-iii-155-anrechnung-von-nebeneinkommen_ba147782.pdf" rel="nofollow">BA – Fachliche Weisungen § 155 SGB III (ab 01.01.2026)</a>; '
       '<a href="https://www.bundesregierung.de/breg-de/suche/beitragsbemessungsgrenzen-2027-2454638" rel="nofollow">Bundesregierung – Beitragsbemessungsgrenzen 2026/2027</a>; '
       '<a href="https://www.gesetze-im-internet.de/estg/__32b.html" rel="nofollow">§ 32b EStG</a>; '
       '<a href="https://www.gesetze-im-internet.de/estg/__24b.html" rel="nofollow">§ 24b EStG</a>; '
       '<a href="https://www.bmas.de/DE/Service/Presse/Pressemitteilungen/2026/umgestaltung-der-grundsicherung-tritt-in-kraft.html" rel="nofollow">BMAS – Neue Grundsicherung ab 1. Juli 2026</a>. '
       'Alle Beispiele sind mit der Formel dieses Rechners berechnet (Lohnsteuertarif 2026). Unverbindlich; verbindlich ist allein der Bescheid der Agentur für Arbeit.</p>')

ART = BOX + f'''<h2 id="so">So rechnet die Agentur für Arbeit</h2>
<p>Das Arbeitslosengeld hängt nicht an Ihrem echten Netto auf dem letzten Lohnzettel. Die Agentur rechnet mit Pauschalen, damit alle Fälle gleich behandelt werden. Das Ergebnis heißt Leistungsentgelt, eine Art Standard-Netto pro Tag.</p>
<p>Ein Beispiel mit den Startwerten oben: 3.500 € brutto im Monat, Steuerklasse I, kein Kind. Zwölf Monate ergeben 42.000 €. Geteilt durch 365 Tage sind das {e(A["be"])} am Tag, das <b>Bemessungsentgelt</b>. Davon gehen ab:</p>
{table(['Schritt', 'pro Tag'], [['Bemessungsentgelt (42.000 € ÷ 365)', e(A['be'])], ['− Sozialversicherungspauschale 20 %', e(A['sv'])], ['− Lohnsteuer Klasse I', e(A['lst'])], ['− Solidaritätszuschlag', e(A['so'])], ['= Leistungsentgelt', e(A['le'])], ['davon 60 % = Tagessatz', e(A['ts'])], ['× 30 Tage = Monatsbetrag', e(A['mon'])]])}
<p>Rund {e(A["mon"], 0)} im Monat also, etwa 40 % des Bruttos. Wer ein Kind hat, bekommt 67 % statt 60 %, hier {e(AK["mon"], 0)}. Als Kind zählt jedes Kind, für das Sie oder Ihr Ehepartner steuerlich ein Kind nach § 32 EStG haben – also auch volljährige Kinder in Ausbildung.</p>
<p>Die Agentur zahlt pro Kalendermonat immer 30 Tage, auch im Februar und im Juli.</p>

<h2 id="tabelle">Arbeitslosengeld-Tabelle 2026: Beispiele</h2>
<p>Alle Werte sind mit der Formel dieses Rechners berechnet. Die Agentur rechnet mit der amtlichen Lohnsteuer-Formel und Ihrem tatsächlichen Brutto, deshalb können ein paar Euro Unterschied entstehen.</p>
<div id="ex-table">{table(['Fall', 'Brutto/Monat', 'Klasse', 'Satz', 'Leistungsentgelt/Tag', 'Tagessatz', 'ALG pro Monat'], rows)}</div>
<p>Auffällig ist die Spanne bei gleichem Brutto. Mit 3.500 € kommen in Klasse III mit Kind rund {e(A3["mon"], 0)} heraus, in Klasse V rund {e(A5["mon"], 0)}. Das sind über {int((A3["mon"] - A5["mon"]) // 100 * 100)} € Unterschied im Monat – nur wegen der Steuerklasse, die ja eigentlich nur die monatliche Lohnsteuer verteilt.</p>
<p>Ganz oben ist Schluss: Mehr als die Beitragsbemessungsgrenze der Arbeitslosenversicherung zählt nicht. 2026 sind das 8.450 € im Monat, 101.400 € im Jahr. Wer 9.000 € oder 15.000 € verdient hat, bekommt dasselbe, in Klasse I ohne Kind rund <b>{e(H0["mon"], 0)}</b>, mit Kind rund {e(H1["mon"], 0)}. Für 2027 haben Bundesregierung und Bundesrat die Grenze auf 8.850 € im Monat angehoben.</p>

<h2 id="dauer">Wie lange gibt es Arbeitslosengeld?</h2>
<p>Für den Anspruch überhaupt brauchen Sie die Anwartschaftszeit: mindestens 12 Monate versicherungspflichtige Beschäftigung in den letzten 30 Monaten. Für die Dauer schaut die Agentur weiter zurück, nämlich fünf Jahre. Und ab 50 zählt zusätzlich das Alter.</p>
{dz}
<p>Die Zeilen gelten nur zusammen. Eine 56-Jährige mit 60 versicherten Monaten bekommt 18 Monate, weil sie für 24 Monate erst 58 sein müsste. Ein 45-Jähriger mit noch so vielen Jahren im Job bleibt bei 12 Monaten.</p>
<p>Wer nur kurz befristet gearbeitet hat, kann über eine verkürzte Anwartschaft schon nach 6 Monaten einen kleinen Anspruch haben (§ 147 Abs. 3 SGB III), unabhängig vom Alter:</p>
{kurz}
<p>Was das in Summe bedeutet, zeigt die nächste Tabelle für 3.500 € brutto, Klasse I, ohne Kind:</p>
{sumt}
<p>Haben Sie einen alten Anspruch nicht ganz aufgebraucht und werden innerhalb von fünf Jahren wieder arbeitslos, wird der Rest an den neuen Anspruch angehängt – aber nur bis zur Höchstdauer für Ihr Alter.</p>

<h2 id="steuerklasse">Steuerklasse: die Stellschraube, die viele übersehen</h2>
<p>Für das Arbeitslosengeld gilt die Steuerklasse, die zu Beginn des Jahres auf Ihrer Lohnsteuerkarte stand – genauer: in den elektronischen Lohnsteuerabzugsmerkmalen (ELStAM). Bei Ehepaaren lohnt deshalb ein Blick im Herbst: Wer ahnt, dass im nächsten Jahr der Job wegfällt, fährt mit Klasse III oder IV meist besser als mit V.</p>
<p>Ein Wechsel kurz vor der Arbeitslosigkeit wird dagegen streng geprüft. Nach § 153 Abs. 3 SGB III zählt er nur, wenn die neue Kombination zum Verhältnis der beiden Gehälter passt oder zu weniger Arbeitslosengeld führt. Wer also bisher deutlich weniger verdient hat und von V auf III wechselt, hat beim Arbeitslosengeld nichts gewonnen.</p>
<p>Alleinerziehende in Klasse II profitieren vom Entlastungsbetrag nach § 24b EStG: 4.260 € im Jahr für das erste Kind. Er senkt die Lohnsteuer im Rechenweg und erhöht damit das Arbeitslosengeld. Bei 3.500 € brutto mit Kind sind es in Klasse II rund {e(A2["mon"], 0)} statt {e(AK["mon"], 0)} in Klasse I. Bis heute hat unser Rechner diesen Betrag in Klasse II nicht abgezogen; das ist korrigiert.</p>
<p>Die Lohnsteuer wird übrigens nur für die Rechnung abgezogen. Vom ausgezahlten Arbeitslosengeld geht keine Steuer mehr ab, auch keine Kirchensteuer.</p>

<h2 id="kranken">Kranken-, Pflege- und Rentenversicherung</h2>
<p>Während Sie Arbeitslosengeld bekommen, zahlt die Agentur die Beiträge zur Kranken-, Pflege- und Rentenversicherung für Sie, unfallversichert sind Sie auch. Die 20 % Pauschale im Rechenweg sind also kein Geld, das Ihnen fehlt, sondern bilden nach, was ein Arbeitnehmer sonst selbst zahlen würde.</p>
<p>Wer privat krankenversichert ist, sollte früh mit der Agentur klären, ob und wie die Beiträge übernommen werden.</p>

<h2 id="steuer">Steuer: der Progressionsvorbehalt</h2>
<p>Arbeitslosengeld ist steuerfrei. Trotzdem taucht es in der Steuererklärung auf, denn es unterliegt dem Progressionsvorbehalt nach § 32b EStG. Das heißt: Es wird nicht selbst besteuert, hebt aber den Steuersatz für Ihr übriges Einkommen im selben Jahr.</p>
<p>Praktisch trifft das vor allem Leute, die einen Teil des Jahres gearbeitet und einen Teil Arbeitslosengeld bekommen haben. Der Arbeitgeber hat die Lohnsteuer ohne das Arbeitslosengeld berechnet, das Finanzamt rechnet mit. Eine Nachzahlung von einigen hundert Euro ist dann keine Seltenheit. Unser Rat: davon etwas zurücklegen. Mehr dazu im Ratgeber zum <a href="/de/arbeitslosengeld/arbeitslosengeld-progressionsvorbehalt.html">Progressionsvorbehalt</a>.</p>

<h2 id="neben">Nebenjob, Abfindung, Sperrzeit</h2>
<p><b>Nebenjob:</b> Unter 15 Stunden in der Woche gelten Sie weiter als arbeitslos. Vom Nebenverdienst bleiben nach Steuern, Sozialabgaben und Werbungskosten 165 € im Monat anrechnungsfrei. Was darüber liegt, zieht die Agentur vom Arbeitslosengeld ab. Ein Minijob mit 300 € bringt also unterm Strich nur 165 € mehr. Den Nebenjob müssen Sie vorher melden.</p>
<p><b>Sperrzeit:</b> Kündigen Sie selbst oder unterschreiben einen Aufhebungsvertrag ohne wichtigen Grund, gibt es in der Regel 12 Wochen lang kein Geld. Wer sich zu spät arbeitsuchend meldet oder einen Termin versäumt, bekommt eine Woche Sperrzeit. Fehlen Eigenbemühungen, sind es zwei Wochen. Kommen insgesamt 21 Wochen zusammen, ist der ganze Anspruch weg. Bevor Sie einen Aufhebungsvertrag unterschreiben, sollten Sie deshalb mit der Agentur oder einer Beratung sprechen.</p>
<p><b>Abfindung:</b> Ob und wann eine Abfindung das Arbeitslosengeld verschiebt, hängt vor allem davon ab, ob die Kündigungsfrist eingehalten wurde. Das erklärt der Ratgeber <a href="/de/arbeitslosengeld/arbeitslosengeld-abfindung.html">Arbeitslosengeld und Abfindung</a>.</p>

<h2 id="melden">Rechtzeitig melden: die zwei Termine</h2>
<p>Es gibt zwei Meldungen, die oft verwechselt werden. Arbeitsuchend melden Sie sich, sobald Sie wissen, dass der Job endet – spätestens drei Monate vorher. Erfahren Sie es kürzer vorher, etwa durch eine Kündigung mit einem Monat Frist, haben Sie drei Tage Zeit. Die Arbeitslosmeldung folgt, wenn der Job endet. Beides geht online über das Konto bei der Bundesagentur für Arbeit.</p>
<p>Die Arbeitsbescheinigung füllt der Arbeitgeber aus und schickt sie meist elektronisch. Ohne sie kann die Agentur das Bemessungsentgelt nicht berechnen. Wenn nach zwei, drei Wochen kein Bescheid kommt, lohnt eine Nachfrage, ob die Bescheinigung angekommen ist.</p>

<h2 id="danach">Wenn das Arbeitslosengeld nicht reicht oder endet</h2>
<p>Ist das Arbeitslosengeld niedriger als der Bedarf Ihres Haushalts, können Sie beim Jobcenter ergänzend Grundsicherung beantragen. Das frühere Bürgergeld heißt seit dem 1. Juli 2026 Grundsicherungsgeld. Laut Bundesarbeitsministerium gelten seitdem unter anderem strengere Regeln bei versäumten Terminen, und die Karenzzeit für Vermögen ist weggefallen.</p>
<p>Gleiches gilt, wenn der Anspruch ausläuft. Den Antrag stellen Sie am besten ein paar Wochen vorher, damit es keine Lücke gibt.</p>

<h2 id="fehler">Häufige Rechenfehler</h2>
<p>Viele rechnen 60 % vom echten Netto. Das liegt oft daneben, weil die Agentur pauschal 20 % Sozialabgaben abzieht und Kirchensteuer gar nicht. Wer gesetzlich versichert und kirchensteuerpflichtig ist, landet mit dem Rechner meist etwas höher als mit „60 % vom Netto“.</p>
<p>Zweitens: Tragen Sie nicht nur das letzte Monatsgehalt ein. Gerechnet wird mit dem Durchschnitt des ganzen Bemessungszeitraums. Schwankte Ihr Lohn, etwa durch Überstunden oder Kurzarbeit, teilen Sie das beitragspflichtige Jahresbrutto aus den Lohnabrechnungen durch 12.</p>
<p>Drittens: Gab es im letzten Jahr weniger als 150 Tage mit Lohn, schaut die Agentur auf zwei Jahre zurück. Eine Gehaltserhöhung kurz vor dem Ende zählt dann entsprechend weniger.</p>
<h2 id="faq" style="margin-top:22px">Häufige Fragen zum Arbeitslosengeld</h2>''' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + SRC

TITLE = 'Arbeitslosengeld-Rechner 2026 – ALG I Höhe und Dauer berechnen'
DESC = ('Arbeitslosengeld I 2026 berechnen: 60 % oder 67 % vom Leistungsentgelt, alle Steuerklassen, Anspruchsdauer nach Alter, '
        'Höchstsatz und Beispiele nach SGB III.')

if __name__ == '__main__':
    print(len(TITLE), len(DESC))
    out = build(P, TITLE, DESC, ART, FAQ, form=form, calc=calc)
    add_top(out, [('Von', 'Hong Life Rechner'), ('Geprüft', CHK), ('Quellen', 'SGB III, Bundesagentur für Arbeit, Bundesregierung, EStG, BMAS')],
            [('form', 'Rechner'), ('so', 'So wird gerechnet'), ('tabelle', 'Tabelle 2026'), ('dauer', 'Anspruchsdauer'),
             ('steuerklasse', 'Steuerklasse'), ('kranken', 'Versicherung'), ('steuer', 'Progressionsvorbehalt'),
             ('neben', 'Nebenjob und Sperrzeit'), ('melden', 'Rechtzeitig melden'), ('danach', 'Grundsicherung'),
             ('fehler', 'Rechenfehler'), ('faq', 'Häufige Fragen')],
            'Auf dieser Seite', views=('#ex-table', 'de'))
    print(out)
