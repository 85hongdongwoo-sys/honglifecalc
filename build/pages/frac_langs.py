"""Fraction calculator pages in ru, ar, pt, fr, it, tr (2026-12-04); de, nl, es, vn, my, se, no, en, hi (2026-12-05) (same calculator code as /pl/fraction-calculator.html).
Examples are computed with Python fractions (same rules as the page: × ÷ before + −, reduce by GCD) and cross-checked in Playwright."""
import sys; sys.path.insert(0,'/home/claude/honglifecalc/build')
import re
from fractions import Fraction as Fr
from enrich_lib import build, table, add_top

EXV=[Fr(1,2)+Fr(1,3), Fr(9,4)-Fr(3,8), Fr(3,4)*Fr(2,5), Fr(5,6)/Fr(4,3), Fr(1,2)+Fr(1,3)*Fr(3,4), Fr(3,4)-Fr(5,6)]
assert EXV==[Fr(5,6),Fr(15,8),Fr(3,10),Fr(5,8),Fr(3,4),Fr(-1,12)]

def mixed(x):
    s='−' if x<0 else ''; a=abs(x); w=a.numerator//a.denominator; r=a-w
    if r==0: return s+str(w)
    return s+(f"{w} {r.numerator}/{r.denominator}" if w else f"{r.numerator}/{r.denominator}")
def frs(x): return (('−' if x<0 else '')+f"{abs(x.numerator)}/{x.denominator}") if x.denominator!=1 else str(x.numerator)
def dec(x,sep): return f"{float(x):.4f}".rstrip('0').rstrip('.').replace('.',sep).replace('-','−')

L={}
L['ru']=dict(P='/ru/fraction-calculator.html',sep=',',chk='4 декабря 2026 г.',
 title='Калькулятор дробей онлайн – сложение, вычитание, умножение, деление',
 desc='Сложите, вычтите, умножьте и разделите дроби и смешанные числа. Ответ – несократимая дробь, смешанное число и десятичная. Примеры с решением.',
 how=['3/6 + 2/6','18/8 − 3/8','(3 × 2) / (4 × 5) = 6/20','5/6 × 3/4 = 15/24','сначала 1/3 × 3/4 = 1/4, затем 1/2 + 1/4','9/12 − 10/12'],
 head=['Пример','Как решаем','Ответ','Смешанное число','Десятичная'],
 note='Все ответы посчитаны этим калькулятором и сокращены.',
 lcd_h=['Знаменатели','Общий знаменатель (НОК)','Пример'], lcd_ex=['1/2 = 3/6, 1/3 = 2/6','3/4 = 9/12, 5/6 = 10/12','3/8 = 9/24, 5/12 = 10/24','2/5 = 4/10'], andw=' и ',
 by=[('Автор','Калькуляторы Hong Life'),('Проверено','4 декабря 2026 г.'),('Метод','формула калькулятора')],
 toc=['Калькулятор','Примеры','Общий знаменатель','Как решать','Частые вопросы'],toct='На этой странице',
 s_ex='Примеры с ответами', s_lcd='Общий знаменатель – шпаргалка',
 lcd_note='<b>НОК</b> (наименьшее общее кратное) – самое маленькое число, которое делится на оба знаменателя. <b>НОД</b> (наибольший общий делитель) – самое большое число, на которое делятся числитель и знаменатель; на него дробь сокращают.',
 s_how='Как решать дроби – по шагам',
 how_body='''<p><b>Сначала пример:</b> 1/2 + 1/3. У знаменателей 2 и 3 общий знаменатель 6. 1/2 – это 3/6, 1/3 – это 2/6. Вместе <b>5/6</b>.</p>
<ul><li><b>Числитель</b> – число сверху, <b>знаменатель</b> – снизу. В дроби 3/4 числитель 3, знаменатель 4.</li>
<li><b>Сложение и вычитание:</b> приведите к общему знаменателю, потом сложите или вычтите числители.</li>
<li><b>Умножение:</b> числитель × числитель, знаменатель × знаменатель.</li>
<li><b>Деление:</b> переверните вторую дробь и умножьте.</li>
<li><b>Смешанное число</b> (например, 2 1/4) – целая часть плюс дробь. Перед расчётом его переводят в неправильную дробь: 9/4.</li>
<li>В конце <b>сократите</b> ответ на НОД.</li></ul>
<h3>Как вводить</h3>
<ul><li>Первое поле – целая часть. Если её нет, оставьте пустым.</li>
<li>Верхнее маленькое поле – числитель, нижнее – знаменатель.</li>
<li>Кнопка «+ Добавить дробь» добавляет ещё одну дробь (до 5).</li>
<li>Вводите только целые числа. Вместо 0,5 введите 1/2.</li></ul>
<h3>Частые ошибки</h3>
<ul><li><b>Складывать знаменатели.</b> 1/2 + 1/3 – это не 2/5, а 5/6.</li>
<li><b>Забывать порядок действий.</b> Умножение и деление выполняются раньше сложения.</li>
<li><b>Делить, не переворачивая.</b> 5/6 ÷ 4/3 = 5/6 × 3/4, а не 5/6 × 4/3.</li>
<li><b>Знаменатель 0.</b> На ноль делить нельзя – калькулятор покажет «Проверьте ввод».</li></ul>''',
 s_faq='Частые вопросы',
 faq=[("Как сложить дроби с разными знаменателями?","Приведите их к общему знаменателю. 1/2 + 1/3: общий знаменатель 6, значит 3/6 + 2/6 = 5/6. Складываются только числители, знаменатель остаётся."),
 ("Как умножить дроби?","Числитель умножаем на числитель, знаменатель на знаменатель. 3/4 × 2/5 = 6/20, после сокращения 3/10. Общий знаменатель не нужен."),
 ("Как разделить дробь на дробь?","Умножьте первую дробь на перевёрнутую вторую. 5/6 ÷ 4/3 = 5/6 × 3/4 = 15/24 = 5/8."),
 ("Как перевести смешанное число в неправильную дробь?","Целую часть умножьте на знаменатель и прибавьте числитель. 2 1/4 = (2 × 4 + 1)/4 = 9/4."),
 ("Как сократить дробь?","Разделите числитель и знаменатель на их НОД. 15/24: НОД равен 3, значит 15/24 = 5/8."),
 ("Как перевести дробь в десятичную?","Разделите числитель на знаменатель. 3/8 = 3 ÷ 8 = 0,375. У некоторых дробей бесконечная запись: 1/3 = 0,333…"),
 ("Как ввести отрицательную дробь?","Поставьте минус перед целой частью (−2 и 1/4 = −9/4) или перед числителем, если целой части нет (−1/2).")],
 end='Проверено {chk} Правила действий с дробями – школьная арифметика; примеры посчитаны этим калькулятором.',
 sum='<b>Коротко:</b> дроби складывают после приведения к общему знаменателю (<b>1/2 + 1/3 = 3/6 + 2/6 = 5/6</b>), умножают числитель на числитель и знаменатель на знаменатель, а делят, умножая на перевёрнутую дробь (<b>5/6 ÷ 4/3 = 5/8</b>). Калькулятор сначала умножает и делит, затем складывает и вычитает, а ответ сокращает.')

L['tr']=dict(P='/tr/kesir-hesaplama.html',sep=',',chk='4 Aralık 2026.',
 title='Kesir Hesaplama – Kesirlerde Toplama, Çıkarma, Çarpma ve Bölme',
 desc='Kesirleri ve tam sayılı kesirleri toplayın, çıkarın, çarpın, bölün. Sonuç en sade kesir, tam sayılı kesir ve ondalık olarak. Çözümlü örnekler.',
 how=['3/6 + 2/6','18/8 − 3/8','(3 × 2) / (4 × 5) = 6/20','5/6 × 3/4 = 15/24','önce 1/3 × 3/4 = 1/4, sonra 1/2 + 1/4','9/12 − 10/12'],
 head=['İşlem','Nasıl çözülür','Sonuç','Tam sayılı kesir','Ondalık'],
 note='Tüm sonuçlar bu hesap makinesiyle bulundu ve sadeleştirildi.',
 lcd_h=['Paydalar','Ortak payda (EKOK)','Örnek'], lcd_ex=['1/2 = 3/6, 1/3 = 2/6','3/4 = 9/12, 5/6 = 10/12','3/8 = 9/24, 5/12 = 10/24','2/5 = 4/10'], andw=' ve ',
 by=[('Hazırlayan','Hong Life Hesaplayıcılar'),('Kontrol','4 Aralık 2026'),('Yöntem','hesap makinesinin formülü')],
 toc=['Hesap makinesi','Örnekler','Payda eşitleme','Nasıl çözülür','Sık sorulan sorular'],toct='Bu sayfada',
 s_ex='Çözümlü örnekler', s_lcd='Payda eşitleme – kısa tablo',
 lcd_note='<b>EKOK</b> (en küçük ortak kat), iki paydaya da bölünebilen en küçük sayıdır. <b>EBOB</b> (en büyük ortak bölen), pay ve paydayı bölen en büyük sayıdır; kesir onunla sadeleştirilir.',
 s_how='Kesir işlemleri adım adım',
 how_body='''<p><b>Önce örnek:</b> 1/2 + 1/3. 2 ve 3 paydalarının ortak paydası 6'dır. 1/2 = 3/6, 1/3 = 2/6. Toplam <b>5/6</b>.</p>
<ul><li><b>Pay</b> üstteki, <b>payda</b> alttaki sayıdır. 3/4 kesrinde pay 3, payda 4'tür.</li>
<li><b>Toplama ve çıkarma:</b> paydaları eşitleyin, sonra payları toplayın ya da çıkarın.</li>
<li><b>Çarpma:</b> pay ile pay, payda ile payda çarpılır.</li>
<li><b>Bölme:</b> ikinci kesri ters çevirip çarpın.</li>
<li><b>Tam sayılı kesir</b> (örneğin 2 1/4), tam kısım artı kesirdir. İşlemden önce bileşik kesre çevrilir: 9/4.</li>
<li>Sonunda sonucu EBOB ile <b>sadeleştirin</b>.</li></ul>
<h3>Nasıl girilir</h3>
<ul><li>İlk kutu tam kısımdır. Tam kısım yoksa boş bırakın.</li>
<li>Üstteki küçük kutu pay, alttaki paydadır.</li>
<li>“+ Kesir ekle” düğmesi bir kesir daha ekler (en fazla 5).</li>
<li>Yalnızca tam sayı girin. 0,5 yerine 1/2 yazın.</li></ul>
<h3>Sık yapılan hatalar</h3>
<ul><li><b>Paydaları toplamak.</b> 1/2 + 1/3, 2/5 değil 5/6'dır.</li>
<li><b>İşlem önceliğini unutmak.</b> Çarpma ve bölme, toplamadan önce yapılır.</li>
<li><b>Ters çevirmeden bölmek.</b> 5/6 ÷ 4/3 = 5/6 × 3/4'tür, 5/6 × 4/3 değil.</li>
<li><b>Payda 0.</b> Sıfıra bölünmez; hesap makinesi “Girdiyi kontrol edin” der.</li></ul>''',
 s_faq='Sık sorulan sorular',
 faq=[("Paydaları farklı kesirler nasıl toplanır?","Önce paydalar eşitlenir. 1/2 + 1/3 için ortak payda 6'dır: 3/6 + 2/6 = 5/6. Yalnızca paylar toplanır, payda aynı kalır."),
 ("Kesirlerde çarpma nasıl yapılır?","Pay ile pay, payda ile payda çarpılır. 3/4 × 2/5 = 6/20, sadeleşince 3/10. Payda eşitlemeye gerek yoktur."),
 ("Kesirlerde bölme nasıl yapılır?","Birinci kesir, ikinci kesrin ters çevrilmiş hâliyle çarpılır. 5/6 ÷ 4/3 = 5/6 × 3/4 = 15/24 = 5/8."),
 ("Tam sayılı kesir bileşik kesre nasıl çevrilir?","Tam kısım payda ile çarpılır ve paya eklenir. 2 1/4 = (2 × 4 + 1)/4 = 9/4."),
 ("Kesir nasıl sadeleştirilir?","Pay ve payda EBOB'larına bölünür. 15/24 için EBOB 3'tür: 15/24 = 5/8."),
 ("Kesir ondalık sayıya nasıl çevrilir?","Pay paydaya bölünür. 3/8 = 3 ÷ 8 = 0,375. Bazı kesirler sonsuz devam eder: 1/3 = 0,333…"),
 ("Negatif kesir nasıl girilir?","Eksi işaretini tam kısmın önüne (−2 ve 1/4 = −9/4) ya da tam kısım yoksa payın önüne (−1/2) yazın.")],
 end='Kontrol tarihi: {chk} Kesir işlem kuralları okul aritmetiğidir; örnekler bu hesap makinesiyle hesaplandı.',
 sum='<b>Kısaca:</b> kesirler paydalar eşitlendikten sonra toplanır (<b>1/2 + 1/3 = 3/6 + 2/6 = 5/6</b>), çarpmada pay ile pay ve payda ile payda çarpılır, bölmede ikinci kesir ters çevrilip çarpılır (<b>5/6 ÷ 4/3 = 5/8</b>). Hesap makinesi önce çarpma ve bölmeyi, sonra toplama ve çıkarmayı yapar ve sonucu sadeleştirir.')

L['fr']=dict(P='/fr/fraction-calculator.html',sep=',',chk='4 décembre 2026.',
 title='Calculatrice de fractions – addition, soustraction, multiplication, division',
 desc='Additionnez, soustrayez, multipliez et divisez des fractions et nombres mixtes : fraction irréductible, nombre mixte et décimal. Exemples corrigés.',
 how=['3/6 + 2/6','18/8 − 3/8','(3 × 2) / (4 × 5) = 6/20','5/6 × 3/4 = 15/24','d’abord 1/3 × 3/4 = 1/4, puis 1/2 + 1/4','9/12 − 10/12'],
 head=['Calcul','Comment faire','Résultat','Nombre mixte','Décimal'],
 note='Tous les résultats sont calculés avec cette calculatrice et simplifiés.',
 lcd_h=['Dénominateurs','Dénominateur commun (PPCM)','Exemple'], lcd_ex=['1/2 = 3/6, 1/3 = 2/6','3/4 = 9/12, 5/6 = 10/12','3/8 = 9/24, 5/12 = 10/24','2/5 = 4/10'], andw=' et ',
 by=[('Auteur','Calculatrices Hong Life'),('Vérifié le','4 décembre 2026'),('Méthode','formule de la calculatrice')],
 toc=['Calculatrice','Exemples','Dénominateur commun','Méthode','Questions fréquentes'],toct='Sur cette page',
 s_ex='Exemples corrigés', s_lcd='Dénominateur commun – aide-mémoire',
 lcd_note='Le <b>PPCM</b> (plus petit commun multiple) est le plus petit nombre divisible par les deux dénominateurs. Le <b>PGCD</b> (plus grand commun diviseur) est le plus grand nombre qui divise le numérateur et le dénominateur ; on simplifie la fraction avec lui.',
 s_how='Calculer avec des fractions – étape par étape',
 how_body='''<p><b>D’abord un exemple :</b> 1/2 + 1/3. Les dénominateurs 2 et 3 ont pour dénominateur commun 6. 1/2 = 3/6 et 1/3 = 2/6. Total : <b>5/6</b>.</p>
<ul><li>Le <b>numérateur</b> est en haut, le <b>dénominateur</b> en bas. Dans 3/4, le numérateur est 3 et le dénominateur 4.</li>
<li><b>Addition et soustraction :</b> mettez au même dénominateur, puis additionnez ou soustrayez les numérateurs.</li>
<li><b>Multiplication :</b> numérateur × numérateur, dénominateur × dénominateur.</li>
<li><b>Division :</b> on multiplie par l’inverse de la deuxième fraction.</li>
<li>Un <b>nombre mixte</b> (par exemple 2 1/4) est un entier plus une fraction. On le transforme d’abord en fraction : 9/4.</li>
<li>À la fin, on <b>simplifie</b> avec le PGCD.</li></ul>
<h3>Comment saisir</h3>
<ul><li>La première case est la partie entière. Laissez-la vide s’il n’y en a pas.</li>
<li>La petite case du haut est le numérateur, celle du bas le dénominateur.</li>
<li>« + Ajouter une fraction » ajoute une fraction (jusqu’à 5).</li>
<li>Entrez seulement des nombres entiers. Pour 0,5, tapez 1/2.</li></ul>
<h3>Erreurs fréquentes</h3>
<ul><li><b>Additionner les dénominateurs.</b> 1/2 + 1/3 ne fait pas 2/5 mais 5/6.</li>
<li><b>Oublier les priorités.</b> × et ÷ passent avant + et −.</li>
<li><b>Diviser sans inverser.</b> 5/6 ÷ 4/3 = 5/6 × 3/4, pas 5/6 × 4/3.</li>
<li><b>Dénominateur 0.</b> On ne divise pas par zéro : la calculatrice affiche « Vérifiez la saisie ».</li></ul>''',
 s_faq='Questions fréquentes',
 faq=[("Comment additionner des fractions qui n’ont pas le même dénominateur ?","On les met au même dénominateur. Pour 1/2 + 1/3, le dénominateur commun est 6 : 3/6 + 2/6 = 5/6. On additionne seulement les numérateurs."),
 ("Comment multiplier deux fractions ?","Numérateur fois numérateur, dénominateur fois dénominateur. 3/4 × 2/5 = 6/20, soit 3/10 après simplification. Pas besoin de dénominateur commun."),
 ("Comment diviser une fraction par une fraction ?","On multiplie la première par l’inverse de la seconde. 5/6 ÷ 4/3 = 5/6 × 3/4 = 15/24 = 5/8."),
 ("Comment transformer un nombre mixte en fraction ?","On multiplie l’entier par le dénominateur et on ajoute le numérateur. 2 1/4 = (2 × 4 + 1)/4 = 9/4."),
 ("Comment rendre une fraction irréductible ?","On divise le numérateur et le dénominateur par leur PGCD. Pour 15/24, le PGCD est 3 : 15/24 = 5/8."),
 ("Comment écrire une fraction en nombre décimal ?","On divise le numérateur par le dénominateur. 3/8 = 3 ÷ 8 = 0,375. Certaines fractions ne s’arrêtent jamais : 1/3 = 0,333…"),
 ("Comment saisir une fraction négative ?","Mettez le signe moins devant la partie entière (−2 et 1/4 = −9/4) ou devant le numérateur s’il n’y a pas d’entier (−1/2).")],
 end='Vérifié le {chk} Règles de calcul des fractions (arithmétique scolaire) ; exemples calculés avec cette calculatrice.',
 sum='<b>En bref :</b> pour additionner des fractions, on les met au même dénominateur (<b>1/2 + 1/3 = 3/6 + 2/6 = 5/6</b>) ; pour multiplier, numérateur × numérateur et dénominateur × dénominateur ; pour diviser, on multiplie par l’inverse (<b>5/6 ÷ 4/3 = 5/8</b>). La calculatrice fait × et ÷ avant + et −, puis rend la fraction irréductible.')

L['it']=dict(P='/it/fraction-calculator.html',sep=',',chk='4 dicembre 2026.',
 title='Calcolatrice frazioni online – somma, sottrazione, moltiplicazione, divisione',
 desc='Somma, sottrai, moltiplica e dividi frazioni e numeri misti: risultato ai minimi termini, come numero misto e decimale. Esempi svolti passo per passo.',
 how=['3/6 + 2/6','18/8 − 3/8','(3 × 2) / (4 × 5) = 6/20','5/6 × 3/4 = 15/24','prima 1/3 × 3/4 = 1/4, poi 1/2 + 1/4','9/12 − 10/12'],
 head=['Operazione','Come si fa','Risultato','Numero misto','Decimale'],
 note='Tutti i risultati sono calcolati con questa calcolatrice e ridotti ai minimi termini.',
 lcd_h=['Denominatori','Denominatore comune (m.c.m.)','Esempio'], lcd_ex=['1/2 = 3/6, 1/3 = 2/6','3/4 = 9/12, 5/6 = 10/12','3/8 = 9/24, 5/12 = 10/24','2/5 = 4/10'], andw=' e ',
 by=[('Autore','Calcolatori Hong Life'),('Verificato','4 dicembre 2026'),('Metodo','formula della calcolatrice')],
 toc=['Calcolatrice','Esempi','Denominatore comune','Come si calcola','Domande frequenti'],toct='In questa pagina',
 s_ex='Esempi svolti', s_lcd='Denominatore comune – promemoria',
 lcd_note='Il <b>m.c.m.</b> (minimo comune multiplo) è il numero più piccolo divisibile per entrambi i denominatori. Il <b>M.C.D.</b> (massimo comun divisore) è il numero più grande che divide numeratore e denominatore; serve per semplificare.',
 s_how='Come si calcolano le frazioni – passo per passo',
 how_body='''<p><b>Prima un esempio:</b> 1/2 + 1/3. I denominatori 2 e 3 hanno denominatore comune 6. 1/2 = 3/6 e 1/3 = 2/6. Totale: <b>5/6</b>.</p>
<ul><li>Il <b>numeratore</b> è il numero sopra, il <b>denominatore</b> quello sotto. In 3/4 il numeratore è 3 e il denominatore 4.</li>
<li><b>Somma e sottrazione:</b> portate le frazioni allo stesso denominatore, poi sommate o sottraete i numeratori.</li>
<li><b>Moltiplicazione:</b> numeratore × numeratore, denominatore × denominatore.</li>
<li><b>Divisione:</b> si moltiplica per la frazione inversa (capovolta).</li>
<li>Un <b>numero misto</b> (per esempio 2 1/4) è un intero più una frazione. Prima si trasforma in frazione impropria: 9/4.</li>
<li>Alla fine si <b>semplifica</b> con il M.C.D.</li></ul>
<h3>Come inserire i dati</h3>
<ul><li>La prima casella è la parte intera. Lasciatela vuota se non c’è.</li>
<li>La casella piccola in alto è il numeratore, quella in basso il denominatore.</li>
<li>“+ Aggiungi frazione” aggiunge un’altra frazione (fino a 5).</li>
<li>Inserite solo numeri interi. Per 0,5 scrivete 1/2.</li></ul>
<h3>Errori comuni</h3>
<ul><li><b>Sommare i denominatori.</b> 1/2 + 1/3 non fa 2/5 ma 5/6.</li>
<li><b>Dimenticare l’ordine delle operazioni.</b> × e ÷ vengono prima di + e −.</li>
<li><b>Dividere senza capovolgere.</b> 5/6 ÷ 4/3 = 5/6 × 3/4, non 5/6 × 4/3.</li>
<li><b>Denominatore 0.</b> Non si divide per zero: la calcolatrice mostra “Controlla i dati”.</li></ul>''',
 s_faq='Domande frequenti',
 faq=[("Come si sommano frazioni con denominatori diversi?","Si portano allo stesso denominatore. Per 1/2 + 1/3 il denominatore comune è 6: 3/6 + 2/6 = 5/6. Si sommano solo i numeratori."),
 ("Come si moltiplicano le frazioni?","Numeratore per numeratore e denominatore per denominatore. 3/4 × 2/5 = 6/20, cioè 3/10 dopo la semplificazione. Il denominatore comune non serve."),
 ("Come si dividono le frazioni?","Si moltiplica la prima per l’inversa della seconda. 5/6 ÷ 4/3 = 5/6 × 3/4 = 15/24 = 5/8."),
 ("Come si trasforma un numero misto in frazione?","Si moltiplica l’intero per il denominatore e si aggiunge il numeratore. 2 1/4 = (2 × 4 + 1)/4 = 9/4."),
 ("Come si riduce una frazione ai minimi termini?","Si dividono numeratore e denominatore per il loro M.C.D. Per 15/24 il M.C.D. è 3: 15/24 = 5/8."),
 ("Come si trasforma una frazione in numero decimale?","Si divide il numeratore per il denominatore. 3/8 = 3 ÷ 8 = 0,375. Alcune frazioni hanno infinite cifre: 1/3 = 0,333…"),
 ("Come si inserisce una frazione negativa?","Mettete il segno meno davanti alla parte intera (−2 e 1/4 = −9/4) o davanti al numeratore se non c’è parte intera (−1/2).")],
 end='Verificato il {chk} Regole di calcolo con le frazioni (aritmetica scolastica); esempi calcolati con questa calcolatrice.',
 sum='<b>In breve:</b> le frazioni si sommano dopo averle portate allo stesso denominatore (<b>1/2 + 1/3 = 3/6 + 2/6 = 5/6</b>), si moltiplicano numeratore per numeratore e denominatore per denominatore, e si dividono moltiplicando per l’inversa (<b>5/6 ÷ 4/3 = 5/8</b>). La calcolatrice esegue prima × e ÷, poi + e −, e riduce il risultato ai minimi termini.')

L['pt']=dict(P='/pt/fraction-calculator.html',sep=',',chk='4 de dezembro de 2026.',
 title='Calculadora de frações online – somar, subtrair, multiplicar e dividir',
 desc='Some, subtraia, multiplique e divida frações e números mistos: resultado simplificado, número misto e decimal. Exemplos resolvidos passo a passo.',
 how=['3/6 + 2/6','18/8 − 3/8','(3 × 2) / (4 × 5) = 6/20','5/6 × 3/4 = 15/24','primeiro 1/3 × 3/4 = 1/4, depois 1/2 + 1/4','9/12 − 10/12'],
 head=['Conta','Como resolver','Resultado','Número misto','Decimal'],
 note='Todos os resultados foram calculados com esta calculadora e simplificados.',
 lcd_h=['Denominadores','Denominador comum (MMC)','Exemplo'], lcd_ex=['1/2 = 3/6, 1/3 = 2/6','3/4 = 9/12, 5/6 = 10/12','3/8 = 9/24, 5/12 = 10/24','2/5 = 4/10'], andw=' e ',
 by=[('Autor','Calculadoras Hong Life'),('Verificado em','4 de dezembro de 2026'),('Método','fórmula da calculadora')],
 toc=['Calculadora','Exemplos','Denominador comum','Como resolver','Perguntas frequentes'],toct='Nesta página',
 s_ex='Exemplos resolvidos', s_lcd='Denominador comum – tabela rápida',
 lcd_note='O <b>MMC</b> (mínimo múltiplo comum) é o menor número divisível pelos dois denominadores. O <b>MDC</b> (máximo divisor comum) é o maior número que divide o numerador e o denominador; é com ele que se simplifica.',
 s_how='Como fazer contas com frações – passo a passo',
 how_body='''<p><b>Primeiro um exemplo:</b> 1/2 + 1/3. Os denominadores 2 e 3 têm denominador comum 6. 1/2 = 3/6 e 1/3 = 2/6. Total: <b>5/6</b>.</p>
<ul><li>O <b>numerador</b> é o número de cima; o <b>denominador</b>, o de baixo. Em 3/4, o numerador é 3 e o denominador é 4.</li>
<li><b>Soma e subtração:</b> deixe as frações com o mesmo denominador e depois some ou subtraia os numeradores.</li>
<li><b>Multiplicação:</b> numerador × numerador, denominador × denominador.</li>
<li><b>Divisão:</b> repita a primeira e multiplique pelo inverso da segunda.</li>
<li><b>Número misto</b> (por exemplo, 2 1/4) é um inteiro mais uma fração. Antes da conta, vira fração imprópria: 9/4.</li>
<li>No fim, <b>simplifique</b> pelo MDC.</li></ul>
<h3>Como digitar</h3>
<ul><li>A primeira caixa é a parte inteira. Deixe vazia se não houver.</li>
<li>A caixinha de cima é o numerador; a de baixo, o denominador.</li>
<li>“+ Adicionar fração” acrescenta outra fração (até 5).</li>
<li>Use só números inteiros. Para 0,5, digite 1/2.</li></ul>
<h3>Erros comuns</h3>
<ul><li><b>Somar os denominadores.</b> 1/2 + 1/3 não é 2/5, é 5/6.</li>
<li><b>Esquecer a ordem das operações.</b> × e ÷ vêm antes de + e −.</li>
<li><b>Dividir sem inverter.</b> 5/6 ÷ 4/3 = 5/6 × 3/4, e não 5/6 × 4/3.</li>
<li><b>Denominador 0.</b> Não existe divisão por zero: a calculadora mostra “Confira os dados”.</li></ul>''',
 s_faq='Perguntas frequentes',
 faq=[("Como somar frações com denominadores diferentes?","Deixe as frações com o mesmo denominador. Em 1/2 + 1/3, o denominador comum é 6: 3/6 + 2/6 = 5/6. Só os numeradores são somados."),
 ("Como multiplicar frações?","Numerador vezes numerador e denominador vezes denominador. 3/4 × 2/5 = 6/20, que simplificado dá 3/10. Não precisa de MMC."),
 ("Como dividir frações?","Repita a primeira e multiplique pelo inverso da segunda. 5/6 ÷ 4/3 = 5/6 × 3/4 = 15/24 = 5/8."),
 ("Como transformar número misto em fração?","Multiplique o inteiro pelo denominador e some o numerador. 2 1/4 = (2 × 4 + 1)/4 = 9/4."),
 ("Como simplificar uma fração?","Divida numerador e denominador pelo MDC. Em 15/24, o MDC é 3: 15/24 = 5/8."),
 ("Como transformar fração em número decimal?","Divida o numerador pelo denominador. 3/8 = 3 ÷ 8 = 0,375. Algumas frações viram dízimas: 1/3 = 0,333…"),
 ("Como digitar uma fração negativa?","Coloque o sinal de menos antes da parte inteira (−2 e 1/4 = −9/4) ou antes do numerador, se não houver inteiro (−1/2).")],
 end='Verificado em {chk} Regras de operações com frações (aritmética escolar); exemplos calculados com esta calculadora.',
 sum='<b>Resumo:</b> para somar frações, deixe-as com o mesmo denominador (<b>1/2 + 1/3 = 3/6 + 2/6 = 5/6</b>); para multiplicar, numerador × numerador e denominador × denominador; para dividir, multiplique pelo inverso (<b>5/6 ÷ 4/3 = 5/8</b>). A calculadora faz × e ÷ antes de + e − e simplifica o resultado.')

L['ar']=dict(P='/ar/fraction-calculator.html',sep='.',chk='4 ديسمبر 2026.',
 title='حاسبة الكسور – جمع وطرح وضرب وقسمة الكسور والأعداد الكسرية',
 desc='اجمع واطرح واضرب واقسم الكسور والأعداد الكسرية، واحصل على الناتج في أبسط صورة وكعدد كسري وعشري، مع أمثلة محلولة خطوة بخطوة.',
 how=['3/6 + 2/6','18/8 − 3/8','(3 × 2) / (4 × 5) = 6/20','5/6 × 3/4 = 15/24','أولًا 1/3 × 3/4 = 1/4، ثم 1/2 + 1/4','9/12 − 10/12'],
 head=['العملية','طريقة الحل','الناتج','عدد كسري','عشري'],
 note='جميع النواتج محسوبة بهذه الحاسبة ومبسّطة.',
 lcd_h=['المقامات','المقام المشترك (م.م.أ)','مثال'], lcd_ex=['1/2 = 3/6، 1/3 = 2/6','3/4 = 9/12، 5/6 = 10/12','3/8 = 9/24، 5/12 = 10/24','2/5 = 4/10'], andw=' و ',
 by=[('إعداد','حاسبات Hong Life'),('آخر مراجعة','4 ديسمبر 2026'),('الطريقة','معادلة الحاسبة')],
 toc=['الحاسبة','أمثلة','توحيد المقامات','طريقة الحل','أسئلة شائعة'],toct='في هذه الصفحة',
 s_ex='أمثلة محلولة', s_lcd='توحيد المقامات – جدول سريع',
 lcd_note='<b>المضاعف المشترك الأصغر</b> (م.م.أ) هو أصغر عدد يقبل القسمة على المقامين. <b>القاسم المشترك الأكبر</b> (ق.م.أ) هو أكبر عدد يقسم البسط والمقام معًا، وبه نبسّط الكسر.',
 s_how='كيف تحسب الكسور – خطوة بخطوة',
 how_body='''<p><b>مثال أولًا:</b> 1/2 + 1/3. المقام المشترك للعددين 2 و 3 هو 6. إذن 1/2 = 3/6 و 1/3 = 2/6. المجموع <b>5/6</b>.</p>
<ul><li><b>البسط</b> هو العدد في الأعلى، و<b>المقام</b> في الأسفل. في 3/4 البسط 3 والمقام 4.</li>
<li><b>الجمع والطرح:</b> وحّد المقامات، ثم اجمع البسوط أو اطرحها.</li>
<li><b>الضرب:</b> البسط × البسط، والمقام × المقام.</li>
<li><b>القسمة:</b> اقلب الكسر الثاني ثم اضرب.</li>
<li><b>العدد الكسري</b> (مثل 2 1/4) عدد صحيح مع كسر. نحوّله أولًا إلى كسر غير فعلي: 9/4.</li>
<li>في النهاية <b>بسّط</b> الناتج بالقاسم المشترك الأكبر.</li></ul>
<h3>طريقة الإدخال</h3>
<ul><li>الخانة الأولى للعدد الصحيح، اتركها فارغة إن لم يوجد.</li>
<li>الخانة الصغيرة العلوية للبسط، والسفلية للمقام.</li>
<li>زر «+ إضافة كسر» يضيف كسرًا آخر (حتى 5).</li>
<li>أدخل أعدادًا صحيحة فقط. بدل 0.5 اكتب 1/2.</li></ul>
<h3>أخطاء شائعة</h3>
<ul><li><b>جمع المقامات.</b> 1/2 + 1/3 لا تساوي 2/5 بل 5/6.</li>
<li><b>نسيان ترتيب العمليات.</b> الضرب والقسمة قبل الجمع والطرح.</li>
<li><b>القسمة دون قلب الكسر.</b> 5/6 ÷ 4/3 = 5/6 × 3/4 وليس 5/6 × 4/3.</li>
<li><b>المقام صفر.</b> لا قسمة على صفر، وستعرض الحاسبة «تحقق من الإدخال».</li></ul>''',
 s_faq='أسئلة شائعة',
 faq=[("كيف أجمع كسرين مقاماهما مختلفان؟","وحّد المقامات أولًا. في 1/2 + 1/3 المقام المشترك 6، إذن 3/6 + 2/6 = 5/6. نجمع البسوط فقط ويبقى المقام كما هو."),
 ("كيف أضرب الكسور؟","البسط في البسط والمقام في المقام. 3/4 × 2/5 = 6/20، وبعد التبسيط 3/10. لا نحتاج إلى توحيد المقامات."),
 ("كيف أقسم كسرًا على كسر؟","اضرب الكسر الأول في مقلوب الثاني. 5/6 ÷ 4/3 = 5/6 × 3/4 = 15/24 = 5/8."),
 ("كيف أحوّل العدد الكسري إلى كسر؟","اضرب العدد الصحيح في المقام ثم أضف البسط. 2 1/4 = (2 × 4 + 1)/4 = 9/4."),
 ("كيف أبسّط الكسر؟","اقسم البسط والمقام على القاسم المشترك الأكبر. في 15/24 هو 3، إذن 15/24 = 5/8."),
 ("كيف أحوّل الكسر إلى عدد عشري؟","اقسم البسط على المقام. 3/8 = 3 ÷ 8 = 0.375. بعض الكسور لا تنتهي: 1/3 = 0.333…"),
 ("كيف أُدخل كسرًا سالبًا؟","ضع علامة السالب قبل العدد الصحيح (−2 و 1/4 = −9/4) أو قبل البسط إن لم يوجد عدد صحيح (−1/2).")],
 end='آخر مراجعة: {chk} قواعد العمليات على الكسور من الحساب المدرسي، والأمثلة محسوبة بهذه الحاسبة.',
 sum='<b>باختصار:</b> نجمع الكسور بعد توحيد المقامات (<span dir="ltr">1/2 + 1/3 = 3/6 + 2/6 = 5/6</span>)، ونضربها بضرب البسط في البسط والمقام في المقام، ونقسمها بالضرب في مقلوب الكسر الثاني (<span dir="ltr">5/6 ÷ 4/3 = 5/8</span>). تُجري الحاسبة الضرب والقسمة قبل الجمع والطرح وتبسّط الناتج.')

L['de']=dict(P='/de/fraction-calculator.html',sep=',',chk='5. Dezember 2026.',
 title='Bruchrechner online – Brüche addieren, subtrahieren, multiplizieren, dividieren',
 desc='Brüche und gemischte Zahlen addieren, subtrahieren, multiplizieren und dividieren. Ergebnis gekürzt, als gemischte Zahl und Dezimalzahl – mit Rechenweg.',
 how=['3/6 + 2/6','18/8 − 3/8','(3 · 2) / (4 · 5) = 6/20','5/6 × 3/4 = 15/24','zuerst 1/3 × 3/4 = 1/4, dann 1/2 + 1/4','9/12 − 10/12'],
 head=['Aufgabe','So rechnet man','Ergebnis','Gemischte Zahl','Dezimalzahl'],
 note='Alle Ergebnisse wurden mit diesem Rechner berechnet und gekürzt.',
 lcd_h=['Nenner','Hauptnenner (kgV)','Beispiel'], lcd_ex=['1/2 = 3/6, 1/3 = 2/6','3/4 = 9/12, 5/6 = 10/12','3/8 = 9/24, 5/12 = 10/24','2/5 = 4/10'], andw=' und ',
 by=[('Von','Hong Life Rechner'),('Geprüft','5. Dezember 2026'),('Methode','Formel des Rechners')],
 toc=['Rechner','Beispiele','Hauptnenner','Rechenweg','Häufige Fragen'],toct='Auf dieser Seite',
 s_ex='Beispiele mit Lösung', s_lcd='Hauptnenner – Spickzettel',
 lcd_note='Das <b>kgV</b> (kleinstes gemeinsames Vielfaches) ist die kleinste Zahl, die durch beide Nenner teilbar ist – das ist der Hauptnenner. Der <b>ggT</b> (größter gemeinsamer Teiler) ist die größte Zahl, durch die Zähler und Nenner teilbar sind; durch ihn wird gekürzt.',
 s_how='Bruchrechnen Schritt für Schritt',
 how_body='''<p><b>Zuerst ein Beispiel:</b> 1/2 + 1/3. Die Nenner 2 und 3 haben den Hauptnenner 6. 1/2 = 3/6 und 1/3 = 2/6. Zusammen: <b>5/6</b>.</p>
<ul><li>Der <b>Zähler</b> steht oben, der <b>Nenner</b> unten. Bei 3/4 ist 3 der Zähler und 4 der Nenner.</li>
<li><b>Addieren und Subtrahieren:</b> Brüche auf den gleichen Nenner bringen (<b>erweitern</b>), dann nur die Zähler addieren oder subtrahieren.</li>
<li><b>Multiplizieren:</b> Zähler mal Zähler, Nenner mal Nenner.</li>
<li><b>Dividieren:</b> mit dem <b>Kehrwert</b> des zweiten Bruchs malnehmen. Der Kehrwert von 4/3 ist 3/4.</li>
<li>Eine <b>gemischte Zahl</b> (z. B. 2 1/4) ist eine ganze Zahl plus ein Bruch. Vor dem Rechnen wird sie zum unechten Bruch: 9/4.</li>
<li>Zum Schluss wird das Ergebnis mit dem ggT <b>gekürzt</b>.</li></ul>
<h3>So geben Sie Brüche ein</h3>
<ul><li>Das erste Feld ist die ganze Zahl. Lassen Sie es leer, wenn es keine gibt.</li>
<li>Das kleine obere Feld ist der Zähler, das untere der Nenner.</li>
<li>„+ Bruch hinzufügen“ fügt einen weiteren Bruch hinzu (bis zu 5).</li>
<li>Nur ganze Zahlen eingeben. Statt 0,5 tippen Sie 1/2.</li></ul>
<h3>Typische Fehler</h3>
<ul><li><b>Nenner addieren.</b> 1/2 + 1/3 ist nicht 2/5, sondern 5/6.</li>
<li><b>Punkt vor Strich vergessen.</b> Mal und geteilt kommen vor plus und minus.</li>
<li><b>Ohne Kehrwert teilen.</b> 5/6 : 4/3 = 5/6 · 3/4, nicht 5/6 · 4/3.</li>
<li><b>Nenner 0.</b> Durch null kann man nicht teilen – der Rechner zeigt „Eingabe prüfen“.</li></ul>''',
 s_faq='Häufige Fragen',
 faq=[("Wie addiert man Brüche mit verschiedenen Nennern?","Erst auf den Hauptnenner bringen. Bei 1/2 + 1/3 ist der Hauptnenner 6: 3/6 + 2/6 = 5/6. Nur die Zähler werden addiert, der Nenner bleibt."),
 ("Wie multipliziert man Brüche?","Zähler mal Zähler und Nenner mal Nenner. 3/4 · 2/5 = 6/20, gekürzt 3/10. Einen Hauptnenner braucht man dafür nicht."),
 ("Wie teilt man einen Bruch durch einen Bruch?","Man multipliziert mit dem Kehrwert des zweiten Bruchs. 5/6 : 4/3 = 5/6 · 3/4 = 15/24 = 5/8."),
 ("Wie wandelt man eine gemischte Zahl in einen Bruch um?","Ganze Zahl mal Nenner, dann den Zähler dazuzählen. 2 1/4 = (2 · 4 + 1)/4 = 9/4."),
 ("Wie kürzt man einen Bruch?","Zähler und Nenner durch ihren ggT teilen. Bei 15/24 ist der ggT 3, also 15/24 = 5/8."),
 ("Wie wird ein Bruch zur Dezimalzahl?","Zähler durch Nenner teilen. 3/8 = 3 : 8 = 0,375. Manche Brüche haben unendlich viele Stellen: 1/3 = 0,333…"),
 ("Wie gebe ich einen negativen Bruch ein?","Setzen Sie das Minus vor die ganze Zahl (−2 und 1/4 = −9/4) oder vor den Zähler, wenn es keine ganze Zahl gibt (−1/2).")],
 end='Geprüft am {chk} Regeln der Bruchrechnung (Schulmathematik); alle Beispiele mit diesem Rechner berechnet.',
 sum='<b>Kurz gesagt:</b> Brüche addiert man nach dem Gleichnamig-Machen (<b>1/2 + 1/3 = 3/6 + 2/6 = 5/6</b>), multipliziert Zähler mit Zähler und Nenner mit Nenner und teilt, indem man mit dem Kehrwert malnimmt (<b>5/6 : 4/3 = 5/8</b>). Der Rechner beachtet Punkt vor Strich und kürzt das Ergebnis.')

L['nl']=dict(P='/nl/fraction-calculator.html',sep=',',chk='5 december 2026.',
 title='Breuken rekenmachine – breuken optellen, aftrekken, vermenigvuldigen, delen',
 desc='Tel breuken en gemengde getallen op, trek af, vermenigvuldig en deel. Uitkomst vereenvoudigd, als gemengd getal en als kommagetal. Met uitgewerkte voorbeelden.',
 how=['3/6 + 2/6','18/8 − 3/8','(3 × 2) / (4 × 5) = 6/20','5/6 × 3/4 = 15/24','eerst 1/3 × 3/4 = 1/4, dan 1/2 + 1/4','9/12 − 10/12'],
 head=['Som','Zo reken je','Uitkomst','Gemengd getal','Kommagetal'],
 note='Alle uitkomsten zijn met deze rekenmachine berekend en vereenvoudigd.',
 lcd_h=['Noemers','Gelijke noemer (kgv)','Voorbeeld'], lcd_ex=['1/2 = 3/6, 1/3 = 2/6','3/4 = 9/12, 5/6 = 10/12','3/8 = 9/24, 5/12 = 10/24','2/5 = 4/10'], andw=' en ',
 by=[('Door','Hong Life Rekenhulpen'),('Gecontroleerd','5 december 2026'),('Methode','formule van de rekenmachine')],
 toc=['Rekenmachine','Voorbeelden','Gelijknamig maken','Zo reken je','Veelgestelde vragen'],toct='Op deze pagina',
 s_ex='Uitgewerkte voorbeelden', s_lcd='Gelijknamig maken – spiekbriefje',
 lcd_note='Het <b>kgv</b> (kleinste gemene veelvoud) is het kleinste getal dat door beide noemers deelbaar is. De <b>ggd</b> (grootste gemene deler) is het grootste getal waardoor teller en noemer allebei deelbaar zijn; daarmee vereenvoudig je.',
 s_how='Rekenen met breuken – stap voor stap',
 how_body='''<p><b>Eerst een voorbeeld:</b> 1/2 + 1/3. De noemers 2 en 3 worden allebei 6. 1/2 = 3/6 en 1/3 = 2/6. Samen <b>5/6</b>.</p>
<ul><li>De <b>teller</b> staat boven, de <b>noemer</b> onder. In 3/4 is 3 de teller en 4 de noemer.</li>
<li><b>Optellen en aftrekken:</b> maak de breuken eerst <b>gelijknamig</b> (dezelfde noemer), en tel dan alleen de tellers op of trek ze af.</li>
<li><b>Vermenigvuldigen:</b> teller × teller, noemer × noemer.</li>
<li><b>Delen:</b> vermenigvuldig met het <b>omgekeerde</b> van de tweede breuk. Het omgekeerde van 4/3 is 3/4.</li>
<li>Een <b>gemengd getal</b> (bijvoorbeeld 2 1/4) is een heel getal plus een breuk. Vóór het rekenen wordt het een gewone breuk: 9/4.</li>
<li>Tot slot <b>vereenvoudig</b> je de uitkomst met de ggd.</li></ul>
<h3>Zo vul je het in</h3>
<ul><li>Het eerste vak is het hele getal. Laat het leeg als er geen is.</li>
<li>Het kleine bovenste vak is de teller, het onderste de noemer.</li>
<li>“+ Breuk toevoegen” zet er nog een breuk bij (tot 5).</li>
<li>Typ alleen hele getallen. Voor 0,5 typ je 1/2.</li></ul>
<h3>Veelgemaakte fouten</h3>
<ul><li><b>Noemers optellen.</b> 1/2 + 1/3 is niet 2/5 maar 5/6.</li>
<li><b>Volgorde vergeten.</b> Keer en delen gaan vóór plus en min.</li>
<li><b>Delen zonder omdraaien.</b> 5/6 : 4/3 = 5/6 × 3/4, niet 5/6 × 4/3.</li>
<li><b>Noemer 0.</b> Delen door nul kan niet; de rekenmachine toont “Controleer de invoer”.</li></ul>''',
 s_faq='Veelgestelde vragen',
 faq=[("Hoe tel je breuken op met verschillende noemers?","Maak ze eerst gelijknamig. Bij 1/2 + 1/3 is de gelijke noemer 6: 3/6 + 2/6 = 5/6. Je telt alleen de tellers op; de noemer blijft hetzelfde."),
 ("Hoe vermenigvuldig je breuken?","Teller keer teller en noemer keer noemer. 3/4 × 2/5 = 6/20, vereenvoudigd 3/10. Gelijknamig maken is hier niet nodig."),
 ("Hoe deel je een breuk door een breuk?","Vermenigvuldig met het omgekeerde van de tweede breuk. 5/6 : 4/3 = 5/6 × 3/4 = 15/24 = 5/8."),
 ("Hoe maak je van een gemengd getal een breuk?","Vermenigvuldig het hele getal met de noemer en tel de teller erbij op. 2 1/4 = (2 × 4 + 1)/4 = 9/4."),
 ("Hoe vereenvoudig je een breuk?","Deel teller en noemer door hun ggd. Bij 15/24 is de ggd 3, dus 15/24 = 5/8."),
 ("Hoe reken je een breuk om naar een kommagetal?","Deel de teller door de noemer. 3/8 = 3 : 8 = 0,375. Sommige breuken gaan oneindig door: 1/3 = 0,333…"),
 ("Hoe voer ik een negatieve breuk in?","Zet het minteken voor het hele getal (−2 en 1/4 = −9/4) of voor de teller als er geen heel getal is (−1/2).")],
 end='Gecontroleerd op {chk} Rekenregels voor breuken uit de schoolwiskunde; alle voorbeelden berekend met deze rekenmachine.',
 sum='<b>Kort antwoord:</b> breuken tel je op nadat je ze gelijknamig hebt gemaakt (<b>1/2 + 1/3 = 3/6 + 2/6 = 5/6</b>). Vermenigvuldigen: teller × teller en noemer × noemer. Delen: keer het omgekeerde (<b>5/6 : 4/3 = 5/8</b>). De rekenmachine doet keer en delen vóór plus en min en vereenvoudigt de uitkomst.')

L['es']=dict(P='/es/fraction-calculator.html',sep=',',chk='5 de diciembre de 2026.',
 title='Calculadora de fracciones – sumar, restar, multiplicar y dividir fracciones',
 desc='Suma, resta, multiplica y divide fracciones y números mixtos. Resultado simplificado, como número mixto y decimal, con ejemplos resueltos paso a paso.',
 how=['3/6 + 2/6','18/8 − 3/8','(3 × 2) / (4 × 5) = 6/20','5/6 × 3/4 = 15/24','primero 1/3 × 3/4 = 1/4, luego 1/2 + 1/4','9/12 − 10/12'],
 head=['Operación','Cómo se resuelve','Resultado','Número mixto','Decimal'],
 note='Todos los resultados se calcularon con esta calculadora y están simplificados.',
 lcd_h=['Denominadores','Denominador común (mcm)','Ejemplo'], lcd_ex=['1/2 = 3/6, 1/3 = 2/6','3/4 = 9/12, 5/6 = 10/12','3/8 = 9/24, 5/12 = 10/24','2/5 = 4/10'], andw=' y ',
 by=[('Autor','Calculadoras Hong Life'),('Revisado','5 de diciembre de 2026'),('Método','fórmula de la calculadora')],
 toc=['Calculadora','Ejemplos','Denominador común','Cómo se resuelve','Preguntas frecuentes'],toct='En esta página',
 s_ex='Ejemplos resueltos', s_lcd='Denominador común – chuleta',
 lcd_note='El <b>mcm</b> (mínimo común múltiplo) es el número más pequeño que se puede dividir entre los dos denominadores. El <b>MCD</b> (máximo común divisor) es el número más grande que divide al numerador y al denominador; con él se simplifica.',
 s_how='Cómo operar con fracciones – paso a paso',
 how_body='''<p><b>Primero un ejemplo:</b> 1/2 + 1/3. Los denominadores 2 y 3 tienen como denominador común 6. 1/2 = 3/6 y 1/3 = 2/6. En total, <b>5/6</b>.</p>
<ul><li>El <b>numerador</b> es el número de arriba y el <b>denominador</b>, el de abajo. En 3/4, el numerador es 3 y el denominador, 4.</li>
<li><b>Suma y resta:</b> pon las fracciones con el mismo denominador y después suma o resta solo los numeradores.</li>
<li><b>Multiplicación:</b> numerador × numerador y denominador × denominador.</li>
<li><b>División:</b> multiplica por la <b>inversa</b> de la segunda fracción (o multiplica en cruz). La inversa de 4/3 es 3/4.</li>
<li>Un <b>número mixto</b> (por ejemplo, 2 1/4) es un entero más una fracción. Antes de operar se pasa a fracción impropia: 9/4.</li>
<li>Al final se <b>simplifica</b> con el MCD hasta llegar a la fracción irreducible.</li></ul>
<h3>Cómo escribir los datos</h3>
<ul><li>La primera casilla es la parte entera. Déjala vacía si no hay.</li>
<li>La casilla pequeña de arriba es el numerador y la de abajo, el denominador.</li>
<li>«+ Añadir fracción» añade otra fracción (hasta 5).</li>
<li>Escribe solo números enteros. Para 0,5, escribe 1/2.</li></ul>
<h3>Errores frecuentes</h3>
<ul><li><b>Sumar los denominadores.</b> 1/2 + 1/3 no es 2/5, sino 5/6.</li>
<li><b>Olvidar la jerarquía de operaciones.</b> × y ÷ van antes que + y −.</li>
<li><b>Dividir sin invertir.</b> 5/6 ÷ 4/3 = 5/6 × 3/4, no 5/6 × 4/3.</li>
<li><b>Denominador 0.</b> No se puede dividir entre cero; la calculadora muestra «Revisa los datos».</li></ul>''',
 s_faq='Preguntas frecuentes',
 faq=[("¿Cómo se suman fracciones con distinto denominador?","Primero se busca un denominador común. En 1/2 + 1/3 es 6: 3/6 + 2/6 = 5/6. Solo se suman los numeradores; el denominador se queda igual."),
 ("¿Cómo se multiplican fracciones?","Numerador por numerador y denominador por denominador. 3/4 × 2/5 = 6/20, que simplificado es 3/10. No hace falta denominador común."),
 ("¿Cómo se dividen fracciones?","Se multiplica la primera por la inversa de la segunda. 5/6 ÷ 4/3 = 5/6 × 3/4 = 15/24 = 5/8."),
 ("¿Cómo se pasa un número mixto a fracción?","Se multiplica el entero por el denominador y se suma el numerador. 2 1/4 = (2 × 4 + 1)/4 = 9/4."),
 ("¿Cómo se simplifica una fracción?","Se dividen numerador y denominador entre su MCD. En 15/24 el MCD es 3, así que 15/24 = 5/8."),
 ("¿Cómo se pasa una fracción a decimal?","Se divide el numerador entre el denominador. 3/8 = 3 ÷ 8 = 0,375. Algunas fracciones dan decimales periódicos: 1/3 = 0,333…"),
 ("¿Cómo escribo una fracción negativa?","Pon el signo menos delante de la parte entera (−2 y 1/4 = −9/4) o delante del numerador si no hay entero (−1/2).")],
 end='Revisado el {chk} Reglas de operaciones con fracciones (aritmética escolar); ejemplos calculados con esta calculadora.',
 sum='<b>En resumen:</b> las fracciones se suman tras ponerlas con el mismo denominador (<b>1/2 + 1/3 = 3/6 + 2/6 = 5/6</b>), se multiplican numerador por numerador y denominador por denominador, y se dividen multiplicando por la inversa (<b>5/6 ÷ 4/3 = 5/8</b>). La calculadora hace × y ÷ antes que + y − y simplifica el resultado.')

L['vn']=dict(P='/vn/fraction-calculator.html',sep=',',chk='5/12/2026.',
 title='Máy tính phân số – cộng, trừ, nhân, chia phân số và hỗn số',
 desc='Cộng, trừ, nhân, chia phân số và hỗn số. Kết quả là phân số tối giản, hỗn số và số thập phân. Có ví dụ giải từng bước.',
 how=['3/6 + 2/6','18/8 − 3/8','(3 × 2) / (4 × 5) = 6/20','5/6 × 3/4 = 15/24','trước 1/3 × 3/4 = 1/4, sau đó 1/2 + 1/4','9/12 − 10/12'],
 head=['Phép tính','Cách làm','Kết quả','Hỗn số','Thập phân'],
 note='Mọi kết quả đều được tính bằng máy tính này và đã rút gọn.',
 lcd_h=['Mẫu số','Mẫu số chung (BCNN)','Ví dụ'], lcd_ex=['1/2 = 3/6, 1/3 = 2/6','3/4 = 9/12, 5/6 = 10/12','3/8 = 9/24, 5/12 = 10/24','2/5 = 4/10'], andw=' và ',
 by=[('Biên soạn','Máy tính Hong Life'),('Kiểm tra','5/12/2026'),('Cách tính','công thức của máy tính')],
 toc=['Máy tính','Ví dụ','Quy đồng mẫu số','Cách làm','Câu hỏi thường gặp'],toct='Trên trang này',
 s_ex='Ví dụ có lời giải', s_lcd='Quy đồng mẫu số – bảng nhanh',
 lcd_note='<b>BCNN</b> (bội chung nhỏ nhất) là số nhỏ nhất chia hết cho cả hai mẫu số. <b>ƯCLN</b> (ước chung lớn nhất) là số lớn nhất mà cả tử số và mẫu số đều chia hết; dùng nó để rút gọn phân số.',
 s_how='Cách tính phân số – từng bước',
 how_body='''<p><b>Ví dụ trước:</b> 1/2 + 1/3. Mẫu số 2 và 3 có mẫu số chung là 6. 1/2 = 3/6 và 1/3 = 2/6. Cộng lại được <b>5/6</b>.</p>
<ul><li><b>Tử số</b> là số ở trên, <b>mẫu số</b> là số ở dưới. Trong 3/4, tử số là 3, mẫu số là 4.</li>
<li><b>Cộng và trừ:</b> <b>quy đồng mẫu số</b> (đưa về cùng mẫu), rồi cộng hoặc trừ các tử số.</li>
<li><b>Nhân:</b> tử nhân tử, mẫu nhân mẫu.</li>
<li><b>Chia:</b> nhân với <b>phân số đảo ngược</b> của phân số thứ hai. Đảo ngược của 4/3 là 3/4.</li>
<li><b>Hỗn số</b> (ví dụ 2 1/4) gồm phần nguyên và phân số. Trước khi tính, đổi ra phân số: 9/4.</li>
<li>Cuối cùng <b>rút gọn</b> bằng ƯCLN để được phân số tối giản.</li></ul>
<h3>Cách nhập</h3>
<ul><li>Ô đầu tiên là phần nguyên. Không có thì để trống.</li>
<li>Ô nhỏ phía trên là tử số, ô phía dưới là mẫu số.</li>
<li>Nút “+ Thêm phân số” thêm một phân số nữa (tối đa 5).</li>
<li>Chỉ nhập số nguyên. Thay vì 0,5 hãy nhập 1/2.</li></ul>
<h3>Lỗi hay gặp</h3>
<ul><li><b>Cộng cả mẫu số.</b> 1/2 + 1/3 không phải 2/5 mà là 5/6.</li>
<li><b>Quên thứ tự phép tính.</b> Nhân, chia làm trước; cộng, trừ làm sau.</li>
<li><b>Chia mà không đảo ngược.</b> 5/6 : 4/3 = 5/6 × 3/4, không phải 5/6 × 4/3.</li>
<li><b>Mẫu số bằng 0.</b> Không chia được cho 0; máy tính sẽ báo “Kiểm tra lại số liệu”.</li></ul>''',
 s_faq='Câu hỏi thường gặp',
 faq=[("Cộng hai phân số khác mẫu thế nào?","Quy đồng mẫu số trước. Với 1/2 + 1/3, mẫu số chung là 6: 3/6 + 2/6 = 5/6. Chỉ cộng tử số, giữ nguyên mẫu số."),
 ("Nhân phân số thế nào?","Tử nhân tử, mẫu nhân mẫu. 3/4 × 2/5 = 6/20, rút gọn được 3/10. Không cần quy đồng."),
 ("Chia phân số cho phân số thế nào?","Nhân phân số thứ nhất với phân số đảo ngược của phân số thứ hai. 5/6 : 4/3 = 5/6 × 3/4 = 15/24 = 5/8."),
 ("Đổi hỗn số ra phân số thế nào?","Lấy phần nguyên nhân mẫu số rồi cộng tử số. 2 1/4 = (2 × 4 + 1)/4 = 9/4."),
 ("Rút gọn phân số thế nào?","Chia cả tử và mẫu cho ƯCLN của chúng. Với 15/24, ƯCLN là 3, nên 15/24 = 5/8."),
 ("Đổi phân số ra số thập phân thế nào?","Lấy tử số chia cho mẫu số. 3/8 = 3 : 8 = 0,375. Có phân số cho số thập phân vô hạn tuần hoàn: 1/3 = 0,333…"),
 ("Nhập phân số âm thế nào?","Đặt dấu trừ trước phần nguyên (−2 và 1/4 = −9/4), hoặc trước tử số nếu không có phần nguyên (−1/2).")],
 end='Kiểm tra ngày {chk} Quy tắc tính phân số theo toán phổ thông; mọi ví dụ được tính bằng máy tính này.',
 sum='<b>Tóm tắt:</b> muốn cộng phân số, hãy quy đồng mẫu số trước (<b>1/2 + 1/3 = 3/6 + 2/6 = 5/6</b>). Nhân: tử nhân tử, mẫu nhân mẫu. Chia: nhân với phân số đảo ngược (<b>5/6 : 4/3 = 5/8</b>). Máy tính làm nhân, chia trước rồi mới cộng, trừ và tự rút gọn kết quả.')

L['my']=dict(P='/my/kalkulator-pecahan.html',sep='.',chk='5 Disember 2026.',
 title='Kalkulator Pecahan – Tambah, Tolak, Darab, Bahagi Pecahan & Nombor Bercampur',
 desc='Tambah, tolak, darab dan bahagi pecahan serta nombor bercampur. Jawapan dalam bentuk termudah, nombor bercampur dan perpuluhan, dengan contoh langkah demi langkah.',
 how=['3/6 + 2/6','18/8 − 3/8','(3 × 2) / (4 × 5) = 6/20','5/6 × 3/4 = 15/24','mula-mula 1/3 × 3/4 = 1/4, kemudian 1/2 + 1/4','9/12 − 10/12'],
 head=['Soalan','Cara kira','Jawapan','Nombor bercampur','Perpuluhan'],
 note='Semua jawapan dikira dengan kalkulator ini dan sudah dipermudahkan.',
 lcd_h=['Penyebut','Penyebut sama (GSTK)','Contoh'], lcd_ex=['1/2 = 3/6, 1/3 = 2/6','3/4 = 9/12, 5/6 = 10/12','3/8 = 9/24, 5/12 = 10/24','2/5 = 4/10'], andw=' dan ',
 by=[('Disediakan oleh','Kalkulator Hong Life'),('Disemak','5 Disember 2026'),('Kaedah','formula kalkulator')],
 toc=['Kalkulator','Contoh','Menyamakan penyebut','Cara kira','Soalan lazim'],toct='Dalam halaman ini',
 s_ex='Contoh dengan jawapan', s_lcd='Menyamakan penyebut – jadual ringkas',
 lcd_note='<b>GSTK</b> (gandaan sepunya terkecil) ialah nombor paling kecil yang boleh dibahagi oleh kedua-dua penyebut. <b>FSTB</b> (faktor sepunya terbesar) ialah nombor paling besar yang membahagi pengangka dan penyebut; gunakan ia untuk mempermudahkan pecahan.',
 s_how='Cara mengira pecahan – langkah demi langkah',
 how_body='''<p><b>Contoh dahulu:</b> 1/2 + 1/3. Penyebut 2 dan 3 boleh disamakan menjadi 6. 1/2 = 3/6 dan 1/3 = 2/6. Jumlahnya <b>5/6</b>.</p>
<ul><li><b>Pengangka</b> ialah nombor di atas, <b>penyebut</b> di bawah. Dalam 3/4, pengangka ialah 3 dan penyebut ialah 4.</li>
<li><b>Tambah dan tolak:</b> samakan penyebut dahulu, kemudian tambah atau tolak pengangka sahaja.</li>
<li><b>Darab:</b> pengangka × pengangka, penyebut × penyebut.</li>
<li><b>Bahagi:</b> terbalikkan pecahan kedua, kemudian darab. Salingan 4/3 ialah 3/4.</li>
<li><b>Nombor bercampur</b> (contohnya 2 1/4) ialah nombor bulat dan pecahan. Sebelum mengira, tukar kepada pecahan tak wajar: 9/4.</li>
<li>Akhir sekali, <b>permudahkan</b> jawapan dengan FSTB.</li></ul>
<h3>Cara memasukkan nombor</h3>
<ul><li>Kotak pertama ialah nombor bulat. Biarkan kosong jika tiada.</li>
<li>Kotak kecil di atas ialah pengangka, kotak di bawah ialah penyebut.</li>
<li>Butang “+ Tambah pecahan” menambah satu lagi pecahan (sehingga 5).</li>
<li>Masukkan nombor bulat sahaja. Untuk 0.5, taip 1/2.</li></ul>
<h3>Kesilapan biasa</h3>
<ul><li><b>Menambah penyebut.</b> 1/2 + 1/3 bukan 2/5, tetapi 5/6.</li>
<li><b>Lupa susunan operasi.</b> Darab dan bahagi dibuat sebelum tambah dan tolak.</li>
<li><b>Bahagi tanpa menterbalikkan.</b> 5/6 ÷ 4/3 = 5/6 × 3/4, bukan 5/6 × 4/3.</li>
<li><b>Penyebut 0.</b> Tidak boleh bahagi dengan sifar; kalkulator akan memaparkan “Semak input”.</li></ul>''',
 s_faq='Soalan lazim',
 faq=[("Bagaimana menambah pecahan yang penyebutnya berbeza?","Samakan penyebut dahulu. Untuk 1/2 + 1/3, penyebut sama ialah 6: 3/6 + 2/6 = 5/6. Hanya pengangka ditambah; penyebut kekal."),
 ("Bagaimana mendarab pecahan?","Pengangka darab pengangka, penyebut darab penyebut. 3/4 × 2/5 = 6/20, dipermudahkan menjadi 3/10. Tidak perlu menyamakan penyebut."),
 ("Bagaimana membahagi pecahan dengan pecahan?","Darab pecahan pertama dengan salingan pecahan kedua. 5/6 ÷ 4/3 = 5/6 × 3/4 = 15/24 = 5/8."),
 ("Bagaimana menukar nombor bercampur kepada pecahan tak wajar?","Darab nombor bulat dengan penyebut, kemudian tambah pengangka. 2 1/4 = (2 × 4 + 1)/4 = 9/4."),
 ("Bagaimana mempermudahkan pecahan?","Bahagi pengangka dan penyebut dengan FSTB. Untuk 15/24, FSTB ialah 3, jadi 15/24 = 5/8."),
 ("Bagaimana menukar pecahan kepada perpuluhan?","Bahagi pengangka dengan penyebut. 3/8 = 3 ÷ 8 = 0.375. Ada pecahan yang perpuluhannya berulang tanpa henti: 1/3 = 0.333…"),
 ("Bagaimana memasukkan pecahan negatif?","Letakkan tanda tolak di depan nombor bulat (−2 dan 1/4 = −9/4) atau di depan pengangka jika tiada nombor bulat (−1/2).")],
 end='Disemak pada {chk} Peraturan operasi pecahan (matematik sekolah); semua contoh dikira dengan kalkulator ini.',
 sum='<b>Ringkasnya:</b> pecahan ditambah selepas penyebutnya disamakan (<b>1/2 + 1/3 = 3/6 + 2/6 = 5/6</b>), didarab dengan pengangka × pengangka dan penyebut × penyebut, dan dibahagi dengan mendarab salingannya (<b>5/6 ÷ 4/3 = 5/8</b>). Kalkulator membuat darab dan bahagi dahulu, kemudian tambah dan tolak, lalu mempermudahkan jawapan.')

L['se']=dict(P='/se/brakraknare.html',sep=',',chk='5 december 2026.',
 title='Bråkräknare – addera, subtrahera, multiplicera och dividera bråk',
 desc='Räkna med bråk och blandade tal: addition, subtraktion, multiplikation och division. Svaret förkortat, i blandad form och som decimaltal – med uträkningar.',
 how=['3/6 + 2/6','18/8 − 3/8','(3 · 2) / (4 · 5) = 6/20','5/6 × 3/4 = 15/24','först 1/3 × 3/4 = 1/4, sedan 1/2 + 1/4','9/12 − 10/12'],
 head=['Uppgift','Så räknar du','Svar','Blandad form','Decimaltal'],
 note='Alla svar är uträknade med den här räknaren och förkortade.',
 lcd_h=['Nämnare','Gemensam nämnare (MGN)','Exempel'], lcd_ex=['1/2 = 3/6, 1/3 = 2/6','3/4 = 9/12, 5/6 = 10/12','3/8 = 9/24, 5/12 = 10/24','2/5 = 4/10'], andw=' och ',
 by=[('Av','Hong Life Räknare'),('Kontrollerad','5 december 2026'),('Metod','räknarens formel')],
 toc=['Räknare','Exempel','Gemensam nämnare','Så räknar du','Vanliga frågor'],toct='På den här sidan',
 s_ex='Exempel med svar', s_lcd='Gemensam nämnare – fusklapp',
 lcd_note='<b>MGN</b> (minsta gemensamma nämnare) är det minsta tal som båda nämnarna går jämnt upp i. <b>SGD</b> (största gemensamma delare) är det största tal som både täljare och nämnare kan delas med; med det förkortar du bråket.',
 s_how='Räkna med bråk – steg för steg',
 how_body='''<p><b>Först ett exempel:</b> 1/2 + 1/3. Nämnarna 2 och 3 har den gemensamma nämnaren 6. 1/2 = 3/6 och 1/3 = 2/6. Tillsammans <b>5/6</b>.</p>
<ul><li><b>Täljaren</b> står överst och <b>nämnaren</b> underst. I 3/4 är 3 täljaren och 4 nämnaren.</li>
<li><b>Addition och subtraktion:</b> <b>förläng</b> bråken så att de får samma nämnare, och räkna sedan bara med täljarna.</li>
<li><b>Multiplikation:</b> täljare · täljare och nämnare · nämnare.</li>
<li><b>Division:</b> multiplicera med det <b>inverterade</b> värdet av det andra bråket. 4/3 inverterat är 3/4.</li>
<li>Ett <b>blandat tal</b> (till exempel 2 1/4) är ett heltal plus ett bråk. Före uträkningen görs det om till ett bråk: 9/4.</li>
<li>Till sist <b>förkortar</b> du svaret med SGD.</li></ul>
<h3>Så fyller du i</h3>
<ul><li>Den första rutan är heltalet. Lämna den tom om det inte finns något.</li>
<li>Den lilla övre rutan är täljaren och den undre nämnaren.</li>
<li>”+ Lägg till bråk” lägger till ett bråk till (upp till 5).</li>
<li>Skriv bara heltal. I stället för 0,5 skriver du 1/2.</li></ul>
<h3>Vanliga misstag</h3>
<ul><li><b>Att addera nämnarna.</b> 1/2 + 1/3 är inte 2/5 utan 5/6.</li>
<li><b>Att glömma prioriteringsreglerna.</b> Gånger och delat räknas före plus och minus.</li>
<li><b>Att dela utan att invertera.</b> 5/6 ÷ 4/3 = 5/6 · 3/4, inte 5/6 · 4/3.</li>
<li><b>Nämnaren 0.</b> Man kan inte dela med noll; räknaren visar ”Kontrollera inmatningen”.</li></ul>''',
 s_faq='Vanliga frågor',
 faq=[("Hur adderar man bråk med olika nämnare?","Ge bråken samma nämnare först. För 1/2 + 1/3 är den gemensamma nämnaren 6: 3/6 + 2/6 = 5/6. Bara täljarna adderas; nämnaren är kvar."),
 ("Hur multiplicerar man bråk?","Täljare gånger täljare och nämnare gånger nämnare. 3/4 · 2/5 = 6/20, förkortat 3/10. Någon gemensam nämnare behövs inte."),
 ("Hur delar man ett bråk med ett bråk?","Multiplicera det första bråket med det andra bråket inverterat. 5/6 ÷ 4/3 = 5/6 · 3/4 = 15/24 = 5/8."),
 ("Hur gör man om ett blandat tal till bråk?","Multiplicera heltalet med nämnaren och lägg till täljaren. 2 1/4 = (2 · 4 + 1)/4 = 9/4."),
 ("Hur förkortar man ett bråk?","Dela täljare och nämnare med deras SGD. För 15/24 är SGD 3, så 15/24 = 5/8."),
 ("Hur gör man om ett bråk till decimaltal?","Dela täljaren med nämnaren. 3/8 = 3 ÷ 8 = 0,375. Vissa bråk ger oändligt många decimaler: 1/3 = 0,333…"),
 ("Hur skriver jag ett negativt bråk?","Sätt minustecknet före heltalet (−2 och 1/4 = −9/4) eller före täljaren om det inte finns något heltal (−1/2).")],
 end='Kontrollerad {chk} Räkneregler för bråk från skolmatematiken; alla exempel uträknade med den här räknaren.',
 sum='<b>Kort svar:</b> bråk adderas när de har samma nämnare (<b>1/2 + 1/3 = 3/6 + 2/6 = 5/6</b>), multipliceras täljare gånger täljare och nämnare gånger nämnare, och divideras genom att multiplicera med det inverterade bråket (<b>5/6 ÷ 4/3 = 5/8</b>). Räknaren tar gånger och delat före plus och minus och förkortar svaret.')

L['no']=dict(P='/no/brokkalkulator.html',sep=',',chk='5. desember 2026.',
 title='Brøkkalkulator – legg sammen, trekk fra, gang og del brøker',
 desc='Regn med brøker og blandede tall: addisjon, subtraksjon, multiplikasjon og divisjon. Svaret forkortet, som blandet tall og desimaltall – med utregning.',
 how=['3/6 + 2/6','18/8 − 3/8','(3 · 2) / (4 · 5) = 6/20','5/6 · 3/4 = 15/24','først 1/3 · 3/4 = 1/4, så 1/2 + 1/4','9/12 − 10/12'],
 head=['Oppgave','Slik regner du','Svar','Blandet tall','Desimaltall'],
 note='Alle svar er regnet ut med denne kalkulatoren og forkortet.',
 lcd_h=['Nevnere','Fellesnevner (MFM)','Eksempel'], lcd_ex=['1/2 = 3/6, 1/3 = 2/6','3/4 = 9/12, 5/6 = 10/12','3/8 = 9/24, 5/12 = 10/24','2/5 = 4/10'], andw=' og ',
 by=[('Av','Hong Life Kalkulatorer'),('Kontrollert','5. desember 2026'),('Metode','kalkulatorens formel')],
 toc=['Kalkulator','Eksempler','Fellesnevner','Slik regner du','Vanlige spørsmål'],toct='På denne siden',
 s_ex='Eksempler med svar', s_lcd='Fellesnevner – huskelapp',
 lcd_note='<b>MFM</b> (minste felles multiplum) er det minste tallet som begge nevnerne går opp i. <b>SFF</b> (største felles faktor) er det største tallet som både teller og nevner kan deles på; med det forkorter du brøken.',
 s_how='Regne med brøk – steg for steg',
 how_body='''<p><b>Først et eksempel:</b> 1/2 + 1/3. Nevnerne 2 og 3 har fellesnevneren 6. 1/2 = 3/6 og 1/3 = 2/6. Til sammen <b>5/6</b>.</p>
<ul><li><b>Telleren</b> står over brøkstreken og <b>nevneren</b> under. I 3/4 er 3 telleren og 4 nevneren.</li>
<li><b>Addisjon og subtraksjon:</b> <b>utvid</b> brøkene så de får samme nevner, og regn så bare med tellerne.</li>
<li><b>Multiplikasjon:</b> teller · teller og nevner · nevner.</li>
<li><b>Divisjon:</b> gang med den <b>omvendte</b> brøken. 4/3 snudd blir 3/4.</li>
<li>Et <b>blandet tall</b> (for eksempel 2 1/4) er et heltall pluss en brøk. Før utregningen gjøres det om til en uekte brøk: 9/4.</li>
<li>Til slutt <b>forkorter</b> du svaret med SFF.</li></ul>
<h3>Slik fyller du ut</h3>
<ul><li>Den første ruten er heltallet. La den stå tom hvis det ikke finnes noe heltall.</li>
<li>Den lille øverste ruten er telleren, den nederste er nevneren.</li>
<li>«+ Legg til brøk» legger til en brøk til (opptil 5).</li>
<li>Skriv bare hele tall. I stedet for 0,5 skriver du 1/2.</li></ul>
<h3>Vanlige feil</h3>
<ul><li><b>Å legge sammen nevnerne.</b> 1/2 + 1/3 er ikke 2/5, men 5/6.</li>
<li><b>Å glemme regnerekkefølgen.</b> Ganging og deling kommer før pluss og minus.</li>
<li><b>Å dele uten å snu brøken.</b> 5/6 : 4/3 = 5/6 · 3/4, ikke 5/6 · 4/3.</li>
<li><b>Nevneren 0.</b> Man kan ikke dele på null; kalkulatoren viser «Sjekk inndataene».</li></ul>''',
 s_faq='Vanlige spørsmål',
 faq=[("Hvordan legger man sammen brøker med ulike nevnere?","Gi brøkene samme nevner først. For 1/2 + 1/3 er fellesnevneren 6: 3/6 + 2/6 = 5/6. Bare tellerne legges sammen; nevneren blir stående."),
 ("Hvordan ganger man brøker?","Teller ganger teller og nevner ganger nevner. 3/4 · 2/5 = 6/20, forkortet 3/10. Du trenger ingen fellesnevner."),
 ("Hvordan deler man en brøk på en brøk?","Gang den første brøken med den andre brøken snudd. 5/6 : 4/3 = 5/6 · 3/4 = 15/24 = 5/8."),
 ("Hvordan gjør man et blandet tall om til brøk?","Gang heltallet med nevneren og legg til telleren. 2 1/4 = (2 · 4 + 1)/4 = 9/4."),
 ("Hvordan forkorter man en brøk?","Del teller og nevner på største felles faktor. For 15/24 er SFF 3, så 15/24 = 5/8."),
 ("Hvordan gjør man en brøk om til desimaltall?","Del telleren på nevneren. 3/8 = 3 : 8 = 0,375. Noen brøker gir uendelig mange desimaler: 1/3 = 0,333…"),
 ("Hvordan skriver jeg en negativ brøk?","Sett minustegnet foran heltallet (−2 og 1/4 = −9/4) eller foran telleren hvis det ikke er noe heltall (−1/2).")],
 end='Kontrollert {chk} Regneregler for brøk fra skolematematikken; alle eksempler regnet ut med denne kalkulatoren.',
 sum='<b>Kort svar:</b> brøker legges sammen når de har samme nevner (<b>1/2 + 1/3 = 3/6 + 2/6 = 5/6</b>), ganges teller med teller og nevner med nevner, og deles ved å gange med den omvendte brøken (<b>5/6 : 4/3 = 5/8</b>). Kalkulatoren tar ganging og deling før pluss og minus og forkorter svaret.')

L['en']=dict(P='/en/fraction-calculator.html',sep='.',chk='5 December 2026.',
 title='Fraction Calculator – Add, Subtract, Multiply & Divide Fractions',
 desc='Add, subtract, multiply and divide fractions and mixed numbers. Answer in simplest form, as a mixed number and as a decimal, with worked examples.',
 how=['3/6 + 2/6','18/8 − 3/8','(3 × 2) / (4 × 5) = 6/20','5/6 × 3/4 = 15/24','first 1/3 × 3/4 = 1/4, then 1/2 + 1/4','9/12 − 10/12'],
 head=['Problem','How to work it out','Answer','Mixed number','Decimal'],
 note='Every answer was worked out with this calculator and is in simplest form.',
 lcd_h=['Denominators','Common denominator (LCD)','Example'], lcd_ex=['1/2 = 3/6, 1/3 = 2/6','3/4 = 9/12, 5/6 = 10/12','3/8 = 9/24, 5/12 = 10/24','2/5 = 4/10'], andw=' and ',
 by=[('By','Hong Life Calculators'),('Checked','5 December 2026'),('Method','the calculator’s own formula')],
 toc=['Calculator','Examples','Common denominator','Step by step','FAQ'],toct='On this page',
 s_ex='Worked examples', s_lcd='Common denominators – cheat sheet',
 lcd_note='The <b>LCD</b> (least common denominator) is the smallest number both denominators divide into. The <b>GCF</b> (greatest common factor) is the biggest number that divides both the top and the bottom; dividing by it simplifies the fraction.',
 s_how='How to work with fractions – step by step',
 how_body='''<p><b>Example first:</b> 1/2 + 1/3. The denominators 2 and 3 share the common denominator 6. 1/2 = 3/6 and 1/3 = 2/6. Together that makes <b>5/6</b>.</p>
<ul><li>The <b>numerator</b> is the top number and the <b>denominator</b> is the bottom number. In 3/4, 3 is the numerator and 4 is the denominator.</li>
<li><b>Adding and subtracting:</b> give the fractions the same denominator, then add or subtract only the numerators.</li>
<li><b>Multiplying:</b> top × top and bottom × bottom.</li>
<li><b>Dividing:</b> flip the second fraction (its <b>reciprocal</b>) and multiply. 4/3 flipped is 3/4.</li>
<li>A <b>mixed number</b> (such as 2 1/4) is a whole number plus a fraction. Before calculating, it is turned into an <b>improper fraction</b> (top bigger than bottom): 9/4.</li>
<li>Last, <b>simplify</b> the answer by dividing top and bottom by the GCF.</li></ul>
<h3>How to enter fractions</h3>
<ul><li>The first box is the whole number. Leave it empty if there isn’t one.</li>
<li>The small top box is the numerator and the bottom box is the denominator.</li>
<li>“+ Add fraction” adds another fraction (up to 5).</li>
<li>Use whole numbers only. Instead of 0.5, enter 1/2.</li></ul>
<h3>Common mistakes</h3>
<ul><li><b>Adding the denominators.</b> 1/2 + 1/3 is not 2/5; it is 5/6.</li>
<li><b>Forgetting the order of operations.</b> Multiplication and division come before addition and subtraction.</li>
<li><b>Dividing without flipping.</b> 5/6 ÷ 4/3 = 5/6 × 3/4, not 5/6 × 4/3.</li>
<li><b>A denominator of 0.</b> You can’t divide by zero; the calculator shows “Check the input”.</li></ul>''',
 s_faq='Frequently asked questions',
 faq=[("How do you add fractions with different denominators?","Give them the same denominator first. For 1/2 + 1/3 the common denominator is 6: 3/6 + 2/6 = 5/6. Only the numerators are added; the denominator stays the same."),
 ("How do you multiply fractions?","Multiply the numerators together and the denominators together. 3/4 × 2/5 = 6/20, which simplifies to 3/10. You don’t need a common denominator."),
 ("How do you divide fractions?","Keep the first fraction, flip the second and multiply. 5/6 ÷ 4/3 = 5/6 × 3/4 = 15/24 = 5/8."),
 ("How do you turn a mixed number into an improper fraction?","Multiply the whole number by the denominator and add the numerator. 2 1/4 = (2 × 4 + 1)/4 = 9/4."),
 ("How do you simplify a fraction?","Divide the numerator and denominator by their greatest common factor. For 15/24 the GCF is 3, so 15/24 = 5/8."),
 ("How do you convert a fraction to a decimal?","Divide the numerator by the denominator. 3/8 = 3 ÷ 8 = 0.375. Some fractions repeat forever: 1/3 = 0.333…"),
 ("How do I enter a negative fraction?","Put the minus sign in front of the whole number (−2 and 1/4 = −9/4), or in front of the numerator if there is no whole number (−1/2).")],
 end='Checked {chk} Fraction rules from school arithmetic; every example was worked out with this calculator.',
 sum='<b>Quick answer:</b> add fractions once they share a denominator (<b>1/2 + 1/3 = 3/6 + 2/6 = 5/6</b>), multiply top × top and bottom × bottom, and divide by multiplying by the flipped second fraction (<b>5/6 ÷ 4/3 = 5/8</b>). The calculator does × and ÷ before + and −, then gives the answer in simplest form.')

L['hi']=dict(P='/hi/fraction-calculator.html',sep='.',chk='5 दिसंबर 2026।',
 title='भिन्न कैलकुलेटर – भिन्नों का जोड़, घटाना, गुणा और भाग',
 desc='भिन्न और मिश्र भिन्न जोड़ें, घटाएँ, गुणा और भाग करें। उत्तर सरलतम रूप, मिश्र भिन्न और दशमलव में, हल किए गए उदाहरणों के साथ।',
 how=['3/6 + 2/6','18/8 − 3/8','(3 × 2) / (4 × 5) = 6/20','5/6 × 3/4 = 15/24','पहले 1/3 × 3/4 = 1/4, फिर 1/2 + 1/4','9/12 − 10/12'],
 head=['सवाल','कैसे हल करें','उत्तर','मिश्र भिन्न','दशमलव'],
 note='सभी उत्तर इसी कैलकुलेटर से निकाले गए हैं और सरलतम रूप में हैं।',
 lcd_h=['हर','समान हर (LCM)','उदाहरण'], lcd_ex=['1/2 = 3/6, 1/3 = 2/6','3/4 = 9/12, 5/6 = 10/12','3/8 = 9/24, 5/12 = 10/24','2/5 = 4/10'], andw=' और ',
 by=[('लेखक','Hong Life कैलकुलेटर'),('जाँचा गया','5 दिसंबर 2026'),('तरीका','कैलकुलेटर का अपना सूत्र')],
 toc=['कैलकुलेटर','उदाहरण','समान हर','कैसे हल करें','अक्सर पूछे जाने वाले सवाल'],toct='इस पेज पर',
 s_ex='हल किए गए उदाहरण', s_lcd='समान हर – छोटी तालिका',
 lcd_note='<b>LCM</b> (लघुत्तम समापवर्त्य, ल.स.) वह सबसे छोटी संख्या है जो दोनों हरों से पूरी बँट जाए। <b>HCF</b> (महत्तम समापवर्तक, म.स.) वह सबसे बड़ी संख्या है जिससे अंश और हर दोनों बँट जाएँ; इसी से भिन्न सरल की जाती है।',
 s_how='भिन्नों के सवाल – एक-एक कदम',
 how_body='''<p><b>पहले एक उदाहरण:</b> 1/2 + 1/3। हर 2 और 3 का समान हर 6 है। 1/2 = 3/6 और 1/3 = 2/6। दोनों मिलाकर <b>5/6</b>।</p>
<ul><li><b>अंश</b> ऊपर वाली संख्या है और <b>हर</b> नीचे वाली। 3/4 में अंश 3 और हर 4 है।</li>
<li><b>जोड़ और घटाना:</b> पहले हर समान करें, फिर सिर्फ़ अंशों को जोड़ें या घटाएँ।</li>
<li><b>गुणा:</b> अंश × अंश और हर × हर।</li>
<li><b>भाग:</b> दूसरी भिन्न को उलट दें (उसका <b>व्युत्क्रम</b>) और गुणा करें। 4/3 उलटकर 3/4 होता है।</li>
<li><b>मिश्र भिन्न</b> (जैसे 2 1/4) एक पूर्ण संख्या और एक भिन्न का जोड़ है। हल करने से पहले इसे <b>विषम भिन्न</b> (अंश, हर से बड़ा) में बदलते हैं: 9/4।</li>
<li>आख़िर में उत्तर को HCF से <b>सरल</b> करें।</li></ul>
<h3>कैसे भरें</h3>
<ul><li>पहला खाना पूर्ण संख्या का है। पूर्ण संख्या न हो तो खाली छोड़ दें।</li>
<li>ऊपर का छोटा खाना अंश है और नीचे का हर।</li>
<li>“+ भिन्न जोड़ें” बटन एक और भिन्न जोड़ता है (5 तक)।</li>
<li>सिर्फ़ पूर्ण संख्याएँ लिखें। 0.5 की जगह 1/2 लिखें।</li></ul>
<h3>आम गलतियाँ</h3>
<ul><li><b>हरों को जोड़ देना।</b> 1/2 + 1/3 = 2/5 नहीं, 5/6 होता है।</li>
<li><b>क्रम भूल जाना।</b> गुणा और भाग, जोड़ और घटाने से पहले होते हैं।</li>
<li><b>बिना उलटे भाग करना।</b> 5/6 ÷ 4/3 = 5/6 × 3/4, न कि 5/6 × 4/3।</li>
<li><b>हर 0 होना।</b> शून्य से भाग नहीं हो सकता; कैलकुलेटर “इनपुट जाँचें” दिखाएगा।</li></ul>''',
 s_faq='अक्सर पूछे जाने वाले सवाल',
 faq=[("अलग-अलग हर वाली भिन्नें कैसे जोड़ें?","पहले हर समान करें। 1/2 + 1/3 में समान हर 6 है: 3/6 + 2/6 = 5/6। सिर्फ़ अंश जुड़ते हैं; हर वही रहता है।"),
 ("भिन्नों का गुणा कैसे करें?","अंश को अंश से और हर को हर से गुणा करें। 3/4 × 2/5 = 6/20, सरल करने पर 3/10। गुणा में हर समान करने की ज़रूरत नहीं।"),
 ("भिन्न को भिन्न से भाग कैसे दें?","पहली भिन्न को दूसरी भिन्न के व्युत्क्रम (उलटी भिन्न) से गुणा करें। 5/6 ÷ 4/3 = 5/6 × 3/4 = 15/24 = 5/8।"),
 ("मिश्र भिन्न को विषम भिन्न में कैसे बदलें?","पूर्ण संख्या को हर से गुणा करें और अंश जोड़ दें। 2 1/4 = (2 × 4 + 1)/4 = 9/4।"),
 ("भिन्न को सरलतम रूप में कैसे लाएँ?","अंश और हर को उनके HCF से भाग दें। 15/24 का HCF 3 है, इसलिए 15/24 = 5/8।"),
 ("भिन्न को दशमलव में कैसे बदलें?","अंश को हर से भाग दें। 3/8 = 3 ÷ 8 = 0.375। कुछ भिन्नों का दशमलव कभी ख़त्म नहीं होता: 1/3 = 0.333…"),
 ("ऋणात्मक भिन्न कैसे लिखें?","पूर्ण संख्या के आगे ऋण चिह्न लगाएँ (−2 और 1/4 = −9/4), या पूर्ण संख्या न हो तो अंश के आगे (−1/2)।")],
 end='जाँच की तारीख़: {chk} भिन्नों के नियम स्कूल गणित के हैं; सभी उदाहरण इसी कैलकुलेटर से निकाले गए।',
 sum='<b>संक्षेप में:</b> भिन्नें तब जुड़ती हैं जब उनका हर समान हो (<b>1/2 + 1/3 = 3/6 + 2/6 = 5/6</b>); गुणा में अंश × अंश और हर × हर होता है; और भाग में दूसरी भिन्न को उलटकर गुणा करते हैं (<b>5/6 ÷ 4/3 = 5/8</b>)। कैलकुलेटर पहले गुणा-भाग, फिर जोड़-घटाना करता है और उत्तर सरल करता है।')


L['jp']=dict(P='/jp/fraction-calculator.html',sep='.',chk='2026年12月6日。',
 title='分数計算機 – 分数の足し算・引き算・掛け算・割り算（途中式つき）',
 desc='分数・帯分数の足し算、引き算、掛け算、割り算をオンラインで計算。答えは約分した分数、帯分数、小数で表示。通分の早見表と計算例つき。',
 how=['3/6 + 2/6','18/8 − 3/8','(3 × 2) / (4 × 5) = 6/20','5/6 × 3/4 = 15/24','先に 1/3 × 3/4 = 1/4、次に 1/2 + 1/4','9/12 − 10/12'],
 head=['問題','計算のしかた','答え','帯分数','小数'],
 note='答えはすべてこの計算機で計算し、約分済みです。',
 lcd_h=['分母','共通の分母（最小公倍数）','例'], lcd_ex=['1/2 = 3/6、1/3 = 2/6','3/4 = 9/12、5/6 = 10/12','3/8 = 9/24、5/12 = 10/24','2/5 = 4/10'], andw=' と ',
 by=[('作成','Hong Life 計算機'),('確認日','2026年12月6日'),('方法','この計算機の計算式')],
 toc=['計算機','計算例','通分の早見表','計算のしかた','よくある質問'],toct='このページの内容',
 s_ex='計算例', s_lcd='通分の早見表',
 lcd_note='<b>通分</b>は、分母をそろえることです。そろえる分母には、両方の分母で割り切れるいちばん小さい数（<b>最小公倍数</b>）を使います。<b>約分</b>は、分子と分母を同じ数で割って簡単にすることです。両方を割り切るいちばん大きい数（<b>最大公約数</b>）で割ると、一度で約分できます。',
 s_how='分数の計算のしかた',
 how_body='''<p><b>まず例から：</b>1/2 + 1/3。分母の 2 と 3 を 6 にそろえます。1/2 = 3/6、1/3 = 2/6。合わせて <b>5/6</b> です。</p>
<ul><li><b>分子</b>は上の数、<b>分母</b>は下の数です。3/4 なら分子は 3、分母は 4。</li>
<li><b>足し算・引き算：</b>通分して分母をそろえ、分子だけを足したり引いたりします。</li>
<li><b>掛け算：</b>分子 × 分子、分母 × 分母。</li>
<li><b>割り算：</b>割る分数をひっくり返して（<b>逆数</b>にして）掛けます。4/3 の逆数は 3/4。</li>
<li><b>帯分数</b>（2 1/4 のように整数と分数がいっしょになった数）は、計算の前に<b>仮分数</b>（分子が分母より大きい分数）に直します：9/4。</li>
<li>最後に答えを<b>約分</b>します。</li></ul>
<h3>入力のしかた</h3>
<ul><li>最初の欄は整数部分です。整数がなければ空欄のままにします。</li>
<li>小さい上の欄が分子、下の欄が分母です。</li>
<li>「+ 分数を追加」で分数を増やせます（5 個まで）。</li>
<li>整数だけを入力します。0.5 ではなく 1/2 と入れてください。</li></ul>
<h3>よくある間違い</h3>
<ul><li><b>分母どうしを足す。</b>1/2 + 1/3 は 2/5 ではなく 5/6 です。</li>
<li><b>計算の順番を忘れる。</b>掛け算・割り算は、足し算・引き算より先に計算します。</li>
<li><b>ひっくり返さずに割る。</b>5/6 ÷ 4/3 = 5/6 × 3/4 で、5/6 × 4/3 ではありません。</li>
<li><b>分母が 0。</b>0 では割れないので、「入力を確認してください」と表示されます。</li></ul>''',
 s_faq='よくある質問',
 faq=[("分母がちがう分数の足し算はどうする？","先に通分して分母をそろえます。1/2 + 1/3 なら分母を 6 にして 3/6 + 2/6 = 5/6。足すのは分子だけで、分母はそのままです。"),
 ("分数の掛け算のやり方は？","分子どうし、分母どうしを掛けます。3/4 × 2/5 = 6/20 で、約分すると 3/10。掛け算では通分はいりません。"),
 ("分数の割り算はなぜひっくり返すの？","割る数の逆数を掛けると、割り算と同じ答えになるからです。5/6 ÷ 4/3 = 5/6 × 3/4 = 15/24 = 5/8。"),
 ("帯分数を仮分数に直すには？","整数 × 分母 + 分子 を新しい分子にします。2 1/4 = (2 × 4 + 1)/4 = 9/4。"),
 ("約分のしかたは？","分子と分母を最大公約数で割ります。15/24 の最大公約数は 3 なので、15/24 = 5/8。"),
 ("分数を小数に直すには？","分子 ÷ 分母 を計算します。3/8 = 3 ÷ 8 = 0.375。1/3 = 0.333… のように終わらない小数になる分数もあります。"),
 ("マイナスの分数はどう入力する？","整数部分の前にマイナスを付けます（−2 と 1/4 = −9/4）。整数がないときは分子の前に付けます（−1/2）。")],
 end='確認日：{chk}分数の計算のきまりは小学校・中学校の算数・数学どおりです。計算例はすべてこの計算機で計算しました。',
 sum='<b>要点：</b>分数の足し算は分母をそろえてから（<b>1/2 + 1/3 = 3/6 + 2/6 = 5/6</b>）、掛け算は分子 × 分子・分母 × 分母、割り算は割る分数をひっくり返して掛けます（<b>5/6 ÷ 4/3 = 5/8</b>）。この計算機は掛け算・割り算を先に計算し、答えを約分して表示します。')


LHS=['1/2 + 1/3','2 1/4 − 3/8','3/4 × 2/5','5/6 ÷ 1 1/3','1/2 + 1/3 × 3/4','3/4 − 5/6']
LCD=[('2','3','6'),('4','6','12'),('8','12','24'),('5','10','10')]

def page(cc):
    d=L[cc]; ar=cc=='ar'
    M=(lambda x:f'<span dir="ltr">{x}</span>') if ar else (lambda x:x)
    def _w(m):
        t=m.group(0); tail=''
        while t.endswith(')') and t.count('(')<t.count(')'): t,tail=t[:-1].rstrip(),')'+tail
        return '<span dir="ltr">'+t+'</span>'+tail
    W=(lambda t:re.sub(r'(?<![\w#/0-9-])[0-9−(][0-9/ ×÷=+−().…]*[0-9)…]',_w,t)) if ar else (lambda t:t)
    rows=[[M(LHS[i]),M(d['how'][i]) if not ar or i!=4 else W(d['how'][i]),M(frs(x)),M(mixed(x)),M(dec(x,d['sep']))] for i,x in enumerate(EXV)]
    lcd=[['<span>'+M(a)+d['andw']+M(b)+'</span>',M(c),M(d['lcd_ex'][i])] for i,(a,b,c) in enumerate(LCD)]
    faq=[(q,W(a)) for q,a in d['faq']]
    d=dict(d,how_body=W(d['how_body']))
    art=(f'<h2 id="ex">{d["s_ex"]}</h2><div id="examples">'+table(d['head'],rows)+f'</div><p class="note">{d["note"]}</p>'
         f'<h2 id="lcd">{d["s_lcd"]}</h2>'+table(d['lcd_h'],lcd)+f'<p class="note">{d["lcd_note"]}</p>'
         f'<h2 id="how">{d["s_how"]}</h2>'+d['how_body']+
         f'<h2 id="faq" style="margin-top:22px">{d["s_faq"]}</h2>'+''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in faq)+
         f'<p class="note">{d["end"].format(chk=d["chk"])}</p>')
    out=build(d['P'],d['title'],d['desc'],art,faq)
    add_top(out,d['by'],list(zip(['form','ex','lcd','how','faq'],d['toc'])),d['toct'])
    print(out)

if __name__=='__main__':
    for cc in (sys.argv[1:] or L): page(cc)
