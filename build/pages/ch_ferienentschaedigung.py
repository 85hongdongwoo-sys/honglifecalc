"""/ch/stundenlohn-ferienentschaedigung-rechner.html (2026-12-18) — Deutsch (Schweiz, «ss», CHF mit ’).

Rechnerformel (Original): Zuschlag z = Ferienwochen ÷ (52 − Ferienwochen); Stundenlohn inkl. Ferien = h × (1 + z);
Monatslohn = Stundenlohn inkl. Ferien × Stunden. 4/5/6 Wochen → 8,33 / 10,64 / 13,04 % (auf 2 Stellen gerundet). Formel korrekt.
Rechner erweitert (Input-IDs h, w, s bleiben):
  - neu #f Feiertagszuschlag in % (Voreinstellung 0, nur wenn Vertrag/GAV/NAV ihn vorsieht) – auf den Grundlohn.
  - neu #m 13. Monatslohn (0/1, Voreinstellung nein) = 1/12 von (Grundlohn + Ferien + Feiertage), wie im Beispiel des
    Personalamts Kanton Bern.
  - Ausgabe zusätzlich: Ferienstunden, die den bezahlten Stunden entsprechen (Stunden × z).
  Voreinstellung 30 / 4 Wochen / 120 h → CHF 32.50, Monat CHF 3’900.00 (Playwright #out identisch).
Kein Fehler im Original; kein Patch-Skript.

Geprüft am 18.12.2026:
- ch.ch «Ferien und Feiertage»: mindestens 4 Wochen unabhängig vom Pensum, bis 20 Jahre 5 Wochen; 1. August einziger
  eidgenössischer Feiertag; Feiertag in den Ferien zählt nicht als Ferientag; Feiertag am freien Tag kein Anspruch.
- SECO FAQ Ferien: 5 Wochen bis 20, sonst 4 (Art. 329a OR); GAV/Verträge oft mehr ab 50; 2 Wochen zusammenhängend
  (Art. 329c); Abgeltung in Geld grundsätzlich verboten; bei unregelmässiger Teilzeit Zuschlag nur, wenn im Vertrag und
  auf jeder Lohnabrechnung als Prozentsatz oder Frankenbetrag ausgewiesen; «Ferien im Stundenlohn inbegriffen» genügt
  nicht, sonst droht doppelte Zahlung; regelmässige Zulagen und variabler Lohn (Durchschnitt 12 Monate) zählen zum Ferienlohn.
- AWA Basel-Stadt «Ferien» + Merkblatt Ferien (Stand 1.1.2024): 8,33 / 10,64 / 13,04 %; Ausnahme nur bei sehr kurzer oder
  sehr unregelmässiger Arbeitszeit, separat in Vertrag und Lohnabrechnung; Teilzeit-Beispiel 40 % → 8 Tage / 64 h;
  Ende Arbeitsverhältnis auszahlen inkl. Anteil 13. Monatslohn; Kürzungsregeln Art. 329b (21,75 Arbeitstage = 1 Monat,
  1/12 pro Monat; 1,67 / 2,08 / 2,5 Tage); Verjährung 5 Jahre.
- SECO FAQ Freizeit und Feiertage: 1. August einziger eidg. Feiertag; Kantone max. 8 weitere den Sonntagen gleich (Art. 20a
  ArG); Monatslohn ohne Abzug; im Stundenlohn muss nur der 1. August von Gesetzes wegen bezahlt werden, übrige nur wenn
  EAV oder GAV es ausdrücklich vorsieht.
- Bundesgericht Medienmitteilung 2.3.2023 zu 4A_357/2022 (Urteil 30.1.2023): bei Vollzeit trotz schwankendem Monatslohn
  keine Abgeltung im laufenden Lohn; Berechnung mit heutiger Software zumutbar.
- SECO FAQ Verhinderung: Lohnfortzahlung bei Krankheit nach > 3 Monaten, 1. Dienstjahr mind. 3 Wochen, ab 1. Tag 100 %;
  Krankentaggeld meist 80 % während 720/730 Tagen; bei unregelmässigem Lohn repräsentative Periode bis 1 Jahr.
- SECO Anleitung Lohnabrechnung (Hausangestellte): Lohn in der Regel Ende Monat, auch nach jedem Einsatz möglich.
- Kanton Bern, Finanzdirektion/Personalamt «Beispiel Berechnung Stundenlohn» (Stand 1.1.2024): Ferien 12,07 % (bis 20,
  28 Tage), 10,64 % (21–44, 25 Tage), 12,07 % (45–54), 14,54 % (ab 55, 33 Tage); Feiertage 3,29 % nur Jahresaushilfen;
  13. Monatsgehalt 1/12 = 8,333 % vom Zwischentotal; Beispiel 20.28 → 25.04.
- Kanton Freiburg SPO/POA «Stundenlöhne 2027»: Ferienzuschlag 10,64 % bis 49, 13,04 % ab 58; 13. Lohn 8,33 %.
- SVA Zürich Info Stundenlohnabrechnung (V 02.2025): 8,33 % / 10,63 % / 13,04 %; Feiertagszuschlag 3,59 % für
  Hausangestellte im Kanton Zürich mit 9 bezahlten Feiertagen.
Weggelassen (nicht amtlich geprüft oder nicht nötig): kantonale Mindestlöhne, NAV-Hauswirtschaft-Mindestlöhne,
Branchen-GAV-Sätze, Gerichtsskalen (Berner/Zürcher/Basler) mit Wochenzahlen, BGE-Erwägungsnummern (Volltext nicht abrufbar;
Fedlex-Volltext war technisch nicht abrufbar, Gesetzesinhalt über SECO/ch.ch/AWA BS bestätigt).
"""
import sys
sys.path.insert(0, '/home/claude/honglifecalc/build')
from decimal import Decimal, ROUND_HALF_UP
from enrich_lib import build, table, add_top

P = '/ch/stundenlohn-ferienentschaedigung-rechner.html'
CHK = '18. Dezember 2026'


def fe(h=30, w=4, s=120, f=0, m=0):
    z = w / (52 - w)
    v = h * z
    ft = h * f / 100
    sub = h + v + ft
    t13 = sub / 12 if m else 0
    t = sub + t13
    return dict(z=z, v=v, ft=ft, sub=sub, t13=t13, t=t, mon=t * s, vmon=v * s, fh=s * z)


def q(x, d=2): return Decimal(repr(x)).quantize(Decimal('1') if d == 0 else Decimal('0.' + '0' * (d - 1) + '1'), ROUND_HALF_UP)
def chf(x, d=2): return 'CHF ' + f'{q(x, d):,.{d}f}'.replace(',', '’')
def pct(z, d=2): return f'{q(z * 100, d)}'.replace('.', ',') + ' %'
def hrs(x): return f'{q(x, 1)}'.replace('.', ',')


D = fe()
WEEKS = [4, 5, 6]
T_PCT = table(['Ferien pro Jahr', 'Rechnung', 'Ferienzuschlag', 'Auf CHF 1 Stundenlohn', 'Ferienstunden pro 100 Arbeitsstunden'],
              [[f'{w} Wochen', f'{w} ÷ {52 - w}', pct(w / (52 - w)), chf(w / (52 - w), 4).replace('CHF ', 'CHF '), hrs(100 * w / (52 - w))] for w in WEEKS])
HOURLY = [22, 25, 28, 30, 35, 40]
T_TAB = table(['Grundstundenlohn', '4 Wochen (8,33 %)', '5 Wochen (10,64 %)', '6 Wochen (13,04 %)'],
              [[chf(h)] + [f'{chf(fe(h, w)["t"])} (+{fe(h, w)["v"]:.2f})'.replace('+', '+ ') for w in WEEKS] for h in HOURLY])

# Monatslohn → Stundenlohn (Umrechnung): 52 Wochen × Wochenstunden ÷ 12
MON = [4000, 5000, 6000]
def hmon(mo, wh): return mo * 12 / (52 * wh)
def hwork(mo, wh, w=4): return mo * 12 / ((52 - w) * wh)
T_MON = table(['Monatslohn brutto', 'Stundenlohn bei 40 h/Woche', 'Stundenlohn bei 42 h/Woche', 'Gleichwertig im Stundenlohn inkl. 4 Wochen Ferien (42 h)'],
              [[chf(mo, 0), chf(hmon(mo, 40)), chf(hmon(mo, 42)), chf(hwork(mo, 42))] for mo in MON])

E1 = fe(25, 4, 80)
E2 = fe(30, 5, 60)
E3 = fe(35, 6, 140)
E4 = fe(28, 4, 100, 3.59, 1)
EBE = fe(20.28, 5, 182, 3.29, 1)
E_stud = fe(24, 5, 40)

form = '''<form class="card" id="form" onsubmit="return false"><h2>Ihre Angaben</h2><label class="f"><span>Grundstundenlohn (CHF)</span><input id="h" inputmode="decimal" value="30"><small>Lohn pro Stunde ohne Ferien, Feiertage und 13. Monatslohn.</small></label><label class="f"><span>Ferienanspruch pro Jahr</span><select id="w"><option value="4" selected>4 Wochen (gesetzliches Minimum)</option><option value="5">5 Wochen (z. B. bis 20 Jahre)</option><option value="6">6 Wochen</option></select></label><label class="f"><span>Arbeitsstunden pro Monat</span><input id="s" inputmode="decimal" value="120"></label><label class="f"><span>Feiertagszuschlag (%)</span><input id="f" inputmode="decimal" value="0"><small>Nur wenn Vertrag, GAV oder NAV bezahlte Feiertage vorsehen. Sonst 0.</small></label><label class="f"><span>13. Monatslohn</span><select id="m"><option value="0" selected>Nein</option><option value="1">Ja, anteilig (1/12)</option></select></label></form>'''

calc = '''function calc(){const h=num('h'),w=+$('w').value,z=w/(52-w),s=num('s'),f=$('f')?num('f')/100:0,m=$('m')?+$('m').value:0,v=h*z,ft=h*f,sub=h+v+ft,t13=m?sub/12:0,t=sub+t13;
 const r=[['Grundstundenlohn',mf(h,2)],['Ferienzuschlag pro Stunde ('+pc(z,2)+')',mf(v,2)]];
 if(f>0)r.push(['Feiertagszuschlag pro Stunde ('+pc(f,2)+')',mf(ft,2)]);
 if(m)r.push(['13. Monatslohn pro Stunde (1/12)',mf(t13,2)]);
 r.push(['Bruttolohn pro Monat',mf(t*s,2)],['Davon Ferienentschädigung',mf(v*s,2)],['Entspricht Ferienstunden pro Monat',new Intl.NumberFormat(LOC,{maximumFractionDigits:1}).format(s*z)+' h']);
 return big('Stundenlohn inkl. Ferien',mf(t,2),'Ferienzuschlag '+pc(z,2)+(f>0?' · Feiertage '+pc(f,2):'')+(m?' · inkl. 13. Monatslohn':''))+kv(r)}
'''

ART = f'''<h2 id="prozent">Wie viel Prozent Ferienentschädigung gibt es?</h2>
<p>Bei 4 Wochen Ferien beträgt die Ferienentschädigung im Stundenlohn <b>8,33 %</b>, bei 5 Wochen 10,64 % und bei 6 Wochen 13,04 %. Diese Sätze nennen die kantonalen Arbeitsämter auch 2026. Bei CHF 30 Grundlohn sind das CHF 2.50 pro Stunde, Sie bekommen also CHF 32.50.</p>
<p>Ferienentschädigung heisst der Teil des Lohns, der Ihre Ferien bezahlt. Wer im Monatslohn arbeitet, merkt davon nichts: Der Lohn läuft in den Ferien einfach weiter. Wer im Stundenlohn arbeitet und unregelmässig eingesetzt wird, bekommt diesen Teil oft als Zuschlag auf jede gearbeitete Stunde. Dann gibt es während der Ferien selbst keinen Lohn mehr, weil er schon vorher bezahlt wurde.</p>
<div id="ferien-tabelle">{T_PCT}</div>
<p class="note">Zuschlag = Ferienwochen ÷ (52 − Ferienwochen), auf zwei Stellen gerundet. Einige Formulare schneiden die dritte Stelle ab und schreiben bei 5 Wochen 10,63 % statt 10,64 %.</p>

<h2 id="formel">Wie wird die Ferienentschädigung berechnet?</h2>
<p>Ein Jahr hat 52 Wochen. Bei 4 Wochen Ferien arbeiten Sie 48 Wochen. Der Lohn für die 4 freien Wochen muss also in diesen 48 Wochen verdient werden: 4 ÷ 48 = 0,0833, also 8,33 %. Darum steht im Nenner nicht 52, sondern 52 minus Ferienwochen. Wer einfach 4 ÷ 52 rechnet, kommt auf 7,69 % und erhält zu wenig.</p>
<p>Mit Tagen geht es genauso. Bei einer 5-Tage-Woche hat das Jahr 260 Arbeitstage. 20 Ferientage geteilt durch 240 Arbeitstage ergeben wieder 8,33 %. Das Personalamt des Kantons Bern rechnet für sein Personal mit Tagen: 25 Ferientage ergeben 10,64 %, 28 Tage 12,07 % und 33 Tage 14,54 %. Rechnen Sie 33 ÷ (260 − 33) nach, kommen Sie auf genau diese Zahl.</p>
<p>Der Rechner oben macht drei Schritte: Grundstundenlohn mal Zuschlag, dazu der Grundlohn, dann mal Stunden pro Monat. Wenn Ihr Vertrag einen Feiertagszuschlag oder einen 13. Monatslohn vorsieht, tragen Sie diese zusätzlich ein. Der 13. Monatslohn wird zuletzt berechnet, als ein Zwölftel von Grundlohn plus Ferien plus Feiertagen. So zeigt es auch das Berner Beispiel.</p>

<h2 id="tabelle">Tabelle: Stundenlohn mit Ferienentschädigung</h2>
<div id="stundenlohn-tabelle">{T_TAB}</div>
<p class="note">Stundenlohn inklusive Ferienzuschlag, in Klammern der Zuschlag pro Stunde. Berechnet mit der Formel dieses Rechners.</p>
<p>Lesebeispiel: Bei CHF 25 Grundlohn und 5 Wochen Ferien stehen auf der Lohnabrechnung CHF 25.00 Grundlohn und CHF {fe(25, 5)["v"]:.2f} Ferienentschädigung, zusammen {chf(fe(25, 5)["t"])}. Lohnprogramme runden je nach Firma auf 5 Rappen. Kleine Abweichungen von einem Rappen sind darum normal.</p>

<h2 id="beispiele">Fünf Beispiele aus dem Alltag</h2>
<h3>Aushilfe im Detailhandel, 4 Wochen</h3>
<p>Eine Aushilfe arbeitet auf Abruf im Laden, im Schnitt 80 Stunden im Monat, für CHF 25 pro Stunde. Ihr Zuschlag ist {chf(E1["v"])} pro Stunde. Im Monat sind das {chf(E1["mon"])} brutto, davon {chf(E1["vmon"])} Ferienentschädigung. Die 80 Stunden entsprechen {hrs(E1["fh"])} Ferienstunden. Diese Zeit darf sie freinehmen, bekommt dafür aber keinen Lohn mehr, weil sie ihn schon erhalten hat.</p>
<h3>Schüler im Nebenjob, 5 Wochen</h3>
<p>Wer noch nicht 20 ist, hat mindestens 5 Wochen Ferien. Ein 18-jähriger Schüler mit CHF 24 Stundenlohn und 40 Stunden im Monat bekommt {chf(E_stud["v"])} Zuschlag pro Stunde, zusammen {chf(E_stud["t"])}. Im Monat sind das {chf(E_stud["mon"])}. Wichtig: Im Jahr, in dem er 20 wird, gelten bis zum Geburtstag noch 5 Wochen, danach 4. Das Jahr wird anteilig gerechnet.</p>
<h3>Reinigungskraft mit 6 Wochen</h3>
<p>Eine Reinigungskraft hat vertraglich 6 Wochen Ferien, arbeitet 140 Stunden im Monat und verdient CHF 35 Grundlohn. Mit 13,04 % Zuschlag sind das {chf(E3["t"])} pro Stunde und {chf(E3["mon"])} im Monat. Die Ferienentschädigung allein macht {chf(E3["vmon"])} aus.</p>
<h3>Haushaltshilfe in Zürich mit Feiertagen und 13. Monatslohn</h3>
<p>Für Hausangestellte im Kanton Zürich mit 9 bezahlten Feiertagen nennt die SVA Zürich einen Feiertagszuschlag von 3,59 %. Nehmen wir CHF 28 Grundlohn, 4 Wochen Ferien, 100 Stunden im Monat und einen vereinbarten 13. Monatslohn. Dann ergibt sich: Ferien {chf(E4["v"])}, Feiertage {chf(E4["ft"])}, 13. Monatslohn {chf(E4["t13"])}, zusammen <b>{chf(E4["t"])}</b> pro Stunde und {chf(E4["mon"])} im Monat. Im Rechner: Feiertagszuschlag 3.59 eintragen und beim 13. Monatslohn «Ja» wählen.</p>
<h3>Das Berner Beispiel nachgerechnet</h3>
<p>Das Personalamt des Kantons Bern zeigt einen Stundenlohn mit CHF 20.28 Grundlohn, 10,64 % Ferien, 3,29 % Feiertagen und 8,33 % 13. Monatsgehalt. Es kommt auf CHF 25.04. Unser Rechner ergibt {chf(EBE["t"])}. Der Unterschied von einem Rappen entsteht, weil Bern jeden Teil einzeln auf Rappen rundet und dann zusammenzählt. Beides ist korrekt.</p>

<h2 id="monatslohn">Stundenlohn in Monatslohn umrechnen – und umgekehrt</h2>
<p>Aus dem Stundenlohn wird ein Monatslohn, indem man mit den Stunden pro Monat multipliziert. Bei 42 Stunden pro Woche sind das im Schnitt 52 × 42 ÷ 12 = 182 Stunden. Bei 40 Stunden sind es 173,3. Umgekehrt teilt man den Monatslohn durch diese Zahl.</p>
<div id="monatslohn-tabelle">{T_MON}</div>
<p class="note">Stundenlohn = Monatslohn × 12 ÷ (52 × Wochenstunden). Letzte Spalte: Monatslohn × 12 ÷ (48 Arbeitswochen × 42 h), also inklusive 8,33 % Ferienzuschlag.</p>
<p>Die letzte Spalte ist der faire Vergleich. Wer CHF 5’000 im Monat verdient, wird auch in den Ferien bezahlt. Ein Stundenlohnjob ist darum erst gleichwertig, wenn er inklusive Ferienzuschlag etwa {chf(hwork(5000, 42))} zahlt, nicht schon bei {chf(hmon(5000, 42))}. Kommt beim Monatslohn noch ein 13. Monatslohn dazu, liegt die Messlatte nochmals einen Zwölftel höher. Ein Stundenlohn ohne 13. Monatslohn und ohne bezahlte Feiertage ist also schnell schlechter, als er auf den ersten Blick aussieht.</p>

<h2 id="erlaubt">Wann darf die Ferienentschädigung im Stundenlohn enthalten sein?</h2>
<p>Die Grundregel steht im Obligationenrecht (OR): Ferien sind zum Erholen da und dürfen während des Arbeitsverhältnisses nicht durch Geld ersetzt werden (Art. 329d Abs. 2 OR). Den Lohn für die Ferien zahlt der Arbeitgeber dann, wenn Sie in den Ferien sind.</p>
<p>Eine Ausnahme gibt es bei sehr kurzer oder sehr unregelmässiger Arbeitszeit, etwa bei Arbeit auf Abruf oder bei Aushilfen. Dann darf der Zuschlag laufend mit dem Lohn bezahlt werden. Das SECO und das Amt für Wirtschaft und Arbeit Basel-Stadt nennen dafür zwei Bedingungen:</p>
<ul>
<li>Der Zuschlag steht im Arbeitsvertrag.</li>
<li>Er erscheint auf jeder Lohnabrechnung als eigene Zeile, in Prozent oder in Franken.</li>
</ul>
<p>Ein Satz wie «Ferien sind im Stundenlohn inbegriffen» genügt nicht. Fehlt die separate Angabe, riskiert der Arbeitgeber, die Ferien ein zweites Mal zahlen zu müssen. Das Bundesgericht hat im Urteil 4A_357/2022 vom 30. Januar 2023 die Ausnahme zusätzlich eingeengt: Bei einer Vollzeitstelle mit schwankendem Monatslohn ist die laufende Abgeltung nicht mehr zulässig, weil Lohnprogramme den Ferienlohn heute ohne Weiteres berechnen können. Der Arbeitgeber musste in jenem Fall CHF 17’340 nachzahlen.</p>
<p>Meine Meinung: Wer regelmässig gleich viele Stunden arbeitet, sollte im Vertrag auf normale bezahlte Ferien bestehen. Der Zuschlag ist für Aushilfen gedacht, nicht als Sparmodell.</p>

<h2 id="feiertage">Feiertage: Nur der 1. August ist sicher bezahlt</h2>
<p>Der 1. August ist der einzige eidgenössische Feiertag. Laut SECO muss er als einziger Feiertag auch im Stundenlohn von Gesetzes wegen bezahlt werden. Die Kantone dürfen höchstens acht weitere Feiertage den Sonntagen gleichstellen (Art. 20a Arbeitsgesetz). Diese anderen Feiertage werden im Stundenlohn nur bezahlt, wenn der Einzelarbeitsvertrag oder ein Gesamtarbeitsvertrag (GAV) es ausdrücklich vorsieht. Wer im Monatslohn arbeitet, bekommt für Feiertage keinen Abzug.</p>
<p>Fällt ein Feiertag in Ihre Ferien, zählt er nicht als Ferientag. Fällt er auf einen Tag, an dem Sie ohnehin frei hätten, gibt es keinen Ersatztag. Darum ist im Rechner der Feiertagszuschlag auf 0 voreingestellt. Tragen Sie nur dann einen Satz ein, wenn Ihr Vertrag einen nennt.</p>

<h2 id="anspruch">Ferienanspruch: 4 Wochen, unter 20 Jahren 5 Wochen</h2>
<p>Nach Art. 329a OR haben alle Arbeitnehmenden mindestens 4 Wochen Ferien pro Dienstjahr, bis zum vollendeten 20. Altersjahr 5 Wochen. Das gilt unabhängig vom Pensum. Wer 40 % arbeitet, hat ebenfalls 4 Wochen, nur sind diese Wochen kürzer: Das AWA Basel-Stadt rechnet 8 Tage oder 64 Stunden. Mindestens zwei Ferienwochen pro Jahr müssen am Stück gewährt werden.</p>
<p>Ab 50 oder 60 Jahren schreibt das Gesetz keine zusätzlichen Ferien vor. Viele Gesamtarbeitsverträge und Arbeitsverträge geben älteren Mitarbeitenden aber mehr, oft 5 Wochen ab 50. Der Kanton Freiburg weist in seiner Stundenlohntabelle 2027 für das Staatspersonal 10,64 % bis 49 Jahre, 12,07 % von 50 bis 57 und 13,04 % ab 58 Jahren aus; beim Kanton Bern gelten ab 55 Jahren 14,54 %. Schauen Sie in Ihren Vertrag oder GAV und wählen Sie im Rechner die passende Wochenzahl.</p>
<h3>Wann darf der Arbeitgeber die Ferien kürzen?</h3>
<p>Bei langen Absenzen dürfen die Ferien gekürzt werden (Art. 329b OR). Ein voller Monat entspricht 21,75 Arbeitstagen. Bei Krankheit ohne eigenes Verschulden ist der erste Monat frei, ab dem zweiten vollen Monat darf um einen Zwölftel pro Monat gekürzt werden. Ein Zwölftel sind bei 4 Wochen 1,67 Tage, bei 5 Wochen 2,08 Tage. Bei selbst verschuldeter Absenz beginnt die Kürzung früher, bei Schwangerschaft später, nämlich ab dem dritten vollen Monat.</p>

<h2 id="wenn">Was ändert sich, wenn…</h2>
<p><b>…ich krank bin?</b> Wer länger als drei Monate angestellt ist, hat Anspruch auf Lohnfortzahlung, im ersten Dienstjahr mindestens drei Wochen. Bei unregelmässigem Lohn zählt laut SECO ein repräsentativer Zeitraum von bis zu einem Jahr. Viele Arbeitgeber haben stattdessen eine Krankentaggeldversicherung, die meist 80 % des Lohns zahlt. Werden Sie in den Ferien so krank, dass Sie sich nicht erholen können, bekommen Sie diese Ferientage zurück, wenn Sie sofort Bescheid geben.</p>
<p><b>…die Stelle endet?</b> Nicht bezogene Ferien werden ausbezahlt, mit dem vollen Lohn, der darauf entfällt, und dem Anteil am 13. Monatslohn, falls einer vereinbart ist. Forderungen aus Ferienlohn verjähren nach fünf Jahren.</p>
<p><b>…ich variable Zulagen bekomme?</b> Regelmässige Schichtzulagen gehören zum Ferienlohn. Bei schwankendem Lohn nimmt man den Durchschnitt der letzten zwölf Monate oder eines anderen passenden Zeitraums.</p>
<p><b>…mein Lohn Ende Monat noch nicht da ist?</b> Der Lohn wird in der Regel Ende Monat ausbezahlt. Bei Hausangestellten ist auch eine Zahlung nach jedem Einsatz möglich, schreibt das SECO.</p>
'''

FAQ = [
    ('Wie viel Prozent Ferienentschädigung bei 4 Wochen Ferien?',
     '8,33 % auf den Grundstundenlohn, denn 4 ÷ 48 = 0,0833. Bei CHF 30 sind das CHF 2.50 pro Stunde.'),
    ('Wie hoch ist die Ferienentschädigung bei 5 Wochen Ferien?',
     f'10,64 % (5 ÷ 47). Bei CHF 30 Grundlohn sind das {chf(fe(30, 5)["v"])} pro Stunde, zusammen {chf(fe(30, 5)["t"])}.'),
    ('Wie hoch ist die Ferienentschädigung bei 6 Wochen Ferien?',
     f'13,04 % (6 ÷ 46). Bei CHF 30 Grundlohn sind das {chf(fe(30, 6)["v"])} pro Stunde, zusammen {chf(fe(30, 6)["t"])}.'),
    ('Warum nicht einfach 4 ÷ 52?',
     'Weil der Ferienlohn in den 48 Arbeitswochen verdient werden muss. 4 ÷ 52 ergibt 7,69 % und wäre zu wenig.'),
    ('Darf die Ferienentschädigung im Stundenlohn enthalten sein?',
     'Nur bei sehr kurzer oder sehr unregelmässiger Arbeitszeit, und nur wenn der Zuschlag im Vertrag und auf jeder Lohnabrechnung separat in Prozent oder Franken steht. «Inbegriffen» genügt nicht.'),
    ('Muss ich im Stundenlohn trotzdem Ferien beziehen?',
     'Ja. Ferien sind zum Erholen da und Sie haben Anspruch auf die freie Zeit. Wurde der Zuschlag laufend bezahlt, gibt es in den Ferien selbst keinen Lohn mehr.'),
    ('Werden Feiertage im Stundenlohn bezahlt?',
     'Von Gesetzes wegen nur der 1. August. Andere Feiertage nur, wenn Vertrag oder GAV es ausdrücklich vorsehen.'),
    ('Gibt es ab 60 Jahren mehr Ferienentschädigung?',
     'Nicht vom Gesetz. Viele GAV und Verträge geben älteren Mitarbeitenden mehr Ferien; dann steigt der Zuschlag, z. B. auf 10,64 % bei 5 oder 13,04 % bei 6 Wochen.'),
    ('Wie viel ist der 13. Monatslohn im Stundenlohn?',
     'Ein Zwölftel, also 8,33 %, wenn er vereinbart ist. Er wird meist auf Grundlohn plus Ferien- und Feiertagszuschlag berechnet.'),
    ('Wie rechne ich Stundenlohn in Monatslohn um?',
     f'Stundenlohn mal Stunden pro Monat. Bei 42 Wochenstunden sind das im Schnitt 182 Stunden, bei 40 Stunden 173,3. CHF 5’000 im Monat entsprechen bei 42 Stunden {chf(hmon(5000, 42))}.'),
    ('Gibt es Ferienentschädigung bei Monatslohn?',
     'Nein, kein Zuschlag. Der Monatslohn läuft während der Ferien weiter. Nur nicht bezogene Ferien werden am Ende des Arbeitsverhältnisses ausbezahlt.'),
]

SRC = (f'<p class="note">Quellen (geprüft am {CHK}): '
       '<a href="https://ch.ch/de/ferien-und-feiertage" rel="nofollow">ch.ch – Ferien und Feiertage</a>; '
       '<a href="https://www.seco.admin.ch/seco/de/home/Arbeit/Personenfreizugigkeit_Arbeitsbeziehungen/Arbeitsrecht/FAQ_zum_privaten_Arbeitsrecht/ferien.html" rel="nofollow">SECO – FAQ Ferien</a>; '
       '<a href="https://www.seco.admin.ch/de/faq-freizeit-und-feiertage" rel="nofollow">SECO – FAQ Freizeit und Feiertage</a>; '
       '<a href="https://www.seco.admin.ch/de/faq-verhinderung-des-arbeitnehmers-an-der-arbeitsleistung" rel="nofollow">SECO – FAQ Verhinderung an der Arbeitsleistung</a>; '
       '<a href="https://www.seco.admin.ch/de/anleitung-anmeldung-arbeitsverhaeltnis-und-lohnabrechnung" rel="nofollow">SECO – Anleitung Lohnabrechnung</a>; '
       '<a href="https://www.bs.ch/wsu/awa/arbeitsbeziehungen/arbeitsverhaeltnisse/rechtsberatung/ferien" rel="nofollow">AWA Basel-Stadt – Ferien</a>; '
       '<a href="https://media.bs.ch/original_file/a4f712fe55a7984980148adb47490a382fb23493/05-merkblatt-ferien-0.pdf" rel="nofollow">AWA Basel-Stadt – Merkblatt Ferien</a>; '
       '<a href="https://bger.ch/files/live/sites/bger/files/pdf/de/4a_0357_2022_2023_03_02_T_d_09_26_46.pdf" rel="nofollow">Bundesgericht – Medienmitteilung zu 4A_357/2022</a>; '
       '<a href="https://www.gemeinden.dij.be.ch/content/dam/gemeinden_dij/dokumente/de/muster/gemeinderecht/zusammensetzung%20stundenlohn%202024-de.pdf" rel="nofollow">Kanton Bern, Personalamt – Beispiel Berechnung Stundenlohn</a>; '
       '<a href="https://www.fr.ch/de/document/610806" rel="nofollow">Kanton Freiburg – Stundenlöhne 2027</a>; '
       '<a href="https://svazurich.ch/content/dam/sva-dokumente/2000_ak/2800_vb/2800_vb1_info_stundenlohnabrechnung_ab2025.pdf" rel="nofollow">SVA Zürich – Info Stundenlohnabrechnung</a>; '
       '<a href="https://www.fedlex.admin.ch/eli/cc/27/317_321_377/de" rel="nofollow">Obligationenrecht (Fedlex)</a>. '
       'Beispiele mit der Formel dieses Rechners berechnet. Unverbindliche Schätzung; massgebend sind Arbeitsvertrag, GAV und Gesetz.</p>')

ART += '<h2 id="faq" style="margin-top:22px">Häufige Fragen</h2>' + ''.join(f'<h3>{q_}</h3><p>{a_}</p>' for q_, a_ in FAQ) + SRC

TITLE = 'Ferienentschädigung Stundenlohn Schweiz 2026: 8,33 / 10,64 / 13,04 %'
DESC = 'Ferienentschädigung im Stundenlohn 2026 berechnen: 4 Wochen 8,33 %, 5 Wochen 10,64 %, 6 Wochen 13,04 %. Mit Tabelle, Feiertagen und 13. Monatslohn.'

if __name__ == '__main__':
    out = build(P, TITLE, DESC, ART, FAQ, form=form, calc=calc)
    add_top(out, [('Von', 'Hong Life Rechner'), ('Geprüft', CHK), ('Quellen', 'SECO, ch.ch, Kantone BS/BE/FR/ZH')],
            [('form', 'Rechner'), ('prozent', 'Wie viel Prozent?'), ('formel', 'So wird gerechnet'), ('tabelle', 'Tabelle Stundenlohn'),
             ('beispiele', 'Fünf Beispiele'), ('monatslohn', 'Stunden- und Monatslohn'), ('erlaubt', 'Wann im Stundenlohn erlaubt?'),
             ('feiertage', 'Feiertage'), ('anspruch', 'Ferienanspruch und Kürzung'), ('wenn', 'Was ändert sich, wenn…'), ('faq', 'Häufige Fragen')],
            toc_title='Auf dieser Seite', views=('#stundenlohn-tabelle', 'de'))
    print(out)
