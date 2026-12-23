"""남아공(/za/) 계산기 카드 그림 (2026-12-23) — scenes_intl.py 와 같은 규칙: 글자·숫자·얼굴 없음, 남보라·보라 계열, 갈색·초록 없음, 장면마다 다르게.
남아공다운 소품: 꼭대기가 평평한 산(테이블 마운틴) 윤곽 — 이 파일 안에만 둠.
python3 /tmp/za_work/render_za.py   (card_images.json 은 다른 나라 담당도 쓰므로 쓰기 직전에 다시 읽어 합칠 것)"""
from lib import *
from scenes_br import key_icon
from scenes_intl import seal, basket, apartment, cup

SHEET = "/home/claude/redesign_shots/cards_sheet_za.png"
COLS = 5
p = place
G = 392


def u(key, parts, **kw):
    return lambda: scene(key, parts, **kw)


def flat_mountain(w=420, col=None, op=.55):  # flat-topped mountain silhouette (backdrop)
    col = col or C["lav"]
    return (f'<path d="M{-w/2} 0L{-w*.36:.0f} {-w*.2:.0f}L{-w*.22:.0f} {-w*.27:.0f}H{w*.2:.0f}L{w*.3:.0f} {-w*.2:.0f}L{w*.38:.0f} {-w*.24:.0f}L{w/2} 0z" '
            f'fill="{col}" opacity="{op}"/>')


def plus_sign(x, y, s=22, col=None):
    col = col or C["coral2"]
    return f'<path d="M{x - s} {y}h{2 * s}M{x} {y - s}v{2 * s}" stroke="{col}" stroke-width="12" stroke-linecap="round"/>'


def minus_sign(x, y, s=22, col=None):
    col = col or C["sky2"]
    return f'<path d="M{x - s} {y}h{2 * s}" stroke="{col}" stroke-width="12" stroke-linecap="round"/>'


SCENES = [
    # ---------------------------------------------------------------- salary & work
    ("/za/take-home-pay-calculator.html", "za-take-home-pay", u("za-take-home-pay", [
        p(flat_mountain(520, C["lav2"], .7), 400, G - 6),
        shadow(300, G, 100), p(receipt(140, 210), 300, 280, 1, -6), shadow(500, G, 100), p(wallet(170, 116, C["vio"]), 500, 330),
        p(banknote(110, 58, C["ind2"]), 520, 225, .9, -14), p(coin(24), 640, 210), p(coin(18), 670, 260)], bg=0)),
    ("/za/minimum-wage-calculator.html", "za-minimum-wage", u("za-minimum-wage", [
        shadow(270, G, 110), p(time_clock(180), 270, 320), p(arrow(130, C["vio"], -55, 16), 450, 230),
        shadow(560, G, 80), p(banknote(130, 66, C["lav"]), 560, 360, 1, -4), p(banknote(130, 66, C["ind2"]), 566, 330, 1, 3),
        p(calendar(100, 100, mark=(0, 0), band=C["coral"]), 650, 200, .9, 8)], bg=2)),
    ("/za/overtime-calculator.html", "za-overtime", u("za-overtime", [
        shadow(300, G, 110), p(stopwatch(95), 300, 270),
        p(calendar(150, 150, mark=(6, 0), marks2=((6, 1), (6, 2)), band=C["vio2"]), 520, 300, 1, 5), shadow(520, G, 70),
        plus_sign(660, 140), p(coin(22), 180, 160)], bg=5)),
    ("/za/leave-pay-calculator.html", "za-leave-pay", u("za-leave-pay", [
        p(sun(40), 660, 100), shadow(280, G, 90), p(suitcase(130, 160, C["ind2"]), 280, 315),
        p(calendar(140, 140, mark=(1, 1), marks2=((2, 1), (3, 1), (4, 1)), band=C["sky2"]), 470, 290, 1, -5), shadow(470, G, 60),
        p(envelope(120, 80, C["lav2"]), 630, 340, 1, 8), p(coin(20), 630, 270)], bg=3)),
    ("/za/severance-pay-calculator.html", "za-severance-pay", u("za-severance-pay", [
        shadow(290, G, 120), p(box(190, C["vio2"]), 290, G - 4), p(cup(80), 250, 250, .8), p(doc(90, 120, 3), 330, 230, .9, 10),
        p(stairs(5, 200, 150, C["lav"], down=False), 540, G), p(coin(20), 470, 270), p(coin(20), 520, 235), p(coin(20), 570, 200), p(coin(20), 620, 165)], bg=7)),
    # ---------------------------------------------------------------- tax & property
    ("/za/vat-calculator.html", "za-vat", u("za-vat", [
        shadow(300, G, 120), p(basket(200), 300, 360), p(tag(130, 84, C["ind2"]), 450, 200, 1, -16),
        p(receipt(100, 150), 600, 300, 1, 8), shadow(600, G, 50), plus_sign(180, 150, 18), minus_sign(240, 150, 18)], bg=1)),
    ("/za/transfer-duty-calculator.html", "za-transfer-duty", u("za-transfer-duty", [
        p(flat_mountain(460, C["lav"], .45), 330, G - 6),
        shadow(280, G, 120), p(house(200, roof=C["vio"]), 280, G), p(key_icon(), 450, 200, .9, 20),
        p(doc(120, 160, accent=C["ind2"]), 590, 310, 1, 6), p(seal(26), 625, 350), shadow(590, G, 50)], bg=4)),
    ("/za/rent-vs-buy-calculator.html", "za-rent-vs-buy", u("za-rent-vs-buy", [
        shadow(400, G, 160), p(scales(300, 7, 170), 400, G), p(house(100, roof=C["ind"]), 310, 240, .9), p(apartment(70, 110), 490, 260, .9),
        p(key_icon(), 650, 160, .7, -20), p(coin(18), 170, 200)], bg=6)),
    # ---------------------------------------------------------------- savings & investing
    ("/za/retirement-savings-calculator.html", "za-retirement-savings", u("za-retirement-savings", [
        p(flat_mountain(500, C["lav2"], .75), 420, G - 6), p(sun(42), 200, 120),
        shadow(320, G, 100), p(beach_chair(), 320, G, 1.2), shadow(530, G, 90), p(piggy(170, C["ind2"]), 530, 320), p(coin(22), 560, 200)], bg=3)),
    ("/za/savings-goal-calculator.html", "za-savings-goal", u("za-savings-goal", [
        shadow(300, G, 140), p(mountain_flag(300), 300, G), shadow(560, G, 80), p(jar(170, C["vio2"], .5), 560, G),
        p(coin(20), 540, 190), p(coin(16), 590, 160), sparkle(680, 110, 14, C["gold"])], bg=0)),
    ("/za/emergency-fund-calculator.html", "za-emergency-fund", u("za-emergency-fund", [
        p(umbrella(150, C["vio"]), 360, 190), shadow(360, G, 110), p(jar(170, C["gold"], .6), 360, G),
        p(droplet(11), 160, 130), p(droplet(10), 210, 190), p(droplet(11), 590, 120), p(droplet(9), 650, 180),
        p(lifebuoy(60), 600, 330)], bg=5)),
    ("/za/compound-interest-calculator.html", "za-compound-interest", u("za-compound-interest", [
        shadow(270, G, 110), p(coin_tree(240), 270, G), p(snowball_curve(280, 180), 540, 330), p(calendar(90, 90, mark=(3, 2)), 660, 140, .9, 8)], bg=2)),
    # ---------------------------------------------------------------- debt & budget
    ("/za/50-30-20-budget-calculator.html", "za-50-30-20-budget", u("za-50-30-20-budget", [
        shadow(280, G, 110), p(pie(110, (.5, .3, .2), [C["ind"], C["coral"], C["sky2"]]), 280, 250),
        p(coin_stack(7), 470, G), p(coin_stack(4), 560, G), p(coin_stack(3), 650, G), p(wallet(110, 76, C["vio2"]), 640, 210, .9, 10)], bg=1)),
    ("/za/debt-payoff-calculator.html", "za-debt-payoff", u("za-debt-payoff", [
        p(credit_card(190, 120, C["vio"]), 290, 240, 1, 10), p(chain(3), 250, 360, .9), p(chain(2), 470, 360, .9),
        p(stairs(4, 170, 130, C["lav"], down=True), 620, G), p(arrow(100, C["coral"], 50, 14), 520, 190)], bg=6)),
    ("/za/loan-amortization-calculator.html", "za-loan-amortization", u("za-loan-amortization", [
        shadow(260, G, 100), p(calendar(170, 170, mark=(0, 0), marks2=((1, 0), (2, 0), (3, 0), (4, 0)), band=C["ind"]), 260, 290, 1, -5), shadow(260, G, 70),
        p(chart_card(200, 150, "bars", "down", C["vio2"]), 500, 300, 1, 4), shadow(500, G, 80), p(calculator(100, 140), 660, 320, .9, 8)], bg=7)),
    ("/za/inflation-calculator.html", "za-inflation", u("za-inflation", [
        shadow(290, G, 130), p(shop(220), 290, G), p(balloon(46, C["vio2"]), 480, 170), p(balloon(36, C["coral"]), 550, 215),
        p(tag(110, 70, C["ind2"]), 650, 320, 1, 12), p(arrow(100, C["vio"], -60, 14), 660, 190)], bg=4)),
    # ---------------------------------------------------------------- cars
    ("/za/fuel-cost-calculator.html", "za-fuel-cost", u("za-fuel-cost", [
        p(flat_mountain(560, C["lav"], .5), 400, 382), p(road(760), 400, 400), p(car(230, C["vio"]), 300, 340),
        p(fuel_pump(200), 590, 372), p(droplet(16, C["sky"]), 470, 170), p(sun(36), 160, 110)], bg=3, ground=False)),
    # ---------------------------------------------------------------- grants
    ("/za/benefits/", "za-benefits", u("za-benefits", [
        shadow(300, G, 150), p(family(), 300, G), p(shield(150, C["ind2"]), 530, 290), shadow(530, G, 60),
        p(envelope(110, 72, C["lav2"]), 660, 340, 1, 8), p(heart(28, C["coral"]), 650, 170)], bg=2)),
    # ---------------------------------------------------------------- exams (NSC / matric)
    ("exam:za/nsc", "za-exam-nsc", u("za-exam-nsc", [
        p(flat_mountain(480, C["lav2"], .7), 420, G - 6),
        shadow(280, G, 110), p(books(200), 280, G), p(grad_cap(170), 280, 250, 1, -8),
        p(exam_sheet(130, 170), 520, 300, 1, 6), shadow(520, G, 60), p(pencil(150), 650, 300, .8, -30)], bg=1)),
]
