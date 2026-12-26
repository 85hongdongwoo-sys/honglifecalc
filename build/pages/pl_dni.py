import sys; sys.path.insert(0,'/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
from datetime import date, timedelta as T
P='/pl/kalkulator-dni-miedzy-datami.html'
calc='''function easter(y){const a=y%19,b=Math.floor(y/100),c=y%100,d=Math.floor(b/4),e=b%4,f=Math.floor((b+8)/25),g=Math.floor((b-f+1)/3),h=(19*a+b-d-g+15)%30,i=Math.floor(c/4),k=c%4,l=(32+2*e+2*i-h-k)%7,m=Math.floor((a+11*h+22*l)/451),n=Math.floor((h+l-7*m+114)/31),p=(h+l-7*m+114)%31+1;return Date.UTC(y,n-1,p)}
const HC={};function hol(y){if(HC[y])return HC[y];const s=new Set(),E=easter(y),D=864e5,F=[[0,1],[0,6],[4,1],[4,3],[7,15],[10,1],[10,11],[11,25],[11,26]];if(y>=2025)F.push([11,24]);F.forEach(([m,d])=>s.add(Date.UTC(y,m,d)));[0,1,49,60].forEach(o=>s.add(E+o*D));return HC[y]=s}
function calc(){const a=new Date($('d1').value),b=new Date($('d2').value);if(isNaN(a)||isNaN(b))return big(O.d,'—','');const d=Math.round((b-a)/864e5);let wd=0,hw=0,hs=0;const s=d>=0?a:b;for(let k=0;k<Math.abs(d);k++){const t=s.getTime()+k*864e5,x=new Date(t),g=x.getUTCDay(),H=hol(x.getUTCFullYear()).has(t);if(WD.includes(g)){if(H)hw++;else wd++}else if(g===6&&H)hs++}
 return big(O.d,nn(d,0),nn(Math.trunc(d/7),0)+' '+O.w+' '+nn(Math.abs(d%7),0)+' '+O.dd)+kv([['Dni robocze (pon.–pt. bez świąt)',nn(wd,0),'t'],['Dni pon.–pt. razem ze świętami',nn(wd+hw,0)],['Święta w dni powszednie',nn(hw,0)],['Święta w sobotę (za każde inny dzień wolny)',nn(hs,0)],['Dni pracy wg Kodeksu pracy (bez sobót świątecznych)',nn(Math.max(0,wd-hs),0)],[O.m,nn(d/30.4375,1)],[O.y,nn(d/365.25,2)]])}'''
def easter(y):
    a=y%19;b=y//100;c=y%100;d=b//4;e=b%4;f=(b+8)//25;g=(b-f+1)//3;h=(19*a+b-d-g+15)%30;i=c//4;k=c%4;l=(32+2*e+2*i-h-k)%7;m=(a+11*h+22*l)//451;n=(h+l-7*m+114)//31;p=(h+l-7*m+114)%31+1
    return date(y,n,p)
def hol(y):
    s={date(y,mm,dd) for mm,dd in [(1,1),(1,6),(5,1),(5,3),(8,15),(11,1),(11,11),(12,25),(12,26)]}
    if y>=2025: s.add(date(y,12,24))
    E=easter(y); s|={E+T(o) for o in (0,1,49,60)}; return s
def count(a,b):
    wd=hw=hs=0;x=a
    while x<b:
        H=x in hol(x.year)
        if x.weekday()<5:
            if H: hw+=1
            else: wd+=1
        elif x.weekday()==5 and H: hs+=1
        x+=T(1)
    return (b-a).days,wd,hw,hs
r26=count(date(2026,1,1),date(2027,1,1)); assert r26[1]==253 and r26[1]-r26[3]==251, r26
r27=count(date(2027,1,1),date(2028,1,1))
M=['stycznia','lutego','marca','kwietnia','maja','czerwca','lipca','sierpnia','września','października','listopada','grudnia']
fd=lambda d:f'{d.day} {M[d.month-1]} {d.year}'
EX=[]
for a,b in [(date(2026,11,6),date(2026,12,25)),(date(2026,12,1),date(2027,1,1)),(date(2026,12,2),date(2027,1,1)),(date(2027,1,1),date(2027,7,1)),(date(2026,1,1),date(2027,1,1))]:
    n,wd,hw,hs=count(a,b); EX.append([fd(a),fd(b),f'<b>{n}</b>',f'{n//7} tyg. {n%7} dni',str(wd+hw),f'<b>{wd}</b>'])
n1,wd1,_,_=count(date(2026,11,6),date(2026,12,25)); assert n1==49
e26=easter(2026); e27=easter(2027)
HOL=[['1 stycznia','Nowy Rok'],['6 stycznia','Trzech Króli'],['Wielkanoc (niedziela) i Poniedziałek Wielkanocny',f'2026: {fd(e26)} i {fd(e26+T(1))}; 2027: {fd(e27)} i {fd(e27+T(1))}'],
['1 maja','Święto Państwowe'],['3 maja','Święto Konstytucji 3 Maja'],['Zielone Świątki (niedziela)',f'2026: {fd(e26+T(49))}; 2027: {fd(e27+T(49))}'],
['Boże Ciało',f'2026: {fd(e26+T(60))}; 2027: {fd(e27+T(60))}'],['15 sierpnia','Wniebowzięcie NMP'],['1 listopada','Wszystkich Świętych'],['11 listopada','Narodowe Święto Niepodległości'],
['24 grudnia','Wigilia Bożego Narodzenia (wolna od 2025 r.)'],['25 i 26 grudnia','Boże Narodzenie']]
FAQ=[
("Ile dni jest od 6 listopada do 25 grudnia 2026?",f"<b>49 dni</b>, czyli 7 pełnych tygodni. W tym czasie jest {n1 and EX[0][4]} dni od poniedziałku do piątku, a dni roboczych bez świąt: {wd1}. Świętem w tym okresie jest 11 listopada."),
("Ile jest dni roboczych w 2026 roku?",f"Od poniedziałku do piątku, bez świąt, jest <b>{r26[1]}</b> dni. Według Kodeksu pracy wymiar czasu pracy to <b>251 dni</b>, bo dwa święta wypadają w sobotę (15 sierpnia i 26 grudnia), a za każde z nich pracodawca daje inny dzień wolny."),
("Ile jest dni roboczych w 2027 roku?",f"Od poniedziałku do piątku, bez świąt: <b>{r27[1]}</b> dni. W 2027 r. w sobotę wypadają {r27[3]} święta (1 maja i 25 grudnia), więc po ich odjęciu zostaje {r27[1]-r27[3]} dni pracy."),
("Czy Wigilia jest dniem wolnym od pracy?","Tak. Od 2025 r. 24 grudnia jest ustawowo dniem wolnym od pracy. Kalkulator uwzględnia to od 2025 roku."),
("Czy kalkulator liczy datę końcową?","Nie. Liczy dni od daty początkowej do dnia przed datą końcową. Jeśli chcesz policzyć oba dni, dodaj 1 do wyniku albo przesuń datę końcową o jeden dzień."),
("Co jeśli święto wypada w sobotę?","Święto w sobotę obniża wymiar czasu pracy o 8 godzin. Pracodawca musi wtedy dać pracownikowi inny dzień wolny. Kalkulator pokazuje, ile takich sobót jest w wybranym okresie.")]
art='''<h2 id="ex">Przykłady</h2>
<div id="examples">'''+table(['Od','Do (bez tego dnia)','Dni','Tygodnie','Pon.–pt.','Dni robocze bez świąt'],EX)+'''</div>
<p class="note">Policzone wzorem tego kalkulatora. Data końcowa nie jest liczona.</p>
<h2 id="swieta">Dni wolne od pracy w Polsce</h2>
'''+table(['Data','Święto'],HOL)+'''
<h2 id="jak">Jak liczy kalkulator</h2>
<p><b>Najpierw przykład:</b> od 6 listopada do 25 grudnia 2026.</p>
<ol><li>Różnica dat: <b>49 dni</b> = 7 tygodni.</li>
<li>Dni od poniedziałku do piątku: 35.</li>
<li>Odejmujemy święto w dzień powszedni (11 listopada, środa) i Wigilię (24 grudnia, czwartek): zostaje <b>33 dni robocze</b>.</li></ol>
<ul><li><b>Dni kalendarzowe</b>: wszystkie dni, także soboty, niedziele i święta.</li>
<li><b>Dni robocze</b>: tu od poniedziałku do piątku, bez świąt ustawowych.</li>
<li><b>Wymiar czasu pracy</b>: liczba dni, które pracownik ma przepracować. Każde święto w innym dniu niż niedziela obniża go o 8 godzin, także święto w sobotę.</li></ul>
<h3>Częste błędy</h3>
<ul><li><b>Liczenie obu dat.</b> Kalkulator nie liczy dnia końcowego. Do terminu „do 10 dnia włącznie” dodaj jeden dzień.</li>
<li><b>Zapominanie o Wigilii.</b> Od 2025 r. 24 grudnia jest dniem wolnym, więc grudzień ma mniej dni roboczych niż kiedyś.</li>
<li><b>Terminy urzędowe i sądowe.</b> Mają własne zasady liczenia. Sprawdź je w przepisach, które Cię dotyczą.</li></ul>
<h2 id="faq" style="margin-top:22px">Najczęstsze pytania</h2>'''+''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in FAQ)+'''
<p class="note">Źródła (sprawdzone 2 grudnia 2026): <a href="https://api.sejm.gov.pl/eli/acts/DU/2025/296/text.pdf" rel="nofollow">Ustawa o dniach wolnych od pracy (Dz.U. 2025 poz. 296)</a>; <a href="https://api.sejm.gov.pl/eli/acts/DU/2026/1245/text.pdf" rel="nofollow">Kodeks pracy, art. 130 (Dz.U. 2026 poz. 1245)</a>; <a href="https://zielonalinia.gov.pl/swieta-wolne-od-pracy-w-2026-roku/" rel="nofollow">Zielona Linia (gov.pl) – Święta wolne od pracy w 2026 roku</a>; <a href="https://gdansk.pip.gov.pl/aktualnosci/dzien-wolny-z-tytulu-swieta-przypadajacego-w-sobote-wyjasniamy" rel="nofollow">PIP – Dzień wolny za święto w sobotę</a>.</p>'''
out=build(P,'Kalkulator dni między datami – dni robocze 2026 i 2027 ze świętami',
 'Policz dni, tygodnie i dni robocze między datami z polskimi świętami (także Wigilią). 2026: 251 dni pracy wg Kodeksu pracy. Przykłady i lista świąt.',
 art,FAQ,calc=calc)
add_top(out,[('Autor','Kalkulatory Hong Life'),('Sprawdzono','2.12.2026'),('Źródła','ISAP, gov.pl, PIP')],
 [('form','Kalkulator'),('ex','Przykłady'),('swieta','Dni wolne'),('jak','Jak liczy'),('faq','Pytania')],'Na tej stronie',('#examples','pl'))
print(out, r26, r27, EX[0])
