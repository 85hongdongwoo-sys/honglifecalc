#!/usr/bin/env python3
"""계산기 쪽 설명 글에 공식 설명 영상(assets/mv/*.mp4, build/mv/scenes.py 로 만듦)을 하나씩 붙인다 (2026-12-25).

- 자리: 설명 글(article#hl-explain)의 첫 소제목 앞. 없는 쪽은 도움말(.card.help)의 계산법 제목 앞/뒤.
- 영상 안에는 나라 말이 없고, 제목·설명은 여기 T 에서 쪽 언어로 붙인다. VideoObject 구조화 자료도 하나 새로 넣음.
- 제목·설명 메타·기존 본문·기존 구조화 자료는 건드리지 않는다. 다시 돌려도 한 번만.
- 화면에 들어올 때만 재생(움직임 줄이기 설정이면 자동 재생 안 함), 그 전에는 영상 파일을 받지 않음.
- 배포 순서: 새 디자인(patch_redesign) 뒤, patch_minify 앞 (patch_edu3d 바로 뒤가 알맞음).
사용: python3 build/patch_mv.py _site
"""
import hashlib, html, json, os, re, sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else '_site'
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MV = os.path.join(REPO, 'overlay', 'assets', 'mv')
META = json.load(open(os.path.join(REPO, 'build', 'mv', 'meta.json')))
SITE = 'https://honglifecalc.com'
DATE = '2026-12-25T00:00:00+09:00'
DATES = {'monty': '2026-12-27T00:00:00+09:00'}

LANGS = ['en', 'ko', 'ru', 'tw', 'jp', 'hi', 'zh', 'nl', 'ar']
# 쪽 폴더 → <html lang> 앞부분 (다르면 멈춤)
HL = {'en': 'en', 'ko': 'ko', 'ru': 'ru', 'tw': 'zh-hant', 'jp': 'ja', 'hi': 'hi', 'zh': 'zh', 'nl': 'nl', 'ar': 'ar', 'sg': 'en'}
# 모든 언어에 같은 이름으로 있는 쪽: 이름 → (영상, 글 이름)
COMMON = {
    'money/daily-compound-interest-calculator': ('compound', 'compound'),
    'money/loan-payoff-amount-calculator': ('loan', 'loan'),
    'math/quadratic-equation-solver': ('quadratic', 'quadratic'),
    'math/right-triangle-calculator': ('pythagoras', 'pythagoras'),
    'math/unit-circle-calculator': ('unitcircle', 'unitcircle'),
    'math/normal-distribution-calculator': ('normal', 'normal'),
    'math/standard-deviation-calculator': ('normal', 'normal'),
    'math/derivative-calculator-polynomial': ('derivative', 'derivative'),
    'math/matrix-multiplication-calculator': ('matrix', 'matrix'),
    'math/vector-calculator': ('matrix', 'vector'),
    'math/monty-hall-problem-calculator': ('monty', 'monty'),
}
# 검색에 열려 있는 복리·대출 상환 쪽 (각 최대 6)
EXTRA = {
    'en/compound-interest-calculator': 'compound', 'ko/compound-interest-calculator': 'compound',
    'sg/compound-interest-calculator': 'compound', 'en/money/maturity-value-calculator': 'compound',
    'ko/money/maturity-value-calculator': 'compound',
    'en/loan-calculator': 'loan', 'ko/loan-calculator': 'loan', 'ru/loan-calculator': 'loan',
    'zh/loan-calculator': 'loan', 'ar/loan-calculator': 'loan', 'tw/mortgage-calculator': 'loan',
}
MIN_PAGES = 44      # 이보다 적으면 쪽 모양이 바뀐 것이므로 멈춤

T = {
 'monty': {
  'en': ('Why switching wins 2 times out of 3',
         'Your first pick (pink) is right 1 time in 3, so the other two doors share the remaining 2/3. The host knows where the car is and always opens a losing door, and that whole 2/3 moves to the door left closed (blue). In 300 played games the win rates settle near 1/3 for staying and 2/3 for switching.'),
  'ko': ('바꾸면 왜 3번 중 2번 이길까',
         '처음 고른 문(분홍)이 맞을 확률은 1/3이고, 나머지 두 문이 2/3를 나눠 갖습니다. 진행자는 답을 알고 꽝인 문만 열기 때문에, 그 2/3가 남은 문(파랑) 하나로 모입니다. 300판을 해 보면 그대로 둘 때는 1/3, 바꿀 때는 2/3 근처로 모입니다.'),
  'ru': ('Почему смена двери выигрывает в 2 случаях из 3',
         'Первый выбор (розовый) верен в 1 случае из 3, а на две другие двери приходится 2/3. Ведущий знает, где приз, и всегда открывает проигрышную дверь, поэтому все 2/3 переходят к оставшейся закрытой двери (синий). За 300 игр доля побед приближается к 1/3, если не менять выбор, и к 2/3, если менять.'),
  'tw': ('為什麼換門，3 次會贏 2 次',
         '一開始選的門（粉紅）有 1/3 機率是對的，另外兩扇門合起來是 2/3。主持人知道答案，只會打開沒有獎的門，所以這 2/3 全部落到剩下那扇門（藍色）。玩 300 局後，不換的勝率接近 1/3，換門則接近 2/3。'),
  'jp': ('ドアを変えると、なぜ3回に2回当たる？',
         '最初に選んだドア（ピンク）が当たりの確率は1/3で、残り2枚を合わせると2/3です。司会者は答えを知っていて、必ずはずれのドアを開けるため、その2/3が残った1枚（青）に集まります。300回試すと、変えない場合は1/3、変える場合は2/3の近くに落ち着きます。'),
  'hi': ('दरवाज़ा बदलने पर 3 में से 2 बार जीत क्यों',
         'पहली पसंद (गुलाबी) के सही होने की संभावना 1/3 है और बाकी दो दरवाज़ों की मिलाकर 2/3। होस्ट को जवाब पता होता है और वह हमेशा हारने वाला दरवाज़ा खोलता है, इसलिए पूरा 2/3 बचे हुए बंद दरवाज़े (नीला) पर आ जाता है। 300 खेलों में न बदलने पर जीत 1/3 और बदलने पर 2/3 के पास पहुँचती है।'),
  'zh': ('为什么换门，3 次能赢 2 次',
         '一开始选的门（粉色）有 1/3 概率是对的，另外两扇门合起来是 2/3。主持人知道答案，只会打开没有奖的门，所以这 2/3 全部落到剩下那扇门（蓝色）。玩 300 局后，不换的胜率接近 1/3，换门则接近 2/3。'),
  'ar': ('لماذا يفوز من يبدّل الباب مرتين من كل ثلاث؟',
         'احتمال أن يكون اختيارك الأول (الوردي) صحيحًا هو الثلث، وللبابين الآخرين معًا الثلثان. المقدّم يعرف الجواب ويفتح دائمًا بابًا خاسرًا، فينتقل الثلثان كاملين إلى الباب المغلق الباقي (الأزرق). بعد 300 جولة تقترب نسبة الفوز من الثلث لمن لا يبدّل، ومن الثلثين لمن يبدّل.'),
 },
 'compound': {
  'en': ('Simple vs compound interest over 30 years',
         'Both bars start at 100 and grow at 8% a year. Simple interest (purple) adds the same 8 each time and reaches 340; compound interest (blue) also earns interest on past interest and reaches 1,006. The gap barely shows for the first ten years, so when you use the calculator, try changing the number of years as well as the rate.'),
  'ko': ('단리와 복리, 30년 뒤 차이',
         '100을 연 8%로 굴린 모습입니다. 단리(보라)는 해마다 똑같이 8씩 늘어 340이 되고, 복리(파랑)는 이자에도 이자가 붙어 1,006이 됩니다. 처음 10년은 차이가 작으니, 계산할 때 이율만 보지 말고 기간도 늘려 보세요.'),
  'ru': ('Простые и сложные проценты за 30 лет',
         'Обе суммы начинаются со 100 и растут на 8% в год. Простые проценты (фиолетовый) каждый год добавляют по 8 и дают 340, а сложные (синий) начисляются и на прежние проценты — выходит 1006. Первые десять лет разница почти не видна, поэтому в расчёте меняйте не только ставку, но и срок.'),
  'tw': ('單利和複利，30 年後差多少',
         '同樣從 100 開始，年利率 8%。單利（紫色）每年固定多 8，30 年後是 340；複利（藍色）連利息也會再生利息，最後到 1,006。前十年差距不大，所以試算時除了利率，也把年數拉長看看。'),
  'jp': ('単利と複利、30年でどれだけ差がつく？',
         '100を年8%で増やした様子です。単利（紫）は毎年8ずつ増えて340、複利（青）は利息にも利息がつくので1,006になります。最初の10年は差が小さいため、計算するときは利率だけでなく年数も変えて比べてみてください。'),
  'hi': ('साधारण और चक्रवृद्धि ब्याज: 30 साल का फ़र्क',
         'दोनों की शुरुआत 100 से होती है और दर 8% सालाना है। साधारण ब्याज (बैंगनी) हर साल बस 8 जोड़ता है और 340 तक पहुँचता है, जबकि चक्रवृद्धि (नीला) में ब्याज पर भी ब्याज मिलता है और रकम 1,006 हो जाती है। पहले दस साल फ़र्क कम दिखता है, इसलिए दर के साथ साल बदलकर भी देखें।'),
  'zh': ('单利和复利，30 年后差多少',
         '同样从 100 开始，年利率 8%。单利（紫色）每年固定加 8，30 年后是 340；复利（蓝色）连利息也继续生息，最后到 1,006。前十年差距很小，所以计算时别只改利率，也把年数拉长试试。'),
  'ar': ('الفائدة البسيطة والمركبة خلال 30 سنة',
         'يبدأ المبلغان من 100 بمعدل 8% سنويًا. الفائدة البسيطة (البنفسجي) تضيف 8 كل سنة فتصل إلى 340، أما المركبة (الأزرق) فتُحسب على الفوائد السابقة أيضًا فتصل إلى 1006. الفرق صغير في السنوات العشر الأولى، لذلك جرّب تغيير عدد السنوات وليس المعدل فقط.'),
 },
 'loan': {
  'en': ('Where each monthly payment goes',
         'A loan of 100 at 6% a year over 30 years costs the same 0.60 every month. At first most of it is interest (pink) and little is principal (blue); the two parts only become equal after about 18 years, while the balance curve falls slowly and then fast. That is why extra payments made early save the most interest.'),
  'ko': ('매달 내는 돈, 이자와 원금은 얼마씩?',
         '100을 연 6%, 30년 원리금균등으로 갚으면 매달 내는 돈은 0.60으로 같습니다. 처음에는 대부분 이자(분홍)이고 원금(파랑)은 조금이며, 약 18년이 지나야 반반이 됩니다. 잔액이 초반에 천천히 줄기 때문에, 여윳돈은 일찍 갚을수록 이자가 많이 줄어듭니다.'),
  'ru': ('Из чего состоит ежемесячный платёж',
         'Кредит 100 под 6% годовых на 30 лет: платёж каждый месяц один и тот же — 0,60. Сначала почти всё уходит на проценты (розовый) и мало на основной долг (синий), поровну становится только примерно через 18 лет. Остаток вначале снижается медленно, поэтому досрочные платежи выгоднее вносить как можно раньше.'),
  'zh': ('每月还的钱，多少是利息、多少是本金？',
         '借 100，年利率 6%，30 年等额本息，每月都还 0.60。刚开始大部分是利息（粉色），本金（蓝色）很少，大约 18 年后才各占一半。前期余额降得慢，所以想提前还款的话，越早还越省利息。'),
  'tw': ('每月月付金裡，利息和本金各多少？',
         '假設貸款 100、年利率 6%、30 年本息平均攤還，每月都繳 0.60。一開始大多是利息（粉紅），本金（藍色）很少，大約 18 年後才各占一半。前期餘額降得慢，所以有閒錢提早還本，省下的利息最多。'),
  'ar': ('أين يذهب قسطك الشهري؟',
         'قرض قيمته 100 بمعدل 6% سنويًا لمدة 30 سنة، وقسطه ثابت: 0.60 كل شهر. في البداية يذهب معظمه إلى الفائدة (الوردي) وجزء صغير إلى أصل القرض (الأزرق)، ولا يتساويان إلا بعد نحو 18 سنة. الرصيد ينخفض ببطء في البداية، ولهذا يوفّر السداد المبكر فائدة أكبر كلما كان أبكر.'),
 },
 'quadratic': {
  'en': ('How the discriminant decides the number of roots',
         'Here a = 1 and b = −2 stay fixed while c grows, so the parabola slides up. It crosses the x-axis twice while b² − 4ac is positive, touches it once at 0, and misses it when the value is negative. Check the sign of the discriminant first and you know what kind of answer to expect.'),
  'ko': ('판별식으로 보는 근의 개수',
         'a = 1, b = −2는 그대로 두고 c만 키우면 포물선이 위로 올라갑니다. b² − 4ac가 양수면 x축과 두 번 만나고, 0이면 한 점에서 닿고, 음수면 만나지 않습니다. 풀기 전에 판별식 부호부터 보면 실근이 몇 개인지 바로 알 수 있습니다.'),
  'ru': ('Как дискриминант определяет число корней',
         'Коэффициенты a = 1 и b = −2 не меняются, а c растёт, и парабола поднимается. Пока b² − 4ac больше нуля, она пересекает ось x дважды, при нуле касается в одной точке, а при отрицательном значении не достаёт до оси. Сначала посмотрите на знак дискриминанта — и сразу ясно, сколько будет действительных корней.'),
  'tw': ('用判別式看有幾個根',
         'a = 1、b = −2 不變，只把 c 調大，拋物線就往上移。b² − 4ac 為正時和 x 軸交於兩點，等於 0 時剛好碰到一點，為負時就碰不到。解題前先看判別式的正負，就知道會有幾個實根。'),
  'jp': ('判別式でわかる解の個数',
         'a = 1、b = −2 のまま c だけを大きくすると、放物線が上へ動きます。b² − 4ac が正なら x 軸と2回交わり、0 なら1点で接し、負なら交わりません。解く前に判別式の符号を見れば、実数解がいくつあるかすぐにわかります。'),
  'hi': ('विविक्तकर से मूलों की संख्या',
         'a = 1 और b = −2 वही रहते हैं, सिर्फ़ c बढ़ता है, इसलिए परवलय ऊपर खिसकता है। b² − 4ac धनात्मक हो तो वह x-अक्ष को दो बार काटता है, 0 हो तो एक जगह छूता है और ऋणात्मक हो तो मिलता ही नहीं। हल करने से पहले इसका चिह्न देख लें, वास्तविक मूल कितने होंगे यह तुरंत पता चल जाएगा।'),
  'zh': ('用判别式看有几个根',
         'a = 1、b = −2 不变，只让 c 变大，抛物线就往上移。b² − 4ac 为正时与 x 轴有两个交点，等于 0 时只碰到一点，为负时没有交点。解题前先看判别式的正负，就知道有几个实数根。'),
  'ar': ('كيف يحدد المميز عدد الجذور',
         'تبقى a = 1 و b = −2 ثابتتين وتكبر c فقط، فيرتفع القطع المكافئ. إذا كان b² − 4ac موجبًا قطع محور x مرتين، وإذا كان صفرًا لمسه في نقطة واحدة، وإذا كان سالبًا لم يصل إليه. انظر إلى إشارة المميز أولًا لتعرف عدد الجذور الحقيقية قبل الحل.'),
 },
 'pythagoras': {
  'en': ('Why 3² + 4² = 5²',
         'The squares on the two short sides hold 9 and 16 small tiles. Move all of them to the longest side and they fill its 5 × 5 square exactly: 25 tiles. In the calculator, add the squares of the two legs to get the hypotenuse, or subtract when a leg is missing.'),
  'ko': ('3² + 4² = 5²가 되는 이유',
         '직각을 낀 두 변의 정사각형에는 작은 칸이 9개, 16개 들어 있습니다. 이 칸을 모두 빗변 쪽으로 옮기면 5 × 5 정사각형 25칸이 빈틈없이 채워집니다. 빗변을 구할 때는 두 변의 제곱을 더하고, 다른 한 변을 구할 때는 빼면 됩니다.'),
  'ru': ('Почему 3² + 4² = 5²',
         'В квадратах на катетах помещается 9 и 16 одинаковых клеток. Если перенести их все к гипотенузе, они ровно заполнят квадрат 5 × 5, то есть 25 клеток. Чтобы найти гипотенузу, квадраты катетов складывают, а чтобы найти катет — вычитают.'),
  'tw': ('為什麼 3² + 4² = 5²',
         '兩條直角邊上的正方形，分別有 9 格和 16 格。把這些小格全部搬到斜邊上，剛好排滿 5 × 5 的 25 格。求斜邊時把兩股的平方相加，求其中一股時就用減的。'),
  'jp': ('3² + 4² = 5² になる理由',
         '直角をはさむ2辺の正方形には、小さなマスが9個と16個入っています。全部を斜辺側に移すと、5 × 5 の25マスがすき間なく埋まります。斜辺を求めるときは2辺の2乗を足し、残りの1辺を求めるときは引きます。'),
  'hi': ('3² + 4² = 5² क्यों होता है',
         'समकोण वाली दोनों भुजाओं के वर्गों में 9 और 16 छोटे खाने हैं। सबको कर्ण की तरफ़ ले जाएँ तो 5 × 5 का वर्ग, यानी 25 खाने, पूरा भर जाता है। कर्ण निकालना हो तो दोनों भुजाओं के वर्ग जोड़ें, और कोई भुजा निकालनी हो तो घटाएँ।'),
  'zh': ('为什么 3² + 4² = 5²',
         '两条直角边上的正方形里，分别有 9 个和 16 个小格。把它们全部搬到斜边上，正好铺满 5 × 5 的 25 格。求斜边时把两条直角边的平方相加，求直角边时用减法。'),
  'ar': ('لماذا 3² + 4² = 5²؟',
         'في المربعين على ضلعي الزاوية القائمة 9 و16 خانة صغيرة. انقلها كلها إلى الوتر فتملأ مربع 5 × 5 تمامًا، أي 25 خانة. لإيجاد الوتر اجمع مربعي الضلعين، ولإيجاد ضلع ناقص اطرح.'),
 },
 'unitcircle': {
  'en': ('How sine and cosine come out of a circle',
         'As the point goes round a circle of radius 1, its height is the sine (blue) and its sideways position is the cosine (pink). Follow both over a full turn and the two waves appear. The stops at 30°, 45°, 60° and 90° show the values worth remembering, so you can check a result by eye.'),
  'ko': ('원에서 나오는 사인과 코사인',
         '반지름이 1인 원 위를 점이 돌 때, 점의 높이가 사인(파랑), 가로 위치가 코사인(분홍)입니다. 한 바퀴를 따라가면 두 물결 곡선이 그려집니다. 30°, 45°, 60°, 90°에서 잠깐 멈춰 값을 보여 주니, 자주 쓰는 값을 눈에 익혀 두면 결과가 맞는지 금방 확인할 수 있습니다.'),
  'ru': ('Как из окружности получаются синус и косинус',
         'Точка идёт по окружности радиуса 1: её высота — это синус (синий), а положение по горизонтали — косинус (розовый). За полный оборот получаются две волны. На 30°, 45°, 60° и 90° движение останавливается: эти значения полезно помнить, чтобы быстро проверять ответ.'),
  'tw': ('正弦和餘弦怎麼從圓來',
         '點在半徑為 1 的圓上轉動時，高度就是正弦（藍色），左右位置就是餘弦（粉紅）。轉完一圈，就畫出兩條波浪線。影片會在 30°、45°、60°、90° 停一下，記住這幾個值，就能很快檢查答案。'),
  'jp': ('円から生まれるサインとコサイン',
         '半径1の円の上を点が回るとき、点の高さがサイン（青）、横の位置がコサイン（ピンク）です。1周分をたどると、2本の波ができます。30°、45°、60°、90° では少し止まるので、よく使う値を覚えておくと答えの確認が早くなります。'),
  'hi': ('वृत्त से साइन और कोसाइन कैसे बनते हैं',
         'बिंदु 1 त्रिज्या वाले वृत्त पर घूमता है: उसकी ऊँचाई साइन (नीला) है और दाएँ-बाएँ की स्थिति कोसाइन (गुलाबी)। पूरा चक्कर लगाने पर दो लहरें बन जाती हैं। 30°, 45°, 60° और 90° पर वीडियो रुकता है; ये मान याद रहें तो जवाब तुरंत जाँच सकते हैं।'),
  'zh': ('正弦和余弦怎样从圆里来',
         '点在半径为 1 的圆上转动时，高度就是正弦（蓝色），左右位置就是余弦（粉色）。转完一圈，就画出两条波浪线。视频会在 30°、45°、60°、90° 停一下，记住这几个值，检查答案会快很多。'),
  'nl': ('Zo ontstaan sinus en cosinus uit een cirkel',
         'Een punt draait rond op een cirkel met straal 1. De hoogte is de sinus (blauw), de plaats van links naar rechts is de cosinus (roze), en na één ronde zie je twee golven. Bij 30°, 45°, 60° en 90° staat het beeld even stil: ken je die waarden, dan controleer je een uitkomst zo.'),
  'ar': ('كيف يخرج الجيب وجيب التمام من الدائرة',
         'تدور النقطة على دائرة نصف قطرها 1: ارتفاعها هو الجيب sin (الأزرق)، وموضعها الأفقي هو جيب التمام cos (الوردي). بعد دورة كاملة تظهر موجتان. يتوقف الفيديو عند 30° و45° و60° و90°، وحفظ هذه القيم يساعدك على التحقق من النتيجة بسرعة.'),
 },
 'normal': {
  'en': ('The 68–95–99.7 rule in motion',
         'About 68.27% of the area lies within one standard deviation of the mean, 95.45% within two and 99.73% within three. Changing the mean μ slides the curve sideways, and changing σ makes it narrow or wide, but the shares stay the same. So divide the distance from the mean by σ to see how unusual a value is.'),
  'ko': ('움직임으로 보는 68–95–99.7 규칙',
         '정규분포에서는 평균에서 표준편차 1개 안에 68.27%, 2개 안에 95.45%, 3개 안에 99.73%가 들어갑니다. 평균 μ가 바뀌면 곡선이 옆으로 옮겨 가고 σ가 바뀌면 좁아지거나 넓어지지만, 이 비율은 그대로입니다. 어떤 값이 얼마나 드문지 보려면 평균과의 차이를 σ로 나눠 보세요.'),
  'ru': ('Правило 68–95–99,7 в движении',
         'При нормальном распределении в пределах одного стандартного отклонения от среднего лежит 68,27% значений, двух — 95,45%, трёх — 99,73%. Если меняется среднее μ, кривая сдвигается, если меняется σ — сужается или расширяется, но эти доли остаются прежними. Разделите отклонение от среднего на σ, и станет видно, насколько значение редкое.'),
  'tw': ('用動畫看 68–95–99.7 法則',
         '在常態分布中，距離平均數 1 個標準差以內約占 68.27%，2 個以內 95.45%，3 個以內 99.73%。平均數 μ 改變時曲線左右移動，σ 改變時變窄或變寬，但這些比例不變。想知道某個數值有多罕見，把它和平均數的差除以 σ 就行。'),
  'jp': ('動きで見る 68–95–99.7 ルール',
         '正規分布では、平均から標準偏差1つ分の範囲に68.27%、2つ分に95.45%、3つ分に99.73%が入ります。平均 μ を変えると曲線は横に動き、σ を変えると細くなったり広がったりしますが、この割合は変わりません。ある値がどれくらい珍しいかは、平均との差を σ で割るとわかります。'),
  'hi': ('68–95–99.7 नियम, चलते हुए चित्र में',
         'सामान्य बंटन में माध्य से 1 मानक विचलन के अंदर 68.27%, 2 के अंदर 95.45% और 3 के अंदर 99.73% मान आते हैं। माध्य μ बदलने पर वक्र दाएँ-बाएँ खिसकता है और σ बदलने पर पतला या चौड़ा होता है, पर ये हिस्से वही रहते हैं। कोई मान कितना असामान्य है, यह देखने के लिए माध्य से उसके अंतर को σ से भाग दें।'),
  'zh': ('用动画看 68–95–99.7 法则',
         '在正态分布中，距离平均数 1 个标准差以内约占 68.27%，2 个以内 95.45%，3 个以内 99.73%。平均数 μ 变了，曲线左右移动；σ 变了，曲线变窄或变宽，但这些比例不变。想知道某个数值有多罕见，用它与平均数的差除以 σ 即可。'),
  'ar': ('قاعدة 68–95–99.7 بالحركة',
         'في التوزيع الطبيعي يقع 68.27% من القيم ضمن انحراف معياري واحد عن المتوسط، و95.45% ضمن انحرافين، و99.73% ضمن ثلاثة. تغيير المتوسط μ يحرّك المنحنى جانبًا، وتغيير σ يجعله أضيق أو أوسع، لكن هذه النسب لا تتغير. لمعرفة مدى ندرة قيمة ما، اقسم بُعدها عن المتوسط على σ.'),
 },
 'derivative': {
  'en': ('From a secant line to the derivative',
         'A line through two points of f(x) = x³ − 3x turns into the tangent as the gap h shrinks to 0, and its slope settles at −3. The tangent then slides along the curve while the graph of f′(x) = 3x² − 3 is drawn from its slope. Where the slope is 0, at x = −1 and x = 1, the curve turns, so solve f′(x) = 0 to find high and low points.'),
  'ko': ('두 점을 지나는 직선이 접선이 되기까지',
         'f(x) = x³ − 3x 위의 두 점을 잇는 직선은 간격 h가 0에 가까워질수록 접선이 되고, 기울기는 −3에 다가갑니다. 이어서 접선이 곡선을 따라 움직이며 그 기울기로 f′(x) = 3x² − 3 그래프가 그려집니다. 기울기가 0인 x = −1과 1에서 곡선의 방향이 바뀌므로, 극대·극소를 찾을 때는 f′(x) = 0을 풀면 됩니다.'),
 },
 'matrix': {
  'en': ('Multiplying matrices = one move after another',
         'The columns of a matrix show where the blue and pink arrows land. In BA the matrix on the right goes first: A slants the grid, then B stretches it, and the result is [2 2; 0 1]. Swap the order and AB gives [2 1; 0 1], so enter the matrices in the right order in the calculator.'),
  'ko': ('행렬 곱셈은 변환을 이어서 하는 것',
         '행렬의 각 열은 파란 화살표와 분홍 화살표가 옮겨 가는 자리입니다. BA에서는 오른쪽 A가 먼저라서 격자가 기울어진 다음 B로 늘어나고, 결과는 [2 2; 0 1]입니다. 순서를 바꾼 AB는 [2 1; 0 1]로 달라지니, 계산기에 넣을 때 앞뒤 순서를 꼭 확인하세요.'),
  'ru': ('Умножение матриц — это два преобразования подряд',
         'Столбцы матрицы показывают, куда попадут синяя и розовая стрелки. В произведении BA первой действует правая матрица: A наклоняет сетку, затем B её растягивает, и получается [2 2; 0 1]. В обратном порядке AB = [2 1; 0 1], поэтому при вводе следите, какая матрица стоит первой.'),
  'tw': ('矩陣相乘，就是接連做兩次變換',
         '矩陣的每一行（直行）代表藍色和粉紅箭頭會移到哪裡。計算 BA 時右邊的 A 先作用：格子先傾斜，再由 B 拉長，結果是 [2 2; 0 1]。順序對調後 AB 變成 [2 1; 0 1]，所以輸入時要留意哪個矩陣在前。'),
  'jp': ('行列のかけ算は、変換を続けて行うこと',
         '行列の各列は、青とピンクの矢印の移動先を表します。BA では右側の A が先にはたらき、格子が傾いてから B で横に伸び、結果は [2 2; 0 1] です。順番を入れ替えた AB は [2 1; 0 1] と別の答えになるので、入力するときは左右の順に気をつけてください。'),
  'hi': ('आव्यूह गुणा यानी एक के बाद एक बदलाव',
         'आव्यूह के स्तंभ बताते हैं कि नीला और गुलाबी तीर कहाँ पहुँचेंगे। BA में दाईं ओर वाला A पहले काम करता है: जाली पहले तिरछी होती है, फिर B उसे खींचता है और नतीजा [2 2; 0 1] आता है। क्रम बदलने पर AB = [2 1; 0 1] हो जाता है, इसलिए भरते समय देख लें कि कौन-सा आव्यूह पहले है।'),
  'zh': ('矩阵相乘，就是接连做两次变换',
         '矩阵的每一列表示蓝色和粉色箭头会移到哪里。计算 BA 时右边的 A 先起作用：网格先倾斜，再由 B 拉长，结果是 [2 2; 0 1]。顺序对调后 AB 变成 [2 1; 0 1]，所以输入时要看清哪个矩阵在前。'),
  'nl': ('Matrices vermenigvuldigen: twee bewerkingen na elkaar',
         'De kolommen van een matrix laten zien waar de blauwe en de roze pijl terechtkomen. Bij BA komt de rechter matrix eerst: A maakt het rooster scheef, daarna rekt B het uit, met [2 2; 0 1] als uitkomst. Draai je de volgorde om, dan geeft AB [2 1; 0 1]. Let bij het invullen dus op welke matrix links staat.'),
  'ar': ('ضرب المصفوفات: تحويل يتبعه تحويل',
         'تبيّن أعمدة المصفوفة أين يصل السهمان الأزرق والوردي. في BA تعمل المصفوفة اليمنى أولًا: تُميل A الشبكة ثم تمدّها B، والناتج صفّه الأول 2، 2 وصفّه الثاني 0، 1. إذا عكست الترتيب صار الصف الأول في AB هو 2، 1، لذلك انتبه إلى ترتيب المصفوفتين عند الإدخال.'),
 },
 'vector': {
  'en': ('What a matrix does to vectors',
         'The blue arrow starts as the vector (1, 0) and the pink one as (0, 1). Matrix A slants the grid and B stretches it, so in BA the pink arrow ends at (2, 1), but in AB it ends at (1, 1). Every other vector is a mix of these two arrows, which is why you can work with vectors one component at a time.'),
  'ko': ('행렬이 벡터를 옮기는 모습',
         '파란 화살표는 벡터 (1, 0), 분홍 화살표는 (0, 1)에서 출발합니다. A는 격자를 기울이고 B는 늘려서, BA를 하면 분홍 화살표가 (2, 1)로 가지만 AB를 하면 (1, 1)로 갑니다. 다른 벡터는 모두 이 두 화살표를 섞은 것이라서, 벡터 계산은 성분별로 나누어 하면 됩니다.'),
 },
}

CSS = ('<style>.hl-mv{margin:18px 0 20px;padding:0;max-width:640px}.hl-mv h3{margin:0 0 8px;font-weight:600;line-height:1.4;overflow-wrap:anywhere}'
       '.hl-mv video{display:block;width:100%;height:auto;aspect-ratio:16/9;border-radius:10px;background:#2c3048}'
       '.hl-mv figcaption{margin:8px 0 0;font-size:14.5px;line-height:1.7;text-align:start;overflow-wrap:anywhere}</style>')
# 화면에 절반쯤 들어오면 재생, 나가면 멈춤. 사용자가 직접 멈춘 뒤에는 다시 틀지 않는다.
JS = ('<script>(function(){var v=document.querySelector(".hl-mv video"),a=0,u=0;if(!v||!("IntersectionObserver" in window)||'
      'matchMedia("(prefers-reduced-motion:reduce)").matches)return;'
      'v.addEventListener("pause",function(){if(!a)u=1;a=0});v.addEventListener("play",function(){u=0});'
      'new IntersectionObserver(function(e){if(e[e.length-1].isIntersecting){if(!u&&v.paused){var p=v.play();p&&p.catch(function(){})}}'
      'else if(!v.paused){a=1;v.pause()}},{threshold:.4}).observe(v)})()</script>')


def ver(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()[:10]


def block(vid, key, lang, hl, url):
    title, cap = T[key][lang]
    m, t = '/assets/mv/%s.mp4' % vid, '/assets/mv/%s.webp' % vid
    m += '?v=' + ver(os.path.join(MV, vid + '.mp4')); t += '?v=' + ver(os.path.join(MV, vid + '.webp'))
    ld = {'@context': 'https://schema.org', '@type': 'VideoObject', 'name': title, 'description': cap,
          'thumbnailUrl': [SITE + t], 'uploadDate': DATES.get(vid, DATE), 'duration': 'PT%dS' % round(META[vid]['dur']),
          'contentUrl': SITE + m, 'url': url, 'inLanguage': hl}
    e = html.escape
    if lang == 'ar':                              # 오른쪽부터 쓰는 글 안의 공식은 왼쪽부터 읽히게 묶음
        e = lambda x: re.sub(r"[(A-Za-z0-9][A-Za-z0-9²³×+−=–.,()μσθ ]*[A-Za-z0-9²³)]",
                             lambda m: '<bdi dir="ltr">%s</bdi>' % m.group(0) if re.search('[=+−×–(]', m.group(0)) else m.group(0), html.escape(x))
    return ('<figure class="hl-mv">%s<h3>%s</h3><video muted playsinline loop preload="none" controls poster="%s" width="1280" height="720" '
            'aria-label="%s"><source src="%s" type="video/mp4"></video><figcaption>%s</figcaption>%s</figure>'
            '<script type="application/ld+json">%s</script>'
            % (CSS, e(title), t, html.escape(title), m, e(cap), JS, json.dumps(ld, ensure_ascii=False).replace('</', '<\\/')))


def place(s):
    """넣을 자리(글자 위치)와 자리 종류"""
    m = re.search(r'<article\b[^>]*\bid="hl-explain"[^>]*>', s)
    if m:
        end = s.find('</article>', m.end())
        i = s.find('<h3', m.end(), end)
        return i if i > 0 else None
    m = re.search(r'<(article|section)\b[^>]*\bclass="card help"[^>]*>', s)
    if m:
        end = s.find('</%s>' % m.group(1), m.end())
        h = re.search(r'<h2\b[^>]*\bid="how"', s[m.end():end])
        if h:
            return m.end() + h.start()
        i = s.find('</h2>', m.end(), end)
        return i + 5 if i > 0 else None
    return None


def targets():
    for rel, (vid, key) in COMMON.items():
        for lang in LANGS:
            yield '%s/%s' % (lang, rel), lang, vid, key
    for p, key in EXTRA.items():
        cc = p.split('/')[0]
        yield p, 'en' if cc == 'sg' else cc, key, key


def main():
    out, bad = [], []
    for page, lang, vid, key in targets():
        p = os.path.join(ROOT, page + '.html')
        if not os.path.exists(p):
            continue
        s = open(p, encoding='utf-8').read()
        if 'class="hl-mv"' in s:
            out.append((page, vid)); continue
        if 'http-equiv="refresh"' in s[:3000]:
            continue
        if 'id="x-root"' in s:  # 통째로 새로 만든 쪽은 색을 고를 수 있는 그래프가 따로 있음 (2026-12-27)
            continue
        hl = re.search(r'<html[^>]*\blang="([^"]+)"', s)
        i = place(s)
        if not hl or not hl.group(1).lower().startswith(HL[page.split('/')[0]]) or i is None or lang not in T[key]:
            bad.append(page); continue
        s = s[:i] + block(vid, key, lang, hl.group(1), '%s/%s.html' % (SITE, page)) + s[i:]
        open(p, 'w', encoding='utf-8').write(s)
        out.append((page, vid))
    print('mv: %d pages' % len(out))
    if '--list' in sys.argv:
        for x in out: print(*x)
    if bad:
        print('mv: skipped (layout/lang/text):', ', '.join(bad))
    if len(out) < MIN_PAGES:
        raise SystemExit('mv: expected at least %d pages' % MIN_PAGES)


if __name__ == '__main__':
    main()
