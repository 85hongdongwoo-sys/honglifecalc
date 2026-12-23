"""Россия (/ru/) card scenes — 2026-12-23. Same rules as scenes_intl.py: no text, no numbers, no faces,
blue-violet palette, no brown/green, a different scene for every card. Russian touches: matryoshka (plain
head disc, no face), samovar, winter birches (white trunks, no leaves), onion-dome tower in violet and gold,
ushanka hat, snowflakes.
render: python3 /tmp/ru_work/render_ru.py  (re-reads card_images.json right before writing; other agents write it too)"""
from lib import *
from scenes_intl import cup, basket, apartment, stroller, cash_register, seal, laptop, truck, pill
from scenes_br import key_icon
from scenes_no import snowflake, baby_bottle, ruler_v

SHEET = "/home/claude/redesign_shots/cards_sheet_ru.png"
COLS = 6
p = place
G = 392


def u(key, parts, **kw):
    return lambda: scene(key, parts, **kw)


# ---------------------------------------------------------------- Russian objects (no text)
def matryoshka(h=170, body=None, scarf=None):
    """nesting doll: round body, head disc in a scarf, apron flower — no face"""
    body = body or C["vio2"]
    scarf = scarf or C["coral2"]
    r1, r2 = h * .3, h * .2
    return (f'<ellipse cy="{-r1:.0f}" rx="{r1:.0f}" ry="{r1*1.05:.0f}" fill="{body}"/>'
            f'<circle cy="{-r1*2-r2*.55:.0f}" r="{r2*1.15:.0f}" fill="{scarf}"/>'
            f'<circle cy="{-r1*2-r2*.5:.0f}" r="{r2*.78:.0f}" fill="{C["paper"]}"/>'
            f'<ellipse cy="{-r1*.85:.0f}" rx="{r1*.62:.0f}" ry="{r1*.7:.0f}" fill="{C["paper2"]}"/>'
            + f'<g transform="translate(0 {-r1*.85:.0f})">' + flower(r1 * .34, C["pink"], C["gold"]) + '</g>' +
            f'<path d="M{-r1:.0f} {-r1*1.55:.0f}q{r1:.0f} {r1*.35:.0f} {r1*2:.0f} 0" stroke="{scarf}" stroke-width="6" fill="none"/>')


def samovar(h=180):
    """samovar: round urn on a stand, chimney with a teapot, little tap"""
    w = h * .62
    return (f'<rect x="{-w*.36:.0f}" y="-14" width="{w*.72:.0f}" height="14" rx="5" fill="{C["ind2"]}"/>'
            f'<path d="M{-w*.2:.0f} -14l{w*.08:.0f} {-h*.12:.0f}h{w*.24:.0f}l{w*.08:.0f} {h*.12:.0f}z" fill="{C["vio"]}"/>'
            f'<ellipse cy="{-h*.45:.0f}" rx="{w/2:.0f}" ry="{h*.3:.0f}" fill="{C["gold"]}"/>'
            f'<ellipse cx="{-w*.18:.0f}" cy="{-h*.55:.0f}" rx="{w*.1:.0f}" ry="{h*.12:.0f}" fill="{C["gold3"]}"/>'
            f'<path d="M{-w/2:.0f} {-h*.45:.0f}h{w:.0f}" stroke="{C["gold2"]}" stroke-width="5"/>'
            f'<path d="M{-w/2-4:.0f} {-h*.58:.0f}q{-w*.2:.0f} {h*.05:.0f} {-w*.08:.0f} {h*.2:.0f}M{w/2+4:.0f} {-h*.58:.0f}q{w*.2:.0f} {h*.05:.0f} {w*.08:.0f} {h*.2:.0f}" stroke="{C["ind2"]}" stroke-width="7" fill="none" stroke-linecap="round"/>'
            f'<path d="M{w*.1:.0f} {-h*.3:.0f}h{w*.22:.0f}v{h*.06:.0f}" stroke="{C["ind"]}" stroke-width="6" fill="none" stroke-linecap="round"/>'
            f'<rect x="{-w*.12:.0f}" y="{-h*.82:.0f}" width="{w*.24:.0f}" height="{h*.1:.0f}" rx="4" fill="{C["gold2"]}"/>'
            f'<ellipse cy="{-h*.9:.0f}" rx="{w*.24:.0f}" ry="{h*.08:.0f}" fill="{C["vio2"]}"/>'
            f'<circle cy="{-h*1.0:.0f}" r="{h*.04:.0f}" fill="{C["ind"]}"/>')


def birches(n=3, h=230):
    """winter birches: white trunks with dark marks, no leaves"""
    s = []
    for i in range(n):
        x = (i - (n - 1) / 2) * 46
        hh = h * (1 - .12 * (i % 2))
        s.append(f'<rect x="{x-9:.0f}" y="{-hh:.0f}" width="18" height="{hh:.0f}" rx="8" fill="{C["white"]}" stroke="{C["lav"]}" stroke-width="4"/>')
        for k in range(5):
            y = -hh * (.15 + k * .17)
            s.append(f'<path d="M{x-9:.0f} {y:.0f}h{8 + (k % 2) * 5}" stroke="{C["ink"]}" stroke-width="4" stroke-linecap="round"/>')
        s.append(f'<path d="M{x:.0f} {-hh*.7:.0f}l{-24 if i % 2 else 24} {-30}" stroke="{C["lav"]}" stroke-width="6" stroke-linecap="round"/>')
    return ''.join(s)


def dome_tower(h=220):
    """onion-dome tower: violet walls, gold onion dome, spire"""
    w = h * .36
    return (f'<rect x="{-w/2:.0f}" y="{-h*.55:.0f}" width="{w:.0f}" height="{h*.55:.0f}" rx="5" fill="{C["lav2"]}"/>'
            f'<rect x="{-w*.18:.0f}" y="{-h*.22:.0f}" width="{w*.36:.0f}" height="{h*.22:.0f}" rx="{w*.18:.0f}" fill="{C["ind2"]}"/>'
            f'<rect x="{-w*.3:.0f}" y="{-h*.45:.0f}" width="{w*.16:.0f}" height="{h*.12:.0f}" rx="5" fill="{C["ink2"]}"/>'
            f'<rect x="{w*.14:.0f}" y="{-h*.45:.0f}" width="{w*.16:.0f}" height="{h*.12:.0f}" rx="5" fill="{C["ink2"]}"/>'
            f'<rect x="{-w*.58:.0f}" y="{-h*.6:.0f}" width="{w*1.16:.0f}" height="{h*.06:.0f}" rx="3" fill="{C["vio"]}"/>'
            f'<path d="M0 {-h*.98:.0f}C{w*.15:.0f} {-h*.88:.0f} {w*.62:.0f} {-h*.8:.0f} {w*.42:.0f} {-h*.6:.0f}H{-w*.42:.0f}C{-w*.62:.0f} {-h*.8:.0f} {-w*.15:.0f} {-h*.88:.0f} 0 {-h*.98:.0f}z" fill="{C["gold"]}"/>'
            f'<path d="M0 {-h*.96:.0f}C{w*.05:.0f} {-h*.85:.0f} {w*.2:.0f} {-h*.75:.0f} {w*.12:.0f} {-h*.62:.0f}" stroke="{C["gold3"]}" stroke-width="5" fill="none"/>'
            f'<path d="M0 {-h*.98:.0f}v{-h*.1:.0f}" stroke="{C["gold2"]}" stroke-width="5" stroke-linecap="round"/>')


def ushanka(w=170):
    """fur hat with ear flaps (lavender, no brown)"""
    return (f'<path d="M{-w*.42:.0f} 0q{-w*.08:.0f} {-w*.5:.0f} {w*.42:.0f} {-w*.52:.0f}q{w*.5:.0f} {w*.02:.0f} {w*.42:.0f} {w*.52:.0f}z" fill="{C["ind2"]}"/>'
            f'<rect x="{-w/2:.0f}" y="{-w*.12:.0f}" width="{w:.0f}" height="{w*.2:.0f}" rx="{w*.1:.0f}" fill="{C["lav"]}"/>'
            f'<rect x="{-w/2:.0f}" y="{-w*.02:.0f}" width="{w*.2:.0f}" height="{w*.36:.0f}" rx="{w*.09:.0f}" fill="{C["lav"]}"/>'
            f'<rect x="{w*.3:.0f}" y="{-w*.02:.0f}" width="{w*.2:.0f}" height="{w*.36:.0f}" rx="{w*.09:.0f}" fill="{C["lav"]}"/>'
            f'<circle cy="{-w*.3:.0f}" r="{w*.07:.0f}" fill="{C["gold3"]}"/>')


def ballot_court(w=200):
    """courthouse: columns and pediment (violet), stairs"""
    return (f'<path d="M{-w/2:.0f} {-w*.62:.0f}L0 {-w*.9:.0f}L{w/2:.0f} {-w*.62:.0f}z" fill="{C["vio"]}"/>'
            f'<rect x="{-w*.46:.0f}" y="{-w*.62:.0f}" width="{w*.92:.0f}" height="{w*.06:.0f}" fill="{C["ink2"]}"/>'
            + ''.join(f'<rect x="{-w*.4+i*w*.2-8:.0f}" y="{-w*.56:.0f}" width="16" height="{w*.46:.0f}" rx="4" fill="{C["paper2"]}"/>' for i in range(5)) +
            f'<rect x="{-w*.5:.0f}" y="{-w*.1:.0f}" width="{w:.0f}" height="{w*.05:.0f}" fill="{C["lav"]}"/>'
            f'<rect x="{-w*.56:.0f}" y="{-w*.05:.0f}" width="{w*1.12:.0f}" height="{w*.05:.0f}" fill="{C["lav2"]}"/>'
            f'<circle cy="{-w*.72:.0f}" r="{w*.05:.0f}" fill="{C["gold3"]}"/>')


def gavel(l=150):
    return (f'<g transform="rotate(-35)"><rect x="-8" y="0" width="16" height="{l*.7:.0f}" rx="6" fill="{C["ind"]}"/>'
            f'<rect x="{-l*.3:.0f}" y="{-l*.22:.0f}" width="{l*.6:.0f}" height="{l*.24:.0f}" rx="10" fill="{C["vio2"]}"/>'
            f'<rect x="{-l*.34:.0f}" y="{-l*.2:.0f}" width="12" height="{l*.2:.0f}" rx="4" fill="{C["gold"]}"/><rect x="{l*.34-12:.0f}" y="{-l*.2:.0f}" width="12" height="{l*.2:.0f}" rx="4" fill="{C["gold"]}"/></g>'
            f'<ellipse cx="{l*.35:.0f}" cy="{l*.55:.0f}" rx="{l*.3:.0f}" ry="{l*.07:.0f}" fill="{C["ind2"]}"/>')


def tap_drop(h=150):
    """water tap with a drop (utilities)"""
    return (f'<rect x="{-h*.5:.0f}" y="{-h*.86:.0f}" width="{h*.14:.0f}" height="{h*.34:.0f}" rx="5" fill="{C["ink2"]}"/>'
            f'<path d="M{-h*.36:.0f} {-h*.74:.0f}h{h*.5:.0f}q{h*.14:.0f} 0 {h*.14:.0f} {h*.14:.0f}v{h*.1:.0f}" stroke="{C["ind2"]}" stroke-width="{h*.12:.0f}" fill="none" stroke-linejoin="round"/>'
            f'<rect x="{-h*.12:.0f}" y="{-h*.98:.0f}" width="{h*.24:.0f}" height="{h*.08:.0f}" rx="4" fill="{C["vio2"]}"/>'
            f'<path d="M{h*.28:.0f} {-h*.36:.0f}q{h*.1:.0f} {h*.14:.0f} 0 {h*.22:.0f}q{-h*.1:.0f} {-h*.08:.0f} 0 {-h*.22:.0f}z" fill="{C["sky2"]}"/>')


def badge_star(r=46):
    return (f'<circle r="{r}" fill="{C["gold"]}"/><circle r="{r*.78:.0f}" fill="{C["gold3"]}"/>' + star(r * .5, C["coral2"]) +
            f'<path d="M{-r*.5:.0f} {r*.7:.0f}l-12 {r*.9:.0f}l18 -10l10 18l6 {-r*.7:.0f}z" fill="{C["vio2"]}"/>'
            f'<path d="M{r*.5:.0f} {r*.7:.0f}l12 {r*.9:.0f}l-18 -10l-10 18l-6 {-r*.7:.0f}z" fill="{C["ind2"]}"/>')


def land_plot(w=260):
    """fenced land plot seen from above, no grass (lavender ground)"""
    return (f'<path d="M{-w/2:.0f} 0L{-w*.3:.0f} {-w*.32:.0f}H{w*.36:.0f}L{w/2:.0f} 0z" fill="{C["lav2"]}"/>'
            f'<path d="M{-w*.42:.0f} -6L{-w*.26:.0f} {-w*.28:.0f}H{w*.32:.0f}L{w*.44:.0f} -6z" fill="none" stroke="{C["vio"]}" stroke-width="5" stroke-dasharray="14 9"/>'
            + ''.join(f'<rect x="{-w*.42+i*w*.17-3:.0f}" y="-26" width="6" height="26" rx="2" fill="{C["ind2"]}"/>' for i in range(6)) +
            f'<path d="M{-w*.44:.0f} -16H{w*.44:.0f}" stroke="{C["ind2"]}" stroke-width="5"/>')


# ---------------------------------------------------------------- scenes (one per page, all different)
SCENES = [
    # ---------------------------------------------------------------- Зарплата и работа
    ("/ru/zarplata-na-ruki.html", "ru-zarplata-na-ruki", u("ru-zarplata-na-ruki", [
        shadow(260, G, 110), p(receipt(120, 180), 250, 280, 1, -6), p(arrow(110, C["vio"], 0, 16), 380, 260),
        p(wallet(170, 118), 540, 340), shadow(540, G, 80), p(coin(24), 520, 240), p(coin(18), 600, 220), p(banknote(90, 50, C["lav"]), 650, 270, 1, 14)], bg=0)),
    ("/ru/zarplata-gross-iz-net.html", "ru-zarplata-gross", u("ru-zarplata-gross", [
        shadow(300, G, 150), p(wallet(150, 104), 230, 340), shadow(230, G, 70), p(arrow(120, C["coral2"], 0, 16), 380, 270, 1, 180),
        p(doc(130, 170, 5, C["paper"], C["vio"]), 540, 280, 1, 5), p(coin_stack(3), 660, G)], bg=4)),
    ("/ru/zarplata-za-nepolnyj-mesyac.html", "ru-zarplata-nepolnyj", u("ru-zarplata-nepolnyj", [
        shadow(300, G, 150), p(calendar(170, 170, mark=(2, 2), band=C["vio"]), 280, 290, 1, -4), shadow(280, G, 70),
        p(pie(64, (.6, .4), [C["ind2"], C["lav2"]]), 470, 250), p(coin(26), 600, 330), p(coin(18), 650, 260)], bg=2)),
    ("/ru/kalkulyator-otpusknyh.html", "ru-otpusknye", u("ru-otpusknye", [
        shadow(280, G, 120), p(suitcase(120, 150, C["ind2"]), 260, G - 86), p(sun(46), 160, 130), p(parasol(110), 470, 320),
        p(banknote(110, 60, C["lav"]), 620, 330, 1, -10), p(coin(22), 650, 250)], bg=5)),
    ("/ru/kalkulyator-bolnichnogo.html", "ru-bolnichnyj", u("ru-bolnichnyj", [
        shadow(300, G, 140), p(clipboard(150, 200, cross=True), 280, 290, 1, -4), p(stethoscope(), 450, 280),
        p(calendar(120, 120, mark=(1, 3), band=C["sky2"]), 620, 300, 1, 6), shadow(620, G, 50)], bg=3)),
    ("/ru/kompensaciya-pri-uvolnenii.html", "ru-uvolnenie", u("ru-uvolnenie", [
        shadow(300, G, 140), p(box(170, C["lav"]), 270, G - 6), p(cup(80), 240, 260), p(doc(120, 150, 4, C["paper"], C["coral2"]), 460, 300, 1, 8),
        p(envelope(120, 80, C["gold3"]), 620, 320, 1, -6)], bg=1)),
    ("/ru/kompensaciya-za-zaderzhku-zarplaty.html", "ru-zaderzhka-zarplaty", u("ru-zaderzhka-zarplaty", [
        shadow(300, G, 140), p(hourglass(150, C["vio2"]), 260, 320), p(envelope(140, 90, C["lav2"]), 440, 300, 1, -8),
        p(calendar(120, 120, mark=(3, 4), band=C["coral2"]), 610, 290, 1, 6), p(coin(20), 470, 220)], bg=6)),
    ("/ru/sverhurochnye.html", "ru-sverhurochnye", u("ru-sverhurochnye", [
        shadow(260, G, 100), p(building(110, 220, C["ind"], seed=7), 250, G), p(moon(40, C["gold3"]), 130, 110),
        p(alarm_clock(58), 440, 330), shadow(440, G, 60), p(coin_stack(3), 600, G), p(star(14, C["white"]), 680, 140)], bg=7)),
    ("/ru/sutochnye-v-komandirovke.html", "ru-sutochnye", u("ru-sutochnye", [
        shadow(320, G, 160), p(briefcase(150, 110, C["ind2"]), 250, G - 60), p(plane(.8, C["vio2"]), 420, 170),
        p(map_card(170, 110), 470, 320, 1, 4), p(coin(22), 640, 320), p(coin(16), 650, 250)], bg=0)),
    ("/ru/hours-calculator.html", "ru-tabel", u("ru-tabel", [
        shadow(300, G, 120), p(time_clock(170), 280, G), p(punch_card(110, 150), 450, 290, 1, 8), p(samovar(130), 620, G), shadow(620, G, 45)], bg=2)),
    # ---------------------------------------------------------------- Налоги и вычеты
    ("/ru/kalkulyator-ndfl.html", "ru-ndfl", u("ru-ndfl", [
        shadow(300, G, 150), p(receipt(120, 180), 250, 290, 1, -4), p(scales(170, -6, 110), 430, G), p(coin_stack(4), 610, G), p(coin(18), 640, 230)], bg=1)),
    ("/ru/kalkulyator-nds.html", "ru-nds", u("ru-nds", [
        shadow(320, G, 140), p(cash_register(220), 290, G), p(receipt(90, 140), 460, 280, 1, 8),
        p(tag(110, 70, C["vio2"]), 600, 220, 1, -16), p(tag(80, 52, C["coral"]), 640, 320, 1, 10)], bg=4)),
    ("/ru/socialnyj-vychet.html", "ru-socialnyj-vychet", u("ru-socialnyj-vychet", [
        shadow(320, G, 150), p(books(170), 250, G), p(pill(110, C["coral2"], C["paper"]), 420, 300, 1, -30), p(heart(30, C["pink"]), 440, 200),
        p(arrow(100, C["vio"], -50, 14), 560, 250), p(coin(26), 640, 320)], bg=6)),
    ("/ru/imushchestvennyj-vychet.html", "ru-imushchestvennyj-vychet", u("ru-imushchestvennyj-vychet", [
        shadow(280, G, 120), p(apartment(150, 230), 260, G), p(arrow(110, C["coral2"], -40, 16), 430, 230),
        p(wallet(150, 104), 570, 340), shadow(570, G, 70), p(coin(22), 590, 250)], bg=3)),
    ("/ru/vychet-na-detej.html", "ru-vychet-na-detej", u("ru-vychet-na-detej", [
        shadow(320, G, 160), p(family(), 280, G), p(receipt(100, 150), 470, 290, 1, 6), p(heart(26, C["coral"]), 470, 190), p(coin(22), 620, 330), p(coin(16), 640, 270)], bg=5)),
    ("/ru/iis-3-vychet.html", "ru-iis-3", u("ru-iis-3", [
        shadow(320, G, 150), p(chart_card(190, 130, "line"), 270, 270, 1, -4), p(shield(140, C["ind2"]), 450, G - 80), p(coin_stack(3), 610, G), p(sparkle(0, 0, 14, C["gold3"]), 630, 200)], bg=7)),
    ("/ru/nalog-na-vklady.html", "ru-nalog-na-vklady", u("ru-nalog-na-vklady", [
        shadow(300, G, 140), p(bank(190), 260, G), p(jar(120, C["gold3"], .6), 460, G), shadow(460, G, 45), p(receipt(80, 120), 600, 290, 1, 10)], bg=0)),
    ("/ru/semejnaya-nalogovaya-vyplata.html", "ru-semejnaya-vyplata", u("ru-semejnaya-vyplata", [
        shadow(320, G, 160), p(house(170, C["lav2"], C["vio"]), 270, G), p(family(), 270, G, .6), p(envelope(130, 86, C["gold3"]), 480, 300, 1, -6),
        p(arrow(90, C["coral2"], -60, 14), 600, 220), p(coin(20), 640, 330)], bg=2)),
    ("/ru/peni-po-nalogam.html", "ru-peni-nalogi", u("ru-peni-nalogi", [
        shadow(300, G, 140), p(doc(130, 170, 5, C["paper"], C["coral2"]), 260, 290, 1, -5), p(warning(120, C["gold"]), 440, 320), p(clock(54), 600, 260), p(coin(18), 620, 350)], bg=1)),
    # ---------------------------------------------------------------- Пособия и пенсия
    ("/ru/benefits/", "ru-gospodderzhka", u("ru-gospodderzhka", [
        shadow(300, G, 150), p(umbrella(120, C["vio2"]), 300, 330), p(family(), 300, G), p(heart(32, C["coral"]), 480, 190),
        p(envelope(120, 80, C["lav2"]), 570, 330, 1, -6), p(snowflake(22, C["lav"]), 650, 150)], bg=6)),
    ("/ru/posobie-po-bezrabotice.html", "ru-bezrabotica", u("ru-bezrabotica", [
        shadow(300, G, 130), p(briefcase(170, 120, C["ind2"]), 280, G - 66), p(lifebuoy(70), 470, 270), p(calendar(120, 120, mark=(2, 1), band=C["ind"]), 620, 300, 1, 6),
        shadow(620, G, 50)], bg=0)),
    ("/ru/kalkulyator-pensii.html", "ru-pensiya", u("ru-pensiya", [
        shadow(280, G, 130), p(beach_chair(), 260, G), p(samovar(150), 460, G), shadow(460, G, 50), p(hourglass(100, C["vio2"]), 620, 340), p(sun(34), 650, 120)], bg=3)),
    ("/ru/pensionnyj-vozrast.html", "ru-pensionnyj-vozrast", u("ru-pensionnyj-vozrast", [
        shadow(320, G, 160), p(calendar(150, 150, mark=(3, 2), band=C["vio"]), 250, 290, 1, -5), shadow(250, G, 60), p(stairs(5, 170, 120, C["ind2"], False), 470, G),
        p(beach_chair(), 640, G, .6)], bg=5)),
    ("/ru/strahovoj-stazh.html", "ru-strahovoj-stazh", u("ru-strahovoj-stazh", [
        shadow(320, G, 160), p(books(180), 260, G), p(tally(4), 430, 330), p(calendar(120, 120, mark=(0, 2), band=C["sky2"]), 600, 290, 1, 6), shadow(600, G, 50)], bg=7)),
    ("/ru/edinoe-posobie.html", "ru-edinoe-posobie", u("ru-edinoe-posobie", [
        shadow(300, G, 140), p(stroller(190), 280, G), p(heart(26, C["pink"]), 290, 200), p(envelope(120, 80, C["lav2"]), 480, 300, 1, -8),
        p(calendar(110, 110, mark=(1, 4), band=C["pink"]), 630, 300, 1, 6), shadow(630, G, 45)], bg=1)),
    ("/ru/materinskij-kapital.html", "ru-materinskij-kapital", u("ru-materinskij-kapital", [
        shadow(320, G, 160), p(matryoshka(190, C["vio2"], C["coral2"]), 250, G), p(matryoshka(130, C["sky2"], C["pink"]), 360, G), p(matryoshka(90, C["ind2"], C["gold"]), 440, G),
        p(house(130, C["lav2"], C["vio"]), 600, G)], bg=4)),
    ("/ru/edinovremennoe-posobie-pri-rozhdenii.html", "ru-posobie-pri-rozhdenii", u("ru-posobie-pri-rozhdenii", [
        shadow(320, G, 150), p(baby_bottle(150), 260, G), p(gift(120, C["sky2"], C["pink"]), 420, G - 10), p(star(22, C["gold"]), 420, 180),
        p(envelope(110, 74, C["gold3"]), 600, 310, 1, 8)], bg=6)),
    ("/ru/kalkulyator-dekretnyh.html", "ru-dekretnye", u("ru-dekretnye", [
        shadow(300, G, 140), p(calendar(160, 160, mark=(2, 3), band=C["pink"]), 270, 290, 1, -4), shadow(270, G, 60), p(heart(36, C["coral"]), 440, 200),
        p(wallet(140, 96), 590, 340), shadow(590, G, 60)], bg=2)),
    ("/ru/posobie-po-uhodu-za-rebenkom.html", "ru-uhod-za-rebenkom", u("ru-uhod-za-rebenkom", [
        shadow(300, G, 140), p(stroller(200), 290, G), p(moon(30, C["gold3"]), 470, 150), p(star(12, C["white"]), 540, 120),
        p(hourglass(110, C["ind2"]), 610, 340)], bg=0)),
    ("/ru/kalkulyator-alimentov.html", "ru-alimenty", u("ru-alimenty", [
        shadow(320, G, 160), p(scales(210, 0, 140), 290, G), p(heart(26, C["pink"]), 220, 200), p(coin(20), 360, 210),
        p(doc(110, 140, 4, C["paper"], C["vio"]), 580, 300, 1, 6)], bg=5)),
    # ---------------------------------------------------------------- Квартира и ипотека
    ("/ru/ipoteka.html", "ru-ipoteka", u("ru-ipoteka", [
        shadow(300, G, 130), p(apartment(150, 240), 250, G), p(key_icon(), 400, 230, 1, -15), p(stairs(4, 150, 110, C["vio2"], True), 580, G)], bg=3)),
    ("/ru/nalog-s-prodazhi-kvartiry.html", "ru-prodazha-kvartiry", u("ru-prodazha-kvartiry", [
        shadow(300, G, 140), p(house(170, C["paper2"], C["ind"]), 260, G), p(tag(110, 70, C["coral"]), 400, 220, 1, -18),
        p(receipt(100, 150), 560, 290, 1, 6), p(coin_stack(2), 670, G)], bg=1)),
    ("/ru/nalog-so-sdachi-kvartiry.html", "ru-sdacha-kvartiry", u("ru-sdacha-kvartiry", [
        shadow(320, G, 160), p(apartment(140, 220), 260, G), p(key_icon(), 420, 300, 1, 20), p(calendar(110, 110, mark=(1, 1), band=C["vio"]), 560, 280, 1, -6),
        p(coin(22), 660, 330)], bg=6)),
    ("/ru/nalog-na-imushchestvo.html", "ru-nalog-na-imushchestvo", u("ru-nalog-na-imushchestvo", [
        shadow(320, G, 160), p(apartment(130, 210), 230, G), p(house(130, C["lav2"], C["vio"]), 380, G), p(map_card(150, 100), 560, 300, 1, 6),
        p(pin(80, C["coral2"]), 560, 280)], bg=7)),
    ("/ru/zemelnyj-nalog.html", "ru-zemelnyj-nalog", u("ru-zemelnyj-nalog", [
        shadow(360, G, 200), p(land_plot(300), 330, G), p(birches(3, 180), 500, G - 30, .9), p(pin(90, C["vio"]), 270, 310), p(coin(20), 650, 330)], bg=4)),
    ("/ru/nalog-pri-darenii.html", "ru-nalog-pri-darenii", u("ru-nalog-pri-darenii", [
        shadow(320, G, 150), p(gift(150, C["vio2"], C["gold3"]), 270, G - 10), p(house(110, C["paper2"], C["coral2"]), 270, 230, .7),
        p(doc(110, 140, 4, C["paper"], C["ind2"]), 470, 300, 1, -6), p(seal(26), 500, 340), p(key_icon(), 630, 290, .9, 15)], bg=2)),
    # ---------------------------------------------------------------- Вклады и накопления
    ("/ru/kalkulyator-vklada.html", "ru-vklad", u("ru-vklad", [
        shadow(320, G, 160), p(bank(190), 250, G), p(piggy(150, C["lav"]), 470, 330), shadow(470, G, 70), p(arrow(80, C["vio"], -50, 12), 590, 220), p(coin_stack(4), 650, G)], bg=0)),
    ("/ru/compound-interest-calculator.html", "ru-slozhnye-procenty", u("ru-slozhnye-procenty", [
        shadow(380, G, 200), p(snowball_curve(300, 180), 360, 360), p(snowflake(24, C["lav"]), 190, 140), p(snowflake(18, C["white"]), 630, 120),
        p(hourglass(110), 660, 340)], bg=5)),
    ("/ru/programma-dolgosrochnyh-sberezhenij.html", "ru-pds", u("ru-pds", [
        shadow(300, G, 140), p(jar(150, C["gold3"], .7), 260, G), shadow(260, G, 55), p(shield(130, C["vio2"]), 420, G - 74),
        p(hourglass(110, C["ind2"]), 560, 340), p(coin(20), 650, 260)], bg=3)),
    # ---------------------------------------------------------------- Кредиты и долги
    ("/ru/loan-calculator.html", "ru-kredit", u("ru-kredit", [
        shadow(300, G, 130), p(bank(200), 260, G), p(clipboard(150, 190), 460, 300, 1, 4), p(stairs(4, 140, 100, C["vio2"], True), 630, G)], bg=6)),
    ("/ru/pokazatel-dolgovoj-nagruzki.html", "ru-pdn", u("ru-pdn", [
        shadow(320, G, 160), p(scales(220, 10, 140), 290, G), p(credit_card(90, 58, C["coral2"]), 210, 250, 1, -10), p(wallet(100, 70), 370, 220),
        p(meter(64), 580, 290), shadow(580, G, 50)], bg=1)),
    ("/ru/peni-zhku.html", "ru-peni-zhku", u("ru-peni-zhku", [
        shadow(300, G, 140), p(apartment(130, 210), 240, G), p(tap_drop(140), 420, 340), p(bulb(110), 540, 340),
        p(receipt(80, 120), 650, 300, 1, 10)], bg=4)),
    ("/ru/neustojka-po-zozpp.html", "ru-neustojka", u("ru-neustojka", [
        shadow(320, G, 150), p(box(150, C["lav"]), 260, G - 6), p(shield(140, C["ind2"]), 440, G - 80), p(calendar(110, 110, mark=(2, 4), band=C["coral2"]), 610, 290, 1, 6),
        shadow(610, G, 45)], bg=7)),
    ("/ru/procenty-po-395-gk.html", "ru-procenty-395", u("ru-procenty-395", [
        shadow(320, G, 160), p(scales(200, -10, 130), 270, G), p(coin_stack(2), 205, 300, .55), p(coin_stack(4), 335, 270, .55), p(clock(58), 460, 270),
        p(books(130), 610, G)], bg=2)),
    ("/ru/gosposhlina-v-sud.html", "ru-gosposhlina", u("ru-gosposhlina", [
        shadow(320, G, 170), p(ballot_court(220), 300, G), p(gavel(130), 520, 300), p(receipt(80, 120), 650, 320, 1, 8)], bg=0)),
    # ---------------------------------------------------------------- ИП и самозанятые
    ("/ru/nalog-samozanyatogo.html", "ru-samozanyatyj", u("ru-samozanyatyj", [
        shadow(320, G, 150), p(laptop(220), 280, G), p(phone(90, 160), 460, G - 82), p(receipt(80, 120), 580, 290, 1, 8), p(coin(20), 660, 340)], bg=5)),
    ("/ru/usn-ip.html", "ru-usn-ip", u("ru-usn-ip", [
        shadow(320, G, 160), p(shop(200), 270, G), p(scales(170, 8, 120), 500, G), p(coin(18), 640, 250)], bg=3)),
    ("/ru/strahovye-vznosy-rabotodatelya.html", "ru-strahovye-vznosy", u("ru-strahovye-vznosy", [
        shadow(320, G, 160), p(person(140, C["ind2"]), 240, G), p(umbrella(90, C["vio2"]), 240, 250, .9), p(briefcase(130, 96, C["lav"]), 400, G - 52),
        p(coin_stack(4), 580, G), p(arrow(80, C["coral2"], -60, 12), 660, 230)], bg=6)),
    # ---------------------------------------------------------------- Авто и топливо
    ("/ru/transportnyj-nalog.html", "ru-transportnyj-nalog", u("ru-transportnyj-nalog", [
        shadow(300, G, 140), p(car(230, C["vio2"]), 300, G - 10), p(snowflake(22, C["white"]), 170, 140), p(receipt(90, 130), 520, 290, 1, 8), p(calendar(100, 100, mark=(3, 1), band=C["ind"]), 650, 300, 1, -6)], bg=1)),
    ("/ru/nalog-s-prodazhi-avtomobilya.html", "ru-prodazha-avto", u("ru-prodazha-avto", [
        shadow(300, G, 140), p(car(220, C["sky2"]), 290, G - 10), p(tag(100, 64, C["coral"]), 300, 230, 1, -14), p(key_icon(), 500, 300, 1, 25),
        p(coin_stack(3), 640, G)], bg=4)),
    ("/ru/home/fuel-consumption-calculator.html", "ru-rashod-topliva", u("ru-rashod-topliva", [
        p(road(700), 400, 350), p(birches(4, 170), 160, 330, .8), shadow(380, 352, 130), p(car(220, C["ind2"]), 380, 334), p(fuel_pump(160), 620, 350), shadow(620, 352, 45)], bg=7, ground=False)),
    # ---------------------------------------------------------------- ЕГЭ, ОГЭ и оценки
    ("/ru/kalkulyator-ballov-ege.html", "ru-bally-ege", u("ru-bally-ege", [
        shadow(320, G, 150), p(answer_card(150, 190, 4), 260, 290, 1, -4), shadow(260, G, 60), p(chart_card(150, 110, "bars"), 450, 270, 1, 4),
        p(grad_cap(150), 620, 220, .8, -10)], bg=2)),
    ("/ru/minimalnye-bally-ege.html", "ru-minimalnye-bally", u("ru-minimalnye-bally", [
        shadow(320, G, 150), p(ladder(200), 260, G), p(mountain_flag(200), 450, G, .9), p(grad_cap(130), 640, 220, .8, 8)], bg=5)),
    ("/ru/perevod-ballov-oge.html", "ru-bally-oge", u("ru-bally-oge", [
        shadow(320, G, 150), p(exam_sheet(140, 180), 260, 290, 1, -6), shadow(260, G, 60), p(arrow(100, C["vio"], 0, 14), 410, 270), p(badge_star(46), 560, 260),
        p(pencil(120), 660, 330, 1, -50)], bg=0)),
    ("/ru/srednij-ball-attestata.html", "ru-attestat", u("ru-attestat", [
        shadow(320, G, 150), p(scroll_diploma(200), 270, 280, 1, -6), p(seal(28), 320, 320), p(books(150), 500, G), p(star(18, C["gold"]), 640, 220)], bg=6)),
    ("/ru/home/final-grade-calculator.html", "ru-itogovaya-ocenka", u("ru-itogovaya-ocenka", [
        shadow(320, G, 150), p(exam_sheet(140, 180), 280, 290, 1, -6), shadow(280, G, 60), p(target(70), 470, 270), p(pencil(150), 620, 250, 1, -50)], bg=3)),
    # ---------------------------------------------------------------- Здоровье / дети / на каждый день
    ("/ru/bmi-calculator.html", "ru-imt", u("ru-imt", [
        shadow(300, G, 120), p(scales(200, 0, 120), 280, G), p(person(150, C["vio2"]), 460, G), shadow(460, G, 40),
        p(pulse_line(200, C["coral2"]), 610, 200, .8)], bg=1)),
    ("/ru/pregnancy-due-date-calculator.html", "ru-data-rodov", u("ru-data-rodov", [
        shadow(300, G, 130), p(calendar(160, 160, mark=(2, 3), band=C["pink"]), 270, 290, 1, -4), shadow(270, G, 60), p(stroller(170), 500, G),
        p(star(16, C["gold3"]), 650, 180)], bg=7)),
    ("/ru/ovulation-calculator.html", "ru-ovulyaciya", u("ru-ovulyaciya", [
        shadow(340, G, 160), p(cycle_ring(110), 310, 260), p(flower(42, C["pink"], C["gold3"]), 530, 250), p(flower(30, C["lav"], C["coral"]), 620, 330),
        p(heart(22, C["coral"]), 640, 180)], bg=4)),
    ("/ru/christmas-countdown.html", "ru-do-rozhdestva", u("ru-do-rozhdestva", [
        shadow(280, G, 130), p(xmas_tree(220), 270, G), p(matryoshka(110, C["coral2"], C["vio"]), 420, G), p(gift(90, C["sky2"], C["paper"]), 520, G - 10),
        p(calendar(110, 110, mark=(3, 3), band=C["vio"]), 650, 290, 1, 6), p(snowflake(18), 150, 170), p(snowflake(14), 700, 150)], bg=2)),
    ("/ru/age-calculator.html", "ru-vozrast", u("ru-vozrast", [
        shadow(320, G, 140), p(gift(130, C["sky2"], C["coral"]), 280, G - 10), p(balloon(44, C["vio2"]), 190, 170), p(balloon(38, C["pink"]), 370, 150),
        p(calendar(140, 140, mark=(3, 1), band=C["vio"]), 560, 280, 1, -6), shadow(560, G, 60)], bg=5)),
    ("/ru/travel-budget-calculator.html", "ru-puteshestvie", u("ru-puteshestvie", [
        shadow(330, G, 200), p(dome_tower(220), 250, G), p(suitcase(100, 130, C["coral2"]), 430, G - 76), shadow(430, G, 50),
        p(plane(.8, C["ind2"]), 560, 160), p(wallet(110, 76), 630, 340)], bg=3)),
    ("/ru/electricity-cost-calculator.html", "ru-elektrichestvo", u("ru-elektrichestvo", [
        shadow(300, G, 140), p(bulb(170), 250, 320), p(plug(120), 390, 300, 1, 20), p(meter(66), 540, 290), shadow(540, G, 50),
        p(bolt(76, C["gold"]), 650, 220), p(snowflake(20, C["lav"]), 640, 340)], bg=6)),
    ("/ru/word-counter.html", "ru-schetchik-slov", u("ru-schetchik-slov", [
        shadow(320, G, 150), p(lined_paper(220, 240), 290, 300, .9, -4), p(magnifier(52), 470, 260), p(tally(4), 600, 330), p(ushanka(90), 640, 200, .8)], bg=0)),
    ("/ru/stopwatch.html", "ru-sekundomer", u("ru-sekundomer", [
        shadow(300, G, 130), p(stopwatch(105), 290, 270), p(birches(3, 200), 540, G), sparkle(670, 140, 14, C["gold3"])], bg=4)),
]
