"""/de/stromkosten-rechner.html (2026-12-15) — Deutsch (de-DE), Stromkosten eines Geräts aus Watt, Stunden und Arbeitspreis.

Abgrenzung: /de/dynamischer-stromtarif-rechner.html behandelt Börsenpreis und Uhrzeiten; hier nur ein Link dorthin.

Rechner korrigiert (Input-IDs w, h, p bleiben):
- „pro Monat“ war Tageskosten × 30 (= 360 Tage im Jahr), passte also nicht zum Jahreswert. Jetzt Jahr ÷ 12 (365/12 Tage).
- Stunden pro Tag werden auf höchstens 24 begrenzt.
- Neue Zeilen: kWh pro Tag, Kosten pro Tag. Kein anderer Seitencode nutzt diese Zeile (grep in pkg-Stand), daher kein Patch.
- Standardpreis 38 Cent/kWh bleibt: Destatis 1. Halbjahr 2026 = 37,97 ct/kWh.

Offizielle Quellen, geprüft am 15.12.2026:
- Destatis, Pressemitteilung Nr. 345 vom September 2026 (PD26_345_61243): Haushalte zahlten im 1. Halbjahr 2026
  durchschnittlich 37,97 ct/kWh (−6,4 % ggü. 2. Hj. 2025, −4,9 % ggü. 1. Hj. 2025); unter 1.000 kWh Jahresverbrauch
  57,99 ct/kWh, über 15.000 kWh 30,55 ct/kWh; enthalten sind Grund-/Leistungspreise, Arbeitspreise, Netzentgelte,
  Steuern, Abgaben; niedrigere Netzentgelte durch Bundeszuschuss als Hauptgrund.
- Bundesnetzagentur, Monitoringbericht 2025 (PM 26.11.2025): Haushalte im Frühjahr 2025 durchschnittlich 40,1 ct/kWh;
  rund 22 % der Stromkunden in der Grundversorgung.
- BMWE, „Staatlich veranlasste Bestandteile des Strompreises“: Umsatzsteuer auf Strom 19 %, Stromsteuer 2,05 ct/kWh.
- Bundestag Drucksache 21/2753 (12.11.2025): Steuertarif § 3 StromStG 20,50 Euro/MWh.
- Bundesregierung, „Stromsteuer sinkt – Spritpreisdeckel kommt“ (7.12.2026): Stromsteuer soll ab 1.1.2027 auch für
  private Haushalte von 2,05 auf 0,1 ct/kWh sinken (EU-Mindestsatz), zunächst bis 31.12.2027; Bundestag hat am
  27.11. zugestimmt; Beispiel: bei 37 ct/kWh brutto bis zu 6,2 % weniger Stromkosten.
- UBA, Leerlaufverluste: Leerlaufverluste kosten in Deutschland mehrere Milliarden Euro pro Jahr.
Nicht verwendet: konkrete Wattzahlen einzelner Geräte (keine amtliche Tabelle; im Text als Annahmen gekennzeichnet),
Netzentgelt-/Konzessionsabgabe-Werte 2026 (BMWE-Seite nennt nur alte Jahre), Ökodesign-Watt-Grenzen (UBA-Seite nennt keine
Zahlen; EU-Verordnung nicht geprüft), gesetzes-im-internet § 3 StromStG (Abruf nicht möglich; über BT-Drucksache belegt).
"""
import sys; sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/de/stromkosten-rechner.html'
CHK = '15. Dezember 2026'

calc = r'''function calc(){const w=num('w'),hr=num('h'),h=Math.max(0,Math.min(24,hr)),p=num('p'),k=w/1000*h,d=k*p/100;
 let s=big('Kosten pro Jahr',eur2(d*365),'pro Monat '+eur2(d*365/12)+' · pro Tag '+eur2(d))+kv([['Strom pro Tag (kWh)',k.toLocaleString('de-DE',{maximumFractionDigits:2})],['Strom pro Jahr (kWh)',(k*365).toLocaleString('de-DE',{maximumFractionDigits:0})],['Kosten pro Tag',eur2(d)],['Kosten pro Monat (Jahr ÷ 12)',eur2(d*365/12),'t'],['Kosten pro Jahr (365 Tage)',eur2(d*365),'t']]);
 if(hr>24)s+='<p class="note">Ein Tag hat höchstens 24 Stunden. Gerechnet wurde mit 24.</p>';
 return s}'''


def c(w, h, p):
    d = w / 1000 * h * p / 100
    return d, d * 365, d * 365 / 12, w / 1000 * h * 365


def e(x):
    s = f'{x:,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.')
    return s + ' €'


def n(x, dd=0):
    s = f'{x:,.{dd}f}'.replace(',', 'X').replace('.', ',').replace('X', '.')
    return s


def hh(h):
    return {0.25: '0,25 (15 Min.)', 1 / 6: '0,17 (10 Min.)'}.get(h, n(h, 0) if float(h).is_integer() else n(h, 2))


GER = [('LED-Lampe', 8, 5), ('Fernseher', 100, 4), ('Laptop im Homeoffice', 50, 8), ('Gaming-PC', 300, 3),
       ('WLAN-Router', 10, 24), ('Wasserkocher', 2000, 0.25), ('Föhn', 1800, 1 / 6), ('Geräte im Standby, zusammen', 5, 24),
       ('Heizlüfter', 2000, 3)]
ger_rows = []
for name, w, h in GER:
    d, y, m, k = c(w, h, 38)
    ger_rows.append([name, n(w), hh(h), n(k, 0), e(m), e(y)])

dA = c(150, 5, 38); dS = c(5, 24, 38); dH = c(2000, 3, 38); dK = c(150000 / 8760, 24, 38)
d27 = c(150, 5, 35.68); dSm = c(100, 4, 57.99); d1 = c(1000, 1, 38); dTV = c(100, 4, 38)
ex_rows = [
    ['Standardwerte: 150 W, 5 h, 38 ct', '0,75', n(dA[3], 0), e(dA[2]), e(dA[1])],
    ['Standby 5 W rund um die Uhr', '0,12', n(dS[3], 0), e(dS[2]), e(dS[1])],
    ['Heizlüfter 2.000 W, 3 h täglich', '6', n(dH[3], 0), e(dH[2]), e(dH[1])],
    ['1.000 W eine Stunde am Tag', '1', n(d1[3], 0), e(d1[2]), e(d1[1])],
    ['Fernseher 100 W, 4 h, Kleinverbraucher-Preis 57,99 ct', '0,4', n(dSm[3], 0), e(dSm[2]), e(dSm[1])],
    ['150 W, 5 h, 35,68 ct (38 ct ohne 1,95 ct Steuer + MwSt)', '0,75', n(d27[3], 0), e(d27[2]), e(d27[1])],
]
for r in ex_rows: print(r)

BOX = ('<p class="hl-ans" style="background:#F3F8FF;border:1px solid #D6E6FD;border-radius:12px;padding:12px 14px;margin:0 0 14px;line-height:1.6">'
       'Stromkosten eines Geräts = Watt ÷ 1.000 × Stunden × Preis pro kWh. Ein Gerät mit 150 Watt, das täglich 5 Stunden läuft, '
       f'braucht {n(dA[3])} kWh im Jahr und kostet bei 38 Cent pro kWh rund <b>{e(dA[1])}</b> jährlich. '
       '38 Cent liegt sehr nah am Durchschnitt, den Haushalte laut Statistischem Bundesamt im 1. Halbjahr 2026 zahlten: 37,97 Cent pro kWh.</p>')

price_tab = table(['Was', 'Wert', 'Quelle'], [
    ['Durchschnittspreis Haushalte, 1. Halbjahr 2026', '37,97 ct/kWh', 'Destatis'],
    ['Haushalte mit weniger als 1.000 kWh im Jahr', '57,99 ct/kWh', 'Destatis'],
    ['Haushalte mit mehr als 15.000 kWh im Jahr', '30,55 ct/kWh', 'Destatis'],
    ['Durchschnitt im Frühjahr 2025', '40,1 ct/kWh', 'Bundesnetzagentur, Monitoringbericht 2025'],
    ['Stromsteuer 2026', '2,05 ct/kWh (20,50 € je MWh)', 'BMWE, Bundestag'],
    ['Stromsteuer ab 1. Januar 2027 (geplant bis Ende 2027)', '0,1 ct/kWh', 'Bundesregierung'],
    ['Umsatzsteuer auf Strom', '19 %', 'BMWE'],
])

FAQ = [
    ('Wie berechne ich die Stromkosten eines Geräts?',
     f'Watt durch 1.000 teilen, mal Betriebsstunden, mal Preis pro kWh. 150 Watt × 5 Stunden sind 0,75 kWh am Tag. Bei 38 Cent kostet das 0,285 € am Tag, {e(dA[2])} im Monat und {e(dA[1])} im Jahr.'),
    ('Was kostet eine Kilowattstunde Strom 2026?',
     'Im Durchschnitt zahlten Haushalte im 1. Halbjahr 2026 laut Destatis 37,97 Cent pro kWh, alle Bestandteile eingerechnet. Ihr eigener Arbeitspreis steht auf Ihrer Rechnung oder im Vertrag und kann deutlich davon abweichen.'),
    ('Was kostet 1 Watt im Jahr?',
     'Ein Watt, das ununterbrochen läuft, sind 8,76 kWh im Jahr (1 W × 8.760 Stunden). Bei 38 Cent macht das etwa 3,33 € pro Jahr. Ein Gerät, das dauerhaft 10 Watt zieht, kostet also gut 33 € im Jahr.'),
    ('Was kostet Standby wirklich?',
     f'Hängt an der Leistung. 5 Watt Standby rund um die Uhr sind {n(dS[3])} kWh und bei 38 Cent {e(dS[1])} im Jahr. Mehrere alte Geräte mit Netzteil, Konsole im Ruhemodus, Receiver und Soundbar kommen leicht auf mehr. Eine schaltbare Steckdosenleiste beendet das für wenige Euro.'),
    ('Was kostet ein Heizlüfter am Tag?',
     f'Ein Heizlüfter mit 2.000 Watt braucht in 3 Stunden 6 kWh. Das sind bei 38 Cent 2,28 € am Tag und {e(dH[2])} im Monat. Als Dauerheizung ist das teuer; für kurze Zeit im Bad ist es vertretbar.'),
    ('Wie viel spare ich, wenn die Stromsteuer 2027 sinkt?',
     'Die Bundesregierung plant, die Stromsteuer ab 1. Januar 2027 von 2,05 auf 0,1 Cent pro kWh zu senken. Das sind 1,95 Cent netto, mit 19 % Umsatzsteuer rund 2,32 Cent pro kWh. Bei 2.500 kWh im Jahr wären das etwa 58 €, wenn Ihr Anbieter die Senkung voll weitergibt.'),
    ('Warum ist meine Stromrechnung höher als der Rechner zeigt?',
     'Der Rechner zählt nur den Arbeitspreis für ein Gerät. Auf der Rechnung kommen der Grundpreis und alle anderen Geräte dazu. Außerdem ziehen viele Geräte nicht ständig ihre volle Nennleistung, andere dafür im Standby weiter Strom.'),
    ('Rechnet der Rechner den Monat mit 30 Tagen?',
     'Nein, nicht mehr. Der Monatswert ist jetzt der Jahreswert geteilt durch 12, also rund 30,4 Tage. So passen Monat und Jahr zusammen. Früher stand dort Tageskosten mal 30, was zwölfmal genommen nur 360 Tage ergab.'),
    ('Wie finde ich heraus, wie viel Watt mein Gerät hat?',
     'Auf dem Typenschild oder dem Netzteil steht die maximale Leistung. Genauer ist ein Strommessgerät für die Steckdose, das den tatsächlichen Verbrauch anzeigt. Bei Kühlschrank, Waschmaschine und Trockner ist das EU-Energielabel mit kWh pro Jahr oder pro 100 Zyklen die bessere Grundlage.'),
    ('Lohnt sich ein neuer Kühlschrank?',
     f'Rechnen Sie mit dem Label. 150 kWh im Jahr kosten bei 38 Cent 57 €. Braucht der alte Kühlschrank laut Messgerät 350 kWh, sind es 133 €. Die Differenz von 76 € pro Jahr stellen Sie dem Kaufpreis gegenüber.'),
]

SRC = (f'<p class="note">Quellen (geprüft am {CHK}): '
       '<a href="https://www.destatis.de/DE/Presse/Pressemitteilungen/2026/09/PD26_345_61243.html" rel="nofollow">Statistisches Bundesamt – Strom- und Gaspreise für Haushalte im 1. Halbjahr 2026</a>; '
       '<a href="https://www.bundesnetzagentur.de/SharedDocs/Pressemitteilungen/DE/2025/20251126_Monitoringbericht.html" rel="nofollow">Bundesnetzagentur – Monitoringbericht 2025</a>; '
       '<a href="https://www.bundeswirtschaftsministerium.de/Redaktion/DE/Artikel/Energie/strompreise-bestandteile-staatlich.html" rel="nofollow">BMWE – Staatlich veranlasste Bestandteile des Strompreises</a>; '
       '<a href="https://dserver.bundestag.de/btd/21/027/2102753.pdf" rel="nofollow">Deutscher Bundestag – Drucksache 21/2753 (Stromsteuertarif § 3 StromStG)</a>; '
       '<a href="https://www.bundesregierung.de/breg-de/aktuelles/stromsteuer-spritpreisdeckel-2461514" rel="nofollow">Bundesregierung – Stromsteuer sinkt (7. Dezember 2026)</a>; '
       '<a href="https://www.umweltbundesamt.de/themen/klima-energie/energiesparen/leerlaufverluste" rel="nofollow">Umweltbundesamt – Leerlaufverluste</a>. '
       'Alle Beispiele sind mit der Formel dieses Rechners berechnet. Die Wattzahlen der Geräte sind typische Annahmen, keine amtlichen Werte.</p>')

ART = BOX + f'''<h2 id="so">So rechnet der Rechner</h2>
<p>Nehmen wir die Startwerte: ein Gerät mit 150 Watt, das 5 Stunden am Tag läuft. 150 Watt sind 0,15 Kilowatt. Mal 5 Stunden ergibt 0,75 Kilowattstunden (kWh) pro Tag. Bei 38 Cent pro kWh sind das 28,5 Cent am Tag. Mal 365 Tage: <b>{e(dA[1])}</b> im Jahr, geteilt durch 12 sind das {e(dA[2])} im Monat.</p>
<p>Die Formel dahinter ist kurz: <b>Kosten = Watt ÷ 1.000 × Stunden × Preis pro kWh</b>. Mehr steckt nicht drin. Der Rechner zeigt zusätzlich den Verbrauch pro Tag und pro Jahr, damit Sie die Zahl mit Ihrer Stromrechnung oder dem Energielabel vergleichen können.</p>
<p>Watt und Kilowattstunde werden oft verwechselt. Watt sagt, wie stark ein Gerät gerade Strom zieht, so wie die Geschwindigkeit beim Auto. Die Kilowattstunde ist die Menge, die über eine Zeit zusammenkommt, so wie die gefahrenen Kilometer. Bezahlt wird die Menge. Ein Wasserkocher mit 2.000 Watt ist stark, läuft aber nur ein paar Minuten. Ein Router mit 10 Watt ist schwach, läuft aber Tag und Nacht. Am Ende kostet der Router im Jahr immerhin halb so viel wie der Wasserkocher.</p>

<h2 id="geraete">Was typische Geräte kosten</h2>
<p>Die Wattzahlen in dieser Tabelle sind Annahmen, wie man sie oft auf Typenschildern findet. Ihr Gerät kann mehr oder weniger brauchen. Gerechnet ist überall mit 38 Cent pro kWh.</p>
{table(['Gerät', 'Watt', 'Stunden pro Tag', 'kWh pro Jahr', 'pro Monat', 'pro Jahr'], ger_rows)}
<p>Zwei Zeilen fallen auf. Der Heizlüfter ist mit Abstand das teuerste Gerät, obwohl er nur drei Stunden läuft. Und die 5 Watt Standby, die man nie bemerkt, kosten im Jahr genauso viel wie drei LED-Lampen, die jeden Abend fünf Stunden brennen.</p>
<p>Kühlschrank, Gefrierschrank, Waschmaschine und Trockner passen nicht gut in die Formel mit Watt × Stunden. Der Kompressor im Kühlschrank springt an und aus, die Waschmaschine heizt am Anfang stark und dreht danach mit wenig Leistung. Für solche Geräte nehmen Sie lieber den Jahresverbrauch vom EU-Energielabel. Steht dort 150 kWh pro Jahr, geben Sie im Rechner 17,12 Watt und 24 Stunden ein (150.000 Wh ÷ 8.760 Stunden). Ergebnis: {e(dK[1])} im Jahr. Einfacher geht es mit dem Kopf: 150 × 0,38 = 57.</p>

<h2 id="beispiele">Rechenbeispiele</h2>
<p>Alle Werte stammen aus der Formel dieses Rechners. Der Monat ist ein Zwölftel des Jahres.</p>
<div id="ex-table">{table(['Fall', 'kWh pro Tag', 'kWh pro Jahr', 'pro Monat', 'pro Jahr'], ex_rows)}</div>
<p>Die Zeile mit 57,99 Cent zeigt etwas, das viele Singles überrascht. Wer sehr wenig Strom verbraucht, zahlt pro Kilowattstunde oft mehr, weil der feste Grundpreis auf wenige kWh verteilt wird. Destatis hat für Haushalte unter 1.000 kWh im Jahr im 1. Halbjahr 2026 genau diesen Durchschnitt ermittelt. Derselbe Fernseher kostet dann {e(dSm[1])} statt {e(dTV[1])} im Jahr.</p>
<p>Die letzte Zeile ist eine Rechnung für 2027. Sinkt die Stromsteuer wie geplant um 1,95 Cent, fallen mit Umsatzsteuer rund 2,32 Cent pro kWh weg. Aus 38 werden 35,68 Cent. Für das 150-Watt-Gerät sind das {e(dA[1] - d27[1])} weniger im Jahr. Ob Ihr Anbieter den Betrag voll weitergibt, sehen Sie erst an der nächsten Preismitteilung.</p>

<h2 id="preis">Welcher Strompreis ist der richtige?</h2>
<p>Im Rechner steht vorne 38 Cent. Das ist nah am Bundesdurchschnitt. Für eine genaue Zahl brauchen Sie Ihren eigenen <b>Arbeitspreis</b>. So heißt der Preis pro Kilowattstunde auf der Rechnung, meist in Cent pro kWh und brutto, also mit Umsatzsteuer. Daneben steht der <b>Grundpreis</b>, ein fester Betrag pro Monat oder Jahr. Der Grundpreis fällt an, egal wie viel Sie verbrauchen. Er gehört deshalb nicht in die Rechnung für ein einzelnes Gerät.</p>
<p>Wo steht der Arbeitspreis? Auf der Jahresabrechnung, in der Vertragsbestätigung und im Kundenportal Ihres Anbieters. Achten Sie auf brutto und netto. Steht dort zum Beispiel 31,93 Cent netto, sind das mit 19 % Umsatzsteuer 38 Cent brutto. Im Rechner gehört der Bruttopreis ins Feld.</p>
{price_tab}
<p>In den Durchschnittspreisen von Destatis stecken alle Teile: Grund- und Arbeitspreise, Netzentgelte, Steuern und Abgaben. Als Hauptgrund für den Rückgang im 1. Halbjahr 2026 nennt das Amt niedrigere Netzentgelte, weil der Bund den Netzbetreibern Zuschüsse zahlt. Rund 22 % der Stromkunden waren laut Bundesnetzagentur 2025 noch in der Grundversorgung, dem Standardtarif des örtlichen Versorgers. Dieser Tarif ist oft teurer als ein Sondervertrag. Ein Blick in die eigene Rechnung lohnt sich also doppelt.</p>
<p>Haben Sie einen dynamischen Tarif, schwankt der Preis jede Stunde. Dann hängen die Kosten davon ab, wann das Gerät läuft. Dafür gibt es den <a href="/de/dynamischer-stromtarif-rechner.html">Rechner für dynamische Stromtarife</a>.</p>

<h2 id="standby">Standby: das Gerät, das man vergisst</h2>
<p>Laut Umweltbundesamt kosten Leerlaufverluste in Deutschland mehrere Milliarden Euro im Jahr. Einzeln sieht das harmlos aus. Ein Watt Dauerverbrauch sind 8,76 kWh im Jahr, bei 38 Cent rund 3,33 €. Aber in vielen Wohnungen hängen Fernseher, Receiver, Soundbar, Spielkonsole, Drucker, Kaffeemaschine und ein paar Ladegeräte gleichzeitig am Netz.</p>
<p>So finden Sie es heraus: Ein Strommessgerät zwischen Steckdose und Gerät kostet wenig und zeigt den Verbrauch im ausgeschalteten Zustand. Messen Sie die ganze Fernsehecke über die Steckdosenleiste. Zeigt das Gerät 12 Watt, tippen Sie 12 und 24 Stunden in den Rechner. Das ergibt rund 40 € im Jahr. Eine Leiste mit Schalter macht daraus fast null. Vorsicht nur bei Geräten, die nachts Updates ziehen oder eine Uhrzeit speichern müssen, etwa Router oder manche Receiver.</p>

<h2 id="anders">Wenn die Rechnung nicht aufgeht</h2>
<p>Die Nennleistung auf dem Typenschild ist meist der Höchstwert. Ein Fernseher mit 150 Watt auf dem Etikett braucht bei normaler Helligkeit oft weniger. Ein Laptop-Netzteil mit 90 Watt liefert die volle Leistung nur beim Laden unter Last. Wer mit dem Typenschild rechnet, liegt deshalb eher zu hoch. Ein Messgerät gibt die ehrlichere Zahl.</p>
<p>Umgekehrt gibt es Geräte, die mehr kosten, als man denkt. Ein Heizlüfter läuft auf voller Stufe wirklich mit seinen 2.000 Watt. Ein Elektro-Warmwasserbereiter, eine Aquarienheizung oder eine alte Umwälzpumpe im Keller läuft viele Stunden, ohne dass jemand daran denkt. Wenn Ihre Jahresrechnung deutlich über der Summe Ihrer Geräte liegt, suchen Sie zuerst nach solchen Dauerläufern.</p>
<p>Noch ein Punkt für Mieter: Strom im Treppenhaus oder für die Heizungspumpe im Mehrfamilienhaus bezahlen Sie oft über die Nebenkosten, nicht über Ihren eigenen Zähler. Das taucht dann in keiner dieser Rechnungen auf.</p>

<h2 id="sparen">Wo sich Sparen wirklich lohnt</h2>
<p>Ehrlich gesagt bringt das Ausschalten einer einzelnen LED-Lampe fast nichts: {e(c(8, 1, 38)[1])} im Jahr für eine Stunde weniger am Tag. Viel mehr bewegen Geräte mit hoher Leistung oder langer Laufzeit. Faustregel: 1.000 Watt eine Stunde am Tag kosten bei 38 Cent {e(d1[1])} im Jahr. Was 100 Watt hat und den ganzen Tag läuft, liegt bei 2,4 kWh am Tag und damit noch darüber.</p>
<p>Gute Kandidaten sind Heizlüfter, alte Kühl- und Gefriergeräte, Wäschetrockner, ein Gaming-PC, der stundenlang im Menü steht, und eben der Standby. Beim Neukauf lohnt der Blick auf das Energielabel: Die Differenz der kWh pro Jahr mal Ihrem Arbeitspreis ist die Ersparnis, die Sie dem Aufpreis gegenüberstellen können.</p>
<h2 id="faq" style="margin-top:22px">Häufige Fragen zu Stromkosten</h2>''' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + SRC

TITLE = 'Stromkosten-Rechner 2026 – Kosten pro Gerät aus Watt und Stunden'
DESC = ('Stromkosten pro Tag, Monat und Jahr aus Watt, Stunden und Arbeitspreis. Mit Gerätetabelle, Standby-Kosten, '
        'Durchschnittspreis 37,97 ct/kWh (Destatis) und Stromsteuer 2027.')

if __name__ == '__main__':
    print(len(TITLE), len(DESC))
    out = build(P, TITLE, DESC, ART, FAQ, calc=calc)
    add_top(out, [('Von', 'Hong Life Rechner'), ('Geprüft', CHK), ('Quellen', 'Destatis, Bundesnetzagentur, BMWE, Bundesregierung, UBA')],
            [('form', 'Rechner'), ('so', 'So wird gerechnet'), ('geraete', 'Kosten typischer Geräte'), ('beispiele', 'Rechenbeispiele'),
             ('preis', 'Welcher Strompreis?'), ('standby', 'Standby'), ('anders', 'Wenn es nicht aufgeht'), ('sparen', 'Wo Sparen lohnt'),
             ('faq', 'Häufige Fragen')],
            'Auf dieser Seite', views=('#ex-table', 'de'))
    print(out)
