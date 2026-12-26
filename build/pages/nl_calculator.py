import sys; sys.path.insert(0,'/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
P='/nl/calculator.html'
R=lambda *a:list(a)
ex_basic=[R('2 + 3 × 4','2 + 3 × 4 =','14','Eerst 3 × 4 = 12, dan 2 + 12'),
          R('10 − 4 − 3','10 − 4 − 3 =','3','Van links naar rechts: 6 − 3'),
          R('8 ÷ 2 × 4','8 ÷ 2 × 4 =','16','Van links naar rechts: 4 × 4'),
          R('0,1 + 0,2','0,1 + 0,2 =','0,3','Afrondingsfoutje wordt weggewerkt'),
          R('7 ÷ 3','7 ÷ 3 =','2,3333333333','Tot 10 decimalen'),
          R('2 × 3, nog een keer ×3','2 × 3 = =','18','Elke extra = herhaalt de laatste bewerking')]
ex_pct=[R('Plus 10%','50 + 10 %  =','55','50 + (10% van 50)'),
        R('Korting 25%','80 − 25 %  =','60','80 − 20'),
        R('15% van een bedrag','200 × 15 %  =','30','200 × 0,15'),
        R('Btw 21% erbij','100 + 21 %  =','121','100 + 21'),
        R('Btw 21% eraf (terugrekenen)','121 ÷ 1,21 =','100','Niet 121 − 21%!'),
        R('Btw 9% erbij','45 + 9 %  =','49,05','45 + 4,05'),
        R('Korting 15% op € 1.200','1200 − 15 %  =','1.020','1.200 − 180')]
FAQ=[
("Hoe reken je btw uit met de rekenmachine?","Btw erbij: typ het bedrag zonder btw, dan <b>+ 21 %</b> en <b>=</b>. € 100 wordt € 121. Btw eraf: deel het bedrag met btw door <b>1,21</b>. € 121 ÷ 1,21 = € 100. Voor het verlaagde tarief gebruik je 9 % en 1,09."),
("Waarom is 121 − 21% geen 100?","Omdat 21% van 121 meer is dan 21% van 100. 121 − 21% = 121 − 25,41 = 95,59. Om terug te rekenen naar het bedrag zonder btw deel je door 1,21."),
("Waarom geeft 2 + 3 × 4 als uitkomst 14 en niet 20?","Deze rekenmachine volgt de rekenregels: vermenigvuldigen en delen gaan vóór optellen en aftrekken. Dus eerst 3 × 4 = 12, dan 2 + 12 = 14. Een simpele zakrekenmachine rekent stap voor stap en geeft 20."),
("Hoe werkt de %-toets?","Na + of − rekent de %-toets met het getal ervoor: 50 + 10 % = 55. Na × of ÷ wordt het percentage een kommagetal: 200 × 15 % = 200 × 0,15 = 30. Zo werkt het ook op de rekenmachine van je telefoon."),
("Kan ik mijn toetsenbord gebruiken?","Ja. Cijfers, + − * /, komma of punt, Enter (=), Backspace (⌫), Esc (AC) en % werken allemaal."),
("Wordt mijn geschiedenis bewaard?","De laatste 30 berekeningen blijven alleen in je eigen browser staan, niet bij ons. Klik op een regel om de uitkomst verder te gebruiken, of wis alles met de knop onder de lijst."),
("Wat gebeurt er als ik door 0 deel?","Delen door nul kan niet. De rekenmachine laat dan een streepje (—) zien. Druk op AC om opnieuw te beginnen."),
]
art='''<h2 id="regels">Rekenregels: wat gaat voor?</h2>
<p>Deze rekenmachine rekent zoals je op school leert. Ezelsbruggetje: <b>Meneer Van Dale Wacht Op Antwoord</b> (Machtsverheffen, Vermenigvuldigen, Delen, Worteltrekken, Optellen, Aftrekken).</p>
<ul><li><b>× en ÷ gaan vóór + en −.</b> 2 + 3 × 4 = 2 + 12 = 14.</li>
<li><b>× en ÷ zijn even sterk.</b> Dan reken je van links naar rechts: 8 ÷ 2 × 4 = 4 × 4 = 16.</li>
<li><b>+ en − zijn ook even sterk.</b> Ook hier van links naar rechts: 10 − 4 − 3 = 3.</li>
<li>Haakjes zitten niet op deze rekenmachine. Reken het deel tussen haakjes eerst uit en klik daarna in de geschiedenis op die uitkomst om verder te rekenen.</li></ul>
<h2 id="ex">Voorbeelden</h2>
<div id="examples">'''+table(['Som','Toetsen','Uitkomst','Waarom'],ex_basic)+'''</div>
<p class="note">Alle uitkomsten zijn op 4 december 2026 met deze rekenmachine ingetoetst.</p>
<h2 id="procent">Procenten en btw</h2>
<p>In Nederland is het algemene btw-tarief <b>21%</b> en het verlaagde tarief <b>9%</b>. Sinds 1 januari 2026 valt een hotelovernachting (logies) onder 21%; een los ontbijt blijft 9%.</p>
'''+table(['Wat wil je weten?','Toetsen','Uitkomst','Uitleg'],ex_pct)+'''
<h2 id="toetsen">Wat doet elke toets?</h2>
'''+table(['Toets','Wat hij doet','Toetsenbord'],[R('AC','Alles wissen en opnieuw beginnen','Esc'),R('⌫','Laatste cijfer weghalen','Backspace'),
R('%','Percentage: na + of − van het getal ervoor, anders ÷ 100','%'),R('±','Plus wordt min en andersom','—'),R('÷ × − +','Delen, keer, min, plus','/ * - +'),
R(',','Kommagetal typen','komma of punt'),R('=','Uitkomst; nog eens drukken herhaalt de laatste stap','Enter')])+'''
<h2 id="uitleg">Handig om te weten</h2>
<ul><li><b>Komma, geen punt.</b> In Nederland schrijf je 2,5 voor tweeënhalf en 1.000 voor duizend. Zo laat de rekenmachine het ook zien.</li>
<li><b>Percentage</b> betekent “per honderd”. 15% is 15 van de 100, dus 0,15 als kommagetal.</li>
<li><b>Korting en btw</b> reken je het snelst met de %-toets na + of −. Terugrekenen doe je altijd met delen (÷ 1,21).</li>
<li><b>Afronden.</b> De rekenmachine rekent tot 12 cijfers nauwkeurig en toont maximaal 10 decimalen. Bedragen rond je zelf af op centen.</li>
<li><b>Grote of kleine getallen</b> boven 1 biljard of onder 0,0000001 verschijnen als machten van tien, bijvoorbeeld 1e+15.</li></ul>
<h2 id="faq" style="margin-top:22px">Veelgestelde vragen</h2>'''+''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in FAQ)+'''
<p class="note">Bron btw-tarieven (gecontroleerd 4 december 2026): <a href="https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/berichten/nieuws/btw-logies" rel="nofollow">Belastingdienst – btw-tarief logies 21% vanaf 1 januari 2026, verlaagd tarief 9%</a>. Voorbeelden ingetoetst met deze rekenmachine.</p>'''
out=build(P,'Rekenmachine online – met procenttoets, btw en rekenregels (2026)',
 'Gratis online rekenmachine met %-toets en geschiedenis. Reken btw (21% en 9%) erbij of eraf, korting en procenten uit. Met voorbeelden en de rekenregels.',
 art,FAQ)
add_top(out,[('Door','Hong Life Rekenhulpen'),('Gecontroleerd','4 december 2026'),('Bron btw','Belastingdienst')],
 [('form','Rekenmachine'),('regels','Rekenregels'),('ex','Voorbeelden'),('procent','Procenten en btw'),('toetsen','Wat doet elke toets?'),('uitleg','Handig om te weten'),('faq','Veelgestelde vragen')],'Op deze pagina')
print(out)
