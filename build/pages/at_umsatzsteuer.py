"""Österreich – Umsatzsteuer-Rechner, angereichert am 12.12.2026.
Beispiele mit der Formel dieses Rechners berechnet (netto = brutto / (1 + Satz), brutto = netto × (1 + Satz)).
Rechner geprüft: Formel und Sätze stimmen; keine Änderung am Rechner (Input-IDs b, r, d bleiben).

Offizielle Quellen, geprüft am 12.12.2026:
- USP „Steuersätze und Steuerbefreiungen der Umsatzsteuer“: 20 % Normalsatz; 13 % z. B. lebende Tiere und Pflanzen,
  Brennholz, künstlerische Tätigkeit, Film-/Zirkusvorführungen, Eintritt zu Sportveranstaltungen; 10 % z. B. Wohnungsmiete,
  Beherbergung, Campingplätze, Müllabfuhr, Bücher, Zeitungen, Lebensmittel; 4,9 % ausgewählte Nahrungsmittel (Brot, Butter, Eier, Milch).
- USP „Neuer Umsatzsteuersatz von 4,9 Prozent“: seit 1.7.2026, nur Anlage-3-Waren, nicht wenn zusammen mit anderen Lebensmitteln
  geliefert (Wurstsemmel, Kakaogetränk bleiben 10 %), Gastronomie ausgenommen, Anzahlungen vor 1.7.2026, Rücknahmen zum alten Satz.
- BGBl. I Nr. 37/2026 (10.6.2026): § 10 Abs. 1a UStG, § 28 Abs. 69 (gilt für Umsätze nach dem 30.6.2026), Anlage 3 Z 1–12; kein Ablaufdatum.
- oesterreich.gv.at „Umsatzsteuergesetz“ (BGBl.-Meldung): von 10 % auf 4,9 %, Beispiele Lebensmittel.
- USP „Kleinunternehmen (Regelung seit 1. Jänner 2025)“ + News „Kleinunternehmerregelung ab 2025“: 55.000 € Brutto-Grenze,
  10 % Toleranz, danach ab dem überschreitenden Umsatz steuerpflichtig, Folgejahr keine Befreiung; Verzicht bindet 5 Jahre;
  ausgewiesene USt wird geschuldet.
- USP „Umsatzsteuervoranmeldung“: monatlich über 100.000 € Vorjahresumsatz, vierteljährlich über 55.000 €, Fälligkeit 15. des
  zweitfolgenden Monats, FinanzOnline (U30 nur ausnahmsweise).
- USP „Umsatzsteuererklärung“: 30. April, elektronisch 30. Juni des Folgejahres, U1, Pflicht über 55.000 €.
- USP „Kleinbetragsrechnungen“: bis 400 € brutto genügt Bruttobetrag + Steuersatz.
Ausgelassen (heute nicht verifiziert): Getränke-Satz in der Gastronomie, 19 % Jungholz/Mittelberg, Rechnungsmerkmale über 10.000 €,
Ist-/Soll-Besteuerungsgrenzen, Reverse-Charge-Detailfälle, genaue Pilz-/Zwiebel-Ausnahmen der Anlage 3.
"""
import sys; sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/at/umsatzsteuer-rechner.html'
CHK = '12. Dezember 2026'
RATES = [(.2, '20 %'), (.13, '13 %'), (.1, '10 %'), (.049, '4,9 %')]


def e(x, d=2):
    s = f"{x:,.{d}f}".replace(',', 'X').replace('.', ',').replace('X', '.')
    return '€ ' + s


def calc(b, r, gross):
    net = b / (1 + r) if gross else b
    gr = b if gross else b * (1 + r)
    return net, gr - net, gr


# Tabelle 1: 100 € netto und 100 € brutto je Satz
t1 = []
for r, n in RATES:
    _, u1, g1 = calc(100, r, False)
    n2, u2, _ = calc(100, r, True)
    t1.append([n, e(g1), e(u1), e(n2), e(u2), f"{r / (1 + r) * 100:.2f}".replace('.', ',') + ' %'])

# Tabelle 2: häufige Beträge (Brutto → Netto)
AM = [10, 50, 120, 500, 1000, 2400, 5000]
t2 = []
for a in AM:
    row = [e(a, 0)]
    for r, _ in RATES:
        n, u, g = calc(a, r, True)
        row.append(f"{e(n)} + {e(u)}")
    t2.append(row)

# Beispiele
H = calc(1850, .2, False)          # Handwerker
L1 = calc(2.20, .1, True)          # Butter alt 10 %
L2 = 2.20 / 1.1 * 1.049            # gleiches Netto, 4,9 %
EK = calc(38.70, .049, True)       # Wocheneinkauf nur Anlage-3-Ware
HO = calc(264, .1, True)           # Hotel 2 Nächte
SP = calc(45.20, .13, True)        # Fußballkarte
FR = calc(4000, .2, False)         # Freelancer
WM = calc(1150, .1, False)         # Wohnungsmiete netto
for v in (H, EK, HO, SP, FR, WM):
    pass
KU = 55000 * 1.1

ex_rows = [
    ['Installateur-Rechnung', '20 %', 'netto € 1.850,00', e(H[0]), e(H[1]), e(H[2])],
    ['Butter im Supermarkt (vor 1.7.2026)', '10 %', 'brutto € 2,20', e(L1[0]), e(L1[1]), e(L1[2])],
    ['Wocheneinkauf Milch, Eier, Gemüse, Brot', '4,9 %', 'brutto € 38,70', e(EK[0]), e(EK[1]), e(EK[2])],
    ['Hotel, zwei Nächte', '10 %', 'brutto € 264,00', e(HO[0]), e(HO[1]), e(HO[2])],
    ['Karte fürs Fußballspiel', '13 %', 'brutto € 45,20', e(SP[0]), e(SP[1]), e(SP[2])],
    ['Honorarnote einer Grafikerin', '20 %', 'netto € 4.000,00', e(FR[0]), e(FR[1]), e(FR[2])],
    ['Wohnungsmiete (ohne Betriebskosten)', '10 %', 'netto € 1.150,00', e(WM[0]), e(WM[1]), e(WM[2])],
]

FAQ = [
    ('Wie rechne ich 20 % Umsatzsteuer aus einem Bruttobetrag heraus?',
     'Teilen Sie den Bruttobetrag durch 1,2. Aus € 120 werden € 100 netto, die Steuer ist € 20. Kurz gesagt steckt in jedem Bruttobetrag mit 20 % genau ein Sechstel Steuer, also 16,67 %, nicht 20 %.'),
    ('Wie viel Umsatzsteuer steckt in € 100 brutto?',
     f'Bei 20 % sind es {e(calc(100, .2, True)[1])}, bei 13 % {e(calc(100, .13, True)[1])}, bei 10 % {e(calc(100, .1, True)[1])} und bei 4,9 % {e(calc(100, .049, True)[1])}.'),
    ('Welche Lebensmittel haben seit Juli 2026 nur 4,9 % Umsatzsteuer?',
     'Nur die zwölf Gruppen in Anlage 3 zum UStG: Milch (auch laktosefrei), Joghurt, Butter, frische Hühnereier, frisches oder gekühltes Gemüse inklusive Speiseerdäpfel, Tiefkühlgemüse, Äpfel, Birnen und Steinobst, Reis, Weizenmehl und Weizengrieß, ungekochte und ungefüllte Teigwaren, Brot und Speisesalz. Alle anderen Lebensmittel bleiben bei 10 %.'),
    ('Gilt der 4,9-%-Satz auch im Gasthaus oder beim Bäcker-Café?',
     'Nein. Restaurationsumsätze sind ausgenommen. Das Brot, das Sie im Geschäft mitnehmen, hat 4,9 %, das Brot im Brotkorb im Lokal nicht. Auch eine Wurstsemmel fällt nicht darunter, weil Wurst nicht in Anlage 3 steht.'),
    ('Wie hoch ist die Kleinunternehmergrenze 2026?',
     'Sie liegt bei € 55.000 Umsatz im Jahr, gerechnet als Bruttobetrag. Bis Ende 2024 waren es € 35.000 netto. Wer die Grenze um höchstens 10 % überschreitet, also bis € 60.500, bleibt im laufenden Jahr befreit, im Folgejahr aber nicht mehr.'),
    ('Bis wann muss die UVA beim Finanzamt sein?',
     'Spätestens am 15. des zweitfolgenden Monats. Für den Jänner ist das der 15. März, für das erste Quartal der 15. Mai. Am selben Tag muss auch die Zahllast überwiesen sein.'),
    ('Muss ich monatlich oder vierteljährlich eine Voranmeldung abgeben?',
     'Das hängt vom Vorjahresumsatz ab. Über € 100.000 ist der Kalendermonat der Voranmeldungszeitraum, über € 55.000 bis € 100.000 das Quartal. Wer darunter liegt, muss meist gar keine UVA einreichen, außer das Finanzamt verlangt es oder es gibt ein Guthaben.'),
    ('Was muss auf einer Rechnung bis € 400 stehen?',
     'Bei einer Kleinbetragsrechnung bis € 400 brutto genügen der Bruttobetrag und der Steuersatz. Name und Adresse des Kunden, die fortlaufende Nummer und der separate Steuerbetrag dürfen fehlen. Der Name des Ausstellers und Angaben zu Ware oder Leistung gehören aber weiterhin darauf.'),
    ('Was passiert, wenn ich als Kleinunternehmer versehentlich Umsatzsteuer auf die Rechnung schreibe?',
     'Dann schulden Sie diesen Betrag dem Finanzamt, obwohl Sie eigentlich befreit sind. Ihr Kunde darf ihn trotzdem nicht als Vorsteuer abziehen. Am besten die Rechnung berichtigen.'),
    ('Bis wann ist die Umsatzsteuer-Jahreserklärung fällig?',
     'Bis 30. April des Folgejahres, über FinanzOnline bis 30. Juni. Für 2026 also bis 30. Juni 2027, wenn Sie elektronisch einreichen. Mit Steuerberatung gelten meist längere Fristen.'),
]

t1h = ['Satz', '€ 100 netto → brutto', 'davon USt', '€ 100 brutto → netto', 'darin USt', 'USt-Anteil am Brutto']
t2h = ['Bruttobetrag', 'bei 20 %', 'bei 13 %', 'bei 10 %', 'bei 4,9 %']

art = f'''
<p><b>Netto mal 1,2 ergibt brutto, brutto durch 1,2 ergibt netto</b> – das ist die Rechnung für den Normalsatz von 20 %. Für Lebensmittel, Bücher, Mieten und Hotels gelten 10 %, für Kunst, Sport-Eintritte, Pflanzen und Brennholz 13 %. Seit 1. Juli 2026 gibt es außerdem 4,9 % auf Milch, Butter, Eier, Brot, Gemüse und einige weitere Grundnahrungsmittel.</p>

<h2 id="tabelle">€ 100 bei jedem Steuersatz</h2>
<p>Die meisten Fragen drehen sich um zwei Dinge: Was kostet etwas mit Steuer, und wie viel Steuer steckt in einem Preis? Die Tabelle zeigt beides für einen runden Betrag. Die letzte Spalte ist der Anteil, den Sie aus einem Bruttopreis herausrechnen.</p>
{table(t1h, t1)}
<p>Auffällig ist die letzte Spalte. Viele ziehen von einem Bruttobetrag einfach 20 % ab und kommen auf € 96 statt € 100 netto bei € 120. Das stimmt nicht, weil die Steuer ja auf den Nettobetrag aufgeschlagen wurde. Richtig ist: teilen, nicht abziehen.</p>

<h2 id="betraege">Häufige Beträge zerlegt</h2>
<p>Hier sind typische Bruttopreise in Netto und Steuer aufgeteilt. Ablesen: Der erste Wert ist der Nettobetrag, der zweite die enthaltene Umsatzsteuer.</p>
{table(t2h, t2)}

<h2 id="saetze">Welcher Satz für was gilt</h2>
<p>Österreich hat einen Normalsatz und drei ermäßigte Sätze. Die vollständige Liste steht in § 10 des Umsatzsteuergesetzes 1994 (UStG), die neue 4,9-%-Liste in Anlage 3. Die wichtigsten Fälle aus dem Alltag:</p>
<p><b>20 %</b> ist der Normalfall. Er gilt für alles, was nicht ausdrücklich ermäßigt ist: Handwerkerleistungen, Elektronik, Kleidung, Treibstoff, die meisten Dienstleistungen von Selbständigen, Kosmetik, Möbel.</p>
<p><b>13 %</b> betrifft eine kleinere Gruppe: lebende Tiere und Pflanzen, Brennholz, die Tätigkeit von Künstlerinnen und Künstlern, Film- und Zirkusvorführungen sowie den Eintritt zu Sportveranstaltungen.</p>
<p><b>10 %</b> trifft man am häufigsten. Darunter fallen Lebensmittel, die nicht in der 4,9-%-Liste stehen, Bücher, Zeitungen und Zeitschriften, die Vermietung von Wohnungen, Hotelzimmer und Ferienwohnungen samt Heizung, Campingplätze und die Müllabfuhr.</p>
<p><b>4,9 %</b> ist der neue Satz für ausgewählte Grundnahrungsmittel. Er wurde mit dem Bundesgesetzblatt I Nr. 37/2026 am 10. Juni 2026 beschlossen und gilt für Lieferungen nach dem 30. Juni 2026. Ein Ablaufdatum steht nicht im Gesetz.</p>
<p>Und dann gibt es noch steuerfreie Umsätze, zum Beispiel bei Kleinunternehmern. Für die stellen Sie im Rechner 0 % ein: Netto und Brutto sind dann gleich.</p>

<h2 id="lebensmittel">4,9 % auf Lebensmittel: was genau darunter fällt</h2>
<p>Die Anlage 3 zählt zwölf Gruppen auf, jeweils mit Positionen aus der Kombinierten Nomenklatur, also dem EU-Zolltarif. Genau diese Zolltarifnummern entscheiden, nicht der Name im Regal:</p>
<ul>
<li>Milch, auch laktosefreie, Joghurt und Butter</li>
<li>frische Hühnereier</li>
<li>frisches oder gekühltes Gemüse samt Speiseerdäpfeln (ein paar Positionen sind ausdrücklich ausgenommen) und Tiefkühlgemüse</li>
<li>Obst der Positionen 0808 und 0809: Äpfel, Birnen, Quitten sowie Steinobst wie Marillen, Kirschen, Pfirsiche und Zwetschken</li>
<li>Reis, Weizenmehl und Weizengrieß</li>
<li>Teigwaren, die nicht gekocht, nicht gefüllt und nicht anders zubereitet sind</li>
<li>Brot und Speisesalz</li>
</ul>
<p>Was fehlt, ist genauso wichtig. Bananen, Orangen und Weintrauben stehen nicht in den Positionen 0808 und 0809 und bleiben bei 10 %. Käse, Topfen, Fleisch, Wurst und Fisch ebenso. Wer also Zahlen zum eigenen Einkauf will, muss den Bon aufteilen. Ein Supermarkt-Bon zeigt deshalb seit Juli oft drei Steuersätze nebeneinander.</p>
<p>Zwei Haken nennt das Unternehmensserviceportal (USP) des Finanzministeriums ausdrücklich. Erstens: Wird ein begünstigtes Lebensmittel zusammen mit einem anderen geliefert, fällt die Ermäßigung weg. Die Wurstsemmel oder ein Kakaogetränk bleiben deshalb bei 10 %. Zweitens: Restaurants, Kantinen und Catering sind ausgenommen. Das gilt auch für das Gebäck im Kaffeehaus.</p>

<h2 id="beispiele">Sieben Rechnungen aus dem Alltag</h2>
<div id="ex-table">{table(['Fall', 'Satz', 'Ausgangsbetrag', 'Netto', 'USt', 'Brutto'], ex_rows)}</div>
<h3>Der Installateur schickt die Rechnung</h3>
<p>Für einen Thermentausch stehen € 1.850 netto auf dem Angebot. Mit 20 % zahlen Sie <b>{e(H[2])}</b>, davon {e(H[1])} Umsatzsteuer. Für Private ist der Bruttobetrag das, was zählt. Angebote an Firmenkunden sind dagegen meist netto, weil der Kunde sich die Steuer als Vorsteuer zurückholt.</p>
<h3>Was die Senkung bei Butter ausmacht</h3>
<p>Eine Packung Butter kostete vor Juli € 2,20 mit 10 %. Netto waren das {e(L1[0])}. Gibt der Händler die Senkung ganz weiter, kostet dieselbe Butter mit 4,9 % nur noch rund <b>{e(L2)}</b>, also etwa 10 Cent weniger. Ob der Preis im Regal wirklich so stark sinkt, entscheidet der Handel – das Gesetz schreibt das nicht vor.</p>
<h3>Ein Wocheneinkauf nur mit begünstigten Waren</h3>
<p>Milch, Eier, Gemüse und Brot für € 38,70 enthalten bei 4,9 % gerade einmal {e(EK[1])} Steuer. Bei 10 % wären im selben Bruttobetrag {e(calc(38.70, .1, True)[1])} gesteckt.</p>
<h3>Zwei Nächte im Hotel</h3>
<p>Ein Doppelzimmer in Salzburg kostet € 264 für zwei Nächte. Bei 10 % sind darin {e(HO[1])} Umsatzsteuer, netto {e(HO[0])}.</p>
<h3>Matchkarte</h3>
<p>Eine Karte fürs Bundesliga-Spiel um € 45,20 enthält 13 %, also {e(SP[1])} Steuer. Der Eintritt zu Sportveranstaltungen ist einer der wenigen Fälle mit genau diesem Satz.</p>
<h3>Honorarnote einer Selbständigen</h3>
<p>Eine Grafikerin verrechnet € 4.000 netto für ein Logo. Mit 20 % schreibt sie <b>{e(FR[2])}</b> auf die Honorarnote. Die {e(FR[1])} gehören nicht ihr, sondern dem Finanzamt Österreich. Sie meldet sie mit der Umsatzsteuervoranmeldung (UVA) und zieht die Vorsteuer aus ihren eigenen Einkäufen ab, etwa vom neuen Laptop.</p>
<h3>Wohnungsmiete</h3>
<p>Vermietet ein Unternehmer eine Wohnung um € 1.150 netto, kommen 10 % dazu: {e(WM[2])} im Monat. Betriebskosten werden je nach Posten extra behandelt, das rechnet dieser Rechner nicht mit.</p>

<h2 id="kleinunternehmer">Kleinunternehmer: wann keine Umsatzsteuer anfällt</h2>
<p>Wer im Jahr nicht mehr als € 55.000 Umsatz macht, ist Kleinunternehmer und verrechnet keine Umsatzsteuer. Die Grenze ist seit 2025 ein Bruttowert. Bis Ende 2024 lag sie bei € 35.000 netto.</p>
<p>Ein Beispiel: Ein Fotograf kommt 2026 auf € 58.000. Das ist mehr als € 55.000, aber weniger als 10 % darüber. Die Toleranzgrenze liegt bei <b>{e(KU, 0)}</b>. Er bleibt für 2026 befreit. Für 2027 gilt die Befreiung aber nicht mehr, und er muss ab Jänner Umsatzsteuer verrechnen. Hätte er im Herbst die {e(KU, 0)} überschritten, wäre schon ab dem Umsatz, mit dem er darüber kommt, Steuer fällig gewesen.</p>
<p>Gezählt werden die Umsätze im Inland, nicht aber etwa sogenannte Hilfsgeschäfte, etwa der Verkauf von gebrauchter Betriebsausstattung. Wer bewusst Umsatzsteuer verrechnen will, um sich die Vorsteuer aus größeren Investitionen zurückzuholen, kann auf die Befreiung verzichten. Diese Erklärung ans Finanzamt bindet allerdings für fünf Jahre. Ehrlich gesagt lohnt sich das meistens nur, wenn die Kundschaft selbst Unternehmen sind, die die Steuer ohnehin abziehen. Bei Privatkunden wird man durch den Verzicht einfach um 20 % teurer.</p>
<p>Ein häufiger Fehler: Ein Kleinunternehmer schreibt aus Gewohnheit „zzgl. 20 % USt“ auf die Rechnung. Dann schuldet er diesen Betrag dem Finanzamt, obwohl er befreit ist.</p>

<h2 id="uva">UVA und Jahreserklärung: die Fristen</h2>
<p>Die Umsatzsteuer wird nicht einmal im Jahr bezahlt, sondern laufend. Wer im Vorjahr mehr als € 100.000 Umsatz hatte, meldet monatlich. Zwischen € 55.000 und € 100.000 reicht das Quartal. Darunter ist eine UVA meist nicht nötig, außer das Finanzamt fordert sie an oder Sie haben ein Guthaben.</p>
<p>Fällig ist die UVA am 15. des zweitfolgenden Monats. Für Oktober 2026 ist das der 15. Dezember 2026, für das vierte Quartal 2026 der 15. Februar 2027. Bis dahin muss auch das Geld auf dem Abgabenkonto sein. Eingereicht wird über FinanzOnline, das Papierformular U30 ist nur für Ausnahmefälle gedacht.</p>
<p>Einmal im Jahr folgt die Umsatzsteuererklärung (Formular U1). Sie ist bis 30. April des Folgejahres fällig, elektronisch bis 30. Juni. Für das Jahr 2026 heißt das also: 30. Juni 2027 über FinanzOnline.</p>
<p>Rechenbeispiel zur Zahllast: Eine Grafikerin hat im Quartal € 24.000 netto verrechnet, also € 4.800 Umsatzsteuer kassiert, und für Laptop und Software € 640 Vorsteuer bezahlt. An das Finanzamt gehen € 4.160. Wären ihre Vorsteuern höher, bekäme sie die Differenz gutgeschrieben.</p>

<h2 id="rechnung">Kleine Rechnungen bis € 400</h2>
<p>Für eine Rechnung bis € 400 brutto, etwa einen Kassabon, gelten weniger Formvorschriften. Es genügt, den Bruttobetrag und den Steuersatz anzugeben. Name und Adresse des Kunden, die fortlaufende Rechnungsnummer und der getrennt ausgewiesene Steuerbetrag dürfen fehlen. Wer als Unternehmer daraus die Vorsteuer holen will, rechnet sie selbst heraus: bei € 240 mit 20 % sind das € 40. Genau dafür ist der Modus „Brutto“ in diesem Rechner da.</p>

<h2 id="fehler">Typische Fehler</h2>
<p>Der Klassiker ist das Abziehen statt Teilen: € 120 minus 20 % ergibt € 96, richtig sind € 100. Bei 10 % ist der Fehler kleiner, aber immer noch da – aus € 110 werden € 100 netto, nicht € 99.</p>
<p>Häufig ist auch ein einziger Satz für einen gemischten Einkauf. Wer aus dem Supermarkt-Bon die Vorsteuer herausrechnet, muss seit Juli nach Sätzen trennen: Milch und Brot mit 4,9 %, Käse und Kaffee mit 10 %, Spülmittel mit 20 %. Der Rechner hilft dann pro Satz einmal.</p>
<p>Und schließlich die Umstellung zum 1. Juli 2026: Anzahlungen, die vor dem 1. Juli eingegangen sind, bleiben grundsätzlich beim alten Satz. Wer Ware zurücknimmt, die vor dem Stichtag verkauft wurde, korrigiert mit dem damaligen Satz von 10 %.</p>

<h2 id="faq" style="margin-top:22px">Häufige Fragen</h2>
''' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + f'''
<p class="note">Quellen (geprüft am {CHK}): <a href="https://www.usp.gv.at/themen/steuern-finanzen/umsatzsteuer-ueberblick/steuersaetze-und-steuerbefreiungen-der-umsatzsteuer.html" rel="nofollow">USP – Steuersätze und Steuerbefreiungen</a>; <a href="https://www.usp.gv.at/aktuelles/newsliste/neuer_ustsatz.html" rel="nofollow">USP – Neuer Umsatzsteuersatz von 4,9 Prozent</a>; <a href="https://ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2026_I_37/BGBLA_2026_I_37.pdf" rel="nofollow">BGBl. I Nr. 37/2026 (§ 10 Abs. 1a, Anlage 3 UStG)</a>; <a href="https://www.oesterreich.gv.at/de/Gesetzliche-Neuerungen/Bundesgesetzblatt/umsatzsteuergesetz" rel="nofollow">oesterreich.gv.at – Änderung des Umsatzsteuergesetzes</a>; <a href="https://www.usp.gv.at/themen/steuern-finanzen/umsatzsteuer-ueberblick/weitere-informationen-zur-umsatzsteuer/weitere-steuertatbestaende-und-befreiungen/kleinunternehmen.html" rel="nofollow">USP – Kleinunternehmen</a>; <a href="https://www.usp.gv.at/aktuelles/newsliste/kleinunternehmerregelung-ab-2025.html" rel="nofollow">USP – Kleinunternehmerregelung ab 2025</a>; <a href="https://www.usp.gv.at/themen/steuern-finanzen/umsatzsteuer-ueberblick/weitere-informationen-zur-umsatzsteuer/entstehen-der-steuerschuld-und-pflichten/umsatzsteuervoranmeldung.html" rel="nofollow">USP – Umsatzsteuervoranmeldung</a>; <a href="https://www.usp.gv.at/themen/steuern-finanzen/umsatzsteuer-ueberblick/weitere-informationen-zur-umsatzsteuer/umsatzsteuererklaerung.html" rel="nofollow">USP – Umsatzsteuererklärung</a>; <a href="https://www.usp.gv.at/themen/steuern-finanzen/umsatzsteuer-ueberblick/weitere-informationen-zur-umsatzsteuer/vorsteuerabzug-und-rechnung/kleinbetragsrechnungen.html" rel="nofollow">USP – Kleinbetragsrechnungen</a>; <a href="https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&amp;Gesetzesnummer=10004873" rel="nofollow">UStG 1994 – RIS</a>. Die Beispiele sind mit der Formel dieses Rechners berechnet. Keine Steuerberatung.</p>'''

out = build(P, 'Umsatzsteuer-Rechner Österreich 2026 – 20 %, 13 %, 10 %, 4,9 %',
            'USt Österreich 2026: netto ↔ brutto mit 20 %, 13 %, 10 % und 4,9 % (Lebensmittel seit 1.7.2026). € 100 netto = € 120 brutto. Kleinunternehmer € 55.000, UVA-Fristen.',
            art, FAQ)
add_top(out, [('Von', 'Hong Life Rechner'), ('Geprüft', '12.12.2026'), ('Quellen', 'USP, BMF, RIS (UStG 1994)')],
        [('form', 'Rechner'), ('tabelle', '€ 100 bei jedem Satz'), ('betraege', 'Häufige Beträge'), ('saetze', 'Welcher Satz für was'),
         ('lebensmittel', '4,9 % auf Lebensmittel'), ('beispiele', 'Sieben Rechnungen'), ('kleinunternehmer', 'Kleinunternehmer'),
         ('uva', 'UVA und Fristen'), ('rechnung', 'Rechnungen bis € 400'), ('fehler', 'Typische Fehler'), ('faq', 'Häufige Fragen')],
        'Auf dieser Seite', views=('#ex-table', 'de'))
print(out)
print(H, L1, L2, EK, HO, SP, FR, WM)
