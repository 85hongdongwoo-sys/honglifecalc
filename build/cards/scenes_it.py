"""Italia (/it/) card scenes — 2026-12-23. Same rules as scenes_intl.py: no text, no digits, no faces,
blue-violet palette, no brown/green, a different scene for every card.
Italian props (only in this file): moka coffee pot, espresso cup, scooter, amphitheatre arches, leaning
bell tower, gondola on a canal, lemons (yellow, lilac leaves), pizza, arcade (portici), cathedral dome, euro coin.
render: python3 /tmp/it_work/render_it.py [--write]  (re-reads card_images.json right before writing; other agents write it too)"""
from lib import *
from scenes_intl import cup, basket, apartment, stroller, cash_register, seal, laptop
from scenes_br import key_icon
from scenes_fr import payslip

SHEET = "/home/claude/redesign_shots/cards_sheet_it.png"
COLS = 6
p = place
G = 392


def u(key, parts, **kw):
    return lambda: scene(key, parts, **kw)


# ---------------------------------------------------------------- Italian objects (no text)
def euro(r=30):
    """euro coin: violet outer ring, golden centre, small stars on the ring"""
    stars = ''.join(f'<circle cx="{r*.82*math.cos(2*math.pi*i/12):.1f}" cy="{r*.82*math.sin(2*math.pi*i/12):.1f}" r="{r*.06:.1f}" fill="{C["paper"]}"/>' for i in range(12))
    return (f'<circle r="{r}" fill="{C["ink2"]}" cy="{r*.12:.1f}"/><circle r="{r}" fill="{C["vio2"]}"/>' + stars +
            f'<circle r="{r*.66:.1f}" fill="{C["gold"]}"/><circle r="{r*.5:.1f}" fill="none" stroke="{C["gold2"]}" stroke-width="{r*.08:.1f}"/>'
            f'<path d="M{-r*.4:.1f} {-r*.2:.1f}a{r*.45:.1f} {r*.45:.1f} 0 0 1 {r*.3:.1f} {-r*.25:.1f}" stroke="#fff" stroke-opacity=".6" stroke-width="{r*.07:.1f}" fill="none" stroke-linecap="round"/>')


def moka(h=170, col=None):
    """octagonal stovetop coffee pot (moka), silver-violet"""
    col = col or C["lav"]
    w = h * .55
    return (f'<path d="M{-w*.42:.0f} 0L{-w*.5:.0f} {-h*.42:.0f}H{w*.5:.0f}L{w*.42:.0f} 0z" fill="{col}"/>'
            f'<rect x="{-w*.56:.0f}" y="{-h*.5:.0f}" width="{w*1.12:.0f}" height="{h*.08:.0f}" rx="4" fill="{C["ind2"]}"/>'
            f'<path d="M{-w*.5:.0f} {-h*.5:.0f}L{-w*.38:.0f} {-h*.9:.0f}H{w*.38:.0f}L{w*.5:.0f} {-h*.5:.0f}z" fill="{C["lav2"]}"/>'
            f'<path d="M{-w*.38:.0f} {-h*.9:.0f}Q0 {-h*1.02:.0f} {w*.38:.0f} {-h*.9:.0f}z" fill="{C["ind"]}"/><circle cy="{-h*.98:.0f}" r="{h*.035:.0f}" fill="{C["ink"]}"/>'
            f'<path d="M{w*.38:.0f} {-h*.86:.0f}l{w*.22:.0f} {-h*.08:.0f}" stroke="{C["lav2"]}" stroke-width="{h*.05:.0f}" stroke-linecap="round"/>'
            f'<path d="M{-w*.46:.0f} {-h*.78:.0f}q{-w*.42:.0f} {h*.05:.0f} {-w*.36:.0f} {h*.3:.0f}l{w*.04:.0f} {h*.1:.0f}" stroke="{C["ink"]}" stroke-width="{h*.06:.0f}" fill="none" stroke-linecap="round"/>'
            f'<path d="M{-w*.1:.0f} {-h*.82:.0f}V{-h*.55:.0f}M{w*.12:.0f} {-h*.82:.0f}V{-h*.55:.0f}" stroke="#fff" stroke-width="4" opacity=".55"/>'
            + ''.join(f'<path d="M{x:.0f} {-h*1.08:.0f}q-8 -14 0 -28t0 -28" stroke="{C["lav"]}" stroke-width="5" fill="none" stroke-linecap="round" opacity=".75"/>' for x in (w*.6, w*.8)))


def espresso(s=1.0):
    """small espresso cup on a saucer, with steam"""
    return (f'<ellipse cy="0" rx="{58*s:.0f}" ry="{12*s:.0f}" fill="{C["lav2"]}"/>'
            f'<path d="M{-34*s:.0f} {-48*s:.0f}h{68*s:.0f}q{-2*s:.0f} {40*s:.0f} {-22*s:.0f} {44*s:.0f}h{-24*s:.0f}q{-20*s:.0f} {-4*s:.0f} {-22*s:.0f} {-44*s:.0f}z" fill="{C["paper"]}"/>'
            f'<ellipse cy="{-48*s:.0f}" rx="{34*s:.0f}" ry="{8*s:.0f}" fill="{C["ink2"]}"/>'
            f'<path d="M{34*s:.0f} {-38*s:.0f}q{22*s:.0f} 0 {16*s:.0f} {18*s:.0f}q{-4*s:.0f} {8*s:.0f} {-20*s:.0f} {6*s:.0f}" stroke="{C["paper"]}" stroke-width="{7*s:.0f}" fill="none"/>'
            + ''.join(f'<path d="M{x*s:.0f} {-62*s:.0f}q-7 -12 0 -24t0 -24" stroke="{C["lav"]}" stroke-width="4" fill="none" stroke-linecap="round" opacity=".8"/>' for x in (-12, 10)))


def scooter(w=230, col=None):
    """classic step-through scooter, side view"""
    col = col or C["sky2"]
    r = w * .13
    return (f'<circle cx="{-w*.32:.0f}" cy="{-r:.0f}" r="{r:.0f}" fill="{C["ink"]}"/><circle cx="{-w*.32:.0f}" cy="{-r:.0f}" r="{r*.45:.0f}" fill="{C["lav2"]}"/>'
            f'<circle cx="{w*.32:.0f}" cy="{-r:.0f}" r="{r:.0f}" fill="{C["ink"]}"/><circle cx="{w*.32:.0f}" cy="{-r:.0f}" r="{r*.45:.0f}" fill="{C["lav2"]}"/>'
            f'<path d="M{-w*.5:.0f} {-r*1.4:.0f}Q{-w*.48:.0f} {-r*3.4:.0f} {-w*.12:.0f} {-r*3.2:.0f}H{w*.06:.0f}L{w*.12:.0f} {-r*1.5:.0f}H{w*.3:.0f}'
            f'Q{w*.44:.0f} {-r*1.6:.0f} {w*.46:.0f} {-r*1.2:.0f}H{-w*.5:.0f}z" fill="{col}"/>'
            f'<path d="M{-w*.2:.0f} {-r*3.25:.0f}h{w*.28:.0f}" stroke="{C["ink2"]}" stroke-width="{r*.5:.0f}" stroke-linecap="round"/>'
            f'<path d="M{w*.3:.0f} {-r*1.6:.0f}L{w*.36:.0f} {-r*4.4:.0f}" stroke="{col}" stroke-width="{r*.55:.0f}" stroke-linecap="round"/>'
            f'<path d="M{w*.26:.0f} {-r*4.5:.0f}h{w*.2:.0f}" stroke="{C["ink"]}" stroke-width="{r*.35:.0f}" stroke-linecap="round"/>'
            f'<circle cx="{w*.42:.0f}" cy="{-r*3.9:.0f}" r="{r*.38:.0f}" fill="{C["gold3"]}"/>'
            f'<path d="M{w*.34:.0f} {-r*1.15:.0f}a{r*1.1:.0f} {r*1.1:.0f} 0 0 1 {-w*.02:.0f} {-r*.95:.0f}" fill="{col}"/>')


def arena(w=320, h=170, col=None):
    """amphitheatre wall: three tiers of round arches (silhouette, no detail)"""
    col = col or C["lav2"]
    out = [f'<path d="M{-w/2:.0f} 0V{-h*.85:.0f}Q0 {-h*1.05:.0f} {w/2:.0f} {-h*.85:.0f}V0z" fill="{col}"/>']
    n = 6
    aw = w / n
    for tier, (y0, hh) in enumerate(((0, h * .34), (-h * .36, h * .26), (-h * .64, h * .2))):
        for i in range(n):
            x = -w / 2 + i * aw + aw * .18
            ww = aw * .64
            out.append(f'<path d="M{x:.0f} {y0:.0f}V{y0-hh+ww/2:.0f}a{ww/2:.0f} {ww/2:.0f} 0 0 1 {ww:.0f} 0V{y0:.0f}z" fill="{C["ind2"]}" opacity="{.55 - tier*.1:.2f}"/>')
    return ''.join(out)


def leaning_tower(h=250, col=None):
    """round bell tower with arcaded rings, tilted"""
    col = col or C["paper"]
    w = h * .26
    rings = ''.join(f'<path d="M{-w/2:.0f} {-h*k/7:.0f}h{w:.0f}" stroke="{C["lav"]}" stroke-width="4"/>' +
                    ''.join(f'<rect x="{-w/2 + 6 + j*(w-12)/4:.0f}" y="{-h*(k+1)/7 + 8:.0f}" width="{(w-12)/4 - 6:.0f}" height="{h/7 - 14:.0f}" rx="5" fill="{C["lav2"]}"/>' for j in range(4))
                    for k in range(1, 7))
    return (f'<g transform="rotate(6)"><rect x="{-w/2:.0f}" y="{-h:.0f}" width="{w:.0f}" height="{h:.0f}" rx="6" fill="{col}"/>{rings}'
            f'<rect x="{-w*.38:.0f}" y="{-h*1.1:.0f}" width="{w*.76:.0f}" height="{h*.12:.0f}" rx="5" fill="{col}"/>'
            f'<path d="M{-w*.38:.0f} {-h*1.1:.0f}h{w*.76:.0f}" stroke="{C["lav"]}" stroke-width="4"/></g>')


def canal(w=700):
    return (f'<rect x="{-w/2}" y="0" width="{w}" height="40" rx="16" fill="{C["sky"]}" opacity=".6"/>'
            f'<path d="M{-w*.42:.0f} 18h80M{-w*.06:.0f} 24h100M{w*.24:.0f} 16h70" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".8"/>')


def gondola(w=260, col=None):
    """long boat with curled tips and an oar"""
    col = col or C["ink"]
    return (f'<path d="M{-w/2:.0f} {-w*.12:.0f}Q{-w*.42:.0f} 0 {-w*.2:.0f} 0H{w*.26:.0f}Q{w*.46:.0f} 0 {w/2:.0f} {-w*.2:.0f}l{-w*.02:.0f} {w*.06:.0f}'
            f'Q{w*.4:.0f} {-w*.02:.0f} {w*.26:.0f} {-w*.04:.0f}H{-w*.2:.0f}Q{-w*.38:.0f} {-w*.04:.0f} {-w/2:.0f} {-w*.12:.0f}z" fill="{col}"/>'
            f'<path d="M{w*.44:.0f} {-w*.2:.0f}h{w*.05:.0f}M{w*.44:.0f} {-w*.16:.0f}h{w*.05:.0f}" stroke="{C["paper"]}" stroke-width="4"/>'
            f'<rect x="{-w*.1:.0f}" y="{-w*.1:.0f}" width="{w*.18:.0f}" height="{w*.07:.0f}" rx="6" fill="{C["coral2"]}"/>'
            f'<path d="M{w*.2:.0f} {-w*.04:.0f}L{w*.34:.0f} {-w*.5:.0f}" stroke="{C["gold2"]}" stroke-width="5" stroke-linecap="round"/>')


def lemon(r=34, rot=0):
    """lemon (yellow) with a lilac leaf — no green"""
    return (f'<g transform="rotate({rot})"><path d="M{r*.2:.0f} {-r*.9:.0f}q{r*.7:.0f} {-r*.5:.0f} {r*1.1:.0f} {-r*.1:.0f}q{-r*.5:.0f} {r*.5:.0f} {-r*1.1:.0f} {r*.1:.0f}z" fill="{C["vio2"]}"/>'
            f'<ellipse rx="{r*1.15:.0f}" ry="{r*.85:.0f}" fill="{C["gold"]}"/><circle cx="{r*1.15:.0f}" r="{r*.14:.0f}" fill="{C["gold2"]}"/><circle cx="{-r*1.15:.0f}" r="{r*.12:.0f}" fill="{C["gold2"]}"/>'
            f'<ellipse cx="{-r*.35:.0f}" cy="{-r*.3:.0f}" rx="{r*.35:.0f}" ry="{r*.16:.0f}" fill="#fff" opacity=".45"/></g>')


def pizza(r=90, cut=True):
    """round pizza: golden crust, coral sauce, white mozzarella, violet olives"""
    out = [f'<circle r="{r}" fill="{C["gold3"]}"/><circle r="{r*.84:.0f}" fill="{C["coral2"]}"/>']
    import random as _r
    rng = _r.Random(int(r))
    for i in range(7):
        a, d = rng.uniform(0, 6.28), rng.uniform(.15, .62) * r
        out.append(f'<ellipse cx="{d*math.cos(a):.0f}" cy="{d*math.sin(a):.0f}" rx="{r*.17:.0f}" ry="{r*.13:.0f}" fill="{C["paper"]}"/>')
    for i in range(6):
        a, d = rng.uniform(0, 6.28), rng.uniform(.2, .7) * r
        out.append(f'<circle cx="{d*math.cos(a):.0f}" cy="{d*math.sin(a):.0f}" r="{r*.05:.0f}" fill="{C["ink2"]}"/>')
    if cut:
        out.append(''.join(f'<path d="M0 0L{r*math.cos(a):.0f} {r*math.sin(a):.0f}" stroke="{C["gold2"]}" stroke-width="3" opacity=".6"/>' for a in (0, 1.05, 2.1, 3.14, 4.19, 5.24)))
    return ''.join(out)


def portici(n=4, w=70, h=150, col=None):
    """arcade (portici): row of round arches on columns"""
    col = col or C["lav2"]
    out = [f'<rect x="{-n*w/2:.0f}" y="{-h-30:.0f}" width="{n*w:.0f}" height="{h+30:.0f}" fill="{col}"/>',
           f'<rect x="{-n*w/2-8:.0f}" y="{-h-44:.0f}" width="{n*w+16:.0f}" height="18" rx="4" fill="{C["ind2"]}"/>']
    for i in range(n):
        x = -n * w / 2 + i * w + 10
        ww = w - 20
        out.append(f'<path d="M{x:.0f} 0V{-h+ww/2:.0f}a{ww/2:.0f} {ww/2:.0f} 0 0 1 {ww:.0f} 0V0z" fill="{C["pale2"]}"/>')
        out.append(f'<rect x="{x+ww*.3:.0f}" y="{-h-22:.0f}" width="{ww*.4:.0f}" height="14" rx="3" fill="{C["paper"]}" opacity=".8"/>')
    return ''.join(out)


def dome(w=220, col=None):
    """cathedral dome with lantern on a drum (silhouette)"""
    col = col or C["coral"]
    return (f'<rect x="{-w*.42:.0f}" y="{-w*.3:.0f}" width="{w*.84:.0f}" height="{w*.3:.0f}" fill="{C["lav2"]}"/>'
            + ''.join(f'<rect x="{-w*.36 + i*w*.15:.0f}" y="{-w*.24:.0f}" width="{w*.07:.0f}" height="{w*.16:.0f}" rx="{w*.035:.0f}" fill="{C["paper"]}"/>' for i in range(5)) +
            f'<path d="M{-w*.4:.0f} {-w*.3:.0f}Q{-w*.38:.0f} {-w*.86:.0f} 0 {-w*.92:.0f}Q{w*.38:.0f} {-w*.86:.0f} {w*.4:.0f} {-w*.3:.0f}z" fill="{col}"/>'
            + ''.join(f'<path d="M{x:.0f} {-w*.3:.0f}Q{x*.6:.0f} {-w*.78:.0f} 0 {-w*.92:.0f}" stroke="{C["paper"]}" stroke-width="4" fill="none" opacity=".8"/>' for x in (-w*.22, w*.22)) +
            f'<rect x="{-w*.06:.0f}" y="{-w*1.06:.0f}" width="{w*.12:.0f}" height="{w*.15:.0f}" rx="4" fill="{C["paper"]}"/>'
            f'<path d="M{-w*.07:.0f} {-w*1.06:.0f}L0 {-w*1.16:.0f}L{w*.07:.0f} {-w*1.06:.0f}z" fill="{C["ind2"]}"/>')


def busta_paga(w=140, h=180):
    return payslip(w, h)


def seismo(w=260):
    """seismograph trace on a paper strip"""
    pts = [0, 4, -6, 10, -30, 46, -60, 38, -18, 12, -6, 4, 0, 2, 0]
    d = 'M%d 0' % (-w // 2) + ''.join(f'L{-w/2 + (i+1)*w/len(pts):.0f} {y}' for i, y in enumerate(pts))
    return (f'<rect x="{-w/2-10:.0f}" y="-80" width="{w+20}" height="160" rx="12" fill="{C["paper"]}"/>'
            + ''.join(f'<path d="M{-w/2:.0f} {y}h{w}" stroke="{C["lav2"]}" stroke-width="2"/>' for y in (-50, -25, 25, 50)) +
            f'<path d="{d}" stroke="{C["coral2"]}" stroke-width="5" fill="none" stroke-linejoin="round"/>')


def baby_bottle(h=150):
    return (f'<rect x="{-h*.18:.0f}" y="{-h*.7:.0f}" width="{h*.36:.0f}" height="{h*.7:.0f}" rx="{h*.1:.0f}" fill="{C["paper"]}"/>'
            f'<rect x="{-h*.18:.0f}" y="{-h*.4:.0f}" width="{h*.36:.0f}" height="{h*.4:.0f}" rx="{h*.1:.0f}" fill="{C["lav2"]}" opacity=".9"/>'
            f'<rect x="{-h*.21:.0f}" y="{-h*.8:.0f}" width="{h*.42:.0f}" height="{h*.12:.0f}" rx="5" fill="{C["ind2"]}"/>'
            f'<path d="M{-h*.08:.0f} {-h*.8:.0f}q{h*.08:.0f} {-h*.22:.0f} {h*.16:.0f} 0z" fill="{C["coral"]}"/>')


def ruler_h(l=220):
    return (f'<rect x="{-l/2:.0f}" y="-16" width="{l}" height="32" rx="6" fill="{C["gold3"]}"/>'
            + ''.join(f'<path d="M{-l/2+10+i*(l-20)/10:.0f} -16v{12 if i % 2 else 20}" stroke="{C["ink2"]}" stroke-width="3"/>' for i in range(11)))


def rain_cloud(w=150):
    return (cloud(w, C["lav2"]) +
            ''.join(f'<path d="M{-w*.25+i*w*.17:.0f} 24l-8 18" stroke="{C["sky2"]}" stroke-width="5" stroke-linecap="round"/>' for i in range(4)))


def tiles(n=4, s=40):
    cols = [C["sky"], C["paper"], C["vio2"], C["paper"]]
    return ''.join(f'<rect x="{-n*s/2 + i*s:.0f}" y="{-n*s + j*s:.0f}" width="{s-4}" height="{s-4}" rx="4" fill="{cols[(i+j) % 4]}"/>' for i in range(n) for j in range(n))


def panettone(h=120):
    """tall domed festive cake (golden yellow, no brown) with paper band"""
    w = h * .8
    return (f'<rect x="{-w/2:.0f}" y="{-h*.6:.0f}" width="{w:.0f}" height="{h*.6:.0f}" rx="6" fill="{C["sky2"]}"/>'
            f'<path d="M{-w/2:.0f} {-h*.3:.0f}h{w:.0f}" stroke="{C["paper"]}" stroke-width="4" opacity=".6"/>'
            f'<path d="M{-w*.55:.0f} {-h*.58:.0f}Q{-w*.5:.0f} {-h*1.1:.0f} 0 {-h*1.1:.0f}Q{w*.5:.0f} {-h*1.1:.0f} {w*.55:.0f} {-h*.58:.0f}z" fill="{C["gold"]}"/>'
            f'<path d="M{-w*.2:.0f} {-h*.95:.0f}l{w*.4:.0f} {h*.2:.0f}M{w*.2:.0f} {-h*.95:.0f}l{-w*.4:.0f} {h*.2:.0f}" stroke="{C["gold3"]}" stroke-width="5"/>'
            + ''.join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="4" fill="{C["vio"]}"/>' for x, y in ((-w*.25, -h*.75), (w*.2, -h*.8), (0, -h*.68), (w*.3, -h*.66))))


# ---------------------------------------------------------------- scenes (one per page, all different)
SCENES = [
    # ---------------------------------------------------------------- Lavoro e stipendio
    ("/it/stipendio/calcolo-stipendio-netto.html", "it-stipendio-netto", u("it-stipendio-netto", [
        shadow(250, G, 110), p(busta_paga(130, 175), 240, 285, 1, -5), p(arrow(100, C["ind2"], 0, 16), 380, 280),
        shadow(540, G, 90), p(wallet(160, 112), 545, 345), p(euro(26), 520, 235), p(euro(20), 600, 215), p(espresso(.7), 680, G)], bg=2)),
    ("/it/stipendio/", "it-ral-netto-guida", u("it-ral-netto-guida", [
        shadow(380, G, 200), p(stairs(5, 220, 150, C["lav"], False), 260, G), p(busta_paga(110, 150), 470, 300, 1, 6),
        p(euro(24), 230, 200), p(euro(18), 300, 170), p(magnifier(44), 620, 250)], bg=5)),
    ("/it/calcolo-ral-da-netto.html", "it-ral-da-netto", u("it-ral-da-netto", [
        shadow(300, G, 130), p(wallet(150, 104), 260, 350), p(arrow(110, C["vio"], 180, 16), 420, 280), p(briefcase(150, 106, C["ind2"]), 560, G - 56),
        p(euro(22), 250, 250), p(euro(18), 300, 230)], bg=7)),
    ("/it/calcolo-tfr.html", "it-tfr", u("it-tfr", [
        shadow(300, G, 140), p(jar(160, C["gold3"], .75), 260, G), shadow(260, G, 60), p(calendar(120, 120, mark=(3, 3), band=C["vio2"]), 450, 300, 1, -5),
        p(briefcase(130, 92, C["ind"]), 620, G - 48), p(euro(20), 260, 200)], bg=1)),
    ("/it/tredicesima-calcolatore.html", "it-tredicesima", u("it-tredicesima", [
        shadow(300, G, 130), p(gift(130, C["vio2"], C["coral"]), 280, G - 10), p(envelope(140, 92, C["lav2"], True), 470, 300, 1, -6),
        p(euro(24), 470, 230), p(panettone(110), 640, G), shadow(640, G, 50)], bg=6)),
    ("/it/calcolo-ore-lavorate.html", "it-ore-lavorate", u("it-ore-lavorate", [
        shadow(280, G, 130), p(clipboard(150, 200), 260, 300, 1, -4), p(clock(58, rim=C["ind2"], hands=(-120, 60)), 450, 230),
        p(moka(120), 600, G), shadow(600, G, 45), p(pencil(130), 460, 340, 1, 70)], bg=3)),
    # ---------------------------------------------------------------- Tasse
    ("/it/calcolo-irpef-2026.html", "it-irpef", u("it-irpef", [
        shadow(320, G, 150), p(stairs(4, 200, 140, C["vio2"], False), 260, G), p(receipt(100, 150), 440, 300, 1, 6), p(calculator(110, 150), 600, 320, 1, -6),
        shadow(600, G, 45), p(euro(20), 220, 190)], bg=0)),
    ("/it/calcolo-imu.html", "it-imu", u("it-imu", [
        shadow(280, G, 130), p(house(170, C["lav2"], C["ind"]), 270, G), p(calendar(120, 120, mark=(2, 3), band=C["coral2"]), 480, 300, 1, 5),
        shadow(480, G, 50), p(euro(26), 620, 260), p(euro(20), 660, 320)], bg=4)),
    ("/it/calcolo-imposta-successione.html", "it-successione", u("it-successione", [
        shadow(320, G, 150), p(doc(130, 170, 4, C["paper2"], C["ind"]), 250, 290, 1, -6), p(seal(28), 290, 335), p(family(), 450, G),
        p(key_icon(), 620, 280, 1, -14)], bg=2)),
    # ---------------------------------------------------------------- Aiuti e NASpI
    ("/it/naspi/", "it-naspi", u("it-naspi", [
        shadow(300, G, 130), p(briefcase(160, 112, C["vio"]), 280, G - 62), p(rain_cloud(150), 290, 150), p(umbrella(90, C["sky2"]), 470, 300),
        p(coin_stack(3), 610, G), p(euro(22), 640, 270)], bg=7)),
    ("/it/naspi/naspi-tassazione-irpef-netto.html", "it-naspi-netta", u("it-naspi-netta", [
        shadow(320, G, 150), p(umbrella(110, C["ind2"]), 260, 330), p(receipt(100, 150), 430, 300, 1, -6), p(scissors(), 560, 240, .9, 20),
        p(euro(22), 620, 340)], bg=1)),
    ("/it/benefits/", "it-bonus", u("it-bonus", [
        shadow(300, G, 150), p(umbrella(125, C["ind2"]), 300, 335), p(family(), 300, G), p(heart(30, C["pink"]), 470, 200),
        p(shield(130, C["vio2"]), 590, 330), shadow(590, G, 50)], bg=5)),
    # ---------------------------------------------------------------- Casa e mutuo
    ("/it/calcolo-rata-mutuo.html", "it-rata-mutuo", u("it-rata-mutuo", [
        shadow(380, G, 200), p(portici(3, 70, 140), 270, G), p(key_icon(), 470, 250, 1, -14), p(calendar(110, 110, mark=(1, 3), band=C["vio"]), 620, 300, 1, 5),
        shadow(620, G, 45)], bg=3)),
    ("/it/mutuo/quanto-guadagnare-per-un-mutuo.html", "it-guadagnare-mutuo", u("it-guadagnare-mutuo", [
        shadow(320, G, 150), p(scales(220, -8, 150), 320, G), p(house(90, C["lav2"], C["ind"]), 250, 262, .8), p(busta_paga(70, 90), 395, 250, .9),
        p(euro(22), 600, 300)], bg=6)),
    ("/it/piano-di-ammortamento.html", "it-ammortamento", u("it-ammortamento", [
        shadow(300, G, 130), p(bank(190), 250, G), p(stairs(5, 170, 120, C["ind2"], True), 470, G), p(chart_card(130, 100, "bars"), 640, 300, 1, 6)], bg=0)),
    ("/it/money/calcolo-anticipo-mutuo.html", "it-anticipo", u("it-anticipo", [
        shadow(270, G, 120), p(house(160, C["lav2"], C["ind"]), 260, G), p(piggy(160, C["vio2"]), 480, 345), shadow(480, G, 75),
        p(euro(22), 470, 225), p(pie(56, (.2, .8), [C["coral2"], C["lav2"]]), 640, 260)], bg=4)),
    ("/it/money/dividere-affitto-coinquilini.html", "it-affitto-coinquilini", u("it-affitto-coinquilini", [
        shadow(320, G, 160), p(apartment(130, 200), 250, G), p(euro(20), 460, 330), p(euro(20), 520, 330), p(euro(20), 580, 330),
        p(pie(60, (.34, .33, .33), [C["vio2"], C["sky"], C["pink"]]), 520, 200)], bg=2)),
    ("/it/home/calcolo-piastrelle.html", "it-piastrelle", u("it-piastrelle", [
        shadow(300, G, 130), p(tiles(4, 42), 270, G - 4), p(ruler_h(), 520, 360, .9, -8), p(triangle_ruler(130), 600, 250, 1, 10)], bg=5)),
    # ---------------------------------------------------------------- Risparmio e pensione
    ("/it/calcolo-interesse-composto.html", "it-interesse-composto", u("it-interesse-composto", [
        shadow(380, G, 200), p(coin_tree(240), 300, G), p(chart_card(180, 130, "line"), 520, 270, 1, 4), p(hourglass(100, C["ind2"]), 660, 340)], bg=6)),
    ("/it/calcolo-inflazione.html", "it-inflazione", u("it-inflazione", [
        shadow(300, G, 140), p(basket(200), 280, G), p(lemon(26, -10), 250, 285), p(lemon(22, 20), 310, 280), p(balloon(46, C["coral"]), 450, 160),
        p(arrow(110, C["vio"], -50, 16), 550, 270), p(tag(84, 54, C["lav"]), 650, 330, 1, -10)], bg=2)),
    ("/it/calcolo-obiettivo-di-risparmio.html", "it-obiettivo-risparmio", u("it-obiettivo-risparmio", [
        shadow(300, G, 120), p(target(80), 280, 280), p(dart(130), 330, 240, 1, -30), p(piggy(150, C["pink"]), 520, 350), shadow(520, G, 70),
        p(euro(22), 630, 230)], bg=7)),
    ("/it/calcolo-fondo-emergenza.html", "it-fondo-emergenza", u("it-fondo-emergenza", [
        p(canal(700), 400, 360), shadow(300, 362, 100), p(lifebuoy(66), 300, 290), p(jar(110, C["gold3"], .5), 160, 362),
        p(rain_cloud(120), 330, 120), p(gondola(240), 560, 362)], bg=1, ground=False)),
    ("/it/calcolo-capitale-pensione.html", "it-capitale-pensione", u("it-capitale-pensione", [
        shadow(300, G, 140), p(beach_chair(), 280, G), p(lemon(30, 15), 460, 330), p(lemon(24, -20), 520, 350), p(hourglass(100, C["vio2"]), 640, 330),
        p(sun(32), 600, 130)], bg=3)),
    # ---------------------------------------------------------------- Prestiti e budget
    ("/it/budget-50-30-20.html", "it-50-30-20", u("it-50-30-20", [
        shadow(380, G, 200), p(envelope(150, 100, C["vio"]), 220, 330, 1, -6), p(envelope(120, 80, C["sky2"]), 390, 340, 1, 4),
        p(envelope(96, 64, C["pink"]), 530, 350, 1, -3), p(pie(66, (.5, .3, .2), [C["vio"], C["sky2"], C["pink"]]), 640, 220)], bg=0)),
    ("/it/money/calcolo-consolidamento-debiti.html", "it-consolidamento", u("it-consolidamento", [
        shadow(320, G, 160), p(credit_card(110, 70, C["sky2"]), 200, 220, 1, -16), p(credit_card(110, 70, C["pink"]), 220, 290, 1, 6),
        p(credit_card(110, 70, C["lav"]), 200, 350, 1, -4), p(arrow(120, C["vio"], 0, 16), 370, 290), p(envelope(130, 88, C["ind2"]), 560, 320, 1, 4)], bg=7)),
    # ---------------------------------------------------------------- Partita IVA
    ("/it/calcolo-regime-forfettario.html", "it-forfettario", u("it-forfettario", [
        shadow(320, G, 160), p(laptop(210), 300, G), p(espresso(.8), 470, G), p(pie(60, (.15, .85), [C["coral2"], C["lav2"]]), 600, 240),
        p(receipt(80, 120), 640, 350, 1, 8)], bg=4)),
    # ---------------------------------------------------------------- Auto
    ("/it/calcolo-costo-carburante.html", "it-carburante", u("it-carburante", [
        p(road(700), 400, 350), shadow(330, 352, 130), p(car(220, C["ind2"]), 330, 334), p(fuel_pump(160), 600, 350),
        p(dome(150, C["lav"]), 150, 300, .8)], bg=3, ground=False)),
    ("/it/home/calcolo-consumo-carburante.html", "it-consumo-carburante", u("it-consumo-carburante", [
        shadow(300, G, 140), p(meter(76), 230, 290), p(droplet(36, C["sky2"]), 370, 220), shadow(530, G, 110), p(scooter(220, C["sky2"]), 530, G)], bg=6)),
    # ---------------------------------------------------------------- Strumenti quotidiani
    ("/it/calcolo-giorni-tra-date.html", "it-giorni-tra-date", u("it-giorni-tra-date", [
        shadow(400, G, 220), p(calendar(140, 140, mark=(0, 1), band=C["sky2"]), 230, 280, 1, -6), p(arrow(110, C["vio"], 0, 16), 400, 280),
        p(calendar(140, 140, mark=(3, 4), band=C["vio2"]), 570, 280, 1, 6)], bg=4)),
    ("/it/calcolo-eta.html", "it-eta", u("it-eta", [
        shadow(300, G, 130), p(gift(130, C["vio2"], C["coral"]), 300, G - 10), p(balloon(42, C["sky2"]), 170, 230), p(balloon(34, C["pink"]), 220, 170),
        p(calendar(130, 130, mark=(2, 1), band=C["coral2"]), 540, 300, 1, 5), shadow(540, G, 55)], bg=1)),
    ("/it/giorni-festivi-2027.html", "it-festivi", u("it-festivi", [
        p(sun(34), 140, 120), shadow(300, G, 140), p(calendar(160, 160, mark=(1, 2), band=C["vio"], marks2=((3, 0), (0, 3))), 290, 300, 1, -4),
        p(parasol(90), 450, G - 90), p(leaning_tower(220), 600, G), shadow(600, G, 50)], bg=5)),
    ("/it/convertitore-valute.html", "it-valute", u("it-valute", [
        shadow(320, G, 160), p(globe(80), 260, 270), p(euro(36), 450, 250), p(banknote(120, 64, C["sky2"]), 560, 330, 1, 8),
        p(arrow(90, C["vio"], 20, 14), 380, 330)], bg=0)),
    ("/it/quanti-giorni-mancano-natale.html", "it-natale", u("it-natale", [
        shadow(290, G, 130), p(xmas_tree(220), 260, G), p(panettone(120), 470, G), shadow(470, G, 50), p(gift(100, C["coral2"], C["paper"]), 620, G - 8),
        p(star(14, C["white"]), 150, 140)], bg=7)),
    ("/it/calcolo-consumo-elettrico.html", "it-consumo-elettrico", u("it-consumo-elettrico", [
        shadow(320, G, 150), p(washing_machine(140), 250, G), p(plug(110), 400, 300, 1, -15), p(meter(62), 540, 280), shadow(540, G, 50),
        p(bolt(70, C["gold"]), 650, 230)], bg=2)),
    ("/it/calcolo-budget-viaggio.html", "it-budget-viaggio", u("it-budget-viaggio", [
        p(canal(700), 400, 360), p(gondola(230), 350, 360), shadow(560, 362, 70), p(suitcase(110, 140, C["vio"]), 560, 362 - 80),
        p(plane(.7, C["ind2"]), 650, 100), p(dome(120, C["lav"]), 140, 362)], bg=5, ground=False)),
    ("/it/mappa-terremoti.html", "it-terremoti", u("it-terremoti", [
        shadow(320, G, 160), p(seismo(240), 290, 270), p(map_card(170, 110), 560, 320, 1, 6), p(pin(80, C["coral2"]), 580, 290)], bg=3)),
    ("/it/conta-parole.html", "it-conta-parole", u("it-conta-parole", [
        shadow(320, G, 150), p(word_blocks(220, 160), 290, 300), p(magnifier(50), 470, 250), p(books(150), 620, G)], bg=6)),
    ("/it/cronometro-online.html", "it-cronometro", u("it-cronometro", [
        shadow(300, G, 140), p(stopwatch(100), 280, 270), p(scooter(200, C["coral2"]), 540, G), shadow(540, G, 100)], bg=1)),
    ("/it/home/calcolo-convenienza-pizza.html", "it-pizza", u("it-pizza", [
        shadow(320, G, 170), p(pizza(100), 300, 290), p(pizza(66, False), 520, 300), p(tag(90, 56, C["vio2"]), 640, 220, 1, 12)], bg=0)),
    ("/it/home/rapporto-caffe-acqua.html", "it-caffe", u("it-caffe", [
        shadow(300, G, 120), p(moka(180), 290, G), p(espresso(1.0), 470, G), shadow(470, G, 60), p(droplet(30, C["sky2"]), 600, 260), p(droplet(22, C["sky"]), 650, 320)], bg=4)),
    # ---------------------------------------------------------------- Scuola ed esami
    ("/it/calcolo-voto-maturita.html", "it-voto-maturita", u("it-voto-maturita", [
        shadow(320, G, 150), p(grad_cap(170), 270, 250, .9, -8), p(scroll_diploma(200), 290, 350), p(chart_card(170, 120, "bars"), 520, 290, 1, -4),
        p(star(20, C["gold3"]), 650, 180)], bg=4)),
    ("/it/calcolo-crediti-scolastici.html", "it-crediti-scolastici", u("it-crediti-scolastici", [
        shadow(320, G, 150), p(books(180), 260, G), p(stairs(3, 150, 100, C["vio2"], False), 470, G), p(star(18, C["gold3"]), 450, 240),
        p(star(14, C["gold"]), 500, 210), p(pencil(140), 620, 300, 1, -40)], bg=3)),
    ("/it/calcolo-punteggio-tolc.html", "it-tolc", u("it-tolc", [
        shadow(320, G, 150), p(laptop(200), 290, G), p(answer_card(120, 150, 4), 490, 300, 1, 6), p(alarm_clock(46), 640, 320)], bg=5)),
    ("/it/calcolo-media-ponderata-laurea.html", "it-media-laurea", u("it-media-laurea", [
        shadow(320, G, 150), p(scales(220, 6, 140), 290, G), p(books(110), 230, 250, .7), p(grad_cap(120), 360, 240, .7, 8),
        p(dome(150, C["lav"]), 590, G), shadow(590, G, 60)], bg=2)),
    ("exam:it/maturita-prima-prova", "it-maturita-prima-prova", u("it-maturita-prima-prova", [
        shadow(320, G, 150), p(lined_paper(200, 230), 270, 300, .95, -5), p(pen(180), 380, 250, 1, 40), p(ink_pot(), 470, G), shadow(470, G, 40),
        p(leaning_tower(200), 620, G), shadow(620, G, 45)], bg=1)),
    # ---------------------------------------------------------------- Salute, gravidanza, matematica, investimenti
    ("/it/calcolo-bmi.html", "it-bmi", u("it-bmi", [
        shadow(320, G, 150), p(scales(200, 6, 120), 260, G), p(person(150, C["ind2"]), 450, G), shadow(450, G, 40),
        p(lemon(30, 10), 620, 340), p(droplet(26, C["sky2"]), 640, 250)], bg=0)),
    ("/it/calcolo-ovulazione.html", "it-ovulazione", u("it-ovulazione", [
        shadow(340, G, 160), p(calendar(150, 150, mark=(2, 2), band=C["pink"]), 270, 290, 1, -4), p(flower(40, C["lilac"], C["gold3"]), 470, 240),
        p(heart(26, C["coral"]), 560, 180), p(flower(30, C["pink"], C["vio2"]), 620, 320)], bg=5)),
    ("/it/pregnancy-due-date-calculator.html", "it-data-parto", u("it-data-parto", [
        shadow(300, G, 140), p(stroller(190), 280, G), p(calendar(140, 140, mark=(3, 2), band=C["sky2"]), 490, 290, 1, 4), shadow(490, G, 55),
        p(star(22, C["gold3"]), 640, 170), p(moon(30, C["lav"]), 650, 280)], bg=6)),
    ("/it/health/calcolo-percentili-neonato.html", "it-percentili-neonato", u("it-percentili-neonato", [
        shadow(320, G, 150), p(chart_card(190, 140, "line"), 270, 280, 1, 4), p(baby_bottle(130), 440, G), shadow(440, G, 36),
        p(ladder(180), 600, G)], bg=1)),
    ("/it/percentage-calculator.html", "it-percentuale", u("it-percentuale", [
        shadow(300, G, 130), p(calculator(130, 180), 250, 290), shadow(250, G, 55), p(pie(78, (.4, .6), [C["vio2"], C["lav2"]]), 440, 250),
        p(tag(96, 60, C["coral"]), 610, 320, 1, 10)], bg=7)),
    ("/it/fraction-calculator.html", "it-frazioni", u("it-frazioni", [
        shadow(320, G, 170), p(pizza(86), 270, 290), p(pie(64, (.25, .75), [C["ind2"], C["lav2"]]), 470, 250), p(pencil(140), 620, 320, 1, -35)], bg=3)),
    ("/it/money/se-avessi-investito.html", "it-se-avessi-investito", u("it-se-avessi-investito", [
        shadow(330, G, 170), p(chart_card(200, 140, "line"), 280, 280, 1, -3), p(hourglass(110, C["vio2"]), 470, 330), p(euro(26), 600, 260), p(euro(20), 650, 330),
        p(sparkle(560, 160, 14, C["gold3"]), 0, 0)], bg=0)),
]
