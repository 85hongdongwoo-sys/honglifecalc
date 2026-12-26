"""/dk/braendstof-beregner.html (2026-12-15) — dansk, brændstofberegner.

Beregner (input-id'er dist, cons, fp, ppl bevares):
- Resultatet viser nu også pris pr. km, tur/retur, km/l (som danskere ofte bruger) og liter pr. person.
- Personer < 1 eller tomt felt tæller som 1; decimaler i personer rundes ned.
- Standardpris 14 kr./l er bibeholdt som regneeksempel: ingen officiel dansk standerpris (kr./l) kunne hentes i dag
  (Danmarks Statistik/Statistikbanken og EU Weekly Oil Bulletin kunne ikke åbnes). Siden siger tydeligt, at det er et eksempel.

Officielle kilder, kontrolleret 15.12.2026:
- Skattestyrelsen, Kørselsfradrag (befordringsfradrag): 2026: 0–24 km 0 kr., 25–120 km 3,17 kr., over 120 km 1,59 kr.;
  yderkommuner/visse småøer 3,51 kr.; 2027: 2,44 / 1,22 / 2,70 kr.; brofradrag Storebælt bil 110 kr., tog 15 kr.,
  Øresund bil 50 kr., tog 8 kr.; kræver over 24 km t/r; kun dage hvor man kører; ekstra fradrag for lav indkomst
  (2026: indkomst under 391.500 kr., maks. 30.800 kr.; 2027: 401.500 kr., maks. 15.400 kr.).
  https://skat.dk/borger/fradrag/koerselsfradrag/koerselsfradrag-befordringsfradrag
- Skattestyrelsen, Yderligere information om kørselsfradrag: liste over yderkommuner; de første 24 km = 76,08 kr. pr. dag i 2026.
  https://skat.dk/borger/fradrag/koerselsfradrag/yderligere-information-om-koerselsfradrag
- Skattestyrelsen (en), Deduction for transport: værdi ca. 26 %; kun dage man faktisk pendler (ikke hjemmearbejde, sygdom, ferie);
  forskudsopgørelse felt 417, årsopgørelse rubrik 51.
  https://skat.dk/en-us/individuals/deductions-and-allowances/deduction-for-transport/deduction-for-transport-between-home-and-work
- Skattestyrelsen (en), skattefri kørselsgodtgørelse 2026: 3,94 kr./km op til 20.000 km, 2,28 kr./km derover, cykel/knallert 0,64 kr./km.
  https://skat.dk/en-us/businesses/employees-and-pay/transport-allowance/taxable-and-tax-free-transport-allowance
- Danmarks Statistik, NYT nr. 319 (10.12.2026), Forbruger- og nettoprisindeks nov. 2026: inflation 2,3 %; brændstof bidrog
  0,48 procentpoint til årsstigningen; transport −2,6 % fra okt. til nov. https://www.dst.dk/Site/Dst/Udgivelser/nyt/GetPdf.aspx?cid=53349
Ikke brugt (kunne ikke bekræftes i dag): aktuel standerpris for benzin/diesel i kr./l; om L 104/L 105 (afgiftsnedsættelse fra
1.12.2026, Skattestyrelsen 18.11.2026: "forventes") er vedtaget — ft.dk kunne ikke åbnes.
"""
import sys; sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/dk/braendstof-beregner.html'
CHK = '15. december 2026'

form = ('<form class="card" id="form" onsubmit="return false"><h2>Dine tal</h2>'
        '<label class="f"><span>Afstand (km)</span><input id="dist" inputmode="decimal" value="500"></label>'
        '<label class="f"><span>Brændstofforbrug (l/100 km)</span><input id="cons" inputmode="decimal" value="7"></label>'
        '<label class="f"><span>Brændstofpris pr. liter (kr.)</span><input id="fp" inputmode="decimal" value="14"></label>'
        '<label class="f"><span>Antal personer, der deler udgiften</span><input id="ppl" inputmode="decimal" value="2"></label></form>')

calc = r'''function calc(){const d=num('dist'),c=num('cons'),p=num('fp'),k=Math.max(1,Math.floor(num('ppl'))),v=d*c/100,x=v*p;
 if(!d||!c||!p)return big(O.cost,'—','Udfyld afstand, forbrug og pris');
 const r=[[O.pp+(k>1?' ('+k+')':''),mf2(x/k)],[O.vol,nn(v,1)+' '+O.lit],['Pris pr. km',nn(c*p,1)+' øre'],['Svarer til',nn(100/c,1)+' km/l'],['Tur/retur',mf2(2*x),'t']];
 return big(O.cost,mf2(x),'for '+nn(d,0)+' km')+kv(r)}'''


def kr(x, d=2):
    return f'{x:,.{d}f}'.replace(',', 'X').replace('.', ',').replace('X', '.') + ' kr.'


def n(x, d=1):
    return f'{x:,.{d}f}'.replace(',', 'X').replace('.', ',').replace('X', '.')


def fuel(d, c, p, k=1):
    v = d * c / 100; x = v * p
    return v, x, x / max(1, int(k))


A = fuel(500, 7, 14, 2)
B = fuel(30, 6, 14)            # pendling 15 km hver vej
C = fuel(300, 5, 13, 4)        # København–Aarhus-ish tur i diesel, eksempelpris
D = fuel(1500, 6.5, 14, 4)     # ferie syd på
E = fuel(80, 8, 15, 3)
F = fuel(60, 6, 14)            # 60 km t/r pendling
for r in (A, B, C, D, E, F): print([round(t, 3) for t in r])

# kørselsfradrag 2026 / 2027 for 60 km t/r og 220 dage
fr26 = (60 - 24) * 3.17
fr27 = (60 - 24) * 2.44
yr26 = fr26 * 220
yr27 = fr27 * 220
fuel_yr = F[1] * 220
fr_long = (120 - 24) * 3.17 + (180 - 120) * 1.59   # 180 km t/r
print(fr26, fr27, yr26, yr27, fuel_yr, fr_long)

ex_rows = [
    ['Weekendtur (startværdier)', '500 km', '7,0 l', '14 kr.', '2', n(A[0], 1) + ' l', kr(A[1]), kr(A[2])],
    ['Pendling, 15 km hver vej', '30 km', '6,0 l', '14 kr.', '1', n(B[0], 1) + ' l', kr(B[1]), kr(B[2])],
    ['Dieselbil på langtur', '300 km', '5,0 l', '13 kr.', '4', n(C[0], 1) + ' l', kr(C[1]), kr(C[2])],
    ['Sommerferie sydpå', '1.500 km', '6,5 l', '14 kr.', '4', n(D[0], 1) + ' l', kr(D[1]), kr(D[2])],
    ['Kørsel til koncert', '80 km', '8,0 l', '15 kr.', '3', n(E[0], 1) + ' l', kr(E[1]), kr(E[2])],
]

price_tbl = table(['Forbrug', 'km/l', '13 kr./l', '14 kr./l', '15 kr./l', '16 kr./l'],
                  [[n(c, 1) + ' l/100 km', n(100 / c, 1)] + [kr(c * p) for p in (13, 14, 15, 16)] for c in (4.5, 5.5, 6.5, 7.5, 9.0)])

BOX = ('<p class="hl-ans" style="background:#F3F8FF;border:1px solid #D6E6FD;border-radius:12px;padding:12px 14px;margin:0 0 14px;line-height:1.6">'
       'Brændstofudgift = afstand × forbrug ÷ 100 × literpris. 500 km i en bil, der bruger 7 liter pr. 100 km, koster '
       f'<b>{kr(A[1])}</b> ved en eksempelpris på 14 kr. pr. liter, {kr(A[2])} hver, hvis I er to. '
       'Kører du over 24 km om dagen til arbejde, giver Skattestyrelsen i 2026 et kørselsfradrag på 3,17 kr. pr. km mellem 25 og 120 km.</p>')

FAQ = [
    ('Hvordan beregner jeg brændstofprisen for en tur?',
     f'Gang afstanden med forbruget og del med 100, så har du literne. Gang literne med prisen. 500 km × 7 ÷ 100 = {n(A[0], 0)} liter, og {n(A[0], 0)} × 14 kr. = {kr(A[1])}.'),
    ('Hvordan omregner jeg km/l til l/100 km?',
     'Del 100 med tallet. En bil, der kører 20 km/l, bruger 100 ÷ 20 = 5 l/100 km. Kører den 14 km/l, er det 7,1 l/100 km. Beregneren viser også km/l i resultatet.'),
    ('Hvad koster det at køre 100 km?',
     f'Forbruget gange literprisen. 6,5 l/100 km til 14 kr. giver {kr(6.5 * 14)}. Ved 16 kr. pr. liter bliver det {kr(6.5 * 16)}. Se tabellen ovenfor for flere forbrug.'),
    ('Hvordan deler man benzinpenge med passagerer?',
     f'Det mest almindelige er at dele med alle i bilen, chaufføren medregnet. 80 km med 8 l/100 km til 15 kr. koster {kr(E[1])}, altså {kr(E[2])} pr. person, når I er tre.'),
    ('Hvor meget er kørselsfradraget i 2026?',
     'De første 24 km om dagen giver intet fradrag. Fra 25 til 120 km får du 3,17 kr. pr. km, og over 120 km 1,59 kr. Bor du i en yderkommune eller på visse småøer, er satsen 3,51 kr. for alt over 24 km. '
     'Fradraget gives kun for de dage, du faktisk kører til arbejde.'),
    ('Hvor meget falder kørselsfradraget i 2027?',
     f'Satsen for 25–120 km går ned til 2,44 kr. og for over 120 km til 1,22 kr. Med 60 km om dagen i alt bliver fradraget {kr(fr27)} pr. dag mod {kr(fr26)} i 2026.'),
    ('Hvad er kørselsfradraget værd i kroner?',
     f'Skattestyrelsen anslår værdien til cirka 26 % af fradraget. Et fradrag på {kr(yr26, 0)} om året giver altså omkring {kr(yr26 * 0.26, 0)} mindre i skat.'),
    ('Kan jeg få fradrag for broen?',
     'Ja. Kører du over Storebæltsbroen i bil, er brofradraget 110 kr. pr. tur; i tog 15 kr. Over Øresundsbroen er det 50 kr. i bil og 8 kr. med tog. Satserne er de samme i 2026 og 2027.'),
    ('Hvad er den skattefri kørselsgodtgørelse i 2026?',
     'Kører du i egen bil for arbejdsgiveren, kan du få 3,94 kr. pr. km skattefrit op til 20.000 km om året og 2,28 kr. pr. km derover. På cykel eller knallert er satsen 0,64 kr. Det er noget andet end kørselsfradraget for turen til og fra arbejde.'),
    ('Hvorfor passer mit forbrug ikke med bilens oplyste tal?',
     'Fabrikkens tal kommer fra en standardiseret test. Kulde, korte ture, motorvejsfart og tagboks trækker forbruget op. Det mest ærlige tal får du ved at tanke fuldt, notere kilometerne og dele de tankede liter med kørte km ved næste fulde tank.'),
]

SRC = (f'<p class="note">Kilder (kontrolleret {CHK}): '
       '<a href="https://skat.dk/borger/fradrag/koerselsfradrag/koerselsfradrag-befordringsfradrag" rel="nofollow">Skattestyrelsen – Kørselsfradrag, satser 2026 og 2027</a>; '
       '<a href="https://skat.dk/borger/fradrag/koerselsfradrag/yderligere-information-om-koerselsfradrag" rel="nofollow">Skattestyrelsen – Yderligere information om kørselsfradrag</a>; '
       '<a href="https://skat.dk/en-us/individuals/deductions-and-allowances/deduction-for-transport/deduction-for-transport-between-home-and-work" rel="nofollow">Skattestyrelsen – Deduction for transport</a>; '
       '<a href="https://skat.dk/en-us/businesses/employees-and-pay/transport-allowance/taxable-and-tax-free-transport-allowance" rel="nofollow">Skattestyrelsen – Skattefri kørselsgodtgørelse 2026</a>; '
       '<a href="https://www.dst.dk/Site/Dst/Udgivelser/nyt/GetPdf.aspx?cid=53349" rel="nofollow">Danmarks Statistik – Forbruger- og nettoprisindeks november 2026</a>. '
       'Alle eksempler er regnet med beregnerens egen formel; literpriserne er eksempler, ikke dagens pris. Uden ansvar.</p>')

ART = BOX + f'''<h2 id="regn">Sådan regner beregneren</h2>
<p>Det er to gangestykker. Først finder beregneren ud af, hvor mange liter turen kræver: kilometer gange forbrug, delt med 100. Så ganger den literne med prisen pr. liter. Er I flere, deles beløbet med antallet af personer.</p>
<p>Med tallene, der står i felterne, når du åbner siden: 500 km i en bil, der bruger 7 liter pr. 100 km, kræver {n(A[0], 0)} liter. Til 14 kr. pr. liter bliver det <b>{kr(A[1])}</b>. To personer betaler {kr(A[2])} hver. Skal I hjem igen, er det det dobbelte, og det viser beregneren også.</p>
<p>Prisen på 14 kr. i feltet er et regneeksempel, ikke dagens pris. Benzinprisen i Danmark skifter flere gange om ugen og er forskellig fra tank til tank, så skriv den pris, du ser på standeren eller i din tank-app.</p>

<h2 id="kml">km/l eller l/100 km?</h2>
<p>I Danmark siger de fleste, at bilen “kører 18 km/l”. Beregneren bruger den anden måde, liter pr. 100 km, fordi det er den, der står i typegodkendelsen og på de fleste bilers display. Omregningen er nem: del 100 med tallet.</p>
{table(['km pr. liter', 'liter pr. 100 km'], [['10 km/l', '10,0'], ['12,5 km/l', '8,0'], ['15 km/l', n(100 / 15, 1)], ['18 km/l', n(100 / 18, 1)], ['20 km/l', '5,0'], ['25 km/l', '4,0']])}
<p>Læg mærke til, at forskellen mellem 20 og 25 km/l kun er 1 liter pr. 100 km, mens forskellen mellem 10 og 12,5 km/l er 2 liter. Når en bil i forvejen er sparsommelig, sparer du færre kroner ved at gøre den endnu mere sparsommelig.</p>

<h2 id="eksempler">Eksempler på ture</h2>
<p>Alle tal er regnet med formlen ovenfor. Literpriserne er eksempler mellem 13 og 15 kr., så du kan se, hvor meget prisen betyder.</p>
<div id="ex-table">{table(['Tur', 'Afstand', 'Forbrug', 'Pris/l', 'Personer', 'Liter', 'I alt', 'Pr. person'], ex_rows)}</div>
<p>Sommerferien er der, hvor det for alvor løber op: 1.500 km giver {n(D[0], 0)} liter og {kr(D[1])} bare til brændstof, én vej. Fire i bilen gør det til {kr(D[2])} pr. person. Broafgift, vejafgifter i udlandet og parkering kommer oveni.</p>
<p>Pendling ser billig ud dag for dag. 15 km hver vej koster {kr(B[1])} om dagen, men på 220 arbejdsdage bliver det {kr(B[1] * 220, 0)} om året. Og ved den afstand får du intet kørselsfradrag, for de første 24 km om dagen tæller ikke.</p>

<h2 id="pris100">Hvad koster 100 km?</h2>
<p>Tabellen viser prisen for 100 km ved forskellige forbrug og literpriser. Brug den til hurtigt at sammenligne to biler, eller til at se, hvad en krone mere pr. liter betyder.</p>
{price_tbl}
<p>Tommelfingerregel: hver liter, bilen bruger pr. 100 km, koster omkring 14 øre pr. km, når literprisen er 14 kr. En bil på 4,5 l/100 km kører altså for cirka 63 øre pr. km i brændstof, en på 9 liter for det dobbelte.</p>

<h2 id="fradrag">Kørselsfradrag 2026 og 2027</h2>
<p>Kører du langt til arbejde, kan du trække en del af transporten fra i skat. Det hedder kørselsfradrag (befordringsfradrag), og det afhænger ikke af, hvad du betaler for benzinen. Det er en fast sats pr. km.</p>
{table(['Kilometer pr. dag (tur/retur)', '2026', '2027'], [
    ['0–24 km', '0 kr.', '0 kr.'],
    ['25–120 km', '3,17 kr. pr. km', '2,44 kr. pr. km'],
    ['Over 120 km', '1,59 kr. pr. km', '1,22 kr. pr. km'],
    ['Over 24 km i yderkommuner og visse småøer', '3,51 kr. pr. km', '2,70 kr. pr. km'],
])}
<p>Et eksempel med 30 km hver vej, altså 60 km om dagen. I 2026 trækkes de første 24 km fra, og resten giver fradrag: (60 − 24) × 3,17 = <b>{kr(fr26)}</b> pr. dag. På 220 arbejdsdage bliver det {kr(yr26, 0)}. Skattestyrelsen sætter værdien af fradraget til cirka 26 %, så du sparer i omegnen af {kr(yr26 * 0.26, 0)} i skat. Brændstoffet til de samme ture koster til sammenligning {kr(fuel_yr, 0)} med 6 l/100 km og 14 kr. pr. liter.</p>
<p>I 2027 falder satsen. Den samme tur giver så {kr(fr27)} pr. dag, eller {kr(yr27, 0)} om året. Pendlere med lang vej får altså mindre retur fra næste år, og det er værd at huske, når du ændrer forskudsopgørelsen for 2027.</p>
<p>Bor du langt fra jobbet, gælder den lave sats over 120 km. 90 km hver vej (180 km om dagen) giver i 2026: (120 − 24) × 3,17 + (180 − 120) × 1,59 = {kr(fr_long)} pr. dag.</p>
<p>Tre ting, folk ofte overser. Fradraget gælder kun de dage, du faktisk kører på arbejde, ikke hjemmearbejdsdage, sygedage eller ferie. Det skal skrives i forskudsopgørelsen (felt 417) og tjekkes igen på årsopgørelsen (rubrik 51). Og har du lav indkomst, findes et ekstra fradrag: i 2026 for indkomster under 391.500 kr.</p>

<h3>Brofradrag</h3>
<p>Krydser du Storebælt eller Øresund på vej til arbejde, får du et særskilt brofradrag pr. tur. Det er det samme i 2026 og 2027.</p>
{table(['Bro', 'Bil eller motorcykel', 'Tog eller anden offentlig transport'], [['Storebæltsbroen', '110 kr.', '15 kr.'], ['Øresundsbroen', '50 kr.', '8 kr.']])}

<h3>Hvilke kommuner er yderkommuner?</h3>
<p>Den højere sats gælder blandt andet for Brønderslev, Frederikshavn, Hjørring, Jammerbugt, Læsø, Morsø, Norddjurs, Skive, Struer, Sønderborg, Thisted, Tønder, Vesthimmerland og Aabenraa i Jylland, og for Bornholm, Faaborg-Midtfyn, Guldborgsund, Langeland, Lolland, Odsherred, Samsø, Slagelse, Svendborg, Vordingborg og Ærø. Dertil kommer en række småøer som Endelave, Tunø og Mandø. Den fulde liste står hos Skattestyrelsen.</p>

<h2 id="godt">Kørselsgodtgørelse: når arbejdsgiveren betaler</h2>
<p>Kører du i din egen bil for arbejdet, for eksempel ud til kunder, kan arbejdsgiveren give dig skattefri kørselsgodtgørelse, også kaldet kørepenge. I 2026 er satsen 3,94 kr. pr. km op til 20.000 km om året og 2,28 kr. pr. km derover. Cykel, knallert og EU-knallert giver 0,64 kr. pr. km.</p>
<p>Sammenlign med beregneren: en bil på 6 l/100 km bruger ved 14 kr. pr. liter for {n(6 * 14, 0)} øre brændstof pr. km. Kørepengene skal også dække slid, dæk, forsikring og værditab, så det er helt normalt, at satsen ligger et godt stykke over selve brændstofprisen. Kørsel mellem hjem og fast arbejdsplads giver ikke kørepenge; der er det kørselsfradraget, der gælder.</p>

<h2 id="dele">Del udgiften uden ballade</h2>
<p>Blandt venner er det simpleste at dele brændstoffet med alle i bilen, chaufføren medregnet. Nogle lægger broafgift og parkering oveni, og det er fint, så længe det er aftalt, før I kører.</p>
<p>Skal en kollega med på samkørsel hver dag, så regn på en hel måned i stedet for at dele tur for tur. 30 km frem og tilbage hver dag i 21 arbejdsdage, 6 l/100 km og 14 kr. pr. liter giver {kr(B[1] * 21)} om måneden. Halvdelen hver er {kr(B[1] * 21 / 2)}. Et fast månedligt beløb via MobilePay er nemmere end at holde regnskab.</p>
<p>En ærlig bemærkning: brændstof er kun en del af, hvad en bil koster. Når nogen spørger, om det kan betale sig at køre i stedet for at tage toget, hører forsikring, ejerafgift, service og værditab med. Denne beregner svarer bevidst kun på brændstofdelen.</p>

<h2 id="spar">Få forbruget ned</h2>
<p>Farten betyder mest. Luftmodstanden stiger kraftigt med hastigheden, så 110 km/t i stedet for 130 på motorvejen kan skære mærkbart af forbruget på en langtur. Rolig acceleration og at slippe speederen i god tid før rødt lys hjælper også.</p>
<p>Tjek dæktrykket, især når det bliver koldt. For lavt tryk øger rullemodstanden. Tag tagboksen og cykelholderen af, når de ikke bruges. Og husk, at korte ture med kold motor om vinteren altid bruger mere end det, der står i bilens papirer.</p>
<p>Vil du kende dit rigtige forbrug, så tank fuldt, nulstil tripmåleren, og tank fuldt igen næste gang. Tankede liter ÷ kørte km × 100 er dit tal. 42 liter på 650 km giver {n(42 / 650 * 100, 1)} l/100 km, eller {n(650 / 42, 1)} km/l.</p>

<h2 id="priser">Hvad sker der med priserne?</h2>
<p>Danmarks Statistik offentliggjorde 10. december 2026 forbrugerprisindekset for november. Inflationen var 2,3 % år til år, og brændstof var en af de varer, der trak mest op: 0,48 procentpoint af stigningen kom derfra. Fra oktober til november faldt priserne på transport dog med 2,6 %. Kort sagt: brændstof er dyrere end for et år siden, men har været på vej ned den seneste måned.</p>
<p>Derfor står der ikke en fast “dagens pris” på denne side. Prisen ændrer sig hurtigere, end en side kan opdateres, og den varierer mellem selskaber og egne. Brug standerprisen eller selskabernes egne app-priser, når du regner.</p>
<h2 id="faq" style="margin-top:22px">Ofte stillede spørgsmål</h2>''' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + SRC

TITLE = 'Brændstofberegner 2026 – pris pr. tur, pr. person og kørselsfradrag'
DESC = ('Beregn brændstofprisen for turen, pr. km og pr. person, omregn km/l, og se kørselsfradraget 2026 og 2027 (3,17 kr. og 2,44 kr. pr. km).')

if __name__ == '__main__':
    print(len(TITLE), len(DESC))
    out = build(P, TITLE, DESC, ART, FAQ, form=form, calc=calc)
    add_top(out, [('Lavet af', 'Hong Life Calculators'), ('Kontrolleret', CHK), ('Kilder', 'Skattestyrelsen, Danmarks Statistik')],
            [('form', 'Beregner'), ('regn', 'Sådan regner den'), ('kml', 'km/l og l/100 km'), ('eksempler', 'Eksempler'),
             ('pris100', 'Pris for 100 km'), ('fradrag', 'Kørselsfradrag 2026/2027'), ('godt', 'Kørselsgodtgørelse'),
             ('dele', 'Del udgiften'), ('spar', 'Spar brændstof'), ('priser', 'Prisudviklingen'), ('faq', 'Spørgsmål')],
            'På denne side', views=('#ex-table', 'da'))
    print(out)
