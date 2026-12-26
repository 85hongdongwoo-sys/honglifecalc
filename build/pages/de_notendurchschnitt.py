"""/de/notendurchschnitt-rechner.html (2026-12-14) — Deutsch (de-DE), Notendurchschnitt Schule + Studium.

Abgrenzung: /de/abiturnote-rechner.html (de_abiturnote.py) behandelt Block I/II, 17/3 − P/180 und die Punkte-Tabelle.
Diese Seite verlinkt nur dorthin (und auf /de/notenpunkte-umrechnen.html, /de/abitur-block-1-rechner.html) und
wiederholt die Abitur-Inhalte nicht.

Rechner korrigiert (Input-IDs f0–f7, n0–n7, w0–w7, ziel bleiben; Code nur auf dieser Seite, eigene Inline-Funktion):
- Notenstufe kam aus Math.round(a): 2,50 ergab „befriedigend“, 1,50 ergab „gut“. Amtliche Bereichsregeln (Beispiele
  LPO I Bayern § 12, APO Bachelor Uni Trier § 16) zählen bis einschließlich 1,5 als sehr gut, bis 2,5 als gut usw.
  Jetzt: Bereich nach dem auf zwei Stellen abgeschnittenen Schnitt (≤1,50 / ≤2,50 / ≤3,50 / ≤4,50 / ≤5,50 / darüber).
- Leeres oder ungültiges Wunschschnitt-Feld ergab z = 0 und damit „Ziel nicht mehr erreichbar“. Jetzt wird die Zeile
  nur bei einem Ziel von 1 bis 6 gezeigt.
- Werte über 6 (z. B. eingetippte Notenpunkte 13) wurden still als 6 gezählt. Jetzt Hinweis + Link auf den
  Notenpunkte-Rechner.
- Zusätzlich: Zeile „Auf zwei Nachkommastellen abgeschnitten“ und „ungewichteter Schnitt“ zum Vergleich.

Offizielle Quellen, geprüft am 14.12.2026:
- Ministerium für Schule und Bildung NRW, „Wie kommt eine Zeugnisnote zustande?“
  https://www.schulministerium.nrw/wie-kommt-eine-zeugnisnote-zustande — Zeugnisnote aus „Schriftliche Arbeiten“ und
  „Sonstige Leistungen im Unterricht“, beide „angemessen zu berücksichtigen“ (keine feste Rechenformel genannt);
  Notendefinitionen 1–6 (besonderem Maße / voll / im Allgemeinen / Mängel, aber im Ganzen noch / nicht, Grundkenntnisse
  vorhanden, Mängel in absehbarer Zeit behebbar / nicht, Grundkenntnisse so lückenhaft, dass nicht absehbar behebbar);
  Absenkung um bis zu eine Notenstufe bei häufigen Verstößen gegen die sprachliche Richtigkeit.
- Eurydice (EU-Kommission, Länderteil Deutschland), Leistungsbeurteilung Sekundarstufe I:
  https://eurydice.eacea.ec.europa.eu/de/national-education-systems/germany/leistungsbeurteilung-der-allgemeinbildenden-sekundarstufe-i
  — Notenskala 1–6 von der KMK vereinbart; Zeugnisse zweimal im Jahr; Fachnote von der Fachlehrkraft;
  Hauptschulabschluss: mind. ausreichend in allen Fächern oder im Gesamtdurchschnitt; Ausgleich mangelhaft durch
  mind. befriedigend in anderen Fächern.
- Eurydice, Leistungsbeurteilung Sekundarstufe II (Stand 12.03.2026):
  https://eurydice.eacea.ec.europa.eu/de/eurypedia/germany/leistungsbeurteilung-der-allgemeinbildenden-sekundarstufe-ii
  — Note 1 = 15/14/13 Punkte, 2 = 12/11/10, 3 = 9/8/7, 4 = 6/5/4, 5 = 3/2/1, 6 = 0 Punkte.
- Bayern, LPO I § 12 (Beispiel Staatsprüfung Lehramt): https://www.gesetze-bayern.de/Content/Document/BayLPO_I-12
  — gewichteter Durchschnitt, auf zwei Dezimalstellen berechnet, dritte Stelle bleibt unberücksichtigt; 1,00–1,50 sehr
  gut, 1,51–2,50 gut, 2,51–3,50 befriedigend, 3,51–4,50 ausreichend, 4,51–5,50 mangelhaft, über 5,50 ungenügend;
  keine Zwischennoten bei Einzelleistungen.
- Universität Trier, Allgemeine Prüfungsordnung Bachelor (12.11.2007, zuletzt geändert 27.02.2023), § 16
  (als gekennzeichnetes Beispiel): https://www.uni-trier.de/fileadmin/fb1/PAD/Pruefungsangelegenheiten/Ordnungen/Allgemeine_Pruefungsordnung_-_Bachelor.pdf
  — Einzelnoten 1,0/1,3 sehr gut; 1,7/2,0/2,3 gut; 2,7/3,0/3,3 befriedigend; 3,7/4,0 ausreichend; 5,0 nicht ausreichend;
  Modulnote mit LP gewichtet; bis 1,5 sehr gut, über 1,5 bis 2,5 gut, über 2,5 bis 3,5 befriedigend, über 3,5 bis 4,0
  ausreichend, über 4,0 nicht ausreichend; nur erste Dezimalstelle, weitere „ohne Rundung gestrichen“; Gesamtnote =
  LP-gewichteter Schnitt der Module + Bachelorarbeit mit 12 LP.
Nicht verwendet (heute nicht offiziell abrufbar/bestätigt): KMK-Beschluss von 1968 im Wortlaut (kmk.org-PDF zur
Oberstufe beim Abruf blockiert; Punkte-Zuordnung daher über Eurydice), HRK-/KMK-weite Regel zu 0,3-Schritten im Studium,
landesweite Rundungsregeln für normale Schulzeugnisse, Umrechnung von Plus/Minus in Dezimalwerte (z. B. 2− = 2,3).
"""
import sys, math; sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/de/notendurchschnitt-rechner.html'
CHK = '14. Dezember 2026'

calc = r'''function calc(){let s=0,w=0,k=0,su=0,hi=0;const L=['sehr gut','gut','befriedigend','ausreichend','mangelhaft','ungenügend'];
 for(let i=0;i<8;i++){if($('n'+i).value.trim()==='')continue;const r=num('n'+i);if(r>6)hi++;const g=Math.max(1,Math.min(6,r));let wt=$('w'+i).value.trim()===''?1:num('w'+i);if(wt<=0)continue;s+=g*wt;w+=wt;k++;su+=g}
 if(!w)return big('Notendurchschnitt','—','Noten eintragen');
 const a=s/w,a2=Math.floor(a*100+1e-9)/100,a1=Math.floor(a*10+1e-9)/10,st=a2<=1.5?0:a2<=2.5?1:a2<=3.5?2:a2<=4.5?3:a2<=5.5?4:5;
 let h=big('Notendurchschnitt',N(a,2),k+' Fächer · Bereich „'+L[st]+'“');
 const rows=[['Summe Note × Gewicht',N(s,2)],['Summe der Gewichte',N(w,2)],['Durchschnitt (gerundet, 2 Stellen)',N(a,2),'t'],['Auf zwei Stellen abgeschnitten',N(a2,2)],['Auf eine Stelle abgeschnitten',N(a1,1)]];
 if(Math.abs(su/k-a)>1e-9)rows.push(['Zum Vergleich: ohne Gewichtung',N(su/k,2)]);
 const zr=$('ziel').value.trim(),z=num('ziel');
 if(zr!==''&&z>=1&&z<=6){const need=z*(w+1)-s;rows.push(['Nötige Note im nächsten Fach (Gewicht 1) für '+N(z,1),need<1?'Ziel nicht mehr erreichbar (bräuchte besser als 1)':need>=6?'Ziel bereits sicher':'höchstens '+N(Math.floor(need*10+1e-9)/10,1)])}
 h+=kv(rows);
 if(hi)h+='<p class="note">'+hi+' Wert(e) über 6 wurden als 6 gezählt. Sind das Notenpunkte (0–15)? Dann nutzen Sie den <a href="/de/notenpunkte-umrechnen.html">Notenpunkte-Rechner</a>.</p>';
 h+='<p class="note">Kleinere Zahl = bessere Note. Ob gerundet oder abgeschnitten wird, legt die jeweilige Schul- oder Prüfungsordnung fest.</p>';
 return h}'''


# ---- Python-Nachbau der Formel ----
def avg(rows):
    s = sum(g * w for g, w in rows); w = sum(w for _, w in rows)
    return s, w, s / w


def trunc(x, d):
    return math.floor(x * 10 ** d + 1e-9) / 10 ** d


L = ['sehr gut', 'gut', 'befriedigend', 'ausreichend', 'mangelhaft', 'ungenügend']


def stufe(a):
    a2 = trunc(a, 2)
    for i, lim in enumerate([1.5, 2.5, 3.5, 4.5, 5.5]):
        if a2 <= lim:
            return L[i]
    return L[5]


def need(rows, z):
    s, w, _ = avg(rows); n = z * (w + 1) - s
    if n < 1: return 'nicht erreichbar'
    if n >= 6: return 'sicher'
    return trunc(n, 1)


def de(x, d=2):
    return f'{x:.{d}f}'.replace('.', ',')


EA = [(2, 1), (3, 1), (2, 1), (1, 1), (2, 1), (1, 1)]          # Startwerte des Rechners
EB = [(2, 2), (3, 2), (2, 2), (1, 1), (2, 1), (1, 1)]          # Hauptfächer doppelt
EC = [(3, 1), (4, 1), (5, 1), (3, 1), (2, 1), (4, 1), (3, 1), (2, 1)]  # acht Fächer mit einer 5
ED = [(2, 1), (3, 1), (2, 1), (3, 1)]                           # genau 2,5
EE = [(2.3, 10), (1.7, 5), (1.3, 5), (2.0, 5), (1.7, 12)]       # Studium, ECTS
EF = [(2, 1), (2, 1), (3, 1), (3, 1)]                           # Ziel 1,8 unerreichbar
EG = [(1, 1), (2, 1), (2, 1), (1, 1), (2, 1), (2, 1), (1, 1)]  # 1,57 -> Unterschied 1 vs 2 Stellen

for e in (EA, EB, EC, ED, EE, EF, EG):
    s, w, a = avg(e)
    print(e, round(s, 4), w, round(a, 4), trunc(a, 2), trunc(a, 1), stufe(a))
print('need A 1,8:', need(EA, 1.8), 'need F 1,8:', need(EF, 1.8), 'need A 1,5:', need(EA, 1.5), 'need C 3,0:', need(EC, 3.0))
sA, wA, aA = avg(EA); sB, wB, aB = avg(EB); sC, wC, aC = avg(EC); sD, wD, aD = avg(ED)
sE, wE, aE = avg(EE); sG, wG, aG = avg(EG)
uE = sum(g for g, _ in EE) / len(EE)
nA = need(EA, 1.8); nA15 = need(EA, 1.5); nC = need(EC, 3.0)

ex_rows = [
    ['Startwerte: 2, 3, 2, 1, 2, 1', 'alle 1', f'{de(sA)} ÷ {wA}', de(aA), de(trunc(aA, 1), 1), stufe(aA)],
    ['Gleiche Noten, Deutsch/Mathe/Englisch doppelt', '2, 2, 2, 1, 1, 1', f'{de(sB)} ÷ {wB}', de(aB), de(trunc(aB, 1), 1), stufe(aB)],
    ['Acht Fächer: 3, 4, 5, 3, 2, 4, 3, 2', 'alle 1', f'{de(sC)} ÷ {wC}', de(aC), de(trunc(aC, 1), 1), stufe(aC)],
    ['Vier Fächer: 2, 3, 2, 3', 'alle 1', f'{de(sD)} ÷ {wD}', de(aD), de(trunc(aD, 1), 1), stufe(aD)],
    ['Sieben Fächer: 1, 2, 2, 1, 2, 2, 1', 'alle 1', f'{de(sG)} ÷ {wG}', de(aG), de(trunc(aG, 1), 1), stufe(aG)],
    ['Studium: 2,3 · 1,7 · 1,3 · 2,0 · 1,7', 'ECTS 10, 5, 5, 5, 12', f'{de(sE)} ÷ {wE}', de(aE), de(trunc(aE, 1), 1), stufe(aE)],
]

BOX = ('<p class="hl-ans" style="background:#F3F8FF;border:1px solid #D6E6FD;border-radius:12px;padding:12px 14px;margin:0 0 14px;line-height:1.6">'
       'Den Notendurchschnitt rechnen Sie so: alle Noten (mal Gewicht) addieren und durch die Summe der Gewichte teilen. '
       f'Die Noten 2, 3, 2, 1, 2 und 1 ergeben 11 ÷ 6 = <b>{de(aA)}</b>. '
       'Ob danach gerundet oder nach der ersten Stelle abgeschnitten wird, steht 2026 in der jeweiligen Schul- oder Prüfungsordnung; '
       'im Studium ist Abschneiden üblich, dann bleibt eine 1,8.</p>')

note_tab = table(['Note', 'Bezeichnung', 'Was das heißt (sinngemäß)'], [
    ['1', 'sehr gut', 'Die Leistung entspricht den Anforderungen in besonderem Maße.'],
    ['2', 'gut', 'Die Leistung entspricht den Anforderungen voll.'],
    ['3', 'befriedigend', 'Die Leistung entspricht im Allgemeinen den Anforderungen.'],
    ['4', 'ausreichend', 'Die Leistung hat Mängel, entspricht im Ganzen aber noch den Anforderungen.'],
    ['5', 'mangelhaft', 'Die Leistung entspricht nicht den Anforderungen. Grundkenntnisse sind da, die Lücken lassen sich bald schließen.'],
    ['6', 'ungenügend', 'Die Leistung entspricht nicht den Anforderungen. Selbst die Grundkenntnisse sind so lückenhaft, dass sie sich nicht bald schließen lassen.'],
])

band_tab = table(['Durchschnitt', 'Bereich', 'Beispiel'], [
    ['1,00 bis 1,50', 'sehr gut', '1,50 zählt noch als sehr gut'],
    ['1,51 bis 2,50', 'gut', '2,50 zählt noch als gut'],
    ['2,51 bis 3,50', 'befriedigend', '3,25 ist befriedigend'],
    ['3,51 bis 4,50', 'ausreichend', '4,50 ist ausreichend'],
    ['4,51 bis 5,50', 'mangelhaft', '5,00 ist mangelhaft'],
    ['über 5,50', 'ungenügend', '5,60 ist ungenügend'],
])

uni_tab = table(['Einzelnote', 'Bezeichnung', 'Schnitt (Modul, Gesamtnote)'], [
    ['1,0 · 1,3', 'sehr gut', 'bis 1,5'],
    ['1,7 · 2,0 · 2,3', 'gut', 'über 1,5 bis 2,5'],
    ['2,7 · 3,0 · 3,3', 'befriedigend', 'über 2,5 bis 3,5'],
    ['3,7 · 4,0', 'ausreichend', 'über 3,5 bis 4,0'],
    ['5,0', 'nicht ausreichend', 'über 4,0'],
])

ects_rows = [['Mathematik für Informatik', '2,3', '10', de(2.3 * 10, 1)], ['Statistik', '1,7', '5', de(1.7 * 5, 1)],
             ['Programmierung', '1,3', '5', de(1.3 * 5, 1)], ['Seminar', '2,0', '5', de(2.0 * 5, 1)],
             ['Bachelorarbeit', '1,7', '12', de(1.7 * 12, 1)], ['Summe', '', str(wE), de(sE, 1)]]

FAQ = [
    ('Wie berechne ich meinen Notendurchschnitt?',
     f'Alle Noten addieren und durch die Zahl der Fächer teilen. Bei 2, 3, 2, 1, 2 und 1 sind das 11 ÷ 6 = {de(aA)}. '
     'Zählen Fächer verschieden stark, nehmen Sie jede Note mal ihr Gewicht und teilen durch die Summe der Gewichte.'),
    ('Ist ein Schnitt von 2,5 gut?',
     'Ein Schnitt von genau 2,50 liegt auf der Grenze. In Ordnungen mit Bereichen, etwa der bayerischen LPO I oder der Prüfungsordnung der Uni Trier, '
     'zählt 2,50 noch zum Bereich „gut“, ab 2,51 beginnt „befriedigend“. Im Alltag sagt man meist: solide, aber nicht mehr richtig gut.'),
    ('Wird der Notendurchschnitt gerundet oder abgeschnitten?',
     'Das legt die jeweilige Ordnung fest, es gibt keine eine Regel für alle. Die Uni Trier streicht alles nach der ersten Stelle ohne Rundung '
     '(1,87 wird 1,8). Die bayerische LPO I rechnet mit zwei Stellen und lässt die dritte weg. Für die Abiturnote gilt ebenfalls Abschneiden nach der ersten Stelle.'),
    ('Ist meine Zeugnisnote einfach der Schnitt aus den Klassenarbeiten?',
     'Nein. In NRW zum Beispiel setzt sich die Zeugnisnote aus den schriftlichen Arbeiten und den sonstigen Leistungen im Unterricht zusammen, '
     'und beide müssen angemessen berücksichtigt werden. Eine feste Formel schreibt das Ministerium nicht vor. Die Lehrkraft entscheidet; Ihr Schnitt ist nur ein Anhaltspunkt.'),
    ('Wie rechne ich mit Plus und Minus, zum Beispiel 2−?',
     'Eine bundesweit einheitliche Umrechnung in Dezimalzahlen gibt es nicht. Im Zeugnis stehen meist ganze Noten, damit rechnen Sie. '
     'Wollen Sie Klassenarbeiten mit Tendenz mitzählen, fragen Sie die Lehrkraft, mit welchem Wert sie rechnet, und tragen diesen Wert ein, etwa 2,3.'),
    ('Wie berechne ich den Notendurchschnitt im Studium mit ECTS?',
     f'Jede Modulnote mal ihre ECTS-Punkte, alles addieren, durch die Summe der ECTS teilen. Im Beispiel oben ergibt das {de(sE, 1)} ÷ {wE} = {de(aE)}, '
     f'abgeschnitten {de(trunc(aE, 1), 1)}. Tragen Sie im Rechner die ECTS einfach ins Feld „Gewicht“ ein.'),
    ('Welche Note brauche ich noch für meinen Wunschschnitt?',
     f'Formel: Wunschschnitt × (Gewichte + 1) − bisherige Summe. Mit 11 Punkten aus sechs Fächern und Ziel 1,8 sind das 1,8 × 7 − 11 = 1,6. '
     'Die nächste Note muss also 1,6 oder besser sein, praktisch eine 1. Der Rechner zeigt das für ein weiteres Fach mit Gewicht 1.'),
    ('Kann ich Notenpunkte von 0 bis 15 eingeben?',
     'Nein, dieser Rechner arbeitet mit Noten von 1 bis 6. Werte über 6 zählt er als 6 und weist Sie darauf hin. '
     'Für Punkte aus der Oberstufe gibt es den Notenpunkte-Rechner, für das Abitur den Abiturnote-Rechner.'),
    ('Was bedeutet eine 5,0 im Studium?',
     'Im Studium geht die Skala meist nur bis 5,0, und 5,0 heißt „nicht ausreichend“, also nicht bestanden. Eine 6 gibt es dort in der Regel nicht. '
     'Bestanden ist ein Modul bei der Uni Trier mit 4,0 oder besser.'),
    ('Zählen Sport, Kunst und Musik mit?',
     'Im Rechner zählt jedes Fach, das Sie eintragen. Ob ein Fach für einen bestimmten Zweck mitzählt, etwa für eine Bewerbung oder einen Abschluss, '
     'steht in der Ausschreibung oder der Verordnung Ihres Landes. Lassen Sie das Fach im Zweifel einmal mit und einmal ohne rechnen.'),
]

SRC = (f'<p class="note">Quellen (geprüft am {CHK}): '
       '<a href="https://www.schulministerium.nrw/wie-kommt-eine-zeugnisnote-zustande" rel="nofollow">Ministerium für Schule und Bildung NRW – Wie kommt eine Zeugnisnote zustande?</a>; '
       '<a href="https://eurydice.eacea.ec.europa.eu/de/national-education-systems/germany/leistungsbeurteilung-der-allgemeinbildenden-sekundarstufe-i" rel="nofollow">Eurydice – Leistungsbeurteilung Sekundarstufe I (Deutschland)</a>; '
       '<a href="https://eurydice.eacea.ec.europa.eu/de/eurypedia/germany/leistungsbeurteilung-der-allgemeinbildenden-sekundarstufe-ii" rel="nofollow">Eurydice – Leistungsbeurteilung Sekundarstufe II</a>; '
       '<a href="https://www.gesetze-bayern.de/Content/Document/BayLPO_I-12" rel="nofollow">Bayern – LPO I § 12 Notenskala und Notenbildung</a> (Beispiel); '
       '<a href="https://www.uni-trier.de/fileadmin/fb1/PAD/Pruefungsangelegenheiten/Ordnungen/Allgemeine_Pruefungsordnung_-_Bachelor.pdf" rel="nofollow">Universität Trier – Allgemeine Prüfungsordnung Bachelor, § 16</a> (Beispiel). '
       'Alle Beispiele sind mit der Formel dieses Rechners berechnet. Maßgeblich sind Ihr Zeugnis und die Ordnung Ihrer Schule oder Hochschule.</p>')

ART = BOX + f'''<h2 id="so">So rechnen Sie den Notendurchschnitt</h2>
<p>Nehmen wir das Zeugnis aus den Startwerten oben: Deutsch 2, Mathe 3, Englisch 2, Biologie 1, Geschichte 2, Sport 1. Zusammen sind das 11. Es sind sechs Fächer. 11 geteilt durch 6 ergibt {de(aA, 4)}, also <b>{de(aA)}</b>.</p>
<p>Das ist schon die ganze Rechnung, solange jedes Fach gleich zählt. Fachleute sagen dazu „arithmetisches Mittel“. Gemeint ist der ganz normale Durchschnitt.</p>
<p>Zählen manche Fächer stärker, kommt ein <b>Gewicht</b> dazu. Das Gewicht sagt, wie oft eine Note zählt. Gewicht 2 heißt: Die Note zählt doppelt. Dann gilt:</p>
<p><b>Durchschnitt = Summe aus (Note × Gewicht) ÷ Summe der Gewichte</b></p>
<p>Leere Gewichtsfelder zählt der Rechner als 1. Fächer ohne Note lässt er weg. Bei Noten gilt immer: Die kleinere Zahl ist die bessere.</p>

<h2 id="skala">Die Notenskala von 1 bis 6</h2>
<p>Die sechs Noten sind in allen Ländern gleich, die Kultusministerkonferenz (KMK, das gemeinsame Gremium der Schulministerien) hat sie vereinbart. Was hinter jeder Note steht, formulieren die Länder ähnlich. Die Sätze unten folgen der Erklärung des Schulministeriums NRW:</p>
{note_tab}
<p>In der Oberstufe gibt es statt Noten <b>Notenpunkte</b> von 15 bis 0. Eine 1 entspricht 15, 14 oder 13 Punkten, eine 2 entspricht 12, 11 oder 10 Punkten, und so weiter bis 0 Punkte für eine 6. Punkte rechnen Sie mit dem <a href="/de/notenpunkte-umrechnen.html">Notenpunkte-Rechner</a> um. Die Abiturnote aus Block I und II hat ihre eigene Formel; dafür gibt es den <a href="/de/abiturnote-rechner.html">Abiturnote-Rechner</a> und den <a href="/de/abitur-block-1-rechner.html">Block-I-Rechner</a>.</p>

<h2 id="beispiele">Rechenbeispiele</h2>
<p>Alle Zahlen kommen aus der Formel dieses Rechners. „Abgeschnitten“ heißt: Die Stellen nach der ersten Nachkommastelle fallen einfach weg, ohne Aufrunden.</p>
<div id="ex-table">{table(['Noten', 'Gewichte', 'Rechnung', 'Schnitt', 'Abgeschnitten', 'Bereich'], ex_rows)}</div>
<p>Zeile zwei ist lehrreich. Die Noten sind dieselben wie in Zeile eins. Weil aber die drei Hauptfächer doppelt zählen und dort die schwächeren Noten stehen, wird der Schnitt schlechter: <b>{de(aB)}</b> statt {de(aA)}. Gewichte helfen also nur, wenn Sie in den schweren Fächern gut sind.</p>
<p>Zeile drei zeigt ein Zeugnis mit einer 5. Der Schnitt von {de(aC)} liegt im Bereich „befriedigend“. Das heißt aber nicht, dass die 5 egal ist. Für die Versetzung zählt jedes Fach einzeln. Laut Eurydice-Übersicht zur Sekundarstufe I kann ein „mangelhaft“ meist durch ein „befriedigend“ oder besser in einem anderen Fach ausgeglichen werden. Die genauen Regeln stehen in der Verordnung Ihres Landes.</p>
<p>Zeile fünf ist der Fall, bei dem die Rechenregel den Unterschied macht. Der Schnitt ist {de(aG, 4)}. Schneidet die Ordnung nach zwei Stellen ab, steht da {de(trunc(aG, 2))} – das ist knapp „gut“. Schneidet sie nach einer Stelle ab, steht da {de(trunc(aG, 1), 1)} – und das wäre „sehr gut“. Dieselben Noten, zwei verschiedene Bereiche.</p>

<h2 id="runden">Gerundet oder abgeschnitten?</h2>
<p>Das ist die Frage, über die am meisten gestritten wird. Die ehrliche Antwort: Es hängt von der Ordnung ab, die für Ihr Zeugnis gilt. Drei echte Beispiele:</p>
<ul><li>Die Prüfungsordnung für den Bachelor an der <b>Uni Trier</b> rechnet die Modulnote auf eine Stelle. Alle weiteren Stellen werden „ohne Rundung gestrichen“. Aus 1,87 wird 1,8.</li>
<li>Die bayerische <b>LPO I</b> (Lehramtsprüfung) rechnet auf zwei Stellen. Die dritte Stelle bleibt unberücksichtigt. Aus 1,876 wird 1,87.</li>
<li>Bei der <b>Abiturnote</b> wird nach der ersten Stelle abgeschnitten. Das erklärt der Abiturnote-Rechner im Detail.</li></ul>
<p>Für ein normales Halbjahres- oder Jahreszeugnis gibt es diese Rechnung oft gar nicht. Dort steht pro Fach eine ganze Note, und einen offiziellen Gesamtschnitt rechnet die Schule nur aus, wenn er für etwas gebraucht wird, etwa für einen Abschluss. Der Rechner zeigt Ihnen deshalb alle drei Werte: auf zwei Stellen gerundet, auf zwei Stellen abgeschnitten und auf eine Stelle abgeschnitten.</p>

<h2 id="bereiche">Welcher Schnitt ist welche Note?</h2>
<p>Viele Ordnungen ordnen einen Durchschnitt einem Bereich zu. Die bayerische LPO I macht das so:</p>
{band_tab}
<p>Wichtig ist der Rand: Eine 1,50 ist noch „sehr gut“, eine 2,50 noch „gut“. Der Rechner benutzt genau diese Grenzen für die Angabe „Bereich“. Früher hat er einfach gerundet und eine 2,50 als „befriedigend“ angezeigt; das ist korrigiert.</p>

<h2 id="zeugnisnote">Warum Ihre Zeugnisnote vom Schnitt abweichen kann</h2>
<p>Viele Schüler rechnen ihre Klassenarbeiten zusammen und sind dann überrascht. Eine Zeugnisnote ist kein reiner Rechenwert. In NRW etwa fließen zwei Bereiche ein: die schriftlichen Arbeiten und die „sonstigen Leistungen im Unterricht“, also Mitarbeit, Referate, Hausaufgaben, Tests. Beide müssen angemessen berücksichtigt werden. Wie stark jeder Teil zählt, steht nicht als feste Zahl im Gesetz. Viele Fachkonferenzen legen das für ihre Schule fest.</p>
<p>Unser Rat: Fragen Sie am Anfang des Halbjahres, wie die Fachlehrkraft gewichtet. Mit dieser Auskunft können Sie die Note im Rechner gut nachbauen – Klassenarbeiten mit dem einen Gewicht, mündliche Note mit dem anderen.</p>

<h2 id="ziel">Welche Note brauche ich für meinen Wunschschnitt?</h2>
<p>Ein Beispiel zuerst. Sie haben die sechs Noten aus den Startwerten, Summe 11, und wollen am Ende auf 1,8 kommen. Mit einem siebten Fach müssen alle sieben Noten zusammen höchstens 1,8 × 7 = 12,6 ergeben. Sie haben schon 11. Also darf das siebte Fach höchstens <b>1,6</b> sein. Praktisch brauchen Sie dort eine 1.</p>
<p>Als Formel: nötige Note = Wunschschnitt × (Summe der Gewichte + 1) − bisherige Summe. Wollten Sie mit denselben sechs Noten auf 1,5 kommen, wäre die nötige Note 1,5 × 7 − 11 = −0,5. Das geht nicht, denn besser als 1 gibt es nicht. Der Rechner schreibt dann „nicht mehr erreichbar“. Ist das Ergebnis 6 oder mehr, ist Ihr Ziel schon sicher, egal was kommt.</p>
<p>Der Rechner rechnet hier vorsichtig. Er rundet die nötige Note nach unten auf eine Stelle ab, also zu Ihren Ungunsten. Und er prüft, ob der Schnitt wirklich höchstens Ihr Ziel ist. Wird in Ihrer Ordnung nach einer Stelle abgeschnitten, reicht unter Umständen schon etwas weniger.</p>

<h2 id="studium">Notendurchschnitt im Studium (ECTS)</h2>
<p>An Hochschulen geht die Skala nur von 1,0 bis 5,0. Zwischen den ganzen Noten gibt es Schritte von 0,3. Die genauen Werte stehen in der Prüfungsordnung Ihres Studiengangs. Als Beispiel die Allgemeine Prüfungsordnung für den Bachelor der Universität Trier:</p>
{uni_tab}
<p><b>ECTS</b> (auch Leistungspunkte oder LP) messen, wie viel Arbeit in einem Modul steckt. Ein großes Modul mit 10 ECTS zählt im Schnitt doppelt so stark wie eins mit 5 ECTS. In Trier zählt die Bachelorarbeit mit 12 LP in die Gesamtnote. So sieht eine Rechnung aus:</p>
{table(['Modul', 'Note', 'ECTS', 'Note × ECTS'], ects_rows)}
<p>{de(sE, 1)} geteilt durch {wE} ergibt {de(aE, 4)}. Abgeschnitten nach der ersten Stelle steht im Zeugnis eine <b>{de(trunc(aE, 1), 1)}</b>. Ohne Gewichtung wären es {de(uE)} gewesen. Der Unterschied kommt vom schweren Mathe-Modul mit 2,3. Tragen Sie im Rechner die Modulnote als Note und die ECTS als Gewicht ein, dann bekommen Sie dieselben Zahlen.</p>
<p>Manche Studiengänge lassen schlechte Module aus der Gesamtnote heraus oder zählen das erste Jahr gar nicht. In Trier darf die Fachprüfungsordnung zum Beispiel benotete Module bis zu 30 LP herausnehmen. Lesen Sie also den Paragrafen zur Gesamtnote in Ihrer eigenen Ordnung, bevor Sie sich auf eine Zahl verlassen.</p>

<h2 id="fehler">Häufige Fehler beim Nachrechnen</h2>
<p>Der häufigste Fehler ist ein vergessenes Fach. Wer nur die Hauptfächer einträgt, bekommt einen anderen Schnitt als die Schule. Zweitens: Notenpunkte und Noten gemischt. Eine 12 ist keine Note, sondern 12 Punkte, also eine 2. Drittens: Bei Gewichten mit 0 fällt das Fach komplett heraus. Das ist richtig, wenn das Fach nicht zählen soll, aber ärgerlich, wenn man sich vertippt hat. Und viertens wird oft aufgerundet, wo abgeschnitten wird. Eine 1,87 ist nach den meisten Hochschulordnungen eine 1,8, keine 1,9.</p>
<h2 id="faq" style="margin-top:22px">Häufige Fragen zum Notendurchschnitt</h2>''' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + SRC

TITLE = 'Notendurchschnitt berechnen 2026 – Schule & Studium, gewichtet'
DESC = ('Notendurchschnitt für Zeugnis (Noten 1–6) und Studium (1,0–5,0, ECTS) berechnen: gerundet oder abgeschnitten, '
        'Bereiche und die Note für Ihren Wunschschnitt.')

if __name__ == '__main__':
    print(len(TITLE), len(DESC))
    out = build(P, TITLE, DESC, ART, FAQ, calc=calc)
    add_top(out, [('Von', 'Hong Life Calculators'), ('Geprüft', CHK), ('Quellen', 'Schulministerium NRW, Eurydice, LPO I Bayern, PO Uni Trier')],
            [('form', 'Rechner'), ('so', 'So wird gerechnet'), ('skala', 'Notenskala 1–6'), ('beispiele', 'Rechenbeispiele'),
             ('runden', 'Runden oder abschneiden'), ('bereiche', 'Schnitt und Notenbereich'), ('zeugnisnote', 'Zeugnisnote vs. Schnitt'),
             ('ziel', 'Wunschschnitt'), ('studium', 'Studium mit ECTS'), ('fehler', 'Häufige Fehler'), ('faq', 'Häufige Fragen')],
            'Auf dieser Seite', views=('#ex-table', 'de'))
    print(out)
