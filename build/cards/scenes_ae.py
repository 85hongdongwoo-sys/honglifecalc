"""United Arab Emirates (/ae/) — tool card pictures (2026-12-24). Same rules: no text, no numbers, no faces, indigo/violet palette,
no brown and no green, every scene different. Render: python3 /tmp/ae_work/render_ae.py [--write] (card_images.json is re-read right before writing).
No piggy bank (savings jar instead, as for Saudi Arabia and Egypt). New UAE motifs (only in this file):
Burj Khalifa (stepped needle tower), Burj Al Arab (sail-shaped hotel), Dubai Frame (tall picture-frame tower with a bridge on top),
Museum of the Future (lattice torus), a dhow with a lateen sail on the Creek, a falcon in flight, a wind tower (barjeel),
the lattice dome of Louvre Abu Dhabi, and lavender desert dunes."""
from lib import *
from scenes_intl import cash_register, stroller, seal
from scenes_br import key_icon

SHEET = "/home/claude/redesign_shots/cards_sheet_ae.png"
COLS = 5
p = place
G = 392


def u(key, parts, **kw):
    return lambda: scene(key, parts, **kw)


def burj_khalifa(h=320, col=None):  # 부르즈 할리파 — 계단처럼 좁아지는 세 갈래 몸통 + 긴 바늘 첨탑
    col = col or C["ind2"]
    w = h * .2
    s = []
    tiers = ((1.0, .0, .34), (.82, .34, .52), (.62, .52, .68), (.44, .68, .8), (.26, .8, .88))
    for i, (sc, y0, y1) in enumerate(tiers):
        ww = w * sc
        c = col if i % 2 == 0 else C["ind"]
        s.append(f'<path d="M{-ww / 2:.0f} {-h * y0:.0f}L{-ww * .42:.0f} {-h * y1:.0f}H{ww * .42:.0f}L{ww / 2:.0f} {-h * y0:.0f}z" fill="{c}"/>')
    s.append(f'<path d="M{-w * .06:.0f} {-h * .88:.0f}L0 {-h * 1.08:.0f}L{w * .06:.0f} {-h * .88:.0f}z" fill="{C["ind"]}"/>')
    s.append(f'<path d="M0 {-h * .05:.0f}V{-h * .86:.0f}" stroke="{C["lav2"]}" stroke-width="3" opacity=".7"/>')
    s.append("".join(f'<path d="M{-w * .3:.0f} {-h * (.08 + i * .1):.0f}H{w * .3:.0f}" stroke="{C["lav2"]}" stroke-width="2.5" opacity=".55"/>' for i in range(7)))
    return "".join(s)


def burj_al_arab(h=250, col=None):  # 부르즈 알 아랍 — 돛 모양 (곧은 기둥 + 휘어진 돛면 + 위쪽 꼬챙이)
    col = col or C["lav2"]
    w = h * .55
    return (f'<path d="M{-w * .32:.0f} 0V{-h * .92:.0f}Q{w * .55:.0f} {-h * .7:.0f} {w * .45:.0f} 0z" fill="{col}"/>'
            f'<path d="M{-w * .32:.0f} {-h * .92:.0f}Q{w * .5:.0f} {-h * .68:.0f} {w * .38:.0f} 0" stroke="{C["ind2"]}" stroke-width="6" fill="none"/>'
            + "".join(f'<path d="M{-w * .3:.0f} {-h * (.12 + i * .13):.0f}Q{w * .1:.0f} {-h * (.1 + i * .12):.0f} {w * (.42 - i * .015):.0f} {-h * (.06 + i * .1):.0f}" stroke="{C["white"]}" stroke-width="2.5" fill="none" opacity=".7"/>' for i in range(6))
            + f'<rect x="{-w * .4:.0f}" y="{-h * 1.02:.0f}" width="{w * .16:.0f}" height="{h * 1.02:.0f}" rx="4" fill="{C["ind"]}"/>'
            f'<path d="M{-w * .32:.0f} {-h * 1.02:.0f}V{-h * 1.14:.0f}" stroke="{C["ink"]}" stroke-width="4"/>'
            f'<ellipse cx="{w * .25:.0f}" cy="{-h * .5:.0f}" rx="{w * .16:.0f}" ry="7" fill="{C["coral"]}"/>')


def dubai_frame(h=260, col=None):  # 두바이 프레임 — 키 큰 두 기둥 + 위 다리, 가운데가 빈 사진틀
    col = col or C["gold3"]
    w = h * .52
    t = w * .2
    return (f'<path d="M{-w / 2:.0f} 0V{-h:.0f}H{w / 2:.0f}V0H{w / 2 - t:.0f}V{-h + t:.0f}H{-w / 2 + t:.0f}V0z" fill="{col}"/>'
            f'<path d="M{-w / 2 + t * .3:.0f} {-h * .08:.0f}V{-h * .92:.0f}M{w / 2 - t * .3:.0f} {-h * .08:.0f}V{-h * .92:.0f}" stroke="{C["gold"]}" stroke-width="5" opacity=".8"/>'
            f'<rect x="{-w / 2 + t:.0f}" y="{-h + t:.0f}" width="{w - 2 * t:.0f}" height="{h - t:.0f}" fill="{C["sky"]}" opacity=".22"/>'
            f'<rect x="{-w * .55:.0f}" y="-10" width="{w * 1.1:.0f}" height="10" rx="3" fill="{C["ind2"]}"/>')


def museum_future(r=110, col=None):  # 미래 박물관 — 비스듬히 선 타원 고리(가운데가 크게 빈 모양) + 격자 무늬 + 받침
    col = col or C["lav"]
    t = r * .34
    s = f'<g transform="rotate(-8)"><ellipse rx="{r - t / 2:.0f}" ry="{r * .8 - t / 2:.0f}" fill="none" stroke="{col}" stroke-width="{t:.0f}"/>'
    s += f'<ellipse rx="{r - t / 2:.0f}" ry="{r * .8 - t / 2:.0f}" fill="none" stroke="{C["vio2"]}" stroke-width="3" stroke-dasharray="10 16" opacity=".7"/>'
    s += f'<ellipse rx="{r:.0f}" ry="{r * .8:.0f}" fill="none" stroke="{C["ind2"]}" stroke-width="3" opacity=".6"/>'
    s += f'<ellipse rx="{r - t:.0f}" ry="{r * .8 - t:.0f}" fill="{C["pale"]}" opacity=".6"/></g>'
    s += f'<rect x="{-r * .6:.0f}" y="{r * .72:.0f}" width="{r * 1.2:.0f}" height="{r * .14:.0f}" rx="4" fill="{C["ind2"]}"/>'
    return s


def dhow(h=200, sail=None):  # 다우 배 — 앞이 높이 들린 선체(남색) + 비스듬한 활대에 매단 큰 삼각 돛
    sail = sail or C["paper"]
    w = h * 1.05
    return (f'<path d="M{-w / 2:.0f} {-h * .2:.0f}L{-w * .35:.0f} 0H{w * .3:.0f}Q{w * .48:.0f} {-h * .1:.0f} {w * .55:.0f} {-h * .32:.0f}Q{w * .2:.0f} {-h * .16:.0f} {-w / 2:.0f} {-h * .2:.0f}z" fill="{C["ind"]}"/>'
            f'<path d="M{-w * .4:.0f} {-h * .1:.0f}H{w * .35:.0f}" stroke="{C["lav"]}" stroke-width="4"/>'
            f'<path d="M0 {-h * .18:.0f}V{-h * .7:.0f}" stroke="{C["ink"]}" stroke-width="6" stroke-linecap="round"/>'
            f'<path d="M{-w * .42:.0f} {-h * .45:.0f}L{w * .3:.0f} {-h * 1.0:.0f}L{w * .12:.0f} {-h * .22:.0f}z" fill="{sail}"/>'
            f'<path d="M{-w * .42:.0f} {-h * .45:.0f}L{w * .3:.0f} {-h * 1.0:.0f}" stroke="{C["ink2"]}" stroke-width="5" stroke-linecap="round"/>')


def water(w=760):  # 바다·크릭 물결 띠
    return (f'<path d="M{-w / 2} -12Q{-w * .25:.0f} -26 0 -14T{w / 2} -16V28H{-w / 2}z" fill="{C["sky"]}" opacity=".7"/>'
            + "".join(f'<path d="M{x} 0q12 -7 24 0t24 0" stroke="{C["white"]}" stroke-width="3" fill="none" opacity=".7"/>' for x in range(-w // 2 + 40, w // 2 - 40, 120)))


def falcon(s=1.0, col=None):  # 날개를 편 매(옆모습 실루엣, 얼굴 없음)
    col = col or C["ink2"]
    return (f'<g transform="scale({s})">'
            f'<path d="M-10 0Q-60 -40 -130 -30Q-80 -20 -55 5Q-80 0 -110 15Q-60 20 -20 12z" fill="{col}"/>'
            f'<path d="M-25 8Q10 -10 45 -6Q62 -6 70 2L58 6Q40 4 30 10Q10 22 -25 18z" fill="{col}"/>'
            f'<path d="M5 0Q40 -55 110 -70Q75 -40 60 -15z" fill="{C["ind"]}"/>'
            f'<path d="M-25 14L-60 30L-40 12z" fill="{col}"/>'
            f'<path d="M70 2L80 6L68 9z" fill="{C["gold2"]}"/></g>')


def wind_tower(h=230, col=None):  # 바르질(바람탑) — 아래 집 + 위 네모 탑, 세로 틈
    col = col or C["lilac"]
    w = h * .55
    tw = w * .5
    return (f'<rect x="{-w / 2:.0f}" y="{-h * .45:.0f}" width="{w:.0f}" height="{h * .45:.0f}" fill="{col}"/>'
            f'<rect x="{-w * .12:.0f}" y="{-h * .25:.0f}" width="{w * .24:.0f}" height="{h * .25:.0f}" rx="{w * .12:.0f}" fill="{C["ind2"]}"/>'
            f'<rect x="{-tw / 2:.0f}" y="{-h:.0f}" width="{tw:.0f}" height="{h * .55:.0f}" fill="{C["lav"]}"/>'
            + "".join(f'<rect x="{-tw * .38 + i * tw * .27:.0f}" y="{-h * .92:.0f}" width="{tw * .12:.0f}" height="{h * .36:.0f}" rx="3" fill="{C["ind"]}"/>' for i in range(3))
            + f'<rect x="{-tw * .6:.0f}" y="{-h * 1.02:.0f}" width="{tw * 1.2:.0f}" height="{h * .05:.0f}" fill="{C["ind2"]}"/>'
            f'<rect x="{-w * .55:.0f}" y="{-h * .47:.0f}" width="{w * 1.1:.0f}" height="{h * .04:.0f}" fill="{C["ind2"]}"/>')


def louvre_dome(w=320, col=None):  # 루브르 아부다비 — 납작한 큰 격자 돔 + 아래 흰 건물 덩어리 + 물
    col = col or C["lav"]
    h = w * .28
    s = f'<path d="M{-w / 2:.0f} 0Q0 {-h * 2:.0f} {w / 2:.0f} 0z" fill="{col}"/>'
    s += "".join(f'<path d="M{-w * .45 + i * w * .1:.0f} {-h * .1:.0f}L{-w * .3 + i * w * .1:.0f} {-h * .85:.0f}" stroke="{C["vio2"]}" stroke-width="2.5" opacity=".6"/>' for i in range(8))
    s += "".join(f'<path d="M{w * .45 - i * w * .1:.0f} {-h * .1:.0f}L{w * .3 - i * w * .1:.0f} {-h * .85:.0f}" stroke="{C["ind2"]}" stroke-width="2.5" opacity=".5"/>' for i in range(8))
    s += f'<path d="M{-w / 2:.0f} 0Q0 {-h * 2:.0f} {w / 2:.0f} 0" stroke="{C["ind"]}" stroke-width="7" fill="none"/>'
    for x, bw, bh in ((-w * .3, w * .16, h * .55), (-w * .08, w * .18, h * .75), (w * .16, w * .16, h * .5)):
        s += f'<rect x="{x:.0f}" y="{-bh:.0f}" width="{bw:.0f}" height="{bh:.0f}" fill="{C["paper"]}"/>'
    s += f'<rect x="{-w * .55:.0f}" y="0" width="{w * 1.1:.0f}" height="16" fill="{C["sky"]}" opacity=".7"/>'
    return s


def dunes_ae(w=760):  # 연보라 사막 언덕 (바닥 배경)
    return (f'<path d="M{-w / 2} 0Q{-w * .32:.0f} -60 {-w * .12:.0f} -24T{w * .28:.0f} -40T{w / 2} -14V24H{-w / 2}z" fill="{C["lilac"]}"/>'
            f'<path d="M{-w / 2} 12Q{-w * .18:.0f} -34 {w * .04:.0f} -2T{w / 2} -6V32H{-w / 2}z" fill="{C["pale2"]}"/>')


def star8_ae(r=26, col=None):  # small eight-point star ornament (geometric pattern)
    col = col or C["gold3"]
    return (f'<rect x="{-r * .7:.0f}" y="{-r * .7:.0f}" width="{r * 1.4:.0f}" height="{r * 1.4:.0f}" fill="{col}"/>'
            f'<rect x="{-r * .7:.0f}" y="{-r * .7:.0f}" width="{r * 1.4:.0f}" height="{r * 1.4:.0f}" fill="{col}" transform="rotate(45)"/>'
            f'<circle r="{r * .3:.0f}" fill="{C["ind2"]}"/>')


R_ = "/ae/"
SCENES = [
    # Salary & gratuity
    (R_ + "gratuity-calculator.html", "ae-end-of-service-gratuity", u("ae-end-of-service-gratuity", [
        p(burj_khalifa(320), 170, G), shadow(330, G, 120), p(briefcase(160, 112, C["ind"]), 330, G - 4),
        p(hourglass(120, C["vio2"]), 480, G - 4), shadow(480, G, 40), p(coin_stack(5), 610, G), p(coin_stack(7), 670, G), p(coin(20), 640, 220)], bg=5)),
    (R_ + "annual-leave-calculator.html", "ae-annual-leave", u("ae-annual-leave", [
        p(water(760), 400, G + 6), p(burj_al_arab(250), 610, G - 6), p(suitcase(110, 140, C["vio2"]), 250, G - 10),
        p(calendar(120, 120, mark=(3, 2), band=C["coral"]), 400, 300, 1, -6), p(plane(1.0, C["ind2"]), 240, 130, 1, -12)], bg=3, ground=False)),
    (R_ + "overtime-calculator.html", "ae-overtime-pay", u("ae-overtime-pay", [
        p(moon(44, C["gold3"]), 620, 110), p(building(110, 230, C["ind"], seed=4), 600, G), p(building(90, 170, C["ind2"], seed=7), 700, G),
        shadow(300, G, 120), p(time_clock(170), 300, G), p(clock(56, C["vio2"]), 450, 220), p(star(12, C["white"]), 520, 120)], bg=7)),
    (R_ + "maternity-leave-pay-calculator.html", "ae-maternity-leave-pay", u("ae-maternity-leave-pay", [
        shadow(290, G, 120), p(stroller(200), 290, G), p(heart(30, C["pink"]), 300, 170),
        p(calendar(130, 130, mark=(1, 3), band=C["vio2"], marks2=((2, 3),)), 480, 300, 1, 4), p(banknote(110, 56, C["lav"]), 640, 330, 1, -10), shadow(640, G, 45)], bg=6)),
    # VAT & tax
    (R_ + "vat-calculator.html", "ae-vat-5", u("ae-vat-5", [
        p(dubai_frame(260), 640, G), shadow(300, G, 140), p(cash_register(220), 290, G), p(tag(120, 76, C["vio2"]), 470, 220, 1, -14),
        p(pie(56, (.95, .05), (C["ind2"], C["coral"])), 480, 330), shadow(480, G, 40)], bg=4)),
    # ILOE & benefits
    (R_ + "unemployment-insurance-calculator.html", "ae-iloe-unemployment", u("ae-iloe-unemployment", [
        shadow(300, G, 130), p(umbrella(130, C["vio2"]), 300, 250), p(briefcase(150, 104, C["ind"]), 300, G - 2),
        p(shield(150, C["ind2"]), 500, G), shadow(500, G, 50), p(cloud(130, C["lav"]), 640, 150), p(coin_stack(4), 650, G)], bg=0)),
    (R_ + "benefits/", "ae-government-benefits", u("ae-government-benefits", [
        p(louvre_dome(330), 560, G - 10), shadow(250, G, 110), p(family(), 240, G), p(doc(100, 130, accent=C["ind2"], check=True), 400, 330, 1, 8),
        p(heart(24, C["coral"]), 240, 175)], bg=2)),
    # Property & home loans
    (R_ + "property-transfer-fee-calculator.html", "ae-dld-transfer-fee", u("ae-dld-transfer-fee", [
        p(burj_khalifa(280, C["lav"]), 640, G), p(building(90, 180, C["ind2"], seed=3), 560, G), p(building(80, 140, C["vio2"], seed=9), 720, G),
        shadow(300, G, 130), p(house(180, C["lilac"], C["ind"]), 300, G), p(doc(110, 140, accent=C["coral2"]), 450, 320, 1, 8), p(seal(26), 470, 360),
        p(key_icon(), 160, 200, .8, -20)], bg=1)),
    (R_ + "rent-vs-buy-calculator.html", "ae-rent-or-buy", u("ae-rent-or-buy", [
        shadow(400, G, 150), p(scales(260, -8, 150), 400, G), p(house(110, C["lav2"], C["vio2"]), 300, 230, .8),
        p(building(70, 130, C["ind2"], seed=5), 500, 250, .8), p(wind_tower(180), 160, G), p(coin_stack(4), 650, G)], bg=6)),
    (R_ + "loan-amortization-calculator.html", "ae-loan-repayment-schedule", u("ae-loan-repayment-schedule", [
        shadow(250, G, 120), p(bank(200), 250, G), p(stairs(5, 230, 150, C["vio2"], True), 470, G), shadow(470, G, 120),
        p(calendar(100, 100, mark=(2, 2), band=C["ind2"]), 650, 300, 1, 6), shadow(650, G, 40)], bg=5)),
    # Savings & retirement
    (R_ + "retirement-savings-calculator.html", "ae-retirement-savings", u("ae-retirement-savings", [
        p(water(760), 400, G + 6), p(dhow(200), 230, G - 10), p(beach_chair(), 460, G - 20, .8), p(parasol(110), 520, G - 20),
        p(coin_stack(6), 640, G), p(coin_stack(8), 700, G), p(sun(36), 640, 120)], bg=3, ground=False)),
    (R_ + "savings-goal-calculator.html", "ae-savings-goal", u("ae-savings-goal", [
        p(museum_future(115), 270, 262), shadow(270, G, 110), p(target(80), 500, 280), p(dart(110), 520, 260, 1, 20), shadow(500, G, 50),
        p(jar(130, C["ind2"], .65), 660, G), shadow(660, G, 50)], bg=2)),
    (R_ + "emergency-fund-calculator.html", "ae-emergency-fund", u("ae-emergency-fund", [
        p(cloud(150, C["lav"]), 250, 140), p(bolt(70, C["gold"]), 250, 230), shadow(300, G, 120), p(jar(150, C["vio2"], .55), 300, G),
        p(lifebuoy(66), 470, 310), shadow(470, G, 45), p(umbrella(110, C["ind2"]), 630, 270), p(coin_stack(3), 630, G)], bg=4)),
    # Investing
    (R_ + "compound-interest-calculator.html", "ae-compound-interest", u("ae-compound-interest", [
        p(falcon(.8), 640, 110), shadow(330, G, 150), p(snowball_curve(300, 190), 330, 300), p(coin_tree(220), 620, G), shadow(620, G, 60)], bg=6)),
    # Debt & budget
    (R_ + "debt-payoff-calculator.html", "ae-debt-payoff", u("ae-debt-payoff", [
        shadow(300, G, 120), p(chain(4, C["ind2"]), 290, 300), p(scissors(1.2), 440, 240, 1, -20), p(credit_card(130, 84, C["coral"]), 610, 290, 1, 10),
        shadow(610, G, 50), p(star8_ae(26), 160, 140)], bg=3)),
    (R_ + "50-30-20-budget-calculator.html", "ae-50-30-20-budget", u("ae-50-30-20-budget", [
        p(wind_tower(200), 160, G), shadow(360, G, 110), p(wallet(170, 118, C["ind"]), 350, 330, 1, -4),
        p(pie(80, (.5, .3, .2), (C["vio2"], C["sky2"], C["coral"])), 530, 250), shadow(530, G, 45),
        p(envelope(100, 66, C["lav2"]), 670, 320, 1, 8), p(envelope(100, 66, C["pink"]), 680, 365, 1, -6)], bg=1)),
    (R_ + "inflation-calculator.html", "ae-inflation", u("ae-inflation", [
        shadow(290, G, 130), p(cart(200), 290, G), p(arrow(130, C["coral2"], -55, 18), 470, 240), p(balloon(40, C["vio2"]), 560, 140),
        p(receipt(90, 130), 650, 330, 1, 8), shadow(650, G, 40)], bg=0)),
    # Cars & fuel
    (R_ + "fuel-cost-calculator.html", "ae-fuel-cost", u("ae-fuel-cost", [
        p(dunes_ae(760), 400, G - 30), p(burj_khalifa(220, C["lav"]), 660, G - 40), p(road(700), 400, G - 4), p(fuel_pump(190), 190, G),
        p(car(220, C["vio2"]), 420, G - 8), p(sun(34), 520, 110)], bg=3, ground=False)),
    # EmSAT (used once a sample test opens)
    ("exam:ae/emsat", "ae-emsat", u("ae-emsat", [
        shadow(280, G, 130), p(answer_card(170, 210, 7), 270, 300, 1, -4), shadow(270, G, 70), p(pencil(170, C["vio2"]), 440, 300, 1, -35),
        p(grad_cap(130), 610, 300, .9, 8), shadow(610, G, 50), p(falcon(.6), 600, 150)], bg=2)),
]

