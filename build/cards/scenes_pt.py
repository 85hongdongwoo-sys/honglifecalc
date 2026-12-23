"""Portugal (/pt/) card scenes — 2026-12-24. Same rules as scenes_intl.py: no text, no digits, no faces, blue-violet palette,
no brown/green, a different scene for every card.
Portuguese props kept in this file only: azulejo tile panel (blue-and-white pattern), Lisbon tram (eléctrico) on its rail,
caravel with cross sails, red-free suspension bridge over the river (lavender towers), grilled sardine (silver-blue),
swallow (andorinha) silhouette, calçada portuguesa wave pavement, narrow tiled town houses (casario).
render: python3 /tmp/pt_work/render_pt.py [--write]   (re-reads card_images.json right before writing, adds only pt keys)"""
from lib import *
from scenes_intl import seal, cash_register, apartment
from scenes_br import key_icon
from scenes_fr import payslip
from scenes_be import door_exit, plus_sign, minus_sign
from scenes_cl import table_doc

SHEET = "/home/claude/redesign_shots/cards_sheet_pt.png"
COLS = 5
p = place
G = 392


def u(key, parts, **kw):
    return lambda: scene(key, parts, **kw)


# ---------------------------------------------------------------- Portuguese objects (no text)
def azulejo(n=3, s=46, col=None, seed=0):
    """n×n panel of blue-and-white tiles with a quatrefoil pattern; centred"""
    col = col or C["ind2"]
    W_ = n * s
    out = [f'<rect x="{-W_/2-6:.0f}" y="{-W_/2-6:.0f}" width="{W_+12:.0f}" height="{W_+12:.0f}" rx="6" fill="{C["paper"]}" stroke="{C["lav"]}" stroke-width="3"/>']
    for i in range(n):
        for j in range(n):
            x, y = -W_ / 2 + i * s, -W_ / 2 + j * s
            cx, cy = x + s / 2, y + s / 2
            r = s * .2
            out.append(f'<rect x="{x+1:.0f}" y="{y+1:.0f}" width="{s-2:.0f}" height="{s-2:.0f}" fill="{C["white"]}" stroke="{C["lav2"]}" stroke-width="1.5"/>')
            out.append(''.join(f'<circle cx="{cx+dx:.1f}" cy="{cy+dy:.1f}" r="{r:.1f}" fill="{col}" opacity=".85"/>' for dx, dy in ((r, 0), (-r, 0), (0, r), (0, -r))))
            out.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r*.55:.1f}" fill="{C["white"]}"/>')
            out.append(''.join(f'<path d="M{x+a:.0f} {y+b:.0f}l{s*.12*c:.0f} {s*.12*d:.0f}" stroke="{C["sky2"]}" stroke-width="3" stroke-linecap="round"/>'
                               for a, b, c, d in ((3, 3, 1, 1), (s - 3, 3, -1, 1), (3, s - 3, 1, -1), (s - 3, s - 3, -1, -1))))
    return ''.join(out)


def tram(w=240, col=None):
    """Lisbon tram (eléctrico): boxy car, windows, pantograph pole, wheels; bottom at y=0"""
    col = col or C["gold3"]
    h = w * .46
    win = ''.join(f'<rect x="{-w/2+14+i*(w-28)/5+4:.0f}" y="{-h+16:.0f}" width="{(w-28)/5-8:.0f}" height="{h*.32:.0f}" rx="4" fill="{C["paper"]}"/>' for i in range(5))
    return (f'<path d="M{-w/2-30:.0f} 0H{w/2+30:.0f}" stroke="{C["ink2"]}" stroke-width="4" opacity=".6"/>'
            f'<path d="M0 {-h-6:.0f}L{w*.18:.0f} {-h-58:.0f}" stroke="{C["ink2"]}" stroke-width="4"/>'
            f'<rect x="{-w/2:.0f}" y="{-h-12:.0f}" width="{w:.0f}" height="{h:.0f}" rx="14" fill="{col}"/>'
            f'<rect x="{-w/2:.0f}" y="{-h*.34-12:.0f}" width="{w:.0f}" height="{h*.34:.0f}" rx="6" fill="{C["paper2"]}"/>'
            f'<rect x="{-w/2-4:.0f}" y="{-h-18:.0f}" width="{w+8:.0f}" height="12" rx="6" fill="{C["ind2"]}"/>' + win +
            f'<circle cx="{-w*.3:.0f}" cy="-8" r="10" fill="{C["ink"]}"/><circle cx="{w*.3:.0f}" cy="-8" r="10" fill="{C["ink"]}"/>')


def caravel(w=230, col=None):
    """caravel: curved hull and two lateen/square sails with crosses; waterline at y=0"""
    col = col or C["ind2"]
    return (f'<path d="M{-w/2:.0f} {-w*.12:.0f}Q0 {w*.12:.0f} {w/2:.0f} {-w*.16:.0f}L{w*.38:.0f} 0H{-w*.36:.0f}z" fill="{col}"/>'
            f'<path d="M{-w*.08:.0f} {-w*.1:.0f}V{-w*.8:.0f}M{w*.2:.0f} {-w*.1:.0f}V{-w*.62:.0f}" stroke="{C["ink2"]}" stroke-width="5"/>'
            f'<path d="M{-w*.3:.0f} {-w*.72:.0f}Q{-w*.08:.0f} {-w*.6:.0f} {w*.08:.0f} {-w*.74:.0f}V{-w*.22:.0f}Q{-w*.1:.0f} {-w*.32:.0f} {-w*.3:.0f} {-w*.22:.0f}z" fill="{C["paper"]}"/>'
            f'<path d="M{w*.06:.0f} {-w*.56:.0f}Q{w*.2:.0f} {-w*.48:.0f} {w*.34:.0f} {-w*.56:.0f}V{-w*.2:.0f}Q{w*.2:.0f} {-w*.28:.0f} {w*.06:.0f} {-w*.2:.0f}z" fill="{C["paper"]}"/>'
            f'<path d="M{-w*.11:.0f} {-w*.56:.0f}v{w*.16:.0f}M{-w*.19:.0f} {-w*.48:.0f}h{w*.16:.0f}M{w*.2:.0f} {-w*.46:.0f}v{w*.14:.0f}M{w*.13:.0f} {-w*.39:.0f}h{w*.14:.0f}" stroke="{C["coral2"]}" stroke-width="7"/>'
            f'<path d="M{-w*.08:.0f} {-w*.8:.0f}l{w*.1:.0f} {w*.03:.0f}l{-w*.1:.0f} {w*.03:.0f}z" fill="{C["vio2"]}"/>')


def waves(w=700, col=None, n=3):
    col = col or C["sky"]
    return ''.join(f'<path d="M{-w/2:.0f} {i*16:.0f}' + ''.join(f'q{w/24:.0f} -12 {w/12:.0f} 0' for _ in range(12)) +
                   f'" fill="none" stroke="{col}" stroke-width="5" opacity="{.8-i*.2:.2f}" stroke-linecap="round"/>' for i in range(n))


def bridge(w=620, col=None):
    """suspension bridge over the river: two towers, main cable, deck; deck at y=0"""
    col = col or C["lav"]
    t1, t2 = -w * .28, w * .28
    hgt = w * .3
    hang = ''.join(f'<path d="M{x:.0f} 0V{-(hgt*.85)*((abs(x)/(w*.28))**2 if abs(x) <= w*.28 else 1)-6:.0f}" stroke="{col}" stroke-width="2"/>'
                   for x in [t1 + (t2 - t1) * k / 12 for k in range(1, 12)])
    return (f'<rect x="{-w/2:.0f}" y="-6" width="{w:.0f}" height="14" rx="3" fill="{C["ind2"]}"/>'
            f'<path d="M{-w/2:.0f} {-hgt*.3:.0f}Q{t1-30:.0f} {-hgt*.6:.0f} {t1:.0f} {-hgt:.0f}Q0 {-hgt*.05:.0f} {t2:.0f} {-hgt:.0f}Q{t2+30:.0f} {-hgt*.6:.0f} {w/2:.0f} {-hgt*.3:.0f}" fill="none" stroke="{col}" stroke-width="5"/>'
            + hang +
            ''.join(f'<rect x="{x-9:.0f}" y="{-hgt-14:.0f}" width="18" height="{hgt+60:.0f}" rx="4" fill="{C["vio2"]}"/>'
                    f'<rect x="{x-14:.0f}" y="{-hgt*.55:.0f}" width="28" height="8" fill="{C["ind"]}"/>' for x in (t1, t2)))


def sardine(l=170, col=None, rot=0):
    """sardine: slim silver-blue fish with a forked tail, stripes, round dot eye-less marking"""
    col = col or C["sky2"]
    h = l * .22
    return (f'<g transform="rotate({rot})">'
            f'<path d="M{-l/2:.0f} 0Q{-l*.1:.0f} {-h:.0f} {l*.36:.0f} {-h*.25:.0f}L{l/2:.0f} {-h*.7:.0f}L{l*.44:.0f} 0L{l/2:.0f} {h*.7:.0f}L{l*.36:.0f} {h*.25:.0f}Q{-l*.1:.0f} {h:.0f} {-l/2:.0f} 0z" fill="{col}"/>'
            f'<path d="M{-l*.4:.0f} {-h*.15:.0f}Q{-l*.05:.0f} {-h*.6:.0f} {l*.32:.0f} {-h*.1:.0f}" fill="none" stroke="{C["lav2"]}" stroke-width="4"/>'
            f'<path d="M{-l*.3:.0f} {h*.3:.0f}Q0 {h*.5:.0f} {l*.28:.0f} {h*.15:.0f}" fill="none" stroke="{C["white"]}" stroke-width="3" opacity=".6"/>'
            + ''.join(f'<path d="M{x:.0f} {-h*.45:.0f}l6 {h*.35:.0f}" stroke="{C["ind"]}" stroke-width="3" opacity=".5"/>' for x in (-l * .1, l * .02, l * .14)) +
            '</g>')


def swallow(s=70, col=None, rot=-10):
    """swallow (andorinha) silhouette in flight with a forked tail"""
    col = col or C["ink2"]
    return (f'<g transform="rotate({rot}) scale({s/70:.2f})">'
            f'<path d="M0 0Q-30 -30 -70 -24Q-40 -8 -18 6Q-30 22 -58 40Q-22 30 0 14Q22 30 58 40Q30 22 18 6Q40 -8 70 -24Q30 -30 0 0z" fill="{col}"/>'
            f'<ellipse cx="0" cy="2" rx="9" ry="14" fill="{C["paper"]}" opacity=".8"/></g>')


def calcada(w=700, h=40):
    """calçada portuguesa: wavy two-tone pavement band; top at y=0"""
    out = [f'<rect x="{-w/2:.0f}" y="0" width="{w:.0f}" height="{h:.0f}" fill="{C["paper"]}"/>']
    out.append(f'<path d="M{-w/2:.0f} {h*.5:.0f}' + ''.join(f'q{w/28:.0f} {-h*.45:.0f} {w/14:.0f} 0q{w/28:.0f} {h*.45:.0f} {w/14:.0f} 0' for _ in range(7)) +
               f'" fill="none" stroke="{C["ind2"]}" stroke-width="{h*.28:.0f}" opacity=".75"/>')
    return ''.join(out)


def casario(w=520, seed=2):
    """row of narrow tiled town houses with tall windows and wrought-iron balconies; bottom at y=0"""
    rng = random.Random(seed)
    cols = [C["sky"], C["pink"], C["lilac"], C["gold3"], C["lav"], C["sky2"], C["coral"]]
    out = []
    n = 6
    bw = w / n
    for i in range(n):
        x = -w / 2 + i * bw
        hh = rng.uniform(150, 210)
        c = cols[(i + seed) % len(cols)]
        out.append(f'<rect x="{x:.0f}" y="{-hh:.0f}" width="{bw-2:.0f}" height="{hh:.0f}" fill="{c}"/>'
                   f'<path d="M{x-2:.0f} {-hh:.0f}H{x+bw:.0f}" stroke="{C["ind2"]}" stroke-width="6"/>')
        for r in range(3):
            y = -hh + 22 + r * 52
            if y > -30:
                continue
            out.append(f'<rect x="{x+bw*.28:.0f}" y="{y:.0f}" width="{bw*.42:.0f}" height="30" rx="3" fill="{C["paper"]}" opacity=".9"/>'
                       f'<path d="M{x+bw*.22:.0f} {y+32:.0f}h{bw*.54:.0f}" stroke="{C["ink2"]}" stroke-width="3"/>')
        out.append(f'<rect x="{x+bw*.33:.0f}" y="-34" width="{bw*.32:.0f}" height="34" rx="3" fill="{C["ind"]}" opacity=".8"/>')
    return ''.join(out)


def beret_cap(w=170):
    """student cape-and-ribbon cue: folded black-violet cape (traje académico) shown as a draped cloth"""
    return (f'<path d="M{-w/2:.0f} 0Q{-w*.4:.0f} {-w*.55:.0f} 0 {-w*.62:.0f}Q{w*.4:.0f} {-w*.55:.0f} {w/2:.0f} 0Q0 {w*.12:.0f} {-w/2:.0f} 0z" fill="{C["ink2"]}"/>'
            f'<path d="M{-w*.15:.0f} {-w*.55:.0f}Q0 {-w*.3:.0f} {w*.15:.0f} {-w*.55:.0f}" fill="none" stroke="{C["lav"]}" stroke-width="5"/>')


PT = '/pt/'
EXL = '/pt/exames/exames-nacionais/'
SCENES = [
    # ---------------------------------------------------------------- Trabalho e salário
    (PT + "salario/", "pt-salario-tabelas", u("pt-salario-tabelas", [
        p(casario(420, 2), 620, G, .7),
        shadow(240, G, 100), p(table_doc(170, 210), 240, 285, 1, -5), p(arrow(90, C["coral2"], 0, 16), 360, 270),
        shadow(450, G, 80), p(wallet(150, 104, C["ind"]), 450, 335, 1, 4), p(banknote(110, 58, C["vio2"]), 445, 255, .9, 10)], bg=0)),
    (PT + "salario/simulador-salario-liquido.html", "pt-salario-liquido", u("pt-salario-liquido", [
        p(azulejo(3, 40, C["ind2"]), 650, 170, .9, 4),
        shadow(250, G, 110), p(payslip(150, 200), 250, 285, 1, -5), p(arrow(80, C["coral2"], 0, 16), 360, 280),
        shadow(470, G, 80), p(coin_stack(4), 470, 380), p(coin(22), 540, 300), p(calculator(110, 150), 630, 330, .9, 6)], bg=1)),
    (PT + "subsidio-de-natal.html", "pt-subsidio-natal", u("pt-subsidio-natal", [
        p(xmas_tree(210), 170, G), sparkle(250, 110, 14, C["gold"]),
        shadow(380, G, 100), p(envelope(170, 112, C["vio2"]), 380, 330, 1, -6), p(coin(22), 330, 250), p(coin(18), 430, 235),
        shadow(600, G, 70), p(gift(110, C["sky2"], C["coral2"]), 600, 345), p(star(18, C["gold"]), 680, 160)], bg=6)),
    (PT + "salario-minimo-2027.html", "pt-salario-minimo", u("pt-salario-minimo", [
        p(calcada(780, 34), 400, 404),
        shadow(250, G, 90), p(coin_stack(3), 230, 370), p(coin_stack(5), 300, 370),
        p(stairs(4, 190, 115, C["lav"], down=False), 470, G), p(seal(28), 470, 222),
        shadow(640, G, 50), p(calendar(130, 130, mark=(0, 0), band=C["vio2"]), 640, 280, 1, 6)], bg=2, ground=False)),
    (PT + "salario/1450-euros-brutos-liquido.html", "pt-salario-exemplo", u("pt-salario-exemplo", [
        p(swallow(60, C["ind2"], -12), 620, 120), p(swallow(44, C["vio2"], 8), 690, 175),
        shadow(280, G, 100), p(banknote(160, 84, C["ind2"]), 260, 300, 1, -8), p(banknote(160, 84, C["vio2"]), 290, 330, 1, 4),
        shadow(500, G, 80), p(wallet(150, 104, C["ind"]), 500, 340)], bg=3)),
    (PT + "subsidio-de-natal/subsidio-de-natal-2000-euros.html", "pt-natal-2000", u("pt-natal-2000", [
        p(azulejo(2, 44, C["vio2"]), 160, 150, .9),
        shadow(380, G, 110), p(gift(130, C["vio2"], C["gold"]), 360, 340), p(gift(90, C["sky2"], C["coral2"]), 470, 360),
        shadow(620, G, 60), p(receipt(100, 150), 620, 310, 1, 8), sparkle(560, 140, 12, C["gold3"])], bg=4)),
    (PT + "subsidio-de-natal/subsidio-de-natal-proporcional.html", "pt-natal-proporcional", u("pt-natal-proporcional", [
        shadow(270, G, 100), p(calendar(170, 170, mark=(1, 1), marks2=((2, 1), (3, 1), (4, 1), (0, 2), (1, 2)), band=C["ind2"]), 270, 285, 1, -4),
        p(pie(80, (.6, .4), (C["vio2"], C["lav2"])), 500, 260), shadow(500, G, 70),
        p(envelope(120, 80, C["sky2"]), 650, 340, 1, 8)], bg=5)),
    # ---------------------------------------------------------------- Impostos
    (PT + "simulador-irs-2026.html", "pt-irs", u("pt-irs", [
        shadow(250, G, 100), p(doc(150, 200, 5, accent=C["ind"], check=True), 250, 285, 1, -5),
        p(calculator(120, 160), 420, 320, 1, 6), shadow(420, G, 60),
        p(coin(26), 590, 240), p(arrow(80, C["coral2"], 90, 14), 590, 330), p(azulejo(2, 36, C["ind2"]), 690, 150, .8, -6)], bg=7)),
    (PT + "simulador-irs-jovem.html", "pt-irs-jovem", u("pt-irs-jovem", [
        shadow(260, G, 90), p(grad_cap(170), 260, 300), p(scroll_diploma(170), 270, 360, .8),
        shadow(480, G, 80), p(shield(150, C["vio2"]), 480, 320), p(coin(20), 600, 230), p(coin(16), 640, 200),
        p(swallow(50, C["ind2"], -8), 670, 120)], bg=2)),
    (PT + "simulador-iva.html", "pt-iva", u("pt-iva", [
        shadow(280, G, 130), p(cash_register(210), 280, G), p(tag(120, 78, C["vio2"]), 460, 195, 1, 14),
        p(receipt(100, 150), 610, 300, 1, -8), shadow(610, G, 50), plus_sign(450, 330, 18), minus_sign(510, 330, 18)], bg=4)),
    (PT + "simulador-imt.html", "pt-imt", u("pt-imt", [
        p(casario(360, 5), 620, G, .75),
        shadow(250, G, 110), p(house(170, roof=C["vio"]), 250, G), p(key_icon(), 380, 205, .8, 25),
        p(doc(110, 140, 4, accent=C["coral2"]), 420, 320, 1, 8), p(seal(26), 450, 360)], bg=0)),
    (PT + "imt/imt-jovem-2026-isencao.html", "pt-imt-jovem", u("pt-imt-jovem", [
        shadow(260, G, 100), p(apartment(120, 200), 260, G), p(key_icon(), 360, 220, .8, -20),
        shadow(500, G, 80), p(shield(140, C["ind2"]), 500, 320), p(star(16, C["gold"]), 600, 180), p(star(12, C["gold3"]), 640, 220)], bg=5)),
    # ---------------------------------------------------------------- Apoios
    (PT + "benefits/", "pt-apoios", u("pt-apoios", [
        p(azulejo(3, 38, C["sky2"]), 150, 175, .9, -4),
        shadow(380, G, 140), p(family(C["vio2"]), 380, G), p(heart(30, C["coral"]), 540, 185),
        shadow(620, G, 70), p(doc(110, 140, 4, accent=C["ind"]), 620, 320, 1, 6), p(seal(24), 650, 362)], bg=6)),
    (PT + "desemprego/", "pt-desemprego", u("pt-desemprego", [
        shadow(240, G, 90), p(door_exit(120, 200), 240, G),
        shadow(420, G, 90), p(briefcase(150, 106, C["ind2"]), 420, 345), p(umbrella(90, C["vio2"]), 560, 250),
        p(calendar(120, 120, mark=(2, 1), band=C["ind2"]), 660, 330, .9, 5)], bg=1)),
    (PT + "simulador-subsidio-parental.html", "pt-parental", u("pt-parental", [
        p(moon(36, C["lav"]), 660, 100), sparkle(590, 80, 10, C["gold3"]),
        shadow(300, G, 120), p(heart(70, C["pink"]), 300, 260), p(heart(36, C["coral2"]), 400, 330),
        shadow(560, G, 80), p(calendar(140, 140, mark=(1, 0), marks2=((2, 0), (3, 0), (4, 0)), band=C["vio2"]), 560, 290, 1, -4)], bg=6)),
    # ---------------------------------------------------------------- Casa
    (PT + "simulador-credito-habitacao.html", "pt-credito-habitacao", u("pt-credito-habitacao", [
        p(bridge(700), 400, 190, .9), p(waves(760, C["sky"], 2), 400, 215),
        shadow(250, G, 100), p(house(160, roof=C["vio"]), 250, G), shadow(500, G, 90), p(bank(150), 500, G),
        p(coin(20), 600, 300), p(chart_card(130, 90, "line", "up", C["ind2"]), 660, 340, .9, 6)], bg=3)),
    (PT + "credito-habitacao/taxa-de-esforco-credito-habitacao.html", "pt-taxa-esforco", u("pt-taxa-esforco", [
        shadow(260, G, 110), p(scales(210, -10, 140), 260, G), shadow(500, G, 80), p(house(140, roof=C["ind2"]), 500, G),
        p(wallet(120, 84, C["vio2"]), 640, 340, 1, 6)], bg=2)),
    (PT + "credito-habitacao/euribor-subida-prestacao.html", "pt-euribor", u("pt-euribor", [
        shadow(260, G, 100), p(chart_card(220, 160, "line", "up", C["coral2"]), 260, 290, 1, -4),
        p(arrow(110, C["coral2"], -55, 18), 430, 230), shadow(560, G, 80), p(house(150, roof=C["vio"]), 560, G),
        p(azulejo(2, 34, C["ind2"]), 690, 150, .8, 6)], bg=7)),
    (PT + "simulador-imi.html", "pt-imi", u("pt-imi", [
        p(casario(520, 3), 400, G, .85),
        shadow(620, G, 70), p(receipt(100, 150), 640, 300, 1, 8), p(calendar(110, 110, mark=(4, 0), band=C["ind2"]), 160, 160, .9, -6)], bg=4)),
    (PT + "imi/prestacoes-imi-datas-pagamento.html", "pt-imi-prestacoes", u("pt-imi-prestacoes", [
        shadow(250, G, 110), p(calendar(170, 170, mark=(4, 1), marks2=((3, 3),), band=C["vio2"]), 250, 285, 1, -4),
        shadow(480, G, 80), p(house(140, roof=C["ind"]), 480, G), p(envelope(120, 80, C["sky2"]), 640, 330, 1, 6)], bg=1)),
    # ---------------------------------------------------------------- Poupança
    (PT + "simulador-deposito-a-prazo.html", "pt-deposito-prazo", u("pt-deposito-prazo", [
        shadow(250, G, 100), p(bank(180), 250, G), p(hourglass(130, C["ind2"]), 430, 310), shadow(430, G, 50),
        p(jar(130, C["vio2"], .6), 590, G), p(coin(20), 590, 230), p(coin(16), 630, 205)], bg=0)),
    (PT + "deposito-a-prazo/englobamento-juros-irs.html", "pt-englobamento", u("pt-englobamento", [
        shadow(260, G, 100), p(doc(140, 190, 5, accent=C["vio2"]), 260, 285, 1, -6), plus_sign(355, 200, 20, C["coral2"]),
        p(coin_stack(4), 430, 380), shadow(430, G, 60), shadow(610, G, 70), p(calculator(120, 160), 610, 315, 1, 6)], bg=5)),
    (PT + "deposito-a-prazo/tanb-tanl-diferenca.html", "pt-tanb-tanl", u("pt-tanb-tanl", [
        shadow(260, G, 90), p(jar(140, C["ind2"], .7), 260, G), shadow(440, G, 90), p(jar(140, C["vio2"], .5), 440, G),
        p(magnifier(50), 560, 240, 1, 20), p(coin(18), 650, 330)], bg=3)),
    (PT + "calculadora-juros-compostos.html", "pt-juros-compostos", u("pt-juros-compostos", [
        p(coin_tree(240), 290, G), p(chart_card(180, 130, "line", "up", C["ind2"]), 540, 290, 1, 5), shadow(540, G, 70),
        p(coin(22), 655, 170), sparkle(190, 140, 14, C["gold"])], bg=2)),
    (PT + "calculadora-objetivo-de-poupanca.html", "pt-objetivo-poupanca", u("pt-objetivo-poupanca", [
        p(caravel(250, C["ind2"]), 260, 345), p(waves(420, C["sky"], 3), 260, 360),
        p(target(80), 520, 240), p(dart(110), 560, 210, .9, -30), shadow(600, G, 70), p(jar(110, C["vio2"], .5), 640, G)], bg=6, ground=False)),
    (PT + "calculadora-fundo-de-emergencia.html", "pt-fundo-emergencia", u("pt-fundo-emergencia", [
        p(cloud(170, C["lav"]), 320, 125), p(droplet(10), 280, 195), p(droplet(11), 340, 215), p(droplet(9), 390, 190),
        shadow(320, G, 120), p(umbrella(110, C["vio2"]), 320, 300), p(jar(110, C["ind2"], .7), 320, G, .8),
        shadow(570, G, 70), p(lifebuoy(70), 570, 320)], bg=7)),
    (PT + "calculadora-poupanca-reforma.html", "pt-reforma", u("pt-reforma", [
        p(sun(36), 690, 100), p(swallow(46, C["ind2"], -10), 560, 110),
        shadow(250, G, 100), p(beach_chair(), 250, G), p(parasol(130), 330, G),
        shadow(540, G, 80), p(hourglass(150, C["ind2"]), 540, 310), p(coin(18), 640, 300)], bg=1)),
    # ---------------------------------------------------------------- Dívidas e orçamento
    (PT + "calculadora-pagar-dividas.html", "pt-pagar-dividas", u("pt-pagar-dividas", [
        shadow(280, G, 110), p(credit_card(180, 114, C["ind"]), 280, 300, 1, -12), p(chain(4, C["lav"]), 450, 240, 1, 10),
        p(scissors(1.1), 460, 330, 1, 20), shadow(620, G, 70), p(calendar(130, 130, mark=(0, 0), marks2=((1, 0), (2, 0)), band=C["vio2"]), 620, 300, 1, 5)], bg=4)),
    (PT + "orcamento-familiar-50-30-20.html", "pt-orcamento", u("pt-orcamento", [
        p(pie(100, (.5, .3, .2), (C["ind"], C["vio2"], C["lav"])), 280, 255), shadow(280, G, 100),
        p(envelope(110, 74, C["ind"]), 480, 330, 1, -6), p(envelope(110, 74, C["vio2"]), 560, 300, 1, 4), p(envelope(110, 74, C["lav"]), 640, 340, 1, 8)], bg=0)),
    (PT + "calculadora-inflacao.html", "pt-inflacao", u("pt-inflacao", [
        shadow(280, G, 130), p(cart(210), 280, G - 4), p(sardine(120, C["sky2"], -10), 290, 250, .8),
        p(balloon(42, C["vio2"]), 470, 160), p(balloon(32, C["lav"]), 530, 205),
        p(receipt(90, 140), 650, 320, .9, 8), shadow(650, G, 60)], bg=5)),
    # ---------------------------------------------------------------- Recibos verdes
    (PT + "simulador-recibos-verdes.html", "pt-recibos-verdes", u("pt-recibos-verdes", [
        shadow(240, G, 90), p(receipt(130, 190, C["paper"]), 240, 290, 1, -6), p(pen(160), 300, 300, .8, -30),
        shadow(450, G, 90), p(briefcase(150, 106, C["vio2"]), 450, 345), p(calculator(110, 150), 620, 320, .9, 6), shadow(620, G, 50)], bg=2)),
    (PT + "recibos-verdes/retencao-na-fonte-recibos-verdes.html", "pt-retencao-fonte", u("pt-retencao-fonte", [
        shadow(260, G, 90), p(receipt(120, 180), 260, 290, 1, 5), p(arrow(90, C["coral2"], 0, 14), 380, 280),
        p(jar(120, C["ind2"], .4), 500, G), shadow(500, G, 60), p(seal(26), 640, 260)], bg=3)),
    (PT + "recibos-verdes/iva-recibos-verdes-isencao-15000-euros.html", "pt-iva-isencao", u("pt-iva-isencao", [
        shadow(270, G, 100), p(tag(130, 84, C["ind2"]), 270, 280, 1, -12), p(shield(120, C["vio2"]), 450, 320), shadow(450, G, 60),
        p(stairs(3, 150, 90, C["lav"], down=False), 630, G)], bg=6)),
    (PT + "recibos-verdes/seguranca-social-recibos-verdes-2026.html", "pt-seg-social-rv", u("pt-seg-social-rv", [
        shadow(260, G, 100), p(umbrella(100, C["ind2"]), 260, 300), shadow(460, G, 80),
        p(calendar(130, 130, mark=(0, 0), marks2=((0, 1), (0, 2), (0, 3)), band=C["vio2"]), 460, 290, 1, -4),
        p(coin_stack(3), 620, 380), shadow(620, G, 50)], bg=7)),
    # ---------------------------------------------------------------- Dia a dia
    (PT + "calculadora-dias-entre-datas.html", "pt-dias-entre-datas", u("pt-dias-entre-datas", [
        shadow(240, G, 80), p(calendar(140, 140, mark=(1, 1), band=C["ind2"]), 230, 290, 1, -6),
        p(tram(220), 440, 360, .8), shadow(640, G, 80), p(calendar(140, 140, mark=(4, 3), band=C["vio2"]), 650, 290, 1, 6)], bg=1)),
    (PT + "calculadora-consumo-eletrico.html", "pt-consumo-eletrico", u("pt-consumo-eletrico", [
        shadow(250, G, 90), p(washing_machine(150), 250, G), p(bulb(150), 430, 280), shadow(430, G, 50),
        p(meter(70), 600, 290), shadow(600, G, 60), p(bolt(70, C["gold"]), 690, 180)], bg=4)),
    (PT + "calculadora-gasto-combustivel.html", "pt-combustivel", u("pt-combustivel", [
        p(bridge(620, C["lav2"]), 400, 300, .7), p(road(760), 400, 400), p(fuel_pump(170), 200, 372), p(car(220, C["vio2"]), 470, 345)], bg=3, ground=False)),
    # ---------------------------------------------------------------- Exames e acesso
    (PT + "calculadora-media-secundario.html", "pt-media-secundario", u("pt-media-secundario", [
        shadow(260, G, 100), p(books(180), 260, G), p(grad_cap(150), 265, 250, .9, -6),
        shadow(500, G, 80), p(clipboard(140, 180), 500, 290, 1, 5), p(star(18, C["gold"]), 640, 170)], bg=0)),
    (PT + "calculadora-nota-de-candidatura.html", "pt-nota-candidatura", u("pt-nota-candidatura", [
        p(azulejo(3, 36, C["ind2"]), 150, 170, .85, 5),
        shadow(380, G, 100), p(grad_cap(170), 380, 290), p(scroll_diploma(170), 390, 360, .8),
        shadow(610, G, 80), p(books(150), 610, G)], bg=5)),
    (PT + "calculadora-nota-exame-necessaria.html", "pt-nota-exame", u("pt-nota-exame", [
        shadow(260, G, 100), p(exam_sheet(150, 200), 260, 285, 1, -5), p(target(70), 450, 250),
        p(dart(100), 485, 225, .9, -30), shadow(600, G, 70), p(stopwatch(55), 610, 300)], bg=2)),
    ("exam:pt/exames-nacionais", "pt-exames-nacionais", u("pt-exames-nacionais", [
        p(azulejo(2, 40, C["ind2"]), 680, 150, .9, 6),
        shadow(300, G, 110), p(answer_card(170, 210), 300, 280, 1, -4), p(pencil(160), 310, 290, .8, 35),
        shadow(530, G, 90), p(books(170), 530, G), p(grad_cap(140), 535, 255, .9, 6)], bg=1)),
    (EXL + "2026.html", "pt-exame-2026", u("pt-exame-2026", [
        p(tram(200, C["gold3"]), 640, 380, .7),
        shadow(280, G, 110), p(answer_card(160, 200, 5), 280, 285, 1, 4), p(lined_paper(160, 190), 440, 290, .9, -6), shadow(440, G, 70)], bg=4)),
    (EXL + "2025.html", "pt-exame-2025", u("pt-exame-2025", [
        p(caravel(170, C["vio2"]), 650, 300), p(waves(260, C["sky"], 2), 650, 310),
        shadow(280, G, 110), p(exam_sheet(160, 210), 280, 280, 1, -5), p(pen(160), 400, 300, .8, -30)], bg=6)),
    (EXL + "2024.html", "pt-exame-2024", u("pt-exame-2024", [
        shadow(260, G, 110), p(lined_paper(200, 230), 260, 280, 1, -4), p(magnifier(48), 360, 230, 1, 20),
        shadow(520, G, 100), p(books(170), 520, G), p(swallow(48, C["ind2"], -6), 670, 140)], bg=0)),
    (EXL + "2022.html", "pt-exame-2022", u("pt-exame-2022", [
        p(azulejo(3, 34, C["sky2"]), 650, 180, .85, -5),
        shadow(300, G, 110), p(answer_card(160, 200, 8), 300, 285, 1, -6), p(pen(170), 330, 300, .8, -35),
        p(hourglass(110, C["vio2"]), 480, 320, .8), shadow(480, G, 50)], bg=3)),
    (EXL + "2019.html", "pt-exame-2019", u("pt-exame-2019", [
        p(calcada(780, 34), 400, 404),
        shadow(280, G, 100), p(clipboard(150, 200), 280, 285, 1, 4), p(ink_pot(), 450, 360), p(pen(150), 500, 300, .8, -40),
        p(star(16, C["gold"]), 650, 170)], bg=7, ground=False)),
    (EXL + "2018.html", "pt-exame-2018", u("pt-exame-2018", [
        p(sardine(150, C["sky2"], -8), 650, 160, .9),
        shadow(280, G, 110), p(exam_sheet(150, 200), 280, 285, 1, 6), p(stopwatch(55), 450, 300), shadow(450, G, 50),
        p(books(140), 600, G)], bg=5)),
]
