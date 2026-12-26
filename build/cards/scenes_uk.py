"""영국(/uk/) 카드 그림 (2026-12-23) — scenes_intl.py 와 같은 규칙: 글자·숫자·얼굴 없음, 남보라·보라 계열, 갈색·초록 없음, 장면마다 다르게.
영국다운 소품(이 파일 안에만, 라벤더·보라·남색으로만): 공중전화 부스, 2층 버스, 시계탑(엘리자베스 타워), 테라스 하우스 줄,
대관람차(런던 아이), 원통형 우체통, 찻주전자, 빨랫줄, 비구름.
python3 /tmp/uk_work/render_uk.py [--write]   (card_images.json 은 다른 나라 담당도 쓰므로 쓰기 직전에 다시 읽어 합칠 것)"""
import math
from lib import *
from scenes_br import key_icon
from scenes_intl import seal, apartment, cash_register, stroller, laptop, pill, cup

SHEET = "/home/claude/redesign_shots/cards_sheet_uk.png"
COLS = 6
p = place
G = 392


def u(key, parts, **kw):
    return lambda: scene(key, parts, **kw)


def phone_box(h=230, col=None):  # K6-style kiosk: domed roof, glazing bars (no lettering)
    col = col or C["vio"]
    w = h * .38
    out = (f'<rect x="{-w / 2:.0f}" y="{-h:.0f}" width="{w:.0f}" height="{h:.0f}" rx="6" fill="{col}"/>'
           f'<path d="M{-w / 2 - 6:.0f} {-h:.0f}Q0 {-h - w * .45:.0f} {w / 2 + 6:.0f} {-h:.0f}z" fill="{C["ink2"]}"/>'
           f'<rect x="{-w * .38:.0f}" y="{-h * .9:.0f}" width="{w * .76:.0f}" height="{h * .08:.0f}" rx="3" fill="{C["lav2"]}"/>')
    gx, gy, gw, gh = -w * .36, -h * .78, w * .72, h * .62
    out += f'<rect x="{gx:.0f}" y="{gy:.0f}" width="{gw:.0f}" height="{gh:.0f}" rx="3" fill="{C["pale2"]}"/>'
    for i in range(1, 3):
        out += f'<path d="M{gx + gw * i / 3:.0f} {gy:.0f}v{gh:.0f}" stroke="{col}" stroke-width="5"/>'
    for j in range(1, 6):
        out += f'<path d="M{gx:.0f} {gy + gh * j / 6:.0f}h{gw:.0f}" stroke="{col}" stroke-width="4"/>'
    out += f'<rect x="{-w / 2 - 5:.0f}" y="-12" width="{w + 10:.0f}" height="12" rx="3" fill="{C["ink2"]}"/>'
    return out


def bus(w=300, col=None):  # double-decker bus, side view
    col = col or C["vio2"]
    h = w * .62
    out = (f'<rect x="{-w / 2:.0f}" y="{-h - 18:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{w * .06:.0f}" fill="{col}"/>'
           f'<rect x="{-w / 2:.0f}" y="{-h * .5 - 18:.0f}" width="{w:.0f}" height="{h * .07:.0f}" fill="{C["paper"]}" opacity=".8"/>')
    for row, y in ((0, -h * .9 - 18), (1, -h * .38 - 18)):
        n = 5 if row == 0 else 4
        x0 = -w * .44 + (0 if row == 0 else w * .2)
        ww = (w * .88 - (0 if row == 0 else w * .2)) / n
        for i in range(n):
            out += f'<rect x="{x0 + i * ww + 4:.0f}" y="{y:.0f}" width="{ww - 8:.0f}" height="{h * .24:.0f}" rx="5" fill="{C["pale2"]}"/>'
    out += f'<rect x="{-w * .44:.0f}" y="{-h * .38 - 18:.0f}" width="{w * .15:.0f}" height="{h * .38:.0f}" rx="4" fill="{C["ind"]}" opacity=".7"/>'
    for x in (-w * .3, w * .3):
        out += f'<circle cx="{x:.0f}" cy="-14" r="{w * .075:.0f}" fill="{C["ink"]}"/><circle cx="{x:.0f}" cy="-14" r="{w * .033:.0f}" fill="{C["lav"]}"/>'
    out += f'<circle cx="{w / 2 - 8:.0f}" cy="{-h * .2:.0f}" r="7" fill="{C["gold3"]}"/>'
    return out


def clock_tower(h=300, col=None):  # Elizabeth Tower silhouette with a clock face and spire
    col = col or C["ind2"]
    w = h * .2
    cy = -h * .74
    out = (f'<rect x="{-w / 2:.0f}" y="{-h * .82:.0f}" width="{w:.0f}" height="{h * .82:.0f}" fill="{col}"/>'
           f'<rect x="{-w * .62:.0f}" y="{-h * .86:.0f}" width="{w * 1.24:.0f}" height="{h * .06:.0f}" fill="{C["ink2"]}"/>'
           f'<path d="M{-w * .55:.0f} {-h * .86:.0f}L0 {-h * 1.08:.0f}L{w * .55:.0f} {-h * .86:.0f}z" fill="{C["ink2"]}"/>'
           f'<path d="M0 {-h * 1.08:.0f}v{-h * .07:.0f}" stroke="{C["ink2"]}" stroke-width="4"/>'
           f'<circle cy="{cy:.0f}" r="{w * .36:.0f}" fill="{C["paper"]}" stroke="{C["gold"]}" stroke-width="4"/>'
           f'<path d="M0 {cy:.0f}l0 {-w * .26:.0f}M0 {cy:.0f}l{w * .18:.0f} {w * .08:.0f}" stroke="{C["ink"]}" stroke-width="4" stroke-linecap="round"/>')
    for f in (.55, .4, .25, .1):
        out += f'<rect x="{-w * .3:.0f}" y="{-h * f:.0f}" width="{w * .6:.0f}" height="{h * .07:.0f}" rx="3" fill="{C["lav2"]}" opacity=".7"/>'
    return out


def terrace(n=4, w=90, cols=None):  # row of terraced houses with chimneys
    cols = cols or [C["lav"], C["vio2"], C["lav2"], C["ind2"], C["pale2"]]
    out = ''
    x0 = -n * w / 2
    h = w * 1.3
    for i in range(n):
        x = x0 + i * w
        c = cols[i % len(cols)]
        out += (f'<rect x="{x + w * .65:.0f}" y="{-h - w * .55:.0f}" width="{w * .14:.0f}" height="{w * .3:.0f}" fill="{C["ink2"]}"/>'
                f'<path d="M{x:.0f} {-h:.0f}L{x + w / 2:.0f} {-h - w * .4:.0f}L{x + w:.0f} {-h:.0f}z" fill="{C["ink2"]}"/>'
                f'<rect x="{x:.0f}" y="{-h:.0f}" width="{w:.0f}" height="{h:.0f}" fill="{c}" stroke="{C["paper"]}" stroke-width="3"/>'
                f'<rect x="{x + w * .14:.0f}" y="{-h * .82:.0f}" width="{w * .3:.0f}" height="{h * .22:.0f}" rx="3" fill="{C["paper"]}"/>'
                f'<rect x="{x + w * .56:.0f}" y="{-h * .82:.0f}" width="{w * .3:.0f}" height="{h * .22:.0f}" rx="3" fill="{C["paper"]}"/>'
                f'<rect x="{x + w * .14:.0f}" y="{-h * .42:.0f}" width="{w * .3:.0f}" height="{h * .42:.0f}" rx="3" fill="{C["ink"]}" opacity=".55"/>'
                f'<rect x="{x + w * .56:.0f}" y="{-h * .42:.0f}" width="{w * .3:.0f}" height="{h * .22:.0f}" rx="3" fill="{C["paper"]}"/>')
    return out


def ferris(r=120, col=None):  # observation wheel with pods (London Eye)
    col = col or C["ind2"]
    out = f'<path d="M{-r * .55:.0f} {r * 1.25:.0f}L0 0L{r * .55:.0f} {r * 1.25:.0f}" fill="none" stroke="{C["ink2"]}" stroke-width="9" stroke-linecap="round"/>'
    out += f'<circle r="{r}" fill="none" stroke="{col}" stroke-width="9"/>'
    for k in range(12):
        a = math.radians(k * 30)
        x, y = r * math.cos(a), r * math.sin(a)
        out += f'<path d="M0 0L{x:.0f} {y:.0f}" stroke="{C["lav"]}" stroke-width="3"/><ellipse cx="{x:.0f}" cy="{y:.0f}" rx="11" ry="8" fill="{C["vio2"]}"/>'
    return out + f'<circle r="12" fill="{C["gold"]}"/>'


def postbox(h=170, col=None):  # pillar box: cylinder, domed cap, slot
    col = col or C["coral2"]
    w = h * .42
    return (f'<rect x="{-w / 2:.0f}" y="{-h:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{w * .12:.0f}" fill="{col}"/>'
            f'<path d="M{-w / 2 - 6:.0f} {-h:.0f}Q0 {-h - w * .55:.0f} {w / 2 + 6:.0f} {-h:.0f}z" fill="{C["ink2"]}"/>'
            f'<rect x="{-w * .32:.0f}" y="{-h * .72:.0f}" width="{w * .64:.0f}" height="{h * .06:.0f}" rx="3" fill="{C["ink"]}"/>'
            f'<rect x="{-w * .24:.0f}" y="{-h * .52:.0f}" width="{w * .48:.0f}" height="{h * .2:.0f}" rx="4" fill="{C["paper"]}" opacity=".85"/>'
            f'<rect x="{-w / 2 - 4:.0f}" y="-10" width="{w + 8:.0f}" height="10" rx="3" fill="{C["ink2"]}"/>')


def teapot(w=150, col=None):
    col = col or C["lav"]
    r = w * .36
    return (f'<path d="M{r * .9:.0f} {-r * 1.1:.0f}C{r * 1.6:.0f} {-r * 1.6:.0f} {r * 1.8:.0f} {-r * 1.2:.0f} {r * 1.9:.0f} {-r * 1.55:.0f}" fill="none" stroke="{col}" stroke-width="{r * .22:.0f}" stroke-linecap="round"/>'
            f'<path d="M{-r * .85:.0f} {-r * 1.4:.0f}C{-r * 1.7:.0f} {-r * 1.5:.0f} {-r * 1.7:.0f} {-r * .5:.0f} {-r * .85:.0f} {-r * .6:.0f}" fill="none" stroke="{C["ind2"]}" stroke-width="{r * .16:.0f}"/>'
            f'<ellipse cy="{-r:.0f}" rx="{r:.0f}" ry="{r * .9:.0f}" fill="{col}"/>'
            f'<ellipse cy="{-r * 1.85:.0f}" rx="{r * .45:.0f}" ry="{r * .14:.0f}" fill="{C["ind2"]}"/><circle cy="{-r * 2.02:.0f}" r="{r * .12:.0f}" fill="{C["ind2"]}"/>'
            f'<path d="M{-r * .6:.0f} {-r:.0f}h{r * 1.2:.0f}" stroke="{C["paper"]}" stroke-width="6" stroke-linecap="round" opacity=".8"/>')


def washing_line(w=420):  # line between two poles with pegged clothes (no text)
    out = (f'<path d="M{-w / 2:.0f} 0V{-230}M{w / 2:.0f} 0V-230" stroke="{C["ink2"]}" stroke-width="9" stroke-linecap="round"/>'
           f'<path d="M{-w / 2:.0f} -220Q0 -185 {w / 2:.0f} -220" fill="none" stroke="{C["ink2"]}" stroke-width="3"/>')
    items = [(-w * .32, C["vio2"], 'shirt'), (-w * .08, C["sky"], 'towel'), (w * .14, C["pink"], 'sock'), (w * .32, C["lav"], 'towel')]
    for x, c, k in items:
        y = -204 + abs(x) / (w / 2) * -14
        if k == 'shirt':
            out += f'<path d="M{x - 36:.0f} {y:.0f}l-18 26l16 8v54h76v-54l16 -8l-18 -26z" fill="{c}"/>'
        elif k == 'towel':
            out += f'<rect x="{x - 28:.0f}" y="{y:.0f}" width="56" height="84" rx="4" fill="{c}"/><path d="M{x - 28:.0f} {y + 66:.0f}h56" stroke="{C["paper"]}" stroke-width="5"/>'
        else:
            out += f'<path d="M{x - 10:.0f} {y:.0f}v52q0 18 22 18h12v-16h-14v-54z" fill="{c}"/>'
        out += f'<rect x="{x - 4:.0f}" y="{y - 12:.0f}" width="8" height="18" rx="2" fill="{C["gold"]}"/>'
    return out


def rain_cloud(w=200):
    return p(cloud(w, C["lav"]), 0, 0) + ''.join(p(droplet(9), x, 70 + (i % 2) * 22) for i, x in enumerate((-60, -20, 20, 60)))


def swap_arrows(l=140):
    return p(arrow(l, C["vio"], 0, 14), 0, -22) + p(arrow(l, C["coral2"], 180, 14), 0, 22)


def plus_sign(x, y, s=22, col=None):
    col = col or C["coral2"]
    return f'<path d="M{x - s} {y}h{2 * s}M{x} {y - s}v{2 * s}" stroke="{col}" stroke-width="12" stroke-linecap="round"/>'


def minus_sign(x, y, s=22, col=None):
    col = col or C["sky2"]
    return f'<path d="M{x - s} {y}h{2 * s}" stroke="{col}" stroke-width="12" stroke-linecap="round"/>'


def tax_disc(r=46):
    return (f'<circle r="{r}" fill="{C["paper"]}" stroke="{C["vio"]}" stroke-width="7"/>'
            f'<circle r="{r * .68:.0f}" fill="none" stroke="{C["lav"]}" stroke-width="5"/>'
            f'<path d="M{-r * .4:.0f} 0h{r * .8:.0f}M{-r * .3:.0f} {r * .22:.0f}h{r * .6:.0f}" stroke="{C["ind2"]}" stroke-width="5" stroke-linecap="round"/>')


def bed(w=240, col=None):  # single bed with headboard, pillow and blanket
    col = col or C["vio2"]
    return (f'<rect x="{-w / 2:.0f}" y="{-w * .55:.0f}" width="{w * .08:.0f}" height="{w * .55:.0f}" rx="6" fill="{C["ink2"]}"/>'
            f'<rect x="{w / 2 - w * .06:.0f}" y="{-w * .3:.0f}" width="{w * .06:.0f}" height="{w * .3:.0f}" rx="5" fill="{C["ink2"]}"/>'
            f'<rect x="{-w / 2 + 6:.0f}" y="{-w * .3:.0f}" width="{w - 12:.0f}" height="{w * .12:.0f}" rx="8" fill="{C["paper"]}"/>'
            f'<rect x="{-w * .1:.0f}" y="{-w * .34:.0f}" width="{w * .56:.0f}" height="{w * .18:.0f}" rx="12" fill="{col}"/>'
            f'<ellipse cx="{-w * .3:.0f}" cy="{-w * .34:.0f}" rx="{w * .12:.0f}" ry="{w * .06:.0f}" fill="{C["lav2"]}"/>'
            f'<rect x="{-w / 2 + 6:.0f}" y="{-w * .18:.0f}" width="{w - 12:.0f}" height="{w * .08:.0f}" rx="4" fill="{C["ind2"]}"/>')


def thistle(h=120):  # Scottish thistle in violet
    return (f'<path d="M0 0V{-h * .55:.0f}" stroke="{C["ind2"]}" stroke-width="8"/>'
            f'<path d="M0 {-h * .3:.0f}q-30 -6 -40 -30M0 {-h * .4:.0f}q30 -6 40 -30" fill="none" stroke="{C["ind2"]}" stroke-width="7" stroke-linecap="round"/>'
            f'<ellipse cy="{-h * .62:.0f}" rx="{h * .2:.0f}" ry="{h * .14:.0f}" fill="{C["lav"]}"/>'
            + ''.join(f'<path d="M{x:.0f} {-h * .7:.0f}L{x * 1.4:.0f} {-h:.0f}" stroke="{C["vio"]}" stroke-width="7" stroke-linecap="round"/>' for x in (-18, -8, 0, 8, 18)))


def daffodil(h=120):  # Welsh daffodil in lavender/gold
    return (f'<path d="M0 0V{-h * .7:.0f}" stroke="{C["ind2"]}" stroke-width="7"/>'
            + ''.join(f'<ellipse cx="{24 * math.cos(math.radians(a)):.0f}" cy="{-h * .78 + 24 * math.sin(math.radians(a)):.0f}" rx="16" ry="10" '
                      f'transform="rotate({a} {24 * math.cos(math.radians(a)):.0f} {-h * .78 + 24 * math.sin(math.radians(a)):.0f})" fill="{C["gold3"]}"/>' for a in range(0, 360, 60))
            + f'<circle cy="{-h * .78:.0f}" r="15" fill="{C["gold"]}"/><circle cy="{-h * .78:.0f}" r="7" fill="{C["gold2"]}"/>')


def bars_up(w=180, h=130, col=None):
    return chart_card(w, h, "bars", "up", col or C["vio2"])


S_ = []


def add(url, key, parts, **kw):
    S_.append((url, key, u(key, parts, **kw)))


Q = lambda f: '/uk/%s.html' % f  # noqa

# ---------------------------------------------------------------- pay & work
add(Q('take-home-pay-calculator'), 'uk-take-home-pay', [
    p(terrace(3, 60), 610, G), shadow(250, G, 110), p(doc(150, 200, 5, accent=C["ind2"], check=True), 250, 290, 1, -5),
    shadow(430, G, 90), p(wallet(160, 110, C["ind"]), 430, 330, 1, 4), p(banknote(120, 62, C["vio2"]), 420, 240, .9, 10), p(coin(20), 530, 250)], bg=4)
add('/uk/salary/', 'uk-salary-by-amount', [
    shadow(230, G, 100), p(doc(130, 170, 4, accent=C["vio"]), 230, 300, 1, -8), p(doc(130, 170, 4, accent=C["ind2"]), 290, 290, 1, 4),
    p(bars_up(), 520, 300), shadow(520, G, 80), p(coin_stack(4), 680, 375)], bg=1)
add('/uk/hourly/', 'uk-hourly-pay', [
    shadow(260, G, 100), p(clock(95, C["ind"]), 260, 285), p(arrow(110, C["coral2"], 0, 14), 410, 290),
    p(coin_stack(5), 520, 372), p(bus(170, C["lav"]), 650, G)], bg=6)
add(Q('salary-to-hourly-calculator'), 'uk-salary-to-hourly', [
    shadow(250, G, 90), p(banknote(150, 78, C["vio2"]), 250, 310, 1, -6), p(swap_arrows(110), 420, 290),
    shadow(590, G, 90), p(stopwatch(80), 590, 290)], bg=3)
add(Q('holiday-entitlement-calculator'), 'uk-holiday-entitlement', [
    shadow(250, G, 100), p(calendar(170, 170, mark=(1, 2), marks2=((2, 2), (3, 2), (4, 2)), band=C["vio2"]), 250, 290, 1, -4),
    shadow(470, G, 90), p(suitcase(110, 140, C["ind2"]), 470, 330, 1, 4), p(beach_chair(), 640, G), p(sun(34), 640, 110)], bg=0)
add(Q('overtime-calculator'), 'uk-overtime', [
    p(moon(34, C["lav2"]), 160, 100), shadow(280, G, 110), p(time_clock(170), 280, 320),
    p(clock_tower(260, C["ind2"]), 500, G), p(coin_stack(4), 640, 372), sparkle(640, 200, 12, C["gold"])], bg=7)
add(Q('pay-rise-calculator'), 'uk-pay-rise', [
    shadow(260, G, 100), p(stairs(4, 200, 140, C["lav"], down=False), 260, G), p(arrow(150, C["coral2"], -45, 16), 300, 180),
    shadow(560, G, 90), p(wallet(150, 100, C["vio"]), 560, 340), p(banknote(110, 58, C["lav"]), 560, 260, .9, -8)], bg=2)
add(Q('pro-rata-salary-calculator'), 'uk-pro-rata', [
    shadow(270, G, 100), p(pie(95, parts=(.6, .4), cols=[C["vio2"], C["lav2"]]), 270, 280),
    shadow(500, G, 90), p(calendar(130, 130, mark=(0, 1), marks2=((1, 1), (2, 1)), band=C["ind2"]), 500, 300, 1, 5),
    p(briefcase(120, 90, C["ind"]), 650, 350)], bg=5)
add(Q('redundancy-pay-calculator'), 'uk-redundancy-pay', [
    shadow(260, G, 110), p(box(170, C["lav"]), 260, 345), p(doc(90, 120, 3, accent=C["vio"]), 260, 255, .9, -8),
    shadow(470, G, 70), p(envelope(130, 86, C["vio2"]), 470, 330, 1, 6), p(coin_stack(4), 620, 372), p(coin(20), 690, 300)], bg=3)
add(Q('notice-period-calculator'), 'uk-notice-period', [
    shadow(260, G, 90), p(envelope(160, 104, C["ind2"], open_=True), 260, 320), p(doc(100, 120, 3), 260, 250, .8, -4),
    shadow(500, G, 90), p(calendar(140, 140, mark=(0, 0), marks2=((0, 1), (0, 2), (0, 3)), band=C["coral2"]), 500, 300),
    p(postbox(150), 660, G)], bg=1)
add(Q('bonus-tax-calculator'), 'uk-bonus-tax', [
    shadow(270, G, 90), p(gift(130, C["vio2"], C["gold"]), 270, 330), minus_sign(420, 260, 24),
    shadow(560, G, 90), p(banknote(140, 74, C["lav"]), 560, 320, 1, 8), p(doc(90, 120, 3, accent=C["ind"]), 650, 280, .9, -6)], bg=4)
add(Q('minimum-wage-april-2027'), 'uk-national-living-wage', [
    shadow(260, G, 100), p(clock(85, C["vio"]), 260, 290), p(arrow(130, C["coral2"], -50, 16), 400, 230),
    p(coin_stack(6), 520, 368), p(coin_stack(4), 590, 374), p(phone_box(200), 670, G)], bg=6)
add(Q('minimum-wage-2027'), 'uk-minimum-wage-2027', [
    shadow(230, G, 90), p(calendar(150, 150, mark=(3, 0), band=C["vio2"]), 230, 300, 1, -5),
    p(bars_up(170, 120), 430, 300), shadow(430, G, 70), p(wallet(140, 96, C["ind"]), 620, 340, 1, 4)], bg=2)
# ---------------------------------------------------------------- tax
add(Q('income-tax-calculator'), 'uk-income-tax', [
    shadow(240, G, 100), p(doc(150, 190, 5, accent=C["vio"]), 240, 290, 1, -4), p(stairs(4, 200, 130, C["lav"], down=False), 470, G),
    p(clock_tower(270, C["ind2"]), 670, G)], bg=0)
add(Q('national-insurance-calculator'), 'uk-national-insurance', [
    shadow(260, G, 110), p(shield(170, C["ind2"]), 260, 300), p(credit_card(150, 96, C["vio2"]), 480, 300, 1, -8),
    p(person(130, C["vio"]), 640, G), shadow(640, G, 50)], bg=5)
add(Q('scottish-income-tax-calculator'), 'uk-scottish-income-tax', [
    p(mountain_flag(320), 300, G), p(thistle(150), 540, G), shadow(660, G, 60), p(doc(110, 140, 4, accent=C["vio"]), 660, 320, 1, 6)], bg=3)
add(Q('tax-code-calculator'), 'uk-tax-code', [
    shadow(270, G, 110), p(doc(160, 200, 5, accent=C["ind2"]), 270, 290, 1, -3), p(magnifier(55, C["vio"]), 330, 250),
    shadow(540, G, 80), p(envelope(140, 92, C["lav"]), 540, 330, 1, 5), p(key_icon(), 660, 230, .8, 30)], bg=7)
add(Q('marriage-allowance-calculator'), 'uk-marriage-allowance', [
    p(ring(46), 230, 260), p(ring(40), 290, 275), shadow(260, G, 80), p(heart(30, C["pink"]), 260, 170),
    p(arrow(120, C["vio"], 0, 14), 420, 290), shadow(590, G, 90), p(coin_stack(4), 570, 372), p(wallet(130, 90, C["ind2"]), 650, 340)], bg=6)
add(Q('sixty-percent-tax-trap-calculator'), 'uk-sixty-percent-trap', [
    shadow(270, G, 110), p(stairs(5, 220, 160, C["lav"], down=False), 270, G), p(warning(120, C["coral2"]), 300, 160),
    p(coin_stack(5), 520, 372), p(scissors(1.1), 620, 260, 1, 20)], bg=4)
add(Q('inheritance-tax-calculator'), 'uk-inheritance-tax', [
    shadow(250, G, 110), p(house(170, roof=C["vio"]), 250, G), p(scroll_diploma(170), 470, 300, 1, -6), shadow(470, G, 70),
    p(seal(30), 520, 330), p(family(C["ind2"]), 625, G)], bg=1)
add(Q('capital-gains-tax-calculator'), 'uk-capital-gains-tax', [
    shadow(250, G, 100), p(chart_card(180, 140, "line", "up", C["vio2"]), 250, 300), p(tag(110, 70, C["lav"]), 450, 250, 1, 12),
    p(coin_stack(4), 560, 372), p(doc(100, 130, 4, accent=C["ind"]), 660, 310, 1, 6), shadow(660, G, 50)], bg=0)
add(Q('dividend-tax-calculator'), 'uk-dividend-tax', [
    shadow(260, G, 110), p(coin_tree(230), 260, G), p(pie(70, parts=(.7, .3), cols=[C["vio2"], C["coral"]]), 480, 280),
    shadow(620, G, 70), p(receipt(100, 140), 620, 320, 1, -6)], bg=3)
add(Q('savings-interest-tax-calculator'), 'uk-savings-interest-tax', [
    shadow(260, G, 100), p(piggy(170, C["lav"]), 260, 340), p(coin(22), 260, 220), p(arrow(80, C["vio"], -90, 12), 260, 190),
    shadow(500, G, 80), p(bank(160), 500, G), p(doc(100, 130, 4, accent=C["coral2"]), 660, 310, 1, 6)], bg=5)
add(Q('savings-property-income-tax-2027'), 'uk-savings-rental-tax-2027', [
    shadow(220, G, 90), p(jar(140, C["ind"], .55), 220, G), p(terrace(3, 70), 440, G),
    p(calendar(110, 110, mark=(1, 0), band=C["vio2"]), 640, 300, 1, 6), shadow(640, G, 50)], bg=2)
add(Q('payments-on-account-calculator'), 'uk-payments-on-account', [
    shadow(250, G, 100), p(calendar(150, 150, mark=(0, 0), marks2=((3, 3),), band=C["vio2"]), 250, 300, 1, -4),
    p(coin_stack(3), 420, 375), p(coin_stack(3), 500, 375), p(laptop(200), 650, G)], bg=6)
add(Q('self-assessment-penalty-calculator'), 'uk-self-assessment-penalty', [
    shadow(250, G, 100), p(alarm_clock(70), 250, 300), p(warning(110, C["coral2"]), 420, 290),
    shadow(600, G, 90), p(doc(130, 170, 4, accent=C["coral2"]), 600, 300, 1, 5), p(envelope(100, 64, C["lav"]), 680, 350, .9, -10)], bg=7)
add(Q('vat-calculator'), 'uk-vat', [
    shadow(280, G, 130), p(cash_register(210), 280, G), p(tag(110, 72, C["vio2"]), 460, 210, 1, 14),
    p(receipt(96, 140), 610, 310, 1, -8), shadow(610, G, 50), plus_sign(450, 330, 18), minus_sign(510, 330, 18)], bg=0)
# ---------------------------------------------------------------- benefits
add('/uk/benefits/', 'uk-benefits', [
    p(terrace(3, 62), 620, G), shadow(270, G, 130), p(family(C["vio2"]), 270, G), p(heart(30, C["coral"]), 420, 180),
    shadow(470, G, 60), p(doc(100, 130, 4, accent=C["ind"]), 470, 320, 1, 6)], bg=7)
add(Q('child-benefit-calculator'), 'uk-child-benefit', [
    shadow(260, G, 110), p(stroller(190), 260, G), p(heart(24, C["pink"]), 270, 170),
    shadow(490, G, 70), p(envelope(130, 84, C["lav"]), 490, 330, 1, -5), p(coin_stack(4), 640, 372), p(coin(18), 700, 300)], bg=3)
add(Q('statutory-sick-pay-calculator'), 'uk-statutory-sick-pay', [
    shadow(280, G, 120), p(bed(), 280, G), p(pill(110, C["vio2"], C["lav"]), 470, 250, 1, -25),
    p(calendar(120, 120, mark=(1, 1), marks2=((2, 1), (3, 1)), band=C["coral"]), 620, 300, 1, 6), shadow(620, G, 60)], bg=5)
add(Q('maternity-pay-calculator'), 'uk-maternity-pay', [
    shadow(260, G, 110), p(stroller(200), 260, G), p(calendar(140, 140, mark=(0, 0), marks2=((1, 0), (2, 0), (3, 0), (0, 1)), band=C["pink"]), 490, 290, 1, 4),
    shadow(490, G, 60), p(coin_stack(4), 650, 372)], bg=6)
add(Q('paternity-pay-calculator'), 'uk-paternity-pay', [
    shadow(270, G, 120), p(family(C["ind2"]), 270, G), p(clock(60, C["vio"]), 470, 240),
    shadow(600, G, 80), p(wallet(140, 96, C["lav"]), 600, 340, 1, -4), p(coin(18), 600, 270)], bg=1)
add(Q('attendance-allowance-calculator'), 'uk-attendance-allowance', [
    shadow(270, G, 110), p(person(150, C["vio"]), 230, G), p(person(120, C["lav"]), 310, G), p(heart(26, C["coral"]), 270, 180),
    p(teapot(140), 520, G), shadow(520, G, 60), p(coin_stack(3), 660, 375)], bg=0)
add(Q('carers-allowance-calculator'), 'uk-carers-allowance', [
    shadow(280, G, 120), p(heart(70, C["vio2"]), 280, 260), p(person(110, C["ind2"]), 450, G), shadow(450, G, 40),
    p(cup(90), 580, G), p(calendar(110, 110, mark=(2, 2), band=C["lav"]), 680, 300, .9, 6)], bg=2)
add(Q('pip-calculator'), 'uk-pip', [
    shadow(260, G, 100), p(clipboard(150, 190), 260, 300), p(pill(100, C["ind2"], C["lav2"]), 440, 260, 1, 30),
    p(stethoscope(), 560, 300), p(coin_stack(4), 680, 372)], bg=4)
add(Q('new-style-jsa-calculator'), 'uk-new-style-jsa', [
    shadow(250, G, 90), p(briefcase(150, 110, C["ind"]), 250, 340), p(magnifier(55, C["vio"]), 400, 260),
    p(doc(110, 140, 4, accent=C["coral2"]), 540, 310, 1, -5), shadow(540, G, 60), p(bus(150, C["lav"]), 660, G)], bg=3)
# ---------------------------------------------------------------- property
add(Q('stamp-duty-calculator'), 'uk-stamp-duty', [
    shadow(260, G, 120), p(terrace(2, 90), 260, G), shadow(500, G, 80), p(doc(130, 170, 4, accent=C["ind2"]), 500, 300, 1, 5),
    p(seal(30), 535, 350), p(pen(170), 630, 260, .8, 40)], bg=4)
add(Q('lbtt-calculator'), 'uk-lbtt-scotland', [
    shadow(250, G, 110), p(house(170, roof=C["ind"]), 250, G), p(thistle(140), 430, G),
    shadow(600, G, 80), p(doc(120, 160, 4, accent=C["vio"]), 600, 300, 1, -5), p(seal(26), 630, 345)], bg=2)
add(Q('ltt-calculator'), 'uk-ltt-wales', [
    p(mountain_flag(280), 250, G), shadow(470, G, 100), p(house(160, roof=C["vio"]), 470, G), p(daffodil(140), 640, G)], bg=5)
add(Q('mortgage-calculator'), 'uk-mortgage', [
    shadow(250, G, 120), p(house(190, roof=C["vio"]), 250, G), p(key_icon(), 400, 200, .9, 25),
    p(calendar(120, 120, mark=(0, 0), marks2=((1, 0), (2, 0), (3, 0)), band=C["ind2"]), 560, 300, 1, 4), shadow(560, G, 60), p(coin_stack(4), 690, 372)], bg=0)
add('/uk/mortgage/', 'uk-mortgage-by-amount', [
    p(terrace(4, 72), 300, G), p(chart_card(160, 120, "bars", "down", C["vio2"]), 590, 300), shadow(590, G, 70)], bg=1)
add(Q('mortgage-affordability-calculator'), 'uk-how-much-can-i-borrow', [
    shadow(250, G, 100), p(scales(200, -8, 140), 250, G), p(house(120, roof=C["vio"]), 470, G), shadow(470, G, 70),
    p(magnifier(55, C["ind2"]), 620, 260), p(coin_stack(3), 680, 375)], bg=6)
add(Q('buy-to-let-mortgage-calculator'), 'uk-buy-to-let', [
    shadow(270, G, 120), p(apartment(150, 230), 270, G), p(key_icon(), 430, 220, .8, -20),
    p(chart_card(150, 110, "line", "up", C["ind2"]), 590, 300), shadow(590, G, 60)], bg=3)
add(Q('shared-ownership-calculator'), 'uk-shared-ownership', [
    shadow(260, G, 110), p(house(180, roof=C["ind2"]), 260, G), p(pie(70, parts=(.4, .6), cols=[C["vio2"], C["lav2"]]), 470, 260),
    p(person(120, C["vio"]), 620, G), p(person(100, C["lav"]), 680, G), shadow(650, G, 60)], bg=7)
add(Q('your-first-home-scheme-calculator'), 'uk-your-first-home', [
    shadow(270, G, 110), p(house(170, roof=C["coral2"]), 270, G), p(key_icon(), 430, 210, .9, 20), p(star(24, C["gold"]), 470, 140),
    p(coin_stack(3), 560, 375), p(doc(100, 130, 4, accent=C["ind"]), 670, 310, 1, 6), shadow(670, G, 50)], bg=2)
add(Q('rent-affordability-calculator'), 'uk-rent-affordability', [
    shadow(250, G, 110), p(apartment(140, 220), 250, G), p(wallet(150, 100, C["vio2"]), 450, 330), shadow(450, G, 70),
    p(pie(60), 620, 280)], bg=4)
add(Q('rent-vs-buy-calculator'), 'uk-rent-vs-buy', [
    shadow(230, G, 90), p(apartment(120, 200), 230, G), p(swap_arrows(120), 400, 280),
    shadow(580, G, 110), p(house(180, roof=C["vio"]), 580, G)], bg=5)
add(Q('rental-income-tax-calculator'), 'uk-rental-income-tax', [
    p(terrace(3, 78), 270, G), p(coin_stack(4), 480, 372), p(doc(110, 140, 4, accent=C["vio"]), 620, 310, 1, -5), shadow(620, G, 60)], bg=0)
add(Q('rent-a-room-relief-calculator'), 'uk-rent-a-room', [
    shadow(260, G, 120), p(bed(), 260, G), p(key_icon(), 450, 230, .8, 10), shadow(600, G, 80), p(house(150, roof=C["ind2"]), 600, G)], bg=6)
# ---------------------------------------------------------------- savings & pensions
add(Q('isa-calculator'), 'uk-isa', [
    shadow(260, G, 110), p(jar(170, C["vio2"], .6), 260, G), p(coin(20), 260, 200), p(snowball_curve(240, 150), 520, 300)], bg=1)
add(Q('lifetime-isa-calculator'), 'uk-lifetime-isa', [
    shadow(250, G, 100), p(piggy(170, C["ind2"]), 250, 340), plus_sign(400, 240, 22), p(coin(24), 450, 200),
    shadow(600, G, 100), p(house(160, roof=C["vio"]), 600, G)], bg=3)
add(Q('savings-goal-calculator'), 'uk-savings-goal', [
    shadow(300, G, 100), p(target(90), 300, 280), p(dart(130), 340, 250, 1, -30),
    p(jar(140, C["ind2"], .5), 560, G), p(coin(18), 560, 230), p(phone_box(200, C["vio2"]), 690, G)], bg=5)
add(Q('emergency-fund-calculator'), 'uk-emergency-fund', [
    p(rain_cloud(200), 380, 110), shadow(380, G, 130), p(umbrella(120, C["vio2"]), 380, 300), p(piggy(150, C["ind2"]), 380, 350),
    p(lifebuoy(60), 640, 300)], bg=6)
add(Q('net-worth-calculator'), 'uk-net-worth', [
    shadow(270, G, 110), p(scales(210, 6, 150), 270, G), p(house(110, roof=C["vio"]), 470, G), shadow(470, G, 60),
    p(car(150, C["lav"]), 600, 360)], bg=0)
add(Q('retirement-savings-calculator'), 'uk-retirement-savings', [
    p(sun(40), 180, 110), shadow(300, G, 110), p(hourglass(170, C["ind2"]), 300, 300),
    shadow(520, G, 110), p(beach_chair(), 520, G), p(teapot(110, C["vio2"]), 680, G)], bg=2)
add(Q('state-pension-calculator'), 'uk-state-pension', [
    shadow(260, G, 110), p(person(150, C["ind2"]), 260, G), p(calendar(130, 130, mark=(2, 3), band=C["vio2"]), 440, 290, 1, -5), shadow(440, G, 60),
    p(postbox(160), 600, G), p(coin_stack(4), 700, 372)], bg=4)
add(Q('pension-tax-relief-calculator'), 'uk-pension-tax-relief', [
    shadow(260, G, 100), p(jar(150, C["vio"], .7), 260, G), plus_sign(260, 170, 20),
    p(arrow(120, C["coral2"], 0, 14), 410, 290), p(coin_stack(5), 560, 372), p(hourglass(130, C["lav"]), 680, 330)], bg=7)
add(Q('compound-interest-calculator'), 'uk-compound-interest', [
    p(snowball_curve(340, 200), 400, 300), p(coin(26), 620, 170), p(coin(20), 660, 120), sparkle(200, 140, 14, C["gold"]),
    p(ferris(70, C["vio"]), 170, 280)], bg=1)
# ---------------------------------------------------------------- loans & budget
add(Q('student-loan-repayment-calculator'), 'uk-student-loan', [
    shadow(250, G, 110), p(grad_cap(170), 250, 250), p(books(160), 250, G), p(stairs(4, 180, 120, C["lav"], down=True), 470, G),
    p(doc(100, 130, 4, accent=C["vio"]), 660, 310, 1, 6), shadow(660, G, 50)], bg=3)
add('/uk/student-loan/', 'uk-student-loan-guides', [
    shadow(270, G, 110), p(lined_paper(180, 220, squiggle=True), 270, 290, 1, -4), p(grad_cap(140), 470, 230, 1, 6),
    p(magnifier(50, C["vio"]), 620, 290)], bg=5)
add(Q('student-maintenance-loan-calculator'), 'uk-maintenance-loan', [
    shadow(250, G, 110), p(laptop(190), 250, G), p(books(150), 450, G), p(wallet(120, 84, C["vio2"]), 620, 340), p(coin(18), 620, 270)], bg=0)
add(Q('credit-card-repayment-calculator'), 'uk-credit-card-repayment', [
    shadow(280, G, 110), p(credit_card(180, 114, C["ind"]), 280, 300, 1, -12), p(scissors(1.1), 440, 250, 1, 20),
    p(chart_card(170, 130, "bars", "down", C["vio2"]), 610, 310, 1, 5), shadow(610, G, 70)], bg=7)
add(Q('loan-calculator'), 'uk-personal-loan', [
    shadow(250, G, 110), p(bank(180), 250, G), p(stairs(5, 220, 150, C["lav"], down=True), 500, G),
    p(calendar(100, 100, mark=(0, 0), marks2=((1, 0), (2, 0)), band=C["vio2"]), 650, 160, .9, 8)], bg=4)
add(Q('50-30-20-budget-calculator'), 'uk-50-30-20-budget', [
    shadow(280, G, 110), p(pie(105), 280, 280), shadow(480, G, 50), p(jar(110, C["ind"], .7), 480, G),
    shadow(580, G, 45), p(jar(100, C["coral"], .5), 580, G), shadow(670, G, 40), p(jar(90, C["sky2"], .35), 670, G)], bg=1)
add(Q('inflation-calculator'), 'uk-inflation', [
    shadow(280, G, 130), p(cart(210), 280, G - 4), p(balloon(42, C["vio2"]), 450, 160), p(balloon(32, C["lav"]), 510, 200),
    p(teapot(120, C["ind2"]), 640, G), shadow(640, G, 50)], bg=2)
# ---------------------------------------------------------------- motoring
add(Q('car-tax-calculator'), 'uk-car-tax', [
    p(road(760), 400, 400), p(car(260, C["vio2"]), 330, 330), p(tax_disc(48), 560, 220), p(receipt(90, 130), 660, 320, .9, 8)], bg=6, ground=False)
add(Q('company-car-tax-calculator'), 'uk-company-car-tax', [
    p(road(760), 400, 400), p(building(110, 220, C["lav"]), 170, 372), p(car(240, C["ind2"]), 400, 330), p(briefcase(110, 80, C["vio"]), 620, 320)], bg=3, ground=False)
add(Q('ev-salary-sacrifice-calculator'), 'uk-ev-salary-sacrifice', [
    p(road(760), 400, 400), p(car(230, C["vio2"]), 280, 330), p(plug(120), 470, 300), p(bolt(100, C["gold"]), 560, 220), p(wallet(120, 84, C["ind"]), 680, 330)], bg=0, ground=False)
add(Q('mileage-allowance-calculator'), 'uk-mileage-allowance', [
    p(road(760), 400, 400), p(car(220, C["ind2"]), 260, 340), p(map_card(160, 104), 520, 200, 1, -6), p(coin_stack(4), 650, 372)], bg=5, ground=False)
add(Q('pcp-car-finance-calculator'), 'uk-pcp-car-finance', [
    shadow(280, G, 140), p(car(250, C["lav"]), 280, 360), p(key_icon(), 470, 220, .9, 30),
    p(calendar(120, 120, mark=(0, 0), marks2=((1, 0), (2, 0), (3, 0)), band=C["vio2"]), 620, 300, 1, 5), shadow(620, G, 60)], bg=2)
add(Q('fuel-cost-calculator'), 'uk-fuel-cost', [
    p(road(760), 400, 400), p(fuel_pump(180), 210, 372), p(car(220, C["vio"]), 450, 340), p(map_card(150, 96), 650, 150, .9, 6)], bg=4, ground=False)
add(Q('london-driving-cost-traffic-cameras'), 'uk-london-driving', [
    p(road(760), 400, 400), p(ferris(95, C["lav"]), 190, 250), p(bus(240, C["vio2"]), 450, 372), p(clock_tower(240, C["ind2"]), 680, 372)], bg=7, ground=False)
# ---------------------------------------------------------------- business
add(Q('self-employed-tax-calculator'), 'uk-self-employed-tax', [
    shadow(250, G, 110), p(laptop(200), 250, G), p(cup(80), 400, G), p(receipt(100, 140), 530, 310, 1, -8), shadow(530, G, 50),
    p(doc(110, 140, 4, accent=C["vio"]), 660, 300, 1, 6)], bg=1)
add(Q('corporation-tax-calculator'), 'uk-corporation-tax', [
    shadow(250, G, 100), p(building(120, 250, C["ind2"]), 250, G), p(building(90, 180, C["lav"]), 350, G),
    p(pie(70, parts=(.75, .25), cols=[C["vio2"], C["coral"]]), 530, 280), p(coin_stack(4), 660, 372)], bg=3)
add(Q('stocks-dividend-salary-director-calculator'), 'uk-salary-vs-dividends', [
    shadow(250, G, 100), p(scales(210, -6, 150), 250, G), p(banknote(120, 62, C["vio2"]), 210, 210, .8),
    p(coin_tree(200), 500, G), p(briefcase(120, 88, C["ind"]), 660, 345)], bg=6)
# ---------------------------------------------------------------- everyday tools
add(Q('currency-converter'), 'uk-currency', [
    shadow(240, G, 90), p(coin(60), 240, 300), p(swap_arrows(140), 410, 280),
    shadow(590, G, 90), p(banknote(150, 78, C["vio2"]), 590, 330, 1, -5), p(banknote(150, 78, C["lav"]), 600, 300, 1, 5), p(globe(55), 410, 160)], bg=3)
add(Q('public-holidays-2027'), 'uk-bank-holidays', [
    shadow(250, G, 100), p(calendar(180, 180, mark=(2, 3), marks2=((3, 3), (4, 3)), band=C["coral"]), 250, 290, 1, -4),
    shadow(460, G, 90), p(suitcase(110, 140, C["ind2"]), 460, 330, 1, 4), p(bus(200, C["vio2"]), 650, G)], bg=0)
add(Q('days-between-dates-calculator'), 'uk-days-between-dates', [
    shadow(230, G, 80), p(calendar(140, 140, mark=(1, 1), band=C["vio2"]), 230, 300, 1, -6), p(arrow(150, C["coral2"], 0, 14), 400, 290),
    shadow(580, G, 80), p(calendar(140, 140, mark=(4, 3), band=C["ind2"]), 580, 300, 1, 5)], bg=5)
add(Q('electricity-cost-calculator'), 'uk-electricity-cost', [
    shadow(250, G, 90), p(bulb(170, C["gold3"]), 250, 330), p(meter(70), 430, 290), shadow(600, G, 90), p(washing_machine(140), 600, G)], bg=2)
add(Q('ev-charging-carbon-calculator'), 'uk-ev-charging', [
    p(moon(30, C["lav2"]), 150, 90), shadow(300, G, 130), p(car(230, C["vio2"]), 300, 350), p(plug(110), 480, 300),
    p(clock(55, C["ind2"]), 620, 230), p(bolt(90, C["gold"]), 690, 330)], bg=7)
add(Q('washing-drying-forecast'), 'uk-washing-line', [
    p(sun(40), 660, 100), p(cloud(150, C["lav2"]), 520, 110), p(washing_line(440), 400, G)], bg=3)
add(Q('crime-rate-by-postcode'), 'uk-crime-near-me', [
    p(map_card(260, 170), 300, 260, 1, -4), p(pin(110, C["coral2"]), 340, 220), p(shield(140, C["ind2"]), 560, 320), shadow(560, G, 60),
    p(terrace(2, 60), 690, G)], bg=4)
add(Q('aurora-forecast'), 'uk-northern-lights', [
    f'<rect x="40" y="40" width="720" height="250" rx="30" fill="{C["ink"]}"/>',
    *[f'<path d="M{80 + i * 10} {180 + i * 34}C200 {110 + i * 34} 380 {230 + i * 34} 520 {170 + i * 34}S700 {140 + i * 34} 740 {180 + i * 34}" fill="none" stroke="{c}" stroke-width="{24 - i * 6}" stroke-linecap="round" opacity="{o}"/>'
      for i, (c, o) in enumerate(((C["vio2"], .75), (C["sky"], .6), (C["pink"], .45)))],
    p(mountain_flag(340), 260, G), p(thistle(120), 600, G), p(moon(26, C["lav2"]), 680, 90), sparkle(150, 80, 7, C["white"]), sparkle(420, 70, 7, C["white"])], bg=7)
# ---------------------------------------------------------------- family & health (common)
add(Q('free-childcare-hours-calculator'), 'uk-free-childcare-hours', [
    shadow(250, G, 110), p(stroller(180), 250, G), p(clock(70, C["vio"]), 440, 250), p(books(130), 600, G), p(star(20, C["gold"]), 690, 200)], bg=1)
add(Q('tax-free-childcare-calculator'), 'uk-tax-free-childcare', [
    shadow(260, G, 100), p(piggy(160, C["lav"]), 260, 340), plus_sign(400, 250, 20), p(family(C["vio2"]), 560, G), shadow(560, G, 100)], bg=6)
add(Q('mounjaro-dose-calculator'), 'uk-mounjaro-dose', [
    shadow(260, G, 100), p(pill(150, C["vio2"], C["lav2"]), 260, 290, 1, -30), p(calendar(140, 140, mark=(0, 0), marks2=((0, 1), (0, 2), (0, 3)), band=C["ind2"]), 470, 290),
    shadow(470, G, 60), p(stethoscope(), 640, 300)], bg=0)
# ---------------------------------------------------------------- exams & UCAS
add(Q('ucas-points-calculator'), 'uk-ucas-points', [
    shadow(260, G, 110), p(ladder(220), 260, G), p(grad_cap(150), 280, 160, 1, 8),
    p(scroll_diploma(170), 500, 310, 1, -6), shadow(500, G, 70), p(star(22, C["gold"]), 640, 170), p(clock_tower(220, C["lav"]), 690, G)], bg=2)
add(Q('ib-ucas-points-calculator'), 'uk-ib-ucas-points', [
    shadow(260, G, 100), p(globe(80), 260, 280), p(arrow(120, C["vio"], 0, 14), 420, 290), p(grad_cap(150), 580, 260), p(books(140), 600, G)], bg=4)
add(Q('btec-t-level-ucas-points-calculator'), 'uk-btec-t-level-ucas', [
    shadow(250, G, 100), p(hard_hat(150, C["vio2"]), 250, 340), p(laptop(170), 440, G), p(grad_cap(130), 620, 250, 1, -6), p(star(18, C["gold"]), 690, 160)], bg=5)
add('exam:uk/a-level-physics-aqa-7408', 'uk-exam-a-level-physics', [
    shadow(270, G, 110), p(answer_card(170, 210), 270, 285, 1, -4), p(pencil(160), 280, 300, .8, 35),
    p(atom(55), 500, 230), p(bolt(90, C["gold"]), 520, 340), shadow(640, G, 60), p(magnifier(45, C["ind2"]), 650, 300)], bg=3)
add('exam:uk/gcse-grade-boundaries-aqa', 'uk-exam-gcse-boundaries', [
    shadow(260, G, 110), p(exam_sheet(170, 220), 260, 280, 1, 4), p(stairs(5, 200, 150, C["lav"], down=False), 500, G), p(star(22, C["gold"]), 650, 160)], bg=1)
add('exam:uk/a-level-grade-boundaries-aqa', 'uk-exam-a-level-boundaries', [
    shadow(270, G, 110), p(grad_cap(170), 270, 240), p(books(160), 270, G), p(bars_up(170, 130), 520, 300), shadow(520, G, 70), p(clock_tower(200, C["lav"]), 690, G)], bg=6)
add('exam:uk/gcse-english-language-aqa-8700', 'uk-exam-gcse-english', [
    shadow(270, G, 110), p(lined_paper(190, 230, squiggle=True), 270, 285, 1, -4), p(pen(170), 300, 300, .8, 35),
    p(books(160), 520, G), p(ink_pot(), 660, G)], bg=0)

SCENES = S_
