"""뉴질랜드(/nz/) 계산기 카드 그림 (2026-12-23) — scenes_intl.py 와 같은 규칙: 글자·숫자·얼굴 없음, 남보라·보라 계열, 갈색·초록 없음, 장면마다 다르게.
뉴질랜드다운 소품: 눈 덮인 뾰족한 산줄기(서던 알프스 느낌) — 이 파일 안에만 둠(라벤더·보라 색으로만).
python3 /tmp/nz_work/render_nz.py   (card_images.json 은 다른 나라 담당도 쓰므로 쓰기 직전에 다시 읽어 합칠 것)"""
from lib import *
from scenes_br import key_icon
from scenes_intl import seal, apartment, cash_register, stroller, truck

SHEET = "/home/claude/redesign_shots/cards_sheet_nz.png"
COLS = 5
p = place
G = 392


def u(key, parts, **kw):
    return lambda: scene(key, parts, **kw)


def alps(w=520, col=None, op=.6, snow=True):  # jagged snow-capped range (backdrop)
    col = col or C["lav"]
    pts = [(-.5, 0), (-.38, -.22), (-.3, -.14), (-.18, -.34), (-.08, -.18), (.02, -.28), (.14, -.12), (.26, -.3), (.38, -.16), (.5, 0)]
    d = 'M' + 'L'.join('%.0f %.0f' % (x * w, y * w) for x, y in pts) + 'z'
    out = f'<path d="{d}" fill="{col}" opacity="{op}"/>'
    if snow:
        for px, py in ((-.18, -.34), (.26, -.3), (.02, -.28)):
            x, y = px * w, py * w
            s = w * .045
            out += f'<path d="M{x:.0f} {y:.0f}L{x - s:.0f} {y + s * 1.1:.0f}L{x - s * .3:.0f} {y + s * .8:.0f}L{x + s * .2:.0f} {y + s * 1.1:.0f}L{x + s:.0f} {y + s * 1.05:.0f}z" fill="#ffffff" opacity=".9"/>'
    return out


def koru(r=60, col=None, op=.8, w=10):  # unfurling fern-frond spiral (outline only)
    col = col or C["vio2"]
    d = (f'M{-r * .1:.0f} {r * 1.4:.0f}C{-r * .1:.0f} {r * .6:.0f} {-r:.0f} {r * .3:.0f} {-r:.0f} {-r * .2:.0f}'
         f'C{-r:.0f} {-r * .8:.0f} {-r * .2:.0f} {-r:.0f} {r * .3:.0f} {-r * .8:.0f}'
         f'C{r * .8:.0f} {-r * .55:.0f} {r * .7:.0f} {r * .1:.0f} {r * .25:.0f} {r * .15:.0f}'
         f'C{-r * .1:.0f} {r * .2:.0f} {-r * .25:.0f} {-r * .15:.0f} {0:.0f} {-r * .3:.0f}')
    return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" opacity="{op}"/>'


def plus_sign(x, y, s=22, col=None):
    col = col or C["coral2"]
    return f'<path d="M{x - s} {y}h{2 * s}M{x} {y - s}v{2 * s}" stroke="{col}" stroke-width="12" stroke-linecap="round"/>'


def minus_sign(x, y, s=22, col=None):
    col = col or C["sky2"]
    return f'<path d="M{x - s} {y}h{2 * s}" stroke="{col}" stroke-width="12" stroke-linecap="round"/>'


def pct_mark(x, y, s=26, col=None):  # % sign drawn with shapes (not text)
    col = col or C["vio"]
    return (f'<circle cx="{x - s * .6}" cy="{y - s * .6}" r="{s * .3}" fill="none" stroke="{col}" stroke-width="7"/>'
            f'<circle cx="{x + s * .6}" cy="{y + s * .6}" r="{s * .3}" fill="none" stroke="{col}" stroke-width="7"/>'
            f'<path d="M{x + s * .8} {y - s * .9}L{x - s * .8} {y + s * .9}" stroke="{col}" stroke-width="7" stroke-linecap="round"/>')


def odometer(w=180, col=None):  # dashboard gauge for distance-based charges
    col = col or C["ind"]
    r = w / 2
    return (f'<path d="M{-r} 0A{r} {r} 0 0 1 {r} 0z" fill="{C["paper"]}" stroke="{col}" stroke-width="8"/>'
            + ''.join(f'<path d="M0 0M{(r - 12) * c:.0f} {-(r - 12) * s:.0f}L{(r - 26) * c:.0f} {-(r - 26) * s:.0f}" stroke="{C["lav"]}" stroke-width="6" stroke-linecap="round"/>'
                      for c, s in ((-0.94, .34), (-.64, .77), (0, 1), (.64, .77), (.94, .34)))
            + f'<path d="M0 0L{r * .55:.0f} {-r * .5:.0f}" stroke="{C["coral2"]}" stroke-width="9" stroke-linecap="round"/><circle r="12" fill="{col}"/>')


SCENES = [
    # ---------------------------------------------------------------- pay & work
    ("/nz/take-home-pay-calculator.html", "nz-take-home-pay", u("nz-take-home-pay", [
        p(alps(560, C["lav2"], .75), 400, G - 6),
        shadow(290, G, 110), p(doc(150, 200, 5, accent=C["ind2"], check=True), 290, 290, 1, -5),
        shadow(510, G, 90), p(wallet(160, 110, C["ind"]), 510, 330, 1, 4), p(banknote(120, 62, C["vio2"]), 500, 240, .9, 10),
        p(coin(22), 640, 230), p(coin(18), 660, 290)], bg=4)),
    ("/nz/minimum-wage-calculator.html", "nz-minimum-wage", u("nz-minimum-wage", [
        shadow(280, G, 100), p(clock(90, C["ind"]), 280, 290), p(arrow(140, C["coral2"], -50, 16), 430, 230),
        shadow(580, G, 90), p(banknote(130, 66, C["lav"]), 580, 360, 1, -4), p(banknote(130, 66, C["vio2"]), 586, 328, 1, 4), p(coin(20), 680, 240)], bg=6)),
    ("/nz/holiday-pay-calculator.html", "nz-holiday-pay", u("nz-holiday-pay", [
        p(sun(46), 640, 105), shadow(260, G, 120), p(parasol(150), 260, G), p(suitcase(110, 140, C["ind2"]), 360, 330, 1, 4),
        shadow(560, G, 80), p(envelope(140, 92, C["vio2"]), 560, 340, 1, -6), p(coin(24), 570, 260)], bg=1)),
    ("/nz/public-holiday-pay-calculator.html", "nz-public-holiday-pay", u("nz-public-holiday-pay", [
        shadow(280, G, 90), p(calendar(170, 170, mark=(2, 3), band=C["coral"]), 280, 290, 1, -4), shadow(280, G, 70),
        p(star(26, C["gold"]), 300, 180), shadow(500, G, 80), p(briefcase(150, 108, C["ind"]), 500, 345),
        plus_sign(640, 200, 22, C["vio"]), p(coin(20), 650, 300)], bg=5)),
    # ---------------------------------------------------------------- tax
    ("/nz/gst-calculator.html", "nz-gst", u("nz-gst", [
        shadow(300, G, 130), p(cash_register(220), 300, G), p(tag(120, 78, C["vio2"]), 480, 210, 1, 14),
        p(receipt(100, 150), 610, 310, 1, -8), shadow(610, G, 50), plus_sign(470, 330, 18), minus_sign(530, 330, 18)], bg=2)),
    # ---------------------------------------------------------------- benefits / family
    ("/nz/benefits/", "nz-benefits", u("nz-benefits", [
        p(alps(480, C["lav2"], .6, snow=False), 420, G - 6),
        shadow(290, G, 140), p(family(C["vio2"]), 290, G), p(heart(34, C["coral"]), 480, 190),
        shadow(560, G, 70), p(doc(110, 140, 4, accent=C["ind"]), 560, 320, 1, 6), p(seal(26), 590, 360)], bg=7)),
    ("/nz/paid-parental-leave-calculator.html", "nz-paid-parental-leave", u("nz-paid-parental-leave", [
        shadow(290, G, 120), p(stroller(200), 290, G), p(heart(26, C["pink"]), 300, 170),
        p(calendar(130, 130, mark=(1, 1), marks2=((2, 1), (3, 1), (1, 2), (2, 2)), band=C["vio2"]), 520, 290, 1, 5), shadow(520, G, 60),
        p(coin(22), 650, 230), p(coin(18), 670, 290)], bg=3)),
    # ---------------------------------------------------------------- savings & KiwiSaver
    ("/nz/kiwisaver-calculator.html", "nz-kiwisaver", u("nz-kiwisaver", [
        p(alps(600, C["lav"], .5), 420, G - 6),
        shadow(330, G, 110), p(piggy(190, C["vio2"]), 330, 320), p(coin(22), 340, 200),
        p(chart_card(170, 130, "line", "up", C["ind2"]), 570, 300, 1, 5), shadow(570, G, 70)], bg=0)),
    ("/nz/retirement-savings-calculator.html", "nz-retirement-savings", u("nz-retirement-savings", [
        p(sun(40), 180, 110), shadow(320, G, 110), p(hourglass(170, C["ind2"]), 320, 300),
        shadow(540, G, 100), p(bank(200), 540, G), p(coin(20), 660, 180), sparkle(450, 140, 12, C["gold"])], bg=2)),
    ("/nz/savings-goal-calculator.html", "nz-savings-goal", u("nz-savings-goal", [
        shadow(290, G, 100), p(target(95), 290, 290), p(dart(130), 330, 260, 1, -30),
        p(ladder(200), 520, G), p(jar(130, C["ind2"], .45), 640, G), p(coin(18), 640, 230)], bg=5)),
    ("/nz/emergency-fund-calculator.html", "nz-emergency-fund", u("nz-emergency-fund", [
        p(cloud(170, C["lav"]), 330, 130), p(droplet(10), 290, 200), p(droplet(11), 350, 220), p(droplet(9), 400, 195),
        shadow(340, G, 110), p(shield(170, C["vio2"]), 340, 320), shadow(560, G, 80), p(piggy(150, C["ind2"]), 560, 335), p(bolt(80, C["gold"]), 470, 190, .8, 10)], bg=6)),
    ("/nz/compound-interest-calculator.html", "nz-compound-interest", u("nz-compound-interest", [
        p(snowball_curve(340, 200), 400, 300), p(coin(26), 620, 170), p(coin(20), 660, 120), sparkle(200, 140, 14, C["gold"]),
        p(calendar(90, 90, mark=(4, 1), band=C["ind2"]), 170, 320, .9, -6)], bg=1)),
    # ---------------------------------------------------------------- home & loans
    ("/nz/rent-vs-buy-calculator.html", "nz-rent-vs-buy", u("nz-rent-vs-buy", [
        p(alps(560, C["lav2"], .7), 400, G - 6),
        shadow(270, G, 100), p(apartment(120, 190), 270, G), shadow(520, G, 120), p(house(190, roof=C["vio"]), 520, G),
        p(key_icon(), 680, 180, .8, 25), p(arrow(90, C["coral2"], 0, 14), 395, 230)], bg=4)),
    ("/nz/loan-amortization-calculator.html", "nz-loan-amortization", u("nz-loan-amortization", [
        shadow(300, G, 120), p(house(170, roof=C["ind"]), 300, G), p(stairs(5, 220, 150, C["lav"], down=True), 560, G),
        p(calendar(100, 100, mark=(0, 0), marks2=((1, 0), (2, 0)), band=C["vio2"]), 640, 160, .9, 8), p(coin(18), 450, 200)], bg=7)),
    # ---------------------------------------------------------------- debt & budget
    ("/nz/debt-payoff-calculator.html", "nz-debt-payoff", u("nz-debt-payoff", [
        shadow(300, G, 110), p(credit_card(180, 114, C["ind"]), 300, 300, 1, -12), p(scissors(1.1), 450, 250, 1, 20),
        p(chart_card(170, 130, "bars", "down", C["vio2"]), 610, 310, 1, 5), shadow(610, G, 70)], bg=3)),
    ("/nz/50-30-20-budget-calculator.html", "nz-50-30-20-budget", u("nz-50-30-20-budget", [
        shadow(250, G, 80), p(jar(150, C["ind"], .7), 250, G), shadow(400, G, 70), p(jar(130, C["coral"], .5), 400, G),
        shadow(540, G, 60), p(jar(110, C["sky2"], .35), 540, G), p(phone(90, 160), 670, 300, .9, 10)], bg=0)),
    ("/nz/inflation-calculator.html", "nz-inflation", u("nz-inflation", [
        shadow(300, G, 130), p(cart(220), 300, G - 4), p(balloon(42, C["vio2"]), 470, 160), p(balloon(32, C["lav"]), 530, 200),
        p(chart_card(160, 120, "line", "up", C["coral2"]), 630, 320, 1, -5), shadow(630, G, 60)], bg=5)),
    # ---------------------------------------------------------------- cars
    ("/nz/fuel-cost-calculator.html", "nz-fuel-cost", u("nz-fuel-cost", [
        p(alps(700, C["lav"], .55), 400, 382), p(road(760), 400, 400), p(fuel_pump(180), 220, 372),
        p(car(220, C["ind2"]), 470, 340), p(map_card(150, 96), 660, 150, .9, 6)], bg=2, ground=False)),
    ("/nz/road-user-charges-calculator.html", "nz-road-user-charges", u("nz-road-user-charges", [
        p(road(760), 400, 400), p(truck(250), 280, 345), p(odometer(170, C["vio"]), 560, 250),
        p(plug(110), 650, 340, .9, -10), p(receipt(80, 120), 690, 180, .8, 10)], bg=6, ground=False)),
    # ---------------------------------------------------------------- exams (NCEA)
    ("exam:nz/ncea-l2-calculus-91262", "nz-exam-ncea-calculus", u("nz-exam-ncea-calculus", [
        shadow(290, G, 120), p(lined_paper(200, 240, squiggle=True), 290, 280, 1, -4), p(pencil(170), 300, 290, .8, 35),
        p(triangle_ruler(150), 520, 330, 1, 8), p(chart_card(150, 110, "line", "up", C["vio2"]), 640, 180, .9, 6),
        p(calculator(90, 120), 660, 340, .8, 8)], bg=3)),
    ("exam:nz/ncea-rank-score", "nz-exam-ncea-rank", u("nz-exam-ncea-rank", [
        p(alps(520, C["lav2"], .7), 420, G - 6),
        shadow(280, G, 110), p(books(190), 280, G), p(grad_cap(160), 280, 250, 1, 8),
        p(scroll_diploma(180), 540, 310, 1, -6), shadow(540, G, 70), p(star(22, C["gold"]), 650, 170), p(star(16, C["gold"]), 690, 215)], bg=1)),
]
