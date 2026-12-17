"""/jp/kawase-keisan.html (2026-12-17) — Japanese, readers in Japan. Written for Japan (not a translation of the zh page).

THIS PAGE IS NOT AN OVERLAY PAGE. /jp/kawase-keisan.html does not exist in the original site: it is generated at every
deploy by build/fx/gen_fx_pages.py (lang 'ja') from the data-fx branch (ECB reference rates, fx/latest.json + fx/hist.json).
So this script runs AT DEPLOY, right after the "FX data + currency converter pages" step (next to the zh step):

    python3 build/pages/jp_kawase_keisan.py _site

It rewrites the generated page in place: title/description (ECB date instead of "今日"), byline + TOC, fee note under the
fee field, table heading, answer-first summary box (computed from the data, so it follows the ECB date — summaries.json is
not used for this page), the <article class="card help"> (every rate-dependent number is computed from the same
_site/fx/latest.json and fx/hist.json the page itself uses and labelled with the ECB date), and the FAQPage JSON-LD.
Idempotent (marker <!--hl:jpfx-->). If the page or fx data is missing (FX step failed) it does nothing and exits 0.
Run without an argument it only prints this note.

Calculator: formula unchanged (/assets/fx.js): result = amount × R[to] ÷ R[from] (R = ECB rates per 1 EUR);
with fee f: "pay amount×(1+f) to get result" / "pay amount, get result×(1−f)". Number input bug ("100,000" read as 100,
full-width digits read as 0) is fixed by build/patch_fx_num.py (separate deploy step, also covers this page).
Text fixes: the generator's FAQ called the ECB rate "仲値" (in Japan 仲値/TTM means a bank's own mid rate for customers)
and claimed "1〜3％程度が多い" for bank/card markups (not verifiable on an official page) — both removed.

Official sources checked 2026-12-17:
- ECB, euro foreign exchange reference rates
  (https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/index.en.html):
  published around 16:00 CET every working day except TARGET closing days; concertation around 14:10 CET; for information
  purposes only, use for transactions strongly discouraged; JPY included.
- 日本銀行「外国為替市況」の解説 (https://www.boj.or.jp/statistics/outline/exp/exrateyen.htm): interbank-market rates,
  different from the rate individuals get at bank counters; published every business day around 17:50.
  外国為替市況（日次）(https://www.boj.or.jp/statistics/market/forex/fxdaily/index.htm): USD/JPY and EUR/USD spot at
  9:00 and 17:00 in the time-series database; EUR/JPY can be calculated from the two.
- 国税庁 所得税基本通達57の3-2 (https://www.nta.go.jp/law/tsutatsu/kihon/shotoku/11a/01.htm): yen conversion at TTM
  (対顧客直物電信売相場と電信買相場の仲値) of the transaction date; TTB for income/assets and TTS for expenses/liabilities
  allowed for real estate/business/forestry/misc. income if applied continuously; main bank's rate; no rate that day →
  nearest earlier day.
- 国税庁 質疑応答 保有する外国通貨を他の外国通貨に交換した場合 (https://www.nta.go.jp/law/shitsugi/shotoku/02/41.htm):
  exchange gain must be recognised as income even when exchanging USD into EUR.
- 国税庁 No.1521 FXの課税関係 (https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1521.htm, 令和8年4月1日現在):
  FX with registered dealers / exchanges → 先物取引に係る雑所得等, 所得税15% + 地方税5%, 申告分離課税; 復興特別所得税 2.1%
  of income tax for 2013–2047, from 2027-01-01 1.1% plus 防衛特別所得税 1%; no 損益通算 with other income; loss carried
  forward 3 years.  15%×1.021 = 15.315% → 20.315% in total for 2026.
- 国税庁 No.1900 (https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1900.htm, 令和8年4月1日現在): one employer,
  fully withheld salary, other income over 20万円 → 確定申告 needed.
- 国税庁レポート2026 (https://www.nta.go.jp/about/introduction/torikumi/report/2026/04_4.htm): 国外送金等調書 — banks report
  inbound/outbound remittances over 100万円 to the tax office; 国外財産調書 over 5,000万円 on 31 Dec.
- 財務省 FAQ (https://www.mof.go.jp/faq/international_policy/10ca.htm): remittance between Japan and abroad over
  3,000万円相当額 → 事後報告 (外為法第55条); forms on the BOJ website.
- 財務省 外貨両替を行う方々へ 2026年7月 (https://www.mof.go.jp/policy/international_policy/gaitame_kawase/exchanger/pamphlet.pdf):
  取引時確認 for exchanges over 200万円相当額 per transaction; obviously split transactions count as one.
- 税関 支払手段等の携帯輸出入の手続 (https://www.customs.go.jp/kaigairyoko/shiharaishudan.htm): over 100万円相当額
  (to North Korea 10万円) of cash (yen or foreign), cheques incl. traveller's cheques, promissory notes, securities →
  支払手段等の携帯輸出・輸入申告書; gold bars of 90%+ purity over 1kg also declared.
- 税関 カスタムスアンサー1406 (https://www.customs.go.jp/tetsuzuki/c-answer/imtsukan/1406_jr.htm): customs valuation rate
  = weekly average of the market rate in the week before last, published weekly by the customs director.
- 金融庁 いわゆる外国為替証拠金取引について (https://www.fsa.go.jp/ordinary/iwagai/): individuals' OTC FX needs margin of
  at least 4% of the trade value (leverage 25x or less) for any currency pair; only registered firms may offer FX.
Left out (not verified on an official page today): any bank's TTS/TTB spread or cash-exchange margin, card-scheme
conversion fees (the generator's "1〜3％" claim removed), the time banks fix their TTM, 住民税 rules for income under
20万円, the 外貨預金 income category name.
"""
import html, json, os, re, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from enrich_lib import table, TBL_CSS, TOP_CSS  # noqa: E402

P = '/jp/kawase-keisan.html'
CHK = '2026年12月17日'
MARK = '<!--hl:jpfx-->'
BOXSTYLE = 'background:#F3F8FF;border:1px solid #D6E6FD;border-radius:12px;padding:12px 14px;margin:0 0 14px;line-height:1.6'

NAMES = {'USD': '米ドル', 'EUR': 'ユーロ', 'KRW': '韓国ウォン', 'CNY': '人民元', 'GBP': '英ポンド', 'AUD': '豪ドル',
         'THB': 'タイバーツ', 'CHF': 'スイスフラン', 'CAD': 'カナダドル', 'SGD': 'シンガポールドル', 'HKD': '香港ドル',
         'NZD': 'NZドル', 'PHP': 'フィリピンペソ'}
PER = {'KRW': 100, 'IDR': 100}   # 日本の銀行の表示に合わせ、ウォンは100ウォンあたり


def money(x, dp=2):
    return f'{x:,.{dp}f}'


def yen(x):
    return f'{x:,.0f}円'


def make(R, DATE, H):
    y, m, d = DATE.split('-')
    DT = f'{y}年{int(m)}月{int(d)}日'
    rt = lambda a, b: R[b] / R[a]
    usd = rt('USD', 'JPY')          # 1ドル = ○円
    eur = rt('EUR', 'JPY')

    # ---- worked examples, page formula v = a × R[to]/R[from]; fee f: pay a(1+f) → v, or pay a → v(1−f) ----
    e1 = 100000 * rt('JPY', 'USD')            # 10万円 → USD (Hawaii)
    e1_pay = 100000 * 1.02                    # fee field 2 → pay 102,000円 to get e1
    e1_get = e1 * (1 - 0.02)                  # or pay 100,000円, get e1×0.98
    e2 = 50000 * rt('JPY', 'KRW')             # 5万円 → KRW (Seoul)
    e3 = 49.99 * usd                          # $49.99 online shop
    e3c = e3 * 1.02                           # if 2 % is added (illustration)
    e4 = 1000 * eur                           # €1,000 received
    e5 = 7000 * usd                           # US$7,000 tuition sent
    e6 = 10000 * usd * 0.04                   # FX: margin for 10,000 USD
    e7_tax_i = 300000 * 0.15315               # FX profit 30万円: income tax + reconstruction
    e7_tax_l = 300000 * 0.05
    e8 = 200 * rt('GBP', 'JPY')               # £200 → JPY
    assert abs(e1 * usd - 100000) < 1e-6 and abs(e1_get - e1 * 0.98) < 1e-9
    assert round(e7_tax_i + e7_tax_l) == 60945

    # ---- tables ----
    cur = [c for c in ['USD', 'EUR', 'KRW', 'CNY', 'GBP', 'AUD', 'THB', 'CHF', 'CAD', 'SGD', 'HKD', 'NZD'] if c in R]
    t_man = table(['通貨', '1万円で約', '1単位あたりの円'],
                  [[f'{NAMES[c]}（{c}）', f'{money(10000 * rt("JPY", c))} {c}',
                    f'{PER.get(c, 1)} {c} = {money(PER.get(c, 1) * rt(c, "JPY"))}円'] for c in cur])
    t_lim = table(['通貨', '100万円相当', '200万円相当', '3,000万円相当'],
                  [[f'{NAMES[c]}（{c}）', f'{money(1e6 * rt("JPY", c), 0)} {c}', f'{money(2e6 * rt("JPY", c), 0)} {c}',
                    f'{money(3e7 * rt("JPY", c), 0)} {c}'] for c in ['USD', 'EUR', 'KRW', 'CNY', 'GBP', 'AUD'] if c in R])
    t_usd = table(['ドル', f'{DT}のECBレートで', '仮に2%上乗せされると', '差額'],
                  [[f'{a:,} ドル', yen(a * usd), yen(a * usd * 1.02), yen(a * usd * 0.02)]
                   for a in (100, 500, 1000, 3000, 5000, 10000)])
    rows90 = []
    for c in ['USD', 'EUR', 'GBP', 'AUD', 'CNY', 'KRW']:
        if c not in H['rates'] or 'JPY' not in H['rates']:
            continue
        k = PER.get(c, 1)
        s = [H['rates']['JPY'][i] / H['rates'][c][i] * k for i in range(len(H['dates']))
             if H['rates']['JPY'][i] and H['rates'][c][i]]
        if len(s) < 2:
            continue
        ch = (s[-1] / s[0] - 1) * 100
        word = '円安' if ch > 0.05 else ('円高' if ch < -0.05 else 'ほぼ横ばい')
        rows90.append([f'{k} {c}（{NAMES[c]}）', f'{s[0]:,.2f}円', f'{s[-1]:,.2f}円', f'{max(s):,.2f}円', f'{min(s):,.2f}円',
                       f'{ch:+.2f}%（{word}）'])
    t90 = table(['通貨', H['dates'][0], H['dates'][-1], '期間の最高', '期間の最安', '変化'], rows90)
    us90 = [H['rates']['JPY'][i] / H['rates']['USD'][i] for i in range(len(H['dates']))]
    hi, lo = max(us90), min(us90)
    s0, s1 = us90[0], us90[-1]
    gain = (s1 - s0) * 10000                  # 10,000ドルを90日前に買って今日円に戻したら
    gain_txt = (f'{yen(gain)}の為替差益' if gain > 0 else (f'{yen(-gain)}の為替差損' if gain < 0 else '損益なし'))
    move = '円安' if s1 > s0 else '円高'

    ex = lambda a, b: f'1 {a} = {rt(a, b):,.4f} {b}'

    summary = (f'{DT}の欧州中央銀行（ECB）参照レートでは<b>1ドル＝{usd:,.2f}円</b>、1ユーロ＝{eur:,.2f}円です。'
               '銀行で円を外貨に替えるときは、これより円安側のTTS（売りレート）が使われるので、受け取る外貨はこの計算より少なくなります。'
               '2026年も、現金などで<b>100万円相当額</b>を超えて出入国するときは税関への申告が必要です。')

    art = f'''<h2 id="rate">この計算機のレートはどこから来ているか</h2>
<p>使っているのは<b>欧州中央銀行（ECB）の参照レート</b>です。ECBは営業日ごとに中央ヨーロッパ時間の16時ごろ、ユーロに対する各国通貨の値段を1日1回だけ公表します。日本時間では深夜0時ごろ（ヨーロッパの夏時間中は23時ごろ）にあたり、このページはそのあとに切り替わります。いま表示しているのは<b>{DT}</b>のレートで、リアルタイムの相場ではありません。</p>
<p>ECBが出しているのは「1ユーロ＝何円」「1ユーロ＝何ドル」という数字です。ドル円はこの2つから割り算で出します。{ex('EUR', 'JPY')}、{ex('EUR', 'USD')} なので、{ex('USD', 'JPY')} になります。ほかの組み合わせも同じで、<b>結果＝金額×換算先のレート÷元の通貨のレート</b>です。</p>
<p>ECB自身が「情報提供のためのもので、取引に使うことはすすめない」と書いています。旅行の予算を立てる、海外通販の請求額をざっくり見る、外貨の残高を円で把握する、といった使い方に向いています。実際に両替するときの値段は、その日の銀行や両替所の表示がすべてです。</p>
<p>ECBの休業日（TARGETの休業日）には新しいレートが出ないので、直前の営業日の数字のままになります。逆に、日本の祝日でもヨーロッパが営業日なら更新されます。</p>

<h2 id="ttm">TTM・TTS・TTBの違い</h2>
<p>銀行のサイトで外国為替相場を見ると、同じドルに3つも4つも値段が並んでいます。初めて見ると戸惑いますが、仕組みは単純です。</p>
<p><b>TTM</b>は「仲値（なかね）」のことで、銀行がその日の基準にする真ん中の値段です。国税庁の通達では「対顧客直物電信売相場と対顧客直物電信買相場の仲値」と書かれています。</p>
<p><b>TTS</b>は銀行が外貨を売るときの値段、つまり<b>あなたが円で外貨を買うとき</b>の値段です。TTMより円安側（1ドルあたりの円が多い側）に設定されます。</p>
<p><b>TTB</b>は銀行が外貨を買い取るときの値段で、<b>あなたが外貨を円に戻すとき</b>の値段です。こちらはTTMより円高側になります。</p>
<p>TTSとTTBの幅は銀行ごとに違い、外貨の現金（紙幣）を扱うときは、さらに別の値段が使われるのが一般的です。このページのECBレートは、TTMに近い「真ん中」の数字だと考えてください。だから、外貨を買うときは計算結果より少し多く円が要り、外貨を売るときは計算結果より少し少ない円しか戻りません。</p>
<p>もう一つ、ニュースで「東京外国為替市場、17時時点のドル円は…」と聞く数字があります。これは日本銀行が営業日ごとに公表する<b>外国為替市況</b>で、銀行どうしが取引するインターバンク市場のレートです。日本銀行も、個人が銀行の窓口で外貨を売り買いするレートとは違うと説明しています。ECBのレート、日銀の17時のレート、銀行のTTMは、どれも「真ん中」の数字ですが、取る時刻と方法が違うので少しずつずれます。</p>

<h2 id="man">1万円で外貨はいくらになるか</h2>
<p>{DT}のECB参照レートで計算した表です。日本の銀行の表示に合わせて、韓国ウォンだけは100ウォンあたりの円で書いています。</p>
<div id="hl-man">{t_man}</div>
<p class="note">表の数字＝金額×換算先のレート÷元の通貨のレート。上の計算機と同じ式で、手数料は引いていません。</p>

<h2 id="rei">よくある場面で計算してみる</h2>
<h3>ハワイ旅行に10万円分のドルを用意する</h3>
<p>計算機で「JPY → USD」を選び、100000と入れると、<b>{money(e1)}ドル</b>になります（{ex('JPY', 'USD')}）。</p>
<p>手数料欄に2と入れると、「手数料込みで払う／受け取る額」に2つの数字が出ます。{yen(e1_pay)}払えば{money(e1)}ドル、または10万円払って{money(e1_get)}ドル、という意味です。2%は計算の例として入れただけで、どこかの銀行の実際の率ではありません。両替する店のレートを見て、ECBレートより何%不利かを自分で出し、その数字を入れると正確になります。</p>
<h3>ソウル旅行で5万円をウォンにする</h3>
<p>「JPY → KRW」で50000と入れると、約<b>{money(e2, 0)}ウォン</b>です。ウォンは桁が大きいので、日本では「100ウォン＝何円」で見るのが普通です。{DT}のECBレートでは100ウォン＝{money(100 * rt('KRW', 'JPY'))}円でした。現地で1万ウォンの値札を見たら、ざっと{yen(10000 * rt('KRW', 'JPY'))}と考えれば近い数字になります。</p>
<h3>海外通販で49.99ドルの商品を買う</h3>
<p>「USD → JPY」で49.99と入れると<b>{yen(e3)}</b>です。カードの請求額は、カード会社がその日に決めたレートで円にした金額になり、海外事務手数料がかかるカードもあります。仮に合計で2%上乗せされると、請求はおよそ{yen(e3c)}です。カードの会員規約に率が書いてあるので、自分のカードの数字で計算し直してください。</p>
<p>決済画面で「円で支払うか、ドルで支払うか」と聞かれることがあります。円を選ぶと、その場で海外の決済会社が決めたレートが使われ、比べる前に確定してしまいます。迷ったら現地通貨（この場合ドル）を選び、あとでこの計算機と明細を見比べるほうが、何が起きたかを把握しやすいと思います。</p>
<h3>ドイツの取引先から1,000ユーロを受け取る</h3>
<p>「EUR → JPY」で1000と入れると<b>{yen(e4)}</b>です。外貨のまま口座に入るのか、円に替えて入るのかで手取りが変わります。円で受け取る場合は、銀行のTTB（外貨を円に替えるレート）が使われるので、この数字より少なくなります。受け取りの手数料が別にかかる銀行もあります。</p>
<h3>留学先に7,000ドルの学費を送る</h3>
<p>「USD → JPY」で7000と入れると<b>{yen(e5)}</b>です。送金する銀行はTTSを使うので、実際に用意する円はこれより多くなります。下の表は、もし2%分円安側のレートだったら、という比較です。</p>
<div id="hl-usd">{t_usd}</div>
<p class="note">「2%上乗せ」は計算のための仮の数字で、銀行が公表している幅ではありません。</p>
<p>なお、100万円を超える海外送金は、銀行が<b>国外送金等調書</b>という書類を税務署に出します。7,000ドルはこれを超えます。違法なことをしたわけではなく、海外とのお金の出入りを税務署が把握するための仕組みです。</p>
<h3>イギリス旅行で使った200ポンドを円で振り返る</h3>
<p>「GBP → JPY」で200と入れると<b>{yen(e8)}</b>です。旅行から帰ってカードの明細と比べると、自分のカードが実際どのくらい上乗せしていたかがわかります。明細の円額÷この計算機の円額−1が、上乗せの割合です。</p>

<h2 id="yen-yasu">円安・円高はこの数字でどう見えるか</h2>
<p>「1ドル＝150円」が「1ドル＝160円」になると、同じ1ドルを買うのに10円多く払うことになります。円の価値が下がったので<b>円安</b>です。数字が大きくなるのに「安」というのが、最初はわかりにくいところです。</p>
<p>下の表は、ECBの直近{len(H['dates'])}営業日（{H['dates'][0]}から{H['dates'][-1]}）のデータで、1単位あたり何円かを並べたものです。数字が増えていれば円安、減っていれば円高です。</p>
{t90}
<p>ドル円で見ると、この期間の最も円高の日は1ドル＝{lo:,.2f}円、最も円安の日は{hi:,.2f}円でした。1万ドルを両替するなら、その差は約<b>{yen((hi - lo) * 10000)}</b>になります。</p>
<p>では、期間の初めに1万ドルを買い、{H['dates'][-1]}に円に戻していたらどうなったか。ECBレートだけで単純に計算すると、{H['dates'][0]}は1ドル＝{s0:,.2f}円、{H['dates'][-1]}は{s1:,.2f}円なので、{move}の動きで{gain_txt}です（実際には両替のたびにTTSとTTBの差がかかるので、結果はこれより不利になります）。</p>
<p>相場が明日どちらに動くかは、誰にも確実にはわかりません。支払う日と金額が決まっているなら、何回かに分けて両替して、高い日に全部替えてしまう事態を避けるのが現実的なやり方です。</p>

<h2 id="zeikan">現金を持って海外へ行くときの100万円ルール</h2>
<p>現金などを<b>100万円相当額</b>を超えて持って出国・入国するときは、税関に「支払手段等の携帯輸出・輸入申告書」を出します。対象は円の現金だけではありません。外貨の現金、トラベラーズチェックを含む小切手、約束手形、株券や国債などの有価証券も合計します。北朝鮮に向けて持ち出す場合は10万円相当額が基準です。</p>
<p>外貨の場合は「何円相当か」で判断するので、レートしだいで線の位置が動きます。{DT}のECBレートで100万円がいくらにあたるかを出すと、次のとおりです。</p>
<div id="hl-lim">{t_lim}</div>
<p>たとえば手元に5,000ドルと30万円の現金があれば、5,000ドルは約{yen(5000 * usd)}なので、合計で約{yen(5000 * usd + 300000)}です。100万円を超えるかどうかぎりぎりのときは、申告しておくほうが安心です。申告書は空港や港の税関にあり、税関のサイトからも印刷できます。出国のときは、預ける荷物に入れるなら出発ロビーの税関で、機内に持ち込むなら出国審査の前に出します。</p>
<p>純度90%以上の金の地金で1kgを超えるものも、別に申告が必要です。</p>
<p>税関が輸入品の税金を計算するときは、また別のレートを使います。税関長が毎週公示するレートで、輸入申告をした週の前々週の相場の平均がもとになっています。個人輸入の税額がこの計算機の結果と少し違うのは、そのためです。</p>

<h2 id="houkoku">大きな金額を送る・替えるときの決まり</h2>
<p><b>3,000万円</b>相当額を超える海外との送金（受け取りも含む）は、外為法にもとづいて事後に報告が必要です。報告書の様式と書き方は日本銀行のサイトにあります。家の購入資金や事業の大口送金でなければ、まず関係しない金額です。</p>
<p>両替所では、1回の両替が<b>200万円</b>相当額を超えると、本人確認（取引時確認）があります。金額を小さく分けて確認を避けようとしても、明らかに分けたものは1回の取引として扱われます。</p>
<p>年末の12月31日に、海外にある預金や不動産などの財産が合計<b>5,000万円</b>を超える人は、翌年6月30日までに国外財産調書を税務署に出します。海外の銀行に外貨預金がある人は、円にするとどのくらいになるか、年末に一度確かめておくとよいでしょう。</p>

<h2 id="zei">為替でもうけたときの税金</h2>
<p>外貨を円に戻したときに円で増えていれば、その増えた分は<b>所得</b>です。国税庁の質疑応答では、ドルをユーロに替えただけで円に戻していない場合でも、為替差益を所得として扱うと示されています。</p>
<p>円に直すときのレートは、所得税では原則として取引した日のTTMです。その日にレートがない場合は、それより前でいちばん近い日のレートを使います。どの銀行のレートかは、ふだん取引している銀行のもので構いません。このページのECBレートはTTMに近い数字ですが、申告にはTTMを使うのが原則なので、あくまで目安にしてください。</p>
<p>会社員で給与を1か所から受け取り、年末調整で済んでいる人は、給与以外の所得の合計が<b>20万円</b>を超えると確定申告が必要です。為替差益だけで20万円を超える人は多くないかもしれませんが、副業などと合わせて考えてください。</p>

<h2 id="fx">FX（外国為替証拠金取引）の計算</h2>
<p>FXは、証拠金という担保を預けて、その何倍もの金額の通貨を売り買いする取引です。金融庁は、個人の店頭FXでは通貨ペアに関係なく<b>取引金額の4%以上</b>の証拠金が必要だとしています。レバレッジにすると<b>25倍</b>までです。金融商品取引法の登録を受けた業者しか扱えないので、登録のない業者からの勧誘には応じないでください。</p>
<p>1万ドルを取引する場合、{DT}のECBレートでは取引金額が約{yen(10000 * usd)}、必要な証拠金はその4%で約<b>{yen(e6)}</b>です。証拠金以上の損失が出るおそれもある、と金融庁ははっきり書いています。</p>
<p>税金は、登録業者や取引所でのFXなら「先物取引に係る雑所得等」として、ほかの所得と分けて計算します（申告分離課税）。税率は所得税15%と住民税5%で、2026年分は所得税に2.1%の復興特別所得税が上乗せされるため、合計<b>20.315%</b>です。たとえば年間の利益が30万円なら、所得税と復興特別所得税で約{yen(e7_tax_i)}、住民税で{yen(e7_tax_l)}、合わせて約{yen(e7_tax_i + e7_tax_l)}になります。</p>
<p>損失は給与などほかの所得と差し引きできませんが、確定申告をしておけば翌年以後3年間の同じ種類の利益と相殺できます。2027年1月1日からは、復興特別所得税が1.1%になり、新しく防衛特別所得税1%が加わります。</p>

<h2 id="miss">よくある思い違い</h2>
<p><b>「ネットで見たレートで両替できる」</b>　できません。ネットで目にするのはTTMや市場の真ん中のレートがほとんどで、窓口ではTTSやTTB、現金ならさらに別の値段になります。</p>
<p><b>「円をドルにして、すぐ円に戻せば元どおり」</b>　なりません。行きはTTS、帰りはTTBなので、相場が動かなくてもその差の分だけ減ります。</p>
<p><b>「逆算は掛け算で同じ」</b>　1ドル＝{usd:,.2f}円なら、1円＝{1 / usd:.6f}ドルです。計算機の「元の通貨」と「換算先」を逆にすると、桁がまるで違う答えになります。入力の前に矢印の向きを確かめてください。</p>
<p><b>「土日もレートが動いている」</b>　ECBは土日やヨーロッパの休業日には公表しないので、このページは直前の営業日のままです。カードの請求に使われるレートは、カード会社ごとの決まりで決まります。</p>

<h2 id="faq" style="margin-top:22px">よくある質問</h2>
'''
    faq = [
        ('1ドルは今何円ですか？',
         f'{DT}の欧州中央銀行（ECB）参照レートでは、1ドル＝{usd:,.2f}円です。銀行で円をドルに替えるときはTTSが使われるので、これより多くの円が必要になります。'),
        ('1万円は何ドルになりますか？',
         f'{DT}のECB参照レートで計算すると、1万円は{money(10000 * rt("JPY", "USD"))}ドルです。両替の手数料が上乗せされるので、実際に受け取るドルはもう少し少なくなります。'),
        ('100万円は何ドルですか？',
         f'{DT}のECB参照レートでは、100万円は約{money(1e6 * rt("JPY", "USD"), 0)}ドルです。現金などで100万円相当額を超えて出入国するときは、税関への申告が必要です。'),
        ('このページのレートと銀行のレートはなぜ違うのですか？',
         '銀行は自分で決めたTTS（外貨を売る値段）とTTB（外貨を買い取る値段）で取引します。このページは欧州中央銀行の参照レートで、TTMに近い真ん中の数字です。差を％にして手数料欄に入れると、実際の金額に近づけられます。'),
        ('TTM、TTS、TTBとは何ですか？',
         'TTMは仲値で、銀行の基準になる真ん中の値段です。TTSは円で外貨を買うときの値段、TTBは外貨を円に戻すときの値段です。所得税で外貨を円に直すときは、原則として取引日のTTMを使います。'),
        ('レートはいつ更新されますか？',
         '欧州中央銀行が営業日の中央ヨーロッパ時間16時ごろに公表し、このページはそのあと更新されます。日本時間では深夜0時ごろ、ヨーロッパの夏時間中は23時ごろです。土日とECBの休業日は更新されません。'),
        ('海外旅行に現金はいくらまで持って行けますか？',
         '現金・小切手・有価証券などの合計が100万円相当額を超えるときは、税関に支払手段等の携帯輸出・輸入申告書を出す必要があります。外貨は円に換算して合計します。'),
        ('外貨預金の為替差益に税金はかかりますか？',
         'かかります。円で見て増えた分は所得になり、ドルからユーロに替えただけでも差益として扱われます。会社員で給与以外の所得の合計が20万円を超えると確定申告が必要です。'),
        ('FXの利益にかかる税金は何%ですか？',
         '登録業者などとのFXは申告分離課税で、所得税15%と住民税5%に、2026年分は復興特別所得税が加わり合計20.315%です。損失は3年間繰り越せます。'),
        ('海外送金で税務署に知られますか？',
         '100万円を超える海外への送金と海外からの受け取りは、銀行が国外送金等調書を税務署に提出します。3,000万円相当額を超える場合は、外為法にもとづく報告も別に必要です。'),
    ]
    faq_html = ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in faq)
    src = ('<p class="note">出典（確認日：' + CHK + '）：'
           '<a href="https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/index.en.html" rel="nofollow">欧州中央銀行 – ユーロ参照為替レート</a>、'
           '<a href="https://www.boj.or.jp/statistics/outline/exp/exrateyen.htm" rel="nofollow">日本銀行 –「外国為替市況」の解説</a>、'
           '<a href="https://www.nta.go.jp/law/tsutatsu/kihon/shotoku/11a/01.htm" rel="nofollow">国税庁 – 所得税基本通達57の3-2</a>、'
           '<a href="https://www.nta.go.jp/law/shitsugi/shotoku/02/41.htm" rel="nofollow">国税庁 – 外国通貨を他の外国通貨に交換した場合の為替差損益</a>、'
           '<a href="https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1521.htm" rel="nofollow">国税庁 No.1521 FXの課税関係</a>、'
           '<a href="https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1900.htm" rel="nofollow">国税庁 No.1900</a>、'
           '<a href="https://www.nta.go.jp/about/introduction/torikumi/report/2026/04_4.htm" rel="nofollow">国税庁レポート2026（国外送金等調書・国外財産調書）</a>、'
           '<a href="https://www.mof.go.jp/faq/international_policy/10ca.htm" rel="nofollow">財務省 – 海外送金の手続</a>、'
           '<a href="https://www.mof.go.jp/policy/international_policy/gaitame_kawase/exchanger/pamphlet.pdf" rel="nofollow">財務省 – 外貨両替を行う方々へ</a>、'
           '<a href="https://www.customs.go.jp/kaigairyoko/shiharaishudan.htm" rel="nofollow">税関 – 支払手段等の携帯輸出入の手続</a>、'
           '<a href="https://www.customs.go.jp/tetsuzuki/c-answer/imtsukan/1406_jr.htm" rel="nofollow">税関 – 価格の換算に用いる外国為替相場</a>、'
           '<a href="https://www.fsa.go.jp/ordinary/iwagai/" rel="nofollow">金融庁 – いわゆる外国為替証拠金取引について</a>。'
           f'レートを使う数字は{DT}のECB参照レートからこのページの式で計算した目安で、投資の助言ではありません。</p>')
    article = art + faq_html + src
    toc = [('fx-out', '計算機'), ('rate', 'レートの出どころ'), ('ttm', 'TTM・TTS・TTB'), ('man', '1万円でいくら'),
           ('rei', '計算例'), ('yen-yasu', '円安・円高と90日の推移'), ('zeikan', '現金100万円ルール'),
           ('houkoku', '大きな送金・両替'), ('zei', '為替差益の税金'), ('fx', 'FXの証拠金と税金'), ('miss', 'よくある思い違い'),
           ('faq', 'よくある質問')]
    title = f'為替計算機：円をドル・ユーロ・ウォンに換算（{DT}のECBレート）'
    desc = (f'{DT}の欧州中央銀行参照レートで円とドル・ユーロ・ウォンなど30通貨を換算。手数料込みの金額、'
            'TTM・TTS・TTBの違い、100万円の税関申告、為替差益やFXの税金も解説。')
    return dict(article=article, faq=faq, toc=toc, title=title, desc=desc, DT=DT, summary=summary,
                ex=dict(e1=e1, e1_get=e1_get, e2=e2, e3=e3, e4=e4, e5=e5, e6=e6, e8=e8, usd=usd))


def apply(site):
    page = os.path.join(site, P.lstrip('/'))
    fxd = os.path.join(site, 'fx')
    if not (os.path.isfile(page) and os.path.isfile(os.path.join(fxd, 'latest.json')) and os.path.isfile(os.path.join(fxd, 'hist.json'))):
        print('jp kawase: page or fx data missing, skipped')
        return None
    s = open(page, encoding='utf-8').read()
    if MARK in s or 'FXCFG' not in s:
        print('jp kawase: already done or not the generated fx page, skipped')
        return None
    L = json.load(open(os.path.join(fxd, 'latest.json'), encoding='utf-8'))
    H = json.load(open(os.path.join(fxd, 'hist.json'), encoding='utf-8'))
    need = ('JPY', 'USD', 'EUR', 'KRW', 'GBP')
    if any(c not in L['rates'] for c in need) or any(c not in H.get('rates', {}) for c in ('JPY', 'USD')) or len(H.get('dates', [])) < 2:
        print('jp kawase: fx data incomplete, skipped')
        return None
    c = make(L['rates'], L['date'], H)
    E = lambda x: html.escape(x, quote=True)
    box = f'<p class="hl-ans" style="{BOXSTYLE}">{c["summary"]}</p>'
    art = f'<article class="card help">{MARK}{TBL_CSS}{box}{c["article"]}</article>'
    s, n = re.subn(r'(?s)<article class="card help">.*?</article>', lambda m: art, s, count=1)
    if not n:
        print('jp kawase: no article found, skipped')
        return None
    s = re.sub(r'<title>.*?</title>', lambda m: f'<title>{E(c["title"])}</title>', s, count=1, flags=re.S)
    s = re.sub(r'<meta name="description" content="[^"]*">', lambda m: f'<meta name="description" content="{E(c["desc"])}">', s, count=1)
    s = re.sub(r'<meta property="og:title" content="[^"]*">', lambda m: f'<meta property="og:title" content="{E(c["title"])}">', s)
    s = re.sub(r'<meta property="og:description" content="[^"]*">', lambda m: f'<meta property="og:description" content="{E(c["desc"])}">', s)
    s = re.sub(r'<meta property="og:image:alt" content="[^"]*">', lambda m: f'<meta property="og:image:alt" content="{E(c["title"])}">', s)
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": re.sub('<[^>]+>', '', q), "acceptedAnswer": {"@type": "Answer", "text": re.sub('<[^>]+>', '', a)}}
        for q, a in c['faq']]}
    s = re.sub(r'<script type="application/ld\+json">\{"@context": "https://schema.org", "@type": "FAQPage".*?</script>',
               lambda m: '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>', s, count=1, flags=re.S)
    # fee note: drop the unverified "1〜3％程度"
    s = s.replace('<p class="fx-note">銀行やカードは参照レートに1〜3％程度上乗せすることが多いです。実際の金額を見るには手数料率を入れてください。</p>',
                  '<p class="fx-note">銀行はTTS・TTB（自社の売値・買値）で両替し、カードは独自のレートや海外事務手数料を使います。'
                  'このページの結果より何％不利かを入れると（例：1.5）、払う額と受け取る額を両方表示します。</p>', 1)
    s = s.replace('<h2>主要通貨に対するJPY（本日）</h2>', f'<h2>主要通貨と円（{c["DT"]}のECBレート）</h2>', 1)
    if '<!--hl:deep-->' not in s:
        top = ('<!--hl:deep--><div class="hl-by">' + ''.join(f'<span>{a} <b>{b}</b></span>' for a, b in
               [('作成', 'Hong Life Calculators'), ('確認日', CHK), ('出典', 'ECB・日本銀行・財務省・税関・国税庁・金融庁')]) + '</div>'
               '<details class="card hl-toc" open><summary>このページの目次</summary><ol>'
               + ''.join(f'<li><a href="#{i}">{t}</a></li>' for i, t in c['toc']) + '</ol></details>')
        s = s.replace('<section class="app">', top + '<section class="app">', 1)
        if 'id="hl-deep-css"' not in s:
            s = s.replace('</head>', TOP_CSS + '</head>', 1)
    s = s.replace('</body>', '<script src="/assets/hl-views.js?v=4" defer data-target="#hl-man" data-lang="ja"></script></body>', 1)
    open(page, 'w', encoding='utf-8').write(s)
    print('jp kawase: enriched with ECB rates of', L['date'])
    return c


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print(__doc__.split('\n\n')[1])
        sys.exit(0)
    c = apply(sys.argv[1])
    if c and os.environ.get('HL_SUM_OUT'):
        open(os.environ['HL_SUM_OUT'], 'w', encoding='utf-8').write(c['summary'] + '\n')
