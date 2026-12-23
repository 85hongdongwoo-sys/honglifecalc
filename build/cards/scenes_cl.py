"""Chile (/cl/) card scenes — 2026-12-23. Same rules as scenes_intl.py: no text, no digits, no faces, blue-violet palette,
no brown/green, a different scene for every card.
Chilean props kept in this file only: snow-capped volcano cone, Andes ridge with snowfields, Valparaíso hillside houses with a
funicular (ascensor), diamond kite (volantín) with its tail, copihue bell flower (coral/pink, no leaves), araucaria silhouette
(lavender, no green), seismograph trace.
render: python3 /tmp/cl_work/render_cl.py [--write]   (re-reads card_images.json right before writing, adds only cl keys)"""
from lib import *
from scenes_intl import seal, cash_register, apartment
from scenes_br import key_icon
from scenes_fr import payslip
from scenes_be import door_exit, plus_sign, minus_sign
from scenes_dk import pennants

SHEET = "/home/claude/redesign_shots/cards_sheet_cl.png"
COLS = 5
p = place
G = 392


def u(key, parts, **kw):
    return lambda: scene(key, parts, **kw)


# ---------------------------------------------------------------- Chilean objects (no text)
def volcano(w=300, h=170, col=None, smoke=True):
    """volcano cone with a snow cap and a small plume; bottom at y=0"""
    col = col or C["lav"]
    cap = (f'<path d="M{-w*.12:.0f} {-h*.8:.0f}L{-w*.06:.0f} {-h:.0f}H{w*.06:.0f}L{w*.12:.0f} {-h*.8:.0f}'
           f'l{-w*.04:.0f} {h*.07:.0f}l{-w*.04:.0f} {-h*.05:.0f}l{-w*.04:.0f} {h*.08:.0f}l{-w*.04:.0f} {-h*.06:.0f}l{-w*.04:.0f} {h*.06:.0f}z" fill="{C["white"]}"/>')
    pl = (f'<path d="M0 {-h-6:.0f}q-18 -22 6 -38q22 -14 10 -40" fill="none" stroke="{C["lav2"]}" stroke-width="12" stroke-linecap="round" opacity=".8"/>') if smoke else ''
    return f'<path d="M{-w/2:.0f} 0L{-w*.06:.0f} {-h:.0f}H{w*.06:.0f}L{w/2:.0f} 0z" fill="{col}"/>' + cap + pl


def cordillera(w=700, h=150, col=None, op=.75, seed=3):
    """long Andes ridge with snowfields; bottom at y=0"""
    col = col or C["lav2"]
    rng = random.Random(seed)
    n = 9
    pts = [(-w / 2, 0)]
    for i in range(n):
        x = -w / 2 + (i + .5) * w / n
        pts.append((x, -h * rng.uniform(.55, 1.0)))
        pts.append((x + w / n / 2, -h * rng.uniform(.25, .5)))
    pts.append((w / 2, 0))
    poly = ' '.join(f'{x:.0f},{y:.0f}' for x, y in pts)
    snow = ''.join(f'<path d="M{x-20:.0f} {y+22:.0f}L{x:.0f} {y:.0f}L{x+20:.0f} {y+22:.0f}l-8 -5l-6 7l-6 -7z" fill="{C["white"]}" opacity=".95"/>'
                   for x, y in pts[1:-1:2] if y < -h * .7)
    return f'<polygon points="{poly}" fill="{col}" opacity="{op}"/>' + snow


def valpo(w=520, seed=4):
    """Valparaíso hillside: stacked little houses in pastel colours climbing a slope"""
    rng = random.Random(seed)
    cols = [C["sky"], C["pink"], C["lilac"], C["gold3"], C["lav"], C["coral"], C["sky2"], C["vio2"]]
    out = [f'<path d="M{-w/2:.0f} 0L{w*.35:.0f} {-w*.42:.0f}L{w/2:.0f} {-w*.42:.0f}V0z" fill="{C["lav2"]}" opacity=".7"/>']
    for row in range(3):
        for i in range(5 - row):
            x = -w / 2 + 30 + i * 70 + row * 62
            y = -18 - row * 62 - i * 22
            hw = rng.uniform(42, 56)
            hh = rng.uniform(34, 46)
            c = cols[(row * 5 + i + seed) % len(cols)]
            out.append(f'<rect x="{x:.0f}" y="{y-hh:.0f}" width="{hw:.0f}" height="{hh:.0f}" fill="{c}"/>'
                       f'<path d="M{x-4:.0f} {y-hh:.0f}L{x+hw/2:.0f} {y-hh-16:.0f}L{x+hw+4:.0f} {y-hh:.0f}z" fill="{C["ind2"]}" opacity=".8"/>'
                       f'<rect x="{x+hw*.35:.0f}" y="{y-hh*.7:.0f}" width="{hw*.3:.0f}" height="{hh*.32:.0f}" fill="{C["white"]}" opacity=".8"/>')
    return ''.join(out)


def volantin(s=90, col=None, col2=None, rot=-12):
    """diamond kite with cross sticks and a ribbon tail; centred on the kite"""
    col = col or C["vio2"]
    col2 = col2 or C["sky2"]
    tail = ''.join(f'<path d="M{8+i*14:.0f} {s*.95+i*16:.0f}l10 6l-10 6z" fill="{C["coral2"] if i % 2 else C["gold"]}"/>' for i in range(5))
    return (f'<g transform="rotate({rot})">'
            f'<path d="M0 {-s:.0f}L{s*.7:.0f} 0L0 {s:.0f}L{-s*.7:.0f} 0z" fill="{col}"/>'
            f'<path d="M0 {-s:.0f}L{s*.7:.0f} 0L0 0z" fill="{col2}"/><path d="M0 {s:.0f}L{-s*.7:.0f} 0L0 0z" fill="{C["paper"]}" opacity=".9"/>'
            f'<path d="M0 {-s:.0f}V{s:.0f}M{-s*.7:.0f} 0H{s*.7:.0f}" stroke="{C["ink2"]}" stroke-width="3"/>'
            f'<path d="M0 {s:.0f}q10 20 0 40q-10 20 8 40" fill="none" stroke="{C["ink2"]}" stroke-width="2"/>'
            f'{tail}</g>')


def kite_string(x0, y0, x1, y1):
    return f'<path d="M{x0} {y0}Q{(x0+x1)/2+40:.0f} {(y0+y1)/2+30:.0f} {x1} {y1}" fill="none" stroke="{C["ink2"]}" stroke-width="2" opacity=".7"/>'


def copihue(r=34, col=None, rot=0):
    """copihue: long bell-shaped flower with a flared, pointed mouth hanging from a thin curved vine (no leaves)"""
    col = col or C["coral2"]
    return (f'<g transform="rotate({rot})"><path d="M0 {-r*2.3:.0f}q{r*.7:.0f} {r*.5:.0f} 0 {r*1.25:.0f}" fill="none" stroke="{C["ind2"]}" stroke-width="4" stroke-linecap="round"/>'
            f'<path d="M{-r*.22:.0f} {-r*1.1:.0f}C{-r*.35:.0f} {-r*.2:.0f} {-r*.55:.0f} {r*.6:.0f} {-r*.95:.0f} {r*1.25:.0f}L{-r*.55:.0f} {r*1.05:.0f}L{-r*.18:.0f} {r*1.35:.0f}L{r*.18:.0f} {r*1.05:.0f}L{r*.55:.0f} {r*1.35:.0f}L{r*.95:.0f} {r*1.25:.0f}C{r*.55:.0f} {r*.6:.0f} {r*.35:.0f} {-r*.2:.0f} {r*.22:.0f} {-r*1.1:.0f}z" fill="{col}"/>'
            f'<path d="M{-r*.08:.0f} {-r:.0f}C{-r*.15:.0f} 0 {-r*.25:.0f} {r*.6:.0f} {-r*.4:.0f} {r*1.1:.0f}M{r*.08:.0f} {-r:.0f}C{r*.15:.0f} 0 {r*.25:.0f} {r*.6:.0f} {r*.4:.0f} {r*1.1:.0f}" fill="none" stroke="{C["white"]}" stroke-width="3" opacity=".45"/>'
            f'<path d="M{-r*.06:.0f} {r*1.1:.0f}v{r*.55:.0f}M{r*.08:.0f} {r*1.1:.0f}v{r*.48:.0f}" stroke="{C["gold3"]}" stroke-width="3" stroke-linecap="round"/></g>')


def araucaria(h=240, col=None):
    """araucaria silhouette: straight trunk with upturned candelabra branches (lavender, no green); bottom at y=0"""
    col = col or C["lav"]
    out = [f'<rect x="-6" y="{-h:.0f}" width="12" height="{h:.0f}" rx="5" fill="{C["ink2"]}" opacity=".75"/>']
    for k in range(4):
        y = -h + 22 + k * 30
        L = 46 + k * 16
        for sx in (-1, 1):
            out.append(f'<path d="M0 {y:.0f}Q{sx*L*.6:.0f} {y+12:.0f} {sx*L:.0f} {y-10:.0f}" fill="none" stroke="{col}" stroke-width="13" stroke-linecap="round"/>')
    out.append(f'<ellipse cx="0" cy="{-h+12:.0f}" rx="34" ry="16" fill="{col}"/>')
    return ''.join(out)


def seismograph(w=260, h=120, col=None, seed=7):
    """paper strip with a zig-zag seismic trace and a pen arm"""
    col = col or C["coral2"]
    rng = random.Random(seed)
    pts = []
    n = 34
    for i in range(n + 1):
        x = -w / 2 + 14 + i * (w - 28) / n
        amp = (h * .38) * (1 if 12 < i < 24 else .18) * rng.uniform(.4, 1)
        pts.append((x, (amp if i % 2 else -amp)))
    d = 'M' + ' L'.join(f'{x:.0f} {y:.0f}' for x, y in pts)
    return (f'<rect x="{-w/2:.0f}" y="{-h/2:.0f}" width="{w:.0f}" height="{h:.0f}" rx="10" fill="{C["paper"]}" stroke="{C["lav"]}" stroke-width="3"/>'
            + ''.join(f'<path d="M{-w/2+10:.0f} {y:.0f}H{w/2-10:.0f}" stroke="{C["lav2"]}" stroke-width="2"/>' for y in (-h * .3, 0, h * .3)) +
            f'<path d="{d}" fill="none" stroke="{col}" stroke-width="4" stroke-linejoin="round"/>'
            f'<path d="M{w/2-14:.0f} {pts[-1][1]:.0f}L{w/2+40:.0f} {-h*.9:.0f}" stroke="{C["ink2"]}" stroke-width="6" stroke-linecap="round"/>'
            f'<circle cx="{w/2+40:.0f}" cy="{-h*.9:.0f}" r="10" fill="{C["ind"]}"/>')


def chupalla(w=170, col=None):
    """straw hat with a wide flat brim and a band (Fiestas Patrias)"""
    col = col or C["gold3"]
    return (f'<ellipse cx="0" cy="0" rx="{w/2:.0f}" ry="{w*.12:.0f}" fill="{col}"/>'
            f'<path d="M{-w*.24:.0f} 0V{-w*.22:.0f}Q0 {-w*.3:.0f} {w*.24:.0f} {-w*.22:.0f}V0z" fill="{col}"/>'
            f'<rect x="{-w*.24:.0f}" y="{-w*.09:.0f}" width="{w*.48:.0f}" height="{w*.06:.0f}" fill="{C["ind"]}"/>'
            + ''.join(f'<path d="M{-w*.44+i*w*.11:.0f} {-2:.0f}q{w*.05:.0f} 6 {w*.1:.0f} 0" fill="none" stroke="{C["gold"]}" stroke-width="2"/>' for i in range(8)))


def table_doc(w=170, h=210, col=None):
    """document with a small amortisation-like grid (no digits)"""
    col = col or C["paper"]
    rows = ''.join(f'<rect x="{-w/2+16:.0f}" y="{-h/2+46+i*26:.0f}" width="{w-32:.0f}" height="16" rx="3" fill="{C["lav2"] if i % 2 else C["pale2"]}"/>' for i in range(5))
    cols = ''.join(f'<path d="M{-w/2+16+(w-32)*k/3:.0f} {-h/2+44:.0f}V{-h/2+46+5*26-8:.0f}" stroke="{C["lav"]}" stroke-width="2"/>' for k in (1, 2))
    return (f'<rect x="{-w/2:.0f}" y="{-h/2:.0f}" width="{w:.0f}" height="{h:.0f}" rx="12" fill="{col}" stroke="{C["lav"]}" stroke-width="3"/>'
            f'<rect x="{-w/2+16:.0f}" y="{-h/2+16:.0f}" width="{w*.5:.0f}" height="14" rx="5" fill="{C["ind2"]}"/>' + rows + cols)


CL = '/cl/'
PAES = '/cl/pruebas/paes/'
SCENES = [
    # ---------------------------------------------------------------- Trabajo y sueldo
    (CL + "sueldo-liquido.html", "cl-sueldo-liquido", u("cl-sueldo-liquido", [
        p(valpo(420, 4), 640, G - 4, .58),
        shadow(200, G, 110), p(payslip(150, 200), 200, 285, 1, -5), p(arrow(90, C["coral2"], 0, 16), 315, 270),
        shadow(430, G, 80), p(wallet(150, 104, C["ind"]), 430, 335, 1, 4), p(banknote(110, 58, C["vio2"]), 425, 255, .9, 10), p(coin(20), 500, 215)], bg=0)),
    (CL + "calculadora-sueldo-minimo.html", "cl-sueldo-minimo", u("cl-sueldo-minimo", [
        p(cordillera(760, 120, C["lav2"], .7, 3), 400, G - 6),
        shadow(250, G, 90), p(coin_stack(3), 230, 370), p(coin_stack(5), 305, 370),
        p(stairs(4, 190, 115, C["lav"], down=False), 470, G), p(seal(28), 470, 222),
        shadow(640, G, 50), p(clock(60, C["ind"]), 640, 240), p(banknote(100, 54, C["vio2"]), 640, 350, .9, -6)], bg=1)),
    (CL + "calculadora-horas-extra.html", "cl-horas-extra", u("cl-horas-extra", [
        p(moon(38, C["lav"]), 650, 105), sparkle(575, 85, 10, C["gold3"]), sparkle(700, 165, 8, C["white"]),
        shadow(280, G, 110), p(alarm_clock(80), 280, 290), plus_sign(410, 205, 22, C["coral2"]),
        shadow(540, G, 90), p(time_clock(170), 540, 320), p(coin(20), 655, 300), p(coin(16), 680, 270)], bg=7)),
    (CL + "calculadora-indemnizacion-anos-servicio.html", "cl-indemnizacion", u("cl-indemnizacion", [
        shadow(240, G, 90), p(door_exit(120, 200), 240, G),
        shadow(420, G, 90), p(briefcase(150, 106, C["ind2"]), 420, 345), p(coin_stack(4), 520, 380),
        p(calendar(140, 140, mark=(1, 1), marks2=((2, 1), (3, 1), (4, 1), (0, 2), (1, 2), (2, 2)), band=C["vio2"]), 620, 250, 1, 5), shadow(620, G, 60)], bg=2)),
    (CL + "calculadora-gratificacion-legal.html", "cl-gratificacion", u("cl-gratificacion", [
        shadow(280, G, 120), p(envelope(170, 112, C["vio2"]), 270, 330, 1, -6), p(coin_stack(3), 300, G), p(coin(22), 210, 250),
        p(gift(110, C["sky2"], C["coral2"]), 470, 340), shadow(470, G, 60),
        p(calendar(130, 130, mark=(3, 2), band=C["ind2"]), 630, 270, 1, 6), shadow(630, G, 60)], bg=3)),
    (CL + "calculadora-feriado-proporcional.html", "cl-feriado-proporcional", u("cl-feriado-proporcional", [
        p(sun(44), 660, 105), shadow(240, G, 110), p(parasol(140), 240, G), p(beach_chair(), 320, G),
        shadow(520, G, 80), p(calendar(140, 140, mark=(2, 2), marks2=((3, 2), (4, 2)), band=C["vio2"]), 520, 290, 1, -4),
        p(door_exit(90, 150), 670, G)], bg=5)),
    # ---------------------------------------------------------------- Impuestos
    (CL + "calculadora-iva.html", "cl-iva", u("cl-iva", [
        shadow(280, G, 130), p(cash_register(210), 280, G), p(tag(120, 78, C["vio2"]), 460, 195, 1, 14),
        p(receipt(100, 150), 610, 300, 1, -8), shadow(610, G, 50), plus_sign(450, 330, 18), minus_sign(510, 330, 18),
        p(copihue(20, C["coral2"], 8), 700, 160)], bg=4)),
    # ---------------------------------------------------------------- Beneficios
    (CL + "benefits/", "cl-beneficios", u("cl-beneficios", [
        p(copihue(40, C["coral2"], -6), 150, 170), p(copihue(32, C["pink"], 10), 225, 140),
        shadow(330, G, 140), p(family(C["vio2"]), 330, G), p(heart(30, C["coral"]), 500, 185),
        shadow(560, G, 70), p(doc(110, 140, 4, accent=C["ind"]), 560, 320, 1, 6), p(seal(24), 590, 362)], bg=6)),
    # ---------------------------------------------------------------- Vivienda
    (CL + "calculadora-alquilar-o-comprar.html", "cl-arrendar-o-comprar", u("cl-arrendar-o-comprar", [
        p(cordillera(760, 110, C["lav2"], .6, 8), 400, G - 6),
        shadow(240, G, 110), p(house(170, roof=C["vio"]), 240, G), p(key_icon(), 360, 205, .8, 25),
        p(scales(200, -8, 130), 470, G), shadow(640, G, 70), p(apartment(110, 190), 640, G)], bg=0)),
    # ---------------------------------------------------------------- Ahorro y jubilación
    (CL + "calculadora-interes-compuesto.html", "cl-interes-compuesto", u("cl-interes-compuesto", [
        p(coin_tree(240), 290, G), p(chart_card(180, 130, "line", "up", C["ind2"]), 540, 290, 1, 5), shadow(540, G, 70),
        p(coin(22), 655, 170), sparkle(190, 140, 14, C["gold"]), p(volcano(150, 90, C["lav2"], False), 690, G, .9)], bg=2)),
    (CL + "calculadora-meta-de-ahorro.html", "cl-meta-de-ahorro", u("cl-meta-de-ahorro", [
        p(volcano(360, 210, C["lav"]), 300, G), p(pin(80, C["coral2"]), 300, 150, .8),
        shadow(570, G, 80), p(jar(140, C["ind2"], .55), 570, G), p(coin(20), 570, 225), p(coin(16), 610, 195),
        p(arrow(80, C["coral2"], -40, 14), 460, 230)], bg=4)),
    (CL + "calculadora-fondo-de-emergencia.html", "cl-fondo-de-emergencia", u("cl-fondo-de-emergencia", [
        p(cloud(170, C["lav"]), 320, 125), p(droplet(10), 280, 195), p(droplet(11), 340, 215), p(droplet(9), 390, 190),
        shadow(320, G, 120), p(umbrella(110, C["vio2"]), 320, 300), p(jar(110, C["ind2"], .7), 320, G, .8),
        shadow(570, G, 70), p(lifebuoy(70), 570, 320)], bg=6)),
    (CL + "calculadora-ahorro-jubilacion.html", "cl-ahorro-jubilacion", u("cl-ahorro-jubilacion", [
        p(araucaria(250, C["lav"]), 150, G), p(sun(36), 690, 100),
        shadow(330, G, 100), p(hourglass(160, C["ind2"]), 330, 305),
        shadow(540, G, 100), p(piggy(170, C["vio2"]), 540, 335), p(coin(22), 545, 220), p(coin(18), 640, 200), sparkle(440, 150, 12, C["gold"])], bg=1)),
    # ---------------------------------------------------------------- Créditos y presupuesto
    (CL + "calculadora-inflacion.html", "cl-inflacion", u("cl-inflacion", [
        shadow(280, G, 130), p(cart(210), 280, G - 4), p(balloon(42, C["vio2"]), 450, 160), p(balloon(32, C["lav"]), 510, 205),
        p(receipt(90, 140), 640, 320, .9, 8), shadow(640, G, 60), p(arrow(80, C["coral2"], -60, 14), 600, 190)], bg=5)),
    (CL + "calculadora-pago-de-deudas.html", "cl-pago-de-deudas", u("cl-pago-de-deudas", [
        shadow(280, G, 110), p(credit_card(180, 114, C["ind"]), 280, 300, 1, -12), p(chain(4, C["lav"]), 450, 240, 1, 10),
        p(scissors(1.1), 460, 330, 1, 20), shadow(620, G, 70), p(calendar(130, 130, mark=(0, 0), marks2=((1, 0), (2, 0), (3, 0)), band=C["vio2"]), 620, 300, 1, 5)], bg=3)),
    (CL + "calculadora-presupuesto-50-30-20.html", "cl-presupuesto-50-30-20", u("cl-presupuesto-50-30-20", [
        p(pie(100, (.5, .3, .2), (C["ind"], C["vio2"], C["lav"])), 290, 255), shadow(290, G, 100),
        p(jar(90, C["ind"], .5), 470, G, .8), p(jar(90, C["vio2"], .3), 540, G, .8), p(jar(90, C["lav"], .2), 610, G, .8),
        p(phone(80, 150), 700, 280, .8, 10)], bg=0)),
    (CL + "calculadora-tabla-amortizacion.html", "cl-tabla-amortizacion", u("cl-tabla-amortizacion", [
        shadow(260, G, 100), p(table_doc(170, 220), 260, 280, 1, -4),
        shadow(460, G, 80), p(calculator(130, 175), 460, 300, 1, 6),
        shadow(630, G, 90), p(bank(170), 630, G), p(coin(18), 700, 210)], bg=7)),
    # ---------------------------------------------------------------- Auto y bencina
    (CL + "calculadora-gasto-gasolina.html", "cl-gasto-bencina", u("cl-gasto-bencina", [
        p(volcano(320, 170, C["lav2"]), 560, 330), p(cordillera(800, 90, C["lav"], .5, 11), 400, 350),
        p(road(760), 400, 400), p(fuel_pump(170), 200, 372), p(car(220, C["vio2"]), 450, 345)], bg=3, ground=False)),
    # ---------------------------------------------------------------- Día a día
    (CL + "dias-festivos-2027.html", "cl-feriados-2027", u("cl-feriados-2027", [
        p(pennants(520, 9), 400, 70),
        p(volantin(70, C["vio2"], C["sky2"], -14), 600, 170), kite_string(600, 240, 700, 380),
        p(volantin(48, C["coral2"], C["pink"], 10), 690, 120, .9),
        shadow(300, G, 110), p(calendar(170, 170, mark=(4, 2), marks2=((5, 2), (6, 2)), band=C["ind2"]), 300, 285, 1, -5),
        p(chupalla(150, C["gold3"]), 480, 385)], bg=1)),
    (CL + "mapa-sismos.html", "cl-sismos", u("cl-sismos", [
        p(cordillera(780, 130, C["lav2"], .7, 5), 400, G - 6),
        shadow(330, G, 120), p(seismograph(270, 120), 300, 250),
        p(map_card(160, 104), 590, 330, 1, 6), p(pin(90, C["coral2"]), 600, 280, .9), shadow(590, G, 70)], bg=5)),
    # ---------------------------------------------------------------- PAES
    ("exam:cl/paes", "cl-paes", u("cl-paes", [
        p(cordillera(760, 100, C["lav2"], .55, 2), 400, G - 6),
        shadow(300, G, 110), p(answer_card(170, 210), 300, 280, 1, -4), p(pencil(160), 310, 290, .8, 35),
        shadow(540, G, 90), p(books(170), 540, G), p(grad_cap(150), 545, 250, .9, -6), p(star(18, C["gold"]), 680, 150)], bg=2)),
    (PAES + "2026.html", "cl-paes-2026", u("cl-paes-2026", [
        p(copihue(26, C["coral2"], -8), 140, 140),
        shadow(300, G, 110), p(answer_card(160, 200, 5), 300, 285, 1, 4), shadow(500, G, 80), p(calculator(120, 160), 500, 305, 1, -6),
        p(stopwatch(60), 650, 260), shadow(650, G, 50)], bg=4)),
    (PAES + "2025.html", "cl-paes-2025", u("cl-paes-2025", [
        p(volcano(220, 120, C["lav2"], False), 650, G),
        shadow(280, G, 110), p(exam_sheet(160, 210), 280, 280, 1, -5), p(compass_tool(), 450, 290),
        p(triangle_ruler(150), 520, 330, .8, 8), shadow(480, G, 80)], bg=6)),
    (PAES + "2024.html", "cl-paes-2024", u("cl-paes-2024", [
        shadow(260, G, 110), p(lined_paper(200, 230), 260, 280, 1, -4), p(magnifier(48), 360, 230, 1, 20),
        shadow(520, G, 100), p(books(170), 520, G), p(araucaria(200, C["lav"]), 680, G, .8)], bg=0)),
    (PAES + "2023.html", "cl-paes-2023", u("cl-paes-2023", [
        p(volantin(46, C["sky2"], C["lav"], -10), 160, 130),
        shadow(330, G, 110), p(answer_card(160, 200, 8), 330, 285, 1, -6), p(pen(170), 360, 300, .8, -35),
        shadow(560, G, 80), p(grad_cap(170), 560, 330), p(hourglass(110, C["vio2"]), 680, 300, .8)], bg=3)),
]
