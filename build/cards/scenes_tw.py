"""대만(/tw/) 계산기 카드 그림 (2026-12-23) — scenes_intl.py 와 같은 규칙: 글자·숫자·얼굴 없음, 남보라·보라 계열, 갈색·초록 없음, 장면마다 다르게.
대만다운 소품(버블티 잔, 스쿠터, 층층 탑 모양 빌딩, 천등, 옆으로 긴 붉은 봉투, 산봉우리)은 이 파일 안에만 둔다.
python3 /tmp/tw_work/render_tw.py  (card_images.json 은 다른 나라 담당도 쓰므로 쓰기 직전에 다시 읽어 합칠 것)"""
from lib import *
from scenes_intl import laptop, seal, cup, stroller, cash_register, rocket

SHEET = "/home/claude/redesign_shots/cards_sheet_tw.png"
COLS = 6
p = place
G = 392


def u(key, parts, **kw):
    return lambda: scene(key, parts, **kw)


def bubble_tea(h=170, tea=None):  # 버블티: 투명 잔 + 보랏빛 차 + 아래 펄 + 빨대 (글자 없음)
    tea = tea or C["lilac"]
    w = h * .55
    pearls = ''.join(f'<circle cx="{-w*.32 + (i % 4) * w*.21:.0f}" cy="{h*.36 - (i // 4) * 14:.0f}" r="7" fill="{C["ink"]}"/>' for i in range(8))
    return (f'<rect x="{w*.08:.0f}" y="{-h*.78:.0f}" width="12" height="{h*.5:.0f}" rx="6" fill="{C["vio2"]}" transform="rotate(10)"/>'
            f'<path d="M{-w/2:.0f} {-h*.42:.0f}h{w:.0f}l{-w*.1:.0f} {h*.88:.0f}h{-w*.8:.0f}z" fill="{C["paper"]}" opacity=".95"/>'
            f'<path d="M{-w*.47:.0f} {-h*.28:.0f}h{w*.94:.0f}l{-w*.09:.0f} {h*.72:.0f}h{-w*.76:.0f}z" fill="{tea}"/>'
            f'{pearls}'
            f'<ellipse cy="{-h*.42:.0f}" rx="{w/2+6:.0f}" ry="10" fill="{C["lav"]}"/>')


def scooter(w=220, col=None):  # 스쿠터(옆모습)
    col = col or C["ind2"]
    r = w * .13
    return (f'<circle cx="{-w*.32:.0f}" cy="0" r="{r:.0f}" fill="{C["ink"]}"/><circle cx="{-w*.32:.0f}" cy="0" r="{r*.45:.0f}" fill="{C["lav2"]}"/>'
            f'<circle cx="{w*.34:.0f}" cy="0" r="{r:.0f}" fill="{C["ink"]}"/><circle cx="{w*.34:.0f}" cy="0" r="{r*.45:.0f}" fill="{C["lav2"]}"/>'
            f'<path d="M{-w*.45:.0f} {-r*.6:.0f}q0 {-w*.2:.0f} {w*.25:.0f} {-w*.2:.0f}h{w*.18:.0f}l{w*.1:.0f} {w*.08:.0f}h{w*.12:.0f}l{w*.1:.0f} {w*.12:.0f}z" fill="{col}"/>'
            f'<rect x="{-w*.3:.0f}" y="{-w*.32:.0f}" width="{w*.28:.0f}" height="{w*.07:.0f}" rx="{w*.035:.0f}" fill="{C["ink2"]}"/>'
            f'<path d="M{w*.2:.0f} {-r*.4:.0f}l{w*.08:.0f} {-w*.38:.0f}" stroke="{C["ink"]}" stroke-width="9" stroke-linecap="round"/>'
            f'<rect x="{w*.18:.0f}" y="{-w*.48:.0f}" width="{w*.2:.0f}" height="9" rx="4.5" fill="{C["ink"]}"/>'
            f'<circle cx="{w*.36:.0f}" cy="{-w*.33:.0f}" r="9" fill="{C["gold3"]}"/>')


def tower(h=300, col=None):  # 층층이 올라가는 높은 빌딩(마디 8개) + 뾰족한 꼭대기
    col = col or C["ind2"]
    out = [f'<rect x="-30" y="{-h*.12:.0f}" width="60" height="{h*.12:.0f}" fill="{C["ink2"]}"/>']
    seg = h * .085
    for i in range(8):
        y = -h * .12 - (i + 1) * seg
        out.append(f'<path d="M-24 {y+seg:.0f}l-12 {-seg:.0f}h72l-12 {seg:.0f}z" fill="{col if i % 2 == 0 else C["vio2"]}"/>')
        out.append(f'<rect x="-14" y="{y+seg*.3:.0f}" width="28" height="{seg*.35:.0f}" rx="3" fill="{C["gold3"]}" opacity=".75"/>')
    top = -h * .12 - 8 * seg
    out.append(f'<rect x="-14" y="{top-30:.0f}" width="28" height="30" fill="{C["ink2"]}"/>')
    out.append(f'<path d="M-3 {top-30:.0f}l3 {-h*.12:.0f}l3 {h*.12:.0f}z" fill="{C["ink"]}"/>')
    return ''.join(out)


def sky_lantern(h=150, col=None):  # 천등: 위가 넓은 종이 등 + 아래 불꽃
    col = col or C["coral"]
    w = h * .7
    return (f'<path d="M{-w/2:.0f} {-h/2:.0f}q{w/2:.0f} -18 {w:.0f} 0l{-w*.14:.0f} {h*.85:.0f}h{-w*.72:.0f}z" fill="{col}"/>'
            f'<path d="M{-w*.18:.0f} {-h/2+6:.0f}l{w*.05:.0f} {h*.85:.0f}M{w*.18:.0f} {-h/2+6:.0f}l{-w*.05:.0f} {h*.85:.0f}" stroke="{C["coral2"]}" stroke-width="4"/>'
            f'<ellipse cy="{h*.35+4:.0f}" rx="{w*.36:.0f}" ry="7" fill="{C["coral2"]}"/>'
            f'<path d="M0 {h*.36:.0f}q-10 16 0 30q10 -14 0 -30z" fill="{C["gold"]}"/>')


def red_envelope_h(w=180, h=110):  # 옆으로 긴 붉은 봉투 + 금색 원
    return (f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="12" fill="{C["coral2"]}"/>'
            f'<path d="M{-w/2} {-h/2+12}a12 12 0 0 1 12 -12h{w-24}a12 12 0 0 1 12 12l{-w/2} {h*.42:.0f}z" fill="{C["coral"]}"/>'
            f'<circle cy="{-h*.06:.0f}" r="{h*.16:.0f}" fill="{C["gold"]}"/><circle cy="{-h*.06:.0f}" r="{h*.07:.0f}" fill="{C["gold3"]}"/>')


def peaks(w=300, h=150):  # 산봉우리 셋(남보라) + 눈 덮인 꼭대기
    return (f'<path d="M{-w/2} 0L{-w*.2:.0f} {-h*.7:.0f}L{w*.05:.0f} 0z" fill="{C["lav"]}"/>'
            f'<path d="M{-w*.25:.0f} 0L{w*.08:.0f} {-h:.0f}L{w*.42:.0f} 0z" fill="{C["ind2"]}"/>'
            f'<path d="M{w*.08:.0f} {-h:.0f}l{-w*.07:.0f} {h*.22:.0f}l{w*.04:.0f} -8l{w*.04:.0f} 10l{w*.05:.0f} {-h*.22+4:.0f}z" fill="{C["white"]}"/>'
            f'<path d="M{w*.15:.0f} 0L{w*.33:.0f} {-h*.55:.0f}L{w/2} 0z" fill="{C["vio2"]}"/>')


def bars(vals, w=34, gap=14, cols=None):
    cols = cols or [C["lav"], C["ind2"], C["vio2"], C["ind"]]
    return ''.join(f'<rect x="{i*(w+gap)}" y="{-v}" width="{w}" height="{v}" rx="8" fill="{cols[i % len(cols)]}"/>' for i, v in enumerate(vals))


def health_card(w=170, h=108):  # 건강보험 카드 모양(작은 사진 칸 + 줄)
    return (f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="12" fill="{C["paper"]}"/>'
            f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h*.26:.0f}" rx="12" fill="{C["sky2"]}"/>'
            f'<rect x="{-w/2+14}" y="{-h*.12:.0f}" width="{w*.26:.0f}" height="{h*.5:.0f}" rx="6" fill="{C["lav2"]}"/>'
            f'<rect x="{-w*.12:.0f}" y="{-h*.08:.0f}" width="{w*.5:.0f}" height="9" rx="4.5" fill="{C["lav"]}"/>'
            f'<rect x="{-w*.12:.0f}" y="{h*.12:.0f}" width="{w*.36:.0f}" height="9" rx="4.5" fill="{C["lav"]}"/>'
            f'<circle cx="{w*.34:.0f}" cy="{h*.26:.0f}" r="12" fill="{C["gold"]}"/>')


S = [
    # ---------------------------------------------------------------- 薪資・勞健保
    ("salary-take-home-calculator.html", "tw-salary-take-home", [
        shadow(270, G, 110), p(receipt(120, 175), 270, 280, 1, -5), p(health_card(150, 96), 470, 230, 1, 8),
        shadow(500, G, 80), p(wallet(160, 110), 500, 340), p(coin(22), 640, 300), p(coin(17), 660, 350)], 0),
    ("year-end-bonus-calculator.html", "tw-year-end-bonus", [
        shadow(290, G, 120), p(red_envelope_h(200, 120), 290, 320, 1, -6), p(sky_lantern(130), 520, 200, 1, 6),
        p(coin_stack(3), 640, G), p(star(13, C["gold3"]), 180, 150)], 4),
    ("severance-pay-calculator.html", "tw-severance", [
        shadow(300, G, 130), p(box(190, C["vio2"]), 300, G), p(clock(46), 300, 250), p(doc(120, 160, accent=C["ind2"], check=True), 500, 300, 1, 9),
        p(coin(22), 640, 340)], 6),
    ("zuidi-gongzi-2027.html", "tw-minimum-wage", [
        shadow(280, G, 120), p(stairs(4, 220, 140, C["ind2"], down=False), 280, G), p(arrow(120, C["coral"], -35), 300, 220),
        p(banknote(130, 66, C["lav"]), 540, 300, 1, -8), p(coin(20), 650, 250)], 2),
    ("nhi-supplementary-premium-calculator.html", "tw-nhi-premium", [
        shadow(300, G, 120), p(health_card(200, 126), 300, 300, 1, -6), p(receipt(90, 130), 520, 300, 1, 7), p(coin(20), 640, 260),
        p(pie(46, (.9, .1), [C["lav2"], C["coral"]]), 640, 345)], 7),
    ("overtime-pay-calculator.html", "tw-overtime", [
        shadow(290, G, 120), p(building(100, 220, C["ink2"]), 250, G), p(moon(40), 380, 140), p(alarm_clock(52), 480, 330),
        p(coin_stack(4), 630, G)], 5),
    # ---------------------------------------------------------------- 綜所稅・稅務
    ("income-tax-calculator.html", "tw-income-tax", [
        shadow(300, G, 140), p(doc(150, 190, accent=C["vio"]), 290, 300, 1, -4), p(phone(100, 180), 470, 300, 1, 8),
        p(magnifier(44), 560, 220), p(coin(22), 650, 340)], 1),
    ("estate-gift-tax-calculator.html", "tw-estate-gift", [
        shadow(290, G, 130), p(house(170, C["ind2"]), 260, G), p(gift(110, C["vio2"], C["gold"]), 470, G - 50),
        p(scroll_diploma(150), 610, 250, 1, -10)], 3),
    ("dividend-tax-calculator.html", "tw-dividend-tax", [
        shadow(300, G, 130), p(chart_card(200, 140, "bars"), 290, 290), p(scales(180, -10, 130), 540, G), p(coin(18), 490, 250), p(coin(14), 590, 262)], 0),
    ("house-land-tax-calculator.html", "tw-house-land-tax", [
        shadow(300, G, 130), p(building(120, 230, C["ind2"], seed=3), 270, G), p(house(130, C["vio2"]), 420, G),
        p(hourglass(120), 600, 320)], 6),
    ("business-tax-vat-calculator.html", "tw-business-tax", [
        shadow(300, G, 130), p(cash_register(200), 300, G), p(receipt(100, 150), 520, 300, 1, 9), p(tag(100, 64, C["vio2"]), 640, 210, .9, -18)], 2),
    # ---------------------------------------------------------------- 政府補助・津貼
    ("benefits/", "tw-benefits", [
        shadow(300, G, 140), p(family(), 280, G), p(shield(140, C["ind2"]), 470, 310), shadow(470, G, 50), p(heart(30, C["pink"]), 600, 220),
        p(envelope(110, 72, C["paper"]), 620, 330, 1, 6)], 1),
    ("parental-leave-allowance-calculator.html", "tw-parental-leave", [
        shadow(290, G, 120), p(stroller(200), 290, G), p(calendar(120, 120, mark=(1, 1), marks2=((1, 2), (2, 1)), band=C["vio2"]), 510, 290, 1, 6),
        p(coin(20), 640, 340), p(heart(28, C["pink"]), 630, 210)], 7),
    ("unemployment-benefit-calculator.html", "tw-unemployment", [
        shadow(300, G, 130), p(umbrella(110, C["vio2"]), 300, 230), p(briefcase(150, 104, C["ind2"]), 300, 340), p(cloud(130), 520, 160),
        p(coin_stack(3), 600, G)], 4),
    # ---------------------------------------------------------------- 房貸・買房
    ("mortgage-calculator.html", "tw-mortgage", [
        shadow(300, G, 140), p(tower(250), 230, G), p(house(150, C["vio2"]), 410, G), p(calendar(110, 110, mark=(2, 2), band=C["ind"]), 600, 290, 1, 8)], 5),
    ("deed-tax-calculator.html", "tw-deed-tax", [
        shadow(300, G, 130), p(doc(150, 190, accent=C["coral"]), 300, 300, 1, -6), p(seal(30), 340, 360), p(house(120, C["ind2"]), 520, G),
        p(coin(20), 640, 330)], 0),
    ("money/down-payment-calculator.html", "tw-down-payment", [
        shadow(300, G, 130), p(piggy(190, C["lav"]), 300, 330), p(pie(70, (.3, .7), [C["coral"], C["ind2"]]), 520, 300), shadow(520, G, 60),
        p(house(90, C["vio2"]), 650, G)], 3),
    ("home/square-footage-calculator.html", "tw-ping", [
        shadow(300, G, 140), p(map_card(260, 170), 300, 300, 1, -4), p(triangle_ruler(140), 520, 330, 1, 0), p(pencil(150), 620, 250, 1, 60)], 6),
    # ---------------------------------------------------------------- 退休・存錢
    ("labor-pension-calculator.html", "tw-labor-pension", [
        shadow(300, G, 140), p(shield(150, C["ind2"]), 260, 300), shadow(260, G, 60), p(coin_stack(5), 420, G), p(hourglass(130), 560, 320),
        p(sun(36), 660, 170)], 2),
    ("labor-pension/labor-pension-account-projection.html", "tw-labor-pension-account", [
        shadow(300, G, 140), p(bank(190), 290, G), p(snowball_curve(240, 150), 520, 320), p(coin(18), 640, 230)], 1),
    ("labor-pension/less-than-15-years-lump-sum.html", "tw-lump-sum", [
        shadow(300, G, 130), p(calendar(150, 150, mark=(3, 2), band=C["vio"]), 270, 300, 1, -5), p(envelope(160, 104, C["lav2"], open_=True), 470, 320),
        p(coin_stack(4), 630, G)], 7),
    ("labor-pension/labor-insurance-pension-formula.html", "tw-pension-formula", [
        shadow(300, G, 130), p(clipboard(160, 210), 290, 300, 1, -4), p(scales(170, 8, 120), 500, G), p(coin(16), 450, 268), p(coin(20), 560, 255),
        p(bulb(110), 650, 280)], 5),
    ("retirement-savings-calculator.html", "tw-retirement-gap", [
        shadow(300, G, 130), p(beach_chair(), 280, G), p(parasol(110), 250, 250), p(jar(140, C["gold3"], .45), 500, G), p(coin(18), 620, 300)], 3),
    ("savings-goal-calculator.html", "tw-savings-goal", [
        shadow(300, G, 120), p(peaks(260, 150), 300, G), p(pin(70, C["coral"]), 325, 210), p(piggy(130, C["vio2"]), 540, 340)], 4),
    ("compound-interest-calculator.html", "tw-compound", [
        shadow(320, G, 150), p(coin_tree(220), 300, G), p(snowball_curve(200, 130), 530, 330)], 0),
    ("emergency-fund-calculator.html", "tw-emergency", [
        shadow(300, G, 120), p(lifebuoy(80), 290, 300), p(jar(140, C["gold3"], .7), 470, G), p(umbrella(70, C["ind2"]), 620, 270)], 6),
    # ---------------------------------------------------------------- 貸款・預算
    ("loan-calculator.html", "tw-loan", [
        shadow(300, G, 130), p(bank(170), 270, G), p(chain(4, C["lav"]), 450, 300), p(calendar(110, 110, mark=(0, 3), band=C["ind2"]), 610, 290, 1, 6)], 2),
    ("loan-amortization-calculator.html", "tw-personal-loan", [
        shadow(300, G, 140), p(stairs(5, 230, 150, C["vio2"], down=True), 300, G), p(credit_card(150, 96), 540, 300, 1, -10), p(coin(18), 640, 230)], 1),
    ("50-30-20-budget-calculator.html", "tw-budget-503020", [
        shadow(300, G, 120), p(pie(100, (.5, .3, .2)), 290, 290), p(jar(110, C["ind2"], .5), 480, G), p(jar(110, C["vio2"], .3), 560, G), p(jar(110, C["gold3"], .2), 640, G)], 7),
    ("inflation-calculator.html", "tw-inflation", [
        shadow(300, G, 130), p(bubble_tea(180, C["pink"]), 280, 330), p(balloon(50, C["vio2"]), 450, 170), p(arrow(110, C["coral"], -50), 480, 300),
        p(tag(110, 70, C["ind2"]), 620, 300, 1, 12)], 3),
    # ---------------------------------------------------------------- 汽機車・油錢
    ("vehicle-license-tax-calculator.html", "tw-license-tax", [
        shadow(300, G, 150), p(car(240, C["ind2"]), 300, G - 20), p(doc(100, 130, accent=C["vio"]), 540, 300, 1, 8), p(seal(22), 560, 340)], 5),
    ("fuel-cost-calculator.html", "tw-fuel-cost", [
        shadow(300, G, 140), p(scooter(230), 300, G - 30), p(fuel_pump(170), 540, G), p(droplet(22, C["vio2"]), 630, 200)], 0),
    # ---------------------------------------------------------------- 生活工具
    ("travel-budget-calculator.html", "tw-travel", [
        shadow(300, G, 130), p(suitcase(130, 160), 270, 320), p(plane(1.0), 470, 170), p(bubble_tea(130), 470, 340), p(map_card(150, 100), 620, 320, 1, 8)], 4),
    ("electricity-cost-calculator.html", "tw-electricity", [
        shadow(300, G, 130), p(washing_machine(150), 280, 330), p(bulb(150), 470, 280), p(plug(110), 600, 330, 1, -20), p(bolt(70), 650, 200)], 2),
    ("date-calculator.html", "tw-date", [
        shadow(300, G, 120), p(calendar(150, 150, mark=(0, 1), band=C["ind2"]), 260, 300, 1, -6), p(arrow(120, C["vio2"], 0), 410, 300),
        p(calendar(150, 150, mark=(3, 2), band=C["vio2"]), 560, 300, 1, 6)], 6),
    ("age-calculator.html", "tw-age", [
        shadow(300, G, 120), p(gift(110, C["pink"], C["ind2"]), 280, G - 55), p(balloon(46, C["vio2"]), 400, 190), p(balloon(40, C["sky"]), 450, 160),
        p(hourglass(130), 590, 320)], 7),
    # ---------------------------------------------------------------- 學測・升學
    ("gsat-percentile-calculator.html", "tw-gsat-percentile", [
        shadow(300, G, 130), p(answer_card(170, 210), 280, 300, 1, -5), p(bars([50, 80, 120, 90]), 440, G), p(grad_cap(150), 650, 230, 1, 8)], 1),
    ("gsat-weighted-score-calculator.html", "tw-gsat-weighted", [
        shadow(300, G, 130), p(scales(220, -6, 150), 300, G), p(books(100), 220, 255, .9), p(exam_sheet(80, 105), 380, 245, .9, 6),
        p(grad_cap(120), 600, 300, 1, -6)], 3),
    ("gsat-15-to-60-level-conversion.html", "tw-gsat-15-60", [
        shadow(300, G, 130), p(meter(80), 280, 330), p(arrow(110, C["vio2"], 0), 420, 300), p(stairs(4, 170, 140, C["ind2"], down=False), 560, G)], 5),
    ("advanced-subject-test-weighted-score-calculator.html", "tw-advanced-test", [
        shadow(300, G, 130), p(exam_sheet(150, 195), 270, 300, 1, -6), p(pencil(170), 400, 300, 1, 35), p(mountain_flag(200), 580, G)], 0),
    # ---------------------------------------------------------------- 健康·임신·수학
    ("bmi-calculator.html", "tw-bmi", [
        shadow(300, G, 120), p(person(170, C["ind2"]), 280, G), p(meter(70), 450, 310), p(heart(34, C["pink"]), 590, 230), p(pulse_line(160), 600, 330)], 2),
    ("pregnancy-due-date-calculator.html", "tw-due-date", [
        shadow(300, G, 120), p(calendar(160, 160, mark=(2, 1), band=C["pink"]), 270, 300, 1, -5), p(moon(36), 440, 180), p(flower(40, C["pink"]), 480, 330),
        p(heart(30, C["coral"]), 620, 280)], 6),
    ("ovulation-calculator.html", "tw-ovulation", [
        shadow(300, G, 120), p(cycle_ring(110), 300, 280), p(flower(46, C["lilac"]), 520, 320), p(calendar(100, 100, mark=(1, 2), band=C["vio2"]), 640, 250, 1, 8)], 4),
    ("percentage-calculator.html", "tw-percentage", [
        shadow(300, G, 120), p(pie(90, (.25, .75), [C["coral"], C["lav"]]), 280, 290), p(calculator(120, 160), 480, 310, 1, 6), p(tag(100, 64, C["vio2"]), 630, 230, 1, -14)], 1),
    ("root-exponent-calculator.html", "tw-root-exponent", [
        shadow(300, G, 120), p(word_blocks(220, 150), 300, 300), p(stairs(3, 140, 120, C["vio2"], down=False), 560, G), p(sparkle(0, 0, 18, C["gold3"]), 620, 200)], 7),
    ("calculator.html", "tw-calculator", [
        shadow(300, G, 120), p(calculator(150, 200), 300, 300, 1, -6), p(phone(100, 180), 480, 300, 1, 6), p(bubble_tea(120, C["lav"]), 630, 330)], 3),
]

SCENES = [("/tw/" + url, key, u(key, parts, bg=bg)) for url, key, parts, bg in S]
