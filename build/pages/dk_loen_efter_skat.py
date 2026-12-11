"""Danmark – løn efter skat 2026, beriget 11.12.2026.
Eksempler beregnet med beregnerens egen formel (genskabt i Python: net()).

Beregner rettet / udvidet (input-id g, k, c beholdt):
- ATP-bidrag (lønmodtagerens andel) manglede helt. Ny vælger #atp: 99 / 66 / 33 / 0 kr. om måneden efter timer.
  ATP trækkes fra før AM-bidrag (skat.dk) og fra den personlige indkomst; beskæftigelsesfradraget regnes stadig af hele
  AM-grundlaget inkl. ATP (info.skat.dk C.A.4.3.7).
- Nye afkrydsninger: ekstra beskæftigelsesfradrag for enlige forsørgere (11,5 %, maks. 50.600 kr.) og nyt seniorfradrag
  2026 (1,4 %, maks. 6.100 kr.).
- Standardværdier i dansk format (500.000 / 25,0). Resultatet viser nu også løn pr. år, ATP og marginalskat.
- Ingen regnefejl i selve skatteberegningen (satser og skatteloft stemmer). Den engelske søsterside
  /dk/salary-after-tax-calculator.html har samme inline-calc uden ATP; det er en forenkling, ikke en fejl -> ingen patch.

Officielle kilder, tjekket 11. december 2026:
- svmn.dk (Skatteministeriet) „Personskatteloven“ satser 2026/2027: bundskat 12,01 %, mellemskat 7,5 % over 641.200 kr.
  (2027: 659.900), topskat 7,5 % over 777.900 kr. (2027: 800.500), toptopskat 5 % over 2.592.700 kr. (2027: 2.668.200),
  personfradrag 54.100 kr. (2027: 55.700), skatteloft personlig indkomst 44,57 %, kapitalindkomst 42 %, grundbeløb 55.000 kr.
- skat.dk „Bundskat, mellemskat, topskat og toptopskat“: grænser efter AM-bidrag, mellemskat = tidligere topskat,
  kapitalindkomst over 55.000 kr.
- info.skat.dk C.C.5.2.15.2 Skatteloft: mellemskatten nedsættes med det, som kommuneskat + bundskat + mellemskat overstiger
  44,57 % (2026), PSL § 19.
- info.skat.dk C.A.4.3.7: beskæftigelsesfradrag 12,75 %, maks. 63.300 kr. (nås ved 496.471 kr.), grundlag = AM-bidragsgrundlaget;
  enlige forsørgere 11,5 %, maks. 50.600 kr.; seniorfradrag 1,4 % (2026-2028), maks. 6.100 kr., de to år før folkepensionsalder.
- info.skat.dk C.A.4.3.8: jobfradrag 4,5 % over 235.200 kr., maks. 3.100 kr., samme grundlag.
- skat.dk (en) AM-bidrag: 8 % af lønnen efter ATP og eget pensionsbidrag.
- virk.dk „Gældende satser for ATP-bidrag“ (opdateret 12.10.2026): månedslønnede min. 117 t: 99 + 198 = 297 kr.;
  78-116 t: 66 kr.; 39-77 t: 33 kr.; under 39 t: 0 kr.
- svmn.dk faktaark „Afskaffelse af mellemskat“: aftale om at udfase mellemskatten frem mod 2029 (kun nævnt i én sætning).
Udeladt (kunne ikke verificeres i dag): landsgennemsnit for kommuneskat og kirkeskat 2026 og de enkelte kommuners satser
(skm.dk blokeret fra vores værktøj), grøn check-beløb, satser for pension ud over ATP, ATP-satser for timelønnede.
"""
import sys; sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/dk/loen-efter-skat-beregner.html'
CHK = '11. december 2026'


def net(g, K=.25, C=0.0, atp=1188, ef=False, sen=False):
    am = max(0, g - atp) * .08
    p = max(0, g - atp - am)
    bf = min(g * .1275, 63300)
    jf = min(max(0, g - 235200) * .045, 3100)
    efr = min(g * .115, 50600) if ef else 0
    sr = min(g * .014, 6100) if sen else 0
    si = max(0, p - bf - jf - efr - sr)
    pf = 54100
    kom = max(0, si - pf) * (K + C)
    bund = max(0, p - pf) * .1201
    loft = max(0, K + .1201 + .075 - .4457)
    mel = max(0, p - 641200) * max(0, .075 - loft)
    top = max(0, p - 777900) * .075
    tt = max(0, p - 2592700) * .05
    tax = am + kom + bund + mel + top + tt
    n = g - atp - tax
    return dict(g=g, am=am, p=p, bf=bf, jf=jf, efr=efr, sr=sr, si=si, kom=kom, bund=bund, mel=mel, top=top, tt=tt,
                tax=tax, atp=atp, net=n, nm=n / 12, loft=loft)


def marg(g, **kw):
    return 1 - (net(g + 1000, **kw)['net'] - net(g, **kw)['net']) / 1000


def kr(x):
    return f"{x:,.0f}".replace(',', '.') + ' kr.'


def pct(x, d=1):
    return f"{x * 100:.{d}f}".replace('.', ',') + ' %'


AMTS = [240000, 300000, 360000, 420000, 500000, 600000, 720000, 900000, 1200000]
R = {a: net(a) for a in AMTS}
R5 = R[500000]
# krydstjek mod live-beregneren (Playwright): 500.000, 25 %, ingen kirkeskat, fuld ATP
assert abs(R5['nm'] - 27140.66) < 0.01, R5['nm']
NOATP5 = net(500000, atp=0)
assert abs(NOATP5['net'] - 326376) < 1  # den gamle sides FAQ-tal uden ATP
K24 = net(500000, K=.24); K26 = net(500000, K=.263)
KIRKE = net(500000, C=.008)
EF4 = net(400000, ef=True); R4 = net(400000)
SEN5 = net(500000, sen=True)
M35 = net(35000 * 12); M45 = net(45000 * 12); M60 = net(60000 * 12); M80 = net(80000 * 12)
# bruttogrænser (fuld ATP) hvor mellemskat og topskat begynder
gm = 641200 / .92 + 1188
gt = 777900 / .92 + 1188
assert net(gm - 1)['mel'] == 0 and net(gm + 100)['mel'] > 0
HI = net(2000000, K=.263)
PART = net(250000, atp=396)

ex_rows = []
for a in AMTS:
    r = R[a]
    ex_rows.append([kr(a), kr(a / 12), kr(r['am']), kr(r['kom'] + r['bund']), kr(r['mel'] + r['top']),
                    '<b>' + kr(r['nm']) + '</b>', kr(r['net']), pct(r['tax'] / a)])

form = '''<form class="card" id="form" onsubmit="return false"><h2>Dine oplysninger</h2><label class="f"><span>Bruttoløn pr. år (kr.)</span><input id="g" inputmode="decimal" value="500.000"><small>Månedsløn gange 12, plus eventuelt fast tillæg. Uden arbejdsgiverens pensionsbidrag.</small></label><label class="f"><span>Kommuneskatteprocent (%)</span><input id="k" inputmode="decimal" value="25,0"><small>Står på din forskudsopgørelse på skat.dk.</small></label><label class="f"><span>Kirkeskat (%) – 0, hvis du ikke er medlem</span><input id="c" inputmode="decimal" value="0"></label><label class="f"><span>ATP-bidrag (din andel)</span><select id="atp"><option value="1188" selected>Fuld tid, mindst 117 timer/md.: 99 kr./md.</option><option value="792">78–116 timer/md.: 66 kr./md.</option><option value="396">39–77 timer/md.: 33 kr./md.</option><option value="0">Under 39 timer/md. eller ingen ATP</option></select></label><label class="chk"><input type="checkbox" id="ef"> Enlig forsørger (ekstra beskæftigelsesfradrag)</label><label class="chk"><input type="checkbox" id="sen"> Seniorfradrag (de to år før folkepensionsalderen)</label></form>'''

calc = '''function calc(){const g=num('g'),K=num('k')/100,C=num('c')/100,atp=$('atp')?+$('atp').value:0,ef=$('ef')&&$('ef').checked,sen=$('sen')&&$('sen').checked;
 if(g<=0)return big('Løn efter skat pr. måned','—','Indtast din bruttoløn pr. år');
 const am=Math.max(0,g-atp)*.08,p=Math.max(0,g-atp-am),bf=Math.min(g*.1275,63300),jf=Math.min(Math.max(0,g-235200)*.045,3100),efr=ef?Math.min(g*.115,50600):0,sr=sen?Math.min(g*.014,6100):0,si=Math.max(0,p-bf-jf-efr-sr),pf=54100;
 const T=(x)=>{const a=Math.max(0,x-atp)*.08,q=Math.max(0,x-atp-a),s=Math.max(0,q-Math.min(x*.1275,63300)-Math.min(Math.max(0,x-235200)*.045,3100)-(ef?Math.min(x*.115,50600):0)-(sen?Math.min(x*.014,6100):0)),l=Math.max(0,K+.1201+.075-.4457);return a+Math.max(0,s-pf)*(K+C)+Math.max(0,q-pf)*.1201+Math.max(0,q-641200)*Math.max(0,.075-l)+Math.max(0,q-777900)*.075+Math.max(0,q-2592700)*.05};
 const kom=Math.max(0,si-pf)*(K+C),bund=Math.max(0,p-pf)*.1201,loft=Math.max(0,K+.1201+.075-.4457),mel=Math.max(0,p-641200)*Math.max(0,.075-loft),top=Math.max(0,p-777900)*.075,tt=Math.max(0,p-2592700)*.05,tax=am+kom+bund+mel+top+tt,net=g-atp-tax,mg=(T(g+1000)-T(g))/1000;
 const rows=[['ATP (din andel)',mf(-atp),'neg'],['AM-bidrag (8 %)',mf(-am),'neg'],['Kommuneskat'+(C?' + kirkeskat':''),mf(-kom),'neg'],['Bundskat (12,01 %)',mf(-bund),'neg'],['Mellemskat ('+pc(Math.max(0,.075-loft),2)+')',mf(-mel),'neg'],['Top- + toptopskat',mf(-(top+tt)),'neg'],['Fradrag brugt i kommuneskatten',mf(bf+jf+efr+sr),'pos'],['Løn efter skat pr. år',mf(net),'t']];
 return big('Løn efter skat pr. måned',mf(net/12),'skat i alt '+pc(tax/Math.max(1,g))+' · marginalskat ca. '+pc(mg))+kv(rows)+'<p class="note">Satser 2026: personfradrag 54.100 kr., beskæftigelsesfradrag 12,75 % (maks. 63.300 kr.), jobfradrag maks. 3.100 kr., skatteloft 44,57 %. Uden pensionsbidrag, kapitalindkomst og andre fradrag.</p>'}'''

FAQ = [
    ("Hvad er 500.000 kr. efter skat i 2026?",
     f"Med 25 % kommuneskat, uden kirkeskat og med fuld ATP får du cirka <b>{kr(R5['net'])}</b> om året, altså {kr(R5['nm'])} om måneden. Skatten er {kr(R5['tax'])}, svarende til {pct(R5['tax'] / 500000)} af bruttolønnen."),
    ("Hvad får jeg udbetalt af 35.000 kr. om måneden?",
     f"35.000 kr. om måneden er 420.000 kr. om året. Det giver ca. {kr(M35['nm'])} udbetalt om måneden med 25 % kommuneskat og uden kirkeskat. Har du pension via jobbet, bliver beløbet lavere, fordi din egen pensionsandel trækkes før skat."),
    ("Hvornår betaler man mellemskat i 2026?",
     f"Når din personlige indkomst efter AM-bidrag er over 641.200 kr. Som lønmodtager med fuld ATP svarer det til en bruttoløn på ca. {kr(gm)} om året, eller {kr(gm / 12)} om måneden. Det er kun den del, der ligger over grænsen, der koster 7,5 % ekstra."),
    ("Er topskatten blevet afskaffet?",
     f"Nej, men den har skiftet navn og grænse. Den gamle topskat hedder fra 2026 mellemskat (7,5 % over 641.200 kr.). Den nye topskat er yderligere 7,5 % over 777.900 kr. efter AM-bidrag, hvilket svarer til ca. {kr(gt)} i bruttoløn med fuld ATP. Over 2.592.700 kr. kommer toptopskat på 5 %."),
    ("Hvor stort er personfradraget i 2026?",
     "54.100 kr. for personer over 18 år. Du betaler ikke kommuneskat, kirkeskat og bundskat af de første 54.100 kr. af din indkomst. Fradraget står i dit skattekort, og arbejdsgiveren bruger det automatisk, når du har hovedkort hos dem."),
    ("Hvad er beskæftigelsesfradraget i 2026?",
     "12,75 % af din arbejdsindkomst, dog højst 63.300 kr. Du får det fulde fradrag fra en arbejdsindkomst på ca. 496.471 kr. Fradraget sænker kun kommuneskatten (og kirkeskatten), så det er værd omkring 25 % af beløbet, altså ca. 15.800 kr. i skat ved det fulde fradrag og 25 % kommuneskat."),
    ("Hvorfor trækkes ATP før AM-bidrag?",
     "Fordi AM-bidraget regnes af lønnen efter din egen andel af ATP og dit eget pensionsbidrag. Fuld tid koster dig 99 kr. om måneden i ATP, arbejdsgiveren betaler 198 kr. oven i. Pengene går til din livslange ATP-pension, så de er ikke tabt."),
    ("Hvad er skatteloftet?",
     "En grænse for, hvor høj skatten på den sidste krone må blive. Hvis kommuneskat + bundskat 12,01 % + mellemskat 7,5 % tilsammen overstiger 44,57 %, sænkes mellemskatten med forskellen. Det sker først, når kommuneskatten er over 25,06 %. Kirkeskat tæller ikke med."),
    ("Hvor meget giver kirkeskatten?",
     f"Kirkeskat regnes af samme beløb som kommuneskatten. Med en kirkeskat på 0,8 % koster det cirka {kr(R5['net'] - KIRKE['net'])} om året ved 500.000 kr. i løn. Melder du dig ud af folkekirken, falder trækket fra den måned, skattekortet bliver opdateret."),
    ("Hvorfor er min lønseddel anderledes end beregneren?",
     "Typisk på grund af pension (dit eget bidrag trækkes før skat), fradrag på forskudsopgørelsen som befordring, renter og fagforening, frit valg-ordning, personalegoder eller at personfradraget er delt over 12 måneder på en anden måde. Tjek tallene på din forskudsopgørelse på skat.dk."),
]

summary = (f'<p><b>Kort fortalt:</b> Med en bruttoløn på <b>500.000 kr.</b> om året får du i 2026 ca. <b>{kr(R5["nm"])}</b> '
           f'udbetalt om måneden (25 % kommuneskat, ingen kirkeskat, fuld ATP). Alle betaler 8 % AM-bidrag og 12,01 % bundskat; '
           'mellemskat på 7,5 % starter ved 641.200 kr. efter AM-bidrag, og den nye topskat på yderligere 7,5 % ved 777.900 kr.</p>')

art = summary + f'''
<h2 id="tabel">Løn efter skat ved almindelige lønninger</h2>
<p>Tallene kommer fra beregneren ovenfor med 25 % kommuneskat, ingen kirkeskat, fuld ATP og ingen pension. „Skat i alt“ er AM-bidrag plus alle indkomstskatter i procent af bruttolønnen. ATP er trukket fra, men tæller ikke som skat.</p>
<div id="ex-table">{table(['Bruttoløn / år', 'Brutto / md.', 'AM-bidrag', 'Kommune- + bundskat', 'Mellem- + topskat', 'Udbetalt / md.', 'Udbetalt / år', 'Skat i alt'], ex_rows)}</div>
<p>Læg mærke til springet mellem 600.000 og 720.000 kr. Her rammer man mellemskatten, og hver ekstra krone koster nu omkring {pct(marg(720000), 0)} i skat mod {pct(marg(500000), 0)} lige under. Ved 900.000 kr. er man også over topskattegrænsen, og marginalskatten stiger til ca. {pct(marg(900000), 0)}.</p>

<h2 id="maaned">Fra månedsløn til udbetaling</h2>
<p>De fleste kender deres løn som et månedsbeløb. Gang det med 12 og skriv det i beregneren. Her er fire typiske månedslønninger med samme forudsætninger som tabellen:</p>
<ul>
<li>35.000 kr. om måneden (420.000 kr. om året): ca. <b>{kr(M35['nm'])}</b> udbetalt.</li>
<li>45.000 kr. om måneden (540.000 kr.): ca. {kr(M45['nm'])} udbetalt.</li>
<li>60.000 kr. om måneden (720.000 kr.): ca. {kr(M60['nm'])} udbetalt. Her betaler du mellemskat af den øverste del.</li>
<li>80.000 kr. om måneden (960.000 kr.): ca. {kr(M80['nm'])} udbetalt, med både mellemskat og topskat.</li>
</ul>
<p>I virkeligheden er der sjældent så rene tal på lønsedlen. Har du en pensionsordning gennem jobbet, trækkes din egen andel, ofte 4 til 5 % af lønnen, før AM-bidraget. Det sænker udbetalingen, men også skatten, fordi pensionsindbetalingen ikke bliver beskattet nu.</p>

<h2 id="saadan">Sådan regner skat 2026 på din løn</h2>
<p>Vi tager 500.000 kr. om året som eksempel, med 25 % kommuneskat. Danmark har ikke én samlet skatteprocent. Skatten er bygget af flere lag, og de regnes af lidt forskellige beløb.</p>
<ol>
<li><b>ATP:</b> Din andel er 99 kr. om måneden, 1.188 kr. om året. Den trækkes først.</li>
<li><b>AM-bidrag:</b> 8 % af resten: 8 % af {kr(500000 - 1188)} = <b>{kr(R5['am'])}</b>. AM-bidrag (arbejdsmarkedsbidrag) er en skat på arbejdsindkomst, som alle lønmodtagere betaler, uanset alder og kommune.</li>
<li><b>Personlig indkomst:</b> Det der er tilbage efter ATP og AM-bidrag: {kr(R5['p'])}. Det er dette tal, grænserne for mellemskat og topskat måles på.</li>
<li><b>Bundskat:</b> 12,01 % af den personlige indkomst minus personfradraget på 54.100 kr. = {kr(R5['bund'])}.</li>
<li><b>Kommuneskat:</b> Her trækkes beskæftigelsesfradraget ({kr(R5['bf'])}) og jobfradraget ({kr(R5['jf'])}) først fra. Det giver den skattepligtige indkomst på {kr(R5['si'])}. Minus personfradraget, gange 25 % = {kr(R5['kom'])}.</li>
<li><b>Udbetalt:</b> 500.000 − 1.188 − {kr(R5['am'])} − {kr(R5['bund'])} − {kr(R5['kom'])} = <b>{kr(R5['net'])}</b>, eller {kr(R5['nm'])} om måneden.</li>
</ol>
<p>Et <i>fradrag</i> er et beløb, du ikke betaler skat af. Det er ikke det samme som at få pengene. Et fradrag på 63.300 kr. i kommuneskatten er værd 25 % af 63.300 kr., cirka 15.800 kr. i mindre skat.</p>

<h2 id="satser">Satser og grænser i 2026</h2>
{table(['Post', '2026', 'Regnes af'], [
    ['AM-bidrag', '8 %', 'Løn efter ATP og eget pensionsbidrag'],
    ['Personfradrag', '54.100 kr.', 'Trækkes fra i bund-, kommune- og kirkeskat'],
    ['Bundskat', '12,01 %', 'Personlig indkomst over personfradraget'],
    ['Mellemskat', '7,5 % over 641.200 kr.', 'Personlig indkomst (efter AM-bidrag)'],
    ['Topskat', '7,5 % over 777.900 kr.', 'Personlig indkomst (efter AM-bidrag)'],
    ['Toptopskat', '5 % over 2.592.700 kr.', 'Personlig indkomst (efter AM-bidrag)'],
    ['Skatteloft', '44,57 %', 'Kommune- + bund- + mellemskat, uden kirkeskat'],
    ['Beskæftigelsesfradrag', '12,75 %, højst 63.300 kr.', 'Arbejdsindkomst (AM-grundlaget)'],
    ['Jobfradrag', '4,5 % over 235.200 kr., højst 3.100 kr.', 'Arbejdsindkomst'],
    ['Ekstra fradrag, enlige forsørgere', '11,5 %, højst 50.600 kr.', 'Arbejdsindkomst'],
    ['Seniorfradrag (nyt)', '1,4 %, højst 6.100 kr.', 'Arbejdsindkomst, de to år før folkepensionsalder'],
    ['ATP, fuld tid', '99 kr./md. (arbejdsgiver 198 kr.)', 'Mindst 117 timer om måneden'],
])}
<p>2026 er det første år med den nye skattereform. Den skat, der indtil 2025 hed topskat, hedder nu mellemskat. Oven i den kommer en ny topskat og en toptopskat for meget høje indkomster. Samtidig steg beskæftigelsesfradraget fra 12,30 % og højst 55.600 kr. i 2025 til 12,75 % og højst 63.300 kr. Det er den ændring, de fleste almindelige lønmodtagere mærker mest.</p>
<p>For 2027 har Skatteministeriet allerede offentliggjort de regulerede beløb: personfradrag 55.700 kr., mellemskattegrænse 659.900 kr. og topskattegrænse 800.500 kr. Der er desuden indgået en aftale om at udfase mellemskatten frem mod 2029. Hvordan grænserne præcis ender, afhænger af den lov, der bliver vedtaget, så beregneren bruger kun 2026-tallene.</p>

<h2 id="kommune">Hvor meget betyder din kommune?</h2>
<p>Kommuneskatten er den største post for de fleste, og den er forskellig fra kommune til kommune. Du finder din egen procent på forskudsopgørelsen under „Skatteberegning“. Her er effekten ved 500.000 kr. i løn:</p>
{table(['Kommuneskat', 'Udbetalt / md.', 'Udbetalt / år', 'Forskel mod 25 %'], [
    ['24 %', kr(K24['nm']), kr(K24['net']), '+' + kr(K24['net'] - R5['net'])],
    ['25 %', kr(R5['nm']), kr(R5['net']), '—'],
    ['26,3 %', kr(K26['nm']), kr(K26['net']), '−' + kr(R5['net'] - K26['net'])],
    ['25 % + 0,8 % kirkeskat', kr(KIRKE['nm']), kr(KIRKE['net']), '−' + kr(R5['net'] - KIRKE['net'])],
])}
<p>Ét procentpoint i kommuneskat koster altså nogle tusinde kroner om året ved en almindelig løn. Det er sjældent nok til at være grund til at flytte, men det er værd at vide, når man sammenligner job i to forskellige byer.</p>
<p>Ved høje lønninger spiller skatteloftet ind. Bor du i en kommune med en kommuneskat på 26,3 %, er kommuneskat + bundskat + mellemskat 45,81 %, altså 1,24 point over loftet. Mellemskatten sænkes derfor fra 7,5 % til 6,26 % for dig. Ved 2.000.000 kr. i løn og 26,3 % kommuneskat giver det {kr(HI['net'])} udbetalt om året.</p>

<h2 id="hvis">Hvad ændrer sig, hvis …</h2>
<h3>… jeg er enlig forsørger?</h3>
<p>Får du ekstra børnetilskud som enlig forsørger, har du også ret til et ekstra beskæftigelsesfradrag på 11,5 % af arbejdsindkomsten, højst 50.600 kr. Ved 400.000 kr. i løn stiger udbetalingen fra {kr(R4['nm'])} til <b>{kr(EF4['nm'])}</b> om måneden. Fradraget kommer automatisk, når Skattestyrelsen ved, at du får ekstra børnetilskud. Står det ikke på forskudsopgørelsen, så kontakt dem.</p>
<h3>… jeg nærmer mig folkepensionsalderen?</h3>
<p>Fra 2026 findes et seniorfradrag på 1,4 % af arbejdsindkomsten, højst 6.100 kr. Det gælder i de to indkomstår lige før det år, du når folkepensionsalderen. Ved 500.000 kr. er det værd ca. {kr(SEN5['net'] - R5['net'])} om året. Ikke meget, men det kommer oven i det almindelige beskæftigelsesfradrag.</p>
<h3>… jeg arbejder deltid?</h3>
<p>ATP afhænger af dine timer. Arbejder du 39–77 timer om måneden, betaler du 33 kr. i stedet for 99 kr. Ved 250.000 kr. om året og den lave ATP-sats får du ca. {kr(PART['nm'])} udbetalt om måneden. Ved lave lønninger er det især jobfradraget, der hjælper: det gælder kun den del af lønnen, der ligger over 235.200 kr.</p>
<h3>… jeg får en lønforhøjelse lige over mellemskattegrænsen?</h3>
<p>Du mister aldrig penge på en lønforhøjelse. Mellemskatten tages kun af beløbet over grænsen. Får du 10.000 kr. mere om året, og ligger du lige over grænsen, betaler du ca. {pct(marg(720000), 0)} af de 10.000 kr. i skat og beholder resten.</p>

<h2 id="loenseddel">Tjek din lønseddel og forskudsopgørelse</h2>
<p>Din arbejdsgiver trækker skat efter dit skattekort, og skattekortet bygger på forskudsopgørelsen. Står der en forkert løn eller en forkert kommune der, bliver trækket forkert hele året. Det er derfor den vigtigste ting at holde opdateret. Retter du forskudsopgørelsen på skat.dk, får arbejdsgiveren et nyt skattekort automatisk.</p>
<p>På lønsedlen står AM-bidrag og A-skat normalt hver for sig. A-skatten er kommune-, kirke-, bund-, mellem- og topskat samlet. Fradrag, du har skrevet på forskudsopgørelsen, for eksempel befordring, renter på lån eller fagforeningskontingent, er bygget ind i trækprocenten. Derfor ligger mange lønsedler lidt højere end denne beregner.</p>
<p>Et ærligt råd: brug beregneren til at sammenligne to løntilbud eller se, hvad en forhøjelse giver. Til selve skattetrækket er det tallene på din egen forskudsopgørelse, der gælder.</p>

<h2 id="faq" style="margin-top:22px">Ofte stillede spørgsmål</h2>
''' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + f'''
<p class="note">Kilder (tjekket {CHK}): <a href="https://svmn.dk/tal-og-metode/satser/satser-og-beloebsgraenser-i-lovgivningen/personskatteloven" rel="nofollow">Skatteministeriet – satser i personskatteloven 2026 og 2027</a>; <a href="https://skat.dk/hjaelp/bundskat-mellemskat-topskat-og-toptopskat" rel="nofollow">Skattestyrelsen – bundskat, mellemskat, topskat og toptopskat</a>; <a href="https://info.skat.dk/data.aspx?oid=1948928" rel="nofollow">Den juridiske vejledning C.C.5.2.15.2 – skatteloft</a>; <a href="https://info.skat.dk/data.aspx?oid=2273718" rel="nofollow">C.A.4.3.7 – beskæftigelsesfradrag, enlige forsørgere og seniorfradrag</a>; <a href="https://info.skat.dk/data.aspx?oid=2273725" rel="nofollow">C.A.4.3.8 – jobfradrag</a>; <a href="https://skat.dk/en-us/individuals/labour-market-contribution" rel="nofollow">Skattestyrelsen – AM-bidrag</a>; <a href="https://virk.dk/vejledning/atp/atp-arbejdsgiver/atp-satser/" rel="nofollow">Virk – gældende satser for ATP-bidrag</a>; <a href="https://svmn.dk/media/zp3mzje5/faktaark_-afskaffelse-af-mellemskat.pdf" rel="nofollow">Skatteministeriet – faktaark om afskaffelse af mellemskat</a>. Eksemplerne er regnet med formlen i denne beregner. Kun vejledende; din forskudsopgørelse og lønseddel gælder.</p>'''

out = build(P, 'Løn efter skat 2026 – beregner med AM-bidrag, mellemskat og topskat',
            'Hvad får du udbetalt i 2026? Beregn løn efter skat med AM-bidrag 8 %, bundskat 12,01 %, mellemskat og ny topskat, ATP og beskæftigelsesfradrag. Med eksempler.',
            art, FAQ, form=form, calc=calc)
add_top(out, [('Af', 'Hong Life Beregnere'), ('Tjekket', CHK), ('Kilder', 'Skatteministeriet, Skattestyrelsen, Virk/ATP')],
        [('form', 'Beregner'), ('tabel', 'Løn efter skat ved almindelige lønninger'), ('maaned', 'Fra månedsløn til udbetaling'),
         ('saadan', 'Sådan regnes skatten'), ('satser', 'Satser og grænser 2026'), ('kommune', 'Din kommunes betydning'),
         ('hvis', 'Hvad ændrer sig, hvis …'), ('loenseddel', 'Tjek din lønseddel'), ('faq', 'Ofte stillede spørgsmål')],
        'På denne side', views=('#ex-table', 'da'))
print(out)
for a in AMTS: print(a, round(R[a]['nm']), round(R[a]['net']), round(marg(a), 4))
print('gm', round(gm), 'gt', round(gt), 'K24', round(K24['net']), 'K26', round(K26['net']), 'kirke', round(KIRKE['net']))
print('EF4', round(EF4['nm']), round(R4['nm']), 'SEN', round(SEN5['net'] - R5['net']), 'HI', round(HI['net']), HI['loft'], 'PART', round(PART['nm']))
print('M', round(M35['nm']), round(M45['nm']), round(M60['nm']), round(M80['nm']))
