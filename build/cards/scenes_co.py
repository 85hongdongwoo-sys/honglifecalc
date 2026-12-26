"""Colombia (/co/) card scenes — 2026-12-24. Same rules as scenes_intl.py: no text, no digits, no faces, blue-violet palette,
no brown/green, a different scene for every card.
Colombian props kept in this file only: sombrero vueltiao (striped brim), cup of tinto with steam and coffee beans (no plant),
wax palm (palma de cera, lavender crown — no green), chiva bus with painted stripes and roof rack, Cattleya orchid (lilac/pink),
Cartagena colonial facades with balconies, mochila wayuu (striped bag), Andes ridge (from scenes_cl).
render: python3 /tmp/co_work/render_co.py [--write]   (re-reads card_images.json right before writing, adds only co keys)"""
from lib import *
from scenes_intl import seal, cash_register, apartment
from scenes_br import key_icon
from scenes_fr import payslip
from scenes_be import door_exit, plus_sign, minus_sign
from scenes_dk import pennants
from scenes_cl import cordillera, seismograph, table_doc

SHEET = "/home/claude/redesign_shots/cards_sheet_co.png"
COLS = 5
p = place
G = 392


def u(key, parts, **kw):
    return lambda: scene(key, parts, **kw)


# ---------------------------------------------------------------- Colombian objects (no text)
def vueltiao(w=190, col=None, band=None):
    """sombrero vueltiao seen from the side: wide flat brim and a tall rounded crown, both with dark woven stripes; bottom of brim at y=0"""
    col = col or C["paper"]
    band = band or C["ink"]
    ry = w * .1
    brim = (f'<ellipse cx="0" cy="0" rx="{w/2:.0f}" ry="{ry:.0f}" fill="{col}" stroke="{C["lav"]}" stroke-width="2"/>'
            + ''.join(f'<ellipse cx="0" cy="0" rx="{w/2*k:.0f}" ry="{ry*k:.0f}" fill="none" stroke="{band}" stroke-width="3" opacity=".85"/>' for k in (.9, .76)))
    ch = w * .36
    cw = w * .22
    crown = (f'<path d="M{-cw:.0f} 0V{-ch*.55:.0f}Q{-cw:.0f} {-ch:.0f} 0 {-ch:.0f}Q{cw:.0f} {-ch:.0f} {cw:.0f} {-ch*.55:.0f}V0z" fill="{col}" stroke="{C["lav"]}" stroke-width="2"/>'
             + ''.join(f'<path d="M{-cw:.0f} {-ch*k:.0f}Q0 {-ch*k - ry*.5:.0f} {cw:.0f} {-ch*k:.0f}" fill="none" stroke="{band}" stroke-width="{6 if k < .2 else 3}" opacity=".85"/>'
                       for k in (.12, .35, .55, .72)))
    return brim + crown


def tinto(s=1.0, col=None):
    """small cup of coffee (tinto) on a saucer with two curls of steam; bottom at y=0"""
    col = col or C["vio2"]
    return (f'<g transform="scale({s})">'
            f'<ellipse cx="0" cy="-6" rx="70" ry="12" fill="{C["lav2"]}"/>'
            f'<path d="M-46 -78H46L36 -14Q0 -2 -36 -14z" fill="{col}"/>'
            f'<ellipse cx="0" cy="-78" rx="46" ry="10" fill="{C["ink"]}" opacity=".85"/>'
            f'<path d="M44 -66q30 4 22 26q-6 14 -26 12" fill="none" stroke="{col}" stroke-width="9" stroke-linecap="round"/>'
            f'<path d="M-14 -100q-14 -18 2 -34q14 -14 0 -30M14 -98q-12 -16 2 -30" fill="none" stroke="{C["lav"]}" stroke-width="7" stroke-linecap="round" opacity=".8"/></g>')


def bean(r=16, rot=0, col=None):
    """coffee bean (oval with a centre slit)"""
    col = col or C["ind2"]
    return (f'<g transform="rotate({rot})"><ellipse cx="0" cy="0" rx="{r:.0f}" ry="{r*.7:.0f}" fill="{col}"/>'
            f'<path d="M{-r*.75:.0f} 0Q0 {-r*.35:.0f} {r*.75:.0f} 0" fill="none" stroke="{C["pale"]}" stroke-width="3" opacity=".8"/></g>')


def wax_palm(h=300, col=None):
    """palma de cera: very tall thin trunk with rings and a small round crown of fronds drooping outwards (lavender, no green); bottom at y=0"""
    col = col or C["lav"]
    rings = ''.join(f'<path d="M-6 {-h*k:.0f}h12" stroke="{C["white"]}" stroke-width="2" opacity=".6"/>' for k in (.15, .3, .45, .6, .75))
    fronds = ''.join(f'<path d="M0 {-h:.0f}Q{dx*.55:.0f} {-h-up:.0f} {dx:.0f} {-h+dn:.0f}" fill="none" stroke="{col}" stroke-width="8" stroke-linecap="round"/>'
                     for dx, up, dn in ((-62, 26, 34), (-44, 34, 10), (-18, 30, -6), (18, 30, -6), (44, 34, 10), (62, 26, 34)))
    return (f'<path d="M-7 0L-4 {-h:.0f}H4L7 0z" fill="{C["ink2"]}" opacity=".7"/>' + rings + fronds +
            f'<circle cx="0" cy="{-h:.0f}" r="8" fill="{C["vio2"]}"/>')


def chiva(w=300, seed=2):
    """chiva bus: boxy rural bus painted with bright stripes, open windows, roof rack with bundles; bottom at y=0 (wheels)"""
    h = w * .42
    cols = [C["coral2"], C["gold"], C["sky2"], C["pink"], C["vio2"]]
    stripes = ''.join(f'<rect x="{-w/2:.0f}" y="{-h*.42 + i*h*.075:.0f}" width="{w:.0f}" height="{h*.06:.0f}" fill="{c}"/>' for i, c in enumerate(cols))
    wins = ''.join(f'<rect x="{-w/2 + 14 + i*(w-28)/6:.0f}" y="{-h*.92:.0f}" width="{(w-28)/6 - 8:.0f}" height="{h*.34:.0f}" rx="4" fill="{C["pale"]}"/>' for i in range(6))
    rack = (f'<path d="M{-w*.42:.0f} {-h-12:.0f}H{w*.42:.0f}" stroke="{C["ink2"]}" stroke-width="5"/>'
            + ''.join(f'<path d="M{x:.0f} {-h:.0f}v-12" stroke="{C["ink2"]}" stroke-width="4"/>' for x in (-w * .4, -w * .1, w * .2, w * .4))
            + f'<rect x="{-w*.35:.0f}" y="{-h-40:.0f}" width="{w*.2:.0f}" height="28" rx="8" fill="{C["lav"]}"/>'
            f'<rect x="{-w*.1:.0f}" y="{-h-34:.0f}" width="{w*.16:.0f}" height="22" rx="6" fill="{C["gold3"]}"/>'
            f'<rect x="{w*.12:.0f}" y="{-h-44:.0f}" width="{w*.22:.0f}" height="32" rx="9" fill="{C["sky"]}"/>')
    wheels = ''.join(f'<circle cx="{x:.0f}" cy="-4" r="{w*.075:.0f}" fill="{C["ink"]}"/><circle cx="{x:.0f}" cy="-4" r="{w*.03:.0f}" fill="{C["lav2"]}"/>' for x in (-w * .3, w * .3))
    return (rack + f'<rect x="{-w/2:.0f}" y="{-h:.0f}" width="{w:.0f}" height="{h:.0f}" rx="14" fill="{C["paper"]}"/>' + wins + stripes
            + f'<rect x="{-w/2:.0f}" y="{-h*.08:.0f}" width="{w:.0f}" height="{h*.1:.0f}" fill="{C["ind"]}"/>'
            f'<circle cx="{w/2-8:.0f}" cy="{-h*.2:.0f}" r="7" fill="{C["gold3"]}"/>' + wheels)


def orchid(r=40, col=None, lip=None):
    """Cattleya orchid seen slightly from the side: five lilac petals and a large ruffled trumpet lip (no leaves, no dots); centred"""
    col = col or C["lilac"]
    lip = lip or C["vio2"]
    pet = ''.join(f'<ellipse cx="0" cy="{-r*.6:.0f}" rx="{r*.24:.0f}" ry="{r*.6:.0f}" fill="{col}" transform="rotate({a})"/>' for a in (-145, -70, 0, 70, 145))
    return (pet + f'<path d="M{-r*.5:.0f} {-r*.05:.0f}C{-r*.6:.0f} {r*.5:.0f} {-r*.35:.0f} {r*.95:.0f} {-r*.1:.0f} {r*.9:.0f}Q0 {r*1.02:.0f} {r*.1:.0f} {r*.9:.0f}'
            f'C{r*.35:.0f} {r*.95:.0f} {r*.6:.0f} {r*.5:.0f} {r*.5:.0f} {-r*.05:.0f}Q0 {-r*.25:.0f} {-r*.5:.0f} {-r*.05:.0f}z" fill="{lip}"/>'
            f'<path d="M0 {-r*.05:.0f}V{r*.55:.0f}" stroke="{C["gold3"]}" stroke-width="{max(3, r*.1):.0f}" stroke-linecap="round"/>')


def balconies(w=420, seed=5):
    """Cartagena colonial street: row of two-storey facades in pastel colours with overhanging balconies; bottom at y=0"""
    rng = random.Random(seed)
    cols = [C["gold3"], C["pink"], C["sky"], C["lilac"], C["coral"]]
    n = 4
    bw = w / n
    out = []
    for i in range(n):
        x = -w / 2 + i * bw
        hh = rng.uniform(150, 185)
        c = cols[(i + seed) % len(cols)]
        out.append(f'<rect x="{x:.0f}" y="{-hh:.0f}" width="{bw:.0f}" height="{hh:.0f}" fill="{c}"/>'
                   f'<rect x="{x:.0f}" y="{-hh-8:.0f}" width="{bw:.0f}" height="10" fill="{C["white"]}" opacity=".85"/>'
                   f'<rect x="{x+bw*.3:.0f}" y="{-hh*.42:.0f}" width="{bw*.4:.0f}" height="{hh*.42:.0f}" rx="{bw*.2:.0f}" fill="{C["ind2"]}" opacity=".85"/>'
                   f'<rect x="{x+bw*.12:.0f}" y="{-hh*.86:.0f}" width="{bw*.76:.0f}" height="{hh*.26:.0f}" fill="{C["pale"]}" opacity=".9"/>'
                   f'<rect x="{x+bw*.06:.0f}" y="{-hh*.62:.0f}" width="{bw*.88:.0f}" height="12" fill="{C["ind"]}"/>'
                   + ''.join(f'<path d="M{x+bw*.1+k*bw*.8/6:.0f} {-hh*.62:.0f}v{-hh*.16:.0f}" stroke="{C["ind"]}" stroke-width="3"/>' for k in range(7))
                   + f'<path d="M{x+bw*.06:.0f} {-hh*.78:.0f}H{x+bw*.94:.0f}" stroke="{C["ind"]}" stroke-width="4"/>'
                   f'<path d="M{x+bw*.08:.0f} {-hh*.86:.0f}H{x+bw*.92:.0f}V{-hh*.92:.0f}H{x+bw*.08:.0f}z" fill="{C["ind2"]}" opacity=".7"/>')
        if i % 2 == 0:
            out.append(f'<circle cx="{x+bw*.2:.0f}" cy="{-hh*.66:.0f}" r="8" fill="{C["pink"]}"/><circle cx="{x+bw*.32:.0f}" cy="{-hh*.67:.0f}" r="7" fill="{C["coral2"]}"/>')
    return ''.join(out)


def mochila(w=130, seed=1):
    """mochila wayuu: round-bottom woven bag with zig-zag bands and a long strap; centred on the bag"""
    h = w * 1.05
    cols = [C["coral2"], C["vio2"], C["gold"], C["sky2"], C["pink"]]
    bands = ''.join(
        f'<path d="M{-w/2:.0f} {-h/2 + 18 + i*h/6:.0f}' + ''.join(f'l{w/8:.0f} {(-10 if k % 2 else 10)}' for k in range(8)) + f'" fill="none" stroke="{cols[(i+seed) % 5]}" stroke-width="8"/>'
        for i in range(5))
    return (f'<path d="M{-w*.4:.0f} {-h/2:.0f}Q{-w*.2:.0f} {-h*1.35:.0f} 0 {-h*1.35:.0f}Q{w*.2:.0f} {-h*1.35:.0f} {w*.4:.0f} {-h/2:.0f}" fill="none" stroke="{C["ind"]}" stroke-width="9"/>'
            f'<defs><clipPath id="mw{seed}"><path d="M{-w/2:.0f} {-h/2:.0f}H{w/2:.0f}V{h*.2:.0f}Q{w/2:.0f} {h/2:.0f} 0 {h/2:.0f}Q{-w/2:.0f} {h/2:.0f} {-w/2:.0f} {h*.2:.0f}z"/></clipPath></defs>'
            f'<path d="M{-w/2:.0f} {-h/2:.0f}H{w/2:.0f}V{h*.2:.0f}Q{w/2:.0f} {h/2:.0f} 0 {h/2:.0f}Q{-w/2:.0f} {h/2:.0f} {-w/2:.0f} {h*.2:.0f}z" fill="{C["paper"]}"/>'
            f'<g clip-path="url(#mw{seed})">{bands}</g>'
            f'<rect x="{-w/2-2:.0f}" y="{-h/2-8:.0f}" width="{w+4:.0f}" height="14" rx="6" fill="{C["ind2"]}"/>'
            + ''.join(f'<path d="M{x:.0f} {h*.45:.0f}v26" stroke="{C["vio2"]}" stroke-width="5" stroke-linecap="round"/>' for x in (-14, 0, 14)))


CO = '/co/'
SB = '/co/pruebas/saber-11/'
SCENES = [
    # ---------------------------------------------------------------- Trabajo y salario
    (CO + "salario-neto.html", "co-salario-neto", u("co-salario-neto", [
        p(cordillera(760, 110, C["lav2"], .6, 6), 400, G - 6),
        shadow(220, G, 110), p(payslip(150, 200), 220, 285, 1, -5), p(arrow(90, C["coral2"], 0, 16), 335, 270),
        shadow(460, G, 80), p(wallet(150, 104, C["ind"]), 460, 335, 1, 4), p(banknote(110, 58, C["vio2"]), 455, 255, .9, 10),
        p(tinto(.7), 650, G)], bg=0)),
    (CO + "calculadora-liquidacion-prestaciones.html", "co-liquidacion", u("co-liquidacion", [
        shadow(220, G, 90), p(door_exit(110, 190), 220, G),
        shadow(400, G, 100), p(envelope(160, 106, C["vio2"]), 400, 330, 1, -5), p(coin_stack(4), 430, G),
        p(calendar(130, 130, mark=(5, 3), marks2=((1, 1),), band=C["ind2"]), 600, 270, 1, 6), shadow(600, G, 60),
        p(gift(80, C["sky2"], C["coral2"]), 700, 360)], bg=2)),
    (CO + "calculadora-horas-extra.html", "co-horas-extra", u("co-horas-extra", [
        p(moon(38, C["lav"]), 650, 105), sparkle(575, 85, 10, C["gold3"]), sparkle(700, 165, 8, C["white"]),
        shadow(250, G, 110), p(alarm_clock(80), 250, 290), plus_sign(380, 205, 22, C["coral2"]),
        shadow(520, G, 90), p(time_clock(170), 520, 320), p(tinto(.55), 680, G)], bg=7)),
    (CO + "calculadora-indemnizacion-despido.html", "co-indemnizacion", u("co-indemnizacion", [
        shadow(240, G, 110), p(briefcase(160, 112, C["ind2"]), 240, 340), p(scales(190, -10, 120), 430, G),
        shadow(620, G, 70), p(doc(110, 150, 4, accent=C["vio2"]), 620, 310, 1, 6), p(seal(24), 650, 360)], bg=4)),
    (CO + "calculadora-licencia-maternidad.html", "co-licencia-maternidad", u("co-licencia-maternidad", [
        p(orchid(38), 150, 150), p(orchid(28, C["pink"], C["vio"]), 230, 110),
        shadow(380, G, 130), p(family(C["vio2"]), 380, G), p(heart(26, C["coral"]), 520, 190),
        p(calendar(120, 120, mark=(2, 1), marks2=((3, 1), (4, 1), (5, 1), (6, 1)), band=C["ind2"]), 640, 290, 1, 6), shadow(640, G, 55)], bg=6)),
    # ---------------------------------------------------------------- Impuestos
    (CO + "calculadora-iva.html", "co-iva", u("co-iva", [
        shadow(280, G, 130), p(cash_register(210), 280, G), p(tag(120, 78, C["vio2"]), 460, 195, 1, 14),
        p(receipt(100, 150), 610, 300, 1, -8), shadow(610, G, 50), plus_sign(450, 330, 18), minus_sign(510, 330, 18),
        p(bean(14, 30), 700, 180), p(bean(12, -20), 725, 210)], bg=4)),
    (CO + "calculadora-4x1000.html", "co-4x1000", u("co-4x1000", [
        shadow(240, G, 110), p(bank(180), 240, G),
        p(arrow(120, C["coral2"], 0, 16), 390, 250), p(coin(18), 400, 300), p(coin(14), 440, 320),
        shadow(560, G, 80), p(phone(100, 180), 560, 300, 1, 8), p(credit_card(120, 76, C["ind"]), 680, 330, 1, -10)], bg=5)),
    # ---------------------------------------------------------------- Ayudas
    (CO + "benefits/", "co-ayudas", u("co-ayudas", [
        p(orchid(36, C["lilac"], C["vio2"]), 140, 150),
        shadow(320, G, 140), p(family(C["ind2"]), 320, G), p(heart(28, C["coral"]), 480, 180),
        shadow(560, G, 70), p(doc(110, 140, 4, accent=C["ind"]), 560, 320, 1, 6), p(seal(24), 590, 362),
        p(mochila(80, 3), 690, 330)], bg=1)),
    # ---------------------------------------------------------------- Vivienda
    (CO + "calculadora-alquilar-o-comprar.html", "co-arrendar-o-comprar", u("co-arrendar-o-comprar", [
        p(balconies(360, 5), 230, G),
        p(key_icon(), 440, 200, .8, 25), p(scales(170, -8, 120), 520, G),
        shadow(680, G, 60), p(apartment(100, 180), 680, G)], bg=0)),
    # ---------------------------------------------------------------- Ahorro y pensión
    (CO + "calculadora-interes-compuesto.html", "co-interes-compuesto", u("co-interes-compuesto", [
        p(coin_tree(240), 280, G), p(chart_card(180, 130, "line", "up", C["ind2"]), 530, 290, 1, 5), shadow(530, G, 70),
        p(coin(22), 655, 170), sparkle(190, 140, 14, C["gold"]), p(wax_palm(260, C["lav"]), 700, G, .9)], bg=2)),
    (CO + "calculadora-meta-de-ahorro.html", "co-meta-de-ahorro", u("co-meta-de-ahorro", [
        p(cordillera(520, 90, C["lav2"], .6, 9), 280, G - 4), p(mountain_flag(280), 270, G),
        shadow(570, G, 80), p(jar(140, C["ind2"], .55), 570, G), p(coin(20), 570, 225), p(coin(16), 610, 195),
        p(arrow(80, C["coral2"], -40, 14), 450, 240)], bg=4)),
    (CO + "calculadora-fondo-de-emergencia.html", "co-fondo-de-emergencia", u("co-fondo-de-emergencia", [
        p(cloud(170, C["lav"]), 320, 125), p(droplet(10), 280, 195), p(droplet(11), 340, 215), p(droplet(9), 390, 190),
        shadow(320, G, 120), p(umbrella(110, C["vio2"]), 320, 300), p(jar(110, C["ind2"], .7), 320, G, .8),
        shadow(570, G, 70), p(lifebuoy(70), 570, 320), p(vueltiao(120), 700, 375)], bg=6)),
    (CO + "calculadora-ahorro-jubilacion.html", "co-ahorro-pension", u("co-ahorro-pension", [
        p(wax_palm(300, C["lav"]), 140, G), p(wax_palm(230, C["lav2"]), 205, G), p(sun(36), 690, 100),
        shadow(360, G, 100), p(hourglass(160, C["ind2"]), 360, 305),
        shadow(560, G, 100), p(piggy(170, C["vio2"]), 560, 335), p(coin(22), 565, 220), p(coin(18), 660, 200)], bg=1)),
    # ---------------------------------------------------------------- Créditos y presupuesto
    (CO + "calculadora-inflacion.html", "co-inflacion", u("co-inflacion", [
        shadow(280, G, 130), p(cart(210), 280, G - 4), p(balloon(42, C["vio2"]), 450, 160), p(balloon(32, C["lav"]), 510, 205),
        p(tinto(.65, C["ind2"]), 640, G), p(arrow(80, C["coral2"], -60, 14), 610, 180)], bg=5)),
    (CO + "calculadora-pago-de-deudas.html", "co-pago-de-deudas", u("co-pago-de-deudas", [
        shadow(280, G, 110), p(credit_card(180, 114, C["ind"]), 280, 300, 1, -12), p(chain(4, C["lav"]), 450, 240, 1, 10),
        p(scissors(1.1), 460, 330, 1, 20), shadow(620, G, 70), p(calendar(130, 130, mark=(0, 0), marks2=((1, 0), (2, 0), (3, 0)), band=C["vio2"]), 620, 300, 1, 5)], bg=3)),
    (CO + "calculadora-presupuesto-50-30-20.html", "co-presupuesto-50-30-20", u("co-presupuesto-50-30-20", [
        p(pie(100, (.5, .3, .2), (C["ind"], C["vio2"], C["lav"])), 280, 255), shadow(280, G, 100),
        p(mochila(70, 2), 460, 345), p(mochila(70, 4), 550, 345), p(mochila(70, 0), 640, 345)], bg=0)),
    (CO + "calculadora-tabla-amortizacion.html", "co-tabla-amortizacion", u("co-tabla-amortizacion", [
        shadow(260, G, 100), p(table_doc(170, 220), 260, 280, 1, -4),
        shadow(460, G, 80), p(calculator(130, 175), 460, 300, 1, 6),
        shadow(630, G, 90), p(bank(170), 630, G), p(coin(18), 700, 210)], bg=7)),
    # ---------------------------------------------------------------- Carro y gasolina
    (CO + "calculadora-gasto-gasolina.html", "co-gasto-gasolina", u("co-gasto-gasolina", [
        p(cordillera(800, 120, C["lav"], .55, 12), 400, 350),
        p(road(760), 400, 400), p(fuel_pump(170), 150, 372), p(chiva(260), 460, 372)], bg=3, ground=False)),
    # ---------------------------------------------------------------- Día a día
    (CO + "dias-festivos-2027.html", "co-festivos-2027", u("co-festivos-2027", [
        p(pennants(520, 9), 400, 70),
        shadow(260, G, 110), p(calendar(170, 170, mark=(4, 2), marks2=((5, 2), (6, 2)), band=C["ind2"]), 260, 285, 1, -5),
        p(vueltiao(180), 500, 370), p(orchid(30), 640, 190), p(beach_chair(), 690, G)], bg=1)),
    (CO + "mapa-sismos.html", "co-sismos", u("co-sismos", [
        p(cordillera(780, 130, C["lav2"], .7, 7), 400, G - 6),
        shadow(330, G, 120), p(seismograph(270, 120, seed=11), 300, 250),
        p(map_card(160, 104), 590, 330, 1, 6), p(pin(90, C["coral2"]), 600, 280, .9), shadow(590, G, 70)], bg=5)),
    # ---------------------------------------------------------------- Saber 11
    ("exam:co/saber-11", "co-saber-11", u("co-saber-11", [
        p(wax_palm(240, C["lav2"]), 110, G, .9),
        shadow(300, G, 110), p(answer_card(170, 210), 300, 280, 1, -4), p(pencil(160), 310, 290, .8, 35),
        shadow(540, G, 90), p(books(170), 540, G), p(grad_cap(150), 545, 250, .9, -6), p(star(18, C["gold"]), 680, 150)], bg=2)),
    (SB + "2026.html", "co-saber-11-2026", u("co-saber-11-2026", [
        p(orchid(26), 140, 140),
        shadow(300, G, 110), p(answer_card(160, 200, 5), 300, 285, 1, 4), shadow(500, G, 80), p(calculator(120, 160), 500, 305, 1, -6),
        p(lined_paper(120, 150), 650, 300, 1, 8), shadow(650, G, 50)], bg=4)),
    (SB + "2025.html", "co-saber-11-2025", u("co-saber-11-2025", [
        p(cordillera(360, 110, C["lav2"], .6, 4), 640, G),
        shadow(280, G, 110), p(exam_sheet(160, 210), 280, 280, 1, -5), p(magnifier(46), 390, 230, 1, 20),
        p(globe(60), 520, 300), shadow(520, G, 60)], bg=6)),
    (SB + "2024.html", "co-saber-11-2024", u("co-saber-11-2024", [
        shadow(260, G, 110), p(lined_paper(200, 230), 260, 280, 1, -4), p(pen(170), 290, 300, .8, -35),
        shadow(500, G, 100), p(books(170), 500, G), p(tinto(.6), 680, G)], bg=0)),
]
