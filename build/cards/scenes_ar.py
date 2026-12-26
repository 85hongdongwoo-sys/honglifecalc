"""السعودية (/ar/) — صور بطاقات الأدوات (2026-12-23). نفس القواعد: بلا نصوص ولا أرقام ولا وجوه، ألوان نيلية/بنفسجية، بلا بني ولا أخضر، كل مشهد مختلف.
python3 /tmp/ar_work/render_ar.py [--write]  (card_images.json يُقرأ من جديد قبل الكتابة مباشرة)
لا حصّالة خنزير (بلد مسلم) — جرّة ادخار بدلها. عناصر سعودية جديدة (في هذا الملف فقط): نخلة بسعف بنفسجي (لا أخضر) وجذع نيلي (لا بني)،
دلّة القهوة العربية ذهبية، برج المملكة (شكل البرج بفتحته العلوية)، كثبان رملية بدرجات اللافندر، فانوس رمضان، نجمة ثمانية الزخرفة.
الهلال من scenes_id.py."""
from lib import *
from scenes_br import key_icon
from scenes_intl import seal, basket, apartment, cash_register, stroller
from scenes_id import crescent

SHEET = "/home/claude/redesign_shots/cards_sheet_ar.png"
COLS = 6
p = place
G = 392


def u(key, parts, **kw):
    return lambda: scene(key, parts, **kw)


def palm(h=260, col=None):  # نخلة — جذع نيلي بحلقات + سعف بنفسجي/لافندر (بلا أخضر ولا بني)
    col = col or C["vio2"]
    s = [f'<path d="M-9 0Q-4 {-h * .5:.0f} 6 {-h * .78:.0f}L18 {-h * .78:.0f}Q10 {-h * .5:.0f} 11 0z" fill="{C["ind"]}"/>']
    for i in range(7):
        y = -h * .1 - i * h * .095
        s.append(f'<path d="M-8 {y:.0f}q10 -6 20 0" stroke="{C["lav2"]}" stroke-width="3" fill="none" opacity=".7"/>')
    tx, ty = 12, -h * .8
    for ang, ln, c in ((-160, .5, C["lav"]), (-130, .55, col), (-95, .45, C["vio"]), (-60, .55, col), (-25, .5, C["lav"]), (175, .42, C["ind2"]), (5, .42, C["ind2"])):
        L = h * ln
        s.append(f'<g transform="translate({tx} {ty:.0f}) rotate({ang})"><path d="M0 0Q{L * .5:.0f} {-L * .22:.0f} {L:.0f} {L * .12:.0f}Q{L * .5:.0f} {-L * .02:.0f} 0 0z" fill="{c}"/></g>')
    for dx in (-6, 6, 18):
        s.append(f'<circle cx="{tx + dx}" cy="{ty + 14:.0f}" r="7" fill="{C["gold2"]}"/>')
    return "".join(s)


def dallah(h=170, col=None):  # دلّة القهوة — جسم ممتلئ، عنق، غطاء قبّة، صنبور طويل ومقبض
    col = col or C["gold"]
    w = h * .55
    return (f'<path d="M{-w * .42:.0f} 0Q{-w * .55:.0f} {-h * .3:.0f} {-w * .2:.0f} {-h * .45:.0f}L{-w * .16:.0f} {-h * .62:.0f}L{w * .16:.0f} {-h * .62:.0f}L{w * .2:.0f} {-h * .45:.0f}Q{w * .55:.0f} {-h * .3:.0f} {w * .42:.0f} 0z" fill="{col}"/>'
            f'<rect x="{-w * .48:.0f}" y="-10" width="{w * .96:.0f}" height="10" rx="4" fill="{C["gold2"]}"/>'
            f'<path d="M{-w * .24:.0f} {-h * .62:.0f}Q0 {-h * .9:.0f} {w * .24:.0f} {-h * .62:.0f}z" fill="{C["gold2"]}"/><circle cy="{-h * .86:.0f}" r="7" fill="{C["gold3"]}"/>'
            f'<path d="M{-w * .3:.0f} {-h * .35:.0f}Q{-w * .7:.0f} {-h * .45:.0f} {-w * .85:.0f} {-h * .78:.0f}" stroke="{C["gold2"]}" stroke-width="11" fill="none" stroke-linecap="round"/>'
            f'<path d="M{w * .3:.0f} {-h * .55:.0f}Q{w * .8:.0f} {-h * .5:.0f} {w * .38:.0f} {-h * .12:.0f}" stroke="{C["gold2"]}" stroke-width="8" fill="none"/>'
            f'<path d="M{-w * .3:.0f} {-h * .22:.0f}H{w * .3:.0f}" stroke="{C["gold3"]}" stroke-width="5"/>')


def kingdom_tower(h=300, col=None):  # برج المملكة — جسم مستدق ينتهي بذراعين تفصل بينهما فتحة مقوّسة كبيرة وجسر في أعلاها
    col = col or C["ind2"]
    w = h * .3
    body = (f'<path d="M{-w / 2:.0f} 0L{-w * .34:.0f} {-h * .62:.0f}Q{-w * .3:.0f} {-h * .85:.0f} {-w * .1:.0f} {-h:.0f}L{w * .1:.0f} {-h:.0f}'
            f'Q{w * .3:.0f} {-h * .85:.0f} {w * .34:.0f} {-h * .62:.0f}L{w / 2:.0f} 0z" fill="{col}"/>')
    hole = f'<path d="M{-w * .2:.0f} {-h * .62:.0f}Q{-w * .2:.0f} {-h * .9:.0f} 0 {-h * .97:.0f}Q{w * .2:.0f} {-h * .9:.0f} {w * .2:.0f} {-h * .62:.0f}z" fill="{C["pale"]}"/>'
    bridge = f'<rect x="{-w * .26:.0f}" y="{-h * .87:.0f}" width="{w * .52:.0f}" height="{h * .035:.0f}" rx="2" fill="{C["gold3"]}"/>'
    win = "".join(f'<rect x="{-w * (.36 - i * .012):.0f}" y="{-h * .08 - i * h * .065:.0f}" width="{w * (.72 - i * .024):.0f}" height="5" rx="2" fill="{C["lav2"]}" opacity=".8"/>' for i in range(8))
    return body + hole + bridge + win


def dunes(w=760):  # كثبان رملية بدرجات اللافندر (خلفية أرضية)
    return (f'<path d="M{-w / 2} 0Q{-w * .3:.0f} -70 {-w * .1:.0f} -30T{w * .3:.0f} -50T{w / 2} -20V20H{-w / 2}z" fill="{C["lilac"]}"/>'
            f'<path d="M{-w / 2} 10Q{-w * .2:.0f} -40 0 -5T{w / 2} -10V30H{-w / 2}z" fill="{C["lav2"]}"/>')


def star8(r=40, col=None):  # نجمة ثمانية (زخرفة هندسية)
    col = col or C["gold3"]
    return (f'<rect x="{-r * .7:.0f}" y="{-r * .7:.0f}" width="{r * 1.4:.0f}" height="{r * 1.4:.0f}" fill="{col}"/>'
            f'<rect x="{-r * .7:.0f}" y="{-r * .7:.0f}" width="{r * 1.4:.0f}" height="{r * 1.4:.0f}" fill="{col}" transform="rotate(45)"/>'
            f'<circle r="{r * .34:.0f}" fill="{C["vio2"]}"/>')


def fanous(h=170, col=None):  # فانوس — قبّة صغيرة، جسم سداسي بزجاج مضيء، حلقة تعليق
    col = col or C["ind"]
    w = h * .5
    return (f'<circle cy="{-h - 8:.0f}" r="10" fill="none" stroke="{C["gold2"]}" stroke-width="5"/>'
            f'<path d="M{-w * .32:.0f} {-h * .78:.0f}Q0 {-h * 1.05:.0f} {w * .32:.0f} {-h * .78:.0f}z" fill="{col}"/>'
            f'<path d="M{-w * .4:.0f} {-h * .78:.0f}H{w * .4:.0f}L{w / 2:.0f} {-h * .2:.0f}L{w * .3:.0f} 0H{-w * .3:.0f}L{-w / 2:.0f} {-h * .2:.0f}z" fill="{C["gold3"]}"/>'
            f'<path d="M{-w * .4:.0f} {-h * .78:.0f}L{-w * .12:.0f} 0M{w * .4:.0f} {-h * .78:.0f}L{w * .12:.0f} 0M0 {-h * .78:.0f}V0" stroke="{col}" stroke-width="6"/>'
            f'<path d="M{-w / 2:.0f} {-h * .2:.0f}H{w / 2:.0f}" stroke="{col}" stroke-width="7"/>'
            f'<rect x="{-w * .34:.0f}" y="-6" width="{w * .68:.0f}" height="12" rx="4" fill="{col}"/>')


R_ = "/ar/"
SCENES = [
    # ---------------------------------------------------------------- العمل والراتب
    (R_ + "end-of-service-calculator.html", "ar-nihayat-alkhidma", u("ar-nihayat-alkhidma", [
        p(kingdom_tower(270, C["lav"]), 180, G), shadow(330, G, 110), p(briefcase(170, 120, C["ind"]), 330, G - 6),
        p(envelope(140, 92, C["paper"], open_=True), 500, 300, 1, -8), p(banknote(110, 56, C["vio2"]), 505, 250, 1, -14),
        p(calendar(110, 110, mark=(3, 2), band=C["ind2"]), 650, 300, 1, 8), shadow(650, G, 45)], bg=5)),
    (R_ + "gosi-calculator.html", "ar-altaminat", u("ar-altaminat", [
        shadow(270, G, 120), p(shield(190, C["ind2"]), 270, 330), p(wallet(150, 100, C["vio2"]), 450, 350, 1, -4), shadow(450, G, 70),
        p(coin(22), 470, 270), p(palm(250, C["vio2"]), 620, G)], bg=2)),
    (R_ + "overtime-calculator.html", "ar-alamal-aledafi", u("ar-alamal-aledafi", [
        shadow(300, G, 140), p(building(100, 210, C["ind2"], seed=5), 230, G), p(building(80, 160, C["vio"], seed=9), 320, G),
        p(crescent(34, C["gold3"]), 300, 105), p(clock(70, hands=(120, 30)), 500, 290), shadow(500, G, 50), p(coin_stack(6), 640, G)], bg=7)),
    (R_ + "annual-leave-calculator.html", "ar-alijaza-alsanawiya", u("ar-alijaza-alsanawiya", [
        p(dunes(760), 400, G + 8), p(palm(240), 230, G), p(sun(46), 360, 130), p(suitcase(130, 160, C["vio2"]), 440, G - 4),
        p(calendar(130, 130, mark=(2, 4), marks2=((2, 5), (2, 6)), band=C["coral"]), 620, 300, 1, 6)], bg=1, ground=False)),
    (R_ + "hours-calculator.html", "ar-saat-alamal", u("ar-saat-alamal", [
        shadow(300, G, 120), p(time_clock(190), 290, G), p(punch_card(110, 150), 470, 310, 1, -10), shadow(470, G, 45),
        p(stopwatch(56), 630, 280), shadow(630, G, 40)], bg=4)),
    (R_ + "sick-leave-pay-calculator.html", "ar-alijaza-almaradiya", u("ar-alijaza-almaradiya", [
        shadow(300, G, 120), p(clipboard(150, 200, cross=True), 280, 310, 1, -4), p(stethoscope(), 450, 300), p(calendar(120, 120, mark=(1, 2), band=C["ind2"]), 620, 300, 1, 6),
        shadow(620, G, 50)], bg=3)),
    (R_ + "maternity-leave-calculator.html", "ar-ijazat-alwad", u("ar-ijazat-alwad", [
        shadow(280, G, 130), p(stroller(190), 270, G), p(heart(30, C["pink"]), 440, 200), p(calendar(140, 140, mark=(3, 1), marks2=((3, 2), (3, 3)), band=C["pink"]), 590, 300, 1, -5),
        shadow(590, G, 55)], bg=6)),
    (R_ + "money/annual-income-calculator.html", "ar-aldakhl-alsanawi", u("ar-aldakhl-alsanawi", [
        shadow(300, G, 140), p(chart_card(200, 140, "bars", "up", C["lav"]), 290, 290, 1, -4), shadow(290, G, 80), p(coin_stack(5), 470, G),
        p(coin_stack(8), 540, G), p(star8(30), 640, 200)], bg=0)),
    # ---------------------------------------------------------------- الضريبة والزكاة
    (R_ + "vat-calculator.html", "ar-dariba-alqima", u("ar-dariba-alqima", [
        shadow(300, G, 140), p(cash_register(220), 290, G), p(tag(130, 80, C["vio2"]), 490, 230, 1, -14),
        p(pie(64, (.85, .15), (C["ind2"], C["coral"])), 630, 300), shadow(630, G, 45)], bg=4)),
    (R_ + "zakat-calculator.html", "ar-alzakat", u("ar-alzakat", [
        shadow(400, G, 200), p(scales(240, -6, 160), 400, G), p(coin_stack(4), 300, 238), p(coin(20), 500, 220),
        p(crescent(30, C["gold3"]), 210, 130), p(star8(22, C["lav"]), 610, 150)], bg=2)),
    (R_ + "real-estate-transaction-tax-calculator.html", "ar-altasarufat-alaqariya", u("ar-altasarufat-alaqariya", [
        shadow(290, G, 130), p(house(200, roof=C["ind2"]), 280, G), p(doc(130, 170, accent=C["vio2"]), 480, 310, 1, -4), p(seal(30), 520, 360),
        shadow(480, G, 55), p(key_icon(), 640, 230, .9, 25)], bg=0)),
    # ---------------------------------------------------------------- الدعم
    (R_ + "benefits/", "ar-aldam-alhukumi", u("ar-aldam-alhukumi", [
        shadow(290, G, 130), p(family(), 280, G), p(box(140, C["lav"]), 470, G), p(heart(28, C["coral"]), 470, 285),
        p(doc(110, 140, accent=C["ind2"], check=True), 630, 320, 1, 8), shadow(630, G, 45), p(star8(18), 400, 150)], bg=6)),
    (R_ + "saned-unemployment-calculator.html", "ar-sanid", u("ar-sanid", [
        shadow(300, G, 120), p(umbrella(150, C["ind"]), 320, 240), p(person(110, C["vio2"]), 250, G), p(briefcase(90, 64, C["lav"]), 360, G - 4), p(cloud(130, C["lav"]), 500, 140),
        p(droplet(16, C["sky2"]), 480, 220), p(coin_stack(5), 590, G), p(coin(18), 650, 300)], bg=3)),
    # ---------------------------------------------------------------- السكن
    (R_ + "money/down-payment-calculator.html", "ar-aldafa-alula", u("ar-aldafa-alula", [
        shadow(290, G, 120), p(house(190, roof=C["vio2"]), 270, G), p(pie(76, (.2, .8), (C["coral"], C["lav2"])), 460, 260), shadow(460, G, 40),
        p(jar(150, C["ind2"], .3), 630, G), p(key_icon(), 540, 170, .8, 20)], bg=7)),
    (R_ + "money/rent-split-calculator.html", "ar-taqsim-aliyjar", u("ar-taqsim-aliyjar", [
        shadow(320, G, 160), p(apartment(150, 230), 270, G), p(person(110, C["ind2"]), 450, G), p(person(96, C["sky2"]), 520, G),
        p(person(104, C["vio"]), 590, G), p(key_icon(), 650, 180, .8, 20)], bg=1)),
    (R_ + "money/price-per-square-foot-calculator.html", "ar-sir-almitr", u("ar-sir-almitr", [
        shadow(300, G, 140), p(kingdom_tower(260, C["ind2"]), 250, G), p(triangle_ruler(150), 430, 320, 1, -10), p(tag(120, 76, C["coral"]), 600, 240, 1, 12),
        p(coin(22), 640, 330)], bg=5)),
    # ---------------------------------------------------------------- الادخار
    (R_ + "compound-interest-calculator.html", "ar-alaid-almurakkab", u("ar-alaid-almurakkab", [
        shadow(300, G, 140), p(snowball_curve(300, 190), 310, 300), p(jar(150, C["vio2"], .7), 590, G), p(star(16, C["gold3"]), 650, 170)], bg=6)),
    (R_ + "savings-goal-calculator.html", "ar-hadaf-aliddikhar", u("ar-hadaf-aliddikhar", [
        p(dunes(760), 400, G + 8), p(mountain_flag(260), 300, G), p(jar(140, C["ind2"], .7), 520, G), p(coin(20), 600, 230), p(coin(16), 640, 270)], bg=2, ground=False)),
    (R_ + "emergency-fund-calculator.html", "ar-sunduq-altawari", u("ar-sunduq-altawari", [
        shadow(300, G, 120), p(umbrella(130, C["vio2"]), 290, 250), p(coin_stack(4), 290, G), p(lifebuoy(64), 490, 300), shadow(490, G, 45),
        p(cloud(130, C["lav"]), 620, 160), p(bolt(70, C["gold"]), 620, 250)], bg=4)),
    (R_ + "inflation-calculator.html", "ar-altadakhum", u("ar-altadakhum", [
        shadow(300, G, 130), p(cart(200), 290, G), p(arrow(130, C["coral2"], -55, 18), 470, 240), p(balloon(40, C["vio2"]), 560, 150),
        p(tag(100, 64, C["ind2"]), 640, 300, 1, 14)], bg=0)),
    (R_ + "retirement-savings-calculator.html", "ar-muddakharat-altaqaud", u("ar-muddakharat-altaqaud", [
        p(dunes(760), 400, G + 8), p(palm(230, C["lav"]), 200, G), p(beach_chair(), 330, G - 20, .85), p(coin_stack(7), 480, G), p(coin_stack(9), 545, G),
        p(hourglass(120, C["lav"]), 660, 310)], bg=7, ground=False)),
    (R_ + "money/retirement-fund-needed-calculator.html", "ar-mablagh-altaqaud", u("ar-mablagh-altaqaud", [
        shadow(300, G, 130), p(coin_tree(240), 270, G), p(sun(44), 470, 140), p(dallah(150, C["gold"]), 560, G), shadow(560, G, 50),
        p(calendar(110, 110, mark=(3, 5), band=C["vio"]), 670, 300, 1, -6)], bg=5)),
    # ---------------------------------------------------------------- القروض والميزانية
    (R_ + "loan-calculator.html", "ar-aqsat-alqard", u("ar-aqsat-alqard", [
        shadow(300, G, 140), p(bank(210), 280, G), p(stairs(5, 170, 120, C["lav"], down=True), 480, G), p(credit_card(130, 84, C["vio2"]), 630, 260, 1, 12)], bg=1)),
    (R_ + "debt-payoff-calculator.html", "ar-sadad-alduyun", u("ar-sadad-alduyun", [
        shadow(300, G, 120), p(chain(4, C["ind2"]), 290, 300), p(scissors(1.2), 430, 240, 1, -20), p(calendar(120, 120, mark=(2, 4), band=C["coral"]), 600, 300, 1, 6),
        shadow(600, G, 50)], bg=3)),
    (R_ + "50-30-20-budget-calculator.html", "ar-almizaniya-50-30-20", u("ar-almizaniya-50-30-20", [
        shadow(300, G, 140), p(wallet(180, 124, C["ind"]), 270, 330, 1, -4), p(pie(84, (.5, .3, .2), (C["vio2"], C["sky2"], C["coral"])), 470, 260),
        shadow(470, G, 45), p(envelope(110, 72, C["lav2"]), 620, 300, 1, 8), p(envelope(110, 72, C["pink"]), 640, 350, 1, -6)], bg=6)),
    (R_ + "money/wedding-budget-calculator.html", "ar-takalif-alzawaj", u("ar-takalif-alzawaj", [
        shadow(300, G, 130), p(ring(56), 250, 300), p(ring(46), 310, 320), p(dallah(160), 460, G), shadow(460, G, 60),
        p(gift(110, C["vio2"], C["gold3"]), 620, G - 4), p(star8(18, C["pink"]), 640, 170)], bg=7)),
    (R_ + "money/debt-consolidation-calculator.html", "ar-tawhid-alduyun", u("ar-tawhid-alduyun", [
        shadow(300, G, 140), p(credit_card(130, 84, C["coral"]), 230, 260, 1, -14), p(credit_card(130, 84, C["sky2"]), 250, 310, 1, 4),
        p(credit_card(130, 84, C["lav"]), 270, 360, 1, -4), p(arrow(110, C["ind"], 0, 16), 420, 300), p(doc(130, 170, accent=C["vio2"], check=True), 590, 310, 1, 4),
        shadow(590, G, 55)], bg=2)),
    # ---------------------------------------------------------------- السيارة والوقود
    (R_ + "fuel-cost-calculator.html", "ar-taklifat-albanzin", u("ar-taklifat-albanzin", [
        p(dunes(760), 400, G + 8), p(fuel_pump(210), 230, G), p(car(230, C["vio2"]), 450, G - 6), p(palm(200, C["lav"]), 650, G),
        p(coin(20), 330, 200)], bg=0, ground=False)),
    (R_ + "home/fuel-consumption-calculator.html", "ar-istihlak-alwaqud", u("ar-istihlak-alwaqud", [
        p(road(700), 400, G - 6), p(car(240, C["ind2"]), 290, G - 8), p(meter(70), 500, 280), p(droplet(26, C["sky2"]), 620, 260), p(droplet(18, C["sky"]), 660, 310)],
        bg=6, ground=False)),
    # ---------------------------------------------------------------- أدوات يومية
    (R_ + "age-calculator.html", "ar-hisab-alumr", u("ar-hisab-alumr", [
        shadow(300, G, 120), p(balloon(46, C["coral"]), 240, 170), p(balloon(40, C["sky2"]), 300, 200), p(gift(120, C["vio2"], C["gold3"]), 280, G - 4),
        p(calendar(140, 140, mark=(1, 4), band=C["ind"]), 500, 300, 1, -5), shadow(500, G, 55), p(hourglass(110, C["lav"]), 650, 310)], bg=2)),
    (R_ + "hijri-converter.html", "ar-hijri-milady", u("ar-hijri-milady", [
        shadow(400, G, 210), p(calendar(140, 140, mark=(0, 1), band=C["ind2"]), 240, 300, 1, -6), p(crescent(34, C["gold3"]), 240, 150),
        p(arrow(120, C["vio"], 0, 16), 400, 300), p(calendar(140, 140, mark=(3, 5), band=C["coral"]), 560, 300, 1, 6), p(sun(30), 560, 150)], bg=7)),
    (R_ + "days-between-dates-calculator.html", "ar-alayyam-bayn-tarikhayn", u("ar-alayyam-bayn-tarikhayn", [
        shadow(330, G, 170), p(fanous(170), 240, G - 20), p(calendar(130, 130, mark=(2, 1), band=C["vio2"]), 400, 300, 1, 4),
        p(hourglass(130, C["lav"]), 560, 320), shadow(560, G, 40), p(star(14, C["gold3"]), 650, 160)], bg=1)),
    (R_ + "electricity-cost-calculator.html", "ar-fatura-alkahraba", u("ar-fatura-alkahraba", [
        shadow(300, G, 120), p(bulb(170, C["gold3"]), 280, 300), p(plug(120), 440, 330, 1, -10), p(meter(70), 600, 300), shadow(600, G, 45),
        p(receipt(90, 130), 680, 330, 1, 8)], bg=4)),
    (R_ + "travel-budget-calculator.html", "ar-mizaniyat-alsafar", u("ar-mizaniyat-alsafar", [
        p(kingdom_tower(250, C["lav"]), 640, G), shadow(280, G, 120), p(suitcase(140, 170, C["vio2"]), 270, G - 6), p(plane(.8, C["ind2"]), 470, 140),
        p(wallet(120, 84, C["ind"]), 470, 330, 1, 8), shadow(470, G, 45)], bg=3)),
    (R_ + "word-counter.html", "ar-addad-alkalimat", u("ar-addad-alkalimat", [
        shadow(300, G, 140), p(lined_paper(220, 250), 290, 300, 1, -3), p(pen(200), 470, 280, 1, 35), p(tally(4), 610, 320), shadow(610, G, 45)], bg=5)),
    # ---------------------------------------------------------------- الدراسة والاختبارات
    (R_ + "weighted-percentage-calculator.html", "ar-alnisba-almawzuna", u("ar-alnisba-almawzuna", [
        shadow(300, G, 130), p(books(200), 270, G), p(pie(78, (.3, .3, .4), (C["ind2"], C["vio2"], C["coral"])), 470, 260), shadow(470, G, 40),
        p(grad_cap(130), 620, 300, .9, 8), p(star8(20), 640, 170)], bg=0)),
    (R_ + "required-score-calculator.html", "ar-kam-ahtaj-tahsili", u("ar-kam-ahtaj-tahsili", [
        shadow(300, G, 130), p(answer_card(170, 210, 5), 280, 300, 1, -4), shadow(280, G, 70), p(target(70), 470, 280), shadow(470, G, 45),
        p(pencil(170, C["vio2"]), 620, 300, 1, -35)], bg=6)),
    (R_ + "university-gpa-calculator.html", "ar-almuaddal-aljamii", u("ar-almuaddal-aljamii", [
        shadow(300, G, 140), p(stairs(5, 220, 160, C["ind2"], down=False), 300, G), p(grad_cap(140), 400, 170, .9, 8), p(scroll_diploma(170), 600, 320, 1, -6),
        shadow(600, G, 50)], bg=2)),
    (R_ + "target-gpa-calculator.html", "ar-almuaddal-almatlub", u("ar-almuaddal-almatlub", [
        shadow(300, G, 130), p(ladder(220), 280, G), p(star(30, C["gold3"]), 300, 140), p(exam_sheet(130, 170), 470, 310, 1, 6), shadow(470, G, 50),
        p(compass_tool(), 630, 300)], bg=4)),
    # ---------------------------------------------------------------- الصحة والحمل
    (R_ + "bmi-calculator.html", "ar-kutlat-aljism", u("ar-kutlat-aljism", [
        shadow(300, G, 120), p(person(160, C["vio2"]), 260, G), p(scales(200, -6, 140), 460, G, .9), p(pulse_line(160, C["coral2"]), 640, 170)], bg=3)),
    (R_ + "pregnancy-due-date-calculator.html", "ar-mawid-alwilada", u("ar-mawid-alwilada", [
        shadow(300, G, 130), p(heart(36, C["pink"]), 240, 200), p(calendar(150, 150, mark=(2, 5), band=C["pink"]), 300, 320, 1, 4), shadow(300, G, 60),
        p(crescent(30, C["gold3"]), 500, 130), p(star(12, C["white"]), 560, 170), p(gift(110, C["lav"], C["pink"]), 590, G - 4)], bg=1)),
    (R_ + "ovulation-calculator.html", "ar-altabwid", u("ar-altabwid", [
        shadow(320, G, 140), p(cycle_ring(110), 300, 260), p(flower(46, C["pink"]), 300, 260), p(calendar(120, 120, mark=(1, 3), marks2=((1, 4),), band=C["coral"]), 560, 300, 1, -6),
        shadow(560, G, 50)], bg=5)),
    # ---------------------------------------------------------------- الرياضيات والاستثمار
    (R_ + "percentage-calculator.html", "ar-alnisba-almiawiya", u("ar-alnisba-almiawiya", [
        shadow(300, G, 130), p(calculator(140, 190), 280, 320, 1, -6), shadow(280, G, 60), p(pie(80, (.25, .75), (C["coral"], C["ind2"])), 470, 270),
        p(star8(26, C["lav"]), 630, 230)], bg=7)),
    (R_ + "money/roi-calculator.html", "ar-alaid-ala-alistithmar", u("ar-alaid-ala-alistithmar", [
        shadow(300, G, 140), p(chart_card(220, 150, "line", "up", C["ind2"]), 280, 290, 1, -4), shadow(280, G, 90), p(coin_stack(3), 470, G),
        p(coin(18), 470, 240), p(kingdom_tower(230, C["vio"]), 620, G)], bg=2)),
]
