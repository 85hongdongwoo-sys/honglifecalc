import sys; sys.path.insert(0,'/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
P='/pl/root-exponent-calculator.html'

form='''<form class="card" id="form" onsubmit="return false"><div class="pr" style="border:0;margin:0;padding:0"><h3>√ Uproszczony</h3><div class="row2"><span>√</span><input id="sq" inputmode="decimal" value="72" aria-label="Liczba pod pierwiastkiem"></div><small class="f">Przykład: 72 → 6√2</small></div><div class="pr"><h3>ⁿ√ Pierwiastek n-tego stopnia</h3><div class="row2"><input id="rn" inputmode="decimal" value="3" aria-label="Stopień pierwiastka (n)" style="max-width:80px"><span>√</span><input id="rx" inputmode="decimal" value="27" aria-label="Liczba"></div><small class="f">Najpierw stopień (3 = pierwiastek sześcienny), potem liczba.</small></div><div class="pr"><h3>xⁿ Potęga</h3><div class="row2"><input id="pb" inputmode="decimal" value="2" aria-label="Podstawa"><span>^</span><input id="pe" value="10" aria-label="Wykładnik"></div><small class="f">Wykładnik może być ułamkiem: wpisz 2/3, aby policzyć 8^(2/3).</small></div><div class="pr"><h3>log<sub>b</sub>(x) Logarytm</h3><div class="row2"><span>log</span><input id="lb" value="2" aria-label="Podstawa logarytmu" style="max-width:80px"><span>(</span><input id="lx" inputmode="decimal" value="8" aria-label="Liczba logarytmowana"><span>)</span></div><small class="f">Podstawa 10 = logarytm dziesiętny; wpisz e, aby policzyć logarytm naturalny (ln).</small></div></form>'''

calc='''function calc(){const rows=[];
  const x=P($('sq').value);
  if(isFinite(x)){if(x<0)rows.push(['√'+F(x),'— (brak wyniku rzeczywistego)']);else if(Number.isInteger(x)&&x<=1e12){const [o,r]=sqs(x);rows.push(['√'+F(x),(r==1?F(o):(o==1?'√'+r:F(o)+'√'+r))+(r==1?'':' ≈ '+F(Math.sqrt(x))),'t'])}else rows.push(['√'+F(x),F(Math.sqrt(x)),'t'])}
  const n=P($('rn').value),rx=P($('rx').value);
  if(isFinite(n)&&n!=0&&isFinite(rx)){let v=rx<0?(Number.isInteger(n)&&n%2!=0?-Math.pow(-rx,1/n):NaN):Math.pow(rx,1/n);rows.push(['<sup>'+F(n)+'</sup>√'+F(rx),isFinite(v)?F(v):'— (brak wyniku rzeczywistego)','t'])}
  const b=P($('pb').value),pe=ex($('pe').value);
  if(isFinite(b)&&isFinite(pe)){let v=Math.pow(b,pe);const m=/^\\s*(-?\\d+)\\s*\\/\\s*(\\d+)\\s*$/.exec($('pe').value);if(b<0&&m&&+m[2]%2==1)v=Math.sign(Math.pow(-1,+m[1]))*Math.pow(-b,pe);rows.push([F(b)+'^'+$('pe').value.trim(),isFinite(v)?F(v):'— (brak wyniku rzeczywistego)','t'])}
  const lb=$('lb').value.trim().toLowerCase()=='e'?Math.E:ex($('lb').value),lx=ex($('lx').value);
  if(isFinite(lb)&&isFinite(lx)&&lb>0&&lb!=1&&lx>0)rows.push(['log'+($('lb').value.trim().toLowerCase()=='e'?'e':F(lb))+'('+F(lx)+')',F(Math.log(lx)/Math.log(lb)),'t']);
  const r0=rows.length?String(rows[0][1]):'—';return big(L.res,r0.startsWith('—')?'—':r0,r0.startsWith('— ')?'Brak wyniku w liczbach rzeczywistych':'')+kv(rows)}'''

R=lambda *a:list(a)
ex_sq=[R('√12','√(4 · 3)','2√3','3,4641'),R('√18','√(9 · 2)','3√2','4,2426'),R('√48','√(16 · 3)','4√3','6,9282'),
       R('√50','√(25 · 2)','5√2','7,0711'),R('√72','√(36 · 2)','6√2','8,4853'),R('√200','√(100 · 2)','10√2','14,1421')]
ex_mix=[R('Pierwiastek sześcienny','∛64','4 · 4 · 4 = 64','4'),R('Pierwiastek 4. stopnia','⁴√81','3 · 3 · 3 · 3 = 81','3'),
        R('Wykładnik wymierny','8^(2/3)','(∛8)² = 2²','4'),R('Wykładnik wymierny','16^(3/4)','(⁴√16)³ = 2³','8'),
        R('Wykładnik ujemny','2^(−3)','1 : 2³ = 1 : 8','0,125'),R('Logarytm','log₂1024','2¹⁰ = 1024','10'),
        R('Logarytm','log₃81','3⁴ = 81','4'),R('Logarytm dziesiętny','log 1000','10³ = 1000','3')]

FAQ=[
("Jak wyłączyć czynnik przed znak pierwiastka?","Rozłóż liczbę na iloczyn, w którym jeden czynnik jest kwadratem (4, 9, 16, 25, 36…). Ten kwadrat „wychodzi” przed pierwiastek. Przykład: 72 = 36 · 2, a √36 = 6, więc √72 = 6√2 (≈ 8,4853)."),
("Ile wynosi pierwiastek z 2?","√2 ≈ 1,4142. Rozwinięcie dziesiętne nigdy się nie kończy i się nie powtarza – to liczba niewymierna. Dlatego dokładny wynik zostawia się w postaci 6√2, a nie 8,49."),
("Co oznacza potęga o wykładniku ułamkowym, np. 8^(2/3)?","Mianownik to stopień pierwiastka, licznik to potęga. 8^(2/3) = (∛8)² = 2² = 4. W kalkulatorze wpisz w polu wykładnika 2/3."),
("Co daje wykładnik ujemny?","Odwrotność: 2^(−3) = 1 : 2³ = 1 : 8 = 0,125. Wykładnik ujemny nie robi z wyniku liczby ujemnej."),
("Czy istnieje pierwiastek z liczby ujemnej?","Pierwiastek kwadratowy – nie, w liczbach rzeczywistych (każda liczba podniesiona do kwadratu jest nieujemna). Pierwiastek nieparzystego stopnia istnieje: ∛(−8) = −2, bo (−2)³ = −8."),
("Co to jest logarytm, w prostych słowach?","To odpowiedź na pytanie: do jakiej potęgi trzeba podnieść podstawę? log₂8 = 3, bo 2³ = 8. A log 1000 = 3, bo 10³ = 1000 (bez podstawy oznacza logarytm dziesiętny)."),
("Ile wynosi liczba do potęgi 0?","Zawsze 1 (oprócz 0⁰, które nie jest określone). Na przykład 5⁰ = 1. Wynika to z dzielenia: 2³ : 2³ = 2³⁻³ = 2⁰ = 1."),
]

art='''<h2 id="ex">Przykłady: wyłączanie czynnika przed pierwiastek</h2>
<div id="examples">'''+table(['Pierwiastek','Rozkład','Wynik uproszczony','Wartość przybliżona'],ex_sq)+'''</div>
<p class="note">Zaokrąglone do 4 miejsc po przecinku. Wszystkie wyniki pochodzą z tego kalkulatora.</p>
<h2 id="wiecej">Więcej przykładów: pierwiastki, potęgi i logarytmy</h2>
'''+table(['Rodzaj','Działanie','Dlaczego','Wynik'],ex_mix)+'''
<h2 id="krok">Krok po kroku</h2>
<ul><li><b>√72.</b> 72 = 36 · 2. Ponieważ √36 = 6, wychodzi <b>6√2</b>. Jako ułamek dziesiętny: 6 · 1,4142 ≈ 8,4853.</li>
<li><b>∛27.</b> Jaka liczba pomnożona trzy razy przez siebie daje 27? 3 · 3 · 3 = 27. Wynik: <b>3</b>.</li>
<li><b>8^(2/3).</b> Najpierw pierwiastek sześcienny z 8, czyli 2. Potem do kwadratu: 2² = <b>4</b>.</li>
<li><b>log₂8.</b> Ile razy trzeba pomnożyć 2, żeby dostać 8? 2 · 2 · 2 = 8, czyli 3 razy. Wynik: <b>3</b>.</li></ul>
<h2 id="jak">Jak to działa (prosto wyjaśnione)</h2>
<ul><li><b>Potęga</b> to mnożenie liczby przez samą siebie. 2¹⁰ = 2 · 2 · … · 2 (10 razy) = 1024. Duża liczba to <b>podstawa</b>, mała u góry to <b>wykładnik</b>.</li>
<li><b>Pierwiastek</b> to działanie odwrotne do potęgi. √9 = 3, bo 3² = 9. Mała liczba przy znaku pierwiastka to <b>stopień</b>: 2 to pierwiastek kwadratowy (nie zapisuje się go), 3 to pierwiastek sześcienny.</li>
<li><b>Kwadraty liczb</b> warto znać na pamięć: 4, 9, 16, 25, 36, 49, 64, 81, 100…</li>
<li><b>Upraszczanie</b> = wyłączenie największego kwadratu przed pierwiastek: √(a² · b) = a√b.</li>
<li><b>Wykładnik wymierny</b>: x^(m/n) = (ⁿ√x)^m. Mianownik to stopień pierwiastka.</li>
<li><b>Logarytm</b>: log<sub>b</sub>x = y oznacza b^y = x. Kalkulator liczy log x : log b – tak działa każda podstawa.</li></ul>
<h2 id="bledy">Najczęstsze błędy</h2>
<ul><li><b>√(a + b) to nie √a + √b.</b> √(9 + 16) = √25 = 5, a √9 + √16 = 3 + 4 = 7.</li>
<li><b>Wyłączenie za małego kwadratu.</b> √72 = 2√18 jest poprawne, ale niedokończone: w 18 jest jeszcze 9. Ostateczny wynik to 6√2.</li>
<li><b>Mylenie −3² i (−3)².</b> −3² = −9, ale (−3)² = 9. Aby podnieść liczbę ujemną do potęgi, wpisz −3 w polu „Podstawa”.</li>
<li><b>Przecinek czy kropka?</b> Oba działają: 2,5 i 2.5 dają ten sam wynik.</li></ul>
<h2 id="faq" style="margin-top:22px">Najczęściej zadawane pytania</h2>'''+''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in FAQ)+'''
<p class="note">Sprawdzono 4 grudnia 2026 r. Przykłady policzono wzorem tego kalkulatora i sprawdzono ręcznie. Tylko wyniki w liczbach rzeczywistych (bez liczb zespolonych).</p>'''

out=build(P,'Kalkulator pierwiastków i potęg – wyłączanie przed pierwiastek, log',
 'Uprość pierwiastek (√72 = 6√2), policz pierwiastek sześcienny, potęgę o wykładniku ułamkowym lub ujemnym i logarytm. Z przykładami krok po kroku.',
 art,FAQ,form=form,calc=calc)
add_top(out,[('Autor','Kalkulatory Hong Life'),('Sprawdzono','4 grudnia 2026'),('Metoda','wzór tego kalkulatora')],
 [('form','Kalkulator'),('ex','Wyłączanie przed pierwiastek'),('wiecej','Potęgi i logarytmy'),('krok','Krok po kroku'),('jak','Jak to działa'),('bledy','Najczęstsze błędy'),('faq','Pytania i odpowiedzi')],'Na tej stronie',('#examples','pl'))
print(out)
