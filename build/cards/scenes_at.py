"""Österreich (/at/) card scenes — 2026-12-24. Same rules as scenes_intl.py: no text, no digits, no faces, blue-violet palette, no brown/green,
a different scene per card. Austrian props kept in this file only: Riesenrad (giant Ferris wheel), Gothic cathedral spire with zig-zag tiled roof,
summit cross on a rounded alpine peak, Kaffeehaus cup on a small tray with a glass of water, Sachertorte slice, edelweiss flower,
tram car (Bim), chair lift, Mozartkugel-like round sweet, baroque palace front, euro coin — all drawn in lavender / indigo / violet.
usage: python3 /tmp/at_work/render_at.py [--write]   (re-reads card_images.json right before writing, adds only at keys)"""
from lib import *
from scenes_br import key_icon
from scenes_intl import seal, cash_register, apartment
from scenes_fr import payslip

SHEET = "/home/claude/redesign_shots/cards_sheet_at.png"
COLS = 5
p = place
G = 392


def u(key, parts, **kw):
    return lambda: scene(key, parts, **kw)


def peak_cross(w=360, col=None, op=.55):
    """one broad rounded alpine peak with snow and a small summit cross (Gipfelkreuz)"""
    col = col or C["lav"]
    h = w * .55
    return (f'<path d="M{-w / 2:.0f} 0Q{-w * .22:.0f} {-h * .55:.0f} {-w * .04:.0f} {-h:.0f}Q0 {-h - 8:.0f} {w * .04:.0f} {-h:.0f}Q{w * .25:.0f} {-h * .5:.0f} {w / 2:.0f} 0z" fill="{col}" opacity="{op}"/>'
            f'<path d="M{-w * .13:.0f} {-h * .72:.0f}Q{-w * .06:.0f} {-h * .93:.0f} 0 {-h - 4:.0f}Q{w * .07:.0f} {-h * .92:.0f} {w * .14:.0f} {-h * .7:.0f}'
            f'Q{w * .05:.0f} {-h * .78:.0f} {-w * .02:.0f} {-h * .7:.0f}Q{-w * .07:.0f} {-h * .78:.0f} {-w * .13:.0f} {-h * .72:.0f}z" fill="{C["white"]}" opacity=".92"/>'
            f'<path d="M0 {-h - 4:.0f}V{-h - 40:.0f}M-11 {-h - 30:.0f}H11" stroke="{C["ink2"]}" stroke-width="5" stroke-linecap="round"/>')


def ridge(w=760, col=None, op=.45, seed=4):
    """low rolling ridge line behind the scene (different from the Swiss sharp peaks)"""
    col = col or C["lav2"]
    rng = random.Random(seed)
    pts = []
    n = 7
    for i in range(n + 1):
        x = -w / 2 + i * w / n
        y = -rng.uniform(40, 95)
        pts.append((x, y))
    d = f'M{-w / 2:.0f} 0L{pts[0][0]:.0f} {pts[0][1]:.0f}'
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        d += f'Q{(x0 + x1) / 2:.0f} {min(y0, y1) - 30:.0f} {x1:.0f} {y1:.0f}'
    d += f'L{w / 2:.0f} 0z'
    return f'<path d="{d}" fill="{col}" opacity="{op}"/>'


def riesenrad(r=120, col=None):
    """giant Ferris wheel with red-free violet cabins on an A-frame"""
    col = col or C["ind2"]
    spokes = ''.join(f'<path d="M0 0L{r * math.cos(a * math.pi / 8):.1f} {r * math.sin(a * math.pi / 8):.1f}" stroke="{C["lav"]}" stroke-width="3"/>' for a in range(16))
    cabins = ''.join(f'<rect x="{(r + 6) * math.cos(a * math.pi / 5) - 13:.1f}" y="{(r + 6) * math.sin(a * math.pi / 5) - 4:.1f}" width="26" height="20" rx="5" fill="{C["vio2"] if a % 2 else C["coral"]}"/>' for a in range(10))
    return (f'<path d="M{-r * .55:.0f} {r * 1.45:.0f}L0 0L{r * .55:.0f} {r * 1.45:.0f}" fill="none" stroke="{C["ink2"]}" stroke-width="10" stroke-linejoin="round"/>'
            f'<circle r="{r}" fill="none" stroke="{col}" stroke-width="9"/><circle r="{r * .86:.0f}" fill="none" stroke="{C["lav"]}" stroke-width="3"/>'
            f'{spokes}{cabins}<circle r="14" fill="{C["ink2"]}"/>')


def spire(h=280, col=None):
    """Gothic cathedral tower with a zig-zag tiled roof block beside it"""
    col = col or C["lav"]
    w = h * .22
    zig = ''.join(f'<path d="M{w * .5 + k * 22:.0f} {-h * .28:.0f}l11 -12l11 12" fill="none" stroke="{C["gold3"]}" stroke-width="4"/>' for k in range(6))
    zig2 = ''.join(f'<path d="M{w * .5 + k * 22:.0f} {-h * .18:.0f}l11 -12l11 12" fill="none" stroke="{C["sky"]}" stroke-width="4"/>' for k in range(6))
    return (f'<path d="M{w * .45:.0f} 0V{-h * .3:.0f}L{w * .45 + 66:.0f} {-h * .5:.0f}L{w * .45 + 132:.0f} {-h * .3:.0f}V0z" fill="{C["ind2"]}"/>{zig}{zig2}'
            f'<rect x="{-w / 2:.0f}" y="{-h * .62:.0f}" width="{w:.0f}" height="{h * .62:.0f}" fill="{col}"/>'
            f'<path d="M{-w / 2:.0f} {-h * .62:.0f}L0 {-h:.0f}L{w / 2:.0f} {-h * .62:.0f}z" fill="{C["ind"]}"/>'
            + ''.join(f'<path d="M{-w / 2 + 4:.0f} {-h * (.62 + .07 * k):.0f}h{w - 8:.0f}" stroke="{C["lav"]}" stroke-width="3" opacity=".7"/>' for k in range(1, 5))
            + f'<path d="M{-w * .18:.0f} {-h * .2:.0f}V{-h * .42:.0f}Q0 {-h * .5:.0f} {w * .18:.0f} {-h * .42:.0f}V{-h * .2:.0f}z" fill="{C["ind"]}"/>'
            f'<circle cx="0" cy="{-h * .53:.0f}" r="{w * .2:.0f}" fill="{C["pale"]}" stroke="{C["ind2"]}" stroke-width="3"/>')


def coffee(w=150):
    """Kaffeehaus: cup on saucer and a glass of water on a small round tray"""
    return (f'<ellipse cx="0" cy="-6" rx="{w * .62:.0f}" ry="{w * .1:.0f}" fill="{C["lav"]}"/>'
            f'<ellipse cx="{-w * .18:.0f}" cy="-14" rx="{w * .3:.0f}" ry="{w * .06:.0f}" fill="{C["white"]}" stroke="{C["lav"]}" stroke-width="3"/>'
            f'<path d="M{-w * .36:.0f} {-w * .44:.0f}H{w * .0:.0f}Q{-w * .02:.0f} -16 {-w * .18:.0f} -16Q{-w * .34:.0f} -16 {-w * .36:.0f} {-w * .44:.0f}z" fill="{C["white"]}" stroke="{C["lav"]}" stroke-width="3"/>'
            f'<ellipse cx="{-w * .18:.0f}" cy="{-w * .44:.0f}" rx="{w * .18:.0f}" ry="{w * .04:.0f}" fill="{C["gold3"]}"/>'
            f'<path d="M{w * .0:.0f} {-w * .38:.0f}q{w * .12:.0f} 2 {w * .02:.0f} {w * .16:.0f}" fill="none" stroke="{C["lav"]}" stroke-width="5"/>'
            f'<path d="M{-w * .24:.0f} {-w * .52:.0f}q-8 -14 0 -28M{-w * .12:.0f} {-w * .52:.0f}q-8 -14 0 -28" fill="none" stroke="{C["lav"]}" stroke-width="4" stroke-linecap="round" opacity=".8"/>'
            f'<path d="M{w * .2:.0f} {-w * .62:.0f}H{w * .44:.0f}L{w * .41:.0f} -14H{w * .23:.0f}z" fill="{C["sky"]}" opacity=".55" stroke="{C["sky2"]}" stroke-width="3"/>')


def torte(w=170):
    """Sachertorte-like slice in violet tones with a cream dot"""
    return (f'<path d="M{-w / 2:.0f} -18L{w / 2:.0f} -40V-4L{-w / 2:.0f} 18z" fill="{C["ind"]}"/>'
            f'<path d="M{-w / 2:.0f} -18L{w / 2:.0f} -40L{w * .2:.0f} -70L{-w / 2:.0f} -48z" fill="{C["ink2"]}"/>'
            f'<path d="M{-w / 2:.0f} -48V18" stroke="{C["ink"]}" stroke-width="4"/>'
            f'<path d="M{-w / 2:.0f} 0L{w / 2:.0f} -22" stroke="{C["gold3"]}" stroke-width="6"/>'
            f'<ellipse cx="{w * .62:.0f}" cy="-10" rx="{w * .16:.0f}" ry="{w * .1:.0f}" fill="{C["white"]}"/>'
            f'<ellipse cx="0" cy="24" rx="{w * .7:.0f}" ry="{w * .07:.0f}" fill="{C["white"]}" stroke="{C["lav"]}" stroke-width="4"/>')


def edelweiss(r=46, col=None):
    col = col or C["white"]
    pet = ''.join(f'<ellipse cx="{r * .55 * math.cos(a * math.pi / 4):.1f}" cy="{r * .55 * math.sin(a * math.pi / 4):.1f}" rx="{r * .42:.1f}" ry="{r * .2:.1f}" '
                  f'transform="rotate({a * 45} {r * .55 * math.cos(a * math.pi / 4):.1f} {r * .55 * math.sin(a * math.pi / 4):.1f})" fill="{col}" stroke="{C["lav"]}" stroke-width="2"/>' for a in range(8))
    dots = ''.join(f'<circle cx="{r * .16 * math.cos(a):.1f}" cy="{r * .16 * math.sin(a):.1f}" r="{r * .09:.1f}" fill="{C["gold3"]}"/>' for a in (0, 2.1, 4.2))
    return f'<path d="M0 {r * .5:.0f}V{r * 2.2:.0f}" stroke="{C["lav"]}" stroke-width="6"/>{pet}<circle r="{r * .26:.1f}" fill="{C["gold"]}"/>{dots}'


def euro(r=40, col=None):
    """euro-like bimetal coin, plain face"""
    col = col or C["gold"]
    return (f'<circle r="{r}" fill="{C["lav"]}" stroke="{C["ind2"]}" stroke-width="4"/><circle r="{r * .62:.1f}" fill="{col}"/>'
            + ''.join(f'<circle cx="{r * .82 * math.cos(a * math.pi / 6):.1f}" cy="{r * .82 * math.sin(a * math.pi / 6):.1f}" r="2.6" fill="{C["gold3"]}"/>' for a in range(12))
            + sparkle(0, 0, r * .25, C["gold2"]))


def tram(w=250, col=None):
    """Vienna tram car (Bim) with pantograph, violet"""
    col = col or C["vio2"]
    return (f'<path d="M{-w * .1:.0f} -120L{w * .05:.0f} -150L{w * .2:.0f} -120" fill="none" stroke="{C["ink2"]}" stroke-width="5"/>'
            f'<rect x="{-w / 2:.0f}" y="-120" width="{w:.0f}" height="100" rx="20" fill="{col}"/>'
            f'<rect x="{-w / 2:.0f}" y="-70" width="{w:.0f}" height="14" fill="{C["white"]}"/>'
            + ''.join(f'<rect x="{-w / 2 + 14 + k * (w - 28) / 5:.0f}" y="-108" width="{(w - 28) / 5 - 10:.0f}" height="32" rx="6" fill="{C["pale"]}"/>' for k in range(5))
            + f'<circle cx="{-w * .32:.0f}" cy="-14" r="14" fill="{C["ink2"]}"/><circle cx="{w * .32:.0f}" cy="-14" r="14" fill="{C["ink2"]}"/>'
            f'<path d="M{-w * .62:.0f} 0H{w * .62:.0f}" stroke="{C["ink"]}" stroke-width="6"/>'
            f'<path d="M{-w * .62:.0f} -160H{w * .62:.0f}" stroke="{C["ink2"]}" stroke-width="3"/>')


def chairlift(w=520, angle=-10):
    dy = math.tan(math.radians(angle)) * w / 2
    return (f'<path d="M{-w / 2:.0f} {-dy - 150:.0f}L{w / 2:.0f} {dy - 150:.0f}" stroke="{C["ink2"]}" stroke-width="4"/>'
            f'<path d="M0 -150V-70" stroke="{C["ink2"]}" stroke-width="5"/>'
            f'<path d="M-46 -70H46V-60Q46 -30 20 -30H-46z" fill="{C["vio2"]}"/><path d="M-46 -70V-120" stroke="{C["vio2"]}" stroke-width="10" stroke-linecap="round"/>'
            f'<path d="M-40 -30L-30 -10" stroke="{C["ind"]}" stroke-width="6" stroke-linecap="round"/>')


def skis(l=200):
    return (f'<path d="M{-l / 2:.0f} -14H{l / 2 - 20:.0f}Q{l / 2:.0f} -14 {l / 2 + 6:.0f} -34" fill="none" stroke="{C["ind2"]}" stroke-width="12" stroke-linecap="round"/>'
            f'<path d="M{-l / 2 + 10:.0f} 6H{l / 2 - 10:.0f}Q{l / 2 + 10:.0f} 6 {l / 2 + 16:.0f} -14" fill="none" stroke="{C["vio2"]}" stroke-width="12" stroke-linecap="round"/>'
            f'<path d="M{-l * .2:.0f} 20L{-l * .05:.0f} -120M{l * .05:.0f} 20L{l * .2:.0f} -120" stroke="{C["ink2"]}" stroke-width="5" stroke-linecap="round"/>'
            f'<circle cx="{-l * .18:.0f}" cy="12" r="8" fill="none" stroke="{C["ink2"]}" stroke-width="3"/><circle cx="{l * .07:.0f}" cy="12" r="8" fill="none" stroke="{C["ink2"]}" stroke-width="3"/>')


def kugel(r=34):
    """round sweet wrapped in foil (Mozartkugel-like), plain"""
    return (f'<path d="M{-r * .9:.0f} {-r * .2:.0f}L{-r * 1.5:.0f} {-r * .7:.0f}L{-r * 1.45:.0f} {r * .4:.0f}z" fill="{C["lav"]}"/>'
            f'<path d="M{r * .9:.0f} {-r * .2:.0f}L{r * 1.5:.0f} {-r * .7:.0f}L{r * 1.45:.0f} {r * .4:.0f}z" fill="{C["lav"]}"/>'
            f'<circle r="{r}" fill="{C["gold"]}"/><circle r="{r * .55:.1f}" fill="{C["vio2"]}"/><circle cx="{-r * .3:.1f}" cy="{-r * .35:.1f}" r="{r * .14:.1f}" fill="{C["white"]}" opacity=".7"/>')


def palace(w=300, col=None):
    """long baroque palace front (Schönbrunn-like), plain shapes"""
    col = col or C["lilac"]
    h = w * .32
    win = ''.join(f'<rect x="{-w / 2 + 14 + k * (w - 28) / 9:.0f}" y="{-h * .8:.0f}" width="{(w - 28) / 9 - 10:.0f}" height="{h * .26:.0f}" rx="4" fill="{C["ind"]}"/>'
                  f'<rect x="{-w / 2 + 14 + k * (w - 28) / 9:.0f}" y="{-h * .42:.0f}" width="{(w - 28) / 9 - 10:.0f}" height="{h * .26:.0f}" rx="4" fill="{C["ind"]}"/>' for k in range(9))
    return (f'<rect x="{-w / 2:.0f}" y="{-h:.0f}" width="{w:.0f}" height="{h:.0f}" fill="{col}"/>'
            f'<rect x="{-w * .14:.0f}" y="{-h * 1.18:.0f}" width="{w * .28:.0f}" height="{h * 1.18:.0f}" fill="{col}" stroke="{C["gold"]}" stroke-width="4"/>'
            f'<path d="M{-w * .16:.0f} {-h * 1.18:.0f}L0 {-h * 1.42:.0f}L{w * .16:.0f} {-h * 1.18:.0f}z" fill="{C["lav"]}"/>'
            f'<rect x="{-w / 2 - 4:.0f}" y="{-h - 10:.0f}" width="{w + 8:.0f}" height="12" rx="3" fill="{C["lav"]}"/>{win}'
            f'<path d="M-16 0V{-h * .3:.0f}Q0 {-h * .45:.0f} 16 {-h * .3:.0f}V0z" fill="{C["ink2"]}"/>')


def plus_sign(x, y, s=22, col=None):
    col = col or C["coral2"]
    return f'<path d="M{x - s} {y}h{2 * s}M{x} {y - s}v{2 * s}" stroke="{col}" stroke-width="12" stroke-linecap="round"/>'


def minus_sign(x, y, s=22, col=None):
    col = col or C["sky2"]
    return f'<path d="M{x - s} {y}h{2 * s}" stroke="{col}" stroke-width="12" stroke-linecap="round"/>'


def two_envelopes():
    """13th and 14th salary: two envelopes with ribbons"""
    return (p(envelope(130, 86, C["ind2"]), -40, 10, 1, -8) + p(envelope(130, 86, C["vio2"]), 40, -30, 1, 6)
            + f'<path d="M30 -78q10 -20 22 0q12 -20 22 0" fill="none" stroke="{C["coral"]}" stroke-width="6" stroke-linecap="round"/>')


def box_items(w=170):
    """moving box with a plant-free set of office items (leaving a job)"""
    return (box(w, C["lav"]) + f'<rect x="{-w * .3:.0f}" y="{-w * .95:.0f}" width="{w * .26:.0f}" height="{w * .36:.0f}" rx="6" fill="{C["sky"]}"/>'
            f'<circle cx="{w * .18:.0f}" cy="{-w * .78:.0f}" r="{w * .14:.0f}" fill="{C["paper"]}" stroke="{C["ind2"]}" stroke-width="4"/>')


SCENES = [
    # ---------------------------------------------------------------- Arbeit & Gehalt
    ("/at/brutto-netto-rechner.html", "at-brutto-netto", u("at-brutto-netto", [
        p(spire(250), 140, G - 2, .9),
        shadow(330, G, 100), p(payslip(150, 200), 330, 290, 1, -5),
        p(arrow(100, C["coral2"], 0, 16), 450, 270),
        shadow(600, G, 90), p(two_envelopes(), 600, 320, .9), p(euro(26), 650, 380)], bg=4)),
    ("/at/ueberstunden-rechner.html", "at-ueberstunden", u("at-ueberstunden", [
        p(moon(40, C["lav"]), 660, 100), sparkle(590, 70, 10, C["gold3"]),
        shadow(260, G, 110), p(time_clock(170), 260, 310), plus_sign(390, 240, 22), plus_sign(450, 240, 22, C["vio2"]),
        shadow(580, G, 80), p(riesenrad(80), 580, 250, .9)], bg=7)),
    ("/at/abfertigung-rechner.html", "at-abfertigung", u("at-abfertigung", [
        shadow(260, G, 100), p(box_items(170), 260, G),
        p(doc(110, 140, 4, accent=C["ind2"], check=True), 440, 290, 1, -6), shadow(440, G, 60),
        shadow(610, G, 70), p(piggy(140, C["vio2"]), 610, 340), p(euro(22), 610, 250)], bg=2)),
    # ---------------------------------------------------------------- Steuern & Abgaben
    ("/at/umsatzsteuer-rechner.html", "at-umsatzsteuer", u("at-umsatzsteuer", [
        shadow(270, G, 130), p(cash_register(200), 270, G), p(tag(110, 72, C["vio2"]), 450, 190, 1, 14),
        plus_sign(430, 320, 18), minus_sign(480, 320, 18),
        shadow(620, G, 80), p(coffee(170), 620, G - 6)], bg=3)),
    ("/at/pendlerpauschale-rechner.html", "at-pendlerpauschale", u("at-pendlerpauschale", [
        p(ridge(760, op=.45, seed=6), 400, 384), p(road(760), 400, 400),
        p(tram(240), 300, 384), p(car(150, C["ind2"]), 590, 384),
        p(pin(80, C["coral2"]), 120, 340), p(pin(80, C["vio2"]), 700, 300)], bg=1, ground=False)),
    # ---------------------------------------------------------------- Familie & Leistungen
    ("/at/familienbonus-plus-rechner.html", "at-familienbonus", u("at-familienbonus", [
        shadow(270, G, 130), p(family(C["vio2"]), 270, G), p(heart(28, C["pink"]), 420, 170),
        plus_sign(430, 260, 20, C["coral2"]),
        shadow(590, G, 80), p(receipt(110, 160), 590, 310, 1, 6), p(euro(26), 670, 350)], bg=6)),
    ("/at/benefits/", "at-leistungen", u("at-leistungen", [
        p(palace(330, C["lav"]), 270, G), shadow(270, G, 170),
        shadow(560, G, 60), p(shield(140, C["ind2"]), 560, 345), p(edelweiss(30), 680, 250)], bg=5)),
    # ---------------------------------------------------------------- Wohnen & Eigentum
    ("/at/grunderwerbsteuer-rechner.html", "at-grunderwerbsteuer", u("at-grunderwerbsteuer", [
        p(peak_cross(420, op=.45), 560, G - 4),
        shadow(260, G, 110), p(house(190, C["paper"], C["ind2"]), 260, G), p(key_icon(), 380, 190, .8, 25),
        shadow(560, G, 70), p(doc(110, 150, 4, accent=C["ind"]), 540, 320, 1, 6), p(seal(28), 580, 360)], bg=0)),
    ("/at/mieten-oder-kaufen-rechner.html", "at-mieten-kaufen", u("at-mieten-kaufen", [
        shadow(240, G, 100), p(apartment(150, 220), 240, G),
        p(scales(190, -8, 120), 420, G - 6, .8),
        shadow(600, G, 100), p(house(180, C["paper"], C["vio2"]), 600, G), p(key_icon(), 700, 200, .7, -20)], bg=4)),
    # ---------------------------------------------------------------- Sparen & Pension
    ("/at/altersvorsorge-rechner.html", "at-pensionsluecke", u("at-pensionsluecke", [
        p(sun(40), 140, 100), p(peak_cross(380, op=.45), 300, G - 4),
        shadow(250, G, 100), p(beach_chair(), 240, G), p(hourglass(140, C["ind2"]), 380, 310),
        shadow(580, G, 100), p(piggy(170, C["vio2"]), 580, 330), p(chart_card(120, 90, "line", "up", C["ind"]), 680, 170, .8, 6)], bg=1)),
    ("/at/sparziel-rechner.html", "at-sparziel", u("at-sparziel", [
        p(peak_cross(330, C["ind2"], op=.9), 280, G),
        p(arrow(90, C["coral2"], -40, 14), 450, 210),
        shadow(580, G, 80), p(jar(150, C["ind2"], .55), 580, G), p(euro(22), 580, 210), p(euro(18), 630, 180)], bg=3)),
    ("/at/notgroschen-rechner.html", "at-notgroschen", u("at-notgroschen", [
        p(cloud(170, C["lav"]), 310, 120), p(droplet(10), 270, 190), p(droplet(11), 330, 210), p(droplet(9), 380, 185),
        shadow(310, G, 120), p(umbrella(110, C["vio2"]), 310, 300), p(piggy(130, C["ind2"]), 310, 350, .8),
        shadow(590, G, 70), p(lifebuoy(70), 590, 320)], bg=6)),
    # ---------------------------------------------------------------- Budget & Schulden
    ("/at/haushaltsbudget-rechner.html", "at-budget-50-30-20", u("at-budget-50-30-20", [
        p(pie(95, (.5, .3, .2), (C["ind"], C["vio2"], C["lav"])), 270, 250), shadow(270, G, 100),
        shadow(540, G, 90), p(jar(120, C["ind"], .7), 470, G, .75), p(jar(120, C["vio2"], .45), 570, G, .75), p(jar(120, C["lav"], .25), 670, G, .75), p(euro(20), 470, 250)], bg=0)),
    ("/at/schuldenabbau-rechner.html", "at-schuldenabbau", u("at-schuldenabbau", [
        shadow(280, G, 110), p(credit_card(180, 114, C["ind"]), 280, 300, 1, -12), p(chain(4, C["lav"]), 450, 230, 1, 10),
        p(scissors(1.1), 460, 330, 1, 20), shadow(630, G, 70),
        p(stairs(4, 150, 110, C["vio2"], down=True), 640, G)], bg=5)),
    ("/at/vermoegen-berechnen.html", "at-nettovermoegen", u("at-nettovermoegen", [
        shadow(250, G, 110), p(bank(190), 250, G),
        p(scales(200, -10, 140), 460, G - 4),
        shadow(640, G, 70), p(coin_stack(4), 630, 370), p(euro(26), 650, 270)], bg=2)),
    # ---------------------------------------------------------------- Auto & Verkehr
    ("/at/motorbezogene-versicherungssteuer-rechner.html", "at-versicherungssteuer", u("at-versicherungssteuer", [
        p(peak_cross(460, op=.4), 400, 384), p(road(760), 400, 400),
        p(car(230, C["vio2"]), 300, 384),
        p(shield(130, C["ind2"]), 560, 300), p(receipt(90, 130), 670, 320, .9, 8), p(bolt(70, C["gold"]), 470, 200)], bg=7, ground=False)),
    # ---------------------------------------------------------------- Alltagshelfer
    ("/at/waehrungsrechner.html", "at-euro-umrechnen", u("at-euro-umrechnen", [
        p(globe(80), 240, 250), shadow(240, G, 90),
        p(euro(46), 430, 260), p(arrow(80, C["coral2"], 0, 14), 520, 200), p(arrow(80, C["sky2"], 180, 14), 520, 320),
        shadow(640, G, 70), p(banknote(130, 70, C["vio2"]), 640, 300, 1, 8), p(banknote(130, 70, C["lav"]), 650, 350, 1, -4)], bg=3)),
    ("/at/rabatt-rechner.html", "at-rabatt", u("at-rabatt", [
        shadow(270, G, 120), p(shop(210), 270, G), p(tag(130, 84, C["coral"]), 460, 200, 1, -14),
        minus_sign(470, 300, 22, C["vio2"]),
        shadow(620, G, 70), p(torte(150), 620, 350)], bg=1)),
    ("/at/tage-rechner.html", "at-tage", u("at-tage", [
        shadow(240, G, 90), p(calendar(150, 150, mark=(1, 1), band=C["ind2"]), 240, 290, 1, -6),
        p(arrow(130, C["coral2"], 0, 16), 390, 260),
        shadow(550, G, 90), p(calendar(150, 150, mark=(4, 3), band=C["vio2"]), 550, 290, 1, 6), p(kugel(40), 690, 340)], bg=4)),
    ("/at/feiertage-2027.html", "at-feiertage-2027", u("at-feiertage-2027", [
        p(ridge(700, op=.5, seed=9), 430, G - 4),
        shadow(240, G, 90), p(calendar(150, 150, mark=(2, 1), marks2=((3, 1),), band=C["vio2"]), 240, 290, 1, -6),
        p(chairlift(520, -12), 530, 330, 1.25), p(skis(150), 650, 385, .9, -4),
        sparkle(660, 90, 12, C["gold"]), sparkle(380, 90, 9, C["gold3"])], bg=7)),
    # ---------------------------------------------------------------- Rendite & Anlagen
    ("/at/rendite-rechner-cagr.html", "at-rendite-cagr", u("at-rendite-cagr", [
        p(riesenrad(70), 130, 300, .8),
        p(chart_card(200, 140, "line", "up", C["ind2"]), 340, 280, 1, -4), shadow(340, G, 90),
        shadow(590, G, 80), p(coin_tree(200), 590, G), sparkle(680, 140, 12, C["gold"])], bg=0)),
    # ---------------------------------------------------------------- Prüfungen
    ("exam:at/zentralmatura-mathematik-ahs", "at-exam-mathematik", u("at-exam-mathematik", [
        shadow(270, G, 110), p(exam_sheet(170, 210), 270, 280, 1, -4), p(pencil(150), 290, 300, .8, 35),
        p(compass_tool(), 470, 280), p(triangle_ruler(150), 580, 340, 1, -8), shadow(560, G, 80),
        p(edelweiss(24), 690, 200)], bg=3)),
    ("exam:at/zentralmatura-deutsch", "at-exam-deutsch", u("at-exam-deutsch", [
        shadow(290, G, 120), p(lined_paper(200, 240), 290, 280, 1, -4), p(pen(180), 330, 280, .9, 40),
        shadow(560, G, 80), p(books(170), 560, G), p(ink_pot(), 680, 350)], bg=5)),
    ("exam:at/zentralmatura-englisch", "at-exam-englisch", u("at-exam-englisch", [
        p(globe(70), 230, 230), shadow(230, G, 80),
        shadow(430, G, 90), p(answer_card(150, 190), 430, 290, 1, 4),
        p(word_blocks(200, 140), 620, 300, .8), shadow(620, G, 70)], bg=2)),
    ("exam:at/medat", "at-exam-medat", u("at-exam-medat", [
        shadow(280, G, 110), p(answer_card(170, 210), 280, 280, 1, -4), p(pencil(160), 290, 290, .8, 35),
        p(stethoscope(), 500, 270), shadow(560, G, 80), p(books(160), 590, G), p(stopwatch(50), 690, 170, .8)], bg=6)),
]
