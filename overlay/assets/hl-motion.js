/* hl-motion: 메인 페이지 애플식 스크롤 모션 (2026-11-28, 2026-12-02 나라별 메인 44곳 그 나라 말로)
   - 첫 화면: 큰 제목이 단어별로 떠오름, 스크롤하면 살짝 작아지며 흐려짐
   - 스크롤 이야기: 오른쪽 그림이 고정된 채 3단계(입력 → 결과 → 그래프 2개)로 바뀜
   - 아래 목록: 화면에 들어올 때 부드럽게 올라옴
   숫자는 페이지에 실제로 있는 계산기 링크 수를 세어서 씀(지어낸 숫자 없음). 움직임 줄이기 설정이면 정지 화면. */
(function () {
  if (window.__hlMotion) return; window.__hlMotion = 1;
  var D = document, W = window;
  var KO = /^ko/i.test(D.documentElement.lang || '');
  var main = D.querySelector('main.hlu') || D.querySelector('main') || D.querySelector('body > div.wrap');
  if (!main) return;
  var RM = W.matchMedia && W.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var nCalc = KO ? (function () { var s = {}; [].forEach.call(main.querySelectorAll('a[href$=".html"]'), function (a) { s[a.getAttribute('href')] = 1; }); return Object.keys(s).length; })() : D.querySelectorAll('main .hlu-p a[href$=".html"]').length;
  var L = KO ? {
    eyebrow: '● 무료 · 가입 없음 · 휴대폰에서도', words: [['필요한', 0], ['모든', 0], ['계산,', 0], ['한\u00a0곳에서.', 1]],
    sub: '세금·월급·대출·연금 계산기를 공식 기준으로 만들고, 계산 과정을 한 줄씩 보여 드려요.',
    sCalc: '이 페이지의 계산기', sYear: '발표된 2027년 기준 반영',
    s1: ['1단계', '숫자를 넣으세요.', '연봉·가격·이율을 넣으면 바로 계산돼요. 넣은 숫자는 내 휴대폰·컴퓨터 안에서만 쓰여요.'],
    s2: ['2단계', '답부터 보여 드려요.', '궁금한 숫자를 맨 위에, 계산 과정은 그 아래에 한 줄씩 보여 드려요.'],
    s3: ['3단계', '그래프 두 개로 한눈에.', '나눠 볼 수 있는 결과는 그래프 두 개로 보여 드려요. 도넛·막대·기둥 중에서 골라 보세요.'],
    f1: '연봉', f2: '기준 연도', cur: '', unit: '원', typ: '50,000,000', cap: '한 달 실수령액', to: 3520000, note: '예시예요 — 실제 금액은 입력에 따라 달라요.', aria: '소개', loc: 'ko-KR'
  } : {
    eyebrow: '● Free · No sign-up · Works on your phone', words: [['Every', 0], ['number', 0], ['you', 0], ['need,', 0], ['in', 1], ['every', 1], ['country.', 1]],
    sub: 'Tax, salary, mortgage and benefit calculators built on each country’s official rules — with the working shown, so you can check every step.',
    sCalc: 'calculators on this page', sYear: 'tax figures where published',
    s1: ['Step 1', 'Type your numbers.', 'Salary, price, rate — results update as you type, right in your browser.'],
    s2: ['Step 2', 'See the answer first.', 'The number you came for sits at the top, with each line of the calculation underneath.'],
    s3: ['Step 3', 'Read it in two charts.', 'Results with a breakdown come with two graphs — pick donut, bars or columns for each.'],
    f1: 'Annual salary', f2: 'Tax year', cur: '$', unit: '', typ: '85,000', cap: 'Take-home pay a month', to: 5240, note: 'Example only — your numbers will differ.', aria: 'Introduction', loc: 'en-US'
  };
  /* 2026-12-02: 나라별 메인(/us/, /de/, /jp/ …)도 그 나라 말로. 2단계 숫자는 '연봉 ÷ 12(세전)'처럼 정확히 계산되는 예시만 씀 */
  var SEG = (location.pathname.match(/^\/([a-z]{2,3})\//) || [])[1] || '';
  var CFG = {us:['en','USD',85000],uk:['en','GBP',37000],ca:['en','CAD',70000],au:['en','AUD',100000],nz:['en','NZD',70000],ie:['en','EUR',50000],sg:['en','SGD',72000],za:['en','ZAR',300000],ng:['en','NGN',6000000],ph:['en','PHP',400000],'in':['en','INR',1200000],ae:['en','AED',180000],en:['en','',60000],
    de:['de','EUR',52000],at:['de','EUR',50000],ch:['de','CHF',85000],fr:['fr','EUR',40000],be:['fr','EUR',45000],es:['es','',30000],mx:['es','MXN',300000],arg:['es','ARS',20000000],cl:['es','CLP',12000000],co:['es','COP',36000000],
    it:['it','EUR',32000],pt:['pt','',60000],br:['pt','BRL',60000],nl:['nl','EUR',45000],se:['sv','SEK',480000],dk:['da','DKK',450000],no:['nb','NOK',600000],pl:['pl','PLN',100000],ru:['ru','',1200000],tr:['tr','TRY',600000],
    vn:['vi','VND',180000000],id:['id','IDR',100000000],my:['ms','MYR',60000],jp:['ja','JPY',4500000],tw:['zht','TWD',600000],hk:['zht','',600000],zh:['zhs','CNY',120000],hi:['hi','INR',800000],ar:['ar','SAR',120000],eg:['ar','EGP',180000]};
  var TX = {
    en:['● Free · No sign-up · Works on your phone',[['Every',0],['number',0],['you',0],['need,',0],['in',1],['one',1],['place.',1]],'Tax, salary, mortgage and benefit calculators built on official rules — with the working shown, so you can check every step.','calculators on this page','2027 figures where published',['Step 1','Type your numbers.','Salary, price, rate — results update as you type, right in your browser.'],['Step 2','See the answer first.','The number you came for sits at the top, with each line of the calculation underneath.'],['Step 3','Read it in two charts.','Results with a breakdown come with two graphs — pick donut, bars or columns for each.'],'Annual salary','Tax year','Gross pay a month','Example: annual salary ÷ 12, before tax.','Introduction'],
    de:['● Kostenlos · Ohne Anmeldung · Auch auf dem Handy',[['Alle',0],['Rechner.',0],['Ein',1],['Ort.',1]],'Steuer-, Gehalts-, Kredit- und Rentenrechner nach amtlichen Regeln – mit jedem Rechenschritt zum Nachprüfen.','Rechner auf dieser Seite','Werte für 2027, soweit veröffentlicht',['Schritt 1','Zahlen eingeben.','Gehalt, Preis, Zinssatz – das Ergebnis erscheint sofort, direkt in Ihrem Browser.'],['Schritt 2','Zuerst die Antwort.','Die gesuchte Zahl steht oben, darunter jede Zeile der Berechnung.'],['Schritt 3','Zwei Diagramme auf einen Blick.','Aufschlüsselbare Ergebnisse zeigen wir in zwei Grafiken – Ring, Balken oder Säulen.'],'Jahresgehalt','Steuerjahr','Brutto pro Monat','Beispiel: Jahresgehalt ÷ 12, vor Steuern.','Einführung'],
    fr:['● Gratuit · Sans inscription · Sur mobile aussi',[['Tous',0],['vos',0],['calculs,',0],['au',1],['même',1],['endroit.',1]],'Impôts, salaire, prêt et prestations : des calculateurs fondés sur les règles officielles, avec chaque étape du calcul affichée.','calculateurs sur cette page','barèmes 2027 dès leur publication',['Étape 1','Saisissez vos chiffres.','Salaire, prix, taux : le résultat s’affiche aussitôt, directement dans votre navigateur.'],['Étape 2','La réponse d’abord.','Le chiffre que vous cherchez en haut, chaque ligne du calcul en dessous.'],['Étape 3','Deux graphiques, d’un coup d’œil.','Les résultats détaillés s’affichent en deux graphiques : anneau, barres ou colonnes.'],'Salaire annuel','Année fiscale','Brut par mois','Exemple : salaire annuel ÷ 12, avant impôts.','Présentation'],
    es:['● Gratis · Sin registro · También en el móvil',[['Todos',0],['tus',0],['cálculos,',0],['en',1],['un',1],['solo',1],['lugar.',1]],'Calculadoras de impuestos, sueldo, préstamos y prestaciones con las reglas oficiales, y cada paso del cálculo a la vista.','calculadoras en esta página','cifras 2027 cuando se publican',['Paso 1','Escribe tus números.','Sueldo, precio, tasa: el resultado aparece al instante, en tu navegador.'],['Paso 2','Primero, la respuesta.','El número que buscas arriba y cada línea del cálculo debajo.'],['Paso 3','Dos gráficos de un vistazo.','Los resultados con desglose se muestran en dos gráficos: anillo, barras o columnas.'],'Sueldo anual','Año fiscal','Bruto al mes','Ejemplo: sueldo anual ÷ 12, antes de impuestos.','Presentación'],
    it:['● Gratis · Senza registrazione · Anche da smartphone',[['Tutti',0],['i',0],['calcoli,',0],['in',1],['un',1],['unico',1],['posto.',1]],'Calcolatori di tasse, stipendio, mutuo e bonus basati sulle regole ufficiali, con ogni passaggio del calcolo in vista.','calcolatori in questa pagina','valori 2027 quando pubblicati',['Passo 1','Inserisci i numeri.','Stipendio, prezzo, tasso: il risultato appare subito, nel tuo browser.'],['Passo 2','Prima la risposta.','Il numero che cerchi in alto, ogni riga del calcolo sotto.'],['Passo 3','Due grafici a colpo d’occhio.','I risultati con dettaglio compaiono in due grafici: anello, barre o colonne.'],'Stipendio annuo lordo','Anno fiscale','Lordo al mese','Esempio: stipendio annuo ÷ 12, al lordo delle tasse.','Introduzione'],
    pt:['● Grátis · Sem cadastro · Funciona no celular',[['Todas',0],['as',0],['contas,',0],['em',1],['um',1],['só',1],['lugar.',1]],'Calculadoras de impostos, salário, financiamento e benefícios com as regras oficiais — e cada passo da conta à mostra.','calculadoras nesta página','valores de 2027 quando publicados',['Passo 1','Digite seus números.','Salário, preço, taxa: o resultado aparece na hora, no seu navegador.'],['Passo 2','Primeiro, a resposta.','O número que você procura no topo, cada linha da conta logo abaixo.'],['Passo 3','Dois gráficos, num relance.','Resultados detalhados aparecem em dois gráficos: anel, barras ou colunas.'],'Salário anual','Ano fiscal','Bruto por mês','Exemplo: salário anual ÷ 12, antes dos impostos.','Apresentação'],
    nl:['● Gratis · Geen account · Ook op je telefoon',[['Alle',0],['berekeningen,',0],['op',1],['één',1],['plek.',1]],'Rekenhulpen voor belasting, salaris, hypotheek en toeslagen volgens de officiële regels — met elke rekenstap zichtbaar.','rekenhulpen op deze pagina','bedragen 2027 zodra gepubliceerd',['Stap 1','Vul je getallen in.','Salaris, prijs, rente: de uitkomst verschijnt meteen, in je eigen browser.'],['Stap 2','Eerst het antwoord.','Het getal dat je zoekt bovenaan, elke regel van de berekening eronder.'],['Stap 3','Twee grafieken in één oogopslag.','Uitkomsten met een verdeling tonen we in twee grafieken: ring, balken of kolommen.'],'Jaarsalaris','Belastingjaar','Bruto per maand','Voorbeeld: jaarsalaris ÷ 12, vóór belasting.','Introductie'],
    sv:['● Gratis · Inget konto · Funkar i mobilen',[['Alla',0],['uträkningar,',0],['på',1],['ett',1],['ställe.',1]],'Kalkylatorer för skatt, lön, bolån och bidrag enligt officiella regler — med varje steg i uträkningen synligt.','kalkylatorer på sidan','2027 års belopp när de publicerats',['Steg 1','Skriv in dina siffror.','Lön, pris, ränta – resultatet visas direkt, i din webbläsare.'],['Steg 2','Svaret först.','Siffran du letar efter överst, varje rad i uträkningen under.'],['Steg 3','Två diagram, en blick.','Resultat som kan delas upp visas i två diagram: ring, staplar eller kolumner.'],'Årslön','Inkomstår','Brutto per månad','Exempel: årslön ÷ 12, före skatt.','Introduktion'],
    da:['● Gratis · Ingen konto · Virker på mobilen',[['Alle',0],['beregninger,',0],['ét',1],['sted.',1]],'Beregnere til skat, løn, boliglån og ydelser efter de officielle regler – med hvert regnetrin vist.','beregnere på siden','2027-satser, når de er offentliggjort',['Trin 1','Indtast dine tal.','Løn, pris, rente – resultatet vises med det samme, i din browser.'],['Trin 2','Svaret først.','Tallet, du leder efter, øverst og hver linje i beregningen nedenunder.'],['Trin 3','To diagrammer på ét blik.','Resultater, der kan opdeles, vises i to diagrammer: ring, søjler eller kolonner.'],'Årsløn','Indkomstår','Brutto pr. måned','Eksempel: årsløn ÷ 12, før skat.','Introduktion'],
    nb:['● Gratis · Ingen konto · Fungerer på mobilen',[['Alle',0],['utregninger,',0],['på',1],['ett',1],['sted.',1]],'Kalkulatorer for skatt, lønn, boliglån og stønader etter offisielle regler – med hvert regnesteg synlig.','kalkulatorer på siden','2027-satser når de er publisert',['Steg 1','Skriv inn tallene dine.','Lønn, pris, rente – resultatet vises med en gang, i nettleseren din.'],['Steg 2','Svaret først.','Tallet du leter etter øverst, hver linje i utregningen under.'],['Steg 3','To diagrammer, ett blikk.','Resultater som kan deles opp, vises i to diagrammer: ring, stolper eller søyler.'],'Årslønn','Inntektsår','Brutto per måned','Eksempel: årslønn ÷ 12, før skatt.','Introduksjon'],
    pl:['● Za darmo · Bez rejestracji · Działa na telefonie',[['Wszystkie',0],['obliczenia',0],['w',1],['jednym',1],['miejscu.',1]],'Kalkulatory podatków, wynagrodzeń, kredytów i świadczeń według oficjalnych zasad – z każdym krokiem obliczeń na widoku.','kalkulatorów na tej stronie','kwoty na 2027 r., gdy zostaną ogłoszone',['Krok 1','Wpisz swoje liczby.','Pensja, cena, oprocentowanie – wynik pojawia się od razu, w Twojej przeglądarce.'],['Krok 2','Najpierw odpowiedź.','Liczba, której szukasz, na górze, a pod nią każdy wiersz obliczeń.'],['Krok 3','Dwa wykresy na jeden rzut oka.','Wyniki z podziałem pokazujemy na dwóch wykresach: pierścień, paski lub słupki.'],'Roczne wynagrodzenie','Rok podatkowy','Brutto miesięcznie','Przykład: roczne wynagrodzenie ÷ 12, przed podatkiem.','Wprowadzenie'],
    ru:['● Бесплатно · Без регистрации · Работает на телефоне',[['Все',0],['расчёты',0],['в',1],['одном',1],['месте.',1]],'Калькуляторы налогов, зарплаты, кредитов и пособий по официальным правилам — с каждым шагом расчёта на виду.','калькуляторов на странице','данные на 2027 год, где опубликованы',['Шаг 1','Введите свои числа.','Зарплата, цена, ставка — результат появляется сразу, прямо в браузере.'],['Шаг 2','Сначала ответ.','Нужное число — вверху, а под ним каждая строка расчёта.'],['Шаг 3','Два графика с одного взгляда.','Результаты с разбивкой показываем на двух графиках: кольцо, полосы или столбцы.'],'Годовая зарплата','Налоговый год','В месяц до налогов','Пример: годовая зарплата ÷ 12, до налогов.','Введение'],
    tr:['● Ücretsiz · Üyelik yok · Telefonda da çalışır',[['İhtiyacınız',0],['olan',0],['her',0],['hesap,',0],['tek',1],['yerde.',1]],'Resmî kurallara göre vergi, maaş, kredi ve yardım hesaplayıcıları — hesaplamanın her adımı görünür.','hesaplayıcı bu sayfada','yayımlandıkça 2027 tutarları',['Adım 1','Rakamlarınızı girin.','Maaş, fiyat, faiz — sonuç anında, kendi tarayıcınızda görünür.'],['Adım 2','Önce cevap.','Aradığınız rakam en üstte, hesaplamanın her satırı altında.'],['Adım 3','İki grafikle bir bakışta.','Dökümü olan sonuçları iki grafikte gösteriyoruz: halka, çubuk veya sütun.'],'Yıllık brüt maaş','Vergi yılı','Aylık brüt','Örnek: yıllık maaş ÷ 12, vergiler öncesi.','Tanıtım'],
    vi:['● Miễn phí · Không cần đăng ký · Dùng tốt trên điện thoại',[['Mọi',0],['phép',0],['tính',0],['bạn',0],['cần,',0],['ở',1],['một',1],['nơi.',1]],'Máy tính thuế, lương, vay và trợ cấp theo quy định chính thức — hiển thị từng bước tính để bạn tự kiểm tra.','máy tính trên trang này','số liệu 2027 khi đã công bố',['Bước 1','Nhập số của bạn.','Lương, giá, lãi suất — kết quả hiện ngay, trên trình duyệt của bạn.'],['Bước 2','Đáp án trước tiên.','Con số bạn cần ở trên cùng, từng dòng phép tính ở bên dưới.'],['Bước 3','Hai biểu đồ, nhìn là hiểu.','Kết quả có chia nhỏ được vẽ thành hai biểu đồ: vòng, thanh ngang hoặc cột.'],'Lương cả năm','Năm tính thuế','Lương gộp mỗi tháng','Ví dụ: lương cả năm ÷ 12, trước thuế.','Giới thiệu'],
    id:['● Gratis · Tanpa daftar · Bisa di HP',[['Semua',0],['hitungan',0],['Anda,',0],['di',1],['satu',1],['tempat.',1]],'Kalkulator pajak, gaji, kredit, dan tunjangan sesuai aturan resmi — dengan setiap langkah hitungan ditampilkan.','kalkulator di halaman ini','angka 2027 begitu diumumkan',['Langkah 1','Masukkan angka Anda.','Gaji, harga, bunga — hasil langsung muncul, di browser Anda sendiri.'],['Langkah 2','Jawabannya dulu.','Angka yang Anda cari ada di atas, setiap baris hitungan di bawahnya.'],['Langkah 3','Dua grafik, sekali lihat.','Hasil yang bisa dirinci ditampilkan dalam dua grafik: cincin, batang, atau kolom.'],'Gaji setahun','Tahun pajak','Gaji kotor per bulan','Contoh: gaji setahun ÷ 12, sebelum pajak.','Pengantar'],
    ms:['● Percuma · Tanpa daftar · Boleh guna di telefon',[['Semua',0],['kiraan',0],['anda,',0],['di',1],['satu',1],['tempat.',1]],'Kalkulator cukai, gaji, pinjaman dan faedah mengikut peraturan rasmi — dengan setiap langkah kiraan ditunjukkan.','kalkulator di halaman ini','kadar 2027 apabila diumumkan',['Langkah 1','Masukkan nombor anda.','Gaji, harga, kadar — keputusan terus keluar, dalam pelayar anda sendiri.'],['Langkah 2','Jawapan dahulu.','Nombor yang anda cari di atas, setiap baris kiraan di bawahnya.'],['Langkah 3','Dua carta, sekali pandang.','Keputusan yang boleh dipecahkan ditunjukkan dalam dua carta: cincin, bar atau lajur.'],'Gaji setahun','Tahun taksiran','Gaji kasar sebulan','Contoh: gaji setahun ÷ 12, sebelum cukai.','Pengenalan'],
    ja:['● 無料 · 登録不要 · スマホでも使える',[['必要な計算を、',0],['ぜんぶ',1],['ここで。',1]],'税金・手取り・ローン・年金の計算を公式のルールでつくり、計算の過程を1行ずつ見せます。','このページの計算ツール','2027年の数値も発表され次第反映',['ステップ1','数字を入れるだけ。','年収・価格・金利を入れると、その場で計算。入力した数字はお使いの端末の中だけで使われます。'],['ステップ2','答えから先に。','知りたい数字をいちばん上に、計算の過程をその下に1行ずつ。'],['ステップ3','2つのグラフでひと目で。','内訳のある結果は2つのグラフで。ドーナツ・横棒・縦棒から選べます。'],'年収','対象年','月あたり（額面）','例：年収 ÷ 12（税引き前）。','紹介',''],
    zht:['● 免費 · 免註冊 · 手機也能用',[['需要的計算，',0],['都在',1],['這裡。',1]],'稅金、薪資、房貸、補助的計算機，依官方規則製作，並一行行列出計算過程。','本頁計算機','2027 年數字公布即更新',['步驟 1','輸入數字。','薪資、價格、利率，輸入就馬上算好，數字只留在你的裝置裡。'],['步驟 2','先看答案。','你要的數字放最上面，計算過程一行行列在下方。'],['步驟 3','兩張圖一眼看懂。','可拆分的結果用兩張圖呈現，環形、橫條、直條任你選。'],'年薪','年度','每月稅前','範例：年薪 ÷ 12，未扣稅。','介紹',''],
    zhs:['● 免费 · 无需注册 · 手机也能用',[['需要的计算，',0],['都在',1],['这里。',1]],'个税、工资、房贷、补贴计算器，按官方规则制作，并逐行列出计算过程。','本页计算器','2027 年数据公布后即更新',['第 1 步','输入数字。','工资、价格、利率，输入即算，数字只留在你的设备里。'],['第 2 步','先看答案。','你要的数字放在最上面，计算过程逐行列在下方。'],['第 3 步','两张图一目了然。','可拆分的结果用两张图展示，环形、横条、柱状任选。'],'年薪','年度','每月税前','示例：年薪 ÷ 12，税前。','介绍',''],
    hi:['● मुफ़्त · बिना साइन-अप · मोबाइल पर भी',[['हर',0],['ज़रूरी',0],['हिसाब,',0],['एक',1],['ही',1],['जगह।',1]],'आधिकारिक नियमों पर बने टैक्स, सैलरी, लोन और योजना कैलकुलेटर — हर स्टेप का हिसाब साथ में।','कैलकुलेटर इस पेज पर','2027 के आँकड़े जारी होते ही',['स्टेप 1','अपने नंबर डालें।','सैलरी, कीमत, ब्याज दर — नतीजा तुरंत, आपके ब्राउज़र में ही।'],['स्टेप 2','पहले जवाब।','आपका नंबर सबसे ऊपर, नीचे हिसाब की हर लाइन।'],['स्टेप 3','दो चार्ट, एक नज़र में।','ब्रेकअप वाले नतीजे दो चार्ट में — डोनट, बार या कॉलम।'],'सालाना सैलरी','टैक्स वर्ष','हर महीने (टैक्स से पहले)','उदाहरण: सालाना सैलरी ÷ 12, टैक्स से पहले।','परिचय'],
    ar:['● مجاني · بدون تسجيل · يعمل على الجوال',[['كل',0],['حساب',0],['تحتاجه،',0],['في',1],['مكان',1],['واحد.',1]],'حاسبات الضرائب والرواتب والقروض والمستحقات وفق الأنظمة الرسمية، مع عرض كل خطوة في الحساب.','حاسبة في هذه الصفحة','أرقام 2027 فور صدورها',['الخطوة 1','أدخل أرقامك.','الراتب أو السعر أو النسبة — تظهر النتيجة فورًا داخل متصفحك.'],['الخطوة 2','الجواب أولًا.','الرقم الذي تبحث عنه في الأعلى، وكل سطر من الحساب تحته.'],['الخطوة 3','رسمان بيانيان بنظرة واحدة.','النتائج القابلة للتفصيل تظهر في رسمين: حلقي أو أشرطة أو أعمدة.'],'الراتب السنوي','السنة','الإجمالي شهريًا','مثال: الراتب السنوي ÷ 12، قبل الخصومات.','مقدمة']
  };
  var SEP = ' ', BIG = null;
  if (!KO && CFG[SEG]) {
    var C = CFG[SEG], T = TX[C[0]], LOC = D.documentElement.lang || 'en';
    try { new Intl.NumberFormat(LOC); } catch (e) { LOC = 'en'; }
    if (T[13] === '') SEP = '';
    var nf = new Intl.NumberFormat(LOC, { maximumFractionDigits: 0 });
    var mf = C[1] ? new Intl.NumberFormat(LOC, { style: 'currency', currency: C[1], maximumFractionDigits: 0, minimumFractionDigits: 0 }) : nf;
    BIG = function (n) { return mf.format(n); };
    L = { eyebrow: T[0], words: T[1], sub: T[2], sCalc: T[3], sYear: T[4], s1: T[5], s2: T[6], s3: T[7],
      f1: T[8] + (C[1] ? ' (' + C[1] + ')' : ''), f2: T[9], cur: '', unit: '', typ: nf.format(C[2]), cap: T[10], to: Math.round(C[2] / 12), note: T[11], aria: T[12], loc: LOC };
  }
  var nCountry = (function () { var s = {}; [].forEach.call(D.querySelectorAll('a[href]'), function (a) { var m = (a.getAttribute('href') || '').match(/^\/([a-z]{2,3})\/(?:index\.html)?$/); if (m) s[m[1]] = 1; }); return Object.keys(s).length; })();
  function fmt(n) { return n.toLocaleString(L.loc); }

  var css = '' +
    '.hm{position:relative;margin:0 0 28px;word-break:keep-all}' +
    '.hm-hero{min-height:min(78vh,720px);display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;padding:48px 8px 24px;will-change:transform,opacity}' +
    '.hm-eyebrow{display:inline-flex;gap:8px;align-items:center;padding:6px 14px;border-radius:999px;background:#EEF2FF;color:#4F46E5;font:600 13px/1 Inter,system-ui,sans-serif;letter-spacing:.01em;margin-bottom:22px}' +
    '.hm-h{font:800 clamp(40px,8.4vw,92px)/1.02 Inter,system-ui,sans-serif;letter-spacing:-.045em;color:#0F172A;margin:0;max-width:14ch}' +
    '.hm-h .w{display:inline-block;opacity:0;transform:translateY(.45em);filter:blur(8px);transition:opacity .9s cubic-bezier(.2,.8,.2,1),transform .9s cubic-bezier(.2,.8,.2,1),filter .9s}' +
    '.hm-h .g{background:linear-gradient(90deg,#4F46E5,#7C3AED 45%,#DB2777);-webkit-background-clip:text;background-clip:text;color:transparent;-webkit-text-fill-color:transparent}' +
    '.hm.in .hm-h .w{opacity:1;transform:none;filter:none}' +
    '.hm-sub{max-width:560px;margin:22px auto 0;font:400 clamp(17px,2.1vw,21px)/1.55 Inter,system-ui,sans-serif;color:#475569;opacity:0;transform:translateY(14px);transition:all .9s .5s cubic-bezier(.2,.8,.2,1)}' +
    '.hm.in .hm-sub{opacity:1;transform:none}' +
    '.hm-stats{display:flex;gap:28px;justify-content:center;flex-wrap:wrap;margin-top:30px;opacity:0;transition:opacity .9s .8s}.hm.in .hm-stats{opacity:1}' +
    '.hm-stats b{display:block;font:800 clamp(28px,4vw,40px)/1 Inter,system-ui,sans-serif;letter-spacing:-.03em;color:#0F172A;font-variant-numeric:tabular-nums}.hm-stats span{font:500 13px/1.4 Inter,system-ui,sans-serif;color:#64748B}' +
    '.hm-cue{margin-top:34px;width:26px;height:42px;border:2px solid #CBD5E1;border-radius:14px;position:relative}.hm-cue:after{content:"";position:absolute;left:50%;top:8px;width:4px;height:8px;margin-left:-2px;border-radius:2px;background:#94A3B8;animation:hmcue 1.6s infinite}' +
    '@keyframes hmcue{0%{opacity:0;transform:translateY(0)}30%{opacity:1}100%{opacity:0;transform:translateY(14px)}}' +
    /* 스크롤 이야기 */
    '.hm-story{position:relative;display:grid;grid-template-columns:1fr 1fr;gap:40px;align-items:start;margin:10px 0 40px}' +
    '.hm-steps{display:flex;flex-direction:column}.hm-step{min-height:72vh;display:flex;flex-direction:column;justify-content:center;opacity:.25;transition:opacity .5s}.hm-step.on{opacity:1}' +
    '.hm-step small{font:700 13px/1 Inter,system-ui,sans-serif;color:#4F46E5;letter-spacing:.08em;text-transform:uppercase}' +
    '.hm-step h3{font:800 clamp(28px,3.6vw,44px)/1.08 Inter,system-ui,sans-serif;letter-spacing:-.035em;color:#0F172A;margin:12px 0 12px}' +
    '.hm-step p{font:400 17px/1.6 Inter,system-ui,sans-serif;color:#475569;margin:0;max-width:30ch}' +
    '.hm-stage{position:sticky;top:calc(50vh - 190px);height:380px;border-radius:28px;background:linear-gradient(160deg,#0F172A,#1E1B4B 60%,#312E81);box-shadow:0 30px 80px -30px rgba(49,46,129,.6);overflow:hidden}' +
    '.hm-stage:before{content:"";position:absolute;inset:-40%;background:radial-gradient(closest-side,rgba(124,58,237,.35),transparent 70%);transform:translate(var(--hx,0),var(--hy,0));transition:transform .2s}' +
    '.hm-scene{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;opacity:0;transform:scale(.94) translateY(16px);transition:opacity .6s cubic-bezier(.2,.8,.2,1),transform .6s cubic-bezier(.2,.8,.2,1)}' +
    '.hm-scene.on{opacity:1;transform:none}' +
    '.hm-card{width:min(78%,320px);background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.14);border-radius:20px;padding:20px;-webkit-backdrop-filter:blur(10px);backdrop-filter:blur(10px);color:#E2E8F0;font:500 14px/1.4 Inter,system-ui,sans-serif}' +
    '.hm-field{margin:0 0 12px}.hm-field i{display:block;font-style:normal;font-size:12px;color:#A5B4FC;margin-bottom:6px}.hm-field b{display:block;padding:10px 12px;border-radius:12px;background:rgba(255,255,255,.1);font:700 18px/1 Inter,system-ui,sans-serif;color:#fff;font-variant-numeric:tabular-nums}' +
    '.hm-field b:after{content:"";display:inline-block;width:2px;height:18px;margin-left:3px;vertical-align:-3px;background:#A5B4FC;animation:hmblink 1s steps(1) infinite}@keyframes hmblink{50%{opacity:0}}' +
    '.hm-big{white-space:nowrap;font:800 clamp(34px,6vw,64px)/1 Inter,system-ui,sans-serif;letter-spacing:-.04em;color:#fff;font-variant-numeric:tabular-nums}.hm-cap{color:#A5B4FC;font:600 13px/1 Inter,system-ui,sans-serif;margin-bottom:10px;letter-spacing:.04em;text-transform:uppercase}' +
    '.hm-two{display:grid;grid-template-columns:1fr 1fr;gap:14px;width:min(86%,380px)}.hm-two>div{background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.12);border-radius:18px;padding:16px;display:flex;align-items:center;justify-content:center}' +
    '.hm-two svg{width:100%;height:auto}.hm-ring{transition:stroke-dashoffset 1.4s cubic-bezier(.2,.8,.2,1)}.hm-bar{transform-origin:0 50%;transform:scaleX(0);transition:transform 1.1s cubic-bezier(.2,.8,.2,1)}' +
    '.hm-scene.on .hm-bar{transform:none}' +
    /* 목록 나타나기 */
    '.hm-rv{opacity:0;transform:translateY(28px);transition:opacity .8s cubic-bezier(.2,.8,.2,1),transform .8s cubic-bezier(.2,.8,.2,1)}.hm-rv.on{opacity:1;transform:none}' +
    '.hm-mini{display:none}@media(max-width:760px){.hm-story{grid-template-columns:1fr;gap:0}.hm-stage{display:none}.hm-step{min-height:0;padding:28px 0;opacity:.35}.hm-step p{max-width:none}.hm-mini{display:block;position:relative;height:240px;margin-top:18px;border-radius:22px;background:linear-gradient(160deg,#0F172A,#1E1B4B 60%,#312E81);overflow:hidden;box-shadow:0 20px 50px -24px rgba(49,46,129,.6)}.hm-card{padding:16px}.hm-two{gap:10px}}' +
    '@media (prefers-reduced-motion:reduce){.hm *,.hm-rv{transition:none!important;animation:none!important;opacity:1!important;transform:none!important;filter:none!important}}';
  var st = D.createElement('style'); st.textContent = css; D.head.appendChild(st);

  var WS = L.words;
  var h = WS.map(function (w, i) { return '<span class="w' + (w[1] ? ' g' : '') + '" style="transition-delay:' + (i * 80) + 'ms">' + w[0] + '</span>'; }).join(SEP);
  var stats = '';
  if (nCalc > 0) stats += '<div><b data-to="' + nCalc + '">0</b><span>' + L.sCalc + '</span></div>';
  stats += '<div><b>2027</b><span>' + L.sYear + '</span></div>';

  var sec = D.createElement('section'); sec.className = 'hm'; sec.setAttribute('aria-label', L.aria);
  sec.innerHTML =
    '<div class="hm-hero"><div class="hm-eyebrow">' + L.eyebrow + '</div>' +
    '<h2 class="hm-h">' + h + '</h2>' +
    '<p class="hm-sub">' + L.sub + '</p>' +
    '<div class="hm-stats">' + stats + '</div><div class="hm-cue" aria-hidden="true"></div></div>' +
    '<div class="hm-story">' +
    '<div class="hm-steps">' +
    '<div class="hm-step" data-s="0"><small>' + L.s1[0] + '</small><h3>' + L.s1[1] + '</h3><p>' + L.s1[2] + '</p></div>' +
    '<div class="hm-step" data-s="1"><small>' + L.s2[0] + '</small><h3>' + L.s2[1] + '</h3><p>' + L.s2[2] + '</p></div>' +
    '<div class="hm-step" data-s="2"><small>' + L.s3[0] + '</small><h3>' + L.s3[1] + '</h3><p>' + L.s3[2] + '</p></div>' +
    '</div>' +
    '<div class="hm-stage" aria-hidden="true">' +
    '<div class="hm-scene" data-s="0"><div class="hm-card"><div class="hm-field"><i>' + L.f1 + '</i><b class="hm-type" data-v="' + L.typ + '">' + L.cur + '</b></div><div class="hm-field"><i>' + L.f2 + '</i><b>2027</b></div></div></div>' +
    '<div class="hm-scene" data-s="1"><div class="hm-card" style="text-align:left"><div class="hm-cap">' + L.cap + '</div><div class="hm-big" data-to="' + L.to + '" data-pre="' + L.cur + '" data-suf="' + L.unit + '">' + L.cur + '0' + L.unit + '</div><div style="margin-top:12px;color:#CBD5E1;font-size:13px">' + L.note + '</div></div></div>' +
    '<div class="hm-scene" data-s="2"><div class="hm-two"><div><svg viewBox="0 0 120 120"><circle cx="60" cy="60" r="44" fill="none" stroke="rgba(255,255,255,.12)" stroke-width="18"/>' +
    '<circle class="hm-ring" cx="60" cy="60" r="44" fill="none" stroke="#818CF8" stroke-width="18" stroke-dasharray="276.5" stroke-dashoffset="276.5" data-off="88" transform="rotate(-90 60 60)"/>' +
    '<circle class="hm-ring" cx="60" cy="60" r="44" fill="none" stroke="#F472B6" stroke-width="18" stroke-dasharray="276.5" stroke-dashoffset="276.5" data-off="230" transform="rotate(-90 60 60)" style="transition-delay:.25s"/></svg></div>' +
    '<div><svg viewBox="0 0 120 120"><rect class="hm-bar" x="8" y="22" width="104" height="18" rx="6" fill="#818CF8"/><rect class="hm-bar" x="8" y="51" width="70" height="18" rx="6" fill="#A78BFA" style="transition-delay:.15s"/><rect class="hm-bar" x="8" y="80" width="40" height="18" rx="6" fill="#F472B6" style="transition-delay:.3s"/></svg></div></div></div>' +
    '</div></div>';
  main.insertBefore(sec, main.firstChild);
  if (BIG) { var bg = sec.querySelector('.hm-big'); bg.textContent = BIG(0); var ln = BIG(L.to).length; if (ln > 8) bg.style.fontSize = ln > 11 ? 'clamp(24px,4.2vw,44px)' : 'clamp(28px,5vw,54px)'; }

  function count(el, dur) {
    var to = +el.getAttribute('data-to'), pre = el.getAttribute('data-pre') || '', suf = el.getAttribute('data-suf') || '', t0 = null;
    if (RM) { el.textContent = (BIG && el.classList.contains('hm-big')) ? BIG(to) : pre + fmt(to) + suf; return; }
    function f(t) { if (!t0) t0 = t; var p = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - p, 3); el.textContent = (BIG && el.classList.contains('hm-big')) ? BIG(Math.round(to * e)) : pre + fmt(Math.round(to * e)) + suf; if (p < 1) requestAnimationFrame(f); }
    requestAnimationFrame(f);
  }
  function type(el) {
    var v = el.getAttribute('data-v'), i = 0, c = L.cur, u = L.unit; el.textContent = c;
    if (RM) { el.textContent = c + v + u; return; }
    (function n() { if (i <= v.length) { el.textContent = c + v.slice(0, i) + (i === v.length ? u : ''); i++; setTimeout(n, 90); } })();
  }
  requestAnimationFrame(function () { setTimeout(function () { sec.classList.add('in'); [].forEach.call(sec.querySelectorAll('.hm-stats b[data-to]'), function (b) { count(b, 1400); }); }, 60); });

  var steps = [].slice.call(sec.querySelectorAll('.hm-step')), scenes = [].slice.call(sec.querySelectorAll('.hm-scene')), cur = -1;
  function setScene(k) {
    if (k === cur) return; cur = k;
    steps.forEach(function (s, i) { s.classList.toggle('on', i === k); });
    scenes.forEach(function (s, i) { s.classList.toggle('on', i === k); });
    var sc = scenes[k];
    if (k === 0) type(sc.querySelector('.hm-type'));
    if (k === 1) count(sc.querySelector('.hm-big'), 1200);
    [].forEach.call(sec.querySelectorAll('.hm-ring'), function (r) { r.style.strokeDashoffset = k === 2 ? r.getAttribute('data-off') : 276.5; });
  }
  var MOB = W.innerWidth <= 760;
  if (MOB) {   /* 휴대폰: 고정 그림 대신 단계마다 그림을 바로 아래에 둠 */
    steps.forEach(function (st, i) { var m = D.createElement('div'); m.className = 'hm-mini'; m.setAttribute('aria-hidden', 'true'); m.appendChild(scenes[i]); st.appendChild(m); });
  }
  setScene(0);
  var hero = sec.querySelector('.hm-hero'), stage = sec.querySelector('.hm-stage'), ticking = false;
  function onScroll() {
    ticking = false;
    var vh = W.innerHeight, y = W.scrollY || W.pageYOffset;
    if (!RM) { var p = Math.min(1, y / (vh * 0.8)); hero.style.transform = 'scale(' + (1 - p * 0.08) + ')'; hero.style.opacity = String(1 - p * 0.85); }
    var mid = W.innerWidth <= 760 ? vh * 0.62 : vh * 0.5, best = 0, bd = 1e9;
    steps.forEach(function (s, i) { var r = (s.querySelector('h3') || s).getBoundingClientRect(), d = Math.abs(r.top + r.height / 2 - mid); if (d < bd) { bd = d; best = i; } });
    setScene(best);
  }
  W.addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(onScroll); } }, { passive: true });
  onScroll();
  if (!RM && stage) stage.addEventListener('pointermove', function (e) { var r = stage.getBoundingClientRect(); stage.style.setProperty('--hx', ((e.clientX - r.left) / r.width - .5) * 30 + '%'); stage.style.setProperty('--hy', ((e.clientY - r.top) / r.height - .5) * 30 + '%'); });

  /* 아래 목록이 화면에 들어올 때 올라오기 */
  if ('IntersectionObserver' in W && !RM) {
    var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('on'); io.unobserve(e.target); } }); }, { rootMargin: '0px 0px -8% 0px' });
    [].forEach.call(D.querySelectorAll('main .hlu-top, main .hl-home, main .hlu-tabs, main .hlu-p, body > div.wrap > section, body > div.wrap > div'), function (el) { if (el === sec || sec.contains(el)) return; el.classList.add('hm-rv'); io.observe(el); });
  }
})();
