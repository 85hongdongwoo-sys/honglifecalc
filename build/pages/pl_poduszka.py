import sys,math; sys.path.insert(0,'/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
P='/pl/kalkulator-poduszki-finansowej.html'
CHK='6 grudnia 2026'
form='''<form class="card" id="form" onsubmit="return false"><h2>Twoje dane</h2><label class="f"><span>Miesięczne wydatki (zł)</span><input id="ex" inputmode="decimal" value="10 000"><small>Tylko to, czego nie da się odpuścić: czynsz lub rata, rachunki, jedzenie, dojazdy, leki, ubezpieczenia.</small></label><label class="f"><span>Liczba miesięcy</span><input id="mo" inputmode="decimal" value="6"><small>Najczęściej 3–6 miesięcy. Więcej przy działalności gospodarczej lub nieregularnych dochodach.</small></label><label class="f"><span>Już odłożone (zł)</span><input id="hv" inputmode="decimal" value="12 000"></label><label class="f"><span>Możesz odkładać miesięcznie (zł)</span><input id="sv" inputmode="decimal" value="1 600"></label><label class="f"><span>Dochód, który zostanie w kryzysie (zł/mies., opcjonalnie)</span><input id="inc" inputmode="decimal" value="0"><small>Np. zasiłek dla bezrobotnych albo pensja partnera. Zostaw 0, jeśli nie chcesz tego liczyć.</small></label></form>'''
calc='''function calc(){const e=num('ex'),mo=num('mo'),h=num('hv'),s=num('sv'),inc=num('inc'),t=e*mo,g=Math.max(0,t-h),m=g?(s>0?Math.ceil(g/s):-1):0;
 if(e<=0||mo<=0)return big(O.t,'–','Wpisz miesięczne wydatki i liczbę miesięcy');
 const rows=[['Cel: '+nn(mo,0)+' mies. × '+mf(e),mf(t),'t'],['Już odłożone',mf(h,0)],[O.gap,mf(g,0)],[O.m,g?(m<0?'Przy 0 zł miesięcznie – nigdy':nn(m,0)):'0 – cel osiągnięty'],['Obecne oszczędności wystarczą na',nn(h/e,1)+' mies. wydatków']];
 if(inc>0)rows.push(['Z dochodem '+mf(inc)+' / mies. wystarczą na',inc>=e?'dochód pokrywa wydatki':nn(h/(e-inc),1)+' mies.']);
 return big(O.t,mf(t),g?O.gap+': '+mf(g,0):O.done)+kv(rows)}'''
def z(x,d=0):
    s=f"{x:,.{d}f}".replace(',',' ').replace('.',',')
    return s+' zł'
def ex(e,mo,h,s):
    t=e*mo;g=max(0,t-h);n=math.ceil(g/s) if g else 0
    return [z(e),str(mo),z(h),z(s),z(t),z(g),f'{n} mies.']
R=[ex(4000,3,2000,500),ex(10000,6,12000,1600),ex(3500,3,0,700),ex(6000,6,10000,1000)]
for r in R: print(r)
# zasiłek (netto, od 1.06.2026, 100%): 1 623,35 zł przez 90 dni, potem 1 274,82 zł
gap1=4000-1623.35; gap2=4000-1274.82
print(gap1,gap2, 3*gap1+3*gap2)
six=3*gap1+3*gap2
FAQ=[
("Ile powinna wynosić poduszka finansowa?","Najczęściej poleca się <b>3–6 miesięcy wydatków</b>. Jeśli co miesiąc musisz wydać 4 000 zł, to 12 000 zł na 3 miesiące albo 24 000 zł na 6 miesięcy. Przy działalności gospodarczej lub zmiennych dochodach lepiej celować w górną granicę albo więcej."),
("Jak szybko uzbieram poduszkę finansową?","Podziel brakującą kwotę przez to, co odkładasz co miesiąc, i zaokrąglij w górę. Przykład: cel 12 000 zł, masz 2 000 zł, brakuje 10 000 zł. Przy 500 zł miesięcznie to <b>20 miesięcy</b>."),
("Ile wynosi zasiłek dla bezrobotnych w 2026 roku?","Od 1 czerwca 2026 r. podstawowy zasiłek to <b>1 783,90 zł brutto</b> (ok. 1 623,35 zł netto) przez pierwsze 90 dni i <b>1 400,90 zł brutto</b> (ok. 1 274,82 zł netto) później. Przy co najmniej 20 latach stażu pracy jest to 120%: 2 140,68 zł i 1 681,08 zł brutto. To zwykle dużo mniej niż pensja – poduszka pokrywa różnicę."),
("Czy pieniądze z poduszki są bezpieczne w banku?","Depozyty w bankach w Polsce gwarantuje Bankowy Fundusz Gwarancyjny (BFG) do równowartości <b>100 000 euro</b> na jedną osobę w jednym banku. Przy większej kwocie można ją podzielić między kilka banków."),
("Gdzie trzymać poduszkę finansową?","Tam, skąd wyjmiesz ją szybko i bez straty: na koncie oszczędnościowym albo krótkiej lokacie z możliwością zerwania. Nie na koncie, z którego płacisz kartą na co dzień, i nie w akcjach, bo ich wartość może spaść akurat wtedy, gdy potrzebujesz pieniędzy."),
("Liczyć poduszkę od zarobków czy od wydatków?","Od <b>wydatków</b>, i to tylko tych koniecznych. To ich nie da się odłożyć, gdy dochód zniknie. Zwykle to mniej niż pensja, więc cel jest łatwiejszy do osiągnięcia."),
("Od czego zacząć, jeśli nie mam żadnych oszczędności?","Zacznij od małego celu, np. jednego miesiąca wydatków. Ustaw stały przelew na konto oszczędnościowe zaraz po wypłacie. Nawet 300 zł miesięcznie daje 3 600 zł po roku."),
]
art='''<h2 id="przyklady">Przykłady</h2>
<div id="examples">'''+table(['Wydatki / mies.','Miesiące','Już masz','Odkładasz / mies.','Cel','Brakuje','Czas do celu'],R)+'''</div>
<ul><li><b>Skromny budżet:</b> 4 000 zł × 3 = <b>12 000 zł</b>. Masz 2 000 zł i odkładasz 500 zł – cel za 20 miesięcy.</li>
<li><b>Wartości domyślne:</b> 10 000 zł × 6 = <b>60 000 zł</b>. Brakuje 48 000 zł, przy 1 600 zł miesięcznie to 30 miesięcy.</li>
<li><b>Od zera:</b> 3 500 zł × 3 = <b>10 500 zł</b>. Przy 700 zł miesięcznie – 15 miesięcy.</li>
<li><b>Działalność gospodarcza:</b> 6 000 zł × 6 = <b>36 000 zł</b>. Z 10 000 zł na start i 1 000 zł miesięcznie – 26 miesięcy.</li></ul>
<p class="note">Policzone wzorem tego kalkulatora. Odsetki nie są doliczone, więc w praktyce cel osiągniesz trochę szybciej.</p>
<h3>Ile pokryje zasiłek dla bezrobotnych?</h3>
<p>Wydajesz 4 000 zł miesięcznie i tracisz pracę. Zasiłek (100%) to około 1 623,35 zł netto przez pierwsze 3 miesiące, potem około 1 274,82 zł. Brakuje więc '''+z(gap1,2)+''' miesięcznie na początku i '''+z(gap2,2)+''' później. Przez pół roku z oszczędności trzeba dołożyć około <b>'''+z(six,0)+'''</b>. Wpisz zasiłek w polu „Dochód w kryzysie”, a kalkulator pokaże, na ile miesięcy wystarczą Twoje pieniądze.</p>
<h2 id="dane">Oficjalne kwoty (2026)</h2>
'''+table(['Co','Kwota','Co to znaczy'],[
['Zasiłek dla bezrobotnych od 1.06.2026 – pierwsze 90 dni','1 783,90 zł brutto (ok. 1 623,35 zł netto)','Podstawowa stawka (100%), przy stażu pracy poniżej 20 lat.'],
['Zasiłek – kolejne dni','1 400,90 zł brutto (ok. 1 274,82 zł netto)',''],
['Zasiłek przy stażu co najmniej 20 lat','2 140,68 zł, potem 1 681,08 zł brutto','120% stawki podstawowej.'],
['Minimalne wynagrodzenie 2026','4 806 zł brutto','Pensja minimalna za pełny etat od 1 stycznia 2026 r.'],
['Minimalna stawka godzinowa 2026','31,40 zł brutto','Dla umów zlecenia i umów o świadczenie usług.'],
['Gwarancja BFG','do 100 000 euro','Na jedną osobę w jednym banku (w złotych – równowartość).']])+'''
<h2 id="jak">Jak działa kalkulator</h2>
<p><b>Najpierw przykład:</b> Twoje konieczne wydatki to 4 000 zł miesięcznie. Chcesz mieć zapas na 3 miesiące: 4 000 × 3 = <b>12 000 zł</b>. Masz już 2 000 zł, więc brakuje 10 000 zł. Odkładając 500 zł miesięcznie, potrzebujesz 10 000 ÷ 500 = <b>20 miesięcy</b>.</p>
<ul><li><b>Poduszka finansowa</b> (fundusz awaryjny) to pieniądze tylko na nagłe sytuacje: utratę pracy, chorobę, awarię auta.</li>
<li><b>Cel</b> = miesięczne wydatki × liczba miesięcy.</li>
<li><b>Brakuje</b> = cel − już odłożone.</li>
<li><b>Miesiące do celu</b> = brakuje ÷ miesięczna wpłata, zaokrąglone w górę.</li>
<li><b>Na ile wystarczy</b> = oszczędności ÷ (wydatki − dochód w kryzysie).</li></ul>
<h2 id="porady">Porady i częste błędy</h2>
<ul><li><b>Liczenie od pensji zamiast od wydatków.</b> Wpisz to, co naprawdę musisz zapłacić co miesiąc.</li>
<li><b>Trzymanie poduszki na koncie z kartą.</b> Łatwo ją wtedy wydać. Lepiej osobne konto oszczędnościowe.</li>
<li><b>Inwestowanie poduszki w akcje lub kryptowaluty.</b> W kryzysie mogą być warte mniej.</li>
<li><b>Brak automatu.</b> Stały przelew w dniu wypłaty działa lepiej niż odkładanie „tego, co zostanie”.</li>
<li><b>Nieuzupełnianie.</b> Po użyciu poduszki zacznij odkładać od nowa, aż wrócisz do celu.</li></ul>
<h2 id="faq" style="margin-top:22px">Najczęstsze pytania</h2>'''+''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in FAQ)+'''
<p class="note">Źródła (sprawdzone '''+CHK+'''): <a href="https://api.sejm.gov.pl/eli/acts/MP/2026/268/text.pdf" rel="nofollow">Obwieszczenie MRPiPS z 2 marca 2026 r. w sprawie wysokości zasiłku dla bezrobotnych (M.P. 2026 poz. 268)</a>; <a href="https://zielonalinia.gov.pl/zasilek-dla-bezrobotnych-wysokosc-swiadczenia-od-czerwca-2026-r/" rel="nofollow">Zielona Linia – zasiłek od czerwca 2026 r. (brutto i netto)</a>; <a href="https://zielonalinia.gov.pl/wynagrodzenie-minimalne-w-2026-1/" rel="nofollow">Zielona Linia – wynagrodzenie minimalne w 2026 r.</a>; <a href="https://bfg.pl/en/" rel="nofollow">Bankowy Fundusz Gwarancyjny</a>. Przykłady policzone tym kalkulatorem. Informacja ogólna, nie porada finansowa.</p>'''
out=build(P,'Kalkulator poduszki finansowej 2026 – ile odłożyć na czarną godzinę',
 'Policz poduszkę finansową: 3–6 miesięcy wydatków, ile brakuje, kiedy uzbierasz i na ile wystarczy z zasiłkiem dla bezrobotnych (kwoty od 1 czerwca 2026).',
 art,FAQ,form=form,calc=calc)
add_top(out,[('Autor','Kalkulatory Hong Life'),('Sprawdzono',CHK),('Źródła','MRPiPS, Zielona Linia, BFG')],
 [('form','Kalkulator'),('przyklady','Przykłady'),('dane','Oficjalne kwoty'),('jak','Jak to działa'),('porady','Porady'),('faq','Pytania')],'Na tej stronie',('#examples','pl'))
print(out)
