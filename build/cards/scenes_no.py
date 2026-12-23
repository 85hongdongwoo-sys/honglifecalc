"""Norge (/no/) card scenes — 2026-12-23. Same rules as scenes_intl.py: no text, no numbers, no faces,
blue-violet palette, no brown/green, a different scene for every card. Norwegian touches: fjord, northern
lights (blue/violet/pink — never green), cabin (hytte) in violet, skis, the 1-krone coin with a hole,
cheese slicer (ostehøvel), coastal ship.
render: python3 /tmp/no_work/render_no.py  (re-reads card_images.json right before writing; other agents write it too)"""
from lib import *
from scenes_intl import cup, basket, apartment, stroller, cash_register, seal
from scenes_br import key_icon

SHEET = "/home/claude/redesign_shots/cards_sheet_no.png"
COLS = 6
p = place
G = 392


def u(key, parts, **kw):
    return lambda: scene(key, parts, **kw)


# ---------------------------------------------------------------- Norwegian objects (no text)
def krone(r=34):
    """1-krone coin: coin with a hole in the middle"""
    return (f'<circle r="{r}" fill="{C["lav"]}" cy="{r*.12:.1f}"/><circle r="{r}" fill="{C["lav2"]}"/>'
            f'<circle r="{r*.78:.0f}" fill="none" stroke="{C["white"]}" stroke-width="3" opacity=".7"/>'
            f'<circle r="{r*.24:.0f}" fill="{C["pale"]}"/><circle r="{r*.24:.0f}" fill="none" stroke="{C["ind2"]}" stroke-width="3"/>')


def fjord(w=420, h=150):
    """layered mountains over a strip of water"""
    return (f'<path d="M{-w/2} 0L{-w*.3:.0f} {-h*.75:.0f}L{-w*.14:.0f} {-h*.4:.0f}L0 {-h:.0f}L{w*.18:.0f} {-h*.45:.0f}L{w*.3:.0f} {-h*.7:.0f}L{w/2} 0z" fill="{C["ind2"]}"/>'
            f'<path d="M0 {-h:.0f}L{-w*.06:.0f} {-h*.8:.0f}l{w*.03:.0f} 8l{w*.03:.0f} -10l{w*.04:.0f} 12z" fill="{C["paper"]}"/>'
            f'<path d="M{-w*.3:.0f} {-h*.75:.0f}L{-w*.35:.0f} {-h*.6:.0f}l{w*.04:.0f} 6l{w*.03:.0f} -8z" fill="{C["paper"]}"/>'
            f'<path d="M{-w/2} 0L{-w*.2:.0f} {-h*.5:.0f}L{w*.05:.0f} 0z" fill="{C["vio2"]}" opacity=".85"/>'
            f'<rect x="{-w/2}" y="-6" width="{w}" height="26" rx="10" fill="{C["sky"]}"/>'
            f'<path d="M{-w*.4:.0f} 8h{w*.2:.0f}M{w*.05:.0f} 12h{w*.25:.0f}" stroke="{C["white"]}" stroke-width="4" stroke-linecap="round" opacity=".8"/>')


def aurora(w=380):
    """northern lights as soft ribbons in sky blue, violet and pink"""
    return (f'<path d="M{-w/2} 0q{w*.25:.0f} -70 {w*.5:.0f} -10t{w*.5:.0f} -20" stroke="{C["sky"]}" stroke-width="26" fill="none" stroke-linecap="round" opacity=".55"/>'
            f'<path d="M{-w*.45:.0f} 30q{w*.25:.0f} -60 {w*.45:.0f} -5t{w*.45:.0f} -30" stroke="{C["vio2"]}" stroke-width="18" fill="none" stroke-linecap="round" opacity=".5"/>'
            f'<path d="M{-w*.35:.0f} 56q{w*.2:.0f} -40 {w*.35:.0f} 0t{w*.4:.0f} -24" stroke="{C["pink"]}" stroke-width="12" fill="none" stroke-linecap="round" opacity=".55"/>')


def cabin(w=180):
    """hytte with a steep roof — violet walls (no brown)"""
    h = w * .55
    return (f'<rect x="{-w*.42:.0f}" y="{-h:.0f}" width="{w*.84:.0f}" height="{h:.0f}" rx="6" fill="{C["vio2"]}"/>'
            + ''.join(f'<path d="M{-w*.42:.0f} {-h+i*h/5:.0f}h{w*.84:.0f}" stroke="{C["vio"]}" stroke-width="3" opacity=".6"/>' for i in range(1, 5)) +
            f'<path d="M{-w*.55:.0f} {-h+4:.0f}L0 {-h-w*.42:.0f}L{w*.55:.0f} {-h+4:.0f}z" fill="{C["ink2"]}"/>'
            f'<path d="M{-w*.5:.0f} {-h-2:.0f}L0 {-h-w*.38:.0f}L{w*.5:.0f} {-h-2:.0f}" stroke="{C["paper"]}" stroke-width="8" fill="none" stroke-linejoin="round"/>'
            f'<rect x="{w*.22:.0f}" y="{-h-w*.36:.0f}" width="{w*.1:.0f}" height="{w*.2:.0f}" fill="{C["ink"]}"/>'
            f'<rect x="{-w*.3:.0f}" y="{-h*.7:.0f}" width="{w*.2:.0f}" height="{h*.32:.0f}" rx="3" fill="{C["gold3"]}"/>'
            f'<path d="M{-w*.2:.0f} {-h*.7:.0f}v{h*.32:.0f}M{-w*.3:.0f} {-h*.54:.0f}h{w*.2:.0f}" stroke="{C["paper"]}" stroke-width="3"/>'
            f'<rect x="{w*.08:.0f}" y="{-h*.62:.0f}" width="{w*.18:.0f}" height="{h*.62:.0f}" rx="3" fill="{C["ink"]}"/>')


def skis(l=220):
    """two crossed skis with poles"""
    return (f'<g transform="rotate(-62)"><rect x="{-l/2}" y="-7" width="{l}" height="14" rx="7" fill="{C["ind"]}"/><path d="M{l/2-6} -7q16 0 22 -16" stroke="{C["ind"]}" stroke-width="12" fill="none" stroke-linecap="round"/></g>'
            f'<g transform="rotate(-118)"><rect x="{-l/2}" y="-7" width="{l}" height="14" rx="7" fill="{C["coral2"]}"/><path d="M{l/2-6} -7q16 0 22 -16" stroke="{C["coral2"]}" stroke-width="12" fill="none" stroke-linecap="round"/></g>'
            f'<path d="M{-l*.28:.0f} {l*.42:.0f}L{-l*.05:.0f} {-l*.45:.0f}M{l*.28:.0f} {l*.42:.0f}L{l*.05:.0f} {-l*.45:.0f}" stroke="{C["ink2"]}" stroke-width="5" stroke-linecap="round"/>'
            f'<circle cx="{-l*.24:.0f}" cy="{l*.3:.0f}" r="9" fill="none" stroke="{C["ink2"]}" stroke-width="4"/><circle cx="{l*.24:.0f}" cy="{l*.3:.0f}" r="9" fill="none" stroke="{C["ink2"]}" stroke-width="4"/>')


def cheese_slicer(l=170):
    """ostehøvel: handle + flat blade with a slot"""
    return (f'<rect x="-14" y="0" width="28" height="{l*.55:.0f}" rx="12" fill="{C["ind"]}"/>'
            f'<path d="M-10 4L-34 {-l*.38:.0f}h68L10 4z" fill="{C["lav"]}"/>'
            f'<rect x="-26" y="{-l*.24:.0f}" width="52" height="9" rx="4" fill="{C["paper"]}"/>'
            f'<path d="M-24 {-l*.33:.0f}h48" stroke="{C["white"]}" stroke-width="4" opacity=".7"/>')


def cheese_slice(w=130):
    return (f'<path d="M{-w/2} 0q{w/2} -20 {w} 0q-{w*.1:.0f} 14 -{w/2} 16q-{w*.4:.0f} -2 -{w/2} -16z" fill="{C["gold3"]}"/>'
            f'<path d="M{-w*.3:.0f} 2q{w*.3:.0f} -10 {w*.6:.0f} 0" stroke="{C["gold"]}" stroke-width="4" fill="none"/>')


def cheese_block(w=170):
    """block of cheese on a board (yellow, no brown)"""
    h = w * .42
    return (f'<rect x="{-w*.6:.0f}" y="-14" width="{w*1.2:.0f}" height="14" rx="6" fill="{C["lav"]}"/>'
            f'<path d="M{-w/2} -14v{-h:.0f}l{w*.18:.0f} {-h*.35:.0f}h{w*.82:.0f}v{h:.0f}l{-w*.18:.0f} {h*.35:.0f}z" fill="{C["gold3"]}"/>'
            f'<path d="M{-w/2} {-h-14:.0f}l{w*.18:.0f} {-h*.35:.0f}h{w*.82:.0f}l{-w*.18:.0f} {h*.35:.0f}z" fill="{C["gold"]}" opacity=".55"/>'
            f'<circle cx="{-w*.2:.0f}" cy="{-h*.55:.0f}" r="7" fill="{C["gold"]}"/><circle cx="{w*.12:.0f}" cy="{-h*.35:.0f}" r="5" fill="{C["gold"]}"/>')


def coastal_ship(w=280):
    """coastal express ship, side view"""
    return (f'<path d="M{-w/2} -34h{w}l-{w*.1:.0f} 34h-{w*.82:.0f}z" fill="{C["ink2"]}"/>'
            f'<rect x="{-w/2}" y="-40" width="{w}" height="10" fill="{C["coral2"]}"/>'
            f'<rect x="{-w*.34:.0f}" y="-82" width="{w*.6:.0f}" height="42" rx="6" fill="{C["paper"]}"/>'
            f'<rect x="{-w*.22:.0f}" y="-108" width="{w*.34:.0f}" height="26" rx="5" fill="{C["paper2"]}"/>'
            + ''.join(f'<circle cx="{-w*.28+i*w*.09:.0f}" cy="-60" r="6" fill="{C["sky2"]}"/>' for i in range(7)) +
            f'<rect x="{w*.02:.0f}" y="-140" width="{w*.09:.0f}" height="34" rx="4" fill="{C["coral2"]}"/><rect x="{w*.02:.0f}" y="-140" width="{w*.09:.0f}" height="8" fill="{C["ink"]}"/>'
            f'<path d="M{-w*.62:.0f} 14q{w*.15:.0f} -14 {w*.3:.0f} 0t{w*.3:.0f} 0t{w*.3:.0f} 0t{w*.3:.0f} 0" stroke="{C["sky2"]}" stroke-width="7" fill="none" stroke-linecap="round"/>')


def snowflake(r=26, col=None):
    col = col or C["white"]
    s = ''.join(f'<g transform="rotate({a})"><path d="M0 0V{-r}M0 {-r*.6:.0f}l{-r*.25:.0f} {-r*.2:.0f}M0 {-r*.6:.0f}l{r*.25:.0f} {-r*.2:.0f}" stroke="{col}" stroke-width="4" stroke-linecap="round"/></g>' for a in range(0, 360, 60))
    return s


def baby_bottle(h=150):
    return (f'<rect x="{-h*.18:.0f}" y="{-h*.7:.0f}" width="{h*.36:.0f}" height="{h*.7:.0f}" rx="{h*.1:.0f}" fill="{C["paper"]}"/>'
            f'<rect x="{-h*.18:.0f}" y="{-h*.4:.0f}" width="{h*.36:.0f}" height="{h*.4:.0f}" rx="{h*.1:.0f}" fill="{C["sky"]}" opacity=".8"/>'
            f'<rect x="{-h*.21:.0f}" y="{-h*.8:.0f}" width="{h*.42:.0f}" height="{h*.12:.0f}" rx="5" fill="{C["vio2"]}"/>'
            f'<path d="M{-h*.08:.0f} {-h*.8:.0f}q{h*.08:.0f} {-h*.22:.0f} {h*.16:.0f} 0z" fill="{C["pink"]}"/>'
            + ''.join(f'<path d="M{h*.06:.0f} {-h*(.2+i*.12):.0f}h{h*.1:.0f}" stroke="{C["ind2"]}" stroke-width="3"/>' for i in range(4)))


def ruler_v(h=220):
    return (f'<rect x="-18" y="{-h}" width="36" height="{h}" rx="6" fill="{C["gold3"]}"/>'
            + ''.join(f'<path d="M-18 {-i*h/11:.0f}h{14 if i % 2 else 22}" stroke="{C["ink2"]}" stroke-width="3"/>' for i in range(1, 11)))


# ---------------------------------------------------------------- scenes (one per page, all different)
SCENES = [
    # ---------------------------------------------------------------- Arbeid og lønn
    ("/no/lonn-etter-skatt-kalkulator.html", "no-lonn-etter-skatt", u("no-lonn-etter-skatt", [
        shadow(260, G, 110), p(receipt(120, 180), 250, 280, 1, -6), p(arrow(110, C["vio"], 0, 16), 380, 260),
        p(wallet(170, 118), 540, 340), shadow(540, G, 80), p(krone(26), 520, 240), p(krone(20), 600, 220), p(krone(16), 660, 270)], bg=0)),
    ("/no/feriepengekalkulator.html", "no-feriepenger", u("no-feriepenger", [
        shadow(280, G, 120), p(suitcase(120, 150, C["ind2"]), 260, G - 86), p(sun(46), 170, 140), p(calendar(140, 140, mark=(1, 5), band=C["coral2"]), 450, 280, 1, -5),
        shadow(450, G, 60), p(krone(30), 610, 330), p(krone(22), 650, 260)], bg=5)),
    ("/no/overtidskalkulator.html", "no-overtid", u("no-overtid", [
        p(aurora(300), 420, 120), shadow(260, G, 100), p(building(110, 220, C["ind"], seed=7), 250, G), p(moon(40, C["gold3"]), 140, 120),
        p(alarm_clock(58), 440, 330), shadow(440, G, 60), p(coin_stack(3), 600, G), p(krone(22), 630, 250)], bg=7)),
    ("/no/timekalkulator.html", "no-timeliste", u("no-timeliste", [
        shadow(300, G, 120), p(time_clock(170), 280, G), p(punch_card(110, 150), 450, 290, 1, 8), p(cup(100), 610, G), shadow(610, G, 40)], bg=2)),
    ("/no/money/arslonn-kalkulator.html", "no-arslonn", u("no-arslonn", [
        shadow(320, G, 150), p(calendar(130, 130, mark=(3, 2), band=C["vio"]), 230, 290, 1, -6), shadow(230, G, 50),
        p(chart_card(200, 140, "bars"), 420, 280, 1, 3), p(banknote(120, 64, C["lav"]), 610, 330, 1, -8), p(krone(22), 640, 240)], bg=4)),
    # ---------------------------------------------------------------- Skatt og avgifter
    ("/no/mva-kalkulator.html", "no-mva", u("no-mva", [
        shadow(320, G, 140), p(cash_register(220), 290, G), p(receipt(90, 140), 460, 280, 1, 8),
        p(tag(110, 70, C["vio2"]), 600, 220, 1, -16), p(tag(80, 52, C["coral"]), 640, 320, 1, 10), p(tag(60, 40, C["sky2"]), 560, 360, 1, -4)], bg=1)),
    ("/no/dokumentavgift-kalkulator.html", "no-dokumentavgift", u("no-dokumentavgift", [
        shadow(260, G, 110), p(house(170, C["lav2"], C["ind"]), 250, G), p(scroll_diploma(170), 450, 260, 1, -8), p(seal(26), 490, 310),
        p(key_icon(), 610, 300, 1, 10)], bg=3)),
    # ---------------------------------------------------------------- NAV og pensjon
    ("/no/ytelser/", "no-ytelser", u("no-ytelser", [
        shadow(300, G, 150), p(umbrella(120, C["vio2"]), 300, 330), p(family(), 300, G), p(heart(32, C["coral"]), 480, 190),
        p(envelope(120, 80, C["lav2"]), 570, 330, 1, -6), p(snowflake(22, C["lav"]), 650, 160)], bg=6)),
    ("/no/dagpengekalkulator.html", "no-dagpenger", u("no-dagpenger", [
        shadow(300, G, 130), p(briefcase(170, 120, C["ind2"]), 280, G - 66), p(lifebuoy(70), 470, 270), p(calendar(120, 120, mark=(2, 1), band=C["ind"]), 620, 300, 1, 6),
        shadow(620, G, 50)], bg=0)),
    ("/no/foreldrepengekalkulator.html", "no-foreldrepenger", u("no-foreldrepenger", [
        shadow(300, G, 140), p(stroller(200), 280, G), p(heart(28, C["pink"]), 300, 190), p(calendar(130, 130, mark=(0, 3), band=C["pink"]), 490, 290, 1, -4),
        shadow(490, G, 60), p(krone(24), 630, 330), p(krone(18), 650, 260)], bg=5)),
    ("/no/pensjonskalkulator.html", "no-pensjon", u("no-pensjon", [
        p(fjord(460, 150), 400, 300), shadow(240, G, 100), p(cabin(150), 230, G), p(jar(130, C["gold3"], .65), 470, G), shadow(470, G, 45),
        p(hourglass(110, C["vio2"]), 620, 340), p(sun(34), 650, 120)], bg=3, ground=False)),
    ("/no/money/hvor-mye-trenger-jeg-pensjon.html", "no-pensjon-behov", u("no-pensjon-behov", [
        shadow(300, G, 130), p(beach_chair(), 280, G), p(piggy(160, C["lav"]), 480, 350), shadow(480, G, 70), p(magnifier(44), 560, 240),
        p(krone(22), 650, 320)], bg=1)),
    # ---------------------------------------------------------------- Bolig og leie
    ("/no/leie-eller-kjope-kalkulator.html", "no-leie-eller-kjope", u("no-leie-eller-kjope", [
        shadow(400, G, 200), p(scales(260, 8, 170), 400, G), p(cabin(110), 300, 262, .85), p(apartment(80, 130), 500, 255, .8),
        p(key_icon(), 640, 170, .7, -20)], bg=4)),
    ("/no/money/egenkapital-bolig-kalkulator.html", "no-egenkapital", u("no-egenkapital", [
        shadow(280, G, 120), p(house(160, C["paper2"], C["vio"]), 260, G), p(piggy(170, C["pink"]), 480, 345), shadow(480, G, 80),
        p(stairs(4, 120, 90, C["ind2"], False), 640, G), p(krone(20), 480, 230)], bg=2)),
    ("/no/money/dele-husleie.html", "no-dele-husleie", u("no-dele-husleie", [
        shadow(360, G, 170), p(apartment(150, 240), 290, G), p(pie(70, (.4, .35, .25), [C["vio2"], C["sky"], C["coral"]]), 490, 230),
        p(krone(18), 460, 340), p(krone(18), 520, 340), p(krone(18), 580, 340)], bg=7)),
    ("/no/money/kvadratmeterpris-kalkulator.html", "no-kvadratmeterpris", u("no-kvadratmeterpris", [
        shadow(320, G, 150), p(map_card(240, 160), 290, 280, 1, 4), p(pin(100, C["vio"]), 260, 250), p(triangle_ruler(150), 520, 330),
        p(tag(90, 58, C["coral"]), 640, 230, 1, -12)], bg=6)),
    # ---------------------------------------------------------------- Sparing og renter
    ("/no/renters-rente-kalkulator.html", "no-renters-rente", u("no-renters-rente", [
        shadow(380, G, 200), p(snowball_curve(300, 180), 370, 360), p(snowflake(24, C["lav"]), 200, 140), p(snowflake(18, C["white"]), 640, 120),
        p(hourglass(110), 660, 340)], bg=0)),
    ("/no/sparemal-kalkulator.html", "no-sparemal", u("no-sparemal", [
        shadow(300, G, 120), p(mountain_flag(240), 290, G), p(piggy(150, C["lav"]), 520, 350), shadow(520, G, 70), p(krone(22), 620, 230)], bg=3)),
    ("/no/bufferkalkulator.html", "no-buffer", u("no-buffer", [
        shadow(300, G, 120), p(jar(160, C["gold3"], .55), 280, G), shadow(280, G, 55), p(lifebuoy(62), 440, 250), p(umbrella(80, C["ind2"]), 600, 310),
        p(snowflake(18, C["lav"]), 540, 140)], bg=5)),
    ("/no/inflasjonskalkulator.html", "no-inflasjon", u("no-inflasjon", [
        shadow(300, G, 140), p(basket(200), 280, G), p(balloon(50, C["vio2"]), 450, 160), p(arrow(120, C["coral2"], -50, 16), 550, 260),
        p(tag(90, 58, C["sky2"]), 640, 340, 1, 12)], bg=1)),
    # ---------------------------------------------------------------- Lån og budsjett
    ("/no/lanekalkulator.html", "no-lan", u("no-lan", [
        shadow(300, G, 130), p(bank(200), 260, G), p(clipboard(150, 190), 460, 300, 1, 4), p(stairs(4, 140, 100, C["vio2"], True), 630, G)], bg=6)),
    ("/no/nedbetalingskalkulator.html", "no-nedbetaling", u("no-nedbetaling", [
        shadow(300, G, 120), p(credit_card(170, 108, C["vio"]), 270, 280, 1, -10), p(scissors(), 290, 220, .9, 30), p(chain(4, C["ink2"]), 480, 310, 1, -15),
        p(fjord(220, 110), 640, G - 4, .8)], bg=2, ground=True)),
    ("/no/50-30-20-budsjettkalkulator.html", "no-50-30-20", u("no-50-30-20", [
        shadow(320, G, 150), p(pie(100, (.5, .3, .2), [C["ind"], C["sky"], C["pink"]]), 280, 270), p(jar(100, C["ind"], .7), 450, G), p(jar(100, C["sky"], .45), 550, G),
        p(jar(100, C["pink"], .3), 650, G)], bg=4)),
    ("/no/money/budsjett-kalkulator.html", "no-budsjett", u("no-budsjett", [
        shadow(320, G, 150), p(cheese_block(170), 280, G), p(cheese_slicer(150), 300, 250, 1, 35), p(cheese_slice(90), 395, G - 8), p(wallet(150, 104), 500, 340), shadow(500, G, 70),
        p(calendar(110, 110, mark=(1, 1), band=C["vio"]), 640, 270, 1, 6)], bg=7)),
    ("/no/money/refinansiering-kalkulator.html", "no-refinansiering", u("no-refinansiering", [
        shadow(320, G, 160), p(credit_card(120, 76, C["coral2"]), 220, 230, 1, -14), p(credit_card(120, 76, C["sky2"]), 240, 320, 1, 8),
        p(arrow(130, C["vio"], 0, 16), 390, 280), p(bank(180), 580, G)], bg=0)),
    # ---------------------------------------------------------------- Bil og drivstoff
    ("/no/drivstoffkalkulator.html", "no-drivstoff", u("no-drivstoff", [
        p(fjord(700, 170), 400, 270), p(road(700), 400, 350), shadow(300, 352, 130), p(car(230, C["vio2"]), 300, 334), p(fuel_pump(170), 580, 350),
        shadow(580, 352, 50)], bg=3, ground=False)),
    ("/no/home/beregne-drivstofforbruk.html", "no-drivstofforbruk", u("no-drivstofforbruk", [
        shadow(320, G, 150), p(meter(80), 290, 280), p(droplet(34, C["sky2"]), 450, 220), p(droplet(24, C["sky"]), 500, 290),
        p(car(200, C["ind"]), 600, G - 6), shadow(600, G, 90)], bg=5)),
    # ---------------------------------------------------------------- Hverdagsverktøy
    ("/no/reisebudsjett-kalkulator.html", "no-reisebudsjett", u("no-reisebudsjett", [
        p(aurora(420), 400, 110), shadow(330, G, 200), p(coastal_ship(280), 320, 350), p(suitcase(100, 130, C["coral2"]), 640, G - 76), shadow(640, G, 50),
        p(plane(.8, C["ind2"]), 500, 175)], bg=7, ground=False)),
    ("/no/stromkalkulator.html", "no-strom", u("no-strom", [
        shadow(300, G, 140), p(bulb(170), 250, 320), p(plug(120), 390, 300, 1, 20), p(meter(66), 540, 290), shadow(540, G, 50),
        p(bolt(76, C["gold"]), 650, 220), p(snowflake(20, C["lav"]), 640, 340)], bg=4)),
    ("/no/alderskalkulator.html", "no-alder", u("no-alder", [
        shadow(320, G, 140), p(gift(130, C["sky2"], C["coral"]), 280, G - 10), p(balloon(44, C["vio2"]), 190, 170), p(balloon(38, C["pink"]), 370, 150),
        p(calendar(140, 140, mark=(3, 1), band=C["vio"]), 560, 280, 1, -6), shadow(560, G, 60)], bg=2)),
    ("/no/dager-mellom-datoer.html", "no-dager-mellom", u("no-dager-mellom", [
        shadow(400, G, 220), p(calendar(150, 150, mark=(1, 0), band=C["vio"]), 240, 280, 1, 6), p(arrow(160, C["coral2"], 0, 16), 400, 270),
        p(calendar(150, 150, mark=(2, 4), band=C["sky2"]), 570, 280, 1, -6)], bg=6)),
    ("/no/dager-til-jul.html", "no-dager-til-jul", u("no-dager-til-jul", [
        p(aurora(360), 420, 100), shadow(280, G, 130), p(xmas_tree(220), 270, G), p(gift(100, C["vio2"], C["paper"]), 430, G - 10),
        p(calendar(120, 120, mark=(3, 3), band=C["coral2"]), 600, 300, 1, 6), p(snowflake(18), 150, 200), p(snowflake(14), 690, 180)], bg=1)),
    ("/no/ordteller.html", "no-ordteller", u("no-ordteller", [
        shadow(320, G, 150), p(lined_paper(220, 240), 290, 300, .9, -4), p(magnifier(52), 470, 260), p(tally(4), 600, 330)], bg=3)),
    ("/no/stoppeklokke.html", "no-stoppeklokke", u("no-stoppeklokke", [
        shadow(300, G, 130), p(stopwatch(105), 290, 270), p(skis(220), 540, 300), sparkle(650, 140, 14, C["gold3"])], bg=0)),
    # ---------------------------------------------------------------- Helse
    ("/no/bmi-kalkulator.html", "no-bmi", u("no-bmi", [
        shadow(300, G, 120), p(scales(200, 0, 120), 280, G), p(person(150, C["vio2"]), 460, G), shadow(460, G, 40),
        p(pulse_line(200, C["coral2"]), 610, 200, .8)], bg=5)),
    ("/no/egglosningskalkulator.html", "no-egglosning", u("no-egglosning", [
        shadow(340, G, 160), p(cycle_ring(110), 310, 260), p(flower(42, C["pink"], C["gold3"]), 530, 250), p(flower(30, C["lav"], C["coral"]), 620, 330),
        p(heart(22, C["coral"]), 640, 180)], bg=6)),
    ("/no/iq-test-gratis.html", "no-iq", u("no-iq", [
        shadow(320, G, 150), p(books(200), 280, G), p(bulb(140), 460, 330), p(dice(70, 3), 610, 330, 1, 12), p(atom(46), 630, 190)], bg=2)),
    # ---------------------------------------------------------------- Graviditet og baby
    ("/no/terminkalkulator.html", "no-termin", u("no-termin", [
        shadow(300, G, 130), p(calendar(160, 160, mark=(2, 3), band=C["pink"]), 270, 290, 1, -4), shadow(270, G, 60), p(heart(36, C["coral"]), 440, 200),
        p(stroller(170), 580, G)], bg=4)),
    ("/no/health/vekstkurve-baby.html", "no-vekstkurve", u("no-vekstkurve", [
        shadow(320, G, 150), p(chart_card(200, 150, "line"), 280, 280, 1, -3), p(ruler_v(200), 450, G), p(baby_bottle(140), 590, G), shadow(590, G, 40)], bg=7)),
    # ---------------------------------------------------------------- Skole og eksamen
    ("/no/home/karakterkalkulator.html", "no-karakter", u("no-karakter", [
        shadow(320, G, 150), p(books(190), 260, G), p(chart_card(170, 120, "bars"), 450, 280, 1, 4), p(grad_cap(150), 620, 210, .8, -10)], bg=1)),
    ("/no/home/karakterkalkulator-eksamen.html", "no-eksamen", u("no-eksamen", [
        shadow(320, G, 150), p(exam_sheet(140, 180), 280, 290, 1, -6), shadow(280, G, 60), p(target(70), 470, 270), p(pencil(150), 620, 250, 1, -50)], bg=3)),
    ("/no/home/prove-prosent-kalkulator.html", "no-prove-prosent", u("no-prove-prosent", [
        shadow(320, G, 150), p(answer_card(150, 190, 4), 270, 290, 1, 4), p(pie(70, (.8, .2), [C["vio2"], C["lav2"]]), 460, 250), p(calculator(100, 140), 610, 320, 1, -8),
        shadow(610, G, 50)], bg=5)),
    # ---------------------------------------------------------------- Matematikk / aksjer
    ("/no/prosentkalkulator.html", "no-prosent", u("no-prosent", [
        shadow(300, G, 130), p(calculator(140, 190), 260, 290), shadow(260, G, 60), p(pie(80, (.25, .75), [C["coral2"], C["lav2"]]), 450, 250),
        p(tag(100, 64, C["sky2"]), 620, 330, 1, -12)], bg=6)),
    ("/no/money/utbytte-kalkulator.html", "no-utbytte", u("no-utbytte", [
        shadow(320, G, 160), p(coin_tree(230), 290, G), p(chart_card(170, 120, "line"), 500, 270, 1, 5), p(krone(22), 640, 330)], bg=0)),
]
