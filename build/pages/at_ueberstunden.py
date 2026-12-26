"""/at/ueberstunden-rechner.html (2026-12-18) — Deutsch (Österreich), € 1.234,56.

Rechnerformel (Original, unverändert übernommen): Stundenlohn = Monatsbrutto / (Wochenstunden × 4,33);
50 %-Überstunden × 1,5, 100 %-Stunden × 2, Teilzeit-Mehrstunden × 1,25. Formel korrekt (§ 10 AZG 50 %, § 19d Abs. 3a 25 %).
Rechner erweitert (Input-IDs m, w, a, b, c bleiben):
  - neu #y Jahr 2026 / 2027 und #t Art der 100 %-Stunden (Sonn-/Feiertag/Nacht oder Werktag laut KV).
  - Ausgabe zusätzlich: Zeitausgleich in Stunden (1 : 1,5 / 1 : 2 / 1 : 1,25),
    steuerfreie Zuschläge nach § 68 Abs. 2 EStG (2026: erste 15 Überstunden, max. 50 % des Grundlohns, max. € 170;
    ab 2027: 10 Überstunden, € 120), § 68 Abs. 1 (SFN, gemeinsam max. € 400), Teilzeit-Mehrarbeitszuschlag steuerpflichtig.
  Voreinstellung 3.000 / 40 / 10 / 0 / 0 → € 259,82 (Playwright #out identisch).
Kein gemeinsamer Code mit anderen AT-Seiten (calc ist seitenintern); kein Patch-Skript.

Geprüft am 18.12.2026:
- RIS BGBl. I Nr. 4/2026 (18.2.2026): § 68 Abs. 1 neu (SEG, SFN, damit zusammenhängende Überstundenzuschläge und
  Feiertagsarbeitsentgelt § 9 Abs. 5 ARG insgesamt bis € 400 monatlich); § 124b Z 440 lit. c: Lohnzahlungszeiträume 2026
  erste 15 Überstunden, höchstens 50 % des Grundlohns, insgesamt höchstens € 170; Aufrollung bis 31.5.2026.
- RIS BGBl. I Nr. 43/2026 (30.6.2026): § 68 Abs. 1 erneut gefasst, weiter € 400; Aufrollung bis 30.9.2026.
- RIS § 68 EStG (NOR40275481): Abs. 2 erste zehn Überstunden, höchstens 50 % des Grundlohns, max. € 120 (gilt ab 2027);
  Abs. 3 Rest nach Tarif; Abs. 4 Überstunde = über Normalarbeitszeit; Abs. 6 Nachtarbeit überwiegend 19–7 Uhr: Abs. 1 +50 %.
- usp.gv.at „Veröffentlichung im BGBl: EStG (IA 666)“: 2026 € 170 / 15 h, 2024–2025 € 200, ab 2027 € 120 / 10 h.
- Parlament Budgetdienst (16.1.2026): bis 2023 € 86 / 10 h, PAG 2024 → € 120; 2024–2025 befristet 18 h / € 200.
- Parlament IA 740/A (25.2.2026): Ausdehnung auf Teilzeit-Mehrstunden nur beantragt, nicht beschlossen.
- WKO-Broschüre Versteuerung von Zulagen und Zuschlägen (Stand März 2026): 25 % Mehrarbeitszuschlag nach AZG nicht
  begünstigt; Zuschlag nur begünstigt, wenn Grundlohn ausbezahlt (nicht bei Zeitausgleich für die Grundstunde);
  Überstundengrundlohn und -zuschläge SV-pflichtig; Pauschale aufteilen; nicht genutzte Stunden kein Übertrag.
- RIS/Jusline § 10 AZG (Fassung seit 1.9.2018): 50 % oder Zeitausgleich, Zuschlag im Zeitausgleich berücksichtigen;
  Abgeltungsart Vereinbarung → KV → BV → Geld; Abs. 3 Normallohn, Akkord 13 Wochen, KV kann abweichen;
  Abs. 4 Wahlrecht über 10 h/Tag bzw. 50 h/Woche, spätestens Ende des Abrechnungszeitraums.
- RIS/Jusline § 19d AZG (seit 1.1.2024): Mehrarbeit 25 %, zuschlagsfrei bei 1:1-Ausgleich im Quartal/3 Monaten
  oder bei Gleitzeit; KV < 40 h; nur höchster Zuschlag; Zeitausgleich vereinbar; KV kann abweichen.
- usp.gv.at Überstunden und Höchstarbeitszeit: 12 h/Tag, 60 h/Woche, 20 Überstunden/Woche, 48 h im Schnitt von 17 Wochen,
  Ablehnungsrecht und Wahlrecht über 10/50 h, Strafen € 72 bis 1.815 (Wiederholung € 145 bis 1.815).
- AK Wien „Überstunden“: 1:1-Vereinbarung verboten, Ablehnung aus wichtigen Gründen, Kündigung binnen 2 Wochen anfechten,
  Pauschale (Jahresdurchschnitt, nicht einseitig kürzbar), Verfallsfristen, Aufzeichnungen.
- WKO „Abgeltung von Überstunden“: Teiler 173 bei 40 h; KV: 158 Handel Angestellte, 150 Rahmen-KV Gewerbe/Handwerk,
  143 Arbeiter Eisen- und Metallgewerbe; 167 für Mehrstunden in Handel/Metall.
- usp.gv.at Jugendliche: Überstunden erst ab 16 und nur Vor- und Abschlussarbeiten, ½ h/Tag, 3 h/Woche, 50 %.
Weggelassen (heute nicht amtlich prüfbar / zu individuell): konkrete Lohnsteuersätze auf Überstunden, Höhe der
SV-Beiträge auf Überstunden, KV-Zuschläge einzelner Branchen außer den WKO-Teilern, Verfallsfristen einzelner KVs,
Regelung nach 2027 (Gesetz nennt nur 2026; ab 2027 gilt der Dauertext § 68 Abs. 2).
"""
import sys
sys.path.insert(0, '/home/claude/honglifecalc/build')
from decimal import Decimal, ROUND_HALF_UP
from enrich_lib import build, table, add_top

P = '/at/ueberstunden-rechner.html'
CHK = '18. Dezember 2026'
FREI = {2026: (15, 170), 2027: (10, 120)}


def ue(m=3000, w=40, a=10, b=0, c=0, y=2026, t='sfn'):
    T = w * 4.33
    hr = m / T
    pa, pb, pcx = a * hr * 1.5, b * hr * 2, c * hr * 1.25
    zus = a * hr * .5 + b * hr + c * hr * .25
    n, cap = FREI[y]
    h2 = a + (b if t == 'kv' else 0)
    f2 = min(min(h2, n) * hr * .5, cap)
    f1 = min(b * hr, 400) if t == 'sfn' else 0
    return dict(T=T, hr=hr, pa=pa, pb=pb, pc=pcx, tot=pa + pb + pcx, zus=zus, f2=f2, f1=f1,
                za=a * 1.5 + b * 2 + c * 1.25, mz=c * hr * .25)


def q(x): return Decimal(repr(x)).quantize(Decimal('0.01'), ROUND_HALF_UP)


def e(x, d=2):
    if d == 0:
        s = f'{Decimal(repr(x)).quantize(Decimal("1"), ROUND_HALF_UP):,}'
    else:
        s = f'{q(x):,.2f}'
    return '€ ' + s.replace(',', 'X').replace('.', ',').replace('X', '.')


def z(x): return (f'{x:.2f}'.rstrip('0').rstrip('.')).replace('.', ',')


D = ue()
GEH = [2000, 2500, 3000, 3500, 4000, 5000]
T_GEH = table(['Bruttogehalt (40 h)', 'Stundenlohn', '1 Überstunde mit 50 %', '10 Überstunden', 'steuerfrei 2026 (15 h)', 'steuerfrei 2027 (10 h)'],
              [[e(g, 0), e(ue(g)['hr']), e(ue(g, a=1)['tot']), e(ue(g)['tot']), e(ue(g, a=15)['f2']), e(ue(g, a=10, y=2027)['f2'])] for g in GEH])

TEILER = [('40 Stunden, Wochenstunden × 4,33 (dieser Rechner)', 40 * 4.33), ('40 Stunden, gerundet (gesetzliche Normalarbeitszeit)', 173),
          ('Mehrstunden Handel / Metall laut KV', 167), ('KV Handel, Angestellte (Überstunden)', 158),
          ('Rahmen-KV Gewerbe, Handwerk, Dienstleistung', 150), ('KV Arbeiter Eisen- und Metallgewerbe', 143)]
T_TEIL = table(['Teiler', 'Wert', 'Stundenlohn bei € 3.000', '10 Überstunden mit 50 %'],
               [[n, '1/' + z(round(v, 1)), e(3000 / v), e(10 * 3000 / v * 1.5)] for n, v in TEILER])

E1 = D
E2 = ue(4000, 40, 15)
E2b = ue(4000, 40, 15, y=2027)
E3 = ue(2500, 38.5, 8)
E4 = ue(1800, 25, 0, 0, 6)
E5 = ue(3200, 40, 0, 8, 0, t='sfn')
E6 = ue(3200, 40, 0, 8, 0, t='kv')
E7 = ue(3500, 40, 20)
E7b = ue(3500, 40, 20, y=2027)

T_EX = table(['Fall', 'Eingaben', 'Überstundenentgelt brutto', 'davon Zuschläge', 'steuerfrei'],
             [['Vollzeit, Standardfall', '€ 3.000, 40 h, 10 × 50 %', e(E1['tot']), e(E1['zus']), e(E1['f2']) + ' (2026)'],
              ['Viele Überstunden', '€ 4.000, 40 h, 15 × 50 %', e(E2['tot']), e(E2['zus']), e(E2['f2']) + ' (2026) / ' + e(E2b['f2']) + ' (2027)'],
              ['KV mit 38,5 Stunden', '€ 2.500, 38,5 h, 8 × 50 %', e(E3['tot']), e(E3['zus']), e(E3['f2']) + ' (2026)'],
              ['Teilzeit', '€ 1.800, 25 h, 6 Mehrstunden × 25 %', e(E4['tot']), e(E4['zus']), e(0) + ' (Mehrarbeitszuschlag)'],
              ['Sonntag', '€ 3.200, 40 h, 8 × 100 %', e(E5['tot']), e(E5['zus']), e(E5['f1']) + ' (§ 68 Abs. 1)'],
              ['Spitzenmonat', '€ 3.500, 40 h, 20 × 50 %', e(E7['tot']), e(E7['zus']), e(E7['f2']) + ' (2026) / ' + e(E7b['f2']) + ' (2027)']])

form = ('<form class="card" id="form" onsubmit="return false"><h2>Ihre Angaben</h2>'
        '<label class="f"><span>Bruttogehalt pro Monat (€)</span><input id="m" inputmode="decimal" value="3.000"><small>Grundgehalt ohne 13. und 14. Gehalt.</small></label>'
        '<label class="f"><span>Wochenstunden laut Vertrag</span><input id="w" inputmode="decimal" value="40"><small>Teiler = Wochenstunden × 4,33 (40 h → 1/173). Ihr KV kann einen anderen Teiler vorsehen.</small></label>'
        '<label class="f"><span>Überstunden mit 50 % Zuschlag</span><input id="a" inputmode="decimal" value="10"></label>'
        '<label class="f"><span>Überstunden mit 100 % Zuschlag</span><input id="b" inputmode="decimal" value="0"><small>Nur wenn Ihr Kollektivvertrag 100 % vorsieht.</small></label>'
        '<label class="f"><span>Die 100 %-Stunden sind …</span><select id="t"><option value="sfn" selected>Sonntag, Feiertag oder Nacht</option><option value="kv">normale Werktags-Überstunden</option></select><small>Entscheidet, welcher Steuerfreibetrag gilt (§ 68 Abs. 1 oder Abs. 2 EStG).</small></label>'
        '<label class="f"><span>Mehrstunden Teilzeit mit 25 % Zuschlag</span><input id="c" inputmode="decimal" value="0"></label>'
        '<label class="f"><span>Abrechnungsjahr</span><select id="y"><option value="2026" selected>2026 (15 Stunden, max. € 170 steuerfrei)</option><option value="2027">2027 (10 Stunden, max. € 120 steuerfrei)</option></select></label>'
        '</form>')

calc = r'''function calc(){const m=num('m'),w=num('w')||40,T=w*4.33,hr=m/T,a=num('a'),b=num('b'),c=num('c'),pa=a*hr*1.5,pb=b*hr*2,pcx=c*hr*1.25,t=pa+pb+pcx;
 const y=$('y')?$('y').value:'2026',F={'2026':[15,170],'2027':[10,120]}[y]||[15,170],typ=$('t')?$('t').value:'sfn',h2=a+(typ==='kv'?b:0),f2=Math.min(Math.min(h2,F[0])*hr*.5,F[1]),f1=typ==='sfn'?Math.min(b*hr,400):0,za=a*1.5+b*2+c*1.25;
 const nf=x=>new Intl.NumberFormat(LOC,{maximumFractionDigits:2}).format(x);
 const r=[['Stundenlohn (1/'+T.toFixed(1).replace('.',',')+')',mf(hr,2)],['50 %-Überstunden',mf(pa,2)],['100 %-Überstunden',mf(pb,2)],['25 %-Mehrstunden',mf(pcx,2)],['Davon Zuschläge',mf(a*hr*.5+b*hr+c*hr*.25,2)],['Stattdessen Zeitausgleich',nf(za)+' Stunden frei'],
  ['Steuerfrei nach § 68 Abs. 2 ('+y+': erste '+F[0]+' Überstunden, max. '+mf(F[1])+')',mf(f2,2)]];
 if(typ==='sfn'&&b>0)r.push(['Steuerfrei nach § 68 Abs. 1 (Sonn-, Feiertag, Nacht; gemeinsam mit anderen Zulagen max. € 400)',mf(f1,2)]);
 if(c>0)r.push(['Mehrarbeitszuschlag Teilzeit (steuerpflichtig)',mf(c*hr*.25,2)]);
 return big('Überstundenentgelt (brutto)',mf(t,2),nf(a+b+c)+' Stunden · '+y)+kv(r)+'<p class="note">Steuerfrei sind nur Zuschläge, nicht der Grundlohn der Überstunde. Sozialversicherung fällt auf alles an.</p>'}'''

ART = f'''<h2 id="steuerfrei">Wie viele Überstunden sind 2026 steuerfrei?</h2>
<p>2026 sind die Zuschläge für die ersten <b>15 Überstunden</b> im Monat steuerfrei, höchstens 50 % des Grundlohns und insgesamt höchstens € 170 im Monat. Ab Jänner 2027 sinkt das nach derzeitigem Gesetz wieder auf 10 Überstunden und € 120. Diese Regel steht in § 68 Abs. 2 Einkommensteuergesetz (EStG). Die Sonderregel für 2026 wurde am 18. Februar 2026 im Bundesgesetzblatt kundgemacht (BGBl. I Nr. 4/2026) und gilt rückwirkend ab Jänner. Ihr Dienstgeber musste die Monate davor bis Ende Mai 2026 neu abrechnen (das heißt Aufrollung).</p>
<p>Wichtig ist das Wort „Zuschläge“. Steuerfrei ist nur der Aufschlag auf die Stunde, nicht die Stunde selbst. Wer € 3.000 brutto bei 40 Stunden verdient, bekommt pro Überstunde {e(D['hr'])} Grundlohn plus {e(D['hr'] * .5)} Zuschlag. Nur diese {e(D['hr'] * .5)} sind steuerfrei, der Grundlohn wird ganz normal versteuert.</p>
''' + table(['Jahr', 'begünstigte Überstunden pro Monat', 'steuerfrei höchstens', 'Rechtsgrundlage'], [
    ['bis 2023', '10', '€ 86', '§ 68 Abs. 2 EStG (alte Fassung)'],
    ['2024 und 2025', '18', '€ 200', 'befristete Erhöhung'],
    ['2026', '15', '€ 170', '§ 124b Z 440 lit. c EStG, BGBl. I Nr. 4/2026'],
    ['ab 2027', '10', '€ 120', '§ 68 Abs. 2 EStG (Dauerregel)']]) + f'''
<p class="note">Immer zusätzlich: höchstens 50 % des Grundlohns pro Stunde. Nicht ausgeschöpfte Stunden verfallen am Monatsende, sie wandern nicht ins nächste Monat.</p>
<p>Die € 170 erreichen Sie erst bei einem Stundenlohn ab etwa € 22,67 und vollen 15 Überstunden. Darunter bleibt der ganze 50 %-Zuschlag der ersten 15 Stunden steuerfrei. Ab 2027 ist bei 10 Stunden ab einem Stundenlohn von € 24 Schluss. Wer heuer regelmäßig 15 Überstunden macht, spürt den Rückgang im Jänner auf dem Gehaltszettel.</p>

<h2 id="berechnen">Überstunden berechnen: so rechnet der Rechner</h2>
<p>Zuerst braucht man den Stundenlohn. Bei einem Monatsgehalt teilt man es durch den Teiler. Der Teiler ist die Zahl der bezahlten Stunden pro Monat: Wochenstunden mal 4,33, weil ein Monat im Schnitt 4,33 Wochen hat. Bei 40 Stunden sind das rund 173 Stunden, also spricht man vom „Teiler 1/173“.</p>
<p>Beispiel mit € 3.000 brutto: 3.000 ÷ 173,2 = <b>{e(D['hr'])}</b> pro Stunde. Eine Überstunde mit 50 % Zuschlag bringt {e(D['hr'] * 1.5)}. Zehn Überstunden bringen {e(D['tot'])} brutto.</p>
<p>Die Formel dazu: Überstundenentgelt = Stundenlohn × Stunden × (1 + Zuschlag). Bei 50 % ist der Faktor 1,5, bei 100 % ist er 2, bei Teilzeit-Mehrstunden mit 25 % ist er 1,25. Das 13. und 14. Gehalt bleiben im Rechner außen vor. Ob sie in den Stundenlohn einfließen, regelt Ihr Kollektivvertrag (KV) über einen eigenen Teiler, dazu weiter unten mehr.</p>
<div id="gehalt-tabelle">{T_GEH}</div>
<p class="note">Berechnet mit der Formel dieses Rechners: Stundenlohn = Gehalt ÷ (40 × 4,33). Steuerfrei = 50 %-Zuschlag der begünstigten Stunden, höchstens € 170 (2026) bzw. € 120 (2027).</p>

<h2 id="zuschlag">50 % Zuschlag oder Zeitausgleich 1 : 1,5</h2>
<p>Laut § 10 Arbeitszeitgesetz (AZG) gibt es für jede Überstunde entweder 50 % Zuschlag oder Zeitausgleich. Beim Zeitausgleich muss der Zuschlag mit drin sein. Aus einer Überstunde werden also 1,5 Stunden Freizeit. Zehn Überstunden ergeben {z(D['za'])} Stunden frei, das sind fast zwei ganze Arbeitstage.</p>
<p>Was gilt, wenn nichts vereinbart ist? Zuerst zählt die Vereinbarung mit dem Dienstgeber, dann der Kollektivvertrag, dann eine Betriebsvereinbarung. Steht nirgends etwas, gibt es Geld. Ab der 11. Stunde am Tag oder ab der 51. Stunde in der Woche entscheiden Sie selbst, ob Sie Geld oder Zeitausgleich wollen. Sagen Sie das möglichst früh, spätestens bis zum Ende des Abrechnungszeitraums.</p>
<p>Eine Abmachung „Überstunde gegen eine Stunde frei“ ist nicht erlaubt. Der Zuschlag steht trotzdem zu, und die Arbeiterkammer rät, ihn nachzufordern, solange er nicht verfallen ist. Arbeitsverträge und Kollektivverträge können Verfallsfristen vorsehen. Ich würde offene Überstunden deshalb schriftlich geltend machen, nicht erst beim Austritt.</p>
<p>Steuerlich ist Geld oft günstiger als man denkt. Nimmt man die Grundstunde als Zeitausgleich und lässt sich nur den Zuschlag auszahlen, ist dieser Zuschlag laut Wirtschaftskammer nicht steuerfrei. Die Begünstigung setzt voraus, dass auch der Grundlohn der Überstunde ausbezahlt wird.</p>

<h2 id="beispiele">Rechenbeispiele mit typischen Gehältern</h2>
<div id="ex-tabelle">{T_EX}</div>
<p class="note">Alle Beträge mit diesem Rechner berechnet, ohne 13./14. Gehalt im Teiler.</p>
<h3>€ 4.000 brutto und 15 Überstunden</h3>
<p>Der Stundenlohn liegt bei {e(E2['hr'])}. 15 Überstunden bringen {e(E2['tot'])}, davon {e(E2['zus'])} Zuschläge. Steuerfrei wären das ganze {e(E2['zus'])}, aber der Deckel greift: 2026 bleiben {e(E2['f2'])} steuerfrei. Im Jahr 2027 zählen nur noch 10 Stunden, und der Freibetrag sinkt auf {e(E2b['f2'])}. Der Rest des Zuschlags wird mit dem normalen Lohnsteuertarif versteuert.</p>
<h3>Kollektivvertrag mit 38,5 Stunden</h3>
<p>Viele KVs haben eine kürzere Normalarbeitszeit als 40 Stunden. Mit 38,5 Stunden ist der Teiler {z(round(38.5 * 4.33, 1))}, der Stundenlohn bei € 2.500 also {e(E3['hr'])}. Acht Überstunden bringen {e(E3['tot'])}. Was für die Stunden zwischen 38,5 und 40 gezahlt wird, regelt der KV. Laut Wirtschaftskammer sind Zuschläge für diese Stunden ebenfalls nach § 68 Abs. 2 begünstigt.</p>
<h3>Sonntag mit 100 % Zuschlag</h3>
<p>€ 3.200 brutto, acht Stunden an einem Sonntag mit 100 % laut KV: Das ergibt {e(E5['tot'])}, davon {e(E5['zus'])} Zuschlag. Weil es Sonntagsarbeit ist, fällt der Zuschlag unter § 68 Abs. 1. Dort sind Sonntags-, Feiertags- und Nachtzuschläge samt dazugehörigen Überstundenzuschlägen gemeinsam mit Schmutz-, Erschwernis- und Gefahrenzulagen bis <b>€ 400</b> im Monat steuerfrei. Wären es normale Werktags-Überstunden mit 100 % laut KV, würde nur der Freibetrag nach Abs. 2 gelten: höchstens 50 % des Grundlohns, hier {e(E6['f2'])}.</p>
<h3>Spitzenmonat mit 20 Überstunden</h3>
<p>Bei € 3.500 und 20 Überstunden kommen {e(E7['tot'])} dazu. Begünstigt sind 2026 nur die ersten 15 Stunden: {e(E7['f2'])} steuerfrei. 2027 sind es {e(E7b['f2'])}. 20 Überstunden in einer einzigen Woche wären übrigens das gesetzliche Maximum.</p>

<h2 id="teilzeit">Überstunden bei Teilzeit: Mehrarbeit mit 25 %</h2>
<p>Wer Teilzeit arbeitet und mehr Stunden macht als vereinbart, leistet zuerst Mehrarbeit, noch keine Überstunden. Überstunden sind es erst über der Normalarbeitszeit einer Vollzeitkraft. Für Mehrarbeitsstunden gibt es nach § 19d AZG einen Zuschlag von 25 %.</p>
<p>Beispiel: 25 Wochenstunden, € 1.800 brutto, sechs Mehrstunden. Der Stundenlohn ist {e(E4['hr'])}, die sechs Stunden bringen {e(E4['tot'])}, davon {e(E4['mz'])} Zuschlag. Dieser Zuschlag ist steuerpflichtig. Den Freibetrag nach § 68 Abs. 2 gibt es für den 25 %-Zuschlag nicht. Ein Antrag im Parlament vom Februar 2026 wollte das ändern, beschlossen ist er nicht.</p>
<p>Der Zuschlag entfällt in zwei Fällen: wenn die Mehrstunden innerhalb des Kalendervierteljahres (oder eines anderen festgelegten Zeitraums von drei Monaten) 1 : 1 durch Freizeit ausgeglichen werden, oder bei Gleitzeit, wenn die vereinbarte Arbeitszeit im Schnitt der Gleitzeitperiode nicht überschritten wird. Treffen mehrere Zuschläge zusammen, gibt es nur den höchsten. Der Kollektivvertrag darf abweichen.</p>
<p>Eine Teilzeitkraft muss Mehrarbeit nur leisten, wenn es dafür eine Grundlage im Gesetz, im KV oder im Vertrag gibt, wenn erhöhter Arbeitsbedarf besteht und keine berücksichtigungswürdigen eigenen Interessen dagegen sprechen, etwa Kinderbetreuung.</p>

<h2 id="teiler">Welcher Teiler gilt in meinem Kollektivvertrag?</h2>
<p>Der Teiler macht bei gleichem Gehalt einen spürbaren Unterschied. Je kleiner der Teiler, desto höher der Stundenlohn. Einige KVs rechnen damit die Sonderzahlungen teilweise in die Überstunde ein. Die Wirtschaftskammer nennt für den Grundlohn der Überstunde diese Beispiele:</p>
<div id="teiler-tabelle">{T_TEIL}</div>
<p class="note">Teiler-Beispiele laut WKO „Abgeltung von Überstunden“. Die KV-Teiler gelten oft nur für Überstunden, nicht für Mehrstunden bei Teilzeit. Ihren Teiler finden Sie im KV oder auf dem Gehaltszettel.</p>
<p>Im Metallgewerbe bringt dieselbe Überstunde bei € 3.000 also {e(3000/143*1.5-3000/173.2*1.5)} mehr als mit Wochenstunden × 4,33, bei zehn Überstunden {e(10*(3000/143*1.5-3000/173.2*1.5))}. Wer im Handel oder im Gewerbe arbeitet, sollte im Rechner nicht einfach 40 Stunden eintippen, sondern den Stundenlohn mit dem eigenen Teiler gegenprüfen.</p>

<h2 id="hoechstgrenzen">Wie viele Überstunden darf man machen?</h2>
''' + table(['Grenze', 'Wert', 'Hinweis'], [
    ['Arbeitszeit pro Tag', '12 Stunden', 'inkl. Überstunden'],
    ['Arbeitszeit pro Woche', '60 Stunden', 'inkl. Überstunden'],
    ['Überstunden pro Woche', '20 Stunden', 'bei erhöhtem Arbeitsbedarf'],
    ['Durchschnitt', '48 Stunden pro Woche', 'über 17 Wochen, KV kann verlängern'],
    ['Ablehnung ohne Grund', 'ab der 11. Stunde am Tag bzw. der 51. in der Woche', 'kein Nachteil erlaubt'],
    ['Jugendliche ab 16', '½ Stunde pro Tag, 3 pro Woche', 'nur Vor- und Abschlussarbeiten, 50 % Zuschlag']]) + '''
<p>Die normale Arbeitszeit ist in Österreich 8 Stunden am Tag und 40 in der Woche. Was darüber liegt, ist eine Überstunde. Mehr als 12 Stunden am Tag oder 60 in der Woche sind nur in Ausnahmen erlaubt, etwa bei Arbeitsbereitschaft oder mit Zustimmung des Arbeitsinspektorats. Für Verstöße drohen dem Dienstgeber laut Unternehmensserviceportal Strafen von € 72 bis € 1.815.</p>
<p>Muss ich Überstunden machen? Grundsätzlich ja, wenn es vereinbart ist und der Betrieb sie braucht. Wichtige persönliche Gründe wie Kinderbetreuung oder ein dringender Arzttermin gehen aber vor. Kündigt der Dienstgeber, weil Sie Überstunden abgelehnt haben, können Sie die Kündigung binnen zwei Wochen beim Arbeits- und Sozialgericht anfechten.</p>
<p>Für Jugendliche unter 18, also auch die meisten Lehrlinge, gibt es eigene Regeln. Unter 16 sind gar keine Überstunden erlaubt. Ab 16 sind nur Vor- und Abschlussarbeiten erlaubt, höchstens eine halbe Stunde am Tag und drei Stunden in der Woche, ebenfalls mit 50 % Zuschlag.</p>

<h2 id="steuer">Wie werden Überstunden versteuert?</h2>
<p>Der Grundlohn der Überstunde ist ganz normales laufendes Einkommen. Er wird mit dem Monatslohn zusammengerechnet und nach Tarif versteuert. Die Zuschläge sind bis zum Freibetrag steuerfrei, der Rest wird ebenfalls nach Tarif versteuert. Darum erscheint das Netto einer Überstunde oft niedriger als erwartet: Die Steuer trifft das obere Ende Ihres Einkommens.</p>
<p>Sozialversicherung zahlen Sie auf alles, auch auf steuerfreie Zuschläge. Der Freibetrag gilt nur für die Lohnsteuer. Auf der monatlichen Gehaltsabrechnung stehen steuerfreie Zuschläge meist in einer eigenen Zeile. Fehlt sie, obwohl Sie Überstunden ausbezahlt bekommen haben, lohnt sich eine Nachfrage in der Lohnverrechnung.</p>
<p>Bei einer Überstundenpauschale teilt der Dienstgeber den Betrag in Grundlohn und Zuschlag auf. Steuerfrei ist dann nur der Zuschlagsanteil der begünstigten Stunden. Die Pauschale muss im Jahresschnitt die tatsächlich geleisteten Überstunden abdecken. Reicht sie nicht, sind die fehlenden Stunden extra zu zahlen. Sie darf außerdem nicht einseitig gekürzt werden, wenn Sie einmal weniger arbeiten.</p>

<h2 id="wenn">Was ändert sich, wenn …</h2>
<p><b>… ich überwiegend nachts arbeite?</b> Liegt Ihre Normalarbeitszeit im Monat überwiegend zwischen 19 und 7 Uhr, erhöht sich der Freibetrag nach § 68 Abs. 1 um 50 %, also auf € 600.</p>
<p><b>… ich am Feiertag arbeite?</b> Das Feiertagsarbeitsentgelt nach dem Arbeitsruhegesetz ist seit 2026 wieder steuerfrei, zusammen mit den anderen Zulagen nach § 68 Abs. 1 bis € 400 im Monat. 2025 war es nach einem Urteil des Bundesfinanzgerichts steuerpflichtig.</p>
<p><b>… der Monat wechselt ins Jahr 2027?</b> Das Gesetz knüpft an den Lohnzahlungszeitraum an, also den Monat, für den abgerechnet wird. Die Dezember-Abrechnung 2026 läuft noch mit 15 Stunden und € 170, die Jänner-Abrechnung 2027 mit 10 Stunden und € 120. Werden alte Überstunden erst später nachgezahlt, fragen Sie in der Lohnverrechnung nach, wie sie zugeordnet werden.</p>
<p><b>… ich Gleitzeit habe?</b> Bei Gleitzeit und anderen flexiblen Modellen zählt laut Unternehmensserviceportal erst das Überschreiten der durchschnittlichen wöchentlichen Normalarbeitszeit als Überstunde. Ein langer Tag allein reicht also nicht. Wie die Periode abgerechnet wird, steht in der Gleitzeitvereinbarung.</p>
'''

FAQ = [
    ('Wie viele Überstunden sind in Österreich 2026 steuerfrei?',
     'Die Zuschläge für die ersten 15 Überstunden im Monat, höchstens 50 % des Grundlohns und insgesamt höchstens € 170 pro Monat (§ 124b Z 440 lit. c EStG). Der Grundlohn der Überstunde wird normal versteuert.'),
    ('Wie viele Überstunden sind 2027 steuerfrei?',
     'Nach derzeitigem Gesetz die Zuschläge für die ersten 10 Überstunden im Monat, höchstens 50 % des Grundlohns und höchstens € 120 (§ 68 Abs. 2 EStG). Die Erhöhung auf 15 Stunden und € 170 gilt nur für 2026.'),
    ('Wie hoch ist der Überstundenzuschlag?',
     'Mindestens 50 % des Stundenlohns (§ 10 AZG). Viele Kollektivverträge sehen für Sonntag, Feiertag oder Nacht 100 % vor. Bei Teilzeit gibt es für Mehrarbeit 25 %.'),
    ('Wie viel bringen 10 Überstunden bei € 3.000 brutto und 40 Stunden?',
     f'Der Stundenlohn ist {e(D["hr"])}. Mit 50 % Zuschlag ergeben zehn Überstunden {e(D["tot"])} brutto, davon {e(D["zus"])} Zuschlag. 2026 ist der ganze Zuschlag steuerfrei.'),
    ('Wie viele Stunden Zeitausgleich bekomme ich für eine Überstunde?',
     'Eineinhalb Stunden (1 : 1,5), bei 100 % Zuschlag zwei Stunden. Ein Ausgleich 1 : 1 ist für Überstunden nicht zulässig; bei Teilzeit-Mehrarbeit ist 1 : 1 innerhalb von drei Monaten zuschlagsfrei.'),
    ('Wie viele Überstunden darf man in der Woche machen?',
     'Bis zu 20 Überstunden pro Woche bei erhöhtem Arbeitsbedarf. Insgesamt höchstens 12 Stunden am Tag und 60 in der Woche, im Schnitt von 17 Wochen höchstens 48 Stunden.'),
    ('Muss ich Überstunden machen?',
     'Wenn es vereinbart ist und der Betrieb sie braucht, grundsätzlich ja. Wichtige Gründe wie Kinderbetreuung gehen vor. Ab der 11. Stunde am Tag oder der 51. in der Woche dürfen Sie ohne Begründung ablehnen.'),
    ('Sind Überstundenzuschläge bei Teilzeit steuerfrei?',
     'Der 25 %-Mehrarbeitszuschlag nach § 19d AZG ist nicht steuerfrei. Erst echte Überstunden über der Vollzeit-Normalarbeitszeit fallen unter den Freibetrag nach § 68 Abs. 2 EStG.'),
    ('Wie werden ausgezahlte Überstunden versteuert?',
     'Grundlohn und der Teil der Zuschläge über dem Freibetrag werden mit dem laufenden Gehalt nach Tarif versteuert. Sozialversicherung fällt auf den gesamten Betrag an, auch auf steuerfreie Zuschläge.'),
    ('Wie viele Überstunden darf ein Lehrling machen?',
     'Für Jugendliche unter 18 gilt: unter 16 gar keine, ab 16 nur für Vor- und Abschlussarbeiten, höchstens eine halbe Stunde am Tag und drei Stunden pro Woche, mit 50 % Zuschlag.'),
    ('Was ist eine Überstundenpauschale?',
     'Ein fixer Monatsbetrag, der die durchschnittlichen Überstunden abgilt. Er muss im Jahresschnitt reichen, sonst sind die übrigen Stunden extra zu zahlen. Einseitig kürzen darf der Dienstgeber ihn nicht.'),
]

SRC = (f'<p class="note">Quellen (geprüft am {CHK}): '
       '<a href="https://www.ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2026_I_4/BGBLA_2026_I_4.pdf" rel="nofollow">RIS – BGBl. I Nr. 4/2026 (§ 68 EStG, § 124b Z 440)</a>; '
       '<a href="https://ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2026_I_43/BGBLA_2026_I_43.pdf" rel="nofollow">RIS – BGBl. I Nr. 43/2026</a>; '
       '<a href="https://ris.bka.gv.at/Dokumente/Bundesnormen/NOR40275481/NOR40275481.pdf" rel="nofollow">RIS – § 68 EStG</a>; '
       '<a href="https://www.usp.gv.at/aktuelles/gesetzliche-neuerungen/Bundesgesetzblatt/estg-ia-666.html" rel="nofollow">USP – Änderung EStG 2026</a>; '
       '<a href="https://www.parlament.gv.at/dokument/budgetdienst/analysen-zu-gesetzen/BD-Steuerliche-Beguenstigung-Ueberstundenzuschlaege-und-Beleglotterie.pdf" rel="nofollow">Parlament – Budgetdienst</a>; '
       '<a href="https://www.jusline.at/gesetz/azg/paragraf/10" rel="nofollow">§ 10 AZG</a>; '
       '<a href="https://www.jusline.at/gesetz/azg/paragraf/19d" rel="nofollow">§ 19d AZG</a>; '
       '<a href="https://www.usp.gv.at/themen/mitarbeiter-und-gesundheit/urlaub-und-arbeitszeit/ueberstunden-und-hoechstarbeitszeit.html" rel="nofollow">USP – Überstunden und Höchstarbeitszeit</a>; '
       '<a href="https://www.usp.gv.at/themen/mitarbeiter-und-gesundheit/urlaub-und-arbeitszeit/weitere-informationen-zu-urlaub-und-arbeitszeit/sonderregelungen-arbeitszeit-jugendliche.html" rel="nofollow">USP – Jugendliche</a>; '
       '<a href="https://wien.arbeiterkammer.at/beratung/arbeitundrecht/arbeitszeit/sonderformenderarbeitszeit/Ueberstunden.html" rel="nofollow">AK Wien – Überstunden</a>; '
       '<a href="https://www.wko.at/service/arbeitsrecht-sozialrecht/Abgeltung_von_Ueberstunden.html" rel="nofollow">WKO – Abgeltung von Überstunden</a>; '
       '<a href="https://www.wko.at/ktn/steuern/versteuerung-zulagen-zuschlaege-broschuere.pdf" rel="nofollow">WKO – Versteuerung von Zulagen und Zuschlägen</a>. '
       'Beispiele mit der Formel dieses Rechners berechnet. Unverbindliche Schätzung; maßgeblich sind Kollektivvertrag und Lohnverrechnung.</p>')

ART += '<h2 id="faq" style="margin-top:22px">Häufige Fragen</h2>' + ''.join(f'<h3>{q_}</h3><p>{a_}</p>' for q_, a_ in FAQ) + SRC

TITLE = 'Überstunden-Rechner Österreich 2026: steuerfrei 15 h / € 170'
DESC = 'Überstunden berechnen: 50 % Zuschlag oder Zeitausgleich 1:1,5. Steuerfrei 2026 die ersten 15 Überstunden bis € 170, ab 2027 10 h bis € 120. Teilzeit 25 %.'

if __name__ == '__main__':
    out = build(P, TITLE, DESC, ART, FAQ, form=form, calc=calc)
    add_top(out, [('Von', 'Hong Life Calculators'), ('Geprüft am', CHK), ('Quellen', 'RIS, USP, Parlament, AK, WKO')],
            [('form', 'Rechner'), ('steuerfrei', 'Steuerfrei 2026/2027'), ('berechnen', 'So wird gerechnet'),
             ('zuschlag', 'Zuschlag oder Zeitausgleich'), ('beispiele', 'Rechenbeispiele'), ('teilzeit', 'Teilzeit: Mehrarbeit'),
             ('teiler', 'Teiler laut KV'), ('hoechstgrenzen', 'Höchstgrenzen'), ('steuer', 'Versteuerung'),
             ('wenn', 'Was ändert sich, wenn …'), ('faq', 'Häufige Fragen')], 'Auf dieser Seite',
            views=('#gehalt-tabelle', 'de'))
    print(out)
    for k, v in [('D', D), ('E2', E2), ('E2b', E2b), ('E3', E3), ('E4', E4), ('E5', E5), ('E6', E6), ('E7', E7), ('E7b', E7b)]:
        print(k, {a: round(b, 2) for a, b in v.items()})
