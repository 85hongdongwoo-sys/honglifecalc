"""멕시코(/mx/) 공용 분야 현지 도구 첫 묶음 카드 그림 3장 (2026-12-24, build/pages/mx_common1.py 의 쪽).
같은 규칙: 글자·숫자·얼굴 없음, 남보라·보라 계열, 갈색·초록 없음. 멕시코 무늬 = 파펠 피카도(구멍 뚫은 종이 깃발 줄)·탈라베라 타일(흰 바탕 남색 꽃).
그림은 크게(카드 안에서 꽉 차게, 사용자 요청). 실행: python3 build/cards/render_mx_common.py"""
from lib import *
from scenes_intl import stroller, u

SHEET = "/home/claude/redesign_shots/cards_sheet_mx_common.png"
p = place
G = 396


def papel_picado(w=760, n=7, y0=0, sag=26):
    """줄에 매단 종이 깃발. 깃발마다 작은 구멍 무늬(원·마름모) — 글자 없음"""
    cols = [C["vio2"], C["coral"], C["sky2"], C["pink"], C["ind2"], C["gold3"], C["lav"]]
    step = w / n
    out = [f'<path d="M{-w/2:.0f} {y0}Q0 {y0+sag*2} {w/2:.0f} {y0}" stroke="{C["ink2"]}" stroke-width="3" fill="none"/>']
    for i in range(n):
        x = -w / 2 + step * (i + .5)
        t = (x + w / 2) / w
        y = y0 + 4 * sag * t * (1 - t) * .5 * 2
        fw, fh = step * .8, step * .95
        c = cols[i % len(cols)]
        holes = (f'<circle cx="0" cy="{fh*.32:.0f}" r="{fw*.11:.0f}" fill="{C["paper"]}"/>'
                 f'<path d="M0 {fh*.52:.0f}l{fw*.12:.0f} {fw*.12:.0f}l{-fw*.12:.0f} {fw*.12:.0f}l{-fw*.12:.0f} {-fw*.12:.0f}z" fill="{C["paper"]}"/>'
                 f'<circle cx="{-fw*.26:.0f}" cy="{fh*.2:.0f}" r="{fw*.06:.0f}" fill="{C["paper"]}"/><circle cx="{fw*.26:.0f}" cy="{fh*.2:.0f}" r="{fw*.06:.0f}" fill="{C["paper"]}"/>')
        edge = ''.join(f'L{fw/2 - k*fw/6:.0f} {fh + (8 if k % 2 == 0 else 0)}' for k in range(7))
        out.append(f'<g transform="translate({x:.0f} {y:.0f}) rotate({(t-.5)*10:.1f})"><path d="M{-fw/2:.0f} 0H{fw/2:.0f}{edge}Z" fill="{c}" opacity=".92"/>{holes}</g>')
    return ''.join(out)


def talavera(s=120):
    """탈라베라 타일: 흰 바탕, 남색 테두리·꽃잎, 가운데 노란 점"""
    h = s / 2
    pet = ''.join(f'<ellipse cx="0" cy="{-s*.2:.0f}" rx="{s*.09:.0f}" ry="{s*.17:.0f}" fill="{C["ind"]}" transform="rotate({a})"/>' for a in range(0, 360, 45))
    corners = ''.join(f'<path d="M{sx*h:.0f} {sy*h-sy*s*.22:.0f}A{s*.22:.0f} {s*.22:.0f} 0 0 {1 if sx*sy>0 else 0} {sx*h-sx*s*.22:.0f} {sy*h:.0f}L{sx*h:.0f} {sy*h:.0f}Z" fill="{C["sky2"]}"/>'
                      for sx in (-1, 1) for sy in (-1, 1))
    return (f'<rect x="{-h:.0f}" y="{-h:.0f}" width="{s}" height="{s}" rx="6" fill="{C["white"]}"/>' + corners +
            f'<rect x="{-h+5:.0f}" y="{-h+5:.0f}" width="{s-10}" height="{s-10}" rx="4" fill="none" stroke="{C["ink2"]}" stroke-width="4"/>' + pet +
            f'<circle r="{s*.09:.0f}" fill="{C["gold"]}"/>')


def smartphone_app(w=150, h=260):
    """수익 앱 화면: 오르는 막대 + 동전 (글자 없음)"""
    bars = ''.join(f'<rect x="{-w*.32 + i*w*.17:.0f}" y="{h*.18 - (i+1)*h*.08:.0f}" width="{w*.12:.0f}" height="{(i+1)*h*.08:.0f}" rx="4" fill="{[C["lav"], C["ind2"], C["vio2"], C["vio"]][i]}"/>' for i in range(4))
    return (f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="22" fill="{C["ink"]}"/>'
            f'<rect x="{-w/2+10}" y="{-h/2+18}" width="{w-20}" height="{h-36}" rx="14" fill="{C["paper"]}"/>'
            f'<rect x="{-w*.3:.0f}" y="{-h*.36:.0f}" width="{w*.6:.0f}" height="{h*.07:.0f}" rx="6" fill="{C["lav2"]}"/>' + bars +
            f'<path d="M{-w*.32:.0f} {h*.26:.0f}H{w*.32:.0f}" stroke="{C["lav2"]}" stroke-width="5"/>'
            f'<circle cy="{h*.36:.0f}" r="{w*.09:.0f}" fill="{C["gold"]}"/><circle cy="{h*.36:.0f}" r="{w*.05:.0f}" fill="{C["gold3"]}"/>')


def bath_scale(w=250):
    """체중계: 넓은 판 + 눈금 창 + 바늘"""
    h = w * .32
    ticks = ''.join(f'<path d="M0 {-h*.6:.0f}v8" stroke="{C["ink2"]}" stroke-width="3" transform="rotate({a} 0 {-h*.05:.0f})"/>' for a in range(-60, 61, 15))
    return (f'<rect x="{-w/2}" y="{-h}" width="{w}" height="{h}" rx="{h*.4:.0f}" fill="{C["ind2"]}"/>'
            f'<rect x="{-w/2+10}" y="{-h+8}" width="{w-20}" height="{h-22}" rx="{h*.32:.0f}" fill="{C["lav2"]}"/>'
            f'<path d="M{-w*.18:.0f} {-h*.25:.0f}A{w*.18:.0f} {w*.18:.0f} 0 0 1 {w*.18:.0f} {-h*.25:.0f}Z" fill="{C["paper"]}"/>'
            f'<g transform="translate(0 {-h*.25:.0f})">' + ''.join(
                f'<path d="M0 {-w*.16:.0f}v7" stroke="{C["ink2"]}" stroke-width="3" transform="rotate({a})"/>' for a in range(-70, 71, 20)) +
            f'<path d="M0 0L{w*.06:.0f} {-w*.12:.0f}" stroke="{C["coral2"]}" stroke-width="5" stroke-linecap="round"/><circle r="6" fill="{C["ink"]}"/></g>'
            f'<rect x="{-w*.32:.0f}" y="-6" width="{w*.16:.0f}" height="10" rx="4" fill="{C["ink"]}"/><rect x="{w*.16:.0f}" y="-6" width="{w*.16:.0f}" height="10" rx="4" fill="{C["ink"]}"/>')


def tape_measure(l=300):
    """줄자: 감긴 통 + 펼친 띠(눈금만)"""
    ticks = ''.join(f'<path d="M{20 + i*l/16:.0f} -14v{10 if i % 2 else 18}" stroke="{C["ink2"]}" stroke-width="3"/>' for i in range(16))
    return (f'<rect x="10" y="-18" width="{l}" height="30" rx="4" fill="{C["gold3"]}"/>' + ticks +
            f'<circle cx="-30" cy="-2" r="58" fill="{C["vio"]}"/><circle cx="-30" cy="-2" r="34" fill="{C["lav2"]}"/><circle cx="-30" cy="-2" r="12" fill="{C["ink"]}"/>'
            f'<rect x="{l+4}" y="-24" width="14" height="42" rx="3" fill="{C["ink2"]}"/>')


def money_jar(h=210):
    return jar(h, C["gold"], .62) + p(coin(24), 0, -h * .9)


SCENES = [
    ("/mx/inversion/donde-rinde-mas-mi-dinero.html", "mx-donde-rinde-dinero", u("mx-donde-rinde-dinero", [
        p(papel_picado(780, 8, 0, 18), 400, 22),
        shadow(230, G, 130), p(money_jar(230), 230, G), p(coin(26), 150, G - 20), p(coin(22), 318, G - 14),
        p(smartphone_app(150, 260), 420, 262, 1, -6),
        shadow(610, G, 120), p(piggy(220, C["vio2"]), 610, 340), p(coin_stack(4, 40, 12, 15), 700, G), p(arrow(110, C["coral2"], -50, 18), 560, 170)],
        bg=1, zoom=1.08)),
    ("/mx/embarazo/semanas-de-embarazo.html", "mx-semanas-embarazo", u("mx-semanas-embarazo", [
        p(papel_picado(780, 8, 0, 18), 400, 22),
        shadow(250, G, 140), p(calendar(240, 220, mark=(2, 3), marks2=((2, 4), (3, 0), (3, 1)), band=C["vio"]), 250, 300, 1, -4),
        shadow(560, G, 150), p(stroller(300), 560, G), p(heart(46, C["pink"]), 560, 150), p(heart(26, C["coral"]), 670, 200),
        p(sparkle(0, 0, 16, C["gold3"]), 420, 150)], bg=6, zoom=1.08)),
    ("/mx/salud/imc.html", "mx-imc-norma", u("mx-imc-norma", [
        p(talavera(120), 110, 120, 1, -6), p(talavera(110), 705, 95, 1, 5), p(talavera(84), 170, 250, 1, 8),
        shadow(400, G, 190), p(bath_scale(330), 400, G),
        p(tape_measure(220), 370, 225, 1, -6), p(heart(34, C["coral"]), 655, 290), p(sparkle(0, 0, 14, C["white"]), 300, 160)], bg=3, zoom=1.08)),
]
COLS = 3

ALT = {
    "/mx/inversion/donde-rinde-mas-mi-dinero.html": "Dónde rinde más tu dinero: frasco con monedas, celular con barras que suben, alcancía y papel picado",
    "/mx/embarazo/semanas-de-embarazo.html": "Semanas de embarazo: calendario con días marcados, carriola, corazones y papel picado",
    "/mx/salud/imc.html": "IMC con la norma mexicana: báscula, cinta métrica, corazón y azulejos de talavera",
}
