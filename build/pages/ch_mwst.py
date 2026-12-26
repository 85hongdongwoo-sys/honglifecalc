"""/ch/mwst-rechner.html (2026-12-18) — Deutsch (Schweiz, «ss», CHF mit ’).

Rechnerformel (Original): netto→brutto: brutto = netto × (1 + Satz); brutto→netto: netto = brutto ÷ (1 + Satz);
MWST = brutto − netto. Sätze 8,1 / 2,6 / 3,8 / 0 % korrekt. Kein Fehler, kein Patch-Skript.
Rechner nur ergänzt (Input-IDs b, r, d bleiben): zusätzliche Zeile «MWST-Anteil am Bruttobetrag» = Satz ÷ (1 + Satz).
Voreinstellung 1’000 netto / 8,1 % → Brutto CHF 1’081.00, MWST CHF 81.00 (Playwright #out identisch).

Geprüft am 18.12.2026:
- ESTV «MWST-Steuersätze Schweiz»: seit 1.1.2024 8,1 % / 2,6 % / 3,8 % (Beherbergung inkl. Frühstück);
  reduzierter Satz u. a. Nahrungsmittel (LMG), Wasser in Leitungen, Medikamente, Zeitungen/Zeitschriften/Bücher (auch
  elektronisch, ohne Reklamecharakter), Vieh/Getreide/Sämereien/Pflanzen/Schnittblumen, Futter/Dünger, Radio/TV
  (nicht kommerziell), Monatshygieneprodukte ab 1.1.2025.
- ESTV «Grundsätze der Mehrwertsteuer» (Stand 1.1.2025): Steuerpflicht ab CHF 100’000 Umsatz aus Leistungen im In- und
  Ausland (weltweit); CHF 250’000 für nicht gewinnstrebige ehrenamtlich geführte Sport-/Kulturvereine und gemeinnützige
  Institutionen; Liechtenstein gilt als Inland; Nahrungsmittel ohne alkoholische Getränke reduziert, Konsum an Ort =
  gastgewerbliche Leistung zum Normalsatz, Automaten reduziert; Abrechnung grundsätzlich vierteljährlich, SSS halbjährlich,
  monatlich auf Antrag; Zahlung innert 60 Tagen nach Ende der Periode; Bezugsteuer für Nicht-Steuerpflichtige ab mehr als
  CHF 10’000 Bezügen pro Kalenderjahr; Einfuhrsteuer gleiche Sätze.
- ESTV «Jährliche Abrechnung» (seit 1.1.2025): Umsatz bis CHF 5’005’000, Antrag im ePortal bis 60 Tage nach Beginn der
  Steuerperiode; Raten 30.5./30.8./30.11. (effektiv/PSS), eine Rate 30.8. (SSS).
- ESTV «Saldosteuersätze und Pauschalsteuersätze»: SSS bis CHF 5,024 Mio. Umsatz inkl. Steuer und höchstens CHF 108’000
  Steuer; Satz × Bruttoumsatz inkl. MWST, keine Vorsteuer; Beispiel Architekt 6,2 % × 400’000 = 24’800; Rechnung zeigt
  trotzdem 8,1 %; PSS für Gemeinwesen und verwandte Einrichtungen, Vereine, Stiftungen. kmu.admin.ch: 10 SSS von 0,1 % bis 6,8 %.
- BAZG Publikation 52.15 «Mehrwertsteuersätze»: Satzgeschichte seit 1.1.1995 (2/6,5), 1996 Sondersatz 3 %, 1999, 2001,
  2011, 2018 (2,5/7,7/3,7), 2024 (2,6/8,1/3,8).
- BAZG Merkblatt MWST 2025 / Richtlinie R-69-04 (1.5.2026): Getränke über 0,5 Vol.-% Alkohol Normalsatz; Tabak Normalsatz.
- BAZG Wertfreigrenze: CHF 150 pro Person und Tag seit 1.1.2025 (vorher 300); bei Überschreitung MWST auf dem ganzen
  Wert; Einzelgegenstand über 150 immer steuerpflichtig; ausländische MWST auf Beleg wird abgezogen.
- Liechtenstein: Bericht und Antrag Regierung Nr. 19/2023 — MWST-Vertrag, parallele Übernahme, gleiche Sätze ab 1.1.2024.
- ESTV Medienmitteilung 15.4.2026: Sondersatz Beherbergung 3,8 % befristet bis Ende 2027. Parlament (Mitteilung
  29.9.2026, Schlussabstimmungstext 2.10.2026, Art. 25 Abs. 4 MWSTG): «Der Sondersatz gilt bis zum 31. Dezember 2031»,
  fakultatives Referendum, ohne Referendum in Kraft 1.1.2028.
- admin.ch / BSV / ch.ch: AHV-Zusatzfinanzierung +0,4 Prozentpunkte, frühestens 2028 (Bundesbeschluss 19.6.2026),
  Volksabstimmung 29.11.2026 — abgelehnt (Volk und Stände). Keine Satzerhöhung beschlossen.
- Bundesrat 12.8.2026 (Botschaft): Armee/Sicherheit +0,5 Pp. Normalsatz, +0,3 Pp. Sondersatz, reduzierter Satz
  unverändert, ab 2028 für 12 Jahre. Review 18.12.2026: VBS-Mitteilung 15.12.2026 — Parlament nun +0,2 Pp. Normalsatz,
  +0,1 Pp. Sondersatz, 1.2029–2045, obligatorisches Referendum frühestens 2028, Schlussabstimmungen ausstehend.
Weggelassen (nicht amtlich bestätigt/abrufbar): Rundung auf 5 Rappen, genaue Take-away-Regeln, Anmeldefrist bei der
ESTV, Saldosteuersätze einzelner Branchen ausser dem ESTV-Beispiel, Abstimmungsprozente, MWST auf Mieten.
"""
import sys
sys.path.insert(0, '/home/claude/honglifecalc/build')
from decimal import Decimal, ROUND_HALF_UP
from enrich_lib import build, table, add_top

P = '/ch/mwst-rechner.html'
CHK = '18. Dezember 2026'
RATES = [(0.081, '8,1 %'), (0.026, '2,6 %'), (0.038, '3,8 %')]


def mwst(b, r, gross=False):
    net = b / (1 + r) if gross else b
    g = b if gross else b * (1 + r)
    return dict(net=net, gross=g, tax=g - net)


def q(x, d=2): return Decimal(repr(x)).quantize(Decimal('1') if d == 0 else Decimal('0.01'), ROUND_HALF_UP)
def chf(x, d=2): return 'CHF ' + f'{q(x, d):,.{d}f}'.replace(',', '’')


AMTS = [10, 50, 100, 500, 1000, 5000, 10000]
T_N = table(['Netto', 'MWST 8,1 %', 'Brutto 8,1 %', 'MWST 2,6 %', 'Brutto 2,6 %', 'MWST 3,8 %', 'Brutto 3,8 %'],
            [[chf(a)] + sum([[chf(mwst(a, r)['tax']), chf(mwst(a, r)['gross'])] for r, _ in RATES], []) for a in AMTS])
T_B = table(['Brutto (inkl. MWST)', 'Netto 8,1 %', 'darin MWST 8,1 %', 'Netto 2,6 %', 'darin MWST 2,6 %'],
            [[chf(a)] + sum([[chf(mwst(a, r, 1)['net']), chf(mwst(a, r, 1)['tax'])] for r, _ in RATES[:2]], []) for a in AMTS])

E1 = mwst(1000, .081)
E1b = mwst(1000, .081, 1)
E_hw = mwst(4800, .081)
E_mig = mwst(120, .026, 1)
E_hot = mwst(360, .038, 1)
E_velo = mwst(2500, .081, 1)
E_einf = 400 * .081
SSS_tax = 400000 * .062
SSS_eff = mwst(400000, .081, 1)['tax']

calc = '''function calc(){const b=num('b'),r=+$('r').value,g=$('d').value==='g',net=g?b/(1+r):b,gross=g?b:b*(1+r);
 return big(g?'Nettobetrag':'Bruttobetrag',mf(g?net:gross,2),'MWST '+pc(r))+kv([['Netto',mf(net,2)],['MWST',mf(gross-net,2)],['Brutto',mf(gross,2)],['MWST-Anteil am Bruttobetrag',pc(r/(1+r),3)]])}
'''

ART = f'''<h2 id="saetze">Wie hoch ist die Mehrwertsteuer in der Schweiz 2026?</h2>
<p>Seit 1. Januar 2024 gelten drei Sätze. Der Normalsatz beträgt <b>8,1 %</b> und trifft die meisten Waren und Dienstleistungen. Für Lebensmittel, Bücher, Zeitungen und Medikamente gilt der reduzierte Satz von 2,6 %. Hotelübernachtungen haben einen eigenen Sondersatz von 3,8 %. Daran ändert sich auch per 1. Januar 2027 nichts.</p>
<p>MWST steht für Mehrwertsteuer. Sie wird auf fast jedem Kauf aufgeschlagen, vom Unternehmen eingezogen und an die Eidgenössische Steuerverwaltung (ESTV) abgeliefert. Bezahlt wird sie am Ende von der Kundin oder vom Kunden.</p>
''' + table(['Satz', 'Gilt für', 'Beispiele'], [
    ['8,1 % Normalsatz', 'alles, was nicht reduziert oder Sondersatz ist', 'Kleider, Elektronik, Auto, Velo, Coiffeur, Handwerker, Treuhand, Restaurantbesuch, Bier, Wein, Tabak'],
    ['2,6 % reduzierter Satz', 'Güter des täglichen Bedarfs (Liste im Gesetz)', 'Nahrungsmittel, alkoholfreie Getränke, Leitungswasser, Medikamente, Bücher, Zeitungen, E-Books, Schnittblumen, Tierfutter, Dünger, Binden und Tampons'],
    ['3,8 % Sondersatz', 'Beherbergung', 'Hotelzimmer, Ferienwohnung, inklusive Frühstück, auch wenn es separat verrechnet wird'],
    ['0 %', 'Rechnungen ohne MWST', 'z. B. von Kleinunternehmen unter der Umsatzgrenze'],
]) + f'''
<p class="note">Quelle: ESTV, MWST-Steuersätze Schweiz. Im Rechner oben wählen Sie den Satz aus der Liste; «0 %» ist für Rechnungen ohne MWST gedacht.</p>

<h2 id="rechnen">MWST draufrechnen und herausrechnen</h2>
<p>Zuerst ein Beispiel. Ein Angebot lautet auf CHF 1’000 ohne MWST. Mit 8,1 % kommen {chf(E1['tax'])} dazu, die Rechnung lautet auf <b>{chf(E1['gross'])}</b>. Das ist das «Draufrechnen»: Nettobetrag mal 1,081.</p>
<p>Umgekehrt steht auf dem Kassenzettel oft nur der Endpreis. Kostet etwas CHF 1’000 inklusive MWST, steckt darin nicht CHF 81, sondern nur {chf(E1b['tax'])}. Netto bleiben {chf(E1b['net'])}. Der Grund: Die 8,1 % beziehen sich auf den Nettobetrag, nicht auf den Endpreis. Wer einfach 8,1 % vom Bruttobetrag abzieht, rechnet zu viel MWST heraus. Das ist der häufigste Fehler beim «Rausrechnen».</p>
''' + table(['Was Sie wollen', 'Formel', 'Beispiel CHF 1’000, 8,1 %'], [
    ['Netto → Brutto (MWST dazurechnen)', 'Netto × 1,081', chf(E1['gross'])],
    ['MWST auf einen Nettobetrag', 'Netto × 0,081', chf(E1['tax'])],
    ['Brutto → Netto (MWST abziehen)', 'Brutto ÷ 1,081', chf(E1b['net'])],
    ['MWST in einem Bruttobetrag', 'Brutto × 8,1 ÷ 108,1', chf(E1b['tax'])],
]) + f'''
<p>Für den reduzierten Satz ersetzen Sie 1,081 durch 1,026, für Hotels durch 1,038. Als Faustregel: Im Endpreis stecken beim Normalsatz rund 7,49 %, beim reduzierten Satz rund 2,53 % und beim Beherbergungssatz rund 3,66 % MWST. Der Rechner zeigt diesen Anteil in der letzten Zeile.</p>

<h3 id="netto-tabelle-h">Tabelle: Nettobetrag plus MWST</h3>
<div id="netto-tabelle">{T_N}</div>
<h3>Tabelle: MWST aus dem Bruttobetrag herausrechnen</h3>
{T_B}
<p class="note">Alle Werte mit der Formel dieses Rechners berechnet und auf Rappen gerundet.</p>

<h2 id="beispiele">Sechs Rechnungen aus dem Alltag</h2>
<h3>Offerte vom Maler</h3>
<p>Ein Maler offeriert CHF 4’800 exklusive MWST. Auf der Schlussrechnung stehen dann {chf(E_hw['tax'])} MWST und total {chf(E_hw['gross'])}. Fragen Sie bei Offerten immer, ob «inkl.» oder «exkl. MWST» gemeint ist. Bei Handwerkern und Firmenkunden wird oft netto offeriert, im Laden fast immer brutto.</p>
<h3>Wocheneinkauf im Supermarkt</h3>
<p>Ein Einkauf mit Brot, Gemüse, Milch und Mineralwasser kostet CHF 120. Alles fällt unter 2,6 %. Darin stecken nur {chf(E_mig['tax'])} MWST, netto {chf(E_mig['net'])}. Liegt eine Flasche Wein im Korb, gilt für diese Flasche 8,1 %: Getränke mit mehr als 0,5 Volumenprozent Alkohol sind keine reduziert besteuerten Lebensmittel. Auf dem Kassenzettel sehen Sie darum oft zwei Sätze nebeneinander.</p>
<h3>Zwei Nächte im Hotel</h3>
<p>Ein Doppelzimmer mit Frühstück kostet für zwei Nächte CHF 360. Mit 3,8 % sind darin {chf(E_hot['tax'])} MWST enthalten, netto {chf(E_hot['net'])}. Das Abendessen im Hotelrestaurant wird dagegen zum Normalsatz von 8,1 % abgerechnet, denn nur Übernachtung und Frühstück zählen zur Beherbergung.</p>
<h3>Neues Velo</h3>
<p>Ein E-Bike kostet im Laden CHF 2’500. Darin stecken {chf(E_velo['tax'])} MWST, der Händler erhält netto {chf(E_velo['net'])}. Für ein Geschäft, das das Velo für den Betrieb kauft, ist dieser Betrag als Vorsteuer zurückholbar (mehr dazu unten). Privatpersonen bezahlen die {chf(E_velo['tax'])} endgültig.</p>
<h3>Einkauf in Konstanz</h3>
<p>Sie kaufen in Deutschland Kleider für umgerechnet CHF 400 ohne deutsche Mehrwertsteuer und bringen sie über die Grenze. Die Wertfreigrenze liegt seit 1. Januar 2025 bei CHF 150 pro Person und Tag. Weil Sie darüber liegen, ist die Schweizer MWST auf dem ganzen Betrag fällig, nicht nur auf den CHF 250 darüber: 8,1 % von CHF 400 sind {chf(E_einf)}. Massgebend ist der bezahlte Preis laut Beleg; ist darauf die deutsche Mehrwertsteuer ausgewiesen, wird sie abgezogen. Lebensmittel würden auch beim Import mit 2,6 % belastet.</p>
<h3>Architekturbüro mit Saldosteuersatz</h3>
<p>Ein Büro nimmt im Halbjahr CHF 400’000 inklusive MWST ein und rechnet mit dem bewilligten Saldosteuersatz von 6,2 % ab. Es schuldet der ESTV {chf(SSS_tax, 0)}. Auf den Rechnungen an die Kunden stehen trotzdem 8,1 %. Rein rechnerisch stecken in CHF 400’000 brutto {chf(SSS_eff)} MWST. Die Differenz deckt pauschal die Vorsteuern, die das Büro nicht einzeln abziehen darf. Dieses Beispiel stammt von der ESTV.</p>

<h2 id="pflicht">Ab wann muss ich MWST abrechnen?</h2>
<p>Steuerpflichtig wird, wer im Jahr für mindestens <b>CHF 100’000</b> Umsatz aus steuerbaren Leistungen erzielt. Gezählt wird der Umsatz im In- und Ausland, also weltweit. Gewinn oder Lohn spielen keine Rolle. Eine Coiffeuse mit CHF 98’000 Umsatz ist nicht pflichtig, mit CHF 102’000 schon. Für nicht gewinnorientierte, ehrenamtlich geführte Sport- und Kulturvereine und für gemeinnützige Institutionen liegt die Grenze bei CHF 250’000.</p>
<p>Wer unter der Grenze bleibt, ist von der Steuerpflicht befreit. Wer pflichtig ist, rechnet in der Regel vierteljährlich mit der ESTV ab und zahlt die Steuer innert 60 Tagen nach Ende der Abrechnungsperiode. Abgerechnet wird online im ePortal der ESTV. Seit 2025 dürfen Unternehmen mit höchstens CHF 5’005’000 Umsatz auf Antrag auch einmal pro Jahr abrechnen; sie zahlen dann während des Jahres Raten, bei der effektiven Methode am 30. Mai, 30. August und 30. November. Den Antrag stellen sie im ePortal spätestens 60 Tage nach Beginn der Steuerperiode, also bis Ende Februar.</p>
<p>Ein Punkt, den viele übersehen: Wer als Privatperson oder kleines Unternehmen ohne MWST-Nummer Dienstleistungen aus dem Ausland einkauft, etwa Software oder Beratung, wird bezugsteuerpflichtig, sobald diese Bezüge im Kalenderjahr mehr als CHF 10’000 betragen. Die Meldung an die ESTV ist dann innert 60 Tagen nach Jahresende fällig.</p>

<h2 id="vorsteuer">Vorsteuer: warum Firmen die MWST zurückholen</h2>
<p>Ein MWST-pflichtiges Unternehmen zahlt nicht die ganze MWST seiner Verkäufe an die ESTV. Es zieht die MWST ab, die es selbst seinen Lieferanten bezahlt hat. Diese heisst Vorsteuer. Ein Schreiner verkauft einen Tisch für CHF 2’000 netto plus CHF 162 MWST. Das Holz hat ihn CHF 600 netto plus CHF 48.60 MWST gekostet. An die ESTV gehen CHF 162 minus CHF 48.60, also CHF 113.40. Besteuert wird so nur der Mehrwert, den der Schreiner geschaffen hat. Daher kommt der Name.</p>

<h2 id="saldo">Saldosteuersatz und Pauschalsteuersatz</h2>
<p>Kleinere Unternehmen können sich die Vorsteuer-Rechnerei sparen. Mit der Saldosteuersatzmethode multiplizieren sie den Umsatz inklusive MWST mit einem von der ESTV bewilligten Branchensatz und liefern diesen Betrag ab. Vorsteuern ziehen sie keine ab. Es gibt zehn solche Sätze zwischen 0,1 % und 6,8 %. Bedingung: höchstens CHF 5,024 Millionen steuerbarer Umsatz im Jahr und höchstens CHF 108’000 Steuer nach Saldosteuersatz. Abgerechnet wird dann halbjährlich.</p>
<p>Lohnt sich das? Für Dienstleister mit wenig Einkäufen meistens, weil es Zeit spart. Für Betriebe mit grossen Investitionen, etwa einer neuen Maschine, eher nicht: Die Vorsteuer darauf geht bei dieser Methode verloren. Rechnen Sie das vor dem Wechsel einmal durch.</p>
<p>Die Pauschalsteuersatzmethode funktioniert ähnlich, ist aber für Gemeinwesen und verwandte Einrichtungen gedacht, zum Beispiel Gemeinden, private Schulen und Spitäler oder Transportunternehmen des öffentlichen Verkehrs, sowie für Vereine und Stiftungen. Sie gilt unabhängig vom Umsatz, abgerechnet wird vierteljährlich.</p>

<h2 id="aenderungen">Steigt die Mehrwertsteuer 2027 oder 2028?</h2>
<p>Für 2027 ist keine Änderung beschlossen. Die Sätze 8,1 %, 2,6 % und 3,8 % gelten weiter. Für die kommenden Jahre waren zwei Erhöhungen im Gespräch:</p>
<p><b>AHV-Zusatzfinanzierung:</b> Das Parlament hatte am 19. Juni 2026 beschlossen, die MWST um 0,4 Prozentpunkte zu erhöhen, um die 13. AHV-Rente mitzufinanzieren, frühestens ab 2028. Darüber stimmten Volk und Stände ab. In der Volksabstimmung vom 29. November 2026 wurde die Vorlage abgelehnt. Diese Erhöhung kommt also nicht.</p>
<p>Armee und Sicherheit: Der Bundesrat hatte am 12. August 2026 eine befristete Erhöhung um 0,5 Prozentpunkte beim Normalsatz vorgeschlagen. Das Parlament will weniger: Laut VBS (Stand 15. Dezember 2026) geht es nun um 0,2 Prozentpunkte beim Normalsatz und 0,1 beim Beherbergungssatz, befristet von Januar 2029 bis 2045; der reduzierte Satz bliebe gleich. Die Schlussabstimmungen im Parlament standen Mitte Dezember noch aus. Weil die Verfassung geändert wird, entscheiden Volk und Stände, frühestens 2028. Zum Vergleich: 0,2 Prozentpunkte mehr wären auf CHF 1’000 netto CHF 2.</p>
<p>Beherbergung: Der Sondersatz von 3,8 % war bis Ende 2027 befristet. Das Parlament hat am 2. Oktober 2026 beschlossen, ihn bis 31. Dezember 2031 zu verlängern. Gegen diese Gesetzesänderung kann das Referendum ergriffen werden; kommt keines zustande, tritt sie am 1. Januar 2028 in Kraft.</p>

<h3>Seit wann gibt es die Mehrwertsteuer in der Schweiz?</h3>
<p>Seit 1. Januar 1995. Seither wurden die Sätze sechsmal angepasst, 2018 sogar leicht nach unten.</p>
''' + table(['Ab', 'Normalsatz', 'Reduziert', 'Beherbergung'], [
    ['1.1.1995', '6,5 %', '2 %', '–'], ['1.10.1996', '6,5 %', '2 %', '3 %'], ['1.1.1999', '7,5 %', '2,3 %', '3,5 %'],
    ['1.1.2001', '7,6 %', '2,4 %', '3,6 %'], ['1.1.2011', '8 %', '2,5 %', '3,8 %'], ['1.1.2018', '7,7 %', '2,5 %', '3,7 %'],
    ['1.1.2024', '8,1 %', '2,6 %', '3,8 %']]) + '''
<p class="note">Quelle: BAZG, Publikation 52.15 «Mehrwertsteuersätze».</p>

<h2 id="liechtenstein">Liechtenstein und Einkäufe im Ausland</h2>
<p>Liechtenstein hat dieselben MWST-Sätze wie die Schweiz. Grundlage ist der Zollvertrag und der darauf gestützte Mehrwertsteuervertrag: Liechtenstein übernimmt das Schweizer MWST-Recht parallel, die Erhöhung auf 8,1 % galt dort ebenfalls ab 1. Januar 2024. Für die MWST gilt Liechtenstein als Inland, eine Lieferung von Buchs nach Vaduz ist also kein Export. Abgerechnet wird bei der Liechtensteiner Steuerverwaltung.</p>
<p>Beim Einkauf im Ausland zählt die Wertfreigrenze von CHF 150 pro Person und Tag. Sie gilt auch für Kinder, kann aber nicht für einen einzelnen Gegenstand über CHF 150 aufgeteilt werden: Ein Fernseher für CHF 600 ist immer steuerpflichtig, auch wenn vier Personen im Auto sitzen. Für die Einfuhrsteuer gelten dieselben Sätze wie im Inland.</p>
'''

FAQ = [
    ('Wie viel Prozent Mehrwertsteuer hat die Schweiz 2026?',
     'Normalsatz 8,1 %, reduzierter Satz 2,6 % (Lebensmittel, Bücher, Zeitungen, Medikamente) und 3,8 % für Hotelübernachtungen. Die Sätze gelten seit 1. Januar 2024.'),
    ('Ändert sich die Mehrwertsteuer in der Schweiz 2027?',
     'Nein. Für 2027 ist keine Änderung beschlossen. Die Erhöhung um 0,4 Prozentpunkte für die AHV wurde am 29. November 2026 an der Urne abgelehnt.'),
    ('Wie rechne ich die MWST aus einem Bruttobetrag heraus?',
     f'Bruttobetrag ÷ 1,081 ergibt den Nettobetrag. Aus CHF 1’000 brutto werden {chf(E1b["net"])} netto und {chf(E1b["tax"])} MWST. Nicht einfach 8,1 % abziehen, das ergibt zu viel.'),
    ('Wie hoch ist die MWST auf Lebensmittel in der Schweiz?',
     '2,6 %. Ausgenommen sind alkoholische Getränke (mehr als 0,5 Vol.-%), für die 8,1 % gelten. Wer im Restaurant isst, bezahlt ebenfalls 8,1 %, weil das als gastgewerbliche Leistung gilt.'),
    ('Wie viel MWST ist auf Bier und Wein?',
     'Der Normalsatz von 8,1 %, im Laden wie im Restaurant. Alkoholfreie Getränke im Laden kosten 2,6 %.'),
    ('Welcher Satz gilt für Bücher und Zeitungen?',
     '2,6 %, auch für E-Books und elektronische Zeitungen, sofern sie keinen Werbecharakter haben.'),
    ('Wie viel MWST ist auf Heizöl?',
     'Heizöl steht nicht auf der Liste des reduzierten Satzes. Es gilt der Normalsatz von 8,1 %.'),
    ('Ab wann ist man in der Schweiz MWST-pflichtig?',
     'Ab CHF 100’000 Jahresumsatz aus steuerbaren Leistungen, gerechnet weltweit. Für ehrenamtlich geführte, nicht gewinnorientierte Sport- und Kulturvereine sowie gemeinnützige Institutionen ab CHF 250’000.'),
    ('Hat Liechtenstein die gleiche Mehrwertsteuer wie die Schweiz?',
     'Ja. Wegen des Mehrwertsteuervertrags gelten in Liechtenstein dieselben Sätze: 8,1 %, 2,6 % und 3,8 %.'),
    ('Wie viel darf ich MWST-frei aus dem Ausland einführen?',
     'Waren für CHF 150 pro Person und Tag (seit 1. Januar 2025). Liegen Sie darüber, wird die MWST auf dem ganzen Wert fällig.'),
    ('Was ist der Saldosteuersatz?',
     'Ein Branchensatz zwischen 0,1 % und 6,8 %, den kleinere Unternehmen (bis CHF 5,024 Mio. Umsatz, höchstens CHF 108’000 Steuer) auf ihren Bruttoumsatz anwenden. Dafür dürfen sie keine Vorsteuer abziehen.'),
    ('Wie oft muss ich die MWST abrechnen?',
     'In der Regel vierteljährlich, mit Saldosteuersatz halbjährlich. Seit 2025 ist auf Antrag eine jährliche Abrechnung mit Raten möglich, für Umsätze bis CHF 5’005’000.'),
]

SRC = (f'<p class="note">Quellen (geprüft am {CHK}): '
       '<a href="https://www.estv.admin.ch/de/mwst-steuersaetze-schweiz" rel="nofollow">ESTV – MWST-Steuersätze Schweiz</a>; '
       '<a href="https://www.estv2.admin.ch/stp/ds/d-grundsaetze-der-mehrwertsteuer-de.pdf" rel="nofollow">ESTV – Grundsätze der Mehrwertsteuer (Stand 1.1.2025)</a>; '
       '<a href="https://www.estv.admin.ch/de/mwst-saldosteuersaetze-pauschalsteuersaetze" rel="nofollow">ESTV – Saldo- und Pauschalsteuersätze</a>; '
       '<a href="https://www.estv.admin.ch/de/mwst-jaehrliche-abrechnung-2025" rel="nofollow">ESTV – Jährliche Abrechnung</a>; '
       '<a href="https://www.kmu.admin.ch/de/mwst-so-funktioniert-die-mehrwertsteuer" rel="nofollow">KMU-Portal – So funktioniert die MWST</a>; '
       '<a href="https://www.bazg.admin.ch/dam/de/sd-web/6IIiloptXCOn/52_15_mehrwertsteuersaetze.pdf" rel="nofollow">BAZG – Mehrwertsteuersätze seit 1995</a>; '
       '<a href="https://www.bazg.admin.ch/dam/de/sd-web/E6uJ8zU45LH4/mehrwertsteuer-2025-de.pdf" rel="nofollow">BAZG – Merkblatt Mehrwertsteuer</a>; '
       '<a href="https://www.bazg.admin.ch/de/wertfreigrenze-mehrwertsteuer-einreise-150-franken" rel="nofollow">BAZG – Wertfreigrenze CHF 150</a>; '
       '<a href="https://www.llv.li/files/srk/bua_019_2023_bua_abanderung-der-mehrwertsteuer.pdf" rel="nofollow">Regierung Liechtenstein – BuA 19/2023</a>; '
       '<a href="https://www.estv.admin.ch/de/newnsb/YeHeAeRjBLyDNc7n_u0ZD" rel="nofollow">ESTV – Sondersatz Beherbergung (15.4.2026)</a>; '
       '<a href="https://www.parlament.ch/de/services/news/Seiten/2026/20260929131147875194158159026_bsd110.aspx" rel="nofollow">Parlament – Sondersatz bis 2031</a>; '
       '<a href="https://www.admin.ch/de/ahv-zusatzfinanzierung" rel="nofollow">admin.ch – AHV-Zusatzfinanzierung</a>; '
       '<a href="https://www.ch.ch/de/abstimmungen-und-wahlen/abstimmungen/volksabstimmung-vom-29-november-2026/" rel="nofollow">ch.ch – Volksabstimmung 29.11.2026</a>; '
       '<a href="https://www.admin.ch/de/newnsb/oGUkWkIOK86tJ_eqjt5Ng" rel="nofollow">Bundesrat – MWST für Sicherheit (12.8.2026)</a>; '
       '<a href="https://www.vbs.admin.ch/de/parlament-fonds-mwst" rel="nofollow">VBS – Parlament, Fonds und MWST (15.12.2026)</a>. '
       'Beispiele mit der Formel dieses Rechners berechnet. Unverbindliche Berechnung; massgebend sind Gesetz und Praxis der ESTV.</p>')

ART += '<h2 id="faq" style="margin-top:22px">Häufige Fragen zur MWST</h2>' + ''.join(f'<h3>{q_}</h3><p>{a_}</p>' for q_, a_ in FAQ) + SRC

TITLE = 'MWST-Rechner Schweiz 2026/2027 – 8,1 %, 2,6 % und 3,8 %'
DESC = 'Mehrwertsteuer Schweiz 2026 und 2027: 8,1 %, 2,6 %, 3,8 %. MWST draufrechnen und herausrechnen, Pflicht ab CHF 100’000, Saldosteuersatz, Liechtenstein.'

if __name__ == '__main__':
    out = build(P, TITLE, DESC, ART, FAQ, calc=calc)
    add_top(out, [('Von', 'Hong Life Rechner'), ('Geprüft', CHK), ('Quellen', 'ESTV, BAZG, Bundesrat')],
            [('form', 'Rechner'), ('saetze', 'MWST-Sätze 2026'), ('rechnen', 'Draufrechnen und herausrechnen'),
             ('beispiele', 'Sechs Rechnungen'), ('pflicht', 'Ab wann MWST-pflichtig?'), ('vorsteuer', 'Vorsteuer'),
             ('saldo', 'Saldosteuersatz'), ('aenderungen', 'Erhöhung 2027/2028?'), ('liechtenstein', 'Liechtenstein, Ausland'),
             ('faq', 'Häufige Fragen')],
            toc_title='Auf dieser Seite', views=('#netto-tabelle', 'de'))
    print(out)
