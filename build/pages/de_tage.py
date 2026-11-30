import sys,datetime as dt; sys.path.insert(0,'/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
P='/de/tage-rechner.html'

form='''<form class="card" id="form" onsubmit="return false"><h2>Ihre Angaben</h2><label class="f"><span>Startdatum</span><input id="d1" type="date" value="2026-11-30"></label><label class="f"><span>Enddatum</span><input id="d2" type="date" value="2026-12-24"></label><label class="f"><span>Enddatum mitzählen?</span><select id="inc"><option value="0">Nein – Tage dazwischen (Standard)</option><option value="1">Ja – Start- und Endtag zählen (z. B. Urlaub)</option></select></label></form>'''

calc='''function calc(){const a=new Date($('d1').value),b=new Date($('d2').value);if(isNaN(a)||isNaN(b))return big(O.d,'—','');const inc=$('inc')&&$('inc').value==='1';
 const FT=['2026-01-01','2026-04-03','2026-04-06','2026-05-01','2026-05-14','2026-05-25','2026-10-03','2026-12-25','2026-12-26','2027-01-01','2027-03-26','2027-03-29','2027-05-01','2027-05-06','2027-05-17','2027-10-03','2027-12-25','2027-12-26'];
 const d0=Math.round((b-a)/864e5),sg=d0<0?-1:1,n=Math.abs(d0)+(inc?1:0),d=sg*n,s=d0>=0?a:b;let wd=0,ft=0,known=true;
 for(let k=0;k<n;k++){const x=new Date(s.getTime()+k*864e5),w=x.getUTCDay(),iso=x.toISOString().slice(0,10),y=x.getUTCFullYear();if(y<2026||y>2027)known=false;if(WD.includes(w)){wd++;if(FT.includes(iso))ft++}}
 return big(O.d,nn(d,0),nn(Math.trunc(n/7),0)+' '+O.w+' '+nn(n%7,0)+' '+O.dd+(inc?' · Start- und Endtag gezählt':' · Endtag nicht gezählt'))+kv([[O.wd,nn(wd,0)],['Arbeitstage ohne bundesweite Feiertage',known?nn(wd-ft,0)+(ft?' ('+ft+' Feiertag'+(ft>1?'e':'')+' Mo–Fr)':''):'nur für 2026 und 2027'],['Wochenendtage',nn(n-wd,0)],[O.m,nn(n/30.4375,1)],[O.y,nn(n/365.25,2)]])+'<p class="note">Bundesweite Feiertage: Neujahr, Karfreitag, Ostermontag, 1. Mai, Christi Himmelfahrt, Pfingstmontag, 3. Oktober, 1. und 2. Weihnachtstag. Landesfeiertage (z. B. Fronleichnam, Reformationstag) sind nicht abgezogen.</p>'}'''

FT=['2026-01-01','2026-04-03','2026-04-06','2026-05-01','2026-05-14','2026-05-25','2026-10-03','2026-12-25','2026-12-26','2027-01-01','2027-03-26','2027-03-29','2027-05-01','2027-05-06','2027-05-17','2027-10-03','2027-12-25','2027-12-26']
def tage(a,b,inc=False):
    a=dt.date.fromisoformat(a);b=dt.date.fromisoformat(b);d0=(b-a).days;n=abs(d0)+(1 if inc else 0);s=min(a,b)
    wd=ft=0
    for k in range(n):
        x=s+dt.timedelta(k)
        if x.weekday()<5:
            wd+=1
            if x.isoformat() in FT: ft+=1
    return n,wd,wd-ft
ex=[]
for a,b,inc,lab in [('2026-11-30','2026-12-24',0,'Heute bis Heiligabend'),('2026-11-30','2027-01-01',0,'Heute bis Neujahr 2027'),('2026-12-21','2027-01-08',1,'Urlaub 21.12. bis 8.1. (beide Tage zählen)'),('2027-01-01','2027-12-31',1,'Ganzes Jahr 2027'),('2026-11-30','2027-05-30',0,'6 Monate ab heute')]:
    n,wd,at=tage(a,b,inc)
    ex.append([lab,f"{dt.date.fromisoformat(a):%d.%m.%Y} – {dt.date.fromisoformat(b):%d.%m.%Y}",str(n),str(wd),str(at)])
print(ex)
f26=[['Neujahr','Do, 01.01.2026','Fr, 01.01.2027'],['Karfreitag','Fr, 03.04.2026','Fr, 26.03.2027'],['Ostermontag','Mo, 06.04.2026','Mo, 29.03.2027'],['Tag der Arbeit','Fr, 01.05.2026','Sa, 01.05.2027'],['Christi Himmelfahrt','Do, 14.05.2026','Do, 06.05.2027'],['Pfingstmontag','Mo, 25.05.2026','Mo, 17.05.2027'],['Tag der Deutschen Einheit','Sa, 03.10.2026','So, 03.10.2027'],['1. Weihnachtstag','Fr, 25.12.2026','Sa, 25.12.2027'],['2. Weihnachtstag','Sa, 26.12.2026','So, 26.12.2027']]
for r in f26:
    for c in r[1:]:
        dd=dt.datetime.strptime(c[4:],'%d.%m.%Y'); assert ['Mo','Di','Mi','Do','Fr','Sa','So'][dd.weekday()]==c[:2],c

FAQ=[
("Wie viele Tage sind es noch bis Weihnachten?",f"Vom 30. November bis Heiligabend (24. Dezember 2026) sind es <b>24 Tage</b>, bis zum 1. Weihnachtstag (25. Dezember) 25 Tage. Der heutige Tag wird dabei nicht mitgezählt."),
("Wird der erste oder letzte Tag mitgezählt?","Dieser Rechner zählt standardmäßig die Tage <b>zwischen</b> zwei Daten: Vom 1. bis 2. Januar ist es 1 Tag. Für Urlaub oder Mietdauer wählen Sie „Ja“, dann zählen Start- und Endtag beide (1. bis 2. Januar = 2 Tage). Für gesetzliche Fristen gilt § 187 BGB: Beginnt die Frist durch ein Ereignis, zählt der Tag des Ereignisses nicht mit."),
("Wie viele Arbeitstage hat 2027?","Das Jahr 2027 hat 261 Tage von Montag bis Freitag. Davon fallen 5 bundesweite Feiertage auf einen Wochentag (Neujahr, Karfreitag, Ostermontag, Christi Himmelfahrt, Pfingstmontag), so bleiben <b>256 Arbeitstage</b> – ohne Landesfeiertage. Der 1. Mai, der 3. Oktober und beide Weihnachtstage fallen 2027 aufs Wochenende."),
("Wie berechne ich eine Frist von 14 Tagen?","Nach § 187 Abs. 1 BGB zählt der Tag, an dem z. B. ein Brief ankommt, nicht mit. Nach § 188 BGB endet die Frist mit Ablauf des letzten Tages. Kommt ein Brief am Montag, 7. Dezember 2026, an, endet eine 14-Tage-Frist am Montag, 21. Dezember 2026, um 24 Uhr."),
("Wie viele Wochen sind 100 Tage?","100 Tage sind 14 Wochen und 2 Tage. Der Rechner zeigt diese Aufteilung bei jedem Ergebnis an."),
("Rechnet der Rechner Feiertage heraus?","Ja, die bundesweiten Feiertage für 2026 und 2027. Feiertage, die nur in einzelnen Bundesländern gelten, zieht er nicht ab. Welche Tage Feiertag sind, legen die Länder fest; bundesrechtlich geregelt ist nur der 3. Oktober."),
]

art='''<h2 id="beispiele">Beispiele</h2>
<div id="examples">'''+table(['Zeitraum','Daten','Tage','Mo–Fr','Arbeitstage ohne bundesweite Feiertage'],ex)+'''</div>
<ul><li><b>Bis Heiligabend</b>: 24 Tage, davon 18 Werktage von Montag bis Freitag.</li>
<li><b>Weihnachtsurlaub 21.12.2026 bis 8.1.2027</b>: 19 Kalendertage, 15 Tage Mo–Fr. Der 25.12. und der 1.1. fallen auf einen Freitag (der 26.12. ist ein Samstag). Sie brauchen deshalb nur <b>13 Urlaubstage</b>.</li>
<li><b>Ganzes Jahr 2027</b>: 365 Tage, 261 Tage Mo–Fr, 256 Arbeitstage ohne bundesweite Feiertage.</li></ul>
<h2 id="feiertage">Bundesweite Feiertage 2026 und 2027</h2>
'''+table(['Feiertag','2026','2027'],f26)+'''
<p class="note">Diese 9 Feiertage gelten in allen 16 Bundesländern. Dazu kommen Landesfeiertage, z. B. Heilige Drei Könige, Fronleichnam, Reformationstag oder Allerheiligen – je nach Bundesland.</p>
<h2 id="erklaerung">So wird gezählt – einfach erklärt</h2>
<p>Beispiel zuerst: Vom Montag, 30. November, bis Donnerstag, 24. Dezember 2026, sind es <b>24 Tage</b>. Der Rechner zieht einfach das Startdatum vom Enddatum ab. Der Starttag zählt mit, der Endtag nicht – wie beim Zählen von Nächten im Hotel.</p>
<ul><li><b>Tage</b>: alle Kalendertage, auch Samstag und Sonntag.</li>
<li><b>Werktage (Mo–Fr)</b>: nur Montag bis Freitag.</li>
<li><b>Arbeitstage</b>: Montag bis Freitag ohne Feiertage.</li>
<li><b>Monate und Jahre</b> sind Näherungen: 1 Monat ≈ 30,44 Tage, 1 Jahr ≈ 365,25 Tage.</li></ul>
<h3>Fristen nach dem BGB</h3>
<p>§ 187 Abs. 1 BGB: Beginnt eine Frist mit einem Ereignis (z. B. Zugang eines Briefes), wird dieser Tag nicht mitgerechnet. § 187 Abs. 2 BGB: Beginnt sie mit dem Anfang eines Tages, zählt der Tag mit – so auch der Geburtstag beim Lebensalter. § 188 Abs. 1 BGB: Eine Frist nach Tagen endet mit dem Ablauf des letzten Tages.</p>
<h2 id="tipps">Tipps und häufige Fehler</h2>
<ul><li><b>Urlaub planen</b>: Wählen Sie „Enddatum mitzählen“, sonst fehlt Ihnen ein Tag.</li>
<li><b>Landesfeiertage</b> zusätzlich abziehen, etwa Fronleichnam (4. Juni 2026) in Baden-Württemberg oder Hessen.</li>
<li><b>Fristen</b>: Den Tag des Briefeingangs nicht mitzählen.</li>
<li><b>Monate nicht mit 30 Tagen rechnen</b>, wenn es genau sein muss: Zählen Sie lieber die echten Tage.</li></ul>
<h2 id="faq" style="margin-top:22px">Häufige Fragen</h2>'''+''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in FAQ)+'''
<p class="note">Quellen (geprüft am 30.11.2026): <a href="https://www.bmi.bund.de/DE/themen/verfassung/staatliche-symbole/nationale-feiertage/nationale-feiertage-node.html" rel="nofollow">Bundesministerium des Innern – Nationale Feiertage</a>; <a href="https://innen.hessen.de/buerger-staat/feiertage" rel="nofollow">Hessisches Ministerium des Innern – Feiertage</a>; <a href="https://im.baden-wuerttemberg.de/de/service/feiertage" rel="nofollow">Innenministerium Baden-Württemberg – Feiertage</a>; <a href="https://www.gesetze-im-internet.de/bgb/__187.html" rel="nofollow">§ 187 BGB</a>; <a href="https://www.gesetze-im-internet.de/bgb/__188.html" rel="nofollow">§ 188 BGB</a>. Beispiele mit der Formel dieses Rechners.</p>'''

out=build(P,'Tage-Rechner 2026: Tage zwischen zwei Daten, Werktage & Feiertage',
 'Wie viele Tage liegen zwischen zwei Daten? Tage, Wochen, Werktage und Arbeitstage ohne bundesweite Feiertage 2026/2027 – mit oder ohne Endtag, mit Beispielen.',art,FAQ,form=form,calc=calc)
add_top(out,[('Von','Hong Life Rechner'),('Geprüft am','30. November 2026'),('Quellen','BMI, Landesministerien, BGB')],
 [('form','Rechner'),('beispiele','Beispiele'),('feiertage','Feiertage 2026/2027'),('erklaerung','Einfach erklärt'),('tipps','Tipps'),('faq','Häufige Fragen')],'Auf dieser Seite')
print(out)
