"""Türkiye (/tr/) card scenes — 2026-12-23. Same rules as scenes_intl.py: no text, no numbers, no faces,
blue-violet palette, no brown/green, a different scene for every card. Turkish touches: tea glass, nazar bead,
tulip, ferry, OMR sheet for ÖSYM/MEB exams.
render: python3 /tmp/tr_work/render_tr.py  (re-reads card_images.json right before writing; other agents write it too)"""
from lib import *
from scenes_intl import laptop, seal, cup, basket, apartment, rocket, stroller, cash_register, pill

SHEET = "/home/claude/redesign_shots/cards_sheet_tr.png"
COLS = 6
p = place
G = 392


def u(key, parts, **kw):
    return lambda: scene(key, parts, **kw)


# ---------------------------------------------------------------- Turkish objects (no text)
def tea_glass(h=120, liquid=None):
    """ince belli çay bardağı on a saucer — liquid in coral (no brown)"""
    liquid = liquid or C["coral2"]
    w = h * .5
    return (f'<ellipse cy="4" rx="{w*.95:.0f}" ry="{h*.08:.0f}" fill="{C["ind2"]}"/><ellipse cy="0" rx="{w*.8:.0f}" ry="{h*.06:.0f}" fill="{C["lav"]}"/>'
            f'<path d="M{-w*.5:.0f} {-h:.0f}h{w:.0f}q{-w*.32:.0f} {h*.45:.0f} 0 {h*.97:.0f}h{-w:.0f}q{w*.32:.0f} {-h*.52:.0f} 0 {-h*.97:.0f}z" fill="{C["paper"]}" opacity=".9"/>'
            f'<path d="M{-w*.44:.0f} {-h*.78:.0f}h{w*.88:.0f}q{-w*.3:.0f} {h*.3:.0f} {-w*.02:.0f} {h*.75:.0f}h{-w*.84:.0f}q{w*.28:.0f} {-h*.45:.0f} {-w*.02:.0f} {-h*.75:.0f}z" fill="{liquid}"/>'
            f'<path d="M{-w*.3:.0f} {-h*.7:.0f}q{-w*.12:.0f} {h*.2:.0f} 0 {h*.5:.0f}" stroke="{C["white"]}" stroke-width="5" fill="none" opacity=".7" stroke-linecap="round"/>')


def nazar(r=46):
    """evil-eye bead: concentric blue rings, no face"""
    return (f'<circle r="{r}" fill="{C["ind"]}"/><circle r="{r*.72:.0f}" fill="{C["white"]}"/>'
            f'<circle r="{r*.5:.0f}" fill="{C["sky2"]}"/><circle r="{r*.26:.0f}" fill="{C["ink"]}"/>'
            f'<circle cx="{-r*.42:.0f}" cy="{-r*.5:.0f}" r="{r*.1:.0f}" fill="{C["white"]}" opacity=".7"/>')


def tulip(h=170, col=None):
    """tulip with lavender stem (no green)"""
    col = col or C["coral"]
    return (f'<path d="M0 0v{-h*.62:.0f}" stroke="{C["lav"]}" stroke-width="8" stroke-linecap="round"/>'
            f'<path d="M0 {-h*.28:.0f}q{-h*.24:.0f} {-h*.08:.0f} {-h*.26:.0f} {-h*.3:.0f}q{h*.18:.0f} {h*.02:.0f} {h*.26:.0f} {h*.24:.0f}z" fill="{C["lav2"]}"/>'
            f'<path d="M{-h*.18:.0f} {-h*.62:.0f}q{-h*.04:.0f} {-h*.3:.0f} {h*.04:.0f} {-h*.38:.0f}l{h*.06:.0f} {h*.12:.0f}l{h*.08:.0f} {-h*.14:.0f}l{h*.08:.0f} {h*.14:.0f}'
            f'l{h*.06:.0f} {-h*.12:.0f}q{h*.08:.0f} {h*.08:.0f} {h*.04:.0f} {h*.38:.0f}q{-h*.18:.0f} {h*.1:.0f} {-h*.36:.0f} 0z" fill="{col}"/>')


def ferry(w=260):
    """city ferry (vapur) side view"""
    return (f'<path d="M{-w/2} -40h{w}l-{w*.08:.0f} 40h-{w*.84:.0f}z" fill="{C["ind"]}"/>'
            f'<rect x="{-w*.36:.0f}" y="-86" width="{w*.66:.0f}" height="46" rx="8" fill="{C["paper"]}"/>'
            + ''.join(f'<rect x="{-w*.32+i*w*.11:.0f}" y="-76" width="{w*.07:.0f}" height="22" rx="4" fill="{C["sky"]}"/>' for i in range(6)) +
            f'<rect x="{-w*.06:.0f}" y="-130" width="{w*.1:.0f}" height="44" rx="5" fill="{C["coral2"]}"/><rect x="{-w*.06:.0f}" y="-130" width="{w*.1:.0f}" height="10" fill="{C["ink"]}"/>'
            f'<path d="M{-w*.6:.0f} 14q{w*.15:.0f} -14 {w*.3:.0f} 0t{w*.3:.0f} 0t{w*.3:.0f} 0t{w*.3:.0f} 0" stroke="{C["sky2"]}" stroke-width="7" fill="none" stroke-linecap="round"/>')


def omr_strip(w=200, h=240, seed=5):
    """tall optical answer form with four test blocks"""
    rng = random.Random(seed)
    s = [f'<rect x="{-w/2}" y="{-h}" width="{w}" height="{h}" rx="12" fill="{C["paper"]}"/>',
         f'<rect x="{-w/2}" y="{-h}" width="{w}" height="22" rx="10" fill="{C["ind"]}"/>']
    for b in range(4):
        x0 = -w / 2 + 14 + b * (w - 28) / 4
        for r in range(8):
            y = -h + 40 + r * 24
            pick = rng.randrange(5)
            for c in range(5):
                cx = x0 + 6 + c * 8.5
                s.append(f'<circle cx="{cx:.1f}" cy="{y}" r="3.4" fill="{C["ind"] if c == pick else C["lav2"]}"/>')
    return ''.join(s)


def net_meter(r=70):
    """half gauge with needle (net score)"""
    return (f'<path d="M{-r} 0a{r} {r} 0 0 1 {2*r} 0z" fill="{C["paper"]}"/>'
            f'<path d="M{-r} 0a{r} {r} 0 0 1 {r*.3:.0f} {-r*.95:.0f}l{r*.7:.0f} {r*.95:.0f}z" fill="{C["lav2"]}"/>'
            f'<path d="M{-r*.7:.0f} {-r*.95:.0f}a{r} {r} 0 0 1 {r*1.4:.0f} 0l{-r*.7:.0f} {r*.95:.0f}z" fill="{C["lav"]}"/>'
            f'<path d="M0 0L{r*.55:.0f} {-r*.6:.0f}" stroke="{C["coral2"]}" stroke-width="8" stroke-linecap="round"/><circle r="12" fill="{C["ink"]}"/>')


def bridge(w=520):
    """suspension bridge silhouette"""
    return (f'<rect x="{-w/2}" y="-60" width="{w}" height="14" rx="5" fill="{C["ind2"]}"/>'
            f'<rect x="{-w*.3:.0f}" y="-170" width="18" height="170" rx="4" fill="{C["ind"]}"/><rect x="{w*.27:.0f}" y="-170" width="18" height="170" rx="4" fill="{C["ind"]}"/>'
            f'<path d="M{-w/2} -60Q{-w*.3+9:.0f} -175 0 -70T{w/2} -60" fill="none" stroke="{C["vio2"]}" stroke-width="6"/>'
            + ''.join(f'<path d="M{x:.0f} -62v{-abs(x)*.12-14:.0f}" stroke="{C["lav"]}" stroke-width="3"/>' for x in [i * w / 14 - w / 2 for i in range(1, 14)]))


def kettle_pair(h=150):
    """çaydanlık: two stacked kettles"""
    return (f'<ellipse cy="-{h*.28:.0f}" rx="{h*.4:.0f}" ry="{h*.28:.0f}" fill="{C["ind2"]}"/>'
            f'<path d="M{h*.36:.0f} -{h*.34:.0f}q{h*.22:.0f} -{h*.04:.0f} {h*.3:.0f} -{h*.2:.0f}" stroke="{C["ind2"]}" stroke-width="10" fill="none" stroke-linecap="round"/>'
            f'<ellipse cy="-{h*.66:.0f}" rx="{h*.24:.0f}" ry="{h*.17:.0f}" fill="{C["vio2"]}"/>'
            f'<rect x="-{h*.06:.0f}" y="-{h*.9:.0f}" width="{h*.12:.0f}" height="{h*.1:.0f}" rx="4" fill="{C["ink"]}"/>'
            f'<path d="M-{h*.3:.0f} -{h*.5:.0f}q0 -{h*.2:.0f} {h*.3:.0f} -{h*.2:.0f}" stroke="{C["ink"]}" stroke-width="7" fill="none"/>')


def key_icon_tr():
    return (f'<circle r="30" fill="{C["gold"]}"/><circle r="12" fill="{C["paper"]}"/>'
            f'<rect x="24" y="-8" width="90" height="16" rx="6" fill="{C["gold"]}"/><rect x="88" y="6" width="12" height="22" rx="3" fill="{C["gold"]}"/><rect x="68" y="6" width="12" height="16" rx="3" fill="{C["gold"]}"/>')


SCENES = [
    # ---------------------------------------------------------------- İş ve maaş
    ("/tr/brutten-nete-maas-hesaplama.html", "tr-brutten-nete", u("tr-brutten-nete", [
        shadow(280, G, 120), p(receipt(120, 180), 260, 270, 1, -6), p(arrow(110, C["vio"], 0, 16), 390, 250),
        p(wallet(170, 118), 540, 330), shadow(540, G, 80), p(banknote(110, 56, C["ind2"]), 560, 230, 1, -10), p(coin(20), 660, 300)], bg=0)),
    ("/tr/asgari-ucret-hesaplama.html", "tr-asgari-ucret", u("tr-asgari-ucret", [
        shadow(300, G, 130), p(coin_stack(5, 44, 13, 15), 250, G), p(coin_stack(3, 44, 13, 15), 350, G),
        p(arrow(130, C["coral2"], -55, 18), 450, 230), p(calendar(140, 140, mark=(0, 0), band=C["ind"]), 600, 280, 1, 6), shadow(600, G, 60)], bg=3)),
    ("/tr/kidem-tazminati-hesaplama.html", "tr-kidem", u("tr-kidem", [
        shadow(280, G, 130), p(box(190, C["ind2"]), 280, G), p(hourglass(150, C["vio2"]), 460, 320), shadow(460, G, 50),
        p(envelope(130, 88, C["paper"]), 610, 300, 1, 8), p(coin(22), 640, 230)], bg=6)),
    ("/tr/ihbar-tazminati-hesaplama.html", "tr-ihbar", u("tr-ihbar", [
        shadow(300, G, 120), p(calendar(170, 170, mark=(1, 2), marks2=((1, 3), (1, 4), (2, 0)), band=C["vio"]), 290, 290), shadow(500, G, 70),
        p(envelope(140, 96, C["lav2"], open_=True), 500, 330), p(doc(90, 120, 4, accent=C["coral"]), 510, 250, .8, -10), p(alarm_clock(46), 660, 300)], bg=2)),
    ("/tr/fazla-mesai-hesaplama.html", "tr-fazla-mesai", u("tr-fazla-mesai", [
        shadow(260, G, 110), p(building(110, 220, C["ind"], seed=4), 250, G), p(moon(46, C["gold3"]), 400, 140),
        p(alarm_clock(62), 460, 320), shadow(460, G, 60), p(coin_stack(3), 610, G), p(coin(20), 640, 250)], bg=7)),
    ("/tr/calisma-saati-hesaplama.html", "tr-calisma-saati", u("tr-calisma-saati", [
        shadow(300, G, 110), p(time_clock(170), 300, G), p(punch_card(110, 150), 480, 290, 1, 10), p(tea_glass(100), 630, G - 6)], bg=5)),
    ("/tr/money/yillik-gelir-hesaplama.html", "tr-yillik-gelir", u("tr-yillik-gelir", [
        shadow(300, G, 150), p(calendar(130, 130, mark=(3, 3), band=C["ind2"]), 230, 280, 1, -6), shadow(230, G, 50),
        p(chart_card(200, 140, "bars"), 430, 280, 1, 3), p(coin_stack(4), 620, G)], bg=1)),
    # ---------------------------------------------------------------- Vergi ve harçlar
    ("/tr/kdv-hesaplama.html", "tr-kdv", u("tr-kdv", [
        shadow(320, G, 140), p(cash_register(220), 300, G), p(receipt(90, 140), 470, 270, 1, 8),
        p(tag(110, 70, C["coral"]), 600, 220, 1, -16), p(tag(80, 52, C["sky2"]), 640, 320, 1, 10)], bg=4)),
    ("/tr/tapu-harci-hesaplama.html", "tr-tapu-harci", u("tr-tapu-harci", [
        shadow(260, G, 110), p(house(170, roof=C["vio"]), 260, G), p(scroll_diploma(170), 450, 270, 1, -8), p(seal(26), 480, 320),
        p(key_icon_tr(), 600, 300, 1, 20)], bg=2)),
    # ---------------------------------------------------------------- Destekler ve emeklilik
    ("/tr/destekler/", "tr-destekler", u("tr-destekler", [
        shadow(300, G, 150), p(umbrella(120, C["ind2"]), 300, 330), p(family(), 300, G), p(heart(34, C["coral"]), 480, 200),
        p(envelope(120, 80, C["lav2"]), 560, 330, 1, -6), p(nazar(30), 660, 170)], bg=3)),
    ("/tr/emeklilik-birikimi-hesaplama.html", "tr-emeklilik", u("tr-emeklilik", [
        shadow(300, G, 140), p(beach_chair(), 290, G), p(sun(50), 200, 130), p(jar(140, C["gold3"], .6), 480, G), shadow(480, G, 50),
        p(hourglass(120), 620, 335)], bg=5)),
    # ---------------------------------------------------------------- Konut ve kira
    ("/tr/kira-mi-satin-alma-mi-hesaplama.html", "tr-kira-mi", u("tr-kira-mi", [
        shadow(400, G, 200), p(scales(260, -8, 170), 400, G), p(house(110, roof=C["vio"]), 300, 250, .8), p(apartment(80, 130), 500, 255, .8),
        p(key_icon_tr(), 640, 170, .7, -20)], bg=0)),
    ("/tr/money/pesinat-hesaplama.html", "tr-pesinat", u("tr-pesinat", [
        shadow(300, G, 130), p(house(170, roof=C["ind"]), 280, G), p(piggy(170, C["pink"]), 500, 345), shadow(500, G, 80),
        p(coin(20), 500, 230), p(coin(18), 620, 200)], bg=6)),
    ("/tr/money/metrekare-fiyati-hesaplama.html", "tr-metrekare-fiyati", u("tr-metrekare-fiyati", [
        shadow(320, G, 150), p(map_card(240, 160), 300, 280, 1, -4), p(pin(100, C["coral2"]), 330, 250), p(triangle_ruler(150), 530, 330, 1, 0),
        p(tag(90, 58, C["sky2"]), 640, 230, 1, 14)], bg=1)),
    ("/tr/money/kira-paylasimi-hesaplama.html", "tr-kira-paylasimi", u("tr-kira-paylasimi", [
        shadow(380, G, 170), p(apartment(150, 240), 300, G), p(pie(70, (.34, .33, .33), [C["ind2"], C["lav"], C["coral"]]), 500, 230),
        p(coin(20), 470, 340), p(coin(20), 530, 340), p(coin(20), 590, 340)], bg=4)),
    # ---------------------------------------------------------------- Birikim ve faiz
    ("/tr/bilesik-faiz-hesaplama.html", "tr-bilesik-faiz", u("tr-bilesik-faiz", [
        shadow(380, G, 200), p(snowball_curve(300, 180), 360, 360), p(coin(28), 250, 330), p(coin(34), 400, 290), p(coin(42), 560, 210),
        p(hourglass(110), 660, 340)], bg=0)),
    ("/tr/bilesik-faiz-hesaplama-2.html", "tr-bilesik-faiz-aylik", u("tr-bilesik-faiz-aylik", [
        shadow(320, G, 160), p(coin_tree(230), 300, G), p(calendar(120, 120, mark=(2, 1), band=C["vio"]), 500, 280, 1, 6), shadow(500, G, 50),
        p(coin(20), 620, 200), p(coin(16), 640, 260)], bg=7)),
    ("/tr/birikim-hedefi-hesaplama.html", "tr-birikim-hedefi", u("tr-birikim-hedefi", [
        shadow(300, G, 120), p(target(90), 280, 290), p(dart(130), 330, 250, 1, -30), p(piggy(150, C["lav"]), 520, 350), shadow(520, G, 70)], bg=2)),
    ("/tr/acil-durum-fonu-hesaplama.html", "tr-acil-durum-fonu", u("tr-acil-durum-fonu", [
        shadow(300, G, 120), p(lifebuoy(80), 280, 280), p(jar(150, C["gold3"], .55), 470, G), shadow(470, G, 50), p(umbrella(70, C["vio2"]), 620, 300)], bg=3)),
    ("/tr/enflasyon-hesaplama.html", "tr-enflasyon", u("tr-enflasyon", [
        shadow(300, G, 140), p(basket(200), 290, G), p(balloon(52, C["coral"]), 470, 170), p(arrow(120, C["vio"], -50, 16), 560, 250),
        p(tag(90, 58, C["sky2"]), 620, 340, 1, 12)], bg=6)),
    # ---------------------------------------------------------------- Kredi ve bütçe
    ("/tr/kredi-hesaplama.html", "tr-kredi-plani", u("tr-kredi-plani", [
        shadow(300, G, 130), p(clipboard(170, 220), 270, 290, 1, -4), p(stairs(5, 220, 140, C["ind2"], True), 520, G), p(coin(22), 430, 200)], bg=5)),
    ("/tr/kredi-hesaplama-2.html", "tr-kredi-taksit", u("tr-kredi-taksit", [
        shadow(300, G, 130), p(bank(200), 280, G), p(credit_card(150, 96, C["vio2"]), 480, 300, 1, -12), p(calculator(100, 140), 630, 320, 1, 8), shadow(630, G, 50)], bg=1)),
    ("/tr/borc-kapatma-hesaplama.html", "tr-borc-kapatma", u("tr-borc-kapatma", [
        shadow(300, G, 120), p(credit_card(170, 108, C["ind2"]), 280, 280, 1, -10), p(scissors(), 300, 220, .9, 30), p(chain(4, C["ink2"]), 500, 300, 1, 20),
        p(mountain_flag(200), 640, G, .7)], bg=4)),
    ("/tr/50-30-20-butce-hesaplama.html", "tr-50-30-20", u("tr-50-30-20", [
        shadow(300, G, 140), p(pie(100, (.5, .3, .2), [C["ind2"], C["lav"], C["coral"]]), 290, 270), p(jar(110, C["ind2"], .7), 470, G), p(jar(110, C["lav"], .45), 560, G),
        p(jar(110, C["coral"], .3), 650, G)], bg=7)),
    # ---------------------------------------------------------------- Araç ve yakıt
    ("/tr/yakit-masrafi-hesaplama.html", "tr-yakit-masrafi", u("tr-yakit-masrafi", [
        p(road(700), 400, G), shadow(300, G - 6, 130), p(car(230, C["ind2"]), 300, G - 10), p(fuel_pump(180), 560, G), shadow(560, G, 50), p(coin(20), 650, 220)], bg=0)),
    ("/tr/home/yakit-tuketimi-hesaplama.html", "tr-yakit-tuketimi", u("tr-yakit-tuketimi", [
        shadow(320, G, 150), p(meter(80), 300, 280), p(droplet(36, C["sky2"]), 470, 220), p(droplet(26, C["sky"]), 520, 290), p(car(200, C["vio2"]), 580, G - 6), shadow(580, G, 90)], bg=3)),
    # ---------------------------------------------------------------- Günlük araçlar
    ("/tr/seyahat-butcesi-hesaplama.html", "tr-seyahat", u("tr-seyahat", [
        shadow(400, G, 220), p(ferry(260), 330, 340), p(plane(1, C["ind2"]), 560, 150), p(suitcase(100, 130, C["coral2"]), 610, 330)], bg=5)),
    ("/tr/elektrik-tuketimi-hesaplama.html", "tr-elektrik", u("tr-elektrik", [
        shadow(300, G, 130), p(bulb(170), 260, 320), p(plug(120), 400, 300, 1, 20), p(meter(70), 560, 290), shadow(560, G, 50), p(bolt(80, C["gold"]), 660, 220)], bg=6)),
    ("/tr/yas-hesaplama.html", "tr-yas", u("tr-yas", [
        shadow(320, G, 140), p(gift(130, C["vio2"], C["gold"]), 280, G - 10), p(balloon(46, C["coral"]), 200, 170), p(balloon(40, C["sky2"]), 380, 150),
        p(calendar(140, 140, mark=(2, 4), band=C["ind"]), 560, 280, 1, 6), shadow(560, G, 60)], bg=2)),
    ("/tr/iki-tarih-arasi-gun-hesaplama.html", "tr-iki-tarih", u("tr-iki-tarih", [
        shadow(400, G, 220), p(calendar(150, 150, mark=(0, 1), band=C["ind2"]), 250, 280, 1, -6), p(arrow(140, C["vio"], 0, 16), 400, 270),
        p(calendar(150, 150, mark=(3, 4), band=C["vio"]), 560, 280, 1, 6)], bg=4)),
    ("/tr/kelime-sayaci.html", "tr-kelime-sayaci", u("tr-kelime-sayaci", [
        shadow(320, G, 150), p(word_blocks(240, 170), 300, 300), p(magnifier(55), 500, 250), p(tally(4), 620, 330)], bg=1)),
    ("/tr/online-kronometre.html", "tr-kronometre", u("tr-kronometre", [
        shadow(320, G, 130), p(stopwatch(110), 320, 270), p(tea_glass(110), 530, G - 6), p(sparkle(620, 160, 16, C["gold3"]), 0, 0)], bg=7)),
    ("/tr/noele-kac-gun-kaldi.html", "tr-yilbasi", u("tr-yilbasi", [
        shadow(300, G, 130), p(xmas_tree(220), 280, G), p(gift(100, C["coral"], C["paper"]), 440, G - 10), p(calendar(120, 120, mark=(4, 3), band=C["coral2"]), 600, 290, 1, 6),
        sparkle(160, 120, 14, C["gold3"]), sparkle(660, 150, 12, C["white"])], bg=0)),
    # ---------------------------------------------------------------- Sağlık / gebelik
    ("/tr/vucut-kitle-indeksi-hesaplama.html", "tr-vki", u("tr-vki", [
        shadow(300, G, 120), p(scales(200, 0, 120), 290, G), p(person(150, C["ind2"]), 470, G), shadow(470, G, 40),
        p(pulse_line(200, C["coral2"]), 600, 200, .8)], bg=3)),
    ("/tr/yumurtlama-donemi-hesaplama.html", "tr-yumurtlama", u("tr-yumurtlama", [
        shadow(340, G, 160), p(cycle_ring(110), 320, 260), p(tulip(170, C["pink"]), 540, G), p(tulip(130, C["coral"]), 600, G)], bg=6)),
    ("/tr/dogum-tarihi-hesaplama.html", "tr-dogum-tarihi", u("tr-dogum-tarihi", [
        shadow(300, G, 140), p(stroller(200), 290, G), p(calendar(140, 140, mark=(2, 2), band=C["pink"]), 500, 280, 1, 6), shadow(500, G, 60),
        p(heart(30, C["coral"]), 640, 200)], bg=5)),
    ("/tr/iq-testi.html", "tr-iq", u("tr-iq", [
        shadow(320, G, 150), p(books(200), 290, G), p(bulb(140), 470, 330), p(atom(54), 620, 230)], bg=2)),
    # ---------------------------------------------------------------- Matematik / okul
    ("/tr/yuzde-hesaplama.html", "tr-yuzde", u("tr-yuzde", [
        shadow(300, G, 130), p(calculator(140, 190), 270, 290), shadow(270, G, 60), p(pie(80, (.25, .75), [C["coral"], C["lav2"]]), 470, 260),
        p(tag(100, 64, C["vio2"]), 620, 320, 1, 12)], bg=0)),
    ("/tr/home/not-ortalamasi-hesaplama.html", "tr-not-ortalamasi", u("tr-not-ortalamasi", [
        shadow(320, G, 150), p(books(200), 270, G), p(chart_card(180, 130, "bars"), 470, 270, 1, 4), p(grad_cap(150), 620, 200, .8, 10)], bg=4)),
    ("/tr/home/final-notu-hesaplama.html", "tr-final-notu", u("tr-final-notu", [
        shadow(320, G, 150), p(mountain_flag(240), 300, G), p(exam_sheet(130, 170), 520, 290, 1, 8), shadow(520, G, 60), p(pencil(150), 640, 240, 1, -50)], bg=6)),
    # ---------------------------------------------------------------- Sınavlar (ÖSYM / MEB)
    ("exam:tr/yks-tyt", "tr-exam-tyt", u("tr-exam-tyt", [
        shadow(300, G, 140), p(omr_strip(200, 240, 3), 290, G), p(net_meter(70), 500, 300), p(pencil(170), 600, 220, 1, -40), p(tea_glass(90), 660, G - 6)], bg=0)),
    ("exam:tr/yks-ayt", "tr-exam-ayt", u("tr-exam-ayt", [
        shadow(320, G, 160), p(exam_sheet(150, 200, figure="graph"), 260, 290, 1, -6), p(atom(50), 420, 200), p(flask(140), 450, G), p(compass_tool(), 600, 300),
        p(books(150), 620, G, .8)], bg=7)),
    ("exam:tr/lgs", "tr-exam-lgs", u("tr-exam-lgs", [
        shadow(320, G, 160), p(answer_card(160, 200, 9), 270, 290, 1, -4), p(grad_cap(180), 470, 230, .9, -6), p(tulip(140, C["coral"]), 600, G), p(nazar(26), 660, 180)], bg=3)),
]
