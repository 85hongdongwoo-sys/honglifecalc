"""/at/grunderwerbsteuer-rechner.html — Grunderwerbsteuer Österreich, angereichert am 19.12.2026.

Rechner vorher: GrESt 3,5 % × Kaufpreis, Grundbuch 1,1 % × Kaufpreis, Pfandrecht 1,2 % × Kredit, optional Befreiung
(§ 25a GGG, Antrag 1.7.2024–30.6.2026: Gebühren bis 500.000 € frei, über 2 Mio. € keine Befreiung). Die Formel war für
den Kauf richtig; die Befreiung steht weiter als Auswahl (Standard „Nein“), weil sie für Anträge ab 1.7.2026 nicht mehr gilt.
Fehlend war der ganze Familien-/Schenkungs-/Erbschaftsfall → erweitert (Input-IDs p, k, f bleiben):
  - neu #m Art des Erwerbs: k = Kauf (3,5 % der Gegenleistung), f = Familienverband (Kauf, Schenkung oder Erbe),
    u = Schenkung/Erbe außerhalb der Familie.
  - bei f/u: GrESt-Stufentarif (§ 7 Abs. 1 Z 2 lit. a) auf den Grundstückswert #gw (leer = Wert aus #p):
    0,5 % bis 250.000 €, 2 % für die nächsten 150.000 €, 3,5 % darüber.
  - Eintragungsgebühr bei f: 1,1 % vom dreifachen Einheitswert #ew, höchstens 30 % des Werts (#p); ohne Einheitswert
    zeigt der Rechner den Höchstwert (30 %). Bei u: 1,1 % vom Wert (#p).
  - Befreiung nur bei Kauf (entgeltlicher Erwerb, BMF).
  Standardwerte 400.000 / 300.000 / Kauf / Nein → € 22.000,00 wie vorher (Playwright #out geprüft).
Gemeinsamer Code: die Rechenlogik steht nur in dieser Seite (keine andere /at/-Seite rechnet GrESt) → kein Same-Bug-Fund.

Offizielle Quellen, geprüft am 19.12.2026:
- RIS, GrEStG 1987 § 7 (NOR40269930, Fassung ab 1.1.2026): Z 1 lit a unentgeltlich ≤ 30 %, teilentgeltlich 30–70 %,
  entgeltlich > 70 % des Grundstückswerts; lit b Erbanfall, Vermächtnis, Pflichtteil gelten als unentgeltlich; lit c Erwerb
  unter Lebenden im Personenkreis § 26a Abs. 1 Z 1 GGG gilt als unentgeltlich; Z 2 lit a 0,5 % / 2 % / 3,5 % (250.000 /
  nächste 150.000 / darüber), Zusammenrechnung mit Erwerben derselben Person innerhalb von 5 Jahren; lit b Betriebe
  Deckel 0,5 %; lit c Umgründung/Anteile 0,5 % bzw. 3,5 % Immobiliengesellschaft; lit d Einheitswert-Fälle 2 %; Z 3 sonst
  3,5 %; Abs. 3 Ratenzahlung bis zu fünf Jahresbeträge auf Antrag.
- USP „Grunderwerbsteuer (GrESt)“ (Stand 1.1.2026): 3,5 % der Gegenleistung, mind. Grundstückswert; Stufentarif;
  Betriebsfreibetrag 900.000 €; Selbstberechnung durch Notar/Rechtsanwalt über FinanzOnline; Abgabenerklärung bis 15. des
  zweitfolgenden Monats; Steuerschuld mit Vertragsabschluss; Anteilsübertragung ab 75 % in 7 Jahren.
- BMF „Bemessungsgrundlage“ (Stand 1.1.2026): Gegenleistung inkl. USt, übernommene Schulden, Wohnrecht/Fruchtgenuss;
  Grundstückswert bei unentgeltlich, Familienverband, Erbschaft; Familienverband = Verwandte laut Gesetz, Ehegatten,
  eingetragene Partner, Lebensgefährten mit gemeinsamem Hauptwohnsitz; Pauschalwertmodell, Immobilienpreisspiegel 71,25 %,
  niedrigerer gemeiner Wert per Gutachten.
- oesterreich.gv.at „Eintragung des Eigentumsrechts“ (Stand 1.8.2026): 1,1 % vom Wert, Eingabengebühr 85 €, Pfandrecht
  1,2 %, begünstigter Personenkreis (u. a. Ehegatten, eingetragene Partner, Lebensgefährten, Geschwister, Nichten, Neffen)
  → dreifacher Einheitswert, höchstens 30 % des Verkehrswerts.
- oesterreich.gv.at „Nebenkosten beim Wohnungs- und Grundstückskauf“ (Stand 1.8.2026): Makler-Höchstprovision 3 %
  (ab 48.448,52 €) + 20 % USt; Notar/Anwalt ca. 1–3 %.
- BMF-Pressemeldung März 2024: Befreiung für Wohneigentum, Erwerb nach 31.3.2024, Antrag 1.7.2024–30.6.2026,
  Bemessungsgrundlage bis 500.000 €, über 2 Mio. € keine Befreiung, Ersparnis bis 11.500 €.
Nicht verwendet (heute nicht amtlich bestätigt / nicht abrufbar): RIS-Volltext § 25a und § 26a GGG (Seite nicht abrufbar,
Bedingungen Hauptwohnsitz/Nachentrichtung daher nur allgemein erwähnt), Bagatellgrenze § 3, GrESt-Absetzbarkeit,
Scheidungs-Sonderregeln, Grundstückswert-Rechenbeispiele des Pauschalwertmodells, deutsche Ländersätze.
"""
import sys
sys.path.insert(0, '/home/claude/honglifecalc/build')
from decimal import Decimal, ROUND_HALF_UP
from enrich_lib import build, table, add_top

P = '/at/grunderwerbsteuer-rechner.html'
CHK = '19. Dezember 2026'
ST = [(250000, .005), (400000, .02), (float('inf'), .035)]


def r2(x):
    return float(Decimal(repr(x)).quantize(Decimal('0.01'), ROUND_HALF_UP))


def e(x, d=0):
    x = r2(x)
    s = f"{x:,.{d}f}".replace(',', 'X').replace('.', ',').replace('X', '.')
    return '€\u00a0' + s


def stufe(x):
    t, lo = 0, 0
    for hi, r in ST:
        if x > lo:
            t += (min(x, hi) - lo) * r
        lo = hi
    return t


def calc(p, k=0, m='k', f=0, gw=None, ew=0):
    gwv = p if gw is None else gw
    ex = 0
    if m == 'k':
        gr = p * .035
        ex = 1 if (f and p <= 2e6) else 0
        gb = max(0, p - 500000) * .011 if ex else p * .011
        fb = p
    else:
        gr = stufe(gwv)
        fb = (min(3 * ew, .3 * p) if ew > 0 else .3 * p) if m == 'f' else p
        gb = fb * .011
    pf = max(0, k - 500000) * .012 if ex else k * .012
    return dict(gr=gr, gb=gb, pf=pf, t=gr + gb + pf, fb=fb, gw=gwv)


D = calc(400000, 300000)
assert round(D['t'], 2) == 22000.0

# Kauf: häufige Preise (Kredit = 80 % des Kaufpreises)
PRICES = [200000, 250000, 300000, 350000, 400000, 500000, 750000, 1000000]
T_KAUF = table(['Kaufpreis', 'Grunderwerbsteuer 3,5 %', 'Grundbuch 1,1 %', 'Pfandrecht 1,2 % (Kredit 80 %)', 'Zusammen'],
               [[e(p), e(calc(p, .8 * p)['gr']), e(calc(p, .8 * p)['gb']), e(calc(p, .8 * p)['pf']), e(calc(p, .8 * p)['t'])] for p in PRICES])

# Stufentarif: Grundstückswerte
GWS = [100000, 150000, 250000, 300000, 400000, 500000, 750000]
T_STUFE = table(['Grundstückswert', 'GrESt Stufentarif', 'effektiv', 'zum Vergleich 3,5 %'],
                [[e(g), e(stufe(g)), f"{stufe(g) / g * 100:.2f}".replace('.', ',') + ' %', e(g * .035)] for g in GWS])

E1 = calc(320000, 250000)
E2 = calc(550000, 450000)
E3 = calc(450000, 0, 'f', gw=300000, ew=30000)
E4 = calc(260000, 0, 'f', gw=180000)
E5 = calc(400000, 0, 'u', gw=280000)
E6 = calc(400000, 300000, 'k', f=1)
E7 = calc(900000, 0, 'f', gw=600000, ew=60000)
# Fünf-Jahres-Zusammenrechnung: 200.000 jetzt, 200.000 in drei Jahren (derselbe Geber)
Z1 = stufe(200000)
Z2 = stufe(400000) - stufe(200000)
ZS = stufe(200000) * 2

form = ('<form class="card" id="form" onsubmit="return false"><h2>Ihre Angaben</h2>'
        '<label class="f"><span>Art des Erwerbs</span><select id="m"><option value="k" selected>Kauf von Fremden (3,5 %)</option>'
        '<option value="f">Familie: Schenkung, Erbe oder Kauf (Stufentarif)</option>'
        '<option value="u">Schenkung oder Erbe außerhalb der Familie (Stufentarif)</option></select>'
        '<small>Zur Familie zählen u. a. Kinder, Enkel, Eltern, Ehegatten, eingetragene Partner und Lebensgefährten mit gemeinsamem Hauptwohnsitz.</small></label>'
        '<label class="f"><span>Kaufpreis bzw. Verkehrswert (€)</span><input id="p" inputmode="decimal" value="400.000"><small>Beim Kauf die Gegenleistung (inkl. übernommener Schulden). Bei Familie und Schenkung der Marktwert – er zählt für die Grundbuchgebühr.</small></label>'
        '<label class="f"><span>Grundstückswert (€), nur Familie/Schenkung/Erbe</span><input id="gw" inputmode="decimal" placeholder="leer = wie oben"><small>Basis für den Stufentarif. Pauschalwertmodell, 71,25 % des Immobilienpreisspiegels oder Gutachten.</small></label>'
        '<label class="f"><span>Einheitswert (€), nur Familie</span><input id="ew" inputmode="decimal" placeholder="falls bekannt"><small>Steht im Einheitswertbescheid. Die Grundbuchgebühr ist dann 1,1 % vom Dreifachen, höchstens von 30 % des Verkehrswerts.</small></label>'
        '<label class="f"><span>Kreditbetrag mit Pfandrecht (€)</span><input id="k" inputmode="decimal" value="300.000"></label>'
        '<label class="f"><span>Befreiung Eigenheim (Grundbuchsantrag 1.7.2024–30.6.2026)</span><select id="f"><option value="0" selected>Nein – Antrag ab 1.7.2026</option><option value="1">Ja – Antrag bis 30.6.2026</option></select><small>Nur beim Kauf. Für neue Anträge gilt sie nicht mehr.</small></label>'
        '</form>')

calc_js = r'''function calc(){const p=num('p'),k=num('k'),f=+$('f').value,m=$('m')?$('m').value:'k',gs=$('gw')?String($('gw').value).trim():'',gw=gs===''?p:num('gw'),ew=$('ew')?num('ew'):0;
 let gr,gb,fb=p,ex=0,lab;
 if(m==='k'){gr=p*.035;ex=(f&&p<=2e6)?1:0;gb=ex?Math.max(0,p-500000)*.011:p*.011;lab='Grunderwerbsteuer 3,5 %'}
 else{gr=prog(gw,[[250000,.005],[400000,.02],[Infinity,.035]]);fb=m==='f'?(ew>0?Math.min(3*ew,.3*p):.3*p):p;gb=fb*.011;lab='Grunderwerbsteuer Stufentarif'}
 const pf=ex?Math.max(0,k-500000)*.012:k*.012,t=gr+gb+pf;
 const rows=[[lab,mf(gr,2)]];
 if(m!=='k')rows.push(['Grundstückswert (Basis)',mf(gw,0)],['Steuersatz effektiv',pc(gr/Math.max(1,gw),2)]);
 rows.push(['Grundbuchseintragung 1,1 %'+(m==='f'?(ew>0?' (vom 3-fachen Einheitswert)':' (höchstens, 30 % des Werts)'):''),mf(gb,2)]);
 if(m==='f')rows.push(['Basis Grundbuchgebühr',mf(fb,0)]);
 rows.push(['Pfandrechtseintragung 1,2 %',mf(pf,2)],['Zusammen',mf(t,2),'t']);
 return big('Steuern und Gebühren',mf(t,2),pc(t/Math.max(1,p),2)+(m==='k'?' des Kaufpreises':' des Verkehrswerts'))+kv(rows)+'<p class="note">Ohne Notar, Makler und 85 € Eingabengebühr. '+(m!=='k'?'Erwerbe derselben Person innerhalb von 5 Jahren werden für den Stufentarif zusammengerechnet.':(f&&!ex?'Über 2 Mio. € gibt es keine Befreiung.':''))+'</p>'}'''

ART = f'''<h2 id="wieviel">Wie viel Grunderwerbsteuer zahlt man in Österreich?</h2>
<p>Beim Kauf sind es <b>3,5 %</b> vom Kaufpreis. Für eine Wohnung um € 300.000 also € 10.500, für ein Haus um € 500.000 sind es € 17.500. Dazu kommt die Eintragung ins Grundbuch mit 1,1 % und, wenn ein Kredit im Grundbuch abgesichert wird, die Pfandrechtseintragung mit 1,2 % vom Kreditbetrag.</p>
<p>Anders ist es, wenn Sie eine Immobilie geschenkt bekommen, erben oder innerhalb der Familie übernehmen. Dann gilt ein Stufentarif auf den Grundstückswert: 0,5 % für die ersten € 250.000, 2 % für die nächsten € 150.000 und 3,5 % nur für den Teil darüber. Eine geerbte Wohnung mit € 200.000 Grundstückswert kostet so € 1.000 Grunderwerbsteuer.</p>
<div id="ex-table">{T_KAUF}</div>
<p class="note">Mit diesem Rechner berechnet: Kauf von Fremden, Kredit 80 % des Kaufpreises, ohne Befreiung. Notar, Makler und die Eingabengebühr von € 85 sind nicht dabei.</p>

<h2 id="formel">So rechnet der Rechner</h2>
<p>Für den Kauf sind es drei einfache Multiplikationen:</p>
<ul>
<li>Grunderwerbsteuer = Kaufpreis × 3,5 %</li>
<li>Grundbuchseintragung = Kaufpreis × 1,1 %</li>
<li>Pfandrechtseintragung = Kreditbetrag × 1,2 %</li>
</ul>
<p>Der Kaufpreis heißt im Gesetz „Gegenleistung“. Das ist alles, was Sie für die Immobilie geben: der Preis samt Umsatzsteuer, aber auch Schulden des Verkäufers, die Sie übernehmen, oder ein Wohnrecht, das sich der Verkäufer vorbehält. Ist die Gegenleistung niedriger als der Grundstückswert, zählt mindestens der Grundstückswert.</p>
<p>Beim Stufentarif wird der Grundstückswert in Scheiben geschnitten. Beispiel € 300.000: Die ersten € 250.000 kosten 0,5 %, also € 1.250. Die restlichen € 50.000 fallen in die 2-%-Stufe, das sind € 1.000. Zusammen € 2.250, effektiv 0,75 %. Zum Vergleich: Beim Kauf von Fremden wären es € 10.500.</p>
{T_STUFE}
<p class="note">Stufentarif nach § 7 Abs. 1 Z 2 lit. a GrEStG 1987, mit diesem Rechner berechnet.</p>

<h2 id="familie">Schenkung, Erbschaft und Familie</h2>
<p>Das Gesetz teilt jeden Erwerb in drei Gruppen. Zahlt der Erwerber höchstens 30 % des Grundstückswerts, gilt das als unentgeltlich. Zwischen 30 % und 70 % ist es teilentgeltlich, über 70 % entgeltlich. Erbe, Vermächtnis und Pflichtteil gelten immer als unentgeltlich.</p>
<p>Wichtig für Familien: Ein Erwerb unter Lebenden im Familienverband gilt ebenfalls als unentgeltlich, auch wenn die Tochter den Eltern einen ordentlichen Preis zahlt. Dann rechnet man mit dem Stufentarif auf den Grundstückswert, nicht mit 3,5 % vom Preis. Der Kreis steht in § 26a Gerichtsgebührengesetz, und er gilt für Steuer und Grundbuchgebühr gleich: Ehegatten und eingetragene Partner, auch bei einer Übertragung im Zuge der Scheidung, Lebensgefährten mit gemeinsamem Hauptwohnsitz (jetzt oder früher), Verwandte und Verschwägerte in gerader Linie, also Kinder, Enkel, Eltern, Großeltern, Schwiegerkinder und Schwiegereltern, dazu Stief-, Wahl- und Pflegekinder samt deren Kindern und Partnern, sowie Geschwister, Nichten und Neffen.</p>
<p>Bei einer Schenkung an Fremde, etwa an eine Freundin, gilt der Stufentarif zwar auch, aber die Grundbuchgebühr wird vom vollen Wert berechnet. Den Unterschied zeigt der Rechner, wenn Sie bei „Art des Erwerbs“ umschalten.</p>
<h3>Was ist der Grundstückswert?</h3>
<p>Ein amtlicher Rechenwert, meist deutlich unter dem Marktpreis. Sie haben die Wahl zwischen drei Wegen: dem Pauschalwertmodell (Grundanteil plus Gebäudeanteil, das BMF hat dafür einen eigenen Online-Rechner), 71,25 % des Immobilienpreisspiegels von Statistik Austria, wenn Ihre Immobilie in dessen Kategorie passt, oder einem Gutachten, wenn der Wert tatsächlich niedriger ist. Sie dürfen den Weg wählen, also lohnt es sich, mehr als eine Variante durchzurechnen.</p>
<h3>Die Fünf-Jahres-Regel</h3>
<p>Wer ein Haus in Teilen verschenkt, um in der 0,5-%-Stufe zu bleiben, hat Pech. Erwerbe von derselben Person innerhalb von fünf Jahren werden für den Steuersatz zusammengerechnet. Beispiel: Die Mutter schenkt heute eine Hälfte mit € 200.000 Grundstückswert ({e(Z1)} Steuer) und in drei Jahren die zweite Hälfte mit ebenfalls € 200.000. Für den zweiten Teil gilt dann der Satz für € 400.000 insgesamt, also {e(Z2)} statt nochmals {e(Z1)}. Zusammen {e(Z1 + Z2)}, nicht {e(ZS)}.</p>
<h3>Ratenzahlung</h3>
<p>Wird die Steuer nach dem Stufentarif berechnet, können Sie beim Finanzamt beantragen, sie in höchstens fünf Jahresbeträgen zu zahlen. Die erste Rate ist einen Monat nach dem Bescheid fällig, die weiteren jeweils am 31. März. Das geht aber nur, wenn der Erwerb mit einer Abgabenerklärung beim Finanzamt gemeldet wird.</p>

<h2 id="beispiele">Sieben Fälle mit Zahlen</h2>
''' + table(['Fall', 'Eingaben', 'GrESt', 'Grundbuch', 'Pfandrecht', 'Zusammen'], [
    ['Wohnung in Graz gekauft', 'Kaufpreis € 320.000, Kredit € 250.000', e(E1['gr']), e(E1['gb']), e(E1['pf']), e(E1['t'])],
    ['Einfamilienhaus gekauft', 'Kaufpreis € 550.000, Kredit € 450.000', e(E2['gr']), e(E2['gb']), e(E2['pf']), e(E2['t'])],
    ['Eltern schenken das Haus', 'Wert € 450.000, Grundstückswert € 300.000, Einheitswert € 30.000', e(E3['gr']), e(E3['gb']), '€ 0', e(E3['t'])],
    ['Wohnung geerbt (Sohn)', 'Wert € 260.000, Grundstückswert € 180.000, Einheitswert unbekannt', e(E4['gr']), e(E4['gb']) + ' (höchstens)', '€ 0', e(E4['t'])],
    ['Schenkung an Patenkind', 'Wert € 400.000, Grundstückswert € 280.000', e(E5['gr']), e(E5['gb']), '€ 0', e(E5['t'])],
    ['Kauf mit Befreiung (Antrag bis 30.6.2026)', 'Kaufpreis € 400.000, Kredit € 300.000', e(E6['gr']), e(E6['gb']), e(E6['pf']), e(E6['t'])],
    ['Villa an die Tochter übergeben', 'Wert € 900.000, Grundstückswert € 600.000, Einheitswert € 60.000', e(E7['gr']), e(E7['gb']), '€ 0', e(E7['t'])]]) + f'''
<p class="note">Alle Beträge aus diesem Rechner. Patenkinder zählen nicht zum Familienverband, darum volle Grundbuchgebühr.</p>
<p>Fall 3 zeigt, wie viel der Familientarif ausmacht. Hätte die Tochter das Haus von Fremden um € 450.000 gekauft, wären allein € 15.750 Grunderwerbsteuer und € 4.950 Grundbuch fällig gewesen. So sind es {e(E3['gr'])} und {e(E3['gb'])}, weil die Grundbuchgebühr vom dreifachen Einheitswert ({e(90000)}) berechnet wird.</p>
<p>Bei Fall 4 kennt der Sohn den Einheitswert nicht. Der Rechner zeigt dann die Obergrenze: 1,1 % von 30 % des Werts. Der echte Betrag ist oft niedriger, denn Einheitswerte sind alt und klein. Den Bescheid bekommen Sie vom Finanzamt oder er liegt bei den Unterlagen der Eltern.</p>
<p>Fall 6 ist der Rückblick auf die Gebührenbefreiung. Die Grunderwerbsteuer blieb auch damals voll, nur Grundbuch- und Pfandrechtsgebühr fielen bis € 500.000 weg. Ersparnis hier {e(D['gb'] + D['pf'])}.</p>

<h2 id="befreiung">Befreiung 2024 bis 2026: vorbei</h2>
<p>Von 1. Juli 2024 bis 30. Juni 2026 konnten Käufer von Wohneigentum die Grundbuch- und die Pfandrechtsgebühr sparen. Voraussetzung war ein entgeltlicher Erwerb nach dem 31. März 2024 und ein Eintragungsantrag, der in diesem Zeitraum beim Grundbuchsgericht einlangte. Befreit waren Beträge bis € 500.000. Lag die Bemessungsgrundlage über € 2 Mio., gab es gar keine Befreiung. Das BMF bezifferte die höchste Ersparnis mit € 11.500, das sind 1,1 % plus 1,2 % von je € 500.000.</p>
<p>Die Maßnahme war auf zwei Jahre befristet. Für Anträge ab 1. Juli 2026 gelten wieder die vollen 1,1 % und 1,2 %. Die Befreiung war an ein dringendes Wohnbedürfnis geknüpft (§ 25a Gerichtsgebührengesetz). Wer sie genutzt hat und die Wohnung bald wieder verkauft oder vermietet, sollte mit Notar oder Anwalt klären, ob die Gebühr nachzuzahlen ist. Die Grunderwerbsteuer war von der Befreiung nie erfasst.</p>

<h2 id="ablauf">Wann und wie zahlt man die Grunderwerbsteuer?</h2>
<p>Die Steuerschuld entsteht, sobald der Vertrag verbindlich ist, also meist mit der Unterschrift. In der Praxis rechnet der Notar oder Rechtsanwalt, der den Vertrag errichtet, die Steuer selbst aus („Selbstberechnung“) und meldet sie über FinanzOnline. Die selbst berechnete Steuer ist bis zum 15. des zweitfolgenden Monats ans Finanzamt zu zahlen. Ohne Selbstberechnung muss die Abgabenerklärung bis zum 15. des zweitfolgenden Monats nach dem Vertrag beim Finanzamt sein, dann kommt ein Bescheid.</p>
<p>Wer intern zahlt, regelt der Vertrag. Beim Kauf und bei der Schenkung sind gegenüber dem Finanzamt aber beide Vertragsparteien Steuerschuldner, egal was im Vertrag steht. Beim Erbe schuldet der Erwerber die Steuer.</p>

<h2 id="nebenkosten">Was sonst noch dazukommt</h2>
<p>Grunderwerbsteuer und Grundbuch sind nur ein Teil der Kaufnebenkosten. oesterreich.gv.at nennt für Notar oder Rechtsanwalt grob 1 bis 3 % des Kaufpreises (Vertrag, Treuhand, Beglaubigung). Die Maklerprovision darf beim Kauf höchstens 3 % betragen, plus 20 % Umsatzsteuer, und das für Käufer und Verkäufer je einzeln. Für jedes Grundbuchsgesuch fällt eine Eingabengebühr von € 85 an.</p>
<p>Rechnen Sie bei einem Kauf über Makler grob so: 3,5 % Steuer, 1,1 % Grundbuch, bis 3,6 % Makler mit Umsatzsteuer, 1 bis 3 % Notar, dazu 1,2 % vom Kredit. Bei € 400.000 Kaufpreis und € 300.000 Kredit sind das ohne Makler und Notar schon € 22.000.</p>

<h2 id="vergleich">Was ändert sich, wenn …</h2>
<p>… die Eltern verkaufen statt schenken? Am Steuersatz ändert das nichts, im Familienverband gilt beides als unentgeltlich und der Stufentarif greift.</p>
<p>… der Erwerb ein Betrieb mit Liegenschaft ist? Bei Übergabe eines Betriebs gibt es einen Freibetrag von € 900.000 (land- und forstwirtschaftlich € 365.000), wenn der Übergeber z. B. älter als 55 ist oder stirbt. Die Steuer ist dann zusätzlich mit 0,5 % des Grundstückswerts gedeckelt.</p>
<p>… es um land- und forstwirtschaftliche Flächen geht? Dort zählt der Einheitswert statt des Grundstückswerts. Im Familienverband sind es 2 % vom Einheitswert, sonst 3,5 %. Dieser Fall ist im Rechner nicht abgebildet.</p>
<p>… Sie in Deutschland kaufen? Dort legt jedes Bundesland einen eigenen Satz fest. Dafür gibt es einen <a href="/de/grunderwerbsteuer-rechner.html">eigenen Rechner für Deutschland</a>; die österreichischen Zahlen hier gelten dort nicht.</p>
'''

FAQ = [
    ('Wie hoch ist die Grunderwerbsteuer in Österreich 2026?',
     '3,5 % der Gegenleistung beim Kauf. Bei Schenkung, Erbschaft und im Familienverband gilt der Stufentarif auf den Grundstückswert: 0,5 % bis € 250.000, 2 % für die nächsten € 150.000, 3,5 % darüber.'),
    ('Wie viel Grunderwerbsteuer zahlt man bei € 400.000 Kaufpreis?',
     f'€ 14.000. Mit Grundbucheintragung (€ 4.400) und Pfandrecht für € 300.000 Kredit (€ 3.600) sind es zusammen € 22.000.'),
    ('Wie hoch ist die Grunderwerbsteuer bei Schenkung an Kinder?',
     f'Stufentarif vom Grundstückswert. Bei € 300.000 Grundstückswert sind das {e(stufe(300000))}, bei € 200.000 {e(stufe(200000))}. Es spielt keine Rolle, ob geschenkt oder verkauft wird.'),
    ('Wie viel Grunderwerbsteuer zahlt man bei einer Erbschaft?',
     f'Auch hier gilt der Stufentarif. Eine geerbte Wohnung mit € 180.000 Grundstückswert kostet {e(stufe(180000))}, ein Haus mit € 500.000 {e(stufe(500000))}.'),
    ('Gibt es 2026 noch die Befreiung von der Grundbuchgebühr?',
     'Nur für Anträge, die bis 30. Juni 2026 beim Grundbuchsgericht eingelangt sind. Seit 1. Juli 2026 zahlen Käufer wieder 1,1 % Grundbuch und 1,2 % Pfandrecht. Die Grunderwerbsteuer war nie befreit.'),
    ('Wann muss die Grunderwerbsteuer bezahlt werden?',
     'Bei Selbstberechnung durch Notar oder Anwalt bis zum 15. des zweitfolgenden Monats. Die Steuerschuld entsteht schon mit dem Vertrag.'),
    ('Ändert sich die Grunderwerbsteuer 2027?',
     'Im GrEStG in der Fassung ab 1. Jänner 2026 stehen dieselben Sätze wie bisher. Eine Änderung der Sätze für 2027 war am 19. Dezember 2026 im Gesetz nicht zu finden.'),
    ('Wie berechnet man die Grunderwerbsteuer in Österreich?',
     'Kauf: Kaufpreis mal 0,035. Familie, Schenkung, Erbe: Grundstückswert in Stufen, 0,5 % auf die ersten € 250.000, 2 % auf die nächsten € 150.000, 3,5 % auf den Rest.'),
    ('Wer zahlt die Grunderwerbsteuer, Käufer oder Verkäufer?',
     'Wer intern zahlt, steht im Vertrag. Gegenüber dem Finanzamt haften aber alle Vertragsparteien.'),
    ('Wie hoch ist die Grunderwerbsteuer bei Scheidung?',
     'Überträgt ein Ehegatte im Zusammenhang mit der Scheidung seinen Anteil an den anderen, gehört das zum Familienverband. Es gilt der Stufentarif auf den Grundstückswert, bei einem halben Anteil mit € 200.000 Grundstückswert also € 1.000.'),
    ('Zählt der Lebensgefährte zur Familie?',
     'Ja, wenn er mit Ihnen einen gemeinsamen Hauptwohnsitz hat oder hatte. Dann gilt der Stufentarif.'),
]

SRC = (f'<p class="note">Amtliche Quellen (geprüft am {CHK}): '
       '<a href="https://ris.bka.gv.at/Dokumente/Bundesnormen/NOR40269930/NOR40269930.pdf" rel="nofollow">RIS – § 7 GrEStG 1987 (Tarif)</a>; '
       '<a href="https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&amp;Gesetzesnummer=10004531" rel="nofollow">RIS – Grunderwerbsteuergesetz 1987</a>; '
       '<a href="https://www.usp.gv.at/themen/steuern-finanzen/weitere-steuern-und-abgaben/grunderwerbsteuer/" rel="nofollow">USP – Grunderwerbsteuer</a>; '
       '<a href="https://www.bmf.gv.at/themen/steuern/immobilien-grundstuecke/grunderwerbsteuer/bemessungsgrundlage.html" rel="nofollow">BMF – Bemessungsgrundlage</a>; '
       '<a href="https://www.bmf.gv.at/presse/pressemeldungen/2024/maerz/abschaffung-grundbuch-pfandrechtseintragung.html" rel="nofollow">BMF – Befreiung Grundbuch und Pfandrecht</a>; '
       '<a href="https://www.oesterreich.gv.at/de/themen/bauen_und_wohnen/grundstueckskauf_und_grundbuch/grundstueckskauf/Seite.200060.html" rel="nofollow">oesterreich.gv.at – Eintragung ins Grundbuch</a>; '
       '<a href="https://www.oesterreich.gv.at/de/themen/bauen_und_wohnen/wohnen/8/Seite.210150.html" rel="nofollow">oesterreich.gv.at – Nebenkosten beim Kauf</a>; '
       '<a href="https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&amp;Gesetzesnummer=10002667" rel="nofollow">RIS – Gerichtsgebührengesetz (§§ 25a, 26a, TP 9)</a>. '
       'Beispiele mit diesem Rechner berechnet. Unverbindliche Schätzung, keine Steuer- oder Rechtsberatung.</p>')

ART += '<h2 id="faq" style="margin-top:22px">Häufige Fragen</h2>' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + SRC

TITLE = 'Grunderwerbsteuer Österreich 2026 Rechner: 3,5 % oder Stufentarif'
DESC = 'Grunderwerbsteuer Österreich berechnen: 3,5 % beim Kauf, Stufentarif 0,5/2/3,5 % bei Schenkung, Erbe und Familie, dazu Grundbuch 1,1 % und Pfandrecht 1,2 %.'

if __name__ == '__main__':
    out = build(P, TITLE, DESC, ART, FAQ, form=form, calc=calc_js)
    add_top(out, [('Von', 'Redaktion Hong Life Calculators'), ('Geprüft am', CHK), ('Quellen', 'RIS, BMF, USP, oesterreich.gv.at')],
            [('form', 'Rechner'), ('wieviel', 'Wie viel zahlt man?'), ('formel', 'So wird gerechnet'), ('familie', 'Schenkung, Erbe, Familie'),
             ('beispiele', 'Sieben Fälle'), ('befreiung', 'Befreiung 2024–2026'), ('ablauf', 'Wann zahlen?'),
             ('nebenkosten', 'Weitere Nebenkosten'), ('vergleich', 'Was ändert sich, wenn …'), ('faq', 'Häufige Fragen')],
            'Auf dieser Seite', views=('#ex-table', 'de'))
    print(out, len(TITLE), len(DESC))
    for k, v in [('D', D), ('E1', E1), ('E2', E2), ('E3', E3), ('E4', E4), ('E5', E5), ('E6', E6), ('E7', E7)]:
        print(k, {a: round(b, 2) for a, b in v.items()})
    print('Z', Z1, Z2, ZS)
