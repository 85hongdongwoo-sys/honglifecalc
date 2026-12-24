"""호주(/au/) 카드 그림 (2026-12-24) — scenes_intl.py 와 같은 규칙: 글자·숫자·얼굴 없음, 남보라·보라 계열, 갈색·초록 없음, 장면마다 다르게.
호주다운 소품(이 파일 안에만, 라벤더·보라·남색·산호색·금색으로만): 오페라 하우스 지붕 조개껍데기, 하버 브리지 아치, 캥거루 실루엣,
울루루(라벤더 바위), 서프보드, 남십자성(별 다섯), 힐스 호이스트(돌아가는 빨래 건조대), 유칼립투스 잎(보라), 인명 구조 깃발, 짐칸 달린 차(유트).
python3 /tmp/au_work/render_au.py [--write]   (card_images.json 은 다른 나라 담당도 쓰므로 쓰기 직전에 다시 읽어 합칠 것)"""
import math
from lib import *
from scenes_br import key_icon
from scenes_intl import seal, apartment, cash_register, stroller, laptop, cup, basket

SHEET = "/home/claude/redesign_shots/cards_sheet_au.png"
COLS = 6
p = place
G = 392


def u(key, parts, **kw):
    return lambda: scene(key, parts, **kw)


def opera(w=300, col=None):  # Sydney Opera House: overlapping shell roofs on a podium (no text)
    col = col or C["white"]
    h = w * .5
    out = f'<rect x="{-w * .55:.0f}" y="{-h * .16:.0f}" width="{w * 1.1:.0f}" height="{h * .16:.0f}" rx="4" fill="{C["ind2"]}"/>'
    for x, s, c in ((-w * .36, .62, C["lav2"]), (-w * .14, .9, col), (w * .1, 1.0, col), (w * .3, .7, C["lav2"])):
        hh = h * s
        out += (f'<path d="M{x - w * .16:.0f} {-h * .16:.0f}Q{x - w * .12:.0f} {-h * .16 - hh * .9:.0f} {x + w * .14:.0f} {-h * .16 - hh:.0f}'
                f'Q{x + w * .05:.0f} {-h * .16 - hh * .45:.0f} {x + w * .1:.0f} {-h * .16:.0f}z" fill="{c}" stroke="{C["lav"]}" stroke-width="3"/>'
                f'<path d="M{x - w * .1:.0f} {-h * .16:.0f}Q{x - w * .06:.0f} {-h * .16 - hh * .7:.0f} {x + w * .1:.0f} {-h * .16 - hh * .88:.0f}" fill="none" stroke="{C["lav"]}" stroke-width="2" opacity=".8"/>')
    return out


def bridge(w=440, col=None):  # Sydney Harbour Bridge: steel arch, deck, hangers, two pylons
    col = col or C["ind2"]
    h = w * .34
    out = ''
    for x in (-w * .5, w * .42):
        out += f'<rect x="{x:.0f}" y="{-h * .62:.0f}" width="{w * .08:.0f}" height="{h * .62:.0f}" rx="3" fill="{C["lav"]}"/>'
    out += (f'<path d="M{-w * .42:.0f} {-h * .3:.0f}Q0 {-h * 1.45:.0f} {w * .42:.0f} {-h * .3:.0f}" fill="none" stroke="{col}" stroke-width="{w * .03:.0f}"/>'
            f'<path d="M{-w * .42:.0f} {-h * .3:.0f}Q0 {-h * 1.2:.0f} {w * .42:.0f} {-h * .3:.0f}" fill="none" stroke="{col}" stroke-width="{w * .018:.0f}"/>')
    for i in range(1, 10):
        x = -w * .42 + w * .84 * i / 10
        t = (x / (w * .42))
        yt = -h * .3 - (1 - t * t) * h * .57
        out += f'<path d="M{x:.0f} {yt:.0f}V{-h * .3:.0f}" stroke="{col}" stroke-width="3" opacity=".8"/>'
    out += f'<rect x="{-w * .56:.0f}" y="{-h * .34:.0f}" width="{w * 1.12:.0f}" height="{h * .08:.0f}" rx="3" fill="{C["ink2"]}"/>'
    return out


def kangaroo(h=200, col=None):  # standing kangaroo side silhouette facing right (no face details)
    col = col or C["vio"]
    k = h / 200
    return (f'<g transform="scale({k:.2f})" fill="{col}">'
            '<path d="M-24 -44Q-80 -24 -124 -2Q-118 4 -96 2Q-60 -6 -16 -18z"/>'
            '<ellipse cx="-6" cy="-58" rx="44" ry="54" transform="rotate(-20 -6 -58)"/>'
            '<ellipse cx="18" cy="-116" rx="24" ry="42" transform="rotate(22 18 -116)"/>'
            '<path d="M-24 -10H58Q70 -10 70 0H-26z"/>'
            '<ellipse cx="42" cy="-160" rx="20" ry="14" transform="rotate(15 42 -160)"/>'
            '<ellipse cx="60" cy="-154" rx="15" ry="8" transform="rotate(20 60 -154)"/>'
            '<ellipse cx="30" cy="-180" rx="5" ry="15" transform="rotate(-18 30 -180)"/>'
            '<ellipse cx="40" cy="-182" rx="5" ry="15" transform="rotate(-6 40 -182)"/>'
            '</g>'
            f'<path d="M{34 * k:.0f} {-120 * k:.0f}q{16 * k:.0f} {6 * k:.0f} {22 * k:.0f} {22 * k:.0f}" fill="none" stroke="{col}" stroke-width="{7 * k:.0f}" stroke-linecap="round"/>')


def uluru(w=360, col=None):  # big rounded rock with soft ridges (lavender, not brown)
    col = col or C["coral"]
    h = w * .32
    out = (f'<path d="M{-w / 2:.0f} 0Q{-w * .46:.0f} {-h * .9:.0f} {-w * .2:.0f} {-h:.0f}Q{w * .15:.0f} {-h * 1.08:.0f} {w * .38:.0f} {-h * .82:.0f}'
           f'Q{w * .5:.0f} {-h * .5:.0f} {w / 2:.0f} 0z" fill="{col}"/>')
    for x in (-w * .3, -w * .12, w * .06, w * .24):
        out += f'<path d="M{x:.0f} {-h * .95:.0f}Q{x + w * .03:.0f} {-h * .45:.0f} {x - w * .01:.0f} 0" fill="none" stroke="{C["coral2"]}" stroke-width="5" opacity=".7"/>'
    return out


def surfboard(l=220, col=None, rot=0):
    col = col or C["sky2"]
    w = l * .26
    return (f'<g transform="rotate({rot})"><ellipse rx="{w / 2:.0f}" ry="{l / 2:.0f}" fill="{col}"/>'
            f'<path d="M0 {-l * .46:.0f}V{l * .46:.0f}" stroke="{C["white"]}" stroke-width="4" opacity=".8"/>'
            f'<path d="M{-w * .3:.0f} {l * .3:.0f}l{w * .3:.0f} {l * .12:.0f}l{w * .3:.0f} {-l * .12:.0f}" fill="none" stroke="{C["ink2"]}" stroke-width="4"/></g>')


def southern_cross(s=1.0, col=None):  # five stars of the Crux
    col = col or C["white"]
    pts = [(0, -90, 16), (0, 80, 18), (-70, 0, 15), (60, -20, 13), (25, 25, 8)]
    return ''.join(p(star(r * s, col, 7 if r > 9 else 5), x * s, y * s) for x, y, r in pts)


def hills_hoist(r=150):  # rotary clothes line on a pole with a few clothes
    out = (f'<path d="M0 0V-230" stroke="{C["ink2"]}" stroke-width="9" stroke-linecap="round"/>'
           f'<path d="M{-r:.0f} -200L0 -232L{r:.0f} -200" fill="none" stroke="{C["ink2"]}" stroke-width="5"/>'
           f'<path d="M{-r * .7:.0f} -208L0 -232L{r * .7:.0f} -208" fill="none" stroke="{C["ink2"]}" stroke-width="3"/>'
           f'<ellipse cy="-200" rx="{r:.0f}" ry="18" fill="none" stroke="{C["lav"]}" stroke-width="3"/>'
           f'<ellipse cy="-206" rx="{r * .66:.0f}" ry="12" fill="none" stroke="{C["lav"]}" stroke-width="3"/>')
    for x, c, kind in ((-r * .8, C["vio2"], 'shirt'), (-r * .25, C["sky"], 'towel'), (r * .35, C["pink"], 'towel'), (r * .85, C["coral"], 'sock')):
        y = -196
        if kind == 'shirt':
            out += f'<path d="M{x - 26:.0f} {y:.0f}l-14 20l12 6v42h56v-42l12 -6l-14 -20z" fill="{c}"/>'
        elif kind == 'towel':
            out += f'<rect x="{x - 22:.0f}" y="{y:.0f}" width="44" height="66" rx="4" fill="{c}"/><path d="M{x - 22:.0f} {y + 52:.0f}h44" stroke="{C["paper"]}" stroke-width="4"/>'
        else:
            out += f'<path d="M{x - 8:.0f} {y:.0f}v40q0 14 18 14h10v-12h-12v-42z" fill="{c}"/>'
    return out


def gum_leaf(l=120, col=None, rot=0):  # eucalyptus leaf (violet, not green)
    col = col or C["vio2"]
    return (f'<g transform="rotate({rot})"><path d="M0 {-l / 2:.0f}Q{l * .28:.0f} {-l * .1:.0f} 0 {l / 2:.0f}Q{-l * .2:.0f} 0 0 {-l / 2:.0f}z" fill="{col}"/>'
            f'<path d="M0 {-l * .46:.0f}Q{l * .04:.0f} 0 0 {l * .5:.0f}" fill="none" stroke="{C["lav2"]}" stroke-width="3"/></g>')


def surf_flags(h=170):  # two lifesaving flags (halves coral and gold) on poles
    out = ''
    for x in (-50, 50):
        out += (f'<path d="M{x} 0V{-h}" stroke="{C["ink2"]}" stroke-width="6" stroke-linecap="round"/>'
                f'<path d="M{x} {-h}h56v{h * .22:.0f}h-56z" fill="{C["gold"]}"/><path d="M{x} {-h}h56v{h * .11:.0f}h-56z" fill="{C["coral2"]}"/>')
    return out


def ute(w=260, col=None):  # car with an open tray at the back
    col = col or C["vio2"]
    return (f'<path d="M{-w * .05:.0f} -36c10 -36 24 -46 {w * .2:.0f} -46s{w * .14:.0f} 10 {w * .22:.0f} 46z" fill="{col}"/>'
            f'<path d="M{w * .02:.0f} -38c8 -24 18 -32 {w * .12:.0f} -32v32z" fill="{C["sky"]}" opacity=".9"/>'
            f'<path d="M{w * .17:.0f} -70c{w * .08:.0f} 0 {w * .12:.0f} 10 {w * .15:.0f} 32h-{w * .15:.0f}z" fill="{C["sky"]}" opacity=".9"/>'
            f'<rect x="{-w / 2:.0f}" y="-40" width="{w:.0f}" height="48" rx="16" fill="{col}"/>'
            f'<rect x="{-w / 2 + 6:.0f}" y="-62" width="{w * .48:.0f}" height="24" rx="4" fill="none" stroke="{C["ink2"]}" stroke-width="5"/>'
            f'<rect x="{w / 2 - 20:.0f}" y="-28" width="14" height="10" rx="4" fill="{C["gold3"]}"/>'
            f'<circle cx="{-w * .3:.0f}" cy="12" r="28" fill="{C["ink"]}"/><circle cx="{w * .3:.0f}" cy="12" r="28" fill="{C["ink"]}"/>'
            f'<circle cx="{-w * .3:.0f}" cy="12" r="11" fill="{C["lav2"]}"/><circle cx="{w * .3:.0f}" cy="12" r="11" fill="{C["lav2"]}"/>')


def waves(w=600, y=0, col=None):
    col = col or C["sky"]
    return ''.join(f'<path d="M{-w / 2 + i * 44:.0f} {y + (i % 3) * 16:.0f}q22 -12 44 0" fill="none" stroke="{col}" stroke-width="5" stroke-linecap="round" opacity=".75"/>'
                   for i in range(int(w / 44)))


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


def night(sky_h=250):
    return [f'<rect x="40" y="40" width="720" height="{sky_h}" rx="30" fill="{C["ink"]}"/>'] + [
        f'<path d="M{80 + i * 10} {200 - i * 30}C220 {120 - i * 30} 380 {240 - i * 30} 520 {170 - i * 30}S700 {150 - i * 30} 740 {190 - i * 30}" fill="none" stroke="{c}" stroke-width="{22 - i * 6}" stroke-linecap="round" opacity="{o}"/>'
        for i, (c, o) in enumerate(((C["pink"], .7), (C["vio2"], .6), (C["sky"], .45)))]


S_ = []


def add(url, key, parts, **kw):
    S_.append((url, key, u(key, parts, **kw)))


Q = lambda f: '/au/%s.html' % f  # noqa

# ---------------------------------------------------------------- pay & work
add(Q('pay-calculator'), 'au-take-home-pay', [
    p(opera(220), 585, G), shadow(250, G, 110), p(doc(150, 200, 5, accent=C["ind2"], check=True), 250, 290, 1, -5),
    shadow(420, G, 80), p(wallet(150, 104, C["ind"]), 420, 336, 1, 4), p(coin(22), 430, 262)], bg=4)
add('/au/salary/', 'au-salary-by-amount', [
    shadow(230, G, 100), p(doc(130, 170, 4, accent=C["vio"]), 230, 300, 1, -8), p(doc(130, 170, 4, accent=C["ind2"]), 290, 290, 1, 4),
    p(bars_up(), 510, 300), shadow(510, G, 80), p(gum_leaf(90, rot=30), 680, 260), p(coin_stack(3), 690, 375)], bg=0)
add('/au/hourly/', 'au-hourly-after-tax', [
    shadow(260, G, 100), p(clock(95, C["ind"]), 260, 285), p(arrow(110, C["coral2"], 0, 14), 410, 290),
    p(coin_stack(5), 530, 372), p(southern_cross(.6, C["vio2"]), 670, 240)], bg=6)
add(Q('hourly-to-salary-calculator'), 'au-hourly-to-salary', [
    shadow(250, G, 90), p(stopwatch(80), 250, 290), p(swap_arrows(110), 420, 290),
    shadow(590, G, 90), p(banknote(150, 78, C["vio2"]), 590, 320, 1, -6), p(gum_leaf(60, C["lav2"], 40), 590, 320)], bg=3)
add(Q('pay-rise-calculator'), 'au-pay-rise', [
    shadow(260, G, 100), p(stairs(4, 220, 150, C["lav"], down=False), 280, G), p(arrow(130, C["coral2"], -50, 16), 300, 200),
    shadow(560, G, 90), p(banknote(150, 78, C["vio2"]), 560, 330, 1, -5), p(coin(24), 650, 270)], bg=1)
add(Q('bonus-tax-calculator'), 'au-bonus-tax', [
    shadow(260, G, 110), p(gift(160, C["vio2"], C["gold"]), 260, 330), sparkle(160, 180, 14, C["gold"]),
    p(receipt(100, 150), 450, 300, 1, -6), shadow(450, G, 50), minus_sign(560, 250, 22), p(coin_stack(4), 660, 372)], bg=5)
add(Q('annual-leave-calculator'), 'au-annual-leave', [
    p(waves(300, 0), 600, 386), p(surfboard(200, C["sky2"], 20), 640, 290), p(sun(40), 650, 110), shadow(260, G, 100),
    p(calendar(160, 160, mark=(1, 2), marks2=((2, 2), (3, 2)), band=C["vio2"]), 260, 290, 1, -4)], bg=0, ground=False)
add(Q('long-service-leave-calculator'), 'au-long-service-leave', [
    shadow(240, G, 100), p(hourglass(170, C["ind2"]), 240, 300), p(calendar(140, 140, mark=(0, 0), marks2=((1, 1), (2, 2), (3, 3)), band=C["coral2"]), 430, 300, 1, 5),
    shadow(430, G, 60), p(uluru(190, C["lav"]), 610, G)], bg=2)
add(Q('notice-period-calculator'), 'au-notice-period', [
    shadow(250, G, 100), p(envelope(160, 104, C["ind2"]), 250, 330), p(calendar(130, 130, mark=(3, 2), band=C["vio2"]), 430, 290, 1, -5),
    shadow(430, G, 60), p(alarm_clock(60), 610, 320), shadow(610, G, 60)], bg=7)
add(Q('penalty-rates-calculator'), 'au-penalty-rates', [
    p(moon(34, C["lav2"]), 160, 100), shadow(280, G, 110), p(time_clock(170), 280, 320),
    p(calendar(120, 120, mark=(5, 0), marks2=((6, 0),), band=C["coral2"]), 490, 300, 1, 5), shadow(490, G, 50), p(coin_stack(4), 650, 372)], bg=3)
add(Q('casual-vs-permanent-calculator'), 'au-casual-vs-permanent', [
    shadow(230, G, 90), p(briefcase(150, 110, C["ind"]), 230, 340), p(scales(220, -8, 150), 430, G),
    shadow(630, G, 90), p(cup(110), 630, G)], bg=4)
add(Q('redundancy-pay-calculator'), 'au-redundancy-pay', [
    shadow(260, G, 110), p(box(170, C["lav"]), 260, 345), p(doc(90, 120, 3, accent=C["vio"]), 260, 255, .9, -8),
    shadow(470, G, 70), p(envelope(130, 86, C["vio2"]), 470, 330, 1, 6), p(coin_stack(4), 640, 372)], bg=6)
# ---------------------------------------------------------------- tax & ATO
add(Q('income-tax-calculator'), 'au-income-tax', [
    shadow(240, G, 100), p(doc(150, 190, 5, accent=C["vio"]), 240, 290, 1, -4), p(stairs(4, 150, 110, C["lav"], down=False), 420, G),
    p(bridge(220), 610, G)], bg=0)
add(Q('tax-refund-calculator'), 'au-tax-refund', [
    shadow(250, G, 100), p(envelope(160, 104, C["ind2"], open_=True), 250, 330), p(coin(34), 250, 230),
    p(arrow(120, C["coral2"], -90, 14), 410, 260), shadow(580, G, 90), p(laptop(190), 580, G)], bg=6)
add(Q('tax-cut-1-july-2027'), 'au-tax-cut-2027', [
    shadow(250, G, 100), p(calendar(170, 170, mark=(0, 0), band=C["coral2"]), 250, 290, 1, -4), p(scissors(1.2), 450, 260, 1, 20),
    p(stairs(4, 180, 120, C["lav"], down=True), 610, G)], bg=2)
add(Q('capital-gains-tax-calculator'), 'au-capital-gains-tax', [
    shadow(250, G, 100), p(chart_card(180, 140, "line", "up", C["vio2"]), 250, 300), p(tag(110, 70, C["lav"]), 450, 250, 1, 12),
    p(coin_stack(4), 560, 372), p(house(120, roof=C["ind2"]), 680, G)], bg=4)
add(Q('medicare-levy-surcharge-calculator'), 'au-medicare-levy-surcharge', [
    shadow(260, G, 110), p(shield(170, C["ind2"]), 260, 300), p(stethoscope(), 450, 300, .9), p(receipt(96, 140), 620, 310, 1, -6), shadow(620, G, 50)], bg=5)
add(Q('work-from-home-deduction-calculator'), 'au-work-from-home', [
    shadow(270, G, 120), p(house(190, roof=C["vio"]), 270, G), shadow(500, G, 100), p(laptop(200), 500, G), p(cup(80), 650, G),
    p(bulb(110, C["gold3"]), 650, 230)], bg=1)
add(Q('gst-calculator'), 'au-gst', [
    shadow(280, G, 130), p(cash_register(210), 280, G), p(tag(110, 72, C["vio2"]), 460, 210, 1, 14),
    p(receipt(96, 140), 610, 310, 1, -8), shadow(610, G, 50), plus_sign(450, 330, 18), minus_sign(510, 330, 18)], bg=0)
add(Q('sole-trader-tax-calculator'), 'au-sole-trader-tax', [
    shadow(250, G, 120), p(ute(240), 250, 360), p(hard_hat(100, C["coral2"]), 460, 340), shadow(460, G, 60),
    p(receipt(100, 140), 620, 310, 1, -8), shadow(620, G, 50)], bg=3)
# ---------------------------------------------------------------- super & savings
add(Q('super-calculator'), 'au-super-balance', [
    p(sun(40), 170, 110), shadow(290, G, 110), p(jar(180, C["vio2"], .7), 290, G), p(coin(22), 290, 190),
    p(waves(260, 0), 590, 386), p(surfboard(180, C["coral"], -15), 590, 300)], bg=2, ground=False)
add(Q('super-guarantee-calculator'), 'au-super-guarantee', [
    shadow(240, G, 90), p(briefcase(150, 110, C["ind"]), 240, 340), p(arrow(120, C["coral2"], 0, 14), 390, 300),
    shadow(560, G, 100), p(piggy(170, C["vio2"]), 560, 340), p(shield(80, C["ind2"]), 680, 250)], bg=7)
add(Q('salary-sacrifice-calculator'), 'au-salary-sacrifice', [
    shadow(240, G, 90), p(banknote(150, 78, C["lav"]), 240, 320, 1, -6), p(arrow(110, C["vio"], 0, 14), 390, 300),
    shadow(550, G, 100), p(jar(160, C["ind2"], .55), 550, G), minus_sign(680, 240, 20)], bg=1)
add(Q('super-co-contribution-calculator'), 'au-super-co-contribution', [
    shadow(250, G, 100), p(jar(160, C["vio2"], .5), 250, G), plus_sign(390, 260, 24), p(coin(30), 470, 250),
    p(bank(160), 630, G), shadow(630, G, 90)], bg=6)
add(Q('spouse-super-contribution-calculator'), 'au-spouse-super', [
    shadow(250, G, 110), p(person(150, C["ind2"]), 220, G), p(person(140, C["lav"]), 290, G), p(heart(26, C["coral2"]), 255, 170),
    p(arrow(100, C["vio"], 0, 14), 410, 300), shadow(560, G, 80), p(jar(140, C["vio2"], .5), 560, G), p(coin(20), 670, 300)], bg=3)
add(Q('division-293-tax-calculator'), 'au-division-293', [
    shadow(260, G, 110), p(coin_stack(6), 260, 372), p(warning(100, C["coral2"]), 420, 290), shadow(420, G, 50),
    p(jar(150, C["ind2"], .8), 600, G), shadow(600, G, 70)], bg=0)
add(Q('fhss-calculator'), 'au-fhss', [
    shadow(250, G, 100), p(jar(160, C["vio2"], .6), 250, G), plus_sign(390, 240, 22), p(key_icon(), 430, 200, .8, 25),
    shadow(600, G, 100), p(house(170, roof=C["coral2"]), 600, G)], bg=5)
add(Q('term-deposit-calculator'), 'au-term-deposit', [
    shadow(250, G, 110), p(bank(180), 250, G), p(hourglass(150, C["ind2"]), 450, 320), shadow(450, G, 60),
    p(coin_stack(5), 610, 372), sparkle(690, 220, 14, C["gold"])], bg=4)
add(Q('savings-goal-calculator'), 'au-savings-goal', [
    shadow(290, G, 100), p(target(90), 290, 280), p(dart(130), 330, 250, 1, -30),
    p(jar(140, C["ind2"], .5), 530, G), p(coin(20), 530, 230), p(kangaroo(200, C["vio"]), 640, G)], bg=5)
add(Q('emergency-fund-calculator'), 'au-emergency-fund', [
    p(cloud(200, C["lav"]), 380, 110), shadow(380, G, 130), p(umbrella(120, C["vio2"]), 380, 300), p(piggy(150, C["ind2"]), 380, 350),
    p(lifebuoy(60), 620, 300), p(surf_flags(150), 190, G)], bg=6)
add(Q('net-worth-calculator'), 'au-net-worth', [
    shadow(270, G, 110), p(scales(210, 6, 150), 270, G), p(house(110, roof=C["vio"]), 470, G), shadow(470, G, 60),
    p(ute(170, C["lav"]), 640, 365)], bg=0)
# ---------------------------------------------------------------- payments & parental leave
add('/au/benefits/', 'au-government-payments', [
    shadow(270, G, 130), p(family(C["vio2"]), 270, G), p(heart(30, C["coral"]), 420, 180),
    shadow(470, G, 60), p(doc(100, 130, 4, accent=C["ind"]), 450, 320, 1, 6), p(opera(180), 610, G)], bg=7)
add(Q('paid-parental-leave-calculator'), 'au-paid-parental-leave', [
    shadow(260, G, 110), p(stroller(190), 260, G), p(calendar(140, 140, mark=(0, 0), marks2=((1, 0), (2, 0), (3, 0)), band=C["coral2"]), 470, 290, 1, -5),
    shadow(470, G, 60), p(coin_stack(4), 640, 372), p(heart(22, C["pink"]), 650, 270)], bg=2)
# ---------------------------------------------------------------- home loans & property
add(Q('mortgage-calculator'), 'au-home-loan-repayments', [
    shadow(250, G, 120), p(house(190, roof=C["vio"]), 250, G), p(key_icon(), 400, 200, .9, 25),
    p(calendar(120, 120, mark=(0, 0), marks2=((2, 0), (4, 0)), band=C["ind2"]), 560, 300, 1, 4), shadow(560, G, 60), p(coin(26), 690, 340)], bg=0)
add('/au/mortgage/', 'au-home-loans-by-amount', [
    p(house(130, roof=C["ind2"]), 170, G), p(house(150, roof=C["vio"]), 330, G), p(chart_card(160, 120, "bars", "down", C["vio2"]), 570, 300),
    shadow(570, G, 70), p(gum_leaf(70, rot=-30), 700, 230)], bg=1)
add(Q('borrowing-power-calculator'), 'au-borrowing-power', [
    shadow(250, G, 100), p(scales(200, -8, 140), 250, G), p(house(120, roof=C["vio"]), 470, G), shadow(470, G, 70),
    p(magnifier(55, C["ind2"]), 620, 260), p(coin_stack(3), 680, 375)], bg=6)
add(Q('stamp-duty-calculator'), 'au-stamp-duty', [
    shadow(250, G, 120), p(house(170, roof=C["vio"]), 250, G), shadow(470, G, 80), p(doc(130, 170, 4, accent=C["ind2"]), 470, 300, 1, 5),
    p(seal(30), 505, 350), p(map_card(130, 90), 630, 250, 1, -6)], bg=4)
add(Q('rent-vs-buy-calculator'), 'au-rent-vs-buy', [
    shadow(230, G, 90), p(apartment(120, 200), 230, G), p(swap_arrows(120), 400, 280),
    shadow(580, G, 110), p(house(180, roof=C["vio"]), 580, G)], bg=6)
add(Q('rental-yield-calculator'), 'au-rental-yield', [
    shadow(250, G, 110), p(apartment(130, 210), 250, G), p(pie(70, parts=(.35, .65), cols=[C["coral2"], C["lav2"]]), 440, 270),
    p(coin_stack(4), 600, 372), p(arrow(100, C["vio"], -60, 14), 640, 230)], bg=3)
add(Q('negative-gearing-calculator'), 'au-negative-gearing', [
    shadow(260, G, 120), p(house(180, roof=C["ind2"]), 260, G), p(chart_card(160, 120, "line", "down", C["coral2"]), 470, 290), shadow(470, G, 60),
    p(envelope(120, 80, C["lav"], open_=True), 640, 330), shadow(640, G, 60)], bg=7)
add(Q('main-residence-exemption-calculator'), 'au-main-residence', [
    shadow(250, G, 120), p(house(180, roof=C["vio"]), 250, G), p(shield(120, C["ind2"]), 450, 310), shadow(450, G, 50),
    p(hills_hoist(90), 610, G)], bg=2)
# ---------------------------------------------------------------- debt, HECS & budget
add(Q('hecs-help-repayment-calculator'), 'au-hecs-help', [
    shadow(250, G, 110), p(grad_cap(170), 250, 230), p(books(160), 250, G), p(arrow(110, C["coral2"], 0, 14), 420, 300),
    p(calendar(120, 120, mark=(0, 0), marks2=((1, 0), (2, 0)), band=C["vio2"]), 580, 300, 1, 5), shadow(580, G, 60)], bg=3)
add(Q('debt-payoff-calculator'), 'au-debt-payoff', [
    shadow(280, G, 110), p(credit_card(180, 114, C["ind"]), 280, 300, 1, -12), p(scissors(1.1), 440, 250, 1, 20),
    p(chart_card(170, 130, "bars", "down", C["vio2"]), 610, 310, 1, 5), shadow(610, G, 70)], bg=7)
add(Q('50-30-20-budget-calculator'), 'au-50-30-20-budget', [
    shadow(280, G, 110), p(pie(105), 280, 280), shadow(480, G, 50), p(jar(110, C["ind"], .7), 480, G),
    shadow(580, G, 45), p(jar(100, C["coral"], .5), 580, G), shadow(670, G, 40), p(jar(90, C["sky2"], .35), 670, G)], bg=1)
add(Q('inflation-calculator'), 'au-inflation', [
    shadow(280, G, 130), p(cart(210), 280, G - 4), p(balloon(42, C["vio2"]), 450, 160), p(balloon(32, C["lav"]), 510, 200),
    p(cup(100), 640, G), shadow(640, G, 50)], bg=2)
add(Q('compound-interest-calculator'), 'au-compound-interest', [
    p(snowball_curve(340, 200), 400, 300), p(coin(26), 620, 170), p(coin(20), 660, 120), sparkle(200, 140, 14, C["gold"]),
    p(gum_leaf(80, rot=-20), 170, 260)], bg=5)
# ---------------------------------------------------------------- cars & driving
add(Q('car-loan-calculator'), 'au-car-loan', [
    shadow(280, G, 140), p(car(250, C["lav"]), 280, 360), p(key_icon(), 470, 220, .9, 30),
    p(calendar(120, 120, mark=(0, 0), marks2=((1, 0), (2, 0), (3, 0)), band=C["vio2"]), 620, 300, 1, 5), shadow(620, G, 60)], bg=3)
add(Q('car-cents-per-km-calculator'), 'au-cents-per-km', [
    p(road(760), 400, 400), p(uluru(300, C["lav"]), 220, 372), p(ute(230, C["ind2"]), 450, 345), p(map_card(130, 86), 610, 180, 1, -6)], bg=0, ground=False)
add(Q('fbt-car-calculator'), 'au-car-fbt', [
    shadow(270, G, 140), p(car(240, C["vio2"]), 270, 360), p(briefcase(120, 90, C["ind"]), 480, 350), shadow(480, G, 60),
    p(receipt(90, 130), 640, 320, .9, 8), shadow(640, G, 50), p(bolt(60, C["gold"]), 300, 210)], bg=6)
add(Q('fuel-cost-calculator'), 'au-fuel-cost', [
    shadow(230, G, 80), p(fuel_pump(190), 230, G), p(road(500), 520, 400), p(car(200, C["coral2"]), 520, 360),
    p(kangaroo(130, C["vio"]), 660, 372)], bg=4, ground=False)
add(Q('luxury-car-tax-calculator'), 'au-luxury-car-tax', [
    shadow(280, G, 140), p(car(260, C["vio2"]), 280, 360), p(crown(110), 300, 210), p(tag(110, 72, C["lav"]), 520, 260, 1, 14),
    p(receipt(90, 130), 660, 320, .9, 8), shadow(660, G, 50)], bg=1)
# ---------------------------------------------------------------- everyday tools
add(Q('currency-converter'), 'au-currency', [
    shadow(240, G, 90), p(coin(60), 240, 300), p(swap_arrows(140), 410, 280),
    shadow(590, G, 90), p(banknote(150, 78, C["vio2"]), 590, 330, 1, -5), p(banknote(150, 78, C["lav"]), 600, 300, 1, 5), p(globe(55), 410, 160)], bg=3)
add(Q('public-holidays-2027'), 'au-public-holidays', [
    shadow(250, G, 100), p(calendar(180, 180, mark=(2, 3), marks2=((3, 3), (4, 3)), band=C["coral"]), 250, 290, 1, -4),
    p(parasol(110), 470, G), p(surf_flags(130), 610, G)], bg=0)
add(Q('electricity-cost-calculator'), 'au-electricity-cost', [
    shadow(250, G, 90), p(bulb(170, C["gold3"]), 250, 330), p(meter(70), 430, 290), shadow(600, G, 90), p(washing_machine(140), 600, G),
    p(sun(30), 690, 110)], bg=2)
add(Q('aurora-forecast'), 'au-southern-lights', [
    *night(), p(southern_cross(.7), 600, 160), p(uluru(300, C["ind2"]), 300, G), p(moon(24, C["lav2"]), 160, 90),
    sparkle(450, 70, 7, C["white"]), sparkle(250, 130, 6, C["white"])], bg=7)
# ---------------------------------------------------------------- ATAR, HSC & QCE
add(Q('atar-selection-rank-calculator'), 'au-atar-selection-rank', [
    shadow(260, G, 110), p(ladder(220), 260, G), p(grad_cap(150), 280, 160, 1, 8),
    p(star(26, C["gold"]), 430, 200), plus_sign(470, 260, 18), p(scroll_diploma(150), 580, 310, 1, -6), shadow(580, G, 70)], bg=5)
add(Q('hsc-atar-aggregate-calculator'), 'au-hsc-atar-aggregate', [
    shadow(250, G, 100), p(bars_up(170, 130), 250, 300), p(grad_cap(140), 450, 240, 1, 6), p(books(140), 440, G),
    p(opera(170), 615, G)], bg=6)
add(Q('vce-atar-calculator'), 'au-vce-atar', [
    shadow(260, G, 100), p(exam_sheet(150, 200), 260, 290, 1, -4), p(pie(60, parts=(.7, .3), cols=[C["vio2"], C["coral"]]), 450, 260),
    p(grad_cap(130), 620, 250, 1, -6), p(books(150), 620, G)], bg=1)
add(Q('ib-atar-calculator'), 'au-ib-to-atar', [
    shadow(240, G, 90), p(globe(70), 240, 290), p(swap_arrows(110), 400, 290), shadow(580, G, 100),
    p(scroll_diploma(180), 580, 310, 1, 5), p(star(18, C["gold"]), 690, 180)], bg=4)
add(Q('university-fees-calculator'), 'au-uni-fees', [
    shadow(250, G, 110), p(building(110, 220, C["lav"]), 230, G), p(grad_cap(120), 240, 150, 1, -6),
    p(receipt(100, 150), 430, 300, 1, -6), shadow(430, G, 50), p(credit_card(150, 96, C["ind"]), 610, 320, 1, 8), shadow(610, G, 70)], bg=2)
add('exam:au/qce-biology', 'au-exam-qce-biology', [
    shadow(260, G, 110), p(answer_card(170, 210), 260, 285, 1, -4), p(pencil(160), 270, 300, .8, 35),
    p(flower(46, C["pink"], C["gold"]), 470, 250), p(gum_leaf(110, rot=25), 600, 300), p(magnifier(46, C["vio"]), 680, 220)], bg=0)
add('exam:au/qce-chemistry', 'au-exam-qce-chemistry', [
    shadow(260, G, 110), p(exam_sheet(160, 210), 260, 285, 1, 4), p(flask(170, C["vio2"]), 470, G), shadow(470, G, 60),
    p(flask(130, C["coral"]), 600, G), sparkle(640, 180, 12, C["gold"])], bg=3)
add('exam:au/qce-physics', 'au-exam-qce-physics', [
    shadow(260, G, 110), p(answer_card(170, 210), 260, 285, 1, 4), p(atom(70), 470, 260), p(bolt(90, C["gold"]), 620, 300),
    p(surfboard(130, C["sky2"], 60), 640, 360)], bg=5)
add('exam:au/qce-general-mathematics', 'au-exam-qce-general-maths', [
    shadow(260, G, 110), p(exam_sheet(160, 210), 260, 285, 1, -4), p(calculator(110, 150), 450, 320, 1, -6), shadow(450, G, 50),
    p(pie(60, parts=(.5, .3, .2)), 620, 270)], bg=7)
add('exam:au/qce-mathematical-methods', 'au-exam-qce-methods', [
    shadow(270, G, 110), p(answer_card(170, 210), 270, 285, 1, -4), p(pencil(160), 280, 300, .8, 35),
    p(chart_card(170, 130, "line", "up", C["vio2"]), 500, 300), shadow(500, G, 60), p(compass_tool(), 660, 300)], bg=1)
add('exam:au/qce-specialist-mathematics', 'au-exam-qce-specialist', [
    shadow(260, G, 110), p(exam_sheet(160, 210), 260, 285, 1, 4), p(triangle_ruler(150), 470, 330), p(compass_tool(), 620, 300),
    p(southern_cross(.45, C["vio2"]), 690, 160)], bg=4)
add('exam:au/hsc-mathematics-advanced', 'au-exam-hsc-maths-advanced', [
    shadow(260, G, 110), p(answer_card(160, 200), 260, 290, 1, -4), p(calculator(110, 150), 440, 320, 1, 6), shadow(440, G, 50),
    p(bridge(210), 615, G)], bg=6)

SCENES = S_
