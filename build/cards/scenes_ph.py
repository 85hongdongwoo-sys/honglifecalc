"""필리핀(/ph/) 카드 그림 (2026-12-24) — scenes_intl.py 와 같은 규칙: 글자·숫자·얼굴 없음, 남보라·보라 계열, 갈색·초록 없음, 장면마다 다르게.
필리핀다운 소품(이 파일 안에만, 라벤더·보라·남색·산호색·금색·하늘색으로만): 지프니(긴 차체·옆 창 줄·지붕 장식), 파롤(별 모양 성탄 등),
바하이 쿠보(높은 기둥 위 초가집 — 지붕은 라벤더), 삼파기타(흰 꽃), 방카(양쪽 대나무 받침 달린 배), 마욘 화산(고른 원뿔, 연보라),
트라이시클(오토바이 + 옆 칸), 야자수(잎은 보라), 망고(노랑), 지혜의 저울·판사봉(변호사 시험).
python3 /tmp/ph_work/render_ph.py [--write]   (card_images.json 은 다른 나라 담당도 쓰므로 쓰기 직전에 다시 읽어 합칠 것)"""
import math
from lib import *
from scenes_br import key_icon
from scenes_intl import seal, apartment, cash_register, stroller, laptop, cup, basket

SHEET = "/home/claude/redesign_shots/cards_sheet_ph.png"
COLS = 6
p = place
G = 392


def u(key, parts, **kw):
    return lambda: scene(key, parts, **kw)


def jeepney(w=300, col=None):  # long passenger jeep: body, side window band, roof rack, hood, chrome grille strips, two wheels
    col = col or C["vio2"]
    h = w * .3
    out = (f'<rect x="{-w * .5:.0f}" y="{-h:.0f}" width="{w * .78:.0f}" height="{h:.0f}" rx="10" fill="{col}"/>'
           f'<path d="M{w * .28:.0f} {-h * .62:.0f}h{w * .18:.0f}q{w * .05:.0f} 0 {w * .05:.0f} {h * .2:.0f}v{h * .42:.0f}h-{w * .23:.0f}z" fill="{col}"/>'
           f'<rect x="{-w * .52:.0f}" y="{-h * 1.12:.0f}" width="{w * .82:.0f}" height="{h * .14:.0f}" rx="5" fill="{C["ind"]}"/>')
    for i in range(6):
        out += f'<rect x="{-w * .46 + i * w * .118:.0f}" y="{-h * .86:.0f}" width="{w * .09:.0f}" height="{h * .34:.0f}" rx="4" fill="{C["sky"]}" opacity=".9"/>'
    out += (f'<path d="M{-w * .5:.0f} {-h * .36:.0f}h{w * .78:.0f}" stroke="{C["gold"]}" stroke-width="6"/>'
            f'<path d="M{-w * .5:.0f} {-h * .26:.0f}h{w * .78:.0f}" stroke="{C["coral2"]}" stroke-width="5"/>')
    for i in range(3):
        out += f'<path d="M{w * .47 + i * 0:.0f} {-h * .5 + i * h * .12:.0f}h{w * .04:.0f}" stroke="{C["white"]}" stroke-width="4" stroke-linecap="round"/>'
    out += (f'<path d="M{-w * .18:.0f} {-h * 1.12:.0f}l{w * .05:.0f} -{h * .22:.0f}l{w * .05:.0f} {h * .22:.0f}" fill="{C["gold3"]}"/>'
            f'<circle cx="{w * .49:.0f}" cy="{-h * .2:.0f}" r="{w * .025:.0f}" fill="{C["gold3"]}"/>')
    for x in (-w * .32, w * .3):
        out += f'<circle cx="{x:.0f}" cy="4" r="{w * .085:.0f}" fill="{C["ink"]}"/><circle cx="{x:.0f}" cy="4" r="{w * .034:.0f}" fill="{C["lav2"]}"/>'
    return out


def parol(r=70, col=None):  # five-pointed Christmas star lantern with tails
    col = col or C["gold"]
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * .46
        pts.append('%.0f %.0f' % (rr * math.cos(a), rr * math.sin(a)))
    out = f'<path d="M{"L".join(pts)}z" fill="{col}" stroke="{C["coral2"]}" stroke-width="5" stroke-linejoin="round"/>'
    out += f'<circle r="{r * .2:.0f}" fill="{C["white"]}" opacity=".85"/>'
    for dx, c in ((-r * .3, C["coral2"]), (0, C["vio2"]), (r * .3, C["sky2"])):
        out += f'<path d="M{dx:.0f} {r * .55:.0f}q{r * .12:.0f} {r * .5:.0f} 0 {r * 1.05:.0f}" fill="none" stroke="{c}" stroke-width="6" stroke-linecap="round"/>'
    out += f'<path d="M0 {-r:.0f}V{-r * 1.5:.0f}" stroke="{C["ink2"]}" stroke-width="4"/>'
    return out


def kubo(w=220, roof=None):  # nipa hut on stilts: steep roof, woven wall, ladder
    roof = roof or C["lav"]
    h = w * .9
    out = ''
    for x in (-w * .36, -w * .12, w * .12, w * .36):
        out += f'<rect x="{x - 5:.0f}" y="{-h * .38:.0f}" width="10" height="{h * .38:.0f}" fill="{C["ink2"]}"/>'
    out += (f'<rect x="{-w * .42:.0f}" y="{-h * .72:.0f}" width="{w * .84:.0f}" height="{h * .36:.0f}" rx="4" fill="{C["paper2"]}" stroke="{C["ind2"]}" stroke-width="4"/>')
    for i in range(1, 6):
        out += f'<path d="M{-w * .42 + i * w * .14:.0f} {-h * .72:.0f}v{h * .36:.0f}" stroke="{C["lav2"]}" stroke-width="3"/>'
    out += (f'<rect x="{-w * .08:.0f}" y="{-h * .64:.0f}" width="{w * .16:.0f}" height="{h * .2:.0f}" rx="3" fill="{C["sky"]}"/>'
            f'<path d="M{-w * .6:.0f} {-h * .7:.0f}L0 {-h * 1.1:.0f}L{w * .6:.0f} {-h * .7:.0f}z" fill="{roof}" stroke="{C["ind2"]}" stroke-width="4" stroke-linejoin="round"/>')
    for i in range(1, 5):
        out += f'<path d="M{-w * .6 + i * w * .12:.0f} {-h * .72:.0f}L{-w * .6 + i * w * .12 + w * .06:.0f} {-h * .66:.0f}" stroke="{C["vio2"]}" stroke-width="3"/>'
    out += (f'<path d="M{w * .22:.0f} 0L{w * .3:.0f} {-h * .36:.0f}M{w * .32:.0f} 0L{w * .4:.0f} {-h * .36:.0f}" stroke="{C["ind"]}" stroke-width="4"/>')
    for i in range(1, 4):
        y = -h * .36 * i / 4
        out += f'<path d="M{w * .22 + w * .08 * i / 4:.0f} {y:.0f}h{w * .1:.0f}" stroke="{C["ind"]}" stroke-width="3"/>'
    return out


def sampaguita(r=34, col=None):  # small white jasmine flower (petals only, no leaves)
    col = col or C["white"]
    out = ''
    for i in range(8):
        a = i * 45
        out += f'<ellipse cx="0" cy="{-r * .55:.0f}" rx="{r * .26:.0f}" ry="{r * .5:.0f}" fill="{col}" stroke="{C["lav2"]}" stroke-width="2" transform="rotate({a})"/>'
    return out + f'<circle r="{r * .22:.0f}" fill="{C["gold3"]}"/>'


def garland(w=200):  # string of sampaguita
    out = f'<path d="M{-w / 2:.0f} 0Q0 {w * .4:.0f} {w / 2:.0f} 0" fill="none" stroke="{C["lav"]}" stroke-width="3"/>'
    for i in range(7):
        t = i / 6
        x = -w / 2 + w * t
        y = w * .4 * 2 * t * (1 - t) * .98
        out += p(sampaguita(16), round(x), round(y))
    return out


def banca(w=280, col=None):  # outrigger boat: long hull, small sail mast, curved booms down to a bamboo float on each side
    col = col or C["ind2"]
    h = w * .16
    return (f'<path d="M{-w * .3:.0f} {-h * 1.5:.0f}Q{w * .04:.0f} {-h * 1.2:.0f} {w * .3:.0f} {-h * 1.5:.0f}" fill="none" stroke="{C["ink2"]}" stroke-width="5"/>'
            f'<path d="M{-w * .3:.0f} {-h * 1.5:.0f}Q{-w * .42:.0f} {-h * 1.2:.0f} {-w * .46:.0f} {-h * .2:.0f}M{w * .3:.0f} {-h * 1.5:.0f}Q{w * .42:.0f} {-h * 1.2:.0f} {w * .46:.0f} {-h * .2:.0f}" fill="none" stroke="{C["ink2"]}" stroke-width="5"/>'
            f'<rect x="{-w * .54:.0f}" y="{-h * .34:.0f}" width="{w * .18:.0f}" height="{h * .32:.0f}" rx="{h * .16:.0f}" fill="{C["lav"]}"/>'
            f'<rect x="{w * .36:.0f}" y="{-h * .34:.0f}" width="{w * .18:.0f}" height="{h * .32:.0f}" rx="{h * .16:.0f}" fill="{C["lav"]}"/>'
            f'<path d="M{-w * .36:.0f} {-h * 1.25:.0f}Q{-w * .2:.0f} {h * .2:.0f} 0 {h * .1:.0f}Q{w * .2:.0f} {h * .2:.0f} {w * .36:.0f} {-h * 1.25:.0f}Q{w * .3:.0f} {-h * .95:.0f} 0 {-h * .95:.0f}Q{-w * .3:.0f} {-h * .95:.0f} {-w * .36:.0f} {-h * 1.25:.0f}z" fill="{col}"/>'
            f'<path d="M{-w * .3:.0f} {-h * .9:.0f}Q0 {-h * .7:.0f} {w * .3:.0f} {-h * .9:.0f}" fill="none" stroke="{C["white"]}" stroke-width="5" opacity=".9"/>'
            f'<path d="M{-w * .02:.0f} {-h * .95:.0f}V{-h * 4.2:.0f}" stroke="{C["ink2"]}" stroke-width="5"/>'
            f'<path d="M{w * .0:.0f} {-h * 4.1:.0f}Q{w * .2:.0f} {-h * 2.8:.0f} {w * .02:.0f} {-h * 1.4:.0f}z" fill="{C["coral"]}"/>')


def volcano(w=360, col=None):  # Mayon-like perfect cone with a wisp of cloud
    col = col or C["lav"]
    h = w * .5
    return (f'<path d="M{-w / 2:.0f} 0Q{-w * .2:.0f} {-h * .4:.0f} {-w * .04:.0f} {-h:.0f}H{w * .04:.0f}Q{w * .2:.0f} {-h * .4:.0f} {w / 2:.0f} 0z" fill="{col}"/>'
            f'<path d="M{-w * .1:.0f} {-h * .78:.0f}L{-w * .04:.0f} {-h:.0f}H{w * .04:.0f}L{w * .1:.0f} {-h * .78:.0f}Q0 {-h * .72:.0f} {-w * .1:.0f} {-h * .78:.0f}z" fill="{C["white"]}" opacity=".85"/>'
            f'<path d="M{w * .02:.0f} {-h * 1.04:.0f}q{w * .08:.0f} -{h * .14:.0f} {w * .2:.0f} -{h * .1:.0f}q{w * .1:.0f} -{h * .12:.0f} {w * .2:.0f} -{h * .02:.0f}" fill="none" stroke="{C["white"]}" stroke-width="10" stroke-linecap="round" opacity=".9"/>')


def palm(h=230, col=None):  # coconut palm: curved trunk, violet fronds, two coconuts
    col = col or C["vio2"]
    out = f'<path d="M0 0Q{h * .12:.0f} {-h * .5:.0f} {-h * .04:.0f} {-h:.0f}" fill="none" stroke="{C["ind2"]}" stroke-width="{h * .06:.0f}" stroke-linecap="round"/>'
    tx, ty = -h * .04, -h
    for a, l in ((-160, .5), (-120, .55), (-60, .55), (-20, .5), (-90, .42)):
        r = math.radians(a)
        ex, ey = tx + math.cos(r) * h * l, ty + math.sin(r) * h * l * .6 + h * .12
        cx, cy = tx + math.cos(r) * h * l * .5, ty - h * .1
        out += f'<path d="M{tx:.0f} {ty:.0f}Q{cx:.0f} {cy:.0f} {ex:.0f} {ey:.0f}" fill="none" stroke="{col}" stroke-width="{h * .07:.0f}" stroke-linecap="round"/>'
    out += f'<circle cx="{tx - 8:.0f}" cy="{ty + 14:.0f}" r="{h * .04:.0f}" fill="{C["ink"]}"/><circle cx="{tx + 10:.0f}" cy="{ty + 16:.0f}" r="{h * .04:.0f}" fill="{C["ink"]}"/>'
    return out


def mango(r=46, col=None):  # ripe mango, yellow, with a small violet stem nub
    col = col or C["gold"]
    return (f'<path d="M0 {-r:.0f}C{r * 1.1:.0f} {-r:.0f} {r * 1.2:.0f} {r * .7:.0f} {r * .1:.0f} {r:.0f}C{-r * .9:.0f} {r * 1.1:.0f} {-r * 1.1:.0f} {-r * .2:.0f} 0 {-r:.0f}z" fill="{col}"/>'
            f'<path d="M{-r * .3:.0f} {-r * .3:.0f}Q{-r * .1:.0f} {-r * .6:.0f} {r * .3:.0f} {-r * .6:.0f}" fill="none" stroke="{C["white"]}" stroke-width="5" opacity=".6" stroke-linecap="round"/>'
            f'<ellipse cx="{r * .05:.0f}" cy="{-r * 1.02:.0f}" rx="{r * .12:.0f}" ry="{r * .08:.0f}" fill="{C["vio"]}"/>')


def tricycle(w=230, col=None):  # motorbike with covered sidecar
    col = col or C["coral2"]
    h = w * .5
    return (f'<rect x="{-w * .5:.0f}" y="{-h * .9:.0f}" width="{w * .5:.0f}" height="{h * .75:.0f}" rx="14" fill="{col}"/>'
            f'<rect x="{-w * .44:.0f}" y="{-h * .8:.0f}" width="{w * .36:.0f}" height="{h * .3:.0f}" rx="6" fill="{C["sky"]}" opacity=".9"/>'
            f'<path d="M{-w * .52:.0f} {-h * .92:.0f}h{w * .56:.0f}" stroke="{C["ind"]}" stroke-width="8" stroke-linecap="round"/>'
            f'<path d="M0 {-h * .3:.0f}h{w * .3:.0f}l{w * .12:.0f} -{h * .3:.0f}" fill="none" stroke="{C["ind2"]}" stroke-width="10" stroke-linecap="round"/>'
            f'<path d="M{w * .4:.0f} {-h * .62:.0f}h{w * .08:.0f}" stroke="{C["ink"]}" stroke-width="8" stroke-linecap="round"/>'
            f'<ellipse cx="{w * .16:.0f}" cy="{-h * .36:.0f}" rx="{w * .1:.0f}" ry="{h * .06:.0f}" fill="{C["ink2"]}"/>'
            f'<circle cx="{-w * .3:.0f}" cy="0" r="{w * .09:.0f}" fill="{C["ink"]}"/><circle cx="{w * .4:.0f}" cy="0" r="{w * .09:.0f}" fill="{C["ink"]}"/>'
            f'<circle cx="{-w * .3:.0f}" cy="0" r="{w * .035:.0f}" fill="{C["lav2"]}"/><circle cx="{w * .4:.0f}" cy="0" r="{w * .035:.0f}" fill="{C["lav2"]}"/>')


def gavel(l=170, rot=-30):  # judge's gavel and sound block
    return (f'<ellipse cx="0" cy="8" rx="{l * .36:.0f}" ry="{l * .07:.0f}" fill="{C["ind"]}"/><rect x="{-l * .34:.0f}" y="-6" width="{l * .68:.0f}" height="14" rx="6" fill="{C["ind2"]}"/>'
            f'<g transform="translate({l * .1:.0f} {-l * .42:.0f}) rotate({rot})">'
            f'<rect x="{-l * .06:.0f}" y="{-l * .02:.0f}" width="{l * .12:.0f}" height="{l * .62:.0f}" rx="6" fill="{C["vio"]}"/>'
            f'<rect x="{-l * .3:.0f}" y="{-l * .16:.0f}" width="{l * .6:.0f}" height="{l * .22:.0f}" rx="12" fill="{C["ind"]}"/>'
            f'<rect x="{-l * .3:.0f}" y="{-l * .16:.0f}" width="{l * .08:.0f}" height="{l * .22:.0f}" rx="4" fill="{C["gold"]}"/>'
            f'<rect x="{l * .22:.0f}" y="{-l * .16:.0f}" width="{l * .08:.0f}" height="{l * .22:.0f}" rx="4" fill="{C["gold"]}"/></g>')


def payslip(w=150, h=190):  # pay slip with rows and a highlighted net line (no text)
    out = f'<rect x="{-w / 2:.0f}" y="{-h / 2:.0f}" width="{w}" height="{h}" rx="10" fill="{C["white"]}" stroke="{C["lav"]}" stroke-width="4"/>'
    out += f'<rect x="{-w / 2:.0f}" y="{-h / 2:.0f}" width="{w}" height="{h * .16:.0f}" rx="10" fill="{C["ind2"]}"/>'
    for i in range(4):
        y = -h * .22 + i * h * .14
        out += f'<path d="M{-w * .36:.0f} {y:.0f}h{w * .38:.0f}M{w * .14:.0f} {y:.0f}h{w * .22:.0f}" stroke="{C["lav"]}" stroke-width="7" stroke-linecap="round"/>'
    out += f'<rect x="{-w * .4:.0f}" y="{h * .3:.0f}" width="{w * .8:.0f}" height="{h * .1:.0f}" rx="6" fill="{C["gold3"]}"/>'
    return out


def plate(w=220):  # plate of food seen from the side: plate, rice dome, a skewer and a drink glass (no brown — lavender rice, coral meat)
    return (f'<ellipse cx="0" cy="0" rx="{w * .5:.0f}" ry="{w * .09:.0f}" fill="{C["white"]}" stroke="{C["lav"]}" stroke-width="4"/>'
            f'<path d="M{-w * .3:.0f} {-w * .02:.0f}Q{-w * .2:.0f} {-w * .3:.0f} {-w * .02:.0f} {-w * .02:.0f}z" fill="{C["paper2"]}" stroke="{C["lav2"]}" stroke-width="3"/>'
            f'<path d="M{w * .02:.0f} {-w * .06:.0f}L{w * .36:.0f} {-w * .3:.0f}" stroke="{C["ink2"]}" stroke-width="4"/>'
            + ''.join(f'<rect x="{w * (.06 + i * .09):.0f}" y="{-w * (.13 + i * .065):.0f}" width="{w * .08:.0f}" height="{w * .06:.0f}" rx="5" fill="{C["coral2"]}" transform="rotate(-35 {w * (.1 + i * .09):.0f} {-w * (.1 + i * .065):.0f})"/>' for i in range(3))
            + f'<rect x="{w * .38:.0f}" y="{-w * .32:.0f}" width="{w * .12:.0f}" height="{w * .3:.0f}" rx="6" fill="{C["sky"]}" opacity=".85"/>')


def ribbon_seal(r=36):
    return (f'<path d="M{-r * .5:.0f} {r * .4:.0f}l{-r * .25:.0f} {r * 1.1:.0f}l{r * .4:.0f} -{r * .25:.0f}l{r * .25:.0f} {r * .35:.0f}l{r * .1:.0f} -{r * 1.1:.0f}z" fill="{C["coral2"]}"/>'
            f'<path d="M{r * .5:.0f} {r * .4:.0f}l{r * .25:.0f} {r * 1.1:.0f}l-{r * .4:.0f} -{r * .25:.0f}l-{r * .25:.0f} {r * .35:.0f}l-{r * .1:.0f} -{r * 1.1:.0f}z" fill="{C["coral2"]}"/>'
            f'<circle r="{r:.0f}" fill="{C["gold"]}"/><circle r="{r * .7:.0f}" fill="none" stroke="{C["gold2"]}" stroke-width="4"/>')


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


def percent_tag(w=120, col=None):  # price tag with a dotted "%"-like pattern (two dots and a slash — no digit)
    col = col or C["coral"]
    return (p(tag(w, w * .62, col), 0, 0) +
            f'<circle cx="{-w * .12:.0f}" cy="{-w * .1:.0f}" r="{w * .06:.0f}" fill="{C["white"]}"/><circle cx="{w * .14:.0f}" cy="{w * .1:.0f}" r="{w * .06:.0f}" fill="{C["white"]}"/>'
            f'<path d="M{w * .14:.0f} {-w * .14:.0f}L{-w * .12:.0f} {w * .14:.0f}" stroke="{C["white"]}" stroke-width="7" stroke-linecap="round"/>')


def quake_rings(r=120):
    return ''.join(f'<circle r="{r * k:.0f}" fill="none" stroke="{c}" stroke-width="5" opacity="{o}"/>'
                   for k, c, o in ((.3, C["coral2"], .9), (.6, C["vio2"], .7), (.9, C["lav"], .55)))


S_ = []


def add(url, key, parts, **kw):
    S_.append((url, key, u(key, parts, **kw)))


Q = lambda f: '/ph/%s.html' % f  # noqa

# ---------------------------------------------------------------- pay & work
add('/ph/13th-month-pay/', 'ph-13th-month-pay', [
    p(parol(62), 620, 150), shadow(270, G, 110), p(calendar(170, 170, mark=(5, 3), band=C["coral2"]), 270, 290, 1, -5),
    p(envelope(140, 92, C["vio2"]), 470, 340, 1, 6), shadow(470, G, 70), p(coin_stack(4), 640, 372)], bg=1)
add(Q('salary-take-home-pay-calculator'), 'ph-take-home-pay', [
    shadow(250, G, 100), p(payslip(150, 200), 250, 290, 1, -5), p(arrow(110, C["coral2"], 0, 14), 400, 300),
    shadow(560, G, 90), p(wallet(150, 104, C["ind"]), 560, 336, 1, 4), p(coin(22), 570, 262), p(sampaguita(26), 690, 200)], bg=4)
add(Q('final-pay-calculator'), 'ph-final-pay', [
    shadow(250, G, 110), p(box(170, C["lav"]), 250, 345), p(doc(90, 120, 3, accent=C["vio"]), 250, 255, .9, -8),
    shadow(460, G, 70), p(envelope(130, 86, C["ind2"]), 450, 330, 1, 6), p(jeepney(190), 610, 382)], bg=6)
add(Q('overtime-holiday-pay-calculator'), 'ph-overtime-holiday-pay', [
    p(moon(34, C["lav2"]), 160, 100), shadow(280, G, 110), p(time_clock(170), 280, 320),
    p(calendar(120, 120, mark=(5, 0), marks2=((6, 0),), band=C["coral2"]), 490, 300, 1, 5), shadow(490, G, 50), p(coin_stack(4), 650, 372)], bg=3)
add('/ph/take-home-pay/sss-philhealth-pagibig-contribution-table-2026.html', 'ph-contribution-table', [
    shadow(240, G, 90), p(shield(150, C["ind2"]), 240, 300), p(stethoscope(), 400, 300, .8),
    shadow(570, G, 100), p(house(150, roof=C["vio"]), 570, G), p(coin_stack(3), 690, 375)], bg=0)
# ---------------------------------------------------------------- tax & BIR
add(Q('vat-calculator'), 'ph-vat-senior-discount', [
    shadow(280, G, 130), p(cash_register(210), 280, G), p(percent_tag(120, C["vio2"]), 470, 220, 1, 14),
    p(receipt(96, 140), 620, 310, 1, -8), shadow(620, G, 50), plus_sign(470, 330, 18), minus_sign(530, 330, 18)], bg=2)
add(Q('freelancer-income-tax-calculator'), 'ph-freelancer-tax', [
    shadow(250, G, 120), p(laptop(210), 250, G), p(cup(80), 395, G), shadow(395, G, 40),
    p(scales(180, 8, 120), 580, G), p(sampaguita(30), 690, 200)], bg=5)
add(Q('estate-tax-calculator'), 'ph-estate-tax', [
    shadow(260, G, 120), p(kubo(200, C["lav"]), 260, G), shadow(480, G, 80), p(doc(130, 170, 4, accent=C["ind2"]), 480, 300, 1, 5),
    p(seal(30), 515, 350), p(key_icon(), 640, 250, .8, 20)], bg=7)
add(Q('donors-tax-calculator'), 'ph-donors-tax', [
    shadow(260, G, 110), p(gift(160, C["vio2"], C["gold"]), 260, 330), p(heart(26, C["coral2"]), 260, 200),
    p(arrow(100, C["vio"], 0, 14), 410, 300), p(receipt(96, 140), 560, 310, 1, -6), shadow(560, G, 50), p(sampaguita(30), 680, 250)], bg=0)
# ---------------------------------------------------------------- SSS & benefits
add('/ph/benefits/', 'ph-government-benefits', [
    shadow(270, G, 130), p(family(C["vio2"]), 270, G), p(heart(30, C["coral"]), 420, 180),
    shadow(480, G, 60), p(doc(100, 130, 4, accent=C["ind"]), 470, 320, 1, 6), p(kubo(170), 640, G)], bg=3)
add(Q('sss-retirement-pension-calculator'), 'ph-sss-retirement', [
    p(sun(40), 680, 100), shadow(270, G, 110), p(beach_chair(), 270, G), p(palm(210), 470, G),
    p(calendar(120, 120, mark=(0, 0), marks2=((1, 0), (2, 0), (3, 0)), band=C["ind2"]), 620, 300, 1, 5), shadow(620, G, 60)], bg=5)
add(Q('sss-maternity-benefit-calculator'), 'ph-sss-maternity', [
    shadow(260, G, 110), p(stroller(190), 260, G), p(calendar(140, 140, mark=(0, 0), marks2=((1, 0), (2, 0), (3, 0)), band=C["coral2"]), 470, 290, 1, -5),
    shadow(470, G, 60), p(garland(150), 640, 230), p(coin_stack(3), 650, 375)], bg=6)
add(Q('sss-unemployment-benefit-calculator'), 'ph-sss-unemployment', [
    shadow(250, G, 100), p(briefcase(150, 110, C["ind"]), 250, 340), p(umbrella(110, C["vio2"]), 420, 290), shadow(420, G, 60),
    p(cloud(150, C["lav"]), 420, 120), p(calendar(120, 120, mark=(0, 0), marks2=((1, 0),), band=C["coral2"]), 610, 300, 1, 5), shadow(610, G, 60)], bg=1)
# ---------------------------------------------------------------- Pag-IBIG & housing
add(Q('pag-ibig-housing-loan-calculator'), 'ph-pag-ibig-housing-loan', [
    shadow(250, G, 120), p(house(190, roof=C["vio"]), 250, G), p(key_icon(), 400, 200, .9, 25),
    p(calendar(120, 120, mark=(0, 0), marks2=((2, 0), (4, 0)), band=C["ind2"]), 560, 300, 1, 4), shadow(560, G, 60), p(mango(30), 690, 340)], bg=0)
add('/ph/pag-ibig-housing-loan/how-much-can-i-borrow-from-pag-ibig.html', 'ph-pag-ibig-borrow', [
    shadow(250, G, 100), p(scales(200, -8, 140), 250, G), p(house(120, roof=C["vio"]), 470, G), shadow(470, G, 70),
    p(magnifier(55, C["ind2"]), 620, 260), p(coin_stack(3), 680, 375)], bg=6)
# ---------------------------------------------------------------- savings, investing, loans & budget
add(Q('savings-goal-calculator'), 'ph-savings-goal', [
    shadow(290, G, 100), p(target(90), 290, 280), p(dart(130), 330, 250, 1, -30),
    p(jar(140, C["ind2"], .5), 500, G), p(coin(20), 500, 230), p(waves(200, 0), 650, 392), p(banca(190), 650, 380)], bg=5)
add(Q('emergency-fund-calculator'), 'ph-emergency-fund', [
    p(cloud(200, C["lav"]), 380, 110), shadow(380, G, 130), p(umbrella(120, C["vio2"]), 380, 300), p(jar(130, C["ind2"], .6), 380, G),
    p(lifebuoy(60), 620, 300), p(volcano(200, C["lav2"]), 170, G)], bg=6)
add(Q('compound-interest-calculator'), 'ph-compound-interest', [
    p(snowball_curve(340, 200), 400, 300), p(coin(26), 620, 170), p(coin(20), 660, 120), sparkle(200, 140, 14, C["gold"]),
    p(mango(34), 170, 300)], bg=2)
add(Q('loan-amortization-calculator'), 'ph-loan-amortization', [
    shadow(250, G, 100), p(doc(150, 190, 6, accent=C["ind2"]), 250, 290, 1, -4), p(calendar(130, 130, mark=(0, 0), marks2=((1, 0), (2, 0), (3, 0)), band=C["vio2"]), 440, 300, 1, 5),
    shadow(440, G, 60), p(chart_card(150, 110, "bars", "down", C["vio2"]), 620, 310), shadow(620, G, 70)], bg=4)
add(Q('debt-payoff-calculator'), 'ph-debt-payoff', [
    shadow(280, G, 110), p(credit_card(180, 114, C["ind"]), 280, 300, 1, -12), p(scissors(1.1), 440, 250, 1, 20),
    p(chart_card(170, 130, "bars", "down", C["vio2"]), 610, 310, 1, 5), shadow(610, G, 70)], bg=7)
add(Q('50-30-20-budget-calculator'), 'ph-50-30-20-budget', [
    shadow(280, G, 110), p(pie(105), 280, 280), shadow(480, G, 50), p(jar(110, C["ind"], .7), 480, G),
    shadow(580, G, 45), p(jar(100, C["coral"], .5), 580, G), shadow(670, G, 40), p(jar(90, C["sky2"], .35), 670, G)], bg=1)
add(Q('inflation-calculator'), 'ph-inflation', [
    shadow(270, G, 130), p(basket(200), 270, G), p(mango(30), 240, 300), p(mango(26, C["gold3"]), 300, 305),
    p(balloon(42, C["vio2"]), 450, 160), p(balloon(32, C["lav"]), 510, 200), p(chart_card(150, 110, "line", "up", C["coral2"]), 630, 300), shadow(630, G, 60)], bg=3)
add(Q('currency-converter'), 'ph-peso-exchange', [
    shadow(240, G, 90), p(coin(60), 240, 300), p(swap_arrows(140), 410, 280),
    shadow(590, G, 90), p(banknote(150, 78, C["vio2"]), 590, 330, 1, -5), p(banknote(150, 78, C["lav"]), 600, 300, 1, 5), p(plane(.8, C["ind2"]), 410, 150)], bg=0)
add(Q('discount-calculator'), 'ph-discount', [
    shadow(270, G, 130), p(shop(200), 270, G), p(percent_tag(130, C["coral2"]), 480, 230, 1, -12),
    p(cart(160), 620, G - 4), shadow(620, G, 70)], bg=6)
# ---------------------------------------------------------------- cars & fuel
add(Q('car-excise-tax-calculator'), 'ph-car-excise-tax', [
    shadow(280, G, 140), p(car(250, C["vio2"]), 280, 360), p(receipt(96, 140), 480, 300, 1, -6), shadow(480, G, 50),
    p(seal(28), 500, 350), p(key_icon(), 640, 240, .9, 30)], bg=1)
add(Q('fuel-cost-calculator'), 'ph-fuel-cost', [
    shadow(200, G, 80), p(fuel_pump(180), 200, G), p(road(560), 500, 400), p(jeepney(250), 500, 368),
    p(volcano(160, C["lav2"]), 680, 300)], bg=4, ground=False)
# ---------------------------------------------------------------- everyday tools
add(Q('public-holidays-2027'), 'ph-public-holidays', [
    shadow(250, G, 100), p(calendar(180, 180, mark=(2, 3), marks2=((3, 3), (4, 3)), band=C["coral"]), 250, 290, 1, -4),
    p(waves(260, 0), 520, 392), p(banca(220), 520, 378), p(palm(200), 690, G)], bg=3, ground=False)
add(Q('electricity-cost-calculator'), 'ph-electricity-cost', [
    shadow(250, G, 90), p(bulb(170, C["gold3"]), 250, 330), p(meter(70), 430, 290), shadow(600, G, 90), p(washing_machine(140), 600, G),
    p(sun(30), 690, 110)], bg=2)
add(Q('earthquake-map'), 'ph-earthquake-map', [
    p(map_card(300, 200), 330, 270, 1, -4), p(quake_rings(110), 360, 260), p(pin(90, C["coral2"]), 360, 250),
    p(volcano(200, C["lav"]), 640, G), shadow(640, G, 90)], bg=7)
# ---------------------------------------------------------------- school & exams
add(Q('gwa-calculator'), 'ph-gwa', [
    shadow(250, G, 100), p(exam_sheet(150, 200), 250, 290, 1, -4), p(pie(60, parts=(.7, .3), cols=[C["vio2"], C["coral"]]), 430, 250),
    p(grad_cap(140), 600, 240, 1, -6), p(books(150), 600, G)], bg=1)
add(Q('shs-general-average-calculator'), 'ph-shs-general-average', [
    shadow(250, G, 100), p(chart_card(170, 130, "bars", "up", C["vio2"]), 250, 300), p(books(150), 440, G),
    p(pencil(160), 440, 280, .8, 35), p(sampaguita(32), 620, 240), p(star(24, C["gold"]), 680, 170)], bg=5)
add(Q('merit-scholarship-score-calculator'), 'ph-merit-scholarship-score', [
    shadow(260, G, 110), p(ladder(220), 260, G), p(grad_cap(150), 280, 160, 1, 8),
    p(star(26, C["gold"]), 430, 200), plus_sign(470, 260, 18), p(scroll_diploma(150), 590, 310, 1, -6), shadow(590, G, 70)], bg=4)
add(Q('merit-scholarship-benefits-calculator'), 'ph-merit-scholarship-benefits', [
    shadow(250, G, 110), p(building(110, 220, C["lav"]), 230, G), p(grad_cap(120), 240, 150, 1, -6),
    p(envelope(130, 86, C["vio2"], open_=True), 430, 330), shadow(430, G, 60), p(coin_stack(4), 600, 372), p(ribbon_seal(30), 680, 250)], bg=0)
add('exam:ph/bar-exam', 'ph-exam-bar', [
    shadow(250, G, 110), p(lined_paper(170, 220), 250, 285, 1, -4), p(pen(180), 280, 300, .8, 35),
    p(gavel(170), 470, 370), shadow(470, G, 70), p(scales(170, -6, 130), 640, G)], bg=2)
add('exam:ph/civil-service-exam', 'ph-exam-cse', [
    shadow(250, G, 110), p(answer_card(170, 210), 250, 285, 1, -4), p(pencil(160), 260, 300, .8, 35),
    p(building(110, 210, C["lav"]), 470, G), p(ribbon_seal(30), 630, 260), p(briefcase(120, 90, C["ind"]), 640, 350)], bg=6)
add('exam:ph/let', 'ph-exam-let', [
    shadow(250, G, 110), p(answer_card(170, 210), 250, 285, 1, 4), p(books(160), 450, G), p(mango(30, C["coral2"]), 450, 250),
    p(scroll_diploma(150), 620, 300, 1, -6), shadow(620, G, 70)], bg=3)
# ---------------------------------------------------------------- guides (13th month, final pay, VAT)
add('/ph/13th-month-pay/how-to-compute-13th-month-pay.html', 'ph-13th-month-how-to', [
    shadow(250, G, 100), p(calculator(120, 160), 250, 310, 1, -6), p(payslip(130, 170), 420, 290, 1, 5), shadow(420, G, 60),
    p(parol(48, C["vio2"]), 620, 170), p(coin_stack(3), 620, 375)], bg=7)
add('/ph/13th-month-pay/is-13th-month-pay-taxable.html', 'ph-13th-month-tax-free', [
    shadow(250, G, 110), p(shield(170, C["ind2"]), 250, 300), p(gift(130, C["coral2"], C["gold"]), 440, 340), shadow(440, G, 60),
    p(parol(52), 620, 180), p(receipt(80, 120), 640, 330, 1, -8)], bg=4)
add('/ph/13th-month-pay/kasambahay-13th-month-pay.html', 'ph-13th-month-kasambahay', [
    shadow(260, G, 120), p(kubo(200), 260, G), p(envelope(130, 86, C["coral2"]), 470, 330, 1, -6), shadow(470, G, 60),
    p(parol(46), 470, 170), p(sampaguita(30), 640, 280), p(coin_stack(3), 650, 375)], bg=2)
add('/ph/final-pay/when-is-final-pay-released.html', 'ph-final-pay-30-days', [
    shadow(250, G, 100), p(calendar(170, 170, mark=(4, 4), band=C["vio2"]), 250, 290, 1, -4), p(hourglass(150, C["ind2"]), 450, 320), shadow(450, G, 60),
    p(envelope(130, 86, C["coral2"]), 630, 330, 1, 6), shadow(630, G, 60)], bg=5)
add('/ph/vat/senior-citizen-discount-computation.html', 'ph-senior-discount', [
    shadow(270, G, 150), p(plate(300), 250, 360), p(percent_tag(120, C["vio2"]), 480, 190, 1, 12),
    p(receipt(96, 140), 620, 310, 1, -6), shadow(620, G, 50), p(sampaguita(28), 700, 160)], bg=0)

SCENES = S_
