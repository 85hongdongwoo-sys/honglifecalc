"""/zh/huilv-huansuan.html (2026-12-16) — Simplified Chinese, mainland China readers.

THIS PAGE IS NOT AN OVERLAY PAGE. /zh/huilv-huansuan.html does not exist in the original site: it is generated at
every deploy by build/fx/gen_fx_pages.py from the data-fx branch (ECB reference rates, fx/latest.json + fx/hist.json).
An overlay copy would either be overwritten by the generator (if it contains FXCFG) or freeze yesterday's rates
(if it does not). So this script runs AT DEPLOY, right after the "FX data + currency converter pages" step:

    python3 build/pages/zh_huilv_huansuan.py _site

It rewrites the generated page in place: title/description (date of the ECB rate instead of "今日"), byline + TOC,
fee note under the fee field, table heading, the <article class="card help"> (long article; every rate-dependent
number is computed from the same _site/fx/latest.json and fx/hist.json the page itself uses, and always labelled with
the ECB date), and the FAQPage JSON-LD. Idempotent (marker <!--hl:zhfx-->). If the page or fx data is missing
(FX step failed) it does nothing and exits 0. Run without an argument it only prints this note (no overlay is written).

Calculator: formula unchanged (/assets/fx.js): result = amount × R[to] ÷ R[from] (R = ECB rates per 1 EUR);
with fee f: "pay amount×(1+f) to get result" / "pay amount, get result×(1−f)". Number-input bug in the shared fx.js
("10,000" read as 10, full-width digits read as 0) is fixed by build/patch_fx_num.py (separate deploy step).
Text fixes here: generator's FAQ called the ECB rate "中间价" (in China that word means the CFETS central parity) and
asked "今天100CNY…" with the previous working day's ECB rate; fee note claimed "通常加收1–3%" (not verifiable).

Official sources checked 2026-12-16:
- ECB, euro foreign exchange reference rates (https://www.ecb.europa.eu/stats/eurofxref/index.en.html): published
  around 16:00 CET every working day except TARGET closing days, from a concertation around 14:10 CET; for information
  purposes only, use for transactions strongly discouraged; 30 currencies incl. CNY.
- 中国外汇交易中心 人民币汇率中间价 (https://www.chinamoney.com.cn/chinese/bkccpr/index.html): published under
  authorisation of 中国人民银行; computed from market makers' quotes before the interbank market opens.
- 中国人民银行公告〔2014〕第5号 (gov.cn English archive, content_WS5d15a76fc6d03ce67878fda3): from 2014-03-17 the
  interbank spot RMB/USD band is ±2% around the CFETS central parity.
- 银发〔2014〕188号 (https://www.chinamoney.com.cn/chinese/zgrmyh/20140702/1002496.html): banks set their own client
  buy/sell rates (现汇、现钞) for RMB against all currencies, no limit on the spread.
- 个人外汇管理办法 (中国人民银行令〔2006〕第3号, safe.gov.cn PDF 20220818/12fbe5b2…): annual total management for 个人结汇
  and 境内个人购汇 (art. 9); no 分拆 to evade limits (art. 7); 境内个人 / 境外个人 definitions (art. 37).
- 个人外汇管理办法实施细则 (国家外汇管理局 2007-01-05, safe.gov.cn neimenggu PDF b94fb1d6…): 年度总额 每人每年等值
  5万美元, SAFE may adjust (art. 2); above the total, 经常项目 needs proof of the transaction; 外币现钞 withdrawal up to
  US$10,000 equivalent a day directly at the bank, more needs prior 备案 (art. 30).
- 国家外汇管理局厦门市分局 个人外汇服务小贴士 (safe.gov.cn xiamen PDF f4794075…) and 北京外汇管理部 经常项目常见问题解答
  (safe.gov.cn beijing PDF b29df7fa…): quota runs 1 Jan–31 Dec, unused part does not carry over; 购汇 may not be used for
  境外买房、证券投资、购买人寿保险和投资性返还分红类保险; one purpose per 个人购汇申请书 (largest amount if several);
  分拆 → 关注名单, no convenience quota that year and the next two years; quota can be checked in mobile/online banking.
- 携带外币现钞出入境管理暂行办法 (汇发〔2003〕102号, gov.cn gongbao 2004 content_63085): out of China up to US$5,000
  equivalent no permit; 5,000–10,000 needs 《携带证》 from a bank; above 10,000 generally not allowed; inbound above 5,000
  must be declared to customs in writing.
Left out (not verified on an official page today): today's CFETS central parity values (not machine-readable for us,
and they change daily), the 9:15 publication time, any bank's spread or card-scheme conversion fee (1–3% claim
removed), the RMB cash carry limit (20,000元: official text not reached), DCC rules of card schemes.
"""
import html, json, os, re, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from enrich_lib import table, TBL_CSS, TOP_CSS  # noqa: E402

P = '/zh/huilv-huansuan.html'
CHK = '2026年12月16日'
MARK = '<!--hl:zhfx-->'
BOXSTYLE = 'background:#F3F8FF;border:1px solid #D6E6FD;border-radius:12px;padding:12px 14px;margin:0 0 14px;line-height:1.6'
SUM = ('2026 年境内个人购汇的便利化额度仍是每人每年等值 <b>5 万美元</b>，按自然年（1 月 1 日至 12 月 31 日）计算，'
       '用不完不能转到下一年，而且不能用于境外买房、证券投资和购买人寿保险。'
       '本页按欧洲央行每个工作日公布的参考汇率换算人民币和 30 种货币；银行实际按自己的现汇、现钞牌价成交，到手金额会有差别。')

NAMES = {'USD': '美元', 'EUR': '欧元', 'JPY': '日元', 'KRW': '韩元', 'HKD': '港币', 'GBP': '英镑', 'AUD': '澳元',
         'SGD': '新加坡元', 'THB': '泰铢', 'CAD': '加元'}
PER = {'JPY': 100, 'KRW': 1000, 'THB': 100}


def money(x, dp=2):
    return f'{x:,.{dp}f}'


def make(R, DATE, H):
    y, m, d = DATE.split('-')
    DT = f'{y}年{int(m)}月{int(d)}日'
    rt = lambda a, b: R[b] / R[a]
    usd = rt('USD', 'CNY')

    # ---- worked examples (page formula: v = a × R[to]/R[from]; fee f: pay a(1+f) → v, or pay a → v(1−f)) ----
    e1 = 30000 * usd                     # 30,000 USD tuition in CNY
    e1f = e1 * 1.005                     # if the bank's selling price is 0.5 % above the reference
    e2 = 10000 * rt('CNY', 'JPY')        # 10,000 CNY → JPY
    e2f = e2 * (1 - 0.01)                # with 1 % fee
    e3 = 200 * rt('EUR', 'CNY')          # €200 online purchase
    e3f = e3 * 1.015                     # 1.5 % fee on top
    e4 = 5000 * rt('HKD', 'CNY')         # HK$5,000
    e5 = 1000000 * rt('KRW', 'CNY')      # ₩1,000,000
    e6 = 2000 * usd                      # US$2,000 received
    e7 = 30000 * rt('JPY', 'CNY')        # ¥30,000 leftover yen notes
    q5 = 50000 * usd

    # ---- tables ----
    cur = ['USD', 'EUR', 'JPY', 'KRW', 'HKD', 'GBP', 'AUD', 'SGD', 'THB', 'CAD']
    cur = [c for c in cur if c in R]
    t_wan = table(['货币', '1 万元人民币约可换', '折合人民币'],
                  [[f'{NAMES[c]}（{c}）', f'{money(10000 * rt("CNY", c))} {c}',
                    f'{PER.get(c, 1)} {c} = {money(PER.get(c, 1) * rt(c, "CNY"), 4)} 元'] for c in cur])
    t_usd = table(['美元金额', f'按{DT}参考汇率折合人民币', '若银行卖出价高 0.5%', '若银行卖出价高 1%'],
                  [[f'{a:,} 美元', f'{money(a * usd)} 元', f'{money(a * usd * 1.005)} 元', f'{money(a * usd * 1.01)} 元']
                   for a in (1000, 5000, 10000, 20000, 30000, 50000)])
    rows90 = []
    for c in ['USD', 'EUR', 'JPY', 'HKD', 'GBP', 'KRW']:
        if c not in H['rates'] or 'CNY' not in H['rates']:
            continue
        k = PER.get(c, 1)
        s = [H['rates']['CNY'][i] / H['rates'][c][i] * k for i in range(len(H['dates']))
             if H['rates']['CNY'][i] and H['rates'][c][i]]
        if len(s) < 2:
            continue
        ch = (s[-1] / s[0] - 1) * 100
        word = '人民币相对走强' if ch < -0.05 else ('人民币相对走弱' if ch > 0.05 else '基本持平')
        rows90.append([f'{k} {c}（{NAMES[c]}）', f'{s[0]:.4f}', f'{s[-1]:.4f}', f'{max(s):.4f}', f'{min(s):.4f}',
                       f'{ch:+.2f}%（{word}）'])
    t90 = table(['折合人民币（元）', f'{H["dates"][0]}', f'{H["dates"][-1]}', '期间最高', '期间最低', '变化'], rows90)
    us90 = [H['rates']['CNY'][i] / H['rates']['USD'][i] for i in range(len(H['dates']))]
    span = (max(us90) - min(us90)) * 30000

    ex = lambda a, b: f'1 {a} = {rt(a, b):.4f} {b}'

    art = f'''<h2 id="kanfa">这个换算器用的是哪个汇率</h2>
<p>页面上的数字来自<b>欧洲央行（ECB）的欧元参考汇率</b>。欧洲央行在每个工作日欧洲中部时间 16 点左右公布一次，大约对应北京时间晚上 11 点（夏令时期间是晚上 10 点），本页随后更新。现在显示的是 <b>{DT}</b> 的数据，不是实时行情。</p>
<p>欧洲央行只公布欧元对 30 种货币的价格。人民币兑美元是这样算出来的：{ex('EUR', 'CNY')}，{ex('EUR', 'USD')}，两者相除得到 {ex('USD', 'CNY')}。所有货币之间的换算都按这个办法：<b>结果 = 金额 × 目标货币汇率 ÷ 原货币汇率</b>。</p>
<p>欧洲央行自己说明，这些汇率只供参考，不建议直接用来成交。所以它适合用来估算、对账、看趋势；真正换钱时，以你的银行当时给出的价格为准。</p>

<h2 id="sanzhongjia">参考汇率、中间价、银行牌价有什么不同</h2>
<p>在国内查汇率，经常会同时看到三种价格，它们不是一回事。</p>
<p><b>人民币汇率中间价</b>：由中国外汇交易中心根据中国人民银行授权，每个工作日在银行间市场开盘前公布，美元、欧元、日元、港币等都有。它是银行间市场的“基准价”：按中国人民银行 2014 年第 5 号公告，银行间即期市场人民币兑美元的成交价可以在中间价上下 2% 的范围内浮动。新闻里说“人民币中间价调升多少个基点”，说的就是它。</p>
<p><b>银行牌价</b>：你在银行柜台、手机银行看到的“现汇买入价、现钞买入价、现汇卖出价、现钞卖出价”。按《中国人民银行关于银行间外汇市场交易汇价和银行挂牌汇价管理有关事项的通知》（银发〔2014〕188号），银行可以根据市场供求自主定价，买卖价差没有统一上限。所以同一时刻，不同银行的牌价会不一样。</p>
<p><b>欧洲央行参考汇率</b>：就是本页用的数据，每天只有一个数，没有买入、卖出之分。它和中间价都在“中间位置”，数值很接近，但不会完全一样，因为两边取价的时间和方法不同。</p>
<p>四个牌价怎么看？记住一句话：<b>银行买入，你卖出；银行卖出，你买入</b>。</p>
<ul><li>你拿人民币换美元（购汇），看<b>卖出价</b>，这是四个价里最贵的。</li>
<li>你把美元换回人民币（结汇），看<b>买入价</b>。</li>
<li>“现汇”是账户里的外币，比如境外汇进来的钱；“现钞”是纸币。现钞要运输、保管，所以银行收现钞的买入价一般比现汇买入价低。</li></ul>
<p>换句话说，本页的结果大约落在银行买入价和卖出价之间。你购汇时实际花的人民币会比本页多一点，结汇时拿到的人民币会少一点。</p>

<h2 id="biao">1 万元人民币能换多少外币</h2>
<p>下表按 {DT} 欧洲央行参考汇率计算。日元、泰铢按 100 单位，韩元按 1000 单位折合人民币，这是国内银行牌价常用的写法。</p>
<div id="hl-wan">{t_wan}</div>
<p class="note">表中数字 = 金额 × 目标货币汇率 ÷ 原货币汇率，和上面的换算器一样；没有扣任何手续费。</p>

<h2 id="lizi">按常见用途算一算</h2>
<h3>例 1：交 30,000 美元学费，要准备多少人民币</h3>
<p>在换算器里选 USD → CNY，输入 30000。按 {DT} 参考汇率（{ex('USD', 'CNY')}），结果是 <b>{money(e1)} 元</b>。</p>
<p>银行收你的是现汇卖出价，比参考汇率高。假如高 0.5%，实际要 {money(e1f)} 元，多出 {money(e1f - e1)} 元。差多少要看银行当天的牌价，可以在手机银行里先查好再换。学费最好直接从银行汇给学校，汇款手续费和电报费另算。</p>
<p>另外要留意额度：30,000 美元在每年 5 万美元的便利化额度以内，可以直接在手机银行办理；剩下的 20,000 美元额度当年还能用。</p>
<h3>例 2：去日本旅游，换 10,000 元人民币的日元</h3>
<p>选 CNY → JPY，输入 10000，按参考汇率可换 <b>{money(e2, 0)} 日元</b>。如果在手续费栏填 1，结果会显示“付 10,000 元只能拿到约 {money(e2f, 0)} 日元”，少了 {money(e2 - e2f, 0)} 日元。</p>
<p>手续费 1% 只是为了演示，不是哪家银行的实际费率。换现钞前，把银行给你的现钞卖出价和本页结果比一比，就知道实际差了百分之几，再把这个数填回手续费栏。</p>
<h3>例 3：海外网站买东西，标价 200 欧元</h3>
<p>选 EUR → CNY，输入 200，按参考汇率是 <b>{money(e3)} 元</b>。用外币卡或双币卡刷卡，发卡行会按自己的汇率入账，有些还加收货币转换费。假如合计多 1.5%，账单上大约是 {money(e3f)} 元（{money(e3)} × 1.015）。</p>
<p>结账页面如果问你“用人民币支付还是用欧元支付”，一般选当地货币（欧元）更稳妥。选人民币时，汇率由境外商户或收单机构定，你在付款前很难比较。</p>
<h3>例 4：在香港买东西花了 5,000 港币</h3>
<p>选 HKD → CNY，输入 5000，按参考汇率约 <b>{money(e4)} 元</b>。{ex('HKD', 'CNY')}，所以港币价格乘以这个数就是人民币价格。</p>
<h3>例 5：去韩国，100 万韩元是多少人民币</h3>
<p>选 KRW → CNY，输入 1000000，结果约 <b>{money(e5)} 元</b>。韩元单位小，银行牌价常写“1000 韩元 = 多少元”：按 {DT} 参考汇率是 {money(1000 * rt('KRW', 'CNY'), 4)} 元。</p>
<h3>例 6：收到境外汇来的 2,000 美元</h3>
<p>选 USD → CNY，输入 2000，按参考汇率是 <b>{money(e6)} 元</b>。结汇时银行用现汇买入价，比参考汇率低，到手会少一些。结汇也占用每年 5 万美元的便利化额度；超过额度的经常项目结汇，比如在境外取得的工资，可以凭身份证件和相关证明材料到银行办理。</p>
<h3>例 7：旅行回来剩下 30,000 日元现钞</h3>
<p>选 JPY → CNY，输入 30000，按参考汇率约 <b>{money(e7)} 元</b>。拿纸币回银行换人民币，用的是现钞买入价，它通常是四个牌价里最低的，所以到手会比这个数少。如果明年还会去日本，留着下次用往往更划算；硬币银行一般不收，最好在当地花掉。</p>

<h2 id="edu">每年 5 万美元购汇额度怎么用</h2>
<p>《个人外汇管理办法》规定，个人结汇和境内个人购汇实行<b>年度总额管理</b>；国家外汇管理局的实施细则把年度总额定为<b>每人每年等值 5 万美元</b>，并说明可以根据国际收支状况调整。2026 年没有查到调整。几个容易弄错的地方：</p>
<p><b>按自然年算。</b>额度从每年 1 月 1 日到 12 月 31 日，当年没用完的部分不能转到下一年。12 月用了一半，1 月 1 日又是完整的 5 万美元。</p>
<p><b>“等值”指折成美元。</b>换欧元、日元也占这个额度，按换汇时的价格折成美元计算。按 {DT} 参考汇率，5 万美元约合 <b>{money(q5, 0)} 元</b>人民币，但银行按卖出价算，实际需要的人民币会多一些：</p>
<div id="hl-usd">{t_usd}</div>
<p class="note">“高 0.5%”“高 1%”是演示用的假设，不是银行公布的价差。</p>
<p><b>要填《个人购汇申请书》。</b>购汇时要本人如实填写用途，只能选一种；一笔钱有几个用途的，按金额最大的那项填。网银、手机银行也是同样的申报。</p>
<p><b>有些用途不能用这个额度。</b>外汇局明确说，个人购汇不得用于境外买房、证券投资、购买人寿保险和投资性返还分红类保险等尚未开放的资本项目。</p>
<p><b>不要拆分。</b>让亲戚朋友每人换一点，再集中汇给同一个境外账户，属于“分拆”。被列入关注名单的人，当年和之后连续两年都不能享受便利化额度，要凭真实交易材料逐笔办理。</p>
<p>额度用了多少，可以在银行的手机银行或网银里查，也可以带身份证到柜台问。</p>

<h2 id="xianchao">带外币现金出境，有限额吗</h2>
<p>有。按《携带外币现钞出入境管理暂行办法》，出境时：</p>
<ul><li>等值 5,000 美元以下：不用开证明；</li>
<li>等值 5,000 到 10,000 美元：要到银行开《携带外汇出境许可证》（携带证），出境时交海关查验；</li>
<li>超过等值 10,000 美元：原则上不允许，只有特殊情况经外汇局批准才行。</li></ul>
<p>入境时带外币现钞超过等值 5,000 美元，要向海关书面申报。在银行提取外币现钞，每天累计等值 1 万美元以内直接办理，超过要事先到外汇局备案。</p>
<p>算一下：按 {DT} 参考汇率，5,000 美元约合 {money(5000 * usd, 0)} 元，10,000 美元约合 {money(10000 * usd, 0)} 元。换成日元、欧元现钞带出去，也要按美元等值来算。</p>

<h2 id="zoushi">最近 90 天人民币是涨是跌</h2>
<p>下表用欧洲央行最近 {len(H['dates'])} 个工作日的数据算出（{H['dates'][0]} 到 {H['dates'][-1]}）。数字是“多少元人民币换 1 单位外币”，所以数字变大表示人民币相对这种货币走弱，变小表示走强。</p>
{t90}
<p>拿美元来说，这段时间最高和最低差了 {(max(us90) - min(us90)):.4f} 元。换 30,000 美元，最好和最差的时点相差约 {money(span, 0)} 元。短期涨跌没人能准确预测，等“最好的一天”常常等不到。付款日期定了，在之前的几周里分几次换，可以把买在高点的风险摊开；但分几次要都在自己名下、用于真实用途，不能变成上面说的“分拆”。</p>
<p>上面的换算器里也有 90 天走势图，换一对货币就能看到对应的曲线。</p>

<h2 id="cuowu">常见的几个误会</h2>
<p><b>“网上查到的汇率就是银行给我的汇率。”</b>不是。网上大多显示中间价或参考汇率，银行成交价要加上买卖价差。</p>
<p><b>“现钞和现汇价格一样。”</b>不一样。把外币纸币卖给银行时，现钞买入价通常比现汇买入价低。</p>
<p><b>“反着算一下就行。”</b>1 美元 = {usd:.4f} 元，反过来 1 元 = {1 / usd:.4f} 美元。方向搞反，差的就是好几倍，填换算器时先看清“从”和“换成”。</p>
<p><b>“在哪儿换都一样。”</b>牌价由各家银行自己定，机场、酒店的兑换点也有自己的价格。同一天换同样多的钱，渠道不同，到手金额也会不同。出发前在两三家银行的手机银行里比一比卖出价，花不了几分钟。</p>
<p><b>“周末汇率也会更新。”</b>欧洲央行周末和节假日不公布，本页一直显示最近一个工作日的数据。国内银行牌价在交易时间内会随时变动。</p>

<h2 id="faq" style="margin-top:22px">常见问题</h2>
'''
    faq = [
        (f'100 美元等于多少人民币？',
         f'按{DT}欧洲央行参考汇率，100 美元约等于 {money(100 * usd)} 元人民币（1 美元 = {usd:.4f} 元）。到银行结汇按现汇或现钞买入价，到手会少一些。'),
        (f'1 万元人民币能换多少美元？',
         f'按{DT}欧洲央行参考汇率，10,000 元约换 {money(10000 * rt("CNY", "USD"))} 美元。去银行购汇按卖出价算，实际能换到的会少一点。'),
        ('人民币汇率中间价和本页的汇率一样吗？',
         '不完全一样。中间价由中国外汇交易中心按中国人民银行授权，每个工作日在银行间市场开盘前公布；本页用的是欧洲央行的欧元参考汇率，再交叉算出人民币对其他货币的价格。两者都处在“中间位置”，数值接近，但取价时间和方法不同。'),
        ('为什么银行的汇率和这里不一样？',
         '银行按自己的牌价成交，分现汇、现钞，买入、卖出四个价，可以自主定价（银发〔2014〕188号）。你买外币用卖出价，卖外币用买入价，都比参考汇率对你稍差。把差额换算成百分比填进手续费栏，就能估算实际金额。'),
        ('每年 5 万美元的额度是怎么算的？',
         '境内个人购汇和结汇各有每人每年等值 5 万美元的便利化额度，按自然年计算（1 月 1 日至 12 月 31 日），当年用不完不能结转。换欧元、日元等也按美元等值占用额度。'),
        ('超过 5 万美元还能换吗？',
         '经常项目下的真实需求可以，比如学费、境外就医，需要凭本人身份证件和有交易额的证明材料到银行办理。境外买房、证券投资、购买人寿保险等尚未开放的资本项目，不能用个人购汇额度办理。'),
        ('让家人帮忙换汇可以吗？',
         '每个人用自己的额度、为自己真实的用途换汇是可以的。如果多人分别购汇后集中汇给同一个境外账户，用来规避额度，就属于分拆，会被列入关注名单，当年和之后连续两年不能享受便利化额度。'),
        ('出国最多能带多少外币现金？',
         '出境时等值 5,000 美元以下不用证明；5,000 到 10,000 美元要到银行开《携带外汇出境许可证》；超过 10,000 美元原则上不允许。入境带外币现钞超过等值 5,000 美元，要向海关书面申报。'),
        ('汇率什么时候更新？',
         '欧洲央行在每个工作日欧洲中部时间 16 点左右公布参考汇率，大约是北京时间晚上 11 点（夏令时期间晚上 10 点），本页随后更新。周末和欧洲节假日不公布，显示的是最近一个工作日的数据。'),
        ('手续费栏怎么填？',
         '填你实际被多收的百分比。比如银行卖出价比本页结果高 0.8%，就填 0.8。换算器会同时显示两种情况：想拿到结果金额要付多少，以及付原金额能拿到多少。刷卡的货币转换费按发卡行公布的费率填。'),
    ]
    faq_html = ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in faq)
    src = ('<p class="note">资料来源（核对日期：' + CHK + '）：'
           '<a href="https://www.ecb.europa.eu/stats/eurofxref/index.en.html" rel="nofollow">欧洲央行 – 欧元参考汇率</a>；'
           '<a href="https://www.chinamoney.com.cn/chinese/bkccpr/index.html" rel="nofollow">中国外汇交易中心 – 人民币汇率中间价</a>；'
           '<a href="https://english.www.gov.cn/archive/ministrydocument/201403/07/content_WS5d15a76fc6d03ce67878fda3.html" rel="nofollow">中国人民银行公告〔2014〕第5号</a>；'
           '<a href="https://www.chinamoney.com.cn/chinese/zgrmyh/20140702/1002496.html" rel="nofollow">银发〔2014〕188号</a>；'
           '<a href="https://www.safe.gov.cn/safe/file/file/20220818/12fbe5b201ce4c379cb0d5f7a05ab6ad.pdf" rel="nofollow">个人外汇管理办法</a>；'
           '<a href="https://www.safe.gov.cn/neimenggu/file/file/20170728/b94fb1d6db30472584863040ecb838f3.pdf" rel="nofollow">个人外汇管理办法实施细则</a>；'
           '<a href="https://www.safe.gov.cn/xiamen/file/file/20211022/f4794075e84e40dd9394be523a52731b.pdf" rel="nofollow">国家外汇管理局厦门市分局 – 个人外汇服务小贴士</a>；'
           '<a href="https://www.safe.gov.cn/beijing/file/file/20191127/b29df7fa63504266b9ccb23429185d40.pdf" rel="nofollow">国家外汇管理局北京外汇管理部 – 经常项目常见问题解答</a>；'
           '<a href="https://www.gov.cn/gongbao/content/2004/content_63085.htm" rel="nofollow">携带外币现钞出入境管理暂行办法</a>。'
           f'汇率数字按{DT}欧洲央行参考汇率用本页公式计算，仅供参考，不构成投资建议。</p>')
    article = art + faq_html + src
    toc = [('fx-out', '换算器'), ('kanfa', '用的是哪个汇率'), ('sanzhongjia', '参考汇率、中间价、银行牌价'),
           ('biao', '1 万元能换多少'), ('lizi', '计算示例'), ('edu', '每年 5 万美元额度'), ('xianchao', '带外币现金出境'),
           ('zoushi', '最近 90 天走势'), ('cuowu', '常见误会'), ('faq', '常见问题')]
    title = f'汇率换算器：人民币兑美元、欧元、日元（{DT}参考汇率）'
    desc = (f'按欧洲央行{DT}参考汇率换算人民币与美元、欧元、日元、港币等30种货币，可加手续费。'
            '附中间价和银行牌价的区别、每年5万美元购汇额度和携带外币现钞限额。')
    return dict(article=article, faq=faq, toc=toc, title=title, desc=desc, DT=DT,
                ex=dict(e1=e1, e2=e2, e2f=e2f, e3=e3, e4=e4, e5=e5, e6=e6, q5=q5))


def apply(site):
    page = os.path.join(site, P.lstrip('/'))
    fxd = os.path.join(site, 'fx')
    if not (os.path.isfile(page) and os.path.isfile(os.path.join(fxd, 'latest.json')) and os.path.isfile(os.path.join(fxd, 'hist.json'))):
        print('zh huilv: page or fx data missing, skipped')
        return None
    s = open(page, encoding='utf-8').read()
    if MARK in s or 'FXCFG' not in s:
        print('zh huilv: already done or not the generated fx page, skipped')
        return None
    L = json.load(open(os.path.join(fxd, 'latest.json'), encoding='utf-8'))
    H = json.load(open(os.path.join(fxd, 'hist.json'), encoding='utf-8'))
    c = make(L['rates'], L['date'], H)
    E = lambda x: html.escape(x, quote=True)
    sm = {}
    try:
        sm = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'summaries.json'), encoding='utf-8'))
    except Exception:
        pass
    box = f'<p class="hl-ans" style="{BOXSTYLE}">{sm.get(P, SUM)}</p>'
    art = f'<article class="card help">{MARK}{TBL_CSS}{box}{c["article"]}</article>'
    s, n = re.subn(r'(?s)<article class="card help">.*?</article>', lambda m: art, s, count=1)
    if not n:
        print('zh huilv: no article found, skipped')
        return None
    s = re.sub(r'<title>.*?</title>', lambda m: f'<title>{E(c["title"])}</title>', s, count=1, flags=re.S)
    s = re.sub(r'<meta name="description" content="[^"]*">', lambda m: f'<meta name="description" content="{E(c["desc"])}">', s, count=1)
    s = re.sub(r'<meta property="og:title" content="[^"]*">', lambda m: f'<meta property="og:title" content="{E(c["title"])}">', s)
    s = re.sub(r'<meta property="og:description" content="[^"]*">', lambda m: f'<meta property="og:description" content="{E(c["desc"])}">', s)
    s = re.sub(r'<meta property="og:image:alt" content="[^"]*">', lambda m: f'<meta property="og:image:alt" content="{E(c["title"])}">', s)
    # FAQPage JSON-LD from our FAQ (the generator's three questions are replaced)
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": re.sub('<[^>]+>', '', q), "acceptedAnswer": {"@type": "Answer", "text": re.sub('<[^>]+>', '', a)}}
        for q, a in c['faq']]}
    s = re.sub(r'<script type="application/ld\+json">\{"@context": "https://schema.org", "@type": "FAQPage".*?</script>',
               lambda m: '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>', s, count=1, flags=re.S)
    # fee note: drop the unverified "通常加收1–3%"
    s = s.replace('<p class="fx-note">银行和银行卡通常在参考汇率上加收1–3%。填入你的费率，看看实际要付多少。</p>',
                  '<p class="fx-note">银行按自己的买入价、卖出价成交，刷卡还可能有货币转换费。把比本页多出的百分比填进来（例如 0.8），看看实际要付多少、能拿到多少。</p>', 1)
    s = s.replace('<h2>今日CNY对主要货币</h2>', f'<h2>人民币对主要货币（{c["DT"]}）</h2>', 1)
    # byline + TOC (same markup as enrich_lib.add_top / patch_deep)
    if '<!--hl:deep-->' not in s:
        top = ('<!--hl:deep--><div class="hl-by">' + ''.join(f'<span>{a} <b>{b}</b></span>' for a, b in
               [('作者', 'Hong Life 计算器'), ('核对', CHK), ('来源', '欧洲央行、中国外汇交易中心、国家外汇管理局')]) + '</div>'
               '<details class="card hl-toc" open><summary>本页目录</summary><ol>'
               + ''.join(f'<li><a href="#{i}">{t}</a></li>' for i, t in c['toc']) + '</ol></details>')
        s = s.replace('<section class="app">', top + '<section class="app">', 1)
        if 'id="hl-deep-css"' not in s:
            s = s.replace('</head>', TOP_CSS + '</head>', 1)
    s = s.replace('</body>', '<script src="/assets/hl-views.js?v=4" defer data-target="#hl-wan" data-lang="zh"></script></body>', 1)
    open(page, 'w', encoding='utf-8').write(s)
    print('zh huilv: enriched with ECB rates of', L['date'])
    return c


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print(__doc__.split('\n\n')[1])
        sys.exit(0)
    apply(sys.argv[1])
