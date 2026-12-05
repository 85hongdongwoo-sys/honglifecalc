import sys,re; sys.path.insert(0,'/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
P='/pl/percentage-calculator.html'
CHK='1 grudnia 2026'
S='/tmp/hl_orig'+P
orig=open(S,encoding='utf-8').read()
form0=re.search(r'<form class="card" id="form".*?</form>',orig,re.S).group(0)
form=form0.replace('</form>','<div class="pr"><h3>VAT: netto ↔ brutto</h3><div class="row2"><span>Kwota</span><input id="a5" inputmode="decimal" value="1000"><span>Stawka VAT %</span><input id="b5" inputmode="decimal" value="23" style="max-width:90px"></div><small class="f">Stawki w Polsce: 23%, 8%, 5% lub 0%.</small></div></form>')
calc='''function calc(){const r=[],M=x=>F(Math.round(+(x*100).toPrecision(12))/100);
  const a1=P($('a1').value),b1=P($('b1').value);if(isFinite(a1)&&isFinite(b1))r.push([F(a1)+'% '+L.of+' '+F(b1),F(b1*a1/100),'t']);
  const a2=P($('a2').value),b2=P($('b2').value);if(isFinite(a2)&&isFinite(b2)&&b2)r.push([F(a2)+' / '+F(b2),F(a2/b2*100)+'%','t']);
  const a3=P($('a3').value),b3=P($('b3').value);if(isFinite(a3)&&isFinite(b3)&&a3){const c=(b3-a3)/Math.abs(a3)*100;r.push([F(a3)+' → '+F(b3),(c>0?'+':'')+F(c)+'% ('+(c>=0?L.up:L.down)+')','t'])}
  const a4=P($('a4').value),b4=P($('b4').value);if(isFinite(a4)&&isFinite(b4)){r.push([L.final,M(a4*(1-b4/100)),'t']);r.push([L.saved,M(a4*b4/100)])}
  const a5=P(($('a5')||{}).value),b5=P(($('b5')||{}).value);if(isFinite(a5)&&isFinite(b5)&&b5>-100){r.push(['Netto '+F(a5)+' + VAT '+F(b5)+'% = brutto',M(a5*(1+b5/100)),'t']);r.push(['VAT do doliczenia',M(a5*b5/100)]);r.push(['Brutto '+F(a5)+' → netto',M(a5/(1+b5/100))]);r.push(['VAT zawarty w kwocie brutto',M(a5-a5/(1+b5/100))])}
  return big(L.res,r.length?r[0][1]:'—',r.length?r[0][0]:'')+kv(r)}'''
def f(x):
    x=round(x,2); s=f"{x:,.2f}".replace(',',' ').replace('.',',')
    return s[:-3] if s.endswith(',00') else s
EX=[('Ile to jest 20% z 150?','150 × 20 ÷ 100',f(150*20/100)),
('Jakim procentem liczby 180 jest 45?','45 ÷ 180 × 100',f(45/180*100)+'%'),
('O ile procent wzrosła pensja z 4 500 zł do 5 200 zł?','(5 200 − 4 500) ÷ 4 500 × 100','+'+f((5200-4500)/4500*100)+'%'),
('Cena 249,99 zł z rabatem 30%','249,99 × (1 − 0,30)',f(249.99*0.7)+' zł'),
('1 000 zł netto + VAT 23%','1 000 × 1,23',f(1000*1.23)+' zł brutto'),
('1 230 zł brutto (VAT 23%) – ile netto?','1 230 ÷ 1,23',f(1230/1.23)+' zł netto'),
('Bilet 54 zł brutto z VAT 8% – ile to VAT?','54 − 54 ÷ 1,08',f(54-54/1.08)+' zł')]
for e in EX: print(e)
FAQ=[
("Jak obliczyć procent z liczby?","Pomnóż liczbę przez procent i podziel przez 100. Przykład: 20% z 150 to 150 × 20 ÷ 100 = 30."),
("Jak obliczyć, jakim procentem jednej liczby jest druga?","Podziel pierwszą liczbę przez drugą i pomnóż przez 100. Przykład: 45 z 180 to 45 ÷ 180 × 100 = 25%."),
("Jak obliczyć o ile procent coś wzrosło?","Odejmij starą wartość od nowej, podziel przez starą i pomnóż przez 100. Pensja z 4 500 zł na 5 200 zł to (5 200 − 4 500) ÷ 4 500 × 100 = 15,56% podwyżki."),
("Jak obliczyć cenę brutto z netto?","Pomnóż kwotę netto przez 1,23 przy stawce 23% (1,08 przy 8%, 1,05 przy 5%). 1 000 zł netto to 1 230 zł brutto."),
("Jak obliczyć netto z brutto?","Podziel kwotę brutto przez 1,23 (przy VAT 23%). 1 230 zł brutto to 1 000 zł netto. Nie odejmuj 23% od brutto: 1 230 − 23% = 947,10 zł, a to błędny wynik."),
("Czy +20%, a potem −20% daje to samo?","Nie. 100 → 120 → 96. Spadek liczy się od większej kwoty, więc na końcu jest o 4% mniej."),
("Co to jest punkt procentowy?","To różnica między dwoma procentami. Gdy oprocentowanie rośnie z 5% do 6%, wzrosło o 1 punkt procentowy, czyli o 20% względnie.")]
art='''<h2 id="przyklady">Przykłady z wynikami</h2>
<div id="examples">'''+table(['Pytanie','Działanie','Wynik'],[list(e) for e in EX])+'''</div>
<p class="note">Wyniki policzone wzorami tego kalkulatora, zaokrąglone do 2 miejsc po przecinku.</p>
<h2 id="vat">Stawki VAT w Polsce</h2>
'''+table(['Stawka','Kiedy','Z netto na brutto','Z brutto na netto'],[
['23%','Stawka podstawowa – większość towarów i usług','× 1,23','÷ 1,23'],
['8%','Stawka obniżona – wybrane towary i usługi','× 1,08','÷ 1,08'],
['5%','Stawka obniżona – towary z załącznika nr 10 do ustawy o VAT','× 1,05','÷ 1,05'],
['0%','Np. eksport towarów i wewnątrzwspólnotowa dostawa','× 1','÷ 1']])+'''
<p class="note">Netto to cena bez podatku. Brutto to cena z podatkiem VAT – tyle płaci klient.</p>
<h2 id="jak">Jak liczyć procenty – krok po kroku</h2>
<p><b>Najpierw przykład:</b> ile to 20% z 150? Zamień procent na ułamek: 20 ÷ 100 = 0,2. Pomnóż: 150 × 0,2 = <b>30</b>.</p>
<ul><li><b>A% z B</b> = B × A ÷ 100.</li>
<li><b>Jakim % liczby B jest A</b> = A ÷ B × 100.</li>
<li><b>Zmiana procentowa</b> = (nowa − stara) ÷ stara × 100. Wynik ujemny to spadek.</li>
<li><b>Cena po rabacie</b> = cena × (1 − rabat ÷ 100).</li>
<li><b>Brutto</b> = netto × (1 + VAT ÷ 100). <b>Netto</b> = brutto ÷ (1 + VAT ÷ 100).</li></ul>
<h3>Najczęstsze błędy</h3>
<ul><li><b>Odejmowanie VAT od brutto.</b> VAT liczy się od netto, więc z brutto trzeba dzielić przez 1,23, a nie odejmować 23%.</li>
<li><b>Dodawanie rabatów.</b> 20% i jeszcze 10% to nie 30%, tylko 28%: 0,8 × 0,9 = 0,72.</li>
<li><b>Mylenie procentów z punktami procentowymi.</b> Z 5% na 6% to +1 punkt procentowy, ale +20%.</li></ul>
<h2 id="faq" style="margin-top:22px">Najczęstsze pytania</h2>'''+''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in FAQ)+'''
<p class="note">Źródła (sprawdzone '''+CHK+'''): <a href="https://www.podatki.gov.pl/podatki-firmowe/vat/stawki-i-limity/" rel="nofollow">podatki.gov.pl – Stawki i limity VAT</a>; ustawa z dnia 11 marca 2004 r. o podatku od towarów i usług. Przykłady policzone tym kalkulatorem.</p>'''
out=build(P,'Kalkulator procentowy – procent z liczby, zmiana %, rabat i VAT',
 'Oblicz procent z liczby, jakim procentem jest liczba, zmianę procentową, cenę po rabacie i VAT netto/brutto (23%, 8%, 5%). Przykłady krok po kroku.',
 art,FAQ,form=form,calc=calc)
add_top(out,[('Autor','Kalkulatory Hong Life'),('Sprawdzono',CHK),('Źródła','podatki.gov.pl')],
 [('form','Kalkulator'),('przyklady','Przykłady'),('vat','Stawki VAT'),('jak','Jak liczyć'),('faq','Pytania')],'Na tej stronie')
print(out)
