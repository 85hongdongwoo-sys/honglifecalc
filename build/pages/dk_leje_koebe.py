"""Danmark: leje eller købe (2026-12-09). Sidens egen sammenligning (lejerens investeringer mod køberens friværdi, månedlig
rentes rente), tilpasset danske regler:
- finansiering i to dele: realkreditlån op til 80 % af prisen ('mr', rente inkl. bidrag) og banklån for resten ('br'),
  begge som annuitetslån over 'term' år (før fast 25 år); ydelsen stopper, når lånet er betalt;
- tinglysningsafgift ved køb: skøde 1.850 kr. + 0,6 % af prisen, pant 1.825 kr. + 1,25 % af hvert lån (realkredit og bank);
  lejeren investerer udbetaling + afgifter i stedet;
- rentefradrag ca. 33 % af renter op til 50.000 kr. pr. år pr. køber ('kob' = 1 eller 2) og ca. 25 % af resten;
- ejendomsværdiskat 0,51 % af 80 % af boligens værdi (forsigtighedsprincippet), plus andre ejerudgifter ('own', %/år)
  og fællesudgifter i ejerforening ('fk', kr./md.); egen huslejestigning ('rg').
- standard: pris 2.700.000, udbetaling 5 %, realkredit 4 %, bank 6 %, 30 år, husleje 12.000, 10 år.
Kontrol 9. december 2026: Nationalbanken (udlånsrente 2,25 %, folio/diskonto/indlån 2,10 % fra 11.9.2026; stadig gældende i
pressemeddelelsen om oktober, 3.11.2026), Nationalbanken (gennemsnitsrente på boliggæld 3,52 % inkl. bidrag, juli 2026),
Danmarks Statistik (forbrugerpriser +2,2 % oktober 2026), Skattestyrelsen/info.skat.dk E.B.2.6.1 og skat.dk nyhedsbrev
(tinglysningsafgift 2026), Skatteministeriets svar til Folketinget SAU spm. 149 2024/25 (rentefradrag ca. 33 %/25 %, grænse
50.000/100.000 kr.), info.skat.dk C.H.4.2.5.1 (ejendomsværdiskat 5,1 ‰/14 ‰, grundbeløb 9,2 mio. 2024-niveau, reguleres fra 2026),
borger.dk (20 % fradrag i vurderingen), BEK 1443 af 27.11.2025 om god skik for boligkredit (passende udbetaling) + Finanstilsynets
vejledning nr. 9458 (5 % som udgangspunkt, gældsfaktor over 4 er høj), lovforslag L 165 2016/17 (realkredit-lånegrænse 80 %),
lejeloven (LOV 341 af 22.3.2022) § 59 (depositum og forudbetalt leje højst 3 måneder hver).
Udeladt (ikke bekræftet i dag på officiel side): grundbeløbet for ejendomsværdiskat i 2026, grundskyldspromiller, aktuelle
kurser/bidragssatser på nye fastforrentede lån, banklånsrenter, beskatning af lejerens investeringer, gevinstbeskatning ved salg.
Kodefejlen med ydelse efter år 25 på de andre sider er allerede rettet af build/patch_rvb_term.py."""
import sys, json; sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
P = '/dk/leje-eller-koebe-beregner.html'
CHK = '9. december 2026'


def annu(L, r, yrs):
    if L <= 0: return 0
    i = r / 1200; n = yrs * 12
    return L * i / (1 - (1 + i) ** -n) if i else L / n


def fees(pr, dp):
    L = pr * (1 - dp / 100); Lr = min(L, pr * 0.8); Lb = max(0, L - Lr)
    sk = 1850 + pr * 0.006
    pa = (1825 + Lr * 0.0125 if Lr > 0 else 0) + (1825 + Lb * 0.0125 if Lb > 0 else 0)
    return L, Lr, Lb, sk, pa


def rvb(pr, dp, mr, br, term, kob, rent, rg, yrs, app, own, fk, inv):
    L, Lr, Lb, sk, pa = fees(pr, dp)
    ir, ib = mr / 1200, br / 1200; n = term * 12
    pr_, pb_ = annu(Lr, mr, term), annu(Lb, br, term)
    balr, balb = Lr, Lb; port = pr * dp / 100 + sk + pa; home = pr
    ri = (1 + inv / 100) ** (1 / 12) - 1; ag = (1 + app / 100) ** (1 / 12); thr = 50000 * kob / 12
    first = None
    for k in range(round(yrs * 12)):
        if k < n:
            it = balr * ir + balb * ib
            balr = balr * (1 + ir) - pr_; balb = balb * (1 + ib) - pb_
            ded = 0.33 * min(it, thr) + 0.25 * max(0, it - thr)
            c = pr_ + pb_ - ded
        else:
            balr = balb = 0; c = 0; it = 0; ded = 0
        evs = home * 0.8 * 0.0051 / 12
        c += evs + home * own / 1200 + fk
        if first is None: first = (it, ded, evs, c)
        port = port * (1 + ri) + (c - rent); home *= ag
        if k % 12 == 11:
            rent *= 1 + rg / 100; fk *= 1 + rg / 100
    return home - max(0, balr) - max(0, balb), port, pr_, pb_, sk + pa, first


def g(x):
    return f'{x:,.0f}'.replace(',', '.') + ' kr.'


B = dict(pr=2.7e6, dp=5, mr=4, br=6, term=30, kob=1, rent=12000, rg=2, yrs=10, app=3, own=1, fk=0, inv=6)


def run(**k):
    a = dict(B); a.update(k); return rvb(**a)


form = '''<form class="card" id="form" onsubmit="return false"><h2>Dine tal</h2><label class="f"><span>Boligens pris (kr.)</span><input id="pr" inputmode="decimal" value="2.700.000"></label><label class="f"><span>Udbetaling (%)</span><input id="dp" inputmode="decimal" value="5"></label><label class="f"><span>Rente på realkreditlån inkl. bidrag (%, op til 80 % af prisen)</span><input id="mr" inputmode="decimal" value="4"></label><label class="f"><span>Rente på banklån/boliglån (%, resten af lånet)</span><input id="br" inputmode="decimal" value="6"></label><label class="f"><span>Løbetid (år)</span><input id="term" inputmode="decimal" value="30"></label><label class="f"><span>Antal købere (rentefradrag)</span><select id="kob"><option value="1" selected>1 køber</option><option value="2">2 købere (gifte/samlevende på lånet)</option></select></label><label class="f"><span>Månedlig husleje for en tilsvarende bolig (kr.)</span><input id="rent" inputmode="decimal" value="12.000"></label><label class="f"><span>Huslejestigning (%/år)</span><input id="rg" inputmode="decimal" value="2"></label><label class="f"><span>Antal år, du bliver boende</span><input id="yrs" inputmode="decimal" value="10"></label><label class="f"><span>Stigning i boligpris (%/år)</span><input id="app" inputmode="decimal" value="3"></label><label class="f"><span>Andre ejerudgifter (grundskyld, forsikring, vedligehold, %/år)</span><input id="own" inputmode="decimal" value="1"></label><label class="f"><span>Fællesudgifter i ejerforening (kr./md.)</span><input id="fk" inputmode="decimal" value="0"></label><label class="f"><span>Afkast på investering ved leje (%/år)</span><input id="inv" inputmode="decimal" value="6"></label></form>'''

calc = '''function calc(){const pr=Math.max(0,num('pr')),dp=Math.min(100,Math.max(0,num('dp'))),L=pr*(1-dp/100),Lr=Math.min(L,pr*.8),Lb=Math.max(0,L-Lr),ir=num('mr')/1200,ib=num('br')/1200,T=Math.max(1,Math.round(num('term')||30)),n=T*12,an=(P,j)=>P<=0?0:(j?P*j/(1-Math.pow(1+j,-n)):P/n),pR=an(Lr,ir),pB=an(Lb,ib),sk=pr>0?1850+pr*.006:0,pa=(Lr>0?1825+Lr*.0125:0)+(Lb>0?1825+Lb*.0125:0),Y=Math.max(0,num('yrs')),M=Math.round(Y*12),thr=50000*(+$('kob').value||1)/12;
 let bR=Lr,bB=Lb,port=pr*dp/100+sk+pa,rent=Math.max(0,num('rent')),fk=Math.max(0,num('fk')),home=pr,c0=null,ev0=0;const ri=Math.pow(1+num('inv')/100,1/12)-1,ag=Math.pow(1+num('app')/100,1/12),rg=num('rg')/100,r0=rent;
 for(let k=0;k<M;k++){let c=0;if(k<n){const it=bR*ir+bB*ib;bR=bR*(1+ir)-pR;bB=bB*(1+ib)-pB;c=pR+pB-(.33*Math.min(it,thr)+.25*Math.max(0,it-thr))}else{bR=0;bB=0}const ev=home*.8*.0051/12;c+=ev+home*num('own')/1200+fk;if(c0===null){c0=c;ev0=ev*12}port=port*(1+ri)+(c-rent);home*=ag;if(k%12===11){rent*=1+rg;fk*=1+rg}}
 const buy=home-Math.max(0,bR)-Math.max(0,bB),w=buy>=port,inf=Math.pow(1+num('app')/100,Y);
 return big(w?'At købe giver dig mere med':'At leje giver dig mere med',mf(Math.abs(buy-port)),'efter '+nn(Y)+' år')+kv([['Friværdi (boligens værdi − restgæld)',mf(buy),w?'pos':''],['Lejerens investeringer',mf(port),w?'':'pos'],['Udbetaling',mf(pr*dp/100)],['Tinglysningsafgift (skøde + pant)',mf(sk+pa)],['Realkreditlån / banklån',mf(Lr)+' / '+mf(Lb)],['Ydelse realkredit + bank pr. md. ('+T+' år)',mf(pR+pB)],['Første måned som ejer efter rentefradrag og boligskat',mf(c0===null?0:c0)],['Første måned husleje',mf(r0)],['Ejendomsværdiskat første år (ca.)',mf(ev0)],['Forskel i dagens kroner (delt med prisstigningen)',mf(Math.abs(buy-port)/inf),'t']])+'<p class="note">Mæglersalær ved salg, kurstab og lånesagsgebyrer, flytning og skat af lejerens afkast er ikke med.</p>'}'''

R = {}
cases = [('Standardtallene (10 år)', {}), ('Kun 3 år i boligen', dict(yrs=3)), ('5 år i boligen', dict(yrs=5)),
         ('20 år i boligen', dict(yrs=20)), ('Realkredit 5 %, bank 7 %', dict(mr=5, br=7)), ('Realkredit 3 %, bank 5 %', dict(mr=3, br=5)),
         ('Husleje 9.000 kr.', dict(rent=9000)), ('Boligpris stiger 1 % om året', dict(app=1)), ('Afkast 8 %', dict(inv=8)),
         ('Husleje 9.000 kr. og 1 % prisstigning', dict(rent=9000, app=1)), ('Ingen prisstigning, 3 år', dict(app=0, yrs=3)), ('Prisfald 2 % om året, 3 år', dict(app=-2, yrs=3)),
         ('20 % udbetaling (intet banklån)', dict(dp=20)), ('2 købere', dict(kob=2)), ('Ejerforening 2.500 kr./md.', dict(fk=2500))]
ex = []
for lab, k in cases:
    b, p, a, bb, fe, first = run(**k); d = b - p; R[lab] = (b, p, a + bb, d, fe, first)
    ex.append([lab, g(a + bb), g(b), g(p), ('Køb ' if d >= 0 else 'Leje ') + g(abs(d))])
EXT = table(['Situation', 'Ydelse pr. md.', 'Friværdi', 'Lejerens investeringer', 'Bedst'], ex)
D = {k: v[3] for k, v in R.items()}
S = R['Standardtallene (10 år)']
L0, Lr0, Lb0, sk0, pa0 = fees(2.7e6, 5)
pR0, pB0 = annu(Lr0, 4, 30), annu(Lb0, 6, 30)
it0, ded0, evs0, c0 = S[5]
real0 = D['Standardtallene (10 år)'] / 1.03 ** 10

# tinglysningsafgift for typiske priser
TA = []
for pr in (1.5e6, 2.7e6, 4e6, 6e6):
    L, Lr, Lb, sk, pa = fees(pr, 5)
    TA.append([g(pr), g(pr * 0.05), g(sk), g(pa), g(pr * 0.05 + sk + pa)])
TAT = table(['Pris', 'Udbetaling 5 %', 'Tinglysning af skøde', 'Tinglysning af pant (realkredit + bank)', 'Kontanter i alt'], TA)

# ydelser
TY = []
for L in (1e6, 2e6, 2.16e6, 3e6):
    TY.append([g(L), g(annu(L, 3, 30)), g(annu(L, 4, 30)), g(annu(L, 5, 30)), g(annu(L, 4, 20))])
TYT = table(['Lån', '3 % – 30 år', '4 % – 30 år', '5 % – 30 år', '4 % – 20 år'], TY)

# rentefradrag
RF = []
for it in (30000, 50000, 80000, 120000):
    one = 0.33 * min(it, 50000) + 0.25 * max(0, it - 50000)
    two = 0.33 * min(it, 100000) + 0.25 * max(0, it - 100000)
    RF.append([g(it), g(one), g(two), g(it - one)])
RFT = table(['Renteudgift pr. år', 'Fradrag, 1 køber', 'Fradrag, 2 købere', 'Netto efter skat (1 køber)'], RF)

# ejendomsværdiskat (beregnet af vurdering, under grundbeløbet)
EV = []
for v in (2e6, 3e6, 4.5e6, 6e6):
    EV.append([g(v), g(v * 0.8), g(v * 0.8 * 0.0051), g(v * 0.8 * 0.0051 / 12)])
EVT = table(['Offentlig vurdering', 'Efter 20 % fradrag', 'Ejendomsværdiskat pr. år (0,51 %)', 'Pr. måned'], EV)

art = f'''<h2 id="kort">Kort svar</h2>
<p>Med standardtallene – en bolig til 2,7 mio. kr. med 5 % udbetaling, realkreditlån til 4 %, banklån til 6 % og 12.000 kr. i husleje for noget tilsvarende – står køberen <b>{g(D['Standardtallene (10 år)'])}</b> bedre efter ti år. Men næsten hele fordelen kommer fra prisstigningen på boligen. Står priserne stille i tre år, er det stort set lige ({g(D['Ingen prisstigning, 3 år'])} til køb), og falder de 2 % om året, vinder leje med {g(abs(D['Prisfald 2 % om året, 3 år']))}</p>
<p>Det er de tre samme ting, der næsten altid afgør regnestykket i Danmark: hvor længe du bor der, hvordan boligpriserne udvikler sig, og om du rent faktisk sparer op, når du lejer. Nedenfor kan du se, hvor meget svaret flytter sig, når du ændrer én ting ad gangen.</p>

<h2 id="slik">Sådan regner beregneren</h2>
<p>Forestil dig to personer, der bor i ens lejligheder i lige mange år. Den ene køber, den anden lejer.</p>
<p>Køberen betaler udbetalingen til sælgeren og tinglysningsafgiften til staten. Resten af prisen lånes. Op til 80 % af prisen kan lånes i et realkreditinstitut, og det, der mangler, lånes typisk i banken til en højere rente. Hver måned betaler køberen ydelse på begge lån. Ydelsen er rente, bidrag og afdrag lagt sammen.</p>
<p>Af renterne får køberen en del tilbage via skatten. Beregneren bruger cirka 33 % af de første 50.000 kr. i renter om året (100.000 kr., hvis I er to på lånet) og cirka 25 % af resten. Oveni kommer ejendomsværdiskat, som beregneren sætter til 0,51 % af 80 % af boligens værdi, og andre ejerudgifter: grundskyld til kommunen, husforsikring og vedligehold. Bor du i en ejerlejlighed, skriver du fællesudgifterne til ejerforeningen i deres eget felt.</p>
<p>Lejeren beholder udbetalingen og pengene til tinglysning og sætter dem i fx aktier eller investeringsforeninger. Er det billigere at leje end at eje en given måned, investerer lejeren forskellen. Er det dyrere, tages forskellen fra investeringerne.</p>
<p>Til sidst sammenlignes køberens friværdi – boligens værdi minus restgælden – med lejerens investeringer. Friværdi er simpelthen den del af boligen, du selv ejer. Begge tal er i kroner det år, du flytter. Den sidste linje i resultatet regner forskellen om til nutidskroner.</p>
<p>En ærlig bemærkning: modellen går ud fra, at lejeren faktisk investerer pengene hver måned. Mange gør det ikke. Afdraget på et boliglån er en slags tvungen opsparing, og den fordel ses ikke i tallene.</p>

<h2 id="eksempler">Eksempler med forskellige forudsætninger</h2>
<p>Hver række starter i standardtallene og ændrer kun én ting (eller to, hvor det står). Tallene er regnet med beregnerens egen formel.</p>
<div id="examples">{EXT}</div>
<p>Det første, man lægger mærke til, er, hvor meget prisstigningen fylder. Med 5 % udbetaling ejer du 2,7 mio. kr. bolig for 135.000 kr. af egne penge. Stiger boligen 3 % om året, er det cirka 80.000 kr. i værdi det første år – mere end hele forskellen mellem ydelse og husleje. Derfor er køb foran med {g(D['Kun 3 år i boligen'])} allerede efter tre år, selv om tinglysning af skøde og pant kostede {g(sk0 + pa0)} på dag ét.</p>
<p>Det virker også den anden vej, fordi du ejer meget bolig for få egne penge. Står priserne stille i tre år, æder tinglysningen og de højere månedlige udgifter fordelen op, og det ender næsten lige. Falder priserne 2 % om året, har lejeren {g(abs(D['Prisfald 2 % om året, 3 år']))} mere efter tre år. Med lang tid i boligen bliver køb til gengæld svært at slå: {g(D['5 år i boligen'])} efter fem år og {g(D['20 år i boligen'])} efter 20 år, hvis priserne stiger 3 % om året.</p>
<p>Huslejen betyder lige så meget som renten. Er en tilsvarende lejebolig til 9.000 kr. om måneden, og stiger priserne kun 1 % om året, vinder leje med {g(abs(D['Husleje 9.000 kr. og 1 % prisstigning']))} efter ti år. Med realkredit på 5 % og bank på 7 % falder fordelen for køb til {g(D['Realkredit 5 %, bank 7 %'])} Med 3 % og 5 % er fordelen {g(D['Realkredit 3 %, bank 5 %'])}</p>
<p>Rækken med 20 % udbetaling viser noget, der overrasker mange. Uden banklån bliver ydelsen lavere, og der er kun ét pantebrev at tinglyse. Men fordelen for køb bliver en smule mindre, {g(D['20 % udbetaling (intet banklån)'])}, fordi lejeren i den række også har 540.000 kr. at investere fra start, og 6 % afkast på dem slår de sparede bankrenter.</p>
<p>To købere på lånet får den høje fradragsværdi på op til 100.000 kr. i renter i stedet for 50.000 kr. Det første år er renterne cirka 110.000 kr., så det er en mærkbar forskel: {g(D['2 købere'] - D['Standardtallene (10 år)'])} ekstra over ti år. Fællesudgifter på 2.500 kr. om måneden i en ejerforening trækker til gengæld fordelen ned til {g(D['Ejerforening 2.500 kr./md.'])}</p>

<h3 id="nutid">Store tal i fremtidige kroner</h3>
<p>Alt vokser i beregneren: boligen, huslejen og investeringerne. En bolig til 2,7 mio. kr. er cirka {g(2.7e6 * 1.03 ** 10)} værd om ti år, hvis priserne stiger 3 % om året. Køberens fordel på {g(D['Standardtallene (10 år)'])} svarer til omkring <b>{g(real0)}</b> i nutidskroner. Det er det tal, der er nemmest at forholde sig til.</p>

<h2 id="maned">Hvad koster det om måneden?</h2>
<p>Med 5 % udbetaling låner du 2.565.000 kr. Realkreditlånet dækker 80 % af prisen, altså 2.160.000 kr., og banken resten, 405.000 kr. Med 4 % og 6 % over 30 år bliver ydelsen {g(pR0)} på realkreditlånet og {g(pB0)} på banklånet, i alt <b>{g(pR0 + pB0)}</b> om måneden.</p>
<p>I den første måned er {g(it0)} af det renter. Rentefradraget giver {g(ded0)} tilbage. Ejendomsværdiskatten er omkring {g(evs0)} om måneden, og andre ejerudgifter på 1 % om året lægger {g(2.7e6 * 0.01 / 12)} til. Alt i alt koster det at eje cirka {g(c0)} den første måned mod 12.000 kr. i husleje. Det er dyrere at eje i starten, men ydelsen på et fastforrentet lån står stille, mens huslejen stiger.</p>
<p>Ydelse pr. måned på annuitetslån ved forskellige renter (inkl. bidrag, men uden gebyrer):</p>
{TYT}
<p>Et procentpoint i rente gør en stor forskel. På 2 mio. kr. er forskellen mellem 3 % og 5 % rente omkring {g(annu(2e6, 5, 30) - annu(2e6, 3, 30))} om måneden. Lån med 20 års løbetid giver højere ydelse, men du betaler gælden hurtigere ud og betaler mindre i renter i alt.</p>
<p>Husk, at realkreditinstituttet også tager et bidrag hver måned – en slags gebyr i procent af restgælden. Rentefeltet i beregneren skal derfor være renten plus bidraget, som det står i dit lånetilbud. Til sammenligning opgør Nationalbanken, at den gennemsnitlige rente på danskernes samlede boliggæld inklusive bidrag var 3,52 % i juli 2026. Nye lån kan ligge både over og under det, afhængigt af lånetype.</p>

<h2 id="regler">Danske regler, der påvirker regnestykket</h2>
<h3>Udbetaling: de 5 %</h3>
<p>Ifølge bekendtgørelsen om god skik for boligkredit skal du som udgangspunkt betale en passende udbetaling, når du køber. Finanstilsynets vejledning siger, at 5 % af købesummen som udgangspunkt er passende. Banken kan kræve mere. Realkreditlånet må højst være 80 % af boligens værdi, så de sidste 15 % lånes normalt i banken.</p>
<p>Finanstilsynet anser desuden en gældsfaktor over 4 for høj. Gældsfaktor er din samlede gæld delt med husstandens årsindkomst før skat. Tjener I tilsammen 700.000 kr., ligger 4 gange indkomsten på 2,8 mio. kr. Det er ikke et fast loft, men banken skal være mere forsigtig, når du låner mere – især i lån med variabel rente.</p>

<h3>Tinglysningsafgift i 2026</h3>
<p>Når du køber, skal skødet tinglyses. Det koster 1.850 kr. plus 0,6 % af købesummen. Hvert pantebrev – også det, banken får sikkerhed i – koster 1.825 kr. plus 1,25 % af beløbet. Den variable sats på pant blev sat ned fra 1,45 % til 1,25 % fra 1. januar 2026.</p>
{TAT}
<p>Tabellen regner med 5 % udbetaling, realkredit op til 80 % og banklån for resten. Ved et lån med kurstab, eller hvis pantebrevet lyder på et større beløb end lånet, bliver pantafgiften lidt højere.</p>

<h3>Rentefradrag</h3>
<p>Renteudgifter trækkes fra i kapitalindkomsten. Skatteministeriet har oplyst Folketinget, at skatteværdien er cirka 33 % for negativ kapitalindkomst under 50.000 kr. (100.000 kr. for ægtefæller) og cirka 25 % over. Tallet afhænger af kommuneskatten, og kirkeskat er ikke med. Renterne kommer automatisk på årsopgørelsen fra långiveren, men tjek forskudsopgørelsen hos Skattestyrelsen, når du har købt, så fradraget kommer med fra starten.</p>
{RFT}
<p>Lejeren har ikke noget tilsvarende fradrag. Til gengæld beskattes afkastet af aktier og fonde, og det er ikke med i beregneren. Vil du tage højde for skatten, kan du skrive et lidt lavere afkast ind.</p>

<h3>Ejendomsværdiskat og grundskyld efter 2024</h3>
<p>Siden 2024 beregnes boligskatterne ud fra de nye offentlige vurderinger. Vurderingsstyrelsen trækker 20 % fra vurderingen, før skatten regnes ud – det kaldes forsigtighedsprincippet. Ejendomsværdiskatten er 0,51 % af det beløb op til et grundbeløb og 1,4 % af resten. Grundbeløbet var 9,2 mio. kr. i 2024 og 2025 og reguleres fra 2026, så det rammer kun dyre boliger.</p>
{EVT}
<p>Beregneren bruger boligens pris som vurdering og lader den stige med priserne. I virkeligheden kan vurderingen være lavere end prisen. Grundskylden går til kommunen og afhænger af grundværdien og kommunens promille, så den ligger i feltet «Andre ejerudgifter». Har du købt i en kommune med høj grundskyld, så sæt feltet op. Stiger boligskatterne, kan du låne til stigningen via et indefrysningslån, som alle boligejere kan få.</p>

<h3>Når du lejer</h3>
<p>Lejeloven tillader, at udlejeren kræver højst 3 måneders husleje i depositum og op til 3 måneders forudbetalt leje. Med 12.000 kr. i husleje kan det altså blive 72.000 kr. ved indflytning. Depositummet er bundne penge, og den forudbetalte leje er husleje betalt på forhånd. Beregneren regner ikke med dem, så i praksis har lejeren lidt mindre at investere de første år.</p>

<h3>Styringsrenten og inflationen</h3>
<p>Nationalbanken hævede renten 11. september 2026: udlånsrenten er nu 2,25 %, og foliorenten og indskudsbevisrenten er 2,10 %.</p>
<p>Danmarks Statistik opgjorde inflationen til 2,2 % i oktober 2026. Huslejestigningen står derfor på 2 % i beregneren, og boligpriserne på 3 %. Det er valg, ikke prognoser. Prøv også 0 og 5 % for boligpriserne – det viser hurtigt, hvor robust dit svar er.</p>

<h2 id="udenfor">Det, beregneren ikke tager med</h2>
<p>Når du sælger, betaler du typisk mæglersalær, annoncering og ofte en tilstandsrapport og en elinstallationsrapport. Når du køber, kommer der ofte kurtage, lånesagsgebyr og et kurstab på realkreditlånet. Flytningen koster også. Ingen af delene er med.</p>
<p>En simpel regel: læg engangsudgifterne sammen og træk dem fra fordelen ved køb. Bor du kun to-fire år, er det ofte netop dem, der vender regnestykket.</p>
<p>Fastforrentet eller variabelt lån betyder også noget. Et fastforrentet lån holder ydelsen fast i 30 år. Et lån med variabel rente kan starte billigere, men følger renten. Kører du beregneren med en rente, der er 1,5 procentpoint højere end dit tilbud, ser du, om du kan tåle en stigning.</p>

<h2 id="valg">Hvornår giver det mening at leje, og hvornår at købe?</h2>
<p>Leje er ofte det bedste valg, hvis du måske flytter inden for få år, hvis huslejen er lav i forhold til prisen, eller hvis du ikke har udbetalingen endnu. 12.000 kr. om måneden for en bolig til 2,7 mio. kr. er 5,3 % af prisen om året. 9.000 kr. er kun 4 %, og så vinder leje oftere. Bruger du årene som lejer til at spare op – fx på en aktiesparekonto eller i en investeringsforening – står du stærkere, når du køber.</p>
<p>Køb passer bedst, når du regner med at blive boende i mange år, har en sikker indkomst og ved, at du ikke selv ville spare op som lejer. Det har også værdi, at ingen kan opsige dig, og at du selv bestemmer over boligen.</p>
<p>Et konkret råd: kør beregneren én gang til med 1 % prisstigning og en rente, der er 1,5 procentpoint højere. Hvis køb stadig vinder, er valget robust – også hvis markedet bliver dårligere end forventet.</p>
'''

FAQ = [
    ('Kan det betale sig at købe frem for at leje i 2026?', f'Det afhænger af huslejen, boligpriserne og hvor længe du bliver boende. Med 2,7 mio. kr., 5 % udbetaling, 4 % realkredit, 6 % bank og 12.000 kr. i husleje giver køb {g(D["Standardtallene (10 år)"])} mere efter ti år, hvis priserne stiger 3 % om året. Falder priserne 2 % om året, og du flytter efter tre år, vinder leje med {g(abs(D["Prisfald 2 % om året, 3 år"]))}'),
    ('Hvor meget skal jeg have i udbetaling?', 'Som udgangspunkt 5 % af købesummen. Det er Finanstilsynets udgangspunkt for en passende udbetaling. På en bolig til 2,7 mio. kr. er det 135.000 kr., plus tinglysningsafgift og andre omkostninger.'),
    ('Hvad koster tinglysning af skøde og pantebrev i 2026?', 'Skødet koster 1.850 kr. plus 0,6 % af prisen. Hvert pantebrev koster 1.825 kr. plus 1,25 % af beløbet. På en bolig til 2,7 mio. kr. med 5 % udbetaling bliver det samlet ' + g(sk0 + pa0)),
    ('Hvor meget er rentefradraget værd?', 'Cirka 33 % af renter op til 50.000 kr. om året (100.000 kr. for ægtefæller) og cirka 25 % af resten. Betaler du 80.000 kr. i renter alene, får du omkring 24.000 kr. tilbage.'),
    ('Hvor meget kan jeg låne i realkredit?', 'Op til 80 % af boligens værdi til en helårsbolig. Resten af lånet, ud over udbetalingen, tager du typisk i banken til en højere rente.'),
    ('Hvad er ydelsen på et lån på 2 millioner?', f'Med 4 % rente inkl. bidrag og 30 års løbetid er den {g(annu(2e6, 4, 30))} om måneden. Med 5 % er den {g(annu(2e6, 5, 30))} Gebyrer kommer oveni.'),
    ('Hvad er ejendomsværdiskatten på min bolig?', '0,51 % af den offentlige vurdering efter 20 % fradrag, op til grundbeløbet, og 1,4 % over. Er vurderingen 3 mio. kr., bliver det 12.240 kr. om året. Grundskyld til kommunen kommer oveni.'),
    ('Hvad er Nationalbankens rente nu?', 'Fra 11. september 2026 er udlånsrenten 2,25 %, og foliorenten, diskontoen og indskudsbevisrenten er 2,10 %.'),
    ('Hvor stort et depositum kan en udlejer kræve?', 'Højst 3 måneders husleje i depositum og op til 3 måneders forudbetalt leje. Med en husleje på 10.000 kr. kan det blive op til 60.000 kr. i alt ved indflytning.'),
    ('Hvilken prisstigning skal jeg skrive ind?', 'Ingen ved det. Standarden er 3 % om året for boligen og 2 % for huslejen; inflationen var 2,2 % i oktober 2026. Prøv også 0 % og 5 % for at se, hvor meget svaret ændrer sig.'),
]

art += '<h2 id="faq" style="margin-top:22px">Ofte stillede spørgsmål</h2>' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + f'''
<p class="note">Kilder (kontrolleret {CHK}): <a href="https://www.nationalbanken.dk/da/viden-og-nyheder/presse/arkiv/2026/renteforhoejelse-10-09-2026" rel="nofollow">Nationalbanken – renteforhøjelse 10.9.2026</a>; <a href="https://www.nationalbanken.dk/en/news-and-knowledge/press/archive/2026/foreign-exchange-and-liquidity-and-monthly-balance-sheet-october-2026-03-11-2026" rel="nofollow">Nationalbanken – månedsbalance oktober 2026</a>; <a href="https://www.nationalbanken.dk/en/news-and-knowledge/data-and-statistics/banking-and-mortgage-lending/lending/20260827-housing-debt-has-become-slightly-more-expensive" rel="nofollow">Nationalbanken – rente på boliggæld juli 2026</a>; <a href="https://dst.dk/en/statistik/emner/oekonomi/prisindeks/forbrugerprisindeks" rel="nofollow">Danmarks Statistik – forbrugerprisindeks</a>; <a href="https://info.skat.dk/data.aspx?oid=2048607" rel="nofollow">Den juridiske vejledning E.B.2.6.1 – tinglysningsafgift</a>; <a href="https://skat.dk/erhverv/afgifter-paa-varer-og-ydelser-punktafgifter/nyhedsbrev-afgifter/tinglysningsafgift-ny-afgiftssats-pr-1-januar-2026" rel="nofollow">Skattestyrelsen – ny afgiftssats pr. 1.1.2026</a>; <a href="https://www.ft.dk/samling/20241/almdel/sau/spm/149/svar/2110625/2975428.pdf" rel="nofollow">Skatteministeriet – svar om rentefradragets skatteværdi</a>; <a href="https://info.skat.dk/data.aspx?oid=1948982" rel="nofollow">Den juridiske vejledning C.H.4.2.5.1 – ejendomsværdiskat</a>; <a href="https://www.borger.dk/oekonomi-skat-su/Skat/ejendomsvurdering--grundskyld-og-ejendomsvaerdiskat" rel="nofollow">borger.dk – ejendomsvurdering og boligskatter</a>; <a href="https://www.retsinformation.dk/eli/lta/2025/1443/pdf" rel="nofollow">Bekendtgørelse om god skik for boligkredit (nr. 1443/2025)</a>; <a href="https://www.retsinformation.dk/api/pdf/237994" rel="nofollow">Finanstilsynet – vejledning om god skik for boligkredit</a>; <a href="https://www.retsinformation.dk/api/pdf/188319" rel="nofollow">Lovforslag om realkreditlån (lånegrænse 80 %)</a>; <a href="https://www.retsinformation.dk/eli/lta/2022/341" rel="nofollow">Lejeloven (LOV nr. 341/2022) § 59</a>. Eksemplerne er regnet med beregnerens formel. Generel information, ikke økonomisk rådgivning.</p>'''

TITLE = 'Leje eller købe 2026 – beregner med rentefradrag og tinglysning'
DESC = 'Sammenlign leje og køb i Danmark: 5 % udbetaling, realkredit + banklån, rentefradrag ca. 33 %, tinglysningsafgift og ejendomsværdiskat. Med eksempler.'
SUM = f'<b>Kort svar:</b> En bolig til 2,7 mio. kr. med 5 % udbetaling, 4 % realkredit, 6 % banklån og 12.000 kr. i husleje giver køb ca. <b>{g(D["Standardtallene (10 år)"])}</b> i fordel efter ti år med 3 % årlig prisstigning (2026-regler: tinglysning 0,6 % + 1,25 %, rentefradrag ca. 33 %). Står priserne stille, og du flytter efter tre år, er det næsten lige.'

if __name__ == '__main__':
    print({k: round(v) for k, v in D.items()}, round(pR0 + pB0), round(c0), round(sk0 + pa0))
    sp = '/home/claude/honglifecalc/build/summaries.json'
    sm = json.load(open(sp, encoding='utf-8')); sm[P] = SUM
    json.dump(sm, open(sp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    out = build(P, TITLE, DESC, art, FAQ, form=form, calc=calc)
    s = open(out, encoding='utf-8').read()
    s = s.replace('<p>Indtast boligens pris, udbetaling, rente, husleje for en tilsvarende bolig og hvor længe du bliver boende.</p>',
                  '<p>Indtast pris, udbetaling, renter på realkredit- og banklån, husleje for en tilsvarende bolig og hvor længe du bliver boende.</p>')
    open(out, 'w', encoding='utf-8').write(s)
    add_top(out, [('Lavet af', 'Hong Life Calculators'), ('Kontrolleret', CHK), ('Kilder', 'Nationalbanken, Danmarks Statistik, Skattestyrelsen, Finanstilsynet')],
            [('form', 'Beregner'), ('kort', 'Kort svar'), ('slik', 'Sådan regner den'), ('eksempler', 'Eksempler'),
             ('maned', 'Pris pr. måned'), ('regler', 'Danske regler'), ('udenfor', 'Det, der ikke er med'),
             ('valg', 'Hvornår leje, hvornår købe'), ('faq', 'Ofte stillede spørgsmål')], 'På denne side', ('#examples', 'da'))
    print(out)
