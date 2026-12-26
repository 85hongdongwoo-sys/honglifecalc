"""Danmark – momsberegner (dansk side for forbrugere og små virksomheder), beriget 17. december 2026.
Skrevet selvstændigt – ikke en oversættelse af /dk/vat-calculator.html (den engelske side følger en udenlandsk freelancer
med EU- og ikke-EU-kunder; denne side tager butikspriser, håndværkertilbud, hobbysalg, en frisørs halvårsmoms og julefrokost).

Sidens formel (genskrevet nedenfor som moms()): uden moms -> netto = a, brutto = a x (1 + r); inkl. moms -> netto = a / (1 + r),
brutto = a; moms = brutto - netto; momsandel = moms / brutto. Id'er a, mode, r bevaret.

Ændringer i beregneren (form= / calc= til build()):
- Standardværdien var "1,000" (dansk læst: 1 krone, men regnet som 1.000). Nu "1.000".
- Ny sats 0 % (momsfritaget, omvendt betalingspligt, eksport): netto = brutto, moms 0.
- Procent vises nu med mellemrum ("25 %") som på dansk.
- Selve 25 %-beregningen var korrekt. Samme kode findes på /dk/vat-calculator.html, /no/vat-calculator.html,
  /no/mva-kalkulator.html, /se/vat-calculator.html, /se/momskalkylator.html: ingen regnefejl. /se/momskalkylator.html har en
  forkert etiket på bruttorækken -> build/patch_se_moms_label.py (deploy-trin).

Officielle kilder, tjekket 17. december 2026:
- info.skat.dk, Den juridiske vejledning 2026-2, D.A.9 Momssatsen ML § 33 (https://info.skat.dk/data.aspx?oid=1921136):
  25 pct. af afgiftsgrundlaget = 20 pct. af prisen inkl. moms; én sats; visse leverancer 0 pct.
- JV 2026-2 D.A.14.1.2 (https://info.skat.dk/data.aspx?oid=2049565) og D.A.14.2.2.2 (https://info.skat.dk/data.aspx?oid=2397878):
  50.000 kr. i et kalenderår eller det foregående kalenderår; pligt fra det tidspunkt grænsen overskrides; leverancen der
  får omsætningen over grænsen er momspligtig (eksempel 51.500 kr.); eksempel 2: 55.000 året før -> ingen fritagelse;
  nye virksomheder angiver 0 for året før; frivillig registrering mulig.
- skat.dk (en) momsperioder og frister (opdateret 28.4.2026): halvår < 5 mio. kr., kvartal 5-50 mio., måned > 50 mio.;
  nyregistrerede kvartal; 2. halvår 2026: 1.3.2027; 3. kvt. 2026: 1.12.2026; 4. kvt. 2026: 1.3.2027; nov. 2026: 28.12.2026.
- skat.dk start-up-guide moms (opdateret 16.11.2026): kvartal for nystartede, frist 2 måneder og 1 dag efter kvartalet,
  foreløbig fastsættelse koster 1.400 kr.
- skat.dk Momsfradrag for forplejning og hotel (opdateret 4.11.2025): julefrokost/personalefest på restaurant 25 % af
  momsen, rejser og konferencer 25 %, hotelværelse 100 %, morgenmad 25 %, underholdning 0 %.
- JV D.A.5 Momsfritagelser uden fradragsret ML § 13 (https://info.skat.dk/data.aspx?oid=1921132).
- skat.dk Intro til lønsumsafgift (opdateret 18.9.2025): læger, tandlæger, fysioterapeuter, psykologer, banker, taxi;
  grænse 80.000 kr. på 12 måneder.
- info.skat.dk A.B.3.3.1.6 Forenklede fakturaer: under 3.000 kr.; moms kan angives som 20 % af prisen inkl. moms;
  fuld faktura ved ydelser til private på 5.000 kr. eller mere inkl. moms, og når en momsregistreret køber beder om det.
- SKM2026.86.SR (https://info.skat.dk/data.aspx?oid=2460662): bibliotekspenge ikke momspligtige, royalties momsfritaget (forfatter).
- retsinformation.dk LOV nr 1001 af 17/11/2026 (Indførelse af nulmoms på bøger): loven findes; ikrafttræden og omfang
  kunne ikke læses i den officielle tekst i dag.
Udeladt (ikke bekræftet officielt i dag): startdato og omfang for nulmoms på bøger (pressen skriver 1.7.2027), 0 % på aviser,
EU's småvirksomhedsordning 100.000 euro, OSS-grænsen, rubriknavne i momsangivelsen, lønsumsafgiftens satser, frist for 1. halvår.
"""
import sys
sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/dk/momsberegner.html'
CHK = '17. december 2026'
R = 0.25


def moms(a, r=R, ex=True):
    net = a if ex else a / (1 + r)
    gross = a * (1 + r) if ex else a
    return net, gross - net, gross


def kr(x, d=2):
    s = f'{x:,.{d}f}'.replace(',', '#').replace('.', ',').replace('#', '.')
    return s + ' kr.'


# Tabel 1: butikspriser inkl. moms
T1 = []
for a in [49.95, 199, 899, 4999, 24995]:
    n, v, g = moms(a, ex=False)
    T1.append([kr(a), kr(n), kr(v)])
# Tabel 2: erhvervspriser ekskl. moms
T2 = []
for a in [100, 400, 1000, 7999, 85000]:
    n, v, g = moms(a)
    T2.append([kr(a), kr(v), kr(g)])

# Eksempler
TV = moms(7999, ex=False)                 # fjernsyn
KOK = moms(85000)                         # køkkentilbud ekskl. moms
assert KOK == (85000, 21250, 106250)
JF = moms(12000, ex=False)                # julefrokost inkl. moms
JF_FR = JF[1] * 0.25
assert round(JF[1], 2) == 2400 and JF_FR == 600
# frisør, halvår
F_SALG = 310000                           # omsætning inkl. moms i halvåret
F_KOEB = 62500                            # køb inkl. moms
F_UD = moms(F_SALG, ex=False)[1]
F_IND = moms(F_KOEB, ex=False)[1]
assert F_UD == 62000 and F_IND == 12500
F_BET = F_UD - F_IND
# hobby: keramik
K_MD = 3800
assert K_MD * 12 == 45600
# forkert: trække 25 % fra
FORKERT = 4999 * 0.75
RIGTIG = moms(4999, ex=False)[0]
assert round(RIGTIG, 2) == 3999.2

ex_rows = [
    ['Fjernsyn i en butik', '7.999 kr. inkl. moms', kr(TV[0]), kr(TV[1]), kr(TV[2])],
    ['Tilbud på nyt køkken', '85.000 kr. ekskl. moms', kr(KOK[0]), kr(KOK[1]), kr(KOK[2])],
    ['Julefrokost på restaurant', '12.000 kr. inkl. moms', kr(JF[0]), kr(JF[1]), kr(JF[2])],
    ['Frisørens salg i et halvår', '310.000 kr. inkl. moms', kr(F_SALG - F_UD), kr(F_UD), kr(F_SALG)],
    ['Frisørens køb i samme halvår', '62.500 kr. inkl. moms', kr(F_KOEB - F_IND), kr(F_IND), kr(F_KOEB)],
]

form = ('<form class="card" id="form" onsubmit="return false"><h2>Pris</h2><label class="f"><span>Beløb (kr.)</span>'
        '<input id="a" inputmode="decimal" value="1.000"></label><label class="f"><span>Beløbet …</span>'
        '<select id="mode" style="width:100%;max-width:100%;min-width:0;text-overflow:ellipsis">'
        '<option value="ex" selected>Beløbet er uden moms – læg moms til</option>'
        '<option value="in">Beløbet er inkl. moms – træk momsen ud</option></select></label>'
        '<label class="f"><span>Momssats</span><select id="r" style="width:100%;max-width:100%;min-width:0;text-overflow:ellipsis">'
        '<option value="25" selected>25 % – dansk standardsats</option>'
        '<option value="0">0 % – momsfri, omvendt betalingspligt eller eksport</option></select></label></form>')

calc = r"""function calc(){const a=num('a'),r=+$('r').value/100,ex=$('mode').value==='ex';
 const p=(x,d)=>pc(x,d).replace('%',' %');
 const net=ex?a:a/(1+r),gross=ex?a*(1+r):a,v=gross-net;
 return big(ex?'Pris inkl. moms':'Pris uden moms',mf(ex?gross:net,2),'Moms '+mf(v,2)+' ved '+p(r,0))+kv([['Pris uden moms',mf(net,2)],['Moms '+p(r,0),mf(v,2),'neg'],['Pris inkl. moms',mf(gross,2)],['Momsens andel af prisen inkl. moms',p(gross?v/gross:0,2)]])}
"""

FAQ = [
    ('Hvordan regner jeg momsen ud af en pris?',
     'Del prisen med 1,25. Det du får, er prisen uden moms. Momsen er resten. Af 1.000 kr. inkl. moms er 800 kr. pris og 200 kr. moms.'),
    ('Hvorfor er momsen 20 % og ikke 25 %?',
     'De 25 % lægges oven i prisen uden moms. 100 kr. + 25 kr. = 125 kr., og 25 kr. er en femtedel af 125 kr. Derfor er momsen altid 20 % af den pris, du betaler i butikken.'),
    ('Hvordan lægger jeg moms til?',
     'Gang med 1,25. 400 kr. ekskl. moms bliver til 500 kr. inkl. moms.'),
    ('Hvad er momssatsen i Danmark i 2026?',
     '25 %. Danmark har kun én sats. Der findes ingen nedsat moms på mad, hotel eller restaurant, men nogle ydelser er helt fritaget.'),
    ('Hvornår skal man momsregistreres?',
     'Når salget af momspligtige varer og ydelser kommer over 50.000 kr. i et kalenderår. Var du over grænsen sidste år, skal du være registreret hele dette år.'),
    ('Hvornår skal momsen betales for 4. kvartal 2026?',
     'Senest 1. marts 2027. Har du halvårsmoms, er fristen for 2. halvår 2026 også 1. marts 2027.'),
    ('Hvad sker der, hvis jeg glemmer momsangivelsen?',
     'Skattestyrelsen fastsætter et foreløbigt beløb, og det koster et gebyr på 1.400 kr. oveni. Sæt fristerne i kalenderen.'),
    ('Kan firmaet trække momsen fra på julefrokosten?',
     'Kun en fjerdedel. Ved en julefrokost på restaurant til 12.000 kr. inkl. moms er momsen 2.400 kr., og firmaet kan trække 600 kr. fra.'),
    ('Er der moms hos lægen og tandlægen?',
     'Nej, sundhedsydelser er momsfritaget. Det samme gælder fx forsikring, bank, bus og tog og udlejning af boliger. Mange af de virksomheder betaler i stedet lønsumsafgift.'),
    ('Bliver bøger momsfri?',
     'Folketinget har vedtaget nulmoms på bøger (lov nr. 1001 af 17. november 2026). I december 2026 er der stadig 25 % moms på bøger. Hold øje med skat.dk for den dato, hvor nulmomsen gælder.'),
]

art = f'''
<p>Moms er den afgift, der ligger i næsten alt, du køber. I butikken er den allerede regnet med i prisen. Hos håndværkeren og i erhvervsbutikker står prisen tit uden moms, og så kommer der 25 % oveni. Beregneren klarer begge veje.</p>

<h2 id="tommelfinger">To tal, du skal huske: 1,25 og 0,8</h2>
<p>Skal du lægge moms til, ganger du med 1,25. Skal du finde prisen uden moms, ganger du med 0,8 (eller deler med 1,25, det giver det samme). Momsen i en pris inkl. moms er altid en femtedel af prisen, altså 20 %.</p>
<p>Den klassiske fejl er at trække 25 % fra. Tag et sofabord til 4.999 kr. Trækker du 25 % fra, får du {kr(FORKERT)}. Den rigtige pris uden moms er {kr(RIGTIG)}. Forskellen er {kr(RIGTIG - FORKERT)}, og i et regnskab bliver det hurtigt til mange penge.</p>

<h2 id="butik">Butikspriser: hvor meget er moms?</h2>
<p>Her er priser, som du ser dem på hylden. Tallene i midten er, hvad butikken selv beholder, før den sender momsen videre til staten.</p>
{table(['Pris inkl. moms', 'Pris uden moms', 'Heraf moms'], T1)}
<p>Og den anden vej. Sådan ser det ud, når et firma, en grossist eller en håndværker giver en pris uden moms.</p>
{table(['Pris ekskl. moms', 'Moms 25 %', 'Pris inkl. moms'], T2)}

<h2 id="eksempler">Fem regnestykker fra hverdagen</h2>
<div id="ex-table">{table(['Situation', 'Udgangspunkt', 'Uden moms', 'Moms', 'Inkl. moms'], ex_rows)}</div>
<h3>Fjernsynet</h3>
<p>Et fjernsyn koster 7.999 kr. Af dem er {kr(TV[1])} moms. Det er ikke noget, du kan få tilbage som privatperson. Men køber du det til dit firma og er momsregistreret, kan du trække momsen fra, og så koster det reelt {kr(TV[0])}.</p>
<h3>Køkkentilbuddet, der ser billigere ud end det er</h3>
<p>En køkkenforhandler giver et tilbud på 85.000 kr. Med småt står der "ekskl. moms". Den rigtige pris for dig er <b>{kr(KOK[2])}</b>. Mange tilbud fra håndværkere og leverandører er skrevet til erhvervskunder, og så er momsen ikke med. Spørg altid, før du sammenligner to tilbud: er det med eller uden moms?</p>
<p>Når arbejdet er færdigt, skal du have en fuld faktura. Det gælder altid ved ydelser til private på 5.000 kr. eller mere inkl. moms. Gem den sammen med betalingen.</p>
<h3>Julefrokosten</h3>
<p>Et lille firma holder julefrokost på en restaurant for 12.000 kr. inkl. moms. Momsen er {kr(JF[1])}, men firmaet må kun trække en fjerdedel fra: <b>{kr(JF_FR)}</b>. Resten er en almindelig udgift. Underholdning, fx en tryllekunstner eller billetter til en koncert, giver slet ikke momsfradrag.</p>
<h3>Frisøren med halvårsmoms</h3>
<p>Mette har en frisørsalon med en omsætning langt under 5 mio. kr. om året. Hun afregner derfor moms hvert halve år. I andet halvår 2026 har hun taget 310.000 kr. ind fra kunderne, alt inkl. moms. Momsen er en femtedel: {kr(F_UD)}. Hun har købt shampoo, farver, en ny stol og betalt el, i alt 62.500 kr. inkl. moms. Her er købsmomsen {kr(F_IND)}.</p>
<p>Hun skal betale forskellen, <b>{kr(F_BET)}</b>, senest 1. marts 2027. Husleje til en privat udlejer har typisk ingen moms, så den kommer ikke med i købsmomsen.</p>
<p>Et godt råd til Mette og alle andre små virksomheder: Sæt en femtedel af hver indbetaling fra kunder over på en særskilt konto. Så står pengene klar, når fristen kommer.</p>

<h2 id="registrering">Skal du momsregistreres? Grænsen på 50.000 kr.</h2>
<p>Sælger du varer eller ydelser for højst <b>50.000 kr.</b> om året, behøver du ikke at være momsregistreret. Grænsen gælder kalenderåret. Du skal også have været under grænsen året før. Starter du helt fra nul, regnes året før som 0 kr.</p>
<p>Lad os tage Sofie. Hun laver keramik ved siden af sit job og sælger for omkring 3.800 kr. om måneden. Det giver 45.600 kr. på et år. Hun er under grænsen og lægger ikke moms på. Hun kan til gengæld heller ikke trække moms fra på ler og glasur.</p>
<p>Sælger hun i 2026 for mere, og summen ryger over 50.000 kr. i november, skal hun lægge moms på fra det salg, der fik hende over grænsen. Alle salg derefter er momspligtige. Og fordi 2026 var over grænsen, gælder fritagelsen heller ikke i 2027, selv om hun sælger mindre.</p>
<p>Det omvendte sker også: man kan godt melde sig frivilligt. Det giver mening, hvis man mest sælger til andre firmaer og køber dyrt udstyr. Sælger man til private, er det som regel en fordel at blive under grænsen, fordi priserne så kan være 20 % lavere end hos en momsregistreret konkurrent.</p>
<p>Bemærk, at grænsen er for den momspligtige omsætning. Salg af momsfritagne ydelser tæller ikke med.</p>

<h2 id="perioder">Momsperioder og frister</h2>
{table(['Periode', 'Hvem', 'Næste frister'], [
    ['Halvår', 'Omsætning under 5 mio. kr. om året, og du har angivet og betalt til tiden', '2. halvår 2026: 1. marts 2027'],
    ['Kvartal', '5–50 mio. kr. om året, og nystartede virksomheder', '3. kvt. 2026: 1. december 2026 · 4. kvt. 2026: 1. marts 2027'],
    ['Måned', 'Over 50 mio. kr. om året', 'november 2026: 28. december 2026 · december 2026: 25. januar 2027'],
])}
<p>Nystartede virksomheder følger normalt kvartalerne. Fristen er 2 måneder og 1 dag efter kvartalets udgang.</p>
<p>Glemmer du at angive, fastsætter Skattestyrelsen et foreløbigt beløb, og det koster et gebyr på 1.400 kr. Så det kan betale sig at sætte en påmindelse i kalenderen.</p>

<h2 id="momsfri">Hvad er der ikke moms på?</h2>
<p>Nogle ydelser er momsfritaget efter momslovens § 13. Fritaget betyder ikke det samme som 0 %. En momsfritaget virksomhed lægger ikke moms på, men den kan heller ikke trække moms fra på sine egne indkøb.</p>
<p>Listen er længere, end de fleste tror. Her er de vigtigste: sundhed (læge, tandlæge, sygehus), social forsorg, undervisning, udlejning og salg af fast ejendom, forsikring, bank og andre finansielle ydelser, personbefordring som bus, tog og taxa, postydelser, lotteri og spil, bedemænd og visse kulturelle og sportslige aktiviteter.</p>
<p>Mange momsfritagne virksomheder betaler i stedet lønsumsafgift. Det gælder fx læger, tandlæger, fysioterapeuter, psykologer, banker og taxavognmænd. Man skal registreres, når grundlaget for lønsumsafgift kommer over 80.000 kr. på 12 måneder.</p>
<p>En lille detalje for forfattere: Skatterådet har i et bindende svar fra 2026 slået fast, at en forfatters royalties var momsfritaget, og at bibliotekspenge slet ikke er momspligtige.</p>

<h2 id="kvittering">Kvitteringer og fakturaer</h2>
<p>Ved salg under 3.000 kr. er en forenklet faktura nok, typisk den bon, du får i butikken. Den skal vise sælgerens navn, adresse og CVR-nummer, et fortløbende nummer, dato, hvad der er solgt, og beløbet med moms. Momsen må gerne skrives som "20 % af prisen inkl. moms". Er du selv momsregistreret og beder om en fuld faktura, skal du have den.</p>

<h2 id="boger">Bøger: nulmoms er vedtaget</h2>
<p>Bøger har hidtil haft fuld moms i Danmark. Det er ved at ændre sig. Folketinget har vedtaget lov nr. 1001 af 17. november 2026 om nulmoms på bøger. I december 2026 beskriver Skattestyrelsens juridiske vejledning stadig kun én sats på 25 %, så en roman til 299,95 kr. indeholder i dag {kr(moms(299.95, ex=False)[1])} i moms. Sælger du bøger, så vent på Skattestyrelsens vejledning om startdato og hvilke bøger der er omfattet, før du ændrer priserne.</p>

<h2 id="faq" style="margin-top:22px">Ofte stillede spørgsmål</h2>
''' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + f'''
<p class="note">Kilder (tjekket {CHK}): <a href="https://info.skat.dk/data.aspx?oid=1921136" rel="nofollow">Skattestyrelsen – Den juridiske vejledning 2026-2, D.A.9 Momssatsen (ML § 33)</a>; <a href="https://info.skat.dk/data.aspx?oid=2049565" rel="nofollow">D.A.14.1.2 Anmeldelse til registrering</a>; <a href="https://info.skat.dk/data.aspx?oid=2397878" rel="nofollow">D.A.14.2.2.2 Særordningen for små virksomheder (50.000 kr.)</a>; <a href="https://skat.dk/en-us/businesses/vat/deadlines-filing-vat-returns-and-paying-vat" rel="nofollow">skat.dk – momsperioder og frister</a>; <a href="https://skat.dk/erhverv/guides-og-webinarer-til-start-ups/start-up-med-skat/for-virksomheder/moms/del-1-bliv-klar" rel="nofollow">skat.dk – nystartet virksomhed, moms</a>; <a href="https://skat.dk/erhverv/moms/fradrag-for-moms/udgifter-du-kan-faa-momsfradrag-for/momsfradrag-for-forplejning-og-hotel" rel="nofollow">skat.dk – momsfradrag for forplejning og hotel</a>; <a href="https://info.skat.dk/data.aspx?oid=1921132" rel="nofollow">D.A.5 Momsfritagelser (ML § 13)</a>; <a href="https://skat.dk/erhverv/loensumsafgift/intro-til-loensumsafgift" rel="nofollow">skat.dk – lønsumsafgift</a>; <a href="https://info.skat.dk/data.aspx?oid=2068791" rel="nofollow">A.B.3.3.1.6 Forenklede fakturaer</a>; <a href="https://info.skat.dk/data.aspx?oid=2460662" rel="nofollow">SKM2026.86.SR (forfatter, royalties)</a>; <a href="https://www.retsinformation.dk/eli/lta/2026/1001" rel="nofollow">Retsinformation – lov nr. 1001 af 17/11/2026 (nulmoms på bøger)</a>. Eksemplerne er regnet med sidens egen formel. Kun til orientering, ikke skatterådgivning.</p>'''

TITLE = 'Momsberegner 2026 – læg 25 % moms til eller træk den fra'
DESC = 'Regn moms ud på sekunder: gang med 1,25 eller 0,8. 50.000 kr.-grænsen, momsfrister 2026/27, fradrag for julefrokost og eksempler.'

out = build(P, TITLE, DESC, art, FAQ, form=form, calc=calc)
add_top(out, [('Af', 'Hong Life Calculators'), ('Tjekket', CHK), ('Kilder', 'Skattestyrelsen, momsloven, Retsinformation')],
        [('form', 'Beregner'), ('tommelfinger', '1,25 og 0,8'), ('butik', 'Butikspriser'), ('eksempler', 'Fem regnestykker'),
         ('registrering', 'Grænsen på 50.000 kr.'), ('perioder', 'Momsperioder og frister'), ('momsfri', 'Momsfrie ydelser'),
         ('kvittering', 'Kvitteringer'), ('boger', 'Bøger'), ('faq', 'Spørgsmål')],
        'På denne side', views=('#ex-table', 'da'))
print(out)
print(TV, KOK, JF, JF_FR, F_UD, F_IND, F_BET, FORKERT, RIGTIG)
