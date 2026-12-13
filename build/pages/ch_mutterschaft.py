"""/ch/mutterschaftsentschaedigung-rechner.html (2026-12-13) — Deutsch (Schweiz, «ss»).

Rechnerformel (Original, unverändert im Kern): Taggeld = min(Monatslohn × 0,8 ÷ 30, 220); total = Taggeld × Anzahl Taggelder.
Schwelle «Höchstbetrag erreicht?» = raw >= 220, also Monatslohn >= 8’250 (8’250 × 0,8 ÷ 30 = 220 exakt, auch in JS) – korrekt.

Rechner erweitert (Input-IDs m, t bleiben):
- neu #a: angestellt (Monatslohn ÷ 30) oder selbständig (AHV-Jahreseinkommen ÷ 360) – Original rechnete nur ÷ 30, ein Selbständiger
  mit Jahreseinkommen hätte ein 12-fach zu hohes Taggeld (gekappt auf 220) bekommen.
- neu #h: Spitaltage des Babys; bei > 14 Tagen direkt nach Geburt Verlängerung um die Dauer des Spitalaufenthalts, max. 56 Tage
  (nur für die Mutter, Option 98).
- neu: Abzüge für Angestellte AHV/IV/EO 5,3 % + ALV 1,1 % (Arbeitnehmeranteile 2026) und Nettobetrag.
Kein anderer Seite nutzt denselben Code (grep raw>=220 / Math.min(raw,220) / .8/30 in /tmp/hl_orig: nur diese Seite).

Geprüft am 13.12.2026:
- ahv-iv.ch Merkblatt 6.02 Mutterschaftsentschädigung (ahv-iv.ch/p/6.02.d, Stand 1.1.2025, Nachdruck Nov. 2025; Seite
  ahv-iv.ch Leistungen EO/MSE: Merkblatt zuletzt geändert 01.01.2026, Formular 318.750 Stand 01.01.2026): 80 %, max. CHF 220/Tag,
  Angestellte Monatslohn ÷ 30, Höchstbetrag ab CHF 8’250/Monat; Selbständige Jahreseinkommen ÷ 360, ab CHF 99’000; 98 Tage ab
  Geburtstag; 9 Monate AHV-versichert (6/7/8 bei Geburt vor dem 7./8./9. Monat), davon 5 Monate erwerbstätig; EU/EFTA/UK-Zeiten zählen;
  Verlängerung bei Spitalaufenthalt > 14 Tage um die Dauer, max. 56 Tage, Arztzeugnis, Nachweis Wiederaufnahme der Arbeit;
  endet bei Wiederaufnahme der Arbeit (ganz oder teilweise); AHV/IV/EO-Beiträge, bei Angestellten auch ALV; Zahlung monatlich
  nachschüssig, unter CHF 200/Monat einmalig am Ende; Anmeldung über Arbeitgeber (Selbständige/Arbeitslose direkt), Formular 318.750,
  Frist 5 Jahre; MSE geht ALV/IV/UV/MV-Taggeldern vor und ist mindestens so hoch wie das bisherige Taggeld; Beispiele 5’250 → 140 → 13’720,
  8’430 → 220 → 21’560, Selbständig 27’000 → 60 → 5’880. Kein fester Mindestbetrag. Keine Rundungsregel genannt.
- bsv.admin.ch «EO bei Mutterschaft»: 14 Wochen, 80 %, max. 220, Spitalverlängerung bis 8 Wochen seit 1.7.2021, Rückkehr an die Arbeit
  danach nicht Pflicht (für Grundanspruch), Finanzierung 0,5 % EO-Beitrag; Revision 1.1.2024 (Tod eines Elternteils).
- faq.bsv.admin.ch «Wie hoch ist die Mutterschaftsentschädigung?»: 5’400 → 144/Tag; Selbständig 45’000 → 100/Tag; Mindestens so hoch
  wie vorheriges IV/KV/UV/MV/ALV-Taggeld.
- BSV Taschenstatistik/Tabelle 2026 (TP_BSV_2026_DE.pdf): EO Grundentschädigung max. Fr. 220/Tag 2026; Beitragssätze 2026
  Arbeitnehmer AHV 4,35 + IV 0,70 + EO 0,25 = 5,30 %, ALV 1,10 % (Lohn bis Fr. 12’350/Monat).
- ahv-iv.ch Merkblatt 6.04 (Stand 1.1.2024): anderer Elternteil 2 Wochen = 10 Arbeitstage, 14 Taggelder, innert 6 Monaten, gleiche
  Berechnung, max. 220.
- ahv-iv.ch Merkblatt 6.10 (Stand 1.1.2023): Betreuungsentschädigung max. 14 Wochen/98 Taggelder innert 18 Monaten, 80 %, max. 220.
- ahv-iv.ch Merkblatt 6.11 (Stand 1.1.2025): Adoptionsentschädigung 2 Wochen/14 Taggelder innert 1 Jahr, Kind unter 4, max. 220.
- ch.ch Mutterschaftsurlaub: 8 Wochen Arbeitsverbot nach Geburt; 2 weitere Wochen unbezahlt möglich; Kündigungsverbot während
  Schwangerschaft und Mutterschaftsurlaub; GAV/Kanton können mehr geben; Tod des Vaters → 2 Wochen zusätzlich.
- silgeneve.ch LMat J 5 07 Art. 5/10 (Stand 1.1.2024): Genf 112 Tage, Spitalverlängerung bis 84 Tage, 80 % des versicherten Verdienstes,
  Obergrenze = UVG-Höchstverdienst. Merkblatt 6.02: UVG-Höchstverdienst CHF 148’200.

Weggelassen (nicht amtlich geprüft): Genfer Tageshöchstbetrag in Franken (ge.ch-Seite von 2024 nennt CHF 329.60, nicht aktuell
bestätigt), genaue Dauer des Kündigungsschutzes nach OR 336c, Durchschnittsberechnung bei schwankendem Lohn, Rundungsregel,
Beitragssatz für Selbständige auf der MSE, Steuerdetails je Kanton, Familienzulagen-Beträge.
"""
import sys
sys.path.insert(0, '/home/claude/honglifecalc/build')
from decimal import Decimal, ROUND_HALF_UP
from enrich_lib import build, table, add_top

P = '/ch/mutterschaftsentschaedigung-rechner.html'
CHK = '13. Dezember 2026'
AB = 0.064  # AHV/IV/EO 5,3 % + ALV 1,1 %


def mse(m, n=98, selb=False, h=0):
    ext = min(h, 56) if (n == 98 and h > 14) else 0
    raw = m * .8 / (360 if selb else 30)
    d = min(raw, 220)
    tot = d * (n + ext)
    ab = 0 if selb else tot * AB
    return d, tot, ab, tot - ab, n + ext, raw >= 220


def chf(x, k=2):
    q = Decimal(repr(x)).quantize(Decimal('1') if k == 0 else Decimal('0.01'), ROUND_HALF_UP)
    s = f'{q:,.{k}f}'.replace(',', '’')
    return 'CHF ' + s


def c0(x): return chf(x, 0)


form = '''<form class="card" id="form" onsubmit="return false"><h2>Ihre Angaben</h2><label class="f"><span>Entschädigung für</span><select id="t"><option value="98" selected>Mutter – 98 Tage (14 Wochen)</option><option value="14">Anderer Elternteil / Vater – 14 Taggelder</option></select></label><label class="f"><span>Erwerbsart</span><select id="a"><option value="n" selected>angestellt (Monatslohn)</option><option value="s">selbständig (Jahreseinkommen)</option></select></label><label class="f"><span id="ml">Bruttomonatslohn (CHF)</span><input id="m" inputmode="decimal" value="5’400"><small>Angestellte: durchschnittlicher Bruttolohn pro Monat vor der Geburt. Selbständige: AHV-pflichtiges Jahreseinkommen.</small></label><label class="f"><span>Spitaltage des Babys direkt nach der Geburt</span><input id="h" inputmode="decimal" value="0"><small>Nur für die Mutter: Bleibt das Baby mehr als 14 Tage im Spital, verlängert sich die Entschädigung um diese Tage, höchstens um 56.</small></label></form>'''

calc = '''function calc(){const s=$('a')&&$('a').value==='s',m=Math.max(0,num('m')),n0=+$('t').value,h=Math.max(0,Math.round(num('h'))),ext=n0===98&&h>14?Math.min(h,56):0,n=n0+ext,raw=s?m*.8/360:m*.8/30,d=Math.min(raw,220),tot=d*n,ab=s?0:tot*.064;
 const L=$('ml');if(L)L.textContent=s?'AHV-pflichtiges Jahreseinkommen (CHF)':'Bruttomonatslohn (CHF)';
 const rows=[['Taggeld (80 %)',mf(d,2)],['Höchstbetrag CHF 220 erreicht?',raw>=220?'Ja (ab '+(s?mf(99000)+' pro Jahr':mf(8250)+' pro Monat')+')':'Nein']];
 if(ext)rows.push(['Verlängerung wegen Spitalaufenthalt',ext+' Tage']);
 rows.push(['Pro Monat (30 Tage)',mf(d*30,2)]);
 if(s)rows.push(['Abzüge','AHV/IV/EO-Beiträge nach Ihrem Satz als Selbständige']);
 else rows.push(['Abzug AHV/IV/EO 5,3 % + ALV 1,1 %',mf(ab,2)],['Nach Abzügen (ca.)',mf(tot-ab,2),'t']);
 return big('Entschädigung total (brutto)',mf(tot,2),n+' Taggelder × '+mf(d,2))+kv(rows)}
'''

# ---------- Beispiele ----------
MON = [3000, 4000, 4500, 5400, 6000, 7000, 7500, 8250, 10000, 12000]
R1 = []
for m in MON:
    d, tot, ab, net, n, cap = mse(m)
    R1.append([c0(m), chf(d), chf(tot), chf(net), 'ja' if cap else 'nein'])
T1 = table(['Monatslohn brutto', 'Taggeld', '98 Taggelder brutto', 'nach 6,4 % Abzügen', 'Höchstbetrag?'], R1)

SEL = [27000, 45000, 60000, 72000, 99000, 130000]
R2 = []
for j in SEL:
    d, tot, *_ = mse(j, selb=True)
    R2.append([c0(j), chf(d), chf(tot), chf(mse(j, 14, True)[1])])
T2 = table(['AHV-Jahreseinkommen', 'Taggeld', 'Mutter: 98 Taggelder', 'Anderer Elternteil: 14 Taggelder'], R2)

D54 = mse(5400)
D54v = mse(5400, 14)
D4 = mse(4000)
D825 = mse(8250)
D10k = mse(10000)
H = [(10, mse(5400, h=10)), (20, mse(5400, h=20)), (30, mse(5400, h=30)), (70, mse(5400, h=70))]
RH = [[f'{h} Tage', f'{r[4]}', chf(r[1])] for h, r in H]
TH = table(['Baby im Spital', 'Taggelder total', 'Brutto bei CHF 5’400 Lohn'], RH)

# Vergleich Leistungen
TV = table(['Leistung', 'Wer', 'Dauer', 'Taggelder', 'Höhe'], [
    ['Mutterschaftsentschädigung', 'Mutter', '14 Wochen ab Geburt', '98 (+ bis 56 bei Spitalaufenthalt)', '80 %, max. CHF 220/Tag'],
    ['Entschädigung des anderen Elternteils («Vaterschaftsurlaub»)', 'Vater oder Ehefrau der Mutter', '2 Wochen = 10 Arbeitstage, innert 6 Monaten', '14', '80 %, max. CHF 220/Tag'],
    ['Adoptionsentschädigung', 'Adoptiveltern (Kind unter 4)', '2 Wochen innert 1 Jahr, aufteilbar', '14', '80 %, max. CHF 220/Tag'],
    ['Betreuungsentschädigung', 'Eltern eines schwer kranken Kindes', 'bis 14 Wochen innert 18 Monaten', 'bis 98', '80 %, max. CHF 220/Tag'],
])

v14_5400 = mse(5400, 14)[1]
v14_max = mse(8250, 14)[1]
ex_jahr = mse(5400 * 12, selb=True)
teil = mse(2700)
gap54 = 5400 * 98 / 30 - D54[1]
gap10 = 10000 * 98 / 30 - D10k[1]
gen_note = 148200

BOX = ('<p class="hl-ans" style="background:#F3F8FF;border:1px solid #D6E6FD;border-radius:12px;padding:12px 14px;margin:0 0 14px;line-height:1.6">'
       '<b>Kurz:</b> Die Mutterschaftsentschädigung beträgt 2026 <b>80 %</b> des durchschnittlichen Lohns vor der Geburt, höchstens '
       '<b>CHF 220 pro Tag</b>, während 98 Tagen. Bei CHF 5’400 Monatslohn sind das CHF 144 pro Tag und '
       f'<b>{chf(D54[1])}</b> brutto. Den Höchstbetrag erreicht man ab CHF 8’250 Monatslohn; mehr als {chf(D825[1])} gibt es aus der EO nicht.</p>')

ART = BOX + f'''<h2 id="wieviel">Wie viel Geld gibt es?</h2>
<p>Ein Beispiel vorweg. Sie verdienen CHF 5’400 brutto im Monat. Die Ausgleichskasse rechnet 5’400 × 0,8 ÷ 30 = CHF 144. Das ist Ihr <b>Taggeld</b>, also der Betrag pro Kalendertag. Für 98 Tage ergibt das {chf(D54[1])}.</p>
<p>Die Ausgleichskasse ist die Stelle, die AHV-Beiträge einzieht und die Entschädigung auszahlt. Meist ist das die Kasse Ihres Arbeitgebers oder Ihres Verbands, sonst die kantonale Ausgleichskasse.</p>
<p>Gezählt werden Kalendertage, nicht Arbeitstage. Darum teilt man den Monatslohn durch 30 und nicht durch 21 oder 22. Wochenenden und Feiertage sind im Taggeld schon drin.</p>
<p>Die Grenze liegt bei CHF 220 pro Tag. Diesen Betrag erreichen Angestellte ab einem Monatslohn von <b>CHF 8’250</b>: 8’250 × 0,8 ÷ 30 = 220. Wer CHF 10’000 verdient, bekommt also gleich viel wie jemand mit CHF 8’250, nämlich {chf(D10k[1])} für 98 Tage. Der Höchstbetrag gilt 2026 unverändert, wie das BSV und die AHV-Merkblätter bestätigen.</p>

<h2 id="tabelle">Beträge für häufige Monatslöhne</h2>
<p>Alle Zahlen stammen aus der Formel dieses Rechners. Die Spalte «nach Abzügen» zieht 6,4 % ab: AHV/IV/EO 5,3 % und ALV 1,1 %. Das sind die Arbeitnehmeranteile 2026.</p>
<div id="ex-table">{T1}</div>
<p>Bei CHF 4’000 Lohn kommt ein krummes Taggeld heraus: {chf(D4[0])}. Die Merkblätter nennen keine Rundungsregel, deshalb rechnet der Rechner mit Rappen. Ihre Ausgleichskasse kann um ein paar Rappen abweichen.</p>
<p>Ein Monat mit 30 Tagen Entschädigung ergibt bei CHF 5’400 Lohn genau CHF 4’320, also 80 % des Lohns. Erst über CHF 8’250 wird die Lücke grösser als 20 %. Bei CHF 10’000 Lohn fehlen über die 14 Wochen rund {c0(gap10)} gegenüber dem vollen Lohn, bei CHF 5’400 sind es {c0(gap54)}.</p>

<h2 id="formel">So wird das Taggeld berechnet</h2>
<p>Die Formel ist kurz:</p>
<ul>
<li><b>Angestellte:</b> Taggeld = durchschnittlicher Bruttomonatslohn × 0,8 ÷ 30, höchstens CHF 220.</li>
<li><b>Selbständige:</b> Taggeld = AHV-pflichtiges Jahreseinkommen × 0,8 ÷ 360, höchstens CHF 220.</li>
<li><b>Total:</b> Taggeld × Anzahl Taggelder (98 für die Mutter, 14 für den anderen Elternteil).</li>
</ul>
<p>«Durchschnittlich» heisst: Massgebend ist der Lohn, den Sie vor der Geburt verdient haben. Welcher Lohn das genau ist, bestätigt der Arbeitgeber auf dem Anmeldeformular. Die Ausgleichskasse rechnet dann damit.</p>
<p>Wichtig für Teilzeit: Es zählt der tatsächliche Lohn, nicht ein hochgerechneter Vollzeitlohn. Wer zu 50 % arbeitet und CHF 2’700 verdient, erhält {chf(teil[0])} pro Tag, total {chf(teil[1])}. Auch unbezahlter Urlaub oder ein reduziertes Pensum kurz vor der Geburt kann die Entschädigung senken, schreibt das Merkblatt 6.02.</p>

<h2 id="selbstaendig">Selbständige: Jahreseinkommen durch 360</h2>
<p>Für Selbständige nimmt die Ausgleichskasse das Einkommen, auf dem Sie AHV-Beiträge zahlen. Das Beispiel des BSV: CHF 45’000 im Jahr ergeben CHF 100 pro Tag. Der Höchstbetrag ist ab <b>CHF 99’000</b> Jahreseinkommen erreicht.</p>
{T2}
<p>Ein häufiger Fehler: den Jahresgewinn ins Feld für den Monatslohn tippen. Dann kommt fast immer CHF 220 heraus. Stellen Sie im Rechner deshalb «selbständig» ein. Das Feld erwartet dann das Jahreseinkommen.</p>
<p>Selbständige melden sich direkt bei ihrer Ausgleichskasse an, nicht über einen Arbeitgeber. Auf der Entschädigung schulden sie AHV/IV/EO-Beiträge; ALV-Beiträge fallen bei ihnen nicht an.</p>

<h2 id="anspruch">Wer hat Anspruch?</h2>
<p>Drei Bedingungen müssen erfüllt sein:</p>
<ol>
<li>Sie waren in den <b>9 Monaten</b> direkt vor der Geburt in der AHV obligatorisch versichert. Kommt das Kind früher, reichen 8, 7 oder 6 Monate (Geburt vor dem 9., 8. oder 7. Schwangerschaftsmonat).</li>
<li>In dieser Zeit haben Sie mindestens <b>5 Monate</b> gearbeitet. Das Pensum spielt keine Rolle.</li>
<li>Am Tag der Geburt sind Sie angestellt, selbständig oder arbeiten gegen Barlohn im Betrieb des Ehemanns, der Ehefrau oder des Partners.</li>
</ol>
<p>Zeiten in einem EU- oder EFTA-Staat oder im Vereinigten Königreich zählen mit. Wer also im Februar aus Deutschland in die Schweiz gezogen ist, verliert den Anspruch nicht automatisch.</p>
<p>Auch ohne Stelle ist ein Anspruch möglich: wenn Sie bei der Geburt Taggelder der Arbeitslosenversicherung beziehen oder genug Beitragszeit haben. Dasselbe gilt, wenn Sie krank oder verunfallt sind und Taggelder auf Basis eines früheren Lohns erhalten. In diesen Fällen ist die Mutterschaftsentschädigung mindestens so hoch wie das bisherige Taggeld.</p>
<p>Die Mutterschaftsentschädigung geht anderen Taggeldern vor. Während der 98 Tage zahlt also die EO, nicht die Arbeitslosenkasse oder die Unfallversicherung.</p>

<h2 id="dauer">98 Tage, und wann es länger dauert</h2>
<p>Der Anspruch beginnt am Tag der Geburt und dauert 98 Tage, also 14 Wochen. Kommt das Kind am 1. März zur Welt, ist der letzte Tag mit Taggeld der 6. Juni.</p>
<p>Er endet früher, wenn Sie wieder arbeiten, auch nur teilweise. Ein halber Tag im Büro in der 10. Woche beendet die Entschädigung. Die restlichen Taggelder verfallen. In den ersten 8 Wochen nach der Geburt dürfen Sie ohnehin nicht arbeiten.</p>
<h3 id="spital">Baby im Spital</h3>
<p>Muss das Neugeborene direkt nach der Geburt länger als 14 Tage im Spital bleiben, verlängert sich die Entschädigung um die Dauer des Spitalaufenthalts. Höchstens kommen <b>56 Tage</b> dazu. Bedingung: Sie nehmen nach dem Mutterschaftsurlaub die Arbeit wieder auf. Ein Arztzeugnis mit der Spitaldauer gehört zur Anmeldung.</p>
{TH}
<p>Bei 10 Spitaltagen gibt es keine Verlängerung, weil die Grenze von 14 Tagen nicht überschritten ist. Bei 70 Tagen bleibt es bei 56 zusätzlichen Taggeldern.</p>
<h3>Tod des anderen Elternteils</h3>
<p>Stirbt der Vater oder die Ehefrau der Mutter innerhalb von 6 Monaten nach der Geburt, verlängert sich der Urlaub der Mutter um bis zu 2 Wochen (14 Taggelder). Stirbt die Mutter, erhält der überlebende Elternteil einen verlängerten Anspruch. Diese Regeln gelten seit 2024.</p>

<h2 id="vater">Vaterschaftsurlaub, Adoption, Betreuung: der Vergleich</h2>
<p>Die Erwerbsersatzordnung (EO) bezahlt nicht nur Mütter. Alle Leistungen rechnen gleich: 80 % des Lohns, höchstens CHF 220 pro Tag. Unterschiedlich ist die Dauer.</p>
{TV}
<p>Der Vaterschaftsurlaub heisst offiziell «Urlaub des anderen Elternteils». Er dauert 2 Wochen, das sind 10 Arbeitstage. Bezahlt werden aber 14 Taggelder, weil die Wochenenden mitzählen. Bei CHF 5’400 Lohn gibt das {chf(v14_5400)}, beim Höchstbetrag {chf(v14_max)}. Die Tage müssen innert 6 Monaten nach der Geburt bezogen werden, am Stück oder einzeln.</p>
<p>Wählen Sie im Rechner «Anderer Elternteil», um diesen Betrag zu sehen. Die Spitalverlängerung gilt dort nicht.</p>

<h2 id="abzuege">Was bleibt nach Abzügen?</h2>
<p>Die Entschädigung gilt als Lohn. Darum werden Sozialversicherungsbeiträge abgezogen. Für Angestellte sind das 2026 AHV/IV/EO 5,3 % und ALV 1,1 %, zusammen 6,4 %.</p>
<p>Bei CHF 144 Taggeld sind das {chf(D54[2])} über 98 Tage. Es bleiben {chf(D54[3])}. Beim Höchstbetrag von {chf(D825[1])} bleiben nach Abzügen {chf(D825[3])}.</p>
<p>Die berufliche Vorsorge (Pensionskasse) läuft im gleichen Umfang weiter. Auch die Unfallversicherung bleibt bestehen; Prämien dafür fallen auf der Entschädigung grundsätzlich nicht an. Zahlt der Arbeitgeber mehr als die Entschädigung, schuldet er auf der Differenz die UVG-Prämien.</p>

<h2 id="arbeitgeber">Wenn der Arbeitgeber mehr zahlt</h2>
<p>Viele Arbeitgeber zahlen während des Mutterschaftsurlaubs den vollen Lohn, oft weil ein Gesamtarbeitsvertrag (GAV) oder ein Personalreglement es vorsieht. Dann bekommen Sie Ihren normalen Lohn. Die Ausgleichskasse zahlt die Entschädigung an den Arbeitgeber, und dieser legt den Rest drauf.</p>
<p>Für Sie lohnt sich ein Blick in Arbeitsvertrag und GAV. Steht dort «Lohnfortzahlung 100 % während 16 Wochen», sind Sie besser gestellt als mit der EO allein. Der Rechner zeigt nur die gesetzliche Mindestleistung.</p>
<p>Zusätzlich dürfen Sie nach den 14 Wochen 2 weitere Wochen unbezahlt fernbleiben. Ob mehr geht, entscheidet der Arbeitgeber. Während der Schwangerschaft und des Mutterschaftsurlaubs darf der Arbeitgeber nicht kündigen.</p>

<h2 id="genf">Kanton Genf: 16 Wochen</h2>
<p>Genf hat eine eigene Mutterschaftsversicherung. Das kantonale Gesetz (LAMat) sieht 112 Tage vor, also 16 Wochen statt 14. Bleibt das Baby im Spital, ist eine Verlängerung bis 84 Tage möglich. Auch hier gibt es 80 % des versicherten Verdienstes. Die Obergrenze richtet sich nach dem Höchstverdienst der Unfallversicherung (CHF 148’200).</p>
<p>Für Genf rechnet dieser Rechner nicht. Er zeigt nur die Bundesleistung von 98 Tagen. Wer in Genf arbeitet, fragt am besten direkt die Ausgleichskasse nach dem kantonalen Teil.</p>

<h2 id="anmeldung">Anmeldung und Auszahlung</h2>
<p>Angestellte melden sich über den Arbeitgeber an. Er füllt seinen Teil des Formulars 318.750 aus: Dauer der Anstellung, massgebender Lohn und allfällige Lohnzahlungen während des Urlaubs. Selbständige, Arbeitslose und Kranke melden sich direkt bei der Ausgleichskasse.</p>
<p>Ausbezahlt wird monatlich im Nachhinein. Ist der Betrag kleiner als CHF 200 im Monat, kommt alles zusammen am Ende. Der Anspruch verjährt erst 5 Jahre nach dem Ende des Urlaubs. Sinnvoll ist trotzdem, das Formular bald nach der Geburt einzureichen, damit das Geld nicht Monate auf sich warten lässt.</p>

<h2 id="wenn">Was ändert sich, wenn…</h2>
<ul>
<li><b>…mein Lohn von CHF 8’250 auf CHF 9’000 steigt?</b> Dann ändert sich nichts. Das Taggeld bleibt bei CHF 220.</li>
<li><b>…ich mein Pensum vor der Geburt auf 60 % senke?</b> Aus CHF 6’000 werden CHF 3’600 Lohn. Ist der tiefere Lohn massgebend, sinkt das Taggeld von CHF 160 auf CHF 96. Für 98 Tage sind das CHF 6’272 weniger.</li>
<li><b>…ich nach 8 Wochen wieder arbeite?</b> Dann endet die Entschädigung an diesem Tag. Bei CHF 144 Taggeld verlieren Sie die restlichen 42 Taggelder, also {chf(144 * 42)}.</li>
<li><b>…ich als Selbständige mein Monatseinkommen eingebe?</b> Bei CHF 5’400 pro Monat sind das CHF 64’800 im Jahr: {chf(ex_jahr[0])} pro Tag, also gleich viel wie bei Angestellten mit demselben Lohn.</li>
</ul>
'''

FAQ = [
    ('Wie viel Mutterschaftsentschädigung gibt es bei CHF 5’400 Monatslohn?',
     f'CHF 144 pro Tag (5’400 × 0,8 ÷ 30), für 98 Tage {chf(D54[1])} brutto. Nach 6,4 % Abzügen für AHV/IV/EO und ALV bleiben {chf(D54[3])}.'),
    ('Wie hoch ist die maximale Mutterschaftsentschädigung 2026?',
     f'CHF 220 pro Tag, also {chf(D825[1])} für 98 Tage. Angestellte erreichen das ab CHF 8’250 Monatslohn, Selbständige ab CHF 99’000 Jahreseinkommen.'),
    ('Gibt es eine Mindestentschädigung?',
     'Einen festen Mindestbetrag gibt es nicht. Wer vor der Geburt Taggelder der ALV, IV, Kranken-, Unfall- oder Militärversicherung erhielt, bekommt aber mindestens so viel wie dieses Taggeld.'),
    ('Werden von der Mutterschaftsentschädigung Abzüge gemacht?',
     'Ja. Angestellte zahlen 2026 AHV/IV/EO 5,3 % und ALV 1,1 % darauf. Selbständige zahlen AHV/IV/EO-Beiträge. '),
    ('Wie lange dauert der Mutterschaftsurlaub in der Schweiz?',
     '14 Wochen beziehungsweise 98 Tage ab dem Tag der Geburt. Bleibt das Baby mehr als 14 Tage im Spital, verlängert er sich um bis zu 56 Tage. Im Kanton Genf sind es 16 Wochen.'),
    ('Was bekommt der Vater?',
     f'2 Wochen Urlaub (10 Arbeitstage), bezahlt mit 14 Taggeldern zu 80 % des Lohns, höchstens CHF 220 pro Tag. Bei CHF 5’400 Lohn sind das {chf(v14_5400)}. Die Tage sind innert 6 Monaten zu beziehen.'),
    ('Bekomme ich Mutterschaftsentschädigung, wenn ich erst seit kurzem in der Schweiz arbeite?',
     'Sie brauchen 9 Monate AHV-Versicherung und 5 Monate Erwerbstätigkeit vor der Geburt. Zeiten in der EU, der EFTA oder im Vereinigten Königreich zählen mit.'),
    ('Was passiert, wenn ich vor Ablauf der 14 Wochen wieder arbeite?',
     'Die Entschädigung endet an dem Tag, an dem Sie die Arbeit ganz oder teilweise wieder aufnehmen. In den ersten 8 Wochen nach der Geburt ist Arbeit verboten.'),
    ('Wie rechnen Selbständige die Mutterschaftsentschädigung?',
     'AHV-pflichtiges Jahreseinkommen × 0,8 ÷ 360. Bei CHF 45’000 sind das CHF 100 pro Tag und CHF 9’800 für 98 Tage.'),
    ('Bis wann muss ich die Entschädigung beantragen?',
     'Der Anspruch erlischt 5 Jahre nach dem Ende des Urlaubs. Angestellte melden sich mit Formular 318.750 über den Arbeitgeber an, Selbständige direkt bei der Ausgleichskasse.'),
]

SRC = (f'Quellen (geprüft am {CHK}): '
       '<a href="https://ahv-iv.ch/p/6.02.d" rel="nofollow">AHV/IV – Merkblatt 6.02 Mutterschaftsentschädigung</a>; '
       '<a href="https://www.ahv-iv.ch/de/Sozialversicherungen/Leistungen-der-EO-MSE-VSE-BUE/Mutterschaftsentsch%C3%A4digung" rel="nofollow">AHV/IV – Mutterschaftsentschädigung</a>; '
       '<a href="https://www.bsv.admin.ch/de/eo-bei-mutterschaft" rel="nofollow">BSV – EO bei Mutterschaft</a>; '
       '<a href="https://faq.bsv.admin.ch/de/erwerbsersatz-eo/wie-hoch-ist-die-mutterschaftsentschaedigung" rel="nofollow">BSV – Wie hoch ist die Mutterschaftsentschädigung?</a>; '
       '<a href="https://www.bsv.admin.ch/dam/de/sd-web/BRUYfz2Acy-R/TP_BSV_2026_DE.pdf" rel="nofollow">BSV – Taschenstatistik 2026 (Beitragssätze, EO-Höchstbetrag)</a>; '
       '<a href="https://ahv-iv.ch/p/6.04.d" rel="nofollow">Merkblatt 6.04 Entschädigung des anderen Elternteils</a>; '
       '<a href="https://www.ahv-iv.ch/p/6.10.d" rel="nofollow">Merkblatt 6.10 Betreuungsentschädigung</a>; '
       '<a href="https://ahv-iv.ch/p/6.11.d" rel="nofollow">Merkblatt 6.11 Adoptionsentschädigung</a>; '
       '<a href="https://www.ch.ch/de/familie-und-partnerschaft/mutterschaft-und-vaterschaft/mutterschaftsurlaub/" rel="nofollow">ch.ch – Mutterschaftsurlaub</a>; '
       '<a href="https://silgeneve.ch/legis/data/rsg_J5_07.htm" rel="nofollow">Genf – LAMat J 5 07</a>. '
       'Beispiele mit der Formel dieses Rechners berechnet. Unverbindliche Schätzung; massgebend ist der Entscheid der Ausgleichskasse.</p>')

ART += ('<h2 id="faq" style="margin-top:22px">Häufige Fragen</h2>' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ)
        + '<p class="note">' + SRC)

TITLE = 'Mutterschaftsentschädigung Rechner Schweiz 2026 – 80 %, max. CHF 220/Tag'
DESC = (f'Mutterschaftsentschädigung 2026: 80 % des Lohns, max. CHF 220/Tag, 98 Tage. CHF 5’400 Lohn = CHF 144/Tag, '
        f'{chf(D54[1])}. Mit Vater, Selbständigen, Spital.')

if __name__ == '__main__':
    print(R1, R2, RH, D54, v14_5400, v14_max, len(DESC))
    out = build(P, TITLE, DESC, ART, FAQ, form=form, calc=calc)
    add_top(out, [('Von', 'Hong Life Rechner'), ('Geprüft', CHK), ('Quellen', 'BSV, AHV/IV-Merkblätter, ch.ch')],
            [('form', 'Rechner'), ('wieviel', 'Wie viel Geld?'), ('tabelle', 'Beträge nach Lohn'), ('formel', 'Formel'),
             ('selbstaendig', 'Selbständige'), ('anspruch', 'Anspruch'), ('dauer', '98 Tage und Verlängerung'),
             ('vater', 'Vaterschaftsurlaub & Co.'), ('abzuege', 'Abzüge'), ('arbeitgeber', 'Arbeitgeber zahlt mehr'),
             ('genf', 'Kanton Genf'), ('anmeldung', 'Anmeldung'), ('wenn', 'Was ändert sich, wenn…'), ('faq', 'Häufige Fragen')],
            'Auf dieser Seite', views=('#ex-table', 'de'))
    print(out)
