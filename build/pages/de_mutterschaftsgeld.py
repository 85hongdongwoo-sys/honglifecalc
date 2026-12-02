import sys; sys.path.insert(0,'/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
P='/de/mutterschaftsgeld-rechner.html'
form='''<form class="card" id="form" onsubmit="return false"><h2>Ihre Angaben</h2><label class="f"><span>Durchschnittliches Netto pro Monat (letzte 3 Monate)</span><input id="n" inputmode="decimal" value="2.300"><small>Netto der letzten drei abgerechneten Monate vor der Schutzfrist, geteilt durch 3.</small></label><label class="f"><span>Schutzfrist</span><select id="t"><option value="98" selected>14 Wochen (6 vor + 8 nach der Geburt)</option><option value="126">18 Wochen (Früh-, Mehrlingsgeburt oder Kind mit Behinderung)</option></select></label><label class="f"><span>Krankenversicherung</span><select id="v"><option value="g" selected>gesetzlich, selbst versichert</option><option value="p">privat oder familienversichert</option></select><small>Privat/familienversichert: einmalig höchstens 210 € vom Bundesamt für Soziale Sicherung.</small></label></form>'''
calc='''function calc(){const d=num('n')*3/90,days=+$('t').value,g=!$('v')||$('v').value!=='p',kk=g?Math.min(13,d)*days:Math.min(210,Math.min(13,d)*days),ag=Math.max(0,d-13)*days;return big('Gesamt in der Schutzfrist',eur(kk+ag),'pro Kalendertag '+eur2(d))+kv([[g?'Krankenkasse (max. 13 €/Tag)':'Bundesamt für Soziale Sicherung (einmalig, max. 210 €)',eur(kk)],['Arbeitgeberzuschuss',eur(ag)],['Tage',String(days)]])+(g?'':'<p class="note">Den Arbeitgeberzuschuss gibt es auch hier: Netto pro Tag minus 13 €.</p>')}'''
def r(n,days,g=True):
    d=n*3/90; kk=min(13,d)*days if g else min(210,min(13,d)*days); ag=max(0,d-13)*days; return d,kk,ag
def e(x,dd=0):
    s=f"{x:,.{dd}f}".replace(',','X').replace('.',',').replace('X','.'); return s+' €'
CASES=[(1500,98,True),(2300,98,True),(3000,98,True),(2300,126,True),(2300,98,False)]
EX=[]
for n,dy,g in CASES:
    d,kk,ag=r(n,dy,g); EX.append([e(n),f'{dy} Tage','gesetzlich' if g else 'privat/familienvers.',e(d,2),e(kk),e(ag),'<b>'+e(kk+ag)+'</b>'])
d,kk,ag=r(2300,98); assert round(kk)==1274 and round(ag)==6239
TAB=[['Schutzfrist vor der Geburt','6 Wochen'],['Schutzfrist nach der Geburt','8 Wochen'],
['Nach Früh- oder Mehrlingsgeburt','12 Wochen; bei Kind mit Behinderung auf Antrag'],['Kind kommt früher','nicht genommene Tage vor der Geburt hängen sich hinten an'],
['Nach Fehlgeburt (seit 1. Juni 2025)','2 Wochen ab 13., 6 Wochen ab 17., 8 Wochen ab 20. Schwangerschaftswoche'],
['Krankenkasse','höchstens 13 € pro Kalendertag'],['Privat- oder familienversichert','einmalig höchstens 210 € (Bundesamt für Soziale Sicherung)'],
['Arbeitgeberzuschuss','Unterschied zwischen 13 € und Ihrem durchschnittlichen Netto pro Kalendertag'],['Steuer','steuerfrei, aber Progressionsvorbehalt']]
FAQ=[
("Wie viel Mutterschaftsgeld bekomme ich bei 2.300 € netto?","In 14 Wochen (98 Tage) zusammen etwa <b>7.513 €</b>. Pro Tag sind das 76,67 €: 13 € von der Krankenkasse (1.274 €) und 63,67 € vom Arbeitgeber (6.239 €). Sie erhalten also Ihr volles durchschnittliches Netto."),
("Wer zahlt das Mutterschaftsgeld?","Bei gesetzlich Versicherten zahlt die Krankenkasse bis zu 13 € pro Tag. Den Rest bis zu Ihrem Netto zahlt der Arbeitgeber als Zuschuss. Privat oder familienversicherte Arbeitnehmerinnen bekommen vom Bundesamt für Soziale Sicherung einmalig höchstens 210 €."),
("Wie lange dauert der Mutterschutz?","Normal 14 Wochen: 6 Wochen vor dem errechneten Termin und 8 Wochen nach der Geburt. Nach Früh- oder Mehrlingsgeburten sind es 12 Wochen nach der Geburt, also meist 18 Wochen insgesamt."),
("Muss ich Mutterschaftsgeld versteuern?","Nein, es ist steuerfrei. Es unterliegt aber dem Progressionsvorbehalt: Es erhöht den Steuersatz auf Ihr übriges Einkommen. Ab mehr als 410 € solcher Leistungen im Jahr müssen Sie eine Steuererklärung abgeben."),
("Wie beantrage ich Mutterschaftsgeld?","Bei Ihrer Krankenkasse, mit dem Zeugnis über den mutmaßlichen Tag der Entbindung von Ärztin, Arzt oder Hebamme. Nach der Geburt reichen Sie die Geburtsurkunde nach. Den Arbeitgeberzuschuss beantragen Sie formlos beim Arbeitgeber."),
("Gibt es Mutterschutz nach einer Fehlgeburt?","Ja, seit 1. Juni 2025. Ab der 13. Schwangerschaftswoche 2 Wochen, ab der 17. Woche 6 Wochen, ab der 20. Woche 8 Wochen.")]
art='''<h2 id="ex">Beispiele</h2>
<div id="examples">'''+table(['Netto / Monat','Schutzfrist','Versicherung','Netto pro Tag','Krankenkasse / BAS','Arbeitgeber','Gesamt'],EX)+'''</div>
<p class="note">Mit der Formel dieses Rechners berechnet (Netto der letzten 3 Monate ÷ 90 Tage). Ihre Krankenkasse rechnet mit den genauen Kalendertagen, daher sind kleine Abweichungen möglich.</p>
<h2 id="regeln">Die Regeln 2026</h2>
'''+table(['Regel','Wert'],TAB)+'''
<h2 id="so">So wird gerechnet</h2>
<p><b>Erst das Beispiel:</b> Mia verdient im Schnitt 2.300 € netto im Monat und ist gesetzlich versichert.</p>
<ol><li>Netto pro Tag: 2.300 € × 3 ÷ 90 = <b>76,67 €</b>.</li>
<li>Krankenkasse: 13 € × 98 Tage = <b>1.274 €</b>.</li>
<li>Arbeitgeber: (76,67 € − 13 €) × 98 Tage = <b>6.239 €</b>.</li>
<li>Zusammen: <b>7.513 €</b> – so viel wie ihr normales Netto in dieser Zeit.</li></ol>
<ul><li><b>Schutzfrist</b>: die geschützte Zeit vor und nach der Geburt, in der Sie Mutterschaftsgeld statt Lohn bekommen.</li>
<li><b>Arbeitgeberzuschuss</b>: Geld vom Arbeitgeber, damit Sie im Mutterschutz kein Einkommen verlieren.</li>
<li><b>Progressionsvorbehalt</b>: Das Geld selbst ist steuerfrei, macht aber den Steuersatz für Ihr restliches Einkommen etwas höher. Planen Sie eine mögliche Nachzahlung ein.</li></ul>
<h3>Tipps</h3>
<ul><li><b>Bescheinigung nicht zu früh holen.</b> Das Bundesamt für Soziale Sicherung weist darauf hin, dass zu früh ausgestellte Bescheinigungen die Zahlung verzögern können.</li>
<li><b>Minijob und gesetzlich versichert?</b> Dann beantragen Sie bei Ihrer eigenen Krankenkasse.</li></ul>
<h2 id="faq" style="margin-top:22px">Häufige Fragen</h2>'''+''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in FAQ)+'''
<p class="note">Quellen (geprüft am 2. Dezember 2026): <a href="https://familienportal.de/familienportal/familienleistungen/mutterschaftsleistungen" rel="nofollow">Familienportal des BMFSFJ – Mutterschaftsleistungen</a>; <a href="https://familienportal.de/familienportal/familienleistungen/mutterschutz" rel="nofollow">Familienportal – Mutterschutz</a>; <a href="https://familienportal.de/familienportal/familienleistungen/mutterschutz/welche-regelungen-gelten-bei-fehl-und-totgeburten--125128" rel="nofollow">Familienportal – Fehl- und Totgeburten</a>; <a href="https://www.bundesamtsozialesicherung.de/de/mutterschaftsgeld/haeufige-fragen/" rel="nofollow">Bundesamt für Soziale Sicherung – Mutterschaftsgeld</a>; §§ 3, 19, 20 MuSchG; § 24i SGB V. Keine Rechtsberatung.</p>'''
out=build(P,'Mutterschaftsgeld-Rechner 2026 – Krankenkasse + Arbeitgeberzuschuss',
 'Mutterschaftsgeld 2026 berechnen: Krankenkasse max. 13 € pro Tag, Arbeitgeber zahlt den Rest bis zum Netto. Bei 2.300 € netto rund 7.513 € in 14 Wochen.',
 art,FAQ,form=form,calc=calc)
add_top(out,[('Von','Hong Life Rechner'),('Geprüft','2.12.2026'),('Quellen','BMFSFJ, BAS')],
 [('form','Rechner'),('ex','Beispiele'),('regeln','Regeln 2026'),('so','So wird gerechnet'),('faq','Häufige Fragen')],'Auf dieser Seite',('#examples','de'))
print(out)
