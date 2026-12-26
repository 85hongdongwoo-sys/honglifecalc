"""/de/ueberstunden-rechner.html (2026-12-16) — deutsch, Überstunden-Rechner.

Rechner (Input-IDs l, u, z, n, s bleiben):
- Neu: Zuschlagssätze für Nacht (nz, Standard 25 %), Sonntag (sz, 50 %) und Feiertag (f/fz, 125 %) sind änderbar.
  Vorher wurden immer genau 25 % / 50 % gerechnet und als "steuerfrei" ausgewiesen, auch wenn der Vertrag weniger zahlt
  oder der Stundenlohn über 50 € liegt (dann ist nach § 3b Abs. 2 EStG nur der Zuschlag auf 50 € steuerfrei).
- Neu: steuerfreier Teil (Grundlohn bis 50 €/h, Sätze höchstens 25/50/125/150 %) und beitragsfreier Teil in der
  Sozialversicherung (Grundlohn bis 25 €/h, § 1 SvEV) werden getrennt gezeigt.
- Feiertagszuschlag über 125 % wird höchstens mit 150 % als steuerfrei gerechnet (24.12. ab 14 Uhr, 25./26.12., 1. Mai).

Offizielle Quellen, geprüft 16.12.2026:
- § 3b EStG, Text beim Landesamt für Besoldung und Versorgung BW: Nacht 20–6 Uhr 25 %; 0–4 Uhr 40 %, wenn die Arbeit vor 0 Uhr
  begonnen wurde; Sonntag 50 %; Feiertage und 31.12. ab 14 Uhr 125 %; 24.12. ab 14 Uhr, 25./26.12., 1.5. 150 %;
  Sonntags-/Feiertagsarbeit umfasst bei Nachtarbeit, die vor 0 Uhr begann, auch 0–4 Uhr des Folgetags.
  https://lbv.landbw.de/documents/20181/42056/3b_Einkommensteuergesetz_EStG.pdf/b811ce7c-89be-4c7b-835e-a33e4a5a0996
- DRV summa summarum, Steuerfreie SFN-Zuschläge: Grundlohn höchstens 50 €/h (§ 3b Abs. 2 EStG); beitragsfrei nur aus Grundlohn
  bis 25 €/h (§ 1 Abs. 1 Satz 1 Nr. 1 SvEV).
  https://www.deutsche-rentenversicherung.de/DRV/DE/Experten/Arbeitgeber-und-Steuerberater/summa-summarum/Lexikon/S/steuerfreie_sfn_zuschlaege.html
- Bundestag Drucksache 21/3703 (19.01.2026, Antwort der Bundesregierung): § 3 ArbZG 8 Std. werktäglich, bis 10 Std. bei
  Durchschnitt 8 Std. in sechs Kalendermonaten; Koalitionsvertrag: Wochen- statt Tageshöchstarbeitszeit geplant.
  https://dserver.bundestag.de/btd/21/037/2103703.pdf
- Bundesregierung: Mindestlohn 13,90 € seit 1.1.2026. https://www.bundesregierung.de/breg-de/aktuelles/mindestlohn-steigt-2391010
- IHK Hannover (Stand 01.12.2026): 14,60 € ab 1.1.2027, Fünfte Mindestlohnanpassungsverordnung.
  https://www.ihk.de/hannover/hauptnavigation/recht/aktuell3/mindestlohn-steigt-zum-1-januar-2027-auf-14-60-euro-7253232
- DRV, 09.12.2026: Minijob-Grenze 603 € (2026) → 633 € (2027), Basis 10 Wochenstunden zum Mindestlohn.
  https://www.deutsche-rentenversicherung.de/DRV/DE/Ueber-uns-und-Presse/Presse/Meldungen/2026/261209_minijob_grenze_erhoeht
- BARMER (11.03.2026): steuerfreie Überstundenzuschläge sind nur geplant (Entwurf Arbeitsmarktstärkungsgesetz, Sept. 2025),
  bis 25 % des Grundlohns, sozialversicherungspflichtig bleibend.
  https://www.barmer.de/firmenkunden/sozialversicherung/aenderungen-2027/ueberstundenzuschlaege-steuerfrei-1474058
Nicht verwendet (heute nicht bestätigt): ob die geplante Steuerfreiheit für Überstundenzuschläge inzwischen beschlossen ist;
Stand der ArbZG-Reform; Verjährungs-/Ausschlussfristen; Netto-Anteil der Überstunden (hängt vom Einzelfall ab).
"""
import sys; sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/de/ueberstunden-rechner.html'
CHK = '16. Dezember 2026'

form = ('<form class="card" id="form" onsubmit="return false"><h2>Ihre Angaben</h2>'
        '<label class="f"><span>Stundenlohn (brutto, €)</span><input id="l" inputmode="decimal" value="20"></label>'
        '<label class="f"><span>Überstunden</span><input id="u" inputmode="decimal" value="10"></label>'
        '<label class="f"><span>Überstundenzuschlag laut Vertrag (%)</span><input id="z" inputmode="decimal" value="25"></label>'
        '<label class="f"><span>Nachtstunden (20–6 Uhr)</span><input id="n" inputmode="decimal" value="0"></label>'
        '<label class="f"><span>Nachtzuschlag laut Vertrag (%)</span><input id="nz" inputmode="decimal" value="25"></label>'
        '<label class="f"><span>Sonntagsstunden</span><input id="s" inputmode="decimal" value="0"></label>'
        '<label class="f"><span>Sonntagszuschlag laut Vertrag (%)</span><input id="sz" inputmode="decimal" value="50"></label>'
        '<label class="f"><span>Feiertagsstunden</span><input id="f" inputmode="decimal" value="0"></label>'
        '<label class="f"><span>Feiertagszuschlag laut Vertrag (%)</span><input id="fz" inputmode="decimal" value="125"></label></form>')

calc = r'''function calc(){const l=num('l'),uh=num('u'),z=num('z'),nh=num('n'),sh=num('s'),fh=num('f'),nz=num('nz'),sz=num('sz'),fz=num('fz');
 if(!l)return big('Zusätzliche Vergütung','—','Bitte Stundenlohn eingeben');
 const ub=l*uh,uz=ub*z/100,n=l*nh*nz/100,s=l*sh*sz/100,f=l*fh*fz/100,g50=Math.min(l,50),g25=Math.min(l,25);
 const fr=(h,p,max,g)=>h*g*Math.min(p,max)/100;
 const st=fr(nh,nz,25,g50)+fr(sh,sz,50,g50)+fr(fh,fz,150,g50),sv=fr(nh,nz,25,g25)+fr(sh,sz,50,g25)+fr(fh,fz,150,g25),tot=ub+uz+n+s+f;
 const r=uh?[['Überstunden ('+uh.toLocaleString('de-DE')+' × '+eur2(l)+')',eur2(ub)],['Überstundenzuschlag '+z.toLocaleString('de-DE')+' % (steuerpflichtig)',eur2(uz)]]:[];
 if(nh)r.push(['Nachtzuschlag '+nz.toLocaleString('de-DE')+' %',eur2(n)]);if(sh)r.push(['Sonntagszuschlag '+sz.toLocaleString('de-DE')+' %',eur2(s)]);if(fh)r.push(['Feiertagszuschlag '+fz.toLocaleString('de-DE')+' %',eur2(f)]);
 if(nh||sh||fh){r.push(['davon steuerfrei nach § 3b EStG',eur2(st),'pos']);r.push(['davon auch beitragsfrei (SV)',eur2(sv),'pos'])}
 return big('Zusätzliche Vergütung (brutto)',eur2(tot),fh&&fz>125?'Über 125 % nur am 24.12. ab 14 Uhr, 25./26.12. und 1. Mai steuerfrei':'Nacht-, Sonn- und Feiertagszuschläge nur als Zuschlag gerechnet')+kv(r)}'''


def e(x, d=2):
    return f'{x:,.{d}f}'.replace(',', 'X').replace('.', ',').replace('X', '.') + ' €'


def n(x, d=2):
    return f'{x:,.{d}f}'.replace(',', 'X').replace('.', ',').replace('X', '.')


def calc_py(l, u, z, nh=0, nz=25, sh=0, sz=50, fh=0, fz=125):
    ub = l * u; uz = ub * z / 100; nn = l * nh * nz / 100; s = l * sh * sz / 100; f = l * fh * fz / 100
    g50, g25 = min(l, 50), min(l, 25)
    fr = lambda h, p, mx, g: h * g * min(p, mx) / 100
    st = fr(nh, nz, 25, g50) + fr(sh, sz, 50, g50) + fr(fh, fz, 150, g50)
    sv = fr(nh, nz, 25, g25) + fr(sh, sz, 50, g25) + fr(fh, fz, 150, g25)
    return dict(tot=ub + uz + nn + s + f, ub=ub, uz=uz, n=nn, s=s, f=f, st=st, sv=sv)


A = calc_py(20, 10, 25)
B = calc_py(15, 8, 0)
C = calc_py(25, 12, 30, nh=20)
D = calc_py(32, 6, 25, sh=8)
E = calc_py(60, 0, 0, fh=8)
F26 = calc_py(13.90, 10, 25)
F27 = calc_py(14.60, 10, 25)
for k, v in dict(A=A, B=B, C=C, D=D, E=E, F26=F26, F27=F27).items():
    print(k, {a: round(b, 2) for a, b in v.items()})

stdl = 3500 / (40 * 13 / 3)
stdl2 = 2800 / (30 * 13 / 3)
mini26 = 603 / 13.90
mini27 = 633 / 14.60
print(stdl, stdl2, mini26, mini27)

ex_rows = [
    ['Startwerte: 10 Überstunden', n(20), '25 %', '–', e(A['tot']), e(0)],
    ['8 Überstunden ohne Zuschlag', n(15), '0 %', '–', e(B['tot']), e(0)],
    ['Schichtdienst: 12 Überstunden + 20 Nachtstunden', n(25), '30 %', 'Nacht 25 %', e(C['tot']), e(C['st'])],
    ['6 Überstunden + 8 Sonntagsstunden', n(32), '25 %', 'Sonntag 50 %', e(D['tot']), e(D['st'])],
    ['8 Stunden am Feiertag (hoher Stundenlohn)', n(60), '–', 'Feiertag 125 %', e(E['tot']), e(E['st'])],
    ['10 Überstunden zum Mindestlohn 2026', n(13.90), '25 %', '–', e(F26['tot']), e(0)],
]

sfn = table(['Wann gearbeitet', 'Steuerfrei bis', 'Pro Stunde bei 20 € Grundlohn', 'Pro Stunde bei 50 € (Obergrenze)'], [
    ['Nacht, 20 bis 6 Uhr', '25 %', e(20 * .25), e(50 * .25)],
    ['0 bis 4 Uhr, wenn die Schicht vor Mitternacht begann', '40 %', e(20 * .40), e(50 * .40)],
    ['Sonntag, 0 bis 24 Uhr', '50 %', e(20 * .50), e(50 * .50)],
    ['Gesetzlicher Feiertag, Silvester ab 14 Uhr', '125 %', e(20 * 1.25), e(50 * 1.25)],
    ['Heiligabend ab 14 Uhr, 25. und 26. Dezember, 1. Mai', '150 %', e(20 * 1.5), e(50 * 1.5)],
])

BOX = ('<p class="hl-ans" style="background:#F3F8FF;border:1px solid #D6E6FD;border-radius:12px;padding:12px 14px;margin:0 0 14px;line-height:1.6">'
       f'Überstundenvergütung = Überstunden × Stundenlohn × (1 + Zuschlag). 10 Überstunden bei 20 € mit 25 % Zuschlag ergeben <b>{e(A["tot"])}</b> brutto. '
       'Einen gesetzlichen Überstundenzuschlag gibt es in Deutschland nicht, er steht im Arbeits- oder Tarifvertrag, und er ist 2026 steuerpflichtig. '
       'Steuerfrei sind nach § 3b EStG nur Zuschläge für Nacht- (25 %), Sonntags- (50 %) und Feiertagsarbeit (125 %, an Weihnachten und am 1. Mai 150 %), berechnet aus höchstens 50 € Stundenlohn.</p>')

FAQ = [
    ('Wie berechne ich meine Überstunden?',
     f'Stundenlohn mal Anzahl der Überstunden, dazu der Zuschlag aus dem Vertrag. Bei 20 € und 10 Stunden sind das 200 €, mit 25 % Zuschlag kommen 50 € dazu, zusammen {e(A["tot"])} brutto.'),
    ('Wie viel Prozent Zuschlag gibt es für Überstunden?',
     'Gesetzlich keinen. Ob und wie viel es gibt, regeln Arbeitsvertrag, Tarifvertrag oder Betriebsvereinbarung. In vielen Tarifverträgen sind 25 % üblich, manche zahlen mehr, viele Arbeitsverträge gar nichts extra.'),
    ('Sind Überstundenzuschläge steuerfrei?',
     'Nach dem geltenden Recht nicht. Steuerfrei sind nur Zuschläge für Nacht-, Sonntags- und Feiertagsarbeit nach § 3b EStG. Die Bundesregierung hat eine Steuerbefreiung für Überstundenzuschläge geplant; ob und ab wann sie gilt, konnten wir bei der Prüfung am 16.12.2026 nicht bestätigen.'),
    ('Wie rechne ich meinen Stundenlohn aus dem Monatsgehalt aus?',
     f'Monatsgehalt geteilt durch Wochenstunden mal 13/3 (ein Monat hat im Schnitt 4,33 Wochen). 3.500 € bei 40 Stunden: 3.500 ÷ 173,33 = {e(stdl)} pro Stunde.'),
    ('Ab wie viel Stundenlohn ist der Nachtzuschlag nicht mehr ganz steuerfrei?',
     f'Ab 50 € Grundlohn. Darüber ist nur der Zuschlag auf 50 € steuerfrei. Bei 60 € und 125 % Feiertagszuschlag sind von {e(60 * 1.25)} je Stunde {e(50 * 1.25)} steuerfrei, der Rest wird versteuert.'),
    ('Muss ich auf steuerfreie Zuschläge Sozialversicherung zahlen?',
     'Teilweise. Beitragsfrei ist der Zuschlag nur, soweit er aus höchstens 25 € Stundenlohn berechnet wird. Wer 32 € verdient, zahlt auf den Teil des Sonntagszuschlags, der auf die 7 € darüber entfällt, Beiträge, obwohl er steuerfrei ist.'),
    ('Wie viele Stunden darf ich am Tag arbeiten?',
     'Nach § 3 Arbeitszeitgesetz acht Stunden pro Werktag. Bis zu zehn sind erlaubt, wenn im Schnitt von sechs Kalendermonaten acht Stunden nicht überschritten werden. Tarifverträge können Abweichungen erlauben.'),
    ('Gilt der Mindestlohn auch für Überstunden?',
     f'Ja, jede gearbeitete Stunde muss mindestens mit dem Mindestlohn bezahlt sein: 13,90 € im Jahr 2026 und 14,60 € ab 1. Januar 2027. 10 Überstunden mit 25 % Zuschlag sind damit {e(F26["tot"])} (2026) und {e(F27["tot"])} (2027).'),
    ('Was passiert bei Überstunden im Minijob?',
     f'Die Minijob-Grenze liegt 2026 bei 603 € und 2027 bei 633 € im Monat. Zum Mindestlohn sind das rund {n(mini26, 1)} bzw. {n(mini27, 1)} Stunden. Wer regelmäßig darüber kommt, ist kein Minijobber mehr; Überstunden sollten deshalb mit Freizeit ausgeglichen oder vorher besprochen werden.'),
    ('Freizeitausgleich oder Auszahlung – was ist besser?',
     'Das hängt vom Vertrag ab, oft entscheidet der Arbeitgeber. Finanziell bringt die Auszahlung Geld, das voll versteuert wird. Freizeitausgleich kostet keine Steuern und Beiträge. Wer ohnehin am Limit arbeitet, fährt mit freien Tagen meist besser.'),
]

SRC = (f'<p class="note">Quellen (geprüft am {CHK}): '
       '<a href="https://lbv.landbw.de/documents/20181/42056/3b_Einkommensteuergesetz_EStG.pdf/b811ce7c-89be-4c7b-835e-a33e4a5a0996" rel="nofollow">§ 3b EStG (Landesamt für Besoldung und Versorgung Baden-Württemberg)</a>; '
       '<a href="https://www.deutsche-rentenversicherung.de/DRV/DE/Experten/Arbeitgeber-und-Steuerberater/summa-summarum/Lexikon/S/steuerfreie_sfn_zuschlaege.html" rel="nofollow">Deutsche Rentenversicherung – Steuerfreie SFN-Zuschläge (50 €/25 €)</a>; '
       '<a href="https://dserver.bundestag.de/btd/21/037/2103703.pdf" rel="nofollow">Deutscher Bundestag, Drucksache 21/3703 (Arbeitszeitgesetz)</a>; '
       '<a href="https://www.bundesregierung.de/breg-de/aktuelles/mindestlohn-steigt-2391010" rel="nofollow">Bundesregierung – Mindestlohn 13,90 €</a>; '
       '<a href="https://www.ihk.de/hannover/hauptnavigation/recht/aktuell3/mindestlohn-steigt-zum-1-januar-2027-auf-14-60-euro-7253232" rel="nofollow">IHK Hannover – Mindestlohn 14,60 € ab 2027</a>; '
       '<a href="https://www.deutsche-rentenversicherung.de/DRV/DE/Ueber-uns-und-Presse/Presse/Meldungen/2026/261209_minijob_grenze_erhoeht" rel="nofollow">Deutsche Rentenversicherung – Minijob-Grenze 2027</a>; '
       '<a href="https://www.barmer.de/firmenkunden/sozialversicherung/aenderungen-2027/ueberstundenzuschlaege-steuerfrei-1474058" rel="nofollow">BARMER – geplante Steuerfreiheit von Überstundenzuschlägen</a>. '
       'Alle Beispiele sind mit der Formel dieses Rechners gerechnet. Keine Steuer- oder Rechtsberatung.</p>')

ART = BOX + f'''<h2 id="rechnen">So rechnet der Rechner</h2>
<p>Der Kern ist eine einzige Multiplikation. Überstunden mal Stundenlohn ergibt die Grundvergütung. Steht im Vertrag ein Überstundenzuschlag, kommt dieser Prozentsatz obendrauf.</p>
<p>Mit den Startwerten sieht das so aus: 10 Überstunden zu 20 € sind 200 €. Der Zuschlag von 25 % macht daraus 50 € mehr, zusammen also <b>{e(A["tot"])}</b> brutto. Das ist der Betrag, der auf der Lohnabrechnung zusätzlich auftauchen sollte, bevor Steuern und Beiträge abgehen.</p>
<p>Nacht-, Sonntags- und Feiertagsstunden behandelt der Rechner anders. Dort geht er davon aus, dass die Stunde selbst schon mit dem normalen Lohn bezahlt ist, und rechnet nur den Zuschlag aus. Und weil gerade diese Zuschläge steuerlich besonders sind, zeigt er zusätzlich, wie viel davon steuerfrei und wie viel auch in der Sozialversicherung beitragsfrei bleibt.</p>

<h2 id="stundenlohn">Erst den Stundenlohn kennen</h2>
<p>Wer ein festes Monatsgehalt bekommt, kennt seinen Stundenlohn oft gar nicht. Die übliche Umrechnung: Wochenstunden mal 13, geteilt durch 3. Das ergibt die durchschnittlichen Stunden pro Monat, weil ein Jahr 52 Wochen hat und 52 Wochen durch 12 Monate etwa 4,33 Wochen sind.</p>
{table(['Monatsgehalt', 'Wochenstunden', 'Stunden pro Monat', 'Stundenlohn'], [
    [e(2800, 0), '30', n(30 * 13 / 3, 2), e(stdl2)],
    [e(3500, 0), '40', n(40 * 13 / 3, 2), e(stdl)],
    [e(4200, 0), '38,5', n(38.5 * 13 / 3, 2), e(4200 / (38.5 * 13 / 3))],
    [e(5500, 0), '40', n(40 * 13 / 3, 2), e(5500 / (40 * 13 / 3))],
])}
<p>Manche Tarifverträge teilen stattdessen durch eine feste Stundenzahl. Steht in Ihrem Tarif- oder Arbeitsvertrag ein solcher Teiler, nehmen Sie den. Der Unterschied ist klein, summiert sich aber bei vielen Überstunden.</p>

<h2 id="beispiele">Beispiele aus dem Arbeitsalltag</h2>
<p>Alle Zahlen sind mit der Formel dieses Rechners gerechnet. Die Spalte „steuerfrei“ betrifft nur Nacht-, Sonntags- und Feiertagszuschläge; der reine Überstundenzuschlag ist voll steuerpflichtig.</p>
<div id="ex-table">{table(['Fall', 'Stundenlohn (€)', 'Überstundenzuschlag', 'Weitere Zuschläge', 'Zusätzlich brutto', 'davon steuerfrei'], ex_rows)}</div>
<p>Der Schichtdienst-Fall zeigt, wie sich das mischt. 12 Überstunden mit 30 % ergeben {e(C["ub"] + C["uz"])}, darauf fällt normal Lohnsteuer an. Die 20 Nachtstunden bringen {e(C["n"])} Nachtzuschlag, und weil 25 € unter beiden Grenzen liegt, bleibt dieser Betrag komplett steuer- und beitragsfrei.</p>
<p>Anders bei 32 € Stundenlohn und Sonntagsarbeit. Der Sonntagszuschlag von {e(D["s"])} ist zwar ganz steuerfrei, weil 32 € unter 50 € liegen. Beitragsfrei sind aber nur {e(D["sv"])}, denn die Sozialversicherung rechnet nur mit höchstens 25 € Grundlohn. Auf die Differenz von {e(D["s"] - D["sv"])} gehen also Beiträge ab.</p>
<p>Beim Feiertag mit 60 € Stundenlohn greift dann auch die Steuergrenze: Von {e(E["f"])} Zuschlag sind {e(E["st"])} steuerfrei, {e(E["f"] - E["st"])} werden versteuert, und beitragsfrei sind nur {e(E["sv"])}.</p>

<h2 id="anspruch">Muss der Chef Überstunden überhaupt bezahlen?</h2>
<p>Ein gesetzliches Recht auf einen Überstundenzuschlag gibt es in Deutschland nicht. Ob es Geld gibt, wie viel und ob stattdessen Freizeit gewährt wird, steht im Arbeitsvertrag, im Tarifvertrag oder in einer Betriebsvereinbarung. Deshalb fragt der Rechner nach dem Zuschlag „laut Vertrag“ und lässt auch 0 % zu.</p>
<p>Häufig steht im Vertrag ein Satz wie „Überstunden sind mit dem Gehalt abgegolten“. Ob so eine Klausel im Einzelfall wirksam ist, hängt unter anderem davon ab, wie klar sie formuliert ist und wie hoch das Gehalt ist. Das kann dieser Rechner nicht beurteilen; bei Streit helfen Betriebsrat, Gewerkschaft oder ein Fachanwalt für Arbeitsrecht.</p>
<p>Ein Punkt, den viele unterschätzen: Überstunden müssen angeordnet, gebilligt oder zumindest geduldet sein. Wer still länger bleibt, ohne dass es jemand weiß, hat es später schwer. Schreiben Sie Ihre Zeiten auf, mit Datum, Beginn, Ende und Pause. Eine eigene Liste ist besser als keine.</p>

<h2 id="sfn">Steuerfreie Zuschläge für Nacht, Sonntag und Feiertag</h2>
<p>Hier liegt der eigentliche Steuervorteil. § 3b des Einkommensteuergesetzes stellt Zuschläge für Arbeit zu ungünstigen Zeiten bis zu festen Prozentsätzen steuerfrei. Voraussetzung: Die Zuschläge werden zusätzlich zum Grundlohn gezahlt und für tatsächlich zu diesen Zeiten geleistete Arbeit.</p>
{sfn}
<p>Als Grundlohn zählt höchstens <b>50 €</b> pro Stunde. Wer mehr verdient, bekommt den Zuschlag zwar vom Arbeitgeber in voller Höhe, steuerfrei ist aber nur der Teil, der auf 50 € entfällt.</p>
<p>In der Sozialversicherung ist die Grenze niedriger: Beitragsfrei bleibt der Zuschlag nur, soweit er aus einem Grundlohn von bis zu <b>25 €</b> pro Stunde berechnet ist. Steuerfrei und beitragsfrei sind also zwei verschiedene Dinge, und genau deshalb zeigt der Rechner beide Werte getrennt.</p>
<p>Zwei Feinheiten aus dem Gesetz. Wer vor Mitternacht anfängt und bis nach Mitternacht arbeitet, darf für die Stunden von 0 bis 4 Uhr 40 % statt 25 % steuerfrei bekommen. Und beginnt so eine Nachtschicht an einem Sonntag oder Feiertag, gelten die Stunden bis 4 Uhr am Folgetag noch als Sonntags- bzw. Feiertagsarbeit. Zahlt der Arbeitgeber weniger als diese Höchstsätze, ist eben nur der gezahlte Zuschlag steuerfrei, mehr nicht. Tragen Sie im Rechner deshalb den Satz ein, der wirklich auf Ihrer Abrechnung steht.</p>

<h2 id="steuer">Und was bleibt netto?</h2>
<p>Überstunden und Überstundenzuschläge sind ganz normaler Arbeitslohn. Sie erhöhen das Monatsbrutto, und davon gehen Lohnsteuer, gegebenenfalls Solidaritätszuschlag und Kirchensteuer sowie die Beiträge zur Kranken-, Pflege-, Renten- und Arbeitslosenversicherung ab. Weil die Lohnsteuer progressiv ist, wird der zusätzliche Euro mit Ihrem persönlichen Grenzsteuersatz belastet, also meist stärker als das übrige Gehalt im Durchschnitt.</p>
<p>Wie viel genau übrig bleibt, hängt von Steuerklasse, Kindern, Kirchenzugehörigkeit und Krankenkasse ab. Rechnen Sie das Monatsbrutto mit und ohne Überstunden im <a href="/de/brutto-netto-rechner.html">Brutto-Netto-Rechner</a>; die Differenz der beiden Nettobeträge ist das, was Ihnen die Überstunden wirklich bringen.</p>
<p>Zur politischen Diskussion: Die Bundesregierung hat geplant, Überstundenzuschläge für Vollzeitkräfte steuerfrei zu stellen. Nach dem Entwurf vom September 2025 sollte das für Stunden über der tariflichen Wochenarbeitszeit gelten, bis 25 % des Grundlohns, und die Zuschläge sollten sozialversicherungspflichtig bleiben. Ob und ab wann das gilt, konnten wir am {CHK} nicht aus einer amtlichen Quelle bestätigen. Dieser Rechner behandelt Überstundenzuschläge deshalb weiter als steuerpflichtig.</p>

<h2 id="grenzen">Wie viel Mehrarbeit ist erlaubt?</h2>
<p>Das Arbeitszeitgesetz setzt die Grenze pro Werktag: acht Stunden. Verlängern auf bis zu zehn Stunden ist möglich, wenn im Durchschnitt von sechs Kalendermonaten acht Stunden pro Werktag nicht überschritten werden. Tarifverträge können in bestimmten Grenzen abweichen.</p>
<p>Im Koalitionsvertrag steht, dass es künftig eine wöchentliche statt einer täglichen Höchstarbeitszeit geben soll. Das hat die Bundesregierung im Januar 2026 im Bundestag bestätigt, die Ausgestaltung aber dem Gesetzgebungsverfahren überlassen. Bis eine Änderung tatsächlich in Kraft ist, gilt die Tagesgrenze.</p>
<p>Für die Bezahlung spielt das keine Rolle: Auch Stunden, die gegen das Arbeitszeitgesetz verstoßen, sind geleistete Arbeit. Aber wer dauerhaft zehn Stunden am Tag macht, sollte nicht nur auf das Geld schauen.</p>

<h2 id="mindestlohn">Mindestlohn und Minijob</h2>
<p>Jede gearbeitete Stunde muss mindestens mit dem gesetzlichen Mindestlohn vergütet sein: <b>13,90 €</b> im Jahr 2026 und 14,60 € ab dem 1. Januar 2027. 10 Überstunden mit 25 % Zuschlag sind zum Mindestlohn {e(F26["tot"])}, im nächsten Jahr {e(F27["tot"])}.</p>
<p>Wer pauschal ein Monatsgehalt bekommt, kann so prüfen, ob die Überstunden den Stundenlohn unter den Mindestlohn drücken: Gehalt geteilt durch alle tatsächlich gearbeiteten Stunden des Monats. Bei 2.400 € und 40 Wochenstunden plus 15 unbezahlten Überstunden im Monat kommt man auf 2.400 ÷ ({n(40 * 13 / 3, 2)} + 15) = {e(2400 / (40 * 13 / 3 + 15))} pro Stunde, also noch darüber. Bei 30 unbezahlten Überstunden wären es {e(2400 / (40 * 13 / 3 + 30))}.</p>
<p>Im Minijob ist Mehrarbeit heikel. Die Verdienstgrenze liegt 2026 bei 603 € und steigt 2027 auf 633 € im Monat; sie ist so berechnet, dass zehn Wochenstunden zum Mindestlohn hineinpassen. Zum Mindestlohn reichen 603 € für rund {n(mini26, 1)} Stunden im Monat, 633 € im Jahr 2027 für rund {n(mini27, 1)} Stunden. Wer regelmäßig mehr arbeitet, rutscht in die Versicherungspflicht. Sprechen Sie Überstunden im Minijob deshalb vorher ab und lassen Sie sie im Zweifel in Freizeit ausgleichen. Mehr dazu im <a href="/de/minijob-rechner.html">Minijob-Rechner</a>.</p>

<h2 id="tipps">Was in der Praxis hilft</h2>
<p>Vergleichen Sie einmal im Monat Ihre eigene Stundenliste mit der Abrechnung. Fehler passieren häufiger bei Zuschlägen als beim Grundlohn, etwa wenn eine Nachtschicht über Mitternacht in einen Feiertag läuft oder wenn Feiertage, die nur in Ihrem Bundesland gelten, nicht erfasst sind.</p>
<p>Klären Sie, ob Ihr Betrieb ein Arbeitszeitkonto führt. Dann werden Überstunden oft nicht ausgezahlt, sondern gutgeschrieben und später abgebummelt. Das ist kein Nachteil, wenn die Regeln klar sind: Wie viele Plusstunden sind erlaubt, wann verfallen sie, was passiert bei Kündigung?</p>
<p>Und ganz praktisch: Wenn Sie zwischen Auszahlung und Freizeit wählen dürfen, rechnen Sie beides. Ein freier Tag ist netto voll wert. Ausgezahlte Überstunden schrumpfen durch Steuern und Beiträge spürbar. Wer gerade für etwas Bestimmtes spart, nimmt das Geld; wer müde ist, die Freizeit.</p>
<h2 id="faq" style="margin-top:22px">Häufige Fragen</h2>''' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + SRC

TITLE = 'Überstunden-Rechner 2026 – Vergütung, Zuschläge & was steuerfrei ist'
DESC = ('Überstunden mit Zuschlag berechnen und sehen, welche Nacht-, Sonntags- und Feiertagszuschläge 2026 nach § 3b EStG steuerfrei sind – mit Beispielen.')

if __name__ == '__main__':
    print(len(TITLE), len(DESC))
    out = build(P, TITLE, DESC, ART, FAQ, form=form, calc=calc)
    add_top(out, [('Erstellt von', 'Hong Life Calculators'), ('Geprüft am', CHK), ('Quellen', 'EStG, Deutsche Rentenversicherung, Bundestag')],
            [('form', 'Rechner'), ('rechnen', 'So rechnet der Rechner'), ('stundenlohn', 'Stundenlohn ermitteln'), ('beispiele', 'Beispiele'),
             ('anspruch', 'Anspruch auf Bezahlung'), ('sfn', 'Steuerfreie Zuschläge'), ('steuer', 'Was netto bleibt'),
             ('grenzen', 'Höchstarbeitszeit'), ('mindestlohn', 'Mindestlohn und Minijob'), ('tipps', 'Praxistipps'), ('faq', 'Häufige Fragen')],
            'Auf dieser Seite', views=('#ex-table', 'de'))
    print(out)
