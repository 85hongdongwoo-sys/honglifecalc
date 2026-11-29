"""Weekly Search Console keyword pass (2026-11-29).
Answers queries the pages were shown for but did not answer:
- us/bonus-tax-calculator.html: commission / sign-on bonus queries (+ byline and table of contents)
- zh/travel-budget-calculator.html: 购物花费 / 均摊 / 每周花费 / 余额 queries that Google sent to the English page
Numbers come from each page's own formula (comments below). Writes overlay/<path>.
(us/2027-tax-brackets.html is handled in build/patch_deep.py at deploy.)
Run: HL_ORIG=/tmp/hl_orig python3 build/pages/kw_20261129.py"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kw_20261122 as k

MARK = '<!--kw1129-->'


def load(path):
    ov = os.path.join(k.OUT, path)
    src = ov if os.path.exists(ov) else os.path.join(k.ORIG, path)
    s = open(src, encoding='utf-8').read()
    return None if MARK in s else s


def toc_html(title, items):
    return ('<details class="card help" open><summary><b>' + title + '</b></summary><ol>'
            + ''.join(f'<li><a href="#{i}">{n}</a></li>' for i, n in items) + '</ol></details>')


# ---------- 1. US bonus tax
# page formula: federal 22% flat, Social Security 6.2% (wage base $184,500), Medicare 1.45%, state % x bonus.
# $3,000: 660 + 186 + 43.50 = 889.50 -> 2,110.50 ; $10,000: 2,200 + 620 + 145 -> 7,035
def us_bonus():
    p = 'us/bonus-tax-calculator.html'
    s = load(p)
    if s is None: return
    ids = [('<h2>How a bonus is taxed in 2026</h2>', '<h2 id="how">How a bonus is taxed in 2026</h2>'),
           ('<h3>Worked examples (2026, no state tax unless shown)</h3>', '<h3 id="examples">Worked examples (2026, no state tax unless shown)</h3>'),
           ('<h3>Federal bonus tax rate by year</h3>', '<h3 id="by-year">Federal bonus tax rate by year</h3>'),
           ('<h3>Ways people lower the tax on a bonus</h3>', '<h3 id="lower">Ways people lower the tax on a bonus</h3>'),
           ('<h2 style="margin-top:22px">FAQ</h2>', '<h2 style="margin-top:22px" id="faq">FAQ</h2>')]
    for a, b in ids:
        assert a in s, a
        s = s.replace(a, b, 1)
    top = (MARK + '<p class="note" style="margin:6px 2px 10px">By Hong Life Calculators · Last checked November 29, 2026 · '
           'Source: IRS Publication 15 (2026), section 7 Supplemental Wages</p>'
           + toc_html('On this page', [('how', 'How a bonus is taxed in 2026'), ('examples', 'Worked examples'),
                                       ('by-year', 'Bonus tax rate by year'), ('commission', 'Commissions &amp; sign-on bonuses'),
                                       ('lower', 'Ways to lower the tax'), ('faq', 'FAQ &amp; sources')]))
    s = s.replace('<section class="app">', top + '<section class="app">', 1)
    rows = [['$3,000 commission check', '$660', '$186', '$43.50', '<b>$2,110.50</b>'],
            ['$10,000 sign-on bonus', '$2,200', '$620', '$145', '<b>$7,035</b>'],
            ['$500 Christmas bonus', '$110', '$31', '$7.25', '<b>$351.75</b>']]
    sec = ('<h3 id="commission">Commissions and sign-on bonuses</h3>'
           '<p>The IRS counts commissions as supplemental wages, just like bonuses (IRS Publication 15, section 7). '
           'A sign-on bonus and a year-end or Christmas bonus are bonuses too. So when your employer pays them '
           'separately from your regular pay, the same flat 22% federal rate is used. Enter the amount as the bonus above.</p>'
           + k.tbl(['Payment (no state tax, wages before it $50,000)', 'Federal 22%', 'Social Security 6.2%', 'Medicare 1.45%', 'You receive'], rows))
    s = k.ins_before(s, '<h3>Withheld 22% vs. the tax you really owe</h3>', sec)
    faq = [('Are commissions taxed the same as bonuses?',
            'Yes. Commissions are supplemental wages, so a separately paid commission check gets 22% federal withholding plus 7.65% Social Security and Medicare. A $3,000 commission check leaves about $2,110.50 with no state tax. If the commission is added to a regular paycheck instead, withholding can be different, but the tax on your return is the same.'),
           ('How much is a sign-on bonus after taxes?',
            'A $10,000 sign-on bonus leaves about $7,035 with no state income tax: $2,200 federal (22%), $620 Social Security and $145 Medicare. In a state that withholds 5%, another $500 comes off, leaving $6,535.')]
    j = s.find('<p class="note">Sources (checked')
    assert j > 0
    s = s[:j] + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in faq) + s[j:]
    s = k.ld_add(s, faq)
    k.save(p, s)


# ---------- 2. zh travel budget: 购物花费 (shopping) etc.
# page formula (calc()): shop = 每人购物 × 人数; refund = −shop × 退税%; fee = 旅途花费 × 手续费%; pp = total ÷ 人数
# 2 人 × 3,000 = 6,000; 退税 8% = −480; 净 5,520; 手续费 1% = 55.20 -> 5,575.20
def zh_travel():
    p = 'zh/travel-budget-calculator.html'
    s = load(p)
    if s is None: return
    s = k.head(s, '旅游预算计算器：旅费、购物花费与人均分摊计算 | Hong Life',
               '免费旅游预算计算器：选目的地和旅行风格，自动估算机票、酒店、餐饮、交通和购物花费，含退税、刷卡手续费和人均分摊。附购物花费、每周花费、余额的计算例子。')
    ids = [('<section class="card help" id="ratesCard"><h2>', '<section class="card help" id="ratesCard"><h2 id="rates">'),
           ('<section class="card help"><h2>旅行预算的计算方法</h2>', '<section class="card help" id="how"><h2>旅行预算的计算方法</h2>'),
           ('<h3>常见问题</h3><dl>', '<h3 id="faq">常见问题</h3><dl>')]
    for a, b in ids:
        assert a in s, a
        s = s.replace(a, b, 1)
    top = (MARK + '<p class="asof">作者：Hong Life 计算器 · 核对日期：2026-11-29 · 来源：本页计算公式；汇率为韩亚银行和欧洲央行 2026-10-30 数据</p>'
           + toc_html('本页目录', [('form', '填写行程和费用'), ('shopping', '购物花费、每周花费和人均分摊怎么算'),
                                  ('rates', '所用汇率'), ('how', '计算方法'), ('faq', '常见问题')]))
    a = s.find('<p class="asof">')
    b = s.find('</p>', a) + 4
    s = s[:b] + top + s[b:]
    shop = [['购物花费', '每人金额 × 人数', '每人 3,000 × 2 人', '6,000'],
            ['退税', '购物花费 × 退税%', '6,000 × 8%', '−480'],
            ['刷卡手续费', '旅途花费 × 手续费%', '5,520 × 1%', '55.20'],
            ['购物实际花费', '购物 − 退税 + 手续费', '6,000 − 480 + 55.20', '5,575.20']]
    other = [['每周花费', '每天花费 × 7', '150 × 7', '1,050'],
             ['八周总费用', '每周花费 × 8', '1,050 × 8', '8,400'],
             ['人均分摊', '总费用 ÷ 人数', '12,600 ÷ 3 人', '每人 4,200'],
             ['预算余额（余款）', '预算 − 已花', '10,000 − 7,350', '2,650'],
             ['往返行程总费用', '去程 + 回程', '1,280 + 1,120', '2,400']]
    sec = ('<section class="card help" id="shopping"><h2>购物花费、每周花费和人均分摊怎么算</h2>'
           '<p>先说结论：购物花费 = 每人购物金额 × 人数，再减去退税、加上刷卡手续费。两个人每人买 3,000，退税 8%、手续费 1%，实际花费是 <b>5,575.20</b>。</p>'
           '<p>下面的例子和本页计算器用的是同一套公式。金额单位可以是任何货币，公式不变。</p>'
           + k.tbl(['项目', '公式', '例子', '结果'], shop) +
           '<p>“退税”是离境时退回的消费税，这里填扣掉手续费后真正拿回来的比例。“刷卡手续费”是银行对境外消费收的费用，用免境外手续费的卡就填 0。</p>'
           '<h3>其他常见的算法</h3>'
           + k.tbl(['想算什么', '公式', '例子', '结果'], other) +
           '<p>计算器的货币列表里没有人民币。想用人民币做预算，可以先按上面的公式算，或者把金额换成表里的某种货币再填进去。</p></section>')
    s = k.ins_before(s, '<section class="card help" id="how">', sec)
    faq = [('购物花费怎么计算？',
            '购物花费 = 每人购物金额 × 人数，再减去退税、加上刷卡手续费。例如 2 人每人 3,000，退税 8%（−480），刷卡手续费 1%（+55.20），实际花费 5,575.20。'),
           ('旅行费用怎么均摊？',
            '把所有费用加起来再除以人数。3 个人一共花了 12,600，每人分摊 4,200。计算器结果里的“每人”就是这个数。'),
           ('每周花费和八周总费用怎么算？',
            '每周花费 = 每天花费 × 7，八周总费用 = 每周花费 × 8。每天花 150，每周就是 1,050，八周是 8,400。'),
           ('购物花费的余额（余款）怎么算？',
            '余额 = 预算 − 已经花的钱。预算 10,000，已经花了 7,350，还剩 2,650。')]
    s = k.dl_faq(s, faq, '<h3 id="faq">常见问题</h3>')
    s = k.ld_add(s, faq)
    k.save(p, s)


if __name__ == '__main__':
    us_bonus(); zh_travel()
