"""인도(/in/) 계산기 카드 그림 (2026-12-23) — scenes_intl.py 와 같은 규칙: 글자·숫자·얼굴 없음, 남보라·보라 계열, 갈색·초록 없음, 장면마다 다르게.
python3 build/cards/render.py scenes_in   (card_images.json 은 다른 나라 담당도 쓰므로 쓰기 직전에 다시 읽어 합칠 것)"""
from lib import *
from scenes_br import key_icon
from scenes_intl import laptop, seal, cup, basket, apartment, rocket, stroller, cash_register

SHEET = "/home/claude/redesign_shots/cards_sheet_in.png"
COLS = 6
p = place
G = 392


def u(key, parts, **kw):
    return lambda: scene(key, parts, **kw)


def coin_drop(n=3, x=0, y=0, gap=46):  # coins falling in a column
    return ''.join(p(coin(20), x, y + i * gap) for i in range(n))


def arc_arrow(x, y, r, col):  # a turning arrow (prepayment / withdrawal cycles)
    return (f'<path d="M{x - r} {y}a{r} {r} 0 1 1 {r * .3:.0f} {r * .95:.0f}" fill="none" stroke="{col}" stroke-width="12" stroke-linecap="round"/>'
            + p(arrow(44, col, 100, 14), x - r * .7, y + r * .78))


SCENES = [
    # ---------------------------------------------------------------- tax
    ("/in/income-tax-calculator.html", "in-income-tax", u("in-income-tax", [
        shadow(330, G, 150), p(scales(250, 6, 160), 330, G), p(receipt(80, 120), 255, 255, .9, -6), p(receipt(80, 120, C["lav2"]), 410, 245, .9, 6),
        p(calendar(110, 110, mark=(3, 0), band=C["vio"]), 620, 300, 1, 8), shadow(620, G, 55)], bg=0)),
    ("/in/advance-tax-calculator.html", "in-advance-tax", u("in-advance-tax", [
        shadow(290, G, 120), p(calendar(210, 190, mark=(0, 1), marks2=((1, 2), (2, 3), (3, 4)), band=C["ind2"]), 290, 290), shadow(520, G, 60),
        p(hourglass(150, C["vio2"]), 520, 300), p(coin_stack(4), 650, G)], bg=3)),
    ("/in/capital-gains-tax-calculator.html", "in-capital-gains", u("in-capital-gains", [
        shadow(300, G, 130), p(chart_card(230, 170, "bars", "up"), 300, 290, 1, -3), shadow(300, G, 90),
        p(scissors(1.1), 470, 220, 1, 30), p(receipt(100, 150), 600, 300, 1, 8), shadow(600, G, 50)], bg=5)),
    ("/in/section-80c-calculator.html", "in-section-80c", u("in-section-80c", [
        shadow(300, G, 130), p(shield(210, C["ind"]), 300, 300), p(piggy(150, C["vio2"]), 500, 340), p(coin(22), 560, 230), p(coin(18), 600, 270),
        p(star(16, C["gold3"]), 170, 140)], bg=2)),
    ("/in/tds-on-property-calculator.html", "in-tds-property", u("in-tds-property", [
        shadow(270, G, 120), p(house(200, roof=C["ind2"]), 270, G), p(doc(140, 180, accent=C["coral"]), 480, 320, 1, -6), p(seal(28), 520, 360),
        p(coin_stack(3), 650, G)], bg=6)),
    # ---------------------------------------------------------------- savings
    ("/in/ppf-calculator.html", "in-ppf", u("in-ppf", [
        shadow(300, G, 120), p(jar(220, C["lav"], .7), 300, G), p(shield(90, C["vio"]), 300, 260, .8), p(calendar(120, 120, mark=(2, 4)), 510, 290, 1, -8),
        shadow(510, G, 55), p(coin_drop(3, 640, 180), 0, 0)], bg=1)),
    ("/in/fd-calculator.html", "in-fd", u("in-fd", [
        shadow(290, G, 140), p(bank(230), 290, G), p(hourglass(140, C["ind2"]), 500, 310), p(coin_stack(6), 630, G)], bg=4)),
    ("/in/nsc-calculator.html", "in-nsc", u("in-nsc", [
        shadow(300, G, 140), p(scroll_diploma(240), 300, 280, 1, -6), p(seal(34), 380, 320), p(coin(30), 560, 300), p(coin(24), 640, 250), shadow(600, G, 60)], bg=7)),
    ("/in/kvp-calculator.html", "in-kvp", u("in-kvp", [
        shadow(300, G, 110), p(coin_tree(250), 300, G), p(arrow(120, C["vio"], -50, 16), 480, 230), p(coin_stack(2), 560, G), p(coin_stack(4), 640, G)], bg=0)),
    ("/in/scss-calculator.html", "in-scss", u("in-scss", [
        shadow(290, G, 100), p(cup(120), 230, G), p(envelope(150, 96, C["lav2"]), 380, 330, 1, -6), p(calendar(130, 130, mark=(1, 1), band=C["coral"]), 560, 280, 1, 6),
        shadow(560, G, 60), p(coin(22), 670, 200)], bg=2)),
    ("/in/post-office-mis-calculator.html", "in-post-office-mis", u("in-post-office-mis", [
        shadow(300, G, 140), p(envelope(220, 140, C["paper"], open_=True), 300, 330), p(banknote(130, 64, C["ind2"]), 300, 250, 1, -8),
        p(calendar(110, 110, mark=(0, 3), marks2=((1, 3), (2, 3))), 540, 290, 1, 6), shadow(540, G, 55), p(coin(22), 650, 330)], bg=5)),
    ("/in/post-office-time-deposit-calculator.html", "in-post-office-td", u("in-post-office-td", [
        shadow(320, G, 150), p(box(170, C["ind2"]), 260, G), p(envelope(140, 90, C["lav2"]), 260, 250, .9, -10), p(clock(60), 450, 260),
        p(coin_stack(5), 600, G)], bg=3)),
    ("/in/retirement-corpus-calculator.html", "in-retirement-corpus", u("in-retirement-corpus", [
        shadow(300, G, 120), p(beach_chair(), 260, G, .9), p(jar(170, C["gold"], .8), 470, G), p(sun(46), 620, 130), p(cloud(120, C["lav2"]), 180, 120)], bg=6)),
    ("/in/savings-goal-calculator.html", "in-savings-goal", u("in-savings-goal", [
        shadow(270, G, 110), p(target(110), 270, 260), p(dart(130), 330, 220, 1, -30), p(piggy(160, C["ind2"]), 520, 340), p(coin(22), 640, 250)], bg=1)),
    ("/in/emergency-fund-calculator.html", "in-emergency-fund", u("in-emergency-fund", [
        shadow(300, G, 110), p(jar(190, C["sky"], .55), 300, G), p(lifebuoy(70), 480, 290), p(cloud(150, C["lav"]), 560, 140),
        p(droplet(14, C["sky"]), 540, 210), p(droplet(12, C["sky"]), 600, 230), p(bolt(70, C["gold"]), 640, 210)], bg=4)),
    ("/in/net-worth-calculator.html", "in-net-worth", u("in-net-worth", [
        shadow(330, G, 150), p(scales(250, -6, 160), 330, G), p(house(90, roof=C["vio"]), 255, 255, .9), p(wallet(100, 70), 410, 245, .9),
        p(chart_card(150, 110, "line"), 620, 290, 1, 6), shadow(620, G, 50)], bg=7)),
    ("/in/atal-pension-yojana-calculator.html", "in-atal-pension", u("in-atal-pension", [
        shadow(300, G, 110), p(hourglass(180, C["vio"]), 240, 300), p(shield(170, C["ind2"]), 420, 300), shadow(420, G, 60),
        p(envelope(120, 80, C["lav2"]), 600, 320, 1, 8), p(coin(24), 610, 220)], bg=0)),
    # ---------------------------------------------------------------- investing
    ("/in/sip-calculator.html", "in-sip", u("in-sip", [
        shadow(260, G, 100), p(calendar(150, 150, mark=(0, 0), marks2=((1, 0), (2, 0), (3, 0)), band=C["ind"]), 230, 300, 1, -6), shadow(230, G, 60),
        p(coin_drop(3, 410, 130), 0, 0), p(jar(170, C["lav"], .5), 410, G), p(chart_card(170, 130, "line"), 610, 280, 1, 6), shadow(610, G, 50)], bg=2)),
    ("/in/step-up-sip-calculator.html", "in-step-up-sip", u("in-step-up-sip", [
        shadow(330, G, 160), p(stairs(5, 300, 180, C["vio2"], down=False), 330, G), p(coin(24), 220, 270), p(coin(24), 300, 230), p(coin(24), 380, 190),
        p(coin(24), 460, 150), p(arrow(110, C["coral"], -40, 16), 600, 170)], bg=5)),
    ("/in/lumpsum-calculator.html", "in-lumpsum", u("in-lumpsum", [
        shadow(260, G, 100), p(coin_stack(9, 56, 16, 18), 260, G), p(snowball_curve(300, 190), 520, 290), p(star(18, C["gold3"]), 650, 120)], bg=6)),
    ("/in/swp-calculator.html", "in-swp", u("in-swp", [
        shadow(290, G, 110), p(jar(210, C["vio2"], .75), 290, G), arc_arrow(470, 230, 60, C["coral"]), p(coin(22), 560, 330), p(coin(22), 610, 300),
        p(calendar(110, 110, mark=(2, 2)), 640, 210, .9, 8)], bg=1)),
    ("/in/cagr-calculator.html", "in-cagr", u("in-cagr", [
        shadow(320, G, 150), p(chart_card(280, 190, "line", "up", C["ind2"]), 320, 300), shadow(320, G, 120), p(magnifier(56), 530, 220, 1, -20),
        p(coin_stack(3), 640, G)], bg=3)),
    # ---------------------------------------------------------------- loans
    ("/in/emi-calculator.html", "in-emi", u("in-emi", [
        shadow(270, G, 110), p(calculator(140, 190), 250, 310, 1, -6), shadow(250, G, 70), p(calendar(150, 150, mark=(1, 2), band=C["vio"]), 440, 290, 1, 4),
        shadow(440, G, 60), p(stairs(4, 150, 110, C["lav"], down=True), 620, G)], bg=7)),
    ("/in/home-loan-eligibility-calculator.html", "in-home-loan-eligibility", u("in-home-loan-eligibility", [
        shadow(300, G, 130), p(house(220, roof=C["ind"]), 300, G), p(magnifier(60), 450, 220, 1, -20), p(doc(120, 160, check=True), 600, 320, 1, 8),
        shadow(600, G, 50)], bg=4)),
    ("/in/home-loan-prepayment-calculator.html", "in-home-loan-prepayment", u("in-home-loan-prepayment", [
        shadow(280, G, 120), p(apartment(150, 230), 250, G), p(coin_stack(4), 420, G), p(arrow(120, C["coral"], 60, 16), 540, 230),
        p(stairs(4, 150, 110, C["vio2"], down=True), 640, G)], bg=0)),
    ("/in/personal-loan-calculator.html", "in-personal-loan", u("in-personal-loan", [
        shadow(300, G, 120), p(wallet(190, 130), 300, 330), p(banknote(130, 64, C["vio2"]), 290, 250, 1, -12), p(banknote(120, 60, C["ind2"]), 330, 235, 1, 8),
        p(calendar(110, 110, mark=(3, 2)), 560, 290, 1, -6), shadow(560, G, 55), p(coin(22), 660, 210)], bg=6)),
    ("/in/education-loan-calculator.html", "in-education-loan", u("in-education-loan", [
        shadow(300, G, 120), p(books(180), 280, G), p(grad_cap(170), 280, 230, .9, -8), p(credit_card(130, 84, C["vio2"]), 500, 290, 1, 10),
        p(plane(1.0, C["lav"]), 640, 160)], bg=2)),
    ("/in/gold-loan-calculator.html", "in-gold-loan", u("in-gold-loan", [
        shadow(300, G, 140), p(bank(200), 300, G), p(ring(46), 480, 300), p(coin(30), 560, 320), p(coin(24), 620, 280), p(key_icon(), 640, 180, .8, 20)], bg=5)),
    ("/in/credit-card-interest-calculator.html", "in-credit-card-interest", u("in-credit-card-interest", [
        shadow(300, G, 120), p(credit_card(200, 128, C["ind"]), 300, 300, 1, -10), p(flame(110, C["coral"]), 450, 240), p(chain(3, C["lav"]), 580, 320),
        p(coin(20), 640, 200)], bg=1)),
    ("/in/50-30-20-budget-calculator.html", "in-50-30-20", u("in-50-30-20", [
        shadow(290, G, 100), p(pie(110, (.5, .3, .2), (C["ind"], C["vio2"], C["coral"])), 290, 260), p(wallet(150, 104), 490, 340, 1, 6),
        p(calendar(100, 100, mark=(0, 2)), 640, 260, 1, -6), shadow(640, G, 45)], bg=3)),
    ("/in/inflation-calculator.html", "in-inflation", u("in-inflation", [
        shadow(290, G, 120), p(basket(190), 290, G), p(balloon(46, C["coral"]), 450, 160), p(balloon(38, C["vio2"]), 520, 200),
        p(arrow(120, C["ind"], -60, 16), 620, 250), p(coin(20), 640, 340)], bg=7)),
    # ---------------------------------------------------------------- salary / jobs
    ("/in/salary-hike-calculator.html", "in-salary-hike", u("in-salary-hike", [
        shadow(290, G, 120), p(briefcase(170, 120, C["ind2"]), 270, G - 6), p(arrow(150, C["vio"], -55, 18), 430, 250), p(banknote(130, 64, C["lav"]), 560, 200, 1, -14),
        p(coin_stack(5), 640, G)], bg=4)),
    ("/in/leave-encashment-calculator.html", "in-leave-encashment", u("in-leave-encashment", [
        shadow(270, G, 110), p(suitcase(130, 160, C["vio2"]), 250, G - 6), p(calendar(150, 150, mark=(2, 1), marks2=((3, 1), (4, 1)), band=C["ind"]), 440, 290),
        shadow(440, G, 60), p(coin_stack(4), 620, G)], bg=0)),
    ("/in/esic-contribution-calculator.html", "in-esic", u("in-esic", [
        shadow(300, G, 120), p(shield(200, C["ind2"]), 280, 300), p(heart(34, C["coral"]), 280, 300), p(briefcase(130, 94), 480, G - 6),
        p(coin(22), 600, 300), p(coin(18), 640, 260)], bg=6)),
    ("/in/lpa/", "in-lpa-table", u("in-lpa-table", [
        shadow(300, G, 150), p(banknote(170, 86, C["ind2"]), 250, 300, 1, -6), p(banknote(170, 86, C["vio2"]), 290, 270, 1, 4),
        p(chart_card(190, 140, "bars", "up"), 520, 280, 1, 4), shadow(520, G, 80)], bg=2)),
    ("/in/salary/", "in-salary-table", u("in-salary-table", [
        shadow(300, G, 130), p(receipt(130, 200), 260, 300, 1, -6), p(wallet(150, 104), 440, 340, 1, 6), p(coin_stack(3), 580, G), p(coin_stack(6), 660, G)], bg=1)),
    # ---------------------------------------------------------------- home & property
    ("/in/land-area-converter.html", "in-land-area", u("in-land-area", [
        shadow(320, G, 160), p(map_card(280, 180), 320, 290, 1, -4), p(pin(100, C["coral"]), 360, 230), p(triangle_ruler(150), 580, 320, 1, 10)], bg=3)),
    ("/in/emi/", "in-emi-guides", u("in-emi-guides", [
        shadow(300, G, 140), p(building(100, 220, C["ind2"], seed=7), 230, G), p(house(150, roof=C["vio"]), 360, G),
        p(doc(130, 170, accent=C["sky"]), 560, 320, 1, 6), shadow(560, G, 55)], bg=5)),
    # ---------------------------------------------------------------- car
    ("/in/car-on-road-price-calculator.html", "in-car-on-road", u("in-car-on-road", [
        p(road(700), 400, G - 6), shadow(300, G, 140), p(car(250, C["vio2"]), 300, G - 20), p(tag(130, 80, C["coral"]), 480, 200, 1, 16),
        p(receipt(90, 130), 640, 280, 1, 8)], bg=7, ground=False)),
    ("/in/car-loan-calculator.html", "in-car-loan", u("in-car-loan", [
        shadow(300, G, 140), p(car(240, C["ind2"]), 300, G - 6), p(key_icon(), 500, 200, 1, -20), p(calendar(110, 110, mark=(1, 1)), 630, 300, 1, 6),
        shadow(630, G, 50)], bg=0)),
    ("/in/fuel-cost-calculator.html", "in-fuel-cost", u("in-fuel-cost", [
        shadow(270, G, 90), p(fuel_pump(210), 270, G), p(droplet(26, C["sky"]), 400, 230), p(droplet(18, C["sky"]), 440, 280), p(wallet(140, 96), 580, 340, 1, -6),
        p(coin(22), 650, 240)], bg=4)),
    # ---------------------------------------------------------------- everyday
    ("/in/rahu-kaal-today.html", "in-rahu-kaal", u("in-rahu-kaal", [
        shadow(320, G, 120), p(clock(110, hands=(-100, 30)), 320, 270), p(sun(44), 520, 150), p(moon(40, C["lav"]), 600, 280), p(star(16, C["gold3"]), 650, 170),
        p(star(12, C["white"]), 170, 140)], bg=6)),
    ("/in/gold-jewellery-price-calculator.html", "in-gold-jewellery", u("in-gold-jewellery", [
        shadow(300, G, 120), p(crown(170), 280, 260), p(ring(52), 420, 330), p(tag(120, 76, C["vio2"]), 570, 240, 1, 14), p(coin(22), 620, 340)], bg=2)),
    ("/in/split-bill-calculator.html", "in-split-bill", u("in-split-bill", [
        shadow(300, G, 120), p(pie(100, (.34, .33, .33), (C["ind"], C["vio2"], C["lav"])), 290, 260), p(receipt(100, 150), 480, 300, 1, -8), p(coin(20), 600, 260), p(coin(20), 650, 300), p(coin(20), 600, 340)], bg=5)),
    ("/in/unit-price-calculator.html", "in-unit-price", u("in-unit-price", [
        shadow(330, G, 150), p(scales(250, 8, 160), 330, G), p(jar(80, C["ind2"], .7), 255, 262, .9), p(jar(60, C["vio2"], .7), 405, 270, .9),
        p(tag(110, 70, C["coral"]), 610, 240, 1, -12)], bg=1)),
    ("/in/discount-calculator.html", "in-discount", u("in-discount", [
        shadow(290, G, 120), p(cart(220), 290, G), p(tag(140, 86, C["coral"]), 480, 210, 1, -18), p(gift(100, C["vio2"], C["lav2"]), 620, G - 6)], bg=3)),
    # ---------------------------------------------------------------- business & kids
    ("/in/presumptive-tax-calculator.html", "in-presumptive-tax", u("in-presumptive-tax", [
        shadow(300, G, 140), p(shop(230), 300, G), p(calculator(110, 150), 520, 320, 1, 6), shadow(520, G, 50), p(receipt(80, 120), 640, 290, 1, -8)], bg=7)),
    ("/in/maternity-benefit-calculator.html", "in-maternity-benefit", u("in-maternity-benefit", [
        shadow(300, G, 110), p(stroller(200), 300, G), p(heart(36, C["pink"]), 300, 150), p(calendar(130, 130, mark=(2, 3), band=C["pink"]), 520, 300, 1, -6),
        shadow(520, G, 55), p(coin(22), 640, 240)], bg=6)),
    # ---------------------------------------------------------------- exams & score tools
    ("/in/neet-score-calculator.html", "in-neet-score", u("in-neet-score", [
        shadow(290, G, 100), p(answer_card(170, 210), 270, 290, 1, -5), shadow(270, G, 80), p(stethoscope(), 470, 300, .9), p(atom(54), 620, 200)], bg=0)),
    ("/in/jee-main-score-calculator.html", "in-jee-main-score", u("in-jee-main-score", [
        shadow(290, G, 100), p(exam_sheet(170, 220), 270, 290, 1, 5), shadow(270, G, 80), p(compass_tool(), 450, 300), p(atom(56), 610, 230)], bg=4)),
    ("/in/nta-percentile-calculator.html", "in-nta-percentile", u("in-nta-percentile", [
        shadow(300, G, 140), p(chart_card(240, 170, "bars", "up", C["vio2"]), 300, 290), shadow(300, G, 100), p(target(70), 530, 230), p(dart(90), 570, 200, 1, -30),
        p(star(16, C["gold3"]), 650, 320)], bg=2)),
    ("/in/cuet-score-calculator.html", "in-cuet-score", u("in-cuet-score", [
        shadow(290, G, 110), p(books(190), 270, G), p(grad_cap(160), 270, 230, .9, 8), p(answer_card(140, 170, filled_seed=7), 500, 300, 1, 6), shadow(500, G, 55)], bg=5)),
    ("/in/cbse-cgpa-to-percentage-calculator.html", "in-cbse-cgpa", u("in-cbse-cgpa", [
        shadow(300, G, 140), p(scroll_diploma(220), 290, 280, 1, 5), p(star(22, C["gold"]), 420, 200), p(calculator(110, 150), 560, 320, 1, -6), shadow(560, G, 50)], bg=1)),
    ("/in/board-percentage-jee-rank-calculator.html", "in-board-percentage", u("in-board-percentage", [
        shadow(290, G, 110), p(pie(90, (.75, .25), (C["ind"], C["lav2"])), 260, 260), p(books(160), 450, G), p(mountain_flag(200), 620, G, .8)], bg=3)),
    ("exam:in/neet-ug", "in-neet-ug", u("in-neet-ug", [
        shadow(290, G, 110), p(exam_sheet(180, 240), 280, 280, 1, -4), shadow(280, G, 90), p(answer_card(150, 190, filled_seed=5), 450, 300, 1, 6),
        p(stethoscope(), 620, 290, .75)], bg=7)),
    ("exam:in/clat", "in-clat", u("in-clat", [
        shadow(300, G, 140), p(scales(240, -6, 160), 300, G), p(books(150), 520, G), p(answer_card(120, 150, filled_seed=9), 650, 300, .9, 8)], bg=0)),
]

