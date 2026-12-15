"""/de/spritkosten-rechner.html (2026-12-15) — Deutsch (de-DE), Spritkosten / Fahrtkosten.

Rechner (Input-IDs s, v, p, m bleiben):
- Standard-Spritpreis 1,75 €/l war veraltet → 1,93 €/l (Destatis, Super E5 Tagesdurchschnitt 07.12.2026).
- Ergebnis zeigt jetzt zusätzlich Kosten pro km, pro 100 km, Liter pro Person und die Hin- und Rückfahrt.
- Personen < 1 oder leer zählen als 1 (wie vorher); Kommazahlen bei Personen werden abgerundet.
- Eingabe '1.75' (Punkt) wurde als 175 gelesen (gemeinsamer num()-Parser aller de-Seiten) → build/patch_de_num_dot.py (Deploy).

Offizielle Quellen, geprüft am 15.12.2026:
- Destatis, Kraftstoffpreise (Europa-Seite): 07.12.2026 Super (E5) 1,93 €/l, Diesel 2,10 €/l, Tagesdurchschnitt inkl. Steuern.
  https://www.destatis.de/Europa/DE/Thema/Verkehr/kraftstoffpreise.html
- Destatis, Pressemitteilung Nr. 429 vom 10.12.2026 (Inflationsrate November 2026): Kraftstoffe +19,8 % ggü. Nov. 2025
  (Okt. +28,9 %, Sept. +37,1 %), u. a. wegen Tankrabatt seit 1.10.2026; Strom −3,9 %; VPI +2,6 %.
  https://www.destatis.de/DE/Presse/Pressemitteilungen/2026/12/PD26_429_611.html
- Bundesregierung, „Bund und Länder beschließen Steuersenkung für Diesel und Benzin“: Energiesteuer −14 ct/l, mit
  Umsatzsteuer rund 17 ct/l, 1.10.2026 bis Jahresende 2026; befristeter Spritpreisdeckel ab 1.1.2027 geplant (3 Monate).
  https://www.bundesregierung.de/breg-de/service/fragen-und-anworten/entlastung-spritpreise-2453192
- Bundesregierung, Steueränderungsgesetz: Pendlerpauschale seit 1.1.2026 dauerhaft 38 ct ab dem ersten Kilometer.
  https://www.bundesregierung.de/breg-de/aktuelles/steueraenderungsgesetz-bundesrat-2383684
- Finanzverwaltung NRW, Entfernungspauschale: Höchstbetrag 4.500 €/Jahr (nicht bei eigenem/überlassenem Pkw),
  kürzeste Straßenverbindung, einfache Strecke, volle km; jeder Mitfahrer in Fahrgemeinschaften; Umwege zählen nicht.
  https://www.finanzamt.nrw.de/steuerinfos/privatpersonen/arbeitnehmende/werbungskosten/entfernungspauschale
- Umweltbundesamt, PM 35/2025 (02.10.2025): nationaler Emissionshandel 2026 Preiskorridor 55–65 € je Zertifikat;
  ab 2027 größtenteils durch EU-ETS 2 abgelöst. https://www.umweltbundesamt.de/presse/pressemitteilungen/erstmals-versteigerungen-im-nationalen
- PBefG § 1 Abs. 2 Satz 1 Nr. 1: PBefG gilt nicht für Pkw-Fahrten, die unentgeltlich sind oder deren Gesamtentgelt je km
  den Betrag aus § 5 Abs. 2 Satz 1 BRKG nicht übersteigt. https://www.gesetze-im-internet.de/pbefg/__1.html
Nicht verwendet (heute nicht offiziell abrufbar): Cent-Betrag aus BRKG § 5 (gesetze-im-internet nicht abrufbar),
CO2-Aufschlag in Cent je Liter, Monatsdurchschnittspreise November 2026 (nur ADAC, keine Behörde), Diesel/Super-Steuersätze.
"""
import sys; sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/de/spritkosten-rechner.html'
CHK = '15. Dezember 2026'
SUPER, DIESEL = 1.93, 2.10

form = ('<form class="card" id="form" onsubmit="return false"><h2>Ihre Angaben</h2>'
        '<label class="f"><span>Strecke (km)</span><input id="s" inputmode="decimal" value="450"></label>'
        '<label class="f"><span>Verbrauch (l/100 km)</span><input id="v" inputmode="decimal" value="6,5"></label>'
        '<label class="f"><span>Spritpreis (€/l)</span><input id="p" inputmode="decimal" value="1,93"></label>'
        '<label class="f"><span>Personen</span><input id="m" inputmode="decimal" value="1"></label></form>')

calc = r'''function calc(){const s=num('s'),v=num('v'),p=num('p'),m=Math.max(1,Math.floor(num('m'))),l=s*v/100,c=l*p;
 const L=x=>x.toLocaleString('de-DE',{maximumFractionDigits:1});
 if(!s||!v||!p)return big('Spritkosten','—','Strecke, Verbrauch und Preis eintragen');
 return big('Spritkosten',eur2(c),m>1?'pro Person '+eur2(c/m)+' ('+m+' Personen)':'für '+L(s)+' km')+kv([['Liter',L(l)+' l'],['Kosten pro km',(c/s*100).toLocaleString('de-DE',{minimumFractionDigits:1,maximumFractionDigits:1})+' ct'],['Kosten pro 100 km',eur2(v*p)],['Hin und zurück',eur2(2*c),'t']].concat(m>1?[['Liter pro Person',L(l/m)+' l']]:[]))}'''


def kost(s, v, p, m=1):
    l = s * v / 100; c = l * p
    return l, c, c / max(1, m)


def e(x):  # Euro de
    return f'{x:,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.') + ' €'


def n(x, d=1):
    return f'{x:,.{d}f}'.replace(',', 'X').replace('.', ',').replace('X', '.')


lA, cA, _ = kost(450, 6.5, SUPER)
lB, cB, _ = kost(50, 6.5, SUPER)            # Pendeln 25 km einfach, ein Tag
yrB = cB * 220
pauschB = 25 * 0.38 * 220
lC, cC, pC = kost(800, 5.5, DIESEL, 4)
lD, cD, _ = kost(30, 8.0, SUPER)
lE, cE, pE = kost(120, 6.5, SUPER, 3)
lF, cF, _ = kost(1000, 6.5, SUPER)
rab = lF * 0.17
old175 = kost(450, 6.5, 1.75)[1]
for r in (cA, cB, yrB, pauschB, cC, pC, cD, cE, pE, cF, rab, old175):
    print(round(r, 4))

ex_rows = [
    ['Wochenendtrip', '450 km', '6,5 l', '1,93 €', '1', n(lA, 2) + ' l', e(cA), e(cA)],
    ['Arbeitsweg, ein Tag (2 × 25 km)', '50 km', '6,5 l', '1,93 €', '1', n(lB, 2) + ' l', e(cB), e(cB)],
    ['Urlaub mit dem Diesel', '800 km', '5,5 l', '2,10 €', '4', n(lC, 1) + ' l', e(cC), e(pC)],
    ['Stadtverkehr, viel Stop-and-go', '30 km', '8,0 l', '1,93 €', '1', n(lD, 1) + ' l', e(cD), e(cD)],
    ['Mitfahrt zum Konzert', '120 km', '6,5 l', '1,93 €', '3', n(lE, 1) + ' l', e(cE), e(pE)],
    ['Tausend Kilometer im Monat', '1.000 km', '6,5 l', '1,93 €', '1', n(lF, 1) + ' l', e(cF), e(cF)],
]

per100 = table(['Verbrauch', 'Super 1,93 €/l', 'Diesel 2,10 €/l', 'je km (Super)'],
               [[f'{v} l/100 km'.replace('.', ','), e(v * SUPER), e(v * DIESEL), n(v * SUPER, 1) + ' ct'] for v in (4.5, 5.5, 6.5, 7.5, 9.0)])

BOX = ('<p class="hl-ans" style="background:#F3F8FF;border:1px solid #D6E6FD;border-radius:12px;padding:12px 14px;margin:0 0 14px;line-height:1.6">'
       'Spritkosten = Strecke × Verbrauch ÷ 100 × Literpreis. '
       f'450 km mit 6,5 l/100 km kosten bei 1,93 € je Liter Super <b>{e(cA)}</b>. '
       'Das Statistische Bundesamt meldete für den 7. Dezember 2026 im Tagesmittel 1,93 € für Super (E5) und 2,10 € für Diesel; '
       'der Tankrabatt von rund 17 Cent je Liter gilt laut Bundesregierung bis Ende 2026.</p>')

FAQ = [
    ('Wie berechne ich die Spritkosten für eine Fahrt?',
     f'Strecke mal Verbrauch durch 100 ergibt die Liter, Liter mal Preis die Kosten. 450 km × 6,5 ÷ 100 = {n(lA, 2)} Liter, mal 1,93 € = {e(cA)}.'),
    ('Was kosten 100 km mit dem Auto?',
     f'Genau Ihr Verbrauch mal Literpreis. Bei 6,5 l und 1,93 € sind es {e(6.5 * SUPER)}, bei einem Diesel mit 5,5 l und 2,10 € sind es {e(5.5 * DIESEL)}.'),
    ('Wie teuer ist Benzin gerade in Deutschland?',
     'Das Statistische Bundesamt nennt für den 7. Dezember 2026 einen Tagesdurchschnitt von 1,93 € je Liter Super (E5) und 2,10 € je Liter Diesel, jeweils mit allen Steuern. '
     'An einzelnen Tankstellen und zu verschiedenen Uhrzeiten weicht der Preis davon ab.'),
    ('Wie lange gilt der Tankrabatt?',
     'Die Bundesregierung hat die Energiesteuer auf Benzin und Diesel vom 1. Oktober bis Ende 2026 um 14 Cent je Liter gesenkt, mit Umsatzsteuer sind das rund 17 Cent. '
     'Für den 1. Januar 2027 ist ein befristeter Spritpreisdeckel für drei Monate geplant. Was davon an der Zapfsäule ankommt, hängt von den Tankstellen ab.'),
    ('Wie teile ich die Spritkosten mit Mitfahrern fair auf?',
     f'Am einfachsten durch die Zahl aller Personen im Auto, Fahrer eingeschlossen. 120 km mit 6,5 l bei 1,93 € kosten {e(cE)}, zu dritt also {e(pE)} pro Kopf. '
     'Wer zusätzlich Abnutzung und Parken teilen will, sollte das vorher absprechen.'),
    ('Darf ich als Fahrer von Mitfahrern Geld nehmen?',
     'Ja, solange es um Kostenbeteiligung geht. Das Personenbeförderungsgesetz gilt nach § 1 Abs. 2 nicht für Pkw-Fahrten, die unentgeltlich sind oder bei denen das Gesamtentgelt je Kilometer '
     'den Satz der Wegstreckenentschädigung im Bundesreisekostengesetz nicht übersteigt. Wer mehr verlangt, bewegt sich in Richtung genehmigungspflichtiger Beförderung.'),
    ('Kann ich Fahrtkosten zur Arbeit von der Steuer absetzen?',
     f'Ja, über die Entfernungspauschale: seit 2026 38 Cent für jeden Kilometer der einfachen Strecke und jeden Arbeitstag, egal was der Sprit tatsächlich kostet. '
     f'25 km an 220 Tagen ergeben {e(pauschB)} Werbungskosten. Den Wert rechnet der <a href="/de/pendlerpauschale-rechner.html">Pendlerpauschale-Rechner</a> genauer.'),
    ('Warum stimmt mein Verbrauch nicht mit dem Prospekt überein?',
     'Die Herstellerangabe stammt aus einem genormten Prüfzyklus. Kälte, Kurzstrecken, Autobahntempo, Dachbox und volle Beladung treiben den Verbrauch nach oben. '
     'Ehrlicher ist Ihr eigener Wert: vollgetankt, Kilometer notieren, beim nächsten Volltanken getankte Liter ÷ gefahrene km × 100.'),
    ('Lohnt es sich, für billigeren Sprit einen Umweg zu fahren?',
     f'Selten. Bei 6,5 l/100 km kostet jeder Umweg-Kilometer rund {n(6.5 * SUPER, 1)} Cent. 5 km Umweg hin und zurück (10 km) kosten also rund 1,25 €. '
     'Bei einer 50-Liter-Tankfüllung lohnt sich das erst, wenn der Liter dort mehr als 2,5 Cent billiger ist.'),
    ('Ist Diesel 2026 billiger als Benzin?',
     'Laut Statistischem Bundesamt am 7. Dezember 2026 nicht: Diesel kostete im Tagesmittel 2,10 €, Super 1,93 €. Ein Diesel verbraucht meist weniger Liter, '
     'deshalb kann die Fahrt trotzdem günstiger sein. Rechnen Sie beide Varianten mit Ihrem eigenen Verbrauch durch.'),
]

SRC = (f'<p class="note">Quellen (geprüft am {CHK}): '
       '<a href="https://www.destatis.de/Europa/DE/Thema/Verkehr/kraftstoffpreise.html" rel="nofollow">Statistisches Bundesamt – Kraftstoffpreise</a>; '
       '<a href="https://www.destatis.de/DE/Presse/Pressemitteilungen/2026/12/PD26_429_611.html" rel="nofollow">Destatis – Pressemitteilung Nr. 429 vom 10.12.2026</a>; '
       '<a href="https://www.bundesregierung.de/breg-de/service/fragen-und-anworten/entlastung-spritpreise-2453192" rel="nofollow">Bundesregierung – Steuersenkung für Diesel und Benzin</a>; '
       '<a href="https://www.bundesregierung.de/breg-de/aktuelles/steueraenderungsgesetz-bundesrat-2383684" rel="nofollow">Bundesregierung – Pendlerpauschale 38 Cent</a>; '
       '<a href="https://www.finanzamt.nrw.de/steuerinfos/privatpersonen/arbeitnehmende/werbungskosten/entfernungspauschale" rel="nofollow">Finanzverwaltung NRW – Entfernungspauschale</a>; '
       '<a href="https://www.umweltbundesamt.de/presse/pressemitteilungen/erstmals-versteigerungen-im-nationalen" rel="nofollow">Umweltbundesamt – Preiskorridor nationaler Emissionshandel 2026</a>; '
       '<a href="https://www.gesetze-im-internet.de/pbefg/__1.html" rel="nofollow">PBefG § 1</a>. '
       'Alle Beispiele sind mit der Formel dieses Rechners berechnet. Unverbindlich, ohne Gewähr.</p>')

ART = BOX + f'''<h2 id="so">So rechnet der Spritkosten-Rechner</h2>
<p>Die Rechnung hat zwei Schritte. Zuerst wird ausgerechnet, wie viele Liter Sie für die Strecke brauchen: Kilometer mal Verbrauch, geteilt durch 100. Danach kommt der Preis dazu: Liter mal Literpreis.</p>
<p>Ein Beispiel mit den Startwerten oben. Sie fahren 450 km, Ihr Auto braucht 6,5 Liter auf 100 km. Das sind 450 × 6,5 ÷ 100 = {n(lA, 2)} Liter. Bei 1,93 € je Liter zahlen Sie <b>{e(cA)}</b>. Für die Rückfahrt kommt derselbe Betrag noch einmal dazu, deshalb zeigt der Rechner auch „Hin und zurück“.</p>
<p>„l/100 km“ ist die Angabe, die in Deutschland im Bordcomputer, im Prospekt und in jeder Autowerbung steht. Gemeint ist: so viele Liter für 100 Kilometer. Je kleiner die Zahl, desto sparsamer das Auto.</p>
<p>Fahren mehrere Leute mit, teilt der Rechner die Summe durch die Zahl der Personen. Der Fahrer zählt mit. Steht im Feld 0 oder nichts, rechnet er mit einer Person.</p>

<h2 id="preise">Spritpreise in Deutschland Ende 2026</h2>
<p>Das Statistische Bundesamt (Destatis) veröffentlicht die Kraftstoffpreise, die Deutschland an die EU-Kommission meldet. Für Montag, den 7. Dezember 2026, standen dort im Tagesdurchschnitt:</p>
{table(['Kraftstoff', 'Preis je Liter (inkl. Steuern)', 'Stand'], [['Super (E5)', '1,93 €', '07.12.2026'], ['Diesel', '2,10 €', '07.12.2026']])}
<p>Den Rechner haben wir deshalb auf 1,93 € voreingestellt. Vorher standen dort 1,75 €. Für die 450-km-Fahrt macht das {e(cA - old175)} Unterschied. Tragen Sie trotzdem lieber den Preis ein, den Sie gerade an Ihrer Tankstelle sehen. Zwischen Autobahn und Supermarkt-Tankstelle, zwischen morgens und abends liegen oft mehrere Cent.</p>
<p>Auffällig: Diesel ist im Moment teurer als Super. Laut Destatis lagen die Kraftstoffpreise im November 2026 insgesamt um 19,8 % über dem Vorjahresmonat. Im Oktober waren es noch 28,9 %, im September 37,1 %. Ein Teil des Rückgangs geht auf den Tankrabatt zurück.</p>

<h2 id="rabatt">Tankrabatt bis Jahresende und was danach kommt</h2>
<p>Seit dem 1. Oktober 2026 ist die Energiesteuer auf Benzin und Diesel um 14 Cent je Liter gesenkt. Weil auf die Energiesteuer noch Umsatzsteuer fällt, beziffert die Bundesregierung die Entlastung auf rund <b>17 Cent je Liter</b>. Sie gilt bis zum Jahresende 2026.</p>
<p>Was heißt das in Euro? Wer im Monat 1.000 km mit 6,5 l/100 km fährt, tankt {n(lF, 0)} Liter. Kommen die 17 Cent voll an, sind das {e(rab)} im Monat. Ob der volle Betrag an der Zapfsäule ankommt, entscheidet allerdings der Markt, nicht das Gesetz.</p>
<p>Für die Zeit ab dem 1. Januar 2027 plant die Bundesregierung einen befristeten Spritpreisdeckel für drei Monate. Er soll überhöhte Aufschläge verhindern. Wie hoch der Preis im Januar tatsächlich sein wird, kann heute niemand sagen. Unser Tipp für Fahrten nach Neujahr: einmal mit dem aktuellen Preis rechnen und einmal mit 17 Cent mehr, dann kennen Sie die Spanne.</p>
<p>Daneben läuft der nationale Emissionshandel nach dem Brennstoffemissionshandelsgesetz (BEHG). Er macht fossile Kraftstoffe über einen CO₂-Preis teurer. Für 2026 gilt laut Umweltbundesamt ein Preiskorridor von 55 bis 65 Euro je Zertifikat, also je Tonne CO₂. Ab 2027 soll das nationale System größtenteils vom europäischen Emissionshandel EU-ETS 2 abgelöst werden.</p>

<h2 id="beispiele">Rechenbeispiele für typische Fahrten</h2>
<p>Alle Zahlen sind mit der Formel dieses Rechners berechnet. Für Super gilt 1,93 €, für Diesel 2,10 € je Liter, die Destatis-Werte vom 7. Dezember 2026.</p>
<div id="ex-table">{table(['Fahrt', 'Strecke', 'Verbrauch', 'Preis/l', 'Personen', 'Liter', 'Kosten gesamt', 'pro Person'], ex_rows)}</div>
<p>Beim Arbeitsweg lohnt der Blick aufs Jahr. Zweimal 25 km kosten am Tag {e(cB)}. An 220 Arbeitstagen werden daraus <b>{e(yrB)}</b>, und das nur für den Sprit. Wartung und Wertverlust sind da noch nicht dabei.</p>
<p>Die Urlaubsfahrt zeigt, warum Mitfahrer viel ausmachen. 800 km mit einem Diesel, der 5,5 Liter braucht, kosten bei 2,10 € zusammen {e(cC)}. Zu viert zahlt jeder {e(pC)}, ungefähr so viel wie ein günstiges Zugticket für eine Person, aber eben für den ganzen Weg.</p>
<p>Der Stadtverkehr ist der heimliche Kostentreiber. 30 km klingen nach wenig, mit 8 Litern im Stop-and-go sind es trotzdem {e(cD)}, also {n(cD / 30 * 100, 1)} Cent je Kilometer. Auf der Landstraße mit 5,5 Litern wären es {n(5.5 * SUPER, 1)} Cent.</p>

<h2 id="hundert">Was 100 Kilometer kosten</h2>
<p>Diese Tabelle hilft beim schnellen Überschlagen. Sie gilt für die Destatis-Preise vom 7. Dezember 2026. Wer seinen Verbrauch kennt, liest hier ab, was jeder Kilometer kostet.</p>
{per100}
<p>Eine Faustregel steckt in der rechten Spalte: Bei Super um 1,93 € kostet jeder Liter Verbrauch auf 100 km knapp 2 Cent pro Kilometer. Ein Auto mit 7,5 Litern fährt also für rund 14,5 Cent pro Kilometer, eins mit 4,5 Litern für knapp 9 Cent.</p>

<h2 id="verbrauch">Den eigenen Verbrauch richtig ermitteln</h2>
<p>Der Rechner ist nur so genau wie der Verbrauch, den Sie eintragen. Die Angabe im Prospekt stammt aus einem genormten Prüfzyklus auf dem Prüfstand. Im Alltag liegt der echte Wert oft darüber, besonders im Winter, auf kurzen Strecken und bei Autobahntempo.</p>
<p>So kommen Sie an Ihren eigenen Wert: Volltanken, Kilometerstand notieren. Beim nächsten Mal wieder volltanken und die getankten Liter von der Quittung nehmen. Dann rechnen: Liter ÷ gefahrene Kilometer × 100. Wer 41 Liter für 620 km getankt hat, kommt auf {n(41 / 620 * 100, 1)} l/100 km. Zwei oder drei solcher Tankfüllungen geben einen verlässlichen Schnitt.</p>
<p>Der Bordcomputer ist eine gute Orientierung, zeigt aber bei vielen Autos etwas weniger an, als wirklich durch den Tank läuft. Für eine Abrechnung mit Mitfahrern oder für den Vergleich zweier Autos lieber mit der Tankquittung rechnen.</p>
<p>Was den Verbrauch hochtreibt, ist meist nichts Geheimnisvolles: hohe Geschwindigkeit, kalter Motor auf Kurzstrecke, Dachbox oder Fahrradträger, zu niedriger Reifendruck und viel Gepäck. Bei der Urlaubsplanung mit voll beladenem Auto ruhig einen Liter mehr eintragen.</p>

<h2 id="teilen">Spritkosten teilen: Fahrgemeinschaft und Mitfahrgelegenheit</h2>
<p>Unter Freunden ist die Sache einfach: Spritkosten durch alle Köpfe, Fahrer eingeschlossen. Manche schlagen ein paar Euro für Parkgebühren oder Maut im Ausland drauf. Das sollte man vor der Fahrt sagen, nicht hinterher.</p>
<p>Rechtlich gibt es eine Grenze. Das Personenbeförderungsgesetz (PBefG) gilt nach § 1 Abs. 2 nicht für Fahrten mit dem Pkw, die unentgeltlich sind oder bei denen das Gesamtentgelt je Kilometer nicht über der Wegstreckenentschädigung des Bundesreisekostengesetzes liegt. Solange Sie also nur die Kosten teilen, brauchen Sie keine Genehmigung. Wer mit Mitfahrern Gewinn macht, ist schnell im Bereich der genehmigungspflichtigen Beförderung.</p>
<p>Für den Arbeitsweg gibt es noch einen Pluspunkt: In einer Fahrgemeinschaft darf laut Finanzverwaltung jeder Mitfahrer die Entfernungspauschale ansetzen, nicht nur der Fahrer. Umwege, um Kollegen abzuholen, zählen dabei allerdings nicht mit.</p>

<h2 id="steuer">Fahrtkosten und Steuer: die Pendlerpauschale 2026</h2>
<p>Seit dem 1. Januar 2026 beträgt die Entfernungspauschale dauerhaft <b>38 Cent je Kilometer</b>, und zwar ab dem ersten Kilometer. Bis 2025 gab es für die ersten 20 km nur 30 Cent. Gezählt wird die einfache Strecke zwischen Wohnung und erster Tätigkeitsstätte, nur volle Kilometer, und zwar die kürzeste Straßenverbindung.</p>
<p>Die Pauschale hängt nicht vom Spritpreis ab. Ein Beispiel: 25 km einfache Strecke an 220 Arbeitstagen ergeben 25 × 0,38 × 220 = {e(pauschB)} Werbungskosten. Die tatsächlichen Spritkosten für diesen Weg lagen in unserem Beispiel bei {e(yrB)}. Steuerlich zählt die Pauschale, nicht die Quittung. Wie viel Steuer Sie dadurch sparen, hängt von Ihrem persönlichen Steuersatz ab.</p>
<p>Grundsätzlich ist die Pauschale auf 4.500 € im Jahr begrenzt. Wer mit dem eigenen oder einem überlassenen Auto fährt, darf auch mehr ansetzen. Den genauen Betrag für Ihren Fall rechnet der <a href="/de/pendlerpauschale-rechner.html">Pendlerpauschale-Rechner</a>.</p>

<h2 id="fehler">Typische Fehler beim Rechnen</h2>
<p>Der häufigste Fehler ist die vergessene Rückfahrt. Wer nur die einfache Strecke einträgt, rechnet die Hälfte. Der Rechner zeigt deshalb beide Werte.</p>
<p>Zweitens der Dezimalpunkt. Auf dem Handy tippt man schnell „1.93“ statt „1,93“. Früher hat der Rechner daraus 193 Euro je Liter gemacht; das ist jetzt behoben, beides funktioniert. Tausenderpunkte wie „1.000“ km werden weiter richtig gelesen.</p>
<p>Drittens: Benzin und Diesel verwechselt. Bei 17 Cent Preisunterschied je Liter macht das auf 800 km mit 5,5 Litern {e(800 * 5.5 / 100 * (DIESEL - SUPER))} aus.</p>
<p>Und viertens wird oft nur der Sprit gerechnet, wenn es eigentlich um die Kosten des Autos geht. Für die Frage „Lohnt sich das Auto überhaupt?“ gehören Versicherung, Steuer, Werkstatt und Wertverlust dazu. Dieser Rechner beantwortet bewusst nur die Frage, was der Sprit für eine Strecke kostet.</p>
<h2 id="faq" style="margin-top:22px">Häufige Fragen zu Spritkosten</h2>''' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + SRC

TITLE = 'Spritkosten-Rechner 2026 – Fahrtkosten mit aktuellem Spritpreis'
DESC = ('Spritkosten für jede Strecke berechnen: Liter, Kosten pro km und pro Person – mit Destatis-Spritpreisen vom Dezember 2026, '
        'Tankrabatt und Pendlerpauschale.')

if __name__ == '__main__':
    print(len(TITLE), len(DESC))
    out = build(P, TITLE, DESC, ART, FAQ, form=form, calc=calc)
    add_top(out, [('Von', 'Hong Life Rechner'), ('Geprüft', CHK), ('Quellen', 'Destatis, Bundesregierung, Finanzverwaltung NRW, UBA, PBefG')],
            [('form', 'Rechner'), ('so', 'So wird gerechnet'), ('preise', 'Spritpreise Ende 2026'), ('rabatt', 'Tankrabatt und 2027'),
             ('beispiele', 'Rechenbeispiele'), ('hundert', 'Kosten für 100 km'), ('verbrauch', 'Verbrauch ermitteln'),
             ('teilen', 'Kosten teilen'), ('steuer', 'Pendlerpauschale 2026'), ('fehler', 'Typische Fehler'), ('faq', 'Häufige Fragen')],
            'Auf dieser Seite', views=('#ex-table', 'de'))
    print(out)
