"""Deutschland – Elterngeld-Rechner, angereichert am 12.12.2026.
Beispiele mit der Formel dieses Rechners berechnet (in Python nachgebaut: rate(), eg(), egnetto()).

Rechner korrigiert / erweitert (Input-IDs n, m, g, mz bleiben):
- Ersatzrate-Logik (Math.floor je volle 2 €) war richtig und stimmt mit Richtlinien zum BEEG 2.2.1/2.2.2 überein
  (Beispiel dort: 389 € -> 97,5 %) und mit Familienportal (998 € -> 67,1 %, 1.238 € -> 65,1 %).
- Fehlte: Teilzeit-Einkommen nach der Geburt (§ 2 Abs. 3 BEEG, Deckel 2.770 €) und der ElterngeldPlus-Deckel
  (§ 4a: höchstens die Hälfte des Basiselterngelds ohne Einkommen). Vorher war ElterngeldPlus einfach e/2 – mit
  Teilzeit falsch (Familienportal-Beispiel 2.000 € vor / 1.200 € nach: Plus 520 €, nicht 260 €). Neues Feld #tz.
- Geschwisterbonus und Mehrlingszuschlag beim ElterngeldPlus jetzt nach § 4a halbiert gerechnet (37,50 € / 150 €),
  vorher ergab e/2 dasselbe nur ohne Teilzeit.
- Neu: Brutto-Modus (#art, #b, #kl, #kist, #sv, #ki): Elterngeld-Netto = Brutto − 102,50 € (1/12 von 1.230 €)
  − Lohnsteuer/Soli/KiSt 8 % nach Tarif 2026 (für Geburten 2027 maßgeblich, § 2e: PAP vom 1.1. des Vorjahres)
  mit Vorsorgepauschale § 39b Abs. 2 S. 5 Nr. 3 a–c und e EStG (= Formel in /de/de.js netto()), − 21 % pauschal
  vom vollen Brutto (Richtlinien 2c.1.4.0.3: kein Abzug des Pauschbetrags in der SV-Bemessungsgrundlage).
- Mindestwert der Monate 0, Monate ganzzahlig.

Offizielle Quellen, geprüft am 12.12.2026:
- gesetze-im-internet.de BEEG (zuletzt geändert 22.12.2025): § 1 Abs. 8 (175.000 €), § 2 Abs. 1–4 (67 %, 0,1 Punkte je 2 €
  unter 1.000 € bis 100 %, über 1.200 € bis 65 %, Deckel 2.770 €, max. 1.800 €, min. 300 €), § 2a (10 %, min. 75 €;
  2 Kinder unter 3 / 3 unter 6; Mehrlinge +300 €), § 2b (12 Kalendermonate, ausgeklammerte Monate), § 2c (Pauschbetrag 1/12,
  sonstige Bezüge raus), § 2e (PAP Vorjahr, KiSt 8 %, Teilbeträge a–c, e), § 2f (9/10/2 %), § 3 (Anrechnung
  Mutterschaftsleistungen, 300 €-Freibetrag gilt nicht dafür), § 4 (14 Monate, 12 + 2, max. 12 je Elternteil, mind. 2,
  gleichzeitig Basis nur in einem der ersten 12 Lebensmonate + Ausnahmen), § 4a (Plus-Deckel, halbierte Beträge),
  § 4b (24–32 Std., 2–4 Monate), § 7 (3 Monate rückwirkend).
- gesetze-im-internet.de § 39b EStG (Teilbeträge a–e, 1.900 €).
- familienportal.de FAQs „Wie viel Elterngeld kann ich bekommen?“, „Wie wird das Elterngeld-Netto berechnet?“,
  „Kann ich Elterngeld und Mutterschaftsleistungen bekommen?“ (Beispiele 2.000/1.200 -> 520 €, 3.200/1.570 -> 780 €).
- Richtlinien zum BEEG (BMBFSFJ, Stand 07/2026), 2.2.1, 2c.1.4.0, 2c.1.4.0.3.
- finanzamt.nrw.de: Elterngeld steuerfrei, Progressionsvorbehalt, Erklärungspflicht über 410 €.
Ausgelassen (heute nicht verifiziert): Grenzen für Minijob/Übergangsbereich 2026 und deren Abzugssätze, Regel zur
maßgeblichen Steuerklasse bei Wechsel (§ 2c Abs. 3 im Detail), Faktorverfahren, Selbstständige (§ 2d), genaue Zahlen
für Frühgeburten-Zusatzmonate je Woche, Bearbeitungszeiten der Elterngeldstellen.
"""
import sys, math; sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/de/elterngeld-rechner.html'
CHK = '12. Dezember 2026'


# ---- Nachbau der Rechnerformel ----
def est(z):
    z = math.floor(max(0, z))
    if z <= 12348: t = 0
    elif z <= 17799: y = (z - 12348) / 1e4; t = (914.51 * y + 1400) * y
    elif z <= 69878: x = (z - 17799) / 1e4; t = (173.10 * x + 2397) * x + 1034.87
    elif z <= 277825: t = .42 * z - 11135.63
    else: t = .45 * z - 19470.38
    return math.floor(t)


def soli(l, j):
    fg = 40700 if j else 20350
    return 0 if l <= fg else min(l * .055, (l - fg) * .119)


def egnetto(B, kl='1', kist=False, sv=True, ki=0):
    A = B * 12
    if sv:
        rvB = min(A, 101400); kvB = min(A, 69750); rv = rvB * .186 / 2; av = rvB * .026 / 2
        pv = kvB * .036 / 2
        if ki == 0: pv += kvB * .006
        elif ki >= 2: pv -= kvB * .0025 * min(4, ki - 1)
        kvpv = kvB * (.14 / 2 + .029 / 2) + pv; vsp = rv + max(kvpv, min(1900, kvpv + av))
    else:
        vsp = 0
    zve = A - 1230 - 36 - vsp
    if kl == '2': zve -= 4260
    l = 2 * est(max(0, zve) / 2) if kl == '3' else est(zve)
    so = soli(l, kl == '3'); k = l * .08 if kist else 0
    sva = B * .21 if sv else 0
    return dict(B=B, l=l / 12, so=so / 12, k=k / 12, sva=sva, n=max(0, B - 102.5 - (l + so + k) / 12 - sva))


def rate(n):
    q = .67
    if n < 1000: q = min(1, .67 + math.floor((1000 - n) / 2) * .001)
    elif n > 1200: q = max(.65, .67 - math.floor((n - 1200) / 2) * .001)
    return q


def eg(N, tz=0, g=False, mz=0):
    q = rate(N); cap = min(N, 2770); diff = max(0, cap - tz)
    e0 = min(1800, max(300, cap * q))
    eb = min(1800, max(300, diff * q)); ep = max(150, min(diff * q, e0 / 2))
    if g: eb += max(75, eb * .1); ep += max(37.5, ep * .1)
    eb += 300 * mz; ep += 150 * mz
    return q, eb, ep


def e(x, d=0):
    s = f"{x:,.{d}f}".replace(',', 'X').replace('.', ',').replace('X', '.')
    return s + ' €'


def p(q):
    return f"{q * 100:.1f}".replace('.', ',') + ' %'


# ---- Beispiele ----
NET = [500, 800, 1000, 1200, 1500, 1800, 2000, 2200, 2500, 2770, 3500]
net_rows = []
for N in NET:
    q, b, pl = eg(N)
    net_rows.append([e(N), p(q), '<b>' + e(b, 2) + '</b>', e(pl, 2), e(b * 12), e(pl * 24)])
assert eg(2200)[1] == 1430 and eg(800)[1] == 616 and abs(eg(389)[0] - .975) < 1e-9
assert abs(eg(998)[0] - .671) < 1e-9 and abs(eg(1238)[0] - .651) < 1e-9
assert eg(2000, 1200)[2] == 520 and eg(3200, 1570)[1] == 780 and eg(2000, 500)[2] == 650

BRU = [2200, 2500, 3000, 3500, 4000, 4500, 5000, 6000]
bru_rows = []
for B in BRU:
    r = egnetto(B); q, b, pl = eg(r['n'])
    bru_rows.append([e(B), e(r['l'], 2), e(r['sva'], 2), e(r['n'], 2), '<b>' + e(b, 2) + '</b>', e(pl, 2)])
R35 = egnetto(3500); EB35 = eg(R35['n'])[1]
# Kreuzcheck gegen den Live-Rechner (Playwright): 3.500 € brutto, StKl I, ohne KiSt, GKV, kinderlos
assert abs(R35['n'] - 2257.0) < 0.01 and abs(EB35 - 1467.05) < 0.01
R35k = egnetto(3500, kist=True); R35_3 = egnetto(3500, '3'); R35_2 = egnetto(3500, '2'); R35_b = egnetto(3500, sv=False)
# Brutto, ab dem der Höchstbetrag erreicht wird (StKl I, kinderlos)
bmax = next(B for B in range(3000, 6000) if egnetto(B)['n'] >= 2770)

TZ = eg(2500, 1200); TZ0 = eg(2500)
TW = eg(2000, mz=1)
GB = eg(600, g=True); GB0 = eg(600)
GB2 = eg(2200, g=True)

form = '''<form class="card" id="form" onsubmit="return false"><h2>Ihre Angaben</h2><label class="f"><span>Was kennen Sie?</span><select id="art"><option value="n" selected>Elterngeld-Netto pro Monat</option><option value="b">Bruttogehalt pro Monat (Geburt 2027)</option></select></label><label class="f" id="wn"><span>Elterngeld-Netto pro Monat vor der Geburt</span><input id="n" inputmode="decimal" value="2.200"><small>Durchschnitt der 12 Kalendermonate vor dem Geburtsmonat. Kennen Sie es nicht, wählen Sie oben „Bruttogehalt“.</small></label><label class="f" id="wb" style="display:none"><span>Bruttogehalt pro Monat vor der Geburt</span><input id="b" inputmode="decimal" value="3.500"><small>Nur laufender Lohn, ohne Weihnachts- und Urlaubsgeld.</small></label><label class="f" id="wkl" style="display:none"><span>Steuerklasse</span><select id="kl"><option value="1" selected>I oder IV (ohne Faktor)</option><option value="2">II (alleinerziehend)</option><option value="3">III</option></select><small>Steuerklasse V/VI und das Faktorverfahren rechnet dieser Rechner nicht.</small></label><label class="f" id="wsv" style="display:none"><span>Sozialversicherung</span><select id="sv"><option value="1" selected>gesetzlich pflichtversichert (21 % Pauschale)</option><option value="0">Beamtin/Beamter, privat versichert (0 %)</option></select></label><label class="f" id="wki" style="display:none"><span>Kinder, die schon da sind</span><select id="ki"><option value="0" selected>keine (Zuschlag für Kinderlose)</option><option value="1">1</option><option value="2">2</option><option value="3">3 oder mehr</option></select></label><label class="chk" id="wkist" style="display:none"><input type="checkbox" id="kist"> Kirchensteuerpflichtig (Pauschale 8 %)</label><label class="f"><span>Teilzeit nach der Geburt: Einkommen pro Monat</span><input id="tz" inputmode="decimal" value="0"><small>0, wenn Sie nicht arbeiten. Gleiche Art wie oben (netto bzw. brutto).</small></label><label class="f"><span>Monate Basiselterngeld (Sie allein, meist bis 12)</span><input id="m" inputmode="decimal" value="12"></label><label class="chk"><input type="checkbox" id="g"> Geschwisterbonus (z. B. weiteres Kind unter 3 Jahren)</label><label class="f"><span>Mehrlinge: weitere Kinder (Zwillinge = 1)</span><input id="mz" inputmode="decimal" value="0"></label></form>'''

calc = r'''function calc(){const isB=$('art').value==='b';['wb','wkl','wsv','wki','wkist'].forEach(i=>{$(i).style.display=isB?'':'none'});$('wn').style.display=isB?'none':'';
 const EN=B=>{if(B<=0)return {l:0,so:0,k:0,sva:0,n:0};const A=B*12,sv=$('sv').value==='1',ki=+$('ki').value,kl=$('kl').value;let vsp=0;
  if(sv){const rvB=Math.min(A,T.bbgRV),kvB=Math.min(A,T.bbgKV),rv=rvB*T.rv/2,av=rvB*T.av/2;let pv=kvB*T.pv/2;if(ki===0)pv+=kvB*T.pvKinderlos;else if(ki>=2)pv-=kvB*.0025*Math.min(4,ki-1);
   const kvpv=kvB*(T.kvErm/2+T.zusatz/2)+pv;vsp=rv+Math.max(kvpv,Math.min(1900,kvpv+av))}
  let zve=A-T.wkp-T.sap-vsp;if(kl==='2')zve-=T.alleinerz;const l=kl==='3'?TX.estSplit(Math.max(0,zve)):TX.est(zve),so=TX.soli(l,kl==='3'),k=$('kist').checked?l*.08:0,sva=sv?B*.21:0;
  return {l:l/12,so:so/12,k:k/12,sva,n:Math.max(0,B-102.5-(l+so+k)/12-sva)}};
 let N,pre=[];
 if(isB){const B=num('b'),r=EN(B);N=r.n;pre=[['Brutto pro Monat',eur2(B)],['− 1/12 Arbeitnehmer-Pauschbetrag',eur2(-102.5),'neg'],['− Lohnsteuer (Tarif 2026)',eur2(-r.l),'neg'],['− Solidaritätszuschlag',eur2(-r.so),'neg'],['− Kirchensteuer (8 %)',eur2(-r.k),'neg'],['− Sozialabgaben pauschal ('+($('sv').value==='1'?'21':'0')+' % vom Brutto)',eur2(-r.sva),'neg'],['= Elterngeld-Netto',eur2(N),'t']]}
 else N=num('n');
 const tz=Math.max(0,isB?EN(num('tz')).n:num('tz'));
 let q=.67;if(N<1000)q=Math.min(1,.67+Math.floor((1000-N)/2)*.001);else if(N>1200)q=Math.max(.65,.67-Math.floor((N-1200)/2)*.001);
 const cap=Math.min(N,2770),diff=Math.max(0,cap-tz),e0=Math.min(1800,Math.max(300,cap*q));
 let e=Math.min(1800,Math.max(300,diff*q)),ep=Math.max(150,Math.min(diff*q,e0/2));
 if($('g').checked){e+=Math.max(75,e*.1);ep+=Math.max(37.5,ep*.1)}
 const mz=Math.max(0,Math.floor(num('mz')));e+=300*mz;ep+=150*mz;const m=Math.max(0,Math.min(14,Math.round(num('m'))));
 const rows=pre.concat([['Berücksichtigtes Netto vor der Geburt'+(N>2770?' (Deckel 2.770 €)':''),eur2(cap)]]).concat(tz>0?[['Netto aus Teilzeit nach der Geburt',eur2(tz)],['Wegfallendes Einkommen',eur2(diff)]]:[]).concat([['Basiselterngeld gesamt ('+m+' Monate)',eur(e*m)],['ElterngeldPlus pro Monat',eur2(ep)],['ElterngeldPlus gesamt ('+(2*m)+' Monate)',eur(ep*2*m)],['Partnerschaftsbonus pro Monat (bei 24–32 Std./Woche)',eur2(ep)],['Einkommensgrenze (zu versteuerndes Einkommen, Paare zusammen)','175.000 €']]);
 return big('Basiselterngeld pro Monat',eur2(e),'Ersatzrate '+pc(q,1)+(tz>0?' auf das wegfallende Einkommen':''))+kv(rows)+'<p class="note">Mutterschaftsgeld und Arbeitgeberzuschuss werden voll angerechnet. Den verbindlichen Betrag nennt nur der Bescheid Ihrer Elterngeldstelle.</p>'}'''

FAQ = [
    ("Wie viel Elterngeld bekomme ich bei 2.200 € netto?",
     "Bei 2.200 € Elterngeld-Netto gibt es <b>1.430 €</b> Basiselterngeld im Monat (65 %). Über 12 Monate sind das 17.160 €. Als ElterngeldPlus wären es 715 € im Monat, dafür doppelt so lange."),
    ("Wie hoch ist das Elterngeld bei 3.000 € brutto?",
     f"Bei 3.000 € brutto, Steuerklasse I, ohne Kirchensteuer und gesetzlich versichert, liegt das Elterngeld-Netto bei rund {e(egnetto(3000)['n'])}. Daraus werden etwa <b>{e(eg(egnetto(3000)['n'])[1])}</b> Basiselterngeld im Monat. Das Elterngeld-Netto ist kleiner als Ihr Netto auf dem Lohnzettel, weil die Elterngeldstelle mit Pauschalen rechnet."),
    ("Was ist das Elterngeld-Netto?",
     "Ein gerechnetes Netto nur für das Elterngeld. Die Elterngeldstelle nimmt Ihr laufendes Brutto aus den 12 Monaten vor dem Geburtsmonat, zieht 102,50 € Pauschbetrag ab, dazu Lohnsteuer, Soli und gegebenenfalls 8 % Kirchensteuer nach Ihrer Steuerklasse und pauschal 21 % für die Sozialversicherung. Ihre echten Abzüge auf dem Lohnzettel spielen keine Rolle."),
    ("Ab welchem Einkommen bekommt man den Höchstsatz von 1.800 €?",
     f"Ab 2.770 € Elterngeld-Netto. Mehr zählt nicht. Mit Steuerklasse I ohne Kirchensteuer ist das bei etwa {e(bmax)} brutto im Monat erreicht. Wer mehr verdient, bekommt trotzdem 1.800 €, solange das zu versteuernde Einkommen nicht über 175.000 € liegt."),
    ("Wie viel Elterngeld bekommt man ohne Einkommen?",
     "Den Mindestbetrag: 300 € Basiselterngeld oder 150 € ElterngeldPlus im Monat. Das gilt auch für Studierende, Hausfrauen und Hausmänner. Für Zwillinge kommen 300 € dazu, mit älterem Geschwisterkind unter 3 Jahren mindestens 75 €."),
    ("Wie lange gibt es Elterngeld?",
     "Zusammen 12 Monate Basiselterngeld, 14 Monate, wenn beide Eltern mindestens zwei Monate nehmen. Ein Elternteil allein kann höchstens 12 Monate bekommen, Alleinerziehende unter bestimmten Bedingungen alle 14. Ein Monat Basiselterngeld lässt sich in zwei Monate ElterngeldPlus tauschen."),
    ("Dürfen beide Eltern gleichzeitig Elterngeld bekommen?",
     "Basiselterngeld gleichzeitig nur in einem einzigen der ersten 12 Lebensmonate. Ausnahmen gibt es bei Mehrlingen, Frühgeburten, einem Kind mit Behinderung und wenn der Geschwisterbonus greift. ElterngeldPlus und Partnerschaftsbonus dürfen Sie parallel beziehen."),
    ("Wird Elterngeld versteuert?",
     "Elterngeld ist steuerfrei, unterliegt aber dem Progressionsvorbehalt. Es erhöht den Steuersatz auf Ihr übriges Einkommen. Bei mehr als 410 € solcher Leistungen im Jahr müssen Sie eine Steuererklärung abgeben. Legen Sie lieber etwas für eine mögliche Nachzahlung zurück."),
    ("Wer bekommt wegen der Einkommensgrenze kein Elterngeld?",
     "Für Kinder, die ab dem 1. April 2025 geboren sind, entfällt der Anspruch, wenn das zu versteuernde Einkommen im letzten Jahr vor der Geburt über 175.000 € lag. Bei Paaren zählt das gemeinsame Einkommen. Gemeint ist das zu versteuernde Einkommen aus dem Steuerbescheid, nicht das Brutto."),
    ("Wie weit rückwirkend wird Elterngeld gezahlt?",
     "Nur für die letzten drei Lebensmonate vor dem Monat, in dem der Antrag bei der Elterngeldstelle eingeht. Wer nach der Geburt vier Monate wartet, verliert also bares Geld. Stellen Sie den Antrag am besten in den ersten Wochen."),
]

summary = ('<p><b>Kurz gesagt:</b> Elterngeld ersetzt 2026 in der Regel <b>65 bis 67 %</b> des Elterngeld-Nettos aus den 12 Monaten vor '
           'der Geburt, mindestens 300 € und höchstens 1.800 € im Monat Basiselterngeld. Bei 2.200 € Elterngeld-Netto sind das '
           '<b>1.430 €</b> im Monat. Unter 1.000 € steigt der Satz bis auf 100 %; ElterngeldPlus ist halb so hoch und läuft doppelt so lange.</p>')

art = summary + f'''
<h2 id="tabelle">Elterngeld-Tabelle: so viel bei welchem Netto</h2>
<p>Alle Zahlen kommen aus dem Rechner oben, ohne Teilzeit nach der Geburt, ohne Geschwisterbonus und ohne Zwillinge. „Netto“ heißt hier immer Elterngeld-Netto, also das Netto, das die Elterngeldstelle selbst ausrechnet.</p>
<div id="ex-table">{table(['Elterngeld-Netto', 'Ersatzrate', 'Basiselterngeld / Monat', 'ElterngeldPlus / Monat', '12 Monate Basis', '24 Monate Plus'], net_rows)}</div>
<p>Zwei Dinge fallen auf. Bei kleinen Einkommen ist der Satz höher: Wer 800 € hatte, bekommt 77 %, also 616 €. Und ab 2.770 € ist Schluss. Ob Sie vorher 2.800 € oder 4.000 € netto hatten, macht für das Elterngeld keinen Unterschied mehr.</p>
<p>Ohne Teilzeit bringen 24 Monate ElterngeldPlus genau so viel Geld wie 12 Monate Basiselterngeld. Sie strecken es nur. Interessant wird ElterngeldPlus erst, wenn Sie nach der Geburt wieder etwas arbeiten. Dazu weiter unten mehr.</p>

<h2 id="brutto">Vom Brutto zum Elterngeld-Netto</h2>
<p>Ihr Netto auf dem Lohnzettel ist nicht die Grundlage. Die Elterngeldstelle schaut sich Ihre Gehaltsabrechnungen der 12 Kalendermonate vor dem Geburtsmonat an und rechnet mit festen Pauschalen neu. Ein Beispiel mit 3.500 € brutto im Monat, Steuerklasse I, ohne Kirchensteuer, gesetzlich versichert, noch ohne Kind, Geburt im Jahr 2027:</p>
<ol>
<li>Brutto: 3.500 €. Weihnachtsgeld, Urlaubsgeld und andere Einmalzahlungen zählen nicht mit.</li>
<li>Minus ein Zwölftel des Arbeitnehmer-Pauschbetrags: 1.230 € ÷ 12 = 102,50 €.</li>
<li>Minus Lohnsteuer nach dem Tarif, der am 1. Januar des Vorjahres galt. Für eine Geburt 2027 ist das der Tarif 2026: {e(R35['l'], 2)}. Soli fällt bei diesem Gehalt nicht an.</li>
<li>Minus 21 % Sozialabgaben vom vollen Brutto: 9 % Kranken- und Pflegeversicherung, 10 % Rente, 2 % Arbeitslosenversicherung. Das sind {e(R35['sva'], 2)}.</li>
<li>Ergebnis: <b>{e(R35['n'], 2)}</b> Elterngeld-Netto. Davon 65 % = <b>{e(EB35, 2)}</b> Basiselterngeld im Monat.</li>
</ol>
<p>Der Pauschbetrag wird nur von der Basis für die Steuer abgezogen, nicht von der Basis für die 21 %. So steht es ausdrücklich in den Richtlinien zum BEEG. Wer die 102,50 € auch dort abzieht, kommt rund 14 € Elterngeld zu hoch heraus.</p>
<p>Weitere Bruttogehälter, gleiche Annahmen:</p>
{table(['Brutto / Monat', 'Lohnsteuer', 'Sozialabgaben 21 %', 'Elterngeld-Netto', 'Basiselterngeld', 'ElterngeldPlus'], bru_rows)}
<p>Bei Steuerklasse III wäre das Elterngeld-Netto bei 3.500 € brutto {e(R35_3['n'], 2)} und das Basiselterngeld {e(eg(R35_3['n'])[1], 2)}. Mit Steuerklasse II sind es {e(eg(R35_2['n'])[1], 2)}. Kirchensteuer kostet in diesem Beispiel {e(EB35 - eg(R35k['n'])[1], 2)} Elterngeld im Monat. Beamtinnen und Beamte mit privater Krankenversicherung haben keine 21 % Abzug; bei 3.500 € brutto kommen sie auf {e(R35_b['n'], 2)} Elterngeld-Netto und damit schon auf den Höchstbetrag von 1.800 €.</p>

<h2 id="regeln">Die Regeln 2026 auf einen Blick</h2>
{table(['Regel', 'Wert', 'Gesetz'], [
    ['Ersatzrate', '67 %; über 1.200 € Netto sinkt sie je volle 2 € um 0,1 Punkte bis 65 %', '§ 2 BEEG'],
    ['Geringverdiener', 'unter 1.000 € steigt sie je volle 2 € um 0,1 Punkte, bis 100 % (bei 340 €)', '§ 2 BEEG'],
    ['Höchstes berücksichtigtes Netto', '2.770 €', '§ 2 Abs. 3 BEEG'],
    ['Basiselterngeld', 'mindestens 300 €, höchstens 1.800 €', '§ 2 BEEG'],
    ['ElterngeldPlus', 'höchstens die Hälfte des Basiselterngelds ohne Einkommen; mindestens 150 €, höchstens 900 €', '§ 4a BEEG'],
    ['Geschwisterbonus', '+10 %, mindestens 75 € (Plus: 37,50 €)', '§ 2a BEEG'],
    ['Mehrlingszuschlag', '+300 € je weiteres Kind (Plus: 150 €)', '§ 2a BEEG'],
    ['Pauschalen fürs Netto', '102,50 € Pauschbetrag; 9 % + 10 % + 2 % = 21 % Sozialabgaben; Kirchensteuer 8 %', '§§ 2c, 2e, 2f BEEG'],
    ['Bezugsdauer', '12 Monate Basis, mit Partnermonaten 14; höchstens 12 je Elternteil', '§ 4 BEEG'],
    ['Gleichzeitiger Bezug', 'Basiselterngeld nur in einem der ersten 12 Lebensmonate', '§ 4 Abs. 6 BEEG'],
    ['Partnerschaftsbonus', '2 bis 4 Monate je Elternteil, beide 24 bis 32 Stunden pro Woche', '§ 4b BEEG'],
    ['Einkommensgrenze', '175.000 € zu versteuerndes Einkommen (Geburten ab 1.4.2025)', '§ 1 Abs. 8 BEEG'],
    ['Rückwirkend', 'höchstens 3 Lebensmonate vor dem Antragsmonat', '§ 7 BEEG'],
])}
<p>Die Ersatzrate wird nur in ganzen 2-Euro-Schritten geändert. 998 € ergeben 67,1 %, 999 € dagegen noch 67,0 %. Das klingt kleinlich, ändert aber nur Cent-Beträge.</p>

<h2 id="beispiele">Vier Familien, vier Rechnungen</h2>
<h3>Teilzeit nach der Geburt</h3>
<p>Jana hatte 2.500 € Elterngeld-Netto. Ab dem dritten Monat arbeitet sie 20 Stunden und kommt auf 1.200 € Elterngeld-Netto. Ersetzt wird nur, was wegfällt: 1.300 €. Davon 65 % sind {e(TZ[1])} Basiselterngeld. Als ElterngeldPlus bekommt sie {e(TZ[2], 2)}, denn der Deckel liegt bei der Hälfte von {e(TZ0[1])}. Fast derselbe Monatsbetrag, aber doppelt so viele Monate. Für Jana ist ElterngeldPlus klar die bessere Wahl.</p>
<h3>Zwillinge</h3>
<p>Murat und Lea bekommen Zwillinge. Lea hatte 2.000 € Elterngeld-Netto. Sie erhält 1.300 € plus 300 € Mehrlingszuschlag, also <b>{e(TW[1])}</b> im Monat. Als ElterngeldPlus wären es {e(TW[2])}. Bei Zwillingen dürfen beide Eltern auch länger als einen Monat gleichzeitig Basiselterngeld beziehen.</p>
<h3>Kleines Einkommen und ein Geschwisterkind</h3>
<p>Sven hatte mit seinem Teilzeitjob 600 € Elterngeld-Netto. Seine Ersatzrate steigt auf {p(GB0[0])}, das ergibt {e(GB0[1])}. Das ältere Kind ist zwei Jahre alt, also gibt es den Geschwisterbonus. 10 % wären nur 52,20 €, deshalb greift das Minimum von 75 €. Zusammen: <b>{e(GB[1])}</b>. Bei 2.200 € Netto hätte der Bonus dagegen {e(GB2[1] - 1430)} betragen.</p>
<h3>Paar teilt sich 14 Monate</h3>
<p>Nina (2.200 € Netto) nimmt 12 Monate, Tom (3.000 € Netto) die zwei Partnermonate. Nina stehen rechnerisch 12 × 1.430 € = 17.160 € zu, Tom 2 × 1.800 € = 3.600 €. In der Praxis bekommt Nina in den ersten etwa zwei Lebensmonaten kaum Elterngeld, weil Mutterschaftsgeld und Arbeitgeberzuschuss voll angerechnet werden. Diese Monate zählen trotzdem als ihre Basiselterngeld-Monate. Wollen beide eine Zeit lang zusammen zu Hause sein, geht das mit Basiselterngeld nur für einen Monat innerhalb der ersten 12 Lebensmonate. Für längere gemeinsame Zeit müssen sie auf ElterngeldPlus ausweichen.</p>

<h2 id="plus">Basiselterngeld oder ElterngeldPlus?</h2>
<p>Wenn Sie nach der Geburt gar nicht arbeiten, ist es fast egal: gleiche Summe, nur anders verteilt. Mit ElterngeldPlus haben Sie länger einen kleinen Betrag, mit Basiselterngeld schneller viel. Wenn das Haushaltsgeld knapp ist, sind die vollen Monate oft angenehmer.</p>
<p>Wer in Teilzeit zurückkommt, sollte fast immer ElterngeldPlus rechnen lassen. Beim Basiselterngeld zieht der Teilzeitlohn das Elterngeld stark nach unten, beim ElterngeldPlus oft kaum, weil der Deckel bei der Hälfte liegt. Sie können beides mischen, zum Beispiel die ersten Monate Basis und danach Plus. Bis zum 14. Lebensmonat gibt es Basiselterngeld, ElterngeldPlus bis zum 32. Lebensmonat, wenn ab dem 15. Monat ohne Lücke mindestens ein Elternteil Elterngeld bezieht.</p>
<p>Der Partnerschaftsbonus ist eine Belohnung dafür, dass beide gleichzeitig in Teilzeit arbeiten, 24 bis 32 Stunden pro Woche. Jeder bekommt dann 2 bis 4 zusätzliche Monate in Höhe von ElterngeldPlus. Beide müssen die Stundengrenze in jedem dieser Monate einhalten, und die Bonusmonate müssen mindestens zwei Monate am Stück laufen.</p>

<h2 id="fallen">Wo die Elterngeldstelle anders rechnet als Sie</h2>
<ul>
<li><b>Bemessungszeitraum:</b> Es sind die 12 Kalendermonate vor dem Geburtsmonat. Monate im Mutterschutz, Monate mit Elterngeld für ein älteres Kind (bis zu dessen 14. Lebensmonat) und Monate mit einer Krankheit wegen der Schwangerschaft werden übersprungen. Dann rutscht der Zeitraum weiter zurück.</li>
<li><b>Einmalzahlungen:</b> Was bei der Lohnsteuer als sonstiger Bezug behandelt wird, etwa Weihnachtsgeld oder ein Jahresbonus, bleibt draußen.</li>
<li><b>Mutterschaftsleistungen:</b> Mutterschaftsgeld der Krankenkasse und der Zuschuss des Arbeitgebers werden voll angerechnet, auch der 300-€-Sockel ist hier nicht geschützt. Die einmaligen 210 € des Bundesamts für Soziale Sicherung zählen nicht.</li>
<li><b>Lohnersatz vor der Geburt:</b> Krankengeld oder Arbeitslosengeld I erhöhen das Elterngeld-Netto nicht.</li>
<li><b>Selbstständige:</b> Bei ihnen zählt meist das letzte abgeschlossene Steuerjahr vor der Geburt. Dafür ist dieser Rechner nur grob geeignet.</li>
</ul>
<p>Ein Tipp aus der Praxis: Heben Sie die Lohnabrechnungen der letzten 12 Monate gut auf. Die Elterngeldstelle geht davon aus, dass sie stimmen, und rechnet direkt damit.</p>

<h2 id="steuer">Steuern und Antrag</h2>
<p>Elterngeld selbst ist steuerfrei. Es macht aber den Steuersatz auf Ihr übriges Einkommen höher; das nennt man Progressionsvorbehalt. Das Finanzamt rechnet so, als hätten Sie mehr verdient, und wendet den höheren Satz nur auf Ihr steuerpflichtiges Einkommen an. Wer im Jahr mehr als 410 € Elterngeld oder ähnliche Leistungen bekommen hat, muss eine Steuererklärung machen. Die Elterngeldstelle meldet die Beträge selbst an das Finanzamt.</p>
<p>Den Antrag stellen Sie bei der Elterngeldstelle Ihres Bundeslands, schriftlich oder online. Darin legen Sie für jeden Monat fest, ob Sie Basiselterngeld, ElterngeldPlus oder Partnerschaftsbonus wollen. Rückwirkend gibt es höchstens drei Lebensmonate.</p>

<h2 id="faq" style="margin-top:22px">Häufige Fragen</h2>
''' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + f'''
<p class="note">Quellen (geprüft am {CHK}): <a href="https://www.gesetze-im-internet.de/beeg/BJNR274810006.html" rel="nofollow">Bundeselterngeld- und Elternzeitgesetz (BEEG), §§ 1–4c</a>; <a href="https://www.gesetze-im-internet.de/beeg/__2.html" rel="nofollow">§ 2 BEEG – Höhe</a>; <a href="https://www.gesetze-im-internet.de/beeg/__2a.html" rel="nofollow">§ 2a – Geschwisterbonus, Mehrlinge</a>; <a href="https://www.gesetze-im-internet.de/beeg/__2b.html" rel="nofollow">§ 2b – Bemessungszeitraum</a>; <a href="https://www.gesetze-im-internet.de/beeg/__2c.html" rel="nofollow">§ 2c</a>, <a href="https://www.gesetze-im-internet.de/beeg/__2e.html" rel="nofollow">§ 2e</a>, <a href="https://www.gesetze-im-internet.de/beeg/__2f.html" rel="nofollow">§ 2f – Abzüge</a>; <a href="https://www.gesetze-im-internet.de/beeg/__3.html" rel="nofollow">§ 3 – Anrechnung</a>; <a href="https://www.gesetze-im-internet.de/beeg/__4.html" rel="nofollow">§ 4 – Bezugsdauer</a>; <a href="https://www.gesetze-im-internet.de/beeg/__4a.html" rel="nofollow">§ 4a – ElterngeldPlus</a>; <a href="https://www.gesetze-im-internet.de/beeg/__7.html" rel="nofollow">§ 7 – Antrag</a>; <a href="https://www.gesetze-im-internet.de/estg/__39b.html" rel="nofollow">§ 39b EStG – Vorsorgepauschale</a>; <a href="https://familienportal.de/familienportal/familienleistungen/elterngeld/faq/wie-viel-elterngeld-kann-ich-bekommen--124616" rel="nofollow">Familienportal – Wie viel Elterngeld kann ich bekommen?</a>; <a href="https://familienportal.de/familienportal/familienleistungen/elterngeld/faq/wie-wird-das-elterngeld-netto-berechnet--124606" rel="nofollow">Familienportal – Elterngeld-Netto</a>; <a href="https://familienportal.de/familienportal/familienleistungen/elterngeld/faq/kann-ich-elterngeld-und-mutterschaftsleistungen-bekommen--124776" rel="nofollow">Familienportal – Elterngeld und Mutterschaftsleistungen</a>; <a href="https://bzkj.de/resource/blob/243236/a3471c0e6f3de26900f6afa39b447c86/richtlinien-zum-beeg-data.pdf" rel="nofollow">Richtlinien zum BEEG (BMBFSFJ, Stand 07/2026)</a>; <a href="https://www.finanzamt.nrw.de/en/node/180" rel="nofollow">Finanzverwaltung NRW – Elterngeld und Progressionsvorbehalt</a>. Die Beispiele sind mit der Formel dieses Rechners berechnet; Lohnsteuer im Brutto-Modus nach Tarif 2026 als Näherung. Keine Rechtsberatung.</p>'''

out = build(P, 'Elterngeld-Rechner 2026 – brutto oder netto, Basis und ElterngeldPlus',
            'Elterngeld 2026 berechnen: 65–67 % vom Elterngeld-Netto, 300 € bis 1.800 €, ElterngeldPlus, Teilzeit, Geschwisterbonus. Bei 2.200 € netto: 1.430 € im Monat.',
            art, FAQ, form=form, calc=calc)
add_top(out, [('Von', 'Hong Life Rechner'), ('Geprüft', '12.12.2026'), ('Quellen', 'BEEG, Familienportal, Richtlinien zum BEEG')],
        [('form', 'Rechner'), ('tabelle', 'Elterngeld-Tabelle nach Netto'), ('brutto', 'Vom Brutto zum Elterngeld-Netto'),
         ('regeln', 'Die Regeln 2026'), ('beispiele', 'Vier Familien, vier Rechnungen'), ('plus', 'Basis oder ElterngeldPlus?'),
         ('fallen', 'Wo die Elterngeldstelle anders rechnet'), ('steuer', 'Steuern und Antrag'), ('faq', 'Häufige Fragen')],
        'Auf dieser Seite', views=('#ex-table', 'de'))
print(out)
print('bmax', bmax, 'R35', R35, 'III', round(R35_3['n'], 2), eg(R35_3['n'])[1], 'II', eg(R35_2['n'])[1], 'kist', EB35 - eg(R35k['n'])[1], 'beamt', R35_b['n'])
print('TZ', TZ, TZ0, 'TW', TW, 'GB', GB, GB0, GB2)
