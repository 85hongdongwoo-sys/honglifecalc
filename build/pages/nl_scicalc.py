import sys; sys.path.insert(0,'/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
P='/nl/scientific-calculator.html'
CHK='4 december 2026'
R=lambda *a:list(a)
# Alle uitkomsten ingetoetst op 4-12-2026 in deze rekenmachine (met build/patch_sci_calc.py), stand DEG tenzij vermeld.
EX=[R('2^10 + sin(30)','2¹⁰ + sin 30°','1.024,5','Eerst 2^10 = 1.024 en sin(30) = 0,5'),
    R('sqrt(16)+3^2','√16 + 3²','13','4 + 9'),
    R('2^3^2','2^(3²)','512','Machten van rechts naar links: 3² = 9, 2⁹ = 512'),
    R('-2^2','−(2²)','-4','De macht gaat vóór het minteken'),
    R('(-2)^2','(−2)²','4','Met haakjes wordt −2 gekwadrateerd'),
    R('10/4','10 ÷ 4','2,5','Komma als decimaalteken'),
    R('1,5*4','1,5 × 4','6','Je mag een komma typen'),
    R('2pi','2π','6,2831853072','Zonder ×-teken wordt vermenigvuldigd')]
FN=[R('sin(30)','sinus van 30°','0,5'),R('cos(60)','cosinus van 60°','0,5'),R('tan(45)','tangens van 45°','1'),
    R('cos(90)','cosinus van 90°','0'),R('asin(0,5)','welke hoek heeft sinus 0,5?','30 (graden)'),
    R('log(1000)','logaritme met grondtal 10','3'),R('ln(e)','natuurlijke logaritme','1'),R('logb(2;8)','logaritme met grondtal 2','3'),
    R('sqrt(2)','vierkantswortel','1,4142135624'),R('root(3;27)','derdemachtswortel','3'),
    R('5!','faculteit: 5 × 4 × 3 × 2 × 1','120'),R('nCr(5;2)','combinaties: 2 uit 5 kiezen','10'),R('nPr(5;2)','variaties: 2 uit 5 op volgorde','20'),
    R('200*15%','15 procent van 200','30')]
FAQ=[
("Waarom geeft sin(30) geen 0,5?","Dan staat de rekenmachine op RAD (radialen). In RAD betekent 30 dertig radialen en is sin(30) = −0,988. Kies <b>DEG</b> voor graden: sin(30) = 0,5. Op school werk je bijna altijd in graden."),
("Wat is het verschil tussen DEG en RAD?","Het zijn twee manieren om een hoek te meten. <b>DEG</b> = graden: een rondje is 360°. <b>RAD</b> = radialen: een rondje is 2π ≈ 6,28. 180° is precies π radialen. In RAD geeft sin(pi/2) = 1, net als sin(90) in DEG."),
("Hoe reken je een wortel uit?","Vierkantswortel: sqrt(2) of de knop √, uitkomst 1,4142135624. Andere wortels: root(n;x), dus root(3;27) = 3 (derdemachtswortel). Je kunt ook een macht gebruiken: 27^(1/3) = 3."),
("Hoe werkt log en ln?","log is de logaritme met grondtal 10: log(1000) = 3, want 10³ = 1000. ln gebruikt grondtal e (≈ 2,718): ln(e) = 1. Voor een ander grondtal typ je logb(grondtal;getal): logb(2;8) = 3, want 2³ = 8."),
("Waarom is −2^2 gelijk aan −4?","De macht gaat vóór het minteken, net als in de wiskunde: −2² = −(2 × 2) = −4. Wil je min twee in het kwadraat, zet dan haakjes: (−2)^2 = 4."),
("Waarom geeft tan(90) geen uitkomst?","De tangens van 90° bestaat niet: tan = sin ÷ cos en cos(90°) = 0, en door 0 delen kan niet. De rekenmachine toont dan een streepje (—)."),
("Typ ik een komma of een punt?","Allebei mag: 1,5 en 1.5 zijn hetzelfde. Bij functies met twee getallen scheid je die met een puntkomma, bijvoorbeeld root(3;27) of nCr(5;2)."),
("Hoe bereken je een faculteit?","Typ het getal en dan ! : 5! = 5 × 4 × 3 × 2 × 1 = 120. Dat werkt alleen voor hele getallen van 0 en hoger (0! = 1)."),
]
art='''<h2 id="ex">Voorbeelden</h2>
<div id="examples">'''+table(['Typ','Betekent','Uitkomst','Waarom'],EX)+'''</div>
<p class="note">Alle uitkomsten zijn op '''+CHK+''' in deze rekenmachine ingetoetst (stand DEG).</p>
<h2 id="functies">Functies en wat ze doen</h2>
'''+table(['Typ','Wat het is','Uitkomst'],FN)+'''
<h2 id="volgorde">In welke volgorde rekent de rekenmachine?</h2>
<p><b>Eerst een voorbeeld:</b> 2^10 + sin(30). De rekenmachine rekent eerst 2^10 = 1.024 en sin(30) = 0,5 uit. Daarna telt hij op: <b>1.024,5</b>.</p>
<ol><li><b>Haakjes</b> eerst.</li>
<li><b>Functies</b> (sin, log, sqrt…) en <b>faculteit</b> (!) en <b>procent</b> (%).</li>
<li><b>Machten</b> (^), van rechts naar links: 2^3^2 = 2^9 = 512.</li>
<li><b>Keer en delen</b> (× ÷), van links naar rechts.</li>
<li><b>Plus en min</b> (+ −), van links naar rechts.</li></ol>
<p>Ezelsbruggetje uit de les: <b>Meneer Van Dale Wacht Op Antwoord</b> – Machtsverheffen, Vermenigvuldigen, Delen, Worteltrekken, Optellen, Aftrekken. Haakjes gaan altijd voor.</p>
<h2 id="uitleg">Handig om te weten</h2>
<ul><li><b>Goniometrie</b> = rekenen met hoeken (sin, cos, tan). Kies vooraf <b>DEG</b> (graden) of <b>RAD</b> (radialen).</li>
<li><b>asin, acos, atan</b> rekenen terug: van een verhouding naar een hoek. asin(0,5) = 30°.</li>
<li><b>π en e</b> zitten op de knoppen. Typ 2pi voor 2 × π; een ×-teken mag je weglaten voor haakjes, π, e en functies.</li>
<li><b>%</b> deelt door 100: 15% = 0,15. Dus 200*15% = 30.</li>
<li><b>Grote getallen</b> typ je met e: 1e3 = 1.000. Heel grote of kleine uitkomsten verschijnen ook zo, bijvoorbeeld 1e+15.</li>
<li><b>Geschiedenis.</b> Druk op = of Enter om een som te bewaren. Klik op een regel om hem terug te halen. De lijst blijft alleen in je eigen browser.</li></ul>
<h3>Veelgemaakte fouten</h3>
<ul><li><b>Verkeerde hoekstand.</b> sin(30) = −0,988 betekent: je staat op RAD.</li>
<li><b>Haakje vergeten.</b> sqrt(16)+9 = 13, maar sqrt(16+9) = 5.</li>
<li><b>Minteken en macht.</b> −2^2 = −4; gebruik (−2)^2 voor 4.</li>
<li><b>Delen door 0</b> en de wortel van een negatief getal geven een streepje (—).</li></ul>
<h2 id="faq" style="margin-top:22px">Veelgestelde vragen</h2>'''+''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in FAQ)+'''
<p class="note">Gecontroleerd op '''+CHK+'''. Rekenregels en definities uit de schoolwiskunde; alle voorbeelden ingetoetst in deze rekenmachine.</p>'''
out=build(P,'Wetenschappelijke rekenmachine online – sin, cos, tan, log, wortel',
 'Gratis wetenschappelijke rekenmachine: sin, cos, tan in graden of radialen, log en ln, wortels, machten en faculteit. Met voorbeelden en rekenvolgorde.',
 art,FAQ)
add_top(out,[('Door','Hong Life Rekenhulpen'),('Gecontroleerd',CHK),('Methode','ingetoetst in deze rekenmachine')],
 [('form','Rekenmachine'),('ex','Voorbeelden'),('functies','Functies'),('volgorde','Rekenvolgorde'),('uitleg','Handig om te weten'),('faq','Veelgestelde vragen')],'Op deze pagina')
print(out)
