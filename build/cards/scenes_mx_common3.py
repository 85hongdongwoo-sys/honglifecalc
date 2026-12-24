"""멕시코(/mx/) 공용 분야 현지 도구 셋째 묶음 카드 그림 4장 (2026-12-25, build/pages/mx_common3.py 의 쪽).
같은 규칙: 글자·숫자·얼굴 없음, 남보라·보라 계열, 갈색·초록 없음. 멕시코 무늬 = 파펠 피카도·탈라베라 타일(첫 묶음과 같은 함수) + 새로 그린
온도계, 오븐 판, 복권 구슬 통, 아기 저울, 키 재는 판, 국가 건강 수첩. 그림은 크게. 실행: python3 build/cards/render_mx_common3.py"""
from lib import *
from scenes_intl import stroller, u
from scenes_mx_common import papel_picado, talavera

SHEET = "/home/claude/redesign_shots/cards_sheet_mx_common3.png"
p = place
G = 396


def thermometer(h=260):
    """막대 온도계: 유리관 + 눈금(숫자 없음) + 아래 동그란 통"""
    w = h * .16
    ticks = ''.join(f'<path d="M{w*.55:.0f} {-h*.32 - i*h*.07:.0f}h{w*(.45 if i % 2 else .7):.0f}" stroke="{C["ink2"]}" stroke-width="4" stroke-linecap="round"/>' for i in range(8))
    return (f'<rect x="{-w/2:.0f}" y="{-h:.0f}" width="{w:.0f}" height="{h*.86:.0f}" rx="{w/2:.0f}" fill="{C["white"]}" stroke="{C["lav"]}" stroke-width="6"/>'
            f'<rect x="{-w*.2:.0f}" y="{-h*.62:.0f}" width="{w*.4:.0f}" height="{h*.5:.0f}" rx="{w*.2:.0f}" fill="{C["coral2"]}"/>'
            f'<circle cy="{-h*.1:.0f}" r="{w*.95:.0f}" fill="{C["white"]}" stroke="{C["lav"]}" stroke-width="6"/><circle cy="{-h*.1:.0f}" r="{w*.66:.0f}" fill="{C["coral2"]}"/>' + ticks)


def oven_tray(w=230):
    """오븐 판 위 동그란 과자들 + 손잡이"""
    cookies = ''.join(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{w*.1:.0f}" ry="{w*.045:.0f}" fill="{C["gold3"]}"/><ellipse cx="{x:.0f}" cy="{y-3:.0f}" rx="{w*.085:.0f}" ry="{w*.035:.0f}" fill="#fdf3cf"/>'
                      f'<circle cx="{x-6:.0f}" cy="{y-4:.0f}" r="3" fill="{C["vio"]}"/><circle cx="{x+7:.0f}" cy="{y-2:.0f}" r="3" fill="{C["vio"]}"/>'
                      for x, y in ((-w * .28, -22), (0, -26), (w * .28, -22), (-w * .14, -6), (w * .14, -6)))
    return (f'<path d="M{-w/2:.0f} 0L{-w*.42:.0f} -40H{w*.42:.0f}L{w/2:.0f} 0Z" fill="{C["ind2"]}"/>'
            f'<rect x="{-w*.58:.0f}" y="-8" width="{w*.12:.0f}" height="12" rx="6" fill="{C["ink2"]}"/><rect x="{w*.46:.0f}" y="-8" width="{w*.12:.0f}" height="12" rx="6" fill="{C["ink2"]}"/>' + cookies)


def lottery_drum(r=120, seed=3):
    """복권 구슬 통: 투명한 공 + 받침 + 색 구슬(숫자 없음)"""
    import random as _r
    rng = _r.Random(seed)
    cols = [C["coral"], C["sky2"], C["gold"], C["vio2"], C["pink"], C["ind2"], C["lav"], C["coral2"]]
    balls = []
    for i in range(16):
        a = rng.uniform(0, 6.283)
        d = rng.uniform(0, r * .7)
        x, y = d * math.cos(a), d * math.sin(a) * .8 + r * .12
        rr = r * rng.uniform(.13, .17)
        balls.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rr:.0f}" fill="{cols[i % len(cols)]}"/><circle cx="{x-rr*.3:.0f}" cy="{y-rr*.3:.0f}" r="{rr*.28:.0f}" fill="{C["white"]}" opacity=".75"/>')
    return (f'<path d="M{-r*.55:.0f} {r*1.25:.0f}L{-r*.25:.0f} {r*.9:.0f}H{r*.25:.0f}L{r*.55:.0f} {r*1.25:.0f}Z" fill="{C["ind"]}"/>'
            f'<circle r="{r}" fill="{C["pale2"]}" opacity=".75"/>' + ''.join(balls) +
            f'<circle r="{r}" fill="none" stroke="{C["ink2"]}" stroke-width="7"/><path d="M{-r:.0f} 0H{r:.0f}" stroke="{C["ink2"]}" stroke-width="4" opacity=".5"/>'
            f'<path d="M{-r*.55:.0f} {-r*.62:.0f}Q{-r*.2:.0f} {-r*.9:.0f} {r*.25:.0f} {-r*.8:.0f}" stroke="{C["white"]}" stroke-width="10" fill="none" stroke-linecap="round" opacity=".8"/>'
            f'<circle cx="{r*1.02:.0f}" cy="0" r="12" fill="{C["ink"]}"/><path d="M{r*1.02:.0f} 0h{r*.3:.0f}v{-r*.35:.0f}" stroke="{C["ink"]}" stroke-width="9" fill="none" stroke-linecap="round"/>')


def heat_waves(w=150):
    """오븐 열기: 물결선 세 줄"""
    return ''.join(f'<path d="M{x:.0f} 0q14 -18 0 -36t0 -36" stroke="{C["coral"]}" stroke-width="7" fill="none" stroke-linecap="round" opacity=".8"/>' for x in (-w * .3, 0, w * .3))


def ball(r=34, col=None):
    return f'<circle r="{r}" fill="{col or C["coral"]}"/><circle cx="{-r*.3:.0f}" cy="{-r*.3:.0f}" r="{r*.28:.0f}" fill="{C["white"]}" opacity=".75"/>'


def ticket(w=170, h=110):
    """복권 용지: 동그라미 칸(숫자 없음) 몇 개 칠함"""
    dots = []
    for j in range(3):
        for i in range(6):
            on = (i * 3 + j * 5) % 7 == 0
            dots.append(f'<circle cx="{-w*.36 + i*w*.144:.0f}" cy="{-h*.2 + j*h*.24:.0f}" r="{w*.045:.0f}" fill="{C["vio"] if on else "none"}" stroke="{C["lav"]}" stroke-width="3"/>')
    return (f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="10" fill="{C["paper"]}"/>'
            f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h*.16:.0f}" rx="8" fill="{C["pink"]}"/>' + ''.join(dots))


def baby_scale(w=280):
    """아기 저울: 둥근 바구니 판 + 받침 + 눈금 창"""
    h = w * .3
    ticks = ''.join(f'<path d="M0 {-w*.12:.0f}v6" stroke="{C["ink2"]}" stroke-width="3" transform="rotate({a})"/>' for a in range(-60, 61, 20))
    return (f'<rect x="{-w*.36:.0f}" y="{-h:.0f}" width="{w*.72:.0f}" height="{h:.0f}" rx="{h*.3:.0f}" fill="{C["ind"]}"/>'
            f'<circle cx="0" cy="{-h*.5:.0f}" r="{w*.14:.0f}" fill="{C["paper"]}"/><g transform="translate(0 {-h*.5:.0f})">{ticks}'
            f'<path d="M0 0L{w*.06:.0f} {-w*.08:.0f}" stroke="{C["coral2"]}" stroke-width="5" stroke-linecap="round"/><circle r="5" fill="{C["ink"]}"/></g>'
            f'<path d="M{-w/2:.0f} {-h-6:.0f}Q0 {-h-w*.3:.0f} {w/2:.0f} {-h-6:.0f}Z" fill="{C["lav2"]}"/><path d="M{-w/2:.0f} {-h-6:.0f}H{w/2:.0f}" stroke="{C["vio2"]}" stroke-width="10" stroke-linecap="round"/>')


def height_board(h=300):
    """키 재는 판: 세로 자(눈금만) + 머리 대는 판"""
    w = h * .22
    ticks = ''.join(f'<path d="M{-w/2:.0f} {-i*h/20:.0f}h{w*(.5 if i % 5 == 0 else .28):.0f}" stroke="{C["ink2"]}" stroke-width="3"/>' for i in range(1, 20))
    return (f'<rect x="{-w/2:.0f}" y="{-h:.0f}" width="{w:.0f}" height="{h}" rx="8" fill="{C["gold3"]}"/>' + ticks +
            f'<rect x="{-w*.7:.0f}" y="{-h*.82:.0f}" width="{w*1.9:.0f}" height="14" rx="7" fill="{C["vio"]}"/>')


def health_card(w=170, h=220):
    """국가 건강 수첩(표지 그림만): 띠 + 방패 + 줄"""
    return (f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="14" fill="{C["paper"]}"/>'
            f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h*.22:.0f}" rx="12" fill="{C["ind2"]}"/>'
            + p(shield(h * .36, C["vio2"]), 0, h * .02) +
            ''.join(f'<rect x="{-w*.34:.0f}" y="{h*(.24 + i*.08):.0f}" width="{w*(.68 if i % 2 == 0 else .48):.0f}" height="8" rx="4" fill="{C["lav2"]}"/>' for i in range(3)))


def bottle(h=170):
    """아기 젖병"""
    w = h * .42
    return (f'<rect x="{-w/2:.0f}" y="{-h*.72:.0f}" width="{w:.0f}" height="{h*.72:.0f}" rx="{w*.3:.0f}" fill="{C["white"]}"/>'
            f'<rect x="{-w/2:.0f}" y="{-h*.38:.0f}" width="{w:.0f}" height="{h*.38:.0f}" rx="{w*.3:.0f}" fill="{C["sky"]}" opacity=".8"/>'
            f'<rect x="{-w*.58:.0f}" y="{-h*.82:.0f}" width="{w*1.16:.0f}" height="{h*.12:.0f}" rx="8" fill="{C["vio2"]}"/>'
            f'<path d="M{-w*.25:.0f} {-h*.82:.0f}Q0 {-h*1.12:.0f} {w*.25:.0f} {-h*.82:.0f}Z" fill="{C["gold3"]}"/>'
            + ''.join(f'<path d="M{w*.1:.0f} {-h*(.2 + i*.12):.0f}h{w*.3:.0f}" stroke="{C["ind"]}" stroke-width="4" stroke-linecap="round"/>' for i in range(4)))


SCENES = [
    ("/mx/unidades/fahrenheit-a-celsius.html", "mx-fahrenheit-celsius", u("mx-fahrenheit-celsius", [
        p(talavera(110), 90, 92, 1, -6), p(talavera(96), 720, 78, 1, 6),
        p(sun(62), 600, 160), p(cloud(170, C["lav2"]), 680, 215),
        shadow(400, G, 70), p(thermometer(300), 400, G),
        shadow(185, G, 150), p(oven_tray(300), 185, G - 6),
        p(heat_waves(140), 185, G - 80)], bg=3, zoom=1.08)),
    ("/mx/embarazo/esquema-de-vacunacion.html", "mx-esquema-vacunacion", u("mx-esquema-vacunacion", [
        p(papel_picado(780, 8, 0, 18), 400, 22),
        shadow(220, G, 120), p(health_card(190, 250), 220, 270, 1, -5),
        p(calendar(170, 160, mark=(1, 2), marks2=((2, 4), (3, 1)), band=C["vio"]), 420, 300, 1, 4),
        shadow(630, G, 130), p(stroller(250), 630, G), p(heart(32, C["pink"]), 630, 150), p(sparkle(0, 0, 14, C["gold3"]), 520, 160)], bg=1, zoom=1.08)),
    ("/mx/matematicas/probabilidad-melate.html", "mx-probabilidad-melate", u("mx-probabilidad-melate", [
        p(papel_picado(780, 8, 0, 18), 400, 22),
        shadow(330, G, 110), p(lottery_drum(118), 330, 238),
        p(ball(30, C["gold"]), 520, G - 28), p(ball(26, C["sky2"]), 578, G - 22), p(ball(24, C["vio2"]), 470, G - 20),
        p(ticket(190, 122), 640, 255, 1, 8), p(calculator(90, 124), 140, 320, 1, -8), shadow(140, G, 60)], bg=7, zoom=1.08)),
    ("/mx/embarazo/peso-y-talla-bebe.html", "mx-peso-talla-bebe", u("mx-peso-talla-bebe", [
        p(talavera(100), 80, 90, 1, -6), p(talavera(84), 740, 80, 1, 8),
        shadow(350, G, 190), p(baby_scale(370), 350, G),
        shadow(610, G, 60), p(height_board(300), 610, G),
        p(bottle(130), 92, G - 2, 1, -6), p(heart(30, C["coral"]), 340, 140), p(sparkle(0, 0, 14, C["gold3"]), 470, 150)], bg=6, zoom=1.08)),
]
COLS = 2

ALT = {
    "/mx/unidades/fahrenheit-a-celsius.html": "Fahrenheit a Celsius: termómetro, sol con nube, charola de galletas en el horno y azulejos de talavera",
    "/mx/embarazo/esquema-de-vacunacion.html": "Esquema de vacunación: cartilla de salud con escudo, calendario con días marcados, carriola y papel picado",
    "/mx/matematicas/probabilidad-melate.html": "Probabilidad del Melate: tómbola con esferas de colores, boleto con casillas, calculadora y papel picado",
    "/mx/embarazo/peso-y-talla-bebe.html": "Peso y talla del bebé: báscula para bebé, tallímetro, biberón y azulejos de talavera",
}
