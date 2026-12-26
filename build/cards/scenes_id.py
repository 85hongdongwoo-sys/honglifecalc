"""인도네시아(/id/) 계산기 카드 그림 (2026-12-23) — scenes_intl.py 와 같은 규칙: 글자·숫자·얼굴 없음, 남보라·보라 계열, 갈색·초록 없음, 장면마다 다르게.
python3 /tmp/id_work/render_id.py (card_images.json 은 다른 나라 담당도 쓰므로 쓰기 직전에 다시 읽어 합침)"""
from lib import *
from scenes_br import key_icon
from scenes_intl import laptop, seal, cup, basket, apartment, rocket, stroller, cash_register, truck, pill

SHEET = "/home/claude/redesign_shots/cards_sheet_id.png"
COLS = 6
p = place
G = 392


def u(key, parts, **kw):
    return lambda: scene(key, parts, **kw)


def crescent(r=46, col=None):  # 초승달 (라마단·르바란)
    col = col or C["gold3"]
    return f'<circle r="{r}" fill="{col}"/><circle cx="{r * .42:.0f}" cy="{-r * .22:.0f}" r="{r * .86:.0f}" fill="{C["pale"]}"/>'


def ketupat(s=90, col=None):  # 마름모꼴 꾸러미 (르바란 상징) — 엮은 무늬만, 남보라 계열
    col = col or C["vio2"]
    h = s / 2
    return (f'<path d="M0 {-h}L{h} 0L0 {h}L{-h} 0z" fill="{col}"/>'
            f'<path d="M{-h / 2} {-h / 2}L{h / 2} {h / 2}M{h / 2} {-h / 2}L{-h / 2} {h / 2}M0 {-h}V{h}M{-h} 0H{h}" stroke="{C["lav2"]}" stroke-width="6" opacity=".8"/>'
            f'<path d="M0 {-h}q-10 -26 6 -40M0 {-h}q14 -20 30 -22" stroke="{C["ind"]}" stroke-width="6" fill="none" stroke-linecap="round"/>')


def motor(w=200, col=None):  # 오토바이 (인도네시아 대표 탈것)
    col = col or C["ind2"]
    return (f'<circle cx="{-w * .32:.0f}" cy="-30" r="30" fill="{C["ink"]}"/><circle cx="{w * .32:.0f}" cy="-30" r="30" fill="{C["ink"]}"/>'
            f'<circle cx="{-w * .32:.0f}" cy="-30" r="11" fill="{C["lav2"]}"/><circle cx="{w * .32:.0f}" cy="-30" r="11" fill="{C["lav2"]}"/>'
            f'<path d="M{-w * .3:.0f} -46h{w * .38:.0f}l{w * .2:.0f} -40h{w * .12:.0f}l-{w * .06:.0f} 50h-{w * .64:.0f}z" fill="{col}"/>'
            f'<rect x="{-w * .3:.0f}" y="-92" width="{w * .3:.0f}" height="26" rx="12" fill="{C["vio"]}"/>'
            f'<path d="M{w * .26:.0f} -92l{w * .06:.0f} -30h{w * .08:.0f}" stroke="{C["ink2"]}" stroke-width="9" fill="none" stroke-linecap="round"/>')


def id_card(w=150, h=96, col=None):  # 사진 칸만 있는 증명 카드 (얼굴 없음)
    col = col or C["paper"]
    return (f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="12" fill="{col}"/>'
            f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="20" rx="10" fill="{C["ind2"]}"/>'
            f'<rect x="{-w / 2 + 14}" y="{-h / 2 + 30}" width="{w * .3:.0f}" height="{h * .5:.0f}" rx="6" fill="{C["sky"]}"/>'
            f'<rect x="{-w / 2 + w * .3 + 26:.0f}" y="{-h / 2 + 34}" width="{w * .45:.0f}" height="9" rx="4.5" fill="{C["lav"]}"/>'
            f'<rect x="{-w / 2 + w * .3 + 26:.0f}" y="{-h / 2 + 52}" width="{w * .32:.0f}" height="9" rx="4.5" fill="{C["lav"]}"/>')


def photo_frame(w=130, h=170, bg=None):  # 증명사진 틀 (배경색만, 얼굴 없음 — 어깨 윤곽)
    bg = bg or C["coral"]
    return (f'<rect x="{-w / 2 - 8}" y="{-h - 8}" width="{w + 16}" height="{h + 16}" rx="8" fill="{C["paper"]}"/>'
            f'<rect x="{-w / 2}" y="{-h}" width="{w}" height="{h}" rx="4" fill="{bg}"/>'
            f'<circle cx="0" cy="{-h * .62:.0f}" r="{w * .2:.0f}" fill="{C["ink2"]}"/>'
            f'<path d="M{-w * .38:.0f} 0q0 -{h * .34:.0f} {w * .38:.0f} -{h * .34:.0f}t{w * .38:.0f} {h * .34:.0f}z" fill="{C["ink2"]}"/>')


SCENES = [
    # ---------------------------------------------------------------- gaji & kerja
    ("/id/kalkulator-pph21.html", "id-pph21", u("id-pph21", [
        shadow(290, G, 120), p(receipt(130, 200), 270, 300, 1, -6), p(wallet(150, 104), 440, 340, 1, 6), p(banknote(120, 60, C["ind2"]), 440, 270, 1, -10),
        p(scales(170, -8, 120), 630, G, .9)], bg=0)),
    ("/id/gaji/", "id-gaji-table", u("id-gaji-table", [
        shadow(310, G, 150), p(banknote(160, 80, C["vio2"]), 250, 300, 1, -8), p(banknote(160, 80, C["ind2"]), 290, 275, 1, 5),
        p(chart_card(190, 140, "bars", "up", C["lav"]), 520, 285, 1, -3), shadow(520, G, 80), p(coin(22), 660, 230)], bg=3)),
    ("/id/kalkulator-lembur.html", "id-lembur", u("id-lembur", [
        shadow(290, G, 120), p(building(110, 230, C["ind"], seed=4), 250, G), p(moon(40, C["gold3"]), 380, 130), p(alarm_clock(62), 450, 300),
        p(coin_stack(4), 610, G), p(star(12, C["white"]), 170, 120)], bg=7)),
    ("/id/lembur/batas-jam-lembur-dan-hak-pekerja.html", "id-lembur-batas", u("id-lembur-batas", [
        shadow(300, G, 120), p(hourglass(170, C["ind2"]), 260, 300), p(warning(120, C["coral"]), 430, 300), p(shield(140, C["vio2"]), 600, 300), shadow(600, G, 55)], bg=1)),
    ("/id/lembur/cara-menghitung-upah-lembur-per-jam.html", "id-lembur-per-jam", u("id-lembur-per-jam", [
        shadow(290, G, 110), p(clock(90, hands=(-30, 90)), 280, 270), p(calculator(130, 175), 470, 310, 1, 6), shadow(470, G, 60), p(coin(22), 620, 300), p(coin(18), 660, 260)], bg=4)),
    ("/id/lembur/lembur-hari-libur-nasional.html", "id-lembur-libur", u("id-lembur-libur", [
        shadow(280, G, 100), p(calendar(170, 170, mark=(2, 5), marks2=((2, 6),), band=C["coral"]), 270, 290, 1, -5), shadow(270, G, 70),
        p(briefcase(150, 104, C["vio2"]), 480, G - 6), p(star(16, C["gold3"]), 620, 170), p(coin_stack(3), 640, G)], bg=6)),
    ("/id/lembur/lembur-umr-jakarta-2026.html", "id-lembur-ump", u("id-lembur-ump", [
        shadow(320, G, 170), p(building(90, 200, C["ind2"], seed=2), 220, G), p(building(110, 260, C["vio"], seed=6), 320, G), p(building(80, 170, C["lav"], seed=9), 420, G),
        p(time_clock(150), 600, G - 4)], bg=2)),
    ("/id/kalkulator-pesangon.html", "id-pesangon", u("id-pesangon", [
        shadow(290, G, 120), p(box(190, C["lav"]), 280, G), p(doc(120, 160, accent=C["coral"]), 470, 320, 1, -8), shadow(470, G, 50), p(envelope(140, 90, C["vio2"]), 620, 330, 1, 6)], bg=5)),
    ("/id/kalkulator-thr.html", "id-thr", u("id-thr", [
        shadow(290, G, 110), p(gift(150, C["vio2"], C["lav2"]), 280, G - 4), p(ketupat(110), 450, 260, 1, -10), p(crescent(40), 600, 150),
        p(envelope(130, 84, C["coral"]), 620, 330, 1, 8)], bg=0)),
    ("/id/kalkulator-gaji-korea.html", "id-gaji-korea", u("id-gaji-korea", [
        shadow(280, G, 100), p(suitcase(130, 160, C["ind2"]), 250, G - 6), p(plane(1.1, C["lav"]), 450, 160), p(hard_hat(150, C["vio2"]), 470, 330),
        p(coin_stack(5), 640, G)], bg=3)),
    # ---------------------------------------------------------------- pajak & zakat
    ("/id/kalkulator-ppn.html", "id-ppn", u("id-ppn", [
        shadow(300, G, 140), p(cash_register(230), 300, G), p(receipt(90, 140), 500, 300, 1, 8), p(tag(120, 76, C["coral"]), 630, 230, 1, -14)], bg=1)),
    ("/id/ppn/cara-menghitung-ppn-12-persen-dpp-nilai-lain.html", "id-ppn-dpp", u("id-ppn-dpp", [
        shadow(300, G, 120), p(pie(100, (.9, .1), (C["ind"], C["coral"])), 280, 260), p(calculator(120, 160), 470, 320, 1, -6), shadow(470, G, 55),
        p(doc(110, 140, accent=C["sky"]), 620, 320, 1, 8), shadow(620, G, 45)], bg=4)),
    ("/id/ppn/menghitung-ppn-dari-harga-termasuk-pajak.html", "id-ppn-inklusif", u("id-ppn-inklusif", [
        shadow(290, G, 120), p(basket(200), 290, G), p(tag(140, 86, C["vio2"]), 480, 220, 1, 12), p(magnifier(56), 620, 300, 1, -20)], bg=6)),
    ("/id/ppn/ppn-barang-mewah-12-persen.html", "id-ppn-mewah", u("id-ppn-mewah", [
        shadow(300, G, 120), p(crown(170), 280, 250), p(ring(48), 430, 330), p(tag(120, 76, C["coral"]), 580, 230, 1, -10), p(star(18, C["gold3"]), 650, 330)], bg=7)),
    ("/id/ppn/ppn-untuk-invoice-jasa-freelancer.html", "id-ppn-invoice", u("id-ppn-invoice", [
        shadow(300, G, 140), p(laptop(230), 300, G - 6), p(doc(120, 160, accent=C["ind2"], check=True), 510, 310, 1, 8), shadow(510, G, 50), p(coin(22), 640, 300)], bg=2)),
    ("/id/kalkulator-zakat.html", "id-zakat", u("id-zakat", [
        shadow(320, G, 150), p(scales(240, 6, 160), 320, G), p(coin_stack(3), 245, 255, .8), p(heart(30, C["pink"]), 395, 248), p(crescent(42), 600, 150),
        p(star(14, C["gold3"]), 660, 210)], bg=5)),
    # ---------------------------------------------------------------- BPJS & bantuan
    ("/id/kalkulator-jht-bpjs.html", "id-jht", u("id-jht", [
        shadow(300, G, 120), p(shield(200, C["ind"]), 280, 300), p(piggy(150, C["vio2"]), 480, 340), p(coin(22), 530, 240), p(coin(18), 570, 280),
        p(hourglass(120, C["lav"]), 660, 300)], bg=3)),
    ("/id/jht-bpjs/pajak-pencairan-jht.html", "id-jht-pajak", u("id-jht-pajak", [
        shadow(290, G, 120), p(jar(200, C["lav"], .65), 280, G), p(receipt(100, 150), 450, 300, 1, -8), p(scissors(1), 600, 240, 1, 25), p(coin(20), 640, 340)], bg=0)),
    ("/id/jht-bpjs/pencairan-jht-10-persen-30-persen.html", "id-jht-cair", u("id-jht-cair", [
        shadow(300, G, 120), p(pie(100, (.7, .2, .1), (C["ind2"], C["vio2"], C["coral"])), 280, 260), p(house(150, roof=C["vio"]), 470, G),
        p(coin_stack(3), 620, G)], bg=6)),
    ("/id/jht-bpjs/saldo-jht-gaji-5-juta.html", "id-jht-saldo", u("id-jht-saldo", [
        shadow(300, G, 130), p(coin_stack(3), 220, G), p(coin_stack(5), 290, G), p(coin_stack(7), 360, G), p(coin_stack(9), 430, G),
        p(shield(110, C["vio2"]), 600, 290), shadow(600, G, 45)], bg=1)),
    ("/id/jht-bpjs/simulasi-jht-sampai-usia-56.html", "id-jht-56", u("id-jht-56", [
        shadow(320, G, 160), p(snowball_curve(300, 190), 320, 300), p(beach_chair(), 600, G - 30, .9), p(sun(40), 640, 130)], bg=4)),
    ("/id/kalkulator-jkp-bpjs.html", "id-jkp", u("id-jkp", [
        shadow(290, G, 110), p(umbrella(120, C["ind2"]), 290, 260), p(briefcase(150, 104, C["lav"]), 290, G - 6), p(banknote(120, 60, C["vio2"]), 500, 300, 1, -10),
        p(calendar(110, 110, mark=(1, 3)), 630, 290, 1, 6), shadow(630, G, 50)], bg=7)),
    ("/id/kalkulator-cuti-melahirkan.html", "id-cuti-melahirkan", u("id-cuti-melahirkan", [
        shadow(290, G, 110), p(stroller(200), 290, G), p(heart(34, C["pink"]), 290, 150), p(calendar(130, 130, mark=(2, 2), marks2=((2, 3), (2, 4)), band=C["vio"]), 510, 300, 1, -6),
        shadow(510, G, 55), p(coin(22), 640, 250)], bg=2)),
    ("/id/benefits/", "id-bantuan", u("id-bantuan", [
        shadow(300, G, 130), p(family(), 290, G), p(box(130, C["vio2"]), 470, G), p(heart(30, C["coral"]), 470, 250), p(id_card(120, 78), 630, 300, 1, 10)], bg=5)),
    # ---------------------------------------------------------------- rumah & KPR
    ("/id/kalkulator-kpr.html", "id-kpr", u("id-kpr", [
        shadow(290, G, 130), p(house(210, roof=C["ind"]), 280, G), p(calendar(140, 140, mark=(1, 2), band=C["vio"]), 480, 290, 1, 5), shadow(480, G, 55),
        p(stairs(4, 150, 110, C["lav"], down=True), 630, G)], bg=0)),
    ("/id/kalkulator-bphtb.html", "id-bphtb", u("id-bphtb", [
        shadow(290, G, 130), p(house(190, roof=C["vio2"]), 270, G), p(key_icon(), 420, 220, 1, -25), p(doc(130, 170, accent=C["coral"]), 560, 320, 1, 6),
        p(seal(26), 590, 360), shadow(560, G, 50)], bg=3)),
    ("/id/bphtb/bphtb-rumah-500-juta.html", "id-bphtb-500", u("id-bphtb-500", [
        shadow(300, G, 140), p(apartment(150, 230), 250, G), p(banknote(140, 70, C["ind2"]), 450, 290, 1, -8), p(banknote(140, 70, C["vio2"]), 470, 320, 1, 6),
        p(calculator(100, 140), 630, 330, 1, 8)], bg=1)),
    ("/id/bphtb/bphtb-waris-dan-hibah.html", "id-bphtb-waris", u("id-bphtb-waris", [
        shadow(300, G, 130), p(house(170, roof=C["ind2"]), 260, G), p(gift(110, C["coral"], C["lav2"]), 420, G - 4), p(scroll_diploma(170), 600, 290, .9, 8)], bg=6)),
    ("/id/bphtb/ppn-dtp-rumah-2026.html", "id-ppn-dtp", u("id-ppn-dtp", [
        shadow(290, G, 130), p(house(200, roof=C["coral"]), 280, G), p(shield(120, C["ind"]), 480, 300), p(tag(110, 70, C["vio2"]), 620, 240, 1, 14)], bg=4)),
    ("/id/bphtb/total-biaya-pajak-beli-rumah-pertama.html", "id-pajak-rumah-pertama", u("id-pajak-rumah-pertama", [
        shadow(290, G, 120), p(house(180, roof=C["ind"]), 260, G), p(receipt(90, 140), 420, 300, 1, -8), p(receipt(90, 140, C["lav2"]), 520, 290, 1, 6),
        p(star(20, C["gold3"]), 640, 170), p(coin_stack(3), 650, G)], bg=7)),
    ("/id/kalkulator-pph-jual-tanah-bangunan.html", "id-pph-jual-tanah", u("id-pph-jual-tanah", [
        shadow(320, G, 160), p(map_card(260, 170), 300, 290, 1, -4), p(pin(90, C["coral"]), 330, 230), p(house(130, roof=C["vio"]), 560, G), p(tag(100, 64, C["ind2"]), 660, 230, 1, 18)], bg=2)),
    ("/id/money/kalkulator-dp-rumah.html", "id-dp-rumah", u("id-dp-rumah", [
        shadow(290, G, 120), p(piggy(190, C["ind2"]), 270, 330), p(house(150, roof=C["vio"]), 480, G), p(key_icon(), 630, 230, .9, 20)], bg=5)),
    # ---------------------------------------------------------------- tabungan & pensiun
    ("/id/kalkulator-deposito.html", "id-deposito", u("id-deposito", [
        shadow(300, G, 140), p(bank(220), 300, G), p(calendar(120, 120, mark=(3, 4), band=C["ind"]), 510, 290, 1, -6), shadow(510, G, 50), p(coin_stack(6), 640, G)], bg=1)),
    ("/id/kalkulator-dana-pensiun.html", "id-dana-pensiun", u("id-dana-pensiun", [
        shadow(300, G, 120), p(beach_chair(), 260, G, .9), p(parasol(110), 260, 230, .8), p(jar(170, C["vio2"], .75), 480, G), p(coin(24), 620, 250), p(coin(20), 660, 300)], bg=3)),
    ("/id/kalkulator-dana-darurat.html", "id-dana-darurat", u("id-dana-darurat", [
        shadow(300, G, 110), p(lifebuoy(80), 270, 300), p(jar(180, C["sky"], .55), 450, G), p(cloud(150, C["lav"]), 600, 150), p(bolt(70, C["gold"]), 610, 240)], bg=6)),
    ("/id/kalkulator-target-tabungan.html", "id-target-tabungan", u("id-target-tabungan", [
        shadow(300, G, 120), p(target(100), 280, 260), p(dart(120), 330, 230, 1, -30), p(piggy(150, C["vio2"]), 500, 340), p(calendar(100, 100, mark=(0, 4)), 640, 290, 1, 8),
        shadow(640, G, 45)], bg=0)),
    ("/id/kalkulator-bunga-majemuk.html", "id-bunga-majemuk", u("id-bunga-majemuk", [
        shadow(280, G, 110), p(coin_tree(240), 270, G), p(snowball_curve(240, 160), 520, 300), p(hourglass(110, C["lav"]), 660, 300)], bg=4)),
    ("/id/kalkulator-inflasi.html", "id-inflasi", u("id-inflasi", [
        shadow(290, G, 120), p(cart(220), 290, G), p(balloon(44, C["coral"]), 460, 160), p(balloon(36, C["vio2"]), 530, 200), p(arrow(110, C["ind"], -60, 16), 630, 260)], bg=7)),
    # ---------------------------------------------------------------- kredit & anggaran
    ("/id/kalkulator-kredit.html", "id-kredit", u("id-kredit", [
        shadow(280, G, 110), p(motor(220), 280, G), p(calendar(130, 130, mark=(2, 1), marks2=((2, 2), (2, 3)), band=C["vio"]), 500, 290, 1, -5), shadow(500, G, 55),
        p(coin_stack(4), 640, G)], bg=2)),
    ("/id/kalkulator-pelunasan-utang.html", "id-pelunasan-utang", u("id-pelunasan-utang", [
        shadow(300, G, 120), p(credit_card(190, 120, C["ind"]), 280, 300, 1, -10), p(scissors(1.1), 420, 230, 1, 30), p(chain(3, C["lav"]), 560, 330), p(mountain_flag(180), 660, G, .7)], bg=5)),
    ("/id/kalkulator-anggaran-50-30-20.html", "id-anggaran", u("id-anggaran", [
        shadow(290, G, 100), p(pie(110, (.5, .3, .2), (C["vio"], C["ind2"], C["sky"])), 280, 260), p(jar(100, C["vio"], .8), 450, G), p(jar(100, C["ind2"], .55), 540, G),
        p(jar(100, C["sky"], .35), 630, G)], bg=1)),
    # ---------------------------------------------------------------- UMKM & freelancer
    ("/id/kalkulator-pajak-umkm.html", "id-pajak-umkm", u("id-pajak-umkm", [
        shadow(300, G, 140), p(shop(230), 300, G), p(receipt(90, 140), 510, 300, 1, 8), p(coin(24), 620, 260), p(coin(18), 660, 320)], bg=3)),
    ("/id/pajak-umkm/cara-bayar-pajak-umkm-0-5-persen.html", "id-umkm-bayar", u("id-umkm-bayar", [
        shadow(290, G, 100), p(phone(120, 210), 280, 300), p(qr(60, 9), 280, 300), p(doc(120, 160, accent=C["ind2"], check=True), 470, 320, 1, -6), shadow(470, G, 50),
        p(calendar(100, 100, mark=(1, 4), band=C["coral"]), 630, 300, 1, 6), shadow(630, G, 45)], bg=6)),
    ("/id/pajak-umkm/omzet-500-juta-bebas-pajak.html", "id-umkm-bebas", u("id-umkm-bebas", [
        shadow(300, G, 130), p(basket(180), 260, G), p(shield(140, C["ind"]), 440, 300), p(coin_stack(5), 590, G), p(star(18, C["gold3"]), 650, 170)], bg=0)),
    ("/id/pajak-umkm/pajak-umkm-omzet-1-miliar.html", "id-umkm-1m", u("id-umkm-1m", [
        shadow(320, G, 150), p(truck(250), 290, G), p(chart_card(170, 130, "bars", "up", C["vio2"]), 540, 290, 1, 4), shadow(540, G, 70), p(coin(22), 660, 220)], bg=4)),
    ("/id/pajak-umkm/pp-20-2026-pajak-umkm-berlaku-selamanya.html", "id-umkm-pp20", u("id-umkm-pp20", [
        shadow(300, G, 130), p(scroll_diploma(220), 290, 290, 1, -5), p(seal(30), 360, 330), p(hourglass(130, C["vio2"]), 540, 300), p(star(16, C["white"]), 640, 160)], bg=7)),
    ("/id/kalkulator-pph21-bukan-pegawai.html", "id-pph21-freelancer", u("id-pph21-freelancer", [
        shadow(300, G, 140), p(laptop(220), 290, G - 6), p(cup(100), 470, G), p(receipt(90, 140), 610, 300, 1, -8)], bg=2)),
    # ---------------------------------------------------------------- kendaraan, alat, ujian
    ("/id/kalkulator-biaya-bensin.html", "id-biaya-bensin", u("id-biaya-bensin", [
        p(road(700), 400, G - 6), shadow(260, G, 90), p(fuel_pump(200), 230, G), p(motor(190, C["vio2"]), 450, G - 10), p(droplet(22, C["sky"]), 600, 220),
        p(wallet(120, 84), 640, 330, 1, -6)], bg=5, ground=False)),
    ("/id/kalkulator-biaya-listrik.html", "id-biaya-listrik", u("id-biaya-listrik", [
        shadow(290, G, 110), p(bulb(180, C["gold3"]), 280, 300), p(plug(110), 430, 300, 1, -20), p(meter(70), 600, 290), shadow(600, G, 50)], bg=1)),
    ("/id/pas-foto.html", "id-pas-foto", u("id-pas-foto", [
        shadow(320, G, 160), p(photo_frame(110, 140, C["coral"]), 230, 340, 1, -6), p(photo_frame(110, 140, C["sky2"]), 380, 340, 1, 4),
        p(scissors(1), 560, 250, 1, 20), p(id_card(130, 84), 620, 340, 1, 8)], bg=3)),
    ("/id/kalkulator-diskon.html", "id-diskon", u("id-diskon", [
        shadow(290, G, 120), p(basket(190), 280, G), p(tag(140, 86, C["coral"]), 470, 220, 1, -18), p(tag(110, 70, C["vio2"]), 600, 290, 1, 12)], bg=6)),
    ("/id/kalkulator-nilai-rapor-snbp.html", "id-rapor-snbp", u("id-rapor-snbp", [
        shadow(290, G, 110), p(books(190), 270, G), p(chart_card(170, 130, "bars", "up", C["ind2"]), 470, 290, 1, 5), shadow(470, G, 60), p(grad_cap(140), 630, 260, .9, -8)], bg=0)),
    ("/id/simulasi-nilai-snbp.html", "id-simulasi-snbp", u("id-simulasi-snbp", [
        shadow(320, G, 150), p(scales(240, -6, 160), 320, G), p(books(90), 245, 255, .8), p(star(26, C["gold3"]), 395, 240), p(grad_cap(140), 610, 280, .9, 8)], bg=4)),
    ("/id/kalkulator-kuota-snbp.html", "id-kuota-snbp", u("id-kuota-snbp", [
        shadow(300, G, 140), p(building(120, 200, C["ind2"], seed=12), 250, G), p(pie(80, (.4, .6), (C["vio"], C["lav2"])), 440, 260), p(person(120, C["vio2"]), 580, G),
        p(person(100, C["sky2"]), 650, G)], bg=7)),
    ("/id/cek-pilihan-prodi-snbt.html", "id-pilihan-prodi", u("id-pilihan-prodi", [
        shadow(300, G, 120), p(clipboard(170, 220), 280, 300, 1, -4), shadow(280, G, 80), p(pin(90, C["coral"]), 460, 270), p(map_card(150, 100), 600, 320, 1, 8)], bg=2)),
    ("/id/kalkulator-reksa-dana.html", "id-reksa-dana", u("id-reksa-dana", [
        shadow(280, G, 100), p(calendar(140, 140, mark=(0, 0), marks2=((1, 0), (2, 0), (3, 0)), band=C["vio"]), 240, 300, 1, -6), shadow(240, G, 55),
        p(pie(80, (.45, .35, .2), (C["ind"], C["vio2"], C["sky"])), 430, 270), p(chart_card(160, 120, "line"), 610, 290, 1, 6), shadow(610, G, 50)], bg=5)),
    ("/id/kalkulator-pajak-saham.html", "id-pajak-saham", u("id-pajak-saham", [
        shadow(300, G, 130), p(chart_card(220, 160, "line", "up", C["ind2"]), 290, 290, 1, -3), shadow(290, G, 90), p(receipt(90, 140), 480, 300, 1, 8),
        p(coin_tree(160), 630, G, .8)], bg=1)),
    ("/id/kalkulator-bmi.html", "id-bmi", u("id-bmi", [
        shadow(300, G, 110), p(person(170, C["ind2"]), 280, G), p(heart(36, C["coral"]), 430, 220), p(pulse_line(200, C["vio"]), 560, 300)], bg=3)),
    ("/id/pregnancy-due-date-calculator.html", "id-hpl", u("id-hpl", [
        shadow(300, G, 110), p(calendar(170, 170, mark=(3, 4), band=C["pink"]), 280, 290, 1, -4), shadow(280, G, 70), p(heart(40, C["pink"]), 470, 230), p(stroller(150), 610, G)], bg=6)),
]
