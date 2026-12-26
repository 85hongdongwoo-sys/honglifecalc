"""아일랜드(/ie/) 카드 그림 (2026-12-23) — scenes_intl.py 와 같은 규칙: 글자·숫자·얼굴 없음, 남보라·보라 계열, 갈색·초록 없음, 장면마다 다르게.
아일랜드다운 소품(이 파일 안에만, 라벤더·보라·남색으로만): 완만한 언덕 줄(배경), 하프(국가 문장), 둥근 탑(라운드 타워),
반원 채광창이 있는 조지 양식 문(더블린), 세 갈래 소용돌이(트리스켈), 바다 절벽, 오로라 띠.
python3 /tmp/ie_work/render_ie.py [--write]   (card_images.json 은 다른 나라 담당도 쓰므로 쓰기 직전에 다시 읽어 합칠 것)"""
import math
from lib import *
from scenes_br import key_icon
from scenes_intl import seal, apartment, cash_register, stroller

SHEET = "/home/claude/redesign_shots/cards_sheet_ie.png"
COLS = 5
p = place
G = 392


def u(key, parts, **kw):
    return lambda: scene(key, parts, **kw)


def hills(w=700, col=None, op=.55):  # soft rolling hills backdrop (lavender, never green)
    col = col or C["lav2"]
    h = w * .16
    d = (f'M{-w / 2:.0f} 0C{-w * .38:.0f} {-h:.0f} {-w * .22:.0f} {-h * 1.1:.0f} {-w * .08:.0f} {-h * .45:.0f}'
         f'C{w * .04:.0f} {-h * 1.25:.0f} {w * .26:.0f} {-h * 1.2:.0f} {w * .34:.0f} {-h * .55:.0f}'
         f'C{w * .4:.0f} {-h * .85:.0f} {w * .47:.0f} {-h * .7:.0f} {w / 2:.0f} {-h * .4:.0f}L{w / 2:.0f} 0z')
    return f'<path d="{d}" fill="{col}" opacity="{op}"/>'


def harp(h=170, col=None):  # Celtic harp outline: curved neck, pillar and sound box with strings
    col = col or C["vio"]
    s = h / 170
    frame = (f'<path d="M{-50 * s:.0f} {80 * s:.0f}L{-50 * s:.0f} {-70 * s:.0f}C{-30 * s:.0f} {-95 * s:.0f} {10 * s:.0f} {-60 * s:.0f} {55 * s:.0f} {-62 * s:.0f}'
             f'L{40 * s:.0f} {-30 * s:.0f}L{-30 * s:.0f} {80 * s:.0f}z" fill="none" stroke="{col}" stroke-width="{12 * s:.0f}" stroke-linejoin="round"/>')
    strings = ''.join(f'<path d="M{-50 * s + i * 13 * s:.0f} {-62 * s + i * 2 * s:.0f}L{-50 * s + i * 13 * s:.0f} {80 * s - i * 19 * s:.0f}" stroke="{C["lav"]}" stroke-width="{3.5 * s:.1f}"/>'
                      for i in range(1, 6))
    knob = f'<circle cx="{55 * s:.0f}" cy="{-62 * s:.0f}" r="{9 * s:.0f}" fill="{C["gold"]}"/>'
    return strings + frame + knob


def round_tower(h=230, col=None):  # medieval round tower with conical cap and small windows
    col = col or C["ind2"]
    w = h * .22
    return (f'<rect x="{-w / 2:.0f}" y="{-h:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{w * .12:.0f}" fill="{col}"/>'
            f'<path d="M{-w / 2 - 6:.0f} {-h:.0f}L0 {-h - w * 1.1:.0f}L{w / 2 + 6:.0f} {-h:.0f}z" fill="{C["ink2"]}"/>'
            + ''.join(f'<rect x="{-w * .12:.0f}" y="{-h * f:.0f}" width="{w * .24:.0f}" height="{w * .42:.0f}" rx="{w * .1:.0f}" fill="{C["lav2"]}"/>' for f in (.85, .55, .25))
            + f'<rect x="{-w / 2:.0f}" y="{-h * .12:.0f}" width="{w:.0f}" height="{h * .12:.0f}" fill="{C["ink"]}" opacity=".15"/>')


def georgian_door(w=110, col=None):  # Dublin Georgian door: panelled door + fanlight + frame
    col = col or C["vio2"]
    h = w * 1.75
    r = w / 2
    spokes = ''.join(f'<path d="M0 {-h:.0f}L{r * .9 * math.cos(math.radians(a)):.0f} {-h - r * .9 * math.sin(math.radians(a)):.0f}" stroke="{C["lav"]}" stroke-width="3"/>'
                     for a in (20, 50, 90, 130, 160))
    return (f'<rect x="{-w / 2 - 12:.0f}" y="{-h - r - 12:.0f}" width="{w + 24:.0f}" height="{h + r + 12:.0f}" rx="6" fill="{C["paper"]}"/>'
            f'<path d="M{-r:.0f} {-h:.0f}A{r:.0f} {r:.0f} 0 0 1 {r:.0f} {-h:.0f}z" fill="{C["pale2"]}"/>' + spokes +
            f'<rect x="{-w / 2:.0f}" y="{-h:.0f}" width="{w:.0f}" height="{h:.0f}" rx="3" fill="{col}"/>'
            + ''.join(f'<rect x="{x:.0f}" y="{y:.0f}" width="{w * .32:.0f}" height="{h * .26:.0f}" rx="3" fill="{C["ink"]}" opacity=".18"/>'
                      for x in (-w * .38, w * .06) for y in (-h * .9, -h * .58, -h * .3))
            + f'<circle cx="{w * .3:.0f}" cy="{-h * .48:.0f}" r="{w * .05:.0f}" fill="{C["gold"]}"/>')


def triskele(r=40, col=None, w=8):  # three-armed spiral (outline only)
    col = col or C["vio2"]
    out = ''
    for k in range(3):
        a = math.radians(k * 120)
        d = 'M0 0'
        for i in range(1, 22):
            t = i / 21
            ang = a + t * 3.6
            rr = r * (.15 + .85 * math.sin(t * math.pi * .95))
            cx, cy = r * .55 * math.cos(a), r * .55 * math.sin(a)
            d += 'L%.1f %.1f' % (cx + rr * .5 * math.cos(ang) - r * .55 * math.cos(a) * (1 - t), cy + rr * .5 * math.sin(ang) - r * .55 * math.sin(a) * (1 - t))
        out += f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
    return out


def cliffs(w=760):  # sea cliffs with the sea in front (backdrop)
    return (f'<path d="M{-w / 2:.0f} 0L{-w / 2:.0f} -150L{-w * .3:.0f} -160L{-w * .24:.0f} -120L{-w * .1:.0f} -128L{-w * .04:.0f} -80L{w * .1:.0f} -90L{w * .16:.0f} 0z" fill="{C["lav"]}" opacity=".7"/>'
            f'<path d="M{-w / 2:.0f} 0L{w / 2:.0f} 0L{w / 2:.0f} 30L{-w / 2:.0f} 30z" fill="{C["sky"]}" opacity=".55"/>'
            f'<path d="M{w * .05:.0f} 10q18 -10 36 0t36 0t36 0" fill="none" stroke="{C["white"]}" stroke-width="5" stroke-linecap="round" opacity=".8"/>')


def aurora(w=700):  # soft ribbons of light in a night sky
    out = f'<rect x="{-w / 2:.0f}" y="-210" width="{w:.0f}" height="230" rx="30" fill="{C["ink"]}"/>'
    for i, (col, op) in enumerate(((C["vio2"], .75), (C["sky"], .6), (C["pink"], .45))):
        y = -150 + i * 34
        out += (f'<path d="M{-w * .45:.0f} {y + 30}C{-w * .25:.0f} {y - 40} {-w * .05:.0f} {y + 50} {w * .12:.0f} {y}'
                f'S{w * .38:.0f} {y - 30} {w * .45:.0f} {y + 10}" fill="none" stroke="{col}" stroke-width="{26 - i * 6}" stroke-linecap="round" opacity="{op}"/>')
    for x, y in ((-280, -185), (-150, -170), (40, -190), (200, -175), (300, -150), (-60, -60), (250, -70)):
        out += sparkle(x, y, 7, C["white"])
    return out


def plus_sign(x, y, s=22, col=None):
    col = col or C["coral2"]
    return f'<path d="M{x - s} {y}h{2 * s}M{x} {y - s}v{2 * s}" stroke="{col}" stroke-width="12" stroke-linecap="round"/>'


def minus_sign(x, y, s=22, col=None):
    col = col or C["sky2"]
    return f'<path d="M{x - s} {y}h{2 * s}" stroke="{col}" stroke-width="12" stroke-linecap="round"/>'


def tax_disc(r=46):  # round windscreen disc (no text)
    return (f'<circle r="{r}" fill="{C["paper"]}" stroke="{C["vio"]}" stroke-width="7"/>'
            f'<circle r="{r * .68:.0f}" fill="none" stroke="{C["lav"]}" stroke-width="5"/>'
            f'<path d="M{-r * .4:.0f} 0h{r * .8:.0f}M{-r * .3:.0f} {r * .22:.0f}h{r * .6:.0f}" stroke="{C["ind2"]}" stroke-width="5" stroke-linecap="round"/>')


def swap_arrows(l=140):
    return (p(arrow(l, C["vio"], 0, 14), 0, -22) + p(arrow(l, C["coral2"], 180, 14), 0, 22))


SCENES = [
    # ---------------------------------------------------------------- pay & work
    ("/ie/take-home-pay-calculator.html", "ie-take-home-pay", u("ie-take-home-pay", [
        p(hills(640, C["lav2"], .7), 400, G - 4),
        shadow(290, G, 110), p(doc(150, 200, 5, accent=C["ind2"], check=True), 290, 290, 1, -5),
        shadow(510, G, 90), p(wallet(160, 110, C["ind"]), 510, 330, 1, 4), p(banknote(120, 62, C["vio2"]), 500, 240, .9, 10),
        p(coin(22), 640, 230), p(coin(18), 660, 290)], bg=4)),
    ("/ie/minimum-wage-calculator.html", "ie-minimum-wage", u("ie-minimum-wage", [
        shadow(270, G, 100), p(clock(90, C["ind"]), 270, 290), p(arrow(140, C["coral2"], -50, 16), 420, 230),
        shadow(580, G, 90), p(coin_stack(5), 560, 370), p(coin_stack(3), 650, 375), p(banknote(120, 62, C["lav"]), 600, 250, 1, -6)], bg=6)),
    ("/ie/redundancy-calculator.html", "ie-redundancy", u("ie-redundancy", [
        shadow(250, G, 80), p(georgian_door(100, C["ind2"]), 250, G),
        shadow(450, G, 110), p(box(180, C["lav"]), 450, 345), p(doc(90, 120, 3, accent=C["vio"]), 450, 255, .9, -8),
        p(calendar(120, 120, mark=(1, 1), marks2=((2, 1), (3, 1)), band=C["vio2"]), 630, 300, 1, 6), shadow(630, G, 60)], bg=2)),
    # ---------------------------------------------------------------- tax
    ("/ie/vat-calculator.html", "ie-vat", u("ie-vat", [
        shadow(300, G, 130), p(cash_register(220), 300, G), p(tag(120, 78, C["vio2"]), 480, 210, 1, 14),
        p(receipt(100, 150), 620, 310, 1, -8), shadow(620, G, 50), plus_sign(470, 330, 18), minus_sign(530, 330, 18)], bg=0)),
    # ---------------------------------------------------------------- welfare / family
    ("/ie/benefits/", "ie-benefits", u("ie-benefits", [
        p(hills(560, C["lav2"], .6), 420, G - 4),
        shadow(280, G, 140), p(family(C["vio2"]), 280, G), p(heart(32, C["coral"]), 450, 190),
        shadow(520, G, 60), p(doc(110, 140, 4, accent=C["ind"]), 520, 320, 1, 6), shadow(660, G, 60), p(harp(150, C["vio"]), 660, 310)], bg=7)),
    ("/ie/maternity-benefit-calculator.html", "ie-maternity-benefit", u("ie-maternity-benefit", [
        shadow(290, G, 120), p(stroller(200), 290, G), p(heart(26, C["pink"]), 300, 170),
        p(calendar(130, 130, mark=(1, 1), marks2=((2, 1), (3, 1), (1, 2), (2, 2)), band=C["vio2"]), 520, 290, 1, 5), shadow(520, G, 60),
        p(envelope(110, 72, C["lav"]), 660, 330, .9, -8), p(coin(18), 660, 250)], bg=3)),
    # ---------------------------------------------------------------- savings
    ("/ie/savings-goal-calculator.html", "ie-savings-goal", u("ie-savings-goal", [
        p(cliffs(760), 400, G - 2),
        shadow(330, G, 100), p(target(90), 330, 280), p(dart(130), 370, 250, 1, -30),
        p(jar(140, C["ind2"], .5), 580, G), p(coin(18), 580, 230), p(coin(14), 620, 200)], bg=5, ground=False)),
    ("/ie/retirement-savings-calculator.html", "ie-retirement-savings", u("ie-retirement-savings", [
        p(sun(40), 180, 110), shadow(300, G, 110), p(hourglass(170, C["ind2"]), 300, 300),
        shadow(520, G, 110), p(beach_chair(), 520, G), p(coin_stack(4), 660, 375), sparkle(440, 140, 12, C["gold"])], bg=2)),
    ("/ie/emergency-fund-calculator.html", "ie-emergency-fund", u("ie-emergency-fund", [
        p(cloud(190, C["lav"]), 360, 120), p(droplet(10), 300, 200), p(droplet(11), 360, 225), p(droplet(9), 420, 200), p(droplet(10), 470, 230),
        shadow(380, G, 130), p(umbrella(120, C["vio2"]), 380, 300), p(piggy(150, C["ind2"]), 380, 350),
        p(lifebuoy(60), 640, 300)], bg=6)),
    ("/ie/compound-interest-calculator.html", "ie-compound-interest", u("ie-compound-interest", [
        p(snowball_curve(340, 200), 400, 300), p(coin(26), 620, 170), p(coin(20), 660, 120), sparkle(200, 140, 14, C["gold"]),
        p(triskele(70, C["vio"], 10), 180, 300)], bg=1)),
    # ---------------------------------------------------------------- home & property
    ("/ie/stamp-duty-calculator.html", "ie-stamp-duty", u("ie-stamp-duty", [
        shadow(290, G, 120), p(house(180, roof=C["vio"]), 290, G),
        shadow(520, G, 80), p(doc(130, 170, 4, accent=C["ind2"]), 520, 300, 1, 5), p(seal(30), 555, 350),
        p(pen(170), 620, 260, .8, 40)], bg=4)),
    ("/ie/help-to-buy-calculator.html", "ie-help-to-buy", u("ie-help-to-buy", [
        p(hills(640, C["lav2"], .65), 400, G - 4),
        shadow(300, G, 120), p(house(190, roof=C["ind"]), 300, G), p(key_icon(), 450, 190, .9, 25),
        p(arrow(110, C["coral2"], 200, 14), 560, 250), p(coin_stack(4), 620, 370), p(coin(18), 680, 300)], bg=0)),
    ("/ie/rent-vs-buy-calculator.html", "ie-rent-vs-buy", u("ie-rent-vs-buy", [
        shadow(200, G, 60), p(georgian_door(80, C["coral2"]), 200, G), shadow(300, G, 60), p(georgian_door(80, C["ind2"]), 300, G),
        shadow(560, G, 120), p(house(190, roof=C["vio"]), 560, G),
        p(arrow(80, C["vio"], 0, 14), 430, 260)], bg=3)),
    # ---------------------------------------------------------------- debt & budget
    ("/ie/debt-payoff-calculator.html", "ie-debt-payoff", u("ie-debt-payoff", [
        shadow(300, G, 110), p(credit_card(180, 114, C["ind"]), 300, 300, 1, -12), p(scissors(1.1), 450, 250, 1, 20),
        p(chart_card(170, 130, "bars", "down", C["vio2"]), 610, 310, 1, 5), shadow(610, G, 70)], bg=7)),
    ("/ie/loan-amortization-calculator.html", "ie-loan-schedule", u("ie-loan-schedule", [
        shadow(270, G, 110), p(bank(180), 270, G), p(stairs(5, 220, 150, C["lav"], down=True), 530, G),
        p(calendar(100, 100, mark=(0, 0), marks2=((1, 0), (2, 0)), band=C["vio2"]), 650, 160, .9, 8), p(coin(18), 430, 200)], bg=5)),
    ("/ie/50-30-20-budget-calculator.html", "ie-50-30-20-budget", u("ie-50-30-20-budget", [
        shadow(300, G, 110), p(pie(105), 300, 280),
        shadow(500, G, 50), p(jar(110, C["ind"], .7), 500, G), shadow(600, G, 45), p(jar(100, C["coral"], .5), 600, G),
        shadow(690, G, 40), p(jar(90, C["sky2"], .35), 690, G)], bg=1)),
    ("/ie/inflation-calculator.html", "ie-inflation", u("ie-inflation", [
        shadow(300, G, 130), p(cart(220), 300, G - 4), p(balloon(42, C["vio2"]), 470, 160), p(balloon(32, C["lav"]), 530, 200),
        p(chart_card(160, 120, "line", "up", C["coral2"]), 630, 320, 1, -5), shadow(630, G, 60)], bg=2)),
    # ---------------------------------------------------------------- motoring
    ("/ie/motor-tax-calculator.html", "ie-motor-tax", u("ie-motor-tax", [
        p(road(760), 400, 400), p(car(260, C["vio2"]), 330, 330), p(tax_disc(48), 560, 220),
        p(receipt(90, 130), 660, 320, .9, 8)], bg=6, ground=False)),
    ("/ie/fuel-cost-calculator.html", "ie-fuel-cost", u("ie-fuel-cost", [
        p(hills(760, C["lav"], .55), 400, 382), p(road(760), 400, 400), p(fuel_pump(180), 220, 372),
        p(car(220, C["ind2"]), 470, 340), p(map_card(150, 96), 660, 150, .9, 6)], bg=4, ground=False)),
    # ---------------------------------------------------------------- everyday tools
    ("/ie/currency-converter.html", "ie-currency", u("ie-currency", [
        shadow(250, G, 90), p(coin(60), 250, 300), p(swap_arrows(140), 420, 280),
        shadow(600, G, 90), p(banknote(150, 78, C["vio2"]), 600, 330, 1, -5), p(banknote(150, 78, C["lav"]), 610, 300, 1, 5),
        p(globe(55), 420, 160)], bg=3)),
    ("/ie/public-holidays-2027.html", "ie-public-holidays", u("ie-public-holidays", [
        shadow(270, G, 100), p(calendar(180, 180, mark=(2, 3), marks2=((3, 3), (4, 3)), band=C["coral"]), 270, 290, 1, -4),
        shadow(500, G, 90), p(suitcase(120, 150, C["ind2"]), 500, 330, 1, 4),
        p(round_tower(200, C["lav"]), 660, G), p(sun(36), 620, 110)], bg=0)),
    ("/ie/aurora-forecast.html", "ie-aurora", u("ie-aurora", [
        p(aurora(720), 400, 250), p(hills(760, C["ink2"], .9), 400, 330), p(round_tower(170, C["ind"]), 610, 320),
        p(moon(30, C["lav2"]), 160, 80)], bg=7, ground=False)),
    # ---------------------------------------------------------------- exams (SEC, CAO)
    ("exam:ie/leaving-certificate-sec", "ie-exam-leaving-cert", u("ie-exam-leaving-cert", [
        shadow(290, G, 120), p(lined_paper(200, 240, squiggle=True), 290, 280, 1, -4), p(pencil(170), 300, 290, .8, 35),
        shadow(520, G, 90), p(books(170), 520, G), p(round_tower(190, C["lav"]), 670, G)], bg=2)),
    ("exam:ie/junior-cycle-sec", "ie-exam-junior-cycle", u("ie-exam-junior-cycle", [
        shadow(290, G, 110), p(exam_sheet(170, 220), 290, 280, 1, 4), p(triangle_ruler(140), 480, 330, 1, -8),
        p(calculator(90, 120), 620, 320, .9, 8), shadow(620, G, 50), p(atom(46), 600, 160)], bg=5)),
    ("exam:ie/leaving-cert-cao-points", "ie-exam-cao-points", u("ie-exam-cao-points", [
        p(hills(560, C["lav2"], .7), 420, G - 4),
        shadow(280, G, 110), p(ladder(220), 280, G), p(grad_cap(150), 300, 160, 1, 8),
        p(scroll_diploma(180), 540, 310, 1, -6), shadow(540, G, 70), p(star(22, C["gold"]), 650, 170), p(star(16, C["gold"]), 690, 215)], bg=1)),
]
