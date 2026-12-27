"""Germany (/de/) card scenes — 2026-12-23. Same style as scenes_intl.py: no text, blue-violet palette, no brown/green.
usage: python3 render.py scenes_de"""
from lib import *
from scenes_br import key_icon
from scenes_intl import laptop, pill, stroller, seal, cash_register, truck, cup, basket, apartment, rocket

SHEET = "/home/claude/redesign_shots/cards_sheet_de.png"
COLS = 6
p = place
G = 392


def u(key, parts, **kw):
    return lambda: scene(key, parts, **kw)


def charger(h=190):
    """EV charging post with cable"""
    return (f'<rect x="-34" y="{-h}" width="68" height="{h}" rx="14" fill="{C["ind2"]}"/>'
            f'<rect x="-22" y="{-h+20}" width="44" height="40" rx="6" fill="{C["sky"]}"/>'
            f'<path d="M-6 {-h+70}l-10 22h14l-8 22 22 -30h-14l8 -14z" fill="{C["gold"]}"/>'
            f'<path d="M34 {-h*.45:.0f}c60 0 60 {h*.4:.0f} 110 {h*.4:.0f}" fill="none" stroke="{C["ink"]}" stroke-width="9" stroke-linecap="round"/>')


def grid_bars(n=5, w=220, h=120, seed=3):
    """price bars (dynamic tariff)"""
    import random
    r = random.Random(seed)
    bw = w / n
    out = []
    for i in range(n):
        bh = h * r.uniform(.3, 1)
        out.append(f'<rect x="{-w/2+i*bw+6:.0f}" y="{-bh:.0f}" width="{bw-12:.0f}" height="{bh:.0f}" rx="6" fill="{C["lav"] if i != 2 else C["coral"]}"/>')
    return ''.join(out)


def badge(r=40, col=None):
    col = col or C["vio2"]
    return f'<circle r="{r}" fill="{col}"/><circle r="{r*.7:.0f}" fill="none" stroke="{C["paper"]}" stroke-width="5"/>' + star(r * .32, C["paper"])


def church(w=150):
    """simple tower + roof + window (Kirchensteuer) — no symbols"""
    return (f'<rect x="{-w/2}" y="-120" width="{w}" height="120" rx="6" fill="{C["lav2"]}"/>'
            f'<rect x="{-w*.18:.0f}" y="-230" width="{w*.36:.0f}" height="120" fill="{C["ind2"]}"/>'
            f'<path d="M{-w*.24:.0f} -230l{w*.24:.0f} -70l{w*.24:.0f} 70z" fill="{C["ind"]}"/>'
            f'<circle cx="0" cy="-185" r="14" fill="{C["gold3"]}"/>'
            f'<path d="M-18 0v-50a18 18 0 0 1 36 0v50z" fill="{C["vio"]}"/>'
            f'<path d="M{-w/2-10} -120l{w/2+10} -50l{w/2+10} 50z" fill="{C["vio2"]}"/>')


SCENES = [
    # Arbeit & Gehalt
    ("/de/gehalt/", "de-gehalt-tabellen", u("de-gehalt-tabellen", [
        shadow(300, G, 120), p(clipboard(160, 210), 280, 270, 1, -4), p(chart_card(180, 130, "bars"), 470, 250, 1, 6),
        p(banknote(110, 56, C["vio2"]), 620, 330, 1, -8), p(coin(22), 640, 210)], bg=1)),
    ("/de/stundenlohn/", "de-stundenlohn-tabelle", u("de-stundenlohn-tabelle", [
        shadow(270, G, 100), p(time_clock(170), 270, G), p(punch_card(110, 150), 450, 290, 1, 8),
        p(coin(26), 600, 200), p(coin(26), 640, 290), p(coin(18), 560, 330)], bg=3)),
    ("/de/urlaubsanspruch-rechner.html", "de-urlaubsanspruch", u("de-urlaubsanspruch", [
        shadow(270, G, 110), p(parasol(130), 260, G), p(suitcase(110, 140, C["vio2"]), 400, G),
        p(calendar(140, 140, mark=(1, 1), marks2=((1, 2), (1, 3), (2, 0))), 580, 270, 1, 6), shadow(580, G, 70)], bg=5)),
    ("/de/weihnachtsgeld/", "de-weihnachtsgeld-tabelle", u("de-weihnachtsgeld-tabelle", [
        shadow(330, G, 140), p(gift(120, C["vio2"], C["gold"]), 250, G - 10), p(gift(90, C["coral"], C["paper"]), 360, G - 10),
        p(doc(130, 170, 6), 540, 280, 1, 6), shadow(540, G, 60), p(star(20, C["gold"]), 650, 140), sparkle(180, 120, 14, C["gold3"])], bg=7)),
    ("/de/pfaendungsrechner.html", "de-pfaendung", u("de-pfaendung", [
        shadow(300, G, 110), p(wallet(170, 120), 300, 330), p(chain(4, C["ink2"]), 300, 230, 1, -10),
        p(shield(150, C["ind"]), 520, 290), shadow(520, G, 60), p(coin(24), 640, 330)], bg=2)),
    # Steuern
    ("/de/einkommensteuer-rechner.html", "de-einkommensteuer", u("de-einkommensteuer", [
        shadow(300, G, 120), p(laptop(220), 300, G), p(receipt(110, 170), 480, 280, 1, -6), p(pie(60, (.62, .38), [C["ind2"], C["lav2"]]), 610, 220),
        p(coin_stack(3, 34, 10, 13), 640, G)], bg=0)),
    ("/de/mehrwertsteuer-rechner.html", "de-mehrwertsteuer", u("de-mehrwertsteuer", [
        shadow(320, G, 130), p(cart(220), 320, G), p(tag(110, 70, C["coral"]), 520, 210, 1, -18), p(tag(90, 58, C["sky2"]), 600, 300, 1, 12),
        p(receipt(80, 120), 190, 230, 1, -10)], bg=4)),
    ("/de/abgeltungsteuer-rechner.html", "de-abgeltungsteuer", u("de-abgeltungsteuer", [
        shadow(330, G, 120), p(chart_card(240, 170, "bars"), 320, 270, 1, -3), p(scissors(), 500, 200, .7, 20),
        p(coin_stack(4, 38, 12, 15), 600, G), p(coin(20), 650, 240)], bg=6)),
    ("/de/erbschaftsteuer-rechner.html", "de-erbschaftsteuer", u("de-erbschaftsteuer", [
        shadow(250, G, 100), p(house(170, roof=C["ind"]), 250, G), p(scroll_diploma(170), 450, 270, 1, -8),
        p(ring(34), 590, 330), p(gift(80, C["vio2"]), 650, G - 10)], bg=3)),
    ("/de/kirchensteuer-rechner.html", "de-kirchensteuer", u("de-kirchensteuer", [
        shadow(290, G, 110), p(church(150), 290, G), p(receipt(100, 150), 480, 280, 1, 8), shadow(480, G, 50),
        p(coin(26), 610, 250), p(coin(20), 640, 320)], bg=1)),
    # Leistungen & Rente
    ("/de/arbeitslosengeld/", "de-alg-ratgeber", u("de-alg-ratgeber", [
        shadow(300, G, 110), p(books(170), 300, G), p(umbrella(80), 300, 210), p(briefcase(110, 80, C["vio"]), 500, 340), shadow(500, G, 60),
        p(calendar(90, 90, mark=(0, 1)), 640, 240, 1, 8)], bg=5)),
    ("/de/arbeitslosengeld-rechner.html", "de-alg-rechner", u("de-alg-rechner", [
        shadow(300, G, 110), p(umbrella(110, C["ind2"]), 300, 250), p(briefcase(130, 92, C["vio"]), 300, 360),
        p(calculator(110, 150), 500, 310, 1, 6), shadow(500, G, 55), p(coin_stack(3, 34, 10, 13), 630, G)], bg=0)),
    ("/de/benefits/", "de-leistungen", u("de-leistungen", [
        shadow(380, G, 170), p(family(), 300, G), p(shield(140, C["vio"]), 470, 290), p(heart(30, C["coral"]), 600, 200), p(coin(22), 620, 320)], bg=6)),
    ("/de/rente-netto-rechner.html", "de-rente-netto", u("de-rente-netto", [
        shadow(270, G, 100), p(beach_chair(), 260, G, .9), p(sun(40), 200, 120), p(envelope(140, 90), 460, 320, 1, -6),
        p(banknote(100, 52), 470, 250, .9, 12), p(coin_stack(4, 34, 10, 13), 620, G)], bg=2)),
    ("/de/rentenpunkte-rechner.html", "de-rentenpunkte", u("de-rentenpunkte", [
        shadow(320, G, 140), p(stairs(5, 230, 150, down=False), 330, G), p(badge(30), 240, 230), p(badge(26, C["ind2"]), 330, 190), p(badge(22, C["sky2"]), 420, 150),
        p(hourglass(120), 600, 300)], bg=4)),
    ("/de/kindergeld-rechner.html", "de-kindergeld", u("de-kindergeld", [
        shadow(300, G, 110), p(balloon(40, C["pink"]), 230, 150), p(balloon(34, C["sky"]), 290, 130), p(box(150, C["vio2"]), 270, G),
        p(calendar(120, 120, mark=(0, 0), marks2=((1, 0), (2, 0), (3, 0))), 500, 270, 1, -4), shadow(500, G, 60), p(coin(24), 640, 320)], bg=7)),
    ("/de/unterhaltsvorschuss-rechner.html", "de-unterhaltsvorschuss", u("de-unterhaltsvorschuss", [
        shadow(300, G, 100), p(jar(170, C["lav"], .5), 300, G), p(heart(30, C["pink"]), 300, 300), p(lifebuoy(70), 480, 270),
        p(envelope(120, 80), 620, 330, 1, 6)], bg=1)),
    # Wohnen & Immobilien
    ("/de/baufinanzierung/", "de-baufinanzierung-ratgeber", u("de-baufinanzierung-ratgeber", [
        shadow(280, G, 120), p(house(190, roof=C["vio"]), 280, G), p(chart_card(170, 120, "line", trend="down"), 500, 230, 1, 6),
        p(coin_stack(5, 36, 11, 14), 620, G), p(key_icon(), 160, 160, .7, 10)], bg=4)),
    ("/de/baufinanzierung-rechner.html", "de-baufinanzierung", u("de-baufinanzierung", [
        shadow(360, G, 170), p(house(210, roof=C["ind"]), 300, G), p(bank(150), 520, G), p(calendar(90, 90, mark=(3, 2)), 650, 200, 1, 8)], bg=5)),
    ("/de/miete-rechner.html", "de-miete", u("de-miete", [
        shadow(300, G, 110), p(apartment(150, 240), 290, G), p(key_icon(), 430, 200, 1, 25), p(wallet(130, 90), 560, 330),
        p(coin(22), 640, 230)], bg=0)),
    ("/de/spekulationssteuer-immobilien-rechner.html", "de-spekulationssteuer", u("de-spekulationssteuer", [
        shadow(270, G, 100), p(house(160, roof=C["coral2"]), 270, G), p(hourglass(150), 440, 300), p(tag(110, 70, C["sky2"]), 590, 230, 1, -14),
        p(coin_stack(3, 34, 10, 13), 620, G)], bg=6)),
    ("/de/grunderwerbsteuer-rechner.html", "de-grunderwerbsteuer", u("de-grunderwerbsteuer", [
        shadow(320, G, 140), p(map_card(220, 150), 320, 260, 1, -4), p(pin(90, C["coral"]), 320, 230), p(doc(110, 140, 4, check=True), 540, 290, 1, 6),
        shadow(540, G, 55)], bg=2)),
    # Sparen
    ("/de/altersvorsorgedepot-rechner.html", "de-altersvorsorgedepot", u("de-altersvorsorgedepot", [
        shadow(300, G, 110), p(box(170, C["ind2"]), 300, G), p(chart_card(150, 110, "line"), 300, 220, .9, -4),
        p(hourglass(130), 500, 300), p(coin_stack(6, 36, 11, 14), 630, G)], bg=3)),
    ("/de/festgeld-rechner.html", "de-festgeld", u("de-festgeld", [
        shadow(300, G, 110), p(bank(170), 300, G), p(chain(3, C["lav"]), 450, 260, 1, 20), p(piggy(130, C["lilac"]), 580, 330)], bg=7)),
    ("/de/inflationsrechner.html", "de-inflation", u("de-inflation", [
        shadow(300, G, 110), p(basket(200), 300, G), p(balloon(50, C["coral"]), 480, 170), p(arrow(120, C["ind2"], -60, 16), 520, 300),
        p(coin(20), 640, 330)], bg=0)),
    # Kredit, Aktien, Gewerbe
    ("/de/kreditrechner.html", "de-kredit", u("de-kredit", [
        shadow(300, G, 100), p(credit_card(170, 108), 300, 280, 1, -10), p(calendar(120, 120, mark=(1, 1), marks2=((1, 2), (1, 3))), 480, 290, 1, 6),
        shadow(480, G, 60), p(coin_stack(4, 34, 10, 13), 630, G)], bg=4)),
    ("/de/etf-sparplan-rechner.html", "de-etf-sparplan", u("de-etf-sparplan", [
        shadow(330, G, 130), p(globe(70), 230, 280), p(chart_card(210, 150, "line"), 410, 260, 1, 4),
        p(coin_stack(2, 34, 10, 13), 570, G), p(coin_stack(4, 34, 10, 13), 630, G), p(coin_stack(6, 34, 10, 13), 690, G)], bg=1)),
    ("/de/gewerbesteuer-rechner.html", "de-gewerbesteuer", u("de-gewerbesteuer", [
        shadow(300, G, 130), p(shop(200), 300, G), p(receipt(100, 150), 490, 280, 1, 8), shadow(490, G, 50),
        p(cash_register(150), 640, G, .8)], bg=6)),
    # Auto
    ("/de/kfz-steuer-rechner.html", "de-kfz-steuer", u("de-kfz-steuer", [
        shadow(320, G, 150), p(car(250, C["ind2"]), 320, 360), p(doc(110, 140, 4), 540, 260, 1, 8), p(seal(26), 570, 300), shadow(540, G, 50)], bg=2)),
    ("/de/pendlerpauschale-rechner.html", "de-pendlerpauschale", u("de-pendlerpauschale", [
        p(road(640), 400, 380), p(car(180, C["vio"]), 300, 365), p(building(90, 180, C["ind"], seed=4), 620, 360), p(house(110), 150, 365),
        p(pin(70, C["coral"]), 620, 160)], bg=3, ground=False)),
    ("/de/dienstwagen-rechner.html", "de-dienstwagen", u("de-dienstwagen", [
        shadow(300, G, 150), p(car(240, C["ink2"]), 300, 360), p(briefcase(110, 80, C["vio2"]), 490, 340), shadow(490, G, 50),
        p(key_icon(), 600, 200, .9, -20), p(tag(100, 64, C["coral"]), 220, 180, 1, -12)], bg=5)),
    ("/de/spritkosten-rechner.html", "de-spritkosten", u("de-spritkosten", [
        shadow(260, G, 90), p(fuel_pump(200), 260, G), p(droplet(28, C["sky2"]), 380, 200), p(car(190, C["lav"]), 520, 365),
        p(coin(22), 670, 220)], bg=7)),
    ("/de/ladesaeulen-karte.html", "de-ladesaeulen", u("de-ladesaeulen", [
        shadow(270, G, 80), p(charger(200), 250, G), p(car(190, C["sky2"]), 470, 365), p(map_card(130, 90), 640, 200, .9, 8), p(pin(50, C["coral"]), 640, 190)], bg=0)),
    # Alltag
    ("/de/stromkosten-rechner.html", "de-stromkosten", u("de-stromkosten", [
        shadow(300, G, 100), p(washing_machine(140), 270, G), p(bulb(130), 430, 280), p(meter(60), 580, 260), p(plug(90), 600, 360, 1, 20)], bg=1)),
    ("/de/dynamischer-stromtarif-rechner.html", "de-dynamischer-stromtarif", u("de-dynamischer-stromtarif", [
        shadow(340, G, 150), p(grid_bars(6, 260, 150, 7), 330, G - 10), p(bolt(80, C["gold"]), 560, 210), p(clock(50, hands=(120, 0)), 600, 320)], bg=4)),
    ("/de/tage-rechner.html", "de-tage-rechner", u("de-tage-rechner", [
        shadow(240, G, 80), p(calendar(140, 140, mark=(0, 1)), 240, 290, 1, -6), p(arrow(120, C["coral"], 0, 16), 400, 290),
        p(calendar(140, 140, mark=(3, 4), band=C["vio"]), 560, 290, 1, 6), shadow(560, G, 70)], bg=6)),
    # Familie
    ("/de/elterngeld/", "de-elterngeld-ratgeber", u("de-elterngeld-ratgeber", [
        shadow(300, G, 110), p(stroller(200), 300, G), p(books(130), 500, G), p(heart(28, C["pink"]), 300, 140), p(calendar(80, 80, mark=(2, 1)), 640, 220, 1, 8)], bg=2)),
    ("/de/elterngeld-rechner.html", "de-elterngeld", u("de-elterngeld", [
        shadow(300, G, 110), p(stroller(210), 290, G), p(calendar(130, 130, mark=(0, 0), marks2=((0, 1), (0, 2), (0, 3), (1, 0), (1, 1))), 500, 280, 1, 5),
        shadow(500, G, 60), p(coin(22), 640, 230), p(coin(18), 650, 300)], bg=7)),
    ("/de/mutterschaftsgeld-rechner.html", "de-mutterschaftsgeld", u("de-mutterschaftsgeld", [
        shadow(320, G, 100), p(heart(60, C["pink"]), 300, 260), p(flower(30, C["lilac"]), 230, 170), p(envelope(140, 90), 480, 320, 1, -6),
        p(calendar(100, 100, mark=(1, 2)), 630, 250, 1, 8)], bg=5)),
    ("/de/pflegegeld-2027.html", "de-pflegegeld-2027", u("de-pflegegeld-2027", [
        shadow(300, G, 100), p(heart(70, C["pink"]), 290, 270), p(coin(30), 400, 330), p(coin(22), 440, 300),
        p(calendar(130, 130, mark=(0, 0)), 560, 280, 1, 5), shadow(560, G, 60)], bg=1)),
    # Schule
    ("/de/notendurchschnitt-rechner.html", "de-notendurchschnitt", u("de-notendurchschnitt", [
        shadow(280, G, 100), p(lined_paper(170, 210), 280, 270, 1, -5), p(pencil(150), 330, 330, 1, -35),
        p(scales(170, -6, 120), 520, G, .8), p(star(18, C["gold"]), 640, 140)], bg=3)),
    ("/de/abiturnote-rechner.html", "de-abiturnote", u("de-abiturnote", [
        shadow(300, G, 110), p(scroll_diploma(200), 300, 290, 1, -6), p(grad_cap(150), 470, 200, 1, 10),
        p(calculator(100, 140), 610, 320, 1, 6), shadow(610, G, 45)], bg=0)),
    ("/de/notenpunkte-umrechnen.html", "de-notenpunkte", u("de-notenpunkte", [
        shadow(320, G, 120), p(tally(5), 240, 280), p(arrow(120, C["coral"], 0, 16), 380, 280), p(badge(50), 530, 280), p(star(16, C["gold"]), 620, 170)], bg=4)),
    # Prüfungen (Heilpraktiker): Lösungsschlüssel + Antwortbogen
    ("exam:de/heilpraktiker-allgemein", "de-heilpraktiker", u("de-heilpraktiker", [
        shadow(290, G, 110), p(answer_card(170, 210, 4), 290, 270, 1, -5), p(stethoscope(), 470, 280, .9), p(clipboard(120, 160, cross=True), 610, 290, 1, 8),
        shadow(610, G, 50)], bg=1)),
    ("exam:de/heilpraktiker-psychotherapie", "de-heilpraktiker-psych", u("de-heilpraktiker-psych", [
        shadow(300, G, 110), p(answer_card(160, 200, 7), 290, 270, 1, 5), p(heart(40, C["lilac"]), 470, 220), p(cloud(130, C["lav2"]), 520, 320),
        p(pencil(140), 620, 300, 1, -30)], bg=6)),
]
