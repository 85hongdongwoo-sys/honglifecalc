"""캐나다(/ca/) 카드 그림 (2026-12-24) — scenes_intl.py 와 같은 규칙: 글자·숫자·얼굴 없음, 남보라·보라 계열, 갈색·초록 없음, 장면마다 다르게.
캐나다다운 소품(이 파일 안에만, 라벤더·보라·남색·산호색으로만): 단풍잎, 토론토 전망탑, 카누, 통나무 오두막, 로키산맥, 이눅슈크(돌 쌓기),
열한 모서리 동전(루니), 무스 실루엣, 눈송이, 의사당 탑.
python3 /tmp/ca_work/render_ca.py [--write]   (card_images.json 은 다른 나라 담당도 쓰므로 쓰기 직전에 다시 읽어 합칠 것)"""
import math
from lib import *
from scenes_br import key_icon
from scenes_intl import seal, apartment, cash_register, stroller, laptop, pill, cup, bed, basket

SHEET = "/home/claude/redesign_shots/cards_sheet_ca.png"
COLS = 6
p = place
G = 392


def u(key, parts, **kw):
    return lambda: scene(key, parts, **kw)


ML = [(0, -1), (.13, -.72), (.32, -.8), (.25, -.42), (.55, -.58), (.5, -.42), (.85, -.45), (.7, -.2), (.82, -.12), (.45, .12), (.52, .3),
      (.06, .2), (.06, .62), (-.06, .62), (-.06, .2), (-.52, .3), (-.45, .12), (-.82, -.12), (-.7, -.2), (-.85, -.45), (-.5, -.42), (-.55, -.58),
      (-.25, -.42), (-.32, -.8), (-.13, -.72)]


def maple(r=60, col=None):  # maple leaf (simplified, coral or violet)
    col = col or C["coral2"]
    return '<path d="M%sz" fill="%s"/>' % ('L'.join('%.0f %.0f' % (x * r, y * r) for x, y in ML), col)


def tower(h=320, col=None):  # slender observation tower with a pod and antenna
    col = col or C["ind2"]
    w = h * .07
    pod = -h * .62
    return (f'<path d="M{-w:.0f} 0L{-w * .35:.0f} {pod:.0f}H{w * .35:.0f}L{w:.0f} 0z" fill="{col}"/>'
            f'<ellipse cy="{pod:.0f}" rx="{w * 1.9:.0f}" ry="{h * .045:.0f}" fill="{C["ink2"]}"/>'
            f'<rect x="{-w * 1.5:.0f}" y="{pod - h * .02:.0f}" width="{w * 3:.0f}" height="{h * .02:.0f}" fill="{C["lav2"]}"/>'
            f'<ellipse cy="{pod - h * .1:.0f}" rx="{w * .8:.0f}" ry="{h * .02:.0f}" fill="{C["ink2"]}"/>'
            f'<path d="M0 {pod - h * .04:.0f}V{-h:.0f}" stroke="{C["ink2"]}" stroke-width="{max(3, w * .35):.0f}" stroke-linecap="round"/>')


def canoe(w=260, col=None):  # canoe with raised bow and stern, thwarts and a paddle
    col = col or C["coral2"]
    h = w * .2
    return (f'<path d="M{-w / 2:.0f} {-h * 1.5:.0f}Q{-w * .42:.0f} {h * .6:.0f} 0 {h * .6:.0f}Q{w * .42:.0f} {h * .6:.0f} {w / 2:.0f} {-h * 1.5:.0f}'
            f'Q{w * .3:.0f} {-h * .55:.0f} 0 {-h * .55:.0f}Q{-w * .3:.0f} {-h * .55:.0f} {-w / 2:.0f} {-h * 1.5:.0f}z" fill="{col}"/>'
            f'<path d="M{-w * .46:.0f} {-h * 1.1:.0f}Q{-w * .3:.0f} {-h * .35:.0f} 0 {-h * .35:.0f}Q{w * .3:.0f} {-h * .35:.0f} {w * .46:.0f} {-h * 1.1:.0f}" fill="none" stroke="{C["paper"]}" stroke-width="5" opacity=".85"/>'
            + ''.join(f'<path d="M{x:.0f} {-h * .62:.0f}v{h * .5:.0f}" stroke="{C["ink2"]}" stroke-width="6" stroke-linecap="round"/>' for x in (-w * .18, w * .18))
            + f'<path d="M{w * .02:.0f} {-h * 3:.0f}L{w * .26:.0f} {h * .3:.0f}" stroke="{C["ink2"]}" stroke-width="7" stroke-linecap="round"/>'
            f'<ellipse cx="{w * .27:.0f}" cy="{h * .55:.0f}" rx="{w * .035:.0f}" ry="{h * .6:.0f}" fill="{C["ink2"]}" transform="rotate(-24 {w * .27:.0f} {h * .55:.0f})"/>')


def water(w=600, y=0):
    return ''.join(f'<path d="M{-w / 2 + i * 40:.0f} {y + (i % 3) * 18:.0f}q20 -10 40 0" fill="none" stroke="{C["sky"]}" stroke-width="5" stroke-linecap="round" opacity=".7"/>'
                   for i in range(int(w / 40)))


def cabin(w=190, col=None):  # cabin with stacked log lines and a chimney (lavender, not brown)
    col = col or C["lav"]
    h = w * .55
    out = (f'<rect x="{w * .22:.0f}" y="{-h - w * .38:.0f}" width="{w * .1:.0f}" height="{w * .26:.0f}" fill="{C["ink2"]}"/>'
           f'<path d="M{-w * .6:.0f} {-h:.0f}L0 {-h - w * .42:.0f}L{w * .6:.0f} {-h:.0f}z" fill="{C["ind"]}"/>'
           f'<rect x="{-w / 2:.0f}" y="{-h:.0f}" width="{w:.0f}" height="{h:.0f}" fill="{col}"/>')
    for i in range(1, 5):
        out += f'<path d="M{-w / 2:.0f} {-h * i / 5:.0f}h{w:.0f}" stroke="{C["vio2"]}" stroke-width="3" opacity=".6"/>'
    out += (f'<rect x="{-w * .12:.0f}" y="{-h * .62:.0f}" width="{w * .24:.0f}" height="{h * .62:.0f}" rx="4" fill="{C["ink2"]}"/>'
            f'<rect x="{w * .22:.0f}" y="{-h * .7:.0f}" width="{w * .2:.0f}" height="{h * .3:.0f}" rx="3" fill="{C["gold3"]}"/>')
    return out


def rockies(w=420, col=None):  # mountain range with snow caps
    col = col or C["ind2"]
    out = ''
    for x, hh, c in ((-w * .28, w * .45, C["lav"]), (w * .05, w * .62, col), (w * .3, w * .4, C["vio2"])):
        b = w * .3
        out += (f'<path d="M{x - b:.0f} 0L{x:.0f} {-hh:.0f}L{x + b:.0f} 0z" fill="{c}"/>'
                f'<path d="M{x - b * .3:.0f} {-hh * .7:.0f}L{x:.0f} {-hh:.0f}L{x + b * .3:.0f} {-hh * .7:.0f}l{-b * .12:.0f} {hh * .06:.0f}l{-b * .1:.0f} {-hh * .05:.0f}l{-b * .1:.0f} {hh * .06:.0f}z" fill="{C["white"]}"/>')
    return out


def inukshuk(h=200, col=None):  # stacked stone figure (no face)
    col = col or C["ind2"]
    s = h / 10
    st = [(-2.2 * s, -3 * s, 1.6 * s, 3 * s), (.6 * s, -3 * s, 1.6 * s, 3 * s), (-2.6 * s, -4.2 * s, 5.2 * s, 1.2 * s),
          (-1.4 * s, -6.2 * s, 2.8 * s, 2 * s), (-4.4 * s, -7.4 * s, 8.8 * s, 1.2 * s), (-1.1 * s, -9.6 * s, 2.2 * s, 2.2 * s)]
    cols = [col, C["vio2"], C["ink2"], C["lav"], col, C["vio"]]
    return ''.join(f'<rect x="{x:.0f}" y="{y:.0f}" width="{ww:.0f}" height="{hh:.0f}" rx="{s * .4:.0f}" fill="{c}"/>' for (x, y, ww, hh), c in zip(st, cols))


def loonie(r=50):  # eleven-sided gold coin with a small bird silhouette
    pts = 'L'.join('%.0f %.0f' % (r * math.cos(math.radians(-90 + k * 360 / 11)), r * math.sin(math.radians(-90 + k * 360 / 11))) for k in range(11))
    bird = (f'<path d="M{-r * .45:.0f} {r * .1:.0f}Q{-r * .1:.0f} {-r * .12:.0f} {r * .3:.0f} {r * .05:.0f}L{r * .42:.0f} {-r * .14:.0f}'
            f'L{r * .5:.0f} {-r * .1:.0f}L{r * .4:.0f} {r * .12:.0f}Q{0:.0f} {r * .32:.0f} {-r * .45:.0f} {r * .1:.0f}z" fill="{C["gold2"]}"/>')
    return (f'<path d="M{pts}z" fill="{C["gold"]}" stroke="{C["gold2"]}" stroke-width="{r * .08:.0f}"/>'
            f'<circle r="{r * .72:.0f}" fill="none" stroke="{C["gold3"]}" stroke-width="{r * .06:.0f}"/>' + bird
            + f'<path d="M{-r * .5:.0f} {r * .38:.0f}h{r:.0f}" stroke="{C["gold2"]}" stroke-width="{r * .06:.0f}" stroke-linecap="round"/>')


def moose(w=220, col=None):  # side silhouette with palmate antlers
    col = col or C["ink2"]
    s = w / 220
    body = (f'<path d="M-80 -120Q-20 -140 50 -120Q70 -110 72 -90L72 -40H58L56 -86Q10 -78 -40 -86L-46 -40H-60L-64 -90Q-92 -96 -80 -120z" '
            f'transform="scale({s:.2f})" fill="{col}"/>'
            f'<path d="M50 -120Q70 -150 92 -146Q110 -140 112 -120Q106 -108 90 -112Q76 -114 66 -104z" transform="scale({s:.2f})" fill="{col}"/>'
            f'<path d="M86 -146Q70 -190 50 -176Q62 -168 60 -160Q70 -160 78 -150z M92 -148Q110 -194 132 -178Q120 -172 122 -162Q112 -160 100 -146z" '
            f'transform="scale({s:.2f})" fill="{C["vio"]}"/>')
    return body


def snowflake(r=30, col=None):
    col = col or C["white"]
    out = ''
    for k in range(6):
        a = math.radians(k * 60)
        x, y = r * math.cos(a), r * math.sin(a)
        out += f'<path d="M0 0L{x:.0f} {y:.0f}" stroke="{col}" stroke-width="{max(3, r * .12):.0f}" stroke-linecap="round"/>'
        bx, by = x * .6, y * .6
        for d in (-1, 1):
            b = a + d * math.radians(40)
            out += f'<path d="M{bx:.0f} {by:.0f}l{r * .3 * math.cos(b):.0f} {r * .3 * math.sin(b):.0f}" stroke="{col}" stroke-width="{max(2, r * .09):.0f}" stroke-linecap="round"/>'
    return out


def peace_tower(h=260, col=None):  # parliament tower with a clock and copper-free (violet) roof
    col = col or C["lav"]
    w = h * .22
    cy = -h * .66
    return (f'<rect x="{-w / 2:.0f}" y="{-h * .8:.0f}" width="{w:.0f}" height="{h * .8:.0f}" fill="{col}"/>'
            f'<path d="M{-w * .55:.0f} {-h * .8:.0f}L0 {-h * 1.05:.0f}L{w * .55:.0f} {-h * .8:.0f}z" fill="{C["ind2"]}"/>'
            f'<path d="M0 {-h * 1.05:.0f}v{-h * .08:.0f}" stroke="{C["ink2"]}" stroke-width="4"/>'
            f'<circle cy="{cy:.0f}" r="{w * .32:.0f}" fill="{C["paper"]}" stroke="{C["gold"]}" stroke-width="4"/>'
            f'<path d="M0 {cy:.0f}l0 {-w * .22:.0f}M0 {cy:.0f}l{w * .16:.0f} {w * .06:.0f}" stroke="{C["ink"]}" stroke-width="4" stroke-linecap="round"/>'
            + ''.join(f'<rect x="{-w * .3:.0f}" y="{-h * f:.0f}" width="{w * .22:.0f}" height="{h * .1:.0f}" rx="{w * .1:.0f}" fill="{C["ind"]}" opacity=".6"/>'
                      f'<rect x="{w * .08:.0f}" y="{-h * f:.0f}" width="{w * .22:.0f}" height="{h * .1:.0f}" rx="{w * .1:.0f}" fill="{C["ind"]}" opacity=".6"/>' for f in (.48, .28)))


def swap_arrows(l=140):
    return p(arrow(l, C["vio"], 0, 14), 0, -22) + p(arrow(l, C["coral2"], 180, 14), 0, 22)


def plus_sign(x, y, s=22, col=None):
    col = col or C["coral2"]
    return f'<path d="M{x - s} {y}h{2 * s}M{x} {y - s}v{2 * s}" stroke="{col}" stroke-width="12" stroke-linecap="round"/>'


def minus_sign(x, y, s=22, col=None):
    col = col or C["sky2"]
    return f'<path d="M{x - s} {y}h{2 * s}" stroke="{col}" stroke-width="12" stroke-linecap="round"/>'


def bars_up(w=180, h=130, col=None):
    return chart_card(w, h, "bars", "up", col or C["vio2"])


def night_sky(bands=((None, .75), (None, .6), (None, .45))):
    cols = [C["vio2"], C["sky"], C["pink"]]
    return [f'<rect x="40" y="40" width="720" height="250" rx="30" fill="{C["ink"]}"/>'] + [
        f'<path d="M{80 + i * 10} {180 + i * 34}C200 {110 + i * 34} 380 {230 + i * 34} 520 {170 + i * 34}S700 {140 + i * 34} 740 {180 + i * 34}" fill="none" stroke="{cols[i]}" stroke-width="{24 - i * 6}" stroke-linecap="round" opacity="{o}"/>'
        for i, (_, o) in enumerate(bands)]


S_ = []


def add(url, key, parts, **kw):
    S_.append((url, key, u(key, parts, **kw)))


Q = lambda f: '/ca/%s.html' % f  # noqa

# ---------------------------------------------------------------- pay & work
add(Q('ontario-take-home-pay-calculator'), 'ca-ontario-take-home-pay', [
    p(tower(300), 640, G), shadow(250, G, 110), p(doc(150, 200, 5, accent=C["ind2"], check=True), 250, 290, 1, -5),
    shadow(440, G, 90), p(wallet(160, 110, C["ind"]), 440, 330, 1, 4), p(loonie(26), 450, 250)], bg=4)
add(Q('salary-after-tax-calculator'), 'ca-salary-after-tax', [
    shadow(250, G, 110), p(doc(140, 180, 5, accent=C["vio"]), 250, 300, 1, -6), p(maple(50), 250, 160, 1, -10),
    p(arrow(120, C["coral2"], 0, 14), 420, 300), shadow(590, G, 90), p(banknote(150, 78, C["vio2"]), 590, 330, 1, -5), p(coin(22), 660, 260)], bg=1)
add('/ca/salary/', 'ca-salary-by-amount', [
    shadow(230, G, 100), p(doc(130, 170, 4, accent=C["vio"]), 230, 300, 1, -8), p(doc(130, 170, 4, accent=C["ind2"]), 290, 290, 1, 4),
    p(bars_up(), 520, 300), shadow(520, G, 80), p(coin_stack(4), 690, 375)], bg=0)
add('/ca/hourly/', 'ca-hourly-pay', [
    shadow(260, G, 100), p(clock(95, C["ind"]), 260, 285), p(arrow(110, C["coral2"], 0, 14), 410, 290),
    p(coin_stack(5), 530, 372), p(loonie(30), 650, 330)], bg=6)
add(Q('hourly-to-salary-calculator'), 'ca-hourly-to-salary', [
    shadow(250, G, 90), p(stopwatch(80), 250, 290), p(swap_arrows(110), 420, 290),
    shadow(590, G, 90), p(banknote(150, 78, C["vio2"]), 590, 320, 1, -6), p(maple(26, C["coral"]), 590, 320)], bg=3)
add(Q('overtime-pay-calculator'), 'ca-overtime-pay', [
    p(moon(34, C["lav2"]), 160, 100), shadow(280, G, 110), p(time_clock(170), 280, 320),
    p(tower(250, C["ind2"]), 500, G), p(coin_stack(4), 640, 372), sparkle(640, 200, 12, C["gold"])], bg=7)
add(Q('vacation-pay-calculator'), 'ca-vacation-pay', [
    p(water(260, 0), 600, 380), p(canoe(220), 600, 360), shadow(260, G, 100),
    p(calendar(160, 160, mark=(1, 2), marks2=((2, 2), (3, 2)), band=C["vio2"]), 260, 290, 1, -4), p(sun(34), 600, 120)], bg=0, ground=False)
add(Q('ontario-severance-pay-calculator'), 'ca-ontario-severance', [
    shadow(260, G, 110), p(box(170, C["lav"]), 260, 345), p(doc(90, 120, 3, accent=C["vio"]), 260, 255, .9, -8),
    shadow(470, G, 70), p(envelope(130, 86, C["vio2"]), 470, 330, 1, 6), p(tower(230, C["ind2"]), 660, G)], bg=3)
add(Q('cpp-ei-contribution-calculator'), 'ca-cpp-ei-deductions', [
    shadow(260, G, 110), p(shield(170, C["ind2"]), 260, 300), p(receipt(100, 150), 450, 300, 1, -6), shadow(450, G, 50),
    minus_sign(560, 260, 22), p(coin_stack(4), 660, 372)], bg=5)
# ---------------------------------------------------------------- tax
add(Q('2027-tax-brackets'), 'ca-tax-brackets-2027', [
    shadow(250, G, 100), p(stairs(5, 240, 160, C["lav"], down=False), 280, G), p(calendar(130, 130, mark=(0, 0), band=C["coral2"]), 520, 290, 1, 5),
    shadow(520, G, 60), p(peace_tower(240), 680, G)], bg=2)
add(Q('marginal-tax-rate-calculator'), 'ca-marginal-tax-rate', [
    shadow(240, G, 100), p(doc(150, 190, 5, accent=C["vio"]), 240, 290, 1, -4), p(stairs(4, 200, 130, C["lav"], down=False), 470, G),
    p(maple(46), 660, 250, 1, 12)], bg=0)
add(Q('tax-refund-calculator'), 'ca-tax-refund', [
    shadow(250, G, 100), p(envelope(160, 104, C["ind2"], open_=True), 250, 330), p(loonie(34), 250, 230),
    p(arrow(120, C["coral2"], -90, 14), 410, 260), shadow(580, G, 90), p(laptop(190), 580, G)], bg=6)
add(Q('capital-gains-tax-calculator'), 'ca-capital-gains-tax', [
    shadow(250, G, 100), p(chart_card(180, 140, "line", "up", C["vio2"]), 250, 300), p(tag(110, 70, C["lav"]), 450, 250, 1, 12),
    p(coin_stack(4), 560, 372), p(tower(220, C["ind2"]), 680, G)], bg=4)
add(Q('dividend-tax-calculator'), 'ca-dividend-tax', [
    shadow(260, G, 110), p(coin_tree(230), 260, G), p(pie(70, parts=(.7, .3), cols=[C["vio2"], C["coral"]]), 480, 280),
    shadow(620, G, 70), p(receipt(100, 140), 620, 320, 1, -6)], bg=3)
add(Q('donation-tax-credit-calculator'), 'ca-donation-credit', [
    shadow(260, G, 110), p(box(160, C["lav"]), 260, 345), p(heart(46, C["coral2"]), 260, 230),
    p(arrow(100, C["vio"], 0, 14), 420, 300), p(receipt(100, 140), 570, 310, 1, 6), shadow(570, G, 50), p(maple(30, C["coral"]), 680, 220)], bg=1)
add(Q('medical-expense-tax-credit-calculator'), 'ca-medical-expense-credit', [
    shadow(260, G, 100), p(clipboard(150, 190, cross=True), 260, 300), p(pill(110, C["vio2"], C["lav"]), 440, 260, 1, -25),
    p(receipt(96, 140), 590, 310, 1, -6), shadow(590, G, 50), p(stethoscope(), 690, 300, .8)], bg=5)
add(Q('child-care-expense-deduction-calculator'), 'ca-child-care-deduction', [
    shadow(260, G, 110), p(stroller(180), 260, G), p(books(130), 450, G), p(receipt(96, 140), 600, 310, 1, 6), shadow(600, G, 50),
    p(star(20, C["gold"]), 690, 180)], bg=2)
add(Q('home-accessibility-tax-credit-calculator'), 'ca-home-accessibility', [
    shadow(270, G, 110), p(house(180, roof=C["ind2"]), 270, G), p(stairs(3, 150, 60, C["lav2"], down=True), 470, G),
    p(hard_hat(110, C["vio2"]), 620, 330), p(doc(90, 120, 3, accent=C["coral2"]), 690, 250, .8, 8)], bg=7)
add(Q('multigenerational-home-renovation-tax-credit-calculator'), 'ca-multigenerational-reno', [
    shadow(270, G, 120), p(house(200, roof=C["vio"]), 270, G), p(family(C["ind2"]), 500, G), shadow(500, G, 80),
    p(hard_hat(100, C["coral2"]), 660, 340)], bg=4)
add(Q('sales-tax-calculator'), 'ca-gst-hst', [
    shadow(280, G, 130), p(cash_register(210), 280, G), p(tag(110, 72, C["vio2"]), 460, 210, 1, 14),
    p(receipt(96, 140), 610, 310, 1, -8), shadow(610, G, 50), plus_sign(450, 330, 18), minus_sign(510, 330, 18)], bg=0)
add(Q('self-employed-tax-calculator'), 'ca-self-employed-tax', [
    shadow(250, G, 110), p(laptop(200), 250, G), p(cup(80), 400, G), p(receipt(100, 140), 530, 310, 1, -8), shadow(530, G, 50),
    p(maple(34, C["vio"]), 650, 260, 1, 15)], bg=1)
# ---------------------------------------------------------------- benefits & EI
add('/ca/benefits/', 'ca-benefits', [
    p(peace_tower(230), 640, G), shadow(270, G, 130), p(family(C["vio2"]), 270, G), p(heart(30, C["coral"]), 420, 180),
    shadow(470, G, 60), p(doc(100, 130, 4, accent=C["ind"]), 470, 320, 1, 6)], bg=7)
add('/ca/ei/', 'ca-employment-insurance', [
    shadow(250, G, 90), p(briefcase(150, 110, C["ind"]), 250, 340), p(umbrella(90, C["vio2"]), 260, 220),
    p(calendar(130, 130, mark=(0, 0), marks2=((1, 0), (2, 0), (3, 0)), band=C["coral2"]), 470, 300, 1, -5), shadow(470, G, 60),
    p(loonie(34), 640, 330)], bg=3)
add(Q('canada-child-benefit-calculator'), 'ca-canada-child-benefit', [
    shadow(260, G, 110), p(stroller(190), 260, G), p(maple(30, C["coral2"]), 280, 170),
    shadow(490, G, 70), p(envelope(130, 84, C["lav"]), 490, 330, 1, -5), p(coin_stack(4), 640, 372), p(loonie(20), 700, 300)], bg=6)
add(Q('canada-groceries-essentials-benefit-calculator'), 'ca-groceries-benefit', [
    shadow(280, G, 130), p(cart(210), 280, G - 4), p(basket(150), 520, G), shadow(520, G, 70), p(loonie(30), 660, 300)], bg=2)
# ---------------------------------------------------------------- RRSP, TFSA & retirement
add(Q('rrsp-tax-refund-calculator'), 'ca-rrsp-refund', [
    shadow(260, G, 110), p(jar(170, C["vio2"], .6), 260, G), p(loonie(24), 260, 200),
    p(arrow(120, C["coral2"], -60, 14), 420, 250), p(envelope(130, 84, C["lav"], open_=True), 590, 330), shadow(590, G, 70)], bg=5)
add(Q('rrsp-vs-tfsa-calculator'), 'ca-rrsp-vs-tfsa', [
    shadow(230, G, 90), p(jar(150, C["ind"], .6), 230, G), p(scales(200, -6, 140), 420, G),
    shadow(610, G, 90), p(piggy(160, C["lav"]), 610, 340)], bg=0)
add(Q('tfsa-contribution-room-calculator'), 'ca-tfsa-room', [
    shadow(260, G, 110), p(piggy(170, C["ind2"]), 260, 340), p(coin(22), 260, 220), p(stairs(4, 200, 140, C["lav"], down=False), 500, G),
    p(calendar(100, 100, mark=(0, 0), band=C["vio2"]), 670, 200, .9, 6)], bg=1)
add(Q('fhsa-calculator'), 'ca-fhsa', [
    shadow(250, G, 100), p(piggy(170, C["vio2"]), 250, 340), plus_sign(400, 240, 22), p(key_icon(), 440, 200, .8, 25),
    shadow(600, G, 100), p(house(160, roof=C["coral2"]), 600, G)], bg=3)
add(Q('resp-calculator'), 'ca-resp-cesg', [
    shadow(250, G, 110), p(grad_cap(170), 250, 240), p(books(160), 250, G), p(jar(140, C["ind2"], .55), 480, G),
    plus_sign(600, 260, 20), p(coin(22), 670, 300)], bg=6)
add(Q('gic-calculator'), 'ca-gic', [
    shadow(250, G, 110), p(bank(180), 250, G), p(hourglass(150, C["ind2"]), 450, 320), shadow(450, G, 60),
    p(coin_stack(5), 600, 372), p(loonie(24), 690, 300)], bg=4)
add(Q('savings-goal-calculator'), 'ca-savings-goal', [
    shadow(300, G, 100), p(target(90), 300, 280), p(dart(130), 340, 250, 1, -30),
    p(jar(140, C["ind2"], .5), 540, G), p(loonie(20), 540, 230), p(inukshuk(160), 680, G)], bg=5)
add(Q('emergency-fund-calculator'), 'ca-emergency-fund', [
    p(cloud(200, C["lav"]), 380, 110), shadow(380, G, 130), p(umbrella(120, C["vio2"]), 380, 300), p(piggy(150, C["ind2"]), 380, 350),
    p(snowflake(26, C["lav2"]), 240, 170), p(snowflake(20, C["lav2"]), 540, 190), p(lifebuoy(60), 650, 300)], bg=6)
add(Q('net-worth-calculator'), 'ca-net-worth', [
    shadow(270, G, 110), p(scales(210, 6, 150), 270, G), p(house(110, roof=C["vio"]), 470, G), shadow(470, G, 60),
    p(car(150, C["lav"]), 610, 360)], bg=0)
add(Q('retirement-savings-calculator'), 'ca-retirement-savings', [
    p(sun(40), 180, 110), shadow(300, G, 110), p(hourglass(170, C["ind2"]), 300, 300),
    p(water(240, 0), 570, 385), p(canoe(200, C["vio2"]), 570, 365)], bg=2, ground=False)
add(Q('rrif-minimum-withdrawal-calculator'), 'ca-rrif-withdrawal', [
    shadow(250, G, 100), p(jar(160, C["vio"], .45), 250, G), p(arrow(110, C["coral2"], 30, 14), 380, 230),
    p(calendar(130, 130, mark=(0, 0), marks2=((1, 1), (2, 2)), band=C["ind2"]), 520, 300, 1, 4), shadow(520, G, 60), p(person(130, C["lav"]), 670, G)], bg=7)
add(Q('cpp-oas-calculator'), 'ca-cpp-oas', [
    shadow(250, G, 110), p(person(150, C["ind2"]), 230, G), p(person(130, C["lav"]), 300, G),
    p(calendar(130, 130, mark=(2, 3), band=C["vio2"]), 470, 290, 1, -5), shadow(470, G, 60), p(peace_tower(220), 660, G)], bg=4)
add(Q('oas-clawback-calculator'), 'ca-oas-clawback', [
    shadow(260, G, 100), p(coin_stack(5), 260, 372), p(scissors(1.1), 270, 230, 1, 20), p(warning(110, C["coral2"]), 450, 290),
    shadow(600, G, 80), p(doc(120, 160, 4, accent=C["vio"]), 600, 300, 1, 5)], bg=1)
# ---------------------------------------------------------------- home & mortgage
add(Q('mortgage-calculator'), 'ca-mortgage', [
    shadow(250, G, 120), p(house(190, roof=C["vio"]), 250, G), p(key_icon(), 400, 200, .9, 25),
    p(calendar(120, 120, mark=(0, 0), marks2=((1, 0), (2, 0), (3, 0)), band=C["ind2"]), 560, 300, 1, 4), shadow(560, G, 60), p(loonie(28), 690, 340)], bg=0)
add('/ca/mortgage/', 'ca-mortgage-by-amount', [
    p(house(130, roof=C["ind2"]), 170, G), p(house(150, roof=C["vio"]), 330, G), p(chart_card(160, 120, "bars", "down", C["vio2"]), 580, 300), shadow(580, G, 70)], bg=1)
add(Q('mortgage-affordability-calculator'), 'ca-mortgage-affordability', [
    shadow(250, G, 100), p(scales(200, -8, 140), 250, G), p(house(120, roof=C["vio"]), 470, G), shadow(470, G, 70),
    p(magnifier(55, C["ind2"]), 620, 260), p(coin_stack(3), 680, 375)], bg=6)
add(Q('cmhc-insurance-calculator'), 'ca-cmhc-insurance', [
    shadow(270, G, 120), p(house(180, roof=C["ind2"]), 270, G), p(shield(140, C["vio2"]), 470, 310), shadow(470, G, 60),
    p(pie(60, parts=(.2, .8), cols=[C["coral2"], C["lav2"]]), 640, 280)], bg=3)
add(Q('land-transfer-tax-calculator'), 'ca-land-transfer-tax', [
    shadow(250, G, 120), p(house(170, roof=C["vio"]), 250, G), shadow(470, G, 80), p(doc(130, 170, 4, accent=C["ind2"]), 470, 300, 1, 5),
    p(seal(30), 505, 350), p(tower(260, C["lav"]), 670, G)], bg=4)
add(Q('bc-property-transfer-tax-calculator'), 'ca-bc-property-transfer-tax', [
    p(rockies(360), 300, G), shadow(560, G, 90), p(house(150, roof=C["coral2"]), 560, G), p(doc(90, 120, 3, accent=C["vio"]), 690, 300, .9, 6)], bg=2)
add(Q('home-buyers-plan-calculator'), 'ca-home-buyers-plan', [
    shadow(250, G, 100), p(jar(150, C["ind"], .6), 250, G), p(arrow(120, C["coral2"], 0, 14), 400, 290),
    shadow(570, G, 110), p(house(180, roof=C["vio"]), 570, G), p(key_icon(), 690, 220, .7, 20)], bg=5)
add(Q('rent-vs-buy-calculator'), 'ca-rent-vs-buy', [
    shadow(230, G, 90), p(apartment(120, 200), 230, G), p(swap_arrows(120), 400, 280),
    shadow(580, G, 110), p(house(180, roof=C["vio"]), 580, G)], bg=6)
# ---------------------------------------------------------------- debt & budget, investing
add(Q('debt-payoff-calculator'), 'ca-debt-payoff', [
    shadow(280, G, 110), p(credit_card(180, 114, C["ind"]), 280, 300, 1, -12), p(scissors(1.1), 440, 250, 1, 20),
    p(chart_card(170, 130, "bars", "down", C["vio2"]), 610, 310, 1, 5), shadow(610, G, 70)], bg=7)
add(Q('50-30-20-budget-calculator'), 'ca-50-30-20-budget', [
    shadow(280, G, 110), p(pie(105), 280, 280), shadow(480, G, 50), p(jar(110, C["ind"], .7), 480, G),
    shadow(580, G, 45), p(jar(100, C["coral"], .5), 580, G), shadow(670, G, 40), p(jar(90, C["sky2"], .35), 670, G)], bg=1)
add(Q('inflation-calculator'), 'ca-inflation', [
    shadow(280, G, 130), p(cart(210), 280, G - 4), p(balloon(42, C["vio2"]), 450, 160), p(balloon(32, C["lav"]), 510, 200),
    p(cup(100), 640, G), shadow(640, G, 50)], bg=2)
add(Q('compound-interest-calculator'), 'ca-compound-interest', [
    p(snowball_curve(340, 200), 400, 300), p(loonie(26), 620, 170), p(coin(20), 660, 120), sparkle(200, 140, 14, C["gold"]),
    p(snowflake(30, C["lav"]), 170, 260)], bg=5)
# ---------------------------------------------------------------- cars & driving
add(Q('car-loan-calculator'), 'ca-car-loan', [
    shadow(280, G, 140), p(car(250, C["lav"]), 280, 360), p(key_icon(), 470, 220, .9, 30),
    p(calendar(120, 120, mark=(0, 0), marks2=((1, 0), (2, 0), (3, 0)), band=C["vio2"]), 620, 300, 1, 5), shadow(620, G, 60)], bg=3)
add(Q('cra-mileage-rate-calculator'), 'ca-cra-mileage', [
    p(road(760), 400, 400), p(rockies(300), 200, 372), p(car(220, C["ind2"]), 420, 340), p(map_card(150, 96), 640, 200, 1, -6)], bg=0, ground=False)
add(Q('luxury-tax-calculator'), 'ca-luxury-tax', [
    shadow(280, G, 140), p(car(260, C["vio2"]), 280, 360), p(crown(110), 300, 210), p(tag(110, 72, C["lav"]), 520, 260, 1, 14),
    p(receipt(90, 130), 660, 320, .9, 8), shadow(660, G, 50)], bg=6)
add(Q('bc-mountain-pass-trip-cameras'), 'ca-bc-mountain-passes', [
    p(rockies(460), 380, 330), p(road(760), 400, 400), p(car(200, C["coral2"]), 330, 360), p(snowflake(24, C["white"]), 600, 120),
    p(snowflake(18, C["white"]), 200, 110)], bg=7, ground=False)
# ---------------------------------------------------------------- everyday tools
add(Q('currency-converter'), 'ca-currency', [
    shadow(240, G, 90), p(loonie(64), 240, 300), p(swap_arrows(140), 410, 280),
    shadow(590, G, 90), p(banknote(150, 78, C["vio2"]), 590, 330, 1, -5), p(banknote(150, 78, C["lav"]), 600, 300, 1, 5), p(globe(55), 410, 160)], bg=3)
add(Q('public-holidays-2027'), 'ca-stat-holidays', [
    shadow(250, G, 100), p(calendar(180, 180, mark=(2, 3), marks2=((3, 3), (4, 3)), band=C["coral"]), 250, 290, 1, -4),
    p(maple(60), 480, 220, 1, -8), shadow(620, G, 90), p(cabin(170), 620, G)], bg=0)
add(Q('electricity-cost-calculator'), 'ca-electricity-cost', [
    shadow(250, G, 90), p(bulb(170, C["gold3"]), 250, 330), p(meter(70), 430, 290), shadow(600, G, 90), p(washing_machine(140), 600, G)], bg=2)
add(Q('aurora-forecast'), 'ca-northern-lights', [
    *night_sky(), p(rockies(380), 260, G), p(inukshuk(190), 610, G), p(moon(26, C["lav2"]), 680, 90),
    sparkle(150, 80, 7, C["white"]), sparkle(420, 70, 7, C["white"])], bg=7)
add(Q('earthquake-map'), 'ca-earthquakes', [
    p(map_card(260, 170), 290, 260, 1, -4), p(pin(110, C["coral2"]), 330, 220), p(pulse_line(240, C["vio"]), 560, 280),
    p(rockies(220), 600, G)], bg=4)
# ---------------------------------------------------------------- admissions & exams
add(Q('alberta-diploma-exam-calculator'), 'ca-alberta-diploma-final-mark', [
    p(rockies(320), 230, G), shadow(470, G, 80), p(exam_sheet(150, 200), 470, 290, 1, 4), p(pie(60, parts=(.7, .3), cols=[C["vio2"], C["coral"]]), 650, 260)], bg=1)
add(Q('ontario-top-6-average-calculator'), 'ca-ontario-top-6', [
    shadow(260, G, 110), p(ladder(220), 260, G), p(grad_cap(150), 280, 160, 1, 8),
    p(scroll_diploma(170), 500, 310, 1, -6), shadow(500, G, 70), p(tower(230, C["lav"]), 680, G)], bg=5)
add(Q('omsas-gpa-calculator'), 'ca-omsas-gpa', [
    shadow(260, G, 100), p(stethoscope(), 260, 300), p(books(150), 450, G), p(grad_cap(130), 610, 250, 1, -6), p(star(18, C["gold"]), 690, 160)], bg=3)
add(Q('r-score-calculator'), 'ca-r-score', [
    shadow(250, G, 100), p(bars_up(170, 130), 250, 300), p(grad_cap(140), 450, 240, 1, 6), p(books(140), 460, G),
    p(snowflake(30, C["lav"]), 640, 220), p(snowflake(20, C["vio2"]), 690, 300)], bg=6)
add('exam:ca/alberta-diploma-math-30-1', 'ca-exam-math-30-1', [
    shadow(270, G, 110), p(answer_card(170, 210), 270, 285, 1, -4), p(pencil(160), 280, 300, .8, 35),
    p(compass_tool(), 500, 300), p(rockies(220), 650, G)], bg=0)
add('exam:ca/alberta-diploma-math-30-2', 'ca-exam-math-30-2', [
    shadow(260, G, 110), p(exam_sheet(160, 210), 260, 285, 1, 4), p(triangle_ruler(150), 470, 330), p(calculator(110, 150), 620, 320, 1, -6),
    shadow(620, G, 50)], bg=2)
add('exam:ca/alberta-diploma-english-30-2', 'ca-exam-ela-30-2', [
    shadow(270, G, 110), p(lined_paper(190, 230, squiggle=True), 270, 285, 1, -4), p(pen(170), 300, 300, .8, 35),
    p(books(160), 520, G), p(ink_pot(), 660, G)], bg=4)
add('exam:ca/mccqe-part-1', 'ca-exam-mccqe1', [
    shadow(260, G, 110), p(stethoscope(), 260, 290), p(clipboard(140, 180), 450, 300, 1, 5), shadow(450, G, 60),
    p(maple(40, C["coral2"]), 600, 230), p(answer_card(120, 150), 650, 330, .8, -6)], bg=5)
add('exam:ca/osslt', 'ca-exam-osslt', [
    shadow(260, G, 110), p(word_blocks(220, 160), 260, 300), p(magnifier(50, C["vio"]), 440, 250),
    p(lined_paper(150, 180, squiggle=True), 600, 300, 1, 5), shadow(600, G, 60)], bg=7)

SCENES = S_
