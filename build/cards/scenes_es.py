"""Spain (/es/) card scenes — 2026-12-23. Same style as scenes_intl.py / scenes_de.py: no text, blue-violet palette, no brown/green.
usage: python3 render.py scenes_es"""
from lib import *
from scenes_br import key_icon
from scenes_intl import laptop, pill, stroller, seal, cash_register, basket, apartment

SHEET = "/home/claude/redesign_shots/cards_sheet_es.png"
COLS = 6
p = place
G = 392


def u(key, parts, **kw):
    return lambda: scene(key, parts, **kw)


def ticket(w=200, h=96, col=None):
    """lottery ticket (décimo): perforated stub, number boxes as blocks — no text"""
    col = col or C["lav2"]
    out = [f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="10" fill="{C["paper"]}" stroke="{col}" stroke-width="6"/>',
           f'<line x1="{w/2-46}" y1="{-h/2+8}" x2="{w/2-46}" y2="{h/2-8}" stroke="{col}" stroke-width="4" stroke-dasharray="6 7"/>']
    for i in range(5):
        out.append(f'<rect x="{-w/2+16+i*24}" y="-16" width="18" height="30" rx="4" fill="{C["ind2"] if i % 2 else C["vio2"]}"/>')
    out.append(f'<circle cx="{w/2-23}" cy="0" r="14" fill="{C["gold"]}"/>')
    return ''.join(out)


def bed(w=230):
    """simple bed with pillow and blanket (sick leave)"""
    return (f'<rect x="{-w/2}" y="-70" width="16" height="70" rx="6" fill="{C["ind"]}"/>'
            f'<rect x="{w/2-16}" y="-46" width="16" height="46" rx="6" fill="{C["ind"]}"/>'
            f'<rect x="{-w/2}" y="-46" width="{w}" height="26" rx="8" fill="{C["ind2"]}"/>'
            f'<rect x="{-w/2+20}" y="-74" width="58" height="30" rx="12" fill="{C["paper"]}"/>'
            f'<path d="M{-w/2+70} -48q{w*.25:.0f} -40 {w*.62:.0f} -6v10h-{w*.62:.0f}z" fill="{C["lav"]}"/>')


def thermo(h=150):
    """thermometer (sick leave)"""
    return (f'<rect x="-14" y="{-h}" width="28" height="{h-20}" rx="14" fill="{C["paper"]}" stroke="{C["lav"]}" stroke-width="5"/>'
            f'<rect x="-6" y="{-h*.6:.0f}" width="12" height="{h*.6-20:.0f}" rx="6" fill="{C["coral"]}"/>'
            f'<circle cx="0" cy="-16" r="22" fill="{C["coral"]}"/>')


def crown2(w=130):
    return (f'<path d="M{-w/2} 0l-6 {-w*.55:.0f} {w*.28:.0f} {w*.25:.0f} {w*.22:.0f} {-w*.42:.0f} {w*.22:.0f} {w*.42:.0f} {w*.28:.0f} {-w*.25:.0f} -6 {w*.55:.0f}z" fill="{C["gold"]}"/>'
            f'<rect x="{-w/2}" y="-14" width="{w}" height="18" rx="5" fill="{C["gold2"]}"/>'
            f'<circle cx="0" cy="-34" r="9" fill="{C["vio2"]}"/>')


def triad(cols=None):
    """three tags of different sizes (IVA 21/10/4 %)"""
    cols = cols or [C["coral"], C["sky2"], C["vio2"]]
    return (place(tag(120, 76, cols[0]), -90, 0, 1, -12) + place(tag(96, 62, cols[1]), 30, 10, 1, 6) + place(tag(74, 48, cols[2]), 120, 20, 1, 18))


def split3():
    """one coin split into three slices (shared prize)"""
    return (f'<path d="M0 0L0 -70A70 70 0 0 1 60.6 35z" fill="{C["gold"]}"/>'
            f'<path d="M8 8L68.6 43A70 70 0 0 1 -52.6 43z" fill="{C["gold3"]}"/>'
            f'<path d="M-8 4L-60.6 39A70 70 0 0 1 -8 -66z" fill="{C["gold2"]}"/>')


SCENES = [
    # Prestaciones y pensiones
    ("/es/calculadora-jubilacion.html", "es-jubilacion", u("es-jubilacion", [
        shadow(300, G, 120), p(beach_chair(), 290, G), p(sun(46), 190, 120), p(calculator(110, 150), 480, 310, 1, 6), shadow(480, G, 50),
        p(coin_stack(5, 36, 11, 14), 630, G)], bg=2)),
    ("/es/pensiones/subida-pensiones-2027.html", "es-subida-pensiones", u("es-subida-pensiones", [
        shadow(330, G, 150), p(stairs(4, 220, 140, down=False), 320, G), p(envelope(120, 80), 230, 220, 1, -8),
        p(arrow(130, C["coral"], -45, 18), 450, 240), p(coin(26), 610, 200), p(coin(20), 640, 300)], bg=6)),
    ("/es/benefits/", "es-ayudas", u("es-ayudas", [
        shadow(360, G, 170), p(family(), 290, G), p(umbrella(100, C["ind2"]), 470, 220), p(heart(28, C["pink"]), 600, 170), p(doc(100, 130, 4, check=True), 620, 320, 1, 8)], bg=1)),
    ("/es/calculadora-baja-laboral.html", "es-baja-laboral", u("es-baja-laboral", [
        shadow(320, G, 160), p(bed(240), 320, G), p(thermo(140), 520, G - 4, 1, 12), p(calendar(110, 110, mark=(1, 2)), 640, 250, 1, 8)], bg=5)),
    ("/es/paro/", "es-paro", u("es-paro", [
        shadow(290, G, 110), p(umbrella(110, C["vio"]), 290, 240), p(briefcase(130, 92, C["ind2"]), 290, 360),
        p(calendar(120, 120, mark=(0, 2), marks2=((1, 2), (2, 2))), 490, 280, 1, -5), shadow(490, G, 55), p(coin_stack(3, 34, 10, 13), 640, G)], bg=3)),
    ("/es/baja-laboral/baja-de-un-mes-con-1800-euros.html", "es-baja-mes", u("es-baja-mes", [
        shadow(300, G, 140), p(bed(210), 300, G), p(calendar(120, 120, mark=(2, 3)), 500, 260, 1, 6), p(banknote(100, 52, C["vio2"]), 630, 340, 1, -10)], bg=7)),
    ("/es/baja-laboral/baja-larga-mas-de-un-ano.html", "es-baja-larga", u("es-baja-larga", [
        shadow(280, G, 120), p(hourglass(170), 260, G), p(calendar(110, 110, mark=(3, 1)), 420, 280, 1, -6), p(calendar(110, 110, mark=(1, 4), band=C["vio"]), 560, 300, 1, 6),
        shadow(500, G, 90)], bg=0)),
    ("/es/baja-laboral/baja-por-accidente-laboral.html", "es-accidente-laboral", u("es-accidente-laboral", [
        shadow(300, G, 120), p(hard_hat(170, C["gold"]), 290, 360), p(warning(130, C["coral"]), 470, G), p(shield(140, C["ind"]), 620, 300)], bg=4)),
    ("/es/baja-laboral/quien-paga-la-baja-laboral.html", "es-quien-paga-baja", u("es-quien-paga-baja", [
        shadow(320, G, 160), p(building(100, 220, C["ind"], seed=7), 230, G), p(bank(150), 400, G), p(scales(160, 6, 120), 590, G, .8)], bg=6)),
    ("/es/jubilacion/edad-de-jubilacion-2027.html", "es-edad-jubilacion", u("es-edad-jubilacion", [
        shadow(300, G, 110), p(calendar(150, 150, mark=(2, 2), band=C["ind2"]), 280, 280, 1, -5), p(hourglass(140), 450, G),
        p(parasol(110), 610, G)], bg=1)),
    ("/es/jubilacion/jubilacion-demorada-4-por-ciento.html", "es-jubilacion-demorada", u("es-jubilacion-demorada", [
        shadow(320, G, 140), p(alarm_clock(70), 250, 300), p(stairs(5, 200, 130, down=False), 430, G), p(coin(30), 600, 200), p(coin(22), 640, 290)], bg=3)),
    ("/es/jubilacion/pension-con-35-anos-cotizados.html", "es-pension-35", u("es-pension-35", [
        shadow(340, G, 150), p(tally(5), 230, 290), p(chart_card(200, 140, "bars"), 420, 270, 1, 4), p(coin_stack(6, 36, 11, 14), 620, G)], bg=5)),
    ("/es/jubilacion/pension-maxima-2026.html", "es-pension-maxima", u("es-pension-maxima", [
        shadow(300, G, 120), p(coin_stack(7, 44, 13, 16), 300, G), p(crown2(120), 300, 230), p(beach_chair(), 520, G, .8), p(sun(36), 640, 140)], bg=7)),
    ("/es/calculadora-prestacion-nacimiento.html", "es-prestacion-nacimiento", u("es-prestacion-nacimiento", [
        shadow(290, G, 110), p(stroller(200), 290, G), p(calendar(120, 120, mark=(0, 0), marks2=((0, 1), (0, 2), (0, 3), (1, 0))), 490, 270, 1, -5),
        shadow(490, G, 55), p(heart(30, C["pink"]), 630, 200), p(coin(20), 650, 300)], bg=0)),
    # Trabajo y sueldo
    ("/es/calculadora-indemnizacion-despido.html", "es-indemnizacion", u("es-indemnizacion", [
        shadow(320, G, 150), p(box(150, C["lav"]), 270, G), p(briefcase(110, 80, C["ind2"]), 270, G - 150), p(scales(170, -8, 130), 470, G, .85),
        p(coin_stack(4, 34, 10, 13), 630, G)], bg=4)),
    ("/es/calculadora-neto-a-bruto.html", "es-neto-a-bruto", u("es-neto-a-bruto", [
        shadow(300, G, 110), p(wallet(150, 105), 240, 330), p(arrow(140, C["coral"], 0, 18), 400, 300), p(banknote(150, 80, C["ind2"]), 580, 290, 1, -6),
        p(receipt(80, 120), 590, 210, 1, 10)], bg=2)),
    ("/es/paga-extra/", "es-paga-extra", u("es-paga-extra", [
        shadow(320, G, 140), p(gift(130, C["ind2"], C["gold"]), 250, G - 10), p(banknote(120, 62, C["vio2"]), 400, 230, 1, -12),
        p(calendar(120, 120, mark=(2, 4), marks2=((1, 4),)), 560, 290, 1, 6), shadow(560, G, 60), sparkle(660, 140, 14, C["gold3"])], bg=6)),
    ("/es/sueldo/", "es-sueldo-tablas", u("es-sueldo-tablas", [
        shadow(320, G, 130), p(clipboard(170, 220), 270, 270, 1, 4), p(chart_card(170, 120, "bars"), 460, 240, 1, -5),
        p(coin_stack(3, 34, 10, 13), 600, G), p(coin_stack(5, 34, 10, 13), 670, G)], bg=1)),
    ("/es/sueldo/calculadora-sueldo-neto.html", "es-sueldo-neto", u("es-sueldo-neto", [
        shadow(310, G, 130), p(laptop(220), 290, G), p(pie(56, (.7, .3), [C["ind2"], C["coral"]]), 290, 280, 1),
        p(wallet(130, 90), 520, 340), p(coin(22), 640, 230), p(coin(18), 660, 300)], bg=5)),
    ("/es/indemnizacion-despido/despido-contrato-anterior-a-2012.html", "es-despido-2012", u("es-despido-2012", [
        shadow(300, G, 120), p(calendar(140, 140, mark=(0, 0), band=C["ink2"]), 260, 280, 1, -8), p(hourglass(130), 410, G),
        p(doc(120, 150, 5), 570, 280, 1, 6), shadow(570, G, 55)], bg=3)),
    ("/es/indemnizacion-despido/despido-improcedente-5-anos-1500-euros.html", "es-despido-improcedente", u("es-despido-improcedente", [
        shadow(330, G, 150), p(scales(200, -10, 150), 300, G), p(coin_stack(5, 36, 11, 14), 500, G), p(briefcase(100, 72, C["vio"]), 630, 340)], bg=7)),
    ("/es/indemnizacion-despido/despido-objetivo-20-dias-por-ano.html", "es-despido-objetivo", u("es-despido-objetivo", [
        shadow(300, G, 120), p(target(80), 250, 300), p(dart(110), 290, 270, 1, -30), p(calendar(130, 130, mark=(1, 1), marks2=((1, 2), (1, 3), (2, 1))), 470, 280, 1, 5),
        shadow(470, G, 60), p(coin(24), 630, 300)], bg=0)),
    ("/es/indemnizacion-despido/tributa-la-indemnizacion-por-despido.html", "es-tributa-indemnizacion", u("es-tributa-indemnizacion", [
        shadow(300, G, 110), p(receipt(120, 180), 280, 280, 1, -6), p(scissors(), 420, 220, .7, 30), p(shield(130, C["vio2"]), 560, 300),
        p(coin(22), 660, 220)], bg=4)),
    ("/es/calculadora-salario-minimo.html", "es-salario-minimo", u("es-salario-minimo", [
        shadow(300, G, 110), p(time_clock(160), 260, G), p(stairs(3, 150, 90, down=False), 450, G), p(coin(24), 420, 280), p(coin(24), 480, 250),
        p(banknote(100, 52, C["ind2"]), 620, 300, 1, 10)], bg=2)),
    ("/es/que-cambia-2027.html", "es-que-cambia-2027", u("es-que-cambia-2027", [
        shadow(300, G, 120), p(calendar(150, 150, mark=(0, 0), band=C["coral"]), 270, 280, 1, -4), p(arrow(110, C["ind2"], -30, 16), 420, 270),
        p(coin_stack(4, 36, 11, 14), 560, G), sparkle(640, 160, 16, C["gold3"]), p(star(18, C["gold"]), 200, 140)], bg=6)),
    # Impuestos
    ("/es/calculadora-iva.html", "es-iva", u("es-iva", [
        shadow(320, G, 140), p(cart(210), 290, G), p(triad(), 520, 250), p(receipt(90, 130), 640, 330, 1, 8)], bg=1)),
    ("/es/loteria-navidad-premio-impuestos.html", "es-loteria-navidad", u("es-loteria-navidad", [
        shadow(320, G, 150), p(xmas_tree(210), 230, G), p(ticket(210, 100), 430, 270, 1, -8), p(coin_stack(5, 36, 11, 14), 620, G),
        sparkle(560, 140, 16, C["gold3"]), p(star(16, C["gold"]), 650, 170)], bg=5)),
    ("/es/iva/alquiler-de-local-iva-y-retencion.html", "es-iva-local", u("es-iva-local", [
        shadow(320, G, 140), p(shop(200), 290, G), p(key_icon(), 450, 200, .9, 20), p(receipt(100, 150), 570, 290, 1, 6), shadow(570, G, 50)], bg=3)),
    ("/es/iva/como-quitar-el-iva-de-un-precio.html", "es-quitar-iva", u("es-quitar-iva", [
        shadow(300, G, 110), p(tag(150, 96, C["coral"]), 300, 270, 1, -14), p(scissors(1.1), 460, 250, 1, 20), p(coin(26), 600, 320), p(coin(20), 640, 240)], bg=7)),
    ("/es/iva/factura-autonomo-con-iva-e-irpf.html", "es-factura-autonomo", u("es-factura-autonomo", [
        shadow(300, G, 120), p(laptop(200), 270, G), p(doc(120, 160, 5, accent=C["vio2"]), 470, 280, 1, 6), p(seal(28), 500, 330), shadow(470, G, 55),
        p(calculator(90, 120), 630, 320, 1, -6)], bg=0)),
    ("/es/iva/tipos-de-iva-2026.html", "es-tipos-iva", u("es-tipos-iva", [
        shadow(320, G, 130), p(basket(200), 290, G), p(tag(96, 60, C["coral"]), 480, 210, 1, -16), p(tag(80, 50, C["sky2"]), 560, 280, 1, 6),
        p(tag(64, 42, C["vio2"]), 630, 200, 1, 20)], bg=4)),
    ("/es/loteria-navidad/decimo-compartido-como-tributa.html", "es-decimo-compartido", u("es-decimo-compartido", [
        shadow(330, G, 150), p(ticket(200, 96), 300, 240, 1, 6), p(split3(), 510, 300), p(person(120, C["ind2"]), 230, G), p(person(110, C["vio2"]), 640, G)], bg=2)),
    ("/es/loteria-navidad/gordo-en-participacion-cuanto-me-queda.html", "es-gordo", u("es-gordo", [
        shadow(320, G, 150), p(coin_stack(8, 46, 14, 16), 300, G), p(crown2(110), 300, 210), p(ticket(170, 84, C["vio2"]), 520, 300, 1, -10),
        sparkle(620, 140, 16, C["gold3"])], bg=6)),
    ("/es/loteria-navidad/segundo-premio-loteria-navidad-cuanto-queda.html", "es-segundo-premio", u("es-segundo-premio", [
        shadow(320, G, 130), p(gift(120, C["vio2"], C["gold3"]), 270, G - 10), p(star(34, C["gold"]), 270, 200), p(ticket(170, 84), 480, 290, 1, 8),
        p(receipt(80, 120), 640, 300, 1, -6)], bg=1)),
    ("/es/loteria-navidad/tercer-premio-y-premios-menores-hacienda.html", "es-tercer-premio", u("es-tercer-premio", [
        shadow(320, G, 150), p(bank(160), 300, G), p(ticket(150, 74, C["sky2"]), 500, 250, 1, -12), p(coin(24), 600, 330), p(coin(18), 650, 280)], bg=3)),
    # Vivienda, ahorro, presupuesto
    ("/es/hipoteca/", "es-hipoteca", u("es-hipoteca", [
        shadow(330, G, 160), p(house(200, roof=C["vio"]), 290, G), p(calendar(110, 110, mark=(2, 1), marks2=((2, 2), (2, 3))), 490, 270, 1, 6),
        shadow(490, G, 55), p(coin_stack(4, 36, 11, 14), 640, G)], bg=7)),
    ("/es/calculadora-presupuesto-50-30-20.html", "es-50-30-20", u("es-50-30-20", [
        shadow(310, G, 130), p(pie(90, (.5, .3, .2), [C["ind2"], C["lav"], C["coral"]]), 290, 280), p(jar(140, C["lav"], .55), 490, G),
        p(wallet(120, 84), 630, 340)], bg=5)),
    # Autónomos
    ("/es/calculadora-cuota-autonomos.html", "es-cuota-autonomos", u("es-cuota-autonomos", [
        shadow(320, G, 130), p(laptop(210), 280, G), p(briefcase(110, 80, C["vio2"]), 470, 340), shadow(470, G, 50),
        p(calendar(100, 100, mark=(0, 3)), 610, 250, 1, 8), p(coin(20), 640, 340)], bg=0)),
    ("/es/cuota-autonomos/tarifa-plana-autonomos-2026.html", "es-tarifa-plana", u("es-tarifa-plana", [
        shadow(300, G, 110), p(tag(160, 100, C["sky2"]), 290, 260, 1, -10), p(laptop(160), 470, G), p(coin(26), 620, 240), p(pin(70, C["coral"]), 640, 330)], bg=2)),
    ("/es/cuota-autonomos/regularizacion-cuota-autonomos.html", "es-regularizacion", u("es-regularizacion", [
        shadow(320, G, 130), p(scales(190, 8, 140), 300, G), p(doc(110, 140, 4, check=True), 500, 280, 1, -6), shadow(500, G, 50),
        p(arrow(100, C["coral"], 180, 14), 630, 220), p(arrow(100, C["ind2"], 0, 14), 630, 290)], bg=4)),
    ("/es/cuota-autonomos/cuota-autonomos-ganando-1000-euros.html", "es-autonomos-1000", u("es-autonomos-1000", [
        shadow(300, G, 120), p(cash_register(170), 280, G), p(banknote(110, 58, C["vio2"]), 460, 250, 1, 10), p(receipt(90, 130), 600, 310, 1, -6)], bg=6)),
    ("/es/cuota-autonomos/cuota-autonomos-ganando-2500-euros.html", "es-autonomos-2500", u("es-autonomos-2500", [
        shadow(320, G, 140), p(shop(190), 280, G), p(chart_card(160, 110, "line"), 480, 240, 1, 6), p(coin_stack(5, 34, 10, 13), 630, G)], bg=1)),
    # Coche
    ("/es/calculadora-gasto-gasolina.html", "es-gasto-gasolina", u("es-gasto-gasolina", [
        p(road(660), 400, 380), p(car(190, C["ind2"]), 330, 365), p(fuel_pump(170), 160, 370), p(map_card(130, 90), 600, 190, .9, -6),
        p(pin(56, C["coral"]), 610, 180), p(person(70, C["vio2"]), 520, 365)], bg=3, ground=False)),
    ("/es/calculadora-impuesto-matriculacion.html", "es-matriculacion", u("es-matriculacion", [
        shadow(320, G, 150), p(car(240, C["vio"]), 300, 360), p(cloud(110, C["lav2"]), 150, 200), p(doc(110, 140, 4), 540, 260, 1, -6), p(seal(26), 570, 300),
        shadow(540, G, 50)], bg=7)),
    # Utilidades
    ("/es/calculadora-consumo-electrico.html", "es-consumo-electrico", u("es-consumo-electrico", [
        shadow(320, G, 130), p(tv(190), 280, 320), p(plug(100), 430, 340, 1, -20), p(bolt(80, C["gold"]), 520, 220), p(meter(56), 620, 300)], bg=5)),
    # Estudios
    ("/es/calculadora-nota-pau.html", "es-nota-pau", u("es-nota-pau", [
        shadow(310, G, 130), p(exam_sheet(160, 210), 270, 270, 1, -5), p(grad_cap(170), 450, 210, 1, 8), p(calculator(100, 140), 600, 320, 1, 6), shadow(600, G, 45)], bg=0)),
    ("/es/calculadora-nota-necesaria-pau.html", "es-nota-necesaria-pau", u("es-nota-necesaria-pau", [
        shadow(300, G, 110), p(target(90), 280, 280), p(dart(130), 330, 250, 1, -35), p(grad_cap(130), 520, 230, 1, -6), p(books(150), 560, G)], bg=2)),
    ("/es/calculadora-nota-media-bachillerato.html", "es-media-bachillerato", u("es-media-bachillerato", [
        shadow(300, G, 120), p(lined_paper(170, 210), 270, 270, 1, 5), p(pencil(150), 330, 330, 1, -40), p(scroll_diploma(170), 500, 280, 1, -6),
        p(star(18, C["gold"]), 640, 160)], bg=4)),
    ("/es/calculadora-nota-admision-fp.html", "es-admision-fp", u("es-admision-fp", [
        shadow(300, G, 120), p(hard_hat(150, C["sky2"]), 260, 360), p(arrow(110, C["coral"], 0, 16), 400, 300), p(grad_cap(160), 560, 230, 1, 6),
        p(books(140), 560, G)], bg=6)),
    ("/es/calculadora-nota-media-expediente.html", "es-media-expediente", u("es-media-expediente", [
        shadow(320, G, 130), p(books(200), 300, G), p(magnifier(46), 300, 180), p(calculator(110, 150), 500, 310, 1, -6), shadow(500, G, 50),
        p(star(22, C["gold"]), 630, 200)], bg=1)),
    # Salud
    ("/es/calculadora-dosis-mounjaro.html", "es-mounjaro", u("es-mounjaro", [
        shadow(300, G, 110), p(pill(120), 260, 300, 1, -20), p(calendar(120, 120, mark=(0, 1), marks2=((1, 1), (2, 1), (3, 1))), 420, 280, 1, 5),
        shadow(420, G, 60), p(scales(150, -6, 110), 600, G, .8)], bg=3)),
]
