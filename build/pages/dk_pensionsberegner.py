"""/dk/pensionsberegner.html (2026-12-16) — dansk, pensionsberegner (målopsparing med udtræksprocent).

Beregner (input-id'er E, w, S, m, r bevares; nye: P, b, pal, inf):
- Fejl: den gamle beregner så bort fra folkepensionen (målet var hele forbruget ÷ udtræksprocent: 6.750.000 kr. med
  standardtallene). Nu trækkes folkepension og anden fast pension fra først (felt P, standard = fuld folkepension for
  enlige 2027: 16.672 kr. × 12 = 200.064 kr.).
- Fejl: målet var i dagens kroner, men opsparingen voksede med det nominelle afkast. Nu regnes med realt afkast
  (afkast efter PAL-skat og inflation), så alt er i dagens kroner. Den månedlige opsparing antages at følge priserne.
- Fejl: årsafkastet blev delt med 12 og tilskrevet hver måned (6 % blev 6,17 %). Nu bruges (1 + r)^(1/12) − 1.
- Nyt: PAL-skat 15,3 % på afkastet (kan slås fra), fødselsår -> folkepensionsalder (borger.dk-tabel), opsparing ved
  folkepensionsalderen og samlet månedlig indkomst før skat, 5-års-tabel, besked hvis folkepensionen dækker forbruget.

Officielle kilder, kontrolleret 16.12.2026:
- borger.dk, "Når du får folkepension": pr. måned før skat 2027: grundbeløb 7.729, pensionstillæg enlig 8.943 /
  gift-samlevende 4.576, i alt 16.672 / 12.305; 2026: 7.544, 8.729 / 4.467, i alt 16.273 / 12.011.
  Indkomstgrænser pensionstillæg 2027: enlig 100.800 (bortfalder over 448.100, 30,9 %); samlevende m. pensionist
  201.900 (545.100, 16 %); samlevende m. ikke-pensionist 201.900 (373.500, 32 %). 2026: 99.200/438.200; 198.800/533.800;
  198.800/366.400. 54 % af ikke-pensionist-samlevers indkomst ses bort fra. Arbejdsindkomst påvirker hverken grundbeløb
  eller pensionstillæg. Ratepension, arbejdsmarkedspension, ATP, nettokapitalindkomst, aktieindkomst (udbytte over
  5.000 kr.) kan nedsætte tillægget. Folkepension er skattepligtig.
  https://www.borger.dk/pension-og-efterloen/folkepension-oversigt/naar-du-er-paa-folkepension
- borger.dk, "Før du går på folkepension": folkepensionsalder 67 (født 1.7.1955–31.12.1962), 68 (1963–1966),
  69 (1967–1970), 70 (1971 eller senere); fuld pension kræver bopæl i 9/10 af tiden fra 15 år til pensionsalder;
  mindst 3 års bopæl. https://www.borger.dk/pension-og-efterloen/folkepension-oversigt/foer-du-gaar-paa-folkepension
- Skattestyrelsen, fradrag for pensionsindbetalinger: ratepension + ophørende livrente op til 68.700 kr. i 2026
  (65.500 kr. i 2025). https://skat.dk/borger/pension-og-efterloen/fradrag-for-indbetalinger-til-pension
- Skattestyrelsen, aldersopsparing: 9.900 kr. i 2026 (9.400 i 2025); maks. 7 år til folkepensionsalder: 64.200 kr. i 2026
  (61.200 i 2025); intet fradrag, skattefri udbetaling; 20 % ved udbetaling før tid; 15,3 % skat af afkastet (PAL).
  https://skat.dk/borger/pension-og-efterloen/aldersopsparing-og-aldersforsikring
- Danmarks Statistik, Forbrugerprisindeks: inflation 2,3 % i nov. 2026 (offentliggjort 10.12.2026).
  https://www.dst.dk/da/Statistik/emner/oekonomi/prisindeks/forbrugerprisindeks
Ikke brugt: 2027-lofter for ratepension og aldersopsparing (kun fundet hos banker/rådgivere, ikke på skat.dk/skm.dk i dag);
marginalskat/skatteværdi af fradraget (kommuneskat varierer); ældrecheck; ATP-beløb; middellevetid.
"""
import json, os
import sys; sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/dk/pensionsberegner.html'
CHK = '16. december 2026'
FP27 = 16672 * 12   # fuld folkepension enlig 2027, kr./år før skat

form = ('<form class="card" id="form" onsubmit="return false"><h2>Dine tal</h2>'
        '<label class="f"><span>Fødselsår</span><input id="b" inputmode="numeric" value="1990"><small>Bruges til din folkepensionsalder (67–70 år efter borger.dk).</small></label>'
        '<label class="f"><span>Årligt forbrug som pensionist, før skat (kr.)</span><input id="E" inputmode="decimal" value="300.000"></label>'
        '<label class="f"><span>Folkepension og anden fast pension pr. år, før skat (kr.)</span><input id="P" inputmode="decimal" value="200.064">'
        '<small>Fuld folkepension 2027: 200.064 kr. for enlige, 147.660 kr. pr. person for gifte og samlevende. Skriv 0 for at regne uden.</small></label>'
        '<label class="f"><span>Udtræksprocent (%)</span><input id="w" inputmode="decimal" value="4"></label>'
        '<label class="f"><span>Nuværende opsparing (kr.)</span><input id="S" inputmode="decimal" value="340.000"></label>'
        '<label class="f"><span>Månedlig opsparing (kr.)</span><input id="m" inputmode="decimal" value="6.800"><small>Din egen plus arbejdsgiverens indbetaling.</small></label>'
        '<label class="f"><span>Forventet årligt afkast før skat (%)</span><input id="r" inputmode="decimal" value="6"></label>'
        '<label class="chk"><input type="checkbox" id="pal" checked> Træk PAL-skat (15,3 %) fra afkastet</label>'
        '<label class="f"><span>Inflation (%)</span><input id="inf" inputmode="decimal" value="2"><small>Alle beløb vises i dagens kroner. Danmarks Statistik målte 2,3 % i november 2026.</small></label></form>')

calc = r'''function calc(){const E=num('E'),Pf=Math.max(0,num('P')),w=num('w')/100,S=num('S'),m=num('m'),by=Math.round(num('b'));
 if(!E||w<=0)return big(O.tgt,'—','Skriv et forbrug og en udtræksprocent over 0');
 const need=Math.max(0,E-Pf),tgt=need/w;
 if(need<=0)return big(O.tgt,mf(0),'Folkepension og fast pension dækker forbruget')+kv([['Forbrug pr. år',mf(E)],['Fast pension pr. år',mf(Pf)]]);
 const pal=$('pal')&&$('pal').checked?0.153:0,rn=num('r')/100*(1-pal),inf=num('inf')/100;
 if(inf<=-1)return big(O.tgt,'—','Inflationen skal være over −100 %');
 const rr=(1+rn)/(1+inf)-1,i=Math.pow(1+rr,1/12)-1;
 let bal=S,k=0;while(bal<tgt&&k<1200){bal=bal*(1+i)+m;k++}
 const yr=2026,age=by>1900&&by<=yr?yr-by:0,pa=by<=1962?67:by<=1966?68:by<=1970?69:70,mp=age?Math.max(0,(pa-age)*12):0;
 let x=S;const t=[];for(let j=1;j<=mp;j++){x=x*(1+i)+m;if(j%60===0||j===mp)t.push([yr+j/12|0,age?(age+j/12).toFixed(0):'',mf(x)])}
 const sub=k>=1200?O.never:O.yrs+': '+nn(k/12,1)+(age?' (alder ca. '+nn(age+k/12,0)+')':'');
 const rows=[['Du skal selv dække pr. år',mf(need)],[O.rule,pc(w,1)],['Realt afkast (efter PAL-skat og inflation)',pc(rr,2)]];
 if(age){rows.push(['Folkepensionsalder (født '+by+')',pa+' år']);rows.push(['Opsparing ved folkepensionsalderen',mf(x),x>=tgt?'pos':'']);
  rows.push(['Månedlig indkomst før skat (opsparing × '+pc(w,1)+' + fast pension)',mf((x*w+Pf)/12)])}
 return big(O.tgt,mf(tgt),sub)+kv(rows)+(t.length>1?tb(['År','Alder','Opsparing (dagens kroner)'],t):'')}'''


def kr(x, d=0):
    return f'{x:,.{d}f}'.replace(',', 'X').replace('.', ',').replace('X', '.') + ' kr.'


def n(x, d=1):
    return f'{x:,.{d}f}'.replace(',', 'X').replace('.', ',').replace('X', '.')


def pa(b):
    return 67 if b <= 1962 else 68 if b <= 1966 else 69 if b <= 1970 else 70


def model(b, E, Pf, w, S, m, r, pal=True, inf=2):
    need = max(0, E - Pf); tgt = need / (w / 100)
    rn = r / 100 * (1 - (0.153 if pal else 0)); rr = (1 + rn) / (1 + inf / 100) - 1
    i = (1 + rr) ** (1 / 12) - 1
    bal = S; k = 0
    while bal < tgt and k < 1200:
        bal = bal * (1 + i) + m; k += 1
    age = 2026 - b; mp = max(0, (pa(b) - age) * 12); x = S
    for _ in range(mp):
        x = x * (1 + i) + m
    return dict(need=need, tgt=tgt, yrs=k / 12, never=k >= 1200, gage=age + k / 12, rr=rr * 100, pa=pa(b), x=x,
                mon=(x * w / 100 + Pf) / 12)


D = model(1990, 300000, FP27, 4, 340000, 6800, 6)
OLD_TGT = 270000 / 0.04
NOFP = model(1990, 300000, 0, 4, 340000, 6800, 6)
print('default', D); print('no fp', NOFP)

EX = [
    ('Standardtallene: enlig, født 1990', (1990, 300000, FP27, 4, 340000, 6800, 6)),
    ('Samme person uden folkepension', (1990, 300000, 0, 4, 340000, 6800, 6)),
    ('Født 1975, større opsparing', (1975, 280000, FP27, 4, 1200000, 5000, 6)),
    ('Født 2000, lige startet', (2000, 300000, FP27, 4, 50000, 3000, 6)),
    ('Gift, født 1985, forbrug pr. person', (1985, 240000, 12305 * 12, 4, 600000, 4500, 6)),
    ('Forsigtig: 3,5 % udtræk, 5 % afkast', (1990, 300000, FP27, 3.5, 340000, 6800, 5)),
]
ex_rows = []
for lab, a in EX:
    q = model(*a)
    ex_rows.append([lab, kr(a[1]), kr(a[2]), kr(q['tgt']),
                    ('aldrig' if q['never'] else n(q['yrs'], 1) + f" år (alder ca. {q['gage']:.0f})"),
                    kr(q['x']), kr(q['mon'])])
    print(lab, q)

# udtræksprocent-tabel for et behov på 100.000 kr./år
wt = [[n(w, 1) + ' %', kr(100000 / (w / 100)), kr(50000 / (w / 100)), kr(150000 / (w / 100))] for w in (3, 3.5, 4, 4.5, 5)]
# afkastfølsomhed
sens = []
SENS = []
for r, pal, inf in [(4, True, 2), (5, True, 2), (6, True, 2), (7, True, 2), (6, True, 3), (6, False, 2), (6, False, 0)]:
    q = model(1990, 300000, FP27, 4, 340000, 6800, r, pal, inf); SENS.append(q)
    sens.append([n(r, 0) + ' %', 'ja' if pal else 'nej', n(inf, 0) + ' %', n(q['rr'], 2) + ' %', n(q['yrs'], 1) + ' år', kr(q['x'])])
# modregning: enlig 2027 med 150.000 kr. ratepension
red = (150000 - 100800) * 0.309
pt27 = 8943 * 12

BOX = ('<p class="hl-ans" style="background:#F3F8FF;border:1px solid #D6E6FD;border-radius:12px;padding:12px 14px;margin:0 0 14px;line-height:1.6">'
       'Fuld folkepension for enlige er <b>16.672 kr. om måneden før skat i 2027</b> (16.273 kr. i 2026), for gifte og samlevende 12.305 kr. pr. person. '
       f'Det, du vil bruge ud over det, ganger du med 25 (4 %-reglen): mangler du 100.000 kr. om året, skal du have cirka 2,5 mio. kr. sparet op. '
       'Folkepensionsalderen er 67–70 år afhængigt af fødselsår; født 1971 eller senere er den 70 år.</p>')
try:
    _sm = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'summaries.json'), encoding='utf-8'))
except Exception:
    _sm = {}
if P in _sm:
    BOX = ''

fp_tbl = table(['Pr. måned før skat', '2026', '2027'],
               [['Grundbeløb (alle)', '7.544 kr.', '7.729 kr.'],
                ['Pensionstillæg, enlig', '8.729 kr.', '8.943 kr.'],
                ['Pensionstillæg, gift eller samlevende', '4.467 kr.', '4.576 kr.'],
                ['I alt, enlig', '16.273 kr.', '16.672 kr.'],
                ['I alt, gift eller samlevende (pr. person)', '12.011 kr.', '12.305 kr.'],
                ['I alt pr. år, enlig', kr(16273 * 12), kr(FP27)],
                ['I alt pr. år, gift eller samlevende (pr. person)', kr(12011 * 12), kr(12305 * 12)]])

mod_tbl = table(['Pensionstillæg 2027', 'Nedsættes over', 'Bortfalder over', 'Nedsættelse'],
                [['Enlig', '100.800 kr.', '448.100 kr.', '30,9 %'],
                 ['Samlevende med en pensionist', '201.900 kr.', '545.100 kr.', '16 %'],
                 ['Samlevende med en, der ikke er pensionist', '201.900 kr.', '373.500 kr.', '32 %']])

age_tbl = table(['Født', 'Folkepensionsalder', 'Du kan få folkepension fra'],
                [['1. juli 1955 – 31. december 1962', '67 år', '2022–2029'],
                 ['1963 – 1966', '68 år', '2031–2034'],
                 ['1967 – 1970', '69 år', '2036–2039'],
                 ['1971 eller senere', '70 år', '2041 og frem']])

lim_tbl = table(['Ordning (2026)', 'Loft for indbetaling', 'Skat ved indbetaling', 'Skat ved udbetaling'],
                [['Ratepension (og ophørende livrente)', '68.700 kr. om året (65.500 kr. i 2025)', 'Fradrag', 'Almindelig indkomstskat'],
                 ['Aldersopsparing', '9.900 kr. om året (9.400 kr. i 2025)', 'Intet fradrag', 'Skattefri'],
                 ['Aldersopsparing, højst 7 år til folkepensionsalder', '64.200 kr. om året (61.200 kr. i 2025)', 'Intet fradrag', 'Skattefri'],
                 ['Afkast i alle pensionsordninger', '–', '–', 'PAL-skat 15,3 % løbende']])

FAQ = [
    ('Hvor meget får man i folkepension i 2027?',
     'Fuld folkepension er 16.672 kr. om måneden før skat for enlige og 12.305 kr. pr. person for gifte og samlevende. Det består af grundbeløbet på 7.729 kr. og pensionstillægget på 8.943 kr. (enlig) eller 4.576 kr. (gift eller samlevende). I 2026 er beløbene 16.273 og 12.011 kr.'),
    ('Hvor meget skal jeg have sparet op til pension?',
     f'Tag det, du vil bruge om året som pensionist, træk folkepensionen fra og gang resten med 25. Vil du bruge 300.000 kr. om året før skat og får fuld folkepension som enlig (200.064 kr.), mangler du 99.936 kr. om året. Det giver en målopsparing på {kr(D["tgt"])} med 4 %-reglen.'),
    ('Hvad er 4 %-reglen?',
     'En tommelfingerregel om, at man kan tage cirka 4 % af sin opsparing ud det første år og derefter hæve beløbet med inflationen, uden at pengene slipper op i omkring 30 år. 4 % svarer til, at opsparingen skal være 25 gange det årlige behov. Den bygger på historiske afkast og er ingen garanti.'),
    ('Hvornår kan jeg gå på folkepension?',
     'Det afhænger af, hvornår du er født. Født 1. juli 1955 til 31. december 1962: 67 år. Født 1963–1966: 68 år. Født 1967–1970: 69 år. Født 1971 eller senere: 70 år. borger.dk skriver, at alderen kan blive sat yderligere op.'),
    ('Bliver folkepensionen mindre, hvis jeg har en privat pension?',
     'Grundbeløbet gør ikke. Pensionstillægget kan. Løbende udbetalinger fra ratepension og arbejdsmarkedspension, ATP, nettokapitalindkomst og aktieindkomst tæller med. Er du enlig, bliver tillægget i 2027 sat ned med 30,9 % af den indkomst, der ligger over 100.800 kr., og det falder helt væk over 448.100 kr.'),
    ('Påvirker arbejdsindkomst folkepensionen?',
     'Nej, ifølge borger.dk påvirker arbejdsindkomst hverken grundbeløbet eller pensionstillægget. Du skal stadig oplyse den til Udbetaling Danmark, fordi den bruges til at beregne den personlige tillægsprocent.'),
    ('Hvor meget må jeg indbetale på ratepension og aldersopsparing i 2026?',
     'Op til 68.700 kr. med fradrag på ratepension og ophørende livrente tilsammen. På aldersopsparing kan alle indbetale 9.900 kr., og har du højst 7 år til folkepensionsalderen, kan du indbetale 64.200 kr. Aldersopsparing giver ikke fradrag, men udbetalingen er skattefri.'),
    ('Hvad er PAL-skat?',
     'Pensionsafkastskat. Du betaler 15,3 % af afkastet i dine pensionsordninger hvert år, og pensionsselskabet trækker den automatisk. Giver din pension 6 % før skat, er der cirka 5,08 % tilbage. Beregneren trækker den fra, når feltet er slået til.'),
    ('Skal jeg regne med folkepension, når jeg er 35?',
     'De fleste gør klogt i at regne med den, men måske ikke med det fulde beløb. Fuld folkepension kræver, at du har boet i Danmark 9/10 af tiden fra du fylder 15, til du når folkepensionsalderen. Har du boet i udlandet i mange år, får du en brøkpension. Og pensionstillægget kan blive nedsat af din private pension.'),
    ('Hvorfor viser beregneren beløb i dagens kroner?',
     'Fordi 2,5 mio. kr. om 30 år ikke kan købe det samme som 2,5 mio. kr. i dag. Beregneren trækker inflationen fra afkastet, så både målet og opsparingen vises i nutidens penge. Det forudsætter, at du hæver din månedlige opsparing i takt med priserne, fx når lønnen stiger.'),
]

SRC = (f'<p class="note">Kilder (kontrolleret {CHK}): '
       '<a href="https://www.borger.dk/pension-og-efterloen/folkepension-oversigt/naar-du-er-paa-folkepension" rel="nofollow">borger.dk – Når du får folkepension</a>; '
       '<a href="https://www.borger.dk/pension-og-efterloen/folkepension-oversigt/foer-du-gaar-paa-folkepension" rel="nofollow">borger.dk – Før du går på folkepension</a>; '
       '<a href="https://skat.dk/borger/pension-og-efterloen/fradrag-for-indbetalinger-til-pension" rel="nofollow">Skattestyrelsen – Fradrag for indbetalinger til pension</a>; '
       '<a href="https://skat.dk/borger/pension-og-efterloen/aldersopsparing-og-aldersforsikring" rel="nofollow">Skattestyrelsen – Aldersopsparing</a>; '
       '<a href="https://www.dst.dk/da/Statistik/emner/oekonomi/prisindeks/forbrugerprisindeks" rel="nofollow">Danmarks Statistik – Forbrugerprisindeks</a>. '
       'Eksemplerne er regnet med beregnerens egen formel. Afkast og inflation er antagelser, ikke prognoser. Ikke pensionsrådgivning.</p>')

ART = BOX + f'''<h2 id="regn">Sådan regner beregneren</h2>
<p>Start med det, du vil leve for som pensionist. Standardtallet er 300.000 kr. om året før skat, altså 25.000 kr. om måneden. Folkepensionen dækker en stor del af det: en enlig med fuld folkepension får 200.064 kr. om året i 2027. Tilbage er 99.936 kr., som skal komme fra din egen opsparing.</p>
<p>Det beløb deler beregneren med udtræksprocenten. Med 4 % bliver det 99.936 ÷ 0,04 = <b>{kr(D["tgt"])}</b>. Det er din målopsparing: en formue, hvor 4 % om året giver det, du mangler.</p>
<p>Så regner den frem, hvor lang tid det tager at nå målet med din nuværende opsparing og det, du sætter ind hver måned. Afkastet er 6 % før skat, men PAL-skatten på 15,3 % tager sin del, og inflationen på 2 % æder lidt mere. Tilbage er et realt afkast på cirka {n(D["rr"], 2)} % om året. Med 340.000 kr. i dag og 6.800 kr. om måneden når en person født i 1990 målet efter {n(D["yrs"], 1)} år.</p>
<p>Det er ikke det samme som at gå på pension som {D["gage"]:.0f}-årig. Folkepensionen kommer først ved 70 år for alle født i 1971 eller senere, og pengene på en ratepension eller aldersopsparing kan som regel heller ikke hæves før kort tid før. Derfor viser beregneren også, hvor meget der står på kontoen, når du når folkepensionsalderen: {kr(D["x"])} i dagens kroner, hvis du bliver ved med at spare op.</p>
<p>Kort sagt: målopsparing = (forbrug − folkepension) ÷ udtræksprocent. Realt afkast = (1 + afkast × 0,847) ÷ (1 + inflation) − 1.</p>

<h3>Hvad var der galt med den gamle udgave?</h3>
<p>Den gamle beregner tog hele forbruget og delte med 4 %. Med 270.000 kr. gav det {kr(OLD_TGT)}, som om folkepensionen ikke fandtes. For de fleste danskere er det mere end dobbelt så meget, som de faktisk skal bruge. Den regnede også med afkast uden skat og uden inflation, så tiden til målet så kortere ud, end den er. Begge dele er rettet, og de gamle felter virker stadig.</p>

<h2 id="folkepension">Folkepension 2026 og 2027</h2>
<p>Folkepensionen har to dele. Grundbeløbet får alle, der opfylder kravene. Pensionstillægget afhænger af, om du bor alene, og af din øvrige indkomst. Beløbene stiger hvert år 1. januar. Sådan ser de ud ifølge borger.dk:</p>
{fp_tbl}
<p>Folkepension er skattepligtig. Beløbene er før skat, og derfor skal du også skrive dit forbrug før skat i beregneren. Ellers sammenligner du æbler og pærer.</p>
<p>Er I to, skal I regne hver for sig: 12.305 kr. om måneden pr. person i 2027, altså 24.610 kr. for parret. Det er mindre end to gange det enlige beløb, fordi pensionstillægget for gifte og samlevende er cirka halvt så stort.</p>

<h3>Når din egen pension skærer i tillægget</h3>
<p>Her er en detalje, mange overser. Pensionstillægget bliver sat ned, hvis du har anden indkomst ud over folkepensionen. Udbetalinger fra ratepension og arbejdsmarkedspension tæller med, det samme gør ATP, nettokapitalindkomst og aktieindkomst (aktieudbytte op til 5.000 kr. dog ikke). Arbejdsindkomst tæller ikke.</p>
{mod_tbl}
<p>Et eksempel for 2027: en enlig får 150.000 kr. om året fra sin ratepension. Det er 49.200 kr. over grænsen på 100.800 kr. Pensionstillægget falder med 30,9 % af det, altså {kr(red)} om året. Tillægget er {kr(pt27)} om året, så der er {kr(pt27 - red)} tilbage. Har man meget i privat pension, falder tillægget helt bort, og så er det kun grundbeløbet på 92.748 kr. om året, man kan regne med.</p>
<p>Brug beregneren sådan: har du en stor arbejdsmarkedspension, så skriv kun grundbeløbet plus det tillæg, du realistisk får, i feltet for fast pension. Aldersopsparing udbetales skattefrit og er ikke med på borger.dk's liste over indkomster, der nedsætter tillægget; spørg Udbetaling Danmark, hvis det er afgørende for din plan.</p>

<h2 id="alder">Hvornår kan du få folkepension?</h2>
<p>Folkepensionsalderen er sat op i flere omgange. Efter de regler, borger.dk oplyser i dag, gælder:</p>
{age_tbl}
<p>Beregneren bruger dit fødselsår til at finde alderen. Er du født i 1990, er det 70 år, altså i 2060. borger.dk skriver selv, at alderen kan blive sat yderligere op, så for dem, der er under 50 i dag, er 70 år et minimum at planlægge efter, ikke en garanti.</p>
<p>For at få fuld folkepension skal du have boet fast i Danmark i mindst 9/10 af tiden fra du fylder 15, til du når folkepensionsalderen. Har du boet i udlandet i en del år, bliver pensionen sat forholdsmæssigt ned. Det kaldes brøkpension. Mindst 3 års bopæl er et krav for overhovedet at få noget.</p>

<h2 id="eksempler">Eksempler</h2>
<p>Alle eksempler regner med PAL-skat, 2 % inflation og 6 % afkast før skat, medmindre andet står. Beløbene er i dagens kroner. "Månedlig indkomst" er udtræksprocenten af opsparingen ved folkepensionsalderen plus folkepensionen, delt med 12, før skat.</p>
<div id="ex-table">{table(['Hvem', 'Forbrug pr. år', 'Fast pension pr. år', 'Målopsparing', 'Tid til målet', 'Opsparing ved folkepensionsalder', 'Månedlig indkomst'], ex_rows)}</div>
<p>Sammenlign de to første rækker. Det er samme person med samme opsparing. Uden folkepension skal hun bruge {kr(NOFP["tgt"])} og når det først som {NOFP["gage"]:.0f}-årig. Med folkepensionen regnet med er målet {kr(D["tgt"])}, og det er nået længe før pensionsalderen. Folkepensionen svarer for en enlig til en formue på cirka 5 mio. kr. med 4 %-reglen.</p>
<p>Den gifte i femte række vil bruge 60.000 kr. mindre om året end den enlige, men hendes mål er kun {kr(D["tgt"] - model(1985, 240000, 12305 * 12, 4, 600000, 4500, 6)["tgt"])} lavere. Det skyldes, at folkepensionen pr. person er 12.305 kr. om måneden i stedet for 16.672 kr. Regn altid pr. person, hvis I er to.</p>
<p>Den unge født i 2000 har kun 50.000 kr. og sparer 3.000 kr. om måneden. Alligevel når hun langt, fordi der er 44 år til folkepensionsalderen. Tid betyder mere end beløbet her.</p>

<h2 id="regel">Er 4 % den rigtige udtræksprocent i Danmark?</h2>
<p>4 %-reglen kommer fra amerikanske undersøgelser, hvor man så på, hvor meget man kunne hæve hvert år i 30 år uden at løbe tør, også i dårlige perioder på aktiemarkedet. Den er et udgangspunkt, ikke en lov.</p>
<p>I Danmark passer den bedre end man skulle tro, fordi folkepensionen dækker grundbehovet livet ud. Det er kun toppen, din egen opsparing skal betale. Løber den tør, står du ikke med nul.</p>
<p>Men der er to ting, der trækker den anden vej. Mange danske pensioner udbetales som livrente, og så er det pensionsselskabet, ikke dig, der bestemmer udbetalingen. Og stopper du tidligt, fx som 60-årig, skal pengene holde i længere tid, før folkepensionen begynder. Så er 3,5 % eller 3 % mere forsigtigt. Sådan ændrer målet sig:</p>
{table(['Udtræksprocent', 'Mangler 50.000 kr./år', 'Mangler 100.000 kr./år', 'Mangler 150.000 kr./år'], [[r[0], r[2], r[1], r[3]] for r in wt])}
<p>Forskellen mellem 3 % og 5 % er stor: for 100.000 kr. om året er det 3,3 mio. mod 2 mio. kr. Vælg 4 %, hvis du går på pension omkring folkepensionsalderen. Gå lavere, hvis du stopper tidligt.</p>

<h2 id="skat">Ratepension, aldersopsparing og PAL-skat</h2>
<p>Hvor du sparer op, betyder noget for, hvad du får ud. Grænserne for 2026 fra Skattestyrelsen:</p>
{lim_tbl}
<p>På ratepension får du fradrag nu og betaler skat, når pengene kommer ud. På aldersopsparing er det omvendt: ingen fradrag, men skattefri udbetaling. 68.700 kr. om året er 5.725 kr. om måneden, og 9.900 kr. er 825 kr. om måneden. Sparer du mere end det, ryger resten i en almindelig opsparing eller på en aktiesparekonto.</p>
<p>Har du højst 7 år til din folkepensionsalder, stiger loftet for aldersopsparing til 64.200 kr. om året. For en, der er født i 1960 og når 67 år i 2027, er det altså muligt at flytte langt flere penge over i en skattefri ordning de sidste år.</p>
<p>PAL-skatten på 15,3 % betaler du af afkastet hvert år, uanset ordning. Den mærker man ikke, fordi pensionsselskabet trækker den, men den gør en forskel over 30 år. Hæver du pengene på en aldersopsparing før tid, er afgiften 20 %.</p>
<p>Beregneren kender ikke skatten ved udbetaling. Har du det meste på ratepension og arbejdsmarkedspension, er udbetalingerne skattepligtige, og så er det rigtigt at regne med forbrug før skat. Har du meget på aldersopsparing, får du mere ud af hver krone, end beregneren viser.</p>

<h2 id="hvadnu">Hvad ændrer sig, hvis afkastet eller inflationen er anderledes?</h2>
<p>Standardtallene (født 1990, 340.000 kr., 6.800 kr. om måneden, mål {kr(D["tgt"])}) med andre antagelser:</p>
{table(['Afkast før skat', 'PAL-skat', 'Inflation', 'Realt afkast', 'Tid til målet', 'Opsparing ved 70 år'], sens)}
<p>Ét procentpoint mere eller mindre i afkast flytter opsparingen ved 70 år med omkring 1 mio. kr.. Derfor er omkostningerne i din pensionsordning vigtige: en ordning, der koster 1 % mere om året, svarer til at gå fra 6 % til 5 % i tabellen. Se din årlige omkostning i kroner og procent på din pensionsoversigt.</p>
<p>De to sidste rækker viser, hvad man overser. Uden PAL-skat bliver opsparingen ved 70 år {kr(SENS[5]["x"])} i stedet for {kr(D["x"])}. Uden både skat og inflation bliver det {kr(SENS[6]["x"])}, cirka {n(SENS[6]["x"] / D["x"], 1)} gange så meget. Det sidste tal er i fremtidens kroner, og det kan købe langt mindre, end det lyder af.</p>

<h2 id="fejl">Typiske fejl</h2>
<p>Den første er at glemme folkepensionen, som den gamle beregner gjorde. Den anden er at regne med den fulde folkepension, selvom man har en stor arbejdsmarkedspension, der skærer i pensionstillægget.</p>
<p>Den tredje er at blande beløb før og efter skat. Folkepension og ratepension er før skat. Har du regnet dit budget som pensionist ud efter skat, så læg skatten til, før du skriver det ind.</p>
<p>Og så er der målet i fremtidige kroner. Har en pensionsoversigt skrevet, at du har 6 mio. kr. som 70-årig, er det ofte i fremtidens kroner. Med 2 % inflation i 34 år svarer det til cirka {kr(6000000 / 1.02 ** 34)} i dag. Tjek, hvilken af de to din oversigt viser, før du sammenligner med beregneren.</p>
<h2 id="faq" style="margin-top:22px">Ofte stillede spørgsmål</h2>''' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + SRC

TITLE = 'Pensionsberegner 2027 – målopsparing med folkepension og 4 %-reglen'
DESC = 'Hvor meget skal du spare op til pension? Med folkepension 2027 (16.672 kr./md. for enlige), folkepensionsalder, PAL-skat og inflation.'

if __name__ == '__main__':
    print(len(TITLE), len(DESC))
    out = build(P, TITLE, DESC, ART, FAQ, form=form, calc=calc)
    add_top(out, [('Lavet af', 'Hong Life Calculators'), ('Kontrolleret', CHK), ('Kilder', 'borger.dk, Skattestyrelsen, Danmarks Statistik')],
            [('form', 'Beregner'), ('regn', 'Sådan regner den'), ('folkepension', 'Folkepension 2026/2027'), ('alder', 'Folkepensionsalder'),
             ('eksempler', 'Eksempler'), ('regel', 'Er 4 % rigtigt?'), ('skat', 'Ratepension og PAL-skat'),
             ('hvadnu', 'Andet afkast og inflation'), ('fejl', 'Typiske fejl'), ('faq', 'Spørgsmål')],
            'På denne side', views=('#ex-table', 'da'))
    h = open(out, encoding='utf-8').read()
    h = h.replace('<p>Indtast det årlige forbrug, du ønsker som pensionist, udtræksprocent, nuværende opsparing, månedlig opsparing og forventet afkast.</p>',
                  '<p>Find din målopsparing: forbrug minus folkepension, delt med udtræksprocenten. Med PAL-skat, inflation og din folkepensionsalder.</p>', 1)
    open(out, 'w', encoding='utf-8').write(h)
    print(out)
