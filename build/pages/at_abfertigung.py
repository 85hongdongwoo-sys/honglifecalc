"""Österreich – Abfertigung-Rechner (Alt und Neu), angereichert am 14.12.2026. Sprache: Deutsch (Österreich).
Beispiele mit der Formel des Rechners berechnet (in Python nachgebaut: rechne()).

Rechner korrigiert / erweitert (Input-IDs m, y, s bleiben):
- Neu: Auswahl "Wie endet das Dienstverhältnis?" (id b). Vorher galt immer die volle Abfertigung Alt, auch bei
  Selbstkündigung (dort gibt es laut § 23 Abs. 7 AngG keine). Jetzt: Dienstgeberkündigung/einvernehmlich/Zeitablauf voll;
  Selbstkündigung bei Pensionsantritt nach 10 Jahren voll (§ 23a Abs. 1); Mutter/Vater (Austritt nach Geburt bzw. Karenz)
  Hälfte, höchstens 3 Monatsentgelte, ab 5 Jahren (§ 23a Abs. 3, 4); Tod Hälfte an Erben (§ 23 Abs. 6); Selbstkündigung /
  verschuldete Entlassung / Austritt ohne Grund 0.
- Neu: Lohnsteuer höchstens 6 % und Netto für die Abfertigung Alt (§ 67 Abs. 3 EStG) und für die Auszahlung der Abfertigung Neu.
- Abfertigung Neu: erster Monat ist beitragsfrei -> Beiträge = 1,53 % x Monatsgehalt x Gehälter x Jahre minus 1,53 % eines
  Monatsgehalts. Vorher wurde der erste Monat mitgezählt. Anzeige, ob eine Auszahlung möglich ist (3 Einzahlungsjahre +
  Beendigungsart).
Code nicht geteilt: grep "neu=m*s*.0153*y" in /tmp/hl_orig -> nur diese Seite.

Offizielle Quellen, geprüft am 14. Dezember 2026:
- RIS § 23 AngG (in Kraft seit 1.7.2004, https://www.ris.bka.gv.at/eli/bgbl/1921/292/A1P23/NOR40052739): 3 Jahre -> 2-faches
  des Entgelts für den letzten Monat; 5 -> 3; 10 -> 4; 15 -> 6; 20 -> 9; 25 -> 12. Abs. 4: bis zum 3-fachen Monatsentgelt mit
  Auflösung fällig, Rest ab dem 4. Monat in monatlichen Teilbeträgen. Abs. 6: Tod -> Hälfte an gesetzliche Erben, zu deren
  Erhaltung der Erblasser verpflichtet war. Abs. 7: kein Anspruch bei Kündigung durch den Angestellten, Austritt ohne wichtigen
  Grund, verschuldeter Entlassung (vorbehaltlich § 23a). Abs. 3 Betriebsübergang, Abs. 2 Auflösung des Unternehmens.
- RIS § 23a AngG (Fassung BGBl. I 100/2018, in Kraft seit 23.12.2018; NOR40210630 und NormDokument FassungVom 2026-02-08):
  Abs. 1 Selbstkündigung nach mind. 10 Jahren bei Männern ab 65 / Frauen ab 60, vorzeitiger Alterspension, Pension nach § 4
  Abs. 2/3 APG, Pension wegen geminderter Arbeitsfähigkeit u. a.; Abs. 2 Raten ab dem 1. des Folgemonats, je mind. halbes
  Monatsentgelt; Abs. 3 Mütter nach 5 Jahren: Hälfte, höchstens 3-faches Monatsentgelt, Austritt in der Schutzfrist nach der
  Geburt oder Karenz-Ende-Frist 3 Monate (2 Monate bei Karenz unter 3 Monaten); Abs. 4 Väter in Karenz nach VKG; Abs. 4a
  Elternteilzeit: Durchschnitt der Arbeitszeit der letzten 5 Jahre.
- RIS Arbeiter-Abfertigungsgesetz § 2 Abs. 1 (Fassung vom 26.11.2026): §§ 23 und 23a AngG gelten für Arbeiter; Art. VII Abs. 2a:
  nicht für Arbeitsverhältnisse mit Beginn nach 31.12.2002.
- RIS § 67 EStG (tagesaktuelle Fassung, in Kraft 17.10.2026 bis 31.12.2027): Abs. 3 Lohnsteuer auf gesetzliche Abfertigungen
  = Tariflohnsteuer des laufenden Bezugs x Vielfaches, oder 6 %, wenn das weniger ergibt; Abfertigungen und Kapitalbeträge aus
  BV-Kassen 6 %; keine Lohnsteuer bei Übertragung an Pensionskasse, Versicherung (Rente) oder prämienbegünstigten
  Pensionsinvestmentfonds. Abs. 6 freiwillige Abfertigung: Viertel der laufenden Bezüge der letzten 12 Monate (max. 9-fache
  monatliche HBGL) plus Staffel 2/12 bis 12/12 (max. 3-fache HBGL) zu 6 %, nur für Zeiten ohne BV-Kassen-Anspruch.
- USP "Abfertigung" (aktualisiert 20.1.2026): Abfertigung Alt für Arbeitsverhältnisse mit Beginn vor 1.1.2003, Tabelle 2/3/4/6/9/12,
  Anspruchsfälle, Ausnahmen, Übertritt per schriftlicher Vereinbarung (Einfrieren oder Übertragung in BV-Kasse).
- USP "Abfertigung NEU für Arbeitnehmer und Freie Dienstnehmer" (Stand 2.3.2026): ab 1.1.2003; freie DN seit 1.1.2008;
  1,53 % des monatlichen Entgelts inkl. Sonderzahlungen, Dienstgeber zahlt, ÖGK hebt ein; erster Monat beitragsfrei;
  Verfügung nach 3 Einzahlungsjahren (Arbeitgeber werden zusammengezählt) bei Dienstgeberkündigung, unverschuldeter Entlassung,
  berechtigtem Austritt (inkl. Mutterschafts-/Vaterschaftsaustritt), einvernehmlicher Auflösung, Tod, Zeitablauf; nicht bei
  Selbstkündigung (außer Teilzeit nach MSchG/VKG), Austritt ohne Grund, verschuldeter Entlassung -> Guthaben bleibt; Pension:
  immer verfügbar; Optionen Auszahlung, Weiterveranlagung, Übertragung in neue BV-Kasse, Pensionskasse; Verfügung schriftlich
  binnen 6 Monaten; Kasse zahlt binnen 5 Werktagen nach Ende des 2. Kalendermonats nach Geltendmachung; Kapitalgarantie
  (mindestens eingezahlte Beiträge).
- Sozialministerium "Betriebliche Mitarbeiter- und Selbständigenvorsorge" (aktualisiert 19.8.2025): 1,53 %, erster Monat
  beitragsfrei, 3 Einzahlungsjahre, Übertritt per schriftlicher Vereinbarung, Selbständige (GSVG) 1,53 %.
- oesterreich.gv.at Lexikon "Abfertigung" (1.1.2026): Alt vor / Neu ab 1.1.2003.
- Arbeiterkammer (gesetzliche Interessenvertretung) "Abfertigung alt": Monatsentgelt inkl. anteiliger Sonderzahlungen, Überstunden,
  Provisionen; ohne Aufwandersätze; 6 % Lohnsteuer; 3 Monatsentgelte sofort, Rest in Raten.
Nicht übernommen (heute nicht amtlich prüfbar): Sozialversicherungsfreiheit der Abfertigung (ÖGK-Arbeitsbehelf nur 2024 gefunden),
Veranlagungserträge und Verwaltungskosten der BV-Kassen, Besteuerung einer späteren Rente aus übertragenem Kapital.
Nicht ladbar (Freigabe nicht erteilt): RIS GeltendeFassung AngG, BMF Steuerbuch 2026 PDF.
"""
import sys; sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/at/abfertigung-rechner.html'
CHK = '14. Dezember 2026'


def stufe(y):
    return 12 if y >= 25 else 9 if y >= 20 else 6 if y >= 15 else 4 if y >= 10 else 3 if y >= 5 else 2 if y >= 3 else 0


def rechne(m, y, s=14, b='ag'):
    me = m * s / 12
    mo = stufe(y)
    f = {'ag': mo, 'pens': mo if y >= 10 else 0, 'mut': min(mo / 2, 3) if y >= 5 else 0, 'tod': mo / 2, 'dn': 0}[b]
    alt = f * me
    jahr = m * s * .0153
    neu = max(0.0, jahr * y - m * .0153) if y > 0 else 0.0
    ok = b == 'pens' or (b in ('ag', 'mut', 'tod') and y >= 3)
    return dict(me=me, mo=mo, f=f, alt=alt, lst=alt * .06, net=alt * .94, jahr=jahr, neu=neu, ok=ok, neunet=neu * .94)


def e(x, d=2):
    s = f'{x:,.{d}f}'
    return '€ ' + s.replace(',', 'X').replace('.', ',').replace('X', '.')


def zahl(x):
    return (f'{x:.1f}'.rstrip('0').rstrip('.')).replace('.', ',')


# --- Beispiele ---
A1 = rechne(3500, 25)          # 12 Monatsentgelte
A2 = rechne(2800, 24)          # 9
A3 = rechne(4000, 26, b='tod')  # Hälfte von 12
A4 = rechne(3200, 23, b='dn')  # Selbstkündigung
A5 = rechne(3500, 12)          # Originalbeispiel
N1 = rechne(3000, 5)
N2 = rechne(2500, 2)
N3 = rechne(4500, 15, b='dn')
N4 = rechne(3500, 12)
assert round(A5['alt'], 2) == 16333.33

# Tabelle: Abfertigung Alt bei 3.500 € nach Dienstjahren
T_ALT = table(['Dienstjahre', 'Monatsentgelte', 'Abfertigung brutto', 'minus 6 % Lohnsteuer', 'netto'],
              [[f'ab {j}', str(stufe(j)), e(rechne(3500, j)['alt']), e(rechne(3500, j)['lst']), e(rechne(3500, j)['net'])]
               for j in (3, 5, 10, 15, 20, 25)])

# Tabelle: Abfertigung Neu – Beiträge bei üblichen Gehältern
GEH = [2000, 2500, 3000, 3500, 4000, 5000]
T_NEU = table(['Bruttogehalt (14×)', 'Beitrag pro Jahr', 'nach 3 Jahren', 'nach 10 Jahren', 'nach 20 Jahren'],
              [[e(g, 0), e(rechne(g, 1)['jahr']), e(rechne(g, 3)['neu']), e(rechne(g, 10)['neu']), e(rechne(g, 20)['neu'])]
               for g in GEH])

T_FALL = table(['So endet es', 'Abfertigung Alt', 'Abfertigung Neu'], [
    ['Kündigung durch den Dienstgeber', 'voll (ab 3 Jahren)', 'Auszahlung möglich (ab 3 Einzahlungsjahren)'],
    ['Einvernehmliche Auflösung', 'voll', 'Auszahlung möglich'],
    ['Befristung läuft aus (Zeitablauf)', 'voll', 'Auszahlung möglich'],
    ['Berechtigter vorzeitiger Austritt', 'voll', 'Auszahlung möglich'],
    ['Unverschuldete Entlassung', 'voll', 'Auszahlung möglich'],
    ['Selbstkündigung', 'keine', 'keine Auszahlung, Guthaben bleibt'],
    ['Selbstkündigung zum Pensionsantritt', 'voll, wenn mind. 10 Jahre', 'Auszahlung immer möglich'],
    ['Austritt als Mutter/Vater nach Geburt oder Karenz', 'Hälfte, höchstens 3 Monatsentgelte, ab 5 Jahren', 'Auszahlung möglich'],
    ['Verschuldete Entlassung, Austritt ohne Grund', 'keine', 'keine Auszahlung, Guthaben bleibt'],
    ['Tod', 'Hälfte an unterhaltsberechtigte Erben', 'an Ehe-/Lebenspartner und Kinder mit Familienbeihilfe'],
])

BOX = ('<p class="hl-ans" style="background:#F3F8FF;border:1px solid #D6E6FD;border-radius:12px;padding:12px 14px;margin:0 0 14px;line-height:1.6">'
       'Die Abfertigung Alt (Dienstbeginn vor 1.1.2003) beträgt je nach Dienstjahren 2 bis <b>12 Monatsentgelte</b> inklusive '
       'anteiligem 13. und 14. Gehalt; nach 25 Jahren bei € 3.500 brutto sind das € 49.000. Bei der Abfertigung Neu zahlt der '
       'Dienstgeber laufend 1,53 % des Bruttoentgelts in die Mitarbeitervorsorgekasse. Auf beide fallen 2026 höchstens 6 % Lohnsteuer an.</p>')

ART = BOX + f'''<h2 id="welche">Alt oder Neu: welches System gilt für Sie?</h2>
<p>Das entscheidet ein einziges Datum. Hat Ihr Dienstverhältnis vor dem 1. Jänner 2003 begonnen, gilt die Abfertigung Alt. Haben Sie am 1. Jänner 2003 oder später angefangen, gilt die Abfertigung Neu. Wer also 2026 eine Abfertigung Alt bekommt, ist mindestens rund 24 Jahre beim selben Dienstgeber.</p>
<p>Die beiden Systeme funktionieren ganz anders. Bei der Abfertigung Alt zahlt der Dienstgeber am Ende einen Betrag auf einmal aus eigener Tasche. Bei der Abfertigung Neu zahlt er jeden Monat einen kleinen Beitrag an eine Mitarbeitervorsorgekasse (heute meist BV-Kasse genannt, „betriebliche Vorsorgekasse“). Dort sammelt sich das Geld wie auf einem Sparkonto, das mit Ihnen von Job zu Job mitwandert. Man spricht deshalb vom „Rucksackprinzip“.</p>
<p>Es gibt einen Mischfall: Wer vor 2003 angefangen hat, konnte mit dem Dienstgeber schriftlich einen Übertritt ins neue System vereinbaren. Dann wurde der Altanspruch entweder „eingefroren“ (er bleibt als Abfertigung Alt bis zum Stichtag stehen, geht aber bei Selbstkündigung verloren) oder als Kapital in die BV-Kasse übertragen. Ob das bei Ihnen passiert ist, steht in Ihrem Dienstvertrag oder einer Zusatzvereinbarung. Im Zweifel fragen Sie die Personalabteilung.</p>

<h2 id="alt-tabelle">Abfertigung Alt: wie viele Monatsentgelte nach wie vielen Jahren</h2>
<p>Die Stufen stehen in § 23 Angestelltengesetz und gelten über das Arbeiter-Abfertigungsgesetz auch für Arbeiter. Die Abfertigung wächst nicht jedes Jahr, sondern springt an bestimmten Grenzen. Ein Beispiel mit € 3.500 brutto, 14-mal im Jahr:</p>
{T_ALT}
<p>Mit 24 Jahren und 11 Monaten bekommen Sie also 9 Monatsentgelte, einen Monat später 12. Das sind bei diesem Gehalt rund € 12.000 Unterschied. Wer kurz vor einer Stufe steht und selbst über das Ende verhandelt, sollte das Datum genau prüfen. Ein einvernehmlicher Termin zwei Wochen später kann sehr viel Geld wert sein.</p>
<h3>Was zählt zum Monatsentgelt?</h3>
<p>Grundlage ist das Entgelt, das Ihnen für den letzten Monat des Dienstverhältnisses zusteht. Dazu gehört nicht nur das Grundgehalt. Auch regelmäßige Überstunden, Provisionen und das anteilige 13. und 14. Gehalt zählen mit, laut Arbeiterkammer bei schwankenden Beträgen meist im Durchschnitt eines Jahres. Kilometergeld und Diäten zählen nicht, weil das Aufwandersätze sind.</p>
<p>Mit Urlaubs- und Weihnachtsgeld rechnet man so: € 3.500 × 14 ÷ 12 = <b>€ 4.083,33</b>. Dieser Wert ist ein Monatsentgelt. Bei 12 Monatsentgelten kommt man genau auf ein Jahresgehalt, also € 49.000. Der Rechner oben macht das automatisch, wenn Sie „Ja, 14 Gehälter“ wählen.</p>

<h2 id="faelle">Wann es eine Abfertigung gibt und wann nicht</h2>
<p>Bei der Abfertigung Alt reichen die Dienstjahre allein nicht. Es kommt darauf an, wer das Dienstverhältnis beendet und warum. Die Faustregel: Gehen Sie selbst, ohne besonderen Grund, gibt es nichts. Beendet der Dienstgeber oder trennen Sie sich im Einvernehmen, gibt es die volle Abfertigung.</p>
{T_FALL}
<p>Die Pensionsregel ist für viele die wichtigste Ausnahme. Wer nach mindestens 10 ununterbrochenen Jahren selbst kündigt, um in Pension zu gehen, behält den vollen Anspruch. Das Gesetz nennt das Regelpensionsalter, die vorzeitige Alterspension, bestimmte Pensionen nach dem Allgemeinen Pensionsgesetz und die Pension wegen geminderter Arbeitsfähigkeit. In diesem Fall darf der Dienstgeber in gleichen Monatsraten zahlen, jede mindestens ein halbes Monatsentgelt.</p>
<p>Eltern haben eine eigene Regel. Eine Mutter, die nach der Geburt in der Schutzfrist oder rechtzeitig vor Ende der Karenz austritt, bekommt die halbe Abfertigung, höchstens 3 Monatsentgelte. Voraussetzung sind 5 Jahre Dienstzeit. Für Väter in Karenz gilt dasselbe. Den Austritt müssen Sie spätestens 3 Monate vor Karenzende erklären, bei einer Karenz unter 3 Monaten spätestens 2 Monate vorher.</p>

<h2 id="beispiele">Rechenbeispiele</h2>
<p><b>Angestellte, 25 Jahre, Kündigung durch den Dienstgeber.</b> Frau K. hat im Herbst 2001 bei einer Versicherung in Linz angefangen und verdient € 3.500 brutto, 14-mal. Ende 2026 wird ihr gekündigt. Sie hat 25 volle Jahre, also 12 Monatsentgelte zu je {e(A1['me'])}. Die Abfertigung beträgt <b>{e(A1['alt'])}</b> brutto. Davon gehen höchstens {e(A1['lst'])} Lohnsteuer weg, es bleiben {e(A1['net'])}. Drei Monatsentgelte ({e(3 * A1['me'])}) sind sofort fällig, den Rest darf der Dienstgeber ab dem vierten Monat in Monatsraten zahlen.</p>
<p><b>Arbeiter, 24 Jahre, einvernehmliche Auflösung.</b> Herr P., seit 2002 in einem Sägewerk, € 2.800 brutto mit Sonderzahlungen. Mit 24 Jahren steht er auf der Stufe „ab 20 Jahren“: 9 × {e(A2['me'])} = <b>{e(A2['alt'])}</b>, netto nach 6 % etwa {e(A2['net'])}. Wäre er ein Jahr länger geblieben, hätte er 12 Monatsentgelte bekommen, also {e(12 * A2['me'] - A2['alt'])} mehr.</p>
<p><b>Todesfall nach 26 Jahren.</b> Ein Angestellter mit € 4.000 brutto stirbt im Dienstverhältnis. Er hätte 12 Monatsentgelte zu {e(A3['me'])} gehabt. Seine Erben, zu deren Unterhalt er gesetzlich verpflichtet war (etwa Ehefrau und minderjährige Kinder), bekommen die Hälfte: <b>{e(A3['alt'])}</b>.</p>
<p><b>Selbstkündigung nach 23 Jahren.</b> Eine Buchhalterin mit € 3.200 kündigt selbst, weil sie ein besseres Angebot hat. Abfertigung Alt: <b>€ 0</b>. Das ist bitter, denn bei einer Kündigung durch den Dienstgeber wären es 9 Monatsentgelte gewesen. Wer ohnehin gehen will und lange dabei ist, sollte vorher eine einvernehmliche Auflösung vorschlagen. Ein Recht darauf gibt es aber nicht.</p>
<p><b>Abfertigung Neu nach 5 Jahren.</b> Ein Techniker mit € 3.000 brutto, seit 2021 im Betrieb, wird gekündigt. Der Dienstgeber hat jedes Jahr {e(N1['jahr'])} eingezahlt (1,53 % von € 42.000), im ersten Monat nichts. Zusammen sind das rund <b>{e(N1['neu'])}</b> an Beiträgen. Lässt er sich das auszahlen, gehen 6 % Lohnsteuer weg; ohne Erträge blieben {e(N1['neunet'])}. Was die Kasse tatsächlich überweist, hängt zusätzlich von den Veranlagungserträgen und Kosten ab.</p>
<p><b>Abfertigung Neu nach 2 Jahren.</b> Bei € 2.500 brutto und 2 Jahren liegen etwa {e(N2['neu'])} in der Kasse. Auch bei einer Dienstgeberkündigung gibt es noch keine Auszahlung, weil die 3 Einzahlungsjahre fehlen. Das Geld bleibt aber Ihres und wird beim nächsten Job mit neuen Beiträgen zusammengezählt.</p>
<p><b>Abfertigung Neu nach 15 Jahren, Selbstkündigung.</b> Bei € 4.500 brutto sind nach 15 Jahren rund {e(N3['neu'])} an Beiträgen eingezahlt. Wegen der Selbstkündigung kann sie die Mitarbeiterin jetzt nicht abheben. Verloren ist nichts: das Guthaben bleibt in der Kasse und kann später, spätestens bei Pensionsantritt, ausgezahlt oder übertragen werden.</p>

<h2 id="neu">Abfertigung Neu: was sich in der Vorsorgekasse ansammelt</h2>
<p>Der Beitrag beträgt <b>1,53 %</b> des Bruttoentgelts, auch vom Urlaubs- und Weihnachtsgeld. Ihnen wird davon nichts abgezogen, der Dienstgeber zahlt ihn zusätzlich. Er überweist ihn mit den anderen Beiträgen an die Österreichische Gesundheitskasse (ÖGK), die ihn an die BV-Kasse weiterleitet, die Ihr Dienstgeber ausgewählt hat. Der erste Monat eines Dienstverhältnisses ist beitragsfrei.</p>
<div id="ex-table">{T_NEU}</div>
<p>Die Zahlen sind reine Beitragssummen, ohne Zinsen und Kosten, und gelten für ein gleichbleibendes Gehalt. Im Vergleich zur Abfertigung Alt wirkt das wenig. Nach 20 Jahren mit € 3.500 sind es rund {e(rechne(3500, 20)['neu'], 0)}, im alten System wären es 9 Monatsentgelte gewesen, also € 36.750. Dafür hängt die Abfertigung Neu nicht davon ab, wie Sie gehen, und kein Jobwechsel setzt sie auf null.</p>
<h3>Wann Sie das Geld bekommen</h3>
<p>Auszahlen lassen können Sie das Guthaben, wenn zwei Dinge zusammentreffen: mindestens 3 Einzahlungsjahre (Zeiten bei verschiedenen Dienstgebern werden zusammengezählt) und eine Beendigung, bei der es auch im alten System etwas gegeben hätte, etwa Dienstgeberkündigung oder einvernehmliche Auflösung. Bei Pensionsantritt geht es immer.</p>
<p>Sie haben nach dem Ende des Dienstverhältnisses 6 Monate Zeit, der Kasse schriftlich zu sagen, was mit dem Geld passieren soll. Es gibt vier Möglichkeiten: auszahlen, in der bisherigen Kasse weiter veranlagen, in die Kasse des neuen Dienstgebers mitnehmen oder an eine Pensionskasse bzw. Versicherung für eine Zusatzpension überweisen. Die Kasse muss spätestens 5 Werktage nach dem Ende des zweiten Kalendermonats nach Ihrem Antrag zahlen. Garantiert sind mindestens die eingezahlten Beiträge.</p>
<p>Unsere Meinung: Bei kleinen Beträgen und einem neuen Job ist Mitnehmen oft sinnvoller als Auszahlen. Beim Übertragen fällt keine Steuer an, das Geld arbeitet weiter, und wenn Sie es später in eine Zusatzpension stecken, fällt beim Übertragen gar keine Lohnsteuer an.</p>
<p>Auch freie Dienstnehmer sind seit 2008 im System, wenn sie nach ASVG versichert sind und länger als einen Monat arbeiten. Selbständige mit GSVG-Versicherung zahlen ebenfalls 1,53 % in eine Kasse ihrer Wahl, allerdings selbst.</p>

<h2 id="steuer">Lohnsteuer auf die Abfertigung</h2>
<p>Die gesetzliche Abfertigung ist steuerlich begünstigt. Laut § 67 Abs. 3 Einkommensteuergesetz rechnet die Lohnverrechnung zwei Varianten: die Lohnsteuer auf das laufende Monatsgehalt mal dieselbe Zahl an Monatsentgelten, oder pauschal 6 %. Es gilt der niedrigere Betrag. Bei mittleren und höheren Gehältern sind fast immer die 6 % günstiger. Bei kleinen Gehältern, auf die kaum Lohnsteuer fällt, kann die erste Variante weniger ergeben. Der Rechner zeigt deshalb 6 % als Obergrenze.</p>
<p>Auszahlungen aus der BV-Kasse werden ebenfalls mit 6 % versteuert. Wer das Kapital an eine Pensionskasse oder eine Versicherung für eine Rente überweist, zahlt bei der Übertragung keine Lohnsteuer.</p>
<p>Anders ist es bei einer freiwilligen Abfertigung, also Geld, das der Dienstgeber zusätzlich zum gesetzlichen Anspruch zahlt, etwa in einem Sozialplan oder als „goldener Handschlag“. Dafür gibt es eigene Grenzen nach § 67 Abs. 6 EStG, und für Zeiten, die schon unter die Abfertigung Neu fallen, gilt die zusätzliche Staffel nicht. Lassen Sie sich bei größeren Summen die Abrechnung vorher zeigen.</p>

<h2 id="vergleich">Was ändert sich, wenn …</h2>
<p><b>… ich Teilzeit arbeite?</b> Grundlage ist das Entgelt im letzten Monat. Wer kurz vor dem Ende von Vollzeit auf Teilzeit wechselt, bekommt eine kleinere Abfertigung Alt. Eine Ausnahme gilt für Elternteilzeit nach Mutterschutz- oder Väter-Karenzgesetz: dann zählt die durchschnittliche Arbeitszeit der letzten 5 Jahre.</p>
<p><b>… ich nur 12 Gehälter bekomme?</b> Dann fällt der Aufschlag für Sonderzahlungen weg. Bei € 3.500 und 10 Jahren ergibt das 4 × € 3.500 = € 14.000 statt {e(rechne(3500, 10)['alt'])}.</p>
<p><b>… die Firma verkauft wird?</b> Bei einem Betriebsübergang wird die Dienstzeit beim neuen Inhaber weitergezählt. Lehnen Sie die Weiterarbeit zu gleichen Bedingungen ab, obwohl der neue Inhaber das angeboten hat, gibt es keine Abfertigung.</p>
<p><b>… der Betrieb geschlossen wird?</b> Wird ein Unternehmen aufgelöst und geht es ihm so schlecht, dass die Zahlung nicht zumutbar ist, kann der Dienstgeber ganz oder teilweise von der Abfertigung Alt befreit werden (§ 23 Abs. 2 AngG). Bei der Abfertigung Neu kann das nicht passieren: das Geld liegt bereits in der Kasse und nicht beim Dienstgeber.</p>

<h2 id="faq" style="margin-top:22px">Häufige Fragen</h2>
'''

FAQ = [
    ('Wie hoch ist die Abfertigung nach 10 Jahren?',
     f'Bei der Abfertigung Alt 4 Monatsentgelte inklusive Anteil am 13. und 14. Gehalt. Bei € 3.500 brutto sind das {e(rechne(3500, 10)["alt"])} vor Steuer. In der Abfertigung Neu wären es nach 10 Jahren bei gleichem Gehalt rund {e(rechne(3500, 10)["neu"])} an Beiträgen plus Erträge.'),
    ('Wie hoch ist die Abfertigung bei € 3.500 brutto und 12 Dienstjahren?',
     f'Abfertigung Alt: 4 × {e(A5["me"])} = {e(A5["alt"])}, netto nach höchstens 6 % Lohnsteuer {e(A5["net"])}. Abfertigung Neu: nach 12 Jahren rund {e(N4["neu"])} an Beiträgen (ohne Erträge, erster Monat beitragsfrei).'),
    ('Bekomme ich eine Abfertigung, wenn ich selbst kündige?',
     'Bei der Abfertigung Alt nein, außer Sie kündigen nach mindestens 10 Jahren zum Pensionsantritt oder als Mutter bzw. Vater nach Geburt oder Karenz. Bei der Abfertigung Neu verfallen die Beiträge nicht; sie bleiben in der Vorsorgekasse und wandern zum nächsten Dienstgeber mit.'),
    ('Wie viel Steuer zahle ich auf die Abfertigung?',
     'Höchstens 6 % Lohnsteuer, sowohl bei der gesetzlichen Abfertigung Alt als auch bei der Auszahlung aus der BV-Kasse. Bei kleinen Gehältern kann die Lohnverrechnung über die Vervielfachungsmethode auf weniger kommen. Überweisen Sie das Kapital der Abfertigung Neu an eine Pensionskasse oder Versicherung, fällt dabei keine Lohnsteuer an.'),
    ('Zählen Urlaubs- und Weihnachtsgeld zur Abfertigung?',
     'Ja. Das Monatsentgelt enthält das anteilige 13. und 14. Gehalt, also Gehalt × 14 ÷ 12. Bei € 3.000 brutto sind das € 3.500 pro Monatsentgelt. In der Abfertigung Neu werden die 1,53 % ebenfalls von den Sonderzahlungen bezahlt.'),
    ('Wann wird die Abfertigung ausgezahlt?',
     'Bei der Abfertigung Alt sind bis zu 3 Monatsentgelte mit dem Ende des Dienstverhältnisses fällig. Der Rest darf ab dem vierten Monat in monatlichen Teilbeträgen gezahlt werden. Bei der Abfertigung Neu stellen Sie einen schriftlichen Antrag bei der BV-Kasse; sie zahlt spätestens 5 Werktage nach Ende des zweiten Kalendermonats danach.'),
    ('Ab wann kann ich die Abfertigung Neu abheben?',
     'Nach mindestens 3 Einzahlungsjahren, zusammengezählt über alle Dienstgeber, und wenn das Dienstverhältnis nicht durch Selbstkündigung, verschuldete Entlassung oder Austritt ohne wichtigen Grund endet. Bei Pensionsantritt ist die Auszahlung immer möglich.'),
    ('Wie viel zahlt der Dienstgeber in die Mitarbeitervorsorgekasse?',
     f'1,53 % des Bruttoentgelts inklusive Sonderzahlungen, ab dem zweiten Monat. Bei € 3.000 brutto, 14-mal, sind das {e(rechne(3000, 1)["jahr"])} im Jahr oder € 45,90 pro Monatsgehalt.'),
    ('Was bekommen die Angehörigen, wenn jemand im Dienstverhältnis stirbt?',
     'Bei der Abfertigung Alt die Hälfte, und nur für gesetzliche Erben, zu deren Unterhalt die verstorbene Person verpflichtet war. Bei der Abfertigung Neu geht das Guthaben an Ehe- oder Lebenspartner und an Kinder, für die Familienbeihilfe bezogen wird.'),
    ('Gilt die Abfertigung Alt auch für Arbeiter?',
     'Ja. Das Arbeiter-Abfertigungsgesetz verweist auf dieselben Regeln des Angestelltengesetzes, also dieselben Stufen von 2 bis 12 Monatsentgelten. Auch hier nur, wenn das Arbeitsverhältnis vor dem 1. Jänner 2003 begonnen hat.'),
]

SRC = (f'<p class="note">Quellen (geprüft am {CHK}): '
       '<a href="https://www.ris.bka.gv.at/eli/bgbl/1921/292/A1P23/NOR40052739" rel="nofollow">RIS – § 23 Angestelltengesetz</a>; '
       '<a href="https://www.ris.bka.gv.at/Dokumente/Bundesnormen/NOR40210630/NOR40210630.pdf" rel="nofollow">RIS – § 23a Angestelltengesetz</a>; '
       '<a href="https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&amp;Gesetzesnummer=10008465" rel="nofollow">RIS – Arbeiter-Abfertigungsgesetz</a>; '
       '<a href="https://www.ris.bka.gv.at/NormDokument.wxe?Abfrage=Bundesnormen&amp;Gesetzesnummer=10004570&amp;Paragraf=67" rel="nofollow">RIS – § 67 EStG</a>; '
       '<a href="https://www.usp.gv.at/themen/mitarbeiter-und-gesundheit/beendigung-des-arbeitsverhaeltnisses/abfertigung.html" rel="nofollow">USP – Abfertigung</a>; '
       '<a href="https://www.usp.gv.at/themen/mitarbeiter-und-gesundheit/beendigung-des-arbeitsverhaeltnisses/weitere-informationen-beendigung/abfertigung-neu-fuer-arbeitnehmer-und-freie-dienstnehmer.html" rel="nofollow">USP – Abfertigung NEU</a>; '
       '<a href="https://www.sozialministerium.gv.at/Themen/Arbeit/Arbeitsrecht/Entlohnung/Betriebliche-Mitarbeiter-und-Selbststaendigenvorsorge.html" rel="nofollow">Sozialministerium – Mitarbeiter- und Selbständigenvorsorge</a>; '
       '<a href="https://www.oesterreich.gv.at/de/lexicon/A/Seite.991439" rel="nofollow">oesterreich.gv.at – Abfertigung</a>; '
       '<a href="https://www.arbeiterkammer.at/beratung/arbeitundrecht/abfertigung/Abfertigung_alt.html" rel="nofollow">Arbeiterkammer – Abfertigung alt</a>. '
       'Beispiele mit der Formel dieses Rechners berechnet. Unverbindliche Schätzung; maßgeblich sind Ihre Endabrechnung und die Auskunft Ihrer BV-Kasse.</p>')

ART = ART + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + SRC

form = ('<form class="card" id="form" onsubmit="return false"><h2>Ihre Angaben</h2>'
        '<label class="f"><span>Bruttomonatsgehalt (€)</span><input id="m" inputmode="decimal" value="3.500"><small>Letztes Monatsgehalt inkl. regelmäßiger Überstunden und Provisionen, ohne 13. und 14.</small></label>'
        '<label class="f"><span>Dienstjahre</span><input id="y" inputmode="decimal" value="12"></label>'
        '<label class="f"><span>Sonderzahlungen (13./14.)</span><select id="s"><option value="14" selected>Ja, 14 Gehälter</option><option value="12">Nein, 12 Gehälter</option></select></label>'
        '<label class="f"><span>Wie endet das Dienstverhältnis?</span><select id="b">'
        '<option value="ag" selected>Kündigung durch Dienstgeber</option>'
        '<option value="pens">Kündigung zum Pensionsantritt</option>'
        '<option value="mut">Mutter/Vater: Austritt (Karenz)</option>'
        '<option value="tod">Tod (Anspruch der Erben)</option>'
        '<option value="dn">Selbstkündigung / Entlassung</option>'
        '</select><small>Einvernehmliche Auflösung und Zeitablauf zählen wie eine Kündigung durch den Dienstgeber. „Entlassung“ meint eine verschuldete Entlassung.</small></label></form>')

calc = r'''function calc(){const m=num('m'),y=num('y'),s=+$('s').value,b=$('b')?$('b').value:'ag',me=m*s/12,mo=y>=25?12:y>=20?9:y>=15?6:y>=10?4:y>=5?3:y>=3?2:0;
 const f=b==='ag'?mo:b==='pens'?(y>=10?mo:0):b==='mut'?(y>=5?Math.min(mo/2,3):0):b==='tod'?mo/2:0,alt=f*me,jahr=m*s*.0153,neu=y>0?Math.max(0,jahr*y-m*.0153):0,ok=b==='pens'||(b!=='dn'&&y>=3);
 const nf=x=>new Intl.NumberFormat(LOC,{maximumFractionDigits:1}).format(x);
 const sub=f>0?nf(f)+' Monatsentgelte'+(f<mo?' (statt '+mo+')':''):(mo===0?'unter 3 Dienstjahren kein Anspruch':'kein Anspruch bei dieser Beendigungsart');
 return big('Abfertigung Alt (brutto)',mf(alt,2),sub)+kv([['Monatsentgelt inkl. Sonderzahlungen',mf(me,2)],['Lohnsteuer (höchstens 6 %)',alt>0?mf(-alt*.06,2):mf(0,2),'neg'],['Abfertigung Alt netto (mind.)',mf(alt*.94,2),'t'],['Abfertigung Neu: Beitrag pro Jahr (1,53 %)',mf(jahr,2)],['Abfertigung Neu: Beiträge gesamt',mf(neu,2)],['Auszahlung aus der BV-Kasse jetzt möglich?',ok?'ja':'nein, Guthaben bleibt'],['Abfertigung Neu nach 6 % Lohnsteuer (ohne Erträge)',ok?mf(neu*.94,2):'–']])+'<p class="note">Abfertigung Alt gilt nur bei Dienstbeginn vor 1.1.2003, sonst Abfertigung Neu. Neu: erster Monat beitragsfrei, ohne Veranlagungserträge und Kosten; Einzahlungsjahre bei früheren Dienstgebern zählen mit.</p>'}'''

if __name__ == '__main__':
    out = build(P, 'Abfertigung Rechner Österreich 2026: Alt und Neu, mit 6 % Lohnsteuer',
                'Abfertigung 2026 berechnen: Alt mit 2 bis 12 Monatsentgelten inkl. 13./14., Neu mit 1,53 % an die Vorsorgekasse, 6 % Lohnsteuer, Anspruch je nach Kündigungsart.',
                ART, FAQ, form=form, calc=calc)
    add_top(out, [('Von', 'Hong Life Calculators'), ('Geprüft am', CHK), ('Quellen', 'RIS, USP, Sozialministerium, AK')],
            [('form', 'Rechner'), ('welche', 'Alt oder Neu?'), ('alt-tabelle', 'Monatsentgelte nach Dienstjahren'),
             ('faelle', 'Wann es eine Abfertigung gibt'), ('beispiele', 'Rechenbeispiele'), ('neu', 'Abfertigung Neu'),
             ('steuer', 'Lohnsteuer'), ('vergleich', 'Was ändert sich, wenn …'), ('faq', 'Häufige Fragen')], 'Auf dieser Seite',
            views=('#ex-table', 'de'))
    print(out)
    for k, v in [('A1', A1), ('A2', A2), ('A3', A3), ('A4', A4), ('A5', A5), ('N1', N1), ('N2', N2), ('N3', N3), ('N4', N4)]:
        print(k, {a: (round(b, 2) if isinstance(b, float) else b) for a, b in v.items()})
