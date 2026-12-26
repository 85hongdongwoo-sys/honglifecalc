"""/de/calculator.html (2026-12-15) — Deutsch (de-DE), Taschenrechner online mit %-Taste, Verlauf.

Alle Rechenbeispiele wurden am 15.12.2026 im Rechner dieser Seite per Tastendruck (Playwright) eingegeben
und die Anzeige abgelesen (nach den Deploy-Patches, inkl. build/patch_calc_dec_key.py).

Offizielle Angaben, geprüft am 15.12.2026:
- Zoll online, Internetbestellungen: Einfuhrumsatzsteuer 19 Prozent; für einige Waren wie Lebensmittel oder Bücher
  ermäßigter Satz 7 Prozent.
  https://www.zoll.de/DE/Privatpersonen/Postsendungen-Internetbestellungen/Sendungen-aus-einem-Nicht-EU-Staat/Zoll-und-Steuern/Internetbestellungen/internetbestellungen.html
- Deutscher Bundestag, Textarchiv 2025 KW 49 (Steueränderungsgesetz 2025, beschlossen 4.12.2025): Umsatzsteuer für
  Speisen in der Gastronomie ab 1. Januar 2026 dauerhaft 7 %; Getränke nicht erfasst.
  https://www.bundestag.de/dokumente/textarchiv/2025/kw49-de-steueraenderungsgesetz-1128142
- Bundesregierung: Senkung für Speisen in Restaurants/Catering von 19 auf 7 % ab 1.1.2026, Getränke ausgenommen;
  Bundesrat hat am 19. Dezember (2025) zugestimmt.
  https://www.bundesregierung.de/breg-de/aktuelles/steueraenderungsgesetz-bundesrat-2383684
Nicht verwendet: gesetze-im-internet.de (§ 12 UStG, § 3 Nr. 51 EStG Trinkgeld) heute nicht abrufbar → keine Aussage
zur Steuerfreiheit von Trinkgeld; keine Aussage zu üblicher Trinkgeldhöhe.
"""
import sys; sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/de/calculator.html'
CHK = '15. Dezember 2026'

BOX = ('<p class="hl-ans" style="background:#F3F8FF;border:1px solid #D6E6FD;border-radius:12px;padding:12px 14px;margin:0 0 14px;line-height:1.6">'
       'Dieser Taschenrechner rechnet Punkt vor Strich: 2 + 3 × 4 ergibt <b>14</b>, nicht 20. '
       'Die %-Taste arbeitet wie am Handy: 100 + 19 % = 119. So schlagen Sie 2026 die Mehrwertsteuer von 19 % auf; '
       'zurück zum Nettobetrag kommen Sie nur mit ÷ 1,19, nicht mit − 19 %.</p>')

keys = table(['Taste', 'Was sie macht', 'Auf der Tastatur'], [
    ['AC', 'Löscht alles und fängt bei 0 neu an', 'Esc'],
    ['⌫', 'Nimmt die letzte getippte Ziffer weg', 'Rücktaste'],
    ['%', 'Prozent: nach + oder − vom Wert davor, sonst geteilt durch 100', '%'],
    ['±', 'Macht aus einer positiven Zahl eine negative und umgekehrt', '—'],
    ['÷ × − +', 'Die vier Grundrechenarten', '/ * - +'],
    [',', 'Komma für Dezimalzahlen', 'Komma oder Punkt'],
    ['=', 'Ergebnis; noch einmal drücken wiederholt den letzten Schritt', 'Enter oder ='],
])

order = table(['Eingabe', 'Ergebnis', 'Warum'], [
    ['2 + 3 × 4 =', '14', 'Erst 3 × 4 = 12, dann 2 + 12'],
    ['8 ÷ 2 × 4 =', '16', '× und ÷ sind gleich stark, also von links: 4 × 4'],
    ['10 − 4 − 3 =', '3', 'Von links nach rechts: 6 − 3'],
    ['30 ÷ 120 × 100 =', '25', 'Anteil in Prozent: 30 von 120 sind 25 %'],
    ['1 ÷ 3 × 3 =', '1', 'Der kleine Rundungsrest wird geglättet'],
    ['7 ÷ 3 =', '2,3333333333', 'Angezeigt werden höchstens 10 Nachkommastellen'],
    ['2 × 3 = = =', '54', 'Jedes weitere = rechnet noch einmal × 3'],
])

pct = table(['Aufgabe', 'Tippen', 'Anzeige', 'Was intern passiert'], [
    ['10 % aufschlagen', '50 + 10 % =', '55', '10 % von 50 sind 5'],
    ['20 % Rabatt', '89,99 − 20 % =', '71,992', '20 % von 89,99 sind 17,998'],
    ['15 % von einem Betrag', '200 × 15 % =', '30', '15 % wird zu 0,15'],
    ['Zwei Rabatte nacheinander', '100 − 30 % − 20 % =', '56', 'Der zweite Rabatt gilt auf 70, nicht auf 100'],
    ['5 % zweimal', '2000 + 5 % = + 5 % =', '2.205', 'Wie Zinseszins: 2.100, dann 2.205'],
    ['Verdoppeln', '500 + 100 % =', '1.000', '100 % von 500 sind 500'],
])

vat = table(['Fall', 'Tippen', 'Anzeige', 'Auf Cent'], [
    ['19 % auf 100 € netto', '100 + 19 % =', '119', '119,00 €'],
    ['19 % auf 49,99 € netto', '49,99 + 19 % =', '59,4881', '59,49 €'],
    ['7 % auf 320 € netto', '320 + 7 % =', '342,4', '342,40 €'],
    ['Netto aus 49,99 € brutto (19 %)', '49,99 ÷ 1,19 =', '42,0084033613', '42,01 €'],
    ['Steueranteil in 49,99 € (19 %)', '49,99 × 19 ÷ 119 =', '7,9815966387', '7,98 €'],
    ['Netto aus 107 € brutto (7 %)', '107 ÷ 1,07 =', '100', '100,00 €'],
    ['Falsch: 19 % von 119 abziehen', '119 − 19 % =', '96,39', 'ergibt nicht 100'],
])

daily = table(['Alltagsfrage', 'Tippen', 'Anzeige'], [
    ['Trinkgeld 10 % auf 47,60 €', '47,6 + 10 % =', '52,36'],
    ['Nur das Trinkgeld (10 %)', '47,6 × 10 % =', '4,76'],
    ['Rechnung durch drei teilen', '86,4 ÷ 3 =', '28,8'],
    ['Preis pro Kilo: 400 g für 2,49 €', '2,49 ÷ 0,4 =', '6,225'],
    ['Miete aufs Jahr: 850 € im Monat', '850 × 12 =', '10.200'],
    ['Sechs Flaschen à 1,95 €', '6 × 1,95 =', '11,7'],
    ['15 % Rabatt auf 1.299 €', '1299 − 15 % =', '1.104,15'],
    ['Strom: 32 kWh zu 0,38 € (Beispielpreis)', '0,38 × 32 =', '12,16'],
])

FAQ = [
    ('Rechnet der Taschenrechner Punkt vor Strich?',
     'Ja. Mal und Geteilt kommen vor Plus und Minus. 2 + 3 × 4 ergibt deshalb 14. Ein einfacher Billig-Taschenrechner, der jeden Schritt sofort ausrechnet, zeigt bei derselben Eingabe 20.'),
    ('Wie rechne ich die Mehrwertsteuer mit dem Taschenrechner aus?',
     'Aufschlagen: Nettobetrag, dann + 19 % und =. Aus 100 € werden 119 €. Herausrechnen: Bruttobetrag ÷ 1,19. Aus 119 € werden wieder 100 €. Beim ermäßigten Satz nehmen Sie 7 % und 1,07.'),
    ('Warum ergibt 119 − 19 % nicht 100?',
     'Weil die 19 % dann von 119 genommen werden, nicht von 100. 19 % von 119 sind 22,61, und 119 − 22,61 = 96,39. Den Nettobetrag bekommen Sie mit 119 ÷ 1,19 = 100.'),
    ('Wie viel Mehrwertsteuer zahlt man im Restaurant 2026?',
     'Seit dem 1. Januar 2026 gilt für Speisen in der Gastronomie der ermäßigte Satz von 7 %. Getränke sind davon ausgenommen und bleiben bei 19 %. Auf einer Rechnung stehen deshalb oft zwei Steuersätze.'),
    ('Wie funktioniert die Prozenttaste genau?',
     'Steht vor der Prozentzahl ein + oder −, rechnet der Rechner den Prozentwert vom Betrag davor: 50 + 10 % = 50 + 5 = 55. Steht davor ein × oder ÷, wird die Prozentzahl nur durch 100 geteilt: 200 × 15 % = 200 × 0,15 = 30.'),
    ('Wie gebe ich eine Kommazahl ein?',
     'Mit der Komma-Taste unten neben der 0. Auf der Computertastatur funktionieren Komma und Punkt gleichermaßen. Die Anzeige schreibt deutsch: 1.234,5 bedeutet eintausendzweihundertvierunddreißig Komma fünf.'),
    ('Was passiert, wenn ich durch 0 teile?',
     'Durch null kann man nicht teilen. Der Rechner zeigt dann einen Strich (—). Drücken Sie AC und fangen Sie neu an; rechnen Sie mit dem Strich weiter, bleibt das Ergebnis ein Strich.'),
    ('Warum steht da plötzlich ein e in der Anzeige?',
     'Ab einer Billiarde (eine 1 mit 15 Nullen) oder unter 0,0000001 schaltet die Anzeige auf Zehnerpotenzen um. 9,9999998e+15 heißt 9,9999998 mal 10 hoch 15. Das ist dieselbe Schreibweise wie auf einem Schultaschenrechner.'),
    ('Wird mein Verlauf gespeichert?',
     'Die letzten 30 Rechnungen bleiben nur in Ihrem eigenen Browser gespeichert, sie werden nicht an uns geschickt. Ein Klick auf eine Zeile holt das Ergebnis zurück. Mit „Verlauf löschen“ ist alles weg.'),
    ('Kann ich mit Klammern rechnen?',
     'Dieser einfache Rechner hat keine Klammertasten. Rechnen Sie den Teil in der Klammer zuerst aus und tippen Sie danach weiter, oder holen Sie das Zwischenergebnis per Klick aus dem Verlauf. Für Klammern, Potenzen und Wurzeln gibt es den wissenschaftlichen Rechner.'),
]

SRC = (f'<p class="note">Quellen (geprüft am {CHK}): '
       '<a href="https://www.zoll.de/DE/Privatpersonen/Postsendungen-Internetbestellungen/Sendungen-aus-einem-Nicht-EU-Staat/Zoll-und-Steuern/Internetbestellungen/internetbestellungen.html" rel="nofollow">Zoll online – Steuersatz 19 Prozent, ermäßigt 7 Prozent (z. B. Lebensmittel, Bücher)</a>; '
       '<a href="https://www.bundestag.de/dokumente/textarchiv/2025/kw49-de-steueraenderungsgesetz-1128142" rel="nofollow">Deutscher Bundestag – Steueränderungsgesetz 2025: 7 % auf Speisen in der Gastronomie ab 1. Januar 2026</a>; '
       '<a href="https://www.bundesregierung.de/breg-de/aktuelles/steueraenderungsgesetz-bundesrat-2383684" rel="nofollow">Bundesregierung – Entlastungen für Pendler und Gastronomie (Getränke ausgenommen)</a>. '
       'Alle Rechenbeispiele wurden mit diesem Taschenrechner eingetippt. Preise in den Beispielen sind ausgedacht und keine Marktpreise.</p>')

ART = BOX + f'''<h2 id="tasten">Die Tasten im Überblick</h2>
<p>Der Rechner sieht aus wie der auf dem Handy und verhält sich auch so. Oben steht die Rechnung, darunter groß die aktuelle Zahl. Unter dem Tastenfeld sammelt sich der Verlauf. Sie können mit der Maus tippen, mit dem Finger oder direkt auf der Tastatur.</p>
{keys}
<p>Ein Unterschied zum Billig-Rechner aus der Schublade: Wenn Sie aus Versehen zwei Rechenzeichen hintereinander drücken, etwa + und dann ×, zählt nur das letzte. Sie müssen also nicht neu anfangen, wenn Sie sich vertippt haben.</p>

<h2 id="punkt">Punkt vor Strich – so rechnet der Rechner</h2>
<p>In der Grundschule heißt die Regel „Punkt vor Strich“. Die Punkte sind die Zeichen für Mal und Geteilt, die Striche die für Plus und Minus. Mal und Geteilt werden zuerst gerechnet. Sind zwei Zeichen gleich stark, geht es von links nach rechts.</p>
<p>Genau so arbeitet dieser Taschenrechner. Bei 2 + 3 × 4 rechnet er erst 3 × 4 = 12 und dann 2 + 12. Das Ergebnis ist <b>14</b>. Viele einfache Rechner tun das nicht: Sie rechnen 2 + 3 = 5 sofort aus und nehmen dann mal 4. Heraus kommt 20, und das ist mathematisch falsch.</p>
{order}
<p>Die letzte Zeile ist ein kleiner Trick für Wiederholungen. Nach dem ersten = merkt sich der Rechner den letzten Schritt, hier „× 3“. Jedes weitere = wendet ihn noch einmal an. So lassen sich Verdopplungen oder ein gleichbleibender Aufschlag schnell durchspielen.</p>

<h2 id="prozent">Die Prozenttaste</h2>
<p>Prozent heißt „von hundert“. 15 % sind 15 von 100, als Kommazahl also 0,15. Die %-Taste nimmt Ihnen das Umrechnen ab, und zwar je nachdem, was davor steht.</p>
<p>Steht ein Plus oder Minus davor, rechnet sie den Prozentwert vom bisherigen Betrag aus. Aus 50 + 10 % wird 50 + 5. Das ist praktisch für Aufschläge und Rabatte. Steht ein Mal oder Geteilt davor, macht sie aus der Prozentzahl nur eine Kommazahl: 200 × 15 % ist 200 × 0,15.</p>
{pct}
<p>Achten Sie auf die Zeile mit den zwei Rabatten. „30 % und dann noch 20 % extra“ klingt nach 50 %, ist es aber nicht. Der zweite Nachlass gilt auf den schon reduzierten Preis. Aus 100 € werden 56 €, nicht 50 €. Wer im Schlussverkauf mit „Extra-Rabatt an der Kasse“ wirbt, meint fast immer diese Rechnung.</p>

<h2 id="mwst">Mehrwertsteuer: 19 % und 7 %</h2>
<p>In Deutschland gibt es zwei Steuersätze. Der normale Satz beträgt <b>19 %</b>. Für bestimmte Waren, zum Beispiel Lebensmittel und Bücher, gilt der ermäßigte Satz von <b>7 %</b>. Das bestätigt auch der Zoll für Bestellungen aus dem Ausland.</p>
<p>Neu seit dem 1. Januar 2026: Speisen im Restaurant, im Imbiss oder beim Catering werden mit 7 % besteuert. Der Bundestag hat das im Steueränderungsgesetz 2025 dauerhaft so beschlossen. Getränke sind ausgenommen und kosten weiter 19 % Steuer. Deshalb finden Sie auf einem Kassenbon oft zwei Zeilen, eine mit 7 % und eine mit 19 %.</p>
{vat}
<p>Die letzte Zeile ist der häufigste Fehler überhaupt. Wer vom Bruttopreis 19 % abzieht, landet zu niedrig, weil die 19 % dann vom größeren Betrag genommen werden. Merken Sie sich lieber eine einzige Zahl: <b>1,19</b>. Mal 1,19 macht aus netto brutto, geteilt durch 1,19 macht aus brutto netto. Beim ermäßigten Satz ist es 1,07.</p>
<h3>Beispiel: eine Restaurantrechnung mit zwei Sätzen</h3>
<p>Sie essen für 24,50 € und trinken für 8,90 €, zusammen 33,40 €. In den 24,50 € fürs Essen stecken 7 % Steuer. Rechnung: 24,5 × 7 ÷ 107 = 1,6028…, also 1,60 €. In den 8,90 € für die Getränke stecken 19 %: 8,9 × 19 ÷ 119 = 1,4210…, also 1,42 €. Netto sind das 22,90 € fürs Essen und 7,48 € für die Getränke. Für Privatleute ist das nur Neugier. Wer eine Bewirtung als Geschäftsausgabe abrechnet, braucht die Aufteilung aber genau so.</p>
<p>Bei Beträgen mit Steuer müssen Sie am Ende selbst auf den Cent runden. Der Rechner zeigt bis zu zehn Nachkommastellen, weil er nicht weiß, ob Sie mit Euro, Kilogramm oder Litern rechnen.</p>

<h2 id="alltag">Rechnen im Alltag</h2>
<p>Die meisten Rechnungen im Alltag sind kurz: ein Rabatt, ein Trinkgeld, eine geteilte Rechnung. Hier einige Beispiele, so wie man sie wirklich eintippt.</p>
{daily}
<p>Beim Trinkgeld runden viele einfach auf einen glatten Betrag. 52,36 € werden dann zu 53 €. Ob Sie 5 oder 10 % geben, ist Ihre Sache, eine feste Regel gibt es nicht. Wer nur wissen will, wie viel das Trinkgeld ausmacht, tippt Betrag × 10 % und sieht sofort 4,76.</p>
<p>Der Preis pro Kilo hilft beim Vergleichen im Supermarkt. Eine 400-g-Packung für 2,49 € kostet 6,23 € pro Kilo. Teilen Sie den Preis einfach durch das Gewicht in Kilogramm, also durch 0,4. Bei Litern geht es genauso.</p>
<p>Die Zeile mit dem Strom zeigt nur die Rechenart, der Preis von 0,38 € pro kWh ist ein Beispiel. Ihren eigenen Arbeitspreis finden Sie auf der Stromrechnung. Für Geräte gibt es einen eigenen <a href="/de/stromkosten-rechner.html">Stromkosten-Rechner</a>, für Autofahrten den <a href="/de/spritkosten-rechner.html">Spritkosten-Rechner</a>.</p>

<h2 id="anzeige">Komma, Tausenderpunkt und große Zahlen</h2>
<p>In Deutschland ist es umgekehrt wie im Englischen. Das Komma trennt die Nachkommastellen, der Punkt die Tausender. 1.104,15 bedeutet eintausendeinhundertvier Euro und fünfzehn Cent. Der Rechner schreibt Ergebnisse genau so. Beim Tippen können Sie auf der Tastatur Komma oder Punkt drücken, beides wird als Komma verstanden.</p>
<p>Computer rechnen intern mit Zweierzahlen. Darum kommt bei 0,1 + 0,2 in vielen Programmen 0,30000000000000004 heraus. Dieser Rechner rundet auf zwölf gültige Stellen und zeigt sauber 0,3. Auch 1 ÷ 3 × 3 ergibt wieder genau 1.</p>
<p>Sehr große und sehr kleine Ergebnisse erscheinen als Zehnerpotenz. 99.999.999 × 99.999.999 zeigt 9,9999998e+15. Das „e+15“ heißt „mal 10 hoch 15“. Die Zahl ist also knapp zehn Billiarden. 1 ÷ 300.000.000 zeigt 3,33333333e-9, eine sehr kleine Zahl mit acht Nullen nach dem Komma.</p>

<h2 id="verlauf">Verlauf und Tastatur</h2>
<p>Jede fertige Rechnung landet im Verlauf unter dem Rechner, die neueste oben. Gespeichert werden die letzten 30 Rechnungen, und zwar nur in Ihrem Browser. Ein Klick auf eine Zeile holt das Ergebnis in die Anzeige zurück, sodass Sie damit weiterrechnen können. Das ersetzt die fehlenden Klammern: erst den Teil in der Klammer ausrechnen, dann das Ergebnis aus dem Verlauf holen.</p>
<p>Am Computer geht es mit der Tastatur schneller. Ziffern, + − * /, Enter für das Ergebnis, Rücktaste zum Korrigieren und Esc zum Löschen. Wer viele Zahlen addieren muss, etwa Belege für die Steuererklärung, tippt einfach Zahl, Plus, Zahl, Plus und am Ende Enter.</p>

<h2 id="fehler">Typische Stolperfallen</h2>
<p>Erstens: Brutto und Netto verwechseln. Bei Angeboten von Handwerkern steht oft der Nettopreis, im Laden immer der Bruttopreis. Fragen Sie im Zweifel nach. Zweitens: Prozente vom falschen Wert. „Um 20 % teurer“ und dann „um 20 % billiger“ bringt Sie nicht zum Ausgangspreis zurück. 100 + 20 % sind 120, und 120 − 20 % sind 96.</p>
<p>Drittens: zu früh runden. Wenn Sie mehrere Schritte rechnen, lassen Sie die Kommastellen stehen und runden erst am Ende. Viertens: das Ergebnis weiter benutzen, obwohl Sie neu anfangen wollten. Nach dem = startet eine neue Ziffer automatisch eine neue Rechnung, ein Rechenzeichen rechnet dagegen mit dem Ergebnis weiter. Im Zweifel einmal AC drücken.</p>
<h2 id="faq" style="margin-top:22px">Häufige Fragen zum Taschenrechner</h2>''' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + SRC

TITLE = 'Taschenrechner online – mit Prozent, MwSt. 19 % & Verlauf (2026)'
DESC = ('Taschenrechner mit %-Taste und Verlauf: Punkt vor Strich, MwSt. 19 % und 7 % aufschlagen '
        'oder herausrechnen, Rabatt und Trinkgeld, mit Beispielen.')

if __name__ == '__main__':
    print(len(TITLE), len(DESC))
    out = build(P, TITLE, DESC, ART, FAQ)
    add_top(out, [('Von', 'Hong Life Rechner'), ('Geprüft', CHK), ('Quellen', 'Zoll, Deutscher Bundestag, Bundesregierung')],
            [('form', 'Taschenrechner'), ('tasten', 'Die Tasten'), ('punkt', 'Punkt vor Strich'), ('prozent', 'Prozenttaste'),
             ('mwst', 'Mehrwertsteuer 19 % und 7 %'), ('alltag', 'Rechnen im Alltag'), ('anzeige', 'Komma und große Zahlen'),
             ('verlauf', 'Verlauf und Tastatur'), ('fehler', 'Stolperfallen'), ('faq', 'Häufige Fragen')],
            'Auf dieser Seite')
    print(out)
