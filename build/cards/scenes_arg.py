"""Argentina (/arg/) card scenes — 2026-12-23. Same rules as scenes_intl.py: no text, no numbers, no faces,
blue-violet palette, no brown/green, a different scene for every card.
Argentine props (only in this file): mate gourd with bombilla, obelisk silhouette, cockade (escarapela),
May sun (sol de mayo, rays only), Andes peaks with snow, city bus (colectivo), bandoneon, grape bunch (vendimia),
alfajor stack.
render: python3 /tmp/arg_work/render_arg.py [--write]  (re-reads card_images.json right before writing)"""
from lib import *
from scenes_intl import basket, apartment, seal
from scenes_br import key_icon
from scenes_dk import pennants, rain_cloud
from scenes_be import door_exit
from scenes_fr import payslip
from scenes_no import snowflake

SHEET = "/home/claude/redesign_shots/cards_sheet_arg.png"
COLS = 6
p = place
G = 392


def u(key, parts, **kw):
    return lambda: scene(key, parts, **kw)


# ---------------------------------------------------------------- Argentine objects (no text)
def mate(h=120, col=None):
    """mate gourd with metal straw (bombilla); bottom at y=0"""
    col = col or C["vio2"]
    w = h * .72
    return (f'<path d="M{-w/2:.0f} {-h*.62:.0f}Q{-w*.62:.0f} {-h*.15:.0f} {-w*.3:.0f} 0H{w*.3:.0f}Q{w*.62:.0f} {-h*.15:.0f} {w/2:.0f} {-h*.62:.0f}z" fill="{col}"/>'
            f'<rect x="{-w*.55:.0f}" y="{-h*.7:.0f}" width="{w*1.1:.0f}" height="{h*.12:.0f}" rx="5" fill="{C["lav"]}"/>'
            f'<path d="M{-w*.32:.0f} {-h*.35:.0f}h{w*.64:.0f}" stroke="{C["paper"]}" stroke-width="4" opacity=".55"/>'
            f'<path d="M{w*.05:.0f} {-h*.66:.0f}L{w*.42:.0f} {-h*1.22:.0f}" stroke="{C["lav2"]}" stroke-width="7" stroke-linecap="round"/>'
            f'<path d="M{w*.38:.0f} {-h*1.22:.0f}h{w*.14:.0f}" stroke="{C["lav2"]}" stroke-width="9" stroke-linecap="round"/>'
            f'<ellipse cx="0" cy="{-h*.68:.0f}" rx="{w*.42:.0f}" ry="{h*.05:.0f}" fill="{C["ink2"]}" opacity=".5"/>')


def thermos(h=170):
    """tall thermos for hot water; bottom at y=0"""
    w = h * .34
    return (f'<rect x="{-w/2:.0f}" y="{-h:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{w*.3:.0f}" fill="{C["sky2"]}"/>'
            f'<rect x="{-w*.42:.0f}" y="{-h*1.1:.0f}" width="{w*.84:.0f}" height="{h*.16:.0f}" rx="8" fill="{C["ind"]}"/>'
            f'<path d="M{w/2:.0f} {-h*.8:.0f}q{w*.45:.0f} 10 0 {h*.45:.0f}" fill="none" stroke="{C["ind"]}" stroke-width="8"/>'
            f'<rect x="{-w*.3:.0f}" y="{-h*.7:.0f}" width="{w*.18:.0f}" height="{h*.5:.0f}" rx="6" fill="{C["paper"]}" opacity=".45"/>')


def obelisk(h=280, col=None):
    """obelisk silhouette; bottom at y=0"""
    col = col or C["paper"]
    w = h * .1
    return (f'<path d="M{-w:.0f} 0L{-w*.62:.0f} {-h*.88:.0f}L0 {-h:.0f}L{w*.62:.0f} {-h*.88:.0f}L{w:.0f} 0z" fill="{col}" stroke="{C["lav"]}" stroke-width="3"/>'
            f'<rect x="{-w*.18:.0f}" y="{-h*.82:.0f}" width="{w*.36:.0f}" height="{h*.06:.0f}" rx="3" fill="{C["ind2"]}" opacity=".7"/>'
            f'<rect x="{-w*1.6:.0f}" y="-10" width="{w*3.2:.0f}" height="12" rx="4" fill="{C["lav"]}"/>')


def escarapela(r=50):
    """cockade: light-blue and white rings with ribbon tails"""
    return (f'<path d="M{-r*.3:.0f} {r*.4:.0f}L{-r*.55:.0f} {r*1.5:.0f}L{-r*.3:.0f} {r*1.3:.0f}L{-r*.05:.0f} {r*1.5:.0f}L0 {r*.5:.0f}z" fill="{C["sky"]}"/>'
            f'<path d="M{r*.3:.0f} {r*.4:.0f}L{r*.55:.0f} {r*1.5:.0f}L{r*.3:.0f} {r*1.3:.0f}L{r*.05:.0f} {r*1.5:.0f}L0 {r*.5:.0f}z" fill="{C["sky2"]}"/>'
            f'<circle r="{r}" fill="{C["sky"]}"/>'
            + ''.join(f'<path d="M0 0L{r*math.cos(math.radians(a)):.1f} {r*math.sin(math.radians(a)):.1f}" stroke="{C["sky2"]}" stroke-width="2" opacity=".6"/>' for a in range(0, 360, 20)) +
            f'<circle r="{r*.62:.0f}" fill="{C["white"]}"/><circle r="{r*.34:.0f}" fill="{C["sky"]}"/>')


def sol_mayo(r=40):
    """May sun: disc with alternating straight and wavy rays (no face)"""
    rays = []
    for i in range(16):
        a = math.radians(i * 22.5)
        x1, y1 = r * 1.1 * math.cos(a), r * 1.1 * math.sin(a)
        x2, y2 = r * 1.75 * math.cos(a), r * 1.75 * math.sin(a)
        if i % 2:
            mx, my = r * 1.45 * math.cos(a + .12), r * 1.45 * math.sin(a + .12)
            rays.append(f'<path d="M{x1:.1f} {y1:.1f}Q{mx:.1f} {my:.1f} {x2:.1f} {y2:.1f}" fill="none" stroke="{C["gold"]}" stroke-width="5" stroke-linecap="round"/>')
        else:
            rays.append(f'<path d="M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}" stroke="{C["gold"]}" stroke-width="7" stroke-linecap="round"/>')
    return ''.join(rays) + f'<circle r="{r}" fill="{C["gold3"]}"/><circle r="{r*.8:.0f}" fill="none" stroke="{C["gold"]}" stroke-width="3"/>'


def andes(w=600, h=170):
    """mountain range with snow caps; bottom at y=0"""
    pk = [(-.5, 0), (-.36, -.75), (-.24, -.45), (-.08, -1), (.08, -.55), (.22, -.85), (.36, -.4), (.5, 0)]
    pts = ' '.join(f'{x*w:.0f},{y*h:.0f}' for x, y in pk)
    caps = ''.join(f'<path d="M{x*w-28:.0f} {y*h+30:.0f}L{x*w:.0f} {y*h:.0f}L{x*w+28:.0f} {y*h+30:.0f}l-12 -6l-8 8l-8 -8z" fill="{C["white"]}"/>' for x, y in pk[1:-1] if y < -.6)
    return f'<polygon points="{pts}" fill="{C["lav"]}" opacity=".9"/>' + caps


def colectivo(w=260, col=None):
    """city bus; bottom at y=0"""
    col = col or C["sky2"]
    h = w * .42
    win = ''.join(f'<rect x="{-w*.42+i*w*.17:.0f}" y="{-h*.88:.0f}" width="{w*.13:.0f}" height="{h*.32:.0f}" rx="4" fill="{C["paper"]}"/>' for i in range(5))
    return (f'<rect x="{-w/2:.0f}" y="{-h:.0f}" width="{w:.0f}" height="{h*.86:.0f}" rx="16" fill="{col}"/>'
            f'<rect x="{-w/2:.0f}" y="{-h*.42:.0f}" width="{w:.0f}" height="{h*.1:.0f}" fill="{C["white"]}" opacity=".85"/>' + win +
            f'<rect x="{w*.36:.0f}" y="{-h*.88:.0f}" width="{w*.1:.0f}" height="{h*.6:.0f}" rx="4" fill="{C["ink2"]}" opacity=".6"/>'
            f'<circle cx="{-w*.3:.0f}" cy="{-h*.12:.0f}" r="{h*.17:.0f}" fill="{C["ink"]}"/><circle cx="{w*.28:.0f}" cy="{-h*.12:.0f}" r="{h*.17:.0f}" fill="{C["ink"]}"/>'
            f'<circle cx="{-w*.3:.0f}" cy="{-h*.12:.0f}" r="{h*.07:.0f}" fill="{C["lav2"]}"/><circle cx="{w*.28:.0f}" cy="{-h*.12:.0f}" r="{h*.07:.0f}" fill="{C["lav2"]}"/>')


def bandoneon(w=180, col=None):
    """bandoneon: two end boxes with pleated bellows"""
    col = col or C["ind"]
    h = w * .55
    folds = ''.join(f'<path d="M{-w*.25+i*w*.0625:.0f} {-h/2+6:.0f}L{-w*.25+i*w*.0625+w*.031:.0f} 0L{-w*.25+i*w*.0625:.0f} {h/2-6:.0f}" fill="none" stroke="{C["ink"]}" stroke-width="3" opacity=".6"/>' for i in range(9))
    btn = ''.join(f'<circle cx="{sx*w*.39+dx:.0f}" cy="{dy:.0f}" r="4" fill="{C["paper"]}"/>' for sx in (-1, 1) for dx in (-9, 9) for dy in (-h*.25, 0, h*.25))
    return (f'<rect x="{-w*.26:.0f}" y="{-h/2+6:.0f}" width="{w*.52:.0f}" height="{h-12:.0f}" fill="{C["lav2"]}"/>' + folds +
            f'<rect x="{-w/2:.0f}" y="{-h/2:.0f}" width="{w*.24:.0f}" height="{h:.0f}" rx="10" fill="{col}"/>'
            f'<rect x="{w*.26:.0f}" y="{-h/2:.0f}" width="{w*.24:.0f}" height="{h:.0f}" rx="10" fill="{col}"/>' + btn)


def grapes(r=16, col=None):
    """grape bunch (violet) with a small stem; centred"""
    col = col or C["vio"]
    rows = [3, 4, 3, 2, 1]
    out = [f'<path d="M0 {-r*3:.0f}q{r*.4:.0f} {-r:.0f} {r*1.4:.0f} {-r*1.4:.0f}" fill="none" stroke="{C["ink2"]}" stroke-width="5" stroke-linecap="round"/>']
    for j, n in enumerate(rows):
        for i in range(n):
            x = (i - (n - 1) / 2) * r * 1.7
            y = -r * 2.2 + j * r * 1.5
            out.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="{col if (i + j) % 2 else C["vio2"]}"/>'
                       f'<circle cx="{x-r*.3:.0f}" cy="{y-r*.3:.0f}" r="{r*.25:.0f}" fill="{C["white"]}" opacity=".5"/>')
    return ''.join(out)


def alfajores(n=3, w=90):
    """stack of round filled cookies (light lilac with white filling); bottom at y=0"""
    out = []
    for i in range(n):
        y = -i * w * .3
        out.append(f'<ellipse cx="0" cy="{y-w*.08:.0f}" rx="{w/2:.0f}" ry="{w*.16:.0f}" fill="{C["lav"]}"/>'
                   f'<rect x="{-w/2:.0f}" y="{y-w*.2:.0f}" width="{w:.0f}" height="{w*.12:.0f}" fill="{C["lav"]}"/>'
                   f'<rect x="{-w*.46:.0f}" y="{y-w*.16:.0f}" width="{w*.92:.0f}" height="{w*.05:.0f}" fill="{C["white"]}"/>'
                   f'<ellipse cx="0" cy="{y-w*.2:.0f}" rx="{w/2:.0f}" ry="{w*.16:.0f}" fill="{C["lilac"]}"/>')
    return ''.join(out)


def leaf(r=18, col=None, rot=0):
    """autumn leaf (gold/coral), no green"""
    col = col or C["coral"]
    return f'<g transform="rotate({rot})"><path d="M0 {-r*1.4:.0f}Q{r:.0f} {-r*.4:.0f} 0 {r:.0f}Q{-r:.0f} {-r*.4:.0f} 0 {-r*1.4:.0f}z" fill="{col}"/><path d="M0 {-r*1.1:.0f}V{r*1.3:.0f}" stroke="{C["paper"]}" stroke-width="2" opacity=".7"/></g>'


A = '/arg/'
SCENES = [
    # ---------------------------------------------------------------- Trabajo y sueldo
    (A + "sueldo-neto.html", "arg-sueldo-neto", u("arg-sueldo-neto", [
        shadow(270, G, 120), p(payslip(150, 200, C["paper"]), 260, 290, 1, -5), p(coin_stack(4), 450, G), p(coin(26), 460, 260),
        p(mate(100), 610, G), shadow(610, G, 45)], bg=0)),
    (A + "calculadora-aguinaldo.html", "arg-aguinaldo", u("arg-aguinaldo", [
        shadow(300, G, 140), p(envelope(170, 112, C["vio2"]), 270, 330, 1, -6), p(coin_stack(3), 290, G), p(calendar(130, 130, mark=(1, 3), band=C["sky2"]), 500, 290, 1, 5),
        shadow(500, G, 55), p(sol_mayo(26), 650, 150)], bg=4)),
    (A + "calculadora-vacaciones.html", "arg-vacaciones", u("arg-vacaciones", [
        p(parasol(120), 250, G), shadow(330, G, 120), p(beach_chair(), 340, G), p(suitcase(100, 130, C["vio"]), 540, G - 65),
        shadow(540, G, 55), p(sun(42), 660, 130)], bg=3)),
    (A + "calculadora-indemnizacion-despido.html", "arg-indemnizacion", u("arg-indemnizacion", [
        shadow(250, G, 90), p(door_exit(120, 190), 240, G), p(briefcase(150, 104, C["ind2"]), 410, G - 52), shadow(410, G, 75),
        p(doc(120, 160, 4, C["paper2"], C["vio"]), 590, 290, 1, 6), p(seal(26), 620, 340)], bg=1)),
    (A + "calculadora-salario-minimo.html", "arg-salario-minimo", u("arg-salario-minimo", [
        shadow(320, G, 150), p(stairs(5, 200, 140, C["sky2"], False), 290, G), p(coin(24), 330, 230), p(time_clock(150), 540, 320),
        shadow(540, G, 60), p(escarapela(26), 660, 170)], bg=5)),
    (A + "dias-festivos-2027.html", "arg-feriados", u("arg-feriados", [
        p(pennants(440, 8, [C["sky"], C["white"], C["sky2"], C["white"]]), 400, 60), shadow(320, G, 150),
        p(calendar(160, 160, mark=(2, 2), band=C["sky2"], marks2=((0, 4), (3, 1))), 300, 290, 1, -4), p(escarapela(40), 520, 250),
        p(sol_mayo(28), 650, 300)], bg=2)),
    # ---------------------------------------------------------------- Impuestos
    (A + "calculadora-iva.html", "arg-iva", u("arg-iva", [
        shadow(300, G, 150), p(cart(200), 290, G), p(tag(120, 76, C["vio"]), 520, 210, 1, -14), p(receipt(90, 140), 650, 300, 1, 8),
        p(alfajores(3, 64), 450, G), shadow(450, G, 40)], bg=7)),
    # ---------------------------------------------------------------- ANSES y ayudas
    (A + "benefits/", "arg-ayudas", u("arg-ayudas", [
        shadow(300, G, 150), p(umbrella(125, C["sky2"]), 300, 335), p(family(), 300, G), p(heart(28, C["pink"]), 470, 200),
        p(shield(130, C["vio2"]), 600, 330), shadow(600, G, 50)], bg=6)),
    # ---------------------------------------------------------------- Alquiler y vivienda
    (A + "calculadora-alquileres.html", "arg-alquileres", u("arg-alquileres", [
        shadow(260, G, 110), p(apartment(150, 240), 250, G), p(key_icon(), 430, 250, 1, -20),
        p(chart_card(170, 120, "line"), 600, 290, 1, 5), p(arrow(90, C["coral2"], -45, 14), 610, 180)], bg=0)),
    (A + "icl-hoy.html", "arg-icl", u("arg-icl", [
        shadow(270, G, 120), p(house(160, C["lav2"], C["ind"]), 260, G), p(magnifier(46), 290, 230),
        p(chart_card(190, 140, "bars"), 520, 290, 1, -4), p(calendar(100, 100, mark=(3, 3), band=C["vio2"]), 670, 330, 1, 6)], bg=5)),
    (A + "uva-hoy.html", "arg-uva", u("arg-uva", [
        shadow(250, G, 110), p(house(150, C["sky"], C["ind2"]), 240, G), p(coin_stack(5), 420, G), p(coin(28), 430, 230),
        p(obelisk(220), 590, G), p(arrow(80, C["vio"], -40, 12), 680, 220)], bg=1)),
    (A + "calculadora-alquilar-o-comprar.html", "arg-alquilar-o-comprar", u("arg-alquilar-o-comprar", [
        shadow(400, G, 200), p(scales(260, -8, 170), 400, G), p(house(90, C["lav2"], C["ind"]), 300, 268, .9), p(apartment(80, 130), 500, 262, .8),
        p(key_icon(), 160, 220, .8, 20)], bg=3)),
    # ---------------------------------------------------------------- Ahorro y jubilación
    (A + "calculadora-interes-compuesto.html", "arg-interes-compuesto", u("arg-interes-compuesto", [
        shadow(380, G, 200), p(coin_tree(240), 300, G), p(chart_card(180, 130, "line"), 520, 270, 1, 4), p(hourglass(100, C["ind2"]), 670, 340)], bg=6)),
    (A + "calculadora-meta-de-ahorro.html", "arg-meta-ahorro", u("arg-meta-ahorro", [
        shadow(300, G, 120), p(target(80), 270, 280), p(dart(130), 320, 240, 1, -30), p(jar(150, C["lav"], .6), 520, G), shadow(520, G, 60),
        p(coin(22), 640, 250)], bg=2)),
    (A + "calculadora-fondo-de-emergencia.html", "arg-fondo-emergencia", u("arg-fondo-emergencia", [
        shadow(300, G, 120), p(lifebuoy(66), 280, 300), p(rain_cloud(130), 300, 130), p(jar(130, C["gold3"], .5), 480, G), shadow(480, G, 55),
        p(umbrella(80, C["vio2"]), 630, 310)], bg=4)),
    (A + "calculadora-ahorro-jubilacion.html", "arg-jubilacion", u("arg-jubilacion", [
        p(andes(720, 140), 400, 300, 1), shadow(320, G, 110), p(beach_chair(), 320, G), p(mate(90, C["ind2"]), 470, G), shadow(470, G, 40),
        p(thermos(140), 560, G), p(hourglass(90, C["vio2"]), 680, 340)], bg=7)),
    # ---------------------------------------------------------------- Inflación, deudas y presupuesto
    (A + "calculadora-inflacion.html", "arg-inflacion", u("arg-inflacion", [
        shadow(300, G, 140), p(basket(200), 280, G), p(balloon(46, C["coral"]), 440, 160), p(arrow(110, C["vio"], -50, 16), 540, 270),
        p(tag(84, 54, C["lav"]), 650, 330, 1, -10)], bg=0)),
    (A + "calculadora-pago-de-deudas.html", "arg-deudas", u("arg-deudas", [
        shadow(300, G, 130), p(credit_card(160, 102, C["coral2"]), 260, 280, 1, -12), p(chain(4, C["ink2"]), 450, 300, 1, 10),
        p(scissors(), 470, 220, .9, -20), p(calendar(110, 110, mark=(0, 2), band=C["vio"]), 630, 300, 1, 6)], bg=5)),
    (A + "calculadora-presupuesto-50-30-20.html", "arg-50-30-20", u("arg-50-30-20", [
        shadow(380, G, 200), p(envelope(150, 100, C["vio"]), 220, 330, 1, -6), p(envelope(120, 80, C["sky2"]), 390, 340, 1, 4),
        p(envelope(96, 64, C["pink"]), 530, 350, 1, -3), p(pie(66, (.5, .3, .2), [C["vio"], C["sky2"], C["pink"]]), 640, 210)], bg=1)),
    (A + "calculadora-tabla-amortizacion.html", "arg-amortizacion", u("arg-amortizacion", [
        shadow(300, G, 130), p(bank(190), 250, G), p(stairs(5, 170, 120, C["ind2"], True), 470, G), p(calculator(100, 136), 640, 330, 1, 8),
        shadow(640, G, 45)], bg=3)),
    # ---------------------------------------------------------------- Auto
    (A + "calculadora-gasto-gasolina.html", "arg-combustible", u("arg-combustible", [
        p(andes(760, 150), 400, 330), p(road(700), 400, 350), shadow(400, 352, 120), p(car(220, C["ind2"]), 400, 334),
        p(fuel_pump(160), 640, 350)], bg=2, ground=False)),
    # ---------------------------------------------------------------- Inflación por mes (INDEC)
    (A + "inflacion-2026.html", "arg-inflacion-2026", u("arg-inflacion-2026", [
        shadow(320, G, 150), p(chart_card(210, 150, "bars"), 280, 285, 1, -3), p(cart(170), 510, G), p(calendar(110, 110, mark=(3, 4), band=C["sky2"]), 660, 300, 1, 6),
        shadow(660, G, 45)], bg=6)),
    (A + "inflacion-noviembre-2025.html", "arg-inflacion-nov-2025", u("arg-inflacion-nov-2025", [
        shadow(320, G, 150), p(bandoneon(180), 280, 300), p(receipt(90, 140), 470, 300, 1, -8), p(tag(90, 58, C["vio2"]), 600, 230, 1, 12),
        p(coin_stack(3), 640, G)], bg=4)),
    (A + "inflacion-enero-2026.html", "arg-inflacion-ene", u("arg-inflacion-ene", [
        p(parasol(110), 220, G), shadow(220, G, 90), p(basket(170), 400, G), shadow(400, G, 80), p(receipt(80, 120), 560, 300, 1, 8),
        p(sun(36), 660, 130)], bg=3)),
    (A + "inflacion-febrero-2026.html", "arg-inflacion-feb", u("arg-inflacion-feb", [
        p(pennants(460, 9, [C["pink"], C["sky"], C["gold3"], C["vio2"]]), 400, 60), p(balloon(40, C["pink"]), 180, 220), p(balloon(32, C["sky2"]), 250, 180),
        shadow(430, G, 110), p(cart(170), 430, G), p(tag(84, 54, C["coral"]), 620, 300, 1, -10)], bg=6)),
    (A + "inflacion-marzo-2026.html", "arg-inflacion-mar", u("arg-inflacion-mar", [
        shadow(280, G, 130), p(books(170), 270, G), p(grapes(18), 470, 240), p(grapes(14, C["ind2"]), 560, 290),
        p(receipt(80, 120), 660, 310, 1, 8)], bg=2)),
    (A + "inflacion-abril-2026.html", "arg-inflacion-abr", u("arg-inflacion-abr", [
        shadow(300, G, 130), p(umbrella(110, C["vio"]), 300, 330), p(leaf(18, C["coral"], 20), 200, 160), p(leaf(16, C["gold"], -30), 420, 140),
        p(leaf(14, C["coral2"], 50), 520, 200), p(basket(150), 580, G), shadow(580, G, 70)], bg=5)),
    (A + "inflacion-mayo-2026.html", "arg-inflacion-may", u("arg-inflacion-may", [
        p(sol_mayo(46), 230, 190), shadow(450, G, 110), p(escarapela(44), 450, 230), p(tag(110, 70, C["sky2"]), 620, 300, 1, -12),
        p(coin_stack(3), 300, G)], bg=0)),
    (A + "inflacion-junio-2026.html", "arg-inflacion-jun", u("arg-inflacion-jun", [
        shadow(300, G, 130), p(envelope(160, 106, C["ind2"]), 290, 330, 1, 5), p(snowflake(24, C["white"]), 200, 150), p(snowflake(18, C["lav2"]), 330, 120),
        p(thermos(150), 500, G), p(mate(100), 620, G), shadow(620, G, 45)], bg=1)),
    (A + "inflacion-julio-2026.html", "arg-inflacion-jul", u("arg-inflacion-jul", [
        p(andes(760, 200), 400, 320), shadow(280, G, 100), p(colectivo(230), 300, G), p(snowflake(22, C["white"]), 560, 120),
        p(receipt(80, 120), 620, 320, 1, 8)], bg=7)),
    (A + "inflacion-agosto-2026.html", "arg-inflacion-ago", u("arg-inflacion-ago", [
        shadow(300, G, 140), p(gift(130, C["vio2"], C["coral"]), 290, G - 10), p(balloon(40, C["sky2"]), 170, 210), p(balloon(32, C["pink"]), 440, 170),
        p(cart(150), 580, G), shadow(580, G, 70)], bg=4)),
    (A + "inflacion-septiembre-2026.html", "arg-inflacion-sep", u("arg-inflacion-sep", [
        shadow(320, G, 150), p(flower(40, C["pink"], C["gold3"]), 220, 260), p(flower(32, C["lilac"], C["vio2"]), 300, 320), p(flower(28, C["sky"], C["gold3"]), 190, 340),
        p(books(150), 470, G), p(tag(84, 54, C["vio"]), 640, 300, 1, 10)], bg=6)),
    (A + "inflacion-octubre-2026.html", "arg-inflacion-oct", u("arg-inflacion-oct", [
        shadow(300, G, 140), p(heart(40, C["coral"]), 250, 230), p(flower(36, C["pink"], C["gold3"]), 360, 300), p(gift(110, C["sky2"], C["vio"]), 500, G - 10),
        p(receipt(80, 120), 650, 310, 1, 8)], bg=2)),
    (A + "inflacion-noviembre-2026.html", "arg-inflacion-nov", u("arg-inflacion-nov", [
        p(obelisk(260), 220, G), shadow(220, G, 50), p(chart_card(170, 120, "line"), 420, 280, 1, -4), p(alfajores(3, 70), 600, G),
        shadow(600, G, 45)], bg=5)),
    # ---------------------------------------------------------------- Exámenes y residencias
    ("exam:arg/examen-unico-residencias", "arg-examen-unico", u("arg-examen-unico", [
        shadow(320, G, 150), p(exam_sheet(140, 180), 260, 290, 1, -6), p(stethoscope(), 450, 280), p(answer_card(130, 170, 4), 620, 300, 1, 6),
        p(sparkle(470, 150, 14, C["gold3"]), 0, 0)], bg=0)),
]
