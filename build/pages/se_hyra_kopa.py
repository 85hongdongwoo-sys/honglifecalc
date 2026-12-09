"""Sverige: hyra eller köpa (2026-12-09). Sidans egen jämförelse (hyresgästens investeringar mot köparens eget kapital, månatlig
ränta på ränta) men anpassad till svenska regler:
- i stället för ett 25-årigt annuitetslån amorterar köparen enligt amorteringskravet (2 %/år av lånet över 70 % belåning,
  1 % över 50 %, annars 0), plus valfri extra amortering ('am');
- ränteavdrag: 30 % av räntan upp till 100 000 kr per låntagare och år, 21 % på resten ('lt' = antal låntagare);
- engångskostnader vid köp av villa: lagfart 1,5 % + 825 kr, pantbrev 2 % av beloppet (avrundat nedåt till tusental) + 375 kr;
  hyresgästen investerar dem i stället. Bostadsrätt: ingen lagfart eller pantbrev, men månadsavgift ('avg');
- separat hyresökning ('rg'); standardvärden: kontantinsats 15 %, ränta 2,9 % (SCB okt 2026: 2,86 % nya bolån), ägandekostnad 1 %.
Kontroll 9 december 2026: Riksbanken (styrränta 2 % från 11.11.2026, beslut 3/4.11.2026), SCB Snabb-KPI november 2026 (KPIF 1,9 %),
SCB Finansmarknadsstatistik (okt 2026, publ. 26.11.2026), FiU36 2025/26 (bolånetak 90 %, skärpt amorteringskrav slopat,
1 april 2026), FI beslutspromemoria FS 2601 (FI:s föreskrifter upphör 31.3.2026), Skatteverket Belopp och procent 2026
(fastighetsavgift 0,75 % max 10 425 kr, skattereduktion 30 %/21 %), Lantmäteriet (stämpelskatt och avgifter).
Utelatt: skatt på hyresgästens sparande (ISK-schablon), mäklararvode, skatt på vinst vid försäljning (ej kontrollerat i dag)."""
import sys, json; sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
P = '/se/hyra-eller-kopa-kalkylator.html'
CHK = '9 december 2026'


def rvb(pr, dp, mr, rent, yrs, app, own, inv, rg, typ='v', avg=0, lt=2, am=0):
    L = pr * (1 - dp / 100); i = mr / 1200
    lag = pr * 0.015 + 825 if typ != 'b' else 0
    pb = (0.02 * (int(L // 1000) * 1000) + 375) if (typ == 'v' and L > 0) else 0
    bal = L; port = pr * dp / 100 + lag + pb; home = pr; ri = (1 + inv / 100) ** (1 / 12) - 1; ag = (1 + app / 100) ** (1 / 12)
    cap = 100000 * lt / 12; first = None
    for k in range(round(yrs * 12)):
        it = bal * i; ltv = bal / pr if pr else 0
        req = 0.02 if ltv > 0.7 else (0.01 if ltv > 0.5 else 0)
        a = min(bal, L * max(req, am / 100) / 12)
        ded = 0.30 * min(it, cap) + 0.21 * max(0, it - cap)
        c = it - ded + a + home * own / 1200 + avg
        if first is None: first = (it, a, ded, c)
        bal -= a
        port = port * (1 + ri) + (c - rent); home *= ag
        if k % 12 == 11:
            rent *= 1 + rg / 100; avg *= 1 + rg / 100
    return home - bal, port, lag, pb, first, bal


def g(x): return f'{x:,.0f}'.replace(',', ' ') + ' kr'


B = dict(pr=4e6, dp=15, mr=2.9, rent=18000, yrs=10, app=3, own=1, inv=6, rg=3)


def run(**k):
    a = dict(B); a.update(k); return rvb(**a)


form = '''<form class="card" id="form" onsubmit="return false"><h2>Dina siffror</h2><label class="f"><span>Bostadens pris (kr)</span><input id="pr" inputmode="decimal" value="4 000 000"></label><label class="f"><span>Bostadstyp</span><select id="typ"><option value="v" selected>Villa/radhus – lagfart + nya pantbrev för hela lånet</option><option value="p">Villa/radhus – befintliga pantbrev räcker</option><option value="b">Bostadsrätt (ingen lagfart eller pantbrev)</option></select></label><label class="f"><span>Kontantinsats (%)</span><input id="dp" inputmode="decimal" value="15"></label><label class="f"><span>Bolåneränta (%)</span><input id="mr" inputmode="decimal" value="2,9"></label><label class="f"><span>Antal låntagare (för ränteavdraget)</span><select id="lt"><option value="1">1</option><option value="2" selected>2</option></select></label><label class="f"><span>Extra amortering utöver kravet (% av lånet per år)</span><input id="am" inputmode="decimal" value="0"></label><label class="f"><span>Månadshyra för en liknande bostad (kr)</span><input id="rent" inputmode="decimal" value="18 000"></label><label class="f"><span>Månadsavgift till föreningen (kr, bostadsrätt)</span><input id="avg" inputmode="decimal" value="0"></label><label class="f"><span>Antal år du bor kvar</span><input id="yrs" inputmode="decimal" value="10"></label><label class="f"><span>Prisökning på bostaden (%/år)</span><input id="app" inputmode="decimal" value="3"></label><label class="f"><span>Hyreshöjning (%/år)</span><input id="rg" inputmode="decimal" value="3"></label><label class="f"><span>Övriga ägandekostnader (fastighetsavgift, försäkring, underhåll, %/år)</span><input id="own" inputmode="decimal" value="1"></label><label class="f"><span>Avkastning på sparande om du hyr (%/år)</span><input id="inv" inputmode="decimal" value="6"></label></form>'''

calc = '''function calc(){const pr=Math.max(0,num('pr')),dp=Math.min(100,Math.max(0,num('dp'))),L=pr*(1-dp/100),i=num('mr')/1200,Y=Math.max(0,num('yrs')),M=Math.round(Y*12),t=$('typ').value,lt=+$('lt').value||1,am=Math.max(0,num('am'))/100,cap=100000*lt/12;
 const lag=t!=='b'&&pr>0?pr*.015+825:0,pb=t==='v'&&L>0?.02*Math.floor(L/1000)*1000+375:0;
 let bal=L,port=pr*dp/100+lag+pb,rent=Math.max(0,num('rent')),avg=Math.max(0,num('avg')),home=pr,c0=0,a0=0,d0=0;const ri=Math.pow(1+num('inv')/100,1/12)-1,ag=Math.pow(1+num('app')/100,1/12),rg=num('rg')/100,r0=rent;
 for(let k=0;k<M;k++){const it=bal*i,lv=pr?bal/pr:0,rq=lv>.7?.02:(lv>.5?.01:0),a=Math.min(bal,L*Math.max(rq,am)/12),d=.3*Math.min(it,cap)+.21*Math.max(0,it-cap),c=it-d+a+home*num('own')/1200+avg;if(k===0){c0=c;a0=a;d0=d}bal-=a;port=port*(1+ri)+(c-rent);home*=ag;if(k%12===11){rent*=1+rg;avg*=1+rg}}
 const buy=home-bal,w=buy>=port,inf=Math.pow(1+num('app')/100,Y);
 return big(w?'Köpa lönar sig med':'Hyra lönar sig med',mf(Math.abs(buy-port)),'efter '+nn(Y)+' år')+kv([['Eget kapital i bostaden (värde − lån)',mf(buy),w?'pos':''],['Hyresgästens sparande',mf(port),w?'':'pos'],['Lån vid köpet',mf(L)],['Amortering första månaden',mf(a0)],['Ränta efter ränteavdrag, första månaden',mf(L*i-d0)],['Boendekostnad som ägare, första månaden',mf(c0)],['Hyra första månaden',mf(r0)],['Lagfart + pantbrev vid köpet',mf(lag+pb)],['Skillnad i dagens pengar (delat med prisökningen)',mf(Math.abs(buy-port)/inf),'t']])+'<p class="note">Amortering enligt amorteringskravet (2 % över 70 % belåning, 1 % över 50 %) räknat på köpeskillingen. Mäklararvode, flytt och skatt på sparandet ingår inte.</p>'}'''

R = {}
cases = [('Standardvärdena (10 år)', {}), ('Bara 3 år', dict(yrs=3)), ('5 år', dict(yrs=5)), ('20 år', dict(yrs=20)),
         ('Ränta 4 %', dict(mr=4)), ('Hyra 12 000 kr', dict(rent=12000)), ('Prisökning 1 %', dict(app=1)),
         ('Hyra 10 000 kr och prisökning 1 %', dict(rent=10000, app=1)), ('Hyra 10 000 kr, priserna står still, 3 år', dict(rent=10000, app=0, yrs=3)),
         ('Bostadsrätt med 4 500 kr i avgift', dict(typ='b', avg=4500)), ('Bostadsrätt, avgift 4 500 kr, hyra 12 000 kr, prisökning 1 %', dict(typ='b', avg=4500, rent=12000, app=1)),
         ('Kontantinsats 30 %', dict(dp=30)), ('Avkastning 8 %', dict(inv=8))]
ex = []
for lab, k in cases:
    b, p, lag, pb, first, bal = run(**k); d = b - p; R[lab] = (b, p, d, first)
    ex.append([lab, g(first[3]), g(b), g(p), ('Köpa ' if d >= 0 else 'Hyra ') + g(abs(d))])
EXT = table(['Situation', 'Boendekostnad som ägare, månad 1', 'Eget kapital i bostaden', 'Hyresgästens sparande', 'Bäst'], ex)
D = {k: v[2] for k, v in R.items()}
it0, a0, d0, c0 = R['Standardvärdena (10 år)'][3]
_, _, lag0, pb0, _, bal10 = run()
real0 = D['Standardvärdena (10 år)'] / 1.03 ** 10
YRS70 = f'{(3.4e6 - 2.8e6) / 68000:.1f}'.replace('.', ',')

AM = []
for pr in (2.5e6, 4e6, 6e6):
    for dp in (10, 15, 40):
        L = pr * (1 - dp / 100); req = 0.02 if (1 - dp / 100) > 0.7 else (0.01 if (1 - dp / 100) > 0.5 else 0)
        AM.append([g(pr), f'{dp} %', g(L), f'{req * 100:.0f} %'.replace('.', ','), g(L * req / 12)])
AMT = table(['Pris', 'Kontantinsats', 'Lån', 'Amorteringskrav', 'Amortering per månad'], AM)

# fastighetsavgift column: taxeringsvärde assumed 75 % of price
KO = []
for pr in (2.5e6, 4e6, 6e6):
    L = pr * 0.85; lag = pr * 0.015 + 825; pb = 0.02 * (int(L // 1000) * 1000) + 375; tv = pr * 0.75
    KO.append([g(pr), g(pr * 0.10), g(lag), g(pb), g(min(tv * 0.0075, 10425))])
KOT = table(['Köpeskilling', 'Minsta kontantinsats (10 %)', 'Lagfart (1,5 % + 825 kr)', 'Nya pantbrev för 85 % lån (2 % + 375 kr)', 'Fastighetsavgift per år*'], KO)

art = f'''<h2 id="svar">Svaret med standardvärdena</h2>
<p>En villa för 4 miljoner med 15 % kontantinsats, 2,9 % ränta och amortering enligt kravet kostar i dag ungefär {g(c0)} i månaden efter ränteavdrag. Jämfört med att hyra en liknande bostad för 18 000 kr ligger köparen <b>{g(D['Standardvärdena (10 år)'])}</b> före efter tio år. Är hyran 10 000 kr och priserna bara stiger 1 % om året vinner i stället hyra, med {g(abs(D['Hyra 10 000 kr och prisökning 1 %']))}.</p>
<p>I Sverige avgörs frågan ofta mer av hyreskontraktet än av räntan. Ett förstahandskontrakt med bruksvärdeshyra är så billigt att det är svårt att slå. En dyr andrahandshyra gör nästan alltid köp till det bättre alternativet – om du har kontantinsatsen.</p>

<h2 id="hur">Så räknar kalkylatorn</h2>
<p>Två personer bor i likadana bostäder lika länge. Den ena köper, den andra hyr.</p>
<p>Köparen betalar kontantinsatsen, lagfart och – om lånet kräver det – nya pantbrev. Varje månad betalar köparen ränta, amorterar enligt amorteringskravet och står för drift, försäkring, underhåll och fastighetsavgift. Av räntan dras 30 % av på skatten (21 % på den del som går över 100 000 kr per person och år). Bor du i bostadsrätt lägger du till månadsavgiften i ett eget fält.</p>
<p>Hyresgästen behåller kontantinsatsen och engångskostnaderna och sparar dem i fonder. Kostar det mer att äga än att hyra, sparar hyresgästen mellanskillnaden varje månad. Kostar det mer att hyra, tas pengarna ur sparandet. Efter den tid du valt jämförs bostadens värde minus kvarvarande lån med hyresgästens sparande.</p>
<p>Amorteringen är en del av köparens månadskostnad men inte en förlust: den minskar lånet och syns i det egna kapitalet. Därför kan köpa vinna även när ägarens månadskostnad är högre än hyran.</p>

<h2 id="exempel">Exempel – en sak ändras i taget</h2>
<p>Alla rader utgår från standardvärdena och ändrar en sak. Beloppen är räknade med kalkylatorns egen formel.</p>
<div id="examples">{EXT}</div>
<p>Titta på de tre raderna med lägre hyra. Med 12 000 kr i hyra krymper köparens försprång till {g(D['Hyra 12 000 kr'])}. Med 10 000 kr och svag prisutveckling ligger hyresgästen före. Hyr du för 10 000 kr, priserna står still och du flyttar efter tre år, vinner hyra med {g(abs(D['Hyra 10 000 kr, priserna står still, 3 år']))} – och då har vi inte räknat med mäklararvode vid försäljningen.</p>
<p>Bostadsrätten är ett eget kapitel. Ingen lagfart och inga pantbrev gör köpet billigare i början, men en avgift på 4 500 kr i månaden äter mycket av vinsten. Med lägre hyra och 1 % prisökning går hyra före med {g(abs(D['Bostadsrätt, avgift 4 500 kr, hyra 12 000 kr, prisökning 1 %']))}. Kolla alltid föreningens årsredovisning – en förening med stora lån kan höja avgiften när räntan stiger.</p>
<p>Raden för 20 år visar en svaghet i jämförelsen: hyran växer år efter år medan räntan sjunker i takt med att lånet amorteras. Efter ett par decennier har hyresgästen tagit ut mer än sparandet räcker till, och kalkylatorn visar ett negativt sparande. I verkligheten skulle det betyda att hyresgästen fått betala mer ur lönen.</p>

<h3 id="dagens-pengar">Varför beloppen blir stora</h3>
<p>Allt räknas i framtida kronor. En bostad för 4 miljoner som ökar 3 % om året är värd ungefär {g(4e6 * 1.03 ** 10)} efter tio år. Köparens försprång på {g(D['Standardvärdena (10 år)'])} motsvarar ungefär <b>{g(real0)}</b> i dagens pengar. Sista raden i resultatet räknar om det åt dig.</p>

<h2 id="manad">Månadskostnaden för ett bolån</h2>
<p>Med 15 % kontantinsats lånar du 3 400 000 kr. Belåningsgraden är 85 %, alltså över 70 %, så du måste amortera 2 % om året: {g(a0)} i månaden. Räntan den första månaden är {g(it0)}, och ränteavdraget sänker skatten med {g(d0)}. Lägg till 1 % av bostadens värde om året för drift och underhåll ({g(4e6 * 0.01 / 12)} i månaden) så blir det {g(c0)}.</p>
<p>När lånet amorterats ner under 70 % av köpeskillingen halveras kravet till 1 %, och under 50 % försvinner det. Med 15 % kontantinsats och bara den obligatoriska amorteringen tar det ungefär {YRS70} år att komma ner till 70 % av köpeskillingen. Kalkylatorn räknar alltid belåningsgraden mot köpeskillingen, inte mot ett nytt värde.</p>
{AMT}
<p>Vill du amortera mer än kravet fyller du i extra amortering. Det sänker räntekostnaden men binder mer pengar i bostaden – vilket i kalkylatorn är ett nollsummespel så länge bolåneräntan efter avdrag är lägre än avkastningen på sparandet.</p>

<h2 id="regler">Regler och avgifter i Sverige 2026</h2>
<h3>Bolånetaket och amorteringskravet</h3>
<p>Sedan den 1 april 2026 står reglerna i lag i stället för i Finansinspektionens föreskrifter. Vid köp av en ny bostad får bolånet vara högst 90 % av marknadsvärdet, så kontantinsatsen måste vara minst 10 %. Det skärpta amorteringskravet, som gav en extra procent för den som lånade mer än 4,5 gånger bruttoinkomsten, togs bort samtidigt. Kvar är kravet på 2 % amortering över 70 % belåning och 1 % mellan 50 och 70 %.</p>
<h3>Lagfart, pantbrev och fastighetsavgift</h3>
<p>Lantmäteriet tar ut stämpelskatt på 1,5 % för privatpersoner när du köper en villa eller ett radhus, räknat på det högsta av köpeskillingen och förra årets taxeringsvärde, plus en expeditionsavgift på 825 kr. Nya pantbrev kostar 2 % av beloppet (avrundat nedåt till hela tusental) och 375 kr per pantbrev. Har huset redan pantbrev som täcker lånet slipper du den kostnaden – välj då «befintliga pantbrev räcker».</p>
{KOT}
<p class="note">* Den kommunala fastighetsavgiften för småhus är 0,75 % av taxeringsvärdet men högst 10 425 kr för 2026. I tabellen antas taxeringsvärdet vara 75 % av köpeskillingen; ditt verkliga taxeringsvärde står på Skatteverkets beslut om fastighetstaxering. För bostadsrätter betalar föreningen avgiften via månadsavgiften.</p>
<h3>Ränteavdraget</h3>
<p>Enligt Skatteverket ger ett underskott av kapital en skattereduktion på 30 % upp till 100 000 kr och 21 % på det som överstiger. Är ni två som står på lånet och delar räntan lika, kan ni tillsammans ha 200 000 kr i ränta om året med full reduktion. Ensam låntagare med 3,4 miljoner i lån och 2,9 % ränta betalar knappt 100 000 kr i ränta det första året, alltså nära gränsen.</p>
<h3>Styrräntan, bolåneräntan och inflationen</h3>
<p>Riksbanken höjde styrräntan med 0,25 procentenheter till <b>2 %</b> från den 11 november 2026. Enligt SCB var den genomsnittliga räntan på hushållens nya bolån 2,86 % i oktober 2026, och den rörliga räntan 2,73 %. Standardvärdet 2,9 % kommer därifrån. Har du ett erbjudande från banken, använd det.</p>
<p>SCB:s snabbskattning visar att inflationen enligt KPIF var 1,9 % i november 2026. Prisökning och hyreshöjning på 3 % om året är alltså ett antagande som ligger över dagens inflation – prova gärna 1 och 2 % också.</p>

<h2 id="utanfor">Det som inte ingår</h2>
<p>Mäklararvode när du säljer, besiktning, flyttkostnader och skatt på vinsten vid försäljning av bostaden ingår inte. Inte heller skatten på hyresgästens sparande. Den som sparar på ett investeringssparkonto betalar en schablonskatt varje år; vill du ta hänsyn till den kan du sänka avkastningen något.</p>
<p>För korta boendetider är det ofta just försäljningskostnaderna som avgör. Dra av dem från köparens försprång innan du bestämmer dig.</p>

<h2 id="val">Hyra eller köpa – vad passar dig?</h2>
<p>Hyra är oftast smartast om du har ett förstahandskontrakt med låg hyra, om du kan behöva flytta inom några år, eller om du saknar kontantinsats och ändå måste spara ihop den. Ett förstahandskontrakt i en storstad är dessutom svårt att få tillbaka när det väl är uppsagt; tänk två gånger innan du lämnar det.</p>
<p>Köpa passar bättre när du ska bo kvar länge, har en stabil inkomst som tål högre ränta, och när alternativet är en dyr andrahandshyra. Amorteringen fungerar som ett tvångssparande, vilket många behöver.</p>
<p>Ett enkelt test: höj räntan till 4,5 % och sätt prisökningen till 0 %. Ligger köpa fortfarande före, står ditt beslut på stadig grund.</p>
'''

FAQ = [
    ('Är det bättre att hyra eller köpa bostad 2026?', f'Det beror mest på hyran. En villa för 4 miljoner med 15 % kontantinsats och 2,9 % ränta ger köpa {g(D["Standardvärdena (10 år)"])} i försprång efter tio år mot en hyra på 18 000 kr. Mot en hyra på 10 000 kr och 1 % prisökning vinner hyra med {g(abs(D["Hyra 10 000 kr och prisökning 1 %"]))}.'),
    ('Hur stor kontantinsats behöver jag 2026?', 'Minst 10 % av marknadsvärdet. Sedan den 1 april 2026 får bolånet vara högst 90 % vid köp av ny bostad. För en bostad för 3 miljoner är det 300 000 kr, plus lagfart och eventuella pantbrev.'),
    ('Hur mycket måste jag amortera?', 'Minst 2 % av lånet per år om lånet är över 70 % av bostadens värde och 1 % om det är mellan 50 och 70 %. Det skärpta kravet kopplat till 4,5 gånger inkomsten togs bort den 1 april 2026.'),
    ('Vad kostar lagfarten?', '1,5 % av köpeskillingen (eller förra årets taxeringsvärde om det är högre) plus 825 kr. För ett hus för 4 miljoner blir det 60 825 kr. Bostadsrätter har ingen lagfart.'),
    ('Vad kostar nya pantbrev?', f'2 % av pantbrevsbeloppet, avrundat nedåt till hela tusental, plus 375 kr. För 3,4 miljoner blir det {g(0.02 * 3.4e6 + 375)}. Befintliga pantbrev följer med huset och kan användas igen.'),
    ('Hur mycket får jag tillbaka i ränteavdrag?', '30 % av räntekostnaden upp till 100 000 kr per person och år, och 21 % på det som överstiger. 80 000 kr i ränta ger 24 000 kr lägre skatt.'),
    ('Vad är styrräntan nu?', 'Riksbanken höjde styrräntan till 2 % från den 11 november 2026. Bankernas bolåneräntor följer styrräntan men inte exakt; snittet för nya bolån var 2,86 % i oktober 2026 enligt SCB.'),
    ('Hur hög är fastighetsavgiften 2026?', 'För småhus 0,75 % av taxeringsvärdet, men högst 10 425 kr per år. För bostadsrätter betalar föreningen, och kostnaden ingår i månadsavgiften.'),
    ('Ingår mäklararvode och skatt vid försäljning?', 'Nej. Dra av dem från köparens försprång själv. Vid korta boendetider kan de vända resultatet.'),
    ('Varför blir hyresgästens sparande negativt efter många år?', 'Hyran höjs varje år, medan ägarens räntekostnad sjunker när lånet amorteras. Till slut tar hyresgästen ut mer än sparandet räcker till. Det betyder att hyresgästen i praktiken fått betala mer ur egen ficka.'),
]

art += '<h2 id="faq" style="margin-top:22px">Vanliga frågor</h2>' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + f'''
<p class="note">Källor (kontrollerade {CHK}): <a href="https://www.riksbank.se/sv/press-och-publicerat/nyheter-och-pressmeddelanden/pressmeddelanden/2026/styrrantan-hojs-till-2-procent/" rel="nofollow">Riksbanken – Styrräntan höjs till 2 procent</a>; <a href="https://scb.se/fm5001" rel="nofollow">SCB – Finansmarknadsstatistik (oktober 2026)</a>; <a href="https://www.scb.se/hitta-statistik/statistik-efter-amne/priser-och-ekonomiska-tendenser/priser/konsumentprisindex-kpi/pong/statistiknyhet/snabb-kpi-november-2026/" rel="nofollow">SCB – Snabb-KPI november 2026</a>; <a href="https://www.riksdagen.se/sv/dokument-och-lagar/dokument/betankande/utveckling-av-makrotillsynsomradet_hd01fiu36/html/" rel="nofollow">Riksdagen – betänkande 2025/26:FiU36</a>; <a href="https://fi.se/globalassets/media/dokument/fffs-bilagor/2026/beslutspm-fs2601-03.pdf" rel="nofollow">Finansinspektionen – beslutspromemoria om upphävda föreskrifter</a>; <a href="https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.html" rel="nofollow">Skatteverket – Belopp och procent 2026</a>; <a href="https://lantmateriet.se/en/real-property/change-owner/stamp-duty-and-fees" rel="nofollow">Lantmäteriet – stämpelskatt och avgifter</a>. Exemplen är räknade med kalkylatorns formel. Allmän information, inte ekonomisk rådgivning.</p>'''

TITLE = 'Hyra eller köpa bostad 2026 – kalkylator med amorteringskrav och ränteavdrag'
DESC = 'Jämför hyra och köp med 2026 års regler: bolånetak 90 %, amortering 2 %/1 %, ränteavdrag 30 %, lagfart 1,5 % och pantbrev 2 %. Med räkneexempel.'
SUM = f'<b>Kort svar:</b> En villa för 4 miljoner med 15 % kontantinsats, 2,9 % ränta och 2 % amortering kostar runt {g(c0)} i månaden efter ränteavdrag. Mot en hyra på 18 000 kr ligger köpa cirka <b>{g(D["Standardvärdena (10 år)"])}</b> före efter tio år, men mot ett förstahandskontrakt på 10 000 kr och svag prisökning vinner hyra.'

if __name__ == '__main__':
    print({k: round(v) for k, v in D.items()}, [round(x) for x in (it0, a0, d0, c0, lag0, pb0, bal10)])
    sp = '/home/claude/honglifecalc/build/summaries.json'
    sm = json.load(open(sp, encoding='utf-8')); sm[P] = SUM
    json.dump(sm, open(sp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    out = build(P, TITLE, DESC, art, FAQ, form=form, calc=calc)
    s = open(out, encoding='utf-8').read()
    s = s.replace('<p>Ange bostadens pris, kontantinsats, bolåneränta, hyra för en liknande bostad och hur länge du bor kvar.</p>',
                  '<p>Ange pris och bostadstyp, kontantinsats och ränta, hyra för en liknande bostad och hur länge du bor kvar. Amorteringen följer amorteringskravet.</p>')
    open(out, 'w', encoding='utf-8').write(s)
    add_top(out, [('Av', 'Hong Life Kalkylatorer'), ('Kontrollerad', CHK), ('Källor', 'Riksbanken, SCB, Riksdagen, FI, Skatteverket, Lantmäteriet')],
            [('form', 'Kalkylator'), ('svar', 'Svaret'), ('hur', 'Så räknar kalkylatorn'), ('exempel', 'Exempel'), ('manad', 'Månadskostnad'),
             ('regler', 'Regler och avgifter 2026'), ('utanfor', 'Det som inte ingår'), ('val', 'Hyra eller köpa'), ('faq', 'Vanliga frågor')],
            'På den här sidan', ('#examples', 'sv'))
    print(out)
