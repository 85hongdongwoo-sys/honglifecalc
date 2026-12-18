"""/ch/ueberstunden-rechner.html (2026-12-18) — Deutsch (Schweiz, «ss», CHF mit ’).

Rechnerformel (Original): Stundenlohn = Monatslohn × 12 ÷ (52 × Wochenstunden); Überstundenlohn = Stunden × Stundenlohn
× (1 + Zuschlag), Zuschlag 25 % oder 0 % (schriftlich wegbedungen). Formel korrekt (Art. 321c Abs. 3 OR).
Fehler im Original: Bei «0 % wegbedungen» rechnete der Rechner auch Überzeit (über 45/50 h) ohne Zuschlag, obwohl der
Überzeitzuschlag nach Art. 13 ArG nicht wegbedungen werden kann. Behoben.
Rechner erweitert (Input-IDs m, w, h, z bleiben; Voreinstellung 6’500 / 42 / 10 / 25 % → CHF 446.43 wie vorher):
  - #z zusätzlich «50 % (höherer Zuschlag laut GAV oder Vertrag)» – laut SECO darf ein höherer Zuschlag vereinbart werden.
  - neu #u «davon Überzeit» (Stunden über 45/50 h pro Woche), #g Betriebsart/Höchstarbeitszeit (45 h Büro/technisch/
    Verkauf Grossbetrieb: Zuschlag erst ab der 61. Überzeitstunde im Kalenderjahr; 45 h Industrie und 50 h übrige:
    ab der 1. Stunde), #j bisherige Überzeit im Kalenderjahr.
  - Ausgabe: Aufteilung Überstunden/Überzeit, zwingender Überzeitzuschlag, Überzeitstand im Jahr gegen 170/140 h,
    Freizeitausgleich gleicher Dauer, AHV/IV/EO-Arbeitnehmeranteil 5,3 % auf den Überstundenlohn.
Rechner seitenintern (keine gemeinsame JS-Datei; /de/ und /at/ haben eigene Rechner); kein Patch-Skript.

Geprüft am 18.12.2026:
- SECO FAQ Überstunden (seco.admin.ch/de/faq-ueberstunden): Überstunden = über Vertragszeit (Vertrag, GAV, NAV, sonst
  übliche Zeit, Art. 321c Abs. 1 OR); Teilzeit misst an eigener Vertragszeit, Vertrag darf Vergütung auf Stunden über der
  betriebsüblichen Zeit beschränken; Pflicht nur wenn notwendig, zumutbar, nicht überlastend, ArG eingehalten;
  Überzeit über 45 h (Industrie, Büro, technische Angestellte, Verkauf in Grossbetrieben Detailhandel > 50 AN) bzw. 50 h;
  Beispiel 52 h Industrie mit 40-h-Vertrag = 7 h Überzeit + 5 h Überstunden; Überstundenvergütung schriftlich
  wegbedingbar, Überzeit nicht; Büro/technisch/Verkauf Zuschlag erst über 60 h im Kalenderjahr (Art. 13 Abs. 1 ArG);
  angeordnete Stunden immer, nicht angeordnete wenn notwendig + gemeldet; Kader; Zuschlag < 25 % oder > 25 % vereinbar;
  Lohn + mind. 25 % (Art. 321c Abs. 3) oder Freizeit mind. gleicher Dauer mit Einverständnis (Abs. 2).
- SECO «Arbeits- und Ruhezeiten» (seco.admin.ch/de/arbeits-und-ruhezeiten): Überzeit max. 2 h/Tag, 170 h (45-h) bzw.
  140 h (50-h) pro Kalenderjahr; nur Tages-/Abendarbeit an Werktagen; 25 % Zuschlag, Freizeit 1:1 nur mit Einverständnis;
  Tagesarbeit 6–20, Abend 20–23 Uhr; Arbeitszeit inkl. Pausen und Überzeit innerhalb 14 h; Ruhezeit 11 h;
  Arbeitszeitunterlagen mind. 5 Jahre aufbewahren (Art. 46 ArG, Art. 73 ArGV 1).
- SECO Wegleitung zum ArG und zu den ArGV 1 und 2 (Ausgabe Bern, Dezember 2026): Art. 9, 12, 13 ArG (Wortlaut);
  Kommentar: Jahressumme Überzeit wird durch Kompensation nicht reduziert; Ausgleich innert 14 Wochen (Art. 25 ArGV 1),
  mit Einverständnis bis 12 Monate; Überstunden unter Höchstarbeitszeit nach OR, Überzeit zwingender Zuschlag;
  Art. 5 Industriebetriebe: 170 h und Zuschlag ab der ersten Stunde. Art. 31 ArG: Jugendliche max. 9 h/Tag, innert 12 h,
  bis zum vollendeten 16. Altersjahr keine Überzeit.
- ch.ch «Überstunden und Überzeit»: Definitionen; 25 %; Freizeit gleicher Dauer; Überzeit Freizeit innert 14 Wochen oder
  bis 12 Monate; Kader; 2 h/Tag, 170/140 h; Büropersonal erste 60 h ohne Zuschlag; unter 18 max. 9 h, Berufsschultage
  zählen als Arbeitszeit.
- AHV/IV Merkblatt 2.01 (Stand 1.1.2026): massgebender Lohn umfasst Entschädigungen für Überzeitarbeit; AHV 8,7 %,
  IV 1,4 %, EO 0,5 % = 10,6 %, Arbeitnehmeranteil 5,3 %.
- ESTV Wegleitung zum Lohnausweis 2026: Ziffer 1 Lohn = sämtliche Leistungen des Arbeitgebers, soweit nicht Ziffern 2–7
  (keine Steuerbefreiung für Überstunden).
Weggelassen (heute nicht amtlich prüfbar): Verjährungsfrist für Überstundenforderungen (Fedlex/OR-Volltext technisch nicht
abrufbar), ALV-Satz, Pensionskasse, Branchen-GAV-Zuschläge, Gerichtspraxis zu Freistellung/Kündigung und Beweislast,
Details Art. 17 ArGV 5 (Jugendliche ab 16).
"""
import sys
sys.path.insert(0, '/home/claude/honglifecalc/build')
from decimal import Decimal, ROUND_HALF_UP
from enrich_lib import build, table, add_top

P = '/ch/ueberstunden-rechner.html'
CHK = '18. Dezember 2026'
CHKS = '18.12.2026'

SUMMARY = ('Überstunden werden in der Schweiz 2026 mit dem Normallohn plus mindestens <b>25 %</b> Zuschlag bezahlt '
           '(Art. 321c OR), ausser der Zuschlag ist schriftlich wegbedungen oder Sie kompensieren mit Freizeit gleicher Dauer. '
           'Überzeit über 45 bzw. 50 Wochenstunden kostet zwingend 25 % Zuschlag, beim Büropersonal ab der 61. Stunde im '
           'Kalenderjahr; erlaubt sind höchstens 2 Stunden pro Tag und 170 bzw. 140 Stunden pro Jahr. Steuerfrei sind '
           'Überstunden nicht.')


def ue(m=6500, w=42, h=10, z=.25, u=0, j=0, g='b'):
    hr = m * 12 / (52 * w)
    u = min(u, h)
    fr = 60 if g == 'b' else 0
    cap = 140 if g == 'c' else 170
    uz = max(0, j + u - fr) - max(0, j - fr)
    extra = uz * hr * (.25 - z) if z < .25 else 0
    pay = h * hr * (1 + z) + extra
    return dict(hr=hr, pay=pay, zus=h * hr * z + extra, extra=extra, uz=uz, pu=(h - u) * hr * (1 + z),
                pz=u * hr * (1 + z) + extra, jt=j + u, cap=cap, ahv=pay * .053)


def q(x, d=2): return Decimal(repr(x)).quantize(Decimal('1') if d == 0 else Decimal('0.' + '0' * (d - 1) + '1'), ROUND_HALF_UP)
def chf(x, d=2): return 'CHF ' + f'{q(x, d):,.{d}f}'.replace(',', '’')


D = ue()
LOHN = [4000, 5000, 6000, 6500, 7500, 9000]
T_LOHN = table(['Monatslohn brutto', 'Stundenlohn bei 42 h', '1 Überstunde mit 25 %', '10 Überstunden mit 25 %', 'Stundenlohn bei 40 h', '10 Überstunden bei 40 h'],
               [[chf(m, 0), chf(ue(m)['hr']), chf(ue(m, h=1)['pay']), chf(ue(m)['pay']), chf(ue(m, 40)['hr']), chf(ue(m, 40)['pay'])] for m in LOHN])

# Beispiele
E1 = D
E2a = ue(7000, 42, 8, 0, 5, 0, 'b')        # Büro, Zuschlag wegbedungen, erste Überzeit des Jahres
E2b = ue(7000, 42, 8, 0, 5, 58, 'b')       # gleiche Woche, aber schon 58 h Überzeit im Jahr
E3 = ue(5800, 40, 12, 0, 7, 0, 'a')        # Industrie, SECO-Beispiel 52 h
E3o = ue(5800, 40, 12, .25, 7, 0, 'a')     # dieselbe Woche ohne Wegbedingung
E4 = ue(4200, 25.2, 6, .25)                # Teilzeit 60 % von 42 h
E5 = ue(4800, 43, 10, .25, 3, 0, 'c')      # Gastro/Gewerbe 50 h, 53 h gearbeitet
E6 = ue(8500, 42, 20, .25)                 # Monat mit 20 Überstunden

T_EX = table(['Fall', 'Eingaben', 'Überstundenlohn brutto', 'davon Zuschlag', 'Freizeit statt Geld'],
             [['Standardfall', 'CHF 6’500, 42 h, 10 Std., 25 %', chf(E1['pay']), chf(E1['zus']), '10 Std.'],
              ['Büro, Zuschlag wegbedungen, 50-h-Woche', 'CHF 7’000, 42 h, 8 Std., davon 5 Überzeit, bisher 0', chf(E2a['pay']), chf(E2a['zus']), '8 Std.'],
              ['Büro wie oben, Ende Jahr', 'wie oben, bisher 58 Std. Überzeit', chf(E2b['pay']), chf(E2b['zus']), '8 Std.'],
              ['Industrie, 52-h-Woche, wegbedungen', 'CHF 5’800, 40 h, 12 Std., davon 7 Überzeit', chf(E3['pay']), chf(E3['zus']), '12 Std.'],
              ['Teilzeit 60 %', 'CHF 4’200, 25,2 h, 6 Std., 25 %', chf(E4['pay']), chf(E4['zus']), '6 Std.'],
              ['Gewerbe (50-h-Gruppe), 53-h-Woche', 'CHF 4’800, 43 h, 10 Std., davon 3 Überzeit', chf(E5['pay']), chf(E5['zus']), '10 Std.'],
              ['Strenger Monat', 'CHF 8’500, 42 h, 20 Std., 25 %', chf(E6['pay']), chf(E6['zus']), '20 Std.']])

form = ('<form class="card" id="form" onsubmit="return false"><h2>Ihre Angaben</h2>'
        '<label class="f"><span>Bruttomonatslohn (CHF, 12×)</span><input id="m" inputmode="decimal" value="6’500"><small>Ohne 13. Monatslohn.</small></label>'
        '<label class="f"><span>Vertragliche Wochenstunden</span><input id="w" inputmode="decimal" value="42"><small>Bei Teilzeit Ihre eigenen Stunden, z. B. 25,2 bei 60 % von 42.</small></label>'
        '<label class="f"><span>Überstunden total (Stunden)</span><input id="h" inputmode="decimal" value="10"><small>Alle Stunden über Ihrer Vertragszeit, inklusive allfälliger Überzeit.</small></label>'
        '<label class="f"><span>Zuschlag laut Vertrag</span><select id="z"><option value=".25" selected>25 % (gesetzlich, Art. 321c OR)</option><option value="0">0 % (schriftlich wegbedungen)</option><option value=".5">50 % (höherer Zuschlag laut GAV oder Vertrag)</option></select></label>'
        '<label class="f"><span>Davon Überzeit (Stunden)</span><input id="u" inputmode="decimal" value="0"><small>Nur Stunden über 45 bzw. 50 h in der Woche. Für diese gilt der Zuschlag von 25 % zwingend.</small></label>'
        '<label class="f"><span>Betrieb und Höchstarbeitszeit</span><select id="g"><option value="b" selected>45 h – Büro, Technik, Verkauf Grossbetrieb</option><option value="a">45 h – Industriebetrieb</option><option value="c">50 h – alle übrigen Betriebe</option></select><small>Büro & Co.: Überzeitzuschlag erst ab der 61. Stunde im Jahr.</small></label>'
        '<label class="f"><span>Überzeit bisher im Kalenderjahr (Stunden)</span><input id="j" inputmode="decimal" value="0"></label>'
        '</form>')

calc = r'''function calc(){const m=num('m'),w=num('w')||42,h=num('h'),z=+$('z').value,hr=m*12/(52*w);
 const u=Math.min($('u')?num('u'):0,h),j=$('j')?num('j'):0,g=$('g')?$('g').value:'b',cap=g==='c'?140:170,fr=g==='b'?60:0;
 const uz=Math.max(0,j+u-fr)-Math.max(0,j-fr),ex=z<.25?uz*hr*(.25-z):0,pay=h*hr*(1+z)+ex,zs=h*hr*z+ex;
 const nf=x=>new Intl.NumberFormat(LOC,{maximumFractionDigits:2}).format(x);
 const r=[['Stundenlohn',mf(hr,2)],['Stundenlohn inkl. Zuschlag',mf(hr*(1+z),2)]];
 if(u>0)r.push(['Überstunden nach OR ('+nf(h-u)+' Std.)',mf((h-u)*hr*(1+z),2)],['Überzeit nach ArG ('+nf(u)+' Std.)',mf(u*hr*(1+z)+ex,2)]);
 r.push(['Davon Zuschlag',mf(zs,2)]);
 if(ex>0)r.push(['Davon zwingender Überzeitzuschlag (Art. 13 ArG)',mf(ex,2)]);
 if(u>0||j>0)r.push(['Überzeit im Kalenderjahr',nf(j+u)+' von max. '+cap+' Std.'+(j+u>cap?' – Grenze überschritten':'')]);
 if(u>0&&g==='b'&&z<.25)r.push(['Überzeitstunden mit Zuschlagspflicht',nf(uz)+' Std. (erste 60 Std. im Jahr ohne)']);
 r.push(['Stattdessen Freizeit',nf(h)+' Std. frei (gleiche Dauer)'],['AHV/IV/EO-Abzug 5,3 % darauf',mf(pay*.053,2)]);
 return big('Überstundenlohn (brutto)',mf(pay,2),nf(h)+' Std. · Zuschlag '+pc(z,0))+kv(r)+'<p class="note">Freizeit statt Geld nur, wenn Sie einverstanden sind. Überstundenlohn ist normal steuerbar.</p>'}'''

T_UEB = table(['Punkt', 'Überstunden', 'Überzeit'], [
    ['Was ist das?', 'Arbeit über der vertraglichen Wochenzeit', 'Arbeit über der gesetzlichen Höchstarbeitszeit von 45 bzw. 50 Std.'],
    ['Gesetz', 'Obligationenrecht, Art. 321c OR', 'Arbeitsgesetz, Art. 12 und 13 ArG'],
    ['Zuschlag', 'mindestens 25 %', 'mindestens 25 %, Büro & Co. erst ab der 61. Stunde im Jahr'],
    ['Zuschlag wegbedingen?', 'ja, schriftlich (Vertrag, GAV, NAV)', 'nein'],
    ['Freizeit statt Geld', 'mindestens gleiche Dauer, nur mit Einverständnis', 'gleiche Dauer, mit Einverständnis, innert 14 Wochen (vereinbart bis 12 Monate)'],
    ['Obergrenze', 'keine feste Zahl, aber nur bis zur Höchstarbeitszeit', '2 Std. pro Tag, 170 bzw. 140 Std. pro Jahr']])

T_HOECHST = table(['Gruppe', 'Höchstarbeitszeit pro Woche', 'Überzeit pro Jahr', 'Zuschlag für Überzeit ab'], [
    ['Industriebetriebe', '45 Std.', '170 Std.', '1. Stunde'],
    ['Büropersonal, technische Angestellte, Verkaufspersonal in Grossbetrieben des Detailhandels', '45 Std.', '170 Std.', '61. Stunde im Kalenderjahr'],
    ['Alle übrigen Arbeitnehmenden', '50 Std.', '140 Std.', '1. Stunde']])

ART = f'''<h2 id="zuschlag">Wie hoch ist der Überstundenzuschlag in der Schweiz?</h2>
<p>Für eine Überstunde gibt es den normalen Stundenlohn und dazu mindestens <b>25 %</b>. So steht es in Art. 321c Abs. 3 des Obligationenrechts (OR). Bei CHF 6’500 im Monat und 42 Wochenstunden ist der Stundenlohn {chf(D['hr'])}. Eine Überstunde bringt also {chf(D['hr'] * 1.25)}, zehn Überstunden bringen {chf(D['pay'])} brutto.</p>
<p>Der Zuschlag ist aber kein Muss. Arbeitgeber und Arbeitnehmer dürfen ihn schriftlich anders regeln: tiefer, gar keiner oder auch höher. Das kann im Arbeitsvertrag stehen, im Gesamtarbeitsvertrag (GAV, ein Vertrag zwischen Gewerkschaften und Arbeitgebern einer Branche) oder in einem Normalarbeitsvertrag (NAV, vom Kanton oder Bund erlassen). Eine mündliche Abmachung reicht nicht. Schauen Sie deshalb zuerst in Ihren Vertrag, bevor Sie rechnen.</p>
<p>Statt Geld kann es auch Freizeit geben. Dann muss die freie Zeit mindestens so lang sein wie die Überstunden, ein Zuschlag in Zeit ist nicht nötig. Zehn Überstunden ergeben also zehn Stunden frei. Das geht nur, wenn Sie einverstanden sind. Der Arbeitgeber kann es nicht allein bestimmen, Sie können es aber auch nicht allein verlangen.</p>

<h2 id="unterschied">Überstunden oder Überzeit: der Unterschied</h2>
<p>In der Schweiz gibt es zwei Wörter für Mehrarbeit, und sie bedeuten nicht dasselbe. Überstunden sind alle Stunden über Ihrer vertraglichen Arbeitszeit. Überzeit beginnt erst, wenn Sie über die gesetzliche Höchstarbeitszeit kommen. Die liegt im Arbeitsgesetz (ArG) bei 45 oder 50 Stunden pro Woche.</p>
<p>Das SECO, das Staatssekretariat für Wirtschaft, erklärt es mit einem Beispiel: Wer in einem Industriebetrieb einen 40-Stunden-Vertrag hat und in einer Woche 52 Stunden arbeitet, leistet 12 Stunden Mehrarbeit. Davon sind 5 Stunden Überstunden (von 40 bis 45) und 7 Stunden Überzeit (von 45 bis 52).</p>
<div id="vergleich-tabelle">{T_UEB}</div>
<p>Der wichtigste Unterschied steckt in der dritten Zeile. Den Zuschlag für Überstunden kann ein Vertrag wegbedingen, den für Überzeit nicht. Bei Kaderleuten, Büroangestellten mit «Überstunden mit dem Lohn abgegolten» im Vertrag oder bei Pauschallöhnen lohnt es sich darum, genau nachzuzählen. Was über 45 bzw. 50 Stunden hinausgeht, ist trotz Klausel mit Zuschlag zu bezahlen, beim Büropersonal ab der 61. Überzeitstunde im Jahr.</p>

<h2 id="berechnen">Überstunden auszahlen: Berechnung Schritt für Schritt</h2>
<p>Zuerst braucht es den Stundenlohn. Ein Jahr hat 52 Wochen. Wer CHF 6’500 im Monat verdient, bekommt im Jahr CHF 78’000. Bei 42 Stunden pro Woche sind das 52 × 42 = 2’184 Stunden. 78’000 ÷ 2’184 ergibt {chf(D['hr'])} pro Stunde. Dann kommt der Zuschlag dazu: {chf(D['hr'])} × 1,25 = {chf(D['hr'] * 1.25)}. Mal zehn Stunden: {chf(D['pay'])}.</p>
<p>Als Formel: Überstundenlohn = Monatslohn × 12 ÷ (52 × Wochenstunden) × Stunden × (1 + Zuschlag). Der Rechner oben rechnet genau so. Der 13. Monatslohn ist nicht eingerechnet. Manche GAV legen einen eigenen Stundenteiler fest; steht dazu etwas in Ihrem GAV, gilt diese Zahl.</p>
<div id="lohn-tabelle">{T_LOHN}</div>
<p class="note">Berechnet mit der Formel dieses Rechners, 12 Monatslöhne, Zuschlag 25 %, ohne Überzeit.</p>
<p>Sie sehen in der Tabelle auch, was die Vertragszeit ausmacht. Bei gleichem Lohn ist eine Stunde im 40-Stunden-Vertrag mehr wert als im 42-Stunden-Vertrag, weil sich der Lohn auf weniger Stunden verteilt. Bei CHF 6’500 macht das für zehn Überstunden {chf(ue(6500, 40)['pay'] - D['pay'])} aus.</p>

<h2 id="hoechst">Wie viel Überzeit ist erlaubt?</h2>
<div id="hoechst-tabelle">{T_HOECHST}</div>
<p class="note">Quelle: Art. 9, 12 und 13 ArG, SECO. Verkaufspersonal im Grossbetrieb = Detailhandel mit mehr als 50 Arbeitnehmenden.</p>
<p>Pro Tag sind höchstens <b>2 Stunden</b> Überzeit erlaubt, ausser an freien Werktagen oder in Notfällen. Überzeit ist nur tagsüber und am Abend an Werktagen zulässig, also zwischen 6 und 23 Uhr. Nachts und am Sonntag gibt es Überzeit nur in echten Notfällen wie Brand oder Überschwemmung. Und sie muss die Ausnahme bleiben: bei dringender Arbeit, ausserordentlichem Arbeitsandrang, Inventar, Rechnungsabschluss oder Betriebsstörungen.</p>
<p>Ein Punkt wird oft übersehen: Kompensierte Überzeit zählt trotzdem für die Jahresgrenze. Wer im Frühling 100 Stunden Überzeit leistet und sie im Sommer abbaut, hat für das restliche Jahr im Büro nur noch 70 Stunden Spielraum. Der Rechner zeigt Ihnen den Stand, wenn Sie die bisherige Überzeit eingeben.</p>
<p>Daneben gelten die Ruhezeiten weiter. Zwischen zwei Arbeitstagen müssen mindestens 11 Stunden frei sein, und die Arbeit eines Tages muss mit Pausen und Überzeit innerhalb von 14 Stunden liegen. Wer abends noch zwei Stunden anhängt, kann am nächsten Morgen also nicht einfach um 6 Uhr wieder beginnen.</p>

<h2 id="beispiele">Rechenbeispiele</h2>
<div id="ex-tabelle">{T_EX}</div>
<p class="note">Alle Beträge mit diesem Rechner berechnet. «Davon Überzeit» und «bisher im Jahr» im Rechner eintragen, um die Fälle nachzurechnen.</p>
<h3>Büro: Zuschlag im Vertrag wegbedungen</h3>
<p>Eine Sachbearbeiterin in Zürich verdient CHF 7’000 bei 42 Stunden. Ihr Vertrag schliesst den Überstundenzuschlag schriftlich aus, die Stunden selbst werden bezahlt. Im Januar arbeitet sie in einer Woche 50 Stunden. Das sind 8 Überstunden, und 5 davon liegen über 45 Stunden, sind also Überzeit. Weil es ihre erste Überzeit im Jahr ist und Büropersonal den Zuschlag erst ab der 61. Stunde bekommt, gibt es {chf(E2a['pay'])} ohne Zuschlag. Hätte sie bis zum Herbst schon 58 Stunden Überzeit gesammelt, wären 3 der 5 Stunden zuschlagspflichtig: {chf(E2b['pay'])}, davon {chf(E2b['extra'])} Zuschlag, den keine Vertragsklausel streichen kann.</p>
<h3>Industrie: die 52-Stunden-Woche aus dem SECO-Beispiel</h3>
<p>Ein Maschinenführer mit CHF 5’800 und 40 Stunden arbeitet 52 Stunden. Auch hier ist der Überstundenzuschlag wegbedungen. Für die 7 Stunden Überzeit gilt im Industriebetrieb der Zuschlag ab der ersten Stunde. Ergebnis: {chf(E3['pay'])}, davon {chf(E3['zus'])} Zuschlag. Ohne Wegbedingung wären es {chf(E3o['pay'])}. Der Unterschied von {chf(E3o['pay'] - E3['pay'])} ist genau der Zuschlag auf die 5 Überstunden.</p>
<h3>Strenger Monat mit 20 Überstunden</h3>
<p>Bei CHF 8’500 und 42 Stunden ergeben 20 Überstunden mit 25 % {chf(E6['pay'])}. Das klingt nach viel, bleibt aber vom Netto spürbar weniger übrig: AHV, IV und EO nehmen 5,3 %, dazu kommen Arbeitslosenversicherung, Pensionskasse nach Reglement und am Ende die Steuer. Wer die Wahl hat und die Freizeit brauchen kann, fährt mit 20 freien Stunden oft nicht schlechter.</p>

<h2 id="teilzeit">Überstunden bei Teilzeit in der Schweiz</h2>
<p>Bei Teilzeit zählt Ihre eigene Vertragszeit. Wer 60 % von 42 Stunden arbeitet, also 25,2 Stunden, und in einer Woche 31,2 Stunden leistet, hat 6 Überstunden. Laut SECO gilt dafür grundsätzlich auch der Zuschlag von 25 %. Bei CHF 4’200 Lohn sind das {chf(E4['hr'])} pro Stunde und {chf(E4['pay'])} für die 6 Stunden.</p>
<p>Es gibt eine Ausnahme, die viele Verträge nutzen: Der Arbeitsvertrag darf festhalten, dass Teilzeitangestellte nur für Stunden über der betriebsüblichen Vollzeit einen Zuschlag erhalten. Das SECO hält das für zulässig. Dann bekommen Sie für die Stunden bis zur Vollzeit nur den normalen Lohn. Für den Rechner wählen Sie in diesem Fall «0 %», solange Sie unter der Vollzeit bleiben.</p>
<p>Und muss man als Teilzeitkraft überhaupt Überstunden machen? Nur wenn sie zumutbar sind. Das SECO erwähnt ausdrücklich, dass Teilzeitangestellte oft andere Verpflichtungen haben, etwa Kinder, eine zweite Stelle oder eine Ausbildung. Darauf muss der Arbeitgeber Rücksicht nehmen.</p>

<h2 id="pflicht">Muss ich Überstunden leisten?</h2>
<p>Ja, aber nur ausnahmsweise und unter vier Bedingungen, die das SECO nennt. Die Arbeit muss notwendig sein, etwa wegen dringender Aufträge. Sie darf Sie körperlich und geistig nicht überfordern. Sie muss nach den Umständen zumutbar sein. Und die Arbeits- und Ruhezeiten des Arbeitsgesetzes müssen eingehalten bleiben. Kann der Betrieb das Problem mit mehr Personal oder besserer Planung lösen, sind Überstunden nicht notwendig.</p>
<p>Bezahlt werden müssen angeordnete Überstunden immer. Stunden, die niemand angeordnet hat, werden bezahlt, wenn sie nötig waren oder Sie das annehmen durften. Dann müssen Sie den Arbeitgeber aber informieren. Schreiben Sie Ihre Stunden darum laufend auf und melden Sie sie, am besten per E-Mail oder im Zeiterfassungssystem. Der Betrieb muss Arbeitszeitunterlagen ohnehin mindestens fünf Jahre aufbewahren.</p>
<p>Für Kaderleute sind die Arbeitszeiten meist nicht fest. Ein höherer Lohn gilt dann in der Regel auch als Abgeltung für Mehrarbeit. Das sollte aber im Vertrag stehen. Und auch für das Kader gilt: Überzeit über der Höchstarbeitszeit lässt sich nicht wegbedingen, sofern das Arbeitsgesetz auf die Stelle anwendbar ist.</p>

<h2 id="kompensieren">Überstunden kompensieren: wann und wie</h2>
<p>Ob Sie Überstunden in Geld oder in Freizeit bekommen, entscheiden Sie und der Arbeitgeber gemeinsam. Keiner kann allein festlegen, dass Sie kompensieren müssen. Wenn beide einverstanden sind, muss die Freizeit mindestens gleich lang sein. Ein Verhältnis von 1 : 1 genügt also, anders als etwa in Österreich.</p>
<p>Bei Überzeit gibt das Arbeitsgesetz einen Zeitrahmen vor: Der Ausgleich mit Freizeit gleicher Dauer soll innert 14 Wochen geschehen, im gegenseitigen Einverständnis innert höchstens 12 Monaten.</p>
<p>Mein Rat für die Praxis: Lassen Sie Ihren Überstundensaldo auf der Lohnabrechnung oder in der Zeiterfassung regelmässig bestätigen. Ein grosser Saldo, der über Jahre wächst, führt beim Austritt oft zu Streit. Was jeden Monat sauber festgehalten ist, lässt sich später leicht beweisen.</p>

<h2 id="lernende">Überstunden für Lernende und Jugendliche</h2>
<p>Für Jugendliche unter 18, also auch die meisten Lernenden, gelten engere Grenzen. Sie dürfen höchstens 9 Stunden am Tag arbeiten, und zwar innerhalb von 12 Stunden inklusive Pausen. Berufsschultage zählen dabei als Arbeitszeit. Bis zum vollendeten 16. Altersjahr ist Überzeit ganz verboten (Art. 31 ArG). Mehr als die anderen Angestellten im Betrieb dürfen Jugendliche ohnehin nicht arbeiten. Für Lernende ab 18 gelten die normalen Regeln wie für Erwachsene.</p>

<h2 id="steuern">Werden Überstunden versteuert und gibt es AHV-Abzüge?</h2>
<p>Einen Steuerfreibetrag für Überstunden wie in Österreich gibt es in der Schweiz nicht. Ausbezahlte Überstunden sind normaler Lohn. Sie stehen im Lohnausweis unter Ziffer 1, wo laut Eidgenössischer Steuerverwaltung sämtliche Leistungen des Arbeitgebers hingehören, sofern sie nicht in einer anderen Ziffer aufgeführt sind. Wer quellenbesteuert ist, sieht den Abzug direkt auf der Lohnabrechnung.</p>
<p>Auch die Sozialversicherungen ziehen ab. Laut Merkblatt 2.01 der AHV gehören Entschädigungen für Überzeitarbeit zum massgebenden Lohn. 2026 beträgt der Arbeitnehmeranteil für AHV, IV und EO zusammen <b>5,3 %</b>. Von den {chf(D['pay'])} aus dem Standardfall gehen also {chf(D['pay'] * .053)} an AHV, IV und EO. Der Rechner zeigt diesen Betrag; Arbeitslosenversicherung und Pensionskasse kommen je nach Lohn und Reglement noch dazu.</p>
<p>Weil die Überstunden zum Jahreslohn dazukommen, können sie Ihr steuerbares Einkommen in eine höhere Progressionsstufe schieben. Viel ist das bei ein paar Stunden nicht. Wer aber jedes Jahr einen grossen Saldo auszahlen lässt, sollte das bei der Steuerrückstellung einplanen.</p>

<h2 id="wenn">Was ändert sich, wenn …</h2>
<p><b>… ich in einem Kleinbetrieb im Verkauf arbeite?</b> Dann gehören Sie in die 50-Stunden-Gruppe. Überzeit beginnt erst bei 50 Stunden, die Jahresgrenze liegt bei 140 Stunden, und der Zuschlag gilt ab der ersten Überzeitstunde.</p>
<p><b>… mein Vertrag einen höheren Zuschlag vorsieht?</b> Das ist erlaubt. Wählen Sie im Rechner 50 %, oder rechnen Sie mit dem Satz aus Ihrem GAV. Der gesetzliche Zuschlag ist nur das Minimum, wenn nichts anderes vereinbart ist.</p>
<p><b>… ich beim Staat arbeite?</b> Für öffentlich-rechtliche Anstellungen, etwa in der Verwaltung, gelten die Personalgesetze von Bund, Kanton oder Gemeinde. Die Regeln dieser Seite passen dann nur teilweise. Schauen Sie in Ihr Personalreglement.</p>
<p><b>… ich Gleitzeit habe?</b> Bei Gleitzeit schwanken die Stunden gewollt. Ein Plus auf dem Gleitzeitkonto ist darum nicht automatisch eine Überstunde. Massgebend ist, was Ihr Vertrag und das Gleitzeitreglement dazu sagen.</p>
'''

FAQ = [
    ('Wie hoch ist der Überstundenzuschlag in der Schweiz?',
     'Mindestens 25 % auf den normalen Stundenlohn (Art. 321c Abs. 3 OR). Der Vertrag, ein GAV oder ein NAV kann schriftlich einen tieferen, höheren oder gar keinen Zuschlag vorsehen. Für Überzeit über 45 bzw. 50 Stunden gilt der Zuschlag von 25 % zwingend.'),
    ('Was ist der Unterschied zwischen Überstunden und Überzeit?',
     'Überstunden liegen über der vertraglichen Arbeitszeit, Überzeit über der gesetzlichen Höchstarbeitszeit von 45 oder 50 Stunden pro Woche. Der Überstundenzuschlag kann schriftlich wegbedungen werden, der Überzeitzuschlag nicht.'),
    ('Wie viel bringen 10 Überstunden bei CHF 6’500 Lohn?',
     f'Bei 42 Wochenstunden ist der Stundenlohn {chf(D["hr"])}. Mit 25 % Zuschlag ergeben zehn Überstunden {chf(D["pay"])} brutto, davon {chf(D["zus"])} Zuschlag.'),
    ('Wie viel Überzeit ist in der Schweiz erlaubt?',
     'Höchstens 2 Stunden pro Tag und 170 Stunden pro Kalenderjahr bei einer Höchstarbeitszeit von 45 Stunden, 140 Stunden bei 50 Stunden. Kompensierte Überzeit zählt für die Jahresgrenze mit.'),
    ('Ab wann gibt es für Überzeit einen Zuschlag?',
     'In Industriebetrieben und in der 50-Stunden-Gruppe ab der ersten Stunde. Für Büropersonal, technische Angestellte und Verkaufspersonal in Grossbetrieben des Detailhandels erst für Überzeit, die 60 Stunden im Kalenderjahr übersteigt.'),
    ('Muss ich Überstunden kompensieren oder kann ich sie auszahlen lassen?',
     'Ohne Abmachung werden Überstunden ausbezahlt. Freizeit statt Geld gibt es nur, wenn Sie und der Arbeitgeber einverstanden sind; dann mindestens gleich lang wie die Überstunden.'),
    ('Wann muss Überzeit kompensiert werden?',
     'Wird Überzeit mit Freizeit ausgeglichen, soll das innert 14 Wochen geschehen. Im gegenseitigen Einverständnis kann ein längerer Zeitraum vereinbart werden, höchstens 12 Monate.'),
    ('Gibt es bei Teilzeit einen Überstundenzuschlag?',
     'Grundsätzlich ja, ab Ihrer eigenen Vertragszeit. Der Arbeitsvertrag darf aber festhalten, dass nur Stunden über der betriebsüblichen Vollzeit einen Zuschlag erhalten.'),
    ('Wie viele Überstunden darf ein Lehrling machen?',
     'Jugendliche unter 18 arbeiten höchstens 9 Stunden am Tag, innerhalb von 12 Stunden inklusive Pausen; Berufsschultage zählen als Arbeitszeit. Bis zum vollendeten 16. Altersjahr ist Überzeit verboten.'),
    ('Sind Überstunden in der Schweiz steuerfrei?',
     'Nein. Ausbezahlte Überstunden sind normaler Lohn, stehen im Lohnausweis unter Ziffer 1 und sind steuerbar. Darauf werden auch AHV/IV/EO-Beiträge abgezogen, 2026 für Arbeitnehmende 5,3 %.'),
    ('Muss ich nicht angeordnete Überstunden bezahlt bekommen?',
     'Ja, wenn sie notwendig waren oder Sie das annehmen durften und Sie den Arbeitgeber informiert haben. Angeordnete Überstunden sind immer zu bezahlen.'),
]

SRC = (f'<p class="note">Quellen (geprüft am {CHKS}): '
       '<a href="https://www.seco.admin.ch/de/faq-ueberstunden" rel="nofollow">SECO – FAQ Überstunden</a>; '
       '<a href="https://www.seco.admin.ch/de/arbeits-und-ruhezeiten" rel="nofollow">SECO – Arbeits- und Ruhezeiten</a>; '
       '<a href="https://www.seco.admin.ch/dam/de/sd-web/HgQABCOvNmQV/ArGV-1-2-SECO-AB-2026-DE.pdf" rel="nofollow">SECO – Wegleitung zum Arbeitsgesetz und zu den Verordnungen 1 und 2</a>; '
       '<a href="https://www.ch.ch/de/arbeit/arbeitszeit/uberstunden-und-uberzeit/" rel="nofollow">ch.ch – Überstunden und Überzeit</a>; '
       '<a href="https://www.ahv-iv.ch/p/2.01.d" rel="nofollow">AHV/IV – Merkblatt 2.01 Lohnbeiträge</a>; '
       '<a href="https://www.estv.admin.ch/dam/de/sd-web/afP1GDFr8gE3/dbst-form-lohna-wegleitung-2026-de.pdf" rel="nofollow">ESTV – Wegleitung zum Lohnausweis 2026</a>; '
       '<a href="https://www.fedlex.admin.ch/eli/cc/27/317_321_377/de" rel="nofollow">Obligationenrecht (Fedlex)</a>; '
       '<a href="https://www.fedlex.admin.ch/eli/cc/1966/57_57_57/de" rel="nofollow">Arbeitsgesetz (Fedlex)</a>. '
       'Beispiele mit der Formel dieses Rechners berechnet. Unverbindliche Schätzung; massgebend sind Arbeitsvertrag, GAV und Gesetz.</p>')

ART += '<h2 id="faq" style="margin-top:22px">Häufige Fragen</h2>' + ''.join(f'<h3>{q_}</h3><p>{a_}</p>' for q_, a_ in FAQ) + SRC

TITLE = 'Überstunden-Rechner Schweiz 2026: 25 % Zuschlag, Überzeit, Teilzeit'
DESC = 'Überstunden auszahlen berechnen: Stundenlohn plus 25 % (Art. 321c OR). Überzeit über 45/50 h, max. 170/140 h im Jahr, Kompensation, Teilzeit, AHV.'

if __name__ == '__main__':
    out = build(P, TITLE, DESC, ART, FAQ, form=form, calc=calc)
    add_top(out, [('Von', 'Hong Life Rechner'), ('Geprüft', CHK), ('Quellen', 'SECO, ch.ch, AHV/IV, ESTV')],
            [('form', 'Rechner'), ('zuschlag', 'Zuschlag 25 %'), ('unterschied', 'Überstunden oder Überzeit'),
             ('berechnen', 'So wird gerechnet'), ('hoechst', 'Wie viel Überzeit?'), ('beispiele', 'Rechenbeispiele'),
             ('teilzeit', 'Teilzeit'), ('pflicht', 'Muss ich Überstunden leisten?'), ('kompensieren', 'Kompensieren'),
             ('lernende', 'Lernende'), ('steuern', 'Steuern und AHV'), ('wenn', 'Was ändert sich, wenn …'), ('faq', 'Häufige Fragen')],
            toc_title='Auf dieser Seite', views=('#lohn-tabelle', 'de'))
    print(out)
    for k, v in [('D', D), ('E2a', E2a), ('E2b', E2b), ('E3', E3), ('E3o', E3o), ('E4', E4), ('E5', E5), ('E6', E6)]:
        print(k, {a: round(b, 2) for a, b in v.items()})
