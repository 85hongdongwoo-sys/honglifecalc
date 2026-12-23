"""مصر (/eg/) — صور بطاقات الأدوات (2026-12-23). نفس القواعد: بلا نصوص ولا أرقام ولا وجوه، ألوان نيلية/بنفسجية، بلا بني ولا أخضر، كل مشهد مختلف.
python3 /tmp/eg_work/render_eg.py [--write]  (card_images.json يُقرأ من جديد قبل الكتابة مباشرة)
لا حصّالة خنزير — جرّة ادخار بدلها (كما في السعودية). عناصر مصرية جديدة (في هذا الملف فقط):
الأهرامات بدرجات ذهبية فاتحة (لا بني)، مركب الفلوكة بشراعها المثلث على النيل، برج القاهرة (جسم شبكي وتاج زهرة اللوتس)،
زهرة اللوتس، المسلّة، كوب الشاي الزجاجي، ونهر النيل."""
from lib import *
from scenes_intl import cash_register

SHEET = "/home/claude/redesign_shots/cards_sheet_eg.png"
COLS = 5
p = place
G = 392


def u(key, parts, **kw):
    return lambda: scene(key, parts, **kw)


def pyramids(w=300, col=None):  # ثلاثة أهرامات — وجه مضيء ووجه ظل (ذهبي فاتح ولافندر، بلا بني)
    col = col or C["gold3"]
    s = []
    for dx, sc, c1, c2 in ((-w * .32, .62, C["lilac"], C["lav"]), (w * .3, .5, C["lilac"], C["lav"]), (0, 1, col, C["gold"])):
        h = w * .55 * sc
        b = w * .5 * sc
        s.append(f'<path d="M{dx - b:.0f} 0L{dx:.0f} {-h:.0f}L{dx + b * .25:.0f} 0z" fill="{c1}"/>'
                 f'<path d="M{dx + b * .25:.0f} 0L{dx:.0f} {-h:.0f}L{dx + b:.0f} 0z" fill="{c2}"/>')
    return "".join(s)


def nile(w=760):  # نهر النيل — شريط أزرق بموجات (خلفية أرضية)
    return (f'<path d="M{-w / 2} -14Q{-w * .25:.0f} -30 0 -16T{w / 2} -18V26H{-w / 2}z" fill="{C["sky"]}" opacity=".75"/>'
            + "".join(f'<path d="M{x} -2q12 -7 24 0t24 0" stroke="{C["white"]}" stroke-width="3" fill="none" opacity=".7"/>' for x in range(-w // 2 + 40, w // 2 - 40, 130)))


def felucca(h=200, sail=None):  # فلوكة — قارب منخفض، صاري قصير، وعارضة طويلة مائلة يتدلى منها شراع مثلث كبير
    sail = sail or C["lav2"]
    w = h * .9
    return (f'<path d="M{-w / 2:.0f} {-h * .14:.0f}Q0 {h * .04:.0f} {w / 2:.0f} {-h * .2:.0f}L{w * .36:.0f} 0H{-w * .38:.0f}z" fill="{C["ind"]}"/>'
            f'<path d="M{-w * .02:.0f} {-h * .12:.0f}V{-h * .55:.0f}" stroke="{C["ink"]}" stroke-width="6" stroke-linecap="round"/>'
            f'<path d="M{-w * .5:.0f} {-h * .3:.0f}L{w * .3:.0f} {-h * 1.02:.0f}L{w * .1:.0f} {-h * .18:.0f}z" fill="{sail}"/>'
            f'<path d="M{-w * .5:.0f} {-h * .3:.0f}L{w * .3:.0f} {-h * 1.02:.0f}" stroke="{C["ink2"]}" stroke-width="5" stroke-linecap="round"/>'
            f'<path d="M{-w * .5:.0f} {-h * .3:.0f}L{w * .1:.0f} {-h * .18:.0f}" stroke="{C["lav"]}" stroke-width="3"/>')


def cairo_tower(h=300, col=None):  # برج القاهرة — جسم أسطواني شبكي يضيق قليلًا، وتاج على شكل زهرة اللوتس، وسارية
    col = col or C["ind2"]
    w = h * .2
    body = f'<path d="M{-w * .62:.0f} 0L{-w * .45:.0f} {-h * .78:.0f}H{w * .45:.0f}L{w * .62:.0f} 0z" fill="{col}"/>'
    lattice = "".join(f'<path d="M{-w * .5:.0f} {-h * (.06 + i * .09):.0f}L{w * .5:.0f} {-h * (.11 + i * .09):.0f}M{w * .5:.0f} {-h * (.06 + i * .09):.0f}L{-w * .5:.0f} {-h * (.11 + i * .09):.0f}" stroke="{C["lav2"]}" stroke-width="2.5" opacity=".75"/>' for i in range(8))
    crown = "".join(f'<path d="M0 {-h * .78:.0f}Q{-w * .5:.0f} {-h * .86:.0f} 0 {-h * .99:.0f}Q{w * .5:.0f} {-h * .86:.0f} 0 {-h * .78:.0f}z" fill="{c}" transform="rotate({a} 0 {-h * .78:.0f})"/>'
                    for a, c in ((-62, C["lav"]), (62, C["lav"]), (-32, C["vio2"]), (32, C["vio2"]), (0, C["vio"])))
    crown += (f'<rect x="{-w * .6:.0f}" y="{-h * .8:.0f}" width="{w * 1.2:.0f}" height="{h * .035:.0f}" rx="3" fill="{C["gold3"]}"/>'
              f'<path d="M0 {-h * .99:.0f}V{-h * 1.08:.0f}" stroke="{C["ink"]}" stroke-width="4"/>')
    return body + lattice + crown


def lotus(r=50, col=None):  # زهرة اللوتس — بتلات مدببة متناظرة
    col = col or C["vio2"]
    s = []
    for ang, c in ((-60, C["lav"]), (60, C["lav"]), (-30, col), (30, col), (0, C["pink"])):
        s.append(f'<path d="M0 0Q{-r * .35:.0f} {-r * .6:.0f} 0 {-r * 1.2:.0f}Q{r * .35:.0f} {-r * .6:.0f} 0 0z" fill="{c}" transform="rotate({ang})"/>')
    s.append(f'<path d="M{-r * .8:.0f} 4Q0 {r * .35:.0f} {r * .8:.0f} 4" stroke="{C["ind2"]}" stroke-width="5" fill="none"/>')
    return "".join(s)


def obelisk(h=260, col=None):  # مسلّة — عمود رباعي مستدق بقمة هرمية ذهبية
    col = col or C["lav"]
    w = h * .14
    return (f'<path d="M{-w / 2:.0f} 0L{-w * .34:.0f} {-h * .88:.0f}H{w * .34:.0f}L{w / 2:.0f} 0z" fill="{col}"/>'
            f'<path d="M0 0L0 {-h * .88:.0f}" stroke="{C["lav2"]}" stroke-width="3" opacity=".6"/>'
            f'<path d="M{-w * .34:.0f} {-h * .88:.0f}L0 {-h:.0f}L{w * .34:.0f} {-h * .88:.0f}z" fill="{C["gold"]}"/>'
            f'<rect x="{-w * .75:.0f}" y="-12" width="{w * 1.5:.0f}" height="12" rx="3" fill="{C["ind2"]}"/>')


def tea_glass(h=90, col=None):  # كوب شاي زجاجي على صحن صغير ببخار
    col = col or C["coral2"]
    w = h * .55
    return (f'<ellipse cy="0" rx="{w * .85:.0f}" ry="8" fill="{C["lav"]}"/>'
            f'<path d="M{-w / 2:.0f} {-h:.0f}L{-w * .36:.0f} -6H{w * .36:.0f}L{w / 2:.0f} {-h:.0f}z" fill="{C["pale"]}" opacity=".9"/>'
            f'<path d="M{-w * .45:.0f} {-h * .75:.0f}L{-w * .37:.0f} -8H{w * .37:.0f}L{w * .45:.0f} {-h * .75:.0f}z" fill="{col}" opacity=".85"/>'
            f'<path d="M-8 {-h - 10:.0f}q-8 -14 0 -26M10 {-h - 8:.0f}q-8 -14 0 -26" stroke="{C["lav"]}" stroke-width="4" fill="none" stroke-linecap="round"/>')


R_ = "/eg/"
SCENES = [
    # العمل والمرتب
    (R_ + "salary-tax-calculator.html", "eg-dariba-almurattabat", u("eg-dariba-almurattabat", [
        p(cairo_tower(280, C["lav"]), 170, G), shadow(330, G, 120), p(briefcase(160, 112, C["ind"]), 330, G - 6),
        p(envelope(140, 92, C["paper"], open_=True), 500, 300, 1, -8), p(banknote(110, 56, C["vio2"]), 505, 250, 1, -14),
        p(receipt(100, 140), 650, 320, 1, 8), shadow(650, G, 45)], bg=5)),
    # الضرائب
    (R_ + "vat-calculator.html", "eg-alqima-almudafa", u("eg-alqima-almudafa", [
        shadow(300, G, 140), p(cash_register(220), 290, G), p(tag(130, 80, C["vio2"]), 490, 230, 1, -14),
        p(pie(64, (.86, .14), (C["ind2"], C["coral"])), 630, 300), shadow(630, G, 45), p(lotus(26), 640, 180)], bg=4)),
    # الدعم
    (R_ + "benefits/", "eg-aldam-alhukumi", u("eg-aldam-alhukumi", [
        shadow(290, G, 130), p(family(), 280, G), p(box(140, C["lav"]), 470, G), p(heart(28, C["coral"]), 470, 285),
        p(doc(110, 140, accent=C["ind2"], check=True), 630, 320, 1, 8), shadow(630, G, 45), p(lotus(30), 400, 170)], bg=6)),
    # الادخار
    (R_ + "compound-interest-calculator.html", "eg-alaid-almurakkab", u("eg-alaid-almurakkab", [
        shadow(300, G, 140), p(snowball_curve(300, 190), 310, 300), p(jar(150, C["vio2"], .7), 590, G), p(lotus(24, C["ind2"]), 650, 170)], bg=6)),
    (R_ + "savings-goal-calculator.html", "eg-hadaf-aliddikhar", u("eg-hadaf-aliddikhar", [
        p(pyramids(300), 280, G), p(sun(40), 200, 120), p(jar(140, C["ind2"], .7), 520, G), p(coin(20), 600, 230), p(coin(16), 640, 270), shadow(520, G, 60)], bg=2)),
    (R_ + "emergency-fund-calculator.html", "eg-sunduq-altawari", u("eg-sunduq-altawari", [
        shadow(300, G, 120), p(umbrella(130, C["vio2"]), 290, 250), p(coin_stack(4), 290, G), p(lifebuoy(64), 490, 300), shadow(490, G, 45),
        p(cloud(130, C["lav"]), 620, 160), p(bolt(70, C["gold"]), 620, 250)], bg=4)),
    (R_ + "inflation-calculator.html", "eg-altadakhum", u("eg-altadakhum", [
        shadow(300, G, 130), p(cart(200), 290, G), p(arrow(130, C["coral2"], -55, 18), 470, 240), p(balloon(40, C["vio2"]), 560, 150),
        p(tea_glass(90), 640, G - 2), shadow(640, G, 40)], bg=0)),
    (R_ + "retirement-savings-calculator.html", "eg-muddakharat-altaqaud", u("eg-muddakharat-altaqaud", [
        p(nile(760), 400, G + 6), p(felucca(220), 250, G - 12), p(beach_chair(), 450, G - 20, .8), p(coin_stack(7), 570, G), p(coin_stack(9), 635, G),
        p(sun(36), 620, 130)], bg=7, ground=False)),
    # الديون والميزانية
    (R_ + "debt-payoff-calculator.html", "eg-sadad-alduyun", u("eg-sadad-alduyun", [
        shadow(300, G, 120), p(chain(4, C["ind2"]), 290, 300), p(scissors(1.2), 430, 240, 1, -20), p(credit_card(130, 84, C["coral"]), 600, 280, 1, 10),
        shadow(600, G, 50)], bg=3)),
    (R_ + "50-30-20-budget-calculator.html", "eg-almizaniya-50-30-20", u("eg-almizaniya-50-30-20", [
        shadow(300, G, 140), p(wallet(180, 124, C["ind"]), 270, 330, 1, -4), p(pie(84, (.5, .3, .2), (C["vio2"], C["sky2"], C["coral"])), 470, 260),
        shadow(470, G, 45), p(envelope(110, 72, C["lav2"]), 620, 300, 1, 8), p(envelope(110, 72, C["pink"]), 640, 350, 1, -6)], bg=6)),
    # السيارة والبنزين
    (R_ + "fuel-cost-calculator.html", "eg-taklifat-albanzin", u("eg-taklifat-albanzin", [
        p(pyramids(260, C["gold3"]), 640, G), p(road(700), 400, G - 4), p(fuel_pump(200), 200, G), p(car(220, C["vio2"]), 420, G - 8),
        p(coin(20), 300, 190)], bg=0, ground=False)),
    # أدوات يومية
    (R_ + "days-between-dates-calculator.html", "eg-alayyam-bayn-tarikhayn", u("eg-alayyam-bayn-tarikhayn", [
        shadow(330, G, 170), p(obelisk(250), 220, G), p(calendar(130, 130, mark=(2, 1), band=C["vio2"]), 390, 300, 1, 4),
        p(arrow(90, C["ind"], 0, 14), 500, 300), p(calendar(110, 110, mark=(3, 4), band=C["coral"]), 610, 310, 1, -6), shadow(610, G, 45)], bg=1)),
    (R_ + "electricity-cost-calculator.html", "eg-kahraba-aljihaz", u("eg-kahraba-aljihaz", [
        shadow(300, G, 120), p(bulb(170, C["gold3"]), 270, 300), p(plug(120), 430, 330, 1, -10), p(meter(70), 590, 300), shadow(590, G, 45),
        p(receipt(90, 130), 680, 330, 1, 8)], bg=4)),
    # الثانوية العامة (تُستعمل عند فتح الامتحان)
    ("exam:eg/thanaweya-amma", "eg-althanawiya-alamma", u("eg-althanawiya-alamma", [
        shadow(300, G, 130), p(answer_card(170, 210, 5), 270, 300, 1, -4), shadow(270, G, 70), p(pencil(170, C["vio2"]), 440, 300, 1, -35),
        p(grad_cap(130), 600, 300, .9, 8), p(lotus(28), 600, 170), shadow(600, G, 50)], bg=2)),
]
