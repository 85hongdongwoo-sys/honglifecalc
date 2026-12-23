"""Danmark (/dk/) card scenes — 2026-12-23. Same rules as scenes_intl.py: no text, no numbers, no faces,
blue-violet palette, no brown/green, a different scene for every card.
Danish props (only in this file): cargo bike (ladcykel), wind turbine, harbour row houses (Nyhavn), woven
Christmas heart (julehjerte), pennant garland, hygge candle, lighthouse, krone coin with a hole and a wave ring.
render: python3 /tmp/dk_work/render_dk.py  (re-reads card_images.json right before writing; other agents write it too)"""
from lib import *
from scenes_intl import cup, basket, apartment, stroller, cash_register, seal
from scenes_br import key_icon

SHEET = "/home/claude/redesign_shots/cards_sheet_dk.png"
COLS = 6
p = place
G = 392


def u(key, parts, **kw):
    return lambda: scene(key, parts, **kw)


# ---------------------------------------------------------------- Danish objects (no text)
def dkk(r=30):
    """krone coin: silver-violet coin with a hole and a wavy ring"""
    n = 12
    wave = ''.join(f'<circle cx="{r*.62*math.cos(2*math.pi*i/n):.1f}" cy="{r*.62*math.sin(2*math.pi*i/n):.1f}" r="{r*.07:.1f}" fill="{C["white"]}" opacity=".75"/>' for i in range(n))
    return (f'<circle r="{r}" fill="{C["ind2"]}" cy="{r*.12:.1f}"/><circle r="{r}" fill="{C["lav"]}"/>'
            f'<circle r="{r*.86:.0f}" fill="none" stroke="{C["paper"]}" stroke-width="2.5" opacity=".8"/>' + wave +
            f'<circle r="{r*.26:.0f}" fill="{C["pale"]}"/><circle r="{r*.26:.0f}" fill="none" stroke="{C["ink2"]}" stroke-width="3"/>')


def cargo_bike(w=260, col=None, box=None):
    """ladcykel: bicycle with a big box in front"""
    col = col or C["ind"]; box = box or C["vio2"]
    r = w * .15
    return (f'<circle cx="{-w*.36:.0f}" cy="{-r:.0f}" r="{r:.0f}" fill="none" stroke="{C["ink"]}" stroke-width="8"/>'
            f'<circle cx="{w*.36:.0f}" cy="{-r:.0f}" r="{r:.0f}" fill="none" stroke="{C["ink"]}" stroke-width="8"/>'
            f'<path d="M{-w*.36:.0f} {-r:.0f}L{-w*.05:.0f} {-r:.0f}L{w*.1:.0f} {-r-w*.26:.0f}M{-w*.05:.0f} {-r:.0f}L{w*.36:.0f} {-r:.0f}" fill="none" stroke="{col}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<rect x="{-w*.5:.0f}" y="{-r-w*.26:.0f}" width="{w*.34:.0f}" height="{w*.2:.0f}" rx="8" fill="{box}"/>'
            f'<path d="M{-w*.46:.0f} {-r-w*.16:.0f}h{w*.26:.0f}" stroke="{C["paper"]}" stroke-width="4" opacity=".7"/>'
            f'<path d="M{w*.1:.0f} {-r-w*.26:.0f}l{w*.04:.0f} {-w*.1:.0f}" stroke="{C["ink"]}" stroke-width="8" stroke-linecap="round"/>'
            f'<path d="M{w*.08:.0f} {-r-w*.38:.0f}h{w*.12:.0f}" stroke="{C["ink"]}" stroke-width="11" stroke-linecap="round"/>'
            f'<path d="M{w*.36:.0f} {-r:.0f}L{w*.26:.0f} {-r-w*.3:.0f}" stroke="{col}" stroke-width="8" stroke-linecap="round"/>'
            f'<path d="M{w*.2:.0f} {-r-w*.32:.0f}h{w*.13:.0f}" stroke="{C["ink"]}" stroke-width="8" stroke-linecap="round"/>')


def wind_turbine(h=260, col=None):
    """modern three-blade wind turbine"""
    col = col or C["paper"]
    blades = ''.join(f'<g transform="rotate({a})"><path d="M-5 0Q-9 {-h*.2:.0f} 0 {-h*.42:.0f}Q8 {-h*.2:.0f} 5 0z" fill="{col}" stroke="{C["lav"]}" stroke-width="2"/></g>' for a in (15, 135, 255))
    return (f'<path d="M-7 0L-3 {-h*.62:.0f}H3L7 0z" fill="{col}" stroke="{C["lav"]}" stroke-width="2"/>'
            f'<g transform="translate(0 {-h*.62:.0f})">{blades}<rect x="-9" y="-7" width="22" height="14" rx="5" fill="{C["lav2"]}"/><circle r="6" fill="{C["ind2"]}"/></g>')


def row_houses(n=4, w=62, seed=1):
    """harbour row houses with pitched gables in blue-violet-pink"""
    import random
    r = random.Random(seed)
    cols = [C["sky"], C["vio2"], C["pink"], C["lav"], C["gold3"], C["ind2"]]
    out = []
    x0 = -n * w / 2
    for i in range(n):
        x = x0 + i * w
        hh = r.choice([150, 165, 180])
        col = cols[(i + seed) % len(cols)]
        out.append(f'<rect x="{x+2:.0f}" y="{-hh}" width="{w-4}" height="{hh}" fill="{col}"/>')
        out.append(f'<path d="M{x:.0f} {-hh+2}L{x+w/2:.0f} {-hh-w*.55:.0f}L{x+w:.0f} {-hh+2}z" fill="{C["ink2"]}"/>')
        for k in range(3):
            for j in range(2):
                out.append(f'<rect x="{x+10+j*(w/2-4):.0f}" y="{-hh+18+k*42}" width="{w/2-16:.0f}" height="24" rx="3" fill="{C["paper"]}" opacity=".92"/>')
        out.append(f'<rect x="{x+w/2-9:.0f}" y="-34" width="18" height="34" rx="4" fill="{C["ink"]}"/>')
    return ''.join(out)


def harbour(w=640):
    """water band with ripples and a small boat"""
    return (f'<rect x="{-w/2}" y="0" width="{w}" height="30" rx="14" fill="{C["sky"]}" opacity=".6"/>'
            f'<path d="M{-w*.4:.0f} 16h70M{-w*.05:.0f} 18h90M{w*.25:.0f} 14h60" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".8"/>')


def boat(w=120, col=None):
    col = col or C["coral2"]
    return (f'<path d="M{-w/2} -18h{w}l-{w*.14:.0f} 18h-{w*.72:.0f}z" fill="{col}"/>'
            f'<path d="M0 -18V{-w*.75:.0f}" stroke="{C["ink2"]}" stroke-width="5"/>'
            f'<path d="M4 {-w*.72:.0f}L{w*.34:.0f} -24H4z" fill="{C["paper"]}"/>')


def julehjerte(r=50, a=None, b=None):
    """woven Danish Christmas heart (checker pattern) with a handle, point down"""
    a = a or C["coral2"]; b = b or C["paper"]
    s = r * 1.2
    h = s / 2
    cid = "jh%d%s" % (int(r), a.strip('#'))
    cells = ''.join(f'<rect x="{-h + i*s/4:.1f}" y="{-h + j*s/4:.1f}" width="{s/4:.1f}" height="{s/4:.1f}" fill="{a if (i+j) % 2 else b}"/>' for i in range(4) for j in range(4))
    return (f'<path d="M{-s*.36:.0f} {-s*.7:.0f}Q0 {-s*1.45:.0f} {s*.36:.0f} {-s*.7:.0f}" stroke="{C["ink2"]}" stroke-width="4" fill="none"/>'
            f'<g transform="rotate(45)"><clipPath id="{cid}"><rect x="{-h:.1f}" y="{-h:.1f}" width="{s:.1f}" height="{s:.1f}"/>'
            f'<circle cx="0" cy="{-h:.1f}" r="{h:.1f}"/><circle cx="{-h:.1f}" cy="0" r="{h:.1f}"/></clipPath>'
            f'<g clip-path="url(#{cid})"><rect x="{-s:.1f}" y="{-h:.1f}" width="{s:.1f}" height="{s:.1f}" fill="{a}"/>'
            f'<rect x="{-h:.1f}" y="{-s:.1f}" width="{s:.1f}" height="{s:.1f}" fill="{b}"/>{cells}</g>'
            f'<rect x="{-h:.1f}" y="{-h:.1f}" width="{s:.1f}" height="{s:.1f}" fill="none" stroke="{C["ink2"]}" stroke-width="2" opacity=".25"/></g>')


def pennants(w=360, n=7, cols=None):
    """garland of small triangular pennants on a string"""
    cols = cols or [C["coral2"], C["paper"], C["vio2"], C["paper"], C["sky2"], C["paper"], C["pink"]]
    out = [f'<path d="M{-w/2} 0Q0 34 {w/2} 0" stroke="{C["ink2"]}" stroke-width="3" fill="none"/>']
    for i in range(n):
        t = (i + .5) / n
        x = -w / 2 + t * w
        y = 34 * 2 * t * (1 - t)
        out.append(f'<path d="M{x-16:.0f} {y:.0f}h32l-16 34z" fill="{cols[i % len(cols)]}"/>')
    return ''.join(out)


def candle(h=120, col=None):
    """hygge candle with flame and glow"""
    col = col or C["paper"]
    return (f'<circle cy="{-h-26:.0f}" r="{h*.38:.0f}" fill="{C["gold3"]}" opacity=".35"/>'
            f'<rect x="{-h*.18:.0f}" y="{-h:.0f}" width="{h*.36:.0f}" height="{h:.0f}" rx="8" fill="{col}"/>'
            f'<path d="M{-h*.18:.0f} {-h+10:.0f}q{h*.09:.0f} 14 {h*.18:.0f} 0t{h*.18:.0f} 0" fill="none" stroke="{C["lav2"]}" stroke-width="4"/>'
            f'<path d="M0 {-h:.0f}v-10" stroke="{C["ink"]}" stroke-width="3"/>'
            f'<path d="M0 {-h-46:.0f}q16 22 0 36q-16 -14 0 -36z" fill="{C["gold"]}"/><path d="M0 {-h-30:.0f}q7 10 0 18q-7 -8 0 -18z" fill="{C["coral"]}"/>'
            f'<ellipse cy="2" rx="{h*.34:.0f}" ry="8" fill="{C["lav"]}"/>')


def lighthouse(h=240):
    """striped lighthouse with light beams"""
    return (f'<path d="M{-h*.12:.0f} 0L{-h*.07:.0f} {-h*.78:.0f}H{h*.07:.0f}L{h*.12:.0f} 0z" fill="{C["paper"]}"/>'
            + ''.join(f'<path d="M{-h*(.12-.05*k/4):.0f} {-h*.78*k/4:.0f}L{-h*(.12-.05*(k+.5)/4):.0f} {-h*.78*(k+.5)/4:.0f}H{h*(.12-.05*(k+.5)/4):.0f}L{h*(.12-.05*k/4):.0f} {-h*.78*k/4:.0f}z" fill="{C["coral2"]}"/>' for k in range(4)) +
            f'<rect x="{-h*.1:.0f}" y="{-h*.9:.0f}" width="{h*.2:.0f}" height="{h*.12:.0f}" rx="4" fill="{C["gold3"]}"/>'
            f'<path d="M{-h*.12:.0f} {-h*.9:.0f}L0 {-h:.0f}L{h*.12:.0f} {-h*.9:.0f}z" fill="{C["ink2"]}"/>'
            f'<path d="M{h*.1:.0f} {-h*.86:.0f}L{h*.55:.0f} {-h*.98:.0f}V{-h*.72:.0f}z" fill="{C["gold3"]}" opacity=".45"/>'
            f'<path d="M{-h*.1:.0f} {-h*.86:.0f}L{-h*.55:.0f} {-h*.98:.0f}V{-h*.72:.0f}z" fill="{C["gold3"]}" opacity=".45"/>')


def socket_clock(r=60):
    """power price by the hour: clock face with a plug tail"""
    return (clock(r, rim=C["vio2"], hands=(-90, 30)) +
            f'<path d="M0 {r:.0f}q0 30 40 30h40" stroke="{C["ink2"]}" stroke-width="7" fill="none" stroke-linecap="round"/>'
            f'<rect x="78" y="{r+16:.0f}" width="34" height="28" rx="6" fill="{C["ind"]}"/><path d="M112 {r+24:.0f}h12M112 {r+36:.0f}h12" stroke="{C["ink"]}" stroke-width="5"/>')


def price_bars(vals=(.5, .35, .25, .4, .8, .95, .7, .45), w=26, gap=8, h=130):
    out = []
    x0 = -(len(vals) * (w + gap) - gap) / 2
    lo = min(vals)
    for i, v in enumerate(vals):
        col = C["sky2"] if v == lo else (C["coral"] if v > .75 else C["lav"])
        out.append(f'<rect x="{x0+i*(w+gap):.0f}" y="{-v*h:.0f}" width="{w}" height="{v*h:.0f}" rx="5" fill="{col}"/>')
    return ''.join(out)


def baby_bottle(h=150):
    return (f'<rect x="{-h*.18:.0f}" y="{-h*.7:.0f}" width="{h*.36:.0f}" height="{h*.7:.0f}" rx="{h*.1:.0f}" fill="{C["paper"]}"/>'
            f'<rect x="{-h*.18:.0f}" y="{-h*.4:.0f}" width="{h*.36:.0f}" height="{h*.4:.0f}" rx="{h*.1:.0f}" fill="{C["lav2"]}" opacity=".9"/>'
            f'<rect x="{-h*.21:.0f}" y="{-h*.8:.0f}" width="{h*.42:.0f}" height="{h*.12:.0f}" rx="5" fill="{C["ind2"]}"/>'
            f'<path d="M{-h*.08:.0f} {-h*.8:.0f}q{h*.08:.0f} {-h*.22:.0f} {h*.16:.0f} 0z" fill="{C["coral"]}"/>')


def bridge(w=420):
    """low harbour bridge arch"""
    return (f'<path d="M{-w/2} 0V-40Q0 -110 {w/2} -40V0H{w*.36:.0f}V-30Q0 -80 {-w*.36:.0f} -30V0z" fill="{C["lav2"]}"/>'
            f'<path d="M{-w/2} -40Q0 -110 {w/2} -40" stroke="{C["ind2"]}" stroke-width="6" fill="none"/>')


def ruler_h(l=220):
    return (f'<rect x="{-l/2:.0f}" y="-16" width="{l}" height="32" rx="6" fill="{C["gold3"]}"/>'
            + ''.join(f'<path d="M{-l/2+10+i*(l-20)/10:.0f} -16v{12 if i % 2 else 20}" stroke="{C["ink2"]}" stroke-width="3"/>' for i in range(11)))


def roast_platter(w=220):
    """platter with a roast bird (golden yellow, no brown), two legs and steam"""
    return (f'<ellipse cy="0" rx="{w/2:.0f}" ry="{w*.13:.0f}" fill="{C["lav2"]}"/><ellipse cy="-6" rx="{w*.44:.0f}" ry="{w*.1:.0f}" fill="{C["paper"]}"/>'
            f'<path d="M{-w*.32:.0f} -8Q{-w*.34:.0f} {-w*.42:.0f} 0 {-w*.44:.0f}Q{w*.34:.0f} {-w*.42:.0f} {w*.32:.0f} -8z" fill="{C["gold"]}"/>'
            f'<path d="M{-w*.2:.0f} {-w*.3:.0f}Q0 {-w*.38:.0f} {w*.18:.0f} {-w*.3:.0f}" stroke="{C["gold3"]}" stroke-width="8" fill="none" stroke-linecap="round"/>'
            f'<path d="M{w*.28:.0f} {-w*.16:.0f}l{w*.14:.0f} {-w*.12:.0f}" stroke="{C["gold"]}" stroke-width="{w*.1:.0f}" stroke-linecap="round"/><circle cx="{w*.44:.0f}" cy="{-w*.3:.0f}" r="{w*.035:.0f}" fill="{C["paper"]}"/>'
            f'<path d="M{-w*.28:.0f} {-w*.16:.0f}l{-w*.14:.0f} {-w*.12:.0f}" stroke="{C["gold"]}" stroke-width="{w*.1:.0f}" stroke-linecap="round"/><circle cx="{-w*.44:.0f}" cy="{-w*.3:.0f}" r="{w*.035:.0f}" fill="{C["paper"]}"/>'
            + ''.join(f'<path d="M{x:.0f} {-w*.5:.0f}q-10 -16 0 -32t0 -32" stroke="{C["lav"]}" stroke-width="5" fill="none" stroke-linecap="round" opacity=".8"/>' for x in (-w*.12, 0, w*.12)))


def rain_cloud(w=150):
    return (cloud(w, C["lav2"]) +
            ''.join(f'<path d="M{-w*.25+i*w*.17:.0f} 24l-8 18" stroke="{C["sky2"]}" stroke-width="5" stroke-linecap="round"/>' for i in range(4)))


# ---------------------------------------------------------------- scenes (one per page, all different)
SCENES = [
    # ---------------------------------------------------------------- Arbejde og løn
    ("/dk/loen-efter-skat-beregner.html", "dk-loen-efter-skat", u("dk-loen-efter-skat", [
        shadow(250, G, 110), p(doc(130, 175, 5, C["paper"], C["vio"]), 240, 285, 1, -5), p(arrow(100, C["ind2"], 0, 16), 380, 280),
        shadow(540, G, 90), p(wallet(160, 112), 545, 345), p(dkk(26), 520, 235), p(dkk(20), 600, 215), p(dkk(16), 650, 265)], bg=2)),
    ("/dk/feriepenge-beregner.html", "dk-feriepenge", u("dk-feriepenge", [
        p(harbour(640), 400, 352), p(boat(190, C["vio2"]), 250, 350), p(sun(42), 150, 120),
        p(envelope(130, 86, C["lav2"], True), 480, 280, 1, -6), p(dkk(26), 470, 220), p(dkk(20), 520, 200),
        p(calendar(110, 110, mark=(2, 2), band=C["coral2"]), 640, 300, 1, 7)], bg=3, ground=False)),
    ("/dk/beregn-arbejdstimer.html", "dk-arbejdstimer", u("dk-arbejdstimer", [
        shadow(280, G, 130), p(clipboard(150, 200), 260, 300, 1, -4), p(clock(58, rim=C["ind2"], hands=(-120, 60)), 450, 230),
        p(cup(90), 600, G), shadow(600, G, 40), p(pencil(130), 460, 340, 1, 70)], bg=6)),
    ("/dk/money/aarsloen-beregner.html", "dk-aarsloen", u("dk-aarsloen", [
        shadow(330, G, 160), p(stairs(5, 220, 150, C["lav"], False), 300, G), p(banknote(110, 58, C["vio2"]), 250, 200, 1, -10),
        p(calendar(120, 120, mark=(3, 3), band=C["ind"]), 520, 290, 1, 5), shadow(520, G, 50), p(dkk(24), 650, 340)], bg=1)),
    # ---------------------------------------------------------------- Skat og afgifter
    ("/dk/momsberegner.html", "dk-moms", u("dk-moms", [
        shadow(300, G, 150), p(cart(200), 290, G), p(tag(120, 76, C["vio"]), 500, 230, 1, -14), p(tag(86, 56, C["sky2"]), 600, 320, 1, 12),
        p(receipt(90, 140), 650, 210, 1, 8)], bg=4)),
    ("/dk/tinglysningsafgift-beregner.html", "dk-tinglysning", u("dk-tinglysning", [
        shadow(270, G, 120), p(row_houses(2, 70, 3), 260, G), p(doc(130, 170, 4, C["paper2"], C["ind"]), 450, 285, 1, 6), p(seal(28), 490, 330),
        p(key_icon(), 620, 280, 1, -14)], bg=0)),
    # ---------------------------------------------------------------- Ydelser og pension
    ("/dk/ydelser/", "dk-ydelser", u("dk-ydelser", [
        shadow(300, G, 150), p(umbrella(125, C["ind2"]), 300, 335), p(family(), 300, G), p(heart(30, C["pink"]), 470, 200),
        p(shield(130, C["vio2"]), 590, 330), shadow(590, G, 50)], bg=5)),
    ("/dk/dagpenge-beregner.html", "dk-dagpenge", u("dk-dagpenge", [
        shadow(300, G, 130), p(briefcase(160, 112, C["vio"]), 280, G - 62), p(rain_cloud(150), 290, 150), p(umbrella(90, C["sky2"]), 470, 300),
        p(coin_stack(3), 610, G), p(dkk(22), 640, 270)], bg=7)),
    ("/dk/barselsdagpenge-beregner.html", "dk-barselsdagpenge", u("dk-barselsdagpenge", [
        shadow(290, G, 140), p(stroller(200), 280, G), p(heart(26, C["coral"]), 210, 170), p(heart(18, C["pink"]), 360, 160),
        p(calendar(130, 130, mark=(1, 4), band=C["vio2"]), 500, 290, 1, -5), shadow(500, G, 55), p(dkk(22), 640, 330)], bg=6)),
    ("/dk/pensionsberegner.html", "dk-pension", u("dk-pension", [
        p(harbour(700), 400, 360), p(lighthouse(250), 200, 362), shadow(470, 362, 90), p(beach_chair(), 470, 362),
        p(hourglass(100, C["vio2"]), 640, 330), p(sun(30), 640, 130)], bg=3, ground=False)),
    ("/dk/money/pensionsberegner.html", "dk-pension-behov", u("dk-pension-behov", [
        shadow(300, G, 130), p(jar(150, C["lav"], .7), 270, G), shadow(270, G, 55), p(candle(100), 430, G), p(magnifier(46), 560, 250),
        p(chart_card(150, 110, "line"), 640, 330, 1, 6)], bg=2)),
    # ---------------------------------------------------------------- Bolig og leje
    ("/dk/leje-eller-koebe-beregner.html", "dk-leje-eller-koebe", u("dk-leje-eller-koebe", [
        shadow(400, G, 200), p(scales(260, -8, 170), 400, G), p(row_houses(2, 50, 4), 300, 268, .7), p(apartment(80, 130), 500, 262, .8),
        p(key_icon(), 160, 200, .8, 20)], bg=1)),
    ("/dk/money/udbetaling-bolig-beregner.html", "dk-udbetaling", u("dk-udbetaling", [
        shadow(270, G, 120), p(house(160, C["lav2"], C["ind"]), 260, G), p(piggy(160, C["vio2"]), 480, 345), shadow(480, G, 75),
        p(dkk(22), 470, 225), p(pie(56, (.2, .8), [C["coral2"], C["lav2"]]), 640, 260)], bg=4)),
    ("/dk/money/fordeling-af-husleje.html", "dk-fordeling-husleje", u("dk-fordeling-husleje", [
        shadow(360, G, 180), p(row_houses(3, 64, 2), 290, G), p(dkk(20), 500, 330), p(dkk(20), 560, 330), p(dkk(20), 620, 330),
        p(pie(60, (.34, .33, .33), [C["vio2"], C["sky"], C["pink"]]), 560, 200)], bg=0)),
    ("/dk/money/kvadratmeterpris-beregner.html", "dk-kvadratmeterpris", u("dk-kvadratmeterpris", [
        shadow(320, G, 150), p(map_card(230, 150), 290, 285, 1, -4), p(pin(96, C["coral2"]), 320, 250), p(ruler_h(), 540, 360, .9, -8),
        p(tag(90, 58, C["vio2"]), 620, 220, 1, 10)], bg=5)),
    # ---------------------------------------------------------------- Opsparing og renter
    ("/dk/renters-rente-beregner.html", "dk-renters-rente", u("dk-renters-rente", [
        shadow(380, G, 200), p(coin_tree(240), 300, G), p(chart_card(180, 130, "line"), 520, 270, 1, 4), p(hourglass(100, C["ind2"]), 660, 340)], bg=6)),
    ("/dk/sparemaal-beregner.html", "dk-sparemaal", u("dk-sparemaal", [
        shadow(300, G, 120), p(target(80), 280, 280), p(dart(130), 330, 240, 1, -30), p(piggy(150, C["pink"]), 520, 350), shadow(520, G, 70),
        p(dkk(22), 630, 230)], bg=7)),
    ("/dk/noedopsparing-beregner.html", "dk-noedopsparing", u("dk-noedopsparing", [
        p(harbour(700), 400, 360), p(lighthouse(220), 560, 362), shadow(300, 362, 100), p(lifebuoy(66), 300, 290), p(jar(110, C["gold3"], .5), 160, 362),
        p(rain_cloud(120), 330, 120)], bg=1, ground=False)),
    ("/dk/inflationsberegner.html", "dk-inflation", u("dk-inflation", [
        shadow(300, G, 140), p(basket(200), 280, G), p(balloon(46, C["coral"]), 440, 160), p(arrow(110, C["vio"], -50, 16), 540, 270),
        p(tag(84, 54, C["lav"]), 650, 330, 1, -10)], bg=2)),
    # ---------------------------------------------------------------- Lån og budget
    ("/dk/laaneberegner.html", "dk-laan", u("dk-laan", [
        shadow(300, G, 130), p(bank(190), 250, G), p(stairs(5, 170, 120, C["ind2"], True), 470, G), p(calculator(100, 136), 640, 330, 1, 8),
        shadow(640, G, 45)], bg=3)),
    ("/dk/afbetalingsberegner.html", "dk-afbetaling", u("dk-afbetaling", [
        shadow(300, G, 130), p(credit_card(160, 102, C["coral2"]), 260, 280, 1, -12), p(chain(4, C["ink2"]), 450, 300, 1, 10),
        p(scissors(), 470, 220, .9, -20), p(calendar(110, 110, mark=(0, 2), band=C["vio"]), 630, 300, 1, 6)], bg=5)),
    ("/dk/50-30-20-budget-beregner.html", "dk-50-30-20", u("dk-50-30-20", [
        shadow(380, G, 200), p(envelope(150, 100, C["vio"]), 220, 330, 1, -6), p(envelope(120, 80, C["sky2"]), 390, 340, 1, 4),
        p(envelope(96, 64, C["pink"]), 530, 350, 1, -3), p(pie(66, (.5, .3, .2), [C["vio"], C["sky2"], C["pink"]]), 640, 220)], bg=0)),
    ("/dk/money/budgetberegner.html", "dk-budget", u("dk-budget", [
        shadow(320, G, 150), p(lined_paper(190, 220, False), 260, 300, .95, -5), p(pencil(150), 320, 250, 1, 40),
        p(wallet(140, 98), 500, 350), shadow(500, G, 65), p(candle(80, C["lav2"]), 640, G)], bg=4)),
    ("/dk/money/samlelaan-beregner.html", "dk-samlelaan", u("dk-samlelaan", [
        shadow(320, G, 160), p(credit_card(110, 70, C["sky2"]), 200, 220, 1, -16), p(credit_card(110, 70, C["pink"]), 220, 290, 1, 6),
        p(credit_card(110, 70, C["lav"]), 200, 350, 1, -4), p(arrow(120, C["vio"], 0, 16), 370, 290), p(envelope(130, 88, C["ind2"]), 560, 320, 1, 4)], bg=7)),
    # ---------------------------------------------------------------- Bil og brændstof
    ("/dk/braendstof-beregner.html", "dk-braendstof", u("dk-braendstof", [
        p(wind_turbine(220), 160, 300), p(wind_turbine(170), 260, 300), p(road(700), 400, 350), shadow(420, 352, 120),
        p(car(220, C["ind2"]), 420, 334), p(fuel_pump(160), 640, 350)], bg=3, ground=False)),
    ("/dk/home/beregn-km-pr-liter.html", "dk-km-pr-liter", u("dk-km-pr-liter", [
        shadow(300, G, 140), p(meter(76), 230, 290), p(droplet(36, C["sky2"]), 370, 220), shadow(500, G, 100), p(car(190, C["vio2"]), 500, G - 6),
        p(pin(80, C["coral2"]), 650, 300)], bg=6)),
    # ---------------------------------------------------------------- Hverdagsværktøjer
    ("/dk/rejsebudget-beregner.html", "dk-rejsebudget", u("dk-rejsebudget", [
        p(harbour(700), 400, 360), p(row_houses(4, 58, 5), 260, 362), shadow(560, 362, 70), p(suitcase(110, 140, C["vio"]), 560, 362 - 80),
        p(plane(.75, C["ind2"]), 600, 140)], bg=5, ground=False)),
    ("/dk/beregn-elforbrug.html", "dk-elforbrug", u("dk-elforbrug", [
        shadow(320, G, 150), p(washing_machine(140), 250, G), p(plug(110), 400, 300, 1, -15), p(meter(62), 540, 280), shadow(540, G, 50),
        p(bolt(70, C["gold"]), 650, 230)], bg=2)),
    ("/dk/hvornaar-er-stroemmen-billigst.html", "dk-stroem-billigst", u("dk-stroem-billigst", [
        shadow(400, G, 200), p(price_bars(), 400, G), p(wind_turbine(230), 640, G), p(socket_clock(46), 170, 190, .9),
        p(moon(26, C["gold3"]), 520, 110)], bg=0)),
    ("/dk/beregn-alder.html", "dk-alder", u("dk-alder", [
        p(pennants(420), 400, 70), shadow(300, G, 130), p(gift(130, C["vio2"], C["coral"]), 300, G - 10), p(balloon(42, C["sky2"]), 170, 230),
        p(calendar(130, 130, mark=(2, 1), band=C["coral2"]), 540, 300, 1, 5), shadow(540, G, 55)], bg=1)),
    ("/dk/dage-mellem-to-datoer.html", "dk-dage-mellem", u("dk-dage-mellem", [
        shadow(400, G, 220), p(calendar(140, 140, mark=(0, 1), band=C["sky2"]), 230, 280, 1, -6), p(bridge(220), 400, 300),
        p(calendar(140, 140, mark=(3, 4), band=C["vio2"]), 570, 280, 1, 6)], bg=4)),
    ("/dk/hvor-mange-dage-til-jul.html", "dk-dage-til-jul", u("dk-dage-til-jul", [
        shadow(290, G, 130), p(xmas_tree(220), 260, G), p(julehjerte(80), 460, 240), p(julehjerte(56, C["vio2"]), 620, 200),
        p(candle(90), 560, G), shadow(560, G, 40), p(star(14, C["white"]), 150, 140)], bg=7)),
    ("/dk/home/kalkun-pr-person.html", "dk-kalkun", u("dk-kalkun", [
        shadow(300, G, 150), p(roast_platter(240), 290, G - 6), p(family(), 530, G, .85), p(candle(80), 670, G), shadow(670, G, 30),
        p(star(14, C["gold3"]), 160, 150)], bg=6)),
    ("/dk/ordtaeller.html", "dk-ordtaeller", u("dk-ordtaeller", [
        shadow(320, G, 150), p(word_blocks(220, 160), 290, 300), p(magnifier(50), 470, 250), p(books(150), 620, G)], bg=6)),
    ("/dk/stopur-online.html", "dk-stopur", u("dk-stopur", [
        shadow(300, G, 140), p(stopwatch(100), 280, 270), p(cargo_bike(220, C["ind"], C["coral2"]), 540, G), shadow(540, G, 110)], bg=3)),
    # ---------------------------------------------------------------- Sundhed
    ("/dk/bmi-beregner.html", "dk-bmi", u("dk-bmi", [
        shadow(320, G, 150), p(scales(200, 6, 120), 260, G), p(person(150, C["ind2"]), 450, G), shadow(450, G, 40),
        p(cargo_bike(170, C["vio"], C["sky2"]), 620, G, .9)], bg=0)),
    ("/dk/aegloesningsberegner.html", "dk-aegloesning", u("dk-aegloesning", [
        shadow(340, G, 160), p(calendar(150, 150, mark=(2, 2), band=C["pink"]), 270, 290, 1, -4), p(flower(40, C["lilac"], C["gold3"]), 470, 240),
        p(heart(26, C["coral"]), 560, 180), p(flower(30, C["pink"], C["vio2"]), 620, 320)], bg=5)),
    ("/dk/iq-test-gratis.html", "dk-iq", u("dk-iq", [
        shadow(320, G, 150), p(bulb(150), 260, 330), p(word_blocks(160, 120), 450, 300, .9, 4), p(atom(46), 620, 200), p(dice(64, 4), 630, 330, 1, -10)], bg=2)),
    # ---------------------------------------------------------------- Graviditet og baby
    ("/dk/terminsberegner.html", "dk-termin", u("dk-termin", [
        shadow(300, G, 140), p(stroller(190), 280, G), p(calendar(140, 140, mark=(3, 2), band=C["sky2"]), 490, 290, 1, 4), shadow(490, G, 55),
        p(star(22, C["gold3"]), 640, 170), p(moon(30, C["lav"]), 650, 280)], bg=6)),
    ("/dk/health/vaekstkurve-baby.html", "dk-vaekstkurve", u("dk-vaekstkurve", [
        shadow(320, G, 150), p(chart_card(190, 140, "line"), 270, 280, 1, 4), p(baby_bottle(130), 440, G), shadow(440, G, 36),
        p(ladder(180), 600, G)], bg=1)),
    # ---------------------------------------------------------------- Skole og eksamen
    ("/dk/home/karakterberegner.html", "dk-karakter", u("dk-karakter", [
        shadow(320, G, 150), p(grad_cap(170), 270, 250, .9, -8), p(books(180), 270, G), p(chart_card(170, 120, "bars"), 500, 290, 1, -4),
        p(star(20, C["gold3"]), 650, 180)], bg=4)),
    ("/dk/home/karakterberegner-eksamen.html", "dk-eksamen", u("dk-eksamen", [
        shadow(320, G, 150), p(exam_sheet(140, 180), 260, 290, 1, 6), shadow(260, G, 60), p(mountain_flag(200), 480, G), p(alarm_clock(46), 640, 320)], bg=3)),
    ("/dk/home/karakterberegner-procent.html", "dk-karakter-procent", u("dk-karakter-procent", [
        shadow(320, G, 150), p(answer_card(150, 190, 6), 260, 290, 1, -4), p(pie(64, (.7, .3), [C["ind2"], C["lav2"]]), 450, 240),
        p(pencil(150), 600, 300, 1, -40)], bg=5)),
    # ---------------------------------------------------------------- Matematik / aktier
    ("/dk/procentregner.html", "dk-procent", u("dk-procent", [
        shadow(300, G, 130), p(calculator(130, 180), 250, 290), shadow(250, G, 55), p(pie(78, (.4, .6), [C["vio2"], C["lav2"]]), 440, 250),
        p(tag(96, 60, C["coral"]), 610, 320, 1, 10)], bg=7)),
    ("/dk/money/udbytteprocent-beregner.html", "dk-udbytte", u("dk-udbytte", [
        shadow(330, G, 170), p(chart_card(200, 140, "bars"), 280, 280, 1, -3), p(coin_stack(4), 470, G), p(dkk(24), 600, 260), p(dkk(18), 650, 330),
        p(sparkle(560, 160, 14, C["gold3"]), 0, 0)], bg=0)),
]
