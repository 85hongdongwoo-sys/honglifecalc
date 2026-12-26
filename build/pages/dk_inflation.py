"""/dk/inflationsberegner.html (2026-12-16) — dansk, inflationsberegner.

Beregner (input-id'er A, r, y bevares):
- Resultatet viser nu fremtidig pris, samlet prisstigning, købekraften af beløbet, hvor mange kroner der skal til
  for at bevare købekraften, fordoblingstid og en lille år-for-år-tabel.
- Tomme/negative år giver en besked i stedet for 1-tal; ikke-hele år (fx 2,5) virker.
- Den gamle note "månedlig rentetilskrivning" var forkert for en inflationsberegner (prisstigning regnes årligt) og er væk.

Officielle kilder, kontrolleret 16.12.2026:
- Danmarks Statistik, NYT nr. 319 (10.12.2026) "Forbrugerprisindeks nov. 2026": FPI 2,3 % år/år, nettoprisindeks 3,0 %,
  HICP 2,3 %, kerneinflation 1,4 %; indeks nov. 102,83 (2025=100); fra okt. til nov. −0,3 %; okt.: FPI 2,2 %, kerne 1,7 %.
  Årsbidrag: husleje +0,52, brændstof +0,48, el +0,44 procentpoint; fødevarer −0,20. https://www.dst.dk/nyt/53349
- Danmarks Statistik emneside FPI: næste offentliggørelse 11.1.2027. https://www.dst.dk/en/statistik/emner/oekonomi/prisindeks/forbrugerprisindeks
- Årsgennemsnit: 2022 7,7 % (højeste siden 1982, 10,1 %) https://www.dst.dk/nyt/39966 ; 2023 3,3 % https://www.dst.dk/nyt/46411 ;
  2024 1,4 % https://www.dst.dk/nyt/48524 ; 2025 1,9 % https://www.dst.dk/nyt/51961
- Danmarks Nationalbank: officielle renter uændrede siden 11.9.2026 (indskudsbevis 2,10 %, udlån 2,25 %)
  https://www.nationalbanken.dk/da/viden-og-nyheder/presse/arkiv/2026/valuta-og-likviditet-samt-maanedsbalance-november-2026-02-12-2026
- Nationalbanken: indlån uden binding ca. 0,4 %, med binding 1,15 % (sep. 2026)
  https://www.nationalbanken.dk/da/viden-og-nyheder/data-og-statistik/bank-og-realkredit/indlaan/20261027-renten-stiger-paa-indlaan-med-binding
- Nationalbanken: fastkurspolitik siden 1982, centralkurs 746,038 kr. pr. 100 euro, ±2,25 %, ECB-mål tæt på 2 % på mellemlang sigt.
  https://www.nationalbanken.dk/da/vores-arbejde/stabile-priser-pengepolitik-og-dansk-oekonomi/bliv-klogere-paa-inflation-renter-og-fastkurspolitik
Ikke brugt: årsgennemsnit før 2022 (Statistikbanken/api.statbank.dk kunne ikke åbnes i dag).
"""
import math
import sys; sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/dk/inflationsberegner.html'
CHK = '16. december 2026'

form = ('<form class="card" id="form" onsubmit="return false"><h2>Dine tal</h2>'
        '<label class="f"><span>Beløb i dag (kr.)</span><input id="A" inputmode="decimal" value="6.800"></label>'
        '<label class="f"><span>Årlig inflation (%)</span><input id="r" inputmode="decimal" value="2"><small>Danmarks Statistik målte 2,3 % i november 2026. Over mange år er 2 % et almindeligt bud.</small></label>'
        '<label class="f"><span>År</span><input id="y" inputmode="decimal" value="10"><small>Halve år med komma, fx 2,5.</small></label></form>')

calc = r'''function calc(){const A=num('A'),r=num('r')/100,y=num('y');
 if(!A||y<=0)return big(O.fut,'—','Skriv et beløb og et antal år over 0');
 if(r<=-1)return big(O.fut,'—','Inflationen skal være over −100 %');
 const g=Math.pow(1+r,y),rows=[['Købekraft af '+mf(A)+' om '+nn(y,1)+' år',mf(A/g)],['Pengene mister i værdi',pc(1-1/g,1)],['Prisen stiger med',mf(A*g-A),'pos']];
 if(r>0)rows.push(['Priserne fordobles efter','ca. '+nn(Math.log(2)/Math.log(1+r),1)+' år']);
 const t=[],st=Math.max(1,Math.round(y/10));for(let k=st;k<=Math.floor(y);k+=st){const q=Math.pow(1+r,k);t.push([k,mf(A*q),mf(A/q)])}
 return big(O.fut,mf(A*g),O.cum+': '+pc(g-1,1))+kv(rows)+(t.length>1?tb(['År','Samme vare koster','Købekraft af beløbet'],t):'')}'''


def kr(x, d=0):
    return f'{x:,.{d}f}'.replace(',', 'X').replace('.', ',').replace('X', '.') + ' kr.'


def n(x, d=1):
    return f'{x:,.{d}f}'.replace(',', 'X').replace('.', ',').replace('X', '.')


def fut(a, r, y):
    return a * (1 + r / 100) ** y


def pp(a, r, y):
    return a / (1 + r / 100) ** y


# standard
F0 = fut(6800, 2, 10); C0 = (1.02 ** 10 - 1) * 100; PP0 = pp(6800, 2, 10)
print(F0, C0, PP0)
# akkumuleret 2022-2025 (DST årsgennemsnit)
acc = 1.077 * 1.033 * 1.014 * 1.019
print('acc', acc)
# eksempler
ex = []
for lab, a, r, y in [('Indkøbskurv pr. uge', 1000, 2, 5), ('Husleje pr. måned', 9000, 2.3, 10), ('Månedsløn før skat', 35000, 2, 10),
                     ('Opsparing', 100000, 2, 20), ('Startværdier', 6800, 2, 10), ('Bil', 250000, 3, 8)]:
    ex.append([lab, kr(a), n(r, 1) + ' %', str(y), kr(fut(a, r, y)), kr(pp(a, r, y))])
for e in ex: print(e)

# opsparing med 0,4 % og 1,15 % mod 2 % inflation, 5 år
s04 = 100000 * 1.004 ** 5; s115 = 100000 * 1.0115 ** 5
real04 = s04 / 1.02 ** 5; real115 = s115 / 1.02 ** 5
print(s04, real04, s115, real115)
real_r04 = (1.004 / 1.023 - 1) * 100
real_r21 = (1.021 / 1.023 - 1) * 100
print(real_r04, real_r21)
# løn: 35.000 kr. og 2,3 %
raise_needed = 35000 * 0.023
print(raise_needed)
# fordobling
dbl = {r: math.log(2) / math.log(1 + r / 100) for r in (1, 2, 3, 4, 7.7)}
print(dbl)
# 3 % i 10 år
c3 = (1.03 ** 10 - 1) * 100
print(c3)
# 2,3 % i et år på 6.800
y1 = 6800 * 1.023
# tabel: pris om x år for 1.000 kr
rate_rows = [[n(r, 1) + ' %'] + [kr(fut(1000, r, y)) for y in (5, 10, 20, 30)] for r in (1, 2, 2.3, 3, 5)]
pow_rows = [[n(r, 1) + ' %'] + [kr(pp(1000, r, y)) for y in (5, 10, 20, 30)] for r in (1, 2, 3, 5)]

BOX = ('<p class="hl-ans" style="background:#F3F8FF;border:1px solid #D6E6FD;border-radius:12px;padding:12px 14px;margin:0 0 14px;line-height:1.6">'
       'Inflationen i Danmark var <b>2,3 %</b> i november 2026 (forbrugerprisindekset, Danmarks Statistik 10. december 2026). '
       f'Med 2 % om året koster noget, der i dag koster 6.800 kr., {kr(F0)} om 10 år, en samlet stigning på {n(C0, 1)} %. '
       f'Omvendt kan 6.800 kr. til den tid kun købe det, der i dag koster {kr(PP0)}.</p>')

FAQ = [
    ('Hvad er inflationen i Danmark lige nu?',
     'Forbrugerprisindekset steg 2,3 % fra november 2025 til november 2026. Det er Danmarks Statistiks seneste tal, offentliggjort 10. december 2026. I oktober var den 2,2 %. Næste tal (for december) kommer 11. januar 2027.'),
    ('Hvordan regner man inflation ud over flere år?',
     f'Man ganger med (1 + inflation) én gang for hvert år, ikke bare inflation gange år. 3 % i 10 år er 1,03 ganget med sig selv 10 gange, altså en stigning på {n(c3, 1)} %, ikke 30 %.'),
    ('Hvad er 100.000 kr. værd om 20 år?',
     f'Med 2 % inflation om året har 100.000 kr. om 20 år samme købekraft som {kr(pp(100000, 2, 20))} i dag. Ligger pengene på en konto uden rente, mister de altså omkring en tredjedel af deres værdi.'),
    ('Hvor meget skal min løn stige for at følge med inflationen?',
     f'Mindst lige så meget som priserne. Tjener du 35.000 kr. om måneden før skat, og stiger priserne 2,3 %, skal lønnen op med cirka {kr(raise_needed)} om måneden, før du har samme købekraft som året før. Skat og fradrag er ikke regnet med.'),
    ('Hvad er forskellen på forbrugerprisindeks og nettoprisindeks?',
     'Forbrugerprisindekset (FPI) måler de priser, du betaler i butikken, med moms og afgifter. Nettoprisindekset måler priserne uden afgifter, og tilskud er trukket fra. I november 2026 steg FPI 2,3 % og nettoprisindekset 3,0 %.'),
    ('Hvad er kerneinflation?',
     'Det er inflationen uden energi og uforarbejdede fødevarer, som svinger meget fra måned til måned. Kerneinflationen var 1,4 % i november 2026 og 1,7 % i oktober. Den viser bedre, hvordan priserne bevæger sig i det lange løb.'),
    ('Hvad var inflationen i 2022, 2023, 2024 og 2025?',
     'Målt som årsgennemsnit: 7,7 % i 2022, 3,3 % i 2023, 1,4 % i 2024 og 1,9 % i 2025. 2022 var den højeste årlige stigning siden 1982, hvor den var 10,1 %.'),
    ('Hvorfor faldt priserne fra oktober til november, når inflationen er 2,3 %?',
     'De to tal måler noget forskelligt. Fra oktober til november faldt forbrugerprisindekset 0,3 %, mest fordi sommerhusleje, pakkerejser og flybilletter blev billigere efter sæsonen. Inflationen sammenligner med samme måned sidste år, og dér var priserne 2,3 % højere.'),
    ('Hvor lang tid går der, før priserne er fordoblet?',
     f'Del 70 med inflationen, så har du et godt bud. Ved 2 % tager det cirka 35 år ({n(dbl[2], 1)} år præcist), ved 3 % cirka {n(dbl[3], 0)} år. Med inflationen fra 2022 på 7,7 % ville det kun have taget {n(dbl[7.7], 1)} år.'),
    ('Kan jeg bruge beregneren baglæns, altså til gamle priser?',
     'Til et groft bud, ja: brug feltet "Købekraft af beløbet". Men den gennemsnitlige inflation varierer meget fra år til år, så vil du vide præcist, hvad en pris fra et bestemt år svarer til i dag, skal du bruge Danmarks Statistiks egne indekstal for de år.'),
]

SRC = (f'<p class="note">Kilder (kontrolleret {CHK}): '
       '<a href="https://www.dst.dk/nyt/53349" rel="nofollow">Danmarks Statistik – Forbrugerprisindeks november 2026</a>; '
       '<a href="https://www.dst.dk/en/statistik/emner/oekonomi/prisindeks/forbrugerprisindeks" rel="nofollow">Danmarks Statistik – Forbrugerprisindeks</a>; '
       '<a href="https://www.dst.dk/nyt/39966" rel="nofollow">DST – december 2022</a>, '
       '<a href="https://www.dst.dk/nyt/46411" rel="nofollow">december 2023</a>, '
       '<a href="https://www.dst.dk/nyt/48524" rel="nofollow">december 2024</a>, '
       '<a href="https://www.dst.dk/nyt/51961" rel="nofollow">december 2025</a> (årsgennemsnit); '
       '<a href="https://www.nationalbanken.dk/da/vores-arbejde/stabile-priser-pengepolitik-og-dansk-oekonomi/bliv-klogere-paa-inflation-renter-og-fastkurspolitik" rel="nofollow">Danmarks Nationalbank – inflation, renter og fastkurspolitik</a>; '
       '<a href="https://www.nationalbanken.dk/da/viden-og-nyheder/data-og-statistik/bank-og-realkredit/indlaan/20261027-renten-stiger-paa-indlaan-med-binding" rel="nofollow">Nationalbanken – indlånsrenter</a>; '
       '<a href="https://www.nationalbanken.dk/da/viden-og-nyheder/presse/arkiv/2026/valuta-og-likviditet-samt-maanedsbalance-november-2026-02-12-2026" rel="nofollow">Nationalbanken – officielle renter</a>. '
       'Eksemplerne er regnet med beregnerens egen formel. Fremtidig inflation er et skøn, ikke en prognose.</p>')

hist = table(['År', 'Inflation (årsgennemsnit)', '100 kr. i året før svarer til'],
             [['2022', '7,7 %', '107,70 kr.'], ['2023', '3,3 %', '103,30 kr.'], ['2024', '1,4 %', '101,40 kr.'], ['2025', '1,9 %', '101,90 kr.']])

now = table(['Mål (november 2026)', 'Stigning på 12 måneder'],
            [['Forbrugerprisindeks (FPI)', '2,3 %'], ['Nettoprisindeks', '3,0 %'], ['EU-harmoniseret (HICP)', '2,3 %'],
             ['Kerneinflation (uden energi og uforarbejdede fødevarer)', '1,4 %'], ['Ændring fra oktober til november (FPI)', '−0,3 %']])

ART = BOX + f'''<h2 id="regn">Sådan regner beregneren</h2>
<p>Skriv et beløb, en årlig inflation og et antal år. Beregneren lægger inflationen oven i prisen ét år ad gangen, så hvert års stigning også gælder sidste års stigning. Det er derfor, priser over lang tid stiger mere, end man lige tror.</p>
<p>Tag tallene, der står i felterne: 6.800 kr. og 2 % i 10 år. Efter det første år koster det samme 6.936 kr. Efter ti år er prisen <b>{kr(F0)}</b>. Det er {n(C0, 1)} % mere, ikke 20 %, fordi de sidste år regnes af et større beløb.</p>
<p>Beregneren viser også det omvendte, nemlig købekraften. Har du 6.800 kr. i en skuffe i ti år, kan de til sidst købe det, der i dag koster {kr(PP0)}. Formlen er den samme, bare med division: beløb ÷ (1 + inflation)<sup>år</sup>.</p>
<p>Fremtidig inflation kender ingen. 2 % er et fornuftigt bud over mange år, fordi Danmark via fastkurspolitikken følger euroområdet, hvor Den Europæiske Centralbank sigter mod en inflation tæt på 2 % på mellemlang sigt. Prøv gerne både 2 og 3 %, så ser du spændet.</p>

<h2 id="nu">Inflationen i Danmark lige nu</h2>
<p>Danmarks Statistik offentliggør forbrugerprisindekset omkring den 10. i hver måned. Tallene for november 2026 kom 10. december:</p>
{now}
<p>Det, der trak mest op over året, var husleje (0,52 procentpoint af de 2,3 %), brændstof (0,48) og el (0,44). Fødevarer trak den anden vej: de var med til at sænke inflationen med 0,20 procentpoint. Med andre ord er det især bolig og energi, der er blevet dyrere det seneste år, mens maden er steget mindre end resten.</p>
<p>Indekstallet for november var 102,83 med 2025 som basisår (2025 = 100). Det betyder, at den samme kurv af varer og tjenester i november 2026 kostede 2,83 % mere end i gennemsnittet af 2025.</p>

<h2 id="aar">Inflationen de seneste år</h2>
<p>Ser man på hele år, har det været en ujævn tur. 2022 skiller sig ud: prisstigningen var den højeste siden 1982.</p>
{hist}
<p>Lægger man de fire år sammen, bliver det til {n((acc - 1) * 100, 1)} %. Det, der i gennemsnit kostede 100 kr. i 2021, kostede altså omkring {n(acc * 100, 0)} kr. i 2025. Har din løn ikke steget tilsvarende i samme periode, har du mistet købekraft, også selvom lønsedlen viser et større tal end før.</p>

<h2 id="eksempler">Eksempler på fremtidige priser</h2>
<p>Her er nogle almindelige beløb regnet frem. Inflationen er et bud, ikke en prognose; 2,3 % er dagens tal, 2 % er det lange gennemsnit, mange regner med.</p>
<div id="ex-table">{table(['Hvad', 'I dag', 'Inflation', 'År', 'Pris til den tid', 'Købekraft af dagens beløb'], ex)}</div>
<p>Huslejen er værd at kigge på. 9.000 kr. om måneden bliver til {kr(fut(9000, 2.3, 10))}, hvis den følger en inflation på 2,3 % i ti år. Mange lejekontrakter har en klausul om årlig regulering, så her rammer inflationen direkte, ikke kun i teorien.</p>
<p>Lønnen er den anden side af samme sag. 35.000 kr. i dag har om ti år samme købekraft som {kr(pp(35000, 2, 10))} nu, hvis lønnen står stille. Derfor er det et bedre spørgsmål at stille ved lønforhandlingen, om stigningen er over eller under inflationen, end om den er stor eller lille.</p>

<h3>1.000 kr. om 5, 10, 20 og 30 år</h3>
<p>Prisen på noget, der i dag koster 1.000 kr.:</p>
{table(['Inflation', '5 år', '10 år', '20 år', '30 år'], rate_rows)}
<p>Og købekraften af 1.000 kr., der ligger stille:</p>
{table(['Inflation', '5 år', '10 år', '20 år', '30 år'], pow_rows)}

<h2 id="opsparing">Inflation og din opsparing</h2>
<p>Her bliver det konkret. Ifølge Nationalbanken gav private kunders indlån uden binding omkring 0,4 % i rente i 2026. Med binding lå gennemsnittet på 1,15 % i september. Begge dele er under inflationen på 2,3 %.</p>
<p>Realrenten er renten fratrukket inflationen. Den er det, der fortæller, om du reelt bliver rigere. Med 0,4 % i rente og 2,3 % inflation er realrenten cirka {n(real_r04, 1)} %. Pengene vokser på kontoen, men kan købe mindre hvert år.</p>
<p>Et regneeksempel: 100.000 kr. på en konto med 0,4 % i fem år bliver til {kr(s04)}. Med 2 % inflation om året har det samme beløb kun en købekraft som {kr(real04)} i dag. Med 1,15 % i rente bliver det {kr(s115)}, svarende til {kr(real115)} i dagens penge. Bedre, men stadig under.</p>
<p>Det betyder ikke, at alle penge skal i aktier. En buffer til uforudsete udgifter skal kunne hæves med det samme, og der er en lille negativ realrente prisen for tryghed. Men penge, du ikke skal bruge de næste mange år, taber værdi, hvis de bare står. Vil du regne på, hvad en højere rente gør over tid, så brug <a href="/dk/renters-rente-beregner.html">renters rente-beregneren</a>.</p>
<p>Til sammenligning ligger Nationalbankens egen rente på indskudsbeviser på 2,10 % (uændret siden 11. september 2026). Den rente er for banker, ikke for private, men den forklarer, hvorfor bankernes renter på bundne indlån er steget en smule i år.</p>

<h2 id="fordobling">Hvornår er priserne fordoblet?</h2>
<p>Der er en tommelfingerregel, der er god at kende: del 70 med inflationen. Svaret er cirka det antal år, der går, før priserne er dobbelt så høje.</p>
{table(['Inflation om året', 'Fordobling efter (præcist)', 'Med 70-reglen'], [[n(r, 1) + ' %', n(dbl[r], 1) + ' år', n(70 / r, 1) + ' år'] for r in (1, 2, 3, 4, 7.7)])}
<p>Ved 2 % er priserne altså dobbelt så høje om 35 år. Det er en arbejdstid. En 30-årig, der sparer op til pension, bør derfor tænke i købekraft og ikke i kroner. 1 mio. kr. ved pensionsalderen lyder af meget, men er ved 2 % inflation over 35 år kun det halve værd i dagens penge.</p>

<h2 id="indeks">Hvilket indeks skal jeg bruge?</h2>
<p>Danmarks Statistik laver tre prisindeks, og de giver ikke altid samme tal.</p>
<p><b>Forbrugerprisindekset</b> (FPI) er det, man i daglig tale kalder inflationen. Det måler de priser, du faktisk betaler, med moms og afgifter. Brug det, når du vil vide, hvad dine penge kan købe.</p>
<p><b>Nettoprisindekset</b> er priserne uden afgifter, og med tilskud trukket fra. Det steg 3,0 % frem til november 2026, mere end FPI. Det ser man typisk i kontrakter, hvor man ikke vil have, at en ændring i en afgift slår igennem på prisen. Står der "nettoprisindeks" i din lejekontrakt, er det det tal, der gælder for dig.</p>
<p><b>HICP</b> er EU's fælles opgørelse, så landene kan sammenlignes. Den var også 2,3 % i november.</p>
<p>Og så er der kerneinflationen på 1,4 %, som er FPI uden energi og uforarbejdede fødevarer. Den bruges af økonomer til at se, om prisstigningerne er brede eller kun skyldes nogle få varer, der svinger.</p>

<h2 id="fejl">Typiske fejl</h2>
<p>Den mest almindelige fejl er at gange inflationen med antal år. 2 % i 20 år er ikke 40 %, men {n((1.02 ** 20 - 1) * 100, 1)} %. Forskellen vokser jo længere tid, der går.</p>
<p>Den næste er at tro, at din egen inflation er den samme som landets. Indekset er et gennemsnit for alle husholdninger. Bor du til leje og kører meget i bil, har du mærket mere end 2,3 % det seneste år, fordi netop husleje og brændstof steg. Spiser du meget hjemme og bor i egen bolig med fast rente, har du måske mærket mindre.</p>
<p>Og så er der månedstallet. Når priserne falder 0,3 % fra én måned til den næste, er det ikke deflation. Det er sæsonen. Sammenlign altid med samme måned året før, som Danmarks Statistik gør.</p>
<h2 id="faq" style="margin-top:22px">Ofte stillede spørgsmål</h2>''' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + SRC

TITLE = 'Inflationsberegner 2026 – fremtidig pris og købekraft (inflation 2,3 %)'
DESC = 'Regn ud, hvad en pris er om 5, 10 eller 20 år, og hvad dine penge er værd. Med Danmarks Statistiks inflation: 2,3 % i november 2026.'

if __name__ == '__main__':
    print(len(TITLE), len(DESC))
    out = build(P, TITLE, DESC, ART, FAQ, form=form, calc=calc)
    add_top(out, [('Lavet af', 'Hong Life Calculators'), ('Kontrolleret', CHK), ('Kilder', 'Danmarks Statistik, Danmarks Nationalbank')],
            [('form', 'Beregner'), ('regn', 'Sådan regner den'), ('nu', 'Inflationen lige nu'), ('aar', 'De seneste år'),
             ('eksempler', 'Eksempler'), ('opsparing', 'Inflation og opsparing'), ('fordobling', 'Fordobling af priser'),
             ('indeks', 'Hvilket indeks?'), ('fejl', 'Typiske fejl'), ('faq', 'Spørgsmål')],
            'På denne side', views=('#ex-table', 'da'))
    print(out)
