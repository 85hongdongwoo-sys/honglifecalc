"""일본(/jp/) 계산기 카드 그림 (2026-12-23) — 같은 화풍: 글자 없음, 남보라·보라 계열, 갈색·초록 없음, 장면마다 다르게.
python3 render.py scenes_jp"""
from lib import *
from scenes_br import key_icon
from scenes_intl import laptop, pill, stroller, seal, cash_register, cup, basket, apartment

SHEET = "/home/claude/redesign_shots/cards_sheet_jp.png"
COLS = 6
p = place
G = 392


# ---------- extra objects (jp)
def shirt(w=110, col=None):
    col = col or C["lav"]
    return (f'<path d="M{-w*.22:.0f} {-w*.5:.0f}l-{w*.28:.0f} {w*.14:.0f}l{w*.1:.0f} {w*.24:.0f}l{w*.12:.0f} -{w*.05:.0f}v{w*.62:.0f}h{w*.56:.0f}v-{w*.62:.0f}'
            f'l{w*.12:.0f} {w*.05:.0f}l{w*.1:.0f} -{w*.24:.0f}l-{w*.28:.0f} -{w*.14:.0f}q-{w*.22:.0f} {w*.14:.0f} -{w*.44:.0f} 0z" fill="{col}"/>'
            f'<path d="M0 {-w*.5:.0f}v{w*.12:.0f}" stroke="{C["ink"]}" stroke-width="3" opacity=".5"/>')


def towel(w=70, h=110, col=None):
    col = col or C["pink"]
    return (f'<rect x="{-w/2}" y="0" width="{w}" height="{h}" rx="6" fill="{col}"/>'
            f'<path d="M{-w/2} {h*.78:.0f}h{w}" stroke="{C["paper"]}" stroke-width="6"/>')


def clothesline(w=420):
    return f'<path d="M{-w/2} 0Q0 30 {w/2} 0" stroke="{C["ink2"]}" stroke-width="5" fill="none"/>'


def id_photo(w=150, h=190, col=None):
    col = col or C["sky"]
    return (f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="8" fill="{C["paper"]}"/>'
            f'<rect x="{-w/2+12}" y="{-h/2+12}" width="{w-24}" height="{h-24}" rx="4" fill="{col}"/>'
            + place(person(h * .78, C["ind"]), 0, h / 2 - 12) +
            f'<path d="M{-w/2-14} {-h/2+20}v-34h34M{w/2+14} {-h/2+20}v-34h-34M{-w/2-14} {h/2-20}v34h34M{w/2+14} {h/2-20}v34h-34" stroke="{C["coral"]}" stroke-width="6" fill="none" stroke-linecap="round"/>')


def camera(w=170):
    h = w * .62
    return (f'<rect x="{-w/2}" y="{-h}" width="{w}" height="{h}" rx="16" fill="{C["ink"]}"/>'
            f'<rect x="{-w*.2:.0f}" y="{-h-18:.0f}" width="{w*.4:.0f}" height="24" rx="8" fill="{C["ink2"]}"/>'
            f'<circle cy="{-h/2:.0f}" r="{h*.36:.0f}" fill="{C["lav"]}"/><circle cy="{-h/2:.0f}" r="{h*.22:.0f}" fill="{C["ind2"]}"/>'
            f'<circle cx="{-h*.06:.0f}" cy="{-h*.58:.0f}" r="{h*.06:.0f}" fill="{C["paper"]}"/><circle cx="{w*.36:.0f}" cy="{-h*.8:.0f}" r="7" fill="{C["coral"]}"/>')


def hanko(h=100):
    return (f'<rect x="-22" y="{-h}" width="44" height="{h}" rx="16" fill="{C["vio2"]}"/>'
            f'<ellipse cy="{-h}" rx="22" ry="9" fill="{C["lilac"]}"/><ellipse rx="26" ry="9" fill="{C["coral2"]}"/>')


def stamp_mark(r=34):
    return f'<circle r="{r}" fill="none" stroke="{C["coral2"]}" stroke-width="6"/><circle r="{r*.55:.0f}" fill="{C["coral"]}" opacity=".55"/>'


def map_pins(w=260):
    pts = [(-.35, -.2), (-.1, -.42), (.18, -.15), (.32, -.38), (-.02, .02)]
    s = [f'<path d="M{-w/2} 0l{w*.2:.0f} -{w*.42:.0f}l{w*.3:.0f} {w*.08:.0f}l{w*.25:.0f} -{w*.12:.0f}l{w*.25:.0f} {w*.46:.0f}z" fill="{C["lav2"]}"/>',
         f'<path d="M{-w*.3:.0f} -{w*.42-w*0:.0f}" />']
    for i, (x, y) in enumerate(pts):
        s.append(place(pin(54, [C["coral"], C["ind"], C["vio"], C["sky2"], C["gold"]][i]), x * w, y * w + 10, .8))
    return "".join(s)


def yen_coin(r=30):
    return coin(r)


def thermometer(h=170):
    return (f'<rect x="-14" y="{-h}" width="28" height="{h*.8:.0f}" rx="14" fill="{C["paper"]}"/>'
            f'<rect x="-6" y="{-h*.6:.0f}" width="12" height="{h*.48:.0f}" rx="6" fill="{C["coral"]}"/><circle cy="{-h*.12:.0f}" r="26" fill="{C["coral2"]}"/>')


def bento(w=170):
    h = w * .6
    return (f'<rect x="{-w/2}" y="{-h}" width="{w}" height="{h}" rx="12" fill="{C["ink2"]}"/>'
            f'<rect x="{-w/2+10}" y="{-h+10}" width="{w*.45:.0f}" height="{h-20}" rx="6" fill="{C["paper"]}"/>'
            f'<rect x="{w*.02:.0f}" y="{-h+10}" width="{w*.42:.0f}" height="{h*.42:.0f}" rx="6" fill="{C["coral"]}"/>'
            f'<rect x="{w*.02:.0f}" y="{-h*.42:.0f}" width="{w*.42:.0f}" height="{h*.32:.0f}" rx="6" fill="{C["gold3"]}"/>'
            f'<circle cx="{-w*.27:.0f}" cy="{-h/2:.0f}" r="10" fill="{C["coral2"]}"/>')


def u(key, parts, **kw):
    return lambda: scene(key, parts, **kw)


SCENES = [
    # 給料・手取り
    ("/jp/jikyu/", "jp-jikyu", u("jp-jikyu", [
        shadow(300, G, 110), p(time_clock(170), 300, G), p(punch_card(100, 140), 470, 290, 1, 10), shadow(470, G, 50),
        p(coin(26), 600, 200), p(coin(26), 630, 290), p(coin(20), 590, 350)], bg=2)),
    ("/jp/nenshu/", "jp-nenshu", u("jp-nenshu", [
        shadow(300, G, 120), p(calendar(190, 190, mark=(3, 3), marks2=((0, 0), (1, 1), (2, 2))), 290, 270, 1, -4),
        p(coin_stack(3, 36, 11, 14), 470, G), p(coin_stack(6, 36, 11, 14), 550, G), p(coin_stack(9, 36, 11, 14), 630, G)], bg=5)),
    ("/jp/saiteichingin/", "jp-saiteichingin", u("jp-saiteichingin", [
        shadow(330, G, 160), p(map_pins(300), 330, 330), p(stairs(4, 150, 120, down=False), 600, G), p(coin(24), 640, 170)], bg=3)),
    ("/jp/gekkyu/40sai-kaigo-hoken.html", "jp-kaigo-hoken", u("jp-kaigo-hoken", [
        shadow(300, G, 120), p(family(), 300, G, .9), p(umbrella(110, C["vio2"]), 300, 170), p(receipt(100, 150), 560, 280, 1, 8), shadow(560, G, 50)], bg=6)),
    ("/jp/gekkyu/shinsotsu-1nenme.html", "jp-shinsotsu", u("jp-shinsotsu", [
        shadow(290, G, 90), p(person(170, C["ind"]), 290, G), p(briefcase(110, 80, C["vio"]), 370, 360, .9),
        p(flower(36, C["pink"]), 520, 160), p(flower(28, C["lilac"]), 580, 210), p(flower(24, C["pink"]), 640, 150),
        p(calendar(110, 110, mark=(0, 3)), 590, 320, 1, 6), shadow(590, G, 55)], bg=0)),
    ("/jp/gekkyu/hyojun-hoshu-4-6gatsu.html", "jp-hyojun-hoshu", u("jp-hyojun-hoshu", [
        shadow(300, G, 100), p(calendar(150, 150, mark=(1, 0), marks2=((1, 1), (1, 2))), 270, 280, 1, -6), p(clock(60, hands=(300, 150)), 440, 200),
        p(chart_card(170, 120, "bars"), 560, 300, 1, 4), shadow(560, G, 70)], bg=1)),
    ("/jp/taishokukin/ideco-10nen-rule.html", "jp-ideco-10nen", u("jp-ideco-10nen", [
        shadow(270, G, 90), p(hourglass(180), 270, 290), p(jar(150, C["gold"], .6), 450, G), shadow(450, G, 60),
        p(briefcase(120, 86, C["ind2"]), 610, 340), p(arrow(90, C["coral"], -20, 12), 360, 150)], bg=4)),
    ("/jp/2027-kawaru-okane.html", "jp-2027-kawaru", u("jp-2027-kawaru", [
        shadow(330, G, 140), p(calendar(170, 170, mark=(0, 0), band=C["coral"]), 270, 280, 1, -5), p(arrow(120, C["ind2"], 0, 16), 420, 280),
        p(calendar(150, 150, mark=(0, 0), band=C["vio"]), 570, 290, 1, 6), p(star(18, C["gold"]), 640, 130), sparkle(200, 120, 14, C["gold"])], bg=7)),
    # 税金
    ("/jp/furusato/", "jp-furusato", u("jp-furusato", [
        shadow(300, G, 110), p(box(170, C["lav"]), 300, G), p(gift(80, C["coral"], C["gold"]), 300, 250, .9),
        p(heart(36, C["pink"]), 470, 180), p(receipt(100, 150), 560, 290, 1, 8), shadow(560, G, 50)], bg=6)),
    ("/jp/furusato/ideco.html", "jp-furusato-ideco", u("jp-furusato-ideco", [
        shadow(250, G, 80), p(gift(110, C["vio2"], C["paper"]), 250, G - 10), p(scales(200, -6, 150), 430, G, .85),
        shadow(600, G, 70), p(piggy(140, C["lilac"]), 600, 330)], bg=2)),
    ("/jp/nenmatsu/", "jp-nenmatsu", u("jp-nenmatsu", [
        shadow(300, G, 110), p(doc(160, 200, 5), 300, 270, 1, -5), p(hanko(90), 450, G), shadow(450, G, 40), p(stamp_mark(26), 330, 330),
        p(envelope(130, 84), 600, 320, 1, 6), p(coin(22), 620, 220)], bg=0)),
    ("/jp/souzokuzei/kiso-kojo.html", "jp-souzoku-kiso", u("jp-souzoku-kiso", [
        shadow(300, G, 140), p(family(), 300, G, .85), p(house(150, roof=C["ind"]), 540, G), shadow(540, G, 80), p(shield(90, C["vio"]), 650, 180)], bg=5)),
    # 年金・給付金
    ("/jp/benefits/", "jp-benefits", u("jp-benefits", [
        shadow(320, G, 110), p(bank(190), 320, G), p(envelope(120, 78), 500, 320, 1, -8), p(heart(30, C["coral"]), 500, 220),
        p(coin_stack(3, 34, 10, 13), 630, G)], bg=1)),
    ("/jp/nenkin/kurisage-sonekibunki.html", "jp-kurisage", u("jp-kurisage", [
        shadow(380, G, 170), p(snowball_curve(320, 180), 380, 330), p(hourglass(110), 200, 250), p(coin(28), 600, 150)], bg=4)),
    ("/jp/nenkin/zaishoku-rorei.html", "jp-zaishoku-rorei", u("jp-zaishoku-rorei", [
        shadow(300, G, 100), p(briefcase(150, 106, C["ind2"]), 300, 330), p(cup(100), 450, G), p(scales(190, 8, 140), 600, G, .7), p(sun(30), 640, 100)], bg=3)),
    ("/jp/nenkin/kokumin-nenkin-dake.html", "jp-kokumin-nenkin", u("jp-kokumin-nenkin", [
        shadow(300, G, 110), p(shop(190), 300, G), p(jar(140, C["lav"], .4), 500, G), shadow(500, G, 55), p(coin(22), 500, 300), p(calendar(90, 90, mark=(2, 2)), 640, 260, 1, 8)], bg=6)),
    ("/jp/shitsugyo-hoken/kyufu-nissu.html", "jp-kyufu-nissu", u("jp-kyufu-nissu", [
        shadow(320, G, 120), p(calendar(200, 200, mark=(0, 0), marks2=((0, 1), (0, 2), (0, 3), (1, 0), (1, 1), (1, 2))), 320, 270, 1, -3),
        p(tally(4), 540, 220), p(lifebuoy(60), 600, 320)], bg=2)),
    ("/jp/shitsugyo-hoken/jiko-kaisha-tsugo.html", "jp-jiko-kaisha", u("jp-jiko-kaisha", [
        shadow(250, G, 80), p(building(120, 230, C["ind"], seed=4), 250, G), p(scales(220, -10, 150), 450, G, .9), shadow(450, G, 80),
        p(person(120, C["vio2"]), 640, G)], bg=0)),
    # 住まい
    ("/jp/jutaku-loan/", "jp-jutaku-loan", u("jp-jutaku-loan", [
        shadow(300, G, 140), p(house(220, roof=C["vio"]), 300, G), p(calendar(110, 110, mark=(1, 2), marks2=((0, 2), (2, 2))), 520, 240, 1, 6),
        p(coin_stack(4, 36, 11, 14), 620, G)], bg=5)),
    ("/jp/yachin-keisan.html", "jp-yachin", u("jp-yachin", [
        shadow(280, G, 100), p(apartment(140, 240), 280, G), p(wallet(150, 104), 470, 330), p(pie(70, (.3, .7), [C["coral"], C["lav2"]]), 610, 220)], bg=1)),
    ("/jp/yachin/", "jp-yachin-ichiran", u("jp-yachin-ichiran", [
        shadow(380, G, 180), p(building(100, 180, C["ind2"], seed=3), 240, G), p(building(110, 240, C["vio"], seed=7), 360, G),
        p(building(90, 150, C["lav"], seed=2), 470, G), p(magnifier(46), 590, 230)], bg=7)),
    # 貯金・iDeCo・NISA
    ("/jp/ideco-setsuzei.html", "jp-ideco-setsuzei", u("jp-ideco-setsuzei", [
        shadow(300, G, 100), p(piggy(190, C["lilac"]), 300, 310), p(shield(120, C["ind"]), 500, 280), shadow(500, G, 60),
        p(receipt(90, 130), 630, 290, 1, 10), p(coin(22), 300, 180)], bg=3)),
    ("/jp/ideco/kaisei-2027.html", "jp-ideco-kaisei", u("jp-ideco-kaisei", [
        shadow(300, G, 100), p(jar(170, C["gold"], .45), 260, G), p(arrow(130, C["coral"], -60, 18), 400, 230), p(jar(170, C["gold"], .85), 540, G),
        shadow(540, G, 70), p(calendar(80, 80, mark=(2, 3)), 660, 180, 1, 8)], bg=6)),
    ("/jp/nisa-simulator.html", "jp-nisa", u("jp-nisa", [
        shadow(330, G, 150), p(coin_tree(250), 330, G), p(chart_card(170, 120, "line"), 560, 250, 1, 5), p(calendar(80, 80, mark=(0, 1)), 180, 200, 1, -8)], bg=4)),
    # 副業・確定申告
    ("/jp/kakutei-shinkoku/", "jp-kakutei-shinkoku", u("jp-kakutei-shinkoku", [
        shadow(320, G, 130), p(phone(130, 230, p(doc(70, 90, 3, check=True), 0, -10)), 300, 270, 1, -6), p(receipt(100, 150), 470, 290, 1, 6),
        p(calculator(100, 140), 610, 320, 1, -6), shadow(610, G, 50)], bg=2)),
    # 車
    ("/jp/jidoshazei-keisan.html", "jp-jidoshazei", u("jp-jidoshazei", [
        shadow(300, G, 150), p(car(250, C["sky2"]), 300, 360), p(envelope(120, 78), 520, 220, 1, -10), p(seal(26), 560, 250),
        p(calendar(90, 90, mark=(1, 1)), 640, 320, 1, 6)], bg=0)),
    # 暮らし
    ("/jp/shomei-shashin.html", "jp-shomei-shashin", u("jp-shomei-shashin", [
        shadow(300, G, 90), p(id_photo(140, 180), 300, 260, 1, -4), p(camera(170), 520, G), shadow(520, G, 90), sparkle(640, 120, 16, C["gold"])], bg=5)),
    ("/jp/sotoboshi-calendar.html", "jp-sotoboshi", u("jp-sotoboshi", [
        p(sun(46), 640, 100), p(cloud(120), 170, 110), p(clothesline(460), 400, 170),
        p(shirt(110, C["lav"]), 300, 235), p(towel(70, 110, C["pink"]), 410, 175), p(shirt(100, C["sky"]), 520, 230),
        p(calendar(100, 100, mark=(1, 1)), 640, 330, 1, 6), shadow(640, G, 50)], bg=3, ground=True)),
    ("/jp/wareki-seireki.html", "jp-wareki", u("jp-wareki", [
        shadow(300, G, 110), p(scroll_diploma(220), 290, 260, 1, -4), p(arrow(80, C["ind2"], 0, 12), 430, 260), p(arrow(80, C["vio"], 180, 12), 430, 300),
        p(calendar(140, 140, mark=(2, 1)), 580, 280, 1, 5), shadow(580, G, 70)], bg=1)),
    # 試験・受験
    ("/jp/kyotsu-test-tokuten.html", "jp-kyotsu-tokuten", u("jp-kyotsu-tokuten", [
        shadow(300, G, 100), p(answer_card(170, 210, 7), 300, 270, 1, -5), p(pencil(170), 330, 330, 1, -40),
        p(pie(70, (.72, .28), [C["ind2"], C["lav2"]]), 520, 230), p(grad_cap(120), 620, 330, .9, 8)], bg=7)),
    ("/jp/hyotei-heikin.html", "jp-hyotei", u("jp-hyotei", [
        shadow(320, G, 120), p(books(180), 300, G), p(star(30, C["gold"]), 470, 200), p(star(26, C["gold3"]), 540, 160), p(star(22, C["lav"]), 600, 210),
        p(doc(110, 140, 4, check=True), 560, 320, 1, 6)], bg=6)),
    # 子育て
    ("/jp/ikukyu-kyufukin.html", "jp-ikukyu", u("jp-ikukyu", [
        shadow(320, G, 110), p(stroller(210), 320, G), p(envelope(120, 78), 530, 300, 1, -6), p(coin(22), 560, 220), p(heart(28, C["pink"]), 200, 170)], bg=2)),
    # 過去問 (시험 카드)
    ("exam:jp/ishi-kokushi", "jp-ishi-kokushi", u("jp-ishi-kokushi", [
        shadow(300, G, 100), p(exam_sheet(180, 240), 290, 260, 1, -4), p(stethoscope(), 480, 280, 1.1), p(answer_card(120, 150, 3), 620, 300, 1, 8), shadow(620, G, 50)], bg=0)),
    ("exam:jp/kangoshi-kokushi", "jp-kangoshi-kokushi", u("jp-kangoshi-kokushi", [
        shadow(300, G, 100), p(clipboard(160, 210, cross=True), 290, 270, 1, -5), p(heart(34, C["pink"]), 460, 190), p(pill(90), 470, 320, 1, -25),
        p(answer_card(120, 150, 5), 620, 300, 1, 6), shadow(620, G, 50)], bg=6)),
    ("exam:jp/kihon-joho", "jp-kihon-joho", u("jp-kihon-joho", [
        shadow(320, G, 130), p(laptop(230), 320, G), p(answer_card(120, 150, 11), 540, 290, 1, -6), shadow(540, G, 50), p(bulb(110), 650, 260)], bg=4)),
    ("exam:jp/takken", "jp-takken", u("jp-takken", [
        shadow(290, G, 120), p(house(170, roof=C["coral"]), 290, G), p(exam_sheet(140, 180), 470, 280, 1, 6), shadow(470, G, 60), p(key_icon(), 610, 200, .8, 20),
        p(pencil(130), 620, 330, 1, -30)], bg=5)),
]
