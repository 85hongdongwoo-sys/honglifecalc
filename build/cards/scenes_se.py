"""Sverige (/se/) card scenes — 2026-12-24. Same rules as scenes_intl.py: no text, no numbers, no faces,
blue-violet palette, no brown/green, a different scene for every card.
Swedish props (only in this file): Dala horse (dalahäst, blue-violet with folk pattern), red-and-white cottage
(stuga with white corners), crown coin (krona with a small crown), crayfish (kräfta, coral), midsummer pole
(majstång with flower rings), Lucia candle crown, archipelago skerries (skärgård) and a three-crown shield.
render: python3 /tmp/se_work/render_se.py  (re-reads card_images.json right before writing; other agents write it too)"""
from lib import *
from scenes_intl import cup, basket, apartment, stroller, cash_register, seal
from scenes_br import key_icon
from scenes_dk import lighthouse, harbour, boat, candle, rain_cloud, socket_clock, price_bars, ruler_h, roast_platter, bridge
from scenes_no import aurora, snowflake, baby_bottle

SHEET = "/home/claude/redesign_shots/cards_sheet_se.png"
COLS = 6
p = place
G = 392


def u(key, parts, **kw):
    return lambda: scene(key, parts, **kw)


# ---------------------------------------------------------------- Swedish objects (no text)
def krona(r=30):
    """krona coin: lavender coin with a small three-point crown on the face"""
    cw = r * .9
    crown = (f'<path d="M{-cw*.45:.0f} {r*.18:.0f}L{-cw*.5:.0f} {-r*.28:.0f}L{-cw*.22:.0f} {-r*.05:.0f}L0 {-r*.42:.0f}'
             f'L{cw*.22:.0f} {-r*.05:.0f}L{cw*.5:.0f} {-r*.28:.0f}L{cw*.45:.0f} {r*.18:.0f}z" fill="{C["gold3"]}" stroke="{C["ink2"]}" stroke-width="2" stroke-linejoin="round"/>')
    return (f'<circle r="{r}" fill="{C["ind2"]}" cy="{r*.12:.1f}"/><circle r="{r}" fill="{C["lav"]}"/>'
            f'<circle r="{r*.84:.0f}" fill="none" stroke="{C["paper"]}" stroke-width="2.5" opacity=".8"/>' + crown)


def dala_horse(w=150, col=None):
    """dalahäst: carved horse silhouette in blue-violet with a folk harness pattern (no face)"""
    col = col or C["ind"]
    s = w / 150
    body = (f'<path d="M{-60*s:.0f} 0V{-46*s:.0f}L{-52*s:.0f} {-70*s:.0f}H{18*s:.0f}L{30*s:.0f} {-104*s:.0f}L{46*s:.0f} {-118*s:.0f}'
            f'L{70*s:.0f} {-104*s:.0f}L{74*s:.0f} {-86*s:.0f}L{52*s:.0f} {-80*s:.0f}L{44*s:.0f} {-64*s:.0f}V{-46*s:.0f}L{52*s:.0f} 0'
            f'H{30*s:.0f}L{26*s:.0f} {-34*s:.0f}H{-34*s:.0f}L{-38*s:.0f} 0z" fill="{col}"/>')
    tail = f'<path d="M{-56*s:.0f} {-62*s:.0f}q{-22*s:.0f} {6*s:.0f} {-20*s:.0f} {34*s:.0f}" stroke="{col}" stroke-width="{9*s:.0f}" fill="none" stroke-linecap="round"/>'
    mane = f'<path d="M{24*s:.0f} {-92*s:.0f}L{36*s:.0f} {-112*s:.0f}" stroke="{C["gold3"]}" stroke-width="{6*s:.0f}" stroke-linecap="round"/>'
    harness = (f'<path d="M{-40*s:.0f} {-66*s:.0f}q{30*s:.0f} {26*s:.0f} {62*s:.0f} 0" stroke="{C["paper"]}" stroke-width="{5*s:.0f}" fill="none"/>'
               f'<path d="M{-28*s:.0f} {-52*s:.0f}q{6*s:.0f} {-12*s:.0f} {12*s:.0f} 0q{6*s:.0f} {-12*s:.0f} {12*s:.0f} 0q{6*s:.0f} {-12*s:.0f} {12*s:.0f} 0" stroke="{C["gold3"]}" stroke-width="{4*s:.0f}" fill="none"/>'
               f'<circle cx="{-46*s:.0f}" cy="{-54*s:.0f}" r="{5*s:.0f}" fill="{C["coral"]}"/><circle cx="{34*s:.0f}" cy="{-56*s:.0f}" r="{5*s:.0f}" fill="{C["coral"]}"/>'
               f'<path d="M{40*s:.0f} {-98*s:.0f}l{16*s:.0f} {10*s:.0f}" stroke="{C["paper"]}" stroke-width="{4*s:.0f}"/>')
    return tail + body + mane + harness


def stuga(w=190, col=None):
    """small red cottage with white corner boards, white window frames and a dark roof"""
    col = col or C["coral2"]
    h = w * .52
    return (f'<rect x="{-w*.44:.0f}" y="{-h:.0f}" width="{w*.88:.0f}" height="{h:.0f}" fill="{col}"/>'
            f'<rect x="{-w*.47:.0f}" y="{-h:.0f}" width="{w*.06:.0f}" height="{h:.0f}" fill="{C["paper"]}"/>'
            f'<rect x="{w*.41:.0f}" y="{-h:.0f}" width="{w*.06:.0f}" height="{h:.0f}" fill="{C["paper"]}"/>'
            f'<path d="M{-w*.56:.0f} {-h+3:.0f}L0 {-h-w*.34:.0f}L{w*.56:.0f} {-h+3:.0f}z" fill="{C["ink"]}"/>'
            f'<path d="M{-w*.5:.0f} {-h-1:.0f}L0 {-h-w*.3:.0f}L{w*.5:.0f} {-h-1:.0f}" stroke="{C["paper"]}" stroke-width="6" fill="none" stroke-linejoin="round"/>'
            f'<rect x="{-w*.32:.0f}" y="{-h*.72:.0f}" width="{w*.2:.0f}" height="{h*.34:.0f}" fill="{C["sky"]}" stroke="{C["paper"]}" stroke-width="5"/>'
            f'<path d="M{-w*.22:.0f} {-h*.72:.0f}v{h*.34:.0f}" stroke="{C["paper"]}" stroke-width="3"/>'
            f'<rect x="{w*.06:.0f}" y="{-h*.66:.0f}" width="{w*.2:.0f}" height="{h*.66:.0f}" fill="{C["ink2"]}" stroke="{C["paper"]}" stroke-width="5"/>'
            f'<rect x="{w*.2:.0f}" y="{-h-w*.28:.0f}" width="{w*.08:.0f}" height="{w*.14:.0f}" fill="{C["paper"]}"/>')


def kraft(w=150, col=None):
    """crayfish (kräfta) seen from above: body, two claws, tail fan (no eyes)"""
    col = col or C["coral2"]
    s = w / 150
    seg = ''.join(f'<ellipse cx="0" cy="{(14 + i * 13) * s:.0f}" rx="{(18 - i * 2) * s:.0f}" ry="{7 * s:.0f}" fill="{col}" stroke="{C["coral"]}" stroke-width="2"/>' for i in range(4))
    return (f'<path d="M{-6*s:.0f} {-34*s:.0f}L{-40*s:.0f} {-62*s:.0f}M{6*s:.0f} {-34*s:.0f}L{40*s:.0f} {-62*s:.0f}" stroke="{col}" stroke-width="{7*s:.0f}" stroke-linecap="round"/>'
            f'<ellipse cx="{-48*s:.0f}" cy="{-74*s:.0f}" rx="{14*s:.0f}" ry="{22*s:.0f}" fill="{col}" transform="rotate(-25 {-48*s:.0f} {-74*s:.0f})"/>'
            f'<ellipse cx="{48*s:.0f}" cy="{-74*s:.0f}" rx="{14*s:.0f}" ry="{22*s:.0f}" fill="{col}" transform="rotate(25 {48*s:.0f} {-74*s:.0f})"/>'
            f'<path d="M{-4*s:.0f} {-44*s:.0f}q{-30*s:.0f} {-40*s:.0f} {-60*s:.0f} {-50*s:.0f}M{4*s:.0f} {-44*s:.0f}q{30*s:.0f} {-40*s:.0f} {60*s:.0f} {-50*s:.0f}" stroke="{C["coral"]}" stroke-width="2.5" fill="none"/>'
            + ''.join(f'<path d="M{-16*s:.0f} {(-14 + i * 10) * s:.0f}l{-22*s:.0f} {8*s:.0f}M{16*s:.0f} {(-14 + i * 10) * s:.0f}l{22*s:.0f} {8*s:.0f}" stroke="{col}" stroke-width="{4*s:.0f}" stroke-linecap="round"/>' for i in range(3)) +
            f'<ellipse cx="0" cy="{-14*s:.0f}" rx="{20*s:.0f}" ry="{30*s:.0f}" fill="{col}"/>' + seg +
            f'<path d="M0 {64*s:.0f}l{-18*s:.0f} {14*s:.0f}h{36*s:.0f}z" fill="{col}"/>')


def maypole(h=250):
    """majstång: tall pole with a cross bar, two hanging flower rings and pennant ribbons (violet/pink, no leaves)"""
    ring = lambda cx, cy, r: (f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{r:.0f}" fill="none" stroke="{C["vio2"]}" stroke-width="9"/>'
                              + ''.join(f'<circle cx="{cx + r*math.cos(a):.0f}" cy="{cy + r*math.sin(a):.0f}" r="5" fill="{C["pink"] if i % 2 else C["paper"]}"/>'
                                        for i, a in enumerate([k * math.pi / 4 for k in range(8)])))
    return (f'<rect x="-6" y="{-h:.0f}" width="12" height="{h:.0f}" rx="5" fill="{C["ind"]}"/>'
            f'<rect x="{-h*.32:.0f}" y="{-h*.72:.0f}" width="{h*.64:.0f}" height="10" rx="5" fill="{C["ind"]}"/>'
            f'<path d="M-6 {-h:.0f}q-30 10 -18 34M6 {-h:.0f}q30 10 18 34" stroke="{C["sky2"]}" stroke-width="5" fill="none"/>'
            + ring(-h * .28, -h * .72 + 30, 24) + ring(h * .28, -h * .72 + 30, 24) +
            f'<path d="M0 {-h*.66:.0f}q-40 20 -46 90M0 {-h*.66:.0f}q40 20 46 90" stroke="{C["gold3"]}" stroke-width="4" fill="none"/>')


def lucia_crown(r=70):
    """Lucia candle crown: ring with seven candles and small flames"""
    cs = ''.join(f'<rect x="{x-5:.0f}" y="{-42 - abs(x)*.18:.0f}" width="10" height="{38 + abs(x)*.0:.0f}" rx="3" fill="{C["paper"]}"/>'
                 f'<path d="M{x:.0f} {-58 - abs(x)*.18:.0f}q7 9 0 15q-7 -6 0 -15z" fill="{C["gold"]}"/>' for x in (-60, -40, -20, 0, 20, 40, 60))
    return (f'<circle cy="-60" r="{r*.7:.0f}" fill="{C["gold3"]}" opacity=".18"/>' + cs +
            f'<ellipse cx="0" cy="0" rx="{r:.0f}" ry="{r*.26:.0f}" fill="none" stroke="{C["vio2"]}" stroke-width="12"/>'
            + ''.join(f'<circle cx="{r*math.cos(a):.0f}" cy="{r*.26*math.sin(a):.0f}" r="5" fill="{C["coral2"]}"/>' for a in [k * math.pi / 5 for k in range(10)]))


def skerries(w=520):
    """archipelago: low rounded granite islets (lavender) in a water band"""
    return (f'<rect x="{-w/2}" y="-4" width="{w}" height="34" rx="14" fill="{C["sky"]}" opacity=".6"/>'
            f'<path d="M{-w*.42:.0f} 4q{w*.08:.0f} -46 {w*.18:.0f} 0z" fill="{C["lav"]}"/>'
            f'<path d="M{-w*.12:.0f} 4q{w*.05:.0f} -28 {w*.11:.0f} 0z" fill="{C["lav2"]}"/>'
            f'<path d="M{w*.14:.0f} 4q{w*.1:.0f} -56 {w*.24:.0f} 0z" fill="{C["lav"]}"/>'
            f'<path d="M{-w*.3:.0f} 20h60M{w*.0:.0f} 22h70M{w*.3:.0f} 18h50" stroke="#fff" stroke-width="4" stroke-linecap="round" opacity=".8"/>')


def three_crowns(h=150):
    """blue shield with three small gold crowns (state emblem style, no text)"""
    def cr(x, y, s=1):
        return (f'<path d="M{x-16*s:.0f} {y+8*s:.0f}L{x-18*s:.0f} {y-10*s:.0f}L{x-8*s:.0f} {y-2*s:.0f}L{x:.0f} {y-16*s:.0f}L{x+8*s:.0f} {y-2*s:.0f}'
                f'L{x+18*s:.0f} {y-10*s:.0f}L{x+16*s:.0f} {y+8*s:.0f}z" fill="{C["gold3"]}" stroke="{C["gold2"]}" stroke-width="2" stroke-linejoin="round"/>')
    w = h * .8
    return (f'<path d="M{-w/2:.0f} {-h:.0f}H{w/2:.0f}V{-h*.45:.0f}Q{w/2:.0f} {-h*.08:.0f} 0 0Q{-w/2:.0f} {-h*.08:.0f} {-w/2:.0f} {-h*.45:.0f}z" fill="{C["ind"]}"/>'
            f'<path d="M{-w*.42:.0f} {-h*.93:.0f}H{w*.42:.0f}V{-h*.46:.0f}Q{w*.42:.0f} {-h*.14:.0f} 0 {-h*.07:.0f}Q{-w*.42:.0f} {-h*.14:.0f} {-w*.42:.0f} {-h*.46:.0f}z" fill="none" stroke="{C["lav2"]}" stroke-width="3"/>'
            + cr(-w * .2, -h * .72) + cr(w * .2, -h * .72) + cr(0, -h * .38))


def thermo(h=170):
    """thermometer with a high level (heat/electricity cost)"""
    return (f'<rect x="-14" y="{-h:.0f}" width="28" height="{h-20:.0f}" rx="14" fill="{C["paper"]}" stroke="{C["lav"]}" stroke-width="4"/>'
            f'<rect x="-6" y="{-h*.7:.0f}" width="12" height="{h*.6:.0f}" rx="6" fill="{C["coral2"]}"/>'
            f'<circle cy="-14" r="24" fill="{C["coral2"]}" stroke="{C["lav"]}" stroke-width="4"/>'
            + ''.join(f'<path d="M14 {-h + 20 + i*22:.0f}h10" stroke="{C["ind2"]}" stroke-width="3"/>' for i in range(5)))


SCENES = [
    # ---------------------------------------------------------------- Arbete och lön
    ("/se/lon-efter-skatt-kalkylator.html", "se-lon-efter-skatt", u("se-lon-efter-skatt", [
        shadow(250, G, 110), p(doc(130, 175, 5, C["paper"], C["ind"]), 240, 285, 1, -5), p(arrow(100, C["ind2"], 0, 16), 380, 280),
        shadow(540, G, 90), p(wallet(160, 112, C["vio2"]), 545, 345), p(krona(26), 520, 235), p(krona(20), 600, 215), p(krona(16), 655, 268)], bg=2)),
    ("/se/brutto-fran-netto-kalkylator.html", "se-brutto-fran-netto", u("se-brutto-fran-netto", [
        shadow(240, G, 80), p(coin_stack(3), 240, G), p(krona(24), 240, 300), p(arrow(120, C["vio"], 180, 16), 400, 250),
        shadow(560, G, 120), p(coin_stack(6), 560, G), p(krona(28), 560, 240), p(magnifier(40), 680, 200)], bg=5)),
    ("/se/rakna-ut-arbetstid.html", "se-arbetstid", u("se-arbetstid", [
        shadow(280, G, 130), p(clipboard(150, 200), 260, 300, 1, -4), p(clock(58, rim=C["ind2"], hands=(-120, 60)), 450, 230),
        p(cup(90), 600, G), shadow(600, G, 40), p(pencil(130), 470, 345, 1, 70)], bg=6)),
    ("/se/money/rakna-ut-arslon.html", "se-arslon", u("se-arslon", [
        shadow(330, G, 160), p(stairs(5, 220, 150, C["lav"], False), 300, G), p(banknote(110, 58, C["ind2"]), 250, 200, 1, -10),
        p(calendar(120, 120, mark=(3, 3), band=C["vio"]), 520, 290, 1, 5), shadow(520, G, 50), p(krona(24), 650, 340)], bg=1)),
    ("/se/money/lon-per-sekund.html", "se-lon-per-sekund", u("se-lon-per-sekund", [
        shadow(300, G, 100), p(stopwatch(80), 300, 300), p(krona(22), 450, 190), p(krona(18), 500, 250), p(krona(14), 540, 300),
        shadow(620, G, 60), p(coin_stack(4), 630, G)], bg=4)),
    ("/se/home/timmar-till-decimaltal.html", "se-timmar-decimal", u("se-timmar-decimal", [
        shadow(270, G, 100), p(hourglass(150, C["vio2"]), 260, G - 4), p(arrow(100, C["ind2"], 0, 14), 400, 270),
        shadow(540, G, 80), p(calculator(140, 190), 540, 300, 1, 4)], bg=3)),
    # ---------------------------------------------------------------- Skatt och avgifter
    ("/se/momskalkylator.html", "se-moms", u("se-moms", [
        shadow(300, G, 150), p(cart(200), 290, G), p(tag(120, 76, C["vio"]), 500, 230, 1, -14), p(tag(86, 56, C["sky2"]), 600, 320, 1, 12),
        p(receipt(90, 140), 660, 210, 1, 8)], bg=4)),
    ("/se/rot-rut-kalkylator.html", "se-rot-rut", u("se-rot-rut", [
        shadow(260, G, 130), p(stuga(190), 260, G), p(hard_hat(110, C["gold3"]), 450, 330), shadow(450, G, 50),
        p(receipt(90, 130), 590, 260, 1, 8), p(arrow(80, C["ind2"], -90, 14), 680, 300)], bg=0)),
    ("/se/lagfart-pantbrev-kalkylator.html", "se-lagfart", u("se-lagfart", [
        shadow(250, G, 110), p(house(160, C["lav2"], C["ind"]), 250, G), p(doc(130, 170, 4, C["paper2"], C["vio"]), 450, 285, 1, 6),
        p(seal(28), 490, 330), p(key_icon(), 630, 280, 1, -14)], bg=7)),
    # ---------------------------------------------------------------- Bidrag och pension
    ("/se/bidrag/", "se-bidrag", u("se-bidrag", [
        shadow(300, G, 150), p(umbrella(125, C["vio2"]), 300, 335), p(family(), 300, G), p(heart(30, C["pink"]), 470, 200),
        p(three_crowns(140), 600, G), shadow(600, G, 50)], bg=5)),
    ("/se/barnbidrag-kalkylator.html", "se-barnbidrag", u("se-barnbidrag", [
        shadow(270, G, 120), p(dala_horse(150, C["sky2"]), 250, G), p(dala_horse(90, C["vio2"]), 370, G),
        p(envelope(130, 86, C["lav2"], True), 540, 300, 1, -6), p(krona(24), 530, 235), p(krona(18), 590, 220),
        p(calendar(90, 90, mark=(1, 1), band=C["ind"]), 680, 330, 1, 6)], bg=6)),
    ("/se/foraldrapenning-kalkylator.html", "se-foraldrapenning", u("se-foraldrapenning", [
        shadow(290, G, 140), p(stroller(200), 280, G), p(heart(26, C["coral"]), 210, 170), p(heart(18, C["pink"]), 360, 160),
        p(calendar(130, 130, mark=(1, 4), band=C["vio2"]), 500, 290, 1, -5), shadow(500, G, 55), p(krona(22), 640, 330)], bg=2)),
    ("/se/pensionskalkylator.html", "se-pension", u("se-pension", [
        p(skerries(700), 400, 362), p(lighthouse(230), 190, 362), shadow(470, 360, 90), p(beach_chair(), 470, 360),
        p(hourglass(100, C["vio2"]), 640, 330), p(sun(30), 640, 130)], bg=3, ground=False)),
    ("/se/money/pension-hur-mycket-behovs.html", "se-pension-behov", u("se-pension-behov", [
        shadow(300, G, 130), p(jar(150, C["lav"], .7), 270, G), shadow(270, G, 55), p(krona(22), 270, 250), p(magnifier(46), 450, 250),
        p(chart_card(150, 110, "line"), 620, 330, 1, 6)], bg=1)),
    # ---------------------------------------------------------------- Bostad och hyra
    ("/se/hyra-eller-kopa-kalkylator.html", "se-hyra-eller-kopa", u("se-hyra-eller-kopa", [
        shadow(400, G, 200), p(scales(260, -8, 170), 400, G), p(stuga(90), 300, 262, .9), p(apartment(80, 130), 500, 262, .8),
        p(key_icon(), 160, 200, .8, 20)], bg=4)),
    ("/se/money/rakna-ut-kontantinsats.html", "se-kontantinsats", u("se-kontantinsats", [
        shadow(270, G, 120), p(house(160, C["sky"], C["ink"]), 260, G), p(piggy(160, C["vio2"]), 480, 306), shadow(480, G, 75),
        p(krona(22), 470, 225), p(pie(56, (.15, .85), [C["coral2"], C["lav2"]]), 640, 260)], bg=0)),
    ("/se/money/dela-hyra-rattvist.html", "se-dela-hyra", u("se-dela-hyra", [
        shadow(290, G, 130), p(apartment(150, 240), 270, G), p(krona(20), 470, 330), p(krona(20), 530, 330), p(krona(20), 590, 330),
        p(pie(60, (.34, .33, .33), [C["vio2"], C["sky"], C["pink"]]), 540, 200)], bg=6)),
    ("/se/money/rakna-ut-kvadratmeterpris.html", "se-kvadratmeterpris", u("se-kvadratmeterpris", [
        shadow(320, G, 150), p(map_card(230, 150), 290, 285, 1, -4), p(pin(96, C["coral2"]), 320, 250), p(ruler_h(), 540, 360, .9, -8),
        p(tag(90, 58, C["vio2"]), 620, 220, 1, 10)], bg=5)),
    # ---------------------------------------------------------------- Sparande och ränta
    ("/se/ranta-pa-ranta-kalkylator.html", "se-ranta-pa-ranta", u("se-ranta-pa-ranta", [
        shadow(320, G, 200), p(snowball_curve(280, 170), 300, 330), p(krona(26), 430, 200), p(hourglass(100, C["ind2"]), 640, 340), shadow(640, G, 40)], bg=2)),
    ("/se/sparmal-kalkylator.html", "se-sparmal", u("se-sparmal", [
        shadow(300, G, 120), p(target(80), 280, 280), p(dart(130), 330, 240, 1, -30), p(piggy(150, C["pink"]), 520, 306), shadow(520, G, 70),
        p(krona(22), 640, 240)], bg=7)),
    ("/se/buffertkalkylator.html", "se-buffert", u("se-buffert", [
        shadow(260, G, 100), p(jar(150, C["lav"], .55), 250, G), p(lifebuoy(70), 430, 300), p(rain_cloud(140), 600, 160), p(umbrella(90, C["vio2"]), 610, 330)], bg=3)),
    ("/se/inflationskalkylator.html", "se-inflation", u("se-inflation", [
        shadow(300, G, 130), p(basket(190), 290, G), p(balloon(46, C["coral"]), 470, 190), p(arrow(110, C["vio"], -60, 16), 560, 270),
        p(tag(80, 52, C["sky2"]), 650, 340, 1, 10)], bg=1)),
    # ---------------------------------------------------------------- Lån och budget
    ("/se/lanekalkylator.html", "se-lan", u("se-lan", [
        shadow(270, G, 130), p(bank(200), 270, G), p(stairs(5, 200, 130, C["lav"], True), 520, G), p(calculator(110, 150), 670, 320, 1, 6)], bg=0)),
    ("/se/avbetalningskalkylator.html", "se-avbetalning", u("se-avbetalning", [
        shadow(300, G, 120), p(credit_card(170, 108, C["ind2"]), 280, 300, 1, -10), p(scissors(1), 420, 260, 1, 30), p(chain(3), 540, 350),
        p(calendar(100, 100, mark=(2, 2), band=C["vio"]), 630, 230, 1, 6)], bg=4)),
    ("/se/50-30-20-budgetkalkylator.html", "se-50-30-20", u("se-50-30-20", [
        shadow(350, G, 190), p(jar(170, C["vio2"], .5), 240, G), p(jar(130, C["sky"], .3), 360, G), p(jar(100, C["pink"], .2), 460, G),
        p(pie(70, (.5, .3, .2), [C["vio2"], C["sky"], C["pink"]]), 620, 270)], bg=6)),
    ("/se/money/budgetkalkyl.html", "se-budget", u("se-budget", [
        shadow(290, G, 130), p(lined_paper(200, 230), 280, 300, 1, -4), p(pencil(150), 300, 360, 1, -40), p(wallet(150, 104), 540, 340), shadow(540, G, 70),
        p(candle(90), 670, G)], bg=5)),
    ("/se/money/samla-lan-kalkyl.html", "se-samla-lan", u("se-samla-lan", [
        p(credit_card(120, 76, C["vio"]), 200, 220, 1, -12), p(credit_card(120, 76, C["sky2"]), 210, 300, 1, 8), p(credit_card(120, 76, C["pink"]), 230, 370, 1, -4),
        p(arrow(110, C["ind2"], 0, 16), 390, 300), shadow(560, G, 80), p(envelope(160, 104, C["lav2"]), 560, 330)], bg=2)),
    # ---------------------------------------------------------------- Bil och bränsle
    ("/se/fordonsskatt-kalkylator.html", "se-fordonsskatt", u("se-fordonsskatt", [
        p(road(700), 400, 400), p(car(230, C["vio2"]), 300, 380), p(three_crowns(120), 520, 380), p(receipt(90, 130), 650, 260, 1, 8)], bg=7, ground=False)),
    ("/se/branslekostnad-kalkylator.html", "se-branslekostnad", u("se-branslekostnad", [
        p(road(700), 400, 400), p(stuga(120), 150, 352), p(car(230, C["ind2"]), 400, 380), p(fuel_pump(180), 640, 380), p(krona(20), 520, 220)], bg=3, ground=False)),
    ("/se/home/rakna-ut-bransleforbrukning.html", "se-bransleforbrukning", u("se-bransleforbrukning", [
        shadow(280, G, 110), p(meter(80), 280, 300), p(droplet(36, C["sky2"]), 430, 260), p(car(170, C["coral2"]), 570, G - 10), shadow(570, G, 80)], bg=1)),
    # ---------------------------------------------------------------- Vardagsverktyg
    ("/se/rakna-ut-alder.html", "se-alder", u("se-alder", [
        p(pennants_line := f'<path d="M-200 0q200 60 400 0" stroke="{C["ink2"]}" stroke-width="3" fill="none"/>' + ''.join(
            f'<path d="M{-180 + i*60} {16 - abs(i-3)*3}l14 34l14 -34z" fill="{[C["ind"], C["gold3"]][i % 2]}"/>' for i in range(7)), 400, 90),
        shadow(260, G, 80), p(gift(120, C["vio2"]), 260, G), p(balloon(48, C["sky"]), 420, 220), p(calendar(130, 130, mark=(2, 1), band=C["ind"]), 590, 300, 1, 5)], bg=0)),
    ("/se/rakna-dagar-mellan-datum.html", "se-dagar-mellan", u("se-dagar-mellan", [
        p(skerries(660), 400, 380), p(calendar(130, 130, mark=(1, 1), band=C["vio"]), 220, 260, 1, -6), p(bridge(300), 400, 300),
        p(calendar(130, 130, mark=(3, 4), band=C["ind"]), 580, 260, 1, 6)], bg=4, ground=False)),
    ("/se/dagar-kvar-till-jul.html", "se-jul", u("se-jul", [
        shadow(250, G, 110), p(xmas_tree(230), 250, G), p(lucia_crown(70), 470, 330), p(star(26, C["gold3"]), 640, 160),
        p(dala_horse(100, C["coral2"]), 640, G), p(snowflake(20), 400, 130)], bg=6)),
    ("/se/rakna-ut-elkostnad.html", "se-elkostnad", u("se-elkostnad", [
        shadow(280, G, 100), p(washing_machine(150), 270, G), p(plug(120), 430, 300), p(meter(70), 560, 280), p(bolt(100, C["gold"]), 680, 300)], bg=5)),
    ("/se/valutaomvandlare.html", "se-valuta", u("se-valuta", [
        shadow(300, G, 110), p(globe(80), 300, 290), p(krona(30), 470, 230), p(arrow(80, C["vio"], 20, 14), 560, 250),
        p(banknote(120, 64, C["sky2"]), 620, 340, 1, -8)], bg=3)),
    ("/se/norrsken-prognos.html", "se-norrsken", u("se-norrsken", [
        p(aurora(420), 420, 150), p(skerries(700), 400, 380), p(stuga(130), 260, 352), p(moon(34, C["gold3"]), 650, 110),
        p(star(12, C["white"]), 160, 90), p(star(10, C["white"]), 560, 70)], bg=7, ground=False)),
    ("/se/helgdagar-2027.html", "se-helgdagar", u("se-helgdagar", [
        shadow(240, G, 90), p(maypole(250), 240, G), p(calendar(140, 140, mark=(2, 3), band=C["coral2"]), 450, 300, 1, -4),
        p(kraft(120), 640, 300, 1, 15)], bg=2)),
    ("/se/resebudget-kalkylator.html", "se-resebudget", u("se-resebudget", [
        p(skerries(700), 400, 380), p(boat(180, C["vio2"]), 250, 380), p(suitcase(100, 130, C["ind2"]), 480, 340), p(plane(1, C["sky2"]), 600, 150)], bg=1, ground=False)),
    ("/se/stoppur-online.html", "se-stoppur", u("se-stoppur", [
        shadow(320, G, 120), p(stopwatch(100), 320, 290), p(skis_cross := f'<g transform="rotate(-70)"><rect x="-110" y="-6" width="220" height="12" rx="6" fill="{C["sky2"]}"/></g><g transform="rotate(-110)"><rect x="-110" y="-6" width="220" height="12" rx="6" fill="{C["vio2"]}"/></g>', 560, 290),
        shadow(560, G, 70)], bg=0)),
    ("/se/rakna-ord.html", "se-rakna-ord", u("se-rakna-ord", [
        shadow(300, G, 130), p(word_blocks(240, 170), 290, 300), p(magnifier(50), 470, 250), p(books(160), 620, G), shadow(620, G, 70)], bg=4)),
    # ---------------------------------------------------------------- Hälsa / graviditet
    ("/se/bmi-kalkylator.html", "se-bmi", u("se-bmi", [
        shadow(300, G, 140), p(scales(220, -6, 150), 300, G), p(person(150, C["vio2"]), 520, G), shadow(520, G, 40), p(heart(24, C["pink"]), 640, 220)], bg=6)),
    ("/se/rakna-ut-agglossning.html", "se-agglossning", u("se-agglossning", [
        shadow(290, G, 100), p(calendar(150, 150, mark=(2, 2), band=C["pink"]), 290, 300, 1, -4), p(flower(46, C["pink"]), 470, 280),
        p(flower(34, C["lav"]), 560, 340), p(heart(28, C["coral"]), 640, 230)], bg=2)),
    ("/se/iq-test-gratis.html", "se-iq", u("se-iq", [
        shadow(270, G, 90), p(bulb(170), 270, G), p(doc(120, 150, 4, C["paper"], C["vio"]), 440, 300, 1, 6), p(atom(56), 600, 220), p(dice(60, 5), 640, 350, 1, 12)], bg=5)),
    ("/se/rakna-ut-bf.html", "se-bf", u("se-bf", [
        shadow(280, G, 130), p(stroller(190), 270, G), p(calendar(130, 130, mark=(3, 2), band=C["vio2"]), 480, 290, 1, 5), p(star(22, C["gold3"]), 630, 170),
        p(moon(36, C["lav"]), 650, 300)], bg=7)),
    ("/se/health/tillvaxtkurva-bebis.html", "se-tillvaxtkurva", u("se-tillvaxtkurva", [
        shadow(290, G, 130), p(chart_card(220, 160, "line"), 290, 300, 1, -3), p(baby_bottle(150), 500, G), shadow(500, G, 40), p(ladder(200), 640, G)], bg=3)),
    # ---------------------------------------------------------------- Prov och antagning
    ("/se/home/betygsraknare.html", "se-betyg", u("se-betyg", [
        shadow(280, G, 120), p(books(200), 280, G), p(grad_cap(150), 280, 230), p(chart_card(160, 120, "bars"), 500, 300, 1, 4), p(star(24, C["gold3"]), 640, 200)], bg=1)),
    ("/se/home/rakna-ut-slutbetyg.html", "se-slutbetyg", u("se-slutbetyg", [
        shadow(270, G, 100), p(exam_sheet(140, 190), 260, 300, 1, -5), p(mountain_flag(240), 490, G), p(alarm_clock(46), 660, 330)], bg=6)),
    ("/se/home/provresultat-procent.html", "se-provresultat", u("se-provresultat", [
        shadow(280, G, 110), p(answer_card(150, 190), 280, 300, 1, -4), p(pie(70, (.75, .25), [C["vio2"], C["lav2"]]), 490, 270), p(pencil(150), 640, 300, 1, 60)], bg=0)),
    ("exam:se/hogskoleprovet", "se-hogskoleprovet", u("se-hogskoleprovet", [
        shadow(260, G, 120), p(answer_card(160, 200), 250, 300, 1, -5), p(exam_sheet(140, 190, C["paper2"]), 420, 300, 1, 5),
        p(stopwatch(56), 590, 250), p(grad_cap(130), 620, 360)], bg=4)),
    # ---------------------------------------------------------------- Aktier / matte
    ("/se/money/rakna-ut-direktavkastning.html", "se-direktavkastning", u("se-direktavkastning", [
        shadow(300, G, 130), p(chart_card(200, 150, "bars"), 290, 300, 1, -3), p(coin_stack(5), 520, G), p(krona(24), 520, 250), p(krona(20), 640, 300)], bg=2)),
    ("/se/procentraknare.html", "se-procent", u("se-procent", [
        shadow(280, G, 110), p(calculator(150, 200), 280, 300, 1, -4), p(pie(70, (.3, .7), [C["coral2"], C["lav2"]]), 480, 260), p(tag(110, 70, C["vio"]), 630, 330, 1, 10)], bg=5)),
]
