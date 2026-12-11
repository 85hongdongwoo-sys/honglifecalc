"""Österreich – Brutto-Netto-Rechner 2026 (Angestellte, 14 Gehälter), angereichert am 11.12.2026.
Beispiele mit der Formel des Rechners berechnet (in Python nachgebaut: netto()).

Rechner korrigiert / erweitert (Input-ID m bleibt):
- Werbungskostenpauschale 132 € pro Jahr fehlte (ist laut BMF in den Lohnsteuertabellen eingerechnet).
- Reduzierter AV-Beitrag für kleine Einkommen fehlte (0 / 1 / 2 % bis 2.225 / 2.427 / 2.630 €), auch beim 13./14.
- Geringfügigkeitsgrenze (551,10 €) fehlte: darunter kein DN-Anteil an der SV.
- Freigrenze für sonstige Bezüge (Jahressechstel bis 2.615 € -> keine Lohnsteuer auf 13./14.) fehlte.
- 6 % galt unbegrenzt; jetzt Stufen 620 € frei, 24.380 € zu 6 %, 25.000 € zu 27 %, 33.333 € zu 35,75 %.
- Neu: Wohnbauförderung Wien 0,75 % DN (ab 1.1.2026), Familienbonus Plus (E 30), Wahl 14 oder 12 Gehälter.

Offizielle Quellen, geprüft am 11. Dezember 2026:
- usp.gv.at Tarifstufen + bmf.gv.at Steuertarif: Stufen 2026 (13.539 / 21.992 / 36.458 / 70.365 / 104.859 / 1 Mio.,
  0-20-30-40-48-50-55 %), 2025-Stufen zum Vergleich, Anhebung um 1,7333 % = zwei Drittel der Inflationsrate 2,6 %,
  55 % befristet bis 2029.
- usp.gv.at Steuerabsetzbeträge: Verkehrsabsetzbetrag 496 € (2025: 487 €), erhöht 853 € bis 15.069 € (mit Pendlerpauschale),
  Zuschlag 804 € bis 19.761 €, Einschleifung bis 30.259 €, nur in der Veranlagung; Familienbonus Plus 2.000,16 € / 700,08 €;
  Kindermehrbetrag 700 €; Pendlereuro 6 € je km ab 2026; Kinderabsetzbetrag 70,90 € 2025-2027 unverändert.
- sozialversicherung.at „Beitragsrechtliche Werte in der Sozialversicherung 2026“: Geringfügigkeitsgrenze 551,10 € (Aufwertung
  2026 ausgesetzt, § 810 Abs. 3 ASVG); HBGL 231 € täglich, 6.930 € monatlich, 13.860 € Sonderzahlungen jährlich;
  DN-Anteile KV 3,87 %, PV 10,25 %, AV 2,95 %, gesamt 18,07 % inkl. AK-Umlage 0,5 % und WBF 0,5 %; AV-Minderung § 2a AMPFG
  bis 2.225 € 0 %, bis 2.427 € 1 %, bis 2.630 € 2 %; WBF Wien ab 1.1.2026 1,5 % (je 0,75 %); Aufwertungszahl 1,073.
- ris.bka.gv.at § 2a AMPFG: Minderung des DN-Anteils, jährliche Aufwertung der Grenzbeträge, Lehrlinge (Abs. 6).
- ris.bka.gv.at § 67 EStG: 620 € Freibetrag, 6 %, Jahressechstel, Freigrenze (Text).
- BMF „Das Steuerbuch 2026“: 13./14.: 620 € frei, 24.380 € zu 6 %, 25.000 € zu 27 %, 33.333 € zu 35,75 %; Sechstel = laufende
  Bezüge x 2 / abgelaufene Monate; Freigrenze 2.615 € (2026, 2025: 2.570 €); Werbungskostenpauschale 132 € in den
  Lohnsteuertabellen eingerechnet; Familienbonus Plus über Formular E 30 beim Dienstgeber, 166,68 € / 58,34 € im Monat,
  Aufteilung zwischen Eltern; Antrag zusätzlich in der Arbeitnehmerveranlagung (L 1k).
Nicht übernommen (heute nicht amtlich prüfbar): Höchstbeträge der SV-Rückerstattung 2026, eigene Regel des § 2a AMPFG für
Sonderzahlungen (der Rechner nimmt dieselbe Staffel je Sonderzahlung; bei 14 gleichen Gehältern identisch), Pendlerpauschale-Beträge.
Seite oegk.at (AV bei geringem Einkommen) konnte nicht geladen werden.
"""
import sys; sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/at/brutto-netto-rechner.html'
CHK = '11. Dezember 2026'

T = [(13539, 0), (21992, .2), (36458, .3), (70365, .4), (104859, .48), (1000000, .5), (float('inf'), .55)]
SZB = [(620, 0), (25000, .06), (50000, .27), (83333, .3575), (float('inf'), .5)]


def prog(x, B):
    t, lo = 0.0, 0.0
    for hi, r in B:
        if x > lo: t += (min(x, hi) - lo) * r
        lo = hi
    return max(0.0, t)


def av(m):
    return 0 if m <= 2225 else .01 if m <= 2427 else .02 if m <= 2630 else .0295


def netto(m, n=14, wien=False, u=0, o=0, a=1.0):
    ger = m <= 551.10
    rl = 0 if ger else .0387 + .1025 + av(m) + .005 + (.0075 if wien else .005)
    rs = 0 if ger else .0387 + .1025 + av(m)
    svl = min(m, 6930) * rl
    base = max(0, 12 * (m - svl) - 132)
    tarif = prog(base, T)
    fb = (u * 2000.16 + o * 700.08) * a
    lst = max(0, tarif - 496 - fb)
    k = n - 12
    sz = k * m
    svz = min(sz, 13860) * rs
    sech = 2 * m
    if k == 0 or sech <= 2615:
        lsz = 0
    else:
        lsz = prog(sz - svz, SZB)
    netm = m - svl - lst / 12
    return dict(m=m, svl=svl, rl=rl, base=base, tarif=tarif, lst=lst, lstm=lst / 12, netm=netm, sz=sz, svz=svz, lsz=lsz,
                szn=(sz - svz - lsz) / k if k else 0, nety=12 * netm + sz - svz - lsz, bruttoy=n * m, fb=fb)


def e(x, d=2):
    s = f"{x:,.{d}f}".replace(',', 'X').replace('.', ',').replace('X', '.')
    return '€ ' + s


def p(x):
    return f"{x * 100:.2f}".replace('.', ',') + ' %'


AMTS = [1300, 2000, 2500, 3000, 3500, 4000, 5000, 7500]
R = {a: netto(a) for a in AMTS}
R35 = R[3500]
assert abs(R35['netm'] - 2460.83) < 0.02, R35['netm']
W35 = netto(3500, wien=True)
FB35 = netto(3500, u=2)
FBH = netto(3500, u=2, a=.5)
N12 = netto(3500 * 14 / 12, n=12)
R24 = netto(2400); R26 = netto(2600); R27 = netto(2700)
R12 = netto(1300); R13 = netto(1310)
G550 = netto(550)

ex_rows = []
for a in AMTS:
    r = R[a]
    ex_rows.append([e(a, 0), e(r['svl']), e(r['lstm']), '<b>' + e(r['netm']) + '</b>', e(r['szn']), e(r['nety'], 0),
                    p(r['nety'] / r['bruttoy'])])

form = '''<form class="card" id="form" onsubmit="return false"><h2>Ihre Angaben</h2><label class="f"><span>Bruttogehalt pro Monat (€)</span><input id="m" inputmode="decimal" value="3.500"><small>Laufendes Gehalt laut Dienstvertrag, ohne 13. und 14.</small></label><label class="f"><span>Gehälter pro Jahr</span><select id="g"><option value="14" selected>14 (mit Urlaubs- und Weihnachtsgeld)</option><option value="12">12 (keine Sonderzahlungen)</option></select></label><label class="f"><span>Bundesland</span><select id="w"><option value="0" selected>Burgenland, Kärnten, NÖ, OÖ, Salzburg, Steiermark, Tirol, Vorarlberg</option><option value="1">Wien (Wohnbauförderung 0,75 % ab 2026)</option></select></label><label class="f"><span>Familienbonus Plus: Kinder unter 18</span><input id="u" inputmode="decimal" value="0"></label><label class="f"><span>Familienbonus Plus: Kinder ab 18 mit Familienbeihilfe</span><input id="o" inputmode="decimal" value="0"></label><label class="f"><span>Familienbonus beantragt</span><select id="a"><option value="1" selected>zur Gänze (100 %)</option><option value=".5">zur Hälfte (50 %, Teilung mit dem anderen Elternteil)</option></select><small>Wirkt in der Lohnverrechnung nur mit Formular E 30 beim Dienstgeber.</small></label></form>'''

calc = '''function calc(){const m=num('m'),n=$('g')&&$('g').value==='12'?12:14,wi=$('w')&&$('w').value==='1',u=Math.max(0,Math.round(num('u'))),o=Math.max(0,Math.round(num('o'))),a=$('a')?+$('a').value:1;
 if(m<=0)return big('Netto pro Monat','—','Bitte Bruttogehalt eingeben');
 const ger=m<=551.10,avr=m<=2225?0:m<=2427?.01:m<=2630?.02:.0295,rl=ger?0:.0387+.1025+avr+.005+(wi?.0075:.005),rs=ger?0:.0387+.1025+avr;
 const svl=Math.min(m,6930)*rl,base=Math.max(0,12*(m-svl)-132),tarif=prog(base,T),fb=(u*2000.16+o*700.08)*a,lst=Math.max(0,tarif-496-fb);
 const k=n-12,sz=k*m,svz=Math.min(sz,13860)*rs,sech=2*m,lsz=(k===0||sech<=2615)?0:prog(sz-svz,[[620,0],[25000,.06],[50000,.27],[83333,.3575],[Infinity,.5]]);
 const netm=m-svl-lst/12,nety=12*netm+sz-svz-lsz;
 const ng=x=>x>0.004?mf(-x,2):mf(0,2),rows=[['Sozialversicherung ('+pc(rl,2)+(m>6930?', gedeckelt bei € 6.930':'')+')',ng(svl),'neg'],['Lohnsteuer pro Monat',ng(lst/12),'neg']];
 if(fb>0)rows.push(['davon Familienbonus Plus berücksichtigt',mf(Math.min(fb,Math.max(0,tarif-496))/12,2)+' / Monat']);
 if(k)rows.push(['13. und 14. Gehalt: SV ('+pc(rs,2)+')',ng(svz),'neg'],['13. und 14. Gehalt: Lohnsteuer',ng(lsz),'neg']);
 rows.push(['Brutto pro Jahr ('+n+' Gehälter)',mf(n*m,2)],['Netto pro Jahr',mf(nety,2),'t']);
 const sub=k?'13./14. Gehalt je '+mf((sz-svz-lsz)/k,2)+' netto':'12 Gehälter, keine Sonderzahlungen';
 return big('Netto pro Monat',mf(netm,2),sub)+kv(rows)+(ger?'<p class="note">Unter der Geringfügigkeitsgrenze von € 551,10 zahlen Sie keine eigenen SV-Beiträge (nur Unfallversicherung durch den Dienstgeber). Bei mehreren Jobs kann die SV nachträglich vorgeschrieben werden.</p>':'')+'<p class="note">Werte 2026: Lohnsteuertarif, Verkehrsabsetzbetrag € 496, Werbungskostenpauschale € 132, SV-Sätze der ÖGK. Ohne Pendlerpauschale, Alleinverdiener-/Alleinerzieherabsetzbetrag und Arbeitnehmerveranlagung.</p>'}'''

FAQ = [
    ("Wie viel netto sind € 3.500 brutto in Österreich 2026?",
     f"Ohne Familienbonus bleiben rund <b>{e(R35['netm'])}</b> netto im Monat. Das 13. und das 14. Gehalt bringen jeweils etwa {e(R35['szn'])} netto, weil sie viel niedriger besteuert werden. Aufs Jahr sind das {e(R35['nety'], 0)} netto von {e(49000, 0)} brutto."),
    ("Warum ist das 13. Gehalt netto höher als das normale Monatsgehalt?",
     "Weil für Urlaubs- und Weihnachtsgeld ein fester Steuersatz von 6 % gilt, nachdem € 620 im Jahr steuerfrei bleiben. Das laufende Gehalt zahlt dagegen den normalen Tarif mit 20 bis 55 %. Die Sozialversicherung ist beim 13./14. ebenfalls etwas niedriger, weil keine AK-Umlage und keine Wohnbauförderung anfallen."),
    ("Wie hoch ist die Sozialversicherung für Dienstnehmer 2026?",
     "18,07 % vom Bruttogehalt bis zur Höchstbeitragsgrundlage von € 6.930 im Monat: 3,87 % Kranken-, 10,25 % Pensions-, 2,95 % Arbeitslosenversicherung, 0,5 % Arbeiterkammerumlage und 0,5 % Wohnbauförderung. In Wien sind es 2026 wegen der höheren Wohnbauförderung 18,32 %. Vom 13. und 14. Gehalt werden 17,07 % abgezogen."),
    ("Ab welchem Einkommen zahlt man in Österreich Lohnsteuer?",
     f"Die ersten € 13.539 im Jahr sind 2026 steuerfrei. Dazu kommen der Verkehrsabsetzbetrag (€ 496) und die Werbungskostenpauschale (€ 132). Laut Rechner fällt auf das laufende Gehalt erst ab rund {e(1586, 0)} brutto im Monat überhaupt Lohnsteuer an; bei {e(1500, 0)} brutto sind es € 0. Auf 13. und 14. zahlt man schon ab € 1.307,51 die 6 %."),
    ("Was ist die Geringfügigkeitsgrenze 2026?",
     "€ 551,10 im Monat. Sie wurde für 2026 nicht erhöht, ausnahmsweise. Wer nicht mehr verdient, zahlt keine eigenen Beiträge zur Kranken-, Pensions- und Arbeitslosenversicherung. Man kann sich aber freiwillig selbst versichern."),
    ("Gilt der reduzierte Arbeitslosenversicherungsbeitrag automatisch?",
     "Ja, der Dienstgeber muss ihn in der Lohnverrechnung abziehen. 2026 zahlen Sie bis € 2.225 brutto im Monat 0 % statt 2,95 %, bis € 2.427 nur 1 % und bis € 2.630 nur 2 %. Für Lehrlinge mit Lehrbeginn ab 2016 gibt es eine eigene Regel."),
    ("Wie wirkt der Familienbonus Plus auf mein Nettogehalt?",
     f"Er zieht bis zu € 166,68 pro Kind unter 18 direkt von der Lohnsteuer ab, aber nur bis die Steuer null ist. Bei € 3.500 brutto und zwei Kindern steigt das Netto von {e(R35['netm'])} auf {e(FB35['netm'])}. Damit der Dienstgeber ihn laufend berücksichtigt, geben Sie ihm das Formular E 30."),
    ("Was ist die Sechstelregelung?",
     "Begünstigt besteuert wird nur ein Sechstel der laufenden Bezüge eines Jahres. Bei 12 gleichen Monatsgehältern sind das genau zwei Monatsgehälter, also das 13. und 14. Was darüber hinausgeht, etwa eine Prämie zusätzlich, wird wie ein normales Gehalt nach Tarif besteuert."),
    ("Bekomme ich mit der Arbeitnehmerveranlagung Geld zurück?",
     "Oft ja. Wer nicht das ganze Jahr gleich viel verdient hat, Werbungskosten über € 132 hat, Kinder hat oder pendelt, bekommt häufig etwas zurück. Bei kleinen Einkommen gibt es zusätzlich den Zuschlag zum Verkehrsabsetzbetrag (bis € 804) und eine teilweise Rückerstattung der Sozialversicherung. Das geht nur über die Veranlagung, nicht über die Lohnverrechnung."),
    ("Ist ein All-in-Gehalt mit 12 Zahlungen schlechter?",
     f"Bei gleichem Jahresbrutto ja, steuerlich. Wer € 49.000 brutto in 12 Teilen bekommt, erhält {e(N12['nety'], 0)} netto im Jahr. Mit 14 Teilen zu € 3.500 sind es {e(R35['nety'], 0)}. Der Unterschied ist der Steuervorteil von 13. und 14. In der Praxis zahlen aber auch All-in-Verträge meist 14 Mal aus."),
]

summary = (f'<p><b>Kurz gesagt:</b> 2026 bleiben in Österreich von <b>€ 3.500 brutto</b> im Monat rund <b>{e(R35["netm"])} netto</b>, '
           f'das 13. und 14. Gehalt bringen je etwa {e(R35["szn"])}. Dienstnehmer zahlen 18,07 % Sozialversicherung, '
           'die ersten € 13.539 Jahreseinkommen sind steuerfrei, und Urlaubs- und Weihnachtsgeld kosten nach € 620 Freibetrag nur 6 % Lohnsteuer.</p>')

art = summary + f'''
<h2 id="ergebnis">Netto bei üblichen Gehältern 2026</h2>
<p>Die Tabelle zeigt Angestellte mit 14 Gehältern, außerhalb von Wien, ohne Kinder und ohne Pendlerpauschale. Alle Zahlen kommen aus dem Rechner oben. „Netto 13./14.“ ist der Betrag, der im Juni und im November jeweils zusätzlich überwiesen wird (je nach Kollektivvertrag auch zu anderen Terminen).</p>
<div id="ex-table">{table(['Brutto / Monat', 'Sozialversicherung', 'Lohnsteuer', 'Netto / Monat', 'Netto 13./14. je', 'Netto / Jahr', 'Netto-Quote'], ex_rows)}</div>
<p>Bei € 1.300 brutto zahlt man nur Sozialversicherung und keine Lohnsteuer, und auch die SV ist wegen des reduzierten Arbeitslosenversicherungsbeitrags kleiner. Über € 2.630 gilt der volle Satz von 18,07 %. Bei € 7.500 greift die Höchstbeitragsgrundlage: Sozialversicherung zahlt man nur von € 6.930, der Rest ist beitragsfrei. Dafür liegt man mit dem letzten Euro schon in der 48-%-Stufe.</p>

<h2 id="so-rechnet">So wird aus Brutto Netto</h2>
<p>Ein Beispiel mit echten Zahlen, bevor die Regeln kommen. Sie verdienen € 3.500 brutto im Monat.</p>
<ol>
<li>Sozialversicherung: 18,07 % von € 3.500 = <b>{e(R35['svl'])}</b>.</li>
<li>Was übrig bleibt, mal 12 Monate: {e(12 * (3500 - R35['svl']))}. Davon geht die Werbungskostenpauschale von € 132 weg. Das ist die Bemessungsgrundlage: {e(R35['base'])}.</li>
<li>Tarif 2026: Die ersten € 13.539 kosten nichts, bis € 21.992 zahlt man 20 %, der Rest bis € 36.458 kostet 30 %. Das ergibt {e(R35['tarif'])} im Jahr.</li>
<li>Minus Verkehrsabsetzbetrag € 496: {e(R35['lst'])} Lohnsteuer im Jahr, also <b>{e(R35['lstm'])}</b> pro Monat.</li>
<li>Netto: € 3.500 − {e(R35['svl'])} − {e(R35['lstm'])} = <b>{e(R35['netm'])}</b>.</li>
</ol>
<p>Das Wort <i>Absetzbetrag</i> ist wichtig: Er wird nicht vom Einkommen, sondern direkt von der fertigen Steuer abgezogen. Der Verkehrsabsetzbetrag steht jedem Dienstnehmer zu, als Ausgleich für den Weg zur Arbeit, auch wenn man zu Fuß geht.</p>
<p>Die Lohnverrechnung rechnet jedes Monat so, als würde man das ganze Jahr gleich viel verdienen. Ändert sich das Gehalt unterm Jahr, passt die Steuer am Ende nicht ganz. Das gleicht die Arbeitnehmerveranlagung aus, die man über FinanzOnline macht.</p>

<h2 id="tarif">Lohnsteuertarif 2026</h2>
<p>Seit 2023 werden die Tarifstufen jedes Jahr an die Inflation angepasst, damit Gehaltserhöhungen nicht nur durch die höhere Stufe aufgefressen werden (kalte Progression). Für 2026 lag die maßgebliche Inflation bei 2,6 %. Die Grenzen wurden um zwei Drittel davon angehoben, also um 1,7333 %. Das letzte Drittel wird nicht automatisch weitergegeben, sondern von der Regierung eigens verteilt.</p>
{table(['Jahreseinkommen 2026', 'Steuersatz', 'Zum Vergleich 2025'], [
    ['bis € 13.539', '0 %', 'bis € 13.308'],
    ['€ 13.539 bis € 21.992', '20 %', 'bis € 21.617'],
    ['€ 21.992 bis € 36.458', '30 %', 'bis € 35.836'],
    ['€ 36.458 bis € 70.365', '40 %', 'bis € 69.166'],
    ['€ 70.365 bis € 104.859', '48 %', 'bis € 103.072'],
    ['€ 104.859 bis € 1 Mio.', '50 %', 'bis € 1 Mio.'],
    ['über € 1 Mio.', '55 % (befristet bis 2029)', '55 %'],
])}
<p>Der Steuersatz gilt nur für den Teil des Einkommens in der jeweiligen Stufe. Wer € 40.000 im Jahr versteuert, zahlt also nicht 40 % auf alles, sondern 40 % nur auf die letzten € 3.542.</p>
<p>Nicht alles wurde 2026 erhöht. Der Kinderabsetzbetrag bleibt von 2025 bis 2027 bei € 70,90 im Monat, der Familienbonus Plus bei € 2.000,16 im Jahr. Der Verkehrsabsetzbetrag stieg von € 487 auf € 496.</p>

<h2 id="sv">Sozialversicherung: was Dienstnehmer 2026 zahlen</h2>
{table(['Beitrag', 'Laufendes Gehalt', '13./14. Gehalt'], [
    ['Krankenversicherung', '3,87 %', '3,87 %'],
    ['Pensionsversicherung', '10,25 %', '10,25 %'],
    ['Arbeitslosenversicherung', '2,95 % (bei kleinem Einkommen 0 bis 2 %)', '2,95 % (Rechner: gleiche Staffel)'],
    ['Arbeiterkammerumlage', '0,5 %', '—'],
    ['Wohnbauförderung', '0,5 % (Wien: 0,75 %)', '—'],
    ['<b>Summe</b>', '<b>18,07 %</b> (Wien: 18,32 %)', '<b>17,07 %</b>'],
    ['Höchstbeitragsgrundlage', '€ 6.930 im Monat (€ 231 am Tag)', '€ 13.860 im Jahr'],
    ['Geringfügigkeitsgrenze', '€ 551,10 im Monat', ''],
])}
<p>Die <i>Höchstbeitragsgrundlage</i> ist eine Obergrenze: Von dem Teil des Gehalts darüber werden keine Beiträge mehr abgezogen. Wer € 9.000 im Monat verdient, zahlt dieselbe Sozialversicherung wie jemand mit € 6.930.</p>
<p>Neu ab Jänner 2026 ist der höhere Wohnbauförderungsbeitrag in Wien: 1,5 % statt 1 %, je zur Hälfte von Dienstnehmer und Dienstgeber. Bei € 3.500 brutto kostet das {e(W35['svl'] - R35['svl'])} im Monat mehr Sozialversicherung; weil die SV die Steuer senkt, bleibt netto ein Minus von {e(R35['netm'] - W35['netm'])}.</p>

<h3>Kleines Einkommen: weniger Arbeitslosenversicherung</h3>
<p>Bis € 2.225 brutto im Monat zahlen Dienstnehmer 2026 keinen Beitrag zur Arbeitslosenversicherung. Darüber gibt es zwei Zwischenstufen, damit der Sprung nicht zu hart ist.</p>
{table(['Brutto im Monat 2026', 'AV-Anteil', 'SV gesamt', 'Netto laut Rechner'], [
    ['bis € 2.225', '0 %', '15,12 %', f"{e(netto(2200)['netm'])} bei € 2.200"],
    ['€ 2.225,01 bis € 2.427', '1 %', '16,12 %', f"{e(R24['netm'])} bei € 2.400"],
    ['€ 2.427,01 bis € 2.630', '2 %', '17,12 %', f"{e(R26['netm'])} bei € 2.600"],
    ['über € 2.630', '2,95 %', '18,07 %', f"{e(R27['netm'])} bei € 2.700"],
])}
<p>Man sieht: Zwischen € 2.600 und € 2.700 brutto bleibt netto weniger als die halben € 100 übrig, weil hier gleichzeitig Steuer und der volle AV-Satz greifen. Wer gerade über einer Grenze liegt, verliert trotzdem nie Geld durch eine Erhöhung, er behält nur weniger davon.</p>

<h2 id="sonderzahlungen">Urlaubs- und Weihnachtsgeld: das 13. und 14. Gehalt</h2>
<p>Kein Gesetz schreibt Urlaubszuschuss und Weihnachtsremuneration vor. Fast alle Kollektivverträge tun es aber, meist je ein volles Monatsgehalt. Steuerlich heißen sie <i>sonstige Bezüge</i>, und dafür gilt § 67 EStG:</p>
{table(['Teil der Sonderzahlungen im Jahr (nach SV)', 'Lohnsteuer'], [
    ['die ersten € 620', '0 %'],
    ['die nächsten € 24.380', '6 %'],
    ['die nächsten € 25.000', '27 %'],
    ['die nächsten € 33.333', '35,75 %'],
    ['Jahressechstel höchstens € 2.615 (Freigrenze 2026)', 'gar keine Lohnsteuer'],
])}
<p>Für die allermeisten bleibt es also bei 6 %. Bei € 3.500 Monatsgehalt sind 13. und 14. zusammen € 7.000. Davon gehen 17,07 % Sozialversicherung ab ({e(R35['svz'])}), dann € 620 Freibetrag. Auf die restlichen {e(7000 - R35['svz'] - 620)} fallen 6 %, das sind {e(R35['lsz'])}. Pro Sonderzahlung bleiben <b>{e(R35['szn'])}</b> netto. Zum Vergleich: Das normale Monatsgehalt bringt nur {e(R35['netm'])}.</p>
<h3>Die Sechstelregelung</h3>
<p>Der Steuervorteil gilt nur bis zu einem Sechstel der laufenden Bezüge, dem <i>Jahressechstel</i>. Die Lohnverrechnung rechnet: bisher bezahlte laufende Bezüge mal 2, geteilt durch die abgelaufenen Monate. Bei 12 gleichen Monaten kommt genau ein Sechstel des Jahres heraus, also zwei Monatsgehälter. Zahlt die Firma im Dezember noch eine Prämie über dieses Sechstel hinaus, wird der übersteigende Teil wie laufendes Gehalt besteuert.</p>
<p>Bei kleinen Gehältern gibt es zusätzlich die Freigrenze: Ist das Jahressechstel nicht höher als € 2.615, fällt auf 13. und 14. gar keine Lohnsteuer an. Das trifft bei 14 gleichen Gehältern bis € 1.307,50 brutto im Monat zu. Bei € 1.300 bleibt je Sonderzahlung {e(R12['szn'])}, bei € 1.310 sind es nur {e(R13['szn'])}. Die Freigrenze ist eine harte Grenze ohne Übergang: Wer knapp darüber liegt, zahlt sofort die 6 % auf alles über € 620 und bekommt beim 13. und 14. weniger heraus als mit etwas kleinerem Gehalt. Übers Jahr gleicht das höhere Monatsnetto den Verlust bei € 1.310 gerade noch aus. Bei einer Gehaltserhöhung knapp um diese Grenze lohnt es sich, nachzurechnen.</p>

<h2 id="faelle">Was ändert sich, wenn …</h2>
<h3>… ich zwei Kinder habe und den Familienbonus Plus beantrage?</h3>
<p>Der Familienbonus Plus ist ein Absetzbetrag von bis zu € 2.000,16 pro Kind und Jahr (€ 166,68 im Monat), für Kinder ab 18 mit Familienbeihilfe € 700,08. Mit zwei Kindern unter 18 steigt das Netto bei € 3.500 brutto von {e(R35['netm'])} auf <b>{e(FB35['netm'])}</b> im Monat. Teilen sich die Eltern den Bonus je zur Hälfte, sind es {e(FBH['netm'])}. Der Bonus kann die Steuer nur bis auf null senken. Wer wenig Lohnsteuer zahlt, bekommt über die Arbeitnehmerveranlagung stattdessen den Kindermehrbetrag (bis € 700 pro Kind).</p>
<p>Unser Rat: Formular E 30 beim Dienstgeber abgeben, dann wirkt der Bonus schon im laufenden Jahr. In der Arbeitnehmerveranlagung muss man ihn trotzdem noch einmal mit der Beilage L 1k beantragen.</p>
<h3>… mein Gehalt in 12 statt 14 Teilen kommt?</h3>
<p>Dasselbe Jahresbrutto von € 49.000 in 12 Teilen sind € {3500 * 14 / 12:,.2f} im Monat. Netto bleibt im Jahr {e(N12['nety'], 0)} statt {e(R35['nety'], 0)}, also {e(R35['nety'] - N12['nety'], 0)} weniger. Wer ein Angebot mit 12 Gehältern bekommt, sollte das in die Verhandlung einrechnen.</p>
<p>Etwas wichtiger als das Detail: Gehaltsangaben in Österreich meinen fast immer das Monatsbrutto mal 14. Ein Inserat mit „€ 3.500 brutto“ heißt also rund € 49.000 im Jahr.</p>
<h3>… ich geringfügig beschäftigt bin?</h3>
<p>Bis € 551,10 im Monat ist man 2026 geringfügig beschäftigt. Man zahlt dann keine eigene Kranken-, Pensions- und Arbeitslosenversicherung und, bei nur einem Job, auch keine Lohnsteuer. Bei € 550 brutto sind netto ebenfalls {e(G550['netm'])}. Hat man mehrere geringfügige Jobs oder einen zusätzlich zur Vollzeit, schreibt die ÖGK die Beiträge später vor.</p>
<h3>… ich pendle?</h3>
<p>Das Pendlerpauschale senkt die Bemessungsgrundlage, der Pendlereuro die Steuer selbst: ab 2026 € 6 pro Kilometer einfacher Strecke im Jahr (2025 waren es € 2). Beides berücksichtigt dieser Rechner nicht. Rechnen Sie es mit dem <a href="/at/pendlerpauschale-rechner.html">Pendlerpauschale-Rechner</a> aus.</p>

<h2 id="tipps">Lohnzettel prüfen: worauf achten</h2>
<p>Auf der Gehaltsabrechnung stehen meist SV-Beitrag, Lohnsteuer (LSt) und die Bemessungsgrundlage getrennt für laufende Bezüge und Sonderzahlungen. Weicht das Netto stark vom Rechner ab, liegt es oft an Überstundenzuschlägen, Sachbezügen wie dem Firmenauto, einer Gewerkschaftsmitgliedschaft oder einem Pendlerpauschale.</p>
<ul>
<li>Lehrlinge, Personen über dem Regelpensionsalter und freie Dienstnehmer haben teils andere Beitragssätze.</li>
<li>Der Zuschlag zum Verkehrsabsetzbetrag (bis € 804, für Einkommen bis € 19.761, auslaufend bis € 30.259) kommt nur über die Arbeitnehmerveranlagung.</li>
<li>Den Jahreslohnzettel (L 16) sieht man nach Jahresende in FinanzOnline.</li>
</ul>
<p>Eine Arbeitnehmerveranlagung lohnt sich fast immer, wenn man unterm Jahr den Job gewechselt, Kinder, Spenden, Kirchenbeitrag oder Fortbildungskosten hat.</p>

<h2 id="faq" style="margin-top:22px">Häufige Fragen</h2>
''' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + f'''
<p class="note">Quellen (geprüft am {CHK}): <a href="https://www.usp.gv.at/themen/steuern-finanzen/einkommensteuer-ueberblick/weitere-informationen-est/tarifstufen.html" rel="nofollow">USP – Tarifstufen</a>; <a href="https://www.bmf.gv.at/themen/steuern/arbeitnehmerveranlagung/steuertarif-steuerabsetzbetraege/steuertarif-steuerabsetzbetraege.html" rel="nofollow">BMF – Steuertarif</a>; <a href="https://www.usp.gv.at/themen/steuern-finanzen/einkommensteuer-ueberblick/weitere-informationen-est/steuerabsetzbetraege.html" rel="nofollow">USP – Steuerabsetzbeträge</a>; <a href="https://www.sozialversicherung.at/cdscontent/load?contentid=10008.806858" rel="nofollow">Dachverband der Sozialversicherungsträger – Beitragsrechtliche Werte 2026</a>; <a href="https://www.ris.bka.gv.at/NormDokument.wxe?Abfrage=Bundesnormen&amp;Gesetzesnummer=10008903&amp;Artikel=&amp;Paragraf=2a&amp;Anlage=&amp;Uebergangsrecht=" rel="nofollow">RIS – § 2a AMPFG</a>; <a href="https://www.ris.bka.gv.at/eli/bgbl/1988/400/P67/NOR40105845" rel="nofollow">RIS – § 67 EStG</a>; <a href="https://www.bmf.gv.at/dam/jcr:436f8c01-38e0-41bf-b904-c0e62a862bf1/251117_Steuerbuch2026_DE_BF.pdf" rel="nofollow">BMF – Das Steuerbuch 2026</a>. Beispiele mit der Formel dieses Rechners berechnet. Unverbindliche Schätzung; maßgeblich ist Ihre Lohnabrechnung.</p>'''

out = build(P, 'Brutto-Netto-Rechner Österreich 2026: Lohnsteuer, SV, 13./14. Gehalt',
            'Nettogehalt 2026 berechnen: Tarif ab € 13.539, SV 18,07 % (Wien 18,32 %), reduzierte AV, 13./14. Gehalt mit 6 %, Familienbonus Plus. Mit Beispielen.',
            art, FAQ, form=form, calc=calc)
add_top(out, [('Von', 'Hong Life Calculators'), ('Geprüft am', CHK), ('Quellen', 'BMF, USP, Dachverband der SV, RIS')],
        [('form', 'Rechner'), ('ergebnis', 'Netto bei üblichen Gehältern'), ('so-rechnet', 'So wird aus Brutto Netto'),
         ('tarif', 'Lohnsteuertarif 2026'), ('sv', 'Sozialversicherung'), ('sonderzahlungen', '13. und 14. Gehalt'),
         ('faelle', 'Was ändert sich, wenn …'), ('tipps', 'Lohnzettel prüfen'), ('faq', 'Häufige Fragen')], 'Auf dieser Seite',
        views=('#ex-table', 'de'))
print(out)
for a in AMTS: print(a, {k: round(v, 2) for k, v in R[a].items()})
print('W35', round(W35['netm'], 2), 'FB35', round(FB35['netm'], 2), 'FBH', round(FBH['netm'], 2), 'N12', round(N12['nety'], 2))
for x in [1500, 1550, 1560, 1600]: print(x, round(netto(x)['lstm'], 2))
