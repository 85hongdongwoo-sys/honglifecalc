"""/se/barnbidrag-kalkylator.html (2026-12-19) — svenska, belopp 1 234 kr.

Ursprunglig formel: barnbidrag = n × 1 250 kr; flerbarnstillägg fl(n) = 0 (n<2), 150 (2), 730 (3), 1 740 + (n−4) × 1 250
(n≥4); per år = 12 × månad; delat = hälften. Stämmer med Försäkringskassans tabell för 2026 (1–6 barn, helt och delat).
Kalkylatorn utökad (id c och s behålls; standard 2 barn → 2 650 kr/mån som tidigare, Playwright #out lika):
  - nytt #g "varav barn 16 år eller äldre med studiebidrag": de räknas med i flerbarnstillägget men deras 1 250 kr
    kommer från CSN (studiebidrag), inte som barnbidrag från FK; årsbelopp visas bara när g = 0 (sommaruppehåll).
  - utskrift: från FK / från CSN uppdelat, ökning för det sista barnet, per förälder vid delat bidrag.
Ingen annan sida delar formeln (grep "1740+(n-4)*1250" i /tmp/hl_orig: bara denna sida). /se/bidrag/ nämner
"1 250 kr per barn och månad" – korrekt.

Officiella källor kontrollerade 2026-12-19:
- Försäkringskassan, "Barnbidrag och flerbarnstillägg – så funkar det" (uppdaterad 12/8 2026): 1 250 kr/barn/mån,
  flerbarnstillägg 150/730/1 740/2 990/4 240 kr (2–6 barn), totaler 2 650/4 480/6 740/9 240/11 740; delat 625, 75/1 325,
  365/2 240, 870/3 370, 1 495/4 620, 2 120/5 870; utbetalning senast den 20:e; första utbetalning månaden efter
  födseln; vårdnadshavare, barnet bor i Sverige/EU/EES/Schweiz/UK, försäkrad i Sverige; flerbarnstillägg minst 2 barn,
  räknar barn med barnbidrag eller studiebidrag; sammanläggning gifta eller gemensamt barn.
- Försäkringskassan, "När barnet fyller 16 år – studiebidrag eller förlängt barnbidrag": födda jan–mar förlängt t.o.m.
  juni; apr–jun sista i juni; jul–sep sista i september; okt–dec sista i december; studiebidrag från CSN samma belopp;
  förlängt barnbidrag i grundskola/anpassad skola; flerbarnstillägg för studerande t.o.m. juni det år gymnasiet slutar,
  längst juni det år barnet fyller 20; sommaruppehåll juli–augusti, juli–september betalas i mitten av oktober.
- Försäkringskassan, "Utbetalningsdatum och handläggningstider": senast den 20:e; lördag/söndag → fredagen.
  (20 dec 2026 är en söndag → fredag 18 dec, uträknat med regeln.)
- Försäkringskassan nyhet 2026-05-21 "Beslut om förändringar i rätten till vissa ersättningar": kvalificering från
  1/1 2027 för den som flyttar till Sverige efter årsskiftet (5 år bosatt inom 15 år, ca 40 000 kr/mån i 6 mån i följd,
  eller ca 21 000 kr/mån i 12 av 24 mån); barnbidrag och flerbarnstillägg ingår; redan bosatta före 1/1 2027 omfattas inte.
- Regeringen, Prop. 2026/27:1 utgiftsområde 12: ingen höjning av barnbidrag/flerbarnstillägg för 2027; anslaget minskar
  pga kvalificeringsreglerna (26,3 mnkr 2027).
- Riksdagen, svar på skriftlig fråga 2025/26:653 (1/4 2026): ingen aviserad höjning av barnbidraget.
Kunde inte öppnas i dag: forsakringskassan.se "Aktuella belopp" (behörighet ej beviljad) – samma belopp fanns på FK:s
"så funkar det"-sida.
Utelämnat (ej verifierat i dag): exakt utbetalningsdag per månad 2027, CSN:s utbetalningsmånader för studiebidrag,
året barnbidraget senast höjdes, när flerbarnstillägget infördes, bidragstak, barnbidrag i Norge.
"""
import sys
sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/se/barnbidrag-kalkylator.html'
CHK = '19 december 2026'
BB = 1250


def fl(n):
    if n < 2:
        return 0
    if n == 2:
        return 150
    if n == 3:
        return 730
    return 1740 + (n - 4) * 1250


def tot(n):
    return n * BB + fl(n)


def kr(x):
    x = round(x)
    return f'{x:,}'.replace(',', '\u00a0') + '\u00a0kr'


def kr2(x):
    if abs(x - round(x)) < 1e-9:
        return kr(x)
    return f'{x:,.2f}'.replace(',', '\u00a0').replace('.', ',') + '\u00a0kr'


SUMMARY = ('Barnbidraget är <b>1 250 kr</b> per barn och månad 2026, och inget nytt belopp är beslutat för 2027. '
           'Har du två eller fler barn kommer flerbarnstillägg ovanpå: 150 kr för två barn, 730 kr för tre och 1 740 kr för fyra. '
           'Två barn ger 2 650 kr i månaden, tre barn 4 480 kr.')

T_N = table(['Antal barn', 'Barnbidrag', 'Flerbarnstillägg', 'Totalt per månad', 'Totalt per år', 'Per förälder vid delning'],
            [[str(n), kr(n * BB), kr(fl(n)), kr(tot(n)), kr(12 * tot(n)), kr2(tot(n) / 2)] for n in range(1, 11)])

T_STEG = table(['Barn nummer', 'Flerbarnstillägg totalt', 'Ökning av tillägget', 'Barnet ger alltså i månaden'],
               [[str(n), kr(fl(n)), kr(fl(n) - fl(n - 1)), kr(BB + fl(n) - fl(n - 1))] for n in range(1, 8)])

T16 = table(['Barnet fyller 16 år i', 'Sista barnbidraget från Försäkringskassan', 'Sedan'],
            [['januari–mars', 'juni (förlängt automatiskt)', 'studiebidrag från CSN om barnet går på gymnasiet'],
             ['april–juni', 'juni', 'studiebidrag från CSN'],
             ['juli–september', 'september', 'studiebidrag från CSN'],
             ['oktober–december', 'december', 'studiebidrag från CSN']])

# exempel
E2 = tot(2)
E3 = tot(3)
E5 = tot(5)
E10 = tot(10)
# tre barn varav ett på gymnasiet
G_FK = 2 * BB + fl(3)
G_CSN = BB

form = ('<form class="card" id="form" onsubmit="return false"><h2>Din familj</h2>'
        '<label class="f"><span>Antal barn som ger barnbidrag eller studiebidrag</span><input id="c" inputmode="numeric" value="2"><small>Räkna alla barn under 16 år och barn över 16 som går i skolan och får studiebidrag eller förlängt barnbidrag.</small></label>'
        '<label class="f"><span>Varav barn som har studiebidrag från CSN</span><input id="g" inputmode="numeric" value="0"><small>Barn 16 år eller äldre på gymnasiet. De räknas med i flerbarnstillägget, men pengarna för själva barnet kommer från CSN.</small></label>'
        '<label class="f"><span>Hur delas bidraget?</span><select id="s"><option value="1" selected>En förälder får hela beloppet</option><option value="2">Delas lika mellan två föräldrar</option></select></label>'
        '</form>')

calc = r'''function calc(){const n=Math.max(0,Math.min(30,Math.round(num('c')))),g=Math.max(0,Math.min(n,Math.round(num('g')))),sp=+$('s').value;
 const F=k=>k<2?0:k===2?150:k===3?730:1740+(k-4)*1250;const bb=(n-g)*1250,sb=g*1250,f=F(n),fk=bb+f,t=fk+sb,last=n>0?1250+F(n)-F(n-1):0;
 const rows=[['Barnbidrag från Försäkringskassan',mf(bb)],['Flerbarnstillägg',mf(f)]];
 if(g>0)rows.push(['Studiebidrag från CSN ('+g+' barn)',mf(sb)]);
 rows.push(['Det sista barnet ökar summan med',mf(last)]);
 if(g===0)rows.push(['Per år (12 månader)',mf(t*12),'t']);
 if(sp===2)rows.push(['Per förälder och månad från FK',mf(fk/2,fk%2?2:0)]);
 return big('Per månad',mf(t),n+(n===1?' barn':' barn')+(g>0?', varav '+g+' med studiebidrag':''))+kv(rows)+(g>0?'<p class="note">Studiebidraget från CSN och flerbarnstillägget för barn som studerar betalas inte ut i juli och augusti. Därför visas inget årsbelopp.</p>':'')+'<p class="note">Belopp 2026 enligt Försäkringskassan. Pengarna kommer senast den 20:e varje månad.</p>'}'''

ART = f'''<h2 id="belopp">Hur mycket är barnbidraget 2026?</h2>
<p>Barnbidraget är <b>1 250 kr</b> i månaden för varje barn. Det är samma för alla barn, oavsett ålder och oavsett hur mycket föräldrarna tjänar. Du behöver inte söka. Föräldrar som bor i Sverige får det automatiskt varje månad.</p>
<p>Har du två barn eller fler får du också flerbarnstillägg. Det är en extra summa som också kommer från Försäkringskassan, på samma utbetalning. Två barn ger 2 × 1 250 kr plus 150 kr i tillägg, alltså {kr(E2)} i månaden. Tre barn ger 3 750 kr plus 730 kr, totalt {kr(E3)}.</p>
<p>Tabellen visar vad en familj får för 1 till 10 barn när en förälder tar emot hela beloppet. Sista kolumnen är vad var och en får om bidraget delas lika, vilket är huvudregeln när barnet har två vårdnadshavare.</p>
<div id="ex-table">{T_N}</div>
<p class="note">Räknat med kalkylatorn ovan. Beloppen för 1–6 barn är desamma som i Försäkringskassans egen tabell; för 7–10 barn gäller samma regel, 1 250 kr extra tillägg per barn från det femte.</p>

<h2 id="flerbarn">Så räknas flerbarnstillägget</h2>
<p>Flerbarnstillägget växer snabbare ju fler barn du har. Det är inte ett fast belopp per barn. Det enklaste sättet att förstå det är att titta på vad varje nytt barn lägger till.</p>
{T_STEG}
<p>Det första barnet ger bara barnbidraget. Det andra ger 1 250 kr plus 150 kr. Det tredje ger 1 250 kr plus 580 kr, eftersom tillägget går från 150 till 730 kr. Det fjärde lägger till 1 010 kr i tillägg. Från det femte barnet blir det enkelt: varje nytt barn ger 1 250 kr i barnbidrag och 1 250 kr i flerbarnstillägg, alltså 2 500 kr i månaden.</p>
<p>Formeln för fem barn eller fler ser ut så här: flerbarnstillägg = 1 740 kr + (antal barn − 4) × 1 250 kr. Med sex barn blir det 1 740 + 2 × 1 250 = 4 240 kr. Lägg till barnbidraget, 6 × 1 250 = 7 500 kr, så blir summan {kr(tot(6))}.</p>
<h3>Vilka barn räknas med?</h3>
<p>Alla barn som du får barnbidrag, förlängt barnbidrag eller studiebidrag för räknas. Det betyder att en tonåring på gymnasiet fortfarande höjer flerbarnstillägget för syskonen, fast hans eller hennes egna 1 250 kr nu kommer från CSN. Förlängt barnbidrag är barnbidrag som fortsätter efter 16 år för ett barn som fortfarande går i grundskolan eller anpassad skola.</p>
<p>Bor ni ihop kan ni lägga ihop era barn till ett gemensamt flerbarnstillägg om ni är gifta eller har ett gemensamt barn. Två sambor med ett barn var från tidigare förhållanden, och inget gemensamt barn, får alltså inte tillägget för två barn. Får ni ett barn tillsammans ändras det. Har du tidigare varit gift med eller haft barn med den du nu bor med, kan barn från andra förhållanden också räknas, men då måste du ansöka.</p>

<h2 id="exempel">Fyra exempel på familjer</h2>
<h3>Två barn, pappa och mamma delar</h3>
<p>Elin och Johan har två barn, 3 och 7 år. Bidraget är delat. Totalt är det {kr(E2)} i månaden, och var och en får hälften: 1 325 kr, varav 625 kr barnbidrag per barn och 75 kr flerbarnstillägg. Per år blir det {kr(12 * E2)} för familjen.</p>
<h3>Tre barn, en tonåring på gymnasiet</h3>
<p>Sara har tre barn: 17, 12 och 9 år. Den äldsta går på gymnasiet. Försäkringskassan betalar barnbidrag för de två yngre, 2 500 kr, och flerbarnstillägg för tre barn, 730 kr. Det blir {kr(G_FK)} från Försäkringskassan. Från CSN kommer {kr(G_CSN)} i studiebidrag. Sammanlagt {kr(G_FK + G_CSN)}, alltså samma som vilken trebarnsfamilj som helst. Skillnaden märks i juli och augusti. Då betalar CSN inget studiebidrag (det betalas september–juni), och flerbarnstillägget för det studerande barnet har sommaruppehåll.</p>
<h3>Fem barn</h3>
<p>Fem barn ger 6 250 kr i barnbidrag och 2 990 kr i flerbarnstillägg, totalt {kr(E5)} i månaden och {kr(12 * E5)} per år. Det femte barnet ensamt lade till 2 500 kr i månaden.</p>
<h3>Tio barn</h3>
<p>Med tio barn blir det 12 500 kr i barnbidrag plus 1 740 + 6 × 1 250 = 9 240 kr i flerbarnstillägg. Det blir {kr(E10)} i månaden och {kr(12 * E10)} på ett år.</p>

<h2 id="utbetalning">När kommer barnbidraget?</h2>
<p>Pengarna kommer senast den 20:e varje månad. Om den 20:e är en lördag eller söndag kommer de på fredagen innan. I december 2026 är den 20:e en söndag, så barnbidraget för december kommer fredag den 18 december. I januari 2027 är den 20:e en onsdag.</p>
<p>För ett nyfött barn kommer den första utbetalningen månaden efter födseln. Ett barn som föds i maj ger alltså barnbidrag första gången i juni. Vid adoption räknas månaden efter att barnet kom till dig. Du behöver inte ansöka. Den som flyttar till Sverige med barn måste däremot anmäla flytten till Försäkringskassan först.</p>

<h2 id="16ar">Hur länge får man barnbidrag?</h2>
<p>Barnbidraget betalas till dess barnet fyller 16 år. Exakt när det tar slut beror på vilket kvartal barnet fyller år. Ett kvartal är tre månader i rad, till exempel juli, augusti och september.</p>
{T16}
<p>Studiebidraget från CSN är också 1 250 kr i månaden och ersätter barnbidraget automatiskt när barnet läser på gymnasiet. Går barnet kvar i grundskolan efter 16 år blir det i stället förlängt barnbidrag från Försäkringskassan; det är skolan som rapporterar.</p>
<p>Flerbarnstillägget kan fortsätta efter 16 år om barnet bor hemma, studerar på heltid, är ogift och du får studiebidrag eller förlängt barnbidrag för det. Sista utbetalningen kommer i juni det år barnet slutar gymnasiet, och som längst i juni det år barnet fyller 20. När ett syskon försvinner ur räkningen sjunker tillägget till nivån för ett barn färre. En familj som går från tre till två barn tappar alltså 580 kr i tillägg, plus de 1 250 kr som barnet självt gav.</p>

<h2 id="delat">Delat barnbidrag och växelvis boende</h2>
<p>När barnet har två vårdnadshavare delas barnbidraget lika, 625 kr var. Det går att ändra vem som får pengarna; Försäkringskassan har en särskild anmälan för det. Flerbarnstillägget delas i proportion till hur många bidrag var och en får. En hel barnbidragsandel räknas som två halvor.</p>
<p>Växelvis boende betyder att barnet bor ungefär lika mycket hos båda föräldrarna, till exempel varannan vecka. Då delas flerbarnstillägget efter andelar. Säg att du har ett eget barn med helt barnbidrag och ett barn med delat bidrag. Du har då tre halvor av fyra möjliga, och får tre fjärdedelar av tillägget för två barn: 0,75 × 150 kr, alltså runt 112–113 kr beroende på avrundning. Den andra föräldern räknar på sitt eget hushåll. Sådana fall blir snabbt krångliga, och det är Försäkringskassans beslut som gäller. Kalkylatorn visar de två enkla fallen: en förälder får allt, eller allt delas lika.</p>

<h2 id="2027">Barnbidrag 2027 – blir det en höjning?</h2>
<p>Nej, inte enligt något som är beslutat i dag. I budgetpropositionen för 2027 finns ingen höjning av barnbidraget eller flerbarnstillägget. Räkna därför med 1 250 kr per barn och samma tillägg även 2027, tills riksdagen beslutar något annat.</p>
<p>Det som ändras den 1 januari 2027 gäller den som flyttar till Sverige efter årsskiftet. Då krävs en så kallad kvalificering för vissa förmåner, bland dem barnbidrag och flerbarnstillägg. Man ska till exempel ha bott i Sverige i fem år under en femtonårsperiod, eller ha haft en lön på ungefär 40 000 kr i månaden i minst sex månader i följd, eller ungefär 21 000 kr i månaden i 12 av de senaste 24 månaderna. Bor du redan i Sverige före den 1 januari 2027 påverkas du inte.</p>
<p>Vem kan få barnbidrag över huvud taget? Du ska vara vårdnadshavare, du och barnet ska vara försäkrade i Sverige, och barnet ska bo i Sverige, ett annat EU- eller EES-land, Schweiz eller Storbritannien.</p>

<h2 id="tips">Vanliga missar</h2>
<p>Många tror att flerbarnstillägget är 150 kr per barn. Det är det inte. 150 kr är hela tillägget för två barn tillsammans. Med tre barn är det 730 kr totalt, inte 3 × 150.</p>
<p>En annan miss är att räkna barnbidrag för en sextonåring på gymnasiet som om det kom från Försäkringskassan. Beloppet är detsamma, men det kommer från CSN och kan komma på andra dagar. Lägg in barnet i fältet för studiebidrag i kalkylatorn, så ser du hur pengarna fördelas.</p>
<p>Och glöm inte sommaren. Familjer med en gymnasieelev ser ofta att summan sjunker i juli och augusti. Det beror på att CSN betalar studiebidraget bara september–juni och att flerbarnstillägget för studerande barn har sommaruppehåll. Pengarna för juli–september kommer i mitten av oktober.</p>
'''

FAQ = [
    ('Hur mycket är barnbidraget 2026?',
     '1 250 kr per barn och månad. Med två eller fler barn kommer flerbarnstillägg ovanpå.'),
    ('Hur mycket barnbidrag får man för 2 barn?',
     f'{kr(E2)} i månaden: 2 500 kr i barnbidrag och 150 kr i flerbarnstillägg. Delat mellan två föräldrar blir det 1 325 kr var.'),
    ('Hur mycket barnbidrag får man för 3 barn?',
     f'{kr(E3)} i månaden: 3 750 kr i barnbidrag och 730 kr i flerbarnstillägg.'),
    ('Hur mycket barnbidrag får man för 4 barn?',
     f'{kr(tot(4))} i månaden: 5 000 kr i barnbidrag och 1 740 kr i flerbarnstillägg.'),
    ('Hur mycket flerbarnstillägg får man för 5 eller 6 barn?',
     '2 990 kr för fem barn och 4 240 kr för sex barn. Från det femte barnet ökar tillägget med 1 250 kr per barn.'),
    ('Hur mycket barnbidrag får man för 10 barn?',
     f'{kr(E10)} i månaden: 12 500 kr i barnbidrag och 9 240 kr i flerbarnstillägg.'),
    ('Höjs barnbidraget 2027?',
     'Ingen höjning är beslutad. Budgetpropositionen för 2027 innehåller ingen höjning, så beloppet är fortfarande 1 250 kr per barn.'),
    ('När kommer barnbidraget i december 2026?',
     'Fredag den 18 december. Pengarna kommer senast den 20:e, och när den 20:e är en lördag eller söndag kommer de på fredagen innan.'),
    ('Hur länge får man barnbidrag?',
     'Till dess barnet fyller 16. Sista utbetalningen kommer i juni, september eller december beroende på när barnet fyller år. Sedan tar studiebidraget från CSN över om barnet går på gymnasiet.'),
    ('Hur länge får man flerbarnstillägg?',
     'Så länge du har minst två barn som ger barnbidrag eller studiebidrag. För ett studerande barn som längst till juni det år barnet fyller 20.'),
    ('När kommer barnbidraget för ett nyfött barn?',
     'Månaden efter födseln. Du behöver inte ansöka.'),
]

SRC = (f'<p class="note">Officiella källor (kontrollerade {CHK}): '
       '<a href="https://www.forsakringskassan.se/privatperson/familjochbarn/barnbidragochflerbarnstillagg/barnbidragochflerbarnstillaggsafunkardet.4.1fcfee6919dc726059285d.html" rel="nofollow">Försäkringskassan – Barnbidrag och flerbarnstillägg</a>; '
       '<a href="https://www.forsakringskassan.se/privatperson/familj-och-barn/barnbidrag-och-flerbarnstillagg/nar-barnet-fyller-16-ar-studiebidrag-eller-forlangt-barnbidrag" rel="nofollow">Försäkringskassan – När barnet fyller 16 år</a>; '
       '<a href="https://www.forsakringskassan.se/privatperson/utbetalningsdatum-och-handlaggningstider" rel="nofollow">Försäkringskassan – Utbetalningsdatum</a>; '
       '<a href="https://www.forsakringskassan.se/nyhetsarkiv/nyheter-press/2026-05-21-beslut-om-forandringar-i-ratten-till-vissa-ersattningar" rel="nofollow">Försäkringskassan – Kvalificering från 2027</a>; '
       '<a href="https://www.regeringen.se/contentassets/8fc046c8c0af47b487c3263425c3780a/utgiftsomrade-12-ekonomisk-trygghet-for-familjer-och-barn.pdf" rel="nofollow">Regeringen – Budgetpropositionen för 2027, utgiftsområde 12</a>; '
       '<a href="https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svar-pa-skriftlig-fraga/hojning-av-barnbidraget-och-bostadsbidraget_hd12653/" rel="nofollow">Riksdagen – Svar om höjning av barnbidraget</a>. '
       'Exemplen är räknade med kalkylatorn. Vägledande; Försäkringskassans beslut gäller.</p>')

ART += '<h2 id="faq" style="margin-top:22px">Vanliga frågor</h2>' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + SRC

TITLE = 'Barnbidrag 2026 och 2027: 1 250 kr per barn + flerbarnstillägg'
DESC = 'Räkna ut barnbidrag och flerbarnstillägg: 1 250 kr per barn och månad. 2 barn 2 650 kr, 3 barn 4 480 kr, 4 barn 6 740 kr. Tabell för 1–10 barn.'

if __name__ == '__main__':
    out = build(P, TITLE, DESC, ART, FAQ, form=form, calc=calc)
    add_top(out, [('Av', 'Hong Life kalkylatorredaktion'), ('Kontrollerad', CHK), ('Källor', 'Försäkringskassan, regeringen, riksdagen')],
            [('form', 'Kalkylator'), ('belopp', 'Belopp 2026, 1–10 barn'), ('flerbarn', 'Så räknas flerbarnstillägget'),
             ('exempel', 'Fyra familjer'), ('utbetalning', 'Utbetalningsdag'), ('16ar', 'Hur länge'),
             ('delat', 'Delat bidrag'), ('2027', 'Barnbidrag 2027'), ('tips', 'Vanliga missar'), ('faq', 'Vanliga frågor')],
            'På den här sidan', views=('#ex-table', 'sv'))
    print(out)
    for n in range(1, 11):
        print(n, fl(n), tot(n))
