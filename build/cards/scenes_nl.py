"""Nederland (/nl/) card scenes — 2026-12-23. Same rules as scenes_intl.py: no text, no numbers, no faces,
blue-violet palette, no brown/green, a different scene for every card.
Dutch props (only in this file): windmill, canal houses, bicycle.
usage: python3 /tmp/nl_work/render_nl.py  (card_images.json is shared — re-read right before writing)"""
from lib import *
from scenes_br import key_icon
from scenes_intl import laptop, seal, basket, apartment, cup, stroller
from scenes_de import charger, badge

SHEET = "/home/claude/redesign_shots/cards_sheet_nl.png"
COLS = 6
p = place
G = 392


def u(key, parts, **kw):
    return lambda: scene(key, parts, **kw)


def windmill(h=230, col=None, blade=None):
    """Dutch windmill: tapered tower, cap, four lattice sails"""
    col = col or C["lav2"]; blade = blade or C["paper"]
    t = h * .62
    sails = ''.join(
        f'<g transform="rotate({a})"><rect x="-6" y="{-h*.5:.0f}" width="12" height="{h*.5:.0f}" fill="{C["ink2"]}"/>'
        f'<rect x="6" y="{-h*.48:.0f}" width="{h*.13:.0f}" height="{h*.36:.0f}" rx="3" fill="{blade}" stroke="{C["ink2"]}" stroke-width="3"/></g>'
        for a in (20, 110, 200, 290))
    return (f'<path d="M{-h*.2:.0f} 0L{-h*.12:.0f} {-t:.0f}H{h*.12:.0f}L{h*.2:.0f} 0z" fill="{col}"/>'
            f'<rect x="{-h*.07:.0f}" y="{-h*.2:.0f}" width="{h*.14:.0f}" height="{h*.2:.0f}" rx="{h*.07:.0f}" fill="{C["ind2"]}"/>'
            f'<circle cx="0" cy="{-t*.6:.0f}" r="{h*.04:.0f}" fill="{C["sky"]}"/>'
            f'<path d="M{-h*.15:.0f} {-t:.0f}Q0 {-t-h*.14:.0f} {h*.15:.0f} {-t:.0f}z" fill="{C["vio"]}"/>'
            f'<g transform="translate(0 {-t-h*.04:.0f})">{sails}<circle r="{h*.04:.0f}" fill="{C["ink"]}"/></g>')


def canal_houses(n=3, w=70, seed=2):
    """row of narrow gabled canal houses with stepped/bell tops"""
    import random
    r = random.Random(seed)
    cols = [C["lav"], C["lav2"], C["ind2"], C["vio2"], C["sky2"]]
    out = []
    x0 = -n * w / 2
    for i in range(n):
        x = x0 + i * w
        hh = r.choice([170, 190, 210])
        col = cols[(i + seed) % len(cols)]
        out.append(f'<rect x="{x+3:.0f}" y="{-hh}" width="{w-6}" height="{hh}" fill="{col}"/>')
        if i % 2 == 0:  # bell gable
            out.append(f'<path d="M{x+3:.0f} {-hh}Q{x+w/2:.0f} {-hh-60} {x+w-3:.0f} {-hh}z" fill="{col}"/>')
        else:  # stepped gable
            out.append(f'<path d="M{x+3:.0f} {-hh}v-14h12v-14h12v-14h{w-54:.0f}v14h12v14h12v14z" fill="{col}"/>')
        for k in range(3):
            for j in range(2):
                out.append(f'<rect x="{x+12+j*(w/2-6):.0f}" y="{-hh+20+k*48}" width="{w/2-18:.0f}" height="30" rx="3" fill="{C["paper"]}" opacity=".9"/>')
        out.append(f'<rect x="{x+w/2-11:.0f}" y="-40" width="22" height="40" rx="4" fill="{C["ink2"]}"/>')
    return ''.join(out)


def bicycle(w=200, col=None):
    col = col or C["ind"]
    r = w * .22
    return (f'<circle cx="{-w*.3:.0f}" cy="{-r:.0f}" r="{r:.0f}" fill="none" stroke="{C["ink"]}" stroke-width="9"/>'
            f'<circle cx="{w*.3:.0f}" cy="{-r:.0f}" r="{r:.0f}" fill="none" stroke="{C["ink"]}" stroke-width="9"/>'
            f'<path d="M{-w*.3:.0f} {-r:.0f}L{-w*.05:.0f} {-r-w*.28:.0f}H{w*.2:.0f}L{w*.3:.0f} {-r:.0f}M{-w*.05:.0f} {-r-w*.28:.0f}L{w*.02:.0f} {-r:.0f}L{w*.2:.0f} {-r-w*.28:.0f}M{-w*.3:.0f} {-r:.0f}H{w*.02:.0f}" '
            f'fill="none" stroke="{col}" stroke-width="10" stroke-linejoin="round" stroke-linecap="round"/>'
            f'<path d="M{-w*.1:.0f} {-r-w*.34:.0f}h{w*.12:.0f}" stroke="{C["ink"]}" stroke-width="12" stroke-linecap="round"/>'
            f'<path d="M{w*.2:.0f} {-r-w*.28:.0f}l{-w*.02:.0f} {-w*.08:.0f}h{w*.1:.0f}" fill="none" stroke="{C["ink"]}" stroke-width="9" stroke-linecap="round"/>'
            f'<rect x="{w*.16:.0f}" y="{-r-w*.26:.0f}" width="{w*.16:.0f}" height="{w*.1:.0f}" rx="4" fill="{C["vio2"]}"/>')


def canal(w=600):
    """water band with ripples (backdrop)"""
    return (f'<rect x="{-w/2}" y="0" width="{w}" height="26" rx="13" fill="{C["sky"]}" opacity=".55"/>'
            f'<path d="M{-w*.35:.0f} 13h60M{-w*.05:.0f} 13h80M{w*.22:.0f} 13h50" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".8"/>')


def plus_sign(x, y, s=22, col=None):
    col = col or C["coral2"]
    return f'<path d="M{x - s} {y}h{2 * s}M{x} {y - s}v{2 * s}" stroke="{col}" stroke-width="12" stroke-linecap="round"/>'


def minus_sign(x, y, s=22, col=None):
    col = col or C["sky2"]
    return f'<path d="M{x - s} {y}h{2 * s}" stroke="{col}" stroke-width="12" stroke-linecap="round"/>'


def check_mark(x, y, s=30, col=None):
    col = col or C["ind"]
    return f'<path d="M{x-s} {y}l{s*.7:.0f} {s*.7:.0f}l{s*1.3:.0f} {-s*1.4:.0f}" fill="none" stroke="{col}" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"/>'


def cross_mark(x, y, s=24, col=None):
    col = col or C["coral2"]
    return f'<path d="M{x-s} {y-s}l{2*s} {2*s}M{x+s} {y-s}l{-2*s} {2*s}" stroke="{col}" stroke-width="13" stroke-linecap="round"/>'


def gauge_line(w=200, h=110, col=None):
    """report-card style grid of bars (grades) — no digits"""
    col = col or C["ind2"]
    hs = [.55, .8, .65, .95, .7]
    bw = w / len(hs)
    return (f'<rect x="{-w/2-14:.0f}" y="{-h-16:.0f}" width="{w+28:.0f}" height="{h+30:.0f}" rx="14" fill="{C["paper"]}"/>'
            + ''.join(f'<rect x="{-w/2+i*bw+8:.0f}" y="{-h*v:.0f}" width="{bw-16:.0f}" height="{h*v:.0f}" rx="6" fill="{col if i != 3 else C["coral"]}"/>' for i, v in enumerate(hs)))


def payslip_card():
    """small payslip with a car stripe (bijtelling) — no text"""
    return (f'<rect x="-60" y="-80" width="120" height="160" rx="12" fill="{C["paper"]}"/>'
            f'<rect x="-44" y="-62" width="88" height="14" rx="7" fill="{C["lav"]}"/>'
            f'<rect x="-44" y="-38" width="60" height="10" rx="5" fill="{C["lav2"]}"/>'
            f'<rect x="-44" y="-20" width="74" height="10" rx="5" fill="{C["lav2"]}"/>'
            f'<rect x="-44" y="8" width="88" height="34" rx="8" fill="{C["coral"]}" opacity=".85"/>'
            f'<rect x="-44" y="52" width="50" height="10" rx="5" fill="{C["ind2"]}"/>')


def cash_register_nl():
    """shop till with drawer — no digits"""
    return (f'<rect x="-100" y="-70" width="200" height="70" rx="12" fill="{C["ind2"]}"/>'
            f'<rect x="-80" y="-140" width="120" height="70" rx="10" fill="{C["lav"]}"/>'
            f'<rect x="-66" y="-128" width="92" height="30" rx="6" fill="{C["sky"]}"/>'
            f'<rect x="60" y="-110" width="30" height="40" rx="6" fill="{C["vio"]}"/>'
            f'<rect x="-80" y="-44" width="160" height="22" rx="6" fill="{C["paper"]}" opacity=".85"/>')


SCENES = [
    # ---------------------------------------------------------------- Werk & salaris
    ("/nl/salaris/bruto-netto-berekenen.html", "nl-bruto-netto", u("nl-bruto-netto", [
        p(canal_houses(4, 66, 1), 400, G, .8), shadow(260, G, 100), p(receipt(130, 200), 260, 300, 1, -6),
        shadow(520, G, 100), p(wallet(170, 116, C["vio"]), 520, 340), p(banknote(110, 58, C["ind2"]), 540, 240, .9, -12),
        p(coin(24), 650, 220)], bg=0)),
    ("/nl/salaris/", "nl-salaris-tabellen", u("nl-salaris-tabellen", [
        shadow(300, G, 120), p(clipboard(170, 220), 290, 280, 1, -4), p(chart_card(190, 130, "bars"), 500, 250, 1, 6),
        p(coin_stack(4, 36, 11, 14), 640, G), p(banknote(96, 50, C["vio2"]), 160, 330, 1, -14)], bg=2)),
    ("/nl/transitievergoeding-berekenen.html", "nl-transitievergoeding", u("nl-transitievergoeding", [
        shadow(280, G, 110), p(box(170, C["vio2"]), 280, G), p(cup(70), 250, 250), p(doc(70, 90, 3), 320, 240, .9, 10),
        p(stairs(4, 200, 130, down=False), 520, G), p(coin(26), 460, 230), p(coin(24), 540, 190), p(coin(22), 610, 150)], bg=1)),
    ("/nl/transitievergoeding/transitievergoeding-belasting-netto.html", "nl-transitie-netto", u("nl-transitie-netto", [
        shadow(290, G, 110), p(envelope(170, 110, C["lav"]), 290, 320, 1, -4), p(banknote(110, 56), 290, 250, .9, 8),
        p(scissors(), 470, 230, .7, 25), p(coin_stack(3, 36, 11, 14), 600, G), p(receipt(80, 120), 610, 260, 1, 10)], bg=4)),
    ("/nl/transitievergoeding/maximale-transitievergoeding-2026.html", "nl-transitie-max", u("nl-transitie-max", [
        shadow(330, G, 140), p(coin_stack(7, 40, 12, 15), 300, G), p(coin_stack(5, 40, 12, 15), 390, G), p(coin_stack(3, 40, 12, 15), 480, G),
        p(arrow(130, C["ind"], -90, 20), 600, 330), p(crown(100), 300, 220)], bg=6)),
    ("/nl/transitievergoeding/transitievergoeding-na-2-jaar-ziekte.html", "nl-transitie-ziekte", u("nl-transitie-ziekte", [
        shadow(290, G, 120), p(calendar(150, 150, mark=(0, 0), marks2=((1, 0), (2, 0), (3, 0), (0, 1), (1, 1))), 280, 290, 1, -5),
        p(heart(36, C["pink"]), 470, 200), p(pulse_line(200), 500, 280), p(envelope(130, 84), 560, 350, 1, 6), shadow(560, G, 70)], bg=3)),
    ("/nl/minimumloon-2027.html", "nl-minimumloon-2027", u("nl-minimumloon-2027", [
        shadow(300, G, 110), p(banknote(130, 66, C["ind2"]), 280, 330, 1, -6), p(banknote(130, 66, C["vio2"]), 300, 290, 1, 4),
        p(arrow(120, C["coral2"], -60, 20), 440, 260), p(calendar(130, 130, mark=(0, 0)), 590, 290, 1, 6), shadow(590, G, 70), sparkle(200, 150, 14, C["gold3"])], bg=5)),
    ("/nl/minimumloon-berekenen.html", "nl-minimumloon", u("nl-minimumloon", [
        shadow(280, G, 100), p(time_clock(170), 280, G), p(punch_card(110, 150), 450, 290, 1, 8),
        p(coin(26), 600, 220), p(coin(22), 640, 300), p(coin(18), 570, 330)], bg=7)),
    ("/nl/uren-berekenen.html", "nl-uren", u("nl-uren", [
        shadow(290, G, 110), p(clock(90), 290, 280), p(doc(130, 170, 6, check=True), 500, 290, 1, 6), shadow(500, G, 60),
        p(pencil(160), 640, 300, .8, -60)], bg=0)),
    # ---------------------------------------------------------------- Belastingen
    ("/nl/btw-berekenen.html", "nl-btw", u("nl-btw", [
        shadow(320, G, 130), p(basket(200), 320, G), p(tag(110, 70, C["coral"]), 520, 220, 1, -16),
        p(receipt(90, 140), 600, 310, 1, 8), plus_sign(180, 200), minus_sign(180, 260)], bg=4)),
    ("/nl/btw/kleineondernemersregeling-kor-2026.html", "nl-kor", u("nl-kor", [
        shadow(320, G, 140), p(shop(210), 320, G), p(shield(130, C["ind"]), 530, 300), shadow(530, G, 60),
        p(receipt(80, 120), 640, 250, 1, 10)], bg=2)),
    ("/nl/btw/btw-9-procent-welke-producten.html", "nl-btw-9", u("nl-btw-9", [
        shadow(320, G, 130), p(cart(210), 320, G), p(flower(40, C["pink"], C["gold"]), 300, 230), p(books(120), 560, G), p(tag(90, 58, C["sky2"]), 600, 220, 1, 14)], bg=6)),
    ("/nl/box-3-berekenen.html", "nl-box-3", u("nl-box-3", [
        shadow(320, G, 150), p(piggy(180, C["lav"]), 260, G - 6), p(chart_card(170, 120, "line"), 450, 250, 1, -4),
        p(box(110, C["vio"]), 610, G), p(coin(22), 610, 280)], bg=3)),
    ("/nl/box-3/heffingsvrij-vermogen-2026.html", "nl-heffingsvrij", u("nl-heffingsvrij", [
        shadow(320, G, 130), p(jar(170, C["lav"], .6), 280, G), p(shield(150, C["vio2"]), 470, 300), shadow(470, G, 60),
        p(coin_stack(4, 34, 10, 13), 620, G)], bg=1)),
    ("/nl/box-3/box-3-tegenbewijs-werkelijk-rendement.html", "nl-tegenbewijs", u("nl-tegenbewijs", [
        shadow(320, G, 140), p(scales(240, -10, 150), 320, G), p(doc(110, 140, 4), 560, 300, 1, 8), shadow(560, G, 50),
        p(magnifier(46), 640, 210)], bg=5)),
    ("/nl/erfbelasting-berekenen.html", "nl-erfbelasting", u("nl-erfbelasting", [
        shadow(260, G, 100), p(canal_houses(2, 80, 3), 260, G, .9), p(scroll_diploma(170), 470, 280, 1, -8),
        p(ring(32), 600, 340), p(gift(80, C["vio2"]), 660, G - 10)], bg=7)),
    ("/nl/overdrachtsbelasting-berekenen.html", "nl-overdrachtsbelasting", u("nl-overdrachtsbelasting", [
        shadow(270, G, 110), p(house(180, roof=C["ind"]), 270, G), p(key_icon(), 420, 220, 1, 20),
        p(doc(120, 160, 5, check=True), 560, 290, 1, 6), shadow(560, G, 55), p(coin(22), 660, 220)], bg=0)),
    ("/nl/overdrachtsbelasting/startersvrijstelling-2026.html", "nl-startersvrijstelling", u("nl-startersvrijstelling", [
        shadow(320, G, 140), p(apartment(150, 230), 280, G), p(key_icon(), 420, 210, 1, -15), p(balloon(40, C["pink"]), 560, 180), p(balloon(34, C["sky"]), 610, 200),
        p(box(120, C["vio2"]), 580, G)], bg=4)),
    # ---------------------------------------------------------------- Toeslagen & uitkeringen
    ("/nl/ww/", "nl-ww", u("nl-ww", [
        shadow(300, G, 110), p(umbrella(110, C["ind2"]), 300, 250), p(briefcase(130, 92, C["vio"]), 300, 360),
        p(calendar(110, 110, mark=(1, 1)), 500, 300, 1, -6), shadow(500, G, 55), p(coin_stack(3, 34, 10, 13), 630, G)], bg=6)),
    ("/nl/ww/ww-berekenen-stap-voor-stap.html", "nl-ww-stappen", u("nl-ww-stappen", [
        shadow(330, G, 150), p(stairs(4, 240, 150, down=False), 320, G), p(umbrella(70, C["vio2"]), 420, 170),
        p(calculator(110, 150), 590, 320, 1, 6), shadow(590, G, 55)], bg=2)),
    ("/nl/ww/duur-ww-2026.html", "nl-ww-duur", u("nl-ww-duur", [
        shadow(280, G, 100), p(hourglass(170), 280, 320), p(calendar(150, 150, mark=(3, 2), marks2=((0, 0), (1, 0), (2, 0))), 490, 280, 1, 5),
        shadow(490, G, 70), p(umbrella(60, C["ind2"]), 650, 220)], bg=1)),
    ("/nl/ww/netto-ww-uitkering-berekenen.html", "nl-ww-netto", u("nl-ww-netto", [
        shadow(290, G, 100), p(envelope(150, 96, C["lav"], open_=True), 290, 320), p(banknote(100, 52), 290, 250, .9, -10),
        p(umbrella(80, C["vio"]), 480, 260), p(wallet(130, 90), 600, 340), shadow(600, G, 60)], bg=3)),
    ("/nl/kinderbijslag-berekenen.html", "nl-kinderbijslag", u("nl-kinderbijslag", [
        shadow(300, G, 120), p(stroller(190), 290, G), p(calendar(120, 120, mark=(0, 0), marks2=((0, 1), (0, 2), (0, 3))), 500, 280, 1, -4),
        shadow(500, G, 60), p(coin(24), 630, 300), p(heart(26, C["coral"]), 640, 200)], bg=7)),
    ("/nl/benefits/", "nl-toeslagen", u("nl-toeslagen", [
        shadow(380, G, 170), p(family(), 300, G), p(shield(140, C["vio"]), 480, 290), p(envelope(100, 66), 610, 230, 1, 8), p(coin(22), 630, 330)], bg=5)),
    ("/nl/aow-leeftijd-berekenen.html", "nl-aow", u("nl-aow", [
        shadow(270, G, 100), p(beach_chair(), 260, G, .9), p(sun(40), 200, 120), p(bicycle(180, C["vio"]), 510, G),
        p(hourglass(100), 660, 320)], bg=0)),
    # ---------------------------------------------------------------- Wonen & hypotheek
    ("/nl/hypotheek-berekenen.html", "nl-hypotheek", u("nl-hypotheek", [
        p(canal(620), 400, G - 6), shadow(330, G, 160), p(canal_houses(3, 74, 4), 300, G - 6), p(bank(140), 540, G),
        p(calendar(80, 80, mark=(2, 1)), 660, 200, 1, 8)], bg=4)),
    ("/nl/hypotheek/annuiteit-of-lineair.html", "nl-annuiteit-lineair", u("nl-annuiteit-lineair", [
        shadow(330, G, 150), p(stairs(4, 130, 90), 170, G), p(scales(240, 6, 150), 380, G), p(house(130, roof=C["vio"]), 620, G)], bg=6)),
    ("/nl/hypotheek/hypotheekrenteaftrek-2026.html", "nl-renteaftrek", u("nl-renteaftrek", [
        shadow(280, G, 110), p(house(180, roof=C["coral2"]), 280, G), p(receipt(100, 150), 460, 290, 1, -6), minus_sign(560, 230, 26),
        p(coin_stack(4, 34, 10, 13), 630, G)], bg=2)),
    ("/nl/eigenwoningforfait-berekenen.html", "nl-eigenwoningforfait", u("nl-eigenwoningforfait", [
        shadow(300, G, 120), p(canal_houses(2, 90, 0), 280, G, .9), p(pie(60, (.75, .25), [C["ind2"], C["lav2"]]), 470, 250),
        p(doc(100, 130, 4), 600, 310, 1, 8), shadow(600, G, 50)], bg=1)),
    ("/nl/money/eigen-inbreng-huis-berekenen.html", "nl-eigen-inbreng", u("nl-eigen-inbreng", [
        shadow(300, G, 120), p(piggy(170, C["vio2"]), 280, G - 6), p(arrow(110, C["ind"], -20, 18), 420, 300), p(house(160, roof=C["ind"]), 580, G)], bg=3)),
    # ---------------------------------------------------------------- Sparen & pensioen
    ("/nl/spaardoel-berekenen.html", "nl-spaardoel", u("nl-spaardoel", [
        shadow(300, G, 140), p(mountain_flag(280), 300, G), p(jar(150, C["lav"], .45), 560, G), p(coin(22), 560, 250)], bg=5)),
    ("/nl/pensioengat-berekenen.html", "nl-pensioengat", u("nl-pensioengat", [
        shadow(320, G, 150), p(coin_stack(5, 40, 12, 15), 240, G), p(coin_stack(2, 40, 12, 15), 340, G),
        p(windmill(220), 500, G), p(sun(36), 650, 130)], bg=7)),
    ("/nl/rente-op-rente-berekenen.html", "nl-rente-op-rente", u("nl-rente-op-rente", [
        shadow(320, G, 150), p(snowball_curve(300, 170), 320, 340), p(hourglass(110), 600, 330)], bg=0)),
    ("/nl/buffer-berekenen.html", "nl-buffer", u("nl-buffer", [
        shadow(300, G, 110), p(umbrella(120, C["vio"]), 300, 230), p(jar(130, C["lav"], .6), 300, G), p(cloud(130), 520, 150),
        p(lifebuoy(60), 590, 310)], bg=2)),
    ("/nl/inflatie-berekenen.html", "nl-inflatie", u("nl-inflatie", [
        shadow(300, G, 130), p(cart(200), 290, G), p(balloon(44, C["coral"]), 480, 170), p(balloon(36, C["sky"]), 540, 210),
        p(arrow(110, C["ind"], -60, 18), 620, 300)], bg=6)),
    # ---------------------------------------------------------------- Lenen & budget
    ("/nl/lening-berekenen.html", "nl-lening", u("nl-lening", [
        shadow(300, G, 110), p(bank(170), 290, G), p(credit_card(150, 96, C["vio"]), 490, 310, 1, -10),
        p(calendar(100, 100, mark=(1, 2)), 620, 240, 1, 8), shadow(620, G, 50)], bg=1)),
    ("/nl/budget-50-30-20.html", "nl-budget", u("nl-budget", [
        shadow(320, G, 150), p(pie(95, (.5, .3, .2)), 300, 270), p(coin_stack(6, 36, 11, 14), 490, G), p(coin_stack(4, 36, 11, 14), 580, G), p(coin_stack(2, 36, 11, 14), 670, G)], bg=4)),
    # ---------------------------------------------------------------- Ondernemen & zzp
    ("/nl/zzp-belasting-berekenen.html", "nl-zzp", u("nl-zzp", [
        shadow(320, G, 140), p(laptop(220), 300, G), p(bicycle(160, C["vio2"]), 520, G), p(receipt(90, 130), 640, 260, 1, 10)], bg=3)),
    # ---------------------------------------------------------------- Auto
    ("/nl/bijtelling-auto-2026.html", "nl-bijtelling", u("nl-bijtelling", [
        shadow(320, G, 150), p(car(240, C["ind2"]), 300, G - 14), p(key_icon(), 470, 200, .9, 25), p(payslip_card(), 600, 290)], bg=5)),
    ("/nl/bijtelling-auto/bijtelling-2027-elektrische-auto.html", "nl-bijtelling-ev", u("nl-bijtelling-ev", [
        shadow(320, G, 150), p(charger(190), 220, G), p(car(240, C["vio2"]), 420, G - 14), p(calendar(90, 90, mark=(0, 0)), 640, 220, 1, 8)], bg=7)),
    ("/nl/brandstofkosten-berekenen.html", "nl-brandstofkosten", u("nl-brandstofkosten", [
        p(road(700), 400, G + 4), shadow(250, G, 80), p(fuel_pump(180), 250, G), p(car(220, C["ind"]), 470, G - 14), p(windmill(150, C["lav"]), 670, G, .9)], bg=0)),
    # ---------------------------------------------------------------- Handige tools
    ("/nl/stroomverbruik-berekenen.html", "nl-stroomverbruik", u("nl-stroomverbruik", [
        shadow(320, G, 150), p(washing_machine(150), 260, G), p(bulb(160), 430, 300), p(plug(120), 560, 260, 1, 20), p(meter(64), 640, 320)], bg=2)),
    ("/nl/dagen-tussen-datums-berekenen.html", "nl-dagen-tussen-datums", u("nl-dagen-tussen-datums", [
        shadow(270, G, 90), p(calendar(150, 150, mark=(1, 0)), 260, 300, 1, -6), p(arrow(140, C["coral2"], 0, 18), 400, 300),
        shadow(540, G, 90), p(calendar(150, 150, mark=(3, 3)), 550, 300, 1, 6)], bg=6)),
    ("/nl/hoeveel-dagen-tot-kerst.html", "nl-kerst", u("nl-kerst", [
        shadow(330, G, 150), p(xmas_tree(230), 300, G), p(gift(100, C["vio2"], C["gold"]), 470, G - 10), p(gift(80, C["coral"], C["paper"]), 570, G - 10),
        p(calendar(90, 90, mark=(3, 3)), 640, 210, 1, 8)], bg=1)),
    # ---------------------------------------------------------------- School & examens
    ("/nl/eindcijfer-berekenen.html", "nl-eindcijfer", u("nl-eindcijfer", [
        shadow(320, G, 150), p(grad_cap(190), 280, 250), p(books(200), 280, G), p(gauge_line(180, 110), 540, 330)], bg=4)),
    ("/nl/cijfer-berekenen-n-term.html", "nl-n-term", u("nl-n-term", [
        shadow(330, G, 150), p(answer_card(160, 200), 270, 300, 1, -6), p(scales(200, 8, 130), 470, G), p(pencil(150), 640, 300, .8, -50)], bg=3)),
    ("/nl/slagen-of-zakken-havo-vwo.html", "nl-slagen-zakken", u("nl-slagen-zakken", [
        shadow(320, G, 150), p(scroll_diploma(220), 300, 290, 1, -6), check_mark(520, 260, 34), cross_mark(620, 300, 22, C["lav"]),
        p(grad_cap(120), 560, 160, .9, 10)], bg=5)),
    ("/nl/gemiddeld-cijfer-berekenen.html", "nl-gemiddeld-cijfer", u("nl-gemiddeld-cijfer", [
        shadow(330, G, 150), p(gauge_line(200, 120, C["vio2"]), 250, 340), p(scales(180, -6, 120), 520, G), p(pencil(150), 690, 300, .8, -60)], bg=7)),
    ("exam:nl/centraal-examen-vwo-nederlands", "nl-exam-ce-vwo", u("nl-exam-ce-vwo", [
        shadow(320, G, 150), p(exam_sheet(170, 220), 270, 300, 1, -5), p(lined_paper(170, 200), 450, 300, 1, 5), p(pen(180), 610, 290, .8, -50),
        p(clock(46), 640, 160)], bg=0)),
    # ---------------------------------------------------------------- common
    ("/nl/bmi-berekenen.html", "nl-bmi", u("nl-bmi", [
        shadow(300, G, 120), p(scales(200, 0, 140), 250, G), p(heart(40, C["pink"]), 450, 170), p(pulse_line(160), 450, 250),
        p(bicycle(170, C["vio2"]), 610, G)], bg=2)),
    ("/nl/pregnancy-due-date-calculator.html", "nl-uitgerekende-datum", u("nl-uitgerekende-datum", [
        shadow(300, G, 120), p(stroller(180), 290, G), p(calendar(140, 140, mark=(2, 3)), 500, 290, 1, 5), shadow(500, G, 60),
        p(heart(28, C["pink"]), 640, 200), sparkle(180, 150, 14, C["gold3"])], bg=6)),
    ("/nl/percentage-calculator.html", "nl-procenten", u("nl-procenten", [
        shadow(320, G, 150), p(pie(90, (.35, .65), [C["coral"], C["lav2"]]), 290, 270), p(calculator(130, 180), 500, 320, 1, 6),
        p(tag(90, 58, C["vio2"]), 640, 240, 1, -14)], bg=1)),
    # ---------------------------------------------------------------- extra (seizoen, onderwerpen, volgende stappen)
    ("/nl/overdrachtsbelasting/startersvrijstelling-2027-615000.html", "nl-startersvrijstelling-2027", u("nl-startersvrijstelling-2027", [
        shadow(300, G, 130), p(canal_houses(3, 70, 5), 290, G, .85), p(key_icon(), 470, 200, 1, 30), p(calendar(120, 120, mark=(0, 0)), 600, 300, 1, 6),
        shadow(600, G, 60), sparkle(660, 150, 14, C["gold3"])], bg=2)),
    ("/nl/bijtelling-auto/youngtimer-bijtelling-2026.html", "nl-youngtimer", u("nl-youngtimer", [
        shadow(310, G, 150), p(car(240, C["coral2"]), 300, G - 14), p(hourglass(120), 500, 330), p(tag(100, 64, C["sky2"]), 620, 250, 1, -14)], bg=6)),
    ("/nl/btw/btw-21-procent-berekenen.html", "nl-btw-21", u("nl-btw-21", [
        shadow(300, G, 120), p(cash_register_nl(), 290, G), plus_sign(470, 230, 26), p(tag(110, 70, C["vio2"]), 590, 290, 1, 12)], bg=1)),
    ("/nl/btw/btw-terugrekenen-van-inclusief.html", "nl-btw-terugrekenen", u("nl-btw-terugrekenen", [
        shadow(300, G, 120), p(receipt(130, 200), 280, 300, 1, -6), p(arrow(120, C["ind"], 180, 18), 460, 280), minus_sign(470, 220, 24),
        p(calculator(110, 150), 600, 320, 1, 6), shadow(600, G, 55)], bg=5)),
    ("/nl/home/brandstofverbruik-berekenen.html", "nl-brandstofverbruik", u("nl-brandstofverbruik", [
        p(road(700), 400, G + 4), shadow(300, G, 120), p(car(220, C["vio"]), 300, G - 14), p(droplet(36), 480, 230), p(meter(70), 600, 300)], bg=3)),
    ("/nl/money/jaarsalaris-berekenen.html", "nl-jaarsalaris", u("nl-jaarsalaris", [
        shadow(320, G, 150), p(calendar(170, 170, mark=(0, 0), marks2=((1, 1), (2, 2), (3, 3))), 290, 290, 1, -4), shadow(290, G, 80),
        p(coin_stack(6, 38, 12, 15), 490, G), p(banknote(110, 58, C["ind2"]), 620, 300, 1, 10)], bg=7)),
    ("/nl/reisbudget-berekenen.html", "nl-reisbudget", u("nl-reisbudget", [
        shadow(300, G, 120), p(suitcase(120, 150, C["vio2"]), 270, G), p(plane(1.1), 460, 170), p(map_card(200, 130), 540, 320, 1, 4), p(coin(24), 670, 230)], bg=0)),
]

