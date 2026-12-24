"""멕시코(/mx/) 공용 분야 현지 도구 둘째 묶음 카드 그림 3장 (2026-12-24, build/pages/mx_common2.py 의 쪽).
같은 규칙: 글자·숫자·얼굴 없음, 남보라·보라 계열, 갈색·초록 없음. 멕시코 무늬 = 파펠 피카도·탈라베라 타일(첫 묶음과 같은 함수) + 별 모양 피냐타·또르띠야 묶음·코말.
그림은 크게. 실행: python3 build/cards/render_mx_common2.py"""
from lib import *
from scenes_intl import u
from scenes_mx_common import papel_picado, talavera, tape_measure

SHEET = "/home/claude/redesign_shots/cards_sheet_mx_common2.png"
p = place
G = 396


def tortilla_stack(w=200, n=7):
    """천(라벤더 체크 무늬)에 싼 또르띠야 묶음 — 크림·연노랑, 갈색 없음"""
    out = [f'<path d="M{-w*.62:.0f} 6Q0 {w*.22:.0f} {w*.62:.0f} 6L{w*.5:.0f} -10H{-w*.5:.0f}Z" fill="{C["vio2"]}"/>']
    for i in range(n):
        y = -12 - i * 9
        out.append(f'<ellipse cx="0" cy="{y+3}" rx="{w/2:.0f}" ry="{w*.16:.0f}" fill="{C["gold3"]}"/><ellipse cx="0" cy="{y}" rx="{w/2-4:.0f}" ry="{w*.15:.0f}" fill="#fdf3cf"/>')
    top = -12 - (n - 1) * 9
    out += [f'<circle cx="{-w*.18:.0f}" cy="{top-2}" r="5" fill="{C["gold"]}" opacity=".7"/><circle cx="{w*.12:.0f}" cy="{top+4}" r="4" fill="{C["gold"]}" opacity=".7"/><circle cx="{w*.02:.0f}" cy="{top-8}" r="3" fill="{C["gold"]}" opacity=".7"/>',
            # 천 끝자락(체크)
            f'<path d="M{-w*.62:.0f} 6L{-w*.78:.0f} -34L{-w*.4:.0f} -6Z" fill="{C["ind2"]}"/><path d="M{w*.62:.0f} 6L{w*.8:.0f} -30L{w*.42:.0f} -6Z" fill="{C["ind2"]}"/>']
    return ''.join(out)


def kitchen_scale(w=240):
    """주방 저울: 둥근 판 + 눈금 창 + 바늘"""
    h = w * .42
    ticks = ''.join(f'<path d="M0 {-w*.14:.0f}v7" stroke="{C["ink2"]}" stroke-width="3" transform="rotate({a})"/>' for a in range(-60, 61, 20))
    return (f'<rect x="{-w*.42:.0f}" y="{-h:.0f}" width="{w*.84:.0f}" height="{h:.0f}" rx="{h*.3:.0f}" fill="{C["ind"]}"/>'
            f'<circle cx="0" cy="{-h*.48:.0f}" r="{w*.17:.0f}" fill="{C["paper"]}"/><g transform="translate(0 {-h*.48:.0f})">{ticks}'
            f'<path d="M0 0L{w*.07:.0f} {-w*.1:.0f}" stroke="{C["coral2"]}" stroke-width="5" stroke-linecap="round"/><circle r="6" fill="{C["ink"]}"/></g>'
            f'<rect x="{-w/2:.0f}" y="{-h-16:.0f}" width="{w}" height="16" rx="8" fill="{C["lav"]}"/>')


def pinata(r=110):
    """별 모양 피냐타: 가운데 공 + 뿔 7개 + 끝 술 장식"""
    cols = [C["coral"], C["sky2"], C["gold"], C["vio2"], C["pink"], C["ind2"], C["coral2"]]
    out = []
    for i, a in enumerate(range(-90, 270, 360 // 7)):
        c = cols[i % len(cols)]
        out.append(f'<g transform="rotate({a})"><path d="M{r*.55:.0f} {-r*.28:.0f}L{r*1.5:.0f} 0L{r*.55:.0f} {r*.28:.0f}Z" fill="{c}"/>'
                   f'<path d="M{r*.8:.0f} {-r*.2:.0f}L{r*.8:.0f} {r*.2:.0f}" stroke="{C["white"]}" stroke-width="5" opacity=".7"/>'
                   f'<path d="M{r*1.5:.0f} 0l{r*.22:.0f} -9M{r*1.5:.0f} 0l{r*.24:.0f} 0M{r*1.5:.0f} 0l{r*.22:.0f} 9" stroke="{cols[(i+3) % len(cols)]}" stroke-width="5" stroke-linecap="round"/></g>')
    out.append(f'<circle r="{r*.62:.0f}" fill="{C["paper"]}"/><circle r="{r*.62:.0f}" fill="none" stroke="{C["vio"]}" stroke-width="10" stroke-dasharray="14 10"/>'
               f'<circle r="{r*.36:.0f}" fill="{C["pink"]}"/><circle r="{r*.16:.0f}" fill="{C["gold"]}"/>')
    out.append(f'<path d="M0 {-r*1.5:.0f}V{-r*2.4:.0f}" stroke="{C["ink2"]}" stroke-width="4"/>')
    return ''.join(out)


def measuring_cup(h=130):
    """계량컵: 손잡이 + 눈금 줄(숫자 없음)"""
    w = h * .8
    lines = ''.join(f'<path d="M{-w*.32:.0f} {-h*(.25+i*.18):.0f}h{w*.22 if i % 2 else w*.32:.0f}" stroke="{C["ink2"]}" stroke-width="4" stroke-linecap="round"/>' for i in range(4))
    return (f'<path d="M{w*.42:.0f} {-h*.78:.0f}c{w*.5:.0f} 0 {w*.5:.0f} {h*.52:.0f} 0 {h*.52:.0f}" fill="none" stroke="{C["lav"]}" stroke-width="16"/>'
            f'<path d="M{-w/2:.0f} {-h:.0f}H{w/2:.0f}L{w*.42:.0f} -6Q{w*.4:.0f} 0 {w*.34:.0f} 0H{-w*.34:.0f}Q{-w*.4:.0f} 0 {-w*.42:.0f} -6Z" fill="{C["sky"]}" opacity=".9"/>'
            f'<path d="M{-w*.44:.0f} {-h*.45:.0f}H{w*.44:.0f}L{w*.42:.0f} -6Q{w*.4:.0f} 0 {w*.34:.0f} 0H{-w*.34:.0f}Q{-w*.4:.0f} 0 {-w*.42:.0f} -6Z" fill="{C["sky2"]}"/>' + lines +
            f'<path d="M{-w/2:.0f} {-h:.0f}l{-w*.12:.0f} {-h*.08:.0f}" stroke="{C["sky"]}" stroke-width="8" stroke-linecap="round"/>')


def ruler_notebook(w=220, h=250):
    """공책 + 두 줄 화살표 칸(글자 없음): 세 수 규칙 표 느낌"""
    s = lined_paper(w, h, squiggle=False)
    for i, y in enumerate((-h * .18, h * .14)):
        s += (f'<rect x="{-w*.3:.0f}" y="{y-20:.0f}" width="{w*.22:.0f}" height="40" rx="10" fill="{C["lav2"]}"/>'
              f'<path d="M{-w*.04:.0f} {y:.0f}h{w*.12:.0f}" stroke="{C["vio"]}" stroke-width="6" stroke-linecap="round"/><path d="M{w*.08:.0f} {y-10:.0f}l12 10l-12 10" fill="none" stroke="{C["vio"]}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
              f'<rect x="{w*.14:.0f}" y="{y-20:.0f}" width="{w*.22:.0f}" height="40" rx="10" fill="{C["coral"] if i else C["lav2"]}"/>')
    s += f'<path d="M{-w*.19:.0f} {-h*.18+24:.0f}L{w*.25:.0f} {h*.14-24:.0f}" stroke="{C["pink"]}" stroke-width="5" stroke-dasharray="8 8"/>'
    return s


def parcel(w=170):
    """택배 상자 + 테이프"""
    return box(w, C["lav"]) + f'<rect x="-10" y="{-w*.6:.0f}" width="20" height="{w*.6:.0f}" fill="{C["sky2"]}" opacity=".85"/>'


SCENES = [
    ("/mx/matematicas/regla-de-tres.html", "mx-regla-de-tres", u("mx-regla-de-tres", [
        p(papel_picado(780, 8, 0, 18), 400, 22),
        shadow(235, G, 150), p(kitchen_scale(300), 235, G), p(tortilla_stack(230, 7), 235, G - 142),
        p(ruler_notebook(200, 230), 470, 270, 1, 5),
        shadow(650, G, 80), p(fuel_pump(210), 650, G), p(droplet(20), 718, 170)], bg=2, zoom=1.08)),
    ("/mx/matematicas/sacar-porcentaje.html", "mx-sacar-porcentaje", u("mx-sacar-porcentaje", [
        p(papel_picado(780, 8, 0, 18), 400, 22),
        p(pinata(96), 400, 235, 1, 8),
        p(tag(170, 104, C["coral"]), 150, 300, 1, -14), p(tag(130, 80, C["vio2"]), 175, 180, 1, 10),
        shadow(650, G, 90), p(receipt(130, 190), 650, 300, 1, 6), p(coin_stack(4, 40, 12, 15), 560, G), p(coin(26), 735, G - 16)], bg=6, zoom=1.08)),
    ("/mx/unidades/pies-a-metros.html", "mx-pies-a-metros", u("mx-pies-a-metros", [
        p(talavera(110), 85, 95, 1, -6), p(talavera(96), 730, 80, 1, 6),
        shadow(170, G, 110), p(parcel(190), 170, G),
        shadow(620, G, 130), p(house(230, roof=C["ind"]), 620, G),
        p(measuring_cup(110), 170, G - 114),
        p(tape_measure(120), 395, 352, 1.15, 0)], bg=5, zoom=1.08)),
]
COLS = 3

ALT = {
    "/mx/matematicas/regla-de-tres.html": "Regla de tres: tortillas en una báscula de cocina, cuaderno con flechas, bomba de gasolina y papel picado",
    "/mx/matematicas/sacar-porcentaje.html": "Sacar porcentaje: piñata de estrella, etiquetas de precio, ticket de compra y monedas bajo papel picado",
    "/mx/unidades/pies-a-metros.html": "Pies a metros: cinta métrica, caja de paquetería, taza medidora, casa y azulejos de talavera",
}
