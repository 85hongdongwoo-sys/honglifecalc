import sys; sys.path.insert(0,'/home/claude/honglifecalc/build')
from fractions import Fraction as Fr
from enrich_lib import build, table, add_top
P='/pl/fraction-calculator.html'
CHK='2 grudnia 2026'
def mixed(x):
    s='−' if x<0 else ''; a=abs(x); w=a.numerator//a.denominator; r=a-w
    if r==0: return s+str(w)
    return s+(f"{w} {r.numerator}/{r.denominator}" if w else f"{r.numerator}/{r.denominator}")
def frs(x): return ('−' if x<0 else '')+f"{abs(x.numerator)}/{x.denominator}" if x.denominator!=1 else str(x.numerator)
def dec(x): return f"{float(x):.4f}".rstrip('0').rstrip('.').replace('.',',').replace('-','−')
EX=[('1/2 + 1/3','3/6 + 2/6',Fr(1,2)+Fr(1,3)),
    ('2 1/4 − 3/8','18/8 − 3/8',Fr(9,4)-Fr(3,8)),
    ('3/4 × 2/5','(3 × 2) / (4 × 5) = 6/20',Fr(3,4)*Fr(2,5)),
    ('5/6 ÷ 1 1/3','5/6 × 3/4 = 15/24',Fr(5,6)/Fr(4,3)),
    ('1/2 + 1/3 × 3/4','najpierw 1/3 × 3/4 = 1/4, potem 1/2 + 1/4',Fr(1,2)+Fr(1,3)*Fr(3,4)),
    ('3/4 − 5/6','9/12 − 10/12',Fr(3,4)-Fr(5,6))]
R=[[a,b,frs(x),mixed(x),dec(x)] for a,b,x in EX]
for r in R: print(r)
NWW=[['2 i 3','6','1/2 = 3/6, 1/3 = 2/6'],['4 i 6','12','3/4 = 9/12, 5/6 = 10/12'],['8 i 12','24','3/8 = 9/24, 5/12 = 10/24'],['5 i 10','10','2/5 = 4/10']]
FAQ=[
("Jak dodać ułamki o różnych mianownikach?","Sprowadź je do wspólnego mianownika. 1/2 + 1/3: wspólny mianownik to 6, więc 3/6 + 2/6 = 5/6. Dodajesz tylko liczniki, mianownik zostaje."),
("Jak pomnożyć ułamki?","Licznik razy licznik i mianownik razy mianownik. 3/4 × 2/5 = 6/20, a po skróceniu 3/10. Wspólny mianownik nie jest potrzebny."),
("Jak podzielić ułamki?","Pomnóż pierwszy ułamek przez odwrotność drugiego. 5/6 ÷ 4/3 = 5/6 × 3/4 = 15/24 = 5/8."),
("Jak zamienić liczbę mieszaną na ułamek niewłaściwy?","Całości pomnóż przez mianownik i dodaj licznik. 2 1/4 = (2 × 4 + 1)/4 = 9/4."),
("Jak skrócić ułamek?","Podziel licznik i mianownik przez ich największy wspólny dzielnik (NWD). 15/24: NWD to 3, więc 15/24 = 5/8."),
("Jak zamienić ułamek na liczbę dziesiętną?","Podziel licznik przez mianownik. 3/8 = 3 ÷ 8 = 0,375. Niektóre ułamki mają rozwinięcie nieskończone, np. 1/3 = 0,333…"),
("Co z kolejnością działań?","Kalkulator liczy jak w szkole: najpierw mnożenie i dzielenie, potem dodawanie i odejmowanie. 1/2 + 1/3 × 3/4 = 1/2 + 1/4 = 3/4."),
("Jak wpisać ułamek ujemny?","Wpisz minus przed całościami (np. −2 i 1/4 to −9/4) albo przed licznikiem, gdy nie ma całości (−1/2). Minus w mianowniku też działa: 1/(−2) = −1/2."),
]
art='''<h2 id="przyklady">Przykłady z wynikami</h2>
<div id="examples">'''+table(['Działanie','Jak liczymy','Wynik','Liczba mieszana','Dziesiętnie'],R)+'''</div>
<p class="note">Wszystkie wyniki policzone tym kalkulatorem i skrócone do postaci nieskracalnej.</p>
<h2 id="nww">Wspólny mianownik – szybka ściąga</h2>
'''+table(['Mianowniki','Wspólny mianownik (NWW)','Przykład'],NWW)+'''
<p class="note"><b>NWW</b> (najmniejsza wspólna wielokrotność) to najmniejsza liczba, która dzieli się przez oba mianowniki. <b>NWD</b> (największy wspólny dzielnik) to największa liczba, przez którą dzielą się oba – służy do skracania.</p>
<h2 id="jak">Jak liczyć ułamki – krok po kroku</h2>
<p><b>Najpierw przykład:</b> 1/2 + 1/3. Mianowniki 2 i 3 mają wspólną wielokrotność 6. 1/2 to 3/6, a 1/3 to 2/6. Razem <b>5/6</b>.</p>
<ul><li><b>Licznik</b> to liczba na górze, <b>mianownik</b> na dole. W 3/4 licznik to 3, mianownik 4.</li>
<li><b>Dodawanie i odejmowanie:</b> wspólny mianownik, potem dodaj lub odejmij liczniki.</li>
<li><b>Mnożenie:</b> licznik × licznik, mianownik × mianownik.</li>
<li><b>Dzielenie:</b> odwróć drugi ułamek i pomnóż.</li>
<li><b>Liczba mieszana</b> (np. 2 1/4) to całości plus ułamek. Przed liczeniem zamień ją na ułamek niewłaściwy: 9/4.</li>
<li>Na końcu <b>skróć</b> wynik przez NWD.</li></ul>
<h3>Jak wpisać dane do kalkulatora</h3>
<ul><li>Pierwsze pole to całości – zostaw je puste, jeśli ich nie ma.</li>
<li>Górne małe pole to licznik, dolne to mianownik.</li>
<li>„+ Dodaj ułamek” dodaje kolejny ułamek (do 5).</li>
<li>Wpisuj tylko liczby całkowite. Dla 0,5 wpisz 1/2.</li></ul>
<h3>Najczęstsze błędy</h3>
<ul><li><b>Dodawanie mianowników.</b> 1/2 + 1/3 to nie 2/5, tylko 5/6.</li>
<li><b>Zapominanie o kolejności działań.</b> Mnożenie i dzielenie są przed dodawaniem.</li>
<li><b>Dzielenie bez odwracania.</b> 5/6 ÷ 4/3 to 5/6 × 3/4, a nie 5/6 × 4/3.</li>
<li><b>Mianownik 0.</b> Przez zero nie da się dzielić – kalkulator pokaże „Sprawdź dane”.</li></ul>
<h2 id="faq" style="margin-top:22px">Najczęstsze pytania</h2>'''+''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in FAQ)+'''
<p class="note">Sprawdzono '''+CHK+'''. Reguły działań na ułamkach z arytmetyki szkolnej; przykłady policzone tym kalkulatorem.</p>'''
out=build(P,'Kalkulator ułamków – dodawanie, odejmowanie, mnożenie i dzielenie',
 'Policz ułamki i liczby mieszane krok po kroku: wspólny mianownik, skracanie, wynik jako ułamek, liczba mieszana i dziesiętna. Przykłady z wynikami.',
 art,FAQ)
add_top(out,[('Autor','Kalkulatory Hong Life'),('Sprawdzono',CHK)],
 [('form','Kalkulator'),('przyklady','Przykłady'),('nww','Wspólny mianownik'),('jak','Jak liczyć'),('faq','Pytania')],'Na tej stronie')
print(out)
