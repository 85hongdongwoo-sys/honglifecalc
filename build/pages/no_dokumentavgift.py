"""/no/dokumentavgift-kalkulator.html (2026-12-19) — norsk bokmål, beløp 1 234 kr.

Opprinnelig formel: d = round(v × 0,025) (borettslag 0); tinglysingsgebyr fritt felt, standard 0.
Feil rettet (ids v, t, f beholdt):
  - Kartverket: avgiftsgrunnlaget rundes ned til nærmeste 1 000 kr, avgiften ned til nærmeste 10 kr, minst 250 kr
    (forskrift om dokumentavgift § 2-3). Gammel formel ga f.eks. 118 125 kr for 4 725 000 kr; riktig er 118 120 kr.
  - Ny #p "andel som overføres (%)": ved delvis overføring (samboer kjøper seg inn) er grunnlaget forholdsmessig.
  - Ny type "fri": fritak (ektefeller, arv til lovbestemte arvinger, samlivsbrudd med vilkår) → 0 kr avgift.
  - #f standard 1 090 kr = tinglysingsgebyr 2026 for skjøte (545) + ett pantedokument (545).
  Standard 4 000 000 / selveier → 100 000 kr avgift (som før); total 101 090 kr.
SAMME FEIL: /no/document-duty-calculator.html (engelsk) har samme calc (Math.round(v*r), ingen avrunding/minstebeløp,
gebyr 0) → bør få samme rettelse. Ingen andre sider bruker formelen.

Offisielle kilder sjekket 2026-12-19:
- Kartverket "Tinglysingsgebyr" (oppdatert 11.12.2026): 2026: 545 kr skjøte, pantedokument, festekontrakt m.m.;
  borettslagsandel: overføring 545, pantedokument 545; sletting 0; masseoverføring 5 450; anke 8 070; grunnboksutskrift 260.
  Statsbudsjettet 2027 foreslår høyere gebyr; nye satser ikke fastsatt ennå.
- Kartverket "Dokumentavgift ved overføring av fast eigedom": 2,5 % av salgsverdien (markedsverdi) ved tinglysing; gjeld
  som overtas og gave: full markedsverdi; halvparten overført → halv verdi; faktura samme dag, 14 dagers frist, ingen
  nedbetaling; grunnlag rundes ned til 1 000 kr, avgift ned til 10 kr, minst 250 kr.
- Kartverket "Fritak for dokumentavgift": ektefeller (vedtak § 2 e), gjenlevende ektefelle og skifte av felleseie
  (dokumentavgiftsloven § 8), samboere ved samlivsbrudd (§ 8 andre ledd: felles folkeregistrert adresse i minst to år
  eller felles barn; ikke fritidsbolig; ikke mens de bor sammen), arv til lovbestemte arvinger (§ 2 f; ikke forskudd på
  arv, avkall/avslag), allmennyttige gaver (§ 2 a), oppløsning av sameie (§ 2 d), omorganisering (§ 2 k), nybygg kun
  tomteverdi ved første overdragelse (§ 3), borettslagsandeler fritatt; oppløsning av borettslag 1 000 kr per overføring.
- Kartverket "Innsenderen får fakturaen": faktura til innsender, 14 dager, Statens innkrevingssentral ved manglende betaling.
- Kartverket FAQ (oppdatert 4.8.2026): 2,5 % av dagens markedsverdi; gebyr betales selv ved fritak.
- Stortinget Innst. 3 S (2026–2027), vedtak XXV om dokumentavgift for 2027: § 2 "2,5 prosent av avgiftsgrunnlaget",
  borettslag/boligaksjeselskap som oppløses 1 000 kr; flertallet (A, SV, Sp, R, MDG) støtter; kap. 5565 post 70
  Dokumentavgift 15 700 000 000 kr i 2027.
Kunne ikke åpnes i dag: lovdata.no (tillatelse ikke gitt) – § 8 og vedtakshenvisninger er tatt fra Kartverkets sider.
Utelatt (ikke verifisert i dag): tinglysingsgebyr 2027, rettsgebyr, egne regler for landbruk/odel og konsesjon,
festerett-beregning, når avgiften ble innført historisk (utover lovens dato 12.12.1975 i Lovdata-tittelen), Skatteetatens
satsside.
"""
import sys
sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/no/dokumentavgift-kalkulator.html'
CHK = '19. desember 2026'
G = 545


def duty(v, share=100, typ='sel'):
    if typ in ('bor', 'fri'):
        return 0, 0
    base = int(v * share / 100 // 1000) * 1000
    d = (base // 1000 * 25) // 10 * 10
    if base > 0 and d < 250:
        d = 250
    return base, d


def kr(x):
    x = round(x)
    return f'{x:,}'.replace(',', '\u00a0') + '\u00a0kr'


SUMMARY = ('Dokumentavgiften er <b>2,5 %</b> av markedsverdien når et skjøte på selveierbolig, hytte eller tomt tinglyses, '
           'og satsen er den samme i forslaget for 2027. En bolig til 4 000 000 kr gir 100 000 kr i avgift, pluss 545 kr i '
           'tinglysingsgebyr for skjøtet. Kjøp av andel i borettslag har ingen dokumentavgift.')

PRISER = [2000000, 3000000, 3500000, 4000000, 4725000, 5000000, 6000000, 8000000, 10000000]
T_P = table(['Kjøpesum / markedsverdi', 'Dokumentavgift 2,5 %', 'Skjøte + pantedokument', 'Totalt til staten'],
            [[kr(v), kr(duty(v)[1]), kr(2 * G), kr(duty(v)[1] + 2 * G)] for v in PRISER])

T_GEB = table(['Hva tinglyses', 'Gebyr 2026'],
              [['Skjøte på selveierbolig, hytte eller tomt', kr(G)],
               ['Pantedokument (lånet i banken)', kr(G)],
               ['Overføring av andel i borettslag', kr(G)],
               ['Pantedokument i borettslagsandel', kr(G)],
               ['Sletting av gammelt pantedokument', '0\u00a0kr'],
               ['Bekreftet grunnboksutskrift', '260\u00a0kr']])

E_SAM = duty(4200000, 50)
E_NY = duty(450000)
E_HYT = duty(2350000)
E_TOMT = duty(1200000)
E_RUND = duty(4725000)
E_SMA = duty(8000)
E_GAVE = duty(3600000)

form = ('<form class="card" id="form" onsubmit="return false"><h2>Ditt kjøp</h2>'
        '<label class="f"><span>Markedsverdi / kjøpesum (kr)</span><input id="v" inputmode="decimal" value="4 000 000"><small>For nybygg: skriv inn bare tomteverdien (eller din andel av tomten).</small></label>'
        '<label class="f"><span>Type overføring</span><select id="t" style="width:100%;max-width:100%;min-width:0;text-overflow:ellipsis">'
        '<option value="sel" selected>Selveier: hus, leilighet, hytte, tomt – 2,5 %</option>'
        '<option value="new">Nybygg fra utbygger – 2,5 % bare av tomteverdien</option>'
        '<option value="bor">Andel i borettslag – ingen dokumentavgift</option>'
        '<option value="fri">Fritak: ektefeller, arv, samlivsbrudd med vilkår – 0 kr</option></select></label>'
        '<label class="f"><span>Andel som overføres (%)</span><input id="p" inputmode="decimal" value="100"><small>Kjøper du halvparten av samboerens bolig, skriv 50.</small></label>'
        '<label class="f"><span>Tinglysingsgebyr (kr)</span><input id="f" inputmode="decimal" value="1 090"><small>2026: 545 kr for skjøtet og 545 kr per pantedokument. Uten lån: 545.</small></label>'
        '</form>')

calc = r'''function calc(){const v=num('v'),t=$('t').value,pv=$('p')?String($('p').value).trim():'',p=pv===''?100:Math.min(100,Math.max(0,num('p'))),f=num('f'),z=(t==='bor'||t==='fri');
 const g=z?0:Math.floor(v*p/100/1000)*1000;let d=z?0:Math.floor(g/1000*25/10)*10;if(!z&&v*p>0&&d<250)d=250;
 const sub=t==='bor'?'ingen dokumentavgift på andel i borettslag':t==='fri'?'fritatt – bare tinglysingsgebyr':'2,5 % av '+mf(g)+(t==='new'?' (tomteverdi)':'');
 return big('Dokumentavgift',mf(d),sub)+kv([['Verdi som overføres ('+String(p).replace('.',',')+' %)',mf(v*p/100)],['Avgiftsgrunnlag (rundet ned til hele 1 000)',mf(g)],['Dokumentavgift (rundet ned til hele 10, minst 250)',mf(d),'neg'],['Tinglysingsgebyr',mf(f),'neg'],['Totalt til staten',mf(d+f),'t']])+'<p class="note">Kartverket sender fakturaen når dokumentet er tinglyst. Betalingsfrist 14 dager.</p>'}'''

ART = f'''<h2 id="hvor-mye">Hvor mye er dokumentavgiften?</h2>
<p>Dokumentavgiften er <b>2,5 %</b> av hva boligen er verdt. Den betales til staten når et skjøte tinglyses hos Kartverket. Å tinglyse betyr å registrere i grunnboken hvem som eier eiendommen, slik at alle kan se det. Skjøtet er dokumentet som flytter eierskapet fra selger til kjøper.</p>
<p>Et kjapt eksempel: en leilighet til 4 000 000 kr gir 4 000 000 × 0,025 = 100 000 kr i dokumentavgift. I tillegg kommer 545 kr i tinglysingsgebyr for skjøtet og 545 kr for pantedokumentet hvis du har boliglån. Til sammen sender du da 101 090 kr til staten, på toppen av kjøpesummen.</p>
<div id="ex-table">{T_P}</div>
<p class="note">Regnet med kalkulatoren over, selveier, 100 % overført, gebyrsatser for 2026.</p>
<p>Det er markedsverdien som teller, ikke bare det du betaler. Kjøper du for under markedspris av familie, eller får boligen som gave, regner Kartverket avgiften av hva boligen kunne vært solgt for på det åpne markedet i dag. Overtar du lån som en del av betalingen, er det fortsatt hele markedsverdien som er grunnlaget.</p>

<h2 id="slik-beregnes">Slik beregnes dokumentavgift, steg for steg</h2>
<p>Kartverket runder av på en bestemt måte, og den gamle versjonen av denne kalkulatoren tok ikke med det. Nå gjør den det.</p>
<ol>
<li>Finn markedsverdien. Ved et vanlig boligsalg er det kjøpesummen.</li>
<li>Gang med andelen som overføres. Kjøper du halve boligen, blir det halve verdien.</li>
<li>Rund ned til nærmeste hele 1 000 kr. Dette er avgiftsgrunnlaget.</li>
<li>Gang med 0,025 og rund ned til nærmeste hele 10 kr.</li>
<li>Er svaret under 250 kr, betaler du 250 kr. Det er minstebeløpet.</li>
</ol>
<p>Med en kjøpesum på 4 725 000 kr gir 2,5 % nøyaktig 118 125 kr. Avrundet ned til hele tiere blir det {kr(E_RUND[1])}. En liten forskjell, men det er dette tallet som står på fakturaen. Minstebeløpet merkes bare ved små overføringer: en parkeringsplass eller en stripe tomt verdt 8 000 kr ville gitt 200 kr, men du betaler {kr(E_SMA[1])}.</p>

<h2 id="borettslag">Dokumentavgift i borettslag</h2>
<p>Har borettslag dokumentavgift? Nei. Når du kjøper en borettslagsleilighet, kjøper du en andel i laget, ikke selve bygningen eller tomten. Borettslaget eier eiendommen. Derfor tinglyses det ikke et skjøte på fast eiendom, og Kartverket sier rett ut at borettslagsandeler kan overføres uten dokumentavgift.</p>
<p>Du slipper likevel ikke helt gebyrer. Overføringen av andelen koster 545 kr å registrere, og pantedokumentet for lånet koster 545 kr til. En borettslagsleilighet til 3 500 000 kr koster deg altså 1 090 kr hos Kartverket, mot 88 590 kr for en selveierleilighet til samme pris. Det er en av grunnene til at mange førstegangskjøpere ser på borettslag.</p>
<p>Husk at sammenligningen ikke er hele bildet. I borettslag betaler du ofte en del av fellesgjelden gjennom felleskostnadene hver måned. Sammenlign totalprisen, ikke bare avgiften.</p>
<p>Et unntak gjelder når et borettslag eller et boligaksjeselskap oppløses og leilighetene blir selveiere. Da er avgiften 1 000 kr per overføring, ikke 2,5 %, og bare for den første overføringen av hver bolig.</p>

<h2 id="eksempler">Hytte, tomt, nybygg og samboer</h2>
<p>Reglene er like for hytte, tomt og bolig. Det er typen overføring som avgjør, ikke hva eiendommen brukes til.</p>
''' + table(['Situasjon', 'Avgiftsgrunnlag', 'Dokumentavgift'], [
    ['Hytte kjøpt for 2 350 000 kr', kr(E_HYT[0]), kr(E_HYT[1])],
    ['Tomt kjøpt for 1 200 000 kr', kr(E_TOMT[0]), kr(E_TOMT[1])],
    ['Ny leilighet fra utbygger, tomteandel 450 000 kr', kr(E_NY[0]), kr(E_NY[1])],
    ['Samboer kjøper 50 % av bolig verdt 4 200 000 kr', kr(E_SAM[0]), kr(E_SAM[1])],
    ['Bolig verdt 3 600 000 kr gitt som gave til et barn', kr(E_GAVE[0]), kr(E_GAVE[1])],
    ['Borettslagsandel til 3 500 000 kr', '–', '0\u00a0kr']]) + f'''
<p class="note">Regnet med kalkulatoren over. Tinglysingsgebyr kommer i tillegg.</p>
<h3>Nybygg: bare tomten</h3>
<p>Kjøper du en helt ny bolig som ingen har bodd i, betaler du dokumentavgift bare av tomteverdien, ikke av huset. Det gjelder første overdragelse. Ved en ny leilighet til 6 000 000 kr der din andel av tomten er satt til 450 000 kr, blir avgiften {kr(E_NY[1])} i stedet for 150 000 kr. Ombygging og påbygg på en gammel bolig gir ikke samme rabatt. Kjøper du et hus som er under oppføring, gjelder regelen også, uansett hvor mange ganger det har skiftet eier før det sto ferdig.</p>
<h3>Samboer som kjøper seg inn</h3>
<p>Når samboeren din kjøper halvparten av boligen du eier, er det bare halvparten som overføres. Grunnlaget blir halve markedsverdien. For en bolig verdt 4 200 000 kr blir det 2 100 000 kr og {kr(E_SAM[1])} i avgift. Det finnes ikke noe fritak for samboere som bor sammen og bare vil eie sammen. Fritaket for samboere gjelder først ved samlivsbrudd, se under.</p>
<h3>Gave og forskudd på arv</h3>
<p>Gir du en bolig til barna dine mens du lever, er det forskudd på arv. Det er ikke fritatt. Avgiften regnes av full markedsverdi, selv om barnet ikke betaler noe. En bolig verdt 3 600 000 kr gir {kr(E_GAVE[1])}. Arv etter at noen er død er en annen sak.</p>

<h2 id="fritak">Når slipper du dokumentavgift?</h2>
<p>Mange søker etter hvordan man kan unngå dokumentavgift. De lovlige måtene er få og står i Kartverkets liste over fritak. Tinglysingsgebyret må du betale også når du har fritak.</p>
<ul>
<li><b>Ektefeller.</b> Overføring mellom ektefeller mens dere er gift er fritatt, både felleseie og særeie.</li>
<li><b>Skilsmisse og separasjon.</b> Fritatt når boligen er felleseie som deles ved skifte. Særeie er ikke fritatt.</li>
<li><b>Samboere som går fra hverandre.</b> Fritatt for felles bolig hvis dere har hatt felles folkeregistrert adresse i minst to år, eller venter, har eller har hatt felles barn. Hytta er ikke med. Dette er dokumentavgiftsloven § 8 andre ledd.</li>
<li><b>Gjenlevende ektefelle.</b> Overføring til ektefellen som lever lengst er fritatt.</li>
<li><b>Arv.</b> Fritatt når eiendommen går til lovbestemte arvinger. Forskudd på arv er ikke fritatt, og heller ikke arv etter avkall eller avslag.</li>
<li><b>Oppløsning av sameie.</b> Fritatt hvis hver får like mye som de eide før. Flyttes verdi mellom eierne, betales avgift av det.</li>
</ul>
<p>Hva med landbrukseiendom og hytte i arv? Arv av hytte til lovbestemte arvinger er fritatt på samme måte som bolig. For gårdsbruk finner du ikke et eget generelt fritak i Kartverkets fritaksliste; der gjelder de samme reglene om arv, gave og salg.</p>

<h2 id="betale">Når og hvordan betaler du?</h2>
<p>Avgiften forfaller når dokumentet tinglyses. Kartverket sender fakturaen samme dag som skjøtet blir registrert, og betalingsfristen er 14 dager. Det går ikke an å dele opp betalingen. Betales det ikke, går kravet til Statens innkrevingssentral.</p>
<p>Fakturaen går til innsenderen, altså den som sender dokumentet til Kartverket. Ved et boligkjøp med eiendomsmegler er det ofte megleren som sender inn dokumentene og får fakturaen. Det er kjøperen som får hjemmelen, og det er kjøperen som tar kostnaden. Selger betaler ikke dokumentavgift ved salg av bolig.</p>

<h2 id="gebyr">Tinglysingsgebyr 2026</h2>
<p>Gebyret er det samme enten boligen koster 1 eller 10 millioner. Det er ett gebyr per dokument.</p>
{T_GEB}
<p>Kartverket opplyser at statsbudsjettet for 2027 foreslår høyere tinglysingsgebyr, men de nye satsene er ikke fastsatt ennå. Når de kommer, kan du skrive det nye beløpet i gebyrfeltet i kalkulatoren.</p>

<h2 id="2027">Dokumentavgift 2027 og hvor mye staten tjener</h2>
<p>Satsen er foreslått uendret. I finanskomiteens innstilling om dokumentavgift for 2027 står det fortsatt 2,5 prosent av avgiftsgrunnlaget, og flertallet i finanskomiteen støtter forslaget. Staten regner med å få inn 15,7 milliarder kroner i dokumentavgift i 2027. Det tilsvarer omtrent 157 000 boliger til 4 millioner kroner hver.</p>
<p>Loven om dokumentavgift er fra 12. desember 1975. Selve satsen bestemmes hvert år i et eget stortingsvedtak sammen med statsbudsjettet.</p>
'''

FAQ = [
    ('Hva er dokumentavgiften i Norge?',
     'En avgift til staten på 2,5 % av markedsverdien når et skjøte på fast eiendom tinglyses. Den gjelder selveierbolig, hytte og tomt.'),
    ('Hvor mye er dokumentavgift på en bolig til 4 millioner?',
     '100 000 kr. Med tinglysingsgebyr for skjøte og pantedokument blir det 101 090 kr.'),
    ('Betaler man dokumentavgift i borettslag?',
     'Nei. Kjøp av andel i borettslag har ingen dokumentavgift. Du betaler bare 545 kr for å registrere overføringen og 545 kr for pantedokumentet.'),
    ('Hvordan beregnes dokumentavgift?',
     'Markedsverdi × andel som overføres, rundet ned til hele 1 000 kr, ganget med 2,5 % og rundet ned til hele 10 kr. Minste avgift er 250 kr.'),
    ('Hva er minstebeløpet for dokumentavgift?',
     '250 kr. Blir 2,5 % av grunnlaget mindre enn det, betaler du likevel 250 kr.'),
    ('Betaler man dokumentavgift på nybygg?',
     'Ja, men bare av tomteverdien ved første salg av en ny bolig som ingen har bodd i. Tomteandel 450 000 kr gir 11 250 kr.'),
    ('Må samboer betale dokumentavgift når hun eller han kjøper seg inn?',
     'Ja, av den delen som overføres. Kjøper samboeren 50 % av en bolig verdt 4 200 000 kr, blir avgiften 52 500 kr. Fritaket gjelder først ved samlivsbrudd.'),
    ('Er det dokumentavgift ved arv?',
     'Nei, ikke når eiendommen går til lovbestemte arvinger. Forskudd på arv og gaver er ikke fritatt.'),
    ('Hvem betaler dokumentavgift ved salg av bolig?',
     'Kjøperen. Selger betaler ikke. Fakturaen går til den som sender inn skjøtet, ofte megleren.'),
    ('Når må dokumentavgiften betales?',
     'Fakturaen kommer samme dag som dokumentet tinglyses, med 14 dagers betalingsfrist.'),
    ('Hvor mye er tinglysingsgebyret i 2026?',
     '545 kr per dokument, både for skjøte og pantedokument. Sletting av pant er gratis.'),
    ('Er dokumentavgiften endret for 2027?',
     'Nei, forslaget for 2027 holder satsen på 2,5 %. Tinglysingsgebyret er foreslått økt, men nye beløp er ikke fastsatt.'),
]

SRC = (f'<p class="note">Offisielle kilder (sjekket {CHK}): '
       '<a href="https://www.kartverket.no/en/property/dokumentavgift-og-gebyr/dokumentavgift-ved-overforing-av-fast-eigedom" rel="nofollow">Kartverket – Dokumentavgift ved overføring</a>; '
       '<a href="https://www.kartverket.no/en/property/dokumentavgift-og-gebyr/fritak-for-dokumentavgift" rel="nofollow">Kartverket – Fritak for dokumentavgift</a>; '
       '<a href="https://www.kartverket.no/en/property/dokumentavgift-og-gebyr/tinglysingsgebyr" rel="nofollow">Kartverket – Tinglysingsgebyr</a>; '
       '<a href="https://kartverket.no/en/property/dokumentavgift-og-gebyr/innsendaren-far-fakturaen" rel="nofollow">Kartverket – Innsenderen får fakturaen</a>; '
       '<a href="https://kartverket.no/en/about-kartverket/faq" rel="nofollow">Kartverket – Ofte stilte spørsmål</a>; '
       '<a href="https://www.stortinget.no/globalassets/pdf/innstillinger/stortinget/2026-2027/inns-202627-003s.pdf" rel="nofollow">Stortinget – Innst. 3 S (2026–2027), vedtak om dokumentavgift</a>; '
       '<a href="https://lovdata.no/dokument/NL/lov/1975-12-12-59" rel="nofollow">Lovdata – Lov om dokumentavgift</a>. '
       'Eksemplene er regnet med kalkulatoren. Veiledende; Kartverkets faktura gjelder.</p>')

ART += '<h2 id="faq" style="margin-top:22px">Ofte stilte spørsmål</h2>' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + SRC

TITLE = 'Dokumentavgift 2026 kalkulator: 2,5 % – borettslag fritatt'
DESC = 'Beregn dokumentavgift: 2,5 % av markedsverdien ved tinglysing av skjøte. 4 mill. gir 100 000 kr. Borettslag: 0 kr. Tinglysingsgebyr 545 kr i 2026.'

if __name__ == '__main__':
    out = build(P, TITLE, DESC, ART, FAQ, form=form, calc=calc)
    add_top(out, [('Av', 'Hong Life kalkulatorredaksjon'), ('Sjekket', CHK), ('Kilder', 'Kartverket, Stortinget')],
            [('form', 'Kalkulator'), ('hvor-mye', 'Hvor mye'), ('slik-beregnes', 'Slik beregnes den'), ('borettslag', 'Borettslag'),
             ('eksempler', 'Hytte, tomt, nybygg, samboer'), ('fritak', 'Fritak'), ('betale', 'Når du betaler'),
             ('gebyr', 'Tinglysingsgebyr 2026'), ('2027', '2027'), ('faq', 'Ofte stilte spørsmål')],
            'På denne siden', views=('#ex-table', 'no'))
    print(out)
    for v in PRISER:
        print(v, duty(v))
    for k in ['E_SAM', 'E_NY', 'E_HYT', 'E_TOMT', 'E_RUND', 'E_SMA', 'E_GAVE']:
        print(k, globals()[k])
