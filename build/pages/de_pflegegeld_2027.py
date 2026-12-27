"""DE: Pflegegeld 2027 — Beträge je Pflegegrad, Kombination mit Pflegedienst, 2028 (+9 €). Stand 27.12.2026: PNOG am 11.12. vom Bundestag beschlossen,
am 18.12. vom Bundesrat gebilligt, Verkündung noch offen. Hülle: /de/kindergeld-rechner.html (pkg-Fassung). Schreibt overlay/de/pflegegeld-2027.html.
사용: python3 build/pages/de_pflegegeld_2027.py  (HL_ORIG 에 pkg 를 푼 뒤)"""
import json, os, re, shutil, sys, tempfile
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import enrich_lib as E
from enrich_lib import table, add_top
P, SRC = '/de/pflegegeld-2027.html', '/de/kindergeld-rechner.html'
H1 = 'Pflegegeld 2027: Tabelle für Pflegegrad 2 bis 5'
TITLE = 'Pflegegeld 2027: Tabelle Pflegegrad 2, 3, 4, 5 – keine Erhöhung'
DESC = 'Pflegegeld 2027: 347 € bei Pflegegrad 2, 599 € bei 3, 800 € bei 4, 990 € bei 5. Unverändert, erst 2028 je 9 € mehr. Mit Pflegedienst anteilig ausrechnen.'
G = {2: (347, 796, 1100, 380), 3: (599, 1497, 1650, 630), 4: (800, 1859, 2375, 890), 5: (990, 2299, 3000, 1080)}
e = lambda x: f'{x:,.0f}'.replace(',', '.') + ' €'
c = lambda x: f'{x:,.2f}'.replace(',', '§').replace('.', ',').replace('§', '.') + ' €'

form = '''<form class="card" id="form" onsubmit="return false"><h2>Ihre Angaben</h2><label class="f"><span>Pflegegrad</span><select id="pg"><option value="1">Pflegegrad 1</option><option value="2">Pflegegrad 2</option><option value="3" selected>Pflegegrad 3</option><option value="4">Pflegegrad 4</option><option value="5">Pflegegrad 5</option></select></label><label class="f"><span>Kosten des Pflegedienstes pro Monat (€)</span><input id="pd" inputmode="decimal" value="0"><small>Was der ambulante Dienst im Monat mit der Pflegekasse abrechnet. 0, wenn nur Angehörige pflegen.</small></label></form>'''
calc = '''const PGT={1:[0,0],2:[347,796],3:[599,1497],4:[800,1859],5:[990,2299]},ec=x=>x.toLocaleString('de-DE',{minimumFractionDigits:2,maximumFractionDigits:2})+' €';
function calc(){const g=+$('pg').value,[a,b]=PGT[g],k=Math.max(0,num('pd')||0);
 if(g===1)return big('Pflegegeld 2027 bei Pflegegrad 1','0 €','Pflegegeld gibt es erst ab Pflegegrad 2')+kv([['Entlastungsbetrag, wenn Pflegegrad 1 schon 2026 bestand','bis 393 € pro Quartal, längstens bis 30.06.2028'],['Entlastungsbetrag bei Einstufung ab 2027','keiner']]);
 const q=Math.min(1,k/b),r=1-q,m=a*r,n=(a+9)*r,top=1000,bar=(l,v,o)=>'<div class="pgb"><span>'+l+'</span><i><u style="width:'+Math.max(.5,v/top*100).toFixed(1)+'%"'+(o?' class="o"':'')+'></u></i><b>'+v.toLocaleString('de-DE',{maximumFractionDigits:0})+' €</b></div>';
 return big('Pflegegeld 2027 pro Monat',ec(m),k?'anteilig: '+pc(r)+' von '+eur(a):'Pflegegrad '+g+', Pflege durch Angehörige')+kv([['Im Jahr 2027',ec(m*12)],[k?'Ab Januar 2028 pro Monat, bei gleichem Höchstbetrag':'Ab Januar 2028 pro Monat',ec(n)],['Pflegedienst: Höchstbetrag pro Monat',eur(b)],['Davon genutzt',ec(Math.min(k,b))+' ('+pc(q)+')'],...(k>b?[['Selbst zu zahlen',ec(k-b),'t']]:[])])+'<div class="pgx" role="img" aria-label="Pflegegeld pro Monat nach Pflegegrad, Pflegegrad '+g+' hervorgehoben">'+'<p>Pflegegeld pro Monat 2027</p>'+[2,3,4,5].map(x=>bar('Pflegegrad '+x,PGT[x][0],x!==g)).join('')+(k?bar('Ihr Anteil',m):'')+'</div>'}

'''
CSS = '<style id="pg-css">.pgx{background:#000;color:#fff;border-radius:14px;padding:14px 16px 16px;margin:16px 0 0}html:root body .pgx p{margin:0 0 10px;font-size:14px;color:#fff}.pgb{display:grid;grid-template-columns:92px minmax(0,1fr) 62px;gap:10px;align-items:center;margin:8px 0;font-size:13.5px}.pgb i{height:22px;border-radius:5px;background:#1d1c24;overflow:hidden;display:block}.pgb u{display:block;height:100%;background:#7cc7f2;border-radius:5px;transition:width .5s}.pgb u.o{background:#56537a}html:root body .pgb b,html:root body .pgb span{font-weight:400;color:#fff}.pgb b{text-align:right;font-variant-numeric:tabular-nums}@media(prefers-reduced-motion:reduce){.pgb u{transition:none}}</style>'

FAQ = [
    ('Wird das Pflegegeld 2027 erhöht?', 'Nein. Die Beträge bleiben so hoch wie 2025 und 2026. Die nächste Erhöhung kommt am 1. Januar 2028 mit 9 € mehr im Monat für die Pflegegrade 2 bis 5.'),
    ('Warum steht oft 380 € für Pflegegrad 2?', 'Das war der Entwurf der Bundesregierung vom Herbst 2026: 380, 630, 890 und 1.080 €. Der Bundestag hat diese Beträge am 11. Dezember 2026 nicht übernommen. Viele ältere Artikel nennen sie noch.'),
    ('Wie viel Pflegegeld gibt es 2027 bei Pflegegrad 3?', '599 € im Monat, wenn nur Angehörige oder Freunde pflegen. Rechnet ein Pflegedienst zum Beispiel 500 € ab, bleiben 398,93 €.'),
    ('Bekommt man bei Pflegegrad 1 Pflegegeld?', 'Nein. Wer Ende 2026 schon Pflegegrad 1 hatte, behält den Entlastungsbetrag bis 30. Juni 2028. Wer ihn erst 2027 bekommt, hat darauf keinen Anspruch mehr.'),
    ('Muss ich das Pflegegeld versteuern?', 'Die pflegebedürftige Person muss es nicht versteuern. Gibt sie es an Angehörige weiter, die sie pflegen, bleibt es auch dort bis zur Höhe des Pflegegelds steuerfrei (§ 3 Nr. 36 EStG).'),
    ('Verliere ich meinen Pflegegrad durch die neuen Schwellenwerte?', 'Wegen der neuen Punktegrenzen allein nicht. Wer schon eingestuft ist, hat laut Bundesgesundheitsministerium Bestandsschutz. Die höheren Grenzen treffen neue Anträge.'),
]
komb = [[e(k)] + [c(G[g][0] * max(0, 1 - k / G[g][1])) for g in (2, 3, 4, 5)] for k in (200, 400, 600, 1000, 1500)]
ART = ('<h2 id="tabelle">Pflegegeld 2026, 2027 und 2028 im Vergleich</h2>'
       + table(['Pflegegrad', '2026', '2027', 'ab 1.1.2028', '2027 im Jahr'], [['1', '0 €', '0 €', '0 €', '0 €']] + [[str(g), e(v[0]), '<b>' + e(v[0]) + '</b>', e(v[0] + 9), e(v[0] * 12)] for g, v in G.items()])
       + '<p><b>Stand 27. Dezember 2026:</b> Der Bundestag hat das Pflegeneuordnungsgesetz (PNOG) am 11. Dezember beschlossen, der Bundesrat hat es am 18. Dezember gebilligt. Die Verkündung im Bundesgesetzblatt stand zuletzt noch aus. An den Beträgen für 2027 ändert das nichts, denn auch das bisherige Recht sieht für 2027 keine Erhöhung vor.</p>'
       + '<h2 id="entwurf">380, 630, 890 oder 1.080 €? Diese Zahlen sind überholt</h2><p>Im Regierungsentwurf sollte das Pflegegeld in ein höheres „Entlastungsbudget“ übergehen, aus dem dann auch die Vertretung der Pflegeperson bezahlt worden wäre. Dieses Budget kommt nicht. Wer damit schon gerechnet hat, liegt so weit daneben:</p>'
       + table(['Pflegegrad', 'Entwurf, nicht beschlossen', 'Tatsächlich 2027', 'Differenz im Monat'], [[str(g), e(v[3]), e(v[0]), '−' + e(v[3] - v[0])] for g, v in G.items()])
       + '<h2 id="kombination">Pflegedienst und Pflegegeld zusammen: so viel bleibt übrig</h2><p>Kommt ein ambulanter Dienst, sinkt das Pflegegeld im gleichen Verhältnis, in dem Sie den Höchstbetrag für den Dienst ausschöpfen. Das heißt Kombinationsleistung.</p><p><b>Rechenweg bei Pflegegrad 3:</b> Der Dienst rechnet 500 € von höchstens 1.497 € ab, das sind 33,4 %. Es bleiben 66,6 % von 599 €, also 398,93 €.</p>'
       + table(['Pflegedienst pro Monat', 'Pflegegrad 2', 'Pflegegrad 3', 'Pflegegrad 4', 'Pflegegrad 5'], komb)
       + '<p>Der Höchstbetrag für den Pflegedienst bleibt 2027 bei 796 € (Pflegegrad 2), 1.497 € (3), 1.859 € (4) und 2.299 € (5). Tages- und Nachtpflege zählt extra und kürzt das Pflegegeld nicht.</p>'
       + '<h2 id="verhinderungspflege">Verhinderungspflege 2027: neue Obergrenzen</h2><p>Hier ändert sich mehr als beim Pflegegeld. Aus dem gemeinsamen Jahresbetrag wird der Überbrückungsbetrag. Er beträgt weiter bis zu 3.539 € im Jahr und gilt auch für die Kurzzeitpflege. Für die Vertretung zu Hause darf davon aber nur noch ein Teil ausgegeben werden:</p>'
       + table(['Pflegegrad', 'Überbrückungsbetrag im Jahr', 'davon Verhinderungspflege höchstens'], [[str(g), '3.539 €', e(v[2])] for g, v in G.items()])
       + '<h2 id="aenderungen">Was sich 2027 sonst noch ändert</h2><ul><li><b>Entlastungsbetrag:</b> bis zu 393 € pro Vierteljahr statt 131 € pro Monat. Was im Quartal nicht verbraucht ist, verfällt.</li><li><b>Pflegehilfsmittel zum Verbrauch</b> wie Handschuhe: nur noch bis zum 25. Geburtstag.</li><li><b>Einstufung:</b> höhere Punktegrenzen für neue Anträge.</li><li><b>Ab Juli 2028:</b> Pflegebegleitung als neue Hilfe in Notlagen.</li></ul>'
       + '<h2 id="tipps">Drei Dinge, die Geld kosten können</h2><ul><li><b>Beratungsbesuch verpassen.</b> Wer nur Pflegegeld bezieht, muss regelmäßig eine Beratung zu Hause abrufen. Fehlt der Nachweis, kann die Kasse kürzen. Die Termine stehen im Bescheid.</li><li><b>Zu spät beantragen.</b> Geld gibt es frühestens ab dem Monat, in dem der Antrag bei der Pflegekasse eingeht. Ein Anruf mit Datum reicht für den Anfang.</li><li><b>Klinikaufenthalt nicht melden.</b> Bei längeren Aufenthalten ruht das Pflegegeld nach einigen Wochen. Zu viel gezahltes Geld wird zurückgefordert.</li></ul>'
       + '<h2 id="faq">Häufige Fragen</h2>' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ)
       + '<p class="note">Quellen, geprüft am 27.12.2026: <a href="https://www.bundesgesundheitsministerium.de/service/gesetze-und-verordnungen/guv-21-lp/pnog" rel="nofollow">Bundesgesundheitsministerium: Fragen und Antworten zum PNOG</a>; <a href="https://www.bundesregierung.de/breg-de/aktuelles/pflegeneuordnungsgesetz-2454862" rel="nofollow">Bundesregierung: Das ändert sich bei der Pflege</a>; <a href="https://www.gesetze-im-internet.de/sgb_11/__37.html" rel="nofollow">§ 37 SGB XI</a>. Auskunft im Einzelfall gibt Ihre Pflegekasse. Keine Rechtsberatung.</p>')


def main():
    real, tmp = E.OUT, tempfile.mkdtemp(); E.OUT = tmp
    s = open(E.build(SRC, TITLE, DESC, ART, FAQ, form=form, calc=calc), encoding='utf-8').read(); shutil.rmtree(tmp); E.OUT = real
    s = s.replace('https://honglifecalc.com' + SRC, 'https://honglifecalc.com' + P)
    s = re.sub(r'<link rel="alternate" hreflang[^>]*>', '', s)
    s, k = re.subn(r'(<p class="hl-ans"[^>]*>).*?</p>', lambda m: m.group(1) + '<b>Kurz gesagt:</b> Das Pflegegeld steigt 2027 nicht. Es bleibt bei <b>347 € (Pflegegrad 2), 599 € (3), 800 € (4) und 990 € (5)</b> im Monat. Ab Januar 2028 kommen jeweils 9 € dazu.</p>', s, count=1, flags=re.S); assert k == 1
    s = re.sub(r'<header class="hero">.*?</header>', f'<header class="hero"><div class="in"><span class="year">🇩🇪 Ab 1. Januar 2027</span><h1>{H1}</h1><p>347, 599, 800 oder 990 € im Monat. Mit Pflegedienst rechnen Sie Ihren Anteil hier aus.</p></div></header>', s, count=1, flags=re.S)
    s = re.sub(r'(og:image:alt" content=")[^"]*', lambda m: m.group(1) + H1, s, count=1)
    s = re.sub(r'<script src="/assets/hl-viz\.js[^"]*" defer></script>', '', s); assert 'hl-viz' not in s  # 자동 그래프는 월·연 금액을 섞어 그려서 뺀다
    s = s.replace('Werte 2026 (EStG, SV-Rechengrößen, BEEG, SGB III). Maßgeblich sind Lohnabrechnung, Bescheide und Behörden.', 'Werte 2027 (SGB XI, PNOG). Maßgeblich ist der Bescheid der Pflegekasse.').replace('Zuletzt geprüft: November 2026', 'Zuletzt geprüft: 27. Dezember 2026')
    assert 'November 2026' not in s
    def ld(m):
        d = json.loads(m.group(1))
        return m.group(0) if d.get('@type') == 'FAQPage' else ''
    s = re.sub(r'<script type="application/ld\+json">(.*?)</script>', ld, s, flags=re.S)
    B = 'https://honglifecalc.com'
    ex = [{"@context": "https://schema.org", "@type": "WebPage", "name": H1, "url": B + P, "description": DESC, "inLanguage": "de-DE", "dateModified": "2026-12-27"},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": B + u} for i, (n, u) in enumerate([('Hong Life', '/'), ('Deutschland', '/de/'), (H1, P)])]}]
    s = s.replace('</head>', ''.join('<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False) + '</script>' for x in ex) + CSS + '</head>', 1)
    left = re.sub(r'<a [^>]*>.*?</a>', '', s)
    assert 'id="pd"' in s and 'indergeld' not in left, re.findall(r'.{40}indergeld.{40}', left)
    out = os.path.join(real, P.lstrip('/')); open(out, 'w', encoding='utf-8').write(s)
    add_top(out, [('Von', 'Hong Life Rechner'), ('Geprüft am', '27. Dezember 2026'), ('Quellen', 'BMG, Bundesregierung, SGB XI')],
            [('form', 'Ausrechnen'), ('tabelle', 'Tabelle 2026–2028'), ('entwurf', 'Überholte Zahlen'), ('kombination', 'Mit Pflegedienst'), ('verhinderungspflege', 'Verhinderungspflege'), ('aenderungen', 'Weitere Änderungen'), ('tipps', 'Tipps'), ('faq', 'Häufige Fragen')], 'Auf dieser Seite')
    print(out, os.path.getsize(out))


main()
