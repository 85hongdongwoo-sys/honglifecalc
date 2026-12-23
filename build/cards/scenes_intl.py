from lib import *
from scenes_br import key_icon

SHEET = "/home/claude/redesign_shots/cards_sheet_intl.png"
p = place
G = 392


# ---------- extra objects
def laptop(w=230):
    h = w * .62
    return (f'<rect x="{-w/2}" y="{-h}" width="{w}" height="{h}" rx="12" fill="{C["ink"]}"/>'
            f'<rect x="{-w/2+12}" y="{-h+12}" width="{w-24}" height="{h-28}" rx="5" fill="{C["pale"]}"/>'
            f'<rect x="{-w/2+28}" y="{-h+30}" width="{w*.4:.0f}" height="12" rx="6" fill="{C["ind2"]}"/><rect x="{-w/2+28}" y="{-h+52}" width="{w*.55:.0f}" height="9" rx="4.5" fill="{C["lav"]}"/>'
            f'<rect x="{-w/2+28}" y="{-h+70}" width="{w*.3:.0f}" height="30" rx="6" fill="{C["coral"]}"/>'
            f'<path d="M{-w/2-24} 0h{w+48}l-14 16h{-w-20}z" fill="{C["ind2"]}"/>')


def pill(l=120, a=None, b=None):
    a = a or C["coral"]; b = b or C["paper"]
    r = l * .22
    return (f'<path d="M0 {-r:.0f}h{l/2-r:.0f}a{r:.0f} {r:.0f} 0 0 1 0 {2*r:.0f}H0z" fill="{b}"/>'
            f'<path d="M0 {-r:.0f}h{-l/2+r:.0f}a{r:.0f} {r:.0f} 0 0 0 0 {2*r:.0f}H0z" fill="{a}"/>')


def stroller(w=200):
    return (f'<path d="M{-w*.4:.0f} {-w*.35:.0f}a{w*.4:.0f} {w*.4:.0f} 0 0 1 {w*.4:.0f} -{w*.4:.0f}v{w*.4:.0f}z" fill="{C["vio2"]}"/>'
            f'<path d="M{-w*.42:.0f} {-w*.35:.0f}h{w*.72:.0f}a{w*.36:.0f} {w*.25:.0f} 0 0 1 -{w*.36:.0f} {w*.25:.0f}h-{w*.1:.0f}a{w*.26:.0f} {w*.25:.0f} 0 0 1 -{w*.26:.0f} -{w*.25:.0f}z" fill="{C["ind2"]}"/>'
            f'<path d="M{w*.3:.0f} {-w*.35:.0f}l{w*.12:.0f} -{w*.22:.0f}h{w*.1:.0f}" stroke="{C["ink"]}" stroke-width="9" fill="none" stroke-linecap="round"/>'
            f'<circle cx="{-w*.25:.0f}" cy="-22" r="22" fill="{C["ink"]}"/><circle cx="{w*.18:.0f}" cy="-22" r="22" fill="{C["ink"]}"/>'
            f'<circle cx="{-w*.25:.0f}" cy="-22" r="8" fill="{C["lav2"]}"/><circle cx="{w*.18:.0f}" cy="-22" r="8" fill="{C["lav2"]}"/>')


def seal(r=34):
    return f'<circle r="{r}" fill="{C["coral2"]}"/><circle r="{r*.65:.0f}" fill="none" stroke="{C["coral"]}" stroke-width="5"/><path d="M-14 {r*.8:.0f}l-6 {r:.0f}l20 -12l20 12l-6 -{r:.0f}z" fill="{C["coral2"]}"/>' + star(r * .3, C["coral"])


def cash_register(w=220):
    return (f'<rect x="{-w/2}" y="-60" width="{w}" height="60" rx="10" fill="{C["ind"]}"/>'
            f'<rect x="{-w/2+20}" y="-140" width="{w*.62:.0f}" height="86" rx="10" fill="{C["ind2"]}"/>'
            + "".join(f'<rect x="{-w/2+34+c*30}" y="{-120+r*24}" width="22" height="16" rx="4" fill="{C["lav2"] if (r+c)%3 else C["coral"]}"/>' for r in range(3) for c in range(4)) +
            f'<rect x="{w*.18:.0f}" y="-190" width="{w*.3:.0f}" height="60" rx="8" fill="{C["ink"]}"/><rect x="{w*.18+10:.0f}" y="-180" width="{w*.3-20:.0f}" height="28" rx="4" fill="{C["sky"]}"/>'
            f'<rect x="{-w/2+30}" y="-40" width="{w-60}" height="12" rx="6" fill="{C["lav"]}"/>')


def truck(w=260):
    return (f'<rect x="{-w/2}" y="-120" width="{w*.62:.0f}" height="100" rx="8" fill="{C["lav"]}"/>'
            f'<path d="M{-w/2+w*.64:.0f} -90h{w*.2:.0f}l{w*.16:.0f} 34v36h{-w*.36:.0f}z" fill="{C["ind2"]}"/>'
            f'<path d="M{-w/2+w*.7:.0f} -82h{w*.12:.0f}l{w*.1:.0f} 24h{-w*.22:.0f}z" fill="{C["sky"]}"/>'
            f'<rect x="{-w/2+20}" y="-104" width="{w*.24:.0f}" height="34" rx="4" fill="{C["paper"]}"/>'
            f'<circle cx="{-w*.3:.0f}" cy="-16" r="24" fill="{C["ink"]}"/><circle cx="{w*.3:.0f}" cy="-16" r="24" fill="{C["ink"]}"/>'
            f'<circle cx="{-w*.3:.0f}" cy="-16" r="9" fill="{C["lav2"]}"/><circle cx="{w*.3:.0f}" cy="-16" r="9" fill="{C["lav2"]}"/>')


def cup(h=110):
    return (f'<path d="M{h*.35:.0f} -{h*.7:.0f}a{h*.22:.0f} {h*.2:.0f} 0 0 1 0 {h*.4:.0f}" fill="none" stroke="{C["ind"]}" stroke-width="12"/>'
            f'<path d="M-{h*.45:.0f} -{h*.85:.0f}h{h*.9:.0f}l-8 {h*.78:.0f}a12 12 0 0 1 -12 {h*.07:.0f}h-{h*.9-40:.0f}a12 12 0 0 1 -12 -{h*.07:.0f}z" fill="{C["ind2"]}"/>'
            f'<path d="M-12 -{h:.0f}q-12 -20 0 -40M14 -{h:.0f}q-12 -20 0 -40" stroke="{C["lav"]}" stroke-width="6" fill="none" stroke-linecap="round"/>')


def basket(w=200):
    return (f'<path d="M{-w*.3:.0f} -{w*.3:.0f}a{w*.3:.0f} {w*.4:.0f} 0 0 1 {w*.6:.0f} 0" fill="none" stroke="{C["ink2"]}" stroke-width="10"/>'
            f'<circle cx="{-w*.18:.0f}" cy="-{w*.36:.0f}" r="{w*.12:.0f}" fill="{C["coral"]}"/><rect x="{-w*.05:.0f}" y="-{w*.55:.0f}" width="{w*.14:.0f}" height="{w*.3:.0f}" rx="6" fill="{C["sky"]}"/><circle cx="{w*.2:.0f}" cy="-{w*.34:.0f}" r="{w*.1:.0f}" fill="{C["gold"]}"/>'
            f'<path d="M{-w/2} -{w*.3:.0f}h{w}l-{w*.08:.0f} {w*.3:.0f}h-{w*.84:.0f}z" fill="{C["vio2"]}"/>'
            + "".join(f'<path d="M{-w*.38+i*w*.19:.0f} -{w*.24:.0f}v{w*.18:.0f}" stroke="{C["vio"]}" stroke-width="8" stroke-linecap="round"/>' for i in range(5)))


def apartment(w=170, h=260):
    return building(w, h, C["ind2"], seed=11) + f'<rect x="-22" y="-50" width="44" height="50" rx="6" fill="{C["vio"]}"/>'


def rocket(h=200):
    return (f'<path d="M0 -{h*.5:.0f}c{h*.2:.0f} {h*.15:.0f} {h*.22:.0f} {h*.45:.0f} {h*.16:.0f} {h*.7:.0f}h-{h*.32:.0f}c-{h*.06:.0f} -{h*.25:.0f} -{h*.04:.0f} -{h*.55:.0f} {h*.16:.0f} -{h*.7:.0f}z" fill="{C["paper"]}"/>'
            f'<circle cy="-{h*.18:.0f}" r="{h*.07:.0f}" fill="{C["sky"]}" stroke="{C["ind"]}" stroke-width="6"/>'
            f'<path d="M-{h*.15:.0f} {h*.05:.0f}l-{h*.12:.0f} {h*.18:.0f}h{h*.12:.0f}zM{h*.15:.0f} {h*.05:.0f}l{h*.12:.0f} {h*.18:.0f}h-{h*.12:.0f}z" fill="{C["ind"]}"/>'
            f'<path d="M-{h*.1:.0f} {h*.22:.0f}q{h*.1:.0f} {h*.3:.0f} {h*.2:.0f} 0z" fill="{C["coral"]}"/>')


def bed():
    return ''


def girl_bloom():
    return ''


# ---------- scenes
def u(key, parts, **kw):
    return lambda: scene(key, parts, **kw)


SCENES = [
    # USA
    ("/us/paycheck-calculator.html", "us-paycheck", u("us-paycheck", [
        shadow(300, G, 110), p(envelope(200, 130), 300, 320, 1, -4), p(banknote(150, 76, C["ind2"]), 300, 230, 1, -10),
        p(receipt(110, 170), 500, 290, 1, 8), shadow(500, G, 60), p(calendar(90, 90, mark=(1, 3)), 630, 200, 1, 10)], bg=0)),
    ("/us/mortgage-calculator.html", "us-mortgage", u("us-mortgage", [
        shadow(330, G, 140), p(house(250, roof=C["ind"]), 330, G), p(key_icon(), 530, 180, 1, 20),
        p(calculator(110, 150), 590, 320, 1, 6), shadow(590, G, 60)], bg=5)),
    ("/us/401k-calculator.html", "us-401k", u("us-401k", [
        shadow(260, G, 90), p(jar(190, C["gold"], .72), 260, G), p(coin(20), 250, 270), p(coin(20), 280, 310),
        p(chart_card(220, 150, "bars"), 480, 270, 1, -4), shadow(480, G, 90), p(beach_chair(), 650, G, .8)], bg=3)),
    ("/us/compound-interest-calculator.html", "us-compound-interest", u("us-compound-interest", [
        shadow(400, G, 180), p(coin_stack(2, 40, 12, 16), 230, G), p(coin_stack(4, 40, 12, 16), 330, G), p(coin_stack(7, 40, 12, 16), 430, G), p(coin_stack(11, 40, 12, 16), 530, G),
        f'<path d="M210 300Q420 290 560 120" fill="none" stroke="{C["vio"]}" stroke-width="10" stroke-linecap="round" stroke-dasharray="18 14"/>',
        p(star(18), 600, 100), p(clock(46), 660, 300)], bg=1)),
    ("/us/overtime-pay-calculator.html", "us-overtime-pay", u("us-overtime-pay", [
        p(moon(40), 660, 100), shadow(330, G, 110), p(clock(110, rim=C["vio"], hands=(240, 120)), 330, 260),
        p(laptop(170), 540, G), p(coin(24), 560, 200)], bg=7)),
    ("/us/no-tax-on-overtime-calculator.html", "us-no-tax-overtime", u("us-no-tax-overtime", [
        shadow(290, G, 90), p(stopwatch(90), 290, 270), p(shield(170, C["ind"]), 490, 260), shadow(490, G, 70),
        p(receipt(90, 130), 640, 300, 1, 12)], bg=6)),
    ("/us/no-tax-on-tips-calculator.html", "us-no-tax-tips", u("us-no-tax-tips", [
        shadow(300, G, 80), p(jar(200, C["lav"], .35), 300, G), p(heart(34, C["coral"]), 300, 270), p(coin(22), 280, 330), p(coin(22), 320, 345),
        p(cup(120), 480, G), p(banknote(120, 60), 600, 240, 1, 18), p(coin(26), 640, 330)], bg=2)),
    ("/us/hourly-to-salary-calculator.html", "us-hourly-to-salary", u("us-hourly-to-salary", [
        shadow(250, G, 80), p(clock(90, hands=(90, 180)), 250, 280), p(arrow(150, C["coral"], 0, 18), 410, 280),
        p(calendar(170, 170, mark=(3, 3), band=C["vio"]), 580, 280, 1, 4), shadow(580, G, 80)], bg=4)),
    ("/us/sales-tax-calculator.html", "us-sales-tax", u("us-sales-tax", [
        shadow(330, G, 130), p(cash_register(240), 330, G), p(receipt(90, 130), 400, 160, .8, 8),
        p(tag(120, 76, C["sky2"]), 580, 230, 1, -16), p(coin(24), 600, 340)], bg=0)),
    ("/us/capital-gains-tax-calculator.html", "us-capital-gains", u("us-capital-gains", [
        p(chart_card(300, 200, "line"), 340, 240, 1, -3), p(coin_stack(4), 560, G), p(receipt(100, 150), 620, 230, .9, 10),
        p(arrow(90, C["vio"], -45, 14), 200, 150)], bg=5, ground=True)),
    ("/us/auto-loan-calculator.html", "us-auto-loan", u("us-auto-loan", [
        shadow(320, G, 150), p(car(260, C["vio"]), 320, 360), p(key_icon(), 520, 160, .9, -10),
        p(calendar(110, 110, mark=(2, 1), marks2=((0, 1), (1, 1))), 600, 300, 1, 6), shadow(600, G, 60)], bg=3)),
    ("/us/gpa-calculator.html", "us-gpa", u("us-gpa", [
        shadow(300, G, 90), p(books(170), 300, G), p(grad_cap(150), 300, 220, .9, 8),
        p(star(30, C["gold"]), 480, 200), p(star(24, C["gold3"]), 550, 160), p(star(20, C["lav"]), 610, 200), p(pencil(170), 540, 330, 1, -14)], bg=6)),
    # Japan
    ("/jp/bonus-tedori.html", "jp-bonus-tedori", u("jp-bonus-tedori", [
        shadow(330, G, 100), p(gift(150, C["ind2"], C["coral"]), 330, G - 20), p(envelope(140, 90, C["paper"]), 500, 320, 1, -8),
        p(banknote(100, 52), 520, 230, .9, 20), p(coin(24), 200, 200), p(coin(18), 640, 180)], bg=6)),
    ("/jp/fukugyo-zei.html", "jp-fukugyo-zei", u("jp-fukugyo-zei", [
        shadow(320, G, 130), p(laptop(240), 320, G), p(cup(90), 500, G), p(receipt(100, 150), 610, 280, 1, 10), p(coin(22), 180, 180)], bg=1)),
    ("/jp/gekkyu-tedori.html", "jp-gekkyu-tedori", u("jp-gekkyu-tedori", [
        shadow(380, G, 160), p(banknote(180, 90, C["ind2"]), 300, 300, 1, -12), p(banknote(180, 90, C["vio2"]), 330, 270, 1, 6),
        p(wallet(150, 104), 520, 330), p(arrow(110, C["coral"], 30, 14), 520, 190), p(calendar(80, 80, mark=(2, 2)), 190, 170, 1, -8)], bg=4)),
    ("/jp/taishokukin-tedori.html", "jp-taishokukin-tedori", u("jp-taishokukin-tedori", [
        shadow(280, G, 90), p(briefcase(150, 106, C["ind"]), 280, 330), p(flower(40, C["pink"]), 250, 230), p(flower(30, C["lilac"]), 320, 250),
        p(envelope(150, 96), 490, 320, 1, 6), p(coin_stack(5, 40, 12, 15), 640, G), p(sun(30), 640, 110)], bg=3)),
    ("/jp/souzokuzei-keisan.html", "jp-souzokuzei", u("jp-souzokuzei", [
        shadow(260, G, 110), p(house(190, roof=C["vio"]), 260, G), p(doc(140, 180, 4), 460, 280, 1, -6), p(seal(28), 500, 330),
        p(coin_stack(4, 38, 12, 15), 620, G)], bg=0)),
    ("/jp/zoyozei-keisan.html", "jp-zoyozei", u("jp-zoyozei", [
        p(gift(110, C["coral"], C["gold"]), 280, G - 10), shadow(280, G, 80), p(arrow(120, C["ind2"], 0, 16), 420, 300),
        p(gift(90, C["ind2"], C["paper"]), 560, G - 10), shadow(560, G, 70), p(receipt(80, 120), 410, 170, 1, -6)], bg=2)),
    ("/jp/iryohi-kojo.html", "jp-iryohi-kojo", u("jp-iryohi-kojo", [
        shadow(300, G, 100), p(clipboard(160, 210, cross=True), 300, 270, 1, -4), p(pill(110), 480, 250, 1, -30), p(pill(90, C["sky"]), 520, 330, 1, 20),
        p(receipt(100, 150), 630, 280, 1, 8)], bg=5)),
    ("/jp/shitsugyo-hoken.html", "jp-shitsugyo-hoken", u("jp-shitsugyo-hoken", [
        shadow(320, G, 100), p(lifebuoy(100), 320, 260), p(briefcase(120, 84, C["vio"]), 500, 340), shadow(500, G, 70),
        p(calendar(100, 100, mark=(0, 2), marks2=((1, 2), (2, 2))), 630, 220, 1, 8)], bg=1)),
    ("/jp/nenkin-keisan.html", "jp-nenkin", u("jp-nenkin", [
        shadow(300, G, 110), p(cup(110), 220, G), p(hourglass(180), 360, 290), p(coin_stack(6, 40, 12, 15), 500, G),
        p(calendar(110, 110, mark=(0, 0), marks2=((0, 2), (2, 0), (2, 2))), 640, 260, 1, 6)], bg=4)),
    ("/jp/chintai-shoki-hiyo.html", "jp-chintai-shoki-hiyo", u("jp-chintai-shoki-hiyo", [
        shadow(290, G, 110), p(apartment(160, 250), 290, G), p(key_icon(), 420, 210, 1, 30), p(doc(120, 150, 4, check=True), 540, 300, 1, 6), shadow(540, G, 60),
        p(coin(26), 640, 220)], bg=6)),
    # Germany
    ("/de/weihnachtsgeld-netto-rechner.html", "de-weihnachtsgeld", u("de-weihnachtsgeld", [
        shadow(280, G, 90), p(xmas_tree(200), 270, 380), p(envelope(150, 96), 470, 330, 1, -6), p(banknote(110, 56), 470, 260, .9, 10),
        p(star(18, C["gold"]), 620, 140), p(coin(26), 630, 330)], bg=0)),
    ("/de/abfindungsrechner.html", "de-abfindung", u("de-abfindung", [
        shadow(300, G, 110), p(doc(150, 190, 4, check=True), 300, 270, 1, -5), p(briefcase(140, 100, C["vio"]), 480, 340), shadow(480, G, 70),
        p(coin_stack(5, 40, 12, 15), 640, G)], bg=2)),
    ("/de/zinseszins-rechner.html", "de-zinseszins", u("de-zinseszins", [
        shadow(380, G, 120), p(coin_tree(260), 380, G), p(clock(40), 200, 200), p(clock(30), 220, 300), p(coin(24), 560, 330)], bg=3)),
    ("/de/brutto-netto-rechner.html", "de-brutto-netto", u("de-brutto-netto", [
        shadow(230, G, 80), p(coin_stack(7, 40, 12, 15), 230, G), p(arrow(140, C["coral"], 0, 16), 370, 290),
        shadow(510, G, 80), p(coin_stack(4, 40, 12, 15), 510, G), p(receipt(100, 150), 640, 280, 1, 8), p(magnifier(34), 380, 180)], bg=5)),
    ("/de/gehaltserhoehung-rechner.html", "de-gehaltserhoehung", u("de-gehaltserhoehung", [
        shadow(400, G, 150), p(ladder(260), 330, G), p(coin(26), 330, 120), p(arrow(140, C["coral"], -60, 18), 480, 230),
        p(briefcase(120, 86), 600, 340)], bg=1)),
    ("/de/minijob-rechner.html", "de-minijob", u("de-minijob", [
        shadow(320, G, 90), p(cup(120), 300, G), p(clock(60, hands=(90, 0)), 450, 230), p(coin(24), 540, 330), p(coin(18), 590, 340),
        p(banknote(90, 46), 200, 200, 1, -14)], bg=6)),
    ("/de/stundenlohn-rechner.html", "de-stundenlohn", u("de-stundenlohn", [
        shadow(380, G, 140), p(clock(110, rim=C["sky2"], hands=(30, 150)), 330, 260), p(coin(30), 480, 180), p(coin(30), 520, 260), p(coin(30), 560, 340)], bg=4)),
    ("/de/mindestlohn-2027.html", "de-mindestlohn-2027", u("de-mindestlohn-2027", [
        shadow(300, G, 110), p(banknote(170, 86, C["sky2"]), 300, 340, 1, 4), p(banknote(170, 86, C["vio2"]), 300, 290, 1, -6), p(coin(26), 380, 200),
        p(stairs(4, 170, 140, down=False), 540, G), p(calendar(90, 90, mark=(0, 0)), 650, 180, 1, 10)], bg=7)),
    ("/de/teilzeit-rechner.html", "de-teilzeit", u("de-teilzeit", [
        p(pie(110, (.6, .4), [C["ind2"], C["lav2"]]), 300, 240), p(calendar(150, 150, mark=(0, 0), marks2=((0, 1), (0, 2), (1, 0), (1, 1))), 520, 280, 1, 4), shadow(520, G, 70)], bg=0)),
    ("/de/ueberstunden-rechner.html", "de-ueberstunden", u("de-ueberstunden", [
        shadow(330, G, 120), p(building(130, 250, C["ind"], seed=9), 300, G), p(alarm_clock(60), 470, 300), p(moon(36), 560, 120),
        p(coin_stack(3, 36, 11, 14), 620, G)], bg=3)),
    # India
    ("/in/salary-in-hand-calculator.html", "in-salary-in-hand", u("in-salary-in-hand", [
        shadow(320, G, 120), p(phone(140, 240, p(banknote(90, 46), 0, -40) + p(coin(16), -20, 30) + p(coin(16), 20, 40)), 320, 260, 1, -6),
        p(wallet(150, 104), 520, 330), p(receipt(90, 130), 640, 230, 1, 10)], bg=1)),
    ("/in/gratuity-calculator.html", "in-gratuity", u("in-gratuity", [
        shadow(300, G, 110), p(briefcase(150, 106), 300, 330), p(calendar(110, 110, mark=(3, 3), marks2=((0, 0), (1, 1), (2, 2))), 300, 190, 1, -6),
        p(gift(100, C["vio2"]), 500, G), p(coin(30), 630, 240)], bg=2)),
    ("/in/hra-exemption-calculator.html", "in-hra-exemption", u("in-hra-exemption", [
        shadow(280, G, 110), p(apartment(150, 230), 280, G), p(receipt(100, 150), 430, 280, 1, -6), p(shield(130, C["vio"]), 580, 280), shadow(580, G, 60)], bg=4)),
    ("/in/gst-calculator.html", "in-gst", u("in-gst", [
        shadow(330, G, 150), p(truck(270), 330, G), p(receipt(100, 150), 570, 270, 1, 10), shadow(570, G, 50), p(coin_stack(3, 34, 10, 13), 660, G), p(tag(90, 58, C["sky2"]), 200, 150, .9, -14)], bg=5)),
    ("/in/upi-qr-code-generator.html", "in-upi-qr", u("in-upi-qr", [
        p(qr(170, 21), 330, 230, 1, -4), shadow(330, G, 90), p(phone(110, 190), 520, 270, 1, 10), p(bolt(60, C["gold"]), 520, 260, .9),
        p(coin(22), 640, 180), sparkle(200, 110, 14, C["gold"])], bg=0)),
    ("/in/rent-vs-buy-calculator.html", "in-rent-vs-buy", u("in-rent-vs-buy", [
        shadow(250, G, 90), p(apartment(130, 220), 250, G), p(scales(180, 0, 140), 410, G, .8), shadow(560, G, 100), p(house(170), 560, G)], bg=3)),
    ("/in/epf-calculator.html", "in-epf", u("in-epf", [
        shadow(320, G, 100), p(bank(170), 320, G), p(coin_stack(3, 36, 11, 14), 450, G), p(coin_stack(5, 36, 11, 14), 530, G), p(coin_stack(7, 36, 11, 14), 610, G), p(briefcase(90, 64), 170, 360), shadow(170, G, 45)], bg=6)),
    ("/in/nps-calculator.html", "in-nps", u("in-nps", [
        shadow(330, G, 110), p(rocket(220), 330, 270, 1, 20), p(cloud(130), 210, 360), p(coin(26), 520, 170), p(hourglass(140), 590, 310)], bg=7)),
    ("/in/rd-calculator.html", "in-rd", u("in-rd", [
        shadow(300, G, 90), p(piggy(160, C["lilac"]), 300, 310), p(calendar(140, 140, mark=(0, 0), marks2=((0, 1), (0, 2), (0, 3), (1, 0))), 520, 270, 1, 6), shadow(520, G, 70),
        p(coin(20), 300, 190), p(coin(20), 340, 160)], bg=2)),
    ("/in/sukanya-samriddhi-calculator.html", "in-sukanya-samriddhi", u("in-sukanya-samriddhi", [
        shadow(300, G, 80), p(jar(180, C["pink"], .6), 300, G), p(flower(34, C["paper"], C["gold"]), 300, 300),
        p(grad_cap(150), 500, 220, 1, -6), p(heart(36, C["coral"]), 600, 330), p(star(14), 200, 140)], bg=6)),
    # Mexico
    ("/mx/calculadora-iva.html", "mx-iva", u("mx-iva", [
        shadow(300, G, 110), p(basket(220), 300, G), p(receipt(110, 160), 490, 280, 1, 8), shadow(490, G, 60), p(coin_stack(3, 36, 11, 14), 620, G), p(coin(22), 620, 220)], bg=5)),
    ("/mx/calculadora-horas-extra.html", "mx-horas-extra", u("mx-horas-extra", [
        shadow(380, G, 160), p(hard_hat(150, C["gold"]), 260, 370), p(clock(90, rim=C["coral2"], hands=(210, 60)), 420, 260),
        p(coin(26), 580, 200), p(coin(26), 610, 290)], bg=1)),
    ("/mx/finiquito-calculadora.html", "mx-finiquito", u("mx-finiquito", [
        shadow(300, G, 110), p(doc(150, 190, 4), 300, 270, 1, 5), p(pen(170), 330, 300, 1, -30), p(envelope(140, 90), 500, 330, 1, -6), p(coin(26), 640, 220)], bg=0)),
    ("/mx/calculadora-ptu.html", "mx-ptu", u("mx-ptu", [
        shadow(300, G, 120), p(shop(190), 300, G), p(pie(80, (.4, .35, .25)), 500, 210), p(coin(22), 560, 330), p(coin(22), 610, 330), p(coin(22), 660, 330)], bg=4)),
    ("/mx/calculadora-isr.html", "mx-isr", u("mx-isr", [
        shadow(320, G, 100), p(receipt(150, 220), 320, 260, 1, -4), p(magnifier(60), 420, 300), p(scissors(), 600, 220, .6, 30), p(coin_stack(3, 36, 11, 14), 620, G)], bg=2)),
    ("/mx/declaracion-anual-isr.html", "mx-declaracion-anual", u("mx-declaracion-anual", [
        shadow(320, G, 130), p(laptop(230), 320, G), p(doc(110, 140, 3, check=True), 520, 250, 1, 8),
        p(calendar(90, 90, mark=(3, 3)), 640, 320, 1, -6)], bg=3)),
    ("/mx/calculadora-incapacidad-maternidad-imss.html", "mx-incapacidad-maternidad", u("mx-incapacidad-maternidad", [
        shadow(320, G, 110), p(stroller(220), 320, G), p(heart(40, C["pink"]), 320, 140), p(calendar(110, 110, mark=(1, 1), marks2=((1, 2), (1, 3), (2, 0))), 560, 280, 1, 6), shadow(560, G, 60)], bg=6)),
    ("/mx/calculadora-retiro-desempleo-afore.html", "mx-retiro-desempleo-afore", u("mx-retiro-desempleo-afore", [
        shadow(320, G, 90), p(piggy(170, C["lilac"]), 320, 310), p(arrow(110, C["coral"], 30, 14), 470, 230), p(wallet(130, 90), 590, 330), p(umbrella(70), 610, 170)], bg=7)),
    ("/mx/credito-hipotecario.html", "mx-credito-hipotecario", u("mx-credito-hipotecario", [
        shadow(380, G, 170), p(house(180, roof=C["coral"]), 300, G), p(bank(150), 520, G), p(key_icon(), 420, 140, .8, -10)], bg=0)),
    ("/mx/calculadora-cetes.html", "mx-cetes", u("mx-cetes", [
        shadow(320, G, 110), p(bank(170), 320, G), p(chart_card(170, 120, "line"), 530, 230, 1, 6), p(coin_stack(4, 36, 11, 14), 560, G), p(coin(20), 180, 160)], bg=5)),
]
COLS = 6
