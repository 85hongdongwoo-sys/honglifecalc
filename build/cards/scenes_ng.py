"""나이지리아(/ng/) 계산기 카드 그림 (2026-12-23) — scenes_intl.py 와 같은 규칙: 글자·숫자·얼굴 없음, 남보라·보라 계열, 갈색·초록 없음, 장면마다 다르게.
python3 /tmp/ng_work/render_ng.py (card_images.json 은 다른 나라 담당도 쓰므로 쓰기 직전에 다시 읽어 합침)
나이지리아다운 새 소품(이 파일 안에만): 단포 승합차(라고스 시내버스, 노란 몸통 + 남색 띠), 아디레 무늬 천(쪽빛 홀치기 염색 무늬)."""
from lib import *
from scenes_intl import apartment, stroller, basket

SHEET = "/home/claude/redesign_shots/cards_sheet_ng.png"
COLS = 4
p = place
G = 392


def u(key, parts, **kw):
    return lambda: scene(key, parts, **kw)


def danfo(w=260):  # 라고스 단포 승합차 — 노란 몸통, 남색 띠, 창문 줄
    h = w * .42
    win = ''.join(f'<rect x="{-w * .42 + i * w * .17:.0f}" y="{-h - 30 + 12:.0f}" width="{w * .13:.0f}" height="{h * .32:.0f}" rx="5" fill="{C["lav2"]}"/>' for i in range(4))
    return (f'<rect x="{-w / 2:.0f}" y="{-h - 30:.0f}" width="{w:.0f}" height="{h:.0f}" rx="18" fill="{C["gold"]}"/>'
            f'<path d="M{w / 2 - 6:.0f} {-h - 22:.0f}q18 6 20 40v{h * .5:.0f}h-20z" fill="{C["gold2"]}"/>'
            + win +
            f'<rect x="{-w / 2:.0f}" y="{-h * .45 - 30:.0f}" width="{w:.0f}" height="12" fill="{C["ink2"]}"/>'
            f'<circle cx="{-w * .3:.0f}" cy="-30" r="26" fill="{C["ink"]}"/><circle cx="{w * .3:.0f}" cy="-30" r="26" fill="{C["ink"]}"/>'
            f'<circle cx="{-w * .3:.0f}" cy="-30" r="10" fill="{C["lav2"]}"/><circle cx="{w * .3:.0f}" cy="-30" r="10" fill="{C["lav2"]}"/>'
            f'<circle cx="{w / 2 + 8:.0f}" cy="{-h * .3 - 30:.0f}" r="8" fill="{C["paper"]}"/>')


def adire(w=200, h=130, col=None):  # 아디레 무늬 천 — 쪽빛 바탕에 흰 원·점 무늬
    col = col or C["ind"]
    dots = []
    for r_ in range(3):
        for c_ in range(4):
            x = -w / 2 + w * (c_ + .5) / 4
            y = -h / 2 + h * (r_ + .5) / 3
            dots.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{h * .1:.0f}" fill="none" stroke="{C["lav2"]}" stroke-width="4"/>'
                        f'<circle cx="{x:.0f}" cy="{y:.0f}" r="3" fill="{C["paper"]}"/>')
    return (f'<rect x="{-w / 2:.0f}" y="{-h / 2:.0f}" width="{w:.0f}" height="{h:.0f}" rx="8" fill="{col}"/>' + ''.join(dots)
            + f'<path d="M{-w / 2:.0f} {h / 2:.0f}q{w / 4:.0f} 16 {w / 2:.0f} 0t{w / 2:.0f} 0" fill="{col}"/>')


def coin_drop(n=3, x=0, y=0, gap=46):
    return ''.join(p(coin(20), x, y + i * gap) for i in range(n))


SCENES = [
    # ---------------------------------------------------------------- salary & PAYE
    ("/ng/paye-tax-calculator.html", "ng-paye", u("ng-paye", [
        shadow(300, G, 150), p(stairs(5, 240, 160, C["ind2"], down=False), 300, G), p(receipt(110, 160), 470, 300, 1, 6), shadow(470, G, 50),
        p(wallet(140, 96, C["vio2"]), 620, 340, 1, -4), p(coin(20), 640, 260)], bg=0)),
    ("/ng/pension-contribution-calculator.html", "ng-pension", u("ng-pension", [
        shadow(300, G, 120), p(shield(200, C["ind"]), 290, 300), p(jar(170, C["lav"], .65), 480, G), p(coin_drop(3, 480, 170, 40), 0, 0),
        p(hourglass(120, C["vio2"]), 630, 320), shadow(630, G, 45)], bg=3)),
    ("/ng/nhf-contribution-calculator.html", "ng-nhf", u("ng-nhf", [
        shadow(300, G, 140), p(house(210, roof=C["vio"]), 300, G), p(pie(70, (.025, .975)), 500, 280), shadow(500, G, 50),
        p(coin_stack(3), 640, G), p(calendar(100, 100, mark=(1, 2), band=C["ind2"]), 640, 230, .9, 6)], bg=5)),
    ("/ng/maternity-leave-pay-calculator.html", "ng-maternity", u("ng-maternity", [
        shadow(290, G, 120), p(stroller(200), 290, G), p(heart(34, C["pink"]), 290, 200), p(calendar(150, 150, mark=(1, 1), marks2=((1, 2), (1, 3), (2, 1)), band=C["vio"]), 520, 300, 1, 5),
        shadow(520, G, 60), p(banknote(110, 56, C["lav"]), 660, 330, 1, -10)], bg=6)),
    # ---------------------------------------------------------------- government programmes
    ("/ng/benefits/", "ng-benefits", u("ng-benefits", [
        shadow(300, G, 150), p(family(), 280, G), p(adire(190, 120), 520, 300, 1, -4), p(shield(110, C["vio2"]), 560, 250, .8), shadow(530, G, 70),
        p(heart(26, C["coral"]), 660, 170)], bg=2)),
    # ---------------------------------------------------------------- savings & retirement
    ("/ng/compound-interest-calculator.html", "ng-compound", u("ng-compound", [
        shadow(330, G, 170), p(snowball_curve(300, 180), 330, 300), p(coin(26), 560, 200), p(hourglass(120, C["ind2"]), 640, 320), shadow(640, G, 45)], bg=1)),
    ("/ng/savings-goal-calculator.html", "ng-savings-goal", u("ng-savings-goal", [
        shadow(290, G, 120), p(mountain_flag(260), 300, G), p(piggy(150, C["vio2"]), 540, 350), p(coin(20), 590, 250), p(coin(16), 630, 290)], bg=4)),
    ("/ng/emergency-fund-calculator.html", "ng-emergency", u("ng-emergency", [
        shadow(300, G, 120), p(umbrella(120, C["ind2"]), 290, 330), p(jar(150, C["lav"], .8), 290, G), p(lifebuoy(70), 520, 300), shadow(520, G, 55),
        p(cloud(130, C["lav2"]), 620, 150)], bg=7)),
    ("/ng/retirement-savings-calculator.html", "ng-retirement", u("ng-retirement", [
        shadow(300, G, 130), p(beach_chair(), 280, G), p(sun(44), 200, 140), p(coin_stack(6), 480, G), p(coin_stack(4), 560, G), p(hourglass(110, C["vio"]), 660, 330),
        shadow(660, G, 40)], bg=3)),
    # ---------------------------------------------------------------- loans & budget
    ("/ng/loan-amortization-calculator.html", "ng-loan", u("ng-loan", [
        shadow(300, G, 140), p(stairs(5, 230, 150, C["vio2"], down=True), 300, G), p(calendar(130, 130, mark=(0, 0), marks2=((0, 1), (0, 2), (0, 3)), band=C["ind"]), 520, 290, 1, -6),
        shadow(520, G, 55), p(credit_card(120, 76, C["ind2"]), 650, 330, 1, 10)], bg=0)),
    ("/ng/debt-payoff-calculator.html", "ng-debt", u("ng-debt", [
        shadow(300, G, 130), p(chain(4, C["lav"]), 280, 300, 1, -12), p(scissors(1.2), 430, 270, 1, 20), p(credit_card(150, 96, C["vio2"]), 590, 330, 1, 8),
        shadow(590, G, 60), p(star(16, C["gold3"]), 660, 170)], bg=5)),
    ("/ng/50-30-20-budget-calculator.html", "ng-budget", u("ng-budget", [
        shadow(300, G, 120), p(pie(100, (.5, .3, .2)), 290, 290), p(jar(130, C["ind2"], .5), 450, G, .75), p(jar(130, C["vio2"], .3), 550, G, .75), p(jar(130, C["lav"], .2), 650, G, .75)], bg=2)),
    ("/ng/inflation-calculator.html", "ng-inflation", u("ng-inflation", [
        shadow(300, G, 130), p(basket(200), 290, G), p(balloon(54, C["coral"]), 470, 170), p(arrow(120, C["vio"], -60, 16), 560, 250), p(tag(120, 78, C["lav2"]), 640, 330, 1, 12),
        shadow(640, G, 45)], bg=6)),
    # ---------------------------------------------------------------- housing & car
    ("/ng/rent-vs-buy-calculator.html", "ng-rent-vs-buy", u("ng-rent-vs-buy", [
        shadow(250, G, 110), p(apartment(150, 230), 230, G), shadow(560, G, 120), p(house(190, roof=C["ind2"]), 560, G), p(scales(160, -6, 110), 400, G, .9)], bg=4)),
    ("/ng/fuel-cost-calculator.html", "ng-fuel", u("ng-fuel", [
        shadow(330, G, 180), p(danfo(280), 330, G), p(fuel_pump(170), 600, G), p(droplet(22, C["ind2"]), 660, 170), p(coin(18), 560, 170)], bg=1)),
]
