"""중국 본토(/zh/) 계산기 카드 그림 (2026-12-23) — scenes_intl.py 와 같은 규칙: 글자·숫자·얼굴 없음, 남보라·보라 계열, 갈색·초록 없음, 장면마다 다르게.
python3 build/cards/render.py scenes_zh   (card_images.json 은 다른 나라 담당도 쓰므로 쓰기 직전에 다시 읽어 합칠 것)"""
from lib import *
from scenes_intl import laptop, seal, cup, basket, apartment, rocket, stroller, cash_register

SHEET = "/home/claude/redesign_shots/cards_sheet_zh.png"
COLS = 6
p = place
G = 392


def u(key, parts, **kw):
    return lambda: scene(key, parts, **kw)


def red_packet(w=110, h=150):  # 봉투(세로) + 동그란 단추 — 글자 없음
    return (f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="12" fill="{C["coral2"]}"/>'
            f'<path d="M{-w/2} {-h/2+12}a12 12 0 0 1 12 -12h{w-24}a12 12 0 0 1 12 12v{h*.18:.0f}q{-w/2} {h*.22:.0f} {-w} 0z" fill="{C["coral"]}"/>'
            f'<circle cy="{-h/2+h*.3:.0f}" r="{w*.16:.0f}" fill="{C["gold"]}"/><circle cy="{-h/2+h*.3:.0f}" r="{w*.08:.0f}" fill="{C["gold3"]}"/>')


def fan_cards(n=3, col=None):  # 겹친 카드 묶음
    col = col or C["lav"]
    return ''.join(p(f'<rect x="-55" y="-75" width="110" height="150" rx="12" fill="{c}"/>', i * 26 - 26, 0, 1, (i - 1) * 10)
                   for i, c in enumerate([col, C["lav2"], C["paper"]][:n]))


def bars(vals, w=34, gap=14, cols=None):
    cols = cols or [C["lav"], C["ind2"], C["vio2"], C["ind"]]
    out = []
    for i, v in enumerate(vals):
        out.append(f'<rect x="{i*(w+gap)}" y="{-v}" width="{w}" height="{v}" rx="8" fill="{cols[i % len(cols)]}"/>')
    return ''.join(out)


def coin_drop(n=3, x=0, y=0, gap=46):  # coins falling in a column
    return ''.join(p(coin(20), x, y + i * gap) for i in range(n))


SCENES = [
    # ---------------------------------------------------------------- 工资·社保
    ("/zh/salary-after-tax-calculator.html", "zh-salary-after-tax", u("zh-salary-after-tax", [
        shadow(290, G, 120), p(receipt(120, 180), 270, 270, 1, -6), p(wallet(170, 118), 480, 330), shadow(480, G, 80),
        p(banknote(120, 60, C["ind2"]), 500, 220, 1, -12), p(coin(22), 640, 260), p(coin(18), 670, 310)], bg=0)),
    ("/zh/daily-wage-calculator.html", "zh-daily-wage", u("zh-daily-wage", [
        shadow(280, G, 110), p(calendar(190, 190, mark=(1, 2), band=C["vio"]), 280, 285), shadow(500, G, 60),
        p(coin_stack(3), 500, G), p(clock(56), 640, 250)], bg=3)),
    ("/zh/hours-calculator.html", "zh-hours", u("zh-hours", [
        shadow(300, G, 110), p(time_clock(170), 300, G), p(punch_card(110, 150), 480, 290, 1, 10), p(alarm_clock(56), 630, 320)], bg=5)),
    ("/zh/severance-pay-calculator.html", "zh-severance", u("zh-severance", [
        shadow(290, G, 130), p(box(190, C["ind2"]), 290, G), p(doc(130, 170, accent=C["coral"]), 480, 300, 1, 8), p(seal(26), 510, 350),
        p(coin_stack(4), 650, G)], bg=6)),
    ("/zh/money/annual-income-calculator.html", "zh-annual-income", u("zh-annual-income", [
        shadow(300, G, 140), p(bars([60, 90, 120, 160]), 210, G), p(calendar(120, 120, mark=(3, 3), band=C["ind"]), 560, 280, 1, 6), shadow(560, G, 50)], bg=1)),
    ("/zh/money/salary-per-second-calculator.html", "zh-salary-per-second", u("zh-salary-per-second", [
        shadow(310, G, 110), p(stopwatch(120), 310, 260), p(coin_drop(3, 520, 150), 0, 0), p(jar(130, C["gold3"], .5), 520, G)], bg=7)),
    # ---------------------------------------------------------------- 个税·增值税
    ("/zh/income-tax-calculator.html", "zh-income-tax", u("zh-income-tax", [
        shadow(320, G, 150), p(scales(240, 6, 160), 320, G), p(receipt(80, 120), 245, 255, .9, -6), p(doc(80, 110, accent=C["vio"]), 400, 250, .9, 6),
        p(calculator(100, 140), 620, 310, 1, 8), shadow(620, G, 50)], bg=2)),
    ("/zh/year-end-bonus-tax-calculator.html", "zh-year-end-bonus", u("zh-year-end-bonus", [
        shadow(290, G, 120), p(red_packet(130, 180), 290, 290, 1, -8), p(lantern(120), 520, 210), p(coin(26), 620, 330), p(coin(20), 450, 350),
        p(star(14, C["gold3"]), 180, 140)], bg=4)),
    ("/zh/vat-calculator.html", "zh-vat", u("zh-vat", [
        shadow(300, G, 130), p(cash_register(200), 300, G), p(receipt(100, 160), 520, 300, 1, 8), p(tag(110, 70, C["vio2"]), 640, 200, .9, -16)], bg=0)),
    # ---------------------------------------------------------------- 个体户·副业
    ("/zh/business-income-tax-calculator.html", "zh-business-income-tax", u("zh-business-income-tax", [
        shadow(300, G, 130), p(shop(210), 300, G), p(receipt(90, 130), 510, 300, 1, 6), p(coin_stack(3), 640, G)], bg=3)),
    ("/zh/labor-remuneration-tax-calculator.html", "zh-labor-remuneration", u("zh-labor-remuneration", [
        shadow(300, G, 120), p(laptop(220), 300, G), p(envelope(140, 90, C["lav2"]), 520, 300, 1, -8), p(pen(150), 600, 230, .8, 40), p(coin(22), 640, 330)], bg=6)),
    ("/zh/money/roi-calculator.html", "zh-roi", u("zh-roi", [
        shadow(300, G, 110), p(rocket(200), 300, 270, 1, 20), p(chart_card(180, 130, "line"), 540, 290, 1, 5), shadow(540, G, 60)], bg=5)),
    # ---------------------------------------------------------------- 补贴·退休
    ("/zh/benefits/", "zh-benefits", u("zh-benefits", [
        shadow(300, G, 140), p(gift(120, C["ind2"], C["gold"]), 260, G), p(shield(150, C["vio"]), 430, 300), shadow(430, G, 60),
        p(doc(110, 140, accent=C["coral"]), 600, 300, 1, 8)], bg=1)),
    ("/zh/childcare-subsidy-calculator.html", "zh-childcare-subsidy", u("zh-childcare-subsidy", [
        shadow(290, G, 120), p(stroller(200), 290, G), p(envelope(130, 84, C["paper"]), 500, 300, 1, -6), p(coin(22), 520, 230),
        p(heart(36, C["pink"]), 620, 200)], bg=7)),
    ("/zh/retirement-age-calculator.html", "zh-retirement-age", u("zh-retirement-age", [
        shadow(300, G, 120), p(hourglass(170, C["vio2"]), 250, 300), p(calendar(150, 150, mark=(3, 1), band=C["ind2"]), 450, 290, 1, -6), shadow(450, G, 60),
        p(beach_chair(), 640, G, .6)], bg=2)),
    # ---------------------------------------------------------------- 房贷·买房
    ("/zh/mortgage-calculator.html", "zh-mortgage", u("zh-mortgage", [
        shadow(270, G, 120), p(house(200, roof=C["ind2"]), 270, G), p(stairs(4, 200, 120, C["vio2"]), 500, G), p(coin(24), 450, 230), p(coin(20), 520, 260)], bg=4)),
    ("/zh/deed-tax-calculator.html", "zh-deed-tax", u("zh-deed-tax", [
        shadow(300, G, 130), p(apartment(150, 230), 260, G), p(doc(130, 170, accent=C["vio"]), 460, 300, 1, -6), p(seal(28), 490, 350),
        p(coin_stack(3), 640, G)], bg=0)),
    ("/zh/money/down-payment-calculator.html", "zh-down-payment", u("zh-down-payment", [
        shadow(300, G, 120), p(piggy(180, C["ind2"]), 280, 340), p(house(140, roof=C["vio"]), 520, G), p(coin(22), 300, 230), p(coin(18), 360, 210)], bg=3)),
    ("/zh/money/rent-split-calculator.html", "zh-rent-split", u("zh-rent-split", [
        shadow(300, G, 140), p(building(120, 220, C["ind2"], seed=7), 300, 410), p(pie(70, (.4, .35, .25)), 520, 270), shadow(520, G, 60),
        p(coin(20), 640, 330)], bg=6)),
    ("/zh/money/prorated-rent-calculator.html", "zh-prorated-rent", u("zh-prorated-rent", [
        shadow(290, G, 110), p(calendar(180, 180, mark=(2, 1), marks2=((2, 2), (2, 3)), band=C["vio2"]), 290, 290), shadow(520, G, 80),
        p(apartment(120, 180), 520, G)], bg=5)),
    ("/zh/money/price-per-square-foot-calculator.html", "zh-price-per-sqm", u("zh-price-per-sqm", [
        shadow(300, G, 120), p(map_card(220, 150), 300, 280, 1, -4), p(triangle_ruler(130), 500, 320), p(tag(100, 64, C["coral"]), 620, 220, .9, -14)], bg=1)),
    ("/zh/home/square-footage-calculator.html", "zh-square-footage", u("zh-square-footage", [
        shadow(320, G, 140), p(house(170, roof=C["vio2"]), 300, G), p(triangle_ruler(150), 520, 310, 1, 8), p(pencil(150), 610, 230, .8, -40)], bg=7)),
    # ---------------------------------------------------------------- 存钱·理财
    ("/zh/savings-goal-calculator.html", "zh-savings-goal", u("zh-savings-goal", [
        shadow(270, G, 110), p(target(100), 270, 260), p(dart(130), 330, 220, 1, -30), p(piggy(150, C["vio2"]), 510, 340), p(coin(22), 630, 250)], bg=2)),
    ("/zh/compound-interest-calculator.html", "zh-compound", u("zh-compound", [
        shadow(330, G, 150), p(snowball_curve(300, 180), 330, 330), p(hourglass(120, C["ind2"]), 600, 310), shadow(600, G, 50)], bg=4)),
    ("/zh/emergency-fund-calculator.html", "zh-emergency-fund", u("zh-emergency-fund", [
        shadow(300, G, 110), p(jar(180, C["sky"], .6), 300, G), p(umbrella(100, C["ind2"]), 480, 210), p(lifebuoy(56), 600, 320)], bg=0)),
    ("/zh/retirement-savings-calculator.html", "zh-retirement-savings", u("zh-retirement-savings", [
        shadow(290, G, 120), p(beach_chair(), 260, G, .9), p(coin_tree(200), 480, G), p(sun(44), 630, 130), p(cloud(110, C["lav2"]), 170, 120)], bg=3)),
    ("/zh/money/rule-of-72-calculator.html", "zh-rule-of-72", u("zh-rule-of-72", [
        shadow(300, G, 120), p(coin_stack(2), 250, G), p(arrow(110, C["vio"], -30, 16), 330, 300), p(coin_stack(4), 450, G), p(arrow(110, C["vio"], -30, 16), 530, 270),
        p(coin_stack(7), 640, G)], bg=6)),
    ("/zh/money/millionaire-calculator.html", "zh-millionaire", u("zh-millionaire", [
        shadow(320, G, 150), p(crown(120), 320, 190), p(coin_stack(6, 60, 18, 18), 320, G), p(mountain_flag(200), 580, G, .8)], bg=5)),
    # ---------------------------------------------------------------- 贷款·预算
    ("/zh/loan-calculator.html", "zh-loan", u("zh-loan", [
        shadow(300, G, 140), p(bank(210), 300, G), p(calendar(130, 130, mark=(0, 2), marks2=((1, 2), (2, 2), (3, 2))), 530, 290, 1, 6), shadow(530, G, 55),
        p(coin(22), 650, 220)], bg=1)),
    ("/zh/debt-payoff-calculator.html", "zh-debt-payoff", u("zh-debt-payoff", [
        shadow(300, G, 120), p(credit_card(200, 126), 300, 270, 1, -10), p(scissors(1.1), 470, 220, 1, 30), p(chain(4, C["lav"]), 580, 330, 1, 10)], bg=7)),
    ("/zh/50-30-20-budget-calculator.html", "zh-budget-503020", u("zh-budget-503020", [
        shadow(300, G, 110), p(pie(110, (.5, .3, .2)), 300, 270), shadow(520, G, 70), p(wallet(150, 100), 530, 340), p(coin(20), 640, 240)], bg=2)),
    ("/zh/inflation-calculator.html", "zh-inflation", u("zh-inflation", [
        shadow(300, G, 120), p(cart(210), 300, G), p(balloon(46, C["coral"]), 500, 170), p(arrow(130, C["vio"], -50, 16), 560, 300)], bg=4)),
    # ---------------------------------------------------------------- 汽车
    ("/zh/vehicle-purchase-tax-calculator.html", "zh-vehicle-purchase-tax", u("zh-vehicle-purchase-tax", [
        shadow(320, G, 150), p(car(250, C["ind2"]), 320, 360), p(receipt(90, 130), 560, 270, 1, 8), p(bolt(70, C["gold"]), 650, 200)], bg=0)),
    ("/zh/fuel-cost-calculator.html", "zh-fuel-cost", u("zh-fuel-cost", [
        p(road(720), 400, 395), p(fuel_pump(200), 250, G), shadow(470, G, 120), p(car(220, C["vio2"]), 480, 370), p(map_card(130, 90), 650, 180, .9, 6)], bg=3, ground=False)),
    # ---------------------------------------------------------------- 生活工具
    ("/zh/2027-holiday-planner.html", "zh-holiday-planner", u("zh-holiday-planner", [
        shadow(280, G, 110), p(calendar(190, 190, mark=(1, 0), marks2=((1, 1), (1, 2), (1, 3)), band=C["coral2"]), 280, 285), p(lantern(130), 500, 200),
        p(suitcase(110, 140, C["vio2"]), 620, G)], bg=6)),
    ("/zh/2027-workday-calculator.html", "zh-workday", u("zh-workday", [
        shadow(300, G, 120), p(calendar(200, 200, mark=(0, 0), marks2=((0, 1), (0, 2), (0, 3), (1, 0), (1, 1), (1, 2), (1, 3)), band=C["ind"]), 300, 280),
        p(briefcase(150, 104, C["vio"]), 540, 330), shadow(540, G, 70)], bg=5)),
    ("/zh/travel-budget-calculator.html", "zh-travel-budget", u("zh-travel-budget", [
        shadow(300, G, 130), p(map_card(240, 160), 300, 270, 1, -4), p(plane(1.0, C["lav"]), 560, 150), p(wallet(140, 96), 560, 340), shadow(560, G, 60)], bg=1)),
    ("/zh/date-calculator.html", "zh-date", u("zh-date", [
        shadow(270, G, 100), p(calendar(150, 150, mark=(0, 1)), 230, 290, 1, -8), p(calendar(150, 150, mark=(3, 2), band=C["vio2"]), 430, 290, 1, 6),
        p(arrow(90, C["coral2"], 0, 12), 300, 160), shadow(430, G, 70)], bg=7)),
    ("/zh/age-calculator.html", "zh-age", u("zh-age", [
        shadow(300, G, 120), p(gift(110, C["vio2"], C["gold"]), 280, G), p(balloon(44, C["sky"]), 440, 170), p(balloon(36, C["pink"]), 500, 210),
        p(hourglass(130, C["ind2"]), 620, 310)], bg=2)),
    ("/zh/days-between-dates-calculator.html", "zh-days-between", u("zh-days-between", [
        shadow(400, G, 200), p(calendar(140, 140, mark=(1, 1), band=C["ind2"]), 210, 290), p(road(260), 400, 330, .9), p(pin(80, C["coral"]), 400, 270),
        p(calendar(140, 140, mark=(2, 3), band=C["vio"]), 590, 290)], bg=4)),
    ("/zh/christmas-countdown.html", "zh-christmas", u("zh-christmas", [
        shadow(300, G, 110), p(xmas_tree(230), 300, G), p(gift(80, C["coral"], C["paper"]), 470, G), p(alarm_clock(56), 600, 310), p(star(14, C["gold3"]), 640, 140)], bg=0)),
    ("/zh/stopwatch.html", "zh-stopwatch", u("zh-stopwatch", [
        shadow(330, G, 120), p(stopwatch(130), 330, 250), p(hourglass(110, C["vio2"]), 560, 320), shadow(560, G, 40)], bg=3)),
    ("/zh/electricity-cost-calculator.html", "zh-electricity", u("zh-electricity", [
        shadow(300, G, 120), p(bulb(200), 300, 270), p(plug(100), 470, 330, 1, 20), p(meter(70), 610, 280)], bg=6)),
    ("/zh/word-counter.html", "zh-word-counter", u("zh-word-counter", [
        shadow(320, G, 140), p(lined_paper(230, 270), 320, 245, 1, -4), p(pen(180), 520, 260, 1, 30), p(tally(4), 620, 320)], bg=5)),
    # ---------------------------------------------------------------- 高考·升学
    ("/zh/gaokao-rank-percentile-calculator.html", "zh-gaokao-rank", u("zh-gaokao-rank", [
        shadow(300, G, 150), p(stairs(5, 280, 170, C["ind2"], down=False), 300, G), p(grad_cap(140), 400, 140, .8, 8), p(star(16, C["gold3"]), 200, 150),
        p(answer_card(110, 140, 6), 600, 300, 1, 8)], bg=1)),
    ("/zh/gaokao-score-conversion-calculator.html", "zh-gaokao-score", u("zh-gaokao-score", [
        shadow(300, G, 120), p(exam_sheet(180, 240), 290, 260, 1, -5), p(scales(170, -6, 120), 520, G), p(pencil(140), 640, 220, .8, -30)], bg=7)),
    ("/zh/xingaokao-level-score-calculator.html", "zh-xingaokao", u("zh-xingaokao", [
        shadow(300, G, 140), p(bars([70, 110, 150, 110, 70], 30, 12), 200, G), p(answer_card(120, 150, 3), 580, 290, 1, 6), shadow(580, G, 50)], bg=2)),
    ("/zh/qiangji-plan-score-calculator.html", "zh-qiangji", u("zh-qiangji", [
        shadow(300, G, 130), p(books(200), 290, G), p(grad_cap(150), 290, 230, .9, -6), p(pie(70, (.85, .15), [C["ind2"], C["coral"]]), 540, 280), shadow(540, G, 50)], bg=4)),
    # ---------------------------------------------------------------- 健康·怀孕
    ("/zh/bmi-calculator.html", "zh-bmi", u("zh-bmi", [
        shadow(300, G, 120), p(person(150, C["ind2"]), 280, G), p(scales(180, 0, 130), 500, G), p(heart(40, C["pink"]), 640, 210)], bg=0)),
    ("/zh/pregnancy-due-date-calculator.html", "zh-due-date", u("zh-due-date", [
        shadow(300, G, 110), p(calendar(170, 170, mark=(3, 2), band=C["pink"]), 290, 285), p(stroller(170), 520, G), p(heart(30, C["coral"]), 640, 190)], bg=6)),
    ("/zh/ovulation-calculator.html", "zh-ovulation", u("zh-ovulation", [
        shadow(320, G, 120), p(cycle_ring(110), 320, 250), p(flower(44, C["pink"]), 540, 300), p(calendar(110, 110, mark=(1, 3), band=C["vio2"]), 640, 230, .9, 8)], bg=3)),
    ("/zh/iq-test.html", "zh-iq-test", u("zh-iq-test", [
        shadow(300, G, 120), p(bulb(170, C["vio2"]), 290, 270), p(word_blocks(200, 140), 520, 300, 1, -3), p(star(16, C["gold3"]), 650, 160)], bg=5)),
    ("/zh/personality-test.html", "zh-personality", u("zh-personality", [
        shadow(320, G, 150), p(fan_cards(3, C["ind2"]), 300, 260), p(magnifier(60), 520, 290), p(heart(34, C["coral"]), 640, 200)], bg=1)),
    ("/zh/mbti-compatibility.html", "zh-mbti-compat", u("zh-mbti-compat", [
        shadow(400, G, 160), p(person(130, C["ind2"]), 290, G), p(person(130, C["vio2"]), 510, G), p(heart(44, C["pink"]), 400, 170)], bg=7)),
    ("/zh/kpop-mbti-zodiac-compatibility.html", "zh-kpop-zodiac", u("zh-kpop-zodiac", [
        shadow(300, G, 110), p(mic(190), 290, 330), p(zodiac_wheel(90), 510, 250), p(note(80, C["vio2"]), 650, 220)], bg=2)),
    ("/zh/life-expectancy-calculator.html", "zh-life-expectancy", u("zh-life-expectancy", [
        shadow(300, G, 120), p(hourglass(170, C["ind2"]), 270, 300), p(heart(60, C["coral"]), 450, 260), p(pulse_line(200, C["vio"]), 560, 330)], bg=4)),
    ("/zh/korean-name-generator.html", "zh-korean-name", u("zh-korean-name", [
        shadow(300, G, 120), p(scroll_diploma(220), 300, 280, 1, -6), p(ink_pot(), 500, G), p(pen(160), 610, 250, 1, 30)], bg=0)),
    ("/zh/korean-saju-calculator.html", "zh-korean-saju", u("zh-korean-saju", [
        shadow(320, G, 140), p(zodiac_wheel(130), 320, 230), p(lantern(110, C["vio2"]), 570, 190), p(moon(36, C["lav"]), 650, 120)], bg=3)),
    ("/zh/2027-korean-horoscope.html", "zh-horoscope-2027", u("zh-horoscope-2027", [
        shadow(300, G, 120), p(lantern(150), 260, 200), p(lantern(110, C["vio2"]), 400, 180), p(sun(44), 600, 140), p(cloud(140, C["lav2"]), 560, 260),
        p(star(14, C["gold3"]), 170, 330)], bg=6)),
    # ---------------------------------------------------------------- 数学
    ("/zh/calculator.html", "zh-calculator", u("zh-calculator", [
        shadow(300, G, 110), p(calculator(150, 210), 300, 290, 1, -6), p(receipt(90, 140), 500, 300, 1, 8), p(coin(20), 620, 330)], bg=5)),
    ("/zh/scientific-calculator.html", "zh-scientific", u("zh-scientific", [
        shadow(300, G, 110), p(calculator(140, 200), 290, 290, 1, 4), p(atom(70), 500, 230), p(compass_tool(), 620, 300, .8, 14)], bg=1)),
    ("/zh/percentage-calculator.html", "zh-percentage", u("zh-percentage", [
        shadow(300, G, 120), p(pie(110, (.65, .35), [C["ind2"], C["lav2"]]), 300, 270), p(tag(130, 80, C["coral"]), 540, 260, 1, -12)], bg=7)),
    ("/zh/fraction-calculator.html", "zh-fraction", u("zh-fraction", [
        shadow(300, G, 130), p(pie(100, (.25, .25, .25, .25), [C["ind2"], C["lav"], C["vio2"], C["lav2"]]), 300, 270), p(dish_steam(), 540, G)], bg=2)),
    ("/zh/root-exponent-calculator.html", "zh-root-exponent", u("zh-root-exponent", [
        shadow(300, G, 120), p(bars([40, 80, 160], 46, 18), 230, G), p(triangle_ruler(150), 560, 310, 1, 10)], bg=4)),
]

