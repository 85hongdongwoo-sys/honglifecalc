"""/at/familienbonus-plus-rechner.html (2026-12-18) — Deutsch (Österreich).

Rechner (Original): Familienbonus = (u x 2.000,16 + o x 700,08) x Anteil, höchstens bis zur eingegebenen Steuer.
Beträge 2026 richtig; Kindermehrbetrag fehlte; keine Regeln ab 2027.
Rechner erweitert (Input-IDs u, o, a, t bleiben):
  - neu #y Jahr 2026 / 2027.
  - #a zusätzlich 75 % / 25 % (ab 2027). 2026 nur 100/0 oder 50/50 -> 75/25 wird mit Hinweis als 50 % gerechnet.
  - neu #p zweite anspruchsberechtigte Person (Partner/in oder Unterhaltszahler/in) ja/nein: ohne -> immer 100 %.
  - neu #k Kind unter 4 bzw. mit erhöhter Familienbeihilfe im Haushalt: 2027 ohne ein solches Kind ist 100 % nicht mehr
    möglich -> gerechnet mit 75 %; mit einem solchen Kind nur 100/0 oder 50/50 -> 75/25 wird als 50 % gerechnet.
  - neu #e zu versteuerndes Jahreseinkommen (optional): Tarifsteuer nach § 33 Abs. 1 (2026 bzw. 2027) ersetzt dann #t.
  - neu #m Kindermehrbetrag-Voraussetzung (AVAB/AEAB oder Partner/in auch < 700 € je Kind):
    KMB = max(0, 700 x Kinderzahl - Tarifsteuer).
  Voreinstellung 2026 / 2 / 0 / 100 % / 6.000 -> € 4.000,32 (Playwright #out identisch).
Kein geteilter Code (Rechnung steht nur in dieser Seite) -> kein Patch-Skript.

Geprüft am 18.12.2026:
- BMF „Familienbonus Plus“ (1.1.2026): 166,68 €/Monat bzw. 2.000,16 € bis 18, 58,34 €/700,08 € ab 18 mit Familienbeihilfe
  (seit 2024; 2022-2023 650 €; 2021 1.500/500); höchstens bis null; Aufteilung 50/50 oder 100/0; zu viel beantragt -> je
  Hälfte; E 30 beim Arbeitgeber, E 31 Änderungen, L 1k / L 1k-bF, FinanzOnline, Antrag in der ANV wiederholen;
  Kindermehrbetrag 700 € je Kind seit 2024, Grenzen 2026 17.038 / 20.538 / 23.356 / 25.689 € (2025: 16.803 / 20.303 /
  23.077 / 25.410), Voraussetzungen AVAB/AEAB oder Partner mit wenig Steuer, Kinderabsetzbetrag > 6 Monate, 30 Tage Einkünfte,
  Ausschluss 330 Tage AlG/NH/Mindestsicherung/Grundversorgung; kein eigener Antrag (L 1 Punkt 5.2, E 1 Punkt 4.2);
  Kinder in EU/EWR/Schweiz mit (Differenz-)Zahlung.
- BMF „FAQ Familienbonus Plus ab 2027“ (5.10.2026): Aufteilung ab 1.1.2027: Kind unter 4 / erhöhte FB -> 50/50 oder 100/0;
  ab 4 ohne weiteres Kind unter 4 -> nur 50/50 oder 75/25; Monat des 4. Geburtstags noch 100 %; einzige berechtigte Person
  100 %; Unterhaltszahler nur bei voller Unterhaltsleistung; Formular E 33 an Arbeitgeber, ggf. neu abgeben; E 31 binnen
  1 Monat; Verzicht binnen 5 Jahren; Geburt Juni -> 1.166,76 €, 18. Geburtstag Februar -> 916,76 €.
- RIS § 33 EStG idF BGBl. I 62/2026 (NOR40279911, ab 1.1.2027): Abs. 2 Familienbonus zuerst, nur soweit Steuer nach Abs. 1;
  Abs. 3a Z 2/3 Aufteilung; Abs. 4 Z 3 Unterhaltsabsetzbetrag 38/56/75 (2027: 39/58/77); Abs. 7 Kindermehrbetrag 700 € je Kind
  (Differenz zur Steuer nach Abs. 1); Abs. 1a Valorisierung nur Abs. 4, 5, 6, 8 (nicht 3a, nicht 7).
- BGBl. II 260/2026 Inflationsanpassungsverordnung 2027: Stufen 13.846 / 22.491 / 37.285 / 71.960 / 107.236; AVAB/AEAB 626 /
  847 / +280, Partnergrenze 7.579; UAB 39 / 58 / 77. EB: Inflation 3,4 %, zwei Drittel = 2,2666 %.
- BMF „Alleinverdiener- und Alleinerzieherabsetzbetrag“ (1.1.2026): 2026 612 / 828 / +273, 2025 601 / 813 / +268; Grenze 7.411
  (2025: 7.284). BMF Übersicht Absetzbeträge: UAB 2026 38/56/75.
- USP Tarifstufen 2026: 13.539 / 21.992 / 36.458 / 70.365 / 104.859 / 1 Mio, 0-20-30-40-48-50-55 %.
- USP Steuerabsetzbeträge: Kinderabsetzbetrag 70,90 € 2025, 2026, 2027.
- oesterreich.gv.at BBG 2027-2028 (BGBl. I 62/2026): Familienbonus-Aufteilung neu; Valorisierung Kinderabsetzbetrag/
  Familienbeihilfe auch 2028 ausgesetzt.
- oesterreich.gv.at „Familienbonus Plus und Kindermehrbetrag“ (7.9.2026), „Allgemeines zur ANV“ (5 Jahre).
- BMF „Kinderzuschlag“: 61,60 €/Monat 2026 je Kind unter 18 für AVAB/AEAB mit Einkünften bis 26.419,60 €.
Weggelassen (nicht amtlich bestätigt): Kindermehrbetrag-Einkommensgrenzen 2027, ob die 330-Tage-Ausschlussregel ab 2027
unverändert gilt, Höhe der Familienbeihilfe 2026/2027. RIS GeltendeFassung (Gesamtabfrage) nicht ladbar (Freigabe fehlte).
"""
import sys
sys.path.insert(0, '/home/claude/honglifecalc/build')
from decimal import Decimal, ROUND_HALF_UP
from enrich_lib import build, table, add_top

P = '/at/familienbonus-plus-rechner.html'
CHK = '18. Dezember 2026'
U18, O18, KMB = 2000.16, 700.08, 700
BR = {2026: [(13539, 0), (21992, .2), (36458, .3), (70365, .4), (104859, .48), (1e6, .5), (1e18, .55)],
      2027: [(13846, 0), (22491, .2), (37285, .3), (71960, .4), (107236, .48), (1e6, .5), (1e18, .55)]}


def tax(x, y=2026):
    t, lo = 0, 0
    for hi, r in BR[y]:
        if x > lo:
            t += (min(x, hi) - lo) * r
        lo = hi
    return max(0, t)


def fb(u=2, o=0, a=1, t=6000, y=2026, p=1, k=0, m=0, e=0):
    t = tax(e, y) if e > 0 else t
    sh = a
    if not p:
        sh = 1
    elif y == 2026 and a in (.75, .25):
        sh = .5
    elif y == 2027 and k and a in (.75, .25):
        sh = .5
    elif y == 2027 and not k and a == 1:
        sh = .75
    full = (u * U18 + o * O18) * sh
    eff = min(full, max(0, t))
    n = u + o
    kmb = max(0, KMB * n - t) if (m and n) else 0
    return dict(t=t, sh=sh, full=full, eff=eff, lost=full - eff, kmb=kmb, tot=eff + kmb)


def q(x): return Decimal(repr(round(x, 6))).quantize(Decimal('0.01'), ROUND_HALF_UP)
def eur(x, d=2):
    s = f'{q(x):,.2f}' if d else f'{Decimal(repr(x)).quantize(Decimal("1"), ROUND_HALF_UP):,}'
    return '€ ' + s.replace(',', 'X').replace('.', ',').replace('X', '.')
def n0(x): return f'{x:,}'.replace(',', '.')


def full_at(amount, y=2026):
    """Zu versteuerndes Einkommen, ab dem die Tarifsteuer den Betrag erreicht."""
    lo, t = 0, 0
    for hi, r in BR[y]:
        if r and t + (hi - lo) * r >= amount:
            return lo + (amount - t) / r
        t += (hi - lo) * r
        lo = hi


D = fb()
# Beträge-Tabelle
T_AMT = table(['', 'pro Monat', 'pro Jahr', '75 % / 25 % (ab 2027)', '50 %'], [
    ['Kind bis zum Monat des 18. Geburtstags', '€ 166,68', eur(U18), f'{eur(U18 * .75)} / {eur(U18 * .25)}', eur(U18 / 2)],
    ['Kind ab 18 mit Familienbeihilfe', '€ 58,34', eur(O18), f'{eur(O18 * .75)} / {eur(O18 * .25)}', eur(O18 / 2)],
    ['Kindermehrbetrag (statt, bei wenig Steuer)', '–', 'bis € 700 je Kind', '–', '–']])

INC = [15000, 18000, 20000, 22000, 25000, 30000, 35000, 40000]
T_INC = table(['Zu versteuerndes Einkommen', 'Tarifsteuer 2026', '1 Kind', '2 Kinder', '3 Kinder'],
              [[eur(e, 0), eur(tax(e)), eur(fb(1, 0, 1, 0, e=e)['eff']), eur(fb(2, 0, 1, 0, e=e)['eff']), eur(fb(3, 0, 1, 0, e=e)['eff'])] for e in INC])
T_FULL = table(['Kinder unter 18 (100 %)', 'Familienbonus pro Jahr', 'voll nutzbar ab (2026)', 'voll nutzbar ab (2027)'],
               [[str(n), eur(n * U18), eur(full_at(n * U18), 0), eur(full_at(n * U18, 2027), 0)] for n in (1, 2, 3, 4)])
T_KMB = table(['Kinder', 'Kindermehrbetrag höchstens', 'Tarifsteuer unter', 'Einkommensgrenze 2025', 'Einkommensgrenze 2026'], [
    ['1', '€ 700', '€ 700', '€ 16.803', '€ 17.038'], ['2', '€ 1.400', '€ 1.400', '€ 20.303', '€ 20.538'],
    ['3', '€ 2.100', '€ 2.100', '€ 23.077', '€ 23.356'], ['4', '€ 2.800', '€ 2.800', '€ 25.410', '€ 25.689']])
T_AV = table(['Alleinverdiener-/Alleinerzieherabsetzbetrag', '2025', '2026', '2027'], [
    ['mit 1 Kind', '€ 601', '€ 612', '€ 626'], ['mit 2 Kindern', '€ 813', '€ 828', '€ 847'],
    ['für jedes weitere Kind', '+ € 268', '+ € 273', '+ € 280'],
    ['Einkommensgrenze Partner/in (AVAB)', '€ 7.284', '€ 7.411', '€ 7.579']])
T_UAB = table(['Unterhaltsabsetzbetrag pro Monat', '2025', '2026', '2027'], [
    ['1. Kind', '€ 37', '€ 38', '€ 39'], ['2. Kind', '€ 55', '€ 56', '€ 58'], ['jedes weitere Kind', '€ 73', '€ 75', '€ 77']])

E1 = D
E2 = fb(1, 0, 1, 0, p=0, m=1, e=16000)
E3a = fb(2, 0, .5, 0, e=30000)
E3b = fb(2, 0, .5, 0, e=18000)
E4a = fb(1, 0, 1, 0, y=2027, p=1, k=0, e=40000)
E4b = fb(1, 0, .25, 0, y=2027, p=1, k=0, e=14000)
E4c = fb(1, 0, .25, 2000, y=2027, p=1, k=0)
E5 = fb(0, 1, 1, 3000)
E6 = fb(3, 0, 1, 0, e=25000)
E6k = fb(3, 0, 1, 0, m=1, e=25000)

form = '''<form class="card" id="form" onsubmit="return false"><h2>Ihre Angaben</h2><label class="f"><span>Steuerjahr</span><select id="y"><option value="2026" selected>2026</option><option value="2027">2027 (neue Aufteilung)</option></select></label><label class="f"><span>Kinder unter 18 Jahren</span><input id="u" inputmode="decimal" value="2"></label><label class="f"><span>Kinder ab 18 mit Familienbeihilfe</span><input id="o" inputmode="decimal" value="0"></label><label class="f"><span>Gibt es eine zweite berechtigte Person?</span><select id="p"><option value="1" selected>Ja (Partner/in oder Unterhaltszahler/in)</option><option value="0">Nein, nur ich</option></select><small>Ohne zweite berechtigte Person steht Ihnen immer der volle Betrag zu.</small></label><label class="f"><span>Beantragung</span><select id="a"><option value="1" selected>100 % durch eine Person</option><option value=".75">75 % (ab 2027)</option><option value=".5">50 % (Aufteilung mit dem anderen Elternteil)</option><option value=".25">25 % (ab 2027)</option></select></label><label class="f"><span>Lebt im Haushalt ein Kind unter 4 Jahren oder mit erhöhter Familienbeihilfe?</span><select id="k"><option value="0" selected>Nein</option><option value="1">Ja</option></select><small>Nur für 2027 wichtig: Dann bleibt 100/0 erlaubt.</small></label><label class="f"><span>Ihre Einkommensteuer laut Tarif pro Jahr (€)</span><input id="t" inputmode="decimal" value="6.000"><small>Steuer vor allen Absetzbeträgen, ohne Steuer auf 13./14. Gehalt.</small></label><label class="f"><span>Oder: zu versteuerndes Jahreseinkommen (€)</span><input id="e" inputmode="decimal" value=""><small>Wenn ausgefüllt, berechnet der Rechner die Tarifsteuer selbst und ersetzt das Feld darüber.</small></label><label class="f"><span>Kindermehrbetrag prüfen?</span><select id="m"><option value="0" selected>Nein</option><option value="1">Ja – ich habe den Alleinverdiener-/Alleinerzieherabsetzbetrag oder auch mein/e Partner/in zahlt wenig Steuer</option></select></label></form>'''

calc = '''function calc(){const y=$('y')?$('y').value:'2026',B={2026:[[13539,0],[21992,.2],[36458,.3],[70365,.4],[104859,.48],[1e6,.5],[1e18,.55]],2027:[[13846,0],[22491,.2],[37285,.3],[71960,.4],[107236,.48],[1e6,.5],[1e18,.55]]}[y]||[[13539,0],[21992,.2],[36458,.3],[70365,.4],[104859,.48],[1e6,.5],[1e18,.55]];
 const u=Math.max(0,Math.round(num('u'))),o=Math.max(0,Math.round(num('o'))),a=+$('a').value,p=$('p')?+$('p').value:1,k=$('k')?+$('k').value:0,m=$('m')?+$('m').value:0,e=$('e')?num('e'):0,t=Math.max(0,e>0?prog(e,B):num('t')),w=[];
 let sh=a;
 if(!p){sh=1;if(a!==1)w.push('Ohne zweite berechtigte Person steht Ihnen der volle Betrag zu – gerechnet mit 100 %.')}
 else if(y==='2026'&&(a===.75||a===.25)){sh=.5;w.push('2026 gibt es nur 100/0 oder 50/50 – gerechnet mit 50 %.')}
 else if(y==='2027'&&k&&(a===.75||a===.25)){sh=.5;w.push('Mit einem Kind unter 4 im Haushalt nur 100/0 oder 50/50 – gerechnet mit 50 %.')}
 else if(y==='2027'&&!k&&a===1){sh=.75;w.push('Ab 2027 für Kinder ab 4 nur noch 50/50 oder 75/25 – gerechnet mit 75 %.')}
 const n=u+o,full=(u*2000.16+o*700.08)*sh,eff=Math.min(full,t),kmb=(m&&n)?Math.max(0,700*n-t):0;
 const r=[['Ihr Anteil',pc(sh,0)],['Anspruch laut Kinderzahl',mf(full,2)],[e>0?'Tarifsteuer aus Einkommen':'Tarifsteuer laut Eingabe',mf(t,2)],['Durch Steuer gedeckt',mf(eff,2)],['Nicht nutzbar (Steuer zu gering)',mf(full-eff,2),full>eff+.005?'neg':'']];
 if(m)r.push(['Kindermehrbetrag (Gutschrift)',mf(kmb,2),kmb>0?'pos':'']);else if(n&&t<700*n)r.push(['Kindermehrbetrag möglich?','bis '+mf(700*n-t,2)+' – Voraussetzungen siehe unten']);
 if(m)r.push(['Entlastung gesamt',mf(eff+kmb,2)]);
 w.forEach(x=>r.push(['Hinweis',x,'neg']));
 return big('Familienbonus Plus '+y,mf(eff,2),'pro Monat '+mf(eff/12,2)+(kmb>0?' · plus Kindermehrbetrag '+mf(kmb,2):''))+kv(r)}
'''

ART = f'''<h2 id="hoehe">Wie hoch ist der Familienbonus Plus 2026?</h2>
<p>Für jedes Kind unter 18 gibt es 2026 bis zu <b>€ 2.000,16</b> im Jahr, das sind € 166,68 im Monat. Für ein Kind ab 18, für das noch Familienbeihilfe fließt, sind es € 700,08 im Jahr oder € 58,34 im Monat. 2027 bleiben beide Beträge gleich. Neu ist 2027 nur, wie sich Eltern den Bonus aufteilen dürfen.</p>
<p>Der Familienbonus Plus ist ein Absetzbetrag. Das heißt: Er wird nicht vom Einkommen abgezogen, sondern direkt von der Steuer. € 2.000 Familienbonus machen Ihre Steuer also um volle € 2.000 kleiner, nicht nur um einen Prozentsatz davon. Der Haken: weiter als bis auf null geht es nicht. Wer wenig Steuer zahlt, bekommt weniger.</p>
<div id="betraege">{T_AMT}</div>
<p>Der höhere Betrag gilt bis einschließlich des Monats, in dem das Kind 18 wird. Danach zählt der kleinere Betrag, solange Familienbeihilfe bezogen wird, etwa während einer Lehre oder eines Studiums. Endet die Familienbeihilfe, endet auch der Familienbonus. Für Kinder mit erhöhter Familienbeihilfe wegen einer Behinderung gibt es laut BMF keine Altersgrenze.</p>
<p>Im ersten und im letzten Jahr wird nach Monaten gerechnet, ab dem Geburtsmonat. Ein Kind, das im Juni zur Welt kommt, bringt im Geburtsjahr 7 × € 166,68 = <b>€ 1.166,76</b>. Wird ein Kind im Februar 18, sind es in diesem Jahr 2 × € 166,68 plus 10 × € 58,34 = € 916,76.</p>

<h2 id="neu-2027">Familienbonus Plus 2027: was sich ändert</h2>
<p>Ab 1. Jänner 2027 gilt eine neue Aufteilung, beschlossen mit dem Budgetbegleitgesetz 2027–2028 (BGBl. I Nr. 62/2026). Der Betrag pro Kind bleibt gleich. Geändert hat sich, wer wie viel davon nehmen darf, wenn zwei Personen berechtigt sind, also beide Eltern oder ein Elternteil und die Person, die Unterhalt zahlt.</p>
<ul>
<li><b>Kind unter 4</b> oder mit erhöhter Familienbeihilfe: wie bisher 100/0 oder 50/50.</li>
<li><b>Kind ab 4</b>, und im Haushalt lebt kein anderes Kind unter 4 oder mit erhöhter Familienbeihilfe: nur noch 50/50 oder 75/25. Eine Person allein darf nicht mehr 100 % nehmen.</li>
<li>Im Monat des 4. Geburtstags geht 100 % noch ein letztes Mal.</li>
<li>Gibt es nur eine berechtigte Person, zum Beispiel weil der andere Elternteil keinen Unterhalt zahlt und kein neuer Partner da ist, bleibt es bei 100 %.</li>
</ul>
<p>In Zahlen: Bei 75/25 bekommt eine Person für ein Kind unter 18 höchstens € 1.500,12, die andere € 500,04. Für ein Kind ab 18 sind es € 525,06 und € 175,02. Das trifft vor allem Familien, in denen ein Elternteil kaum Steuer zahlt, oft weil er oder sie Teilzeit arbeitet. Bisher hat in solchen Familien meist der besser verdienende Elternteil den ganzen Bonus genommen. Ab 2027 können die 25 % beim anderen Elternteil verfallen, wenn dort keine Steuer anfällt.</p>
<p>Für den Arbeitgeber gibt es für 2027 das Formular <b>E 33</b>. Wer bisher 100 % für ein Kind ab 4 über die Lohnverrechnung bekommen hat, muss es neu abgeben, wenn die alte Aufteilung nicht mehr erlaubt ist. Mein Rat: Reden Sie noch vor Jänner mit Ihrer Personalabteilung. Sonst kann die Arbeitnehmerveranlagung für 2027 eine Nachzahlung bringen.</p>

<h2 id="steuer">Warum der Bonus nicht höher als Ihre Steuer sein kann</h2>
<p>Ein Beispiel: Sie haben 2026 ein zu versteuerndes Einkommen von € 20.000 und zwei Kinder unter 18. Die Steuer laut Tarif beträgt {eur(tax(20000))}. Ihr Familienbonus wären € 4.000,32, nutzbar sind aber nur {eur(fb(2, 0, 1, 0, e=20000)['eff'])}. Der Rest verfällt. Ausbezahlt wird er nicht.</p>
<p>Zu versteuerndes Einkommen heißt: Bruttobezug minus Sozialversicherung, Werbungskosten und Sonderausgaben, ohne Urlaubs- und Weihnachtsgeld. Das 13. und 14. Gehalt wird getrennt mit festen Sätzen besteuert, und diese Steuer kann der Familienbonus nicht senken. Den Familienbonus zieht das Finanzamt außerdem vor allen anderen Absetzbeträgen ab, etwa vor dem Verkehrsabsetzbetrag. Deshalb ist die Steuer laut Tarif der richtige Wert für den Rechner, nicht die Lohnsteuer am Lohnzettel.</p>
<div id="einkommen-tabelle">{T_INC}</div>
<p class="note">Tarifsteuer nach den Stufen 2026 (0 % bis € 13.539, 20 % bis € 21.992, 30 % bis € 36.458, 40 % bis € 70.365). Familienbonus bei 100 % für Kinder unter 18, begrenzt auf die Tarifsteuer. Berechnet mit der Formel dieses Rechners.</p>
<p>Ab welchem Einkommen kommt der volle Bonus an? Das zeigt die nächste Tabelle. 2027 liegen die Grenzen etwas höher, weil die Steuerstufen um zwei Drittel der Inflation angehoben werden, der Familienbonus aber gleich bleibt.</p>
{T_FULL}

<h2 id="kindermehrbetrag">Kindermehrbetrag: bei wenig oder keiner Steuer</h2>
<p>Wer so wenig verdient, dass der Familienbonus kaum wirkt, bekommt unter Umständen den Kindermehrbetrag. Das ist eine echte Gutschrift vom Finanzamt: Liegt die Steuer laut Tarif unter € 700 pro Kind, wird die Differenz auf € 700 ausbezahlt. Bei zwei Kindern liegt die Schwelle bei € 1.400, bei drei bei € 2.100.</p>
<div id="kmb-tabelle">{T_KMB}</div>
<p class="note">Einkommensgrenzen laut BMF. Für 2027 hat das BMF noch keine Grenzen veröffentlicht; der Betrag von € 700 je Kind steht unverändert im Gesetz.</p>
<p>Die Voraussetzungen sind streng. Sie brauchen den Alleinverdiener- oder Alleinerzieherabsetzbetrag, oder auch Ihr Partner oder Ihre Partnerin zahlt weniger als € 700 Steuer pro Kind. Sie müssen an mindestens 30 Tagen im Jahr steuerpflichtige Einkünfte gehabt haben, oder das ganze Jahr Kinderbetreuungsgeld, Wochengeld oder Pflegekarenzgeld bekommen. Laut BMF (Stand 2026) gibt es keinen Kindermehrbetrag, wenn Sie 330 Tage oder mehr Arbeitslosengeld, Notstandshilfe, Mindestsicherung oder Grundversorgung bezogen haben. Ein eigener Antrag ist nicht nötig. In der Erklärung bestätigen Sie nur, dass kein Ausschlussgrund vorliegt.</p>
<p>Zusammen bringen Familienbonus und Kindermehrbetrag in solchen Fällen bis zu € 700 pro Kind. Bei einer Tarifsteuer von € 300 und einem Kind sind das € 300 Familienbonus plus € 400 Kindermehrbetrag.</p>

<h2 id="beispiele">Sechs Rechenbeispiele</h2>
<h3>Zwei Kinder, ein Elternteil nimmt alles (2026)</h3>
<p>Ein Vater zahlt € 6.000 Steuer laut Tarif und beantragt für beide Kinder unter 18 je 100 %. Er bekommt die vollen <b>{eur(E1['eff'])}</b>, also {eur(E1['eff'] / 12)} pro Monat über die Lohnverrechnung. Die Mutter beantragt nichts. Das ist die Voreinstellung im Rechner.</p>
<h3>Alleinerzieherin mit kleinem Einkommen (2026)</h3>
<p>Eine Alleinerzieherin hat ein zu versteuerndes Einkommen von € 16.000 und ein Kind. Die Tarifsteuer beträgt {eur(E2['t'])}. Der Familienbonus deckt genau diese {eur(E2['eff'])}. Weil sie den Alleinerzieherabsetzbetrag hat, bekommt sie zusätzlich {eur(E2['kmb'])} Kindermehrbetrag. Zusammen {eur(E2['tot'])}. Der Alleinerzieherabsetzbetrag von € 612 kommt noch dazu, er ist im Rechner nicht enthalten.</p>
<h3>Aufteilung 50/50 bei unterschiedlichen Gehältern (2026)</h3>
<p>Ein Paar mit zwei Kindern teilt halbe-halbe. Er verdient € 30.000 (Tarifsteuer {eur(E3a['t'])}), sie € 18.000 (Tarifsteuer {eur(E3b['t'])}). Jeder Anteil wäre {eur(E3a['full'])}. Er nutzt den vollen Anteil, sie nur {eur(E3b['eff'])}. Gemeinsam verlieren sie {eur(E3b['lost'])}. Hätte er 2026 alles genommen, wären die ganzen € 4.000,32 angekommen. Für 2026 ist das noch erlaubt, über die Arbeitnehmerveranlagung auch rückwirkend.</p>
<h3>Dieselbe Familie 2027, Kind ist 6</h3>
<p>Ein Kind, sechs Jahre alt, kein jüngeres Geschwister. Der Vater (€ 40.000 Einkommen) will 100 %. Ab 2027 geht das nicht mehr. Mehr als 75 % sind nicht möglich, also {eur(E4a['eff'])}. Die Mutter verdient € 14.000. Ihre Tarifsteuer ist {eur(E4b['t'])}, ihr Anteil von {eur(E4b['full'])} wirkt nur in dieser Höhe. Hätte sie € 2.000 Steuer, käme ihr Anteil voll an: {eur(E4c['eff'])}. Einen Kindermehrbetrag gibt es für sie nicht, weil der Vater mehr als € 700 Steuer zahlt und sie keinen Alleinverdienerabsetzbetrag hat.</p>
<h3>Studentin mit 19 Jahren</h3>
<p>Für eine Tochter, die studiert und Familienbeihilfe bekommt, gibt es {eur(E5['eff'])} im Jahr, also € 58,34 im Monat. Bei € 3.000 Steuer kommt der Betrag voll an. Endet die Familienbeihilfe, etwa mit dem 24. Geburtstag oder weil das Studium zu lange dauert, endet auch der Familienbonus.</p>
<h3>Drei Kinder, Teilzeit (2026)</h3>
<p>Eine Mutter mit drei Kindern unter 18 hat € 25.000 zu versteuern. Die Tarifsteuer beträgt {eur(E6['t'])}. Von den {eur(E6['full'])} Familienbonus nutzt sie {eur(E6['eff'])}, {eur(E6['lost'])} verfallen. Kindermehrbetrag gibt es nicht, weil ihre Steuer über € 2.100 liegt. Ist der Vater im selben Haushalt und verdient mehr, ist es klüger, wenn er den Bonus nimmt.</p>

<h2 id="getrennt">Getrennte Eltern und Unterhalt</h2>
<p>Bei getrennten Eltern teilen sich der Elternteil mit der Familienbeihilfe und der Elternteil, der Unterhalt zahlt, den Familienbonus. Der Unterhaltszahler bekommt seinen Teil nur, wenn er den gesetzlichen Unterhalt auch wirklich voll bezahlt. Daran hängt auch der Unterhaltsabsetzbetrag, ein eigener Absetzbetrag für Kinder, die nicht im eigenen Haushalt leben.</p>
{T_UAB}
<p>2026 gilt: 100/0 oder 50/50. Ab 2027 gilt auch hier die 4-Jahres-Regel: für ein Kind ab 4 nur 50/50 oder 75/25. Wurde der Unterhalt nicht in allen Monaten voll bezahlt, rechnet das Finanzamt monatsweise. Dafür gibt es die Beilage L 1k-bF. Wer das ganze Jahr keinen Unterhalt zahlt, bekommt keinen Familienbonus; dann steht dem anderen Elternteil der volle Betrag zu. Ein neuer Partner, der keine Familienbeihilfe bekommt, hat keinen Anspruch, solange der andere Elternteil Unterhalt zahlt.</p>

<h2 id="weitere">Was es für Familien sonst noch gibt</h2>
<p>Der Familienbonus kommt zu anderen Leistungen dazu. Der Alleinverdiener- und der Alleinerzieherabsetzbetrag werden auch dann ausbezahlt, wenn Sie keine Steuer zahlen. Alleinverdiener heißt: Ihr Partner oder Ihre Partnerin verdient höchstens die Grenze in der letzten Zeile. Alleinerzieher heißt: Sie leben mehr als sechs Monate im Jahr ohne Partner mit dem Kind.</p>
{T_AV}
<p>Mit der Familienbeihilfe bekommen Sie außerdem den Kinderabsetzbetrag, € 70,90 im Monat pro Kind. Er bleibt 2025, 2026 und 2027 gleich, und das Budgetbegleitgesetz 2027–2028 setzt die Erhöhung auch für 2028 aus. Seit Juli 2025 gibt es für Alleinverdiener und Alleinerzieher mit kleinem Einkommen zusätzlich den Kinderzuschlag: 2026 € 61,60 im Monat pro Kind unter 18, bei Einkünften bis € 26.419,60.</p>
<p>Der Familienbonus selbst wird nicht an die Inflation angepasst. Er liegt seit 2022 bei € 2.000,16, der Betrag ab 18 seit 2024 bei € 700,08. Auch die € 700 Kindermehrbetrag sind fix. Weil die Steuerstufen jedes Jahr steigen, zahlen Familien mit kleinem Einkommen bei gleichem Lohn etwas weniger Steuer und können dadurch etwas weniger Familienbonus nutzen.</p>

<h2 id="beantragen">Wie und wann beantragen?</h2>
<p>Es gibt zwei Wege, und am Ende kommt gleich viel heraus. Nur der Zeitpunkt ist anders.</p>
<p><b>Monatlich über den Arbeitgeber:</b> Sie geben das Formular beim Dienstgeber ab, für 2026 das E 30, für 2027 das E 33. Dann zahlt Ihnen die Lohnverrechnung jeden Monat weniger Lohnsteuer ab, bei einem Kind unter 18 bis zu € 166,68. Nach einem Jobwechsel geben Sie das Formular beim neuen Arbeitgeber wieder ab. Ändert sich etwas, etwa weil die Familienbeihilfe endet, melden Sie das mit dem E 31 innerhalb eines Monats.</p>
<p><b>Einmal im Jahr über die Arbeitnehmerveranlagung:</b> In FinanzOnline oder auf Papier mit der Beilage L 1k, bei getrennten Eltern mit wechselnden Verhältnissen mit der L 1k-bF. Selbständige legen die L 1k der Einkommensteuererklärung E 1 bei. Die Arbeitnehmerveranlagung geht fünf Jahre zurück: Für 2026 haben Sie bis Ende 2031 Zeit.</p>
<p>Wichtig, und hier passieren die meisten Fehler: Wer den Bonus über den Arbeitgeber bekommt, muss ihn in der Arbeitnehmerveranlagung trotzdem noch einmal beantragen. Sonst rechnet das Finanzamt so, als hätten Sie keinen Anspruch, und fordert das Geld zurück. Ein Antrag lässt sich innerhalb von fünf Jahren zurückziehen. Das hilft, wenn ein Elternteil seinen Anteil nicht nutzen kann und das Kind noch unter 4 ist: Dann kann der andere 100 % nehmen.</p>

<h2 id="ausland">Kind lebt im Ausland</h2>
<p>Den Familienbonus gibt es für Kinder, für die Familienbeihilfe aus Österreich bezogen wird. Lebt das Kind dauerhaft in einem anderen EU-Staat, im EWR oder in der Schweiz, gilt er ebenfalls, auch wenn Österreich nur eine Ausgleichs- oder Differenzzahlung leistet und diese null ist. Die Beträge sind in diesem Fall dieselben wie in Österreich.</p>
'''

FAQ = [
    ('Wie viel Familienbonus Plus bekomme ich für 2 Kinder?',
     'Für zwei Kinder unter 18 bis zu € 4.000,32 im Jahr (€ 333,36 im Monat), wenn eine Person 100 % beantragt und mindestens so viel Steuer laut Tarif zahlt. Bei 50/50 sind es pro Elternteil € 2.000,16.'),
    ('Wie hoch ist der Familienbonus Plus 2027?',
     'Gleich wie 2026: € 2.000,16 pro Jahr für ein Kind unter 18 und € 700,08 für ein Kind ab 18 mit Familienbeihilfe. Neu ist die Aufteilung: Für Kinder ab 4 gibt es bei zwei berechtigten Personen nur noch 50/50 oder 75/25.'),
    ('Wie hoch ist der Familienbonus Plus ab 18 Jahren?',
     '€ 58,34 im Monat oder € 700,08 im Jahr, solange für das Kind Familienbeihilfe bezogen wird.'),
    ('Wird der Familienbonus Plus ausgezahlt, wenn ich keine Steuer zahle?',
     'Nein. Er senkt die Steuer höchstens auf null. Bei wenig Steuer kann stattdessen der Kindermehrbetrag zustehen: bis € 700 pro Kind, wenn Sie den Alleinverdiener- oder Alleinerzieherabsetzbetrag haben oder auch Ihr Partner wenig Steuer zahlt.'),
    ('Welches Formular brauche ich für den Familienbonus Plus?',
     'Beim Arbeitgeber für 2026 das E 30, für 2027 das E 33. Änderungen melden Sie mit dem E 31. In der Arbeitnehmerveranlagung beantragen Sie ihn in FinanzOnline oder mit der Beilage L 1k (bzw. L 1k-bF).'),
    ('Muss ich den Familienbonus Plus jedes Jahr neu beantragen?',
     'Beim Arbeitgeber gilt das Formular weiter, bis sich etwas ändert oder Sie den Job wechseln. In der Arbeitnehmerveranlagung müssen Sie ihn aber jedes Jahr angeben, sonst droht eine Nachzahlung.'),
    ('Was ist der halbe Familienbonus Plus?',
     'Die Aufteilung 50/50: Jeder Elternteil bekommt die Hälfte, also € 1.000,08 pro Kind unter 18 im Jahr. Wer zu viel beantragt, bekommt automatisch nur die Hälfte.'),
    ('Bekommen Selbständige den Familienbonus Plus?',
     'Ja. Sie beantragen ihn mit der Beilage L 1k zur Einkommensteuererklärung E 1. Die Beträge sind dieselben.'),
    ('Gibt es den Familienbonus Plus bei Arbeitslosengeld oder geringfügiger Beschäftigung?',
     'Nur soweit Steuer anfällt. Arbeitslosengeld ist steuerfrei, ein geringfügiges Einkommen allein meist auch. Der Kindermehrbetrag ist möglich, wenn Sie an mindestens 30 Tagen steuerpflichtige Einkünfte hatten und nicht 330 Tage oder mehr Arbeitslosengeld, Notstandshilfe, Mindestsicherung oder Grundversorgung bezogen haben (BMF, Stand 2026).'),
    ('Wann endet der Familienbonus Plus?',
     'Mit dem Ende der Familienbeihilfe, zum Beispiel spätestens mit 24 bei Ausbildung. Bis zum Monat des 18. Geburtstags gilt der hohe Betrag, danach € 58,34 im Monat.'),
    ('Wie viel bringt der Familienbonus bei getrennten Eltern?',
     'Bis 2026 100/0 oder 50/50 zwischen dem Elternteil mit Familienbeihilfe und dem, der den vollen Unterhalt zahlt. Ab 2027 für Kinder ab 4 nur 50/50 oder 75/25. Wer keinen Unterhalt zahlt, bekommt nichts.'),
]

SRC = (f'<p class="note">Quellen (geprüft am {CHK}): '
       '<a href="https://www.bmf.gv.at/themen/steuern/arbeitnehmerveranlagung/steuertarif-steuerabsetzbetraege/familienbonus-plus.html" rel="nofollow">BMF – Familienbonus Plus</a>; '
       '<a href="https://www.bmf.gv.at/themen/steuern/arbeitnehmerveranlagung/steuertarif-steuerabsetzbetraege/familienbonusplus-faq/faq-familienbonus-plus-ab-2027.html" rel="nofollow">BMF – FAQ Familienbonus Plus ab 2027</a>; '
       '<a href="https://ris.bka.gv.at/Dokumente/Bundesnormen/NOR40279911/NOR40279911.html" rel="nofollow">RIS – § 33 EStG 1988 (ab 1.1.2027)</a>; '
       '<a href="https://www.bmf.gv.at/dam/jcr:0be4f02c-121a-4dc8-a144-ac0d622e24e0/BGBLA_2026_II_260.pdf" rel="nofollow">Inflationsanpassungsverordnung 2027 (BGBl. II Nr. 260/2026)</a>; '
       '<a href="https://www.bmf.gv.at/themen/steuern/arbeitnehmerveranlagung/steuertarif-steuerabsetzbetraege/alleinverdiener-alleinerzieher-absetzbetrag.html" rel="nofollow">BMF – Alleinverdiener-/Alleinerzieherabsetzbetrag</a>; '
       '<a href="https://www.bmf.gv.at/themen/steuern/arbeitnehmerveranlagung/steuertarif-steuerabsetzbetraege/uebersicht-steuerabsetzbetraege.html" rel="nofollow">BMF – Übersicht Absetzbeträge</a>; '
       '<a href="https://www.usp.gv.at/themen/steuern-finanzen/einkommensteuer-ueberblick/weitere-informationen-est/tarifstufen.html" rel="nofollow">USP – Tarifstufen</a>; '
       '<a href="https://www.usp.gv.at/themen/steuern-finanzen/einkommensteuer-ueberblick/weitere-informationen-est/steuerabsetzbetraege.html" rel="nofollow">USP – Steuerabsetzbeträge</a>; '
       '<a href="https://www.bmf.gv.at/kinderzuschlag" rel="nofollow">BMF – Kinderzuschlag</a>; '
       '<a href="https://www.oesterreich.gv.at/de/Gesetzliche-Neuerungen/Bundesgesetzblatt/bbg-2027-28" rel="nofollow">oesterreich.gv.at – Budgetbegleitgesetz 2027–2028</a>; '
       '<a href="https://www.oesterreich.gv.at/themen/steuern_und_finanzen/unterstuetzungen_beihilfen_und_foerderungen/sonstige_beihilfen_und_foerderungen/2/Seite.450114.html" rel="nofollow">oesterreich.gv.at – Familienbonus Plus und Kindermehrbetrag</a>; '
       '<a href="https://www.oesterreich.gv.at/themen/arbeit_beruf_und_pension/arbeitnehmerveranlagung/Seite.340000.html" rel="nofollow">oesterreich.gv.at – Arbeitnehmerveranlagung</a>. '
       'Beispiele mit der Formel dieses Rechners berechnet. Unverbindliche Schätzung; maßgeblich ist der Bescheid des Finanzamts.</p>')

ART += '<h2 id="faq" style="margin-top:22px">Häufige Fragen</h2>' + ''.join(f'<h3>{q_}</h3><p>{a_}</p>' for q_, a_ in FAQ) + SRC

TITLE = 'Familienbonus Plus Rechner 2026/2027 – € 2.000,16 pro Kind'
DESC = 'Familienbonus Plus 2026 und 2027: € 2.000,16 pro Kind unter 18, € 700,08 ab 18. Neue Aufteilung ab 2027, Kindermehrbetrag bis € 700, Formular E 30/E 33.'

if __name__ == '__main__':
    out = build(P, TITLE, DESC, ART, FAQ, form=form, calc=calc)
    add_top(out, [('Von', 'Hong Life Calculators'), ('Geprüft am', CHK), ('Quellen', 'BMF, RIS, USP, oesterreich.gv.at')],
            [('form', 'Rechner'), ('hoehe', 'Höhe 2026'), ('neu-2027', 'Was ändert sich 2027?'), ('steuer', 'Bonus und Steuer'),
             ('kindermehrbetrag', 'Kindermehrbetrag'), ('beispiele', 'Sechs Beispiele'), ('getrennt', 'Getrennte Eltern'),
             ('weitere', 'Weitere Absetzbeträge'), ('beantragen', 'Beantragen'), ('ausland', 'Kind im Ausland'), ('faq', 'Häufige Fragen')],
            toc_title='Auf dieser Seite', views=('#einkommen-tabelle', 'de'))
    print(out)
    for k, v in [('E1', E1), ('E2', E2), ('E3a', E3a), ('E3b', E3b), ('E4a', E4a), ('E4b', E4b), ('E4c', E4c), ('E5', E5), ('E6', E6)]:
        print(k, {a: round(b, 2) for a, b in v.items()})
