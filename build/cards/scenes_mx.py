"""멕시코(/mx/) 계산기 카드 그림 추가분 (2026-12-23) — scenes_intl.py 와 같은 규칙: 글자·숫자·얼굴 없음, 남보라·보라 계열, 갈색·초록 없음, 장면마다 다르게.
(기존 멕시코 10장은 scenes_intl.py 에 있음 — 여기는 그 밖의 계산기)
python3 build/cards/render.py scenes_mx"""
from lib import *
from scenes_br import key_icon
from scenes_intl import laptop, seal, cup, basket, apartment, rocket, pill, stroller, u

SHEET = "/home/claude/redesign_shots/cards_sheet_mx.png"
p = place
G = 392


def injector_pen(l=210):  # 주사 펜(약 용량 계산기): 몸통 + 창 + 단추, 글자 없음
    return (f'<rect x="{-l/2:.0f}" y="-16" width="{l*.78:.0f}" height="32" rx="16" fill="{C["ind2"]}"/>'
            f'<rect x="{-l/2+l*.36:.0f}" y="-9" width="{l*.18:.0f}" height="18" rx="5" fill="{C["pale"]}"/>'
            f'<rect x="{-l/2+l*.39:.0f}" y="-5" width="{l*.08:.0f}" height="10" rx="3" fill="{C["coral"]}"/>'
            f'<rect x="{l*.28:.0f}" y="-12" width="{l*.14:.0f}" height="24" rx="8" fill="{C["vio"]}"/>'
            f'<rect x="{-l/2-14:.0f}" y="-7" width="18" height="14" rx="4" fill="{C["lav"]}"/>')


def school(w=220):  # 학교 건물(입학): 지붕 삼각 + 기둥 + 깃대(깃발 색은 남보라)
    h = w * .55
    cols = ''.join(f'<rect x="{-w/2+24+i*(w-48)/4:.0f}" y="{-h+34:.0f}" width="14" height="{h-44:.0f}" rx="4" fill="{C["paper"]}"/>' for i in range(5))
    return (f'<rect x="{-w/2}" y="{-h}" width="{w}" height="{h}" rx="8" fill="{C["lav2"]}"/>' + cols +
            f'<path d="M{-w/2-16} {-h}L0 {-h-60}L{w/2+16} {-h}z" fill="{C["ind"]}"/>'
            f'<circle cx="0" cy="{-h-24}" r="11" fill="{C["gold3"]}"/>'
            f'<rect x="{-w/2-10}" y="-10" width="{w+20}" height="12" rx="4" fill="{C["ink2"]}"/>'
            f'<path d="M0 {-h-60}v-46" stroke="{C["ink"]}" stroke-width="5"/><path d="M0 {-h-106}h40l-8 12l8 12h-40z" fill="{C["vio2"]}"/>')


def socket(w=120):  # 콘센트
    return (f'<rect x="{-w/2}" y="{-w*.65:.0f}" width="{w}" height="{w*1.3:.0f}" rx="18" fill="{C["paper"]}"/>'
            f'<rect x="{-w*.2:.0f}" y="{-w*.32:.0f}" width="10" height="26" rx="4" fill="{C["ink"]}"/><rect x="{w*.12:.0f}" y="{-w*.32:.0f}" width="10" height="26" rx="4" fill="{C["ink"]}"/>'
            f'<circle cx="0" cy="{w*.25:.0f}" r="9" fill="{C["ink"]}"/>')


SCENES = [
    ("/mx/aguinaldo/", "mx-aguinaldo", u("mx-aguinaldo", [
        shadow(300, G, 120), p(gift(170, C["vio2"], C["coral"]), 300, G - 6), p(envelope(150, 96, C["lav2"], open_=True), 480, 320, 1, 6),
        p(banknote(120, 60, C["ind2"]), 480, 255, 1, -8), p(calendar(100, 100, mark=(3, 4), band=C["coral"]), 640, 250, 1, -8), p(star(16, C["gold3"]), 200, 150)], bg=6)),
    ("/mx/sueldo/", "mx-sueldo-neto", u("mx-sueldo-neto", [
        shadow(320, G, 140), p(receipt(130, 200), 250, 280, 1, -6), p(wallet(160, 110), 420, 340), p(banknote(130, 64, C["vio2"]), 430, 250, 1, 12),
        p(coin_stack(4, 36, 11, 14), 590, G), p(coin(20), 600, 220)], bg=3)),
    ("/mx/benefits/", "mx-programas-sociales", u("mx-programas-sociales", [
        shadow(330, G, 170), p(family(), 280, G, .85), p(heart(36, C["pink"]), 280, 150), p(credit_card(130, 84, C["ind2"]), 480, 300, 1, -10),
        p(umbrella(90, C["vio"]), 620, 230), shadow(620, G, 40)], bg=2)),
    ("/mx/calculadora-consumo-electrico.html", "mx-consumo-electrico", u("mx-consumo-electrico", [
        shadow(320, G, 150), p(washing_machine(150), 240, G), p(socket(100), 400, 280), p(plug(110), 470, 320, 1, -20),
        p(meter(70), 610, 260), p(bolt(80, C["gold"]), 650, 140, 1, 10)], bg=5)),
    ("/mx/calculadora-pase-reglamentado-unam.html", "mx-pase-unam", u("mx-pase-unam", [
        shadow(330, G, 150), p(school(220), 300, G), p(grad_cap(140), 520, 200, 1, -10), p(doc(110, 140, 3, check=True), 600, 320, 1, 8), shadow(600, G, 50)], bg=0)),
    ("/mx/calculadora-puntaje-udg.html", "mx-puntaje-udg", u("mx-puntaje-udg", [
        shadow(320, G, 150), p(scales(230, -8, 150), 300, G), p(answer_card(80, 100), 225, 245, .8), p(books(100), 380, 240, .75),
        p(target(70), 600, 260), p(dart(90), 640, 230, 1, -30)], bg=4)),
    ("/mx/calculadora-promedio-bachillerato.html", "mx-promedio-bachillerato", u("mx-promedio-bachillerato", [
        shadow(300, G, 140), p(books(200), 260, G), p(chart_card(200, 140, "bars"), 480, 270, 1, 4), shadow(480, G, 80),
        p(pencil(150), 650, 330, 1, -50)], bg=7)),
    ("/mx/calculadora-resico.html", "mx-resico", u("mx-resico", [
        shadow(300, G, 130), p(shop(200), 290, G), p(laptop(150), 490, G), p(receipt(90, 130), 640, 290, 1, 10), p(coin(22), 640, 170)], bg=1)),
    ("/mx/salario-minimo-2027.html", "mx-salario-minimo-2027", u("mx-salario-minimo-2027", [
        shadow(300, G, 120), p(stairs(4, 220, 140, C["vio2"], down=False), 300, G), p(banknote(110, 56, C["ind2"]), 380, 220, 1, -6),
        p(arrow(130, C["coral"], -50, 16), 500, 210), p(calendar(110, 110, mark=(0, 0), band=C["ind"]), 630, 300, 1, 6), shadow(630, G, 55)], bg=3)),
    ("/mx/calculadora-dosis-mounjaro.html", "mx-dosis-pen", u("mx-dosis-pen", [
        shadow(320, G, 120), p(injector_pen(230), 300, 300, 1, -18), p(calendar(140, 140, mark=(0, 0), marks2=((0, 1), (0, 2), (0, 3))), 530, 290, 1, 6),
        shadow(530, G, 70), p(heart(26, C["coral"]), 650, 180)], bg=6)),
    ("/mx/calculadora-aciertos-examen-admision.html", "mx-aciertos-examen", u("mx-aciertos-examen", [
        shadow(320, G, 140), p(answer_card(170, 210, 7), 290, 290, 1, -5), p(pencil(170), 420, 300, 1, -40),
        p(pie(70, (.72, .28), (C["ind"], C["lav2"])), 580, 230), p(star(20, C["gold3"]), 650, 330)], bg=0)),
    ("/mx/calculadora-incapacidad-enfermedad-imss.html", "mx-incapacidad-enfermedad", u("mx-incapacidad-enfermedad", [
        shadow(320, G, 140), p(clipboard(150, 200, cross=True), 280, 300, 1, -4), p(pill(100), 430, 330, 1, 25),
        p(calendar(120, 120, mark=(1, 0), marks2=((1, 1), (1, 2))), 590, 280, 1, -6), shadow(590, G, 60)], bg=2)),
    ("/mx/calculadora-fondo-de-emergencia.html", "mx-fondo-emergencia", u("mx-fondo-emergencia", [
        shadow(320, G, 130), p(jar(190, C["gold"], .55), 300, G), p(lifebuoy(60), 300, 160), p(shield(130, C["ind2"]), 500, 300),
        p(cloud(120, C["lav"]), 640, 160), p(droplet(14, C["sky"]), 630, 230)], bg=5)),
    ("/mx/calculadora-interes-compuesto.html", "mx-interes-compuesto", u("mx-interes-compuesto", [
        shadow(320, G, 160), p(snowball_curve(300, 190), 330, 330), p(coin(18), 230, 340), p(coin(24), 340, 290), p(coin(32), 470, 190),
        p(hourglass(120, C["vio"]), 640, 310)], bg=1)),
    ("/mx/calculadora-meta-de-ahorro.html", "mx-meta-ahorro", u("mx-meta-ahorro", [
        shadow(300, G, 120), p(mountain_flag(260), 300, G), p(piggy(130, C["vio2"]), 500, 350), p(coin(20), 510, 260), p(ladder(160), 640, G, .8)], bg=7)),
    ("/mx/calculadora-inflacion.html", "mx-inflacion", u("mx-inflacion", [
        shadow(300, G, 130), p(basket(200), 300, G), p(balloon(46, C["coral"]), 330, 170), p(tag(110, 70, C["vio2"]), 500, 260, 1, 18),
        p(arrow(110, C["ind"], -60, 14), 620, 230)], bg=4)),
    ("/mx/calculadora-pago-de-deudas.html", "mx-pago-deudas", u("mx-pago-deudas", [
        shadow(320, G, 140), p(chain(4, C["lav"]), 300, 250), p(credit_card(150, 96, C["coral"]), 300, 330, 1, -10), p(scissors(1.1), 450, 280, 1, 30),
        p(calendar(110, 110, mark=(2, 1)), 620, 300, 1, 8), shadow(620, G, 55)], bg=3)),
    ("/mx/calculadora-presupuesto-50-30-20.html", "mx-presupuesto-503020", u("mx-presupuesto-503020", [
        shadow(380, G, 190), p(pie(100, (.5, .3, .2), (C["ind"], C["vio2"], C["coral"])), 270, 260),
        p(jar(130, C["ind"], .8), 470, G), p(jar(110, C["vio2"], .6), 570, G), p(jar(90, C["coral"], .45), 660, G)], bg=0)),
    ("/mx/calculadora-tabla-amortizacion.html", "mx-tabla-amortizacion", u("mx-tabla-amortizacion", [
        shadow(320, G, 140), p(stairs(5, 240, 150, C["ind2"], down=True), 300, G), p(doc(130, 170, 6), 520, 300, 1, 6), shadow(520, G, 60),
        p(calculator(90, 120), 650, 330, 1, -8)], bg=6)),
    ("/mx/calculadora-gasto-gasolina.html", "mx-gasto-gasolina", u("mx-gasto-gasolina", [
        p(road(700), 400, G - 6), shadow(260, G, 90), p(fuel_pump(190), 220, G - 10), p(car(220, C["vio2"]), 440, G - 20),
        p(droplet(24, C["sky2"]), 620, 220), p(wallet(110, 76), 650, 320, 1, 8)], bg=5, ground=False)),
    ("/mx/calculadora-descuentos.html", "mx-descuentos", u("mx-descuentos", [
        shadow(320, G, 150), p(cart(210), 300, G), p(tag(140, 86, C["coral"]), 480, 230, 1, -16), p(scissors(1), 560, 300, 1, 40),
        p(coin(22), 650, 330), p(star(16, C["gold3"]), 640, 170)], bg=2)),
    ("/mx/aguinaldo/vacaciones-y-prima-vacacional-2026.html", "mx-vacaciones-prima", u("mx-vacaciones-prima", [
        shadow(300, G, 140), p(parasol(130), 280, G), p(beach_chair(), 300, G, .8), p(suitcase(110, 140, C["vio2"]), 500, G),
        p(coin(24), 600, 250), p(sun(44), 650, 120)], bg=7)),
    ("/mx/aguinaldo/isr-aguinaldo-2026.html", "mx-isr-aguinaldo", u("mx-isr-aguinaldo", [
        shadow(300, G, 110), p(gift(150, C["ind2"], C["gold"]), 280, G - 6), p(scissors(1.1), 410, 240, 1, 20),
        p(receipt(110, 170), 540, 290, 1, 8), shadow(540, G, 55), p(coin_stack(3, 30, 10, 12), 660, G)], bg=4)),
    ("/mx/horas-extra/jornada-40-horas-calendario.html", "mx-jornada-40-horas", u("mx-jornada-40-horas", [
        shadow(330, G, 150), p(calendar(200, 180, mark=(1, 1), marks2=((1, 2), (1, 3), (1, 4)), band=C["vio"]), 300, 290), shadow(300, G, 100),
        p(stopwatch(70), 520, 280), p(briefcase(120, 86, C["ind2"]), 650, G)], bg=1)),
    ("/mx/declaracion-anual/deducciones-personales-2026-topes.html", "mx-deducciones-personales", u("mx-deducciones-personales", [
        shadow(320, G, 150), p(clipboard(150, 200), 260, 300, 1, -4), p(stethoscope(), 420, 320, .7), p(grad_cap(120), 450, 210, .9, 10),
        p(house(130, roof=C["vio"]), 620, G)], bg=0)),
    ("/mx/aguinaldo/prima-de-antiguedad-2026.html", "mx-prima-antiguedad", u("mx-prima-antiguedad", [
        shadow(320, G, 140), p(hourglass(170, C["vio"]), 250, 300), p(briefcase(150, 106), 420, G), p(seal(34), 430, 280),
        p(coin_stack(5, 36, 11, 14), 600, G), p(star(18, C["gold3"]), 620, 180)], bg=3)),
]
COLS = 6
