"""싱가포르(/sg/) 계산기 카드 그림 (2026-12-23) — scenes_intl.py 와 같은 규칙: 글자·숫자·얼굴 없음, 남보라·보라 계열, 갈색·초록 없음, 장면마다 다르게.
python3 /tmp/sg_work/render_sg.py [--write]   (card_images.json 은 다른 나라 담당도 쓰므로 쓰기 직전에 다시 읽어 합침)
싱가포르다운 새 소품(이 파일 안에만): 마리나 베이 샌즈 윤곽(세 탑 + 위의 배 모양 지붕), 가든스 바이 더 베이의 슈퍼트리(보라색으로만),
공공 주택(HDB) 판상형 아파트, 국화 난초(반다 미스 조아킴, 꽃잎만), 지하철(MRT) 차량, 조호르 둑길(Causeway) 다리, 숍하우스 줄.
돼지 저금통은 쓰지 않음(무슬림 주민이 많은 나라 — 말레이시아와 같은 판단, 병 저금통으로 대신)."""
from lib import *
from scenes_br import key_icon
from scenes_intl import seal, apartment, cash_register, stroller

SHEET = "/home/claude/redesign_shots/cards_sheet_sg.png"
COLS = 5
p = place
G = 392


def u(key, parts, **kw):
    return lambda: scene(key, parts, **kw)


def mbs(h=220, col=None, op=1.0):  # 마리나 베이 샌즈 — 아래가 벌어진 세 탑 + 위를 가로지르는 배 모양 지붕
    col = col or C["ind2"]
    w = h * .26
    s = []
    for i, cx in enumerate((-w * 1.25, 0, w * 1.25)):
        s.append(f'<path d="M{cx - w / 2:.0f} 0C{cx - w * .3:.0f} {-h * .4:.0f} {cx - w * .32:.0f} {-h * .7:.0f} {cx - w * .36:.0f} {-h * .86:.0f}'
                 f'H{cx + w * .36:.0f}C{cx + w * .32:.0f} {-h * .7:.0f} {cx + w * .3:.0f} {-h * .4:.0f} {cx + w / 2:.0f} 0z" fill="{col}"/>')
        for j in range(5):
            y = -h * .12 - j * h * .14
            s.append(f'<rect x="{cx - w * .22:.0f}" y="{y - 4:.0f}" width="{w * .44:.0f}" height="5" rx="2.5" fill="{C["lav2"]}" opacity=".75"/>')
    L = w * 4.4
    s.append(f'<path d="M{-L / 2:.0f} {-h * .9:.0f}H{L * .42:.0f}Q{L / 2 + 8:.0f} {-h * .9:.0f} {L / 2 + 14:.0f} {-h * .96:.0f}H{-L / 2:.0f}z" fill="{C["vio"]}"/>')
    s.append(f'<rect x="{-L / 2:.0f}" y="{-h * .9:.0f}" width="{L * .95:.0f}" height="{h * .035:.0f}" fill="{C["vio2"]}"/>')
    return f'<g opacity="{op}">' + "".join(s) + '</g>'


def supertree(h=200, col=None):  # 슈퍼트리 — 가늘어지는 기둥 + 깔때기 모양 갓 + 방사선 줄
    col = col or C["vio2"]
    w = h * .55
    s = [f'<path d="M{-h * .06:.0f} 0L{-h * .03:.0f} {-h * .7:.0f}H{h * .03:.0f}L{h * .06:.0f} 0z" fill="{C["ind"]}"/>',
         f'<path d="M{-h * .03:.0f} {-h * .7:.0f}L{-w / 2:.0f} {-h:.0f}H{w / 2:.0f}L{h * .03:.0f} {-h * .7:.0f}z" fill="{col}"/>',
         f'<ellipse cy="{-h:.0f}" rx="{w / 2:.0f}" ry="{h * .05:.0f}" fill="{C["lav"]}"/>']
    for i in range(-4, 5):
        s.append(f'<path d="M0 {-h * .7:.0f}L{w * .11 * i:.0f} {-h * .98:.0f}" stroke="{C["lav2"]}" stroke-width="3" opacity=".8"/>')
    for i in range(4):
        s.append(f'<path d="M{-h * .045:.0f} {-h * .15 - i * h * .14:.0f}l{h * .09:.0f} {-h * .06:.0f}" stroke="{C["lav"]}" stroke-width="3"/>')
    for x in (-w * .35, w * .1, w * .38):
        s.append(f'<circle cx="{x:.0f}" cy="{-h * 1.0:.0f}" r="4" fill="{C["gold3"]}"/>')
    return "".join(s)


def hdb(w=200, h=210, col=None, seed=3):  # 공공 주택(HDB) 판상형 동 — 복도 줄 + 창문 + 위의 색 띠
    col = col or C["ind2"]
    import random as _r
    rng = _r.Random(seed)
    s = [f'<rect x="{-w / 2}" y="{-h}" width="{w}" height="{h}" rx="5" fill="{col}"/>',
         f'<rect x="{-w / 2}" y="{-h}" width="{w}" height="{h * .07:.0f}" rx="5" fill="{C["coral"]}"/>']
    rows = int(h // 26) - 1
    for r in range(rows):
        y = -h + h * .1 + r * 26
        s.append(f'<rect x="{-w / 2 + 6}" y="{y + 15:.0f}" width="{w - 12}" height="3" fill="{C["lav2"]}" opacity=".6"/>')
        for c in range(int((w - 20) // 22)):
            x = -w / 2 + 12 + c * 22
            fill = C["gold3"] if rng.random() < .3 else C["pale2"]
            s.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="12" height="12" rx="2" fill="{fill}" opacity=".9"/>')
    s.append(f'<rect x="{-w * .08:.0f}" y="{-h * .12:.0f}" width="{w * .16:.0f}" height="{h * .12:.0f}" fill="{C["ink2"]}"/>')
    return "".join(s)


def orchid(r=50, col=None):  # 반다 미스 조아킴 난초 — 꽃잎 다섯 장 + 넓은 입술 꽃잎 + 가운데, 잎 없음
    col = col or C["vio2"]
    s = []
    for a in (-90, -18, 54, 198, 270 - 144):
        s.append(f'<ellipse cx="0" cy="{-r * .55:.0f}" rx="{r * .3:.0f}" ry="{r * .55:.0f}" fill="{C["pink"]}" transform="rotate({a})"/>')
    s.append(f'<path d="M0 {r * .05:.0f}C{r * .6:.0f} {r * .1:.0f} {r * .55:.0f} {r * .95:.0f} 0 {r * .85:.0f}C{-r * .55:.0f} {r * .95:.0f} {-r * .6:.0f} {r * .1:.0f} 0 {r * .05:.0f}z" fill="{col}"/>')
    s.append(f'<circle r="{r * .2:.0f}" fill="{C["gold3"]}"/>')
    return "".join(s)


def mrt(w=300, col=None):  # 지하철(MRT) 차량 두 칸 — 둥근 앞머리, 창문 줄, 바퀴
    col = col or C["paper"]
    h = w * .26
    s = [f'<path d="M{-w / 2} {-h}H{w * .38:.0f}Q{w / 2} {-h} {w / 2} {-h * .3:.0f}V0H{-w / 2}z" fill="{col}" stroke="{C["ind"]}" stroke-width="5"/>',
         f'<rect x="{-w / 2}" y="{-h * .38:.0f}" width="{w}" height="{h * .14:.0f}" fill="{C["vio2"]}"/>',
         f'<path d="M{w * .36:.0f} {-h * .9:.0f}Q{w * .47:.0f} {-h * .9:.0f} {w * .48:.0f} {-h * .5:.0f}H{w * .36:.0f}z" fill="{C["sky2"]}"/>']
    for i in range(6):
        x = -w / 2 + 14 + i * w * .13
        s.append(f'<rect x="{x:.0f}" y="{-h * .85:.0f}" width="{w * .09:.0f}" height="{h * .36:.0f}" rx="4" fill="{C["sky"]}"/>')
    s.append(f'<path d="M{-w * .02:.0f} {-h}V0" stroke="{C["ind"]}" stroke-width="4"/>')
    for x in (-w * .38, -w * .22, w * .18, w * .34):
        s.append(f'<circle cx="{x:.0f}" cy="2" r="9" fill="{C["ink"]}"/>')
    return "".join(s)


def causeway(w=640):  # 둑길 다리 — 물결 위 아치 다리
    s = [f'<rect x="{-w / 2}" y="0" width="{w}" height="40" fill="{C["sky"]}" opacity=".55"/>']
    for i in range(7):
        s.append(f'<path d="M{-w / 2 + 20 + i * w / 7:.0f} {22 + (i % 2) * 6}q14 -8 28 0t28 0" stroke="#fff" stroke-width="4" fill="none" opacity=".8"/>')
    s.append(f'<rect x="{-w / 2}" y="-26" width="{w}" height="16" rx="4" fill="{C["lav"]}"/>')
    n = 8
    for i in range(n):
        x = -w / 2 + i * w / n
        s.append(f'<path d="M{x:.0f} -10V30H{x + 10:.0f}Q{x + w / n / 2:.0f} -6 {x + w / n - 10:.0f} 30H{x + w / n:.0f}V-10z" fill="{C["ind2"]}" opacity=".85"/>')
    return "".join(s)


def shophouses(w=320, n=4):  # 숍하우스 줄 — 파스텔 색 집, 아치 창문, 덧문
    cols = [C["pink"], C["sky"], C["lilac"], C["gold3"], C["lav"]]
    cw = w / n
    s = []
    for i in range(n):
        x = -w / 2 + i * cw
        s.append(f'<rect x="{x:.0f}" y="-170" width="{cw - 4:.0f}" height="170" fill="{cols[i % len(cols)]}"/>')
        s.append(f'<path d="M{x - 4:.0f} -170h{cw + 4:.0f}l-8 -14h{-(cw - 12):.0f}z" fill="{C["vio"]}"/>')
        for wx in (x + cw * .18, x + cw * .55):
            s.append(f'<path d="M{wx:.0f} -95v-38a{cw * .13:.0f} {cw * .13:.0f} 0 0 1 {cw * .26:.0f} 0v38z" fill="{C["ind2"]}"/>')
        s.append(f'<rect x="{x + cw * .12:.0f}" y="-60" width="{cw * .7:.0f}" height="60" fill="{C["ink2"]}" opacity=".85"/>')
        s.append(f'<path d="M{x:.0f} -70h{cw - 4:.0f}" stroke="{C["paper"]}" stroke-width="5"/>')
    return "".join(s)


def plus_sign(x, y, s=22, col=None):
    col = col or C["coral2"]
    return f'<path d="M{x - s} {y}h{2 * s}M{x} {y - s}v{2 * s}" stroke="{col}" stroke-width="12" stroke-linecap="round"/>'


def minus_sign(x, y, s=22, col=None):
    col = col or C["sky2"]
    return f'<path d="M{x - s} {y}h{2 * s}" stroke="{col}" stroke-width="12" stroke-linecap="round"/>'


def firework(x, y, r=40, col=None):
    col = col or C["gold"]
    return ''.join(f'<path d="M{x + r * .3 * math.cos(math.radians(a)):.0f} {y + r * .3 * math.sin(math.radians(a)):.0f}L{x + r * math.cos(math.radians(a)):.0f} {y + r * math.sin(math.radians(a)):.0f}" stroke="{col}" stroke-width="5" stroke-linecap="round"/>'
                   for a in range(0, 360, 30))


def bowl_steam(w=150):  # 호커 센터 국수 그릇 + 김 (lib 의 dish_steam 은 빈 그림)
    return (f'<path d="M{-w / 2} -40H{w / 2}Q{w * .45:.0f} 20 0 22Q{-w * .45:.0f} 20 {-w / 2} -40z" fill="{C["vio2"]}"/>'
            f'<ellipse cy="-40" rx="{w / 2}" ry="12" fill="{C["gold3"]}"/>'
            f'<path d="M{-w * .1:.0f} -48L{w * .35:.0f} -110M{w * .02:.0f} -48L{w * .42:.0f} -102" stroke="{C["ink2"]}" stroke-width="5" stroke-linecap="round"/>'
            + ''.join(f'<path d="M{x} -62q-12 -16 0 -32t0 -32" stroke="{C["lav2"]}" stroke-width="6" fill="none" stroke-linecap="round" opacity=".9"/>' for x in (-40, -10, 20)))


SCENES = [
    # ---------------------------------------------------------------- tax
    ("/sg/income-tax-calculator.html", "sg-income-tax", u("sg-income-tax", [
        p(mbs(230, C["lav2"], .9), 560, G - 4),
        shadow(280, G, 110), p(doc(150, 200, 5, accent=C["ind2"], check=True), 280, 290, 1, -5),
        shadow(450, G, 60), p(coin_stack(4), 450, G - 6), p(coin(22), 470, 250), p(calculator(90, 120), 200, 330, .8, -10)], bg=4)),
    ("/sg/gst-calculator.html", "sg-gst", u("sg-gst", [
        shadow(300, G, 130), p(cash_register(220), 300, G), p(tag(120, 78, C["vio2"]), 480, 210, 1, 14),
        p(receipt(100, 150), 610, 310, 1, -8), shadow(610, G, 50), plus_sign(470, 330, 18), minus_sign(530, 330, 18)], bg=2)),
    # ---------------------------------------------------------------- pay & work
    ("/sg/overtime-pay-calculator.html", "sg-overtime-pay", u("sg-overtime-pay", [
        p(moon(40, C["gold3"]), 640, 110), p(star(10, C["gold3"]), 560, 90), p(star(8, C["gold3"]), 700, 170),
        p(hdb(180, 220, C["ind"], seed=5), 250, G), shadow(470, G, 90), p(briefcase(150, 108, C["vio2"]), 470, 345),
        p(clock(62, C["ind2"]), 620, 300)], bg=7)),
    ("/sg/incomplete-month-salary-calculator.html", "sg-incomplete-month", u("sg-incomplete-month", [
        shadow(300, G, 100), p(calendar(190, 190, mark=(1, 1), marks2=((2, 1), (3, 1), (4, 1), (0, 2), (1, 2), (2, 2)), band=C["vio2"]), 300, 290, 1, -4),
        shadow(540, G, 90), p(banknote(140, 70, C["lav"]), 540, 350, 1, -6), p(banknote(140, 70, C["ind2"]), 548, 315, 1, 5),
        p(pie(60, (.6, .4)), 650, 200)], bg=5)),
    # ---------------------------------------------------------------- CPF & savings
    ("/sg/cpf-contribution-calculator.html", "sg-cpf-contribution", u("sg-cpf-contribution", [
        shadow(300, G, 110), p(shield(190, C["vio2"]), 300, 310), p(arrow(110, C["coral2"], -150, 14), 470, 200),
        p(arrow(110, C["sky2"], -30, 14), 470, 300), shadow(600, G, 80), p(jar(150, C["ind2"], .55), 600, G), p(coin(20), 600, 250)], bg=0)),
    ("/sg/retirement-savings-calculator.html", "sg-retirement-savings", u("sg-retirement-savings", [
        p(supertree(220, C["lav"]), 640, G), p(supertree(170, C["lilac"]), 720, G), p(sun(38), 160, 110),
        shadow(330, G, 120), p(beach_chair(), 330, G), p(hourglass(140, C["ind2"]), 500, 330), shadow(500, G, 50), p(coin(18), 560, 200)], bg=2)),
    ("/sg/savings-goal-calculator.html", "sg-savings-goal", u("sg-savings-goal", [
        shadow(290, G, 100), p(target(95), 290, 290), p(dart(130), 330, 260, 1, -30),
        p(ladder(200), 520, G), p(jar(130, C["ind2"], .45), 640, G), p(coin(18), 640, 230)], bg=6)),
    ("/sg/emergency-fund-calculator.html", "sg-emergency-fund", u("sg-emergency-fund", [
        p(cloud(190, C["lav"]), 330, 120), p(droplet(10), 270, 190), p(droplet(11), 330, 215), p(droplet(9), 390, 190), p(bolt(70, C["gold"]), 440, 180, .8, 10),
        shadow(330, G, 120), p(umbrella(120, C["vio2"]), 330, 300), shadow(580, G, 80), p(jar(140, C["ind"], .7), 580, G), p(lifebuoy(46), 660, 230)], bg=1)),
    ("/sg/compound-interest-calculator.html", "sg-compound-interest", u("sg-compound-interest", [
        p(snowball_curve(340, 200), 400, 300), p(coin(26), 620, 170), p(coin(20), 660, 120), sparkle(220, 140, 14, C["gold"]),
        p(orchid(44), 180, 300, 1, -10)], bg=3)),
    # ---------------------------------------------------------------- property
    ("/sg/stamp-duty-calculator.html", "sg-stamp-duty", u("sg-stamp-duty", [
        p(hdb(200, 230, C["ind2"], seed=2), 260, G), shadow(500, G, 100), p(doc(150, 190, 4, accent=C["vio"]), 500, 300, 1, 5),
        p(seal(34), 540, 360), p(key_icon(), 660, 200, .8, 25)], bg=4)),
    ("/sg/sellers-stamp-duty-calculator.html", "sg-sellers-stamp-duty", u("sg-sellers-stamp-duty", [
        p(apartment(150, 230), 250, G), shadow(460, G, 70), p(hourglass(150, C["vio2"]), 460, 320),
        p(calendar(130, 130, mark=(3, 2), band=C["coral"]), 620, 300, 1, 6), shadow(620, G, 60), p(tag(100, 64, C["ind2"]), 380, 170, 1, -14)], bg=6)),
    ("/sg/rent-vs-buy-calculator.html", "sg-rent-vs-buy", u("sg-rent-vs-buy", [
        p(hdb(170, 220, C["ind2"], seed=8), 250, G), p(shophouses(250, 3), 560, G), p(scales(200, -8, 120), 400, 250, .8),
        p(key_icon(), 690, 160, .7, 25)], bg=0)),
    ("/sg/loan-amortization-calculator.html", "sg-loan-amortization", u("sg-loan-amortization", [
        p(hdb(170, 200, C["ind"], seed=4), 260, G), p(stairs(5, 220, 150, C["lav"], down=True), 520, G),
        p(calendar(100, 100, mark=(0, 0), marks2=((1, 0), (2, 0)), band=C["vio2"]), 650, 160, .9, 8), p(coin(18), 440, 200)], bg=7)),
    # ---------------------------------------------------------------- debt & budget
    ("/sg/debt-payoff-calculator.html", "sg-debt-payoff", u("sg-debt-payoff", [
        shadow(300, G, 110), p(credit_card(180, 114, C["ind"]), 300, 300, 1, -12), p(scissors(1.1), 450, 250, 1, 20),
        p(chart_card(170, 130, "bars", "down", C["vio2"]), 610, 310, 1, 5), shadow(610, G, 70)], bg=3)),
    ("/sg/50-30-20-budget-calculator.html", "sg-50-30-20-budget", u("sg-50-30-20-budget", [
        shadow(250, G, 80), p(jar(150, C["ind"], .7), 250, G), shadow(400, G, 70), p(jar(130, C["coral"], .5), 400, G),
        shadow(540, G, 60), p(jar(110, C["sky2"], .35), 540, G), p(phone(90, 160), 670, 300, .9, 10)], bg=5)),
    ("/sg/inflation-calculator.html", "sg-inflation", u("sg-inflation", [
        shadow(270, G, 110), p(bowl_steam(170), 270, 360), p(balloon(42, C["vio2"]), 450, 160), p(balloon(32, C["lav"]), 510, 200),
        p(chart_card(170, 125, "line", "up", C["coral2"]), 620, 320, 1, -5), shadow(620, G, 60)], bg=1)),
    ("/sg/currency-converter.html", "sg-currency", u("sg-currency", [
        shadow(300, G, 100), p(globe(90), 300, 280), p(arrow(120, C["coral2"], -20, 14), 470, 210), p(arrow(120, C["sky2"], 160, 14), 470, 300),
        shadow(600, G, 80), p(banknote(140, 72, C["vio2"]), 600, 330, 1, -6), p(banknote(140, 72, C["lav"]), 610, 290, 1, 6), p(coin(22), 680, 200)], bg=2)),
    # ---------------------------------------------------------------- cars & transport
    ("/sg/fuel-cost-calculator.html", "sg-fuel-cost", u("sg-fuel-cost", [
        p(mbs(200, C["lav2"], .8), 640, 380), p(road(760), 400, 400), p(fuel_pump(180), 210, 372),
        p(car(220, C["ind2"]), 440, 340), p(droplet(18, C["gold"]), 300, 200)], bg=4, ground=False)),
    ("/sg/road-tax-calculator.html", "sg-road-tax", u("sg-road-tax", [
        p(road(760), 400, 400), p(car(240, C["vio2"]), 300, 340), p(plug(110), 500, 300, .9, -10),
        p(doc(120, 150, 4, accent=C["ind"]), 640, 270, 1, 6), p(seal(26), 670, 320)], bg=0, ground=False)),
    ("/sg/jb-trip-cost-causeway-cameras.html", "sg-jb-trip", u("sg-jb-trip", [
        p(causeway(720), 400, 360), p(car(170, C["ind2"]), 300, 334), p(car(150, C["coral2"]), 520, 334),
        p(map_card(150, 96), 650, 150, .9, 6), p(pin(80, C["vio"]), 650, 140, .7)], bg=2, ground=False)),
    # ---------------------------------------------------------------- everyday
    ("/sg/public-holidays-2027.html", "sg-public-holidays", u("sg-public-holidays", [
        p(mbs(200, C["lav"], .85), 560, G - 4), firework(470, 120, 42, C["gold"]), firework(660, 90, 34, C["pink"]),
        shadow(260, G, 100), p(calendar(180, 180, mark=(3, 2), marks2=((4, 2),), band=C["coral2"]), 260, 290, 1, -4),
        p(lantern(110, C["coral"]), 410, 210)], bg=7)),
    # ---------------------------------------------------------------- schemes
    ("/sg/benefits/", "sg-benefits", u("sg-benefits", [
        shadow(290, G, 140), p(family(C["vio2"]), 290, G), p(heart(32, C["coral"]), 470, 190),
        shadow(570, G, 70), p(doc(110, 140, 4, accent=C["ind"]), 570, 320, 1, 6), p(orchid(36), 660, 200), p(seal(24), 600, 360)], bg=5)),
    # ---------------------------------------------------------------- exams
    ("exam:sg/psle", "sg-exam-psle", u("sg-exam-psle", [
        shadow(280, G, 120), p(answer_card(170, 210), 280, 285, 1, -4), p(pencil(170), 300, 290, .8, 35),
        shadow(520, G, 100), p(books(180), 520, G), p(triangle_ruler(120), 650, 300, 1, 8), p(star(18, C["gold"]), 640, 160)], bg=3)),
    ("exam:sg/o-level", "sg-exam-o-level", u("sg-exam-o-level", [
        shadow(290, G, 120), p(exam_sheet(170, 220), 290, 280, 1, 4), p(flask(150), 470, 330),
        p(grad_cap(150), 610, 230, 1, 8), p(atom(48), 650, 340, .9)], bg=6)),
]
