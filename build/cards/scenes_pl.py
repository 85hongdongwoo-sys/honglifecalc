"""Polska (/pl/) card scenes — 2026-12-24. Same rules as scenes_intl.py: no text, no numbers, no faces,
blue-violet palette, no brown/green, a different scene for every card.
Polish props (only in this file): Palace of Culture tower silhouette, colourful tenement row with attic parapets (kamienice),
white stork on a chimney nest, paper-cut folk rosette (wycinanka), city tram, Tatra peaks, glass Christmas baubles,
amber-yellow złoty coin with a small crown, Baltic sailboat.
render: python3 /tmp/pl_work/render_pl.py [--write]  (re-reads card_images.json right before writing; other agents write it too)"""
from lib import *
from scenes_intl import cup, basket, apartment, stroller, cash_register, seal, laptop
from scenes_br import key_icon
from scenes_dk import baby_bottle, bridge, ruler_h, rain_cloud, socket_clock

SHEET = "/home/claude/redesign_shots/cards_sheet_pl.png"
COLS = 6
p = place
G = 392


def u(key, parts, **kw):
    return lambda: scene(key, parts, **kw)


# ---------------------------------------------------------------- Polish objects (no text)
def zloty(r=30):
    """coin with a ring and a small crown in the middle (no digits)"""
    return (f'<circle r="{r}" fill="{C["gold2"]}" cy="{r*.12:.1f}"/><circle r="{r}" fill="{C["gold3"]}"/>'
            f'<circle r="{r*.82:.0f}" fill="none" stroke="{C["paper"]}" stroke-width="2.5" opacity=".85"/>'
            f'<path d="M{-r*.36:.1f} {r*.18:.1f}L{-r*.42:.1f} {-r*.22:.1f}L{-r*.18:.1f} {-r*.04:.1f}L0 {-r*.34:.1f}L{r*.18:.1f} {-r*.04:.1f}L{r*.42:.1f} {-r*.22:.1f}L{r*.36:.1f} {r*.18:.1f}z" fill="{C["gold2"]}"/>')


def palace(h=300, col=None):
    """stepped tower with spire (Palace of Culture silhouette)"""
    col = col or C["lav"]
    w = h * .5
    out = [f'<rect x="{-w/2:.0f}" y="{-h*.32:.0f}" width="{w:.0f}" height="{h*.32:.0f}" fill="{col}"/>',
           f'<rect x="{-w*.34:.0f}" y="{-h*.5:.0f}" width="{w*.68:.0f}" height="{h*.2:.0f}" fill="{col}"/>',
           f'<rect x="{-w*.22:.0f}" y="{-h*.68:.0f}" width="{w*.44:.0f}" height="{h*.2:.0f}" fill="{col}"/>',
           f'<rect x="{-w*.13:.0f}" y="{-h*.8:.0f}" width="{w*.26:.0f}" height="{h*.14:.0f}" fill="{col}"/>',
           f'<path d="M{-w*.06:.0f} {-h*.8:.0f}L0 {-h:.0f}L{w*.06:.0f} {-h*.8:.0f}z" fill="{col}"/>']
    for k in range(4):
        for j in range(5):
            out.append(f'<rect x="{-w*.42 + j*w*.18:.0f}" y="{-h*.28 + k*h*.065:.0f}" width="{w*.08:.0f}" height="{h*.035:.0f}" fill="{C["paper"]}" opacity=".7"/>')
    for k in range(3):
        out.append(f'<rect x="{-w*.03:.0f}" y="{-h*.64 + k*h*.05:.0f}" width="{w*.06:.0f}" height="{h*.03:.0f}" fill="{C["paper"]}" opacity=".7"/>')
    return ''.join(out)


def kamienice(n=4, w=64, seed=1):
    """tenement row: flat-front houses with attic parapets (crenel tops) in pastel colours"""
    import random
    r = random.Random(seed)
    cols = [C["pink"], C["sky"], C["gold3"], C["lav"], C["coral"], C["lilac"]]
    out = []
    x0 = -n * w / 2
    for i in range(n):
        x = x0 + i * w
        hh = r.choice([140, 156, 172])
        col = cols[(i + seed) % len(cols)]
        out.append(f'<rect x="{x+1:.0f}" y="{-hh}" width="{w-2}" height="{hh}" fill="{col}"/>')
        for c in range(4):  # parapet teeth
            out.append(f'<rect x="{x+3+c*(w-6)/4:.0f}" y="{-hh-16}" width="{(w-6)/8:.0f}" height="16" fill="{col}"/>')
        out.append(f'<rect x="{x+1:.0f}" y="{-hh}" width="{w-2}" height="6" fill="{C["paper"]}" opacity=".6"/>')
        for k in range(3):
            for j in range(3):
                out.append(f'<rect x="{x+8+j*(w-16)/3:.0f}" y="{-hh+18+k*38}" width="{(w-16)/3-6:.0f}" height="22" rx="7" fill="{C["paper"]}" opacity=".92"/>')
        out.append(f'<path d="M{x+w/2-10:.0f} 0v-24a10 10 0 0 1 20 0v24z" fill="{C["ink2"]}"/>')
    return ''.join(out)


def stork(s=1.0):
    """white stork standing on one leg (bird silhouette, no face details)"""
    return (f'<g transform="scale({s})">'
            f'<path d="M0 -60L0 0M0 -60L-14 -30" stroke="{C["coral2"]}" stroke-width="4" fill="none" stroke-linecap="round"/>'
            f'<path d="M-40 -96Q-6 -120 34 -100Q46 -84 26 -70Q-10 -58 -40 -78z" fill="{C["white"]}" stroke="{C["lav"]}" stroke-width="2"/>'
            f'<path d="M-40 -96Q-10 -84 26 -70L4 -64Q-24 -66 -44 -82z" fill="{C["ink"]}"/>'
            f'<path d="M24 -96Q34 -130 44 -146" stroke="{C["white"]}" stroke-width="11" fill="none" stroke-linecap="round"/>'
            f'<circle cx="46" cy="-148" r="9" fill="{C["white"]}"/>'
            f'<path d="M52 -150L86 -140L52 -144z" fill="{C["coral2"]}"/></g>')


def chimney_nest(w=110):
    return (f'<rect x="{-w*.25:.0f}" y="{-w*.9:.0f}" width="{w*.5:.0f}" height="{w*.9:.0f}" fill="{C["coral"]}"/>'
            f'<path d="M{-w*.25:.0f} {-w*.6:.0f}h{w*.5:.0f}M{-w*.25:.0f} {-w*.3:.0f}h{w*.5:.0f}" stroke="{C["paper"]}" stroke-width="3" opacity=".6"/>'
            f'<ellipse cy="{-w*.92:.0f}" rx="{w*.5:.0f}" ry="{w*.13:.0f}" fill="{C["gold2"]}"/>'
            f'<path d="M{-w*.5:.0f} {-w*.94:.0f}l{w*.2:.0f} -8M{-w*.2:.0f} {-w*.98:.0f}l{w*.25:.0f} 6M{w*.1:.0f} {-w*.97:.0f}l{w*.3:.0f} -6" stroke="{C["gold3"]}" stroke-width="3"/>')


def wycinanka(r=60, a=None, b=None, c=None):
    """paper-cut folk rosette: layered petals in a ring"""
    a = a or C["vio2"]; b = b or C["pink"]; c = c or C["sky2"]
    out = []
    for i in range(12):
        ang = i * 30
        out.append(f'<g transform="rotate({ang})"><path d="M0 0Q{r*.22:.1f} {-r*.5:.1f} 0 {-r:.1f}Q{-r*.22:.1f} {-r*.5:.1f} 0 0z" fill="{a if i % 2 else c}"/></g>')
    for i in range(8):
        out.append(f'<g transform="rotate({i*45+22})"><path d="M0 0Q{r*.16:.1f} {-r*.32:.1f} 0 {-r*.62:.1f}Q{-r*.16:.1f} {-r*.32:.1f} 0 0z" fill="{b}"/></g>')
    out.append(f'<circle r="{r*.24:.1f}" fill="{C["gold3"]}"/><circle r="{r*.12:.1f}" fill="{C["coral2"]}"/>')
    return ''.join(out)


def tram(w=260, col=None):
    """two-section city tram with pantograph"""
    col = col or C["vio2"]
    h = w * .32
    return (f'<path d="M{-w*.1:.0f} {-h-4:.0f}l{w*.08:.0f} -24l{w*.08:.0f} 24" stroke="{C["ink2"]}" stroke-width="4" fill="none"/>'
            f'<rect x="{-w/2:.0f}" y="{-h-6:.0f}" width="{w:.0f}" height="{h:.0f}" rx="16" fill="{col}"/>'
            f'<rect x="{-w/2:.0f}" y="{-h*.4-6:.0f}" width="{w:.0f}" height="{h*.16:.0f}" fill="{C["gold3"]}"/>'
            + ''.join(f'<rect x="{-w/2+12 + i*w*.155:.0f}" y="{-h+6:.0f}" width="{w*.12:.0f}" height="{h*.34:.0f}" rx="5" fill="{C["paper"]}" opacity=".92"/>' for i in range(6)) +
            f'<path d="M0 {-h-6:.0f}v{h:.0f}" stroke="{C["ink2"]}" stroke-width="3" opacity=".5"/>'
            f'<circle cx="{-w*.32:.0f}" cy="-4" r="10" fill="{C["ink"]}"/><circle cx="{-w*.18:.0f}" cy="-4" r="10" fill="{C["ink"]}"/>'
            f'<circle cx="{w*.18:.0f}" cy="-4" r="10" fill="{C["ink"]}"/><circle cx="{w*.32:.0f}" cy="-4" r="10" fill="{C["ink"]}"/>'
            f'<path d="M{-w*.6:.0f} 6H{w*.6:.0f}" stroke="{C["ink2"]}" stroke-width="4"/>')


def tatry(w=520):
    """Tatra peaks with snow caps"""
    return (f'<path d="M{-w/2:.0f} 0L{-w*.3:.0f} {-w*.24:.0f}L{-w*.18:.0f} {-w*.14:.0f}L0 {-w*.38:.0f}L{w*.14:.0f} {-w*.2:.0f}L{w*.26:.0f} {-w*.3:.0f}L{w/2:.0f} 0z" fill="{C["lav"]}"/>'
            f'<path d="M{-w*.06:.0f} {-w*.29:.0f}L0 {-w*.38:.0f}L{w*.06:.0f} {-w*.3:.0f}L{w*.02:.0f} {-w*.27:.0f}z" fill="{C["white"]}"/>'
            f'<path d="M{w*.22:.0f} {-w*.26:.0f}L{w*.26:.0f} {-w*.3:.0f}L{w*.31:.0f} {-w*.25:.0f}z" fill="{C["white"]}"/>'
            f'<path d="M{-w*.34:.0f} {-w*.2:.0f}L{-w*.3:.0f} {-w*.24:.0f}L{-w*.26:.0f} {-w*.2:.0f}z" fill="{C["white"]}"/>')


def bombka(r=34, col=None, band=None):
    """glass Christmas bauble with cap and stripe"""
    col = col or C["vio2"]; band = band or C["gold3"]
    return (f'<path d="M0 {-r-22:.0f}v-18" stroke="{C["ink2"]}" stroke-width="2"/>'
            f'<rect x="-8" y="{-r-14:.0f}" width="16" height="12" rx="3" fill="{C["gold2"]}"/>'
            f'<circle r="{r}" fill="{col}"/><path d="M{-r:.0f} 0Q0 {r*.4:.0f} {r:.0f} 0" stroke="{band}" stroke-width="6" fill="none"/>'
            f'<circle cx="{-r*.35:.0f}" cy="{-r*.35:.0f}" r="{r*.18:.0f}" fill="{C["white"]}" opacity=".7"/>')


def sailboat(w=150, col=None):
    col = col or C["vio2"]
    return (f'<path d="M{-w/2:.0f} -14h{w:.0f}l-{w*.16:.0f} 22h-{w*.68:.0f}z" fill="{C["ink2"]}"/>'
            f'<path d="M0 -14V{-w*1.05:.0f}" stroke="{C["ink"]}" stroke-width="4"/>'
            f'<path d="M5 {-w*1.0:.0f}L{w*.42:.0f} -22H5z" fill="{C["paper"]}"/>'
            f'<path d="M-5 {-w*.85:.0f}L{-w*.34:.0f} -22H-5z" fill="{col}"/>')


def sea(w=700):
    return (f'<rect x="{-w/2}" y="0" width="{w}" height="34" rx="14" fill="{C["sky"]}" opacity=".6"/>'
            f'<path d="M{-w*.42:.0f} 18h70M{-w*.08:.0f} 20h90M{w*.24:.0f} 15h60" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".8"/>')


def snowflake(r=20, col=None):
    col = col or C["white"]
    return ''.join(f'<g transform="rotate({a})"><path d="M0 0V{-r}M0 {-r*.6:.0f}l{r*.25:.0f} {-r*.25:.0f}M0 {-r*.6:.0f}l{-r*.25:.0f} {-r*.25:.0f}" stroke="{col}" stroke-width="3" stroke-linecap="round"/></g>' for a in range(0, 360, 60))


def thermometer_l4(h=150):
    """thermometer for sick leave"""
    return (f'<rect x="-12" y="{-h:.0f}" width="24" height="{h-20:.0f}" rx="12" fill="{C["paper"]}" stroke="{C["lav"]}" stroke-width="3"/>'
            f'<rect x="-5" y="{-h*.6:.0f}" width="10" height="{h*.6-20:.0f}" fill="{C["coral2"]}"/>'
            f'<circle cy="-18" r="20" fill="{C["coral2"]}"/>'
            + ''.join(f'<path d="M12 {-h+20+i*18:.0f}h10" stroke="{C["lav"]}" stroke-width="3"/>' for i in range(5)))


def bed_rest(w=240):
    return (f'<rect x="{-w/2:.0f}" y="{-w*.24:.0f}" width="{w:.0f}" height="{w*.14:.0f}" rx="10" fill="{C["lav2"]}"/>'
            f'<rect x="{-w/2:.0f}" y="{-w*.42:.0f}" width="14" height="{w*.42:.0f}" rx="6" fill="{C["ind2"]}"/>'
            f'<rect x="{w/2-14:.0f}" y="{-w*.3:.0f}" width="14" height="{w*.3:.0f}" rx="6" fill="{C["ind2"]}"/>'
            f'<rect x="{-w*.44:.0f}" y="{-w*.32:.0f}" width="{w*.24:.0f}" height="{w*.1:.0f}" rx="12" fill="{C["paper"]}"/>'
            f'<path d="M{-w*.16:.0f} {-w*.24:.0f}Q{w*.1:.0f} {-w*.36:.0f} {w*.42:.0f} {-w*.24:.0f}z" fill="{C["sky2"]}"/>')


def aurora(w=520):
    """northern lights: soft translucent ribbons in pink and lavender"""
    out = []
    for i, (col, op, dy) in enumerate(((C["pink"], .55, 0), (C["lav2"], .6, 34), (C["sky"], .45, 66))):
        out.append(f'<path d="M{-w/2:.0f} {dy}Q{-w*.25:.0f} {dy-70} 0 {dy-20}T{w/2:.0f} {dy-40}L{w/2:.0f} {dy+30}Q{w*.25:.0f} {dy+10} 0 {dy+40}T{-w/2:.0f} {dy+40}z" fill="{col}" opacity="{op}"/>')
    return ''.join(out)


def laptop_b2b():
    return laptop(220)


# ---------------------------------------------------------------- scenes
SCENES = [
    # ---------------------------------------------------------------- Praca i wynagrodzenie
    ("/pl/wynagrodzenie/kalkulator-wynagrodzen.html", "pl-brutto-netto", u("pl-brutto-netto", [
        p(palace(230, C["lav2"]), 640, G), shadow(300, G, 150), p(wallet(170, 118), 280, G - 60), p(banknote(150, 80, C["vio2"]), 300, 215, 1, -10),
        p(zloty(26), 450, 330), p(zloty(20), 500, 290)], bg=0)),
    ("/pl/wynagrodzenie/", "pl-tabele-brutto-netto", u("pl-tabele-brutto-netto", [
        shadow(320, G, 160), p(chart_card(220, 160, "bars"), 290, 290, 1, -3), p(coin_stack(4), 490, G), p(zloty(24), 600, 300),
        p(pencil(150), 640, 220, 1, -30)], bg=4)),
    ("/pl/kalkulator-nadgodzin.html", "pl-nadgodziny", u("pl-nadgodziny", [
        p(kamienice(3, 60, 2), 600, G), shadow(280, G, 140), p(alarm_clock(70), 260, 270), p(moon(34, C["gold3"]), 140, 120),
        p(briefcase(130, 92, C["vio"]), 400, G - 46)], bg=7)),
    ("/pl/kalkulator-dodatku-nocnego.html", "pl-dodatek-nocny", u("pl-dodatek-nocny", [
        p(kamienice(4, 56, 4), 250, G), p(moon(46, C["gold3"]), 560, 130), p(star(14, C["white"]), 650, 210), p(star(10, C["white"]), 470, 90),
        shadow(560, G, 70), p(time_clock(130), 560, G - 4)], bg=3)),
    ("/pl/kalkulator-odprawy.html", "pl-odprawa", u("pl-odprawa", [
        shadow(300, G, 140), p(box(170, C["lav"]), 280, G), p(envelope(140, 94, C["vio2"]), 480, 300, 1, -8), p(zloty(24), 620, 350),
        p(doc(110, 140, 4, C["paper2"], C["coral2"]), 610, 230, 1, 10)], bg=5)),
    ("/pl/placa-minimalna-2027.html", "pl-placa-minimalna", u("pl-placa-minimalna", [
        shadow(300, G, 140), p(stairs(5, 200, 140, C["ind2"], False), 290, G), p(zloty(30), 470, 240), p(arrow(100, C["coral2"], -40, 14), 560, 260),
        p(calendar(110, 110, mark=(0, 0), band=C["vio2"]), 640, 330, 1, 6)], bg=1)),
    ("/pl/kalkulator-godzin-pracy.html", "pl-godziny-pracy", u("pl-godziny-pracy", [
        shadow(300, G, 140), p(punch_card(120, 160), 260, 300, 1, -6), p(clock(70), 440, 260), p(tram(220, C["ind2"]), 600, G, .8)], bg=6)),
    # ---------------------------------------------------------------- Podatki i VAT
    ("/pl/kalkulator-vat.html", "pl-vat", u("pl-vat", [
        shadow(300, G, 150), p(cash_register(200), 280, G), p(tag(110, 70, C["vio"]), 490, 240, 1, -12), p(tag(80, 52, C["pink"]), 590, 320, 1, 10),
        p(receipt(84, 130), 660, 230, 1, 8)], bg=2)),
    ("/pl/kalkulator-pcc.html", "pl-pcc", u("pl-pcc", [
        shadow(280, G, 130), p(kamienice(2, 70, 1), 270, G), p(doc(130, 170, 4, C["paper2"], C["ind"]), 470, 290, 1, 6), p(seal(26), 505, 335),
        p(key_icon(), 630, 280, 1, -14)], bg=4)),
    ("/pl/kalkulator-ulgi-na-dzieci.html", "pl-ulga-na-dzieci", u("pl-ulga-na-dzieci", [
        shadow(300, G, 150), p(family(), 280, G), p(doc(120, 160, 4, C["paper2"], C["vio2"]), 480, 300, 1, -6), p(heart(26, C["pink"]), 610, 210),
        p(zloty(22), 620, 330)], bg=6)),
    ("/pl/lokata/podatek-belki-jak-liczyc.html", "pl-podatek-belki", u("pl-podatek-belki", [
        shadow(300, G, 140), p(jar(150, C["gold3"], .65), 270, G), p(scissors(), 420, 230, .9, -20), p(pie(56, (.19, .81), [C["coral2"], C["lav2"]]), 560, 300),
        p(zloty(22), 660, 220)], bg=0)),
    # ---------------------------------------------------------------- ZUS i świadczenia
    ("/pl/kalkulator-chorobowego.html", "pl-chorobowe", u("pl-chorobowe", [
        shadow(320, G, 170), p(bed_rest(240), 300, G), p(thermometer_l4(150), 500, G - 4), p(cup(90), 610, G), shadow(610, G, 40),
        p(calendar(100, 100, mark=(1, 1), band=C["coral2"]), 170, 190, 1, -8)], bg=7)),
    ("/pl/kalkulator-zasilku-macierzynskiego.html", "pl-macierzynski", u("pl-macierzynski", [
        p(chimney_nest(90), 620, G), p(stork(.72), 628, G - 84), shadow(620, G, 50), shadow(300, G, 140), p(stroller(190), 290, G),
        p(heart(24, C["pink"]), 200, 170), p(zloty(22), 450, 330)], bg=1)),
    ("/pl/zasilek/", "pl-zasilek", u("pl-zasilek", [
        shadow(300, G, 130), p(briefcase(150, 106, C["vio"]), 270, G - 58), p(umbrella(110, C["sky2"]), 290, 230), p(rain_cloud(130), 290, 110),
        p(calendar(110, 110, mark=(2, 3), band=C["vio2"]), 500, 310, 1, -4), p(coin_stack(3), 640, G)], bg=3)),
    ("/pl/benefits/", "pl-swiadczenia", u("pl-swiadczenia", [
        shadow(300, G, 150), p(umbrella(125, C["ind2"]), 300, 335), p(family(), 300, G), p(shield(130, C["vio2"]), 560, 330), shadow(560, G, 50),
        p(wycinanka(40), 660, 170)], bg=5)),
    # ---------------------------------------------------------------- B2B i umowy
    ("/pl/kalkulator-b2b.html", "pl-b2b", u("pl-b2b", [
        p(palace(250, C["lav2"]), 130, G), shadow(400, G, 170), p(laptop(220), 400, G), p(cup(80), 560, G), shadow(560, G, 36),
        p(pie(50, (.6, .25, .15), [C["vio2"], C["sky2"], C["pink"]]), 640, 220)], bg=2)),
    ("/pl/umowa-zlecenie-kalkulator.html", "pl-umowa-zlecenie", u("pl-umowa-zlecenie", [
        shadow(320, G, 150), p(doc(150, 190, 5, C["paper2"], C["vio"]), 280, 290, 1, -5), p(pen(170), 330, 260, 1, 35),
        p(doc(120, 150, 4, C["paper2"], C["coral2"]), 500, 300, 1, 7), p(zloty(24), 640, 330)], bg=4)),
    ("/pl/b2b/skladka-zdrowotna-2026-jdg.html", "pl-skladka-zdrowotna", u("pl-skladka-zdrowotna", [
        shadow(300, G, 140), p(shield(150, C["ind2"]), 280, 330), p(heart(32, C["coral2"]), 280, 270), p(calendar(120, 120, mark=(0, 3), band=C["sky2"]), 470, 300, 1, 5),
        p(coin_stack(3), 620, G)], bg=6)),
    # ---------------------------------------------------------------- Mieszkanie i kredyt
    ("/pl/kalkulator-kredytu-hipotecznego.html", "pl-kredyt-hipoteczny", u("pl-kredyt-hipoteczny", [
        shadow(360, G, 200), p(kamienice(3, 66, 3), 270, G), p(bank(150), 520, G), p(key_icon(), 590, 200, .9, -18),
        p(calendar(90, 90, mark=(1, 2), band=C["vio2"]), 650, 330, 1, 6)], bg=0)),
    ("/pl/kredyt-hipoteczny/raty-rowne-czy-malejace.html", "pl-raty", u("pl-raty", [
        shadow(380, G, 200), p(stairs(5, 200, 140, C["vio2"], True), 260, G), p(chart_card(170, 120, "bars"), 500, 280, 1, 3),
        p(scales(150, -6, 100), 650, G, .8)], bg=3)),
    ("/pl/money/kalkulator-wkladu-wlasnego.html", "pl-wklad-wlasny", u("pl-wklad-wlasny", [
        shadow(270, G, 120), p(house(160, C["lav2"], C["ind"]), 260, G), p(jar(130, C["gold3"], .5), 450, G), shadow(450, G, 45),
        p(pie(56, (.2, .8), [C["coral2"], C["lav2"]]), 610, 260), p(zloty(22), 620, 360)], bg=7)),
    ("/pl/money/kalkulator-ceny-za-m2.html", "pl-cena-m2", u("pl-cena-m2", [
        shadow(320, G, 150), p(map_card(230, 150), 290, 285, 1, -4), p(pin(96, C["coral2"]), 320, 250), p(ruler_h(), 540, 360, .9, -8),
        p(palace(170, C["lav"]), 650, G)], bg=5)),
    ("/pl/money/kalkulator-podzialu-czynszu.html", "pl-podzial-czynszu", u("pl-podzial-czynszu", [
        shadow(360, G, 180), p(apartment(140, 220), 260, G), p(zloty(20), 470, 330), p(zloty(20), 530, 330), p(zloty(20), 590, 330),
        p(pie(60, (.34, .33, .33), [C["vio2"], C["sky"], C["pink"]]), 540, 200)], bg=1)),
    # ---------------------------------------------------------------- Oszczędności i lokaty
    ("/pl/kalkulator-lokat.html", "pl-lokata", u("pl-lokata", [
        shadow(300, G, 140), p(bank(170), 260, G), p(piggy(150, C["pink"]), 470, 350), shadow(470, G, 70), p(zloty(24), 470, 230),
        p(hourglass(90, C["vio2"]), 640, 340)], bg=2)),
    ("/pl/kalkulator-procentu-skladanego.html", "pl-procent-skladany", u("pl-procent-skladany", [
        shadow(380, G, 200), p(coin_tree(240), 300, G), p(chart_card(180, 130, "line"), 520, 270, 1, 4), p(hourglass(100, C["vio2"]), 660, 340)], bg=6)),
    ("/pl/kalkulator-celu-oszczednosciowego.html", "pl-cel-oszczednosciowy", u("pl-cel-oszczednosciowy", [
        p(tatry(560), 400, G), shadow(250, G, 90), p(mountain_flag(170), 560, G - 120, .8), p(target(70), 240, 280), p(dart(120), 290, 240, 1, -30),
        p(zloty(22), 660, 330)], bg=4)),
    ("/pl/kalkulator-poduszki-finansowej.html", "pl-poduszka-finansowa", u("pl-poduszka-finansowa", [
        shadow(300, G, 150), p(lifebuoy(70), 270, 290), p(jar(140, C["lav"], .6), 450, G), shadow(450, G, 50), p(rain_cloud(120), 300, 130),
        p(umbrella(80, C["vio2"]), 620, 300)], bg=0)),
    ("/pl/kalkulator-inflacji.html", "pl-inflacja", u("pl-inflacja", [
        shadow(300, G, 140), p(basket(200), 280, G), p(balloon(46, C["coral"]), 440, 160), p(arrow(110, C["vio"], -50, 16), 540, 270),
        p(tag(84, 54, C["lav"]), 650, 330, 1, -10)], bg=3)),
    # ---------------------------------------------------------------- Kredyty i budżet
    ("/pl/kalkulator-kredytu-gotowkowego.html", "pl-kredyt-gotowkowy", u("pl-kredyt-gotowkowy", [
        shadow(300, G, 130), p(credit_card(160, 102, C["vio2"]), 260, 290, 1, -10), p(banknote(150, 80, C["sky2"]), 440, 250, 1, 8),
        p(calculator(100, 136), 620, 330, 1, 8), shadow(620, G, 45)], bg=5)),
    ("/pl/kalkulator-budzetu-50-30-20.html", "pl-budzet-50-30-20", u("pl-budzet-50-30-20", [
        shadow(380, G, 200), p(envelope(150, 100, C["vio"]), 220, 330, 1, -6), p(envelope(120, 80, C["sky2"]), 390, 340, 1, 4),
        p(envelope(96, 64, C["pink"]), 530, 350, 1, -3), p(wycinanka(56), 640, 200)], bg=1)),
    ("/pl/money/kalkulator-konsolidacji-kredytow.html", "pl-konsolidacja", u("pl-konsolidacja", [
        shadow(320, G, 160), p(credit_card(110, 70, C["sky2"]), 200, 220, 1, -16), p(credit_card(110, 70, C["pink"]), 220, 290, 1, 6),
        p(credit_card(110, 70, C["lav"]), 200, 350, 1, -4), p(arrow(120, C["vio"], 0, 16), 370, 290), p(envelope(130, 88, C["ind2"]), 560, 320, 1, 4)], bg=7)),
    # ---------------------------------------------------------------- Samochód
    ("/pl/kalkulator-kosztow-paliwa.html", "pl-koszty-paliwa", u("pl-koszty-paliwa", [
        p(tatry(500), 230, 345), p(road(700), 400, 350), shadow(420, 352, 120), p(car(220, C["ind2"]), 420, 334), p(fuel_pump(160), 640, 350)], bg=2, ground=False)),
    ("/pl/home/kalkulator-spalania.html", "pl-spalanie", u("pl-spalanie", [
        shadow(300, G, 140), p(meter(76), 230, 290), p(droplet(36, C["sky2"]), 370, 220), shadow(500, G, 100), p(car(190, C["vio2"]), 500, G - 6),
        p(pin(80, C["coral2"]), 650, 300)], bg=6)),
    # ---------------------------------------------------------------- Przydatne narzędzia
    ("/pl/kalkulator-dni-miedzy-datami.html", "pl-dni-miedzy-datami", u("pl-dni-miedzy-datami", [
        shadow(400, G, 220), p(calendar(140, 140, mark=(0, 1), band=C["sky2"]), 230, 280, 1, -6), p(bridge(220), 400, 300),
        p(calendar(140, 140, mark=(3, 4), band=C["vio2"]), 570, 280, 1, 6)], bg=4)),
    ("/pl/dni-wolne-2027.html", "pl-dni-wolne", u("pl-dni-wolne", [
        p(sea(700), 400, 362), shadow(300, 362, 110), p(beach_chair(), 300, 362), p(sailboat(130), 560, 362), p(sun(36), 620, 120),
        p(calendar(100, 100, mark=(2, 2), band=C["coral2"]), 170, 200, 1, -8)], bg=1, ground=False)),
    ("/pl/ile-dni-do-swiat.html", "pl-dni-do-swiat", u("pl-dni-do-swiat", [
        shadow(290, G, 130), p(xmas_tree(220), 260, G), p(bombka(36, C["vio2"]), 450, 200), p(bombka(28, C["coral2"], C["paper"]), 540, 260),
        p(bombka(32, C["sky2"]), 630, 190), p(gift(110, C["pink"], C["vio"]), 560, G - 10), p(snowflake(16), 150, 140)], bg=7)),
    ("/pl/przelicznik-walut.html", "pl-kursy-walut", u("pl-kursy-walut", [
        shadow(320, G, 150), p(globe(80), 270, 290), p(banknote(130, 70, C["vio2"]), 450, 250, 1, -8), p(banknote(130, 70, C["sky2"]), 470, 320, 1, 6),
        p(zloty(26), 630, 300), p(arrow(80, C["coral2"], 0, 12), 560, 200)], bg=3)),
    ("/pl/zorza-polarna-prognoza.html", "pl-zorza", u("pl-zorza", [
        p(sea(700), 400, 362), p(sailboat(110, C["lav"]), 520, 362), p(moon(28, C["gold3"]), 640, 110), p(star(12, C["white"]), 200, 90),
        p(star(9, C["white"]), 330, 140), p(aurora(520), 380, 230)], bg=0, ground=False)),
    ("/pl/kalkulator-zuzycia-pradu.html", "pl-zuzycie-pradu", u("pl-zuzycie-pradu", [
        shadow(320, G, 150), p(washing_machine(140), 250, G), p(plug(110), 400, 300, 1, -15), p(meter(62), 540, 280), shadow(540, G, 50),
        p(bolt(70, C["gold"]), 650, 230)], bg=5)),
    ("/pl/kalkulator-kosztow-podrozy.html", "pl-koszty-podrozy", u("pl-koszty-podrozy", [
        p(kamienice(5, 56, 6), 260, G), shadow(570, G, 70), p(suitcase(110, 140, C["vio"]), 570, G - 80), p(plane(.75, C["ind2"]), 610, 130),
        p(map_card(130, 90), 430, 120, .8, -6)], bg=6)),
    ("/pl/kalkulator-wieku.html", "pl-wiek", u("pl-wiek", [
        shadow(300, G, 130), p(gift(130, C["vio2"], C["coral"]), 300, G - 10), p(balloon(42, C["sky2"]), 170, 230), p(balloon(34, C["pink"]), 430, 190),
        p(calendar(130, 130, mark=(2, 1), band=C["coral2"]), 560, 300, 1, 5), shadow(560, G, 55)], bg=2)),
    # ---------------------------------------------------------------- Szkoła i egzaminy
    ("/pl/kalkulator-punktow-do-liceum.html", "pl-punkty-do-liceum", u("pl-punkty-do-liceum", [
        shadow(320, G, 150), p(answer_card(150, 190, 4), 260, 290, 1, -5), p(books(170), 450, G), p(star(22, C["gold3"]), 470, 220),
        p(apartment(110, 190), 640, G)], bg=1)),
    ("/pl/kalkulator-punktow-rekrutacyjnych.html", "pl-punkty-na-studia", u("pl-punkty-na-studia", [
        shadow(320, G, 150), p(grad_cap(170), 270, 250, .9, -8), p(books(180), 270, G), p(palace(220, C["lav"]), 520, G), p(star(18, C["gold3"]), 650, 180)], bg=3)),
    ("/pl/kalkulator-zdania-matury.html", "pl-matura", u("pl-matura", [
        shadow(320, G, 150), p(exam_sheet(140, 180), 260, 290, 1, 6), shadow(260, G, 60), p(mountain_flag(200), 480, G), p(alarm_clock(46), 640, 320)], bg=5)),
    ("/pl/kalkulator-sredniej-ocen.html", "pl-srednia-ocen", u("pl-srednia-ocen", [
        shadow(320, G, 150), p(chart_card(170, 120, "bars"), 270, 290, 1, -4), p(doc(130, 170, 4, C["paper2"], C["vio2"], True), 470, 290, 1, 5),
        p(star(20, C["gold3"]), 640, 180), p(pencil(130), 630, 330, 1, -40)], bg=0)),
    ("exam:pl/egzamin-wstepny-aplikacje", "pl-aplikacje", u("pl-aplikacje", [
        shadow(320, G, 170), p(scales(220, -6, 150), 300, G), p(books(160), 520, G), p(answer_card(110, 140, 7), 640, 290, 1, 8)], bg=4)),
    ("exam:pl/makler-papierow-wartosciowych", "pl-makler", u("pl-makler", [
        shadow(320, G, 170), p(chart_card(210, 150, "line"), 290, 280, 1, -3), p(palace(200, C["lav2"]), 520, G), p(answer_card(110, 140, 2), 650, 300, 1, 8)], bg=6)),
    # ---------------------------------------------------------------- Zdrowie / dziecko / inwestycje / matematyka
    ("/pl/kalkulator-bmi.html", "pl-bmi", u("pl-bmi", [
        shadow(320, G, 150), p(scales(200, 6, 120), 260, G), p(person(150, C["ind2"]), 450, G), shadow(450, G, 40), p(tatry(260), 630, G)], bg=7)),
    ("/pl/kalkulator-owulacji.html", "pl-owulacja", u("pl-owulacja", [
        shadow(340, G, 160), p(calendar(150, 150, mark=(2, 2), band=C["pink"]), 270, 290, 1, -4), p(wycinanka(44), 480, 230),
        p(heart(26, C["coral"]), 600, 170), p(flower(30, C["pink"], C["vio2"]), 620, 320)], bg=2)),
    ("/pl/pregnancy-due-date-calculator.html", "pl-termin-porodu", u("pl-termin-porodu", [
        p(chimney_nest(90), 640, G), p(stork(.72), 648, G - 84), shadow(640, G, 50), shadow(290, G, 140), p(stroller(190), 280, G),
        p(calendar(120, 120, mark=(3, 2), band=C["sky2"]), 470, 300, 1, 4), shadow(470, G, 50)], bg=3)),
    ("/pl/health/siatki-centylowe-niemowlat.html", "pl-siatki-centylowe", u("pl-siatki-centylowe", [
        shadow(320, G, 150), p(chart_card(190, 140, "line"), 270, 280, 1, 4), p(baby_bottle(130), 440, G), shadow(440, G, 36), p(ladder(180), 600, G)], bg=5)),
    ("/pl/money/kalkulator-stopy-dywidendy.html", "pl-dywidenda", u("pl-dywidenda", [
        shadow(330, G, 170), p(chart_card(200, 140, "bars"), 280, 280, 1, -3), p(coin_stack(4), 470, G), p(zloty(24), 600, 260), p(zloty(18), 650, 330),
        p(sparkle(560, 160, 14, C["gold3"]), 0, 0)], bg=1)),
    ("/pl/percentage-calculator.html", "pl-procenty", u("pl-procenty", [
        shadow(300, G, 130), p(calculator(130, 180), 250, 290), shadow(250, G, 55), p(pie(78, (.4, .6), [C["vio2"], C["lav2"]]), 440, 250),
        p(tag(96, 60, C["coral"]), 610, 320, 1, 10)], bg=4)),
    ("/pl/fraction-calculator.html", "pl-ulamki", u("pl-ulamki", [
        shadow(320, G, 150), p(pie(90, (.25, .25, .5), [C["pink"], C["sky2"], C["lav2"]]), 280, 270), p(triangle_ruler(140), 470, 250),
        p(pencil(140), 630, 300, 1, -35)], bg=6)),
]

