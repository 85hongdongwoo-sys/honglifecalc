"""/dk/renters-rente-beregner.html (2026-12-16) — dansk, renters rente-beregner.

Beregner (input-id'er P, m, r, y bevares; nye: t, s, inf):
- Fejl/upræcist: den gamle beregner delte årsrenten med 12 og tilskrev hver måned (2,5 % blev reelt 2,53 % om året).
  Danske bankkonti oplyser en årlig rente; nu er standard "én gang om året", regnet som den tilsvarende månedsrente
  (1 + r)^(1/12) − 1, så et engangsbeløb vokser præcis med den oplyste rente. "Hver måned" (r/12) kan stadig vælges.
- Nyt felt: skat af afkastet (%), fx 17 % på aktiesparekonto (lagerbeskatning, trækkes årligt -> netto rente r × (1 − s)).
- Nyt felt: inflation (%) -> slutsaldo i dagens købekraft.
- År med komma (2,5) virker; tabellen viser også optjente renter.
Kun denne side: samme kode bruges af renters rente-sider i lande, hvor renten oplyses som nominel månedlig rente, så
der er ingen fælles patch.

Officielle kilder, kontrolleret 16.12.2026:
- Nationalbanken, indlånsrenter (27.10.2026): private indlån uden binding ca. 0,4 % (uændret siden sommeren 2025),
  med binding 1,15 % (sep. 2026, op fra 0,96 %).
  https://www.nationalbanken.dk/da/viden-og-nyheder/data-og-statistik/bank-og-realkredit/indlaan/20261027-renten-stiger-paa-indlaan-med-binding
- Nationalbanken: officielle renter uændrede siden 11.9.2026: indskudsbevis 2,10 %, foliorente 2,10 %, udlån 2,25 %.
  https://www.nationalbanken.dk/da/viden-og-nyheder/presse/arkiv/2026/valuta-og-likviditet-samt-maanedsbalance-november-2026-02-12-2026
- Skattestyrelsen, Aktiesparekonto: 17 % skat, lagerbeskatning; indskudsloft 2025 166.200 kr., 2026 174.200 kr.,
  2027 179.300 kr.; aktieindkomst uden for kontoen mindst 27 %; negativt afkast fremføres.
  https://skat.dk/borger/aktier-og-andre-vaerdipapirer/aktiesparekonto
- Danmarks Statistik NYT 10.12.2026: inflation (FPI) 2,3 % i nov. 2026. https://www.dst.dk/nyt/53349
Ikke brugt: skattesatser for kapitalindkomst (renteindtægter) og progressionsgrænsen for aktieindkomst 2026 —
ikke kontrolleret på skat.dk i dag; siden nævner kun, at renteindtægter beskattes som kapitalindkomst.
"""
import math
import sys; sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/dk/renters-rente-beregner.html'
CHK = '16. december 2026'

form = ('<form class="card" id="form" onsubmit="return false"><h2>Dine tal</h2>'
        '<label class="f"><span>Startbeløb (kr.)</span><input id="P" inputmode="decimal" value="68.000"></label>'
        '<label class="f"><span>Månedligt indskud (kr.)</span><input id="m" inputmode="decimal" value="1.400"><small>Sættes ind sidst i hver måned. Skriv 0 for et engangsbeløb.</small></label>'
        '<label class="f"><span>Årlig rente eller afkast (%)</span><input id="r" inputmode="decimal" value="2,5"></label>'
        '<label class="f"><span>År</span><input id="y" inputmode="decimal" value="10"></label>'
        '<label class="f"><span>Renten tilskrives</span><select id="t"><option value="1" selected>Én gang om året</option><option value="12">Hver måned (÷ 12)</option></select><small>De fleste danske bankkonti tilskriver én gang om året.</small></label>'
        '<label class="f"><span>Skat af afkastet (%)</span><input id="s" inputmode="decimal" value="0"><small>0 = før skat. Aktiesparekonto: 17.</small></label>'
        '<label class="f"><span>Inflation (%)</span><input id="inf" inputmode="decimal" value="2"><small>Til at vise slutsaldoen i dagens købekraft. 0 = ikke vis.</small></label></form>')

calc = r'''function calc(){const P=num('P'),m=num('m'),y=num('y'),s=Math.min(100,Math.max(0,num('s')))/100,inf=num('inf')/100,mo=document.getElementById('t').value==='12';
 const n=Math.round(y*12);if(n<1)return big(O.fv,'—','Skriv et antal år over 0');
 const rn=num('r')/100*(1-s);if(rn<=-1)return big(O.fv,'—','Renten skal være over −100 %');
 const i=mo?rn/12:Math.pow(1+rn,1/12)-1,f=k=>{const g=Math.pow(1+i,k);return P*g+(i?m*(g-1)/i:m*k)};
 const fv=f(n),dep=P+m*n,rows=[[O.dep,mf(dep)],[O.int+(s?' efter skat':''),mf(fv-dep),'pos'],['Effektiv rente pr. år'+(s?' efter skat':''),pc(Math.pow(1+i,12)-1,2)]];
 if(inf>-1&&inf)rows.push(['I dagens købekraft ('+nn(inf*100,1)+' % inflation)',mf(fv/Math.pow(1+inf,n/12))]);
 if(rn>0&&!m)rows.push(['Beløbet fordobles efter','ca. '+nn(Math.log(2)/Math.log(Math.pow(1+i,12)),1)+' år']);
 const t=[],st=Math.max(1,Math.round(y/10));for(let k=st;k<=Math.floor(y);k+=st){const v=f(k*12),d=P+m*k*12;t.push([k,mf(v),mf(d),mf(v-d)])}
 if(Math.floor(y)!==y||!t.length||t[t.length-1][0]!==y)t.push([nn(y,1),mf(fv),mf(dep),mf(fv-dep)]);
 return big(O.fv,mf(fv),O.int+': '+mf(fv-dep))+kv(rows)+tb([O.yr,O.fv,O.dep,O.int],t)}'''


def kr(x, d=0):
    return f'{x:,.{d}f}'.replace(',', 'X').replace('.', ',').replace('X', '.') + ' kr.'


def n(x, d=1):
    return f'{x:,.{d}f}'.replace(',', 'X').replace('.', ',').replace('X', '.')


def fv(P, m, r, y, monthly=False, s=0.0):
    rn = r / 100 * (1 - s / 100)
    i = rn / 12 if monthly else (1 + rn) ** (1 / 12) - 1
    k = round(y * 12); g = (1 + i) ** k
    return P * g + (m * (g - 1) / i if i else m * k)


D = fv(68000, 1400, 2.5, 10); Dm = fv(68000, 1400, 2.5, 10, True); dep0 = 68000 + 1400 * 120
Dreal = D / 1.02 ** 10
print('default', D, Dm, dep0, Dreal)

# simpelt eksempel 10.000 kr 3 %
simple = [10000 * 1.03 ** k for k in range(1, 4)]
print(simple)

# eksempeltabel: 1.000 kr./md
ex = []
for lab, P0, m, r, y in [('0,4 % (konto uden binding)', 0, 1000, 0.4, 10), ('1,15 % (konto med binding)', 0, 1000, 1.15, 10),
                         ('2,5 % (beregnerens start)', 0, 1000, 2.5, 10), ('4 % (antaget afkast)', 0, 1000, 4, 20),
                         ('7 % (antaget aktieafkast)', 0, 1000, 7, 20), ('7 % (antaget aktieafkast)', 0, 1000, 7, 30),
                         ('Engangsbeløb 100.000 kr., 4 %', 100000, 0, 4, 15)]:
    v = fv(P0, m, r, y); d = P0 + m * round(y * 12)
    ex.append([lab, kr(P0), kr(m), str(y), kr(d), kr(v), kr(v - d)])
for e in ex: print(e)

# start tidligt: 1.000/md 7 % fra 25 til 65 vs fra 35 til 65
e25 = fv(0, 1000, 7, 40); e35 = fv(0, 1000, 7, 30)
print(e25, e35)
# månedlig vs årlig for 100.000 kr. 5 % 20 år
a20 = fv(100000, 0, 5, 20); m20 = fv(100000, 0, 5, 20, True)
print(a20, m20)
# skat: ASK 17 %: 2.000/md 7 % 20 år
g0 = fv(0, 2000, 7, 20); g17 = fv(0, 2000, 7, 20, s=17)
print(g0, g17, 7 * 0.83)
# loft-check: 2000*12*20 = 480.000 > loft -> brug engangs 174.200 i 20 år
ask = fv(174200, 0, 7, 20, s=17); ask0 = fv(174200, 0, 7, 20)
print(ask, ask0)
# fordobling (72-regel)
dbl = {r: math.log(2) / math.log(1 + r / 100) for r in (0.4, 1.15, 2.5, 4, 7)}
print(dbl)
# 0,4 % konto, 50.000 kr i 5 år mod inflation 2,3
k04 = fv(50000, 0, 0.4, 5); k04r = k04 / 1.023 ** 5
print(k04, k04r)

BOX = ('<p class="hl-ans" style="background:#F3F8FF;border:1px solid #D6E6FD;border-radius:12px;padding:12px 14px;margin:0 0 14px;line-height:1.6">'
       f'Med renters rente får du rente af renterne. 68.000 kr. plus 1.400 kr. om måneden i 10 år til 2,5 % om året bliver til <b>{kr(D)}</b>; '
       f'du har selv sat {kr(dep0)} ind, resten er renter. Men læg mærke til renten: almindelige danske opsparingskonti gav omkring 0,4 % i 2026 '
       'og konti med binding 1,15 % (Nationalbanken), mens inflationen var 2,3 % i november 2026.</p>')

FAQ = [
    ('Hvad er renters rente?',
     f'At du også får rente af de renter, du allerede har fået. 10.000 kr. til 3 % bliver til 10.300 kr. efter et år. Året efter får du 3 % af 10.300 kr., så du ender på {kr(simple[1])}. De 9 kr. ekstra er renters rente, og de vokser hvert år.'),
    ('Hvor meget bliver 1.000 kr. om måneden til?',
     f'Det afhænger helt af renten og tiden. Med 2,5 % i 10 år bliver det til {ex[2][5]} (du har selv indbetalt 120.000 kr.). Med 7 % i 30 år, som et antaget aktieafkast, bliver det til {ex[5][5]}, hvoraf {ex[5][4]} er dine egne penge.'),
    ('Hvad giver en dansk opsparingskonto i rente?',
     'Ifølge Nationalbanken lå renten på private indlån uden binding på omkring 0,4 % i 2026, og på indlån med binding i gennemsnit på 1,15 % i september 2026. Den enkelte bank kan give mere eller mindre, så tjek din egen.'),
    ('Hvor lang tid tager det at fordoble pengene?',
     f'Del 72 med renten. Ved 4 % tager det cirka 18 år ({n(dbl[4], 1)} år præcist), ved 7 % cirka {n(dbl[7], 1)} år. Ved 0,4 % tager det over {n(dbl[0.4], 0)} år, så renters rente gør ikke meget på en almindelig konto.'),
    ('Er det bedre med månedlig eller årlig rentetilskrivning?',
     f'Månedlig er en smule bedre ved samme oplyste rente. 100.000 kr. til 5 % i 20 år bliver {kr(a20)} med årlig tilskrivning og {kr(m20)} med månedlig. Vælg det, din bank faktisk gør, i feltet "Renten tilskrives".'),
    ('Hvordan beskattes afkastet på en aktiesparekonto?',
     'Med 17 %. Skatten beregnes af værdistigningen hvert år, også selvom du ikke sælger (lagerbeskatning). Banken trækker skatten fra kontoen. Er afkastet negativt, gemmes tabet og modregnes i senere gevinster.'),
    ('Hvor meget må jeg sætte ind på en aktiesparekonto?',
     'Loftet for indskud er 174.200 kr. i 2026 og 179.300 kr. i 2027. Det gælder nettoindskud, altså indskud minus hævninger. I 2027 kan du sætte forskellen mellem 179.300 kr. og kontoens værdi 31. december 2026 ind.'),
    ('Betaler jeg skat af renter på min bankkonto?',
     'Ja. Renteindtægter beskattes som kapitalindkomst og kommer automatisk på din årsopgørelse, fordi banken indberetter dem. Hvor meget skat det giver, afhænger af din samlede indkomst, så skriv din egen sats i feltet "Skat af afkastet", hvis du vil se resultatet efter skat.'),
    ('Hvorfor skal jeg tænke på inflationen?',
     f'Fordi en saldo i kroner ikke siger, hvad du kan købe for den. 50.000 kr. til 0,4 % i fem år bliver til {kr(k04)}, men hvis priserne stiger 2,3 % om året, kan beløbet kun købe det, der i dag koster {kr(k04r)}. Beregneren viser saldoen i dagens købekraft.'),
    ('Er 7 % et realistisk afkast?',
     'Det er et regneeksempel, ikke et løfte. Aktier har ingen fast rente; de kan falde flere år i træk. Brug gerne et lavere tal, fx 4 eller 5 %, hvis pengene skal bruges inden for få år, og se resultatet som et spænd, ikke et facit.'),
]

SRC = (f'<p class="note">Kilder (kontrolleret {CHK}): '
       '<a href="https://www.nationalbanken.dk/da/viden-og-nyheder/data-og-statistik/bank-og-realkredit/indlaan/20261027-renten-stiger-paa-indlaan-med-binding" rel="nofollow">Danmarks Nationalbank – Renten stiger på indlån med binding</a>; '
       '<a href="https://www.nationalbanken.dk/da/viden-og-nyheder/presse/arkiv/2026/valuta-og-likviditet-samt-maanedsbalance-november-2026-02-12-2026" rel="nofollow">Nationalbanken – officielle renter, november 2026</a>; '
       '<a href="https://skat.dk/borger/aktier-og-andre-vaerdipapirer/aktiesparekonto" rel="nofollow">Skattestyrelsen – Aktiesparekonto</a>; '
       '<a href="https://www.dst.dk/nyt/53349" rel="nofollow">Danmarks Statistik – Forbrugerprisindeks november 2026</a>. '
       'Alle eksempler er regnet med beregnerens egen formel. Afkast på 4 % og 7 % er antagelser, ikke prognoser. Ikke investeringsrådgivning.</p>')

ART = BOX + f'''<h2 id="hvad">Renter af renterne</h2>
<p>Sæt 10.000 kr. ind til 3 % om året. Efter et år står der 10.300 kr. Året efter får du 3 % af 10.300 kr., ikke af 10.000 kr., og saldoen bliver {kr(simple[1])}. Tredje år: {kr(simple[2])}.</p>
<p>De første år er forskellen lille. Det er tiden, der gør arbejdet. Efter 30 år har de samme 10.000 kr. vokset til {kr(10000 * 1.03 ** 30)}, og over halvdelen af saldoen er renter. Uden renters rente, altså kun 3 % af de oprindelige 10.000 kr. hvert år, ville du have 19.000 kr.</p>

<h2 id="regn">Sådan regner beregneren</h2>
<p>Den tager dit startbeløb og lader det vokse måned for måned. Det månedlige indskud kommer ind sidst i hver måned og begynder at give rente fra måneden efter.</p>
<p>Med tallene, der står i felterne (68.000 kr. fra start, 1.400 kr. om måneden, 2,5 % i 10 år), ender du på <b>{kr(D)}</b>. Du har selv sat {kr(dep0)} ind. Resten, {kr(D - dep0)}, er renter.</p>
<p>Tre felter er nye:</p>
<p><b>Renten tilskrives.</b> De fleste danske bankkonti oplyser en årlig rente. Vælger du "én gang om året", regner beregneren med en månedsrente, der over et helt år giver præcis den oplyste rente, så 2,5 % er 2,5 %. Tidligere delte den bare med 12 og lagde renten til hver måned, hvilket i praksis giver lidt mere: {kr(Dm)} i stedet for {kr(D)} med standardtallene. Den mulighed findes stadig, hvis din konto faktisk tilskriver månedligt.</p>
<p><b>Skat af afkastet.</b> Skriv fx 17 for en aktiesparekonto. Beregneren trækker skatten fra afkastet hvert år, før det rentes videre.</p>
<p><b>Inflation.</b> Viser, hvad slutsaldoen svarer til i dagens penge. Med 2 % inflation er de {kr(D)} om ti år det samme værd som {kr(Dreal)} i dag.</p>

<h2 id="renter">Hvad giver danske banker i rente?</h2>
<p>Nationalbanken følger renterne på danskernes indlån. Status i efteråret 2026:</p>
{table(['Indlån for private kunder', 'Gennemsnitlig rente'], [['Uden binding (almindelig opsparingskonto)', 'ca. 0,4 %'], ['Med binding (sep. 2026)', '1,15 %'], ['Nationalbankens rente på indskudsbeviser (for banker)', '2,10 %']])}
<p>Renten uden binding har ligget stille på omkring 0,4 % siden sommeren 2025, mens renten med binding er steget fra 0,96 % til 1,15 % i løbet af 2026. Det hænger sammen med, at Nationalbanken hævede sine renter i juni og igen i september 2026.</p>
<p>Ærligt talt: 2,5 %, som står i beregneren, er mere, end de fleste får på en almindelig opsparingskonto i dag. Skriv din egen rente. Står pengene til 0,4 %, gør renters rente næsten ingen forskel; ved den rente tager det {n(dbl[0.4], 0)} år at fordoble pengene.</p>

<h2 id="eksempler">Eksempler</h2>
<p>Alle eksempler bruger årlig tilskrivning og indskud sidst i måneden, uden skat. Renterne på 4 % og 7 % er antagelser om et afkast, ikke noget en bank lover.</p>
<div id="ex-table">{table(['Rente', 'Start', 'Pr. måned', 'År', 'Indbetalt', 'Slutsaldo', 'Heraf renter'], ex)}</div>
<p>Bemærk de to sidste 7 %-rækker. Ti år mere, fra 20 til 30 år, giver 120.000 kr. mere i indskud, men slutsaldoen stiger med {kr(fv(0, 1000, 7, 30) - fv(0, 1000, 7, 20))}. Det er renters rente i en sætning: de sidste år er dem, hvor der sker mest.</p>

<h2 id="tid">Start tidligt, ikke stort</h2>
<p>To personer sparer 1.000 kr. op om måneden med et antaget afkast på 7 % frem til de er 65. Den ene starter som 25-årig, den anden som 35-årig.</p>
{table(['Starter som', 'Indbetalt i alt', 'Ved 65 år'], [['25-årig (40 år)', kr(480000), kr(e25)], ['35-årig (30 år)', kr(360000), kr(e35)]])}
<p>Den første har kun betalt 120.000 kr. mere ind, men står med {kr(e25 - e35)} mere. Skal den 35-årige nå det samme, kræver det cirka {kr(1000 * e25 / e35)} om måneden. Hvis du kan, er det bedre at begynde med et lille beløb nu end et stort beløb om ti år.</p>

<h2 id="skat">Skat: aktiesparekonto og bankrenter</h2>
<p>Renter på en bankkonto er kapitalindkomst. Banken indberetter dem selv til Skattestyrelsen, og de står på din årsopgørelse. Satsen afhænger af din samlede indkomst, så den er ikke den samme for alle.</p>
<p>Aktiesparekontoen er enklere. Skatten er 17 % af årets afkast, og den beregnes hvert år af værdistigningen, også selvom du ikke har solgt noget. Det kaldes lagerbeskatning. Uden for kontoen beskattes aktieindkomst med mindst 27 %, skriver Skattestyrelsen.</p>
{table(['Aktiesparekonto', '2025', '2026', '2027'], [['Indskudsloft', '166.200 kr.', '174.200 kr.', '179.300 kr.'], ['Skat af afkast', '17 %', '17 %', '17 %']])}
<p>Hvad betyder skatten for renters rente? 7 % før skat bliver til {n(7 * 0.83, 2)} % efter 17 % skat. Lad os sige, du sætter 174.200 kr. ind på én gang og lader dem stå i 20 år med et antaget afkast på 7 %: før skat bliver det {kr(ask0)}, efter skat {kr(ask)}. Skriv 17 i feltet "Skat af afkastet", så regner beregneren det samme.</p>
<p>Et par praktiske ting: du må kun have én aktiesparekonto, indskud over loftet koster en afgift på 3 % om året og skal hæves, og et tab gemmes og modregnes i senere gevinster. Lukker du kontoen med et uudnyttet tab, er det tabt.</p>

<h2 id="maaned">Månedlig eller årlig tilskrivning</h2>
<p>Bliver renten lagt til hver måned, får du rente af renten lidt tidligere. Forskellen er lille, men den er der. 100.000 kr. til 5 % i 20 år:</p>
{table(['Tilskrivning', 'Slutsaldo', 'Effektiv rente pr. år'], [['Én gang om året', kr(a20), '5,00 %'], ['Hver måned (5 % ÷ 12)', kr(m20), n(((1 + 0.05 / 12) ** 12 - 1) * 100, 2) + ' %']])}
<p>Når to tilbud skal sammenlignes, er det den effektive rente pr. år, der tæller. Den viser beregneren i resultatet.</p>

<h2 id="inflation">Rente minus inflation</h2>
<p>En rente på 0,4 % lyder ikke af meget, og det er den heller ikke. Med inflationen på 2,3 % (november 2026) taber pengene købekraft, selvom saldoen stiger. 50.000 kr. i fem år til 0,4 % giver {kr(k04)} på kontoen. Men det kan kun købe det, der i dag koster {kr(k04r)}, hvis priserne bliver ved med at stige 2,3 % om året.</p>
<p>Det er ikke et argument for at sætte alt i aktier. En buffer skal kunne bruges med det samme. Men er pengene til om 10–20 år, bør de have en chance for at vokse hurtigere end priserne. Vil du regne på selve prisstigningen, så brug <a href="/dk/inflationsberegner.html">inflationsberegneren</a>.</p>

<h2 id="regel72">72-reglen</h2>
<p>Hurtig hovedregning: del 72 med renten, så får du antallet af år, før pengene er fordoblet. Den passer bedst mellem 4 og 10 %.</p>
{table(['Rente pr. år', 'Fordobling (præcist)', '72-reglen'], [[n(r, 2 if r in (0.4, 1.15) else 1) + ' %', n(dbl[r], 1) + ' år', n(72 / r, 1) + ' år'] for r in (0.4, 1.15, 2.5, 4, 7)])}
<h2 id="faq" style="margin-top:22px">Ofte stillede spørgsmål</h2>''' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + SRC

TITLE = 'Renters rente-beregner – opsparing, månedlig indskud og skat (2026)'
DESC = 'Se hvad din opsparing vokser til med renters rente, månedlige indskud, 17 % skat på aktiesparekonto og inflation. Med danske renter 2026.'

if __name__ == '__main__':
    print(len(TITLE), len(DESC))
    out = build(P, TITLE, DESC, ART, FAQ, form=form, calc=calc)
    add_top(out, [('Lavet af', 'Hong Life Calculators'), ('Kontrolleret', CHK), ('Kilder', 'Danmarks Nationalbank, Skattestyrelsen, Danmarks Statistik')],
            [('form', 'Beregner'), ('hvad', 'Renter af renterne'), ('regn', 'Sådan regner den'), ('renter', 'Bankernes renter'),
             ('eksempler', 'Eksempler'), ('tid', 'Start tidligt'), ('skat', 'Skat og aktiesparekonto'), ('maaned', 'Månedlig eller årlig'),
             ('inflation', 'Rente minus inflation'), ('regel72', '72-reglen'), ('faq', 'Spørgsmål')],
            'På denne side', views=('#ex-table', 'da'))
    print(out)
