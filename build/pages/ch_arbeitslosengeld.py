"""/ch/arbeitslosengeld-rechner.html (2026-12-14) — Deutsch (Schweiz, «ss», CHF).

Rechnerformel (Original, im Kern unverändert): versicherter Verdienst mc = min(Monatsverdienst, 12'350);
Satz 80 %, wenn Unterhaltspflicht gegenüber Kindern unter 25 oder mc <= 3'797, sonst 70 %; Taggeld = mc ÷ 21,7 × Satz;
Total = Taggeld × Höchstzahl Taggelder. Formel stimmt mit den amtlichen Angaben überein.

Rechner erweitert (Input-IDs m, k, n bleiben):
- #k: neue Option «IV-Rente ab 40 %» (value 2) → 80 % (fehlte im Original); keine Unterhaltspflicht für Wartetage.
- #n: neue Option 90 Taggelder (beitragsbefreit).
- neu #z: arbeitslos in den letzten 4 Jahren vor dem AHV-Referenzalter → +120 Taggelder (nur bei 260/400/520).
- neu: Wartetage nach versichertem Jahresverdienst (mc × 12) und Unterhaltspflicht, mit Betrag ohne Taggeld;
  pro Woche (5 Taggelder); Hinweis unter CHF 500 nicht versichert; Hinweis 120 Wartetage nach Ausbildung bei Beitragsbefreiung;
  Abzüge AHV/IV/EO, NBU, BVG nur als Text (Prozentsatz auf dem Taggeld nicht amtlich bestätigt).
Code nicht geteilt (grep "mc<=3797" in /tmp/hl_orig: nur diese Seite).

Geprüft am 14.12.2026:
- arbeit.swiss FAQ zur Arbeitslosenentschädigung (https://www.arbeit.swiss/de/stellensuchende/faq-zur-arbeitslosenentschaedigung,
  verlinkter Leitfaden Stand 01.07.2026): 80 % bei Unterhaltspflicht Kinder unter 25, versicherter Verdienst nicht über CHF 3'797
  oder IV-Rente ab 40 %; sonst 70 %; 20–23 Werktage pro Monat, durchschnittlich 21,7; 5 Taggelder pro Woche; Rahmenfrist 2 Jahre;
  120 zusätzliche Taggelder in den 4 Jahren vor dem Referenzalter; bis 180 nach IV-Rentenkürzung; Wartetage nach Jahreseinkommen:
  bis 36'000 → 0; 36'001–60'000 → 0 mit / 5 ohne Unterhaltspflicht; ab 60'001 mit → 5; ohne: 60'001–90'000 → 10, 90'001–125'000 → 15,
  ab 125'001 → 20; Beitragsbefreite nach Schule/Umschulung/Weiterbildung 120 Tage; Beitragszeit mind. 12 Monate in 2 Jahren;
  Abzüge AHV/IV/EO, NBU, BVG (Risiko Tod/Invalidität), Quellensteuer; Zwischenverdienst: 80/70 % der Differenz, mind. 12 Monate;
  Familienzulagen nach kantonalem Recht; Auszahlung in der Regel im Folgemonat; Selbständige nicht versichert; Einstellung 1–60 Tage.
- arbeit.swiss «Finanzielles»: 80/70 %-Regel, 6 bzw. 12 Monate (günstiger), Rahmenfrist 2 Jahre, Zwischenverdienst mind. 12 Monate.
- ch.ch Arbeitslosenversicherung: Tabelle Taggelder 200 (12–24 Mt., bis 25, keine Unterhaltspflicht), 260 (12–<18 Mt.),
  400 (18–24 Mt.), 520 (22–24 Mt., ab 55 oder IV-Rente ab 40 %), beitragsbefreit 90 bzw. 180; +120 vor AHV-Alter; 6/12 Monate.
- fr.ch Arbeitslosenentschädigung (Letzte Änderung 10.06.2026): versicherter Verdienst max. CHF 12'350/Monat (148'200/Jahr);
  gleiche Taggeldtabelle; Wartetage nach Monatsverdienst 3'000/5'000/7'500/10'416; 21,7 Werktage; beitragsbefreit nach Studium 120.
- zg.ch: max. 12'350, mind. 500; Taggelder- und Wartetage-Tabelle; Abzüge AHV/IV/EO, NBU, BVG.
- ag.ch: höchster versicherter Verdienst 12'350/Monat; 5 Taggelder pro Woche; monatliche Auszahlung; Quellensteuer.
- SECO Faktenblatt Die Arbeitslosenversicherung: Beitrag 2,2 % bis 148'200/Jahr bzw. 12'350/Monat = max. versicherter Verdienst;
  200/260/400/520, beitragsbefreit 90; versichert ab Ø 500/Monat; Beitragsrahmenfrist 2 Jahre.
- SECO Leitfaden für Versicherte (716.200 d, Ausgabe 07.2024): allgemeine Wartezeit 5 Tage; Einstellung 1–60 Tage; ab 500 versichert.
- BSV KALV (Stand 1.1.2024): ALV-Beitrag 2,2 % bis CHF 148'200; Arbeitslose zahlen keinen ALV-Beitrag auf die Entschädigung.
- ch.ch Arbeitslosigkeit: Wohnsitz CH, obligatorische Schulzeit, unter AHV-Alter, RAV-Anmeldung spätestens am ersten
  gewünschten Tag, Gespräch meist innert 15 Tagen, Stellensuche ab Kündigungsfrist (befristet: 3 Monate vorher), Dokumente,
  Antrag auf Arbeitslosenentschädigung + Arbeitgeberbescheinigung je Stelle der letzten 2 Jahre.
- kmu.admin.ch ALV: 2,2 % bis 148'200; Selbständige nicht versichert; AG/GmbH-Inhaber kein Anspruch bei Mitbestimmung bis Liquidation.
- ahv-iv.ch Revisionen ALV Stand 1.8.2026: Änderungen 2026 betreffen Wartezeit-Details, IV-Rentenkürzung (180 Taggelder),
  Kurzarbeit; Sätze 70/80 % unverändert; nichts für 1.1.2027 bekannt.
Weggelassen (nicht amtlich bestätigt heute): Prozentsätze der Abzüge auf dem Taggeld (AHV/IV/EO-Anteil, NBU-Prämie, BVG-Beitrag),
Beträge der kantonalen Familienzulagen, Pauschalansätze für Beitragsbefreite, Bedingungen der 120 Zusatztaggelder im Detail,
Einstelltage-Raster je Verschulden, Steuerdetails. fedlex.admin.ch (AVIG-Text) konnte nicht abgerufen werden.
"""
import sys
sys.path.insert(0, '/home/claude/honglifecalc/build')
from decimal import Decimal, ROUND_HALF_UP
from enrich_lib import build, table, add_top

P = '/ch/arbeitslosengeld-rechner.html'
CHK = '14. Dezember 2026'


def alv(m, k=0, n=400, z=False):
    mc = min(m, 12350)
    r = .8 if (k or mc <= 3797) else .7
    d = mc / 21.7 * r
    extra = 120 if (z and n >= 260) else 0
    j = mc * 12
    if j <= 36000:
        w = 0
    elif k == 1:
        w = 0 if j <= 60000 else 5
    else:
        w = 5 if j <= 60000 else 10 if j <= 90000 else 15 if j <= 125000 else 20
    return dict(mc=mc, r=r, d=d, mon=d * 21.7, wk=d * 5, n=n + extra, tot=d * (n + extra), w=w, wl=w * d)


def chf(x, k=2):
    q = Decimal(repr(x)).quantize(Decimal('1') if k == 0 else Decimal('0.01'), ROUND_HALF_UP)
    return 'CHF ' + f'{q:,.{k}f}'.replace(',', '’')


def c0(x): return chf(x, 0)


form = '''<form class="card" id="form" onsubmit="return false"><h2>Ihre Angaben</h2><label class="f"><span>Versicherter Verdienst pro Monat (CHF)</span><input id="m" inputmode="decimal" value="6’000"><small>AHV-pflichtiger Bruttolohn im Durchschnitt der letzten 6 Monate, oder der letzten 12 Monate, wenn das mehr ergibt. Höchstens CHF 12’350.</small></label><label class="f"><span>Unterhaltspflicht / IV-Rente</span><select id="k"><option value="0" selected>Nein</option><option value="1">Ja – Unterhaltspflicht gegenüber Kindern unter 25</option><option value="2">IV-Rente mit mind. 40 % Invaliditätsgrad</option></select></label><label class="f"><span>Höchstzahl Taggelder</span><select id="n"><option value="90">90 – von der Beitragszeit befreit</option><option value="200">200 – unter 25 J., keine Unterhaltspflicht</option><option value="260">260 – 12 bis unter 18 Beitragsmonate</option><option value="400" selected>400 – mind. 18 Beitragsmonate (ab 25 J. oder mit Kindern)</option><option value="520">520 – ab 55 J. oder IV-Rente, mind. 22 Beitragsmonate</option></select></label><label class="f"><span>Arbeitslos in den letzten 4 Jahren vor dem AHV-Referenzalter?</span><select id="z"><option value="0" selected>Nein</option><option value="1">Ja – bis 120 zusätzliche Taggelder</option></select><small>Gilt nur für die Stufen 260, 400 und 520 und unter weiteren Bedingungen; die Arbeitslosenkasse entscheidet.</small></label></form>'''

calc = '''function calc(){const m=Math.max(0,num('m')),mc=Math.min(m,12350),k=+$('k').value,r=(k||mc<=3797)?.8:.7,d=mc/21.7*r,n0=+$('n').value,x=$('z')&&$('z').value==='1'&&n0>=260?120:0,n=n0+x,j=mc*12,w=j<=36000?0:(k===1?(j<=60000?0:5):(j<=60000?5:j<=90000?10:j<=125000?15:20));
 const rows=[['Satz',pc(r,0)+(r===.8?(k===1?' (Kinder unter 25)':k===2?' (IV-Rente)':' (Verdienst bis CHF 3’797)'):'')],['Durchschnitt pro Monat (21,7 Tage)',mf(d*21.7,2)],['Pro Woche (5 Taggelder)',mf(d*5,2)],['Versicherter Verdienst (max. 12’350)',mf(mc)],['Wartetage ohne Taggeld',n0===90?'5 oder 120 (nach Ausbildung)':w+' Tage'+(w?' ≈ '+mf(w*d)+' weniger':'')],['Höchstzahl Taggelder',String(n)+(x?' (inkl. 120 zusätzliche)':'')],['Maximal über die Rahmenfrist (brutto)',mf(d*n),'pos']];
 if(m>0&&m<500)rows.unshift(['Hinweis','Unter CHF 500 im Monat ist kein Verdienstausfall versichert','neg']);
 rows.push(['Abzüge vom Taggeld','AHV/IV/EO, NBU, BVG (Tod und Invalidität), evtl. Quellensteuer']);
 return big('Taggeld (brutto)',mf(d,2),'Satz '+pc(r,0)+' von '+mf(mc)+' ÷ 21,7')+kv(rows)}
'''

# ---------- Beispiele ----------
E1 = alv(6000)
E2 = alv(6000, 1)
E3 = alv(3500, 0, 200)
E4 = alv(15000, 0, 520)
E4z = alv(15000, 0, 520, True)
B1 = alv(3797)
B2 = alv(3800)
B3 = alv(3900)
MX7 = alv(12350)
MX8 = alv(12350, 1)

MON = [2500, 3000, 3797, 4000, 4500, 5000, 6000, 7000, 8000, 9000, 10000, 12350]
TM = table(['Versicherter Verdienst', 'Taggeld ohne Kinder', 'Monat ohne Kinder', 'Taggeld mit Kindern', 'Monat mit Kindern', 'Wartetage ohne / mit Kindern'],
           [[c0(m), chf(alv(m)['d']), chf(alv(m)['mon']), chf(alv(m, 1)['d']), chf(alv(m, 1)['mon']),
             f"{alv(m)['w']} / {alv(m, 1)['w']}"] for m in MON])

TN = table(['Beitragszeit in den letzten 2 Jahren', 'Wer', 'Höchstzahl Taggelder', 'ungefähr'],
           [['12 bis 24 Monate', 'unter 25, keine Unterhaltspflicht', '200', 'gut 9 Monate'],
            ['12 bis unter 18 Monate', 'ab 25 oder mit Unterhaltspflicht', '260', 'knapp 12 Monate'],
            ['18 bis 24 Monate', 'ab 25 oder mit Unterhaltspflicht', '400', 'gut 18 Monate'],
            ['22 bis 24 Monate', 'ab 55, oder IV-Rente ab 40 %', '520', 'knapp 24 Monate'],
            ['befreit (z. B. Ausbildung, Krankheit)', 'ohne genügend Beitragszeit', '90', 'gut 4 Monate'],
            ['zusätzlich', 'arbeitslos in den 4 Jahren vor dem AHV-Referenzalter', '+120', 'bei 260, 400, 520']])

TW = table(['Versicherter Verdienst pro Jahr', 'pro Monat etwa', 'Wartetage ohne Kinder', 'Wartetage mit Kindern unter 25'],
           [['bis CHF 36’000', 'bis CHF 3’000', '0', '0'],
            ['CHF 36’001 – 60’000', 'CHF 3’001 – 5’000', '5', '0'],
            ['CHF 60’001 – 90’000', 'CHF 5’001 – 7’500', '10', '5'],
            ['CHF 90’001 – 125’000', 'CHF 7’501 – 10’416', '15', '5'],
            ['ab CHF 125’001', 'ab CHF 10’417', '20', '5']])

# Zwischenverdienst
ZV_v, ZV_z = 6000, 2000
ZV_a = (ZV_v - ZV_z) * .7
ZV_t = ZV_z + ZV_a

BOX = ('<p class="hl-ans" style="background:#F3F8FF;border:1px solid #D6E6FD;border-radius:12px;padding:12px 14px;margin:0 0 14px;line-height:1.6">'
       'Das ALV-Taggeld 2026 beträgt <b>70 %</b> des versicherten Verdienstes, oder 80 % mit Kindern unter 25, bei einem Verdienst bis CHF 3’797 '
       'oder mit IV-Rente. Versichert sind höchstens CHF 12’350 im Monat (CHF 148’200 im Jahr). '
       f'Bei CHF 6’000 ohne Kinder sind das {chf(E1["d"])} pro Taggeld, im Schnitt {chf(E1["mon"])} im Monat, für höchstens 400 Taggelder.</p>')

ART = BOX + f'''<h2 id="wieviel">Wie viel Arbeitslosengeld bekomme ich?</h2>
<p>Nehmen wir Sandra. Sie hat zuletzt CHF 6’000 brutto im Monat verdient, ist 34 und hat keine Kinder. Die Arbeitslosenkasse rechnet so: CHF 6’000 mal 70 % ergibt CHF 4’200. Das ist ihr Arbeitslosengeld in einem durchschnittlichen Monat.</p>
<p>Ausbezahlt wird aber nicht pro Monat, sondern pro Tag. Ein Monat hat im Schnitt 21,7 Werktage. Also: CHF 4’200 ÷ 21,7 = <b>{chf(E1["d"])}</b> pro Taggeld. Ein Taggeld ist der Betrag für einen Werktag ohne Arbeit. Pro Woche gibt es fünf davon, Wochenenden zählen nicht.</p>
<p>Weil ein Monat mal 20 und mal 23 Werktage hat, schwankt die Auszahlung. Im Februar ist sie tiefer, im März meist höher. Über das Jahr gleicht sich das aus.</p>

<h2 id="tabelle">Taggeld und Monatsbetrag nach Verdienst</h2>
<p>Die Tabelle zeigt brutto, also vor Abzügen. «Mit Kindern» heisst: Sie haben eine Unterhaltspflicht gegenüber Kindern unter 25. Die letzte Spalte zeigt die Wartetage, dazu unten mehr.</p>
<div id="ex-table">{TM}</div>
<p>Ab CHF 12’350 bleibt alles gleich. Wer CHF 15’000 oder CHF 20’000 verdient hat, bekommt dasselbe Taggeld wie jemand mit CHF 12’350: {chf(MX7["d"])} ohne Kinder, {chf(MX8["d"])} mit Kindern. Mehr zahlt die ALV nicht, weil auch die Beiträge nur bis zu diesem Lohn erhoben werden.</p>

<h2 id="formel">Die Formel, Schritt für Schritt</h2>
<p>Erst kommt der versicherte Verdienst. Das ist Ihr AHV-pflichtiger Lohn im Durchschnitt der letzten sechs Monate vor der Arbeitslosigkeit. Ergibt der Durchschnitt der letzten zwölf Monate mehr, nimmt die Kasse diesen. Das hilft allen, deren Lohn zuletzt gesunken ist, etwa nach einer Pensenreduktion.</p>
<p>Dann gilt: Taggeld = versicherter Verdienst ÷ 21,7 × 70 % (oder 80 %). Der Deckel liegt bei <b>CHF 12’350</b> im Monat. Die Untergrenze liegt bei CHF 500: Wer im Schnitt weniger verdient hat, ist gegen Verdienstausfall nicht versichert.</p>
<h3>Wann gibt es 80 % statt 70 %?</h3>
<p>Es reicht, wenn einer dieser drei Punkte zutrifft:</p>
<ul>
<li>Sie haben eine Unterhaltspflicht gegenüber Kindern unter 25 Jahren.</li>
<li>Ihr versicherter Verdienst liegt nicht über CHF 3’797 im Monat.</li>
<li>Sie beziehen eine IV-Rente mit einem Invaliditätsgrad von mindestens 40 %.</li>
</ul>
<p>Die Grenze bei CHF 3’797 ist hart. Bei genau CHF 3’797 gibt es 80 %, also {chf(B1["mon"])} im Monat. Bei CHF 3’800 sind es nur noch 70 %, also {chf(B2["mon"])}. Drei Franken mehr Lohn kosten hier rund {c0(B1["mon"] - B2["mon"])} Arbeitslosengeld im Monat. Erst ab etwa CHF 4’340 Verdienst holt der 70-%-Satz das wieder auf. Den Lohn können Sie im Nachhinein nicht ändern, aber prüfen Sie die Abrechnung der Kasse genau, wenn Sie knapp über der Grenze liegen.</p>

<h2 id="beispiele">Vier Beispiele durchgerechnet</h2>
<p><b>Sandra, 34, keine Kinder, CHF 6’000.</b> Sie hat in den letzten zwei Jahren 20 Monate gearbeitet und Beiträge bezahlt. Damit hat sie Anspruch auf 400 Taggelder. Taggeld {chf(E1["d"])}, Monat im Schnitt {chf(E1["mon"])}. Bezieht sie alle 400 Taggelder, sind das {c0(E1["tot"])} brutto. Vorher hat sie {E1["w"]} Wartetage, an denen nichts bezahlt wird: rund {c0(E1["wl"])} weniger.</p>
<p><b>Marco, 41, zwei Kinder, CHF 6’000.</b> Gleicher Lohn, aber Unterhaltspflicht. Er bekommt 80 %: {chf(E2["d"])} pro Taggeld, {chf(E2["mon"])} im Monat. Über 400 Taggelder sind das bis {c0(E2["tot"])}. Seine Wartezeit ist kürzer, nur {E2["w"]} Tage. Dazu kommen die Kinderzulagen, siehe unten.</p>
<p><b>Lea, 22, Detailhandel, CHF 3’500.</b> Sie ist unter 25 und hat keine Kinder, also gibt es höchstens 200 Taggelder. Weil ihr Verdienst unter CHF 3’797 liegt, bekommt sie trotzdem 80 %: {chf(E3["d"])} pro Taggeld, {chf(E3["mon"])} im Monat, höchstens {c0(E3["tot"])} total. Wartetage: {E3["w"]}.</p>
<p><b>Peter, 58, Kader, CHF 15’000.</b> Er hat 24 Monate Beiträge bezahlt und ist über 55: 520 Taggelder. Versichert sind aber nur CHF 12’350. Taggeld {chf(E4["d"])}, im Monat {chf(E4["mon"])}. Das sind 58 % seines alten Lohns, nicht 70 %. Über 520 Taggelder kommt er auf höchstens {c0(E4["tot"])}. Er hat 20 Wartetage. Wird er erst in den vier Jahren vor dem AHV-Referenzalter arbeitslos, kann er bis zu 120 zusätzliche Taggelder erhalten, also 640 und höchstens {c0(E4z["tot"])}.</p>

<h2 id="dauer">Wie lange zahlt die ALV?</h2>
<p>Das hängt von zwei Dingen ab: wie viele Monate Sie in den letzten zwei Jahren Beiträge bezahlt haben (die Beitragszeit), und wie alt Sie sind. Mindestens zwölf Beitragsmonate brauchen Sie, sonst gibt es nichts, ausser Sie sind von der Beitragszeit befreit.</p>
{TN}
<p>Die Höchstzahl ist ein Maximum, kein Versprechen. Alle Taggelder müssen innerhalb der Rahmenfrist von zwei Jahren bezogen werden. Sie beginnt am ersten Tag, an dem alle Voraussetzungen erfüllt sind. Finden Sie nach fünf Monaten eine Stelle, endet der Bezug. Die restlichen Taggelder bleiben bis zum Ende der Rahmenfrist offen, falls Sie wieder arbeitslos werden.</p>
<p>Die Spalte «ungefähr» rechnet mit 21,7 Taggeldern pro Monat. 400 Taggelder reichen also für gut anderthalb Jahre ohne Unterbruch.</p>

<h2 id="wartetage">Wartetage: die ersten Tage ohne Geld</h2>
<p>Bevor das erste Taggeld fliesst, gibt es Wartetage. Das sind Tage, an denen Sie arbeitslos und beim RAV gemeldet sind, aber noch nichts bekommen. Wie viele es sind, hängt vom versicherten Verdienst und von Kindern ab:</p>
{TW}
<p>Wer von der Beitragszeit befreit ist, etwa nach einer Krankheit, einer Scheidung oder der Rückkehr aus dem Ausland, hat in der Regel 5 Wartetage. Nach Schule, Studium, Umschulung oder Weiterbildung sind es 120. Das ist für Uni-Abgänger eine harte Zahl: fast ein halbes Jahr ohne Taggeld. Ein Praktikum während dieser Wartezeit ist seit 2026 ausdrücklich möglich.</p>

<h2 id="abzuege">Was nach Abzügen übrig bleibt</h2>
<p>Das Taggeld ist ein Bruttobetrag. Die Arbeitslosenkasse zieht davon Beiträge an die AHV/IV/EO ab, an die obligatorische Nichtberufsunfallversicherung (NBU) und an die berufliche Vorsorge. Die BVG-Versicherung deckt während der Arbeitslosigkeit nur Tod und Invalidität, Sie sparen also kein Alterskapital an. Ausländerinnen und Ausländer mit Quellensteuer zahlen diese auch auf dem Taggeld.</p>
<p>Einen ALV-Beitrag zahlen Sie auf dem Taggeld nicht. Das ist der einzige Lohnabzug, der während der Arbeitslosigkeit wegfällt.</p>
<p>Einen Prozentsatz für die Abzüge zeigt dieser Rechner bewusst nicht. Die NBU-Prämie und der BVG-Beitrag hängen von Ihrer Situation ab. Die genauen Beträge stehen auf der monatlichen Abrechnung der Kasse.</p>

<h2 id="kinder">Kinderzulagen während der Arbeitslosigkeit</h2>
<p>Wer Kinder unter 25 unterhält, kann während der Arbeitslosigkeit Kinder- und Ausbildungszulagen bekommen. Die Höhe richtet sich nach dem Familienzulagengesetz Ihres Wohn- oder Arbeitskantons. Die ALV zahlt sie als Zuschlag zum Taggeld, aber nur, wenn die Familienzulage für dieses Kind nicht schon anderweitig ausbezahlt wird, zum Beispiel über den Arbeitgeber des anderen Elternteils.</p>

<h2 id="zwischenverdienst">Teilzeitjob während der Arbeitslosigkeit</h2>
<p>Nehmen Sie eine schlechter bezahlte Stelle oder einen Teilzeitjob an, heisst das Zwischenverdienst. Die ALV gleicht dann einen Teil der Lücke aus: 70 % oder 80 % der Differenz zwischen dem Zwischenverdienst und dem versicherten Verdienst.</p>
<p>Beispiel: Versicherter Verdienst CHF 6’000, neuer Teilzeitlohn CHF 2’000, keine Kinder. Die Differenz ist CHF 4’000. Davon 70 % ergibt {c0(ZV_a)} Ausgleich. Zusammen hat man {c0(ZV_t)} im Monat, also mehr als die {c0(E1["mon"])} ohne Job. Arbeiten lohnt sich also fast immer. Der Lohn muss allerdings orts- und berufsüblich sein. Ein Gefälligkeitslohn von CHF 500 für eine Vollzeitstelle wird nicht akzeptiert.</p>

<h2 id="anspruch">Wer hat Anspruch, wer nicht?</h2>
<p>Sie brauchen mindestens 12 Beitragsmonate in den letzten zwei Jahren, den Wohnsitz in der Schweiz, die obligatorische Schulzeit hinter sich und das AHV-Referenzalter noch nicht erreicht. Dazu kommen die Anmeldung beim RAV (Regionales Arbeitsvermittlungszentrum) und die Bereitschaft, sofort eine passende Stelle anzunehmen. Mit der Stellensuche müssen Sie schon während der Kündigungsfrist beginnen, bei einem befristeten Vertrag drei Monate vor dessen Ende. Bewahren Sie jeden Bewerbungsnachweis auf.</p>
<p>Selbständige sind nicht gegen Arbeitslosigkeit versichert. Wer eine AG oder GmbH besitzt und dort angestellt war, hat keinen Anspruch, solange er in der Firma mitbestimmt und sie nicht liquidiert ist.</p>
<h3>Selbst gekündigt?</h3>
<p>Dann prüft die Kasse, ob die Arbeitslosigkeit selbst verschuldet ist. Wer ohne neue Stelle kündigt, muss mit Einstelltagen rechnen. Das sind Tage ohne Taggeld, je nach Verschulden 1 bis 60. Bei {chf(E1["d"])} Taggeld kosten 30 Einstelltage {c0(30 * E1["d"])}. Haben Sie gute Gründe, etwa ein ärztliches Zeugnis, dass die Stelle Sie krank macht, legen Sie das gleich bei der Anmeldung bei.</p>

<h2 id="ablauf">Anmeldung und Auszahlung</h2>
<p>Melden Sie sich so früh wie möglich beim RAV an, spätestens an dem Tag, ab dem Sie Geld wollen. Das geht online oder persönlich. Mitbringen: AHV-Ausweis oder Krankenkassenkarte, Pass oder ID und die Nachweise Ihrer Bewerbungen. Das RAV lädt meist innert 15 Tagen zum ersten Gespräch ein. Dann wählen Sie eine Arbeitslosenkasse. Ihr schicken Sie den «Antrag auf Arbeitslosenentschädigung» und für jede Stelle der letzten zwei Jahre eine «Arbeitgeberbescheinigung».</p>
<p>Die Kasse zahlt das Taggeld eines Monats in der Regel im Lauf des folgenden Monats aus, mit einer schriftlichen Abrechnung. Das erste Geld kommt also frühestens vier bis sechs Wochen nach Beginn der Arbeitslosigkeit, mit Wartetagen noch etwas später. Ein Notgroschen für zwei Monate hilft.</p>

<h2 id="wenn">Was ändert sich, wenn…</h2>
<ul>
<li><b>…mein Lohn von CHF 6’000 auf CHF 6’500 gestiegen ist, kurz vor der Kündigung?</b> Zählt der Sechsmonatsschnitt, wirkt sich die Erhöhung nur teilweise aus. Zwölf Monate werden genommen, wenn das günstiger ist, was hier nicht der Fall wäre.</li>
<li><b>…ich bei CHF 3’900 Verdienst ein Kind bekomme?</b> Statt 70 % ({chf(B3["mon"])}) gibt es 80 % ({chf(alv(3900, 1)["mon"])}) im Monat. Melden Sie die Unterhaltspflicht der Kasse sofort.</li>
<li><b>…ich 24 statt 17 Beitragsmonate habe?</b> Ab 25 Jahren steigt die Höchstzahl von 260 auf 400 Taggelder. Bei CHF 6’000 ohne Kinder sind das {c0(140 * E1["d"])} mehr Spielraum.</li>
<li><b>…ich CHF 15’000 statt CHF 12’350 verdient habe?</b> Nichts. Der versicherte Verdienst bleibt bei CHF 12’350, das Taggeld bei {chf(MX7["d"])} ohne Kinder.</li>
</ul>
'''

FAQ = [
    ('Wie viel Arbeitslosengeld bekomme ich bei CHF 6’000 Lohn?',
     f'Ohne Kinder 70 %: {chf(E1["d"])} pro Taggeld, im Schnitt {chf(E1["mon"])} im Monat. Mit Kindern unter 25 sind es 80 %: {chf(E2["d"])} pro Taggeld, {chf(E2["mon"])} im Monat. Das sind Bruttobeträge.'),
    ('Wie hoch ist das maximale Arbeitslosengeld in der Schweiz 2026?',
     f'Versichert sind höchstens CHF 12’350 im Monat. Das ergibt {chf(MX7["d"])} pro Taggeld ({chf(MX7["mon"])} im Monat) bei 70 % und {chf(MX8["d"])} ({chf(MX8["mon"])}) bei 80 %.'),
    ('Warum wird durch 21,7 geteilt?',
     'Ein Monat hat zwischen 20 und 23 Werktage, im Durchschnitt 21,7. Taggelder gibt es nur für Werktage, fünf pro Woche. So entspricht das Taggeld mal 21,7 dem durchschnittlichen Monatsbetrag.'),
    ('Wie lange bekomme ich Arbeitslosengeld?',
     'Je nach Beitragszeit und Alter 200, 260, 400 oder 520 Taggelder, innerhalb einer Rahmenfrist von zwei Jahren. Beitragsbefreite erhalten 90. In den vier Jahren vor dem AHV-Referenzalter sind bis zu 120 zusätzliche Taggelder möglich.'),
    ('Wann bekomme ich 80 % statt 70 %?',
     'Bei einer Unterhaltspflicht gegenüber Kindern unter 25, bei einem versicherten Verdienst bis CHF 3’797 im Monat oder mit einer IV-Rente ab 40 % Invaliditätsgrad.'),
    ('Wie viele Wartetage habe ich?',
     'Bis CHF 36’000 versicherter Jahresverdienst keine. Ohne Kinder 5 Tage bis CHF 60’000, 10 bis CHF 90’000, 15 bis CHF 125’000 und 20 darüber. Mit Kindern unter 25 höchstens 5. Nach einer Ausbildung ohne Beitragszeit 120.'),
    ('Welche Abzüge gibt es auf dem Taggeld?',
     'Beiträge an AHV/IV/EO, die Nichtberufsunfallversicherung und die berufliche Vorsorge (nur Risiko Tod und Invalidität), bei Quellensteuerpflicht auch die Quellensteuer. Einen ALV-Beitrag zahlen Sie auf dem Taggeld nicht.'),
    ('Wie viele Beitragsmonate brauche ich?',
     'Mindestens 12 Monate mit Beiträgen in den zwei Jahren vor der Anmeldung. Für 400 Taggelder braucht es 18 Monate, für 520 Taggelder 22 Monate.'),
    ('Bekomme ich Arbeitslosengeld, wenn ich selbst kündige?',
     'Ja, aber die Kasse prüft, ob die Arbeitslosigkeit selbst verschuldet ist. Dann gibt es je nach Verschulden 1 bis 60 Einstelltage ohne Taggeld.'),
    ('Wann wird das Arbeitslosengeld ausbezahlt?',
     'Einmal pro Monat, in der Regel im Lauf des folgenden Monats, mit einer schriftlichen Abrechnung der Arbeitslosenkasse.'),
    ('Sind Selbständige gegen Arbeitslosigkeit versichert?',
     'Nein. Selbständigerwerbende können sich in der Schweiz nicht bei der ALV versichern. Ansprüche entstehen nur aus Beitragszeiten als Angestellte.'),
]

SRC = (f'Quellen (geprüft am {CHK}): '
       '<a href="https://www.arbeit.swiss/de/stellensuchende/faq-zur-arbeitslosenentschaedigung" rel="nofollow">arbeit.swiss – FAQ zur Arbeitslosenentschädigung</a>; '
       '<a href="https://www.arbeit.swiss/secoalv/de/home/menue/stellensuchende/arbeitslos-was-tun-/finanzielles.html" rel="nofollow">arbeit.swiss – Finanzielles</a>; '
       '<a href="https://www.ch.ch/de/versicherungen/arbeitslosenversicherung/" rel="nofollow">ch.ch – Arbeitslosenversicherung</a>; '
       '<a href="https://www.ch.ch/de/arbeitslosigkeit" rel="nofollow">ch.ch – Arbeitslosigkeit</a>; '
       '<a href="https://www.kmu.admin.ch/de/arbeitslosenversicherung-alv" rel="nofollow">KMU-Portal – Arbeitslosenversicherung</a>; '
       '<a href="https://WWW.SECO.ADMIN.CH/dam/seco/de/dokumente/Arbeit/ALV/Grundlagen/Faktenblatt_Die_Arbeitslosenversicherung.pdf.download.pdf/DE_Faktenblatt_Die_Arbeitslosenversicherung.pdf" rel="nofollow">SECO – Faktenblatt Die Arbeitslosenversicherung</a>; '
       '<a href="https://www.fr.ch/de/arbeit-und-unternehmen/arbeitslosigkeit/arbeitslosenentschaedigung" rel="nofollow">Kanton Freiburg – Arbeitslosenentschädigung</a>; '
       '<a href="https://zg.ch/en/wirtschaft-arbeit/stellensuchende/arbeitslosenentschaedigung" rel="nofollow">Kanton Zug – Arbeitslosenentschädigung</a>; '
       '<a href="https://www.ag.ch/de/themen/wirtschaft-arbeit/stellensuche-arbeitslosigkeit/arbeitslosenentschaedigung" rel="nofollow">Kanton Aargau – Arbeitslosenentschädigung</a>; '
       '<a href="https://www.shop.ahv-iv.ch/data/docs/de/49246/Revisionen-ALV-Stand-1.-August-2026.pdf" rel="nofollow">Revisionen ALV, Stand 1. August 2026</a>. '
       'Beispiele mit der Formel dieses Rechners berechnet. Unverbindliche Schätzung; massgebend ist die Verfügung der Arbeitslosenkasse.</p>')

ART += ('<h2 id="faq" style="margin-top:22px">Häufige Fragen</h2>' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ)
        + '<p class="note">' + SRC)

TITLE = 'Arbeitslosengeld-Rechner Schweiz 2026 – ALV-Taggeld 70 % / 80 %'
DESC = (f'ALV-Taggeld 2026: 70 % oder 80 % des versicherten Verdienstes, max. CHF 12’350/Monat. CHF 6’000 = {chf(E1["d"])}/Tag. '
        'Mit Taggeldern, Wartetagen, Beispielen.')

if __name__ == '__main__':
    for e in (E1, E2, E3, E4, E4z, B1, B2, MX7, MX8):
        print({k: round(v, 2) for k, v in e.items()})
    print(len(TITLE), len(DESC), ZV_a, ZV_t)
    out = build(P, TITLE, DESC, ART, FAQ, form=form, calc=calc)
    add_top(out, [('Von', 'Hong Life Rechner'), ('Geprüft', CHK), ('Quellen', 'SECO/arbeit.swiss, ch.ch, Kantone')],
            [('form', 'Rechner'), ('wieviel', 'Wie viel Geld?'), ('tabelle', 'Taggeld nach Verdienst'), ('formel', 'Formel und 70/80 %'),
             ('beispiele', 'Vier Beispiele'), ('dauer', 'Wie lange?'), ('wartetage', 'Wartetage'), ('abzuege', 'Abzüge'),
             ('kinder', 'Kinderzulagen'), ('zwischenverdienst', 'Zwischenverdienst'), ('anspruch', 'Anspruch'),
             ('ablauf', 'Anmeldung'), ('wenn', 'Was ändert sich, wenn…'), ('faq', 'Häufige Fragen')],
            'Auf dieser Seite', views=('#ex-table', 'de'))
    print(out)
