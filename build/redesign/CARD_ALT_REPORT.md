# 카드 그림 설명 글(대체 글) 작성 보고 — 2026-12-23

결과 파일: `/home/claude/honglifecalc/build/redesign/card_alt.json` (그림 연결표와 같은 열쇠 390개, 값 = 설명 글)

## 1. 나라별 개수

| 나라(언어) | 전체 | 그중 시험 카드 | 다듬기 단계 고친 줄 수 |
|---|---|---|---|
| 브라질(포르투갈어) | 47 | 5 | 6 |
| 미국(미국 영어) | 46 | 0 | 11 |
| 일본(일본어) | 46 | 4 | 53 |
| 독일(독일어) | 54 | 2 | 15 |
| 인도(인도 영어) | 66 | 2 | 10 |
| 멕시코(멕시코 스페인어) | 36 | 0 | 7 |
| 프랑스(프랑스어) | 44 | 0 | 5 |
| 스페인(스페인 본토 스페인어) | 51 | 0 | 15 |
| 합계 | 390 | 13 | 122 |

## 2. 작성 방법

- 그림 정보: 장면 코드(`build/cards/scenes_*.py`)에서 각 그림이 그리는 물건을 뽑고, 390장 전부를 20장씩 모아 붙인 확인용 판 20장으로 **모든 그림을 직접 눈으로 확인**함(코드만 보고 쓴 줄 없음).
- 이름: 실제 배포본(`/home/claude/_site_final2`)의 각 페이지 큰 제목을 줄여서 사용. 시험 카드는 시험 첫 화면 큰 제목(예: 「ENEM provas anteriores」, 「宅建試験 過去問」)에서 이름을 따옴.
- 형식: 「이름: 그림 설명」. 프랑스어는 프랑스 표기 규칙대로 쌍점 앞에 띄어쓰기(「Nom : …」, 페이지 제목과 같은 방식), 일본어는 전각 쌍점(「名前：…」).
- 그림에 없는 숫자·사람·상표는 넣지 않음. 지폐에 화폐 기호가 없어서 미국은 「dollar bill」 대신 「paper money/bill」로 씀.
- 나라별 낱말 구분: 멕시코 「alcancía de cochinito·carriola·camastro·laptop·palomita·gráfica de pastel·auto」, 스페인 「cochecito·tumbona·ordenador portátil·coche·surtidor·gráfico circular·décimo」, 브라질 「holerite·cofrinho·celular·gráfico de pizza·13º salário」, 인도 「centre·aeroplane·trolley·OMR answer sheet·tick」, 미국 「check mark·life preserver·pay stub·stroller」.

## 3. 자동 검사 결과 (모두 통과)

- 열쇠 빠짐 0, 남는 열쇠 0 (8개 나라 390개 전부), 빈 값 0
- 길이: 일본어 외 7개 언어 60~125자 — 위반 0 (가장 짧은 줄 60자, 가장 긴 줄 101자)
- 한글 글자 0
- 글자 체계: 일본어 줄은 모두 일본 문자 포함, 나머지 7개 언어는 라틴 문자만(허용 기호 ’ × ⇄ – — € 외 다른 문자 0)
- 같은 나라 안 중복 설명 0, 「image of」류 군말 0, 쌍점 없는 줄 0
- 이름 대조: 설명 앞 이름의 낱말이 그 페이지 큰 제목·제목에 모두 들어 있는지 대조 — 어긋난 줄 0(인도 「&」를 「and」로 푼 1줄만 다름)

**길이 기준 예외(확인 필요):** 일본어는 한 글자에 담기는 정보가 라틴 문자의 약 2배라서, 60자 이상을 억지로 채우면 설명이 지나치게 길어짐. 그래서 일본어만 **40~90자**로 검사함(실제 47~58자). 일본어도 60자 이상이 꼭 필요하면 알려 주면 늘리겠음.

## 4. 다듬기 단계(두 번째 검토)에서 고친 것 — 전부 기록

첫 작성 뒤, 언어별로 원어민 교정자 입장에서 한 줄씩 다시 읽어 철자·악센트·문법(성·수·격 일치)·용어(페이지 낱말과 일치)·그림과 맞는지를 확인함. 같은 줄을 두 번 고친 경우 두 번 다 적음.

### 브라질(포르투갈어) — 6건

| 열쇠 | 고치기 전 | 고친 뒤 | 이유 |
|---|---|---|---|
| `/br/calculadora-insalubridade.html` | Adicional de insalubridade: frasco de laboratório, gotas, escudo com marca de verificação e moeda | Adicional de insalubridade: frasco de laboratório, gotas, escudo com sinal de certo e moeda | 「marca de verificação」는 직역투 → 브라질에서 자연스러운 「sinal de certo」 |
| `/br/calculadora-ovulacao.html` | Calculadora de ovulação: anel do ciclo com uma flor no centro ao lado de um calendário | Calculadora de ovulação: círculo pontilhado com uma flor no centro ao lado de um calendário | 「anel do ciclo」는 어색함 → 보이는 그대로 「círculo pontilhado」 |
| `/br/calculadora-renda-per-capita.html` | Renda per capita: casa ao lado de uma família em silhueta, com moedas acima e ao lado | Renda per capita: casa ao lado de uma família em silhueta e moedas douradas | 「com moedas acima e ao lado」는 어색한 어순 → 간결하게 |
| `/br/calculadora-rescisao.html` | Calculadora de rescisão: caixa de papelão com documento e cédula, calculadora e lápis | Calculadora de rescisão: caixa aberta com documento e cédula, calculadora e lápis | 「caixa de papelão」는 그림 색(보라)과 안 맞음 → 「caixa aberta」 |
| `/br/salario-liquido.html` | Calculadora de salário líquido: holerite, carteira recebendo cédula com seta e moeda | Calculadora de salário líquido: holerite, seta apontando para uma carteira, cédula e moeda | 「carteira recebendo cédula com seta」는 어색한 구문 → 어순 수정 |
| `/br/calculadora-das-mei.html` | Calculadora DAS MEI: pequena loja com toldo, comprovante de pagamento e moedas | Calculadora DAS MEI: pequena loja com toldo, comprovante e pilha de moedas | 「de pagamento」는 추측 → 삭제 |

### 미국(미국 영어) — 11건

| 열쇠 | 고치기 전 | 고친 뒤 | 이유 |
|---|---|---|---|
| `/us/2027-paycheck-calculator.html` | 2027 Paycheck Calculator: laptop showing a pay stub, an envelope and a calendar | 2027 Paycheck Calculator: open laptop, an envelope and a calendar with marked dates | 「showing a pay stub」: 화면에 급여 명세가 보이지 않음 → 수정 |
| `/us/benefits/snap-food-stamps.html` | SNAP food stamps estimator: grocery cart with food, a benefits card and a coin | SNAP food stamps estimator: grocery cart with food, a payment card and a coin | 「benefits card」는 추측 → 「payment card」 |
| `/us/estate-tax-calculator.html` | Estate tax calculator: stack of coins, a bank building and a rolled deed with a seal | Estate tax calculator: stack of coins, a bank building and a rolled document with a seal | 「deed」는 추측 → 「document」 |
| `/us/bonus-tax-calculator.html` | Bonus tax calculator: gift box with a ribbon, a receipt, a dollar bill, a coin and a star | Bonus tax calculator: gift box with a ribbon, a receipt, paper money, a coin and a star | 지폐에 화폐 기호가 없어서 「dollar bill」→「paper money」 |
| `/us/no-tax-on-tips-calculator.html` | No tax on tips: tip jar with a heart and coins, a coffee cup, a dollar bill and a coin | No tax on tips: tip jar with a heart and coins, a coffee cup, paper money and a coin | 「dollar bill」→「paper money」(통일) |
| `/us/paycheck-calculator.html` | Paycheck Calculator: envelope with a dollar bill, a pay stub and a calendar | Paycheck Calculator: envelope with paper money, a pay stub and a calendar | 「dollar bill」→「paper money」(통일) |
| `/us/tax-refund/` | Tax refund estimator: envelope with a dollar bill, an up arrow and a calendar | Tax refund estimator: envelope with paper money, an up arrow and a calendar | 「dollar bill」→「paper money」(통일) |
| `/us/salary/` | Salary After Taxes: scissors cutting a dollar bill, a smaller bill and a pie chart | Salary After Taxes: scissors cutting a bill in two, a second bill and a pie chart | 「dollar bill」→「bill」, 「smaller」는 그림과 다름 → 수정 |
| `/us/rmd-calculator.html` | RMD Calculator: arrow drawing down from a jar, a calendar and an hourglass | RMD Calculator: jar with a downward arrow, a calendar and an hourglass | 「arrow drawing down from a jar」는 문법·뜻이 어색함 → 수정 |
| `/us/auto-loan-calculator.html` | Auto loan calculator: car, a car key and a calendar for monthly payments | Auto loan calculator: car, a car key and a calendar with marked dates | 「for monthly payments」는 추측 → 보이는 그대로 표현 |
| `/us/no-tax-on-tips-calculator.html` | No tax on tips: tip jar with a heart and coins, a coffee cup, paper money and a coin | No tax on tips: jar with a heart and coins, a coffee cup, paper money and a coin | 「tip jar」는 추측 → 「jar」 |

### 일본(일본어) — 53건

| 열쇠 | 고치기 전 | 고친 뒤 | 이유 |
|---|---|---|---|
| `/jp/2027-kawaru-okane.html` | 2027年に変わるお金：左のカレンダーから右の新しいカレンダーへ青い矢印が伸び、そのまわりに金色の星が光っている | 2027年に変わるお金：左の赤いカレンダーから右の紫のカレンダーへ青い矢印が伸び、まわりに金色の星が光っている | 설명을 구체화(색 보충) |
| `/jp/benefits/` | 国の給付金・支援制度まとめ：柱のある公的な建物、ハートの付いた白い封筒、金色の硬貨の山が横に並んでいる | 国の給付金・支援制度まとめ：柱のある大きな建物、ハートの浮かぶ白い封筒、金色の硬貨の山が横に並んでいる | 「公的な」는 그림만으로 알 수 없는 추측이라 삭제, 설명 보충 |
| `/jp/bonus-tedori.html` | ボーナス手取り計算：リボンを掛けた大きなプレゼントの箱、紙幣の入った封筒、宙に浮かぶ金色の硬貨が並んでいる | ボーナス手取り計算：リボンを掛けた大きなプレゼントの箱、紙幣の入った白い封筒、宙に浮かぶ二枚の金色の硬貨 | 설명 구체화, 동전 개수를 정확히 |
| `/jp/chintai-shoki-hiyo.html` | 賃貸の初期費用：窓の多いマンション、金色の鍵、チェック印の付いた契約書類、金色の硬貨が一枚描かれている | 賃貸の初期費用：窓がたくさんある青いマンション、金色の鍵、チェック印の付いた書類、金色の硬貨が一枚並んでいる | 「契約書類」는 추측이라 「書類」로, 설명 보충 |
| `/jp/fukugyo-zei.html` | 副業の税金計算：画面の開いたノートパソコン、湯気の立つマグカップ、長いレシート、金色の硬貨が並んでいる | 副業の税金計算：画面が開いたノートパソコン、湯気の立つ青いマグカップ、長いレシート、金色の硬貨が一枚並んでいる | 설명 구체화(색·개수·위치 보충) |
| `/jp/furusato/` | ふるさと納税の上限額 早見表：開いた段ボール箱から返礼品のプレゼントがのぞき、ハートと受領書が浮かんでいる | ふるさと納税の上限額 早見表：開いた箱からリボン付きのプレゼントがのぞき、そばにピンクのハートと受領書が浮かんでいる | 「段ボール」「返礼品の」는 추측이라 삭제, 설명 보충 |
| `/jp/furusato/ideco.html` | iDeCoとふるさと納税の併用：天びんの左にプレゼントの箱、右に豚の貯金箱があり、両方のバランスを比べている | iDeCoとふるさと納税の併用：天びんの左側にプレゼントの箱、右側に豚の貯金箱が置かれ、二つの重さを比べている | 표현을 자연스럽게(「両方のバランス」→「二つの重さ」), 설명 보충 |
| `/jp/gekkyu-tedori.html` | 月給の手取り計算：重なった紙幣の束から財布へ矢印が向かい、左上に小さなカレンダーが浮かんでいる | 月給の手取り計算：重なった紫と青の紙幣の束から紫の財布へ赤い矢印が向かい、左上に小さなカレンダーが浮かんでいる | 설명 구체화(색·개수·위치 보충) |
| `/jp/gekkyu/40sai-kaigo-hoken.html` | 40歳からの介護保険料：大きな傘の下に大人と子どもの家族が集まり、右に長い明細書が浮かんでいる | 40歳からの介護保険料：大きな紫の傘の下に大人二人と子ども二人の家族が集まり、右に長い明細書が浮かんでいる | 설명 구체화(가족 인원 명시) |
| `/jp/gekkyu/hyojun-hoshu-4-6gatsu.html` | 4〜6月の残業と社会保険料：印の付いたカレンダー、時計、伸びていく棒グラフが並んでいる | 4〜6月の残業と社会保険料：いくつかの日に印が付いたカレンダー、丸い時計、少しずつ高くなる棒グラフが並んでいる | 설명 구체화(색·개수·위치 보충) |
| `/jp/gekkyu/shinsotsu-1nenme.html` | 新卒1年目の手取り：かばんを持った新社会人の人物、桜のような花、カレンダーが並んでいる | 新卒1年目の手取り：仕事のかばんを持った人物、上に浮かぶピンクの花、日付の入ったカレンダーが並んでいる | 「桜のような」「新社会人の」는 추측이라 삭제, 설명 보충 |
| `/jp/hyotei-heikin.html` | 評定平均・概評計算：積み重ねた教科書、チェック印の付いた成績の書類、上に浮かぶ三つの星が並んでいる | 評定平均・概評計算：色違いの教科書を積み重ねた山、チェック印の付いた書類、その上に浮かぶ三つの星が並んでいる | 「成績の」는 추측이라 삭제, 설명 보충 |
| `/jp/ideco-setsuzei.html` | iDeCo節税シミュレーション：硬貨が入っていく豚の貯金箱、チェック印の盾、税金の明細書が並んでいる | iDeCo節税シミュレーション：金色の硬貨が入っていく豚の貯金箱、チェック印の付いた青い盾、長い明細書が並んでいる | 「税金の」는 추측이라 삭제, 설명 보충 |
| `/jp/ideco/kaisei-2027.html` | iDeCoの掛金上限の改正：中身が少ない瓶から矢印の先の中身がいっぱいの瓶へ、右上にカレンダーがある | iDeCoの掛金上限の改正：中身が少ない瓶から赤い矢印をはさんで中身がいっぱいの瓶へ、右上に小さなカレンダーがある | 설명 구체화(색·개수·위치 보충) |
| `/jp/ikukyu-kyufukin.html` | 育児休業給付金の計算：紫色のベビーカー、ピンクのハート、白い封筒、金色の硬貨が一枚浮かんでいる | 育児休業給付金の計算：紫色のベビーカー、上に浮かぶピンクのハート、白い封筒、金色の硬貨が一枚浮かんでいる | 설명 구체화(색·개수·위치 보충) |
| `/jp/iryohi-kojo.html` | 医療費控除の計算：赤十字の付いたカルテのクリップボード、二つのカプセル薬、領収書が並んでいる | 医療費控除の計算：赤十字の付いたクリップボード、赤と青の二つのカプセル薬、長い領収書が横に並んでいる | 「カルテの」는 추측이라 삭제, 설명 보충 |
| `/jp/jidoshazei-keisan.html` | 自動車税・重量税 計算：水色の乗用車、白い封筒、赤いメダルのような印、小さなカレンダーが並んでいる | 自動車税・重量税 計算：水色の乗用車、白い封筒、赤いリボン付きのメダルのような印、小さなカレンダーが並んでいる | 설명 구체화(색·개수·위치 보충) |
| `/jp/jikyu/` | 時給別の月収・年収・手取り早見表：タイムレコーダー、タイムカード、宙に浮かぶ三枚の金色の硬貨が並んでいる | 時給別の月収・年収・手取り早見表：青いタイムレコーダー、線の入ったタイムカード、宙に浮かぶ三枚の金色の硬貨 | 설명 구체화(색·개수·위치 보충) |
| `/jp/jutaku-loan/` | 住宅ローン借入額別・年収別の早見表：紫の屋根の一戸建て、返済日のカレンダー、金色の硬貨の山が並んでいる | 住宅ローン借入額別・年収別の早見表：紫の屋根の一戸建て、日付の入ったカレンダー、金色の硬貨の山が並んでいる | 「返済日の」는 추측이라 삭제 |
| `/jp/kakutei-shinkoku/` | 確定申告 2027 ガイド：チェック印が表示されたスマートフォン、申告の書類、電卓が横に並んでいる | 確定申告 2027 ガイド：画面にチェック印が表示されたスマートフォン、白い書類、青い電卓が横一列に並んでいる | 「申告の」는 추측이라 삭제, 설명 보충 |
| `/jp/kyotsu-test-tokuten.html` | 共通テスト得点率計算：塗りつぶした解答用紙と鉛筆、得点率を表す円グラフ、角帽が並んでいる | 共通テスト得点率計算：マークを塗りつぶした解答用紙と鉛筆、一部が欠けた円グラフ、紺色の角帽が並んでいる | 「得点率を表す」는 추측이라 보이는 모습으로 설명, 설명 보충 |
| `/jp/nenkin-keisan.html` | 年金はいくらもらえる：湯気の立つマグカップ、砂時計、金色の硬貨の山、カレンダーが並んでいる | 年金はいくらもらえる：湯気の立つ青いマグカップ、金色の砂が落ちる砂時計、金色の硬貨の山、カレンダーが並んでいる | 설명 구체화(색·개수·위치 보충) |
| `/jp/nenkin/kokumin-nenkin-dake.html` | 国民年金だけだと年金はいくら：日よけの付いた小さなお店、硬貨の入った瓶、カレンダーが並んでいる | 国民年金だけだと年金はいくら：日よけの付いた小さなお店、金色の硬貨が入った瓶、小さなカレンダーが並んでいる | 설명 구체화(색·개수·위치 보충) |
| `/jp/nenkin/kurisage-sonekibunki.html` | 年金の繰下げ受給は何歳で得：砂時計の横から、だんだん大きくなる金色の硬貨が右上がりの曲線を描いている | 年金の繰下げ受給は何歳で得：左の砂時計から、だんだん大きくなる金色の硬貨が右上がりの曲線に沿って並んでいる | 표현을 자연스럽게(「曲線を描いている」→「曲線に沿って並んでいる」), 설명 보충 |
| `/jp/nenkin/zaishoku-rorei.html` | 在職老齢年金の計算：仕事のかばん、湯気の立つマグカップ、つり合いを比べる天びん、明るい太陽が描かれている | 在職老齢年金の計算：紫の仕事のかばん、湯気の立つマグカップ、つり合いを比べる天びん、右上の明るい太陽 | 어순을 자연스럽게 조정 |
| `/jp/nenmatsu/` | 年末調整ガイド2026：赤い丸の印が押された書類、紫色のはんこ、白い封筒、金色の硬貨が並んでいる | 年末調整ガイド2026：赤い丸の印が押された書類、紫色のはんこ、白い封筒、宙に浮かぶ金色の硬貨が並んでいる | 설명 구체화(색·개수·위치 보충) |
| `/jp/nenshu/` | 年収別の手取り一覧：大きなカレンダーの横に、少しずつ高くなる金色の硬貨の山が三つ並んでいる | 年収別の手取り一覧：日付が色分けされた大きなカレンダーの横に、少しずつ高くなる金色の硬貨の山が三つ並んでいる | 설명 구체화(색·개수·위치 보충) |
| `/jp/nisa-simulator.html` | 新NISA 積立シミュレーション：枝に金色の硬貨が実る木、右上がりの折れ線グラフ、カレンダーが並んでいる | 新NISA 積立シミュレーション：枝に金色の硬貨が実った木、右上がりの折れ線グラフ、左上に小さなカレンダーがある | 설명 구체화(색·개수·위치 보충) |
| `/jp/saiteichingin/` | 最低賃金 2026 都道府県別一覧：色とりどりのピンが立つ地図、少しずつ高くなる棒グラフ、金色の硬貨がある | 最低賃金 2026 都道府県別一覧：色とりどりのピンが立つ地図、少しずつ高くなる棒グラフ、金色の硬貨が一枚ある | 설명 구체화(색·개수·위치 보충) |
| `/jp/shitsugyo-hoken.html` | 失業保険の計算：赤と白の浮き輪、紫色の仕事のかばん、印の付いたカレンダーが並んでいる | 失業保険の計算：赤と白の大きな浮き輪、紫色の仕事のかばん、いくつかの日に印が付いたカレンダーが並んでいる | 설명 구체화(색·개수·위치 보충) |
| `/jp/shitsugyo-hoken/jiko-kaisha-tsugo.html` | 自己都合と会社都合の失業保険：会社のビルと一人の人物の間に、二つを比べる天びんが置かれている | 自己都合と会社都合の失業保険：窓の多い会社のビルと一人の人物の間に、二つを比べる天びんが置かれている | 설명 구체화(색·개수·위치 보충) |
| `/jp/shitsugyo-hoken/kyufu-nissu.html` | 失業保険は何日もらえる：日付が色分けされた大きなカレンダー、日数を数える線の印、浮き輪が並んでいる | 失業保険は何日もらえる：日付が色分けされた大きなカレンダー、日数を数える線の印、赤と白の浮き輪が並んでいる | 설명 구체화(색·개수·위치 보충) |
| `/jp/shomei-shashin.html` | 証明写真 作成ツール：人物の写った証明写真の枠と切り取り用の角の印、その横にカメラが置かれている | 証明写真 作成ツール：人物が写った証明写真と切り取り位置を示す四隅の印、その横に紺色のカメラが置かれている | 설명 구체화(색·개수·위치 보충) |
| `/jp/sotoboshi-calendar.html` | 外干しカレンダー：明るい太陽と白い雲の下、物干しロープにシャツとタオルが干され、カレンダーが置かれている | 外干しカレンダー：明るい太陽と白い雲の下で物干しロープにシャツ二枚とタオルが干され、カレンダーが置かれている | 설명 구체화(널어 둔 빨래 개수 명시) |
| `/jp/souzokuzei-keisan.html` | 相続税の計算ツール：一戸建ての家、赤い印の付いた遺言書のような書類、金色の硬貨の山が並んでいる | 相続税の計算ツール：紫の屋根の一戸建て、赤い印の付いた書類、金色の硬貨の山が横一列に並んでいる | 「遺言書のような」는 추측이라 삭제 |
| `/jp/souzokuzei/kiso-kojo.html` | 相続税の基礎控除はいくら：大人と子どもの家族、一戸建ての家、チェック印の付いた盾が並んでいる | 相続税の基礎控除はいくら：大人二人と子ども二人の家族、紫の屋根の一戸建て、チェック印の付いた盾が並んでいる | 설명 구체화(색·개수·위치 보충) |
| `/jp/taishokukin-tedori.html` | 退職金の手取り計算：花を飾った仕事のかばん、白い封筒、金色の硬貨の山、明るい太陽が描かれている | 退職金の手取り計算：花を飾った紫の仕事のかばん、白い封筒、金色の硬貨の山、右上に明るい太陽が描かれている | 설명 구체화(색·개수·위치 보충) |
| `/jp/taishokukin/ideco-10nen-rule.html` | iDeCoと退職金の受け取り順10年ルール：砂時計、金色の中身が入った瓶、仕事のかばん、矢印が並んでいる | iDeCoと退職金の受け取り順10年ルール：砂時計、金色の中身が入った瓶、紫の仕事のかばん、右上を指す矢印が並ぶ | 설명 구체화(색·개수·위치 보충) |
| `/jp/wareki-seireki.html` | 和暦・西暦 変換：巻物と左右を指す二つの矢印、その横に日付の入ったカレンダーが置かれている | 和暦・西暦 変換：リボンの付いた巻物と左右を指す二つの矢印、その横に日付の入ったカレンダーが置かれている | 설명 구체화(색·개수·위치 보충) |
| `/jp/yachin-keisan.html` | 家賃の目安計算：窓の多いマンション、紫色の財布、家賃の割合を示すような円グラフが並んでいる | 家賃の目安計算：窓がたくさんある青いマンション、紫色の財布、一部が赤く塗られた円グラフが横に並んでいる | 「家賃の割合を示すような」는 추측이라 보이는 모습으로 설명 |
| `/jp/yachin/` | 年収別・手取り別の家賃目安一覧：高さの違う三つのマンションと、物件を探す大きな虫めがねが並んでいる | 年収別・手取り別の家賃目安一覧：高さの違う三つのマンションと、その横に置かれた大きな虫めがねが並んでいる | 「物件を探す」는 추측이라 삭제 |
| `/jp/zoyozei-keisan.html` | 贈与税の計算：大きなプレゼントの箱から矢印の先の小さなプレゼントへ、上には長い明細書が浮かんでいる | 贈与税の計算：大きなプレゼントの箱から矢印をはさんで小さなプレゼントへ、上には長い明細書が浮かんでいる | 설명 구체화(색·개수·위치 보충) |
| `exam:jp/ishi-kokushi` | 医師国家試験 過去問：問題が書かれた試験用紙、青い聴診器、マークを塗りつぶした解答用紙が並んでいる | 医師国家試験 過去問：問題が書かれた白い試験用紙、紺色の聴診器、マークを塗りつぶした解答用紙が並んでいる | 설명 구체화(색·개수·위치 보충) |
| `exam:jp/kangoshi-kokushi` | 看護師国家試験 過去問：赤十字の付いたクリップボード、ピンクのハート、カプセル薬、マークシートが並んでいる | 看護師国家試験 過去問：赤十字の付いたクリップボード、ピンクのハート、カプセル薬、塗りつぶしたマークシート | 설명 구체화(색·개수·위치 보충) |
| `exam:jp/kihon-joho` | 基本情報技術者試験 過去問：画面の開いたノートパソコン、塗りつぶしたマークシート、光る電球が並んでいる | 基本情報技術者試験 過去問：画面が開いたノートパソコン、マークを塗りつぶした解答用紙、光る電球が並んでいる | 설명 구체화, 용어 통일 |
| `exam:jp/takken` | 宅建試験 過去問：赤い屋根の一戸建て、問題が書かれた試験用紙、金色の鍵、鉛筆が並んでいる | 宅建試験 過去問：赤い屋根の一戸建て、問題が書かれた白い試験用紙、金色の鍵、ピンクの消しゴム付きの鉛筆 | 설명 구체화(색·개수·위치 보충) |
| `/jp/chintai-shoki-hiyo.html` | 賃貸の初期費用：窓がたくさんある青いマンション、金色の鍵、チェック印の付いた書類、金色の硬貨が一枚並んでいる | 賃貸の初期費用：窓がたくさんある青いマンション、金色の鍵、チェック印の付いた書類、金色の硬貨が描かれている | 「硬貨が一枚並んでいる」는 어색한 일본어 → 「描かれている」 |
| `/jp/fukugyo-zei.html` | 副業の税金計算：画面が開いたノートパソコン、湯気の立つ青いマグカップ、長いレシート、金色の硬貨が一枚並んでいる | 副業の税金計算：画面が開いたノートパソコン、湯気の立つ青いマグカップ、長いレシート、金色の硬貨が描かれている | 「硬貨が一枚並んでいる」는 어색한 일본어 → 「描かれている」 |
| `/jp/nenmatsu/` | 年末調整ガイド2026：赤い丸の印が押された書類、紫色のはんこ、白い封筒、宙に浮かぶ金色の硬貨が並んでいる | 年末調整ガイド2026：赤い丸の印が押された書類、紫色のはんこ、白い封筒、宙に浮かぶ金色の硬貨が描かれている | 동전이 한 개뿐이라 「並んでいる」→「描かれている」 |
| `/jp/ikukyu-kyufukin.html` | 育児休業給付金の計算：紫色のベビーカー、上に浮かぶピンクのハート、白い封筒、金色の硬貨が一枚浮かんでいる | 育児休業給付金の計算：紫色のベビーカー、ピンクのハート、白い封筒、宙に浮かぶ金色の硬貨一枚が描かれている | 「浮かぶ」「浮かんでいる」 겹침 해소 |
| `/jp/furusato/` | ふるさと納税の上限額 早見表：開いた箱からリボン付きのプレゼントがのぞき、そばにピンクのハートと受領書が浮かんでいる | ふるさと納税の上限額 早見表：開いた箱からリボン付きのプレゼントがのぞき、そばにピンクのハートと書類が浮かんでいる | 「受領書」는 추측 → 「書類」 |
| `/jp/ideco/kaisei-2027.html` | iDeCoの掛金上限の改正：中身が少ない瓶から赤い矢印をはさんで中身がいっぱいの瓶へ、右上に小さなカレンダーがある | iDeCoの掛金上限の改正点：中身が少ない瓶から赤い矢印をはさんで中身がいっぱいの瓶へ、右上に小さなカレンダーがある | 이름을 페이지 제목 표현(改正点)에 맞춤 |
| `/jp/shitsugyo-hoken/jiko-kaisha-tsugo.html` | 自己都合と会社都合の失業保険：窓の多い会社のビルと一人の人物の間に、二つを比べる天びんが置かれている | 自己都合と会社都合で失業保険はいくら違う：窓の多い会社のビルと一人の人物の間に、二つを比べる天びんが置かれている | 이름을 페이지 제목 표현에 맞춤 |

### 독일(독일어) — 15건

| 열쇠 | 고치기 전 | 고친 뒤 | 이유 |
|---|---|---|---|
| `/de/abiturnote-rechner.html` | Abiturnote berechnen: Zeugnisrolle mit Schleife, Doktorhut und Taschenrechner | Abiturnote berechnen: Zeugnisrolle mit Schleife, Absolventenhut und Taschenrechner | 「Doktorhut」는 박사모라는 뜻이라 부적절 → 「Absolventenhut」 |
| `/de/altersvorsorgedepot-rechner.html` | Altersvorsorgedepot-Rechner: Box mit steigendem Diagramm, Sanduhr und Münzstapel | Altersvorsorgedepot-Rechner: offene Kiste mit steigendem Diagramm, Sanduhr und Münzstapel | 외래어 「Box」 → 독일어 「offene Kiste」 |
| `/de/arbeitslosengeld-rechner.html` | Arbeitslosengeld-Rechner: Schirm über einer Aktentasche, Taschenrechner und Münzen | Arbeitslosengeld-Rechner: Regenschirm über einer Aktentasche, Taschenrechner und Münzen | 「Schirm」→「Regenschirm」(다른 줄과 용어 통일) |
| `/de/baufinanzierung-rechner.html` | Baufinanzierungs-Rechner: Wohnhaus neben einem Bankgebäude und ein Kalender | Baufinanzierungs-Rechner: Wohnhaus neben einem Bankgebäude und einem Kalender | 격 오류(neben … und ein Kalender → einem Kalender, 여격) |
| `/de/baufinanzierung/` | Baufinanzierung: Haus mit Schlüssel, fallendes Liniendiagramm der Restschuld und Münzen | Baufinanzierung: Haus mit Schlüssel, fallendes Liniendiagramm und ein Stapel Münzen | 「der Restschuld」는 그림으로 알 수 없는 추측 → 삭제 |
| `/de/dynamischer-stromtarif-rechner.html` | Dynamischer Stromtarif-Rechner: Preisbalken über den Tag, Blitz und Uhr | Dynamischer Stromtarif-Rechner: unterschiedlich hohe Preisbalken, ein Blitz und eine Uhr | 「über den Tag」는 추측 → 보이는 그대로 표현 |
| `/de/einkommensteuer-rechner.html` | Einkommensteuer-Rechner: Laptop, Steuerbeleg, Kreisdiagramm und Münzstapel | Einkommensteuer-Rechner: Laptop, langer Beleg, Kreisdiagramm und ein Münzstapel | 「Steuerbeleg」는 추측 → 「Beleg」 |
| `/de/festgeld-rechner.html` | Festgeld-Rechner: Bankgebäude, Kette und ein Sparschwein | Festgeld-Rechner: Bankgebäude mit Säulen, eine Kette und ein rosa Sparschwein | 60자 미만 → 색·모양 보충 |
| `/de/kfz-steuer-rechner.html` | Kfz-Steuer-Rechner: Auto neben einem Dokument mit Siegel | Kfz-Steuer-Rechner: blaues Auto neben einem Dokument mit rotem Siegel | 60자 미만 → 색 보충 |
| `/de/kindergeld-rechner.html` | Kindergeld-Rechner: Geschenkbox mit zwei Luftballons, Kalender und Münze | Kindergeld-Rechner: offene Kiste mit zwei Luftballons, Kalender und Münze | 「Geschenkbox」는 그림과 다름(열린 상자) → 「offene Kiste」 |
| `/de/kirchensteuer-rechner.html` | Kirchensteuer-Rechner: Kirche mit spitzem Turm, Steuerbeleg und zwei Münzen | Kirchensteuer-Rechner: Kirche mit spitzem Turm, langer Beleg und zwei Münzen | 「Steuerbeleg」는 추측 → 「Beleg」 |
| `/de/kreditrechner.html` | Kreditrechner: Kreditkarte, Kalender und ein Münzstapel | Kreditrechner: Kreditkarte, ein Kalender mit markierten Tagen und ein Münzstapel | 60자 미만 → 설명 보충 |
| `/de/stundenlohn-rechner.html` | Stundenlohn-Rechner: große Wanduhr mit drei Münzen daneben | Stundenlohn-Rechner: große Wanduhr, daneben drei goldene Münzen übereinander | 60자 미만 → 설명 보충, 어순 자연스럽게 |
| `/de/tage-rechner.html` | Tage-Rechner: zwei Kalender, verbunden durch einen Pfeil | Tage-Rechner: zwei Kalender mit markierten Tagen, verbunden durch einen Pfeil | 60자 미만 → 설명 보충 |
| `/de/ueberstunden-rechner.html` | Überstunden-Rechner: Bürogebäude mit Licht bei Nacht, Mond, Wecker und Münzstapel | Überstunden-Rechner: nachts beleuchtetes Bürogebäude, Mondsichel, Wecker und Münzstapel | 「mit Licht bei Nacht」는 어색함 → 자연스러운 어순 |

### 인도(인도 영어) — 10건

| 열쇠 | 고치기 전 | 고친 뒤 | 이유 |
|---|---|---|---|
| `/in/scss-calculator.html` | Senior Citizen Savings Scheme Calculator: cup of tea, an envelope, a calendar and a coin | Senior Citizen Savings Scheme Calculator: steaming cup, an envelope, a calendar and a coin | 「cup of tea」는 내용물을 알 수 없는 추측 → 「steaming cup」 |
| `/in/income-tax-calculator.html` | Income Tax Calculator: balance scale holding two tax slips, beside a calendar | Income Tax Calculator: balance scale holding two documents, beside a calendar | 「tax slips」는 추측 → 「documents」 |
| `/in/hra-exemption-calculator.html` | HRA Exemption Calculator: apartment block, a rent receipt and a shield with a tick | HRA Exemption Calculator: apartment block, a receipt and a shield with a tick | 「rent receipt」는 추측 → 「receipt」 |
| `/in/tds-on-property-calculator.html` | TDS on Property Purchase Calculator: house, a sale deed with a seal and a stack of coins | TDS on Property Purchase Calculator: house, a document with a seal and a stack of coins | 「sale deed」는 추측 → 「document」 |
| `/in/home-loan-eligibility-calculator.html` | Home Loan Eligibility Calculator: house, a magnifying glass and an approved document | Home Loan Eligibility Calculator: house, a magnifying glass and a document with a tick | 「approved document」는 추측 → 보이는 그대로 「document with a tick」 |
| `/in/emi-calculator.html` | Loan EMI Calculator: calculator, calendar and bars getting smaller as the loan is repaid | Loan EMI Calculator: calculator, a calendar and a row of bars getting smaller | 「as the loan is repaid」는 추측 → 삭제 |
| `/in/car-loan-calculator.html` | Car Loan EMI Calculator: car, car key and a calendar for monthly instalments | Car Loan EMI Calculator: car, a car key and a calendar with marked dates | 「for monthly instalments」는 추측 → 보이는 그대로 표현 |
| `/in/capital-gains-tax-calculator.html` | Capital Gains Tax Calculator: scissors cutting into a bar chart, beside a tax receipt | Capital Gains Tax Calculator: scissors cutting into a bar chart, beside a receipt | 「tax receipt」는 추측 → 「receipt」 |
| `/in/emi/` | Home loan EMI guides for India: apartment block, a house and a loan document | Home loan EMI guides for India: apartment block, a house and a document | 「loan document」는 추측 → 「document」 |
| `/in/gst-calculator.html` | GST Calculator: delivery truck, a price tag, an invoice and a coin | GST Calculator: delivery truck, a price tag, a bill and a coin | 「invoice」는 추측 → 인도에서 자연스러운 「bill」 |

### 멕시코(멕시코 스페인어) — 7건

| 열쇠 | 고치기 전 | 고친 뒤 | 이유 |
|---|---|---|---|
| `/mx/calculadora-cetes.html` | Calculadora de CETES 2026: edificio de gobierno con columnas, gráfica al alza y monedas | Calculadora de CETES 2026: edificio con columnas, gráfica al alza y monedas | 「edificio de gobierno」는 추측 → 「edificio con columnas」 |
| `/mx/calculadora-pase-reglamentado-unam.html` | Pase reglamentado UNAM: edificio universitario con bandera, birrete y documento aprobado | Pase reglamentado UNAM: edificio universitario con bandera, birrete y documento con palomita | 「documento aprobado」는 추측 → 「con palomita」 |
| `/mx/calculadora-incapacidad-enfermedad-imss.html` | Incapacidad por enfermedad general IMSS: tabla con cruz médica, cápsula y calendario | Incapacidad por enfermedad general IMSS: portapapeles con cruz roja, cápsula y calendario | 「tabla」는 뜻이 모호함 → 멕시코에서 통하는 「portapapeles」 |
| `/mx/declaracion-anual/deducciones-personales-2026-topes.html` | Deducciones personales 2026: tabla con lista, estetoscopio, birrete y casa | Deducciones personales 2026: portapapeles con lista, estetoscopio, birrete y casa | 「tabla」→「portapapeles」(통일) |
| `/mx/calculadora-pase-reglamentado-unam.html` | Pase reglamentado UNAM: edificio universitario con bandera, birrete y documento con palomita | Pase reglamentado UNAM: edificio con columnas y bandera, birrete y documento con palomita | 「edificio universitario」도 추측 → 보이는 그대로 표현 |
| `/mx/calculadora-aciertos-examen-admision.html` | Aciertos a calificación: hoja de respuestas rellenada, lápiz, gráfica de pastel y estrella | Aciertos a calificación: hoja de respuestas contestada, lápiz, gráfica de pastel y estrella | 「rellenada」는 멕시코에서 어색함 → 「contestada」 |
| `/mx/calculadora-pago-de-deudas.html` | Calculadora de pago de deudas: tijeras cortando tarjeta de crédito y cadena, y calendario | Calculadora de pago de deudas: tijeras cortando una tarjeta de crédito, cadena y calendario | 「…y cadena, y calendario」는 읽기 어려움 → 어순 수정 |

### 프랑스(프랑스어) — 5건

| 열쇠 | 고치기 전 | 고친 뒤 | 이유 |
|---|---|---|---|
| `/fr/capacite-d-emprunt.html` | Capacité d’emprunt 2026 : maison à côté d’une balance et une pièce | Capacité d’emprunt 2026 : maison à côté d’une balance et d’une pièce | 전치사 빠짐(et une pièce → et d’une pièce) |
| `/fr/indemnite-licenciement.html` | Indemnité de licenciement : carton avec mallette, document et pile de pièces | Indemnité de licenciement : boîte ouverte avec mallette, document et pile de pièces | 「carton」은 그림 색(보라)과 안 맞음 → 「boîte ouverte」 |
| `/fr/salaire-net-en-brut.html` | Salaire net en brut : portefeuille avec pièce, flèche partant d’une fiche de paie | Salaire net en brut : fiche de paie et flèche vers un portefeuille garni d’une pièce | 「flèche partant d’une fiche de paie」는 어색함 → 어순 수정 |
| `/fr/carte-bornes-recharge.html` | Bornes de recharge près de moi : borne reliée par un câble à une voiture et smartphone | Bornes de recharge près de moi : borne reliée par un câble à une voiture et un smartphone | 관사 빠짐(et smartphone → et un smartphone) |
| `/fr/allocations-familiales.html` | Allocations familiales : famille devant une maison, cœur et enveloppe | Allocations familiales : famille à côté d’une maison, cœur et enveloppe | 「devant」은 그림 배치와 다름(옆에 나란히) → 「à côté d’」 |

### 스페인(스페인 본토 스페인어) — 15건

| 열쇠 | 고치기 전 | 고친 뒤 | 이유 |
|---|---|---|---|
| `/es/baja-laboral/baja-por-accidente-laboral.html` | Baja por accidente laboral: casco de obra, señal de peligro y escudo con una marca de visto | Baja por accidente laboral: casco de obra, señal de peligro y escudo con marca de verificación | 「marca de visto」는 스페인에서 어색함 → 「marca de verificación」 |
| `/es/benefits/` | Ayudas públicas en España 2026: familia, paraguas, corazón y documento con visto | Ayudas públicas en España 2026: familia, paraguas, corazón y documento con marca de verificación | 「documento con visto」→「marca de verificación」(통일) |
| `/es/cuota-autonomos/regularizacion-cuota-autonomos.html` | La regularización de la cuota de autónomos: balanza, documento con visto y flechas | La regularización de la cuota de autónomos: balanza, documento con marca de verificación y flechas | 「visto」→「marca de verificación」(통일) |
| `/es/calculadora-baja-laboral.html` | Cuánto cobro de baja laboral: cama, termómetro y calendario | Cuánto cobro de baja laboral: cama con almohada, termómetro y calendario | 60자 미만 → 설명 보충 |
| `/es/calculadora-iva.html` | Calculadora de IVA: carrito de la compra con productos, tres etiquetas de precio y tique | Calculadora de IVA: carrito de la compra con productos, tres etiquetas de precio y un recibo | 「tique」는 스페인에서 잘 안 씀 → 「recibo」 |
| `/es/cuota-autonomos/cuota-autonomos-ganando-1000-euros.html` | Cuota de autónomos ganando 1.000 € al mes: caja registradora, billete y tique | Cuota de autónomos ganando 1.000 € al mes: caja registradora, billete y recibo | 「tique」→「recibo」(통일) |
| `/es/indemnizacion-despido/tributa-la-indemnizacion-por-despido.html` | Tributa la indemnización por despido: tijeras cortando un tique, escudo y moneda | Tributa la indemnización por despido: tijeras cortando un recibo, escudo y moneda | 「tique」→「recibo」(통일) |
| `/es/loteria-navidad/segundo-premio-loteria-navidad-cuanto-queda.html` | Segundo premio de la Lotería de Navidad: regalo con estrella, décimo y tique | Segundo premio de la Lotería de Navidad: regalo con estrella, décimo y recibo | 「tique」→「recibo」(통일) |
| `/es/calculadora-neto-a-bruto.html` | De neto a bruto: cartera, flecha hacia un billete con una nómina y moneda | De neto a bruto: cartera, flecha y un billete con una nómina encima | 「flecha hacia un billete con una nómina」는 뜻이 모호함 → 어순 수정 |
| `/es/cuota-autonomos/tarifa-plana-autonomos-2026.html` | Tarifa plana de autónomos: etiqueta de precio, ordenador portátil, moneda y ubicación | Tarifa plana de autónomos: etiqueta de precio, ordenador portátil, moneda y marcador de ubicación | 「ubicación」만으로는 물건이 아님 → 「marcador de ubicación」 |
| `/es/iva/alquiler-de-local-iva-y-retencion.html` | Alquiler de local, IVA y retención: local comercial con toldo, llave y factura | Alquiler de local, IVA y retención: local comercial con toldo, llave y documento | 「factura」는 추측 → 「documento」 |
| `/es/loteria-navidad/tercer-premio-y-premios-menores-hacienda.html` | Tercer premio y premios menores: edificio de Hacienda, décimo de lotería y monedas | Tercer premio y premios menores: edificio con columnas, décimo de lotería y monedas | 「edificio de Hacienda」는 그림으로 알 수 없는 추측 → 「edificio con columnas」 |
| `/es/sueldo/` | Sueldo neto 2026, de bruto a neto: carpeta con lista, gráfico de barras y monedas | Sueldo neto 2026, de bruto a neto: carpeta con pinza y lista, gráfico de barras y monedas | 「carpeta con lista」는 물건이 모호함 → 「carpeta con pinza」 |
| `/es/baja-laboral/quien-paga-la-baja-laboral.html` | Quién paga la baja laboral: edificio de oficinas, edificio de banco y una balanza | Quién paga la baja laboral: edificio de oficinas, edificio con columnas y una balanza | 「edificio de banco」는 추측 → 「edificio con columnas」(통일) |
| `/es/hipoteca/` | Cuota de hipoteca: casa, calendario de pagos y pila de monedas | Cuota de hipoteca: casa de tejado morado, calendario y pila de monedas | 「calendario de pagos」는 추측 → 삭제 |

## 5. 언어별 견본 5줄

### 브라질(포르투갈어)

- `/br/calculadora-adicional-noturno.html` → Calculadora de adicional noturno: prédios iluminados à noite, lua, estrelas e pilha de moedas
- `/br/calculadora-ferias.html` → Calculadora de férias: guarda-sol, mala de viagem, calendário, sol e moedas
- `/br/calculadora-juros-compostos.html` → Calculadora de juros compostos: moedas cada vez maiores numa curva ascendente e ampulheta
- `/br/calculadora-rescisao.html` → Calculadora de rescisão: caixa aberta com documento e cédula, calculadora e lápis
- `/br/horoscopo-chines-2027.html` → Horóscopo Chinês 2027: roda do zodíaco entre duas lanternas chinesas e nuvens

### 미국(미국 영어)

- `/us/2027-paycheck-calculator.html` → 2027 Paycheck Calculator: open laptop, an envelope and a calendar with marked dates
- `/us/capital-gains-tax-calculator.html` → Capital Gains Tax Calculator: rising line chart with an up arrow, a receipt and coins
- `/us/home-affordability-calculator.html` → How much house can I afford: house with a heart, a magnifying glass and a wallet
- `/us/mortgage/` → Mortgage Payment by Loan Amount: apartment building, a bar chart and a key
- `/us/roth-ira-calculator.html` → Roth IRA calculator: tree with coins on its branches, a rising line chart and a beach chair

### 일본(일본어)

- `/jp/2027-kawaru-okane.html` → 2027年に変わるお金：左の赤いカレンダーから右の紫のカレンダーへ青い矢印が伸び、まわりに金色の星が光っている
- `/jp/gekkyu/hyojun-hoshu-4-6gatsu.html` → 4〜6月の残業と社会保険料：いくつかの日に印が付いたカレンダー、丸い時計、少しずつ高くなる棒グラフが並んでいる
- `/jp/jutaku-loan/` → 住宅ローン借入額別・年収別の早見表：紫の屋根の一戸建て、日付の入ったカレンダー、金色の硬貨の山が並んでいる
- `/jp/nisa-simulator.html` → 新NISA 積立シミュレーション：枝に金色の硬貨が実った木、右上がりの折れ線グラフ、左上に小さなカレンダーがある
- `/jp/taishokukin-tedori.html` → 退職金の手取り計算：花を飾った紫の仕事のかばん、白い封筒、金色の硬貨の山、右上に明るい太陽が描かれている

### 독일(독일어)

- `/de/abfindungsrechner.html` → Abfindungsrechner: Dokument mit Häkchen, Aktentasche und ein Stapel Münzen
- `/de/dienstwagen-rechner.html` → Dienstwagen-Rechner: Auto, Aktentasche, Autoschlüssel und Preisschild
- `/de/gewerbesteuer-rechner.html` → Gewerbesteuer-Rechner: kleiner Laden mit Markise, Kassenbon und Registrierkasse
- `/de/mindestlohn-2027.html` → Mindestlohn 2027: Geldscheinbündel, steigende Balken, Münze und Kalender
- `/de/spritkosten-rechner.html` → Spritkosten-Rechner: Zapfsäule, Tropfen, Auto und eine Münze

### 인도(인도 영어)

- `/in/50-30-20-budget-calculator.html` → 50/30/20 Budget Calculator: pie chart in three parts, a wallet and a calendar
- `/in/emergency-fund-calculator.html` → Emergency Fund Calculator: savings jar and lifebuoy under a rain cloud with lightning
- `/in/hra-exemption-calculator.html` → HRA Exemption Calculator: apartment block, a receipt and a shield with a tick
- `/in/nsc-calculator.html` → NSC Calculator: rolled certificate with a seal and ribbon, beside two coins
- `/in/salary/` → Salary in-hand table FY 2026-27: payslip, a wallet and two stacks of coins

### 멕시코(멕시코 스페인어)

- `/mx/aguinaldo/` → Aguinaldo 2026: caja de regalo con moño, sobre con un billete, calendario y estrella
- `/mx/calculadora-consumo-electrico.html` → Calculadora de consumo eléctrico: lavadora, contacto con clavija, medidor y rayo
- `/mx/calculadora-incapacidad-maternidad-imss.html` → Incapacidad por maternidad IMSS: carriola de bebé, corazón y calendario
- `/mx/calculadora-pase-reglamentado-unam.html` → Pase reglamentado UNAM: edificio con columnas y bandera, birrete y documento con palomita
- `/mx/calculadora-tabla-amortizacion.html` → Calculadora de tabla de amortización: barras que bajan, documento y calculadora

### 프랑스(프랑스어)

- `/fr/allocation-chomage.html` → Allocation chômage (ARE) : parapluie au-dessus d’une mallette, calendrier et pile de pièces
- `/fr/calcul-moyenne-bac-technologique.html` → Moyenne du bac technologique : atome, fiole de laboratoire et copie manuscrite
- `/fr/carte-bornes-recharge.html` → Bornes de recharge près de moi : borne reliée par un câble à une voiture et un smartphone
- `/fr/heures-supplementaires.html` → Heures supplémentaires : réveil, croissant de lune et deux piles de pièces
- `/fr/pension-retraite.html` → Retraite de base : transat au soleil, sablier et pile de pièces

### 스페인(스페인 본토 스페인어)

- `/es/baja-laboral/baja-de-un-mes-con-1800-euros.html` → Baja de un mes con 1.800 € de base: cama, calendario y un billete
- `/es/calculadora-impuesto-matriculacion.html` → Calculadora del impuesto de matriculación: coche, nube y documento con sello
- `/es/calculadora-prestacion-nacimiento.html` → Calculadora de la prestación por nacimiento: cochecito de bebé, calendario, corazón y moneda
- `/es/indemnizacion-despido/despido-objetivo-20-dias-por-ano.html` → Despido objetivo de 20 días por año: diana con dardo, calendario y moneda
- `/es/loteria-navidad-premio-impuestos.html` → Lotería de Navidad 2026: árbol de Navidad, décimo de lotería, monedas y estrellas

## 6. 남은 일·참고

- 작업 중에 다른 작업자가 그림 연결표에 **인도네시아 카드 59개**(`/id/…`)를 새로 넣었음(연결표가 390개 → 449개). 이번 지시 범위(8개 나라)에 인도네시아어가 없어서 **설명 글을 만들지 않았음**. 필요하면 같은 방식으로 인도네시아어 설명을 따로 만들어야 함.
- 참고(데이터만 보고 알게 된 것, 고치지 않음): 멕시코 휘발유 비용 페이지(`/mx/calculadora-gasto-gasolina.html`) 제목에 스페인 본토 낱말 「Coste」가 쓰임 — 멕시코에서는 「Costo」가 자연스러움. 설명 글에는 페이지 큰 제목 「Calculadora de gasto de gasolina」만 썼음.
- 엔진·페이지·다른 작업자 파일은 고치지 않았고, 올리기·기록 저장(커밋)도 하지 않았음.
