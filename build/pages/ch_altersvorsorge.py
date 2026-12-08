"""/ch/altersvorsorge-rechner.html (2026-12-08) — Swiss German. Same calc as build/pages/retire_langs.py
(target = Rentenlücke pro Jahr / Entnahmerate; Vermögen wächst monatlich: b = b*(1+r/1200) + m).
Examples re-implemented below; default values (32’000 / 4 / 40’000 / 800 / 6) give CHF 800’000 and 26.3 Jahre,
identical to #out in Playwright. Official figures checked 8 Dec 2026 (sources line on the page)."""
import sys, json, re; sys.path.insert(0, '/home/claude/honglifecalc/build')
from decimal import Decimal, ROUND_HALF_UP
from enrich_lib import build, table, add_top

P = '/ch/altersvorsorge-rechner.html'
CHK = '8. Dezember 2026'


def years(E, w, S, m, r):
    t = E / (w / 100); i = r / 1200; b = S; k = 0
    while b < t and k < 1200: b = b * (1 + i) + m; k += 1
    return t, Decimal(k) / 12


def fv(m, r, n):
    b = 0
    for _ in range(n * 12): b = b * (1 + r / 1200) + m
    return b


def y1(x): return str(x.quantize(Decimal('0.1'), ROUND_HALF_UP))
def chf(x): return 'CHF ' + f"{round(x):,}".replace(',', "'")
def pct(x): return f'{x:g}' + ' %'


X = [('Lücke CHF 1’000 pro Monat', 12000, 4, 50000, 1000, 3),
     ('Lücke CHF 2’000 pro Monat', 24000, 4, 50000, 1000, 3),
     ('Lücke CHF 3’000 pro Monat', 36000, 4, 50000, 1000, 3),
     ('CHF 2’000, vorsichtige Entnahme 3,5 %', 24000, 3.5, 50000, 1000, 3),
     ('CHF 2’000, Rendite nur 1,5 %', 24000, 4, 50000, 1000, 1.5),
     ('CHF 2’000, Rendite 5 %', 24000, 4, 50000, 1000, 5),
     ('CHF 2’000, Sparrate CHF 1’500', 24000, 4, 50000, 1500, 3),
     ('CHF 2’000, Start bei null', 24000, 4, 0, 1000, 3),
     ('Voreinstellung des Rechners', 32000, 4, 40000, 800, 6)]
HEAD = ['Beispiel', 'Lücke pro Jahr', 'Entnahme', 'Vermögen heute', 'Sparrate/Monat', 'Rendite', 'Benötigtes Vermögen', 'Jahre']
ROWS = []
for lab, E, w, S, m, r in X:
    t, k = years(E, w, S, m, r)
    ROWS.append([lab, chf(E), pct(w).replace('.', ','), chf(S), chf(m), pct(r).replace('.', ','), chf(t), y1(k)])

A3 = 7258 / 12

ART = '''<h2 id="saeulen">Drei Säulen, eine Lücke</h2>
<p>In der Schweiz ruht die Altersvorsorge auf drei Säulen. Die <b>1. Säule</b> ist die AHV, die staatliche Rente für alle. Die <b>2. Säule</b> ist die Pensionskasse (BVG), die über den Arbeitgeber läuft. Die <b>3. Säule</b> ist das, was Sie selbst sparen: Säule 3a mit Steuerabzug und das freie Sparen (3b).</p>
<p>Die Verfassung sagt, AHV und Pensionskasse zusammen sollen die gewohnte Lebenshaltung «in angemessener Weise» sichern. Für viele reicht das nicht ganz. Was am Ende pro Monat fehlt, ist die Rentenlücke. Genau diese Zahl gehört ins erste Feld des Rechners, als Jahresbetrag.</p>
<p>Ein Beispiel: Sie möchten mit CHF 7’000 im Monat leben. Die AHV zahlt CHF 2’520, die Pensionskasse CHF 2’480. Dann fehlen CHF 2’000 pro Monat, also CHF 24’000 im Jahr. Mit 4 % Entnahme brauchen Sie dafür CHF 600’000 eigenes Vermögen.</p>

<h2 id="ahv">Was zahlt die AHV 2026 und 2027?</h2>
''' + table(['AHV und BVG', '2026', 'ab 1. Januar 2027'], [
    ['Minimale AHV-Altersrente pro Monat', 'CHF 1’260', 'CHF 1’280'],
    ['Maximale AHV-Altersrente pro Monat', 'CHF 2’520', 'CHF 2’560'],
    ['Höchstbetrag für ein Ehepaar (zusammen)', 'CHF 3’780', '—'],
    ['13. AHV-Rente', 'erstmals im Dezember 2026, ein Zwölftel der Jahresrente', 'jedes Jahr im Dezember'],
    ['Referenzalter Männer', '65', '65'],
    ['Referenzalter Frauen', 'Jahrgang 1961: 64 Jahre und 3 Monate', 'Jahrgang 1962: 64 Jahre und 6 Monate'],
    ['BVG-Eintrittsschwelle (Jahreslohn)', 'CHF 22’680', 'CHF 23’040'],
    ['BVG-Koordinationsabzug', 'CHF 26’460', 'CHF 26’880'],
    ['BVG-Mindestzinssatz', '1,25 %', '2 %'],
    ['BVG-Mindestumwandlungssatz', '6,8 %', '6,8 %']]) + '''
<p>Die Maximalrente von <b>CHF 2’520</b> bekommt nur, wer keine Beitragslücken hat und über die Jahre genug verdient hat. Wer ein paar Jahre im Ausland gelebt oder nicht eingezahlt hat, bekommt eine gekürzte Teilrente. Ehepaare erhalten zusammen höchstens 150 % der Maximalrente, also CHF 3’780 statt zweimal CHF 2’520.</p>
<p>Neu ist die 13. AHV-Rente. Sie wird im Dezember 2026 zum ersten Mal ausbezahlt und entspricht einem Zwölftel der Altersrenten des Jahres. Wer das ganze Jahr die Maximalrente bezogen hat, erhält im Dezember also zusätzlich CHF 2’520. Aufs Jahr gerechnet sind das 13 × 2’520 = CHF 32’760. Ab 2027 mit der höheren Maximalrente: 13 × 2’560 = CHF 33’280. IV- und Hinterlassenenrenten bekommen keine 13. Rente.</p>
<p>Für Frauen steigt das Referenzalter mit der Reform AHV 21 in Schritten von drei Monaten. Jahrgang 1961 erreicht es mit 64 Jahren und 3 Monaten, 1962 mit 64 und 6 Monaten, 1963 mit 64 und 9 Monaten. Ab Jahrgang 1964 gilt 65, wie für Männer. Den genauen Stand Ihres Kontos sehen Sie im individuellen Konto (IK-Auszug), den Sie bei Ihrer Ausgleichskasse bestellen können. Dort fallen fehlende Beitragsjahre auf.</p>

<h2 id="ex">Wie viel Vermögen für welche Lücke?</h2><div id="examples">''' + table(HEAD, ROWS) + '''</div>
<p class="note">Gerechnet mit der Formel dieses Rechners: benötigtes Vermögen = Lücke pro Jahr ÷ Entnahmerate; das Vermögen wächst jeden Monat um die Rendite und die Sparrate. Jahre auf eine Stelle gerundet.</p>
<p>Die Tabelle zeigt, wo die Hebel liegen. Eine vorsichtigere Entnahme von 3,5 % statt 4 % verlangt rund CHF 86’000 mehr und kostet knapp drei Jahre. Sinkt die Rendite von 3 % auf 1,5 %, dauert es über sechs Jahre länger. Und CHF 500 mehr Sparrate im Monat holen gut sechs Jahre heraus. Die Rendite können Sie kaum steuern, die Sparrate schon.</p>
<p>Die Voreinstellung des Rechners rechnet übrigens mit 6 % Rendite. Das ist für ein Aktiendepot über lange Zeit nicht unmöglich, für ein Sparkonto aber völlig unrealistisch. Wer mehrheitlich Obligationen oder Konto hält, sollte eher 1 bis 2 % einsetzen.</p>

<h2 id="formel">So rechnet der Rechner</h2>
<p>Nehmen Sie die zweite Zeile. Es fehlen CHF 2’000 im Monat, also CHF 24’000 im Jahr. Geteilt durch 4 % ergibt das <b>CHF 600’000</b>. Mit diesem Betrag könnten Sie nach der 4-%-Regel ungefähr 30 Jahre lang die Lücke füllen.</p>
<p>Danach simuliert der Rechner Monat für Monat. Die CHF 50’000 von heute wachsen mit 3 % pro Jahr, also 0,25 % pro Monat. Am Monatsende kommen CHF 1’000 Sparrate dazu. Das wiederholt er, bis die CHF 600’000 erreicht sind: hier nach 320 Monaten, gut 26,7 Jahren.</p>
<p>Die <b>4-%-Regel</b> stammt aus amerikanischen Studien mit Aktien und Anleihen. Man entnimmt im ersten Jahr 4 % des Vermögens und passt den Betrag danach an die Teuerung an. Eine Garantie ist das nicht. Wer mit 58 aufhört und mit 30 oder mehr Jahren Ruhestand rechnet, nimmt besser 3 bis 3,5 %.</p>
<p>Setzen Sie bei der Rendite eine <b>reale</b> Rendite ein, also nach Abzug der Teuerung. Dann sind alle Resultate in heutigen Franken, und die CHF 2’000 Lücke kaufen auch in 25 Jahren noch gleich viel wie heute. Im November 2026 lag die Teuerung laut BFS bei 1,4 % gegenüber dem Vorjahr, der SNB-Leitzins bei 0 %. Ein Sparkonto bringt real derzeit also eher nichts.</p>

<h2 id="pk">Pensionskasse: Rente oder Kapital?</h2>
<p>Ihr BVG-Guthaben wird bei der Pensionierung entweder als Rente ausbezahlt oder ganz oder teilweise als Kapital. Für den obligatorischen Teil gilt der Mindestumwandlungssatz von 6,8 %. Aus CHF 300’000 obligatorischem Altersguthaben werden so CHF 20’400 Rente pro Jahr, also CHF 1’700 im Monat. Viele Kassen rechnen für den überobligatorischen Teil mit tieferen Sätzen. Was für Sie gilt, steht auf Ihrem Vorsorgeausweis, den Sie jedes Jahr bekommen.</p>
<p>Die Rente ist lebenslang und Sie müssen sich nicht ums Anlegen kümmern. Das Kapital gehört Ihnen, Sie können es vererben, tragen aber das Risiko, dass es zu früh aufgebraucht ist. Kapitalbezüge werden einmalig und getrennt vom übrigen Einkommen besteuert, zu einem tieferen Satz. Wie hoch, hängt stark vom Wohnkanton ab. Eine Rente dagegen ist jedes Jahr voll als Einkommen steuerbar.</p>
<p>Für den Rechner heisst das: Wenn Sie Kapital beziehen, zählt es zum vorhandenen Vermögen. Wenn Sie die Rente nehmen, ziehen Sie diese von Ihrem Bedarf ab, bevor Sie die Lücke eintragen. Nicht beides gleichzeitig.</p>
<p>Ab 2027 hebt der Bundesrat den BVG-Mindestzins von 1,25 % auf 2 % an. Das ist der Zins, den Ihre Kasse mindestens auf dem obligatorischen Guthaben gutschreiben muss. Freiwillige Einkäufe in die Pensionskasse sind steuerlich abzugsfähig, oft lohnt sich ein Blick auf das Einkaufspotenzial im Vorsorgeausweis.</p>

<h2 id="3a">Säule 3a: Abzug, Einkauf und was daraus wird</h2>
''' + table(['Säule 3a', '2026', '2027'], [
    ['Höchstbetrag mit Pensionskasse', 'CHF 7’258', 'CHF 7’373'],
    ['Höchstbetrag ohne Pensionskasse', 'CHF 36’288 (höchstens 20 % des Erwerbseinkommens)', 'CHF 36’864'],
    ['Nachträglicher Einkauf pro Jahr', 'bis CHF 7’258, für Lücken ab 2025', '—']]) + '''
<p>Einzahlungen in die Säule 3a ziehen Sie vom steuerbaren Einkommen ab. Seit 2026 können Sie zudem Jahre nachholen, in denen Sie weniger als den Höchstbetrag eingezahlt haben. Das geht höchstens 10 Jahre zurück und nur für Lücken, die ab dem 1. Januar 2025 entstanden sind. Voraussetzung: Sie zahlen im Einkaufsjahr selbst den vollen Betrag ein und hatten in beiden Jahren ein AHV-pflichtiges Einkommen.</p>
<p>Was der volle Betrag über die Jahre bringt, sehen Sie hier. Gerechnet ist mit CHF 7’258 pro Jahr, verteilt auf zwölf Monate, und derselben monatlichen Verzinsung wie im Rechner.</p>
''' + table(['Jahre', 'ohne Rendite', 'real 1,5 %', 'real 3 %'],
            [[f'{n} Jahre', chf(fv(A3, 0, n)), chf(fv(A3, 1.5, n)), chf(fv(A3, 3, n))] for n in (10, 20, 30)]) + '''
<p>Auf einem 3a-Konto mit Zins nahe null bleiben nach 30 Jahren die eingezahlten CHF 217’740. Mit einer 3a-Lösung in Wertschriften und 3 % realer Rendite können es über CHF 350’000 werden. Wer noch 20 oder mehr Jahre vor sich hat, fährt mit Wertschriften meist besser. Wer in fünf Jahren pensioniert wird, eher nicht.</p>
<p>Ein praktischer Tipp: Viele eröffnen mehrere 3a-Konten und beziehen sie in verschiedenen Jahren. So fällt pro Jahr ein kleinerer Kapitalbezug an, was in den meisten Kantonen die Steuer senkt.</p>

<h2 id="wenn">Was ändert sich, wenn…</h2>
<h3>…ich mit 63 statt 65 aufhöre?</h3>
<p>Dann fehlen zwei Jahre Sparzeit, und die AHV-Rente fällt bei einem Vorbezug lebenslang tiefer aus. Gleichzeitig muss das Vermögen zwei Jahre länger reichen. Rechnen Sie mit einer tieferen Entnahmerate, etwa 3,5 %, und überbrücken Sie die Jahre bis zur AHV mit einem eigenen Betrag.</p>
<h3>…wir als Ehepaar rechnen?</h3>
<p>Tragen Sie den gemeinsamen Bedarf und die gemeinsamen Renten ein. Denken Sie an den Deckel: Zwei Maximalrenten sind bei Verheirateten zusammen auf CHF 3’780 im Monat begrenzt. Bei Konkubinatspaaren gilt diese Begrenzung nicht.</p>
<h3>…ich Wohneigentum habe?</h3>
<p>Eine abbezahlte oder tief belastete Wohnung senkt den Bedarf im Alter. Die Hypothek aber bleibt oft stehen, und Unterhalt sowie Eigenmietwert kommen dazu. Banken prüfen bei der Pensionierung die Tragbarkeit neu, nur mit dem Renteneinkommen. Planen Sie die Amortisation deshalb vor der Pensionierung.</p>
<h3>…ich längere Zeit im Ausland gearbeitet habe?</h3>
<p>Jedes fehlende AHV-Beitragsjahr kürzt die Rente. Mit Ländern, mit denen die Schweiz ein Abkommen hat, zählen die Jahre dort für die dortige Rente. Bestellen Sie den IK-Auszug, dann wissen Sie, wo Sie stehen, und können fehlende Jahre in gewissen Fällen nachzahlen.</p>

<h2 id="fehler">Häufige Fehler</h2>
<p>Den gesamten Bedarf statt der Lücke eintragen. Wer CHF 84’000 im Jahr braucht und das eingibt, landet bei CHF 2,1 Millionen. Ziehen Sie zuerst AHV und Pensionskasse ab.</p>
<p>Mit Nominalrendite und heutigen Preisen rechnen. Wer 5 % einsetzt, aber 1,4 % Teuerung ignoriert, rechnet sich das Ziel schöner, als es ist.</p>
<p>Die Steuern vergessen. Auch im Ruhestand zahlen Sie Einkommens- und Vermögenssteuer. Rechnen Sie den Bedarf brutto, also inklusive Steuern und Krankenkassenprämien.</p>
<p>Den Vorsorgeausweis nie lesen. Er zeigt das voraussichtliche Alterskapital, die Rente bei 65 und das Einkaufspotenzial. Zehn Minuten pro Jahr reichen.</p>
'''

FAQ = [
    ('Wie viel Geld brauche ich für die Pensionierung in der Schweiz?', 'So viel, dass es Ihre Rentenlücke deckt. Fehlen nach AHV und Pensionskasse CHF 2’000 pro Monat, also CHF 24’000 im Jahr, sind es mit der 4-%-Regel CHF 600’000. Bei CHF 1’000 pro Monat sind es CHF 300’000, bei CHF 3’000 CHF 900’000.'),
    ('Wie hoch ist die maximale AHV-Rente 2026?', 'CHF 2’520 pro Monat für Einzelpersonen, die minimale Rente CHF 1’260. Ein Ehepaar erhält zusammen höchstens CHF 3’780. Ab 1. Januar 2027 steigen die Beträge auf CHF 1’280 und CHF 2’560.'),
    ('Wann wird die 13. AHV-Rente ausbezahlt und wie hoch ist sie?', 'Erstmals im Dezember 2026, zusammen mit der Dezemberrente. Sie beträgt einen Zwölftel der im Jahr ausbezahlten Altersrenten. Wer das ganze Jahr CHF 2’520 bekommen hat, erhält zusätzlich CHF 2’520. IV- und Hinterlassenenrenten erhalten sie nicht.'),
    ('Wie viel darf ich 2026 in die Säule 3a einzahlen?', 'Mit Pensionskasse CHF 7’258, ohne Pensionskasse 20 % des Erwerbseinkommens, höchstens CHF 36’288. Für 2027 gelten CHF 7’373 und CHF 36’864.'),
    ('Kann ich verpasste 3a-Einzahlungen nachholen?', 'Ja, seit 2026. Pro Jahr können Sie bis CHF 7’258 nachzahlen, für Lücken ab 2025 und höchstens 10 Jahre zurück. Dafür müssen Sie im selben Jahr den vollen ordentlichen Betrag einzahlen und in beiden Jahren AHV-pflichtiges Einkommen gehabt haben.'),
    ('Wann ist das Referenzalter für Frauen?', 'Es steigt mit AHV 21 schrittweise: Jahrgang 1961 mit 64 Jahren und 3 Monaten, 1962 mit 64 und 6 Monaten, 1963 mit 64 und 9 Monaten, ab Jahrgang 1964 mit 65 Jahren.'),
    ('Wie viel Rente gibt mein Pensionskassenkapital?', 'Für den obligatorischen Teil gilt der Mindestumwandlungssatz von 6,8 %. CHF 300’000 ergeben CHF 20’400 pro Jahr oder CHF 1’700 im Monat. Für den überobligatorischen Teil verwenden viele Kassen tiefere Sätze; die Zahl steht auf Ihrem Vorsorgeausweis.'),
    ('Wie hoch ist der BVG-Mindestzins 2026 und 2027?', '2026 beträgt er 1,25 %. Der Bundesrat hat am 4. November 2026 beschlossen, ihn ab Januar 2027 auf 2 % anzuheben.'),
    ('Welche Rendite soll ich im Rechner eintragen?', 'Eine reale Rendite nach Teuerung. Die Teuerung lag im November 2026 bei 1,4 %, der SNB-Leitzins bei 0 %. Für ein Sparkonto sind 0 bis 1 % realistisch, für ein breit gestreutes Aktiendepot über Jahrzehnte eher 3 bis 4 %.'),
    ('Ist die 4-%-Regel in der Schweiz sinnvoll?', 'Als Faustregel ja, für einen Ruhestand von etwa 30 Jahren. Wer früh aufhört oder vorsichtig rechnen will, nimmt 3 bis 3,5 %. Bei 3,5 % braucht eine Lücke von CHF 24’000 rund CHF 685’714 statt CHF 600’000.'),
]

SRC = ('Quellen (geprüft am ' + CHK + '): '
       '<a href="https://www.bsv.admin.ch/dam/bsv/de/dokumente/ahv/uebersichten/renten-und-beitraege-20260101.pdf.download.pdf/renten-und-beitraege-20260101.pdf" rel="nofollow">BSV – Beträge gültig ab 1. Januar 2026</a>; '
       '<a href="https://www.bsv.admin.ch/de/newnsb/BqB41FVYi5FB" rel="nofollow">BSV – Anpassungen per 1. Januar 2027</a>; '
       '<a href="https://www.bsv.admin.ch/de/newnsb/GfSUvYXM1WibRS3P9FOJr" rel="nofollow">BSV – 13. Altersrente ab Dezember 2026</a>; '
       '<a href="https://www.ahv-iv.ch/p/31.d" rel="nofollow">AHV/IV – Merkblatt AHV 21</a>; '
       '<a href="https://www.admin.ch/de/newnsb/8DF8zxcfvu7l" rel="nofollow">Bundesrat – BVG-Mindestzinssatz 2027</a>; '
       '<a href="https://www.bsv.admin.ch/dam/bsv/de/dokumente/bv/faktenblaetter/bvg-reform-higru-umwandlungssaetze.pdf.download.pdf/d%20HiGru%206%20Umwandlungss%C3%A4tze%20def.pdf" rel="nofollow">BSV – Mindestumwandlungssatz</a>; '
       '<a href="https://www.admin.ch/de/newnsb/6ck3kzVxBNQ4" rel="nofollow">Bundesrat – Höchstabzüge Säule 3a 2027</a>; '
       '<a href="https://faq.bsv.admin.ch/de/3-saeule/einkaeufe-saeule-3a/wie-lange-zurueck-sind-einkaeufe-die-saeule-3a-moeglich" rel="nofollow">BSV – Einkäufe in die Säule 3a</a>; '
       '<a href="https://statistik.admin.ch/de/agenda/2026-0060" rel="nofollow">BFS – Landesindex der Konsumentenpreise November 2026</a>; '
       '<a href="https://www.snb.ch/en/publications/communication/summaries/zus_20261022" rel="nofollow">SNB – geldpolitische Lagebeurteilung September 2026</a>. '
       'Beispiele mit der Formel dieses Rechners berechnet. Allgemeine Information, keine Anlage- oder Steuerberatung.')

SUM = ('<b>Kurz gesagt:</b> Teilen Sie die jährliche Rentenlücke durch 4 %. Fehlen nach AHV und Pensionskasse <b>CHF 2’000 pro Monat</b>, '
       'brauchen Sie <b>CHF 600’000</b>. Die maximale AHV-Rente beträgt 2026 CHF 2’520 (ab 2027 CHF 2’560), die 13. AHV-Rente kommt erstmals im Dezember 2026, '
       'und in die Säule 3a dürfen Sie 2026 bis CHF 7’258 einzahlen.')


def ap(x): return re.sub(r'(?<=\d)’(?=\d)', "'", x)


def main():
    global FAQ
    FAQ = [(ap(q), ap(a)) for q, a in FAQ]
    art = (ART + '<h2 id="faq" style="margin-top:22px">Häufige Fragen</h2>' +
           ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + f'<p class="note">{SRC}</p>')
    sp = '/home/claude/honglifecalc/build/summaries.json'
    sm = json.load(open(sp, encoding='utf-8')); sm[P] = ap(SUM)
    json.dump(sm, open(sp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    out = build(P, 'Altersvorsorge-Rechner Schweiz 2026 – wie viel Vermögen für die Rentenlücke?',
                ap('Berechnen Sie, wie viel Vermögen Ihre Rentenlücke deckt (4-%-Regel). Mit AHV 2026/2027, 13. AHV-Rente, BVG, Säule 3a (CHF 7’258) und Beispielen.'),
                ap(art), FAQ)
    add_top(out, [('Von', 'Hong Life Rechner'), ('Geprüft', CHK), ('Quellen', 'BSV, Bundesrat, BFS, SNB')],
            [('form', 'Rechner'), ('saeulen', 'Drei Säulen, eine Lücke'), ('ahv', 'AHV 2026 und 2027'), ('ex', 'Beispiele'),
             ('formel', 'So rechnet der Rechner'), ('pk', 'Pensionskasse'), ('3a', 'Säule 3a'), ('wenn', 'Was ändert sich, wenn…'),
             ('fehler', 'Häufige Fehler'), ('faq', 'Häufige Fragen')], 'Auf dieser Seite', ('#examples', 'de'))
    print(out)


if __name__ == '__main__':
    main()
