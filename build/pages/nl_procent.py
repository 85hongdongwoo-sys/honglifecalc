import sys,re; sys.path.insert(0,'/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
P='/nl/percentage-calculator.html'
CHK='6 december 2026'
S='/tmp/hl_orig'+P
orig=open(S,encoding='utf-8').read()
form0=re.search(r'<form class="card" id="form".*?</form>',orig,re.S).group(0)
form=(form0.replace('value="59.90"','value="59,95"')
      .replace('</form>','<div class="pr"><h3>Btw: exclusief ↔ inclusief</h3><div class="row2"><span>Bedrag</span><input id="a5" inputmode="decimal" value="100"><span>Btw %</span><input id="b5" inputmode="decimal" value="21" style="max-width:90px"></div><small class="f">Btw-tarieven in Nederland: 21% (algemeen), 9% (verlaagd) of 0%.</small></div></form>'))
# Q(): '3.500' and '1.250.000' are thousands in Dutch (this page has no keypad that types '2.125')
calc='''function calc(){const r=[],M=x=>F(Math.round(+(x*100).toPrecision(12))/100),Q=s=>{const t=String(s).trim().replace(/[\\s\\u00a0\\u202f]/g,'');return P(/^-?\\d{1,3}(\\.\\d{3})+(,\\d*)?$/.test(t)?t.replace(/\\./g,''):t)};
  const a1=Q($('a1').value),b1=Q($('b1').value);if(isFinite(a1)&&isFinite(b1))r.push([F(a1)+'% '+L.of+' '+F(b1),F(b1*a1/100),'t']);
  const a2=Q($('a2').value),b2=Q($('b2').value);if(isFinite(a2)&&isFinite(b2)&&b2)r.push([F(a2)+' / '+F(b2),F(a2/b2*100)+'%','t']);
  const a3=Q($('a3').value),b3=Q($('b3').value);if(isFinite(a3)&&isFinite(b3)&&a3){const c=(b3-a3)/Math.abs(a3)*100;r.push([F(a3)+' → '+F(b3),(c>0?'+':'')+F(c)+'% ('+(c>=0?L.up:L.down)+')','t'])}
  const a4=Q($('a4').value),b4=Q($('b4').value);if(isFinite(a4)&&isFinite(b4)){r.push([L.final,M(a4*(1-b4/100)),'t']);r.push([L.saved,M(a4*b4/100)])}
  const a5=Q(($('a5')||{}).value),b5=Q(($('b5')||{}).value);if(isFinite(a5)&&isFinite(b5)&&b5>-100){r.push(['Excl. '+F(a5)+' + '+F(b5)+'% btw = incl.',M(a5*(1+b5/100)),'t']);r.push(['Btw erbovenop',M(a5*b5/100)]);r.push(['Incl. '+F(a5)+' → excl. btw',M(a5/(1+b5/100))]);r.push(['Btw in het bedrag incl.',M(a5-a5/(1+b5/100))])}
  return big(L.res,r.length?r[0][1]:'—',r.length?r[0][0]:'')+kv(r)}'''
def f(x,d=2):
    x=round(x+1e-9,d); s=f"{x:,.{d}f}".replace(',','X').replace('.',',').replace('X','.')
    return s[:-3] if s.endswith(',00') else s
EX=[('Hoeveel is 20% van 150?','150 × 20 : 100',f(150*20/100)),
('Hoeveel procent is 45 van 180?','45 : 180 × 100',f(45/180*100)+'%'),
('Salaris gaat van € 3.200 naar € 3.400 – hoeveel procent erbij?','(3.400 − 3.200) : 3.200 × 100','+'+f((3400-3200)/3200*100)+'%'),
('€ 59,95 met 25% korting','59,95 × (1 − 0,25)','€ '+f(59.95*0.75)),
('€ 1.000 exclusief btw + 21%','1.000 × 1,21','€ '+f(1000*1.21)+' incl.'),
('€ 121 inclusief 21% btw – hoeveel exclusief?','121 : 1,21','€ '+f(121/1.21)+' excl.'),
('Boodschappen € 2,18 incl. 9% – hoeveel btw zit erin?','2,18 − 2,18 : 1,09','€ '+f(2.18-2.18/1.09)),
('Hotelnacht € 120 excl. btw (21% sinds 2026)','120 × 1,21','€ '+f(120*1.21)+' incl.')]
for e in EX: print(e)
FAQ=[
("Hoe bereken je een percentage van een getal?","Vermenigvuldig het getal met het percentage en deel door 100. Voorbeeld: 20% van 150 = 150 × 20 : 100 = 30. Sneller: 20% is 0,2, dus 150 × 0,2 = 30."),
("Hoe reken je uit hoeveel procent iets is?","Deel het deel door het geheel en doe keer 100. 45 van 180 = 45 : 180 × 100 = 25%."),
("Hoe bereken je een procentuele stijging?","Nieuw min oud, gedeeld door oud, keer 100. Salaris van € 3.200 naar € 3.400: 200 : 3.200 × 100 = 6,25% erbij."),
("Hoe reken je van exclusief naar inclusief btw?","Bij 21% btw doe je het bedrag keer 1,21, bij 9% keer 1,09. € 1.000 exclusief is € 1.210 inclusief 21% btw."),
("Hoe haal je de btw van een bedrag af?","Deel het bedrag inclusief btw door 1,21 (of door 1,09 bij 9%). € 121 inclusief is € 100 exclusief; de btw is € 21. Niet 21% van € 121 aftrekken: dat geeft € 95,59 en dat is fout."),
("Welke btw-tarieven zijn er in Nederland?","21% is het algemene tarief. 9% geldt onder meer voor voedingsmiddelen, water, geneesmiddelen, boeken en tijdschriften, de kapper, fietsreparatie, personenvervoer en eten in de horeca. 0% geldt vooral voor levering naar het buitenland. Hotelovernachtingen (logies) vallen sinds 1 januari 2026 onder 21%; een los ontbijt blijft 9%."),
("Is +20% en daarna −20% weer het begingetal?","Nee: 100 → 120 → 96. De daling wordt berekend over het grotere getal 120, dus je houdt 4% minder over."),
("Wat is het verschil tussen procent en procentpunt?","Een procentpunt is het verschil tussen twee percentages. Gaat de rente van 2% naar 3%, dan stijgt die met 1 procentpunt – maar met 50% ten opzichte van de oude rente.")]
art='''<h2 id="voorbeelden">Voorbeelden met uitkomst</h2>
<div id="examples">'''+table(['Vraag','Berekening','Uitkomst'],[list(e) for e in EX])+'''</div>
<p class="note">Berekend met de formules van deze rekenhulp, afgerond op 2 decimalen.</p>
<h2 id="btw">Btw in Nederland</h2>
<p><b>Btw</b> (omzetbelasting) is de belasting die in de prijs zit. <b>Exclusief</b> is de prijs zonder btw, <b>inclusief</b> is de prijs met btw – dat betaal je in de winkel.</p>
'''+table(['Tarief','Waarvoor (voorbeelden)','Excl. → incl.','Incl. → excl.'],[
['21%','Algemeen tarief – de meeste goederen en diensten. Sinds 1 januari 2026 ook hotelovernachtingen (logies).','× 1,21',': 1,21'],
['9%','Verlaagd tarief – voedingsmiddelen, water, geneesmiddelen, boeken en tijdschriften, kunst en antiek; diensten zoals de kapper, fietsreparatie, personenvervoer, eten in de horeca, toegang tot cultuur en sport','× 1,09',': 1,09'],
['0%','Vooral levering van goederen naar het buitenland en grensoverschrijdend vervoer','× 1',': 1']])+'''
<p class="note">Twijfel je welk tarief geldt? Kijk bij de Belastingdienst (bronnen onderaan).</p>
<h2 id="uitleg">Procenten berekenen – stap voor stap</h2>
<p><b>Eerst een voorbeeld:</b> hoeveel is 20% van 150? 20% betekent 20 van de 100, dus 0,2. Dan 150 × 0,2 = <b>30</b>.</p>
<ul><li><b>Percentage van een getal</b> = getal × percentage : 100.</li>
<li><b>Hoeveel procent</b> = deel : geheel × 100.</li>
<li><b>Het geheel terugvinden</b> = deel : percentage × 100. Voorbeeld: 30 is 20% van 30 : 20 × 100 = 150.</li>
<li><b>Verandering in %</b> = (nieuw − oud) : oud × 100. Een min betekent een daling.</li>
<li><b>Prijs na korting</b> = prijs × (1 − korting : 100).</li>
<li><b>Inclusief btw</b> = exclusief × (1 + btw : 100). <b>Exclusief btw</b> = inclusief : (1 + btw : 100).</li></ul>
<h3>Veelgemaakte fouten</h3>
<ul><li><b>21% van het bedrag inclusief btw aftrekken.</b> De btw wordt over het bedrag exclusief berekend. Van inclusief naar exclusief kom je alleen met „: 1,21”.</li>
<li><b>Kortingen optellen.</b> 20% en daarna nog 10% korting is geen 30%, maar 28%: 0,8 × 0,9 = 0,72.</li>
<li><b>Procent en procentpunt door elkaar halen.</b> Van 2% naar 3% is +1 procentpunt, maar +50%.</li>
<li><b>Komma en punt.</b> Typ decimalen met een komma (59,95). Een punt als duizendtal mag: 3.500 is drieduizendvijfhonderd.</li></ul>
<h2 id="faq" style="margin-top:22px">Veelgestelde vragen</h2>'''+''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in FAQ)+'''
<p class="note">Bronnen (gecontroleerd op '''+CHK+'''): <a href="https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/tarieven_en_vrijstellingen/" rel="nofollow">Belastingdienst – Tarieven en vrijstellingen</a>; <a href="https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/tarieven_en_vrijstellingen/goederen_9_btw" rel="nofollow">Goederen met 9% btw</a>; <a href="https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/tarieven_en_vrijstellingen/diensten_9_btw" rel="nofollow">Diensten met 9% btw</a>; <a href="https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/berichten/nieuws/btw-logies" rel="nofollow">Vanaf 1 januari 2026: btw-tarief logies 21%</a>. Voorbeelden berekend met deze rekenhulp.</p>'''
out=build(P,'Procenten berekenen – percentage, korting en btw (21% en 9%) 2026',
 'Procenten berekenen: percentage van een getal, hoeveel procent, procentuele stijging, korting en btw exclusief/inclusief met 21% en 9%. Met voorbeelden.',
 art,FAQ,form=form,calc=calc)
add_top(out,[('Door','Hong Life Rekenhulpen'),('Gecontroleerd',CHK),('Bron','Belastingdienst')],
 [('form','Rekenhulp'),('voorbeelden','Voorbeelden'),('btw','Btw in Nederland'),('uitleg','Stap voor stap'),('faq','Veelgestelde vragen')],'Op deze pagina')
print(out)
