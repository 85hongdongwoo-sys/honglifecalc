"""/pl/kalkulator-punktow-rekrutacyjnych.html — enriched 2026-12-07.
Calc: same formula (suma: wynik % × waga × mnożnik poziomu), ids r0-3/p0-3/w0-3 kept; now caps a result at 0–100 %,
shows 2 decimals (UW rounds to 2), the per-subject breakdown and the maximum for the chosen weights.
Facts checked 7 Dec 2026: CKE/gov.pl (matura 2026 results + Informacja 2025/2026 and 2026/2027), UW Uchwała 278 (2027/2028),
PW rules 2026/2027 (pw.edu.pl) and Uchwała 294/LI/2026 (bip.pw.edu.pl)."""
import sys, json; sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/pl/kalkulator-punktow-rekrutacyjnych.html'
CHK = '7 grudnia 2026'

calc = '''function calc(){let s=0,mx=0;const rows=[];for(let i=0;i<4;i++){const r=Math.min(100,Math.max(0,num('r'+i))),w=num('w'+i),p=+$('p'+i).value;
 if(r>0&&w>0){const pk=r*w*p;s+=pk;mx+=100*w;rows.push(['Przedmiot '+(i+1)+(p<1?' (podstawa)':' (rozszerzenie)'),N(r,2)+'% × '+N(w,2)+(p<1?' × '+N(p,2):'')+' = '+N(pk,2)+' pkt'])}}
 if(!rows.length)return big('Punkty rekrutacyjne','—','Wpisz wynik w % i wagę przedmiotu');
 return big('Punkty rekrutacyjne',N(s,2),'maksymalnie '+N(mx,2)+' pkt przy tych wagach (100% z rozszerzenia)')+kv(rows)}

'''


def pts(items):
    return sum(r * w * p for r, w, p in items), sum(100 * w for r, w, p in items)


def pl(x):
    s = f'{round(x, 2):.2f}'.rstrip('0').rstrip('.')
    return s.replace('.', ',')


EX = [
    ('Wartości startowe kalkulatora', [(78, 1, 1), (64, 1, 1), (90, .5, 1)], 'rozsz. 78% × 1 + rozsz. 64% × 1 + rozsz. 90% × 0,5'),
    ('Kierunek techniczny: matematyka, fizyka, angielski', [(70, 1, 1), (60, 1, 1), (80, .25, 1)], 'mat. rozsz. 70% × 1 + fiz. rozsz. 60% × 1 + ang. rozsz. 80% × 0,25'),
    ('To samo, ale matematyka tylko z podstawy', [(90, 1, .5), (60, 1, 1), (80, .25, 1)], 'mat. podst. 90% × 1 × 0,5 + fiz. rozsz. 60% × 1 + ang. rozsz. 80% × 0,25'),
    ('Matematyka rozszerzona na 45%', [(45, 1, 1), (60, 1, 1), (80, .25, 1)], 'mat. rozsz. 45% × 1 + fiz. rozsz. 60% × 1 + ang. rozsz. 80% × 0,25'),
    ('Wagi w procentach (50 / 30 / 20)', [(80, .5, 1), (70, .3, 1), (90, .2, 1)], 'rozsz. 80% × 0,5 + rozsz. 70% × 0,3 + rozsz. 90% × 0,2'),
    ('Wagi 50 / 30 / 20, angielski z podstawy', [(80, .5, 1), (70, .3, 1), (90, .2, .5)], 'rozsz. 80% × 0,5 + rozsz. 70% × 0,3 + podst. 90% × 0,2 × 0,5'),
    ('Humanistyczny: polski, historia, angielski', [(75, .4, 1), (82, .4, 1), (95, .2, .5)], 'pol. rozsz. 75% × 0,4 + hist. rozsz. 82% × 0,4 + ang. podst. 95% × 0,2 × 0,5'),
]
rows = []
for lab, it, txt in EX:
    s, mx = pts(it)
    rows.append([lab, txt, pl(s), pl(mx)])
EXT = table(['Przykład', 'Wyniki i wagi', 'Punkty', 'Maksimum przy tych wagach'], rows)
print(rows)

MAT = table(['Co', 'Zasada lub liczba', 'Źródło'], [
    ['Próg zdania', 'co najmniej 30% z każdego egzaminu obowiązkowego', 'CKE'],
    ['Egzaminy obowiązkowe – pisemne', 'język polski, matematyka i język obcy nowożytny na poziomie podstawowym', 'CKE'],
    ['Egzaminy obowiązkowe – ustne', 'język polski i język obcy nowożytny', 'CKE'],
    ['Przedmiot rozszerzony', 'trzeba przystąpić do co najmniej jednego; w 2026 r. bez minimalnego wyniku. Zwolnieni: absolwenci technikum z dyplomem zawodowym', 'CKE, gov.pl'],
    ['Zdawalność 2026', '81,1% absolwentów (LO 85,9%, technikum 71,3%)', 'gov.pl, 8.07.2026'],
    ['Poprawka', 'w sierpniu; mogło do niej podejść 12,3% zdających, którzy nie zdali jednego egzaminu obowiązkowego', 'gov.pl'],
    ['Nowość w 2027 r.', 'łacina na poziomie podstawowym zamiast języka obcego nowożytnego (tylko Formuła 2023); wtedy bez ustnego egzaminu z języka obcego', 'CKE, Informacja 2026/2027'],
])

UNI = table(['Uczelnia', 'Wzór', 'Poziom podstawowy', 'Skala i progi'], [
    ['Politechnika Warszawska (zasady 2026/2027)', 'PK = Pmat × Wmat + Pwyb × W + Pjo × Wjo (matematyka, przedmiot do wyboru, język obcy)', 'wynik × 0,50', 'do 225 pkt (poza Wydziałem Architektury); przy kilku przedmiotach do wyboru liczy się ten, który daje najwięcej punktów'],
    ['Uniwersytet Warszawski (Uchwała nr 278 Senatu UW, 2027/2028)', 'W = a·P + b·M + c·J + d·X + e·Y (polski, matematyka, język obcy, do dwóch przedmiotów dodatkowych)', 'zasady dla kierunku w załączniku nr 1', 'wagi to wielokrotności 5%, wynik 0–100 pkt z dwoma miejscami po przecinku; studia stacjonarne min. 50 pkt, niestacjonarne min. 30 pkt'],
])

SUM = ('<b>Krótka odpowiedź:</b> uczelnie liczą najczęściej: wynik w % × waga przedmiotu, a wynik z poziomu podstawowego '
       'dodatkowo mnożą przez współczynnik. Na Politechnice Warszawskiej to <b>0,50</b>, więc 90% z podstawy daje tyle, co 45% z rozszerzenia. '
       'Maturę zdajesz, gdy z każdego egzaminu obowiązkowego masz co najmniej 30%.')

art = f'''
<h2 id="jak">Jak z procentów robią się punkty</h2>
<p>Weźmy kandydata na kierunek techniczny. Ma 70% z matematyki rozszerzonej, 60% z fizyki rozszerzonej i 80% z angielskiego rozszerzonego. Uczelnia daje matematyce i fizyce wagę 1, a językowi wagę 0,25. Wynik: 70 + 60 + 80 × 0,25 = <b>150 punktów</b> na 225 możliwych.</p>
<p>Tak działa większość wzorów w Polsce. Każdy przedmiot ma swoją <b>wagę</b>, czyli liczbę, przez którą mnoży się wynik. Ważny dla kierunku przedmiot dostaje dużą wagę, mniej ważny – małą. Wynik z <b>poziomu podstawowego</b> (podstawy) uczelnie zwykle liczą słabiej niż z <b>rozszerzonego</b> (rozszerzenia), bo podstawa jest łatwiejsza. Dlatego dochodzi jeszcze mnożnik poziomu, często 0,5.</p>
<p>W kalkulatorze wpisujesz do czterech przedmiotów. Dla każdego: wynik w procentach, poziom i wagę. Kalkulator liczy: wynik × waga × mnożnik poziomu (1 dla rozszerzenia, 0,5 dla podstawy) i sumuje. Obok pokazuje maksimum, czyli wynik osoby, która ma 100% z rozszerzenia z każdego przedmiotu. Wagi znajdziesz w uchwale rekrutacyjnej swojej uczelni, przy konkretnym kierunku.</p>

<h2 id="matura">Matura 2026 i 2027: kiedy jest zdana</h2>
{MAT}
<p>Uwaga na jedno: zdana matura nie oznacza dobrego wyniku do rekrutacji. Na zdanie wystarczy 30% z podstawy. Uczelnia patrzy jednak na konkretne procenty i często na rozszerzenie. Wynik z przedmiotu rozszerzonego w 2026 r. nie miał progu zdawalności, ale w rekrutacji liczy się każdy punkt. 0% z rozszerzenia to po prostu 0 punktów.</p>
<p>W 2027 r. matura odbywa się w dwóch formułach: 2023 (większość tegorocznych maturzystów) i 2015. Termin główny jest w maju, dodatkowy w czerwcu, poprawkowy w sierpniu. Wyniki matury 2026 ogłoszono 8 lipca 2026 r.; pełne dane z poprawkami opublikowano 11 września 2026 r.</p>

<h2 id="uczelnie">Jak liczą dwie duże uczelnie</h2>
{UNI}
<p><b>Politechnika Warszawska</b> trzyma się prostego schematu: matematyka, jeden przedmiot do wyboru i język obcy. Wynik z poziomu podstawowego mnoży się przez 0,50. Jeśli ktoś ma kilka przedmiotów pasujących jako „do wyboru”, liczy się ten, który daje najwięcej punktów. Zasady na rekrutację 2027/2028 przyjął Senat PW uchwałą nr 294/LI/2026 z 24 czerwca 2026 r.; szczegółowe wagi kierunków są w załączniku nr 2 do tej uchwały. Wagi z tabeli dla 2026/2027 różnią się między kierunkami, więc nie przepisuj ich na ślepo na kolejny rok.</p>
<p><b>Uniwersytet Warszawski</b> liczy inaczej. Wagi są procentami (wielokrotności 5%), a wynik wychodzi w skali 0–100 punktów. Żeby dostać się na studia stacjonarne pierwszego stopnia lub jednolite magisterskie, trzeba mieć co najmniej 50 punktów, na niestacjonarne co najmniej 30. Na rekrutację 2027/2028 obowiązuje uchwała nr 278 Senatu UW z 20 maja 2026 r. Lista przedmiotów i wagi dla kierunków są w jej załączniku nr 1. W kalkulatorze wpisujesz wtedy wagi jako ułamki: 50% to 0,5, 30% to 0,3.</p>
<p>UW ma też kilka przeliczeń, o które ludzie często pytają. Wynik z poziomu dwujęzycznego zamienia na rozszerzony wzorem R = D × 4/3, najwyżej do 100%: 60% z dwujęzycznego to 80% z rozszerzenia. Matura międzynarodowa: ocena 7 z IB to 100%, ocena 2 to 30%. Stara matura (po 1991 r.): ocena 6 = 100%, 5 = 90%, 4 = 75%, 3 = 50%, 2 = 30%.</p>

<h2 id="ex">Przykłady</h2>
<div id="examples">{EXT}</div>
<p class="note">Wagi w przykładach są przykładowe, nie pochodzą z konkretnego kierunku. Wszystkie wyniki policzone wzorem tego kalkulatora.</p>
<p>Porównaj drugi, trzeci i czwarty wiersz. 90% z matematyki podstawowej przy mnożniku 0,5 daje 45 punktów. Dokładnie tyle samo daje 45% z matematyki rozszerzonej. Przy takich zasadach rozszerzenie opłaca się prawie zawsze: nawet słaby wynik z rozszerzenia dorównuje bardzo dobremu wynikowi z podstawy.</p>

<h2 id="co">Co się zmieni, jeśli…</h2>
<p><b>…podniosę wynik z rozszerzenia o 10 punktów procentowych?</b> Przy wadze 1 dostaniesz 10 punktów więcej. Ten sam wzrost na podstawie (mnożnik 0,5) da tylko 5 punktów. Jeśli masz czas na poprawę jednego egzaminu, wybierz ten z największą wagą i liczony z rozszerzenia.</p>
<p><b>…mam ten sam przedmiot na obu poziomach?</b> Zasady PW mówią wprost tylko o świadectwach z 2007 r. (wtedy liczy się wynik z rozszerzenia). W praktyce sprawdź regulamin swojej uczelni. W kalkulatorze wpisz ten poziom, który daje więcej punktów – zwykle to rozszerzenie, chyba że wynik z podstawy jest ponad dwa razy wyższy.</p>
<p><b>…uczelnia liczy wynik w skali 0–100, a nie w punktach?</b> Wpisz wagi jako ułamki, które razem dają 1 (np. 0,5 + 0,3 + 0,2). Wtedy maksimum to 100 i od razu widzisz, czy przekraczasz 50 punktów.</p>
<p><b>…nie zdawałem przedmiotu, który jest w wzorze?</b> Za brakujący przedmiot dostajesz 0 punktów. Na UW wynik musi być większy niż zero, żeby przedmiot w ogóle się liczył. Czasem kierunek pozwala wybrać jeden z kilku przedmiotów – wtedy liczy się najlepszy.</p>

<h2 id="bledy">Najczęstsze błędy</h2>
<p>Pierwszy błąd to liczenie punktów z ubiegłorocznych wag. Uczelnie zmieniają tabele co roku, a uchwała na rekrutację 2027/2028 jest już przyjęta i to ona się liczy dla matury 2027. Drugi błąd to wpisywanie wyniku w punktach z arkusza zamiast w procentach. Uczelnie biorą wynik w procentach, taki jak na świadectwie dojrzałości.</p>
<p>Trzeci błąd: porównywanie punktów z różnych uczelni. 150 punktów na PW i 75 punktów na UW to dwie różne skale. Patrz na procent maksimum i na progi z poprzednich lat, które uczelnie publikują po rekrutacji. Próg z zeszłego roku nie jest gwarancją, ale lepiej mieć zapas niż liczyć co do punktu.</p>
<p>Czwarty: zapominanie o przedmiocie „do wyboru”. Jeśli masz rozszerzoną fizykę i informatykę, a kierunek przyjmuje jedną z nich, policz obie wersje. Uczelnia sama weźmie korzystniejszą, ale Ty dzięki temu wiesz, na co realnie stać Twoje wyniki.</p>

<h2 id="faq" style="margin-top:22px">Najczęściej zadawane pytania</h2>
'''

FAQ = [
    ('Ile punktów daje 80% z rozszerzenia?', 'Przy wadze 1 daje 80 punktów. Ten sam wynik z poziomu podstawowego przy mnożniku 0,5 (tak liczy Politechnika Warszawska) daje 40 punktów. Przy wadze 0,25 z rozszerzenia wychodzi 20 punktów.'),
    ('Ile trzeba mieć procent, żeby zdać maturę?', 'Co najmniej 30% z każdego egzaminu obowiązkowego: pisemnego polskiego, matematyki i języka obcego na poziomie podstawowym oraz ustnego polskiego i języka obcego. Trzeba też przystąpić do jednego przedmiotu rozszerzonego; w 2026 r. nie było dla niego minimalnego wyniku.'),
    ('Ile osób zdało maturę w 2026 roku?', 'Według wstępnych wyników z 8 lipca 2026 r. maturę zdało 81,1% absolwentów: 85,9% w liceach ogólnokształcących i 71,3% w technikach.'),
    ('Czy wynik z podstawy liczy się tak samo jak z rozszerzenia?', 'Zwykle nie. Na Politechnice Warszawskiej wynik z poziomu podstawowego mnoży się przez 0,50. Na innych uczelniach zasady są w uchwale rekrutacyjnej i w opisie kierunku, dlatego zawsze sprawdź konkretny kierunek.'),
    ('Ile punktów maksymalnie można zdobyć na Politechnice Warszawskiej?', 'Według zasad na rok 2026/2027 do 225 punktów kwalifikacyjnych na kierunkach poza Wydziałem Architektury. Wzór to matematyka, przedmiot do wyboru i język obcy, każdy ze swoją wagą.'),
    ('Ile punktów trzeba mieć na Uniwersytecie Warszawskim?', 'Wynik jest w skali 0–100. Na studia stacjonarne pierwszego stopnia i jednolite magisterskie potrzeba co najmniej 50 punktów, na niestacjonarne co najmniej 30. Czy to wystarczy na dany kierunek, zależy od liczby kandydatów i miejsc.'),
    ('Jak przeliczyć wynik z matury dwujęzycznej?', 'Na UW wynik z poziomu dwujęzycznego zamienia się na rozszerzony: R = D × 4/3, maksymalnie 100%. Przykład: 60% z dwujęzycznego to 80% z rozszerzenia, 75% i więcej to 100%.'),
    ('Czy w 2027 roku można zdawać łacinę zamiast angielskiego?', 'Tak. W 2027 r. każdy absolwent zdający w Formule 2023 może wybrać łacinę na poziomie podstawowym zamiast języka obcego nowożytnego. Nie zdaje wtedy ustnego egzaminu z języka obcego. Przed wyborem sprawdź, czy Twój kierunek wymaga języka nowożytnego w rekrutacji.'),
    ('Co jeśli mam dwa przedmioty do wyboru?', 'Na Politechnice Warszawskiej liczy się ten, który daje najwyższy wynik punktowy. Policz w kalkulatorze obie wersje i porównaj.'),
]

SRC = (f'<p class="note">Źródła (sprawdzono {CHK}): '
       '<a href="https://www.gov.pl/web/edukacja/wyniki-egzaminu-maturalnego-2026" rel="nofollow">gov.pl – wyniki egzaminu maturalnego 2026</a>; '
       '<a href="https://www.gov.pl/attachment/13ba1c80-a7dd-4506-a07d-8ac824478bc9" rel="nofollow">CKE – wstępne informacje o wynikach matury 2026</a>; '
       '<a href="https://www.gov.pl/attachment/b5062b5d-2349-4ab0-8117-609436c54228" rel="nofollow">CKE – Informacja o egzaminie maturalnym 2025/2026</a>; '
       '<a href="https://www.gov.pl/attachment/1f4929ff-dd7a-4a9a-b5b9-5c885b85699e" rel="nofollow">CKE – Informacja o egzaminie maturalnym 2026/2027</a>; '
       '<a href="https://monitor.uw.edu.pl/Lists/Uchway/Attachments/7830/M.2026.176.U.278.pdf" rel="nofollow">Uchwała nr 278 Senatu UW (rekrutacja 2027/2028)</a>; '
       '<a href="https://www.pw.edu.pl/sites/default/files/2026-05/Studia%20stacjonarne%20I%20stopnia%20oraz%20jednolite%20studia%20magisterskie%202026_2027.pdf" rel="nofollow">Politechnika Warszawska – zasady rekrutacji 2026/2027</a>; '
       '<a href="https://www.bip.pw.edu.pl/var/pw/storage/original/application/565dc1c5518d4711356181655698dad0.pdf" rel="nofollow">Uchwała nr 294/LI/2026 Senatu PW (rekrutacja 2027/2028)</a>. '
       'Przykłady policzone wzorem tego kalkulatora. Wynik jest orientacyjny; o przyjęciu decyduje uchwała rekrutacyjna uczelni.</p>')

article = art + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + SRC

sp = '/home/claude/honglifecalc/build/summaries.json'
sm = json.load(open(sp, encoding='utf-8')); sm[P] = SUM
json.dump(sm, open(sp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

out = build(P, 'Kalkulator punktów rekrutacyjnych 2027 – matura na studia',
            'Policz punkty rekrutacyjne z matury: wynik × waga, podstawa × 0,5. Zasady PW i UW na 2027/2028, próg 30%, wyniki matury 2026 i przykłady.',
            article, FAQ, calc=calc)
add_top(out, [('Autor', 'Kalkulatory Hong Life'), ('Sprawdzono', CHK), ('Źródła', 'CKE, gov.pl, Uniwersytet Warszawski, Politechnika Warszawska')],
        [('form', 'Kalkulator'), ('jak', 'Jak liczą się punkty'), ('matura', 'Matura 2026 i 2027'), ('uczelnie', 'PW i UW'),
         ('ex', 'Przykłady'), ('co', 'Co się zmieni, jeśli…'), ('bledy', 'Najczęstsze błędy'), ('faq', 'Pytania')],
        'Na tej stronie', ('#examples', 'pl'))
print(out)
