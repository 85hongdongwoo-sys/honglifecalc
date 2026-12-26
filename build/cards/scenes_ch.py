"""Schweiz (/ch/) card scenes — 2026-12-24. Same rules as scenes_intl.py: no text, no digits, no faces, blue-violet palette, no brown/green,
a different scene per card. Swiss props kept in this file only: snow-capped Alps silhouette, chalet with a wide roof, cowbell with strap,
cable-car gondola on a rope, clock tower, fondue pot, pocket knife and lake boat — all drawn in lavender / indigo / violet.
usage: python3 /tmp/ch_work/render_ch.py [--write]   (re-reads card_images.json right before writing, adds only ch keys)"""
from lib import *
from scenes_br import key_icon
from scenes_intl import seal, cash_register, apartment, truck, laptop
from scenes_fr import payslip
from scenes_dk import boat, socket_clock

SHEET = "/home/claude/redesign_shots/cards_sheet_ch.png"
COLS = 5
p = place
G = 392


def u(key, parts, **kw):
    return lambda: scene(key, parts, **kw)


def alps(w=640, col=None, snow=None, op=.6, seed=3, strong=True):
    """row of peaks with snow caps (backdrop silhouette, one sharp Matterhorn-like peak)"""
    col = C["lav"] if strong else (col or C["lav2"])
    op = .62 if strong else op
    snow = snow or C["white"]
    rng = random.Random(seed)
    n = 5
    bw = w / n
    out = []
    for i in range(n):
        x0 = -w / 2 + i * bw - bw * .25
        h = rng.uniform(.8, 1.05) * bw * (1.9 if i == 2 else 1.3)
        xp = x0 + bw * (.62 if i == 2 else .5)
        x1 = x0 + bw * 1.5
        out.append(f'<path d="M{x0:.0f} 0L{xp:.0f} {-h:.0f}L{x1:.0f} 0z" fill="{col}" opacity="{op}"/>')
        cap = h * .28
        out.append(f'<path d="M{xp - (xp - x0) * .28:.0f} {-h + cap:.0f}L{xp:.0f} {-h:.0f}L{xp + (x1 - xp) * .28:.0f} {-h + cap:.0f}'
                   f'L{xp + 6:.0f} {-h + cap * .7:.0f}L{xp - 8:.0f} {-h + cap * .85:.0f}z" fill="{snow}" opacity=".9"/>')
    return ''.join(out)


def chalet(w=190, col=None, roof=None):
    col = col or C["paper"]
    roof = roof or C["ind2"]
    h = w * .55
    return (f'<rect x="{-w * .42:.0f}" y="{-h:.0f}" width="{w * .84:.0f}" height="{h:.0f}" rx="6" fill="{col}" stroke="{C["lav"]}" stroke-width="4"/>'
            f'<path d="M{-w * .62:.0f} {-h + 8:.0f}L0 {-h - w * .34:.0f}L{w * .62:.0f} {-h + 8:.0f}z" fill="{roof}"/>'
            f'<rect x="{-w * .36:.0f}" y="{-h * .58:.0f}" width="{w * .72:.0f}" height="10" rx="4" fill="{C["vio2"]}"/>'
            + ''.join(f'<rect x="{-w * .36 + k * w * .09:.0f}" y="{-h * .58 + 10:.0f}" width="5" height="{h * .14:.0f}" fill="{C["vio2"]}"/>' for k in range(9))
            + f'<rect x="{-w * .3:.0f}" y="{-h * .88:.0f}" width="{w * .16:.0f}" height="{h * .2:.0f}" rx="3" fill="{C["sky"]}"/>'
            f'<rect x="{w * .14:.0f}" y="{-h * .88:.0f}" width="{w * .16:.0f}" height="{h * .2:.0f}" rx="3" fill="{C["sky"]}"/>'
            f'<rect x="{-w * .08:.0f}" y="{-h * .38:.0f}" width="{w * .16:.0f}" height="{h * .38:.0f}" rx="4" fill="{C["ind"]}"/>'
            f'<circle cx="{-w * .4:.0f}" cy="{-h * .22:.0f}" r="9" fill="{C["pink"]}"/><circle cx="{w * .4:.0f}" cy="{-h * .22:.0f}" r="9" fill="{C["pink"]}"/>')


def cowbell(h=150, col=None, strap=None):
    col = col or C["gold"]
    strap = strap or C["vio2"]
    return (f'<path d="M{-h * .45:.0f} {-h * .98:.0f}Q0 {-h * 1.35:.0f} {h * .45:.0f} {-h * .98:.0f}" fill="none" stroke="{strap}" stroke-width="18" stroke-linecap="round"/>'
            + ''.join(f'<circle cx="{-h * .3 + k * h * .15:.0f}" cy="{-h * 1.14 + abs(k - 2) * h * .045:.0f}" r="4" fill="{C["white"]}"/>' for k in range(5))
            + f'<path d="M{-h * .26:.0f} {-h * .86:.0f}H{h * .26:.0f}L{h * .4:.0f} {-h * .12:.0f}Q0 0 {-h * .4:.0f} {-h * .12:.0f}z" fill="{col}"/>'
            f'<path d="M{-h * .2:.0f} {-h * .74:.0f}L{-h * .28:.0f} {-h * .2:.0f}" stroke="{C["gold3"]}" stroke-width="8" stroke-linecap="round"/>'
            f'<circle cx="0" cy="{-h * .04:.0f}" r="{h * .07:.0f}" fill="{C["ink"]}"/>')


def gondola(w=150, col=None, rope_w=600, angle=-12):
    """cable-car cabin hanging from a rope"""
    col = col or C["vio2"]
    import math as _m
    dy = _m.tan(_m.radians(angle)) * rope_w / 2
    return (f'<path d="M{-rope_w / 2:.0f} {-dy - 120:.0f}L{rope_w / 2:.0f} {dy - 120:.0f}" stroke="{C["ink2"]}" stroke-width="4"/>'
            f'<path d="M0 -120V-80" stroke="{C["ink2"]}" stroke-width="6"/><circle cx="0" cy="-120" r="10" fill="{C["ink2"]}"/>'
            f'<rect x="{-w / 2:.0f}" y="-80" width="{w:.0f}" height="{w * .62:.0f}" rx="16" fill="{col}"/>'
            f'<rect x="{-w / 2 + 12:.0f}" y="-68" width="{w - 24:.0f}" height="{w * .26:.0f}" rx="8" fill="{C["pale"]}"/>'
            f'<path d="M0 -68V{-68 + w * .26:.0f}" stroke="{col}" stroke-width="5"/>'
            f'<rect x="{-w / 2:.0f}" y="{-80 + w * .5:.0f}" width="{w:.0f}" height="8" fill="{C["ind"]}"/>')


def clock_tower(h=260, col=None):
    col = col or C["lav"]
    w = h * .32
    return (f'<rect x="{-w / 2:.0f}" y="{-h * .8:.0f}" width="{w:.0f}" height="{h * .8:.0f}" fill="{col}"/>'
            f'<path d="M{-w * .65:.0f} {-h * .8:.0f}L0 {-h:.0f}L{w * .65:.0f} {-h * .8:.0f}z" fill="{C["ind2"]}"/>'
            f'<circle cx="0" cy="{-h * .62:.0f}" r="{w * .36:.0f}" fill="{C["paper"]}" stroke="{C["gold"]}" stroke-width="6"/>'
            f'<path d="M0 {-h * .62:.0f}V{-h * .62 - w * .26:.0f}M0 {-h * .62:.0f}L{w * .2:.0f} {-h * .6:.0f}" stroke="{C["ink"]}" stroke-width="5" stroke-linecap="round"/>'
            f'<path d="M{-w * .22:.0f} 0V{-h * .22:.0f}Q0 {-h * .34:.0f} {w * .22:.0f} {-h * .22:.0f}V0z" fill="{C["ind"]}"/>')


def fondue_pot(w=170, col=None):
    col = col or C["vio2"]
    return (f'<path d="M{-w * .3:.0f} 0L{-w * .2:.0f} {-w * .3:.0f}M{w * .3:.0f} 0L{w * .2:.0f} {-w * .3:.0f}" stroke="{C["ink2"]}" stroke-width="8" stroke-linecap="round"/>'
            f'<path d="M-14 -6Q0 -40 14 -6z" fill="{C["coral"]}"/>'
            f'<path d="M{-w / 2:.0f} {-w * .55:.0f}H{w / 2:.0f}Q{w * .46:.0f} {-w * .22:.0f} 0 {-w * .22:.0f}Q{-w * .46:.0f} {-w * .22:.0f} {-w / 2:.0f} {-w * .55:.0f}z" fill="{col}"/>'
            f'<ellipse cx="0" cy="{-w * .55:.0f}" rx="{w / 2:.0f}" ry="{w * .1:.0f}" fill="{C["gold3"]}"/>'
            f'<path d="M{w / 2:.0f} {-w * .48:.0f}H{w * .85:.0f}" stroke="{C["ind"]}" stroke-width="12" stroke-linecap="round"/>'
            f'<path d="M{-w * .15:.0f} {-w * .58:.0f}L{-w * .35:.0f} {-w * 1.05:.0f}M{w * .1:.0f} {-w * .58:.0f}L{w * .28:.0f} {-w * 1.02:.0f}" stroke="{C["ink2"]}" stroke-width="5" stroke-linecap="round"/>'
            f'<circle cx="{-w * .35:.0f}" cy="{-w * 1.05:.0f}" r="9" fill="{C["gold"]}"/><circle cx="{w * .28:.0f}" cy="{-w * 1.02:.0f}" r="9" fill="{C["gold"]}"/>')


def pocket_knife(l=200, col=None):
    col = col or C["vio"]
    return (f'<path d="M{-l * .05:.0f} -18L{l * .5:.0f} -60L{l * .52:.0f} -48L{l * .05:.0f} -8z" fill="{C["lav2"]}" stroke="{C["lav"]}" stroke-width="3"/>'
            f'<path d="M{-l * .1:.0f} -14L{-l * .42:.0f} -70" stroke="{C["lav"]}" stroke-width="9" stroke-linecap="round"/>'
            f'<rect x="{-l / 2:.0f}" y="-22" width="{l:.0f}" height="44" rx="22" fill="{col}"/>'
            f'<path d="M-10 0h20M0 -10v20" stroke="{C["white"]}" stroke-width="7" stroke-linecap="round"/>'
            f'<circle cx="{-l * .4:.0f}" cy="0" r="6" fill="{C["lav2"]}"/><circle cx="{l * .4:.0f}" cy="0" r="6" fill="{C["lav2"]}"/>')


def franc(r=44, col=None):
    """five-franc-like coin: rim with dots, plain face"""
    col = col or C["lav"]
    dots = ''.join(f'<circle cx="{r * .78 * math.cos(a * math.pi / 8):.1f}" cy="{r * .78 * math.sin(a * math.pi / 8):.1f}" r="3" fill="{C["ind2"]}"/>' for a in range(16))
    return (f'<circle r="{r}" fill="{col}" stroke="{C["ind2"]}" stroke-width="5"/>{dots}'
            f'<circle r="{r * .5:.0f}" fill="{C["lav2"]}"/>')


def plus_sign(x, y, s=22, col=None):
    col = col or C["coral2"]
    return f'<path d="M{x - s} {y}h{2 * s}M{x} {y - s}v{2 * s}" stroke="{col}" stroke-width="12" stroke-linecap="round"/>'


def minus_sign(x, y, s=22, col=None):
    col = col or C["sky2"]
    return f'<path d="M{x - s} {y}h{2 * s}" stroke="{col}" stroke-width="12" stroke-linecap="round"/>'


def three_pillars(h=190, cols=None):
    """three columns under one roof (pension pillars)"""
    cols = cols or (C["ind2"], C["vio2"], C["lav"])
    w = 46
    out = [f'<path d="M-130 {-h}L0 {-h - 60}L130 {-h}z" fill="{C["ind"]}"/>', f'<rect x="-135" y="{-h}" width="270" height="14" rx="4" fill="{C["ink2"]}"/>']
    for i, cl in enumerate(cols):
        x = -90 + i * 90
        out.append(f'<rect x="{x - w / 2}" y="{-h + 14}" width="{w}" height="{h - 28}" rx="6" fill="{cl}"/>')
        out.append(f'<path d="M{x - w / 2 + 12} {-h + 30}V-24M{x + w / 2 - 12} {-h + 30}V-24" stroke="{C["white"]}" stroke-width="4" opacity=".45"/>')
    out.append(f'<rect x="-145" y="-16" width="290" height="16" rx="5" fill="{C["ink2"]}"/>')
    return ''.join(out)


def rail_car(w=230, col=None):
    """small red-free mountain train car (violet)"""
    col = col or C["vio2"]
    return (f'<rect x="{-w / 2:.0f}" y="-110" width="{w:.0f}" height="90" rx="18" fill="{col}"/>'
            + ''.join(f'<rect x="{-w / 2 + 16 + k * (w - 32) / 4:.0f}" y="-96" width="{(w - 32) / 4 - 10:.0f}" height="34" rx="6" fill="{C["pale"]}"/>' for k in range(4))
            + f'<rect x="{-w / 2:.0f}" y="-44" width="{w:.0f}" height="10" fill="{C["gold3"]}"/>'
            f'<circle cx="{-w * .3:.0f}" cy="-14" r="16" fill="{C["ink2"]}"/><circle cx="{w * .3:.0f}" cy="-14" r="16" fill="{C["ink2"]}"/>'
            f'<path d="M{-w * .6:.0f} 2H{w * .6:.0f}" stroke="{C["ink"]}" stroke-width="6"/>')


def stroller_safe():
    """stroller from scenes_intl if present, else a simple pram"""
    try:
        from scenes_intl import stroller
        return stroller()
    except Exception:
        return (f'<path d="M-70 -120A70 70 0 0 1 0 -190V-120z" fill="{C["vio2"]}"/><rect x="-80" y="-120" width="150" height="50" rx="20" fill="{C["lav"]}"/>'
                f'<circle cx="-50" cy="-30" r="22" fill="{C["ink2"]}"/><circle cx="40" cy="-30" r="22" fill="{C["ink2"]}"/>')


SCENES = [
    # ---------------------------------------------------------------- Arbeit & Lohn
    ("/ch/brutto-netto-rechner.html", "ch-brutto-netto", u("ch-brutto-netto", [
        p(alps(620, C["lav2"], op=.55), 400, G - 4),
        shadow(280, G, 100), p(payslip(150, 200), 280, 290, 1, -5),
        p(arrow(110, C["coral2"], 0, 16), 410, 270),
        shadow(540, G, 90), p(wallet(160, 110, C["ind"]), 540, 335, 1, 4), p(franc(30), 520, 245), p(franc(24, C["lav2"]), 600, 230)], bg=4)),
    ("/ch/stundenlohn-ferienentschaedigung-rechner.html", "ch-stundenlohn-ferien", u("ch-stundenlohn-ferien", [
        p(sun(44), 660, 100), p(alps(520, C["lav2"], op=.5, seed=7), 520, G - 4),
        shadow(250, G, 90), p(clock(70, C["ind"]), 250, 280), plus_sign(360, 270, 22),
        shadow(500, G, 80), p(suitcase(120, 150, C["vio2"]), 480, G), p(coin_stack(3), 620, 370)], bg=1)),
    ("/ch/ueberstunden-rechner.html", "ch-ueberstunden", u("ch-ueberstunden", [
        p(moon(40, C["lav"]), 650, 105), sparkle(580, 80, 10, C["gold3"]),
        shadow(280, G, 110), p(clock_tower(250), 280, G),
        plus_sign(430, 220, 24, C["coral2"]), shadow(560, G, 90), p(time_clock(160), 560, 320), p(franc(22), 670, 300)], bg=7)),
    # ---------------------------------------------------------------- Steuern & MWST
    ("/ch/mwst-rechner.html", "ch-mwst", u("ch-mwst", [
        shadow(290, G, 130), p(cash_register(210), 290, G), p(tag(120, 78, C["vio2"]), 470, 200, 1, 14),
        p(receipt(100, 150), 545, 300, 1, -8), shadow(545, G, 50), plus_sign(420, 330, 18), minus_sign(470, 330, 18),
        p(cowbell(100), 655, 345, .85, 8)], bg=3)),
    # ---------------------------------------------------------------- Sozialversicherungen
    ("/ch/arbeitslosengeld-rechner.html", "ch-alv-taggeld", u("ch-alv-taggeld", [
        shadow(250, G, 90), p(briefcase(160, 110, C["ind2"]), 250, 340), p(umbrella(100, C["vio2"]), 250, 250, .9),
        p(calendar(150, 150, mark=(1, 1), marks2=((2, 1), (3, 1), (4, 1), (0, 2)), band=C["vio2"]), 470, 285, 1, -4), shadow(470, G, 70),
        shadow(640, G, 60), p(franc(36), 640, 340), p(franc(28, C["lav2"]), 660, 285)], bg=2)),
    ("/ch/mutterschaftsentschaedigung-rechner.html", "ch-mutterschaft", u("ch-mutterschaft", [
        p(alps(560, C["lav2"], op=.45, seed=11), 560, G - 4),
        shadow(280, G, 100), p(stroller_safe(), 280, G), p(heart(30, C["pink"]), 410, 180),
        shadow(540, G, 70), p(calendar(140, 140, mark=(2, 2), marks2=((3, 2), (4, 2), (0, 3)), band=C["ind2"]), 540, 290, 1, 6),
        p(envelope(100, 66, C["vio2"]), 660, 340, .8, -8)], bg=6)),
    ("/ch/benefits/", "ch-sozialleistungen", u("ch-sozialleistungen", [
        p(alps(640, C["lav2"], op=.5, seed=5), 400, G - 4),
        shadow(290, G, 140), p(family(C["vio2"]), 290, G), p(heart(32, C["coral"]), 460, 180),
        shadow(540, G, 70), p(shield(150, C["ind2"]), 540, 340), p(doc(90, 120, 3, accent=C["ind"]), 660, 330, .9, 8)], bg=5)),
    # ---------------------------------------------------------------- Wohnen
    ("/ch/mieten-oder-kaufen-rechner.html", "ch-mieten-kaufen", u("ch-mieten-kaufen", [
        p(alps(700, C["lav2"], op=.5, seed=2), 400, G - 4),
        shadow(260, G, 110), p(chalet(180), 260, G), p(key_icon(), 380, 200, .8, 25),
        shadow(560, G, 90), p(apartment(150, 210), 560, G), p(scales(160, -8, 110), 450, G - 6, .6)], bg=0)),
    # ---------------------------------------------------------------- Vorsorge & Sparen
    ("/ch/saeule-3a-rechner.html", "ch-saeule-3a", u("ch-saeule-3a", [
        shadow(300, G, 150), p(three_pillars(190), 300, G),
        shadow(560, G, 90), p(piggy(150, C["vio2"]), 560, 330), p(franc(24), 560, 220), minus_sign(660, 200, 18, C["sky2"]),
        p(receipt(80, 120), 680, 330, .8, 10)], bg=2)),
    ("/ch/altersvorsorge-rechner.html", "ch-altersvorsorge", u("ch-altersvorsorge", [
        p(sun(40), 160, 100), p(alps(520, C["lav2"], op=.5, seed=9), 300, G - 4),
        shadow(290, G, 110), p(beach_chair(), 260, G), p(hourglass(150, C["ind2"]), 380, 300),
        shadow(570, G, 100), p(piggy(170, C["vio2"]), 570, 330), p(chart_card(120, 90, "line", "up", C["ind"]), 660, 180, .8, 6)], bg=4)),
    ("/ch/sparziel-rechner.html", "ch-sparziel", u("ch-sparziel", [
        p(mountain_flag(300), 290, G), shadow(560, G, 80), p(jar(140, C["ind2"], .55), 560, G),
        p(franc(22), 560, 215), p(franc(18, C["lav2"]), 610, 185), p(arrow(90, C["coral2"], -40, 14), 440, 200)], bg=1)),
    ("/ch/notgroschen-rechner.html", "ch-notgroschen", u("ch-notgroschen", [
        p(cloud(170, C["lav"]), 320, 125), p(droplet(10), 280, 195), p(droplet(11), 340, 215), p(droplet(9), 390, 190),
        shadow(320, G, 120), p(umbrella(110, C["vio2"]), 320, 300), p(piggy(130, C["ind2"]), 320, 350, .8),
        shadow(580, G, 70), p(pocket_knife(170), 580, 330, 1, -10)], bg=6)),
    # ---------------------------------------------------------------- Budget & Schulden
    ("/ch/haushaltsbudget-rechner.html", "ch-budget-50-30-20", u("ch-budget-50-30-20", [
        p(pie(100, (.5, .3, .2), (C["ind"], C["vio2"], C["lav"])), 290, 255), shadow(290, G, 100),
        shadow(520, G, 60), p(envelope(110, 72, C["ind2"]), 500, 340, 1, -6), p(envelope(110, 72, C["vio2"]), 560, 300, 1, 4),
        p(envelope(110, 72, C["lav"]), 620, 345, 1, -2)], bg=0)),
    ("/ch/schuldenabbau-rechner.html", "ch-schuldenabbau", u("ch-schuldenabbau", [
        shadow(290, G, 110), p(credit_card(180, 114, C["ind"]), 290, 300, 1, -12), p(chain(4, C["lav"]), 460, 240, 1, 10),
        p(scissors(1.1), 470, 330, 1, 20), shadow(620, G, 70),
        p(stairs(4, 150, 110, C["lav"], down=True), 640, G)], bg=3)),
    ("/ch/vermoegen-berechnen.html", "ch-nettovermoegen", u("ch-nettovermoegen", [
        shadow(260, G, 110), p(bank(190), 260, G),
        p(scales(200, -10, 140), 470, G - 4),
        shadow(640, G, 70), p(coin_stack(4), 630, 370), p(franc(26), 650, 270)], bg=5)),
    # ---------------------------------------------------------------- Auto
    ("/ch/auto-import-rechner.html", "ch-auto-import", u("ch-auto-import", [
        p(alps(760, C["lav2"], op=.5, seed=4), 400, 384), p(road(760), 400, 400),
        p(truck(240), 270, 368), p(car(170, C["vio2"]), 270, 250, .8),
        p(doc(110, 140, 4, accent=C["ind2"], check=True), 580, 290, 1, 6), p(seal(26), 610, 330)], bg=2, ground=False)),
    # ---------------------------------------------------------------- Alltagshelfer
    ("/ch/waehrungsrechner.html", "ch-franken-umrechnen", u("ch-franken-umrechnen", [
        p(globe(80), 250, 250), shadow(250, G, 90),
        p(franc(46), 440, 260), p(arrow(80, C["coral2"], 0, 14), 520, 200), p(arrow(80, C["sky2"], 180, 14), 520, 320),
        shadow(640, G, 70), p(banknote(130, 70, C["vio2"]), 640, 300, 1, 8), p(banknote(130, 70, C["lav"]), 650, 350, 1, -4)], bg=3)),
    ("/ch/rabatt-rechner.html", "ch-rabatt", u("ch-rabatt", [
        shadow(280, G, 120), p(shop(210), 280, G), p(tag(130, 84, C["coral"]), 470, 200, 1, -14),
        shadow(600, G, 70), p(cart(170), 600, G - 4), minus_sign(480, 300, 22, C["vio2"])], bg=1)),
    ("/ch/tage-rechner.html", "ch-tage", u("ch-tage", [
        shadow(250, G, 90), p(calendar(150, 150, mark=(1, 1), band=C["ind2"]), 250, 290, 1, -6),
        p(arrow(130, C["coral2"], 0, 16), 400, 260),
        shadow(560, G, 90), p(calendar(150, 150, mark=(4, 3), band=C["vio2"]), 560, 290, 1, 6), p(clock_tower(150), 690, G, .8)], bg=4)),
    ("/ch/feiertage-2027.html", "ch-feiertage-2027", u("ch-feiertage-2027", [
        p(alps(600, C["lav2"], op=.55, seed=8), 420, G - 4),
        shadow(250, G, 90), p(calendar(150, 150, mark=(2, 1), marks2=((3, 1),), band=C["vio2"]), 250, 290, 1, -6),
        p(gondola(130, C["vio2"], 520, -14), 500, 300),
        sparkle(640, 110, 12, C["gold"]), sparkle(380, 90, 9, C["gold3"])], bg=7)),
    # ---------------------------------------------------------------- Rendite & Anlagen
    ("/ch/rendite-rechner-cagr.html", "ch-rendite-cagr", u("ch-rendite-cagr", [
        p(alps(520, C["lav2"], op=.45, seed=6), 300, G - 4),
        p(chart_card(200, 140, "line", "up", C["ind2"]), 300, 280, 1, -4), shadow(300, G, 90),
        shadow(560, G, 80), p(coin_tree(200), 560, G), sparkle(660, 140, 12, C["gold"])], bg=0)),
    # ---------------------------------------------------------------- Prüfungen
    ("exam:ch/ems", "ch-exam-ems", u("ch-exam-ems", [
        p(alps(520, C["lav2"], op=.45, seed=12), 600, G - 4),
        shadow(300, G, 110), p(answer_card(170, 210), 300, 280, 1, -4), p(pencil(160), 310, 290, .8, 35),
        p(stethoscope(), 530, 270), shadow(560, G, 80), p(books(170), 580, G), p(stopwatch(50), 690, 170, .8)], bg=3)),
]

