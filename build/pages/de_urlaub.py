"""/de/urlaubsanspruch-rechner.html — enriched 2026-12-07.
Calc rewritten (input ids t, v, m kept; new selects f, a, sb):
- old calc rounded every result up to the next half day (Math.ceil(x*2)/2) — § 5 Abs. 2 BUrlG rounds only
  fractions of at least half a day, and up to a full day; smaller fractions stay;
- old calc always gave 1/12 per month, also where the law gives the full statutory claim (Eintritt in the
  1st half year once the Wartezeit is met, Austritt in the 2nd half year after the Wartezeit, § 4/§ 5 BUrlG);
- added JArbSchG § 19 (25/27/30 Werktage) and SGB IX § 208 (Zusatzurlaub 5 Arbeitstage, scaled by days/week).
Legal texts checked 7 Dec 2026 on gesetze-im-internet.de, BAG press releases on bundesarbeitsgericht.de."""
import sys, json; sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/de/urlaubsanspruch-rechner.html'
CHK = '7. Dezember 2026'

form = '''<form class="card" id="form" onsubmit="return false"><h2>Ihre Angaben</h2><label class="f"><span>Arbeitstage pro Woche</span><input id="t" inputmode="decimal" value="5"></label><label class="f"><span>Urlaub laut Vertrag (Tage bei 5-Tage-Woche)</span><input id="v" inputmode="decimal" value="30"><small>Steht nichts im Vertrag, tragen Sie 20 ein (gesetzliches Minimum).</small></label><label class="f"><span>Beschäftigung in diesem Jahr</span><select id="f"><option value="j" selected>Ganzes Kalenderjahr</option><option value="v">Ein- oder Austritt mit vollem Anspruch</option><option value="t">Ein- oder Austritt mit Teilurlaub</option></select><small>Voller Anspruch: Eintritt im 1. Halbjahr, oder Austritt ab 1. Juli nach mehr als 6 Monaten im Betrieb. Teilurlaub: Eintritt im 2. Halbjahr, Austritt bis 30. Juni oder Austritt vor Ablauf von 6 Monaten.</small></label><label class="f"><span>Volle Monate im Arbeitsverhältnis in diesem Jahr</span><input id="m" inputmode="decimal" value="12"><small>Nur bei Ein- oder Austritt wichtig.</small></label><div class="two"><label class="f"><span>Alter am 1. Januar</span><select id="a"><option value="24" selected>18 oder älter</option><option value="25">17 Jahre</option><option value="27">16 Jahre</option><option value="30">unter 16</option></select></label><label class="f"><span>Schwerbehinderung (GdB 50+)</span><select id="sb"><option value="0" selected>nein</option><option value="1">ja</option></select></label></div></form>'''

calc = '''function calc(){const t=Math.min(6,num('t')),vv=num('v'),m=Math.max(0,Math.min(12,Math.floor(num('m')))),f=$('f').value,W=+$('a').value,sb=$('sb').value==='1';
 if(t<=0)return big('Urlaubsanspruch','—','Bitte Arbeitstage pro Woche eingeben');
 const F=x=>x.toLocaleString('de-DE',{maximumFractionDigits:2}),R=x=>{x=Math.round(x*1e6)/1e6;const fl=Math.floor(x);return x-fl>=0.5?fl+1:x};
 const g=W*t/6,vj=Math.max(g,vv*t/5),zs=sb?t:0;let a,rule;
 if(f==='j'){a=vj+zs;rule='Ganzes Jahr: voller Jahresurlaub'}
 else if(f==='v'){a=Math.max(g,R(vj*m/12))+zs;rule='Wartezeit erfüllt: voller gesetzlicher Urlaub ('+F(g)+' Tage); Vertragsurlaub anteilig '+m+'/12, wenn höher'}
 else{a=R(vj*m/12)+R(zs*m/12);rule='Teilurlaub nach § 5 BUrlG: '+m+'/12, ab einem halben Tag aufgerundet'}
 const rows=[['Gesetzlicher Mindesturlaub (ganzes Jahr)',F(g)+' Tage'],['Ihr Jahresurlaub (ganzes Jahr)',F(vj)+' Tage']];
 if(sb)rows.push(['Zusatzurlaub Schwerbehinderung (ganzes Jahr)',F(zs)+' Tage']);rows.push(['Regel',rule]);
 return big('Ihr Urlaubsanspruch',F(a)+' Tage','bei '+F(t)+' Arbeitstagen pro Woche')+kv(rows)+(f==='t'&&sb?'<p class="note">Den Zusatzurlaub rechnet der Rechner im Teiljahr wie den Grundurlaub mit '+m+'/12.</p>':'')}

'''


def R(x):
    x = round(x * 1e6) / 1e6
    fl = int(x // 1)
    return fl + 1 if x - fl >= 0.5 else x


def urlaub(t, v, f='j', m=12, W=24, sb=False):
    t = min(6, t); g = W * t / 6; vj = max(g, v * t / 5); zs = t if sb else 0
    if f == 'j': return vj + zs
    if f == 'v': return max(g, R(vj * m / 12)) + zs
    return R(vj * m / 12) + R(zs * m / 12)


def de(x):
    s = f'{round(x, 2):.2f}'.rstrip('0').rstrip('.')
    return s.replace('.', ',')


EX = [  # label, t, v, f, m, W, sb
    ('Vollzeit, ganzes Jahr', 5, 30, 'j', 12, 24, False),
    ('Nur gesetzlicher Urlaub', 5, 20, 'j', 12, 24, False),
    ('6-Tage-Woche (z. B. Einzelhandel)', 6, 20, 'j', 12, 24, False),
    ('Teilzeit an 4 Tagen', 4, 28, 'j', 12, 24, False),
    ('Teilzeit an 3 Tagen', 3, 30, 'j', 12, 24, False),
    ('Minijob an 2 Tagen, kein Vertragsurlaub', 2, 20, 'j', 12, 24, False),
    ('Eintritt 1. August (Teilurlaub)', 5, 30, 't', 5, 24, False),
    ('Eintritt 1. April, Vertrag 30 Tage', 5, 30, 'v', 9, 24, False),
    ('Eintritt 1. April, Vertrag 24 Tage', 5, 24, 'v', 9, 24, False),
    ('Austritt 31. März', 5, 30, 't', 3, 24, False),
    ('Austritt 30. September nach 3 Jahren', 5, 30, 'v', 9, 24, False),
    ('Austritt 31. Mai, gesetzlicher Urlaub', 5, 20, 't', 5, 24, False),
    ('Azubi, am 1. Januar 16 Jahre', 5, 0, 'j', 12, 27, False),
    ('Schwerbehindert, Vollzeit', 5, 30, 'j', 12, 24, True),
    ('Schwerbehindert, 3-Tage-Woche', 3, 30, 'j', 12, 24, True),
]
rows = []
for lab, t, v, f, m, W, sb in EX:
    a = urlaub(t, v, f, m, W, sb)
    rows.append([lab, str(t), (f'{v} Tage' if v else '–'), {'j': '12 (ganzes Jahr)'}.get(f, str(m)), de(a)])
EXT = table(['Situation', 'Tage pro Woche', 'Vertragsurlaub (5-Tage-Woche)', 'Volle Monate', 'Urlaubsanspruch (Arbeitstage)'], rows)
print(rows)

MIN = table(['Arbeitstage pro Woche', 'Gesetzlicher Mindesturlaub', 'Das sind'],
            [[str(t), de(24 * t / 6) + ' Tage', '4 Wochen'] for t in (1, 2, 3, 4, 5, 6)])

FIG = table(['Regel', 'Wert', 'Fundstelle'], [
    ['Mindesturlaub', '24 Werktage im Jahr (Werktage = alle Tage außer Sonn- und Feiertagen)', '§ 3 BUrlG'],
    ['Wartezeit', 'voller Anspruch erst nach 6 Monaten im Arbeitsverhältnis', '§ 4 BUrlG'],
    ['Teilurlaub', '1/12 je vollem Monat; Bruchteile ab einem halben Tag werden auf einen ganzen Tag aufgerundet', '§ 5 BUrlG'],
    ['Kein Doppelurlaub', 'Urlaub vom alten Arbeitgeber im selben Jahr wird angerechnet; beim Austritt gibt es eine Urlaubsbescheinigung', '§ 6 BUrlG'],
    ['Übertragung', 'nur aus dringenden betrieblichen oder persönlichen Gründen, dann Nehmen bis 31. März', '§ 7 Abs. 3 BUrlG'],
    ['Auszahlung', 'nur wenn der Urlaub wegen Ende des Arbeitsverhältnisses nicht mehr genommen werden kann', '§ 7 Abs. 4 BUrlG'],
    ['Krank im Urlaub', 'Tage mit ärztlichem Attest zählen nicht als Urlaub', '§ 9 BUrlG'],
    ['Urlaubsentgelt', 'Durchschnittsverdienst der letzten 13 Wochen, ohne Überstundenvergütung', '§ 11 BUrlG'],
    ['Jugendliche', 'unter 16: 30, unter 17: 27, unter 18: 25 Werktage (Alter am 1. Januar)', '§ 19 JArbSchG'],
    ['Schwerbehinderte Menschen', '5 Arbeitstage Zusatzurlaub bei 5-Tage-Woche, bei mehr oder weniger Tagen entsprechend', '§ 208 SGB IX'],
])

SUM = ('<b>Kurze Antwort:</b> Gesetzlich stehen Ihnen <b>20 Urlaubstage</b> im Jahr zu, wenn Sie 5 Tage pro Woche arbeiten '
       '(24 Werktage nach § 3 BUrlG, gerechnet auf eine 6-Tage-Woche). Bei Teilzeit gilt: Urlaubstage × eigene Arbeitstage ÷ 5 – '
       'bei 30 Tagen Vertragsurlaub und 3 Tagen pro Woche also 18 Tage. Im Jahr von Eintritt oder Austritt gibt es entweder '
       '1/12 je vollem Monat oder den vollen gesetzlichen Urlaub, je nach Datum.')

art = f'''
<h2 id="min">Wie viel Urlaub steht mir gesetzlich zu?</h2>
<p>Das Bundesurlaubsgesetz (BUrlG) nennt eine Zahl: <b>24 Werktage</b>. Das klingt nach mehr, als die meisten bekommen. Der Trick steckt im Wort „Werktag“. Werktage sind alle Tage außer Sonntagen und gesetzlichen Feiertagen, also auch der Samstag. Das Gesetz denkt in einer 6-Tage-Woche. 24 Werktage sind damit genau vier Wochen Urlaub.</p>
<p>Wer von Montag bis Freitag arbeitet, rechnet um: 24 ÷ 6 × 5 = 20 Arbeitstage. Auch das sind vier Wochen. So geht es für jede Woche weiter:</p>
{MIN}
<p>Viele Tarifverträge und Arbeitsverträge geben mehr, oft 25 bis 30 Tage. Weniger als das gesetzliche Minimum darf aber kein Vertrag vorsehen. Von den Regeln des BUrlG darf nicht zu Ihrem Nachteil abgewichen werden (§ 13 BUrlG). Der Rechner nimmt deshalb immer den höheren Wert: Ihren Vertrag oder das Gesetz.</p>

<h2 id="fig">Die Regeln im Überblick</h2>
{FIG}
<p class="note">Wortlaut geprüft am {CHK} auf gesetze-im-internet.de.</p>

<h2 id="ex">Rechenbeispiele</h2>
<div id="examples">{EXT}</div>
<p class="note">Alle Zahlen mit der Formel dieses Rechners berechnet. „Volle Monate“ zählt nur die Monate, in denen das Arbeitsverhältnis den ganzen Monat bestand.</p>
<p>Zwei Zeilen lohnen einen zweiten Blick. Wer am 1. April anfängt, hat die Wartezeit am 30. September erfüllt. Damit entsteht der volle gesetzliche Anspruch von 20 Tagen, nicht nur 9/12 davon. Hat der Vertrag 24 Tage, ergäbe die Kürzung 18 Tage – das Gesetz hebt das auf 20 Tage an. Bei 30 Tagen Vertragsurlaub liegt die anteilige Rechnung (22,5, aufgerundet 23 Tage) schon über dem Minimum.</p>
<p>Die zweite Zeile ist der Austritt am 30. September. Nach drei Jahren im Betrieb und einem Ende in der zweiten Jahreshälfte gibt es keinen Teilurlaub. Der gesetzliche Jahresurlaub steht Ihnen ganz zu. Ob der Arbeitgeber die Extratage aus dem Vertrag zwölfteln darf, steht meist im Vertrag oder Tarifvertrag. Der Rechner geht davon aus, dass er das darf. Steht dazu nichts im Vertrag, kann Ihnen mehr zustehen.</p>

<h2 id="tz">Teilzeit: weniger Tage, gleich viele Wochen</h2>
<p>Bei Teilzeit sinkt die Zahl der Urlaubstage, aber nicht die Erholung. Sie arbeiten an 3 Tagen und haben 30 Tage Urlaub laut Vertrag (gerechnet für 5 Tage)? Dann bekommen Sie 30 × 3 ÷ 5 = <b>18 Tage</b>. Damit sind Sie genauso sechs Wochen weg wie Ihre Kollegin in Vollzeit, denn eine freie Woche kostet Sie nur 3 Urlaubstage.</p>
<p>Wichtig ist die Zahl der Arbeitstage, nicht die Stunden. Wer an 5 Tagen je 4 Stunden arbeitet, hat so viele Urlaubstage wie jemand in Vollzeit. Wer an 4 langen Tagen 32 Stunden arbeitet, hat 4/5 der Tage. Auch Minijobber haben Anspruch auf bezahlten Urlaub, das BUrlG gilt für jeden Arbeitnehmer. Bei 2 festen Tagen pro Woche sind das mindestens 8 Tage.</p>
<p>Ändert sich Ihre Woche mitten im Jahr, etwa von 5 auf 3 Tage, rechnen Sie am besten getrennt: die Monate vorher mit 5 Tagen, die Monate nachher mit 3 Tagen. Der Rechner kennt nur eine Woche pro Rechnung. Geben Sie dafür zweimal Werte ein und addieren Sie die anteiligen Ergebnisse.</p>

<h2 id="ein">Neuer Job oder Kündigung: voller Urlaub oder nur ein Teil?</h2>
<p>Hier passieren die meisten Fehler. Zwei Paragrafen greifen ineinander. § 4 sagt: Den vollen Urlaub gibt es erst nach sechs Monaten im Arbeitsverhältnis (Wartezeit). § 5 sagt, wann Sie nur ein Zwölftel pro vollem Monat bekommen. Daraus ergeben sich vier Fälle:</p>
<ul><li><b>Eintritt im ersten Halbjahr</b> (z. B. 1. März): Die sechs Monate sind noch im selben Jahr vorbei. Sie bekommen den vollen gesetzlichen Jahresurlaub.</li>
<li><b>Eintritt im zweiten Halbjahr</b> (z. B. 1. August): Die Wartezeit endet erst im nächsten Jahr. Für dieses Jahr gibt es Teilurlaub, also 1/12 je vollem Monat. Bei 30 Tagen und 5 Monaten sind das 12,5, aufgerundet 13 Tage.</li>
<li><b>Austritt bis 30. Juni</b> oder vor Ablauf der sechs Monate: Teilurlaub. Wer am 31. März geht, bekommt 3/12 von 30 Tagen = 7,5, aufgerundet 8 Tage.</li>
<li><b>Austritt ab 1. Juli</b> nach erfüllter Wartezeit: Der volle gesetzliche Jahresurlaub bleibt erhalten.</li></ul>
<p>Was ist mit dem Urlaub, den Sie im selben Jahr schon beim alten Arbeitgeber hatten? Den bekommen Sie nicht doppelt (§ 6 BUrlG). Darum muss Ihnen der alte Arbeitgeber beim Austritt eine Urlaubsbescheinigung geben. Darauf steht, wie viel Urlaub Sie im laufenden Jahr genommen haben oder ausgezahlt bekamen. Fragen Sie danach, wenn sie nicht von selbst kommt – der neue Arbeitgeber wird sie sehen wollen.</p>
<p>Können Sie den restlichen Urlaub bis zum letzten Arbeitstag nicht mehr nehmen, wird er ausgezahlt (Urlaubsabgeltung, § 7 Abs. 4 BUrlG). Während das Arbeitsverhältnis läuft, ist Auszahlen statt Freizeit nicht vorgesehen.</p>

<h2 id="rund">Rundung: wann aus 12,5 Tagen 13 werden</h2>
<p>§ 5 Abs. 2 BUrlG ist kurz: Ergibt der Teilurlaub einen Bruchteil von mindestens einem halben Tag, wird auf einen ganzen Tag aufgerundet. 12,5 Tage werden 13 Tage, 6,67 Tage werden 7 Tage. Eine Abrundung kennt das Gesetz nicht. Bei 20 Tagen und 5 vollen Monaten kommen 8,33 Tage heraus – der Rechner zeigt dann 8,33 und rundet nicht auf 8 ab. Wie der Drittel-Tag gewährt wird (etwa als Stunden), klären Sie am besten mit der Personalabteilung.</p>
<p>Die frühere Version dieses Rechners hat jedes Ergebnis auf den nächsten halben Tag aufgerundet. Das passte nicht zum Gesetz und ist korrigiert.</p>

<h2 id="jung">Jugendliche und Azubis</h2>
<p>Für Beschäftigte unter 18 gilt das Jugendarbeitsschutzgesetz. Es gibt mehr Urlaub, und es zählt das Alter am 1. Januar des Jahres:</p>
<ul><li>noch nicht 16 Jahre: mindestens 30 Werktage, bei 5-Tage-Woche 25 Arbeitstage,</li>
<li>noch nicht 17 Jahre: mindestens 27 Werktage, also 22,5 Arbeitstage,</li>
<li>noch nicht 18 Jahre: mindestens 25 Werktage, also rund 20,83 Arbeitstage.</li></ul>
<p>Wer am 2. Januar 17 wird, hat am 1. Januar noch 16 Jahre und bekommt das ganze Jahr 27 Werktage. Der Urlaub soll Berufsschülern in den Berufsschulferien gegeben werden. Liegt doch ein Berufsschultag im Urlaub, gibt es dafür einen weiteren Urlaubstag (§ 19 Abs. 3 JArbSchG). Ab dem Jahr, in dem Sie am 1. Januar volljährig sind, gilt das BUrlG – außer Ihr Ausbildungsvertrag oder Tarifvertrag gibt mehr.</p>

<h2 id="sb">Schwerbehinderung: 5 Tage zusätzlich</h2>
<p>Schwerbehinderte Menschen haben nach § 208 SGB IX Anspruch auf <b>5 Arbeitstage</b> bezahlten Zusatzurlaub im Jahr, wenn sie 5 Tage pro Woche arbeiten. Bei 3 Tagen pro Woche sind es 3 Tage, bei 6 Tagen 6. Der Zusatzurlaub kommt auf den normalen Urlaub oben drauf: Aus 30 Vertragstagen werden 35.</p>
<p>Wird die Schwerbehinderung mitten im Jahr festgestellt, gibt es 1/12 des Zusatzurlaubs für jeden vollen Monat, in dem sie bestand. Auch hier wird ab einem halben Tag aufgerundet.</p>

<h2 id="rest">Resturlaub: verfällt er am 31. Dezember?</h2>
<p>Der Grundsatz steht in § 7 Abs. 3 BUrlG: Urlaub ist im laufenden Jahr zu nehmen. Übertragen wird er nur aus dringenden betrieblichen Gründen oder Gründen in Ihrer Person, zum Beispiel Krankheit. Dann müssen Sie ihn bis zum 31. März des Folgejahres nehmen.</p>
<p>Seit einem Urteil des Bundesarbeitsgerichts vom 19. Februar 2019 (9 AZR 541/15) reicht das aber nicht. Der Urlaub verfällt nur, wenn der Arbeitgeber Sie vorher konkret und rechtzeitig auf Ihre Resttage hingewiesen und Sie aufgefordert hat, sie zu nehmen. Fehlt dieser Hinweis, bleibt der Urlaub stehen. Am 20. Dezember 2022 (9 AZR 245/19) hat das Gericht ergänzt: Wer das ganze Jahr bis zum 31. März des übernächsten Jahres durchgehend krank war, verliert den Urlaub nach diesen 15 Monaten auch ohne Hinweis. Hat er im Jahr aber noch gearbeitet, kommt es wieder darauf an, ob der Arbeitgeber rechtzeitig vorher informiert hat.</p>
<p>Unser Rat: Schauen Sie im Herbst auf Ihr Urlaubskonto und planen Sie die Resttage bis Dezember. Auf die Übertragung bis März zu bauen, ist das schlechtere Geschäft – schon weil ein voller März im Team selten gut ankommt.</p>

<h2 id="krank">Krank im Urlaub, Geld im Urlaub</h2>
<p>Werden Sie im Urlaub krank, holen Sie sich ein ärztliches Attest. Die Tage, an denen Sie laut Attest arbeitsunfähig waren, zählen nicht als Urlaub (§ 9 BUrlG). Sie bekommen sie gutgeschrieben. Ohne Attest geht das nicht.</p>
<p>Während des Urlaubs läuft der Lohn weiter. Maßgeblich ist der Durchschnitt der letzten 13 Wochen vor dem Urlaub, Überstundenvergütung bleibt außen vor (§ 11 BUrlG). Urlaubsgeld als Extra-Zahlung ist dagegen keine Pflicht aus dem Gesetz, es kommt aus Tarif- oder Arbeitsvertrag. Ein Nebenjob, der dem Erholungszweck widerspricht, ist im Urlaub nicht erlaubt (§ 8 BUrlG).</p>

<h2 id="faq" style="margin-top:22px">Häufige Fragen</h2>
'''

FAQ = [
    ('Wie viele Urlaubstage habe ich bei einer 5-Tage-Woche mindestens?', '20 Arbeitstage im Jahr. Das Gesetz nennt 24 Werktage, rechnet aber mit 6 Werktagen pro Woche (Montag bis Samstag). 24 ÷ 6 × 5 = 20. Beides sind vier Wochen.'),
    ('Wie rechne ich Urlaub bei Teilzeit aus?', 'Urlaubstage für die 5-Tage-Woche × Ihre Arbeitstage ÷ 5. Bei 30 Tagen und 4 Arbeitstagen sind es 24 Tage, bei 3 Tagen 18 Tage, bei 2 Tagen 12 Tage. Die Stunden pro Tag spielen dafür keine Rolle.'),
    ('Wie viel Urlaub habe ich, wenn ich am 1. August anfange?', 'Die Wartezeit von 6 Monaten ist in diesem Jahr nicht mehr erfüllt. Sie bekommen 1/12 je vollem Monat: bei 30 Tagen Jahresurlaub 5/12 = 12,5, aufgerundet 13 Tage; beim gesetzlichen Minimum von 20 Tagen 8,33 Tage.'),
    ('Bekomme ich vollen Urlaub, wenn ich im Oktober kündige?', 'Wenn Sie länger als 6 Monate im Betrieb sind und in der zweiten Jahreshälfte ausscheiden, steht Ihnen der volle gesetzliche Jahresurlaub zu (bei 5-Tage-Woche 20 Tage). Ob vertragliche Extratage anteilig gekürzt werden, regelt Ihr Arbeits- oder Tarifvertrag.'),
    ('Darf ich in der Probezeit Urlaub nehmen?', 'Der volle Anspruch entsteht erst nach 6 Monaten. Vorher erwerben Sie für jeden vollen Monat 1/12 des Jahresurlaubs. Wann Sie davon Tage nehmen, sprechen Sie mit dem Arbeitgeber ab. Die Wartezeit hängt nicht an der Probezeit, sondern am Beginn des Arbeitsverhältnisses.'),
    ('Verfällt mein Resturlaub am 31. März?', 'Nur wenn der Arbeitgeber Sie vorher klar auf die Resttage und den drohenden Verfall hingewiesen und zum Urlaub aufgefordert hat (BAG, 19.02.2019, 9 AZR 541/15). Ohne diesen Hinweis bleibt der Urlaub bestehen. Ausnahme: durchgehende Krankheit über 15 Monate nach Ende des Urlaubsjahres.'),
    ('Wie viel Urlaub haben Azubis unter 18?', 'Es zählt das Alter am 1. Januar: unter 16 Jahre 30 Werktage, unter 17 Jahre 27 Werktage, unter 18 Jahre 25 Werktage (§ 19 JArbSchG). Bei 5 Arbeitstagen pro Woche sind das 25, 22,5 und gut 20,8 Arbeitstage.'),
    ('Wie viel Zusatzurlaub gibt es bei Schwerbehinderung?', '5 Arbeitstage im Jahr bei einer 5-Tage-Woche, bei 4 Tagen 4, bei 3 Tagen 3 (§ 208 SGB IX). Der Zusatzurlaub kommt zum normalen Urlaub hinzu.'),
    ('Wird nicht genommener Urlaub ausgezahlt?', 'Nur am Ende des Arbeitsverhältnisses, wenn Sie ihn bis zum letzten Tag nicht mehr nehmen können (§ 7 Abs. 4 BUrlG). Solange Sie im Betrieb sind, gibt es Freizeit, nicht Geld.'),
    ('Zählen Krankheitstage im Urlaub als Urlaub?', 'Nein, wenn Sie ein ärztliches Attest haben. Die bescheinigten Tage der Arbeitsunfähigkeit werden nicht auf den Urlaub angerechnet (§ 9 BUrlG).'),
]

SRC = (f'<p class="note">Quellen (geprüft am {CHK}): '
       '<a href="https://www.gesetze-im-internet.de/burlg/BJNR000020963.html" rel="nofollow">Bundesurlaubsgesetz (BUrlG)</a>; '
       '<a href="https://www.gesetze-im-internet.de/jarbschg/__19.html" rel="nofollow">§ 19 Jugendarbeitsschutzgesetz</a>; '
       '<a href="https://www.gesetze-im-internet.de/sgb_9_2018/__208.html" rel="nofollow">§ 208 SGB IX</a>; '
       '<a href="https://www.bundesarbeitsgericht.de/presse/verfall-von-urlaubsanspruechen-obliegenheiten-des-arbeitgebers/" rel="nofollow">BAG, Pressemitteilung zu 9 AZR 541/15 (19.02.2019)</a>; '
       '<a href="https://www.bundesarbeitsgericht.de/presse/verfall-von-urlaub-aus-gesundheitlichen-gruenden/" rel="nofollow">BAG, Pressemitteilung zu 9 AZR 245/19 (20.12.2022)</a>. '
       'Beispiele mit der Formel dieses Rechners. Allgemeine Information, keine Rechtsberatung; Tarif- und Arbeitsvertrag können mehr Urlaub vorsehen.</p>')

article = art + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + SRC

sp = '/home/claude/honglifecalc/build/summaries.json'
sm = json.load(open(sp, encoding='utf-8')); sm[P] = SUM
json.dump(sm, open(sp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

out = build(P, 'Urlaubsanspruch-Rechner 2026: Teilzeit, Ein- und Austritt',
            'Urlaubsanspruch berechnen: 20 Tage gesetzlich bei 5-Tage-Woche, Teilzeit, Teilurlaub bei Ein- und Austritt (§ 5 BUrlG), Azubis, Schwerbehinderung. Mit Beispielen.',
            article, FAQ, form=form, calc=calc)
add_top(out, [('Von', 'Hong Life Rechner'), ('Geprüft', CHK), ('Quellen', 'BUrlG, JArbSchG, SGB IX, Bundesarbeitsgericht')],
        [('form', 'Rechner'), ('min', 'Gesetzlicher Mindesturlaub'), ('fig', 'Regeln im Überblick'), ('ex', 'Rechenbeispiele'),
         ('tz', 'Teilzeit'), ('ein', 'Eintritt und Austritt'), ('rund', 'Rundung'), ('jung', 'Jugendliche und Azubis'),
         ('sb', 'Schwerbehinderung'), ('rest', 'Resturlaub und Verfall'), ('krank', 'Krank im Urlaub'), ('faq', 'Häufige Fragen')],
        'Auf dieser Seite', ('#examples', 'de'))
print(out)
