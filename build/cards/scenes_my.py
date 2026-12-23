"""말레이시아(/my/) 계산기 카드 그림 (2026-12-23) — scenes_intl.py 와 같은 규칙: 글자·숫자·얼굴 없음, 남보라·보라 계열, 갈색·초록 없음, 장면마다 다르게.
python3 /tmp/my_work/render_my.py (card_images.json 은 다른 나라 담당도 쓰므로 쓰기 직전에 다시 읽어 합침)
돼지 저금통은 쓰지 않음(무슬림이 많은 나라 — 병 모양 저금통으로 대신). 말레이시아다운 새 소품(이 파일 안에만): 쌍둥이 빌딩(쿠알라룸푸르 하늘다리 빌딩 윤곽), 와우 연(초승달 모양 전통 연), 히비스커스(국화 bunga raya, 꽃잎만),
세뱃돈 봉투(sampul duit raya — 초승달 무늬). 르바란 꾸러미(ketupat)·초승달·오토바이는 인도네시아 파일(scenes_id.py)의 것을 그대로 씀."""
from lib import *
from scenes_br import key_icon
from scenes_intl import seal, basket, apartment, cash_register, stroller
from scenes_id import ketupat, crescent, motor

SHEET = "/home/claude/redesign_shots/cards_sheet_my.png"
COLS = 6
p = place
G = 392


def u(key, parts, **kw):
    return lambda: scene(key, parts, **kw)


def twin_towers(h=300, col=None):  # 쌍둥이 빌딩 — 위로 갈수록 좁아지는 두 탑 + 가운데 하늘다리, 창문 줄
    col = col or C["ind"]
    w = h * .2
    s = []
    for cx in (-w * .78, w * .78):
        s.append(f'<path d="M{cx - w / 2:.0f} 0V{-h * .62:.0f}l{w * .12:.0f} {-h * .12:.0f}l{w * .12:.0f} {-h * .08:.0f}h{w * .52:.0f}l{w * .12:.0f} {h * .08:.0f}l{w * .12:.0f} {h * .12:.0f}V0z" fill="{col}"/>')
        s.append(f'<path d="M{cx:.0f} {-h * .82:.0f}V{-h:.0f}" stroke="{C["ink2"]}" stroke-width="6" stroke-linecap="round"/>')
        for i in range(7):
            y = -h * .08 - i * h * .075
            s.append(f'<rect x="{cx - w * .3:.0f}" y="{y - 6:.0f}" width="{w * .6:.0f}" height="6" rx="3" fill="{C["lav2"] if i % 2 else C["gold3"]}" opacity=".9"/>')
    s.append(f'<rect x="{-w * .3:.0f}" y="{-h * .5:.0f}" width="{w * .6:.0f}" height="{h * .045:.0f}" rx="4" fill="{C["vio2"]}"/>')
    s.append(f'<path d="M{-w * .28:.0f} {-h * .455:.0f}L0 {-h * .36:.0f}L{w * .28:.0f} {-h * .455:.0f}" stroke="{C["vio2"]}" stroke-width="6" fill="none"/>')
    return "".join(s)


def wau(s=170, col=None):  # 와우 연 — 초승달 꼬리 + 둥근 몸통 + 날개, 무늬는 원과 선만
    col = col or C["vio2"]
    return (f'<path d="M0 {-s * .5:.0f}C{s * .55:.0f} {-s * .45:.0f} {s * .6:.0f} {-s * .05:.0f} 0 0C{-s * .6:.0f} {-s * .05:.0f} {-s * .55:.0f} {-s * .45:.0f} 0 {-s * .5:.0f}z" fill="{col}"/>'
            f'<path d="M0 0C{s * .3:.0f} {s * .02:.0f} {s * .32:.0f} {s * .2:.0f} 0 {s * .2:.0f}C{-s * .32:.0f} {s * .2:.0f} {-s * .3:.0f} {s * .02:.0f} 0 0z" fill="{C["ind2"]}"/>'
            f'<path d="M{-s * .45:.0f} {s * .42:.0f}Q0 {s * .12:.0f} {s * .45:.0f} {s * .42:.0f}Q0 {s * .26:.0f} {-s * .45:.0f} {s * .42:.0f}z" fill="{C["coral"]}"/>'
            f'<circle cy="{-s * .22:.0f}" r="{s * .1:.0f}" fill="{C["gold3"]}"/><circle cy="{-s * .22:.0f}" r="{s * .045:.0f}" fill="{C["coral2"]}"/>'
            f'<path d="M0 {-s * .55:.0f}V{s * .42:.0f}" stroke="{C["ink"]}" stroke-width="4"/>'
            f'<path d="M0 {s * .42:.0f}q{s * .2:.0f} {s * .2:.0f} {s * .05:.0f} {s * .4:.0f}t{s * .1:.0f} {s * .35:.0f}" stroke="{C["lav"]}" stroke-width="3" fill="none"/>')


def hibiscus(r=50, col=None):  # 히비스커스(bunga raya) — 꽃잎 다섯 장 + 꽃술, 잎 없음(초록 금지)
    col = col or C["coral2"]
    s = []
    for i in range(5):
        s.append(f'<ellipse cx="0" cy="{-r * .52:.0f}" rx="{r * .42:.0f}" ry="{r * .55:.0f}" fill="{col}" transform="rotate({i * 72})"/>')
    s.append(f'<circle r="{r * .28:.0f}" fill="{C["pink"]}"/>')
    s.append(f'<path d="M0 0l{r * .55:.0f} {-r * .55:.0f}" stroke="{C["gold"]}" stroke-width="5" stroke-linecap="round"/><circle cx="{r * .58:.0f}" cy="{-r * .58:.0f}" r="7" fill="{C["gold"]}"/>')
    return "".join(s)


def sampul(w=120, h=170, col=None):  # 세뱃돈 봉투(sampul duit raya) — 세로 봉투 + 초승달·별 무늬
    col = col or C["vio2"]
    return (f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="10" fill="{col}"/>'
            f'<path d="M{-w / 2} {-h / 2 + 10}a10 10 0 0 1 10 -10h{w - 20}a10 10 0 0 1 10 10v{h * .12:.0f}L0 {-h * .12:.0f}L{-w / 2} {-h / 2 + h * .12 + 10:.0f}z" fill="{C["ind"]}"/>'
            f'<g transform="translate(0 {h * .16:.0f})">{crescent(w * .22, C["gold3"]).replace(C["pale"], col)}</g>'
            + p(star(w * .08, C["gold3"]), w * .2, h * .06))


SCENES = [
    # ---------------------------------------------------------------- cukai & SST
    ("/my/kalkulator-cukai-pendapatan.html", "my-cukai-pendapatan", u("my-cukai-pendapatan", [
        shadow(300, G, 150), p(twin_towers(280, C["ind"]), 250, G), p(receipt(120, 180), 430, 310, 1, -6), shadow(430, G, 50),
        p(wallet(140, 96, C["vio2"]), 600, 340, 1, 6), p(coin(22), 620, 250)], bg=0)),
    ("/my/kalkulator-sst.html", "my-sst", u("my-sst", [
        shadow(300, G, 140), p(cash_register(220), 290, G), p(tag(130, 80, C["vio2"]), 490, 230, 1, -14), p(pie(64, (.9, .1), (C["ind2"], C["coral"])), 620, 300),
        shadow(620, G, 45)], bg=4)),
    # ---------------------------------------------------------------- gaji & pekerjaan
    ("/my/kalkulator-gaji-minimum.html", "my-gaji-minimum", u("my-gaji-minimum", [
        shadow(300, G, 130), p(banknote(170, 86, C["ind2"]), 270, 320, 1, -6), p(banknote(170, 86, C["vio2"]), 300, 290, 1, 4),
        p(arrow(120, C["ind"], -70, 18), 470, 250), p(calendar(130, 130, mark=(0, 0), band=C["coral"]), 610, 300, 1, 6), shadow(610, G, 55)], bg=3)),
    ("/my/kalkulator-kerja-lebih-masa.html", "my-kerja-lebih-masa", u("my-kerja-lebih-masa", [
        shadow(300, G, 140), p(building(100, 210, C["ind2"], seed=7), 230, G), p(building(80, 160, C["vio"], seed=3), 320, G),
        p(moon(36, C["gold3"]), 300, 110), p(clock(70, hands=(150, 40)), 500, 290), shadow(500, G, 50), p(coin_stack(5), 640, G)], bg=7)),
    ("/my/kalkulator-faedah-penamatan.html", "my-faedah-penamatan", u("my-faedah-penamatan", [
        shadow(290, G, 120), p(briefcase(170, 120, C["ind"]), 280, G - 6), p(envelope(140, 92, C["paper"], open_=True), 460, 300, 1, -8),
        p(banknote(110, 56, C["vio2"]), 470, 250, 1, -14), p(calendar(110, 110, mark=(3, 2), band=C["ind2"]), 630, 300, 1, 8), shadow(630, G, 45)], bg=5)),
    ("/my/money/kalkulator-pendapatan-tahunan.html", "my-pendapatan-tahunan", u("my-pendapatan-tahunan", [
        shadow(300, G, 140), p(calendar(150, 150, mark=(0, 0), marks2=((0, 1), (0, 2), (0, 3), (1, 0), (1, 1)), band=C["vio2"]), 270, 300, 1, -4),
        shadow(270, G, 60), p(chart_card(180, 130, "bars", "up", C["lav"]), 480, 290, 1, 4), shadow(480, G, 60), p(coin_stack(6), 640, G)], bg=1)),
    # ---------------------------------------------------------------- KWSP & bantuan
    ("/my/kalkulator-caruman-kwsp.html", "my-caruman-kwsp", u("my-caruman-kwsp", [
        shadow(300, G, 130), p(jar(200, C["ind2"], .6), 270, G), p(coin(20), 250, 150), p(coin(20), 290, 120),
        p(shield(150, C["vio2"]), 470, 300), shadow(470, G, 50), p(beach_chair(), 630, G - 30, .7)], bg=2)),
    ("/my/bantuan/", "my-bantuan", u("my-bantuan", [
        shadow(300, G, 130), p(family(), 280, G), p(hibiscus(44), 450, 200), p(box(140, C["lav"]), 470, G), p(heart(28, C["coral"]), 470, 285),
        p(doc(110, 140, accent=C["ind2"], check=True), 630, 320, 1, 8), shadow(630, G, 45)], bg=6)),
    # ---------------------------------------------------------------- rumah & sewa
    ("/my/kalkulator-sewa-atau-beli.html", "my-sewa-atau-beli", u("my-sewa-atau-beli", [
        shadow(400, G, 200), p(apartment(140, 220), 210, G), p(scales(230, 0, 150), 400, G), p(house(170, roof=C["vio"]), 600, G)], bg=0)),
    ("/my/money/kalkulator-deposit-rumah.html", "my-deposit-rumah", u("my-deposit-rumah", [
        shadow(290, G, 120), p(house(190, roof=C["ind2"]), 270, G), p(pie(76, (.1, .9), (C["coral"], C["lav2"])), 460, 260), shadow(460, G, 40),
        p(jar(150, C["vio2"], .3), 630, G), p(key_icon(), 540, 170, .8, 20)], bg=3)),
    ("/my/money/harga-per-kaki-persegi.html", "my-harga-kaki-persegi", u("my-harga-kaki-persegi", [
        shadow(300, G, 140), p(apartment(150, 240), 240, G), p(triangle_ruler(150), 430, 320, 1, -10), p(tag(120, 76, C["coral"]), 600, 240, 1, 12),
        p(coin(22), 640, 330)], bg=5)),
    ("/my/money/kalkulator-bahagi-sewa.html", "my-bahagi-sewa", u("my-bahagi-sewa", [
        shadow(320, G, 160), p(house(200, roof=C["vio2"]), 290, G), p(person(110, C["ind2"]), 470, G), p(person(96, C["sky2"]), 540, G),
        p(person(104, C["vio"]), 610, G), p(key_icon(), 640, 180, .8, 20)], bg=1)),
    # ---------------------------------------------------------------- simpanan & persaraan
    ("/my/kalkulator-faedah-kompaun.html", "my-faedah-kompaun", u("my-faedah-kompaun", [
        shadow(300, G, 140), p(snowball_curve(300, 190), 310, 300), p(jar(150, C["ind2"], .7), 590, G), p(star(16, C["gold3"]), 650, 170)], bg=6)),
    ("/my/kalkulator-dana-kecemasan.html", "my-dana-kecemasan", u("my-dana-kecemasan", [
        shadow(300, G, 120), p(umbrella(130, C["vio2"]), 290, 250), p(coin_stack(4), 290, G), p(lifebuoy(64), 490, 300), shadow(490, G, 45),
        p(cloud(130, C["lav"]), 620, 160), p(droplet(18, C["sky2"]), 600, 240), p(droplet(14, C["sky2"]), 650, 270)], bg=4)),
    ("/my/kalkulator-sasaran-simpanan.html", "my-sasaran-simpanan", u("my-sasaran-simpanan", [
        shadow(320, G, 150), p(mountain_flag(280), 300, G), p(jar(140, C["vio2"], .7), 520, G), p(coin(20), 600, 230), p(coin(16), 640, 270)], bg=2)),
    ("/my/kalkulator-simpanan-persaraan.html", "my-simpanan-persaraan", u("my-simpanan-persaraan", [
        shadow(300, G, 140), p(parasol(130), 250, 250, .9), p(beach_chair(), 250, G - 20, .9), p(coin_stack(7), 430, G), p(coin_stack(9), 500, G),
        p(hourglass(120, C["lav"]), 640, 310), shadow(640, G, 45)], bg=7)),
    ("/my/kalkulator-inflasi.html", "my-inflasi", u("my-inflasi", [
        shadow(300, G, 130), p(basket(200), 290, G), p(arrow(130, C["coral2"], -55, 18), 470, 240), p(balloon(40, C["vio2"]), 560, 150),
        p(tag(100, 64, C["ind2"]), 640, 300, 1, 14)], bg=0)),
    ("/my/money/kalkulator-dana-persaraan.html", "my-dana-persaraan", u("my-dana-persaraan", [
        shadow(300, G, 130), p(coin_tree(240), 270, G), p(sun(44), 470, 140), p(calendar(130, 130, mark=(3, 5), band=C["vio"]), 560, 300, 1, -6),
        shadow(560, G, 55)], bg=5)),
    # ---------------------------------------------------------------- pinjaman & bajet
    ("/my/kalkulator-pinjaman.html", "my-pinjaman", u("my-pinjaman", [
        shadow(300, G, 140), p(bank(210), 280, G), p(stairs(5, 170, 120, C["lav"], down=True), 480, G), p(credit_card(130, 84, C["vio2"]), 630, 260, 1, 12)], bg=1)),
    ("/my/kalkulator-bayar-hutang.html", "my-bayar-hutang", u("my-bayar-hutang", [
        shadow(300, G, 120), p(chain(4, C["ind2"]), 290, 300), p(scissors(1.2), 430, 240, 1, -20), p(calendar(120, 120, mark=(2, 4), band=C["coral"]), 600, 300, 1, 6),
        shadow(600, G, 50)], bg=3)),
    ("/my/kalkulator-bajet-50-30-20.html", "my-bajet-50-30-20", u("my-bajet-50-30-20", [
        shadow(300, G, 140), p(wallet(180, 124, C["ind"]), 270, 330, 1, -4), p(pie(84, (.5, .3, .2), (C["vio2"], C["sky2"], C["coral"])), 470, 260),
        shadow(470, G, 45), p(envelope(110, 72, C["lav2"]), 620, 300, 1, 8), p(envelope(110, 72, C["pink"]), 640, 350, 1, -6)], bg=6)),
    ("/my/money/kalkulator-bajet-kahwin.html", "my-bajet-kahwin", u("my-bajet-kahwin", [
        shadow(300, G, 130), p(ring(56), 250, 300), p(ring(46), 310, 320), p(hibiscus(50, C["pink"]), 450, 230), p(sampul(110, 150, C["vio2"]), 600, 320, 1, 6),
        shadow(600, G, 50)], bg=7)),
    ("/my/money/kalkulator-konsolidasi-hutang.html", "my-konsolidasi-hutang", u("my-konsolidasi-hutang", [
        shadow(300, G, 140), p(credit_card(130, 84, C["coral"]), 230, 260, 1, -14), p(credit_card(130, 84, C["sky2"]), 250, 310, 1, 4),
        p(credit_card(130, 84, C["lav"]), 270, 360, 1, -4), p(arrow(110, C["ind"], 0, 16), 420, 300), p(doc(130, 170, accent=C["vio2"], check=True), 590, 310, 1, 4),
        shadow(590, G, 55)], bg=2)),
    # ---------------------------------------------------------------- kereta & minyak
    ("/my/kalkulator-cukai-jalan.html", "my-cukai-jalan", u("my-cukai-jalan", [
        p(road(700), 400, G - 6), shadow(300, G, 130), p(car(250, C["ind2"]), 300, G - 8), p(doc(110, 140, accent=C["vio2"], check=True), 520, 300, 1, -6),
        p(seal(28), 650, 230)], bg=4, ground=False)),
    ("/my/kalkulator-kos-bahan-api.html", "my-kos-bahan-api", u("my-kos-bahan-api", [
        shadow(250, G, 90), p(fuel_pump(210), 230, G), p(car(220, C["vio2"]), 450, G - 6), p(person(80, C["ind2"]), 620, G), p(person(70, C["sky2"]), 670, G),
        p(coin(20), 640, 220)], bg=0)),
    ("/my/home/kira-penggunaan-minyak.html", "my-penggunaan-minyak", u("my-penggunaan-minyak", [
        p(road(700), 400, G - 6), p(motor(220, C["ind2"]), 280, G - 8), p(meter(70), 480, 280), p(droplet(26, C["sky2"]), 610, 260), p(droplet(18, C["sky"]), 650, 310)],
        bg=6, ground=False)),
    # ---------------------------------------------------------------- alat harian
    ("/my/berapa-hari-lagi-krismas.html", "my-krismas", u("my-krismas", [
        shadow(290, G, 110), p(xmas_tree(240), 280, G), p(gift(100, C["coral"], C["lav2"]), 430, G - 4), p(calendar(130, 130, mark=(3, 3), band=C["vio2"]), 590, 290, 1, 6),
        shadow(590, G, 55), p(star(14, C["white"]), 650, 150)], bg=5)),
    ("/my/kalkulator-bajet-percutian.html", "my-bajet-percutian", u("my-bajet-percutian", [
        shadow(300, G, 130), p(suitcase(140, 170, C["vio2"]), 260, G - 6), p(wau(150), 440, 230, 1, -8), p(plane(.8, C["lav"]), 640, 120), p(wallet(120, 84, C["ind"]), 620, 330, 1, 8)],
        bg=1)),
    ("/my/kira-umur.html", "my-kira-umur", u("my-kira-umur", [
        shadow(300, G, 120), p(balloon(46, C["coral"]), 240, 170), p(balloon(40, C["sky2"]), 300, 200), p(gift(120, C["vio2"], C["gold3"]), 280, G - 4),
        p(calendar(140, 140, mark=(1, 4), band=C["ind"]), 500, 300, 1, -5), shadow(500, G, 55), p(hourglass(110, C["lav"]), 650, 310)], bg=2)),
    ("/my/kira-hari-antara-tarikh.html", "my-beza-tarikh", u("my-beza-tarikh", [
        shadow(400, G, 210), p(calendar(140, 140, mark=(0, 1), band=C["ind2"]), 240, 290, 1, -6), p(arrow(140, C["vio"], 0, 16), 400, 300),
        p(calendar(140, 140, mark=(3, 5), band=C["coral"]), 560, 290, 1, 6)], bg=7)),
    # ---------------------------------------------------------------- peperiksaan & gred
    ("/my/home/kalkulator-gred.html", "my-gred", u("my-gred", [
        shadow(300, G, 130), p(books(200), 270, G), p(clipboard(150, 200), 470, 300, 1, 4), shadow(470, G, 55), p(star(24, C["gold3"]), 620, 200),
        p(pencil(160, C["vio2"]), 620, 320, 1, -35)], bg=0)),
    ("/my/home/kalkulator-gred-akhir.html", "my-gred-akhir", u("my-gred-akhir", [
        shadow(300, G, 140), p(stairs(5, 220, 160, C["ind2"], down=False), 300, G), p(grad_cap(140), 400, 170, .9, 8), p(exam_sheet(130, 170), 600, 310, 1, 6),
        shadow(600, G, 50)], bg=4)),
    ("/my/home/kalkulator-markah-ujian.html", "my-markah-ujian", u("my-markah-ujian", [
        shadow(300, G, 130), p(answer_card(170, 210, 7), 280, 300, 1, -4), shadow(280, G, 70), p(magnifier(54), 450, 250, 1, -20), p(target(70), 610, 290), shadow(610, G, 45)],
        bg=6)),
    # ---------------------------------------------------------------- kesihatan & kehamilan
    ("/my/kalkulator-bmi.html", "my-bmi", u("my-bmi", [
        shadow(300, G, 120), p(person(160, C["vio2"]), 260, G), p(scales(200, -6, 140), 460, G, .9), p(pulse_line(160, C["coral2"]), 640, 170)], bg=3)),
    ("/my/kira-tarikh-bersalin.html", "my-tarikh-bersalin", u("my-tarikh-bersalin", [
        shadow(300, G, 130), p(stroller(190), 270, G), p(calendar(150, 150, mark=(2, 5), band=C["pink"]), 480, 290, 1, 4), shadow(480, G, 60),
        p(heart(30, C["pink"]), 630, 220), p(moon(28, C["gold3"]), 650, 120)], bg=1)),
    ("/my/kalkulator-ovulasi.html", "my-ovulasi", u("my-ovulasi", [
        shadow(320, G, 140), p(cycle_ring(110), 300, 260), p(hibiscus(46), 300, 260), p(calendar(120, 120, mark=(1, 3), marks2=((1, 4),), band=C["coral"]), 560, 300, 1, -6),
        shadow(560, G, 50)], bg=5)),
    # ---------------------------------------------------------------- saham & pelaburan
    ("/my/money/kalkulator-hasil-dividen.html", "my-hasil-dividen", u("my-hasil-dividen", [
        shadow(300, G, 140), p(chart_card(220, 150, "line", "up", C["ind2"]), 280, 290, 1, -4), shadow(280, G, 90), p(coin_stack(3), 470, G),
        p(coin(18), 470, 240), p(coin(14), 500, 210), p(twin_towers(200, C["vio"]), 620, G)], bg=2)),
]
