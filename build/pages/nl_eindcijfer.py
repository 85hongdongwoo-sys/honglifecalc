"""Nederland: eindcijfer berekenen (SE + CE), 2026-12-10.
Gecontroleerd 10-12-2026 (officiële bronnen):
- wetten.overheid.nl BWBR0045787 Uitvoeringsbesluit WVO 2020: art. 3.32 lid 1 (eindcijfer geheel cijfer 1–10), lid 2
  (rekenkundig gemiddelde SE en CE; eerste cijfer achter de komma 4 of lager → naar beneden, 5 of hoger → naar boven),
  lid 3 (alleen SE → SE-cijfer is eindcijfer); art. 3.34 (havo/vwo: CE-gemiddelde ≥ 5,5; Ne/En/wi max. één 5, rest ≥ 6;
  één 5 / één 4 + gem. ≥ 6,0 / twee 5en + gem. ≥ 6,0 / 4 en 5 + gem. ≥ 6,0; niets onder 4; LO voldoende/goed);
  art. 3.35 (vmbo: CE-gem. ≥ 5,5; Nederlands ≥ 5; één 5; één 4 rest ≥ 6 waarvan minstens één 7; twee 5en idem;
  niets onder 4; LO en kunstvakken incl. CKV voldoende/goed; gl/tl profielwerkstuk voldoende/goed);
  art. 3.38 (herkansing één vak CE, tweede tijdvak; vmbo bb/kb ook cspe); art. 3.39 (hoogste cijfer telt).
- examenblad.nl/2026/onderwerpen/uitslagbepaling-havo-vwo: CE-gemiddelde onafgerond 5,5 of hoger; rekenen-SE als geen wiskunde,
  telt niet mee.
- rijksoverheid.nl eindexameneisen havo: combinatiecijfer (maatschappijleer, CKV, profielwerkstuk, keuzevakken), niet lager dan 4;
  cum laude gemiddelde 8,0; C&M zonder wiskunde → kernvakken alleen Ne en En.
- examenblad.nl/2026/veelgestelde-vragen: SE tussentijds afronden toegestaan, school regelt het in examenreglement/PTA.
- duo.nl persmap centraal examen 2026: 1e tijdvak 8–27 mei 2026, 2e tijdvak 16–23 juni, normering 1e tijdvak 11 juni,
  2e tijdvak 30 juni; n-term min. 0, meestal max. 2.
Calculator: rekenregel klopte; toegevoegd: CE nodig voor een 5 en een 7, melding als het niet haalbaar is (CE max. 10),
SE ≥ 1 en ≤ 10 begrensd. id se, ce behouden.
Weggelaten: examendata 2027 (nog niet in de gevonden bron), exacte n-term-formule, vwo-specifieke combinatiecijfer-details.
"""
import sys, re, math; sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
P = '/nl/eindcijfer-berekenen.html'
CHK = '10-12-2026'


def n(x, d=1):
    return f'{x:.{d}f}'.replace('.', ',')


def ec(se, ce):
    a = (se + ce) / 2
    return a, math.floor(a + 0.5 + 1e-9)


EX = [(6.4, 5.3), (5.8, 5.1), (7.2, 6.8), (6.9, 8.1), (8.3, 4.7), (5.5, 5.5)]
rows = []
for se, ce in EX:
    a, e = ec(se, ce)
    rows.append([n(se), n(ce), n(a, 2), str(e), n(max(1, 11 - se))])

form = '''<form class="card" id="form" onsubmit="return false"><h2>Je cijfers</h2><div class="two"><label class="f"><span>Schoolexamen (SE)</span><input id="se" inputmode="decimal" value="6,4"><small>Je SE-cijfer met één decimaal, zoals op je cijferlijst.</small></label><label class="f"><span>Centraal examen (CE)</span><input id="ce" inputmode="decimal" value="5,3"><small>Na de normering, met één decimaal.</small></label></div></form>'''

calc = '''function calc(){const cl=x=>Math.min(10,Math.max(1,x)),se=cl(Math.round(num('se')*10)/10),ce=cl(Math.round(num('ce')*10)/10);const a=(se+ce)/2,ec=Math.floor(a+0.5+1e-9);
 const need=g=>{const x=Math.round((2*g-1-se)*10)/10;return x>10?'niet haalbaar':N(Math.max(1,x),1)};
 return big('Eindcijfer',String(ec),'Gemiddelde '+N(a,2)+(a%1?' → '+(ec>a?'naar boven':'naar beneden')+' afgerond':''))+kv([['SE',N(se,1)],['CE',N(ce,1)],['Eindcijfer (afgerond)',String(ec),'t'],['CE nodig voor een 5',need(5)],['CE nodig voor een 6',need(6)],['CE nodig voor een 7',need(7)]])+'<p class="note">Slagen hangt niet alleen van dit vak af: je gemiddelde CE-cijfer over alle vakken moet onafgerond minstens 5,5 zijn. Op het havo en vwo mag je bij Nederlands, Engels en wiskunde maximaal één 5 halen.</p>'}'''

T_EX = table(['SE', 'CE', 'Gemiddelde', 'Eindcijfer', 'CE nodig voor 6'], rows)

T_HV = table(['Jouw eindcijfers', 'Geslaagd?'], [
    ['Alles 6 of hoger', 'ja'],
    ['Eén 5, de rest 6 of hoger', 'ja'],
    ['Eén 4, de rest 6 of hoger', 'ja, als het gemiddelde van je eindcijfers minstens 6,0 is'],
    ['Twee 5en, de rest 6 of hoger', 'ja, als het gemiddelde minstens 6,0 is'],
    ['Een 4 en een 5, de rest 6 of hoger', 'ja, als het gemiddelde minstens 6,0 is'],
    ['Een 3 of lager als eindcijfer', 'nee'],
    ['Drie onvoldoendes', 'nee'],
])

T_VM = table(['Jouw eindcijfers (vmbo)', 'Geslaagd?'], [
    ['Alles 6 of hoger', 'ja'],
    ['Eén 5, de rest 6 of hoger', 'ja'],
    ['Eén 4, de rest 6 of hoger', 'ja, als er minstens één 7 of hoger bij zit'],
    ['Twee 5en, de rest 6 of hoger', 'ja, als er minstens één 7 of hoger bij zit'],
    ['Nederlands een 4', 'nee, Nederlands moet minstens een 5 zijn'],
])

ce_bad = [5.8, 5.2, 5.6, 5.4, 5.3, 5.6]
ce_ok = [5.8, 5.2, 5.6, 5.4, 5.3, 5.7]
g_bad = sum(ce_bad) / 6
g_ok = sum(ce_ok) / 6
comp = [6, 5, 6, 5, 7, 7, 6]
comp2 = [6, 5, 6, 5, 7, 6, 6]

art = f'''<p>Je eindcijfer is het gemiddelde van je schoolexamen (SE) en je centraal examen (CE), afgerond op een heel cijfer. Is het eerste cijfer achter de komma een 5 of hoger, dan rond je naar boven af: een 5,50 wordt een 6, een 5,45 blijft een 5. Om in 2026 een 6 te halen heb je dus een CE nodig van 11 min je SE.</p>

<h2 id="voorbeelden">Zo reken je het uit: zes voorbeelden</h2>
<p>Stel, je SE voor biologie is een 6,4 en je CE wordt een 5,3. Opgeteld is dat 11,7. Gedeeld door twee: 5,85. Het eerste cijfer achter de komma is een 8, dus je rondt naar boven af. Eindcijfer: <b>6</b>.</p>
<p>Hieronder meer combinaties. Alles is uitgerekend met dezelfde regel als de rekenmachine hierboven.</p>
{T_EX}
<p>Kijk vooral naar de tweede regel. Met een SE van 5,8 en een CE van 5,1 kom je op 5,45. Dat voelt als “bijna 5,5”, maar de regel kijkt alleen naar het eerste cijfer achter de komma. Dat is een 4, dus het wordt een 5. Eén tiende punt meer op het CE (5,2) had een 6 opgeleverd.</p>
<p>De vijfde regel laat het omgekeerde zien. Een sterke SE van 8,3 trekt een CE van 4,7 omhoog naar een 7 als eindcijfer. Fijn voor dat vak, maar die 4,7 telt wel mee in je CE-gemiddelde, en daar zit een aparte eis op. Daarover verderop meer.</p>

<h2 id="afronden">De afrondingsregel precies</h2>
<p>De regel staat in artikel 3.32 van het Uitvoeringsbesluit WVO 2020. De school neemt het rekenkundig gemiddelde van het SE-cijfer en het CE-cijfer. Is dat geen heel getal, dan geldt: eerste cijfer achter de komma 4 of lager, naar beneden; 5 of hoger, naar boven. Je eindcijfer is altijd een heel getal van 1 tot en met 10.</p>
<p>Omdat SE en CE allebei één decimaal hebben, heeft het gemiddelde hooguit twee decimalen. Daardoor zijn er maar een paar grensgevallen die steeds terugkomen: x,45 gaat naar beneden, x,50 naar boven.</p>
<h3>Hoe komt je SE-cijfer tot stand?</h3>
<p>Dat bepaalt je school. Het programma van toetsing en afsluiting (PTA) zegt welke toetsen meetellen en hoe zwaar. Het examenreglement zegt hoe er wordt afgerond. Volgens het College voor Toetsen en Examens mag een school tussendoor afronden, maar het hoeft niet. Daarom kan dezelfde reeks toetscijfers op twee scholen net een ander SE-cijfer geven. Twijfel je? Vraag je examensecretaris om je eigen cijfer met één decimaal.</p>
<h3>En het CE-cijfer?</h3>
<p>Je CE-cijfer komt uit je score: het aantal punten dat je haalt. Het CvTE stelt per examen de normering vast met de zogenoemde n-term. Was het examen moeilijk, dan is de n-term hoger en krijg je bij dezelfde score een hoger cijfer. De n-term is minimaal 0 en meestal hoogstens 2. In 2026 kwam de normering voor het eerste tijdvak op 11 juni, om 8.00 uur op examenblad.nl.</p>
<h3>Vakken zonder centraal examen</h3>
<p>Heeft een vak alleen een schoolexamen, zoals maatschappijleer of CKV, dan is je SE-cijfer meteen je eindcijfer. Dan rekent deze rekenmachine dus niets voor je uit.</p>

<h2 id="nodig">Welk CE-cijfer heb ik nodig?</h2>
<p>Dat is meestal de vraag in mei. Voor een 6 moet het gemiddelde minstens 5,50 zijn, dus SE + CE samen minstens 11. Daarom: CE nodig = 11 − SE.</p>
<p>Met een SE van 6,4 heb je een 4,6 nodig voor een 6. Met een 7,0 is het een 4,0. Heb je een 5,2 op je SE staan, dan moet je CE een 5,8 worden. Voor een 5 als eindcijfer is het 9 − SE, voor een 7 is het 13 − SE. De rekenmachine laat alle drie zien, en meldt het als een cijfer niet meer haalbaar is omdat je CE hoger dan een 10 zou moeten zijn.</p>
<p>Een eerlijke kanttekening: dat je met een 4,6 op het CE een 6 als eindcijfer haalt, betekent niet dat een 4,6 veilig is. Elke lage CE-uitslag haalt je CE-gemiddelde omlaag.</p>

<h2 id="ce-gemiddelde">De 5,5-regel voor het CE-gemiddelde</h2>
<p>Naast je eindcijfers kijkt de school naar het gemiddelde van al je CE-cijfers. Dat moet <b>5,5 of hoger</b> zijn, en het wordt niet afgerond. Een 5,49 is dus niet genoeg. Die regel geldt voor havo, vwo en vmbo.</p>
<p>Een voorbeeld met zes CE-vakken: 5,8 – 5,2 – 5,6 – 5,4 – 5,3 – 5,6. Samen 32,9, gedeeld door zes is {n(g_bad, 3)}. Gezakt, ook al kunnen je eindcijfers dankzij goede SE-cijfers allemaal voldoende zijn. Was die laatste 5,6 een 5,7 geweest, dan was het gemiddelde precies {n(g_ok, 2)} en was je geslaagd.</p>
<p>Juist daarom is een hoog SE-cijfer geen vrijbrief. Leerlingen met een sterk schoolexamen onderschatten deze regel het vaakst.</p>

<h2 id="havo-vwo">Wanneer ben je geslaagd? Havo en vwo</h2>
<p>Je moet tegelijk aan alle eisen voldoen:</p>
<ul><li>je CE-gemiddelde is onafgerond 5,5 of hoger;</li>
<li>voor Nederlands, Engels en wiskunde heb je maximaal één 5, en voor de andere kernvakken een 6 of hoger (bij C&amp;M zonder wiskunde tellen alleen Nederlands en Engels);</li>
<li>geen enkel eindcijfer is lager dan een 4;</li>
<li>lichamelijke opvoeding is ‘voldoende’ of ‘goed’;</li>
<li>je onvoldoendes vallen binnen de tabel hieronder.</li></ul>
{T_HV}
<p>Rekenvoorbeeld. Je eindcijfers zijn 6 (Nederlands), 5 (Engels), 6 (wiskunde), 5 (biologie), 7, 7 en een combinatiecijfer van 6. Twee vijfen, dus het gemiddelde telt: 42 gedeeld door 7 is {n(sum(comp) / 7)}. Precies genoeg. Was een van die zevens een 6 geweest, dan kwam je uit op {n(sum(comp2) / 7, 2)} en was je gezakt.</p>
<h3>Het combinatiecijfer</h3>
<p>Op het havo is het combinatiecijfer het gemiddelde van maatschappijleer, CKV, het profielwerkstuk en eventueel een paar keuzevakken. Welke vakken meetellen, bepaalt je school. Geen van die onderdelen mag lager zijn dan een 4, en het combinatiecijfer zelf ook niet. In de slaag-zakregeling telt het mee als één eindcijfer.</p>
<h3>Rekenen</h3>
<p>Heb je geen wiskunde in je pakket, dan maak je een schoolexamen rekenen. Dat moet je afleggen, maar het cijfer telt niet mee voor de uitslag.</p>

<h2 id="vmbo">Wanneer ben je geslaagd? Vmbo</h2>
<p>Ook op het vmbo moet je CE-gemiddelde minstens 5,5 zijn. Daarna verschilt het. Er is maar één kernvak met een eigen eis: <b>Nederlands moet minstens een 5</b> zijn. En compensatie gaat niet via een gemiddelde van 6,0, maar met een 7.</p>
{T_VM}
<p>Verder moeten lichamelijke opvoeding en de kunstvakken, inclusief CKV, ‘voldoende’ of ‘goed’ zijn. In de gemengde en theoretische leerweg geldt dat ook voor het profielwerkstuk. Geen eindcijfer mag lager zijn dan een 4.</p>
<p>Een voorbeeld uit de kaderberoepsgerichte leerweg: twee keer een 5, verder alleen zessen. Gezakt, want er zit geen 7 bij. Haal je voor je profielvak een 7 in plaats van een 6, dan ben je geslaagd.</p>

<h2 id="herkansen">Herkansen: wat telt dan?</h2>
<p>Je mag het centraal examen van één vak herkansen, in het tweede tijdvak. In 2026 was dat van 16 tot en met 23 juni. Het hoogste CE-cijfer van de twee telt, dus herkansen kan nooit slechter uitpakken. Daarna wordt je eindcijfer opnieuw berekend met je SE, en bepaalt de school de uitslag opnieuw.</p>
<p>Welk vak kies je? Reken het uit. Zit je met een CE-gemiddelde van 5,45 bij zes vakken, dan heb je in totaal 0,3 punt extra nodig (zes keer 0,05). Een vak waarin je CE veel lager was dan je SE geeft vaak de meeste ruimte. In de basis- en kaderberoepsgerichte leerweg mag je daarnaast ook het cspe van je beroepsgerichte vak opnieuw doen.</p>

<h2 id="cum-laude">Cum laude</h2>
<p>Op het havo slaag je met lof als het gemiddelde van de betreffende vakken 8,0 of hoger is en geen van die vakken lager is dan een 6 of ‘voldoende’. Welke vakken precies meetellen, verschilt per schooltype en leerweg; je examensecretaris weet het voor jouw pakket.</p>

<h2 id="tijdlijn">De examens van 2026 op een rij</h2>
<p>Het eerste tijdvak liep van 8 tot en met 27 mei 2026. De normering kwam op 11 juni, de uitslag van school meestal kort daarna. Het tweede tijdvak (de herkansingen) was van 16 tot en met 23 juni, met normering op 30 juni. De data voor 2027 maakt het CvTE bekend op examenblad.nl.</p>
'''

FAQ = [
    ('Hoe bereken je je eindcijfer?', 'Tel je SE-cijfer en CE-cijfer op en deel door twee. Rond af op een heel cijfer: eerste cijfer achter de komma 5 of hoger naar boven, 4 of lager naar beneden. Voorbeeld: SE 6,4 en CE 5,3 geeft 5,85, dus een 6.'),
    ('Welk CE-cijfer heb ik nodig voor een 6?', 'Minstens 11 min je SE-cijfer. Met een SE van 6,4 is dat een 4,6; met een SE van 5,2 een 5,8.'),
    ('Wordt 5,45 een 5 of een 6?', 'Een 5. Alleen het eerste cijfer achter de komma telt, en dat is een 4. Pas vanaf 5,50 wordt het een 6.'),
    ('Wordt het CE-gemiddelde afgerond?', 'Nee. Het gemiddelde van al je CE-cijfers moet onafgerond 5,5 of hoger zijn. Een 5,48 is niet genoeg.'),
    ('Mag ik twee vijfen hebben op het havo of vwo?', 'Ja, als de rest 6 of hoger is en het gemiddelde van je eindcijfers minstens 6,0 is. Bij Nederlands, Engels en wiskunde samen mag maar één 5 zitten.'),
    ('Mag ik een 4 hebben en toch slagen?', 'Op havo en vwo: één 4 met de rest 6 of hoger en een gemiddelde van minstens 6,0, of een 4 en een 5 met hetzelfde gemiddelde. Op het vmbo: één 4 als de rest 6 of hoger is en er minstens één 7 bij zit. Een 4 bij een kernvak op havo/vwo mag niet.'),
    ('Telt het SE of het CE zwaarder?', 'Bij vakken met een centraal examen tellen ze even zwaar: het eindcijfer is het gewone gemiddelde van de twee.'),
    ('Wat is de n-term?', 'Een correctie voor de moeilijkheid van het examen. Bij een moeilijk examen is hij hoger, zodat je met dezelfde score een hoger cijfer krijgt. Hij is minimaal 0 en meestal hoogstens 2.'),
    ('Kan herkansen mijn cijfer verlagen?', 'Nee. Het hoogste van je twee CE-cijfers voor dat vak telt.'),
    ('Wat zijn de slaagregels op het vmbo?', 'CE-gemiddelde minstens 5,5, Nederlands minstens een 5, geen eindcijfer onder de 4. Eén 5 mag; één 4 of twee 5en alleen als je ook minstens één 7 hebt. LO en kunstvakken moeten voldoende zijn.'),
]

art += '<h2 id="faq" style="margin-top:22px">Veelgestelde vragen</h2>' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + f'''
<p class="note">Bronnen (geraadpleegd {CHK}): <a href="https://wetten.overheid.nl/BWBR0045787/2025-10-01" rel="nofollow">Uitvoeringsbesluit WVO 2020, art. 3.32, 3.34, 3.35, 3.38 en 3.39</a>; <a href="https://www.examenblad.nl/2026/onderwerpen/uitslagbepaling-havo-vwo" rel="nofollow">Examenblad – Uitslagbepaling havo en vwo 2026</a>; <a href="https://www.examenblad.nl/2026/veelgestelde-vragen" rel="nofollow">Examenblad – Veelgestelde vragen 2026</a>; <a href="https://www.rijksoverheid.nl/themas/onderwijs/eindexamens/havo/eindexameneisen-havo" rel="nofollow">Rijksoverheid – Eindexameneisen havo</a>; <a href="https://www.rijksoverheid.nl/themas/onderwijs/eindexamens/vmbo/exameneisen-vmbo" rel="nofollow">Rijksoverheid – Exameneisen vmbo</a>; <a href="https://duo.nl/images/persmap-centraal-examen-2026.pdf" rel="nofollow">DUO – Persmap centraal examen 2026</a>. De voorbeelden zijn berekend met de formule van deze rekenmachine. De officiële uitslag bepaalt je school.</p>'''

NB = lambda t: re.sub(r'(\d) (%)', '\\1\u00a0\\2', t)
art = NB(art)

TITLE = 'Eindcijfer berekenen 2026 – SE en CE, afronden en slagen'
DESC = 'Bereken je eindcijfer uit SE en CE en zie welk CE-cijfer je nodig hebt voor een 6. Met de afrondingsregel, de 5,5-regel en de slaag-zakregeling.'

if __name__ == '__main__':
    for r_ in rows: print(r_)
    print(g_bad, g_ok, sum(comp) / 7, sum(comp2) / 7)
    out = build(P, TITLE, DESC, art, FAQ, form=form, calc=calc)
    add_top(out, [('Auteur', 'Hong Life Calculators'), ('Gecontroleerd', CHK), ('Bronnen', 'Uitvoeringsbesluit WVO 2020, CvTE, Rijksoverheid')],
            [('form', 'Rekenmachine'), ('voorbeelden', 'Voorbeelden'), ('afronden', 'De afrondingsregel'), ('nodig', 'Welk CE heb ik nodig?'),
             ('ce-gemiddelde', 'De 5,5-regel'), ('havo-vwo', 'Slagen havo en vwo'), ('vmbo', 'Slagen vmbo'), ('herkansen', 'Herkansen'),
             ('cum-laude', 'Cum laude'), ('tijdlijn', 'Examens 2026'), ('faq', 'Veelgestelde vragen')], 'Op deze pagina', views=('#out', 'nl'))
    print(out)
