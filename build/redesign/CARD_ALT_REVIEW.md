# 카드 그림 설명 글 독립 검토 보고 — 2026-12-23

대상 파일: `/home/claude/honglifecalc/build/redesign/card_alt.json` (이 파일만 고침, 올리기·저장소 반영은 하지 않음)

## 1. 개수

| 나라(언어) | 설명 글 수 | 이번 검토에서 고친 줄 |
|---|---|---|
| 브라질(브라질 포르투갈어) | 47 | 1 |
| 미국(미국 영어) | 46 | 0 |
| 일본(일본어) | 46 | 4 |
| 독일(독일어) | 54 | 1 |
| 인도(인도·영국식 영어) | 66 | 2 |
| 멕시코(멕시코 스페인어) | 36 | 0 |
| 프랑스(프랑스어) | 44 | 2 |
| 스페인(스페인 본토 스페인어) | 51 | 1 |
| 인도네시아(인도네시아어) | 59 | 새로 작성 59 (두 번째 검토에서 3줄 다듬음) |
| 합계 | 449 | 기존 8개 언어 11줄 고침 + 인도네시아어 59줄 새로 씀 |

## 2. 검토 방법

- 기존 8개 언어 390줄을 언어별로 한 줄씩 원어민 교정자 기준으로 읽음: 철자, 악센트, 대소문자, 문법(성·수·격 일치), 문장 부호(프랑스어 쌍점 앞 띄어쓰기, 일본어 전각 쌍점), 나라별 낱말(멕시코와 스페인, 브라질), 이름이 그 페이지 큰 제목·제목과 맞는지.
- 그림 대조: 무작위 80장 기준을 넘겨 **449장 전부**(9개 나라 모든 카드)를 12장씩 모은 확인판으로 직접 보고, 설명에 적힌 물건이 실제로 그림에 있는지 확인함. 애매한 4장(인도네시아 지원금·빚 갚기·명절 상여금·퇴직금)은 원래 크기로 다시 봄.
- 시험 카드 13장은 시험 첫 화면(`/br/provas/…`, `/de/pruefungen/…`, `/jp/kakomon/…`, `/in/exams/…`)의 큰 제목과 이름을 대조함.
- 큰 문제(철자 틀림, 악센트 빠짐, 격·성 불일치, 잘못된 나라 낱말)는 발견되지 않음. 고친 것은 그림과 어긋난 낱말, 어색한 표현, 빠진 접속사·관사 수준.

## 3. 고친 것 전부 (기존 8개 언어)

| 열쇠 | 고치기 전 | 고친 뒤 | 이유 |
|---|---|---|---|
| `/br/calculadora-consumo-energia.html` | Calculadora de consumo de energia: lâmpada acesa, tomada com fio e medidor de consumo | Calculadora de consumo de energia: lâmpada acesa, plugue com fio e medidor de consumo | 그림은 콘센트가 아니라 전선 달린 플러그 → plugue |
| `/jp/fukugyo-zei.html` | 副業の税金計算：画面が開いたノートパソコン、湯気の立つ青いマグカップ、長いレシート、金色の硬貨が描かれている | 副業の税金計算：開いたノートパソコン、湯気の立つ青いマグカップ、長いレシート、金色の硬貨が描かれている | 「画面が開いた」는 어색한 표현 → 「開いた」 |
| `exam:jp/kihon-joho` | 基本情報技術者試験 過去問：画面が開いたノートパソコン、マークを塗りつぶした解答用紙、光る電球が並んでいる | 基本情報技術者試験 過去問：開いたノートパソコン、マークを塗りつぶした解答用紙、光る電球が並んでいる | 같은 이유(통일) |
| `/jp/gekkyu/shinsotsu-1nenme.html` | 新卒1年目の手取り：仕事のかばんを持った人物、上に浮かぶピンクの花、日付の入ったカレンダーが並んでいる | 新卒1年目の手取り：人物と仕事のかばん、宙に浮かぶピンクと薄紫の花、日付の入ったカレンダーが並んでいる | 그림의 인물은 가방을 들고 있지 않고 옆에 놓임, 꽃 색 보완 |
| `/jp/nenkin/zaishoku-rorei.html` | 在職老齢年金の計算：紫の仕事のかばん、湯気の立つマグカップ、つり合いを比べる天びん、右上の明るい太陽 | 在職老齢年金の計算：紫の仕事のかばん、湯気の立つマグカップ、天びん、右上の明るい太陽 | 「つり合いを比べる」는 부자연스러운 말 → 삭제 |
| `/de/festgeld-rechner.html` | Festgeld-Rechner: Bankgebäude mit Säulen, eine Kette und ein rosa Sparschwein | Festgeld-Rechner: Bankgebäude mit Säulen, eine Kette und ein helles Sparschwein | 돼지 저금통 몸통은 연보라색이라 「rosa」가 그림과 다름 |
| `/in/land-area-converter.html` | Land Area Converter: map with a route and location pin, beside a set square ruler | Land Area Converter: map with a route and a location pin, beside a set square | 「set square ruler」는 겹말, 관사 보완 |
| `/in/leave-encashment-calculator.html` | Leave Encashment Calculator: travel bag, a calendar and a stack of coins | Leave Encashment Calculator: suitcase, a calendar and a stack of coins | 그림은 손잡이 달린 딱딱한 여행 가방(캐리어)이라 「suitcase」가 정확함 |
| `/fr/benefits/` | Les aides de l’État en 2026 : bouclier coché, cadeau, bouée de sauvetage et pièce | Les aides de l’État en 2026 : bouclier avec une coche, cadeau, bouée de sauvetage et pièce | 「coché」는 칸·상자에 쓰는 말이라 방패에는 어색함 |
| `/fr/plafond-per-deduction.html` | Économie d’impôt PER : tirelire cochon, bouclier coché et transat | Économie d’impôt PER : tirelire cochon, bouclier avec une coche et transat | 같은 이유(통일) |
| `/es/calculadora-nota-admision-fp.html` | Nota de admisión desde FP: casco de obra, flecha hacia libros con birrete | Nota de admisión desde FP: casco de obra y flecha hacia libros con birrete | 항목이 둘인데 접속사 「y」가 빠짐 |

## 4. 인도네시아어 새로 작성

- 그림 연결표의 인도네시아 열쇠 59개 전부 작성. 이름은 배포본(`/home/claude/_site_final2/id/…`) 각 페이지 큰 제목을 사용(옛 배포본 `/home/claude/_site/id/…`와 큰 제목이 모두 같음). 긴 큰 제목은 괄호 부분을 빼서 줄임(예: 「Kalkulator DP Rumah」).
- 큰 제목 안에 쌍점이 있는 2개는 쌍점이 두 번 나오지 않게 쉼표로 바꾸거나 페이지 제목 표현을 씀(「PP 20/2026, Pajak UMKM 0,5% Tanpa Batas Waktu」, 「Omzet di Bawah Rp500 Juta Bebas Pajak」).
- 낱말 선택: 돼지 저금통은 독자층을 고려해 동물 이름 없이 「celengan」, 명절 상여금 카드의 마름모 장식은 인도네시아 명절 음식 「ketupat」, 동전·지폐는 「koin」「uang kertas」, 체크 표시는 「tanda centang/bercentang」, 출퇴근 기록기는 「mesin absensi」, 학사모는 「topi toga」, 비율 표시는 「diagram lingkaran」「diagram batang」.
- 숫자 표기는 페이지와 같게 「Rp500 Juta」「0,5%」(소수점 쉼표).
- 길이 68~101자(기준 60~125자).

### 두 번째 검토에서 다듬은 것

| 열쇠 | 고치기 전 | 고친 뒤 | 이유 |
|---|---|---|---|
| `/id/kalkulator-dana-darurat.html` | Kalkulator Dana Darurat: pelampung, toples tabungan, awan kelabu dan petir | Kalkulator Dana Darurat: pelampung, toples tabungan, awan dan petir | 구름은 회색이 아니라 연보라색 → 「kelabu」 삭제 |
| `/id/kalkulator-thr.html` | Kalkulator THR: kotak hadiah, ketupat, amplop oranye dan bulan sabit di langit | Kalkulator THR: kotak hadiah, ketupat, amplop dan bulan sabit di langit | 봉투 색은 주황보다 산호색에 가까워 색 표현 삭제 |
| `/id/lembur/lembur-umr-jakarta-2026.html` | Upah Lembur dengan UMP Jakarta 2026: gedung-gedung tinggi dan mesin absensi berjam | Upah Lembur dengan UMP Jakarta 2026: gedung-gedung tinggi dan mesin absensi dengan jam | 「berjam」은 「몇 시간 동안」으로도 읽혀 모호함 → 「dengan jam」 |

## 5. 자동 검사 결과 (모두 통과)

- 그림 연결표의 9개 나라 열쇠 449개(시험 카드 13개 포함) 모두 설명 글 있음 — 빠짐 0, 남는 열쇠 0, 빈 값 0
- 한글 글자 0
- 글자 체계: 일본어 46줄 모두 일본 문자·전각 쌍점 포함, 나머지 8개 언어는 라틴 문자만(허용 기호 ’ × ⇄ – € 외 0)
- 길이: 라틴 문자 언어 60~125자 위반 0, 일본어 40~90자(작성자 기준) 위반 0
- 같은 나라 안 중복 0, 군말(「…의 그림」류) 0, 띄어쓰기 오류(겹칸·쉼표 앞 칸) 0, 프랑스어 쌍점 앞 띄어쓰기 44줄 모두 지킴
- 인도네시아어 이름 대조: 이름의 낱말이 모두 그 페이지 큰 제목·제목에 들어 있음(어긋남 0)

## 6. 언어별 견본 5줄

### 브라질(브라질 포르투갈어)

- `/br/calculadora-nota-enem-sisu.html` → Nota do ENEM no Sisu: balança com uma prova de um lado e livros com capelo do outro
- `/br/calculadora-ferias.html` → Calculadora de férias: guarda-sol, mala de viagem, calendário, sol e moedas
- `/br/calculadora-quitar-dividas.html` → Calculadora para quitar dívidas: tesoura cortando um cartão de crédito e corrente partida
- `/br/teste-compatibilidade-kpop.html` → Teste de compatibilidade K-pop: dois corações, microfone, notas musicais e estrela
- `/br/calculadora-consumo-energia-2.html` → Calculadora de consumo de energia por aparelho: televisão e máquina de lavar com raios de energia

### 미국(미국 영어)

- `/us/auto-loan-calculator.html` → Auto loan calculator: car, a car key and a calendar with marked dates
- `/us/rent/` → How much rent can I afford: apartment building, a key and a calendar
- `/us/benefits/medicaid-eligibility.html` → Medicaid eligibility check: stethoscope, a medical clipboard with a red cross and a shield
- `/us/live/` → Is Your Salary Good Where You Live: city buildings, a house with a location pin and a wallet
- `/us/salary/` → Salary After Taxes: scissors cutting a bill in two, a second bill and a pie chart

### 일본(일본어)

- `/jp/chintai-shoki-hiyo.html` → 賃貸の初期費用：窓がたくさんある青いマンション、金色の鍵、チェック印の付いた書類、金色の硬貨が描かれている
- `/jp/shomei-shashin.html` → 証明写真 作成ツール：人物が写った証明写真と切り取り位置を示す四隅の印、その横に紺色のカメラが置かれている
- `/jp/ideco/kaisei-2027.html` → iDeCoの掛金上限の改正点：中身が少ない瓶から赤い矢印をはさんで中身がいっぱいの瓶へ、右上に小さなカレンダーがある
- `/jp/bonus-tedori.html` → ボーナス手取り計算：リボンを掛けた大きなプレゼントの箱、紙幣の入った白い封筒、宙に浮かぶ二枚の金色の硬貨
- `/jp/furusato/` → ふるさと納税の上限額 早見表：開いた箱からリボン付きのプレゼントがのぞき、そばにピンクのハートと書類が浮かんでいる

### 독일(독일어)

- `/de/ladesaeulen-karte.html` → Ladesäulen in der Nähe: Ladesäule mit Kabel am Elektroauto und Karte mit Standortnadel
- `/de/kreditrechner.html` → Kreditrechner: Kreditkarte, ein Kalender mit markierten Tagen und ein Münzstapel
- `/de/arbeitslosengeld-rechner.html` → Arbeitslosengeld-Rechner: Regenschirm über einer Aktentasche, Taschenrechner und Münzen
- `/de/erbschaftsteuer-rechner.html` → Erbschaftsteuer- & Schenkungsteuer-Rechner: Haus, Urkundenrolle, Ring und Geschenk
- `/de/arbeitslosengeld/` → Arbeitslosengeld 2026: Regenschirm über einem Bücherstapel, Aktentasche und Kalender

### 인도(인도·영국식 영어)

- `/in/scss-calculator.html` → Senior Citizen Savings Scheme Calculator: steaming cup, an envelope, a calendar and a coin
- `/in/car-on-road-price-calculator.html` → Car On-Road Price Calculator: car on the road with a price tag and a bill
- `/in/emi/` → Home loan EMI guides for India: apartment block, a house and a document
- `/in/inflation-calculator.html` → Inflation Calculator: shopping basket, two rising balloons, an up arrow and a coin
- `/in/salary-hike-calculator.html` → Salary Hike Calculator: office bag, an up arrow, a banknote and a stack of coins

### 멕시코(멕시코 스페인어)

- `/mx/aguinaldo/vacaciones-y-prima-vacacional-2026.html` → Vacaciones y prima vacacional 2026: sombrilla y camastro, maleta, sol y moneda
- `/mx/calculadora-incapacidad-maternidad-imss.html` → Incapacidad por maternidad IMSS: carriola de bebé, corazón y calendario
- `/mx/aguinaldo/prima-de-antiguedad-2026.html` → Prima de antigüedad 2026: reloj de arena, maletín con medalla, monedas y estrella
- `/mx/sueldo/` → Tabla de sueldo neto 2026: recibo de nómina, cartera con billete y monedas
- `/mx/calculadora-descuentos.html` → Calculadora de descuentos: carrito del súper, tijeras cortando una etiqueta de precio y moneda

### 프랑스(프랑스어)

- `/fr/chomage/` → Allocation chômage 2026 : bouée sur une pile de livres, graphique en baisse et pièce
- `/fr/impot-revenu-2026.html` → Simulateur impôt sur le revenu 2026 : ordinateur portable, famille et camembert
- `/fr/calcul-moyenne-bac.html` → Calcul de la moyenne du bac : diplôme roulé avec ruban, balance et étoile
- `/fr/plus-value-immobiliere.html` → Plus-value immobilière : maison, flèche montante, sablier et étiquette de prix
- `/fr/calcul-interets-composes.html` → Calcul des intérêts composés : pièces de plus en plus grosses sur une courbe et arbre à pièces

### 스페인(스페인 본토 스페인어)

- `/es/jubilacion/edad-de-jubilacion-2027.html` → Edad de jubilación en 2027: calendario, reloj de arena y sombrilla de playa
- `/es/calculadora-nota-pau.html` → Nota de la PAU: hoja de examen, birrete de graduación y calculadora
- `/es/iva/tipos-de-iva-2026.html` → Tipos de IVA en 2026: cesta de la compra y tres etiquetas de precio de colores
- `/es/loteria-navidad/segundo-premio-loteria-navidad-cuanto-queda.html` → Segundo premio de la Lotería de Navidad: regalo con estrella, décimo y recibo
- `/es/calculadora-indemnizacion-despido.html` → Calculadora de indemnización por despido: caja con maletín, balanza y monedas

### 인도네시아(인도네시아어)

- `/id/gaji/` → Tabel gaji bersih 2026: dua lembar uang kertas, diagram batang dan sebuah koin
- `/id/kalkulator-pph21.html` → Kalkulator PPh 21 & Gaji Bersih 2026: slip gaji, dompet berisi uang kertas dan timbangan
- `/id/kalkulator-pph21-bukan-pegawai.html` → PPh 21 bukan pegawai: laptop terbuka, cangkir mengepul dan struk panjang
- `/id/kalkulator-target-tabungan.html` → Kalkulator Target Tabungan: papan sasaran dengan anak panah, celengan dan kalender
- `/id/kalkulator-biaya-bensin.html` → Kalkulator Biaya Bensin: pompa bensin, sepeda motor di jalan, dompet dan tetesan bensin

## 7. 참고

- 중국어(`/zh/…`) 64개는 이번 범위가 아니어서 손대지 않음.
- 페이지에 실제로 넣는 작업(빌드·올리기)은 하지 않음.
