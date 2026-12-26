"""/ch/brutto-netto-rechner.html (2026-12-17) — Deutsch (Schweiz, «ss», CHF mit ’).

Rechnerformel (Original, im Kern unverändert, Input-IDs g, a, n bleiben):
  AHV/IV/EO = Lohn × 5,3 %; ALV = min(Lohn, 148’200) × 1,1 %; NBU = min(Lohn, 148’200) × NBU-Satz;
  koordinierter Lohn = 0 unter der Eintrittsschwelle, sonst max(minimaler koord. Lohn, min(Lohn, obere Limite) − Koordinationsabzug);
  BVG = koordinierter Lohn × halbe gesetzliche Altersgutschrift (0 / 3,5 / 5 / 7,5 / 9 %).
  Voreinstellung 90’000 / 35–44 / 1,0 % → CHF 80’163 pro Jahr, CHF 6’680 pro Monat (in Playwright #out identisch).
Rechner erweitert:
  - neu #y Jahr 2026 / 2027 (BVG-Grenzbeträge 2027 vom BSV; Beitragssätze AHV/IV/EO und ALV gleich).
  - neu #m 12 oder 13 Monatslöhne (nur Aufteilung pro Monat).
  - #n Hinweis «ca. 0,7–1,6 %» entfernt (nicht amtlich bestätigt), stattdessen: Satz steht auf der Lohnabrechnung.
  - Altersstufe 18–24 als «nur Risikobeiträge, im Rechner 0» beschriftet.
Kein Fehler im Original gefunden; daher kein Patch-Skript.

Geprüft am 17.12.2026:
- BSV FAQ «Wie hoch sind meine Beiträge?» (faq.bsv.admin.ch): AHV 8,7 %, IV 1,4 %, EO 0,5 % = 10,6 %, Hälfte vom Lohn
  abgezogen; ALV 2,2 % bis CHF 148’200.
- BSV «Renten und Beiträge ab 1.1.2026» (06.11.2025) und «Beträge 2026»: BVG Mindestjahreslohn 22’680,
  minimaler koordinierter Lohn 3’780, Koordinationsabzug 26’460, obere Limite 90’720; AHV-Rente 1’260/2’520; 3a 7’258/36’288.
- BSV Medienmitteilung 2.10.2026 (Bundesrat, Anpassungen per 1.1.2027): AHV-Renten 1’280/2’560, Mindestbeitrag
  Selbständige/Nichterwerbstätige 541, Koordinationsabzug 26’880, Eintrittsschwelle 23’040, 3a 7’373/36’864.
  Keine Änderung der Beitragssätze genannt.
- BSV Tabelle «BPP Zahlen» (Kennzahlen berufliche Vorsorge bis 2027): 2027 obere Limite 92’160, minimaler koordinierter
  Lohn 3’840, maximaler koordinierter Lohn 65’280 (2026: 64’260); Mindestzinssatz 2027 2,00 %.
- BSV Merkblatt «Die berufliche Vorsorge»: Altersgutschriften 25–34 7 %, 35–44 10 %, 45–54 15 %, 55–65 18 %;
  Arbeitgeber zahlt mindestens so viel wie alle Arbeitnehmenden zusammen; versichert ab über 17 Jahren.
- BSV «Umsetzung 13. AHV-Rente» (7.12.2026): Finanzierung über MWST-Erhöhung 0,4 Prozentpunkte ab 2028 vom Parlament
  beschlossen (Volksabstimmung); keine Lohnbeitragserhöhung beschlossen.
- BAG «Unfallversicherung: Prämien»: BU zahlt Arbeitgeber, NBU grundsätzlich Arbeitnehmende, vom Lohn abgezogen;
  höchstversicherter Verdienst CHF 148’200.
- Suva «Wer ist versichert»: unter 8 Stunden pro Woche keine NBU über den Arbeitgeber.
- Kanton Zürich «Quellensteuerpflichtige Personen» (11.12.2026): ohne C-Bewilligung/Schweizer Pass quellensteuerpflichtig
  (Ausnahme Ehe mit C/CH); obligatorische NOV ab CHF 120’000 Bruttolohn; Antrag bis 31. März.
Weggelassen (nicht amtlich bestätigt): typische NBU-Sätze, KTG-Prämien, Quellensteuertarife und Steuerbeträge,
Rentner-Freibetrag, Familienzulagen-Beträge, Risikobeiträge BVG für 18–24.
"""
import sys
sys.path.insert(0, '/home/claude/honglifecalc/build')
from decimal import Decimal, ROUND_HALF_UP
from enrich_lib import build, table, add_top

P = '/ch/brutto-netto-rechner.html'
CHK = '17. Dezember 2026'
Y = {2026: (22680, 26460, 90720, 3780), 2027: (23040, 26880, 92160, 3840)}


def bn(g, a=.05, n=1.0, y=2026):
    e, c, u, mn = Y[y]
    ahv = g * .053
    alv = min(g, 148200) * .011
    nbu = min(g, 148200) * n / 100
    co = 0 if g < e else max(mn, min(g, u) - c)
    bvg = co * a
    net = g - ahv - alv - nbu - bvg
    return dict(ahv=ahv, alv=alv, nbu=nbu, co=co, bvg=bvg, net=net, ab=g - net, p=(g - net) / g * 100)


def r0(x): return int(Decimal(repr(x)).quantize(Decimal('1'), ROUND_HALF_UP))
def chf(x): return 'CHF ' + f'{r0(x):,}'.replace(',', '’')
def n0(x): return f'{r0(x):,}'.replace(',', '’')
def pc(x): return str(Decimal(repr(x)).quantize(Decimal('0.1'), ROUND_HALF_UP)).replace('.', ',') + ' %'


D = bn(90000)
LOHN = [30000, 50000, 60000, 70000, 80000, 90000, 100000, 120000, 150000, 200000]
T_LOHN = table(['Brutto pro Jahr', 'AHV/IV/EO', 'ALV', 'NBU (1 %)', 'BVG', 'Netto pro Jahr', 'Netto pro Monat (12×)', 'Abzüge'],
               [[chf(g), n0(bn(g)['ahv']), n0(bn(g)['alv']), n0(bn(g)['nbu']), n0(bn(g)['bvg']), chf(bn(g)['net']),
                 chf(bn(g)['net'] / 12), pc(bn(g)['p'])] for g in LOHN])
AGE = [('18–24', 0), ('25–34', .035), ('35–44', .05), ('45–54', .075), ('55–65', .09)]
T_AGE = table(['Alter', 'Altersgutschrift total', 'Ihr Anteil (Rechner)', 'BVG pro Jahr', 'Netto pro Jahr', 'Netto pro Monat'],
              [[l, (pc(a * 200) if a else '—'), (pc(a * 100) if a else '0 %'), chf(bn(90000, a)['bvg']), chf(bn(90000, a)['net']),
                chf(bn(90000, a)['net'] / 12)] for l, a in AGE])
d6, d7 = bn(60000), bn(60000, y=2027)
d9_7 = bn(90000, y=2027)
k24 = bn(24000)
L150, L200 = bn(150000), bn(200000)
y55 = bn(90000, .09)
y25 = bn(90000, .035)
p50 = bn(45000)       # Teilzeit 50 % von 90’000
p60 = bn(54000)

SAETZE = table(['Abzug', 'Arbeitnehmeranteil', 'Auf welchem Lohn', '2027'], [
    ['AHV (Alters- und Hinterlassenenversicherung)', '4,35 %', 'ganzer Lohn, ohne Obergrenze', 'gleich'],
    ['IV (Invalidenversicherung)', '0,7 %', 'ganzer Lohn', 'gleich'],
    ['EO (Erwerbsersatz, z. B. Militär, Mutterschaft)', '0,25 %', 'ganzer Lohn', 'gleich'],
    ['AHV/IV/EO zusammen', '5,3 %', 'ganzer Lohn', 'gleich'],
    ['ALV (Arbeitslosenversicherung)', '1,1 %', 'bis CHF 148’200 pro Jahr', 'gleich'],
    ['NBU (Nichtberufsunfall)', 'je nach Versicherer', 'bis CHF 148’200 pro Jahr', 'je nach Versicherer'],
    ['BVG (Pensionskasse), gesetzliches Minimum', 'halbe Altersgutschrift: 3,5 / 5 / 7,5 / 9 %', 'koordinierter Lohn', 'neue Grenzbeträge']])

BVG = table(['BVG-Grenzbetrag', '2026', '2027'], [
    ['Eintrittsschwelle (Mindestjahreslohn)', 'CHF 22’680', 'CHF 23’040'],
    ['Koordinationsabzug', 'CHF 26’460', 'CHF 26’880'],
    ['Obere Limite des Jahreslohns', 'CHF 90’720', 'CHF 92’160'],
    ['Minimaler koordinierter Lohn', 'CHF 3’780', 'CHF 3’840'],
    ['Maximaler koordinierter Lohn', 'CHF 64’260', 'CHF 65’280'],
    ['BVG-Mindestzinssatz auf dem Altersguthaben', '1,25 %', '2 %']])

form = '''<form class="card" id="form" onsubmit="return false"><h2>Ihre Angaben</h2><label class="f"><span>Bruttojahreslohn (CHF)</span><input id="g" inputmode="decimal" value="90’000"><small>Alles zusammen, inkl. 13. Monatslohn und Bonus, wenn Sie den Jahreswert wollen.</small></label><label class="f"><span>Jahr</span><select id="y"><option value="2026" selected>2026</option><option value="2027">2027</option></select><small>2027 ändern nur die BVG-Grenzbeträge, die Beitragssätze bleiben.</small></label><label class="f"><span>Alter</span><select id="a"><option value="0">18–24 (nur Risikobeiträge, im Rechner 0)</option><option value=".035">25–34</option><option value=".05" selected>35–44</option><option value=".075">45–54</option><option value=".09">55–65</option></select></label><label class="f"><span>Nichtberufsunfall (NBU) in %</span><input id="n" inputmode="decimal" value="1,0"><small>Der Satz Ihres Arbeitgebers steht auf der Lohnabrechnung. Unter 8 Stunden pro Woche: 0 eingeben.</small></label><label class="f"><span>Anzahl Monatslöhne</span><select id="m"><option value="12" selected>12</option><option value="13">13 (mit 13. Monatslohn)</option></select></label></form>'''

calc = '''function calc(){const g=num('g'),Y={2026:[22680,26460,90720,3780],2027:[23040,26880,92160,3840]},yy=$('y')?$('y').value:'2026',L=Y[yy]||Y[2026],m=$('m')?+$('m').value:12,ahv=g*.053,alv=Math.min(g,148200)*.011,nbu=Math.min(g,148200)*num('n')/100,co=g<L[0]?0:Math.max(L[3],Math.min(g,L[2])-L[1]),bvg=co*+$('a').value,net=g-ahv-alv-nbu-bvg;
 return big('Nettolohn pro Monat ('+m+'×)',mf(net/m),'vor Steuern · pro Jahr '+mf(net)+' · '+yy)+kv([['AHV/IV/EO (5,3 %)',mf(ahv),'neg'],['ALV (1,1 % bis 148’200)',mf(alv),'neg'],['NBU',mf(nbu),'neg'],['BVG (Mindestbeitrag Arbeitnehmer)',mf(bvg),'neg'],['Koordinierter Lohn BVG',mf(co)+(g>0&&g<L[0]?' (unter '+mf(L[0])+')':'')],['Abzüge total',mf(g-net)+' · '+pc((g-net)/Math.max(1,g))]])}
'''

ART = f'''<h2 id="lohnzettel">Von CHF 90’000 brutto zu CHF 6’680 netto</h2>
<p>Nehmen wir eine Angestellte in Bern, 40 Jahre alt, CHF 90’000 Jahreslohn, Pensionskasse nach dem gesetzlichen Minimum. Auf der Lohnabrechnung gehen bei ihr 2026 im Jahr ab: {chf(D['ahv'])} für AHV/IV/EO, {chf(D['alv'])} für die Arbeitslosenversicherung, {chf(D['nbu'])} für die Unfallversicherung (wir nehmen 1 % an) und {chf(D['bvg'])} für die Pensionskasse. Übrig bleiben <b>{chf(D['net'])}</b> im Jahr, also {chf(D['net'] / 12)} pro Monat bei 12 Löhnen.</p>
<p>Das sind gut {pc(D['p'])} Abzüge. Steuern sind darin noch nicht enthalten. Wer in der Schweiz wohnt und einen C-Ausweis oder den Schweizer Pass hat, zahlt die Steuern selbst, mit der Steuererklärung und den Raten der Gemeinde. Auf dem Lohnzettel taucht davon nichts auf. Bei Quellensteuer ist das anders, dazu weiter unten.</p>
<p>Im Rechner oben können Sie Ihren Lohn, Ihr Alter und den NBU-Satz von der eigenen Lohnabrechnung eintragen. Mit «2027» rechnet er mit den neuen Grenzbeträgen der Pensionskasse, die ab 1. Januar gelten.</p>

<h2 id="saetze">Welche Abzüge gelten 2026 und 2027?</h2>
{SAETZE}
<p>AHV, IV und EO kosten zusammen 10,6 % des Lohnes. Die Hälfte zahlt der Arbeitgeber, die andere Hälfte wird Ihnen abgezogen. Bei der ALV ist es genauso: 2,2 % total, Ihr Anteil 1,1 %. Der Unterschied: Die AHV nimmt ihren Anteil vom ganzen Lohn, auch bei CHF 500’000. Die ALV hört bei <b>CHF 148’200</b> im Jahr auf. Auf jedem Franken darüber zahlen Sie keinen ALV-Beitrag mehr.</p>
<p>Für 2027 hat der Bundesrat am 2. Oktober 2026 die Renten und die BVG-Grenzbeträge angepasst. Die Beitragssätze von AHV, IV, EO und ALV hat er dabei nicht verändert. Die 13. AHV-Rente soll laut BSV über eine höhere Mehrwertsteuer ab 2028 finanziert werden, nicht über höhere Lohnabzüge. Auf Ihrer Lohnabrechnung im Januar 2027 ändert sich deshalb vor allem der BVG-Abzug, und das nur um wenige Franken.</p>

<h2 id="tabelle">Netto nach Lohn: Tabelle 2026</h2>
<div id="netto-tabelle">{T_LOHN}</div>
<p class="note">Berechnet mit der Formel dieses Rechners: Alter 35–44, NBU 1 % (Annahme), BVG gesetzliches Minimum, Jahr 2026. Beträge in CHF, auf ganze Franken gerundet. Ohne Steuern.</p>
<p>Zwischen CHF 50’000 und CHF 90’000 steigen die Abzüge leicht, von knapp 10 auf knapp 11 %. Danach sinkt der Anteil wieder. Das hat zwei Gründe. Erstens zählt die Pensionskasse nach Gesetz nur den Lohn bis CHF 90’720; der BVG-Abzug bleibt ab da bei {chf(bn(100000)['bvg'])} stehen. Zweitens enden ALV und NBU bei CHF 148’200. Bei CHF 200’000 bleiben deshalb {chf(L200['net'])} netto, die Abzüge machen nur noch {pc(L200['p'])} aus.</p>
<p>In der Praxis sieht das bei höheren Löhnen oft anders aus. Viele Pensionskassen versichern mehr als das Minimum, zum Beispiel auch den Lohnteil über CHF 90’720. Dann ist Ihr BVG-Abzug deutlich höher als in der Tabelle, aber das Geld landet auf Ihrem eigenen Altersguthaben.</p>

<h2 id="bvg">Pensionskasse: was ist der koordinierte Lohn?</h2>
<p>Die Pensionskasse rechnet nicht mit Ihrem ganzen Lohn. Sie zieht zuerst den Koordinationsabzug ab, 2026 sind das CHF 26’460. Was übrig bleibt, heisst <b>koordinierter Lohn</b>: der Teil des Lohnes, auf den die Pensionskasse Beiträge erhebt. Bei CHF 90’000 sind das {chf(D['co'])}.</p>
<p>Auf diesem Betrag wird eine Altersgutschrift gutgeschrieben, also der Sparbeitrag, der auf Ihr Altersguthaben geht. Wie hoch, hängt vom Alter ab: 7 % ab 25, 10 % ab 35, 15 % ab 45, 18 % ab 55. Der Arbeitgeber muss mindestens gleich viel zahlen wie seine Angestellten zusammen. Der Rechner nimmt deshalb an, dass Sie die Hälfte tragen: bei 40 Jahren 5 % von {chf(D['co'])}, das gibt {chf(D['bvg'])}.</p>
{BVG}
<p>Zwei Grenzen sind wichtig. Wer im Jahr weniger als die Eintrittsschwelle verdient (2026: CHF 22’680), ist nach Gesetz nicht in der Pensionskasse. Und wer knapp darüber liegt, wird mindestens mit dem minimalen koordinierten Lohn von CHF 3’780 versichert. Bei CHF 24’000 Jahreslohn wären das {chf(k24['bvg'])} BVG-Abzug im Jahr, bei 35 bis 44 Jahren.</p>
<p>Ehrlich gesagt ist der BVG-Teil der unsicherste in jedem Brutto-Netto-Rechner. Viele Kassen ziehen einen tieferen Koordinationsabzug ab, verlangen Risikobeiträge für Tod und Invalidität oder teilen die Beiträge 60 zu 40 zugunsten der Angestellten. Ihr Vorsorgeausweis zeigt den genauen Betrag. Wenn dort ein anderer Abzug steht, tragen Sie für eine bessere Schätzung einfach den NBU-Satz so ein, dass die Summe passt, oder rechnen Sie den Unterschied von Hand dazu.</p>

<h2 id="alter">Gleicher Lohn, anderes Alter</h2>
{T_AGE}
<p class="note">CHF 90’000 brutto, NBU 1 %, BVG gesetzliches Minimum, Jahr 2026. Berechnet mit der Formel dieses Rechners.</p>
<p>Wer 55 ist, hat bei gleichem Lohn {chf(y55['bvg'] - y25['bvg'])} weniger im Jahr auf dem Konto als jemand mit 28. Das ist kein Lohnverlust im eigentlichen Sinn: Das Geld geht in die eigene Altersvorsorge. Es erklärt aber, warum ältere Stellensuchende für Arbeitgeber teurer sind. Der Arbeitgeber zahlt die gleiche Erhöhung noch einmal.</p>
<p>Unter 25 Jahren spart man im BVG noch nicht fürs Alter. Je nach Kasse gibt es aber einen kleinen Beitrag für die Risiken Tod und Invalidität. Den rechnet dieses Tool nicht mit, weil er von Kasse zu Kasse verschieden ist.</p>

<h2 id="beispiele">Vier Lohnabrechnungen durchgerechnet</h2>
<h3>Junge Fachfrau Gesundheit, 23 Jahre: CHF 60’000</h3>
<p>Mit 23 Jahren, NBU 1 %: AHV/IV/EO {chf(bn(60000, 0)['ahv'])}, ALV {chf(bn(60000, 0)['alv'])}, NBU {chf(bn(60000, 0)['nbu'])}, BVG nach Gesetz 0. Netto bleiben <b>{chf(bn(60000, 0)['net'])}</b> im Jahr oder {chf(bn(60000, 0)['net'] / 13)} pro Monat bei 13 Löhnen. Mit 25 kommt der BVG-Sparbeitrag dazu, rund {chf(bn(60000, .035)['bvg'])} im Jahr.</p>
<h3>Teilzeit 50 %: CHF 45’000 statt CHF 90’000</h3>
<p>Halber Lohn heisst nicht halbe Abzüge. Im gesetzlichen Minimum ist der Koordinationsabzug ein fester Betrag, egal ob Sie 50 oder 100 % arbeiten. Bei CHF 45’000 (Alter 35–44) bleibt ein koordinierter Lohn von nur {chf(p50['co'])}. Netto sind es <b>{chf(p50['net'])}</b>, etwas mehr als die Hälfte von {chf(D['net'])}. Der Nachteil zeigt sich später: Es wird viel weniger fürs Alter gespart. Manche Kassen passen den Koordinationsabzug an den Beschäftigungsgrad an. Fragen Sie danach, bevor Sie reduzieren.</p>
<h3>Informatiker mit CHF 150’000</h3>
<p>Alter 45: AHV/IV/EO {chf(bn(150000, .075)['ahv'])}, ALV {chf(bn(150000, .075)['alv'])} (nur bis CHF 148’200), NBU {chf(bn(150000, .075)['nbu'])}, BVG-Minimum {chf(bn(150000, .075)['bvg'])}. Netto vor Steuern: <b>{chf(bn(150000, .075)['net'])}</b>, also {chf(bn(150000, .075)['net'] / 12)} pro Monat. In der Realität versichert die Kasse bei diesem Lohn fast sicher mehr als das Minimum, der Nettolohn auf dem Zettel ist dann tiefer.</p>
<h3>Wenig Lohn, knapp über der Schwelle: CHF 24’000</h3>
<p>Eine Verkäuferin im Teilzeitpensum mit CHF 2’000 im Monat, 38 Jahre alt. Weil CHF 24’000 über der Eintrittsschwelle liegt, ist sie in der Pensionskasse, mit dem minimalen koordinierten Lohn von CHF 3’780. Abzüge: AHV/IV/EO {chf(k24['ahv'])}, ALV {chf(k24['alv'])}, NBU {chf(k24['nbu'])}, BVG {chf(k24['bvg'])}. Netto: <b>{chf(k24['net'])}</b>. Arbeitet sie weniger als 8 Stunden pro Woche bei diesem Arbeitgeber, fällt die NBU weg; dann muss sie sich selbst gegen Freizeitunfälle versichern, meist über die Krankenkasse.</p>

<h2 id="2027">Was ändert sich am 1. Januar 2027?</h2>
<p>Für die meisten wenig. Die AHV-Maximalrente steigt von CHF 2’520 auf CHF 2’560 pro Monat, und daran hängen die BVG-Grenzbeträge. Der Koordinationsabzug steigt auf CHF 26’880. Dadurch sinkt der koordinierte Lohn um CHF 420, und der BVG-Abzug wird minim kleiner.</p>
<p>Bei CHF 90’000 und 40 Jahren steigt das Netto von {chf(D['net'])} auf {chf(d9_7['net'])}, ein Plus von {chf(d9_7['net'] - D['net'])} im Jahr. Bei CHF 60’000 sind es {chf(d7['net'] - d6['net'])}. Wer über CHF 92’160 verdient, spürt das Gegenteil: Die obere Limite steigt mit, der maximale koordinierte Lohn wächst auf CHF 65’280, und der BVG-Abzug nimmt bei 35 bis 44 Jahren um {chf(bn(120000, y=2027)['bvg'] - bn(120000)['bvg'])} zu.</p>
<p>Auch die Eintrittsschwelle steigt, auf CHF 23’040. Wer 2027 zwischen CHF 22’680 und CHF 23’040 verdient, fällt nach Gesetz aus der obligatorischen Pensionskasse. Und der Mindestzinssatz auf dem BVG-Guthaben steigt von 1,25 % auf 2 %. Das verändert Ihren Lohn nicht, aber Ihr Altersguthaben wächst schneller.</p>

<h2 id="nbu">NBU: warum Ihr Satz anders ist</h2>
<p>Die Unfallversicherung hat zwei Teile. Berufsunfälle (BU) zahlt immer der Arbeitgeber. Die Nichtberufsunfallversicherung (NBU), also Unfälle in der Freizeit, zahlen grundsätzlich die Angestellten über den Lohnabzug. Jeder Versicherer, ob Suva oder eine private Gesellschaft, hat eigene Prämien je nach Branche und Risiko. Einen einheitlichen Satz gibt es nicht. Manche Arbeitgeber übernehmen die NBU ganz oder teilweise; dann steht auf Ihrer Abrechnung ein kleinerer oder gar kein Abzug.</p>
<p>Wichtig für Teilzeitangestellte: Wer bei einem Arbeitgeber weniger als 8 Stunden pro Woche arbeitet, ist dort nicht gegen Freizeitunfälle versichert. Im Rechner tragen Sie dann 0 ein. Die Unfalldeckung muss dann bei der Krankenkasse eingeschlossen sein.</p>

<h2 id="steuern">Und die Steuern?</h2>
<p>Die Einkommenssteuer hängt von Kanton, Gemeinde, Zivilstand, Kindern und Abzügen ab. Zwischen Zug und Genf liegen bei gleichem Lohn Welten. Deshalb rechnet dieses Tool bewusst nur bis zum Nettolohn vor Steuern. Für eine Schätzung der Steuer bietet die Eidgenössische Steuerverwaltung einen eigenen Steuerrechner an.</p>
<p>Wer keine Niederlassungsbewilligung C hat und nicht mit einer Schweizerin, einem Schweizer oder einer Person mit C-Ausweis verheiratet ist, zahlt in der Regel <b>Quellensteuer</b>. Der Arbeitgeber zieht sie jeden Monat direkt vom Lohn ab, nach einem Tarif des Wohnkantons. Im Kanton Zürich gilt zum Beispiel: Ab CHF 120’000 Bruttolohn im Jahr folgt zwingend eine nachträgliche ordentliche Veranlagung, also eine normale Steuererklärung. Wer darunter liegt und Abzüge wie Säule 3a geltend machen will, kann das bis 31. März des Folgejahres beantragen.</p>

<h2 id="13">13. Monatslohn: brutto durch 13 teilen</h2>
<p>Viele Arbeitsverträge in der Schweiz nennen einen Monatslohn «× 13». Für die Abzüge spielt das keine Rolle: AHV, ALV und BVG werden auf den Jahreslohn gerechnet. Geben Sie im Rechner also den Jahresbetrag inklusive 13. Lohn ein und wählen Sie «13». Bei CHF 90’000 sind das {chf(D['net'] / 13)} netto pro Monat plus ein 13. Lohn in gleicher Höhe, statt {chf(D['net'] / 12)} in zwölf Raten. Im Jahr ist es dasselbe Geld.</p>
<p>Beim BVG-Abzug kann es Unterschiede geben, weil manche Kassen den 13. Lohn nicht versichern. Der Bonus wird bei der AHV immer abgerechnet; ob die Pensionskasse ihn einbezieht, steht im Reglement.</p>

<h2 id="wenn">Was ändert sich, wenn…</h2>
<ul>
<li><b>…ich CHF 5’000 mehr Lohn bekomme?</b> Bei CHF 90’000 auf CHF 95’000 (Alter 35–44) steigen die Abzüge um {chf(bn(95000)['ab'] - D['ab'])}. Netto bleiben {chf(bn(95000)['net'] - D['net'])} mehr, vor Steuern. Weil Sie die obere BVG-Limite überschreiten, wächst der BVG-Abzug nur noch wenig.</li>
<li><b>…ich nächstes Jahr 45 werde?</b> Die Altersgutschrift springt von 10 auf 15 %. Bei CHF 90’000 kostet das {chf(bn(90000, .075)['bvg'] - D['bvg'])} netto im Jahr, dafür wächst das Altersguthaben schneller.</li>
<li><b>…mein Lohn über CHF 148’200 steigt?</b> ALV und NBU bleiben gleich. Zwischen CHF 150’000 und CHF 200’000 wachsen nur noch die AHV/IV/EO-Abzüge, im Beispiel von {chf(L150['ahv'])} auf {chf(L200['ahv'])}.</li>
<li><b>…ich 2027 mit gleichem Lohn weiterarbeite?</b> Bis CHF 90’000 bleibt etwas mehr übrig, darüber etwas weniger. Es geht um wenige Dutzend Franken im Jahr.</li>
</ul>
'''

FAQ = [
    ('Wie viel netto bleibt von CHF 90’000 brutto?',
     f'Im Alter von 35 bis 44, mit NBU 1 % und BVG-Minimum: {chf(D["net"])} im Jahr oder {chf(D["net"] / 12)} pro Monat bei 12 Löhnen. Die Abzüge sind AHV/IV/EO {chf(D["ahv"])}, ALV {chf(D["alv"])}, NBU {chf(D["nbu"])} und BVG {chf(D["bvg"])}. Steuern kommen noch dazu.'),
    ('Wie viel Prozent wird vom Bruttolohn abgezogen?',
     f'Ohne Steuern meist zwischen 8 und 12 %. AHV/IV/EO 5,3 % und ALV 1,1 % sind fix, dazu kommen NBU und Pensionskasse. Bei CHF 90’000 und 40 Jahren sind es {pc(D["p"])}, mit einer grosszügigen Pensionskasse auch deutlich mehr.'),
    ('Wie hoch ist der AHV-Abzug 2026?',
     '5,3 % vom Bruttolohn für AHV, IV und EO zusammen. Der Arbeitgeber zahlt noch einmal gleich viel. Eine Obergrenze gibt es nicht.'),
    ('Bis zu welchem Lohn zahlt man ALV?',
     'Bis CHF 148’200 im Jahr, das sind CHF 12’350 pro Monat. Darauf zahlen Sie 1,1 %. Auf dem Lohn darüber wird kein ALV-Beitrag abgezogen.'),
    ('Wie hoch ist der Koordinationsabzug 2026 und 2027?',
     '2026 CHF 26’460, ab 2027 CHF 26’880. Die Eintrittsschwelle steigt von CHF 22’680 auf CHF 23’040, die obere Limite von CHF 90’720 auf CHF 92’160.'),
    ('Werden die Lohnabzüge 2027 höher?',
     'Die Sätze für AHV/IV/EO (5,3 %) und ALV (1,1 %) bleiben 2027 gleich. Es ändern nur die BVG-Grenzbeträge. Bis rund CHF 90’000 Lohn wird der BVG-Abzug dadurch etwas kleiner, darüber etwas grösser.'),
    ('Wer zahlt die NBU-Prämie?',
     'Grundsätzlich die Angestellten, sie wird vom Lohn abgezogen. Die Höhe legt der Unfallversicherer fest. Manche Arbeitgeber übernehmen sie. Wer weniger als 8 Stunden pro Woche arbeitet, ist über diesen Arbeitgeber nicht gegen Freizeitunfälle versichert.'),
    ('Warum ist mein BVG-Abzug höher als im Rechner?',
     'Der Rechner zeigt nur das gesetzliche Minimum. Viele Pensionskassen versichern mehr Lohn, haben einen tieferen Koordinationsabzug oder verlangen zusätzlich Risikobeiträge. Massgebend ist Ihr Vorsorgeausweis.'),
    ('Wird die Quellensteuer auch abgezogen?',
     'Nur wenn Sie quellensteuerpflichtig sind, meist ausländische Angestellte ohne C-Bewilligung. Der Tarif hängt vom Kanton ab und ist hier nicht eingerechnet. Alle anderen zahlen die Steuern separat über die Steuererklärung.'),
    ('Muss man unter 25 in die Pensionskasse einzahlen?',
     'Fürs Alter wird nach Gesetz erst ab 25 gespart. Davor erheben viele Kassen einen kleinen Beitrag für die Risiken Tod und Invalidität, sobald der Lohn über der Eintrittsschwelle liegt.'),
]

SRC = (f'<p class="note">Quellen (geprüft am {CHK}): '
       '<a href="https://faq.bsv.admin.ch/de/alters-und-hinterlassenenversicherung-ahv/ahv-beitragspflicht/wie-hoch-sind-meine-beitraege" rel="nofollow">BSV – Wie hoch sind meine Beiträge?</a>; '
       '<a href="https://www.bsv.admin.ch/dam/bsv/de/dokumente/ahv/uebersichten/renten-und-beitraege-20260101.pdf.download.pdf/renten-und-beitraege-20260101.pdf" rel="nofollow">BSV – Renten und Beiträge ab 1.1.2026</a>; '
       '<a href="https://www.bsv.admin.ch/de/newnsb/BqB41FVYi5FB" rel="nofollow">Bundesrat/BSV – Anpassungen per 1.1.2027 (2.10.2026)</a>; '
       '<a href="https://www.bsv.admin.ch/dam/de/sd-web/3jZGqTLgADbl/BPP_Zahlen_85_2026.pdf" rel="nofollow">BSV – Kennzahlen berufliche Vorsorge</a>; '
       '<a href="https://www.bsv.admin.ch/dam/bsv/de/dokumente/bv/merkblaetter/die_berufliche_vorsorgenachder1bvgrevision.pdf.download.pdf/die_berufliche_vorsorgenachder1bvgrevision.pdf" rel="nofollow">BSV – Merkblatt Die berufliche Vorsorge</a>; '
       '<a href="https://www.bsv.admin.ch/de/umsetzung-13-ahv-rente" rel="nofollow">BSV – Umsetzung 13. AHV-Rente</a>; '
       '<a href="https://www.bag.admin.ch/de/unfallversicherung-praemien" rel="nofollow">BAG – Unfallversicherung: Prämien</a>; '
       '<a href="https://www.suva.ch/de-ch/versicherung/unfallversicherung/unfallversicherung-uvg/unfallversicherung-wer-ist-versichert" rel="nofollow">Suva – Wer ist versichert</a>; '
       '<a href="https://www.zh.ch/de/steuern-finanzen/steuern/quellensteuer/Quellensteuerpflichtige-Personen.html" rel="nofollow">Kanton Zürich – Quellensteuerpflichtige Personen</a>. '
       'Beispiele mit der Formel dieses Rechners berechnet. Unverbindliche Schätzung; massgebend sind Ihre Lohnabrechnung und Ihr Vorsorgeausweis.</p>')

ART += '<h2 id="faq" style="margin-top:22px">Häufige Fragen</h2>' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + SRC

TITLE = 'Brutto-Netto-Rechner Schweiz 2026/2027 – Lohnabzüge AHV, ALV, BVG'
DESC = 'Nettolohn Schweiz 2026 und 2027: AHV/IV/EO 5,3 %, ALV 1,1 % bis CHF 148’200, NBU und BVG nach Alter. Tabelle von CHF 30’000 bis 200’000 und Beispiele.'

if __name__ == '__main__':
    out = build(P, TITLE, DESC, ART, FAQ, form=form, calc=calc)
    add_top(out, [('Von', 'Hong Life Rechner'), ('Geprüft', CHK), ('Quellen', 'BSV, BAG, Suva, Kanton Zürich')],
            [('form', 'Rechner'), ('lohnzettel', 'Beispiel CHF 90’000'), ('saetze', 'Abzüge 2026/2027'), ('tabelle', 'Netto nach Lohn'),
             ('bvg', 'Koordinierter Lohn'), ('alter', 'Abzug nach Alter'), ('beispiele', 'Vier Lohnabrechnungen'),
             ('2027', 'Neu ab 2027'), ('nbu', 'NBU'), ('steuern', 'Steuern und Quellensteuer'), ('13', '13. Monatslohn'),
             ('wenn', 'Was ändert sich, wenn…'), ('faq', 'Häufige Fragen')],
            toc_title='Auf dieser Seite', views=('#netto-tabelle', 'de'))
    print(out)
