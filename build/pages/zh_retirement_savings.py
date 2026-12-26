"""/zh/retirement-savings-calculator.html (2026-12-14) — Simplified Chinese, mainland China.

Calculator changes (input ids E, w, S, m, r kept):
- "never" text was a loan message ("按此还款额永远还不清") → now "100 年内达不到目标".
- Withdrawal rate 0 gave an infinite target → now asks for a rate above 0.
- Defaults 280,000/yr gap was unrealistic for most households → 60,000/yr, assets 200,000, 3,000/month, 4%.
- New optional inputs: p (expected inflation %, default 0 → original behaviour; monthly rate = (r − p)/1200,
  all amounts in today's money) and a (current age, shows age when the target is reached).
- New result rows: months, age reached, own money paid in, investment gain, monthly draw.
Formula unchanged otherwise: target = E ÷ (w/100); monthly loop b = b·(1+i) + m until b ≥ target (max 1,200 months).
Code not shared: calc lives inline in this page only.

Checked 2026-12-14 (official sources only):
- gov.cn 2024-09-13 content_6974294: 全国人大常委会关于实施渐进式延迟法定退休年龄的决定 + 国务院办法. From 2025-01-01;
  men 60→63, women 55→58 (each 4 months +1 month), women 50→55 (each 2 months +1 month), over 15 years;
  minimum contribution years from 2030-01-01 rise from 15 by 6 months a year to 20; flexible early retirement up to 3 years
  but not before original age; delay by agreement up to 3 years; pension rate linked to contribution years, personal-account
  pension linked to retirement age and balance.
- gov.cn 国办发〔2022〕7号 (content_5686402): 个人养老金 annual cap 12,000元, paid fully by the participant, closed account,
  no early withdrawal unless otherwise provided; paid monthly/in instalments/lump sum; cap adjusted from time to time
  (no adjustment found as of check date).
- jiangsu.chinatax.gov.cn 财政部 税务总局公告2024年第21号: nationwide from 2024-01-01; deduction up to 12,000元/年 against
  综合所得 or 经营所得; investment gains in the account not taxed for now; withdrawals taxed separately at 3%, not added
  to 综合所得.
- gov.cn 2024-12-13 content_6992312: 关于全面实施个人养老金制度的通知 — nationwide from 2024-12-15 for anyone in
  urban employee or urban-rural resident basic pension; products 储蓄存款、理财、商业养老保险、公募基金 + 国债、特定养老储蓄、指数基金.
- gov.cn gongbao 2025 content_7041209: 人社部发〔2025〕39号 关于领取个人养老金有关问题的通知, from 2025-09-01; six withdrawal
  conditions incl. medical self-pay over 12 months above the province's last-year per-capita disposable income, 12 months of
  unemployment benefit within 2 years, receiving 低保.
- gov.cn gongbao 2006 content_169950: 国发〔2005〕38号 — 基础养老金月标准 = average of local last-year 在岗职工月平均工资 and own
  指数化月平均缴费工资, 1% per full contribution year; 个人账户 = 8% of own contribution wage; 个人账户养老金 = balance ÷ 计发月数.
- rsj.sh.gov.cn (上海市人社局 热点回应 2021-10-15): 60周岁计发月数 139; pension is paid for life even after 139 months.
- stats.gov.cn 2025 统计公报 (2026-02-28): CPI 2025 flat vs 2024 (0.0%); 城镇居民人均消费支出 35,869元; 全国居民人均可支配收入
  43,377元; 参加城镇职工基本养老保险 54,680万人, 城乡居民 52,919万人; 60+ 23.0%, 65+ 15.9%.
- qingdao.chinatax.gov.cn 个人所得税税率表（综合所得适用）: 3% ≤36,000; 10% to 144,000; 20% to 300,000; 25% to 420,000;
  30% to 660,000; 35% to 960,000; 45% above. chinatax.gov.cn 个人所得税法 第六条: 减除费用六万元/年.
Left out (not verified officially today): 计发月数 for ages other than 60 (table on official pages is an image),
deposit rates (PBC benchmark rates are not what banks pay), any return/inflation forecast, 2026 pension increase %.
"""
import sys
sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/zh/retirement-savings-calculator.html'
CHK = '2026年12月14日'


def sim(E, w, S, m, r, p=0.0, a=None):
    tgt = E / (w / 100)
    i = (r - p) / 1200
    b, k = S, 0
    while b < tgt and k < 1200:
        b = b * (1 + i) + m
        k += 1
    paid = S + m * k
    return dict(tgt=tgt, k=k, y=k / 12, b=b, paid=paid, gain=b - paid, age=(a + k / 12) if a is not None else None,
                never=k >= 1200)


def y(n):  # 元 amount
    return f'{n:,.0f} 元'


def yrs(d):
    return '100 年内达不到' if d['never'] else f"{d['y']:.1f} 年"


# ---------- worked examples ----------
X1 = sim(60000, 4, 200000, 3000, 4, 0, 35)
X2 = sim(36000, 4, 0, 1500, 4, 0, 25)
X3 = sim(120000, 4, 500000, 8000, 5, 0, 40)
X4 = sim(60000, 4, 200000, 3000, 4, 2, 35)
X5 = sim(60000, 3.5, 200000, 3000, 4, 0, 35)
X6 = sim(60000, 4, 200000, 4000, 4, 0, 35)
X7 = sim(48000, 4, 300000, 4000, 4, 0, 40)
X8 = sim(48000, 4, 300000, 5500, 4, 0, 40)

# target table
GAPS = [24000, 36000, 60000, 90000, 120000]
T_TGT = table(['养老金以外每年还缺', '按 5% 提取', '按 4% 提取', '按 3.5% 提取', '按 3% 提取'],
              [[y(g)] + [y(g / (w / 100)) for w in (5, 4, 3.5, 3)] for g in GAPS])

# years table: default case, vary monthly amount and return
MS = [1000, 2000, 3000, 5000, 8000]
T_YRS = table(['每月投入', '收益率 2%', '收益率 3%', '收益率 4%', '收益率 5%'],
              [[y(mm)] + [yrs(sim(60000, 4, 200000, mm, rr)) for rr in (2, 3, 4, 5)] for mm in MS])

# inflation table
T_INF = table(['通胀率（填入计算器）', '实际收益率', '达成所需年数', '达成时年龄（现在 35 岁）'],
              [[f'{pp}%', f'{4 - pp}%', yrs(sim(60000, 4, 200000, 3000, 4, pp, 35)),
                ('—' if sim(60000, 4, 200000, 3000, 4, pp, 35)['never'] else f"{sim(60000, 4, 200000, 3000, 4, pp, 35)['age']:.1f} 岁")]
               for pp in (0, 1, 2, 3)])

# personal pension tax table
RATES = [3, 10, 20, 25, 30, 35, 45]
T_TAX = table(['综合所得最高适用税率', '每年少交的税（存满 12,000 元）', '领取时交的税（3%）', '每存 12,000 元净省'],
              [[f'{t}%', y(12000 * t / 100), y(360), y(12000 * t / 100 - 360)] for t in RATES])

# basic pension illustration (formula of 国发〔2005〕38号, made-up wage numbers)
AVG, IDX, YRS = 10000, 1.0, 30
BASE = (AVG + AVG * IDX) / 2 * YRS / 100
ACC = 200000
ACCM = ACC / 139

BOX = ('<p class="hl-ans" style="background:#F3F8FF;border:1px solid #D6E6FD;border-radius:12px;padding:12px 14px;margin:0 0 14px;line-height:1.6">'
       '按 4% 提取法，退休后每年在基本养老金之外还要多花 6 万元，就需要准备约 <b>150 万元</b>（6 万 ÷ 4%）。'
       f'现有 20 万元、每月存 3,000 元、年化 4% 的话，大约 {X1["y"]:.1f} 年能攒够。'
       '2026 年个人养老金每年最多存 12,000 元，可在个税前扣除，领取时按 3% 交税。</p>')

ART = BOX + f'''<h2 id="duoshao">退休要准备多少钱？先算“缺口”</h2>
<p>很多人一上来就问“退休要攒几百万”。其实先要分清两笔钱：一笔是社保发的<b>基本养老金</b>，按月领、领一辈子；另一笔是你自己攒的钱，用来补上养老金不够花的部分。这个计算器只算第二笔。</p>
<p>举个例子。你估计退休后两口子每月要花 9,000 元，预计两人的基本养老金合计 4,000 元，那每月还缺 5,000 元，一年就是 <b>60,000 元</b>。把 60,000 填进第一格就行。</p>
<p>参考一下：国家统计局公布的 2025 年城镇居民人均消费支出是 35,869 元。这是平均数，大城市会高很多，看病、旅游、帮子女的钱也不一定算在里面，所以最好按自己家的账来估。</p>

<h2 id="4fa">4% 提取法是什么意思</h2>
<p>“提取比例”就是退休后每年从攒下的钱里拿出多少。4% 的意思是：第一年取出总额的 4%，以后每年按物价涨幅多取一点。按美国的历史数据，这样取大约能撑 30 年。</p>
<p>反过来算就是：<b>需要的资产 = 每年缺口 ÷ 提取比例</b>。每年缺 6 万元，6 万 ÷ 0.04 = 150 万元。提取比例越低，要准备的钱越多，但越不容易花光。</p>
<p>4% 不是国家规定，也不是保证。中国的退休年龄比美国早，很多人领钱的时间会超过 30 年；国内长期利率也在下降。我的看法是：如果你打算 60 岁前后就停止工作，按 3% 到 3.5% 来算更稳妥。</p>
<div id="ex-table">{T_TGT}</div>
<p class="note">表中数字 = 每年缺口 ÷ 提取比例，和计算器的算法一样。</p>

<h2 id="jinian">按现在的速度，多少年能攒够</h2>
<p>计算器把“现有资产”当作起点，每个月先按“预期年化收益率 ÷ 12”加上利息，再加上你这个月投入的钱，一直算到余额达到目标为止。最多算 100 年。</p>
<p>下面这张表固定其他条件（每年缺口 6 万、提取 4%、目标 150 万、现有 20 万），只改每月投入和收益率：</p>
{T_YRS}
<p>两个规律很明显。第一，每月多存 1,000 元，时间往往能缩短好几年。第二，收益率差 1 个百分点，在 20 年以上的时间里影响也很大。不过收益率是你自己定的假设，银行存款、国债、基金的收益差别很大，而且都不保证。宁可填低一点。</p>

<h2 id="lizi">计算示例</h2>
<h3>例 1：35 岁，每月存 3,000 元</h3>
<p>每年缺口 60,000 元，提取 4%，目标 {y(X1['tgt'])}。现有 200,000 元，每月投入 3,000 元，年化 4%。</p>
<p>大约 <b>{X1['y']:.1f} 年</b>（{X1['k']} 个月）达到，那时 {X1['age']:.1f} 岁。这期间自己一共投入 {y(X1['paid'])}，投资收益约 {y(X1['gain'])}。</p>
<h3>例 2：25 岁刚工作，从零开始</h3>
<p>目标低一些：每年只缺 36,000 元（每月 3,000 元），目标 {y(X2['tgt'])}。没有存款，每月存 1,500 元，年化 4%。</p>
<p>需要 <b>{X2['y']:.1f} 年</b>，{X2['age']:.1f} 岁达成。自己投入 {y(X2['paid'])}，其余 {y(X2['gain'])} 来自复利。起步早的好处就在这里：每月钱不多，但时间长。</p>
<h3>例 3：40 岁，夫妻一起算</h3>
<p>大城市的家庭，每年缺口 120,000 元，目标 {y(X3['tgt'])}。现有 500,000 元，每月投入 8,000 元，年化 5%。</p>
<p>需要 <b>{X3['y']:.1f} 年</b>，{X3['age']:.1f} 岁达成。如果男方按新规 63 岁退休，时间是够的；如果想 55 岁就不上班，就要提高每月投入，或者降低退休后的开支。</p>
<h3>例 4：把物价上涨算进去</h3>
<p>还是例 1 的数字，但在“预期通胀率”里填 2%。计算器会用 4% − 2% = 2% 的“实际收益率”来算，所有金额都按今天的购买力。</p>
<p>结果变成 <b>{yrs(X4)}</b>，{X4['age']:.1f} 岁才达到。比不算通胀晚了 {X4['y'] - X1['y']:.1f} 年。2025 年全国居民消费价格和上年持平，但几十年里物价一直不涨的可能性不大，所以长期规划最好填一个你认为合理的通胀率。</p>
{T_INF}
<h3>例 5：提取比例改成 3.5%，或每月多存 1,000 元</h3>
<p>例 1 的提取比例改成 3.5%，目标升到 {y(X5['tgt'])}，需要 {yrs(X5)}，{X5['age']:.1f} 岁达成。</p>
<p>如果提取比例不变、每月投入从 3,000 元加到 4,000 元，则只需 {yrs(X6)}，{X6['age']:.1f} 岁就够了。也就是说，多存一点几乎能抵消掉更保守的提取比例。</p>

<h3>例 6：40 岁女职工，原来 50 岁能退</h3>
<p>她原来以为 50 岁就能领养老金，现在按新规要晚 5 年：1984 年 11 月及以后出生、原 50 岁退休的女职工，法定退休年龄统一为 55 周岁。假设她想 50 岁停止工作，退休后每年缺口 48,000 元，目标 {y(X7['tgt'])}。现有 300,000 元，每月 4,000 元，年化 4%。</p>
<p>计算结果是 <b>{yrs(X7)}</b>，{X7['age']:.1f} 岁才够，比 50 岁晚了好几年。要在 50 岁前后达到，每月投入得提到 5,500 元左右：那样需要 {yrs(X8)}，{X8['age']:.1f} 岁达成。另一个办法是接受多工作几年，等到新的法定退休年龄再停下来，中间几年的开支就不用靠存款了。</p>
<p>这个例子想说明的是：延迟退休以后，“打算几岁不工作”和“几岁开始领养老金”可能不是同一个年龄，中间这几年最好单独算一笔钱。</p>

<h2 id="tuixiu">2025 年起的延迟退休，对攒钱有什么影响</h2>
<p>全国人大常委会 2024 年 9 月通过决定，从 <b>2025 年 1 月 1 日</b>起用 15 年时间逐步提高法定退休年龄：</p>
{table(['人群', '原退休年龄', '改革后最终', '推进速度'], [
    ['男职工', '60 周岁', '63 周岁', '每 4 个月延迟 1 个月'],
    ['原 55 周岁退休的女职工', '55 周岁', '58 周岁', '每 4 个月延迟 1 个月'],
    ['原 50 周岁退休的女职工', '50 周岁', '55 周岁', '每 2 个月延迟 1 个月']])}
<p>对自己攒钱来说，这有两层意思。一是开始领基本养老金的时间可能比你原来想的晚几个月到三年，这段时间如果不想上班，就得靠自己的钱。二是多工作几年，缴费年限更长，以后的养老金也会多一些。</p>
<p>另外，按月领取基本养老金的最低缴费年限从 2030 年起每年提高 6 个月，从 15 年逐步升到 20 年。缴满最低年限后，可以自愿弹性提前退休，最多提前 3 年，但不能早于原来的退休年龄。具体哪年几月退休，可以用<a href="/zh/retirement-age-calculator.html">退休年龄计算器</a>查。</p>

<h2 id="yanglaojin">基本养老金大概能领多少</h2>
<p>填第一格之前，最好对自己的基本养老金有个数。职工基本养老金主要由两部分组成。</p>
<p><b>基础养老金</b>：先把“当地上年度在岗职工月平均工资”和“本人指数化月平均缴费工资”取平均值，再乘以缴费年数 × 1%。指数化月平均缴费工资，就是把你历年的缴费工资换算成和当地平均工资比较后的水平。比如当地平均工资 10,000 元，你一直按平均工资交，交了 30 年，就是 (10,000 + 10,000) ÷ 2 × 30% = {y(BASE)} 每月。这里的工资是举例用的数字。</p>
<p><b>个人账户养老金</b>：你每月缴费工资的 8% 记进个人账户，退休时账户里的钱除以“计发月数”。60 岁退休的计发月数是 139。账户里有 200,000 元，每月约 {y(ACCM)}。139 个月领完之后养老金也不会停，基本养老金是终身发放的。</p>
<p>延迟退休办法还规定，养老金的计发比例和累计缴费年限挂钩，个人账户养老金和退休年龄、账户储存额挂钩。简单说：交得越久、退得越晚，每月领得越多。想知道自己的准确数字，可以在国家社会保险公共服务平台、当地人社部门的 App 或掌上 12333 里查个人权益记录。</p>

<h2 id="geren">个人养老金：每年 12,000 元能省多少税</h2>
<p>个人养老金是国家支持的自愿储蓄账户，参加了职工养老保险或城乡居民养老保险的人都可以开。2024 年 12 月 15 日起已经在全国实施。每人每年最多存 <b>12,000 元</b>，钱可以买储蓄存款、理财、商业养老保险、公募基金，以及国债、特定养老储蓄、指数基金。</p>
<p>税的规则很简单：存进去的钱在 12,000 元以内可以从综合所得里扣除，账户里的投资收益暂不交个税，领取时单独按 <b>3%</b> 交税，不并入综合所得。</p>
<p>所以省不省税，看你现在的最高税率。税率 3% 的人，存的时候少交 360 元，领的时候交 360 元，基本打平。税率 10% 及以上的人才真正划算：</p>
{T_TAX}
<p class="note">综合所得每年先减除 6 万元基本费用，再减专项扣除等，剩下的部分才按 3%—45% 累进计税。表里的“少交的税”按这 12,000 元全部落在最高一档估算。</p>
<p>代价是钱被锁住。个人养老金账户封闭运行，一般要到法定退休年龄才能领。2025 年 9 月 1 日起，可以提前领取的情形有：完全丧失劳动能力、出国（境）定居、本人或配偶及未成年子女近 12 个月自付医疗费超过本省上一年度居民人均可支配收入、申请前 2 年内累计领了 12 个月失业保险金、正在领最低生活保障。</p>
<p>我的建议：工资已经要交 10% 以上个税、而且这 12,000 元短期用不上的人，每年存满比较值；收入还不到交税线、或者随时可能要用钱的人，不急着存。在计算器里，个人养老金可以算进“每月投入”（每月 1,000 元）。</p>

<h2 id="cuowu">最容易算错的几个地方</h2>
<p>第一格填的是“缺口”，不是全部生活费。把基本养老金也算进去，目标会被夸大好几倍。</p>
<p>收益率填得太高。用 8%、10% 算出来十几年就能退休，但很少有人能几十年都拿到这样的收益。先用 3%—4% 算一遍，再看乐观情况。</p>
<p>忘了大额支出。买车、换房、给孩子结婚的钱，最好单独存一笔，不要指望从养老钱里拿。</p>
<p>不考虑寿命。现在 60 岁以上人口已占全国人口的 23.0%（2025 年末）。活得越久，越需要低一点的提取比例。</p>
'''

FAQ = [
    ('退休需要准备多少钱？',
     '先算出退休后每年在基本养老金之外还缺多少钱，再除以提取比例。每年缺 6 万元、按 4% 提取，需要 150 万元；按 3.5% 提取约 171 万元。'),
    ('4% 法则在中国适用吗？',
     '可以当作起点，但不是规定，也不保证。中国退休较早、领钱时间可能超过 30 年，打算早退休的人按 3%—3.5% 算更稳妥。'),
    ('2025 年延迟退休后，男女各几岁退休？',
     '从 2025 年 1 月 1 日起用 15 年时间逐步调整：男职工从 60 周岁延到 63 周岁，原 55 周岁的女职工延到 58 周岁，原 50 周岁的女职工延到 55 周岁。'),
    ('社保最低要交多少年？',
     '2029 年及以前退休仍为 15 年；从 2030 年起每年提高 6 个月，最终为 20 年。到退休年龄还不够的，可以延长缴费或一次性缴费补足。'),
    ('个人养老金每年能存多少，能省多少税？',
     '每年最多 12,000 元，可在综合所得中扣除。最高税率 10% 的人每年少交 1,200 元，领取时交 3% 即 360 元，净省 840 元；税率 20% 的人净省 2,040 元。'),
    ('个人养老金可以提前取出来吗？',
     '一般不行。除了到法定退休年龄，2025 年 9 月起还可以在完全丧失劳动能力、出国（境）定居、大额医疗自付、累计领满 12 个月失业保险金或领低保时申请领取。'),
    ('预期收益率填多少合适？',
     '没有标准答案，这是你自己的假设。存款和国债收益较低，基金收益波动大。建议先用 3%—4% 算，再用更低的数字看看最坏情况。'),
    ('通胀率要不要填？',
     '长期规划建议填。填 2% 时，计算器按“收益率 − 2%”计算，结果都是今天的购买力。例 1 填 2% 后需要的时间从约 ' + f'{X1["y"]:.1f} 年变成 {X4["y"]:.1f} 年。'),
    ('计算器为什么显示“100 年内达不到目标”？',
     '每月投入太少、收益率太低（或低于通胀率），余额长不到目标。提高每月投入、降低开支缺口或提高提取比例再试。'),
    ('个人养老金要不要算进“每月投入”？',
     '可以算。存满 12,000 元一年相当于每月 1,000 元。但要记住这笔钱一般要到法定退休年龄才能领，如果你打算更早停止工作，早退那几年用不上它。'),
    ('只交城乡居民养老保险，或者是灵活就业，怎么用这个计算器？',
     '方法一样：先估计退休后每月能领的养老金，再算出每年还缺多少钱填进第一格。城乡居民养老保险的待遇一般比职工养老保险低，缺口会更大，每月投入也要相应多一些。'),
    ('基本养老金能领多少，在哪里查？',
     '大致由基础养老金（缴费每满 1 年发 1%）和个人账户养老金（账户余额 ÷ 计发月数，60 岁为 139）组成。可在国家社会保险公共服务平台、掌上 12333 或当地人社 App 查个人权益记录。'),
]

SRC = (f'资料来源（核对日期：{CHK}）：'
       '<a href="https://www.gov.cn/yaowen/liebiao/202409/content_6974294.htm" rel="nofollow">中国政府网 – 全国人大常委会关于实施渐进式延迟法定退休年龄的决定</a>；'
       '<a href="https://www.gov.cn/zhengce/zhengceku/2022-04/21/content_5686402.htm" rel="nofollow">国务院办公厅关于推动个人养老金发展的意见（国办发〔2022〕7号）</a>；'
       '<a href="https://jiangsu.chinatax.gov.cn/art/2024/12/16/art_8349_485802.html" rel="nofollow">财政部 税务总局公告2024年第21号（个人养老金个人所得税政策）</a>；'
       '<a href="https://www.gov.cn/lianbo/bumen/202412/content_6992312.htm" rel="nofollow">关于全面实施个人养老金制度的通知</a>；'
       '<a href="https://www.gov.cn/gongbao/2025/issue_12286/202509/content_7041209.html" rel="nofollow">关于领取个人养老金有关问题的通知（人社部发〔2025〕39号）</a>；'
       '<a href="https://www.gov.cn/gongbao/content/2006/content_169950.htm" rel="nofollow">国务院关于完善企业职工基本养老保险制度的决定（国发〔2005〕38号）</a>；'
       '<a href="https://rsj.sh.gov.cn/trdhy_17355/20211015/t0035_1403121.html" rel="nofollow">上海市人力资源和社会保障局 – 计发月数 139 的说明</a>；'
       '<a href="https://www.stats.gov.cn/sj/zxfbhjd/202602/t20260228_1962662.html" rel="nofollow">国家统计局 – 2025年国民经济和社会发展统计公报</a>；'
       '<a href="https://qingdao.chinatax.gov.cn/ssfg2019/zxwj/202402/W020240201599463758172.pdf" rel="nofollow">个人所得税税率表（综合所得适用）</a>。'
       '示例均按本计算器公式计算，仅供参考，不构成投资建议。</p>')

ART += ('<h2 id="faq" style="margin-top:22px">常见问题</h2>' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ)
        + '<p class="note">' + SRC)

form = '''<form class="card" id="form" onsubmit="return false"><h2>输入信息</h2><label class="f"><span>养老金以外每年还缺的生活费（元）</span><input id="E" inputmode="decimal" value="60,000"><small>退休后每年总开支 − 预计每年领到的基本养老金。</small></label><label class="f"><span>提取比例（%）</span><input id="w" inputmode="decimal" value="4"><small>常用 4%；打算早退休可用 3%—3.5%。</small></label><label class="f"><span>现有养老资产（元）</span><input id="S" inputmode="decimal" value="200,000"></label><label class="f"><span>每月投入（元）</span><input id="m" inputmode="decimal" value="3,000"><small>个人养老金存满 12,000 元/年相当于每月 1,000 元。</small></label><label class="f"><span>预期年化收益率（%）</span><input id="r" inputmode="decimal" value="4"></label><label class="f"><span>预期通胀率（%，可填 0）</span><input id="p" inputmode="decimal" value="0"><small>填入后按“收益率 − 通胀率”计算，金额都是今天的购买力。</small></label><label class="f"><span>现在年龄（岁，可不填）</span><input id="a" inputmode="decimal" value="35"></label></form>'''

calc = '''function calc(){const E=num('E'),w=num('w'),S=num('S'),m=num('m'),r=num('r'),p=$('p')?num('p'):0,ae=$('a'),a=ae&&String(ae.value).trim()!==''?num('a'):null;
 if(!(w>0))return big(O.tgt,'—','请填写大于 0 的提取比例');
 const tgt=E/(w/100),i=(r-p)/1200;let b=S,k=0;while(b<tgt&&k<1200){b=b*(1+i)+m;k++}
 const nv=k>=1200,paid=S+m*k,rows=[[O.rule,pc(w/100,1)],[O.mtgt,mf(E/12)]];
 if(!nv){rows.push(['所需月数',nn(k,0)+' 个月']);if(a!==null)rows.push(['达成时年龄',nn(a+k/12,1)+' 岁','pos']);if(k>0){rows.push(['自己投入合计',mf(paid)]);rows.push(['投资收益',mf(b-paid)])}}
 if(p)rows.push(['实际收益率（收益率 − 通胀率）',nn(r-p,2)+'%']);
 return big(O.tgt,mf(tgt),nv?'按当前投入，100 年内达不到目标':(k===0?'现有资产已达到目标':O.yrs+'：'+nn(k/12,1)+' 年'))+kv(rows)}
'''

TITLE = '养老储蓄计算器（2026）– 退休要准备多少钱？'
DESC = ('按4%提取法估算退休需要的资产和攒够所需年数。附2025年起延迟退休规则、个人养老金每年12,000元税前扣除、领取按3%计税。')

if __name__ == '__main__':
    for x in (X1, X2, X3, X4, X5, X6):
        print({k: (round(v, 1) if isinstance(v, float) else v) for k, v in x.items()})
    print(BASE, ACCM, len(TITLE), len(DESC))
    out = build(P, TITLE, DESC, ART, FAQ, form=form, calc=calc)
    add_top(out, [('作者', 'Hong Life 计算器'), ('核对', CHK), ('来源', '中国政府网、国家税务总局、国家统计局')],
            [('form', '计算器'), ('duoshao', '要准备多少钱'), ('4fa', '4% 提取法'), ('jinian', '多少年能攒够'), ('lizi', '计算示例'),
             ('tuixiu', '延迟退休的影响'), ('yanglaojin', '基本养老金'), ('geren', '个人养老金省税'), ('cuowu', '常见错误'), ('faq', '常见问题')],
            '本页目录', views=('#ex-table', 'zh'))
    print(out)
