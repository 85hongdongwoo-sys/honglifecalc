"""Norge: leie eller kjøpe (2026-12-09). Formel = sidens egen sammenligning (leietakerens investeringer mot kjøperens
egenkapital, månedlig rentesrente), med disse endringene:
- nye felt: nedbetalingstid ('term', før fast 25 år), husleieøkning ('rg', før lik boligprisveksten), rentefradrag ('tx', 22 %),
  boligtype ('typ': selveier med dokumentavgift 2,5 % / borettslag uten), felleskostnader ('fk', kr/mnd);
- terminbeløpet stopper når lånet er nedbetalt; rentefradraget trekkes fra kjøperens månedlige kostnad;
- dokumentavgiften betales ved kjøp, så leietakeren starter med egenkapital + dokumentavgift investert;
- standardverdier: egenkapital 15 %, rente 5,4 % (SSB oktober 2026: 5,39 % på nye nedbetalingslån), 30 år, eierkostnader 1 %.
Kontroll 9. desember 2026: Norges Bank (styringsrente 4,5 %, møte 4.11.2026, neste beslutning 17.12.2026), SSB KPI oktober 2026
(3,6 %), SSB renter i banker og kredittforetak (oktober 2026, publ. 27.11.2026), Finanstilsynet Risk Outlook juni 2026 (maks
belåningsgrad 90 % fra desember 2024), Finanstilsynet fleksibilitetskvoter 1. kv. 2026 (10 % / Oslo 8 %), utlånsforskriften § 6
(gjeld maks 5 × inntekt), Skatteetaten (fradrag 22 % av renter), Kartverket (dokumentavgift 2,5 %).
Utelatt (ikke bekreftet i dag på offisiell side): stresstest-satser, tinglysingsgebyr for selveier, skatt på leietakerens investeringer."""
import sys, json; sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
P = '/no/leie-eller-kjope-kalkulator.html'
CHK = '9. desember 2026'


def rvb(pr, dp, mr, rent, yrs, app, own, inv, term, rg, tx=22, typ='s', fk=0):
    L = pr * (1 - dp / 100); i = mr / 1200; n = term * 12
    pay = 0 if L <= 0 else (L * i / (1 - (1 + i) ** -n) if i else L / n)
    dok = pr * 0.025 if typ == 's' else 0
    bal = L; port = pr * dp / 100 + dok; home = pr; ri = (1 + inv / 100) ** (1 / 12) - 1; ag = (1 + app / 100) ** (1 / 12)
    for k in range(round(yrs * 12)):
        if k < n:
            it = bal * i; bal = bal * (1 + i) - pay; c = pay - it * tx / 100
        else:
            bal = 0; c = 0
        c += home * own / 1200 + fk
        port = port * (1 + ri) + (c - rent); home *= ag
        if k % 12 == 11:
            rent *= 1 + rg / 100; fk *= 1 + rg / 100
    return home - max(0, bal), port, pay, dok


def annu(L, r, yrs):
    i = r / 1200; n = yrs * 12
    return L * i / (1 - (1 + i) ** -n)


def g(x): return f'{x:,.0f}'.replace(',', ' ') + ' kr'


B = dict(pr=4.2e6, dp=15, mr=5.4, rent=19000, yrs=10, app=3, own=1, inv=6, term=30, rg=3)


def run(**k):
    a = dict(B); a.update(k); return rvb(**a)


form = '''<form class="card" id="form" onsubmit="return false"><h2>Dine tall</h2><label class="f"><span>Boligpris (kr)</span><input id="pr" inputmode="decimal" value="4 200 000"></label><label class="f"><span>Boligtype</span><select id="typ"><option value="s" selected>Selveier (dokumentavgift 2,5 %)</option><option value="b">Borettslag (ingen dokumentavgift)</option></select></label><label class="f"><span>Egenkapital (%)</span><input id="dp" inputmode="decimal" value="15"></label><label class="f"><span>Boliglånsrente (% nominelt)</span><input id="mr" inputmode="decimal" value="5,4"></label><label class="f"><span>Nedbetalingstid (år)</span><input id="term" inputmode="decimal" value="30"></label><label class="f"><span>Rentefradrag (% av rentene)</span><input id="tx" inputmode="decimal" value="22"></label><label class="f"><span>Månedlig husleie for en tilsvarende bolig (kr)</span><input id="rent" inputmode="decimal" value="19 000"></label><label class="f"><span>Felleskostnader som eier (kr/mnd)</span><input id="fk" inputmode="decimal" value="0"></label><label class="f"><span>Antall år du blir boende</span><input id="yrs" inputmode="decimal" value="10"></label><label class="f"><span>Boligprisvekst (%/år)</span><input id="app" inputmode="decimal" value="3"></label><label class="f"><span>Husleieøkning (%/år)</span><input id="rg" inputmode="decimal" value="3"></label><label class="f"><span>Øvrige eierkostnader (eiendomsskatt, forsikring, vedlikehold, %/år)</span><input id="own" inputmode="decimal" value="1"></label><label class="f"><span>Avkastning på investeringer hvis du leier (%/år)</span><input id="inv" inputmode="decimal" value="6"></label></form>'''

calc = '''function calc(){const pr=Math.max(0,num('pr')),dp=Math.min(100,Math.max(0,num('dp'))),L=pr*(1-dp/100),i=num('mr')/1200,T=Math.max(1,Math.round(num('term')||30)),n=T*12,pay=L<=0?0:(i?L*i/(1-Math.pow(1+i,-n)):L/n),Y=Math.max(0,num('yrs')),M=Math.round(Y*12),tx=Math.min(100,Math.max(0,num('tx')))/100,dok=$('typ').value==='s'?pr*.025:0;
 let bal=L,port=pr*dp/100+dok,rent=Math.max(0,num('rent')),fk=Math.max(0,num('fk')),home=pr;const ri=Math.pow(1+num('inv')/100,1/12)-1,ag=Math.pow(1+num('app')/100,1/12),rg=num('rg')/100,r0=rent,c0=pay-L*i*tx+pr*num('own')/1200+fk;
 for(let k=0;k<M;k++){let c=0;if(k<n){const it=bal*i;bal=bal*(1+i)-pay;c=pay-it*tx}else bal=0;c+=home*num('own')/1200+fk;port=port*(1+ri)+(c-rent);home*=ag;if(k%12===11){rent*=1+rg;fk*=1+rg}}
 const buy=home-Math.max(0,bal),w=buy>=port,inf=Math.pow(1+num('app')/100,Y);
 return big(w?'Kjøp lønner seg med':'Leie lønner seg med',mf(Math.abs(buy-port)),'etter '+nn(Y)+' år')+kv([['Egenkapital i boligen (verdi − restgjeld)',mf(buy),w?'pos':''],['Leietakerens investeringer',mf(port),w?'':'pos'],['Terminbeløp ('+T+' år, annuitet)',mf(pay)],['Første måned som eier, etter rentefradrag',mf(c0)],['Første måned husleie',mf(r0)],['Dokumentavgift ved kjøp',mf(dok)],['Forskjell i dagens kroner (delt på boligprisveksten)',mf(Math.abs(buy-port)/inf),'t']])+'<p class="note">Tinglysingsgebyr, meglerhonorar ved salg, flyttekostnader og skatt på leietakerens avkastning er ikke med.</p>'}'''

R = {}
cases = [('Standardtallene (10 år)', {}), ('Bare 3 år i boligen', dict(yrs=3)), ('5 år i boligen', dict(yrs=5)),
         ('20 år i boligen', dict(yrs=20)), ('Rente 6,5 %', dict(mr=6.5)), ('Rente 4,5 %', dict(mr=4.5)),
         ('Husleie 13 000 kr', dict(rent=13000)), ('Boligprisvekst 1 %', dict(app=1)), ('Avkastning 8 %', dict(inv=8)),
         ('Husleie 13 000 kr og prisvekst 1 %', dict(rent=13000, app=1)), ('Ingen prisvekst, 3 år', dict(app=0, yrs=3)),
         ('Uten rentefradrag', dict(tx=0)), ('Borettslag, 3 500 kr i felleskostnader', dict(typ='b', fk=3500)), ('Egenkapital 30 %', dict(dp=30))]
ex = []
for lab, k in cases:
    b, p, pay, dok = run(**k); d = b - p; R[lab] = (b, p, pay, d)
    ex.append([lab, g(pay), g(b), g(p), ('Kjøp ' if d >= 0 else 'Leie ') + g(abs(d))])
EXT = table(['Situasjon', 'Terminbeløp', 'Egenkapital i boligen', 'Leietakerens investeringer', 'Best'], ex)
D = {k: v[3] for k, v in R.items()}
pay0 = R['Standardtallene (10 år)'][2]
L0 = 4.2e6 * 0.85
first_int = L0 * 5.4 / 1200
net0 = pay0 - first_int * 0.22 + 4.2e6 * 0.01 / 12
real0 = D['Standardtallene (10 år)'] / 1.03 ** 10

TB = []
for L in (2e6, 3e6, 3.57e6, 4.5e6):
    TB.append([g(L), g(annu(L, 4.5, 30)), g(annu(L, 5.4, 25)), g(annu(L, 5.4, 30)), g(annu(L, 6.5, 30))])
TBT = table(['Lånebeløp', '4,5 % – 30 år', '5,4 % – 25 år', '5,4 % – 30 år', '6,5 % – 30 år'], TB)

EK = []
for pr in (3e6, 4.2e6, 5.5e6, 7e6):
    EK.append([g(pr), g(pr * 0.10), g(pr * 0.025), g(pr * 0.125), g(pr * 0.9 / 5)])
EKT = table(['Boligpris', 'Minste egenkapital (10 %)', 'Dokumentavgift (selveier)', 'Kontanter totalt', 'Inntekt som trengs for 90 % lån (5 × inntekt)'], EK)

art = f'''<h2 id="kort">Kort svar</h2>
<p>Med standardtallene i kalkulatoren – en selveierleilighet til 4,2 millioner, 15 % egenkapital, 5,4 % rente over 30 år og 19 000 kr i husleie for en tilsvarende bolig – står kjøperen <b>{g(D['Standardtallene (10 år)'])}</b> bedre etter ti år. Etter tre år er forspranget bare {g(D['Bare 3 år i boligen'])}, før megler, tinglysing og flytting. Er husleien 13 000 kr og prisene stiger 1 % i året, er det leie som vinner, med {g(abs(D['Husleie 13 000 kr og prisvekst 1 %']))}.</p>
<p>Forskjellen kommer nesten alltid an på tre ting: hvor lenge du blir boende, hvor mye boligprisene stiger, og om du faktisk klarer å spare og investere pengene du ikke bruker på bolig. Resten av siden viser hvor følsomt svaret er for hver av dem.</p>

<h2 id="slik">Slik regner kalkulatoren</h2>
<p>Tenk deg to personer som bor i like leiligheter like lenge. Den ene kjøper, den andre leier.</p>
<p>Kjøperen bruker egenkapitalen og betaler dokumentavgift til staten (2,5 % for selveier). Hver måned går terminbeløpet til banken. Av renteutgiftene får kjøperen 22 % tilbake gjennom skatten, så den reelle kostnaden er lavere enn terminbeløpet. I tillegg kommer eierkostnader som forsikring, kommunale avgifter, eiendomsskatt der kommunen har det, og vedlikehold. Har du kjøpt i borettslag, legger du felleskostnadene inn i eget felt.</p>
<p>Leietakeren beholder egenkapitalen og dokumentavgiften og setter dem i fond. Hver måned investerer leietakeren også forskjellen mellom det eieren betaler og husleien. Koster det mer å leie enn å eie, tas forskjellen ut av fondet i stedet.</p>
<p>Til slutt sammenlignes boligens verdi minus restgjeld med verdien av leietakerens fond. Begge regnes i kroner det året du flytter, og siste linje i resultatet regner forskjellen om til dagens kroner.</p>
<p>En ærlig advarsel: regnestykket forutsetter at leietakeren er disiplinert. Den som leier og bruker opp mellomlegget, får ikke fondet kalkulatoren viser. Boliglånet er for mange en tvungen sparing, og det er en reell fordel som ikke synes i tallene.</p>

<h2 id="eksempler">Eksempler med ulike forutsetninger</h2>
<p>Alle radene starter med standardtallene og endrer én ting. Tallene er regnet ut med kalkulatorens egen formel.</p>
<div id="examples">{EXT}</div>
<p>Med standardtallene vinner kjøp i nesten alle radene. Grunnen er enkel: husleien på 19 000 kr er nesten like høy som det eieren betaler etter rentefradraget, rundt {g(net0)} den første måneden. Da har leietakeren nesten ingenting å investere hver måned, mens kjøperen får hele prisveksten på boligen.</p>
<p>Bildet endrer seg når husleien er lav i forhold til prisen. Med 13 000 kr i husleie og 1 % årlig prisvekst ligger leie {g(abs(D['Husleie 13 000 kr og prisvekst 1 %']))} foran etter ti år. Står prisene helt stille og du flytter etter tre år, vinner også leie, med {g(abs(D['Ingen prisvekst, 3 år']))}. Renten betyr mye, men mindre enn mange tror: på 6,5 % blir fordelen for kjøp {g(D['Rente 6,5 %'])}, på 4,5 % {g(D['Rente 4,5 %'])}. Uten rentefradraget krymper fordelen til {g(D['Uten rentefradrag'])}.</p>
<p>Borettslag-raden viser noe mange glemmer. Uten dokumentavgift starter kjøperen bedre, men 3 500 kr i felleskostnader hver måned spiser opp mye av fordelen. Felleskostnadene dekker ofte renter og avdrag på fellesgjelden, så se på totalprisen – ikke bare prisantydningen.</p>

<h3 id="dagens">Store tall i fremtidige kroner</h3>
<p>Alt vokser i kalkulatoren: boligen, husleien og fondet. 4,2 millioner med 3 % årlig vekst blir rundt {g(4.2e6 * 1.03 ** 10)} på ti år. Fordelen på {g(D['Standardtallene (10 år)'])} tilsvarer omtrent <b>{g(real0)}</b> i dagens kroner, og det er dette tallet som er lettest å forholde seg til.</p>

<h2 id="maned">Hva koster det i måneden?</h2>
<p>Med 15 % egenkapital låner du 3 570 000 kr. Terminbeløpet på et 30-årig annuitetslån med 5,4 % rente blir {g(pay0)}. Den første måneden er rundt {g(first_int)} av dette renter. Får du 22 % av rentene tilbake på skatten og legger til eierkostnader på 1 % av boligverdien i året, ender månedskostnaden på cirka {g(net0)}.</p>
<p>Husleien for en tilsvarende bolig er 19 000 kr. Å eie er altså dyrere de første årene, men husleien stiger mens terminbeløpet står stille (så lenge renten ikke endres). Over tid snus bildet.</p>
<p>Terminbeløp på annuitetslån for noen vanlige lånebeløp, regnet med samme formel:</p>
{TBT}
<p>Tabellen viser hvor mye ett prosentpoeng betyr. På et lån på 3 millioner er forskjellen mellom 4,5 % og 6,5 % rente nesten 3 800 kr i måneden. De fleste boliglån i Norge har flytende rente, så det lønner seg å regne på en høyere rente også.</p>

<h2 id="regler">Norske regler som påvirker regnestykket</h2>
<h3>Hvor mye egenkapital trenger du?</h3>
<p>Etter utlånsforskriften kan et nedbetalingslån med pant i bolig være på høyst 90 % av boligens verdi. Finanstilsynet skriver at grensen ble hevet fra 85 til 90 % i desember 2024. Det betyr minst 10 % egenkapital. I tillegg sier forskriften at samlet gjeld ikke skal være mer enn fem ganger brutto årsinntekt.</p>
{EKT}
<p>Bankene kan gå utenom kravene for en liten andel av lånene hvert kvartal: inntil 10 % av verdien av nye boliglån, og i Oslo inntil 8 % (eller inntil 15 millioner kroner). Det er unntak, ikke noe du kan regne med.</p>
<p>Dokumentavgiften kommer på toppen av egenkapitalen. Kjøper du en selveier til 4,2 millioner, må du altså ha 420 000 kr pluss 105 000 kr i dokumentavgift, i tillegg til tinglysingsgebyr.</p>

<h3>Rentefradraget</h3>
<p>Skatteetaten gir fradrag for renter på lån, og fradraget er 22 % av rentekostnadene. Betaler du 190 000 kr i renter i løpet av et år, får du altså 41 800 kr lavere skatt. Feltet «Rentefradrag» står på 22; setter du det til 0, ser du hvor mye fradraget betyr for resultatet.</p>
<p>Leietakeren har ingen tilsvarende fordel. Gevinster på fond og aksjer blir dessuten beskattet, noe kalkulatoren ikke tar med. Vil du ta høyde for skatten, kan du skrive inn en litt lavere avkastning.</p>

<h3>Selveier eller borettslag</h3>
<p>Kartverket krever dokumentavgift på 2,5 % av markedsverdien når en fast eiendom skifter eier. Det gjelder selveierboliger og eneboliger. Andeler i borettslag er unntatt fra dokumentavgift; Kartverket tar bare et gebyr på 545 kr for å tinglyse overføringen. Til gjengjeld overtar du en del av fellesgjelden, som betales via felleskostnadene.</p>

<h3>Styringsrenten og prisveksten</h3>
<p>Norges Bank holdt styringsrenten uendret på <b>4,5 %</b> på møtet 4. november 2026. Neste rentebeslutning kommer 17. desember 2026. Ifølge SSB var gjennomsnittsrenten på nye nedbetalingslån med pant i bolig 5,39 % i oktober 2026, og standardverdien på 5,4 % i kalkulatoren er hentet derfra.</p>
<p>Konsumprisindeksen var 3,6 % høyere i oktober 2026 enn ett år tidligere, viser SSB. Standardverdien for husleieøkning og boligprisvekst er satt litt lavere, til 3 %. Det er et valg, ikke en prognose – prøv gjerne både 2 og 5 %.</p>

<h2 id="utenfor">Det kalkulatoren ikke tar med</h2>
<p>Ved kjøp betaler du tinglysingsgebyr for skjøte og pantedokument. Ved salg kommer meglerhonorar, markedsføring og ofte en takst eller tilstandsrapport. Flytting koster også. Ingen av disse beløpene er med i resultatet.</p>
<p>En enkel tommelfingerregel: legg sammen disse engangskostnadene og trekk dem fra fordelen for kjøp. Ved kort botid, to til fire år, er det ofte nettopp disse kostnadene som avgjør.</p>
<p>Gevinst ved salg av egen bolig er skattefri når du har eid boligen i mer enn ett år og brukt hele boligen som egen bolig i minst ett av de to siste årene før salget (skatteloven § 9-3). Det er en av grunnene til at eie ofte kommer godt ut i Norge, og kalkulatoren regner da også egenkapitalen uten skatt.</p>

<h2 id="valg">Når passer det å leie, og når å kjøpe?</h2>
<p>Leie er ofte fornuftig hvis du kanskje flytter innen få år, hvis husleien er lav i forhold til prisen (19 000 kr i måneden på en bolig til 4,2 millioner er 5,4 % av prisen i året, mens 13 000 kr bare er 3,7 % – og ved så lav husleie vinner leie oftere), eller hvis du ikke har egenkapital nok og må vente uansett. Da er det klokt å spare jevnt i et fond eller på BSU-konto mens du leier.</p>
<p>Kjøp passer bedre når du blir boende lenge, når du har en trygg inntekt som tåler høyere rente, og når du vet at du ikke klarer å spare like mye som leietaker. Det har også en verdi å slippe å flytte når utleieren vil selge.</p>
<p>Et konkret råd: kjør kalkulatoren én gang til med renten satt 1,5 prosentpoeng høyere og boligprisveksten satt til 1 %. Hvis kjøp fortsatt kommer best ut, står valget ditt støtt også i et dårligere marked.</p>
'''

FAQ = [
    ('Lønner det seg å leie eller kjøpe bolig i 2026?', f'Det kommer an på husleien, prisveksten og botiden. Med 4,2 millioner, 15 % egenkapital, 5,4 % rente og 19 000 kr i husleie gir kjøp {g(D["Standardtallene (10 år)"])} mer etter ti år. Med 13 000 kr i husleie og 1 % prisvekst er leie {g(abs(D["Husleie 13 000 kr og prisvekst 1 %"]))} bedre.'),
    ('Hvor mye egenkapital må jeg ha for å kjøpe bolig?', 'Minst 10 %, fordi boliglånet etter utlånsforskriften kan være på høyst 90 % av boligens verdi (fra desember 2024). På en bolig til 4 millioner er det 400 000 kr, pluss dokumentavgift hvis det er selveier.'),
    ('Hva er dokumentavgiften?', 'En avgift til staten på 2,5 % av markedsverdien når fast eiendom skifter eier. På 4,2 millioner blir det 105 000 kr. Andeler i borettslag er unntatt; der betaler du 545 kr i tinglysingsgebyr.'),
    ('Hvor mye får jeg tilbake i rentefradrag?', '22 % av renteutgiftene. Betaler du 150 000 kr i renter på et år, blir skatten 33 000 kr lavere.'),
    ('Hvor mye kan jeg låne?', 'Samlet gjeld kan ikke være mer enn fem ganger brutto årsinntekt. Med 700 000 kr i inntekt og ingen annen gjeld er grensen 3,5 millioner. Banken må også mene at du tåler en renteøkning.'),
    ('Hva er terminbeløpet på 3 millioner i boliglån?', f'Med 5,4 % rente og 30 års annuitetslån er det {g(annu(3e6, 5.4, 30))} i måneden, og med 25 år {g(annu(3e6, 5.4, 25))}. Gebyrer kommer i tillegg.'),
    ('Hva er styringsrenten nå?', 'Norges Bank holdt styringsrenten på 4,5 % 4. november 2026. Neste rentemøte har beslutning 17. desember 2026.'),
    ('Hvilken boligprisvekst bør jeg skrive inn?', 'Ingen vet sikkert. Standardverdien er 3 % i året, litt under KPI-veksten på 3,6 % i oktober 2026. Prøv også 1 % og 5 % for å se hvor mye svaret endrer seg.'),
    ('Er felleskostnader i borettslag med?', 'Bare hvis du skriver dem inn i feltet «Felleskostnader». Husk at de ofte inneholder renter og avdrag på fellesgjeld, og at de stiger over tid.'),
    ('Hvorfor blir tallene så store?', f'Alt vokser hvert år. En bolig til 4,2 millioner er verdt rundt {g(4.2e6 * 1.03 ** 10)} etter ti år med 3 % vekst. Siste linje i resultatet viser forskjellen i dagens kroner.'),
]

art += '<h2 id="faq" style="margin-top:22px">Ofte stilte spørsmål</h2>' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + f'''
<p class="note">Kilder (kontrollert {CHK}): <a href="https://www.norges-bank.no/aktuelt/nyheter/Pressemeldinger/2026/2026-11-05-rente/" rel="nofollow">Norges Bank – rentebeslutning 4. november 2026</a>; <a href="https://www.ssb.no/renter" rel="nofollow">SSB – renter i banker og kredittforetak (oktober 2026)</a>; <a href="https://www.ssb.no/priser-og-prisindekser/konsumpriser/statistikk/konsumprisindeksen/artikler/stromprisene-trakk-opp-prisveksten-i-oktober" rel="nofollow">SSB – KPI oktober 2026</a>; <a href="https://www.finanstilsynet.no/contentassets/04f3f8d87f9d4b0a80a491c5409d5976/risk-outlook-june-2026.pdf" rel="nofollow">Finanstilsynet – Risk Outlook juni 2026</a>; <a href="https://www.finanstilsynet.no/publikasjoner-og-analyser/etterlevelse-av-utlansforskriftene/2026/html/andre-kvartal-2026/" rel="nofollow">Finanstilsynet – etterlevelse av utlånsforskriften 2026</a>; <a href="https://cms12.regjeringen.no/contentassets/d3267a49615a4084b84701ba2614e539/utlansforskriften-konsolidert-versjon-med-endringer-fra-01.01.23.pdf" rel="nofollow">Finansdepartementet – utlånsforskriften (§ 6 gjeldsgrad)</a>; <a href="https://www.skatteetaten.no/en/person/taxes/get-the-taxes-right/bank-and-loans/loans-and-interest-on-loans/division/" rel="nofollow">Skatteetaten – fradrag for renter</a>; <a href="https://kartverket.no/en/about-kartverket/faq" rel="nofollow">Kartverket – dokumentavgift</a>; <a href="https://kartverket.no/en/property/borettslag/transfer-of-unit-in-a-housing-cooperative" rel="nofollow">Kartverket – overføring av borettslagsandel</a>; <a href="https://www.skatteetaten.no/en/rettskilder/type/uttalelser/bfu/salg-av-egen-bolig-nar-skattyter-har-brukt-to-boliger/" rel="nofollow">Skatteetaten – skatteloven § 9-3 (salg av egen bolig)</a>. Eksemplene er regnet ut med kalkulatorens formel. Generell informasjon, ikke økonomisk rådgivning.</p>'''

TITLE = 'Leie eller kjøpe bolig 2026 – kalkulator med rentefradrag og dokumentavgift'
DESC = 'Sammenlign leie og kjøp: egenkapitalkrav 10 %, rentefradrag 22 %, dokumentavgift 2,5 %, nedbetalingstid og husleieøkning. Med eksempler og terminbeløp.'
SUM = f'<b>Kort svar:</b> En selveier til 4,2 millioner med 15 % egenkapital, 5,4 % rente over 30 år og 19 000 kr i husleie gir kjøp rundt <b>{g(D["Standardtallene (10 år)"])}</b> i fordel etter ti år (med 22 % rentefradrag og 2,5 % dokumentavgift). Er husleien lav i forhold til prisen og prisveksten svak, kommer leie best ut.'

if __name__ == '__main__':
    print({k: round(v) for k, v in D.items()}, round(pay0), round(net0))
    sp = '/home/claude/honglifecalc/build/summaries.json'
    sm = json.load(open(sp, encoding='utf-8')); sm[P] = SUM
    json.dump(sm, open(sp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    out = build(P, TITLE, DESC, art, FAQ, form=form, calc=calc)
    s = open(out, encoding='utf-8').read()
    s = s.replace('<p>Fyll inn boligprisen, egenkapital, boliglånsrente, husleie for en tilsvarende bolig og hvor lenge du blir boende.</p>',
                  '<p>Fyll inn boligpris og boligtype, egenkapital, rente og nedbetalingstid, husleie for en tilsvarende bolig og hvor lenge du blir boende.</p>')
    open(out, 'w', encoding='utf-8').write(s)
    add_top(out, [('Laget av', 'Hong Life Kalkulatorer'), ('Kontrollert', CHK), ('Kilder', 'Norges Bank, SSB, Finanstilsynet, Skatteetaten, Kartverket')],
            [('form', 'Kalkulator'), ('kort', 'Kort svar'), ('slik', 'Slik regner kalkulatoren'), ('eksempler', 'Eksempler'),
             ('maned', 'Kostnad per måned'), ('regler', 'Norske regler'), ('utenfor', 'Det som ikke er med'),
             ('valg', 'Når leie, når kjøpe'), ('faq', 'Ofte stilte spørsmål')], 'På denne siden', ('#examples', 'no'))
    print(out)
