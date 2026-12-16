"""/de/rentenpunkte-rechner.html (2026-12-16) — deutsch, Rentenpunkte-/Entgeltpunkte-Rechner.

Rechner (Input-IDs b, j, e bleiben):
- Neu: Rechenjahr wählbar (y): 2026 (Durchschnittsentgelt vorläufig 51.944 €, BBG 101.400 €) oder
  2027 (53.452 €, BBG 106.200 €). Vorher nur 2026 fest im Code.
- Neu: Rentenbeginn früher/später (ma + m Monate): Zugangsfaktor −0,3 % bzw. +0,5 % pro Monat.
- Neu im Ergebnis: höchstmögliche Punkte pro Jahr (BBG ÷ Durchschnittsentgelt), Zugangsfaktor, Wert eines weiteren Jahres.
- Rentenwert bleibt 42,52 € (gilt seit 1.7.2026; der Wert ab 1.7.2027 ist noch nicht festgesetzt).

Offizielle Quellen, geprüft 16.12.2026:
- DRV, 29.04.2026: Rentenanpassung 4,24 %, aktueller Rentenwert 40,79 € → 42,52 € ab 1.7.2026; Standardrentner +77,85 €.
  https://www.deutsche-rentenversicherung.de/DRV/DE/Ueber-uns-und-Presse/Presse/Meldungen/2026/260429-rentenanpassung-2026-bundeskabinett
- DRV, Rechengrößen 2026: BBG 8.450 €/Monat, 101.400 €/Jahr; Durchschnittsentgelt 2026 vorläufig 51.944 €; 2024: 47.085 €.
  https://www.deutsche-rentenversicherung.de/DRV/DE/Ueber-uns-und-Presse/Presse/Meldungen/2025/250910-sv-rechengroessen-vo-2026
- DRV, Änderungen zum 1.1.2026 (18.12.2025): Beitragssatz 18,6 %; Durchschnittsentgelt 2025 vorläufig 50.493 €; Jahrgang 1961
  Regelaltersgrenze 66 J. 6 Mon., 67 ab Jahrgang 1964; freiwilliger Mindestbeitrag 112,16 €, Höchstbeitrag 1.571,70 €.
  https://www.deutsche-rentenversicherung.de/DRV/DE/Ueber-uns-und-Presse/Presse/Pressemitteilungen/Pressemitteilungen-archiv/2025/2025-12-18-rv-aenderungen-2026
- BMAS, SV-Rechengrößenverordnung 2027: BBG 8.850 €/106.200 €; Durchschnittsentgelt 2027 vorläufig 53.452 €; 2025 endgültig 49.147 €.
  https://www.bmas.de/DE/Service/Gesetze-und-Gesetzesvorhaben/sozialversicherungs-rechengroessenverordnung-2027.html
- IHK Hannover: Bundesrat hat am 20.11.2026 zugestimmt (BBG 106.200 €, DE 53.452 €).
  https://www.ihk.de/hannover/hauptnavigation/recht/aktuell3/bundesrat-stimmt-sozialversicherungs-rechengroessen-2027-zu-7258456
- DRV (ihre-vorsorge.de), Werte 2027: Beitragssatz 18,6 %, Mindestbeitrag 117,74 €.
  https://www.ihre-vorsorge.de/rente/nachrichten/werte-der-rentenversicherung-2027
- DRV, Mütterrente III: ab 1.1.2027 bis zu 36 Monate (3 EP) auch für vor 1992 geborene Kinder (bisher 30 Monate);
  Zuschlag 0,5 EP = derzeit 21,26 €; Auszahlung ab 2028 mit Nachzahlung für 2027.
  https://www.deutsche-rentenversicherung.de/DRV/DE/Rente/Allgemeine-Informationen/Wissenswertes-zur-Rente/FAQs/Rente/Muetterrente_KEZ/KEZ_Muetterrente-III.html
- DRV Rheinland-Pfalz, 06.08.2026: Abschlag 0,3 % pro Monat früheren Rentenbeginns; Ausgleich ab 50 möglich.
  https://www.deutsche-rentenversicherung.de/RheinlandPfalz/DE/Presse/Meldungen/2026-08-06_abschlaege-ausgleichen
- DRV: Zuschlag 0,5 % pro Monat nach der Regelaltersgrenze (6 % pro Jahr).
  https://www.deutsche-rentenversicherung.de/DRV/DE/Ueber-uns-und-Presse/Presse/Meldungen/2021/210914_zuschlaege_zur_rente
- Mindestlohn 13,90 € (2026): https://www.bundesregierung.de/breg-de/aktuelles/mindestlohn-steigt-2391010
Nicht verwendet: Rentenwert ab 1.7.2027 (nur Prognose 44,26 € im Rentenversicherungsbericht/ihre-vorsorge — nicht festgesetzt);
Kosten eines Abschlags-Ausgleichs (Formel mit Faktor nicht amtlich bestätigt); KV/PV-Beiträge der Rentner für 2027.
"""
import sys; sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/de/rentenpunkte-rechner.html'
CHK = '16. Dezember 2026'
RW = 42.52
DE26, BBG26 = 51944, 101400
DE27, BBG27 = 53452, 106200

form = ('<form class="card" id="form" onsubmit="return false"><h2>Ihre Angaben</h2>'
        '<label class="f"><span>Jahresbrutto</span><input id="b" inputmode="decimal" value="55.000"></label>'
        '<label class="f"><span>Jahre mit diesem Verdienst</span><input id="j" inputmode="decimal" value="40"></label>'
        '<label class="f"><span>Bisherige Entgeltpunkte (Versicherungsverlauf)</span><input id="e" inputmode="decimal" value="0"></label>'
        '<label class="f"><span>Rechenjahr</span><select id="y"><option value="2026" selected>2026 (Durchschnittsentgelt 51.944 €)</option>'
        '<option value="2027">2027 (Durchschnittsentgelt 53.452 €)</option></select></label>'
        '<label class="f"><span>Rentenbeginn</span><select id="ma"><option value="0" selected>zur Regelaltersgrenze</option>'
        '<option value="-1">früher (Abschlag 0,3 % je Monat)</option><option value="1">später (Zuschlag 0,5 % je Monat)</option></select></label>'
        '<label class="f"><span>Monate früher bzw. später</span><input id="m" inputmode="numeric" value="0"></label></form>')

calc = r'''function calc(){const Y={2026:[51944,101400],2027:[53452,106200]},yr=(document.getElementById('y')||{}).value||'2026',de=Y[yr][0],bbg=Y[yr][1],rw=42.52;
 const ma=Number((document.getElementById('ma')||{}).value||0),mo=ma?Math.max(0,Math.round(num('m'))):0,zf=Math.max(0,ma<0?1-.003*mo:1+.005*mo);
 const ep=Math.min(num('b'),bbg)/de,tot=ep*num('j')+num('e'),r=tot*zf*rw,f=x=>x.toLocaleString('de-DE',{maximumFractionDigits:4});
 return big('Monatliche Bruttorente (heutiger Wert)',eur2(r),tot.toLocaleString('de-DE',{maximumFractionDigits:2})+' Entgeltpunkte'+(zf!==1?' × Zugangsfaktor '+f(zf):''))+kv([['Punkte pro Jahr',f(ep)],['Höchstens möglich pro Jahr ('+yr+')',f(bbg/de)],['Ein weiteres Jahr bringt',eur2(ep*zf*rw)+' Monatsrente'],['Zugangsfaktor',f(zf)]])+'<p class="note">Gerechnet mit: Durchschnittsentgelt '+yr+' (vorläufig) '+eur(de,0)+', Beitragsbemessungsgrenze '+eur(bbg,0)+', aktueller Rentenwert 42,52 € (ab 1.7.2026).</p>'}'''


def e(x, d=2):
    return f'{x:,.{d}f}'.replace(',', 'X').replace('.', ',').replace('X', '.') + ' €'


def n(x, d=2):
    return f'{x:,.{d}f}'.replace(',', 'X').replace('.', ',').replace('X', '.')


def rente(b, j, prev=0, de=DE26, bbg=BBG26, zf=1.0):
    ep = min(b, bbg) / de
    tot = ep * j + prev
    return ep, tot, tot * zf * RW


A = rente(55000, 40)
B = rente(30000, 40)
C = rente(DE26, 45)
D = rente(120000, 40)
ML = 13.90 * 40 * 52
E = rente(ML, 45)
F = rente(20000, 35)
A27 = rente(55000, 40, de=DE27, bbg=BBG27)
early24 = A[2] * (1 - .003 * 24)
late12 = A[2] * (1 + .005 * 12)
ep_cost = DE26 * .186
mb_ep = 112.16 / .186 * 12 / DE26
for k, v in dict(A=A, B=B, C=C, D=D, E=E, F=F, A27=A27).items():
    print(k, [round(t, 4) for t in v])
print(ML, early24, late12, ep_cost, mb_ep, mb_ep * RW)

ex_rows = [
    ['Startwerte', n(55000, 0), '40', n(A[0], 4), n(A[1]), e(A[2])],
    ['Teilzeit / niedriges Gehalt', n(30000, 0), '40', n(B[0], 4), n(B[1]), e(B[2])],
    ['Genau Durchschnitt („Standardrente“)', n(DE26, 0), '45', '1,0000', n(C[1]), e(C[2])],
    ['Vollzeit zum Mindestlohn 2026', n(ML, 0), '45', n(E[0], 4), n(E[1]), e(E[2])],
    ['Teilzeit mit 20.000 €', n(20000, 0), '35', n(F[0], 4), n(F[1]), e(F[2])],
    ['Über der Beitragsbemessungsgrenze', n(120000, 0), '40', n(D[0], 4), n(D[1]), e(D[2])],
]

BOX = ('<p class="hl-ans" style="background:#F3F8FF;border:1px solid #D6E6FD;border-radius:12px;padding:12px 14px;margin:0 0 14px;line-height:1.6">'
       'Ein Rentenpunkt (Entgeltpunkt) ist seit 1. Juli 2026 <b>42,52 €</b> Monatsrente wert. Einen vollen Punkt bekommt, wer im Jahr genau das Durchschnittsentgelt verdient: 2026 vorläufig 51.944 €, 2027 vorläufig 53.452 €. '
       f'55.000 € brutto bringen 2026 also {n(A[0], 4)} Punkte, 40 solche Jahre ergeben rund {e(A[2], 0)} Bruttorente im Monat.</p>')

FAQ = [
    ('Wie viel ist ein Rentenpunkt 2026 wert?',
     'Seit dem 1. Juli 2026 ist ein Entgeltpunkt 42,52 € Monatsrente wert, vorher waren es 40,79 €. Die Erhöhung um 4,24 % gilt in ganz Deutschland gleich.'),
    ('Wie viele Rentenpunkte bekomme ich pro Jahr?',
     f'Ihr Jahresbrutto geteilt durch das Durchschnittsentgelt. 2026 sind das 51.944 € (vorläufig). Wer 55.000 € verdient, bekommt {n(A[0], 4)} Punkte, wer 30.000 € verdient, {n(B[0], 4)} Punkte.'),
    ('Wie viele Rentenpunkte kann man maximal im Jahr sammeln?',
     f'Beiträge werden nur bis zur Beitragsbemessungsgrenze gezahlt: 101.400 € im Jahr 2026 und 106.200 € im Jahr 2027. Daraus ergeben sich höchstens {n(BBG26 / DE26, 4)} Punkte (2026) bzw. {n(BBG27 / DE27, 4)} Punkte (2027).'),
    ('Wie viele Rentenpunkte hat ein Durchschnittsverdiener nach 45 Jahren?',
     f'Genau 45. Das ist die sogenannte Standardrente: 45 × 42,52 € = {e(45 * RW)} brutto im Monat. Durch die Anpassung 2026 ist sie um 77,85 € gestiegen.'),
    ('Wie viele Rentenpunkte gibt es für ein Kind?',
     'Für Kinder ab Geburtsjahr 1992 bis zu 36 Monate Kindererziehungszeit, das sind bis zu 3 Entgeltpunkte. Für vor 1992 geborene Kinder waren es bisher 30 Monate; ab 1. Januar 2027 gelten auch für sie bis zu 36 Monate (Mütterrente III). Ein halber Punkt mehr ist aktuell 21,26 € im Monat.'),
    ('Wie viel Abschlag gibt es bei früherem Rentenbeginn?',
     f'0,3 % für jeden Monat, also 3,6 % pro Jahr. Zwei Jahre früher heißt 7,2 % weniger, und zwar lebenslang. Aus {e(A[2])} würden {e(early24)}.'),
    ('Lohnt es sich, später in Rente zu gehen?',
     f'Für jeden Monat nach der Regelaltersgrenze gibt es 0,5 % Zuschlag, also 6 % pro Jahr. Ein Jahr länger macht aus {e(A[2])} dann {e(late12)}, dazu kommen die Punkte aus dem zusätzlichen Arbeitsjahr.'),
    ('Wo finde ich meine bisherigen Rentenpunkte?',
     'Im Versicherungsverlauf und in der Rentenauskunft der Deutschen Rentenversicherung; beides können Sie dort anfordern oder online einsehen. Die jährliche Renteninformation nennt einen Euro-Betrag: Teilen Sie ihn durch den Rentenwert, der beim Datum des Schreibens galt, dann haben Sie ungefähr Ihre Punkte.'),
    ('Ist die errechnete Rente das, was ich ausgezahlt bekomme?',
     'Nein, es ist die Bruttorente. Davon gehen Beiträge zur Kranken- und Pflegeversicherung ab und je nach Einkommen Einkommensteuer. Den Nettobetrag zeigt der Rente-Netto-Rechner.'),
    ('Was kostet ein Rentenpunkt?',
     f'In Beiträgen gerechnet: Durchschnittsentgelt mal Beitragssatz. 2026 sind das 51.944 € × 18,6 % = {e(ep_cost)}, die Arbeitnehmer und Arbeitgeber bei einem Durchschnittsverdienst zusammen einzahlen.'),
]

SRC = (f'<p class="note">Quellen (geprüft am {CHK}): '
       '<a href="https://www.deutsche-rentenversicherung.de/DRV/DE/Ueber-uns-und-Presse/Presse/Meldungen/2026/260429-rentenanpassung-2026-bundeskabinett" rel="nofollow">Deutsche Rentenversicherung – Rentenanpassung 2026 (42,52 €)</a>; '
       '<a href="https://www.deutsche-rentenversicherung.de/DRV/DE/Ueber-uns-und-Presse/Presse/Meldungen/2025/250910-sv-rechengroessen-vo-2026" rel="nofollow">Deutsche Rentenversicherung – Rechengrößen 2026</a>; '
       '<a href="https://www.deutsche-rentenversicherung.de/DRV/DE/Ueber-uns-und-Presse/Presse/Pressemitteilungen/Pressemitteilungen-archiv/2025/2025-12-18-rv-aenderungen-2026" rel="nofollow">Deutsche Rentenversicherung – Änderungen zum 1. Januar 2026</a>; '
       '<a href="https://www.bmas.de/DE/Service/Gesetze-und-Gesetzesvorhaben/sozialversicherungs-rechengroessenverordnung-2027.html" rel="nofollow">BMAS – Sozialversicherungs-Rechengrößenverordnung 2027</a>; '
       '<a href="https://www.ihk.de/hannover/hauptnavigation/recht/aktuell3/bundesrat-stimmt-sozialversicherungs-rechengroessen-2027-zu-7258456" rel="nofollow">IHK Hannover – Bundesrat stimmt Rechengrößen 2027 zu</a>; '
       '<a href="https://www.ihre-vorsorge.de/rente/nachrichten/werte-der-rentenversicherung-2027" rel="nofollow">Deutsche Rentenversicherung (ihre-vorsorge.de) – Werte 2027</a>; '
       '<a href="https://www.deutsche-rentenversicherung.de/DRV/DE/Rente/Allgemeine-Informationen/Wissenswertes-zur-Rente/FAQs/Rente/Muetterrente_KEZ/KEZ_Muetterrente-III.html" rel="nofollow">Deutsche Rentenversicherung – Mütterrente III</a>; '
       '<a href="https://www.deutsche-rentenversicherung.de/RheinlandPfalz/DE/Presse/Meldungen/2026-08-06_abschlaege-ausgleichen" rel="nofollow">Deutsche Rentenversicherung – Abschläge ausgleichen</a>; '
       '<a href="https://www.deutsche-rentenversicherung.de/DRV/DE/Ueber-uns-und-Presse/Presse/Meldungen/2021/210914_zuschlaege_zur_rente" rel="nofollow">Deutsche Rentenversicherung – Zuschläge zur Rente</a>; '
       '<a href="https://www.bundesregierung.de/breg-de/aktuelles/mindestlohn-steigt-2391010" rel="nofollow">Bundesregierung – Mindestlohn 13,90 €</a>. '
       'Beispiele mit der Formel dieses Rechners gerechnet. Ersetzt keine Rentenauskunft der Deutschen Rentenversicherung.</p>')

ART = BOX + f'''<h2 id="prinzip">Wie aus Gehalt Rente wird</h2>
<p>Die gesetzliche Rente rechnet nicht in Euro, sondern in Punkten. Jedes Jahr, in dem Sie Beiträge zahlen, vergleicht die Rentenversicherung Ihr Bruttogehalt mit dem Durchschnittsentgelt aller Versicherten. Verdienen Sie genau den Durchschnitt, gibt es einen Punkt. Die Hälfte des Durchschnitts bringt einen halben Punkt, das Anderthalbfache anderthalb Punkte.</p>
<p>Offiziell heißen diese Punkte Entgeltpunkte. Im Alltag sagt man Rentenpunkte, gemeint ist dasselbe.</p>
<p>Beim Rentenbeginn werden alle Punkte zusammengezählt und mit dem aktuellen Rentenwert multipliziert. Der liegt seit dem 1. Juli 2026 bei <b>42,52 €</b>. Wer 40 Punkte gesammelt hat, kommt also auf 40 × 42,52 € = {e(40 * RW)} Bruttorente im Monat. Geht jemand früher oder später in Rente, kommt noch der Zugangsfaktor dazu; dazu weiter unten mehr.</p>
<p>Die Formel des Rechners in einer Zeile: Jahresbrutto ÷ Durchschnittsentgelt × Jahre + bisherige Punkte, das Ganze × Zugangsfaktor × 42,52 €.</p>

<h2 id="werte">Die Werte für 2026 und 2027</h2>
{table(['Rechengröße', '2026', '2027'], [
    ['Durchschnittsentgelt (vorläufig)', e(DE26, 0), e(DE27, 0)],
    ['Beitragsbemessungsgrenze pro Jahr', e(BBG26, 0), e(BBG27, 0)],
    ['Beitragsbemessungsgrenze pro Monat', e(8450, 0), e(8850, 0)],
    ['Höchstens erreichbare Punkte pro Jahr', n(BBG26 / DE26, 4), n(BBG27 / DE27, 4)],
    ['Beitragssatz Rentenversicherung', '18,6 %', '18,6 %'],
    ['Aktueller Rentenwert', '42,52 € (ab 1.7.2026)', 'ab 1.7.2027 noch nicht festgesetzt'],
])}
<p>Das Durchschnittsentgelt für das laufende Jahr ist immer eine Schätzung. Der endgültige Wert steht erst zwei Jahre später fest; für 2025 sind es jetzt 49.147 €, für 2024 waren es 47.085 €. Ihr Rentenkonto wird dann rückwirkend mit dem endgültigen Wert gerechnet. Bei normalem Lohnwachstum ändert sich dadurch nur die dritte oder vierte Nachkommastelle Ihrer Punkte.</p>
<p>Für 2027 hat der Bundesrat den neuen Rechengrößen am 20. November 2026 zugestimmt. Weil das Durchschnittsentgelt um gut 1.500 € steigt, bringt dasselbe Gehalt im nächsten Jahr etwas weniger Punkte: 55.000 € sind 2026 {n(A[0], 4)} Punkte, 2027 nur noch {n(A27[0], 4)}. Das ist kein Verlust, sondern genau so gewollt. Die Punkte messen Ihre Stellung im Vergleich zu allen anderen, und wenn die Löhne steigen, steigt später auch der Rentenwert.</p>

<h2 id="beispiele">Beispielrechnungen</h2>
<p>Alle Beispiele rechnen mit den Werten für 2026 und tun so, als bliebe das Verhältnis zum Durchschnitt das ganze Berufsleben gleich. Die Rente ist in heutigen Euro angegeben.</p>
<div id="ex-table">{table(['Fall', 'Jahresbrutto (€)', 'Jahre', 'Punkte pro Jahr', 'Punkte gesamt', 'Bruttorente/Monat'], ex_rows)}</div>
<p>Am meisten überrascht meist der Mindestlohn. Vollzeit mit 40 Stunden zu 13,90 € sind {e(ML, 0)} im Jahr, also gut die Hälfte des Durchschnitts. Selbst nach 45 Jahren reicht das für rund {e(E[2], 0)} Bruttorente. Wer lange zu niedrigen Löhnen gearbeitet hat, sollte prüfen lassen, ob ein Grundrentenzuschlag in Frage kommt; den rechnet dieser Rechner nicht.</p>
<p>Nach oben gibt es eine Decke. Wer 120.000 € verdient, zahlt nur bis 101.400 € Beiträge und bekommt deshalb höchstens {n(D[0], 4)} Punkte im Jahr. Nach 40 Jahren sind das {e(D[2], 0)} brutto. Die gesetzliche Rente wächst also nicht unbegrenzt mit dem Gehalt.</p>

<h2 id="rentenbeginn">Früher oder später in Rente</h2>
<p>Die Regelaltersgrenze steigt Jahr für Jahr. Wer 1961 geboren ist, erreicht sie mit 66 Jahren und 6 Monaten; ab Jahrgang 1964 liegt sie bei 67. Wer vorher geht, etwa mit der Altersrente für langjährig Versicherte, muss mit Abschlägen rechnen.</p>
{table(['Rentenbeginn', 'Zugangsfaktor', 'Rente bei den Startwerten'], [
    ['3 Jahre früher (36 Monate)', n(1 - .003 * 36, 3), e(A[2] * (1 - .003 * 36))],
    ['2 Jahre früher (24 Monate)', n(1 - .003 * 24, 3), e(early24)],
    ['1 Jahr früher (12 Monate)', n(1 - .003 * 12, 3), e(A[2] * (1 - .003 * 12))],
    ['Zur Regelaltersgrenze', '1,000', e(A[2])],
    ['1 Jahr später', n(1 + .005 * 12, 3), e(late12)],
    ['2 Jahre später', n(1 + .005 * 24, 3), e(A[2] * (1 + .005 * 24))],
])}
<p>Der Abschlag beträgt 0,3 % pro Monat und gilt lebenslang, nicht nur bis zur Regelaltersgrenze. Umgekehrt gibt es 0,5 % pro Monat, wenn Sie die Rente erst nach der Regelaltersgrenze beginnen. Die Tabelle zeigt nur diesen Effekt; wer länger arbeitet, sammelt in der Zeit zusätzlich Punkte, und wer früher aufhört, sammelt weniger. Im Rechner stellen Sie dazu einfach die Jahre entsprechend ein.</p>
<p>Abschläge lassen sich ab dem 50. Lebensjahr mit Sonderzahlungen an die Rentenversicherung ausgleichen. Wie viel das kostet, berechnet die Rentenversicherung auf Antrag individuell; die Zahlungen können steuerlich als Altersvorsorgeaufwendungen geltend gemacht werden.</p>

<h2 id="kinder">Punkte ohne Gehalt: Kinder und freiwillige Beiträge</h2>
<p>Nicht jeder Punkt kommt aus dem Lohn. Für die Erziehung eines Kindes werden Kindererziehungszeiten angerechnet, für ab 1992 geborene Kinder bis zu 36 Monate. Das sind bis zu 3 Entgeltpunkte, heute {e(3 * RW)} Monatsrente pro Kind.</p>
<p>Für Kinder, die vor 1992 geboren wurden, waren es bisher nur 30 Monate. Mit der Mütterrente III gelten ab 1. Januar 2027 auch für sie bis zu 36 Monate. Wer schon Rente bekommt oder 2027 in Rente geht, erhält dafür einen Zuschlag von einem halben Punkt pro Kind, aktuell 21,26 € im Monat. Ausgezahlt wird der Zuschlag nach Angaben der Rentenversicherung ab 2028, mit einer Nachzahlung für 2027.</p>
<p>Auch wer nicht angestellt ist, kann Punkte sammeln, etwa mit freiwilligen Beiträgen. Der Mindestbeitrag liegt 2026 bei 112,16 € im Monat. Das entspricht einer Beitragsgrundlage von rund 603 € monatlich und bringt im Jahr etwa {n(mb_ep, 4)} Punkte, also rund {e(mb_ep * RW)} Monatsrente für jedes Jahr. 2027 steigt der Mindestbeitrag auf 117,74 €.</p>
<p>Was ein Punkt in Beiträgen kostet, lässt sich leicht ausrechnen: Durchschnittsentgelt mal Beitragssatz. 2026 sind das 51.944 € × 18,6 % = {e(ep_cost)}. Bei Angestellten teilen sich Arbeitnehmer und Arbeitgeber diesen Betrag je zur Hälfte.</p>

<h2 id="pruefen">Die eigenen Punkte herausfinden</h2>
<p>Ins Feld „Bisherige Entgeltpunkte“ gehört, was Sie schon gesammelt haben. Die genaue Zahl steht im Versicherungsverlauf und in der Rentenauskunft, die Sie bei der Deutschen Rentenversicherung anfordern oder online im Konto abrufen können.</p>
<p>Die jährliche Renteninformation nennt keine Punkte, sondern einen Euro-Betrag für die bisher erreichte Rente. Teilen Sie diesen Betrag durch den Rentenwert, der zum Datum des Schreibens galt, dann haben Sie Ihre Punkte ziemlich genau. Steht dort zum Beispiel 850 € und das Schreiben stammt vom Herbst 2026, sind das 850 ÷ 42,52 = {n(850 / RW)} Punkte.</p>
<p>Dann tragen Sie im Rechner das heutige Gehalt und die Jahre bis zur Rente ein. Das Ergebnis ist eine Hochrechnung in heutigem Geld: Steigt Ihr Gehalt genauso wie der Durchschnitt, stimmt sie recht gut. Gehaltssprünge, Teilzeitphasen oder Arbeitslosigkeit verschieben das Bild.</p>

<h2 id="brutto">Brutto ist nicht netto</h2>
<p>Die Zahl im Rechner ist die Bruttorente. Rentner zahlen davon Beiträge zur Kranken- und Pflegeversicherung, und ab einer bestimmten Höhe der gesamten Einkünfte auch Einkommensteuer. Wie viel ausgezahlt wird, hängt vom Rentenbeginn, der Krankenkasse und weiteren Einkünften ab. Rechnen Sie das Ergebnis deshalb im <a href="/de/rente-netto-rechner.html">Rente-Netto-Rechner</a> weiter.</p>
<p>Und eine ehrliche Einordnung: Die gesetzliche Rente allein reicht bei vielen nicht, um den Lebensstandard zu halten. Wenn der Rechner bei Ihnen eine Zahl zeigt, die nicht zu Ihren Ausgaben passt, ist jetzt ein besserer Zeitpunkt zum Handeln als in zehn Jahren.</p>
<h2 id="faq" style="margin-top:22px">Häufige Fragen</h2>''' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + SRC

TITLE = 'Rentenpunkte-Rechner 2026/2027 – Entgeltpunkte & Rente berechnen'
DESC = ('Rentenpunkte berechnen: Brutto ÷ Durchschnittsentgelt (2026: 51.944 €, 2027: 53.452 €). 1 Punkt = 42,52 € Rente. Mit Beispielen, Abschlägen und Höchstwerten.')

if __name__ == '__main__':
    print(len(TITLE), len(DESC))
    out = build(P, TITLE, DESC, ART, FAQ, form=form, calc=calc)
    add_top(out, [('Erstellt von', 'Hong Life Calculators'), ('Geprüft am', CHK), ('Quellen', 'Deutsche Rentenversicherung, BMAS')],
            [('form', 'Rechner'), ('prinzip', 'Wie aus Gehalt Rente wird'), ('werte', 'Werte 2026 und 2027'), ('beispiele', 'Beispielrechnungen'),
             ('rentenbeginn', 'Früher oder später in Rente'), ('kinder', 'Kinder und freiwillige Beiträge'), ('pruefen', 'Eigene Punkte finden'),
             ('brutto', 'Brutto und netto'), ('faq', 'Häufige Fragen')],
            'Auf dieser Seite', views=('#ex-table', 'de'))
    print(out)
