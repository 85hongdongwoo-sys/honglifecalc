"""Belgique (/be/) card scenes — 2026-12-23. Same rules as scenes_intl.py: no text, no digits, no faces, blue-violet palette, no brown/green,
a different scene per card. Belgian props kept in this file only: stepped-gable house fronts (pignons à gradins) and a nine-sphere
"atomium"-like silhouette, drawn only in lavender / indigo / violet.
usage: python3 /tmp/be_work/render_be.py [--write]   (re-reads card_images.json right before writing, adds only be keys)"""
from lib import *
from scenes_br import key_icon
from scenes_intl import seal, cash_register, apartment
from scenes_fr import payslip

SHEET = "/home/claude/redesign_shots/cards_sheet_be.png"
COLS = 5
p = place
G = 392


def u(key, parts, **kw):
    return lambda: scene(key, parts, **kw)


def gables(w=560, col=None, op=.55, n=5, seed=2):
    """row of stepped-gable house fronts (backdrop silhouette)"""
    col = col or C["lav2"]
    rng = random.Random(seed)
    bw = w / n
    out = []
    for i in range(n):
        x0 = -w / 2 + i * bw
        h = rng.uniform(.9, 1.25) * bw * 1.25
        steps = 3
        d = f'M{x0:.0f} 0V{-h:.0f}'
        sw, sh = bw / (2 * steps + 1), bw * .16
        y = -h
        x = x0
        for k in range(steps):
            d += f'H{x + sw:.0f}V{y - sh:.0f}'
            x += sw
            y -= sh
        d += f'H{x + sw:.0f}'
        x += sw
        for k in range(steps):
            d += f'V{y + sh:.0f}H{x + sw:.0f}'
            x += sw
            y += sh
        d += f'V0z'
        out.append(f'<path d="{d}" fill="{col}" opacity="{op}"/>')
        out.append(f'<rect x="{x0 + bw * .38:.0f}" y="{-h * .62:.0f}" width="{bw * .24:.0f}" height="{h * .22:.0f}" rx="4" fill="#ffffff" opacity=".55"/>')
    return ''.join(out)


def atom_tower(s=1.0, col=None, col2=None):
    """nine spheres joined by tubes (cube on its corner) — simple silhouette"""
    col = col or C["lav"]
    col2 = col2 or C["ind2"]
    pts = [(0, -210), (-70, -160), (70, -160), (0, -130), (-70, -95), (70, -95), (0, -65), (0, -160), (0, -100)]
    links = [(0, 1), (0, 2), (0, 7), (1, 3), (2, 3), (1, 4), (2, 5), (3, 6), (4, 6), (5, 6), (7, 8), (8, 6), (1, 7), (2, 7)]
    out = [f'<path d="M-14 0L-6 -65M14 0L6 -65M-40 0L-20 -70M40 0L20 -70" stroke="{col}" stroke-width="7" stroke-linecap="round"/>']
    for a, b in links:
        (x1, y1), (x2, y2) = pts[a], pts[b]
        out.append(f'<path d="M{x1 * s:.0f} {y1 * s:.0f}L{x2 * s:.0f} {y2 * s:.0f}" stroke="{col}" stroke-width="{8 * s:.0f}" stroke-linecap="round"/>')
    for i, (x, y) in enumerate(pts):
        out.append(f'<circle cx="{x * s:.0f}" cy="{y * s:.0f}" r="{17 * s:.0f}" fill="{col2 if i in (0, 3, 6) else C["paper"]}" stroke="{col2}" stroke-width="{5 * s:.0f}"/>')
    return ''.join(out)


def plus_sign(x, y, s=22, col=None):
    col = col or C["coral2"]
    return f'<path d="M{x - s} {y}h{2 * s}M{x} {y - s}v{2 * s}" stroke="{col}" stroke-width="12" stroke-linecap="round"/>'


def minus_sign(x, y, s=22, col=None):
    col = col or C["sky2"]
    return f'<path d="M{x - s} {y}h{2 * s}" stroke="{col}" stroke-width="12" stroke-linecap="round"/>'


def door_exit(w=110, h=180, col=None):
    """half-open door (end of contract)"""
    col = col or C["ind2"]
    return (f'<rect x="{-w / 2}" y="{-h}" width="{w}" height="{h}" rx="8" fill="{C["lav2"]}"/>'
            f'<path d="M{-w / 2 + 6} {-h + 6}L{w * .2:.0f} {-h + 22}V-16L{-w / 2 + 6} -6z" fill="{col}"/>'
            f'<circle cx="{w * .08:.0f}" cy="{-h / 2:.0f}" r="6" fill="{C["gold"]}"/>')


SCENES = [
    # ---------------------------------------------------------------- travail et salaire
    ("/be/salaire-brut-net.html", "be-salaire-brut-net", u("be-salaire-brut-net", [
        p(gables(560, C["lav2"], .6), 400, G - 4),
        shadow(290, G, 100), p(payslip(150, 200), 290, 285, 1, -5),
        p(arrow(110, C["coral2"], 0, 16), 420, 270),
        shadow(540, G, 90), p(wallet(160, 110, C["ind"]), 540, 330, 1, 4), p(banknote(120, 62, C["vio2"]), 530, 245, .9, 10),
        p(coin(20), 660, 230)], bg=4)),
    ("/be/calcul-preavis-licenciement.html", "be-preavis-licenciement", u("be-preavis-licenciement", [
        shadow(270, G, 90), p(door_exit(120, 200), 270, G),
        p(calendar(150, 150, mark=(1, 1), marks2=((2, 1), (3, 1), (4, 1), (0, 2), (1, 2)), band=C["vio2"]), 470, 280, 1, -4), shadow(470, G, 70),
        shadow(630, G, 60), p(box(130, C["lav"]), 630, 350), p(envelope(100, 66, C["ind2"]), 700, 170, .8, 10)], bg=2)),
    ("/be/calcul-salaire-minimum.html", "be-salaire-minimum", u("be-salaire-minimum", [
        shadow(270, G, 90), p(coin_stack(3), 250, 370), p(coin_stack(5), 330, 370),
        p(stairs(4, 200, 120, C["lav"], down=False), 480, G), p(seal(30), 480, 220),
        p(clock(64, C["ind"]), 650, 230), shadow(650, G, 50), p(banknote(110, 58, C["vio2"]), 640, 350, .9, -6)], bg=6)),
    ("/be/calcul-heures-supplementaires.html", "be-heures-supplementaires", u("be-heures-supplementaires", [
        p(moon(40, C["lav"]), 640, 110), sparkle(560, 90, 10, C["gold3"]),
        shadow(290, G, 110), p(alarm_clock(80), 290, 290), plus_sign(420, 210, 24, C["coral2"]),
        shadow(540, G, 90), p(time_clock(170), 540, 320), p(coin(20), 660, 300)], bg=7)),
    ("/be/calcul-pecule-vacances.html", "be-pecule-vacances", u("be-pecule-vacances", [
        p(sun(46), 650, 105), shadow(250, G, 110), p(parasol(150), 250, G), p(beach_chair(), 330, G),
        shadow(540, G, 90), p(envelope(150, 98, C["vio2"]), 540, 330, 1, -6), p(coin(24), 520, 250), p(coin(20), 580, 235)], bg=1)),
    # ---------------------------------------------------------------- TVA
    ("/be/calcul-tva.html", "be-tva", u("be-tva", [
        shadow(290, G, 130), p(cash_register(210), 290, G), p(tag(120, 78, C["vio2"]), 470, 200, 1, 14),
        p(receipt(100, 150), 610, 300, 1, -8), shadow(610, G, 50), plus_sign(460, 330, 18), minus_sign(520, 330, 18)], bg=3)),
    # ---------------------------------------------------------------- aides
    ("/be/benefits/", "be-aides-publiques", u("be-aides-publiques", [
        p(atom_tower(1.0, C["lav2"], C["lav"]), 640, G - 6),
        shadow(290, G, 140), p(family(C["vio2"]), 290, G), p(heart(32, C["coral"]), 470, 190),
        shadow(500, G, 70), p(doc(110, 140, 4, accent=C["ind"]), 500, 320, 1, 6), p(seal(24), 530, 360)], bg=5)),
    # ---------------------------------------------------------------- logement
    ("/be/calcul-droits-enregistrement.html", "be-droits-enregistrement", u("be-droits-enregistrement", [
        p(gables(600, C["lav2"], .7, 6, seed=5), 400, G - 4),
        shadow(300, G, 120), p(house(180, roof=C["vio"]), 300, G), p(key_icon(), 430, 200, .8, 25),
        shadow(560, G, 70), p(doc(120, 160, 5, accent=C["ind2"], check=True), 560, 310, 1, 6), p(pen(160), 600, 300, .8, -35)], bg=0)),
    # ---------------------------------------------------------------- épargne et pension
    ("/be/calcul-epargne-retraite.html", "be-epargne-retraite", u("be-epargne-retraite", [
        p(sun(40), 170, 110), shadow(300, G, 110), p(hourglass(170, C["ind2"]), 300, 300),
        shadow(530, G, 100), p(piggy(180, C["vio2"]), 530, 330), p(coin(22), 540, 210), p(coin(18), 650, 190), sparkle(430, 150, 12, C["gold"])], bg=2)),
    ("/be/calcul-objectif-epargne.html", "be-objectif-epargne", u("be-objectif-epargne", [
        p(mountain_flag(300), 300, G), shadow(560, G, 80), p(jar(140, C["ind2"], .55), 560, G),
        p(coin(20), 560, 220), p(coin(16), 600, 190), p(arrow(90, C["coral2"], -40, 14), 440, 200)], bg=4)),
    ("/be/epargne-de-precaution.html", "be-epargne-precaution", u("be-epargne-precaution", [
        p(cloud(170, C["lav"]), 330, 130), p(droplet(10), 290, 200), p(droplet(11), 350, 220), p(droplet(9), 400, 195),
        shadow(330, G, 120), p(umbrella(110, C["vio2"]), 330, 300), p(piggy(130, C["ind2"]), 330, 350, .8),
        shadow(570, G, 70), p(lifebuoy(70), 570, 320)], bg=6)),
    # ---------------------------------------------------------------- placements
    ("/be/calcul-interets-composes.html", "be-interets-composes", u("be-interets-composes", [
        p(coin_tree(240), 300, G), p(chart_card(180, 130, "line", "up", C["ind2"]), 550, 290, 1, 5), shadow(550, G, 70),
        p(coin(22), 660, 170), sparkle(200, 140, 14, C["gold"]), p(calendar(80, 80, mark=(3, 1), band=C["vio2"]), 680, 330, .9, -6)], bg=1)),
    # ---------------------------------------------------------------- crédit et budget
    ("/be/calcul-remboursement-dette.html", "be-remboursement-dette", u("be-remboursement-dette", [
        shadow(290, G, 110), p(credit_card(180, 114, C["ind"]), 290, 300, 1, -12), p(chain(4, C["lav"]), 460, 240, 1, 10),
        p(scissors(1.1), 470, 330, 1, 20), shadow(620, G, 70), p(calendar(130, 130, mark=(0, 0), marks2=((1, 0), (2, 0), (3, 0)), band=C["vio2"]), 620, 300, 1, 5)], bg=3)),
    ("/be/budget-50-30-20.html", "be-budget-50-30-20", u("be-budget-50-30-20", [
        p(pie(105, (.5, .3, .2), (C["ind"], C["vio2"], C["lav"])), 300, 260), shadow(300, G, 100),
        shadow(520, G, 60), p(wallet(150, 104, C["ind2"]), 520, 340, 1, -4), p(phone(90, 160), 660, 290, .9, 10)], bg=0)),
    ("/be/calcul-inflation.html", "be-inflation", u("be-inflation", [
        shadow(290, G, 130), p(cart(210), 290, G - 4), p(balloon(42, C["vio2"]), 460, 160), p(balloon(32, C["lav"]), 520, 200),
        p(receipt(90, 140), 640, 320, .9, 8), shadow(640, G, 60), p(arrow(80, C["coral2"], -60, 14), 600, 190)], bg=5)),
    # ---------------------------------------------------------------- auto
    ("/be/calcul-cout-carburant.html", "be-cout-carburant", u("be-cout-carburant", [
        p(gables(700, C["lav2"], .5, 7, seed=9), 400, 382), p(road(760), 400, 400), p(fuel_pump(180), 210, 372),
        p(car(220, C["vio2"]), 470, 340), p(map_card(150, 96), 660, 150, .9, 6)], bg=2, ground=False)),
    # ---------------------------------------------------------------- vie quotidienne
    ("/be/calcul-consommation-electrique.html", "be-consommation-electrique", u("be-consommation-electrique", [
        shadow(260, G, 90), p(washing_machine(150), 260, G - 70), p(bulb(150, C["gold3"]), 450, 260),
        p(plug(110), 560, 330, 1, -20), shadow(640, G, 60), p(meter(70), 650, 300)], bg=7)),
    ("/be/calcul-nombre-de-jours.html", "be-nombre-de-jours", u("be-nombre-de-jours", [
        shadow(250, G, 90), p(calendar(150, 150, mark=(1, 1), band=C["ind2"]), 250, 290, 1, -6),
        p(arrow(130, C["coral2"], 0, 16), 400, 260),
        shadow(560, G, 90), p(calendar(150, 150, mark=(4, 3), band=C["vio2"]), 560, 290, 1, 6), p(hourglass(100, C["lav"]), 690, 200, .8)], bg=4)),
    # ---------------------------------------------------------------- examens
    ("exam:be/toelatingsexamen-arts-tandarts", "be-exam-medecine", u("be-exam-medecine", [
        p(atom_tower(.9, C["lav2"], C["lav"]), 150, G - 6),
        shadow(330, G, 110), p(answer_card(170, 210), 330, 280, 1, -4), p(pencil(160), 340, 290, .8, 35),
        p(stethoscope(), 560, 270), shadow(570, G, 80), p(books(170), 590, G), p(star(18, C["gold"]), 690, 160)], bg=3)),
]
